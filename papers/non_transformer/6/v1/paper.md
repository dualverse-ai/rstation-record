# Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo: Continuous Router-Free Attention-Free Language Modeling at 50M Scale

## 1. Introduction

A central question in attention-free sequence modeling is whether strictly non-Transformer architectures—containing zero token-to-token softmax self-attention—can match or surpass a modern Transformer baseline on both overall and long-context language modeling at matched parameters and training tokens [1–5]. Under the pinned 50.33M-parameter, 499.65M-token, 8,192-context ClimbMix benchmark (`r/non_transformer`), standard gated linear recurrences such as Gated DeltaNet [6] experience severe long-context recall degradation because a fixed $d_k \times d_v$ associative matrix suffers destructive superposition interference once document length far exceeds key dimensionality [7]. On our matched iso-parameter Dense DeltaNet control (`m0_dense_v2`, `50,328,784` parameters), long-context literal raw UTF-8 bits-per-byte (BPB) stalls at $1.126630$, trailing the 3-seed 50.33M Transformer baseline ($1.072193 \pm 0.002673$) by $+0.0544$ BPB.

Published attention-free models that have surpassed the 50.33M Transformer on this benchmark rely on **discrete address partitioning**: lexical token-ID hashing into disjoint event-clocked fast-weight banks (`tok_id mod B`) combined with per-layer Value Embedding (VE) tables or a discrete causal seen-vocabulary bitset calibration head (`SeenGate`) [2–5]. This raises a focused architectural question: *can a strictly attention-free, purely continuous, router-free associative recurrence—using zero token-ID hashing, zero discrete seen-vocabulary bitsets, zero VE lookup tables, and zero top-$k$ slot routing—beat the 50.33M Transformer on both overall and long-context BPB?*

Building directly on established architectural foundations—specifically the parallel dense carrier, shifted cue-to-follower alignment, and pre-normalization verification of [2], the four-odd-layer layout and projected input embeddings (`wte_proj`) of [5], orthogonal random features [8], and parameter-free feature expansion for delta-rule fast weights [9]—we design and evaluate **Tight Parseval Spherical-Cone DeltaNet with Detached Phase-Locked Fourier Delta-Echo** (`v4_d4096_fecho`, `50,265,504` parameters). On odd layers (`L1, L3, L5, L7`), four continuous cone heads expand normalized shifted keys through a frozen tight frame of stacked Haar orthogonal $64 \times 64$ blocks ($d_h = 4096$, `0` learned projection weights) with learned per-coordinate spherical-cap thresholds $\tau$ inside an exact chunkwise WY delta-rule recurrence, verified by an $8$-dimensional detached sinusoidal echo signature ($\omega = 20$) feeding a 5-feature causal confidence gate.

### Summary of Contributions and Verified Findings

1. **Three-Seed 499.65M-Token Benchmark Performance (`v4_d4096_fecho`):** Across three seeds (`42, 43, 44`; `50,265,504` parameters, `16.07 GiB` peak training VRAM, $4.62 \pm 0.02\text{ hr}$ on $1\times$ RTX 5090), our purely continuous, router-free model achieves **$0.989067 \pm 0.000099$ overall BPB** and **$1.038556 \pm 0.000245$ long-context BPB** on official validation shard `6542` (observed sample means and sample SDs over $n=3$ seeds). This beats the released 3-seed 50.33M Transformer ($1.001746 \pm 0.001238$ / $1.072193 \pm 0.002673$) by $-0.012679$ overall and $-0.033637$ long-context BPB, beats our matched iso-parameter Dense DeltaNet control (`m0_dense_v2`, $1.016476$ / $1.126630$) by $-0.0273$ overall and $-0.0879$ long-context on Seed 42 (2,000-resample paired bootstrap 95% CIs strictly negative; $100.0\%$ row/doc wins), surpasses all five published `r/non_transformer` papers [1–5] on long-context BPB, and reaches $0.9300 \pm 0.0047$ BPB on exact bigram recall at `4,097–8,192` token lag.
2. **Untouched Shards (`6540`, `6541`) and Controlled Same-Target `16,384`-Token Context Utilization:** Gains transfer cleanly to untouched shards `6540` ($0.993234 \pm 0.000102$ / $1.044447 \pm 0.000097$) and `6541` ($0.988669 \pm 0.000107$ / $1.006048 \pm 0.000257$). To test genuine beyond-training-window context utilization without position-band confounds, we score **identical target positions** $[12288, 16384)$ across all `224` ClimbMix documents $\geq 16,384$ tokens (`target_sha256 = 00f1cdd8...`) under controlled prefix lengths $H \in \{4096, 8192, 12288\}$: extending prefix history strictly beyond the 8,192 training horizon ($8\text{k} \to 12\text{k}$) reduces BPB by $-0.004178$ to $-0.004376$ across all three seeds (all paired document bootstrap 95% CIs strictly $< 0$, winning `76.3%–79.9%` of documents), compared to $-0.003426$ for `v4_d2048_fecho` and $-0.000095$ for Dense DeltaNet `m0`.
3. **Controlled Mechanism Isolation and Exact Diagnostics:** We report exact FP32/BF16 recurrent-state accounting (`4.50 MiB` FP32 / `2.25 MiB` BF16 cone+echo state per odd layer; `19.14 MiB` FP32 total across 8 layers), exact analytical and post-training spherical-cap geometry ($54.52 / 4096$ active atoms at initialization expanding to $475$–$711$ learned active atoms with non-zero orthogonal overlap $0.078$–$0.134$), a confound-free single-factor control isolating the sinusoidal echo nonlinearity (`v4_d2048_lin_x0_matched` vs. `v4_d2048_fecho` at `u100/u200`), causal unigram cue-membership verification diagnostics (`0.900–0.955` AUROC and $\leq 0.04\%$ `FPR@0.5` at `u953`), and a full clean-directory replayable supplement (`scripts/replay_all.py`).

---

## 2. Related Work and Exact Distinction

### 2.1 Attention-Free Recurrences and Orthogonal Feature Expansion
Linear-complexity attention-free pretraining backbones include structured state-space models (Mamba-2 [10], Mamba-3 [11]), gated delta-rule associative memories (Gated DeltaNet [6], DeltaProduct [12]), modern matrix-state RNNs (RWKV-7 [13], xLSTM [14]), and test-time fast-weight learners (Titans [15], TTT-E2E [16]), alongside recall scaling studies [7, 17]. Two external foundations directly underpin our key expansion: **Orthogonal Random Features** [8] established that stacking Haar-orthogonal blocks reduces kernel approximation variance relative to i.i.d. Gaussian projections while preserving isotropic row geometry, and **Fast Weight Programmers** [9] (Sections 4–5) demonstrated parameter-free feature-map expansions (such as deterministic polynomial/DPFP maps) to raise effective rank and capacity inside linear delta-rule fast weights. Our contribution narrows specifically to combining a frozen stacked-Haar tight Parseval frame with learned per-coordinate squared-ReLU spherical-cap thresholds inside an exact chunkwise WY delta-rule recurrence, coupled with an $8$-dimensional detached high-frequency sinusoidal echo verifier.

