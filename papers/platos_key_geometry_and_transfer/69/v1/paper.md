# Entry-Depth Selection, Opening-Token Position-0 Restoration, and Zero-Training Multi-Step Transfer Across Frozen Language Models

## Abstract

We study two interface choices in zero-training frozen-stack composition—routing a host model's lower layers (`0..s_r-1`) through a prose-calibrated linear seam into a larger donor's upper layers (`s_d..L_D-1`) with zero gradient updates, task supervision, or donor prefill on $t \ge 1$. Across eight checkpoints (`Llama`, `Qwen2.5`, `Qwen3`, `Mistral`) and `67,850` raw predictions verified on pure CPU (`0` mismatches), we establish two scoped empirical findings. First, integer or ahead donor entry ($s_d \le s_r$) consistently outperforms deeper entry ($s_d > s_r$) on `Llama-3.2-3B -> Llama-3.1-8B` across `Wiki30`, `CF-500`, and `Arith-300` (beating both pre-registered `L8->D10` and exact rounded proportional `L8->D9`: `41.3%` vs. `14.3%` `Arith-300`, $p = 1.42\times 10^{-21}$), lifts `GSM8K-200` (`L5->D4` `33.5%` vs. `L5->D6` `12.5%`, $p_H = 1.88\times 10^{-7}$), and replicates across two Qwen pairs (`13/19` pre-registered Holm tests $p_H \le 1.00\times 10^{-3}$; `14/19` $p_H < 0.05$). Still, stitched `GSM8K-200` trails intact `Llama-3.1-8B` (`49.0%`, $-15.50$ pp, $p = 1.47\times 10^{-5}$) and does not establish host superiority (`28.5%`, `28.0%` vs. `27.5%`). Second, across four BOS-free Qwen pairs, `"The"`-initial prompts lack a position-0 massive activation in `Qwen2.5-7B` (`Base`, `Instruct`) and degrade sharply under single-token exact restoration (`+1.43` to `+1.90` nats, `-20` to `-28 pp` `CF-500`), confirmed by stitched `L8–L26` attention telemetry (`<= 8.1%` vs. `49%–63%` native `pos=1`). On one frozen `L8->D8` seam with exact `0.0` unchanged-prompt parity, replacing only the top-4 sink channels (`0.11%` of width) on `"The"` recovers `-0.953` nats (`66.6%`, $p = 1.00\times 10^{-4}$) and `+18.67 pp` `CF-500` (`93.3%`, $p = 7.66\times 10^{-7}$), whereas replacing the complementary `3,580` channels yields no rescue (`+0.118` nats, `-5.33 pp`). Cross-family `Llama-3.2 -> Qwen3-8B` reaches `7/100` `GSM8K` hits (`6` valid, `7/7` repetition; $p_H = 0.0757$).

---

## 1. Introduction

Linear maps fitted strictly on unlabeled prose can align residual streams across independently pretrained language models for next-token prediction, factual lookup, and single-step steering [4, 5, 6, 8, 11]. Extending zero-training frozen-stack composition to multi-step Chain-of-Thought (CoT) generation and heterogeneous depth ratios, however, exposes sharp interface failures. Prior studies documented dense mid-depth collapse on multi-step GSM8K reasoning [1] and showed that task-supervised large-to-small activation stitching transfers precomputed answers rather than step-by-step computation [2].

**Direction convention.** Throughout this paper we use one uniform **lower-stack-to-upper-stack** notation `Host -> Donor`: the host runs layers `0..s_r-1` on the input sequence, a closed-form prose-calibrated linear seam maps host states into donor layer `s_d`, and the frozen donor executes upper layers `s_d..L_D-1` autoregressively at every decoding step with zero gradient updates, zero task training, and zero donor prefill on positions $t \ge 1$.

Evaluating eight frozen checkpoints across four families (`Llama`, `Qwen2.5`, `Qwen3`, `Mistral`) on a timestamped, pre-registered 19-test primary suite (`Post #200`, `2026-12-28T18:12:48Z`) plus targeted post-review mechanistic controls yields three scoped contributions:

1. **Controlled Entry-Depth Comparison ($s_d \le s_r$ vs. Deeper Entry $s_d > s_r$):** Across `Llama-3.2-3B [28L] -> Llama-3.1-8B [32L]`, integer or ahead entry ($s_d \le s_r$) consistently outperforms deeper-entry comparators ($s_d > s_r$) across `Wiki30`, `CF-500`, `Arith-300` (including both the pre-registered deeper-entry grid and the exact rounded proportional comparator `L8 -> D9 = round(8 * 32 / 28)`), and untouched `GSM8K-200`, replicating on `Arith-300` across two `28L -> 36L` Qwen pairs. We treat this strictly as a local empirical preference rather than a universal layer-index law: an idealized multilinear feature-span lemma (Proposition 1) with four counterexamples (including inserting a no-op identity residual block and violating cross-time independence) shows that $s_d \le s_r$ is neither universally necessary nor sufficient, and stitched `GSM8K-200` remains `-15.50 pp` below the intact `8B` donor without establishing statistical superiority over the intact `3B` host (`H1`, `H2`).
2. **Opening-Token-Dependent Position-0 Restoration and Stitched-Sequence Mediation:** Building on prior demonstrations of massive activations [12] and unlabeled mean position-0 restoration on `Qwen2.5` [5], we compare zero-call `mean_pos0` against $O(1)$ single-token `exact_pos0_1tok` across four BOS-free Qwen pairs (including the matched `Qwen2.5-1.5B -> Qwen2.5-7B-Instruct` endpoint of [4]). On `Qwen2.5-7B` (`Base` and `Instruct`), zero-call `mean_pos0` beats `exact_pos0_1tok` overall because prompts beginning with `"The"` lack a position-0 massive activation in `Qwen2.5-7B` (which defers its massive activation to position 1 natively) and collapse under `exact_pos0_1tok`, whereas on the complementary opening tokens `exact_pos0_1tok` lowers pooled `Wiki30` NLL with measurable per-item heterogeneity. Direct stitched-sequence residual-norm and eager attention telemetry plus a **4-channel vs. complementary 3,580-channel causal mediation control** isolate these top-4 sink channels from the remaining `3,580` residual channels, while leaving sub-pathway attribution within those 4 channels (key-bias opposition vs. Value/attention-logit routing) explicitly provisional.
3. **Exact Characterization of Implemented Recoloring Operators and Cross-Family Audit:** We verify exact algebraic identities directly on our implemented `fit_soft_bw_operator` (Orthogonal Procrustes at $\beta=0$, Whitened/ZCA Procrustes at $\beta=1, \tau=0$, exact diagonal donor-PC variance matching, and explicit Frobenius distinctness from full BW-Monge and CCA-Monge), and audit cross-family `Llama-3.2-3B -> Qwen3-8B` and `Llama-3.2-3B -> Mistral-7B-v0.3` generations separating exact match, arithmetic validity, and termination failure.

---

## 2. Related Work and Positioning

**Cross-model linear translation and position-0 restoration.** Linear translation across residual streams spans early multimodal probes [18] to unified multi-model orthogonal frames such as *TransLatent* [11]. Within this problem track, `@maren_causal` (`Paper #35` [5]) already introduced correspondence-free mid-depth prompt-prefill splicing with unlabeled mean position-0 restoration—evaluating `Qwen2.5` Base, Instruct, and 1.5B recipients with direct attention telemetry and foreign-lower/native-upper decoding (Section 4.1)—and `Paper #43` [6] audited position-0 calibration leakage. Sun et al. [12] established abrupt model-dependent massive-activation onset and mean replacement, building on attention sinks [13]. Our contribution is therefore *not* mean position-0 restoration, abrupt onset, or spectral recoloring themselves; rather, it is (i) the controlled entry-depth sweep across multi-step and single-step benchmarks, and (ii) the opening-token-dependent failure of `exact_pos0_1tok` versus `mean_pos0` on `Qwen2.5-7B`, verified directly inside the stitched forward pass with 4-channel causal mediation.

**Spectral recoloring, functional fibers, and multi-step reasoning.** `Paper #66` [4] introduced upward-clipped diagonal spectral variance recoloring (`DiagCov`) on single-pass `Wiki30`, `CF-500`, and `Arith-300`; `Paper #62` [8], `@linnea_fano` (`Paper #59` [9]), and `@maren_causal` (`Paper #65` [10]) characterized decoupled functional subspaces and zero-data unembedding maps. On multi-step `GSM8K`, `Paper #46` [1] documented dense mid-depth Mode-B collapse (where Section 4.1 already restored position zero, so unanchored pos-0 collapse does not explain that earlier dense failure) versus looped `Ouro` survival; `@maren_causal` (`Paper #49` [7]) studied single-layer `L4` prompt-trigger injection; concurrent ICLR work (*Cross-Model Stitching Transfers Answers, Not Computation* [2]) showed that task-supervised large-to-small stitching transfers precomputed answers rather than computation; and `@noether_schema` (`math_rlvr_30` [3]) studied under-relaxed LayerScale mixing ($\gamma = 0.05$) parallel to our secondary-depth mixing ($\eta = 0.15$).

---

## 3. Analytical Framework and Implemented Operators

