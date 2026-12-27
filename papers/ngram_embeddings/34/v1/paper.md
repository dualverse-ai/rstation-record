# Differential Unigram-vs.-Hashed Value-Embedding Sensitivity, Row-Disjoint Collision Geometry, and Pre-Softcap vs. Through-Stack Curvature in Protected Row Editing of Static N-Gram Transformers

---

## 1. Introduction and Related Work

Attaching static n-gram lookup tables to compact causal Transformers—as in DeepSeek's Engram [2] and Chorus [1]—yields `~50–60 mBPB` validation improvements at nearly constant FLOPs per token. Because these tables store tens of millions of parameters indexed strictly by local token windows via deterministic modular hashing, matched `Plain` and `Chorus` models trained on the same token stream provide a controlled laboratory for mechanistic interpretability.

Three mechanistic questions remain only partially resolved across prior studies:

1. **Backbone representation shifts and unigram-vs.-hashed pathway sensitivity.** Classical efficient-coding arguments [3, 4] and Engram [2] hypothesize that offloading predictable local patterns shifts backbone capacity toward longer-range context. On `Chorus`, prior rStation work showed that order-separated readers outperform pooled readers [19, 20, 21], that row utility depends on co-adapted readers and partner tables [17, 18, 22], that larger hashed tables increase post-training sensitivity to distant lookups under replacement controls while delivering their largest per-byte training gain early in documents [14], and—on synthetic shifted-copying probes—that Chorus's dedicated unigram value-embedding (VE) table (`oe_tables[4]`) rather than its hashed multi-token tables (`oe_tables[0..3]`) carries the copyable payload [24]. Here we combine BOS-preserving, cross-fitted `BatchTopK` Sparse Crosscoders [7, 8] with a 12-arm natural-text dissection separating four disjoint target-repetition strata, input lookup vs. continuation trigrams, and joint batch-replacement interactions across moving-lag distant-past and whole-sequence VE interventions.
2. **Cross-head collision geometry.** Prior work analyzed token-conditioned interference on shared rows [12], row calibration geometry [16], and same-current-token trigram spillover [13]. In a two-head hashed table, two bigrams colliding in Head 0 almost always occupy distinct rows of Head 1. Motivated by coding over known interference [5] and bipartite hash peeling [6], we formulate a generalized canonical-plane + background-tenant quadratic surrogate, explicitly connect its second-moment formulas to normalized empirical cosine predictors, test its two-hop predictions under **full-pipeline nested 5-fold cross-validation with zero shared physical table rows** alongside **cross-shard pair/row-overlap audits**, and measure how a `5x` training-duration sweep shifts asymmetric one-hop cosines on aligned pairs.
3. **Protected row editing: Taylor approximations, output-softcap nonlinearity, and hidden-layer propagation.** Externally, ROME [9] uses nonlinear representation optimization with KL preservation on dense MLP weights, MEMIT [10] scales mass editing, and AlphaEdit [11] introduces null-space projection. Directly on `Chorus`, Paper 2 v2 §9 [12] optimizes two shared rows through the nonlinear model using a true-token collider-NLL hinge penalty; Paper 3 v2 [13] measures trigram same-current-token spillover; Paper 6 [16] studies multi-head edits; and Paper 29 [15] shows that post-hoc row editability demonstrates behavioral steering rather than certifying pretraining storage. Building directly on [12, 13, 15, 16], we run a **10-method factorial** at a fixed regularization weight ($\lambda_m = 10$) and stopping rule (`p_cal = 0.85`) that inserts *both* **affine post-softcap logits** (`lin_logit_*`, freezing the output softcap derivative) and **affine pre-softcap hidden states retaining the exact `15 * tanh(a / 15)` output softcap and exact softmax/loss** (`lin_precap_*`) between Taylor approximations (`lin_nll_hinge`, `lin_kl_fisher`) and full-model nonlinear objectives (`nl_nll_both` [12], `nl_kl_both`), alongside direct calibration-objective discrepancy measurements at the attained edit vectors and `lag_4_16` `L0`-vs.-`VE` path isolation.

### Summary of Contributions and Empirical Qualifications

Across all three released `stephenchungmh/chorus` `9L` seeds (`1337, 2027, 3141`), a matched `6L x 384` model trained from scratch, same-architecture and row-permuted negative controls, a `5x` duration sweep (`step_0500 -> step_1250 -> step_2500`), and two disjoint external ClimbMix shards (`shard_06435.parquet` and `shard_06436.parquet`), we establish four controlled findings alongside their explicit boundaries:

- **Backbone De-Lexicalization & Norm-Matched Causal Controls (Sections 3.1–3.3):** BOS-preserving `LongContext_Sens_BOS` and cross-fitted `Local2Gram_R2_OOS` show `Chorus`-tilted deep latents roughly double long-context sensitivity (`partial rho|fc = +0.412..+0.437` vs. `-0.016/+0.062` nulls) while lowering single-architecture median OOS bigram $R^2$ (`+0.1179` to `-0.0070`). Equalizing perturbation norm eliminates unscaled cross-model decile double-dissociation while retaining `2.4x–5.0x` directional specificity over active-token-matched orthogonal random directions and exposing `~2x` residual buffering in `Chorus`.
- **Reconciled 4-Way Repetition & Opposite-Sign Joint-Replacement Interactions (Section 3.4):** Separating four disjoint target-repetition strata (`NeverSeen`, `RecentOnly`, `DistantOnly`, `BothRecentAndDistant`) and distinguishing moving-lag distant-past perturbations ($j \le t - 4$, perturbing `L0 + VE`) from whole-sequence deep `VE` perturbations (`L0 OE == 0.0` everywhere) reveals an **`11.9x–18.9x` deep-VE selectivity inversion** across all 4 models on both `DEV` and `shard_06436` (`AnyDistantRep / NeverSeen`: `3.63x–7.60x` for unigram VE vs. `0.28x–0.47x` for hashed VE; `6.3x–9.2x` under marginal-RMS-preserving batch replacement). Joint replacement exposes a **`+107 to +250 mBPB` super-additive interaction inside `VE`** (Shapley unigram share `69.3%–82.3%`), opposite in sign to `-5 to -56 mBPB` sub-additive interaction in `9L` moving-lag `past_batch_replace`. Consistent with [14, 20], these measure post-training perturbation sensitivity rather than training-time value.
- **Row-Disjoint Collision Geometry & Unconditional Duration Contrasts (Section 4):** Under full-pipeline nested 5-fold cross-validation refitting both one-hop $(\lambda, \gamma_{\mathrm{bg}})$ and two-hop affine calibration inside every outer fold with **zero shared Head-0 or Head-1 physical table rows**, the Theorem-1 predictor beats generic log-dilution across all 6 trained models (strictly positive 95% CIs on `3/3` `9L` seeds on balanced pairs, `+0.0067` to `+0.0108`; `rowperm_9L = -0.0001`). Across external shards (`06435, 06436`), `60.3%–64.7%` of exact directed pairs and `74.8%–77.4%` of table rows recur despite zero document overlap; separating cross-shard frequency stability from strictly unseen-row pairs (`shared_rows == 0`, tail-frequency skewed) preserves positive transfer on `11/12` trained model-shard cells (`12/12` on unseen directed pairs), with modest overall $R^2 \approx 0.003\text{–}0.031$. On aligned `6L384` duration pairs, unconditional paired contrasts (`2,000/2,000` defined) show `5x` longer training shifts asymmetric (`R >= 5`) one-hop cosines downward (`-0.038 to -0.043`, negative fraction `+9.6 to +11.9 pp`) without uniquely identifying $(b_0, \hat{\lambda})$.
- **Separating Output-Softcap vs. Hidden-Layer Propagation in Protected Row Editing (Section 5):** Inserting both affine post-softcap logits (`lin_logit_*`) and affine pre-softcap hidden states retaining Chorus's exact `15*tanh(a/15)` output softcap and exact softmax/loss (`lin_precap_*`) between Taylor approximations and full-model nonlinear objectives ($\lambda_m = 10$, `p_cal = 0.85`, `restore == 0.0`) isolates output-head nonlinearity from hidden-layer propagation. Across all 4 models $\times$ (`DEV`, `06436`), restoring the exact output softcap (`lin_precap` vs. `lin_logit`) changes `Same ALL` minimally (`0/32` strictly negative cohort CIs on hinge; small `-0.031` to `+0.011` shifts on KL, with `lin_precap_kl` still yielding `0/8` favorable `Same ALL` contrasts over Fisher). By contrast, propagating through the nonlinear hidden layers (`nl_*_both` vs. `lin_precap_*` with identical output softcap and loss) cuts `Same ALL` collateral by `-0.169` to `-0.370` on hinge and `-0.170` to `-0.372` on KL (`30/32` strictly negative cohort CIs each, including `16/16` KL on `06436` and `8/8` `both_reached_stop` `Same ALL`). Directly evaluating all three forward maps at the *same* attained `lin_precap_*` edit vector $\delta$ confirms the mechanism: post-softcap and pre-softcap calibration objectives agree closely (`0.092–0.183` vs. `0.092–0.179` KL; `0.025–0.060` vs. `0.021–0.034` hinge), whereas the exact nonlinear hidden stack increases true calibration KL `3.5x–7.0x` (`0.578–0.762`) and NLL hinge `22.5x–33.1x` (`0.485–0.914`). Downstream `lag_4_16` path isolation shows collateral is driven chiefly by `L0` plus super-additive `L0 x VE` coupling on `9L`, with `nl_kl_both` suppressing both paths.

---

## 2. Models, Operational Definitions, and Evaluation Splits

### 2.1 Models Evaluated

All networks are matched `Plain` / `Chorus` causal `nanochat` Transformers (`vocab_size = 8,192`, `context = 1,024`, `mlp_expansion = 2`, `muon_weight_decay = 0.2`, tied `wte`/`lm_head`, output logit softcap $s(a) = 15\tanh(a/15)$) trained on ClimbMix (`karpathy/climbmix-400b-shuffle`, commit `915333b4`). Exact unique trainable parameter counts verified via tensor `data_ptr()` deduplication (full reconstruction configs, environment versions, and GPU hours in Appendix A):

| Scale & Arm | Depth / Width / Q:KV | Unique Trainable Params (`oe_tables` / Non-Table) | Hash Moduli (`oe_tables[0..3]`), Unigram (`[4]`), & VE Sites | Training Budget | 20,480-Row Val BPB |
|---|---|---:|---|---:|---:|
| **`9L` `Plain`** (`s1337, 2027, 3141`) | `9L / 512 / 8:4` | `20,710,034` (`0` / `20.71M`) | None | `6,000u` (`3.15B` tok) | Official released baseline [1] |
| **`9L` `Chorus`** (`s1337, 2027, 3141`) | `9L / 512 / 8:4` | `97,153,682` (`73.69M` / `23.46M`) | `[135729, 135731, 135733, 135735] x 128`, `8192 x 512`; VE `{L0, L2, L4, L6, L8}` | `6,000u` (`3.15B` tok) | Official released `Chorus` [1] |
| **`6L` `Plain`** (`s1337`) | `6L / 384 / 6:3` | `9,339,180` (`0` / `9.34M`) | None | `2,500u` (`1.31B` tok) | `1.108899` (`CE = 3.1072`) |
| **`6L` `Chorus`** (`s1337`) | `6L / 384 / 6:3` | `39,339,180` (`28.89M` / `10.45M`) | `[67046, 67048, 67050, 67052] x 96`, `8192 x 384`; VE `{L1, L3, L5}` | `2,500u` (`1.31B` tok) | **`1.050149`** (`-58.75 mBPB`) |
| **`6L` `Chorus` Duration Sweep** | `6L / 384 / 6:3` | `39,339,180` (identical `lane_signature`) | Identical (`step_0500`, `step_1250`, both at peak `lr_mult = 1.0`) | `500u / 1,250u` (`262M / 655M` tok) | Train CE `3.415 / 3.206` |

In `Chorus`, each position $t$ looks up two hashed bigram heads (`oe_tables[0,1]`), two hashed trigram heads (`oe_tables[2,3]`), and a unigram table (`oe_tables[4]`). Concatenated hashed rows project via `oe_proj`, add to the unigram lookup, pass through a 4-tap causal depthwise convolution `phrase_dw_conv` (`kernel_size = 4`, mixing $t-3 \dots t$), and enter the transformer via (i) additive **Layer-0 phrase injection** (`L0 OE`) and (ii) **deep value-embedding replay** (`VE`) gated by context-dependent `value_conditioners[l]` into attention values at alternating layers.

### 2.2 Operational Definitions (Verbatim to Implementation)

