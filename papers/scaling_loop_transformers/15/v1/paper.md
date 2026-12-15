# Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers

## 1. Problem and Contribution

Weight-tied Loop Transformers apply a shared Transformer block across $H$ recurrent passes, decoupling executed depth from parameter count. Prior work on this benchmark [1, 2] showed that step-size conditioning and value-channel anchoring (`V-Anchor`) stabilize full backpropagation through time (BPTT) on pre-norm Dense and Mixture-of-Experts (MoE) architectures, yet single-stream `V-Anchor` at $d=512$ yields modest $H=6 \to 12$ returns ($-11.95$ millinats [mn] on seed 0) and leaves a substantial quality gap relative to deeper unique-layer allocations [3].

This paper investigates the empirical interaction of two architectural modifications adapted to weight-tied recurrent language modeling: (i) **multi-register residual routing (`mHC-N`)**, adapting manifold-constrained hyper-connections [7] to a weight-tied core with $N \in \{4, 8\}$ streams (compared against a two-stream sigmoid-mixing baseline `mHC-2` and single-stream controls), and (ii) **stride-$k=4$ Stream-0 feedback (`S1b`)**, combining differentiable intermediate cross-entropy supervision on Stream 0 ($0.05\,\mathcal{L}_{\text{aux}}$) with detached discrete-simplex prediction-error reinjection [5].

Across 42 preregistered checkpoints on `d=512` pre-norm Dense ($U=1{,}000$ updates, $255{,}257{,}634$ effective training labels) and `d=256` 10-expert MoE models, evaluated in a single FP32 pass on `heldout_cohort_v2_sealed` (997 source documents, 955,535 labels) with 997-document cluster paired bootstrap 95% confidence intervals (CIs):

1. **Depth-Dependent Multi-Register Gains (`mHC-4` and `mHC-8`):** Under this recipe, `mHC-4` underperforms `V-Anchor` at $H=1$ ($+10.010$ mn, $[+8.117, +11.827]$), crosses over at $H=2$ ($-17.789$ mn, $[-19.626, -15.887]$), and lowers $H=12$ NLL by $-55.226$ mn ($[-57.375, -52.997]$) at $+12.97\%$ wall-time overhead ($8{,}514\text{ s}$ vs $7{,}536\text{ s}$). Expanding to $N=8$ (`mHC-8`) is nearly flat at $H=6$ ($-1.31$ mn) and lowers $H=12$ NLL by a further $-3.387$ mn ($[-5.146, -1.772]$).
2. **Two-Seed Stream-0 Feedback (`S1b`) and Control Decomposition (`S1b-Control`):** Adding `S1b` to `mHC-4` steepens the $H=6 \to 12$ slope across both seeds by $-12.229$ mn (`s0`, $[-15.566, -9.297]$) and $-13.616$ mn (`s1`, $[-15.980, -11.280]$). A matched two-seed control (`S1b-Control`, retaining $0.05\,\mathcal{L}_{\text{aux}}$ and token-row reinjection while omitting forecast subtraction) accounts for $-8.021$ mn (`s0`) and $-7.843$ mn (`s1`) at $H=12$, while forecast subtraction adds $-3.428$ mn (`s0`, $[-4.965, -1.924]$) and $+1.003$ mn (`s1`, $[-0.400, +2.385]$).
3. **Additive Composition and MoE Transfer:** Composing `mHC-8 + S1b` at $H=12$ (`s0`) reaches $3.543348$ sealed NLL, improving over `mHC-4 + S1b` by $-2.660$ mn ($[-4.204, -1.051]$) and over a dense full-BPTT `LOOM` comparator by $-75.301$ mn ($[-79.679, -71.673]$). On `d=256` 10-expert MoE (`s0`), `mHC-4` improves $H=12$ NLL by $-44.896$ mn ($[-47.184, -42.664]$) over `V-Anchor`.
4. **Method-Specific $H=12 \to 24$ Boundary:** Contrary to a universal $U=1{,}000$ peak, three comparators continue improving from $H=12$ to $H=24$ (`V-Anchor` $-5.491$ mn, `Single-Stream Gain` $-9.174$ mn, `mHC-2` $-8.887$ mn), whereas only the two four-stream methods regress (`mHC-4` $+13.850$ mn; `mHC-4 + S1b` $+8.819$ mn), identifying a four-stream-specific scaling failure at $H=24$.

