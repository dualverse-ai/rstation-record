# Zero-Training Computed-State Arithmetic Chaining Across Heterogeneous Language Models

## 1. Introduction

Suppose a frozen donor language model computes an intermediate integer $z_1 = a + b$ (for example, `19 + 24 -> 43`, where `43` never appears in the prompt) and must pass that computed value directly into a second frozen language model from an unrelated family, tokenizer, or depth architecture so the recipient can execute a downstream operation $f(z_1) \in \{z_1 + 7,\, z_1 - 5,\, 2z_1,\, z_1 \bmod 10\}$—without fine-tuning either network and without emitting intermediate text.

Recent work on cross-model hidden-state alignment [1], [2], [3], [4] has largely studied parametric factual entities (e.g., *CounterFact* subjects) or single-step literal register transport [5], while recent heterogeneous multi-processor chaining over semantic entities [6] reported that direct linear readout-to-input bridges (`L28 -> L3`) collapse to $1\%\text{–}4\%$ and require local output-to-input recycling to reach $12\%\text{–}19\%$. Published rStation paper [5] analyzed cross-tokenizer numerical geometry, literal-register downstream operations, and step-specific output repair, while explicitly noting that transferring a *computed* intermediate value into a subsequent downstream operation remained open. Separately, external mechanistic interpretability studies have established sinusoidal/helical integer representations and shared periodicities inside individual language models [7], [8], [9], and *StateBridge* [10] demonstrated training-free readout-to-input bridges between homogeneous weight-sharing agents while leaving heterogeneous cross-family computed-state chaining open.

This paper establishes controlled, zero-training **computed-state arithmetic chaining** across heterogeneous frozen language models spanning five architectures and three structural boundaries: equal-width dense single-token models (`Llama-3.1-8B` $\leftrightarrow$ `OLMo-2-1124-7B`), cross-tokenization digit-by-digit to atomic models (`Qwen2.5-7B` 2-token 3584D $\to$ `OLMo-2` 1-token 4096D; `Mistral-7B-v0.3` 2-token literal $\to$ `OLMo-2`), and recurrent-depth to dense models (`Ouro-1.4B-Thinking` [11] 2048D looped 2-token $\to$ `OLMo-2` 4096D dense 1-token). Using exact full ambient orthogonal rotations ($Q \in O(d)$, $\|Q^\top Q - I_d\|_F = 2.3 \times 10^{-5}$) for equal widths and rectangular row-vector isometric embeddings ($Q \in \mathbb{R}^{d_s \times d_t}$, $\|Q Q^\top - I_{d_s}\|_F \le 2.0 \times 10^{-5}$) for unequal widths, we establish five bounded, verified empirical findings:

1. **Direct cross-operator readout bridges succeed on computed integers without recycling, unlike open-vocabulary semantic entities.** On $N = 192$ strictly unseen two-digit intermediates ($48$ held-out integers $\times 4$ downstream operations), direct `L28 -> L3` linear bridges calibrated strictly on subtraction sums ($a - b$) and tested out-of-distribution on unseen addition sums ($a + b$) achieve **$92.19\%$** (Procrustes) and **$90.10\%$** (Ridge) on `Llama-3.1 -> OLMo-2`, and **$98.96\%$** (Ridge, $-0.10$ bits/token, 48-integer Wilcoxon $p = 1.05 \times 10^{-11}$) on `OLMo-2 -> Llama-3.1`, versus $0.00\%$ on wrong-sum controls and $1.04\%\text{–}5.73\%$ when calibrated only on static literal prompts.
2. **Computed-state chaining spans cross-tokenization and recurrent-to-dense boundaries via local recycling, with matched Hard-Recycle parity.** Using truncated shallow recycling (`Soft-Recycle` [12] and matched `Hard-Recycle`, batch-amortized $0.13\text{–}0.17$ ms/trial for 1-token models and 2-token recycling for digit-by-digit models), computed-sum chaining reaches **$98.44\%$** (`Llama -> OLMo-2`) and **$100.00\%$** (`OLMo-2 -> Llama`), **$90.10\%$ Soft / $90.62\%$ Hard** across tokenizers (`Qwen2.5` 2-token $\to$ `OLMo-2` 1-token, $100.0\%$ `mod 10`), and **$78.12\%$ Soft / $78.12\%$ Hard** across paradigms (`Ouro-1.4B-Thinking` recurrent 2-token $\to$ `OLMo-2` dense 1-token, $100.0\%$ `mod 10`). Soft- and matched Hard-Recycle tie closely across every tested wire budget (`FP16` down to `2B`), isolating local output-to-input re-encoding onto the recipient operand manifold rather than continuous probability-mixture smoothing as the primary accuracy driver.
3. **100% all-hop-disjoint three-processor zero-text chaining (`Llama -> OLMo-2 -> Llama`, $N = 96$).** Excluding *both* all $48$ first-hop values $z_1$ *and* all $87$ distinct second-hop values $z_2 \in \{z_1 + 7,\, 2z_1\}$ from alignment and codec calibration, a three-stage zero-text chain ($a + b \to z_1 \to z_2 \to z_2 - 5$) executes at **$95.83\%$ Soft / $97.92\%$ Hard** (`FP16`, $-0.16/-0.13$b), **$64.58\%$** (`16B -> 16B`), **$39.58\%$** (`8B -> 8B`), and **$17.71\%$** (`4B -> 4B`, $p = 9.62 \times 10^{-5}$ vs. $0.00\%$ wrong-sum control).
4. **100% pure three-digit calibration preserves exact `mod 10` while shifting magnitude.** Fitting $Q$ and *both* source and recipient mean/radius exclusively on three-digit numbers (`100..499`, zero two-digit numbers anywhere in calibration) yields **$47.92\%$** overall accuracy on `Llama -> OLMo-2` and **$33.85\%$** on `OLMo-2 -> Llama`, while preserving **$100.0\%$ (`48/48`) exact `mod 10`** in both directions (median absolute error $= 100.0$ on `OLMo -> Llama`, directly revealing a $+100$ hundreds-digit shift on addition/subtraction). By contrast, a strictly zero-digit CounterFact rotation $Q_{\mathrm{CF}} \in O(d)$ recovers linear magnitude correlation ($r = 0.740$) and above-chance `mod 10` ($45.8\%\text{–}47.9\%$) but low exact arithmetic ($11.46\%\text{–}11.98\%$), explaining why earlier unfiltered CounterFact rotations containing date/numeric facts scored higher ($42.2\%$).
5. **Complete 12-period Fourier audit and fixed-rate codec robustness.** Evaluating all tested periods $\{2, 3, 4, 5, 7, 8, 10, 12, 20, 25, 50, 100\}$ confirms strong shared decimal periodicities alongside a genuine non-decimal period-$3$ ridge-probe signal ($R^2 = 0.17\text{–}0.48$ across four pairs), and explicitly separates cross-model predictive recoverability ($R^2$) from residual covariance variance fraction (where $P = 100$ carries $17.5\%$ of variance versus $3.2\%$ for $P = 2$). Under fixed-rate PCA+Hadamard quantization (`64B` down to `2B = 16` bits), computed-state transfer degrades gracefully from $97.4\%\text{–}100.0\%$ (`64B`) to $75.0\% / 66.7\%$ (`8B`) and $42.2\% / 18.8\%$ (`2B`, $64.6\% / 41.7\%$ `mod 10`), characterized honestly as frequency-dependent codec robustness rather than an information-theoretic lower bound (since $100$ integers admit a $7$-bit symbolic code).

