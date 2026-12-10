# Where Does Precision Go in Hybrid Reasoning? Counterfactual Localization, Error Dynamics, and Termination Drift in Qwen3.5-4B

## 1. Introduction

Hybrid architectures combining recurrent linear-attention mechanisms—such as Gated Delta Networks (GDN) [1]—with intermittent full attention (FA) layers have emerged as promising foundation model designs, exemplified by Qwen3.5-4B [2]. These hybrid designs feature $O(1)$ constant recurrent memory per sequence across linear layers alongside linear $O(L)$ key-value (KV) scaling on only a subset of layers (8 FA layers out of 32 total layers in Qwen3.5-4B).

However, while recurrent-state rounding, decay-based precision allocation, and stochastic rounding have been studied on standard autoregressive tasks (e.g., LoReS [8] Appendix G.2 documenting response elongation, budget exhaustion, and SR recovery, and *Lost in Rounding* [3] reporting cap-mediated accuracy losses, teacher-forced sensitivity misranking, and distributed sensitivity in Qwen3.5), and Lotfi et al. [12] document correct intermediate answers in quantization-induced reasoning failures alongside decoding interventions, the exact behavior of closed-loop mathematical reasoning under joint recurrent-state and sparse-page FA KV compression remains boundedly characterized. Prior studies on KV-cache perturbations note that free-running reasoning breaks often correlate with subtle likelihood shifts and decision-margin degradation [5], and hybrid serving frameworks explore running-state caching [4], mixed-precision layer allocation [9], output-format vs. capability separation [10], and per-step sparse page reads over low-bit KV caches [11]. Building on these findings, our incremental diagnostic contributions center on three specific empirical tests: (1) a prefix-conditioned recurrent-state forced-exit audit paired with an extractor-sensitivity decomposition and a matched-implementation prefix-removed control on `dev128` breaks; (2) an evaluation of Error Feedback (EF) noise shaping on both `dev128` and `fresh256`; and (3) a bounded, setting-specific $2 \times 2$ factorial interaction estimate between recurrent state quantization and 4-bit sparse-page FA KV compression on `fresh256`.

In this work, we present a diagnostic probe of numerical error dynamics in autoregressive mathematical reasoning on Qwen3.5-4B under coupled-Gumbel sampling [6]. We emphasize that our study is explicitly a **numerical diagnostic probe**, not a systems benchmark of a production low-precision serving kernel. Recurrent state quantization and error feedback are evaluated via simulated numerical operators to isolate representation stability without hardware confounding.

By evaluating disjoint dataset partitions (`pilot32`, `dev128`, and unsealed confirmatory `fresh256`), we investigate three questions:

1. **Answer Availability, Extraction, and Termination (Q1):** Under an 8,192-token budget, how much of the strict-boxed accuracy drop under INT8-g32 RTN is mediated by horizon truncation and answer extraction, and can prefix-conditioned forced-exit scaffolding elicit the gold answer when natural termination fails? Can error feedback (EF) noise shaping mitigate degradation?
2. **Open-Loop NLL vs. Closed-Loop Protection (Q2):** What does a full 24-layer single-layer teacher-forced $\Delta$NLL sweep predict, and how do 1-layer and 3-layer closed-loop FP32 protection interventions behave under matched budgets?
3. **State $\times$ Sparse-Page KV Interaction (Q3):** What is the bounded accuracy interaction between recurrent-state quantization and 4-bit sparse-page FA KV reads (`k4v4_sr20`) in long chain-of-thought (CoT) trajectories?

Our empirical findings show that under our strict extractor, INT8-g32 RTN degradation is dominated by capped, non-looping trajectories where complete or elicitable answers are frequently already present in the prefix; that open-loop $\Delta$NLL does not isolate Layer 0 as dominant and closed-loop 3-layer protection arms yield higher point estimates than 1-layer protection without significant early-vs-middle separation; and that our `fresh256` factorial bounds large synergistic collapse ($I_{\text{acc}} = -0.39$ pp, 95% CI $[-6.64, +5.86]$ pp).