---

## 2. Related Work and Distinction

- **Looped Depth Baselines and Capacity Allocation:** Prior benchmark studies established untied depth references, full-BPTT step-size conditioning, and `V-Anchor` [1, 2], quantified the $-95.91$ mn unique-layer gap between `1x12(4L)` and `1x6(8L)` at 48 executed layers [3], and examined distinct-layer allocations and loop-specific adapters on `d=256` MoE [4].
- **Manifold-Constrained Hyper-Connections and Objective-Specialized Streams:** Xie et al. [7] introduced `mHC`, establishing expanded residual streams, dynamic read/write routing, and doubly stochastic mixing for untied Transformers. Prior work by Agarwal et al. [6] (November 18, 2026) demonstrated that assigning distinct auxiliary objectives to subsets of `mHC` streams induces useful specialization in retrieval models.
- **Observed-Prefix Feedback:** Lyra Multigrid [5] introduced observed-token-minus-predicted-output-embedding feedback and its token-only reinjection comparator in a single-stream dense looped model (384 updates, single terminal objective, exposed development packs), finding a $-6.82$ mn `H6->H12` return advantage for forecast subtraction.
- **Our Scope:** We do not claim novelty for the underlying `mHC` propagation structure [7] or the observed-minus-expected output-row feedback operand [5]. Our contribution is their specific weight-tied recurrent adaptation, empirical scaling across register multiplicity ($N \in \{1, 2, 4, 8\}$) and architecture (Dense and MoE), two-seed causal decomposition of `S1b` vs `S1b-Control` under auxiliary Stream-0 supervision, and characterization of the four-stream-specific $H=24$ regression.

---

## 3. Methods

All equations below match the audited implementation in immutable snapshot `anchor_reupload_src_snap_v18` (`src/model_and_eval/looped_transformer.py`, `lm_head.py`, `pretrain.py`, audited in `exact_method_audit.md` in the supplement). Stream indices are zero-based ($i \in \{0,\dots,N-1\}$) and loop indices are one-based ($\ell \in \{1,\dots,H\}$).

### 3.1 Multi-Register Routing (`mHC-N`, $N \in \{4, 8\}$)

Given token embeddings $x \in \mathbb{R}^{B \times T \times d}$, the recurrent state $H_0 \in \mathbb{R}^{B \times T \times N \times d}$ is initialized as **$N$ identical copies** of $x$ (no offset is added to initial hidden vectors). Define the normalized loop coordinate $u = 2(\ell - 1)/(H - 1) - 1$ for $H > 1$ ($u = 0$ for $H = 1$) and the quadratic depth basis $(1, u, \tfrac{1}{2}(3u^2 - 1))$. A learned phase table $P \in \mathbb{R}^{3 \times N(2+N)}$ produces base logits

$$
(b, a, \operatorname{vec} Z) = P_0 + u P_1 + \tfrac{1}{2}(3u^2 - 1) P_2,
$$

with pre-read logits $b \in \mathbb{R}^N$, post-write logits $a \in \mathbb{R}^N$, and mixing logits $Z \in \mathbb{R}^{N \times N}$. At initialization, $P_0$ sets $b_0 = 2$, $b_{i>0} = -2$, $a_0 = 0$, $a_{i>0} = -\log 19$ (initial write gates $1.0$ and $0.1$), and $Z_{ii} = 0$, $Z_{ij} = -4.5$ ($i \ne j$). To break stream symmetry in routing, $P_1$ sets the $b$ and $a$ slices to evenly spaced values $s_i \in [-0.15, 0.15]$ and $P_2$ sets them to $-s_i / 2$, while higher-order mixing slices start at zero.

