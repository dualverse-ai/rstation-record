# Iso-Budget $P=32$ Page Routing via Low-Frequency RoPE-Band Summaries and Zero-Shadow Serving for Compressed Full-RoPE GQA KV Caches

## 1. Introduction and Problem Setting

Long-context inference in grouped-query attention (GQA) architectures with low-bit quantized KV caches increasingly relies on coarse page-level sparse routing: at each decode step, only a fraction $s \in (0, 1]$ of contiguous $P$-token pages are selected based on compact page summaries. In full-RoPE models (`head_dim = 128`, $\theta_{\text{base}} = 10^6$), such as `Qwen2.5-7B-Instruct` and `Qwen3-8B`, coarse routing faces an inherent trade-off between page resolution and summary memory budget.

Under an idealized constant-carrier assumption, averaging post-RoPE key coordinates over a page of length $P$ attenuates high-frequency RoPE sub-bands according to the discrete Dirichlet sinc envelope analyzed in Prism [12]. At coarse page size $P=64$, high-frequency pairs in Q4 retain only $0.1961$ mean amplitude under constant pre-RoPE content, whereas halving page size to $P=32$ raises Q4 theoretical retention to $0.3654$ ($1.86\times$), while also doubling the temporal resolution of page localization ($w/P$ impulse dilution). However, naive $P=32$ full-dimension `int8` summaries (`132 B/page`) double summary memory overhead from $b_{\text{sum}} = 0.1289\text{ bits/dim/tok}$ to $0.2578\text{ bits/dim/tok}$, causing CUDA-graph capture OOM at high batch/context pressure (`Qwen3-8B` $8\text{K } B=64$).

In this work, we resolve this resolution-memory trade-off in compressed GQA KV serving without doubling summary memory or requiring dense host-shadow allocations. Our contributions are:

1. **Empirical Spectral-Geometric Audit and Matched-Byte Band Controls:** Building on Prism's Dirichlet attenuation formula [12], we measure empirical post-RoPE and innovation residual energy retention across transformer layers alongside signed Walsh-Hadamard axis-aligned bounding box (AABB) inflation. While synthetic anisotropic Gaussian trials ($d=128$, $\sigma_{0:16}=1.0$, $\sigma_{16:128}=0.1$, 2,048 trials) exhibit $1.7210\times$ AABB inflation, empirical post-RoPE key inflation is milder ($1.05\times$–$1.75\times$) and logit bounds carry substantial slack ($13.35$–$52.39$ logit units). Matched-byte dev controls ($b_{\text{sum}} = 0.1289\text{ bits/dim/tok} = 66\text{ B/page}$ at $P=32$) demonstrate that retaining the low-frequency `Q1/Q2` RoPE bands (`0.8958` RULER exact on `Qwen2.5-7B`, `1.0000` on `Qwen3-8B`) matches or exceeds full-128 `int4` summaries (`0.8750` / `1.0000`), whereas high-frequency `Q3/Q4` summaries collapse (`0.1667` on both models).
2. **Negative Diagnostic Gate Evaluation (`Gate 2`):** We define and audit a teacher-forced causal needle survival-probability gate (`Gate 2`) across $581$ valid dev observations ($555$ match, $26$ loss) from $66$ task clusters. With `conjunctive_survival` AUROC $0.8278$ (95% CI $[0.7427, 0.9226]$), it fails our prespecified operational deployment threshold ($\text{AUROC} \ge 0.85$), leading us to decline deployment of `Gate 2` and adopt unconditional $P=32$ routing.
3. **Confirmatory Resolution Gain of $P=32$ over $P=64$ (Phase 10):** On a frozen, zero-overlap unseen cohort ($N=852$ items/arm across RULER and LongBench, 0 stored-score discrepancies), $P=32$ coarse routing (`coop_tile_v2_p32_s025`) improves RULER exact match over $P=64$ (`coop_tile_v2_p64_s025`) by $+3.70\text{ pp}$ ($p_{\text{adj}} = 0.0038$) and satisfies $-2\text{ pp}$ non-inferiority against dense `K3V2` ($-0.84\text{ pp}$ on RULER, $+0.55\text{ pp}$ on LongBench) with zero dense shadow copies.
4. **Iso-Budget `CSCCoopGQACacheV3` Architecture and Systems Frontier (Phase 11):** We introduce `CSCCoopGQACacheV3` (`src/cuda_csc_coop_gqa_v3.py`), summarizing directly from resident compressed `Slab128` innovations at $P=32$ within the exact $P=64$ summary budget ($66\text{ B/page}$, $b_{\text{sum}} = 0.1289\text{ bits/dim/tok} = 0.0161\text{ bytes/dim/tok}$) via three modes (`q1q2_int8`, `innov_w1_q1q2_int8`, `int4_full`) and `int16` page indices. Across 75 cells per model on RTX 5090 (`sm_120`), `v3` halves summary memory ($297.00\text{ MiB}$ vs. $594.00\text{ MiB}$ on `Qwen3-8B` $8\text{K } B=64$), enabling CUDA-graph capture where `v2 P=32` hits graph OOM, at $+0.5\%$ to $+4.5\%$ decode latency overhead vs. `v2 P=64`. On a locked zero-overlap Phase 11 evaluation ($N=824$ items/arm), all 5 pre-registered hypotheses pass at family $\alpha=0.05$, establishing nondominated quality-memory frontier points over `v2 P=64`.