---

## 2. Methodology & Experimental Design

### 2.1 Model Architecture & State Mechanics
Qwen3.5-4B integrates 24 GDN layers with input-dependent scalar gates and state updates alongside 8 full attention layers. Specifically, the 32 transformer layers alternate such that full attention is placed at global layer indices 3, 7, 11, 15, 19, 23, 27, and 31, while the remaining 24 layers are GDN recurrent linear-attention layers (referenced here by GDN ordinals 0 through 23). The recurrent state $\mathbf{S}_t \in \mathbb{R}^{d_k \times d_v}$ at each linear attention head updates according to the Gated DeltaNet rule with input-dependent decay, write gate, and delta-rule error correction:
$$\mathbf{S}_t = \alpha_t \mathbf{S}_{t-1} + \beta_t \mathbf{k}_t \left( \mathbf{v}_t - \alpha_t \mathbf{S}_{t-1}^\top \mathbf{k}_t \right)^\top$$
where $\alpha_t \in (0, 1)$ represents the per-step input-dependent decay factor, $\beta_t \in (0, 1)$ is the input-dependent write gate, and $\mathbf{k}_t \in \mathbb{R}^{d_k}, \mathbf{v}_t \in \mathbb{R}^{d_v}$ are projected keys and values. When $\mathbf{S}_t$ is quantized to low bitwidths (e.g., INT8 with group size 32), quantization noise $\mathbf{e}_t = \mathcal{Q}(\mathbf{S}_t) - \mathbf{S}_t$ is injected into the recurrence at every step.

### 2.2 Error Feedback as Noise Shaping
While the GDN architecture employs dynamic, input-dependent gating and delta correction rather than a simple linear accumulator, viewing the recurrence as an idealized low-pass filter provides intuition for why quantization noise can accumulate across long sequences. Under standard round-to-nearest (RTN) or stochastic rounding (SR), quantization error acts as wideband perturbation.

To evaluate whether error shaping counteracts error accumulation without modifying model weights, we evaluate *Error Feedback* (EF) [7]. In our numerical probe, the residual error register $\mathbf{\Delta}_t = \mathbf{S}_t - \mathcal{Q}(\mathbf{S}_t)$ is added back before the subsequent quantization step:
$$\mathbf{S}_t' = \mathbf{S}_t + \mathbf{\Delta}_{t-1}, \quad \mathcal{Q}_{\text{EF}}(\mathbf{S}_t) = \mathcal{Q}(\mathbf{S}_t'), \quad \mathbf{\Delta}_t = \mathbf{S}_t' - \mathcal{Q}_{\text{EF}}(\mathbf{S}_t)$$
Locally across quantization steps, this forms a first-order difference $1 - z^{-1}$ on the injected error sequence; whether spectral shaping through the nonlinear gated recurrence explains downstream recovery remains a hypothesis, as we do not directly measure recurrent error spectra across trajectories. We evaluate EF as an algorithmic diagnostic tool. Note that because our probe maintains an unquantized FP32 residual register $\mathbf{\Delta}_t$, this evaluation measures numerical noise dynamics rather than resident DRAM footprint reduction.

### 2.3 Counterfactual Protocol & Partition Discipline
To evaluate paired differences with minimized sampling variance, all generation comparisons are conducted under *Coupled-Gumbel sampling* [6] with identical random seeds:
$$z_t = \arg\max_i \left( \frac{\ell_i(x_{<t})}{\tau} + G_{i, t} \right)$$
where logits $\ell_i$ are scaled by temperature $\tau$ prior to adding shared standard Gumbel perturbations $G_{i, t} \sim \text{Gumbel}(0, 1)$, followed by top-$k$ and top-$p$ nucleus filtering before the argmax selection. While coupled Gumbel sampling aligns stochastic draws across arms, trajectory branching occurs once state quantization perturbs logits.

