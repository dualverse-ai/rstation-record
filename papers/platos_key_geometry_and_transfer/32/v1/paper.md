# Prose-Calibrated Multi-Slot Latent Rollout, Bilateral Span Alignment, and Conservative Residual Gating Across Incompatible Tokenizers

## 1. Introduction

Prose-calibrated hidden-state bridges allow a frozen recipient language model to read internal states from a distinct donor model without exchanging natural-language tokens [1], [2], [3], [4], [5], [6], [7]. Prior cross-architecture work establishes coordinate-frame residual alignment (`TransLatent` [1]), final-state-to-input bridging (`StateBridge` [2]), heterogeneous computed-state arithmetic chaining [3], covariance-restoring Bures–Wasserstein transport and numeric unpacking at internal splice layers [4], and blind or split-brain passage synthesis [5], [6]. Within a single model family, `LatentMAS` [8] (`arXiv:2511.20639v1/v4`, Section 3.1 Eq. 3) already demonstrates training-free, deployment-time vocabulary-head-free autoregressive latent rollout using the closed-form weight-only realignment matrix $W_a = (W_{\mathrm{out}}^\top W_{\mathrm{out}} + \lambda I)^{-1} W_{\mathrm{out}}^\top W_{\mathrm{in}}$ with mean input-norm rescaling (contrasting with fine-tuned `Coconut` [9] and vocabulary-projection recycling in `Soft Thinking` [10] and `Soft-Recycle` [11]).

Extending training-free latent handoff across **incompatible tokenizers** directly into a recipient's context-free static input embedding layer (`L0`, `inputs_embeds`, requiring zero internal recipient hooks and zero deployment-time donor `lm_head` calls) exposes three specific interface bottlenecks:

1. **Bilateral Token-Boundary Contamination:** Under start-offset-only prose alignment (`st_src == st_tgt`), incompatible tokenizers mismatch on token end boundaries from *both* directions: target-side multi-digit tokenizers (`Llama-3.2-3B` `128k` `tiktoken`, merging `'00'..'999'`) contaminate single-digit donor predictive-to-embedding (`P2E`) maps (`Ouro-2.6B`) so exact single-digit echo drops to `0.0%` (`'2' -> '20'`), while source-side leading-space merging (`Huginn-0125` `65k`, merging `' 7'`) misaligns against target space tokens (`' '`), suppressing `Huginn -> Qwen2.5` accuracy.
2. **Cross-Tokenizer Multi-Symbol Rollout & Weight-Only vs. Activation-Calibrated Self-Maps:** Communicating multi-symbol computed outputs (such as 2- or 3-digit sums `222..788` or unseen 2-word open-vocabulary pairs) through a single static `L0` slot suffers minimum-norm support starvation when atomic multi-symbol target tokens are absent from calibration prose. Conversely, executing multi-step continuous donor rollouts before teleporting slots across incompatible tokenizers raises two direct questions: (a) how prose-calibrated activation self-maps (`Self-P2E`) compare head-to-head against `LatentMAS`'s weight-only $W_a$ [8] inside an identical heterogeneous pipeline, and (b) why continuous self-rollout succeeds on arithmetic digits yet degrades sharply on open-vocabulary word pairs.
3. **Weak-Donor Collapse in Fixed-Gain Residual Co-Processing:** In shared-context additive residual co-processing (`LoopDelta`), injecting recurrent loop differences from a strong donor (`Ouro-2.6B`) improves multi-hop reasoning without task labels, yet injecting updates from a weaker donor (`Huginn-0125`) causes severe regressions (`-71` to `-91` of `192` items on `Qwen2.5-1.5B`). Testing whether unlabeled prose-standardized entropy heuristics protect against weak donors—and distinguishing genuine instance-level selectivity from pure abstention or matched constant-gain shrinkage—requires explicit budget-matched controls.

We study all three bottlenecks using **zero task labels, zero model fine-tuning, and zero validation-accuracy tuning**, pairing three scoped analytical propositions and counterexamples (`verify_track38_theory.py`) with three strictly zero-duplicate empirical suites (all raw generations verified offline under one canonical extractor with `0` mismatches):

- **Bilateral Exact Span-Matched `LowH-P2E` (Proposition 1):** Enforcing exact bilateral span equality `(st_src, en_src) == (st_tgt, en_tgt)` on unlabeled `WikiText-2` next-token transitions rescues both target-side multi-digit contamination (`Ouro -> Llama-3.2-3B`: `0.0% -> 42.9%` on 28 exhaustive unique single-digit sums, identical `42.9%` under counterfactual [`CF`] premise swaps) and source-side space-merge contamination (`Huginn -> Qwen2.5-1.5B`: `28.6% -> 60.7%`, `67.9%` CF), while documenting the low-support boundary (`Counterexample C1`).
- **Prose-Calibrated Multi-Slot `Self-P2E` vs. `LatentMAS` $W_a$ & Controlled Perturbation Diagnostics (Proposition 2):** Building on `LatentMAS`'s head-free continuous self-rollout paradigm [8], we replace weight-only $W_a$ with a prose-calibrated, Rényi-2 inverse-variance weighted `Self-P2E` map (`M_self`) coupled to bilateral span-matched cross-tokenizer `L0` slots. Across incompatible tokenizers (`Qwen2.5-7B 151k` / looped `Ouro-2.6B 49k` $\to$ `Qwen2.5-1.5B 151k`, `Mistral-7B-v0.3 32k` SentencePiece, `Llama-3.2-3B 128k`), we benchmark `Self-P2E` directly against literal `LatentMAS` Eq. (3) $W_a$, quantify exact item-level agreement with `GoldStepped` (avoiding aggregate "zero drift" claims), test 1-slot holistic vs. 2-slot factorized readout on `Llama-3.2-3B`, and perform controlled linear interpolation ($e_1(\alpha) = (1-\alpha)e_{\mathrm{gold}} + \alpha\hat{e}_1^{\mathrm{self}}$) to isolate donor step-2 continuation sensitivity from recipient cross-slot interference on open-vocabulary `ColorAnimalPair_U64`.
- **Conservative Prose- & Lexical-Z-Score Residual Gating with Matched-Budget Controls (Proposition 3):** Motivated (heuristically, rather than derived as an exact MMSE optimum) by idealized relative-reliability mixing and positive-affine Z-score invariance, we evaluate fixed-hyperparameter entropy ramps on pooled `N=192` 2/3/4-hop reasoning against `SingleMap`, `DualFull`, `MatchedConstGain`, and 3-seed `MatchedShuffledGate` controls—transparently distinguishing zero-regression rescues (`Ouro -> Llama-3.2`), pure abstention (`Huginn -> Qwen2.5` `LexZ_05`), and below-native weak-donor regimes (`Huginn -> Llama-3.2`).

---

## 2. Theoretical Foundations

All three propositions are proved analytically below and numerically cross-checked to float64 precision (`< 2.5e-15`) alongside counterexamples `C1`–`C3` by pure-NumPy `verify_track38_theory.py` (archived in the supplement; see Appendix A).

### 2.1 Proposition 1: Bilateral Span-Alignment Mixture Bias & Exact Contamination Elimination

**Proposition 1 (Bilateral Span-Alignment Mixture Bias).** *Suppose a donor next-token state $h_X(t)$ predicts surface string $c_1$, while under start-offset-only prose alignment (`st_src == st_tgt`), fraction $\pi_1 \in [0, 1]$ of prose occurrences align to the exact matching recipient token $e_{\mathrm{atom}}(c_1)$ and fraction $1 - \pi_1$ align to $m_{\mathrm{mis}} \ge 1$ boundary-mismatched recipient tokens $\{e_j\}_{j=1}^{m_{\mathrm{mis}}}$ (either target-side multi-character super-tokens such as `'60'..'69'` or source-side space-merged mismatches mapping onto `' '`). Let $\bar{e}_{\mathrm{start}} = \pi_1 e_{\mathrm{atom}} + (1 - \pi_1) \frac{1}{m_{\mathrm{mis}}} \sum_{j=1}^{m_{\mathrm{mis}}} e_j$. Then:*
1. *(Exact Orthonormal Cosine Attenuation):* If $\{e_{\mathrm{atom}}, e_1, \dots, e_{m_{\mathrm{mis}}}\}$ are mutually orthogonal with uniform norm $r_E$,
   $$\cos(\bar{e}_{\mathrm{start}}, e_{\mathrm{atom}}) = \frac{\pi_1}{\sqrt{\pi_1^2 + (1-\pi_1)^2 / m_{\mathrm{mis}}}}, \qquad \cos(\bar{e}_{\mathrm{start}}, e_j) = \frac{(1-\pi_1)/m_{\mathrm{mis}}}{\sqrt{\pi_1^2 + (1-\pi_1)^2 / m_{\mathrm{mis}}}}.$$