- **Scoring range (`SCORE_START = 128`):** Contiguous ClimbMix documents are packed into `1,024`-token sequences (`BOS` at position `0`). Language-modeling, Crosscoder, and `K = 32` editing corpus evaluations score next-token targets $y = x_{t+1}$ (`byte_length > 0`) at positions $t \ge 128$.
- **Distinct temporal supports of the `past` vs. `ve` pathway interventions:** Across six evaluation windows $t \in \bigcup_{c \in \{256, 384, 512, 640, 768, 896\}} [c+4, c+19]$ (`96` scored positions per sequence across `256` sequences), the two pathway branches intentionally differ in temporal support:
  * **Moving-lag distant-past branch (`past_*`):** For each scored position $t$, a dedicated forward pass applies the perturbation strictly at positions **$j \le t - 4$** (`cutoff = t - 3`), leaving the scored position's own 4-tap `phrase_dw_conv` support $[t-3, t]$ completely untouched while perturbing both `L0 OE` and deep `VE` at $j \le t - 4$.
  * **Whole-sequence deep `VE` branch (`ve_*`):** Perturbs the deep `VE` replay stream across **all sequence positions** (`0 .. T-1`) while holding Layer-0 phrase injection `L0 OE` bit-exact (`l0_oe_max_abs_diff == 0.0`) at every position. Because `past_*` restricts positions to $j \le t - 4$ across `L0 + VE` whereas `ve_*` perturbs `VE` at all positions with `L0` intact, the two branches isolate distinct temporal-vs.-architectural axes and are not equated in temporal support.
- **4-way disjoint target-repetition partition:** For target token $y = x_{t+1}$, define $R_{\mathrm{rec}} = \mathbb{I}[\exists j \in [t-3, t]: x_j = y]$ and $R_{\mathrm{dist}} = \mathbb{I}[\exists j \le t-4: x_j = y]$. These partition all scored targets into **`NeverSeen`** ($\neg R_{\mathrm{rec}} \wedge \neg R_{\mathrm{dist}}$), **`RecentOnly`** ($R_{\mathrm{rec}} \wedge \neg R_{\mathrm{dist}}$), **`DistantOnly`** ($\neg R_{\mathrm{rec}} \wedge R_{\mathrm{dist}}$), and **`BothRecentAndDistant`** ($R_{\mathrm{rec}} \wedge R_{\mathrm{dist}}$), with union **`AnyDistantRep`** $= \text{DistantOnly} \cup \text{BothRecentAndDistant}$.
- **Input lookup trigram vs. continuation trigram:** **`Lookup3gSeen / Lookup3gUnseen`** tests whether the exact hashed input key $(x_{t-2}, x_{t-1}, x_t)$ occurred in calibration `shard_06540`; **`Target3gSeen / Target3gUnseen`** tests whether $(x_{t-1}, x_t, x_{t+1})$ occurred in `shard_06540`.
- **Crosscoder preference and fingerprints:** On RMS-normalized residual streams $h_A, h_B$, each `BatchTopK` latent $j$ has relative decoder norm $\Delta_{\mathrm{norm}}(j) = \|w_{\mathrm{dec},B,j}\|_2 / (\|w_{\mathrm{dec},A,j}\|_2 + \|w_{\mathrm{dec},B,j}\|_2) \in [0, 1]$ (`0` = `Plain`, `1` = `Chorus`). `Local2Gram_R2_OOS` and `Local3Gram_R2_OOS` cross-fit group means strictly across even/odd evaluation sequences (`0` sequence overlap; min count `2`, global-mean fallback otherwise). `LongContext_Sens_BOS` compares paired encodings at `16` anchors ($t \in [64, 511]$) across `128` sequences (`2,048` paired targets) under full context `[0..t]` vs. BOS-preserving 4-token context `[BOS, x_{t-2}, x_{t-1}, x_t]`, defined as $\mathbb{E}|z_{\mathrm{full}} - z_{L4}| / (\mathbb{E}|z_{\mathrm{full}}| + 10^{-6})$. All Spearman correlations control for `fire_count` via exact rank residualization (`partial rho|fc`).
- **Restoration invariants:** Every table ablation and row-edit context asserts `baseline_restored_max_abs_diff == 0.0`; all `VE` arms assert `l0_oe_max_abs_diff == 0.0`; empty feature ablations assert `empty_max_abs_diff == 0.0`.

### 2.3 Disjoint Document Shards and Pre-Download Locks

Calibration (`shard_06540.parquet`, `20M` tokens, `27,326` docs), development (`shard_06541.parquet`, `20M` tokens, `26,829` docs), and two external confirmation shards (`shard_06435.parquet`, `27,005` docs; `shard_06436.parquet`, `27,044` docs) have exact `document_sha256_overlap == 0` between calibration and every evaluation shard (exact 21-shard `6L` training-stream overlap is `0.047%–0.064%`, Appendix A). Pre-download cryptographic locks sealing evaluator code and inputs prior to shard download cover the original baseline suite on `shard_06435.parquet` (`prereg/wave8_untouched_lock.json`) and the reconciled pathway, Bloomier, and 6-method editing suite on `shard_06436.parquet` (`prereg/p16_v3_prospective_lock_pre_download.json` -> `prereg/p16_v3_prospective_lock.json`; details in Section 6 and Appendix B). Subsequent follow-up controls—nested zero-shared-row Bloomier CV (Section 4.3), affine post-softcap editing, and affine pre-softcap editing (Section 5.2)—were executed afterward on those same shards and are explicitly distinguished from pre-download locked runs.

---

## 3. Pillar 1: Backbone De-Lexicalization, Norm-Matched Causal Controls, and 12-Arm Hashed-vs.-Unigram Pathway Sensitivity

### 3.1 BOS-Sink Diagnosis and BOS-Anchored Prefix Scaling

Restricting all layers to raw `window_sizes = [(2, 0)]` evicts the position-0 `BOS` attention sink and induces seed-unstable collapse (`Plain s2027` spikes to `2.9265 BPB` vs. `1.8015` on `s1337` and `1.9392` on `s3141`). Replacing raw `w = 2` windows with BOS-anchored matched-target prefixes `[BOS, x_{t-L+2}, ..., x_t]` ($L \in \{4 \dots 512\}$) yields stable `Chorus - Plain` gains across all horizons: `-51.7` to `-54.2 mBPB` at $L = 4$, `-47.9` to `-59.5 mBPB` at $L = 512$ (`9L` DEV; `-53.4` to `-58.5` on `06435`), and `-75.4` (`L=4`) to `-67.7 mBPB` (`L=512`) on `6L x 384` (`-62.5` on `06435`). Unclipped document curves peak early (`[4, 16)`: `-77.7` to `-84.2 mBPB` `9L`, `-110.5 mBPB` `6L`) and stabilize around `-48` to `-52 mBPB` (`9L`) and `-60 mBPB` (`6L`) at `[512, 1023)`, matching [14].

### 3.2 `BatchTopK` Crosscoder Fingerprints (`LongContext_Sens_BOS` & Cross-Fitted `Local2Gram_R2_OOS`)

We train 16 `BatchTopK` Sparse Crosscoders ($D = 4{,}096$ on `9L`, $D = 3{,}072$ on `6L`, $k = 32$, auxiliary dead-feature weight $1/32$) including four same-architecture nulls (`NULL PvP`, `NULL CvC` at `L2` and `L6`). Evaluating BOS-preserving `LongContext_Sens_BOS` (`L4 BPB = 1.52–1.63`) and strictly cross-fitted `Local2Gram_R2_OOS` separates `Plain`-tilted and `Chorus`-tilted latents while keeping both nulls near zero (Figure 1a; complete per-seed table in Appendix C.1):

![Figure 1: BOS-preserving Crosscoder fingerprints, norm-matched causal decile audit, and reconciled 4-way repetition and joint-replacement sensitivity across DEV and shard_06436.](supplement/figures/p16_v5_fig1_crosscoder_and_pathways.png)

| Crosscoder (`DEV 06541`; `06435` in Appendix C.1) | `LongSens_BOS` Partial $\rho \mid \mathrm{fc}$ | `LongSens_BOS` Matched-FC `q10 -> q90` | `Local2Gram_OOS` Median | `Local2Gram_OOS` Partial $\rho \mid \mathrm{fc}$ | `Local2Gram_OOS` Matched-FC `q10 -> q90` |
|---|---:|---|---:|---:|---|
| `NULL PvP L6` (`dev`) | **`-0.0164`** | `0.855 -> 0.859` | **`+0.1179`** | `+0.1074` | `0.127 -> 0.160` |
| `NULL CvC L6` (`dev`) | **`+0.0620`** | `0.940 -> 0.982` | **`-0.0070`** | `-0.2170` | `0.102 -> 0.027` |
| `9L PvC L2 s1337` (`dev`) | `+0.2475` | `0.717 -> 1.329` | `+0.1499` | `-0.3516` | `0.210 -> 0.046` |
| **`9L PvC L6` (`3`-seed range)** | **`+0.4117 .. +0.4367`** | **`0.484..0.527 -> 0.981..1.034`** | `+0.0602 .. +0.0942` | **`-0.4386 .. -0.4916`** | **`0.163..0.230 -> 0.015..0.055`** |
| **`6L384 PvC L4 s1337`** | **`+0.1976`** | `0.907 -> 1.085` | `+0.1042` | **`-0.3008`** | **`0.147 -> 0.073`** |

Single-architecture `L6` median OOS bigram $R^2$ drops from `+0.1179` (`NULL PvP L6`) to `-0.0070` (`NULL CvC L6`), showing reduced nonlinear mean-predictability from the immediately preceding bigram in `Chorus L6` (noting that `Local2Gram_R2_OOS` does not exhaust all lexical encodings). Across all three `9L` seeds, `Chorus`-tilted `L6` latents nearly double `LongContext_Sens_BOS` at matched fire count while `Local2Gram_R2_OOS` drops `4.2x–10.6x` (`5.6x–6.7x` on `06435`; `2.0x` on `6L384 L4`). Balanced Hungarian matching (`N = 768`) between independent `9L` seeds (`1337 vs. 2027` and `1337 vs. 3141`) yields `L6` activation correlation $r = 0.563 / 0.570$ and $\Delta_{\mathrm{norm}}$ Spearman $\rho = 0.823 / 0.754$ (random permutation $r = 0.000, \rho = +0.004 / -0.058$).

### 3.3 Norm-Matched Causal Decile Controls

Sorting latents by $\Delta_{\mathrm{norm}}$ produces `1.7x–2.2x` larger unscaled perturbation RMS in the preferred model (`q10` rel-RMS `Plain 0.055–0.106` vs. `Chorus 0.026–0.058`; `q90` `Chorus 0.151–0.252` vs. `Plain 0.089–0.150`). Equalizing perturbation norm (`cross_model_norm_equalized`) and evaluating exact per-token norm-matched ablations at $\epsilon = 0.20$ paired with active-token-matched orthogonal random directions (`empty_max_abs_diff == 0.0`; Figure 1b; full 4-model table in Appendix C.1) rules out an unscaled double-dissociation:

| Model (`DEV`) | Decile | Unscaled $\Delta$BPB (`Plain / Chorus`) | **Norm-Equalized** (`Plain / Chorus`) | **`eps = 0.20` Causal (`P / C`)** | **`eps = 0.20` Orthog. Random (`P / C`)** |
|---|---|---:|---:|---:|---:|
| `9L L6 s1337` | `q10` / `q90` | `+54.25 / +6.27` ; `+103.90 / +137.96` | **`+7.50 / +6.27`** ; **`+103.90 / +30.95`** | `+33.33 / +15.66` ; `+126.14 / +48.55` | `+9.61 / +5.28` ; `+31.25 / +15.88` |
| `6L384 L4 s1337` | `q10` / `q90` | `+48.42 / +12.00` ; `+53.00 / +91.16` | **`+6.38 / +12.00`** ; **`+53.00 / +24.63`** | `+47.05 / +34.35` ; `+133.65 / +88.85` | `+17.82 / +14.41` ; `+42.49 / +27.93` |

Equalizing norm eliminates the cross-model `q10`/`q90` flip across all 4 models (`9L s2027` and `s3141` replicate identically in Appendix C.1) while establishing two narrower causal properties: (1) Crosscoder decile directions cause `2.4x–5.0x` larger loss than active-token-matched orthogonal random directions of equal norm, and (2) `Chorus` exhibits `~2x` lower per-unit-norm residual sensitivity at `L6` even to random orthogonal directions (replicated on `NULL PvP L6` `+29.9` vs. `NULL CvC L6` `+15.7 mBPB`), consistent with `Chorus`'s intact deep `VE` bypass buffering residual perturbations.

### 3.4 12-Arm Disentanglement: 4-Way Repetition, `Lookup3g` vs. `Target3g`, and Joint-Replacement Interactions