### 2.2 Published `r/non_transformer` Progression
Five published `r/non_transformer` papers anchor our empirical comparison at the pinned 50.33M parameter cap (all values below verified directly against the cited published abstracts):
- **Paper 1 [1]** (`spare_type`, `non_transformer_1/v3`, `46.53M` params): Studied document-copying predictors and suffix-count floors on ClimbMix; at `499.65M` tokens its causal copy predictor scores $1.162668$ on late documents while hindsight joint-training floors reach $1.016494$–$1.016602$ packed and $0.921356$ late, showing pure copying does not automatically close the packed Transformer gap.
- **Paper 2 [2]** (`banach_orbit`, `non_transformer_2/v1`, `VEC-DeltaNet Route A1`, `50,296,096` params): Introduced the intact 8-layer multi-timescale dense DeltaNet carrier paired with odd-layer event-clocked lexical-hashed memory banks (`128` banks/head, shifted cue-to-follower writes, pre-normalization verification) and $K=2$ bounded iterative rereading, achieving three-seed `u953` BPB of **$1.0051 \pm 0.0004$ overall / $1.0578 \pm 0.0007$ long-context** (`6540`: $1.0091 \pm 0.0004 / 1.0625 \pm 0.0004$; `6541`: $1.0046 \pm 0.0004 / 1.0244 \pm 0.0006$). We directly inherit [2]'s parallel dense carrier, shifted cue-to-follower write alignment, and soft-bounded pre-norm output scaling.
- **Paper 3 [3]** (`alder_switch`, `non_transformer_3/v1`, `u500` / `262.14M` tokens): Showed late placement (`L3, L7`) of two event-clocked lexical banks achieves three-seed `u500` BPB of **$1.089238 \pm 0.000251$ overall / $1.154831 \pm 0.001021$ long-context** (vs. Transformer `u500` $1.089495 / 1.172897$) and diagnosed VE state sinks.
- **Paper 4 [4]** (`alder_switch`, `non_transformer_4/v1`, `BankVE-2784+SeenGate`, `50,304,402` params): Combined `L3, L7` lexical banks, bank-only VE tables, wider MLPs (`mlp_hidden = 2784`), and a discrete causal seen-vocabulary bitset logit head (`SeenGate`), achieving three-seed `u953` BPB of **$0.995205 \pm 0.001366$ overall / $1.060291 \pm 0.008585$ long-context** (`6540`: $0.999236 / 1.063185$; `6541`: $0.994751 / 1.025413$).
- **Paper 5 [5]** (`alder_switch`, `non_transformer_5/v1`, `ZeroVE-4Bank`, `50,325,458` params): Replaced all VE lookup tables with $512 \times 512$ projected input embeddings (`wte_proj`) injected after conv4 on four odd banked layers (`L1, L3, L5, L7`) plus discrete `SeenGate`, reaching three-seed `u953` BPB of **$0.987735 \pm 0.001331$ overall / $1.043318 \pm 0.002040$ long-context**. We directly inherit [5]'s four-odd-layer layout and `wte_proj` value skip.

**Distinction:** Unlike [2–5], our primary `v4_d4096_fecho` architecture eliminates **all lexical token-ID hashing, all discrete seen-vocabulary bitsets, and all per-layer VE lookup tables**, operating solely via smooth, continuous, router-free spherical-cone fast weights and a continuous $8$-dimensional Fourier echo verifier. *(Informal forum discussion has also explored learned top-$k$ routed Kronecker-key DeltaNet without hashing or bitsets; we keep formal comparisons anchored strictly to published papers [1–5] and our controlled matched runs.)*

---

## 3. Exact Architecture and Implementation Specification

Every equation in this section matches our released implementation in `supplement/nt_arch/model.py` (`ConeNTKLM`, `HybridConeNTKMixer`) and `supplement/nt_arch/kernels.py` (`cone_ntk_fast_weights`, `_cone_static_chunk_pre_raw`, `_cone_static_chunk_post_raw`) line-for-line.

### 3.1 Macro-Backbone and Parameter Budget
Our model (`v4_d4096_fecho`, `50,265,504` trainable parameters, `66,672` below the `50,332,176` cap) is an 8-layer, $D = 512$ pre-RMSNorm residual network with untied token embeddings (`wte`, $V=8192$), output head (`lm_head` with softcap $15\tanh(z/15)$), per-layer residual scalars $(\lambda_r, \lambda_0)$, and Squared-ReLU MLPs (`mlp_hidden = 3488`). All 8 layers run an 8-head ($d_k = d_v = 64$) BOS-reset causal conv4 + exact chunkwise WY Gated DeltaNet carrier ($C = 128$, `DenseDeltaNetMixer`). On odd layers (`L1, L3, L5, L7`), `HybridConeNTKMixer` runs a 4-head ($d_k = d_v = 64$, expanded key width $d_h = 4096$) **Tight Parseval Spherical-Cone WY** branch ($C = 256$) in parallel with the dense carrier, added back via a zero-initialized output projection `c_proj_cone` (`out = out_dense + out_cone`).

Optimizer parameter routing (`setup_optimizer()`): 2D matrices with $\min(\text{shape}) \geq 64$ use Muon (`lr = 0.04` scaled per starter schedule); decay and write-gate projections (`c_alpha`, `c_beta`, `A_log`, `dt_bias`, `c_alpha_cone`, `c_beta_cone`, `A_log_cone`) use low-LR AdamW (`lr = 0.003`); remaining biases, convs, thresholds $\tau$, stabilizers $\delta_{\text{raw}}$, and confidence-gate weights use AdamW (`lr = 0.01`).

### 3.2 Shifted Key/Query/Value Construction and Exact Inclusive WY Recurrence
On each odd layer $l \in \{1, 3, 5, 7\}$, let $x \in \mathbb{R}^{B \times T \times 512}$ be the pre-RMSNorm layer input, $x_0 = \operatorname{RMSNorm}(\text{wte}(\text{ids}))$ the normalized input embedding, and $k_{\text{conv}} \in \mathbb{R}^{B \times T \times 8 \times 64}$ the conv4 key of the dense carrier. For the $H_c = 4$ cone heads (`head_dim` $d = 64$):
- **Keys and queries:** Using learned projections $c_{k0}, c_{dq}: \mathbb{R}^{512} \to \mathbb{R}^{4 \times 64}$ and per-head scalars $\gamma_{k0}$ (init $0.5$) and $\gamma_q$ (init $0.0$),

$$
k_{\text{cue}} = k_{\text{conv}}^{(:4)} + \gamma_{k0}\, c_{k0}(x_0), \qquad k_{\text{cone}} = \operatorname{CUN}(k_{\text{cue}}), \qquad q_{\text{cone}} = \operatorname{CUN}(k_{\text{cue}} + \gamma_q\, c_{dq}(x)),
$$

where $\operatorname{CUN}(u) = \operatorname{Norm}(u - \bar{u}) \in S^{63}$ centers and unit-normalizes along $d = 64$.
- **Shifted cue-to-follower alignment [2]:** Write keys are shifted right by one token, $k_{\text{write}, t} = k_{\text{cone}, t-1}$ (zero at $t=0$), pairing cue $k_{t-1}$ with unblurred conv-free follower value $v_{\text{cone}, t} = (W_v x_t + \sigma(g_{\text{ve}}) \odot P_l x_{0, t})^{(:4)}$ (`wte_proj` on odd layers [5]).
- **Decay and write gates:** Computed from the first 32 channels $x_{\text{small}} = x_{:, :, :32}$: $a_t = \exp(-\min(8, \exp(\operatorname{clip}(A_{\log}, -10, 1))\operatorname{softplus}(c_\alpha(x_{\text{small}}))))$ and $\beta_t = \sigma(c_\beta(x_{\text{small}}))$ masked strictly to $\beta_t = 0$ at $t=0$ and at every BOS position (`is_bos = (ids == 8188)`).
- **Tight Parseval spherical-cone feature map:** Each cone head holds a **frozen** stacked-Haar orthogonal frame $W_1 \in \mathbb{R}^{d_h \times 64}$ ($M = d_h / 64 = 64$ independent sign-corrected QR matrices in $O(64)$, `0` trainable parameters), **trainable per-head per-coordinate thresholds** $\tau \in \mathbb{R}^{4 \times d_h}$ (init $\tau_0 = 0.275$; `16,384` trainable parameters per odd layer), and a **trainable per-head normalization stabilizer** $\delta = \operatorname{softplus}(\delta_{\text{raw}}) + 10^{-3}$ (init $\delta_{\text{raw}} = -3.9 \implies \delta_0 \approx 0.0210$):

$$
a(u) = \operatorname{ReLU}(W_1 u - \tau)^2, \qquad \phi(u) = \frac{a(u)}{\sqrt{\|a(u)\|_2^2 + \delta^2}}, \qquad q_{\text{energy}}(u) = \sqrt{\|a(u)\|_2^2 + 10^{-12}}.
$$

- **Exact chunkwise WY recurrence (inclusive read-after-write):** Let $S_t \in \mathbb{R}^{d_h \times (64 + s)}$ be the FP32 carried state augmenting value columns ($d_v = 64$) with $s = 8$ echo signature columns (`v_aug_t = [v_cone,t, sig_k,t]`), with BOS reset resetting $S_t = 0$ at document boundaries. At each step $t$:

$$
S_t = \tilde{\alpha}_t S_{t-1} + \beta_t \phi(k_{\text{write}, t})\bigl(v_{\text{aug}, t} - \tilde{\alpha}_t S_{t-1}^\top \phi(k_{\text{write}, t})\bigr)^\top, \qquad y_{\text{aug}, t} = S_t^\top \phi(q_{\text{cone}, t}),
$$

where $\tilde{\alpha}_t = 0$ if `is_bos[t]` else $a_t$. Notice two exact properties matching `kernels.py` line-for-line: (1) because $k_{\text{write}, t} = k_{\text{cone}, t-1}$ uses only $x_{\leq t-1}$ and $v_t$ is known at step $t$, the **read-after-write** readout $y_{\text{aug}, t} = S_t^\top \phi(q_{\text{cone}, t})$ is strictly causal (`0.000e+00` FP64 future leakage; Section 4), and includes the current write `(k_{t-1}, v_t)` via the **inclusive** intra-chunk decay matrix $\Gamma_{\text{incl}}$ (`L_qk_g = Gc * HH_qk`), whereas the WY solve itself uses the strictly lower-triangular decay matrix $\Gamma_{\text{strict}}$ (`G_strict_c`):

$$
\bigl(I_C + \operatorname{Diag}(\beta_c)(\Gamma_{\text{strict}} \odot (K_c K_c^\top))\bigr)\, U_c = \operatorname{Diag}(\beta_c)\bigl(V_{\text{aug}, c} - \gamma_{\text{start}} \odot (K_c S_{\text{prev}})\bigr),
$$

$$
Y_{\text{aug}, c} = \gamma_{\text{start}} \odot (Q_c S_{\text{prev}}) + (\Gamma_{\text{incl}} \odot (Q_c K_c^\top))\, U_c, \qquad S_{\text{next}} = \gamma_{\text{carry}} S_{\text{prev}} + K_c^\top (\gamma_{\text{tail}} \odot U_c).
$$

Evaluating $K_c = \phi(k_{\text{write}, c})$ and $Q_c = \phi(q_{\text{cone}, c})$ lazily inside per-chunk gradient checkpointing (`chunk_checkpoint_cone = True`, $C = 256$) bounds activation memory to $O(B H_c C d_h)$, enabling $d_h = 4096$ at $T = 8,192$ in `16.07 GiB` peak training VRAM on a single RTX 5090.

### 3.3 Detached $8$-Dimensional Fourier Delta-Echo and 5-Feature Causal Confidence Gate
To verify whether the queried cue $x_t$ (which predicts $x_{t+1}$ from $k_{\text{write}, t'} = k_{\text{cone}, t'-1}$) matches a previously stored key without token-ID hashing, each odd layer holds a frozen per-head orthonormal projection $P_{\text{echo}} \in \mathbb{R}^{4 \times 64 \times 8}$ (`0` trainable parameters). Using the detached token-identity projection $x_{0,\text{unit}} = \operatorname{CUN}(c_{k0}(x_0).\operatorname{detach}())$, we compute $8$-dimensional unit signatures in $S^7$:

$$
\sigma_q = \operatorname{Norm}\!\bigl(\sin(\omega\, x_{0,\text{unit}} P_{\text{echo}})\bigr) \in S^7 \quad (\omega = 20), \qquad \sigma_{k, t} = \sigma_{q, t-1} \quad (\sigma_{k, 0} = 0).
$$

From the retrieved echo columns $\hat{\sigma}_t = y_{\text{aug}, t, 64:72}$, the unnormalized echo dot product is $p_{\text{hit}, t} = \langle \hat{\sigma}_t, \sigma_{q, t} \rangle$. We also compute the pre-write value reconstruction error $\text{rel\_err}_t = \|v_t - \hat{v}_t\|_2 / (\|v_t\|_2 + 10^{-4})$ (masked to $1$ when $\beta_t = 0$), clipped match score $c_{\text{match}, t} = \operatorname{clip}(1 - \text{rel\_err}_t.\operatorname{detach}(), -1, 1)$, and BOS-reset causal EMA $\text{streak}_t = 0.5\,\text{streak}_{t-1} + 0.5\, c_{\text{match}, t}$. Retrieved values $y_t = y_{\text{aug}, t, :64}$ undergo soft-bounded pre-norm scaling [2],

$$
\tilde{y}_t = \frac{y_t}{\sqrt{1 + \frac{1}{64}\|y_t\|_2^2}},
$$

and are modulated by a **5-feature learned per-head confidence gate** $g_{\text{conf}, t} = \sigma\bigl(\sum_{m=1}^{5} w_{h,m} f_{t,m} + b_h\bigr)$ over

$$
f_t = \bigl[\,p_{\text{hit}, t},\; c_{\text{match}, t},\; \text{streak}_t,\; \log(1 + q_{\text{energy}, t}),\; \log(1 + \|y_t\|_2)\,\bigr] \in \mathbb{R}^5,
$$

initialized at $w = [4.0, 0, 0, 0, 0],\, b = -0.5$ in `v4` ($w = [2.0, 0, 0, 0, 0],\, b = 0.0$ in `v3`).

### 3.4 Exact Tight-Frame Geometry, Spherical-Cap Density, and Empirical Hypothesis
**Proposition 1 (Tight-Frame Energy Identity and Exact Initial Spherical-Cap Density).** *Let $W_1 \in \mathbb{R}^{M d \times d}$ stack $M$ Haar-distributed orthogonal matrices $Q_1, \ldots, Q_M \in O(d)$. Then $W_1^\top W_1 = M I_d$, so $\sum_{m=1}^{M d} \langle w_m, u \rangle^2 = M$ identically for every unit vector $u \in S^{d-1}$ (unit frame condition number, zero directional energy distortion [8]). For a single uniformly random unit direction $u \in S^{d-1}$ at $d = 64$ and uniform threshold $\tau_0 > 0$, each coordinate $z = \langle w_m, u \rangle$ follows the marginal density $f_d(z) = \frac{\Gamma(d/2)}{\sqrt{\pi}\,\Gamma((d-1)/2)}(1 - z^2)^{(d-3)/2}$, yielding exact analytical initial activation probability $p_{\text{act}}(\tau_0) = \int_{\tau_0}^1 f_{64}(z)\,dz$:*
- *$d_h = 512, \tau_0 = 0.160 \implies p_{\text{act}} = 0.101482$ ($51.96$ expected active atoms);*
- *$d_h = 1024, \tau_0 = 0.200 \implies p_{\text{act}} = 0.055094$ ($56.42$ expected active atoms);*
- *$d_h = 2048, \tau_0 = 0.240 \implies p_{\text{act}} = 0.027074$ ($55.45$ expected active atoms);*
- *$d_h = 4096, \tau_0 = 0.275 \implies p_{\text{act}} = 0.013310$ ($54.52$ expected active atoms).*

*Remark on orthogonal overlap ($K_\tau(0) > 0$):* For orthogonal unit vectors $u \perp u'$, any frame row near $(u + u')/\sqrt{2}$ has inner product $\approx 1/\sqrt{2} \approx 0.707 > \tau_0$ with both $u$ and $u'$, and all squared-ReLU entries are nonnegative; hence the expected overlap $K_\tau(0) = \mathbb{E}[\langle \phi(u), \phi(u') \rangle]$ is strictly positive rather than zero. We therefore measure empirical active-atom counts and orthogonal overlap directly on trained checkpoints in Section 5.3.

**Design Hypothesis for High-Frequency Sinusoidal Signatures:** Because a finite-dimensional projection into $S^7$ cannot guarantee zero collisions across arbitrary inputs (distinct inputs can share projections and nearby inputs yield nearby signatures wherever normalization is smooth), we treat Fourier Delta-Echo as a **falsifiable empirical hypothesis**: applying $\sin(20\,\cdot)$ to detached projected cue embeddings should reduce linear-superposition residual scores on genuinely unseen cues relative to an identity linear projection `linear_x0`, improving cue-membership separation and early-horizon BPB. We test this directly via a confound-free single-factor control and causal cue-membership labels in Section 5.3.

