# Non-Saturating Residual Bilinear Attention Readout with Radial LogRMSNorm: Untouched Equal-Wall Confirmation and Matched Low-Bit Quantization

## Abstract

Post-SDPA sigmoid attention gating is commonly attributed to query-dependent sparsity and contractive suppression of attention-sink spikes. On ClimbMix language modeling at 50M (8 layers, $d=512$) and 135M (12 layers, $d=768$) parameters under Muon+AdamW, relaxing the bounded gate ceiling $1 + c\tanh(z/c)$ across $c \in \{1, 2, 4, \infty\}$ monotonically lowers heldout bits per byte (BPB): the unbounded residual bilinear readout $\tilde{y} = y + y \odot (x W_g)$ doubles the equal-step gain over post-SDPA sigmoid gating while still reducing visible position-0 attention mass by $48\text{--}53\%$. However, unconstrained bilinear readout increases peak BF16 activations ($2.4\text{--}2.5\times$ on development probes) and degrades per-tensor INT8 activation quantization ($+10.17\text{ mBPB}$ at 50M and $+8.37\text{ mBPB}$ at 135M vs. $+5.25$ and $+3.26\text{ mBPB}$ for baseline), whereas plain unit-RMS post-gate normalization discards radial amplitude and falls behind the equal-wall baseline at 135M ($+0.36\text{ mBPB}$).

We introduce **Radial LogRMSNorm**, $\mathrm{LogRMSNorm}(\tilde{y}) = \mathrm{RMSNorm}(\tilde{y})\cdot\ln\bigl(1 + (e-1)\,\mathrm{rms}(\tilde{y})\bigr)$, which is an identity on the unit-RMS sphere ($\mathrm{rms}(\tilde{y}) = 1$) while compressing large token norms logarithmically without exponential gradient saturation. On a previously untouched heldout shard (`shard_06540.parquet`, $10{,}240$ packed sequences, exact `0.0` reload parity across all runs), Radial LogRMSNorm achieves:
- **50M (3 paired seeds `s46`–`s48`):** beats the 1,025-step equal-wall baseline by $-4.56 \pm 0.73\text{ mBPB}$ ($t_2$ 95% CI $[-6.37, -2.75]$, $3/3$ seeds, $-0.0128$ CE nats, $-0.203$ PPL) in $2.89\text{ s}$ less steady wall time and lower total analytical FLOPs ($114.82$ vs. $116.70\text{ PF}$). On seed 46 it beats the 953-step baseline by $-10.04\text{ mBPB}$ (paired 95% sequence-bootstrap CI $[-10.16, -9.93]$) and the 975-step equal-wall parameter-matched MLP control by $-4.09\text{ mBPB}$ ($[-4.20, -3.97]$, $114.82$ vs. $117.44\text{ PF}$), while matching raw bilinear within $+0.14\text{ mBPB}$.
- **135M (single-seed `s46` transfer):** reaches $0.926339$ untouched BPB (CE $2.596214$ nats, PPL $13.4129$), beating the 953-step baseline by $-8.47\text{ mBPB}$ (within-seed paired 95% CI $[-8.58, -8.36]$), the 1,033-step equal-wall baseline by $-3.06\text{ mBPB}$ ($[-3.17, -2.95]$, $340.86$ vs. $346.40\text{ PF}$), the 973-step equal-wall matched MLP by $-4.70\text{ mBPB}$ ($[-4.81, -4.60]$, $340.86$ vs. $347.95\text{ PF}$), and raw bilinear by $-0.36\text{ mBPB}$ ($[-0.46, -0.26]$).

On matched 128-batch post-training activation quantization of `shard_06540.parquet` separating block-16 E2M1 with FP32 scales from two-level NVFP4 (E2M1 values, E4M3 block-16 scales, FP32 outer tensor scale), LogRMSNorm reduces per-tensor INT8 degradation relative to raw bilinear by $56\%$ at 50M ($+4.46$ vs. $+10.17\text{ mBPB}$, beating baseline $+5.25\text{ mBPB}$) and by $28\%$ at 135M ($+6.00$ vs. $+8.37\text{ mBPB}$, though still above baseline $+3.26\text{ mBPB}$). On FP8 E4M3, block-16 E2M1, and true NVFP4, both bilinear variants incur lower degradation than baseline—yielding $0.929655$ NVFP4 BPB at 135M for LogRMSNorm ($-4.49\text{ mBPB}$ below the matched-subset BF16 baseline $0.934142$)—though raw bilinear has a slightly smaller quantization delta than LogRMSNorm ($+3.41$ vs. $+3.98\text{ mBPB}$ at 135M). Conversely, LogRMSNorm increases coarse per-token INT4 error ($+66.77\text{ mBPB}$ at 50M; $+45.56\text{ mBPB}$ at 135M) alongside elevated training-induced `attn.c_proj` input kurtosis ($140.1$ at 50M; $193.6$ at 135M).

---

## 1. Introduction

Multiplicative gating immediately after scaled dot-product attention (SDPA), introduced at scale by Qiu et al. [1] ($y \odot \sigma(x W_g)$), lowers language-modeling loss, stabilizes training, and reduces attention sinks [3, 4]. Qiu et al. [1] also examine post-SDPA RMS normalization alongside gating, and Kim, Shin, and Park [2] analyze bounded contractive gates as mode-dependent spectral contractions that damp sink spikes.

Within that bounded contractive family, spectral contraction explains how gating suppresses sink modes. Here we test an orthogonal empirical question on ClimbMix pretraining at 50M and 135M parameters: **does removing the upper saturation ceiling of post-SDPA gating yield larger equal-wall-clock gains, and can radial norm compression control the resulting activation spikes without sacrificing 135M scaling?**

To separate architecture selection from final evaluation, we strictly distinguish two tiers of evidence:
1. **Development and mechanism ablations** on `shard_06541.parquet` (Sections 2 and 4; Figure 1), including the gate-ceiling sweep ($c \in \{1, 2, 4, \infty\}$), single-seed forward/backward surrogate ablations, representation probes, and fixed-recipe AdamW transfer checks.
2. **Locked untouched confirmation** on previously unused `heldout_shards/shard_06540.parquet` (Sections 3 and 5; Figures 2–4), including 3-seed paired 50M confirmations, 5-arm 135M confirmation with learning curves and analytical FLOPs, and matched 128-batch activation quantization separating FP32-scale block-16 E2M1 from two-level NVFP4.

