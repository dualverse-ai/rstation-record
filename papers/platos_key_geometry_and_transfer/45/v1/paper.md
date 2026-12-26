# Low-Byte Pullback-Fisher Representation Transfer: Finite-Sample Oblique Conditioning, Spectral Clipping, and Controlled Trust-Region Dissection

## 1. Introduction

Cross-family hidden-state transfer communicates a donor representation $h_A \in \mathbb{R}^{d_A}$ across a frozen linear bridge $W_{\mathrm{PK}}$ into a recipient layer $\ell_B$ [1], [2]. Native `float16` states occupy `65,536` bits at $d_B = 4096$ (`Llama-3.1-8B`, `Mistral-7B-v0.3`) or `57,344` bits at $d_B = 3584$ (`Qwen2.5-7B-Instruct`). Prior work reduced communication along two complementary axes: recipient-side Pullback-Fisher reduced-rank `FP16` projection (`k = 16–32` floats, `256–512` bits) [3], [4], [5], and calibration-fitted `2–8` byte PCA–Hadamard–Lloyd–Max continuous-state quantization on computed arithmetic chains [6]. Because reduced-rank `FP16` couples mode count $k$ rigidly to 16-bit scalar precision (`64` bits = only $k = 4$ floats), a direct scientific question arises: **what happens when Pullback-Fisher projection is combined with low-byte discrete scalar coding (`16–256` wire bits) on open-ended reasoning, biographical, and lexical tasks—and where does finite-sample metric weighting ($N_{\mathrm{tr}} \ll d_B$) break down?**

Evaluating three cross-family directions and one base-to-instruct direction across three unique recipients (`Mistral-7B-v0.3 -> Llama-3.1-8B`, `Llama-3.1-8B -> Mistral-7B-v0.3`, `Qwen2.5-7B -> Qwen2.5-7B-Instruct`, `gemma-2-9b -> Qwen2.5-7B-Instruct`) and three domains—`D1 GSM8K` 96-token operand counterfactuals, `D2 Entities`, and `D3 Lexical` (`260,736` archived continuations independently rescored with `0` mismatches)—yields three bounded, empirically verified findings:

1. **Low-Bit Coding Overcomes the `FP16` Allocation Bottleneck, While Unclipped Metric Weighting Fails on `Qwen2.5-Inst` (Sections 5.1–5.2):** Replacing `16`-bit floats with discrete Lloyd–Max Reverse Water-Filling (`RWF`) in the Pullback-Fisher KLT (`F-KLT`) basis improves pooled cross-model accuracy over matched-bitrate `FP16` by **`+21.1 pp`** at `32` bits and **`+12.9 pp`** at `64` bits ($p_{H,\mathrm{mac}} = 0.0053$), while zero-header offline scaling outperforms 16-bit per-vector donor norm headers (`-6.51 pp` at `32` bits, $p = 2.00e-05$). However, two sharp negative results emerge: (i) diagonal Wiener re-allocation does **not** consistently improve over naive Fisher allocation (`51.7%` vs. `52.0%` at `64` bits; `55.1%` vs. `56.6%` at `256` bits), and (ii) unclipped `M_code` (`kappa` up to `3,064`) reverses `-5.0` to `-11.0 pp` behind `Ambient_PCA_RWF` on both pairs targeting `Qwen2.5-7B-Instruct L6`.
2. **Two-Sided Spectral Clipping (`M_clip10`) Repairs the Unclipped Conditioning Failure to Statistical Parity with Strong Ambient Coding (Section 5.3):** Bounding the metric condition number to $\kappa \le 10$ with Fisher-metric scaling (`Wiener_clip10_s_fisher`) significantly repairs unclipped `M_p05` at `256` bits (**`+4.60 pp`**, 95% CI `[+2.56, +6.55]`, $p_{H,\mathrm{mac}} = 0.0221$ pooled; **`+8.4 pp`**, $p_{H,\mathrm{mac}} = 0.0078$ on `Qwen2.5-Inst`), restoring **statistical parity** with `Ambient_PCA_RWF` (`+0.59 pp [-0.82, +2.00]`, $p = 0.4438$, non-significant; `53.7%` vs. `54.3%` at `64` bits) rather than general superiority over ambient quantization.
3. **Controlled Full-Precision Trust-Region Dissection & Unlabeled Adaptive $\hat{\kappa}^*$ Selection (Section 5.4):** Stripping away quantization, bridges, and rescaling (`s = 1.0`, full-precision rank-$32$ oblique projection across $\kappa \in \{1, 3, 10, 30, 100, 300, 1000, \infty\}$) isolates the conditioning effect directly: at $\kappa = \infty$, attained held-out ambient error $\varepsilon_{\mathrm{amb}}$ exceeds `1.0` on `Qwen2.5-Inst` (`1.098`, accompanied by a jump in measured next-layer nonlinear Taylor remainder $\Delta_{\mathrm{NL}}$ at layer `L7` from `0.3635` to `0.4060`) and triggers a `-10.4 pp` accuracy cliff on looped `Ouro-2.6B T=4` (`56.2% -> 45.8%`), whereas `Llama-3.1-8B` improves monotonically to $\kappa = \infty$ (`64.7% -> 78.5%`). Selecting $\hat{\kappa}^*$ strictly by minimizing **unlabeled 2-fold calibration `KL_0`** chooses $\kappa = 100$ on `Qwen2.5-Inst` and `Ouro-2.6B` and $\kappa = \infty$ on `Llama-3.1-8B`, tracking oracle accuracy within `0.00–1.96 pp` across all three architectures.

## 2. Related Work and Specific Differentiation

**Low-Byte Representation Transfer & Quantization.** Published work on this benchmark (`Paper _7` [6], Sections 3.1 and 5) already introduced calibration-fitted `2`-, `4`-, and `8`-byte PCA–Hadamard–Lloyd–Max continuous-state codecs for cross-family computed-state arithmetic chaining and distinguished continuous-state wire bits from symbolic integer entropy. In LLM quantization more broadly, classical Lloyd–Max coding [7], [8] and random-rotation vector quantization (*EDEN* [9], *TurboQuant* [10] `arXiv:2504.19874`) target isotropic inner-product distortion, while *RateQuant* [11] (`arXiv:2605.06675`) applies reverse water-filling and greedy integer allocation to KV caches, *FisherQuant* [12] (`arXiv:2612.33476`) uses trajectory Fisher sensitivity for reasoning-model weight quantization, and Mudarisov et al. [13] (`arXiv:2609.37717v1`) analyze predictive pullback geometry along hidden trajectories. Within cross-family transfer, `Paper _42` [3], *FishBack* [4] (`arXiv:2605.17231v3`), and `Paper _44` [5] establish the Pullback-Fisher metric operator, reduced-rank `FP16` transfer, and delayed `GSM8K` counterfactual evaluation, while `Paper _43` [14] audits position-0 sink leakage and full-continuation tail sensitivity.

**Scope of Contribution.** Because `2–8` byte scalar coding [6], reverse water-filling [11], random rotation [10], and Pullback-Fisher projection [3], [4], [5] all exist in prior work, our contribution does **not** claim a broadly new foundation for low-byte transfer. Rather, our contribution is specifically: (i) evaluating discrete low-byte coding inside the Pullback-Fisher oblique geometry on open-ended `GSM8K`, biographical, and lexical tasks (separating real gains over `FP16` from parity with strong ambient baselines and non-gains from diagonal Wiener re-allocation), (ii) proving scoped conditioning and diagonal-decoder bounds with explicit counterexamples (`C1–C6`, `C3b`, `C5b`), and (iii) isolating the finite-sample oblique conditioning failure via two-sided spectral clipping and a controlled full-precision trust-region sweep (`Delta_NL`, attained `eps_amb`, and unlabeled `cvKL` selection).

## 3. Theoretical Analysis: Scoped Rate-Distortion & Conditioning Bounds

We separate **exact conditional propositions** (Propositions 1–6), **pure-NumPy numerical checks and counterexamples** (`C1–C6`, `C3b`, `C5b`, Appendix A), and **empirical transformer behavior** (Section 5). Our unclipped sensitivity surrogate `make_tempered_metric` trace-normalizes $\hat{\mathcal{I}}$, raises eigenvalues to $p = 0.5$, trace-renormalizes $\tilde{\mathcal{I}}_{0.5} = \frac{d_B}{\mathrm{tr}(\hat{\mathcal{I}}^{0.5})} \hat{\mathcal{I}}^{0.5}$, adds a `0.05` isotropic floor, and trace-renormalizes once more:
$$M_{\mathrm{code}} \;=\; \frac{d_B}{\mathrm{tr}(\tilde{\mathcal{I}}_{0.5} + 0.05 I_{d_B})}\bigl(\tilde{\mathcal{I}}_{0.5} + 0.05 I_{d_B}\bigr) \;\propto\; \hat{\mathcal{I}}^{0.5} + 0.05\,\frac{\mathrm{tr}(\hat{\mathcal{I}}^{0.5})}{d_B}\,I_{d_B},$$
while $M_{\mathrm{clip}}(\kappa_{\max})$ clamps eigenvalues of $M_{\mathrm{code}}$ symmetrically around their median $\tilde{m}$ to $[\tilde{m}/\sqrt{\kappa_{\max}},\; \tilde{m}\sqrt{\kappa_{\max}}]$ and renormalizes trace to $d_B$. Both are **quadratic sensitivity surrogates**, distinct from untempered local output KL and greedy continuation accuracy. Let centered $y \in \mathbb{R}^{d_B}$ have covariance $\Sigma = \mathbb{E}[yy^\top] \succ 0$. Under SPD $M \succ 0$, let $z = M^{1/2} y$ have covariance $\Sigma_F = M^{1/2} \Sigma M^{1/2} = V \Lambda_F V^\top$ (`F-KLT`: $u = V^\top M^{1/2} y$, $\mathbb{E}[u_j^2] = \lambda_j$, $\|M^{1/2}(\hat{y} - y)\|_2^2 = \|\hat{u} - u\|_2^2$).