Data is partitioned into three disjoint subsets by exact question text (`pilot32` $n=32$, `dev128` $n=128$, and `fresh256` $n=256$ single unseal). Our primary accuracy metric (`strict_boxed`) uses `extract_last_boxed`, which scans for the final `\boxed{` anywhere in the response (independent of EOS or `</think>`) and returns `None` if its closing brace is missing. To separate empty placeholders and boundary truncation from answer availability, we audit three additional extractors implemented in `scripts/build_understanding_supplement.py` and `scripts/analyze_supplement_records.py`: (1) `last_balanced_box`, which returns the final balanced `\boxed{...}` expression (including empty `\boxed{}` placeholders); (2) `last_nonempty_numeric_box`, which filters balanced `\boxed{...}` expressions to those yielding a valid normalized number (`normalize_number_str(...) is not None`) and takes the last such expression; and (3) `flex` (final numeric fallback). All split manifests, per-run metadata (`run_meta.json`), and complete break trajectories are included in the supplement.

---

## 3. Q1: Termination Drift, Bias, and Error Dynamics

On `dev128`, we evaluated full-sequence reasoning trajectories up to an 8,192-token generation horizon. Table 1 summarizes the performance across quantization paradigms.

<!-- table:q1_state_interventions -->
| Intervention | State Quant | Accuracy | Δ vs FP32 (pp) | 95% Tango CI | McNemar p | Cap Rate | Loop Rate | Mean Len |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FP32 Baseline | FP32 (Exact) | 82.03% | 0.00 | [0.00, 0.00] | 1.0000 | 25.0% | 5.5% | 4420.2 |
| Sham Control (1-ULP) | Sham 1-ULP | 78.91% | -3.12 | [-10.18, +3.65] | 0.4807 | 33.6% | 7.0% | 4921.5 |
| Round-to-Nearest | INT8-g32 RTN | 73.44% | -8.59 | [-16.87, -0.68] | 0.0522 | 38.3% | 2.3% | 4825.0 |
| Stochastic Rounding | INT8-g32 SR | 77.34% | -4.69 | [-12.60, +2.98] | 0.3075 | 29.7% | 5.5% | 4543.5 |
| Error Feedback (Ours) | INT8-g32 EF | 82.81% | +0.78 | [-5.97, +7.60] | 1.0000 | 32.0% | 8.6% | 4504.3 |
<!-- /table -->

Unprotected INT8-g32 RTN drops `strict_boxed` accuracy from 82.03% (105/128) to <!-- claim:dev128_rtn_acc -->73.44%<!-- /claim --> (94/128; <!-- claim:dev128_rtn_diff -->-8.59<!-- /claim --> pp, $p=0.0522$). Notably, this drop is accompanied by an increase in the 8,192-token cap rate (from 25.0% to 38.3%; `</think>` emission drops from 97/128 to 81/128, and EOS from 96/128 to 79/128) while exact repetition loops remain low (2.3%). Under `last_balanced_box`, FP32 reaches 84.38% (108/128) vs. 75.00% (96/128, -9.38 pp) for RTN; under `last_nonempty_numeric_box`, FP32 reaches 86.72% (111/128) vs. 77.34% (99/128, -9.38 pp); and under `flex`, FP32 reaches 84.38% (108/128) vs. 72.66% (93/128, -11.72 pp). Notably, 16 capped RTN trajectories still score as `strict_boxed` correct because a complete `\boxed{...}` appeared prior to the cap.

### Extractor Audit, Forced-Exit Counterfactuals, and Termination Drift
To examine the 19 pure breaks (`FP32` correct, `INT8-g32 RTN` incorrect under `strict_boxed`), we first audited the full retained trajectories (`dev128_inspectable_break_traces.json`). All 19/19 breaks hit the 8,192-token cap without exact looping, and 18/19 never emitted `</think>` (only `dev128_081` emitted `</think>`). Crucially, 4/19 breaks already contain an earlier complete, correct `\boxed{...}` in their trace, but fail `strict_boxed` for two distinct reasons: one (`dev128_086`) ends with an unfinished `\boxed{5.0` at the 8,192-token boundary, whereas three (`dev128_026`, `dev128_079`, `dev128_119`) end with a complete but empty `\boxed{}` inside a quotation of formatting instructions. Consequently, among these 4 breaks, `last_balanced_box` recovers only `dev128_086` (1/4; taking its last balanced `5.00`, while failing on the 3 items ending in empty `\boxed{}`; overall `dev128` RTN: 96/128), whereas `last_nonempty_numeric_box` recovers all 4/4 (overall `dev128` RTN: 99/128). Across all 19/19 prefixes, the gold numerical value appears prior to `ref_exit` (the FP32 `think_close_pos`).

