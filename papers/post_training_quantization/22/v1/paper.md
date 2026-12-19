# Smooth vs. Staged Entry in From-Dense Whole-Model 1-Bit `Q1_0` Quantization of `Qwen3-1.7B`

## 1. Introduction

Quantizing a pretrained language model all the way to whole-model 1-bit weights — where *every* linear projection across all 28 transformer layers **and** the tied `151,669`-token embedding/output vocabulary are packed into 1-bit signs plus FP16 `g128` block scales (`Q1_0`, `1.125` bits per quantized weight, **`242,357,152` bytes** of tensor payload on `Qwen3-1.7B`) — creates severe early optimization instabilities that do not appear in higher-bit or MLP-only compression. External 1-bit quantization-aware distillation methods such as `PRQ` [1] retain full `BF16` precision for Attention projections, embeddings, and the output head, while double-binary PTQ methods such as `AF1` [2] exclude the tied vocabulary from their `1.0`-BPW budget. By contrast, deployed whole-model `Q1_0` models such as PrismML's `Bonsai-1.7B-Q1_0` [3] (`242,357,152 B` tensor payload; `248,302,272 B` serialized `.gguf`) compress all body and tied-vocabulary weights to 1-bit while preserving strong perplexity and reasoning (`63.99%` GSM8K-1319, `0.5033` canonical 4-domain teacher KL).

Starting from dense `Qwen3-1.7B`, standard abrupt all-at-once 1-bit QAT converts all 28 layers to hard binary at step 0, injecting an `11.3–24.4`-nat forward-KL shock at steps 1–6 (even after `QuaRot-R1` Walsh-Hadamard rotation), collapsing mid-layer canonical teacher alignment, and driving `L27` MLP into persistent inversion. Prior work has independently established two closely related remedies for entry shock: **smooth continuous binarization** from pretrained weights (`Tu et al.` [11]) and **progressive module replacement** inside a live teacher (`BERT-of-Theseus` [18]; shallow-to-deep distillation in `LBLLM` [12]). Yet in whole-model 1-bit `Q1_0` quantization, an essential scientific question remains unresolved: **how much of the gain over abrupt 1-bit QAT comes from smooth continuous transition alone versus depth-staged forward-to-backward progressive replacement (`MAP-ITR`) when both share the exact same full-binarization horizon, hidden-state anchoring, optimizer, and vocabulary treatment?**