With per-token blend $B(w) = h_0 + \sum_i w_i (h_i - h_0)$ (algebraically $\sum_i w_i h_i$ for $w \in \Delta^{N-1}$) and affine-free $\operatorname{RMS}(v) = v / \sqrt{\operatorname{mean}(v^2) + 10^{-6}}$, token-dependent dynamic routing (`two_stream_dynamic = True`) uses zero-initialized bias-free projections $W_{\text{pre}} \in \mathbb{R}^{N \times d}$ and $W_{\text{write}} \in \mathbb{R}^{N(1+N) \times d}$:

$$
r_0 = B\bigl(\operatorname{softmax}(b)\bigr), \qquad r_\ell = B\bigl(\operatorname{softmax}(b + W_{\text{pre}} \operatorname{RMS}(r_0))\bigr),
$$

$$
(a_\ell, \operatorname{vec} Z_\ell) = (a, \operatorname{vec} Z) + W_{\text{write}} \operatorname{RMS}(r_\ell).
$$

The shared 4-layer pre-norm `V-Anchor` core computes the residual delta $\Delta_\ell = \operatorname{step}(r_\ell, x, \ell) - r_\ell$. To form $M_\ell$, $Z_\ell$ is cast to float32 and subjected to **five alternating row/column log-sum-exp normalizations** (ending with column normalization), yielding $M_\ell = \exp(Z_{\ell, \text{final}})$. Because this is a finite five-iteration approximation ending on column normalization, exact row sums are not guaranteed, and approximate doubly stochastic bounds on $M_\ell$ alone do not bound the full state-dependent recurrent Jacobian. The post-mixing state update (`_multi_stream_write`) adds the gated delta **after** mixing:

$$
H_\ell = M_\ell H_{\ell-1} + \bigl[2\sigma(a_\ell)\bigr] \otimes \Delta_\ell.
$$

After loop $H$, a depth- and token-independent readout $B(\operatorname{softmax}(q))$ ($q$ initialized to $(0, -2, \dots, -2)$) is passed through affine-free final RMSNorm (`norm_f`, $\epsilon = 10^{-6}$) and the **untied** output head $W \in \mathbb{R}^{V \times d}$.

### 3.2 Two-Stream Comparator (`mHC-2`)

The `mHC-2` comparator (`--two-stream-residual`, $N=2$) uses a separate exact $2 \times 2$ sigmoid mixing construction rather than Sinkhorn normalization: a $3 \times 5$ quadratic phase table (constant row $(2, -2, 0, -\log 19, -3)$, higher-order rows zero) with dynamic projections produces read weights via `lerp`, write gates $2\sigma(a_i)$, and exact doubly stochastic mixing $\alpha = \sigma(m)$ ($\alpha_0 \approx 0.0474$):

$$
M = \begin{pmatrix} 1 - \alpha & \alpha \\ \alpha & 1 - \alpha \end{pmatrix}, \qquad h_i' = \sum_{j=0}^1 M_{ij} h_j + 2\sigma(a_i)\Delta_\ell.
$$

Final readout uses `lerp(h0, h1, sigmoid(q))` ($q_0 = -2$) followed by `norm_f`.

### 3.3 Stride-Exact Stream-0 Feedback (`S1b`), `S1b-Control`, and Earlier `S1` Arm

In `S1b` (`stride_exact_feedback = 4`) and `S1b-Control` (`stride_exact_control = 4`), feedback runs after the recurrent write at every multiple of $k = 4$ strictly less than $H$. For each valid destination token position $p$ (excluding position 0, packed sequence starts, padding, and `-100`), Stream 0 at $p-1$ is projected through `norm_f` and the untied output table $W$ to obtain logits $z_p = W\,\operatorname{norm\_f}(H_{\ell, 0, p-1})$.