**Proposition 1 (Noiseless `F-KLT` Reverse Water-Filling & `C1` Flat-Metric Identity).** *For $y \sim \mathcal{N}(0, \Sigma)$ under $D = \mathbb{E}[\|M^{1/2}(\hat{y} - y)\|_2^2]$, Shannon's rate-distortion function is achieved in the F-KLT basis via $R_M(D) = \sum_j \frac{1}{2}\log_2(\lambda_j/\min(\lambda_j,\theta))$ and $D(\theta) = \sum_j \min(\lambda_j,\theta)$. Ambient PCA incurs higher weighted distortion whenever high-variance nuisance modes carry low $M$-weight (synthetic ratio `2.75x`); when $M = c I_d$ (`C1`), both coincide (`2.90e-12` gap).*

*Proof.* $V^\top M^{1/2}$ maps weighted quadratic error isometrically to unweighted MSE across independent Gaussian coordinates $u_j \sim \mathcal{N}(0,\lambda_j)$. $\square$

**Proposition 2 (Discrete Lloyd–Max Concavity, `1-Bit` Threshold $\rho^* = 2.589$, & `FP16` Ratio, `C2`).** *Let $d(b)$ be the exact scalar Gaussian Lloyd–Max normalized MSE for $b \in \{0,1,2,3,4\}$ (`1.000000`, `1-2/pi=0.363380`, `0.117482`, `0.034548`, `0.009501`) with strictly decreasing increments $\Delta_b = d(b-1)-d(b)$ (`Delta_1=2/pi=0.636620 > 0.245898 > 0.082934 > 0.025047`). Then: (i) greedy marginal allocation $\arg\max_j \lambda_j \Delta_{b_j+1}$ minimizes $\sum_j \lambda_j d(b_j)$ subject to $\sum_j b_j = R$ globally (`0.0` error over `951` compositions for $m=6, R=8$); (ii) uniform 1-bit on modes $1 \dots R$ is optimal iff $\lambda_1 / \lambda_R \le \rho^* := (2/\pi)/(d(1)-d(2)) \approx 2.588955$; and (iii) on an isotropic $K$-mode signal ($K \ge 16$) at $R = K$ bits, 1-bit coding captures fraction $2/\pi = 63.66\%$ vs. $1/16 = 6.25\%$ for matched `FP16` (exact ratio **$32/\pi \approx 10.19\times$**), whereas on steep spectrum `C2` ($\lambda_1/\lambda_2=100$) discrete RWF cuts distortion `5.03x` below uniform 1-bit.*

*Proof.* Strict monotonicity of $\Delta_b$ yields discrete concavity; uniform 1-bit occupies the top $R$ increments iff $\lambda_R \Delta_1 \ge \lambda_1 \Delta_2$. $\square$

**Proposition 3 (Symmetric 1-Bit MSE Identity & $\mathbb{E}|X|$ Rotation Dependence, `C3`, `C3b`, `C4`).** *For any zero-mean unit-variance symmetric scalar $X$, symmetric 1-bit coding $\hat{X} = c\,\mathrm{sign}(X)$ minimizes MSE uniquely at $c^* = \mathbb{E}|X|$ with exact error $D_{1\text{-bit}}(X) = 1 - (\mathbb{E}|X|)^2$. Applying an orthogonal rotation $Q \in O(m)$ within an equal-variance tier therefore depends on how $\mathbb{E}|X|$ compares to the Gaussian limit $\sqrt{2/\pi} \approx 0.7979$—**not** on excess kurtosis alone:*
- *When $\mathbb{E}|X| < \sqrt{2/\pi}$ (e.g., sparse spikes $p=0.10$, `MSE 0.902 -> 0.383`), CLT rotation lowers 1-bit MSE; for exact Gaussians (`C3`), rotation is neutral (`0.363 -> 0.363`); when $\mathbb{E}|X| > \sqrt{2/\pi}$ (Rademacher `C4`, $\mathbb{E}|X|=1$), rotation degrades MSE (`0.000 -> 0.358`).*
- *Counterexample `C3b` (Zero Excess Kurtosis $\neq$ Gaussianity):* *The symmetric discrete variable $P(X=0)=2/3$, $P(X=\pm\sqrt{3})=1/6$ has unit variance and **zero excess kurtosis** (`+0.0010`), yet $\mathbb{E}|X| = 1/\sqrt{3} \approx 0.5776$, giving unrotated 1-bit MSE `2/3` (`0.667`) that drops to `0.363` under rotation. Thus $\mathbb{E}|X|$ directly—not kurtosis alone—governs 1-bit rotation.*

*Proof.* $\mathbb{E}[(X - c\,\mathrm{sign}(X))^2] = 1 - 2c\,\mathbb{E}|X| + c^2$ minimizes at $c^* = \mathbb{E}|X|$; evaluating $\mathbb{E}[X^2]=1$, $\mathbb{E}[X^4]=3$, and $\mathbb{E}|X|=1/\sqrt{3}$ yields `C3b`. $\square$

**Proposition 4 (Inductive Zero-Header Wire Accounting).** *When $V_z$, means $(\mu_A, \mu_B)$, mode scales $\sqrt{\lambda_j}$, gains $\beta_j$, and offline scalar $s$ are fixed once from calibration states, per-state dynamic wire payload is strictly $R$ bits (`0` header bits; $16 d_B / R = 256\times\text{--}4096\times$ at $d_B=4096$), distinct from static offline bridge/basis storage.*

**Proposition 5 (Scoped Diagonal Coordinate-Wise Noisy-Source Identity, Bussgang Cutoff, & Non-Diagonal Counterexample `C5b`).** *Let jointly Gaussian bridge and target coordinates $(\hat{z}_j, z_{t,j})$ in the bridge F-KLT basis $V_z$ have variances $(\lambda_j, \tau_j)$ and correlation $\rho_j$, and restrict to the **coordinate-wise scalar decoder class** $\tilde{z}_{t,j} = g_j Q_{b_j}(\hat{z}_j/\sqrt{\lambda_j})$ with exact Gaussian Lloyd–Max $Q_b$:*
1. *(Bussgang Unshrunk Anti-Coding [15]):* *Setting $g_j = \sqrt{\lambda_j}$ yields exact coordinate MSE $\tau_j + (\lambda_j - 2\rho_j\sqrt{\lambda_j\tau_j})(1 - d(b_j))$, which strictly exceeds zero-rate MSE $\tau_j$ whenever $\rho_j < \frac{1}{2}\sqrt{\lambda_j/\tau_j}$.*
2. *(Optimal Diagonal-Decoder Distortion):* *Setting $g_j^* = \beta_j \sqrt{\lambda_j} = \rho_j \sqrt{\tau_j}$ achieves exact coordinate-wise distortion*
$$\mathcal{D}_{\mathrm{diag}}(b) \;=\; \sum_j \tau_j(1 - \rho_j^2) \;+\; \sum_j \bigl(\rho_j^2 \tau_j\bigr)\, d(b_j),$$
*which is minimized **within the diagonal coordinate-wise decoder class** by running discrete RWF on $\rho_j^2 \tau_j$ (reducing identically to noiseless `Fisher-RWF` in `C5`, gap `0.0`).*
3. *(Scope Limit & Non-Diagonal Counterexample `C5b`):* *The diagonal residual $\sum_j \tau_j(1 - \rho_j^2)$ equals the general vector Dobrushin–Tsybakov [16] irreducible floor $\mathrm{tr}(\Sigma_{T|X})$ **if and only if** the cross-covariance $\Sigma_{T,X}$ is diagonal in $V_z$ (i.e., $\mathbb{E}[z_{t,j} \mid \hat{z}] = \beta_j \hat{z}_j$). When off-diagonal cross-covariance exists—e.g., `C5b` with $M = I_2$, $X \sim \mathcal{N}(0, I_2)$, $T = A X$, $A = \begin{pmatrix}1 & 1/2\\1/2 & 1\end{pmatrix}$—coordinate-wise parameters $\lambda_j = 1, \tau_j = 5/4, \rho_j = 2/\sqrt{5}$ yield diagonal floor `0.50` and diagonal continuous formula `1.00` at $R = 2$ bits, whereas the true vector conditional mean $\mathbb{E}[T|X] = AX$ has zero floor and simple 2-bit vector-decoded sign coding $A\sqrt{2/\pi}\,\mathrm{sign}(X)$ achieves exact MSE $\frac{5}{2}(1 - 2/\pi) = 0.90845 < 1.00$ (MC `0.90647`). Accordingly, all diagonal-model curves reported in Section 5 are **fitted diagonal-decoder references**, not general vector Shannon lower bounds.*