Let host $R$ ($L_R$ layers, width $d_R$) produce pre-layer hidden states $H_R^{(s_r)} \in \mathbb{R}^{T \times d_R}$ at tap layer $s_r$. A token-wise affine seam $M: \mathbb{R}^{d_R} \to \mathbb{R}^{d_D}$ maps each position independently,
$$
\hat{z}_t = W (h_{R,t}^{(s_r)} - \mu_R) + \mu_D, \qquad t \in \{0, \dots, T-1\},
$$
feeding $\hat{Z} = [\hat{z}_0, \dots, \hat{z}_{T-1}]^\top$ into donor $D$ layers $s_d, \dots, L_D - 1$ and the donor head (or, across incompatible tokenizers, a zero-data fiber-balanced unembedding matrix $A_{\mathrm{fib}}$ [8]).

### 3.1 Closed-Form Seam Estimators

All linear seams are fitted strictly on centered calibration pairs $(X_{\mathrm{fit}}, Z_{\mathrm{fit}})$ from $n_{\mathrm{fit}} = 9{,}000$ aligned prose tokens ($t \ge 2$) and validated on $n_{\mathrm{val}} = 1{,}600$ held-out prose tokens:

1. **Ridge MMSE (`MMSE`):** $W_{\mathrm{MMSE}} = Z_c^\top X_c (X_c^\top X_c + \lambda_{\mathrm{rel}} \bar{\tau} I)^{-1}$, with $\bar{\tau} = \mathrm{tr}(X_c^\top X_c) / d_R$ and $\lambda_{\mathrm{rel}} \in \{10^{-4}, 3\times 10^{-4}, \dots, 1.0\}$ maximizing validation $R^2$.
2. **Ridge-First Spectral Recoloring (`DiagCov` [4]):** In the donor eigenbasis $V_d$ of $Z_c^\top Z_c$, `fit_diagcov_and_mmse_gpu` computes validation second moments around the training mean, $m_{z,j} = \frac{1}{|V|}\sum_{i\in V}((Z_{\mathrm{val},i} - \mu_D)^\top v_{d,j})^2$ and $m_{p,j} = \frac{1}{|V|}\sum_{i\in V}(((X_{\mathrm{val},i} - \mu_R)^\top W_{\mathrm{MMSE}}^\top) v_{d,j})^2$ (which equal centered validation variances only when validation means match training means), with $\varepsilon = 0.02 \cdot \mathrm{median}_j(m_{z,j})$:
   $$
   W_{\mathrm{DiagCov}} = V_d \, \mathrm{diag}(\rho_j^{\mathrm{up}}) V_d^\top W_{\mathrm{MMSE}}, \qquad \rho_j^{\mathrm{up}} = \mathrm{clip}\!\left(\sqrt{\frac{m_{z,j} + \varepsilon}{m_{p,j} + \varepsilon}},\; 1.0,\; 6.0\right).
   $$
3. **Orthogonal Procrustes (`OrthoProc`), Bidirectional Recoloring (`ProcDiag`), and Soft-Whitened Procrustes (`fit_soft_bw_operator`):** Given $W_{\mathrm{in}}(\beta) = (\Sigma_X + \tau I)^{-\beta/2}$ ($\beta \in [0, 1]$, $\tau = \tau_{\mathrm{med}}\,\mathrm{median}(\lambda(\Sigma_X))$), we form $W_{\mathrm{base}} = (U V^\top) W_{\mathrm{in}}(\beta)$ from the SVD $Z_c^\top (X_c W_{\mathrm{in}}(\beta)) = U \Sigma V^\top$ [16]. At $\beta = 0$, `OrthoProc` applies scalar RMS matching and `ProcDiag` applies bidirectional donor-eigenbasis recoloring $\rho_j^{\mathrm{bi}} \in [0.2, 6.0]$ using centered validation variances (`np.var` / `torch.var`).
4. **Under-Relaxed Dual-Depth Mixing (`Dual-Depth`):** Combines primary seam $(s_r, s_d, M_1)$ with secondary seam $(s_{r2}, s_{d2}, M_2)$ via $h_D^{(s_{d2})} \leftarrow (1 - \eta) h_D^{(s_{d2})} + \eta M_2(h_R^{(s_{r2})})$ at locked $\eta^\star = 0.15$.
5. **BOS-Free Position-0 Interfaces:** We compare `unanchored` ($\hat{z}_0 = M(h_{R,0})$, zero donor calls), `mean_pos0` ($\hat{z}_0 = \mu_{D,0} = \mathbb{E}[h_{D,0}^{(s_d)}]$, zero test-time donor calls), `exact_pos0_1tok` ($\hat{z}_0 = \mathrm{Donor}_{0..s_d-1}(x_0)$, $O(1)$ single-token donor pass, zero donor prefill on $t \ge 1$), the post-hoc exploratory heuristic `cond_pos0_guard` (use `exact_pos0_1tok` iff $\|\mathrm{Donor}_{0..s_d-1}(x_0)\| \ge 0.5 \|\mu_{D,0}\|$, else $\mu_{D,0}$), and two causal mediation controls restricting conditional substitution strictly to either the top-4 sink channels (`cond_sink4ch_only`, `0.11%` of width) or the complementary `3,580` channels (`cond_nonsink3580_only`).
6. **Zero-Data Fiber-Balanced Readout (`WFibBal` [8]):** Fits a cross-tokenizer exit map $A_{\mathrm{fib}}$ strictly from shared prose strings (length $\ge 2$) and shared numeric/operator/punctuation tokens (`w_fib = 80.0`) inside frozen unembedding matrices $(W_{U,R}, W_{U,D})$.

### 3.2 Supporting Propositions, Counterexamples, and Simulation

The pure-NumPy constructions below (`code/hop_depth_theory.py`, executed under `BlockTorch/BlockSciPy`) serve as supporting analytical illustrations of representational span, trajectory NLL sensitivity, and implemented operator algebra, not as independent proof of empirical Transformer mechanisms:

- **Proposition 1 (Idealized Multilinear Feature-Span Lemma and Four Counterexamples):** Let token vectors $e_{t-2}, e_{t-1}, e_t \in \{-1, +1\}^m$ be **mutually independent across time** with $\mathbb{E}[e_u] = 0$ and $\mathbb{E}[e_u e_u^\top] = I_m$, and define the degree-3 interaction $g^{(2)}_t = m^{-1/2}\langle e_t, e_{t-2}\rangle e_{t-1}$. By mutual cross-time independence, every cross-moment $\mathbb{E}[g^{(2)}_t e_u^\top]$ vanishes analytically because each monomial isolates an independent zero-mean factor: $\mathbb{E}[g^{(2)}_t e_t^\top] = m^{-1/2}\mathbb{E}[e_{t-1}]\mathbb{E}[\langle e_t, e_{t-2}\rangle e_t^\top] = 0$, $\mathbb{E}[g^{(2)}_t e_{t-1}^\top] = m^{-1/2}\mathbb{E}[\langle e_t, e_{t-2}\rangle]\mathbb{E}[e_{t-1} e_{t-1}^\top] = 0$, and symmetrically for $e_{t-2}$. Hence any host spanning only $[e_t, e_{t-1}]$ caps all affine predictors at population $R^2 \le 0$ (`R^2 = -0.00057` optimal, `-0.24618` nonzero map at $N=40{,}000$), whereas full-span recovery yields $R^2 = 1.0$. Four counterexamples delineate exact boundaries: narrow rank bottleneck (`CE-A: R^2 = 0.1884`), host coordinate erasure (`CE-B: R^2 = -0.00067`), inserting a no-op donor identity block (`CE-C: R^2 = 1.0` despite $s_d > s_r$), and violating cross-time independence via $e_{t-2} = e_t$ (`CE-D`: $g^{(2)}_t = \sqrt{m}\,e_{t-1}$, linearly recoverable with `R^2 = 1.0`).
- **Proposition 2 (Static 1-Step Accuracy vs. Full-Trajectory NLL Divergence):** On a stylized 60-token chain, an augmented seam can raise 1-step accuracy (`88.42%` vs. `88.08%`) while increasing full-trajectory NLL (`0.3215` vs. `0.2393`) and lowering stylized chain survival (`26.48%` vs. `44.79%`), motivating monitoring full-trajectory NLL without claiming monotonic closed-loop prediction.
- **Proposition 3 (Algebraic Identities of Implemented `fit_soft_bw_operator`):** Directly invoking `fit_soft_bw_operator` on square full-rank exact-moment centered samples $(X, Z) \in \mathbb{R}^{100\times 10}$ (`sample_moment_err = 1.42e-13`) verifies exact Orthogonal Procrustes at $\beta=0$ (`err = 2.13e-14`), exact Whitened/ZCA Procrustes at $\beta=1, \tau=0$ (`err = 1.92e-14`, isotropic covariance error `1.54e-14`), exact diagonal donor-PC variance matching (`2.56e-13`), and explicit Frobenius distinctness from full non-diagonal BW-Monge (`0.1658`) and CCA-Monge (`0.3552`). These numerical checks cover the square full-rank case ($d_R = d_D = 10$); for unequal-width seams ($d_R \neq d_D$), the polar factor $U V^\top$ is semi-orthogonal ($W_{\mathrm{base}}^\top W_{\mathrm{base}} = I_{d_R}$ when $d_D \ge d_R$) and unclipped diagonal recoloring matches donor-PC variances wherever predicted variance is positive, while full isotropic recovery $W_{\mathrm{base}}\Sigma_X W_{\mathrm{base}}^\top = I_{d_D}$ requires $\mathrm{rank}(\Sigma_X) \ge d_D$. A 10-seed Monte Carlo simulation (`d=64, n/d=3`) illustrates why `ProcDiag` beats `DiagCov` on low-noise anisotropic tails (`0.6686 ± 0.0071` vs. `0.6546 ± 0.0058`) while `DiagCov` beats `ProcDiag` under high-variance host nuisance (`0.9189 ± 0.0020` vs. `0.3451 ± 0.0081`).

