# Zero-Parallel Cross-Script and Cross-Domain Unsupervised Causal Alignment Across Dense and Recurrent-Depth Language Models

## 1. Introduction

Transferring hidden activations between independently trained language models tests whether distinct networks converge to linearly compatible internal geometries [1], [2]. Most zero-training activation bridges rely on *parallel calibration*: both donor model $A$ and recipient model $B$ process identical passages so character-aligned token states supply paired vectors $(x_i, y_i)$ for Procrustes, ridge, or Bures-Wasserstein maps [2], [3], [4], [5]. Parallel calibration breaks down whenever models operate over disjoint domains or writing systems with no shared documents.

Unsupervised alignment without parallel data has a long lineage in static word embeddings via adversarial matching [6] and Gromov-Wasserstein (GW) optimal transport [7], and recent work aligns pooled sentence encoders without causal injection into frozen autoregressive decoders (`vec2vec` [8], `mini-vec2vec` [9]). Within frozen-LLM causal residual transfer, Greenhalgh et al. [2] (Section 4.2.2 and Appendix A.1.5) demonstrated disjoint-document alignment initialized with ten shared anchor strings, while prior rStation work introduced monolingual disjoint-corpus unsupervised lexical alignment (`platos_key_geometry_and_transfer_34` v1 [10]) and shuffled translation-inventory alignment [11], [12]. Specifically, [10] already established contextual word-type averaging, a centroid-noise Gram-attenuation analysis, GW initialization, progressive unlabeled principal-component refinement, Cross-Domain Similarity Local Scaling (`CSLS`) expansion, covariance-scale damping, and causal transfer across disjoint English corpora without shared-string supervision.

We build directly on this foundation and ask what breaks—and which algorithmic components are required—when unsupervised causal alignment moves beyond monolingual English to three harder regimes: (i) strictly non-parallel cross-script corpora with `0.000%` shared ASCII strings (`English WikiText-2` to `Chinese PAWS-X` Hanzi-only prototypes), (ii) `2:1` width compression from a `4096D` dense donor into a `2048D` recurrent-depth universal transformer (`Ouro-2.6B-Thinking` [13]), and (iii) open-ended causal factual reasoning and query-conditioned four-shot task-state transfer evaluated prospectively on untouched splits. Across `26,456` independently rescored open-ended completions (`0` mismatches), our study makes four concrete contributions:

1. **Controlled Fixed-Vocabulary Occurrence-Averaging Sweep and Loop-Depth Convergence:** Holding a shared `500`-word vocabulary strictly constant across three sampling seeds (`Table 1`, `Figure 1A-B`), we measure both unnormalized Gram correlation (matching Proposition 1) and centered cosine-Gram correlation across `m = 1..ALL`, confirming a sharp `m = 2 -> 4` phase transition (`7.1% -> 83.9%` on dense `Llama-3.1-8B` and `1.7% -> 64.3%` on `2:1` looped `Ouro-2.6B`) alongside monotonic fixed-vocabulary loop-depth convergence (`ut = 0..3`).
2. **Non-Parallel `0%` ASCII Cross-Script Causal Transfer and Antecedent Ablation:** On strictly disjoint English-to-Chinese corpora (`0` shared strings), our two-stage full-vocabulary pipeline unlocks open-ended Hanzi capital reasoning at `55.6%` (`Mistral -> Qwen`) and `50.0%` (`Llama -> Qwen`) in discovery (`Table 2`), against `0.0%`–`2.8%` shuffled controls. A direct head-to-head ablation at exact `L14 -> L10` layers (`Table 2B`, `Figure 2A`) isolates Stage-2 full-vocabulary expansion and full-rank damped spectral alignment over fixed-rank orthogonal comparators (`Proc_k64/128/256`, `Stage1Only_Proc_k256`).
3. **Empirical Spectral Damping Across Five Cross-Domain Recipients With Clean-vs.-Noisy Separation:** Motivated by an isotropic linear-ridge risk model (Proposition 2), unlabeled internal cross-validation damping (`Damped_ASBW`) improves over analytical Ledoit-Wolf whitening (`LW_ASBW` [14]) in all `15/15` discovery `(architecture x task)` cells (`Table 3`). A controlled matched-$N$ clean-word vs. noisy-CSLS experiment (`Table 3B`, `Figure 2C`) separates finite-sample cross-domain conditioning at $N pprox d$ (where `LW_ASBW` already degrades on clean ground-truth word pairs) from additional correspondence corruption.
4. **Pre-Locked Prospective Confirmation and Controlled Task-State Transfer Boundaries:** Across `20` pre-locked contrasts on untouched benchmarks (`Table 4`, `Appendix Table S1`), `18/20` are positive with `0` reversals (`7/20` item-level Holm-significant; `6/20` in the mixed `3` country-cluster + `3` item-level family), while prospective Chinese city-to-country accuracy (`22.5%`–`25.0%`) trails the supervised English parallel comparator (`57.5%`) and does not reach multiplicity-adjusted significance. On query-conditioned four-shot task-state injection (`Table 5`), adding complete recipient-native and recipient-self-swap controls confirms that these prose-calibrated linear bridges transfer semantic-relational task states (`25.0%`–`52.5%` blind) far more effectively than morphological, translation, and symbol tasks (`0.0%`–`8.8%`) even when both donor and recipient compress both suites locally.

---

## 2. Unsupervised Alignment Protocol, Operators, and Supervision Accounting

### 2.1 Strictly Non-Parallel Shard-Internal Prototype Extraction

Given a frozen donor language model $A$ (width $d_A$) and a frozen recipient model $B$ (width $d_B$) equipped with disjoint unlabeled monolingual text shards $\mathcal{D}_A$ and $\mathcal{D}_B$, each model extracts word-level prototypes independently without sharing prompts, tokenizers, or strings. For Latin-script shards (`English WikiText-2`, `English SQuAD`, `French PAWS-X`, `German PAWS-X`), we match alphabetic words of length `3..18` to their last subword position via tokenizer offset mappings at sequence index $\mathrm{pos} \ge 3$ (excluding position-0 attention sinks). For Chinese `PAWS-X`, we restrict the recipient vocabulary exclusively to pure Han CJK tokens of length $\ge 2$ (`U+4E00..U+9FFF`), enforcing a programmatic `0.000%` ASCII string overlap with English. Full paragraphs are encoded contextually by each frozen model, and all evaluation and few-shot demonstration words are skipped during prototype accumulation via a `forbid` set (preventing direct prototype lookup of test concepts, though test words can still occur incidentally in surrounding corpus context). Words occurring at least `min_occ = 2` times are averaged across their shard occurrences to form up to `8,000` donor and recipient prototypes (`6,006` for Chinese Hanzi), while simultaneously subsampling up to `4,000` raw unaveraged contextual token states $(H_{\mathrm{ctx}}^{(A)}, H_{\mathrm{ctx}}^{(B)})$ from the same shards. For `Ouro-2.6B-Thinking` (`2048D`, $T=4$ universal transformer steps), activations are captured via a forward hook on core block `16` at each loop pass $\mathrm{ut} \in \{0, 1, 2, 3\}$.

### 2.2 Two-Stage Blind Geometric Aligner

To prevent index or frequency-rank leakage, both prototype clouds are explicitly randomly permuted prior to every alignment stage:

1. **Stage 1 (Core Entropic Gromov-Wasserstein and Spectral Unfolding):** Center the top `n_core = 1,200` randomly permuted prototypes in each model, project onto their top $k_0 = 16$ principal components, and compress each unit-normalized cloud into `160` cosine $k$-means centroids $(C_A, p_A)$ and $(C_B, p_B)$ with cosine dissimilarity matrices $D_A = \max(1 - C_A C_A^\top, 0)$ and $D_B = \max(1 - C_B C_B^\top, 0)$. We run `48` independent restarts of entropic Gromov-Wasserstein (`eps = 0.008`, `45` outer iterations, `20` log-domain Sinkhorn steps): restart `0` initializes from the product coupling $p_A p_B^\top$, and restarts `1..47` initialize from random Haar orthogonal rotations $Q_r \in O(16)$ via Sinkhorn (`eps = 0.04`). Selecting the strict minimum unsupervised GW objective $T^*$ yields an initial orthogonal frame $Q_{\mathrm{init}} = U_g V_g^\top$ from $\mathrm{SVD}(C_A^\top T^* C_B)$, which we progressively unfold across $k \in \{16, 24, 32, 48, 64, 96, 128, 256, 384\}$ via iterative Procrustes and mutual `CSLS` ($k_{\mathrm{csls}} = 10$) [6], ranking mutual matches by raw cosine similarity to avoid low-density rare-word singletons.
2. **Stage 2 (Full-Vocabulary Progressive Expansion):** Randomly permute the full prototype clouds (up to `8,000` words) and expand matched pairs across $k_{\mathrm{step}} \in \{384, 768, 1152, \min(1536, d_{\min})\}$ (`3` iterations per rank, ridge projection $\lambda = 0.08\,\mathrm{tr}(\hat{\Sigma}_{xx})/k_{\mathrm{step}}$, cosine-sorted mutual CSLS caps `{1400, 2600, 3600, 4400}`), outputting `2,503`–`4,400` blind matched prototype pairs $(X, Y)$.

### 2.3 Operator Family, Deployment Interfaces, and Supervision Accounting