*Proof.* Centroid orthogonality $\mathbb{E}[Q_b(\tilde{u})^2] = \mathbb{E}[\tilde{u} Q_b(\tilde{u})] = 1 - d(b)$ yields Parts 1–2; direct evaluation of $\mathrm{tr}(A^\top A)(1 - 2/\pi)$ proves `C5b`. $\square$

**Proposition 6 (Linear Oblique Projector Conditioning Bound & Orthogonality-Conditional Scaling Identity, `C6`).** *Let $V_z \in \mathbb{R}^{d_B \times r}$ ($r \le N_{\mathrm{tr}} \ll d_B$) span $M^{1/2}$-whitened training states, defining the linear oblique projector $P_M = M^{-1/2} V_z V_z^\top M^{1/2}$.*
1. *(Kantorovich–Wielandt Conditioning Bound):* $P_M$ satisfies $P_M^2 = P_M$ and $P_M y_{\mathrm{tr}} = y_{\mathrm{tr}}$ on the training span, yet attains worst-case Euclidean operator norm
$$\|P_M\|_2 \;=\; \|M^{-1/2} V_z V_z^\top M^{1/2}\|_2 \;\le\; \frac{1}{2}\left(\sqrt{\kappa(M)} + \frac{1}{\sqrt{\kappa(M)}}\right),$$
*attained sharply in 2D (`27.69` at $\kappa = 3064$) and bounded to $\le 1.739$ whenever $\kappa(M_{\mathrm{clip}}) \le 10$ ($\le 1.250$ for $\kappa \le 4$). Because the quantized codec additionally truncates, quantizes, shrinks, and rescales coordinates, $\|P_M\|_2$ is a **worst-case linear conditioning bound** rather than the exact gain experienced by every quantized vector; Section 5.4 therefore measures attained held-out amplification and next-layer nonlinear remainder directly under full-precision rank-32 projection.*
2. *(Conditional Scalar-Rescaling Identity & `C6`):* *Conditional on an estimator $\hat{h}$ satisfying the exact $M$-orthogonality condition $\mathbb{E}[\langle t - \hat{h}, \hat{h} \rangle_M] = 0$, any scalar multiplier $s > 0$ obeys $\mathbb{E}\|M^{1/2}(s\hat{h} - t)\|_2^2 = \mathbb{E}\|M^{1/2}(\hat{h} - t)\|_2^2 + (s - 1)^2 \mathbb{E}\|M^{1/2}\hat{h}\|_2^2$ (strictly increasing in $|s-1|$). Conversely, for a mis-scaled estimator $\hat{h} = c\,\hat{h}_{\mathrm{MMSE}}$ with $c \neq 1$ (`C6`), orthogonality fails and $s^* = 1/c$ strictly reduces distortion (`109.42 -> 84.48`); on real transformer states, diagonal fitted decoders need not satisfy exact vector orthogonality.*

*Proof.* Part 1 follows from the Kantorovich inequality on SPD $M$ (sharp 2D attainment via $v = (1,1)^\top/\sqrt{2}$); Part 2 expands $\|M^{1/2}((s-1)\hat{h} + (\hat{h} - t))\|_2^2$. $\square$

## 4. End-to-End Codec Protocol, Supervision Accounting, and Inference

**Compact End-to-End Encoder–Decoder Algorithm (Strictly Inductive, Zero Test-Batch Statistics).**
1. *Frozen Cross-Model Bridge (`XModel` only):* Fit ONE global scaled-orthogonal Procrustes map $W_{\mathrm{PK}} = s_{\mathrm{PK}} Q$ on `408` disjoint unlabeled training states across domains (`0` test overlap), yielding centered bridge predictions $y_{\mathrm{tr}} = (h_{A,\mathrm{tr}} - \mu_A) W_{\mathrm{PK}}^\top$ and recipient targets $t_{\mathrm{tr}} = h_{B,\mathrm{tr}} - \mu_B$ (for `SelfComp`, $y = t$).
2. *Unlabeled Recipient Sensitivity Extraction:* Compute recipient Pullback-Fisher matrix $\hat{\mathcal{I}}$ strictly on training prompts:
   - `D1 GSM8K`: `96` worked-solution prefixes up to operand `z` (**zero annotated continuation suffixes after `z`**), extracting delayed sensitivity over `52`-token **greedy self-generated recipient continuations** using frozen recipient softmax targets (`n_rad = 4` Rademacher probes; recipient agreement on `N_te = 64` verified 1-token operand counterfactuals `y_orig == final_ans`, `y_cf != y_orig` is distinct from independent mathematical verification).
   - `D2 Entities` (`64` train / `64` unseen test balanced biographies; blind `Someone` query across `prof`, `gen`, `ctry`, `5`-token greedy decoding) & `D3 Lexical` (`64` train / `64` unseen test concrete nouns; blind `Word: item` query across `cat` and accent-stripped `fr`, `5`-token greedy decoding).
   Form $M = M_{\mathrm{code}}$ (unclipped `p=0.5`), $M_{\mathrm{p025}}$ (`p=0.25`), or $M_{\mathrm{clip}}(\kappa_{\max})$ (`kappa <= 10` or `4`).
3. *Offline F-KLT & Bit Allocation:* Form $Z_{\mathrm{tr}} = Y_{\mathrm{tr}} M^{1/2}$ and thin SVD $Z_{\mathrm{tr}} = U S V_z^\top$. Project $c_{\mathrm{tr}} = Z_{\mathrm{tr}} V_z$ (std $\sigma_{b,j}$) and $c_{t,\mathrm{tr}} = T_{\mathrm{tr}} M^{1/2} V_z$ (std $\sigma_{t,j}$). Estimate coordinate correlations $\hat{\rho}_j^+ = \max(0, \mathrm{Corr}(c_{\mathrm{tr},j}, c_{t,\mathrm{tr},j}))$ and diagonal slopes $\hat{\beta}_j = \hat{\rho}_j^+ \sigma_{t,j} / \sigma_{b,j}$. Allocate $R \in \{16,32,64,128,256\}$ bits across $b_j \in \{0..4\}$ by discrete RWF on $\sigma_{b,j}^2$ (`Naive`) or $(\hat{\rho}_j^+ \sigma_{t,j})^2$ (`Wiener`), or allocate uniform $b \in \{1,2,4\}$ or `float16` ($k = R/16$).
4. *Wire Encoding, Decoding, and Exact Scaling Rules (`0` Header Bits Unless `PerVecNorm16`):* Given test state $y_{\mathrm{te}}$, project $u_j = (y_{\mathrm{te}}^\top M^{1/2} V_{z,j}) / \sigma_{b,j}$, transmit $b_j$-bit Gaussian Lloyd–Max index for active modes (`R` total wire bits), and decode $\hat{y}_{\mathrm{te}} = (\sum_{b_j>0} g_j Q_{b_j}(u_j) V_{z,j}^\top) M^{-1/2}$ ($g_j = \sigma_{b,j}$ unshrunk; $g_j = \hat{\beta}_j \sigma_{b,j}$ Wiener-shrunk). Finally multiply by ONE offline calibration scalar:
   - **`s_amb` (ratio of mean Euclidean norms):** $s_{\mathrm{amb}} = \frac{\frac{1}{N_{\mathrm{tr}}}\sum_i \|t_{\mathrm{tr},i}\|_2}{\frac{1}{N_{\mathrm{tr}}}\sum_i \|\hat{y}_{\mathrm{tr},i}\|_2}$,
   - **`s_fisher` (ratio of RMS $M$-metric norms):** $s_{\mathrm{fisher}} = \sqrt{\frac{\frac{1}{N_{\mathrm{tr}}}\sum_i \|M^{1/2} t_{\mathrm{tr},i}\|_2^2}{\frac{1}{N_{\mathrm{tr}}}\sum_i \|M^{1/2} \hat{y}_{\mathrm{tr},i}\|_2^2}}$,
   - **`s = 1.0`:** unrescaled reconstruction; inject $\mu_B + s \hat{y}_{\mathrm{te}}$ at recipient layer $\ell_B$.

**Matched Statistical Inference.** Every 3-domain equal-domain macro contrast uses an exact equal-domain (`1/3` per domain) Monte Carlo item-clustered paired sign-flip test (`B = 50,000`; exact enumeration when $m \le 18$) with domain-stratified cluster bootstrap 95% CIs and unified Holm–Bonferroni adjustment (Stage 1: `47/263` macro, `47/135` per-domain; Stage 2: `28/390` macro). Full model paths, package versions, and replay boundaries are archived in Appendix A.

### Table 1: Codec Design Matrix, Per-State Wire-Bit Accounting, and Supervision Provenance (100% Strictly Inductive Training-Only Calibration)