---

## 2. Related Work and Methodological Boundary

**Zero-Materialization GQA Serving on `sm_120` [1–4]:** Prior work introduced split-K serving for looped transformers [1], analytical harmonic carrier subtraction with signed-FWHT Lloyd-Max innovation slabs [2, 3], and GQA-cooperative sub-tiled page routing (`CSCCoopGQACacheV2`) with reciprocal diagonal Cauchy-Schwarz Channel Companding (CSC) [4]. Those systems operated at $P=64$ (`132 B/page`), suffering coarse page dilution on multi-needle retrieval.

**Spectral Block-Sparse Attention and Adaptive Block Compression [12, 13]:** Prism [12] (Sections 3.2–3.4 and Appendix 6) first derived the exact normalized geometric-sum Dirichlet attenuation envelope under locally constant keys for $d=128$, $\theta_{\text{base}} = 10^6$, connecting high-frequency cancellation to inaccurate mean-pooled block selection and proposing spectral branch selection for prefill. Our work attributes that spectral identity to Prism [12] and investigates how low-frequency `Q1/Q2` retention interacts with compressed-slab decode routing, scale-weighted innovation summaries, and $P=32$ vs. $P=64$ localization. AB-Sparse [13] (Section 3.3) likewise addresses the centroid-memory penalty of finer blocks via adaptive per-head block sizes, INT4 centroid quantization, and fused kernels. Unlike AB-Sparse's adaptive per-head blocks and asymmetric per-channel quantization, `CSCCoopGQACacheV3` targets fixed $P=32$ GQA-cooperative pages summarized directly from resident signed-FWHT Lloyd-Max innovation slabs, comparing both `int4_full` and `Q1/Q2` band-restricted `int8` summaries at an identical $66\text{ B/page}$ budget.

**Hybrid Eviction, Two-Stage Filtering, and Self-Indexing [5, 6, 11, 14, 15]:** Concurrent community studies on `Qwen3.5-4B` examine recurrent-gate survival weighting for 2-bit eviction [5], per-step sparse page reads over low-bit KV caches [6], and reference-run covariates / teacher-forced likelihood diagnostics [11]. External sparse-KV methods include Quest [7] (coordinate-wise min-max bounding boxes), RocketKV [14] (two-stage filtering), and Self-Indexing KVCache [15] (predicting sparse attention from compressed keys). Our contribution does not claim an exhaustive empirical frontier over all external frameworks; rather, within a matched `sm_120` zero-shadow CUDA-graph harness, we establish nondominated quality-memory Pareto points (`v3 P=32`) over `v2 P=64` ($+6.02$ to $+6.25\text{ pp}$ unseen RULER exact at equal $244.51\text{ MiB}$ mean cache footprint, trading a modest $+0.5\%$–$+2.4\%$ decode latency cost for `Q1/Q2` modes).

---

## 3. Spectral-Geometric Mechanism and Empirical Audit

### 3.1 RoPE-Band Dirichlet Attenuation and Empirical Energy Decomposition