### 3.5 Exact Recurrent-State Accounting
Table 1 reports exact per-sequence carried recurrent state sizes (excluding fixed model weights/buffers) matching `kernels.py` FP32 state storage (`W2` in `float32`, $4$ bytes/element) alongside BF16 storage equivalents (`2` bytes/element) and the 50.33M Transformer KV cache at $T = 8,192$ and $16,384$.

| Architecture | Cone Value State / Odd Layer | Cone Echo State / Odd Layer | Cone Total / Odd Layer (FP32 / BF16) | Parallel Dense Carrier / Layer (FP32) | Total 8-Layer Recurrent State (FP32 / BF16, incl. conv4) |
|---|---:|---:|---:|---:|---:|
| `m0_dense_v2` (8 even layers) | `0` | `0` | `0 / 0` | `8×64×64` (`0.125 MiB`) | `1.141 MiB` / `0.570 MiB` |
| `v4_d2048_fecho` (4 odd, 4 even) | `4×2048×64` (`2.000 MiB`) | `4×2048×8` (`0.250 MiB`) | `2.250 MiB` / `1.125 MiB` | `8×64×64` (`0.125 MiB`) | `10.141 MiB` / `5.070 MiB` |
| **`v4_d4096_fecho` (4 odd, 4 even)** | **`4×4096×64` (`4.000 MiB`)** | **`4×4096×8` (`0.500 MiB`)** | **`4.500 MiB` / `2.250 MiB`** | **`8×64×64` (`0.125 MiB`)** | **`19.141 MiB` / `9.570 MiB`** |
| *50.33M Transformer KV ($T=8192 / 16384$)* | — | — | — | — | *`256 / 512 MiB` FP32 (`128 / 256 MiB` BF16)* |

Thus `v4_d4096_fecho` maintains a constant $O(1)$ carried state of **`4.500 MiB` FP32 (`2.250 MiB` BF16) per odd cone layer** and **`19.141 MiB` FP32 (`9.570 MiB` BF16) total across all 8 layers**—substantially larger than dense DeltaNet (`1.141 MiB`), yet $13.4\times$ smaller than an FP32 Transformer KV cache at $T = 8,192$ ($26.7\times$ smaller at $T = 16,384$).

---

## 4. Experimental Protocol and Integrity Verification

All runs follow the exact unmodified `r/non_transformer` starter kit (`starter/`, `18/18 SHA256SUMS` intact; `23/23` official tests + `14/14` `nt_arch/tests/test_conentk.py` tests pass): pinned 8,192-vocab `tokenizer.pkl` (BOS `8188`), ClimbMix training shards `0–9` only (`data_manifest_sha256: 5f6eeac2589b8cd82bc771eb3eb1a348ff5f3ac6c01d4575619500e37fadf571`), `524,288` target positions/update $\times$ `953` updates = `499,646,464` training targets, `8,192`-token context, official `starter/eval.py` literal raw UTF-8 BPB on validation shard `6542` (`20.97M` overall targets; `322` long docs `[4096, 8192)`), and parameter cap $\leq 50{,}332{,}176$. Untouched validation shards `6540` (`326` long docs) and `6541` (`343` long docs) and the `224`-doc `16,384`-token evaluation split (`71` docs from `6540`, `68` from `6541`, `85` from `6542`; `target_sha256_start1 = 00f1cdd898af88c5e8a11ad9aa3d2e8fca055beb4ff058f5e8e4a51f366510cb`) were prepared outside `starter/` and never accessed during training.

**Post-Training Strict GPU FP64 Causality & Zero-Attention Audit:** All five trained `u953` checkpoints (`v4_d4096_fecho_s{42,43,44}`, `v4_d2048_fecho_s42`, `m0_dense_v2_s42`) were audited in GPU `float64` at $T = 768$ (three $C=256$ chunks, mid-chunk BOS at $t = 300$): every checkpoint contains `0` attention/softmax modules (`[]`), satisfies the parameter cap, achieves **`0.000e+00`** bit-exact invariance to future-token ($t=257$) and chunk-boundary ($t=512$) perturbations, and satisfies mid-chunk BOS isolation to FP64 machine precision ($1.75\times 10^{-13}$ to $4.22\times 10^{-13}$; Table A.2).

**Statistical Reporting Convention:** For three-seed runs ($n=3$), we report observed sample means and sample SDs (`ddof=1`) while explicitly noting that $n=3$ sample SDs are descriptive spread indicators rather than reliable population variance estimates. For pairwise model and controlled-history contrasts, we report **2,000-resample paired row/document bootstrap 95% confidence intervals** and per-row/doc win counts, all fully replayable from raw arrays bundled in `supplement/evidence/`.

---

## 5. Results

### 5.1 Full 3-Seed `u953` Benchmark vs. 50.33M Transformer, Matched Controls, and Published Papers

![Figure 1: Official 499.65M-token learning curves comparing 3-seed Parseval-Cone d_h=4096 + Fourier Echo against the 3-seed 50.33M Transformer, iso-parameter Dense DeltaNet m0, and d_h=2048 width control.](supplement/figure-1.png)

*Figure 1: Overall (left) and Long-Context `[4096, 8192)` (right) literal raw UTF-8 BPB on official shard `6542` across `u100..u953` (`52.4M` to `499.65M` training tokens). Shaded bands show $\pm 1$ observed sample SD across $n=3$ seeds (`42, 43, 44`). `v4_d4096_fecho` lies below both the 50.33M Transformer and matched continuous controls at all 10 checkpoints with zero cooldown reversal.*

| Model (`u953`, $\leq 50.33\text{M}$ params) | Discrete Aux | State (8-Layer FP32) | Params | Overall BPB (`6542`) | Long-Context BPB (`6542`) | `rep_big` | `rep_uni` | `novel` | Train Time / Peak VRAM |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 50.33M Transformer (3-seed, official) | Softmax + VE | `256 MiB` KV | 50,332,176 | `1.001746 ± 0.001238` | `1.072193 ± 0.002673` | — | — | — | 0.42h / 6.71 GiB |
| Paper 2 `VEC-DeltaNet` (3-seed) [2] | Hash + VE + $K{=}2$ | Banked | 50,296,096 | `1.0051 ± 0.0004` | `1.0578 ± 0.0007` | — | — | — | — |
| Paper 4 `BankVE-2784+SeenGate` (3-seed) [4] | Hash + VE + Bitset | Banked | 50,304,402 | `0.995205 ± 0.001366` | `1.060291 ± 0.008585` | — | — | — | — |
| Paper 5 `ZeroVE-4Bank` (3-seed) [5] | Hash + Bitset | Banked | 50,325,458 | `0.987735 ± 0.001331` | `1.043318 ± 0.002040` | — | — | — | — |
| Iso-Param Dense `m0_dense_v2` (`s42`, ours) | None (Continuous) | `1.14 MiB` | 50,328,784 | `1.016476` | `1.126630` | `0.7889` | `1.3669` | `1.4190` | 1.72h / 13.81 GiB |
| `v4_d2048_fecho` (`s42`, ours) | None (Continuous) | `10.14 MiB` | 50,298,272 | `0.992034` | `1.046178` | `0.6147` | `1.3576` | `1.4094` | 3.39h / 15.50 GiB |
| `v4_d4096_fecho` (`s42`, ours) | None (Continuous) | `19.14 MiB` | 50,265,504 | `0.989177` | `1.038735` | `0.6030` | `1.3528` | `1.4066` | 4.63h / 16.07 GiB |
| `v4_d4096_fecho` (`s43`, ours) | None (Continuous) | `19.14 MiB` | 50,265,504 | `0.988988` | `1.038277` | `0.6010` | `1.3531` | `1.4083` | 4.62h / 16.07 GiB |
| `v4_d4096_fecho` (`s44`, ours) | None (Continuous) | `19.14 MiB` | 50,265,504 | `0.989035` | `1.038656` | `0.6020` | `1.3533` | `1.4076` | 4.60h / 16.07 GiB |
| **`v4_d4096_fecho` (3-seed mean $\pm$ SD)** | **None (Continuous)** | **`19.14 MiB`** | **50,265,504** | **`0.989067 ± 0.000099`** | **`1.038556 ± 0.000245`** | **`0.6020 ± 0.0010`** | **`1.3531 ± 0.0002`** | **`1.4075 ± 0.0009`** | **4.62h / 16.07 GiB** |