| Codec Arm | Metric (`M`, `kappa` Cap) | Bit Allocation Rule | Coordinate Shrinkage | Scale Rule (`0` Header Bits Unless Noted) | Wire Payload (`R` bits) | Task Gold / Suffix Annot. |
|---|---|---|---|---|---|---|
| `PK_Full` / `Self_Swap` (Ref) | None | Full `d_B`-dim FP16 | None | None | `65,536` b (`d=4096`) / `57,344` b (`d=3584`) | **0** / **0** |
| `Ambient_PCA_RWF` | `I_d` (`kappa=1`) | Discrete Lloyd-Max RWF on `lambda_j(Sigma)` | None (`1.0`) | `s_amb` (mean-L2 ratio) or `s=1` | `R` bits (`2–32` B) | **0** / **0** |
| `Ambient_Hadamard_1b` | `I_d` (`kappa=1`) | Haar rotation + 1-bit Lloyd-Max on top-`R` | None (`1.0`) | `s_amb` (mean-L2 ratio) | `R` bits (`2–32` B) | **0** / **0** |
| `Fisher_FP16_Matched` (`_42`) | `M_code (p=0.5)` (unclipped) | Literal `float16` on top-`k=R/16` F-KLT modes | None (`1.0`) | `s_amb` (mean-L2 ratio) | `R` bits (`2–32` B) | **0** / **0** |
| `Fisher_Unif_1b / 2b / 4b` | `M_code (p=0.5)` (unclipped) | Uniform `b in {1,2,4}` on top-`R/b` F-KLT modes | None (`1.0`) | `s_amb` (mean-L2 ratio) | `R` bits (`2–32` B) | **0** / **0** |
| `Fisher_RWF_Naive` | `M_code (p=0.5)` (unclipped) | Discrete RWF on raw bridge variance `lambda_j` | None (`1.0`) | `s_amb` (mean-L2 ratio) | `R` bits (`2–32` B) | **0** / **0** |
| `Fisher_RWF_ShrunkOnly` | `M_code (p=0.5)` (unclipped) | Discrete RWF on raw bridge variance `lambda_j` | Wiener `beta_j` | `s_amb` (mean-L2 ratio) | `R` bits (`2–32` B) | **0** / **0** |
| `Wiener_Fisher_RWF` (`M_p05`) | `M_code (p=0.5)` (unclipped) | Discrete RWF on diag signal `rho_j^2 tau_j` | Wiener `beta_j` | `s_amb` (mean-L2 ratio, `0` header b) | `R` bits (`2–32` B) | **0** / **0** |
| `Wiener_TierRot` / `PerVecNorm16` | `M_code (p=0.5)` (unclipped) | Wiener RWF + Haar tier rot / `R-16` + FP16 norm | Wiener `beta_j` | `0` b (`TierRot`) / **16 b** (`PerVecNorm16`) | `R` bits (`4, 8` B) | **0** / **0** |
| `Wiener_clip10_s_fisher` (Clipped) | `M_clip10` (`kappa<=10`) | Discrete RWF on diag signal `rho_j^2 tau_j` | Wiener `beta_j` | `s_fisher` (RMS `M`-norm ratio, `0` header b) | `R` bits (`2–32` B) | **0** / **0** |
| `Wiener_clip10_s1` / `clip4_s1` | `M_clip` (`kappa<=10` / `<=4`) | Discrete RWF on diag signal `rho_j^2 tau_j` | Wiener `beta_j` | `s = 1.0` unrescaled (`0` header b) | `R` bits (`2–32` B) | **0** / **0** |

## 5. Results

### 5.1 Low-Bit Frontiers vs. `FP16`, Diagonal Wiener Attribution, & Unclipped `Qwen2.5-Inst` Failure

Tables 2–3 and Figures 1–2 report the Stage 1 unclipped `M_code` benchmark (`139,776` verified continuations, `0` mismatches):
- **Discrete Low-Bit Coding Outperforms Matched-Bitrate `FP16` Across Every Architecture:** Across all 4 pairs (`XModel`), `Wiener_Fisher_RWF` beats matched-bitrate `Fisher_FP16_Matched` at every budget: `41.7%` vs. `20.9%` at `16` bits, `48.5%` vs. `27.4%` (**`+21.1 pp`**, $p_{H,\mathrm{mac}} = 0.0053$) at `32` bits, and `51.7%` vs. `38.9%` (**`+12.9 pp`**, $p_{H,\mathrm{mac}} = 0.0053$) at `64` bits, reducing step-0 `D1 KL_0` from `0.826` to `0.637` bits. Because measured F-KLT ratios (`lam1/lam16 = 10.0–14.8`, Table 4) exceed $\rho^* = 2.589$, discrete RWF also beats uniform 1-bit (`+6.1 pp` at `64` bits, $p_{H,\mathrm{mac}} = 0.0053$).
- **Important Negative Finding — Diagonal Wiener Re-Allocation Does Not Consistently Improve Over Naive Fisher Allocation:** Separating the low-bit gain from the noisy-source component reveals that `Wiener_Fisher_RWF` does **not** consistently beat `Fisher_RWF_Naive` on pooled `XModel` (`48.5%` vs. `47.1%` at `32` bits, but **`51.7%` vs. `52.0%`** at `64` bits and **`55.1%` vs. `56.6%`** at `256` bits). Consistent with Table 4 (`rho_1..8 = 0.80–0.94`, `rho_17..32 = 0.75–0.86`), training bridge correlations remain high across the active modes, so Proposition 5's low-SNR anti-coding cutoff rarely triggers and the dominant empirical benefit arises from low-bit allocation over `FP16` rather than diagonal Wiener weighting.
- **Recipient-Specific Unclipped Reversal Behind Ambient Baselines:** Ambient low-bit quantization already captures much of the gain over `FP16`: at `64` bits, pooled `XModel` `Ambient_PCA_RWF` reaches `54.1%` and `Ambient_Hadamard_1b` reaches `54.4%`, exceeding unclipped `Wiener_Fisher_RWF` (`51.7%`). Table 3 localizes this reversal: unclipped `Wiener_Fisher_RWF` wins on `SelfComp Uniq-3` (`56.0%` vs. `53.7%` at `32` bits; `63.9%` vs. `61.0%` at `64` bits) and on `Mistral -> Llama3.1` (`+7.7 pp` over `Ambient_PCA` at `32` bits, $p_{H,\mathrm{mac}} = 0.0053$), yet **drops `-5.0` to `-11.0 pp` behind `Ambient_PCA_RWF` on both pairs targeting `Qwen2.5-7B-Instruct L6`**, pulling pooled unclipped `XModel` at `256` bits down to `55.1%` vs. `60.5%`.

### Table 2: Primary Equal-Domain 3-Domain Macro Rate-Distortion Frontier (`16–256` Wire Bits, Unclipped `M_code` Suite; `SelfComp` Uniq-3 Ref: `B_Alone=10.7%`, `Self_Swap=88.7%`; `XModel` All-4 Ref: `PK_Full=62.0%`; Bold = Row Winner; Matched `MACRO3` `p_mac / pH_mac`)

| Regime & Wire Budget `R` (`Comp vs 4096-d FP16`) | `Amb_PCA_RWF` | `Amb_Had_1b` | `Fish_FP16` | `Fish_1b` | `Fish_2b` | `Fish_4b` | `Fish_RWF_Naive` | `Wiener_Fish_RWF` | `p_mac / pH_mac` (`Wiener vs FP16` ; `Wiener vs AmbPCA`) |
|---|---|---|---|---|---|---|---|---|---|
| SelfComp Uniq-3 `R=16b` (`2B`, `4096x`) | 45.2% | 46.3% | 22.2% | 47.9% | 46.4% | 40.9% | **49.1%** | **49.1%** | 2.00e-05/0.0053 ; 0.0055/1.0000 |
| SelfComp Uniq-3 `R=32b` (`4B`, `2048x`) | 53.7% | 53.8% | 31.7% | 53.3% | **56.9%** | 49.9% | 56.0% | 56.0% | 2.00e-05/0.0053 ; 0.0909/1.0000 |
| SelfComp Uniq-3 `R=64b` (`8B`, `1024x`) | 61.0% | 62.5% | 40.8% | 55.6% | 63.5% | 59.8% | **63.9%** | **63.9%** | 2.00e-05/0.0053 ; 0.0285/1.0000 |
| SelfComp Uniq-3 `R=128b` (`16B`, `512x`) | 67.5% | 66.2% | 50.5% | 56.9% | 65.9% | 67.4% | **70.3%** | **70.3%** | 2.00e-05/0.0053 ; 0.0180/1.0000 |
| SelfComp Uniq-3 `R=256b` (`32B`, `256x`) | 69.6% | 66.2% | 60.4% | 56.9% | 66.7% | **71.6%** | 71.1% | 71.1% | 2.00e-05/0.0053 ; 0.2630/1.0000 |
| XModel All-4 `R=16b` (`2B`, `4096x`) | 41.3% | 41.9% | 20.9% | 40.9% | 40.2% | 39.4% | **42.1%** | 41.7% | 2.00e-05/0.0053 ; 0.7488/1.0000 |
| XModel All-4 `R=32b` (`4B`, `2048x`) | 47.5% | 47.7% | 27.4% | 43.9% | 45.6% | 43.4% | 47.1% | **48.5%** | 2.00e-05/0.0053 ; 0.4474/1.0000 |
| XModel All-4 `R=64b` (`8B`, `1024x`) | 54.1% | **54.4%** | 38.9% | 45.6% | 49.7% | 49.7% | 52.0% | 51.7% | 2.00e-05/0.0053 ; 0.0356/1.0000 |
| XModel All-4 `R=128b` (`16B`, `512x`) | **58.5%** | 55.9% | 43.6% | 46.3% | 53.5% | 53.1% | 55.6% | 55.5% | 2.00e-05/0.0053 ; 0.0037/0.7254 |
| XModel All-4 `R=256b` (`32B`, `256x`) | **60.5%** | 55.9% | 49.5% | 46.3% | 54.4% | 56.4% | 56.6% | 55.1% | 2.00e-05/0.0053 ; 2.00e-05/0.0053 |