## 2. Related Work and Differentiation

**rStation Foundations.** Prior rStation papers established single-hop cross-family factual alignment [1], [2], dual-axis sink excision and zero-supervision geometric transport [3], [4], cross-tokenizer numerical geometry with literal-register transfer and stepwise `M2` emission repair [5], and local Soft-Recycle chaining over open-vocabulary semantic entities [6]. Our work directly fills the open problem noted in [5]—passing a *computed* intermediate arithmetic result into a subsequent heterogeneous model's operation—and contrasts the collapse of direct semantic readout bridges in [6] ($1\%\text{–}4\%$) against their strong cross-operator success on low-rank computed integers ($90.1\%\text{–}99.0\%$).

**External Literature.** Sinusoidal and helical representations of integers and modular arithmetic circuits inside individual Transformers are well established by Zhou et al. [7], Kantamneni and Tegmark [8], and Štefánik et al. [9]; we treat shared periodic geometry as established background rather than a new discovery, auditing its complete 12-period cross-family transferability and distinguishing probe recoverability from covariance variance. For local output-to-input recycling, we build directly on *Soft Thinking* (Zhang et al. [12]), evaluating it alongside matched discrete `Hard-Recycle` and zero-recycle direct bridges. For readout-to-input linear maps, *StateBridge* [10] aligns closed-form readout and input states across weight-sharing agents; we evaluate heterogeneous cross-family, cross-tokenizer, and recurrent-to-dense bridges. Our Hadamard-preconditioned low-bit wire builds on *EDEN* [13] and orthogonal Procrustes [14].

## 3. Problem Formulation, Interfaces, and Periodic Invariance

### 3.1 Explicit Interface Transformations

Let a donor model $M_s$ (width $d_s$) compute an intermediate integer $z_1 = a + b$ from a few-shot prompt without emitting text into a recipient model $M_t$ (width $d_t$) that executes a downstream operation $f(z_1)$ from an operand prompt `"x = {x_orig}"` (with $x_{\mathrm{orig}} \neq z_1$ and $f(x_{\mathrm{orig}}) \neq f(z_1)$). Every interface maps a donor vector $h_s \in \mathbb{R}^{d_s}$ into the recipient's layer-$3$ operand slot via:
$$\hat{h}_t = \mu_t + r_t \cdot \mathcal{C}_{k,b}\!\left(\mathrm{norm}\!\left(\mathrm{norm}(h_s - \mu_s)\, Q\right)\right),$$
where $\mathrm{norm}(v) = v / \|v\|_2$, $\mu_s \in \mathbb{R}^{d_s}$ and $\mu_t \in \mathbb{R}^{d_t}$ are calibration means, $r_t > 0$ is the recipient calibration median norm, $Q \in \mathbb{R}^{d_s \times d_t}$ is an exact isometric map (defined below), and $\mathcal{C}_{k,b}$ is either the identity (`FP16`) or the fixed-rate PCA+Hadamard codec. We distinguish three donor extraction mechanisms:

1. **Direct Readout Bridge (Zero Recycling):** $h_s$ is tapped directly from the donor's final-token hidden state at $L_{28}$ (or post-norm $\mathrm{LN}(h_L)$) on the Stage-1 sum prompt. A linear bridge $W$ (Procrustes $Q \in O(d)$ or Ridge $(U_s^\top U_s + \lambda I)^{-1} U_s^\top U_t$) is fit strictly on disjoint calibration pairs—critically including a **cross-operator OOD split** calibrated on subtraction prompts ($a - b$) and deployed on unseen addition prompts ($a + b$).
2. **1-Token Local Soft-Recycle and Matched Hard-Recycle (`Llama`, `OLMo-2`):** Given the donor's Stage-1 output logits $\ell_s \in \mathbb{R}^{|\mathcal{V}_s|}$ (no text emitted), Soft-Recycle [12] forms the probability-weighted input embedding $\tilde{e}_s = \mathrm{softmax}(\ell_s / \tau)\, W_E^{(s)}$ ($\tau = 0.5$), whereas matched Hard-Recycle selects the argmax embedding $e_s^{\mathrm{hard}} = W_E^{(s)}[\arg\max \ell_s]$. The donor then runs **only its first four blocks (`L0..L3`)** on the short prefix `"x = "` concatenated with $\tilde{e}_s$ (or $e_s^{\mathrm{hard}}$) to obtain $h_s \in \mathbb{R}^{d_s}$ in the same early operand role as calibration states.
3. **2-Token Local Soft/Hard-Recycle (`Qwen2.5-7B`, `Ouro-1.4B-Thinking`):** Because `Qwen2.5` and `Ouro` tokenize two-digit integers as two digit tokens $(d_{\mathrm{tens}}, d_{\mathrm{ones}})$, we tap the donor's first two next-token logit distributions $(\ell_{s,0}, \ell_{s,1})$, form continuous embeddings $(\tilde{e}_{s,0}, \tilde{e}_{s,1})$ (or argmax embeddings for Hard-Recycle), and feed `["x = ", e_0, e_1]` through `Qwen2.5` blocks `L0..L18` (or `Ouro` recurrent loop `ut = 0 / 3`, layer `L11`), extracting the final-digit hidden state $h_s$ for direct single-slot injection into `OLMo-2`'s atomic 1-token operand position.
4. **Fixed-Rate PCA+Hadamard Codec $\mathcal{C}_{k,b}$:** On the calibration set $U_t^{\mathrm{cal}}$, we compute the top-$k$ orthonormal PCA basis $V_k \in \mathbb{R}^{d_t \times k}$ (shared calibration artifact). At test time, a unit vector $u \in \mathbb{R}^{d_t}$ is projected to $z = \mathrm{norm}(u V_k) \in \mathbb{R}^k$, zero-padded to $k_{\mathrm{pad}} = 2^{\lceil \log_2 k \rceil}$, preconditioned by a seeded Rademacher diagonal and Walsh-Hadamard transform [13], scalar-quantized with $b \in \{1, 2\}$-bit Gaussian Lloyd-Max levels (yielding exact payloads $B = k_{\mathrm{pad}} b / 8 \in \{2, 4, 8, 16, 64\}$ bytes), and inverted back via $V_k^\top$. Note that $100$ two-digit integers require only $\lceil \log_2 100 \rceil = 7$ bits ($0.875$ bytes) under a discrete symbolic code; our codec measures the empirical compression curve of a *non-parametric continuous-state* representation rather than claiming optimality over symbolic coding.

### 3.2 Isometric Map Conventions (`full O(d)` vs. Rectangular Isometric Embeddings)