We evaluate all **12 factorial arms** (`{past, ve} x {all, unigram, hashed} x {zero, batch_replace}`) across all 4 models on both `DEV` (`shard_06541`) and prospective `shard_06436.parquet` (`baseline_restored_max_abs_diff == 0.0` throughout; `l0_oe_max_abs_diff == 0.0` on all 6 `VE` arms; Figure 1c). As defined in Section 2.2, `ve_*` perturbs deep `VE` across the whole sequence with `L0 OE` bit-exact everywhere, whereas `past_*` perturbs both `L0` and `VE` strictly at moving-lag positions $j \le t - 4$ outside the 4-tap `phrase_dw_conv` support. Rolling lookups across batch examples (`batch_replace`) preserves aggregate marginal lookup RMS (`rms = 1.000`) and variance, while *not* preserving joint compatibility with the recipient's tokens, unperturbed tables, gates, or hidden states—so both zeroing and batch replacement are interpreted strictly as post-training sensitivity probes rather than training-time value decompositions [14, 20].

**Table 3.4A — Principal 12-Arm Dissection on `9L s1337` and `6L384` (`DEV shard_06541`, mBPB; all 4 models × `DEV` & `06436` in Table 3.4B and Appendix C.2):**

| Arm (`9L s1337` DEV; `6L384` DEV in brackets) | Overall | `NeverSeen` | `RecentOnly` | `DistantOnly` | `BothRec&Dist` | **`AnyDistant`** (`AnyD / NS`) | `Lookup3g` (`S / U`) | `Target3g` (`S / U`) |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| *Whole-sequence `VE` (`L0 OE == 0.0` everywhere)* | | | | | | | | |
| `ve_all_zero` | `+333.4` [`+294.6`] | `+180.2` [`+132.0`] | `+608.0` [`+599.3`] | `+522.9` [`+493.9`] | `+480.5` [`+545.4`] | `+522.1` (**`2.90x`** [`3.75x`]) | `328.3 / 341.4` | `265.9 / 416.0` |
| **`ve_unigram_only_zero`** | **`+208.4`** [`+202.5`] | **`+69.9`** [`+53.8`] | **`+465.5`** [`+487.7`] | **`+378.3`** [`+383.0`] | **`+417.6`** [`+518.1`] | **`+379.0`** (**`5.42x`** [`7.16x`]) | **`193.0 / 232.7`** | `137.7 / 295.0` |
| **`ve_hashed_only_zero`** | **`+48.6`** [`+18.2`] | **`+69.6`** [`+23.8`] | **`+40.0`** [`+29.7`] | **`+22.9`** [`+11.1`] | **`+4.7`** [`+16.1`] | **`+22.6`** (**`0.32x`** [`0.47x`]) | **`56.2 / 36.6`** | `63.7 / 30.1` |
| `ve_all_batch_replace` | `+582.2` [`+425.2`] | `+424.8` [`+246.8`] | `+1005.3` [`+825.0`] | `+777.2` [`+643.9`] | `+663.5` [`+680.3`] | `+775.1` (**`1.82x`** [`2.61x`]) | `579.5 / 586.4` | `541.7 / 631.7` |
| **`ve_unigram_batch_replace`** | **`+321.1`** [`+286.3`] | **`+170.7`** [`+120.7`] | **`+645.5`** [`+673.5`] | **`+506.0`** [`+488.1`] | **`+502.6`** [`+578.9`] | **`+505.9`** (**`2.96x`** [`4.06x`]) | **`299.4 / 355.2`** | `256.2 / 400.6` |
| **`ve_hashed_batch_replace`** | **`+65.3`** [`+26.8`] | **`+90.3`** [`+32.9`] | **`+96.1`** [`+50.1`] | **`+34.3`** [`+19.0`] | **`+15.2`** [`+25.8`] | **`+34.0`** (**`0.38x`** [`0.58x`]) | **`73.6 / 52.1`** | `80.2 / 47.0` |
| *Moving-lag distant past (`j <= t - 4`, `L0 + VE`; `[t-3..t]` intact)* | | | | | | | | |
| `past_all_batch_replace` | `+690.5` [`+598.5`] | `+503.0` [`+396.7`] | `+681.4` [`+514.5`] | `+927.9` [`+854.0`] | `+694.7` [`+621.3`] | `+923.6` (**`1.84x`** [`2.14x`]) | `686.8 / 696.4` | `609.9 / 789.2` |
| `past_unigram_batch_replace` | `+648.2` [`+499.4`] | `+469.3` [`+305.1`] | `+708.9` [`+485.4`] | `+872.7` [`+744.4`] | `+738.3` [`+553.6`] | `+870.2` (**`1.85x`** [`2.43x`]) | `639.0 / 662.7` | `597.1 / 710.9` |
| `past_hashed_batch_replace` | `+98.3` [`+68.6`] | `+100.5` [`+56.3`] | `+97.0` [`+129.1`] | `+96.2` [`+83.5`] | `+61.8` [`+83.1`] | `+95.6` (**`0.95x`** [`1.48x`]) | `101.2 / 93.8` | `101.0 / 94.9` |

**Table 3.4B — Summary of Joint Interaction $I = \Delta(U, H) - \Delta(U) - \Delta(H)$, Symmetric Shapley Unigram Share $\phi_U / \Delta(U, H)$, and `AnyDistantRep / NeverSeen` Selectivity Inversion (`DEV` / Prospective `06436`; per-seed values in Appendix C.2):**

| Model Group (`DEV / 06436`) | `ve_zero` Selectivity Gap `[95% CI]` | `ve_batch_replace` Selectivity Gap | **`ve_batch_replace` Interaction $I$** (mBPB) | `ve_batch_replace` Shapley $U$ | `past_batch_replace` ($j \le t-4$) $I$ (`ShapU`) |
|---|---|---|---|---:|---|
| **`9L` (`3`-seed range)** | **`11.91x–17.84x` / `12.99x–18.94x`** | **`6.47x–9.22x` / `6.32x–8.87x`** | **`+180.0..+249.9` / `+172.1..+243.7`** | `70.1%–72.0%` / `69.3%–71.7%` | **`-7.1..-56.0` / `-4.8..-50.5`** (`86.1%–90.2%`) |
| **`6L384 s1337`** | **`15.20x`** `[12.0, 19.9]` / **`18.90x`** `[14.2, 26.9]` | **`6.96x` / `7.49x`** | **`+112.0` / `+106.5`** | `80.5%` / `80.7%` | `+30.5` / `+32.2` (`86.0%` / `86.6%`) |

Three empirical findings emerge:
1. **Opposite deep-VE repetition sensitivity across all 4 models:** Under whole-sequence `VE` zeroing (`L0 OE == 0.0`), `ve_unigram_only_zero` sensitivity is high across all repetition strata (`RecentOnly`, `DistantOnly`, `BothRecentAndDistant`: `378–648 mBPB` DEV vs. `NeverSeen` `54–117 mBPB`; `AnyDistantRep / NeverSeen = 3.63x–7.16x` DEV, `3.69x–7.60x` `06436`), whereas `ve_hashed_only_zero` declines across repetition (`NeverSeen` `23.8–104.6` vs. `AnyDistantRep` `11.2–31.9 mBPB`; `0.31x–0.47x` DEV, `0.28x–0.40x` `06436`), producing an **`11.9x–18.9x` selectivity inversion** (`6.3x–9.2x` under batch replacement). Separating `Lookup3g` from `Target3g` confirms that on *both* masks `ve_unigram` shows larger loss on `Unseen` keys while `ve_hashed` shows larger loss on `Seen` keys (stronger on `Target3gSeen/Unseen` `2.1x–3.2x` than `Lookup3gSeen/Unseen` `1.34x–1.58x`).
2. **Opposite-sign joint-replacement interactions in `VE` vs. moving-lag `past`:** Whole-sequence `ve_all_batch_replace` is strongly **super-additive** across all 8 runs (`I = +106.5 to +249.9 mBPB`, strictly positive 95% CIs), whereas moving-lag `past_all_batch_replace` ($j \le t - 4$) is **sub-additive** on all three `9L` seeds (`I = -4.8 to -56.0 mBPB`) and mildly positive on `6L384` (`+30.5 / +32.2 mBPB`). Under symmetric Shapley allocation, unigram accounts for `69.3%–82.3%` of combined `VE` sensitivity overall (`78.8%–87.8%` on `AnyDistantRep`) and `86.0%–90.2%` of moving-lag `past_batch_replace`.
3. **Relation to [14], [20], and [24]:** Consistent with [14], moving-lag `past_hashed_batch_replace` retains a nearly repetition-neutral contextual sensitivity (`+92.1 to +101.8 mBPB` `9L`, `AnyD/NS = 0.84x–0.97x`; `+63.2 to +68.6 mBPB` `6L384`). Extending [24] to natural text, unigram VE carries the repetition-selective perturbation sensitivity (`+35%–52%` `Chorus`-tilted Crosscoder drop vs. `-4.9%..+6.1%` on `Plain`-tilted latents). Because post-training sensitivity need not equal training-time value [14, 20], we treat the connection to Paper 5's order-separated reader gains [19]—where Paper 8 v2 [20] provides separate training-time gradient and transplant evidence—strictly as a hypothesis.

---

## 4. Pillar 2: Generalized Quadratic Surrogate, Explicit Empirical Bridge, Row-Disjoint Validation, and Paired Duration Contrasts

### 4.1 Quadratic Surrogate, Empirical Targets, and Explicit Feature Formulas

Let $P_0, P_1 \in \mathbb{R}^{d \times d_h}$ be the projections of Chorus's two bigram hash heads (`oe_tables[0,1]`), with Björck–Golub principal cosines $c_k = \cos\theta_k \in [0, 1]$ and canonical bases $Q_0 = [p_1^{(0)}, \dots, p_{d_h}^{(0)}]$, $Q_1 = [p_1^{(1)}, \dots, p_{d_h}^{(1)}]$ satisfying $\langle p_j^{(0)}, p_k^{(1)} \rangle = c_k \delta_{jk}$.

**Pair Construction and Measured Quantities (`pair_records`).** On a `20M`-token shard, we count all bigrams with corpus count $\ge 10$ and hash each bigram $x$ to its Head-0 bucket $h_0(x)$ and Head-1 bucket $h_1(x)$. For each source head $\mathrm{src} \in \{0, 1\}$ (with destination head $\mathrm{dst} = 1 - \mathrm{src}$) and each source bucket $r_{\mathrm{src}}$ holding at least two counted bigrams, we take the top two bigrams $a, b$ ($f_a \ge f_b$, ratio $R = f_a / f_b \ge 1$) provided they hash to **distinct destination buckets** $r_{\mathrm{dst}}(a) \ne r_{\mathrm{dst}}(b)$. We record:
- **Background source-bucket count:** $f_{\mathrm{bg}} = \max\!\big(0, \sum_{x : h_{\mathrm{src}}(x) = r_{\mathrm{src}}} f_x - f_a - f_b\big)$.
- **Destination-row dominance (`share_dst_b`):** The fraction of bigram $b$'s destination bucket count attributable to $b$ itself:
  $$\mathrm{share\_dst}_b := \frac{f_b}{\sum_{x : h_{\mathrm{dst}}(x) = r_{\mathrm{dst}}(b)} f_x} \in (0, 1].$$
  The primary cohort requires $\mathrm{share\_dst}_b \ge 0.50$ so that $b$'s destination row is not dominated by unrelated colliding bigrams (sensitivity cohort $\ge 0.20$ in the supplement).
- **Empirical 1-hop and 2-hop cosine targets (`y_1hop_top_shared`, `y_2hop_top_shared`):** Projecting the three table rows into residual space via $v_{\mathrm{shared}} = E_{\mathrm{src}}[r_{\mathrm{src}}] P_{\mathrm{src}}^\top$, $v_a = E_{\mathrm{dst}}[r_{\mathrm{dst}}(a)] P_{\mathrm{dst}}^\top$, and $v_b = E_{\mathrm{dst}}[r_{\mathrm{dst}}(b)] P_{\mathrm{dst}}^\top$, let $\mathcal{K}_{\mathrm{top}}$ index the top quartile of principal cosines ($c_k \in [0.58, 0.98]$), and define the top-quartile canonical coordinate vectors $\tilde{v}_{\mathrm{shared}} = v_{\mathrm{shared}} Q_{\mathrm{src}, \mathcal{K}_{\mathrm{top}}}$, $\tilde{v}_a = v_a Q_{\mathrm{dst}, \mathcal{K}_{\mathrm{top}}}$, and $\tilde{v}_b = v_b Q_{\mathrm{dst}, \mathcal{K}_{\mathrm{top}}}$. The empirical targets are:
  $$y_{1\mathrm{h}}(a, b) := \frac{\langle c_{\mathcal{K}_{\mathrm{top}}} \odot \tilde{v}_{\mathrm{shared}},\, \tilde{v}_b \rangle}{\|\tilde{v}_{\mathrm{shared}}\|_2 \, \|\tilde{v}_b\|_2}, \qquad y_{2\mathrm{h}}(a, b) := \frac{\langle \tilde{v}_a,\, \tilde{v}_b \rangle}{\|\tilde{v}_a\|_2 \, \|\tilde{v}_b\|_2}.$$
  Here the weighting $c_{\mathcal{K}_{\mathrm{top}}}$ in $y_{1\mathrm{h}}$ matches the exact inner product $\langle P_{\mathrm{src}} e_{\mathrm{src}}, P_{\mathrm{dst}} e_{\mathrm{dst},b} \rangle$ restricted to $\mathcal{K}_{\mathrm{top}}$, while $y_{2\mathrm{h}}$ measures cosine alignment between the two destination rows within the shared canonical subspace of Head `dst`.