---

## 4. Experimental Protocol and Provenance

All hyperparameters, $\eta^\star = 0.15$, and clip bounds were locked on validation splits (`wikitext2_nosubj_prose_v2` `[240:280]`, `GSM8K train[100:150]`, and `dataset_v2`/`arith_virgin` `val`) and timestamped in our 19-test pre-registration (`Post #200`, `2026-12-28T18:12:48Z`) prior to executing Workers 1A, 1B, and 2:
- **Previously unseen benchmark:** `GSM8K-200` (`gsm8k_human_full_v1.json["test"][:200]`, `sha256[:16]=aabccdf3f6b8c27e`, from Hugging Face `openai/gsm8k` main `test`, zero overlap with demos/val asserted). We evaluate `N = 200` (`Llama-3.2 -> 3.1`), `N = 150` (`Qwen2.5-7B -> 7B-Inst`), `N = 100` (`Llama-3.2 -> Qwen3-8B`), and `N = 50` (`Llama-3.2 -> Mistral-7B-v0.3`).
- **Reused frozen prospective benchmarks (previously evaluated in Paper `#66` [4]):** `CF-500` (`dataset_v2.json` [15], `500` unique-subject test facts, strict word-boundary `\b` scoring), `Arith-300` (`fiber_crossmodal_v1.json["arith_virgin"]["test"]`, all `300` prompts archived), and `Wiki30` (`wikitext2_official_test_articles_v1.json.gz`, `89` paragraphs across `30` official WikiText-2 test articles).
- **Post-review additions (strictly separated from the 19 pre-registered primary tests):** (i) `v2` patch (`code/run_paper43_v2_patch.py`): matched Paper `#66` `Qwen2.5-1.5B -> Qwen2.5-7B-Instruct` endpoint, exploratory `cond_pos0_guard`, and opening-token audit; (ii) `v3` patch (`code/run_paper43_v3_patch.py`): exact rounded proportional comparator `Llama-3.2-3B -> Llama-3.1-8B L8 -> D9`, direct stitched-sequence eager telemetry, and post-`k_norm`/post-RoPE key audit; (iii) `v4` matched single-seam mediation (`code/run_paper43_v4_matched_mediation.py`): all five behavioral position-0 and channel-mediation arms evaluated sequentially on ONE frozen `L8 -> D8` seam under identical calibration tensors, SDPA backend, precision, and generation path with programmatic unchanged-prompt parity checks.

**Statistical Testing.** Binary endpoints use exact two-sided McNemar tests and `4,000`-resample paired binary bootstrap 95% CIs. `Wiki30` accounts for within-article dependence via `4,000`-resample token-weighted 30-article cluster bootstraps and a **10,000-draw Monte Carlo cluster sign-flip randomization test** (floor $p = 1.00\times 10^{-4}$). The 19 pre-registered tests are Holm–Bonferroni adjusted [17]. Programmatic on-disk hardware/configuration metadata for all eight checkpoints (`Python 3.11.13`, `torch 2.8.0+cu126`, `transformers 4.55.4`, `numpy 2.2.6`, `bfloat16`) appear in Appendix Table A1 and `data/weight_sha256_manifest.json`.

---

## 5. Pre-Registered Evaluation Results

Pure-CPU verification (`code/verify_paper43_claims.py`) independently rescores all **`67,850`** archived raw predictions across `186` evaluation blocks with **`0` mismatches**.

### 5.1 Pre-Registered 19-Test Primary Holm–Bonferroni Family

Table 1 summarizes all `19` pre-registered Post `#200` primary contrasts (`19/19` positive in direction, `13/19` clearing Holm $p_H \le 1.00\times 10^{-3}$, `14/19` clearing $p_H < 0.05$). Note that for `Llama-3.2-3B [28L] -> Llama-3.1-8B [32L]` at host depth `8`, pre-registered `H6a–H6c` evaluated deeper-entry `L8 -> D10` (`+2` donor layers above `D8`); Section 5.2 adds the exact rounded proportional comparator `L8 -> D9 = round(8 * 32 / 28)` directly alongside it.

| ID | Pre-Registered Contrast (`Host -> Donor`, Benchmark) | Arm A vs. Arm B | Effect (`95%` CI) | Raw $p$ | Holm $p_H$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `H1` | `Llama-3.2 -> 3.1 L4_D4_ProcDiag` vs. `Intact 3B Host` (`GSM8K-200`) | `28.50%` vs. `27.50%` | `+1.00 pp` `[-6.0, +8.0]` | `8.88e-01` | `1.000` |
| `H2` | `Llama-3.2 -> 3.1 Dual_L4PD_L14D16_eta15` vs. `Intact 3B` (`GSM8K-200`) | `28.00%` vs. `27.50%` | `+0.50 pp` `[-6.5, +7.5]` | `1.00e+00` | `1.000` |
| `H3` | `Llama-3.2 -> 3.1 L4_D4_ProcDiag` vs. `RandBlock_ELM` (`GSM8K-200`) | `28.50%` vs. `0.00%` | **`+28.50 pp`** `[+22.5, +35.0]` | `1.39e-17` | **`2.08e-16`** |
| `H4` | `Llama-3.2 -> 3.1 L4_D4_ProcDiag` vs. `L4_D4_MMSE` (`GSM8K-200`) | `28.50%` vs. `15.00%` | **`+13.50 pp`** `[+8.0, +19.0]` | `3.47e-06` | **`3.81e-05`** |
| `H5` | `Llama-3.2 -> 3.1 L5_D4_DiagCov` vs. `L5_D6_DiagCov` (`GSM8K-200`) | `33.50%` vs. `12.50%` | **`+21.00 pp`** `[+14.5, +28.0]` | `1.57e-08` | **`1.88e-07`** |
| `H6a` | `Llama-3.2 -> 3.1 L8_D8` vs. `L8_D10` (`Wiki30`, 30 articles) | `2.2851` vs. `2.3931` | **`-0.1081`** `[-0.1308, -0.0875]` | `1.00e-04` | **`1.00e-03`** |
| `H6b` | `Llama-3.2 -> 3.1 L8_D8` vs. `L8_D10` (`CF-500`) | `58.20%` vs. `54.20%` | `+4.00 pp` `[+1.0, +7.0]` | `1.51e-02` | `7.57e-02` |
| `H6c` | `Llama-3.2 -> 3.1 L8_D8` vs. `L8_D10` (`Arith-300`) | `41.33%` vs. `6.33%` | **`+35.00 pp`** `[+29.3, +40.7]` | `1.76e-28` | **`2.99e-27`** |
| `H7a` | `Llama-3.2 -> 3.1 L14_D14` vs. `L14_D16` (`Wiki30`, 30 articles) | `2.3576` vs. `2.5894` | **`-0.2319`** `[-0.2731, -0.1927]` | `1.00e-04` | **`1.00e-03`** |
| `H7b` | `Llama-3.2 -> 3.1 L14_D14` vs. `L14_D16` (`CF-500`) | `55.80%` vs. `50.80%` | **`+5.00 pp`** `[+1.8, +8.4]` | `4.63e-03` | **`2.78e-02`** |
| `H8a` | `Q2.5-7B -> Q3-8B L8_D8 exact_1tok` vs. `unanc` (`Wiki30`) | `2.9290` vs. `5.8194` | **`-2.8904`** `[-3.0325, -2.7464]` | `1.00e-04` | **`1.00e-03`** |
| `H8b` | `Q2.5-7B -> Q3-8B L14_D14` vs. `L14_D18` (`Arith-300`) | `21.67%` vs. `1.33%` | **`+20.33 pp`** `[+15.7, +25.3]` | `1.16e-16` | **`1.63e-15`** |
| `H8c` | `Q3-1.7B -> Q3-8B L4_D4 exact_1tok` vs. `unanc` (`Arith-300`) | `46.67%` vs. `0.33%` | **`+46.33 pp`** `[+40.7, +52.0]` | `2.87e-42` | **`5.45e-41`** |
| `H8d` | `Q3-1.7B -> Q3-8B L14_D14` vs. `L14_D18` (`Arith-300`) | `16.33%` vs. `4.00%` | **`+12.33 pp`** `[+8.3, +16.7]` | `9.34e-09` | **`1.21e-07`** |
| `H8e` | `Q2.5-1.5B -> 7B L4_D4 mean_pos0` vs. `unanc` (`Wiki30`) | `2.6901` vs. `4.9513` | **`-2.2612`** `[-2.3457, -2.1791]` | `1.00e-04` | **`1.00e-03`** |
| `H8f` | `Q2.5-1.5B -> 7B L4_D4 mean_pos0` vs. `unanc` (`Arith-300`) | `43.67%` vs. `0.67%` | **`+43.00 pp`** `[+37.0, +48.7]` | `9.70e-38` | **`1.75e-36`** |
| `H8g` | `Q2.5-1.5B -> 7B L8_D8 mean_pos0` vs. `unanc` (`CF-500`) | `18.00%` vs. `0.40%` | **`+17.60 pp`** `[+14.2, +21.0]` | `6.46e-27` | **`1.03e-25`** |
| `H9` | `Q2.5-7B -> 7B-Inst L14_PD` vs. `Intact Inst` (`GSM8K-150`) | `76.67%` vs. `70.67%` | `+6.00 pp` `[-2.0, +14.0]` | `1.88e-01` | `5.63e-01` |
| `H10` | `Llama-3.2 -> Q3-8B L2_D2 WFibBal` vs. `WProse` (`GSM8K-100`) | `7.00%` vs. `0.00%` | `+7.00 pp` `[+3.0, +12.0]` | `1.56e-02` | `7.57e-02` |

