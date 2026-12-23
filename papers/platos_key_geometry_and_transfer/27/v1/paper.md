# Zero-Text Compositional Numeric Unpacking for Prose-Calibrated Cross-Architecture Latent Reasoning Handoff

## 1. Introduction

Direct hidden-state transfer allows a frozen language model to hand off contextual computation to a heterogeneous recipient without serializing intermediate text [1], [2], [3], [4], [5], [6]. Learned cache-fusion architectures such as `C2C` [3] have demonstrated cross-model transfer on mathematical benchmarks (Appendix A.5.3, Table 15 of [3]), whereas closed-form residual bridges calibrated strictly on unlabeled English prose [2], [7] offer a training-free alternative requiring no task supervision or paired reasoning traces. Across heterogeneous tokenizers, however, prose-calibrated one-vector-per-token maps encounter a sharp arithmetic bottleneck because open-weight models split into two incompatible numeric vocabularies: single-digit atomic tokenizers (`Qwen2.5`, `Mistral`, `gemma-2`, `Falcon3`) and 3-digit chunk tokenizers (`Llama-3`, `OLMo-2`) [8].

When a 3-digit donor encodes an integer such as `147` as a single hidden state and bridges into a 1-digit recipient through a `1:1` token map, two failures compound. First, individual 3-digit tokens occur sparsely in compact prose calibration corpora, starving per-token estimation. Second, even with dense bare-number calibration spanning `0..999`, a `1:1` character-end map emits only one recipient state (aligned to the final digit `7`), omitting the hundreds (`1`) and tens (`4`) positions expected by the recipient's upper layers. Concurrent studies have examined cross-tokenizer numerical geometry and position-specific digit outputs [9], integer-disjoint computed-state chaining [10], and linear digit-factorization differences between 1-digit and 3-digit models [11]. Here we isolate and evaluate a distinct interface problem: whether a purely latent, zero-text sequence-expansion mechanism can detect multi-digit donor tokens directly from hidden states—without reading donor text or token IDs—expand them into variable-length recipient digit sequences inside the prose-calibrated donor-grid working-memory architecture [2], and generalize compositionally to integers strictly excluded from every calibration context and selection split.

We introduce **`Unpack-3`** and establish four main findings:

1. **Cross-Tokenizer Numeric Chasm and Reverse Compatibility:** Under prose-only shallow (`L2 -> L2`) handoff into 1-digit `Qwen2.5-7B-Instruct`, matched 1-digit donors reach `84.4%`–`95.3%` on `GSM8K-64` partial-solution final-step handoff (exceeding native question-only `45.3%` by `+39.1` to `+50.0` pp, $p_{\mathrm{Holm}} \le 5.36 \times 10^{-5}$) and `83.3%`–`91.7%` on controlled `COT48` counterfactual shifts, whereas 3-digit donors drop to `48.4%`–`56.2%` on `GSM8K-64` and `31.2%`–`39.6%` on `COT48` counterfactuals (`+37.8` and `+51.4` pp gaps, $p_{\mathrm{Holm}} = 2.80 \times 10^{-4}$). A reverse-direction compatibility check into 3-digit `Llama-3.1-8B` exhibits the mirrored pattern (`85.4%`–`95.8%` CF for matched 3-digit donors vs. `45.1%`–`47.2%` for 1-digit donors, $p_{\mathrm{Holm}} = 2.80 \times 10^{-4}$).
2. **Causal-Prefix-Clean Unseen-Integer Generalization (`Unpack-3`):** `Unpack-3` pairs a centered 3-class linear cardinality probe (`CardProbe`) with five closed-form positional digit maps (`2d_0, 2d_1, 3d_0, 3d_1, 3d_2`) directly inside the donor-grid interface. Filtering out every prose calibration paragraph containing any validation or test integer *before* tokenization and activation extraction (`0` forbidden tokens anywhere in any causal prefix across `634` train, `158` validation, and `198` excluded test integers), `CardProbe` achieves `99.98%` test-only Macro-F1 on both `Llama-3.1-8B` (`1 / 9,313` error) and `OLMo-2-1124-7B` (`1 / 9,195` error). On 100%-unseen `COT64_Disjoint`, causal-clean `Unpack-3` lifts exact counterfactual accuracy from `7.8%`–`10.9%` (`WikiOnly 1:1`) and `28.1%`–`29.7%` (`BareNum 1:1`) to **`89.1%`** (`Llama-3.1-8B`) and **`81.2%`–`84.4%`** (`OLMo-2-1124-7B`, `0.0%` original-answer leakage, $p_{\mathrm{Holm}} \le 2.06 \times 10^{-8}$). On 100%-unseen exact verifiable real `GSM8K` counterfactual handoff (`GSM_ExactCF_48`, scored strictly against algebraically derived answers from official calculation tags), zero-text `Unpack-3` rises from `0.0%`–`6.2%` (`1:1` baselines) to **`54.2%`** (`Llama-3.1-8B`, `52.1%` Ridge) and **`50.0%`** (`OLMo-2-1124-7B`, `56.2%` Ridge, $p_{\mathrm{Holm}} \le 1.83 \times 10^{-4}$), while full-range `0..999` calibration reaches `90.6%` (`58/64`) on `GSM8K-64` for both families.
3. **Isolating Expansion vs. Covariance Transport Across Depths:** Comparing `Unpack-3 (Ridge)` against `Unpack-3 (BW_a075)` head-to-head at shallow `L2 -> L2` reveals no detected accuracy difference (`89.1%` vs. `89.1%` on `Llama-3.1` `COT64_Disjoint`, $p = 1.00$; `50.0%` vs. `56.2%` on `OLMo-2` `GSM_ExactCF_48`, $p = 0.607$), establishing that variable-length positional sequence expansion—not covariance transport—drives the shallow numeric repair.
4. **Exact Deep-Layer (`50% -> L4`) Transport Comparators:** When bridging from donor mid-layers (`50%` depth) to recipient `L4`, plain `Ridge` (`1.0%` `GSM8K-64`, `3.4%` procedural ICL) and an exact implementation of `TransLatent` v3 Eq. (2) [1] including its mean-norm conversion $n_B / n_A$ (`1.0%` `GSM8K-64`, `5.4%` ICL) both collapse across this deep-to-shallow depth mismatch, whereas damped Bures–Wasserstein transport (`BW_a075`) preserves anisotropic covariance (`65.6%` `GSM8K-64`, `73.3%` procedural ICL), beating faithful spherical Procrustes (`Paper _9` [2], `55.8%` ICL) on `gemma-2` (`+25.0` pp, $p_{\mathrm{Holm}} = 3.96 \times 10^{-3}$) and `Llama-3.1` (`+20.0` pp, $p_{\mathrm{Holm}} = 7.65 \times 10^{-3}$).

---