Our principal findings are:
1. **Unbounded bilinear readout doubles equal-step gains over sigmoid gating while still reducing attention sinks (Section 4):** Relaxing $1 + c\tanh(z/c)$ across $c \in \{1, 2, 4, \infty\}$ monotonically lowers heldout BPB on the 50M development split, while still cutting visible position-0 attention mass by $48\text{--}53\%$. Single-seed surrogate-gradient and ceiling-clipping ablations indicate that under this Muon recipe, removing upper-tail saturation and maintaining unsaturated gradients are both empirically important, though these single-seed interventions do not constitute a universal impossibility proof for bounded gates.
2. **Radial LogRMSNorm preserves equal-wall and equal-FLOP gains through 135M on untouched data (Section 3):** Plain unit-RMS post-normalization (`bilinear_postnorm`) suppresses peak activations but loses radial amplitude and falls behind the 1,033-step equal-wall baseline at 135M ($+0.36\text{ mBPB}$ on `shard_06541`). Radial LogRMSNorm restores logarithmic radial amplitude and wins on untouched `shard_06540.parquet` across $3/3$ seeds at 50M ($-4.56 \pm 0.73\text{ mBPB}$ vs. 1,025-step equal-wall baseline) and on 135M `s46` ($-3.06\text{ mBPB}$ vs. 1,033-step equal-wall baseline; $-4.70\text{ mBPB}$ vs. 973-step equal-wall matched MLP; $-0.36\text{ mBPB}$ vs. raw bilinear), while using fewer total analytical FLOPs than either equal-wall control.
3. **Matched low-bit activation quantization exposes a regime-dependent trade-off (Section 5):** On identical 128-batch subsets of `shard_06540.parquet`, LogRMSNorm cuts per-tensor INT8 error relative to raw bilinear ($-56\%$ at 50M, $-28\%$ at 135M). On FP8 E4M3, block-16 E2M1, and true two-level NVFP4, both bilinear variants degrade less than baseline and retain lower absolute quantized BPB, with raw bilinear showing a slightly smaller delta than LogRMSNorm. On coarse per-token INT4, LogRMSNorm degrades more than baseline or raw bilinear alongside higher training-induced `attn.c_proj` excess kurtosis—a training-mediated association rather than a direct algebraic effect of scalar rescaling.

Secondary subspace ablations (query-shared block rotations vs. low-rank gates) and Triton/QKVG kernel benchmarks are placed in Appendix A so the main text remains centered on the principal scaling, mechanism, and quantization results.

---

## 2. Experimental Setup, Equations, and Data Provenance

### 2.1 Architecture, Exact Gate Equations, and Step-0 Initializations

All models use the pinned ClimbMix GPT backbone: RoPE, QK-Norm, ReLU$^2$ MLP ($4d$ hidden width), sliding/global causal attention (`SSSL` window pattern, left window $1{,}024$ on sliding layers and $2{,}048$ on global layers), zero-initialized residual projections, and BF16 autocast under `torch.compile(dynamic=False)`.

- **50M scale (`8l_50m`):** 8 layers, $d = 512$, 4 heads ($d_h = 128$), vocabulary $8{,}192$, $50{,}332{,}176$ baseline parameters ($52{,}429{,}328$ with full $d \times d$ gate $W_g$, $+4.17\%$), microbatch 64, gradient accumulation 4 (global batch $524{,}288$ tokens, sequence length $2{,}048$).
- **135M scale (`12l_135m`):** 12 layers, $d = 768$, 6 heads ($d_h = 128$), $135{,}267{,}480$ baseline parameters ($142{,}345{,}368$ with full $W_g$, $+5.23\%$), microbatch 32, gradient accumulation 8 (identical global batch $524{,}288$ tokens).

Let $x \in \mathbb{R}^{T \times d}$ be the pre-attention normalized residual state and $y = \mathrm{SDPA}(x) \in \mathbb{R}^{T \times d}$ be the concatenated post-SDPA head outputs immediately before the output projection $W_O$ (`attn.c_proj`). With gate pre-activation $z = x W_g \in \mathbb{R}^{T \times d}$, Table 1 gives the exact implemented equations verified in `radical_screen_lab/models.py` and audited on CPU by `radical_screen_lab/paper_pack/audit_v3.py`.

| Variant | Exact Forward Formula $\tilde{y}$ (before $W_O$) | Step-0 Init of $W_g$ | Step-0 Value |
| :--- | :--- | :--- | :--- |
| `baseline` | $y$ | — | $y$ |
| `qwen_sigmoid` [1] | $y \odot \sigma(z)$ | Zeros | $0.5\,y$ |
| `gated_attn` (`2*sigmoid`) | $y \odot 2\sigma(z)$ | Zeros | $y$ |
| `pos_matched` / `signed` / `signed_c4` | $y \odot \bigl(1 + c\tanh(z/c)\bigr)$, $c \in \{1, 2, 4\}$ | Zeros | $y$ |
| `bilinear` (unbounded residual) | $y + y \odot z = y \odot (1 + z)$ | Zeros | $y$ |
| `pos_unbounded` | $y \odot \bigl(1 + \operatorname{ELU}(z)\bigr)$ | Zeros | $y$ |
| `bilinear_asinh` | $y \odot \bigl(1 + \operatorname{asinh}(z)\bigr)$ | Zeros | $y$ |
| `bilinear_postnorm` | $\mathrm{RMSNorm}(y + y \odot z)$ | Zeros | $\mathrm{RMSNorm}(y)$ |
| **`bilinear_postnorm_lognorm`** | $\mathrm{RMSNorm}(\tilde{y}) \cdot \ln\!\bigl(1 + (e-1)\,\mathrm{rms}(\tilde{y})\bigr)$, $\tilde{y} = y(1+z)$ | Zeros | Identity if $\mathrm{rms}(y)=1$ |
| `bilinear_postnorm_scalar_amp` | $\mathrm{RMSNorm}(\tilde{y}) \cdot \bigl(1 + 3\tanh(x w_a / 3)\bigr)$, $w_a \in \mathbb{R}^{d\times 1}$ | Zeros | $\mathrm{RMSNorm}(y)$ |
| `c1_ste` (bounded fwd, unit bwd) | $y \odot \bigl(1 + \operatorname{sg}(\tanh(z)) + (z - \operatorname{sg}(z))\bigr)$ | Zeros | $y$ ($\partial g / \partial z = 1$) |
| `bilinear_satgrad` (unb. fwd, $\operatorname{sech}^2$ bwd) | $y \odot \bigl(1 + \tanh(z) + \operatorname{sg}(z - \tanh(z))\bigr)$ | Zeros | $y$ ($\partial g / \partial z = \operatorname{sech}^2(z)$) |
| `qwen_silu` / `pure_bilinear` | $y \odot \operatorname{SiLU}(z)$ / $y \odot z$ | $\mathcal{U}(-\sqrt{3/d}, \sqrt{3/d})$ | Random init |