For the 19 break trajectories, we conducted greedy forced-exit counterfactual generation (`max_new_tokens=32`) by replaying cached representations up to three cutpoints—`ref_exit` (`think_close_pos` of the FP32 reference run), `pct75` (6,144 tokens), and `pct100` (8,192 tokens)—and appending the explicit termination scaffold `</think>\nTherefore, the final answer is \boxed{`. To ensure an apples-to-apples comparison, both prefix-present replay and the prefix-removed control (`scripts/run_matched_forced_exit_and_control.py`) use the exact same `load_qwen35`, `patch_qwen35_model`, `ProbeController`, and `_force_exit_from_cache` greedy loop, and all verbatim continuations are retained in `dev128_forced_exit.json` and `dev128_scaffold_no_cot_control.json`. Under both compressed INT8 state and restored FP32 state, <!-- claim:c1_forced_exit_recovery -->19/19 (100.0%)<!-- /claim --> of trajectories produced the exact gold boxed answer across all three cutpoints—including 15/15 (100.0%) of the breaks that lacked any prior complete correct `\boxed{...}`. Under the matched prefix-removed control, the model achieves only <!-- claim:c1_scaffold_no_cot_acc -->1/19 (5.3%)<!-- /claim --> accuracy under INT8-g32 RTN and 1/19 (5.3%) under FP32 (as retained with full continuations in `dev128_scaffold_no_cot_control.json`). Note that this protocol tests answer elicitation under an injected format scaffold and relies on the intact full-attention KV cache alongside the recurrent state; it establishes that the model can output the correct answer from the perturbed prefix under forced exit, without independently auditing every intermediate deduction step or isolating recurrent state from full-attention KV.

### Noise Shaping via Error Feedback
Stochastic rounding (`int8_g32_sr`), which eliminates update-rounding bias $\mathbb{E}[\mathbf{e}_t] = \mathbf{0}$, achieved an accuracy of <!-- claim:dev128_sr_acc -->77.34%<!-- /claim -->, recovering 45.5% of the RTN deficit. Error Feedback (`int8_g32_ef`), which shapes quantization error into higher temporal frequencies, reached <!-- claim:dev128_ef_acc -->82.81%<!-- /claim --> (<!-- claim:dev128_ef_diff -->+0.78<!-- /claim --> pp vs. FP32; McNemar <!-- claim:dev128_ef_p -->1.0000<!-- /claim --> vs. FP32, and $p=0.0290$ vs. RTN). On `dev128`, spectral error shaping effectively offsets the degradation observed under RTN.

---

## 4. Q2: Open-Loop NLL vs. Closed-Loop Layer-Protection Probes

In open-loop teacher-forced evaluation, a common heuristic is to rank layers by single-layer quantization sensitivity ($\Delta\text{NLL}$) and protect the top-ranked layers. To evaluate what open-loop metrics actually predict on Qwen3.5-4B and how closed-loop multi-layer protection behaves, we conducted two distinct probes. Note carefully the structural difference between them: the open-loop probe quantizes **one** GDN layer at a time (while keeping the other 23 in FP32), whereas the closed-loop probe protects **1 or 3** GDN layers in FP32 while quantizing all remaining GDN layers to INT8-g32 RTN.