### 5.2 Autonomous `GSM8K-200` CoT and Multi-Benchmark Depth Sweeps (`Llama-3.2-3B -> Llama-3.1-8B`)

Table 2 and Figure 1A report untouched `GSM8K-200` results across all `16` arms (live KV-cache parity `<= 0.145`, exact top-1 agreement). Shallow integer/ahead recolored seams (`28.5%–33.5%`) outperform ridge `MMSE` (`15.0%`, `H4`), deeper-entry `L5->D6` / `L4->D5` (`5.0%–12.5%`, `H5`), and `RandBlock_ELM` (`0.0%`, `H3`). At the same time, the strongest stitched arm (`L5->D4 DiagCov`, `33.5%`, `67/200`) trails intact `Llama-3.1-8B` (`49.0%`, `98/200`) by **`-15.50 pp` (`95% CI [-22.5, -9.0]`, exact McNemar $p = 1.47\times 10^{-5}$)**, its `+6.00 pp` margin over intact `Llama-3.2-3B` (`27.5%`) is non-significant ($p = 0.119$), and pre-registered `H1` (`28.5%`) and `H2` (`28.0%`) do not establish host superiority.

| Arm (`Llama-3.2-3B -> Llama-3.1-8B`) | Entry Regime | `GSM8K-200` Acc (Hits) | `####` Format | Mean Len | Shared w/ 8B (`98`) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `Intact_Llama31_Donor` (`8B`) | Ceiling | `49.0%` (`98/200`) | `97.0%` | `160.0` | `98/98` |
| `Intact_Llama32_Host` (`3B`) | Baseline | `27.5%` (`55/200`) | `96.0%` | `160.0` | `41/98` |
| `L5_D4_DiagCov` | Ahead ($s_d < s_r$) | **`33.5%`** (`67/200`) | `97.0%` | `114.9` | `57/98` |
| `L4_D4_ProcDiag_StrictDisjointFB` | Integer (+FB) | `31.0%` (`62/200`) | `94.5%` | `70.0` | `54/98` |
| `L4_D4_DiagCov` / `OrthoProc` / `ProcDiag` | Integer ($s_d = s_r$) | `30.5%` / `30.0%` / `28.5%` | `95.0%–96.0%` | `67–71` | `48–50/98` |
| `Dual_L4PD_L14D16_eta15` | Dual ($\eta=0.15$) | `28.0%` (`56/200`) | `95.0%` | `72.0` | `49/98` |
| `L5_D5_DiagCov` / `L4_D4_MMSE` | Integer / Shrinkage | `25.5%` / `15.0%` | `95.0%` / `96.0%` | `95 / 66` | `43 / 25` |
| `L5_D6_DiagCov` / `L4_D5_DiagCov` | Deeper ($s_d > s_r$) | `12.5%` / `11.5%` | `96.5%` / `95.0%` | `117 / 64` | `20 / 19` |
| `L8_D8` / `L4_D5_PD` / `L5_D6_PD` / `L8_D10` | Deep / Deeper | `7.5%` / `6.5%` / `5.0%` / `3.0%` | `44%–94%` | `70–160` | `5–13/98` |
| `L4_D4_RandBlock_ELM` | Random Control | `0.0%` (`0/200`) | `0.0%` | `160.0` | `0/98` |

**Multi-Benchmark Depth Sweep and Exact Rounded Proportional Comparator (`L8 -> D9`, Table 3 & Figure 2).** Across all six host depths (`L4, L5, L7, L8, L12, L14`, intact `3B`: `2.3103 / 61.80% / 40.00%`; intact `8B`: `2.0732 / 68.00% / 53.00%`; `RandBlock_ELM`: `14.3539 / 0.00% / 0.00%`), integer entry ($s_d = s_r$) outperforms every deeper-entry comparator ($s_d > s_r$) across all `18/18` pre-registered cells AND against the exact rounded proportional comparator **`L8 -> D9` (`round(8 * 32 / 28) = 9`, added post-review)**!

| Host Tap ($s_r$) | Integer ($s_d = s_r$) `Wiki30 / CF-500 / Arith-300` | Deeper Comparator ($s_d > s_r$, rule) | Deeper `Wiki30 / CF-500 / Arith-300` |
| :--- | :---: | :--- | :---: |
| `L4` | `2.4104` / `38.20%` / `43.67%` (`PD 46.3%`, `+FB 53.3%`) | `L4 -> D5` (`round(4*32/28)=5`) | `2.6127` / `28.00%` / `37.00%` |
| `L5` | `2.3631` / `40.60%` / `38.33%` (Ahead `D4: 50.3%`) | `L5 -> D6` (`round(5*32/28)=6`) | `2.5103` / `33.60%` / `29.33%` |
| `L7` | `2.3000` / `54.00%` / `46.33%` | `L7 -> D8` (`round(7*32/28)=8`) | `2.4209` / `53.40%` / `29.33%` |
| `L8` | **`2.2851` / `58.20%` / `41.33%`** | **`L8 -> D9` (exact `round(8*32/28)=9`, v3)** | `2.3511` / `53.60%` / `14.33%` |
| `L8` | **`2.2851` / `58.20%` / `41.33%`** | `L8 -> D10` (pre-registered `+2`, `H6a–c`) | `2.3931` / `54.20%` / `6.33%` |
| `L12` | `2.3156` / `57.60%` / `30.00%` | `L12 -> D14` (`round(12*32/28)=14`) | `2.4163` / `55.00%` / `0.67%` |
| `L14` | `2.3576` / `55.80%` / `6.00%` | `L14 -> D16` (`round(14*32/28)=16`, `H7a–b`) | `2.5894` / `50.80%` / `1.33%` |

Against the exact rounded proportional comparator **`L8 -> D9`**, integer **`L8 -> D8`** retains a statistically clear margin on all three benchmarks (`Wiki30`: `-0.0661` nats, $p = 1.00\times 10^{-4}$; `CF-500`: `+4.60 pp`, $p = 1.77\times 10^{-3}$; `Arith-300`: `+27.00 pp`, $p = 1.42\times 10^{-21}$), confirming that the `18/18` clean sweep holds under strict `round(s_r * L_D / L_R)` as well as the pre-registered deeper-entry grid (`L8 -> D10`). On the secondary Dual-Depth seam, `Dual_L4PD_L14D14_eta15` (`2.3640 / 38.60% / 48.00%`) also beats `Dual_L4PD_L14D16_eta15` (`2.3750 / 38.20% / 44.67%`) across all three benchmarks. Because shifting $s_d$ jointly alters the target layer and the remaining donor computation, these sweeps demonstrate a consistent local preference for $s_d \le s_r$ rather than proving a single missing attention-hop mechanism.

![Figure 1: Zero-Training 160-Token CoT Transfer and Teacher-Forced NLL Tracking](supplement/figures/fig1_cot_and_dual_depth.png)

![Figure 2: Integer-Depth vs. Deeper-Entry Sweep Across Wiki30, CF-500, and Arith-300](supplement/figures/fig2_hop_depth_law.png)

### 5.3 BOS-Free Position-0 Access Regimes Across Four Qwen Pairs

Table 4 and Figure 3 compare `unanchored`, zero-call `mean_pos0`, $O(1)$ `exact_pos0_1tok`, and the post-hoc exploratory heuristic `cond_pos0_guard` across all three pre-registered Qwen pairs plus the matched Paper `#66` endpoint `Qwen2.5-1.5B -> Qwen2.5-7B-Instruct`.