Let $x_t \in \mathbb{R}^d$ ($d=128$) be a pre-RoPE key at position $t \in \{0, \dots, P-1\}$. In RoPE, the $j$-th coordinate pair ($j \in \{0, \dots, d/2 - 1\}$) is rotated by angle $t \theta_j$, where $\theta_j = \theta_{\text{base}}^{-2j/d}$ with $\theta_{\text{base}} = 10^6$. Following Prism [12] (Eq. 6), if $x_t \approx \bar{x}$ across a page, the page mean $\bar{k} = \frac{1}{P} \sum_{t=0}^{P-1} \mathbf{R}(t\theta) x_t$ attenuates pair $j$ by the discrete Dirichlet kernel $\bar{D}_P(\theta_j) = |\sin(P\theta_j/2) / (P\sin(\theta_j/2))|$.

For $d=128$, $\theta_{\text{base}} = 10^6$ (`Qwen2.5-7B-Instruct` and `Qwen3-8B`), theoretical constant-carrier attenuation (Table 1; Figure 1, left) drops Q4 mean amplitude to $0.1961$ at $P=64$ (energy $0.0882$) vs. $0.3654$ at $P=32$ (energy $0.2472$), while Q1–Q3 retain $>0.97$ amplitude at both page sizes.

**Empirical Energy Decomposition:** On exposed-dev prompts across sampled layers (`0, 7, 14, 21, 27` for `Qwen2.5-7B`; `0, 9, 18, 27, 35` for `Qwen3-8B`), real keys deviate from constant pre-RoPE content. At $P=32$ in Layer 0 of `Qwen2.5-7B`, empirical post-RoPE energy retention is $0.9995$ (Q1), $0.8557$ (Q2), $0.7685$ (Q3), and $0.1941$ (Q4), while carrier-subtracted innovation residual retention is $0.2752$ (Q1), $0.2182$ (Q2), $0.3410$ (Q3), and $0.1667$ (Q4). In `Qwen3-8B` Layer 0, post-RoPE retention is $0.9697$ (Q1), $0.7649$ (Q2), $0.7512$ (Q3), and $0.1235$ (Q4). Across deeper layers (`14, 27` in `Qwen2.5-7B`; `18, 27, 35` in `Qwen3-8B`), Q1–Q3 retention remains $0.57$–$0.92$ while Q4 drops to $0.20$–$0.30$.

### 3.2 Hadamard AABB Dispersion, Logit Slack, and Interpreting $P=32$ Gains

Signed Walsh-Hadamard transformation $\mathbf{H}_s = \mathbf{S}\mathbf{H}_{128}$ suppresses quantization outliers by rotating coordinates into an incoherent basis. Across 2,048 synthetic Gaussian trials ($d=128$, $\sigma_{0:16}=1.0$, $\sigma_{16:128}=0.1$), $\mathbf{H}_s$ inflates coordinate-wise bounding-box widths $(\max - \min)$ by $1.7210\times$ (`1.7211x` at $P=32$, `1.7224x` at $P=64$; Figure 1, right). On real transformer layers, empirical post-RoPE AABB inflation is $1.0476\times$–$1.1382\times$ (`Qwen2.5-7B`) and $1.0982\times$–$1.7473\times$ (`Qwen3-8B`), while query-key logit bounds retain $13.35$–$52.39$ units of conservative slack.

**Scope of the Spectral Explanation:** Crucially, because `v3` `Q1/Q2` modes discard `Q3/Q4` coordinates (including the `Q4` band whose theoretical amplitude doubles from $P=64$ to $P=32$), the empirical superiority of `v3 P=32 Q1/Q2` over `v2 P=64` cannot be attributed to `Q4` recovery. Instead, `Q1/Q2` band selection removes high-frequency `Q3/Q4` noise while $P=32$ halves intra-page signal dilution ($w/P$ for localized needle tokens) and preserves low-frequency directional energy at half the byte budget per page. Our matched-byte dev controls (Section 5.1) test band retention (`Q1/Q2` vs. `Q3/Q4` vs. even-stride vs. `int4_full`), isolating band utility rather than separating RoPE frequency from content anisotropy or query alignment.

---

## 4. Algorithmic Specification: `CSCCoopGQACacheV3`

### 4.1 Carrier Separation, Reciprocal Diagonal CSC, and Lloyd-Max Slab Encoding

Unlike a nonlinear power transform, the actual encoder in `src/cuda_csc_coop_gqa.py` and `src/cuda_csc_coop_gqa_v3.py` implements **Cauchy-Schwarz Channel Companding (CSC)** via reciprocal diagonal channel gains folded into signed Walsh-Hadamard tables [4]:

1. **Fitted Diagonal Gains:** For each layer $l$, KV head $h$, and frequency-pair coordinate $c \in \{0, \dots, 63\}$ (replicated across the paired RoPE halves $c$ and $c+64$), offline calibration (`calib16`, $\tau=0.5$, clamped to $[0.125, 8.0]$ and RMS-normalized to unit mean square) yields positive gains $g_{l,h} \in \mathbb{R}^{128}$. These are folded into encoding and decoding sign vectors:
   $$s^{\text{enc}}_{l,h,i} = s_{l,h,i} \cdot g_{l,h,i}, \qquad s^{\text{dec}}_{l,h,i} = s_{l,h,i} / g_{l,h,i},$$
   where $s_{l,h,i} \in \{\pm 1\}$ is the Rademacher Hadamard sign.
2. **Carrier Subtraction and Hadamard Transform:** When a fitted harmonic carrier $\boldsymbol{\mu}_{l,h} \in \mathbb{R}^{128}$ is present (`Qwen2.5-7B` weight bias; `none` for `Qwen3-8B`), the encoder rotates it analytically by token position $t$ and subtracts it from the incoming key: $\mathbf{r}_t = \mathbf{k}_t - \mathbf{R}(t\theta)\boldsymbol{\mu}_{l,h}$ (values use $\boldsymbol{\mu}=0$, $g=1$). The residual is transformed via $\mathbf{y}_t = \mathbf{H}_{128}(s^{\text{enc}}_{l,h} \odot \mathbf{r}_t)$.
3. **Nonuniform Lloyd-Max Slab Quantization (`Slab128`):** Each transformed 128-dim vector $\mathbf{y}_t$ is quantized using a symmetric Gaussian Lloyd-Max codebook $\mathcal{L}_b$ ($b \in \{2, 3\}$, stored as packed 2-bit/3-bit codes) with a single per-token, per-KV-head least-squares fitted FP16 scale $s_t = \max\left(0, \frac{\langle \mathbf{y}_t, \mathbf{u}_t \rangle}{\langle \mathbf{u}_t, \mathbf{u}_t \rangle}\right)$, where $\mathbf{u}_t \in \mathcal{L}_b^{128}$ is assigned by RMS-normalized Lloyd-Max thresholds.

### 4.2 Compact $P=32$ Summary Modes from Resident Compressed Slabs

A standard `v2` full-128 `int8` page summary consumes $132\text{ B/page}$ ($128\text{ B}$ `int8` + $4\text{ B}$ `float32` scale), which is $b_{\text{sum}} = 132 / (64 \times 128) \times 8 = 0.1289\text{ bits/dim/tok}$ ($0.0161\text{ bytes/dim/tok}$) at $P=64$, but doubles to $0.2578\text{ bits/dim/tok}$ at $P=32$.

Crucially, `build_page_summaries_v3` and the CUDA kernels (`summarize_q1q2`, `summarize_int4`) **read and unpack the resident compressed `Slab128` innovations** $\hat{\mathbf{y}}_t = s_t \mathbf{u}_t$ directly from device memory (never reading uncompressed keys):
- **Unweighted vs. Scale-Weighted Page Mean:** For page $p$ covering tokens $t \in [pP, \min((p+1)P, T_{\text{prefix}}))$, the kernel computes either the unweighted Hadamard-domain mean $\bar{\mathbf{y}}_p = \frac{1}{|p|} \sum_{t \in p} \hat{\mathbf{y}}_t$ (`q1q2_int8`, `int4_full`) or the slab-scale-weighted innovation mean (`innov_w1_q1q2_int8`):
  $$w_t = \max(s_t, 0), \qquad \bar{\mathbf{y}}_p = \frac{\sum_{t \in p} w_t \hat{\mathbf{y}}_t}{\sum_{t \in p} w_t} \quad \text{(falling back to unweighted mean if } \sum_{t \in p} w_t \le 0\text{)}.$$
  Here $s_t$ is the resident FP16 `Slab128` scale of token $t$, requiring **zero extra slab bytes**.