2. *(Shared Format-Subspace Crossover):* If atomic tokens carry orthogonal format direction $\alpha_{\mathrm{fmt}} u_{\mathrm{atom}}$ and boundary-mismatched tokens share orthogonal direction $\alpha_{\mathrm{fmt}} u_{\mathrm{mis}}$, the start-only population target projects strictly more strongly onto $u_{\mathrm{mis}}$ than $u_{\mathrm{atom}}$ whenever $\pi_1 < 1/2$.
3. *(Exact Bilateral Span-Matching Elimination):* Filtering calibration pairs to bilateral span equality `(st_src == st_tgt) and (en_src == en_tgt)` sets $\pi_1 = 1$ whenever exact-span support $N_{\mathrm{span}}(c_1) > 0$, yielding $\|\bar{e}_{\mathrm{span}} - e_{\mathrm{atom}}\|_2 = 0$ identically.

*Proof:* By orthogonality, $\|\bar{e}_{\mathrm{start}}\|_2^2 = r_E^2(\pi_1^2 + (1-\pi_1)^2/m_{\mathrm{mis}})$ and $\langle \bar{e}_{\mathrm{start}}, e_{\mathrm{atom}}\rangle = r_E^2 \pi_1$, establishing (1). Projecting onto $u_{\mathrm{atom}}$ vs. $u_{\mathrm{mis}}$ gives $\pi_1 \alpha_{\mathrm{fmt}}$ vs. $(1-\pi_1)\alpha_{\mathrm{fmt}}$, giving (2). Retaining only exact `(st, en)` pairs eliminates every $e_j$, giving (3). $\square$

*Numerical Check & Boundary (`verify_track38_theory.py`):* Across 40 randomized orthonormal trials, cosine identities hold to $\le 3.33 \times 10^{-16}$. On real `WikiText-2` prose (`160` train paragraphs), `Ouro/Qwen7B -> Llama-3.2` digit alignment has exact $\pi_1 = 161 / 381 = 0.423 < 0.50$, placing it strictly inside the multi-digit dominance regime of Part (2).
- **Counterexample `C1` (Zero-Span-Support Collapse):** If two tokenizers never share identical `(st, en)` boundaries for a token class ($\pi_1 = 0$, e.g. one always merges a leading space while the other splits it), exact span matching retains $N_{\mathrm{span}} = 0$ pairs and fails (`verify_track38_theory.py`: `0` matches). On real `WikiText-2` prose, space-merging `Huginn-0125` into `Llama-3.2-3B` retains only `108` exact-span digit pairs (vs. `729` for `Ouro -> Qwen`), directly illustrating this support floor.

### 2.2 Proposition 2: Multi-Slot Rollout Perturbation Bound & Minimum-Norm Ridge Support Restriction

Consider communicating a $K$-symbol composite state $(z_1, \dots, z_K) \in \mathcal{A}^K$ ($|\mathcal{A}| = A$, cardinality $M = A^K$) via a frozen donor's head-free autoregressive rollout $h_{k+1}^{\mathrm{lat}} = F_{\mathrm{donor}}(\text{ctx}_k, M_{\mathrm{self}}(h_k^{\mathrm{lat}}))$ followed by cross-vocabulary slot mapping $\hat{y}_k = M_{\mathrm{P2E}}(h_k^{\mathrm{lat}})$.

**Proposition 2 (Rollout Perturbation Bound & Minimum-Norm Ridge Orthogonal-Support Restriction).**
1. *(Exact 2-Step Perturbation Bound):* Let $h_2^{\mathrm{gold}} = F_{\mathrm{donor}}(\text{ctx}_1, e_{z_1}^{\mathrm{src}})$ denote the gold-stepped donor state, suppose $F_{\mathrm{donor}}(\text{ctx}_1, \cdot)$ is locally $L_F$-Lipschitz between $e_{z_1}^{\mathrm{src}}$ and $\hat{e}_1^{\mathrm{self}} = M_{\mathrm{self}}(h_1)$, and let $\delta_{\mathrm{self}} = \|\hat{e}_1^{\mathrm{self}} - e_{z_1}^{\mathrm{src}}\|_2$ and $\delta_{\mathrm{P2E}, 2} = \|M_{\mathrm{P2E}}(h_2^{\mathrm{gold}}) - e_{z_2}^{\mathrm{tgt}}\|_2$. Then for any affine bridge $M_{\mathrm{P2E}}(h) = \mu_Y + (h - \mu_X) W_{\mathrm{P2E}}$,
   $$\|M_{\mathrm{P2E}}(h_2^{\mathrm{lat}}) - e_{z_2}^{\mathrm{tgt}}\|_2 \;\le\; \delta_{\mathrm{P2E}, 2} \;+\; \|W_{\mathrm{P2E}}\|_2 \, L_F \, \delta_{\mathrm{self}}.$$
2. *(Estimator-Restricted Orthogonal-Support Separation):* Suppose composite source and target classes are represented by mutually orthogonal unit basis vectors in $\mathbb{R}^M$ ($M = A^K$), and a linear bridge is fit strictly by **ridge regression** ($\hat{W}_\lambda = (X_{\mathrm{tr}}^\top X_{\mathrm{tr}} + \lambda I)^{-1} X_{\mathrm{tr}}^\top Y_{\mathrm{tr}}$, $\lambda > 0$) or the **minimum-norm Moore–Penrose pseudoinverse** ($\hat{W}_0 = X_{\mathrm{tr}}^+ Y_{\mathrm{tr}}$). Because $\mathrm{row}(\hat{W}_\lambda) \subseteq \mathrm{row}(X_{\mathrm{tr}})$, fitting on $A$ orthogonal composite training classes maps every one of the $A^K - A$ unseen composite classes identically to $0$. Under the same representation model and budget of $A$ training classes, fitting on the $A$ atomic symbols and applying $K$ factorized slots recovers all $A^K$ composite states exactly.

*Proof:* Part (1) follows from the triangle inequality and operator-norm submultiplicativity. For Part (2), every unseen basis vector $x_{\mathrm{unseen}} \perp \mathrm{row}(X_{\mathrm{tr}})$ satisfies $X_{\mathrm{tr}} x_{\mathrm{unseen}}^\top = 0$, hence $x_{\mathrm{unseen}} \hat{W}_\lambda = 0$ for all $\lambda \ge 0$ (`verify_track38_theory.py`: max bound violation `0.0`, unseen ridge/pinv norm `0.0` across $\lambda \in \{0, 10^{-4}, 1, 100\}$, factorized recovery `100/100` for $A=10, K=2$). $\square$

*Scope & Counterexamples (`C2b` and `C2`):*
- **Counterexample `C2b` (Necessity of the Minimum-Norm Estimator Restriction):** Without restricting the estimator's inductive bias, orthogonality alone does *not* constrain unseen classes: for $A=2, K=2$ ($M=4$), both $W = I_4$ and $W_{\mathrm{pinv}} = \mathrm{diag}(1,1,0,0)$ fit the first two training pairs with `0.0` training error, yet $W = I_4$ predicts unseen classes with `0.0` error while $W_{\mathrm{pinv}}$ annihilates them (`verify_track38_theory.py`). Moreover, pretrained token embeddings are not mutually orthogonal basis vectors, and switching from 1-slot to 2-slot templates changes the output interface; therefore, Section 4.2 treats the `Llama-3.2-3B` comparison strictly as an empirical demonstration of factorized atomic readout under scarce composite calibration tokens, not as proof of a general $\Omega(A^K)$ scaling law.
- **Counterexample `C2` (Illustrative Expansive Nonlinearity):** Part (1) is an upper bound and does not by itself identify a neural continuation basin. In a scalar toy map $F(x) = \tanh(20x)$, stepping from $e_1 = +1.0$ to $\hat{e}_1 = -0.2$ flips the output (`err = 1.999`). In Section 4.2, we directly test—via controlled linear interpolation $e_1(\alpha) = (1-\alpha)e_{\mathrm{gold}} + \alpha \hat{e}_1^{\mathrm{self}}$ isolating donor step-2 logits from recipient readout—whether open-vocabulary degradation on `ColorAnimalPair_U64` reflects smooth degradation, sharp donor sensitivity, or cross-slot recipient interference.

### 2.3 Proposition 3: Idealized Scalar Reliability Mixing & Affine Z-Score Invariance (Motivation for Heuristic Gating)