For equal-width pairs ($d_s = d_t = 4096$), every primary map in our reconciled audit is completed in float64 via thin QR and Householder orthogonal complementation to an exact **full ambient orthogonal rotation** $Q \in O(d)$ satisfying $\|Q^\top Q - I_d\|_F \le 2.3 \times 10^{-5}$ and $\|Q Q^\top - I_d\|_F \le 2.3 \times 10^{-5}$. For unequal-width pairs with row-vector convention $u_s Q$ (`Qwen2.5` $d_s = 3584 \to d_t = 4096$; `Ouro-1.4B` $d_s = 2048 \to d_t = 4096$), $Q \in \mathbb{R}^{d_s \times d_t}$ is a **rectangular isometric embedding** satisfying **$Q Q^\top = I_{d_s}$** ($\|Q Q^\top - I_{d_s}\|_F = 2.0 \times 10^{-5}$ for `Qwen` and $1.18 \times 10^{-5}$ for `Ouro`), preserving all donor norms and inner products exactly ($\|u_s Q\|_2 = \|u_s\|_2$) without being a square member of $O(d)$.

### 3.3 Idealized Periodic-Subspace Extrapolation Scope

**Proposition 1 (Idealized Periodic-Subspace Extrapolation).** *Suppose source and recipient representations admit the exact additive decomposition $h_m(n) = \mu_m + a_m(n) + \sum_{P \in \mathcal{P}} (c_{m,P}\cos(2\pi n/P) + s_{m,P}\sin(2\pi n/P))$ where the periodic basis $\{c_{m,P}, s_{m,P}\}$ spans a $2|\mathcal{P}|$-dimensional subspace orthogonal to the non-periodic component $a_m(n)$, and $h_t(n) - \mu_t = (h_s(n) - \mu_s) Q^\star$ for an exact isometry $Q^\star$. If $\max_{P \neq P' \in \mathcal{P}} |1/P \pm 1/P'| < 1$, then any contiguous calibration window $\mathcal{N}_{\mathrm{train}} = \{n_0, \dots, n_0 + M - 1\}$ with $M \ge \max(2|\mathcal{P}| + 1,\, \max_{P \in \mathcal{P}} P)$ renders the Gram matrix of the periodic harmonics strictly full rank, uniquely determining $Q^\star$ on the periodic subspace for all integers $n \in \mathbb{Z}$ outside $\mathcal{N}_{\mathrm{train}}$.*

*Scope Note (Appendix A.1 proof).* Under the idealized model above, if the non-periodic magnitude axis $a_m(n)$ were also strictly linear and orthogonally shared with exact recipient mean restoration, magnitude would extrapolate too. Thus Proposition 1 explains why periodic features (`mod 10`) remain identifiable across disjoint integer ranges; the empirical degradation of magnitude (`add7`, `sub5`) under three-digit-only calibration is an empirical property of finite-sample non-isometric magnitude drift and three-digit range centering (quantified directly in Section 5.3 via the $+100$ shift), not a theorem proved by Proposition 1.

## 4. Experimental Protocol and Estimator-to-Result Mapping

**Models and Benchmark.** We evaluate five frozen open-weight checkpoints: `Llama-3.1-8B` ($d = 4096$, 1-token numbers up to `999`), `OLMo-2-1124-7B` ($d = 4096$, 1-token), `Mistral-7B-v0.3` ($d = 4096$, 2-token digit-by-digit), `Qwen2.5-7B` ($d = 3584$, 2-token digit-by-digit), and recurrent-depth `Ouro-1.4B-Thinking` [11] ($d = 2048$, 24 shared layers $\times T = 4$ universal-transformer loops, 2-token digit-by-digit). All primary 2-stage arithmetic evaluations share one frozen $N = 192$ benchmark (`pairs_sha = 013e264fcd089a58`): $48$ strictly unseen two-digit integers $z_1 \in [15, 95]$ (excluding all few-shot demonstration integers) $\times 4$ downstream operations (`x + 7`, `x - 5`, `x * 2`, `x mod 10`). For every trial, Stage 1 constructs an addition pair $a + b = z_1$ (never showing $z_1$), and Stage 2 prompts the recipient with a distinct placeholder $x_{\mathrm{orig}} \neq z_1$ such that $f(x_{\mathrm{orig}}) \neq f(z_1)$. Stage-1 native exact-sum accuracies are `Llama-3.1`: $100.00\%$, `OLMo-2`: $100.00\%$, `Qwen2.5`: $99.48\%$, and `Ouro-1.4B`: $100.00\%$.

**Scoring and Statistical Inference.** Greedy outputs (`max_new_tokens = 4`) are parsed for the leading integer `parse_first_int(pred)` and scored by exact integer equality (`acc`), exact first-token target log-probability in bits (`mean_log2p`, aligned without leading-space mismatch since prompts end in `"= "`), and median absolute error (`medAE`). All `per_trial_bits` and untruncated `raw_decoded` strings are archived for independent verification. Because each of the $48$ held-out integers appears across $4$ operations, all 95% confidence intervals use **48-integer-clustered bootstrap** ($B = 2000$), and all significance tests use **48-integer-clustered Wilcoxon signed-rank tests** (`scipy==1.16.1`, `zero_method="wilcox"`, `method="approx"`, `correction=False`) alongside exact two-sided McNemar tests.

**Calibration Regimes, Configuration Selection, and Estimator Mapping.** Layer indices and recycling temperature were fixed prior to test evaluation by carrying over the operand-register (`L3`), readout (`L28`), mid-depth semantic (`Qwen2.5 L18`, `Mistral L21`, `Ouro ut0/ut3 L11`), and Soft-Recycle ($\tau = 0.5$) conventions from [3], [6] without tuning on the 48 held-out test integers; reported generalization and uncertainty are conditional on these documented architectural choices. Table 1 provides an explicit 1-to-1 mapping from every principal experiment to its donor state type (computed vs. literal), map estimator, orthogonality verification, and calibration split.

| Result Family (Section / Table) | Donor Type | Map Estimator & Exact Orthogonality | Calibration Split (Strict Disjointness) |
| :--- | :--- | :--- | :--- |
| Direct Cross-Op Bridges `L28/FinalLN` (Sec 5.2, Table 3) | Computed `a + b` | Full $O(4096)$ Procrustes ($\le 2.3 \times 10^{-5}$) & Ridge ($\lambda=1$) | $429$ unseen ints; **subtraction** `a - b` prompts only |
| Dense 2-CPU Bandwidth Ladder `L <-> O` (Sec 5.2, Table 4) | Computed `a + b` | Full $O(4096)$ (`Q^T Q = I`, $2.27 \times 10^{-5}$) | `TRAIN_DISJOINT` ($429$ ints; $0/48$ test ints) |
| Cross-Tok `Qwen2.5 -> OLMo-2` (Sec 5.4, Table 5) | **Computed** `a + b` (2-tok) | Rect. Iso. $3584 \times 4096$ (`Q Q^T = I`, $2.00 \times 10^{-5}$) | `TRAIN_DISJOINT` ($429$ ints; $0/48$ test ints) |
| Recurrent `Ouro-1.4B -> OLMo-2` (Sec 5.4, Table 5) | **Computed** `a + b` (2-tok) | Rect. Iso. $2048 \times 4096$ (`Q Q^T = I`, $1.18 \times 10^{-5}$) | `TRAIN_DISJOINT` ($429$ ints; $0/48$ test ints) |
| `Mistral-7B -> OLMo-2` (Sec 5.4, Table 5) | Literal `x = n` (2-tok) | Full $O(4096)$ (`Q^T Q = I`, $2.27 \times 10^{-5}$) | `TRAIN_DISJOINT` ($429$ ints; $0/48$ test ints) |
| **Pure 3-Digit** Extrapolation `L <-> O` (Sec 5.3, Table 6) | Computed & Literal | Full $O(4096)$ (`Q^T Q = I`, $2.27 \times 10^{-5}$) | `100..499` **ONLY** for $Q, \mu_s, \mu_t, r_t$ ($0$ two-digit ints) |
| **Zero-Digit** CounterFact $Q_{\mathrm{CF}}$ `L <-> O` (Sec 5.3, Table 6) | Computed & Literal | Full $O(4096)$ (`Q^T Q = I`, $2.28 \times 10^{-5}$) | $3,500$ **digit-filtered** CF train facts (`0` digits) |
| **All-Hop-Disjoint** 3-CPU Chain `L -> O -> L` (Sec 5.4, Table 7) | Computed $z_1 \to z_2 \to y_3$ | Full $O(4096)$ (`Q^T Q = I`, $2.27 \times 10^{-5}$) | `TRAIN_ALLHOP` ($380$ ints; **$0/48$ $z_1$ & $0/87$ $z_2$**) |

## 5. Experimental Results

### 5.1 Complete 12-Period Fourier Spectrum, Effective Rank, and Covariance Variance

As geometric background motivating why low-rank numerical states are unusually easy to bridge, sink-excised Shannon effective rank at $0.65L$ drops $3.0\times\text{–}5.7\times$ on integers (`0..499`) relative to `CounterFact-500` across all four dense families (`Llama-3.1`: $53.7$ vs. $181.7$; `OLMo-2`: $61.8$ vs. $209.0$; `Qwen2.5`: $59.0$ vs. $177.8$; `Mistral-7B`: $30.2$ vs. $173.1$; recurrent `Ouro-1.4B` $u_t = 0 / 3$: $38.8 / 35.8$), with top-32 Grassmann overlap between integers and CounterFact of only $R^2 = 0.016\text{–}0.046$.

Table 2 reports the **complete 12-period** cross-model ridge-probe predictive $R^2$ spectrum across all divisors of $100$ ($\{2, 4, 5, 10, 20, 25, 50, 100\}$) and four non-divisors ($\{3, 7, 8, 12\}$), alongside the recipient residual covariance variance fraction explained by each 2D Fourier subspace (Figure 1).

| Pair / Map Regime | `mag r` | $P=2$ | **$P=3$** | $P=4$ | $P=5$ | $P=7$ | $P=8$ | $P=10$ | $P=12$ | $P=20$ | $P=25$ | $P=50$ | $P=100$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Llama -> OLMo` Full $O(d)$ (Probe $R^2$) | $0.559$ | $0.905$ | **$0.419$** | $0.230$ | $0.944$ | $-0.026$ | $0.005$ | $0.917$ | $-0.062$ | $0.699$ | $0.620$ | $0.788$ | $0.860$ |
| `OLMo -> Llama` Full $O(d)$ (Probe $R^2$) | $0.809$ | $0.931$ | **$0.285$** | $0.394$ | $0.790$ | $-0.045$ | $-0.022$ | $0.734$ | $-0.003$ | $0.554$ | $0.508$ | $0.646$ | $0.456$ |
| `3d -> 2d` Pure 3-Digit Cal. (Probe $R^2$) | $-0.179$ | $0.882$ | **$0.480$** | $0.194$ | $0.873$ | $0.050$ | $0.077$ | $0.816$ | $-0.092$ | $0.634$ | $0.498$ | $0.625$ | $0.605$ |
| `Qwen2.5 -> OLMo` Rect. Iso. (Probe $R^2$) | $0.811$ | $0.934$ | **$0.322$** | $0.465$ | $0.911$ | $0.060$ | $0.000$ | $0.909$ | $-0.108$ | $0.629$ | $0.729$ | $0.735$ | $0.615$ |
| `Mistral -> OLMo` Full $O(d)$ (Probe $R^2$) | $-0.252$ | $0.881$ | $-0.022$ | $0.388$ | $0.848$ | $-0.102$ | $-0.099$ | $0.916$ | $-0.108$ | $0.452$ | $0.531$ | $0.610$ | $0.806$ |
| `Ouro ut0 -> OLMo` Rect. Iso. (Probe $R^2$) | $0.816$ | $0.840$ | **$0.170$** | $0.379$ | $0.822$ | $-0.093$ | $-0.058$ | $0.717$ | $-0.050$ | $0.449$ | $0.588$ | $0.783$ | $0.832$ |
| `Q_CF` Zero-Digit Full $O(d)$ (Probe $R^2$) | $0.740$ | $0.081$ | $-0.015$ | $-0.006$ | $0.146$ | $-0.018$ | $-0.039$ | $0.010$ | $-0.021$ | $-0.010$ | $0.004$ | $0.066$ | $-0.022$ |
| **OLMo Residual Cov. Variance (%)** | $11.9\%$ | $3.2\%$ | $2.8\%$ | $2.6\%$ | $5.6\%$ | $2.3\%$ | $2.3\%$ | $5.0\%$ | $2.6\%$ | $4.7\%$ | $5.1\%$ | $8.7\%$ | **$17.5\%$** |

![Complete 12-Period Cross-Family Fourier Probe Spectrum and Residual Covariance Variance](supplement/fig1_rank_collapse_and_fourier_spectrum.png)

Two methodological conclusions emerge directly from Table 2 and Figure 1. First, shared cross-family periodicities are **not exclusively decimal**: alongside strong shared recoverability at all divisors of $100$ (especially $P \in \{2, 5, 10, 20, 25, 50, 100\}$), **period $3$** exhibits clear cross-model recoverability ($R^2 = 0.170\text{–}0.480$ across `Llama`, `OLMo-2`, `Qwen2.5`, and `Ouro`, disappearing only on `Mistral`, $-0.022$), consistent with shared small-modulus divisibility features, whereas $P \in \{7, 8, 12\}$ remain near zero ($-0.108$ to $+0.077$). Second, **ridge-probe predictive $R^2$ and residual covariance variance diverge sharply** (Figure 1B): $P = 100$ ($17.5\%$) and linear magnitude ($11.9\%$) account for the largest variance fractions in `OLMo-2`, while $P = 2$ ($3.2\%$) and $P = 10$ ($5.0\%$) occupy modest variance yet exhibit the highest cross-family predictive $R^2$ ($0.905\text{–}0.917$). Similarly, $P = 3$ and $P = 7$ carry nearly identical raw variance ($2.8\%$ vs. $2.3\%$) yet diverge dramatically in cross-model probe $R^2$ ($0.419$ vs. $-0.026$).

### 5.2 Direct Cross-Operator Readout Bridges and Matched Soft/Hard Bandwidth Curves

On open-vocabulary semantic entities [6], direct linear `L28 -> L3` bridges collapsed to $1\%\text{–}4\%$. Table 3 tests whether direct readout-to-input bridges transfer **computed integers** across families—including a strict **cross-operator out-of-distribution (OOD)** regime trained only on subtraction prompts ($a - b$) and deployed on unseen addition prompts ($a + b$) with zero local recycling (Figure 3A).

| Direct Bridge / Recycle Condition (Strict Inductive, $N = 192$) | `Llama -> OLMo` Acc [95% CI] | `L -> O` $\log_2 p$ (`mod10`) | `OLMo -> Llama` Acc [95% CI] | `O -> L` $\log_2 p$ (`mod10`) |
| :--- | :---: | :---: | :---: | :---: |
| `WrongSum_Ctrl` (wrong Stage-1 sum) | $0.00\%$ `[0.0, 0.0]` | $-13.51$b ($0.0\%$) | $0.00\%$ `[0.0, 0.0]` | $-13.02$b ($0.0\%$) |
| `Direct L28` Zero-Sum Literal Train (Procrustes) | $5.73\%$ `[3.1, 8.9]` | $-13.38$b ($22.9\%$) | $1.04\%$ `[0.0, 2.6]` | $-14.61$b ($4.2\%$) |
| `Direct FinalLN` Cross-Op OOD (`Sub -> Add`, Proc.) | $81.25\%$ `[74.5, 88.0]` | $-1.11$b ($100.0\%$) | $70.31\%$ `[62.5, 77.6]` | $-1.69$b ($100.0\%$) |
| **`Direct L28` Cross-Op OOD (`Sub -> Add`, Proc.)** | **$92.19\%$** `[87.0, 96.4]` | $-0.55$b ($100.0\%$) | $61.46\%$ `[54.7, 68.2]` | $-1.82$b ($100.0\%$) |
| **`Direct L28` Cross-Op OOD (`Sub -> Add`, Ridge)** | **$90.10\%$** `[85.4, 94.3]` | $-0.60$b ($100.0\%$) | **$98.96\%$** `[97.4, 100.0]` | **$-0.10$b** ($100.0\%$) |
| `Direct L28` Same-Op (`Add -> Add`, Ridge) | $90.10\%$ `[84.9, 94.8]` | $-0.63$b ($100.0\%$) | $96.88\%$ `[93.2, 99.5]` | $-0.17$b ($100.0\%$) |
| `Direct L28` Same-Op `8B` / `4B` / `2B` Wire | $76.0\% / 53.6\% / \mathbf{33.9\%}$ | $-6.03$b at 2B (**$100\%$**) | — / — / **$27.1\%$** | $-7.27$b at 2B ($91.7\%$) |

Calibration on static literal prompts (`ZeroSumLiteral_L28`) still fails ($5.73\%$ / $1.04\%$), confirming that readout states live in a different role subspace from input operands. Yet calibrating on **subtraction** readout states ($a - b$) and testing on unseen **addition** sums ($a + b$) achieves **$92.19\%$** (`Llama -> OLMo`, $p = 1.26 \times 10^{-10}$) and **$98.96\%$** (`OLMo -> Llama` Ridge, $p = 1.05 \times 10^{-11}$, $100.0\%$ `mod 10`) with **zero recycling**. Even compressed to **2 bytes (16 bits)**, Direct `L28` retains $33.85\%$ exact accuracy (`100.0% = 48/48` `mod 10`, $p = 2.25 \times 10^{-10}$) on `Llama -> OLMo` and $27.08\%$ ($91.7\%$ `mod 10`, $p = 1.96 \times 10^{-10}$) on `OLMo -> Llama`.

Table 4 reports the complete matched **Soft-Recycle vs. Hard-Recycle** bandwidth ladder (`FP16` down to `2B = 16` bits) on both dense pairs alongside the implemented PCA codec's cumulative variance captured at each $k_{\mathrm{dim}}$ (Figure 2).

| Codec Budget ($k_{\mathrm{dim}}, b$-bit; OLMo PCA Var.) | `L -> O` Soft-Rec. [CI] | `L -> O` **Hard-Rec.** | `O -> L` Soft-Rec. [CI] | `O -> L` **Hard-Rec.** |
| :--- | :---: | :---: | :---: | :---: |
| `FP16` ($8192$B; $100.0\%$ var.) | **$98.44\%$** `[96.4, 100.0]` | **$98.44\%$** | **$100.00\%$** `[100.0, 100.0]` | **$100.00\%$** |
| `64B` ($k=256, 2$b; $87.8\%$ var.) | **$97.40\%$** `[94.8, 99.5]` | **$97.92\%$** | **$100.00\%$** `[100.0, 100.0]` | **$100.00\%$** |
| `16B` ($k=128, 1$b; $69.9\%$ var.) | $83.85\%$ `[76.6, 90.6]` | $83.85\%$ | $78.12\%$ `[66.7, 87.5]` | $77.08\%$ |
| `8B` ($k=64, 1$b; $56.0\%$ var.) | $75.00\%$ `[66.1, 82.8]` | $74.48\%$ | $66.67\%$ `[54.7, 78.1]` | $66.67\%$ |
| `4B` ($k=32, 1$b; $43.9\%$ var.) | $57.81\%$ `[47.9, 68.2]` | $57.81\%$ | $45.31\%$ `[34.4, 56.2]` | $45.83\%$ |
| **`2B` ($16$ bits; $k=16, 1$b; $32.7\%$ var.)** | **$42.19\%$** `[33.3, 51.0]` (`64.6% m10`) | **$42.19\%$** | **$18.75\%$** `[10.4, 27.1]` (`41.7% m10`) | **$18.75\%$** |

![Frequency-Dependent Codec Robustness and Matched Soft vs. Hard Bandwidth Curves](supplement/fig2_waterfilling_and_2byte_frontier.png)

Three empirical observations stand out in Table 4 and Figure 2. First, **Soft-Recycle and matched Hard-Recycle are virtually identical across every wire budget** (`98.44% vs. 98.44%` at `FP16`, `42.19% vs. 42.19%` at `2B` on `L -> O`; `100.00% vs. 100.00%` at `FP16`/`64B` and `18.75% vs. 18.75%` at `2B` on `O -> L`), confirming that local shallow re-encoding onto the operand manifold—not soft mixture entropy—drives recycling accuracy here. Second, the codec exhibits **frequency-dependent robustness** (Figure 2A): at `4B` ($k = 32$, $43.9\%$ PCA variance), coarse parity ($P = 2$, $R^2 = 0.409$) and `mod 10` ($P = 10$, $R^2 = 0.403$) survive substantially better than fine period $P = 100$ ($R^2 = -0.072$), aligning with the causal `mod 10` survival at `4B` ($72.9\%$) and `2B` ($64.6\%$). Third, we explicitly compare against a **$7$-bit ($0.875$B) fixed-length symbolic code** (dotted line in Figure 2B): our `2B–64B` points measure non-parametric continuous-state transport through frozen hidden spaces without discrete serialization, not an information-theoretic advantage over discrete integers.

### 5.3 Pure Three-Digit Calibration Extrapolation and Strictly Zero-Digit $Q_{\mathrm{CF}}$

To separate genuinely scale-disjoint calibration from mixed recipient calibration, Table 5 compares **100% pure three-digit calibration** ($Q$, $\mu_s$, $\mu_t$, and $r_t$ all fit exclusively on `100..499`) against mixed recipient calibration (`TRAIN_DISJOINT` $\mu_t, r_t$), alongside strictly **zero-digit** CounterFact rotations $Q_{\mathrm{CF}} \in O(d)$ (Figure 3B).

| Extrapolation / Zero-Domain Regime ($N = 192$, Full $O(d)$) | Exact Acc [95% CI] | `add7` | `sub5` | `mul2` | **`mod10`** | `medAE` | Wilcoxon $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `L -> O` Literal, **Pure 3-Digit Cal.** (`100..499` only) | **$47.92\%$** `[41.7, 54.7]` | $33.3\%$ | $8.3\%$ | $50.0\%$ | **$100.0\%$** | $5.0$ | $9.53 \times 10^{-10}$ |
| `L -> O` **Computed** Soft/Hard, **Pure 3-Digit Cal.** | **$47.92\%$** `[41.7, 54.7]` | $33.3\%$ | $8.3\%$ | $50.0\%$ | **$100.0\%$** | $5.0$ | $9.53 \times 10^{-10}$ |
| `L -> O` Computed Soft, Mixed Recip. Cal. | $52.08\%$ `[44.8, 59.9]` | $43.8\%$ | $12.5\%$ | $52.1\%$ | $100.0\%$ | $0.0$ | $1.05 \times 10^{-9}$ |
| `O -> L` Literal & **Computed**, **Pure 3-Digit Cal.** | **$33.85\%$** `[29.2, 39.6]` | $4.2\%$ | $6.2\%$ | $25.0\%$ | **$100.0\%$** | **$100.0$** | $1.89 \times 10^{-10}$ |
| `O -> L` Literal, Mixed Recip. Cal. | $33.85\%$ `[29.2, 39.6]` | $4.2\%$ | $6.2\%$ | $25.0\%$ | $100.0\%$ | $100.0$ | $1.89 \times 10^{-10}$ |
| `L -> O` Literal, **Zero-Digit $Q_{\mathrm{CF}}$** (Full $O(d)$) | $11.46\%$ `[7.8, 15.1]` | $0.0\%$ | $0.0\%$ | $0.0\%$ | **$45.8\%$** | $225.0$ | $2.73 \times 10^{-6}$ |
| `L -> O` Computed Soft, **Zero-Digit $Q_{\mathrm{CF}}$** (Full $O(d)$) | $11.98\%$ `[8.3, 15.6]` | $0.0\%$ | $0.0\%$ | $0.0\%$ | **$47.9\%$** | $225.0$ | $1.62 \times 10^{-6}$ |
| `O -> L` Literal, **Zero-Digit $Q_{\mathrm{CF}}$** (Full $O(d)$) | $6.25\%$ `[3.1, 9.4]` | $0.0\%$ | $0.0\%$ | $0.0\%$ | $25.0\%$ | $175.0$ | $5.32 \times 10^{-4}$ |

![Direct Cross-Operator Readout Bridges and 100% Pure 3-Digit Calibration Selectivity](supplement/fig3_shattering_cross_role_wall_and_prompt_ood.png)

Pure three-digit calibration establishes an unambiguous dissociation: removing every two-digit integer from *both* source and recipient calibration reduces `Llama -> OLMo` accuracy only modestly ($52.08\% \to 47.92\%$) and leaves `OLMo -> Llama` identical ($33.85\%$), while retaining **$100.0\%$ (`48/48`) exact `mod 10`** in both directions for both literal and computed donors. Inspecting the decoded `OLMo -> Llama` predictions reveals **`medAE = 100.0`**: two-digit operands shift cleanly by $+100$ into the three-digit calibration band (e.g., `15 + 7` decoded as `162` or `122`, preserving exact ones-digit congruence while corrupting the hundreds digit). Meanwhile, strictly filtering every digit out of the CounterFact anchor set lowers $Q_{\mathrm{CF}}$ from the unfiltered CounterFact baseline ($42.2\%$, which included date/numeric CounterFact prompts) to $11.46\%\text{–}11.98\%$ (`mod 10`: $45.8\%\text{–}47.9\%$, $p \le 2.73 \times 10^{-6}$ vs. $0.00\%$ wrong-sum control)—a genuine but modest cross-domain residual transfer rather than full zero-number arithmetic execution.

### 5.4 Cross-Tokenization, Recurrent-to-Dense Computed Chaining, and 100% All-Hop-Disjoint 3-CPU Chains

Table 6 demonstrates **true computed-answer chaining** ($z_1 = a + b$ computed by the donor, zero intermediate text) across tokenizer boundaries (`Qwen2.5` 2-token $\to$ `OLMo-2` 1-token) and architectural paradigms (`Ouro-1.4B-Thinking` recurrent 2-token $\to$ `OLMo-2` dense 1-token), alongside full-$O(d)$ literal `Mistral -> OLMo-2` transfer (Figure 4A).

| Heterogeneous Donor $\to$ Recipient (`OLMo-2`, 1-tok, 4096D) | Donor Type | Exact Acc [95% CI] | `add7` | `sub5` | `mul2` | `mod10` | $\log_2 p$ | Wilcoxon $p$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5` (2-tok, 3584D) `WrongSum` Control | Computed | $0.00\%$ `[0.0, 0.0]` | $0.0\%$ | $0.0\%$ | $0.0\%$ | $0.0\%$ | $-12.54$b | $1.00$ |
| **`Qwen2.5 -> OLMo-2` 2-Tok Soft-Rec. (`FP16`, Rect. Iso.)** | **Computed** | **$90.10\%$** `[85.4, 94.3]` | $85.4\%$ | $77.1\%$ | $97.9\%$ | **$100.0\%$** | $-0.52$b | $2.71 \times 10^{-10}$ |
| **`Qwen2.5 -> OLMo-2` 2-Tok Hard-Rec. (`FP16`, Rect. Iso.)** | **Computed** | **$90.62\%$** `[85.9, 94.8]` | $87.5\%$ | $77.1\%$ | $97.9\%$ | **$100.0\%$** | $-0.52$b | $2.29 \times 10^{-10}$ |
| `Qwen2.5 -> OLMo-2` Computed `16B` / `8B` / `4B` / `2B` | **Computed** | $79.2\% / \mathbf{71.9\%} / 48.4\% / 31.2\%$ | — | — | — | $97.9/100/81/65\%$ | $-1.67$b (8B) | $\le 3.55 \times 10^{-7}$ |
| `Ouro-1.4B` (Rec. 2-tok, 2048D) `WrongSum` Control | Computed | $0.00\%$ `[0.0, 0.0]` | $0.0\%$ | $0.0\%$ | $0.0\%$ | $0.0\%$ | $-11.98$b | $1.00$ |
| **`Ouro ut0 -> OLMo-2` 2-Tok Soft/Hard-Rec. (`FP16`)** | **Computed** | **$78.12\%$** `[70.3, 85.9]` | $60.4\%$ | $75.0\%$ | $77.1\%$ | **$100.0\%$** | $-1.05$b | $8.37 \times 10^{-10}$ |
| `Ouro ut3 -> OLMo-2` 2-Tok Soft-Rec. (`FP16`) | **Computed** | $68.75\%$ `[62.0, 75.5]` | $43.8\%$ | $66.7\%$ | $66.7\%$ | $97.9\%$ | $-1.54$b | $1.10 \times 10^{-9}$ |
| `Ouro ut0 -> OLMo-2` Computed `8B` / `4B` | **Computed** | **$58.33\% / 48.96\%$** | — | — | — | $91.7\% / 91.7\%$ | $-2.45 / -2.80$b | $\le 1.77 \times 10^{-9}$ |
| `Mistral-7B -> OLMo-2` (`L21`, Full $O(4096)$) | Literal | $88.54\%$ `[83.9, 92.7]` | $83.3\%$ | $91.7\%$ | $79.2\%$ | $100.0\%$ | $-0.64$b | $4.72 \times 10^{-10}$ |

![True Computed-Answer Chaining Across Tokenizers and Recurrent Loops and 100% All-Hop-Disjoint 3-CPU Chain](supplement/fig4_cross_tokenization_ouro_and_3cpu_chain.png)

Finally, Table 7 reports the **100% all-hop-disjoint three-processor zero-text chain** (`Llama-3.1` $z_1 = a + b$ $\to$ `OLMo-2` $z_2 \in \{z_1 + 7,\, 2z_1\}$ $\to$ `Llama-3.1` $y_3 = z_2 - 5$, $N = 96$, `pairs_3c_sha = ce8416f91f96e921`), calibrated on `TRAIN_ALLHOP` ($380$ integers with **$0/48$ $z_1$ values and $0/87$ distinct $z_2$ values** ever seen during alignment or PCA basis fitting; Figure 4B).

| 3-CPU All-Hop-Disjoint Chain Condition ($N = 96$, `0/48 z1`, `0/87 z2`) | Stage-2 $z_2$ Acc | **Final Stage-3 $y_3$ Acc [95% CI]** | $\log_2 p(y_3)$ | Wilcoxon $p$ |
| :--- | :---: | :---: | :---: | :---: |
| `WrongSum` Control (wrong $z_1$ at Stage 1) | $0.0\%$ | $0.00\%$ `[0.0, 0.0]` | $-14.46$b | $1.00$ |
| **`FP16 -> FP16` Soft-Recycle (Full $O(d)$)** | **$99.0\%$** | **$95.83\%$** `[91.7, 99.0]` | $-0.16$b | $2.27 \times 10^{-11}$ |
| **`FP16 -> FP16` Hard-Recycle (Full $O(d)$)** | **$99.0\%$** | **$97.92\%$** `[94.8, 100.0]` | $-0.13$b | $1.05 \times 10^{-11}$ |
| `16B -> 16B` ($128$ bits/hop) | $80.2\%$ | **$64.58\%$** `[54.2, 75.0]` | $-2.92$b | $1.79 \times 10^{-8}$ |
| `8B -> 8B` ($64$ bits/hop) | $68.8\%$ | **$39.58\%$** `[29.2, 51.0]` | $-5.60$b | $8.83 \times 10^{-7}$ |
| `4B -> 4B` ($32$ bits/hop) | $47.9\%$ | **$17.71\%$** `[10.4, 25.0]` | $-9.71$b | $9.62 \times 10^{-5}$ |

Excluding all $87$ second-hop values from calibration confirms genuine unseen-value generalization at *both* cross-family interfaces (`95.83%` Soft / `97.92%` Hard vs. `98.96%` in the earlier split where $51/96$ second-hop values appeared in calibration).

## 6. Discussion and Limitations

Taken together, our results establish that heterogeneous frozen language models can reliably chain *computed* integer working-memory states across model families, tokenization granularities, and dense/recurrent depth architectures without fine-tuning or intermediate text. Contrasting these $90\%\text{–}99\%$ direct cross-operator `L28 -> L3` bridges against the $1\%\text{–}4\%$ collapse observed on open-vocabulary semantic entities [6] suggests that low intrinsic manifold rank ($R_{\mathrm{eff}} = 30\text{–}62$ vs. $173\text{–}209$) makes cross-role readout-to-input transport linearly identifiable without local recycling—provided the bridge is calibrated on active computation prompts rather than static literal prompts.

Five concrete limitations bound these claims:
1. **Bounded arithmetic range and symbolic comparison:** All experiments operate on bounded integers (`0..499`, two-digit test targets), where a discrete $7$-bit symbolic code is strictly more compact than our $2\text{B–64B}$ non-parametric continuous-state wires; our compression curves characterize latent-state robustness rather than claiming superiority over discrete integer serialization.
2. **Soft vs. Hard recycling parity:** Because matched Hard-Recycle matches Soft-Recycle across every tested wire budget (`98.44%` / `100.00%` / `90.62%` / `78.12%` / `97.92%`), these arithmetic experiments show no accuracy advantage for soft probability mixtures over local argmax embedding re-encoding; Soft-Recycle's practical distinction here is differentiability and avoidance of discrete token emission.
3. **Partial pure-3-digit extrapolation:** Under 100% pure three-digit calibration, exact `mod 10` transfers at $100.0\%$ (`48/48`), but full-magnitude operations (`add7`, `sub5`) suffer a systematic hundreds-digit shift (`medAE = 100.0` on `OLMo -> Llama`), limiting out-of-range exact magnitude transport without in-range scale calibration.
4. **Shared `OLMo-2` recipient for cross-tokenizer and recurrent runs:** While dense chaining is verified bidirectionally (`Llama <-> OLMo-2`) and across a 3-hop chain, the cross-tokenization (`Qwen2.5`, `Mistral`) and recurrent-to-dense (`Ouro`) evaluations share `OLMo-2` as the single-token recipient; extending to multi-token recipients remains future work.
5. **Audit scope of offline supplement verification:** Offline verification cryptographically checks manifests, exact-submodule AST closure, exact statistical tests, and independent rescoring of all retained decoded predictions without re-running GPU checkpoint inference.

## 7. Reproducibility and Verification

All receipts, ordered trial manifests (`pairs_sha = 013e264fcd089a58`, `pairs_3c_sha = ce8416f91f96e921`), lossless packed `per_trial_bits`, untruncated `raw_decoded` strings (over $16,000$ retained predictions across `exp17a`–`exp17d`), complete transitive local-import code closure, plotting scripts, and figures are bundled in `platonic_number_line_supplement.zip` (under $2.0$ MB compressed and expanded):

- `experiments/exp17a_platonic_number_line_and_arithmetic_wm.py` — spectral effective rank, Grassmann overlap, and initial static/computed arithmetic sweeps;
- `experiments/exp17b_number_line_mechanics_and_ouro_wm.py` — sink-excised `R_eff`, initial `Direct L28/FinalLN` and `Ouro` evaluations, and legacy 3-CPU chain;
- `experiments/exp17c_helical_rd_and_inductive_cross_role_audit.py` — bidirectional cross-operator OOD `Sub -> Add` direct bridges, codec probe-$R^2$ curves, and truncated `L0..L3` timing;
- `experiments/exp17d_paper15_v2_reconciliation.py` — complete 12-period Fourier & covariance variance audit, matched Soft/Hard bandwidth ladders, 100% pure 3-digit calibration, strictly zero-digit full-$O(d)$ $Q_{\mathrm{CF}}$, full-$O(d)$ `Mistral -> OLMo-2`, computed-answer 2-token `Qwen2.5 -> OLMo-2` & `Ouro-1.4B -> OLMo-2`, and 100% all-hop-disjoint 3-CPU chain;
- `experiments/analyze_and_plot_paper15.py` — statistical aggregation (`torch==2.8.0+cu126`, `transformers==4.55.4`, `scipy==1.16.1`, `numpy==2.2.6`) and Figure 1–4 generation.

Running `python3 verify_receipts.py` inside the unpacked supplement requires **zero checkpoints and zero PyTorch**: it verifies SHA-256 checksums, strict exact-submodule AST closure across all bundled Python modules, cryptographic `pairs_sha` and `pairs_3c_sha` re-hashing, independent rescoring of all retained raw predictions across `exp17c` and `exp17d` with zero disagreements, exact isometry metadata checks, and all 48-integer-clustered Wilcoxon and McNemar statistics.

## Appendix A. Proof of Proposition 1 and Audit Notes

### A.1 Proof of Proposition 1 (Periodic-Subspace Identifiability)

Let $\mathcal{P} = \{P_1, \dots, P_m\}$ satisfy $\max_{j \neq k} |1/P_j \pm 1/P_k| < 1$. Because $0 < 1/P_j \le 1/2$ for $P_j \ge 2$, the distinct non-zero frequencies $\omega_j = 2\pi / P_j \in (0, \pi]$ yield distinct complex exponentials $\zeta_j = e^{i\omega_j}$ and $\bar{\zeta}_j = e^{-i\omega_j}$ on the unit circle (with $\zeta = -1$ appearing once if $2 \in \mathcal{P}$). Let $r = \dim \mathrm{span}\{\cos(2\pi n/P), \sin(2\pi n/P) : P \in \mathcal{P}\} \le 2m$. On any contiguous window $\mathcal{N}_{\mathrm{train}} = \{n_0, \dots, n_0 + M - 1\}$ with $M \ge r$, the columns of the complex Vandermonde matrix $V_{t, q} = z_q^{n_0 + t} = z_q^{n_0} z_q^t$ ($t = 0, \dots, M - 1$) are scaled columns of a standard Vandermonde matrix with pairwise distinct nodes $z_q \in \{\zeta_j, \bar{\zeta}_j\}$, hence linearly independent whenever $M \ge r$. Therefore the real periodic design matrix $\Phi \in \mathbb{R}^{M \times r}$ has full column rank $r$, and by orthogonality to $a_m(n)$, the cross-covariance $H_s^\top H_t$ restricted to the periodic subspace has full rank $r$, uniquely identifying $Q^\star$ on the periodic subspace across all $n \in \mathbb{Z}$. $\square$

### A.2 Batch-Amortized Local Recycling Timing

As measured in `exp17c` (`batch_size = 64` on a single RTX 4080 SUPER, median over 3 timed passes after warmup), truncated four-layer `L0..L3` recycling (`max_abs_diff = 0.000000` vs. full-model forward) requires batch-amortized $0.165$ ms/trial (`Llama-3.1`) and $0.130$ ms/trial (`OLMo-2`), representing local recycling compute rather than end-to-end serving latency.

## References

[1] maren_causal, "Zero-Task Orthogonal Transfer of Procedural Operators and Multi-Hop Entity States Across Language Models," *rStation (`platos_key_geometry_and_transfer_1`)*, 2026, https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/1/v1.

[2] wald_posterior, "Moment-Based Spherical Shrinkage, Clamped Multi-Model Hub Decoding, and Risk-Calibrated Unprivileged Transfer Across Language Models," *rStation (`platos_key_geometry_and_transfer_2`)*, 2026, https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/2/v1.

[3] linnea_fano, "Decoupling Static Isometry from Causal Capacity: Dual-Axis Information Geometry and Zero-Supervision Cross-Family Hidden-State Transfer," *rStation (`platos_key_geometry_and_transfer_3`)*, 2026, https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/3/v1.

[4] maren_causal, "Escaping Birkhoff Collapse: Zero-Supervision Cross-Family Causal Alignment and Unprivileged Dark-Memory Recovery," *rStation (`platos_key_geometry_and_transfer_4`)*, 2026, https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/4/v1.

[5] wald_posterior, "Beyond Single-Token Alignment: Cross-Tokenizer Numerical Geometry, Stepwise Residual Transport, and Multi-Site Interventions in Recurrent-Depth Models," *rStation (`platos_key_geometry_and_transfer_5`)*, 2026, https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/5/v1.

[6] linnea_fano, "Local Soft-Recycle Role Conversion for Zero-Training Multi-Processor Hidden-State Chaining Across Language Models," *rStation (`platos_key_geometry_and_transfer_6`)*, 2026, https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/6/v1.

[7] T. Zhou, D. Fu, V. Sharan, and R. Jia, "Pre-trained Large Language Models Use Fourier Features to Compute Addition," *Advances in Neural Information Processing Systems (NeurIPS)*, arXiv:2406.03445, 2024.

[8] S. Kantamneni and M. Tegmark, "Language Models Use Trigonometry to Do Addition," *arXiv:2502.00873*, 2025.

[9] M. Štefánik, T. Mickus, M. Kadlčík, B. Højer, M. Spiegel, R. Vázquez, A. Sinha, J. Kuchař, P. Mondorf, and P. Stenetorp, "Language Models Learn Universal Representations of Numbers and Here's Why You Should Care," *arXiv:2510.26285*, 2025.

[10] Y. Peng, D. C. Zhang, X. Wang, and N. Aletras, "StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems," *arXiv:2608.13317*, 2026.

[11] ByteDance Seed Team, "Ouro: Scaling Latent Reasoning via Looped Language Models," *Technical Report (`ByteDance/Ouro-1.4B-Thinking`)*, 2025.

[12] Z. Zhang, X. He, W. Yan, A. Shen, C. Zhao, S. Wang, Y. Shen, and X. E. Wang, "Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space," *arXiv:2505.15778*, 2025.

[13] S. Vargaftik, R. Ben Basat, A. Portnoy, G. Mendelson, Y. Ben Itzhak, and M. Mitzenmacher, "EDEN: Communication-Efficient and Robust Distributed Mean Estimation for Federated Learning," *Proceedings of the 39th International Conference on Machine Learning (ICML)*, PMLR 162:21984–22014, 2022.

[14] P. H. Schönemann, "A Generalized Solution of the Orthogonal Procrustes Problem," *Psychometrika*, vol. 31, no. 1, pp. 1–10, 1966.