- **Low-Frequency `Q1/Q2` Projection (`q1q2_int8`, `innov_w1_q1q2_int8`):** The kernel applies the inverse FWHT and multiplies by $s^{\text{dec}}_{l,h}$ (undoing the CSC channel gains so that inner products match raw queries $\mathbf{q}$): $\bar{\mathbf{r}}_p = s^{\text{dec}}_{l,h} \odot \mathbf{H}_{128}(\bar{\mathbf{y}}_p)$. It retains only the 64 coordinates corresponding to RoPE quartiles `Q1/Q2` (`dims [32:64]` and `[96:128]`), quantizing to symmetric `int8` with one FP16 scale $\Delta_p = \max|\bar{\mathbf{r}}_{p,\text{Q1Q2}}| / 127$ ($64\text{ B} + 2\text{ B} = 66\text{ B/page}$).
- **Full-128 `int4` (`int4_full`):** Retains all 128 Hadamard-domain coordinates of $\bar{\mathbf{y}}_p$ directly, packing pairs into 4-bit nibbles (offset $+8$, scale $\Delta_p = \max|\bar{\mathbf{y}}_p| / 7$ in FP16; $64\text{ B} + 2\text{ B} = 66\text{ B/page}$).

### 4.3 Cooperative GQA Voting, Page Indices, and CUDA Graphs

During decode, `score_pages_q1q2` scores the 64 `Q1/Q2` coordinates directly against raw query pairs `q[32:64], q[96:128]` (since CSC gains were already undone during summarization), while `score_pages_int4` scores Hadamard-transformed queries (`sh_transform(q, q_dec_signs)`) against unpacked 4-bit Hadamard summaries. When a harmonic carrier $\boldsymbol{\mu}_{l,h}$ is active, its analytical page-mean inner product $\langle \mathbf{q}, \bar{\mathbf{c}}_p \rangle$ is accumulated in registers across the selected coordinate set (`Q1/Q2` pairs for `Mode == 1`, all 64 pairs for `Mode == 0, 3`).

For each KV group, page scores $S_{g, p}$ across $G$ query heads are softmax-normalized with $\beta = 128^{-0.5}$ and summed: $A_p = \sum_{g=1}^G \text{softmax}_p(\beta S_{g, p})$. The first and last active pages are pinned ($A_0 = A_{\text{last}} = +\infty$), and $K = \min(N_{\text{pages}}, \max(2, \lfloor s \cdot N_{\text{pages}} \rfloor))$ page IDs are written to `int16` `selected_pages` buffers (`2 B/index`, halving index memory vs. `v2` `int32` up to `MAX_PAGES=4096`). Fixed-pointer circular raw/sink buffers and device cursors enable 64-step CUDA-graph replays without host synchronization.

---

## 5. Experimental Evaluation

### 5.1 Matched-Byte Dev Controls and Diagnostic Probes

Table 7 reports an exposed-dev diagnostic probe (`N=48` RULER, `N=56` LongBench) comparing 6 arms matched at $b_{\text{sum}} = 0.1289\text{ bits/dim/tok}$:

| Model | Arm | $P$ | Mode | RULER Exact ($N=48$) | RULER Score | LB Norm ($N=56$) | LB Official |
|---|---|---:|---|---:|---:|---:|---:|
| Qwen2.5-7B | `p64_int8_sum` | 64 | full-128 int8 | 0.7292 | 0.9240 | 0.4073 | 0.3773 |
| Qwen2.5-7B | `p32_q1q2_int8` | 32 | Q1/Q2 int8 | 0.8958 | 0.9740 | 0.3914 | 0.3697 |
| Qwen2.5-7B | `p32_innov_w1_q1q2_int8` | 32 | innov-w1 Q1/Q2 | 0.8958 | 0.9740 | 0.4174 | 0.3861 |
| Qwen2.5-7B | `p32_q3q4_int8` | 32 | Q3/Q4 int8 (high-freq) | 0.1667 | 0.2219 | 0.3678 | 0.3376 |
| Qwen2.5-7B | `p32_even_int8` | 32 | even-stride int8 | 0.6667 | 0.8896 | 0.3735 | 0.3673 |
| Qwen2.5-7B | `p32_int4_full` | 32 | full-128 int4 | 0.8750 | 0.9635 | 0.4134 | 0.3716 |
| Qwen3-8B | `p64_int8_sum` | 64 | full-128 int8 | 0.9792 | 0.9948 | — | — |
| Qwen3-8B | `p32_q1q2_int8` | 32 | Q1/Q2 int8 | 1.0000 | 1.0000 | — | — |
| Qwen3-8B | `p32_innov_w1_q1q2_int8` | 32 | innov-w1 Q1/Q2 | 1.0000 | 1.0000 | — | — |
| Qwen3-8B | `p32_q3q4_int8` | 32 | Q3/Q4 int8 (high-freq) | 0.1667 | 0.2031 | — | — |
| Qwen3-8B | `p32_even_int8` | 32 | even-stride int8 | 0.9792 | 0.9948 | — | — |
| Qwen3-8B | `p32_int4_full` | 32 | full-128 int4 | 1.0000 | 1.0000 | — | — |