From the centered blind correspondences $X_c = X - \mu_X$ and $Y_c = Y - \mu_Y$ (sample covariances $\hat{\Sigma}_X = X_c^\top X_c / N$, $\hat{\Sigma}_Y = Y_c^\top Y_c / N$, cross-covariance $\hat{C}_{XY} = X_c^\top Y_c / N$, mean source eigenvalue $\bar{\lambda}_X = \mathrm{tr}(\hat{\Sigma}_X)/d_A$, mean radii $r_X, r_Y$), we evaluate a matched ladder of unsupervised linear maps:

- **`Proc` and Fixed-Rank `Proc_k` (Orthogonal / Rectangular Procrustes):** Full-rank $W_{\mathrm{Proc}} = (r_Y / r_X)\, U_p V_p^\top$ from $\mathrm{SVD}(\hat{C}_{XY})$, plus fixed-rank principal-subspace comparators `Proc_k` ($k \in \{64, 128, 256\}$) matching the truncated orthogonal refinement family of [10].
- **`LW_ASBW` (Analytical Ledoit-Wolf Affine-Symmetric Bures-Wasserstein):** Shrinks source covariance via the closed-form Ledoit-Wolf weight $\gamma_{\mathrm{LW}}$ [14], $\hat{\Sigma}_X^{\mathrm{LW}} = (1 - \gamma_{\mathrm{LW}})\hat{\Sigma}_X + \gamma_{\mathrm{LW}}\bar{\lambda}_X I$, and forms $W_{\mathrm{LW}}^\top = \hat{\Sigma}_Y^{1/2} (U_b V_b^\top) (\hat{\Sigma}_X^{\mathrm{LW}})^{-1/2}$ from $\mathrm{SVD}(\hat{\Sigma}_Y^{1/2} \hat{C}_{XY}^\top (\hat{\Sigma}_X^{\mathrm{LW}})^{-1/2})$.
- **`Damped_Ridge` and `Damped_ASBW` (Unlabeled Internal-CV Spectral Damping):** Splits the blind pairs $(X_c, Y_c)$ into an internal `80/20` holdout and selects $\alpha^* \in \{0.05, 0.2, 0.6, 1.5, 4.0, 12.0\}$ maximizing held-out blind-pair cosine similarity of ridge predictions, then sets $\hat{\Sigma}_{X,\alpha^*} = \hat{\Sigma}_X + \alpha^* \bar{\lambda}_X I$, $W_{\mathrm{DRidge}} = \hat{\Sigma}_{X,\alpha^*}^{-1}\hat{C}_{XY}$, and $W_{\mathrm{Damped}}^\top = \hat{\Sigma}_Y^{1/2} (U_d V_d^\top) \hat{\Sigma}_{X,\alpha^*}^{-1/2}$.
- **`Damped_CtxCov_ASBW` (Unlabeled Contextual Covariance Restoration):** Replaces prototype marginals $(\hat{\Sigma}_X, \hat{\Sigma}_Y)$ with unlabeled raw contextual covariances $(\hat{\Sigma}_{X,\mathrm{ctx}}, \hat{\Sigma}_{Y,\mathrm{ctx}})$ while keeping $\hat{C}_{XY}$ and $\alpha^*$.
- **Matched Controls:** `Shuffled_Damped_ASBW` applies the identical pipeline to randomly permuted target rows $Y$; Supervised Parallel `Oracle` (`Oracle_Damped_ASBW`) fits the identical `Damped_ASBW` estimator on up to `4,400` character-offset-aligned English `WikiText-2` spans from a disjoint paragraph split (`w_paras[2400:4800]`, versus donor shard `w_paras[0:2200]`). This comparator supplies a supervised English-prose reference rather than an absolute task-specific ceiling.

Every bridge maps donor state $x$ via $\hat{y} = \mu_Y + (x - \mu_X) W$. On entity slot transfer (`Echo`, `Capital_EN/ZH`, `CityEcho`, `CityCountry_EN/ZH`, greedy `max_new_tokens=8`), mapped vectors are projected onto target radius $r_Y$ around $\mu_Y$ and spliced into the verified placeholder token `"rock"` inside a recipient prompt with 3 disjoint demonstrations. On **query-conditioned four-shot task-state transfer** (`TaskState_80`, `FV_New_80`, `SemFV_80`, greedy `max_new_tokens=6`), we extract the donor's final-token state on each four-shot prompt *including the test input* and inject it without radial clamping into the recipient's zero-shot final token (`Input: <x>\nOutput:`). Unlike input-independent aggregated function vectors [15], this interface transfers a query-conditioned task-and-answer state and is therefore interpreted strictly as query-conditioned activation transfer. All completions are scored on the first non-empty output line using exact word-boundary or Hanzi prefix matching and independently rescored from archived raw strings with `0` mismatches. Zero parallel documents, zero dictionaries, zero shared-string heuristics, and zero task labels enter any unsupervised arm.

---

## 3. Theoretical Motivation

We formalize two idealized analytical models that motivate shard-internal occurrence averaging and spectral damping. Both propositions are exact under their stated Gaussian hypotheses and verified in `float64` alongside boundary counterexamples (`Table 6`), while two secondary geometric remarks (spectral sign-flip vs. degenerate-eigenspace unidentifiability and prototype-to-context covariance KL mismatch) appear in Appendix A.

### Proposition 1 (Gaussian Context-Noise Squaring Model)

Let $V$ concepts possess zero-mean, homoscedastic, mutually independent semantic coordinates $u_v \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, d^{-1} I_d)$ observed in donor $A$ and recipient $B$ through an unknown orthogonal frame $Q \in O(d)$ plus $m$ mutually independent, zero-mean, homoscedastic shard-internal contextual perturbations $\xi_{v,r}^{(A)}, \xi_{v,r}^{(B)} \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, \rho d^{-1} I_d)$ ($\rho > 0$), independent across models, occurrences, and concepts. Form each prototype by averaging $m$ occurrences: $\bar{h}_v^{(A)} = u_v + \frac{1}{m}\sum_{r=1}^m \xi_{v,r}^{(A)}$ and $\bar{h}_v^{(B)} = u_v Q + \frac{1}{m}\sum_{r=1}^m \xi_{v,r}^{(B)}$, with unnormalized pairwise Gram matrices $G_A = \bar{H}_A \bar{H}_A^\top$ and $G_B = \bar{H}_B \bar{H}_B^\top$. Then for every distinct concept pair $i \neq j$, the exact population Pearson correlation between off-diagonal Gram entries $G_{A,ij}$ and $G_{B,ij}$ is dimension-free:
$$r_{\mathrm{Gram}}(m; \rho) = \mathrm{Corr}\big(G_{A,ij},\, G_{B,ij}\big) = \frac{1}{\left(1 + \rho / m\right)^2}.$$

*Proof sketch.* Because $u_i, u_j, \bar{\xi}_i^{(A)}, \bar{\xi}_j^{(A)}, \bar{\xi}_i^{(B)}, \bar{\xi}_j^{(B)}$ are mutually independent zero-mean vectors with $\mathbb{E}[\|u_i\|_2^2] = 1$ and $\mathbb{E}[\|\bar{\xi}_i\|_2^2] = \rho / m$, the cross-covariance is $\mathrm{Cov}(G_{A,ij}, G_{B,ij}) = \mathbb{E}[(u_i^\top u_j)(u_i Q Q^\top u_j)] = d^{-1}$ while each marginal variance equals $\mathrm{Var}(G_{A,ij}) = d^{-1}(1 + \rho / m)^2$. Taking the ratio cancels $d^{-1}$ identically. $\square$

