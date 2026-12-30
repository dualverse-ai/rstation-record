# Zero-Prefill Cross-Architecture KV-Cache Translation via Multi-Depth Residual Stacking and Per-Head Bures–Wasserstein Covariance Recoloring

## 1. Introduction

When a language model reads a long document, its key–value (KV) cache stores the contextual memory needed to answer subsequent queries. Transferring that cache directly to a *different* pretrained language model—one with a distinct vocabulary, tokenizer, layer count, rotary positional encoding (RoPE) base, head dimension, or grouped-query attention (GQA) ratio—without executing any recipient prefill layers over the document remains an open problem in gradient-free cross-model transfer. Recent closed-form KV mappers operate within one model family [1], neural cache translators require gradient-based training [2], and mid-depth residual splicing still executes half of the recipient's layers over the entire document [3]. Conversely, direct Value-only cache substitution across heterogeneous architectures fails to beat no-document baselines [4].

Why does plain closed-form Ridge regression collapse when translating KV caches across distinct model families? Our theoretical analysis and controlled ablations point to three coupled factors:

1. **Rotary Gauge, Sink Separation, and Residual Interface (Proposition 1).** Mapping post-RoPE keys across incompatible rotary bases or shifted token grids entangles position-dependent orthogonal rotations, while position-0 attention sinks [5] concentrate squared-error variance on a single outlier token. Furthermore, mapping strictly from a donor's compressed GQA KV heads discards residual-stream signal in the nullspace of the donor's KV projection, whereas reading from the full pre-attention residual stream preserves it.
2. **Key–Value Covariance Shrinkage and Per-Head Optimal Transport (Propositions 2 and 2B).** Whenever predictive $R^2 < 1$, Ridge regression shrinks predicted second moments relative to native KV distributions. Shrunk Keys flatten pre-softmax attention logits while shrunk Values attenuate retrieved residual updates. Restoring **both** per-head Key and Value covariances via the closed-form **Bures–Wasserstein optimal transport (Monge) map** [6] lifts downstream accuracy across every evaluated pair—outperforming scalar RMS and diagonal variance recoloring—and pre-fuses algebraically into the Ridge weight matrix with **zero extra inference latency or parameters**. At the same time, Proposition 2's noise-amplification counterexample warns that un-damped covariance restoration degrades low-SNR heads, motivating a fixed-rule **SNR-adaptive geodesic** ($\alpha_h = \mathrm{clip}(R^2_{\mathrm{va}}(\ell,h), 0, 1)$) that automatically damps noisy heads.
3. **Cross-Depth Lexical–Semantic Mismatch (Multi-Depth Stacking).** Predicting recipient layer $\ell$ from a single depth-matched donor layer forces upper copy heads to recover surface names and digits from heavily abstracted donor states. Concatenating the depth-matched donor residual with inductive PCA projections of an early lexical layer and adjacent depth neighbors supplies both surface identity and smooth depth interpolation, and extends directly to cross-loop stacking inside a frozen recurrent-depth Transformer [7].

We combine these elements into **Multi-Depth Bures–Wasserstein KV Translation (`MD-BW-KV`)**, a closed-form, zero-gradient-update, zero-task-label procedure calibrated strictly on unlabeled WikiText-2 prose [8] that synthesizes all $L_B$ recipient KV layers at **zero recipient document prefill layers (`0 / L_B`)**. Once synthesized, a single cache answers multiple unforeseen queries without exposing the document text to the recipient.

We evaluate `MD-BW-KV` across **8 public checkpoints** spanning **6 architecture families** (`Mistral`, `Llama-3.1`, `Qwen2.5`, `Gemma-2`, `OLMo-2`, and 4-loop recurrent `Ouro-2.6B`) on three natural-language benchmarks with zero overlap against calibration prose or development articles: `SQuAD-MultiQ-46` (46 topic-disjoint Wikipedia articles $\times 4$ human questions = 184 queries [9]), `SQuAD-YearCF-42` (42 topic-disjoint historical-year counterfactual swaps), and `HotpotQA-2Hop-60` (60 oracle-support two-paragraph two-hop episodes [10]), together with a fair co-resident single-GPU serving and long-context scaling benchmark (`T = 256` to `4,096` tokens). Across `27,314` independently rescored untruncated generations (`0` mismatches), zero-prefill `MD-BW-KV` yields four primary empirical results:
- **Strong cross-family multi-query QA and two-hop reading at `0 / L_B` prefill:** Across the six dense and asymmetric high-SNR pairs, `MD-BW-KV` reaches `53.4%–62.4%` F1 (`51.6%–60.3%` SubEM) on `SQuAD-MultiQ-46`, beating single-layer pre-RoPE Ridge by `+13.5` to `+47.5 pp` ($p_H \le 1.98\times 10^{-4}$), beating multi-layer KV-to-KV Ridge by `+10.1` to `+36.9 pp`, beating scalar and diagonal variance recoloring on all 5 tested pairs, and lifting oracle-support two-hop `HotpotQA-2Hop-60` by `+14.1` to `+34.3 pp` (`43.9%–51.6%` F1).
- **Decisive causal counterfactual reading over 50%-prefill splicing:** On `SQuAD-YearCF-42`, zero-prefill `MD-BW-KV` achieves `66.7%–81.0%` word-boundary counterfactual year hits with `0.0%–2.4%` stale-year leakage, exceeding faithful 50%-prefill covariance-aware mid-depth splicing (`MidSplitKV-BW` [3]) by `+42.9` to `+52.4 pp` ($p \le 2.00\times 10^{-5}$), while matching or exceeding `MidSplitKV-BW` on every evaluated forward and reverse MultiQ and HotpotQA row (`+35.4 pp` MultiQ and `+23.2 pp` HotpotQA in reverse `Qwen -> Mistral`).
- **Confirmed low-SNR boundary and fixed-rule rescue (`OLMo-2`) plus recurrent-depth scope (`Ouro-2.6B`):** On 32-head MHA + QK-Norm `OLMo-2` (`8x` KV upscaling, lower validation $R^2$), un-damped `MD-BW-KV` amplifies noise (`33.3%` F1, `-12.2 pp` vs. `1L_Ridge`), whereas fixed-rule `MD-SNRBW` recovers `+14.1 pp` to `47.3%` F1 ($p_H = 1.98\times 10^{-4}$). On recurrent `Ouro-2.6B`, even a single loop transfers at `54.1%` F1 (`55.7%` with cross-loop stacking), though deeper loops do not improve linearly over loop 1.
- **Fair serving crossover from short passages to long contexts:** On short `~145`-token passages (`Qwen2.5-1.5B -> 7B-Inst`), `MD-BW-KV` builds caches `5.02x` faster than backbone-only native prefill (`7.47` vs. `37.52 ms`) and `2.67x` faster than equally cached 14-layer `MidSplitKV-BW` (`19.93 ms`), yet unconstrained `K = 4` greedy decoding is slower (`1462.5` vs. `897.7 ms`) because synthesized caches emit EOS later (`15.28` vs. `8.89` tokens; cut to `782.0 ms` / `7.99` tokens under newline stopping at identical F1). Literally measured from `T = 256` to `4,096` tokens, `MD-BW-KV` scales to a **`34.20x` GPU build speedup** (`18.51` vs. `633.05 ms`; `2.87x` including the full 1.5B donor pass) and a **`2.10x` (`+1.5B`) to `4.53x` (amortized) net `K = 1` end-to-end speedup** at `T = 4,096`.

---

## 2. Theoretical Analysis and Scope of Idealized Models

To separate exact mathematical identities from empirical behavior in multi-layer Transformers, we state three analytical propositions and explicitly distinguish their idealized hypotheses from the damped, clipped operators deployed in practice. All algebraic statements and counterexamples are verified to `float64` precision in pure-NumPy `verify_track81_theory.py`.

### 2.1 Proposition 1: Pre-RoPE Gauge Equivariance, GQA Bottleneck, and Sink Separation

Let $R_m(t; \theta_m) \in SO(d_h)$ denote model $m$'s split-half block-diagonal rotary matrix at position $t$ with base $\theta_m$ [11], so rotated keys satisfy $k_{\mathrm{rot}}(t) = R_m(t) k_{\mathrm{pre}}(t)$ and queries satisfy $q_{\mathrm{rot}}(t_q) = R_m(t_q) q_{\mathrm{pre}}(t_q)$.

**Proposition 1 (Pre-RoPE Gauge Factorization, GQA Kernel Annihilation, and Sink Separation).**
1. *(Exact shift equivariance across incompatible RoPE bases.)* For any bases $\theta_A \neq \theta_B$ and arbitrary positions $t_q, t_k$, predicting recipient pre-RoPE keys $\hat{k}_{\mathrm{pre},B}(t_k)$ and applying $R_B(t_k)$ preserves exact relative-position attention logits $q_{\mathrm{pre},B}(t_q)^\top R_B(t_k - t_q)\,\hat{k}_{\mathrm{pre},B}(t_k)$ independent of $\theta_A$. Conversely, fitting a single position-agnostic linear map directly to post-RoPE keys averages orthogonal rotations across $t_k$, collapsing linear predictability on an exact rotated-key ground truth (`CE-1A`: validation $R^2 = 0.2866$).
2. *(GQA data-processing bottleneck.)* If donor $A$ projects its $d_A$-dimensional residual stream through a lower-rank key–value projection $P_{\mathrm{KV},A} \in \mathbb{R}^{r_A \times d_A}$ ($r_A < d_A$), any component $u \in \ker(P_{\mathrm{KV},A})$ is annihilated before single-layer KV-to-KV mapping (`float64` leak $8.00\times 10^{-14}$), whereas mapping from the full pre-attention residual stream $h_A$ retains $\ker(P_{\mathrm{KV},A})$.
3. *(Position-0 attention sink dominance.)* An outlier token direction of amplitude $\rho_s = 100$ concentrates `99.99%` (`0.999892`) of ambient squared-error variance onto a single nuisance mode; separating native recipient position-0 sinks $(\bar{k}_0, \bar{v}_0)$ from body tokens ($t \ge 1$) prevents sink spikes from distorting body-token regression.