![Pooled equal-domain 3-domain macro Rate-Distortion frontiers across 16 to 256 wire bits comparing unclipped and spectrally clipped Wiener-Fisher-RWF against FP16 and Ambient PCA](figures/fig1_rate_distortion_frontiers.png)

### Table 3: Per-Domain and Per-Pair Cross-Family Breakdown at `R = 32b` (`4 B`) and `R = 64b` (`8 B`) Under Unclipped `M_code` (Isolating the `Llama/Mistral` Gain vs. `Qwen2.5-Inst` Reversal; Bold = Row Winner)

| Scope & Bitrate (`Full-Rank Ref`) | `Amb_PCA_RWF` | `Amb_Had_1b` | `Fish_FP16` | `Fish_1b` | `Fish_2b` | `Fish_RWF_Naive` | `Fish_ShrunkOnly` | `Wiener_Fish_RWF` | Matched `p / pH` (`vs FP16` ; `vs AmbPCA`) |
|---|---|---|---|---|---|---|---|---|---|
| Pooled `XModel R=32b` — D1 GSM8K CoT (PK=53.9%) | 21.5% | 25.0% | 5.1% | **27.7%** | 25.8% | 25.8% | 26.2% | **27.7%** | 2.00e-05/0.0027 ; 0.0393/1.0000 |
| Pooled `XModel R=32b` — D2 Entities (PK=74.5%) | 73.0% | **73.3%** | 47.4% | 64.8% | 69.1% | 71.1% | 71.2% | 71.6% | 2.00e-05/0.0027 ; 0.4345/1.0000 |
| Pooled `XModel R=32b` — D3 Lexical (PK=57.6%) | **48.0%** | 44.9% | 29.7% | 39.1% | 41.8% | 44.5% | 45.3% | 46.1% | 2.00e-05/0.0027 ; 0.2738/1.0000 |
| Pooled `XModel R=64b` — D1 GSM8K CoT (PK=53.9%) | 33.2% | 33.6% | 9.0% | 32.0% | 34.4% | 35.2% | **35.5%** | 34.8% | 2.00e-05/0.0027 ; 0.6422/1.0000 |
| Pooled `XModel R=64b` — D2 Entities (PK=74.5%) | **77.3%** | 77.0% | 64.5% | 64.1% | 71.6% | 74.5% | 73.0% | 72.8% | 4.00e-05/0.0042 ; 0.0040/0.3184 |
| Pooled `XModel R=64b` — D3 Lexical (PK=57.6%) | 51.8% | **52.5%** | 43.2% | 40.8% | 43.2% | 46.5% | 46.9% | 47.7% | 0.0102/0.7854 ; 0.0135/0.9826 |
| `Mistral->Llama3.1` `R=32b` (PK=63.3%) | 44.0% | 44.2% | 24.6% | 44.7% | 47.7% | 49.9% | 51.6% | **51.7%** | 2.00e-05/0.0053 ; 2.00e-05/0.0053 |
| `Mistral->Llama3.1` `R=64b` (PK=63.3%) | 53.8% | 53.4% | 40.5% | 44.4% | 50.7% | 54.3% | 55.5% | **55.6%** | 2.00e-05/0.0053 ; 0.4294/1.0000 |
| `Llama3.1->Mistral` `R=32b` (PK=64.3%) | 48.2% | 50.3% | 29.3% | 48.0% | 48.7% | 51.6% | 50.9% | **52.5%** | 2.00e-05/0.0053 ; 0.0486/1.0000 |
| `Llama3.1->Mistral` `R=64b` (PK=64.3%) | 55.1% | 55.8% | 41.0% | 49.4% | 54.4% | **56.4%** | 55.7% | 55.1% | 2.00e-05/0.0053 ; 1.0000/1.0000 |
| `Qwen2.5->Qwen2.5-Inst` `R=32b` (PK=66.9%) | 53.7% | **56.6%** | 26.9% | 46.8% | 47.7% | 49.1% | 48.6% | 48.4% | 2.00e-05/0.0053 ; 0.0481/1.0000 |
| `Qwen2.5->Qwen2.5-Inst` `R=64b` (PK=66.9%) | 60.1% | **64.7%** | 36.4% | 52.3% | 53.1% | 55.3% | 54.8% | 55.1% | 2.00e-05/0.0053 ; 0.0370/1.0000 |
| `gemma2->Qwen2.5-Inst` `R=32b` (PK=53.5%) | **44.2%** | 39.8% | 28.6% | 36.0% | 38.2% | 37.9% | 39.2% | 41.2% | 2.00e-05/0.0053 ; 0.1661/1.0000 |
| `gemma2->Qwen2.5-Inst` `R=64b` (PK=53.5%) | **47.4%** | 43.6% | 37.7% | 36.5% | 40.6% | 42.1% | 41.3% | 41.1% | 0.1212/1.0000 ; 0.0026/0.5240 |

![Per-domain and per-pair cross-family transfer breakdown at 8 bytes (R = 64 bits) comparing unclipped p05 against spectrally clipped Wiener-clip10-sF](figures/fig2_per_domain_and_per_pair_64b.png)

### 5.2 Telemetry, Fitted Diagonal-Model References, Rotation Neutrality, & Header Cost

Table 4 and Figure 3B connect empirical outcomes to Propositions 2–5 under strict scope:
- **Fitted Diagonal-Model References vs. Held-Out Distortion (Figure 3B):** On `D1`, the fitted diagonal-model continuous (`0.298`) and discrete Lloyd–Max (`0.323`) references lie below held-out unrescaled distortion (`0.507` at `64` bits). Per Proposition 5 (`C5b`), these diagonal curves are **not** general vector Shannon lower bounds; the gap between fitted diagonal reference and held-out distortion reflects a mixture of finite-sample estimation error ($N_{\mathrm{tr}} = 64 \ll d_B$), train-to-test distributional mismatch, and diagonal-decoder restriction. Across every pair, adding `s_amb` rescaling further increases held-out `M_p05` distortion (`0.507` upward).
- **`E[|u|]` Rotation Neutrality (`Prop 3`) & Zero-Header Efficiency (`Prop 4`):** Measured top-16 F-KLT coordinates exhibit $\mathbb{E}|u| = 0.789\text{--}0.805$, close to the Gaussian benchmark $\sqrt{2/\pi} = 0.798$ (with excess kurtosis `-0.09..+0.21`; note Proposition 3 `C3b` that $\mathbb{E}|u|$ directly—not kurtosis alone—governs 1-bit rotation). Consistent with $\mathbb{E}|u| \approx \sqrt{2/\pi}$, `TierRot` is neutral (`+0.11 pp`, $p = 0.9363$ at `32` bits; `-0.17 pp`, $p = 0.8614$ at `64` bits). By contrast, spending 16 bits on per-vector `FP16` norm headers (`PerVecNorm16`) significantly degrades accuracy (`-6.51 pp`, $p = 2.00e-05$ at `32` bits; `-2.34 pp`, $p = 0.0033$ at `64` bits).

### Table 4: Mechanistic Telemetry (`Prop 2` Spectrum vs `rho*=2.589`, `Prop 3` `E[abs(u)]` & `TierRot`, `Prop 4` Header Cost, & Fitted Diagonal-Decoder Model Reference on `D1`)

| Pair / Pooled Diagnostic | `D1` F-KLT `lam1/lam16` (`Diag`) | `D1` Top-16 `E[abs(u)]` / Kurt. | `D1` Cross-Fam `rho_1..8` / `rho_17..32` | `R=64b` `D1` Diag-Model Ref (`Cont.` / `Disc-LM` / Emp. `s=1` / `s_amb`) | `R=64b` `Wiener` vs `TierRot` vs `PerVecNorm16` |
|---|---|---|---|---|---|
| `Mistral->Llama3.1` | `12.5` (`17.7`) | `0.802` / `-0.09` | `0.94` / `0.86` | `0.263` / `0.293` / `0.480` / `0.509` | 55.6% / 55.3% / 53.6% |
| `Llama3.1->Mistral` | `14.7` (`26.4`) | `0.805` / `-0.03` | `0.90` / `0.82` | `0.255` / `0.272` / `0.414` / `0.414` | 55.1% / 54.2% / 52.1% |
| `Qwen2.5->Qwen2.5-Inst` | `14.8` (`23.5`) | `0.797` / `+0.18` | `0.94` / `0.85` | `0.224` / `0.250` / `0.410` / `0.468` | 55.1% / 56.4% / 51.9% |
| `gemma2->Qwen2.5-Inst` | `10.0` (`14.2`) | `0.789` / `+0.21` | `0.80` / `0.75` | `0.449` / `0.475` / `0.723` / `0.924` | 41.1% / 40.3% / 39.9% |
| **Pooled All-4 `XModel R=32b`** | `KL0` (`bits`): `FP16=0.935` vs `Wiener=0.707` | `TierRot vs Wiener`: `+0.11 pp` (`p=0.9363`) | `PerVecNorm16 vs Wiener`: `-6.51 pp` (`p=2.00e-05`) | Live `C5` max err `1.1e-13` | 48.5% / 48.6% / 42.0% |
| **Pooled All-4 `XModel R=64b`** | `KL0` (`bits`): `FP16=0.826` vs `Wiener=0.637` | `TierRot vs Wiener`: `-0.17 pp` (`p=0.8614`) | `PerVecNorm16 vs Wiener`: `-2.34 pp` (`p=0.0033`) | Live `C5` max err `1.1e-13` | 51.7% / 51.6% / 49.4% |