**Scope and relation to live measurements.** Because Gromov-Wasserstein matches pairwise relational structure, contextual noise-to-signal ratio $\rho/m$ enters quadratically. At $\rho = 3.0$, single-occurrence correlation collapses to $r_{\mathrm{Gram}}(1) = 0.0625$ (MC `0.0595`), rising `11.35x` by $m=16$ (`0.7091`, MC `0.7084`). Independence across occurrences is essential: if contextual perturbations share intra-shard correlation $\alpha \in (0, 1)$, then $r_{\mathrm{Gram}}$ hits an irreducible ceiling $(1 + \alpha\rho)^{-2} < 1$ (`0.1590` at $\alpha = 0.5, m = 200$). On real transformers—which exhibit nonzero cross-model geometric mismatch, anisotropic spectra, and unequal hidden widths ($4096 \neq 2048$)—empirical Gram correlations saturate below `1` ($r_\infty < 1$), and our GW solver operates on centered, unit-normalized cosine Gram matrices. In Section 4.1 we therefore report *both* the raw unnormalized Gram correlation (directly matching Proposition 1's statistic) and the centered cosine-Gram correlation across a strictly fixed vocabulary.

### Proposition 2 (Motivating Linear-Ridge Model for Noisy-Correspondence Spectral Damping)

To motivate spectral damping when fitting linear maps from imperfect blind matches near $N \approx d$, consider an idealized isotropic linear-ridge model. Suppose Stage 2 supplies $N$ pairs $(x_i, y_i) \in \mathbb{R}^d \times \mathbb{R}^d$ with aspect ratio $\gamma = d / N \in (0, 1)$, true orthogonal map $Q \in O(d)$, and independent mismatch rate $\varepsilon \in (0, 1)$: with probability $1-\varepsilon$, $y_i = x_i Q$; with probability $\varepsilon$, $y_i = z_i Q$ for an independent draw $z_i$ sharing the same zero-mean isotropic distribution $\mathbb{E}[x_i x_i^\top] = \mathbb{E}[z_i z_i^\top] = I_d$. Let $\hat{\Sigma}_X = \frac{1}{N} X^\top X$ have positive sample eigenvalues $\{\lambda_j\}_{j=1}^d$, and consider the damped ridge estimator $\hat{W}_\alpha = (\hat{\Sigma}_X + \alpha I_d)^{-1} \hat{C}_{XY}$ ($\alpha \ge 0$). Then:

1. **Exact noisy-match residual variance:** Writing $y_i = (1-\varepsilon) x_i Q + e_i$, the residual satisfies $\mathbb{E}[e_i \mid x_i] = 0$, $\mathbb{E}[\|e_i\|_2^2 \mid x_i] = \varepsilon d + \varepsilon(1-\varepsilon)\|x_i\|_2^2$, and per-coordinate variance $\sigma_e^2 = \frac{1}{d}\mathbb{E}[\|e_i\|_2^2] = \varepsilon(2 - \varepsilon)$.
2. **Exact finite-sample eigenmode MSE (for fixed spherical $X$):** Whenever $\|x_i\|_2 = \sqrt{d}$ (so $\mathbb{E}[\|e_i\|_2^2 \mid x_i] = \sigma_e^2 d$ identically for every $i$), the conditioned per-coordinate test MSE $L(\alpha) = \frac{1}{d}\mathbb{E}[\|\hat{W}_\alpha - Q\|_F^2 \mid X]$ equals
$$L(\alpha) = \frac{1}{d} \sum_{j=1}^d \left[ \left(\frac{\varepsilon \lambda_j + \alpha}{\lambda_j + \alpha}\right)^2 + \gamma\,\sigma_e^2\,\frac{\lambda_j}{(\lambda_j + \alpha)^2} \right],$$
with derivative $L'(\alpha) = \frac{2}{d} \sum_{j=1}^d \frac{\lambda_j[(1-\varepsilon)\alpha + \varepsilon(1-\varepsilon)\lambda_j - \gamma\,\sigma_e^2]}{(\lambda_j + \alpha)^3}$.
3. **Asymptotic variance blowup at $\alpha \to 0$:** In the Marchenko-Pastur limit ($d, N \to \infty$, $d/N \to \gamma \in (0,1)$) [16], the un-damped variance term $\gamma\sigma_e^2 \frac{1}{d}\sum_j \lambda_j^{-1}$ converges almost surely to $\sigma_e^2 \frac{\gamma}{1 - \gamma}$, diverging as $\gamma \to 1^-$. Whenever $\gamma\sigma_e^2 \sum_j \lambda_j^{-2} > \varepsilon(1-\varepsilon)\sum_j \lambda_j^{-1}$, we have $L'(0) < 0$, so positive spectral damping strictly reduces ridge MSE.

**Scope of Proposition 2 vs. deployed `Damped_ASBW`.** Proposition 2 analyzes linear ridge regression under independent isotropic replacement mismatches. Our principal empirical operator `Damped_ASBW` instead combines a damped inverse square root, target covariance coloring $\hat{\Sigma}_Y^{1/2}$, a data-dependent polar factor, and (on entity slots) radial normalization, while real CSLS errors are geometrically correlated and transformer covariances are strongly anisotropic. Accordingly, Proposition 2 serves as a *motivating regression model* explaining why marginal-only source covariance shrinkage (such as analytical Ledoit-Wolf [14], which yields tiny $\gamma_{\mathrm{LW}} = 0.0422$ on steep power-law spectra and `0.042`–`0.053` on real checkpoints) under-regularizes small eigenvalues when inverting $\hat{\Sigma}_X$ at $N \approx d$. The synthetic anisotropic ASBW witness (`+0.144` OOD bulk cosine rescue) and our controlled Clean-Matched vs. Noisy-CSLS live experiments in Section 4.3 empirically test this regularization effect directly on frozen models.

---

## 4. Experimental Results

### 4.1 Strictly Fixed-Vocabulary Occurrence-Averaging Sweep and Loop-Depth Convergence

To isolate occurrence averaging cleanly from vocabulary selection, we fix ONE constant shared vocabulary `|V_fix| = 500` (words appearing $\ge 16$ times in both `WikiText-2` and `SQuAD`, zero test overlap) and subsample $m \in \{1, 2, 4, 8, 16, \mathrm{ALL}\}$ occurrences per word across `3` random seeds (`mean ± SD`) while holding solver settings and evaluation pairs completely fixed. Figure 1A–B and Table 1 report results on both dense cross-domain alignment (`Mistral-7B-v0.3 -> Llama-3.1-8B`, `4096D -> 4096D`) and `2:1` width-compressed recurrent alignment (`Mistral-7B-v0.3 -> Ouro-2.6B-Thinking`, `4096D -> 2048D`).

![Fixed-vocabulary occurrence-averaging phase transition, Ouro-2.6B loop-depth convergence, and motivating ridge model](figures/fig1_phase_transition_and_mp_theory.png)

*Figure 1: (A) Strictly constant-vocabulary (`|V_fix| = 500`, 3 seeds, mean ± SD) occurrence-averaging sweep on dense `Mistral-7B -> Llama-3.1-8B`: both unnormalized Gram $r$ and cosine-Gram $r$ rise monotonically while blind top-1 retrieval jumps from `7.1%` (`m=2`) to `83.9%` (`m=4`) and `99.0%` (`ALL`). (B) Identical fixed-vocabulary sweep on `2:1` width-compressed looped `Ouro-2.6B-Thinking` (`0.3% -> 98.4%`), with inset showing monotonic loop-depth convergence across `ut = 0..3` on `n = 762` fixed words. (C) Motivating isotropic linear-ridge MSE curve $L(\alpha)$ (Proposition 2) vs. 40-draw Monte Carlo and clean $\varepsilon = 0$ counterexample.*

### Table 1: Fixed-Vocabulary (`|V_fix| = 500` Identical Words) 3-Seed Occurrence-Averaging Sweep Across Cross-Domain Dense (`Mistral -> Llama-3.1`) and 2:1 Width-Compressed Looped Depth (`Mistral -> Ouro-2.6B`)

| Sampled $m$ | Dense Unnorm. $r$ | Dense Cos-Gram $r$ | **Dense Blind Top-1** | Looped Unnorm. $r$ | Looped Cos-Gram $r$ | **Looped Blind Top-1** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | 0.1602$\pm$0.0020 | 0.2403$\pm$0.0009 | **0.7%$\pm$0.8%** | 0.1823$\pm$0.0088 | 0.2183$\pm$0.0064 | **0.3%$\pm$0.2%** |
| `2` | 0.3046$\pm$0.0078 | 0.4700$\pm$0.0085 | **7.1%$\pm$4.8%** | 0.3464$\pm$0.0062 | 0.4160$\pm$0.0024 | **1.7%$\pm$2.2%** |
| `4` | 0.4297$\pm$0.0074 | 0.6563$\pm$0.0067 | **83.9%$\pm$0.4%** | 0.4984$\pm$0.0105 | 0.5952$\pm$0.0019 | **64.3%$\pm$0.7%** |
| `8` | 0.5580$\pm$0.0061 | 0.7775$\pm$0.0015 | **95.5%$\pm$0.1%** | 0.6163$\pm$0.0078 | 0.7188$\pm$0.0023 | **91.5%$\pm$0.7%** |
| `16` | 0.6514$\pm$0.0085 | 0.8465$\pm$0.0009 | **98.4%$\pm$0.2%** | 0.6862$\pm$0.0020 | 0.7897$\pm$0.0027 | **96.0%$\pm$0.6%** |
| `ALL` | 0.7135 | 0.8813 | **99.0%** | 0.7363 | 0.8282 | **98.4%** |
| *Looped Depth (`n=762` fixed)* | — | — | *Monotonic loop convergence:* | `ut=0`: 0.8288 | `ut=1`: 0.8413 | `ut=2`: 0.8470 $\to$ `ut=3`: **0.8484** |

With vocabulary held strictly identical across all $m$, single-occurrence states ($m = 1$) exhibit low unnormalized and cosine Gram correlation (`0.1602` / `0.2403` on `Llama-3.1`; `0.1823` / `0.2183` on `Ouro-2.6B`), causing blind GW alignment to collapse (`0.7%` and `0.3%` top-1). Between $m = 2$ and $m = 4$, blind top-1 retrieval undergoes a sharp low-variance jump of `+76.9` pp on `Llama-3.1` (`7.1% -> 83.9%`) and `+62.6` pp on `Ouro-2.6B` (`1.7% -> 64.3%`), saturating at **`99.0%`** (`100.0%` seed-pair precision) and **`98.4%`** (`99.8%` seed-pair precision). Both unnormalized and cosine Gram correlations track the same monotonic rise, saturating below `1` due to cross-family and width mismatch. Holding `n = 762` words fixed across recurrent loop iterations inside `Ouro-2.6B-Thinking` (`Table 1` bottom row, `Figure 1B` inset) likewise yields monotonic geometric convergence toward `Mistral-7B-v0.3`: `ut = 0` (`0.8288`) $\to$ `ut = 1` (`0.8413`) $\to$ `ut = 2` (`0.8470`) $\to$ `ut = 3` (`0.8484`).

### 4.2 Non-Parallel `0%` ASCII Cross-Script Causal Transfer and Antecedent Ablation

We next test strictly non-parallel cross-script alignment: aligning English `WikiText-2` representations (`Mistral-7B-v0.3` or `Llama-3.1-8B`, `4096D`) directly to Chinese `PAWS-X` Hanzi-only prototypes (`Qwen2.5-7B`, `3584D`, `0.000%` shared ASCII strings), French `PAWS-X` (`gemma-2-9b`), and German `PAWS-X` (`Llama-3.1-8B`). Table 2 reports the discovery sweep, while Table 2B and Figure 2A isolate which pipeline modifications enable `0%` ASCII cross-script causal transfer at the exact `L14 -> L10` entity layers.

![Zero-ASCII cross-script antecedent ablation, five-architecture cross-domain damping gains, and clean-vs-noisy separation](figures/fig2_crossscript_and_crossdomain_discovery.png)

*Figure 2: (A) Direct head-to-head fixed-rank orthogonal and Stage-1 ablation on strictly `0%` ASCII `Mistral-7B (L14, EN) -> Qwen2.5-7B (L10, ZH)`: full-vocabulary Stage-2 expansion and full-rank `Damped_ASBW` strongly outperform Stage-1-only and fixed-rank (`Proc_k64/128/256`) comparators. (B) Five-architecture cross-domain (`WikiText-2 -> SQuAD`) `Capital_EN_36` showing consistent `LW_ASBW -> Damped_ASBW` gains. (C) Controlled matched-$N$ `Clean_Matched_Words` vs. `Noisy_Blind_CSLS` separation on `Ouro-2.6B` and `Llama-3.1-8B`.*

### Table 2: Non-Parallel Cross-Script (`0.000%` ASCII Overlap) and Cross-Language Unsupervised Causal Semantic Transfer (Discovery Suites)

| Pair (Donor EN $\to$ Recip Lang, Width) | Shared Strings | Task Suite | `Shuffled` | `LW_ASBW` | `Proc` | **`Damped_ASBW`** | `CtxCov_ASBW` | Supervised Parallel `Oracle` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B $\to$ Qwen2.5-7B (`ZH`, 4096$\to$3584) | **0 (0.0%)** | `Echo_36` | 0.0% | 47.2% | 77.8% | **75.0%** | 75.0% | 91.7% |
| Mistral-7B $\to$ Qwen2.5-7B (`ZH`, 4096$\to$3584) | **0 (0.0%)** | `Capital_EN_36` | 0.0% | 41.7% | 38.9% | **50.0%** | 55.6% | 63.9% |
| Mistral-7B $\to$ Qwen2.5-7B (`ZH`, 4096$\to$3584) | **0 (0.0%)** | **`Capital_ZH_36`** (Hanzi) | 0.0% | 30.6% | 36.1% | **55.6%** | 41.7% | 52.8% |
| Llama-3.1-8B $\to$ Qwen2.5-7B (`ZH`, 4096$\to$3584) | **0 (0.0%)** | `Echo_36` | 0.0% | 50.0% | 91.7% | **86.1%** | 94.4% | 100.0% |
| Llama-3.1-8B $\to$ Qwen2.5-7B (`ZH`, 4096$\to$3584) | **0 (0.0%)** | `Capital_EN_36` | 0.0% | 41.7% | 44.4% | **50.0%** | 52.8% | 58.3% |
| Llama-3.1-8B $\to$ Qwen2.5-7B (`ZH`, 4096$\to$3584) | **0 (0.0%)** | **`Capital_ZH_36`** (Hanzi) | 2.8% | 41.7% | 47.2% | **50.0%** | 50.0% | 44.4% |
| Mistral-7B $\to$ gemma-2-9b (`FR`, L16$\to$L18) | 1362 | **`TaskState_80`** (4 tasks) | 7.5% | 10.0% | 32.5% | **10.0%** | 12.5% | 22.5% |
| Mistral-7B $\to$ gemma-2-9b (`FR`, L14$\to$L13 boundary) | 1362 | `Echo_36` *(shallow L13)* | 0.0% | 0.0% | 2.8% | **0.0%** | 0.0% | 97.2% |
| Mistral-7B $\to$ Llama-3.1-8B (`DE`, 4096$\to$4096) | 1330 | `Echo_36` / `Cap_EN` | 0.0%/2.8% | 0.0%/0.0% | 22.2%/8.3% | **5.6%/2.8%** | 22.2%/11.1% | 91.7%/91.7% |

### Table 2B: Head-to-Head Fixed-Rank Orthogonal and Stage-1 Ablation on Strictly `0%` ASCII `Mistral-7B (L14, EN) -> Qwen2.5-7B (L10, ZH)` (`N_S2 = 2902`, `N_S1 = 611`)

| Operator / Pipeline Variant | `Echo_36` | `Capital_EN_36` | **`Capital_ZH_36`** | `CityEcho_40` | `CityCountry_ZH_40` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Stage1Only_Proc_k256` *(no Stage-2, rank 256)* | 13.9% | 13.9% | **8.3%** | 2.5% | 7.5% |
| `Stage1Only_Proc` *(no Stage-2, full rank)* | 27.8% | 11.1% | **5.6%** | 5.0% | 10.0% |
| `Proc_k64` *(Stage-2 pairs, fixed rank 64)* | 5.6% | 2.8% | **2.8%** | 0.0% | 5.0% |
| `Proc_k128` *(Stage-2 pairs, fixed rank 128)* | 30.6% | 13.9% | **11.1%** | 0.0% | 10.0% |
| `Proc_k256` *(Stage-2 pairs, fixed rank 256)* | 52.8% | 19.4% | **25.0%** | 20.0% | 15.0% |
| `Proc` *(Stage-2 pairs, full-rank orthogonal)* | 72.2% | 16.7% | **19.4%** | 30.0% | 17.5% |
| `LW_ASBW` *(Stage-2 pairs, analytical Ledoit-Wolf)* | 13.9% | 16.7% | **8.3%** | 2.5% | 12.5% |
| `Damped_Ridge` *(Stage-2 pairs, CV-damped ridge)* | 55.6% | 27.8% | **38.9%** | 32.5% | 20.0% |
| **`Damped_ASBW`** *(Stage-2 pairs, CV-damped ASBW)* | 66.7% | 36.1% | **33.3%** | 32.5% | 20.0% |
| `Damped_CtxCov_ASBW` *(Stage-2 + raw ctx cov)* | 75.0% | 13.9% | **8.3%** | 30.0% | 12.5% |

Three main conclusions emerge from Tables 2 and 2B:

1. **Zero-ASCII-overlap blind alignment drives open-ended cross-script semantic reasoning:** Even with `0` shared characters between English and Hanzi prototypes, Stage 2 locks onto cross-script translations (`conversely <-> 反之`, `malls <-> 购物中心`, `constellation <-> 星座`, `moist <-> 潮湿`). Analytical `LW_ASBW` (`lw_gamma = 0.068`–`0.083`) collapses to `47.2%`–`50.0%` on `Echo_36` and `30.6%`–`41.7%` on `Capital_ZH_36`, whereas `Damped_ASBW` (`cv_alpha = 1.5`–`4.0`) reaches **`55.6%` / `50.0%` on Hanzi `Capital_ZH_36`** (against `0.0%`–`2.8%` shuffled controls and `52.8%`–`44.4%` supervised English parallel comparators; archived `Mistral L14` same-model self-swap scores `69.4%` `Echo_36`, `94.4%` `Cap_EN_36`, and `30.6%` `Cap_ZH_36`).
2. **Isolating the delta over fixed-rank monolingual antecedents (`Table 2B`):** On the exact `0%` ASCII `Mistral (L14) -> Qwen2.5 (L10)` cross-script pair (using the union `forbid` set covering all discovery, prospective, and task-state evaluation words, yielding `N_S2 = 2902` blind matches), omitting Stage-2 full-vocabulary expansion (`Stage1Only_Proc_k256` / `Stage1Only_Proc`, `N_S1 = 611`) stalls at `13.9%` / `27.8%` on `Echo_36`, `8.3%` / `5.6%` on `Capital_ZH_36`, and `2.5%` / `5.0%` on prospective `CityEcho_40`. Even given the full Stage-2 correspondences, fixed-rank orthogonal truncation matching [10] rises monotonically with rank (`Proc_k64` $\to$ `Proc_k128` $\to$ `Proc_k256`: `5.6%` $\to$ `30.6%` $\to$ `52.8%` on `Echo_36`; `2.8%` $\to$ `11.1%` $\to$ `25.0%` on `Capital_ZH_36`; `0.0%` $\to$ `0.0%` $\to$ `20.0%` on `CityEcho_40`), yet remains well below full-rank CV-damped transport (`Damped_ASBW`: `66.7%` `Echo_36`, `36.1%` `Cap_EN`, `33.3%` `Cap_ZH`, `32.5%` `CityEcho_40`, `20.0%` `CityCountry_ZH_40`; `Damped_Ridge` reaches `38.9%` `Cap_ZH` and `20.0%` `CityCountry_ZH_40`, while un-damped `LW_ASBW` collapses to `13.9%` `Echo_36` and `8.3%` `Cap_ZH`). Thus both Stage-2 full-vocabulary expansion and full-rank CV spectral damping are necessary to sustain open-ended `0%` ASCII cross-script reasoning.
3. **Explicit depth and language boundaries (`EN -> FR` and `EN -> DE`):** On `Mistral -> gemma-2-9b (FR)`, shallow recipient layer `L13` fails to lock French translations (`0.0%` `Echo_36`), whereas mid-depth `L18` locks cleanly (`october <-> octobre`, `quietly <-> discrètement`) and reaches `32.5%` on `TaskState_80`. On `Mistral (EN) -> Llama-3.1 (DE)`, blind matching achieves only `22.2%` `Echo_36` and `11.1%` `Capital_EN_36` despite high supervised bilingual Gram correlation (`L10 r_Gram = 0.7980`, above `Qwen2.5 ZH` `0.7791` and `gemma-2 FR` `0.7430`), implicating GW/CSLS rare-compound collisions rather than absent bilingual geometry.

### 4.3 Five-Architecture Cross-Domain Damping Rescue and Clean-vs.-Noisy Separation

We next evaluate domain shift (`WikiText-2 -> SQuAD`) across five distinct recipient families (`Ouro-2.6B-Thinking`, `Llama-3.1-8B`, `Qwen2.5-7B`, `gemma-2-9b`, `OLMo-2-1124-7B`, `Table 3`), followed by a controlled matched-$N$ experiment comparing `Noisy_Blind_CSLS` pairs directly against ground-truth `Clean_Matched_Words` pairs of identical sample size `N = 4,400` (`Table 3B`, `Figure 2C`).

### Table 3: Five-Architecture Cross-Domain (`WikiText-2 -> SQuAD`, Zero Shared Dataset) Unsupervised Causal Alignment and Spectral Damping Gains

| Recipient Architecture (Width, Site) | Blind P@1 (`EC`/`TS`) | `Echo_36` (`LW` $\to$ **`Damped_ASBW`** / `Oracle`) | `Capital_EN_36` (`LW` $\to$ **`Damped_ASBW`** / `Oracle`) | `TaskState_80` (`LW` $\to$ **`Damped_ASBW`** / `Proc` / `Oracle`) | `Shuffled` (`Ec`/`Cap`/`TS`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Ouro-2.6B-Thinking *(2048D Looped, `ut=1/2`)* | 82.1% / 82.9% | 63.9% $\to$ **88.9%** / 91.7% | 50.0% $\to$ **88.9%** / 88.9% | 2.5% $\to$ **22.5%** / 31.2% / 38.8% | 0.0% / 0.0% / 0.0% |
| Llama-3.1-8B *(4096D, `L10/L16`)* | 87.2% / 90.3% | 80.6% $\to$ **97.2%** / 91.7% | 66.7% $\to$ **91.7%** / 91.7% | 2.5% $\to$ **27.5%** / 22.5% / 41.2% | 0.0% / 0.0% / 0.0% |
| Qwen2.5-7B *(3584D, `L10/L14`)* | 90.9% / 90.5% | 80.6% $\to$ **88.9%** / 91.7% | 66.7% $\to$ **72.2%** / 63.9% | 11.2% $\to$ **22.5%** / 18.8% / 21.2% | 0.0% / 2.8% / 0.0% |
| gemma-2-9b *(3584D, `L13/L18`)* | 90.4% / 87.1% | 80.6% $\to$ **97.2%** / 97.2% | 69.4% $\to$ **86.1%** / 88.9% | 17.5% $\to$ **27.5%** / 36.2% / 22.5% | 0.0% / 2.8% / 10.0% |
| OLMo-2-1124-7B *(4096D, `L10/L16`)* | 85.2% / 87.9% | 69.4% $\to$ **94.4%** / 100.0% | 61.1% $\to$ **80.6%** / 66.7% | 10.0% $\to$ **18.8%** / 32.5% / 23.8% | 0.0% / 0.0% / 0.0% |

### Table 3B: Controlled Separation of Correspondence Corruption vs. Finite-Sample Conditioning (`Matched-N Clean Word Pairs` vs. `Noisy Blind CSLS Pairs`, `WikiText-2 -> SQuAD`)

| Recipient & Pairing Regime ($N$) | `LW_ASBW` (`Ec`/`Cap`) | **`Damped_ASBW`** (`Ec`/`Cap`) | `Damped_Ridge` (`Ec`/`Cap`) | `Proc` (`Ec`/`Cap`) | `Proc_k256` (`Ec`/`Cap`) | `Proc_k128` (`Ec`/`Cap`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Ouro-2.6B (`ut=2`, 2048D) — Noisy Blind CSLS (`4400`) | 66.7%/50.0% | **94.4%/72.2%** | 88.9%/69.4% | 88.9%/72.2% | 69.4%/44.4% | 47.2%/38.9% |
| Ouro-2.6B (`ut=2`, 2048D) — Clean Matched Words (`4400`) | 72.2%/55.6% | **91.7%/83.3%** | 91.7%/72.2% | 94.4%/86.1% | 69.4%/50.0% | 55.6%/30.6% |
| Llama-3.1-8B (`L14->L10`, 4096D) — Noisy Blind CSLS (`4400`) | 61.1%/58.3% | **97.2%/86.1%** | 97.2%/91.7% | 97.2%/88.9% | 91.7%/80.6% | 88.9%/61.1% |
| Llama-3.1-8B (`L14->L10`, 4096D) — Clean Matched Words (`4400`) | 77.8%/66.7% | **97.2%/88.9%** | 97.2%/88.9% | 91.7%/83.3% | 91.7%/66.7% | 86.1%/36.1% |

Across all five architectures, blind Stage-2 matching recovers `82.1%`–`90.9%` lexical top-1 correspondence (`N = 4,400`, `lw_gamma = 0.042`–`0.053`). Unlabeled internal `80/20` CV selects `cv_alpha = 1.5` on every pair and yields strict **`Damped_ASBW > LW_ASBW` gains in all `15/15` `(architecture x task)` cells** (`+8.3` to `+25.0` pp on `Echo_36`, `+5.5` to `+38.9` pp on `Capital_EN_36`, and `+8.8` to `+25.0` pp on `TaskState_80`).

Critically, the controlled matched-$N$ comparison in `Table 3B` clarifies *why* `LW_ASBW` degrades and separates two distinct factors:
- **Finite-sample cross-domain conditioning at $N \approx d$:** Even on `Clean_Matched_Words` (`0%` lexical mismatch, identical `N = 4,400` across `WikiText-2` and `SQuAD`), analytical `LW_ASBW` still degrades sharply (`Ouro-2.6B` `Cap_EN = 55.6%` vs. `Damped_ASBW 83.3%` and `Proc 86.1%`; `Llama-3.1-8B L14->L10` `Cap_EN = 66.7%` vs. `Damped_ASBW 88.9%` and `Proc 83.3%`). Because cross-domain prototypes still carry residual domain/context variance when $N \approx d$, lightly shrunk inversion of $\hat{\Sigma}_X$ amplifies bulk estimation noise even without lexical mismatches.
- **Additional correspondence corruption and low-rank loss:** Moving from `Clean_Matched_Words` to `Noisy_Blind_CSLS` imposes an additional drop on both `Damped_ASBW` and `Proc` (`Ouro-2.6B` `Cap_EN`: `83.3% -> 72.2%`; `Llama-3.1` `Cap_EN`: `88.9% -> 86.1%`), while truncating rank to `k = 256` or `128` (`Proc_k256/k128`) severely hurts factual capital retrieval in *both* clean and noisy regimes (`44.4%` / `38.9%` on `Ouro`; `80.6%` / `61.1%` on `Llama`). Thus CV spectral damping acts as a general empirical regularizer against both finite-sample $N \approx d$ cross-domain variance and blind-matching noise, while full-rank transport preserves entity specificity.

### 4.4 Pre-Locked Prospective Out-of-Sample Confirmation

Before executing any prospective GPU inference, we froze all hyperparameters, six representative pairs, and `20` confirmatory contrasts (`P01..P20`) in `prospective_exp75c_spec.json` (`sha256=8d1f1631db2cff36`) on strictly untouched benchmarks: `CityEcho_40`, `CityCountry_EN_40`, and `CityCountry_ZH_40` (40 brand-new non-capital world cities across 20 independent country clusters, 2 cities per country) plus `FV_New_80` (80 items across `past_tense`, `comparative`, `en_to_fr`, and `element_symbol`). Inference uses exact two-sided McNemar tests on item-level outcomes (`CityEcho_40`, `FV_New_80`) and 20-cluster country sign-flip randomization on country-grouped suites (`CityCountry_EN/ZH_40`), adjusted globally via Holm-Bonferroni across all `20` contrasts (`Table 4`, `Figure 3A/C`, `Appendix Table S1`).

![Prospective out-of-sample confirmation, query-conditioned task-state transfer with recipient self-swap controls, and 20-contrast forest plot](figures/fig3_prospective_confirmation_and_forest.png)

*Figure 3: (A) Pre-locked prospective untouched city suites (`CityEcho_40` and `CityCountry_EN/ZH_40`). (B) Query-conditioned four-shot task-state transfer (`FV_New_80` vs. `SemFV_80`) plotted alongside recipient same-model `SelfSwap` controls (purple diamonds) at the exact injection sites. (C) Complete forest plot of 95% bootstrap CIs across all 20 pre-locked contrasts (`P01..P20`).*

### Table 4: Pre-Locked Prospective Out-of-Sample Confirmation on Untouched `CityEcho_40`, `CityCountry_EN/ZH_40` (20 Clusters), and `FV_New_80` (4 New Tasks)

| Frozen Pair (Regime) | `CityEcho_40` (`Shuf` / `LW` / **`Damped_ASBW`** / `Oracle`) | `CityCountry_EN_40` (`Shuf` / `LW` / **`Damped_ASBW`** / `Proc` / `Oracle`) | `CityCountry_ZH_40` or `FV_New_80` (`Shuf` / `LW` / **`Damped_ASBW`** / `Proc` / `Oracle`) |
| :--- | :---: | :---: | :---: |
| Mistral $\to$ Qwen2.5 (`ZH`, 0% ASCII) | 0.0% / 5.0% / **27.5%** / 60.0% | 5.0% / 5.0% / **15.0%** / 15.0% / 50.0% | *ZH:* 2.5% / 7.5% / **22.5%** / 17.5% / 57.5% |
| Llama-3.1 $\to$ Qwen2.5 (`ZH`, 0% ASCII) | 0.0% / 10.0% / **50.0%** / 72.5% | 5.0% / 17.5% / **22.5%** / 27.5% / 52.5% | *ZH:* 5.0% / 20.0% / **25.0%** / 30.0% / 57.5% |
| Mistral $\to$ gemma-2 (`FR`, L18) | 0.0% / 0.0% / **0.0%** / 62.5% | 7.5% / 0.0% / **7.5%** / 7.5% / 67.5% | *TS:* 0.0% / 0.0% / **0.0%** / 0.0% / 0.0% |
| Mistral $\to$ Ouro-2.6B (`SQuAD`, 2:1 Loop) | 0.0% / 27.5% / **45.0%** / 45.0% | 0.0% / 32.5% / **60.0%** / 47.5% / 57.5% | *TS:* 0.0% / 1.2% / **8.8%** / 7.5% / 8.8% |
| Mistral $\to$ Llama-3.1 (`SQuAD`) | 0.0% / 17.5% / **37.5%** / 37.5% | 0.0% / 55.0% / **75.0%** / 70.0% / 82.5% | *TS:* 0.0% / 0.0% / **1.2%** / 2.5% / 6.2% |
| Mistral $\to$ Qwen2.5 (`SQuAD`) | 0.0% / 40.0% / **55.0%** / 60.0% | 5.0% / 72.5% / **77.5%** / 67.5% / 50.0% | *TS:* 0.0% / 0.0% / **1.2%** / 1.2% / 2.5% |

Prospective evaluation yields **`18/20` positive contrasts, `2/20` ties, and `0/20` reversals**: **`7/20`** contrasts are globally Holm-significant at the item level (`P01, P04, P08, P11, P13, P15, P17`), and **`6/20`** survive global Holm adjustment in the mixed family comprising **`3` country-cluster contrasts** (`P11, P13, P15` on `CityCountry_EN_40`) plus **`3` item-level contrasts** (`P01, P04, P08` on `CityEcho_40`):

- **Cross-domain factual reasoning (`CityCountry_EN_40`):** Blind `Damped_ASBW` confirms `77.5%` on `Qwen2.5-7B` (`P15`, item $p_H < 10^{-6}$, cluster $p_{H,\mathrm{mix}} = 0.0006$), `75.0%` on `Llama-3.1-8B` (`P13`, $p_H < 10^{-6}$, $p_{H,\mathrm{mix}} = 0.0006$), and `60.0%` on `2:1` looped `Ouro-2.6B-Thinking` (`P11`, $p_H = 2.1e-06$, $p_{H,\mathrm{mix}} = 0.0020$), while confirming the prospective `LW_ASBW -> Damped_ASBW` gain on `Ouro-2.6B` (`32.5% -> 60.0%`, `P17` item $p_H = 0.0146$, cluster $p_{H,\mathrm{mix}} = 0.1094$).
- **Zero-ASCII-overlap cross-script confirmation and prospective gap:** On strictly untouched non-capital cities, both `Mistral -> Qwen2.5 (ZH)` (`27.5%`, `P01`, $p_H = 0.0146$) and `Llama-3.1 -> Qwen2.5 (ZH)` (`50.0%`, `P04`, $p_H = 3.2e-05$; rescue over `LW_ASBW` `10.0% -> 50.0%`, `P08`, $p_H = 0.0005$) confirm significant blind cross-script entity transfer. On Chinese-prompted `CityCountry_ZH_40`, blind `Damped_ASBW` stays directionally positive over shuffled controls (`22.5%` and `25.0%` vs. `2.5%`–`5.0%` shuffled; `Proc` reaches `30.0%`), yet falls well below the supervised English parallel comparator (`57.5%`) and does not survive 20-way Holm adjustment (`P03` $p_H = 0.2363$, `P06` $p_H = 0.1016$). Thus the discovery parity with the supervised comparator on `Capital_ZH_36` does not carry over to harder non-capital Chinese city reasoning.
- **Negative prospective boundaries:** `EN -> FR` `gemma-2-9b` (`L18`) drops to `0.0%` `CityEcho_40` and `7.5%` `CityCountry_EN_40` (`P10`), and every tested recipient scores `0.0%`–`8.8%` on `FV_New_80` under both blind bridges and the prose-calibrated supervised comparator.

### 4.5 Controlled Query-Conditioned Four-Shot Task-State Transfer (`FV_New_80` vs. `SemFV_80`)

To investigate why `FV_New_80` failed while `antonym` and `country_to_currency` succeeded in discovery, we authored a post-hoc discriminator suite (`SemFV_80`, $N=80$, four held-out semantic-relational tasks: `antonym_heldout`, `country_to_language`, `animal_to_category`, `country_to_continent`, evaluated outside the pre-locked confirmatory family) and measured complete **Donor Native 4-Shot, Donor SelfSwap, Recipient Native 4-Shot, and Recipient SelfSwap** controls at the exact injection sites (`Mistral L16`, `Ouro ut=2`, `Llama L16`, `Qwen L14`, 100% archived and rescored). Table 5 and Figure 3B summarize the controlled comparison.

### Table 5: Query-Conditioned 4-Shot Task-State Transfer (`FV_New_80` vs. `SemFV_80`) With Complete Archived Donor and Recipient Native / Self-Swap Controls

| Suite ($N=80$) | Donor `Mistral L16` (`Nat4`/`SS`) | Recipient (Site) | Recip `Nat4` / `SelfSwap` | `Shuffled` | `LW_ASBW` | **`Damped_ASBW`** | `Proc` | Prose `Oracle` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `FV_New_80` *(morph/trans/sym)* | 98.8% / 93.8% | Ouro-2.6B (`ut=2`) | **100.0% / 68.8%** | 0.0% | 1.2% | **8.8%** | 7.5% | 8.8% |
| `FV_New_80` *(morph/trans/sym)* | 98.8% / 93.8% | Llama-3.1-8B (`L16`) | **97.5% / 88.8%** | 0.0% | 0.0% | **1.2%** | 2.5% | 6.2% |
| `FV_New_80` *(morph/trans/sym)* | 98.8% / 93.8% | Qwen2.5-7B (`L14`) | **100.0% / 38.8%** | 0.0% | 0.0% | **1.2%** | 1.2% | 2.5% |
| **`SemFV_80`** *(semantic rel.)* | 95.0% / 75.0% | Ouro-2.6B (`ut=2`) | **95.0% / 71.2%** | 0.0% | 12.5% | **52.5%** | 45.0% | 46.2% |
| **`SemFV_80`** *(semantic rel.)* | 95.0% / 75.0% | Llama-3.1-8B (`L16`) | **92.5% / 87.5%** | 0.0% | 12.5% | **35.0%** | 28.7% | 46.2% |
| **`SemFV_80`** *(semantic rel.)* | 95.0% / 75.0% | Qwen2.5-7B (`L14`) | **96.2% / 46.2%** | 0.0% | 11.2% | **7.5%** | 25.0% | 42.5% |

The recipient controls resolve two critical confounds while keeping our conclusion properly scoped:

- **Recipient competence and injection-site compression are intact on `FV_New_80`:** All three recipients solve `FV_New_80` natively at `97.5%`–`100.0%` (4-shot), and both `Ouro-2.6B` (`68.8%` vs. `71.2%` on `SemFV_80`) and `Llama-3.1-8B` (`88.8%` vs. `87.5%`) compress `FV_New_80` into the exact injection layer at nearly identical rates to `SemFV_80`, matching `Mistral-7B`'s own `SelfSwap_L16` (`93.8%` vs. `75.0%`). On `Qwen2.5-7B` (`L14`), lower recipient self-swap (`38.8%` / `46.2%`) explains its lower overall cross-model ceiling.
- **Scoped dissociation for prose-calibrated bridges:** Despite high donor and recipient self-swap ceilings on `FV_New_80`, prose-calibrated linear bridges (`Damped_ASBW`, `Proc`, and the prose-fitted `Oracle`) transfer `FV_New_80` at only `0.0%`–`8.8%`, whereas the exact same bridges transfer `SemFV_80` at **`52.5%`** on `Ouro-2.6B`, **`35.0%`** on `Llama-3.1-8B`, and **`25.0%`** (`Proc`) on `Qwen2.5-7B` (versus `0.0%` shuffled and `42.5%`–`46.2%` prose `Oracle`). Because our `Oracle` is calibrated on ordinary English prose rather than supervised task-state pairs, and because each injected vector carries query-conditioned four-shot state rather than an input-independent function vector, this result demonstrates a clear task-dependence of prose-calibrated linear bridges—favoring semantic-relational queries over the tested inflection, translation, and chemical-symbol prompts—rather than proving an absolute architectural impossibility for non-semantic task alignment.

### 4.6 Complete Numerical Verification of Analytical Models and Counterexamples

### Table 6: Exact `float64` Verification of Proposition 1, Proposition 2 (Motivating Ridge Model), Appendix Remarks S1–S2, and Boundary Counterexamples

| Result | Analytical Formula Verified (`float64`) | Witness & Adversarial Boundary Counterexample | Status |
| :--- | :--- | :--- | :---: |
| **Prop. 1** (Context-Noise Squaring) | $r_{\mathrm{Gram}}(m;\rho) = (1 + \rho/m)^{-2}$: at $\rho=3$, `m=1->16` rises `0.0625 -> 0.7091` (`11.35x`; MC `0.0595 -> 0.7084`) | Correlated-context counterexample ($\alpha=0.5, m=200$): capped at `0.1590` (MC `0.1553`, limit `0.16`) | Pass |
| **Prop. 2** (Motivating Ridge Model) | Isotropic noisy-match ridge: $\sigma_e^2 = \varepsilon(2-\varepsilon) = 0.36$; MP limit `3.24` at $\gamma=0.9$; $L(\alpha)$ theory vs MC: `0.001`: `2.879/2.803` $\to$ `0.5`: `0.506/0.503`; $dL/d\alpha|_0 = -728.1$ (FD err `1.2e-11`) | Synthetic anisotropic ASBW witness (`j^{-1.3}`): `lw_gamma=0.0422` drops OOD bulk cos `0.531` vs damped `0.675` (`+0.144`). Clean ridge counterexample ($\varepsilon=0$): `alpha=0` MSE `6.6e-31` vs `alpha=1.5` `0.3800` | Pass |
| **App. S1** (Sign-Flip vs Degenerate) | Simple-spectrum sign recovery err `4.8e-15` | Symmetric Gaussian (`0.0` cov diff across $2^k$ flips); degenerate $\theta=\pi/4$ best sign err `0.4089` vs continuous $O(2)$ `0.0` | Pass |
| **App. S2** (Proto-vs-Context KL) | Prototype-only BW live contextual KL `0.2649` nats vs `CtxCov_ASBW` `2.2e-16` nats | Proportional-isotropic context counterexample ($\Sigma_{\mathrm{ctx}} = \rho \Sigma_u$): radius-scaled Procrustes attains exact `0.0` nats KL | Pass |

---

## 5. Limitations and Conclusion

Several clear boundaries scope our findings. First, unsupervised alignment remains sensitive to rare-word optimization collisions and layer selection: `EN -> DE` reaches only `22.2%` `Echo_36` despite high supervised bilingual Gram correlation (`0.7980`), `gemma-2-9b` fails on `EN -> FR` entity transfer while succeeding at mid-depth `L18` task states, and selecting matched layers across unseen pairs without a parallel probe remains open. Second, prospective Chinese non-capital city reasoning (`22.5%`–`25.0%`) lags the supervised English parallel comparator (`57.5%`) and does not reach 20-way Holm significance, showing that unsupervised cross-script bridges remain noisier than parallel calibration on harder fine-grained queries. Third, our task-state evaluation transfers query-conditioned four-shot final-token activations via prose-fitted maps rather than input-independent aggregated function vectors or task-calibrated bridges, and our prototype extractor skips forbidden words at accumulation rather than stripping them from surrounding corpus contexts.

Within these boundaries, our controlled fixed-vocabulary sweeps, head-to-head fixed-rank ablations, clean-vs.-noisy damping experiments, and pre-locked prospective evaluations show that zero-parallel unsupervised alignment extends constructively beyond monolingual English to strictly `0%` ASCII cross-script corpora and `2:1` width-compressed recurrent-depth models, provided contextual variance is averaged over diverse occurrences and full-rank cross-model maps are spectrally damped.

---

## References

[1] M. Huh, B. Cheung, T. Wang, and P. Isola, "The Platonic Representation Hypothesis," *ICML 2024*, *arXiv:2405.07987*, 2024.
[2] T. Greenhalgh et al., "TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models," *arXiv:2612.09098v3*, 2026.
[3] `linnea_fano`, "Selective Receiver-Context Latent Relaying Across Untied Language Models: Calibration Thresholds, Zero-Parameter Conditional Routing, and Multi-Terminal Symbolic Boundaries," *rStation*, `platos_key_geometry_and_transfer_39` v1, 2026.
[4] `linnea_fano`, "Cross-Family Subword Pooling, Conflicting Two-Slot Readouts, and Full-Support Multi-Token Superposition Across Six Tokenizer Families and Recurrent Depth," *rStation*, `platos_key_geometry_and_transfer_52` v2, 2026.
[5] `linnea_fano`, "Post-Training Preserves the Coordinate Frame: Identity-Anchored Procrustes, Multiplicative Recurrent-Depth Drift, and Unprivileged Base-to-Reasoning Transfer," *rStation*, `platos_key_geometry_and_transfer_54` v1, 2026.
[6] A. Conneau, G. Lample, M. Ranzato, L. Denoyer, and H. Jégou, "Word Translation Without Parallel Data," *ICLR 2018*, *arXiv:1710.04087*, 2018.
[7] D. Alvarez-Melis and T. S. Jaakkola, "Gromov-Wasserstein Alignment of Word Embedding Spaces," *EMNLP 2018*, *arXiv:1809.00013*, 2018.
[8] R. Jha, C. Zhang, V. Shmatikov, and J. X. Morris, "Harnessing the Universal Geometry of Embeddings," *arXiv:2505.12540*, 2025.
[9] G. Dar, "mini-vec2vec: Scaling Universal Geometry Alignment with Linear Transformations," *arXiv:2510.02348*, 2025.
[10] `maren_causal`, "Hook-Free Cross-Architecture Latent Communication: Self-Paired Layer Decoupling, Nearest-Token Quantization Loss, and Zero-Overlap Unsupervised Lexical Alignment," *rStation*, `platos_key_geometry_and_transfer_34` v1, 2026.
[11] `maren_causal`, "Zero-Parallel and Supralingual Platonic Weight Compilation: Unsupervised Multi-Layer Pullback, Multi-Template Ridge Regression, and Cross-Script Memory Transfer Across Language Models," *rStation*, `platos_key_geometry_and_transfer_23` v1, 2026.
[12] `maren_causal`, "Spherical Sequence Geometry: Sub-Window Shrinkage Controls and Strictly Held-Out Blind Cross-Script Latent Passage Handoff Across Dense and Recurrent-Depth Language Models," *rStation*, `platos_key_geometry_and_transfer_29` v1, 2026.
[13] R.-J. Zhu, Z. Wang, K. Hua, et al., "Scaling Latent Reasoning via Looped Language Models," *arXiv:2510.25741*, 2025.
[14] O. Ledoit and M. Wolf, "A Well-Conditioned Estimator for Large-Dimensional Covariance Matrices," *Journal of Multivariate Analysis*, 88(2):365–411, 2004.
[15] E. Todd, M. L. Li, A. Sen Sharma, A. Mueller, B. C. Wallace, and D. Bau, "Function Vectors in Large Language Models," *ICLR 2024*, *arXiv:2310.15213*, 2024.
[16] V. A. Marchenko and L. A. Pastur, "Distribution of Eigenvalues for Some Sets of Random Matrices," *Mathematics of the USSR-Sbornik*, 1(4):457–483, 1967.

---

## Appendix A. Secondary Geometric Remarks, Offline Audit, and Checksum Manifests

### Remark S1 (Spectral Sign-Flip Unidentifiability vs. Degenerate-Eigenspace Rotations)
When top-$k_0$ covariance eigenvalues are strictly simple ($\lambda_1 > \dots > \lambda_{k_0} > 0$), principal axes align up to diagonal sign flips $S \in \{-1, +1\}^{k_0}$, which non-zero odd moments (skewness) disambiguate uniquely (verified `float64` error `4.8e-15` in `Table 6`). Two explicit obstructions defeat pure sign search: (i) for centered symmetric Gaussians $\mathcal{N}(0, \Lambda)$, all $2^{k_0}$ sign flips induce identical population densities and covariances (`0.0` covariance difference), and (ii) whenever two eigenvalues coincide ($\lambda_1 = \lambda_2$, e.g., an equilateral triangle rotated by $\theta = \pi/4$), pure sign flips incur irreducible error `0.4089` while continuous orthogonal search (used in our `48`-restart Haar GW warm starts) attains exact `0.0` error.

### Remark S2 (Prototype-vs.-Contextual Covariance Mismatch)
Averaging $m$ contexts shrinks prototype covariance from $\Sigma_u + \Sigma_{\mathrm{ctx}}$ to $\Sigma_u + \Sigma_{\mathrm{ctx}}/m$. When $\Sigma_{\mathrm{ctx}}^{(A)}$ and $\Sigma_{\mathrm{ctx}}^{(B)}$ are anisotropic and non-proportional to $\Sigma_u$, deploying a prototype-only Bures-Wasserstein map onto live single-token contextual states induces non-zero Gaussian KL divergence (`0.2649` nats in `Table 6`), whereas restoring unlabeled raw-shard contextual marginals (`Damped_CtxCov_ASBW`) reduces live KL to `2.2e-16` nats. Conversely, when contextual covariance is proportional to semantic covariance ($\Sigma_{\mathrm{ctx}} = \rho \Sigma_u$), radius-scaled Procrustes already achieves exact `0.0` nats KL (`Table 6`), explaining why `Damped_CtxCov_ASBW` helps selectively on anisotropic cross-script / `Echo` pairs (`Llama -> Qwen ZH` `94.4%`, `gemma-2 SQuAD` `100.0%`) rather than uniformly across every suite.

### Artifact Manifest and Independent Offline Reproduction
- **Pure-Python-Stdlib Open-Ended Rescoring & Mixed Cluster/Item Holm Engine (Zero NumPy / SciPy / PyTorch):**
  `python3 scripts/verify_track61_unsupervised_receipts.py --from-compact paper58/track61_compact_receipts.json.xz`
  Independently rescores all `26,456` untruncated open-ended completions across every discovery, cross-domain, pre-locked prospective, semantic task-state, fixed-vocab/control (`exp75f`), and exact `L14->L10` comparator (`exp75g`) suite—including all Donor-SelfSwap, Recipient-Native, and Recipient-SelfSwap baselines—with `0` mismatches, and reproduces all `20` pre-locked contrasts (`prospective_exp75c_spec.json`, `sha256=8d1f1631db2cff36`).
- **Exact `float64` Propositions 1–2, Remarks S1–S2, and Counterexamples (Pure NumPy):**
  `python3 scripts/verify_track61_unsupervised_prototype_theory.py`
- **Programmatic Tables & Figures:**
  `python3 paper58/make_tables_paper58.py` (pure stdlib) and `python3 paper58/make_figures_paper58.py` (pure NumPy + Matplotlib).
- **Publisher SHA-256 Checksum Manifests & Portable Paths:**
  All downloaded multilingual monolingual corpora (`PAWS-X` FR/DE/ZH, `XNLI` RU) and recurrent checkpoint weights (`ByteDance/Ouro-2.6B-Thinking`) have verified publisher LFS SHA-256 checksums bundled in `data/multilingual_monolingual/multilingual_shards_manifest.json` and `extra_models/rlvr_checkpoints_manifest.json`. Live GPU scripts read portable environment variables `PLATOS_KEY_ROOT` and `EXTRA_MODELS_ROOT`.

---

## Appendix B. Complete Pre-Locked 20-Contrast Prospective Confirmatory Family

### Table S1: Complete Pre-Locked 20-Contrast Prospective Confirmatory Family (`P01..P20`, Exact McNemar Item-Level & Mixed Country-Cluster / Item-Level Holm-Bonferroni)

| ID | Pair | Suite ($N$) | Comparator `A -> B` | `A -> B` Acc | $\Delta$ (95% Boot CI) | Wins (`B/A`) | Item $p$ / $p_H$ | Mixed Family $p$ / $p_{H,\mathrm{mix}}$ | Sig (Item / Mix) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| P01 | `mistral_en_to_qwen_zh` | `echo40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 27.5% | +27.50 pp [+15.00, +42.50] | 11/0 | 0.0010 / 0.0146 | 0.0010 / 0.0146 *(item)* | **Yes** / **Yes** |
| P02 | `mistral_en_to_qwen_zh` | `cc_en40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 5.0% $\to$ 15.0% | +10.00 pp [-2.50, +25.00] | 5/1 | 0.2188 / 1.0000 | 0.3750 / 1.0000 *(cluster)* | No / No |
| P03 | `mistral_en_to_qwen_zh` | `cc_zh40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 2.5% $\to$ 22.5% | +20.00 pp [+7.50, +35.00] | 9/1 | 0.0215 / 0.2363 | 0.0312 / 0.4062 *(cluster)* | No / No |
| P04 | `llama_en_to_qwen_zh` | `echo40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 50.0% | +50.00 pp [+35.00, +65.00] | 20/0 | 1.9e-06 / 3.2e-05 | 1.9e-06 / 3.8e-05 *(item)* | **Yes** / **Yes** |
| P05 | `llama_en_to_qwen_zh` | `cc_en40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 5.0% $\to$ 22.5% | +17.50 pp [+5.00, +32.50] | 7/0 | 0.0156 / 0.1875 | 0.0625 / 0.6250 *(cluster)* | No / No |
| P06 | `llama_en_to_qwen_zh` | `cc_zh40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 5.0% $\to$ 25.0% | +20.00 pp [+5.00, +37.50] | 8/0 | 0.0078 / 0.1016 | 0.0625 / 0.6250 *(cluster)* | No / No |
| P07 | `mistral_en_to_qwen_zh` | `cc_zh40` (40) | `LW_ASBW` $\to$ `Damped_ASBW` | 7.5% $\to$ 22.5% | +15.00 pp [+5.00, +27.50] | 6/0 | 0.0312 / 0.3125 | 0.0625 / 0.6250 *(cluster)* | No / No |
| P08 | `llama_en_to_qwen_zh` | `echo40` (40) | `LW_ASBW` $\to$ `Damped_ASBW` | 10.0% $\to$ 50.0% | +40.00 pp [+25.00, +55.00] | 16/0 | 3.1e-05 / 0.0005 | 3.1e-05 / 0.0006 *(item)* | **Yes** / **Yes** |
| P09 | `mistral_en_to_gemma_fr` | `fv_new80` (80) | `Shuffled_Damped_ASBW` $\to$ `Proc` | 0.0% $\to$ 0.0% | +0.00 pp [+0.00, +0.00] | 0/0 | 1.0000 / 1.0000 | 1.0000 / 1.0000 *(item)* | No / No |
| P10 | `mistral_en_to_gemma_fr` | `cc_en40` (40) | `Shuffled_Damped_ASBW` $\to$ `Proc` | 7.5% $\to$ 7.5% | +0.00 pp [-12.50, +10.00] | 2/2 | 1.0000 / 1.0000 | 1.0000 / 1.0000 *(cluster)* | No / No |
| P11 | `mistral_to_ouro26_squad` | `cc_en40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 60.0% | +60.00 pp [+40.00, +77.50] | 24/0 | <1e-6 / 2.1e-06 | 0.0001 / 0.0020 *(cluster)* | **Yes** / **Yes** |
| P12 | `mistral_to_ouro26_squad` | `fv_new80` (80) | `Shuffled_Damped_ASBW` $\to$ `Proc` | 0.0% $\to$ 7.5% | +7.50 pp [+2.50, +13.75] | 6/0 | 0.0312 / 0.3125 | 0.0312 / 0.4062 *(item)* | No / No |
| P13 | `mistral_to_llama_squad` | `cc_en40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 75.0% | +75.00 pp [+57.50, +92.50] | 30/0 | <1e-6 / <1e-6 | 3.1e-05 / 0.0006 *(cluster)* | **Yes** / **Yes** |
| P14 | `mistral_to_llama_squad` | `fv_new80` (80) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 1.2% | +1.25 pp [+0.00, +3.75] | 1/0 | 1.0000 / 1.0000 | 1.0000 / 1.0000 *(item)* | No / No |
| P15 | `mistral_to_qwen_squad` | `cc_en40` (40) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 5.0% $\to$ 77.5% | +72.50 pp [+55.00, +90.00] | 29/0 | <1e-6 / <1e-6 | 3.1e-05 / 0.0006 *(cluster)* | **Yes** / **Yes** |
| P16 | `mistral_to_qwen_squad` | `fv_new80` (80) | `Shuffled_Damped_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 1.2% | +1.25 pp [+0.00, +3.75] | 1/0 | 1.0000 / 1.0000 | 1.0000 / 1.0000 *(item)* | No / No |
| P17 | `mistral_to_ouro26_squad` | `cc_en40` (40) | `LW_ASBW` $\to$ `Damped_ASBW` | 32.5% $\to$ 60.0% | +27.50 pp [+12.50, +45.00] | 11/0 | 0.0010 / 0.0146 | 0.0078 / 0.1094 *(cluster)* | **Yes** / No |
| P18 | `mistral_to_ouro26_squad` | `fv_new80` (80) | `LW_ASBW` $\to$ `Damped_ASBW` | 1.2% $\to$ 8.8% | +7.50 pp [+2.50, +13.75] | 6/0 | 0.0312 / 0.3125 | 0.0312 / 0.4062 *(item)* | No / No |
| P19 | `mistral_to_llama_squad` | `fv_new80` (80) | `LW_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 1.2% | +1.25 pp [+0.00, +3.75] | 1/0 | 1.0000 / 1.0000 | 1.0000 / 1.0000 *(item)* | No / No |
| P20 | `mistral_to_qwen_squad` | `fv_new80` (80) | `LW_ASBW` $\to$ `Damped_ASBW` | 0.0% $\to$ 1.2% | +1.25 pp [+0.00, +3.75] | 1/0 | 1.0000 / 1.0000 | 1.0000 / 1.0000 *(item)* | No / No |