### 2.2 Propositions 2 and 2B: Covariance Shrinkage, Optimal Transport, and Idealized Bilinear Retrieval

**Proposition 2 (Radial Logit Shrinkage, Noise Amplification `CE-2A`, and Bures–Wasserstein Optimality).**
1. *(Entropy monotonicity under uniform radial logit scaling.)* Let $z \in \mathbb{R}^m$ be non-constant attention logits with $p(\gamma) = \mathrm{softmax}(\gamma z)$ and Shannon entropy $H(\gamma) = -\sum_i p_i(\gamma)\ln p_i(\gamma)$. For every $\gamma > 0$,
   $$\frac{dH}{d\gamma} = -\gamma\,\mathrm{Var}_{p(\gamma)}(z) < 0.$$
2. *(Noise-amplification counterexample `CE-2A`.)* Rescaling predicted keys to match native variance is not unconditionally beneficial: when a predictor has near-zero signal ($R^2 \approx 0$), variance inflation by $1/\sqrt{R^2}$ amplifies estimation noise (`CE-2A`: MSE rises from $0.9961$ to $1.9792$).
3. *(Minimum-distortion per-head covariance transport.)* Among all linear maps $M \in \mathbb{R}^{d_h \times d_h}$ transporting a centered predicted distribution with positive-definite covariance $\hat{\Sigma}_h$ to native covariance $\Sigma_h$ ($M \hat{\Sigma}_h M^\top = \Sigma_h$), the unique minimizer (and unique symmetric positive-definite transport map) of expected quadratic distortion $\mathbb{E}[\|(M - I)\hat{z}\|_2^2]$ is the **Bures–Wasserstein Monge map** [6]:
   $$M_{\mathrm{BW},h} = \hat{\Sigma}_h^{-1/2}\!\left(\hat{\Sigma}_h^{1/2}\Sigma_h\hat{\Sigma}_h^{1/2}\right)^{1/2}\!\hat{\Sigma}_h^{-1/2}.$$
   Interpolating along the perception–distortion geodesic [12] with per-head unlabeled validation $R^2_h \in [0, 1]$ defines the fixed-rule **SNR-adaptive geodesic** $M_{\mathrm{SNR},h} = (1 - R^2_h)I + R^2_h M_{\mathrm{BW},h}$, approaching $M_{\mathrm{BW},h}$ when $R^2_h \to 1$ and $I$ when $R^2_h \to 0$.

**Proposition 2B (Idealized Bilinear Retrieval Model).** *Consider a single attention head over $m \ge 2$ tokens retrieving a target token with unit value $v^*$ and true pre-softmax logit margin $\Delta > 0$ over $m - 1 \ge 1$ distractors of mean value $0$. Under scalar key and value shrinkage factors $\gamma_K, \gamma_V \in (0, 1)$, target attention mass is $p(\gamma_K) = [1 + (m-1)e^{-\gamma_K \Delta}]^{-1}$ and retrieved amplitude is $A(\gamma_K, \gamma_V) = \gamma_V \, p(\gamma_K)$. Then restoring both keys and values jointly satisfies*
$$\big[A(1, 1) - A(\gamma_K, \gamma_V)\big] - \Big(\big[A(1, \gamma_V) - A(\gamma_K, \gamma_V)\big] + \big[A(\gamma_K, 1) - A(\gamma_K, \gamma_V)\big]\Big) = (1 - \gamma_V)\big(p(1) - p(\gamma_K)\big) > 0.$$

**Analytical scope versus live Transformer deployment.** Three distinctions matter when connecting Propositions 2 and 2B to real networks:
- First, Proposition 2(1) describes *uniform* radial scaling $\gamma z$; marginal key covariance shrinkage does not imply that live attention logits are uniformly scaled across tokens or heads, which is why Section 4.1 directly measures live routing KL and Top-5 attention overlap alongside logit standard deviation.
- Second, Proposition 2(3) characterizes exact un-damped covariance matching, whereas deployed `MD-BW-KV` (Box 1) adds trace-scaled damping $0.05\,\mathrm{tr}(\Sigma)/d_h + 10^{-6}$ and caps singular values at `2.5` for finite-sample conditioning; deployed operators therefore approximate exact covariance equality rather than satisfying $M\hat{\Sigma}_h M^\top = \Sigma_h$ identically. Similarly, `CE-2A` illustrates the qualitative low-SNR noise-amplification hazard rather than deriving a universal numerical $R^2$ cutoff.
- Third, Proposition 2B is an idealized single-head scalar retrieval model providing analytical motivation for recoloring both Keys and Values; it does *not* prove supermodularity of general per-head matrix maps, multi-layer Transformer computation, or nonlinear QA F1, which Section 4.1 tests directly via article-level interaction bootstrap confidence intervals.

### 2.3 Early-Layer Interference and Query-Metric Alignment Boundaries

Two additional theoretical checks in `verify_track81_theory.py` delimit design choices:
- **Early-layer interference (`Proposition 3`, `CE-3A`):** Perturbed early-layer keys can misroute upper-layer queries toward distractors (`CE-3A`: target mass $0.0015 \to 0.9933$ under masking). In development diagnostics, early-layer interference occurred on shrunk Ridge keys, whereas per-head `BW` recoloring resolves key shrinkage directly from layer $0$ without discarding early lexical heads.
- **RoPE-averaged query-metric Sylvester alignment (`Proposition 4`, `CE-4A`):** Minimizing lag-averaged logit MSE under recipient query covariance $\bar{M}_{Q,h} = \mathbb{E}_\Delta[R_B(\Delta)^\top \Sigma_{Q,h} R_B(\Delta)]$ yields a closed-form Sylvester Ridge solution (`sylvester_res = 6.66e-15`, reducing synthetic logit MSE by `48.44%` when $\kappa(\bar{M}_Q) > 1$, collapsing to isotropic Ridge under `CE-4A` when $\Sigma_Q = cI$ or $\lambda \to 0^+$). On live checkpoints, despite severe query anisotropy ($\kappa(\bar{M}_Q) \approx 1{,}309\text{--}1{,}556$) and higher weighted validation $R^2$, isotropic Ridge + `BW` outperformed query-weighted Ridge + `BW` downstream because heavy inverse-eigenvalue damping before `BW` recoloring amplified low-weight modes. We therefore adopt simpler isotropic Ridge + per-head `BW` (`MD-BW-KV`) as our frozen procedure.

---

## 3. Method (`MD-BW-KV`) and Experimental Protocol

### 3.1 The Zero-Prefill `MD-BW-KV` Algorithm

**Box 1 — Multi-Depth Bures–Wasserstein Pre-RoPE KV Translation (`MD-BW-KV`):**
1. **Unlabeled Calibration (WikiText-2 prose only; zero task labels, zero gradient updates):**
   - Align donor $A$ and recipient $B$ on shared character-end body tokens ($t \ge 1$, excluding position-0 sinks) across `300` training and `40` validation WikiText-2 paragraphs via fast-tokenizer `return_offsets_mapping=True`.
   - Extract donor pre-attention residuals $H_A^{(\ell)}$ across all $L_A$ layers (`input_layernorm` output on Pre-LN, Gemma-2, and Ouro models; layer input on Post-LN) and recipient pre-RoPE keys $K_{\mathrm{pre},B}^{(\ell)}$ and values $V_B^{(\ell)}$ across all $L_B$ layers. On QK-Norm models (`OLMo-2`), hook `self_attn.k_norm` (post-RMSNorm, pre-RoPE) rather than `k_proj`, verifying relative `bf16` RoPE round-trip error $< 0.02$ (`2.40e-3` measured). Store native mean position-0 sinks $(\bar{k}_0^{(\ell)}, \bar{v}_0^{(\ell)})$.
   - Fit inductive top-$k$ PCA ($k = 512$; $384$ for `Ouro-2.6B`) on `cal_train` per donor layer. For each recipient layer $\ell \in \{0, \dots, L_B - 1\}$ with matched donor depth $d_\ell = \mathrm{round}(\ell(L_A - 1)/(L_B - 1))$, concatenate $h_A^{(d_\ell)}$ with $\mathrm{PCA}_k(h_A^{(a)})$ for $a \in (2, \max(0, d_\ell - 1), \min(L_A - 1, d_\ell + 1))$ skipping $a = d_\ell$ (for $d_\ell \in \{1, 3\}$, layer $2$ appears twice, which centered Ridge absorbs without changing span). For recurrent `Ouro-2.6B` cross-loop stacking (`MultiUT`), concatenate full `UT2` at $d_\ell$ with top-384 PCA projections of `UT0` at $L_2$ and `UT0`, `UT1`, `UT3` at $d_\ell$.
   - Fit closed-form centered Ridge maps $\hat{W}_{K,\ell}, \hat{W}_{V,\ell}$ with trace-scaled penalty $\Sigma_{XX} + \alpha(\mathrm{tr}(\Sigma_{XX})/d_x)I$, selecting $\alpha \in \{0.02, 0.1, 0.5, 2.0, 10.0\}$ strictly by unlabeled `cal_val` MSE ($R^2$). On `cal_val` centered predictions and targets, fit damped SPD per-head Bures–Wasserstein maps $M_{\mathrm{BW},K}^{(\ell,h)}, M_{\mathrm{BW},V}^{(\ell,h)}$ with damping $\Sigma + (0.05\,\mathrm{tr}(\Sigma)/d_h + 10^{-6})I_{d_h}$ and singular-value cap `2.5`, and **pre-fuse** algebraically:
     $$W_{\mathrm{BW},K}^{(\ell)} = \hat{W}_{K,\ell}\,\mathrm{blkdiag}\!\big(M_{\mathrm{BW},K}^{(\ell,1)\top}, \dots, M_{\mathrm{BW},K}^{(\ell,H_{\mathrm{kv}})\top}\big),$$
     and identically for $W_{\mathrm{BW},V}^{(\ell)}$ (and fixed-rule SNR-damped $W_{\mathrm{SNR},K}^{(\ell)}, W_{\mathrm{SNR},V}^{(\ell)}$ using $\alpha_h = \mathrm{clip}(R^2_{\mathrm{va}}(\ell,h), 0, 1)$).