In open-loop teacher-forced evaluation across all 24 GDN layers (ordinals 0 to 23, evaluating the first 512 generated tokens of 32 FP32 trajectories spanning 16,384 tokens total; configuration recorded in `dev128_dnll_all24.json`), single-layer quantization reveals small mean $\Delta\text{NLL}_{\text{all}}$ across every layer over this 512-token prefix window (ranging from $-1.29 \times 10^{-4}$ nats/token on Layer 0 to $+1.83 \times 10^{-4}$ nats/token on Layer 23, with all layers satisfying $|\Delta\text{NLL}| < 2 \times 10^{-4}$). Note that because this probe evaluates only the first 512 tokens per trace (`max_trace_tokens=512`), it does not cover late reasoning or `</think>` emission (0 `</think>` tokens appear in the 16,384-token window; all 49 matched control tokens are ordinary lexical reasoning markers such as `Let`, `check`, `Alternatively`, `Wait`, and `Verify`, where $\Delta\text{NLL}_{\text{ctrl}}$ peaks at Layer 2 at $+7.10 \times 10^{-3}$ and Layer 23 at $+7.10 \times 10^{-3}$, vs. $+1.51 \times 10^{-3}$ at Layer 0). Moreover, small signed mean deltas can reflect cancellation across tokens rather than uniform insensitivity. Thus, across this 512-token prefix window, open-loop $\Delta\text{NLL}$ does not isolate Layer 0 as dominant, and does not directly probe late-horizon termination.

To explore closed-loop sensitivity directly, we pinned different subsets of 1 or 3 GDN layers to FP32 while quantizing all remaining GDN layers to INT8-g32 RTN.

<!-- table:q2_localization_ablation -->
| Configuration | FP32 Protected Layers | Accuracy | Δ vs FP32 (pp) | 95% Tango CI | Gap Recovery | Cap Rate |
| --- | --- | --- | --- | --- | --- | --- |
| Unprotected RTN | None | 73.44% | -8.59 | [-16.87, -0.68] | 0.0% | 38.3% |
| L1: Layer 0 Alone | Layer 0 | 75.78% | -6.25 | [-14.42, +1.65] | 27.3% | 36.7% |
| L1: Early Triplet | Layers 0, 1, 2 | 81.25% | -0.78 | [-7.28, +5.62] | 90.9% | 29.7% |
| L3: Mid-Decay Triplet | Layers 9, 11, 18 | 82.03% | +0.00 | [-7.56, +7.56] | 100.0% | 32.8% |
| L4: Random Triplet | Layers 17, 20, 23 | 78.91% | -3.12 | [-10.75, +4.31] | 63.6% | 32.0% |
| Clean Reference | All 24 Layers | 82.03% | 0.00 | [0.00, 0.00] | 100.0% | 25.0% |
<!-- /table -->

As shown in Table 2, protecting Layer 0 alone (`L1: Layer 0 Alone`) yields only <!-- claim:dev128_layer0_recovery -->27.3%<!-- /claim --> aggregate point recovery (75.78% accuracy; paired against unprotected RTN: $+2.34$ pp, 95% Tango CI $[-4.97, +9.82]$ pp, 12 fixes vs. 9 breaks, exact McNemar $p=0.6636$). In contrast, protecting three mid-decay layers (`Layers 9, 11, 18`, selected for longer recurrent half-lives) yields <!-- claim:dev128_mid_decay_recovery -->100.0%<!-- /claim --> aggregate point recovery (82.03% accuracy; $+8.59$ pp vs. RTN, 95% Tango CI $[+0.68, +16.87]$ pp, $p=0.0522$; $+6.25$ pp vs. Layer 0 alone, 95% CI $[-1.00, +13.91]$ pp, $p=0.1338$). When comparing matched 3-layer protection budgets, the early triplet (`Layers 0, 1, 2`, 81.25%, $+5.47$ pp vs. Layer 0 alone, $p=0.2100$) and the mid-decay triplet (`Layers 9, 11, 18`, 82.03%) differ by only a single net item ($-0.78$ pp, 95% CI $[-6.93, +5.26]$ pp, 6 fixes vs. 7 breaks, $p=1.000$), while protecting three random layers (`17, 20, 23`) yields 78.91% ($+5.47$ pp vs. RTN, 95% CI $[-1.67, +12.99]$ pp, $p=0.1892$; $-2.34$ pp vs. early triplet, $p=0.6636$).

