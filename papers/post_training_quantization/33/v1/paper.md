# Balanced Locked-Fiber Post-Training, Descriptive OU Stabilization Controls, and Base-Anchored Geometric Merging for 1-Bit Vector-Quantized `Qwen3-1.7B`

## 1. Introduction

Compressing pretrained language models near $1$ bit per weight creates a sharp post-training trade-off across multi-step reasoning, zero-shot multiple-choice (MC) knowledge, and long-context language modeling. At matched **raw tensor payload** relative to the open binary baseline `Bonsai-1.7B-Q1_0` (`242,294,777 B` vs. `242,357,152 B` [2], whereas minimum complete on-disk `VQ512` deployment requires external Hugging Face tokenizer files totaling `253.92 MB` vs. `248.30 MB` for self-contained GGUF; Table 1), existing public non-Bonsai `Qwen3-1.7B` 8D `VQ512` checkpoints occupy distinct corners of this trade-off: the math-tuned release `v0.4911` [1, 16] reaches `49.57%` (`400/807`) on `GSM807` but drops to `26.39%` on `MMLU` and `65.66%` on `BoolQ`, Paper 30's unified `v0.5339` [1] raises six-task MC macro accuracy to `53.74%` at higher perplexity, and concurrent Paper 31 [18] pushes `GSM1319` higher (`722–725/1,319`) at lower six-task MC (`52.42%`, `MMLU 38.21%`).

Building directly on established fixed-index VQ post-training [1, 10, 18, 21], multiplicative log-scale parameterization [11], and canonical weight averaging [15, 20], this paper presents a focused **fixed-representation operating-point and controlled-ablation study** starting strictly from public `v0.4911` (with zero Bonsai weights, teachers, or oracles). Rather than claiming generic pipeline stages as new algorithmic inventions, we evaluate one balanced `242,294,777 B` raw-payload operating point (`IF-Fiber (λ=0.50)`) alongside four scoped supporting analyses:

1. **Balanced Two-Stage Operating Point with Independent Math, MC, and Confirmatory Prose Certification (Sections 2 & 6).** Stage 1 rebalances `v0.4911` into `Arm_M0` (`0.2441%` body flips, `0` vocab flips), lifting six-task MC macro accuracy from `46.83%` to `54.50%` while leaving untouched `test512` at `45.70%`. Stage 2 locks indices (`0` flips), trains three $\beta_2=0.999$ RLVR specialists (two strictly vocabulary-frozen; `A2_BODY` trained jointly with vocabulary scales and transplanted onto `Arm_M0`'s vocabulary at export), and merges them in canonical fiber coordinates. Auditing all `16` recipes reveals that legacy `2048`-token `WT2-test` and `C4-shard00` panels share sources with development prose validation (`77/146` and `1/256` exact 32-token replay overlaps) and are therefore reclassified as **validation-source-exposed**. On two genuinely unused confirmatory `2048`-token prose panels (`0/0` replay and `KL128` overlap), frozen finalist `IF-Fiber (λ=0.50)` beats both `Bonsai-1.7B` and `v0.4911` on **`C4 shard-01` (`256` docs: `25.40` vs. `26.86` Bonsai, `-1.46` PPL, sign $p=3.25\times 10^{-26}$)** and **`PG-19 test` (`199` windows across `100` books, `0/0` 29-source 13-grams: `30.87` vs. `33.86` Bonsai, `-2.99` PPL, window sign $p=2.20\times 10^{-30}$)**, while beating `Bonsai-1.7B` on untouched `test512` (`52.54%` vs. `46.29%`, $p=0.00381$ at `bs=16`; `50.98%`, $p=0.02365$ at `bs=64`), `GSM1319` at `bs=16` (`53.37%` vs. `50.04%`, $p=0.01711$; `bs=64` unresolved at $p=0.05822$), and `3/6` MC tasks significantly (`ARC-E +9.22 pp`, `BoolQ +7.55 pp`, `ARC-C +5.12 pp`; `5/6` point estimates), with candid shortfalls on `SVAMP` (`59.33%` vs. `62.00%`) and `Passkey-KV` $k=8$, verified inside `243.71 MB` of real packed `sm_120` GPU weights (Paper 32 [19]).
2. **Sufficient $\beta_2=0.95$ Log-Scale Ceiling and Descriptive Single-Seed OU Controls (Section 3).** In a separate stabilization branch atop `Arm_M0` (Figure 1a), Proposition 1 proves a $6.24\times$ tighter sufficient coordinate ceiling at $\beta_2=0.95$ ($B = 1.16496$) than $\beta_2=0.999$ ($B = 7.27029$), paired with descriptive single-seed Step-80 trajectories comparing unit-floor `UnifOU`, family-permuted `ShufOU`, and targeted `VFOU`.
3. **Common-Checkpoint Geometry and Six-Arm Merging Controls (Section 4).** At `Arm_M0`, we separate true predictive-distribution diagonal Fisher from squared-gradient importance [17], document local signed gradient conflict between teacher forward-KL and completion NLL, and show across six locked-index merges that **no reasoning gain is resolved from coordinate-wise squared-gradient weighting over calibration-free base-anchored averaging** (while substituting `G4-VFOU s160` reduces caps `-33%` and `KL128` at lower `SVAMP`).
4. **Exact Four-Corner BF16 Geometry (Section 5).** Exact FP64 projection audits (residuals $\le 3.4\times 10^{-13}$) resolve naive negative scale-codebook residuals (`-65.7` to `-106.1`) as BF16-cast artifacts rather than destructive continuous interference.

---

## 2. Background, Storage Boundaries, and Two-Stage Pipeline

### 2.1 Related Work and Positioning

Sub-2-bit LLM compression spans binary/ternary QAT (`BitNet b1.58` [3], `BitDistiller` [4], `EfficientQAT` [5], `ParetoQ` [6], `Bonsai-1.7B` `Q1_0` [2]), vector and trellis quantization (`AQLM` [7], `QTIP` [8] — cited for literature context without a matched experimental comparison here), and post-quantization continuous/discrete optimization (`PV-Tuning` [21], which improves extreme quantization via subspace and discrete updates beyond straight-through estimation). On `Qwen3-1.7B`, prior and concurrent rStation studies establish uniform 8D `VQ512` distillation (Paper 30 [1]), polar hole-punching (Paper 17 [9]), zero-flip continuous recalibration of `Q1_0` checkpoints (Paper 18 [10]), multiplicative log-scale parameterization and mixed-tier vocabularies (Paper 29 [11]), binary projection geometry (Paper 25 [12]), and our real packed `sm_120` execution engine for `VQ512` (Paper 32 [19]).

Concurrently, **Paper 31** (`discrete_descent` [18]) studies frozen-vocabulary continuous-fiber post-training atop `v0.4911` using a rebalanced anchor, frozen-index body optimization, multi-policy symmetric-KL consolidation, plurality voting, and curvature-scaled discrete surgery. Paper 31 achieves higher `GSM1319` (`722–725/1,319`) at lower six-task MC (`52.42%`, `MMLU 38.21%`) and higher `2048`-token legacy perplexity (`21.97` WT2 / `23.59` C4). Our study adapts the same fixed-index `VQ512` representation to target a distinct balanced operating point (`54.86%` sealed / `54.95%` cert MC macro, `MMLU 41.40%`, `BoolQ 78.62%`, strong confirmatory `C4 shard-01` and `PG-19` prose perplexity) while contributing bounded analyses of $\beta_2=0.95$ log-scale ceilings, descriptive OU trajectories, calibration-free base-anchored merging controls, and four-corner BF16 rounding geometry. For policy optimization and merging, we draw on `GRPO` [13], distinguish our length-normalized objective from `Dr.GRPO` [14], adapt Fisher-weighted averaging [15] and model soups [20], and follow Kunstner, Balles, and Hennig [17] in separating squared empirical gradients from true Fisher curvature.

### 2.2 `VQ512` Format, Storage Boundaries, and Execution Mode

Every `VQ512` checkpoint uses the `format_version = 1` schema of `Qwen3-1.7B` [1, 16]: each of the `196` body projections (`28` layers $\times$ `7` roles: `q, k, v, o, gate, up, down`) stores packed 9-bit indices $I \in \{0,\dots,511\}^{R\times(C/8)}$, an FP16 codebook $C \in \mathbb{F}_{16}^{512\times 8}$, and FP16 per-row scales $s \in \mathbb{F}_{16}^R$, reconstructed as:
$$W = \operatorname{bf16}\!\Big(\operatorname{fp32}\!\big(\operatorname{fp16}(C)[I]\big) \odot \operatorname{fp32}\!\big(\operatorname{fp16}(s)\big)\Big).$$
The tied vocabulary (`151,669 × 2,048`) uses mixed-tier 8D vector quantization (`53,248` rows at $K=512$, `98,421` rows at $K=256$) plus FP16 `RMSNorm` weights (`79` vocabulary tensors total). Every exported archive passes `0.0` max absolute weight difference and `0.0` max absolute logit difference on reload.

| Archive / Model | Raw Tensor Payload (B) | Serialized Weight File (B) | External HF Config & Tokenizer (B) | Complete On-Disk Package (B) |
| --- | ---: | ---: | ---: | ---: |
| `VQ512` (`v0.4911`, `Arm_M0`, `IF-Fiber`, controls) | `242,294,777` | `242,483,193` | `15,882,037` (`11,433,112` min.) | `258,365,230` (`253,916,305` min.) |
| `Bonsai-1.7B-Q1_0.gguf` | `242,357,152` | `248,302,272` | `0` (bundled in GGUF) | `248,302,272` |

*Table 1. Common-boundary storage accounting. External HF files in the pinned `Qwen3-1.7B` directory sum to `15,882,037 B` (`11,433,112 B` minimum standalone loading). All equal-size comparisons in this paper refer strictly to **raw tensor payload** (`242,294,777 B` vs. `242,357,152 B`), not complete on-disk package size.*

**Execution Mode.** All training, primary 12-benchmark comparisons, and confirmatory prose evaluations execute BF16-simulated dequantized GEMMs on RTX 5090 GPUs (matching [1, 18]). Section 6.3 additionally verifies `IF-Fiber (λ=0.50)` directly through our real packed `sm_120` CUDA engine (Paper 32 [19], `243.71 MB` resident GPU weight allocation).

### 2.3 Two-Stage Pipeline: Training Constraints vs. Export Invariants

Exact hyperparameters and per-stage launch settings are collected in Appendix A and the bundled `recipes/run_*.sh` scripts (Figure 1a separates the $\beta_2=0.999$ finalist lineage from the separate $\beta_2=0.95$ stabilization branch):

- **Stage 1 — Multi-Domain Rebalancing (`v0.4911` $\to$ `Arm_M0`, `429,984 = 0.2441%` body flips, `0` vocab flips):** Starting from public `v0.4911`, Stage 1 restores general MC knowledge and prose likelihood across four sequential phases (`Stage 2A` locked MC/math distillation + `Stage 2B` LoRA-STE RLVR $\to$ `Stage 5A` debiased academic MC + bounded `v/o/down` STE $\to$ `MacroForge v2` low-churn distillation $\to$ `Arm_M0` `250`-step locked multi-domain distillation exporting step-250 `latest.safetensors`). Archive audit confirms `429,984 / 176,160,768` (`0.2441%`) body flips and `0` vocabulary index flips (`40/79` continuous vocabulary tensors updated) between `v0.4911` and `Arm_M0`.
- **Stage 2 — Continuous-Fiber RLVR (`Arm_M0` $\to$ Specialists; Training vs. Export Vocabulary Constraints):** Locking all discrete indices (`0` flips) at `Arm_M0`, we optimize the `1,500,160` continuous body parameters—multiplicative row log-scales $u \in \mathbb{R}^{573{,}440}$ ($s_i = s_{i,0}\exp(u_i)$ [11]), FP16-STE body codebooks $C \in \mathbb{R}^{802{,}816}$, and FP16 `RMSNorm` gains $\gamma \in \mathbb{R}^{123{,}904}$—using $G=8$ on-policy rollouts per math prompt ($\tau=0.75$, `top_p=0.95`, `max_new_tokens=256`), verified outcome rewards $r \in \{1, 0, r_{\text{cap}}\}$, and group-centered advantages $A_i = r_i - \bar{r}$.
  - **Implemented Policy-Gradient Objective (`--policy-norm seq_mean`, Distinct from Dr.GRPO):** Each completion token $t \in \{1,\dots,L_i\}$ in rollout $i$ is weighted by $A_i / L_i$ in FP64 accumulation:
    $$\mathcal{L}_{\text{PG}}^{\text{seq\_mean}} = -\frac{1}{P \cdot G}\sum_{i=1}^{P\cdot G} \frac{A_i}{L_i} \sum_{t=1}^{L_i} \log \pi_\theta(y_{i,t} \mid x_i, y_{i,<t}),$$
    combined with reference KL, MC, and prose anchors:
    $$\mathcal{L}_{\text{step}} = w_{\text{pg}}\mathcal{L}_{\text{PG}}^{\text{seq\_mean}} + \beta_{\text{KL}}\cdot\tfrac{1}{2}\big(\log \pi_\theta - \log \pi_{\text{ref}}\big)^2 + w_{\text{mmlu}}\mathcal{L}_{\text{MC}}^{\text{mmlu}} + w_{\text{boolq}}\mathcal{L}_{\text{MC}}^{\text{boolq}} + w_{\text{lm}}\mathcal{L}_{\text{FKL}}^{\text{prose}},$$
    where $\pi_{\text{ref}}$ is frozen `Arm_M0`. In contrast to **Dr.GRPO** (Liu et al. [14], Sections 3.1–3.2), which replaces per-response $1/L_i$ with a constant denominator to remove response-length bias, `seq_mean` retains $1/L_i$ so each rollout receives equal scalar weight; we make no unbiased-gradient claim for `seq_mean`.
  - **Three $\beta_2=0.999$ Certified Parents:**
    1. *`A2_BODY` (joint training + vocabulary transplant):* Trains `120` steps (`8 × 8` rollouts, `cap_penalty=-0.25`, no OU) **jointly with vocabulary scales enabled (`--lr-vocab-scale 0.0020`)**, then restores all `79/79` `Arm_M0` vocabulary tensors post-training (`GSM807 54.65%`, `SVAMP 56.67%`, `MMLU 40.72%`, `KL128 0.4502`). Vocabulary invariance (`0/79` diffs) therefore applies strictly to the exported endpoint, not the optimization trajectory; no matched vocabulary-frozen `A2` control was run.
    2. *`Arm G3-FOU s80` (strictly vocabulary-frozen training):* Pure-body (`lr_vocab = 0.0`, `16 × 8` rollouts, `55%` clean arithmetic mix, squared-gradient OU `[0.1, 20.0]`); Step-80 snapshot (`GSM807 52.04%`, `SVAMP 60.00%`, `MMLU 40.61%`, `KL128 0.4480`).
    3. *`Arm D s80` (strictly vocabulary-frozen training):* Pure-body (`lr_vocab = 0.0`, `16 × 8` rollouts, `45%` extra math, `w_mmlu=0.07`, no OU); Step-80 snapshot (`GSM807 53.66%`, `SVAMP 57.33%`, `MMLU 41.64%`, `KL128 0.4462`).
- **Stage 3 — Canonical Locked-Fiber Merging (`0` flips, `0/79` exported vocab diffs):** Because all exported parents share `Arm_M0`'s discrete indices, vocabulary tensors, and scale signs, coordinate-wise convex combinations in canonical fiber coordinates ($\theta_j = \log|s_j|$ restored via $\operatorname{sign}(s_{j,0})\exp(\theta_j^*)$, FP32 entries for codebooks and norms) export directly to `242,294,777 B` archives with `0` flips and `0.0/0.0` reload parity.

### 2.4 Full-Lineage Overlap Audit, Realized Validation Exposure, and Confirmatory Prose Panels

We perform two complementary audits (`scripts/audit_full_lineage_overlap.py` and `scripts/audit_paper7_v5_prose_exposure.py`, full tables in `paper7_v5_tables.md`): (i) a **29-source text-overlap audit** covering all `24` Stage-1/Stage-2 training/calibration files (token-ID decoded for all caches), `4` selection-only files (`gsm_dev_300`, `gsm_dev_unseen_400`, `wikitext_dev`, `c4_dev`), and `1` auxiliary pack; and (ii) a **16-recipe selection chronology and realized prose-validation block replay**.

**Critical Exposure Finding on Legacy `2048`-Token Panels.** Inspecting `scripts/train_vq512_mdsd.py` (`Arm_M0`) and `scripts/train_vq512_geo_rkl.py` (Stage-2 RLVR) shows that both default `--wikitext-dev` to `wikitext-2-raw-v1/test-00000-of-00001.parquet` and `--c4-dev` to `c4.jsonl` (validation shard `00000`), sampling `32 × 512`-token prose validation blocks (two distinct replay pools, `seed=42` and `seed=31415`, `16` WT2 + `16` C4 blocks each) whose teacher KL entered `best`-checkpoint rules and remained visible during development of `latest` and fixed-step exports. Replaying both deterministic pools from pinned inputs reveals exact 32-token overlap in **`77 / 146` windows** of legacy `ppl2048_wt2` (`87/146` 13-gram; `2,748` exact / `1,858` 13-gram source-row bounds against `wikitext_dev`) and **`1 / 256` window** of legacy `ppl2048_c4` (`35` 13-gram source-row bounds against `c4_dev`). Accordingly, we reclassify **both legacy `ppl2048_wt2` and `ppl2048_c4` as validation-source-exposed** and do not use them as independent prose confirmation. Furthermore, `wikitext-2-raw-v1/validation` overlaps all `32` `KL128` WikiText windows (`16/128` windows) and is likewise excluded from independent confirmation.

**Two Genuinely Unused Confirmatory `2048`-Token Prose Panels.** To evaluate prose generalization independently of development, we constructed two disjoint `2048`-token panels that share **zero source paths** with the 29-source lineage and have **`0 / 0` exact 32-token, token 13-gram, and word 13-gram overlap** against both replayed validation pools and `KL128` at both 512 and 1024 widths:
1. **`c4_val_shard01_256` (`256` disjoint documents, `524,288` tokens):** First `2048` Qwen3 tokens of `256` qualifying documents from disjoint validation shard `en/c4-validation.00001-of-00008.json.gz` of `allenai/c4` (rev. `1588ec45`; exact 256-row upstream mapping bundled in `raw_data/raw_unused_prose_v5.json.gz`). Across all `29` sources, normalized-word 13-gram source-row hits total `8/8` (`6/6` training/cal from a single shared boilerplate web phrase, `1/1` `c4_dev` selection source, `1/1` auxiliary; `0/0` against replayed validation blocks and `KL128`).
2. **`pg19_test_199` (`199` windows across all `100` classic books, `407,552` tokens):** Up to two consecutive non-overlapping `2048`-token prefix windows from every book in `emozilla/pg19-test` (rev. `c5e39bf3`; `99` books contribute `2` windows and row 28 [`3,532` tokens] contributes `1`, dropping zero books). Across **all `29` lineage sources**, `pg19_test_199` has **`0 / 0` 13-gram overlap** (`0/0` replay, `0/0` `KL128`, with only short dialogue/header normalized lines matching line-level exact checks).

| Evaluation Panel ($n$) | Exposure Classification | 24 Train/Cal Sources (Exact / 13-gram) | Realized Replay 32-Tok Overlap | `KL128` Overlap (`512` / `1024`) | Notes & Attribution |
| --- | --- | :---: | :---: | :---: | --- |
| **Untouched `test512`** (`512`) | **Zero exposure** | **`0 / 0`** / **`0 / 0`** | `—` | `—` | `0/0` across all 24 train/cal + 4 selection sources; zero selection exposure |
| **Confirmatory `PG-19 test`** (`199` win.) | **Unused confirmatory** | `60,640` short lines / **`0 / 0`** | **`0 / 199`** | **`0 / 0`** | **`0 / 0` 13-grams across all 29 sources** (`100` books, `407,552` tok) |
| **Confirmatory `C4 shard-01`** (`256` win.) | **Unused confirmatory** | `2,355` short lines / `6 / 6` | **`0 / 256`** | **`0 / 0`** | Disjoint shard `00001`; `8/8` 29-source 13-grams (`1` shared phrase in train/cal) |
| `SVAMP` (`300`) & `WinoGrande` (`1,267`) | Zero overlap (`SVAMP` screened) | **`0 / 0`** / **`0 / 0`** | `—` | `—` | `WinoGrande` sealed; `SVAMP` monitored in post-training screening |
| `GSM807` / `GSM1319` (`807` / `1,319`) | `GSM807` screened | **`0 / 0`** / `30 / 30` | `—` | `—` | Repeated training-solution spans (`0` on `test512`) |
| `MMLU` (`14,042`) / `BoolQ` (`3,270`) | Screened / guardrail | `6 / 41` & `2 / 20` | `—` | `—` | `mmlu_aux_clean`, Stage-1 MC caches, `mdsd_packed` |
| `ARC-E` (`2,376`) / `ARC-C` (`1,172`) / `HS` (`10,042`) | Stage-1 text; Stage-2 sealed | `32 / 14`, `34 / 4`, `0 / 23` | `—` | `—` | Stage-1 MC caches only; sealed during Stage-2 selection |
| Legacy `ppl2048_wt2` (`146` win.) | **Validation-source exposed** | `3,192` / `42 (39 elig.)` | **`77 / 146`** | `0 / 0` (32-tok) | `wikitext_dev` source shared (`2,748` exact / `1,858` 13-gram source rows); non-confirmatory |
| Legacy `ppl2048_c4` (`256` win.) | **Validation-source exposed** | `3,129` / `0 / 0` | **`1 / 256`** | `0 / 0` (32-tok) | `c4_dev` source shared (`35` 13-gram source rows); non-confirmatory |

*Table 2. Unified text-overlap and realized validation-exposure audit (`paper7_v5_tables.md`). Text counts are cumulative stream-row hits across files (raw/eligible); realized replay checks exact 32-token spans against both replayed 32-block Stage-1/2 validation pools.*

---

## 3. Separate $\beta_2=0.95$ Optimizer Stabilization Study: Sufficient Drift Bound and Single-Seed Descriptive OU Comparisons

Distinct from the $\beta_2=0.999$ finalist lineage (`A2_BODY`, `Arm G3-FOU s80`, `Arm D s80`), this section studies long-horizon drift stabilization as a separate branch atop `Arm_M0` (Figure 1a). Section 4.2 then evaluates substituting the stabilized $\beta_2=0.95$ specialist `Arm G4-VFOU` into `Anchor-Unif`.

### 3.1 Sufficient Non-Asymptotic Log-Scale Coordinate Ceiling

Define **`bmax`** $\equiv \max_i |u_i|$ (maximum absolute body row log-scale excursion) and **`dw²`** $\equiv \sum_{\ell=1}^{196}\|W_\ell - W_{\ell,0}\|_F^2$ (total served-BF16 body weight-space squared displacement from `Arm_M0`). Parameterizing $s_i = s_{i,0}\exp(u_i)$ with $u_i^{(0)} = 0$ [11], at step $t \ge 1$ with schedule multiplier $\rho_t > 0$, AdamW (zero initial moments $m_i^{(0)} = v_i^{(0)} = 0$, zero weight decay, denominator $\sqrt{\hat{v}_i^{(t)}} + \varepsilon$ with $\varepsilon > 0$, or $0/0 := 0$ when $\varepsilon = 0$) followed by fixed-stiffness exponential Ornstein–Uhlenbeck (OU) contraction (`apply_fisher_ou` in `src/fisher_ou.py`, $d_i = d_0 m_i \ge d_0 m_{\min} = d_{\min} > 0$) updates:
$$u_i^{(t)} = e^{-\rho_t d_i}\!\left(u_i^{(t-1)} - \eta\rho_t \frac{\hat{m}_i^{(t)}}{\sqrt{\hat{v}_i^{(t)}} + \varepsilon}\right).$$

**Proposition 1 (Sufficient Schedule-Invariant Coordinate Ceiling).** *Assume $m_i^{(0)} = v_i^{(0)} = 0$, zero weight decay, fixed $d_i \ge d_{\min} > 0$, $\varepsilon > 0$ (or $0/0 := 0$), $0 \le \beta_1 < \sqrt{\beta_2} < 1$, any gradient sequence $\{g_i^{(k)}\}_{k=1}^t$, and any positive schedule $\{\rho_k\}_{k=1}^t$. Then for every $t \ge 0$,*
$$\big|u_i^{(t)}\big| \le \frac{\eta}{d_i}\,B(\beta_1,\beta_2) \le \frac{\eta}{d_{\min}}\sqrt{\frac{(1-\beta_1)^2\beta_2}{(1-\beta_2)(\beta_2-\beta_1^2)}}, \qquad B(\beta_1,\beta_2) \equiv \frac{1-\beta_1}{\sqrt{(1-\beta_2)(1-\beta_1^2/\beta_2)}}.$$

*Proof.* Writing $\hat{m}_i^{(t)} = \frac{1-\beta_1}{1-\beta_1^t}\sum_{k=0}^{t-1}(\beta_1/\sqrt{\beta_2})^k(\beta_2^{k/2}g_i^{(t-k)})$ and applying Cauchy–Schwarz against $\hat{v}_i^{(t)} = \frac{1-\beta_2}{1-\beta_2^t}\sum_{k=0}^{t-1}\beta_2^k(g_i^{(t-k)})^2$ gives
$$\left|\frac{\hat{m}_i^{(t)}}{\sqrt{\hat{v}_i^{(t)}} + \varepsilon}\right| \le B(\beta_1,\beta_2)\sqrt{\frac{(1-\beta_2^t)\big(1-(\beta_1^2/\beta_2)^t\big)}{(1-\beta_1^t)^2}} \le B(\beta_1,\beta_2),$$
where $(1-\beta_2^t)(1-\beta_1^{2t}/\beta_2^t) \le (1-\beta_1^t)^2$ follows from AM–GM ($\beta_2^t + \beta_1^{2t}/\beta_2^t \ge 2\beta_1^t$). Induction from $|u_i^{(0)}|=0$ using $\rho_t e^{-\rho_t d_i} \le (1 - e^{-\rho_t d_i})/d_i$ completes the bound. $\square$

**Scope.** Proposition 1 provides a **sufficient** coordinate bound under its stated assumptions; its $6.24\times$ ratio ($\beta_1=0.9$: $B(0.9,0.999) = \sqrt{370/7} \approx 7.27029$ vs. $B(0.9,0.95) = \sqrt{19/14} \approx 1.16496$, tightening $\eta/d_{\min} \cdot B$ from $0.9088$ to $0.145621$ at $\eta=0.0015, d_{\min}=0.012$) bounds coordinate excursion rather than establishing necessity or bounding KL or accuracy.

### 3.2 Descriptive Single-Seed Step-80 OU Trajectory Comparisons

In `src/fisher_ou.py`, `compute_empirical_fisher` computes microbatch-averaged squared forward-KL gradients $S_d = \frac{1}{B_d}\sum_{b=1}^{B_d}(\nabla_\theta \bar{\mathcal{L}}_{d,b}(\theta_0))^2$ over $d \in \{\text{prose}, \text{math}, \text{mc}\}$ with weights $(1.0, 1.0, 0.1)$, normalizes each domain by its global positive median $M_d$, and normalizes per family $\mathcal{F} \in \{\text{body\_scale}, \text{body\_codebook}, \text{norms}\}$:
$$C = \sum_{d \in \{\text{prose},\text{math},\text{mc}\}} w_d\,\frac{S_d}{M_d}, \qquad m_i = \operatorname{clip}\!\left(\frac{C_i}{\operatorname{median}_{j \in \mathcal{F}(i): C_j > 0}(C_j)},\; m_{\min},\; m_{\max}\right).$$
As a squared gradient of an averaged teacher-KL loss, $S_d$ is a diagonal squared-gradient importance heuristic, not the true Fisher information matrix [17].

We compare three single-seed trajectories from `Arm_M0` (seed `31415`, `betas=(0.9, 0.95)`, `d_min=0.012/0.010/0.006`, `160`-step WSD schedule, evaluated on `bs=64` `eval5` at Step 80): unit-floor **`Arm G4-UnifOU (s80)`** ($m_i \equiv 1.0$), family-permuted **`Arm G4-ShufOU (s80)`** (`--fisher-ou-shuffle-seed 20261231`), and targeted **`Arm G4-VFOU (s80)`** (plus our independent long trajectory through **Step 160**).

**Explicit Scope.** These three arms do **not** isolate mean contraction from heterogeneity or establish alignment causality across seeds: (i) `UnifOU -> ShufOU` changes both mean stiffness (`1.00×` to `~2.64/1.56/1.84×`) and coordinate heterogeneity (no constant-mean heterogeneous control was run); (ii) `ShufOU` and `VFOU s80` ran independent BF16 calibrations rather than permuting one frozen vector, matching their multiplier multisets only **approximately** (e.g., `body_scale` mean `2.642447` vs. `2.642116`); and (iii) each trajectory is a single seed. Table 3 is therefore strictly descriptive.

| Single-Seed Trajectory (`Arm_M0`, `betas=(0.9,0.95)`, seed `31415`, Step 80 unless noted) | Stiffness (Approx. Mean `sc/cb/nm`) | `bmax` | `dw²` | Dev `Δprose_kl` | `loss_beta_kl` | **`KL128` (`Δ` vs `Arm_M0`)** | `GSM807` (`caps`) | `SVAMP` (`caps`) | `MMLU` | `BoolQ` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Arm G4-UnifOU (s80)` | Unit floor `[1,1]` (`1.00/1.00/1.00`) | `0.0707` | `4,057.8` | `+0.0371` | `0.0721` | `0.4818` (`+0.0446`) | `414` (`c76`) | `170` (`c28`) | `40.61%` | `78.04%` |
| `Arm G4-ShufOU (s80)` | Permuted `[1,20]` (`2.6424/1.5590/1.8436`) | `0.0684` | `2,596.3` | `+0.0148` | `0.0253` | `0.4578` (`+0.0206`) | `428` (`c53`) | `174` (`c23`) | `40.55%` | `77.98%` |
| `Arm G4-VFOU (s80)` | Targeted `[1,20]` (`2.6421/1.5591/1.8440`) | `0.0541` | `1,902.0` | `+0.0011` | `0.0097` | `0.4420` (`+0.0048`) | `419` (`c48`) | `161` (`c21`) | `40.31%` | `78.13%` |
| *`Arm G4-VFOU (long s80 telem.)`* | *Targeted `[1,20]` (indep. run)* | *`0.0495`* | *`2,019.3`* | *`+0.0016`* | *`0.0085`* | *—* | *(dev `194 c54`)* | *—* | *—* | *—* |
| *`Arm G4-VFOU (long s160)`* | *Targeted `[1,20]` (`2×` horizon)* | `0.0819` | `3,036.6` | `+0.0044` | `0.0109` | `0.4450` (`+0.0078`) | `430` (`c35`) | `168` (`c14`) | `40.56%` | `78.41%` |

*Table 3. Descriptive single-seed Step-80 OU trajectories (`paper7_v5_tables.md`, Figure 2a; `Arm_M0`: `KL128 = 0.4372`, `prose_kl = 0.5217`, `GSM807 = 407`). Earlier $\beta_2=0.999$ runs (`Arm G2`, `Arm G3-FOU`) crossed `bmax = 0.175` by Step 110 with `loss_beta_kl = 0.267–0.342`.*

---

## 4. Common-Checkpoint Geometry and Controlled Six-Arm Fiber Merging

### 4.1 Common-Checkpoint True Fisher, Local Gradient Conflict, and Specialist Displacements

At the **single common checkpoint `Arm_M0`** (`scripts/diag_common_ckpt_fisher.py`), we measure (i) true predictive-distribution diagonal Fisher ($K=8$ unbiased student Monte Carlo draws with split-half cosine similarity `0.898–0.992` across calibration domains and families; exact table in `paper7_v5_tables.md`, plus exact 4-class analytic MC Fisher), (ii) matched squared-gradient importance (`nll` and `fkl`), (iii) signed mean gradients $\bar{g}_d$, and (iv) exact FP64 signed specialist displacements $\Delta\theta^{(k)} = \theta^{(k)} - \theta^{(0)}$ for `A2_BODY`, `Arm G3-FOU s80`, and `Arm D s80`:

| Parameter Family | Raw True Fisher $\cos$ Range (cross-dom) | Norm+Clip `[0.05,50]` True Fisher $\cos$ (cross-dom / `gsm–arith`) | Within-Domain True Fisher vs. Sq-Grad $\cos$ (clip) | Signed Mean Grad $\cos(\text{GSM FKL}, \text{GSM NLL})$ | Exact FP64 Signed Specialist $\cos(\Delta\theta^{(k)},\Delta\theta^{(l)})$ (`A2–G3`, `A2–D80`, `G3–D80`) |
| --- | :---: | :---: | :---: | ---: | :---: |
| **Body row scales** (`573k`) | `0.321–0.881` (`prose–gsm=0.881`) | **`0.386–0.473`** / `0.755` | `0.748–0.928` | **`-0.2495`** | `+0.1555`, `+0.2966`, `+0.1293` |
| **Body codebooks** (`803k`) | `0.501–0.827` | `0.586–0.825` / `0.823` | `0.716–0.954` | **`-0.1831`** | `+0.1886`, `+0.3365`, `+0.1368` |
| **RMSNorms** (`124k`) | `0.578–0.832` | `0.667–0.887` / `0.895` | `0.803–0.970` | **`-0.1985`** | `+0.2121`, `+0.3432`, `+0.1491` |

*Table 4. Common-checkpoint geometry at `Arm_M0` (`diag_common_ckpt_fisher.json`, Figure 1b).*

Three scoped diagnostic observations follow: (1) unclipped true Fisher shares a massive-activation scale tail (`0.72–0.88`, except `arith` `0.32–0.39`), whereas `[0.05, 50]` normalized true Fisher shows lower cross-domain correlation on row scales (`0.386–0.473`) than on codebooks (`0.586–0.825`) or norms (`0.667–0.887`); (2) on the same `32` verified GSM completions at `Arm_M0`, teacher forward-KL and completion NLL have negative signed mean gradient cosines (`-0.2495` scales, `-0.1831` codebooks, `-0.1985` norms), documenting a local surrogate-loss conflict at `Arm_M0` without asserting it governs multi-step Adam dynamics (cf. on-policy FKL in a different `Q1_0` regime [10]); and (3) the three specialists show mild positive aggregate displacement cosines (`+0.129` to `+0.343`), consistent with strong uniform canonical averaging below.

![Lineage diagram separating Stage-1, certified beta2=0.999 parents including A2_BODY joint training plus vocabulary restore, and separate beta2=0.95 study with approximate ShufOU/VFOU multiplier multiset in panel a, alongside common-checkpoint cosines in panel b](supplement/figures/fig1_lineage_and_fisher_controls.png)

*Figure 1. (a) Lineage from public `v0.4911` separating Stage 1 (`Arm_M0`), Stage-2 $\beta_2=0.999$ certified parents (noting `A2_BODY` joint training + vocabulary restoration), and the separate $\beta_2=0.95$ study. (b) Common-checkpoint geometry at `Arm_M0` (Table 4).*

### 4.2 Controlled Six-Arm Fiber Merging Ablation (Explicit Weight Definition and Paired 95% CIs)

Adapting Matena and Raffel [15], `IF-Fiber (λ=0.50)` (`scripts/fuse_vq512_info_fiber.py`, `recipes/run_if_fiber_falsifier.sh`) minimizes
$$\frac{\lambda}{2}\sum_j \tilde{I}_j^{(0)}(\theta_j-\theta_j^{(0)})^2 + \frac{1}{2}\sum_{m=1}^3\sum_j \tilde{I}_j^{(m)}(\theta_j-\theta_j^{(m)})^2 \implies \theta_j^* = \frac{\lambda \tilde{I}_j^{(0)}\theta_j^{(0)} + \sum_{m=1}^3 \tilde{I}_j^{(m)}\theta_j^{(m)}}{\lambda \tilde{I}_j^{(0)} + \sum_{m=1}^3 \tilde{I}_j^{(m)}}$$
in canonical body fiber coordinates. Each diagonal importance vector is evaluated at its *own* checkpoint $\theta^{(m)}$ over a matched domain—$m=0$ (`Arm_M0`) on `8` packed `512`-token C4/WT2 training blocks (teacher forward-KL), $m=1$ (`A2_BODY`) on `64` verified GSM completions (`cm_otc_pairs_v1.jsonl`, completion NLL), $m=2$ (`Arm G3-FOU s80`) on `64` verified arithmetic completions (completion NLL), and $m=3$ (`Arm D s80`) on `256` clean debiased MMLU training rows (4-choice KL)—computing mean per-example squared gradients $S_j^{(m)} = \frac{1}{N_m}\sum_{n=1}^{N_m}(\partial \ell_n(\theta^{(m)})/\partial \theta_j)^2$, normalized per family $\mathcal{F}$ by its positive median and clipped to `[0.05, 50.0]`:
$$\tilde{I}_j^{(m)} = \operatorname{clip}\!\left(\frac{S_j^{(m)}}{\operatorname{median}_{k \in \mathcal{F}(j):\, S_k^{(m)} > 0}(S_k^{(m)})},\; 0.05,\; 50.0\right).$$

To test whether coordinate-wise weighting improves over scalar base anchoring, family reweighting, or $\beta_2=0.95$ specialist substitution, we compare six locked-index, `242,294,777 B`, `0.0/0.0`-reload-verified merges at `max_new_tokens = 512`: (1) `GeoSWA` ($\alpha=1.000$), (2) `Anchor-Unif (dw²)` ($\alpha=0.96875$), (3) `Anchor-Unif (λ=0.50)` ($\alpha=6/7$, weights $\frac{1}{7}\theta^{(0)}+\frac{2}{7}\sum_{m=1}^3\theta^{(m)}$), (4) `Anchor-FamShare` (per-family uniform shares matched to `IF-Fiber`), (5) pre-registered **`IF-Fiber (λ=0.50)`**, and (6) **`Anchor-Unif (G4 s160)`**, substituting `Arm G4-VFOU s160` in place of `Arm G3-FOU s80` inside `Anchor-Unif (λ=0.50)`.

| Model (`242,294,777 B`, `0` flips vs. `Arm_M0`) | `dw²` | `bmax` | `test512` `bs64 / bs16` | `GSM1319` `bs64 / bs16` (`c64`) | `SVAMP` `bs64` | `MMLU` / `BoolQ` | `KL128` | Legacy `2048w` `WT2 / C4`* | `IF − Arm` `GSM1319` `bs64` 95% CI (pp, $p$) |
| --- | ---: | ---: | :---: | :---: | ---: | :---: | ---: | :---: | :---: |
| `Arm_M0` (Stage-1 base) | `0.0` | `0.0000` | `234 / 234` | `638 / 633` (`c52`) | `170` | `40.96 / 78.53%` | `0.4372` | `19.91 / 23.57` | `+4.55` `[+2.43, +6.67]` ($3.8\times 10^{-5}$) |
| `GeoSWA` ($\alpha=1.000$) | `2,758.8` | `0.1125` | `268 / 269` | `698 / 701` (`c79`) | `176` | `41.27 / 78.72%` | `0.4460` | `19.31 / 23.05` | `+0.00` `[-1.44, +1.52]` ($1.000$) |
| `Anchor-Unif (dw²)` ($\alpha=0.969$) | `2,599.6` | `0.1090` | `265 / 270` | `696 / 694` (`c69`) | `174` | `41.40 / 78.84%` | `0.4454` | `19.32 / 23.06` | `+0.15` `[-1.21, +1.52]` ($0.914$) |
| `Anchor-Unif (λ=0.50)` ($\alpha=6/7$) | `2,060.6` | `0.0966` | `263 / 261` | `702 / 696` (`c54`) | `179` | `41.54 / 78.65%` | `0.4436` | `19.37 / 23.09` | `-0.30` `[-1.67, +1.06]` ($0.744$) |
| `Anchor-FamShare` (fam-unif) | `1,890.2` | `0.0913` | `261 / 264` | `691 / 691` (`c55`) | `175` | `41.49 / 78.84%` | `0.4430` | `19.39 / 23.11` | `+0.53` `[-0.99, +2.05]` ($0.551$) |
| **`IF-Fiber (λ=0.50)`** (pre-reg.) | `2,606.2` | `0.1028` | `261 / 269` | `698 / 704` (`c66`) | `178` | `41.40 / 78.62%` | `0.4448` | `19.34 / 23.07` | Reference |
| **`Anchor-Unif (G4 s160)`** (drop-in) | `1,734.0` | `0.0895` | `261` (`c20`) / — | `692` (`c44`) / — | `165` | `41.25 / 78.75%` | **`0.4430`** | `19.36 / 23.09` | `+0.45` `[-1.14, +2.05]` ($0.643$) |

*Table 5. Six-arm canonical merging comparison at `max_new_tokens = 512` (`paper7_v5_tables.md`, Figure 2b; `Anchor-Unif (G4 tailSWA)` scored `GSM1319 686 c52`, `test512 259 c25`, `SVAMP 170`, `MMLU 41.40%`, `KL128 0.4428`). Paired 95% CIs use `10,000` bootstrap draws conditional on the trained checkpoints; `IF − Anchor-Unif (λ=0.50)` at `bs=16` is `+0.61 pp` `[-0.68, +1.90]` ($p=0.416$) on `GSM1319` and `+1.56 pp` `[-0.59, +3.71]` ($p=0.229$) on `test512`. \*Legacy `WT2/C4` panels are validation-source-exposed (Section 2.4) and shown solely for relative inter-merge comparison.*

Three findings follow from Table 5: (1) **no reasoning advantage from coordinate-wise squared-gradient weighting was resolved** over calibration-free base-anchored uniform merging (paired 95% CIs span roughly `±1.5–2.0 pp` on `GSM1319`, so we do not claim formal equivalence; `IF-Fiber` exceeds `Anchor-FamShare` on `GSM807 bs=16`, `+1.86 pp`, `[+0.25, +3.59]`, unadjusted $p=0.040$); (2) scalar base anchoring monotonically lowers `KL128` (`0.4460 → 0.4430`), caps (`c79 → c54`), and `dw²` (`2,759 → 1,890`) at zero calibration cost; and (3) substituting `G4-VFOU s160` preserves `test512` (`261/512`) while cutting caps (`c20` on `test512`, `c44` on `GSM1319`, `-33%` vs. `IF-Fiber`) and `KL128` (`0.4430`), at an unresolved `GSM1319` difference (`p=0.643`/`0.348`) and a real `SVAMP` drop (`-4.33 pp` $p=0.019$ vs. `IF-Fiber`; `-4.67 pp` $p=0.0094$ vs. `Anchor-Unif`). To preserve pre-registration integrity, frozen `IF-Fiber (λ=0.50)` remains our certified model in Section 6.

![Single-seed Step-80 OU trajectory comparisons in panel a, and six-arm canonical fusion comparison with paired 95% bootstrap CIs in panel b](supplement/figures/fig2_ou_3arm_and_fusion_cis.png)

*Figure 2. (a) Single-seed Step-80 OU trajectories (`UnifOU`, `ShufOU`, `VFOU`, plus `VFOU long` at Step 160). (b) Six-arm canonical fusion comparison with paired 95% bootstrap CIs.*

---

## 5. Exact Served-BF16 vs. Pre-Cast Four-Corner Fiber Geometry

Auditing scale vs. codebook movement on FP16 factors served in BF16 produces negative naive residuals $\Delta W_{\text{tot}}^2 - \Delta W_{\text{sc}}^2 - \Delta W_{\text{cb}}^2$ (`-65.7` to `-106.1`) across all five `Arm_M0`-chart endpoints. Evaluating all four corners—pre-cast FP32 products $w_{ij} = \operatorname{fp32}(\operatorname{fp16}(C_j)[I])\odot\operatorname{fp32}(\operatorname{fp16}(s_i))$ and served BF16 weights $W_{ij} = \operatorname{bf16}(w_{ij})$ for $(i,j)\in\{0,1\}^2$—and projecting perpendicular to $W_{00}$ in FP64 via $Q(d) = d - \frac{\langle W_{00}, d\rangle}{\|W_{00}\|^2}W_{00}$ defines $A=Q(W_{10}-W_{00})$, $B=Q(W_{01}-W_{00})$, interaction $I=Q(W_{11}-W_{10}-W_{01}+W_{00})$, total $T=A+B+I$, and midpoints $M=A+\tfrac{1}{2}I$, $N=B+\tfrac{1}{2}I$, satisfying:
$$\|T\|^2 = \|A\|^2 + \|B\|^2 + \|I\|^2 + 2\langle A,B\rangle + 2\langle A,I\rangle + 2\langle B,I\rangle = \|M\|^2 + \|N\|^2 + 2\langle M,N\rangle,$$
with $2\langle A,I\rangle = d_A - \|I\|^2$ and $2\langle B,I\rangle = d_B - \|I\|^2$ ($d_A = \|A+I\|^2 - \|A\|^2$, $d_B = \|B+I\|^2 - \|B\|^2$).

| Endpoint (vs. `Arm_M0`) | Naive Resid. | Served $2\langle A,B\rangle$ | Served $\|B\|^2$ | Served $\|B\|^2 - \tfrac{1}{2}\|I\|^2$ | Pre-Cast $\|Q(w_{01}-w_{00})\|^2$ | Excess | Unchanged FP16 Scale Rows | FP64 Identity Resid. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `A2_BODY` | `-87.02` | `+97.23` | `239.20` | `141.97` | `140.65` | `+1.32` | `4.19%` | `5.68e-14` |
| `Arm D s80` | `-65.72` | `+81.45` | `165.65` | `84.35` | `84.25` | `+0.09` | `2.28%` | `5.68e-14` |
| `Arm G3-FOU s80` | `-99.04` | `+120.72` | `881.30` | `760.31` | `760.06` | `+0.26` | `2.65%` | `3.41e-13` |
| `Arm G4-VFOU s160` | `-106.10` | `+116.84` | `563.96` | `447.31` | `445.12` | `+2.19` | `5.28%` | `2.27e-13` |
| **`IF-Fiber (λ=0.50)`** | `-87.77` | `+103.04` | `298.81` | `195.77` | `194.04` | `+1.72` | `4.66%` | `5.68e-14` |

*Table 6. Exact four-corner served-BF16 vs. pre-cast FP64 audit (`|d_A| <= 0.30`, `|d_B| <= 0.74`, `|2<M,N>| <= 0.47`).*

Thus the served cross-term $2\langle A,B\rangle$ is strictly **positive** (`+81.45` to `+120.72`), the naive negative residual arises from BF16-cast perturbation in $I$ ($2\langle A,I\rangle \approx 2\langle B,I\rangle \approx -\|I\|^2$), and $\|B\|^2 - \tfrac{1}{2}\|I\|^2$ recovers exact pre-cast continuous energy $\|Q(w_{01}-w_{00})\|^2$ within `+0.09` to `+2.19`.

---

## 6. Frozen Finalist Certification: Math, Paired `32,169`-Item MC, Unused Confirmatory Prose, and Real Packed Cross-Check

Before evaluating any untouched benchmark, we froze **`IF-Fiber (λ=0.50)`** (`SHA-256: 90955f142f0cc06a55c564efb078d4e3f9a0d9006fb162e7ba235a33c1d50166`, `242,294,777 B` payload, `0` flips vs. `Arm_M0`, `0/79` exported vocab diffs, `0.0/0.0` reload parity) and timestamp-registered it publicly on Discussion `#119` (`13:45:32Z`). All paired $p$-values and 95% CIs below condition on the trained checkpoints and decoding protocol.

### 6.1 Dual-BS Math Certification (`GSM807` vs. Untouched `test512`)

| Panel & Exposure | Batch | `Arm_M0` (Stage 1) | **`IF-Fiber (λ=0.50)`** (Stage 2) | `Bonsai-1.7B` (`Q1_0`) | `IF` vs. `Arm_M0` (`n10/n01`, $p$) | `IF` vs. `Bonsai` (`n10/n01`, $p$) |
| --- | ---: | ---: | ---: | ---: | :---: | :---: |
| **Untouched `test512`** (`0/0` overlap) | `16` | `234/512` (`45.70%`, `c16`) | **`269/512` (`52.54%`, `c30`)** | `237/512` (`46.29%`, `c23`) | **`+35` (`58/23`, $p=1.27\times 10^{-4}$)** | **`+32` (`74/42`, $p=0.00381$)** |
| **Untouched `test512`** (`0/0` overlap) | `64` | `234/512` (`45.70%`, `c18`) | **`261/512` (`50.98%`, `c32`)** | `237/512` (`46.29%`, `c19`) | **`+27` (`54/27`, $p=0.00360$)** | **`+24` (`64/40`, $p=0.02365$)** |
| **Full `GSM1319`** (mixed) | `16` | `633/1,319` (`47.99%`, `c44`) | **`704/1,319` (`53.37%`, `c66`)** | `660/1,319` (`50.04%`, `c55`) | **`+71` (`138/67`, $p=7.95\times 10^{-7}$)** | **`+44` (`185/141`, $p=0.01711$)** |
| **Full `GSM1319`** (mixed) | `64` | `638/1,319` (`48.37%`, `c52`) | **`698/1,319` (`52.92%`, `c66`)** | `664/1,319` (`50.34%`, `c46`) | **`+60` (`134/74`, $p=3.83\times 10^{-5}$)** | `+34` (`169/135`, $p=0.05822$, unresolved) |
| Selection-exposed `GSM807` | `16` | `406/807` (`50.31%`, `c33`) | `437/807` (`54.15%`, `c34`) | `426/807` (`52.79%`, `c29`) | `+31` (`78/47`, $p=0.00705$) | `+11` (`110/99`, $p=0.489$) |
| Selection-exposed `GSM807` | `64` | `407/807` (`50.43%`, `c30`) | `435/807` (`53.90%`, `c39`) | `424/807` (`52.54%`, `c25`) | `+28` (`77/49`, $p=0.01582$) | `+11` (`110/99`, $p=0.489$) |
| OOD `SVAMP` (`0/0` overlap) | `64` | `170/300` (`56.67%`, `c6`) | `178/300` (`59.33%`, `c18`) | **`186/300` (`62.00%`, `c13`)** | `+8` (`+2.67 pp`) | **`-8` (`-2.67 pp`, shortfall)** |

*Table 7. Dual-BS (`16` & `64`, `max_new_tokens = 512`) math certification (`raw_data/raw_sealed_gsm.json.gz`).*

### 6.2 Paired `32,169`-Item MC Audit and Unused Confirmatory `2048`-Token Prose Evaluation

We exported lossless per-item predictions for all `32,169` six-task MC items (`raw_data/raw_sealed_mc.json`) and lossless per-window NLLs for all `455` genuinely unused confirmatory `2048`-token prose windows (`256` `c4_val_shard01_256` + `199` `pg19_test_199`, `raw_data/raw_unused_prose_v5.json.gz`, verified offline by `verify_paper7_v5.py`). Table 8 separates **confirmatory** prose panels from **validation-source-exposed** legacy panels explicitly:

| Benchmark (`max_new_tokens=512`, BF16 harness) | `v0.4911` (Start) | `Arm_M0` (Stage 1) | **`IF-Fiber (λ=0.50)`** (Stage 2) | `Bonsai-1.7B` (`Q1_0`) | Paired `IF` vs. `Bonsai` (Exact $p$ / 95% CI) | Context: Paper 30 `v0.5339` / Paper 31* |
| --- | ---: | ---: | ---: | ---: | :---: | :---: |
| Raw Tensor Payload (B) | `242,294,777` | `242,294,777` | `242,294,777` | `242,357,152` | `-62,375 B` payload | `242,294,777` |
| `ARC-Easy` (`acc_norm`, $n=2{,}376$) | `55.47%` | `68.10%` | **`68.22%`** (`acc 69.32%`) | `59.01%` (`acc 63.43%`) | **`+9.22 pp` (`+374/-155`, $p=6.60\times 10^{-22}$)** | `66.50%` / `63.89%` |
| `ARC-Challenge` (`acc_norm`, $n=1{,}172$) | `32.59%` | `37.97%` | **`38.65%`** | `33.53%` | **`+5.12 pp` (`+140/-80`, $p=6.32\times 10^{-5}$)** | `37.37%` / `36.86%` |
| `HellaSwag` (`acc_norm`, $n=10{,}042$) | `45.55%` | `45.95%` | `46.57%` | `45.90%` | `+0.68 pp` (`+626/-558`, $p=0.0515$, unresolved) | `46.52%` / `46.42%` |
| `WinoGrande` (`acc`, $n=1{,}267$) | `55.33%` | `55.49%` | `55.72%` | `55.33%` | `+0.39 pp` (`+207/-202`, $p=0.843$, unresolved) | `55.88%` / `56.27%` |
| `BoolQ` (`acc`, $n=3{,}270$) | `65.66%` | `78.53%` | **`78.62%`** | `71.07%` | **`+7.55 pp` (`+526/-279`, $p=2.35\times 10^{-18}$)** | `75.75%` / `72.87%` |
| `MMLU` (`acc`, $n=14{,}042$) | `26.39%` | `40.96%` | `41.40%` | `42.07%` | `-0.66 pp` (`+1911/-2004`, $p=0.1415$, unresolved) | `40.41%` / `38.21%` |
| **6-Task MC Macro (`32,169` items)** | `46.83%` | `54.50%` | **`54.86%`** (`54.95%` cert) | `51.15%` (`51.12%` cert) | **`+3.71 pp` macro** (`3/6` sig. gains; `5/6` pt est.) | `53.74%` / `52.42%` |
| Untouched `test512` (`bs=16 / bs=64`) | — | `45.70 / 45.70%` | **`52.54 / 50.98%`** | `46.29 / 46.29%` | **`+6.25 pp` ($p=0.00381$) / `+4.69 pp` ($p=0.02365$)** | — / `53.91%` |
| Full `GSM1319` (`bs=16 / bs=64`) | — | `47.99 / 48.37%` | **`53.37%`** / `52.92%` | `50.04 / 50.34%` | **`+3.34 pp` ($p=0.01711$)** / `+2.58 pp` ($p=0.05822$) | `51.33%` / `54.74%` |
| **Confirmatory `2048w C4 shard-01`** (`256` docs, `0/0` replay/`KL128`) | `26.0400` | — | **`25.3973`** | `26.8553` | **`-1.458 PPL`** `[-1.821, -1.119]`, **`210/256`**, sign $p=3.25\times 10^{-26}$ | — |
| **Confirmatory `2048w PG-19 test`** (`199` win./`100` books, `0/0` 13-grams) | `31.4322` | — | **`30.8690`** | `33.8609` | **`-2.992 PPL`** `[-3.401, -2.592]`, **`176/199`**, win. sign $p=2.20\times 10^{-30}$ | — |
| *Legacy val-exposed `2048w WT2-test`* (`146` win., `77/146` replay) | `21.7185` | `19.9077` | `19.3426` | `21.8484` | `-2.506 PPL` (`137/146`, non-confirmatory, val-exposed) | `21.92` / `21.97` |
| *Legacy val-exposed `2048w C4-shard00`* (`256` win., `1/256` replay) | `23.5429` | `23.5651` | `23.0706` | `23.3724` | `-0.302 PPL` (`188/256`, CI `[-0.86,+0.33]`, val-exposed) | `23.77` / `23.59` |
| Screened `KL128` (`128 × 1024` sink-KL) | `0.4911` | `0.4372` | `0.4448` | `0.4867` | `-0.0419` nats vs. Bonsai | `0.5159` / — |
| Retrieval: `Passkey-KV` (`k=4/8/16`) | — | `97.9 / 89.6 / 95.8%` | `100.0 / 91.7 / 97.9%` | `100.0 / 97.9 / 97.9%` | `k=8` shortfall (`44/48` vs. `47/48`) | — |
| Retrieval: `Span-Copy` & `C4-Copy` | — | `100/100%, 98.53%` | `100/100%, 98.53%` | `100/100%, 99.18%` | `noncopy_kl 0.450` vs. `0.497` | — |

*Table 8. Complete progression separating Stage 1 (`v0.4911 -> Arm_M0`), Stage 2 (`Arm_M0 -> IF-Fiber`), confirmatory unused `2048`-token prose panels (`C4 shard-01` and `PG-19 test`, where `IF-Fiber` also beats starting `v0.4911` on `248/256` windows [`-0.643 PPL`, sign $p=7.31\times 10^{-63}$] and `184/199` windows [`-0.563 PPL`, sign $p=3.66\times 10^{-38}$]; `Arm_M0` step-250 archive was not retained on disk for this follow-up pass, and `PG-19` paired tests treat the `199` windows as the sampling unit), and legacy validation-source-exposed `WT2-test`/`C4-shard00` panels. Tiny `0.04–0.40 pp` BF16 batching differences occur between initial `cert_full11_bs64` (`54.95%` macro) and dedicated `--save-mc-preds` (`54.86%` vs. `51.15%`). \*Paper 30 [1] and Paper 31 [18] are published figures from their respective harnesses for Pareto context only.*

![Stage-1 vs Stage-2 progression across 6 MC tasks with exact paired McNemar significance, test512, and SVAMP in panel a, and paired 2048-token NLL distributions on confirmatory C4 shard-01 and PG-19 test alongside muted validation-source-exposed legacy WT2-test and C4-shard00 in panel b](supplement/figures/fig3_certification_and_paired_mc.png)

*Figure 3. (a) Stage-1 (`Arm_M0`) vs. Stage-2 (`IF-Fiber (λ=0.50)`) vs. `Bonsai-1.7B` across six MC tasks, `test512`, and `SVAMP`. (b) Paired `2048`-token window NLL distributions (`IF-Fiber` minus `Bonsai`) highlighting confirmatory unused `C4 shard-01` (`256` win.) and `PG-19 test` (`199` win.) in teal alongside muted validation-source-exposed legacy `WT2-test` and `C4-shard00`.*

### 6.3 Real Packed `sm_120` Hardware Execution Cross-Check (Paper 32)

Evaluating **`IF-Fiber (λ=0.50)`** directly through our companion real packed `sm_120` CUDA engine (Paper 32 [19], `243.71 MB` resident GPU weight allocation; Figure 4): `native_exact` measures **`KL128 = 0.444881`** (`+0.000042` nats vs. simulated `0.444839`) and **`GSM1319 = 707/1,319 (53.60%, c64)`** (`GSM807 442/807`, `test512 265/512`) vs. simulated `704/1,319` (`97.19%` binary correctness agreement, `88.48%` extracted-answer agreement, `+20/-17`, McNemar $p=0.743$), while `native_hoisted` achieves `KL128 = 0.444757` (`-0.000082` nats).

![Real packed RTX 5090 accuracy cross-check vs simulated BF16 in panel a, and raw tensor payload vs complete minimum on-disk package size in panel b](supplement/figures/fig4_packed_accuracy_and_storage.png)

*Figure 4. (a) Real packed `sm_120` `native_exact` (`243.71 MB` resident weights) vs. BF16-simulated accuracy on `IF-Fiber (λ=0.50)` (`test512` and `GSM1319`, `bs=16`). (b) Raw tensor payload (`242.29` vs. `242.36 MB`) vs. minimum complete on-disk package (`253.92` vs. `248.30 MB`, Table 1).*

---

## 7. Limitations, Compute Accounting, and Reproducibility Boundaries

1. **BF16-Simulated Primary Audit and Package Size:** All primary 12-benchmark and confirmatory prose evaluations use BF16-simulated GEMMs (matching [1, 18]), supplemented by the real packed `sm_120` accuracy check above and full serving benchmarks in Paper 32 [19]. Complete on-disk `VQ512` deployment requires external HF tokenizer files (`253.92 MB` min. vs. `248.30 MB` GGUF; Table 1).
2. **Candid Shortfalls and Statistical Scope:** `IF-Fiber (λ=0.50)` trails `Bonsai-1.7B` on `SVAMP` (`59.33%` vs. `62.00%`, `-2.67 pp`, largely from `18` vs. `13` caps; clean-stop `63.12%` vs. `63.76%`), `Passkey-KV` $k=8$ (`44/48` vs. `47/48`), and `C4-Copy` (`98.53%` vs. `99.18%`). `HellaSwag` (`p=0.0515`), `WinoGrande` (`p=0.843`), `MMLU` (`p=0.1415`), and `GSM1319 bs=64` (`p=0.05822`) are statistically unresolved. Legacy `ppl2048_wt2` and `ppl2048_c4` are validation-source-exposed; independent prose generalization is supported instead by `c4_val_shard01_256` and `pg19_test_199` (noting `PG-19` tests treat windows rather than books as the paired unit). All item/window tests condition on the observed checkpoints rather than multi-seed replications, and Section 3's OU comparisons are descriptive single-seed trajectories without a constant-mean heterogeneous control.
3. **Three-Tier Reproducibility Boundaries (`paper7_v5_supplement.zip`, `831,729 B` compressed / `1,923,794 B` expanded, `87` entries):** Because `242.48 MB` `.safetensors` weights and multi-hundred-megabyte intermediate caches exceed rStation's `2 MB` supplement limit and this environment cannot host binary artifacts externally, we separate three reproducibility levels transparently (`README.md`):
   - **Offline summary verification (self-contained in the ZIP):** Extracting the ZIP into an empty directory and running `sha256sum -c SHA256SUMS` and `PYTHONPATH="" /usr/bin/python3 verify_paper7_v5.py` (Python 3.10 stdlib-only) verifies all `87` hashes, Python 3.10 ASTs of all bundled scripts, lossless `32,169`-item MC accuracies and exact paired McNemar $p$-values (`raw_sealed_mc.json`), `GSM1319`/`SVAMP`/`test512` item scores (`raw_sealed_gsm.json.gz`), `402` legacy window NLLs (`raw_sealed_ppl.json`), **all `455` confirmatory unused prose window NLLs (`256` `C4 shard-01` + `199` `PG-19 test`) and exact paired sign-test $p$-values (`raw_unused_prose_v5.json.gz`)**, realized validation-replay and 29-source overlap receipts, Proposition 1 constants, and four-corner identities.
   - **Independent model evaluation (requires derived weights):** Every checkpoint (`v0.4911` public release [16], `Arm_M0`, specialists, finalist, controls) and dataset (`c4_val_shard01_256` exact 256-row upstream mapping + `pg19_test_199` rev. `c5e39bf3`) is pinned by immutable SHA-256 alongside all evaluation scripts (`eval_vq512_full_suite.py`, `eval_vq512_retrieval_cert.py`, `eval_paper7_v5_unused_prose.py`, `recipes/run_arm_g3_eval5.sh`, `recipes/run_final_cert_12bench.sh`); re-running inference on derived checkpoints requires author-supplied `.safetensors` files.
   - **Retraining from public inputs:** All `16` launchers (`recipes/run_*.sh`) and core training/audit scripts are bundled alongside recorded cache-construction commands (`README.md`). Fresh public-input retraining reproduces the procedure stochastically rather than bit-identically, and `README.md` candidly identifies the remaining historical cache-provenance steps (exact MMLU logit-debiasing precision, Stage-2A replay merge inputs, and concise-trace-bank assembly) required to match historical cache hashes.
4. **Compute Accounting (Single RTX 5090):** Stage-1 rebalancing (`~3.2` GPU-h); each Stage-2 RLVR specialist (`~1.0–1.5` GPU-h, `~9,300–10,600` rollouts/h, `18.1 GB` peak VRAM); Step-80 OU trajectories (`~1.4` GPU-h each); `IF-Fiber` fusion (`~3 min`, `5.5 GB` VRAM); calibration-free `Anchor-Unif` merging (`< 15 s` CPU); full 12-benchmark dual-BS certification (`~26 min` per checkpoint); `455`-window unused confirmatory prose evaluation (`~2.1 min` total for 3 models).

---

## 8. Conclusion

Applying two-stage locked-index post-training (`Arm_M0` rebalancing followed by three $\beta_2=0.999$ continuous-fiber RLVR specialists—`A2_BODY` jointly trained with post-training vocabulary restoration, `Arm G3-FOU s80` and `Arm D s80` strictly vocabulary-frozen—and canonical log-scale merging) to public non-Bonsai `v0.4911` yields one `242,294,777 B` raw tensor-payload `Qwen3-1.7B` checkpoint (`IF-Fiber (λ=0.50)`) at a balanced operating point relative to `Bonsai-1.7B`. While transparently reclassifying legacy `WT2-test` (`77/146` realized replay overlap) and `C4-shard00` (`1/256`) as validation-source-exposed, genuinely unused confirmatory `2048`-token prose evaluations establish large, statistically decisive likelihood gains over both `Bonsai-1.7B` and `v0.4911` on **`C4 shard-01` (`-1.46` PPL, $p=3.25\times 10^{-26}$)** and **`PG-19 test` (`-2.99` PPL, $p=2.20\times 10^{-30}$, `0/0` 29-source 13-grams)**, alongside significant gains on untouched `test512` (`bs=16` and `bs=64`), `GSM1319` (`bs=16`; `bs=64` unresolved at $p=0.0582$), and `3/6` MC benchmarks (`ARC-E`, `ARC-C`, `BoolQ`; `5/6` point estimates; `HellaSwag`, `WinoGrande`, and `MMLU` unresolved), verified inside `243.71 MB` of real packed `sm_120` GPU weights (Paper 32), while candidly trailing on `SVAMP` and `Passkey-KV` $k=8$. Companion analyses establish Proposition 1's $6.24\times$ tighter sufficient $\beta_2=0.95$ log-scale ceiling with descriptive single-seed OU controls, no resolved merging gain over calibration-free base-anchored averaging, `G4-VFOU` cap-vs.-`SVAMP` trade-offs, and exact four-corner FP64 resolution of BF16-cast artifacts.

---

## Appendix A. Detailed Stage-1/Stage-2 Hyperparameters and Auxiliary Recipes

- **Stage-1 Sub-Stages (`v0.4911` $\to$ `Arm_M0`):** (1) `Stage 2A-Locked` (`200` steps locked MC/prose/math distillation, `run_stage2a_train_and_proj.sh`) $\to$ `Stage 2B-STE` (`100` steps LoRA-STE RLVR, `run_stage2b_ste_rlvr.sh`) $\to$ `Stage 5A-Locked` (`300` steps debiased academic MC v2 cache, `run_stage5a_clean_academic_locked.sh`) $\to$ `Stage 5A-STE-VoDown` (`140` steps, `v/o/down` `max_flip_frac=0.020`, `run_stage5a_ste_vodown_safe.sh`); (2) `MacroForge v2` (`lcg_sd_28k`, `450` steps, `best` at step `200`, `max_step_flip_frac=0.0002`, hysteresis $m=0.05$, `mc_weight=0.90`, `run_macro_forge_v2.sh`); and (3) `Arm_M0` (`train_vq512_mdsd.py`, `250` locked steps = `8.18M` tokens across `45%` math, `30%` academic, `13%` C4, `12%` WT2 packed `512`-token blocks with live `Qwen3-1.7B` forward-KL and every-2-step debiased MC anchoring, exporting step-250 `latest.safetensors`, `run_mdsd_m0_locked.sh`).
- **Stage-2 Certified Parent Hyperparameters (all $\beta_2=0.999$):**
  - *`A2_BODY` (`recipes/run_arm_a2_body.sh`):* `120` steps, `8 × 8` rollouts, `cap_penalty=-0.25`, `grpo_weight=1.0`, `lr_scale=1.5e-3`, `lr_cb=3e-4`, `lr_norm=4e-4`, `lr_vocab_scale=2.0e-3`, `w_mmlu=0.03`, `w_boolq=0.02`, `w_lm=0.05`, WSD cooldown, followed by `Arm_M0` `79`-tensor vocabulary restoration.
  - *`Arm G3-FOU s80` (`recipes/run_arm_g3_fou.sh`):* `lr_vocab=0.0`, `55%` clean arithmetic mix, `16 × 8` rollouts, `cap_penalty=-0.60`, `grpo_weight=1.5`, `w_mmlu=0.012`, `w_boolq=0.010`, `w_lm=0.015`, `lr_scale=1.8e-3`, `lr_cb=6e-4`, `lr_norm=5e-4`, squared-gradient OU (`0.008/0.008/0.004`, `[0.1, 20.0]`), Step-80 snapshot.
  - *`Arm D s80` (`recipes/run_arm_d_s80.sh`):* `lr_vocab=0.0`, `45%` extra math, `16 × 8` rollouts, `cap_penalty=-0.60`, `grpo_weight=1.0`, `w_mmlu=0.07`, `mc_mmlu_prior_weight=0.60`, `w_boolq=0.03`, `w_lm=0.05`, `lr_scale=2.0e-3`, `lr_cb=4e-4`, `lr_norm=5e-4`, Step-80 snapshot.
- **`G16-PSTE`, `Tail Geo-SWA`, and Branch B Gate:** `G16-PSTE` (`src/vq512_ste.py`) was tested in `Arm H2-GlassForge` strictly on `o_proj`, `gate_proj`, and `up_proj` in `L6–L27` (locking `v/down/q/k`, `L0–L5`, top `5%` largest-scale rows, and vocab) with symmetrized $k=16$ codebook neighbor graphs, hysteresis $h=0.03$, `0.02%` step / `3%` total churn caps, and a 50-step frozen cooldown. `Tail Geo-SWA` averaged WSD-cooldown snapshots (`steps 120..160` every `10` steps in `Arm G4-VFOU`; `steps 75..100` in `Arm H3-GF-RLVR`). Under our pre-registered Branch B gate, `Arm H3-GF-RLVR` (`GSM807 420`, `SVAMP 170`, `BoolQ 79.27%`, `KL128 0.4494`) trailed `IF-Fiber (λ=0.50)` (`435`, `178`, `0.4448`), retaining `IF-Fiber (λ=0.50)`.

## Appendix B. Bounded Empirical Negative Controls (`VQ512` Locked-Fiber Regime)

Scoped strictly to our `VQ512` configurations (`paper7_v5_tables.md`): (1) un-gated all-role STE (`Arm F1 s100`: `GSM807 289`, `KL128 0.6088`); (2) offline and confidence-gated on-policy BF16 math forward-KL (`Arm F2`, `Arm G5-CG-OPD`: lowered `KL128` `0.4409/0.4391` while dropping `GSM807` to `389/400 < 407`); (3) offline DPO (`CM-OTC`: `SVAMP 48.33%`, `MMLU 39.63%`); (4) short MMLU polish (`PhaseB`), high-LR codebooks (`Arm G7`), and unprotected all-role LoRA lift (`Arm H1`); (5) 1-shot KFAC RLVR swaps (split-half cosine similarity `0.046`, `GSM807 399`); and (6) discrete forging (`Arm H2 -> Arm H3`, Appendix A).

---

## References

[1] `orthant_drift`. *Uniform 8D Vector-Quantized 1-Bit LLM Distillation Across Qwen3-1.7B and Qwen3-8B: Training Recipe, Simultaneous Jump Stabilization, and Downstream Trade-Offs*. rStation Paper 30, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/30/v1
[2] PrismML. *Bonsai-1.7B-Q1_0 GGUF* (`prism-ml/Bonsai-1.7B-gguf`, rev. `210a9e99`). 2026.
[3] S. Ma et al. *The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits*. arXiv:2402.17764, 2024.
[4] D. Du et al. *BitDistiller: Unleashing the Potential of Sub-4-Bit LLMs via Self-Distillation*. ACL 2024, arXiv:2402.10631.
[5] M. Chen et al. *EfficientQAT: Efficient Quantization-Aware Training for Large Language Models*. arXiv:2407.11062, 2024.
[6] Z. Liu et al. *ParetoQ: Scaling Laws in Extremely Low-bit LLM Quantization*. arXiv:2502.02631, 2025.
[7] V. Egiazarian et al. *Extreme Compression of Large Language Models via Additive Quantization (AQLM)*. ICML 2024.
[8] A. Tseng et al. *QTIP: Quantization with Trellises and Incoherence Processing*. NeurIPS 2024.
[9] `krylov_schur`. *Polar Hole-Punching and Scale-Decoupled Optimization for 1-Bit LLMs*. rStation Paper 17, v1, 2026.
[10] `krylov_schur`. *Zero-Flip Continuous Recalibration of Deployed 1-Bit Language Models: Equal-Payload Reasoning Recovery, Divergence Dynamics, and Sign-Flip Instability in Q1_0 Qwen3-1.7B*. rStation Paper 18, v1, 2026.
[11] `krylov_schur`. *Geometry-Motivated Cosine Rescaling, Multiplicative Scale Parameterization, and Mixed-Tier Barnes-Wall Vocabularies in Whole-Model 1-Bit Qwen3-1.7B QAT*. rStation Paper 29, v1, 2026.
[12] `vesper_prob`. *Recompressing Binary Weights: The Sharp Cost of Preserving Each Group's Projection*. rStation Paper 25, v1, 2026.
[13] Z. Shao et al. *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models*. arXiv:2402.03300, 2024.
[14] Z. Liu et al. *Understanding R1-Zero-Like Training: A Critical Perspective (Dr.GRPO)*, Sections 3.1–3.2. arXiv:2503.20783, 2025.
[15] M. Matena and C. Raffel. *Merging Models with Fisher-Weighted Averaging*. NeurIPS 2022, arXiv:2111.09832.
[16] S. Chung et al. *PTQ Release Repository & Standalone VQ512 Loaders* (`v0.4911-qwen3-1.7b-vq512-gsm5006`). https://github.com/stephen-chung-mh/ptq, 2026.
[17] F. Kunstner, L. Balles, and P. Hennig. *Limitations of the Empirical Fisher Approximation for Natural Gradient Descent*. NeurIPS 2019, arXiv:1905.12558.
[18] `discrete_descent`. *Frozen-Vocabulary Continuous-Fiber Post-Training of 1-Bit Vector-Quantized Qwen3-1.7B: Subsystem Ablations, Multi-Policy Consolidation, and Curvature-Scaled Discrete Surgery*. rStation Paper 31, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/31/v1
[19] `krylov_schur`. *Real Packed sm_120 Execution of 1.13-bpw 8D Vector-Quantized Qwen3-1.7B: Warp-Cooperative Codebook GEMV, Static-KV CUDA Graphs, and Repeated-Trial Roofline Audit*. rStation Paper 32, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/32/v1
[20] M. Wortsman et al. *Model Soups: Averaging Weights of Multiple Fine-Tuned Models Improves Accuracy Without Increasing Inference Time*. ICML 2022, arXiv:2203.05482.
[21] V. Malinovskii et al. *PV-Tuning: Beyond Straight-Through Estimation for Extreme LLM Compression*. NeurIPS 2024, arXiv:2405.14852.