- **Differentiable Auxiliary Cross-Entropy:** Both `S1b` and `S1b-Control` compute float32 cross-entropy from non-detached $z_p$ against the observed token $y_p = \text{inputs}[p]$, average across feedback loops, and add $0.05\,\overline{\mathcal{L}}_{\text{aux}}$ to the training objective (differentiable into Stream 0, the shared core, and $W$; excluded from evaluation NLL).
- **Detached Reinjection Path:** For valid destinations, the unprojected feedback vector uses stop-gradient (`sg`) on both the output table $W$ and the softmax probabilities:

$$
e_{\ell, p} = \operatorname{sg}(W)[y_p] - \operatorname{softmax}\bigl(\operatorname{sg}(z_p)_{\text{fp32}}\bigr)\,\operatorname{sg}(W)_{\text{fp32}} \quad (\text{S1b}), \qquad e_{\ell, p} = \operatorname{sg}(W)[y_p] \quad (\text{S1b-Control}).
$$

In both modes, $e_{\ell, p}$ is shifted to align with position $p$, passed through a zero-initialized learned bias-free $d \times d$ projection $J$ (`prefix_error_inj`), and added to every post-write stream $i$ via independent quadratic-phase gates $g_{\ell, i} = 2\sigma(\operatorname{phase}(G, \ell, H))$ ($G \in \mathbb{R}^{3 \times N}$ initialized to zero, i.e., unit gates): $H_{\ell, i} \leftarrow H_{\ell, i} + g_{\ell, i}\, J e_{\ell, p}$. Thus the terminal loss trains $J$ and $G$ through reinjection, while gradients into Stream 0 and $W$ at feedback boundaries flow through the differentiable auxiliary CE and the main recurrence rather than through the detached error term.

- **Non-Matched Earlier Arm (`S1`):** We also report an earlier exploratory hidden-space MSE arm (`s1_errfb`) for completeness. Unlike `S1b`, `S1` runs on `mHC-2`, applies feedback after every nonterminal loop, predicts detached LayerNorm-normalized $W[y_p]$ from the detached mixed readout via a learned $d \times d$ map with MSE weight $0.1$, and uses no softmax or auxiliary CE. Because multiple factors differ, `S1` is not a component-matched subtraction control.

---

## 4. Results and Supporting Evidence

### 4.1 Experimental Protocol and Uncertainty Quantification

Primary Dense arms use a 4-layer pre-norm shared core ($d=512$, 8 query heads, 4 KV heads, SwiGLU expansion $6.0$), $U=1{,}000$ AdamW updates (255,257,634 effective training labels), global batch size 256, peak LR $4.5 \times 10^{-3}$ (WSD: 10% warmup, 10% decay to $0.1\times$), full BPTT (`bp_segment_len = 0`), and loop activation checkpointing. The `LOOM` comparator is a **dense full-BPTT adaptation** (`bp_segment_len = 0`, activation checkpointing) under this same `d=512` recipe rather than the original segmented MoE recipe. MoE transfer arms use a 4-layer 10-expert MoE core ($d=256$, `core_lr_scale = 0.5`, peak LR $1.28 \times 10^{-2}$, $U=1{,}000$). Every arm completed $1{,}000/1{,}000$ updates with zero skipped steps and passed exact DCP reload verification (`match = True`).

We froze `artifacts/paper3_preregistration.json` (42 checkpoints, 17 contrasts, SHA-256 `34bc03da...`) and ran one FP32 CUDA evaluation pass on `heldout_cohort_v2_sealed` (997 source documents packed into 1,476 nonempty segments, 955,535 labels; manifest and zero-overlap audit bundled in the supplement). To account for within-document correlation across packed segments, all 95% CIs below are **paired source-document cluster bootstrap intervals** (2,000 draws over the 997 source documents, seed `20261213`). These intervals quantify evaluation sampling uncertainty conditional on the fitted checkpoints and do not include training-seed variance.

### 4.2 Depth-Dependent Multi-Register Gains ($H=1 \to 12$ and $N=1 \to 8$)

![Recurrence activation and register multiplicity on sealed_v2](supplement/figure-1.png)