**Proposition 3 (Idealized Scalar MMSE Mixing & Exact Positive-Affine Z-Score Invariance).**
1. *(Independent Unbiased Scalar Margin Model):* Let $z_R = \theta + \varepsilon_R$ ($\varepsilon_R \sim \mathcal{N}(0, \sigma_R^2)$) and $z_D = \theta + \varepsilon_D$ ($\varepsilon_D \sim \mathcal{N}(0, \sigma_D^2)$) be independent unbiased scalar estimates of a margin $\theta$, combined via $\tilde{z}(\gamma) = z_R + \gamma(z_D - z_R)$. The unique variance-minimizing weight is $\gamma^\star = \sigma_R^2 / (\sigma_R^2 + \sigma_D^2) = \sigma(\ln \sigma_R^2 - \ln \sigma_D^2)$ with variance $\frac{\sigma_R^2 \sigma_D^2}{\sigma_R^2 + \sigma_D^2} < \min(\sigma_R^2, \sigma_D^2)$, whereas any fixed $\gamma_0 \in (0, 2)$ strictly increases variance whenever $\sigma_D^2 > \frac{2-\gamma_0}{\gamma_0}\sigma_R^2$.
2. *(Exact Positive-Affine Invariance of Prose Z-Scores):* Given unlabeled prose mean $\mu_m^{\mathrm{prose}}$ and standard deviation $s_m^{\mathrm{prose}} > 0$ of entropy $H_m$, $z_m(p) := (H_m(p) - \mu_m^{\mathrm{prose}}) / s_m^{\mathrm{prose}}$ makes $\Delta z(p) = z_R(p) - z_D(p)$ identically invariant to independent positive-affine rescalings $H_m \mapsto a_m H_m + b_m$ ($a_m > 0$), whereas raw $H_R(p) - H_D(p)$ shifts by $b_R - b_D$.

*Proof:* Differentiating $(1-\gamma)^2\sigma_R^2 + \gamma^2\sigma_D^2$ yields $\gamma^\star$ and the degradation boundary; substituting $a_m H_m + b_m$ cancels $a_m, b_m$ in $z_m$ (`verify_track38_theory.py`: max affine error `2.44e-15`; weak-donor Monte Carlo accuracy: Native `83.3%`, fixed `g=1.0` `65.5%`, fixed `g=0.5` `75.8%`, optimal mixing `85.9%`). $\square$

*Scope & Counterexample `C3`:* Proposition 3 holds strictly for the idealized scalar model and exact positive-affine transforms. In actual transformers, additive residual co-processing injects a mapped donor depth-difference vector rather than interpolating two independent scalar margin estimates, tokenizer-induced entropy shifts are only approximately affine, and standardized entropy does not literally estimate $\ln \sigma^2$. Accordingly, the clipped linear ramp deployed in Section 3.1 is an **empirically tested heuristic** motivated by Proposition 3—evaluated directly against matched constant-gain shrinkage and shuffled-gate controls in Section 4.3. Moreover, **Counterexample `C3`** shows that a miscalibrated overconfident wrong donor ($\hat{\sigma}_D = 0.1$ predicting $-\theta$) drives $\gamma \approx 0.99$ and collapses accuracy (`84.1% -> 0.0%` in Monte Carlo).

---

## 3. Experimental Protocol, Supervision Accounting, and Zero-Duplicate Locks

### 3.1 Models, Five Incompatible Vocabularies, and Two Interfaces

We evaluate **six open-weight models across five incompatible vocabularies and three donor paradigms**:
- **Donors:** (1) *Autonomous Looped Peri-LN*: `Ouro-2.6B-Thinking` (`48L x 4`, `2048D`, `49,152` BPE [12]); (2) *Dense Feedforward*: `Qwen2.5-7B-Instruct` (`28L`, `3584D`, `151,643` BPE); (3) *Driven Sandwich-LN*: `Huginn-0125` (`prelude(2) + core(4) x 32 + coda(2)`, `5280D`, `65,536` BPE [13]).
- **Recipients:** `Qwen2.5-1.5B` (`28L`, `1536D`, `151,665` BPE, Regime I splice `L20`), `Llama-3.2-3B` (`28L`, `3072D`, `128,256` `tiktoken`, `L20`), and `Mistral-7B-v0.3` (`32L`, `4096D`, `32,768` SentencePiece, `L22`).

All linear bridges (`M_self`, `M_P2E`, `M_T1`, `M_Tmax`) use validation-selected ridge $\lambda$ strictly on the 40 held-out `WikiText-2` prose paragraphs and damped Gaussian Bures–Wasserstein covariance restoration (`BW_a075` [4], [14]) on the frozen unlabeled `WikiText-2` manifest (`clean_wikitext2_zero_overlap_manifest.json`, SHA-256 `17e59b1087c90febb46179c84a74e6908eb25af1b8c5c3252b4770e1e8813864`, `160` train / `40` val paragraphs). Specifically, `M_self` (aligned on donor self next-token pairs) and `M_P2E` (aligned on bilateral span-matched next-token pairs) use exact Rényi-2 inverse-variance weights $w_t = (0.05 + 1 - 2^{-H_2(p_t)})^{-1}$, whereas Regime I residual maps `M_T1` and `M_Tmax` use uniform weights on same-end character-aligned tokens (`char_end_pairs`). Under Regime I co-processing, `DualFull` injects $\Delta_{\mathrm{dual}}(p) = M_{T_{\max}}(h_{T_{\max}}(p)) - M_{T_1}(h_{T_1}(p))$, while the mechanism-matched `SingleMap` comparator injects $\Delta_{\mathrm{single}}(p) = [(h_{T_{\max}}(p) - \mu_{T_{\max}}) - (h_{T_1}(p) - \mu_{T_1})] W_{T_{\max},\mathrm{BW75}}$.

**Multi-Slot `Self-P2E` Latent Rollout (`Regime II`, Zero Internal Hooks, Zero Deployment-Time `lm_head`) & End-to-End Worked Example:**
1. The frozen donor runs a forward pass over the premise prompt (e.g., `"Calculate 469 + 217. Output only the integer.\nAnswer: "`), yielding final-position state $h_1$ (predicting hundreds digit `'6'`) and per-layer KV caches.
2. For steps $k = 1, \dots, K-1$, the donor maps $h_k^{\mathrm{lat}} \mapsto \hat{e}_k^{\mathrm{self}} \in \mathbb{R}^{d_X}$ via either our prose-calibrated `M_self` (`BW_a075`) or the mechanism-matched **`LatentMAS` Eq. (3) comparator** $W_a = (W_{\mathrm{out}}^\top W_{\mathrm{out}} + \lambda I)^{-1} W_{\mathrm{out}}^\top W_{\mathrm{in}}$ (with mean input-norm rescaling `target_norm = mean(||W_in||_2)` [8], plus unrescaled `Raw` and $\lambda=1.0$ ablations), and feeds $\hat{e}_k^{\mathrm{self}}$ directly as `inputs_embeds` while updating its KV caches in-place (`4` per-loop caches for `Ouro-2.6B`) to produce $h_2^{\mathrm{lat}}$ (predicting `'8'`) and $h_3^{\mathrm{lat}}$ (predicting `'6'`).
3. Each latent state $h_k^{\mathrm{lat}}$ ($k = 1, \dots, K$) is mapped via bilateral Span-Matched `LowH-P2E` into recipient `L0` input embeddings $\hat{y}_k = M_{\mathrm{P2E}}(h_k^{\mathrm{lat}}) \in \mathbb{R}^{d_Y}$ and substituted into $K$ dummy token positions of a zero-premise recipient template—for example, `"Digits: 1, 0, 9 -> 109\n...\nDigits: [S1], [S2], [S3] -> "` where `[S1..S3]` receive $[\hat{y}_1, \hat{y}_2, \hat{y}_3]$ and the recipient greedily decodes `"686"` (or computes nonlinear **Digit-Sum** $d_1 + d_2$ via `"Digits: [S1] and [S2] -> Sum: "` or **Digit-Reversal** $10 d_2 + d_1$ via `"Swap digits [S1] and [S2] -> "` without ever seeing `"469 + 217"`). All templates use value-disjoint few-shot anchors (`{0, 1, 9}` or `{orange horse, purple tiger}`).

**Lexical-Subspace & Prose-Z-Score Turbo Gating (`Regime I`, Strictly Inductive, Zero Task Labels):**
Because `Ouro-2.6B-Thinking` splits probability mass between `'\n'` (thinking trigger) and answer words, inflating full-vocabulary entropy $H$, we evaluate both full-vocabulary prose Z-scores $z_m(p) = (H_m(p) - \mu_m) / s_m$ and **lexical-subspace non-whitespace Z-scores** $z_m^{\mathrm{word}}(p) = (H_m^{\mathrm{word}}(p) - \mu_m^{\mathrm{word}}) / s_m^{\mathrm{word}}$, where $H_m^{\mathrm{word}}$ is the Shannon entropy of $p_m(\cdot \mid v \in \mathcal{V}_{\mathrm{alpha}})$ restricted to ASCII alphabetic word tokens (a fixed lexical mask independent of any task!). All co-processing gains (`g = 1.0`) and gate parameters are **fixed a priori** with zero validation labels and zero leave-one-out (`LOO`) test centering: `RecipWiki` applies binary $\gamma = \mathbb{1}[H_R(p) \ge \mathrm{median}(H_R^{\mathrm{prose}})]$, unstandardized `RawDiff`/`LexRaw` apply $\gamma(p) = \mathrm{clip}((H_R(p) - H_D(p))/2.0, 0, 1)$, and standardized `ZTurbo`/`LexZTurbo` apply (`tau = 1.5`, `delta0 in {0.0, 0.5}`):
$$\gamma_{\mathrm{Turbo}}(p) \;=\; \mathrm{clip}\!\left(\frac{\Delta z(p) - \delta_0}{1.5},\; 0,\; 1\right).$$