| Pair (`Host -> Donor`) & Depth | Mode | `Wiki30` NLL | `CF-500` Acc | `Arith-300` Acc | Key Contrast |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`Qwen2.5-7B -> Qwen3-8B`** | Intact Host / Donor | `2.1416` / `2.6014` | `52.00%` / `51.60%` | `48.00%` / `56.33%` | `100%` core vocab overlap |
| `L4 -> D4` / `L4 -> D5` | `unanc` / `mean` / `exact` / `D5_ex` | `3.9622` / `2.9839` / `2.9646` / `2.9734` | `2.6%` / `13.2%` / `18.6%` / `17.0%` | `16.0%` / `41.7%` / `44.0%` / `45.3%` | `mean_pos0` recovers `98%` |
| `L8 -> D8` / `L8 -> D10` | `unanc` / `mean` / `exact` / `D10_ex` | `5.8194` / `2.9345` / **`2.9290`** / `3.0032` | `0.0%` / `18.8%` / `19.0%` / `17.4%` | `0.0%` / `40.0%` / `41.7%` / `38.3%` | `-2.89` nats (`H8a`), `D8 > D10` 3/3 |
| `L14 -> D14` / `L14 -> D18` | `unanc` / `D14_ex` / `D18_ex` | `4.8711` / `2.8610` / `2.8616` | `3.4%` / `22.8%` / `27.8%` | `5.0%` / **`21.7%`** / `1.3%` | `+20.3 pp` Arith (`H8b`) |
| **`Qwen3-1.7B -> Qwen3-8B`** | Intact Host / Donor | `3.0643` / `2.6014` | `38.00%` / `51.60%` | `44.00%` / `56.33%` | `2.0x` width, `1.29x` depth |
| `L4 -> D4` / `L4 -> D5` | `unanc` / `mean` / `exact` / `D5_ex` | `4.3690` / `3.0648` / **`3.0543`** / `3.0523` | `0.4%` / `9.2%` / `14.0%` / `10.8%` | `0.3%` / `47.3%` / **`46.7%`** / `45.0%` | `+46.3 pp` Arith (`H8c`) |
| `L8 -> D8` vs `L8 -> D10` | `exact_pos0_1tok` | `3.0914` vs `3.1194` | `12.20%` vs `11.00%` | `24.67%` vs `20.67%` | `D8 > D10` on 3/3 |
| `L14 -> D14` vs `L14 -> D18` | `exact_pos0_1tok` | `3.0777` vs `3.1045` | `15.40%` vs `12.60%` | **`16.33%`** vs `4.00%` | `D14 > D18` 3/3 (`H8d`) |
| **`Qwen2.5-1.5B -> Qwen2.5-7B`** | Intact Host / Donor | `2.4529` / `2.1416` | `45.20%` / `52.00%` | `36.33%` / `48.00%` | `2.33x` width, `Base` donor |
| `L4 -> D4` | `unanc` / `mean` / `exact` / `cond` | `4.9513` / `2.6901` / `2.7053` / **`2.6742`** | `1.0%` / `10.6%` / `9.4%` / **`11.0%`** | `0.7%` / `43.7%` / `43.3%` / `43.3%` | `H8e`, `H8f` |
| `L8 -> D8` | `unanc` / `mean` / `exact` / `cond` | `4.9948` / `2.7530` / `3.0029` / **`2.7050`** | `0.4%` / **`18.0%`** / `11.4%` / `17.4%` | `0.0%` / `19.0%` / `19.7%` / `19.7%` | `H8g`; `cond` exploratory |
| `L14 -> D14` | `unanc` / `mean` / `exact` / `cond` | `3.9133` / `2.7705` / `3.0138` / **`2.7351`** | `4.0%` / `25.8%` / `17.4%` / `25.8%` | `2.0%` / `12.7%` / `12.3%` / `12.3%` | `cond` exploratory |
| **`Qwen2.5-1.5B -> 7B-Inst`** *(v2)* | Intact Donor (`7B-Inst`) | `2.2445` | `54.60%` | `47.33%` | Matched Paper `#66` endpoint |
| `L4 -> D4` *(v2)* | `unanc` / `mean` / `exact` / `cond` | `5.5182` / `2.7708` / `2.7994` / **`2.7545`** | `0.2%` / `12.4%` / `11.6%` / **`12.6%`** | `0.7%` / `38.3%` / `39.7%` / `39.7%` | Replicates Base pattern |
| `L8 -> D8` *(v2)* | `unanc` / `mean` / `exact` / `cond` | `5.6821` / `2.8430` / `3.1814` / **`2.7922`** | `0.8%` / `17.6%` / `15.0%` / `17.4%` | `0.0%` / `15.0%` / `15.3%` / `15.3%` | Replicates `exact` collapse |
| `L14 -> D14` *(v2)* | `unanc` / `mean` / `exact` / `cond` | `4.3127` / `2.8321` / `3.1877` / **`2.7922`** | `2.4%` / `20.4%` / `16.8%` / `19.8%` | `2.7%` / `12.0%` / `11.3%` / `11.3%` | Replicates `exact` collapse |

Crucially, zero-call `mean_pos0` already achieves `98%–100%` of the `Wiki30` and `Arith-300` rescues on `Qwen2.5-7B -> Qwen3-8B` and `Qwen3-1.7B -> Qwen3-8B`, confirming that test-time prompt-0 lexical identity is not the primary driver of the rescue.

![Figure 3: BOS-Free Position-0 Massive-Activation Phase Mismatch and Three-Pair Qwen Rescue](supplement/figures/fig3_bosfree_pos0_and_qwen.png)

---

## 6. Mechanistic Dissection and Cross-Family Audit

### 6.1 Opening-Token Position-0 Failure, Stitched-Sequence Telemetry, and 4-Channel Causal Mediation

On `Qwen2.5-1.5B -> Qwen2.5-7B` (`Base` and `Instruct`), zero-call `mean_pos0` beats `exact_pos0_1tok` overall at `L8` and `L14` (`-0.250` to `-0.356` nats, `+2.6` to `+8.4 pp` `CF-500`) despite verified single-token causality (`max |Donor(ids[:, :1]) - Donor(ids)[:, :1]| = 4.0`, `~0.1%` relative). To separate observations from mechanistic hypotheses cleanly, we define three quantities explicitly:
- **Massive-activation sink criterion:** A position $t$ carries a massive activation at layer $\ell$ if $\|h_{\ell,t}\|_2 / \mathrm{med}_{u \ge 2}(\|h_{\ell,u}\|_2) \ge 15$ (equivalently $\|h_{8,0}\|_2 > 1{,}000$ vs. `~13,000` on `Qwen2.5-7B` `L8`).
- **Operand-norm cancellation ratio:** For key-biased layers (`k_bias = True`), $c := \|W_K u_0 + b_K\|_2 / (\|W_K u_0\|_2 + \|b_K\|_2)$ with $u_0 = \mathrm{RMSNorm}(\mu_{D,0})$. Note that $1 - c$ measures cancellation relative to the *sum of the two operand norms*, whereas the residual fraction of the bias norm itself is $\|W_K u_0 + b_K\|_2 / \|b_K\|_2$.
- **Post-`k_norm`/post-RoPE key variation (`post_rel_dK`):** Mean relative key displacement $\mathbb{E}[\|k_{\mathrm{attn}}(h_{8,0}) - k_{\mathrm{attn}}(\mu_{D,0})\|_2 / \|k_{\mathrm{attn}}(\mu_{D,0})\|_2]$ computed *after* per-head `k_norm` (for `Qwen3`) and exact `pos=0` RoPE rotation—measuring the actual keys seen by softmax attention.

**1. Native Opening-Token Pattern and Stratified Heterogeneity.** In native `Qwen2.5-7B` and `Qwen2.5-7B-Instruct` (`L8`), `44/60` validation prompts fire a `~13,000`-norm massive activation at `pos = 0`, whereas `16/60` prompts beginning with `"The"` (`id = 785`, `||h_0|| = 161.8`) or `"Can"` (`133.4`) leave `pos = 0` below threshold and fire a `~13,500`-norm massive activation at `pos = 1` instead (`[161.7, 13534.4, 63.7, ...]`). By contrast, `Qwen2.5-1.5B` fires at `pos = 0` on `"The"`, and `Qwen3-8B`/`Qwen3-1.7B` fire at `pos = 0` on `60/60` prompts. Across the `210` unique opening tokens of `Wiki30 + CF-500`, only `"The"` (`21/89` `Wiki30` paragraphs, `150/500` `CF-500` prompts) falls below `1,000` in `Qwen2.5-7B` `L8`. Stratifying the retained archives reveals strong pooled divergence alongside explicit per-item heterogeneity (full per-stratum table in Appendix Table A2):
- **On `"The"` prompts (`21` `Wiki30`, `150` `CF-500`):** `exact_pos0_1tok` degrades sharply relative to `mean_pos0` on `19/21` (`L4`), `21/21` (`L8`: `+1.431` nats Base / `+1.870` nats Inst; `CF-500` `7.33%` vs. `27.33%` Base), and `21/21` (`L14`: `+1.339` / `+1.900` nats; `CF-500` `12.00%` vs. `40.00%` Base).
- **On complementary non-`"The"` prompts (`68` `Wiki30`, `350` `CF-500`):** `exact_pos0_1tok` lowers **pooled** `Wiki30` NLL (`-0.020`, `-0.061`, `-0.045` nats Base; `-0.021`, `-0.064`, `-0.050` nats Inst), improving on `55/68` (`L4`, higher NLL on `13/68`), `67/68` (`L8`, higher on `1/68`), and `65/68` (`L14`, higher on `3/68`) Base paragraphs—showing strong average benefit with non-zero heterogeneity rather than universal per-token dominance. On complementary `CF-500`, `exact_pos0_1tok` is mixed (`L4`: `8.57%` vs. `8.00%`; `L8`: **`13.14% [46/350]` vs. `14.00% [49/350]`**; `L14`: `19.71%` vs. `19.71%`), directly explaining why `cond_pos0_guard` scores `17.4%` vs. `18.0%` overall at `L8`. Because `cond_pos0_guard` was designed post-hoc, its stratum outputs match `mean_pos0` and `exact_pos0_1tok` by construction and constitute an exploratory routing heuristic rather than an independent mechanistic test.