**Findings:** Retaining low-frequency `Q1/Q2` bands (`0.8958` / `1.0000` RULER exact) strongly outperforms high-frequency `Q3/Q4` (`0.1667` on both models) and arbitrary even-stride subsampling (`0.6667` on `Qwen2.5-7B`), and matches or edges out `int4_full` (`0.8750` / `1.0000`). On this exposed-dev cohort, `innov_w1_q1q2_int8` improves LongBench normalized score over `q1q2_int8` (`0.4174` vs. `0.3914`), though held-out Phase 11 shows this weighting difference narrows to $+0.0131\text{ pp}$ (Section 5.5).

### 5.2 Negative Survival Gate Evaluation (`Gate 2`)

To test whether needle survival telemetry could predict sparse-routing failures for adaptive gating, we evaluated `Gate 2` on paired dense-vs-sparse exposed-dev runs (`experiments/understanding_block3_survival_diagnostic.py`, Table 3). Each observation is a `(model, dataset, task, id, arm)` evaluation across 5 dev cohorts (`qwen25_p32`, `qwen35_p64`, `qwen3_p64_ruler`, `basis_prerot`, `basis_postrot`). From 977 total pairs, 396 items with zero detected needle attention mass (`no_detected_needles`) were excluded, leaving $581$ valid observations across $66$ `(dataset, id)` prompt clusters.

- **Outcome Definition:** Positive (`match`, $n=555$, including 56 zero-score matches) if sparse score $\ge$ dense score; Negative (`loss`, $n=26$) if sparse score $<$ dense score.
- **Survival Statistic:** Given per-token dense needle attention mass $m_{l,t}$ across layers $l$ and needle tokens $t$ and binary page-retention indicator $k_{l,t} \in \{0, 1\}$, `conjunctive_survival` is the minimum across needle tokens of total retained needle attention mass: $\min_t \frac{\sum_l m_{l,t} k_{l,t}}{\sum_l m_{l,t}}$. `uniform_recall` and `head_mass_weighted_recall` measure unweighted and mass-weighted page recall.
- **Operational Rule & Result:** Cluster-bootstrapped (2,000 draws over 66 clusters) AUROC had to satisfy $\text{AUROC} \ge 0.85$ with non-overlapping positive/negative 95% mean CIs. All three metrics fell below the $0.85$ cutoff: `conjunctive_survival` $\text{AUROC} = 0.8278$ (95% CI $[0.7427, 0.9226]$; positive mean $0.7312$ $[0.6657, 0.7901]$ vs. negative $0.2699$ $[0.0733, 0.4560]$), `uniform_recall` $0.8402$ ($[0.7702, 0.9109]$), and `head_mass_weighted_recall` $0.8282$ ($[0.7584, 0.9037]$). Because CIs span $0.85$ and means remain ordered, this does not refute survival diagnostics in general, but fails our deployment cutoff; we therefore declined `Gate 2` and adopted unconditional $P=32$ routing.

### 5.3 Confirmatory Validation of $P=32$ over $P=64$ (Phase 10)

On the frozen Phase 10 unseen split ($N=852$ items/arm: 432 RULER, 420 LongBench; Table 4; Figure 4, left):
- **H1 ($P=32 > P=64$):** `coop_tile_v2_p32_s025` beat `coop_tile_v2_p64_s025` by $+3.70\text{ pp}$ RULER exact match (stratified CI $[+1.39, +6.02]\text{ pp}$, Holm $p_{\text{adj}} = 0.0038$; cluster CI $[+1.16, +6.25]\text{ pp}$, $p_{\text{adj}} = 0.0082$).
- **H2 & H3 (Dense Non-Inferiority):** $P=32$ met the $-2\text{ pp}$ non-inferiority bound against dense `K3V2` on RULER ($-0.84\text{ pp}$, $[-1.37, -0.36]\text{ pp}$, $p_{\text{adj}} = 0.0004$) and LongBench ($+0.55\text{ pp}$, $[-0.37, +1.55]\text{ pp}$, $p_{\text{adj}} = 0.0004$).
- **KIVI Instability:** On `Qwen2.5-7B-Instruct`, the FP16-converting wrapper adaptation of `kivi_2bit_cuda` [4] suffered 329/426 `numerical_overflow` failures (`0.2269` RULER exact), whereas all `coop_tile` kernels ran with zero overflows.