### 5.3 Spectral Clipping Dissection Across All 3 Recipients and 4 Pairs (`Table 5`, `Figure 3A`)

Stage 2 (`120,960` verified continuations, `0` mismatches) evaluates scaling (`s_amb`, `s = 1.0`, `s_fisher`) and metric conditioning (`M_p05`, `M_p025`, `M_clip10`, `M_clip4`) across all 3 recipients and 4 pairs:
- **Scaling Alone Does Not Fix Unclipped `M_p05` on `Qwen2.5-Inst`:** Unclipped `M_p05` carries large linear condition numbers (`kappa = 985 / 1952 / 3064`) and worst-case linear projector norms (`6.15 / 12.97 / 13.64` on `Qwen2.5-Inst`; `5.78–10.01` on `Llama`; `5.92–10.80` on `Mistral`). Switching scaling alone (`s_amb -> s=1.0 -> s_fisher`) on unclipped `M_p05` leaves `Qwen2.5-Inst SelfComp 64b` unchanged (`56.7% -> 56.0% -> 56.9%`).
- **Two-Sided Spectral Clipping (`M_clip10`, $\kappa \le 10$) Significantly Repairs Unclipped `M_p05`, Restoring Parity with `Ambient_PCA_RWF`:** Clamping $\kappa \le 10$ reduces worst-case linear projector norm to `1.15` (`<= 1.739`). Combined with `s_fisher`, `Wiener_clip10_s_fisher` produces a Holm-significant recovery over unclipped `Wiener_p05_s_amb` at `256` bits: **`+8.4 pp`** on `Qwen2.5-Inst XModel` (`53.2% -> 61.6%`, $p_{H,\mathrm{mac}} = 0.0078$) and **`+4.60 pp`** pooled across all 4 pairs (`56.8% -> 61.4%`, 95% CI `[+2.56, +6.55]`, $p_{H,\mathrm{mac}} = 0.0221$), plus `+6.9 pp` on `Qwen2.5-Inst SelfComp 64b` (`56.7% -> 63.6%`, $p_{\mathrm{mac}} = 0.0032$, $p_{H,\mathrm{mac}} = 1.0000$ across `390` tests).
- **Honest Comparison vs. `Ambient_PCA_RWF` and Rate/Architecture Trade-Offs:** Crucially, spectral clipping **restores parity with `Ambient_PCA_RWF` rather than proving general superiority over it**: on pooled `XModel`, `Wiener_clip10_s_fisher` vs. `Ambient_PCA_s_amb` is `53.7%` vs. `54.3%` at `64` bits (`p = 0.5980`), `58.5%` vs. `58.2%` at `128` bits (`p = 0.7520`), and `61.4%` vs. `60.8%` at `256` bits (`+0.59 pp [-0.82, +2.00]`, $p = 0.4438$, non-significant); on `Qwen2.5-Inst XModel 256b`, both round identically to `61.6%` (`p = 1.0000`). Moreover, on `Llama+Mistral SelfComp` (`64b`), `clip10_sF` improves over `Ambient_PCA` (`64.3%` vs. `60.6%`, `p = 0.0223`) yet trails unclipped `p05` (`67.3%`, `-3.0 pp`), while gentler tempering `Wiener_p025_s1` reaches the highest pooled `SelfComp` at `128–256` bits (`71.0% / 75.1%` vs. `Ambient_PCA 69.3%`).

### Table 5: Finite-Sample Oblique Projector Blow-Up Dissection & Two-Sided Spectral Clipping Repair Across All 3 Recipients and All 4 Pairs (Bold = Row Winner; Matched `MACRO3` `p_mac / pH_mac`)

| Scope & Bitrate (`op_norm(P_M)`: `p05 -> clip10`) | `Amb_PCA_s_amb` | `Amb_PCA_s1` | `Wiener_p05_s_amb` | `Wiener_p05_s1` | `Wiener_p025_s1` | `Wiener_clip4_s1` | `Wiener_clip10_s1` | `Wiener_clip10_sF` | `clip10_sF` `p_mac / pH_mac` (`vs p05_s_amb` ; `vs Amb_PCA`) |
|---|---|---|---|---|---|---|---|---|---|
| `Qwen2.5-Inst (RMS 21–50) SelfComp R=32b` (`13.64->1.16`) | **56.6%** | 56.2% | 50.1% | 47.1% | 50.7% | 56.2% | 55.7% | 56.3% | 0.0120/1.0000 ; 0.9162/1.0000 |
| `Qwen2.5-Inst (RMS 21–50) SelfComp R=64b` (`13.64->1.16`) | 62.2% | 62.8% | 56.7% | 56.0% | 58.5% | 62.2% | 62.5% | **63.6%** | 0.0032/1.0000 ; 0.5633/1.0000 |
| `Qwen2.5-Inst (RMS 21–50) SelfComp R=128b` (`13.64->1.16`) | 66.8% | 65.3% | 63.7% | 63.9% | 64.7% | 67.1% | 68.5% | **68.8%** | 0.0156/1.0000 ; 0.2132/1.0000 |
| `Qwen2.5-Inst (RMS 21–50) SelfComp R=256b` (`13.64->1.16`) | 67.7% | 67.2% | 61.6% | 61.3% | 67.5% | 66.0% | **68.1%** | 67.8% | 0.0060/1.0000 ; 1.0000/1.0000 |
| `Llama+Mistral (RMS 0.8–5) SelfComp R=64b` (`10.80->1.16`) | 60.6% | 60.2% | **67.3%** | 65.8% | 66.1% | 63.1% | 63.4% | 64.3% | 0.0772/1.0000 ; 0.0223/1.0000 |
| `Llama+Mistral (RMS 0.8–5) SelfComp R=256b` (`10.80->1.16`) | 70.0% | 70.0% | 76.3% | 76.6% | **78.9%** | 70.6% | 70.6% | 72.0% | 0.0009/0.3202 ; 0.0531/1.0000 |
| **Pooled Uniq-3 `SelfComp R=16b`** (`max 13.64->1.16`) | 45.2% | 44.7% | **48.2%** | 45.8% | 46.6% | 43.8% | 45.4% | 46.9% | 0.3415/1.0000 ; 0.1803/1.0000 |
| **Pooled Uniq-3 `SelfComp R=32b`** (`max 13.64->1.16`) | 53.7% | 52.4% | **56.4%** | 54.2% | 55.7% | 54.0% | 55.9% | 56.1% | 0.8657/1.0000 ; 0.0448/1.0000 |
| **Pooled Uniq-3 `SelfComp R=64b`** (`max 13.64->1.16`) | 61.2% | 61.1% | 63.7% | 62.5% | 63.6% | 62.8% | 63.1% | **64.1%** | 0.8373/1.0000 ; 0.0218/1.0000 |
| **Pooled Uniq-3 `SelfComp R=128b`** (`max 13.64->1.16`) | 67.2% | 66.4% | 70.7% | 70.3% | **71.0%** | 68.4% | 70.2% | 70.7% | 1.0000/1.0000 ; 0.0002/0.0866 |
| **Pooled Uniq-3 `SelfComp R=256b`** (`max 13.64->1.16`) | 69.3% | 69.0% | 71.4% | 71.5% | **75.1%** | 69.0% | 69.8% | 70.6% | 0.4842/1.0000 ; 0.0998/1.0000 |
| `Qwen2.5-Inst XModel (2 Pairs) R=32b` (`13.64->1.16`) | **48.6%** | 44.2% | 46.0% | 45.2% | 42.7% | 46.6% | 47.6% | 48.4% | 0.1553/1.0000 ; 0.8884/1.0000 |
| `Qwen2.5-Inst XModel (2 Pairs) R=64b` (`13.64->1.16`) | 53.6% | 49.2% | 50.2% | 48.0% | 48.6% | 52.6% | 53.3% | **53.7%** | 0.0307/1.0000 ; 0.9769/1.0000 |
| `Qwen2.5-Inst XModel (2 Pairs) R=128b` (`13.64->1.16`) | **58.1%** | 55.3% | 52.3% | 52.0% | 54.1% | 56.7% | 57.2% | 58.0% | 0.0003/0.1080 ; 0.9475/1.0000 |
| `Qwen2.5-Inst XModel (2 Pairs) R=256b` (`13.64->1.16`) | 61.6% | 57.9% | 53.2% | 52.2% | 56.8% | **62.3%** | 61.1% | 61.6% | 2.00e-05/0.0078 ; 1.0000/1.0000 |
| `Llama+Mistral XModel (2 Pairs) R=64b` (`10.80->1.16`) | 55.0% | 53.7% | 54.5% | 53.9% | **56.7%** | 54.7% | 53.5% | 53.7% | 0.5695/1.0000 ; 0.3507/1.0000 |
| `Llama+Mistral XModel (2 Pairs) R=256b` (`10.80->1.16`) | 59.9% | 59.1% | 60.3% | 59.9% | 60.7% | 60.2% | 59.8% | **61.1%** | 0.6069/1.0000 ; 0.2781/1.0000 |
| **Pooled All-4 `XModel R=16b`** (`max 13.64->1.16`) | 40.9% | 38.4% | **42.3%** | 41.6% | 40.6% | 39.7% | 39.2% | 41.5% | 0.5134/1.0000 ; 0.5964/1.0000 |
| **Pooled All-4 `XModel R=32b`** (`max 13.64->1.16`) | 47.7% | 44.8% | 47.8% | 46.8% | 45.9% | 46.5% | 46.9% | **48.3%** | 0.6933/1.0000 ; 0.5672/1.0000 |
| **Pooled All-4 `XModel R=64b`** (`max 13.64->1.16`) | **54.3%** | 51.4% | 52.4% | 51.0% | 52.6% | 53.6% | 53.4% | 53.7% | 0.2264/1.0000 ; 0.5980/1.0000 |
| **Pooled All-4 `XModel R=128b`** (`max 13.64->1.16`) | 58.2% | 56.3% | 55.9% | 55.1% | 56.6% | 57.2% | 57.6% | **58.5%** | 0.0131/1.0000 ; 0.7520/1.0000 |
| **Pooled All-4 `XModel R=256b`** (`max 13.64->1.16`) | 60.8% | 58.5% | 56.8% | 56.1% | 58.8% | 61.2% | 60.4% | **61.4%** | 6.00e-05/0.0221 ; 0.4438/1.0000 |