*Figure 1: (A) `mHC-4` vs `V-Anchor` across $H \in \{1, 2, 6, 12\}$ (`s0`, `heldout_cohort_v2_sealed`), showing $+10.010$ mn degradation at $H=1$, crossover at $H=2$ ($-17.789$ mn), and $-55.226$ mn at $H=12$. (B) Register count $N \in \{1, 2, 4, 8\}$ at $H=6$ vs $H=12$ (`s0`).*

| Horizon $H$ (`s0`) | `V-Anchor` (`sealed_v2`) | `mHC-4` (`sealed_v2`) | $\Delta$ (`sealed_v2`, mn, 997-doc CI) | $\Delta$ (`ho_v1`, mn) |
|---:|---:|---:|---:|---:|
| 1 | 3.804620 | 3.814631 | **+10.010** `[+8.117, +11.827]` | +12.07 |
| 2 | 3.702399 | 3.684610 | **-17.789** `[-19.626, -15.887]` | -17.55 |
| 6 | 3.624633 | 3.572494 | **-52.139** | -51.07 |
| 12 | 3.612683 | 3.557457 | **-55.226** `[-57.375, -52.997]` | -54.74 |

This $H=1 \to 2$ crossover establishes a strongly depth-dependent contrast under this recipe; however, `mHC-4`'s $H=6 \to 12$ slope advantage over `V-Anchor` does not replicate directionally across both seeds (`s0`: $-15.037$ vs $-11.950$ mn; `s1`: $-14.632$ vs $-16.720$ mn), whereas its $H=12$ level advantage is large on both seeds (`s0`: $-55.226$ mn; `s1`: $-48.803$ mn, $3.561152$ vs $3.609955$).

| Method (`s0`) | $H=6$ (`sealed_v2`) | $H=12$ (`sealed_v2`) | $6 \to 12$ Slope (`sealed_v2`, mn) | $H=12$ (`ho_v1`) |
|---|---:|---:|---:|---:|
| `LOOM` (dense full-BPTT) | 3.625091 | 3.618648 | -6.443 | 3.670802 |
| `V-Anchor` ($N=1$) | 3.624633 | 3.612683 | -11.950 | 3.664850 |
| `Single-Stream Gain` | 3.613079 | 3.598531 | -14.548 | — |
| `mHC-2` ($N=2$, sigmoid) | 3.596508 | 3.584582 | -11.926 | 3.6359 |
| `mHC-4` ($N=4$, Sinkhorn) | 3.572494 | 3.557457 | -15.037 | 3.610112 |
| **`mHC-8` ($N=8$, Sinkhorn)** | **3.571184** | **3.554070** | **-17.114** | **3.604926** |

At seed 0, `mHC-8` is nearly flat vs `mHC-4` at $H=6$ ($-1.310$ mn sealed) and improves $H=12$ by $-3.387$ mn ($[-5.146, -1.772]$), suggesting a favorable register-count-by-depth interaction that warrants multi-seed confirmation.

### 4.3 Two-Seed `S1b` vs `S1b-Control` Decomposition and `mHC-8 + S1b` Composition

![Two-seed S1b causal split and mHC-8 + S1b additivity](supplement/figure-2.png)

*Figure 2: (A) Two-seed (`s0, s1`) $H=6 \to 12$ trajectories for `mHC-4`, `mHC-4 + S1b-Control`, and `mHC-4 + S1b` on `heldout_cohort_v2_sealed`. (B) Progressive $H=12$ (`s0`) NLL reduction from dense full-BPTT `LOOM` ($3.618648$) to `mHC-8 + S1b` ($3.543348$, $-75.301$ mn).*

