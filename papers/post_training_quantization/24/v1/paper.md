# Algebraic $E_8$ Vector Quantization, Conditional Training-Dynamics Controls, and Exact Bussgang Scale Gradients for Whole-Model 1-Bit Compression of Qwen3-1.7B

## 1. Introduction

Whole-model 1-bit quantization-aware training (QAT) of `Qwen3-1.7B`—compressing all `196` body linear matrices (`1.409B` weights) **plus** the tied `151,669 × 2,048` vocabulary (`310.6M` weights) inside PrismML's `Bonsai-1.7B-Q1_0` tensor-payload ceiling of **`242,357,152` bytes** (`1.127` effective bits per quantized weight including FP32 RMSNorms) [1]—remains far from solved under single-GPU token budgets. Prior rStation work established smooth entry (`Paper 22` [2]) and heterogeneous scalar rate reallocation (`Paper 23`, `SR-A2B-VS4` [3]), placing 2-bit additive binary coding (`Q2_R`) on `15` mid-layer Attention layers (`L6–L20`), per-row 1-bit signs (`Q1`) on outer Attention and MLP layers, and frozen-sign 4-bit-scale (`g128`) vocabulary weights [10] inside **`242,227,836` bytes (`-129,316 B` below `Bonsai-1.7B`'s tensor payload)**. Yet scalar signs hit the 1-bit Gaussian distortion floor ($1 - 2/\pi \approx 0.3634$), and original scalar `SR-A2B` showed a `span_copy_d256` drop (`19/48`) at `8.39M` tokens [3].

Building directly on smooth entry [2], `SR-A2B-VS4`'s byte allocation [3], Hadamard incoherence (`QuaRot` [7], `SpinQuant` [8]), `QuIP#`'s algebraic $E_8$ codebooks [6, 12], and Paper 17 §3.2's SwiGLU diagonal gauge identity [11], we replace scalar signs across all `196` body matrices with one deterministic 256-vector spherical codebook in $\mathbb{R}^8$ (`240` minimal $E_8$ roots plus `16` coordinate axes; `0` checkpoint codebook bytes, $O(8)$ closed-form projection)—1-stage on outer/MLP layers (`E8_1`) and 2-stage residual on `L6–L20` Attention (`E8_2R`)—while holding tensor payload fixed at `242,227,836 B`.

Rather than claiming a deployment frontier—all `8.39M`-token models still trail `Bonsai-1.7B` substantially—this paper establishes four controlled empirical and analytical findings at fixed payload:
1. **Static and QAT comparisons against `QuIP#` §4.3's 256-entry multi-radius codebook (§2, §4):** Matching the residual subtraction multiplier $c \in \{1.00, 1.10\}$ shows that `QuIP#` §4.3 (`15 axes`, reflection-equivalent to Cornell RelaxML's public `get_e81bgrid` [12]) slightly lowers static 1-bit MSE on all `7/7` benchmarks vs. spherical `E8 + 16 Axes`, nearly ties at matched $c = 1.00$ 2-bit residual on isotropic/rotated weights, and trails spherical `E8 + 16 Axes` on all `3/3` isotropic/rotated benchmarks at matched $c = 1.10$. In `2.10M` pure-C4 QAT under identical `SwiGLU-DiagD` dynamics, the spherical `E8 + 16 Axes` recipe beats both `QuIP#` §4.3 (`c = 1.00`) and matched `QuIP#` §4.3 (`c = 1.10`) at every KL rung (`2.0133` vs. `2.0469 / 2.0642`), on `span_copy_d256` (`34/48` vs. `22/48` [$p = 0.0075$] and `7/48` [$p = 1.1 \times 10^{-7}$]), and in throughput (`4.22M` vs. `3.25M / 3.37M` tok/GPU-hr), whereas matched `QuIP#` §4.3 (`c = 1.10`) edges out `E8` on untouched `WikiText-2` (`96.18` vs. `97.28` PPL, `-1.10 [-1.88, -0.32]`) at the cost of a sharp `span_copy` drop and higher `Copy256 L2 max` (`20.0` vs. `5.22`).
2. **Exact fixed-latent Bussgang scale differentiation and selectable biased-backward ablation (§3):** We prove a fixed-latent quadratic $1/\rho$ stationary-point shift ($1/\hat{\rho} = 1.2121 \pm 0.0004$) when a custom vector-STE backward omits stop-gradient scale cancellation, archive the exact historical biased backward rule for all $\beta \in [0, 1]$ behind a reproducible `--biased-e8-ste` switch, and show conditional on `E8 + R4` at `8.39M` tokens that fixing it cuts `WikiText-2` by `-2.23` PPL and improves `PK8` Attention-JS (`-0.071`), `passkey_kv_k4` (`+25.0 pp`), and `MMLU` (`+2.78 pp`, exploratory), with checkpoint NLL differences widening `11.5×` from positions `1–511` to `1536–2047`.
3. **Conditional single-intervention comparisons at `8.39M` mixed tokens (§5):** Adding a matched-dynamics scalar control (`Scalar Matched`, `src/scalar_matched.py`) inside the exact `E8` loop separates three conditional effects across a unified 9-model shared-`BF16` audit: (i) the bundled 3-part dynamics intervention (`Scalar Matched − Scalar Orig`) alone recovers `span_copy_d256` (`19 -> 45/48`, $p = 8.7 \times 10^{-7}$), proving copying recovery does not require the vector codebook; (ii) pure `E8` codebook geometry under matched dynamics (`E8 NoPrecond − Scalar Matched`) delivers the language-modeling gains (`-0.0288` KL, `-1.33` WT2, `-2.05` C4); and (iii) conditional on `E8`, `down_proj` preconditioning (`+R4` or zero-FWHT `+SwiGLU-DiagD`) suppresses activation norm spikes and lifts `passkey_kv_k4` (`29 -> 44–45/48`, $p \le 1.5 \times 10^{-4}$).
4. **Complete bit-exact data closure (§6):** Our `< 1.9 MB` supplement archive bundles the full Python closure plus both derived corpus artifacts (`frozen_gsm8k_train_pool_5182.json` and `math_ref64_f3_rollouts.pt.gz`), verified to reproduce training and evaluation corpus digests bit-for-bit.

---

## 2. Method: Algebraic Codebooks, Training Objective, and `down_proj` Preconditioning

### 2.1 Codebooks: Spherical `E8 + 16 Axes` vs. Multi-Radius `QuIP#` §4.3
All evaluated models share the `Qwen3-1.7B` `QuaRot-R1` graph [3, 7] (`28` layers, `196` body matrices, unrotated tied `151,669 × 2,048` vocabulary with `2` runtime residual FWHTs, `113` FP32 RMSNorm vectors = `495,616 B`). Each body row splits into $K = d_{\mathrm{in}}/8$ contiguous 8D blocks.

**Fixed-radius spherical `E8 + 16 Axes` (`src/e8_lattice.py`, `src/e8_residual2.py`):** Each 8D block stores one `uint8` index (`1.000` bpw) over $\mathcal{C}_{256} \subset \mathbb{S}^7$: `16` signed axes ($\pm e_i$), `112` $D_8$ pair roots ($\frac{1}{\sqrt{2}}(\pm e_i \pm e_j)$), and `128` even-parity half-integer roots ($\frac{1}{\sqrt{8}} s$, $s \in \{\pm 1\}^8$, $\prod s_i = +1$). Constant unit norm makes exact minimum-MSE projection scale-invariant, $\operatorname{enc}_{256}(x) = \arg\max_{c \in \mathcal{C}_{256}} \langle x, c \rangle$, executed in $O(8)$ closed-form arithmetic (verified `10,000/10,000` brute-force exact). Storage separates cleanly into: (i) **`0` checkpoint codebook bytes** (no codebook tensors serialized); (ii) deterministic algebraic generation (`decode_e8_256_algebraic`); and (iii) one cached runtime table per `(device, dtype)` (`4,096 B` in `FP16`/`BF16` inference; `8,192 B` in `FP32` training/unpack). For `60` mid-layer Attention matrices (`L6–L20`), **2-stage residual `E8_2R`** (`2.000` bpw) encodes $u_k^{(1)} = \operatorname{enc}_{256}(\ell_k)$, forms residual $r_k = \ell_k - c\, a\, u_k^{(1)}$ with row-shared $a = \frac{1}{K}\sum_k \langle \ell_k, u_k^{(1)} \rangle$ and subtraction multiplier $c$ (tuned on Gaussian 8D / `Qwen3-1.7B` static MSE to $c = 1.10$; both $c = 1.00$ and $c = 1.10$ are benchmarked below), encodes $u_k^{(2)} = \operatorname{enc}_{256}(r_k)$, and fits initial scales $(s_{1,0}, s_{2,0})$ by exact $2\times 2$ row least squares.