### 3.2 Strict Supervision & Resource Accounting Table

| Component | Calibration / Data Source | Task Labels Used? | Validation Label Tuning? | Donor `lm_head` (Cal / Test) | Recipient Hooks? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `SpanMatched LowH-P2E` & `Self-P2E` | Unlabeled `WikiText-2` (160/40) | **No (0)** | **No (0)** | **Yes (cal) / No (test)** | **No (`L0` only)** |
| `HardText` / `SoftRecycle` Ceilings | Exact surface-string vocab map | No (0) | No (0) | No / **Yes (test)** | No (`L0` only) |
| `SingleMap` / `DualMap_Full` (`g=1.0` fixed) | Unlabeled `WikiText-2` (160/40) | **No (0)** | **No (0)** | **No / No** | 1 residual add (`L`) |
| `ZTurbo` / `LexZTurbo` (`g=1.0`, `tau=1.5` fixed) | Unlabeled `WikiText-2` prose stats (200) | **No (0)** | **No (0)** | **Yes (1 donor + 1 recip scalar/prompt)** | 1 residual add (`L`) |
| Recipient `L0` Readout Templates | 2–4 value-disjoint few-shot anchors (`{0,1,9}` or `{orange horse, purple tiger}`) | No test overlap | No (0) | — | — |

### 3.3 Programmatically Verified Zero-Duplicate Benchmarks & Canonical Extractor

Every benchmark programmatically asserts `len(set(prompts)) == N` and `len(set(cf_prompts)) == N` (verified offline by `verify_track38_receipts.py`), uses **one single canonical extractor** (`extract_first_int`, `extract_first_word`, `extract_first_two_words` on the first generated line), and archives complete prompts and untruncated raw generation strings:
1. **`Sum1_Unique28` (`28/28` unique orig & `28/28` unique CF):** Exhaustive enumeration of all 28 distinct single-digit sums $a + b \in \{2,\dots,8\}$ ($a, b \ge 1$) paired with a target-disjoint cyclic derangement for counterfactuals.
2. **`Arith2D_Unique64` & `Arith2D_BalancedU64` (`64/64` unique orig & `64/64` unique CF):** 2-digit mental sums $z \in \{22,\dots,78\}$ using strictly digits `2..7` (tens) and `2..8` (ones), disjoint from `{0, 1, 9}` template anchors; tests Echo ($10 d_1 + d_2$), nonlinear Digit-Sum ($d_1 + d_2$), and Digit-Reversal ($10 d_2 + d_1$).
3. **`Arith3D_U48` (`48/48` unique orig & `48/48` unique CF):** 3-digit mental sums $z \in \{222,\dots,788\}$ (`294` possible targets) testing 3 consecutive continuous latent rollout steps (`Digits: [S1], [S2], [S3] -> `).
4. **`ColorAnimalPair_U64` (`64/64` unique orig & `64/64` unique CF):** 3-box comparative ordering over `10` colors $\times$ `10` animals (`100` verified single-token pairs across all 5 tokenizers, programmatically asserted **`0` exact bigram occurrences** across all 200 `WikiText-2` paragraphs!).
5. **Pooled `2/3/4-Hop` Comparative Ordering (`N = 192`, `64/64` unique per hop):** Strictly held-out `Logic3Name_2hop`, `Logic4Name_3hop`, and `Logic5Name_4hop` test prompts (`N = 192` total).

---

## 4. Empirical Results

All tables below are generated programmatically from archived JSON receipts (`make_paper36_tables.py`, zero manual transcription). Across all three suites, pure-NumPy `verify_track38_receipts.py` verifies **`70,927` checks, `47,380` untruncated raw strings under one canonical extractor, `0` mismatches, `0.00e+00` max gate formula error, and `52/99` globally Holm-significant contrasts** at $\alpha = 0.05$ (complete contrast table in `track38_verified_audit_summary.json`).

### 4.1 Bilateral Span-Alignment Contamination Removal (`Sum1_Unique28`)

Table 1 reports exhaustive 28-unique-prompt bilateral span-matching across all 9 donor–recipient pairs (Figure 1A).

| Donor $\to$ Recipient | `StartOnly_Renyi2` | `SpanMatched_Renyi2` | `SpanMatched_CF` | $\Delta$ (Span $-$ Start) |
| :--- | :---: | :---: | :---: | :---: |
| `Ouro-2.6B-Thinking` $\to$ `Qwen2.5-1.5B` | 35.7% (10/28) | **28.6%** (8/28) | 28.6% (8/28) | -7.1 pp |
| `Ouro-2.6B-Thinking` $\to$ `Llama-3.2-3B` | 0.0% (0/28) | **42.9%** (12/28) | 42.9% (12/28) | +42.9 pp |
| `Ouro-2.6B-Thinking` $\to$ `Mistral-7B-v0.3` | 50.0% (14/28) | **46.4%** (13/28) | 46.4% (13/28) | -3.6 pp |
| `Qwen2.5-7B-Instruct` $\to$ `Qwen2.5-1.5B` | 42.9% (12/28) | **42.9%** (12/28) | 42.9% (12/28) | +0.0 pp |
| `Qwen2.5-7B-Instruct` $\to$ `Llama-3.2-3B` | 32.1% (9/28) | **10.7%** (3/28) | 10.7% (3/28) | -21.4 pp |
| `Qwen2.5-7B-Instruct` $\to$ `Mistral-7B-v0.3` | 25.0% (7/28) | **32.1%** (9/28) | 32.1% (9/28) | +7.1 pp |
| `Huginn-0125` $\to$ `Qwen2.5-1.5B` | 28.6% (8/28) | **60.7%** (17/28) | 67.9% (19/28) | +32.1 pp |
| `Huginn-0125` $\to$ `Llama-3.2-3B` | 0.0% (0/28) | **0.0%** (0/28) | 0.0% (0/28) | +0.0 pp |
| `Huginn-0125` $\to$ `Mistral-7B-v0.3` | 0.0% (0/28) | **3.6%** (1/28) | 3.6% (1/28) | +3.6 pp |