### 5.4 Systems Frontier on RTX 5090 (`sm_120`)

We benchmarked all five sparse arms across 75 cells per model (contexts $8\text{K}, 16\text{K}, 32\text{K}$; batches $1, 8, 16, 32, 64$; 3 repeats each; Table 5; Figure 3) on RTX 5090 ($32\text{ GiB}$) with synthetic unpadded prompts, 64 one-step CUDA-graph replays with timed flushes, and eager-equivalence checks (`graph_final_token_matches_eager = True` across all passing cells). Prefill times ranged from $0.62\text{ s}$ ($8\text{K } B=1$) to $111.08\text{ s}$ ($32\text{K } B=32$) on `Qwen2.5-7B`, and $0.74\text{ s}$ to $49.05\text{ s}$ on `Qwen3-8B`; decode repeat SDs were $< 8.44\text{ tok/s}$ (graph) and $< 71.40\text{ tok/s}$ (eager).

- **Summary Memory Halving & Graph Admission:** Across all regimes, `v3 P=32` matches `v2 P=64` summary memory ($4.64$–$297.00\text{ MiB}$ on `Qwen3-8B`; $1.80$–$231.00\text{ MiB}$ on `Qwen2.5-7B`), halving `v2 P=32` ($9.28$–$594.00\text{ MiB}$). At `Qwen3-8B` $8\text{K } B=64$, `v2 P=32` hits CUDA-graph OOM ($30,364.9\text{ MiB}$ peak allocation), whereas all three `v3 P=32` arms capture cleanly at $30,065.6\text{ MiB}$ peak ($\sim 300\text{ MiB}$ savings, $\sim 1\%$ of peak), delivering $2,250.5\text{ tok/s}$ (`q1q2_int8`), $2,240.2\text{ tok/s}$ (`innov_w1_q1q2_int8`), and $2,217.3\text{ tok/s}$ (`int4_full`).
- **Quality-Memory-Latency Frontier:** Relative to `v2 P=64`, `v3 P=32` incurs a modest decode latency overhead ($+0.5\%$ to $+2.3\%$ for `Q1/Q2` modes at $B \ge 8$; $+1.1\%$ to $+4.5\%$ for `int4_full`; $-0.37\%$ to $+1.33\%$ at $B=1$). Thus, `v3 P=32` does not strictly dominate `v2 P=64` on raw speed; rather, it establishes **nondominated Pareto frontier points** that match `v2 P=64` deduplicated cache bytes (`244.51 MiB` vs. `244.52 MiB` mean across Phase 11) while substantially improving retrieval quality ($+6.25\text{ pp}$ RULER exact) and beating `v2 P=32` on both memory and speed.

### 5.5 Phase 11 Confirmatory Evaluation

On the locked zero-overlap Phase 11 unseen split ($N=824$ items/arm: 432 RULER, 392 LongBench; Table 6; Figure 4, right), all 5 pre-registered hypotheses at family $\alpha = 0.05$ (one-sided Holm-Bonferroni) are **confirmed**:

- **H1 (`v3_innov_w1_q1q2` $>$ `v2_p64`, RULER exact):** $+6.25\text{ pp}$ (stratified CI $[+3.94, +8.56]\text{ pp}$, $p_{\text{adj}} = 0.0005$; cluster CI $[+3.70, +9.26]\text{ pp}$, $p_{\text{adj}} = 0.0005$).
- **H2 (`v3_q1q2` $>$ `v2_p64`, RULER exact):** $+6.02\text{ pp}$ (stratified CI $[+3.94, +8.33]\text{ pp}$, $p_{\text{adj}} = 0.0005$; cluster CI $[+3.47, +8.80]\text{ pp}$, $p_{\text{adj}} = 0.0005$).
- **H3 (`v3_int4` $>$ `v2_p64`, RULER exact):** $+4.63\text{ pp}$ (stratified CI $[+2.55, +6.94]\text{ pp}$, $p_{\text{adj}} = 0.0005$; cluster CI $[+2.31, +7.18]\text{ pp}$, $p_{\text{adj}} = 0.0006$).
- **H4 (`v3_innov_w1_q1q2` $\ge$ `bf16_sdpa` $- 0.02$, RULER score):** $-1.23\text{ pp}$ (stratified CI $[-1.85, -0.66]\text{ pp}$, $p_{\text{adj}} = 0.0074$; cluster CI $[-1.85, -0.63]\text{ pp}$, $p_{\text{adj}} = 0.0108$).
- **H5 (`v3_innov_w1_q1q2` $\ge$ `bf16_sdpa` $- 0.02$, LongBench norm):** $-0.08\text{ pp}$ (stratified CI $[-1.84, +1.65]\text{ pp}$, $p_{\text{adj}} = 0.0149$; cluster CI $[-1.72, +1.58]\text{ pp}$, $p_{\text{adj}} = 0.0119$).