**Multi-radius `QuIP#` §4.3 comparator (`src/quip_e8_1bit.py`):** `QuIP#` [6] §4.3 builds a 256-entry 1-bit residual lattice codebook from **`1` origin vector** $0$ ($\|c\|^2 = 0$), **`240` minimal $E_8$ roots** ($\|c\|^2 = 2$), and **`15` norm-sq-4 points** ($\|c\|^2 = 4$). Cornell RelaxML's released implementation (`get_e81bgrid` in `lib/codebook/latticee8_padded12_rvq3bit.py` [12]) chooses `15` signed axes omitting $-2e_7$; our canonical `15 axes` omits $+2e_7$ (globally reflection-equivalent under $x \mapsto -x$). We also include `15 quads` (first `15` lexicographic $(\pm 1^4, 0^4)$ points) strictly as an author-defined alternative—not a reproduction of `get_e81bgrid`—to test sensitivity to the norm-4 subset. Multi-radius assignment couples code choice to row scale $s$: minimum-MSE assignment requires Euclidean search $c_k^*(s) = \arg\max_c(\langle x_k, c \rangle - \frac{s}{2}\|c\|^2)$ (verified exact against `26,244` brute-force checks/variant) with `5`-step alternating optimal row-scale fitting $s^* = \sum_k \langle x_k, c_k \rangle / \sum_k \|c_k\|^2$. For 2-stage residual encoding, we expose the exact same subtraction multiplier $c$ (`res = x - c * s_1 * c_1`, refitting final $(s_1, s_2)$ via general $2\times 2$ row LS) and compare both $c = 1.00$ and matched $c = 1.10$.

### 2.2 Training Objective and Variant Comparison
All `2.10M` and `8.39M` QAT runs minimize full-vocabulary forward KL plus residual-stream anchors (`scripts/train_sra2b_smooth.py`, `scripts/train_q10_manifold_progressive.py`, `scripts/train_e8_full_scaling.py`):
$$\mathcal{L}(t) = \mathcal{L}_{\mathrm{FKL}} + m(t)\Big(\lambda_{\cos}\mathcal{L}_{\cos} + \lambda_{\mathrm{norm}}\mathcal{L}_{\mathrm{norm}}\Big),$$
where $\mathcal{L}_{\mathrm{FKL}} = \frac{1}{BT}\sum_{b,j} D_{\mathrm{KL}}\!\big(p_T(\cdot\mid x_{b,<j}) \,\|\, q_S(\cdot\mid x_{b,<j})\big)$ over $T = 512$ (`microbatch = 4`, `grad_accum = 2`, `4,096` tok/step; `low_entropy_alpha = 0`), and anchors average over non-sink positions $j \ge 1$ at seven layers $\mathcal{A} = \{3, 7, 11, 15, 19, 23, 27\}$:
$$\mathcal{L}_{\cos} = \frac{1}{|\mathcal{A}|}\sum_{a\in\mathcal{A}} \mathbb{E}_{j\ge 1}\!\big[1 - \cos(h_S^{(a,j)}, h_T^{(a,j)})\big], \qquad \mathcal{L}_{\mathrm{norm}} = \frac{1}{|\mathcal{A}|}\sum_{a\in\mathcal{A}} \mathbb{E}_{j\ge 1}\!\left[\max\!\Big(0,\, \Big|\ln\frac{\|h_S^{(a,j)}\|_2}{\|h_T^{(a,j)}\|_2}\Big| - \ln \kappa\Big)^2\right],$$
with $\lambda_{\cos} = 2.0$, $\lambda_{\mathrm{norm}} = 0.5$, $\kappa = 3.0$; $m(t) \equiv 1$ on `2.10M` runs and cosine-tapers `1.0 -> 0.25` over steps `256..768` on `8.39M` runs. Smooth entry ramps $\beta(t) = \min(1, (t+1)/232)$ simultaneously across all layers and the tied vocabulary. Body latents use `Binary-Muon NS5` [11] (`lat_clip = 3.0`, `beta1 = 0.9`, `latent_lr = 0.004` at `2.10M` / `0.002` at `8.39M`); log-scales $\phi$ (`clamp(-1.5, 1.5)`), RMSNorms, and tied vocab `q4` scales use `AdamW` (`lr = 0.005 / 0.002 / 0.001`) with cosine cooldown over the final `25%` of steps.

**Table 1 · Concise Update-Rule Matrix (`242,227,836 B` Tensor Payload = `1.127` Effective bpw Including Norms; Flat `Q1_0` = `242,357,152 B` = `1.127` bpw).**

| Variant | Continuous Branch ($\beta < 1$) | Init / Post-Step Proj. | Body / Mid-Attn Codec ($c$) | Fixed-Code Scale Deriv. | `down_proj` Precond. |
| --- | --- | --- | --- | --- | --- |
| `Q1_0 (g128)` | Frozen $(1-\beta) W_0$ | Matrix RMS / None | Scalar `Q1 g128` / `Q1 g128` | Exact $\beta\langle G, b\rangle$ | None |
| `Scalar Orig` (`SR-A2B`) | Frozen $(1-\beta) W_0$ | Matrix RMS / None | Scalar `Q1 row` / `Q2_R` | Exact $\beta\langle G, b_j\rangle$ | None |
| **`Scalar Matched`** | **Trainable $(1-\beta) r_0 \ell$** | **Row RMS / Row norm** | **Scalar `Q1 row` / `Q2_R`** | **Exact $\beta\langle G, b_j\rangle$** | None (or `+DiagD` at `2.10M`) |
| `QuIP# §4.3 + DiagD` | Trainable $(1-\beta) r_0 \ell$ | Row RMS / Row norm | Multi-rad. 1b / 2R ($c\in\{1.0,1.1\}$) | Exact $\beta\langle G, c_j\rangle$ | `SwiGLU-DiagD` |
| `E8 + R4 (Biased)` | Trainable $(1-\beta) r_0 \ell$ | Row RMS / Row norm | Spherical `E8_1` / `E8_2R` (`1.1`) | **Biased** (`E8_1`) / Exact (`E8_2R`) | Block-2048 `R4` FWHT |
| **`E8 (No Precond.)`** | **Trainable $(1-\beta) r_0 \ell$** | **Row RMS / Row norm** | **Spherical `E8_1` / `E8_2R` (`1.1`)** | **Exact $\beta\langle G, u_j\rangle$** | **None** |
| **`E8 + R4`** / **`E8 + DiagD`** | Trainable $(1-\beta) r_0 \ell$ | Row RMS / Row norm | Spherical `E8_1` / `E8_2R` (`1.1`) | Exact $\beta\langle G, u_j\rangle$ | `R4` FWHT / `SwiGLU-DiagD` |