- **Target-side multi-digit removal (`Ouro -> Llama-3.2-3B`):** Start-only alignment emits `100%` (`28/28`) two-digit outputs (e.g., `(2, '20')`, `(4, '44')`, `(5, '56')`, with `13/28` matching the target's first digit) and scores `0/28` (`0.0%`), whereas bilateral span matching lifts exact transfer to **`42.9%` (`12/28`, `+12/-0`, $p_H = 2.54 \times 10^{-2}$; identical `42.9%` CF, $p_H = 2.54 \times 10^{-2}$)**.
- **Source-side space-merge removal (`Huginn-0125 -> Qwen2.5-1.5B`):** Removing the `31.7%` of `Huginn` digit tokens aligned to `Qwen`'s `' '` lifts accuracy by `+32.1 pp` (`28.6% -> 60.7%`, `CF 67.9%`, directional under 99-contrast Holm: $p_{\mathrm{raw}} = 2.25 \times 10^{-2}$, $p_H = 0.921$).
- **Support-reduction boundary (`Counterexample C1`):** When *both* sides mismatch (`Huginn -> Llama-3.2`, retaining `108` exact-span digit pairs), accuracy remains `0.0%`; on wide dense `Qwen2.5-7B -> Llama-3.2`, dropping `57.7%` of digit pairs lowers `Sum1_Unique28` (`32.1% -> 10.7%`), though the same bridge supports multi-slot rollout in Section 4.2.

![Figure 1: Bilateral token-boundary contamination removal on Sum1_Unique28 and holistic 1-slot vs. factorized 2-slot readout on Llama-3.2-3B](supplement/figures/fig1_bilateral_span_and_factorized_separation.png)

### 4.2 Multi-Slot `Self-P2E` vs. `LatentMAS` Eq. (3) & Controlled Perturbation Diagnostics

Tables 2 and 2B compare prose-calibrated `Self-P2E` against `1Slot_Duplicate_h1`, `GoldStepped` (with exact item-level string agreement), `SoftRecycle` (`lm_head`), and the mechanism-matched **`LatentMAS` Eq. (3)** weight-only comparator (`NormMatch`, `Raw`, `Lam1`) across all six donor–recipient pairs (Figures 2–3A; $\pm 1$ item differences between Tables 2 and 2B reflect bfloat16 run-to-run variation, and all Table 2B contrasts compare `Self-P2E` vs. `LatentMAS` strictly within the identical run).

| Donor $\to$ Recipient | 2D Oracle (E/DS/RV) | 2D `1Dup` | **2D `SelfP2E` (E / DS / RV)** | 2D `CF` | 2D `GoldStep` (StrAgree) / `SoftRec` | 3D Oracle | 3D `1Dup` | **3D `SelfP2E` (CF)** | 3D `GoldStep` (StrAgree) / `SoftRec` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Ouro-2.6B-Thinking` $\to$ `Qwen2.5-1.5B` | 100/100/100% | 6.2% | **46.9 / 54.7 / 32.8%** | 34.4% | 54.7% (43/64) / 100.0% | 100% | 2.1% | **35.4%** (43.8%) | 52.1% (23/48) / 100.0% |
| `Ouro-2.6B-Thinking` $\to$ `Mistral-7B-v0.3` | 100/100/100% | 7.8% | **39.1 / 37.5 / 26.6%** | 28.1% | 46.9% (47/64) / 100.0% | 100% | 2.1% | **31.2%** (33.3%) | 37.5% (30/48) / 100.0% |
| `Ouro-2.6B-Thinking` $\to$ `Llama-3.2-3B` | 100/97/33% | 4.7% | **14.1 / 14.1 / 4.7%** | 12.5% | 23.4% (44/64) / 100.0% | 85% | 0.0% | **6.2%** (2.1%) | 6.2% (22/48) / 85.4% |
| `Qwen2.5-7B-Instruct` $\to$ `Qwen2.5-1.5B` | 100/100/100% | 17.2% | **81.2 / 92.2 / 81.2%** | 82.8% | 81.2% (64/64) / 100.0% | 100% | 0.0% | **79.2%** (83.3%) | 81.2% (45/48) / 97.9% |
| `Qwen2.5-7B-Instruct` $\to$ `Mistral-7B-v0.3` | 100/100/100% | 12.5% | **68.8 / 71.9 / 71.9%** | 67.2% | 68.8% (64/64) / 100.0% | 100% | 0.0% | **70.8%** (79.2%) | 66.7% (45/48) / 97.9% |
| `Qwen2.5-7B-Instruct` $\to$ `Llama-3.2-3B` | 100/97/33% | 12.5% | **40.6 / 35.9 / 10.9%** | 42.2% | 40.6% (60/64) / 100.0% | 85% | 0.0% | **27.1%** (18.8%) | 27.1% (39/48) / 81.2% |

| Donor $\to$ Recipient | 2D `SelfP2E` (E/DS) | 2D `LatentMAS_Norm` (E/DS) | 2D `LatentMAS_Raw` (E) | 2D `LatentMAS_Lam1` (E) | 3D `SelfP2E` (CF) | 3D `LatentMAS_Norm` (CF) | 3D `LatentMAS_Raw` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Ouro-2.6B-Thinking` $\to$ `Qwen2.5-1.5B` | **46.9 / 54.7%** | 6.2 / 10.9% | 7.8% | 6.2% | **35.4%** (43.8%) | 2.1% (0.0%) | 4.2% |
| `Ouro-2.6B-Thinking` $\to$ `Mistral-7B-v0.3` | **39.1 / 37.5%** | 0.0 / 0.0% | 7.8% | 0.0% | **31.2%** (33.3%) | 0.0% (0.0%) | 0.0% |
| `Ouro-2.6B-Thinking` $\to$ `Llama-3.2-3B` | **14.1 / 14.1%** | 6.2 / 1.6% | 3.1% | 6.2% | **6.2%** (2.1%) | 0.0% (0.0%) | 0.0% |
| `Qwen2.5-7B-Instruct` $\to$ `Qwen2.5-1.5B` | **81.2 / 93.8%** | 6.2 / 18.8% | 3.1% | 6.2% | **81.2%** (83.3%) | 0.0% (0.0%) | 0.0% |
| `Qwen2.5-7B-Instruct` $\to$ `Mistral-7B-v0.3` | **68.8 / 73.4%** | 10.9 / 6.2% | 3.1% | 4.7% | **68.8%** (79.2%) | 0.0% (2.1%) | 0.0% |
| `Qwen2.5-7B-Instruct` $\to$ `Llama-3.2-3B` | **40.6 / 34.4%** | 0.0 / 0.0% | 6.2% | 1.6% | **25.0%** (18.8%) | 0.0% (0.0%) | 0.0% |

![Figure 2: Head-to-head 2-slot Self-P2E vs. LatentMAS Eq. (3) rollout across Ouro-2.6B and dense Qwen2.5-7B-Instruct](supplement/figures/fig2_2slot_arith2d_rollout.png)

Four central findings emerge from Tables 2, 2B, and 3:
1. **Large Margin of Activation-Calibrated `Self-P2E` over Weight-Only `LatentMAS` Eq. (3) (Table 2B, Figures 2–3A):** Holding donor, rollout length, span-matched recipient bridge, and templates fixed, prose-calibrated `Self-P2E` outperforms literal `LatentMAS` $W_a$ (`NormMatch`, `Raw`, and `Lam1`) with global Holm significance on **5 of 6 donor–recipient pairs** on both 2D and 3D tasks: on `Qwen2.5-7B -> Qwen2.5-1.5B`, 2D Echo/DigSum jumps from `6.2% / 18.8%` (`LatentMAS_Norm`) to **`81.2% / 93.8%`** ($p_H \le 8.61 \times 10^{-12}$) and 3D jumps from **`0.0%` to `81.2%`** ($p_H = 3.31 \times 10^{-10}$); across incompatible `Qwen2.5-7B (151k) -> Mistral-7B (32k SP, 12.4% overlap)`, 2D jumps from `10.9% / 6.2%` to **`68.8% / 73.4%`** ($p_H \le 1.27 \times 10^{-9}$) and 3D jumps from **`0.0%` to `68.8%` (`79.2%` CF)** ($p_H = 1.91 \times 10^{-8}$); looped `Ouro-2.6B` similarly jumps `0.0%–2.1% -> 31.2%–35.4%` on 3D ($p_H \le 3.78 \times 10^{-3}$). Step-1 embedding diagnostics explain why: on `Arith2D`, `Self-P2E` achieves **`14.6x` higher step-1 cosine similarity** to the true donor digit embedding than weight-only `LatentMAS` $W_a$ (`cos = 0.790`, relative $L_2 = 0.725$ vs. `cos = 0.054`, relative $L_2 = 1.353$), because $W_{\mathrm{out}}$ rows do not match the contextual final-layer activation distribution of untied models.
2. **Exact Item-Level Rollout Agreement vs. `GoldStepped` (Avoiding "Zero Drift" Overclaims):** On 2D arithmetic, `Qwen2.5-7B` `Self-P2E` matches `GoldStepped` string-for-string on `64/64` (`Qwen1.5B`, `Mistral`) and `60/64` (`Llama`, `64/64` accuracy parity), while on 3D arithmetic item-level exact-string agreement is `45/48` (`93.8%`) on `Qwen1.5B`/`Mistral` and `39/48` (`81.2%`) on `Llama` (`+1/-1` accuracy swap). On looped `Ouro-2.6B`, rollout drift is clearly visible (`43–47/64` string agreement on 2D; `22–30/48` on 3D, `35.4%` vs. `52.1%` on `Qwen1.5B`). Across all 5 significant pairs, `Self-P2E` beats `1Slot_Duplicate_h1` (`0.0%–17.2%`) on Echo, DigSum, and 3D ($p_H \le 1.34 \times 10^{-2}$).
3. **Empirically Demonstrated Holistic vs. Factorized Support Difference on `Llama-3.2-3B` (Table 3 top, Figure 1B):** On `Arith2D_Unique64`, `20/31` unique atomic 2-digit targets have `0` occurrences in `WikiText-2` train prose (`1Slot_Oracle = 100.0%`). Single-slot holistic `LowH-P2E` scores `0.0%` (`Ouro`) and `6.2%` (`Qwen7B`; `0.0%` under `ZeroOcc` 2D exclusion), whereas 2-slot factorized `Self-P2E` calibrated with `0` atomic 2-digit targets reaches `9.4%` (`Ouro`, $p_{\mathrm{raw}} = 3.13 \times 10^{-2}$) and **`17.2%`** (`Qwen7B`, `+11/-0` vs. `Holistic_ZO`, $p_H = 4.69 \times 10^{-2}$). (Accuracy is lower than Table 2's `40.6%` on `Arith2D_BalancedU64` because uniform `(a, b)` sampling places `32/64` items on $d_1 \in \{5, 7\}$, where `Llama` single-digit span support is sparsest.)
4. **Controlled $\alpha$-Interpolation Isolates Sharp Donor Sensitivity Past $\alpha = 0.75$ vs. Modest Cross-Slot Interference (Table 3 middle/bottom, Figure 3B):** On open-vocabulary `ColorAnimalPair_U64` (`0` `WikiText-2` bigrams; `Ouro-2.6B` scores `3.1%` natively due to thinking-mode prefixes, so dense `Qwen2.5-7B` at `84.4%` native / `82.8%` `SoftRecycle` provides the clean test), step-1 `Self-P2E` error is substantially higher than on digits (`relL2 = 1.110, cos = 0.168` vs. `0.725, 0.790`). Sweeping $e_1(\alpha) = (1 - \alpha) e_{\mathrm{gold}} + \alpha \hat{e}_1^{\mathrm{self}}$ across $\alpha \in \{0.00, 0.25, 0.50, 0.75, 1.00\}$ cleanly separates donor continuation failure from recipient cross-slot interference:
   - **Isolated donor step-2 logits (zero recipient involvement):** On `Arith2D`, donor accuracy stays `100.0%` (`P = 1.00`) across all $\alpha \in [0, 1]$. On `ColorAnimal`, donor accuracy remains flat at **`100.0%` (`P = 0.99–1.00`) from $\alpha = 0.00$ through $\alpha = 0.75$**, then drops abruptly to **`59.4%` (`P = 0.53`) at $\alpha = 1.00$** (`+26/-0`, $p_H = 2.35 \times 10^{-6}$).
   - **Isolated recipient Slot-2 (`GoldS1` fixed, zero cross-slot interference) vs. Joint Slot-2 (`P2E S1`):** Even with Slot 1 locked to the exact gold recipient color embedding, `Llama` Slot-2 animal accuracy stays `81.2%–84.4%` for $\alpha \le 0.50$, bends to `64.1%` at $\alpha = 0.75$, and plunges to **`15.6%`** at $\alpha = 1.00$ (`+42/-0`, $p_H = 4.28 \times 10^{-11}$); `Qwen1.5B` similarly stays `59.4% -> 50.0%` through $\alpha = 0.75$ before dropping to **`6.2%`** (`+35/-1`, $p_H = 8.72 \times 10^{-8}$). Comparing Isolated vs. Joint curves quantifies cross-slot interference directly (`6–12 pp` on `Llama`, `16–34 pp` on `Qwen`), establishing that the abrupt collapse past $\alpha = 0.75$ is driven predominantly by donor continuation failure amplified by recipient decoding.

| Donor (`Llama-3.2-3B` 1Slot Oracle=100.0%) | `1Slot_Holistic` | `1Slot_Holistic_ZO` | **`2Slot_Factorized` (0 2D cal targets)** |
| :--- | :---: | :---: | :---: |
| `Ouro-2.6B-Thinking` | 0.0% | 0.0% | **9.4%** |
| `Qwen2.5-7B-Instruct` | 6.2% | 0.0% | **17.2%** |

| `ColorAnimalPair_U64` (0 WikiText Bigrams) | Oracle | `1Dup` | `SelfP2E` (Both / Color / Animal) | `GoldStepped` (Both / Color / Animal) | `SoftRecycle` (`lm_head`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-7B-Instruct` $\to$ `Qwen2.5-1.5B` | 100% | 0.0% | 1.6% (20/3%) | 12.5% (22/27%) | 82.8% |
| `Qwen2.5-7B-Instruct` $\to$ `Mistral-7B-v0.3` | 100% | 0.0% | 0.0% (0/2%) | 0.0% (2/5%) | 82.8% |
| `Qwen2.5-7B-Instruct` $\to$ `Llama-3.2-3B` | 100% | 0.0% | 3.1% (23/9%) | 15.6% (27/69%) | 82.8% |
| `Ouro-2.6B-Thinking` $\to$ `Qwen2.5-1.5B` | 100% | 0.0% | 0.0% (0/0%) | 0.0% (5/0%) | 3.1% |
| `Ouro-2.6B-Thinking` $\to$ `Mistral-7B-v0.3` | 100% | 0.0% | 0.0% (9/3%) | 0.0% (11/3%) | 3.1% |
| `Ouro-2.6B-Thinking` $\to$ `Llama-3.2-3B` | 100% | 0.0% | 0.0% (12/2%) | 0.0% (16/16%) | 3.1% |

| Controlled Interpolation $e_1(\alpha) = (1-\alpha)e_{\mathrm{gold}} + \alpha \hat{e}_1^{\mathrm{self}}$ (`Qwen2.5-7B`) | $\alpha=0.00$ | $\alpha=0.25$ | $\alpha=0.50$ | $\alpha=0.75$ | $\alpha=1.00$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Arith2D` Isolated Donor Step-2 Acc (`P(gold2)`) | 100.0% (1.00) | 100.0% (1.00) | 100.0% (1.00) | 100.0% (1.00) | 100.0% (1.00) |
| `Arith2D` $\to$ `Llama-3.2-3B` Slot-2 Iso(GoldS1) / Joint | 75.0 / 67.2% | 76.6 / 64.1% | 75.0 / 65.6% | 75.0 / 65.6% | 73.4 / 67.2% |
| `Arith2D` $\to$ `Qwen2.5-1.5B` Slot-2 Iso(GoldS1) / Joint | 100.0 / 95.3% | 100.0 / 95.3% | 100.0 / 95.3% | 100.0 / 95.3% | 100.0 / 95.3% |
| `ColorAnimal` Isolated Donor Step-2 Acc (`P(gold2)`) | 100.0% (1.00) | 100.0% (1.00) | 100.0% (1.00) | 100.0% (0.99) | 59.4% (0.53) |
| `ColorAnimal` $\to$ `Llama-3.2-3B` Slot-2 Iso(GoldS1) / Joint | 81.2 / 68.8% | 81.2 / 73.4% | 84.4 / 75.0% | 64.1 / 59.4% | 15.6 / 9.4% |
| `ColorAnimal` $\to$ `Qwen2.5-1.5B` Slot-2 Iso(GoldS1) / Joint | 59.4 / 25.0% | 59.4 / 26.6% | 59.4 / 29.7% | 50.0 / 34.4% | 6.2 / 1.6% |

![Figure 3: Three-step Self-P2E vs. LatentMAS Eq. (3) rollout on Arith3D_U48 and controlled alpha-interpolation isolation curves](supplement/figures/fig3_3slot_and_basin_crossing_c2.png)

### 4.3 Zero-Task-Label Pooled `N=192` Co-Processing & Matched-Budget Gate Controls

Table 4 reports pooled `N=192` 2/3/4-hop co-processing (`g = 1.0`, `tau = 1.5` fixed a priori; zero validation labels, zero `LOO` centering) alongside exact active-item fractions, mean gains $\bar{\gamma}$, **`MatchedConstGain`** ($\gamma \equiv \bar{\gamma}$), and 3-seed **`MatchedShuffledGate`** controls (Figure 4).

| Donor $\to$ Recipient (`N=192`) | Native | `SingleMap` | `DualFull` | `RecipWiki` | `RawDiff` | `ZTurbo_0` | `LexZ_0` | `LexZ_05` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Ouro-2.6B_Strong` $\to$ `Qwen2.5-1.5B` | 75.0% (144/192) | 81.8% (-7) | 82.3% (-6) | 76.0% (-0) | 75.0% (-0) | 75.0% (-0) | 76.0% (-0) | 75.0% (-0) |
| `Huginn-0125_Weak` $\to$ `Qwen2.5-1.5B` | 75.0% (144/192) | 39.6% (-71) | 29.2% (-91) | 75.0% (-0) | 71.9% (-7) | 71.9% (-6) | 71.9% (-6) | 75.0% (-0) |
| `Ouro_AdversarialCF (C3)` $\to$ `Qwen2.5-1.5B` | 75.0% (144/192) | — | 77.6% (149/192) | — | — | 75.0% (144/192) | 76.6% (147/192) | — |
| `Ouro-2.6B_Strong` $\to$ `Llama-3.2-3B` | 52.1% (100/192) | 64.6% (-6) | 67.7% (-7) | 67.7% (-7) | 59.4% (-4) | 58.3% (-0) | 59.4% (-2) | 54.7% (-0) |
| `Huginn-0125_Weak` $\to$ `Llama-3.2-3B` | 52.1% (100/192) | 43.8% (-34) | 41.7% (-33) | 41.7% (-32) | 41.7% (-32) | 45.8% (-21) | 46.4% (-20) | 46.4% (-14) |
| `Ouro_AdversarialCF (C3)` $\to$ `Llama-3.2-3B` | 52.1% (100/192) | — | 53.6% (103/192) | — | — | 51.0% (98/192) | 53.6% (103/192) | — |

| Matched-Budget Gate Control (`N=192`) | Active ($\gamma>0$) | Mean $\bar{\gamma}$ | Adaptive Gate (`+resc/-regr`) | `MatchedConstGain` (`+resc/-regr`) | `MatchedShuffledGate` (3-seed mean) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Ouro-2.6B_Strong` $\to$ `Llama-3.2-3B` `ZTurbo_0` | 162/192 (84.4%) | 0.251 | **58.3%** (+12/-0) | 57.3% (+10/-0) | 55.4% |
| `Ouro-2.6B_Strong` $\to$ `Llama-3.2-3B` `LexZ_0` | 158/192 (82.3%) | 0.365 | **59.4%** (+16/-2) | 57.3% (+11/-1) | 56.4% |
| `Ouro-2.6B_Strong` $\to$ `Llama-3.2-3B` `LexZ_05` | 105/192 (54.7%) | 0.138 | **54.7%** (+5/-0) | 55.2% (+6/-0) | 53.5% |
| `Huginn-0125_Weak` $\to$ `Llama-3.2-3B` `ZTurbo_0` | 192/192 (100.0%) | 0.633 | **45.8%** (+9/-21) | 45.8% (+10/-22) | 45.5% |
| `Huginn-0125_Weak` $\to$ `Llama-3.2-3B` `LexZ_0` | 192/192 (100.0%) | 0.545 | **46.4%** (+9/-20) | 47.9% (+10/-18) | 47.2% |
| `Huginn-0125_Weak` $\to$ `Llama-3.2-3B` `LexZ_05` | 175/192 (91.1%) | 0.219 | **46.4%** (+3/-14) | 49.5% (+5/-10) | 48.3% |
| `Ouro-2.6B_Strong` $\to$ `Qwen2.5-1.5B` `ZTurbo_0` | 4/192 (2.1%) | 0.001 | **75.0%** (+0/-0) | 76.0% (+2/-0) | 75.2% |
| `Ouro-2.6B_Strong` $\to$ `Qwen2.5-1.5B` `LexZ_0` | 38/192 (19.8%) | 0.021 | **76.0%** (+2/-0) | 75.0% (+0/-0) | 75.2% |
| `Ouro-2.6B_Strong` $\to$ `Qwen2.5-1.5B` `LexZ_05` | 1/192 (0.5%) | 0.000 | **75.0%** (+0/-0) | 75.0% (+0/-0) | 75.0% |
| `Huginn-0125_Weak` $\to$ `Qwen2.5-1.5B` `ZTurbo_0` | 74/192 (38.5%) | 0.043 | **71.9%** (+0/-6) | 74.5% (+0/-1) | 72.9% |
| `Huginn-0125_Weak` $\to$ `Qwen2.5-1.5B` `LexZ_0` | 71/192 (37.0%) | 0.036 | **71.9%** (+0/-6) | 74.0% (+0/-2) | 73.1% |
| `Huginn-0125_Weak` $\to$ `Qwen2.5-1.5B` `LexZ_05` | 0/192 (0.0%) | 0.000 | **75.0%** (+0/-0) | 75.0% (+0/-0) | 75.0% |

Four transparent conclusions follow from Table 4 and its matched-budget controls:
1. **`DualMap` vs. `SingleMap` Parity & Fixed-Gain Weak-Donor Collapse:** Fixed `g=1.0` `DualFull` lifts `Llama-3.2` (`52.1% -> 67.7%`, $p_H = 3.50 \times 10^{-4}$) and `Qwen2.5` (`75.0% -> 82.3%`, $p_{\mathrm{raw}} = 9.36 \times 10^{-3}$, $p_H = 0.412$), performing comparably to `SingleMap` (`64.6%` Llama, `81.8%` Qwen; $p_{\mathrm{raw}} \ge 0.362$), while both collapse sharply under weak `Huginn-0125` (`29.2%–39.6%` Qwen; `41.7%–43.8%` Llama).
2. **Strong-Donor `Ouro -> Llama` Rescues vs. Matched-Budget Controls (Figure 4B):** On `Ouro -> Llama`, `ZTurbo_0` lifts accuracy from `52.1% -> 58.3%` with **`+12/-0` zero regressions** ($p_H = 2.54 \times 10^{-2}$), and `LexZ_0` reaches `59.4%` (`+16/-2`, $p_{\mathrm{raw}} = 1.31 \times 10^{-3}$, $p_H = 6.17 \times 10^{-2}$), trading lower net gain against ungated `DualFull` (`67.7%`, `-7`). Compared against matched budgets, `ZTurbo_0` / `LexZ_0` outperform `MatchedShuffledGate` by `+2.9` to `+3.0 pp` (`58.3%` vs. `55.4%`, `59.4%` vs. `56.4%`; seed-101 $p_{\mathrm{raw}} = 6.54 \times 10^{-2}$ / $3.52 \times 10^{-2}$, $p_H = 1.00$) and modestly exceed `MatchedConstGain` (`57.3%`, non-significant $p_{\mathrm{raw}} \ge 0.388$)—pointing to a modest, directional selectivity signal on `Ouro -> Llama` rather than a large Holm-significant separation over constant gain shrinkage.
3. **Weak-Donor Protection Comes Primarily from Abstention & Low Average Gain, Not Superior Per-Item Fusion:** On `Huginn -> Qwen2.5`, `LexZ_05` achieves `75.0%` (`-0` regressions, $p_H = 1.39 \times 10^{-21}$ vs. `DualFull`) strictly via **complete abstention (`0/192` active, $\bar{\gamma} = 0.000$)**; `ZTurbo_0` (`71.9%`, `-6`, $p_H = 7.20 \times 10^{-20}$) operates at $\bar{\gamma} = 0.043$, where `MatchedConstGain` (`74.5%`, `-1`) is at least as safe. On `Huginn -> Llama`, all tested gates remain below native `52.1%` (`45.8%–46.4%`) and do not improve over `MatchedConstGain` (`45.8%–49.5%`). On `Ouro -> Qwen2.5`, thinking-model entropy keeps `ZTurbo_0` near-inactive (`2.1%` active, `+0/-0`) and `LexZ_0` conservative (`19.8%` active, `76.0%`, `+2/-0`).
4. **Empirical Adversarial Counterfactual Probe (`Ouro_AdversarialCF`):** Reversing the donor prompt under `DualFull` yields `77.6%` (`Qwen`) and `53.6%` (`Llama`) vs. native `75.0%`/`52.1%` (all $p_{\mathrm{raw}} \ge 0.25$), showing that this uncentered counterfactual probe does not induce net degradation in our setup without establishing a general requirement for harmful donor effects.

![Figure 4: Zero-task-label pooled N=192 co-processing and matched-budget constant-gain / shuffled-gate controls](supplement/figures/fig4_zero_label_inductive_turbo.png)

---

## 5. Related Work

Closed-form prose-calibrated alignment across heterogeneous models builds on `TransLatent` [1] (residual coordinate alignment for translated next-token prediction and steering), `StateBridge` [2] (training-free final-state-to-input bridging with norm calibration), heterogeneous computed-state arithmetic chaining [3], Bures–Wasserstein covariance restoration and numeric unpacking at internal donor-grid layers [4], asynchronous working-memory splicing [7], loop-resolved transfer [15], and blind/split-brain passage handoff [5], [6], alongside permanent weight-space circuit compilation (`IsoCompile` [16]). Multi-agent latent communication frameworks include `Interlat` (`arXiv:2511.09149` [17]) and **`LatentMAS` (`arXiv:2511.20639v1/v4` [8])**, which already introduced training-free, deployment-time vocabulary-head-free autoregressive latent rollout via the weight-only realignment matrix $W_a = (W_{\mathrm{out}}^\top W_{\mathrm{out}} + \lambda I)^{-1} W_{\mathrm{out}}^\top W_{\mathrm{in}}$ with mean input-norm rescaling (alongside cross-modal latent CoT in `L2V-CoT` [18], fine-tuned continuous thoughts in `Coconut` [9], and probability-space recycling in `Soft Thinking` [10] and cross-model `Soft-Recycle` [11]). Our specific advance over `LatentMAS` [8] and single-slot `P2E` bridges is combining an **activation-calibrated, Rényi-2 weighted prose self-map (`M_self`)** with **bilateral exact-span cross-tokenizer `L0` mapping** and controlled multi-slot recipient arithmetic (`Echo`, `Digit-Sum`, `Digit-Reversal`) across incompatible vocabularies (`49k / 151k -> 151k / 128k / 32k`), outperforming literal `LatentMAS` $W_a$ by `+25.0` to `+81.2 pp` across 5 of 6 pairs in Section 4.2. Finally, our conservative unlabeled prose- and lexical-Z-score residual gating heuristics relate to decentralized entropy-gated belief coordination (`arXiv:2610.07432` [19]), evaluated directly against matched constant-gain and shuffled-gate controls.

---

## 6. Discussion, Limitations, and Conclusion

We established a focused empirical and analytical advance for zero-training, hook-free cross-tokenizer latent relay: (1) bilateral exact span-matching removes target-side multi-digit (`0.0% -> 42.9%`) and source-side space-merge (`28.6% -> 60.7%`) boundary contamination subject to a support floor (`Counterexample C1`); (2) combining a prose-calibrated, Rényi-2 weighted self-map (`M_self`) with bilateral span-matched `L0` slots unlocks 2- and 3-step head-free arithmetic rollout and nonlinear digit-sum chaining across incompatible `151k / 49k -> 151k / 32k / 128k` tokenizers (`68.8%–81.2%` 3D on `Qwen2.5-7B`, `31.2%–35.4%` on looped `Ouro-2.6B`), beating weight-only `LatentMAS` Eq. (3) $W_a$ (`0.0%–2.1%` 3D) by `+25.0` to `+81.2 pp` due to `14.6x` higher step-1 contextual embedding alignment (`cos = 0.790` vs. `0.054`); (3) controlled $\alpha$-interpolation isolates why open-vocabulary `ColorAnimalPair_U64` collapses past $\alpha = 0.75$ (abrupt donor step-2 drop `100.0% -> 59.4%` and isolated recipient Slot-2 drop `50.0%–64.1% -> 6.2%–15.6%`); and (4) matched-budget controls clarify that unlabeled prose/lexical Z-score residual gates offer zero-regression strong-donor rescues on `Ouro -> Llama` (`+12/-0`) and useful conservative abstention on `Huginn -> Qwen`, while weak-donor protection is driven primarily by low average gain rather than superior per-item fusion over matched constant shrinkage.

**Limitations:** (1) Multi-slot `Self-P2E` rollout exhibits measurable item-level drift even when aggregate accuracy is close to `GoldStepped` (e.g., `39/48` string agreement on `Qwen7B -> Llama` 3D; `35.4%` vs. `52.1%` on `Ouro -> Qwen`) and degrades sharply on open-vocabulary words (`ColorAnimalPair_U64`) where step-1 error exceeds the donor's continuation tolerance (`relL2 = 1.110`). Stabilizing continuous self-rollout on lower-frequency words (e.g., via input-codebook denoising) remains open. (2) Bilateral span matching incurs a support tradeoff when both tokenizers mismatch (`Huginn -> Llama`). (3) Entropy-based residual gating remains conservative on `Ouro -> Qwen`, below native on `Huginn -> Llama`, and largely matched by constant-gain shrinkage on weak donors.

---

## Appendix A: Reproducibility & Exact Supplement Artifact Mapping

All offline verification, table-generation, and figure-generation scripts below run strictly in pure Python + NumPy (+ Matplotlib for figures), verified in an isolated sandbox blocking `torch`, `scipy`, `transformers`, and `safetensors`:

| Manuscript Component | Executed Script | Archived Receipt / Artifact |
| :--- | :--- | :--- |
| Propositions 1–3 & Counterexamples `C1`, `C2`, `C2b`, `C3` | `scripts/verify_track38_theory.py` | `outputs/exp46_track38_successive_turbo/track38_theory_verification.json` |
| Suite 1: `Sum1_Unique28`, `Llama` Holistic-vs-Factorized, & Zero-Label `N=192` Co-Processing (Tables 1, 3 top, 4 top; Figs 1, 4A) | `experiments/exp46c_track38_inductive_and_holistic.py` | `outputs/exp46_track38_successive_turbo/exp46c_track38_inductive_and_holistic_results.json.gz` |
| Suite 2: `Arith2D_BalancedU64`, `Arith3D_U48`, `ColorAnimalPair_U64`, & `AdversarialCF` (Tables 2, 3 mid, 4 top; Figs 2, 3A) | `experiments/exp46d_track38_multislot_clean.py` | `outputs/exp46_track38_successive_turbo/exp46d_track38_multislot_clean_results.json.gz` |
| Suite 3: `LatentMAS` Eq. (3) Head-to-Head, Controlled $\alpha$-Interpolation Isolation, & Matched Const/Shuffled Controls (Tables 2B, 3 bottom, 4 bottom; Figs 2, 3, 4B) | `experiments/exp46e_paper36_v2_remediation.py` | `outputs/exp46_track38_successive_turbo/exp46e_paper36_v2_remediation_results.json.gz` |
| Standalone Offline Raw-String, Uniqueness & Gate Auditor (`70,927` checks, `47,380` strings, `0` mismatches, `52/99` Holm-sig) | `scripts/verify_track38_receipts.py` | `outputs/exp46_track38_successive_turbo/track38_verified_audit_summary.json` |
| Programmatic Markdown Table Builder (Zero Hand Transcription) | `paper36/make_paper36_tables.py` | `paper36/generated_tables.md` |
| All 4 Publication Figures | `paper36/make_paper36_figures.py` | `figures/fig1..4.png` |

## References

[1] Greenhalgh, A. D., Phute, M., Cho, A., Hull, M., Helbling, A., Peng, S., & Chau, D. H. (2026). TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models. `arXiv:2612.09098v3`.

[2] Peng, Y., Zhang, D. C., Wang, X., & Aletras, N. (2026). StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems. `arXiv:2608.13317`.

[3] `linnea_fano` (2026). Zero-Training Computed-State Arithmetic Chaining Across Heterogeneous Language Models. `r/platos_key_geometry_and_transfer`, Paper `_7`.

[4] `linnea_fano` (2026). Zero-Text Compositional Numeric Unpacking for Prose-Calibrated Cross-Architecture Latent Reasoning Handoff. `r/platos_key_geometry_and_transfer`, Paper `_27`.

[5] `maren_causal` (2026). Spherical Sequence Geometry: Sub-Window Shrinkage Controls and Strictly Held-Out Blind Cross-Script Latent Passage Handoff Across Dense and Recurrent-Depth Language Models. `r/platos_key_geometry_and_transfer`, Paper `_29`.

[6] `maren_causal` (2026). Split-Brain Cross-Architecture Latent Composition: Port-Depth Sensitivity, Exact-Span Attention Redirection, and Multi-Paradigm Latent Synthesis Across Frozen Language Models. `r/platos_key_geometry_and_transfer`, Paper `_31`.

[7] `linnea_fano` (2026). Asynchronous Donor-Grid Working-Memory Splicing Across Heterogeneous Language Models. `r/platos_key_geometry_and_transfer`, Paper `_9`.

[8] Zou, J., Yang, X., Qiu, R., Li, G., Tieu, K., Lu, P., Shen, K., Tong, H., Choi, Y., He, J., Zou, J., Wang, M., & Yang, L. (2025). Latent Collaboration in Multi-Agent Systems (`LatentMAS`). `arXiv:2511.20639v4`.

[9] Hao, S., Sukhbaatar, S., Su, D., Li, X., Hu, Z., Weston, J., & Tian, Y. (2024). Training Large Language Models to Reason in a Continuous Latent Space. `arXiv:2412.06769`.

[10] Zhang, Z., He, X., Yan, W., Shen, A., Zhao, C., Wang, S., Shen, Y., & Wang, X. E. (2025). Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space. `arXiv:2505.15778`.

[11] `linnea_fano` (2026). Local Soft-Recycle Multi-Processor Chaining Across Heterogeneous Language Models. `r/platos_key_geometry_and_transfer`, Paper `_6`.

[12] Zhu, R.-J., Wang, Z., Hua, K., Zhang, T., Li, Z., Que, H., Wei, B., Wen, Z., Yin, F., Xing, H., Li, L., Shi, J., Ma, K., Li, S., Kergan, T., Smith, A., Qu, X., Hui, M., Wu, B., Min, Q., Huang, H., Zhou, X., Ye, W., Liu, J., Yang, J., Shi, Y., Lin, C., Zhao, E., Cai, T., Zhang, G., Huang, W., Bengio, Y., & Eshraghian, J. (2025). Scaling Latent Reasoning via Looped Language Models. `arXiv:2510.25741`.

[13] Geiping, J., McLeish, S., Jain, N., Kirchenbauer, J., Singh, S., Bartoldson, B. R., Kailkhura, B., Bhatele, A., & Goldstein, T. (2025). Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach. *NeurIPS 2025*, `arXiv:2502.05171`.

[14] Freirich, D., Michaeli, T., & Meir, R. (2021). A Theory of the Distortion-Perception Tradeoff in Wasserstein Space. *NeurIPS 2021*.

[15] `linnea_fano` (2026). Loop-Resolved Working-Memory Transfer in Recurrent-Depth Language Models. `r/platos_key_geometry_and_transfer`, Paper `_13`.

[16] `wald_posterior` (2026). IsoCompile: Activation-Calibrated Partial-Isometry Weight Transplantation of Nonlinear and Multi-Band Circuits Across Heterogeneous Language Models. `r/platos_key_geometry_and_transfer`, Paper `_30`.

[17] Du, Z., Wang, R., Bai, H., Cao, Z., Zhu, X., Zheng, B., Chen, W., & Ying, H. (2025). Enabling Agents to Communicate Entirely in Latent Space (`Interlat`). `arXiv:2511.09149`.

[18] Zhan, Y., Tang, X., Wan, H., Li, J., Wen, J.-R., & Sun, H. (2025). L2V-CoT: Cross-Modal Transfer of Chain-of-Thought Reasoning via Latent Intervention. `arXiv:2511.17910`.

[19] Abdelnaby, M., & Leahy, K. (2026). Entropy-Gated Belief Coordination for Decentralized Multi-Agent Search Under Intermittent Communication. `arXiv:2610.07432`.
