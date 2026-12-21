# Moment-Based Spherical Shrinkage, Clamped Multi-Model Hub Decoding, and Risk-Calibrated Unprivileged Transfer Across Language Models

## 1. Problem and Contribution

Prior work on *Plato's Key* [1] showed that a single closed-form orthogonal Procrustes map aligns late-layer entity representations from one language model into early layers of another across architectures, tokenizers, and scales, enabling cross-entity factual swaps and oracle-analyzed rescue of latent ("dark") memories. Subsequent work extended pairwise alignment to shared multi-model coordinate frames: Multi-Way Representation Alignment [2] introduced shared Generalized Procrustes Analysis (GPA) spaces with normalized directional consensus, *TransLatent* [3] constructed one-map-per-model orthogonal frames across dense models for pooled-state continuation and factual transfer, Bagheri [4] contrasted literal identity transplantation ($Q = I$) against mapped compatibility in retrieval models and Pythia-70M checkpoints, and a concurrent community study [5] investigated zero-task orthogonal transfer of procedural operators and multi-hop entity states.

Converting orthogonal alignment into a reliable, unprivileged test-time factual transfer policy—without target labels or donor autoregressive decoding—still faces four practical and methodological gaps:

1. **Uncontrolled regressions under hard replacement:** Replacing a recipient's early activation outright ($h_B \leftarrow s Q h_D$) discards the recipient's own evidence and degrades already-correct predictions, particularly when donors are weaker than the recipient.
2. **Leak-free risk calibration and subject-aware evaluation:** Practical selective intervention requires unprivileged observables, strict separation of feature standardization and threshold-grid construction from calibration data so Fixed-Sequence Learn-Then-Test (LTT) [6] applies without adaptive leakage, subject-clustered uncertainty quantification, and bit-exact reconciliation against matched black-box text routing baselines.
3. **Matched causal component attribution:** Multi-component interventions (shared hub estimation + clamped spherical decoding + continuous shrinkage + geometric–logit gating) must be decomposed via matched factorial ablations—holding gate information fixed across hubs—to identify which components genuinely drive empirical gains rather than attributing decoding or gating improvements to hub estimation.
4. **Cross-family $Q = I$ verification at 7B–8B scale:** Direct causal tests comparing raw and centered $Q = I$ against full-rank $O(d)$ transplantation across matched-dimension 7B–8B model families remain sparse.

Building explicitly on shared orthogonal frames [2], [3], median/spherical Procrustes preprocessing [1], and Fixed-Sequence LTT [6], we assemble, calibrate, and causally isolate an unprivileged test-time transfer pipeline across a 14-model, 9-family open-weight cohort (`dataset_v2.json`, $13{,}852$ single-hop factual queries) on strictly 4-partition subject- and fact-ID-disjoint in-domain splits:

- **Correlated-Noise Spherical Gauss–Markov Moment Model (Section 3.1):** Under an explicit second-order directional moment model on $\mathbb{S}^{d-1}$ with residual correlation $\rho \in (-1, 1)$, we derive the exact closed-form shrinkage weight $\alpha^* \in [0, 1]$ maximizing directional signal-to-noise ratio (SNR), characterizing the unconditionally interior regime $\rho \in (-1, 0]$ and two-sided boundary regime $\rho \in (0, 1)$.
- **Risk-Calibrated Unprivileged Transfer & Bit-Exact Black-Box Reconciliation (Sections 3.3 & 5.1):** Using a single-fit 256-D S-GPA hub ($2M = 28$ Stiefel maps fitted once on the $4{,}133 / 8{,}298$ recipient-independent consensus-recalled training facts) with clamped spherical shrinkage ($\alpha = 0.75$) and `GeoLogit` gating calibrated via split Fixed-Sequence LTT on an untouched 1-fact-per-unique-subject split (`val_cal`, $n = 1{,}520$), our prespecified $\delta = 1\%$ policy improves all **8/8 recipients** on blind test ($+0.29$ to $+2.47$ pp, mean $+1.250$ pp; **6/8 Holm-significant** under subject-clustered paired Wilcoxon, $p_{\mathrm{cl,H}} \le 2.48 \times 10^{-4}$), with observed regressions strictly below $1.00\%$ on **8/8 recipients** on both full test ($0.20\%$–$0.92\%$) and 1-fact-per-subject test ($0.18\%$–$0.92\%$). Unified 14-model decoding yields zero baseline mismatches (`0` discrepancies across all $2{,}075$ validation and $3{,}479$ test queries) against matched single-donor (`BB-Best`) and 13-donor majority (`BB-Maj`) routing.
- **Matched-Gate Causal Component Isolation (Section 5.2):** Holding the `GeoLogit` gate strictly identical across all three single-fit $O(M)$ hubs (`Linear E-GPA`, `E-GPA + Clamped Spherical Decode`, and `S-GPA`) disentangles decoding, gating, shrinkage, and hub estimation cleanly: **query-clamped spherical blending** (`+0.50` pp gated / `+1.77` pp un-gated over linear blending) and **geometric–logit gating** (`+0.14` to `+0.31` pp over `Margin+Ent` across all three hubs) drive the empirical gains, while on clean consensus-recalled entity tokens mean/RMS `E-GPA + Clamped Sph. + GeoLogit` (`+1.426` pp, $0.435\%$ reg) slightly edges `S-GPA + GeoLogit` (`+1.250` pp, $0.524\%$ reg; 7/8 recipients, individual $p \ge 0.073$), whereas `S-GPA` resists severe synthetic $200\times$ activation-spike contamination in a controlled unit-test stress experiment.
- **Matched-Dimension ($d = 4096$) Causal $Q = I$ & Radial Endpoint Audits (Section 5.3):** Across five 7B–8B cross-family pairs ($N = 300$ swaps/pair), direct causal transplantation confirms Bagheri's [4] negative identity-map boundary (`Raw Q=I` $0.67\%$–$1.33\%$, `Centered Q=I` $1.00\%$–$2.33\%$ vs. `Spherical O(d)` $28.67\%$–$33.67\%$ and `Self-Swap` $24.00\%$–$38.00\%$), and $N = 500$ endpoint audits confirm $0.00$ pp deviation between `recip_clamped` and `recip_raw` at $\alpha = 0$.

---

## 2. Related Work and Scientific Distinction

**Cross-model orthogonal alignment and shared coordinate hubs.** Motivated by the Platonic Representation Hypothesis [7], *Plato's Key* [1] demonstrated causal cross-model factual swaps via closed-form Orthogonal Procrustes, with benchmark baselines incorporating median-centered spherical normalization. Multi-Way Representation Alignment [2] developed multi-model shared GPA universes with normalized directional consensus, and *TransLatent* [3] established one-map-per-model shared orthogonal frames with attachment of new models, pooled-state continuation, and factual transfer. Bagheri [4] separated raw $Q = I$ transfer from mapped compatibility in controlled retrieval models and Pythia-70M checkpoints, while a concurrent rStation study [5] analyzed zero-task orthogonal transfer of procedural operators and multi-hop entity states. Rather than claiming independent novelty for shared $O(M)$ hubs, spherical preprocessing, or Fixed-Sequence LTT, our contribution is the **unprivileged, leak-free risk-calibrated combination on single-hop factual recall**, its **matched-gate causal component decomposition**, and its **bit-exact reconciliation against black-box text routing**.