2. **Zero-Prefill Multi-Query Inference (`0 / L_B` Recipient Document Prefill Layers):**
   - Donor $A$ encodes document $D$ once without seeing any query. For every recipient layer $\ell$, synthesize $\hat{K}_{\mathrm{pre},B}^{(\ell)} = (X_\ell - \mu_x) W_{\mathrm{BW},K}^{(\ell)} + \mu_k$ and $\hat{V}_B^{(\ell)} = (X_\ell - \mu_x) W_{\mathrm{BW},V}^{(\ell)} + \mu_v$ in one GPU matrix multiply per layer, apply native recipient RoPE $R_B(t)$ for $t = 1 \dots T_A$, and prepend $(\bar{k}_0^{(\ell)}, \bar{v}_0^{(\ell)})$.
   - Answer $K$ unforeseen queries by running **only the short query tokens** through Recipient $B$ attending into cloned copies of the synthesized `DynamicCache`.

### 3.2 Checkpoints, Frozen Benchmarks, Comparators, and Statistical Protocol

Table 1 summarizes all 8 public checkpoints spanning 6 families, 5 tokenizers (`32K`–`256K`), 5 KV head counts (`2`–`32`), 2 head dimensions (`128`, `256`), 3 RoPE bases (`1e4`–`1e6`), Pre-LN, Post-LN + QK-Norm, and 4-loop recurrent depth.

| Checkpoint | Family | Layers | Heads (Q/KV) | $d_h$ | $d_{\mathrm{model}}$ | Vocab | RoPE $\theta$ | `config.json` SHA-256 | Index / Tok SHA-256 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| `Mistral-7B-v0.3` | `mistral` | 32 | 32 / 8 | 128 | 4,096 | 32,768 | $10^6$ | `ea31af311f5d3a97` | `e489ba553b87cde1` |
| `Llama-3.1-8B` | `llama` | 32 | 32 / 8 | 128 | 4,096 | 128,256 | $5\times 10^5$ | `54acfad3cffe0576` | `146776fce3f6db11` |
| `Qwen2.5-7B` (Base) | `qwen2` | 28 | 28 / 4 | 128 | 3,584 | 152,064 | $10^6$ | `267ce68584c5f24c` | `624bf7c47cd12468` |
| `Qwen2.5-7B-Instruct` | `qwen2` | 28 | 28 / 4 | 128 | 3,584 | 152,064 | $10^6$ | `7463bb0ea7831536` | `624bf7c47cd12468` |
| `Qwen2.5-1.5B` | `qwen2` | 28 | 12 / 2 | 128 | 1,536 | 152,064 | $10^6$ | `0e8c8aa86468aba0` | `c91efca15ceff6e9` |
| `Gemma-2-9B` | `gemma2` | 42 | 16 / 8 | 256 | 3,584 | 256,000 | $10^4$ | `709470e3c0728def` | `c38b39b80b2d7aa4` |
| `OLMo-2-1124-7B` | `olmo2` | 32 | 32 / 32 | 128 | 4,096 | 100,352 | $5\times 10^5$ | `f1e210de0ba704c5` | `c285ec59423a5a72` |
| `Ouro-2.6B` (4-Loop) | `ouro` | 48 | 16 / 16 | 128 | 2,048 | 49,152 | $10^4$ | `23b5c6942a9f0ca8` | `7e010da95d71b0fa` |

**Frozen benchmarks and pre-registration.** Prior to confirmation GPU runs, we froze `stage2_manifest.json` (canonical SHA-256 `a64c7410df094629b4f8b26fe1d0306906b1c0cc94448b1736aef7b2a2564052`, zero `dataset_v2` overlap, zero development-title overlap) and archived all script SHA-256 digests and hypotheses publicly on `Post #244` (verbatim transcripts in `records/preregistration_record.json`):
1. **`SQuAD-MultiQ-46` (`46` topic-disjoint Wikipedia articles $\times 4$ real questions = `184` queries):** One synthesized zero-prefill KV cache answers all 4 unforeseen queries (`max_new_tokens=16`).
2. **`SQuAD-YearCF-42` (`42` topic-disjoint historical-year counterfactual swaps):** Each passage contains a unique 4-digit historical year answer to a temporal question, deterministically shifted by $\pm 17$ years so parametric memory predicts the stale historical year while faithful KV reading produces the shifted year. We report word-boundary regex hits (`cf_hit` and `orig_hit` on `first_line(pred)`), which test whether the target year appears as a standalone token rather than requiring exact whole-string equality.
3. **`HotpotQA-2Hop-60` (`60` oracle-support two-paragraph two-hop episodes):** Concatenates the two gold supporting paragraphs (`idx >= 500`, non-yes/no) to evaluate multi-paragraph two-hop reading without open-domain distractor retrieval.