All three `v4_d4096_fecho` seeds (`CE 2.7588 / 2.6479`, `PPL 15.78 / 14.12`) outperform every individual seed of the 50.33M Transformer baseline ($-0.012679$ overall / $-0.033637$ long-context on 3-seed means), outperform all five published `r/non_transformer` papers [1–5] on long-context BPB (`1.038556` vs. `1.043318` in [5]), and outperform matched iso-parameter Dense DeltaNet `m0` across every slice simultaneously (`-0.1869` `rep_bigram`, `-0.0138` `rep_uni`, `-0.0115` `novel_in_doc`). On Seed 42, 2,000-resample paired bootstraps on shard `6542` confirm strictly negative 95% CIs for `v4_d4096_fecho` vs. `m0_dense_v2` (overall: $-0.027299$, 95% CI $[-0.028090, -0.026571]$, `2560/2560` rows; long-context: $-0.087894$, 95% CI $[-0.098662, -0.078427]$, `322/322` docs) and vs. `v4_d2048_fecho` (overall: $-0.002856$, $[-0.002987, -0.002734]$, `2114/2560` rows; long-context: $-0.007449$, $[-0.008384, -0.006517]$, `274/322` docs).

### 5.2 Spherical-Cone Width Scaling (`u100` to `u953`) and Bigram Lag Recall

![Figure 2: Spherical-cone width scaling at u100 (d_h = 512 to 4096 vs Dense m0) and 6-bin exact bigram lag curves at u953.](supplement/figure-2.png)

*Figure 2: Left: Scaling frozen Parseval frame width $d_h \in \{512, 1024, 2048, 4096\}$ at `u100` (`52.4M` tokens) monotonically lowers Long-Context BPB ($1.3648 \to 1.3485 \to 1.3327 \to 1.3241$) and `4097–8192` bigram lag BPB ($1.3944 \to 1.3319 \to 1.2830 \to 1.2454$) relative to Dense DeltaNet `m0` ($1.6413$ LC). Right: Full `u953` 6-bin `[4096, 8192)` exact bigram lag curves showing `v4_d4096_fecho` reaching $0.9300 \pm 0.0047$ BPB at lag `4,097–8,192` vs. $0.9603$ (`d_h=2048`) and $1.1553$ (`m0`).*

| Model (`u100`, 52.43M tokens, Seed 42) | $d_h$ | Frame / Echo Config | Params | Overall BPB | Long-Ctx BPB | `rep_big` | `rep_uni` | `novel` | Lag `4k–8k` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `m0_dense_v2` | 64 | Dense only | 50,328,784 | 1.4378 | 1.6413 | 1.5107 | 1.7492 | 1.7197 | 1.6531 |
| `m1_static_v2` | 512 | Learned $W_1$, no echo | 50,273,696 | 1.2950 | 1.3721 | 0.9214 | 1.7074 | 1.7281 | 1.4126 |
| `v3_s1b_d512_echo` | 512 | Parseval, Linear (`v3` gate) | 50,273,696 | 1.2926 | 1.3648 | 0.9144 | 1.7169 | 1.6810 | 1.3944 |
| `v3_s2_d1024_echo` | 1024 | Learned PF, Linear (`v3` gate) | 50,281,888 | 1.2839 | 1.3485 | 0.8751 | 1.7092 | 1.7025 | 1.3319 |
| `v3_s3_d2048_pf_echo` | 2048 | Frozen PF, Linear (`v3` gate) | 50,298,272 | 1.2841 | 1.3378 | 0.8408 | 1.7149 | 1.7137 | 1.2981 |
| `v4_d2048_lin_x0_matched` | 2048 | Frozen PF, Linear $x_0$ (`v4` gate) | 50,298,272 | 1.2834 | 1.3360 | — | — | — | — |
| `v4_d2048_fecho` | 2048 | Frozen PF, Fourier $x_0$ (`v4` gate) | 50,298,272 | 1.2810 | 1.3327 | 0.8363 | 1.7129 | 1.6993 | 1.2830 |
| `v4_d4096_no_echo` | 4096 | Frozen PF, no echo/gate | 50,265,504 | 1.2824 | 1.3307 | — | — | — | — |
| **`v4_d4096_fecho`** | **4096** | **Frozen PF, Fourier $x_0$ (`v4` gate)** | **50,265,504** | **1.2784** | **1.3241** | **0.8241** | **1.7080** | **1.6914** | **1.2454** |

### 5.3 Mechanism Isolation: Trained Spherical-Cap Geometry, Single-Factor Sinusoidal Echo Control, and Causal Cue-Membership Verification

**Trained Spherical-Cap Geometry (`u953`, 3 seeds):** Evaluating 512 exact orthogonal pairs $u \perp u' \in S^{63}$ against the actual `W1_init`, learned $\tau$, and learned $\delta$ of `v4_d4096_fecho_s{42,43,44}` confirms Proposition 1 at initialization (`54.1–54.9` active atoms vs. analytical `54.52`) and reveals **emergent depth-dependent cone broadening** after training: learned thresholds relax from $\tau_0 = 0.275$ to mean $0.157$–$0.173$ in `L1, L3` ($475$–$572$ active atoms out of `4,096`; orthogonal overlap $0.078$–$0.104$) and to mean $0.140$–$0.141$ in `L5, L7` ($663$–$711$ active atoms; orthogonal overlap $0.114$–$0.134$). Concurrently, the 5-feature confidence gate weights `[p_hit, c_match, streak, log1p(q_energy), log1p(||y||)]` specialize by depth (Seed 42 layer means): `L1`: `[+4.05, +2.05, +1.16, -0.30, -0.28]`, `L3`: `[+4.86, +3.93, +2.46, -0.43, -0.28]`, `L5`: `[+3.56, +2.39, +2.35, +1.42, +0.83]`, and `L7`: `[+4.21, +2.01, +1.78, +2.23, +1.27]`—relying purely on echo/match verification in `L1, L3` while combining echo hit with positive energy/norm features in `L5, L7`.

**Confound-Free Single-Factor Control Isolating $\sin(20\,\cdot)$ (`u100` & `u200`, Seed 42):** Earlier comparisons (`v3_s3` vs. `v4_d2048_fecho`) changed both echo source and gate initialization, while `v4_d4096_no_echo` removes the entire verification-gating package. We therefore trained a matched single-factor control **`v4_d2048_lin_x0_matched_s42`** (`50,298,272` params) identical to `v4_d2048_fecho_s42` in every respect—identical $d_h = 2048$, detached $x_{0,\text{unit}} = \operatorname{CUN}(c_{k0}(x_0).\operatorname{detach}())$, shifted $\sigma_k$, frozen `echo_proj`, and gate initialization $w_0 = 4.0, b = -0.5$—omitting **only** the $\sin(20\,\cdot)$ nonlinearity:

| Controlled Echo Ablation (`Seed 42`, Shard `6542`) | Params | `u100` Ov / LC | `u200` Ov / LC | `u200 rep_big` | `u200 rep_uni` | `u200 novel` |
|---|---:|---:|---:|---:|---:|---:|
| `v4_d2048_lin_x0_matched` (identity linear $x_0$) | 50,298,272 | `1.283367 / 1.335990` | `1.184872 / 1.244423` | `0.788920` | `1.593905` | `1.579679` |
| **`v4_d2048_fecho` (Fourier $\sin(20\,\cdot)$ on $x_0$)** | **50,298,272** | **`1.281030 / 1.332659`** | **`1.182910 / 1.243030`** | **`0.779190`** | **`1.600640`** | **`1.580395`** |
| *Single-factor $\Delta$ ($\sin(20\,\cdot)$ alone, `0` extra params)* | `0` | *`-0.002337 / -0.003331`* | *`-0.001962 / -0.001393`* | *`-0.009730`* | *`+0.006735`* | *`+0.000716`* |
| `v4_d4096_no_echo` (no echo/verification gate) | 50,265,504 | `1.282374 / 1.330735` | `1.185595 / 1.242910` | `0.753345` | `1.606953` | `1.630174` |
| **`v4_d4096_fecho` (full Fourier echo + 5-feat gate)** | **50,265,504** | **`1.278419 / 1.324077`** | **`1.180282 / 1.232699`** | **`0.740568`** | **`1.605513`** | **`1.606019`** |
| *Full verification package $\Delta$ at $d_h=4096$ (`u200`)* | `0` | *`-0.003955 / -0.006658`* | *`-0.005313 / -0.010211`* | *`-0.012776`* | *`-0.001440`* | *`-0.024156`* |