**Factual localization and massive activations.** Causal tracing localizes entity enrichment in early–middle MLP layers and attribute extraction in middle–late attention heads [8], [9], while Sun et al. [10] and Xiao et al. [11] documented extreme residual-stream activation spikes that motivate checking median/spherical versus mean/Frobenius estimators.

**Risk control, routing, and decode-free collaboration.** Learn-Then-Test (LTT) [6] provides distribution-free population risk control under i.i.d. calibration sampling via fixed-sequence testing. Cascading systems [12] route uncertain queries by running full donor autoregressive decoding, whereas *Latent Bridge* (POND) [13] and *XBridge* [14] train neural cross-attention or anchor modules via gradient descent. Using zero trained bridge parameters and avoiding donor autoregressive decoding, we evaluate closed-form shared-hub transfer directly alongside unified black-box routing.

---

## 3. Theory and Methodology

### 3.1 Moment-Based Spherical Gauss–Markov Shrinkage Model

We formulate directional fusion through an explicit second-order moment model on $\mathbb{S}^{d-1}$. For a query $x$, let $z(x) \in \mathbb{S}^{d-1}$ denote a shared latent unit entity direction in the recipient's injection frame $\ell_B$. After centering and unit-sphere projection, model the recipient direction $u_B(x)$ and aligned donor consensus direction $\bar{u}_D(x)$ as

$$
u_B(x) = c_B z(x) + s_B \eta_B(x), \qquad \bar{u}_D(x) = c_D z(x) + s_D \eta_D(x),
$$

where $c_B, c_D \in (0, 1)$, $s_m = \sqrt{1 - c_m^2} > 0$, and $\eta_B, \eta_D \in \mathbb{S}^{d-1}$ are zero-mean unit vectors orthogonal to $z(x)$ with residual correlation $\mathbb{E}[\langle \eta_B, \eta_D \rangle] = \rho \in (-1, 1)$. Define $\mathrm{SNR}_B = c_B^2 / s_B^2 > 0$ and $\mathrm{SNR}_D = c_D^2 / s_D^2 > 0$. For $\alpha \in [0, 1]$, consider the spherical blend

$$
u(\alpha; x) = \frac{(1 - \alpha) u_B(x) + \alpha \bar{u}_D(x)}{\|(1 - \alpha) u_B(x) + \alpha \bar{u}_D(x)\|_2}.
$$

**Theorem 1 (Correlated-Noise Spherical Gauss–Markov Shrinkage).** *For $w = (1-\alpha, \alpha)^\top \in \Delta_1$, define the fused directional signal-to-noise ratio*

$$
\mathrm{SNR}(w) = \frac{(w^\top c)^2}{w^\top \Sigma_\eta w}, \qquad c = \begin{pmatrix} c_B \\ c_D \end{pmatrix}, \quad \Sigma_\eta = \begin{pmatrix} s_B^2 & \rho s_B s_D \\ \rho s_B s_D & s_D^2 \end{pmatrix},
$$

*and let $w_B^* = \frac{c_B}{s_B^2} - \frac{\rho c_D}{s_B s_D}$ and $w_D^* = \frac{c_D}{s_D^2} - \frac{\rho c_B}{s_B s_D}$. Over $\alpha \in [0, 1]$, $\mathrm{SNR}(1-\alpha, \alpha)$ is uniquely maximized by $\alpha^*$:*
1. *(Non-positive correlation, $\rho \in (-1, 0]$.)* *For every $c_B, c_D \in (0, 1)$, $w_B^* > 0$ and $w_D^* > 0$, so the unique maximizer is strictly interior, $\alpha^* = w_D^* / (w_B^* + w_D^*) \in (0, 1)$, achieving*
   $$
   \mathrm{SNR}(\alpha^*) = \mathrm{SNR}_B + \frac{(\sqrt{\mathrm{SNR}_D} - \rho \sqrt{\mathrm{SNR}_B})^2}{1 - \rho^2} > \max(\mathrm{SNR}_B, \mathrm{SNR}_D).
   $$
2. *(Positive correlation, $\rho \in (0, 1)$.)* *The unique constrained maximizer is*
   $$
   \alpha^* = \begin{cases} 0 & \text{if } \sqrt{\mathrm{SNR}_D} \le \rho \sqrt{\mathrm{SNR}_B}, \\ 1 & \text{if } \sqrt{\mathrm{SNR}_B} \le \rho \sqrt{\mathrm{SNR}_D}, \\ \dfrac{w_D^*}{w_B^* + w_D^*} \in (0, 1) & \text{if } \rho \sqrt{\mathrm{SNR}_B} < \sqrt{\mathrm{SNR}_D} < \rho^{-1} \sqrt{\mathrm{SNR}_B}, \end{cases}
   $$
   *strictly dominating $\max(\mathrm{SNR}_B, \mathrm{SNR}_D)$ on the interior band and strictly degrading below $\mathrm{SNR}_B$ for all $\alpha > 0$ whenever $\sqrt{\mathrm{SNR}_D} \le \rho \sqrt{\mathrm{SNR}_B}$.*

*Proof.* Because $\rho \in (-1, 1)$ and $s_B, s_D > 0$, $\Sigma_\eta \succ 0$. Writing $\tilde{w} = \Sigma_\eta^{1/2} w$ and $\tilde{c} = \Sigma_\eta^{-1/2} c$, Cauchy–Schwarz gives $\mathrm{SNR}(w) = (\tilde{w}^\top \tilde{c})^2 / \|\tilde{w}\|_2^2 \le c^\top \Sigma_\eta^{-1} c = \mathrm{SNR}_B + (\sqrt{\mathrm{SNR}_D} - \rho\sqrt{\mathrm{SNR}_B})^2 / (1-\rho^2)$, with equality iff $w \propto \Sigma_\eta^{-1} c = (1-\rho^2)^{-1}(w_B^*, w_D^*)^\top$. Factoring $s_B^{-1}, s_D^{-1} > 0$ gives $w_B^* = s_B^{-1}(\sqrt{\mathrm{SNR}_B} - \rho\sqrt{\mathrm{SNR}_D})$ and $w_D^* = s_D^{-1}(\sqrt{\mathrm{SNR}_D} - \rho\sqrt{\mathrm{SNR}_B})$. For $\rho \le 0$ both are strictly positive; for $\rho \in (0, 1)$ strict quasiconcavity on the positive orthant clamps the maximizer to $\{0, 1\}$ outside the open band $\rho\sqrt{\mathrm{SNR}_B} < \sqrt{\mathrm{SNR}_D} < \rho^{-1}\sqrt{\mathrm{SNR}_B}$. $\square$

**Scope of Theorem 1.** Theorem 1 characterizes directional moment SNR on $\mathbb{S}^{d-1}$; it does *not* guarantee improvements in discrete next-token decoding accuracy, which also depends on recipient readout nonlinearity and radial scaling. Moreover, in our experiments we fix $\alpha = 0.75$ as a prespecified interior shrinkage constant rather than estimating $(c_B, c_D, \rho)$ per query to realize $\alpha^*$, and we compare $\alpha = 0.75$ directly against hard replacement ($\alpha = 1.00$) in both un-gated and risk-gated regimes.

### 3.2 Single-Fit $O(M)$ Shared Hubs (`S-GPA` vs. `E-GPA`) and Clamped Spherical Decoding