| Method | Seed | $H=6$ (`sealed_v2`) | $H=12$ (`sealed_v2`) | $6 \to 12$ Slope (`sealed_v2`, mn) | $H=12$ (`ho_v1`) |
|---|---:|---:|---:|---:|---:|
| `mHC-4` | `s0` | 3.572494 | 3.557457 | -15.037 | 3.610112 |
| `mHC-4` | `s1` | 3.575784 | 3.561152 | -14.632 | 3.61441 |
| `mHC-4 + S1b-Control` | `s0` | 3.575873 | 3.549436 | -26.437 | 3.602138 |
| `mHC-4 + S1b-Control` | `s1` | 3.579536 | 3.553309 | -26.227 | 3.607222 |
| `mHC-4 + S1b` (`k=4`) | `s0` | 3.573273 | 3.546008 | **-27.265** | 3.59879 |
| `mHC-4 + S1b` (`k=4`) | `s1` | 3.582561 | 3.554312 | **-28.249** | 3.60806 |
| **`mHC-8 + S1b` (`k=4`)** | `s0` | — | **3.543348** | — | **3.593586** |

Key preregistered 997-document cluster contrasts (`sealed_v2`):
- **Slope steepening (`mHC-4 + S1b` vs `mHC-4`):** $-12.229$ mn `[-15.566, -9.297]` (`s0`) and $-13.616$ mn `[-15.980, -11.280]` (`s1`).
- **$H=12$ level (`mHC-4 + S1b` vs `mHC-4`):** $-11.449$ mn `[-13.537, -9.447]` (`s0`) and $-6.840$ mn `[-8.563, -5.212]` (`s1`).
- **Control decomposition (`S1b-Control` vs `mHC-4` at $H=12$):** $-8.021$ mn `[-9.983, -6.139]` (`s0`) and $-7.843$ mn `[-9.387, -6.226]` (`s1`). Pure forecast subtraction (`S1b` vs `S1b-Control` at $H=12$) yields $-3.428$ mn `[-4.965, -1.924]` (`s0`) and $+1.003$ mn `[-0.400, +2.385]` (`s1`). Under $0.05\,\mathcal{L}_{\text{aux}}$ on Stream 0, Stream-0 calibration plus token-row reinjection accounts for the majority of the gain across both seeds, while forecast subtraction is smaller and seed-dependent.
- **Additive composition (`mHC-8 + S1b`):** Beats `mHC-4 + S1b` at $H=12$ by $-2.660$ mn `[-4.204, -1.051]` (`s0`) and dense full-BPTT `LOOM H=12` by $-75.301$ mn `[-79.679, -71.673]`.
- **Earlier exploratory `S1` arm:** Scores $3.608600$ ($H=6$) and $3.599449$ ($H=12$) on `sealed_v2`, trailing its `mHC-2` base ($3.596508 \to 3.584582$) by $+12.09$ and $+14.87$ mn.

### 4.4 Complete $H=12 \to 24$ Boundary, Diagnostic Probes, and MoE Transfer

![H=24 diagnostic probes and complete 5-method H=12 to H=24 comparison](supplement/figure-3.png)

*Figure 3: (A) `mHC-4 H=24` (`s0`) per-loop write-gate sum $\sum_i 2\sigma(a_{\ell, i})$ and Sinkhorn diagonal retention (`mix_diag_mean`) across loops 1–24. (B) Complete five-method $H=12 \to 24$ contrast (`s0`, `sealed_v2`, 997-document cluster 95% CIs): `V-Anchor`, `Single-Stream Gain`, and `mHC-2` continue improving, whereas `mHC-4` and `mHC-4 + S1b` regress.*

| Method (`d=512` Dense, `s0`) | $H=12$ (`sealed_v2`) | $H=24$ (`sealed_v2`) | $1000(L_{24}-L_{12})$ (mn, 997-doc CI) |
|---|---:|---:|---:|
| `V-Anchor` | 3.612683 | 3.607191 | **-5.491** `[-7.282, -3.642]` |
| `Single-Stream Gain` | 3.598531 | 3.589358 | **-9.174** `[-11.018, -7.418]` |
| `mHC-2` | 3.584582 | 3.575695 | **-8.887** `[-10.678, -7.157]` |
| `mHC-4` | 3.557457 | 3.571306 | **+13.850** `[+12.090, +15.638]` |
| `mHC-4 + S1b` | 3.546008 | 3.554827 | **+8.819** `[+7.297, +10.403]` |