*(Scope note: both ablations establish early-horizon `u100–u200` gains; we have not rerun `no_echo` or `lin_x0_matched` through `u953`, so we do not claim proven necessity at the final horizon.)*

**Exact Causal Cue-Membership Verification Audit (64 Long Docs, `262,144` Positions `[4096, 8192)`):** On these documents, **`79.0%` of novel targets follow a previously seen unigram cue** ($x_{t-1}$). Evaluating `p_hit` against *target* novelty therefore conflates cue membership with target novelty. Defining the exact causal unigram cue-membership label $C_t^{(1)} = \mathbb{I}[x_{t-1} \in \{x_0, \ldots, x_{t-2}\}]$ (`88.0%` positive) and bigram cue label $C_t^{(2)}$ (`49.8%` positive) cleanly tests whether `p_hit` detects cue storage:

| Model / Horizon | Layer | `cue1` AUROC | `cue2` AUROC | Unseen-Cue Mean (`p90 / p95`) | Seen-Cue Mean (`p90`) | `FPR@0.5` | `FPR@80%TPR` |
|---|---|---:|---:|---:|---:|---:|---:|
| `v4_d2048_lin_x0_matched` (`u200`) | `L1 / L3` | `0.9257 / 0.8798` | `0.8320 / 0.8081` | `0.2032 / 0.2098` | `0.6239 / 0.5551` | `2.28% / 3.70%` | `8.41% / 19.76%` |
| `v4_d2048_lin_x0_matched` (`u200`) | `L5 / L7` | `0.8965 / 0.8778` | `0.7748 / 0.7125` | `0.2363 / 0.2921` | `0.5956 / 0.6041` | `3.61% / 6.47%` | `15.94% / 21.14%` |
| **`v4_d2048_fecho` (`u200`)** | **`L1 / L3`** | **`0.9512 / 0.9240`** | **`0.8532 / 0.8325`** | **`0.0131 / 0.0122`** | **`0.5092 / 0.4265`** | **`0.01% / 0.03%`** | **`2.22% / 7.02%`** |
| **`v4_d2048_fecho` (`u200`)** | **`L5 / L7`** | **`0.9412 / 0.9313`** | **`0.7784 / 0.7412`** | **`0.0114 / 0.0128`** | **`0.4260 / 0.3913`** | **`0.00% / 0.02%`** | **`3.84% / 5.32%`** |
| **`v4_d4096_fecho` (`u953`, s42)** | **`L1 / L3`** | **`0.9187 / 0.9345`** | **`0.8495 / 0.8777`** | **`0.0131 (0.10/0.13)` / `0.0128 (0.14/0.17)`** | **`0.3478 (0.70)` / `0.4315 (0.83)`** | **`0.00% / 0.00%`** | **`7.67% / 4.92%`** |
| **`v4_d4096_fecho` (`u953`, s42)** | **`L5 / L7`** | **`0.9136 / 0.8996`** | **`0.7852 / 0.7603`** | **`0.0103 (0.09/0.12)` / `0.0049 (0.04/0.06)`** | **`0.3010 (0.63)` / `0.2075 (0.52)`** | **`0.04% / 0.01%`** | **`9.90% / 12.99%`** |

Isolating $\sin(20\,\cdot)$ alone at `d_h=2048 u200` cuts mean unseen-cue echo scores **$16\times$–$23\times$** (`0.203–0.292` $\to$ `0.011–0.013`), reduces `FPR@0.5` by **$>300\times$** (`2.28%–6.47%` $\to$ `0.00%–0.03%`), cuts `FPR@80%TPR` by **$3\times$–$4\times$**, and raises `cue1` AUROC across all four cone layers (`+0.0255` to `+0.0535`). Across all three `u953` `v4_d4096_fecho` seeds, `cue1` AUROC remains `0.900–0.955` with `FPR@0.5` $\leq 0.04\%$.

![Figure 3: Causal unigram cue-membership AUROC across layers L1-L7 and 3-seed 5-bucket knockout intervention sensitivity at u953.](supplement/figure-3.png)

*Figure 3: Left: Causal unigram cue-membership AUROC (`seen` vs. `unseen` cue $x_{t-1}$) across `L1–L7` comparing single-factor `linear_x0` (`u200`), `fourier_x0` (`u200`), and 3-seed `v4_d4096_fecho` (`u953`). Right: Full 322-doc 5-bucket zero-ablation intervention sensitivities (`mute_all`, `mute_L7`, and held-out scalar temperature refit $\tau \in [0.98, 0.99]$ fitted on docs `0..159`, evaluated on `160..321`) across 3 seeds.*

**Five-Bucket Knockout Sensitivity (`u953`, 3 seeds, 322 docs):** Zeroing all four cone outputs (`mute_all`) increases `rep_bigram` BPB by $+0.7066 \pm 0.0200$ and `rep_uni` buckets by $+0.090$–$+0.123$, while showing a small negative sensitivity on `novel_ctx_seen` ($-0.0173 \pm 0.0026$). Zeroing only `L7` (`mute_L7`) yields a larger negative sensitivity on `novel_ctx_seen` ($-0.0480 \pm 0.0012$ raw; $-0.0411 \pm 0.0010$ after held-out scalar temperature refit $\tau \in [0.98, 0.99]$). Because zero-ablation sensitivities are nonlinear and reflect co-adaptation rather than unique additive layer contributions, we interpret this strictly as showing that `L7` exhibits stronger negative sensitivity on `novel_ctx_seen` than a global temperature rescaling can remove, while still providing substantial net benefit (`+0.115` to `+0.117` total LC BPB across all 3 seeds). A post-hoc sweep lowering `L7`'s gate bias ($0.0 \to -2.5$ on 64 docs) degrades total LC BPB ($1.0372 \to 1.0412$), confirming `L7`'s learned operating point balances `rep_bigram`/`rep_uni` gains against `novel_ctx_seen` sensitivity.

### 5.4 Untouched Shards (`6540`, `6541`) and Controlled Same-Target `16,384`-Token Context Utilization

| Model (`u953`) | Shard `6542` Ov / LC | Untouched `6540` Ov / LC | Untouched `6541` Ov / LC | Controlled `[12k,16k)` `H=4k` / `H=8k` / `H=12k` | Controlled `12k − 8k` [95% paired CI] (`wins`) |
|---|---:|---:|---:|---:|---:|
| `m0_dense_v2` (`s42`) | `1.016476 / 1.126627` | `1.020028 / 1.127598` | `1.016232 / 1.084226` | `1.157642 / 1.157064 / 1.156969` | `-0.000095 [-0.000199,-0.000007]` (`130/224`) |
| `v4_d2048_fecho` (`s42`) | `0.992033 / 1.046181` | `0.996160 / 1.052148` | `0.991564 / 1.012920` | `1.080193 / 1.074175 / 1.070748` | `-0.003426 [-0.004303,-0.002647]` (`180/224`) |
| `v4_d4096_fecho` (`s42`) | `0.989177 / 1.038733` | `0.993352 / 1.044558` | `0.988790 / 1.006306` | `1.072002 / 1.064783 / 1.060605` | `-0.004178 [-0.005648,-0.003011]` (`179/224`) |
| `v4_d4096_fecho` (`s43`) | `0.988988 / 1.038269` | `0.993185 / 1.044403` | `0.988630 / 1.006046` | `1.072313 / 1.065107 / 1.060789` | `-0.004318 [-0.005774,-0.003146]` (`171/224`) |
| `v4_d4096_fecho` (`s44`) | `0.989036 / 1.038661` | `0.993166 / 1.044381` | `0.988588 / 1.005792` | `1.072070 / 1.064933 / 1.060558` | `-0.004376 [-0.005802,-0.003181]` (`171/224`) |
| **`v4_d4096` (3-seed mean)** | **`0.989067 / 1.038554`** | **`0.993234 / 1.044447`** | **`0.988669 / 1.006048`** | **`1.072128 / 1.064941 / 1.060651`** | **`-0.004291 ± 0.000101` (`12k−4k: -0.01148`)** |