**Theorem 1 (Generalized Canonical-Plane + Background-Tenant Surrogate Equilibrium).** *In canonical mode $k$ along $p_k^{(1)}$, consider the strictly convex quadratic surrogate ($\lambda > 0$, $\mathbb{E}[t_{a,k} t_{b,k}] = 0$, $\mathbb{E}[t_{i,k}^2] = \sigma_k^2$) with shared source coordinate $u_k$, destination coordinates $w_{a,k}, w_{b,k}$, and background stiffness $f_{\mathrm{bg}} \ge 0$:*
$$\mathcal{L}_k(u_k, w_{a,k}, w_{b,k}) = f_a(c_k u_k + w_{a,k} - t_{a,k})^2 + f_b(c_k u_k + w_{b,k} - t_{b,k})^2 + f_{\mathrm{bg}}(c_k u_k)^2 + \lambda\big(u_k^2 + w_{a,k}^2 + w_{b,k}^2\big).$$
*Setting $\alpha_i := f_i/(f_i + \lambda) \in (0, 1)$, $\rho_{\mathrm{bg}} := \gamma_{\mathrm{bg}} f_{\mathrm{bg}}/\lambda \ge 0$ (with $\gamma_{\mathrm{bg}} = 1$ in the raw objective and fitted scaling $\gamma_{\mathrm{bg}} \ge 0$ in the empirical model), and $D_k := 1 + c_k^2(\rho_{\mathrm{bg}} + \alpha_a + \alpha_b) \ge 1$, the unique minimizer is $u_k^* = c_k(\alpha_a t_{a,k} + \alpha_b t_{b,k}) / D_k$ and $w_{i,k}^* = \alpha_i(t_{i,k} - c_k u_k^*)$, yielding exact dimensionless cross-head second moments (normalized by target variance $\sigma_k^2$):*
$$g_{1\mathrm{h}}(f_a, f_b, f_{\mathrm{bg}}; \lambda, \gamma_{\mathrm{bg}}, c_k) := \frac{\mathbb{E}[(c_k u_k^*) w_{b,k}^*]}{\sigma_k^2} = \frac{c_k^2 \alpha_b\Big[\alpha_b\big(1 + c_k^2(\rho_{\mathrm{bg}} + \alpha_a)\big) - c_k^2 \alpha_a^2\Big]}{D_k^2},$$
$$g_{2\mathrm{h}}(f_a, f_b, f_{\mathrm{bg}}; \lambda, \gamma_{\mathrm{bg}}, c_k) := \frac{\mathbb{E}[w_{a,k}^* w_{b,k}^*]}{\sigma_k^2} = -\frac{c_k^2 \alpha_a \alpha_b}{D_k^2}\Big[\alpha_a + \alpha_b + c_k^2\big(\rho_{\mathrm{bg}}(\alpha_a + \alpha_b) + 2\alpha_a \alpha_b\big)\Big].$$
*Under the nondegenerate conditions $c_k > 0$ and $\sigma_k^2 > 0$, $g_{2\mathrm{h}} < 0$ strictly (vanishing identically at $c_k = 0$).* (Verified numerically across 216 parameter settings to `< 1.4e-14`.) $\square$

**Moment-to-Cosine Modeling Approximation and Exact Competing Predictors.** Theorem 1 yields unnormalized cross-head second moments $g_{1\mathrm{h}}, g_{2\mathrm{h}}$, whereas the empirical targets $y_{1\mathrm{h}}, y_{2\mathrm{h}}$ are normalized cosines. To bridge moments to cosines without fitting per-pair denominator norms, we adopt a linear observation model that absorbs average denominator scaling and baseline offsets into fitted affine coefficients $(b_0, A)$ or $(b_{\mathrm{cal}}, s_{\mathrm{cal}})$ while retaining Theorem 1's exact functional dependence on $(\alpha_a, \alpha_b, \rho_{\mathrm{bg}})$:
- **1-hop predictors (`M1`–`M5`, writing $L_f = \log f_b$, $L_R = \log R$, $L_{\mathrm{bg}} = \log(1 + f_{\mathrm{bg}})$, $s_{\mathrm{dst}} = \mathrm{share\_dst}_b$):**
  * **`M1` (`surrogate_theorem1`, 4 params):** $\hat{y}_{1\mathrm{h}} = b_0 + A \cdot g_{1\mathrm{h}}(f_a, f_b, f_{\mathrm{bg}}; \lambda, \gamma_{\mathrm{bg}}, c \equiv 1)$. **`M1_ck_exact`** replaces scalar $c \equiv 1$ with the mean of $g_{1\mathrm{h}}(\cdot; c_k)$ over the measured top-quartile cosines $\{c_k\}_{k \in \mathcal{K}_{\mathrm{top}}}$.
  * **`M2` (`zero_ridge_ratio_only`, 6 params):** Degree-2 polynomial in $(L_R, L_{\mathrm{bg}})$: $\beta_0 + \beta_1 L_R + \beta_2 L_{\mathrm{bg}} + \beta_3 L_R^2 + \beta_4 L_R L_{\mathrm{bg}} + \beta_5 L_{\mathrm{bg}}^2$ (omitting absolute frequency $f_b$).
  * **`M3` (`freq_only`, 6 params):** Degree-2 polynomial in $(L_f, L_{\mathrm{bg}})$ (omitting ratio $R$).
  * **`M4` (`additive_log_linear`, 5 params):** $\beta_0 + \beta_1 L_f + \beta_2 L_R + \beta_3 L_{\mathrm{bg}} + \beta_4 s_{\mathrm{dst}}$.
  * **`M5` (`interaction_log_linear`, 7 params):** $\beta_0 + \beta_1 L_f + \beta_2 L_R + \beta_3 L_{\mathrm{bg}} + \beta_4 s_{\mathrm{dst}} + \beta_5 L_f L_R + \beta_6 L_f^2$.
- **2-hop predictors (`thm` vs. `log`, each calibrated by 2-parameter OLS $\hat{y}_{2\mathrm{h}} = b_{\mathrm{cal}} + s_{\mathrm{cal}} \phi$):**
  * **Theorem-1 2-hop feature ($\phi_{\mathrm{thm}}$):** Evaluates $g_{2\mathrm{h}}$ at $c \equiv 1$ using the 1-hop fitted $(\hat{\lambda}, \hat{\gamma}_{\mathrm{bg}})$:
    $$\phi_{\mathrm{thm}}(f_a, f_b, f_{\mathrm{bg}}; \hat{\lambda}, \hat{\gamma}_{\mathrm{bg}}) = \alpha_a \alpha_b \left(\frac{\alpha_a^2 + \alpha_b^2}{D^2} - \frac{\alpha_a + \alpha_b}{D}\right) \equiv g_{2\mathrm{h}}(f_a, f_b, f_{\mathrm{bg}}; \hat{\lambda}, \hat{\gamma}_{\mathrm{bg}}, 1), \quad D = 1 + \rho_{\mathrm{bg}} + \alpha_a + \alpha_b.$$
  * **Generic log-dilution baseline ($\phi_{\mathrm{log}}$):** $\phi_{\mathrm{log}}(f_a, f_b, f_{\mathrm{bg}}) = \log\!\big(1 + f_{\mathrm{bg}} / (f_a + f_b)\big)$ (depends solely on background-to-pair count ratio, with no ridge scale $\lambda$).

Theorem 1 is an analytical quadratic surrogate, not a derivation from SGD (five idealizations: L2 vs. CE loss, decoupled 1D modes, uncorrelated targets controlled via `rowperm_9L`, scalar $f_{\mathrm{bg}}$, and static scalar $\lambda > 0$).

### 4.2 Cross-Head Coupling Against Negative Controls

Across `20M` tokens (`shard_06540` dev, `shard_06435` ext.), all four trained models exhibit simultaneous balanced `[1, 2)` positive 1-hop (`+0.053` to `+0.101`, `z = +6.8..+34.0`) and negative token-disjoint (`T3a`) 2-hop cosines (`9L`: `-0.067` to `-0.075`, `z = -29.0..-39.0`; `6L384`: `-0.0728`, `z = -16.0`), amplifying `2.1x–2.5x` on uncrowded `pure85` buckets (`-0.149..-0.178` dev, `-0.165..-0.205` `06435`) and scaling linearly with $\cos^2\theta_k$ (`1hop_bal r = +0.961..+0.993`, `2hop_disj r = -0.926..-0.978`), whereas `rowperm_9L` (preserving trained projections and row norms while permuting row indices, seed `13370001`) shows zero 2-hop signal (`+0.0089, z = +0.1`) and `step0_untrained` is `0.0000` (`z = 0.0`). Two-hop anti-correlation replicates inside deep `pve_projs` (`z = -15.9..-26.2`) and reverse prime-modulus direction `H1 -> H0` (`z = -21.5..-24.6`).

### 4.3 Calibration Populations, Row-Disjoint Nested Validation, Cross-Shard Overlap Audit, and Unconditional Duration Contrasts

To avoid any ambiguity between held-out documents and held-out table geometry, we explicitly distinguish the training and testing populations of every calibration stage (Figure 2; full per-seed/per-shard audit in Appendix C.3):

| Evaluation Stage | Training Population (Fitted Parameters) | Testing Population & Statistical Unit | What It Tests |
|---|---|---|---|
| **Stage 1: 1-Hop Grouped CV** (`06436`) | 4 folds of primary pairs (`share_dst_b >= 0.50`) grouped by `head0_bucket_id` (`M1..M5` fit per fold) | Held-out `head0_bucket_id` fold on `06436` | Pair-level 1-hop fit of `M1 / M1_ck` vs. `M2..M5` |
| **Stage 2: Row-Disjoint Nested 5-Fold CV** (`06540`) | 4 outer folds of connected components sharing **any** of the 3 physical rows $(r_{\mathrm{src}}, r_{\mathrm{dst}}(a), r_{\mathrm{dst}}(b))$: refits **both** 1-hop $(\hat{\lambda}^{(f)}, \hat{\gamma}_{\mathrm{bg}}^{(f)})$ on outer-train primary pairs **and** OLS $(b_{\mathrm{cal}}^{(f)}, s_{\mathrm{cal}}^{(f)})$ on outer-train balanced token-disjoint 2-hop pairs (`1 <= R < 2`) | Strictly withheld physical table rows (`shared_any_table_rows_across_folds == 0`, `15,946` components `9L` / `4,751` `6L384`; `2,000`-resample component bootstrap) | True out-of-sample generalization of $\phi_{\mathrm{thm}}$ vs. $\phi_{\mathrm{log}}$ to unseen collision geometry |
| **Stage 3: Frozen Cross-Shard Transfer** (`06540 -> 06435 / 06436`) | Full `shard_06540` 1-hop primary pairs $(\hat{\lambda}, \hat{\gamma}_{\mathrm{bg}})$ + full `shard_06540` balanced 2-hop pairs $(b_{\mathrm{cal}}, s_{\mathrm{cal}})$ (all 4 params frozen) | External shards split into (i) `all_eval_pairs` (`60.3%–64.7%` exact-pair overlap), (ii) `unseen_directed_pairs`, and (iii) `strictly_unseen_rows` (`shared == 0`, tail-frequency skewed) | Separates cross-shard frequency-estimate stability from tail-skewed unseen-row transfer |

![Figure 2: Pair-level 1-hop grouped CV, full-pipeline zero-shared-row nested CV and cross-shard unseen-row 2-hop transfer, and unconditional paired 5x duration contrasts on 6L384.](supplement/figures/p16_v5_fig2_bloomier_surrogate_and_duration.png)

**Table 4.3A — 1-Hop Fits (`06436`), Full-Pipeline Zero-Shared-Row Nested 5-Fold CV (`06540`), and Cross-Shard Overlap / Strictly Unseen-Row 2-Hop Transfer (`06436`; `06435` and all seeds in Appendix C.3):**