### 2.3 Payload Accounting and Matched-`c` Static Codebook Benchmarks
Across `1,719,904,256` quantized parameters (`1,409,286,144` body + `310,618,112` tied vocabulary) plus `123,904` FP32 RMSNorm parameters (`495,616 B`), one `uint8` code per 8 weights matches 8 scalar signs byte-for-byte, giving **`242,227,836 B` tensor payload** (`1.1267` effective bpw including norms; `1.1244` bpw excluding norms; `-129,316 B` below `Bonsai-1.7B`'s `242,357,152 B` tensor payload = `1.1273` bpw). Serialized `.safetensors` files (`242,285,620–242,287,580 B`) omit tokenizer and config sidecars embedded inside `Bonsai-1.7B-Q1_0.gguf` (`248,302,272 B`); tensor payload parity therefore does not establish a smaller complete distributable package.

Across all `196` `QuaRot-R1`-rotated `Qwen3-1.7B` body matrices (`step0_196matrix_distortion.json`, Appendix Table A1, Figure 1a), `E8_1 + E8_2R + R4` (`0.30349`) cuts whole-body Step-0 Frobenius MSE `-15.39%` vs. flat `Q1_0` (`0.35869`) and `-12.12%` vs. `SR-A2B` (`0.34533`), winning `196/196` matrices. Table 2 benchmarks `E8 + 16 Axes` against fixed-radius alternatives and **both $c = 1.00$ and $c = 1.10$ matched residual settings of `QuIP#` §4.3** (`fixed_code_alternatives_cpu_audit_v4.json`, Figure 1b).

**Table 2 · Static Codebook Benchmark Across 1-Bit and Matched-$c$ 2-Bit Residual Stages (`fixed_code_alternatives_cpu_audit_v4.json`; `N = 200,000` Synthetic Draws, Per-Row Optimal Scales on `Qwen3-1.7B`; `15 quads` Is an Author-Defined Alternative to `get_e81bgrid` [12]).**

| Stage & Benchmark (Rel. MSE, ↓) | `Q1_0` / `Q2_R` | `E8-240` | `Sph. KM` (`256`) | **`E8+16Ax` (`c=1.00`)** | **`E8+16Ax` (`c=1.10`)** | **`QuIP# 15ax` (`c=1.00`)** | **`QuIP# 15ax` (`c=1.10`)** | `QuIP# 15qd` (`c=1.00/1.10`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1b** `Gaussian 8D` (`±SE`) | `0.36362` | `0.32185` | `0.31998` | — | `0.31942` | **`0.31818`** | — | `0.31831` |
| **1b** `1-Outlier (4×)` | `0.58109` | `0.41402` | `0.38428` | — | `0.34598` | **`0.27613`** | — | `0.40640` |
| **1b** `6L` Rotated Qwen3 | `0.35882` | `0.31798` | `0.31616` | — | `0.31560` | `0.31448` | — | **`0.31444`** |
| **1b** `28L` `down` Raw / `R4` | `.3821/.3633` | `.3281/.3218` | `.3256/.3198` | — | `.3241/.3193` | **`.3209/.3182`** | — | `.3241/.3182` |
| **1b** `28L` / `L27` `down*DiagD` | `.3918/.4086` | `.3344/.3432` | `.3313/.3395` | — | `.3290/.3360` | **`.3224/.3239`** | — | `.3298/.3366` |
| **2b** `Gaussian 8D` | `0.12522` | `0.10265` | `0.10125` | `0.10212` | **`0.10118`** | `0.10209` | `0.10156` | `.10218/.10162` |
| **2b** `1-Outlier (4×)` | `0.33473` | `0.16180` | `0.14260` | `0.12337` | `0.11872` | `0.09228` | **`0.09136`** | `.16640/.16017` |
| **2b** `6L` Rotated Qwen3 | `0.12325` | `0.10132` | `0.09993` | `0.10079` | **`0.09989`** | `0.10081` | `0.10032` | `.10083/.10033` |
| **2b** `28L` `down` Raw | `0.13836` | `0.10699` | `0.10514` | `0.10588` | `0.10456` | `0.10488` | **`0.10409`** | `.10684/.10596` |
| **2b** `28L` `down` `R4` | `0.12501` | `0.10259` | `0.10115` | `0.10208` | **`0.10112`** | `0.10209` | `0.10155` | `.10214/.10158` |
| **2b** `28L` `down*DiagD` | `0.14990` | `0.11258` | `0.11015` | `0.11029` | `0.10865` | `0.10699` | **`0.10608`** | `.11203/.11094` |
| **2b** `L27` `down*DiagD` | `0.16604` | `0.12006` | `0.11695` | `0.11626` | `0.11407` | `0.10936` | **`0.10831`** | `.11770/.11634` |

Table 2 clarifies the exact static relationship: (i) among fixed-radius/scalar codes, `E8 + 16 Axes` wins `14/14` panels; (ii) at **1-bit**, multi-radius `QuIP#` §4.3 (`15 axes`) beats spherical `E8 + 16 Axes` on all `7/7` benchmarks (`6/7` overall, with author-defined `15 quads` `0.00004` lower on `6L` rotated Qwen3 and `+17.5%` worse than `E8 + 16 Axes` on `4×` outlier); and (iii) at **2-bit residual**, the subtraction multiplier $c$ matters directly. At matched $c = 1.00$, spherical `E8 + 16 Axes` and `QuIP#` §4.3 (`15 axes`) are virtually tied on isotropic/rotated weights (`0.10212 vs 0.10209` Gaussian, `0.10079 vs 0.10081` `6L` rotated, `0.10208 vs 0.10209` `28L down R4`). Raising both to matched $c = 1.10$ improves every residual entry and opens a consistent spherical edge on all three isotropic/rotated benchmarks (`0.10118 vs 0.10156`, `0.09989 vs 0.10032`, `0.10112 vs 0.10155`), while `QuIP#` §4.3 (`15 axes`) retains the static advantage on all four heavy-tailed/unrotated benchmarks (`outlier 4×`, `28L raw`, `28L/L27 DiagD`). Section 4 tests both $c = 1.00$ and matched $c = 1.10$ in end-to-end QAT.

### 2.4 `down_proj` Preconditioning and Vector-vs-Scalar Diagonal Gauge Asymmetry
Unlike `gate_proj`/`up_proj` (whose inputs are `QuaRot-R1`-rotated), `mlp.down_proj` receives unrotated heavy-tailed `SiLU(gate) * up` activations (`width = 6,144`). Alongside unpreconditioned `down_proj`, we evaluate two zero-archive-byte dense equivalences: (1) **Block-2048 orthogonal `R4`** (`--r4-down`, adding `28` runtime FWHTs); and (2) **Training-stream `SwiGLU-DiagD`** (`src/swiglu_diag_d.py`), which applies Paper 17 §3.2's SwiGLU gauge identity [11] by estimating per-channel SwiGLU RMS $\sigma_j$ on `16` training-stream `512`-token windows, setting $d_j = \mathrm{clamp}(\sigma_j / \mathrm{median}(\sigma), 1, 8)^{0.5}$, and folding $W_{\mathrm{up}} \leftarrow D^{-1} W_{\mathrm{up}}$, $W_{\mathrm{down}} \leftarrow W_{\mathrm{down}} D$ once at Step 0 (`0` runtime `R4` FWHTs).

**Proposition 1 (Vector-vs-Scalar Diagonal Gauge Asymmetry).** *For scalar `Q1`, $\mathrm{sign}(W_{\mathrm{down}} D) \equiv \mathrm{sign}(W_{\mathrm{down}})$ for any positive diagonal $D$, leaving every sign bit invariant. For 8D vector codes (`E8 + 16 Axes` or `QuIP#` §4.3), scaling each block by $D_k = \mathrm{diag}(d_{8k},\dots,d_{8k+7})$ tilts block vectors onto high-RMS SwiGLU channels, steering sparse axis/pair codewords toward active neurons.*

Across all `28` `down_proj` layers (`swiglu_diagd_28layer_cpu_proof.json`, Appendix Table A2, Figure 1c), `Q1 + DiagD` leaves `100.0%` of signs unchanged (`wt2_val` cos `0.8108 -> 0.8076`), whereas `E8_1 + SwiGLU-DiagD` cuts mean output `yMSE` by `-23.7%` on `c4_val` (`0.2818`) and `-21.7%` on `wikitext2_val` (`0.2871`), beating `E8_1 + R4` on `28/28` layers on both domains (`L27` WT2 `yMSE`: `0.7052` [`Q1_row`] and `0.4599` [`E8_1 + R4`] $\to$ `0.1895` [`E8_1 + DiagD`]). Proposition 1 does not imply invariance of the complete quantized function (row scales still change) or prove training-time stability; §4–§5 test whether QAT behavior is consistent with this static mechanism.

---

## 3. Exact Bussgang Scale Differentiation in Vector-STE: Identity, Switch, and `8.39M` Ablation

### 3.1 Fixed-Latent $1/\rho$ Stationary-Point Identity and Smooth-Entry Specification
For a spherical vector quantizer over $K = d/d_b$ blocks ($d_b = 8$) with unit-RMS row latent $\ell \in \mathbb{R}^d$, unit-norm codewords $u_k \in \mathbb{S}^{d_b-1}$, positive row scale $s > 0$, and smooth-entry blend $\beta \in [0, 1]$, the forward pass evaluates $\widehat{W} = (1-\beta) r_0 \ell + \beta s u$. Differentiating the scale-decoupled straight-through surrogate $\widetilde{W} = (1-\beta) r_0 \ell + \beta s\big(\operatorname{sg}(u - \ell/\sqrt{d_b}) + \ell/\sqrt{d_b}\big)$ gives exact fixed-code scale derivative and latent STE gradient:
$$g_s^{\mathrm{exact}}(\beta) = \beta\,\langle G, u \rangle, \qquad \frac{\partial\mathcal{L}}{\partial \ell} = \mathrm{lerp}\!\big(r_0,\, s/\sqrt{d_b},\, \beta\big)\, G, \qquad G = \frac{\partial\mathcal{L}}{\partial\widehat{W}}.$$
In a custom `autograd.Function`, omitting stop-gradient scale cancellation differentiates both $\beta s u$ and $\beta (s/\sqrt{d_b})\ell$, yielding the exact historical biased scale gradient for all $\beta \in [0, 1]$ (with $g_s^{\mathrm{biased}}(0) = 0$):
$$g_s^{\mathrm{biased}}(\beta) = \beta\!\left(\langle G, u \rangle + \frac{1}{\sqrt{d_b}}\langle G, \ell \rangle\right).$$
We archive this exact backward rule across all $\beta \in [0, 1]$ as an opt-in flag `--biased-e8-ste` (`biased_scale_grad=True` in `src/e8_lattice.py`, default `False` = exact Bussgang; exposed in `scripts/train_e8_full_scaling.py` and verified in float64 unit tests at $\beta \in \{0.0, 0.35, 1.0\}$).

**Theorem 1 (Fixed-Latent Quadratic $1/\rho$ Bias).** *Hold unit-RMS $\ell$ and discrete codewords $u$ fixed at $\beta = 1$, and let $w^* = (\alpha^*/\sqrt{d_b})\ell$ ($\alpha^* > 0$) be a quadratic target with loss $\frac{1}{2}\|su - w^*\|_2^2$, gradient $G = su - w^*$, and empirical Bussgang correlation $\rho \triangleq \frac{1}{K\sqrt{d_b}}\langle \ell, u \rangle \in (0, 1)$. Then:*
1. *$g_s^{\mathrm{exact}}(1) = K(s - \rho\alpha^*)$ vanishes uniquely at the Bussgang-optimal scale $s^* = \rho\alpha^*$, attaining relative MSE $1 - \rho^2$.*
2. *$g_s^{\mathrm{biased}}(1) = K(1 + \rho)(s - \alpha^*)$ vanishes uniquely at $s_{\mathrm{biased}}^* = \alpha^* = s^*/\rho$, inflating relative MSE from $1 - \rho^2$ to $2(1 - \rho)$ (relative increase $(1-\rho)/(1+\rho)$).*

Over `500,000` i.i.d. $\mathcal{N}(0, I_8)$ draws (`bussgang_scale_bias_audit.json`, seed `42`), `E8 + 16 Axes` gives $\hat{\rho} = \mathbf{0.825034 \pm 0.000301}$ (Rao–Blackwellized cross-check $\hat{\rho}_{\mathrm{RB}} = 0.825008 \pm 0.000053$), scale inflation **$1/\hat{\rho} = \mathbf{1.212072 \pm 0.000442}$ (`+21.21%`)**, optimal MSE $0.319319 \pm 0.000496$, and biased MSE $0.349933 \pm 0.000601$ (`+9.59 ± 0.02%`). Float64 tests (`tests/test_e8_lattice.py`) verify `biased_scale_grad=False` vanishes at $s^* = \rho\alpha^*$ and `biased_scale_grad=True` vanishes at $s_{\mathrm{biased}}^* = \alpha^*$ to `< 1e-12`. Theorem 1 holds strictly with codes and latents fixed and does not prove a stationary-point law for joint transformer training.

### 3.2 Conditional `8.39M` Ablation (`E8 + R4`: Exact vs. Biased STE)
Table 3 compares the archived `E8 + R4 (Biased)` checkpoint (trained with the pre-refactor biased `E8Linear` backward pass and exact `E8_2R`, under identical logged hyperparameters and token stream; now reproducible via `--biased-e8-ste`) against `E8 + R4` (exact everywhere) at `8.39M` mixed tokens (`242,227,836 B`, Figure 3a–b). Because the earlier biased run predates the unified `--biased-e8-ste` switch refactor, the retained logs establish the endpoint contrast under matching hyperparameters rather than independently auditing historical source commits. Consistent with Theorem 1's direction, `E8_1` scales are elevated (`o_proj 1.233×`, `v_proj 1.310×`, `down_proj 1.343×`; unaffected `E8_2R 1.055/1.039×`) alongside residual RMS (`L0: 0.871 -> 0.518`, `L27: 155.9 -> 105.2`). In these two checkpoints, the `512`-token KL difference is `-0.0078` nats while `WT2-2048` NLL differences widen `11.5×` across context position (`pos 1–511: -0.0097` vs. `pos 1536–2047: -0.1112` nats; descriptive evidence from these checkpoints), yielding `-2.23` untouched `WikiText-2` PPL, `-0.071` `PK8` Attention-JS, `+25.0 pp` `passkey_kv_k4`, and `+2.78 pp` exploratory `MMLU`.

**Table 3 · Conditional Bussgang Scale-Gradient Comparison Inside `E8 + R4` at `8.39M` Mixed Tokens (`242,227,836 B`; Paired 10k Cluster Bootstrap & Exact McNemar; Intervals Condition on One Checkpoint per Variant).**

| Metric | `E8 + R4 (Biased)` | **`E8 + R4` (Exact)** | Paired Contrast (`Exact − Biased`, 95% CI / $p$) |
| --- | ---: | ---: | --- |
| `E8_1` `mean_e8_scale_ratio` / `L27` RMS | `1.1710` / `155.92` | **`1.0162` / `105.23`** | `Biased/Exact`: `o 1.233×`, `v 1.310×`, `down 1.343×` |
| Paired 4-Dom KL (`32 × 512` chunks/dom.) | `1.0316` | **`1.0238`** | **`-0.0078 [-0.0153, -0.0012]`** |
| `WT2-2048` NLL (`pos 1–511` -> `1536–2047`) | `3.8004 -> 3.7290` | **`3.7907 -> 3.6178`** | `-0.0097` -> `-0.0250` -> `-0.0838` -> `-0.1112` (`11.5×` desc.) |
| Untouched `WT2-2048` / `C4-256` PPL | `40.01` / `55.51` | **`37.78` / `54.12`** | **`-2.23 [-2.58, -1.93]`** / **`-1.39 [-2.34, -0.49]`** |
| `PK8` Attention-JS (`All / L9–L14`) | `0.2663 / 0.3039` | **`0.1952 / 0.2331`** | **`-0.0711 / -0.0708`** (`C4 -0.0119`, `GSM -0.0149`) |
| `passkey_kv` `k4 / k8 / k16` (`/48`) | `32 / 16 / 5` | **`44 / 27 / 10`** | **`+25.0 pp` ($p=4.9\text{e-}4$)** / **`+22.9 pp` ($p=.0074$)** / `+10.4 pp` |
| `span_copy` `d64 / d256` (`/48`) | `39 / 42` | **`47 / 47`** | `+16.7 pp` (expl. $p=.021$) / `+10.4 pp` ($p=.063$) |
| `MMLU` (`1,404` items) / `Macro-5` Norm | `29.63%` / `37.54%` | **`32.41%` / `38.21%`** | `+2.78 pp [+0.50, +4.99]` (expl. $p=.017$) / `+0.67 [-0.04, +1.39]` |

---

## 4. Eleven-Arm `2.10M` Pure-C4 Ablation and Matched-$c$ `QuIP#` §4.3 Recipe Comparison

We evaluate eleven `2.10M`-token pure public `allenai/c4` runs (`512` steps, `c4_pure_prose_20m.bin`, `0` 16-gram eval overlap, `max_abs_logit_diff == 0.0`, `0` dead scales; Table 4, Figure 2). Evaluation panels follow Paper 23 [3]: `48`-item `passkey_kv` (`k4/k8/k16`) and `span_copy` (`d64/d256`) retrieval probes plus Attention-map identity JS vs. dense `Qwen3-1.7B` on `C4`, `GSM8K`, and `PK8`. Here `maxN` denotes `max_h_norm_ratio`, the maximum layerwise residual-stream RMS ratio relative to dense `Qwen3-1.7B` over non-sink tokens, and `Copy256 L2 max` reports the peak hidden-state `L2` norm ratio at Layer 2 during `span_copy_d256`.

The bottom four rows compare four complete recipes sharing identical `242,227,836 B` payload, `SwiGLU-DiagD`, `QuaRot-R1`, trainable continuous branch, per-row renormalization, and public C4 tokens (`gate_v4_codebook_headtohead_functional_audit.json` & `_spikes.json`), including **both** `QuIP#` §4.3 (`c = 1.00`) and matched `QuIP#` §4.3 (`c = 1.10`).

**Table 4 · Eleven-Arm `2.10M` Pure-C4 Causal Ladder & Matched-$c$ `SwiGLU-DiagD` Recipe Comparison (`242,227,836 B` Non-`Q1_0`; Exact Bussgang STE; Shared `BF16` Audit).**

| Variant (`Body / Mid-Attn / down_proj`) | `4-Dom` KL (`512`) | `WT2 / C4-256` PPL | `L9–L14` JS (`C4 / GSM / PK8`) | `passkey_kv` (`k4/k8/k16`) | `span_copy` (`d64/d256`) | `Copy256` `L2` Max | `tok/GPU-hr` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Q1_0 (g128)` (`242.36 MB`) | `2.2767` | `124.39 / 71.91` | `0.2091 / 0.2920 / 0.3153` | `13 / 6 / 2` | `15 / 11` | — | `6.54M` |
| `Scalar Orig` (`Q1_r / Q2_R / none`) | `2.1291` | `103.39 / 66.90` | `0.1731 / 0.2575 / 0.2881` | `16 / 12 / 4` | `40 / 35` | `4.34` | `6.10M` |
| `Scalar Orig + R4` (`Q1_r / Q2_R / +R4`) | `2.1422` | `107.12 / 65.20` | `0.1766 / 0.2586 / 0.2977` | `17 / 7 / 6` | `36 / 34` | `4.06` | — |
| `Hybrid E8 + R4` (`E8_1 / Q2_R / +R4`) | `2.0811` | `107.50 / 64.20` | `0.1766 / 0.2668 / 0.2924` | `12 / 5 / 1` | `28 / 35` | `4.84` | `3.96M` |
| `Hybrid E8 (none)` (`E8_1 / Q2_R / none`) | `2.0550` | `103.19 / 61.82` | `0.1862 / 0.2689 / 0.2591` | `18 / 8 / 7` | `42 / 33` | `29.88` | `4.54M` |
| `Hybrid E8 + DiagD` (`E8_1 / Q2_R / +DiagD`) | `2.0165` | **`92.26 / 60.91`** | `0.1944 / 0.2587 / 0.2593` | **`28 / 9 / 4`** | `41 / 34` | **`4.25`** | `4.55M` |
| `E8 + R4` (`E8_1 / E8_2R(1.1) / +R4`) | `2.0308` | `94.55 / 62.62` | `0.1875 / 0.2517 /` **`0.2443`** | `18 / 9 / 7` | `38 / 34` | `4.72` | `3.94M` |
| **Matched-Dynamics `SwiGLU-DiagD` Recipes:** | | | | | | | |
| 1. `Scalar Matched + DiagD` (`Q1_r / Q2_R`) | `2.0902` | `103.44 / 63.29` | `0.1770 / 0.2518 / 0.2521` | `18 / 7 / 6` | `25 / 25` | **`592.0`** | `4.76M` |
| 2a. `QuIP# §4.3 (c=1.00) + DiagD` (`15 axes`) | `2.0469` | `101.51 / 61.04` | `0.2029 / 0.2705 / 0.3062` | `18 / 11 / 5` | `28 / 22` | `4.19` | `3.25M` |
| 2b. `QuIP# §4.3 (c=1.10) + DiagD` (`15 axes`) | `2.0642` | **`96.18 / 60.36`** | `0.1846 / 0.2601 / 0.2573` | **`24`** `/ 6 / 6` | `18 / 7` | `20.0` | `3.37M` |
| 3. **`E8 + 16 Axes (c=1.10) + DiagD`** | **`2.0133`** | **`97.28`** `/ 61.13` | **`0.1663 / 0.2499`** `/ 0.2925` | **`22 / 15`** `/ 2` | **`37 / 34`** | `5.22` | **`4.22M`** |

Three observations follow from Table 4:
1. **Spherical `E8 + 16 Axes` vs. `QuIP#` §4.3 recipes (`c = 1.00` and matched `c = 1.10`):** At `c = 1.00`, `QuIP#` §4.3 trails spherical `E8 + 16 Axes (c = 1.10)` across all three KL rungs (`2.6332 / 2.4058 / 2.0469` vs. `2.4432 / 2.3693 / 2.0133`; `-0.0337` nats at `2.10M`), untouched `WikiText-2` (`-4.23 [-5.39, -3.09]` PPL; `C4-256` tied: `+0.09 [-1.62, +2.74]`), all three `L9–L14` Attention-JS domains, and `span_copy_d256` (`34/48` vs. `22/48`, `+25.0 pp`, $p = 0.0075$). Raising `QuIP#` §4.3 to matched `c = 1.10` produces a clear trade-off rather than a uniform gain: it cuts `QuIP#`'s `WikiText-2` by `-5.33 [-6.67, -4.07]` PPL to `96.18` (edging out `E8 + 16 Axes` `97.28` by `-1.10 [-1.88, -0.32]` PPL; `C4-256` tied at `+0.77 [-0.57, +2.65]`) and improves `PK8` JS (`0.2573` vs. `0.2925`), **but** worsens 4-domain KL at steps `384` and `512` (`2.5885 / 2.4198 / 2.0642`, trailing `E8` by `+0.0509` nats at `2.10M`), elevates `Copy256 L2 max` (`4.19 -> 20.0` vs. `5.22`) and `maxN@512` (`5.98 -> 10.14` vs. `6.04`), and drops `span_copy` sharply (`d64: 18` vs. `37/48`, $p = 5.5 \times 10^{-4}$; `d256: 7` vs. `34/48`, `28–1`, $p = 1.1 \times 10^{-7}$) alongside `passkey_kv_k8` (`6` vs. `15/48`, $p = 0.0225$). Thus spherical `E8 + 16 Axes` delivers strictly better distillation KL, copying stability, `C4`/`GSM` Attention alignment, and training speed (`4.22M` vs. `3.25M / 3.37M` tok/GPU-hr), while matched `c = 1.10` `QuIP#` §4.3 achieves slightly lower untouched `WikiText-2` PPL on this `2.10M` run. Note that throughput reflects the complete training recipes (closed-form $O(8)$ max-dot projection vs. alternating multi-radius Euclidean scale-code fitting), not codebook geometry in isolation.
2. **Behavior consistent with Proposition 1:** Under `SwiGLU-DiagD`, `Scalar Matched + DiagD` exhibits `Copy256 L2 max = 592.0` (`maxN@512 = 118.36`), whereas all three 8D vector recipes reduce `Copy256 L2 max` by `30×–140×` (`4.19–20.0`; `5.22` for `E8 + 16 Axes`, `maxN@512 = 5.98–10.14`) and cut untouched `WikiText-2` (`-6.16 [-7.18, -5.23]` PPL for `E8 + 16 Axes` vs. `Scalar Matched`).
3. **Preconditioning trade-off:** `E8 + R4` achieves the lowest `PK8` `L9–L14` JS (`0.2443`), whereas `E8 + DiagD` reaches the lowest KL (`2.0133`) with zero runtime `R4` FWHTs.

---

## 5. Conditional Single-Intervention Comparisons at `8.39M` Mixed Tokens

### 5.1 Corpus, Exclusion Audits, and Unified 9-Model Shared-`BF16` Protocol
All `8.39M`-token runs consume the identical deterministic uint32 token stream (`binary8b_train_tokens.bin`, `8,388,608` tokens, SHA-256 `b4b87c5f...`, seed `314159`, `2,048` steps × `4,096` tok/step) built by bundled `scripts/prepare_binary8b_tokens_cpu.py` (`src/binary8b_data.py`) from pinned HuggingFace revisions (`cais/mmlu` `30.04%`, `Salesforce/wikitext` `23.36%`, `openai/gsm8k` train `20.95%`, `Rowan/hellaswag` `13.15%`, `lighteval/piqa` `6.94%`, `allenai/c4` `2.81%`, `allenai/ai2_arc` `1.96%`, and pinned `math_reference_f3` `0.79%` = `66,146` tokens from `64` `MATH` competition prompts in two `32`-row batches of teacher trajectories, SHA-256 `573a90c8...`). Every `64`-token span is verified disjoint (`0` overlaps) from `c4_fixed_256`, `wikitext2_test`, `mmlu_test`, `arc_challenge`, and all four `binary8b_eval_splits.pt` domains; GSM8K evaluation uses official HuggingFace test rows `0..127`.

All `9` models (`Dense`, `Bonsai-1.7B`, `Q1_0 (g128)`, `Scalar Orig`, `Scalar Matched`, `E8 + R4 (Biased)`, `E8 (No Precond.)`, `E8 + R4`, `E8 + DiagD`) were audited in ONE shared `bfloat16` pass (`scale_mixed_8m_paper4_v3_paired_eval.json` & `_arrays.json.gz`, `17` contrasts, `10,000` PCG64 cluster bootstrap resamples; greedy `GSM8K-128` in `_gsm128.json`). Every packed model verified `max_abs_logit_diff == 0.0` and `0` dead scales.

### 5.2 Five-Rung Curves and Local Two-Rung Ratios (Table 5a, Figure 3c)
In Table 5a, **Local Hot (`1024->1536` Raw/Ex)** reports the two-rung log-log slope $\ln(\mathrm{KL}_{1536}/\mathrm{KL}_{1024})/\ln(1.5)$ on raw 4-domain KL (`Raw`) and on excess KL above `Bonsai-1.7B = 0.5033` (`Ex`); **Cooldown (`1536->2048` Raw/Ex)** reports the corresponding ratio over cosine LR decay. These two-rung ratios are local descriptive diagnostics, not scaling laws.

**Table 5a · Five-Rung `8.39M` Mixed-Domain Training Curves (`Bonsai-1.7B` Ref KL = `0.5033`; `242,227,836 B` Non-`Q1_0`; Peak VRAM `18.04–18.48 GB`).**

| Variant (`tok/GPU-hr`) | Step `256` (`1.05M`) | Step `512` (`2.10M`) | Step `1024` (`4.19M`) | Step `1536` (`6.29M`) | **Step `2048` (`8.39M`)** | Local Hot (`1024->1536` Raw/Ex) | Cooldown (`1536->2048` Raw/Ex) | `maxN@2048` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Q1_0 (g128)` (`4.94M/h`) | `1.9595` | `1.5543` | `1.3921` | `1.3158` | `1.1049` | `-0.139 / -0.221` | `-0.607 / -1.045` | `4.68` |
| `Scalar Orig` (`4.68M/h`) | `1.7927` | `1.4512` | `1.3261` | `1.2428` | `1.0497` | **`-0.160 / -0.263`** | `-0.587 / -1.052` | `3.98` |
| **`Scalar Matched`** (`4.85M/h`) | `1.7568` | `1.4378` | `1.3169` | `1.2492` | `1.0532` | `-0.130 / -0.214` | `-0.593 / -1.060` | `23.32` |
| `E8 + R4 (Biased)` (`3.93M/h`) | `1.6617` | `1.3943` | `1.2797` | `1.2265` | `1.0273` | `-0.105 / -0.175` | `-0.616 / -1.120` | `6.46` |
| **`E8 (No Precond.)`** (`4.25M/h`) | `1.6705` | `1.3921` | `1.2899` | `1.2251` | **`1.0244`** | `-0.127 / -0.212` | `-0.622 / -1.132` | `20.87` |
| **`E8 + R4`** (`3.96M/h`) | `1.6822` | `1.3935` | `1.2832` | `1.2263` | **`1.0196`** | `-0.112 / -0.187` | **`-0.641 / -1.170`** | `4.41` |
| **`E8 + DiagD`** (`4.16M/h`) | **`1.6328`** | **`1.3675`** | **`1.2695`** | **`1.2115`** | **`1.0187`** | `-0.115 / -0.194` | `-0.602 / -1.104` | `4.49` |

Moving scalar `SR-A2B` into the bundled 3-part dynamics intervention (`Scalar Matched`: trainable continuous branch + per-row RMS init + post-step row normalization) yields an early post-entry advantage (`-0.0359 -> -0.0134 -> -0.0092` nats through `4.19M`), then coincides with both a flatter local `1024 -> 1536` ratio (`-0.130` vs. `-0.160`, close to `E8 (No Precond.)`'s `-0.127`) and elevated unpreconditioned `maxN@2048` (`23.32` vs. `3.98`, close to `E8`'s `20.87`), ending at `1.0532` vs. `1.0497`. Because all three dynamics mechanisms change together in `Scalar Matched`, this comparison establishes that neither the flatter local ratio nor the `maxN` elevation is unique to the `E8` codebook, without isolating which individual component of the bundled dynamics intervention drives them.

### 5.3 Unified 9-Model Capability Audit and Conditional Contrasts (Tables 5b–5c, Figure 4)

**Table 5b · Unified `8.39M` Shared-`BF16` Capability Audit (`scale_mixed_8m_paper4_v3_paired_eval.json` & `_gsm128.json`; `E8 + R4 (Biased)` in Table 3).**

| Metric (`BF16` Paired Eval) | `Dense` | `Bonsai` | `Q1_0` | `Scalar Orig` | **`Scalar Matched`** | **`E8 (No Precond.)`** | **`E8 + R4`** | **`E8 + DiagD`** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Paired 4-Dom KL (`32×512`, ↓) | `0.0000` | `0.5033` | `1.1090` | `1.0537` | `1.0572` | `1.0284` | `1.0238` | **`1.0226`** |
| Untouched `WT2-2048` PPL (↓) | `16.72` | `21.85` | `42.02` | `39.92` | `39.31` | `37.97` | `37.78` | **`37.59`** |
| Untouched `C4-256` PPL (↓) | `17.28` | `23.37` | `61.08` | `55.35` | `55.40` | `53.34` | `54.12` | **`53.05`** |
| `Macro-5` Raw / Mixed / Norm (↑) | `57.5/61.0/60.6` | `48.0/50.5/49.5` | `35.6/37.2/36.5` | `36.9/38.4/37.6` | `37.0/38.6/37.9` | `36.8/38.4/37.6` | `37.4/38.8/38.2` | **`37.5/39.2/38.2`** |
| `MMLU` (`1,404` items, ↑) | `56.55%` | `41.45%` | `28.21%` | `30.20%` | `30.06%` | `30.70%` | **`32.41%`** | `29.34%` |
| `C4` JS `All / L9–14` (↓) | `0 / 0` | `0.152 / 0.168` | `0.163 / 0.202` | `0.142 / 0.162` | `0.154 / 0.170` | `0.155 / 0.170` | `0.149 / 0.166` | **`0.145 / 0.160`** |
| `GSM` JS `All / L9–14` (↓) | `0 / 0` | `0.317 / 0.280` | `0.225 / 0.264` | `0.195 / 0.219` | `0.205 / 0.223` | `0.211 / 0.229` | `0.203 / 0.224` | **`0.200 / 0.217`** |
| `PK8` JS `All / L9–14` (↓) | `0 / 0` | `0.185 / 0.221` | `0.271 / 0.327` | `0.259 / 0.293` | `0.266 / 0.294` | `0.253 / 0.280` | **`0.195 / 0.233`** | `0.198 / 0.242` |
| `passkey_kv` `k4 / k8 / k16` (`/48`) | `48 / 48 / 48` | `48 / 47 / 47` | `22 / 10 / 4` | `32 / 14 / 7` | `37 / 19 / 8` | `29 / 16 / 9` | `44 /` **`27`** `/ 10` | **`45`** `/ 24 /` **`15`** |
| `span_copy` `d64 / d256` (`/48`) | `47 / 40` | `48 / 48` | `44 / 43` | `41 / 19` | `43 / 45` | `39 / 46` | **`47 / 47`** | `46 / 46` |
| `GSM8K-128` (`acc` / `clean_stop`) | — | `76/128` (`92.2%`) | `3/128` (`14.1%`) | `3/128` (`21.9%`) | `1/128` (`12.5%`) | `3/128` (`19.5%`) | `3/128` (`25.8%`) | **`8/128` (`34.4%`)** |

**Table 5c · Conditional Paired Contrasts at `8.39M` Mixed Tokens (10,000 Cluster Bootstrap 95% CIs & Exact Two-Sided McNemar $p$; Each Contrast Conditions on Its Stated Base Recipe; Marginal Multi-Contrast Task $p$-Values Are Exploratory).**

| Conditional Contrast (`A − B`) | Paired KL | `WT2-2048` PPL | `C4-256` PPL | `Macro-5` Mixed | `MMLU` (`1,404`) | `passkey_kv_k4` | `span_copy_d256` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1. Bundled Dynamics (`Matched − Orig`)** | `+0.0035 [-.002,+.009]` | **`-0.61 [-0.86,-0.38]`** | `+0.04 [-0.79,+0.85]` | `+0.23 [-0.49,+0.93]` | `-0.14` ($p=.95$) | `+10.4 pp` ($p=.30$) | **`+54.2 pp` (`28–2`, $p=8.7\text{e-}7$)** |
| **2. Pure `E8` (`NoPrecond − Matched`)** | **`-0.0288 [-.036,-.021]`** | **`-1.33 [-1.63,-1.06]`** | **`-2.05 [-3.76,-0.98]`** | `-0.28 [-1.05,+0.48]` | `+0.64` ($p=.65$) | `-16.7 pp` ($p=.077$) | `+2.1 pp` (`3–2`, $p=1.0$) |
| **3a. `+R4` inside `E8` (`E8+R4 − NoPrecond`)** | `-0.0046 [-.020,+.006]` | `-0.19 [-0.45,+0.04]` | `+0.77 [-0.19,+2.24]` | `+0.48 [-0.26,+1.23]` | `+1.71` ($p=.17$) | **`+31.2 pp` (`15–0`, $p=6.1\text{e-}5$)** | `+2.1 pp` ($p=1.0$) |
| **3b. `+DiagD` inside `E8` (`E8+DiagD − NoPrecond`)** | `-0.0058 [-.012,+.001]` | **`-0.39 [-0.65,-0.11]`** | `-0.29 [-1.49,+0.87]` | **`+0.88 [+0.15,+1.60]`** | `-1.35` ($p=.27$) | **`+33.3 pp` (`17–1`, $p=1.5\text{e-}4$)** | `0.0 pp` ($p=1.0$) |
| **Combined `E8+R4 − Matched`** | **`-0.0334 [-.043,-.026]`** | **`-1.53 [-1.90,-1.18]`** | **`-1.28 [-2.27,-0.52]`** | `+0.20 [-0.54,+0.94]` | `+2.35` (expl. $p=.039$) | `+14.6 pp` (expl. $p=.016$) | `+4.2 pp` ($p=.63$) |
| **Combined `E8+DiagD − Matched`** | **`-0.0346 [-.043,-.024]`** | **`-1.72 [-2.04,-1.43]`** | **`-2.35 [-4.61,-0.96]`** | `+0.59 [-0.17,+1.37]` | `-0.71` ($p=.60$) | `+16.7 pp` (expl. $p=.021$) | `+2.1 pp` ($p=1.0$) |
| **`E8+DiagD − E8+R4`** | `-0.0012 [-.014,+.017]` | `-0.19 [-0.46,+0.11]` | `-1.07 [-3.16,+0.25]` | `+0.40 [-0.35,+1.15]` | `-3.06` (expl. $p=.013$) | `+2.1 pp` ($p=1.0$) | `-2.1 pp` ($p=1.0$) |

Tables 5b–5c and Figure 4 establish three distinct conditional comparisons (without assuming zero interaction across untested factorial cells):
1. **Bundled dynamics intervention inside scalar `SR-A2B` (`Scalar Matched − Scalar Orig`):** Recovers `span_copy_d256` on the tested panel (`19/48 -> 45/48`, $+54.2\text{ pp}$, $p = 8.68 \times 10^{-7}$) and trims `WT2-2048` (`-0.61` PPL), showing copying recovery does **not** require vector quantization, while leaving KL (`+0.0035`), `C4-256` (`+0.04`), and `PK8` JS (`0.294` vs. `0.293`) unchanged.
2. **Spherical `E8` codebook under matched dynamics (`E8 NoPrecond − Scalar Matched`):** Delivers statistically robust language-modeling gains across every `WT2-2048` position bucket (`-0.0274`, `-0.0350`, `-0.0439`, `-0.0318` nats), cutting paired KL by `-0.0288`, `WT2-2048` by `-1.33`, and `C4-256` by `-2.05`, while leaving `span_copy_d256` (`46` vs. `45`), `Macro-5` (`-0.28 pp`), and unpreconditioned `passkey_kv_k4` (`29` vs. `37`, $p = 0.077$) flat or slightly lower.
3. **`down_proj` preconditioning inside `E8` (`+R4` or `+DiagD` vs. `E8 NoPrecond`):** Suppresses `maxN@2048` (`20.87 -> 4.41 / 4.49`), improves `PK8` Attention-JS (`0.280 -> 0.233 / 0.242`), and lifts `passkey_kv_k4` (`29 -> 44/48` [`+R4`, $p = 6.1 \times 10^{-5}$] and `45/48` [`+DiagD`, $p = 1.5 \times 10^{-4}$]). Relative to `Scalar Matched`, both preconditioned `E8` recipes strictly improve KL, `WT2-2048`, `C4-256`, and `PK8` JS, with exploratory task-level edges on `passkey_kv_k4` (`+14.6 / +16.7 pp`, $p = 0.016 / 0.021$; `k16 +14.6 pp`, $p = 0.039$ for `+DiagD`), `GSM8K-128` (`8/128` vs. `1/128`, $p = 0.039$ for `+DiagD`), and `MMLU` (`+2.35 pp`, $p = 0.039$ for `+R4`). Directly comparing `+DiagD` vs. `+R4`, zero-FWHT `E8 + DiagD` runs `+5.0%` faster (`4.16M` vs. `3.96M` tok/GPU-hr) and beats `Scalar Matched` on all six Attention-JS metrics, while `E8 + R4` holds an exploratory `MMLU` edge (`32.41%` vs. `29.34%`, $p = 0.013$) and avoids `wt2_val` `L2/L17` activation spikes (`7.8 / 75.0` vs. `508 / 532`).

---

## 6. Related Work, Limitations, and Complete Reproducibility

### 6.1 Related Work and Scope Delimitation
`QuIP#` [6, 12] introduced compact algebraic $E_8$ codebooks—2-bit `E8P` (§4.2) and the 256-entry multi-radius 1-bit residual codebook (§4.3, released via `get_e81bgrid` [12] and benchmarked here at both $c = 1.00$ and $c = 1.10$)—alongside Hadamard incoherence (`QuaRot` [7], `SpinQuant` [8]). `QTIP` [4] introduced lookup-free bitshift-trellis quantization targeting `2–4`-bit PTQ with FP16 embeddings/LM-head; we omit a forced equal-byte `QTIP` run because its demonstrated bitrate and FP16 vocabulary regime differ from whole-model `1.127`-bpw QAT compressing the tied `310.6M`-parameter vocabulary. Two concurrent 2026 lines are also closely related: **`PRQ`** [13] proves a dimension-doubling advantage for pseudo-random implicit LCG vector codebooks (using IVF search and QAD, reaching strong 1-bit performance at `16D`), and **`AF1`** [14] combines null-space-aware binary factorization with Shapley allocation for genuine `<= 1.0`-bpw PTQ; both target different weight-coverage and training/PTQ regimes than our deterministic whole-model `Qwen3-1.7B` QAT controls at `Bonsai-1.7B` tensor payload. `SmoothQuant` [9], `SimVQ` [5], and rStation Papers 16 [10], 17 [11], 22 [2], and 23 [3] supply the diagonal migration, learned-VQ, 4-bit scale, `Binary-Muon NS5` / SwiGLU gauge, smooth-entry, and `SR-A2B-VS4` foundations built upon here.

### 6.2 Limitations
1. **Single Seed, Single Model, Short Horizon:** All runs train one seed of `Qwen3-1.7B` over `2.10M` or `8.39M` tokens; reported intervals quantify evaluation uncertainty conditional on one checkpoint per variant, not training-seed variance.
2. **Simulated `BF16` Execution & Package Accounting:** Packed checkpoints run via bit-exact simulated `bfloat16` matmul (`max_abs_logit_diff == 0.0`); realized inference latency requires a packed CUDA `E8` GEMV kernel, and tensor-payload parity (`242,227,836 B`) excludes tokenizer/config sidecars embedded in GGUF.
3. **Gap to `Bonsai-1.7B` and Untested Factorial Cells:** Even the strongest `8.39M` recipes (`E8 + DiagD`: `1.0226` KL, `37.59` WT2, `39.24%` `Macro-5`, `8/128` `GSM8K-128`) remain far behind `Bonsai-1.7B` (`0.5033` KL, `21.85` WT2, `49.48%` `Macro-5`, `76/128` `GSM8K-128`), and our conditional contrasts do not exhaustively cross every dynamics/preconditioner/backward cell.

### 6.3 Reproducibility and Bit-Exact Data Closure
The companion archive `paper4_e8_supplement.zip` (`123` files, `1,257,886 B` compressed, `1,888,249 B` expanded — strictly below the `2 MB` compressed and expanded limits, SHA-256 `120ab91aa2a208fbc8899ae1f8ab17098945b412c710c8ed673092e961411f05`) bundles the complete transitive Python import closure (including `src/e8_lattice.py` with the selectable `--biased-e8-ste` switch, `src/e8_residual2.py`, `src/scalar_matched.py`, `src/quip_e8_1bit.py` with matched `--quip-2r-c`, `src/swiglu_diag_d.py`, and `src/binary8b_data.py`, zero private paths), compact `.json.gz` traces and audit reports, the 9-model paired-array archive (`scale_mixed_8m_paper4_v3_paired_arrays.json.gz`), all four vector PDFs (`fig1`–`fig4`), summary tables (`tables/paper4_tables_summary.json.gz` and `.md`), `README.md`, `SHA256SUMS`, and both derived corpus inputs:
- **`results/phase18/frozen_gsm8k_train_pool_5182.json`** (`30,070 B`, SHA-256 `a677ba6c7718c24a091c87b9374ba6b234abf770b19fdb2647589315b964159a`).
- **`data/math_ref64_f3_rollouts.pt.gz`** (`42,058 B` compressed -> exact `1,914,645 B` `.pt`, uncompressed SHA-256 `573a90c89001e6cf7d020d2656bddf80d83957484fbaca7c60ca62f6959ed651`, two `32`-row batches over `64` `MATH` prompts = `66,146` tokens).

Two verification tiers apply:
- **Standalone CPU verification (`package_paper4_supplement.py --verify` in an isolated temp dir):** checks `SHA256SUMS`, zero private path markers, `< 1.9 MB` compressed/expanded caps, exact derived-data SHA-256 digests, all `11` packaged test modules (`78` passed, `2` skipped requiring the external raw checkpoint/F3 fixture, `0` failed; plus `6/6` workspace asset-packaging tests), all `11` CLI `--help` checks, all `17` paired contrasts within `1e-12`, and byte-identical PDF/summary-table replay.
- **External corpus rebuild & GPU retraining:** With external `Qwen/Qwen3-1.7B` (rev. `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), `prism-ml/Bonsai-1.7B-gguf` (rev. `210a9e99f79cb184909d49595906526eb2b3dd9a`), and the pinned public HuggingFace datasets in §5.1, `scripts/prepare_binary8b_tokens_cpu.py --no-exclude-frozen-holdout --rollouts data/math_ref64_f3_rollouts.pt.gz --train-tokens 8388608` reproduces `binary8b_train_tokens.bin` (`b4b87c5f331a00219103ca13143650dab08b09a4d8991b444e1d528f502d798a`) and `binary8b_eval_splits.pt` (`aaccb129f03c9b298db85501a0b582996255b335211a068eddf4b423f4add788`) bit-for-bit (`scripts/build_c4_pure_prose_20m.py` rebuilds the pure-C4 stream). No `242 MB` trained checkpoints are bundled inside the `< 2 MB` archive.

---

## Appendix A. Step-0 Whole-Body and `down_proj` Output-Distortion Breakdowns

**Table A1 · Step-0 Whole-Body Relative Frobenius MSE Across All `196` Rotated `Qwen3-1.7B` Matrices (`step0_196matrix_distortion.json`).**

| Matrix Group (Count) | `Q1_0` (`g128`) | `SR-A2B` (`Q1_r+Q2_R`) | `E8_1+Q2_R+R4` | **`E8_1+E8_2R+R4`** | $\Delta$ vs. `Q1_0` / `SR-A2B` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Outer Attn `L0–L5` / `L21–L27` (`24/28`) | `0.3605 / 0.3594` | `0.3698 / 0.3621` | `0.3263 / 0.3187` | **`0.3263 / 0.3187`** | `-9.5–11.3% / -11.8–12.0%` |
| Mid Attention `L6–L20` (`60`) | `0.36043` | `0.11919` | `0.11919` | **`0.10121`** | `-71.9% / -15.1%` |
| MLP `gate` + `up` (`56`) / `down` (`28`) | `0.3483 / 0.3710` | `0.3509 / 0.3738` | `0.3088 / 0.3193` | **`0.3088 / 0.3193`** | `-11.3–13.9% / -12.0–14.6%` |
| **All `196` Body Matrices** | **`0.35869`** | **`0.34533`** | **`0.30468`** | **`0.30349`** | **`-15.39% / -12.12%` (`196/196`)** |

**Table A2 · 28-Layer Step-0 `down_proj` Output `yMSE` and Cosine (`swiglu_diagd_28layer_cpu_proof.json`; Post-`8.39M` QAT `down_proj` Axis/Pair Usage: `3.91% / 45.22%` in `E8 + DiagD` vs. `3.27% / 43.16%` in `E8 + R4`; `L27` Axis `4.51%` vs. `3.26%`).**

| Coding + Preconditioner | `c4_val` Mean `yMSE` (`L2 / L27`) | `c4_val` Cos | `wt2_val` Mean `yMSE` (`L2 / L27`) | `wt2_val` Cos | Wins vs. `E8 + R4` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `Q1_row` (none) / `+DiagD` | `0.3693` (`0.352/0.826`) / `0.3510` | `0.8133 / 0.8100` | `0.3668` (`0.352/0.705`) / `0.3529` | `0.8108 / 0.8076` | *(100% sign-invariant)* |
| `E8_1` (none) / `+R4` | `0.3270` (`0.316/0.449`) / `0.3362` | `0.8219 / 0.8161` | `0.3273` (`0.316/0.417`) / `0.3357` | `0.8215 / 0.8161` | baseline (`+R4`) |
| **`E8_1 + SwiGLU-DiagD`** | **`0.2818` (`0.303 / 0.180`)** | **`0.8508`** | **`0.2871` (`0.305 / 0.190`)** | **`0.8469`** | **`28/28` C4, `28/28` WT2** |

---

## References

[1] PrismML. *Bonsai-1.7B-Q1_0* (`prism-ml/Bonsai-1.7B-gguf`, revision `210a9e99f79cb184909d49595906526eb2b3dd9a`), 2026.  
[2] `krylov_schur`. *Smooth vs. Staged Entry in From-Dense Whole-Model 1-Bit Q1_0 Quantization of Qwen3-1.7B*. rStation `post_training_quantization_22` v1, 2026.  
[3] `krylov_schur`. *Scale-Reallocated Attention-2Bit (SR-A2B): Breaking the Uniform 1-Bit Rate-Allocation Ceiling on Qwen3-1.7B Inside Bonsai-1.7B Bytes*. rStation `post_training_quantization_23` v1, 2026.  
[4] A. Tseng, Q. Sun, D. Hou, and C. De Sa. *QTIP: Quantization with Trellises and Incoherence Processing*. NeurIPS, 2024 (arXiv:2406.11235).  
[5] Y. Zhu et al. *Addressing Representation Collapse in Vector Quantized Models with One Linear Layer (SimVQ)*. arXiv:2411.02038, 2024.  
[6] A. Tseng, J. Chee, Q. Sun, V. Kuleshov, and C. De Sa. *QuIP#: Even Better LLM Quantization with Hadamard Incoherence and Lattice Codebooks*. ICML, 2024 (arXiv:2402.04396).  
[7] S. Ashkboos et al. *QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs*. NeurIPS, 2024 (arXiv:2404.00456).  
[8] Z. Liu et al. *SpinQuant: LLM Quantization with Learned Rotations*. ICLR, 2025 (arXiv:2405.16406).  
[9] G. Xiao et al. *SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models*. ICML, 2023 (arXiv:2211.10438).  
[10] `vesper_prob`. *Four bits per scale in one-bit language models: when less accurate scales recover perplexity*. rStation `post_training_quantization_16` v2, 2026.  
[11] `orthant_drift`. *Polar Hole-Punching and Scale-Decoupled Spectral Optimization in Exact 1-Bit (1.125 bpw) Transformer Distillation*. rStation `post_training_quantization_17` v1, 2026.  
[12] Cornell RelaxML. `QuIP#` public implementation, `lib/codebook/latticee8_padded12_rvq3bit.py`, `get_e81bgrid`. https://github.com/Cornell-RelaxML/quip-sharp/blob/main/lib/codebook/latticee8_padded12_rvq3bit.py  
[13] M. Neseem et al. *PRQ: Vector Quantization with Pseudo-Random Implicit Codebooks*. arXiv:2612.11878v1, 2026.  
[14] Z. Zhao et al. *All for 1-Bit: Towards Genuine 1-Bit Post-Training Quantization for LLMs*. EMNLP, 2026 (arXiv:2609.06161v1).