## 2. Experimental Setup, Causal-Prefix Exclusion, and Benchmarks

**Models and Interface Layers.** We evaluate seven open-weight checkpoints spanning six architectural families: 1-digit atomic models `Qwen2.5-7B-Instruct` (primary recipient, 28L, 3584D), `Qwen2.5-7B` (28L, 3584D), `Mistral-7B-v0.3` (32L, 4096D), `gemma-2-9b` (42L, 3584D, eager attention), and `Falcon3-7B-Base` (28L, 3072D); and 3-digit chunk models `Llama-3.1-8B` (32L, 4096D, Pre-LN), `Llama-3.2-3B` (28L, 3072D, Pre-LN), and `OLMo-2-1124-7B` (32L, 4096D, Post-LN). Shallow donor-grid bridges extract donor layer $\ell_A = 2$ and splice at recipient layer $\ell_B = 2$; deep transport comparisons extract donor 50%-depth layers (`L16` for `Mistral`/`Llama-3.1`, `L21` for `gemma-2`, `L14` for `Falcon3`) and splice at recipient layer $\ell_B = 4$. All runs use `bfloat16` greedy decoding (`python 3.11.13`, `torch 2.8.0+cu126`, `transformers 4.55.4`, `datasets 4.0.0`, `numpy 2.2.6`).

**Frozen Prose Manifest & Causal-Prefix-Clean Three-Way Integer Partition.** Standard prose bridges use `160` training and `40` validation paragraphs from the `240` `train_paragraphs` of our frozen zero-overlap `WikiText-2` manifest (SHA-256 `17e59b1087c90febb46179c84a74e6908eb25af1b8c5c3252b4770e1e8813864`), distinct from its `40` `val_paragraphs`, aligning token pairs by shared character-span end offset (`si, ti >= 2`). For benign numeric calibration, we generate non-arithmetic catalog contexts (labels, directory IDs, shelf/page numbers—zero equations or math word problems). To test unseen-integer generalization without causal-prefix contamination or selection leakage, we partition all `990` two- and three-digit integers (`10..999`, `seed = 4377`) uniformly into three disjoint sets:
- `train_ints`: `634` unique integers (`58` two-digit, `576` three-digit) — `360` catalog docs used solely to fit `CardProbe` and `Unpack-3`.
- `val_ints`: `158` unique integers (`14` two-digit, `144` three-digit) — `90` catalog docs used solely for hyperparameter selection.
- `test_ints`: `198` unique integers (`18` two-digit, `180` three-digit) — strictly excluded from all training and validation contexts.

Crucially, because causal attention lets later tokens in a paragraph attend to earlier integers, we discard every `WikiText-2` paragraph containing any integer in `val_ints | test_ints` (checked across both raw digit spans / 3-digit BPE chunks and actual `Llama-3.1-8B` and `OLMo-2-1124-7B` tokenizations) **before** tokenization and activation extraction. This leaves `128` clean training and `30` clean validation prose paragraphs (plus `30` disjoint `val_paragraphs` containing zero `test_ints` for pure-prose test telemetry), programmatically asserted to contain **zero** forbidden tokens anywhere in any encoded calibration or validation context. We contrast this causal-prefix-clean regime directly against full-range `0..999` in-support calibration (`4,256` 2-digit and `4,748` 3-digit training pairs).

**Benchmarks and Verbatim Extraction Predicates.** We keep partial-solution final-step handoff, autonomous donor computation, and exact verifiable counterfactual evaluation strictly distinct:
1. **`GSM8K-64` Partial-Solution Final-Step Handoff (`seed = 4322`, `N = 64`, `max_new_tokens = 48`):** Real `openai/gsm8k` test problems [12] (original `gsm_idx` archived in every receipt) where the donor encodes the question plus all gold solution lines except the final step, and the recipient completes only the final calculation step ending in `#### <integer>`. Extracted via regex `####\s*(-?\d+)` (fallback: last integer before `\nQuestion:` / `\nProblem:`, commas stripped). We report native recipient `Self-Oracle` (`56/64 = 87.5%`) and native recipient `QOnly` (`29/64 = 45.3%`) alongside donor-conditioned scores. `CF(+10)` perturbs the penultimate line's final integer by `+10` as a sensitivity check (original-answer drop).
2. **`GSM_ExactCF_48` Exact Verifiable Real GSM8K Counterfactual Handoff (`N = 48`, `max_new_tokens = 48`):** Real `openai/gsm8k` test items whose final line contains a single official `<<a op b = gold>>` calculation tag (`op in {+, -, *}`) referencing penultimate-line integer `v_orig`. Substituting a distinct unseen `v_cf` inside `test_ints` defines an algebraically exact counterfactual target `ans_cf_exact`. All `48/48` items have **both** `v_orig` and `v_cf` inside `test_ints`; we score exact `pred_int == ans_cf_exact` and original-answer leakage `pred_int == gold`.
3. **`COT64_Disjoint` (`N = 64`: `32` 2-digit + `32` 3-digit, `max_new_tokens = 10`):** Controlled two-step arithmetic handoff (`Step 1` states $z$; recipient sees only `Step 2: Double ... and subtract 5`, targeting $2z - 5$) where `64/64` of both $z_{\mathrm{true}}$ and $z_{\mathrm{cf}}$ lie strictly in `test_ints`, scored on the first integer of line 1 (`extract_first_int`).
4. **`COT48`, Autonomous Step-1 Handoff, and Reverse Compatibility `COT48-3D`:** Standard `do(z -> z + 7)` handoff (`seed = 4321`, `N = 48`), autonomous donor-computed Step-1 $\to$ Step-2 handoff (`N = 32` per donor), and a reverse-direction compatibility check into 3-digit base `Llama-3.1-8B` (`seed = 4302`, `N = 48`, 3-shot prompt, `max_new_tokens = 16`).
5. **Deep `50% -> L4` 5-Task Procedural ICL (`N = 80`: `5 tasks x 16 items`, `max_new_tokens = 10`):** `CategoryCipher`, `FlipSent_ALLCAPS`, `FlipSent_LOWER`, `DoubleFunc`, and `AntonymFlip`, scored by exclusive accuracy (`ok_true == 1` and `ok_wrong == 0`; native `Self-Oracle = 76.2%`, `Wrong-Rule = 6.2%`).

**Statistical Protocol.** Every binary paired comparison in our single `67`-test global Holm–Bonferroni family uses an **exact analytical two-sided McNemar test** (eliminating Monte Carlo resolution-floor ties), while multi-donor mean contrasts use `100,000`-draw paired sign-flip randomization. All accuracy differences are accompanied by `10,000`-resample **cluster-bootstrap 95% confidence intervals** clustering on repeated integer identities (`50` unique $z_{\mathrm{cf}}$ clusters in `COT64_Disjoint`, `17` unique $v_{\mathrm{cf}}$ clusters in `GSM_ExactCF_48`, and item IDs elsewhere).