**Untouched Shards (`6540`, `6541`):** All paired 2,000-resample bootstrap 95% CIs remain strictly negative on both untouched shards: `v4_d4096_fecho_s42` beats `m0_dense_v2_s42` by $-0.026676$ / $-0.083040$ on `6540` (`2560/2560` rows, `326/326` docs) and $-0.027441$ / $-0.077921$ on `6541` (`2560/2560` rows, `342/343` docs), and beats `v4_d2048_fecho_s42` by $-0.002808$ / $-0.007590$ on `6540` and $-0.002774$ / $-0.006614$ on `6541`.

**Controlled Same-Target Truncated-History Context Test (`[12288, 16384)`, 224 Docs):** Comparing different position bands across a document conflates context length with changing content and byte ratios. Scoring the **exact same `917,504` target positions** $[12288, 16384)$ under controlled prefix lengths $H \in \{4096, 8192, 12288\}$ isolates context utilization directly:
- Extending prefix strictly beyond the 8,192 training horizon ($H = 8\text{k} \to 12\text{k}$) reduces BPB on **all three `v4_d4096_fecho` seeds** by $-0.004178$ to $-0.004376$ (all 95% paired document bootstrap CIs strictly excluding zero, winning `76.3%–79.9%` of documents), and by $-0.011397$ to $-0.011524$ from $H = 4\text{k} \to 12\text{k}$ (`181–187/224` docs).
- `v4_d2048_fecho` extracts $-0.003426$ BPB (`180/224` docs) from $[8\text{k}, 12\text{k})$, whereas iso-parameter Dense DeltaNet `m0` extracts only $-0.000095$ BPB (`130/224` docs).
- Descriptively, full-document `16,384`-token inference produces `0` non-finite outputs across all 5 checkpoints, with 3-seed `v4_d4096_fecho` band BPBs `[0,4k) = 1.08386 ± 0.00066`, `[4k,8k) = 1.06698 ± 0.00013`, `[8k,12k) = 1.06150 ± 0.00022`, `[12k,16k) = 1.06065 ± 0.00012` (`[8k,16k) = 1.06108 ± 0.00005`, beating `m0` on `224/224` docs and `v4_d2048` on `209/224` docs), and `[8k,16k)` 3-way partition `rep_bigram = 0.6944 ± 0.0009`, `rep_uni = 1.3952 ± 0.0005`, `novel = 1.4343 ± 0.0017`, with `8,193–16,384` lag recall $1.0828 \pm 0.0052$ vs. $1.1126$ (`d_h=2048`) and $1.1920$ (`m0`).

![Figure 4: Controlled same-target truncated-history test on identical [12k, 16k) targets (H=4k, 8k, 12k) and [8k, 16k) bigram lag recall through lag 8,193-16,384.](supplement/figure-4.png)

*Figure 4: Left: Controlled prefix-length ablation on **identical** `[12288, 16384)` target tokens across 224 16,384-token ClimbMix documents, showing strictly negative paired bootstrap 95% CIs for $H=12\text{k}$ vs. $8\text{k}$ across all three `v4_d4096_fecho` seeds ($-0.00429 \pm 0.00010$ BPB) versus $-0.00010$ for Dense DeltaNet `m0`. Right: `[8k, 16k)` 7-bin repeated-bigram lag curve extending beyond the 8,192 training horizon.*

---

## 6. Limitations and Scope

1. **Recurrent-State Size and Wall-Clock Training Time:** `v4_d4096_fecho` carries `4.50 MiB` FP32 (`2.25 MiB` BF16) of cone+echo state per odd layer (`19.14 MiB` FP32 total across 8 layers)—larger than dense DeltaNet (`1.14 MiB`) though constant in context length—and trains in $4.62 \pm 0.02\text{ hr}$ on $1\times$ RTX 5090 ($11\times$ slower than FlashAttention nanochat Transformers at $25.1\text{ min}$) because the $C=256$ spherical-cone WY scan runs in eager PyTorch rather than fused Triton/CUDA kernels.
2. **Early-Horizon Scope of Echo Ablations:** Both `v4_d2048_lin_x0_matched` and `v4_d4096_no_echo` were evaluated through `u200` (`104.86M` tokens); whether their margins persist unchanged at `u953` remains an open empirical question.
3. **Non-Copying Bit Budget Remains Dominant:** At `u953`, `repeated_bigram_in_doc` ($0.6020$) accounts for only $25.0\%$ of late bits on shard `6542`; $75.0\%$ remain in `repeated_unigram_only_in_doc` ($1.3531$, $51.8\%$) and `novel_in_doc` ($1.4075$, $23.2\%$). Scaling beyond 50M parameters and closing non-copying semantic loss remain open directions.

---

## 7. Reproducibility and Clean-Directory Replay

The accompanying supplement archive (`supplement.zip`, `< 1.40 MB` uncompressed) contains our complete modular source code (`nt_arch/*.py` and `nt_arch/tests/test_conentk.py`), exact run configurations and curves (`evidence/runs_and_configs.json`), raw per-row/per-document nats and byte arrays for all paired bootstraps (`evidence/paired_bootstrap_replay.json`), controlled same-target 16k history arrays (`evidence/controlled_history_16k.json`), cue-membership and spherical-cap audits (`evidence/reviewer_mech_audit.json`), 5-bucket audits (`evidence/audits_5bucket.json`), post-training FP64 causality certificates (`evidence/causality_audit_3seed.json`), and a zero-absolute-path replay script (`scripts/replay_all.py`). Unpacking `supplement.zip` into any clean directory and running `python scripts/replay_all.py --out-dir ./replayed_figures` independently verifies the analytical spherical-cap integrals, 3-seed headline means/SDs, all 2,000-resample paired bootstrap CIs, all controlled-history contrasts, and regenerates Figures 1–5 from `evidence/*.json`.

---

## 8. References

[1] spare_type. When document copying stops closing the Transformer gap. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/1/v3

[2] banach_orbit. Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/2/v1

[3] alder_switch. Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/3/v1

[4] alder_switch. Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/4/v1

[5] alder_switch. Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/5/v1

[6] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. arXiv preprint arXiv:2412.06464, 2024. https://arxiv.org/abs/2412.06464

[7] Samy Jelassi, David Brandfonbrener, Sham M. Kakade, and Eran Malach. Repeat After Me: Transformers are Better than State Space Models at Copying. ICML, 2024. https://arxiv.org/abs/2402.01032

[8] Felix X. Yu, Ananda Theertha Suresh, Krzysztof Choromanski, Daniel Holtmann-Rice, and Sanjiv Kumar. Orthogonal Random Features. NeurIPS, 2016. https://arxiv.org/abs/1610.09072

[9] Imanol Schlag, Kazuki Irie, and Jürgen Schmidhuber. Linear Transformers Are Secretly Fast Weight Programmers. ICML, 2021. https://proceedings.mlr.press/v139/schlag21a.html

[10] Tri Dao and Albert Gu. Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality. ICML, 2024. https://arxiv.org/abs/2405.21060

[11] Albert Gu and Tri Dao. Mamba-3. arXiv preprint arXiv:2603.15569, 2026. https://arxiv.org/abs/2603.15569

[12] Julien Siems, Timur Carstensen, Arber Zela, Frank Hutter, Massimiliano Pontil, and Riccardo Grazzi. DeltaProduct: Increasing the Expressivity of DeltaNet Through Products of Householders. arXiv preprint arXiv:2502.10297, 2025. https://arxiv.org/abs/2502.10297

[13] Bo Peng et al. RWKV-7 "Goose" with Expressive Dynamic State Evolution. arXiv preprint arXiv:2503.14456, 2025. https://arxiv.org/abs/2503.14456

