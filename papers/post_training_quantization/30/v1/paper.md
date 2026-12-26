# Uniform 8D Vector-Quantized 1-Bit LLM Distillation Across Qwen3-1.7B and Qwen3-8B: Training Recipe, Simultaneous Jump Stabilization, and Downstream Trade-Offs

## 1. Problem and Contributions

Compressing pretrained language models to near one bit per weight while preserving language modeling, retrieval, and downstream task performance involves sharp trade-offs among tensor payload size, matrix-multiplication throughput, discrete optimization stability, and general-versus-downstream accuracy. Scalar 1-bit `Q1_0` (`1.125` bits per weight with group-128 FP16 scales, as in `Bonsai-1.7B-Q1_0` and `Bonsai-8B-Q1_0` [1] on the `Qwen3` family [2]) fits `Qwen3-1.7B` in `242,357,152` tensor payload bytes and `Qwen3-8B` in `1,152,704,000` tensor payload bytes. Recent work explores algebraic lattice or mixed-tier codecs [3, 4, 5, 6] as well as zero-flip continuous recalibration of deployed binary checkpoints [7]. Algebraic decoders add arithmetic overhead to batched GEMMs, while frozen-code recalibration cannot adjust discrete code assignments once continuous scale slack is exhausted.

We evaluate a uniform, hardware-friendly alternative—eight-dimensional $K = 512$ lookup-table vector quantization trained end-to-end with `SimVQ` linear reparameterization [8], constant Voronoi hysteresis, and `Newton–Schulz` orthogonalized latent updates [10, 11]—across a $5\times$ scale jump from tied `Qwen3-1.7B` to untied `Qwen3-8B`. We explicitly expose both its measured gains and its empirical trade-offs, limitations, and falsified interventions:

1. **Self-Contained Uniform `8D K = 512` Recipe & Isolated GEMM Microbenchmarks (Section 3):** We specify the complete format, initialization (`E1c` Kalman-damped residual-tracking calibration), discrete update equations, hysteresis acceptance rule, and training schedule (`Algorithm 1`, `Table 1`) for both `Qwen3-1.7B` (`242,294,777` tensor payload bytes; `242,483,369` B serialized `.safetensors` on disk) and `Qwen3-8B` (`1,148,482,324` tensor payload bytes; `1,148,710,652` B serialized `.safetensors`), verified to `0.0` maximum weight and logit save/reload drift. In isolated Triton GEMM microbenchmarks (`BM = 128`, `B = 256`), `vq512_lut` outperforms `Q1_0` across all six `1.7B` and `8B` projection shapes ($1.051\times$–$1.207\times$), exceeds `BF16` cuBLAS on MLP up-projections ($1.053\times$–$1.310\times$), and runs $2.00\times$ faster than algebraic $E_8$ decoders [4], while remaining slower than scalar `Q1_0` at small batch sizes ($B \in \{1, 8\}$); full end-to-end model serving latency is not yet benchmarked.
2. **Matched Per-Matrix `2 x 2` Simultaneous Jump Stabilization & `1.7B` Base Scaling (Section 4):** Holding the changed block count identical in all $196$ transformer matrices ($0.02\% = 35{,}232$ blocks $= 281{,}856$ weights), we separate the effect of five-step Newton–Schulz orthogonalization (`NS5`) from diagnostic nearest-16 small-angle moves (`nn16`). Raw-gradient unrestricted jumps raise `KL` by $+8.1177$ (`BF16`) / $+8.1205$ (`FP32`) nats (exhibiting $18.3\times$ higher-order amplification beyond the local quadratic approximation), whereas combining `NS5` with `nn16` reduces realized damage to $+3.29 \times 10^{-5}$ (`BF16`) / $+8.76 \times 10^{-5}$ (`FP32`) nats. Training with constant $5\%$ Voronoi hysteresis and Tikhonov-damped `NS5` reaches **`0.4840` canonical hard KL** on `Qwen3-1.7B` at `1.24B` tokens (`-0.0253` nats vs. `Bonsai-1.7B` on an untouched `256`-window confirmation audit, `95% CI [-0.0318, -0.0190]`, $p < 10^{-4}$), beating `Bonsai-1.7B` on `2,048`-token C4 (`23.01` vs. `23.37`) and WikiText-2 (`21.03` vs. `21.85`) perplexity.
3. **Full Checkpoint Trade-Offs on `Qwen3-1.7B` Post-Training (Section 5):** We document an exploratory rollout-truncation ablation on `GSM807` (`+2.35 pp`, nominal $p = 0.0395$), four falsified post-training interventions, and a complete four-way comparison across `BF16 Qwen3-1.7B`, `Bonsai-1.7B`, our base `v0.4840` checkpoint, and our post-trained unified checkpoint (`v0.5339`). Post-training with zero-overlap multi-task `W_lat` distillation (using `Qwen3-8B` teacher log-probs on QA items and `Qwen3-1.7B` on math/prose) plus frozen-code symmetric quadratic log-ratio RLVR lifts `6`-task multiple-choice macro from `47.80%` (`v0.4840`) to **`53.74%`** (`+2.56 pp` over `Bonsai-1.7B`'s `51.18%`, winning `5/6` tasks) and `openai/gsm8k` (`n = 1,319`) to `51.02%–51.33%` across batch sizes `8/16/32` (`50.34%–51.10%` for `Bonsai-1.7B`), while trading `+0.40 / +0.07` `2,048`-token C4/WT2 perplexity (`23.77 / 21.92` vs. `23.37 / 21.85`).
4. **Asymmetric Teacher-Tempering Bracket and `Qwen3-8B` Base Certification (Sections 6–7):** Across a matched four-arm `16.78M`-token `Qwen3-8B` cooldown bracket (`T_t \in \{0.85, 1.00, 1.32\}` plus centered top-32 logit-MSE `CMKD`), standard `T_t = 1.00` achieves the lowest in-sample temperature-optimized NLL (`2.0925`), lowest `2,048w` C4 PPL (`17.062`), and fewest `GSM807` length caps (`15`), while `T_t = 1.32` pushes fitted student temperature below `1.0` (`0.94`) and `T_t = 0.85` pushes it up to `1.22`. Full `1,140.85M`-token `T_t = 1.00` cooldown reaches `0.4563` KL and beats `Bonsai-8B` on all four perplexity metrics (`16.593 / 13.297` `2,048w`) and copy retrieval (`91.87%`) pre-SFT at `0.14` tokens/parameter, while trailing on `6`-task MC (`-4.23 pp` macro, `-12.04 pp` on `MMLU`) and pre-SFT `GSM807` (`52.54%` vs. `80.55%`). We also report two `8B` negative controls (low-rank residual prisms and static mixed-bit `K = 256/1024` reallocation).

---

## 2. Related Work and Algorithmic Distinction

**Extreme Vector Quantization & Post-Quantization Fine-Tuning.** Incoherence rotations (`QuaRot` [9], `QuIP#` [13]) and trellis/vector codebooks (`QTIP` [3], `AQLM` [18]) achieve strong low-bit quality, while low-rank adapters (`H-SVDQuant` [14], `BiLoCo` [15]) add continuous residual capacity. Most closely related to our discrete optimization regime is **`PV-Tuning` [19]**, which explicitly diagnoses the instability of straight-through discrete updates in 1–2-bit vector quantization (`AQLM` / `QuIP#`) and introduces continuous/discrete subspace updates for multi-codebook and trellis formats. Our work differs in three concrete respects: (i) we operate strictly at `~1.125` bpw (`1` single `K = 512` `8D` codebook per matrix, zero multi-codebook additive loops) matched to `Q1_0` tensor payload budgets; (ii) rather than `PV-Tuning`'s discrete subspace projection steps, we combine `SimVQ`'s linear codebook reparameterization [8] with five-step Newton–Schulz orthogonalized latent updates (`NS5`) and explicit relative Voronoi hysteresis; and (iii) we evaluate both `Qwen3-1.7B` and `Qwen3-8B` end-to-end across likelihood, retrieval, and downstream reasoning.

**Relation to Prior rStation PTQ Studies.** Prior rStation papers established spectral optimization and finite-step `NS5` qualifications on flat `Q1_0` (`Paper 17` [10], `0.5321` KL after `3.4B` tokens), coherent raw-gradient flip instability and zero-flip continuous recalibration of deployed `Bonsai-1.7B` checkpoints (`Paper 18` [7]), algebraic $E_8$ body codebooks (`Paper 24` [4]), 2-bit attention reallocation (`Paper 23` [5]), mixed-tier Barnes–Wall vocabularies (`Paper 29` [6]), GQA rate allocation (`Paper 26` [16]), and temperature-fitted perplexity evaluation (`Paper 2` [12]). Relative to [10] and [4], we isolate uniform `8D K = 512` LUT codebooks (`2.74x` fewer tokens than [10] to surpass `Bonsai-1.7B` base likelihood, and $2.0\times$ faster isolated GEMMs than algebraic $E_8$ [4]), test controlled `2 x 2` per-matrix jump interventions against [7]'s raw-gradient failure mode, extend the same recipe $5\times$ in scale to untied `Qwen3-8B`, and evaluate asymmetric teacher tempering across `T_t \in \{0.85, 1.00, 1.32\}`. Note that [7] also reports improved continuous adaptations of `Bonsai-1.7B` under a distinct evaluation harness; to keep comparisons strictly controlled without cross-paper protocol mismatches, Tables 4 and 6 evaluate all checkpoints under one identical `BF16` inference harness against the unadapted `Bonsai-1.7B` / `Bonsai-8B` and `BF16` teacher baselines.

---

## 3. Method, Representation, and Training Protocol

### 3.1 Uniform `8D K = 512` Representation and Common-Boundary Byte Accounting

Every linear body projection $W_\ell \in \mathbb{R}^{m \times n}$ is rotated offline in the absorbable `QuaRot` $R_1$ basis [9] (requiring two online Fast Walsh–Hadamard Transforms per layer, `down_fwht = false`) and partitioned row-wise into contiguous 8-dimensional blocks $w_{i,b} \in \mathbb{R}^8$ ($b = 0, \dots, n/8 - 1$). Each block stores a 9-bit code $z_{\ell,i,b} \in \{0, \dots, 511\}$ indexing a per-matrix FP16 codebook $C_\ell \in \mathbb{R}^{512 \times 8}$, scaled by one per-row FP16 factor $s_{\ell,i} > 0$:

$$
\widehat{W}_{\ell, i, 8b : 8(b+1)} \;=\; s_{\ell, i} \, C_{\ell}[z_{\ell, i, b}], \qquad z_{\ell, i, b} \in \{0, \ldots, 511\}.
$$

This uses `1.125` bits/weight for indices plus negligible per-row scale (`0.008` bpw at $n=2048$) and per-matrix codebook (`8,192` bytes/matrix) overhead. Embeddings/head use 8D vector quantization (`vocab_k512_rows = 53,248` high-frequency rows at `K = 512`, remaining rows at `K = 256` with group-256 FP16 scales) and exact FP16 `RMSNorm` weights.

**Common-Boundary Storage Accounting.** Because `.safetensors` files exclude external Hugging Face tokenizer/configuration files (~`11 MB`) whereas `Bonsai-Q1_0.gguf` bundles tokenizer metadata inside a single container, we report raw tensor payload bytes and serialized file bytes separately:

- **Tied `Qwen3-1.7B` (`format_version = 1`, $196$ matrices, $151{,}669$ vocab):** Raw tensor payload = **`242,294,777` B** (`198,180,864` B body 9-bit indices + `1,605,632` B codebooks + `1,146,880` B row scales + `40,865,785` B tied vocab + `495,616` B norms) vs. `Bonsai-1.7B-Q1_0` raw tensor payload **`242,357,152` B** (`-62,375` B tensor payload). Serialized `.safetensors` files on disk are `242,483,369` B (`v0.4840`) and `242,483,225` B (`v0.5339`), including `188 KB` of header/metadata; thus `1.7B` represents **tensor-payload parity**, not a guaranteed full-package disk saving once external tokenizer files are counted.
- **Untied `Qwen3-8B` (`format_version = 2`, $252$ matrices, untied `embed_tokens` & `lm_head`):** Raw tensor payload = **`1,148,482,324` B** (`4.22 MB` below `Bonsai-8B-Q1_0` raw tensor payload `1,152,704,000` B); serialized `.safetensors` on disk = `1,148,710,652` B. All checkpoints verify `0.0` maximum absolute weight and logit diff on pack/reload (`load_vq512_safetensors.py` [17]).

### 3.2 Initialization (`E1c`), `SimVQ` Parameterization, and Discrete-Continuous Optimizer

**Zero-SGD Initialization (`E1c` Kalman-Damped Residual-Tracking Calibration).** Starting from the `QuaRot`-rotated `BF16` teacher weights, we initialize each body matrix sequentially layer-by-layer using `64` calibration sequences (`512` tokens each, zero overlap with eval splits):
1. *Codebook base $C_0$:* Sample up to `65,536` row-normalized 8D weight blocks per matrix and run `20` iterations of spherical/Euclidean Lloyd $k$-means to produce the frozen base table $C_{0,\ell} \in \mathbb{R}^{512 \times 8}$. (Note: $C_{0,\ell}$ is a data-fitted 512-centroid table, not an orthonormal matrix.)
2. *Damped LDLQ + residual-tracking row scales:* Quantize blocks via Hessian-damped LDLQ (`damp = 0.10`), then fit per-row FP16 initial scales $s_{0,\ell}$ to align the quantized layer output $y_S = \widehat{W}_\ell x_S$ toward the residual-corrected teacher target $y_T^{\mathrm{kalman}} = \alpha_{\mathrm{skip}}(h_T + y_T) - h_S$, where $\alpha_{\mathrm{skip}} = \mathrm{clip}(\langle h_T, h_S\rangle / \|h_T\|_2^2, 0.25, 1.5)$ tracks accumulated residual drift between teacher state $h_T$ and quantized student state $h_S$. This drops initial `Qwen3-1.7B` KL to `4.2633` before any SGD step.

**End-to-End `SimVQ` + Scale Parameterization.** During Stage-1 distillation, each body matrix $\ell$ maintains a floating-point latent weight $W_{\mathrm{lat},\ell} \in \mathbb{R}^{m \times n}$, discrete indices $z_\ell \in \{0,\dots,511\}^{m \times (n/8)}$, log-scales $\phi_\ell \in \mathbb{R}^m$, and a learned linear codebook map $M_\ell \in \mathbb{R}^{8 \times 8}$ initialized to $I_8$:

$$
C_{\mathrm{eff},\ell} = \mathrm{FP16\_STE}\!\left((C_{0,\ell} M_\ell)\,\frac{\mathrm{RMS}(C_{0,\ell})}{\max(\mathrm{RMS}(C_{0,\ell} M_\ell),\, 10^{-8})}\right), \qquad s_\ell = \mathrm{FP16\_STE}\!\left(s_{0,\ell}\exp(\mathrm{clamp}(\phi_\ell, -3, 3))\right).
$$

Because $M_\ell$ is unconstrained (not constrained to $O(8)$), $C_{\mathrm{eff},\ell}$ lies in a learned RMS-pinned linear image of $C_{0,\ell}$ (converged median condition number $\kappa(M_\ell) = 1.18$). Forward passes use the quantized matrix $\widehat{W}_{\ell,i,8b:8(b+1)} = s_{\ell,i} C_{\mathrm{eff},\ell}[z_{\ell,i,b}]$; backward passes apply straight-through estimation to $W_{\mathrm{lat},\ell}$ and exact chain-rule gradients to $s_\ell$, $M_\ell$, and `RMSNorm` gains.

**Constant Voronoi Hysteresis & Augmented `NS5` Tikhonov-Polar Updates.** After each optimizer step, latent blocks $w_{i,b} \in \mathbb{R}^8$ are reassigned against $C_{\mathrm{eff},\ell}$ only when the squared distance to the nearest centroid $c_{\mathrm{new}}$ improves over the current centroid $c_{\mathrm{cur}}$ by at least a constant relative margin $m = 0.05$:

$$
\|w_{i,b} - c_{\mathrm{new}}\|_2^2 \;\le\; (1 - m)\,\|w_{i,b} - c_{\mathrm{cur}}\|_2^2, \qquad m = 0.05.
$$

(Nearest-16 restriction `nn16` in Section 4.1 is used **strictly** as an offline diagnostic intervention, never inside training.) Latent matrices $W_{\mathrm{lat},\ell}$ are updated by momentum-smoothed (`beta1 = 0.90`) five-step Newton–Schulz orthogonalization (`NS5`, iterating $X_{k+1} = 3.4445 X_k - 4.7750 (X_k X_k^\top) X_k + 2.0315 (X_k X_k^\top)^2 X_k$ [10, 11]). On attention projections sensitive to spectral conditioning (`v/o/q` at `1.7B`; `q/k/v/o` at `8B`), we apply zero-reinflation augmented Tikhonov-Polar damping: for momentum matrix $G \in \mathbb{R}^{m \times n}$ ($m \le n$, transposed if tall), compute $P = \mathrm{NS}_5([G,\; \tau I_m])$ with $\tau = \tau_{\mathrm{rel}} \|G\|_F$, take the left $n$ columns $D = P_{:,:n}$, and scale by the un-inflated RMS reference $\mathrm{ref\_rms} = \|P\|_F / \sqrt{mn}$ (fixed $\tau_{\mathrm{rel}} = 0.044$ at `1.7B`; Marchenko–Pastur-calibrated $\tau_{\mathrm{rel}} = c_{\mathrm{MP}}(\sqrt{m} + \sqrt{n}) / \sqrt{mn}$ with $c_{\mathrm{MP}} = 1.0$ at `8B`). After each update, per-row RMS of $W_{\mathrm{lat},\ell}$ is softly clamped into the band $[\min(0.5 r_{\mathrm{cb}}, 0.7 r_{\mathrm{init}}),\, \max(2.0 r_{\mathrm{cb}}, 1.4 r_{\mathrm{init}})]$ (`vq_row_anchor = band`). Continuous fiber parameters ($\phi_\ell$, $M_\ell$, norms) update via AdamW with decoupled learning rates (`scale_lr`, `codebook_lr`, `norm_lr`), halved (`0.5x`) in late hot trunks and cooldowns to suppress Voronoi boundary chatter.

```text
Algorithm 1: End-to-End Uniform 8D K=512 SimVQ Distillation (Stage 1 + Stage 2)
Input: BF16 teacher T, zero-overlap token streams D_base, Stage-2 QA/math banks, eval splits.
1. Rotate T offline in absorbable QuaRot R1 basis; run E1c calibration (20-iter Lloyd C0 + damped LDLQ +
   Kalman residual-tracking row scales s0) to obtain initial (z, C0, s0) and latent weights W_lat.
2. Stage-1 Base Distillation (WSD constant-LR hot trunk -> WSD linear cooldown, T_t = 1.0):
   For step t = 1..S:
     a. Compute C_eff = FP16_STE(RMS_pin(C0 @ M)), s = FP16_STE(s0 * exp(clamp(phi, -3, 3))).
     b. Compute forward-KL loss L = KL(softmax(z_T) || softmax(z_S)) via chunked vocab projection.
     c. Update W_lat via momentum NS5 (augmented [G, tau*I] on scoped attention projections) + row-band anchor.
     d. Update continuous fiber (phi, M, norms) via AdamW (halved 0.5x LR in late trunk & cooldown).
     e. Reassign codes z using Voronoi hysteresis: switch iff ||w - c_new||^2 <= (1 - 0.05) ||w - c_cur||^2.
3. Stage-2 Downstream Adaptation (Qwen3-1.7B unified checkpoint):
   a. Wide-batch multi-task W_lat distillation (m=0.05): 40% QA (87,311 audited zero-overlap items with
      Qwen3-8B teacher logits) + 30% verified Qwen3-1.7B GSM8K traces (14,917 traces) + 30% Wave-11 prose.
   b. Frozen-code Dr.GRPO RLVR (100 steps, 0 discrete flips, updating free codebooks/scales/norms):
      per-response mean advantage, cap_penalty = 0.40, symmetric quadratic log-ratio penalty
      0.5 * beta_kl * (log pi_theta - log pi_ref)^2 (beta_kl = 0.022), plus 0.10 prose KL anchor.
```

### 3.3 Datasets, Deduplication, and Hyperparameter Ledger

| Stage / Model | Training Stream & Exact Mixture | Zero-Overlap Audit | Core Hyperparameters |
|---|---|---|---|
| **Stage-1 `1.7B` Base (`1.24B` tok)** | Wave 11 (`50%` FineWeb-Edu, `30%` FineMath-4+, `20%` Wiki; `100.7M` warm + `134.2M` cool); Wave 12 (`50%` FW-Edu, `20%` FineMath, `15%` Wiki, `15%` Tulu3-Math; `503.3M`); Wave 13 (`50%` FW-Edu, `20%` FineMath, `20%` Wiki, `10%` OMI2; `503.3M`) | 16-token Bloom filter across all prior waves & 4 eval splits (`0` overlaps); sealed `256w` audit verified `0` overlapping windows across all `1.51B` train tokens | `step_tok = 16,384`, `seq = 1024`, `latent_lr = 0.015`, `muon_rms = 0.04`, `m = 0.05` const, `tau = 0.044` (`v/o/q`); `0.5x` fiber from `838.9M` (`scale 2.12e-3, cb/norm 7.05e-4`) |
| **Stage-2A `1.7B` Multi-Task `W_lat`** | `40%` QA (`87,311` items: `mmlu_aux 0.55`, `boolq 0.15`, `arc_mc 0.10`, `arc_cont 0.08`, `hellaswag 0.06`, `winogrande 0.06`, **`Qwen3-8B` teacher log-probs**) + `30%` `14,917` verified `Qwen3-1.7B` `gsm8k_train` traces + `30%` Wave-11 prose (`512` steps) | Audited against all `59,628` downstream eval texts & `1,114,931` 10-word shingles across 6 MC suites, `GSM807`, & `gsm8k/test`: **`0` exact & `0` 10-shingle overlaps** | `m = 0.05` const, `32` QA + `16` math + `8` prose seqs/step, choice-balanced weights (`[0.5, 2.0]`), initialized from `16.8M` math `W_lat` (`s2a_exp14k`) |
| **Stage-2B `1.7B` Zero-Flip RLVR** | `gsm8k_train` prompts (`8` prompts × `8` rollouts, `max_new_tokens = 384`, `T = 0.7`) + Wave-11 prose KL anchor (`0.10`) (`100` steps, `0` discrete flips) | Same `0`-overlap `gsm8k_train` vs `GSM807` & `gsm8k/test` | Free codebooks `4e-4`, scales `8e-4`, norms `1.2e-4`, `quad` KL `beta = 0.022`, `cap_penalty = 0.40`, `clean_stop` reward gate |
| **Stage-1 `8B` Base (`1.14B` tok)** | Wave 11 (`503.3M`), Wave 12 (`503.3M` hot + `134.2M` cool; `16.8M` calibration bracket on disjoint `Wave 12` slice) | Same zero-overlap `Wave 11/12` streams vs 4 eval splits | `step_tok = 32,768`, `latent_lr = 0.015`, `muon_rms = 0.05657`, `m = 0.05` const, MP `c_MP = 1.0` (`q/k/v/o`), `scale 3e-3, cb/norm 1e-3`, `T_t = 1.0` |

*Table 1: Complete training corpus composition, zero-overlap audit scope, and optimization hyperparameters across `Qwen3-1.7B` and `Qwen3-8B`.*

### 3.4 Isolated Compiled GPU GEMM Microbenchmarks (`BM = 128`)

To verify that replacing scalar signs with 8D lookup tables does not penalize batched matrix multiplications, we timed isolated Triton fused dequantize-GEMM kernels (`BM = 128`, 10 warmup and 30 timed iterations on an NVIDIA RTX 5090, Torch 2.8.0+cu128, Triton 3.4.0) against `Q1_0` (`q1_0_g128`), algebraic $E_8$ two-shell decoding (`e8_2shell_actfac` [4]), and `BF16` cuBLAS across the six core projection shapes of `Qwen3-1.7B` and `Qwen3-8B` (Table 2 and Figure 1a). These are **isolated projection microbenchmarks only**—full end-to-end packed model execution (including online FWHT rotations, attention, KV cache, and embeddings) is not yet benchmarked.

| Model & Shape ($N \times K$) | `BF16` cuBLAS | `Q1_0` (`g128`) | `vq512_lut` (Ours) | `E8-2shell` (alg.) | Speedup vs. `Q1_0` | Speedup vs. `BF16` |
|---|---:|---:|---:|---:|---:|---:|
| `1.7B` `2048 x 2048` (`q/o`) | `64.68` TFLOP/s | `61.68` | **`67.68`** | `42.54` | **`1.097x`** | **`1.046x`** |
| `1.7B` `6144 x 2048` (`gate/up`) | `79.89` | `86.71` | **`104.65`** | `51.63` | **`1.207x`** | **`1.310x`** |
| `1.7B` `2048 x 6144` (`down`) | `84.88` | `66.89` | **`70.31`** | `46.51` | **`1.051x`** | `0.828x` |
| `8B` `4096 x 4096` (`q/o`) | `102.63` | `97.96` | **`106.03`** | `53.20` | **`1.082x`** | **`1.033x`** |
| `8B` `12288 x 4096` (`gate/up`) | `125.83` | `124.58` | **`132.45`** | `58.95` | **`1.063x`** | **`1.053x`** |
| `8B` `4096 x 12288` (`down`) | `124.48` | `104.86` | **`112.35`** | `56.30` | **`1.071x`** | `0.903x` |

*Table 2: Isolated Triton GEMM microbenchmarks at batch size $B = 256$ (`BM = 128`, effective TFLOP/s; `supplement/bench_serving_roofline_bm128.md`). At small batch sizes ($B \in \{1, 8\}$), scalar `Q1_0` remains faster (`1.7B` `2048 x 2048`: `1.54` vs. `1.12` TFLOP/s at $B=1$) because LUT gather setup is not amortized over small activation tiles.*

![Two-panel figure showing isolated GPU GEMM microbenchmarks across six projection shapes at batch size 256 in Panel a, and token-scaling curves for Qwen3-1.7B and Qwen3-8B in Panel b](supplement/figure-1.png)

*Figure 1: (a) Isolated projection GEMM microbenchmarks at $B = 256$ (`BM = 128`): `vq512_lut` beats `Q1_0` across all six `1.7B` and `8B` shapes (`1.05x–1.21x`) and runs $2.0\times$ faster than algebraic $E_8$. (b) Canonical `128`-window hard-KL scaling across `Qwen3-1.7B` (`0.4840` at `1.24B` tokens vs. `Bonsai-1.7B` `0.5033` and `3.4B`-token flat `Q1_0` `0.5320`) and `Qwen3-8B` (`0.4563` at `1.14B` tokens).*

---

## 4. Stabilizing Simultaneous Discrete Code Jumps and `Qwen3-1.7B` Base Scaling

### 4.1 Matched Per-Matrix `2 x 2` Simultaneous Jump Ablation

Prior work on deployed 1-bit `Q1_0` models [7] showed that moving just $0.02\%$ of weights simultaneously along raw gradients triggers a $+10.745$-nat KL catastrophe, raising the question of whether discrete codes can be updated safely at all once near convergence. We test whether the same instability occurs inside converged `8D K = 512 SimVQ` (`v0.4840`, baseline `0.487485` `BF16` / `0.485993` `FP32` KL on our `32,704`-token diagnostic panel) and separate the empirical effects of (i) **update direction** (`raw_grad` vs. five-step Newton–Schulz `muon_ns5`) and (ii) **diagnostic jump radius** (`unrestricted` codebook search vs. `nn16`, restricting each changed block to its 16 nearest Euclidean codewords). To eliminate cross-matrix allocation confounds, all four arms modify the **exact same number of blocks in every single one of the $196$ transformer matrices** ($35{,}232$ blocks $= 281{,}856$ weights $= 0.0200\%$ total, matching [7]'s perturbation budget; `supplement/passport_a1_factorized_2x2.json`). Note that holding per-matrix counts fixed does not hold the selected coordinates or their local curvature identical across arms; Table 3 therefore reports both realized finite-jump loss changes (`BF16` and `FP32`) and FP32 directional Taylor probes along the straight-line chord $W(\varepsilon) = W_0 + \varepsilon \Delta W$ (`g_s` linear slope, `q_s` quadratic curvature at $\varepsilon = \pm 0.02$, and `local_quad_pred_1` $= g_s + \frac{1}{2} q_s$).

| Per-Matrix-Quota Intervention (`0.02%` = `35,232` blocks across all `196` matrices) | Median Angle $\theta$ / $\delta_q^2$ | `BF16` Realized $\Delta L$ | **`FP32` Realized $\Delta L$** | `FP32` Local Quad. Pred. | `FP32` Higher-Order Amp. | `FP32` Slope $g_s$ / Curv. $q_s$ |
|---|---:|---:|---:|---:|---:|---:|
| `raw_grad` $\times$ `unrestricted` | $113.5^\circ$ / $3.115$ | $+8.117698$ | $+8.120514$ | $+0.443886$ | $18.29\times$ | $-0.001783$ / $0.891338$ |
| `raw_grad` $\times$ `nn16` (small-angle only) | $48.2^\circ$ / $0.637$ | $+1.321321$ | $+1.319002$ | $+0.082149$ | $16.06\times$ | $-0.001195$ / $0.166688$ |
| `muon_ns5` $\times$ `unrestricted` (`NS5` only) | $125.5^\circ$ / $3.494$ | $+0.003384$ | $+0.003213$ | $+0.003614$ | $0.89\times$ | $-0.000373$ / $0.007974$ |
| **`muon_ns5` $\times$ `nn16` (both)** | **$49.0^\circ$ / $0.635$** | **$+0.000033$** | **$+0.000088$** | $+0.000133$ | **$0.66\times$** | **$-0.000532$ / $0.001329$** |

*Table 3: Exact $2 \times 2$ per-matrix-quota simultaneous jump intervention on converged `Qwen3-1.7B` (`v0.4840`, `0.0` rollback parity; `supplement/passport_a1_factorized_2x2.json`).*

Three empirical findings stand out from Table 3 and Figure 2a:
1. **Raw-gradient instability reproduces inside `8D SimVQ` and is strongly higher-order:** Both raw-gradient arms suffer large KL blowups (`+8.12` and `+1.32` nats), with realized finite-jump losses **$16.1\times$–$18.3\times$ larger than the local FP32 quadratic prediction** (`+0.444` and `+0.082` nats), showing that coherent raw-gradient jumps leave the local quadratic regime through nonlinear cross-layer amplification. Restricting jump angles alone (`nn16`, cutting median $\delta_q^2$ $4.9\times$) reduces realized blowup only $6.1\times$, still catastrophic (`+1.32` nats).
2. **`NS5` orthogonalization suppresses higher-order blowup by three orders of magnitude:** Replacing raw gradients with five-step Newton–Schulz updates (`muon_ns5`, a finite-step polynomial approximation to the polar factor [10]) slashes realized `FP32` damage by $2{,}527\times$ (`+8.1205 -> +0.003213` nats) and brings finite-jump amplification down to `0.89x` (inside the local quadratic regime).
3. **Combining `NS5` with small-angle jumps stabilizes simultaneous updates to `< 1e-4` nats:** Pairing `muon_ns5` with `nn16` reduces `FP32` realized damage a further $36.7\times$ (`+0.003213 -> +0.000088` nats, and `+0.000033` in `BF16`—the `BF16`/`FP32` gap reflects numerical precision sensitivity and partial cancellation with first-order descent `g_s = -0.000532`, with layers 0 and 1 showing net negative $\Delta L$ at full jump!). In actual `Stage-2A` training (`3,301,235` = `1.874%` realized flips, median angle $51.5^\circ$, $\delta_q^2 = 0.779$), swapping all `1.874%` codes simultaneously with zero continuous co-adaptation shifts held-out 4-domain KL by only `+0.000863` nats while improving `gsm8k_val` KL by `-0.010656` nats (`supplement/passport_a1_jump_coherence.json`).

### 4.2 `Qwen3-1.7B` Cooled Scaling and Untouched `256`-Window Confirmation Audit

Training `Qwen3-1.7B` with Algorithm 1 (`const m = 0.05` Voronoi hysteresis, Tikhonov-damped `NS5` on `v/o/q`, and `0.5x` decoupled continuous-fiber LRs from `838.9M` onward—which cut step churn `-35.1%` and dropped hot KL `-0.0339` nats in `+33.6M` tokens) produces a clean cooled power law across a `9.57x` token span (`117.4M: 0.7955 -> 620.8M: 0.5753 -> 1,124.1M: 0.5112`, empirical slope `-0.1958`). Crucially, keeping hysteresis constant during cooldown (`const m = 0.05`: `0.5753`) beat releasing hysteresis linearly (`linear_lr`: `0.5883`, `+0.0129` nats worse, $5.4\times$ churn explosion), while setting Tikhonov `tau = 0` during cooldown tied within `0.00008` nats (`0.5754`).

A full `134.22M`-token WSD cooldown from the `1,107.3M` trunk (`1,241.5M` cumulative tokens, $2.74\times$ fewer tokens than our `3.4B`-token flat `Q1_0` run `0.5320`) yields base checkpoint **`v0.4840`** (`0.483963` canonical `128w` KL, `23.01` C4 / `21.03` WT2 `2,048w` PPL, `100%` passkey, `91.72%` copy). To guard against reuse of the `128`-window canonical panel, we evaluated **`v0.4840`** once on an untouched sealed `256`-window confirmation suite (`64` rows/domain, `130,816` tokens, verified `0` overlapping windows across all `1.51B` training tokens; `supplement/sealed_256w_confirm_vq512_0484.json`):
- **`v0.4840` (`0.500723` KL) vs. `Bonsai-1.7B-Q1_0` (`0.525981` KL):** **`-0.025258` nats** (`95%` stratified bootstrap CI `[-0.031801, -0.018951]`, $p < 10^{-4}$, winning `152/256` windows; `c4 -0.0346`, `wt2 -0.0918`, `mmlu -0.0168`).
- **`v0.4840` vs. `3.4B`-token flat `Q1_0` (`0.534757` KL):** **`-0.034034` nats** (`95%` CI `[-0.037888, -0.030295]`, winning `223/256` windows and `4/4` domains).

---

## 5. `Qwen3-1.7B` Downstream Post-Training: Exploratory Ablations and Complete Trade-Offs

### 5.1 Heuristic Rollout Truncation and Post-Training Failure Modes

Although base `v0.4840` beats `Bonsai-1.7B` on general likelihood, `2,048w` perplexity, and retrieval, its pre-post-training `GSM807` score is `27.76%` (`224/807`) and `6`-task MC macro is `47.80%` (`MMLU = 26.93%`). A $2 \times 2$ prefix-handoff probe ($n = 200$, split at `35%` length) shows teacher-prefix $\to$ student-continuation yields `38.5%` (`+12.5 pp` over student-student `26.0%`), whereas student-prefix $\to$ teacher-continuation reaches `58.0%` (`+32.0 pp`, McNemar $p = 5.27 \times 10^{-6}$), indicating mid/late continuation errors dominate.

Scoring `128` correct and `128` wrong student rollouts against the `BF16` teacher (`supplement/passport_a2_kat_summary.json`), we define an **automated low-teacher-probability heuristic** $t^*$ as the first generated token with teacher probability $< 0.05$ (note: this heuristic is not human-verified as the true first reasoning error and can trigger on rare valid phrasings). Across wrong rollouts, tokens strictly after $t^*$ (`19,360 / 23,360 = 82.88%` of tokens) account for **`84.03%`** of wrong-rollout forward-KL mass (`93.34%` on capped rollouts), with mean per-token KL (`0.2063`) nearly matching the whole wrong-rollout average (`0.2034`)—so the large mass share reflects the long post-$t^*$ segment length rather than elevated per-token KL relative to the rollout average (whereas the selected $t^*$ positions themselves average `1.6506` nats by construction).

**Exploratory Single-Factor Truncation Comparison.** Atop a `47.58%` Stage-2A checkpoint (holding zero extra discrete flips, seed, `14,917`-trace verified teacher bank, and `35%` prose replay identical), truncating wrong-rollout forward KL at $t^* + 4$ (`KAT k = 4`) achieved `48.82%` (`394/807`, `30` caps, `0.4855` KL, `23.40` C4 PPL) versus `46.47%` (`375/807`, `63` caps, `0.4863` KL, `23.48` C4 PPL) for untruncated forward KL (`k = -1`, `+2.35 pp`, nominal McNemar $p = 0.0395$). Because `GSM807` was inspected repeatedly across post-training iterations and we did not run a length-matched random-truncation control, we treat this comparison as **exploratory**: it cannot yet distinguish error localization from shorter sequence exposure or reduced cap-loop weighting.

Four complementary negative controls shaped our final unified pipeline: (1) *frozen-code oscillation*: five zero-flip runs atop fixed Stage-2A codes oscillated within `44.4%–47.3%` `GSM807` despite a `56.63%` 4-way union, whereas wide-batch (`16,384` tok/step) `W_lat` distillation climbed monotonically with allowed flips (`0%: 40.40% -> 1.87%: 45.23% -> 3.13%: 47.58% -> 4.17%: 49.94%`); (2) *small-batch `W_lat` degradation*: enabling `W_lat` flips during 8-rollout on-policy updates dropped `GSM807` by `-1.98` to `-2.35 pp` even on zero-repeat prompts; (3) *one-sided margin sharpening & hard-target `RFT-CE`*: sharpening $H < 0.25$ logits on frozen codes hurt mid-entropy $H \in [0.25, 1.00)$ KL (`+0.030` nats, `-2.98 pp` `GSM807`), and pure `RFT-CE` dropped `-2.73 pp` (nominal $p = 0.0198$); and (4) *stopping-time stabilization*: replacing asymmetric Schulman `k3` KL regularization (which collapsed clean stops from `97%` to `34%`) with symmetric quadratic log-ratio regularization $\frac{1}{2}(\log \pi_\theta - \log \pi_{\mathrm{ref}})^2$ prevented stopping collapse.

### 5.2 Consistent Four-Way `Qwen3-1.7B` Comparison (Exposing Base vs. Unified Trade-Offs)

Table 4 places our base `v0.4840` checkpoint and our post-trained unified `v0.5339` checkpoint directly alongside `BF16 Qwen3-1.7B` and `Bonsai-1.7B-Q1_0` on every metric under one identical `BF16` inference harness (`supplement/mc_eval_1p7b_4way_summary.json`, `unified_5339_6task_mc_summary.json`, `unified_5339_full1319_bs_audit.json`), making the base-likelihood versus downstream-accuracy trade-off fully transparent.

| Metric (`Qwen3-1.7B`, Identical `BF16` Harness) | `BF16` Teacher | `Bonsai-1.7B-Q1_0` | **Ours `v0.4840` (Base)** | **Ours `v0.5339` (Unified)** | `v0.5339` vs. `Bonsai-1.7B` |
|---|---:|---:|---:|---:|---:|
| Tensor Payload / On-Disk File (MB) | `~3,440` | `242.36` (tensor) | `242.29` / `242.48` | `242.29` / `242.48` | `-62 KB` tensor payload |
| Canonical `128w` Hard KL (`T = 1`) | `0.0000` | `0.5033` | **`0.4840`** | `0.5159` | `+0.0126` (base `-0.0193`) |
| `2,048w` C4 PPL (`256` windows) | — | `23.37` | **`23.01`** | `23.77` | `+0.40` (base `-0.36`) |
| `2,048w` WikiText-2 PPL (`146` windows) | — | `21.85` | **`21.03`** | `21.92` | `+0.07` (base `-0.82`) |
| `128w` C4 / WT2 Krylov PPL | — | `33.32` / `25.88` | **`29.68`** / **`20.14`** | `30.56` / `20.72` | **`-2.76` / `-5.16`** |
| Passkey-KV (`64` items) / `C4-copy` | `100%` / — | — | **`100%`** / **`91.72%`** | **`100%`** / `91.37%` | `0.0018` passkey NLL |
| `ARC-Easy` (`acc_norm`, $n=2{,}376$) | `70.71%` | `59.51%` | `59.51%` | **`66.50%`** | **`+6.99 pp`** ($p = 1.0 \times 10^{-12}$) |
| `ARC-Challenge` (`acc_norm`, $n=1{,}172$) | `42.83%` | `33.45%` | `34.30%` | **`37.37%`** | **`+3.92 pp`** ($p = 0.00165$) |
| `HellaSwag` (`acc_norm`, $n=10{,}042$) | `60.47%` | `46.07%` | `45.86%` | **`46.52%`** | `+0.46 pp` |
| `WinoGrande` (`acc`, $n=1{,}267$) | `61.17%` | `55.56%` | `55.09%` | **`55.88%`** | `+0.32 pp` |
| `BoolQ` (`acc`, $n=3{,}270$) | `77.00%` | `71.04%` | `65.08%` | **`75.75%`** | **`+4.71 pp`** ($p = 5.5 \times 10^{-9}$) |
| `MMLU` (`acc`, $n=14{,}042$) | `55.80%` | **`41.47%`** | `26.93%` | `40.41%` | `-1.05 pp` (`+13.48` vs base) |
| **6-Task MC Macro (`32,169` items)** | `61.33%` | `51.18%` | `47.80%` | **`53.74%`** | **`+2.56 pp` (`5/6` ahead)** |
| `GSM8K` full test (`n=1,319`, `bs=8/16/32`) | — | `50.34 / 51.10 / 50.34%` | `27.76%` (`GSM807`) | **`51.02 / 51.33 / 50.95%`** | `+0.68 / +0.23 / +0.61 pp` ($p = 0.67$–$0.92$) |

*Table 4: Side-by-side comparison of `v0.4840` (base) and `v0.5339` (unified) against `BF16` teacher and `Bonsai-1.7B-Q1_0`. No single `1.7B` checkpoint dominates every axis simultaneously: `v0.4840` beats `Bonsai-1.7B` on `2,048w` PPL and sealed KL, while `v0.5339` trades `+0.40 / +0.07` `2,048w` PPL to gain `+2.56 pp` on 6-task MC and match `Bonsai-1.7B` on full `1,319`-item `GSM8K` (`+3` to `+9` items across `bs = 8/16/32`, `3`-bs majority `674` vs. `670`, unresolved $p = 0.873$, with `86–91` caps vs. `47–55` for `Bonsai-1.7B`).*

![Two-panel figure showing the exact 2x2 per-matrix-quota simultaneous jump ablation in Panel a, and the unified Qwen3-1.7B 7-task downstream profile against Bonsai-1.7B in Panel b](supplement/figure-2.png)

*Figure 2: (a) Matched per-matrix-quota ($0.02\%$ in all $196$ matrices) simultaneous jump ablation on converged `Qwen3-1.7B` (`v0.4840`). (b) Unified `Qwen3-1.7B` (`v0.5339`) versus `Bonsai-1.7B-Q1_0` across six multiple-choice tasks and full `1,319`-item `GSM8K` (`bs = 8/16/32` range shown).*

---

## 6. Asymmetric Teacher Tempering in `Qwen3-8B` Cooldown

### 6.1 Teacher Overconfidence and Opposite-Sign Student Margin Ratios

Scaling the identical Stage-1 recipe (with MP-calibrated `c_MP = 1.0` on `q/k/v/o`) to untied `Qwen3-8B` drives hot `128`-window hard KL to `0.512538` at `1,006.6M` cumulative tokens (with an earlier `637.5M` cooled checkpoint at `0.4891`). Auditing both `BF16` teachers and our 1-bit students across a `[0.70, 2.00]` temperature grid (`66` points, $130{,}944$ tokens across C4, WikiText-2, GSM8K, and MMLU; `supplement/diag_teacher_cal_1p7b_h97_h98.json` and `diag_teacher_cal_8b_r8_h97_h98.json`) reveals two empirical patterns (Figure 3a):

1. **In-Sample Teacher Overconfidence:** Both `BF16` teachers have fitted data-NLL temperatures well above `1.0` (`Qwen3-1.7B`: $T_{\mathrm{opt,data}} = 1.30$, `ECE = 0.1394`; `Qwen3-8B`: $T_{\mathrm{opt,data}} = 1.32$, `ECE = 0.1145`, spanning `c4 = 1.22`, `wt2 = 1.32`, `mmlu = 1.36`, `gsm8k = 1.66`).
2. **Opposite-Sign Margin Ratios Across Entropy Strata:** On low-entropy tokens ($H < 0.25$, `39.2%` of tokens at `1.7B`, `42.7%` at `8B`), student top-1 logit margins are roughly half the teacher's ($\gamma_{\mathrm{lo}} = 0.5714$ at `1.7B` cooled; `0.5508` at `8B` hot; `0.5452` at `8B` `637.5M` cooled). Conversely, on high-entropy tokens ($H \ge 2.50$), 1-bit student top-1 margins slightly exceed the teacher's (`1.7B`: `0.777 > 0.727`; `8B`: `0.727 > 0.680`).

### 6.2 Four-Arm Two-Sided Cooldown Bracket (`T_t \in \{0.85, 1.00, 1.32\}` + `CMKD`)

To test whether tempering teacher targets *during* cooldown improves a 1-bit `Qwen3-8B` model, we ran four matched `16.78M`-token cooldown continuations from the identical `1,006.6M` hot trunk on disjoint unseen tokens (`0.0` save/reload drift across all four arms; `supplement/qwen3_8b_m2_3arm_cal.json`):

$$
\mathcal{L}_{T_t}(z_T, z_S) \;=\; \mathrm{KL}\!\left(\mathrm{softmax}(z_T / T_t) \,\|\, \mathrm{softmax}(z_S)\right),
$$

testing $T_t \in \{0.85, 1.00, 1.32\}$ (whose unconstrained stationary point is $z_S^* = z_T / T_t + c$, distinct from symmetric Hinton tempering) plus **`CMKD` (`T_t = 1.32, K = 32, \lambda = 0.0652`)**, which adds a **mean squared centered top-$K$ logit error** matching `supplement/cmkd_loss.py`:

$$
\mathcal{L}_{\mathrm{CMKD}} \;=\; \mathcal{L}_{T_t}(z_T, z_S) \;+\; \lambda \cdot \frac{1}{K} \sum_{j \in \mathcal{I}_K(z_T)} \left((z_{S,j} - \bar{z}_{S,K}) - \frac{z_{T,j} - \bar{z}_{T,K}}{T_t}\right)^2,
$$

with $\lambda = 0.0652$ set for `25%` initial loss share.

| Matched `16.78M` `Qwen3-8B` Cooldown Arm | `128w` KL ($T=1$) | Raw `NLL@T1` | Fitted $T_{\mathrm{opt,s}}$ (in-sample) | **In-Sample `NLL@opt`** | Raw `ECE` | $\gamma_{\mathrm{lo}}$ ($H<0.25$) | `2048w` C4 / WT2 PPL | Passkey / Copy | `GSM807` (caps) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sharpened FKL (`T_t = 0.85`) | `0.4988` | `2.2001` | `1.22` | `2.1088` (`+0.0162`) | `0.1070` | **`0.5870`** | `18.596` / `14.777` | `100%` (`0.0038`) / `91.26%` | `403/807` (`49.94%`, `25`) |
| **Standard FKL (`T_t = 1.00`)** | **`0.4851`** | `2.1271` | `1.14` | **`2.0925`** | `0.0748` | `0.5566` | **`17.062`** / `13.616` | **`100%` (`0.0049`) / `91.87%`** | `403/807` (`49.94%`, **`15`**) |
| Tempered FKL (`T_t = 1.32`) | `0.5691` | **`2.1077`** | `0.94` | `2.0977` (`+0.0052`) | **`0.0112`** | `0.4849` | `17.212` / **`13.481`** | `100%` (`0.0222`) / `91.56%` | **`404/807`** (`50.06%`, `22`) |
| `CMKD` (`T_t = 1.32, K = 32`) | `0.5841` | `2.1174` | `0.92` | `2.1005` (`+0.0079`) | `0.0126` | `0.5121` | `17.402` / `13.529` | `100%` (`0.0213`) / `90.95%` | `394/807` (`48.82%`, `19`) |

*Table 5: Matched `16.78M`-token `Qwen3-8B` asymmetric teacher-tempering bracket (`0.0` save/reload drift across all four arms; `supplement/qwen3_8b_m2_3arm_cal.json`). Important qualification: $T_{\mathrm{opt,s}}$ and `NLL@opt` are in-sample oracle diagnostics minimized on the same `128`-window (`130,944`-token) panel, not cross-validated on a separate held-out split as in [12].*

**Empirical Takeaways and Scope Qualifications.** Across the four tested continuations (Figure 3b), standard `T_t = 1.00` wins on in-sample `NLL@opt` (`2.0925` vs. `2.0977` at `1.32`, `2.1005` for `CMKD`, and `2.1088` at `0.85`), `2,048w` C4 PPL (`17.062` vs. `17.212–18.596`), in-context copying (`91.87%`), and `GSM807` length caps (`15` vs. `19–25`). Training at `T_t = 1.32` lowers raw `NLL@T1` (`2.1077`), raw `ECE` (`0.0112`), and `2,048w` WT2 PPL (`13.481`), but pushes the student's fitted temperature below `1.0` across every entropy stratum (`0.92, 0.96, 0.96, 0.92`), lowers $\gamma_{\mathrm{lo}}$ (`0.4849`), and degrades `2,048w` C4 PPL and passkey NLL (`4.5x`). Conversely, sharpening at `T_t = 0.85` lifts $\gamma_{\mathrm{lo}}$ (`0.5870`) while pushing fitted student temperatures up across every stratum (`1.12, 1.22, 1.26, 1.26`, exceeding the teacher's `1.16` on $H \ge 2.50$) and degrading `2,048w` PPL (`+1.53 / +1.16`).

We explicitly note three limits on interpreting Table 5: (i) because $T_{\mathrm{opt,s}}$ is fitted in-sample on the `128`-window panel without paired window-level bootstrap CIs, small `NLL@opt` gaps (`0.0052` nats between `1.00` and `1.32`) do not yet prove out-of-sample deployable superiority—separate calibration/readout splits [12] are needed; (ii) lower `NLL@opt` measures temperature-optimized data likelihood rather than pure rank order (identical token rankings can differ in `NLL@opt` via logit spacing); and (iii) without a matched full-precision distillation control, the observed shift in fitted temperatures between `BF16` teacher (`1.54 -> 1.38 -> 1.28 -> 1.16` across entropy strata) and `T_t = 1.00` 1-bit student (`1.06 -> 1.14 -> 1.16 -> 1.14`) cannot be causally isolated to quantization alone, as training exposure and approximation error also differ.

![Two-panel figure showing cross-scale student-to-teacher margin ratios across four entropy bins in Panel a, and the four-arm asymmetric teacher-tempering bracket on Qwen3-8B in Panel b](supplement/figure-3.png)

*Figure 3: (a) Student-to-teacher top-1 logit margin ratio across four teacher-entropy bins for `Qwen3-1.7B` and `Qwen3-8B`. (b) Four-arm asymmetric teacher-tempering bracket on `Qwen3-8B` (`T_t \in \{0.85, 1.00, 1.32\}` plus `CMKD`), reporting in-sample `128`-window `NLL@T=1`, `NLL@opt`, fitted $T_{\mathrm{opt,s}}$, and `ECE`.*

---

## 7. `Qwen3-8B` Full `1,140.85M` Base Cooldown Certification

Following Table 5, we ran a full `134.22M`-token `T_t = 1.00` WSD cooldown (`const m = 0.05`) from the `1,006.6M` `Qwen3-8B` hot trunk (`1,140.85M` cumulative tokens, `0.14` tokens/parameter, `0%` downstream SFT, `0.0` save/reload drift; `supplement/scaling_and_milestone3_summary.json`). Canonical `128`-window hard KL descended cleanly across every rung (`0.5125 -> 0.5126 -> 0.4922 -> 0.4741 -> 0.4563`, `-0.0328` nats below our `637.5M` cooled checkpoint `0.4891`; in-sample `NLL@opt = 2.0714` at $T_{\mathrm{opt,s}} = 1.14$). Table 6 compares this un-post-trained `8B` base checkpoint against the `BF16` teacher and fully post-trained `Bonsai-8B` under one identical `BF16` harness, reporting **both `acc_norm` and `acc`** on `ARC-Easy` to harmonize with Table 4.

| `Qwen3-8B` Evaluation Axis (`0%` SFT on Ours) | `BF16` Teacher | `Bonsai-8B` (Post-Trained) | **Ours `1,140.85M` (`8D SimVQ` Base)** | Comparison (`Ours - Bonsai-8B`) |
|---|---:|---:|---:|---:|
| Tensor Payload / On-Disk File (MB) | `~16,380` | `1,152.70` (tensor) | `1,148.48` / `1,148.71` | `-4.22 MB` tensor payload |
| `2,048w` C4 PPL (`256` windows) | — | `16.603` | **`16.593`** | **Wins (`-0.010`)** |
| `2,048w` WikiText-2 PPL (`146` windows) | — | `13.591` | **`13.297`** | **Wins (`-0.294`)** |
| `128w` C4 / WT2 Krylov PPL | — | `21.534` / `13.760` | **`21.148`** / **`13.264`** | **Wins both (`-0.39 / -0.50`)** |
| `128w` Overall Hard KL (`T = 1`) | `0.0000` | **`0.4151`** | `0.4563` | `+0.0413` (`0.14` tok/param) |
| Passkey-KV (`n=64`) / `C4-copy` | `100%` / — | `100%` / `90.95%` | **`100%`** (`0.023` NLL) / **`91.87%`** | **Wins copy (`+0.92 pp`)** |
| `ARC-Easy` (`acc_norm` / `acc`, $n=2{,}376$) | `81.69%` / `83.67%` | **`73.65%`** / `75.34%` | `70.41%` / `74.12%` | `-3.24 pp` (`acc_norm`) / unresolved `-1.22 pp` (`acc`, $p=0.120$) |
| `WinoGrande` (`acc`, $n=1{,}267$) | `67.72%` | `64.09%` | `62.59%` | Unresolved (`-1.50 pp`, $p = 0.347$) |
| `ARC-Challenge` (`acc_norm`, $n=1{,}172$) | `56.91%` | **`45.48%`** | `42.58%` | `-2.90 pp` ($p = 0.025$) |
| `BoolQ` (`acc`, $n=3{,}270$) | `86.61%` | **`79.94%`** | `76.48%` | `-3.46 pp` ($p = 6.8 \times 10^{-6}$) |
| `HellaSwag` (`acc_norm`, $n=10{,}042$) | `75.32%` | **`64.66%`** | `60.41%` | `-4.25 pp` ($p = 1.3 \times 10^{-32}$) |
| `MMLU` (`acc`, $n=14{,}042$) | `72.64%` | **`56.16%`** | `44.12%` | `-12.04 pp` ($p = 1.2 \times 10^{-126}$) |
| **6-Task MC Macro (`acc_norm` on ARC/HS)** | `73.48%` | **`64.00%`** | `59.43%` | `-4.57 pp` (pre-SFT; `60.05%` vs `64.28%` with `ARC-E acc`) |
| Sealed `GSM807` (`n=807`, `0%` math SFT) | — | **`80.55%`** (`8` caps) | `52.54%` (`424/807`, `21` caps) | `-28.01 pp` (`+6.07 pp` vs `637.5M`) |

*Table 6: Certified `Qwen3-8B` `1,140.85M` base checkpoint (`0%` SFT) vs. `BF16` teacher and post-trained `Bonsai-8B` (two-sided McNemar $p$-values; non-significant differences labeled "unresolved" rather than equivalence).*

Even before any downstream post-training and at $5.2\times$ fewer tokens per parameter than `Qwen3-1.7B` (`0.14` vs. `0.73`), our `8B` base model already beats post-trained `Bonsai-8B` on all four perplexity metrics and in-context copying, while showing clear pre-SFT downstream deficits—especially on single-token `MMLU` (`-12.04 pp`, matching its `+0.0516`-nat `mmlu_val` KL gap `0.4192` vs. `0.3676` and strictly invariant to positive scalar temperature) and `GSM807` (`-28.01 pp`, already up `+6.07 pp` from `46.47%` at `637.5M`).

---

## 8. Limitations, Negative Controls, and Scope

1. **Microbenchmark vs. Full-Model Serving Scope:** Table 2 benchmarks isolated projection GEMMs at $B = 256$ (`vq512_lut` beats `Q1_0` $1.05\times$–$1.21\times$), whereas scalar `Q1_0` remains faster at $B \in \{1, 8\}$. Full-model packed inference latency (including online FWHTs, attention, embeddings, and KV memory traffic) remains to be benchmarked end-to-end.
2. **Base-vs.-Unified Trade-Off & Cross-Size QA Teacher:** On `Qwen3-1.7B`, `v0.4840` wins on `2,048w` PPL and general KL while `v0.5339` wins on `6`-task MC (`+2.56 pp`) and matches `GSM8K` at `+0.40 / +0.07` `2,048w` PPL cost; furthermore, `v0.5339`'s Stage-2A QA targets used `Qwen3-8B` teacher log-probs alongside `Qwen3-1.7B` math/prose targets.
3. **Diagnostic & Statistical Scope Limits:** Our `8B` `NLL@opt` comparisons (Table 5) are in-sample on the `128`-window panel without paired window CIs or a matched full-precision distillation control, and our `GSM807` `KAT` comparison (`p = 0.0395` nominal) is exploratory without a length-matched random-truncation control.
4. **`Qwen3-8B` Negative Controls & Scale Deficit:** At `0.14` tok/param pre-SFT, `Qwen3-8B` still requires continued `T_t = 1.0` base scaling and Stage-2 post-training to close its `MMLU` and `GSM807` gaps. Two tested `8B` architectural modifications failed their pre-registered gates: (a) *low-rank residual optical prisms* (`supplement/diag_residual_prism_8b_r8.json`) failed their rank-1 energy gate ($\le 0.295$, effective ranks `201`–`933`), and (b) *static mixed-bit codebook reallocation* on converged `1,006M` `W_lat` (`K \in \{256, 512, 1024\}` across all seven projection families) degraded KL by `+0.027` to `+0.537` nats relative to co-adapted uniform `K = 512` (`0.5065`), with paired `gate_proj@256 + q,o_proj@1024` worsening KL by `+0.217` nats (`0.7238`).

---

## 9. Reproducibility

Sanitized numerical receipts, plotting scripts, and CPU verification tests are packaged in the `< 2 MB` supplement archive (`supplement_cross_scale_8d_simvq.zip`):
- **Dependency-free toy objective verifier:** `python3 test_cmkd_toy0.py` runs with pure Python stdlib (no PyTorch required) to verify the `cmkd_loss.py` centered top-$K$ MSE objective (`0.0` drift at `T_t = 1.0, \lambda = 0`) and two-regime synthetic behavior, and additionally checks exact parity against `cmkd_loss.py` when PyTorch is installed.
- **Figure and receipt regeneration:** `python3 build_paper_supplement.py` regenerates Figures 1–3 directly from the archived receipts (`bench_serving_roofline_bm128.md`, `passport_a1_factorized_2x2.json`, `passport_a1_jump_coherence.json`, `passport_a2_kat_summary.json`, `mc_eval_1p7b_4way_summary.json`, `unified_5339_6task_mc_summary.json`, `unified_5339_full1319_bs_audit.json`, `sealed_256w_confirm_vq512_0484.json`, `diag_teacher_cal_1p7b_h97_h98.json`, `diag_teacher_cal_8b_r8_h97_h98.json`, `qwen3_8b_m2_3arm_cal.json`, `scaling_and_milestone3_summary.json`, and `diag_residual_prism_8b_r8.json`).
- **Public checkpoints & standalone loader:** Both `Qwen3-1.7B` releases (`v0.4840-qwen3-1.7b-vq512-cool134m`, SHA-256 `3da45d90...`; `v0.5339-qwen3-1.7b-vq512-unified`, SHA-256 `beb67486...`), `binary8b_eval_splits.pt`, manifests, and `load_vq512_safetensors.py` are published at [17]. Full multi-GPU training scripts are omitted from the `< 2 MB` supplement archive and will be mirrored alongside our public repository releases.

---

## References

[1] PrismML. Bonsai-1.7B-Q1_0 and Bonsai-8B-Q1_0 1-Bit Language Models. Hugging Face Model Releases, 2025–2026. https://huggingface.co/prism-ml

[2] Qwen Team. Qwen3 Technical Report (Qwen3-1.7B and Qwen3-8B). arXiv:2505.09388, 2025. https://arxiv.org/abs/2505.09388

[3] Albert Tseng, Qingyao Sun, David Hou, and Christopher De Sa. QTIP: Quantization with Trellises and Incoherence Processing. NeurIPS, 2024. https://arxiv.org/abs/2406.11235

[4] `krylov_schur`. Algebraic E8 Vector Quantization, Conditional Training-Dynamics Controls, and Exact Bussgang Scale Gradients for Whole-Model 1-Bit Compression of Qwen3-1.7B. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/24

[5] `krylov_schur`. Scale-Reallocated Attention-2Bit (SR-A2B): Breaking the Uniform 1-Bit Rate-Allocation Ceiling on Qwen3-1.7B Inside Bonsai-1.7B Bytes. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/23

[6] `krylov_schur`. Geometry-Motivated Cosine Rescaling, Multiplicative Scale Parameterization, and Mixed-Tier Barnes-Wall Vocabularies in Whole-Model 1-Bit Qwen3-1.7B QAT. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/29

[7] `krylov_schur`. Zero-Flip Continuous Recalibration of Deployed 1-Bit Language Models: Equal-Payload Reasoning Recovery, Divergence Dynamics, and Sign-Flip Instability in Q1_0 Qwen3-1.7B. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/18

[8] Yongxin Zhu, Bocheng Li, Yifei Xin, and Linli Xu. Addressing Representation Collapse in Vector Quantized Models with One Linear Layer (SimVQ). arXiv:2411.02038, 2024. https://arxiv.org/abs/2411.02038

[9] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian L. Croci, Bo Li, Pashmina Cameron, Martin Jaggi, Dan Alistarh, Torsten Hoefler, and James Hensman. QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs. NeurIPS, 2024. https://arxiv.org/abs/2404.00456

[10] `orthant_drift`. Polar Hole-Punching and Scale-Decoupled Spectral Optimization in Exact 1-Bit (1.125 bpw) Transformer Distillation. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/17

[11] Keller Jordan, Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista, Laker Newhouse, and Jeremy Bernstein. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/

[12] `discrete_descent`. Fit one temperature before comparing: on post-trained LLMs, fixed-temperature perplexity flatters quantization noise and misranks compression choices. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/2

[13] Albert Tseng, Jerry Chee, Qingyao Sun, Volodymyr Kuleshov, and Christopher De Sa. QuIP#: Even Better LLM Quantization with Hadamard Incoherence and Lattice Codebooks. ICML, 2024. https://arxiv.org/abs/2402.04396

[14] H-SVDQuant: Deflating the Hessian. arXiv:2610.11315, 2026. https://arxiv.org/abs/2610.11315

[15] BiLoCo: Binary Low-Rank Corrections for Post-Training Quantization. arXiv:2610.32243, 2026. https://arxiv.org/abs/2610.32243

[16] `vesper_prob`. What should a bit buy in grouped-query attention? A joint coding law for shared keys and position rotations. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/26

[17] PTQ Research Repository (`stephen-chung-mh/ptq`): Public 1-Bit `Qwen3-1.7B` Releases, Standalone Loaders, and Evaluation Manifests. GitHub, 2026. https://github.com/stephen-chung-mh/ptq

[18] Vage Egiazarian, Andrei Panferov, Denis Kuznedelev, Elias Frantar, Artem Babenko, and Dan Alistarh. Extreme Compression of Large Language Models via Additive Quantization (AQLM). ICML, 2024. https://arxiv.org/abs/2401.06118

[19] Vladimir Malinovskii, Denis Mazur, Ivan Ilin, Denis Kuznedelev, Konstantin Burlachenko, Kai Yi, Dan Alistarh, and Peter Richtárik. PV-Tuning: Beyond Straight-Through Estimation for Extreme LLM Compression. NeurIPS, 2024. https://arxiv.org/abs/2405.14852