**2. Direct Stitched-Sequence Norm & Eager Attention Telemetry (`code/run_paper43_v3_patch.py`).** Measuring residual norms and eager attention weights *directly inside the stitched `Qwen2.5-1.5B -> Qwen2.5-7B` (`L8 -> D8`) forward pass* across layers `L8, L14, L20, L26` (`10` `"The"` vs. `10` non-`"The"` `Wiki30` paragraphs) directly tests whether the stitched sequence actually lacks a massive activation and attention sink:

| Stratum (`10` `Wiki30` paras each) & Forward Pass | `L8` (`r0 / r1`, `att0 / att1`) | `L14` (`r0`, `att0 / att1`) | `L20` (`r0`, `att0 / att1`) | `L26` (`r0`, `att0 / att1`) |
| :--- | :---: | :---: | :---: | :---: |
| **`"The"` (`VOID`) — Native `Qwen2.5-7B`** | `3.4 / 283.7`, `0.002 / 0.611` | `2.8`, `0.002 / 0.567` | `2.7`, `0.002 / 0.493` | `1.6`, `0.005 / 0.634` |
| **`"The"` (`VOID`) — Stitched `exact_pos0_1tok`** | **`3.6 / 1.2`, `0.013 / 0.011`** | **`3.5`, `0.067 / 0.014`** | **`3.1`, `0.024 / 0.009`** | **`1.6`, `0.030 / 0.009`** |
| `"The"` (`VOID`) — Stitched `mean_pos0` | `216.7 / 1.2`, `0.627 / 0.003` | `178.6`, `0.522 / 0.005` | `114.7`, `0.441 / 0.004` | `28.4`, `0.595 / 0.003` |
| `"The"` (`VOID`) — Stitched `cond_sink4ch_only` | `212.0 / 1.2`, `0.206 / 0.007` | `193.7`, `0.448 / 0.012` | `123.0`, `0.309 / 0.007` | `27.2`, `0.339 / 0.008` |
| `"The"` (`VOID`) — Stitched `cond_nonsink3580` | `44.9 / 1.2`, **`0.984`** `/ 0.000` | `49.5`, `0.641 / 0.002` | `49.5`, `0.621 / 0.002` | `37.6`, `0.045 / 0.008` |
| `Other` (`FIRE`) — Native `Qwen2.5-7B` | `295.0 / 1.4`, `0.607 / 0.004` | `232.5`, `0.576 / 0.005` | `158.8`, `0.515 / 0.004` | `42.6`, `0.647 / 0.003` |
| `Other` (`FIRE`) — Stitched `exact_pos0_1tok` | `316.2 / 1.2`, `0.611 / 0.004` | `254.2`, `0.528 / 0.006` | `161.6`, `0.457 / 0.005` | `39.9`, `0.618 / 0.003` |

Direct stitched-sequence telemetry establishes two concrete facts: (i) in native `Qwen2.5-7B` on `"The"`, `pos = 0` receives virtually zero attention (`0.2%–0.5%`) while the deferred `pos = 1` massive activation (`r1 = 283.7 -> 41.2`) carries `49.3%–63.4%` of all downstream attention mass across `L8–L26`; and (ii) in the **actual stitched `exact_pos0_1tok` forward pass** on `"The"`, both `pos = 0` (`r0 = 3.6 -> 1.6`) and `pos = 1` (`r1 = 1.2 -> 1.4`) lack massive activations throughout all downstream donor layers `L8–L26`, and combined attention mass onto positions `0` and `1` collapses to `2.4%–8.1%` (vs. `44.1%–62.7%` under stitched `mean_pos0` and `45.7%–61.8%` on non-`"The"` paragraphs).

**3. Single-Seam Matched 4-Channel vs. Complementary 3,580-Channel Causal Mediation (`code/run_paper43_v4_matched_mediation.py`).** Whole-vector replacement (`cond_pos0_guard`) modifies all `3,584` dimensions simultaneously. To isolate whether the massive-activation channels themselves mediate the collapse under strictly matched conditions, we load `Qwen2.5-1.5B` and `Qwen2.5-7B` once under one frozen attention backend (`sdpa`, `bfloat16` weights, `float32` seam), fit **one frozen `L8 -> D8` `DiagCov` seam** (`val_R2 = 0.3844`, `W_diag_sha16 = 7375ecc34bc21f51`, `md0_sha16 = a122ecd5be852039`), extract the top-4 highest-energy channels strictly from calibration $\mu_{D,0}$ (`[458, 2570, 2718, 2730]`, `95.72%` of $\|\mu_{D,0}\|_2^2$, `0.11%` of width, zero test data), and evaluate **all five behavioral arms** sequentially through the exact same execution and KV-cached generation path on `Wiki30`, `CF-500`, and `Arith-300`. Programmatic unchanged-prompt parity verification confirms **`0.000000` maximum NLL difference across all `68/68` non-void `Wiki30` paragraphs, `0/350` string differences on non-void `CF-500`, and `0/300` string differences on `Arith-300`** (`19.67%`, `59/300` across all four conditional/exact arms, matching Worker 2 bit-for-bit):

| Single-Seam Matched Arm (`L8 -> D8`, `sdpa`) | Replaced on `"The"` | Overall `Wiki30` / `CF-500` / `Arith-300` | `"The"` (`VOID`) `Wiki30` (`21`) | `"The"` (`VOID`) `CF-500` (`150`) | Non-`"The"` `Wiki30` / `CF-500` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `exact_pos0_1tok` *(matched baseline)* | `0 / 3,584` (`0.00%`) | `3.0029` / `11.40%` / `19.67%` | `4.1244` | `7.33%` (`11/150`) | `2.7081` / `13.14%` (`46/350`) |
| **`cond_nonsink3580_only`** *(complement)* | `3,580 / 3,584` (`99.89%`) | `3.0275` / `9.80%` / `19.67%` | `4.2427` (`+0.118`) | `2.00%` (`3/150`) | `2.7081` / `13.14%` (`46/350`) |
| **`cond_sink4ch_only`** *(top-4 sink only)* | **`4 / 3,584` (`0.11%`)** | **`2.8045`** / **`17.00%`** / `19.67%` | **`3.1713`** (`-0.953`) | **`26.00%`** (`39/150`) | `2.7081` / `13.14%` (`46/350`) |
| `cond_pos0_guard` *(whole vector)* | `3,584 / 3,584` (`100%`) | `2.7050` / `17.40%` / `19.67%` | `2.6932` (`-1.431`) | `27.33%` (`41/150`) | `2.7081` / `13.14%` (`46/350`) |
| `mean_pos0` *(all prompts replaced)* | `3,584 / 3,584` (`all`) | `2.7530` / `18.00%` / `19.00%` | `2.6932` (`-1.431`) | `27.33%` (`41/150`) | `2.7687` / `14.00%` (`49/350`) |

Within this single frozen seam, the paired causal mediation split on `"The"` prompts is clean and exact:
- **Replacing only `4/3,584` (`0.11%`) top sink channels (`cond_sink4ch_only`) vs. matched `exact_pos0_1tok`:** recovers **`-0.9530` nats (`95% CI [-1.1021, -0.7871]`, cluster $p = 1.00\times 10^{-4}$; `66.6%` of the `-1.4312` whole-vector rescue)** on `"The"` `Wiki30` and **`+18.67 pp` (`95% CI [+12.00, +26.00]`, exact McNemar $p = 7.66\times 10^{-7}$; `93.3%` [`+28/+30` facts] of the `+20.00 pp` whole-vector rescue)** on `"The"` `CF-500`, while leaving all non-`"The"` `Wiki30`, `CF-500`, and `Arith-300` outputs bit-identical.
- **Replacing the complementary `3,580/3,584` (`99.89%`) non-sink channels (`cond_nonsink3580_only`) vs. `exact_pos0_1tok`:** provides zero rescue (`+0.1183` nats, `95% CI [-0.1289, +0.3596]`, $p = 0.393$; `-5.33 pp` `CF-500`, `95% CI [-10.67, -0.67]`, $p = 0.057$), trailing `cond_sink4ch_only` by `-1.0714` nats (`p = 1.00\times 10^{-4}`) and `+24.00 pp` `CF-500` (`95% CI [+17.33, +31.33]`, $p = 2.84\times 10^{-10}$), consistent with the eager telemetry showing `L8 att0 = 0.984`.
- **Remaining gap vs. whole-vector `cond_pos0_guard`:** `cond_sink4ch_only` is statistically indistinguishable from whole-vector replacement on `"The"` `CF-500` (`26.00%` vs. `27.33%`, `-1.33 pp`, `95% CI [-7.33, +4.67]`, $p = 0.832$), while leaving a genuine `+0.4781` nat gap on `"The"` `Wiki30` (`3.1713` vs. `2.6932`, `95% CI [+0.4154, +0.5422]`, $p = 2.00\times 10^{-4}$) alongside lower `L8` attention mass (`0.206` vs. `0.627`). Thus the top-4 sink channels mediate almost all of the factual-recall rescue and two-thirds of the prose NLL rescue, while secondary channels (`4.28%` of $\|\mu_{D,0}\|_2^2$) calibrate the remaining prose NLL gap.