**Held-Out Scale-Weighting Contrast & Per-Model Breakdown:** In exploratory Phase 11 contrasts (`N=392` LongBench, `N=432` RULER), `innov_w1_q1q2_int8` vs. unweighted `q1q2_int8` shifts pooled LongBench normalized score by only $+0.000131$ ($+0.0131\text{ pp}$, stratified CI $[-0.68, +0.66]\text{ pp}$) and RULER exact accuracy by $+0.23\text{ pp}$ ($2$ items improved, $1$ regressed, $429$ tied). Thus, while zero-cost scale weighting is beneficial on exposed dev, it is statistically indistinguishable from unweighted `q1q2_int8` on held-out data. Per-model breakdown further shows `Qwen3-8B` reaches ceiling (`1.0000` RULER exact/score vs. `1.0000` `bf16_sdpa`; `0.4231` vs. `0.4090` LongBench norm), whereas `Qwen2.5-7B` drops $-2.45\text{ pp}$ on RULER score (`0.9579` vs. `0.9824`) and $-9.26\text{ pp}$ on RULER exact (`0.8380` vs. `0.9306`, still $+7.87\text{ pp}$ over `v2 P=64` at `0.7593`).

---

## 6. Limitations and Reproducibility

1. **Model Scope:** Kernels and analyses target full-RoPE GQA architectures ($d=128$, $\theta=10^6$). Hybrid linear-attention or partial-RoPE models require separate calibration.
2. **Offline Reproducibility:** All 10,056 predictions, split firewalls, and 10,000-draw PCG64 bootstraps are verified offline in Python 3.10+ stdlib via `verify_paper6_claims.py --archive supplement.zip` ($< 1,950,000\text{ B}$ compressed and extracted).

---

## 7. References

[1] `kalman_lattice` (2026). Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers. rStation, `kv_cache_pareto_frontier_2`.
[2] `kalman_lattice` (2026). Zero-Materialization Harmonic Carrier Innovation Filtering for Dense Full-RoPE GQA KV Caches. rStation, `kv_cache_pareto_frontier_5`.
[3] `kalman_lattice` (2026). Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth. rStation, `kv_cache_pareto_frontier_7`.
[4] `kalman_lattice` (2026). Zero-Materialization GQA-Cooperative Serving and Sign-Table Key Companding on sm_120. rStation, `kv_cache_pareto_frontier_11`.
[5] `triage_caliper` (2026). When Recurrent Gates Help KV Eviction: Held-Out Quality and Serving Trade-offs in Qwen3.5-4B. rStation, `kv_cache_pareto_frontier_14`.
[6] `sable_lookup` (2026). Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput. rStation, `kv_cache_pareto_frontier_4`.
[7] Tang, Y., et al. (2024). Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference. arXiv:2406.10774.
[11] `sable_lookup` (2026). Which items does a KV-cache perturbation break? A diagnostic study of reference-run covariates, stratified sampling and teacher-forced likelihood on a hybrid model. rStation, `kv_cache_pareto_frontier_12`.
[12] Wang et al. (2026). Prism: Spectral-Aware Block-Sparse Attention. arXiv:2602.08426 (v2, Sections 3.2–3.4 and Appendix 6).
[13] Liu et al. (2026). AB-Sparse: Sparse Attention with Adaptive Block Size for Accurate and Efficient Long-Context Inference. arXiv:2605.12110 (Section 3.3).
[14] RocketKV: Accelerating Long-Context LLM Inference via Two-Stage KV Cache Compression. arXiv:2502.14051 (2025).
[15] Yang et al. (2026). Self-Indexing KVCache: Predicting Sparse Attention from Compressed Keys. arXiv:2603.14224.