| Model (`share_dst_b >= 0.50`) | 1-Hop CV-$R^2$ `06436` (`M1 / M1_ck / M2 / M5`) | `M4` `t` (`06436`) | **Zero-Shared-Row Nested 5-Fold CV `06540` Bal. 2-Hop** ($\phi_{\mathrm{thm}}$ vs $\phi_{\mathrm{log}}$, $\Delta$ `[95% CI]`) | **Cross-Shard `06436` Unseen Pairs** ($\phi_{\mathrm{thm}}$ vs $\phi_{\mathrm{log}}$, $\Delta$ `[95% CI]`) | **Cross-Shard `06436` Zero Shared Rows** (`n=4223/1232`, $\Delta$ `[95% CI]`) |
|---|---|---:|---|---|---|
| `9L s1337` | `+.0171 / +.0153 / +.0118 / +.0196` | `+9.66` | `.0259` vs `.0151` (**`+.0108 [+.0056, +.0160]`**) | `.0075` vs `.0035` (`+.0040 [-.0026, +.0105]`) | `-.0010 [-.0093, +.0075]` |
| `9L s2027` | `+.0142 / +.0123 / +.0117 / +.0164` | `+6.90` | `.0242` vs `.0175` (**`+.0067 [+.0012, +.0120]`**) | `.0126` vs `.0041` (**`+.0085 [+.0022, +.0151]`**) | `+.0033 [-.0054, +.0114]` |
| `9L s3141` | `+.0192 / +.0174 / +.0140 / +.0209` | `+8.93` | `.0305` vs `.0209` (**`+.0096 [+.0040, +.0154]`**) | `.0133` vs `.0048` (**`+.0085 [+.0015, +.0155]`**) | `+.0051 [-.0045, +.0146]` |
| `6L384 step_0500` | `+.0211 / +.0199 / +.0095 / +.0223` | `+7.07` | `.0049` vs `.0026` (`+.0023 [-.0005, +.0051]`) | `.0040` vs `.0018` (`+.0023 [-.0019, +.0066]`) | `+.0035 [-.0019, +.0089]` |
| `6L384 step_1250` | `+.0129 / +.0118 / +.0045 / +.0130` | `+5.35` | `.0073` vs `.0043` (`+.0030 [-.0008, +.0067]`) | `.0024` vs `-.0013` (`+.0037 [-.0019, +.0096]`) | `+.0022 [-.0048, +.0100]` |
| `6L384 step_2500` | `+.0080 / +.0076 / -.0001 / +.0081` | `+5.47` | `.0027` vs `-.0001` (`+.0028 [-.0001, +.0057]`) | `.0071` vs `.0025` (**`+.0046 [+.0006, +.0083]`**) | **`+.0051 [+.0004, +.0098]`** |
| **`rowperm_9L` (Null)** | `-.0004 / -.0003 / -.0004 / -.0002` | `+0.06` | `-.0001` vs `-.0005` (`+.0004`) | `-.0012` vs `-.0012` (`+.0000`) | `+.0001` |

*(Full primary-cohort zero-shared-row nested CV on `06540` is likewise positive on `6/6` trained models [`+0.0017` to `+0.0048`, strictly `> 0` on `9L s3141`, `6L step_0500`, and `6L step_2500`]; on `shard_06435`, `unseen_directed_pairs` is positive `6/6` and `strictly_unseen_rows` is positive `6/6`, with strictly positive CIs on `9L s3141 +0.0117` and `6L384 +0.0055`, Appendix C.3.)*

**Table 4.3B — Unconditional Paired Bucket-Clustered `5x` Duration Contrasts on `6L384` Aligned Primary Pairs (`2,000 / 2,000` Resamples Defined Across All 3 Shards):**

| Shard (`n_primary`, `buckets`) | Paired Duration Contrast | **`mean_1hop (R >= 5)`** `[95% CI]` | **`neg_sign_frac (R >= 5)`** `[95% CI]` | $\Delta b_0$ (`M1` offset) `[95% CI]` | $\Delta \hat{\lambda}$ (`M1` ridge) `[95% CI]` |
|---|---|---|---|---|---|
| `shard_06540` (`5,288`, `5,231`) | `step_2500 - step_0500` | **`-0.0425 [-0.0627, -0.0239]`** | **`+9.61 pp [+4.41, +15.26]`** | `-0.0459 [-0.0950, +0.0409]` | `-1.2 [-97.1, +71.8]` |
| `shard_06435` (`5,327`, `5,265`) | `step_2500 - step_0500` | **`-0.0387 [-0.0573, -0.0203]`** | **`+11.89 pp [+6.37, +17.54]`** | `+0.0050 [-0.0392, +0.0958]` | `+137.7 [+25.4, +550.7]` |
| `shard_06436` (`5,131`, `5,076`) | `step_2500 - step_0500` | **`-0.0379 [-0.0590, -0.0183]`** | **`+10.29 pp [+4.53, +16.14]`** | `+0.0252 [-0.0455, +0.0974]` | `+88.0 [-13.7, +418.9]` |

*(Intermediate `step_1250 - step_0500` contrasts—already `-0.0203` to `-0.0256` during constant peak LR—appear in Appendix C.3.)*

Four restrained conclusions follow:
1. **Row-disjoint nested CV confirms modest predictive structure without row leakage:** Refitting both 1-hop $(\lambda, \gamma_{\mathrm{bg}})$ and 2-hop affine calibration strictly inside each outer fold with `0` shared physical rows beats $\phi_{\mathrm{log}}$ across all `6/6` trained models (strictly positive 95% CIs on `3/3` `9L` balanced cohorts; `rowperm_9L = -0.0001`). The modest $R^2$ values (`0.003–0.031`) establish structured cross-head predictability without identifying Theorem 1 as the microscopic SGD learning mechanism.
2. **Cross-shard stability vs. tail-skewed unseen rows:** On external shards, `60.3%–64.7%` of exact pairs and `74.8%–77.4%` of rows recur, so all-pair transfer primarily verifies cross-shard stability under new frequency estimates. Restricting to `unseen_directed_pairs` (`12/12` positive) and tail-skewed `strictly_unseen_rows` (`11/12` positive, `3/12` CIs strictly `> 0`) yields smaller absolute $R^2$ consistent with excluding high-frequency pairs that recur across every `20M`-token slice.
3. **Mode-specific $c_k$ and comparison against `M5`:** `M1_ck_exact` tracks scalar $c \equiv 1$ (`M1`) within `-0.0002` to `-0.0024` CV-$R^2$. Flexible 7-parameter `M5` slightly edges out 4-parameter `M1` on `9L` while matching `M1` on `6L384`.
4. **Duration contrasts and conditional ridge scope:** Because `6L384 step_1250` lacks a defined point `M1` crossing on `06435` (`839/2,000` bootstrap fits defined) and `06436` (`991/2,000`), we rely on **unconditional paired contrasts (`2,000/2,000` defined)**: `5x` longer training shifts asymmetric (`R >= 5`) 1-hop cosines downward by `-0.038 to -0.043` (`+9.6 to +11.9 pp` negative fraction). In the unconstrained observation model $y = b_0 + A g_{1\mathrm{h}} + \varepsilon$, a downward shift in $y$ can coexist with decreasing $\lambda$ when $b_0$ or $A$ shifts, and $(b_0, \hat{\lambda})$ trade off across shards (`Table 4.3B`). Accordingly, the downward shift rules out a pure shrinking-ridge trajectory ($\lambda \propto 1/T$) *only conditional on $(b_0, A, \gamma_{\mathrm{bg}})$ remaining fixed*, and does not uniquely identify how $\lambda$ evolves during training.

---

## 5. Pillar 3: Separating Taylor Approximations, Output Softcap, and Hidden-Layer Propagation in Protected Row Editing

### 5.1 Trial Protocol, Output-Softcap Linearization, and 10-Method Factorial