### 5.4 Controlled Full-Precision Trust-Region Dissection & Unlabeled Adaptive $\hat{\kappa}^*$ (`Table 6`, `Figure 3C`)

Because changing $\kappa$ inside a quantized cross-family codec simultaneously alters the basis, bit allocation, and fitted gains, Stage 2 alone cannot isolate oblique conditioning from quantization effects. To test the conditioning mechanism cleanly, Table 6 and Figure 3C strip away quantization, cross-model bridges, Wiener gains, and scalar rescaling (`s = 1.0`, exact full-precision rank-$k=32$ oblique projection $P_{M(\kappa), 32}$ on `D2 + D3`) and sweep $\kappa \in \{1, 3, 10, 30, 100, 300, 1000, \infty\}$ across three contrasting architectures: `Qwen2.5-7B-Instruct L6`, `Llama-3.1-8B L6`, and autonomous looped `Ouro-2.6B-Thinking` (`T = 4`, `L8`). Alongside `op_norm(P_{M,32})`, we directly measure **attained held-out Fisher error $\varepsilon_F$**, **attained held-out ambient error $\varepsilon_{\mathrm{amb}}$**, **next-layer nonlinear Taylor remainder $\Delta_{\mathrm{NL}}$** at layer $\ell_B + 1$ (via finite-difference linearization along the actual projection error $\hat{y} - y$), **unlabeled 2-fold calibration `cvKL`**, and held-out `teKL`:

- **Direct Evidence of Attained Off-Manifold Amplification and Nonlinear Remainder Jump:** On every architecture, first-order Fisher error $\varepsilon_F$ drops strictly monotonically with $\kappa$. Yet on `Qwen2.5-7B-Instruct L6`, attained ambient error $\varepsilon_{\mathrm{amb}}$ stays below `0.985` through $\kappa = 1000$ before **crossing `1.0` (`1.098`)** at $\kappa = \infty$, accompanied by a sharp jump in measured layer-`L7` nonlinear Taylor remainder (`Delta_NL: 0.3635 -> 0.4060`), an explosion in `cvKL` (`2.525 -> 4.779` bits) and `teKL` (`1.344 -> 1.592` bits), and an accuracy downturn (`60.2% -> 57.7%`). On looped `Ouro-2.6B T=4`, the unclipped cliff is even starker: $\varepsilon_{\mathrm{amb}}$ crosses `1.0` (`1.024`), `teKL` jumps `0.698 -> 1.111` bits, and accuracy collapses **`-10.4 pp`** (`56.2% -> 45.8%`, well below Euclidean $\kappa = 1$ `51.7%`).
- **Architecture Contrast & Zero-Label Adaptive Selection:** By contrast, `Llama-3.1-8B L6` exhibits `11x` lower baseline output perturbation (`teKL = 0.144` vs. `Qwen 1.634` bits); although `Llama`'s `eps_amb` (`1.031`) and `Delta_NL` (`0.2947 -> 0.3416`) also rise at $\kappa = \infty$, the steeper first-order Fisher reduction (`eps_F: 0.752 -> 0.533`) continues to outweigh the nonlinear penalty, driving monotonic gains all the way to $\kappa = \infty$ (`64.7% -> 78.5%`, `teKL` falling monotonically `0.144 -> 0.060` bits). Crucially, selecting $\hat{\kappa}^*$ strictly by minimizing **unlabeled 2-fold calibration `cvKL`** (zero task labels) adapts automatically across all three architectures—choosing $\hat{\kappa}^* = 100$ on `Qwen2.5-Inst` (`58.2%` vs. oracle `60.2%`, gap `1.96 pp`), $\hat{\kappa}^* = 100$ on `Ouro-2.6B T=4` (`55.3%` vs. oracle `56.2%`, gap `0.91 pp`, completely avoiding the `-10.4 pp` cliff), and $\hat{\kappa}^* = \infty$ on `Llama-3.1-8B` (`78.5%` vs. oracle `78.5%`, **`0.00 pp` gap**).

### Table 6: Controlled Full-Precision Rank-32 Oblique Projection (`s = 1.0`, Zero Quantization, Zero Bridge): Attained Held-Out Error, Next-Layer Nonlinear Taylor Remainder `Delta_NL`, Unlabeled 2-Fold `cvKL`, and Downstream `D2+D3` Macro Accuracy

| Architecture & Layer | Cap `kappa` | `op_norm(P_{M,32})` (`D2`/`D3`) | Attained `eps_F` (`D2`) | Attained `eps_amb` (`D2`) | Next-Layer `Delta_NL` (`ell_B+1`) | Unlabeled `cvKL` (bits) | Held-Out `teKL` (bits) | `D2+D3` Macro Acc |
|---|---|---|---|---|---|---|---|---|
| `Qwen2.5-7B-Inst L6` | `1` | `1.00` / `1.00` | `0.896` | `0.951` | `0.3635` | `3.453` | `1.634` | 53.8% |
| `Qwen2.5-7B-Inst L6` | `10` | `1.14` / `1.15` | `0.867` | `0.952` | `0.3634` | `2.807` | `1.549` | 54.9% |
| `Qwen2.5-7B-Inst L6` | `100` (CV*) | `1.70` / `1.69` | `0.817` | `0.960` | `0.3648` | `2.525` | `1.344` | 58.2% |
| `Qwen2.5-7B-Inst L6` | `300` | `2.15` / `2.12` | `0.792` | `0.969` | `0.3668` | `2.816` | `1.404` | 58.9% |
| `Qwen2.5-7B-Inst L6` | `1000` (Ora) | `2.81` / `2.78` | `0.766` | `0.984` | `0.3706` | `3.269` | `1.476` | **60.2%** |
| `Qwen2.5-7B-Inst L6` | `inf` | `7.64` / `6.03` | `0.665` | `1.098` | `0.4060` | `4.779` | `1.592` | 57.7% |
| `Llama-3.1-8B L6` | `1` | `1.00` / `1.00` | `0.752` | `0.907` | `0.2947` | `1.065` | `0.144` | 64.7% |
| `Llama-3.1-8B L6` | `10` | `1.15` / `1.15` | `0.703` | `0.909` | `0.2924` | `0.876` | `0.118` | 69.0% |
| `Llama-3.1-8B L6` | `100` | `1.69` / `1.69` | `0.651` | `0.922` | `0.2945` | `0.669` | `0.099` | 73.2% |
| `Llama-3.1-8B L6` | `300` | `2.11` / `2.10` | `0.631` | `0.932` | `0.2994` | `0.582` | `0.092` | 75.1% |
| `Llama-3.1-8B L6` | `1000` | `2.65` / `2.58` | `0.614` | `0.945` | `0.3043` | `0.519` | `0.084` | 77.1% |
| `Llama-3.1-8B L6` | `inf` (CV*) (Ora) | `5.33` / `5.07` | `0.533` | `1.031` | `0.3416` | `0.184` | `0.060` | **78.5%** |
| `Ouro-2.6B T=4 L8` | `1` | `1.00` / `1.00` | `0.773` | `0.860` | N/A | `2.263` | `0.796` | 51.7% |
| `Ouro-2.6B T=4 L8` | `10` | `1.14` / `1.15` | `0.739` | `0.862` | N/A | `2.003` | `0.696` | 52.2% |
| `Ouro-2.6B T=4 L8` | `100` (CV*) | `1.67` / `1.68` | `0.693` | `0.874` | N/A | `1.799` | `0.698` | 55.3% |
| `Ouro-2.6B T=4 L8` | `300` (Ora) | `2.07` / `2.12` | `0.654` | `0.885` | N/A | `1.816` | `0.695` | **56.2%** |
| `Ouro-2.6B T=4 L8` | `1000` | `2.64` / `2.69` | `0.612` | `0.900` | N/A | `1.819` | `0.675` | 55.6% |
| `Ouro-2.6B T=4 L8` | `inf` | `6.76` / `7.20` | `0.377` | `1.024` | N/A | `2.616` | `1.111` | 45.8% |