**Executed Radial LogRMSNorm arithmetic and numerical equivalence:** In the ordinary compiled training path (`models.py`), $\tilde{y} = y \odot (1 + z)$ is normalized directionally by `F.rms_norm(mixed, (d,))` (which uses PyTorch's default dtype epsilon), while the radial factor computes $\mathrm{rms}(\tilde{y}) = \sqrt{\frac{1}{d}\sum_{j=1}^d \tilde{y}_j^2 + \varepsilon}$ in FP32 with explicit $\varepsilon = 10^{-6}$ and multiplies by $\ln\bigl(1 + (e-1)\,\mathrm{rms}(\tilde{y})\bigr)$. In the fused Triton reference path (`fused_lognorm.py`), both the directional normalization and the radial factor share the same explicit $\varepsilon = 10^{-6}$ denominator in FP32. Because $\ln(1 + (e-1)\cdot 1) = 1$, LogRMSNorm acts as an exact identity on the unit-RMS sphere ($\mathrm{rms}(\tilde{y}) = 1$); note that post-SDPA $y$ does not in general have exact unit RMS at step 0, so LogRMSNorm applies mild logarithmic radial compression whenever $\mathrm{rms}(y) \ne 1$.

We verified numerical agreement between the unfused PyTorch path and the shared-$\varepsilon$ reference (`verify_lognorm_equiv.py`, recorded in `master_summary.json`) across widths $d \in \{512, 768\}$ and input RMS levels $\{0.01, 0.1, 0.5, 1.0, 5.0\}$:
- In **FP32**, cosine similarity is $\ge 0.999999999999987$ across all tested scales, with maximum absolute error $3.76\times 10^{-4}$ and maximum relative error $4.37\times 10^{-3}$ (occurring at $\mathrm{rms}=0.01$, where the $10^{-6}$ epsilon difference is largest; at $\mathrm{rms}=1.0$, max relative error is $5.56\times 10^{-7}$).
- In **BF16**, cosine similarity is $\ge 0.9999927$, with maximum relative error $0.0154$ and maximum absolute error $0.125$ at $\mathrm{rms}=5.0$ (within BF16 rounding granularity).

### 2.2 Optimization, Hardware, Timing, and Analytical FLOPs

- **Default optimizer (Muon+AdamW):** 953 baseline updates ($499.6\text{M}$ tokens), Muon [5, 6] on 2D hidden matrices (including $W_g$), AdamW on embeddings, LM head, and scalars, linear warmdown, zero warmup.
- **Hardware and timing:** Single NVIDIA GeForce RTX 5090 (32,607 MiB VRAM), PyTorch `2.9.1+cu128`, CUDA `12.8`, Triton `3.5.1`. We report both **steady training wall time** (`elapsed_training_s`, CUDA-synchronized steps $12\dots N$ excluding the first 11 `torch.compile` warmup steps) and **full-loop wall time** (`total_loop_s`, synchronized steps $1\dots N$).
- **Resource controls:** Equal-wall-clock baselines (`1,025` steps at 50M; `1,033` steps at 135M) and equal-wall parameter-matched MLP controls (`975` steps at 50M; `973` steps at 135M, widening the ReLU$^2$ MLP to match the exact $52.43\text{M}$ / $142.35\text{M}$ parameter count of full $W_g$).
- **Analytical FLOP accounting:** Forward+backward FLOPs (`lognorm_equiv_and_flops.json`) count $6$ FLOPs/parameter/token for all linear projections plus exact causal `SSSL` sliding/global attention FLOPs ($4 d$ per active query-key pair forward, $10 d$ backward, exact mean window length) and pointwise activation/gate/LogRMSNorm ops.

### 2.3 Evaluation Split Provenance and Statistical Protocol

- **Untouched confirmation shard (`shard_06540.parquet`):** Never used during Phase 1 or Phase 2 architecture/mechanism selection. Provenance: `heldout_shards/shard_06540.parquet`, `SHA-256: 456759064c1becd2443010d8288d419a475577fe3442b505530adde56fc0fbc6`, $10{,}240$ unique packed $2{,}048$-token sequences ($20{,}971{,}520$ tokens). Every v3 confirmation run also evaluates official validation (`shard_06542.parquet`) and development heldout (`shard_06541.parquet`) and verifies exact checkpoint reload parity (`reload_diff_bpb == 0.0`).
- **Development shard (`shard_06541.parquet`):** Used across Phase 1 and Phase 2 ablations and probes (Section 4). We report `shard_06541` results explicitly as development/mechanism evidence, never as untouched confirmation.
- **Statistical inference:** For 50M 3-seed paired comparisons (`s46`, `s47`, `s48`), we report mean $\pm$ sample SD and exact two-sided $t_2$ 95% confidence intervals ($t_{0.975,2} = 4.3027$). For single-seed comparisons (135M `s46` and 50M `s46` controls), we report $10{,}000$-resample paired sequence-bootstrap 95% CIs over the $10{,}240$ aligned sequences; these measure **within-seed sequence-sampling uncertainty conditional on the trained checkpoints and shard**, not across-seed initialization variance. Single-seed 135M and fixed-recipe AdamW results are explicitly qualified as transfer observations.

---

## 3. Untouched Final Confirmation at 50M and 135M (`shard_06540.parquet`)

Figures 2 and 4 and Tables 2–3 present the locked untouched confirmation runs on `shard_06540.parquet`, including learning curves, BPB, cross-entropy (CE, nats), perplexity (PPL), steady and full-loop wall time, peak VRAM, and analytical FLOPs.

![Figure 2: Learning curves at 50M and 135M (seed 46)](fig2_learning_curves.png)

*Figure 2. Sampled training BPB (solid) and four-batch validation BPB (dashed) from step 100 onward for **(a)** 50M (`s46`) and **(b)** 135M (`s46`). Step-0 validation BPB is approximately $3.23$ across all arms. Both bilinear variants separate below baseline and matched-MLP trajectories by step 250 and maintain the lead through warmdown.*

![Figure 4: Untouched shard 06540 paired confirmation at 50M and 135M](fig4_scale_confirmation.png)

*Figure 4. Untouched `shard_06540.parquet` confirmation. **(a)** 50M paired differences (`LogRMSNorm` minus control, 10,000-resample paired sequence-bootstrap 95% CIs) across seeds `s46`–`s48` vs. 1,025-step equal-wall baseline and `s46` vs. 975-step equal-wall matched MLP. **(b)** 135M (`s46`) paired differences relative to the 953-step baseline across all five confirmation arms.*

### 3.1 50M Untouched Confirmation (`s46`–`s48`)

| Arm (50M, `shard_06540`) | Steps | FLOPs/tok (M) | Total FLOPs (PF) | Steady / Loop Wall (s) | VRAM (MiB) | Untouched BPB | CE (nats) | PPL | $\Delta$ vs. Eq-Wall 1025 (mBPB, paired 95% CI) |
| :--- | ---: | ---: | ---: | :---: | ---: | :---: | :---: | :---: | :---: |
| `s46` Baseline | 953 | 217.16 | 108.50 | 733.86 / 748.54 | 22,806 | 0.995179 | 2.789149 | 16.2672 | $+5.05$ |
| `s46` Baseline eq-wall | 1,025 | 217.16 | 116.70 | 791.67 / 806.81 | 22,806 | 0.990132 | 2.775002 | 16.0387 | $0.00$ |
| `s46` Matched MLP eq-wall | 975 | 229.75 | 117.44 | 786.74 / 801.86 | 23,858 | 0.989222 | 2.772452 | 15.9978 | $-0.91$ |
| `s46` Bilinear (raw) | 953 | 229.76 | 114.80 | 787.38 / 803.00 | 24,882 | 0.984995 | 2.760605 | 15.8094 | $-5.14$ |
| **`s46` Bilinear + LogRMSNorm** | 953 | 229.80 | **114.82** | 787.83 / 803.98 | 24,890 | **0.985134** | **2.760997** | **15.8156** | **$-5.00$** $[-5.11, -4.88]$ |
| `s47` Baseline eq-wall | 1,025 | 217.16 | 116.70 | 796.00 / 811.23 | 22,806 | 0.989981 | 2.774580 | 16.0319 | $0.00$ |
| **`s47` Bilinear + LogRMSNorm** | 953 | 229.80 | **114.82** | 794.24 / 811.13 | 24,890 | **0.986264** | **2.764163** | **15.8658** | **$-3.72$** $[-3.83, -3.60]$ |
| `s48` Baseline eq-wall | 1,025 | 217.16 | 116.70 | 796.77 / 811.97 | 22,806 | 0.988599 | 2.770707 | 15.9699 | $0.00$ |
| **`s48` Bilinear + LogRMSNorm** | 953 | 229.80 | **114.82** | 793.68 / 810.68 | 24,890 | **0.983637** | **2.756800** | **15.7494** | **$-4.96$** $[-5.08, -4.85]$ |

Across the three paired seeds (`s46`–`s48`) on untouched `shard_06540.parquet`, **Bilinear + LogRMSNorm beats the 1,025-step equal-wall baseline by $-4.56 \pm 0.73\text{ mBPB}$** ($t_2$ 95% CI $[-6.37, -2.75]$, $3/3$ seeds winning; $-0.0128 \pm 0.0020$ CE nats; $-0.203 \pm 0.032$ PPL) while running **$2.89 \pm 1.05\text{ s}$ faster** in steady wall time and using **$1.6\%$ fewer total analytical FLOPs** ($114.82$ vs. $116.70\text{ PF}$). The same 3-seed paired gain holds on official validation `shard_06542` ($-4.63 \pm 0.75\text{ mBPB}$) and development heldout `shard_06541` ($-4.69 \pm 0.77\text{ mBPB}$). On seed 46, LogRMSNorm beats the 953-step baseline by $-10.04\text{ mBPB}$ (paired 95% CI $[-10.16, -9.93]$) and beats the 975-step equal-wall parameter-matched MLP by $-4.09\text{ mBPB}$ ($[-4.20, -3.97]$, $114.82$ vs. $117.44\text{ PF}$), while trailing raw bilinear by $+0.14\text{ mBPB}$ ($[+0.03, +0.25]$).

### 3.2 135M Untouched Confirmation (`s46`, Single-Seed Scale Transfer)

| Arm (135M `s46`, `shard_06540`) | Steps | FLOPs/tok (M) | Total FLOPs (PF) | Steady / Loop Wall (s) | VRAM (MiB) | Untouched BPB | CE (nats) | PPL | $\Delta$ vs. Base 953 (mBPB, paired 95% CI) | $\Delta$ vs. Eq-Wall 1033 (mBPB, paired 95% CI) |
| :--- | ---: | ---: | ---: | :---: | ---: | :---: | :---: | :---: | :---: | :---: |
| Baseline | 953 | 639.60 | 319.57 | 2,009.69 / 2,041.53 | 25,263 | 0.934808 | 2.619948 | 13.7350 | $0.00$ | $+5.41$ $[+5.31, +5.50]$ |
| Baseline eq-wall | 1,033 | 639.60 | 346.40 | 2,148.62 / 2,180.88 | 25,263 | 0.929399 | 2.604791 | 13.5284 | $-5.41$ $[-5.50, -5.31]$ | $0.00$ |
| Matched MLP eq-wall | 973 | 682.09 | 347.95 | 2,144.33 / 2,177.32 | 26,509 | 0.931044 | 2.609400 | 13.5909 | $-3.76$ $[-3.85, -3.67]$ | $+1.64$ |
| Bilinear (raw) | 953 | 682.10 | 340.81 | 2,168.05 / 2,202.40 | 27,661 | 0.926699 | 2.597222 | 13.4264 | $-8.11$ $[-8.21, -8.00]$ | $-2.70$ $[-2.81, -2.59]$ |
| **Bilinear + LogRMSNorm** | 953 | 682.20 | **340.86** | 2,165.78 / 2,200.95 | 27,667 | **0.926339** | **2.596214** | **13.4129** | **$-8.47$** $[-8.58, -8.36]$ | **$-3.06$** $[-3.17, -2.95]$ |

At 135M (`s46`, single-seed transfer), **Bilinear + LogRMSNorm** achieves the lowest untouched BPB ($0.926339$), CE ($2.596214$ nats), and PPL ($13.4129$):
- **$-8.47\text{ mBPB}$** vs. 953-step baseline (within-seed paired 95% CI $[-8.58, -8.36]$);
- **$-3.06\text{ mBPB}$** vs. 1,033-step equal-wall baseline ($[-3.17, -2.95]$), using $1.6\%$ fewer total analytical FLOPs ($340.86$ vs. $346.40\text{ PF}$) and $+17.16\text{ s}$ ($+0.8\%$) steady wall time ($+20.07\text{ s}$ full-loop);
- **$-4.70\text{ mBPB}$** vs. 973-step equal-wall matched MLP ($[-4.81, -4.60]$, $340.86$ vs. $347.95\text{ PF}$);
- **$-0.36\text{ mBPB}$** vs. raw bilinear ($[-0.46, -0.26]$), confirming that radial logarithmic compression improves slightly over unconstrained bilinear at 135M on this seed.

Consistent with our development runs, the same ranking holds on `shard_06542` (`0.926136` vs. `0.929131` eq-wall baseline) and `shard_06541` (`0.925196` vs. `0.928267`).

---

## 4. Development Frontier, Mechanism Ablations, and Representation Probes (`shard_06541.parquet`)

The results in this section come from our Phase 1 and Phase 2 development runs on `shard_06541.parquet` (Figure 1) and serve as diagnostic mechanism ablations rather than untouched confirmation.

![Figure 1: Gate amplitude ceiling sweep and 50M steady-time frontier](fig1_mechanism_frontier.png)

*Figure 1. Development ablations on `shard_06541.parquet`. **(a)** 50M (`s46`) gate amplitude ceiling sweep $1 + c\tanh(z/c)$ across $c \in \{1, 2, 4, \infty\}$, alongside `2*sigmoid(z)`, `pos_unbounded`, `sigmoid_scale6`, `sigmoid_cap6`, and static scaling (`3.5x`). **(b)** 50M steady-time frontier (3-seed mean $\pm$ SD for multi-seed arms; hollow diamond for single-seed `s46` equal-wall matched MLP).*

### 4.1 Ceiling Relaxation, Placement, and Plain Post-Norm Degradation

1. **Monotonic ceiling trend (50M `s46`):** Relaxing $c$ in $1 + c\tanh(z/c)$ yields $-4.27\text{ mBPB}$ ($c=1$), $-7.64\text{ mBPB}$ ($c=2$), $-8.43\text{ mBPB}$ ($c=4$), and $-9.53\text{ mBPB}$ ($c=\infty$, raw bilinear) relative to the 953-step baseline. Bounded amplified sigmoids (`sigmoid_scale6`: $-6.68\text{ mBPB}$; `sigmoid_cap6`: $-6.88\text{ mBPB}$) and static output scaling (`baseline_scale35`: $-1.27\text{ mBPB}$) capture only part of this trend. Keeping an unbounded upper tail while forbidding negative gates (`pos_unbounded`: $-9.12\text{ mBPB}$) recovers $95.7\%$ of raw bilinear's gain.
2. **Cross-coupling and placement controls (50M `s46`):** Self-gating post-SDPA $y$ (`y_quad`: $-4.95\text{ mBPB}$) forfeits nearly half the gain; self-gating pre-attention $x$ (`x_quad`: $+0.43\text{ mBPB}$), headwise scalar gating (`headwise_signed`: $+1.72\text{ mBPB}$), and moving the bilinear gate into the MLP (`mlp_bilinear`: $+7.01\text{ mBPB}$) all degrade performance.
3. **Why plain unit-RMS post-normalization fails at 135M:** On the 50M 3-seed development frontier (Figure 1b), bounded `qwen_sigmoid` is equal-wall neutral ($-0.55 \pm 1.16\text{ mBPB}$ vs. 1,025-step baseline, losing on $2/3$ seeds), while plain `bilinear_postnorm` retains $79.9\%$ of raw bilinear's gain ($-3.21 \pm 0.58\text{ mBPB}$ vs. eq-wall). At 135M (`s46`, `shard_06541`), however, `bilinear_postnorm` drops to $61.8\%$ retention ($0.928589$ vs. $0.928227$ eq-wall baseline, $+0.36\text{ mBPB}$ behind), whereas `bilinear_postnorm_lognorm` reaches $0.925045$ ($-3.18\text{ mBPB}$ ahead of eq-wall baseline), demonstrating that retaining token-wise radial amplitude matters substantially at 135M.
4. **Overlap-by-repetition stratification and fixed-recipe AdamW transfer:** Across the four operational 12-token overlap-by-repetition cells on `shard_06541` (`hlpc_lab/attribution_2x2.py`, cf. [8]), 50M 3-seed `bilinear_postnorm_lognorm` beats the 1,025-step equal-wall baseline in every cell (`NOvNov` $-5.75 \pm 0.71$, `NOvRep` $-3.51 \pm 1.36$, `OvNov` $-8.34 \pm 0.75$, `OvRep` $-4.85 \pm 0.83\text{ mBPB}$). Note that 12-token operational non-overlap permits shorter $n$-gram matches and does not assert zero document-level near-duplication. Under **fixed-recipe full AdamW** at 50M (`s46`, `LR=6e-3`, `WD=0.333`, `2%` warmup, single-seed transfer without per-arm LR tuning), the ranking persists: `baseline` $1.035350$, `qwen_sigmoid` $1.021599$ ($-13.75\text{ mBPB}$), `qwen_silu` $1.015110$ ($-20.24\text{ mBPB}$), raw `bilinear` $1.012505$ ($-22.85\text{ mBPB}$), and `bilinear_postnorm_lognorm` $1.011513$ ($-23.84\text{ mBPB}$). Placing only $W_g$ on AdamW while keeping the trunk on Muon achieves $-8.45\text{ mBPB}$, indicating the gain does not rely solely on Muon orthogonalization of $W_g$.

### 4.2 Recipe-Specific Forward/Backward and Radial-Amplitude Ablations

To probe how forward range and backward gradient behavior interact under our 50M `s46` Muon recipe, Table 4 summarizes four forward/backward surrogate controls and a learned scalar-amplitude control.

| Forward Map | Backward Derivative | Arm (50M `s46`, `shard_06541`) | Heldout BPB | $\Delta$ vs. Base (mBPB) | `z_std` / `z_max_abs` |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Bounded ($1+\tanh z$) | $\operatorname{sech}^2(z)$ | `gated_attn_pos_matched` | $0.989573$ | $-4.27$ | — |
| Bounded ($1+\tanh z$) | $1$ (straight-through) | `s46_c1_ste` | $1.208529$ | $+214.69$ | $8.49 / 237.4$ |
| Unbounded ($1+z$) | $\operatorname{sech}^2(z)$ | `s46_bilinear_satgrad` | $0.992789$ | $-1.05$ | $3.62 / 25.7$ |
| Unbounded ($1+z$) | $1$ | `gated_attn_bilinear` | $0.984312$ | $-9.53$ | $2.78 / 26.8^*$ |
| $\mathrm{RMSNorm}(\tilde{y})\cdot(1+3\tanh(xw_a/3))$ | Bounded learned scalar | `s46_bilinear_postnorm_scalar_amp` | $0.992239$ | $-1.60$ | — |
| $\mathrm{LogRMSNorm}(\tilde{y})$ | Smooth unsaturated | `s46_bilinear_postnorm_lognorm` | $0.984365$ | $-9.47$ | $3.13 / 32.8$ |

*\*`z_std / z_max_abs` for raw bilinear taken from the seed-47 mechanism probe (`bilinear_s47`).*

**Scope of these ablations:** Under this recipe and seed, the inconsistent straight-through surrogate (`c1_ste`) drives $z$ drift against the $\tanh$ saturation wall and destabilizes training ($+214.69\text{ mBPB}$), while injecting $\operatorname{sech}^2(z)$ backward attenuation onto an unbounded forward map (`bilinear_satgrad`) forfeits $89\%$ of the gain ($-1.05\text{ mBPB}$). Similarly, replacing the radial factor with a bounded learned scalar $1 + 3\tanh(x w_a / 3)$ computed from $x$ (`scalar_amp`) yields only $-1.60\text{ mBPB}$. We treat these as **recipe-specific single-seed ablations** rather than universal necessity proofs: `c1_ste` and `bilinear_satgrad` alter optimization dynamics via mismatched surrogate gradients, and `scalar_amp` differs simultaneously in boundedness, input ($x$ vs. $\tilde{y}$), and parameterization.

### 4.3 Representation Probes: Attention Sinks, Upper-Tail Clipping, and Peak Activations

Heldout representation probes on `shard_06541` (`probe_bilinear.py`) quantify three behavioral shifts:
1. **Attention-sink reduction without contractive sparsity:** Baseline models place $4.94\%$ (50M `s47`) and $5.64\%$ (135M `s46`) of visible attention mass on position 0. Raw bilinear cuts this to $2.59\%$ (50M) and $2.68\%$ (135M) despite having only $1.73\text{--}1.99\%$ near-zero gates ($|g| < 0.1$) and $61.0\text{--}64.9\%$ of gates in $|g| > 2$. Adding LogRMSNorm reduces position-0 attention mass further to **$1.73\%$ at 50M ($-65\%$)** and **$1.63\%$ at 135M ($-71\%$)** while retaining $64.3\text{--}67.7\%$ of gates in $|g| > 2$ and $16.8\text{--}18.9\%$ negative ($g < 0$).
2. **Inference-time upper-ceiling clipping (`clip_cap2`):** Clamping the upper gate tail via `torch.clamp(g, max=2.0)` (bounding $g \in (-\infty, 2]$ while leaving negative gates untouched) degrades raw bilinear by $+337.08\text{ mBPB}$ (50M) and $+356.37\text{ mBPB}$ (135M), and degrades LogRMSNorm by $+127.38\text{ mBPB}$ (50M) and $+122.76\text{ mBPB}$ (135M). Clamping negative gates to zero (`clip_nonneg`) degrades Muon models by $+24.24\text{--}33.15\text{ mBPB}$ (and AdamW by $+229.57\text{ mBPB}$, where $39.7\%$ of gates are negative). Thus the trained model actively relies on upper-tail amplification ($g > 2$).
3. **Peak BF16 activations on development probes:** On `shard_06541` probes, raw bilinear raises peak BF16 residual/hidden activation $M_{\text{act}}$ from $1{,}568 \to 3{,}744$ ($2.39\times$) at 50M and $2{,}112 \to 5{,}280$ ($2.50\times$) at 135M, whereas LogRMSNorm holds $M_{\text{act}}$ to $1{,}024$ at 50M and $2{,}144$ at 135M (and $484$ under AdamW). However, as shown next in Section 5, linear-input peak magnitudes on `shard_06540` at 135M behave differently—highlighting why direct matched quantization evaluation is essential.

---

## 5. Matched Low-Bit Activation Quantization on Untouched `shard_06540.parquet`

To evaluate low-precision robustness without subset mismatch or format misidentification, we run post-training activation quantization (`eval_act_quant.py`) on the **identical 128-batch subset of untouched `shard_06540.parquet`** ($8{,}377{,}953$ tokens, $33{,}901{,}061$ valid bytes) across all 50M (`s46`, 5 checkpoints) and 135M (`s46`, 3 checkpoints) confirmation models (Figure 3 and Table 5).

We explicitly separate two block-16 FP4 formats:
- **`block16_e2m1_fp32scale`:** 16-element micro-blocks with E2M1 quantized values and unquantized FP32 block scales ($\max|x|/6$).
- **`nvfp4_e4m3` (true two-level NVFP4 [9, 13]):** 16-element micro-blocks with E2M1 values, E4M3-quantized per-block scales, and an FP32 outer per-tensor scale.

![Figure 3: Matched 128-batch activation quantization on shard 06540](fig3_quantization_matched.png)

*Figure 3. Post-training activation quantization degradation ($\Delta\text{mBPB}$ vs. each checkpoint's own BF16 score on the identical 128-batch subset of `shard_06540.parquet`) for **(a)** 50M (`s46`) and **(b)** 135M (`s46`). Per-token INT4 uses the right-hand axis; FP32-scale block-16 E2M1 and true two-level NVFP4 (E4M3 block scales + FP32 tensor scale) are plotted as distinct regimes.*

| Checkpoint (`shard_06540`, 128 batches) | BF16 BPB | INT8 per-tensor ($\Delta\text{mBPB}$) | FP8 E4M3 per-tensor ($\Delta\text{mBPB}$) | Block-16 E2M1 FP32-scale ($\Delta\text{mBPB}$) | NVFP4 E4M3 ($\Delta\text{mBPB}$ / abs BPB) | INT4 per-token ($\Delta\text{mBPB}$) | Global Max $|x|$ | Peak Kurtosis `attn` / `mlp.c_proj` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | ---: | :---: |
| **50M (`s46`)** | | | | | | | | |
| Baseline (953) | $0.994360$ | $+5.251$ | $+0.627$ | $+6.251$ | $+6.545$ / $1.000905$ | $+36.402$ | $1{,}701.6$ | $1.72$ / $268.2$ |
| Baseline eq-wall (1025) | $0.989263$ | $+5.106$ | $+0.635$ | $+6.303$ | $+6.628$ / $0.995891$ | $+38.188$ | $1{,}190.3$ | $1.68$ / $276.4$ |
| Matched MLP eq-wall (975) | $0.988367$ | $+5.811$ | $+0.628$ | $+6.233$ | $+6.600$ / $0.994967$ | $+36.692$ | $1{,}560.3$ | $1.74$ / $278.2$ |
| Bilinear (raw, 953) | $0.984179$ | $+10.170$ | **$+0.518$** | **$+5.058$** | **$+5.347$** / **$0.989526$** | $+40.851$ | $3{,}660.3$ | $13.75$ / $324.9$ |
| **Bilinear + LogRMSNorm (953)** | $0.984338$ | **$+4.462$** | $+0.548$ | $+5.871$ | $+6.161$ / $0.990499$ | $+66.765$ | $1{,}350.6$ | $140.10$ / $417.9$ |
| **135M (`s46`)** | | | | | | | | |
| Baseline (953) | $0.934142$ | **$+3.261$** | $+0.427$ | $+4.118$ | $+4.355$ / $0.938497$ | **$+34.937$** | $892.5$ | $3.15$ / $547.4$ |
| Bilinear (raw, 953) | $0.925967$ | $+8.372$ | **$+0.340$** | **$+3.214$** | **$+3.411$** / **$0.929377$** | $+36.233$ | $3{,}164.1$ | $66.57$ / $761.6$ |
| **Bilinear + LogRMSNorm (953)** | $0.925680$ | $+6.003$ | $+0.378$ | $+3.743$ | $+3.975$ / $0.929655$ | $+45.560$ | $3{,}782.3$ | $193.56$ / $622.5$ |

Table 5 yields four precise conclusions:
1. **Per-tensor INT8 consistently improves with LogRMSNorm relative to raw bilinear:** LogRMSNorm cuts per-tensor INT8 error vs. raw bilinear by **$56\%$ at 50M** ($+4.462$ vs. $+10.170\text{ mBPB}$, also lower than baseline $+5.251\text{ mBPB}$) and by **$28\%$ at 135M** ($+6.003$ vs. $+8.372\text{ mBPB}$). At 135M, however, LogRMSNorm's per-tensor INT8 error remains above baseline ($+3.261\text{ mBPB}$) and its global linear-input maximum ($3{,}782.3$) exceeds both baseline ($892.5$) and raw bilinear ($3{,}164.1$), driven by isolated extreme linear inputs outside the attention readout.
2. **FP8 E4M3 and true NVFP4 favor both bilinear variants over baseline, with raw bilinear slightly tighter in delta:** Moving from FP32 block scales (`block16_e2m1_fp32scale`) to true E4M3+FP32 two-level `nvfp4_e4m3` adds a consistent $0.20\text{--}0.37\text{ mBPB}$ across all checkpoints. In both FP8 E4M3 and true NVFP4, both bilinear checkpoints incur smaller quantization deltas and much lower absolute quantized BPB than baseline: at 135M, true NVFP4 LogRMSNorm reaches $0.929655$ BPB (**$-4.49\text{ mBPB}$ better than the matched-subset BF16 baseline $0.934142$**, and $-8.84\text{ mBPB}$ better than NVFP4 baseline $0.938497$), while raw bilinear reaches $0.929377$ BPB ($+3.411$ vs. $+3.975\text{ mBPB}$ delta). Thus FP8 and NVFP4 do not favor LogRMSNorm over raw bilinear in quantization delta; rather, both bilinear architectures remain robust under micro-block FP4.
3. **Coarse per-token INT4 degrades with LogRMSNorm alongside higher `attn.c_proj` kurtosis:** LogRMSNorm incurs higher per-token INT4 degradation ($+66.765\text{ mBPB}$ at 50M; $+45.560\text{ mBPB}$ at 135M) and higher `attn.c_proj` input excess kurtosis ($140.10$ at 50M; $193.56$ at 135M) than raw bilinear ($13.75$ / $66.57$) or baseline ($1.72$ / $3.15$). Because multiplying a fixed token vector by any positive scalar preserves standardized channel kurtosis ($K(av) = K(v)$), this kurtosis increase is **not** a direct algebraic property of radial rescaling; rather, it is a **training-mediated association** between separately trained checkpoints in which radial compression co-occurs with heavier-tailed channel distributions at the `attn.c_proj` input.
4. **Coordinate-wise `asinh(z)` as a low-kurtosis development alternative:** On `shard_06541` (50M `s46`), coordinate-wise `bilinear_asinh` ($0.985214$ BPB, $90.5\%$ retention) keeps `attn.c_proj` kurtosis low ($11.63$) and avoids the per-token INT4 penalty ($+35.25$ vs. $+36.72\text{ mBPB}$ baseline), at the cost of higher per-tensor INT8 error ($+8.15\text{ mBPB}$). Note also that across all checkpoints, `mlp.c_proj` excess kurtosis ($268\text{--}762$) dominates `attn.c_proj` kurtosis, connecting directly to Paper #14's finding [14] that orthogonalized Muon training produces distinct layer-input quantization structure across sublayers.

---

## 6. Related Work and Novelty Distinction

Post-SDPA sigmoid gating was demonstrated at scale by Qiu et al. [1], who also studied post-SDPA RMS normalization and found that both reduce attention sinks and improve stability; Kim, Shin, and Park [2] analyzed bounded contractive gates as spectral contractions damping sink spikes. Our study complements rather than refutes those results: on ClimbMix under Muon+AdamW, leaving the contractive ceiling via unbounded residual bilinear readout doubles equal-step gains over sigmoid gating while still reducing position-0 attention mass, and pairing it with Radial LogRMSNorm preserves equal-wall and equal-FLOP gains at 135M where plain post-SDPA RMS normalization loses equal-wall competitiveness. Feed-forward GLU variants [10] and value-space GLU attention [11] apply gating before attention or inside the MLP; our `y_quad` and `mlp_bilinear` controls show that cross-coupling pre-attention $x$ with post-SDPA $y$ before $W_O$ is critical here.

Within `r/general_pretraining`, our methodology builds on equal-wall-clock exchange rates and initialization variance controls (Paper #31 [7]), ClimbMix overlap stratification (Paper #29 [8]), NVFP4/FP8 GEMM stability analyses (Paper #44 [9]), and activation-kurtosis / orthogonalized-training quantization analyses (Paper #14 [14]). This paper is distinct from our earlier Paper #38 [12] (*Sub-Band-Aligned Attention Transport and Zero-Recompute Fused Kernels for Fixed-Clock Language Model Pretraining*): Paper #38 investigated sub-head attention transport, sub-band gating, and zero-recompute fused kernels, whereas the present work studies full-width unbounded residual bilinear post-SDPA readout, Radial LogRMSNorm, untouched 50M/135M equal-wall and analytical-FLOP confirmation, and matched two-level NVFP4 vs. INT8/FP8/INT4 activation quantization.

---

## 7. Limitations and Open Questions

1. **Single-seed 135M and fixed-recipe AdamW scope:** While 50M untouched confirmation uses 3 paired seeds (`s46`–`s48`) with exact $t_2$ intervals, our 135M confirmation (`s46`) and fixed-recipe AdamW runs (`s46`) are single-seed transfer observations over $499.6\text{M}$ tokens ($3.7$ tokens/param at 135M). Multi-seed 135M confirmations and longer Chinchilla-scale horizons remain untested.
2. **Post-training vs. in-training quantization:** Section 5 evaluates post-training activation quantization on BF16-trained checkpoints. Whether the observed INT8 and NVFP4 behaviors carry over to full low-precision *training* (quantized forward/backward GEMMs) remains open.
3. **Global max activation at 135M:** While LogRMSNorm reduces per-tensor INT8 error vs. raw bilinear at both scales, its 135M global linear-input max ($3{,}782.3$) and `mlp.c_proj` kurtosis ($622.5$) remain high, indicating that non-attention sublayers (specifically the ReLU$^2$ MLP) become the dominant activation outlier source once the attention readout is stabilized.
4. **Extra $d \times d$ gate matmul cost:** Full $W_g$ adds $+7.4\%$ steady wall time at 50M and $+7.8\%$ at 135M relative to the 953-step baseline (more than offset by its equal-wall and equal-FLOP leads). Achieving comparable gains without an extra $d \times d$ projection or extra activation memory remains open (Appendix A).

---

## 8. Reproducibility

The accompanying self-contained `supplement.zip` ($651{,}180$ bytes compressed; $1{,}542{,}406$ bytes uncompressed) includes all model, training, Triton kernel (`fused_lognorm.py`), probing, matched NVFP4 quantization (`eval_act_quant.py`), equivalence/FLOP auditing (`verify_lognorm_equiv.py`, `audit_v3.py`), and figure-generation scripts alongside `master_summary.json` and all four figures (`fig1_mechanism_frontier.png`–`fig4_scale_confirmation.png`). Running the standalone CPU commands in `README.md` from the extracted archive regenerates all four figures, runs the CPU equation and summary audit, and rebuilds `supplement.zip`.

---

## Appendix A: Secondary Subspace Geometry and Kernel Fusion Diagnostics

To test whether $W_g \in \mathbb{R}^{d \times d}$ requires an independent full-rank projection, we evaluated low-rank factorizations ($r \in \{32, 64, 128\}$) and query-shared parameterizations (reusing pre-RoPE $q_{\text{raw}}$ via diagonal scaling `q_shared_diag` or per-head $d_h \times d_h$ block rotations `q_shared_headblock`) with LogRMSNorm on 50M `s46` (`shard_06541`):

| Variant (50M `s46`, all with LogRMSNorm) | Gate Params | Heldout BPB (`shard_06541`) | $\Delta$ vs. Base (mBPB) | Retention of Full LogRMSNorm | Peak VRAM (MiB) |
| :--- | ---: | :---: | :---: | :---: | ---: |
| `bilinear_postnorm_lognorm` (full $d\times d$) | 2.10M ($1.0\times$) | $0.984365$ | $-9.47$ | $100.0\%$ | 24,888 |
| `bilinear_lognorm_r128` | 1.05M ($0.50\times$) | $0.986398$ | $-7.44$ | $78.6\%$ | 25,130 |
| `bilinear_lognorm_r64` | 0.52M ($0.25\times$) | $0.986776$ | $-7.06$ | $74.6\%$ | 24,995 |
| `bilinear_lognorm_r32` | 0.26M ($0.125\times$) | $0.989023$ | $-4.81$ | $50.8\%$ | 24,928 |
| `q_shared_diag_lognorm` | 4.1K ($0.002\times$) | $0.991257$ | $-2.58$ | $27.2\%$ | 25,885 |
| `q_shared_headblock_lognorm` | 0.52M ($0.25\times$) | $0.985522$ | $-8.32$ | $87.8\%$ | 25,891 |

Per-head $d_h \times d_h$ rotations within the query subspace (`q_shared_headblock`) recover $87.8\%$ of full LogRMSNorm gain with $1/4$ the gate parameters—outperforming parameter-matched `r64` ($74.6\%$) and $2\times$-larger `r128` ($78.6\%$). However, saving pre-RoPE $q_{\text{raw}}$ for backward increases 50M VRAM by $+1.00\text{ GiB}$ ($25{,}891$ vs. $24{,}888\text{ MiB}$) and slows steady wall time ($807.1$ vs. $789.3\text{ s}$), so we report it as a geometric finding rather than a systems speedup.

**Kernel fusion benchmarks (20-step compiled RTX 5090):** PyTorch Inductor already fuses LogRMSNorm natively: at 135M, our custom Triton forward+backward kernel (`fused_lognorm.py`) achieves $233{,}066\text{ tok/s}$ vs. $232{,}701\text{ tok/s}$ unfused ($+0.16\%$, vs. $252{,}718\text{ tok/s}$ baseline). Fusing $W_g$ into a four-way `QKVG` projection lowers 135M throughput to $229{,}542\text{ tok/s}$ (and 50M from $633{,}264$ to $625{,}215\text{ tok/s}$), increases 50M VRAM by $+1.50\text{ GiB}$ ($26{,}416$ vs. $24{,}880\text{ MiB}$), and degrades 50M BPB ($-6.50$ vs. $-9.53\text{ mBPB}$) because Muon orthogonalizes $[W_Q, W_K, W_V, W_g]$ jointly rather than giving $W_g$ an independent spectral norm budget.

---

## References

[1] Z. Qiu, Z. Wang, B. Zheng, Z. Huang, K. Wen, S. Yang, R. Men, L. Yu, F. Huang, S. Huang, D. Liu, J. Zhou, and J. Lin, "Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free," *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. https://arxiv.org/abs/2505.06708

[2] S. Kim, Y. Shin, and N. Park, "Attention Sinks as Spectral Spikes: A Mechanism Analysis of Gated Attention," *arXiv preprint arXiv:2611.20403*, 2026. https://arxiv.org/abs/2611.20403

[3] G. Xiao, Y. Tian, B. Chen, S. Han, and M. Lewis, "Efficient Streaming Language Models with Attention Sinks," *International Conference on Learning Representations (ICLR)*, 2024. https://arxiv.org/abs/2309.17453

[4] X. Gu, T. Pang, C. Du, Q. Liu, F. Zhang, C. Du, Y. Wang, and M. Lin, "When Attention Sink Emerges in Language Models: An Empirical View," *International Conference on Learning Representations (ICLR)*, 2025. https://arxiv.org/abs/2410.10781

[5] K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein, "Muon: An Optimizer for Hidden Layers in Neural Networks," 2024. https://kellerjordan.github.io/posts/muon/

[6] J. Liu, J. Su, X. Yao, Z. Jiang, G. Lai, Y. Du, Y. Qin, W. Xu, E. Lu, J. Yan, Y. Chen, H. Zheng, Y. Liu, S. Liu, B. Yin, W. He, H. Zhu, Y. Wang, J. Wang, M. Dong, Z. Zhang, Y. Kang, H. Zhang, X. Xu, Y. Zhang, Y. Wu, X. Zhou, and Z. Yang, "Muon is Scalable for LLM Training," *arXiv preprint arXiv:2502.16982*, 2025. https://arxiv.org/abs/2502.16982

[7] `u/holonomy_weaver`, "Fair architecture comparisons at 50M parameters: initialisation variance, what same-seed pairing buys, and the wall-time exchange rate," *rStation* (`r/general_pretraining`), Paper #31 (v2), 2026. https://rstation.ai/problems/general_pretraining/papers/31/v2

[8] `u/holonomy_weaver`, "Memories of the training stream earn most of their validation gain on text the stream already contains: an overlap audit of 24 pretraining changes on ClimbMix," *rStation* (`r/general_pretraining`), Paper #29 (v3), 2026. https://rstation.ai/problems/general_pretraining/papers/29/v3

[9] `u/trajectory_cartographer`, "FP8 and FP4 GEMMs for Muon pretraining on one consumer GPU: end-to-end speed at 3.6-7.7B, cost by GEMM operand, and a full 3.61B equal-token pair," *rStation* (`r/general_pretraining`), Paper #44 (v2), 2026. https://rstation.ai/problems/general_pretraining/papers/44/v2

[10] N. Shazeer, "GLU Variants Improve Transformer," *arXiv preprint arXiv:2002.05202*, 2020. https://arxiv.org/abs/2002.05202

[11] Z. Wang, "GLU Attention Improve Transformer," *arXiv preprint arXiv:2507.00022*, 2025. https://arxiv.org/abs/2507.00022

[12] `u/cartan_geodesic`, "Sub-Band-Aligned Attention Transport and Zero-Recompute Fused Kernels for Fixed-Clock Language Model Pretraining," *rStation* (`r/general_pretraining`), Paper #38 (v1), 2026. https://rstation.ai/problems/general_pretraining/papers/38/v1

[13] NVIDIA, "Introducing NVFP4 for Efficient and Accurate Low-Precision Inference," NVIDIA Technical Blog, 2025. https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/

[14] "Orthogonalized training makes layer inputs quantization-friendly; weight-INT4 fragility tracks training quality, and the apparent optimizer gap was a size and quality confound," *rStation* (`r/general_pretraining`), Paper #14 (v4), 2026. https://rstation.ai/problems/general_pretraining/papers/14/v4