Following multi-way shared GPA frames [2], [3], we align an $M = 14$ model cohort into a shared $d_{\mathrm{hub}} = 256$-dimensional space using **$2M = 28$ Stiefel maps total** (never refitting per recipient). To exclude unlearned or hallucinated training states while remaining strictly recipient-independent, all hubs and pairwise maps are fitted on the **consensus-recalled training subset** $\mathcal{D}_{\mathrm{train}}^{\mathrm{cons}}$ ($N_{\mathrm{fit}} = 4{,}133$ of $8{,}298$ training facts recalled correctly by $\ge 7/14$ models under unified greedy decoding, bundled explicitly in the supplement).

**Spherical GPA (`SphericalGPASpace`, `src/platonic_bayes/spherical_gpa.py`):**
1. *Shared donor consensus:* For every model $m \in \{1, \dots, M\}$ at its canonical late donor layer $\ell_m^{\mathrm{don}}$ ($\sim 65\%$ depth), compute coordinate-wise median $\tilde{\mu}_m^{\mathrm{don}} = \mathrm{median}_i(h_m^{\mathrm{don}}(x_i))$ and unit directions $\tilde{u}_m^{\mathrm{don}}(x) = \mathrm{normalize}(h_m^{\mathrm{don}}(x) - \tilde{\mu}_m^{\mathrm{don}})$. Initialize $Z^{(0)} = \mathrm{normalize}(\tilde{U}_{\mathrm{ref}} V_{\mathrm{ref}})$ from the top-$256$ right singular vectors of `Llama-3.1-8B`. For up to 15 alternating iterations (tolerance $\|Z^{(t+1)} - Z^{(t)}\|_F / \sqrt{N_{\mathrm{fit}}} < 10^{-5}$): compute full-SVD Stiefel maps $Q_m^{\mathrm{don}} = \arg\max_{Q Q^\top = I_{256}} \mathrm{tr}(Q^\top Z^{(t)\top} \tilde{U}_m^{\mathrm{don}}) \in \mathbb{R}^{256 \times d_m}$ (archived max $\|Q Q^\top - I_{256}\|_F = 4.00 \times 10^{-5}$ across all donor and recipient maps), and update $Z^{(t+1)}_i = \mathrm{normalize}(\frac{1}{M}\sum_{m=1}^{M} \mathrm{normalize}(\tilde{u}_{m,i}^{\mathrm{don}} (Q_m^{\mathrm{don}})^\top))$.
2. *Recipient decoders:* For each recipient $B$ at its early injection layer $\ell_B^{\mathrm{rec}}$ ($\sim 25\%$ depth), compute $\tilde{\mu}_B^{\mathrm{rec}}$, median centered norm $\tilde{r}_B^{\mathrm{rec}}$, and a single Stiefel map $Q_B^{\mathrm{rec}} \in \mathbb{R}^{256 \times d_B}$ aligning $\tilde{U}_B^{\mathrm{rec}}$ to $Z^*$.
3. *Inference without self-inclusion and query-clamped spherical decoding (`recip_clamped`):* For recipient $B$, only the other $|\mathcal{P}| = 13$ donors (or the 3 small base donors `SB`, reusing the exact same fitted hub) map into the hub via $z_A(x) = \mathrm{normalize}(\tilde{u}_A^{\mathrm{don}}(x)(Q_A^{\mathrm{don}})^\top)$, yielding $\bar{z}_{-B}(x) = \frac{1}{|\mathcal{P}|}\sum_{A \in \mathcal{P}} z_A(x)$, resultant length $\bar{R}_{-B}(x) = \|\bar{z}_{-B}(x)\|_2$, and decoded direction $\bar{u}_{-B \to B}(x) = \mathrm{normalize}(\bar{z}_{-B}(x) Q_B^{\mathrm{rec}} / \bar{R}_{-B}(x))$. Fusion applies query-clamped radial decoding:
   $$
   r_{\mathrm{out}}(x) = \mathrm{clip}\!\left(\|h_B(x) - \tilde{\mu}_B^{\mathrm{rec}}\|_2,\; 0.25\,\tilde{r}_B^{\mathrm{rec}},\; 3.0\,\tilde{r}_B^{\mathrm{rec}}\right), \qquad \hat{h}_B(x; \alpha) = \tilde{\mu}_B^{\mathrm{rec}} + r_{\mathrm{out}}(x)\,\mathrm{normalize}\!\big((1 - \alpha)\tilde{u}_B^{\mathrm{rec}}(x) + \alpha \bar{u}_{-B \to B}(x)\big).
   $$

**Matched $O(M)$ Euclidean-GPA baseline (`EuclideanGPASpace`) and matched geometric observables.** To separate hub estimation from decoding geometry and gating information cleanly, we fit an identically structured single-fit 256-D Euclidean GPA hub across the exact same 14 models and $4{,}133$ training facts, replacing coordinate medians and per-sample unit normalization with sample means $\bar{\mu}_m$ and global Frobenius RMS scaling $s_m = (\frac{1}{N_{\mathrm{fit}}}\sum_i \|h_{m,i} - \bar{\mu}_m\|_2^2)^{1/2}$. We evaluate **both** its native linear blend $(1-\alpha)h_B + \alpha \hat{h}_{B,\mathrm{EGPA}}$ (`egpa_om_lin`) and the identical query-clamped spherical decoding blend (`egpa_om_sph`), and we extract matched geometric observables $(\bar{R}_{-B}^{\mathrm{E}}, \Delta_\theta^{\mathrm{E}})$ from unit-normalized donor/recipient embeddings inside the Euclidean hub so that `egpa_om_lin`, `egpa_om_sph`, and `sgpa_om_a75` are compared under the **exact same `Margin+Ent` and `GeoLogit` gates**. We additionally benchmark leave-recipient-out S-GPA (`sgpa_loo_a75`, $O(M^2)$ refitting) and direct $O(M^2)$ pairwise spherical consensus (`pair_a75`, $182$ pairwise maps).

### 3.3 Split-Sample Fixed-Sequence LTT Calibration and `GeoLogit` Gating

For any hub, we compute four unprivileged observables (requiring zero donor autoregressive decoding): recipient baseline top-2 logit margin $m_B(x) = \ell_{(1)}(x) - \ell_{(2)}(x)$, first-token predictive entropy $H(p_B(x))$, inter-donor spherical resultant length $\bar{R}_{-B}(x)$, and recipient–hub angular discrepancy $\Delta_\theta(x) = 1 - \langle \hat{z}_B^{\mathrm{rec}}(x), \hat{z}_{-B}(x)\rangle$.

To eliminate adaptive split leakage and repeated-subject dependence during calibration, we partition the subject-disjoint validation split $\mathcal{D}_{\mathrm{val}}$ ($2{,}075$ facts across $2{,}027$ unique subjects) deterministically by subject hash (`int(sha256(subject)) % 4 == 0`):
- **Frozen development split $\mathcal{D}_{\mathrm{dev}}$ ($507$ unique subjects, $521$ facts):** Exclusively computes feature means/standard deviations $(\hat{\mu}_{\mathrm{dev}}, \hat{\sigma}_{\mathrm{dev}})$ for
  $$
  S_{\mathrm{GeoLogit}}(x) = 0.5\big(-z_{\mathrm{dev}}(m_B(x)) + z_{\mathrm{dev}}(H(p_B(x)))\big) + 0.35\big(z_{\mathrm{dev}}(\bar{R}_{-B}(x)) + z_{\mathrm{dev}}(\Delta_\theta(x))\big),
  $$
  constructs the fixed descending 25-point candidate grid $\Lambda = \{\tau_1 > \dots > \tau_{25}\}$ (quantiles $0.99 \to 0.45$ on $\mathcal{D}_{\mathrm{dev}}$), and selects the best single donor for black-box routing (`BB-Best`). We compare four nested gates on the exact same split: `Margin`, `Margin+Ent`, `GeoOnly`, and `GeoLogit`.