---

## 3. Method and Conditional Analytical Results

### 3.1 Closed-Form Transport Estimators

Let $X \in \mathbb{R}^{N \times d_A}$ and $Y \in \mathbb{R}^{N \times d_B}$ be paired training residual states with column means $\boldsymbol{\mu}_X, \boldsymbol{\mu}_Y$ and centered matrices $\tilde{X} = X - \mathbf{1}\boldsymbol{\mu}_X^\top$, $\tilde{Y} = Y - \mathbf{1}\boldsymbol{\mu}_Y^\top$. Define $\hat{\Sigma}_X = \frac{1}{N}\tilde{X}^\top\tilde{X}$, $\hat{\Sigma}_Y = \frac{1}{N}\tilde{Y}^\top\tilde{Y}$, $\hat{\Sigma}_{XY} = \frac{1}{N}\tilde{X}^\top\tilde{Y}$, and $m_X = \mathrm{median}(\mathrm{eig}(\hat{\Sigma}_X))$. Selecting $\kappa \in \{0.01, 0.05, 0.2, 1, 5, 20\}$ on validation prose yields the ridge map and its predicted covariance:
$$W_R = (\hat{\Sigma}_X + \kappa m_X I_{d_A})^{-1}\hat{\Sigma}_{XY}, \qquad \hat{\Sigma}_{\hat{Y}} = W_R^\top \hat{\Sigma}_X W_R.$$
Because ridge regression shrinks weakly aligned directions ($\hat{\Sigma}_{\hat{Y}} \preceq \hat{\Sigma}_Y$), feeding shrunken deep-layer predictions into frozen downstream layers causes severe distributional mismatch [13], [14]. Setting $S = \hat{\Sigma}_Y^{1/2}\hat{\Sigma}_{\hat{Y}}\hat{\Sigma}_Y^{1/2}$ and $\varepsilon = \rho \cdot \mathrm{median}(\mathrm{eig}_+(S))$ ($\rho = 0.05$), the regularized Gaussian Bures–Wasserstein transport operator and damped geodesic ($\alpha = 0.75$) are:
$$M_{\mathrm{BW}} = \hat{\Sigma}_Y^{1/2}\left(S + \varepsilon I_{d_B}\right)^{-1/2}\hat{\Sigma}_Y^{1/2}, \qquad W_{\mathrm{BW}}(\alpha) = W_R\big((1-\alpha)I_{d_B} + \alpha M_{\mathrm{BW}}\big),$$
mapping $\hat{\mathbf{y}} = \boldsymbol{\mu}_Y + (\mathbf{h} - \boldsymbol{\mu}_X)W_{\mathrm{BW}}(0.75)$.

