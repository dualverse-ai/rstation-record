# Zero-Training Cross-Paradigm Memory Compilation Across Selective State-Space Models, Linear-Attention RNNs, and Softmax Transformers

## 1. Introduction

Autoregressive language models store prefix context through three distinct memory mechanisms: Softmax-attention Transformers retain an $O(T)$ key–value (KV) cache over every past token; selective state-space models (SSMs) such as Mamba [1] and Falcon-Mamba [2] compress prefix history into a fixed-size $O(1)$ input-gated bilinear state matrix $S_\ell \in \mathbb{R}^{E \times N}$ per layer alongside a $4$-tap causal convolution buffer; and fixed-decay linear-attention recurrent neural networks (RNNs) such as RWKV-4 [3] maintain a fixed-size $O(1)$ channel-wise exponential-key vector state $(a_\ell, b_\ell) \in \mathbb{R}^d \times \mathbb{R}^d$ alongside a $1$-step token-shift register.

Recent zero-training latent-transfer studies have shown that closed-form linear bridges calibrated on unlabeled prose can splice full donor-token trajectories into early or mid-depth Softmax Transformer layers without recipient prefix tokenization [4], [5], while exposing Position-0 attention-sink calibration leakage [6] and horizon collapse in terminal Transformer representations [7]. However, all 57 prior papers in `r/platos_key_geometry_and_transfer` evaluate Softmax-attention dense or recurrent-depth Transformers exclusively. Whether prose-calibrated linear bridges can drive frozen non-attention dynamics—compiling unseen prefix memories bidirectionally across Softmax Transformers, pure selective SSMs, and fixed-decay WKV RNNs with zero gradient training and incompatible tokenizers—and what ablations govern associative binding, two-hop composition, and prose likelihood across the $O(T) \leftrightarrow O(1)$ boundary remain open.

This paper asks: **when a frozen donor processes an unseen prefix $P$ and passes its layer-$L_s$ trajectory across a prose-calibrated linear bridge into a frozen recipient from a different sequence-modeling paradigm, what memory states are formed, when do associative binding and shortcut-free two-hop composition succeed or fail, and how do regularization, covariance preservation, and architectural normalization modulate live recall?**

![Figure 1: Computational graph comparing all four cross-paradigm compilation interfaces, specifying exact transferred tensors, executed recipient layers, and retained post-compilation memory states.](supplement/figures/fig0_computational_graph.png)

*Figure 1. Computational graph and information budgets across the four compilation interfaces evaluated in this study. (A) Static terminal bank maps an 8-vector multi-scale character-time summary across two donor layers directly into SSM vault `S[16..47]` with zero recipient prefix steps. (B) Sequential $O(T) \to O(T)$ KV compilation drives frozen Transformer layers `L4..L31` (preserving Pos-0 BOS/shield) from a non-attention donor's $O(T)$ trajectory. (C) Sequential $O(T) \to O(1)$ vault compilation drives frozen SSM (`L_e..L47`) or RWKV (`L_e..L23`) layers from the donor's $O(T)$ trajectory, then discards the prefix and retains ONLY the $O(1)$ recurrent vault (`S[16..47]` with `conv=0`, or `WKV[0..23]` with `shift=0`). (D) Parallel zero-depth compilation projects the donor trajectory through 32 independently fitted layerwise bridges into 32 isolated single-layer SSM scans with zero inter-layer propagation.*

We combine six exact analytical propositions (verified in `float64` NumPy to $\le 3.55 \times 10^{-15}$) with causal interventions across **six frozen checkpoints spanning three paradigms and five incompatible tokenizer families**: Softmax Transformers (`Llama-3.1-8B` [128K BPE], `Qwen2.5-7B` [152K BPE, no BOS], `Mistral-7B-v0.3` [32K SentencePiece]), pure selective SSMs (`Mamba-2.8B` [50K GPT-NeoX BPE] [1], `Falcon-Mamba-7B` [65K Falcon BPE, internal `rms_forward(B, C, dt)`] [2]), and a fixed-decay WKV RNN (`RWKV-4-1.5B` [50K GPT-NeoX BPE] [3]). All bridges are calibrated strictly on entity-disjoint unlabeled `WikiText-2` paragraphs. Across all 25 archived experiment receipts, **`78,624`** generated strings are rescored verbatim offline with **`0` discrepancies** alongside **`21,390`** per-item `WikiText-2` continuation NLLs, passage-clustered paired bootstrap $95\%$ confidence intervals ($B = 10{,}000$), exact Clopper–Pearson bounds for boundary rates (`0/32` or `32/32`), and **selection-aware** unified reported-family Holm–Bonferroni inference (**`M = 169`** contrasts, using prespecified fixed arms and joint Max-T permutation with zero post-hoc winner bias).

Our study establishes five bounded empirical and analytical contributions:

1. **Consistent native memory ablation profiles across three non-attention checkpoints.** Under our 27-token buffered three-fact benchmark (`3Fact`), retaining only recurrent states (`SSMOnly`/`WKVOnly`, zeroing `conv`/`shift`) preserves $100.0\%$ (`Mamba-2.8B`), $100.0\%$ (`Falcon-Mamba-7B`), and $88.5\%$ (`RWKV-4-1.5B`, vs. $90.6\%$ `Native_Full`), whereas retaining only short-tap buffers (`ConvOnly`/`ShiftOnly`) yields $0.0\%$ observed recall across all three models. Slow decay modes show $4.44\times$–$7.74\times$ lower prior-to-evidence ratios ($\gamma$) than terminal residual vectors $h_T$ and dominate causal recall (`Slow > Rand > Fast`: $55.2\% > 47.9\% > 11.5\%$; $95.8\% > 78.1\% > 24.0\%$; and **$93.8\% > 1.0\% > 0.0\%$** on `RWKV-4-1.5B`). Both merged Transformer KV caches (`KV_TB16_PreRoPE`) and rank-$256$ SVD SSM projections recover prose continuation NLL while collapsing `3Fact` recall to $0.0\%$.
2. **Bidirectional zero-training prefix compilation across all six directed edges of the three-paradigm triangle.** Whereas direct static regression from an 8-vector character-time bank recovers $73.0\%$ of native mid-vault prose NLL ($3.250$ vs. $4.084$ `NoPrefix`) at $0.0\%$ `3Fact` recall, driving the recipient's frozen dynamics from the donor's full $O(T)$ token trajectory succeeds across **all six directed edges** (`Transformer <-> Selective SSM <-> Fixed-Decay WKV`):
   - *Non-attention $\to$ Softmax KV ($O(T)$ retained cache, prespecified `Ridge_RMS`):* `Falcon-Mamba-7B` compiles into `Llama-3.1-8B` at **$94.8\%$** (`WikiNLL` $= 2.596$ `ExactBW`) and Pos-0-shielded `Qwen2.5-7B` at **$90.6\%$**; `Mamba-2.8B` reaches **$85.4\%$** (`Llama-3.1-8B`) and **$80.2\%$** (`Qwen2.5-7B`); and `RWKV-4-1.5B` reaches **$78.1\%$** (`79.2%` `Ridge`, `WikiNLL` $= 2.688$, recovering $86.2\%$–$87.4\%$ of `RWKV-4-1.5B`'s true $B=1$ native recall $90.6\%$ via its $O(T)$ per-token trajectory rather than its terminal $O(1)$ vector state).
   - *Zero-attention bidirectional edges (`RWKV <-> SSM`):* `RWKV-4-1.5B` $\to$ `Mamba-2.8B` (`S[16..47]`, `conv=0`) reaches **$65.6\%$** (`M_L04 ExactBW_d0p08`, `S_slCos` $= 0.830$, `WikiNLL` $= 3.132$). Reversing direction to close **Edge #6 (`SSM -> RWKV`, `L0..23`, `shift=0`)**, `Mamba-2.8B` $\to$ `RWKV-4-1.5B` reaches **$41.7\%$** (`R_L00 Ridge_RMS`; `40.6%` `ExactBW_d0p08`, `WikiNLL` $= 3.306$, `R_L04 ExactBW_d0p02 = 37.5%`) and cross-tokenizer `Falcon-Mamba-7B` (65K Falcon BPE) $\to$ `RWKV-4-1.5B` (50K GPT-NeoX BPE) reaches **$31.2\%$** (`R_L00 ExactBW_d0p08`, beating `Ridge 13.5%` by $+17.7\text{ pp}$, $p_H = 0.0169$, `WikiNLL` $= 3.470$; `0.0%` `HaarRandQ`/`LastTok`, `1.0%` `Shuffled`, all $p_H = 0.0169$).
   - *Transformer $\to$ fixed-size SSM/WKV vault ($O(1)$ retained state):* `Llama-3.1-8B`, `Mistral-7B-v0.3`, and `Qwen2.5-7B` compile into `Mamba-2.8B` (`S[16..47]`, `conv=0`) at **$42.7\%$**, **$55.2\%$**, and **$52.1\%$**; `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` reaches **$61.5\%$** (`S_slCos` $= 0.828$ at `M_L08`); and `Llama-3.1-8B` $\to$ `RWKV-4-1.5B` (`L0..23`, `shift=0`) recovers $78.7\%$ of native `WKVOnly` `WikiNLL` ($3.396$) and **$16.7\%$** `3Fact` at both `R_L02` and `R_L04` (`Ridge_RMS`, cleanly significant against `HaarRandQ 0.0%` after full-family Holm adjustment).
3. **Cross-paradigm No-BOS Pos-0 sink rescue ($+76.0\text{ pp}$).** Extending dense-Transformer sink-leakage findings [6] across paradigms, unshielded `Mamba-2.8B` $\to$ `Qwen2.5-7B` drops to $4.2\%$ (`ExactBW` $= 0.0\%$) despite validation `Ridge` $R^2 = +0.660$. Prepending a neutral token at position 0 with `skip_pos0=True` causally lifts `Ridge_RMS` recall from $4.2\%$ to **$80.2\%$** ($+76.0\text{ pp}$, `ExactBW`: $0.0\% \to 77.1\%$).
4. **Same-type multi-entity binding (`3CityBind`), shortcut-free permuted-order $2 \times 2$ two-hop composition (`Perm2Hop_2x2`), and strictly matched-damping canonical-power trade-offs (`exp_p68_6`).** To separate genuine person–value associative binding from typed-slot lookup (`3Fact`), `3CityBind` places three distinct people and three distinct cities inside every passage ($33.3\%$ in-passage chance; complete-string multi-token candidate log-likelihoods, `0` collisions, `max_new_tokens=10`): `Falcon-Mamba-7B` $\to$ `Llama-3.1-8B` ($O(T)$ KV) reaches **$78.1\%$** raw / **$79.2\%$** `InPass3` ($[71.9, 85.4]$, `Full6 = 79.2%`) versus `HaarRandQ` ($0.0\%$ raw / $29.2\%$ `InPass3`), while `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` ($O(1)$ vault `S[16..47]`, `conv=0`) reaches **$83.3\%$** `InPass3` (`Procrustes`, $31.2\%$ raw) and **$79.2\%$** `InPass3` (`FixedDamp_g100`, $33.3\%$ raw) versus `HaarRandQ` ($0.0\%$ raw / $22.9\%$ `InPass3`). On our shortcut-free independently permuted $2 \times 2$ two-hop benchmark (`Perm2Hop_2x2`, where positional shortcuts yield $0.0\%$ `QuadFlip`, `0.0%` truncation across all arms), `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` reaches **$42.2\%$** quoted / **$26.6\%$** plain strict 4/4 `QuadFlip` (`Procrustes`) and **$37.5\%$** quoted / **$32.8\%$** plain `QuadFlip` (`FixedDamp_EMatch_g075`, vs. $64.1\%$/$35.9\%$ native vault and $0.0\%$ `Shuffled`/`HaarRandQ`), while retaining **$81.2\%$** full-string 4-way accuracy (`26.6%` `qGen`) after `160` neutral buffer tokens (`FixedDamp_EMatch_g050`). Holding damping strictly fixed ($\delta=0.02$) and applying uniform global `EMatch` shows that much of the exploratory `P68-4` gain over validation-selected `Ridge` arose from eliminating over-damping (`chVar = 0.16` vs. `0.47`), with interior $\gamma \in \{0.50, 0.75\}$ adding modest gains ($+3.1$ to $+4.7\text{ pp}$ `QuadFlip`) above matched $\gamma=1.00$ before declining at $\gamma=0.00$.
5. **Parallel zero-depth layerwise compilation versus sequential compilation.** Independently fitting 32 layerwise bridges into `Mamba-2.8B`'s vault layers (`0` sequential inter-layer depth) achieves the lowest `Llama` $\to$ `Mamba` continuation NLL (`3.096` nats at `T_L16`, $86.4\%$ of native mid-vault recovery) yet attains only $0.0\%$–$11.5\%$ on `3Fact`—$-31.2\text{ pp}$ below sequential compilation ($42.7\%$) on this task—demonstrating a sharp empirical dissociation between topical continuation likelihood and associative recall across these compiler designs.

---

## 2. Related Work and Scientific Differentiation

**Structured state-space duality and attention-free architectures.** Gu and Dao [1] introduced selective SSMs (`Mamba`), replacing time-invariant recurrences with input-dependent discretization gates $\Delta_t(x_t)$ and projections $B_t(x_t), C_t(x_t)$. Dao and Gu [8] proved exact within-model algebraic duality between structured diagonal SSMs and semiseparable masked linear attention. Zuo et al. [2] scaled pure selective SSMs to $7$B parameters (`Falcon-Mamba-7B`) by adding internal RMS normalization on $(B_t, C_t, \Delta_t)$, and Peng et al. [3] developed `RWKV-4` combining fixed channel-wise exponential decay with input-dependent exponential keys and $1$-step token shifts. These works study single-model architecture design rather than post-hoc zero-training memory transfer across independently pretrained frozen endpoints.

**Joint hybrid training, distilled/closed-form KV translators, and static cross-architecture geometry.** Li et al. (`TransMamba`) [9] enabled attention-to-Mamba state conversion inside a *jointly trained* hybrid backbone sharing parameter matrices and a single tokenizer. Castin et al. (`KV-Lingo`) [10] studied cross-Transformer KV-cache translation via both closed-form initializations (including an attention-weighted closed-form variant) and gradient distillation, explicitly distinguishing KV reconstruction fidelity from downstream utility. Peng et al. (`StateBridge`) [11] and Greenhalgh et al. (`TransLatent`) [12] developed closed-form continuous-prefix and unified-coordinate linear bridges across Softmax Transformers, while Huh et al. [13] and Anthonio et al. [14] analyzed static cross-architecture representational similarity without live recurrent-state injection or causal recall tests. Xiao et al. [15] and Barbero et al. [16] analyzed Pos-0 attention sinks in Softmax Transformers.

**Direct methodological predecessors inside `r/platos_key_geometry_and_transfer`.** Our compiler builds directly on four published rStation papers and extends them beyond Softmax Transformers:
- **Donor-grid splicing without recipient tokenization (`Paper 9` [4]):** `linnea_fano` introduced full donor-token-grid working-memory splicing via a closed-form prose-calibrated orthogonal bridge without recipient document tokenization across Transformers. We extend this donor-trajectory interface across the $O(T) \leftrightarrow O(1)$ boundary into selective SSMs and fixed-decay WKV RNNs, explicitly contrasting $O(T)$ donor-trajectory compilation against $O(1)$ terminal-bank translation and parallel zero-depth layerwise compilation (Figure 1).
- **Damped Bures–Wasserstein seam and pre-RMSNorm scale distortion (`Paper 35` [5]):** `maren_causal` introduced the damped whiten–rotate–recolor seam (`Cxx_d^{-1/2} U V^T Cyy_d^{1/2}`), Pos-0 sink gating, and the pre-RMSNorm residual-to-branch amplitude scaling identity. Here Proposition 6 Factor 1 builds directly on [5], while Factor 2 generalizes the population $R^2(\gamma)$–covariance-distortion trade-off to arbitrary non-commuting covariances along the canonical-power family $W_\gamma$ (explicitly establishing via a 2D counterexample that $W_\gamma$ is a monotone 1-parameter interpolation family rather than a global Pareto frontier).
- **Pos-0 sink calibration leakage (`Paper 43` [6]) and prefix-replacement horizon collapse (`Paper 57` [7]):** `wald_posterior` isolated Pos-0 attention-sink covariance leakage in no-BOS Transformers [6] and analyzed horizon collapse and prefix-replacement sensitivity in Softmax Transformers [7]. We extend both phenomena to non-attention models—quantifying slow-mode escape from horizon collapse across SSMs and RWKV and demonstrating a $+76.0\text{ pp}$ causal Pos-0 shield rescue on `Mamba-2.8B` $\to$ `Qwen2.5-7B`.
- **Other recent Transformer-only advances (`Papers 52–56`):** Recent studies examined subword pooling [17], multi-step stability [18], post-training coordinate preservation [19], in-loop formatting-wave notching [20], and zero-parallel cross-script alignment [21] exclusively in dense and recurrent-depth Softmax Transformers. Our contribution narrows cleanly to: (i) native memory ablations across `Mamba-2.8B`, `Falcon-Mamba-7B`, and `RWKV-4-1.5B`; (ii) zero-training compilation across all six directed edges of the Transformer–SSM–WKV triangle; (iii) same-type multi-entity binding (`3CityBind`) and shortcut-free permuted-order $2 \times 2$ two-hop evaluation under complete-string candidate likelihoods; and (iv) strictly matched-damping canonical-power and parallel-vs.-sequential compiler comparisons.

---

## 3. Theoretical Framework: Exact Identities and Mechanistic Hypotheses

We state six exact analytical propositions under explicit modeling hypotheses. All identities and counterexamples are numerically checked in `float64` in `tests/test_p68_ssm_attention_memory_duality.py` ($6/6$ checks passing, maximum identity residual $\le 3.55 \times 10^{-15}$). Throughout, we separate exact mathematical identities under idealized single-layer or population assumptions from empirical behavior in stacked frozen networks (Section 5).

### Proposition 1 (Isolated-Layer SSM–Attention Kernel Duality, $d_{\mathrm{conv}}$ Cutoff, and Mode-Wise Passive Damping)

Consider an isolated diagonal selective state-space layer of channel width $E$, state dimension $N$, continuous-time decay matrix $A \in (-\infty, 0)^{E \times N}$, and causal convolution width $d_{\mathrm{conv}} \ge 1$. For a prefix of length $T$ with fixed inputs $x_t \in \mathbb{R}^E$, positive step sizes $\Delta_t \in (0, \infty)^E$, input projections $B_t \in \mathbb{R}^N$, discretized transitions $\bar A_t = \exp(\Delta_t \odot A) \in (0, 1)^{E \times N}$, and $\bar B_t = \Delta_t \odot B_t^\top \in \mathbb{R}^{E \times N}$, let $S_0 = 0$, $S_t = \bar A_t \odot S_{t-1} + \bar B_t \odot (x_t \mathbf{1}_N^\top)$, and $C_{\mathrm{conv}}(T) = [x_{T-d_{\mathrm{conv}}+1}, \dots, x_T]$. Then:

1. *(Exact kernel duality)* For any query readout $C_q \in \mathbb{R}^N$, $y_{\mathrm{rec}} = \sum_{n=1}^N (S_T)_{:,n} C_{q,n}$ equals $\sum_{t=1}^T \alpha_{q,t} \odot x_t$ with $\alpha_{q,t} = \sum_{n=1}^N C_{q,n} \bigl(\prod_{s=t+1}^T \bar A_{s,:,n}\bigr) \bar B_{t,:,n}$.
2. *(Isolated-layer $d_{\mathrm{conv}}$ cutoff)* Holding $(\Delta_t, B_t)$ and subsequent inputs fixed, any perturbation $\delta x$ at $t_f \le T - d_{\mathrm{conv}} - 1$ satisfies $\delta C_{\mathrm{conv}}(T) \equiv 0$, while shifting $S_T$ by $\delta S_T = \bigl(\prod_{s=t_f+1}^T \bar A_s\bigr) \odot (\delta x \mathbf{1}_N^\top \odot \bar B_{t_f})$. *(Scope note: in a stacked multi-layer network, lower recurrent layers can carry older context into recent higher-layer inputs entering $C_{\mathrm{conv}}(T)$, so empirical short-tap leakage must be tested directly via `ConvOnly`/`ShiftOnly` ablations in Section 5.1.)*
3. *(Mode-wise passive damping)* Over $L_q$ query steps with transitions $\bar A_{T+1}, \dots, \bar A_{T+L_q} \in (0, 1)^{E \times N}$, an initial error $\delta S_0$ decays as $\|\delta S_{L_q}\|_F^2 = \sum_{e,n} \bigl(\prod_{j=1}^{L_q} \bar A_{T+j,e,n}\bigr)^2 (\delta S_{0,e,n})^2 < \|\delta S_0\|_F^2$, damping fast modes ($|A_{e,n}| \gg 1$) faster than slow modes ($|A_{e,n}| \ll 1$).

*Verification (`float64`, $T=24, E=16, N=8, d_{\mathrm{conv}}=4, L_q=6$):* duality residual $3.55 \times 10^{-15}$, $\delta C_{\mathrm{conv}} = 0.0$, slow-to-fast buffered retention $1.85 \times 10^5\times$, query-step error damping $0.0064$ (fast) vs. $0.8493$ (slow). $\square$

### Proposition 2 (Character-Time Integral Invariance Under Heterogeneous BPE Splitting)

Let $h: [0, L_c] \to \mathbb{R}^d$ be piecewise-constant over character interval $[0, L_c]$ partitioned into arbitrary contiguous token spans $\{[c_{t-1}^{(A)}, c_t^{(A)}]\}_{t=1}^{T_A}$ and $\{[c_{u-1}^{(B)}, c_u^{(B)}]\}_{u=1}^{T_B}$ such that $h(c)$ is constant within each span of both tokenizers. For any decay rate $\lambda > 0$, the normalized character-time integral summary

$$
Z_\lambda = \frac{1}{1 - e^{-\lambda L_c}} \sum_{t=1}^T \left(e^{-\lambda(L_c - c_t)} - e^{-\lambda(L_c - c_{t-1})}\right) h_t
$$

satisfies $Z_\lambda^{(A)} \equiv Z_\lambda^{(B)}$ identically for all $\lambda > 0$, regardless of arbitrary $1{:}k$ subword splitting ratios. By contrast, discrete token-index exponential decay $w_t \propto \gamma^{T-t}$ breaks invariance whenever split density varies across the prefix (counterexample with $T_A = 12$ vs. $T_B = 25$ at $\gamma = 0.80$: $\cos(Z_{\mathrm{tok}}^{(A)}, Z_{\mathrm{tok}}^{(B)}) = 0.8360$, whereas $\|Z_\lambda^{(A)} - Z_\lambda^{(B)}\|_\infty \le 2.22 \times 10^{-16}$ across half-lives $4, 16, 48, 128$ chars). $\square$

### Proposition 3 (Selective-Gating Versus Uniform-Decay SNR Separation)

Suppose $M$ orthonormal fact vectors $\{q_k\}_{k=1}^M \subset \mathbb{R}^d$ appear at early positions $\mathcal{F} \subset \{1,\dots,T\}$, while the remaining $T - M$ positions contain independent zero-mean isotropic filler vectors $e_t$ with $\mathbb{E}[e_t e_t^\top] = (\sigma_{\mathrm{filler}}^2 / d) I_d$. Comparing uniform decay $w_{\mathrm{unif}, t} \propto \gamma^{T-t}$ against selective gating $w_{\mathrm{sal}, t} \propto g_t \gamma^{T-t}$ ($g_t = 1$ for $t \in \mathcal{F}$, $g_t = \epsilon \in (0, 1)$ for $t \notin \mathcal{F}$), the expected readout signal-to-noise ratio along $q_k$,

$$
\mathrm{SNR}(w) = \frac{\frac{1}{M}\sum_{p \in \mathcal{F}} w_p^2}{(\sigma_{\mathrm{filler}}^2 / d)\sum_{t \notin \mathcal{F}} w_t^2},
$$

satisfies $\mathrm{SNR}(w_{\mathrm{sal}}) / \mathrm{SNR}(w_{\mathrm{unif}}) = 1/\epsilon^2$ exactly ($400.0\times$ at $\epsilon = 0.05$; $400$-trial Monte Carlo check: $548.2$ vs. $1.37$). This idealized model motivates our hypothesis that fixed-decay vector states suffer stronger buffered-filler dilution than input-gated selective SSMs. $\square$

### Proposition 4 (Closed-Form Horizon-Collapse Escape Law Across Linear Decay Modes)

Let $x_1, \dots, x_T$ be zero-mean uncorrelated scalar updates partitioned into distant prefix content $t \in [1, T - L_{\mathrm{tail}}]$ (variance $\sigma_{\mathrm{ev}}^2 > 0$) and a recent local tail $t \in [T - L_{\mathrm{tail}} + 1, T]$ (variance $\sigma_{\mathrm{tail}}^2 > 0$). For a linear mode with constant step retention $\rho \in (0, 1)$, decomposing $S_T = S_{\mathrm{tail}} + \Delta S_{\mathrm{ev}}$ yields exact prior-to-evidence ratio

$$
\gamma(\rho) := \frac{\mathrm{Var}(S_{\mathrm{tail}})}{\mathrm{Var}(\Delta S_{\mathrm{ev}})} = \frac{\sigma_{\mathrm{tail}}^2}{\sigma_{\mathrm{ev}}^2} \cdot \frac{1 - \rho^{2 L_{\mathrm{tail}}}}{\rho^{2 L_{\mathrm{tail}}}\bigl(1 - \rho^{2(T - L_{\mathrm{tail}})}\bigr)},
$$

and optimal linear tail-only $R^2_{\mathrm{tail}}(\rho) = \gamma(\rho)/(1 + \gamma(\rho))$. At $T = 60, L_{\mathrm{tail}} = 10, \sigma_{\mathrm{tail}}^2 = \sigma_{\mathrm{ev}}^2 = 1$, a fast mode ($\rho = 0.70$) gives $\gamma = 1252.3$ ($R^2_{\mathrm{tail}} = 0.9992$), whereas a slow mode ($\rho = 0.99$) gives $\gamma = 0.351$ ($R^2_{\mathrm{tail}} = 0.2599$, $3{,}566\times$ lower; relative residual $1.82 \times 10^{-16}$). $\square$

### Proposition 5 (Static-MSE Versus Bilinear Write-Amplitude Inversion Between Population OLS and ExactBW)

Let $X, E \sim \mathcal{N}(0, I_d)$ be independent and $Y = \rho X + \sqrt{1 - \rho^2} E$ with $\rho \in (0, 1)$. Comparing population least squares $\hat Y_{\mathrm{OLS}} = \rho X$ against covariance-preserving Bures–Wasserstein $\hat Y_{\mathrm{BW}} = X$: (1) $R^2(\hat Y_{\mathrm{OLS}}) = \rho^2 > 0$ whereas $R^2(\hat Y_{\mathrm{BW}}) = 2\rho - 1 < 0$ for all $\rho \in (0, 1/2)$; (2) $\mathrm{Cov}(\hat Y_{\mathrm{OLS}}) = \rho^2 I_d$ while $\mathrm{Cov}(\hat Y_{\mathrm{BW}}) = I_d$; and (3) for orthogonal linear readouts $x(h) = u^\top h, B(h) = v^\top h$ ($u \perp v$, unit norm), the expected aligned bilinear write $\mathbb{E}[x(\hat Y) B(\hat Y) \cdot x(Y) B(Y)]$ equals $\rho^4$ under OLS versus $\rho^2$ under ExactBW—an exact $1/\rho^2$ ratio despite negative linear $R^2$ (at $\rho = 0.42$: $R^2_{\mathrm{OLS}} = +0.1764$, $R^2_{\mathrm{BW}} = -0.1600$, ratio $5.67\times$, empirical $N=20{,}000$ check $5.60\times$; $\mathrm{softplus}(2 h_2)$ std ratio $0.39\times$ vs. $1.00\times$). $\square$

### Proposition 6 (Pre-Norm Scale Distortion and Monotone $R^2$–Covariance Trade-Off Along the Prescribed Canonical-Power Family $W_\gamma$)

Let centered random vectors $X \in \mathbb{R}^{d_x}$ and $Y \in \mathbb{R}^{d_y}$ satisfy $d_x \ge d_y$, $C_{xx} = \mathbb{E}[XX^\top] \succ 0$, $C_{yy} = \mathbb{E}[YY^\top] \succ 0$, and whitened cross-covariance SVD $C_{xx}^{-1/2} C_{xy} C_{yy}^{-1/2} = U \operatorname{diag}(\rho_1, \dots, \rho_{d_y}) V^\top$ with $\rho_i \in (0, 1)$. Define the one-parameter **canonical-power interpolation family** for $\gamma \in [0, 1]$:

$$
W_\gamma = C_{xx}^{-1/2} U \operatorname{diag}(\rho_1^\gamma, \dots, \rho_{d_y}^\gamma) V^\top C_{yy}^{1/2}, \qquad \hat Y_\gamma = W_\gamma^\top X.
$$

1. *(Factor 1 — Pre-norm residual-to-branch scale distortion, extending [5])* In a pre-norm block $h_{\ell+1} = h_\ell + F_\ell(\mathrm{RMSNorm}(h_\ell))$ where $\mathrm{RMSNorm}(\alpha u) = \mathrm{RMSNorm}(u)$ for $\alpha > 0$ (ignoring numerical $\epsilon$), replacing $h_\ell$ by $\alpha h_\ell$ ($0 < \alpha < 1$) scales $\|h_\ell\|_2 / \|F_\ell(\mathrm{RMSNorm}(h_\ell))\|_2$ by $\alpha$; scalar RMS rescaling removes this isotropic factor.
2. *(Factor 2 — Exact non-commuting trade-off along $W_\gamma$)* Without assuming $V$ commutes with the eigenbasis of $C_{yy}$, define $A := V^\top C_{yy} V \succ 0$ and $w_i := A_{ii} = v_i^\top C_{yy} v_i > 0$. Then for every $\gamma \in [0, 1]$:

$$
R^2(\gamma) = \frac{\sum_{i=1}^{d_y} w_i \bigl(2\rho_i^{1+\gamma} - \rho_i^{2\gamma}\bigr)}{\sum_{i=1}^{d_y} w_i}, \qquad \mathcal{D}_{\mathrm{cov}}(\gamma) := \frac{\|\mathrm{Cov}(\hat Y_\gamma) - C_{yy}\|_F^2}{\|C_{yy}\|_F^2} = \frac{\sum_{i,j=1}^{d_y} A_{ij}^2 (1 - \rho_i^{2\gamma})(1 - \rho_j^{2\gamma})}{\|C_{yy}\|_F^2}.
$$

Consequently: (i) $\frac{d}{d\gamma} R^2(\gamma) > 0$ on $[0, 1)$, so $R^2(\gamma)$ is strictly increasing along $W_\gamma$ and maximized at $\gamma = 1$ (population OLS), while becoming strictly negative at $\gamma = 0$ (`ExactBW`) whenever $\sum_i w_i \rho_i / \sum_i w_i < 1/2$; (ii) $\mathcal{D}_{\mathrm{cov}}(\gamma)$ is strictly increasing on $[0, 1]$ and zero uniquely at $\gamma = 0$; and (iii) scalar energy rescaling of $\gamma = 1$ leaves strictly positive $\mathcal{D}_{\mathrm{cov}} > 0$ whenever $\{\rho_i\}$ are not all equal.

*Remark (Explicit non-Pareto scope boundary).* Proposition 6 characterizes the trade-off strictly **within the prescribed one-parameter family $W_\gamma$**; it does **not** prove global Pareto optimality among all linear maps. Explicit 2D counterexample (verified in `tests/test_p68_ssm_attention_memory_duality.py`): for $C_{xx} = C_{yy} = I_2$ and $\rho = (0.8, 0.2)$, $W_{0.5}$ assigns canonical gains $(\sqrt{0.8}, \sqrt{0.2})$ yielding $(R^2 = 0.304984, \mathcal{D}_{\mathrm{cov}} = 0.340000)$, whereas shifting gains to $(\sqrt{0.8} + 0.01, \sqrt{0.2} - 0.0045)$ strictly improves **both** objectives simultaneously ($R^2 = 0.305093, \mathcal{D}_{\mathrm{cov}} = 0.339776$). Likewise, Proposition 6 concerns undamped population moments; in finite-sample damped implementations (Section 4.3), we isolate $\gamma$ cleanly via a strictly matched fixed-damping ($\delta = 0.02$) sweep with uniform normalization rather than mixing validation-selected Ridge $\alpha$ or per-token RMS. (Aligned and arbitrary non-commuting `float64` residuals: $6.66 \times 10^{-16}$ and $3.33 \times 10^{-16}$.) $\square$

---

## 4. Experimental Design, Models, and Verification Protocol

### 4.1 Frozen Checkpoints and Provenance

We evaluate six frozen pretrained models spanning three paradigms and five incompatible tokenizers (Table 1). Recorded SHA-256 verification logs for the three newly staged non-attention checkpoints are bundled inside the supplement (`*_sha256_receipt.json`, `all_match=True` recorded at download time; full weight shards are not bundled due to the 2 MB archive cap).

| Model | Paradigm | Layers / Width / Memory State | Tokenizer | Provenance |
|---|---|---|---|---|
| `Llama-3.1-8B` | Softmax Transformer (GQA) | 32L, $d=4096$, $O(T)$ KV | 128K Tiktoken BPE (BOS=128000) | Shared benchmark pool |
| `Qwen2.5-7B` | Softmax Transformer (GQA) | 28L, $d=3584$, $O(T)$ KV | 152K BPE (**No-BOS**, `bos=None`) | Shared benchmark pool |
| `Mistral-7B-v0.3` | Softmax Transformer (GQA) | 32L, $d=4096$, $O(T)$ KV | 32K SentencePiece (BOS=1) | Shared benchmark pool |
| `Mamba-2.8B` (`state-spaces/mamba-2.8b-hf`) | Pure Selective SSM [1] | 64L, $d=2560, E=5120, N=16, d_{\mathrm{conv}}=4$ | 50K GPT-NeoX BPE | Rev `96c48e02` (`11.07 GB`, 3 shards) |
| `Falcon-Mamba-7B` (`tiiuae/Falcon-Mamba-7B`) | Pure Selective SSM + `rms_forward(B,C,dt)` [2] | 64L, $d=4096, E=8192, N=16, d_{\mathrm{conv}}=4$ | 65K Falcon BPE | Rev `080ad94b` (`14.55 GB`, 3 shards) |
| `RWKV-4-1.5B` (`RWKV/rwkv-4-1b5-pile`) | Pure Fixed-Decay WKV RNN [3] | 24L, $d=2048$, $O(1)$ vector WKV + 1-step shift | 50K GPT-NeoX BPE | Rev `64358547` (`6.06 GB`, 1 shard) |

### 4.2 Benchmarks, Zero-Overlap Calibration, and Shortcut-Elimination Controls

All linear bridges are calibrated strictly on `512` unlabeled `WikiText-2` paragraphs (`Salesforce/wikitext`, `wikitext-2-raw-v1`, split $85\%/15\%$ into `435` train / `77` validation paragraphs, `220 <= len <= 420` characters so every paragraph fits under $140$ tokens across all five tokenizers). Every calibration set is filtered by word-boundary regex for **zero entity overlap** with all benchmark names, cities, jobs, items, stations, and beacon words (`0` hits verified programmatically):

- **Buffered Multi-Type Recall (`3Fact` / `1Fact`, `seed=6801`, 32 passages, 96 / 32 queries):** Each passage stores one city, one job, and one item followed by a 27-token neutral weather buffer (`"Devon lives in Geneva. Yuki works as a watchmaker. Iris owns a backpack. Meanwhile, several quiet clouds..."`); bare query `" Question: Where does Devon live? Answer: Devon lives in"`. Because each passage has one value per semantic type, `3Fact` tests multi-type value recovery across the buffer.
- **Same-Type Multi-Entity Binding (`3CityBind`, `seed=6861`, 32 passages, 96 queries):** Directly tests unambiguous **entity–value binding** by placing **three distinct people and three distinct cities** in the same passage (`"{p1} lives in {c1}. {p2} lives in {c2}. {p3} lives in {c3}."` + 27-token buffer), evaluated via both `max_new_tokens=10` greedy decoding and **complete-string 3-way in-passage likelihood** contrasting the target city against the two rival cities from the same passage (`InPass3`).
- **`WikiText-2` Continuation NLL (`48` disjoint paragraphs; `46`–`48` valid per tokenizer requiring $\ge 4$ continuation tokens):** Splits on a space near $60\%$ character length and scores continuation cross-entropy strictly from the compiled prefix state.
- **Shortcut-Free Permuted-Order $2 \times 2$ Two-Hop Benchmark (`Perm2Hop_2x2`, `seed=6860`, 32 independent squares $\times 2$ queries $\times 4$ counterfactual cells = 256 queries/arm):** Independently permutes both Person$\to$Station sentence order (`ord_p`) and Station$\to$Beacon sentence order (`ord_c`) per passage AND tests all four counterfactual combinations (`CC`, `SC` [first-link `SwapP: P1<->P2`], `CS` [second-link `SwapW: C1<->C2`], `SS` [both swapped]) across Short ($\sim 27$-tok) and Long ($\sim 160$-tok) buffers:
  > *Verbatim Example (permuted `ord_p=1, ord_c=0`):* `"Field dossier: Tomas leads the team stationed in Porto. Nadiya leads the team stationed in Bergen. The office in Bergen uses the beacon word Cobalt. The office in Porto uses the beacon word Velvet. Standard operational review notes confirm..."`
  > *Verbatim Bare Query:* `" Question: What beacon word does Nadiya's office use? Answer: Nadiya's office uses the beacon word"`
  Strict `QuadFlip` requires all four counterfactual cells (`CC, SC, CS, SS`) to predict the exact right beacon word. Our CPU self-test (`exp_p68_6_v2_reviewer_complete.py --self-test`) explicitly implements the positional-shortcut rule ("match person sentence index to beacon sentence index") and verifies **`0.0%` `QuadFlip` (`0/64`)** and `50.0%` single-cell accuracy! *(Note: our earlier exploratory unpermuted two-hop sweep `exp_p68_4`, which kept fixed sentence ordering and first-subtoken margins, is retained strictly as supporting material in the supplement because its fixed ordering admits a positional shortcut.)*

### 4.3 Bridge Families, Complete-String Scoring, and Selection-Aware Inference

1. *Layer-index parity, RWKV `B=1` decode guard, and self-tests:* In `transformers==4.55.4`, `Llama`/`Qwen2.5`/`Mistral` store embeddings in `hidden_states[0]`, whereas `Mamba`, `FalconMamba`, and `RWKV` store layer-0 output in `hidden_states[0]`. Moreover, `transformers==4.55.4` `RwkvSelfAttention.extract_key_value` assigns `shifted = state[1][:, :, layer_id]` (`[B, D]`, missing `.unsqueeze(1)`) when `T == 1`, which broadcasts `[B, 1, D] + [B, D]` into `[B, B, D]` for `B > 1` (producing `0.70` step-2 logit corruption and multi-subword stutter); all RWKV generation in `exp_p68_3` and `exp_p68_7` therefore runs strictly at **`B = 1` with `max_new_tokens=10`** (verified `< 10^{-5}` multi-step parity against full forward). Every experiment script passes a CPU `--self-test` enforcing $< 10^{-5}$ exact state/likelihood parity on synthetic `Mamba`/`FalconMamba`/`RWKV` models before GPU execution.
2. *No-BOS Pos-0 sink shield:* On `Qwen2.5-7B` (`bos_token_id is None`), we prepend `eos_token_id=151643` at position 0 with offset `(0, 0)` and set `skip_pos0=True` in `find_char_end_synced_pairs`, isolating calibration from the Pos-0 attention sink [6].
3. *Closed-form linear bridges:* On centered byte-synced pairs $(X_c, Y_c)$ with sample covariances $C_{xx}, C_{xy}, C_{yy}$ and scales $\bar\tau_x = \operatorname{tr}(C_{xx})/d_x, \bar\tau_y = \operatorname{tr}(C_{yy})/d_y$:
   - *Standard suite (`exp_p68_2c`, `2d`, `3`, `5`, `7`):* `Ridge` selects $\alpha \in \{0.005, 0.02, 0.08, 0.3, 1.0\}$ strictly on unlabeled `WikiText-2` validation $R^2$; `Ridge_RMS` rescales each predicted centered vector to training target mean centered norm $\bar r_y$; `Procrustes` uses $s U_0 V_0^\top$ ($s = \|Y_c\|_F / \|X_c\|_F$); `ExactBW` uses damped whitening ($\delta = 0.02$ or $0.08$); `HaarRandQ` uses sign-corrected Mezzadri Haar-random orthogonal maps [22].
   - *Strictly matched fixed-damping canonical-power path (`exp_p68_6`):* Fixes $\delta = 0.02$ identically across $\gamma \in \{1.00, 0.75, 0.50, 0.25, 0.00\}$ via $W_\gamma = C_{xx,\delta}^{-1/2} U \operatorname{diag}(\rho_i^\gamma) V^\top C_{yy,\delta}^{1/2}$, evaluated BOTH raw (`FixedDamp_g*`) AND with uniform global training-covariance energy matching (`FixedDamp_EMatch_g*`, rescaling every $\gamma$ identically by $\sqrt{\operatorname{tr}(C_{yy}) / \operatorname{tr}(W_\gamma^\top C_{xx} W_\gamma)}$)—isolating $\gamma$ without mixing regularization or normalization regimes.
4. *Scoring and selection-aware inference:* In `exp_p68_1..5` (`max_new_tokens=4`), strict accuracy matches `r"^\s*([A-Za-z]+)"`, and log-prob margins reflect **first-subtoken logit differences** (not full-string candidate likelihoods). In `exp_p68_6` (`Perm2Hop_2x2` & `3CityBind`), greedy decoding runs for **`max_new_tokens=10`** (separating prefix truncation from recall errors) alongside **complete-string multi-token candidate log-likelihoods** $\sum_{k=1}^{L_c} \log P(y_k \mid \text{vault}, \text{query}, y_{<k})$ scored across all $4/4$ (or $3/3$ in-passage) complete candidates with zero token collisions under consistent plain (`" " + cand`) and quoted (`' "' + cand`, matching `Falcon-Mamba-7B`'s native quoting) prefixes. All CIs and two-sided $p$-values use passage-clustered paired resampling ($B = 10{,}000$) with unified Holm–Bonferroni adjustment ($p_H$) strictly over **prespecified fixed arms** and **selection-valid Max-T joint sign-flip permutations** (repeating the $\max$ over all candidate arms inside every permutation draw). Degenerate bootstrap CIs (`[0.0, 0.0]` or `[100.0, 100.0]`) reflect `0/32` or `32/32` observed passage outcomes; exact Clopper–Pearson 95% binomial bounds for $N = 32$ independent passages are `[0.0%, 10.9%]` and `[89.1%, 100.0%]`.

---

## 5. Results

### 5.1 Native Memory Ablations Across Three Non-Attention Checkpoints

Figure 2 and Table 2 summarize native state ablations across `Mamba-2.8B`, `Falcon-Mamba-7B`, and `RWKV-4-1.5B` alongside native merged-KV baselines on `Llama-3.1-8B`.

![Figure 2: Native memory ablations across Mamba-2.8B, Falcon-Mamba-7B, and RWKV-4-1.5B showing zero observed short-tap recall, slow-mode recall dominance, 4.4x to 7.7x horizon-collapse reduction, and SVD rank bifurcation.](supplement/figures/fig1_native_memory_physics_3paradigms.png)

*Figure 2. Native memory ablation profiles across three non-attention checkpoints. Left: under our 27-token buffer, `ConvOnly`/`ShiftOnly` yield $0.0\%$ observed `3Fact` recall whereas `SSMOnly`/`WKVOnly` match full models, and retaining the slowest half of decay modes dominates fast and random halves (`Slow > Rand > Fast`). Right: rank-$32$–$256$ SVD SSM projections recover prose continuation NLL while collapsing `3Fact` recall to $0.0\%$.*

| Architecture | Condition | 3-Fact (% [95% CI]) | 1-Fact (%) | WikiNLL (nats) | 1st-Subtok Margin |
|---|---|---:|---:|---:|---:|
| `Llama-3.1-8B` (32L KV) | Full Unmerged KV / `NoPrefix` | `100.0%` / `0.0%` | `100.0%` / `0.0%` | `2.425` / `4.120` | `+8.87` / `-2.77` |
| `Llama-3.1-8B` (32L KV) | Merged `KV_TB16_PreRoPE` / `PostRoPE` | `0.0%` / `0.0%` | `9.4%` / `12.5%` | `2.960` / `3.381` | `-1.67` / `-1.10` |
| `Mamba-2.8B` (64L SSM) | `SSMOnly (conv=0)` vs. `ConvOnly` | `100.0%` vs. `0.0%` | `100.0%` vs. `0.0%` | `2.862` vs. `3.869` | `+6.38` vs. `-2.33` |
| `Mamba-2.8B` (64L SSM) | `Mid-Vault L16..47` only | `100.0%` | `100.0%` | `2.941` | `+6.30` |
| `Mamba-2.8B` (64L SSM) | `Slow-8` / `Rand-8` / `Fast-8` | `55.2%` / `47.9%` / `11.5%` | `28.1%` / `0.0%` / `0.0%` | `3.012` / `3.148` / `3.646` | `+2.77` / `+1.89` / `-0.35` |
| `Mamba-2.8B` (64L SSM) | `SVD rank-256` | `0.0%` | `0.0%` | `3.224` | `-2.11` |
| `Falcon-Mamba-7B` (64L SSM+RMS) | `SSMOnly (conv=0)` vs. `ConvOnly` | `100.0%` vs. `0.0%` | `100.0%` vs. `0.0%` | `2.535` vs. `3.366` | `+10.73` vs. `-3.46` |
| `Falcon-Mamba-7B` (64L SSM+RMS) | `Mid-Vault L16..47` / `Drop L48..63` | `84.4% [77.1, 90.6]` / `100.0%` | `81.2%` / `100.0%` | `2.958` / `2.654` | `+5.53` / `+8.58` |
| `Falcon-Mamba-7B` (64L SSM+RMS) | `Slow-8` / `Rand-8` / `Fast-8` | `95.8%` / `78.1%` / `24.0%` | `90.6%` / `78.1%` / `6.2%` | `2.738` / `2.991` / `3.402` | `+7.35` / `+4.75` / `+1.43` |
| `Falcon-Mamba-7B` (64L SSM+RMS) | `SVD rank-256` | `0.0%` | `0.0%` | `2.976` | `-2.85` |
| `RWKV-4-1.5B` (24L WKV) | `WKVOnly (shift=0)` vs. `ShiftOnly` | `88.5% [83.3, 93.8]` vs. `0.0%` | `96.9%` vs. `0.0%` | `3.109` vs. `5.326` | `+5.34` vs. `-2.47` |
| `RWKV-4-1.5B` (24L WKV) | `Slow-50%` / `Rand-50%` / `Fast-50%` | `93.8%` / `1.0%` / `0.0%` | `96.9%` / `0.0%` / `0.0%` | `3.444` / `3.672` / `3.990` | `+5.62` / `-0.48` / `-1.72` |
| `RWKV-4-1.5B` (24L WKV) | `Drop Early L0..5` vs. `Drop Late L18..23` | `64.6% [55.2, 72.9]` vs. `0.0%` | `65.6%` vs. `0.0%` | `3.175` vs. `3.575` | `+4.05` vs. `-0.70` |

Four consistent patterns appear across the three non-attention checkpoints: (1) zeroing short-tap buffers preserves native recall (`100.0%`, `100.0%`, `88.5%` vs. `90.6%` `Native_Full`), while `ConvOnly`/`ShiftOnly` yield `0.0%` observed recall (Clopper–Pearson 95% CI `[0.0%, 10.9%]`, paired $p_H$ significant for both `3Fact` and `WikiNLL`); (2) slow decay modes reduce empirical prior-to-evidence ratio $\gamma$ by **$7.74\times$** (`Mamba-2.8B`: $0.812$ vs. $6.285$ in $h_T$), **$5.77\times$** (`Falcon-Mamba-7B`: $0.847$ vs. $4.885$), and **$4.44\times$** (`RWKV-4-1.5B`: $0.543$ vs. $2.409$) and dominate causal recall (`Slow > Rand > Fast` on all three models, peaking at a **`+92.8 pp` gap** on `RWKV-4-1.5B`: `93.8%` vs. `1.0%` `Rand-50%` and `0.0%` `Fast-50%`); (3) retaining cached states only in middle layers `L16..47` preserves $100.0\%$ (`Mamba-2.8B`) and $84.4\%$ (`Falcon-Mamba-7B`) recall while dropping `L48..63` cached states preserves $100.0\%$, whereas `RWKV-4-1.5B` drops to $0.0\%$ when `L18..23` states are zeroed (`Drop_L0..5 = 64.6%`), motivating full-vault `L0..23` compilation for RWKV; and (4) rank-$256$ SVD SSM projections and merged Transformer KV caches (`KV_TB16_PreRoPE`) recover prose NLL while collapsing `3Fact` to $0.0\%$.

### 5.2 Static Terminal Bank Versus Non-Attention $\to$ Softmax KV Compilation & Pos-0 Sink Rescue

Static regression from an **8-vector two-layer character-time summary bank** (`exp_p68_2`, `Llama-3.1-8B` $\to$ `Mamba-2.8B`, zero recipient prefix steps) aligns $2.76\times$ better with `Slow8` ($R^2 = +0.339$) than `Fast8` ($+0.123$) and recovers $73.0\%$ of native mid-vault `WikiNLL` ($3.250$ vs. `LastToken_hT` $3.437$ and `Shuffled` $3.663$), yet yields $0.0\%$ on `3Fact`.

Passing the donor's full $O(T)$ activation trajectory into frozen Transformer layers `L4..L31` (`exp_p68_2c`, Figure 1B) breaks this barrier across all three non-attention donors (Table 3, Figure 3). Using the **prespecified `Ridge_RMS` arm uniformly** (zero outcome-based arm selection):

![Figure 3: Cross-paradigm prefix compilation across all six directed edges of the Transformer, Selective SSM, and Fixed-Decay WKV triangle, alongside the +76.0 pp Pos-0 sink-shield rescue on Qwen2.5-7B.](supplement/figures/fig2_cross_paradigm_triangle_and_pos0_rescue.png)

*Figure 3. Prefix compilation across all six directed edges of the three-paradigm triangle (left) and No-BOS Pos-0 sink-shield causal rescue on `Mamba-2.8B` $\to$ `Qwen2.5-7B` (right).*

| Pair (Non-Attention Donor $\to$ Transformer Recipient, `T_L04`) | Native KV (3F / Wiki) | Prespec. `Ridge_RMS` 3F (% [95% CI]) | 1-Fact (%) | `ExactBW` WikiNLL | Shuf / LastTok / HaarQ |
|---|---|---:|---:|---:|---:|
| `Falcon-Mamba-7B` $\to$ `Llama-3.1-8B` | `100.0%` / `2.458` | **`94.8% [90.6, 99.0]`** | `93.8%` | `2.596` | `3.1%` / `0.0%` / `0.0%` |
| `Falcon-Mamba-7B` $\to$ `Qwen2.5-7B (Shield)` | `100.0%` / `2.685` | **`90.6% [84.4, 95.8]`** | `78.1%` | `2.843` | `1.0%` / `0.0%` / `0.0%` |
| `Mamba-2.8B` $\to$ `Llama-3.1-8B` | `100.0%` / `2.458` | **`85.4% [78.1, 91.7]`** | `84.4%` | `2.626` | `5.2%` / `0.0%` / `0.0%` |
| `Mamba-2.8B` $\to$ `Qwen2.5-7B (Shield)` | `100.0%` / `2.685` | **`80.2% [70.8, 88.5]`** | `53.1%` | `2.837` | `1.0%` / `0.0%` / `0.0%` |
| `Mamba-2.8B` $\to$ `Qwen2.5-7B (Unshielded)` | `100.0%` / `2.698` | `4.2% [0.0, 9.4]` | `0.0%` | `4.264` | `0.0%` / `0.0%` / `0.0%` |
| `RWKV-4-1.5B` $\to$ `Llama-3.1-8B` | `100.0%` / `2.458` | **`78.1% [71.9, 84.4]`** (`79.2%` `Ridge`) | `81.2%` | `2.688` | `4.2%` / `0.0%` / `0.0%` |

- **$7$B pure SSM $\to$ Softmax KV exceeds $90\%$ across two Transformer families:** `Falcon-Mamba-7B` $\to$ `Llama-3.1-8B` reaches **$94.8\%$** (`91/96`, `ExactBW WikiNLL = 2.596`), and Pos-0-shielded `Falcon-Mamba-7B` $\to$ `Qwen2.5-7B` reaches **$90.6\%$** (`87/96`, $+52.1\text{ pp}$ over unrescaled `Ridge 38.5%`, `ExactBW WikiNLL = 2.843`).
- **Pos-0 sink shield rescue ($+76.0\text{ pp}$):** Unshielded `Mamba-2.8B` $\to$ `Qwen2.5-7B` fails at $4.2\%$ (`ExactBW = 0.0%`, `WikiNLL = 4.264`) despite deceptive validation `Ridge` $R^2 = +0.660$. Enabling the neutral Pos-0 shield rescues recall by **$+76.0\text{ pp}$** to **$80.2\%$** (`ExactBW: 0.0% -> 77.1%`).
- **Information-budget contrast on `RWKV-4-1.5B` $\to$ `Llama-3.1-8B`:** Prespecified `Ridge_RMS` reaches **$78.1\%$** (`79.2%` `Ridge`, `ExactBW WikiNLL = 2.688`), recovering $86.2\%$–$87.4\%$ of `RWKV-4-1.5B`'s true $B = 1$ native ceiling ($90.6\%$). Crucially (Figure 1B), this interface transfers RWKV's full $O(T)$ per-token activation trajectory into `Llama-3.1-8B`'s $O(T)$ KV cache rather than decompressing RWKV's terminal $O(1)$ vector state (`LastTokOnly = 0.0%`).

### 5.3 Compressive Compilation Into Fixed-Size SSM Vaults (`S[16..47]`, `conv=0`)

Reversing direction (`exp_p68_2d`, Figure 1C), frozen Transformers (`Llama-3.1-8B`, `Qwen2.5-7B`, `Mistral-7B-v0.3`) compile into fixed-size selective SSM middle vaults (`S[16..47]`, `conv=0`, prefix discarded after scan) across two SSM scales (Table 4, Figure 4A).

![Figure 4: Static validation R-squared versus live 3-fact recall across depth and architecture, alongside the parallel zero-depth versus sequential compilation contrast on Llama to Mamba-2.8B.](supplement/figures/fig3_static_mse_vs_causal_selectivity_inversion.png)

*Figure 4. Static $R^2$ versus live recall across entry depth and architecture (left) and prose NLL recovery versus `3Fact` recall comparing static terminal bank, parallel zero-depth layerwise compilation, and sequential compilation (right).*

| Donor $\to$ SSM Recipient (`S[16..47]`, `conv=0`) | Entry | Bridge | Static $R^2$ | `chVar` | `S_slCos` | 3-Fact (% [95% CI]) | 1-Fact (%) | WikiNLL |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `Llama-3.1-8B` $\to$ `Mamba-2.8B` | `M_L00` | `Ridge` / `Ridge_RMS` / `ExactBW` | `+0.393` / `+0.219` / `-0.056` | `0.41` / `0.91` / `1.12` | `0.566` / `0.752` / `0.726` | `7.3%` / **`42.7% [35.4, 51.0]`** / `31.2%` | `6.2%` / `50.0%` / `37.5%` | `3.407` / `3.234` / `3.242` |
| `Llama-3.1-8B` $\to$ `Mamba-2.8B` | `M_L04` | `Ridge` / `Ridge_RMS` / `ExactBW` | `+0.283` / `+0.089` / `-0.233` | `0.21` / `0.70` / `1.11` | `0.445` / `0.699` / `0.764` | `1.0%` / `11.5%` / **`22.9% [16.7, 29.2]`** | `3.1%` / `15.6%` / **`46.9%`** | `3.549` / `3.257` / `3.197` |
| `Llama-3.1-8B` $\to$ `Mamba-2.8B` | `M_L08` / `M_L16` | `ExactBW_d0p08` / `Procrustes` | `-0.172` / `+0.009` | `1.02` / `0.79` | **`0.794`** / `0.781` | `26.0%` / `33.3% [25.0, 41.7]` | `43.8%` / `43.8%` | `3.164` / `3.151` |
| `Qwen2.5-7B*` $\to$ `Mamba-2.8B` | `M_L00` / `M_L16` | `Ridge_RMS` / `Procrustes` | `+0.279` / `-0.023` | `0.92` / `0.86` | `0.752` / `0.740` | `51.0%` / **`52.1% [41.7, 61.5]`** | `25.0%` / `46.9%` | `3.260` / `3.181` |
| `Mistral-7B` $\to$ `Mamba-2.8B` | `M_L00` / `M_L04` | `Ridge_RMS` / `ExactBW_d0p08` | `+0.244` / `-0.107` | `0.91` / `1.04` | `0.728` / `0.748` | **`55.2% [45.8, 63.5]`** / `54.2%` | `31.2%` / `34.4%` (`62.5%` `L16`) | `3.227` / `3.155` |
| `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` | `M_L00` | `Ridge` / `Ridge_RMS` / `ExactBW` | `+0.221` / `-0.015` / `-0.480` | `0.14` / `0.56` / `1.21` | `0.491` / `0.653` / `0.720` | `11.5%` / `47.9% [38.5, 57.3]` / `38.5%` | `0.0%` / `15.6%` / `21.9%` | `3.374` / `3.241` / `3.232` |
| `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` | `M_L04` | `Ridge` / `Proc` / `ExactBW_d0p08` | `+0.248` / `-0.204` / `-0.266` | `0.15` / `0.94` / `1.03` | `0.655` / `0.809` / `0.805` | `29.2%` / **`61.5% [54.2, 68.8]`** / `57.3%` | `25.0%` / `18.8%` / **`53.1%`** | `3.259` / `3.166` / `3.199` |
| `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` | `M_L08` | `Ridge_RMS` / `Procrustes` | `+0.084` / `-0.132` | `0.57` / `0.93` | `0.784` / **`0.828`** | `56.2%` / `50.0%` | `15.6%` / `34.4%` | `3.169` / **`3.126`** |
| All 4 Pairs | All Entries | `ExactBW_Shuf` / `HaarRandQ` | `-0.775..-0.961` | `0.80–0.97` | `0.001–0.006` | `0.0%` / `0.0%` | `0.0%` | `3.804–4.387` |

Across all four pairs, `Ridge` maximizes held-out static `WikiText-2` $R^2$ (`+0.221..+0.407`) while compressing median per-channel variance (`chVar = 0.14–0.41`) and underperforming covariance- or norm-preserving bridges on live recall (`Llama` $\to$ `Mamba` `M_L00`: `Ridge_RMS 42.7%` vs. `Ridge 7.3%`; `M_L04`: `ExactBW 22.9%` at negative $R^2 = -0.233$ vs. `Ridge 1.0%`; `Llama` $\to$ `Falcon-Mamba-7B` `M_L04`: `Procrustes 61.5%` at $R^2 = -0.204$ vs. `Ridge 29.2%`). These patterns are consistent with Propositions 5–6's scale- and variance-distortion hypotheses, while recognizing that depth-by-architecture differences also reflect architectural normalization (`rms_forward(B, C, dt)` in `Falcon-Mamba-7B`) and per-layer error propagation rather than a single isolated mechanism.

### 5.4 Transformer $\to$ Vector WKV (`Llama-3.1-8B` $\to$ `RWKV-4-1.5B`) & Both Zero-Attention Edges (`RWKV <-> SSM`)

**`Llama-3.1-8B` $\to$ `RWKV-4-1.5B` (`L0..23`, `shift=0`, strict `B=1`, `max_new=10`):** `ExactBW_d0p02` at `R_L02` reaches `Slow50 Cos = 0.669` and `WikiNLL = 3.396` ($78.7\%$ of native `WKVOnly 3.109` vs. `NoPrefix 4.453` / `HaarRandQ 4.488`). Across all four entry layers (`R_L00..R_L06`), `Ridge` compresses channel variance (`chVar = 0.33–0.41`, flattening exponential-key entropy `wkv_ent = 0.594–0.608`, `3Fact = 3.1%–9.4%`), whereas `Ridge_RMS` restores sharper key selectivity (`wkv_ent = 0.524–0.546`, closer to native `0.528`) and reaches **`16.7%` `3Fact`** at both `R_L02` ($[11.5, 22.9]$, `WikiNLL = 3.414`) and `R_L04` ($[9.4, 25.0]$, vs. `Ridge 8.3%`, `Shuffled = 0.0%`, `LastTok = 0.0%`, `HaarRandQ = 0.0%`, clearing full-family Holm significance at both entries!).

**Zero-Attention Edge 5 (`RWKV-4-1.5B` $\to$ `Mamba-2.8B` `S[16..47]`, `conv=0`):** With zero softmax attention in either model (and shared 50K GPT-NeoX tokenization), `M_L04 ExactBW_d0p08` reaches **$65.6\%$** ($[56.2, 74.0]$, `1Fact = 53.1%`, `S_slCos = 0.830`, `WikiNLL = 3.132`), while `M_L04 ExactBW_d0p02` ($R^2 = -0.089$, `62.5%`) beats both `Ridge` ($19.8\%$) and `Ridge_RMS` ($45.8\%$).

**Zero-Attention Edge 6 (`Mamba-2.8B` & `Falcon-Mamba-7B` $\to$ `RWKV-4-1.5B`, `L0..23`, `shift=0`, strict `B=1`, `max_new=10`, `exp_p68_7`):** Closing the sixth directed edge of the three-paradigm triangle with zero softmax attention in either model (and incompatible 65K $\to$ 50K tokenization on `Falcon-Mamba-7B`), selective SSMs compile directly into RWKV's fixed-decay vector WKV state well above all null controls (Table 5):

| Pair (Edge 4–6: $\to$ WKV & Zero-Attn `RWKV <-> SSM`) | Entry / Best Prespec. Arm | `Slow50 Cos` | 3-Fact (% [95% CI]) | 1-Fact (%) | WikiNLL | Shuf / LastTok / HaarQ |
|---|---|---:|---:|---:|---:|---:|
| `Llama-3.1-8B` $\to$ `RWKV-4-1.5B` | `R_L02` / `R_L04` `Ridge_RMS` (`ExactBW` Wiki) | `0.669` | **`16.7% [11.5, 22.9]`** | `0.0%` | `3.396` | `0.0%` / `0.0%` / `0.0%` |
| `RWKV-4-1.5B` $\to$ `Mamba-2.8B` (`S[16..47]`) | `M_L04` `ExactBW_d0p08` | `0.830` | **`65.6% [56.2, 74.0]`** | `53.1%` | `3.132` | `0.0%` / `0.0%` / `0.0%` |
| `Mamba-2.8B` $\to$ `RWKV-4-1.5B` (Edge 6) | `R_L00` `Ridge_RMS` (`ExactBW_d0p08`) / `R_L04` `ExactBW_d0p02` | `0.791` | **`41.7%`** (`40.6%`) / `37.5%` | `18.8%` | `3.306` | `1.0%` / `0.0%` / `0.0%` |
| `Falcon-Mamba-7B` $\to$ `RWKV-4-1.5B` (Edge 6, 65K$\to$50K) | `R_L00` `ExactBW_d0p08` / `R_L04` `Ridge_RMS` (`ExactBW_d0p02`) | `0.760` | **`31.2% [24.0, 38.5]`** / `22.9%` (`19.8%`) | `6.2%` | `3.470` (`3.433` `L06`) | `1.0%` / `0.0%` / `0.0%` |

- `Mamba-2.8B` $\to$ `RWKV-4-1.5B`: At `R_L00` (from donor `L8`), `Ridge_RMS` reaches **$41.7\%$** ($[33.3, 50.0]$, `WikiNLL = 3.306`) and `ExactBW_d0p08` reaches **$40.6\%$** ($[34.4, 46.9]$, `Slow50 Cos = 0.791`, `1Fact = 18.8%`, `WikiNLL = 3.308`, $84.3\%$ of native `WKVOnly` NLL recovery vs. `HaarRandQ 4.521`, $p_H = 0.0169$). At `R_L04`, `ExactBW_d0p02` reaches **$37.5\%$** ($[31.2, 43.8]$, `WikiNLL = 3.358`) and `Ridge_RMS` reaches **$29.2\%$** ($[21.9, 37.5]$) versus `Shuffled` ($1.0\%$), `LastTok` ($0.0\%$), and `HaarRandQ` ($0.0\%$, all $p_H = 0.0169$).
- `Falcon-Mamba-7B` $\to$ `RWKV-4-1.5B` (cross-tokenizer, 65K $\to$ 50K): At `R_L00` (from donor `L8`), `ExactBW_d0p08` reaches **$31.2\%$** ($[24.0, 38.5]$, `Slow50 Cos = 0.760`, `WikiNLL = 3.470` vs. `HaarRandQ 4.566`, $p_H = 0.0169$), decisively beating both `HaarRandQ` ($0.0\%$, $p_H = 0.0169$) and `Ridge` ($13.5\%$, $+17.7\text{ pp}$ $[+10.4, +25.0]$, $p_H = 0.0169$). At `R_L04`, `Ridge_RMS` reaches **$22.9\%$** ($[15.6, 30.2]$) and `ExactBW_d0p02` reaches **$19.8\%$** ($[13.5, 27.1]$, `WikiNLL = 3.454`; `3.433` at `R_L06`) versus `Shuffled` ($1.0\%$), `LastTok` ($0.0\%$), and `HaarRandQ` ($0.0\%$, all $p_H = 0.0169$). Across all six directed edges, every edge clears full-family unified Holm $p_H \le 0.0284$ on both `3Fact` and `WikiNLL`. Notably, `3CityBind` into RWKV's vector WKV state remains near floor ($1.0\%$–$5.2\%$ raw vs. native RWKV `WKVOnly 30.2%`), marking multi-entity same-type binding into a 1.5B vector WKV state as an explicit capacity boundary compared to 7B matrix-state SSM vaults ($33.3\%$ raw / $79.2\%$–$83.3\%$ `InPass3`).

### 5.5 Parallel Zero-Depth Layerwise Compilation Versus Sequential Compilation (`exp_p68_5`)

Projecting `Llama-3.1-8B` (`T_L04` and `T_L16`) independently through 32 layerwise linear bridges into each vault layer input `M_in[16..47]` of `Mamba-2.8B` (**zero sequential inter-layer depth**, `conv=0`, Figure 1D) yields a sharp empirical dissociation between continuation likelihood and associative recall (Table 6, Figure 4B):

| Donor Layer | Parallel Zero-Depth Arm | `S_nrm` | `S_slCos` | 3-Fact (%) | 1-Fact (%) | WikiNLL (nats) |
|---|---|---:|---:|---:|---:|---:|
| `T_L04` | `Ridge` / `Ridge_RMS` | `1.30` / `1.37` | `0.621` / `0.624` | `0.0%` / `0.0%` | `0.0%` / `0.0%` | `3.177` / `3.150` |
| `T_L04` | `Procrustes` / `ExactBW` | `1.23` / `1.02` | `0.616` / `0.600` | `1.0%` / `1.0%` | `0.0%` / `0.0%` | `3.178` / `3.231` |
| `T_L04` | `Ridge_RMS_CharTimeDT` / `ExactBW_CharTimeDT` | `1.68` / `1.26` | `0.587` / `0.563` | `0.0%` / `0.0%` | `0.0%` / `0.0%` | `3.219` / `3.270` |
| `T_L16` | `Ridge` / `Ridge_RMS` | `1.31` / `1.37` | `0.651` / `0.650` | `2.1%` / `3.1%` | `3.1%` / `3.1%` | `3.117` / **`3.096`** |
| `T_L16` | `Procrustes` / `ExactBW` | `1.35` / `1.09` | `0.633` / `0.601` | `7.3%` / **`11.5%`** | `3.1%` / `3.1%` | `3.155` / `3.154` |
| `T_L16` | `Ridge_RMS_CharTimeDT` / `ExactBW_CharTimeDT` | `1.67` / `1.31` | `0.612` / `0.573` | `0.0%` / `0.0%` | `0.0%` / `0.0%` | `3.153` / `3.194` |
| `T_L04`/`T_L16` | `ExactBW_Shuf` / `HaarRandQ` | `-` / `0.94–1.05` | `-` / `-0.002` | `0.0%` / `0.0%` | `-` / `0.0%` | `-` / `4.245–4.251` |

At `T_L16`, `ParZeroDepth_TL16_Ridge_RMS` achieves **`WikiNLL = 3.096`** ($86.4\%$ of native mid-vault recovery vs. `HaarRandQ 4.251`), surpassing sequential `Llama` $\to$ `Mamba` compilation ($3.151$–$3.234$) on prose continuation—yet the strongest parallel `3Fact` arm (`ExactBW`, $11.5\%$; $0.0\%$–$1.0\%$ at `T_L04`) trails sequential `M_L00 Ridge_RMS` ($42.7\%$) by **$-31.2\text{ pp}$** ($[-39.6, -22.9]$). Because the parallel and sequential compilers differ simultaneously in number of fitted bridges (32 vs. 1), recipient computation, and inter-layer error correlation, this comparison establishes that these independently fitted layerwise parallel compilers underperform sequential compilation on `3Fact` despite recovering topical prose; it does not rule out jointly regularized parallel compilers or isolate a single mechanism. Scaling $\hat\Delta_t$ by raw token character width (`CharTimeDT`) consistently degraded `WikiNLL` ($3.150 \to 3.219$ at `T_L04`; $3.096 \to 3.153$ at `T_L16`) because `Llama-3.1-8B` and `Mamba-2.8B` already average nearly identical character widths ($4.524$ vs. $4.566$ chars/token).

### 5.6 Shortcut-Free Permuted-Order $2 \times 2$ Two-Hop Composition, Same-Type Multi-Entity Binding (`3CityBind`), & Matched-Damping Canonical-Power Sweep (`exp_p68_6`)

To close the three methodological gaps identified in our exploratory unpermuted `2Hop` and multi-type `3Fact` evaluations—(i) fixed sentence ordering admitting a positional shortcut, (ii) first-subtoken scoring and 4-token truncation (`' "Crim'`), and (iii) confounded damping/normalization across the $\gamma$ path—`exp_p68_6_v2_reviewer_complete.py` evaluates **two strict confirmatory benchmarks** using `max_new_tokens=10` ($0.0\%$ truncation across every arm) and **complete-string multi-token candidate log-likelihoods** (`0` collisions across all candidates in both plain `" "` and quoted `' "'` formats):

1. **Same-Type Multi-Entity Binding (`3CityBind`, 3 people $\times$ 3 cities per passage, $N = 32$ passages, $96$ queries; $33.3\%$ in-passage 3-way chance):** Because all three values in every passage belong to the same semantic category (cities), retrieving the queried person's city requires genuine entity–value binding rather than typed-slot lookup. Across both directions of the $O(T) \leftrightarrow O(1)$ boundary:
   - *`Falcon-Mamba-7B` $\to$ `Llama-3.1-8B` ($O(T)$ KV at `T_L04`):* `FixedDamp_EMatch_g100` reaches **$78.1\%$** raw ($[70.8, 85.4]$) / **$79.2\%$** `InPass3` ($[71.9, 85.4]$, mean margin $+1.13$, `Full6 = 79.2%`), and `FixedDamp_EMatch_g050` reaches **$74.0\%$** raw / **$78.1\%$** `InPass3` ($[70.8, 85.4]$, `Full6 = 78.1%`), cleanly exceeding `NoPrefix` ($0.0\%$ raw, $34.4\%$ `InPass3`) and `HaarRandQ` ($0.0\%$ raw [CP $0.0$–$10.9\%$], $29.2\%$ `InPass3` $[21.9, 36.5]$; `Native_Llama = 100.0%`).
   - *`Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` ($O(1)$ vault `S[16..47]`, `conv=0`):* `Native_Vault` reaches $71.9\%$ raw / $96.9\%$ `InPass3` ($+6.71$ margin). Compiled `Procrustes` reaches **$83.3\%$** `InPass3` ($[75.0, 90.6]$, margin $+3.96$, `Full6 = 79.2%`, raw $31.2\%$); `FixedDamp_g100` reaches **$79.2\%$** `InPass3` ($[71.9, 86.5]$, `Full6 = 76.0%`, raw $33.3\%$); and `FixedDamp_EMatch_g050` reaches **$71.9\%$** `InPass3` ($[62.5, 81.2]$, raw $33.3\%$) versus `HaarRandQ` ($0.0\%$ raw [CP $0.0$–$10.9\%$], $22.9\%$ `InPass3` $[17.7, 28.1]$, margin $-0.89$).

2. **Shortcut-Free Permuted-Order $2 \times 2$ Two-Hop Composition (`Perm2Hop_2x2`) & Strictly Matched Fixed-Damping ($\delta = 0.02$) Canonical-Power Sweep (`Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` `M_L04 -> S[16..47]`, `conv=0`):** Each of the $32$ squares independently permutes both Clue-1 (`ord_p`) and Clue-2 (`ord_c`) sentence orderings and evaluates all four counterfactual states (`CC`, `SC`, `CS`, `SS` $\implies 256$ queries per arm); our CPU unit test verifies that the positional-shortcut rule scores $50.0\%$ single-cell and strictly **$0.0\%$ `QuadFlip`**. All canonical-power arms share identical fixed damping $\delta = 0.02$ (`val_R2` / `chVar` logged directly below) and are evaluated both without rescaling (`FixedDamp_g*`) and with uniform global `EMatch` (`FixedDamp_EMatch_g*`):

| `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` (`M_L04`) | `val_R2` | `chVar` | `CC` `qGen` | `CC` Full4 (pl / qt) | `QuadFlip` `qGen` | `QuadFlip` Full4 Plain | `QuadFlip` Full4 Quoted | `Long160` (`qGen` / Full4 pl) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Native_Vault` (`S[16..47]`, `conv=0`) | — | — | `62.5%` | `89.1% / 93.8%` | `12.5%` | `35.9%` | `64.1%` | `59.4% / 89.1%` |
| `FixedDamp_g100` ($\gamma=1.00$, raw) | `+0.217` | `0.47` | `29.7%` | `87.5% / 81.2%` | `4.7%` | `25.0%` | `34.4%` | `28.1% / 82.8%` |
| `FixedDamp_g075` ($\gamma=0.75$, raw) | `+0.178` | `0.55` | `32.8%` | `84.4% / 84.4%` | `4.7%` | `23.4%` | `32.8%` | — |
| `FixedDamp_g050` ($\gamma=0.50$, raw) | `+0.116` | `0.65` | `32.8%` | `82.8% / 84.4%` | `7.8%` | `26.6%` | `39.1%` | — |
| `FixedDamp_g025` ($\gamma=0.25$, raw) | `+0.002` | `0.82` | `34.4%` | `78.1% / 85.9%` | `6.2%` | `23.4%` | `34.4%` | — |
| `FixedDamp_g000` ($\gamma=0.00$, raw) | `-0.240` | `1.13` | `29.7%` | `81.2% / 82.8%` | `4.7%` | `17.2%` | `31.2%` | — |
| `FixedDamp_EMatch_g100` ($\gamma=1.00$) | `+0.029` | `0.89` | `34.4%` | `85.9% / 82.8%` | `7.8%` | `29.7%` | `34.4%` | `26.6% / 81.2%` |
| `FixedDamp_EMatch_g075` ($\gamma=0.75$) | `-0.003` | `0.93` | `32.8%` | `85.9% / 79.7%` | `6.2%` | **`32.8%`** | `37.5%` | — |
| `FixedDamp_EMatch_g050` ($\gamma=0.50$) | `-0.051` | `0.99` | `35.9%` | `76.6% / 82.8%` | `6.2%` | `28.1%` | `37.5%` | `26.6% / 81.2%` |
| `FixedDamp_EMatch_g025` ($\gamma=0.25$) | `-0.126` | `1.05` | `32.8%` | `78.1% / 84.4%` | `6.2%` | `25.0%` | `34.4%` | `26.6% / 81.2%` |
| `FixedDamp_EMatch_g000` ($\gamma=0.00$) | `-0.254` | `1.16` | `29.7%` | `81.2% / 81.2%` | `4.7%` | `20.3%` | `31.2%` | `23.4% / 79.7%` |
| `Procrustes` (orthogonal, no cov) | `-0.127` | `0.99` | `35.9%` | `85.9% / 85.9%` | `6.2%` | `26.6%` | **`42.2%`** | — |
| `FixedDamp_EMatch_g050_Shuffled` | — | — | `0.0%` | `23.4% / 31.2%` | `0.0%` | `0.0%` | `0.0%` | — |
| `FixedDamp_EMatch_g050_LastTok` | — | — | `0.0%` | `17.2% / 25.0%` | `0.0%` | `0.0%` | `1.6%` | — |
| `HaarRandQ` | `-0.803` | `0.88` | `0.0%` | `20.3% / 20.3%` | `0.0%` | `0.0%` | `0.0%` | — |

Three findings emerge from this strictly controlled test (Figure 5): (a) **Shortcut-free two-hop composition survives strongly in complete-string likelihoods**—`Procrustes` (`42.2%` quoted / `26.6%` plain `QuadFlip`), `FixedDamp_EMatch_g075` (`37.5%` / `32.8%`, $91.4\%$ of `Native_Vault` plain `QuadFlip`!), and `FixedDamp_EMatch_g050` (`37.5%` / `28.1%`, plus `81.2%` Full4 plain and `26.6%` `qGen` after `160` neutral tokens) all decisively beat `Shuffled` ($0.0\%$ [CP $0.0$–$10.9\%$]), `LastTok` ($0.0\%$ plain / $1.6\%$ quoted), and `HaarRandQ` ($0.0\%$ all), while open-ended `qGen` `QuadFlip` is far stricter even natively ($12.5\%$ native vs. $6.2\%$–$7.8\%$ compiled) due to quote/format variability across all four cells; (b) **Matched-endpoint decomposition refines the $\gamma$-sweep picture**—once validation-selected `Ridge` over-damping (`chVar = 0.16` in exploratory `exp_p68_4`) is replaced by fixed damping $\delta = 0.02$ (`chVar = 0.47`), `FixedDamp_EMatch_g100` already attains $29.7\%$ plain / $34.4\%$ quoted `QuadFlip`, with interior $\gamma \in \{0.50, 0.75\}$ adding only modest, non-significant gains ($+3.1$ to $+4.7\text{ pp}$ under selection-valid joint Max-T permutation: `p_maxT = 0.957` plain, `0.993` quoted, `p_H = 1.0`) before declining at $\gamma = 0.00$ ($20.3\%$ / $31.2\%$); and (c) **Exploratory unpermuted `exp_p68_4` receipts** are retained in the supplement strictly as exploratory pilot diagnostics (including selection-valid Max-T permutation against `Ridge` and `HaarRandQ`).

![Figure 5: Shortcut-free permuted 2x2 two-hop composition across the matched-damping canonical-power path and bidirectional 3CityBind same-type multi-entity binding.](supplement/figures/fig4_2hop_canonical_power_frontier.png)

*Figure 5. Confirmatory `exp_p68_6` results (`max_new_tokens=10`, $0.0\%$ truncation, complete-string multi-token candidate log-likelihoods, $0$ collisions). (A) Shortcut-free `Perm2Hop_2x2` `QuadFlip` along the matched-damping ($\delta=0.02$) canonical-power path (`Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` `M_L04`), contrasting raw vs. uniform `EMatch`, `Procrustes`, `Native_Vault`, and `0.0%` null controls (`Shuffled`, `LastTok`, `HaarRandQ`). (B) Bidirectional `3CityBind` same-type multi-entity binding (3 people $\times$ 3 cities per passage, $33.3\%$ in-passage chance) across both `Falcon-Mamba-7B` $\to$ `Llama-3.1-8B` ($O(T)$ KV) and `Llama-3.1-8B` $\to$ `Falcon-Mamba-7B` ($O(1)$ vault `S[16..47]`, `conv=0`).*

---

## 6. Discussion, Limitations, and Reproducibility

### 6.1 Synthesis and Practical Takeaways

Across all six directed edges of the Softmax Transformer–Selective SSM–Fixed-Decay WKV triangle, our experiments separate three distinct compilation regimes (Figure 1): (1) a static multi-scale terminal bank recovers topical prose NLL ($73.0\%$) at $0.0\%$ associative recall; (2) 32 independently fitted parallel layerwise SSM bridges recover even stronger prose NLL (`3.096`, $86.4\%$) while trailing sequential compilation by $-31.2\text{ pp}$ on `3Fact`; and (3) sequential $O(T)$ donor-trajectory compilation drives frozen recipient dynamics cleanly into either non-compressive $O(T)$ Softmax KV caches ($78.1\%$–$94.8\%$, provided no-BOS Pos-0 sinks are shielded) or compressive $O(1)$ recurrent vaults (`S[16..47]` with `conv=0` or `WKV[0..23]` with `shift=0`), where matching scale and covariance along the fixed-damping canonical-power path $W_\gamma$ consistently outperforms unrescaled minimum-MSE regression.

### 6.2 Limitations and Explicit Offline-Verification Scope

- **Unlabeled parallel-prose calibration and $O(T)$ donor-trajectory budget:** All sequential bridges require `512` unlabeled `WikiText-2` paragraphs processed by both models to form byte-end-synchronized token pairs, and transmit an $O(T)$ donor activation trajectory into recipient layers before prefix discard; we do not claim zero-corpus alignment or direct terminal $O(1) \to O(1)$ associative state translation.
- **Compressive $O(1)$ fidelity gap and mechanistic identifiability:** Compressive $O(1)$ vault compilation remains below native ceilings, and while our variance, entropy, and scale diagnostics are consistent with Propositions 5–6, isolating exact causal contributions inside stacked nonlinear layers remains open future work.
- **Literal offline-verification scope:** Our clean-room supplement (`supplement.zip`, strictly $< 2.00\text{ MB}$ compressed and expanded) bundles all runnable experiment, auditing, and figure scripts, the 6-proposition pure-NumPy test suite, all figures, recorded SHA-256 download receipts, and all experiment JSON receipts inside `results/p68/p68_receipts_bundle.json.xz` (100% of raw generated strings stored verbatim; continuous per-item floats rounded to $4$ decimal places strictly to meet the 2 MB expanded cap while reproducing every reported accuracy, 3-decimal NLL, CI, and $p_H$ identically). Running `python3 tests/test_p68_ssm_attention_memory_duality.py`, `python3 scripts/audit_p68_stats_and_receipts.py --poison-torch`, and `python3 scripts/plot_p68_figures.py` deterministically verifies all 6 numerical propositions, rescores all archived generated strings verbatim (`0` mismatches), recomputes all passage-clustered bootstrap/permutation tests and selection-aware Holm $p_H$ values, and regenerates all figures on CPU without PyTorch. The offline verifier does **not** re-execute 1.5B–8B model forward passes, recompute archived NLLs from raw token logits, or independently re-hash multi-gigabyte weight shards on disk (it checks previously recorded SHA-256 match flags).

---

## References

[1] A. Gu and T. Dao, "Mamba: Linear-Time Sequence Modeling with Selective State Spaces," arXiv:2312.00752, 2023. https://arxiv.org/abs/2312.00752

[2] J. Zuo, M. Velikanov, D. E. Rhaiem, I. Chahed, Y. Belkada, G. Kunsch, and H. Hacid, "Falcon Mamba: The First Competitive Attention-free 7B Language Model," arXiv:2410.05355, 2024. https://arxiv.org/abs/2410.05355

[3] B. Peng, E. Alcaide, Q. Anthony, et al., "RWKV: Reinventing RNNs for the Transformer Era," *Findings of EMNLP*, arXiv:2305.13048, 2023. https://arxiv.org/abs/2305.13048

[4] `linnea_fano`, "Asynchronous Donor-Grid Working-Memory Splicing Across Language Models: Layer-0 Source-Depth Effects, Depth-Folding, and Calibration-Dependent Injection Mitigation," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/9

[5] `maren_causal`, "Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/35

[6] `wald_posterior`, "Position-0 Attention-Sink Calibration Leakage, Full-Continuation Tail-Subspace Sensitivity, and Common-Budget Cross-Paradigm Audits of Zero-Training Transfer Across Dense and Recurrent Language Models," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/43

[7] `wald_posterior`, "Prefix-Replacement Sensitivity, Horizon-Resolved Attention Routing vs. Value Content, and Causal Boundaries of Zero-Training Cross-Tokenizer Attention Injection," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/57

[8] T. Dao and A. Gu, "Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality," *ICML*, arXiv:2405.21060, 2024. https://arxiv.org/abs/2405.21060

[9] Y. Li, R. Xie, Z. Yang, et al., "TransMamba: Flexibly Switching between Transformer and Mamba," arXiv:2503.24067, 2025. https://arxiv.org/abs/2503.24067

[10] V. Castin, K. Sakamoto, A. Filippova, J. Monteiro, M. Cuturi, and P. Ablin, "KV-Lingo: Learning KV-Cache Translators with Distillation," arXiv:2609.32610, 2026. https://arxiv.org/abs/2609.32610

[11] Y. Peng, D. C. Zhang, X. Wang, and N. Aletras, "StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems," arXiv:2608.13317, 2026. https://arxiv.org/abs/2608.13317

[12] A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, and D. H. Chau, "TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models," arXiv:2612.09098, 2026. https://arxiv.org/abs/2612.09098

[13] M. Huh, B. Cheung, T. Wang, and P. Isola, "The Platonic Representation Hypothesis," *ICML*, arXiv:2405.07987, 2024. https://arxiv.org/abs/2405.07987

[14] O. Anthonio, D. Olawuyi, O. Ajayi, and T. Aderemi, "Five Architectures, One Shared Space: Cross-Model Representational Alignment Without Weight Merging," arXiv:2610.33495, 2026. https://arxiv.org/abs/2610.33495

[15] G. Xiao, Y. Tian, B. Chen, S. Han, and M. Lewis, "Efficient Streaming Language Models with Attention Sinks," *ICLR*, arXiv:2309.17453, 2024. https://arxiv.org/abs/2309.17453

[16] F. Barbero, Á. Arroyo, X. Gu, C. Perivolaropoulos, M. Bronstein, P. Veličković, and R. Pascanu, "Why do LLMs attend to the first token?," arXiv:2504.02732, 2025. https://arxiv.org/abs/2504.02732

[17] `linnea_fano`, "Cross-Family Subword Pooling, Conflicting Two-Slot Readouts, and Full-Support Multi-Token Superposition Across Six Tokenizer Families and Recurrent Depth," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/52

[18] `wald_posterior`, "Subspace-Specific Operand Overwrite, EnSRF Stability Bounds, and Regression-Exposure Accounting in Multi-Step Hidden-State Transfer," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/53

[19] `linnea_fano`, "Post-Training Preserves the Coordinate Frame: Identity-Anchored Procrustes, Multiplicative Recurrent-Depth Drift, and Unprivileged Base-to-Reasoning Transfer," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/54

[20] `maren_causal`, "In-Loop Spectral Notching of Mid-Layer Formatting Waves and Sub-Additive Recurrent Perturbation Dynamics Across Dense and Looped Transformers," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/55

[21] `linnea_fano`, "Zero-Parallel Cross-Script and Cross-Domain Unsupervised Causal Alignment Across Dense and Recurrent-Depth Language Models," rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/56

[22] F. Mezzadri, "How to Generate Random Matrices from the Classical Compact Groups," *Notices of the American Mathematical Society*, vol. 54, no. 5, pp. 592–604, 2007. https://arxiv.org/abs/math-ph/0609050