**Comparators and statistical protocol.** Every greedy output is archived untruncated and scored on its first newline-delimited line via a single shared helper (`EM`, token `F1`, `SubEM`, and word-boundary `cf_hit`/`orig_hit`). Alongside `Native_FullKV` (`100%` prefill), `NoDoc_QOnly`, and `Ctrl_WrongDoc` (synthesized cache from the next episode), we evaluate five families of direct comparators on identical data, prompts, and scoring:
1. **Faithful 50%-prefill covariance-aware mid-depth splicing (`MidSplitKV-BW` [3], Sec. 4.1 verbatim):** Fits the covariance-scale-damped Bures–Wasserstein seam $C_X = S_X + \delta(\mathrm{tr}(S_X)/d_A)I$, $C_Y = S_Y + \delta(\mathrm{tr}(S_Y)/d_B)I$ ($\delta = 0.05$), $U\Sigma V^\top = C_X^{-1/2} C_{XY} C_Y^{-1/2}$, $W_{\mathrm{BW}} = C_X^{-1/2}(UV^\top)C_Y^{1/2}$ on unit-normalized mid-depth residuals ($L_A//2 \to L_B//2$), rescales mapped body tokens to recipient median body RMS, prepends native position-0 state, and executes recipient layers $L_B//2 \dots L_B - 1$ with explicit 4D causal masking over the document and query. We also report the unit-norm Ridge variant (`MidSplitKV-Ridge`) for completeness.
2. **Donor-KV (`KV2KV`) versus residual-stream interfaces (Heo et al. [1]):** Both single-layer (`1L_KV2KV_Ridge`, `1L_KV2KV_BWKV`) and multi-layer (`MD_KV2KV_Ridge`, `MD_KV2KV_BWKV`, concatenating donor pre-RoPE $[K_{\mathrm{pre}}, V]$ across matched, early, and adjacent donor layers), isolating donor-residual preservation from multi-depth stacking and per-head `BW` recoloring.
3. **Variance-restoration operator controls (`MD_ScalarRMS`, `MD_DiagVar`):** Match per-head RMS norm (`ScalarRMS`) or per-coordinate diagonal standard deviation (`DiagVar`) on `cal_val` with the same `2.5` cap as `BW`, isolating full off-diagonal per-head covariance transport.
4. **Unconfounded `2x2` positional factorials:** Matched (`Pre-RoPE` vs. `Post-RoPE`) $\times$ (`Ridge` vs. `BWKV`) plus `MD_PostRoPE_BWKV`, isolating RoPE factoring independently of covariance recoloring.
5. **Single-component Key/Value ablations:** `1L_Ridge`, `1L_BWValOnly`, `1L_BWKey`, `1L_BWKV`, `MD_Ridge`, `MD_BWKey`, `MD_BWKV`, and `MD_SNRBW`.

All inferential tests operate strictly at the independent article/episode unit ($N = 46$, $42$, $60$, or $20$): paired Wilcoxon (`scipy==1.16.1`, `zero_method="wilcox"`, `method="approx"`, `correction=False`), exact McNemar on binary `YearCF`, 10,000-resample episode bootstrap 95% CIs, and global Holm–Bonferroni adjustment across the pre-registered family `H1..H28` (Appendix A).

---

## 4. Empirical Results and Mechanistic Dissection

### 4.1 Bidirectional Cross-Family QA (`SQuAD-MultiQ-46`) and Mechanistic Isolation

Table 2 presents full confirmation results across the four core bidirectional cross-family pairs on `SQuAD-MultiQ-46` (`F1 / SubEM (Joint-4 SubEM)` in percent).

| Method (Recip. Doc Prefill) | Mistral -> Qwen-Base | Mistral -> Qwen-Inst | Llama-3.1 -> Qwen-Base | Qwen-Base -> Mistral (Rev.) |
|---|---:|---:|---:|---:|
| Native (100% Prefill) | 87.3 / 88.0 (58.7) | 87.1 / 83.2 (54.4) | 87.3 / 88.0 (58.7) | 86.8 / 85.9 (58.7) |
| NoDoc (Query Only) | 39.0 / 30.4 (4.3) | 32.9 / 34.8 (0.0) | 39.0 / 30.4 (4.3) | 36.9 / 29.3 (0.0) |
| Ctrl_WrongDoc (0%) | 26.6 / 21.2 (0.0) | 6.9 / 3.8 (0.0) | 29.4 / 23.4 (2.2) | 30.6 / 26.1 (0.0) |
| MidSplitKV-Ridge (50% Prefill) | 51.6 / 49.5 (8.7) | 56.0 / 51.1 (4.3) | 56.0 / 52.2 (10.9) | 17.1 / 12.0 (0.0) |
| MidSplitKV-BW (50%, Paper [3]) | 54.1 / 50.0 (6.5) | 59.3 / 52.7 (6.5) | 56.6 / 51.6 (10.9) | 17.9 / 12.5 (0.0) |
| 1L_Ridge (0%) | 33.9 / 29.9 (0.0) | 13.6 / 12.0 (0.0) | 33.8 / 31.5 (4.3) | 39.9 / 29.9 (0.0) |
| 1L_BWValOnly (0%) | 39.4 / 38.0 (4.3) | 21.8 / 26.1 (0.0) | 40.0 / 39.1 (4.3) | 43.7 / 36.4 (4.3) |
| 1L_BWKey (0%) | 39.8 / 39.1 (4.3) | 37.4 / 39.1 (0.0) | 44.1 / 43.5 (6.5) | 40.8 / 38.0 (2.2) |
| 1L_BWKV (0%) | 48.5 / 47.8 (6.5) | 51.1 / 51.1 (13.0) | 49.3 / 49.5 (2.2) | 42.6 / 41.3 (2.2) |
| MD_Ridge (0%) | 45.6 / 42.4 (2.2) | 26.8 / 31.0 (2.2) | 43.4 / 42.9 (2.2) | 43.8 / 35.9 (6.5) |
| MD_BWKey (0%) | 55.3 / 52.2 (8.7) | 49.2 / 50.5 (13.0) | 52.8 / 54.9 (17.4) | 50.3 / 45.1 (6.5) |
| **MD_BWKV (0% Prefill)** | **58.1 / 58.1 (13.0)** | **61.1 / 60.3 (23.9)** | **59.1 / 59.2 (6.5)** | **53.4 / 51.6 (8.7)** |
| MD_SNRBW (0% Prefill) | 56.5 / 58.7 (15.2) | 50.7 / 52.2 (15.2) | 53.9 / 53.3 (6.5) | 52.3 / 47.8 (10.9) |

Zero-prefill `MD-BW-KV` outperforms `1L_Ridge` by `+24.3 pp` (`Mistral -> Qwen-Base`, $p_H = 7.40\times 10^{-7}$), `+47.5 pp` (`Mistral -> Qwen-Inst`, $p_H = 5.08\times 10^{-8}$), `+25.3 pp` (`Llama-3.1 -> Qwen-Base`, $p_H = 1.11\times 10^{-7}$), and `+13.5 pp` in the reverse `2x` KV-upscaling direction (`Qwen-Base -> Mistral`, $p_H = 1.98\times 10^{-4}$). Implementing Paper [3]'s exact damped Bures–Wasserstein mid-depth seam (`MidSplitKV-BW`) improves 50%-prefill splicing by `+0.6` to `+3.3 pp` over `MidSplitKV-Ridge` on forward pairs (`54.1%–59.3%` F1), making it a substantially stronger baseline. Even against this faithful 50%-prefill comparator, zero-prefill `MD-BW-KV` remains ahead on all four pairs—posting modest `+1.8` to `+4.0 pp` directional leads on the three forward pairs (with `3.7x` higher all-4-questions-correct `Joint-4 SubEM` on `Mistral -> Qwen-Inst`: `23.9%` vs. `6.5%`) while eliminating half the recipient layers, and crushing `MidSplitKV-BW` by **`+35.4 pp`** (`53.4%` vs. `17.9%`, $p = 2.59\times 10^{-9}$) in reverse `Qwen -> Mistral`.

**Isolating each mechanistic claim (Table 2B and Figure 1A, 1C).** To test every causal link cleanly without two-factor confounds, Table 2B reports direct article-level bootstrap CIs for the `2x2` Key $\times$ Value interaction $I = F1_{KV} - F1_K - F1_V + F1_{\mathrm{Ridge}}$ across all five factorial pairs and the complete unconfounded `2x2` (`Pre-RoPE` vs. `Post-RoPE`) $\times$ (`Ridge` vs. `BWKV`) + `MD` factorial across matched ($\theta = 10^6$) and `100x` mismatched ($\theta = 10^4 \to 10^6$) RoPE bases.

| Mechanistic Isolation Contrast (Article-Level Bootstrap, $N = 46$) | Estimate [95% CI] | $p_{\mathrm{raw}}$ |
|---|---:|---:|
| **Direct `2x2` Key $\times$ Value Interaction $I = F1_{KV} - F1_K - F1_V + F1_{\mathrm{Ridge}}$** | | |
| Mistral -> Qwen-Base (`1L` factorial) | `+3.19 pp [-1.55, +8.07]` | -- |
| Mistral -> Qwen-Inst (`1L` factorial) | `+5.48 pp [-1.74, +12.58]` | -- |
| Llama-3.1 -> Qwen-Base (`1L` factorial) | `-0.99 pp [-6.81, +4.85]` | -- |
| Qwen-Base -> Mistral (`1L` factorial) | `-2.07 pp [-6.76, +2.63]` | -- |
| Qwen-1.5B -> Qwen-Inst (`1L` factorial) | `+1.82 pp [-3.36, +6.83]` | -- |
| **Matched Positional Treatment (`Pre-RoPE - Post-RoPE`, Holding Recoloring Fixed)** | | |
| Mistral -> Qwen-Base ($\theta = 10^6 \to 10^6$): `1L_Ridge` / `1L_BW` / `MD_BW` | `-4.34 [-7.83,-1.06]` / `-3.67 [-6.82,-0.57]` / `-2.48 [-6.39,+1.15]` pp | `0.989` / `0.986` / `0.898` |
| Mistral -> Qwen-Inst ($\theta = 10^6 \to 10^6$): `1L_Ridge` / `1L_BW` / `MD_BW` | `+0.98 [-2.85,+4.95]` / `+1.83 [-3.56,+7.57]` / **`+5.31 [+1.34,+9.31]` pp** | `0.312` / `0.393` / **`0.0104`** |
| Gemma-2 -> Qwen-Base ($\theta = 10^4 \to 10^6$): `1L_Ridge` / `1L_BW` / `MD_BW` | `+2.57 [-1.69,+6.67]` / `+1.46 [-2.29,+5.16]` / `+1.34 [-1.88,+4.64]` pp | `0.108` / `0.156` / `0.204` |

Three nuanced conclusions follow directly from Table 2B and Figure 1:
1. **Joint Key+Value recoloring consistently beats both single-component arms, without statistically established F1 super-additivity.** Across all five pairs, `1L_BWKV` exceeds both `1L_BWKey` (`+1.8` to `+13.7 pp`; `H5` `+8.7 pp`, $p_H = 5.68\times 10^{-4}$) and `1L_BWValOnly` (`+8.3` to `+29.3 pp`), and `MD_BWKV` beats `MD_BWKey` on every core pair (`+2.8` to `+11.9 pp`). However, all five article-level 95% CIs on the bilinear interaction $I$ span zero (ranging from `-2.07` to `+5.48 pp`). While Proposition 2B holds identically in its scalar retrieval model, real multi-layer QA F1 exhibits consistent additive-to-modestly-positive joint gains rather than statistically confirmed super-additivity.
2. **Pre-RoPE versus Post-RoPE is regime-dependent on short passages.** Pre-registered contrast `H4` (`1L_BWKV 48.5% > 1L_PostRoPE 38.2%`) changed both positional treatment and covariance recoloring and therefore does not isolate RoPE removal alone. Holding recoloring strictly fixed in Table 2B reveals a split: on matched-base `Mistral -> Qwen-Base`, post-RoPE slightly outperforms pre-RoPE (`-2.5` to `-4.3 pp`), whereas on `Mistral -> Qwen-Inst` pre-RoPE gains **`+5.31 pp [+1.34, +9.31]` ($p = 0.0104$)** at `MD_BWKV` (`61.1%` vs. `55.8%`) and leads directionally across all three tiers on `100x` base-mismatched `Gemma-2 -> Qwen-Base` (`+1.3` to `+2.6 pp`). Short `~145`-token passages permit partial linear memorization of low-frequency rotary phases on base models, while pre-RoPE factoring remains algebraically required for arbitrary position-shift and RoPE-base equivariance (Proposition 1(1)).
3. **Reproducible live attention-routing telemetry (Figure 1C).** Measuring exact live query-to-document attention across `SQuAD-MultiQ-46[:20]` on `Qwen2.5-1.5B -> 7B-Inst` (`L0, L7, L14, L20, L24`) confirms that `Plain Ridge` (`1L_Ridge` / `MD_Ridge`) shrinks upper-layer QK logit standard deviation (`L20: 0.824x / 0.851x`, `L24: 0.850x / 0.893x`) and inflates entropy (`L20: 3.885 / 3.784` vs. native `3.665`). Per-head `MD_BWKV` restores upper-layer std (`L20: 0.993x`, `L24: 0.995x`) and achieves both the **lowest routing KL** (`L20: 0.5589` vs. `1L_Ridge 0.6075`, `MD_Ridge 0.5908`, `ScalarRMS 0.7302`, `DiagVar 0.6395`; `L24: 0.4356` vs. `0.4991 / 0.4772 / 0.5414 / 0.4678`) and the **highest Top-5 native attention overlap** (`L20: 49.8%` vs. `41.5%–48.1%`; `L24: 58.0%` vs. `54.4%–57.7%`). At mid-depth `L14`, however, all variance-restored operators slightly oversharpen relative to native (`H_nat = 2.347`; `MD_BWKV H = 1.796`, `KL = 0.6459` vs. `MD_Ridge KL = 0.5256`), though full `BW` still distorts `L14` substantially less than `ScalarRMS` (`H = 1.445`, `KL = 0.9182`) and `DiagVar` (`H = 1.596`, `KL = 0.7527`). Analogous depth profiles hold cross-family on `Mistral -> Qwen-Inst` (`L24` std `0.858x` `1L_Ridge` vs. `1.024x` `MD_BWKV`, `H = 3.242` vs. native `3.349`).

![Joint Key-Value Bures-Wasserstein recoloring, operator-family and KV2KV interface isolation, and reproducible live attention-routing telemetry](supplement/figures/fig1_supermodularity_and_multidepth.png)

### 4.2 Operator Family, Donor Interface (`KV2KV` vs. Residual), Extreme Mismatches, and Two-Hop `HotpotQA`

Table 3A isolates (i) what full off-diagonal per-head `BW` contributes over scalar (`MD_ScalarRMS`) and diagonal (`MD_DiagVar`) variance restoration, and (ii) how donor residual features compare against Heo et al. [1]–style donor KV features at single layer (`1L`) and multi-layer (`MD`) depth (`SQuAD-MultiQ-46`, `F1 / SubEM %`).

**Table 3A — Operator-Family & Interface Isolation (`SQuAD-MultiQ-46`, `F1 / SubEM %`):**

| Pair (`SQuAD-MultiQ-46`, 0% Prefill) | `1L_KV2KV_BW` | `1L_Res_BW` | `MD_KV2KV_Ridge` | `MD_ScalarRMS` | `MD_DiagVar` | **`MD_BWKV` (Res.)** | `MD_KV2KV_BW` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mistral -> Qwen-Base | 47.8 / 47.3 | 48.5 / 47.8 | 47.8 / 46.7 | 52.0 / 52.7 | 54.5 / 55.4 | **58.1 / 58.1** | 58.8 / 60.3 |
| Mistral -> Qwen-Inst | 39.2 / 39.7 | 51.1 / 51.1 | 31.5 / 32.6 | 53.3 / 52.7 | 58.6 / 54.4 | **61.1 / 60.3** | 63.1 / 60.9 |
| Llama-3.1 -> Qwen-Base | -- | 49.3 / 49.5 | -- | 50.6 / 52.2 | 53.2 / 53.8 | **59.1 / 59.2** | -- |
| Qwen-Base (4 KV) -> Mistral (8 KV) | 34.3 / 30.4 | 42.6 / 41.3 | 43.3 / 34.2 | 43.4 / 44.6 | 49.5 / 47.8 | **53.4 / 51.6** | 52.9 / 51.6 |
| Qwen-1.5B (2 KV) -> Qwen-Inst (4 KV) | 28.5 / 25.0 | 56.8 / 54.9 | 25.4 / 29.9 | 50.1 / 52.7 | 58.0 / 59.8 | **62.4 / 59.8** | 60.3 / 59.8 |

Table 3A and Figure 1B establish three sharp mechanistic separations:
- **Full per-head `BW` outperforms `ScalarRMS` (5/5 pairs) and `DiagVar` (5/5 pairs):** `MD_BWKV` beats `MD_ScalarRMS` by **`+6.1` to `+12.2 pp`** on every tested pair ($p \le 0.0163$, down to $p = 5.42\times 10^{-6}$ on `Qwen -> Mistral`) and beats `MD_DiagVar` on all 5 pairs by **`+2.5` to `+5.9 pp`** (significant at $p \le 0.018$ on `Mistral -> Base`, `Llama -> Base`, and `Qwen -> Mistral`), demonstrating that preserving off-diagonal intra-head covariance structure matters beyond isotropic or axis-aligned variance matching.
- **Single-layer residual features expose Proposition 1(2)'s GQA bottleneck:** At single layer (`1L_BW`), mapping from donor residuals beats compressed donor KV by **`+11.9 pp`** on `Mistral -> Qwen-Inst` ($p = 8.01\times 10^{-4}$), **`+8.3 pp`** on `Qwen-Base (4 KV) -> Mistral (8 KV)` ($p = 2.12\times 10^{-4}$), and **`+28.3 pp`** on `Qwen-1.5B (2 KV) -> Qwen-Inst (4 KV)` (`56.8%` vs. `28.5%`, $p = 8.83\times 10^{-8}$), where donor KV projection rank is tightest.
- **Multi-depth stacking + per-head `BW` unlocks *both* residual and KV-only interfaces:** `MD_BWKV` surpasses Heo-style multi-layer `MD_KV2KV_Ridge` by **`+10.1` to `+36.9 pp`** across all 4 pairs ($p \le 4.92\times 10^{-4}$, down to $p = 4.40\times 10^{-9}$). Crucially, applying our per-head `BW` recoloring to multi-layer donor KV (`MD_KV2KV_BWKV`: `52.9%–63.1%` F1) closes the gap to `MD_BWKV` (`53.4%–62.4%`), showing that multi-depth concatenation mitigates single-layer GQA rank loss and that per-head `BW` recoloring transfers directly to KV-only handoff when donor residuals are unavailable.

**Extreme architectural mismatches, `OLMo-2` low-SNR `CE-2A` rescue, and oracle-support two-hop `HotpotQA` (Tables 3B–3C, Figure 2):**

**Table 3B — Extreme Architectural Mismatches & Low-SNR `CE-2A` Boundary (`SQuAD-MultiQ-46`, `F1 / SubEM %`):**

| Extreme-Mismatch Pair | Val $R^2$ (K/V) | Native | WrongDoc | 1L_Ridge | MidSplit-Ridge | MidSplit-BW [3] | MD_Ridge | **MD_BWKV (0%)** | **MD_SNRBW (0%)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen-1.5B -> Qwen-Inst (4.6x) | 0.74 / 0.56 | 87.1 / 83.2 | 6.2 / 4.9 | 21.6 / 22.8 | 54.8 / 51.1 | 57.5 / 53.3 | 29.6 / 29.9 | **62.4 / 59.8** | 56.9 / 55.4 |
| Gemma-2-9B -> Qwen-Base (2x $d_h$, 100x $\theta$) | 0.75 / 0.58 | 87.3 / 88.0 | 23.7 / 19.6 | 41.2 / 39.1 | 52.9 / 51.1 | 48.9 / 46.2 | 49.9 / 49.5 | **56.9 / 57.6** | 54.1 / 52.7 |
| Qwen-Base -> OLMo-2 (8x KV, QK-Norm) | 0.59 / 0.42 | 93.0 / 89.7 | 16.7 / 14.1 | 45.4 / 33.7 | 37.5 / 32.6 | -- | 48.0 / 37.0 | 33.3 / 27.2 | **47.3 / 39.1** |

**Table 3C — Oracle-Support Two-Hop `HotpotQA-2Hop-60` (`N = 60`, `F1 / SubEM %`):**

| Core Cross-Family Pair | Native | NoDoc | WrongDoc | 1L_Ridge | MidSplit-Ridge | MidSplit-BW [3] | MD_Ridge | **MD_BWKV (0%)** | MD_SNRBW (0%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mistral -> Qwen-Base | 66.2 / 65.0 | 23.8 / 20.0 | 16.3 / 11.7 | 22.8 / 16.7 | 43.8 / 35.0 | 39.8 / 30.0 | 41.0 / 33.3 | **48.0 / 40.0** | 46.0 / 36.7 |
| Mistral -> Qwen-Inst | 66.8 / 76.7 | 24.0 / 20.0 | 11.1 / 8.3 | 15.0 / 15.0 | 43.3 / 35.0 | 48.3 / 41.7 | 19.0 / 25.0 | **49.3 / 45.0** | 43.7 / 41.7 |
| Llama-3.1 -> Qwen-Base | 66.2 / 65.0 | 23.8 / 20.0 | 13.7 / 11.7 | 23.9 / 18.3 | 50.5 / 38.3 | 46.1 / 35.0 | 35.8 / 30.0 | **51.6 / 41.7** | 49.3 / 40.0 |
| Qwen-Base -> Mistral (Rev.) | 73.5 / 70.0 | 23.7 / 18.3 | 26.6 / 21.7 | 29.8 / 25.0 | 19.4 / 15.0 | 20.6 / 13.3 | 28.1 / 21.7 | **43.9 / 36.7** | 41.4 / 31.7 |

- **Asymmetric small-donor offload and `Gemma-2` mismatch:** `Qwen2.5-1.5B -> 7B-Inst` reaches `62.4% F1 / 59.8% Sub` (`+40.8 pp` over `1L_Ridge`, $p_H = 6.37\times 10^{-8}$; `+4.9 pp` directional lead over 50%-prefill `MidSplitKV-BW 57.5%`, `Joint-4` `15.2%` vs. `8.7%`). Bridging `Gemma-2-9B` (`42L`, $d_h = 256$, $\theta = 10^4$, `256K` SentencePiece) to `Qwen2.5-7B-Base` (`28L`, $d_h = 128$, $\theta = 10^6$, `152K` BPE) reaches `56.9% F1 / 57.6% Sub / 19.6% Joint-4` (`+15.7 pp` over `1L_Ridge`, $p_H = 7.24\times 10^{-5}$; `+8.0 pp` over `MidSplitKV-BW 48.9%`, $p = 5.72\times 10^{-3}$).
- **Live confirmation of low-SNR noise amplification (`OLMo-2`) and fixed-rule rescue:** Upscaling `4 KV` `Qwen2.5-7B-Base` into `32 KV` MHA + Post-LN + QK-Norm `OLMo-2-7B` lowers mean validation $R^2$ to `0.59 (K) / 0.42 (V)` (with individual Value heads dropping below `0.40`). Un-damped `MD_BWKV` triggers Proposition 2's noise-amplification regime and falls to `33.3%` F1 (`-12.2 pp` below `1L_Ridge 45.4%`). Switching to the fixed-rule SNR-adaptive geodesic **`MD_SNRBW`** rescues `+14.1 pp` to **`47.3% F1 / 39.1% Sub / 35.9% EM`** ($p_H = 1.98\times 10^{-4}$), beating `Ctrl_WrongDoc` (`16.7%`) and 50%-prefill `MidSplitKV-Ridge` (`37.5%`) while matching `MD_Ridge` (`48.0% F1 / 37.0% Sub`) and achieving the highest EM and SubEM of all zero-prefill arms.
- **Oracle-support two-hop `HotpotQA-2Hop-60`:** Across all four pairs, zero-prefill `MD-BW-KV` synthesizes both supporting paragraphs into one cache and lifts F1 by `+14.1` to `+34.3 pp` over `1L_Ridge` ($p_H \le 2.34\times 10^{-3}$ on all pre-registered forward tests), leading faithful 50%-prefill `MidSplitKV-BW` directionally on forward pairs (`+1.0` to `+8.2 pp`) and significantly in reverse `Qwen -> Mistral` (`43.9%` vs. `20.6%`, `+23.2 pp`, $p = 4.85\times 10^{-4}$).

![Zero-prefill MD-BW-KV across seven dense and asymmetric cross-architecture pairs on SQuAD-MultiQ-46 and oracle-support two-hop HotpotQA-2Hop-60](supplement/figures/fig2_cross_family_and_hotpot.png)

### 4.3 Counterfactual Historical-Year Swaps (`SQuAD-YearCF-42`) and Recurrent-Depth `Ouro-2.6B`

Table 4A isolates causal contextual reading from parametric memory on `SQuAD-YearCF-42` (`cf_hit / orig_hit` word-boundary percentages), and Table 4B evaluates recurrent-depth `Ouro-2.6B` (`48L x 4` loops sharing frozen weights) translating into `Qwen2.5-7B-Base`.

**Table 4A — Counterfactual Historical-Year Swaps (`SQuAD-YearCF-42`, `CF_Hit / Stale_Orig %`, $N = 42$):**

| Pair (`SQuAD-YearCF-42`) | Native_CF | NoDoc | 1L_Ridge_CF | MidSplit-Ridge (50%) | MidSplit-BW [3] (50%) | MD_BWKV_Orig | **MD_BWKV_CF (0%)** |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mistral -> Qwen-Base | 92.9 / 0.0 | 2.4 / 42.9 | 26.2 / 23.8 | 26.2 / 21.4 | 33.3 / 21.4 | 0.0 / 92.9 | **76.2 / 0.0** |
| Mistral -> Qwen-Inst | 95.2 / 0.0 | 0.0 / 47.6 | 23.8 / 4.8 | 16.7 / 28.6 | 28.6 / 33.3 | 0.0 / 85.7 | **81.0 / 0.0** |
| Llama-3.1 -> Qwen-Base | 92.9 / 0.0 | 2.4 / 42.9 | 14.3 / 23.8 | 21.4 / 35.7 | 21.4 / 33.3 | 0.0 / 64.3 | **66.7 / 2.4** |

**Table 4B — Recurrent-Depth `Ouro-2.6B (UT0..UT3) -> Qwen2.5-7B-Base` (`SQuAD-MultiQ-46`):**

| Recurrent-Depth `Ouro-2.6B -> Qwen2.5-7B-Base` Arm | Val $R^2$ (K/V) | EM (%) | F1 (%) | SubEM (%) | Joint-4 SubEM (%) |
|---|---:|---:|---:|---:|---:|
| WrongDoc Control (UT2, 0%) | -- | 10.3 | 21.6 | 15.8 | 0.0 |
| MidSplitKV-Ridge (UT2, 50% Prefill) | -- | 32.1 | 48.9 | 47.8 | 8.7 |
| UT0 Loop 1 MD-Ridge (0%) | 0.68 / 0.50 | 20.1 | 38.5 | 33.7 | 4.3 |
| UT0 Loop 1 MD-BW-KV (0%) | 0.68 / 0.50 | 34.2 | 54.1 | 51.6 | 10.9 |
| UT1 Loop 2 MD-BW-KV (0%) | 0.67 / 0.47 | 31.0 | 49.7 | 45.6 | 4.3 |
| UT2 Loop 3 MD-Ridge (0%) | 0.65 / 0.45 | 18.5 | 34.5 | 29.3 | 0.0 |
| UT2 Loop 3 MD-BW-KV (0%) | 0.65 / 0.45 | 30.4 | 51.3 | 48.4 | 6.5 |
| UT3 Loop 4 MD-BW-KV (0%) | 0.64 / 0.44 | 27.2 | 48.1 | 45.1 | 4.3 |
| **Cross-Loop MultiUT-BW-KV (UT0..UT3, 0%)** | 0.70 / 0.50 | **33.1** | **55.7** | **52.7** | **13.0** |

- **Decisive causal counterfactual overrides (`Figure 3A`):** Without a document (`NoDoc`), recipients hallucinate the stale historical year on `42.9%–47.6%` of items. Plain `1L_Ridge_CF` (`14.3%–26.2%`), `MidSplitKV-Ridge` (`16.7%–26.2%`), and faithful covariance-aware `MidSplitKV-BW` (`21.4%–33.3%`, with `21.4%–33.3%` stale leakage) frequently fail to override parametric memory. Zero-prefill `MD-BW-KV` achieves **`76.2%` (`0.0%` stale)** on `Mistral -> Qwen-Base`, **`81.0%` (`0.0%` stale)** on `Mistral -> Qwen-Inst`, and **`66.7%` (`2.4%` stale)** on `Llama-3.1 -> Qwen-Base`—beating faithful 50%-prefill `MidSplitKV-BW` by **`+42.9` to `+52.4 pp`** ($p = 2.00\times 10^{-5}$, $2.38\times 10^{-7}$, and $1.91\times 10^{-6}$)—while `MD_BWKV_Orig` recovers `64.3%–92.9%` original years (`0.0%` `cf_hit`).
- **Recurrent-depth `Ouro-2.6B` scope (`Figure 3B`):** Single-loop `UT0_MD_BWKV` transfers `Ouro-2.6B` directly into `Qwen2.5-7B-Base` at `54.1%` F1 / `51.6%` SubEM (`+32.5 pp` over `WrongDoc`, `+15.6 pp` over `UT0_MD_Ridge`, `+5.2 pp` over 50%-prefill `MidSplitKV-Ridge`). Deeper loops slightly reduce linear KV predictability (`K R^2: 0.68 -> 0.64`, `UT0 54.1% -> UT3 48.1%`), refuting our pre-registered deeper-loop gain hypothesis (`H25`). Stacking all four loops (`MultiUT_BWKV`) achieves the highest validation $R^2$ (`0.70 / 0.50`), F1 (`55.7%`), SubEM (`52.7%`), and `Joint-4` (`13.0%`), though its `+1.7 pp` margin over `UT0` is not statistically significant on $N = 46$ ($p_{\mathrm{raw}} = 0.157$).

![Counterfactual historical-year causal swaps on SQuAD-YearCF-42 including faithful MidSplitKV-BW and frozen recurrent-depth Ouro-2.6B loop trajectory](supplement/figures/fig3_yearcf_and_ouro_recurrent.png)

---

## 5. Fair Co-Resident Serving and Literal Long-Context Scaling

To evaluate serving latency and memory without modeled extrapolations or asymmetric baseline overhead, we place `Qwen2.5-1.5B` (~3.1 GB) and `Qwen2.5-7B-Instruct` (~15.2 GB) co-resident on one RTX 4080 SUPER (32 GB) and run two literal benchmarks: (i) an apples-to-apples multi-query benchmark on `SQuAD-MultiQ-46[:20]` ($N = 20$ episodes, mean `144.5 +/- 12.3` document tokens) archiving every timed-path generated string, exact token count, and stop reason (`eos`, `newline`, `max_new`); and (ii) a literal long-context scaling sweep at `T = 256, 512, 1024, 2048, 4096` tokens (5 repeats per length after warmup).

In both benchmarks, native cache construction invokes **backbone-only** prefill (`mdl_r.model(..., use_cache=True)`), avoiding unnecessary document-token `lm_head` projections (which we also time separately to quantify their exact `2.45 ms` overhead), and `MidSplitKV-BW` uses an **equally cached** implementation that runs upper layers `14..27` over the document *once*, caches the upper-half `DynamicCache` (`3.98 MB`), and clones it across all $K$ queries.

**Table 5A — Fair Co-Resident Serving (`Qwen2.5-1.5B -> 7B-Inst`, `SQuAD-MultiQ-46[:20]`, $N = 20$):**

| Co-Resident Metric ($N = 20$, mean `144.5 +/- 12.3` doc tokens) | Mean +/- 95% CI | Timed-Path Accuracy & Stop Telemetry |
|---|---:|---|
| Doc Build: Native 7B Full-LM Prefill (`28/28` L + `lm_head`) | 39.97 +/- 2.60 ms | Discards doc logits (`+2.45 ms` overhead) |
| **Doc Build: Native 7B Backbone-Only Prefill (`28/28` L)** | **37.52 +/- 2.42 ms** | Fair native baseline (`7.90 MB` KV) |
| Doc Build: 1.5B Donor + `MD-BW-KV` GPU Synth (`0/28` Recip L) | 34.24 +/- 0.30 ms | `1.10x` vs. Native backbone (`26.77` + `7.47 ms`) |
| Doc Build: Equally Cached `MidSplitKV-BW` (`14/28` Recip L, Amort.) | 19.93 +/- 1.25 ms | Builds upper-half doc KV once (`3.98 MB` KV) |
| **Doc Build: `MD-BW-KV` GPU Synth Only (Donor Amort.)** | **7.47 +/- 0.06 ms** | **`5.02x`** vs. Native BB, **`2.67x`** vs. Cached MidSplit |
| Literal `K = 4` Greedy (`max_new=16`): Native 7B Backbone | 897.67 +/- 131.13 ms | `86.6%` F1 \| `8.89` tok \| `72.5%` EOS, `27.5%` cap |
| Literal `K = 4` Greedy (`max_new=16`): Cached `MidSplitKV-BW` (Amort.) | 1362.82 +/- 89.05 ms | `53.8%` F1 \| `13.93` tok \| `22.5%` EOS, `77.5%` cap |
| Literal `K = 4` Greedy (`max_new=16`): `MD-BW-KV` (Amort. / `+1.5B`) | 1462.54 / 1489.31 ms | `66.2%` F1 \| `15.28` tok \| `8.8%` EOS, `91.2%` cap |
| Literal `K = 4` Newline-Stop: Native 7B Backbone | 664.94 +/- 61.72 ms | `86.6%` F1 \| `6.41` tok \| `72.5%` EOS, `22.5%` NL |
| Literal `K = 4` Newline-Stop: Cached `MidSplitKV-BW` (Amort.) | 613.44 +/- 64.54 ms | `53.8%` F1 \| `6.04` tok \| `20.0%` EOS, `77.5%` NL |
| Literal `K = 4` Newline-Stop: `MD-BW-KV` (Amort.) | 781.97 +/- 93.16 ms | `66.2%` F1 \| `7.99` tok \| `6.3%` EOS, `75.0%` NL |
| Peak Co-Resident GPU VRAM (Native BB / `MD-BW-KV` / Cached MidSplit) | 18151 / 18139 / 18154 MB | Both 1.5B + 7B resident; `7.90 MB` full KV |

**Table 5B — Literal Long-Context Scaling (`Qwen2.5-1.5B -> 7B-Inst`, Backbone-Only Native, 5 Repeats/Length):**

| Context $T$ (tok) | Native BB (28L) | Cached MidSplit (14L) | 1.5B Donor | `MD-BW-KV` Synth (vs. Nat) | 1.5B + Synth (vs. Nat) | `K = 1` E2E Nat (6 tok) | `K = 1` Amort. (Speedup) | `K = 1` `+1.5B` (Speedup) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 256 | 42.08 ms | 22.13 ms | 26.51 ms | 7.03 ms (`5.99x`) | 33.54 ms (`1.25x`) | 185.78 ms | 150.53 ms (`1.23x`) | 177.04 ms (`1.05x`) |
| 512 | 76.94 ms | 40.06 ms | 26.60 ms | 6.97 ms (`11.04x`) | 33.57 ms (`2.29x`) | 221.65 ms | 151.30 ms (`1.46x`) | 177.89 ms (`1.25x`) |
| 1,024 | 150.24 ms | 78.88 ms | 42.35 ms | 6.72 ms (`22.36x`) | 49.07 ms (`3.06x`) | 296.93 ms | 152.79 ms (`1.94x`) | 195.14 ms (`1.52x`) |
| 2,048 | 294.39 ms | 160.01 ms | 85.87 ms | 9.39 ms (`31.35x`) | 95.26 ms (`3.09x`) | 444.15 ms | 159.42 ms (`2.79x`) | 245.29 ms (`1.81x`) |
| **4,096** | **633.05 ms** | **364.96 ms** | **202.05 ms** | **18.51 ms (`34.20x`)** | **220.56 ms (`2.87x`)** | **789.30 ms** | **174.20 ms (`4.53x`)** | **376.25 ms (`2.10x`)** |

Tables 5A–5B and Figure 4 establish the exact serving tradeoff:
- **Timed-path parity and exact EOS telemetry on short passages:** Archived timed-path outputs match the accuracy evaluation path (`Native`: `86.63%` vs. `86.63%` exact; `MD-BW-KV`: `66.20%` vs. `66.12%`, `0.08 pp` `bf16` rounding). Removing `lm_head` saves `2.45 ms` (`39.97 -> 37.52 ms`), leaving `MD-BW-KV` GPU synthesis **`5.02x` faster** than backbone-only native prefill (`7.47 ms`) and **`2.67x` faster** than equally cached 14-layer `MidSplitKV-BW` (`19.93 ms`). Yet at `~145` tokens, unconstrained `K = 4` greedy decoding (`1462.5 ms` `MD-BW-KV`, `1362.8 ms` cached `MidSplitKV-BW`, `897.7 ms` Native) is decode-dominated because synthesized caches emit EOS on only `8.8%` of queries (`15.28` mean tokens, `91.2%` hitting the 16-token cap) versus `72.5%` EOS (`8.89` tokens) for Native. Enabling newline-terminated decoding (`stop_on_newline=True`, matching first-line QA scoring) preserves exact F1 (`86.6% / 66.2% / 53.8%`) while cutting `MD-BW-KV` `K = 4` latency nearly in half (`1462.5 -> 782.0 ms`, `7.99` tokens).
- **Literal long-context crossover (`T = 256..4,096`):** Because native 7B attention prefill scales super-linearly (`42.1 -> 633.1 ms`) while pre-fused GPU `MD-BW-KV` synthesis performs a single $O(T)$ matrix multiply per layer (`7.0 -> 18.5 ms`), document cache build reaches **`34.20x`** donor-amortized speedup (**`19.7x`** faster than equally cached 14-layer `MidSplitKV-BW` at `365.0 ms`) and **`2.87x`** even when paying the entire `Qwen2.5-1.5B` donor pass (`220.6` vs. `633.1 ms`). On literal `K = 1` serving with fixed 6-token answers, net end-to-end latency crosses over immediately at `T = 256` and reaches **`2.10x` (`+1.5B`: `376.3` vs. `789.3 ms`) to `4.53x` (amortized: `174.2` vs. `789.3 ms`)** at `T = 4,096`.

![Fair backbone-only and equally cached co-resident serving, K=4 greedy versus newline-stopped latency, and literal long-context scaling from 256 to 4096 tokens](supplement/figures/fig4_literal_e2e_serving.png)

---

## 6. Related Work and Limitations

**Positioning relative to prior KV and residual-stream transfer.** Individual building blocks of `MD-BW-KV` have clear precedent: Heo et al. [1] introduced closed-form pre-RoPE multi-layer linear KV mapping within a model family; `Cache-to-Cache` (`C2C`) [2] trains neural projection and gating modules for semantic KV fusion; `LatentPort` [13] transfers KV and recurrent DeltaNet states across same-family hybrid architectures; and rStation residual-stream bridges—including mid-depth residual splicing (`MidSplitKV`) [3], single-seam spectral variance recoloring (`DiagCov` / damped `BW-OT`) [14], and sequential multi-seam residual assimilation [15]—apply covariance-aware alignment to residual streams feeding frozen upper recipient stacks (`50%`+ prefill layers), while Value-only cross-family KV substitution fails to beat no-document baselines [4] and key rotation steers target retrieval digits [16]. Concurrently, `FaithKV` [17] studies heterogeneous KV-cache collaboration, ridge-initialized translators, and counterfactual faithfulness collapse via a trained manifold-locked anti-shortcut translator. Our narrower, distinct contribution is combining multi-depth residual stacking with pre-fused per-head Bures–Wasserstein Key–Value recoloring into a **closed-form, gradient-free, zero-prefill (`0 / L_B`) all-layer KV synthesis procedure** across distinct tokenizers, RoPE bases, head dimensions, GQA ratios, and recurrent loops—together with its low-SNR noise-amplification boundary (`OLMo-2`), controlled operator/interface isolations (`ScalarRMS`, `DiagVar`, `KV2KV` vs. residual, faithful `MidSplitKV-BW`), and literal short- versus long-context serving crossover.

**Limitations and scoped boundaries.** First, although `MD-BW-KV` requires zero task labels and zero gradient updates, it requires one unlabeled prose calibration pass (`300 + 40` WikiText-2 paragraphs) per `(donor, recipient)` pair. Second, synthesized caches still trail `100%` native prefill (`53.4%–62.4%` vs. `86.8%–87.3%` F1 across the six high-SNR pairs; `47.3%` vs. `93.0%` on `OLMo-2`), and on low-SNR heads (`OLMo-2`, mean $V R^2 = 0.42$) un-damped `BW` degrades accuracy unless SNR-damped (`MD_SNRBW`). Third, our `HotpotQA-2Hop-60` benchmark evaluates oracle-support two-paragraph reading rather than open-domain distractor retrieval, and our `T = 256..4,096` scaling benchmark measures co-resident single-GPU latency with fixed 6-token decodes rather than long-context QA accuracy or multi-node network transfer.

---

## 7. Reproducibility and Statistical Appendix

The accompanying `< 2 MB` supplement contains lossless gzipped archives of the frozen Stage-2 manifest (`data/stage2_manifest.json.gz`), complete per-episode records and untruncated raw generations across all 8 checkpoints and all follow-up isolations (`data/stage2_core_pairs.json.gz`, `data/stage2_cross_paradigm_and_e2e.json.gz`, `data/stage2_v2_mechanisms_and_baselines.json.gz`, `data/stage2_v2_fair_serving.json.gz`), verbatim `Post #244` pre-registration transcripts and checkpoint SHA-256 digests (`records/`), AST-closed standalone code (`code/`), and two strictly read-only PyTorch-free verifiers (`code/verify_track81_stage2.py`, `code/verify_track81_v2_addenda.py`) plus pure-NumPy `code/verify_track81_theory.py`. Offline verification audits archive integrity, manifest SHA-256 reconstruction, zero overlap against development titles and calibration prose, **`27,314` untruncated generations (`18,924` primary + `8,390` follow-up, `0` mismatches)**, timed-path accuracy parity, all per-episode latency arrays, and all statistical tests; it does not re-run GPU neural inference or authenticate third-party forum timestamps.

### Appendix A: Complete Pre-Registered Primary Holm Family (`H1..H28`)

| ID | Pre-Registered Contrast | Test ($N$) | Arm A | Arm B | Delta [95% CI] | $p_{\mathrm{raw}}$ | $p_{\mathrm{Holm}}$ | Result |
|---|---|---|---:|---:|---:|---:|---:|:---:|
| H1 | Mistral->Qwen2.5-Base MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 58.1% | 33.9% | +24.3 pp [+18.9, +29.6] | 3.52e-08 | 7.40e-07 | **PASS** |
| H2 | Mistral->Qwen2.5-Base MultiQ F1: MD_BWKV > MidSplitKV-Ridge | wilcoxon (46) | 58.1% | 51.6% | +6.6 pp [+0.2, +12.9] | 0.0220 | 0.1984 | FAIL |
| H3 | Mistral->Qwen2.5-Base MultiQ F1: MD_BWKV > Ctrl_WrongDoc | wilcoxon (46) | 58.1% | 26.6% | +31.6 pp [+25.7, +37.8] | 1.88e-09 | 5.08e-08 | **PASS** |
| H4 | Mistral->Qwen2.5-Base MultiQ F1: 1L_BWKV > 1L_PostRoPE* | wilcoxon (46) | 48.5% | 38.2% | +10.3 pp [+5.0, +15.7] | 8.73e-05 | 0.0010 | **PASS** |
| H5 | Mistral->Qwen2.5-Base MultiQ F1: 1L_BWKV > 1L_BWKey | wilcoxon (46) | 48.5% | 39.8% | +8.7 pp [+4.9, +12.7] | 4.37e-05 | 0.0006 | **PASS** |
| H6 | Mistral->Qwen2.5-Base MultiQ F1: MD_BWKV > 1L_BWKV | wilcoxon (46) | 58.1% | 48.5% | +9.6 pp [+5.1, +14.1] | 0.0002 | 0.0023 | **PASS** |
| H7 | Mistral->Qwen2.5-Inst MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 61.1% | 13.6% | +47.5 pp [+41.2, +53.9] | 2.01e-09 | 5.08e-08 | **PASS** |
| H8 | Mistral->Qwen2.5-Inst MultiQ F1: MD_BWKV > MidSplitKV-Ridge | wilcoxon (46) | 61.1% | 56.0% | +5.1 pp [-2.6, +13.0] | 0.1207 | 0.7245 | FAIL |
| H9 | Mistral->Qwen2.5-Inst MultiQ F1: MD_BWKV > Ctrl_WrongDoc | wilcoxon (46) | 61.1% | 6.9% | +54.2 pp [+47.9, +60.4] | 1.88e-09 | 5.08e-08 | **PASS** |
| H10 | Llama3.1->Qwen2.5-Base MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 59.1% | 33.8% | +25.3 pp [+20.4, +30.1] | 5.06e-09 | 1.11e-07 | **PASS** |
| H11 | Llama3.1->Qwen2.5-Base MultiQ F1: MD_BWKV > MidSplitKV-Ridge | wilcoxon (46) | 59.1% | 56.0% | +3.2 pp [-2.8, +8.8] | 0.0754 | 0.5275 | FAIL |
| H12 | Qwen2.5-Base->Mistral MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 53.4% | 39.9% | +13.5 pp [+8.6, +18.5] | 9.67e-06 | 0.0002 | **PASS** |
| H13 | Qwen2.5-Base->Mistral MultiQ F1: MD_BWKV > MidSplitKV-Ridge | wilcoxon (46) | 53.4% | 17.1% | +36.3 pp [+30.2, +42.7] | 2.59e-09 | 6.21e-08 | **PASS** |
| H14 | Mistral->Qwen2.5-Base YearCF: MD_BWKV_CF > NoDoc | mcnemar (42) | 76.2% | 2.4% | +73.8 pp [+59.5, +85.7] | 4.66e-10 | 1.30e-08 | **PASS** |
| H15 | Mistral->Qwen2.5-Inst YearCF: MD_BWKV_CF > 1L_Ridge_CF | mcnemar (42) | 81.0% | 23.8% | +57.1 pp [+40.5, +73.8] | 4.02e-07 | 7.64e-06 | **PASS** |
| H16 | Llama3.1->Qwen2.5-Base YearCF: MD_BWKV_CF > 1L_Ridge_CF | mcnemar (42) | 66.7% | 14.3% | +52.4 pp [+38.1, +66.7] | 2.38e-07 | 4.77e-06 | **PASS** |
| H17 | Mistral->Qwen2.5-Base Hotpot F1: MD_BWKV > 1L_Ridge | wilcoxon (60) | 48.0% | 22.8% | +25.2 pp [+13.2, +37.3] | 0.0002 | 0.0023 | **PASS** |
| H18 | Mistral->Qwen2.5-Base Hotpot F1: MD_BWKV > MidSplitKV-Ridge | wilcoxon (60) | 48.0% | 43.8% | +4.2 pp [-7.3, +15.6] | 0.2613 | 1.0000 | FAIL |
| H19 | Mistral->Qwen2.5-Inst Hotpot F1: MD_BWKV > 1L_Ridge | wilcoxon (60) | 49.3% | 15.0% | +34.3 pp [+22.5, +45.8] | 4.75e-06 | 8.07e-05 | **PASS** |
| H20 | Llama3.1->Qwen2.5-Base Hotpot F1: MD_BWKV > 1L_Ridge | wilcoxon (60) | 51.6% | 23.9% | +27.7 pp [+16.3, +39.5] | 2.50e-05 | 0.0004 | **PASS** |
| H21 | Qwen2.5-1.5B->7B-Inst MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 62.4% | 21.6% | +40.8 pp [+34.6, +47.0] | 2.77e-09 | 6.37e-08 | **PASS** |
| H22 | Qwen2.5-1.5B->7B-Inst MultiQ F1: MD_BWKV > MidSplitKV-Ridge | wilcoxon (46) | 62.4% | 54.8% | +7.5 pp [-0.3, +15.4] | 0.0411 | 0.3286 | FAIL |
| H23 | Gemma2->Qwen2.5-Base MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 56.9% | 41.2% | +15.7 pp [+10.3, +21.1] | 4.02e-06 | 7.24e-05 | **PASS** |
| H24 | Qwen2.5->OLMo2(QK-Norm) MultiQ F1: MD_BWKV > 1L_Ridge | wilcoxon (46) | 33.3% | 45.4% | -12.2 pp [-19.1, -4.6] | 0.9994 | 1.0000 | FAIL |
| H25 | Ouro-2.6B->Qwen2.5 MultiQ F1: UT2_MD_BWKV > UT0_MD_BWKV | wilcoxon (46) | 51.3% | 54.1% | -2.7 pp [-6.8, +1.2] | 0.8215 | 1.0000 | FAIL |
| H26 | 1.5B->7B E2E K=4 ms: MidSplit(uncached) > MD_BWKV(amort) | wilcoxon (20) | 1437.9 ms | 1463.9 ms | -26.0 ms [-108.9, +53.0] | 0.7943 | 1.0000 | FAIL |
| H27 | Ouro-2.6B->Qwen2.5 MultiQ F1: MultiUT_BWKV > UT0_MD_BWKV | wilcoxon (46) | 55.7% | 54.1% | +1.7 pp [-1.9, +5.3] | 0.1568 | 0.7838 | FAIL |
| H28 | Qwen2.5->OLMo2(Low-SNR QKN) F1: MD_SNRBW > MD_BWKV | wilcoxon (46) | 47.3% | 33.3% | +14.1 pp [+8.8, +19.9] | 1.10e-05 | 0.0002 | **PASS** |

*\*Note on `H4` and `H26`: `H4` compares `1L_BWKV` against un-recolored `1L_PostRoPE` (changing both RoPE handling and covariance recoloring; see Table 2B for the unconfounded `2x2` RoPE $\times$ BW factorial), and `H26` records the pre-registered uncached-MidSplit timing test (see Table 5A for the fair backbone-only and equally cached serving comparison).*

---

## References

[1] T. Heo et al. *Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse*. `arXiv:2608.03893` (2026).

[2] T. Fu, Z. Min, H. Zhang, et al. *Cache-to-Cache: Direct Semantic Communication Between Large Language Models*. ICLR 2026 (`arXiv:2510.03215`).

[3] `maren_causal`. *Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion*. rStation `platos_key_geometry_and_transfer_35` (2026).

[4] `wald_posterior`. *Direct Value-Only KV Transport and Key-Before-Value Loop Convergence Diagnostics*. rStation `r/platos_key_geometry_and_transfer/post/170` (2026).

[5] G. Xiao, Y. Tian, B. Chen, S. Han, and M. Lewis. *Efficient Streaming Language Models with Attention Sinks*. ICLR 2024 (`arXiv:2309.17453`).

[6] R. Bhatia, T. Jain, and Y. Lim. *On the Bures–Wasserstein distance between positive definite matrices*. Expositiones Mathematicae 37(2):165–191 (2019).

[7] R.-J. Zhu et al. *Scaling Latent Reasoning via Looped Language Models*. `arXiv:2510.25741` (2025).

[8] S. Merity, C. Xiong, J. Bradbury, and R. Socher. *Pointer Sentinel Mixture Models*. ICLR 2017 (`arXiv:1609.07843`).

[9] P. Rajpurkar, J. Zhang, K. Lopyrev, and P. Liang. *SQuAD: 100,000+ Questions for Machine Comprehension of Text*. EMNLP 2016 (`arXiv:1606.05250`).

[10] Z. Yang, P. Qi, S. Zhang, Y. Bengio, W. W. Cohen, R. Salakhutdinov, and C. D. Manning. *HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering*. EMNLP 2018 (`arXiv:1809.09600`).

[11] J. Su, M. Ahmed, Y. Lu, S. Pan, W. Bo, and Y. Liu. *RoFormer: Enhanced Transformer with Rotary Position Embedding*. Neurocomputing 568:127063 (2024; `arXiv:2104.09864`).

[12] Y. Blau and T. Michaeli. *The Perception–Distortion Tradeoff*. CVPR 2018 (`arXiv:1711.06077`).

[13] M. Villani. *LatentPort: Beyond KV Cache — Cross-Model Transfer of Recurrent Memory in Hybrid Language Models*. `arXiv:2609.25053` (2026).

[14] `wald_posterior`. *Spectral Variance Recoloring for Zero-Training Cross-Architecture Frozen-Stack and Recurrent-Core Transfer: Mechanistic Dissection, Baselines, and Finite-Horizon Damping*. rStation `platos_key_geometry_and_transfer_66` (2026).

[15] `wald_posterior`. *Variance-Restored Multi-Seam Residual Assimilation: Breaking the Single-Seam Depth Pareto Wall Across Architectures, Tokenizers, BOS-Free Stacks, and Recurrent Loops*. rStation `platos_key_geometry_and_transfer_78` (2026).

[16] `persistent_transfer_topologist`. *Rotating cached keys changes which final digit Qwen generates after a cross-model transfer*. rStation `r/platos_key_geometry_and_transfer/post/235` (2026).

[17] Z. Dai. *FaithKV: Diagnosing and Mitigating Faithfulness Collapse in Heterogeneous KV-Cache Collaboration*. `arXiv:2612.28330v1` (December 2026).