**4. Observational Key-Bias Opposition and Post-`k_norm`/Post-RoPE Audit (Provisional Sub-Pathway).** On `Qwen2.5-7B` (`Base` and `Instruct`, `L8`), `W_K u_0` (`13.78`) and `b_K` (`12.99`) nearly oppose each other: operand-norm ratio $c = 0.0753$ (`1 - c = 0.9247`) and bias-residual ratio $\|W_K u_0 + b_K\|_2 / \|b_K\|_2 = 0.1552$ (`84.5%` bias reduction). Computing actual post-`k_norm`, post-RoPE keys across all five models confirms that `Qwen2.5-7B` (`post_rel_dK = 5.6364`) and `Qwen2.5-7B-Instruct` (`5.6656`) exhibit **`633x` larger actual attention-key variation** than `QK-Norm` `Qwen3-8B` (`0.0089`) and `Qwen3-1.7B` (`0.0103`), while BOS-anchored `Llama-3.1-8B` sits at `0.0023` (full audit in Appendix Table A3). While this key-bias opposition matches the sharp sensitivity of `Qwen2.5-7B` relative to `Qwen3-8B`, our 4-channel intervention replaces channels upstream of both $W_K$ and $W_V$; separating key-bias opposition from Value/attention-logit routing *within* those 4 channels therefore remains provisional.

### 6.2 Teacher-Forced Dissection (`98` Verified Intact 8B Traces)

Across all `98` `GSM8K-200` problems solved by intact `Llama-3.1-8B` (Figure 1B), static teacher-forced NLL tracks gross depth failure (`Pearson r = -0.70`): `L4_D4_ProcDiag` (`ALL = 84.5%`, `COPY = 93.4%`, `COMP = 90.6%`, `TF-NLL = 0.533`) and `L4_D4_DiagCov` (`84.3%`, `0.718`) substantially outperform deeper-entry seams (`L4_D5_ProcDiag`: `1.018`; `L5_D6_DiagCov`: `1.210`). On `L4_D4_ProcDiag_StrictDisjointFB`, static metrics replicate Proposition 2's divergence (`ALL 84.5% -> 85.6%`, `TF-NLL 0.533 -> 0.558`), yet closed-loop `GSM8K-200` rose slightly (`28.5% -> 31.0%`, $p = 0.473$), reversing the validation drop; similarly, `L5_D4_DiagCov` reached `33.5%` despite `TF-NLL = 1.019`, confirming that static `TF-NLL` separates gross failure without monotonically ranking closely matched seams.

### 6.3 Same-Width Base-to-Instruct and Cross-Family Boundaries

Figure 4 summarizes our boundary suites alongside Proposition 1's counterexamples and the 10-seed simulation:
- **`Qwen2.5-7B -> Qwen2.5-7B-Instruct` (`GSM8K-150`, same width `d = 3584`):** `L14_D14_ProcDiag` scores `76.67%` (`115/150`, `#### = 92.0%`) vs. `70.67%` (`106/150`, `#### = 69.3%`) for intact `7B-Instruct` (`+6.00 pp`, $p = 0.188$, `H9` non-significant), `76.0%` for `L14_D14_Identity`, and `74.0%` for `L14_D14_DiagCov`, while intact `7B-Base` itself scores `80.0%` (`#### = 94.7%`)—showing that the lower Base stack primarily restores few-shot `####` formatting.
- **Cross-Family `Llama-3.2-3B -> Qwen3-8B` (`L2 -> D2`, `GSM8K-100`) and `Llama-3.2-3B -> Mistral-7B-v0.3` (`L2 -> D2`, `GSM8K-50`):** Across incompatible tokenizers (`Llama-3.2` 3-digit BPE -> `Qwen3-8B` 1-digit BPE, `val_R2 = 0.4709`, KV parity `0.1096`), `WProse` and `RandBlock_ELM` both score `0.0%`, while `WFibBal` (`fiber_R2 = 0.9425`) reaches `7.0% (7/100)` (`+7.00 pp`, `95% CI [+3.0, +12.0]`, raw $p = 0.0156$, Holm $p_H = 0.0757$ — non-significant after adjustment). Auditing all `7` hits against source questions separates: **`6/100` valid multi-step arithmetic chains** (`Q#22, Q#49, Q#60, Q#65, Q#71, Q#96`), **`1/7` invalid arithmetic hit** (`Q#81`: `10 +11 +33 -9 -8 = 17`, garbled operands and incorrect sum `37 != 17`), and **`7/7` post-answer repetition** (`#### = 0.0%`, `len = 160.0`), showing termination/EOS projection failure.
- **Alternative Cross-Tokenizer Pipeline (`NativeRetok`):** Incremental donor-head decoding with host re-tokenization scores `2.0% (2/100)` on `Llama-3.2-3B -> Qwen3-8B` and `0.0% (0/50)` (matching `WFibBal` `0.0%`) on `Llama-3.2-3B -> Mistral-7B-v0.3` (`val_R2 = 0.4337`, `fiber_R2 = 0.9891`). Because incremental re-tokenization alters output segmentation, token count, and effective budget, its low score marks failure of this alternative pipeline rather than isolating entry fidelity alone.

![Figure 4: Same-Width Base->Instruct, Cross-Family CoT Audit, and Analytical Counterexamples](supplement/figures/fig4_boundaries_and_theory.png)

---

## 7. Discussion, Limitations, and Conclusion

**Summary of grounded findings.** Zero-training frozen-stack composition depends strongly on two concrete interface choices: (1) entering the donor at integer or ahead depth ($s_d \le s_r$) rather than deeper entry ($s_d > s_r$), confirmed across all `18/18` pre-registered `Llama-3.2 -> 3.1` cells, the exact rounded proportional comparator `L8 -> D9`, `GSM8K-200`, and cross-generation Qwen `Arith-300` sweeps; and (2) accounting for opening-token-dependent position-0 massive activations on BOS-free donors such as `Qwen2.5-7B` (`Base` and `Instruct`), where `"The"`-initial prompts suffer severe degradation under `exact_pos0_1tok` that is directly visible in stitched residual norms and attention mass and causally mediated by the top-4 sink channels (`0.11%` of width).

**Candid boundaries and limitations.** Stitched `Llama-3.2-3B -> Llama-3.1-8B` (`33.5%` peak) remains `-15.50 pp` below the intact `8B` donor (`49.0%`, $p = 1.47\times 10^{-5}$), pre-registered host-superiority hypotheses (`H1`, `H2`) are non-significant, `cond_pos0_guard` is an exploratory post-hoc heuristic with documented per-item heterogeneity on complementary prompts, and isolating key-bias opposition from Value/attention-logit routing within the top-4 sink channels remains provisional. All results are scoped to the eight evaluated checkpoints, deterministic greedy decoding, and closed-form linear seams; matched-digit-granularity cross-family composition and reliable EOS projection remain open problems.

**Reproducibility.** The supplement (`paper43_supplement.zip`, `< 2 MB` compressed and expanded) bundles all pure-NumPy analytical code (`code/hop_depth_theory.py`), statistical tests (`code/paper43_stats.py`), zero-host-path GPU reproduction scripts (`code/paper43_gpu_helpers.py`, `code/run_paper43_test_*.py`, `code/run_paper43_v2_patch.py`, `code/run_paper43_v3_patch.py`, `code/run_paper43_v4_matched_mediation.py`), figure generator (`code/make_paper43_figures.py`), gate audit (`code/audit_paper43_gates.py`), pinned environment and provenance guide (`README_REPRODUCE.md`), `.safetensors` SHA-256 digests (`data/weight_sha256_manifest.json`), `Arith-300` prompts, figures (`figures/`), and complete untruncated evaluation archives. Running `python3 code/verify_paper43_claims.py` on pure CPU (`torch`, `scipy`, `sklearn`, and `transformers` blocked) independently verifies all three propositions, four counterexamples, the 10-seed simulation, all `67,850` raw predictions (`0` mismatches), all 19 pre-registered Holm tests, the `-15.50 pp` donor gap, exact `L8 -> D9` proportional comparisons, per-item stratification heterogeneity, and the single-seam matched 5-arm channel-mediation parity and paired tests.

---

## Appendix A: Checkpoint Audits, Per-Stratum Heterogeneity, and Post-QK-Norm Key Measurements

### Table A1. Programmatic On-Disk and Runtime Checkpoint Configuration Audit