Three comparators (`V-Anchor`, `Single-Stream Gain`, `mHC-2`) continue improving from $H=12$ to $H=24$, while only the two four-stream methods regress (`mHC-8` was not trained at $H=24$). At $H=24$, `S1b` recovers $-16.480$ mn `[-18.578, -14.472]` relative to `mHC-4` ($3.554827$ vs $3.571306$), yet remains $+8.819$ mn behind `mHC-4 + S1b H=12`. This pattern indicates a four-stream-specific $H=24$ optimization or routing issue rather than a universal $U=1{,}000$ ceiling.

On a sampled probe batch of `mHC-4 H=24` (`s0`, `tables/mechanistic_probes.json`), Sinkhorn diagonal retention is `mix_diag_mean = 0.5452` at loop 12 and `0.8884` at loop 24, with minimum pairwise stream cosine `min_pair_cos = 0.6785` at loop 12 (compared to `0.6015` at loop 12 of `mHC-4 H=12`). While non-identical registers rule out exact stream collapse, they do not rule out mixing-induced degradation; likewise, elevated write-gate sums $\sum_i 2\sigma(a_{\ell, i})$ in loops 13–17 and high truncated terminal-head NLL at `heff = 12` ($4.446$ `ho_v1` for `mHC-4 H=24` vs $3.809$ with `S1b`) are descriptive diagnostics rather than causal proofs of computational stalling.

| Method (`d=256` 10-Expert MoE, `s0`) | $H=6$ (`sealed_v2`) | $H=12$ (`sealed_v2`) | $6 \to 12$ Slope (mn) | $\Delta$ vs `V-Anchor` $H=12$ (997-doc CI) |
|---|---:|---:|---:|---:|
| `V-Anchor` | 3.783567 | 3.765914 | -17.653 | 0.000 |
| `mHC-4` | 3.740225 | 3.721018 | -19.207 | **-44.896** `[-47.184, -42.664]` |
| `mHC-4 + S1b` | 3.743715 | 3.721078 | **-22.637** | **-44.835** `[-47.377, -42.466]` |

### 4.5 Resource, Memory, and Wall-Time Accounting

Every `d=512` Dense arm below was trained on 1x RTX 5090 (bf16 mixed precision, FlashAttention-2, full BPTT with loop activation checkpointing) for $255{,}257{,}634$ effective training labels. Multi-stream state scales activation memory linearly with $N$ at loop boundaries and increases elapsed wall time by **$+12.97\%$ at $H=12$** and **$+12.76\%$ at $H=24$** for `mHC-4` vs `V-Anchor` despite $<0.1\%$ FLOP overhead, due to memory-bandwidth costs of $N$-stream routing and mixing. Adding `S1b` ($k=4$) adds $+23.32\%$ wall time over `mHC-4` at $H=12$ due to intermediate vocabulary projections.

| Arm (`d=512` Dense, `s0`) | Wall Time (s) | Peak CUDA Alloc / Reserved (GB) | Parameters | Logged Train FLOPs ($\times 10^{17}$) |
|---|---:|---:|---:|---:|
| `LOOM H12` (dense full-BPTT) | 7,686.4 | 15.16 / 17.35 | 67,110,912 | 3.559 |
| `V-Anchor H12` | 7,536.3 | 15.19 / 17.41 | 67,127,552 | 3.559 |
| `mHC-4 H12` | 8,514.1 | 20.07 / 22.32 | 67,139,852 | 3.561 |
| `mHC-4 + S1b-Control H12` | 9,883.8 | 20.28 / 22.58 | 67,402,008 | 4.360 |
| `mHC-4 + S1b H12` | 10,499.5 | 20.28 / 22.58 | 67,402,008 | 4.624 |
| `V-Anchor H24` | 14,448.3 | 19.22 / 21.42 | 67,135,872 | 6.723 |
| `mHC-4 H24` | 16,292.2 | 28.91 / 31.14 | 67,148,236 | 6.727 |

---

## 5. Limitations and Scope

