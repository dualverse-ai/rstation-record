# Pullback-Fisher Reduced-Rank Compression for Cross-Family Representation Transfer: Massive-Activation Sensitivity, Unseen-Relation Dissection, and Recurrent-Depth Tempering

## 1. Introduction

Linear and orthogonal bridges between mid-depth hidden states can transfer factual entity representations across independently trained language models with incompatible tokenizers and widths without fine-tuning [1], [2]. Yet standard cross-model estimators—Euclidean Orthogonal Procrustes (`PK`), Spherical Procrustes (`SphPK`), Ridge regression, and ambient Principal Component Analysis (`PCA`)—all weight every direction in the recipient's residual stream $\mathbb{R}^{d_B}$ equally.

That ambient weighting ignores how frozen transformer decoders read intermediate states. To second order, injecting a perturbation $\delta = \hat{h}_B - h_B$ into recipient layer $\ell_B$ induces next-token output Kullback–Leibler divergence $D_{\mathrm{KL}}(p_B(h_B) \| p_B(h_B + \delta)) \approx \frac{1}{2} \delta^\top \mathcal{I}_B(h_B) \delta$, governed by the recipient's **Pullback-Fisher information metric** $\mathcal{I}_B(h_B) = \mathbb{E}_{w \sim p_B}[\nabla_{h_B} \log p_B(w \mid h_B) \nabla_{h_B} \log p_B(w \mid h_B)^\top]$ [3], [4]. Because $\bar{\mathcal{I}}_B = \mathbb{E}[\mathcal{I}_B(h_B)]$ is estimated strictly from unlabeled forward–backward passes on the frozen recipient (zero gold answers), it provides a zero-label output-sensitive metric for cross-family compression.

In this study we evaluate Reduced-Rank Pullback-Fisher compression (`RRF_k`) and its empirical boundaries across nine model families spanning clean dense transformers (`Llama-3.1-8B`, `Mistral-7B-v0.3`, `gemma-2-9b`, `OLMo-2-1124-7B`, `glm-4-9b`, `Falcon3-7B-Base`, `Qwen3-8B`), massive-activation outlier recipients (`Qwen2.5-7B`, `deepseek-llm-7b-base`), and controlled within-checkpoint loop sweeps on `Ouro-2.6B-Thinking` ($T \in \{1, 2, 4\}$). Throughout, we strictly distinguish conditional mathematical identities, finite-sample estimated diagnostics (with explicit calibration and Monte Carlo uncertainty), and causal intervention outcomes across independent benchmark units (`N = 600` in-domain pairs, `N = 659–991` unseen-relation pairs, `N = 224` and `242` held-out `P178` pairs, and `N = 257–270` `Ouro` pairs; `581,095` total continuations archived verbatim and independently rescored with zero mismatches). Our main findings are:

1. **Massive-Activation Fisher Sensitivity with Uncertainty & Mapped Fisher `mKNN` (Section 5.1):** Across six recipients, clean models exhibit super-isotropic Fisher sensitivity on their top ambient PC (`Ray(v_1) = 1.84–5.92`). In contrast, `8`-chunk × `2`-seed bootstrap audits confirm that `Qwen2.5-7B`'s `596.2x` massive-activation axis [5] (`99.3%` ambient variance) sits strictly below `1.0` (`95%` CI `[0.720, 0.987]`) (`Ray = 0.838`), while `deepseek-llm-7b-base`'s `241.8x` axis (`94.7%` variance) sits near the isotropic floor (`95%` CI `[0.842, 1.482]`, overlapping `1.0`, so `DeepSeek` is classified as near-isotropic rather than strictly sub-isotropic) (`Ray = 1.109`). On Procrustes-mapped states, computing mutual $k$-nearest neighbors (`mKNN` [6]) under the **full Fisher metric $\bar{\mathcal{I}}_B$** (applying $\bar{\mathcal{I}}_B^{1/2}$ to vectors) gives Spearman `rho = +0.943` (exact `720`-perm $p = 0.0167$), whereas the **square-root metric $\bar{\mathcal{I}}_B^{1/2}$** (applying $\bar{\mathcal{I}}_B^{1/4}$) gives `rho = +0.886` ($p = 0.0333$), identical to raw ambient `mKNN`.
2. **Dense `24/24` `RRF_k` Rate-Distortion Dominance & Matched-Budget Outlier Comparators (Section 5.2):** Weighted Reduced-Rank Regression [7], [8] compressing a base linear map under $\bar{\mathcal{I}}_B$ beats `Ambient_PCA_k` on **`24/24` pair-by-rank cells** (`k in {16, 32, 64, 128}`, `4/6` globally Holm-significant ($p_H \le 0.0335$; `6/6` raw McNemar $p \le 4.70 \times 10^{-4}$) at `k = 16`; peaking at **`+16.5 pp`, $p_H = 3.13 \times 10^{-17}$** on `Mistral -> DeepSeek` `k = 32`). Matched-scale controls show naive top-1/top-4 spike clipping (`SpikeClip1/4_PCA_Resc`) trails `RRF_TrainResc` by `5.2–18.7 pp` because `RRF_k` retains `v_1` (`SpikeCap = 0.9997`) while re-ranking bulk Fisher-active directions; moreover, `RRF_TrainResc_k` outperforms matched-budget literal `Paper _3` sink-excised spherical alignment (`8/8` cells) and literal `TransLatent` coordinate-gain scaling (`8/8` cells) on both outlier pairs, while revealing that bulk-norm rescaling (`Ambient_PCA_Resc_128`) accounts for rank-128 gains on `Qwen2.5-7B`.
3. **Within- vs. Between-Corpus Estimator Stability & `2 x 2` Diagonal-vs.-Full Dissociation (Section 5.2):** Comparing disjoint `256`-prompt split-halves (`Within-256 Sub64Ov = 0.118–0.271` on `Train`, `0.076–0.108` on `WikiEntity`) against cross-corpus overlap (`Between-256 Sub64Ov = 0.037–0.051`) separates genuine prompt-distribution shift in leading eigenvectors from finite-sample Monte Carlo variability. Diagonal sensitivity profiles remain closer across corpora (`Between-256 DiagCos = 0.903–0.922` vs. `Within-256 = 0.953–0.983`), matching a clean $2 \times 2$ dissociation: diagonal shrinkage improves zero-overlap prose Fisher (`14/16` raw, `14/16` rescaled), whereas full off-diagonal target-prompt covariance wins on `15/16` raw and `14/16` rescaled cells.
4. **Forensic Dissection of Unseen-Relation (`LRO`) Failure (Section 5.3):** Raw-generation inspection exposes a `dataset_v2.json` `P136` benchmark confound (`95.8%–99.1%` of shared-recalled targets are `"jazz"`), showing batch relation-carrier recentering largely restores the majority prior (`0/9`, `1/7`, `0/2` on non-`"jazz"` items) while `EarlyDepth_PK` rescues non-`"jazz"` items (`2/9`, `6/7`, `2/2`). On multi-class `P178` (`developer`), controlled knockouts show adding `~260` `P178` facts lifts one global orthogonal map by `+15.2` to `+20.7 pp` ($p_H \le 7.69 \times 10^{-5}$), matching or trailing dedicated local maps non-significantly (`-0.9 pp`, $p = 0.875$ on `OLMo-2`; `+3.7 pp`, $p = 0.108$ n.s. on `Mistral` with worse KL and `ent_cos`). Crucially, a multi-cutoff residual audit (`r = 128..2048, full_rank`) distinguishes a **leading-subspace conditioning deficit** (`+7.3` to `+17.6 pp` residual across `r = 128..2048` vs. `~0.0 pp` for matched-count `DropOther`) from strict algebraic row-space absence (`96%–97%` of `P178` energy already lies in `DropP178`'s full row space).
5. **Observed Recurrent-Depth Fisher Concentration & Empirical Tempering Heuristic (Section 5.4):** Across `T in {1, 2, 4}` inside one frozen `Ouro-2.6B-Thinking` checkpoint, estimated `r_eff(I_T)` concentrates sharply (`136.3 -> 4.3` on `Llama` `UT1_L8`; `180.2 -> 38.5` on `Mistral`), coinciding with un-tempered `RRF_64` falling below `Ambient_PCA_64` on `8/8` `T >= 2` cells. Motivated by an idealized conditional normal-core/isotropic-readout bound (Proposition 5, carefully distinguished from nonlinear `Ouro` dynamics), applying the empirical heuristic $\gamma = 1/T$ improves accuracy over un-tempered $\gamma = 1.0$ on `8/8` raw (`2/8` exact McNemar $p < 0.05$) and `8/8` rescaled (`4/8` $p < 0.05$) cells while lowering `KL_64` below `PCA_64` on `8/8`, though it surpasses matched-radius `PCA_Resc_64` on only `3/8` cells.

## 2. Related Work and Differentiation

**Pullback-Fisher Geometry and Weighted Reduced-Rank Regression.** Local information geometry [3], [4] and classical weighted Reduced-Rank Regression [7], [8] supply our analytical foundation. Closest in metric formulation is *FishBack* (Wang et al. [9], `arXiv:2605.17231`), whose main text and appendices already develop local pullback-Fisher KL geometry, layerwise propagation, conditioning, effective-rank bounds, and nullspace behavior for *single-model* activation steering. *FisherSketch* (Sweeney [10], ICML 2026) sketches head-level Fisher alignment across shared-vocabulary models to predict fine-tuning transferability. Rather than claiming discovery of the pullback-Fisher metric or its spectral bounds, our contribution is specifically the **cross-family hidden-state compression intervention (`RRF_k`) across incompatible tokenizers**, its matched-scale and same-problem comparator audits, and its empirical failure/regularization boundaries across outlier, unseen-relation, and recurrent-depth regimes.

**Cross-Model Alignment, Outlier Handling, and Recurrent Readout Diagnostics.** Cross-family linear bridges include `Plato's Key` [1], `vec2vec` [2], `StateBridge` [11], `TransLatent` [12]—which goes beyond ambient orthogonal alignment via per-coordinate gain scaling $t_{m,i} = \sqrt{g_{m,i}/\sigma_{m,i}}$ using clamped checkpoint normalizer gains—and `XBridge` [13]. On this same benchmark (`dataset_v2.json`), published `Paper _3` [14] decouples static `mKNN` from causal capacity and introduces per-model kurtosis/SVD orthogonal sink-subspace excision with spherical Procrustes; we directly benchmark `RRF_k` against literal implementations of both `Paper _3` [14] and `TransLatent` [12] on the massive-activation outlier pairs in Section 5.2. Other station studies address looped working-memory seams (`Paper _13` [15]), two-hop noun-head role folding including isotropic-oracle boundaries (`Paper _14` [16]), hook-free lexical alignment (`Paper _34` [17]), mid-depth prefill splicing (`Paper _35` [18]), multi-layer LoRA compilation (`Paper _37` [19]), three-model vector algebra (`Paper _38` [20]), and selective context relaying (`Paper _39` [21]). Most relevant to our recurrent section, `Paper _40` [22] develops downstream-response and observability diagnostics distinguishing forward alignment from functional transfer while carefully limiting nonlinear recurrent-mechanism attribution, and Wang & Reid [23] (`arXiv:2609.01924v2`) investigate loop-dependent Jacobian readout and state rewriting in looped transformers. We follow that discipline here, strictly separating our conditional linearized Proposition 5 from observed `Ouro-2.6B` spectral concentration and empirical tempering.

## 3. Theoretical Analysis

We strictly separate **exact conditional algebraic statements** (with every hypothesis explicit) from **pure-NumPy numerical verifications and counterexamples** archived in `scripts/verify_track43_fisher_geometry_theory.py` and from **empirical transformer observations** in Section 5.

### 3.1 Local Pullback-Fisher Geometry and Anisotropic Distortion (Theorem 1)

Let $f_B^{>\ell}: \mathbb{R}^{d_B} \to \Delta^{|V_B|-1}$ map a layer-$\ell_B$ hidden state $h_B$ to recipient next-token probabilities $p_B(\cdot \mid h_B)$ with all other token states fixed. Define the per-context Pullback-Fisher matrix $\mathcal{I}_B(h_B) := \mathbb{E}_{w \sim p_B(\cdot \mid h_B)}[g_w g_w^\top]$ where $g_w = \nabla_{h_B} \log p_B(w \mid h_B)$, and its expectation over an unlabeled prompt distribution $\bar{\mathcal{I}}_B := \mathbb{E}[\mathcal{I}_B(h_B)] \succeq 0$.

**Theorem 1 (Local Second-Order KL Expansion and Isotropic Distortion Bound).** *Assume $p_B(\cdot \mid h_B)$ is $C^3$ in a neighborhood of $h_B$ with strictly positive probabilities [3], [9]. Then:*
1. *For any perturbation $\delta \in \mathbb{R}^{d_B}$, $D_{\mathrm{KL}}(p_B(h_B) \| p_B(h_B + \delta)) = \frac{1}{2} \delta^\top \mathcal{I}_B(h_B) \delta + O(\|\delta\|_2^3)$.*
2. *For any top-$K$ truncation $\mathcal{I}_B^{(K)}(h_B) := \sum_{j=1}^K p_B(w_j \mid h_B) g_{w_j} g_{w_j}^\top$, $0 \preceq \mathcal{I}_B^{(K)}(h_B) \preceq \mathcal{I}_B(h_B)$ in Loewner order.*
3. *Define $\kappa_F(\delta) := \frac{\delta^\top \bar{\mathcal{I}}_B \delta}{\frac{1}{d_B}\mathrm{tr}(\bar{\mathcal{I}}_B)\|\delta\|_2^2}$. A uniform random direction $\delta_{\mathrm{iso}}$ of identical Euclidean norm satisfies $\mathbb{E}[\kappa_F(\delta_{\mathrm{iso}})] = 1$, while any perturbation satisfies $0 \le \kappa_F(\delta) \le \kappa_{\max} := \frac{d_B \lambda_{\max}(\bar{\mathcal{I}}_B)}{\mathrm{tr}(\bar{\mathcal{I}}_B)}$.*

*Proof.* Expanding $g(\delta) = \sum_w p_B(w \mid h_B) \log \frac{p_B(w \mid h_B)}{p_B(w \mid h_B + \delta)}$ gives $g(0)=0$, $\nabla g(0) = -\sum_w \nabla p_B(w) = 0$, and $\nabla^2 g(0) = \mathcal{I}_B(h_B)$ since $\sum_w p_B(w) \equiv 1$. Part (2) holds because each omitted term $p_B(w) g_w g_w^\top \succeq 0$. Part (3) follows from $\mathbb{E}[u u^\top] = d_B^{-1} I_{d_B}$ on $S^{d_B-1}$ and Rayleigh's quotient. $\square$

*Scope Boundary:* Theorem 1 is a local per-context second-order expansion; at large perturbation radius ($\|\delta\| = 3.0$, counterexample `C1_nonlinear_cliff`, ratio `0.126` vs. `1.000012` at $10^{-4}$) nonlinear saturation breaks the quadratic approximation, and prompt-averaging $\bar{\mathcal{I}}_B$ replaces per-context metrics with a global surrogate.

### 3.2 Exact Base-Map Compression Guarantee for `RRF_k` (Proposition 2)

Given centered training activations $X \in \mathbb{R}^{N \times d_A}$, $Y \in \mathbb{R}^{N \times d_B}$, a fitted base linear map $W_{\mathrm{base}} \in \mathbb{R}^{d_B \times d_A}$ with in-sample predictions $\hat{Y} = X W_{\mathrm{base}}^\top$, and any positive-definite surrogate metric $M \succ 0$ (e.g., damped/tempered $M = (\bar{\mathcal{I}}_B / \bar{\lambda})^\gamma + \epsilon I$), consider the rank-$k$ **base-map compression** problem:
$$\min_{\mathrm{rank}(W) \le k} \; \bigl\| (X W^\top - \hat{Y}) M^{1/2} \bigr\|_F^2.$$

**Proposition 2 (OLS Metric Invariance and Exact Base-Map `RRF_k` Compression).**
1. *(Unconstrained Invariance `C3_ols_invariance`):* When $X$ has full column rank $d_A$, the unconstrained minimizer $\arg\min_W \|(X W^\top - Y) M^{1/2}\|_F^2$ equals the ambient OLS map $Y^\top (X^\top)^+$ identically for every $M \succ 0$.
2. *(Exact Rank-$k$ Base-Map Compression [7], [8]):* Let $\hat{Y} M^{1/2} = U \Sigma V^\top$ be the thin SVD, and let $V_k \in \mathbb{R}^{d_B \times k}$ contain its top-$k$ right singular vectors. Then the oblique projector
   $$W_{\mathrm{RRF},k} \;=\; P_k^{(M)} W_{\mathrm{base}}, \qquad P_k^{(M)} \;=\; M^{-1/2} (V_k V_k^\top) M^{1/2},$$
   minimizes $\|(X W^\top - \hat{Y}) M^{1/2}\|_F^2$ over all $\mathrm{rank}(W) \le k$, and is unique whenever the singular-value gap $\sigma_k > \sigma_{k+1}$ holds.
3. *(Closed-Form Sylvester Fisher-MAP & Monotonic MM):* Adding an orthogonal prior $\lambda \|W - Q_{\mathrm{prior}}\|_F^2$ breaks OLS invariance with an exact Sylvester eigen-solution, and enforcing $Q^\top Q = I$ admits a strictly monotonic majorization–minimization update with step $L = \lambda_{\max}(M)\lambda_{\max}(X^\top X)$.

*Proof.* (1) Substituting $Z = W^\top M^{1/2}$ yields $Z^* = X^+ Y M^{1/2}$, so $(W^*)^\top = X^+ Y$ independent of $M$. (2) Setting $B = W^\top M^{1/2}$ of rank $\le k$, Eckart–Young–Mirsky implies $\hat{Y} M^{1/2} V_k V_k^\top$ minimizes $\|B - \hat{Y} M^{1/2}\|_F^2$ (uniquely iff $\sigma_k > \sigma_{k+1}$), giving $W = M^{-1/2} V_k V_k^\top M^{1/2} W_{\mathrm{base}}$. (3) Diagonalizing KKT conditions in the eigenbases of $M$ and $X^\top X$ yields the Sylvester factor $\lambda_{M,i}/(\lambda_{M,i}\lambda_{X,j} + \lambda)$. $\square$

*Explicit Scope Remark (`C2_basemap_vs_native_Y`):* Proposition 2 optimizes the $M$-weighted discrepancy **relative to base-map predictions $\hat{Y} = X W_{\mathrm{base}}^\top$**, not relative to native recipient states $Y$ or live `Self_Swap` KL. Expanding $\|(XW^\top - Y)M^{1/2}\|_F^2 = \|(XW^\top - \hat{Y})M^{1/2}\|_F^2 + \|(\hat{Y} - Y)M^{1/2}\|_F^2 + 2\langle (XW^\top - \hat{Y})M^{1/2}, (\hat{Y} - Y)M^{1/2} \rangle$ leaves an unoptimized base-map error cross-term (verified directly in counterexample `C2_basemap_vs_native_Y`, where compressing $\hat{Y}$ incurs `25.0x` higher squared Fisher distortion relative to native $Y$ than direct target compression when $\hat{Y} \neq Y$), and damped prompt-averaged $M$ is a surrogate for per-context $\mathcal{I}_B(h)$. All downstream causal accuracy and KL measurements in Section 5 therefore constitute **empirical evidence beyond this algebraic guarantee**.

### 3.3 Two-Regime Spike Selection Law for `RRF_k` (Proposition 3)

Suppose recipient states decompose in a commuting orthonormal basis $\{u_1, \dots, u_{d_B}\}$ with ambient variances $\sigma_1^2 \gg \sigma_2^2, \dots, \sigma_{d_B}^2$ (a massive-activation spike along $u_1$ [5]) and diagonal Fisher Rayleigh sensitivities $r_j = \mathrm{Ray}(u_j) := d_B (u_j^\top \bar{\mathcal{I}}_B u_j) / \mathrm{tr}(\bar{\mathcal{I}}_B)$.

**Proposition 3 (Exact Nullspace vs. Sub-Isotropic Spike Retention).** *In the commuting eigenbasis above, `Ambient_PCA_k` selects top-$k$ axes by $\sigma_j^2$, `SpikeClip1_PCA_k` excludes $u_1$ and selects top-$k$ remaining axes by $\sigma_j^2$, and `RRF_k` selects top-$k$ axes by $\sigma_j^2 r_j$:*
1. *(Exact Nullspace Regime):* If $\sigma_1^2 r_1 < \min_{j \in S_k^{\mathrm{bulk}}} \sigma_j^2 r_j$, `RRF_k` drops $u_1$ (`SpikeCap = 0`).
2. *(Sub-Isotropic High-Variance Regime):* If $0 < r_1 < 1$ yet $\sigma_1^2 r_1$ exceeds the $k$-th largest bulk product among $\{j \ge 2\}$, `RRF_k` **retains $u_1$ in one axis (`SpikeCap = 1`) and allocates the remaining $k - 1$ axes strictly by bulk product $\sigma_j^2 r_j$**, achieving strictly lower surrogate $M$-distortion than `SpikeClip1_PCA_k` (and strictly lower than `Ambient_PCA_k` whenever bulk variance and bulk Fisher ranking disagree).

*Proof.* For diagonal $\Sigma = \mathrm{diag}(\sigma_j^2)$ and $M = \mathrm{diag}(r_j)$, the singular values of $\Sigma^{1/2} M^{1/2}$ are $\sigma_j \sqrt{r_j}$; by Proposition 2, `RRF_k` minimizes residual $M$-distortion $\sum_{j \notin S} \sigma_j^2 r_j$ over size-$k$ axis subsets. $\square$

### 3.4 Carrier–Entity Fisher Splitting and Unidentifiability on $S_{\mathrm{train}}^\perp$ (Proposition 4)

For any held-out relation $r$, split prediction error $\delta_i = \hat{h}_B(i) - h_B(i)$ into relation-carrier offset $\mu_r := \mathbb{E}_{i \in r}[\delta_i]$ and zero-mean entity residual $e_i := \delta_i - \mu_r$.

**Proposition 4 (Exact Carrier–Entity Fisher Splitting and Unobserved-Span Unidentifiability).**
1. *For any $M \succeq 0$, expected quadratic distortion splits with strictly zero cross-term:* $\mathbb{E}_{i \in r}[\delta_i^\top M \delta_i] = \mu_r^\top M \mu_r + \mathbb{E}_{i \in r}[e_i^\top M e_i]$.
2. *For orthogonal Procrustes fitted on $X_{\mathrm{train}}$ with row space $S_{\mathrm{train}} = \mathrm{row}(X_{\mathrm{train}})$, the cross-covariance $Y_{\mathrm{train}}^\top X_{\mathrm{train}}$ has zero action on $S_{\mathrm{train}}^\perp$, so the map's restriction to $S_{\mathrm{train}}^\perp$ is algebraically undetermined by training data.*

*Proof.* (1) $\mathbb{E}[(\mu_r + e_i)^\top M (\mu_r + e_i)] = \mu_r^\top M \mu_r + \mathbb{E}[e_i^\top M e_i]$ since $\mathbb{E}[e_i] = 0$. (2) Immediate because $X_{\mathrm{train}} v = 0$ for all $v \in S_{\mathrm{train}}^\perp$. $\square$

*Empirical Hypothesis Scope:* Proposition 4 does **not** prove that matching held-out accuracy between a global linear map and a local map rules out nonlinear chart curvature, nor does it establish whether a finite-sample `LRO` drop reflects exact algebraic nullspace ($S_{\mathrm{train}}^\perp$) versus poor conditioning along small-singular-value leading directions. We test that distinction empirically via multi-cutoff residual sweeps in Section 5.3.

### 3.5 Conditional Idealized Recurrent-Depth Spectral Identity (Proposition 5)

Consider an idealized linearized recurrence applying a **fixed normal** Jacobian $J \in \mathbb{R}^{d \times d}$ ($J^\top J = J J^\top$) for $T \ge 1$ steps before an **isotropic** terminal Fisher $\mathcal{I}_0 = c I_d$ ($c > 0$), giving $\mathcal{I}_T = (J^T)^\top \mathcal{I}_0 J^T$.

**Proposition 5 (Conditional Gibbs–Boltzmann Entropy Derivative and Exact $1/T$ Cancellation).** *Under the explicit assumptions that $J$ is fixed and normal with singular values $\sigma_1, \dots, \sigma_d > 0$ and $\mathcal{I}_0 = c I_d$, let $p_i(T) := \sigma_i^{2T} / \sum_j \sigma_j^{2T}$, $H(T) := -\sum_i p_i(T) \ln p_i(T)$, and $r_{\mathrm{eff}}(\mathcal{I}_T) := \exp(H(T))$. Then:*
1. *$\frac{d}{dT} H(T) = -4T\,\mathrm{Var}_{p(T)}(\ln \sigma) \le 0$, with equality iff all $\sigma_i$ are identical.*
2. *Raising $\mathcal{I}_T$ to the fractional power $\gamma = 1/T$ restores the single-step normalized spectrum identically: $r_{\mathrm{eff}}(\mathcal{I}_T^{1/T}) = r_{\mathrm{eff}}(\mathcal{I}_1)$ for every $T \ge 1$ (trivial equality at $T = 1$).*

*Proof.* Normal $J = U \Lambda U^*$ with $|\lambda_i| = \sigma_i$ yields $\mathcal{I}_T = c U \mathrm{diag}(\sigma_i^{2T}) U^*$. Writing $E_i = -2 \ln \sigma_i$ and $Z(T) = \sum_i e^{-T E_i}$, standard exponential-family differentiation of $H(T) = \ln Z(T) + T \mathbb{E}_{p(T)}[E]$ gives $\frac{dH}{dT} = -T\,\mathrm{Var}_{p(T)}(E) = -4T\,\mathrm{Var}_{p(T)}(\ln\sigma) \le 0$. Part (2) holds because $(c\sigma_i^{2T})^{1/T} = c^{1/T}\sigma_i^2$. $\square$

*Mandatory Scope Caveat & Non-Isotropic Counterexample (`C7_nonisotropic_readout`):* Proposition 5's hypotheses—fixed normal $J$, isotropic $\mathcal{I}_0 = c I_d$, and a single non-averaged operator—cannot be omitted. Even for a commuting diagonal Jacobian $J = \mathrm{diag}(2, 1)$, an anisotropic readout $\mathcal{I}_0 = \mathrm{diag}(1, 16)$ causes $r_{\mathrm{eff}}((J^T)^\top \mathcal{I}_0 J^T)$ to **increase** from `1.649` at $T=1$ to `2.000` at $T=2$ (`C7_nonisotropic_readout`; alongside `C7_orthogonal_isometry` and `C7_nonnormal_shear` in Appendix A). Moreover, real looped transformers have state-dependent nonlinear Jacobians, loop-varying output distributions, and prompt-averaged Fisher matrices [22], [23]. Because fractional powers flatten *any* positive spectrum regardless of origin, Section 5.4 treats Proposition 5 strictly as motivation for an **empirical tempering heuristic (`gamma = 1/T`)**, not as mechanistic proof of normal-core power iteration inside `Ouro-2.6B`.

## 4. Experimental Protocol, Definitions, and Controls

**Benchmark, Models, and Evaluation Definitions.** All evaluations use frozen `dataset_v2.json` (`sha256 = 1afb36f756c116b9` [1]). For each directed pair `(donor A at l_A -> recipient B at l_B)`, we extract subject-last-token states on jointly recalled facts, build disjoint `InDom` (`N = 600` swap pairs) and `LRO` (holding out `P136, P178, P19, P36`, `N = 659–991`) test splits, inject mapped donor vectors into recipient layer `l_B` during `5`-token greedy decoding, and score exact prefix-boundary match (`check_answer_match` [1]) plus next-token KL relative to native `Self_Swap`. Two recurring diagnostic quantities are defined explicitly:
- **`SpikeCap`:** For any rank-$k$ map whose output column space has orthonormal basis $Q_{\mathrm{sub}} \in \mathbb{R}^{d_B \times k}$ (for `RRF_k`, $Q_{\mathrm{sub}} = \mathrm{qr}(M^{-1/2} V_k)$), $\mathrm{SpikeCap} := \|Q_{\mathrm{sub}}^\top v_1\|_2^2 \in [0, 1]$ measures squared projection of the unit top-1 ambient recipient PC $v_1$ onto the rank-$k$ output subspace.
- **`ent_cos`:** On held-out relation-$r$ test pairs, $\mathrm{ent\_cos} := \frac{1}{N}\sum_{i=1}^N \cos(\hat{h}_B(i) - \bar{\hat{h}}_B,\; h_B(i) - \bar{h}_B)$ measures mean cosine similarity between batch-centered mapped and native recipient states (removing the shared relation-carrier offset).

**Unlabeled Fisher Calibration, Two Distinct Wiki Sets, and Uncertainty Design.** We estimate $\bar{\mathcal{I}}_B$ strictly with **`0` gold answers** via PyTorch autograd over `512` unlabeled recipient prompts (`256` on `Ouro`) with `4` Monte Carlo next-token draws per prompt (`2,048` / `1,024` gradient outer products). We explicitly distinguish two zero-overlap `WikiText-2` calibration sets (`0` overlap with all `26,586` `dataset_v2` subject/target tokens): **`WikiRand`** (`512` random mid-sentence prefixes used across all 6 pairs in Table 2) and **`WikiEntity`** (`512` prefixes ending on mid-sentence capitalized proper nouns used in Tables 2B and 3B). To quantify calibration-sample and Monte Carlo uncertainty directly, we partition `512` prompts into **`8` strictly disjoint `64`-prompt chunks × `2` independent MC seeds** (`4,096` combined gradient outer products) on four recipients (`Qwen2.5-7B L6`, `DeepSeek-7B L7`, `OLMo-2 L7`, `Mistral L5`), computing `2,000`-resample `8`-chunk bootstrap `95%` CIs and leave-one-chunk-out jackknife SEs for `Ray(v_1)` and `r_eff`, plus `6` balanced disjoint `256`-vs.-`256` split-halves comparing **within-corpus** versus **between-corpus** `Sub64Ov` and `DiagCos`.

**Matched-Scale and Same-Problem Comparators.** Every rank-$k$ method (`Ambient_PCA_k`, `SpikeClip1/4_PCA_k`, `RRF_Train_k`, `RRF_WikiEntity_k`, and diagonal variants) is evaluated both raw and under identical training-mean radius rescaling $s_k = \bar{r}_Y / \bar{r}_{\hat{Y}_k}$. On both massive-activation outlier pairs (`Qwen2.5`, `DeepSeek`), we additionally benchmark `RRF_TrainResc_k` head-to-head against literal implementations of **`Paper _3` Sink-Excised Spherical Procrustes** [14] (per-model outlier-SVD + kurtosis sink detection `r_sink <= 8`, orthogonal excision, median centering, and unit-sphere Procrustes, both full-rank and rank-$k$ spherical PCA) and **`TransLatent` v3 Eq. (2)** [12] ($\hat{y} = \mu_B + \frac{n_B}{n_A} ((h - \mu_A) \odot t_A) Q \odot t_B^{-1}$ with $t_{m,i} = \sqrt{g_{m,i}/\sigma_{m,i}}$ using actual checkpoint post-layer RMSNorm gains clamped to `[1/16, 16] x median`, full-rank and matched-rank rescaled SVD).

**Algorithm 1: Unlabeled Reduced-Rank Pullback-Fisher Compression (`RRF_k`)**
1. Fit centered base orthogonal map $W_{\mathrm{base}} = s Q_{\mathrm{PK}}$ on aligned donor–recipient training pairs $(X_c, Y_c)$.
2. On $N_F = 512$ unlabeled recipient prompts (`0` labels), sample $m = 4$ tokens $w \sim p_B(\cdot \mid h_B)$, backpropagate $g_w = \nabla_{h_B} \log p_B(w \mid h_B)$, accumulate $\bar{\mathcal{I}}_B = \frac{1}{N_F m} \sum g_w g_w^\top$, trace-normalize to $d_B$, and form damped metric $M = (\bar{\mathcal{I}}_B)^\gamma + 0.05 I$ ($\gamma = 1$ dense; heuristic $\gamma = 1/T$ recurrent).
3. Compute thin SVD $\hat{Y} M^{1/2} = U \Sigma V^\top$ of base-map predictions $\hat{Y} = X_c W_{\mathrm{base}}^\top$, retain top-$k$ right singular vectors $V_k$, and deploy $W_{\mathrm{RRF},k} = M^{-1/2} (V_k V_k^\top) M^{1/2} W_{\mathrm{base}}$ (optionally rescaled by $s_k$).

All `581,095` raw continuations across `7` suites are archived verbatim and independently rescored in pure Python stdlib with **`0` mismatches** (`129/634` globally Holm-significant McNemar contrasts; complete suite inventory in Appendix A).

### Table 1: Supervision Accounting, Zero-Label Metric Calibration, and Independent Benchmark Units
| Component / Suite | Calibration / Prompt Source | Gold Labels | Underlying Independent Units | Purpose |
|---|---|---:|---|---|
| Alignment maps (`PK`, `SphPK`, `Ridge`, `Paper _3`, `TransLatent`) | `dataset_v2` train split (`InDom` or `LRO` train) | Paired `(h_A, h_B)` | `6` dense pairs (`N = 600` InDom, `659–991` LRO) | Cross-family linear/orthogonal & outlier baselines |
| Entity-slot Pullback Fisher (`I_B_Train`) | `512` unlabeled recipient train prompts (`4` MC samples) | `0` | Recipient layers `L5–L7` (`6` families) | Autograd local KL metric at entity slot |
| Zero-overlap prose Fisher (`WikiRand` vs. `WikiEntity`) | `512` `WikiText-2` prefixes (`0` / `26,586` overlap) | `0` | `6` pairs (`WikiRand`), `4` pairs (`WikiEntity`) | Corpus-shift & diagonal-vs.-full dissection |
| Fisher uncertainty & stability (`8` chunks × `2` seeds) | `8 x 64 = 512` disjoint `Train` & `WikiEntity` prompts | `0` | `4` recipients (`2` outlier, `2` clean) | Bootstrap/jackknife CIs & within- vs. between-corpus `Sub64Ov` |
| Controlled recurrent Fisher (`I_B(T)`) | `256` unlabeled `Ouro-2.6B` train prompts (`T in {1,2,4}`) | `0` | `2` donors × `2` sites (`N = 257–270` pairs) | Observed loop spectral concentration & tempering |
| Mode-II `P178` knockout & multi-cutoff residual audit | Disjoint `LRO`, `InDom`, `DropP178`, `DropOther`, `Local` | Paired train | `N = 224` (`OLMo-2`), `N = 242` (`Mistral`) | Leading-subspace conditioning vs. local-chart comparator |

## 5. Results

### 5.1 Spike Sensitivity Uncertainty and Mapped Fisher-Metric `mKNN`

Tables 2 and 2B (with Figure 1) establish both the massive-activation Rayleigh pattern and its finite-sample estimation uncertainty:
- **Massive-Activation Spike Sensitivity with `8`-Chunk Bootstrap Uncertainty (Tables 2 & 2B, Figure 1A):** Clean recipients concentrate well above isotropic sensitivity on their leading ambient PC: `Mistral-7B L5` (`10.6x` RMS, `Ray = 4.091`, `8`-chunk `95%` CI `[3.418, 4.374]`), `OLMo-2 L7` (`16.6x`, `Ray = 5.923`, CI `[4.622, 6.348]`), `glm-4 L6` (`19.6x`, `Ray = 1.835`), and `Llama-3.1 L7` (`37.1x`, `Ray = 5.130`). Conversely, in `Qwen2.5-7B L6` (`596.2x` RMS, `99.3%` ambient variance), `Ray(v_1)` sits strictly below `1.0` (`95%` CI `[0.720, 0.987]`) (`0.838`, SE `±0.076`, and `0.580` CI `[0.516, 0.646]` on zero-overlap `WikiEntity`). In `deepseek-llm-7b-base L7` (`241.8x` RMS, `94.7%` variance), our uncertainty audit provides an important calibration check: `Ray(v_1) = 1.109` (SE `±0.171`) is near the isotropic floor (`95%` CI `[0.842, 1.482]`, overlapping `1.0`, so `DeepSeek` is classified as near-isotropic rather than strictly sub-isotropic), whereas both clean recipients sit `4x–6x` higher with non-overlapping intervals.
- **Exact Metric-Exponent Attribution in Mapped Fisher `mKNN` (Table 2, Figure 1B):** Evaluating `mKNN` (`k = 16`) on states **first mapped by the paired-data Procrustes map (`PK_InDom`)** and then transformed by recipient `WikiRand` Fisher powers $\bar{\mathcal{I}}_B^q$ (`q in {0.25, 0.50}`) reveals a crisp exponent distinction:
  - Applying $\bar{\mathcal{I}}_B^{1/4}$ to vectors (`p025`) induces the **square-root / Hellinger inner-product metric $\bar{\mathcal{I}}_B^{1/2}$** and yields Spearman `rho = 31/35 = +0.8857` (`sum d^2 = 4`, exact two-sided `720`-perm $p = 24/720 = 0.0333$)—**identical** to raw ambient `mKNN` (`rho = +0.8857`, $p = 0.0333$).
  - Applying $\bar{\mathcal{I}}_B^{1/2}$ to vectors (`p05`) induces the **full Pullback-Fisher metric $\bar{\mathcal{I}}_B$** and yields **`rho = 33/35 = +0.9429`** (`sum d^2 = 2`, exact two-sided $p = 12/720 = 0.0167$, LOO `rho in [0.90, 1.00]`).
  Both tested exponents (`p025`, `p05`) were pre-specified in the same diagnostic script; because $n = 6$ pairs share model endpoints (`Mistral`, `Llama-3.1`) and neither test against zero establishes a statistically significant gain of one correlation over the other, we report the full-metric increase (`+0.057`, `2`-unit displacement drop) strictly as a descriptive small-sample observation on Procrustes-mapped states.
- **Within-Corpus vs. Between-Corpus Estimator Stability (Table 2B):** Across all four recipients, pure Monte Carlo seed stability at `N = 512` prompts is high (`MC-512 Sub64Ov = 0.461–0.597` on `Train`, `0.340–0.389` on `WikiEntity`; `DiagCos >= 0.99`), and disjoint `256`-vs.-`256` **within-corpus** top-64 subspace overlap (`0.118–0.271` on `Train`, `0.076–0.108` on `WikiEntity`) consistently exceeds **between-corpus** overlap (`0.037–0.051`) by `2.8x–5.3x` on `Train` (`2.0x–2.3x` on `WikiEntity`). Thus the low cross-corpus `Sub64Ov` (`0.04–0.06`) reflects genuine prompt-distribution dependence of leading off-diagonal eigenvectors rather than Monte Carlo estimation noise. Diagonal sensitivity profiles are far closer across corpora (`Between-256 DiagCos = 0.903–0.922` vs. `Within-256 = 0.953–0.983`), indicating substantial—though not strictly universal—axis-level stability.

### Table 2: Recipient Pullback-Fisher Spectrum, Spike Rayleigh Quotients, and Mapped Fisher `mKNN` (`6` Pairs; `WikiRand` Prose Metric)
| Pair (`Donor -> Recipient`) | Regime | Spike RMS | Top-1 Var | `Ray(v_1)` Train / `WikiRand` | `r_eff` Train / `WikiRand` | `PK` Ret | Raw Amb `mKNN` | Mapped `I^{1/2}` (`p025`) | Mapped Full `I` (`p05`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Llama-3.1 -> Mistral` | Clean | 10.6x | 2.9% | 4.091 / 2.154 | 168.5 / 380.4 | 0.904 | 0.4617 | 0.4016 | 0.2988 |
| `gemma-2 -> OLMo-2` | Clean | 16.6x | 3.3% | 5.923 / 3.027 | 250.8 / 353.6 | 1.096 | 0.4948 | 0.4480 | 0.3143 |
| `Mistral -> glm-4` | Clean | 19.6x | 4.0% | 1.835 / 0.969 | 228.5 / 429.7 | 1.060 | 0.4208 | 0.3825 | 0.3036 |
| `Falcon3 -> Qwen2.5` | Outlier | 596.2x | 99.3% | 0.743 / 1.071 | 242.5 / 376.8 | 0.550 | 0.2997 | 0.3365 | 0.2784 |
| `Mistral -> DeepSeek` | Outlier | 241.8x | 94.7% | 0.926 / 1.778 | 175.6 / 534.7 | 1.074 | 0.5051 | 0.4733 | 0.4174 |
| `Qwen3 -> Llama-3.1` | Outlier | 37.1x | 5.3% | 5.130 / 1.780 | 213.5 / 451.3 | 0.464 | 0.2858 | 0.2802 | 0.2491 |
| **Spearman `rho` (`n = 6`, exact `720`-perm `p`)** | — | — | — | — | — | `1.000` | `+0.8857` (`0.0333`) | `+0.8857` (`0.0333`) | **`+0.9429` (`0.0167`)** |

### Table 2B: Calibration-Sample and Monte-Carlo Uncertainty (`8 x 64 = 512` Prompts × `2` MC Seeds) — Within-Corpus vs. Between-Corpus (`Train` vs. `WikiEntity`) Stability
| Recipient (`Layer`) | `Ray(v_1)` Train (`512p`, `95%` CI, SE) | `Ray(v_1)` `WikiEnt` (`95%` CI) | `r_eff` Train / `WikiEnt` (`±SE`) | `Sub64Ov` MC-512 (`Tr / Wk`) | `Sub64Ov` Within-256 (`Tr / Wk`) | `Sub64Ov` Between-256 | `DiagCos` Within-256 vs. Between |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Qwen2.5-7B L6` (596x) | `0.838` `[0.720, 0.987]` (`±0.076`) | `0.580` `[0.516, 0.646]` | `206.2±48.5` / `337.6±8.0` | `0.461` / `0.386` | `0.146` / `0.076` | `0.037±0.002` | `0.953/0.977` vs. `0.905` |
| `DeepSeek-7B L7` (242x) | `1.109` `[0.842, 1.482]` (`±0.171`) | `1.196` `[1.061, 1.334]` | `180.5±8.3` / `419.1±19.1` | `0.597` / `0.340` | `0.271` / `0.102` | `0.051±0.003` | `0.970/0.983` vs. `0.922` |
| `OLMo-2-7B L7` (Clean) | `5.474` `[4.622, 6.348]` (`±0.479`) | `3.509` `[3.147, 3.956]` | `269.0±14.2` / `441.6±15.6` | `0.533` / `0.347` | `0.243` / `0.108` | `0.047±0.002` | `0.983/0.986` vs. `0.910` |
| `Mistral-7B L5` (Clean) | `3.901` `[3.418, 4.374]` (`±0.251`) | `3.585` `[3.275, 4.032]` | `201.4±12.1` / `218.2±99.7` | `0.487` / `0.389` | `0.118` / `0.082` | `0.042±0.002` | `0.967/0.907` vs. `0.903` |

![Massive-activation spike Rayleigh dichotomy with 8-chunk bootstrap 95% CIs and mapped Fisher-metric mKNN across full I and square-root I^0.5](figures/fig1_spike_rayleigh_and_mknn_revival.png)

### 5.2 Dense Rate-Distortion Dominance, Matched-Scale Controls, and Same-Problem Outlier Comparators

**Unanimous `24/24` Dense Rate-Distortion Dominance (Table 3A, Figure 2A).** Across all six pairs and all four compressed budgets $k \in \{16, 32, 64, 128\}$ (`0.4%–3.6%` of ambient width), `RRF_Train_k` outperforms `Ambient_PCA_k` on **`24/24` cells** with zero reversals (`4/6` globally Holm-significant ($p_H \le 0.0335$; `6/6` raw McNemar $p \le 4.70 \times 10^{-4}$) at `k = 16`, peaking at **`+16.5 pp`, $p_H = 3.13 \times 10^{-17}$** on `Mistral -> DeepSeek` `k = 32`, and surpassing full-rank `PK`, `Ridge`, and `Self_Swap` at `k = 128` on `DeepSeek` [`55.3%` vs. `53.0% / 40.0% / 49.3%`] and `OLMo-2` [`61.0%` vs. `60.7% / 55.3%`]). On `Falcon3 -> Qwen2.5`, `RRF_TrainResc_128` (`35.0%`) beats full-rank `PK` (`24.8%`, $p_H = 1.96 \times 10^{-6}$) and `Ridge` (`8.8%`, $p_H = 1.88 \times 10^{-36}$).

**Matched-Scale Spike-Clipped Controls & `2 x 2` Diagonal-vs.-Full Dissection (Table 3B, Figure 2B).** Matching training-mean radius separates metric re-ranking from bulk-norm restoration:
- On `Qwen2.5-7B` (`596x` spike), `RRF_Train_k` retains `v_1` (`SpikeCap = 0.9997`) per Proposition 3 and outperforms `SpikeClip1/4_PCA_Resc` at every budget (`k = 32`: `+5.2 pp`, $p_H = 0.1823$; vs. `Ambient_PCA_Resc_32`: `+5.0 pp`, $p_H = 0.1765$). Crucially, at `k = 128` on `Qwen2.5-7B`, matched-radius `Ambient_PCA_Resc_128` (`35.5%`) catches `RRF_TrainResc_128` (`35.0%`), proving that rank-128 rescue over `PK` on `Qwen2.5` is driven by bulk-norm rescaling (`PK_SpikeClip1_FullResc`: `24.7% -> 31.5%`), whereas Pullback-Fisher re-ranking drives the ultra-low-rank (`k = 16–32`) advantage.
- On `DeepSeek`, `OLMo-2`, and `Mistral`, `RRF_TrainResc_k` beats both `Ambient_PCA_Resc_k` and `SpikeClip1/4_PCA_Resc_k` across the entire curve (`DeepSeek k = 32`: `+18.7 pp` over `SpikeClip1_PCA_Resc`, $p_H = 2.37 \times 10^{-21}$; `k = 64`: `+15.8 pp`, $p_H = 1.99 \times 10^{-17}$; `OLMo-2 k = 64`: `+10.3 pp`, $p_H = 1.89 \times 10^{-8}$; `Mistral k = 16`: `+6.5 pp`, $p_H = 4.05 \times 10^{-4}$).
- Across the `2 x 2` (`Train` vs. `WikiEntity` × `Diag` vs. `Full`) factorial (Table 3B), shrinking zero-overlap `WikiEntity` Fisher to its diagonal outperforms full `I_WikiEntity` on `14/16` raw and `14/16` rescaled cells (`Qwen2.5 k=32`: `18.8% -> 23.8%`, $p_H = 0.0186$), whereas on unlabeled target-domain prompts, full off-diagonal Fisher beats diagonal-only on `15/16` raw and `14/16` rescaled cells (`DeepSeek k=32`: `+16.2` pp, $p_H = 9.77 \times 10^{-17}$; `OLMo-2 k=32`: `+8.7` pp, $p_H = 4.73 \times 10^{-6}$).

**Head-to-Head Same-Problem Outlier-Handling Comparators (Table 3C).** Benchmarking `RRF_TrainResc_k` directly against literal `Paper _3` Sink-Excised Spherical Procrustes [14] (`r_sink` automatically detected on donor/recipient: `1/8` on `Falcon3 -> Qwen2.5`, `0/1` on `Mistral -> DeepSeek`) and literal `TransLatent` v3 Eq. (2) coordinate-gain scaling [12] across both outlier pairs (`N = 600` each) clarifies exactly where each method excels:
- **At compressed ranks (`k in {16, 32, 64, 128}`):** `RRF_TrainResc_k` beats matched-rank `Paper3_SinkSph_k` on **`8/8` cells** (`DeepSeek k = 32`: `43.8%` vs. `24.3%`, $p_H = 3.44 \times 10^{-22}$; `Qwen2.5 k = 32`: `28.0%` vs. `14.3%`, $p_{\mathrm{raw}} = 7.12 \times 10^{-16}$) and beats matched-rank `TransLatent_Resc_k` on **`8/8` cells** (`DeepSeek k = 32`: `43.8%` vs. `24.5%`, $p_H = 2.60 \times 10^{-20}$; `Qwen2.5 k = 32`: `28.0%` vs. `14.2%`, $p_{\mathrm{raw}} = 3.49 \times 10^{-17}$).
- **At full rank (`d = 3,584–4,096`):** Both `Paper3_SinkSph_Full` (`Qwen2.5`: `33.5%`, `DeepSeek`: `50.5%`) and `TransLatent_Full` (`Qwen2.5`: `29.3%`, `DeepSeek`: `50.3%`) are strong full-rank outlier handlers, yet `RRF_TrainResc_k128` (`3.1%–3.6%` rank) remains competitive with or exceeds both (`Qwen2.5`: `35.5%` vs. `Paper3_Full 33.5%` [$p_{\mathrm{raw}} = 0.2354$] and `TransLatent_Full 29.3%` [$p_{\mathrm{raw}} = 1.58 \times 10^{-4}$]; `DeepSeek`: `52.5%` vs. `50.5%` / `50.3%`), demonstrating that output-sensitive compression complements rather than merely mimics existing outlier preprocessing.

### Table 3A: Six-Pair `InDom` Rate-Distortion Frontier (`N = 600` Test Pairs Each) — Full-Rank vs. Low-Rank `Ambient_PCA_k` and Pullback-Fisher `RRF_Train_k`
| Method / Rank Budget | `Llama->Mistral` | `gemma2->OLMo2` | `Mistral->glm4` | `Falcon3->Qwen2.5` (596x) | `Mistral->DeepSeek` (242x) | `Qwen3->Llama` |
|---|---:|---:|---:|---:|---:|---:|
| `Self_Swap` (native recipient state) | 50.3% | 55.3% | 47.0% | 45.2% | 49.3% | 57.2% |
| `PK_InDom` (full-rank Procrustes) | 45.5% (`0.58`) | 60.7% (`0.46`) | 49.8% (`0.63`) | 24.8% (`0.79`) | 53.0% (`0.60`) | 26.5% (`1.26`) |
| `SphPK_InDom` (spherical Procrustes) | 45.5% (`0.59`) | 60.2% (`0.46`) | 50.7% (`0.63`) | 33.8% (`0.55`) | 50.3% (`0.45`) | 28.3% (`1.25`) |
| `Ridge_Rescaled_InDom` (full-rank Ridge) | 48.3% (`0.55`) | 64.5% (`0.46`) | 51.0% (`0.54`) | 8.8% (`1.33`) | 40.0% (`0.73`) | 30.3% (`1.20`) |
| `Fisher_MAP_p05_Rescaled` (full-rank Hellinger) | 44.8% (`0.53`) | 60.3% (`0.41`) | 48.8% (`0.53`) | 22.2% (`0.74`) | 34.7% (`0.57`) | 25.8% (`1.22`) |
| `Fisher_MAP_p10_Rescaled` (full-rank Fisher) | 44.2% (`0.54`) | 59.8% (`0.41`) | 51.0% (`0.56`) | 28.5% (`0.56`) | 34.5% (`0.56`) | 26.3% (`1.24`) |
| `Ambient_PCA_16` (`0.4%` rank) | 16.7% (`1.59`) | 22.2% (`1.56`) | 12.3% (`1.50`) | 15.5% (`1.27`) | 22.0% (`1.49`) | 9.7% (`1.92`) |
| **`RRF_Train_16`** (`0.4%` rank) | 21.2% (`1.48`) | 34.0% (`1.10`) | 16.5% (`1.38`) | 20.5% (`1.20`) | 31.7% (`1.16`) | 16.0% (`1.68`) |
| `Ambient_PCA_32` (`0.8%` rank) | 21.5% (`1.35`) | 36.3% (`1.04`) | 19.7% (`1.15`) | 23.8% (`1.00`) | 29.3% (`1.14`) | 12.0% (`1.72`) |
| **`RRF_Train_32`** (`0.8%` rank) | 24.2% (`1.31`) | 45.0% (`0.85`) | 23.0% (`1.10`) | 29.3% (`0.89`) | 45.8% (`0.90`) | 18.7% (`1.53`) |
| `Ambient_PCA_64` (`1.6%` rank) | 25.8% (`1.18`) | 46.8% (`0.83`) | 30.5% (`0.96`) | 29.8% (`0.80`) | 39.5% (`0.94`) | 14.8% (`1.56`) |
| **`RRF_Train_64`** (`1.6%` rank) | 28.8% (`1.10`) | 52.7% (`0.66`) | 32.0% (`0.92`) | 32.8% (`0.77`) | 52.7% (`0.76`) | 19.7% (`1.43`) |
| `RRF_Hellinger_64` (`I^{1/2}`, `1.6%`) | 29.5% (`1.08`) | 53.8% (`0.66`) | 34.5% (`0.89`) | 34.2% (`0.75`) | 51.5% (`0.76`) | 19.5% (`1.39`) |
| `RRF_TrainResc_64` (rescaled, `1.6%`) | 32.2% (`1.01`) | 58.5% (`0.67`) | 35.2% (`0.91`) | 33.2% (`0.69`) | 50.5% (`0.62`) | 26.5% (`1.41`) |
| `Ambient_PCA_128` (`3.1–3.6%` rank) | 30.2% (`0.97`) | 52.5% (`0.71`) | 39.2% (`0.83`) | 30.7% (`0.70`) | 47.7% (`0.81`) | 20.2% (`1.42`) |
| **`RRF_Train_128`** (`3.1–3.6%` rank) | 33.5% (`0.92`) | 57.5% (`0.58`) | 39.3% (`0.79`) | 31.7% (`0.72`) | 55.3% (`0.71`) | 22.0% (`1.36`) |
| **`RRF_TrainResc_128`** (rescaled, `3.1–3.6%`) | 37.5% (`0.85`) | 61.0% (`0.60`) | 42.8% (`0.79`) | 35.0% (`0.57`) | 51.5% (`0.55`) | 28.3% (`1.33`) |
| `Ambient_PCA_256` (`6.2–7.1%` rank) | 37.5% (`0.77`) | 56.2% (`0.57`) | 46.3% (`0.68`) | 28.7% (`0.69`) | 53.3% (`0.68`) | 21.2% (`1.34`) |
| `RRF_Train_256` (`6.2–7.1%` rank) | 38.2% (`0.78`) | 59.7% (`0.55`) | 44.3% (`0.70`) | 30.8% (`0.68`) | 56.0% (`0.67`) | 22.2% (`1.31`) |

### Table 3B: Matched-Scale Surgical Controls (`N = 600` Each) — Spike-Clipped `PCA_k` vs. Automatic `RRF_k` and `2 x 2` Diagonal-vs.-Full (`Train` vs. `WikiEntity`)
| Matched-Scale Comparator (`Raw / Rescaled` Acc) | `Falcon3->Qwen2.5` (596x) | `Mistral->DeepSeek` (242x) | `gemma2->OLMo2` (Clean) | `Llama->Mistral` (Clean) |
|---|---:|---:|---:|---:|
| `PK_InDom` / `PK_SpikeClip1_Full` / `FullResc` | 24.7% / 24.8% / 31.5% | 53.0% / 52.8% / 51.7% | 60.7% / 58.8% / 59.5% | 45.7% / 44.0% / 44.8% |
| `Ambient_PCA_16` (raw / resc) | 15.5% / 15.5% | 22.0% / 18.0% | 22.2% / 27.0% | 16.7% / 17.2% |
| `SpikeClip1_PCA_16` (drop PC1, raw / resc) | 14.8% / 16.7% | 21.3% / 17.5% | 21.3% / 24.3% | 18.0% / 17.8% |
| `SpikeClip4_PCA_16` (drop PC1–4, raw / resc) | 12.5% / 12.2% | 16.8% / 17.2% | 22.2% / 24.8% | 18.0% / 19.2% |
| **`RRF_Train_16`** (raw / resc) | 20.5% / 19.2% | 31.7% / 29.7% | 34.0% / 40.5% | 21.2% / 23.7% |
| `RRF_WikiEntity_16` (0-overlap, raw / resc) | 16.2% / 13.8% | 19.7% / 15.2% | 18.0% / 22.0% | 15.8% / 15.3% |
| `RRF_TrainDiag_16` (diag `I_Tr`, raw / resc) | 15.2% / 14.5% | 21.0% / 19.2% | 22.2% / 26.0% | 16.8% / 17.0% |
| `RRF_WikiEntDiag_16` (diag `I_Ent`, raw / resc) | 15.3% / 15.7% | 19.8% / 16.2% | 20.3% / 23.7% | 16.7% / 18.2% |
| `Ambient_PCA_32` (raw / resc) | 23.8% / 22.3% | 29.3% / 25.0% | 36.3% / 39.8% | 21.5% / 22.0% |
| `SpikeClip1_PCA_32` (drop PC1, raw / resc) | 22.5% / 22.2% | 29.2% / 24.5% | 34.5% / 38.2% | 21.7% / 21.7% |
| `SpikeClip4_PCA_32` (drop PC1–4, raw / resc) | 19.2% / 20.3% | 25.7% / 25.2% | 34.2% / 38.5% | 21.7% / 23.5% |
| **`RRF_Train_32`** (raw / resc) | 29.3% / 27.3% | 45.8% / 43.2% | 45.0% / 50.8% | 24.2% / 25.8% |
| `RRF_WikiEntity_32` (0-overlap, raw / resc) | 18.8% / 17.8% | 30.8% / 25.2% | 29.8% / 32.7% | 18.7% / 19.5% |
| `RRF_TrainDiag_32` (diag `I_Tr`, raw / resc) | 26.3% / 25.2% | 29.7% / 24.8% | 36.3% / 40.5% | 21.3% / 21.0% |
| `RRF_WikiEntDiag_32` (diag `I_Ent`, raw / resc) | 23.8% / 21.8% | 28.5% / 22.7% | 33.8% / 38.2% | 20.7% / 20.3% |
| `Ambient_PCA_64` (raw / resc) | 29.8% / 32.5% | 39.5% / 34.7% | 46.8% / 48.2% | 25.8% / 26.8% |
| `SpikeClip1_PCA_64` (drop PC1, raw / resc) | 28.3% / 28.0% | 39.2% / 34.7% | 43.2% / 46.8% | 25.3% / 25.8% |
| `SpikeClip4_PCA_64` (drop PC1–4, raw / resc) | 23.5% / 23.8% | 34.7% / 31.2% | 41.2% / 47.0% | 27.0% / 29.3% |
| **`RRF_Train_64`** (raw / resc) | 32.8% / 33.2% | 52.7% / 50.5% | 52.7% / 58.5% | 28.8% / 32.2% |
| `RRF_WikiEntity_64` (0-overlap, raw / resc) | 27.8% / 26.5% | 36.3% / 32.5% | 38.3% / 43.3% | 22.5% / 23.0% |
| `RRF_TrainDiag_64` (diag `I_Tr`, raw / resc) | 31.5% / 33.7% | 38.7% / 33.5% | 46.2% / 48.3% | 26.3% / 27.8% |
| `RRF_WikiEntDiag_64` (diag `I_Ent`, raw / resc) | 29.3% / 31.5% | 36.7% / 31.0% | 43.7% / 46.5% | 24.8% / 27.0% |
| `Ambient_PCA_128` (raw / resc) | 30.7% / 35.5% | 47.7% / 42.3% | 52.5% / 54.5% | 30.2% / 33.5% |
| `SpikeClip1_PCA_128` (drop PC1, raw / resc) | 29.3% / 31.3% | 48.5% / 42.5% | 50.7% / 54.3% | 30.0% / 32.0% |
| `SpikeClip4_PCA_128` (drop PC1–4, raw / resc) | 22.8% / 26.7% | 41.5% / 39.8% | 45.2% / 51.3% | 32.8% / 35.2% |
| **`RRF_Train_128`** (raw / resc) | 31.7% / 35.0% | 55.3% / 51.5% | 57.5% / 61.0% | 33.5% / 37.5% |
| `RRF_WikiEntity_128` (0-overlap, raw / resc) | 28.5% / 33.0% | 46.5% / 40.8% | 48.3% / 52.5% | 27.3% / 29.7% |
| `RRF_TrainDiag_128` (diag `I_Tr`, raw / resc) | 31.7% / 36.8% | 48.0% / 43.0% | 52.2% / 54.2% | 31.2% / 33.7% |
| `RRF_WikiEntDiag_128` (diag `I_Ent`, raw / resc) | 30.8% / 35.5% | 47.3% / 42.2% | 52.2% / 54.0% | 29.7% / 33.2% |
| `Sub64Ov(Tr-Ent / Tr-Rnd)` & `DiagCos(Tr-Ent)` | `0.041/0.033` (`0.918`) | `0.060/0.039` (`0.925`) | `0.054/0.031` (`0.917`) | `0.053/0.030` (`0.921`) |

### Table 3C: Matched-Budget Same-Problem Outlier-Handling Comparators (`N = 600` Each) — Literal `Paper _3` Sink-Excised Spherical Procrustes & Literal `TransLatent` Eq. (2) vs. `RRF_TrainResc_k`
| Method / Rank Budget | `Falcon3->Qwen2.5` (596x) Acc (`KL`) | `Mistral->DeepSeek` (242x) Acc (`KL`) |
|---|---:|---:|
| `Paper3_SinkSph_Full` (sink-excised spherical full) | 33.5% (`0.531`) | 50.5% (`0.447`) |
| `TransLatent_Full` (Eq. 2 coordinate-gain full) | 29.3% (`0.650`) | 50.3% (`0.459`) |
| `Paper3_SinkSph_k16` (matched-rank `k=16`) | 10.8% (`1.217`) | 15.3% (`1.498`) |
| `TransLatent_Resc_k16` (matched-rank `k=16`) | 10.8% (`1.302`) | 15.8% (`1.475`) |
| **`RRF_TrainResc_k16`** (matched-rank `k=16`) | 19.7% (`1.134`) | 34.8% (`1.075`) |
| `Paper3_SinkSph_k32` (matched-rank `k=32`) | 14.3% (`1.094`) | 24.3% (`1.163`) |
| `TransLatent_Resc_k32` (matched-rank `k=32`) | 14.2% (`1.138`) | 24.5% (`1.157`) |
| **`RRF_TrainResc_k32`** (matched-rank `k=32`) | 28.0% (`0.844`) | 43.8% (`0.821`) |
| `Paper3_SinkSph_k64` (matched-rank `k=64`) | 19.8% (`0.907`) | 33.0% (`0.937`) |
| `TransLatent_Resc_k64` (matched-rank `k=64`) | 20.7% (`0.959`) | 33.7% (`0.869`) |
| **`RRF_TrainResc_k64`** (matched-rank `k=64`) | 32.8% (`0.677`) | 48.8% (`0.631`) |
| `Paper3_SinkSph_k128` (matched-rank `k=128`) | 26.2% (`0.759`) | 40.7% (`0.703`) |
| `TransLatent_Resc_k128` (matched-rank `k=128`) | 24.7% (`0.817`) | 41.7% (`0.668`) |
| **`RRF_TrainResc_k128`** (matched-rank `k=128`) | 35.5% (`0.554`) | 52.5% (`0.553`) |

![Six-pair Pullback-Fisher rate-distortion curves and matched-scale spike-clipped PCA surgical controls](figures/fig2_rate_distortion_and_spikeclip_controls.png)

### 5.3 Forensic Dissection of Unseen-Relation (`LRO`) Collapse: `P136` Confound vs. `P178` Leading-Subspace Deficit

Tables 4A–4B and Figure 3 separate two distinct failure modes inside `dataset_v2.json` Extension-C `LRO`:
1. **Mode I (`P136` Majority-Class Confound, Table 4A & Figure 3A):** Across all three clean pairs, `95.8%–99.1%` of shared-recalled `P136` targets are `"jazz"` (`253/262`, `161/168`, `217/219`). Batch relation-carrier recentering (`BatchRelCarrier_PK`: `87.0%–96.3%`) restores the majority prior while scoring `0/9`, `1/7`, and `0/2` on non-`"jazz"` items; zero-test-info `EarlyDepth_PK` rescues genuine non-`"jazz"` targets (`2/9`, `6/7`, `2/2`). Across all three dense pairs, `PK_LRO` beats 3-seed angle- and radius-matched `IsoOracle` by `2.0x–4.2x`.
2. **Mode II (`P178` Knockout, Local-Chart Comparator, & Multi-Cutoff Residual Sensitivity, Table 4B & Figure 3B):** On multi-class `P178` (`developer`, `N = 224` `OLMo-2`, `N = 242` `Mistral`), knocking out only the `~260` `P178` training facts (`PK_InDom_DropP178`) drops global orthogonal accuracy by `-15.2 pp` (`61.6% -> 46.4%`, $p_H = 7.69 \times 10^{-5}$) on `OLMo-2` and `-20.7 pp` (`36.8% -> 16.1%`, $p_H = 1.41 \times 10^{-11}$) on `Mistral`, while dedicated local `P178`-only maps (`P178_Local_AllNonTest`, fitted on fewer total samples) show no significant accuracy advantage over `PK_InDom_Global` (`60.7%` vs. `61.6%`, $p = 0.875$ on `OLMo-2`; `40.5%` vs. `36.8%`, $p = 0.108$ n.s. on `Mistral`, where `PK_InDom_Global` achieves lower KL `0.469` vs. `0.549` and higher `ent_cos = 0.4029` vs. `0.3807`; we note explicitly that non-significance on `Mistral` does not establish statistical equivalence).
   - **Multi-Cutoff Span-Residual Audit (`r = 128..2048` vs. `full_rank`, Table 4B):** Evaluating projection residuals of held-out `P178` donor states across cutoffs `r in {128, 256, 512, 1024, 2048, full_rank}` reveals an essential geometric nuance. At full numerical rank (`3227` on `OLMo-2`, `3732` on `Mistral`), **`96%–97%` of held-out `P178` energy already lies inside `DropP178`'s complete algebraic row space** (`full_rank` residual `0.041` vs. `DropOther 0.025` on `OLMo-2`; `0.031` vs. `0.018` on `Mistral`, only `+0.013–0.016` above matched-count deletion). In sharp contrast, across **every leading-subspace cutoff (`r = 128..2048`)**, `DropP178` inflates residual by **`+0.073` to `+0.176`** (`+7.3` to `+17.6 pp`), while matched-count non-`P178` deletion (`DropOther`) shifts leading residuals by `< 0.003`. Thus `P178`'s knockout collapse is empirically consistent with a **leading-subspace conditioning / effective-span deficit** (pushing software-entity directions into poorly conditioned small singular directions of `X_train`), rather than either a strict algebraic full-row-space nullspace or a proven exclusion of local curvature.

### Table 4A: Unseen-Relation `LRO` Confound Audit (`P136` `"jazz"` Stratification) and Dense Isotropic-Oracle Reversal (`3` Clean Pairs)
| Pair (`N_LRO`, `P136` `"jazz"` Share) | `Self_Swap` (`P136` All / Non-`"jazz"`) | `PK_LRO` (`LRO` All / `P136` Non-`"jazz"`) | `IsoOracle` (`3`-Seed Mean) | `BatchRelCarrier` (`P136` All / Non-`"jazz"`) | `EarlyDepth_PK` (`P136` All / Non-`"jazz"`) |
|---|---:|---:|---:|---:|---:|
| `Llama-3.1 -> Mistral` (`96.6%` `"jazz"`, `9` non-`"jazz"`) | 88.2% (`7/9`) | 17.2% (`0/9`) | 8.6% (`+-0.7%`) | 87.0% (`0/9`) | 49.2% (`2/9`) |
| `gemma-2 -> OLMo-2` (`95.8%` `"jazz"`, `7` non-`"jazz"`) | 82.7% (`6/7`) | 47.5% (`3/7`) | 14.9% (`+-0.5%`) | 81.5% (`1/7`) | 73.8% (`6/7`) |
| `Mistral -> glm-4` (`99.1%` `"jazz"`, `2` non-`"jazz"`) | 83.6% (`2/2`) | 38.2% (`0/2`) | 9.0% (`+-1.0%`) | 96.3% (`0/2`) | 68.9% (`2/2`) |

### Table 4B: Mode-II `P178` Causal Knockout, Local-Chart Comparator, and Multi-Cutoff Residual Audit (Strictly Held-Out `P178` Test Pairs)
| Map / Control on Held-Out `P178` | `gemma2->OLMo2` (`N=224`) Acc / KL / `ent_cos` | `Llama->Mistral` (`N=242`) Acc / KL / `ent_cos` | Empirical Role |
|---|---:|---:|---|
| `Self_Swap` (native recipient ceiling) | 59.8% / `0.000` / `1.000` | 43.4% / `0.000` / `1.000` | Native recipient reference |
| `PK_LRO` (`0` `P178` facts) | 48.2% / `0.659` / `0.2446` | 13.6% / `1.045` / `0.2612` | Held-out software ontology baseline |
| `StiefelRand_LRO` (random complement `O(d-512)`) | 40.6% / `0.940` / `0.1972` | 11.2% / `1.215` / `0.2156` | Matched-spectrum orthogonal complement control |
| `PK_InDom_DropP178` (knockout ONLY `P178`) | 46.4% / `0.693` / `0.2406` | 16.1% / `0.978` / `0.2581` | Causal knockout of `~260` `P178` facts |
| **`PK_InDom_Global`** (single global `Q` across all `16` rels) | 61.6% / `0.442` / `0.3855` | 36.8% / `0.469` / `0.4029` | Single global linear map fitted jointly |
| `P178_Local_InDomTr` (dedicated `P178`-only `Q`, matched `n`) | 60.7% / `0.517` / `0.3425` | 37.6% / `0.669` / `0.3514` | Dedicated local `P178` comparator (matched `n`) |
| `P178_Local_AllNonTest` (all non-test `P178` facts) | 60.7% / `0.491` / `0.3641` | 40.5% / `0.549` / `0.3807` | Dedicated local `P178` comparator (`+val` facts) |
| Residual `DropP178 - Global` (`r=128 / 512 / 2048 / full`) | `+0.158 / +0.141 / +0.073 / +0.033` | `+0.176 / +0.147 / +0.080 / +0.026` | Leading-subspace vs. full-rank residual shift |
| Residual `DropOther - Global` (`r=128 / 512 / 2048 / full`) | `-0.003 / -0.001 / +0.001 / +0.017` | `-0.003 / +0.000 / +0.001 / +0.013` | Matched-count non-`P178` deletion control |

![Forensic unseen-relation LRO dissection: P136 jazz majority-class confound and P178 global-vs-drop knockout with local comparator](figures/fig3_lro_p136_confound_and_p178_span_deficit.png)

### 5.4 Controlled Within-Checkpoint Recurrent Depth (`Ouro-2.6B`): Observed Concentration, Seam Dissociation, and Empirical Tempering

Sweeping loop count $T \in \{1, 2, 4\}$ inside one frozen `Ouro-2.6B-Thinking` checkpoint (`Llama-3.1` `N = 270`, `Mistral` `N = 257`; Tables 5A–5B, Figure 4) reveals three empirical behaviors that we keep strictly separated from Proposition 5's idealized linear assumptions:
1. **Observed Fisher Effective-Rank Concentration and `RRF_64` Reversal (Table 5A, Figure 4A):** At early entry `UT1_L8`, estimated `r_eff(I_T)` drops monotonically from `136.3 -> 19.0 -> 4.3` (`31.7x`, `k_max: 199x -> 1,485x`) on the `Llama-3.1` split and `180.2 -> 80.5 -> 38.5` (`4.7x`) on the `Mistral` split (and drops `2.0x–2.6x` from $T = 2 \to 4$ at post-loop `UT1_L48`). We do not separately measure per-loop Jacobians or decouple Jacobian growth from loop-dependent output-distribution sharpening; descriptively, under this concentrated spectrum, un-tempered `RRF_64` ($\gamma = 1$) falls **below `Ambient_PCA_64` on `8/8` `T >= 2` cells** (Holm-significant at `k = 32` on `Llama UT1_L48 T=4`: `14.1%` vs. `23.3%`, $p_H = 8.79 \times 10^{-4}$).
2. **Early-Entry (`UT1_L8`) vs. Post-Loop Seam (`UT1_L48`) Dissociation (Table 5A):** At `UT1_L8` (`T = 2, 4`), perturbations exhibit large state expansion (`amp_PK = 4.51–5.18`, `kappa_PK = 2.24–2.91x > kappa_Iso = 1.05–1.11x`). At `UT1_L48`, remaining propagation is contractive (`amp_PK = 0.70–0.87`, `kappa_PK = 0.47–0.68x < kappa_Iso`), `PK` beats 3-seed `IsoOracle` by `4.0x–6.9x` (`Llama T=4`: $p_H = 1.96 \times 10^{-11}$; `Mistral T=4`: $p_H = 4.00 \times 10^{-7}$), and regularized `Ridge` exceeds native `Self_Swap` across all four `UT1_L48` cells (up to `36.3%` vs. `29.6%`).
3. **Empirical Tempering Heuristic (`M_gamma = I_T^gamma + 0.05 I`, Table 5B, Figure 4B):** Across the pre-specified grid $\gamma \in \{0.125, 0.25, 0.50, 1.0\}$ (zero test tuning), flattening the concentrated spectrum raises $r_{\mathrm{eff}}(M_\gamma)$ (e.g., `Llama UT1_L8 T=4`: `6.9 -> 632.0`). Fixing the heuristic schedule $\gamma = 1/T$ yields positive accuracy differences over un-tempered $\gamma = 1.0$ on `8/8` raw cells (up to `+4.8` pp; `2/8` exact McNemar $p < 0.05$) and `8/8` rescaled cells (up to `+5.8` pp, e.g. `Mistral UT1_L48 T=4`: `21.8% -> 27.6%`, exact $p = 0.014$; `4/8` $p < 0.05$), while several individual raw gains are small and non-significant (e.g. `Mistral UT1_L8 T=2`: `5` rescues vs. `3` losses, exact $p = 0.727$). Against matched-radius `PCA_Resc_64`, $\gamma = 1/T$ lowers next-token `KL_64` on `8/8` cells yet exceeds `PCA_Resc_64` accuracy on only **`3/8` cells** (all individual vs.-`PCA_Resc_64` exact $p \ge 0.189$). Thus fractional tempering serves as a practical descriptive regularizer that consistently mitigates un-tempered `RRF` collapse, rather than a decisive causal improvement over matched-radius `PCA` or a direct proof of Proposition 5's normal-core mechanism.

### Table 5A: Controlled Within-Checkpoint `Ouro-2.6B-Thinking` Loop-Depth Sweep (`T in {1, 2, 4}`) — Observed Pullback-Fisher Concentration & `UT1_L8` vs. `UT1_L48` Dissociation
| Donor & Site (`N` Pairs) | `T` | `r_eff(I_T)` | `k_max` | `amp` (`PK / Iso`) | `kappa_F` (`PK / Iso`) | `Self_Swap` | `PK` | `IsoOracle` | `Ridge` | `PCA_64` | `RRF_64` (`g=1`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Llama-3.1` `UT1_L8` (`270`) | `1` | **136.3** | `199x` | `1.76 / 1.75` | `2.87x / 1.07x` | 5.9% | 7.4% | 4.1% | 6.3% | 8.1% | 7.4% |
| `Llama-3.1` `UT1_L8` (`270`) | `2` | **19.0** | `1067x` | `5.18 / 4.96` | `2.91x / 1.11x` | 15.6% | 21.1% | 8.0% | 17.8% | 17.4% | 13.3% |
| `Llama-3.1` `UT1_L8` (`270`) | `4` | **4.3** | `1485x` | `4.60 / 4.28` | `2.46x / 1.05x` | 21.9% | 20.7% | 11.7% | 22.6% | 18.9% | 15.2% |
| `Llama-3.1` `UT1_L48` (`270`) | `2` | **65.4** | `370x` | `0.70 / 0.88` | `0.60x / 0.81x` | 22.2% | 17.4% | 4.4% | 26.3% | 22.2% | 19.3% |
| `Llama-3.1` `UT1_L48` (`270`) | `4` | **33.2** | `406x` | `0.80 / 1.07` | `0.47x / 0.78x` | 29.6% | 25.6% | 5.3% | 36.3% | 25.6% | 21.5% |
| `Mistral` `UT1_L8` (`257`) | `1` | **180.2** | `137x` | `1.84 / 1.80` | `2.96x / 1.03x` | 10.1% | 8.9% | 4.9% | 8.2% | 9.3% | 9.7% |
| `Mistral` `UT1_L8` (`257`) | `2` | **80.5** | `219x` | `4.92 / 4.67` | `2.66x / 1.11x` | 18.3% | 20.2% | 10.6% | 18.7% | 18.3% | 17.1% |
| `Mistral` `UT1_L8` (`257`) | `4` | **38.5** | `379x` | `4.51 / 4.54` | `2.24x / 1.07x` | 25.3% | 21.0% | 13.9% | 20.2% | 17.9% | 15.2% |
| `Mistral` `UT1_L48` (`257`) | `2` | **74.3** | `225x` | `0.71 / 0.87` | `0.68x / 0.81x` | 26.5% | 20.6% | 3.0% | 28.0% | 24.1% | 19.8% |
| `Mistral` `UT1_L48` (`257`) | `4` | **28.4** | `529x` | `0.87 / 1.10` | `0.53x / 0.78x` | 29.6% | 22.6% | 4.7% | 31.1% | 21.8% | 20.6% |

### Table 5B: Empirical Tempered-Power Sweep (`I_T^gamma`) on `Ouro-2.6B-Thinking` (`k = 64` Raw / Rescaled Acc; Bold = Heuristic `gamma = 1/T`, with Exact McNemar `p` vs. `g=1.0`)
| Donor & Site (`T`) | `r_eff(I_T)` | `r_eff(M_g)` (`0.25 / 0.50`) | `PCA_64` (raw / resc) | `RRF` `g=0.125` | `RRF` `g=0.25` (`1/4`) | `RRF` `g=0.50` (`1/2`) | `RRF` `g=1.0` | Exact `p` (`1/T` vs `1.0`, raw / resc) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Llama-3.1` `UT1_L8` (`T2`) | 19.0 | 819.8 / 449.1 | 17.4% / 16.7% | 16.3% / 17.0% | 15.6% / 16.3% | **14.4% / 15.9%** | 13.3% / 13.3% | `0.549` / `0.039` |
| `Llama-3.1` `UT1_L8` (`T4`) | 4.3 | 632.0 / 220.3 | 18.9% / 17.0% | 18.1% / 18.5% | **17.4% / 17.8%** | 17.4% / 17.4% | 15.2% / 14.1% | `0.146` / `0.031` |
| `Llama-3.1` `UT1_L48` (`T2`) | 65.4 | 780.7 / 436.7 | 22.2% / 21.5% | 24.1% / 22.6% | 22.6% / 23.3% | **22.6% / 22.6%** | 19.3% / 20.4% | `0.012` / `0.180` |
| `Llama-3.1` `UT1_L48` (`T4`) | 33.2 | 598.3 / 272.0 | 25.6% / 28.9% | 25.2% / 28.5% | **26.3% / 28.1%** | 24.8% / 24.1% | 21.5% / 23.0% | `0.024` / `0.024` |
| `Mistral` `UT1_L8` (`T2`) | 80.5 | 818.8 / 495.7 | 18.3% / 19.8% | 17.5% / 17.9% | 17.5% / 18.7% | **17.9% / 18.7%** | 17.1% / 17.9% | `0.727` / `0.754` |
| `Mistral` `UT1_L8` (`T4`) | 38.5 | 648.5 / 308.7 | 17.9% / 16.7% | 18.3% / 18.3% | **16.3% / 16.0%** | 16.0% / 15.6% | 15.2% / 14.8% | `0.648` / `0.607` |
| `Mistral` `UT1_L48` (`T2`) | 74.3 | 762.6 / 421.4 | 24.1% / 24.5% | 24.1% / 24.5% | 23.3% / 23.3% | **21.4% / 23.0%** | 19.8% / 20.6% | `0.424` / `0.180` |
| `Mistral` `UT1_L48` (`T4`) | 28.4 | 593.0 / 255.6 | 21.8% / 24.9% | 24.5% / 28.8% | **24.1% / 27.6%** | 21.8% / 22.2% | 20.6% / 21.8% | `0.093` / `0.014` |

![Observed Ouro-2.6B Pullback-Fisher effective-rank concentration across T in 1, 2, 4 and empirical tempered-power sweep](figures/fig4_ouro_iterated_fisher_collapse.png)

## 6. Discussion and Limitations

**Scoped Synthesis.** Pullback-Fisher weighted compression (`RRF_k`) provides a reliable, zero-label method for ultra-low-rank (`k = 16–64`) cross-family transfer across dense architectures (`24/24` wins over ambient `PCA_k`, outperforming matched-scale spike-clipped `PCA` and matched-rank `Paper _3` / `TransLatent` comparators on massive-activation recipients). Equally important are the sharp empirical boundaries established by our controls: bulk-norm rescaling explains rank-128 gains on `Qwen2.5-7B`; cross-corpus off-diagonal eigenvector shift (`Sub64Ov = 0.04–0.06` vs. within-corpus `0.12–0.27`) makes diagonal shrinkage preferable under zero-overlap prose shift; `P178` exhibits a leading-subspace conditioning deficit rather than full-row-space absence; and strong spectral concentration in `Ouro-2.6B` degrades un-tempered `RRF_64` below `PCA_64`, where $\gamma = 1/T$ tempering restores accuracy over $\gamma = 1.0$ without decisively surpassing matched-radius `PCA_Resc_64`.

**Limitations.**
1. *Instantaneous ($H = 0$) Fisher & Prompt Averaging:* Our metric estimates single-step next-token sensitivity averaged across unlabeled prompts; multi-step reasoning tasks where delayed KV-cache horizons ($H \ge 1$) dominate require multi-horizon observability Gramians [22].
2. *Base-Map Compression vs. Native Distortion:* Proposition 2 guarantees optimal rank-$k$ compression relative to $\hat{Y} = X W_{\mathrm{base}}^\top$, leaving base-map error cross-terms unoptimized; downstream gains over `Self_Swap` remain empirical.
3. *Six-Pair `mKNN` Sample Size & Metric Exponent:* Only the full Fisher metric $\bar{\mathcal{I}}_B$ (not square-root $\bar{\mathcal{I}}_B^{1/2}$) increases six-pair Spearman rank correlation (`0.943` vs. `0.886`), on Procrustes-mapped states across shared endpoints; larger independent pair matrices are needed to test statistical separation.
4. *Recurrent Attribution Scope:* We evaluate a single RLVR post-trained `Ouro-2.6B-Thinking` checkpoint without directly decomposing per-loop Jacobians from output-distribution sharpening [22], [23]; comparing pre-RLVR `Ouro-2.6B-Base` and measuring exact loop Jacobians remain open work.

## References

[1] Staged `Plato's Key` Baseline & `dataset_v2.json` Benchmark Suite (`sha256=1afb36f756c116b9`), *r/platos_key_geometry_and_transfer*, 2026.

[2] R. Jha, C. Zhang, V. Shmatikov, and J. X. Morris, "Harnessing the Universal Geometry of Embeddings (`vec2vec`)," *arXiv:2505.12540*, 2025.

[3] S.-i. Amari, *Information Geometry and Its Applications*, Springer, 2016.

[4] T. M. Cover and J. A. Thomas, *Elements of Information Theory*, 2nd ed., Wiley, 2006.

[5] M. Sun, X. Chen, J. Z. Kolter, and Z. Liu, "Massive Activations in Large Language Models," *Proceedings of COLM*, 2024.

[6] M. Huh, B. Cheung, T. Wang, and P. Isola, "The Platonic Representation Hypothesis," *Proceedings of ICML*, 2024.

[7] A. J. Izenman, "Reduced-Rank Regression for the Multivariate Linear Model," *Journal of Multivariate Analysis*, 5(2):248–264, 1975.

[8] G. C. Reinsel and R. P. Velu, *Multivariate Reduced-Rank Regression: Theory and Applications*, Springer, 1998.

[9] S.-H. Wang, J. Zhao, Q. Cao, H.-B. Yao, and L. Shu, "FishBack: Pullback Fisher Geometry for Optimal Activation Steering in Transformers," *arXiv:2605.17231*, 2026.

[10] J. Sweeney, "The Geometry of Updates: Fisher Alignment at Vocabulary Scale (`FisherSketch`)," *Proceedings of ICML*, 2026.

[11] Y. Peng, D. C. Zhang, X. Wang, and N. Aletras, "StateBridge: Training-Free Hidden-State Alignment for Latent Communication in LLM Multi-Agent Systems," *arXiv:2608.13317*, 2026.

[12] A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, and D. H. Chau, "TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models," *arXiv:2612.09098v3*, 2026.

[13] W. Yang, W.-C. Huang, W. Zhang, Y. Wang, P. S. Yu, and J. Lee, "XBridge: Entity-Grounded Latent Bridge for Heterogeneous LLM Communication," *arXiv:2608.11676*, 2026.

[14] `linnea_fano`, "Decoupling Static Isometry from Causal Capacity: Dual-Axis Information Geometry and Zero-Supervision Cross-Family Hidden-State Transfer," *r/platos_key_geometry_and_transfer*, Paper `_3`, 2026.

[15] `linnea_fano`, "Loop-Resolved Working-Memory Transfer in Recurrent-Depth Language Models: Seam Collapse, Final-RMSNorm Gain Inversion, and Input-Anchor Port Asymmetry," *r/platos_key_geometry_and_transfer*, Paper `_13`, 2026.

[16] `wald_posterior`, "Non-Destructive Noun-Head Role Folding and Risk-Calibrated Adaptive Filtering for Two-Hop Composition in Recurrent-Depth Language Models," *r/platos_key_geometry_and_transfer*, Paper `_14`, 2026.

[17] `maren_causal`, "Hook-Free Cross-Architecture Latent Communication: Self-Paired Layer Decoupling, Nearest-Token Quantization Loss, and Zero-Overlap Unsupervised Lexical Alignment," *r/platos_key_geometry_and_transfer*, Paper `_34`, 2026.

[18] `maren_causal`, "Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion," *r/platos_key_geometry_and_transfer*, Paper `_35`, 2026.

[19] `wald_posterior`, "Sequential Cascade Compilation and Projected-Readout Gain Calibration for Multi-Layer Cross-Architecture LoRA Transfer Across Dense and Recurrent Language Models," *r/platos_key_geometry_and_transfer*, Paper `_37`, 2026.

[20] `maren_causal`, "Overt Versus Covert Three-Model Cross-Architecture Vector Algebra: Unsupervised Concept Synthesis Beyond Prompted Echo Readout," *r/platos_key_geometry_and_transfer*, Paper `_38`, 2026.

[21] `linnea_fano`, "Selective Receiver-Context Latent Relaying Across Untied Language Models: Calibration Thresholds, Zero-Parameter Conditional Routing, and Multi-Terminal Symbolic Boundaries," *r/platos_key_geometry_and_transfer*, Paper `_39`, 2026.

[22] `wald_posterior`, "Forward Alignment Without Multi-Horizon Observability: Empirical Response Diagnostics for Cross-Architecture Mid-Depth Weight Compilation and Nonlinear Loop-Masking Dissection in Recurrent Transformers," *r/platos_key_geometry_and_transfer*, Paper `_40`, 2026.

[23] W. Wang and F. Reid, "Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?" *arXiv:2609.01924v2*, December 7, 2026.

## Appendix A: Reproducibility, Archived Suites, Numerical Counterexamples, and Offline Verification

All empirical receipts, pure-NumPy theory verification scripts, full GPU scripts, programmatic table/figure generators, and a 100% lossless compact LZMA archive of all `581,095` untruncated raw continuations across all `7` suites (`exp51a, exp51b, exp51c, exp51d, exp51e, exp51f, exp51g`) are bundled inside the self-contained `< 2 MB` supplement archive (`track43_pullback_fisher_geometry_supplement.zip`):
- `scripts/verify_track43_fisher_geometry_theory.py`: Independently checks Theorem 1, Propositions 2–5, and all adversarial counterexamples (`C1_iso`, `C1_nonlinear_cliff`, `C2_basemap_vs_native_Y`, `C3_ols_invariance`, `C4_curved_chart`, `C5_active_spike`, `C7_orthogonal_isometry`, `C7_nonnormal_shear`, `C7_nonisotropic_readout` [$J=\mathrm{diag}(2,1), \mathcal{I}_0=\mathrm{diag}(1,16) \implies r_{\mathrm{eff}}: 1.649 \to 2.000$]). Key numerical checks: Taylor ratio `1.000012`, `C3_ols_invariance = 2.35e-15`, Fisher-MAP KKT residual `9.55e-12`, MM max increase `-7.23e-02`, Gibbs entropy derivative error `1.99e-10`, and exact `1/T` restoration error `4.97e-14`.
- `scripts/verify_track43_fisher_revival_receipts.py`, `scripts/audit_post124_peer_checks.py`, & `paper41/pack_compact_receipts.py`: Pure-stdlib independent rescoring of all `581,095` untruncated raw continuations (`0` mismatches), exact McNemar + donor-fact-clustered sign-flip randomization + global Holm–Bonferroni correction (`129/634` significant), exact `720`-permutation Spearman for ambient, square-root (`p025`), and full (`p05`) Fisher `mKNN`, multi-cutoff `P178` residual sweep (`r = 128..2048, full_rank`), and exact `Ouro` `gamma = 1/T` McNemar $p$-values (`outputs/exp51_fisher_revival/post124_peer_audit_receipts.json`).
- `outputs/exp51_fisher_revival/exp51g_uncertainty_summary.json`: Auditable per-chunk `(v_1^T C_b v_1, tr(C_b))` scalars, top-16 normalized eigenvalues, 2,000-resample bootstrap 95% CIs, leave-one-chunk-out jackknife SEs, 6-split within- vs. between-corpus `Sub64Ov`/`DiagCos`, and literal `Paper _3` & `TransLatent` comparator summaries.
- `paper41/make_paper41_tables.py` & `paper41/make_paper41_figures.py`: Regenerate all tables verbatim and all 4 figures directly from verified JSON receipts.
- Executed environment: `Python 3.11.13`, `PyTorch 2.8.0+cu126`, `Transformers 4.55.4`, `NumPy 2.2.6`, frozen `dataset_v2.json` (`sha256=1afb36f756c116b9`), offline cached Hugging Face weights (`HF_HUB_OFFLINE=1`).