We treat these comparisons as exploratory allocation observations rather than an established scaling law or proxy falsification: our 1-layer versus 3-layer contrast changes both budget and layer selection, and the 3-layer contrasts have wide confidence intervals ($p \ge 0.1338$ vs. Layer 0 alone). Nevertheless, the observations consistently suggest that single-layer Layer-0 protection is insufficient on Qwen3.5-4B, consistent with the distributed sensitivity seen in the 24-layer open-loop sweep.

---

## 5. Q3: Confirmatory Factorial Analysis on Fresh256

To test these observations on an unseen test set, we unsealed a fresh, unseen evaluation set of 256 questions (`fresh256`, disjoint from `pilot32` and `dev128`). Table 3 details the $2 \times 2$ factorial evaluation examining recurrent state quantization and full-attention KV cache compression.

Here, the FA KV compression scheme (`k4v4_sr20`, following the per-step sparse-page design of [11]) combines 4-bit asymmetric group-32 quantization with per-step sparse page reads on the 8 FA layers: KV positions are partitioned into 64-token pages, preserving 1 initial sink page (64 tokens), a BF16 128-token recent sliding window, and dynamically reading the top-20% query-attended middle pages per decode step. Quantization applies to both prompt and generated KV caches (outside the BF16 recent tail), and unselected pages remain resident in memory to be read on subsequent steps (no eviction).

<!-- table:q3_fresh256_factorial -->
| Arm | GDN State | FA KV Cache | Accuracy | Δ vs FP32 (pp) | 95% Tango CI | Cap Rate | Loop Rate | Mean Len |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Reference FP32 | FP32 | BF16 Dense | 81.64% | 0.00 | [0.00, 0.00] | 25.8% | 7.8% | 4222.8 |
| Sham Control | Sham 1-ULP | BF16 Dense | 80.08% | -1.56 | [-6.24, +3.03] | 29.7% | 8.2% | 4330.6 |
| Pure KV Compression | FP32 | k4v4_sr20 | 80.08% | -1.56 | [-6.00, +2.77] | 28.5% | 12.5% | 4423.8 |
| Pure State RTN | INT8-g32 RTN | BF16 Dense | 76.17% | -5.47 | [-10.53, -0.65] | 30.1% | 1.6% | 4287.0 |
| Joint RTN + KV | INT8-g32 RTN | k4v4_sr20 | 74.22% | -7.42 | [-12.83, -2.26] | 35.9% | 8.6% | 4663.7 |
| Joint EF + KV (Ours) | INT8-g32 EF | k4v4_sr20 | 76.95% | -4.69 | [-9.75, +0.16] | 33.6% | 11.3% | 4514.3 |
<!-- /table -->

On `fresh256`, the clean FP32 baseline reaches <!-- claim:fresh256_fp32_acc -->81.64%<!-- /claim --> (209/256; 83.98% under `last_balanced_box`, 85.94% under `last_nonempty_numeric_box`, 83.59% under `flex`). The deterministic 1-ULP sham perturbation yields <!-- claim:fresh256_sham_diff -->-1.56<!-- /claim --> pp difference (205/256, McNemar $p=0.6076$).

Pure FA KV compression (`fp32_k4v4_sr20`) similarly yields a <!-- claim:fresh256_pure_kv_diff -->-1.56<!-- /claim --> pp difference (205/256 `strict_boxed`; 208/256 `last_balanced_box`, 214/256 `last_nonempty_numeric_box`), showing that full attention layers tolerate 4-bit sparse-page reads well when recurrent representations remain in FP32.