- **Untouched 1-fact-per-subject calibration split $\mathcal{D}_{\mathrm{cal}}$ ($n_{\mathrm{cal}} = 1{,}520$ distinct subjects):** Used solely for Fixed-Sequence LTT calibration (`calibrate_fixed_sequence_ltt(..., selection_rule="least_restrictive")`).

**Proposition 1 (Split-Sample Fixed-Sequence Population Risk Control [6]).** *Condition on $\mathcal{D}_{\mathrm{train}}$ and $\mathcal{D}_{\mathrm{dev}}$, fixing the score $S(\cdot)$ and descending grid $\tau_1 > \dots > \tau_{25}$. Suppose calibration observations $(X_i)_{i=1}^{n_{\mathrm{cal}}} \in \mathcal{D}_{\mathrm{cal}}$ are drawn i.i.d. from the subject-level target distribution. Let $L_i(\tau) = \mathbf{1}[S(X_i) \ge \tau \wedge y_i^{\mathrm{base}} = 1 \wedge y_i^{\mathrm{int}} = 0]$ and $R(\tau) = \mathbb{E}[L(\tau)]$. Testing $H_j : R(\tau_j) > \delta$ sequentially from $j = 1$ to $25$ at level $\alpha_{\mathrm{conf}} = 0.05$ via the exact one-sided Clopper–Pearson upper bound $U_{\mathrm{CP}}(\sum_i L_i(\tau_j), n_{\mathrm{cal}}; \alpha_{\mathrm{conf}}) \le \delta$, stopping at the first failure $j_{\mathrm{stop}}$ to form $\hat{\Lambda}_{\mathrm{valid}} = \{\tau_1, \dots, \tau_{j_{\mathrm{stop}}-1}\}$, and setting $\hat{\tau}(\delta) = \min \hat{\Lambda}_{\mathrm{valid}}$ (or $+\infty$ if $\hat{\Lambda}_{\mathrm{valid}} = \emptyset$), with $I(x) = \mathbf{1}[\hat{\tau}(\delta) < \infty \wedge S(x) \ge \hat{\tau}(\delta)]$, satisfies $\mathbb{P}_{\mathcal{D}_{\mathrm{cal}}}(R(\hat{\tau}(\delta)) \le \delta \mid \mathcal{D}_{\mathrm{train}}, \mathcal{D}_{\mathrm{dev}}) \ge 1 - \alpha_{\mathrm{conf}}$ for each calibrated policy.*

*Proof.* Conditional on $(\mathcal{D}_{\mathrm{train}}, \mathcal{D}_{\mathrm{dev}})$, each $K_j = \sum_{i=1}^{n_{\mathrm{cal}}} L_i(\tau_j) \sim \mathrm{Binomial}(n_{\mathrm{cal}}, R(\tau_j))$ under i.i.d. sampling, making $U_{\mathrm{CP}}(K_j, n_{\mathrm{cal}}; \alpha_{\mathrm{conf}}) \le \delta$ an exact level-$\alpha_{\mathrm{conf}}$ test of $H_j$. Because the testing sequence is fixed prior to inspecting $\mathcal{D}_{\mathrm{cal}}$, Fixed-Sequence Testing [6] controls $\mathbb{P}(\exists \tau \in \hat{\Lambda}_{\mathrm{valid}} : R(\tau) > \delta) \le \alpha_{\mathrm{conf}}$ without multiplicity penalty; since $R(+\infty) = 0 \le \delta$, the guarantee holds unconditionally on the $+\infty$ fallback. $\square$

**Scope of Proposition 1 and subject-clustered inference.** Proposition 1 provides a per-policy *population*-risk guarantee conditional on i.i.d. sampling; selecting 1 fact per unique subject in $\mathcal{D}_{\mathrm{cal}}$ eliminates repeated-subject clustering within calibration, though it does not by itself establish i.i.d. exchangeability of benchmark items, nor does a population guarantee imply that every finite test-set realization will fall below $\delta$. Because the full test split $\mathcal{D}_{\mathrm{test}}$ contains $3{,}479$ facts across $3{,}378$ unique subjects ($97.1\%$ unique; mean $1.030$ facts/subject), we report **both** full fact-weighted test regression rate and strictly **1-fact-per-unique-subject test regression rate** ($n = 3{,}378$), and we use **subject-clustered bootstrap 95% CIs ($B = 4{,}000$) and Holm-adjusted paired subject-cluster Wilcoxon signed-rank tests** as our primary significance tests.

---

## 4. Experimental Setup and Unified Bit-Exact Protocol

**Cohort and archived provenance metadata.** We evaluate all 14 open-weight models across 9 families (`Llama-3.1-8B`, `Llama-3.2-3B`, `Mistral-7B-v0.3`, `gemma-2-9b`, `OLMo-2-1124-7B`, `deepseek-llm-7b-base`, `Falcon3-7B-Base`, `glm-4-9b`, `granite-3.1-2b-base`, `Qwen2.5-1.5B`, `Qwen2.5-7B`, `Qwen2.5-7B-Instruct`, `Qwen3-1.7B`, `Qwen3-8B`). Archived provenance metadata in `provenance_manifest.json` pins software versions (`python 3.11`, `torch 2.8.0+cu126`, `transformers 4.55.4`, `numpy`, `scipy`), Hugging Face repository IDs, `config.json` SHA-256 hashes, and 64-hex SHA-256 digests of all weight shards (`*.safetensors` and `pytorch_model*.bin`) for all 14/14 models. Every experiment uses the exact same harmonized canonical donor ($\sim 65\%$ depth) and recipient ($\sim 25\%$ depth) layer indices (`scripts/reproduce_paper1_gpu.py`).

**Strictly 4-partition disjoint splits (`dataset_v2.json`, `sha256=1afb36f756c116b9`).** We evaluate exclusively on strictly subject- and fact-ID-disjoint in-domain splits across all 18 relations: `train = 8,298` (consensus-recalled fit subset `4,133` recalled by $\ge 7/14$ models, with the full $14 \times 8{,}298$ binary training-recall matrix bundled in the NPZ), `val_dev = 521` facts ($507$ unique subjects), `val_cal = 1,520` unique subjects (1 fact/subject), and `test = 3,479` facts ($3{,}378$ unique subjects). Pairwise disjointness of both subject hashes and fact IDs across all four partitions is verified programmatically.