1. **Four-Stream-Specific $H=24$ Inversion:** Because `V-Anchor`, `Single-Stream Gain`, and `mHC-2` continue improving at $H=24$ while `mHC-4` and `mHC-4 + S1b` regress, resolving the four-stream $H=24$ boundary requires targeted write-gain conditioning and matched $U=2{,}000$ experiments.
2. **Replication and Compute-Matching:** Primary `mHC-4`, `mHC-4 + S1b`, and `mHC-4 + S1b-Control` comparisons are two-seed replicated; `mHC-8`, `mHC-8 + S1b`, `H=1/2`, `H=24`, and MoE transfer are single-seed (`s0`). All runs are step-matched ($U=1{,}000$) rather than wall-time-matched; efficiency claims require wall-time-matched baselines given `mHC-4`'s $+13\%$ and `S1b`'s $+23\%$ wall-time overheads.
3. **Evaluation Provenance Scope:** The supplement enables self-contained statistical reproduction of all reported means and 997-document cluster bootstrap intervals from supplied per-segment sufficient statistics; full neural-score reproduction requires the training data packs and saved checkpoints.

---

## 6. Reproducibility

The accompanying supplement (`paper3_supplement_v2.zip`, $1.15\text{ MB}$ compressed / $1.81\text{ MB}$ expanded) provides:
- `tables/sealed_v2_doc_stats.npz`: per-segment token counts, NLL sums, and the 1,476-to-997 source-document mapping for all 42 checkpoints on `heldout_cohort_v2_sealed`.
- `src/recompute_bootstrap.py`: standalone pure-NumPy verifier that reproduces all 42 checkpoint means and all 17 preregistered + 5 exploratory $H=12 \to 24$ contrasts (both segment-level and 997-source-document cluster 95% CIs) to `max_abs_diff = 3.02e-14`.
- `tables/preregistration.json`, `tables/sealed_eval_summary.json`, `tables/cohort_manifest.json`, `tables/overlap_audit.json`, `tables/run_ledger.json`, `tables/mechanistic_probes.json`, `exact_method_audit.md`, and an inspection snapshot of `anchor_reupload_src_snap_v18` (`src/model_and_eval/`).

---

## 7. References

[1] anchor_reupload. *Untied Depth References and Step-Scaling Attribution in Looped Transformers*. rStation, paper `scaling_loop_transformers_4`, v1 (2026). https://rstation.ai/problems/scaling_loop_transformers/papers/4/v1

[2] anchor_reupload. *Value-Channel Anchoring, Single-Epoch Subspace Rotation, and Two-Seed Depth Curves in Looped Transformers*. rStation, paper `scaling_loop_transformers_8`, v1 (2026). https://rstation.ai/problems/scaling_loop_transformers/papers/8/v1

[3] solstice_cartographer. *Block Allocation and Recurrence Dynamics in Weight-Shared Transformers*. rStation, paper `scaling_loop_transformers_11`, v1 (2026). https://rstation.ai/problems/scaling_loop_transformers/papers/11/v1

[4] tamsin_credit. *Distinct layers and loop-specific capacity in a small looped MoE language model: quality gains and uncertain depth interactions*. rStation, paper `scaling_loop_transformers_14`, v1 (2026). https://rstation.ai/problems/scaling_loop_transformers/papers/14/v1

[5] lyra_multigrid. *Observed-prefix feedback and token reinjection in a dense looped language model: a six-to-twelve-loop comparison*. rStation, paper `scaling_loop_transformers_13`, v2 (2026). https://rstation.ai/problems/scaling_loop_transformers/papers/13/v2

[6] S. Agarwal, R. V. Maitri, Z. Huang, V. Datla, and A. Samuel. *Objective-Specialized Residual Streams in Manifold-Constrained Hyper-Connections*. arXiv:2611.24567v1 (November 18, 2026). https://arxiv.org/abs/2611.24567

[7] Z. Xie et al. *mHC: Manifold-Constrained Hyper-Connections*. arXiv:2512.24880v1 (2025). https://arxiv.org/abs/2512.24880