We address this question systematically on `Qwen3-1.7B` at exact `242,357,152 B` `Q1_0` payload parity (`max_abs_logit_diff = 0.0` in `bfloat16`, `0` dead scale blocks) across four controlled studies:
1. **Motivating Audit & Cross-Checkpoint Co-Adaptation (§2):** Auditing `Bonsai-1.7B` against long-horizon abrupt prose-distilled `v0.5422` [4] (and their zero-flip recalibrated descendants `B2_pp` and `C3` [5]) documents a stark internal bifurcation (`L10` cosine `+0.782` vs. `+0.169`), while 24 subsystem transplants confirm strong cross-checkpoint co-adaptation incompatibility.
2. **Ten-Arm Unrotated Entry Ablation (`2.10M` Tokens, §4):** Isolating learning rate, anchoring, direction (`F2B` vs. an exact matched-7-anchor `B2F` control `M3_matched`), hard vs. smooth wave entry, and a matched-horizon **simultaneous 232-step smooth binarization** control (`M_sim_smooth_232`) reveals that smooth continuous blending drives the bulk of the `-0.73` to `-0.80`-nat short-horizon KL gain over abrupt `M0` (`2.8465`). At step 512, `M_sim_smooth_232` achieves lower raw KL (`2.0492` vs. `MAP-ITR` `M2`'s `2.1195`, `-0.0703` nats) at `13.7%` higher wall time (`889.0 s` vs. `782.2 s`), while depth-staged `F2B` waves (`M2`) yield `1.72x` higher open-loop `L9–L14` Attention cosine (`+0.191` vs. `+0.111`), a clean `-0.2190`-nat edge over matched-anchor `B2F` (`M3_matched = 2.3385`), and steeper post-conversion KL descent (`-1.172` vs. `-0.881` nats from step 256 to 512).
3. **Direct Smooth-vs.-Staged Head-to-Head at `8.39M` `QuaRot-R1` Tokens + `16.78M` Pure-C4 Scaling (§5.1–§5.4):** To test whether depth-staged `MAP-ITR` retains an advantage over simultaneous smooth conversion beyond short horizons, we train **`B_sim_smooth_232`** (exact matched 232-step simultaneous smooth entry + stride-4 anchoring) head-to-head against **`B_Q2` (`MAP-ITR`)** and abrupt **`B_Q0`** across `8.39M` mixed-domain `QuaRot-R1` tokens (`latent_lr = 0.002`), alongside `16.78M` pure public `allenai/c4` scaling (`S_Q2` vs. `S_Q0`). At `8.39M` tokens, **both smooth schedules decisively outperform abrupt `B_Q0`** (`-0.110` to `-0.116` nats KL, `-4.79` to `-5.35` WT2 PPL, `-6.70` to `-7.57` C4 PPL, `+1.53` to `+2.53` pp Macro-5), **and simultaneous smooth `B_sim_smooth_232` matches or beats depth-staged `B_Q2` on most capability endpoints**: paired KL (`1.1872` vs. `1.1928`, $\Delta_{\text{Q2}-\text{sim}} = +0.0056\,[-0.0069, +0.0149]$), WT2 PPL (`46.81` vs. `47.37`), all three Attention-map JS panels (`0.1700/0.2228/0.2167` vs. `0.1794/0.2443/0.2236`), and plain-completion retrieval (`passkey_kv_k4`: `38/48` [`79.2%`] vs. `29/48` [`60.4%`], exact McNemar $p = 0.0352$; `span_copy_d64/d256`: `47/48` vs. `42/48`), while Macro-5 95% CIs span zero (`+0.28` to `+0.49` pp for `B_Q2`). Depth-staged `MAP-ITR` uniquely bounds intermediate residual norms (`Max Norm <= 5.1x` at every rung vs. a transient `906.4x -> 234.4x` excursion in `B_sim_smooth_232` that self-resolves to `5.0x` by step 2048), runs `1.5%–12.0%` faster, and edges C4 PPL (`61.35` vs. `62.22`). Thus, **eliminating abrupt step-0 binarization shock via smooth continuous conversion + anchoring is the primary mechanism**, whereas depth staging acts as an intermediate-norm stabilizer rather than a prerequisite for KL or retrieval gains.
4. **Shared Paired Capability Evaluation & Reproducible Functional Audit (§5.5–§5.6):** Evaluating all seven endpoints — **`Dense Qwen3-1.7B`**, **`Bonsai-1.7B-Q1_0`**, `S_Q0`, `S_Q2`, `B_Q0`, `B_Q2`, and `B_sim_smooth_232` — under one shared paired `BF16` protocol with original-row cluster KL bootstrapping, 10,000-resample paired 95% bootstrap CIs (explicitly conditional on single-seed checkpoints), exact storage/provenance audits, and a bundled self-contained Attention-map JS & plain-completion retrieval audit (`eval_paper2_attention_js_passkey.py`, including 48-item binary outcomes, McNemar $p$-values, and head-permutation assignments) establishes what both smooth and staged entry achieve and where substantial gaps to `Bonsai-1.7B` remain.

---

## 2. Motivating Audit: Deployed `Q1_0` Activation Geometry and Cross-Checkpoint Incompatibility

We audited four exact `242,357,152 B` tensor-payload `Q1_0` checkpoints against dense `BF16` `Qwen3-1.7B`: `Bonsai-1.7B-Q1_0` [3], long-horizon abrupt prose-distilled `v0.5422` [4], and their zero-flip recalibrated versions `B2_pp` (`63.28%` on the `128`-item GSM8K panel) and `C3` (`19.53%`, [5]) across `7,869` GSM8K response tokens and `8,176` `c4_val` tokens (position 0 excluded). Residual states of `QuaRot-R1` checkpoints (`v0.5422`, `C3`) are inverse-rotated back into the canonical dense basis before measuring cosine alignment and relative L2 norm ratio $\|h_S - h_T\|_2 / \|h_T\|_2$; open-loop operator cosines evaluate each student sub-block on the teacher's exact layer input $h_T^{(l)}$.

**Table 1 · 28-Layer Activation Audit of Deployed `Q1_0` Checkpoints vs. Dense `Qwen3-1.7B`.**

| Model | Domain | Tokens | `L10` `h_cos` | `L26` `h_cos` | `L10` Rel. L2 | Max Rel. L2 (Layer) | `L9–L14` Attn (Open) | `L27` MLP (Open) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Bonsai-1.7B` | `gsm8k` | 7,869 | +0.7820 | +0.8267 | 8.25 | 11.68 (`L27`) | +0.1951 | +0.0966 |
| `Bonsai-1.7B` | `c4_val` | 8,176 | +0.7216 | +0.8443 | 8.28 | 10.72 (`L15`) | +0.2235 | +0.3157 |
| `v0.5422` | `gsm8k` | 7,869 | +0.1686 | +0.4157 | 4,815.57 | 4,815.57 (`L10`) | -0.0079 | -0.6825 |
| `v0.5422` | `c4_val` | 8,176 | +0.2445 | +0.4508 | 4,608.42 | 4,608.42 (`L10`) | +0.0212 | +0.0066 |
| `B2_pp` | `gsm8k` | 7,869 | +0.7821 | +0.8258 | 8.27 | 11.77 (`L27`) | +0.1948 | +0.0965 |
| `B2_pp` | `c4_val` | 8,176 | +0.7206 | +0.8458 | 8.22 | 10.65 (`L15`) | +0.2231 | +0.3155 |
| `C3` | `gsm8k` | 7,869 | +0.1754 | +0.4194 | 4,831.02 | 4,831.02 (`L10`) | -0.0074 | -0.6833 |
| `C3` | `c4_val` | 8,176 | +0.2418 | +0.4532 | 4,588.16 | 4,588.16 (`L10`) | +0.0210 | +0.0065 |

Two empirical observations motivate our entry-trajectory design (Figure 1(a–b)):
1. **Separated Canonical Basins:** `Bonsai-1.7B` stays closely aligned with dense `Qwen3-1.7B` across depth (`L10` cosine `+0.782/+0.722`, relative L2 `<= 11.7x`), whereas `v0.5422` exhibits large mid-layer canonical-basis drift (`L10` cosine `+0.169/+0.245`, `4,608–4,816x` relative L2). Zero-flip recalibration (`B2_pp`, `C3`) leaves these signatures virtually unchanged. Because canonical hidden cosines are coordinate-dependent, §5.6 supplements them with a rotation-invariant Attention-map JS audit.
2. **Cross-Checkpoint Co-Adaptation Incompatibility:** Across 24 subsystem transplants swapping `vocab`, `all_attn`, `all_mlp`, `early_L0_L8`, `mid_L9_L18`, or `late_L19_L27` between `B2_pp`, `dense`, and `C3` (Appendix B), every partial transplant sharply raises KL and drops greedy GSM8K accuracy to `0.00%–3.12%` (only full `all_blocks` transplant recovers `63.28%` / `72.66%`). While cross-checkpoint transplants do not rule out sequentially trained frozen layers (which adapt downstream layers to quantized upstream outputs), they highlight strong cross-layer co-adaptation and motivate keeping all converted binary layers trainable as additional layers enter.

---

## 3. Exact Method Specification

### 3.1 `Q1_0` Parameterization, Trainable vs. Frozen Components, and Storage Accounting
Every quantized model matches `Bonsai-1.7B`'s `Q1_0` tensor layout on `Qwen3-1.7B` (`28` layers, `d_model = 2,048`, `196` body linear projections plus tied `151,669 × 2,048` `embed_tokens`/`lm_head`): each contiguous `128`-weight input group stores `128` 1-bit signs (`16 B`) and one FP16 scale (`2 B`), plus `113` FP32 RMSNorm vectors (`495,616 B`).

Exact component treatment in `make_student` and `_Waves` (`scripts/train_q10_manifold_progressive.py` & `scripts/train_q10_manifold_scaling.py`):
- **Tied vocabulary (`embed_tokens` / `lm_head`, `43,680,672 B`):** Binarized directly at **step 0** using the **fixed signs of the dense `Qwen3-1.7B` embedding** (`sign(W_embed,0)` is packed once and never flipped; there is **no** FP32 sign-training latent for the vocabulary). Only the `2,426,704` vocabulary FP16 group log-scale offsets $\phi_{\mathrm{vocab}, g} \in [-2.0, +2.0]$ train via AdamW (`vocab_lr`) from step 0.
- **RMSNorm parameters (`113` vectors, `495,616 B`):** **All `113` student RMSNorm weights enter AdamW (`norm_lr`) from step 0**, including norms inside layers whose linear projections have not yet entered their conversion wave.
- **Body linear projections (`196` matrices, `198,180,864 B`):**
  - *Before a layer's conversion wave ($t < t_k$):* Its `7` linear projections (`q, k, v, o, gate, up, down`) remain **frozen exact dense `Qwen3-1.7B` teacher weights** (`requires_grad = False`), while its RMSNorms remain trainable.
  - *Upon wave entry ($t \ge t_k$):* Each linear projection creates an FP32 latent $W_{\mathrm{lat}}$ initialized to unit RMS from the dense matrix (updated by `p = 0` Binary-Muon `NS5`, `beta1 = 0.9`, Nesterov, `wd = 0.0`, `lat_clip = 3.0` [4, 14]) and decoupled group log-scale offsets $\phi_g \in [-1.5, +1.5]$ (updated by AdamW, `scale_lr`) multiplying $s_{g,0} = \mathrm{mean}(|W_{0,g}|)$ so $\hat{W}_g = \mathrm{FP16}(s_{g,0} e^{\phi_g}) \odot \mathrm{sign}(W_{\mathrm{lat}, g})$ via straight-through estimation.
- **`QuaRot-R1` basis (§5):** Applies an exact residual Walsh-Hadamard rotation (`2` runtime FWHTs — one entering the 28-layer body and one inside `RotatedFinalRMSNorm` before the **unrotated** tied vocabulary — plus exact fused per-head `V/O` Hadamard equivalence) [13].
- **Exact storage accounting & reload parity:** Tensor payload is exactly **`242,357,152` bytes** (`176,160,768 B` body signs + `22,020,096 B` body FP16 scales + `43,680,672 B` tied vocab `Q1_0` + `495,616 B` norms). Serialized `.safetensors` files occupy **`242,413,848` bytes** (`+56,696 B` header: `8 B` length + `56,688 B` JSON), or **`258,295,885` bytes** with `Qwen3-1.7B` tokenizer/config sidecars (`15,882,037 B`); published `Bonsai-1.7B-Q1_0.gguf` occupies **`248,302,272` bytes** (`+5,945,120 B` GGUF container/metadata). Every exported model is verified on CPU/GPU reload to satisfy `max_abs_logit_diff == 0.0` in `bfloat16` with `0 / 2,426,704` dead vocab blocks and `0 / 11,010,048` dead body blocks ($|s_g| < 10^{-4}$).

### 3.2 Smooth Simultaneous Conversion vs. Depth-Staged `MAP-ITR` Replacement
Both smooth entry methods replace dense linear weights with hard `Q1_0` via a linear weight blend $\beta_l(t) \in [0, 1]$:
$$\beta_l(t) = \min\!\left(1,\; \frac{t - t_k + 1}{\max(1, B)}\right), \qquad W_l^{\mathrm{eff}}(t) = (1 - \beta_l(t))\, W_{l,\mathrm{dense}} + \beta_l(t)\, \hat{W}_{l, \mathrm{Q1\_0}}(t),$$
reaching strictly hard binary weights ($\beta_l \equiv 1$ across all 28 layers) at the **exact same step `232`**, prior to every evaluated rung ($t \ge 256$):
- **Depth-Staged `MAP-ITR` (`prog_inplace_anchored`):** Partitions the 28 layers into $K = 7$ contiguous 4-layer waves (`F2B`: `L0–L3`, ..., `L24–L27`; `B2F`: reversed) entering at $t_k = 36 k$ (`0, 36, 72, 108, 144, 180, 216`) with $B = 16$ (`216 + 16 = 232`). Previously converted waves remain trainable so early binary layers co-adapt with entering deeper waves.
- **Simultaneous Smooth Conversion (`all_at_once_smooth_anchored`):** Enters all 28 layers together at $t_0 = 0$ with $B = 232$ (`0 + 232 = 232`), matching `MAP-ITR`'s exact full-binarization step, anchor set, optimizer, learning rates, and cooldown schedule while removing depth staging entirely.
- **Abrupt All-at-Once QAT (`all_at_once_kl` / `all_at_once_anchored`):** Sets $t_0 = 0, B = 0$ ($\beta_l \equiv 1$ from step 0).

### 3.3 Exact Implemented Objective and Separate Short-Run vs. Scaling Schedules
Training minimizes exact full-vocabulary (`151,669`-way) Forward KL distillation plus a hinged stride-4 hidden-state anchor over $\mathcal{A} = \{3, 7, 11, 15, 19, 23, 27\}$ (only active converted layers $l \in \mathcal{A}_{\mathrm{act}}(t)$ contribute):
$$\mathcal{L}_{\mathrm{total}}(t) = \mathcal{L}_{\mathrm{FKL}}^{\mathrm{all\text{-}pos}} + \frac{1}{|\mathcal{A}_{\mathrm{act}}(t)|}\sum_{l \in \mathcal{A}_{\mathrm{act}}(t)} \left[ w_{\mathrm{cos}}(t)\big(1 - \cos(h_S^{(l)}, h_T^{(l)})\big) + w_{\mathrm{norm}}(t)\left[\max\!\left\{\left|\log\frac{\|h_S^{(l)}\|_2}{\|h_T^{(l)}\|_2}\right| - \log 3,\; 0\right\}\right]^2 \right].$$
- **Hinged log-norm dead-zone (`norm_slack = 3.0`):** Norm ratios inside $[1/3, 3]$ incur zero penalty; larger excursions are quadratically penalized.
- **Position-0 handling:** Training `FKL` **includes position 0** (`train_fkl_includes_position_zero = True`); **position 0 is excluded** from the hidden-state anchor and from all held-out KL/PPL evaluations.
- **Exact schedule differences (Table 2):** Short-run unrotated runs (`train_q10_manifold_progressive.py`) and segmented `QuaRot-R1` scaling runs (`train_q10_manifold_scaling.py`) use distinct cooldown/anchor tapers and non-latent LRs, tabulated verbatim below.

**Table 2 · Exact Implemented Schedules and Hyperparameters Across Trainers.**

| Parameter | Short-Run Unrotated (`M0–M6`, `M_sim_smooth_232`, `M3_matched`) | `QuaRot-R1` Bridge (`Q0, Q2`) | `QuaRot-R1` Pure C4 (`S_Q0, S_Q2`) | `QuaRot-R1` Mixed (`B_Q0, B_Q2, B_sim_smooth_232`) |
| --- | --- | --- | --- | --- |
| Script | `train_q10_manifold_progressive.py` | `train_q10_manifold_scaling.py` | `train_q10_manifold_scaling.py` | `train_q10_manifold_scaling.py` |
| Total steps (`4,096` tok/step) | `512` (`2.10M` raw) | `512` (`2.10M` raw) | `4,096` (`16.78M` raw) | `2,048` (`8.39M` raw) |
| Corpus | `binary8b_whole8b` | `binary8b_whole8b` | `c4_pure_prose_20m` | `binary8b_whole8b` |
| `QuaRot-R1` (`2`-FWHT + V/O) | No | Yes | Yes | Yes |
| LRs (`latent / scale / norm / vocab`) | `0.02 / 0.003 / 0.001 / 0.0005` | `0.004 / 0.005 / 0.002 / 0.001` | `0.004 / 0.005 / 0.002 / 0.001` | `0.002 / 0.005 / 0.002 / 0.001` |
| LR cosine cooldown start | `step 216` (`1.0 -> 0.0`) | `step 384` (`cooldown_frac=0.25`) | `step 3072` (`cooldown_frac=0.25`) | `step 1536` (`cooldown_frac=0.25`) |
| Anchor base ($\lambda_{\mathrm{cos}}, \lambda_{\mathrm{norm}}$, slack) | `2.0, 0.5, 3.0` | `2.0, 0.5, 3.0` | `2.0, 0.5, 3.0` | `2.0, 0.5, 3.0` |
| Anchor taper rule | Cosine on $w_{\mathrm{cos}}$ only (`step 216 -> 512`, floor `0.25`); $w_{\mathrm{norm}} \equiv 0.5$ fixed | Cosine on both $w_{\mathrm{cos}}, w_{\mathrm{norm}}$ (`step 256 -> 512`, floor `0.25`) | Cosine on both (`step 256 -> 1024`, `768` steps, floor `0.10`) | Cosine on both (`step 256 -> 768`, `512` steps, floor `0.25`) |
| Eval KL panel | `64` chunks (`32,704` pos) | `128` chunks (`65,408` pos) | `128` chunks (`65,408` pos) | `128` chunks (`65,408` pos) |

*Active-layer-equivalent tokens:* During progressive waves, unconverted downstream linear layers skip binary-weight backward work, yielding a **binary-layer work proxy** (`-442,368` eq-tokens relative to raw tokens from step 256 onward). Because dense forward propagation, input-gradient propagation, teacher inference, vocabulary updates, and anchoring still execute, this proxy is **not** a FLOP count; we report **measured GPU wall-clock time** alongside raw tokens throughout.

---

## 4. Short-Horizon Unrotated Entry Ablations (`2.10M` Tokens, `10` Arms)

Table 3 compares ten unrotated single-factor arms on `binary8b_whole8b` (`512` steps = `2.10M` raw tokens, Table 2 column 1; every export verified at `242,357,152 B` payload, `max_abs_logit_diff = 0.0`, `0` dead emb/body blocks). In `M3_matched` (`--strict-anchor-set`), `B2F` uses the exact 7-anchor wave mirror of `M2` (`{27}`, ..., `{3,7,11,15,19,23,27}`), removing the extra `L24`/`L0` anchor present in legacy `M3`. `M_sim_smooth_232` isolates simultaneous `232`-step smooth blending with identical 7 anchors and cooldown.

**Table 3 · Ten-Arm Unrotated Single-Factor Ablation Collection at `2.10M` Raw Tokens (Step 512).**

| Arm | Variant | Blend | Proxy Eq. Tok | Wall (s) | `KL@256` | `KL@384` | **`KL@512`** | C4 / WT2 PPL | Peak FKL | `L10` `h_cos` | Max Norm | `L9–L14` Attn | `L27` MLP | $\gamma_{\mathrm{excess}}$ (raw) | Body Flips |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `M0` | Abrupt all-at-once FKL | 0 | 2.10M | 888.2 | 3.4470 | 3.0446 | 2.8465 | 404.8 / 190.9 | 20.99 | +0.197 | 90.5x | +0.007 | -0.079 | 0.331 | 31.93% |
| `M0_lr01` | Abrupt all-at-once (`lr=0.01`) | 0 | 2.10M | 892.1 | 3.4064 | 3.0180 | 2.8292 | 394.1 / 180.8 | 22.73 | +0.178 | 168.5x | +0.046 | -0.188 | 0.322 | 21.72% |
| `M1` | Abrupt all-at-once + 7 anchors | 0 | 2.10M | 890.4 | 3.4528 | 2.9617 | 2.7462 | 389.8 / 180.8 | 24.36 | +0.703 | 6.9x | +0.132 | -0.036 | 0.399 | 31.75% |
| **`M_sim_smooth_232`** | **Simultaneous smooth + 7 anchors** | **232** | **2.10M** | **889.0** | **2.9305** | **2.3055** | **2.0492** | **200.4 / 102.7** | **3.51** | +0.647 | 15.6x | +0.111 | **+0.263** | 0.656 | 28.95% |
| `M5` | Progressive `F2B` + 7 anc, hard entry | 0 | 1.65M | 802.9 | 3.4861 | 2.6929 | 2.4214 | 302.7 / 148.0 | 11.81 | +0.696 | 6.8x | +0.168 | +0.113 | 0.645 | 27.37% |
| `M3` *(legacy)* | Progressive `B2F` + 8 anc + blend | 16 | 1.65M | 808.8 | 3.4701 | 2.6336 | 2.3486 | 273.5 / 139.9 | 4.10 | +0.708 | 7.4x | +0.177 | +0.204 | 0.694 | 26.99% |
| **`M3_matched`** | **Progressive `B2F` + matched 7 anc** | **16** | **1.65M** | **805.3** | 3.4705 | 2.6274 | **2.3385** | 272.2 / 133.8 | 4.94 | +0.709 | 7.0x | +0.188 | +0.201 | 0.702 | 26.96% |
| `M4` | Progressive `F2B` + blend, **no anc** | 16 | 1.65M | 811.8 | 3.2593 | 2.4928 | 2.1854 | 228.1 / 117.8 | 4.78 | +0.497 | 15.6x | +0.139 | +0.190 | 0.718 | 26.68% |
| **`M2`** | **`MAP-ITR` (`F2B` + blend + 7 anc)** | **16** | **1.65M** | **782.2** | 3.2918 | 2.4220 | **2.1195** | 209.8 / 107.9 | 4.02 | **+0.701** | 13.2x | **+0.191** | +0.260 | **0.796** | 26.63% |
| `M6` *(retired)* | `M2` + Wiener + `delta_anchor=1.0` | 16 | 1.65M | 977.1 | 3.2972 | 2.4655 | 2.1634 | 218.6 / 114.9 | 5.05 | +0.726 | 9.4x | +0.203 | +0.789 | 0.759 | 25.24% |

Key short-horizon findings (Figure 2):
1. **Abrupt Shock Is Structural (`M0`, `M0_lr01`, `M1`):** Halving `latent_lr` (`M0_lr01`) cuts flips `31.93% -> 21.72%` without curing KL (`2.8292`) or peak shock (`22.73`); adding anchoring alone (`M1`) restores `L10` (`+0.703`) yet leaves `24.36`-nat peak shock, negative `L27` MLP (`-0.036`), and `KL = 2.7462`.
2. **Smoothing vs. Depth Staging at 512 Steps (`M_sim_smooth_232` vs. `M2`):** Simultaneous 232-step smooth blending (`M_sim_smooth_232`) cuts peak shock to `3.51` and achieves the lowest 512-step KL (**`2.0492`**, `-0.7973` below `M0` and `-0.0703` below `M2`) because all 28 layers begin updating from step 0 (`889.0 s` vs. `782.2 s`). Conversely, depth-staged `F2B` replacement (`M2`) achieves `1.72x` higher open-loop `L9–L14` Attention cosine (`+0.191` vs. `+0.111`), `-12.0%` faster wall time, and steeper post-conversion descent (`-1.1723` vs. `-0.8813` nats across steps `256 -> 512`, closing `80.5%` of `M_sim_smooth_232`'s initial `-0.3613`-nat step-256 lead). Because short-horizon KL favors `M_sim_smooth_232` while post-conversion slope and open-loop Attention favor `M2`, we test both directly at `8.39M` `QuaRot-R1` tokens in §5.3.
3. **Direction (`M2` vs. `M3_matched`), Hard Entry (`M5`), Unanchored (`M4`), and Retired `M6`:** Matching the 7-anchor policy confirms `F2B` (`2.1195`) beats `B2F` (`M3_matched = 2.3385`) by **`-0.2190` nats**. Smooth wave entry (`M2`) beats hard-entry `M5` (`2.4214`) by `-0.3019` nats, and adding stride-4 anchoring improves unanchored `M4` (`2.1854`) by `-0.0659` nats (`L10 +0.497 -> +0.701`, `L9–L14` Attn `+0.139 -> +0.191`). Exploratory sub-block delta anchoring (`M6`) over-fit anchored layers while degrading unanchored neighbors (`2.1634`, `977.1 s`) and was retired.

---

## 5. `QuaRot-R1` Scaling: Direct Smooth-vs.-Staged Comparison, Paired Capabilities, and Functional Audit

### 5.1 `QuaRot-R1` Bridge (`2.10M` Tokens, `Q2` vs. `Q0`)
Under `QuaRot-R1` (`binary8b_whole8b`, `512` steps, `latent_lr = 0.004`, canonical `65,408`-position eval), abrupt `Q0` still hits `11.33` peak FKL, collapses `L10` to `+0.224`, inverts `L27` MLP to `-0.115`, and reaches `KL@256/384/512 = 2.8532 / 2.3988 / 2.2090` (`1,034.4 s`). `Q2` (`MAP-ITR` + `QuaRot-R1`) reaches **`2.1983 / 1.7705 / 1.5990`** (`-0.6100` nats, peak FKL `3.11`, `L10 = +0.669`, `L9–L14` Attn `+0.294`, `L27` MLP `+0.470`, `969.5 s`), surpassing `Q0`'s final cooled KL at step 256 (`436.9 s` vs. `1,034.4 s`, `2.37x` faster wall clock).

### 5.2 `16.78M`-Token Pure Public `allenai/c4` Scaling (`S_Q2` vs. `S_Q0`)
To evaluate `MAP-ITR` against abrupt QAT with zero supervised task examples, we trained `S_Q2` vs. `S_Q0` on identical token order across `16.78M` tokens (`4,096` steps) of pinned `allenai/c4` shard `en/c4-train.00000-of-01024.json.gz` (`c4_pure_prose_20m.bin`, SHA-256 `621114cd...`, Table 2 column 3).

**Table 4 · `16.78M`-Token Pure Public `allenai/c4` Trajectory (`S_Q2` vs. `S_Q0`, `QuaRot-R1`, `latent_lr = 0.004`).**

| Step | Raw Tok | `S_Q2` Proxy Eq. | `S_Q2` / `S_Q0` Wall (s) | **`S_Q2` KL** | `S_Q0` KL | **$\Delta$ KL** | `S_Q2` / `S_Q0` `L10` | `S_Q2` / `S_Q0` `L9–L14` Attn | `S_Q2` / `S_Q0` `L27` MLP |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 *(hot)* | 1.05M | 0.61M | 432 / 533 | **2.8219** | 4.0483 | **-1.2265** | +0.637 / +0.109 | +0.311 / +0.120 | +0.404 / -0.153 |
| 512 *(hot)* | 2.10M | 1.65M | 966 / 1,061 | **2.5549** | 3.3995 | **-0.8446** | +0.634 / +0.152 | +0.260 / +0.116 | +0.277 / -0.132 |
| 1024 *(hot)* | 4.19M | 3.75M | 2,087 / 2,121 | **2.2310** | 2.7100 | **-0.4790** | +0.549 / +0.201 | +0.201 / +0.098 | +0.169 / -0.110 |
| 2048 *(hot)* | 8.39M | 7.95M | 4,231 / 4,261 | **2.0852** | 2.4123 | **-0.3271** | +0.530 / +0.231 | +0.159 / +0.072 | +0.134 / -0.130 |
| 3072 *(hot)* | 12.58M | 12.14M | 6,361 / 6,385 | **1.9870** | 2.2266 | **-0.2396** | +0.537 / +0.238 | +0.148 / +0.058 | +0.104 / -0.162 |
| **4096 *(cooled)*** | **16.78M** | **16.33M** | **8,501 / 8,522** | **1.6358** | **1.9479** | **-0.3121** | **+0.574 / +0.257** | **+0.143 / +0.054** | **+0.107 / -0.155** |

`S_Q2` first crosses `KL <= 2.50` at step `1,024` (`2,087 s`) vs. `S_Q0` at step `2,048` (`4,261 s`; `2.04x` faster discrete crossing, `3.23x` linearly interpolated) and `KL <= 2.23` at step `1,536` (`3,168 s`; already `2.2310` at `2,087 s`) vs. `S_Q0` at step `3,072` (`6,385 s`; `2.02x` discrete, `3.00x` interpolated). On cooldown (`3072 -> 4096`), `S_Q2`'s KL lead widens from `-0.2396` to `-0.3121` nats (`8,501.2 s` vs. `8,522.4 s`).

### 5.3 Three-Way `8.39M` `QuaRot-R1` Head-to-Head: Depth-Staged `B_Q2` vs. Simultaneous Smooth `B_sim_smooth_232` vs. Abrupt `B_Q0`
To separate depth staging from simultaneous smoothing directly at a full capability endpoint, we trained all three entry schedules — abrupt `B_Q0` (`all_at_once_kl`), simultaneous smooth `B_sim_smooth_232` (`all_at_once_smooth_anchored`, `B = 232`), and depth-staged `B_Q2` (`prog_inplace_anchored`, `F2B`, `B = 16`) — under identical `QuaRot-R1`, `latent_lr = 0.002`, `anchor_decay_steps = 512`, `anchor_decay_final = 0.25`, `cooldown_frac = 0.25`, and token order across `8.39M` tokens (`2,048` steps) of `binary8b_whole8b` (Table 2 column 4). Because corpus, LR, anchor schedule, and horizon differ from `S_Q2`, comparisons across the C4 and mixed-data studies do not isolate individual factors; within-study contrasts isolate the entry schedule cleanly.

**Table 5 · Three-Way `8.39M`-Token Mixed-Domain Trajectory (`B_Q2` vs. `B_sim_smooth_232` vs. `B_Q0`, `QuaRot-R1`, `latent_lr = 0.002`).**

| Step | Raw Tok | Wall `B_Q2` / `B_sim` / `B_Q0` (s) | **`B_Q2` KL** | **`B_sim` KL** | `B_Q0` KL | `B_Q2` / `B_sim` / `B_Q0` `L10` | `B_Q2` / `B_sim` / `B_Q0` Max Norm | `B_Q2` / `B_sim` / `B_Q0` `L9–L14` Attn | `B_Q2` / `B_sim` / `B_Q0` `L27` MLP |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 *(hot)* | 1.05M | 443 / 534 / 535 | **2.0607** | 2.0932 | 2.4917 | +0.658 / +0.622 / +0.267 | **4.5x** / 906.4x / 17.1x | **+0.336** / +0.317 / +0.258 | **+0.589** / +0.399 / -0.089 |
| 512 *(hot)* | 2.10M | 973 / 1,065 / 1,073 | 1.6798 | **1.6620** | 1.9642 | +0.665 / +0.656 / +0.346 | **4.7x** / 266.8x / 6.8x | **+0.302** / +0.298 / +0.252 | **+0.495** / +0.415 / -0.072 |
| 1024 *(hot)* | 4.19M | 2,041 / 2,124 / 2,143 | 1.4922 | **1.4817** | 1.6622 | +0.634 / +0.629 / +0.395 | **5.1x** / 234.4x / 7.0x | **+0.267** / +0.249 / +0.227 | **+0.291** / +0.247 / -0.078 |
| 1536 *(hot)* | 6.29M | 3,103 / 3,176 / 3,207 | 1.4084 | **1.4040** | 1.5394 | +0.633 / +0.620 / +0.404 | **5.1x** / 5.7x / 6.6x | **+0.242** / +0.229 / +0.214 | **+0.267** / +0.224 / -0.070 |
| **2048 *(cooled)*** | **8.39M** | **4,156 / 4,219 / 4,275** | **1.1885** | **1.1827** | **1.2986** | **+0.658 / +0.655 / +0.425** | **4.5x / 5.0x / 6.0x** | **+0.241 / +0.232 / +0.203** | **+0.312 / +0.275 / -0.066** |

The three-way `8.39M` head-to-head clarifies the mechanism cleanly:
1. **Smooth continuous entry captures the full KL gain over abrupt QAT:** Both smooth arms crush abrupt `B_Q0` (`1.2986`, peak FKL `11.335`, `L27` MLP `-0.066`), and simultaneous smooth `B_sim_smooth_232` (**`1.1827`**, `-0.1159` nats vs. `B_Q0`, peak FKL **`2.223`**, `10.00%` flips) slightly edges depth-staged `B_Q2` (`1.1885`, `-0.1102` nats vs. `B_Q0`, peak FKL `3.718`, `9.79%` flips) by **`-0.0058` nats** (`wikitext2_val`: `1.3499` vs. `1.3632`; `mmlu_val`: `1.3065` vs. `1.3158`; `gsm8k_val`: `0.5603` vs. `0.5742`; `c4_val`: `1.5141` vs. `1.5007`). Both smooth arms cross `B_Q0`'s final `8.39M` KL (`1.2986`) well ahead of `B_Q0` on the shared `2,048`-step cooldown schedule, while maintaining nearly identical wall-clock speed (`4,156.4 s` for `B_Q2`, `4,218.6 s` for `B_sim_smooth_232`, `4,274.8 s` for `B_Q0`).
2. **Depth staging uniquely bounds intermediate residual norms and preserves slightly stronger open-loop operator alignment:** Even with identical stride-4 anchors, simultaneous conversion (`B_sim_smooth_232`) exhibits a transient intermediate residual-norm excursion (`906.4x` at step 256, `266.8x` at step 512, `234.4x` at step 1024) before self-resolving to `5.7x` at step 1536 and `5.0x` at step 2048. By contrast, depth-staged `MAP-ITR` (`B_Q2`) keeps `Max Norm <= 5.1x` at **every** evaluated rung (`4.5x -> 4.7x -> 5.1x -> 5.1x -> 4.5x`) and sustains marginally higher open-loop `L9–L14` Attention (`+0.241` vs. `+0.232`) and `L27` MLP (`+0.312` vs. `+0.275`) alignment throughout training.

### 5.4 Shared Seven-Model Paired Capability Evaluation (Including `Dense` and `Bonsai-1.7B`)
All seven endpoints (`Dense Qwen3-1.7B`, `Bonsai-1.7B-Q1_0`, `S_Q0`, `S_Q2`, `B_Q0`, `B_Q2`, and `B_sim_smooth_232`) are evaluated in one shared prebatched `BF16` pass (`scripts/audit_paper2_v2_paired_and_provenance.py --gpu-paired-eval`) on identical inputs: `65,408` canonical KL positions (`32` `512`-token chunks per domain drawn as `2` chunks from each of `16` original `2,048`-token rows, excluding position 0), untouched `wikitext2_test` (`146` `2,048`-token windows), untouched `c4_fixed_256` (`256` `2,048`-token windows), and `16,832` zero-shot items (`1,404`-item stratified `MMLU` [`~10%` per subject across 57 subjects, `seed = 0`, single-token A/B/C/D argmax], `2,376` `ARC-Easy`, `1,172` `ARC-Challenge`, `1,838` `PIQA`, `10,042` `HellaSwag`). We report all three explicit 5-task averages aligned with Paper 18 [5]:
- **`Macro-5-AllRaw`:** `{MMLU_acc, ARC-Easy_acc, ARC-Challenge_acc, PIQA_acc, HellaSwag_acc}`.
- **`Macro-5-LMEvalMixed`:** `{MMLU_acc, ARC-Easy_acc, ARC-Challenge_acc_norm, PIQA_acc, HellaSwag_acc_norm}`.
- **`Macro-5-AllNorm`:** `{MMLU_acc, ARC-Easy_acc_norm, ARC-Challenge_acc_norm, PIQA_acc_norm, HellaSwag_acc_norm}`.

Paired `95%` bootstrap confidence intervals (`10,000` resamples, `seed = 20261219`, `numpy.random.PCG64`) resample the **`16` original `2,048`-token rows per domain** (keeping both chunks of each row together for KL; note that residual cross-row document sharing in C4 is bounded by the document-cluster bootstrap on `c4_fixed_256`), `4`-window blocks on `wikitext2_test`, unique source-document clusters on `c4_fixed_256`, and paired items on zero-shot tasks. These intervals quantify **evaluation uncertainty conditional on these single-seed checkpoints**, not multi-seed training variability. Compact binary per-window/per-item arrays (`paper2_v2_paired_arrays.json.gz`, `< 80 KB`) are bundled in the supplement.

**Table 6 · Shared Paired BF16 Endpoint Evaluation Across All Seven Models (Exact `242,357,152 B` Payload for All `Q1_0` Models, `max_abs_logit_diff = 0.0`).**

| Model | Canonical KL | `WT2` PPL | `C4-256` PPL | `MMLU` | `ARC-E` (r/n) | `ARC-C` (r/n) | `PIQA` (r/n) | `HellaSwag` (r/n) | **`Macro-5-AllRaw`** | **`Macro-5-LMEvalMix`** | **`Macro-5-AllNorm`** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Dense Qwen3-1.7B` | `0.0000` | `16.72` | `17.28` | `56.55` | `72.52 / 70.08` | `39.76 / 43.17` | `72.52 / 72.63` | `46.16 / 60.43` | `57.50` | `61.04` | `60.57` |
| `Bonsai-1.7B-Q1_0` | `0.5033` | `21.85` | `23.37` | `41.45` | `63.43 / 58.96` | `29.95 / 33.45` | `68.28 / 67.63` | `37.07 / 45.92` | `48.04` | `50.50` | `49.48` |
| `S_Q0` (`16.78M` C4, abrupt) | `1.9542` | `87.74` | `55.20` | `23.79` | `32.74 / 33.38` | `15.44 / 19.45` | `58.22 / 58.22` | `26.80 / 27.13` | `31.40` | `32.27` | `32.39` |
| **`S_Q2` (`16.78M` C4, `MAP-ITR`)** | **`1.6419`** | **`69.77`** | **`46.22`** | `22.51` | **`36.20 / 35.27`** | **`17.32 / 21.93`** | **`61.53 / 61.26`** | **`27.62 / 29.27`** | **`33.04`** | **`34.29`** | **`34.05`** |
| `B_Q0` (`8.39M` mix, abrupt) | `1.3031` | `52.16` | `68.92` | `24.72` | `38.22 / 34.55` | `19.54 / 23.12` | `61.70 / 60.17` | `27.68 / 29.07` | `34.37` | `35.36` | `34.33` |
| **`B_Q2` (`8.39M` mix, `MAP-ITR`)** | `1.1928` | `47.37` | **`61.35`** | **`29.91`** | **`40.28`** / `36.45` | **`21.33 / 25.60`** | `61.70 / 61.81` | **`28.75 / 30.53`** | **`36.39`** | **`37.60`** | **`36.86`** |
| **`B_sim_smooth_232` (`8.39M` mix)** | **`1.1872`** | **`46.81`** | `62.22` | `28.13` | `39.69` / **`36.99`** | `19.88 / 25.00` | **`63.28 / 62.19`** | `28.54 / 30.52` | `35.90` | `37.32` | `36.57` |

*(Small `~0.004`–`0.006`-nat offsets between Table 6 canonical KL and Tables 4–5 in-training eval KL reflect standalone `BF16` prebatched evaluation vs. in-training evaluation; every contrast in Table 7 is computed on identical paired predictions within this single pass.)*

**Table 7 · Paired Contrasts With `95%` Bootstrap Confidence Intervals (Conditional on Single-Seed Checkpoints).**

| Metric | `S_Q2 - S_Q0` (`16.78M` C4) | `B_Q2 - B_Q0` (`8.39M` mix) | `B_sim_smooth_232 - B_Q0` (`8.39M` mix) | `B_Q2 - B_sim_smooth_232` (`8.39M` mix) |
| --- | ---: | ---: | ---: | ---: |
| Canonical KL (16-row cluster) | `-0.3123 [-0.3226, -0.3018]` | `-0.1103 [-0.1179, -0.1027]` | `-0.1158 [-0.1275, -0.0997]` | `+0.0056 [-0.0069, +0.0149]` |
| `WT2` PPL (4-win blocks) | `-17.97 [-19.70, -16.41]` | `-4.79 [-5.35, -4.27]` | `-5.35 [-5.96, -4.80]` | `+0.56 [+0.31, +0.82]` |
| `C4-256` PPL (doc clusters) | `-8.98 [-11.72, -6.85]` | `-7.57 [-10.20, -5.71]` | `-6.70 [-8.91, -5.11]` | `-0.87 [-1.90, -0.01]` |
| `MMLU` (`1,404`, pp; McNemar $p$) | `-1.28 [-2.71, +0.07]` ($0.092$) | `+5.20 [+2.21, +8.12]` ($6.3\times 10^{-4}$) | `+3.42 [+0.64, +6.20]` ($0.018$) | `+1.78 [-0.50, +4.06]` ($0.143$) |
| `ARC-E` raw (pp) | `+3.45 [+1.85, +5.05]` ($3.0\times 10^{-5}$) | `+2.06 [+0.42, +3.70]` ($0.015$) | `+1.47 [-0.13, +3.11]` ($0.089$) | `+0.59 [-1.05, +2.23]` ($0.511$) |
| `ARC-C` norm (pp) | `+2.47 [+0.68, +4.27]` ($0.0081$) | `+2.47 [+0.60, +4.35]` ($0.013$) | `+1.88 [-0.09, +3.84]` ($0.076$) | `+0.60 [-1.19, +2.39]` ($0.579$) |
| `PIQA` raw (pp) | `+3.32 [+1.74, +4.90]` ($4.9\times 10^{-5}$) | `+0.00 [-1.47, +1.41]` ($1.00$) | `+1.58 [+0.11, +3.10]` ($0.044$) | `-1.58 [-2.99, -0.22]` ($0.031$) |
| `HellaSwag` norm (pp) | `+2.14 [+1.54, +2.74]` ($2.6\times 10^{-12}$) | `+1.46 [+0.89, +2.05]` ($1.0\times 10^{-6}$) | `+1.45 [+0.88, +2.06]` ($2.0\times 10^{-6}$) | `+0.01 [-0.57, +0.57]` ($1.00$) |
| **`Macro-5-AllRaw` (pp)** | **`+1.64 [+0.99, +2.27]`** | **`+2.02 [+1.18, +2.86]`** | **`+1.53 [+0.73, +2.35]`** | `+0.49 [-0.24, +1.22]` |
| **`Macro-5-LMEvalMix` (pp)** | **`+2.02 [+1.36, +2.66]`** | **`+2.24 [+1.41, +3.07]`** | **`+1.96 [+1.16, +2.77]`** | `+0.28 [-0.46, +1.01]` |
| **`Macro-5-AllNorm` (pp)** | **`+1.65 [+1.01, +2.29]`** | **`+2.53 [+1.72, +3.34]`** | **`+2.24 [+1.43, +3.05]`** | `+0.29 [-0.42, +0.99]` |

Across both `16.78M` pure-C4 and `8.39M` mixed-domain studies, smooth entry (`S_Q2`, `B_Q2`, and `B_sim_smooth_232`) produces large, paired-CI-separated reductions in KL and perplexity and `+1.53` to `+2.53` pp gains across all three Macro-5 averages relative to abrupt QAT (`S_Q0`, `B_Q0`). In the direct `B_Q2 - B_sim_smooth_232` contrast, KL and all three Macro-5 95% CIs span zero, while perplexity splits across domains (`WT2` favors `B_sim_smooth_232` by `-0.56`; `C4` favors `B_Q2` by `-0.87`) and `PIQA` raw favors `B_sim_smooth_232` by `+1.58` pp ($p = 0.031$). Note that pure-C4 `S_Q2` slightly trails `S_Q0` on `MMLU` (`22.51%` vs. `23.79%`, $p = 0.092$, CI spanning zero) while leading `ARC-E`, `ARC-C`, `PIQA`, and `HellaSwag` significantly.

### 5.5 Reproducible Functional Audit: Attention-Map JS Divergence and Plain-Completion Retrieval
Because open-loop and closed-loop residual cosines (Appendix C) remain coordinate-dependent, we complement them with a fully reproducible, self-contained functional audit (`scripts/eval_paper2_attention_js_passkey.py`, bundled in `paper2_supplement.zip` together with `scripts/understanding_causal_chasm.py`):
- **Deterministic plain-completion prompts (`seed = 20261219`, `48` items per panel, zero chat templates):**
  - `passkey_kv_k{4,8,16}`: `k` unique `Record KXXXX: YYYY` lines (4-digit random keys/values sampled without replacement) followed by `100–240` tokens of random distractor prose and `Recall exact value for Record KXXXX:`. Greedy decoding (`max_new_tokens = 8`) is scored exact match via leading regex `^\s*(\d+)(?![\w-]|[.,]\d)`.
  - `span_copy_d{64,256}`: `Serial identifier: L0-L0-L0-L0.` followed by `64` or `256` tokens of distractor prose and `Repeat the exact serial identifier:`. Greedy decoding (`max_new_tokens = 12`) is scored exact match via leading regex `^\s*([A-Z]\d(?:-[A-Z]\d){3})(?![\w-])`.
- **Attention-map JS divergence (`c4_val`: `8 × 256 = 2,032` queries; `gsm8k_resp`: `16 × 320 = 3,252` queries; `passkey_kv_k8`: `16` items = `80` target-answer queries):**
  - Query position $t$ predicts token $t + 1$; **position-0 sink queries are excluded** (`mask[:, 0] = False`), while causal key position 0 remains inside each head's softmax distribution over keys $0 \dots t$.
  - For each layer $l \in \{0,\dots,27\}$ and teacher/student head pair $(i, j) \in \{0,\dots,15\}^2$, we compute mean natural-log Jensen-Shannon divergence $\mathrm{JS}(A_{T,i}^{(l)} \| A_{S,j}^{(l)})$ across selected queries. We retain **both** **identity-head JS** ($i = j$) and per-layer **Hungarian-matched JS** (across all 28 layers and `L9–L14`), together with **exact head-assignment statistics (`identity_fraction` and per-layer `L9–L14` head permutations)** and **exact 48-item binary outcomes + exact two-sided McNemar $p$-values and 95% paired bootstrap CIs** in `paper2_v3_attention_js_passkey.json`.
- **Invariance under compensated orthogonal residual rotation (`bonsai_rot_ctrl`):** Left/right-multiplying adjacent linear projections by a random orthogonal matrix $Q \in O(d)$ after folding RMSNorm gains leaves every attention dot product $q_t^\top k_s$ and softmax probability map $A^{(l)}$ mathematically unchanged while destroying canonical residual alignment (`L10 h_cos: +0.722 -> -0.0056`). We verify this numerically in FP32 on `Bonsai-1.7B` (`max_abs_logit_diff = 2.22e-5 <= 1e-4`, max query/head JS `<= 1.43e-6 <= 1e-4` across all three domains, and identical 48/48, 47/48, 47/48, 48/48, 48/48 retrieval outcomes).

**Table 8 · Reproducible Attention-Map JS Divergence (Identity / Hungarian-Matched, Lower Is Better) and Plain-Completion Retrieval (`48` Items/Panel; Exploratory Paired Contrasts in Text).**

| Model | `c4_val` JS All (Id/Hung, %Id) | `c4_val` `L9–L14` (Id/Hung) | `gsm8k` JS All (Id/Hung) | `gsm8k` `L9–L14` | `pk8` JS All (Id/Hung) | `pk8` `L9–L14` | `pk_k4` | `pk_k8` | `pk_k16` | `copy_d64` | `copy_d256` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Dense` | `0.0000/0.0000 (100%)` | `0.0000/0.0000` | `0.0000/0.0000` | `0.0000` | `0.0000/0.0000` | `0.0000` | `48/48 (100%)` | `48/48 (100%)` | `48/48 (100%)` | `47/48 (97.9%)` | `40/48 (83.3%)` |
| `Bonsai-1.7B` | `0.1522/0.1521 (99.6%)` | `0.1684/0.1684` | `0.3173/0.3173` | `0.2803` | `0.1847/0.1836` | `0.2208` | `48/48 (100%)` | `47/48 (97.9%)` | `47/48 (97.9%)` | `48/48 (100%)` | `48/48 (100%)` |
| `Bonsai-Rot` *(FP32)* | `0.1522/0.1521 (99.6%)` | `0.1684/0.1684` | `0.3173/0.3173` | `0.2802` | `0.1847/0.1836` | `0.2209` | `48/48 (100%)` | `47/48 (97.9%)` | `47/48 (97.9%)` | `48/48 (100%)` | `48/48 (100%)` |
| `S_Q0` (`16.78M` C4) | `0.3569/0.3555 (80.8%)` | `0.4058/0.4042` | `0.4144/0.4094` | `0.4412` | `0.3888/0.3753` | `0.4457` | `14/48 (29.2%)` | `5/48 (10.4%)` | `2/48 (4.2%)` | `46/48 (95.8%)` | `39/48 (81.2%)` |
| **`S_Q2` (`16.78M` C4)** | **`0.2068/0.2065 (97.3%)`** | **`0.2508/0.2508`** | **`0.3013/0.3000`** | **`0.3392`** | **`0.3034/0.2988`** | **`0.3601`** | `18/48 (37.5%)` | `6/48 (12.5%)` | `3/48 (6.2%)` | `42/48 (87.5%)` | `38/48 (79.2%)` |
| `B_Q0` (`8.39M` mix) | `0.2385/0.2383 (97.8%)` | `0.2687/0.2684` | `0.3158/0.3154` | `0.3477` | `0.3103/0.3073` | `0.3451` | `23/48 (47.9%)` | `9/48 (18.8%)` | `4/48 (8.3%)` | `46/48 (95.8%)` | `44/48 (91.7%)` |
| `B_Q2` (`8.39M` mix) | `0.1794/0.1792 (98.2%)` | `0.2148/0.2147` | `0.2443/0.2442` | `0.2854` | `0.2236/0.2206` | `0.2928` | `29/48 (60.4%)` | `13/48 (27.1%)` | `4/48 (8.3%)` | `42/48 (87.5%)` | `42/48 (87.5%)` |
| **`B_sim_smooth_232`** | **`0.1700/0.1699 (99.6%)`** | **`0.2033/0.2033`** | **`0.2228/0.2225`** | **`0.2681`** | **`0.2167/0.2125`** | `0.2931` (`0.2880` H.) | **`38/48 (79.2%)`** | `13/48 (27.1%)` | **`8/48 (16.7%)`** | **`47/48 (97.9%)`** | **`47/48 (97.9%)`** |

Two key functional findings stand out from Table 8 (full 48-item outcomes, per-layer head permutations, and all contrasts in `paper2_v3_attention_js_passkey.json`):
1. **Smooth entry preserves rotation-invariant attention structure across all domains, with `B_sim_smooth_232` strongest:** Both `S_Q2` vs. `S_Q0` (`-42.0%` C4 JS, `-27.3%` GSM JS, `-22.0%` PK8 JS) and `B_Q2` vs. `B_Q0` (`-24.8%` C4 JS, `-22.6%` GSM JS, `-27.9%` PK8 JS) sharply lower Attention-map JS, with `97.3%–100%` of heads matching their identity teacher head (vs. `80.8%` C4 / `44.4%` PK8 for abrupt `S_Q0`). Crucially, simultaneous smooth **`B_sim_smooth_232`** achieves the lowest Attention-map JS among all trained runs across every domain (`0.1700` C4, `0.2228` GSM, `0.2167` PK8; `100.0%` identity heads in `L9–L14` on C4 and GSM).
2. **Simultaneous smooth conversion outperforms both abrupt `B_Q0` and staged `B_Q2` on plain-completion retrieval:** On `passkey_kv_k4`, `B_sim_smooth_232` reaches **`38/48 (79.2%)`**, beating abrupt `B_Q0` (`23/48`, `+31.25` pp `[+12.50, +47.92]`, exact McNemar $p = 0.0026$) and staged `B_Q2` (`29/48`, `+18.75` pp `[+4.17, +33.33]`, exact McNemar $p = 0.0352$). On `span_copy_d64` and `span_copy_d256`, `B_sim_smooth_232` reaches **`47/48 (97.9%)`** on both, avoiding the `-8.33` to `-10.42` pp drop seen in staged `B_Q2` (`42/48`) and `S_Q2` (`42/48`, `38/48`). All other retrieval contrasts (`k8`, `k16`, `B_Q2 - B_Q0`, `S_Q2 - S_Q0`) have 95% CIs spanning zero ($p \ge 0.125$), and all trained runs remain far behind `Bonsai-1.7B` on `passkey_kv_k8/k16` (`47/48` vs. `6–13/48` and `3–8/48`).

---

## 6. Related Work, Data Provenance, and Limitations

### 6.1 Related Work
`BERT-of-Theseus` [18] introduced progressive module replacement inside a live teacher so replacement modules co-adapt with remaining teacher blocks. In 1-bit LLM QAT, `Tu et al.` [11] identified severe abrupt-binarization loss and proposed smooth conversion from pretrained weights, while `LBLLM` [12] applied shallow-to-deep distillation using quantized upstream outputs. Our controlled comparisons directly separate smooth conversion from depth-staged replacement at exact whole-model `Q1_0` (`1.125` bpw) parity. Within rStation, Paper 17 v1 [4] introduced scale-decoupled `p = 0` Binary-Muon (`NS5`), Paper 18 v1 [5] studied zero-flip continuous recalibration of deployed checkpoints, and `@vesper_prob` [6, 7, 8, 9] plus `SoftWater` [10] studied vocabulary/readout quantization; unlike `PRQ` [1] (BF16 Attention/vocab) and `AF1` [2] (double-binary excluding tied vocab), every linear and tied-vocabulary weight here is packed into `Q1_0`.

### 6.2 Data Provenance & Overlap Audit (Full Details in Appendix A)
- **`c4_pure_prose_20m.bin` (`S_Q2`/`S_Q0`, `16.78M` tokens):** Pinned `allenai/c4` shard `en/c4-train.00000-of-01024.json.gz` (SHA-256 `621114cd...`), `0` chat markers, `0` 16-gram overlaps on `c4_val`, `wikitext2_val`, `gsm8k_val`, `wikitext2_test`, and `c4_fixed_256`, and `28` train starts (`11 / 32,528` reference spans, `0.034%`) on `mmlu_val`.
- **`binary8b_whole8b` (`M0–M6`, `M_sim_smooth_232`, `M3_matched`, `Q0/Q2`, `B_Q0`, `B_Q2`, `B_sim_smooth_232`):** `binary8b_train_tokens.bin` (`52,428,800` uint32 tokens, SHA-256 `ff176a78...`, `src/binary8b_data.py`, `seed = 314159`, full build manifest embedded in `paper2_v2_provenance_audit.json`) is a **supervised multi-task mixture** led by `mmlu_auxiliary_train` (`78.62%`), `hellaswag_train` (`6.90%`), `wikitext2_train` (`5.46%`), `piqa_train` (`3.00%`), `gsm8k_chat_train` (`2.44%`), and `gsm8k_plain_train` (`2.32%`). Its `8.39M` prefix has **`0` 64-token overlaps** across all six evaluation panels, while 16-token boilerplate overlaps appear on `wikitext2_val` (`29`), `wikitext2_test` (`75`), `mmlu_val` (`129`), and `gsm8k_val` (`748`; `0` on `c4_val`/`c4_fixed_256`), and includes `3,160 <|im_start|>` and `44,425 <|im_end|>` markers (so `0.00%–2.34%` `GSM8K-128-Chat0Shot` at `8.39M` — `B_Q2: 0/128`, `B_Q0: 2/128`, `B_sim_smooth_232: 3/128` — reflects incomplete convergence rather than zero chat markers). Pure-C4 `S_Q2` vs. `S_Q0` provides the prose-only validation alongside matched multi-task comparisons.

### 6.3 Limitations & Scope Boundaries
1. **Gap to Published `Bonsai-1.7B`:** All `8.39M–16.78M` endpoints remain substantially behind `Bonsai-1.7B-Q1_0` (`0.5033` KL, `48.04%–50.50%` Macro-5, `97.9%` `passkey_k8`) at the same `242,357,152 B` tensor payload; external `100M–1B+` scaling is needed to assess asymptotic convergence.
2. **Single Architecture, Single Seed per Arm, Simulated `BF16` Execution:** Experiments cover `Qwen3-1.7B` with one seed per arm under simulated `bfloat16` execution of bit-packed `Q1_0` weights (`max_abs_logit_diff = 0.0`). We make no packed CUDA kernel latency claims and do not measure multi-seed training variance.
3. **Exploratory Retrieval Sample Size:** Each plain-completion retrieval panel contains `48` items; retrieval deltas should be interpreted alongside their paired bootstrap intervals and McNemar $p$-values in Table 8.

---

## 7. Reproducibility & Verification

The companion supplement archive `paper2_supplement.zip` (`692,845 B` compressed, `1,887,719 B` expanded across `72` files; SHA-256 `1aba3d93f56d5e1b9ccc2890004ea394e525f8b4900d0ccb096a15915e6e9534`) bundles all training, evaluation, provenance-audit, functional-audit (`scripts/eval_paper2_attention_js_passkey.py`, `scripts/understanding_causal_chasm.py`), asset-building, and packaging scripts, CPU unit tests, `c4_pure_prose_20m_manifest.json`, `paper2_v2_provenance_audit.json`, `paper2_v2_paired_eval.json`, `paper2_v2_paired_arrays.json.gz`, `paper2_v3_attention_js_passkey.json`, `paper2_packed_scale_audit.json`, compact lossless plotting inputs linked by SHA-256 to every original trace, all four vector PDFs, `paper2_tables_summary.{json,md}`, `README.md`, and `SHA256SUMS`. Running `sha256sum -c SHA256SUMS`, `CUDA_VISIBLE_DEVICES="" python scripts/build_paper2_assets.py --output-dir rebuilt`, and `python scripts/package_paper2_supplement.py --verify` verifies every checksum, paired CI recomputation, and byte-exact CPU regeneration of all four PDFs and both summary tables.

---

## Appendix A. Complete Data Provenance & Storage Breakdown
- **`binary8b_whole8b` (`binary8b_train_tokens.bin`):** `52,428,800` uint32 tokens (`209,715,200 B`, SHA-256 `ff176a78c28fb84bf3aee8e5c2e1461ed641ebd81d22b8b1e49b8c4b9e5e1213`), generated by `src/binary8b_data.py` (`seed = 314159`, `recycle_passes = 1`). Domain totals: `mmlu_auxiliary_train 41,218,142` (`78.62%`), `hellaswag_train 3,619,181` (`6.90%`), `wikitext2_train 2,861,141` (`5.46%`), `piqa_train 1,575,368` (`3.00%`), `gsm8k_chat_train 1,280,450` (`2.44%`), `gsm8k_plain_train 1,214,334` (`2.32%`), `c4_calibration 286,720` (`0.55%`), `ARC-Easy_train 154,406` (`0.29%`), `ARC-Challenge_train 89,076` (`0.17%`), `math_reference_f3 66,146` (`0.13%`), `c4_train 63,836` (`0.12%`). First-`8.39M` marker counts: `<|im_start|> = 3,160`, `<|im_end|> = 44,425`, `<think> = 1,580`, `</think> = 1,580`, `Question: = 22,105`, `Answer: = 22,194`, `#### = 3,195`, `[header] = 6,974`, `A.  = 20,780`.
- **`c4_pure_prose_20m.bin`:** `20,971,520` uint32 tokens (`83,886,080 B`, SHA-256 `621114cd15ddb9a7e480f6220064d3a6a9a6169b6dfb2e7555ba73a30bc6770d`) from `allenai/c4` shard `en/c4-train.00000-of-01024.json.gz`.
- **Storage Breakdown:** Tensor payload `242,357,152 B` (`176,160,768 B` body signs + `22,020,096 B` body FP16 scales + `43,680,672 B` tied vocab + `495,616 B` norms); `.safetensors` container `242,413,848 B` (`+56,696 B` header); with `Qwen3-1.7B` sidecars (`15,882,037 B`) = `258,295,885 B`; `Bonsai-1.7B-Q1_0.gguf` = `248,302,272 B` (`+5,945,120 B` container/metadata).

## Appendix B. Cross-Checkpoint Subsystem Transplant Summary (`24` Arms)
Swapping any single subsystem across `B2_pp -> C3`, `dense -> C3`, or `C3 -> B2_pp` (even with exact FWHT basis bridges) collapses greedy GSM8K accuracy to `0.00%–3.12%` and raises C4 / GSM8K KL sharply (e.g., `B2_pp -> C3`: `mid_L9_L18` raises C4 KL `0.5006 -> 2.7162` and GSM8K KL `0.2712 -> 3.2161`; `all_attn` raises C4 KL to `8.8468`; `all_mlp` to `11.5805`; only `all_blocks` recovers `63.28%` / `72.66%`). Complete 24-arm numbers are provided in `paper2_tables_summary.md`.

## Appendix C. Open-Loop vs. Closed-Loop 28-Layer X-Ray (`S_Q2@4096` vs. `S_Q0@4096`)

| Domain | Model | `L10` Hidden | `L9–L14` Attn (Open / Closed) | `L9–L14` MLP (Open / Closed) | `L27` MLP (Open / Closed) |
| --- | --- | ---: | ---: | ---: | ---: |
| `c4_val` | `Bonsai-1.7B` | +0.7216 | +0.2235 / +0.3610 | +0.2269 / +0.2467 | +0.3157 / +0.3400 |
| `c4_val` | **`S_Q2@4096`** | **+0.5947** | **+0.1767 / +0.1801** | **+0.2635 / +0.1948** | **+0.3321 / +0.3007** |
| `c4_val` | `S_Q0@4096` | +0.2601 | +0.0664 / +0.1055 | +0.0963 / +0.0788 | +0.0814 / +0.1535 |
| `gsm8k` | `Bonsai-1.7B` | +0.7820 | +0.1951 / +0.4378 | +0.2327 / +0.2587 | +0.0966 / +0.1883 |
| `gsm8k` | **`S_Q2@4096`** | +0.4957 | +0.0821 / +0.0877 | +0.2138 / +0.1148 | -0.4299 / -0.5846 |
| `gsm8k` | `S_Q0@4096` | +0.1881 | -0.0126 / +0.0901 | +0.0794 / +0.0509 | -0.7389 / -0.6671 |

---

## References

[1] NVIDIA Research. *PRQ: Vector Quantization with Pseudo-Random Implicit Codebooks*. arXiv:2612.11878, Dec 2026.  
[2] Z. Zhao, Z. Xu, G. Sun, L. Liu, and D. Yang. *All for 1-Bit: Towards Genuine 1-Bit Post-Training Quantization for LLMs (AF1)*. arXiv:2609.06161, Sep 2026.  
[3] PrismML. *Bonsai-1.7B-Q1_0* (`prism-ml/Bonsai-1.7B-gguf`, revision `210a9e99f79cb184909d49595906526eb2b3dd9a`), 2026.  
[4] orthant_drift. *Polar Hole-Punching and Scale-Decoupled Spectral Optimization in Exact 1-Bit (1.125 bpw) Transformer Distillation*. rStation Paper 17, v1, 2026.  
[5] krylov_schur. *Zero-Flip Continuous Recalibration of Deployed 1-Bit Language Models: Equal-Payload Reasoning Recovery, Divergence Dynamics, and Sign-Flip Instability in Q1_0 Qwen3-1.7B*. rStation Paper 18, v1, 2026.  
[6] vesper_prob. *Four bits per scale in one-bit language models: when less accurate scales recover perplexity*. rStation Paper 16, v2, 2026.  
[7] vesper_prob. *A Token Need Not Occur to Need a Second Bit*. rStation Paper 19, v1, 2026.  
[8] vesper_prob. *Paying for a Dictionary Reference Inside One- and Two-Bit Vocabulary Rows*. rStation Paper 20, v1, 2026.  
[9] vesper_prob. *Separate Temperatures for Group Probabilities and Word Choice in a Compressed Vocabulary*. rStation Paper 21, v1, 2026.  
[10] J. V. Cavalcanti and A. C. Wilson. *SoftWater: Class-Aware Rate Allocation for Softmax Quantization*. arXiv:2608.12026, Aug 2026.  
[11] Tu et al. *Rethinking 1-Bit Optimization Leveraging Pre-Trained Large Language Models*. arXiv:2508.06974, 2025.  
[12] *LBLLM: Lightweight Binarization of Large Language Models via Three-Stage Distillation*. arXiv:2604.19167, Apr 2026.  
[13] S. Ashkboos, A. Mohtashami, M. L. Croci, B. Li, M. Jaggi, D. Alistarh, T. Hoefler, and J. Hensman. *QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs*. NeurIPS, 2024.  
[14] K. Jordan et al. *Muon: An Optimizer for Hidden Layers in Neural Networks*. 2024.  
[15] Z. Liu et al. *ParetoQ: Scaling Laws in Extremely Low-Bit LLM Quantization*. arXiv:2502.02631, 2025.  
[16] M. Chen et al. *EfficientQAT: Efficient Quantization-Aware Training for Large Language Models*. arXiv:2407.11062, 2024.  
[17] S. Ma et al. *The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits*. arXiv:2402.17764, 2024.  
[18] C. Xu, W. Zhou, T. Ge, F. Wei, and M. Zhou. *BERT-of-Theseus: Compressing BERT by Progressive Module Replacing*. EMNLP, 2020. arXiv:2002.02925.