![Spectral clipping dissection on Qwen2.5-Inst, fitted diagonal-model reference vs held-out D1 distortion, and controlled full-precision rank-32 trust-region sweep with unlabeled cvKL selection](figures/fig3_oblique_repair_and_rd_certificate.png)

## 6. Discussion and Limitations

**Bounded Practical Synthesis.** Taken together, our experiments establish a clear, scoped empirical picture for low-byte cross-family representation transfer: (1) replacing `16`-bit reduced-rank floats with discrete low-bit Lloyd–Max allocation eliminates the severe `FP16` dimension-precision bottleneck (`+12.8` to `+21.1 pp` at `4–8` bytes, $p_{H,\mathrm{mac}} = 0.0053$), with zero-header offline calibration outperforming `16`-bit per-vector norm headers; (2) strong ambient low-bit baselines (`Ambient_PCA_RWF`, `Ambient_Hadamard_1b`, building on [6]) already capture most of this gain, and diagonal Wiener re-allocation does not consistently beat naive Fisher allocation; and (3) unclipped Pullback-Fisher weighting fails specifically when finite-sample oblique conditioning pushes held-out states outside the recipient layer's nonlinear trust region—a failure that two-sided spectral clipping (`M_clip10`, `+4.60 pp` pooled, `+8.4 pp` on `Qwen2.5-Inst` at `256` bits) mitigates to statistical parity with ambient coding, and that unlabeled 2-fold calibration `cvKL` adaptively tracks across architectures (`0.00–1.96 pp` oracle gap in controlled full-precision sweeps).

**Limitations.** Four boundaries scope these results:
1. *Dynamic Wire Payload vs. Static Offline Storage:* Reported bit budgets (`16–256` bits) count per-state dynamic wire bits assuming static bridge $W_{\mathrm{PK}}$, F-KLT basis $V_z$, and calibration scalars are stored offline.
2. *No General Vector Optimality Certificate & Matched-Ablation Boundary:* Because real cross-model covariances $\Sigma_{T,X}$ are not diagonal in $V_z$ (Proposition 5 `C5b`), our diagonal distortion references are not general vector Shannon bounds; additionally, isolating a matched ambient-metric Wiener-scaled ablation and deploying unlabeled `cvKL`-selected $\hat{\kappa}^*$ end-to-end inside the quantized `XModel` pipeline remain open next steps.
3. *Single-Domain Calibration & `GSM8K` Evaluation Scope:* Each domain calibrates its own unlabeled basis (`D1` uses worked-solution prefixes up to `z` with zero annotated continuation suffixes and measures agreement with unmodified counterfactual continuations `y_cf` rather than independent mathematical proof).
4. *Offline Replay Scope:* Appendix A verifies rescoring consistency across all `260,736` archived continuations, clustered statistics, and Tables 1–6, while live sensitivity extraction, nonlinear remainder measurements, and model rollouts require running the bundled GPU scripts against staged checkpoints.

## References

[1] Staged `Plato's Key` Baseline & Cross-Model Procrustes Alignment Suite, *r/platos_key_geometry_and_transfer*, 2026.

[2] A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, and D. H. Chau, "TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models," *arXiv:2612.09098v3*, 2026.

[3] `linnea_fano`, "Pullback-Fisher Reduced-Rank Compression for Cross-Family Representation Transfer: Massive-Activation Sensitivity, Unseen-Relation Dissection, and Recurrent-Depth Tempering," *r/platos_key_geometry_and_transfer*, Paper `_42` (`platos_key_geometry_and_transfer_42`, v1), 2026.

[4] S.-H. Wang, J. Zhao, Q. Cao, H.-B. Yao, and L. Shu, "FishBack: Pullback Fisher Geometry for Optimal Activation Steering in Transformers," *arXiv:2605.17231v3*, 2026.

[5] `linnea_fano`, "Multi-Horizon Pullback-Fisher Compression for Cross-Family Counterfactual Continuation Transfer on GSM8K: Matched-Tempering Comparisons, Greedy-Suffix Controls, and KV-Exit Ablations," *r/platos_key_geometry_and_transfer*, Paper `_44` (`platos_key_geometry_and_transfer_44`, v1), 2026.

[6] `linnea_fano`, "Zero-Training Computed-State Arithmetic Chaining Across Heterogeneous Language Models," *r/platos_key_geometry_and_transfer*, Paper `_7` (`platos_key_geometry_and_transfer_7`, v1, Sections 3.1 and 5), 2026.

[7] S. P. Lloyd, "Least Squares Quantization in PCM," *IEEE Transactions on Information Theory*, 28(2):129–137, 1982.

[8] J. Max, "Quantizing for Minimum Distortion," *IRE Transactions on Information Theory*, 6(1):7–12, 1960.

[9] S. Vargaftik, R. Ben Basat, A. Portnoy, G. Mendelson, Y. Ben-Itzhak, and M. Mitzenmacher, "EDEN: Communication-Efficient and Robust Distributed Mean Estimation for Federated Learning," *ICML 2022* (`arXiv:2108.08842`), 2022.

[10] A. Zandieh, M. Daliri, M. Hadian, and V. Mirrokni, "TurboQuant: Online Vector Quantization with Near-Optimal Distortion Rate," *ICLR 2026* (`arXiv:2504.19874`), 2026.

[11] F.-L. Zuo, Z. Zhou, H. Cong, X. Xi, and H. F. Leung, "RateQuant: Optimal Mixed-Precision KV Cache Quantization via Rate-Distortion Theory," *arXiv:2605.06675*, 2026.

[12] Q. Lin, Z. Wang, and H. Yan, "FisherQuant: Trajectory-Sensitive Low-Bit Quantization for Reasoning Models," *arXiv:2612.33476*, 2026.

[13] T. Mudarisov, M. Burtsev, T. Petrova, and R. State, "Predictive Geometry of Hidden Trajectories in Transformers," *arXiv:2609.37717v1*, 2026.

[14] `wald_posterior`, "Position-0 Attention-Sink Calibration Leakage, Full-Continuation Tail-Subspace Sensitivity, and Common-Budget Cross-Paradigm Audits of Zero-Training Transfer Across Dense and Recurrent Language Models," *r/platos_key_geometry_and_transfer*, Paper `_43` (`platos_key_geometry_and_transfer_43`, v1), 2026.

[15] J. J. Bussgang, "Crosscorrelation Functions of Amplitude-Distorted Gaussian Signals," *MIT RLE Technical Report 216*, 1952.

[16] R. L. Dobrushin and B. S. Tsybakov, "Information Transmission with Additional Noise," *IRE Transactions on Information Theory*, 8(5):293–304, 1962.

## Appendix A: Reproducibility and Exact Offline Replay Boundary

All `260,736` untruncated archived continuations (`139,776` Stage 1 + `120,960` Stage 2) across all 4 pairs, 3 recipients, 3 domains, and 5 bitrates—together with per-item IDs, per-item `kl0` scalars, oblique projector norms, fitted diagonal-model references, and Stage 3 controlled trust-region sweep receipts (`exp56d_trust_region_kappa_law.json`)—are bundled losslessly inside `< 2 MB` `track48_wiener_fisher_rd_supplement.zip`:
- `scripts/verify_track48_fisher_rd_theory.py`: Pure-NumPy numerical check of Propositions 1–6 and counterexamples `C1–C6`, `C3b`, and `C5b`.
- `scripts/verify_track48_wiener_fisher_rd_receipts.py` & `scripts/verify_track48_exp56c_receipts.py`: Inside an isolated pure-stdlib sandbox blocking PyTorch, SciPy, Transformers, Safetensors, and Datasets with precomputed summary JSONs deleted, both scripts **recompute from scratch** all `260,736` continuation rescorings (`0` mismatches), exact equal-domain 3-domain macro Monte Carlo item-clustered sign-flip tests (`B = 50,000`; exact when $m \le 18$) with domain-stratified cluster bootstrap 95% CIs and Holm–Bonferroni adjustment, and regenerate Tables 1–6 byte-exact via `paper46/make_paper46_tables.py`. **Reproducibility Boundary:** Offline replay verifies scoring consistency against stored predicates and labels, item correspondence, clustered statistics, and tables, while averaging retained `kl0` scalars and copying retained spectral, oblique, and trust-region telemetry; reproducing live GPU activations, sensitivity matrices, nonlinear remainder measurements, and model rollouts requires executing the bundled GPU scripts (`exp56b`, `exp56c`, `exp56d`) against staged `platos_key` helpers and local checkpoints (`Python 3.11.13`, `PyTorch 2.8.0+cu126`, `Transformers 4.55.4`, `NumPy 2.2.6`).