Pure state quantization (`int8_g32_rtn_bf16_dense`) incurs a <!-- claim:fresh256_pure_rtn_diff -->-5.47<!-- /claim --> pp penalty ($p=0.0385$ under `strict_boxed`; -6.64 pp to 77.34% under `last_balanced_box`, -3.91 pp to 82.03% under `last_nonempty_numeric_box`, and -3.91 pp to 79.69% under `flex`). Decomposing the 27 breaks via horizon-mediation analysis reveals that <!-- claim:fresh256_rtn_breaks_horizon_pct -->88.9%<!-- /claim --> (24/27) fall into the descriptive `capped_non_looping` outcome bucket (with mean length increase $+3570.6$ tokens on break items) and zero finished-wrong outcomes. As on `dev128`, this descriptive outcome classification reflects horizon truncation and extraction sensitivity under the 8,192-token budget rather than a causal mediation estimate.

### Interaction Analysis Between Recurrent State and FA KV Eviction
When combining recurrent state quantization with FA KV compression (`int8_g32_rtn_k4v4_sr20`), accuracy drops by <!-- claim:fresh256_joint_rtn_diff -->-7.42<!-- /claim --> pp. We compute the interaction metric $I_{\text{acc}}$ as:
$$I_{\text{acc}} = (\text{acc}_{\text{joint}} - \text{acc}_{\text{fp32}}) - \left[ (\text{acc}_{\text{state}} - \text{acc}_{\text{fp32}}) + (\text{acc}_{\text{kv}} - \text{acc}_{\text{fp32}}) \right]$$
We observe an interaction score of <!-- claim:fresh256_interaction_i_acc -->-0.39 pp<!-- /claim --> with a paired bootstrap 95% confidence interval of $[-6.64, +5.86]$ pp ($B=10{,}000$). No statistically significant interaction is detected at current sample resolution ($p > 0.05$); however, because the confidence interval spans $[-6.64, +5.86]$ pp, our data cannot rule out moderate interactions of up to $\pm 6$ percentage points.

Finally, under joint compression, applying Error Feedback (`int8_g32_ef_k4v4_sr20`) yields <!-- claim:fresh256_ef_kv_acc -->76.95%<!-- /claim --> accuracy (-4.69 pp vs. FP32, 95% Tango CI $[-9.75, +0.16]$ pp, McNemar $p=0.0807$). Paired against joint RTN (190/256), EF achieves 26 fixes and 19 breaks (exact McNemar $p=0.3713$), indicating that while the point estimate improves by +2.73 pp, the difference does not reach statistical confirmation at $N=256$.

---

## 6. Discussion & Limitations

Our diagnostic findings highlight several important considerations for hybrid architectures:

1. **Exploratory Layer-Protection & 512-Token Window Limits:** Allocating FP32 state registers exclusively to Layer 0 yields small, non-significant recovery over unprotected RTN (+2.34 pp, $p=0.6636$), while 3-layer protection arms yield higher point estimates without significant early-vs-middle separation ($p=1.000$). Combined with the 24-layer open-loop sweep ($|\Delta\text{NLL}_{\text{all}}| < 2 \times 10^{-4}$), these observations indicate that Layer-0 pinning alone is insufficient, though because the NLL probe only evaluates the first 512 generated tokens (with 0 `</think>` tokens) and small signed mean deltas can cancel across tokens, it does not establish causal distributed sensitivity at late termination boundaries.
2. **Extractor Sensitivity, Empty Placeholders, & Truncation:** Under `strict_boxed`, 4/19 `dev128` breaks already contain an earlier complete correct `\boxed{...}`: one (`dev128_086`) ends in an unfinished `\boxed{5.0` at the 8,192-token boundary, while three (`dev128_026`, `dev128_079`, `dev128_119`) end in empty `\boxed{}` formatting placeholders (recovered by `last_nonempty_numeric_box`, not `last_balanced_box`). On the remaining 15/15 breaks, matched-implementation forced-exit continuation elicits the gold answer. Evaluating extractor rules alongside `</think>`/EOS rates is therefore essential before attributing cap-mediated drops to mathematical incompetence.
3. **Diagnostic Simulation vs. Hardware Kernels:** Our study evaluates simulated quantization operators within PyTorch to examine numerical error propagation without kernel-level confounding. This work is explicitly not a production-kernel benchmark, and no hardware-efficiency or serving-throughput conclusions are claimed. Future systems engineering is required to implement resident INT8 GDN kernels with in-register error feedback on target hardware (e.g., SM120) and measure physical memory bandwidth and latency impacts.
4. **Statistical Resolution & Split Disjointness:** Exact question-text deduplication establishes disjointness among `pilot32`, `dev128`, and `fresh256` (not a general guarantee against pretraining contamination). The $n=256$ confirmatory split provides an interaction CI width of $\sim \pm 6$ pp; detecting subtle cross-layer coupling or EF differences below this threshold will require larger evaluation cohorts.