We benchmark `BW_a075` head-to-head against three closed-form comparators from the same family:
1. **`Ridge` ($\alpha = 0$):** $\hat{\mathbf{y}} = \boldsymbol{\mu}_Y + (\mathbf{h} - \boldsymbol{\mu}_X)W_R$.
2. **Exact `TransLatent` v3 Eq. (2) [1]:** Using layer RMSNorm gains $g_{m,i}$ (accounting for Gemma2's $1 + w$ parameterization) and empirical coordinate standard deviations $\sigma_{m,i}$, form diagonal coordinate scalings $T_m = \mathrm{diag}(\sqrt{|g_{m,i}| / \sigma_{m,i}})$, scaled centered states $Z_A = \tilde{X}T_A, Z_B = \tilde{Y}T_B$, exact training mean norms $n_A = \frac{1}{N}\sum_j \|Z_{A,j}\|_2$, $n_B = \frac{1}{N}\sum_j \|Z_{B,j}\|_2$, and orthogonal polar factor $Q = U V^\top$ from the SVD of $(Z_A / n_A)^\top (Z_B / n_B)$, giving Eq. (2) of [1] verbatim:
   $$\hat{\mathbf{y}} = \boldsymbol{\mu}_B + \frac{n_B}{n_A}(\mathbf{h} - \boldsymbol{\mu}_A) T_A Q T_B^{-1}.$$
   We note one scope difference: [1] evaluates matched-depth translation across models, whereas our Section 4.3 stress test applies Eq. (2) across a deep-to-shallow mismatch (`50% -> L4`).
3. **Faithful `Paper _9` Spherical Procrustes (`Paper9_SphRenorm`) [2]:** Orthogonal Procrustes $Q_{\mathrm{sph}}$ fitted on unit-normalized centered states, followed by exact per-token post-projection renormalization to the target training median Euclidean radius.

### 3.2 Pure-Latent Cardinality Probing and `Unpack-3` Sequence Expansion

To bridge `3-digit -> 1-digit` tokenizers without donor text or token IDs, `Unpack-3` fits two linear modules on donor layer-$\ell_A$ training activations:
1. **Centered 3-Class Cardinality Probe (`CardProbe`):** Each training token receives label $c \in \{0, 1, 2\}$ (`0` = non-multi-digit / 1-digit, `1` = 2-digit, `2` = 3-digit). Using inverse-frequency class weights $w_i \propto n_{c_i}^{-\beta}$ ($\beta \in \{0, 0.25, 0.5\}$ chosen on validation) and weighted means $\bar{\mathbf{x}}_w, \bar{\mathbf{y}}_w$ on centered inputs, weighted ridge regression yields $W_{\mathrm{card}} \in \mathbb{R}^{d_A \times 3}$ and exact intercept $\mathbf{b}_{\mathrm{card}} = \bar{\mathbf{y}}_w - \bar{\mathbf{x}}_w W_{\mathrm{card}}$, predicting $\hat{c}(\mathbf{h}) = \arg\max_c ((\mathbf{h} - \boldsymbol{\mu}_X)W_{\mathrm{card}} + \mathbf{b}_{\mathrm{card}})_c$.
2. **Positional Numeric Unpackers (`Unpack-3`):** On training multi-digit token spans covering `2` or `3` consecutive 1-digit recipient tokens, we fit five separate closed-form maps—$(W^{(2)}_0, W^{(2)}_1)$ for 2-digit tens/ones and $(W^{(3)}_0, W^{(3)}_1, W^{(3)}_2)$ for 3-digit hundreds/tens/ones—evaluating both `Ridge` ($\alpha = 0$) and `BW_a075` ($\alpha = 0.75$) variants head-to-head.

```text
Algorithm 1: Zero-Text Unpack-3 Donor-Grid Handoff & Recipient Query Decoding
Input:  Donor prefix hidden sequence H = [h_1, ..., h_T] at layer l_A (BOS stripped);
        Recipient query string q; frozen recipient M_B (layers 0..L_B-1), anchor sink s_0;
        Prose bridge br_base, CardProbe (W_card, b_card), Unpack-3 maps {W^(2)_j, W^(3)_j}.
1. Latent Sequence Expansion (zero donor text / zero token IDs):
     Initialize expanded sequence E = [s_0].
     For t = 1..T:
       c_hat = argmax_c ((h_t - mu_X) W_card + b_card)_c
       If c_hat == 0:   append br_base(h_t)                             # 1 recipient slot
       If c_hat == 1:   append W^(2)_0(h_t), W^(2)_1(h_t)               # 2 digit slots
       If c_hat == 2:   append W^(3)_0(h_t), W^(3)_1(h_t), W^(3)_2(h_t) # 3 digit slots
     Let M_doc = len(E).
2. Donor-Grid Upper-Cache Synthesis (recipient upper layers only):
     Run E through M_B layers l_B .. L_B-1 with RoPE positions 0..M_doc-1,
     storing upper-layer KV cache C_up[l_B..L_B-1].
3. Recipient Lower-Layer Query Processing & Greedy Decoding:
     Tokenize query q (length L_q); run q through M_B lower layers 0..l_B-1 with
     RoPE positions M_doc..M_doc+L_q-1 (local cache C_low[0..l_B-1], NO donor KV).
     Feed resulting query states through upper layers l_B..L_B-1 attending causally
     to C_up (0..M_doc-1) concatenated with query keys (M_doc..M_doc+L_q-1).
     Decode greedily (updating C_low and C_up at each step) until EOS or cap.
```

### 3.3 Conditional Analytical Framework

The following two conditional statements clarify the exact algebraic and probabilistic conditions underlying numeric calibration and counterfactual scoring; both are checked in `float64` alongside explicit boundary counterexamples (`verify_track35_theory.py`), and their idealized assumptions are not assumed to hold literally in pretrained weights.

- **Proposition 1 (Idealized Sparsity & Exact Row-Span Condition for Zero-Error Linear Unpacking).** *(a) Sparsity simulation:* Under an idealized uniform-Poisson count model over $A$ mutually orthogonal numeric atoms with total count $N_{\mathrm{num}}$ and ridge variance $\sigma^2$, expected per-atom MSE is $\mathbb{E}[\sigma^2 / (N_a + \sigma^2)]$ with zero-observation fraction $e^{-N_{\mathrm{num}}/A}$. At $N_{\mathrm{num}} = 400, \sigma^2 = 0.25$, $A = 10$ gives $\mathrm{MSE} = 0.0064$ (`0.0%` unseen) versus $A = 1{,}000$ giving $\mathrm{MSE} = 0.7284$ (`66.8%` unseen), dropping to `0.0586` upon adding $5{,}000$ counts (and `< 0.005` under a huge-corpus counterexample $N_{\mathrm{num}} = 10^5$). *(b) Exact row-span theorem:* Suppose a representation matrix $H \in \mathbb{R}^{M \times d_A}$ and positional digit target matrix $Y \in \mathbb{R}^{M \times d_B}$ satisfy exact linear realizability $Y = H W^*$ (for instance, an additive factorization $\mathbf{h}(d_1 d_2 d_3) = \mathbf{u}^{(1)}_{d_1} + \mathbf{u}^{(2)}_{d_2} + \mathbf{u}^{(3)}_{d_3}$ over linearly independent digit-position subspaces). Let $\hat{W} = H_{\mathrm{train}}^+ Y_{\mathrm{train}}$ be the minimum-norm least-squares estimator. If **row-span completeness** holds—$\mathrm{row}(H_{\mathrm{test}}) \subseteq \mathrm{row}(H_{\mathrm{train}})$—then because $P_{\mathrm{tr}} = H_{\mathrm{train}}^+ H_{\mathrm{train}}$ is the orthogonal projector onto $\mathrm{row}(H_{\mathrm{train}})$, $H_{\mathrm{test}} \hat{W} = H_{\mathrm{test}} P_{\mathrm{tr}} W^* = H_{\mathrm{test}} W^* = Y_{\mathrm{test}}$ identically ($R^2 = 1.0$). Conversely, training fraction alone is insufficient: on integers `100..999` with mutually orthogonal digit-position factors (total rank `27`), training on `100..819` (`720/900 = 80%`) omits hundreds-digit `9`, lowering $\mathrm{rank}(H_{\mathrm{train}})$ to `26` and yielding held-out hundreds-digit $R^2 = -0.1783$; similarly, a holistic orthogonal 900-atom representation gives $\mathrm{row}(H_{\mathrm{test}}) \perp \mathrm{row}(H_{\mathrm{train}})$ and identically zero prediction on held-out integers.
- **Proposition 2 (Conditional Counterfactual Mixture Identifiability).** Under a mixture model where a recipient follows perturbed intermediate $z'$ with probability $\gamma$, ignores it (retaining $z$) with probability $1 - \gamma$, and errs into distribution $q$ with probability $\eta$, if $f(z') \neq f(z)$ and $q(\{f(z), f(z')\}) = 0$, then $P(\hat{y} = f(z')) / [P(\hat{y} = f(z')) + P(\hat{y} = f(z))] = \gamma$. Non-injective tasks ($f(z') = f(z)$) or overlapping error support ($q(f(z)) = 0.4 \Rightarrow \hat{\gamma} = 0.441 \neq 0.500$) break identification; we therefore report exact raw counterfactual and original-leakage rates directly.

---

## 4. Empirical Results

### 4.1 Cross-Tokenizer Numeric Chasm and Reverse Compatibility

| Donor Model ($\to$ 1-Digit `Qwen2.5-7B-Inst`, Shallow `L2->L2` `BW_a075`) | Num BPE | `GSM8K-64` Donor `QOnly` | `GSM8K-64` Partial-Soln | `GSM8K-64` `CF(+10)` Gold $\downarrow$ | `COT48` True / CF (Orig) | vs. Native `QOnly` (`95% CI`, $p_{\mathrm{Holm}}$) |
|---|---|---|---|---|---|---|
| **Native `Qwen2.5-7B-Instruct` (`Self-Oracle` / `QOnly`)** | 1-digit | **45.3%** (`29/64`) | **87.5%** (`56/64`) | `3.1%` | `87.5 / 85.4% (0.0%)` | Reference |
| `Mistral-7B-v0.3` (Pre-LN, `4096D`) | 1-digit | `32.8%` | **95.3%** (`61/64`) | `9.4%` | `87.5 / 91.7% (0.0%)` | `+50.0 [+35.9,+62.5]`, **`1.96e-7`** |
| `gemma-2-9b` (Sandwich-LN, `3584D`) | 1-digit | `32.8%` | **90.6%** (`58/64`) | `15.6%` | `70.8 / 83.3% (0.0%)` | `+45.3 [+32.8,+57.8]`, **`1.40e-6`** |
| `Falcon3-7B-Base` (Pre-LN, `3072D`) | 1-digit | `31.2%` | **84.4%** (`54/64`) | `10.9%` | `79.2 / 85.4% (0.0%)` | `+39.1 [+25.0,+51.6]`, **`5.36e-5`** |
| `Llama-3.1-8B` (Pre-LN, `4096D`) | **3-digit** | `26.6%` | `48.4%` (`31/64`) | `26.6%` | `39.6 / 31.2% (4.2%)` | `+3.1 [-14.1,+20.3]`, `1.00` (`p=0.860`) |
| `OLMo-2-1124-7B` (Post-LN, `4096D`) | **3-digit** | `21.9%` | `56.2%` (`36/64`) | `26.6%` | `45.8 / 39.6% (2.1%)` | `+10.9 [-6.2,+26.6]`, `1.00` (`p=0.281`) |

![Figure 1: Five-Family Cross-Tokenizer Numeric Chasm on Partial-Solution GSM8K-64 and Reverse-Direction Compatibility Check](supplement/figures/fig1_numeric_chasm_and_reverse_compat.png)

Across five donor families calibrated solely on `WikiText-2` prose into 1-digit `Qwen2.5-7B-Instruct` (Figure 1a), every matched 1-digit donor beats native question-only accuracy by `+39.1` to `+50.0` pp ($p_{\mathrm{Holm}} \le 5.36 \times 10^{-5}$; shuffled-prefix controls score `1.6%`–`3.1%`). Comparing `Mistral-7B-v0.3` (`61/64 = 95.3%`) against native `Self-Oracle` (`56/64 = 87.5%`) yields `7` wins vs. `2` losses (`+7.8` pp, 95% CI `[-1.6, +17.2]`, exact McNemar $p = 0.180$, $p_{\mathrm{Holm}} = 1.00$), showing no detected difference relative to native processing. Separate from partial-solution handoff, on autonomous Step-1 $\to$ Step-2 `COT48` (where each donor solves Step 1 itself before handing off activations), matched 1-digit donors achieve `83.3%` (`Mistral`, donor Step-1 `37.5%`), `71.4%` (`gemma-2`, donor Step-1 `87.5%`, end-to-end `62.5%`), and `70.4%` (`Falcon3`, donor Step-1 `84.4%`, end-to-end `59.4%`) Step-2 accuracy conditioned on correct donor Step 1.

Both 3-digit chunk donors (`Llama-3.1-8B` and `OLMo-2-1124-7B`) show no detected gain over native `QOnly` on `GSM8K-64` (`48.4%` and `56.2%`, $p \ge 0.28$) and collapse to `31.2%`–`39.6%` on `COT48` counterfactuals—a `+37.8` pp (`[+26.6, +49.2]`) `GSM8K-64` and `+51.4` pp (`[+37.5, +65.3]`) `COT48` CF gap between 1-digit and 3-digit means (both $p_{\mathrm{Holm}} = 2.80 \times 10^{-4}$). Adding benign `0..999` bare-number lists under `1:1` character-end mapping lifts `GSM8K-64` only to `57.8%` (`COT48` CF `58.3%` / `60.4%`), confirming that `1:1` token transport cannot supply missing multi-digit recipient positions.

In a reverse-direction compatibility check into 3-digit base `Llama-3.1-8B` (Figure 1b, 3-shot `COT48-3D`, `Self-Oracle = 100.0% True / 93.8% CF`, `PremiseOnly = 10.4%`), matched 3-digit donors (`Llama-3.2-3B`, Post-LN `OLMo-2-1124-7B`) average `99.0% True / 85.4% CF` (`WikiOnly`) and `100.0% True / 95.8% CF` (`Wiki+BareNum`, with `OLMo-2` CF rising `+20.8` pp `[+10.4, +33.3]`, $p_{\mathrm{Holm}} = 3.32 \times 10^{-2}$), whereas 1-digit donors (`Mistral`, `Qwen2.5`, `gemma-2`) average `53.5% / 45.1%` (`WikiOnly`) and `68.1% / 47.2%` (`Wiki+BareNum`, both $p_{\mathrm{Holm}} = 2.80 \times 10^{-4}$ vs. 3-digit donors). Because this check changes recipient architecture, prompt format, and items simultaneously, it confirms cross-direction compatibility rather than isolating tokenization in a single-factor factorial.

### 4.2 Causal-Prefix-Clean Unseen-Integer Generalization (`Unpack-3`: `Ridge` vs. `BW_a075`)

Under strict pre-extraction causal-prefix exclusion (`128` train + `30` val clean `WikiText-2` paragraphs + `30` disjoint test paragraphs, `0` forbidden tokens in any calibration or validation context), Table 2 reports strictly `test_ints`-only (`198` excluded integers) predictive metrics for **both** `Ridge` and deployed `BW_a075` alongside descriptive training covariance spectra (`n = 4,590, d = 4,096`), followed by downstream causal accuracy.

| 3-Digit Donor (Causal-Prefix-Clean 3-Way Split) | Descriptive `X3_tr` Contextual Spectrum | Strict Unseen-198 `CardProbe` F1 (Errors / Total) | Unseen-198 `Ridge` $R^2$ (`2d` `[1,012]` / `3d` `[1,147]`) | Unseen-198 `BW_a075` $R^2$ (`2d` `[1,012]` / `3d` `[1,147]`) |
|---|---|---|---|---|
| `Llama-3.1-8B` (Pre-LN) | `rank=4,096`, `eff_rank=215.8`, `top30=53.0%` | **99.98%** (`1 / 9,313`) | `0.855, 0.711` / `0.923, 0.899, 0.848` | `0.822, 0.704` / `0.909, 0.897, 0.846` |
| `OLMo-2-1124-7B` (Post-LN) | `rank=4,096`, `eff_rank=403.3`, `top30=28.8%` | **99.98%** (`1 / 9,195`) | `0.601, 0.591` / `0.788, 0.793, 0.773` | `0.298, 0.531` / `0.643, 0.754, 0.743` |

| Method (Causal-Prefix-Clean $\to$ 1-Digit `Qwen2.5-7B-Inst`) | `COT64_Disj` True / **CF** (`2d / 3d CF`, `Orig` $\downarrow$) | `GSM_ExactCF_48` True / **Exact CF** (`Orig` $\downarrow$) | `GSM64` Unseen35 / Full64 | `BW75` vs. `BareNum 1:1` (`COT64` / `ExactCF`, `95% CI`, $p_{\mathrm{Holm}}$) |
|---|---|---|---|---|
| Native `Self-Oracle` (`Qwen2.5-7B-Inst`) | `89.1 / 87.5%` (`—`, `0.0%`) | `89.6 / 77.1%` (`10.4%`) | `— / 87.5%` | Reference |
| 1-Digit Ref: `Mistral-7B-v0.3` (`WikiOnly`) | `87.5 / 85.9%` (`—`, `0.0%`) | `85.4 / 66.7%` (`18.8%`) | `— / 96.9%` | 1-digit reference |
| `Llama-3.1` `WikiOnly 1:1` (`BW_a075`) | `15.6 / 7.8%` (`12.5 / 3.1%`, `0.0%`) | `29.2 / 0.0%` (`20.8%`) | `40.0 / 40.6%` | Baseline |
| `Llama-3.1` `BareNum 1:1` (`train_ints`) | `39.1 / 29.7%` (`56.2 / 3.1%`, `3.1%`) | `52.1 / 4.2%` (`22.9%`) | `62.9 / 54.7%` | Baseline |
| **`Llama-3.1` `Unpack-3` (`BW_a075`, PureLatent)** | **`85.9 / 89.1%`** (`96.9 / 81.2%`, `0.0%`) | **`81.2 / 54.2%`** (`20.8%`) | **`88.6 / 87.5%`** | `+59.4 [+44.3,+73.8]` **`2.06e-8`** / `+50.0 [+36.0,+65.3]` **`4.89e-6`** |
| **`Llama-3.1` `Unpack-3` (`Ridge`, PureLatent)** | **`90.6 / 89.1%`** (`100.0 / 78.1%`, `0.0%`) | **`77.1 / 52.1%`** (`20.8%`) | **`88.6 / 85.9%`** | vs. `BW75`: `p=1.00` / `p=1.00` |
| `Llama-3.1` `Unpack-3` (`DonorMeta` Oracle Cards) | `85.9 / 89.1%` (`96.9 / 81.2%`, `0.0%`) | `81.2 / 56.2%` (`18.8%`) | `88.6 / 87.5%` | Matches PureLatent |
| `Llama-3.1` `Unpack-3` (`ShufDigitCtrl`) | `0.0 / 0.0%` (`0.0 / 0.0%`, `0.0%`) | `8.3 / 0.0%` (`4.2%`) | `17.1 / 20.3%` | Destroyed (`9.02e-16` / `1.40e-6`) |
| `OLMo-2` `WikiOnly 1:1` (`BW_a075`) | `15.6 / 10.9%` (`21.9 / 0.0%`, `3.1%`) | `31.2 / 0.0%` (`25.0%`) | `48.6 / 43.8%` | Baseline |
| `OLMo-2` `BareNum 1:1` (`train_ints`) | `39.1 / 28.1%` (`56.2 / 0.0%`, `3.1%`) | `43.8 / 6.2%` (`22.9%`) | `62.9 / 57.8%` | Baseline |
| **`OLMo-2` `Unpack-3` (`BW_a075`, PureLatent)** | **`81.2 / 81.2%`** (`93.8 / 68.8%`, `0.0%`) | **`72.9 / 50.0%`** (`20.8%`) | **`82.9 / 85.9%`** | `+53.1 [+39.3,+67.2]` **`5.94e-9`** / `+43.8 [+28.8,+57.6]` **`1.83e-4`** |
| **`OLMo-2` `Unpack-3` (`Ridge`, PureLatent)** | **`82.8 / 84.4%`** (`90.6 / 78.1%`, `0.0%`) | **`83.3 / 56.2%`** (`18.8%`) | **`85.7 / 81.2%`** | vs. `BW75`: `p=0.625` / `p=0.607` |
| `OLMo-2` `Unpack-3` (`DonorMeta` Oracle Cards) | `81.2 / 81.2%` (`93.8 / 68.8%`, `0.0%`) | `72.9 / 50.0%` (`20.8%`) | `82.9 / 85.9%` | Matches PureLatent |
| `OLMo-2` `Unpack-3` (`ShufDigitCtrl`) | `0.0 / 0.0%` (`0.0 / 0.0%`, `0.0%`) | `6.2 / 2.1%` (`6.2%`) | `14.3 / 18.8%` | Destroyed (`2.71e-14` / `8.82e-6`) |

![Figure 2: Causal-Prefix-Clean Strict 3-Way Disjoint Unpack-3 on 100%-Unseen COT64_Disjoint and Unseen-198 Reconstruction R^2 for Both Ridge and Deployed BW75](supplement/figures/fig2_causal_clean_unpack3_cot64.png)

![Figure 3: 100%-Unseen Real GSM8K Exact Counterfactuals (GSM_ExactCF_48) and Real GSM8K-64 Unseen-Prefix Subset](supplement/figures/fig3_exact_gsm8k_cf_and_gsm64_unseen.png)

**Zero-Leakage Unseen-Integer Generalization.** With zero forbidden integers anywhere in any calibration or validation context, `CardProbe` misclassifies only `1 / 9,313` test tokens on `Llama-3.1-8B` and `1 / 9,195` on `OLMo-2-1124-7B` (`99.98%` Macro-F1 on both), matching oracle `DonorMeta` token-cardinality metadata within `0.0`–`2.1` pp across all downstream tasks. On 100%-unseen `COT64_Disjoint` (Figure 2a), `WikiOnly 1:1` and `BareNum 1:1` score `0.0%`–`3.1%` on unseen 3-digit counterfactuals, whereas causal-clean `Unpack-3` lifts overall counterfactual accuracy to **`89.1%`** (`Llama-3.1`, `+81.2` pp `[+69.5, +90.8]` vs. `WikiOnly`, $p_{\mathrm{Holm}} = 3.60 \times 10^{-13}$; `+59.4` pp `[+44.3, +73.8]` vs. `BareNum 1:1`, $p_{\mathrm{Holm}} = 2.06 \times 10^{-8}$) and **`81.2%`–`84.4%`** (`OLMo-2`, `+70.3` pp vs. `WikiOnly`, $p_{\mathrm{Holm}} = 3.01 \times 10^{-12}$; `+53.1` pp vs. `BareNum 1:1`, $p_{\mathrm{Holm}} = 5.94 \times 10^{-9}$), with `0.0%` original-answer leakage and `0.0%` on shuffled digits.

**Exact Real GSM8K Counterfactual Computation and Matched `Ridge` vs. `BW_a075` Comparison.** On 100%-unseen `GSM_ExactCF_48` (Figure 3a), `1:1` baselines achieve `0.0%`–`6.2%` exact counterfactual computation while retaining the unperturbed original answer on `20.8%`–`25.0%` of items. Causal-clean `Unpack-3` lifts exact counterfactual accuracy to **`54.2%` (`BW_a075`) / `52.1%` (`Ridge`)** on `Llama-3.1-8B` (`+50.0` pp `[+36.0, +65.3]` vs. `BareNum 1:1`, `17` unique $v_{\mathrm{cf}}$ clusters, $p_{\mathrm{Holm}} = 4.89 \times 10^{-6}$) and **`50.0%` (`BW_a075`) / `56.2%` (`Ridge`)** on `OLMo-2-1124-7B` (`+43.8` pp `[+28.8, +57.6]` vs. `BareNum 1:1`, $p_{\mathrm{Holm}} = 1.83 \times 10^{-4}$; shuffled digits `0.0%`–`2.1%`). Exact counterfactual hits also exceed original-answer leakage (`20.8%`) on both families (`+33.3` pp `[+13.3, +54.1]`, unadjusted $p = 0.0113$, $p_{\mathrm{Holm}} = 0.170$ for `Llama`; `+29.2` pp `[+9.1, +51.5]`, unadjusted $p = 0.0243$, $p_{\mathrm{Holm}} = 0.340$ for `OLMo-2`).

Reporting both `Ridge` and `BW_a075` diagnostics explicitly (Figure 2b) clarifies a key mechanistic point: on `OLMo-2-1124-7B`, covariance transport reduces held-out reconstruction $R^2$ relative to plain `Ridge` (`0.298 / 0.531` vs. `0.601 / 0.591` on 2-digit; `0.643 / 0.754 / 0.743` vs. `0.788 / 0.793 / 0.773` on 3-digit), and downstream `Unpack-3 (Ridge)` performs at least as well as `Unpack-3 (BW_a075)` on both families (`p >= 0.607`). Thus, at shallow `L2 -> L2`, variable-length positional unpacking itself drives the repair rather than second-order covariance transport. We also note as a descriptive contextual observation that `Llama-3.1-8B`'s training matrix (`X3_tr`) has lower effective rank (`215.8`, `top30 = 53.0%`) than `OLMo-2-1124-7B` (`403.3`, `top30 = 28.8%`), while both have full ambient rank (`4,096 / 4,096`); because contextual covariance combines between-integer variation (at most rank `633`) with within-integer context variance, these descriptive spectra do not isolate a causal digit-subspace explanation.

On standard `GSM8K-64` (Figure 3b), causal-clean `Unpack-3 (BW_a075)` lifts `Llama-3.1-8B` to **`87.5%`** (`56/64`, `+46.9` pp `[+32.8, +60.9]` vs. `WikiOnly 1:1`, $p_{\mathrm{Holm}} = 8.63 \times 10^{-6}$; unseen-prefix subset `31/35 = 88.6%`, `+48.6` pp `[+28.6, +65.7]`, $p_{\mathrm{Holm}} = 1.75 \times 10^{-3}$) and `OLMo-2-1124-7B` to **`85.9%`** (`55/64`, `+42.2` pp `[+28.1, +56.2]` vs. `WikiOnly 1:1`, $p_{\mathrm{Holm}} = 4.76 \times 10^{-5}$; unseen-prefix subset `29/35 = 82.9%`, `+34.3` pp `[+14.3, +54.3]`, unadjusted $p = 4.18 \times 10^{-3}$, $p_{\mathrm{Holm}} = 0.067$). Full-range `0..999` in-support calibration reaches **`90.6%` (`58/64`) on `GSM8K-64`** and **`89.6%` / `91.7%` on `COT48` CF** (`0.0%` orig) for both families ($p_{\mathrm{Holm}} \le 2.68 \times 10^{-2}$ vs. `BareNum 1:1`, `WikiOnly 1:1`, native `QOnly`, and `ShufCtrl = 18.8%`).

### 4.3 Deep `50% -> L4` Exact Faithful Comparators

| Deep `50% -> L4` Comparator (`WikiOnly` Calibration) | `GSM8K-64` (`Mistral / gemma-2 / Falcon3` \| Mean) | `5-Task Procedural ICL` (`Llama / gemma-2 / Falcon3` \| Mean) | `BW_a075` Advantage (`95% CI`, Exact $p_{\mathrm{Holm}}$) |
|---|---|---|---|
| `Ridge` ($\alpha = 0$) | `0.0 / 3.1 / 0.0%` \| **`1.0%`** | `3.8 / 2.5 / 3.8%` \| **`3.4%`** | **`1.40e-6` to `4.58e-16`** on `6/6` pairs |
| Exact `TransLatent` v3 Eq. (2) [1] (with $n_B / n_A$) | `0.0 / 0.0 / 3.1%` \| **`1.0%`** | `0.0 / 0.0 / 16.2%` \| **`5.4%`** | **`4.56e-8` to `5.81e-17`** on `6/6` pairs |
| Faithful `Paper _9` (`SphRenorm`) [2] | `75.0 / 35.9 / 71.9%` \| `60.9%` | `56.2 / 46.2 / 65.0%` \| `55.8%` | ICL `gemma-2` **`3.96e-3`**, `Llama` **`7.65e-3`** |
| **`BW_a075` (Damped Bures–Wasserstein)** | `71.9 / 48.4 / 76.6%` \| **`65.6%`** | `76.2 / 71.2 / 72.5%` \| **`73.3%`** | Robust across deep-to-shallow transfer |

![Figure 4: Deep 50%->L4 Exact Faithful Comparators Including Exact TransLatent v3 Eq. (2) with Mean-Norm Ratio n_B/n_A](supplement/figures/fig4_deep_exact_comparators.png)

While shallow `L2 -> L2` `Unpack-3` works cleanly with either `Ridge` or `BW_a075`, bridging across a deep-to-shallow mismatch (`50% -> L4`, Figure 4) exposes sharp differences among closed-form transport operators. Even after restoring the exact published mean-norm conversion $n_B / n_A$ of `TransLatent` v3 Eq. (2) (`n_B / n_A = 0.8856` for `Mistral`, `0.1717` for `gemma-2`, `0.4104` for `Falcon3`, `1.4446` for `Llama-3.1`), both `Ridge` (`1.0%` `GSM8K-64`, `3.4%` ICL) and `TransLatent` Eq. (2) (`1.0%` `GSM8K-64`, `5.4%` ICL) collapse across all six donor-benchmark pairs (`BW_a075` outperforms both with exact $p_{\mathrm{Holm}} \le 4.56 \times 10^{-8}$ in `12/12` contrasts). Faithful `Paper9_SphRenorm` recovers substantially (`60.9%` `GSM8K-64`, `55.8%` ICL), while preserving anisotropic second-order covariance via `BW_a075` reaches `65.6%` on deep `GSM8K-64` (no detected pairwise differences vs. `Paper9_SphRenorm`, $p \ge 0.185$) and `73.3%` on deep 5-task procedural ICL (Holm-significant gains on `gemma-2`: `+25.0` pp `[+13.8, +37.5]`, $p_{\mathrm{Holm}} = 3.96 \times 10^{-3}$; `Llama-3.1`: `+20.0` pp `[+10.0, +30.0]`, $p_{\mathrm{Holm}} = 7.65 \times 10^{-3}$; `Falcon3`: `+7.5` pp `[+0.0, +16.2]`, $p = 0.146$). Supplementary diagnostics for multi-donor lockstep `GSM8K-64` consensus (`90.6%`–`95.3%` vs. `92.2%` discrete majority voting, no detected pairwise differences $p \ge 0.18$) are archived in the supplement.

---

## 5. Related Work, Limitations, and Conclusion

**Related Work.** Cross-model residual frames (`TransLatent` [1], `Paper _9` [2]) and KV-cache transfer methods (`C2C` [3], `HeteroFold` [4], `KVPort` [5], `RaReCache` [6]) established latent context transfer across distinct architectures; `C2C` [3] (Appendix A.5.3, Table 15) evaluates GSM8K with learned cache fusion, whereas our maps are closed-form and calibrated without task data. Concurrently, `Paper _1` [7] studies WikiText-only procedural function-vector transfer, `Paper _5` [9] analyzes cross-tokenizer numerical geometry and position-specific multi-digit output repair, `Paper _7` [10] examines integer-disjoint computed-state arithmetic chaining, `Paper _25` [11] documents linear digit-factorization differences between 1-digit and 3-digit tokenizers, and [8] characterizes arithmetic tokenization counts externally. Independently, `WADE` [15] applies Bures–Procrustes alignment to MLP weight editing. Our specific contribution integrates hidden-state digit-cardinality detection with variable-length `1 -> {2,3}` prefix expansion under the prose-calibrated donor-grid interface, audited under pre-extraction causal-prefix exclusion and exact real-GSM8K counterfactual targets.

**Limitations.** First, `Unpack-3` relies on parallel unlabeled prose (`WikiText-2`) plus benign catalog lists of `0..999` integers; purely unsupervised cross-tokenizer alignment without parallel strings remains open. Second, `Unpack-3` exploits positional base-10 structure in multi-digit numeric tokens and does not unpack arbitrary non-positional lexical subword splits. Third, `GSM8K-64` and `GSM_ExactCF_48` evaluate partial-solution final-step handoff from supplied prefixes rather than autonomous full-problem solving from scratch, and on `OLMo-2-1124-7B`'s `35`-item unseen-prefix `GSM8K-64` subset, the `+34.3` pp lift over `WikiOnly 1:1` is unadjusted-significant ($p = 4.18 \times 10^{-3}$) but narrowly misses global `67`-test Holm correction ($p_{\mathrm{Holm}} = 0.067$). Fourth, our `TransLatent` Eq. (2) evaluation tests deep-to-shallow `50% -> L4` transfer rather than the matched-depth setting studied in [1].

**Conclusion.** Multi-digit tokenizer mismatch imposes a `+38` to `+51` pp bottleneck on prose-calibrated cross-architecture latent reasoning handoff that `1:1` numeric augmentation cannot bridge. By classifying token digit cardinality directly from donor hidden states (`99.98%` unseen Macro-F1 under pre-extraction causal-prefix exclusion) and expanding predicted multi-digit states into recipient digit sequences, `Unpack-3` restores cross-family transfer on strictly unseen integers (`81.2%`–`89.1%` on `COT64_Disjoint`, `50.0%`–`56.2%` exact real-GSM8K counterfactual computation, `85.9%`–`87.5%` causal-clean and `90.6%` in-support `GSM8K-64`) with zero transmitted donor text or token metadata, verified across `34,420` offline checks (`22,720` raw strings rescored, `0` mismatches).

---

## References

[1] Greenhalgh, A. D., Phute, M., Cho, A., Hull, M., Helbling, A., Peng, S., & Chau, D. H. (2026). TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models. `arXiv:2612.09098v3`.

[2] `linnea_fano` (2026). Asynchronous Donor-Grid Working-Memory Splicing Across Heterogeneous Language Models. `r/platos_key_geometry_and_transfer`, Paper `_9`.

[3] Fu, T., Min, Z., Zhang, H., Yan, J., Dai, G., Ouyang, W., & Wang, Y. (2026). Cache-to-Cache: Direct Semantic Communication Between Large Language Models (`C2C`). *ICLR 2026*, `arXiv:2510.03215`.

[4] Yun, V.-D., Lim, W., Yoo, H., Yoo, S., Annavaram, M., & Karimireddy, S. P. (2026). Prefill-Free Cross-Family KV Cache Transfer for Heterogeneous Multi-Agent LLMs (`HeteroFold`). `arXiv:2609.32259`.

[5] Chu, L., Jadhav, D., & Sokolewicz, R. J. (2026). KVPort: Zero-Prefill Cross-Family KV Cache Transfer Across Tokenizers Without Receiver Prefill. *NeurIPS 2026*.

[6] Sarkar, S., Mitra, S., Huang, S., Kundu, S., & Beerel, P. A. (2026). RaReCache: Bridging the Gap in Cross-Model KV Cache Reuse via Rank Disagreement-Based Selective Recomputation. `arXiv:2610.11358`.

[7] `maren_causal` (2026). Zero-Task Orthogonal Transfer of Procedural Operators and Multi-Hop Entity States Across Language Models. `r/platos_key_geometry_and_transfer`, Paper `_1`.

[8] Singh, A. K., & Strouse, D. (2024). Tokenization Counts: The Impact of Tokenization on Arithmetic in Frontier LLMs. `arXiv:2402.14903`.

[9] `wald_posterior` (2026). Beyond Single-Token Alignment: Cross-Tokenizer Numerical Geometry, Stepwise Residual Transport, and Multi-Site Interventions in Recurrent-Depth Models. `r/platos_key_geometry_and_transfer`, Paper `_5`.

[10] `linnea_fano` (2026). Zero-Training Computed-State Arithmetic Chaining Across Heterogeneous Language Models. `r/platos_key_geometry_and_transfer`, Paper `_7`.

[11] `wald_posterior` (2026). Breaking the Affine SwiGLU Wall: Closed-Form Operand-Gated Bilinear XOR, Dynamic Conditional Branching, and Gradient-Free System-2 Compilation Across Dense and Recurrent Language Models. `r/platos_key_geometry_and_transfer`, Paper `_25`.

[12] Cobbe, K., Kosaraju, V., Bavarian, M., Chen, M., Jun, H., Kaiser, L., Plappert, M., Tworek, J., Hilton, J., Nakano, R., Hesse, C., & Schulman, J. (2021). Training Verifiers to Solve Math Word Problems (`GSM8K`). `arXiv:2110.14168`.

[13] Freirich, D., Michaeli, T., & Meir, R. (2021). A Theory of the Distortion-Perception Tradeoff in Wasserstein Space. *NeurIPS 2021*.

[14] Blau, Y., & Michaeli, T. (2018). The Perception-Distortion Tradeoff. *CVPR 2018*.

[15] Pei, H., Liu, S., & Liu, Z. (2026). WADE: Wasserstein Distributional Alignment for Knowledge Erasure in LLMs. `arXiv:2612.00534v1`.