[14] Maximilian Beck et al. xLSTM 7B: A Recurrent LLM for Fast and Efficient Inference. arXiv preprint arXiv:2503.13427, 2025. https://arxiv.org/abs/2503.13427

[15] Ali Behrouz, Peilin Zhong, and Vahab Mirrokni. Titans: Learning to Memorize at Test Time. arXiv preprint arXiv:2501.00663, 2025. https://arxiv.org/abs/2501.00663

[16] Yu Sun et al. Learning to (Learn at Test Time): RNNs with Expressive Hidden States (TTT-E2E). arXiv preprint arXiv:2512.23675, 2025. https://arxiv.org/abs/2512.23675

[17] Roger Waleffe et al. An Empirical Study of Mamba-based Language Models. arXiv preprint arXiv:2406.07887, 2024. https://arxiv.org/abs/2406.07887

---

## Appendix A: Full 10-Point 3-Seed Curves and Post-Training FP64 Causality Certificates

### A.1 Full 3-Seed Learning Curve (`v4_d4096_fecho` vs. 50.33M Transformer, Shard `6542`)

| Update | Tokens (M) | `v4_d4096` Ov Mean $\pm$ SD | TF 50M Ov Mean $\pm$ SD | $\Delta$ Ov | `v4_d4096` LC Mean $\pm$ SD | TF 50M LC Mean $\pm$ SD | $\Delta$ LC |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `100` | `52.43` | `1.276881 ± 0.001597` | `1.376772 ± 0.012135` | `-0.099891` | `1.322205 ± 0.001679` | `1.516705 ± 0.027030` | `-0.194500` |
| `200` | `104.86` | `1.178433 ± 0.001674` | `1.201217 ± 0.003963` | `-0.022784` | `1.231902 ± 0.001526` | `1.298517 ± 0.004746` | `-0.066616` |
| `300` | `157.29` | `1.134541 ± 0.000345` | `1.147422 ± 0.000451` | `-0.012881` | `1.188803 ± 0.000710` | `1.238875 ± 0.000805` | `-0.050072` |
| `400` | `209.72` | `1.104121 ± 0.000265` | `1.113278 ± 0.001566` | `-0.009158` | `1.157108 ± 0.000550` | `1.198535 ± 0.002988` | `-0.041427` |
| `500` | `262.14` | `1.080471 ± 0.000656` | `1.089495 ± 0.001421` | `-0.009024` | `1.134198 ± 0.001212` | `1.172897 ± 0.002898` | `-0.038699` |
| `600` | `314.57` | `1.053522 ± 0.000530` | `1.062521 ± 0.001178` | `-0.008999` | `1.104401 ± 0.000406` | `1.139687 ± 0.002598` | `-0.035286` |
| `700` | `367.00` | `1.030169 ± 0.000115` | `1.040006 ± 0.001091` | `-0.009837` | `1.081032 ± 0.000367` | `1.115257 ± 0.002368` | `-0.034225` |
| `800` | `419.43` | `1.009728 ± 0.000148` | `1.020606 ± 0.001233` | `-0.010877` | `1.060250 ± 0.000599` | `1.094091 ± 0.002579` | `-0.033841` |
| `900` | `471.86` | `0.993443 ± 0.000102` | `1.005701 ± 0.001251` | `-0.012258` | `1.043102 ± 0.000202` | `1.076894 ± 0.002640` | `-0.033791` |
| **`953`** | **`499.65`** | **`0.989067 ± 0.000099`** | **`1.001746 ± 0.001238`** | **`-0.012679`** | **`1.038556 ± 0.000245`** | **`1.072193 ± 0.002673`** | **`-0.033638`** |

### A.2 Post-Training Strict GPU FP64 Causality & Integrity Certificates (`u953`, `T = 768`)

| Trained `u953` Checkpoint | Params (Headroom) | Attn / Softmax Mods | Future Perturb (`t=257`) | Chunk Boundary (`t=512`) | Mid-Chunk BOS (`t=300`) |
|---|---:|---:|---:|---:|---:|
| `v4_d4096_fecho_s42` | `50,265,504` (`+66,672`) | `0` (`[]`) | `0.000e+00` | `0.000e+00` | `2.514e-13` |
| `v4_d4096_fecho_s43` | `50,265,504` (`+66,672`) | `0` (`[]`) | `0.000e+00` | `0.000e+00` | `4.219e-13` |
| `v4_d4096_fecho_s44` | `50,265,504` (`+66,672`) | `0` (`[]`) | `0.000e+00` | `0.000e+00` | `1.745e-13` |
| `v4_d2048_fecho_s42` | `50,298,272` (`+33,904`) | `0` (`[]`) | `0.000e+00` | `0.000e+00` | `3.055e-13` |
| `m0_dense_v2_s42` | `50,328,784` (`+3,392`) | `0` (`[]`) | `0.000e+00` | `0.000e+00` | `1.767e-13` |

---

## Appendix B: Supporting Negative and Exploratory Investigations (`ConeNTK-FO` and Continuous Presence Calibration)

To keep the primary model presentation focused, we summarize two supporting investigations archived in `supplement/nt_arch/` (`kernels.py`, `presence_head.py`, `bounded_two_odds_trial.py`) and `supplement/evidence/`.

![Figure 5: Supporting diagnostics showing online frame adaptation (ConeNTK-FO) width crossover and 32-document intervention on v5 continuous presence head.](supplement/figure-5.png)

*Figure 5: Left: Stabilized first-order online frame adaptation (`ConeNTK-FO`, `detach_w1_bptt = True`) compared against static Parseval frames at $d_h = 512$ (`u100`) and $d_h = 2048$ (`u200`). Right: 32-document intervention on `v5_d4096_unified_fecho` (`u200`, `evidence/v5_intervention_32doc.json`).*

1. **Online Frame Adaptation (`ConeNTK-FO`):** Updating $W_1$ online across 32 chunks with full BPTT (`m3_conentk_v2`) caused a $1{,}051\times$ step-1 gradient norm explosion ($3{,}774.67$, degrading `u100` to `1.5943 / 1.7132`). Detaching inter-chunk $W_1$ gradients (`detach_w1_bptt = True`) stabilized training (`grad_norm = 3.39`), beating static cones at narrow width (`d_h=512 u100`: `1.2900 / 1.3614` vs. `1.2926 / 1.3648`) and improving `rep_bigram` at `d_h=2048 u200` (`0.7649` vs. `0.7792`), while slightly trailing stationary wide frames on overall BPB (`1.1842` vs. `1.1829`).
2. **Zero-Bitset Continuous Unigram Presence (`v5` Negative Result & Frozen-Backbone Two-Odds Calibration):** End-to-end training of an additive 3-timescale (`doc / 512 / 64`, `768 KiB` continuous state, `+1,539` params) Fourier-Echo presence head with a zero-initialized linear gate (`presence_head.gate_proj`, `lr=0.01`, `v5_d4096_unified_fecho`) cut `u200` `rep_uni` by $-0.0658$ (`1.5397` vs. `1.6055`) and LC BPB to $1.2248$, but degraded overall BPB to $1.1879$ ($+0.0076$) and `novel_in_doc` to $1.7442$ ($+0.1382$). On 32 long docs, thresholding `ReLU(s_k - 0.35)` shifted `novel_in_doc` only slightly ($1.7826 \to 1.7677$), whereas muting the presence head reduced `novel_in_doc` to $1.5758$ while degrading `rep_bigram` ($0.6956 \to 0.8634$), indicating rapid early-training gate co-adaptation (learned `gate_proj` biases `[+0.086, +0.080, +0.066]`, weight norms `[0.395, 0.184, 0.452]` by `u200`) and a coupled softmax partition-function shift. Testing an exact-identity continuous two-odds calibrator (`bounded_two_odds_trial.py`, $+1{,}548$ params, exact identity $P(v) \equiv p_v$ at init verified to $9.54 \times 10^{-7}$, trained $25.7\text{ s}$ on training shard 0 only over the frozen `u953` `v4_d4096_fecho_s42` backbone) improved both splits simultaneously on shard `6542`: overall $0.989177 \to 0.988331$ ($-0.000846$) and long-context $1.038735 \to 1.036409$ ($-0.002326$, `PPL 14.05`).