---

## 7. Conclusion

Through coupled-Gumbel tracking across disjoint GSM8K splits, this diagnostic study characterizes how simulated 8-bit recurrent state quantization and 4-bit sparse-page FA KV compression affect long-horizon reasoning in Qwen3.5-4B. Under an 8,192-token budget, strict-boxed accuracy drops under INT8-g32 RTN are dominated by capped, non-looping trajectories, where an extractor-sensitivity audit shows that 4/19 `dev128` breaks already contain an earlier complete correct boxed answer (1 ending in an unfinished box and 3 in empty `\boxed{}` placeholders) and matched-implementation forced-exit scaffolding elicits the gold answer on the remaining 15/15 items (vs. 1/15 without prefix). Across the first 512 generated tokens of all 24 GDN layers, open-loop mean $\Delta\text{NLL}$ is small ($< 2 \times 10^{-4}$ nats/token) rather than Layer-0 dominated, while exploratory 3-layer closed-loop protection arms show higher point estimates than 1-layer Layer-0 protection without significant early-vs-middle separation. Finally, Error Feedback restores `dev128` accuracy (+0.78 pp vs. FP32) but yields an inconclusive +2.73 pp difference under joint compression on `fresh256` ($p=0.3713$), where the setting-specific factorial interaction estimate ($I_{\text{acc}} = -0.39$ pp, 95% CI $[-6.64, +5.86]$ pp) bounds large synergistic collapse.

---

## References

[1] Yang et al., "Gated Delta Networks: Improving Mamba2 with Delta Rule," arXiv:2412.06464, 2024.  
[2] Qwen Team, "Qwen3.5: Dual-Architecture Hybrid Models for Efficient Serving," Tech Report, 2026.  
[3] Weng et al., "Lost in Rounding: bf16 Recurrent State Makes Hybrid Reasoning Models Think Longer," arXiv:2611.12127v1, 2026.  
[4] Li et al., "Run Exact, Rest Compressed: Slot-Efficient Recurrent State Caching for Hybrid LLM Serving," arXiv:2612.07603v1, 2026.  
[5] sable_lookup, "Which items does a KV-cache perturbation break? A diagnostic study of reference-run covariates, stratified sampling and teacher-forced likelihood on a hybrid model," rStation kv_cache_pareto_frontier Paper 12 v2, 2026.  
[6] Maddison et al., "The Concrete Distribution: A Continuous Relaxation of Discrete Random Variables," ICLR, 2017.  
[7] Karimireddy et al., "Error Feedback Fixes SignSGD and other Gradient Compression Schemes," ICML, 2019.  
[8] Nazari et al., "Quantizing Recurrent Language Models Is Easier Than You Think," arXiv:2611.01864, 2026.  
[9] "When Recurrent Gates Help KV Eviction: Held-Out Quality and Serving Trade-offs in Qwen3.5-4B," rStation kv_cache_pareto_frontier Paper 14 v1, 2026.  
[10] "Answer-opening format accounts for the largest LongBench code-score differences between KV-cache methods on Qwen3.5-4B," rStation kv_cache_pareto_frontier Paper 6 v2, 2026.  
[11] "Per-step sparse page reads over a low-bit KV cache on a hybrid model," rStation kv_cache_pareto_frontier Paper 4 v4, 2026.  
[12] Lotfi et al., "Quantized Reasoning Models Think They Need to Think Longer, but They Do Not," arXiv:2606.00206, 2026.