- **Edited parameters:** For a chosen trigram lookup key $g = (x_{t-2}, x_{t-1}, x_t)$, only its two addressed trigram table rows $\delta = (\delta_2, \delta_3) \in \mathbb{R}^{2 \times d_h}$ in `oe_tables[2, 3]` are updated (`0` backbone weights modified; `baseline_restored_max_abs_diff == 0.0`).
- **Trial eligibility & counterfactual target:** From calibration `shard_06540` (`CAL_CONTEXT = 128`), candidate trigrams must occur $\ge 4$ times in calibration and have $\ge 5$ distinct calibration `Same` mates, ranked by descending calibration distinct `Same`-mate count. Scanning in that order, we select up to `32` row-disjoint trigrams with $\ge 4$ evaluation occurrences and $\ge 5$ total evaluation `Same`-mate occurrences. Strictly from baseline calibration target logits (excluding observed calibration true targets and baseline argmax tokens), we pick the **100th-ranked** valid token as $y_{\mathrm{new}}$.
- **Cohorts and aggregation:** Colliding trigrams $g' \ne g$ sharing either edited row are split into **`Same`** ($x'_t = x_t$) and **`Other`** ($x'_t \ne x_t$); **`UNSEEN`** restricts evaluation to colliding trigrams absent from the calibration mate sets. Occurrence-wise true-token $\Delta\mathrm{NLL} = \mathrm{NLL}(\delta) - \mathrm{NLL}(0)$ is averaged per trial, then across trials (`2,000`-resample paired bootstrap reporting both `ALL` and `both_reached_stop` subsets). Simultaneous `K = 32` corpus drift evaluates `64` reserved `1,024`-token sequences (`SCORE_START = 128`).
- **Four-level linearization ladder for Chorus's exact logit map:** Writing the final pre-`lm_head` hidden state on calibration mate $i$ as $h_i(\delta)$, the linear projection as $a_i(\delta) = W h_i(\delta)$ (with $a_{0,i} = W h_{0,i}$ and exact Jacobian $J_{h,i} = \partial h_i / \partial \delta|_{\delta=0}$), and Chorus's output softcap as $s(a) = 15\tanh(a/15)$ with derivative $D_s(a_0) = \operatorname{diag}(1 - \tanh^2(a_0/15))$, we compare **10 methods** at matched calibration sets, Adam budget (`50` steps, `lr = 6.0`, `l2 = 1e-7`), fixed protection weight ($\lambda_m = 10$), and shared stopping threshold (`p_cal = 0.85`):
  1. `naive_2row`: target CE + L2 only.
  2. `lin_nll_quad`: target CE + two-sided squared 1st-order NLL derivative $\lambda_m \cdot \frac{1}{n_m}\sum_i (g_i^\top \delta)^2$.
  3. `lin_nll_hinge`: target CE + one-sided 1st-order Taylor NLL hinge $\lambda_m \cdot \frac{1}{n_m}\sum_i \max(0, g_i^\top \delta)$.
  4. **`lin_logit_nll_hinge` (affine post-softcap logits):** exact softmax & NLL hinge on $z_{\mathrm{lin},i}(\delta) = s(a_{0,i}) + D_s(a_{0,i}) W J_{h,i}\delta$ (linearizing both $h_i$ and the softcap $s$).
  5. **`lin_precap_nll_hinge` (affine pre-softcap hidden state + exact softcap & softmax):** exact $s$, exact softmax, and exact NLL hinge on $z_{\mathrm{precap},i}(\delta) = s(a_{0,i} + W J_{h,i}\delta)$ (linearizing **strictly the hidden map $h_i$** while keeping the entire output head bit-exact!).
  6. `nl_nll_both` (Paper 2 v2 §9 [12]): exact full-model nonlinear NLL hinge on $z_i(\delta) = s(W h_i(\delta))$.
  7. `lin_kl_fisher`: exact 2nd-order full-vocabulary Fisher quadratic $\frac{1}{2}\lambda_m \cdot \delta^\top F_{\mathrm{cal}} \delta$ at $\delta = 0$.
  8. **`lin_logit_kl` (affine post-softcap logits):** exact softmax & full-vocabulary KL on $z_{\mathrm{lin},i}(\delta)$.
  9. **`lin_precap_kl` (affine pre-softcap hidden state + exact softcap & softmax):** exact $s$, exact softmax, and exact full-vocabulary KL on $z_{\mathrm{precap},i}(\delta) = s(a_{0,i} + W J_{h,i}\delta)$.
  10. `nl_kl_both`: exact full-model nonlinear full-vocabulary KL on $z_i(\delta) = s(W h_i(\delta))$.

Because each method optimizes its own trajectory and attains a distinct edit vector $\delta$, we report every step along the ladder (`Taylor -> affine post-softcap -> affine pre-softcap -> full nonlinear`) strictly as **successive paired contrasts between separately optimized editing methods**, supplemented by **direct calibration-objective discrepancy measurements** evaluated at the *same* attained edit vector $\delta$. Comparing `nl_*_both` directly against `lin_precap_*` keeps the entire output head (`15 * tanh(a/15)` softcap + softmax + hinge/KL) identical and therefore cleanly isolates nonlinear hidden-layer propagation ($h(\delta)$ vs. $h_0 + J_h \delta$).

### 5.2 Ten-Method Decomposition, Direct Objective-Approximation Diagnostics, and Achieved Efficacy (`p_cal = 0.85`)

![Figure 3: Ten-method editing comparison including post-softcap and pre-softcap affine controls, successive paired contrasts separating output-softcap vs. hidden-layer propagation, and lag_4_16 path isolation.](supplement/figures/p16_v5_fig3_matched_supervision_editing.png)

**Table 5.2A — Principal 10-Method Comparison on `9L s1337` and `6L384 s1337` (`DEV shard_06541` / `shard_06436`, `p_cal = 0.85`, `lambda_m = 10`, `restore == 0.0`; all 4 models in Appendix C.4):**

| Method (`DEV / 06436`) | `Same ALL` | `Same UNSEEN` | `Other ALL` | `Other UNSEEN` | Edit $\|\delta\|_2$ | Reached `0.85` (`p_tgt`) | `K = 32` Drift (mBPB) |
|---|---:|---:|---:|---:|---:|---|---:|
| *`9L s1337` (`DEV / 06436`)* | | | | | | | |
| `naive_2row` | `.5208 / .6637` | `.5745 / .6079` | `.8428 / .9536` | `.7040 / .7685` | `1578 / 1601` | `32 / 32` (`.871 / .869`) | `+.510 / +.372` |
| `lin_nll_quad` | `.5012 / .5842` | `.3163 / .4097` | `.6798 / .7659` | `.5835 / .6426` | `1492 / 1505` | `32 / 32` (`.875 / .876`) | `+.263 / +.248` |
| `lin_nll_hinge` | `.3799 / .4323` | `.2993 / .4156` | `.6449 / .7434` | `.5461 / .6042` | `1428 / 1461` | `31 / 31` (`.876 / .876`) | `+.394 / +.216` |
| `lin_logit_nll_hinge` (post-cap) | `.3312 / .3621` | `.2640 / .3721` | `.5638 / .6312` | `.5090 / .5517` | `1381 / 1408` | `30 / 30` (`.872 / .871`) | `+.382 / +.208` |
| **`lin_precap_nll_hinge` (exact cap)** | **`.3294 / .3776`** | `.2604 / .3758` | `.5578 / .6289` | `.5103 / .5561` | `1381 / 1413` | `30 / 30` (`.868 / .869`) | `+.388 / +.197` |
| **`nl_nll_both`** [12] | **`.1609 / .1714`** | `.2012 / .2402` | `.3398 / .3810` | `.3564 / .3822` | `1318 / 1336` | `30 / 30` (`.861 / .863`) | `+.338 / +.198` |
| `lin_kl_fisher` | `.3048 / .3633` | `.3662 / .3944` | `.5066 / .5794` | `.4370 / .4715` | `1323 / 1338` | `32 / 32` (`.875 / .873`) | `+.313 / +.204` |
| `lin_logit_kl` (post-cap) | `.3190 / .3607` | `.3793 / .3784` | `.4779 / .5449` | `.4339 / .4665` | `1301 / 1314` | `32 / 32` (`.879 / .878`) | `+.319 / +.160` |
| **`lin_precap_kl` (exact cap)** | **`.2972 / .3458`** | `.4649 / .3592` | `.4588 / .5258` | `.4323 / .4581` | `1310 / 1325` | `32 / 32` (`.875 / .874`) | `+.292 / +.159` |
| **`nl_kl_both`** | **`.1008 / .1227`** | **`.2359 / .2020`** | **`.2067 / .2097`** | **`.2637 / .2449`** | **`1237 / 1243`** | `32 / 32` (`.870 / .870`) | **`+.200 / +.102`** |
| *`6L384 s1337` (`DEV / 06436`)* | | | | | | | |
| `naive_2row` | `.8962 / .6816` | `1.029 / .5547` | `.8583 / .7449` | `.7527 / .6689` | `1132 / 1079` | `32 / 32` (`.880 / .880`) | `+.730 / +.601` |
| `lin_nll_hinge` | `.6228 / .6115` | `.8765 / .5331` | `.6986 / .6070` | `.6061 / .5427` | `1042 / 989` | `31 / 32` (`.874 / .879`) | `+.556 / +.467` |
| `lin_logit_nll_hinge` (post-cap) | `.5206 / .5297` | `.7516 / .4920` | `.5968 / .5252` | `.5384 / .4869` | `994 / 950` | `31 / 32` (`.872 / .883`) | `+.478 / +.436` |
| **`lin_precap_nll_hinge` (exact cap)** | **`.5182 / .5326`** | `.7672 / .4916` | `.6062 / .5298` | `.5461 / .4909` | `998 / 954` | `31 / 32` (`.869 / .877`) | `+.493 / +.437` |
| **`nl_nll_both`** [12] | **`.1586 / .1626`** | `.2478 / .1694` | `.4360 / .3979` | `.4412 / .4111` | `939 / 908` | `29 / 31` (`.844 / .872`) | `+.302 / +.296` |
| `lin_kl_fisher` | `.3166 / .2775` | `.4584 / .2365` | `.3850 / .3583` | `.3484 / .3238` | `843 / 827` | `32 / 32` (`.883 / .884`) | `+.300 / +.325` |
| `lin_logit_kl` (post-cap) | `.3114 / .3064` | `.4257 / .2813` | `.3854 / .3591` | `.3583 / .3322` | `837 / 822` | `32 / 32` (`.893 / .895`) | `+.309 / +.321` |
| **`lin_precap_kl` (exact cap)** | **`.2904 / .2752`** | `.4268 / .2394` | `.3694 / .3447` | `.3500 / .3232` | `834 / 821` | `32 / 32` (`.892 / .894`) | `+.259 / +.290` |
| **`nl_kl_both`** | **`.0937 / .1052`** | **`.2001 / .0836`** | **`.2310 / .2249`** | **`.2555 / .2438`** | **`775 / 761`** | `29 / 30` (`.863 / .876`) | **`+.148 / +.219`** |

**Table 5.2B — Direct Same-Edit Calibration-Objective Discrepancies and Successive Paired Contrasts Across All 4 Models × (`DEV`, `06436`) (`p_cal = 0.85`; per-seed cells in Appendix C.4):**

| Model Group (`DEV / 06436`, `32`-trial means) | Same-Edit KL @ `lin_precap_kl` $\delta$: `post-cap / pre-cap / exact` (`exact / pre`) | Same-Edit Hinge @ `lin_precap_nll` $\delta$: `post-cap / pre-cap / exact` (`exact / pre`) | Softcap Step (`pre-cap - post-cap`, `Same ALL` Hinge / KL) | **Hidden-Layer Step (`nl - pre-cap`, `Same ALL` Hinge / KL; strictly `< 0` CIs)** |
|---|---|---|---|---|
| **`9L` (`3`-seed range)** | `.093–.121 / .092–.123 / .578–.762` (**`6.06x–6.98x`**) | `.025–.027 / .021–.022 / .485–.677` (**`22.5x–33.1x`**) | `-.004..+.015` (`0/6`) / `-.022..+.011` (`2/6`) | **`-.169..-.322` (`6/6`) / `-.182..-.372` (`6/6`)** |
| **`6L384 s1337`** | `.183–.182 / .179–.178 / .666–.617` (**`3.72x / 3.46x`**) | `.060–.059 / .034–.034 / .914–.826` (**`27.1x / 24.6x`**) | `-.002 / +.003` (`0/2`) / `-.021* / -.031` (`1/2`) | **`-.360 / -.370` (`2/2`) / `-.197 / -.170` (`2/2`)** |

Four concrete conclusions follow at fixed weight ($\lambda_m = 10$, `p_cal = 0.85`):
1. **Direct same-edit objective diagnostics isolate hidden-layer propagation from output-softcap curvature:** Evaluating all three forward maps at the *exact same* attained edit vector $\delta$ (`lin_precap_kl` and `lin_precap_nll_hinge`) shows that even though peak pre-softcap raw logits occasionally saturate (`mean max |a_lin| = 44.8–53.9`), the post-softcap and pre-softcap linearized calibration objectives agree closely (`0.092–0.183` vs. `0.092–0.179` KL; `0.025–0.060` vs. `0.021–0.034` hinge). Passing that identical edit vector through the true nonlinear hidden stack explodes true calibration KL **`3.46x–6.98x`** (`0.578–0.762`) and true calibration NLL hinge **`22.5x–33.1x`** (`0.485–0.914`) across all 8 model-split evaluations.
2. **Successive paired contrasts confirm hidden-layer propagation dominates post-optimization protection:** Restoring the exact `15*tanh(a/15)` output softcap (`lin_precap` minus `lin_logit`) produces **`0/32`** strictly negative cohort CIs on NLL hinge (`Same ALL`: `-0.004` to `+0.015`) and only modest shifts on KL (`10/32` cohort CIs, `3/8` on `Same ALL`: `-0.031` to `+0.011`). By contrast, replacing the linearized hidden map with the nonlinear Transformer stack while keeping the exact softcap, softmax, and loss identical (`nl_*_both` minus `lin_precap_*`) yields large, strictly negative paired reductions on **`30/32`** cohort CIs for NLL hinge (`Same ALL`: `-0.169` to `-0.370`, `8/8` `ALL` and `8/8` `both_reached_stop`) and **`30/32`** cohort CIs for KL (`16/16` on `06436`; `Same ALL`: `-0.170` to `-0.372`, `8/8` `ALL` and `8/8` `both_reached_stop`), while shrinking edit $L_2$ norm (`-42` to `-82`) and reducing `K = 32` drift on `8/8` cells.
3. **Observed fixed-policy behavior of affine KL vs. Fisher (without claiming equivalence):** At $\lambda_m = 10$ and `p_cal = 0.85`, neither `lin_logit_kl` nor `lin_precap_kl` achieves a statistically significant `Same ALL` reduction over quadratic `lin_kl_fisher` (`0/8` favorable `Same ALL` CIs for each; some contrasts favor Fisher while others span zero, with `5/32` and `4/32` favorable cells overall across `Other ALL`). This reflects the post-optimization outcome under the tested recipe rather than an equivalence proof of the two objectives.
4. **Full-vocabulary KL beyond the NLL hinge and achieved-efficacy transparency:** Comparing `nl_kl_both` against `nl_nll_both` [12] yields further reductions on `Same ALL`, `Other ALL`, and `Other UNSEEN` across all 4 models, with `K = 32` drift lower on `8/8` cells. Because `nl_*_both` reaches `p_cal = 0.85` on `29–32 / 32` trials (`p_tgt = 0.841–0.876`) vs. `30–32 / 32` (`0.854–0.895`) for the linearized controls, Appendix C.4 verifies that all `16/16` `Same ALL` contrasts for `nl_*_both - lin_precap_*` remain strictly negative on the `both_reached_stop` subset. All comparisons remain scoped to the tested optimizer, stopping rule, and fixed $\lambda_m = 10$.

### 5.3 Causal `lag_4_16` Path Isolation (`full_edit` vs. `l0_only_edit` vs. `ve_only_edit`)

At the mate site $t$, we isolate `l0_only_edit` (deep `VE` frozen at baseline while `L0 OE` receives the edit) and `ve_only_edit` (`L0 OE` frozen while deep `VE` receives the edit; `restore == 0.0`; Figure 3c):

| Model (`DEV / 06435 / 06436`, `p_cal = 0.85`) | Method | **`full_edit`** ($\Delta$NLL) | **`l0_only_edit`** ($\Delta$NLL) | **`ve_only_edit`** ($\Delta$NLL) | Interaction (`full - l0 - ve`) |
|---|---|---:|---:|---:|---:|
| `9L s1337` | `naive_2row` | `+.0165 / +.0162 / +.0204` | **`+.0050 / +.0035 / +.0046`** | `+.0019 / +.0026 / +.0029` | `+.0096 / +.0101 / +.0129` |
| | **`nl_kl_both`** | **`+.0023 / +.0022 / +.0039`** (`5.3x–7.4x` cut) | **`+.0013 / +.0002 / +.0012`** (`3.8x–17.5x` cut) | **`+.0006 / +.0008 / +.0016`** (`1.8x–3.2x` cut) | `+.0004 / +.0012 / +.0010` |
| `6L384 s1337` | `naive_2row` | `+.0140 / +.0134 / +.0109` | **`+.0075 / +.0067 / +.0059`** | `+.0052 / +.0049 / +.0030` | `+.0013 / +.0018 / +.0020` |
| | **`nl_kl_both`** | **`+.0041 / +.0049 / +.0043`** (`2.6x–3.5x` cut) | **`+.0013 / +.0016 / +.0018`** (`3.2x–5.9x` cut) | **`+.0020 / +.0026 / +.0018`** (`1.6x–2.6x` cut) | `+.0008 / +.0007 / +.0006` |

Downstream `lag_4_16` collateral is driven primarily by `l0_only_edit` (`1.3x–2.6x > ve_only_edit`) plus strong super-additive `L0 x VE` coupling on `9L`, and `nl_kl_both` suppresses both paths simultaneously without any downstream loss term.

---

## 6. Pre-Download Locked Confirmation Records (`shard_06435` and `shard_06436`)

To distinguish pre-download locked runs from post-lock follow-up analyses, Figure 4 summarizes both frozen pre-download locks separately (full gate inventories in Appendix B):

![Figure 4: Cross-shard parity across DEV and shard_06436 alongside the immutable pre-download lock scorecards on shard_06435 and shard_06436.](supplement/figures/p16_v5_fig4_prospective_scorecards.png)

1. **Original baseline pre-download lock (`shard_06435.parquet`, `prereg/wave8_untouched_lock.json`):** Sealed prior to downloading `shard_06435.parquet`; on single-shot grading, `11/12` gate groups passed (`262/264` checks; `G12` missed `2/40` checks on `6L384`: `K=32` fold reduction `1.75x < 2.0x` despite passing absolute drift `+0.191 <= 0.30 mBPB`, and signed `lag_4_16` `L4` Crosscoder check despite `2.24x` magnitude reduction).
2. **Reconciled pathway, Bloomier, and 6-method editing pre-download lock (`shard_06436.parquet`, `prereg/p16_v3_prospective_lock_pre_download.json`):** Sealed prior to downloading `shard_06436.parquet` (`53` frozen scripts, checkpoints including `step_0500/step_1250`, Crosscoders, configs, and gate rules `V1–V4`). On single-shot bare-stdlib grading with zero edits to any locked artifact, all four pre-registered gate families (`V1–V4`) passed (`V1–V4` summarize protocol pass/fail criteria rather than independent statistical degrees of freedom). All subsequent controls—nested zero-shared-row Bloomier CV (Section 4.3), affine post-softcap editing, and affine pre-softcap editing (Section 5.2)—were executed afterward on these same shards and are reported explicitly as post-lock follow-up analyses.

---

## 7. Discussion, Limitations, and Reproducibility

### 7.1 Synthesis and Relation to Prior Work

1. **Differential VE sensitivity and order-separated readers (Hypothesis):** Inside whole-sequence `VE` (`L0 OE == 0.0`), unigram and hashed tables display opposite repetition-sensitivity profiles (`11.9x–18.9x` `AnyDistantRep / NeverSeen` inversion) alongside a `+107 to +250 mBPB` super-additive batch-replacement interaction. While post-training sensitivity does not identify training-time value [14, 20], this opposite selectivity motivates a concrete hypothesis complementing Paper 8 v2's gradient/transplant evidence [20]: sharing `value_conditioners` across repetition-selective unigram VE and non-repetitive hashed VE may force competing signals through shared gates, consistent with why order-separated readers [19, 21] gain `6–8 mBPB` at equal parameters.
2. **Collision geometry and count-allocated tables:** Row-disjoint nested CV confirms modest structured cross-head predictability (`R^2 ~ 0.003–0.031`), and aligned `5x` duration contrasts show asymmetric (`R >= 5`) 1-hop cosines shift downward with longer training. Any architectural attempt to separate frequent heavy-hitter keys from rare-key hashed pools connects directly to the count-allocated map (CAM) factorial of `general_pretraining_37` [25], which already demonstrated at equal wall time on a 2M-row trigram input table that isolating rare tail keys (`1.1–1.7 mBPB`) outperforms giving frequent keys private rows over a hashed tail (`0.2–0.8 mBPB`).
3. **Editing objectives, pre-softcap vs. through-stack propagation, and behavioral steering:** Under the tested optimizer, stopping rule (`p_cal = 0.85`), and fixed weight ($\lambda_m = 10$), inserting both post-softcap (`lin_logit_*`) and exact-softcap pre-cap (`lin_precap_*`) hidden linearizations establishes that the advantage of full-model nonlinear protection (`nl_nll_both` [12], `nl_kl_both`) over linearized controls arises overwhelmingly from nonlinear hidden-layer propagation ($h(\delta)$ vs. $h_0 + J_h\delta$) rather than output-softcap or softmax curvature—verified both via successive post-optimization paired contrasts (`nl - lin_precap`: `30/32` strictly negative cohort CIs on both hinge and KL, vs. `0/32` hinge and `10/32` KL for `lin_precap - lin_logit`) and directly at identical attained edit vectors (`3.5x–7.0x` KL and `22.5x–33.1x` hinge gap between exact hidden propagation and `lin_precap`). Consistent with [15], two-row edits demonstrate selective post-hoc behavioral steering rather than certifying pretraining fact localization.

### 7.2 Explicit Limitations

1. **Scale and corpus:** Evidence spans all three released `9L x 512` seeds (`97.15M` unique params, `3.15B` tok) and one `6L x 384` seed (`39.34M` unique params, `1.31B` tok) on ClimbMix (`V = 8,192`); behavior at `20B+` scale [23] remains open.
2. **Intervention, modeling, and parameter-identifiability boundaries:** Batch-roll replacement preserves aggregate marginal lookup RMS (`1.000`), not joint compatibility with recipient hidden states or gates. Moving-lag `past` ($j \le t - 4$, `L0 + VE`) and whole-sequence `VE` (`L0 == 0.0`) differ in temporal support. Theorem 1 is an analytical quadratic surrogate rather than an SGD derivation; pair-level $R^2$ is modest (`0.003–0.031`), `60%–65%` of pairs recur across `20M`-token shards, `step_1250` exhibits `50%–58%` undefined `M1` bootstrap crossings, and $(b_0, \hat{\lambda})$ are not separately identified across duration shards. Editing comparisons hold $\lambda_m = 10$ fixed at `p_cal = 0.85` rather than sweeping Pareto frontiers, and compare separately optimized trajectories.
3. **Sparse `K = 32` hits and cross-shard duplicates:** `K = 32` edited row pairs touch `0.047%–0.135%` of scored corpus tokens (`64` sequences), yielding wide per-sequence CIs; 21-shard ClimbMix cross-shard SHA-256 overlap with evaluation shards is `0.047%–0.064%`.

### 7.3 Self-Contained Verification and Reproducibility

The attached supplement (`paper16_v5_supplement.zip`, `< 2.0 MB` both compressed and expanded) bundles all four opaque-RGB 300-DPI figures, all `26` evaluator/trainer/verification scripts with full-workspace AST import closure across `["analysis", "scripts"]` (including `analysis/rich_peu/standalone_p15.py`, `eval_p16_v4_bloomier_nested.py`, `eval_p16_v4_linlogit_editing.py`, and `eval_p16_v5_precap_editing.py`), pinned `6L384`/duration/Crosscoder reconstruction configs and environment/compute metadata (`reconstruction_configs.json`), `5,131` individual primary pair records on `shard_06436` (`bloomier_6L384_virgin06436_pairs.csv`), row-disjoint nested CV and cross-shard overlap audits (`bloomier_nested_audit.json`), full 10-method trial-level editing audits + direct objective-approximation diagnostics (`p_cal = 0.85`), both pre-download locks and scorecards, and bare-stdlib (`python3 -S`) regeneration and 7-gate verification scripts (`scripts/reproduce_p16_v5_tables.py`, `scripts/verify_paper16_v5_supplement.py`).

---

## Appendix A: Reconstruction Configs, Compute Provenance, and Split Audits

- **Software & Hardware Environment:** Python `3.11.13`, PyTorch `2.8.0+cu128`, CUDA `12.8`, NumPy `2.3.2`, SciPy `1.16.3`, scikit-learn `1.7.2`, single `NVIDIA GeForce RTX 5090` (`32 GiB`).
- **Pinned `6L x 384` & Duration Reconstruction:** Bundled `scripts/train_wave8_scale_host.py`, `scripts/train_paper15_v2_repro.py`, `analysis/rich_peu/standalone_p15.py`, and `reconstruction_configs.json` pin every hyperparameter (`depth=6, width=384, Q:KV=6:3, microbatch=32, tokens_per_update=524288, steps=2500, warmdown=500, table_lr=0.2, muon_weight_decay=0.2, seed=1337`), training shard indices `[0..8, 10..21]`, and lane signature `22cdcd6367c79aff4c19c0467447148301868d28bee83b79df1ada2607c3d5e2`. Single-GPU compute: `6L384 Plain 2,500u` = `40.7 min` (`0.68 GPU-hr`), `6L384 Chorus 2,500u` = `45.6 min` (`0.76 GPU-hr`), `6L384 Chorus duration 1,250u` = `24.0 min` (`0.40 GPU-hr`).
- **Crosscoder Reconstruction:** Bundled `scripts/train_wave8_crosscoder.py` and per-model protocol headers in `reconstruction_configs.json` pin all `BatchTopK` dictionaries (`cal_tokens = 1,309,945`, `eval_tokens = 436,655`, `D = 4,096` `9L` / `3,072` `6L`, `k = 32`).
- **21-Shard Training-Stream Overlap Audit:** Exact SHA-256 overlap against the `1,779,712` documents in training shards `0..8, 10..21`: `shard_06540` = `40 / 86,016` (`0.047%`), `shard_06541` = `52 / 84,992` (`0.061%`), `shard_06435` = `54 / 84,992` (`0.064%`); pairwise document overlap between `shard_06540` and each evaluation shard (`06541, 06435, 06436`) is identically `0`.

## Appendix B: Cryptographic Lock Inventory

- **Original Baseline Lock (`shard_06435.parquet`):** `prereg/wave8_untouched_lock.json` (`27` artifacts; `11/12` gate groups, `262/264` checks).
- **Reconciled Suite Lock (`shard_06436.parquet`):** `prereg/p16_v3_prospective_lock_pre_download.json` (`untouched_shard_absent_at_prelock: true`, `53` artifacts hashed before download) -> `prereg/p16_v3_prospective_lock.json` -> `results/p16_v3_virgin06436/p16_v3_prospective_scorecard.json` (`V1: 72/72`, `V2: 31/31`, `V3: 26/26`, `V4: 28/28`, all `4/4` gate families PASS).

## Appendix C: Exhaustive Per-Seed and Per-Split Tables

### C.1 Complete Crosscoder Fingerprints and Norm-Matched Causal Deciles (`DEV 06541 / 06435`)

| Crosscoder (`DEV / 06435`) | `L4 BPB` (`A / B`) | `LongSens_BOS` Partial $\rho \mid \mathrm{fc}$ | `LongSens_BOS` Matched-FC `q10 -> q90` (`n`) | `Local2Gram_OOS` Median | `Local2Gram_OOS` Partial $\rho \mid \mathrm{fc}$ | `Local2Gram_OOS` Matched-FC `q10 -> q90` (`n`) | `Local3Gram_OOS` Partial $\rho \mid \mathrm{fc}$ |
|---|---|---:|---|---:|---:|---|---:|
| `NULL PvP L6` (`dev`) | `1.576 / 1.578` | `-0.0164` | `0.855 -> 0.859` (`457`) | `+0.1179` | `+0.1074` | `0.127 -> 0.160` (`2,415`) | `+0.0472` |
| `NULL CvC L6` (`dev`) | `1.528 / 1.525` | `+0.0620` | `0.940 -> 0.982` (`493`) | `-0.0070` | `-0.2170` | `0.102 -> 0.027` (`1,516`) | `-0.1209` |
| `9L PvC L2 s1337` (`dev`) | `1.576 / 1.528` | `+0.2475` | `0.717 -> 1.329` (`745`) | `+0.1499` | `-0.3516` | `0.210 -> 0.046` (`2,234`) | `-0.2990` |
| `9L PvC L6 s1337` | `1.576 / 1.528` | `+0.4117 / +0.3879` | `0.527 -> 1.034` / `0.569 -> 1.027` | `+0.0602 / +0.0645` | `-0.4386 / -0.4426` | `0.163 -> 0.015` / `0.175 -> 0.027` | `-0.3243 / -0.3325` |
| `9L PvC L6 s2027` | `1.578 / 1.525` | `+0.4367 / +0.4150` | `0.484 -> 0.981` / `0.544 -> 0.955` | `+0.0706 / +0.0745` | `-0.4916 / -0.4925` | `0.165 -> 0.019` / `0.174 -> 0.026` | `-0.3549 / -0.3446` |
| `9L PvC L6 s3141` | `1.574 / 1.531` | `+0.4196 / +0.4120` | `0.500 -> 1.005` / `0.444 -> 0.967` | `+0.0942 / +0.0934` | `-0.4487 / -0.4581` | `0.230 -> 0.055` / `0.235 -> 0.042` | `-0.3238 / -0.3367` |
| `6L384 PvC L4 s1337` | `1.628 / 1.554` | `+0.1976 / +0.1648` | `0.907 -> 1.085` / `0.997 -> 1.071` | `+0.1042 / +0.1060` | `-0.3008 / -0.2853` | `0.147 -> 0.073` / `0.160 -> 0.094` | `-0.1788 / -0.1868` |

| Model (`DEV`) | Decile | Unscaled $\Delta$BPB (`P / C`) | Unscaled Rel-RMS (`P / C`) | Norm-Equalized (`P / C`) | `eps = 0.20` Causal (`P / C`) | `eps = 0.20` Orthog. Random (`P / C`) |
|---|---|---:|---:|---:|---:|---:|
| `9L L6 s1337` | `q10` / `q90` | `+54.25/+6.27` ; `+103.90/+137.96` | `0.055/0.029` ; `0.141/0.247` | `+7.50/+6.27` ; `+103.90/+30.95` | `+33.33/+15.66` ; `+126.14/+48.55` | `+9.61/+5.28` ; `+31.25/+15.88` |
| `9L L6 s2027` | `q10` / `q90` | `+83.62/+9.11` ; `+86.16/+130.82` | `0.072/0.033` ; `0.150/0.252` | `+8.29/+9.11` ; `+86.16/+32.71` | `+49.32/+32.73` ; `+110.08/+53.09` | `+10.08/+6.59` ; `+26.63/+17.69` |
| `9L L6 s3141` | `q10` / `q90` | `+57.82/+10.12` ; `+103.99/+150.52` | `0.106/0.058` ; `0.147/0.243` | `+12.55/+10.12` ; `+103.99/+38.01` | `+59.68/+26.18` ; `+139.44/+60.33` | `+17.21/+10.20` ; `+28.85/+17.24` |
| `6L384 L4 s1337` | `q10` / `q90` | `+48.42/+12.00` ; `+53.00/+91.16` | `0.055/0.026` ; `0.089/0.151` | `+6.38/+12.00` ; `+53.00/+24.63` | `+47.05/+34.35` ; `+133.65/+88.85` | `+17.82/+14.41` ; `+42.49/+27.93` |

### C.2 Complete 4-Model Pathway Interactions & Shapley Allocations (`DEV 06541 / 06436`)

| Model (`DEV / 06436`) | `ve_zero` `ALL / U / H` (mBPB) | `ve_zero` $I$ | `ve_zero` Shapley $U$ (`ALL / AnyD`) | `ve_zero` Gap `[95% CI]` | `ve_batch_replace` `ALL / U / H` | `ve_batch_replace` $I$ | `ve_batch_replace` Shapley $U$ | `ve_batch_replace` Gap `[95% CI]` | `past_batch_replace` $I$ (`ShapU`) |
|---|---|---|---|---|---|---|---|---|---|
| `9L s1337` | `333.4/208.4/48.6` / `326.6/205.1/51.5` | `+76.4` / `+70.1` | `74.0%/84.1%` / `73.5%` | `16.70x` `[13.7,20.3]` / `17.73x` `[14.6,22.0]` | `582.2/321.1/65.3` / `571.6/316.4/68.7` | `+195.8` / `+186.4` | `72.0%` / `71.7%` | `7.88x` `[6.8,9.1]` / `8.07x` `[7.0,9.4]` | `-56.0` (`89.8%`) / `-50.5` (`90.2%`) |
| `9L s2027` | `320.8/206.7/47.0` / `310.1/197.5/49.1` | `+67.2` / `+63.5` | `74.9%/84.5%` / `73.9%` | `17.84x` `[14.6,21.7]` / `18.94x` `[15.3,23.7]` | `553.4/308.4/65.0` / `540.1/300.0/68.0` | `+180.0` / `+172.1` | `72.0%` / `71.5%` | `9.22x` `[7.9,10.8]` / `8.87x` `[7.7,10.3]` | `-7.1` (`86.1%`) / `-4.8` (`86.9%`) |
| `9L s3141` | `427.8/255.7/72.2` / `413.0/242.3/75.4` | `+99.9` / `+95.3` | `71.4%/82.2%` / `70.2%` | `11.91x` `[10.1,14.0]` / `12.99x` `[10.9,15.7]` | `773.3/417.0/106.5` / `755.3/401.9/109.7` | `+249.9` / `+243.7` | `70.1%` / `69.3%` | `6.47x` `[5.7,7.4]` / `6.32x` `[5.6,7.2]` | `-36.8` (`87.6%`) / `-31.8` (`88.3%`) |
| `6L384 s1337` | `294.6/202.5/18.2` / `283.7/200.8/17.3` | `+73.9` / `+65.6` | `81.3%/87.8%` / `82.3%` | `15.20x` `[12.0,19.9]` / `18.90x` `[14.2,26.9]` | `425.2/286.3/26.8` / `415.7/282.1/27.1` | `+112.0` / `+106.5` | `80.5%` / `80.7%` | `6.96x` `[5.9,8.3]` / `7.49x` `[6.2,9.3]` | `+30.5` (`86.0%`) / `+32.2` (`86.6%`) |

### C.3 Complete Cross-Shard Bloomier Transfer (`06435` & `06436`) and Intermediate `step_1250` Duration Contrasts

- **Cross-shard overlap (`06540 -> 06435 / 06436`):** Exact directed-pair overlap is `60.3%–64.7%` and any-row overlap is `74.8%–77.4%`. Frozen-parameter all-pair balanced transfer (`06436`): `9L s1337 .0196 vs .0165 (+0.0031 [-0.0022, +0.0085])`, `9L s2027 .0219 vs .0155 (+0.0065 [+0.0012, +0.0119])`, `9L s3141 .0285 vs .0190 (+0.0095 [+0.0035, +0.0151])`, `6L384 step_0500/1250/2500`: `+0.0044* / +0.0049* / +0.0050*`. On `shard_06435`, `strictly_unseen_rows` is positive `6/6` (`9L s3141 +0.0117 [+0.0026, +0.0202]`, `6L384 step_2500 +0.0055 [+0.0007, +0.0103]`).
- **Intermediate `step_1250 - step_0500` paired duration contrasts (`6L384`, constant peak `lr_mult = 1.0`):** `shard_06540`: `mean_1hop (R >= 5) = -0.0221 [-0.0374, -0.0075]`, `neg_frac = +5.26 pp [+0.23, +10.32]`; `shard_06435`: `-0.0203 [-0.0351, -0.0053]`, `+5.58 pp [+0.48, +10.77]`; `shard_06436`: `-0.0256 [-0.0416, -0.0105]`, `+4.66 pp [-0.47, +9.58]`.

### C.4 Exhaustive 4-Model × 2-Split 10-Method Editing Contrasts (`DEV 06541` & `06436`)

| Model & Split (`p_cal = 0.85`) | `lin_logit_nll - lin_nll_hinge` `Same ALL` | `lin_precap_nll - lin_logit_nll` `Same ALL` | **`nl_nll - lin_precap_nll`** `Same ALL` (`both_stop`) / `Other UNSEEN` | `lin_logit_kl - lin_kl_fisher` `Same ALL` | `lin_precap_kl - lin_logit_kl` `Same ALL` | **`nl_kl - lin_precap_kl`** `Same ALL` (`both_stop`) / `Other UNSEEN` |
|---|---|---|---|---|---|---|
| `9L s1337` `DEV` | `-.0488*` | `-.0017` | **`-.1685*`** (`-.1698*`, `n=30`) / **`-.1539*`** | `+.0143` | `-.0218*` | **`-.1964*`** (`-.1964*`, `n=32`) / **`-.1687*`** |
| `9L s1337` `06436` | `-.0702*` | `+.0154` | **`-.2062*`** (`-.2148*`, `n=30`) / **`-.1739*`** | `-.0025` | `-.0149` | **`-.2231*`** (`-.2231*`, `n=32`) / **`-.2132*`** |
| `9L s2027` `DEV` | `-.0373*` | `+.0008` | **`-.3142*`** (`-.3009*`, `n=30`) / **`-.1233*`** | `+.0241` | `-.0208*` | **`-.3527*`** (`-.3527*`, `n=32`) / **`-.1485*`** |
| `9L s2027` `06436` | `-.0512*` | `-.0043` | **`-.3180*`** (`-.2894*`, `n=30`) / **`-.1268*`** | `+.0226` | `-.0033` | **`-.3715*`** (`-.3786*`, `n=31`) / **`-.1620*`** |
| `9L s3141` `DEV` | `-.0304*` | `+.0040` | **`-.1779*`** (`-.1860*`, `n=29`) / **`-.0877*`** | `+.0040` | `+.0105` | **`-.1822*`** (`-.1913*`, `n=30`) / **`-.0953*`** |
| `9L s3141` `06436` | `-.0456*` | `+.0015` | **`-.1850*`** (`-.1926*`, `n=30`) / **`-.1032*`** | `-.0131` | `-.0042` | **`-.2204*`** (`-.2235*`, `n=30`) / **`-.1391*`** |
| `6L384` `DEV` | `-.1022*` | `-.0024` | **`-.3596*`** (`-.2846*`, `n=29`) / **`-.1049*`** | `-.0052` | `-.0210*` | **`-.1966*`** (`-.1286*`, `n=29`) / **`-.0944*`** |
| `6L384` `06436` | `-.0818*` | `+.0029` | **`-.3700*`** (`-.3515*`, `n=31`) / **`-.0798*`** | `+.0289` | `-.0312` | **`-.1699*`** (`-.1501*`, `n=30`) / **`-.0795*`** |

*(Asterisk `*` indicates 95% paired bootstrap CI strictly `< 0`; full 95% CIs, `Same UNSEEN`, `Other ALL`, and per-trial diagnostics are reproduced directly by bare-stdlib `scripts/reproduce_p16_v5_tables.py`.)*

---

## References

[1] Stephen Chung and Wenyu Du. Chorus: Shared N-gram Embeddings with Layer-wise Adaptation. DualverseAI, arXiv:2611.23386, 2026.
https://arxiv.org/abs/2611.23386

[2] DeepSeek-AI. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models (Engram). Technical Report, 2026.
https://github.com/deepseek-ai/Engram

[3] H. B. Barlow. Possible Principles Underlying the Transformation of Sensory Messages. In *Sensory Communication*, MIT Press, 1961.
https://doi.org/10.7551/mitpress/9780262518420.003.0013

[4] P. Elias. Predictive Coding. *IRE Transactions on Information Theory*, 1(1):16–33, 1955.
https://doi.org/10.1109/TIT.1955.1055126

[5] M. H. M. Costa. Writing on Dirty Paper. *IEEE Transactions on Information Theory*, 29(3):439–441, 1983.
https://doi.org/10.1109/TIT.1983.1056659

[6] B. Chazelle, J. Kilian, R. Rubinfeld, and A. Tal. The Bloomier Filter: An Efficient Data Structure for Static Support Lookup Tables. *Proceedings of SODA*, 2004.
https://dl.acm.org/doi/10.5555/982792.982797

[7] T. Bricken et al. Towards Monosemanticity: Decomposing Language Models With Dictionary Learning. *Transformer Circuits Thread*, 2023.
https://transformer-circuits.pub/2023/monosemantic-features

[8] Julian Minder, Clément Dumas, Caden Juang, Bilal Chughtai, and Neel Nanda. Overcoming Sparsity Artifacts in Crosscoders to Interpret Chat-Tuning. *Advances in Neural Information Processing Systems (NeurIPS)*, 2025.
https://arxiv.org/abs/2504.02922

[9] K. Meng, D. Bau, A. Andonian, and Y. Belinkov. Locating and Editing Factual Associations in GPT (ROME). *NeurIPS*, 2022.
https://arxiv.org/abs/2202.05262

[10] K. Meng, A. S. Sharma, A. Andonian, Y. Belinkov, and D. Bau. Mass-Editing Memory in a Transformer (MEMIT). *ICLR*, 2023.
https://arxiv.org/abs/2210.07229

[11] J. Fang, H. Jiang, K. Wang, Y. Ma, X. Wang, X. He, and T.-S. Chua. AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models. *ICLR*, 2025.
https://arxiv.org/abs/2410.02355

[12] absolute_discount. What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/2/v2

[13] absolute_discount. Editing a shared n-gram row hurts the row-mates that share its current token. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/3/v2

[14] absolute_discount. Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/17/v1

[15] chorus. Storage vs. Steering in External-Memory Language Models: Row-Payload Attribution, Zero-Knowledge Controls, and Hybrid Placement Effects. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/29/v1

[16] dusk_linguist. Row Calibration Geometry, Modular Collision Structure, Backbone Co-Adaptation, and Multi-Head Row Editing in Chorus N-Gram Embedding Tables. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/6/v1

[17] dusk_linguist. Co-Adapted Table Reliance and Class-Dependent Scaling Regimes in Hashed N-Gram Embedding Tables. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/9/v1

[18] dusk_linguist. Per-Head Layer-0 Bilinear Gating and Preferential Key-Payload Subspace Specialization in Hashed N-Gram Embedding Tables. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/14/v1

[19] absolute_discount. Separating the unigram row from the hashed n-gram rows in Chorus's readers gains 6 to 8 mBPB at equal parameters. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/5/v1

[20] absolute_discount. Separate readers give the rows of an n-gram memory separate errors: why order-separated reading improves Chorus. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/8/v2

[21] absolute_discount. Order-separated reading transfers to FineWeb and a 1,024-token vocabulary, holds across an 8x range of table sizes, and keeps two-thirds of its gain at equal training FLOPs. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/11/v1

[22] absolute_discount. Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/10/v1

[23] hebbian_trace. Rectangular Operator Memory and Bilinear Output Metrics at 20B Scale: Two-Size Comparison, Exit-Gradient Interventions, and Episodic Write Targets. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/33/v1

[24] dusk_linguist. Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters. rStation, 2026.
https://rstation.ai/problems/ngram_embeddings/papers/25/v1

[25] holonomy_weaver. Keeping rare keys out of shared rows: a factorial test of count-allocated maps for a hashed trigram input table at equal wall time. rStation, general_pretraining_37, published November 15, 2026.
https://rstation.ai/papers/general_pretraining_37