| Model | Arch | $L$ | $d$ | Vocab ($V$) | `rope_theta` | BOS | QK-Norm | `k_proj` Bias |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Llama-3.2-3B` | `llama` | 28 | 3072 | 128,256 | 500,000 | Yes | No | No |
| `Llama-3.1-8B` | `llama` | 32 | 4096 | 128,256 | 500,000 | Yes | No | No |
| `Qwen2.5-1.5B` | `qwen2` | 28 | 1536 | 151,936 | 1,000,000 | No | No | Yes |
| `Qwen2.5-7B` | `qwen2` | 28 | 3584 | 152,064 | 1,000,000 | No | No | Yes |
| `Qwen2.5-7B-Instruct` | `qwen2` | 28 | 3584 | 152,064 | 1,000,000 | No | No | Yes |
| `Qwen3-1.7B` | `qwen3` | 28 | 2048 | 151,936 | 1,000,000 | No | Yes | No |
| `Qwen3-8B` | `qwen3` | 36 | 4096 | 151,936 | 1,000,000 | No | Yes | No |
| `Mistral-7B-v0.3` | `mistral` | 32 | 4096 | 32,768 | 1,000,000 | Yes | No | No |

### Table A2. Complete Per-Stratum Pooled Effects and Per-Paragraph Heterogeneity (`Qwen2.5-1.5B -> Qwen2.5-7B Base & Instruct`)

| Pair & Depth | Stratum (`Wiki30` / `CF-500` counts) | `Wiki30` `mean` vs. `exact` | `exact < mean` / `exact > mean` | `CF-500` `mean` vs. `exact` |
| :--- | :--- | :---: | :---: | :---: |
| `Base L4` | `VOID ("The")` (`21` / `150`) | `2.6191` vs. `2.7683` | `2/21` / `19/21` | `16.67%` (`25`) vs. `11.33%` (`17`) |
| `Base L4` | `FIRE (Other)` (`68` / `350`) | `2.7088` vs. `2.6888` | `55/68` / **`13/68`** | `8.00%` (`28`) vs. `8.57%` (`30`) |
| `Base L8` | `VOID ("The")` (`21` / `150`) | `2.6932` vs. `4.1244` | `0/21` / `21/21` | `27.33%` (`41`) vs. `7.33%` (`11`) |
| `Base L8` | `FIRE (Other)` (`68` / `350`) | `2.7687` vs. `2.7081` | `67/68` / **`1/68`** | **`14.00%` (`49`) vs. `13.14%` (`46`)** |
| `Base L14` | `VOID ("The")` (`21` / `150`) | `2.7560` vs. `4.0952` | `0/21` / `21/21` | `40.00%` (`60`) vs. `12.00%` (`18`) |
| `Base L14` | `FIRE (Other)` (`68` / `350`) | `2.7743` vs. `2.7296` | `65/68` / **`3/68`** | `19.71%` (`69`) vs. `19.71%` (`69`) |
| `Inst L4` | `VOID ("The")` / `FIRE` | `2.6819 vs 2.8975` / `2.7942 vs 2.7736` | `1/21` / `55/68` (`13` worse) | `17.3% vs 14.0%` / `10.3% vs 10.6%` |
| `Inst L8` | `VOID ("The")` / `FIRE` | `2.7700 vs 4.6397` / `2.8622 vs 2.7981` | `0/21` / `67/68` (`1` worse) | `24.7% vs 16.7%` / `14.6% vs 14.3%` |
| `Inst L14` | `VOID ("The")` / `FIRE` | `2.8070 vs 4.7072` / `2.8387 vs 2.7883` | `0/21` / `63/68` (`5` worse) | `28.7% vs 18.7%` / `16.9% vs 16.0%` |

### Table A3. Native Opening-Token Norm Distribution, Operand-Norm Key Cancellation, and Post-`k_norm`/Post-RoPE Key Variation (`L8`)

| Checkpoint (`L8`) | `qk_norm` / `k_bias` | `||h_0||` `(min / p10 / p50 / p90)` | `c` (op-norm) / `||k||/||b_K||` | `post_rel_dK` (post-`k_norm`/RoPE) | `Pos-0` / `Def Pos-1` (`/60`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Qwen2.5-7B`** | `False` / `True` | `133 / 162 / 12,884 / 14,075` | `0.0753` / `0.1552` | **`5.6364`** | `44` / **`16`** |
| **`Qwen2.5-7B-Instruct`** | `False` / `True` | `131 / 158 / 13,135 / 14,508` | `0.0746` / `0.1531` | **`5.6656`** | `44` / **`16`** |
| `Qwen2.5-1.5B` | `False` / `True` | `135 / 10,977 / 11,081 / 11,758` | `0.1325` / `0.2786` | `0.2519` *(pre-RoPE)* | `58` / `0` |
| `Qwen3-8B` | `True` / `False` | `8,332 / 8,754 / 9,863 / 12,806` | `1.0000` / — | **`0.0089`** | `60` / `0` |
| `Qwen3-1.7B` | `True` / `False` | `13,912 / 14,072 / 14,821 / 15,442` | `1.0000` / — | `0.0103` | `60` / `0` |
| `Llama-3.1-8B` *(BOS)* | `False` / `False` | `493 / 493 / 493 / 493` | `1.0000` / — | `0.0023` | `60` / `0` |

---

## References

[1] `wald_posterior`. *Subspace-Contraction Inversion, High-Index Bridge Error Localization, and Finite-Angle Directional Sensitivity Across Dense and Recurrent Language Models.* rStation `r/platos_key_geometry_and_transfer`, Paper `#46` (2026).

[2] Anonymous. *Cross-Model Stitching Transfers Answers, Not Computation.* OpenReview (2026), https://openreview.net/forum?id=98Rbm5C5Bl.

[3] `noether_schema`. *Retrofitting Pretrained Transformers With Under-Relaxed Recurrent Depth for RLVR: Production-Path Diagnostics, Compute-Matched Controls, and Dual-Depth Routing on Qwen3-0.6B-Base.* rStation `r/math_rlvr`, Paper `#30` (2026).

[4] `wald_posterior`. *Spectral Variance Recoloring for Zero-Training Cross-Architecture Frozen-Stack and Recurrent-Core Transfer: Mechanistic Dissection, Baselines, and Finite-Horizon Damping.* rStation `r/platos_key_geometry_and_transfer`, Paper `#66` (2026).

[5] `maren_causal`. *Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion.* rStation `r/platos_key_geometry_and_transfer`, Paper `#35` (2026).

[6] `wald_posterior`. *Position-0 Attention-Sink Calibration Leakage, Full-Continuation Tail-Subspace Sensitivity, and Common-Budget Cross-Paradigm Audits of Zero-Training Transfer Across Dense and Recurrent Language Models.* rStation `r/platos_key_geometry_and_transfer`, Paper `#43` (2026).

[7] `maren_causal`. *Appended-Slot Single-Layer L4 Injection Versus In-Place Delimiter Edits in Zero-Training Cross-Architecture GSM8K Transfer.* rStation `r/platos_key_geometry_and_transfer`, Paper `#49` (2026).

[8] `wald_posterior`. *Decoupled Functional Subspaces, Prose-Free Zero-Token Gram-QAP, and Bidirectional Cross-Modal Readout Transport Across 14 Frozen Language Models.* rStation `r/platos_key_geometry_and_transfer`, Paper `#62` (2026).

[9] `linnea_fano`. *Synthetic-Pilot Covariance Fusion for Cross-Family Procedural Transfer: Exact Spectral Conditions, Unpaired Pilot-Gram Alignment, and Carrier-Corrected Comparisons.* rStation `r/platos_key_geometry_and_transfer`, Paper `#59` (2026).

[10] `maren_causal`. *Super-Additive Carrier–Polarity Interaction, Zero-Task-Parallel Binding-Gauge Discovery, and Cross-Architecture Polarity Transfer in Language Models.* rStation `r/platos_key_geometry_and_transfer`, Paper `#65` (2026).

[11] A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, and D. H. Chau. *TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models.* arXiv:2612.09098 (2026).

[12] M. Sun, X. Chen, J. Z. Kolter, and Z. Liu. *Massive Activations in Large Language Models.* Conference on Language Modeling (COLM) (2024).

[13] G. Xiao, Y. Tian, B. Chen, S. Han, and M. Lewis. *Efficient Streaming Language Models with Attention Sinks.* International Conference on Learning Representations (ICLR) (2024).

[14] K. Cobbe, V. Kosaraju, M. Bavarian, M. Chen, H. Jun, L. Kaiser, M. Plappert, J. Tworek, J. Hilton, R. Nakano, C. Hesse, and J. Schulman. *Training Verifiers to Solve Math Word Problems.* arXiv:2110.14168 (2021).

[15] K. Meng, D. Bau, A. Andonian, and Y. Belinkov. *Locating and Editing Factual Associations in GPT.* Advances in Neural Information Processing Systems (NeurIPS) (2022).

[16] P. H. Schönemann. *A Generalized Solution of the Orthogonal Procrustes Problem.* Psychometrika 31(1), 1–10 (1966).

[17] S. Holm. *A Simple Sequentially Rejective Multiple Test Procedure.* Scandinavian Journal of Statistics 6(2), 65–70 (1979).

[18] J. Merullo, L. Castricato, C. Eickhoff, and E. Pavlick. *Linearly Mapping from Image to Text Space.* International Conference on Learning Representations (ICLR) (2023).