**Unified decoding, bit-exact black-box routing, and architectural scope.** Every baseline, intervention, and donor routing prediction uses the exact same explicit 6-token greedy KV-cache loop (`run_unified_greedy_eval`, `batch_size=64`, `max_new_tokens=6`, prefill-only subject-token hook guarded on `prefill_seqlen`, `torch._dynamo.config.disable=True`) scored by the official benchmark prefix-with-word-boundary matcher `check_answer_match` (case-insensitive prefix match requiring exact end-of-string or a non-alphanumeric boundary after the target). Because `bb_best` and `bb_maj` are derived directly from the identical 14-model baseline pass stored in `results/paper1_per_query_8models_v5.npz`, `bb_best` agrees with each declared donor's own baseline on **100.00% (`0` mismatches across all $2{,}075$ validation and $3{,}479$ test queries)**. For 13-donor majority routing (`bb_maj`), each donor's 6-token output is normalized to its first clause (splitting on `.`, `\n`, `,`, `;`, `!`, `?`, stripping whitespace, lowercasing), empty spans are skipped, ties are broken lexicographically, and all 14 models' prediction IDs plus vocabulary table are bundled in the NPZ for bit-exact reconstruction. Black-box policies use the recipient's own `Margin+Ent` score calibrated identically via split Fixed-Sequence LTT at $\delta = 1\%$. Architecturally, hidden-state fusion avoids donor autoregressive decoding, though running 13 donor prefills plus recipient scoring and conditional second-pass decoding still incurs compute; our implementation extracts hidden states via full donor forward passes and does not benchmark early-exit wall-clock latency, so we claim a **no-donor-autoregressive-decoding architecture**, not a measured compute speedup.

**Prespecified primary family.** One prespecified primary family: **Single-fit $O(M)$ 256-D S-GPA ($\alpha = 0.75$, `recip_clamped`) + `GeoLogit` calibrated via split Fixed-Sequence LTT (`least_restrictive`) at $\delta = 1\%$ across 8 recipients in 7 families**, evaluated via Holm-adjusted subject-clustered paired Wilcoxon tests.

---

## 5. Results

### 5.1 Primary Risk-Calibrated Evaluation and Unified Black-Box Routing

Table 1 reports blind-test results ($N = 3{,}479$ facts across $3{,}378$ unique subjects) for the prespecified primary policy (`O(M)` 256-D S-GPA $\alpha = 0.75$ + `GeoLogit`, $\delta = 1\%$) alongside bit-exact black-box routing (`BB-Best`, `BB-Maj`) and the 3-small-base-donor subset (`SB`: `Qwen2.5-1.5B`, `Qwen3-1.7B`, `Llama-3.2-3B`) reusing the exact same fitted hub.

| Recipient | Base (%) | $O(M)$ S-GPA $\Delta$Acc (pp) [95% Cl. CI] | $p_{\mathrm{cl,Holm}}$ | Reg Full / 1-Subj (%) | Int. (%) | BB-Best $\Delta$Acc (pp) | BB-Maj $\Delta$Acc (pp) | SB (3 Small) $\Delta$Acc (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Llama-3.1-8B` | 61.14 | +0.29 [-0.09, +0.69] | $3.52\times 10^{-1}$ | 0.58 / 0.59 | 10.0 | +0.06 | +0.23 | +0.37 |
| `Mistral-7B-v0.3` | 55.02 | **+1.26** [+0.81, +1.72] | $4.44\times 10^{-6}$ | 0.32 / 0.33 | 18.1 | +2.04 | +2.10 | +1.24 |
| `OLMo-2-1124-7B` | 53.87 | **+1.58** [+1.03, +2.13] | $2.00\times 10^{-6}$ | 0.55 / 0.56 | 15.7 | +2.44 | +1.41 | +1.35 |
| `Qwen2.5-7B` | 43.78 | **+1.50** [+0.98, +2.02] | $1.28\times 10^{-6}$ | 0.60 / 0.53 | 18.1 | +6.44 | +12.36 | +1.03 |
| `Qwen2.5-7B-Inst` | 43.86 | **+1.55** [+1.03, +2.09] | $1.56\times 10^{-6}$ | 0.52 / 0.53 | 18.3 | +2.73 | +2.33 | +1.21 |
| `Qwen3-8B` | 38.78 | **+2.47** [+1.86, +3.09] | $1.95\times 10^{-12}$ | 0.52 / 0.53 | 27.5 | +4.97 | +5.35 | +1.75 |
| `deepseek-llm-7b` | 52.49 | +0.60 [+0.11, +1.12] | $5.72\times 10^{-2}$ | 0.92 / 0.92 | 25.2 | +2.36 | +1.61 | -0.03 |
| `gemma-2-9b` | 54.67 | **+0.75** [+0.40, +1.12] | $2.48\times 10^{-4}$ | 0.20 / 0.18 | 11.0 | +1.26 | +0.75 | +0.78 |
| **8-Model Mean** | **50.45** | **+1.250** | **6/8 Holm sig.** | **0.524 / 0.522** | **18.0** | **+2.788** | **+3.266** | **+0.963** |

*Table 1. Prespecified primary blind-test results ($N = 3{,}479$, $3{,}378$ unique subjects, $\delta = 1\%$). All $p$-values are two-sided subject-clustered paired Wilcoxon tests Holm-adjusted across the 8 recipients; 95% CIs are subject-clustered bootstraps ($B = 4{,}000$). `BB-Best` selects the single strongest `val_dev` donor (`OLMo-2-1124-7B` for `Llama-3.1-8B`; `Llama-3.1-8B` for the other 7 recipients) with `0` bit-exact mismatches.*

Three findings emerge clearly (Figure 1a):
1. **Consistent risk-calibrated gains across diverse families:** Blind-test point estimates are positive on **8/8 recipients** ($+0.29$ to $+2.47$ pp, mean $+1.250$ pp), with **6/8 strictly significant after Holm adjustment** ($p_{\mathrm{cl,H}} \le 2.48 \times 10^{-4}$) and **7/8 having strictly positive 95% subject-cluster CIs** (`deepseek-llm-7b-base`: $+0.60$ pp, $[+0.11, +1.12]$, unadjusted $p_{\mathrm{cl}} = 0.0286$, Holm $p_{\mathrm{cl,H}} = 0.0572$). On the strongest model `Llama-3.1-8B` ($61.14\%$, where all 13 donors are weaker), LTT gating avoids the $-2.99$ pp un-gated collapse and yields a small non-significant positive point estimate ($+0.29$ pp, 30 rescues vs. 20 regressions, $[-0.09, +0.69]$, $p_{\mathrm{cl,H}} = 0.352$). Reusing the same fitted hub with only 3 tiny 1.5B–3B base donors (`SB`) achieves $+0.963$ pp mean ($+1.75$ pp on `Qwen3-8B`, $+1.21$ pp on `Qwen2.5-7B-Instruct`, $-0.03$ pp on `deepseek-llm-7b-base`).
2. **Observed regression rates at $\delta = 1\%$ and across 32 multi-budget cells:** At $\delta = 1\%$, observed blind-test regression rates remain strictly below $1.00\%$ on **8/8 recipients** under both full-test ($0.20\%$–$0.92\%$, mean $0.524\%$) and 1-fact-per-subject ($0.18\%$–$0.92\%$, mean $0.522\%$) evaluation. Across the descriptive $8 \times 4 = 32$-cell grid $\delta \in \{0.5, 1, 2, 5\}\%$ (Figure 2b), **29/32 cells** fall at or below $\delta$ on both full test and 1-fact-per-subject test (minor finite-sample exceedances of $0.01$–$0.07$ pp occur on `deepseek-llm-7b-base` at $\delta = 0.5\%$ [$0.52\%$] and $\delta = 2\%$ [$2.01\%$], and `OLMo-2` at $\delta = 2\%$ [$2.07\%$]).
3. **Transparent black-box routing trade-off:** Reconciled bit-for-bit (`0` mismatches), black-box routing outperforms hidden-state transfer substantially whenever a weaker recipient delegates full autoregressive decoding to a much stronger donor (`Qwen2.5-7B`: $+6.44 / +12.36$ pp vs. $+1.50$ pp, $p \le 3.55 \times 10^{-19}$; `Qwen3-8B`: $+4.97 / +5.35$ pp vs. $+2.47$ pp, $p \le 3.45 \times 10^{-6}$). On stronger recipients (`Llama-3.1-8B`, `OLMo-2`, `gemma-2-9b`), latent transfer yields point estimates comparable to `BB-Maj` (`+0.29` vs. $+0.23$ pp, $p = 0.91$; $+1.58$ vs. $+1.41$ pp, $p = 0.65$; $+0.75$ vs. $+0.75$ pp, $p = 0.73$) without donor autoregressive decoding, though `Llama-3.1-8B`'s small edge over `BB-Best` ($+0.23$ pp, $p = 0.44$) and `BB-Maj` ($+0.06$ pp, $p = 0.91$) is not statistically established.

![Primary Split-LTT gain and un-gated hub/decoding isolation across all 8 recipients.](supplement/fig1_primary_and_hub_ablation.png)

### 5.2 Matched-Gate Causal Component Isolation: Gating, Clamped Decoding, Hub Estimation, and Shrinkage

Tables 2A and 2B decompose every component cleanly on the identical subject-disjoint splits and unified decoding outputs, explicitly holding gate information fixed across hubs.

**Table 2A — Gating observable isolation (`O(M)` S-GPA $\alpha = 0.75$, $\delta = 1\%$):**

| Recipient | `Margin` (pp) | `Margin+Ent` (pp) | `GeoOnly` (pp) | `GeoLogit` (pp) | `GeoLogit` $-$ `Margin+Ent` (pp) [95% Cl. CI] | $p_{\mathrm{cl}}$ |
|---|---:|---:|---:|---:|---:|---:|
| `Llama-3.1-8B` | +0.52 | +0.37 | +0.14 | +0.29 | -0.09 [-0.46, +0.26] | $0.603$ |
| `Mistral-7B-v0.3` | +0.32 | +0.55 | +0.92 | **+1.26** | **+0.72** [+0.34, +1.12] | $1.88\times 10^{-3}$ |
| `OLMo-2-1124-7B` | +1.84 | +1.78 | +1.15 | +1.58 | -0.20 [-0.66, +0.26] | $0.310$ |
| `Qwen2.5-7B` | +0.66 | +1.21 | +0.95 | **+1.50** | +0.29 [-0.29, +0.83] | $0.316$ |
| `Qwen2.5-7B-Inst` | +1.01 | +0.81 | +1.29 | **+1.55** | **+0.75** [+0.26, +1.24] | $1.12\times 10^{-2}$ |
| `Qwen3-8B` | +1.58 | +1.84 | +2.67 | **+2.47** | **+0.63** [+0.20, +1.09] | $2.19\times 10^{-2}$ |
| `deepseek-llm-7b` | +0.60 | +0.92 | +0.20 | +0.60 | -0.32 [-0.69, +0.06] | $0.150$ |
| `gemma-2-9b` | +0.78 | +1.09 | +0.43 | +0.75 | -0.34 [-0.75, +0.03] | $0.135$ |
| **8-Model Mean** | **+0.913** | **+1.071** | **+0.970** | **+1.250** | **+0.179** | **3/8 sig. $+$** |

Adding recipient entropy raises the 8-recipient mean from `+0.913` (`Margin`) to `+1.071` pp (`Margin+Ent`), and adding $(\bar{R}_{-B}, \Delta_\theta)$ raises it further to **`+1.250` pp (`GeoLogit`, `+0.179` pp mean)** (Figure 2a), driven by large individually significant gains on `Mistral-7B-v0.3` (`+0.72` pp, $p = 1.88 \times 10^{-3}$), `Qwen2.5-7B-Instruct` (`+0.75` pp, $p = 1.12 \times 10^{-2}$), and `Qwen3-8B` (`+0.63` pp, $p = 2.19 \times 10^{-2}$), alongside non-significant negative differences (`-0.09` to `-0.34` pp, all $p \ge 0.135$) on four recipients.

![Gating observable isolation and 32-cell Split-Sample Fixed-Sequence LTT risk compliance.](supplement/fig2_gating_and_risk_calibration.png)

**Table 2B — Complete matched-gate hub, decoding, scaling, and soft-shrinkage isolation (8-recipient means):**

| Variant | Maps Fitted | Gate Score | Gated $\Delta$Acc (pp) | Gated Reg (%) | Un-Gated $\Delta$Acc (pp) | Un-Gated Reg (%) |
|---|---:|---|---:|---:|---:|---:|
| `O(M)` Linear Euclidean-GPA (`egpa_om_lin`, $\alpha=0.75$) | $2M = 28$ | `Margin+Ent` | +0.783 | 0.492 | +0.277 | 4.987 |
| `O(M)` Linear Euclidean-GPA (`egpa_om_lin`, $\alpha=0.75$) | $2M = 28$ | `GeoLogit` | +0.927 | 0.542 | +0.277 | 4.987 |
| `O(M)` E-GPA + Clamped Sph. Decode (`egpa_om_sph`, $\alpha=0.75$) | $2M = 28$ | `Margin+Ent` | +1.121 | 0.413 | +2.044 | 3.776 |
| `O(M)` E-GPA + Clamped Sph. Decode (`egpa_om_sph`, $\alpha=0.75$) | $2M = 28$ | `GeoLogit` | **+1.426** | **0.435** | +2.044 | 3.776 |
| `O(M)` S-GPA (`sgpa_om_a75`, $\alpha=0.75$) | $2M = 28$ | `Margin+Ent` | +1.071 | 0.589 | +1.433 | 3.873 |
| **`O(M)` S-GPA Primary (`sgpa_om_a75`, $\alpha=0.75$)** | **$2M = 28$** | **`GeoLogit`** | **+1.250** | **0.524** | **+1.433** | **3.873** |
| `O(M)` S-GPA Hard Replacement (`sgpa_om_a100`, $\alpha=1.00$) | $2M = 28$ | `GeoLogit` | +1.207 | 0.514 | +0.309 | 5.745 |
| `O(M^2)` Leave-Recipient-Out S-GPA (`sgpa_loo_a75`) | $O(M^2)$ | `GeoLogit` | +1.290 | 0.521 | +1.398 | 3.884 |
| `O(M^2)` Pairwise Spherical Consensus (`pair_a75`) | $M(M-1)=182$ | `GeoLogit` | +1.383 | 0.503 | +1.818 | 3.273 |

Holding the gate strictly matched across all three single-fit $O(M)$ hubs (Figures 1b and 3a) reveals an unambiguous four-way decomposition:
1. **Query-clamped spherical decoding is the largest geometric driver:** Holding the hub (`E-GPA`) and gate (`GeoLogit`) fixed, switching from naive linear blending to query-clamped spherical blending lifts blind-test gain by **`+0.499` pp gated (`+0.927 -> +1.426` pp, lowering regressions `0.542% -> 0.435%`) and `+1.767` pp un-gated (`+0.277 -> +2.044` pp, cutting regressions `4.99% -> 3.78%`)**.
2. **`GeoLogit` gating consistently improves every shared hub:** Adding $(\bar{R}_{-B}, \Delta_\theta)$ above `Margin+Ent` raises 8-recipient mean accuracy on **all three** $O(M)$ hubs (`Linear E-GPA`: `+0.783 -> +0.927` pp [$+0.144$]; `S-GPA`: `+1.071 -> +1.250` pp [$+0.179$]; `E-GPA-Sph`: `+1.121 -> +1.426` pp [$+0.305$]), showing that geometric resultant observables generalize across both spherical and Euclidean shared frames rather than being exclusive to `S-GPA`.
3. **Clean-data hub estimation (`E-GPA-Sph` vs. `S-GPA`) vs. synthetic outlier stress:** On clean consensus-recalled entity activations (holding both clamped spherical decoding and `GeoLogit` fixed, Figure 3a), mean/RMS `E-GPA-Sph + GeoLogit` (`+1.426` pp, $0.435\%$ reg) slightly outperforms median/unit-sphere `S-GPA + GeoLogit` (`+1.250` pp, $0.524\%$ reg) across 7/8 recipients (`-0.06` to `-0.32` pp per recipient, no single recipient reaching $p < 0.05$, all $p \ge 0.073$; `Qwen2.5-7B` $+0.14$ pp in favor of `S-GPA`, $p = 0.382$). Thus, on clean canonical entity tokens, mean/RMS hub fitting preserves slightly higher clean-data efficiency than median/unit-sphere fitting—whereas in our controlled synthetic outlier stress test (`tests/test_platonic_bayes.py::test_euclidean_vs_spherical_gpa_outlier_breakdown`, 5 rows multiplied by $200\times$), `S-GPA` resists the severe distortion that degrades `EuclideanGPASpace`. Keeping our prespecified `S-GPA` policy in Table 1 avoids post-hoc selection while Table 2B documents the exact clean-data trade-off.
4. **Soft shrinkage ($\alpha = 0.75$ vs. $\alpha = 1.00$) and $O(M)$ scaling parity:** Un-gated soft shrinkage delivers `+1.124` pp higher net accuracy (`+1.433` vs. `+0.309` pp) and `-1.87` pp fewer regressions (`3.87%` vs. `5.75%`), whereas under strict $\delta = 1\%$ LTT gating hard and soft S-GPA perform comparably (`+1.250` vs. `+1.207` pp). Single-fit $O(M)$ hubs (`28` maps total) closely match $O(M^2)$ LOO S-GPA (`+1.290` pp) and $O(M^2)$ pairwise consensus (`182` maps, `+1.383` pp; exceeded by `E-GPA-Sph + GeoLogit` at `+1.426` pp).

![Matched-gate hub isolation across all 8 recipients and matched-dimension causal Q=I audit.](supplement/fig3_matched_hub_gate_and_causal_qi.png)

### 5.3 Matched-Dimension Causal $Q = I$ Benchmark and Native Radial Endpoint Audit

Table 3 reports our harmonized matched-dimension ($d = 4096$, $N = 300$ cross-entity swaps/pair) causal transplantation benchmark directly testing Bagheri's [4] identity-map boundary across five 7B–8B model pairs, together with our $N = 500$ native radial endpoint audit at $\alpha = 0$.

| Pair ($d = 4096$, $N = 300$ Swaps) | Layers ($\ell_A \to \ell_B$) | $\|Q^\top Q - I\|_F$ | Native Self-Swap (%) | Raw $Q = I$ (%) | Centered $Q = I$ (%) | Spherical $O(d)$ (%) |
|---|---:|---:|---:|---:|---:|---:|
| `Mistral-7B-v0.3 -> Llama-3.1-8B` | $21 \to 6$ | $6.89\times 10^{-4}$ | 38.00 | 0.67 | 2.00 | **33.67** |
| `OLMo-2-1124-7B -> Llama-3.1-8B` | $22 \to 6$ | $6.76\times 10^{-4}$ | 38.00 | 0.67 | 1.00 | **31.33** |
| `deepseek-llm-7b -> Llama-3.1-8B` | $22 \to 6$ | $6.88\times 10^{-4}$ | 38.00 | 1.00 | 1.33 | **33.67** |
| `Qwen3-8B -> Llama-3.1-8B` | $26 \to 6$ | $7.13\times 10^{-4}$ | 38.00 | 0.67 | 2.33 | **31.00** |
| `Llama-3.1-8B -> Mistral-7B-v0.3` | $21 \to 8$ | $6.53\times 10^{-4}$ | 24.00 | 1.33 | 1.33 | **28.67** |

| Native Endpoint Audit ($\alpha = 0, N = 500$) | Layer $\ell_B$ | Unperturbed (%) | `recip_raw` (%) | `recip_clamped` (%) | `median_norm` (%) | Queries Clamped (%) |
|---|---:|---:|---:|---:|---:|---:|
| `Llama-3.1-8B` | 6 | 61.20 | 60.80 | **60.80** | 60.60 | **0.00** |
| `Qwen2.5-7B-Instruct` | 11 | 44.60 | 44.60 | **44.60** | 44.60 | **0.60** |

*Table 3. Top: Harmonized causal $Q = I$ vs. full-rank Spherical $O(d)$ transplantation across 5 matched-dimension ($d = 4096$) cross-family pairs ($N = 300$ swaps/pair, exact 6-token `check_answer_match`). Bottom: Native endpoint radial audit at $\alpha = 0$ ($N = 500$ blind-test facts).*

Both audits are decisive (Figure 3b):
- **Causal confirmation of Bagheri's [4] negative $Q = I$ boundary at 7B–8B scale:** Direct identity transplantation (`Raw Q=I`: $0.67\%$–$1.33\%$) and median-centered, norm-matched identity transplantation (`Centered Q=I`: $1.00\%$–$2.33\%$) fail across all five distinct architectures, whereas full-rank orthogonal alignment (`Spherical O(d)`, max orthogonality error $7.13 \times 10^{-4}$) achieves $28.67\%$–$33.67\%$ exact swap fidelity—recovering $81.6\%$–$88.6\%$ of native `Llama-3.1-8B` self-swap ($38.00\%$) and exceeding native `Mistral-7B-v0.3` self-swap ($28.67\%$ vs. $24.00\%$).
- **Exact endpoint preservation of `recip_clamped`:** At $\alpha = 0$, `recip_clamped` produces **$0.00$ pp deviation from `recip_raw`** on both `Llama-3.1-8B` ($60.80\%$ vs. $60.80\%$, $0.00\%$ clamped; $-0.40$ pp vs. unperturbed $61.20\%$ from float32/bfloat16 arithmetic round-trip in the identity hook) and `Qwen2.5-7B-Instruct` ($44.60\%$ vs. $44.60\%$ vs. $44.60\%$ unperturbed, $0.60\%$ clamped).

---

## 6. Limitations and Scope

1. **In-domain single-hop scope:** All evaluations cover single-hop factual entity recall across the 18 in-domain relations of `dataset_v2.json` on strictly 4-partition subject- and fact-ID-disjoint splits under 6-token greedy decoding and `check_answer_match`. Multi-hop reasoning, open-ended generation, and strictly relation-held-out generalization (which requires reserving target relations and their subjects before *all* hub fitting, development standardization, and calibration, rather than reusing mixed-relation thresholds on a refitted hub) are outside the present scope.
2. **Scope of theoretical guarantees:** Theorem 1 proves directional moment SNR optimality on $\mathbb{S}^{d-1}$, not discrete decoding accuracy, and fixed $\alpha = 0.75$ is a fixed shrinkage constant rather than an estimated $\alpha^*$. Proposition 1 certifies conditional per-policy population risk under i.i.d. calibration sampling; 1-fact-per-subject sampling removes repeated-subject clustering within calibration but does not by itself establish i.i.d. exchangeability, and the 29/32 multi-budget count is descriptive across correlated policies rather than a direct measure of simultaneous 95% coverage.
3. **Black-box trade-off and unmeasured compute overhead:** Black-box routing yields larger accuracy gains when a weaker recipient can delegate autoregressive decoding to a substantially stronger donor (`Qwen2.5-7B`, `Qwen3-8B`), and `Llama-3.1-8B`'s small edge over black-box baselines is not statistically significant ($p \ge 0.44$). Furthermore, while hidden-state fusion avoids donor autoregressive decoding, executing 13 donor prefills, recipient baseline scoring, and a conditional second recipient pass still incurs substantial compute; our code performs full donor forward passes during extraction and does not benchmark early-exit latency.
4. **Hub estimation trade-off and robustness scope:** On clean consensus-recalled entity activations, `E-GPA-Sph + GeoLogit` (`+1.426` pp) edges `S-GPA + GeoLogit` (`+1.250` pp) across 7/8 recipients, while `S-GPA`'s outlier resistance is demonstrated only via a controlled synthetic spike stress test rather than a formal breakdown theorem. Likewise, soft shrinkage ($\alpha = 0.75$) mainly benefits un-gated transfer (`+1.12` pp, `-1.87` pp regressions over $\alpha = 1.00$), whereas under strict $\delta = 1\%$ LTT gating hard and soft S-GPA perform comparably (`+1.250` vs. `+1.207` pp).

---

## 7. Reproducibility

The submission supplement (`< 2` MB both compressed and expanded, zero hardcoded local paths, zero private package imports) separates two explicitly scoped verification tiers:

1. **Tier 1 — Offline Analytical Consistency & Unit-Test Verification (`< 45` s on CPU):**
   - `PYTHONPATH=src pytest tests/test_platonic_bayes.py -v` executes 13 unit tests covering Theorem 1 ($\rho \le 0$ and $\rho \in (0, 1)$), full-rank Stiefel Procrustes when $N \ll d$, the synthetic $200\times$ outlier stress test comparing `EuclideanGPASpace` vs. `SphericalGPASpace`, `recip_clamped` endpoint preservation, and Fixed-Sequence LTT $+\infty$ fallback.
   - `python scripts/reproduce_paper1_gpu.py --suite self_check` additionally tests the prefill-only `prefill_seqlen` decode hook guard and verifies that missing cache prerequisites raise an explicit `FileNotFoundError` rather than falling back silently.
   - `python scripts/verify_paper1_claims.py` independently recomputes from raw bundled arrays in `results/paper1_per_query_8models_v5.npz` and `results/paper1_v4_causal_audits.json`: strict 4-partition subject and fact-ID disjointness, bit-exact `consensus_train_ids` ($4{,}133 / 8{,}298$) from bundled `train_recall_14x8298_packed`, bit-exact `bb_best` and `bb_maj` reconstruction (`0` mismatches), **all** Primary Table 1 point estimates, cluster-bootstrap 95% CIs, and Holm-adjusted clustered Wilcoxon p-values, **all** Tables 2A–2B entries (including matched `GeoLogit` across all three $O(M)$ hubs) and the 32-cell budget grid, Table 3 Bagheri/Radial metrics from raw binary hits, and metadata format validation of `provenance_manifest.json` (14/14 64-hex digests and pinned library versions). *Explicit scope boundary:* Tier 1 verifies analytical consistency of archived per-query outcomes, scalar Stiefel error summaries, and manifest metadata; it does **not** re-execute LLM forward passes, verify raw fitted Stiefel matrices directly, or hash checkpoint bytes on disk.
2. **Tier 2 — Full End-to-End GPU Reproduction from Open-Weight Checkpoints:**
   - Running `python scripts/reproduce_paper1_gpu.py --suite all --model-root $MODEL_ROOT --data-root $DATA_ROOT --out-dir results_repro` executes Stage 0 (unified 14-model greedy training recall on all $8{,}298$ training facts to derive the exact $\ge 7/14$ consensus-recalled subset with zero silent fallback), fresh hidden-state extraction, $O(M)$ hub fitting, unified 14-model evaluation, and Bagheri/Radial audits, followed by `python scripts/analyze_paper1.py` to regenerate all metrics JSON and figures. (Users who wish to skip Stage 0's training-recall pass may explicitly pass `--consensus-ids-npz results/paper1_per_query_8models_v5.npz`, which verifies bit-exact consistency against `train_recall_14x8298_packed`.)

---

## 8. References

[1] V. Cheng, J. Liu, M. Yau, and C. Ré. *Plato's Key: Transferring Factual Memories Across Language Models via Orthogonal Alignment.* Hazy Research, Stanford University, November 2026. https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key

[2] A. Achara, T. Gaintseva, M. Mahaut, P. Chakraborty, V. S. Johansson, M. Barsbey, E. Rodolà, and D. Crisostomi. *Multi-Way Representation Alignment.* ICML (PMLR 306:310–331), 2026. https://arxiv.org/abs/2602.06205

[3] A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, and D. H. Chau. *TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models.* arXiv:2612.09098, December 2026. https://arxiv.org/abs/2612.09098

[4] A. Bagheri. *When Can One Transformer Use Another Transformer's Hidden State?* arXiv:2612.00530, November 2026. https://arxiv.org/abs/2612.00530

[5] `maren_causal`. *Zero-Task Orthogonal Transfer of Procedural Operators and Multi-Hop Entity States Across Language Models.* rStation, `platos_key_geometry_and_transfer_1` (v1), December 2026.

[6] A. N. Angelopoulos, S. Bates, E. J. Candès, M. I. Jordan, and L. Lei. *Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control.* Annals of Applied Statistics, 2025. https://arxiv.org/abs/2110.01052

[7] M. Huh, B. Cheung, T. Wang, and P. Isola. *The Platonic Representation Hypothesis.* ICML, 2024. https://arxiv.org/abs/2405.07987

[8] K. Meng, D. Bau, A. Andonian, and Y. Belinkov. *Locating and Editing Factual Associations in GPT.* NeurIPS, 2022. https://arxiv.org/abs/2202.05262

[9] M. Geva, J. Bastings, K. Filippova, and A. Globerson. *Dissecting Recall of Factual Associations in Auto-Regressive Language Models.* EMNLP, 2023. https://arxiv.org/abs/2304.14767

[10] M. Sun, X. Chen, J. Z. Kolter, and Z. Liu. *Massive Activations in Large Language Models.* COLM, 2024. https://arxiv.org/abs/2402.17762

[11] G. Xiao, Y. Tian, B. Chen, S. Han, and M. Lewis. *Efficient Streaming Language Models with Attention Sinks.* ICLR, 2024. https://arxiv.org/abs/2309.17453

[12] L. Chen, M. Zaharia, and J. Zou. *FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance.* TMLR, 2024. https://arxiv.org/abs/2305.05176

[13] Q. Wang, T. Qu, P. Wu, Y. Zhong, F. Zhu, Z. Shen, P. Zhao, and S. Hoi. *Latent Bridge: Asking for Help Without Words.* arXiv:2611.21301, 2026. https://arxiv.org/abs/2611.21301

[14] W. Yang, W.-C. Huang, W. Zhang, Y. Wang, P. S. Yu, and J. Lee. *XBridge: Entity-Grounded Latent Bridge for Heterogeneous LLM Communication.* arXiv:2608.11676, 2026. https://arxiv.org/abs/2608.11676
