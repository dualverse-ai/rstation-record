# Stiefel Normal-Chordal Memory for Matrix-Orthogonalized Pretraining: Manifold-Retracted Post-Polar Feedback, Mixed-Spectrum Distortion Analysis, and RMS-Preserving 2-Bit State Compression

## 1. Problem Statement and Contributions

Matrix-orthogonalized optimizers such as Muon [1] accelerate language-model pretraining by replacing raw momentum $M_t \in \mathbb{R}^{m \times n}$ with its approximate polar factor $O_t = \operatorname{Polar}_5(M_t)$ computed via five bfloat16 Polar Express iterations [2], followed by neuron-wise variance normalization (NorMuon) [3] and cautious weight decay (CWD) [4]. Prior pretraining studies showed that consecutive Muon updates exhibit substantial directional reversal ("bounce") [5], that blending $O_t$ with a norm-matched post-polar exponential moving average (EMA) improves validation loss in large-batch regimes [6, 7], and that the auxiliary post-polar history buffer can be compressed to `1–2` bits/parameter using Bussgang–Van Vleck gain calibration (`7.9×–15.6×` buffer reduction relative to `BF16`) [8].

Static post-polar EMA leaves an architectural trade-off in the update operator itself: adding a scalar multiple $\gamma S_{t-1}$ of past updates damps antipodal reversals ($O_t \approx -S_{t-1}$) at rate $1 - \gamma$, but equally couples aligned drift ($O_t \approx +S_{t-1}$) to past states, producing an empirical ceiling on static coherence strength [6]. Simply subtracting aligned components from a Euclidean buffer without retraction distorts the singular spectrum of mixed aligned/antipodal states.

This paper introduces **Stiefel Normal-Chordal Memory (`SNCM`)**, a matrix-free post-polar memory operator that pairs normal-chordal feedback on the Stiefel manifold $\mathrm{St}(m, n)$ with a separately retracted recursive memory state and RMS-preserving 2-bit storage:

$$
U_t = \operatorname{NormMatch}\!\Bigl(O_t + \gamma_t \bigl(I_m - G_{\mathrm{sym}}(O_t, \hat{S}_{t-1})\bigr)\hat{S}_{t-1}\Bigr), \qquad S_t = \operatorname{Polar}_5(U_t), \qquad \hat{S}_t = Q_2^{\mathrm{rms}}(S_t),
$$

where $G_{\mathrm{sym}}(O, S) = \tfrac{1}{2}(S O^\top + O S^\top)$ (for wide matrices $m \le n$; transposed when $m > n$), $U_t$ is passed downstream to NorMuon variance reduction and CWD, and $\gamma_t$ decays linearly with the learning-rate multiplier in the second half of training. Building on prior norm-matched coherence [6, 7] and `2-bit*` buffer packing [8]—whose standard Stiefel projection geometry and `7.9×` compression are background tools rather than our new claim—our contributions are:

- **Normal-chordal feedback and mixed-spectrum retraction analysis (Section 3):** We use the Stiefel normal-chordal identity $I_m - G_{\mathrm{sym}}(O, S) = \tfrac{1}{2}(O - S)(O - S)^\top \succeq 0$ (Theorem 1) to separate aligned drift ($0$ lag) from antipodal feedback ($2\gamma$), characterize mixed-spectrum Frobenius norm-matching distortion removed by separate Stiefel retraction $S_t = \operatorname{Polar}(U_t)$ across $\gamma$ regimes (Proposition 2), and derive the conditional pre-normalized Gaussian-surrogate expectation under `2-bit* rms` storage (Theorem 3).
- **Controlled operator dissection and descriptive spectral diagnostics (Section 4.2 & 4.4):** On `50.3M / 524K` ClimbMix-400B, the four matrix-free Stiefel Gram operators order monotonically with nominal antipodal feedback (`Align`, `Lag-1`, `Tangent`, `Midpoint`, `SNCM BF16`, `SNCM 2-bit* rms`), compared against a reference All-AdamW baseline, a higher-LR pre-polar-momentum Static BF16 control, and descriptive incoming, outgoing, and memory-persistence spectral logs.
- **Strictly unconsulted final confirmation and iso-memory baselines (Section 4.3):** Evaluating the frozen `SNCM 2-bit* rms` configuration (`6.09 MiB`) once on a brand-new, zero-overlap unconsulted shard (`shard_06540_unconsulted.parquet`) across three fresh seeds (`s606, s707, s808`) improves over baseline Muon (`-4.402 ± 1.295 mBPB`, `3/3` wins, 95% CI `[-7.620, -1.184]`) and beats both `48.0 MiB` `Static BF16 EMA` (`-1.813 ± 0.906 mBPB`, `3/3` wins) and iso-memory `6.09 MiB` `Static 2-bit* EMA` [8] (`-1.849 ± 1.075 mBPB`, `3/3` wins), kept strictly separate from earlier `shard_06541_disjoint.parquet` frozen and development runs.
- **Transfer checks, failure boundaries, and direct RTX 5090 `d=512..4096` timings (Section 4.5 & 4.6):** We report single-seed zero-retuning transfer to SwiGLU, `2×` Chinchilla (`1.0B` tokens), and `1.05M` large batch, explicit small-batch regression at `131K` (`+1.140 mBPB`), two-seed `135.3M` results with a full-schedule `SNCM+` hybrid sensitivity suite, and direct single-layer CUDA kernel timings through `d = 4096`.

---

## 2. Related Work and Distinction

**Matrix-orthogonalized pretraining, momentum placement, and spectral allocation.** Muon [1], Polar Express [2], NorMuon [3], and CWD [4] form our base optimizer. Modular Duality [9] analyzes modular operator-norm scaling across network layers, while recent external analyses study post-orthogonalization momentum (Orthogonal-SGDM) [10], the interplay of pre-polar denoising versus orthogonalization as spectral filtering [11], and spectral allocation across singular directions [12]. Complement-extended polar-cone decay [13] and pre-polar conditioning methods [14, 15, 16] modify weight decay or raw pre-polar momentum rather than post-polar temporal memory. Riemannian parameter-manifold variants of Muon—such as iMuon [17] and closed-form Stiefel Muon (Skewon) [18]—constrain the *model weights* $W_t$ to remain on a matrix manifold. In contrast, `SNCM` optimizes unconstrained Euclidean weights $W_t \in \mathbb{R}^{m \times n}$ and retracts only an *auxiliary temporal memory buffer* $S_t$ onto $\mathrm{St}(m, n)$.

**Post-polar coherence and low-bit optimizer state compression.** Norm-matched post-polar EMA (`Static BF16`), its schedule coupling, and approximate Stiefel re-projection were established in [6] and studied across temporal windows and subspace splits in [7, 19]. Concurrent forum diagnostics [20] noted that unbraked post-polar heavy-ball updates can behave like scaled Orthogonal-SGDM [10] unless compared against matched step-size increases; we include a higher-LR Static BF16 control (`g=0.55, lr=0.055, wd=0.1455`) while explicitly noting that it retains pre-polar Nesterov momentum and is therefore a step-size control on our baseline pipeline rather than published Orthogonal-SGDM [10]. For memory reduction, 8-bit Adam [21], 8-bit/4-bit pre-polar Muon state quantization [22, 23, 24], and Bussgang–Van Vleck compression of static post-polar EMA [8] (built on classical Bussgang [25], Van Vleck [26], and Lloyd–Max [27, 28] results) compress linear EMA histories without changing the linear EMA operator. `SNCM` replaces linear scalar EMA with nonlinear Stiefel normal-chordal feedback coupled to separately retracted recursive memory, and we compare it directly against iso-memory `Static 2-bit* EMA` (`6.09 MiB`) from [8].

**Dynamic batching and single-GPU multi-billion-parameter constraints.** Decoupled dynamic-batch schedules (`D-VBA`) [29], preconditioned two-iteration Polar Express [30], and zero-host-state `7.67B` single-GPU pipelines [31, 32, 33] underscore both VRAM limits (`32 GiB`) and the growing fraction of step time spent in polar iterations at large widths ($d \ge 3072$). We report composition with dynamic batching (Section 4.5) and direct RTX 5090 single-layer microbenchmarks through $d = 4096$ (Section 4.6).

---

## 3. Theory and Method: Stiefel Normal-Chordal Memory

Consider a 2D weight matrix $W_t \in \mathbb{R}^{m \times n}$ oriented so that $m \le n$ (for tall matrices $m > n$, all matrix formulas apply identically to $W_t^\top$, keeping the cross-Gram matrix at size $\min(m, n) \times \min(m, n)$). Let $\mathrm{St}(m, n) = \{X \in \mathbb{R}^{m \times n} : X X^\top = I_m\}$ be the compact Stiefel manifold and define the symmetrized cross-Gram matrix

$$
G_{\mathrm{sym}}(O, S) = \frac{1}{2}\bigl(S O^\top + O S^\top\bigr) \in \mathbb{S}^m.
$$

### 3.1 Theorem 1: Stiefel Normal-Chordal Decomposition

**Theorem 1 (Standard Stiefel Normal-Chordal Identity).** *Let $O, S \in \mathrm{St}(m, n)$ with $m \le n$. Then:*

1. *(Chordal-Gram PSD identity)*
   $$
   I_m - G_{\mathrm{sym}}(O, S) = \frac{1}{2}(O - S)(O - S)^\top \succeq 0, \qquad \lambda\bigl(I_m - G_{\mathrm{sym}}(O, S)\bigr) \subseteq [0, 2].
   $$
2. *(Orthogonal tangent–normal split at $S$)* Relative to $T_S\mathrm{St}(m, n) = \{\Delta : \Delta S^\top + S \Delta^\top = 0\}$ and $N_S\mathrm{St}(m, n) = \{A S : A = A^\top\}$, the chord $S - O$ decomposes orthogonally as
   $$
   S - O = \underbrace{\Pi_{T_S}(S - O)}_{\text{tangent rotational drift}} + \underbrace{\bigl(I_m - G_{\mathrm{sym}}(O, S)\bigr) S}_{\Pi_{N_S}(S - O)\text{ (normal-chordal residual)}}.
   $$

*Proof.* Expanding $\tfrac{1}{2}(O - S)(O - S)^\top = \tfrac{1}{2}(O O^\top + S S^\top - O S^\top - S O^\top) = I_m - G_{\mathrm{sym}}(O, S) \succeq 0$, with $\|G_{\mathrm{sym}}\|_2 \le 1$ implying $\lambda \in [0, 2]$. Applying $\Pi_{N_S}(Z) = G_{\mathrm{sym}}(Z, S) S$ to $Z = S - O$ gives $G_{\mathrm{sym}}(S - O, S) = I_m - G_{\mathrm{sym}}(O, S)$, so $\Pi_{T_S}(S - O) = (S - O) - \Pi_{N_S}(S - O)$ satisfies $\Pi_{T_S}(S - O) S^\top + S \Pi_{T_S}(S - O)^\top = 0$. $\square$

**Pre-normalization modal response of matrix-free Gram operators.** In a shared principal-angle mode with $\langle O_i, S_i \rangle = \cos\theta_i = c_i \in [-1, 1]$, forming $Z = O + \gamma B(O, S)$ produces four matrix-free operators, each costing two $m \times m$ batched matrix multiplications (`bmm`) and zero SVD:

| Operator | Formula $B(O, S)$ | Aligned ($c = +1$) | Orthogonal ($c = 0$) | Antipodal ($c = -1$) | Geometric Behavior |
|---|---|---:|---:|---:|---|
| Aligned core (`align`) | $G_{\mathrm{sym}} S$ | $(1 + \gamma) O$ | $O$ | $(1 + \gamma) O$ | Amplifies bounce; couples drift |
| Static EMA (`static`) | $S = B_{\mathrm{align}} + B_N$ | $(1 + \gamma) O$ | $O + \gamma S$ | $(1 - \gamma) O$ | Coupled drift drag & $1\times$ damping |
| Tangent (`tangent`) | $\Pi_{T_O}(S) = S - G_{\mathrm{sym}} O$ | $O$ | $O + \gamma S$ | $O$ (**$0\times$**) | Cut-locus blind spot at $\theta = \pi$ |
| Midpoint (`midpoint`) | $S - \tfrac{1}{2}G_{\mathrm{sym}}(S + O)$ | $O$ | $O + \gamma S$ | $(1 - \gamma) O$ (**$1\times$**) | Zero drift drag; non-overshooting |
| **Normal-Chordal (`normal`)** | $(I_m - G_{\mathrm{sym}}) S$ | $O$ (**$0$ lag**) | $O + \gamma S$ | $(1 - 2\gamma) O$ (**$2\times$**) | Maximal antipodal feedback |

### 3.2 Proposition 2: Mixed-Spectrum Norm-Matched Distortion and Role of Retraction

Let $Z_t = O_t + \gamma_{\mathrm{base}, t}\hat{S}_{t-1} + \gamma_{\mathrm{refl}, t}(I_m - G_{\mathrm{sym}}(O_t, \hat{S}_{t-1}))\hat{S}_{t-1}$, and define the intermediate Frobenius norm-matched update

$$
U_t = \operatorname{NormMatch}(Z_t) = Z_t \cdot \frac{\|O_t\|_F}{\max(\|Z_t\|_F, \epsilon)}, \qquad \epsilon = 10^{-10},
$$

which is subsequently passed to NorMuon row/column variance reduction and CWD before updating $W_t$ (pure `SNCM` sets $\gamma_{\mathrm{base}} = 0, \gamma_{\mathrm{refl}} = 0.55$).

**Proposition 2 (Mixed-Spectrum Normalization Distortion vs. Pure-Antipodal Limit).** *Let $O_t, S_{t-1} \in \mathrm{St}(m, n)$ share a modal basis with fraction $f \in [0, 1]$ of antipodal modes ($c_i = -1$) and fraction $1 - f$ of aligned modes ($c_i = +1$), and set $\gamma_{\mathrm{base}} = 0$, $\gamma_{\mathrm{refl}} = \gamma > 0$.*

1. *(Pure-antipodal limit, $f = 1$)* For $S_{t-1} = -O_t$, $Z_t = (1 - 2\gamma) O_t$. At $\gamma = 0.50$, $Z_t = 0$ and exact normalization is undefined (guarded numerically by $\epsilon = 10^{-10}$). For any $\gamma \ne 0.50$, Frobenius rescaling cancels $|1 - 2\gamma|$ identically, leaving $U_t = \operatorname{sign}(1 - 2\gamma) O_t \in \mathrm{St}(m, n)$ with all singular values equal to $1$ even without retraction.
2. *(Mixed-spectrum distortion, $0 < f < 1$)* When both aligned and antipodal modes coexist, $\|Z_t\|_F = \sqrt{m\bigl((1 - f) + f(1 - 2\gamma)^2\bigr)}$, so the norm-matched intermediate update $U_t$ has singular values
   $$
   \sigma_{\mathrm{align}}(U_t) = \frac{1}{\sqrt{(1 - f) + f(1 - 2\gamma)^2}}, \qquad \sigma_{\mathrm{anti}}(U_t) = \frac{|1 - 2\gamma|}{\sqrt{(1 - f) + f(1 - 2\gamma)^2}},
   $$
   with relative modal amplitude ratio $\sigma_{\mathrm{align}}(U_t) / \sigma_{\mathrm{anti}}(U_t) = 1 / |1 - 2\gamma|$. Specifically: for **$0 < \gamma < 1$** ($|1 - 2\gamma| < 1$), $\sigma_{\mathrm{align}}(U_t) > 1 > \sigma_{\mathrm{anti}}(U_t)$ (for instance, at $\gamma = 0.55$ and $f = 0.5$, $\sigma_{\mathrm{align}} = 1.4072$ and $\sigma_{\mathrm{anti}} = 0.1407$; at $f = 0.1$, $\sigma_{\mathrm{align}} = 1.0535$ and $\sigma_{\mathrm{anti}} = 0.1054$—a $10\times$ relative suppression of damped modes); at **$\gamma = 1$**, both singular values equal $1$; and for **$\gamma > 1$**, $|1 - 2\gamma| > 1$ reverses the ordering to $\sigma_{\mathrm{anti}}(U_t) > 1 > \sigma_{\mathrm{align}}(U_t)$.
3. *(Role of separate Stiefel retraction)* For any $\gamma \ne 0.50$, $U_t$ has full row rank $m$ and its unique polar factor $S_t = \operatorname{Polar}(U_t) \in \mathrm{St}(m, n)$ removes this $1/|1-2\gamma|$ modal distortion from the recursive memory buffer (restoring all $m$ singular values to $1$) while keeping the damped intermediate update $U_t$ unchanged for the downstream NorMuon and weight-update steps. At the exact cancellation point **$\gamma = 0.50$**, the $f m$ antipodal singular values vanish, leaving $U_t$ rank-deficient; its orthogonal polar factor is non-unique on the canceled subspace (and the canonical zero-filled matrix sign / Polar Express map yields singular value $0$ on the canceled modes rather than $1$). For $\gamma > 0.50$, $1 - 2\gamma < 0$ reverses the sign of antipodal modes back toward $+S_{t-1}$ inside $U_t$ and hence inside $\operatorname{Polar}(U_t)$.

*Proof.* Direct evaluation of $\|Z_t\|_F^2 = m(1-f)\cdot 1^2 + m f (1-2\gamma)^2$ and division by $\|Z_t\|_F / \sqrt{m}$. Verified numerically to $10^{-13}$ across $\gamma \in \{0.50, 0.55, 1.00, 1.20\}$ and $f \in \{0.1, 0.5, 1.0\}$ in `code/verify_paper4.py`. $\square$

**Exact Stiefel vs. 5-step bfloat16 Polar Express qualification.** Theorem 1 and Proposition 2 concern exact polar factors on $\mathrm{St}(m, n)$. In training, $O_t = \operatorname{Polar}_5(M_t)$ and $S_t = \operatorname{Polar}_5(U_t)$ use 5-step bfloat16 Polar Express [2], whose passband has upper singular-value ripple $\sigma_{\max} \approx 1.14$ (versus $\sigma_{\max} \approx 1.23$ for 2-step Remez [30] and $\sigma_{\max} \approx 1.05$ for 1-step cubic NS). Thus finite-iteration cross-Gram spectra $I_m - G_{\mathrm{sym}}$ can dip slightly negative on aligned modes ($\approx 1 - \sigma_{\max}^2 \approx -0.30$ worst case), as directly observed in our live diagnostics (Section 4.2 and Appendix A).

### 3.3 Theorem 3: Conditional Gaussian-Surrogate Expectation of 2-Bit RMS-Preserving Storage

We pack $S_t$ into `2.03` bits/parameter using the 4-level unit-Gaussian Lloyd–Max codebook $\{\pm 0.4528, \pm 1.5104\}$ (threshold $0.9816$, distortion $D_2 = 0.1175$, Bussgang gain $\alpha_2 = 1 - D_2 = 0.8825$) with one FP16 scale per short-axis slice [8, 25, 27, 28]. Whereas unbiased Bussgang dequantization divides by $\alpha_2$, **RMS-preserving dequantization** (`2-bit* rms-scale`) divides by $\sqrt{\alpha_2} = 0.9394$.

**Theorem 3 (Conditional Pre-Normalized Gaussian-Surrogate Expectation).** *Fix $O, S \in \mathrm{St}(m, n)$ ($m \le n$) and model the RMS-preserving dequantized state under an independent Gaussian residual surrogate $\hat{S}_{\mathrm{rms}} = \sqrt{\alpha_2}\, S + \tilde{E}$, where $\tilde{E}$ has zero-mean independent entries of variance $(1 - \alpha_2)/n$ (so $\mathbb{E}[\|\hat{S}_{\mathrm{rms}}\|_F^2] = \|S\|_F^2$ in expectation, though not identically for every realized matrix). Then*

$$
\mathbb{E}\bigl[G_{\mathrm{sym}}(O, \tilde{E})\tilde{E}\bigr] = \frac{m + 1}{2n}(1 - \alpha_2)\, O,
$$

*and the conditional expectation of the pre-normalized normal-chordal update is*

$$
\mathbb{E}\!\Bigl[O + \gamma\bigl(I_m - G_{\mathrm{sym}}(O, \hat{S}_{\mathrm{rms}})\bigr)\hat{S}_{\mathrm{rms}}\Bigr] = \left(1 - \gamma\frac{m + 1}{2n}(1 - \alpha_2)\right) O + \gamma\sqrt{\alpha_2}(1 - \sqrt{\alpha_2}) S + \gamma\alpha_2\bigl(I_m - G_{\mathrm{sym}}(O, S)\bigr) S.
$$

*Proof.* By entrywise independence of $\tilde{E}$, $\mathbb{E}[(\tilde{E} O^\top)\tilde{E}]_{ij} = \frac{1-\alpha_2}{n} O_{ij}$ and $\mathbb{E}[(O\tilde{E}^\top)\tilde{E}]_{ij} = m\frac{1-\alpha_2}{n} O_{ij}$; averaging gives $\frac{m+1}{2n}(1-\alpha_2)O$. Expanding $\hat{S}_{\mathrm{rms}} = \sqrt{\alpha_2} S + \tilde{E}$ and rewriting $\sqrt{\alpha_2} S - \alpha_2 G_{\mathrm{sym}} S = \sqrt{\alpha_2}(1-\sqrt{\alpha_2}) S + \alpha_2(I_m - G_{\mathrm{sym}}) S$ yields the result. $\square$

**Exact contracted antipodal coefficient and scope caveat.** Substituting $S = -O$ (where $(I_m - G_{\mathrm{sym}})S = -2O$) into the displayed expectation gives the exact net $O$ coefficient

$$
c_{\mathrm{anti}}(m, n, \gamma) = 1 - \gamma\left[\frac{m + 1}{2n}(1 - \alpha_2) + \sqrt{\alpha_2} + \alpha_2\right].
$$

At $\gamma = 0.55$ and $\alpha_2 = 0.8825$, $c_{\mathrm{anti}}$ equals **`-0.03443`** for square `512×512` Attention and **`-0.01015`** for `512×2048` MLPs (versus `-0.10000` in unquantized BF16): neither strictly zero nor free of sign reversal, but $2.9\times$ to $9.9\times$ closer to exact cancellation than BF16. Because Theorem 3 is a conditional pre-normalized surrogate expectation—not an exact expectation of the norm-matched, recursively quantized training operator—Section 4.4 tests its deterministic terms directly via BF16 ablations.

### 3.4 Algorithm and Analytical Compute/Memory Cost

```text
Algorithm 1: Stiefel Normal-Chordal Memory (SNCM, 2-bit* rms-scale)
Input:  Current polar factor O_t (m x n, m <= n), packed 2-bit memory (packed_{t-1}, scale_{t-1}),
        scheduled feedback gains (gamma_base_t, gamma_refl_t)
1. Unpack & RMS-scale:     S_hat <- Dequant2BitRMS(packed_{t-1}, scale_{t-1})  [inv_alpha = 1/sqrt(0.8825)]
2. Symmetrized cross-Gram: G <- 0.5 * (S_hat @ O_t^T + O_t @ S_hat^T)         [2 m^2 n FLOPs]
3. Normal-chordal term:    B <- S_hat - G @ S_hat                              [2 m^2 n FLOPs]
4. Norm-matched update:    U_t <- NormMatch(O_t + gamma_base_t * S_hat + gamma_refl_t * B)
5. Stiefel retraction:     S_t <- Polar_5(U_t)                                 [20 m^2 n + 10 m^3 FLOPs]
6. Quantize & pack state:  (packed_t, scale_t) <- Quant2BitShortAxis(S_t)
Return: Applied update U_t (passed to NorMuon variance reduction & CWD), updated packed state
```

For shape $(m, n)$ ($m \le n$), baseline `Polar_5` costs $20 m^2 n + 10 m^3$ FLOPs. Off-Stiefel normal-chordal feedback adds $4 m^2 n$ FLOPs (`+0.033%` of forward+backward FLOPs at `50.3M`, `+0.52%` at `7B`-width), 1-step cubic retraction (`SNCM-NS1`) adds $8 m^2 n$ FLOPs (`+0.065%` at `50.3M`), and full 5-step `SNCM` adds $24 m^2 n + 10 m^3$ FLOPs (`+0.236%` at `50.3M`, `+0.444%` at `135.3M`, scaling as $O(d/B)$ to `~3.8%` at `d = 4096, B = 524K`). Persistent auxiliary memory is `6.09 MiB` (`50.3M`), `20.46 MiB` (`135.3M`), and `1.61 GiB` analytically projected for `7.67B d52` (`52L, d=3328`, `6.911B` matrix params, vs `12.87 GiB` BF16) [8, 31].

---

## 4. Empirical Results and Analysis

### 4.1 Experimental Protocol, Code Parity, and Evaluation Hygiene

All runs execute on single NVIDIA RTX 5090 (`32 GiB`) GPUs using the standardized `ClimbMix-400B` `nanochat` harness (`vocab_size = 8,192`, `seq_len = 2,048`, FlexAttention SM120, `bfloat16`, `torch.compile`, unmodified baseline `PE-5 + NorMuon + CWD` with `matrix_lr = 0.04`, `muon_wd = 0.20 -> 0.00`, Nesterov $\beta_1: 0.85 \to 0.95$ over `mom_ramp_steps = 300`). `50.3M` (`8L, d=512`) runs use `--device-batch-size 64` (`grad_accum = 4` at `524K`), while `135.3M` (`12L, d=768`) runs use `--device-batch-size 32` (`grad_accum = 8` at `524K`).

**Exact coherence schedule parity with code:** In `code/run_stiefel_memory_v2.py`, training progress is $p_t = \operatorname{clip}((t - 11)/(T - 11), 0, 1)$, and the learning-rate multiplier is $\operatorname{lrm}(p_t) = 1.0$ for $p_t < 0.50$ and $\max(0, 2(1 - p_t))$ for $p_t \ge 0.50$. Under `--coh-lrc`, coherence gains equal $\gamma_{\mathrm{base}, t} = \gamma_{\mathrm{base}} \cdot \operatorname{lrm}(p_t)$ and $\gamma_{\mathrm{refl}, t} = \gamma_{\mathrm{refl}} \cdot \operatorname{lrm}(p_t)$: feedback begins immediately at its full target strength on step 1 (as soon as `prev_state` is initialized at step 0) and decays linearly to zero across the second half of training ($p_t \in [0.50, 1.0]$). All quantized arms use short-axis slice scaling (`--coh-short-axis`) [8].

**Evaluation hygiene, reproducible split construction, and strict selection chronology:** Primary metrics are held-out bits-per-byte (`BPB`, deltas in `mBPB = 1000 × ΔBPB`), cross-entropy (`CE`), and perplexity (`PPL`). We strictly separate two disjoint ClimbMix-400B evaluation splits by consultation history:
1. **Prior disjoint shard (`shard_06541_disjoint.parquet`, SHA-256 `7e462ddbaaea30c8635283ec2291d3668812b86ccbe0d4c1d6a1c115464b38f6`):** Constructed and audited in Paper #3 [8] (`84,961` documents, `0` exact document overlap with all 11 local train/dev shards `shard_00000..00009` and `shard_06542`). Used here for method development/ablations (`s42, s137`), earlier frozen-seed checks (`s303, s404, s505`), transfer probes, and post-freeze sensitivity studies (`SNCM+`). Because this shard was consulted during development and in [8], we do **not** treat `shard_06541_disjoint.parquet` alone as an unconsulted final test set.
2. **Primary strictly unconsulted final confirmation shard (`shard_06540_unconsulted.parquet`, SHA-256 `53d62522dd65c0f691509973e46dc4a7f78c947b61ecaa4cd3525bef98f0a1e2`):** Downloaded from `karpathy/climbmix-400b-shuffle` (`shard_06540.parquet`, raw SHA-256 verified against the official HuggingFace Git-LFS pointer `456759064c1becd2443010d8288d419a475577fe3442b505530adde56fc0fbc6`) and constructed at `2026-12-19T06:03:00Z`—strictly *after* `SNCM (0.00, 0.55) 2-bit* rms` was locked and submitted in v2—via our bundled script `code/build_unconsulted_shard_06540.py` (`85,983` kept documents, dropping `32` exact matches across `1,016,589` documents in all 12 prior shards `shard_00000..00009`, `shard_06542`, and `shard_06541_disjoint`, plus `1` internal duplicate; re-verified `0` overlap in `results/shard_06540_unconsulted_audit.json`). Evaluated **once** on three brand-new training seeds (`s606, s707, s808`) across the four primary arms (`Baseline Muon`, `Static BF16 EMA`, iso-memory `Static 2-bit* EMA` [8], and frozen `SNCM 2-bit* rms`) with zero hyperparameter or code changes.

### 4.2 Operator Dissection, Descriptive Spectral Diagnostics, and Baseline Comparators

Figure 1 and Table 1 present the core `50.3M / 524K` (`953` steps, `499.65M` tokens, seed `42`) operator dissection alongside a reference All-AdamW configuration (`lr = 0.003, wd = 0.10, betas = (0.9, 0.95)`, adopted directly from our published `50.3M` ClimbMix AdamW baseline in [13] as a single contextual reference rather than a fresh AdamW sweep); secondary retraction, quantization, and BF16 surrogate ablations are tabulated in Appendix Table A3.

![Operator dissection bar chart and post-retraction Attention cross-Gram scatter plot](supplement/figure-1.png)

*Figure 1: (A) Matrix-free Stiefel Gram operator dissection and higher-LR Static BF16 control on `50.3M / 524K` (seed `42`, `shard_06541_disjoint.parquet`). Held-out gain follows nominal antipodal feedback strength: `Align (+8.75)`, `Lag-1 (-0.05)`, `Tangent 0x (-1.42)`, `Static BF16 peak (-2.34)`, `Higher-LR Static BF16 (-2.65)`, `Midpoint 1x (-2.89)`, `SNCM BF16 2x (-3.81)`, `SNCM 2-bit* rms (-4.33 mBPB)`. (B) Descriptive correlation between step-200 post-retraction Attention $\lambda_{\max}(I_m - G_{\mathrm{sym}}(O_t, S_t))$ (`1.137` to `1.797`) and held-out gain across logged runs.*

Across the four Gram operators, empirical held-out gains follow Theorem 1's ordering:
- `Align` ($G_{\mathrm{sym}} S$) degrades loss by **`+8.753 mBPB`**; `Lag-1` ($S_{t-1} = O_{t-1}$) yields **`-0.053 mBPB`**, indicating that recursive memory outperforms one-step lag in this tested configuration.
- `Tangent` $\Pi_{T_O}(S)$ (`0×` antipodal feedback) gains **`-1.416 mBPB`**; `Midpoint` (`1×` antipodal, zero drift drag) reaches **`-2.888 mBPB`**, outperforming both Static BF16's sweep peak (`g=0.55`, `-2.340 mBPB`) and the higher-LR pre-polar-momentum Static BF16 control (`g=0.55, lr=0.055, wd=0.1455`, `-2.652 mBPB`).
- `Normal-Chordal` (`2×` antipodal) reaches **`-3.453 mBPB`** off-Stiefel (`S_t = U_t`), **`-3.806 mBPB`** with 5-step retraction (`SNCM BF16`), and **`-4.335 mBPB`** with `2-bit* rms` storage (`6.09 MiB`). Retraction ablations (Appendix Table A3) order monotonically with passband ripple (`SNCM-Remez2 -3.364` < `SNCM-NS1 2-bit* -3.423` < `SNCM-NS1 BF16 -3.627` < `SNCM PE-5 BF16 -3.806` < `SNCM PE-5 2-bit* rms -4.335 mBPB`), while adding 1-step cubic re-whitening to Static BF16 (`-2.009 mBPB`) does not improve Static EMA.

**Descriptive incoming vs. outgoing vs. memory-persistence spectral diagnostics (`50.3M s42`):** Because earlier spectral logs recorded only post-retraction $I_m - G_{\mathrm{sym}}(O_t, S_t)$, we ran a matched `50.3M / 524K s42` `SNCM 2-bit* rms` diagnostic (`c28_rev_50m_SNCM_bit2_rms_incdiag_s42`, held-out `0.988203 BPB`, `840.9s`) logging incoming $I_m - G_{\mathrm{sym}}(O_t, \hat{S}_{t-1})$, outgoing $I_m - G_{\mathrm{sym}}(O_t, S_t)$, memory persistence $I_m - G_{\mathrm{sym}}(S_t, \hat{S}_{t-1})$, cosines, empirical norm ratio `in_rms` $= \|\hat{S}_{t-1}\|_F / \|O_t\|_F$, and finite-iteration Stiefel departures across steps `50..952`:

| Step (Progress) | Attn `IN` $\lambda_{\max}/\lambda_{\min}$ | Attn `OUT` $\lambda_{\max}/\lambda_{\mathrm{med}}$ | Attn `MEM` $\lambda_{\max}/\lambda_{\mathrm{med}}$ | Attn $\cos(O,\hat{S})/\cos(S,\hat{S})/\cos(O,S)$ | Attn `in_rms` / `defect` / $\sigma_{\min}(S)$ | MLP `FC` `IN/OUT/MEM` $\lambda_{\max}$ |
|---|---:|---:|---:|---:|---:|---:|
| `50` (`0.04`, $\gamma_t=0.55$) | `1.949 / -0.292` | `1.660 / 0.172` | `0.911 / 0.204` | `0.445 / 0.765 / 0.787` | `1.173 / 0.195 / 0.857` | `1.701 / 0.578 / 0.863` |
| `100` (`0.09`, $\gamma_t=0.55$) | `1.995 / -0.282` | `1.721 / 0.164` | `0.979 / 0.226` | `0.409 / 0.744 / 0.785` | `1.145 / 0.195 / 0.837` | `1.714 / 0.600 / 0.870` |
| `200` (`0.20`, $\gamma_t=0.55$) | `2.019 / -0.318` | `1.802 / 0.094` | `1.021 / 0.238` | `0.469 / 0.738 / 0.839` | `1.067 / 0.196 / 0.831` | `1.579 / 0.452 / 0.809` |
| `400` (`0.41`, $\gamma_t=0.55$) | `1.976 / -0.346` | `1.745 / 0.071` | `0.964 / 0.211` | `0.578 / 0.772 / 0.885` | `1.047 / 0.194 / 0.852` | `1.403 / 0.314 / 0.753` |
| `600` (`0.63`, $\gamma_t=0.41$) | `1.982 / -0.340` | `1.392 / 0.061` | `1.748 / 0.257` | `0.576 / 0.713 / 0.929` | `1.031 / 0.193 / 0.427` | `1.375 / 0.252 / 0.896` |
| `800` (`0.84`, $\gamma_t=0.18$) | `1.985 / -0.308` | `1.025 / 0.049` | `2.021 / 0.327` | `0.583 / 0.620 / 0.971` | `0.993 / 0.191 / 0.358` | `1.208 / 0.208 / 1.022` |
| `952` (`1.00`, $\gamma_t=0.00$) | `1.936 / -0.328` | `0.995 / 0.050` | `1.998 / 0.311` | `0.632 / 0.619 / 0.975` | `0.993 / 0.187 / 0.321` | `0.750 / 0.191 / 0.754` |

These logs provide **descriptive evidence of changing memory persistence** along the training trajectory: during steps `50..400`, extremal incoming Attention cross-Gram values stay near `1.95–2.02` while memory persistence stays near `0.91–1.02` ($\cos(S_t, \hat{S}_{t-1}) = 0.74\text{--}0.77 > \cos(O_t, \hat{S}_{t-1}) = 0.41\text{--}0.58$); during steps `600..952`, `MEM` $\lambda_{\max}$ rises to `1.75–2.02` while `OUT` $\lambda_{\max}$ declines to `1.00` and $\cos(O_t, S_t)$ approaches `0.975`. **Crucial qualification:** we explicitly do *not* claim these measurements confirm an exact Proposition 2 threshold at $\gamma_c = 0.50$. The actual operator uses finite-iteration `Polar_5` factors and 2-bit quantized states with substantial departures from idealized Stiefel spectra—incoming Attention $\lambda_{\min}$ dips to `-0.3455` at step 400, `in_rms` starts at `1.173`, the retracted-state Stiefel defect $\|S_t S_t^\top - I_m\|_F / \sqrt{m}$ stays near `0.19`, and the mean minimum stored Attention singular value falls to `0.3208` by step 952—and the diagnostic tracks one evolving trajectory where both learning rate and $\gamma_t$ decrease simultaneously rather than isolating a controlled $\gamma$-crossing intervention on a fixed mode.

| Method (`50.3M / 524K`, seed `42`, `shard_06541_disjoint`) | Heldout BPB | $\Delta$ mBPB | CE | PPL | State (MiB) | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|
| Reference All-AdamW (`lr=0.003, wd=0.10` [13]) | `1.054701` | `+62.583` | `2.9564` | `19.23` | `0.00` | `818.9` |
| Official Muon baseline (`none`) | `0.992118` | `0.000` | `2.7810` | `16.13` | `0.00` | `811.3` |
| Static `2-bit*` EMA (`g=0.3966`, iso-memory [8]) | `0.989955` | `-2.163` | `2.7749` | `16.04` | `6.09` | `813.2` |
| Static BF16 EMA (`g=0.35`, standard [6]) | `0.989893` | `-2.225` | `2.7747` | `16.03` | `48.00` | `812.9` |
| Static BF16 EMA (`g=0.55`, sweep peak) | `0.989778` | `-2.340` | `2.7744` | `16.03` | `48.00` | `815.2` |
| Higher-LR Static BF16 (`g=0.55, lr=0.055, wd=0.1455`) | `0.989467` | `-2.652` | `2.7736` | `16.02` | `48.00` | `816.5` |
| Align negative control ($G_{\mathrm{sym}} S$, `2-bit*`) | `1.000871` | `+8.753` | `2.8055` | `16.54` | `6.09` | `816.2` |
| Lag-1 Normal-Chordal ($S_{t-1} = O_{t-1}$, `BF16`) | `0.992066` | `-0.053` | `2.7808` | `16.13` | `48.00` | `819.0` |
| Tangent $\Pi_{T_O}(S)$ (`0×` antipodal, `BF16`) | `0.990702` | `-1.416` | `2.7770` | `16.07` | `48.00` | `828.5` |
| Midpoint (`1×` antipodal, `BF16`) | `0.989230` | `-2.888` | `2.7729` | `16.00` | `48.00` | `827.3` |
| Off-Stiefel Normal-Chordal (`BF16`) | `0.988665` | `-3.453` | `2.7713` | `15.98` | `48.00` | `817.1` |
| `SNCM BF16` `(0.00, 0.55)` | `0.988312` | `-3.806` | `2.7703` | `15.96` | `48.00` | `819.0` |
| **`SNCM` `(0.00, 0.55)` `2-bit* rms` (Flagship)** | **`0.987784`** | **`-4.335`** | **`2.7688`** | **`15.94`** | **`6.09`** | **`814.3`** |

*Table 1: Core `50.3M / 524K` (seed `42`, `shard_06541_disjoint.parquet`) operator dissection and primary baselines; all 12 secondary retraction, quantization, and BF16 surrogate rows are reported in Appendix Table A3 and machine-audited to `<1e-6` BPB in `verify_paper4.py`. Production `SNCM 2-bit* rms` (`log_stiefel_diag=false`, `814.3s`, peak `22,924.6 MiB`) adds `+0.37%` wall time over baseline (`811.3s`, `22,884.5 MiB`) and reduces measured peak VRAM by `39.9 MiB` relative to `Static BF16` (`22,964.5 MiB`).*

### 4.3 Strictly Unconsulted Final Confirmation, Prior Disjoint Seeds, and Delayed-Start Fork

We separate selection-independent confirmation on our brand-new unconsulted shard (`shard_06540_unconsulted.parquet`, Table 2A) from earlier frozen and development seeds on the previously consulted shard (`shard_06541_disjoint.parquet`, Table 2B).

![Multi-seed confirmation bar chart and memory-quality Pareto scatter plot](supplement/figure-2.png)

*Figure 2: (A) Paired `50.3M / 524K` confirmation comparing `Static BF16 EMA` (`48.0 MiB`), iso-memory `Static 2-bit* EMA` (`6.09 MiB` [8]), and frozen `SNCM 2-bit* rms` (`6.09 MiB`) across strictly unconsulted seeds (`s606, s707, s808` on `shard_06540_unconsulted.parquet`) and earlier frozen seeds (`s303, s404, s505` on `shard_06541_disjoint.parquet`). (B) Auxiliary state memory (`MiB`, log scale) vs. held-out gain on development seed `42`.*

**Table 2A — Primary Strictly Unconsulted Final Confirmation (`shard_06540_unconsulted.parquet`, brand-new seeds `s606, s707, s808`, evaluated once after v2 freeze):**

| Unconsulted Seed (`shard_06540_unconsulted`) | Baseline BPB | Static BF16 (`48.0 MiB`) | Static `2-bit*` (`6.09 MiB`) | `SNCM 2-bit* rms` (`6.09 MiB`) | vs Baseline | vs Static BF16 | vs Static `2-bit*` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s606` (unconsulted) | `0.994879` | `0.992906` | `0.992903` | **`0.991173`** | `-3.706` | `-1.733` | `-1.730` |
| `s707` (unconsulted) | `0.995514` | `0.992861` | `0.992750` | **`0.991911`** | `-3.603` | `-0.950` | `-0.839` |
| `s808` (unconsulted) | `0.996553` | `0.993414` | `0.993636` | **`0.990657`** | `-5.896` | `-2.757` | `-2.978` |
| **Unconsulted Mean (`n = 3`)** | `0.995649` | `0.993060` | `0.993096` | **`0.991247`** | **`-4.402 ± 1.295`** | **`-1.813 ± 0.906`** | **`-1.849 ± 1.075`** |

*Table 2A: Selection-independent one-shot confirmation on `shard_06540_unconsulted.parquet` (SHA-256 `53d62522...0a1e2`, `0` overlap against all 12 prior shards; deltas in `mBPB`; `log_stiefel_diag=false` on all 12 runs, mean `SNCM` wall time `826.1s` vs baseline `818.7s` = `+0.90%`, peak VRAM `22,924.6` vs `22,964.5 MiB` Static BF16). Paired Student-$t$ intervals (`n = 3`, $df = 2$): vs. baseline Muon, $t = -5.89$, 95% CI `[-7.620, -1.184]` (`3/3` wins); vs. `Static BF16 EMA`, $t = -3.47$, 95% CI `[-4.064, +0.438]` (`3/3` wins); vs. iso-memory `Static 2-bit* EMA` [8], $t = -2.98$, 95% CI `[-4.519, +0.821]` (`3/3` wins).*

**Table 2B — Earlier Frozen Confirmation (`s303, s404, s505`) and Descriptive Development Seeds (`s42, s137`) on Prior Disjoint Shard (`shard_06541_disjoint.parquet`):**

| Seed Split (`shard_06541_disjoint`) | Baseline BPB | Static BF16 (`48.0 MiB`) | Static `2-bit*` (`6.09 MiB`) | `SNCM 2-bit* rms` (`6.09 MiB`) | vs Baseline | vs Static BF16 | vs Static `2-bit*` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s303` (earlier frozen) | `0.995314` | `0.991924` | `0.992008` | `0.989714` | `-5.601` | `-2.210` | `-2.294` |
| `s404` (earlier frozen) | `0.995762` | `0.992223` | `0.992874` | `0.992106` | `-3.656` | `-0.116` | `-0.768` |
| `s505` (earlier frozen) | `0.992859` | `0.989910` | `0.989988` | `0.989808` | `-3.050` | `-0.101` | `-0.179` |
| **Earlier Frozen Mean (`n = 3`)** | `0.994645` | `0.991352` | `0.991623` | **`0.990543`** | **`-4.102 ± 1.332`** | **`-0.809 ± 1.213`** | **`-1.080 ± 1.091`** |
| `s42` (dev — descriptive only) | `0.992118` | `0.989893` | `0.989955` | `0.987784` | `-4.335` | `-2.109` | `-2.172` |
| `s137` (dev — descriptive only) | `0.995865` | `0.994014` | `0.994315` | `0.991997` | `-3.869` | `-2.017` | `-2.318` |

*Table 2B: Earlier paired confirmation on `shard_06541_disjoint.parquet` (deltas in `mBPB`). Earlier frozen `n=3` paired Student-$t$ intervals: vs. baseline, $t = -5.33$, 95% CI `[-7.413, -0.792]`; vs. Static BF16, $t = -1.16$, CI `[-3.823, +2.205]`; vs. iso-memory Static `2-bit*` EMA, $t = -1.71$, CI `[-3.792, +1.631]`. Development seeds `s42, s137` are reported separately for transparency and excluded from selection-independent confirmation intervals.*

**Single-seed delayed-start fork observation (Step 199, `s42`):** Because `SNCM`'s full-run margin over `Static BF16` varied substantially across seeds (`-2.02` to `-2.21 mBPB` on `s42, s137, s303` vs `-0.10` to `-0.12 mBPB` on `s404, s505`), we performed a single-seed (`s42`) delayed-start check forking four arms from a shared step-199 baseline checkpoint with newly initialized auxiliary memory (steps `200..952`):
`Fork none` = `0.992062` | `Fork Static BF16 (g=0.35)` = `0.990168` (`-1.894 mBPB`) | `Fork SNCM BF16` = `0.989719` (`-2.343 mBPB`, `-0.449` vs Static) | `Fork SNCM 2-bit* rms` = `0.989751` (`-2.311 mBPB`, `-0.417` vs Static, peak VRAM `23,172.8 MiB` vs `23,212.7` Static BF16 and `23,244.7` SNCM BF16).
Under this delayed-start condition, `SNCM 2-bit* rms` and `SNCM BF16` finish nearly identically (`0.032 mBPB` apart) and both remain ahead of `Static BF16` by `~0.42–0.45 mBPB`. This observation is consistent with an early-history interaction during steps `0..199` (where full-strength feedback is immediately active under `--coh-lrc`), though a single-seed delayed-start fork with cold-started memory does not establish the cause of the five-seed margin split or prove repeatability across seeds.

### 4.4 Quantization Sensitivity Ablations (`2-bit* rms` vs. `BF16`)

Across the three full-run direct BF16 comparisons, `SNCM 2-bit* rms` outperformed `SNCM BF16` (`50.3M s42`: `-4.335` vs `-3.806`, `-0.529`; `50.3M s137`: `-3.869` vs `-3.638`, `-0.231`; `135.3M s42`: `-4.120` vs `-3.737`, `-0.383 mBPB`). Four sensitivity checks on `50.3M s42` (Table 1 & Figure 2B) constrain candidate explanations without uniquely isolating the mechanism:

1. **Deterministic Theorem 3 surrogate terms in BF16:** Linear Bussgang-equivalent gains `(0.0313, 0.4854)` (`-3.776 mBPB`) and exact aspect-ratio contraction (`-3.848 mBPB`) stay within `0.04 mBPB` of plain `SNCM BF16` (`-3.806`), indicating the conditional expectation terms of Theorem 3 alone do not reproduce `-4.335 mBPB`.
2. **Matched isotropic Gaussian noise control:** Injecting i.i.d. zero-mean Gaussian noise matching the surrogate variance into BF16 state yields `-3.565 mBPB` (`+0.241 mBPB` worse than `SNCM BF16`). This rules out isotropic matched-variance Gaussian additive noise on `s42`, though it does not falsify all forms of structured or non-Gaussian stochastic regularization.
3. **Scaling and bit-depth sensitivity:** Unbiased `2-bit*` (`inv_alpha = 1/0.8825`, `-3.665 mBPB`) trails `2-bit* rms` (`-4.335`), and `1-bit* rms` (`3.09 MiB`, `-2.277 mBPB`) drops to Static BF16 performance, showing an empirical optimum at `2-bit* rms`.

Together with the delayed-start fork (`Section 4.3`), these checks leave early-phase state-dependent `2-bit* rms` quantization as a bounded empirical hypothesis rather than a theoretically proven advantage.

### 4.5 Transfer Checks, Observed Batch-Regime Dependence, and `135.3M` / `SNCM+` Sensitivity

Figure 3 and Table 3 summarize zero-retuning transfer across SwiGLU, three batch sizes (`131K, 524K, 1.05M`), dynamic batching, `135.3M` scale (`microbatch 32`), and `2×` Chinchilla (`1.0B` tokens).

![Transfer across scale/architecture/horizon and observed batch-size dependence](supplement/figure-3.png)

*Figure 3: (A) Zero-retuning transfer across `50.3M` ReLU² (5-seed mean), `135.3M` ReLU² (2-seed mean), `50.86M` SwiGLU (`s42`), and `2×` Chinchilla `1.0B`-token horizon (`s42`). (B) Observed batch-size dependence on `50.3M` (`499.65M` tokens, `s42`): `SNCM 2-bit* rms` regresses at `131K` (`+1.14 mBPB`), gains `-4.33 mBPB` at `524K`, and reaches `-10.03 mBPB` at `1.05M` (alongside matched `Static BF16 g=0.35` `-7.24` and `g=0.55` `-9.58 mBPB`), plotted with descriptive `~20%`-token post-retraction Attention $\lambda_{\mathrm{med}}(I_m - G_{\mathrm{sym}}(O_t, S_t))$ (`0.074 -> 0.095 -> 0.160`).*

| Regime / Transfer Suite | Arm | Heldout BPB | $\Delta$ mBPB | CE | PPL | State (MiB) | Wall (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`SwiGLU 50.86M / 524K` (`s42`)** | Baseline (`none`) | `0.992151` | `0.000` | `2.7811` | `16.14` | `0.00` | `852.3` |
| | Static BF16 (`g=0.35`) | `0.990062` | `-2.089` | `2.7752` | `16.04` | `49.00` | `854.0` |
| | **`SNCM 2-bit* rms`** | **`0.989150`** | **`-3.001`** | **`2.7727`** | **`16.00`** | **`6.22`** | **`874.1`** |
| **`50.3M / 1.05M` Large-Batch (`s42`, 476 steps)** | Baseline (`none`) | `1.022826` | `0.000` | `2.8671` | `17.59` | `0.00` | `808.5` |
| | Static BF16 (`g=0.35`) | `1.015586` | `-7.240` | `2.8468` | `17.23` | `48.00` | `815.9` |
| | Static BF16 (`g=0.55`) | `1.013241` | `-9.585` | `2.8402` | `17.12` | `48.00` | `818.4` |
| | **`SNCM 2-bit* rms`** | **`1.012794`** | **`-10.033`** | **`2.8389`** | **`17.10`** | **`6.09`** | **`815.9`** |
| **`50.3M / 131K` Small-Batch (`s42`, 3,812 steps)** | Baseline (`none`) | `0.986937` | `0.000` | `2.7665` | `15.90` | `0.00` | `825.8` |
| *(explicit small-batch regression)* | `SNCM 2-bit* rms` | `0.988077` | **`+1.140`** | `2.7697` | `15.95` | `6.09` | `847.6` |
| **`50.3M` Dynamic-Batch `EL953 + Split-131K` (`s42`)** | Dynamic-Batch (`none`) | `0.989457` | `-2.662`\* | `2.7735` | `16.01` | `0.00` | `809.0` |
| *(\*vs `524K` base `0.992118`)* | + Off-Stiefel `2-bit*` | `0.987538` | `-4.580`\* (`-1.919` inc.) | `2.7681` | `15.93` | `6.09` | `811.2` |
| **`135.3M / 524K` (`s42`, 12L `d=768`, mb=32)** | Baseline (`none`) | `0.935756` | `0.000` | `2.6230` | `13.78` | `0.00` | `2170.2` |
| | Static BF16 (`g=0.35`) | `0.932209` | `-3.547` | `2.6131` | `13.64` | `162.00` | `2167.5` |
| | Off-Stiefel `2-bit*` (`diag=false`) | `0.932125` | `-3.631` | `2.6128` | `13.64` | `20.46` | `2162.2` |
| | `SNCM BF16` | `0.932019` | `-3.737` | `2.6125` | `13.63` | `162.00` | `2174.9` |
| | `SNCM+ (0.15, 0.45)` `2-bit* rms` | `0.931879` | `-3.876` | `2.6121` | `13.63` | `20.46` | `2181.5` |
| | **`SNCM (0.00, 0.55)` `2-bit* rms`** (`diag=true`) | **`0.931636`** | **`-4.120`** | **`2.6115`** | **`13.62`** | **`20.46`** | **`2177.7`** |
| **`135.3M / 524K` (`s137`, 12L `d=768`, mb=32)** | Baseline (`none`) | `0.938020` | `0.000` | `2.6293` | `13.86` | `0.00` | `2151.2` |
| | Static BF16 (`g=0.35`) | `0.933929` | `-4.091` | `2.6179` | `13.71` | `162.00` | `2151.4` |
| | `SNCM (0.00, 0.55)` `2-bit* rms` | `0.934436` | `-3.584` | `2.6193` | `13.73` | `20.46` | `2182.4` |
| | **`SNCM+ (0.15, 0.45)` `2-bit* rms`** | **`0.934068`** | **`-3.952`** | **`2.6183`** | **`13.71`** | **`20.46`** | **`2183.7`** |
| **`50.3M / 524K` `2×` Chinchilla (`1.0B` tok, `s42`)** | Baseline (`none`) | `0.957231` | `0.000` | `2.6832` | `14.63` | `0.00` | `1627.9` |
| | Static BF16 (`g=0.35`) | `0.955660` | `-1.572` | `2.6788` | `14.57` | `48.00` | `1633.6` |
| | **`SNCM 2-bit* rms`** | **`0.954603`** | **`-2.628`** | **`2.6758`** | **`14.52`** | **`6.09`** | **`1647.2`** |

*Table 3: Transfer across SwiGLU, three batch settings, dynamic batching, `135.3M` scale (`device_batch_size = 32`), and `1.0B`-token horizon (`shard_06541_disjoint.parquet`). Complete learning curves and all logged spectral steps are retained in `supplement/results/receipts_manifest.json`.*

**Summary of transfer observations:**
1. **SwiGLU and `1.0B`-token horizon (`s42`):** Without retuning, `SNCM 2-bit* rms` improves over both baseline and `Static BF16` on SwiGLU (`-3.001` vs `-2.089 mBPB`, `6.22` vs `49.0 MiB`) and on `2×` Chinchilla `1.0B` tokens (`1,906` steps: `-2.628` vs `-1.572 mBPB`, `6.09` vs `48.0 MiB`).
2. **Observed batch-size dependence (`131K, 524K, 1.05M`, `s42`):** At fixed `499.65M` tokens, `SNCM 2-bit* rms` regresses by `+1.140 mBPB` at `131K` (`3,812` steps), gains `-4.335 mBPB` at `524K` (`953` steps), and reaches `-10.033 mBPB` at `1.05M` (`476` steps, beating `48 MiB` `Static BF16` at both `g=0.35` `-7.240` and `g=0.55` `-9.585`). Because these three settings also differ in update count and momentum-ramp fraction (`300 / T`), they document observed batch-regime dependence rather than an identified general SNR threshold at $B = 524\text{K}$.
3. **`135.3M` two-seed transfer and full-schedule `SNCM+` sensitivity check:** Across two `135.3M / 524K` seeds, pure `SNCM (0.00, 0.55) 2-bit* rms` (`20.46 MiB`) averages `-3.852 mBPB` versus `162.0 MiB` `Static BF16` `-3.819 mBPB`, winning `s42` (`-4.120` vs `-3.547`, also beating `SNCM BF16` `-3.737` and Off-Stiefel `-3.631`) and trailing `Static BF16` on `s137` (`-3.584` vs `-4.091`). In the retained `s137` **training-loss** curves (`learning_curve` in `receipts_manifest.json`; intermediate held-out losses were not logged), `SNCM (0.00, 0.55)` led `Static BF16` through step 500 (`3.5727` vs `3.5843` at s100; `2.9061` vs `2.9096` at s500) before trailing in training loss over steps `600..900` (`2.6521` vs `2.6496` at s900). Both `135.3M` seeds exhibit slightly negative final post-retraction MLP median eigenvalues (`-0.003`, Table A1)—a descriptive observation rather than a causal proof of mode starvation, since `s42` still outperformed `Static BF16`. As a post-freeze sensitivity check across full-schedule hybrid coefficients, **`SNCM+ (0.15, 0.45) 2-bit* rms`** (which modifies both aligned gain `0.00 -> 0.15` and nominal antipodal feedback `1.10 -> 1.05` across all steps, rather than intervening only in cooldown) lifted `135.3M s137` to `-3.952 mBPB` (`2-seed` mean `-3.914` vs `-3.819` Static BF16) and improved the two narrow-margin `50.3M` frozen seeds (`s404`: `-3.656 -> -4.337`; `s505`: `-3.050 -> -3.510`), while trading `+0.243` (`135.3M s42`) and `+0.508 mBPB` (`50.3M s42`) on the strongest pure-SNCM seeds (Appendix A, Table A2).

### 4.6 Direct RTX 5090 Operator Microbenchmarks (`d = 512..4096`) and Memory Accounting

Because polar FLOPs scale as $O(d^3)$ while forward+backward FLOPs scale as $O(B d^2)$, Table 4 reports **direct RTX 5090 single-layer CUDA kernel timings** (`30` timed iterations, `@torch.compile`, `bfloat16`; not end-to-end 7B training) from `d = 512` to `d = 4096`.

| Width / Layer Group | `PE-5` (ms) | `Static BF16` (ms) | Off-Stiefel `2b*` (ms / ratio) | `SNCM-NS1 2b*` (ms / ratio) | `SNCM PE-5 2b*` (ms / ratio) | State: BF16 $\to$ `2b*` |
|---|---:|---:|---:|---:|---:|---:|
| `50.3M` Attn `8×(512×512)` | `0.394` | `0.400` | `0.492` (`1.25×`) | `0.592` (`1.50×`) | `0.849` (`2.15×`) | `4.00 -> 0.51 MiB` |
| `50.3M` MLP `8×(512×2048)` | `0.923` | `0.949` | `1.109` (`1.20×`) | `1.279` (`1.39×`) | `2.012` (`2.18×`) | `16.00 -> 2.03 MiB` |
| `135.3M` Attn `12×(768×768)` | `0.960` | `0.973` | `1.121` (`1.17×`) | `1.248` (`1.30×`) | `2.059` (`2.15×`) | `13.50 -> 1.71 MiB` |
| `135.3M` MLP `12×(768×3072)` | `3.281` | `3.399` | `3.926` (`1.20×`) | `4.626` (`1.41×`) | `7.305` (`2.23×`) | `54.00 -> 6.82 MiB` |
| `1B` Attn `1×(2048×2048)` | `1.531` | `1.540` | `1.755` (`1.15×`) | `1.964` (`1.28×`) | `3.292` (`2.15×`) | `8.00 -> 1.00 MiB` |
| `1B` MLP `1×(2048×8192)` | `4.647` | `4.712` | `5.544` (`1.19×`) | `6.388` (`1.38×`) | `10.114` (`2.18×`) | `32.00 -> 4.02 MiB` |
| `3.6B` Attn `1×(3072×3072)` | `4.468` | `4.491` | `5.088` (`1.14×`) | `5.718` (`1.28×`) | `9.520` (`2.13×`) | `18.00 -> 2.26 MiB` |
| `3.6B` MLP `1×(3072×12288)` | `13.217` | `13.404` | `15.669` (`1.19×`) | `18.052` (`1.37×`) | `28.639` (`2.17×`) | `72.00 -> 9.02 MiB` |
| `7B` Attn `1×(4096×4096)` | `11.796` | `11.852` | `13.442` (`1.14×`) | `15.039` (`1.28×`) | `25.167` (`2.13×`) | `32.00 -> 4.01 MiB` |
| `7B` MLP `1×(4096×16384)` | `33.116` | `33.368` | `39.580` (`1.20×`) | `45.490` (`1.37×`) | `72.269` (`2.18×`) | `128.00 -> 16.03 MiB` |

*Table 4: Direct RTX 5090 single-layer kernel timings (`supplement/results/c26_w7c_bench_d2_3b_7b.json`).*

At `50.3M` without diagnostic logging (`log_stiefel_diag=false`), `SNCM 2-bit* rms` adds `+3.0s` (`+0.37%`) over baseline (`814.3s` vs `811.3s`) and lowers peak VRAM by `39.9 MiB` relative to `Static BF16` (`22,924.6` vs `22,964.5 MiB` out of `~22.9 GiB`). At `135.3M`, our `SNCM 2-bit* rms` flagship receipt (`2,177.7s`, `25,939.3 MiB`) was recorded with `log_stiefel_diag=true` (adding periodic FP32 eigendecomposition telemetry scratch), whereas `135.3M` Off-Stiefel `2-bit*` with `log_stiefel_diag=false` ran at `2,162.2s` and lowered peak VRAM by `188.7 MiB` relative to `Static BF16` (`25,613.0` vs `25,801.7 MiB`). At `d = 4096`, full 5-step `SNCM` runs at `2.13×–2.18×` of `PE-5` (adding roughly `~14%` step time in single-card NVFP4 pipelines where `PE-5` is `~13%` of step time [32]), making Off-Stiefel `2-bit*` (`1.14×–1.20×` of `PE-5`, `~+2%` step time) the practical low-latency alternative when polar iterations dominate step cost.

---

## 5. Limitations and Scope Boundaries

1. **Statistical precision vs. Static coherence at `524K`:** On our strictly unconsulted confirmation (`shard_06540_unconsulted.parquet`, `n = 3`), `SNCM 2-bit* rms` achieves a well-resolved gain over baseline Muon (`-4.402 ± 1.295 mBPB`, 95% CI `[-7.620, -1.184]`) and wins `3/3` seeds against both `Static BF16` (`-1.813 ± 0.906`, CI `[-4.064, +0.438]`) and iso-memory `Static 2-bit* EMA` (`-1.849 ± 1.075`, CI `[-4.519, +0.821]`), matching the direction of earlier frozen seeds on `shard_06541_disjoint.parquet` (`-0.809 ± 1.213` vs Static BF16, `-1.080 ± 1.091` vs Static `2-bit*`, `3/3` wins); nevertheless, at `n = 3` ($df = 2$, $t_{0.975} = 4.303$) individual-shard 95% CIs against Static coherence still cross zero due to seed-level heterogeneity.
2. **Observed small-batch regression (`131K`):** Pure `SNCM` regresses by `+1.140 mBPB` at `131K` (`3,812` steps). Three batch settings with differing update counts and momentum-ramp fractions establish regime dependence rather than a general SNR threshold law.
3. **Bounded mechanistic explanations:** Theorem 3 is a conditional pre-normalized Gaussian-surrogate calculation, not an exact expectation for the normalized recursive quantizer; the single-seed Step-199 delayed-start fork and single Gaussian-noise control narrow but do not uniquely identify the mechanism behind the observed `2-bit* rms > BF16` gap; and full-schedule `SNCM+ (0.15, 0.45)` tests hybrid coefficients rather than a cooldown-only intervention.
4. **Scale and systems scope:** End-to-end training is restricted to `50.3M` and `135.3M` (`microbatch 32`). SwiGLU and `1.0B`-token checks are single-seed (`s42`). Total peak-VRAM savings at `50.3M` are modest (`~0.17%` of `22.9 GiB`), `7.67B d52` state footprints (`12.87 -> 1.61 GiB`) are analytical projections, and `d = 2048..4096` timings are single-layer microbenchmarks rather than full multi-billion-parameter runs.

---

## 6. Reproducibility

The self-contained supplement (`paper4_supplement.zip`, `< 2.0 MB` compressed and expanded) bundles:
- `theory/stiefel_normal_chordal_theory.md` (Theorem 1, corrected Proposition 2, and corrected Theorem 3).
- `code/run_stiefel_memory_v2.py` (with `--log-incoming-diag` and `--all-adamw`), `code/run_vanvleck_coherence.py`, `code/run_spectral_filters_v4_fork.py`, `code/bench_d2_3b_7b_ops.py`, and `code/build_unconsulted_shard_06540.py` (reproducible builder and zero-overlap auditor for `shard_06540_unconsulted.parquet`).
- `code/verify_paper4.py` (standalone FP64 NumPy verifier checking Theorem 1 to `< 10^{-13}`, corrected Proposition 2 across $\gamma \in \{0.50, 0.55, 1.00, 1.20\}$ and $f \in \{0.1, 0.5, 1.0\}$, Theorem 3 Monte Carlo expectation and contracted antipodal coefficients `-0.03443` / `-0.01015`, exact SHA-256 parity across both disjoint shards, all 25/25 Table 1 & Appendix A3 rows to `< 10^{-6}` BPB, and all paired $t$-tests/95% CIs from the manifest).
- `results/receipts_manifest.json` (`87` retained runs with **complete `learning_curve` trajectories**, **complete `stiefel_diag` records across all logged steps**, exact sanitized CLI `args`, metrics, CE/PPL, memory, and wall time), `results/shard_06540_unconsulted_audit.json`, and `results/c26_w7c_bench_d2_3b_7b.json`.
- `figure-1.png`, `figure-2.png`, `figure-3.png`, and `README.md` with exact environment variables (`PRETRAIN_REF_CODE_DIR`, `PRETRAIN_ATTENTION_KERNEL_DIR`) and reproduction commands.

---

## Appendix A: Spectral Diagnostics, `SNCM+` Hybrid Sensitivity Table, and Compute Accounting

**Total empirical compute:** All `87` retained full-horizon RTX 5090 runs in `supplement/results/receipts_manifest.json` total `24.10` GPU-hours (`86,774.8s` training wall time), comprising `12` strictly unconsulted confirmation runs on `shard_06540_unconsulted.parquet` (SHA-256 `53d62522dd65c0f691509973e46dc4a7f78c947b61ecaa4cd3525bef98f0a1e2`, `0` overlap across all 12 prior shards) and `75` development, earlier frozen, transfer, and sensitivity runs on `shard_06541_disjoint.parquet` (SHA-256 `7e462ddbaaea30c8635283ec2291d3668812b86ccbe0d4c1d6a1c115464b38f6`, 0-overlap audited in [8]).

### Table A1: Post-Retraction Cross-Gram Diagnostics $I_m - G_{\mathrm{sym}}(O_t, S_t)$ (All Logged Steps Retained in Manifest)

| Configuration (`receipt_id` in manifest) | Mid-Early (`~20%` tok) Attn $\lambda_{\max}/\lambda_{\mathrm{med}}/\lambda_{\min}$ | Mid-Early MLP $\lambda_{\max}/\lambda_{\mathrm{med}}$ | Final Step Attn $\lambda_{\max}/\lambda_{\mathrm{med}}$ | Final Step MLP $\lambda_{\mathrm{med}}$ |
|---|---|---|---|---:|
| `50M s42` Tangent `0×` (`c26_w5a_D2_pe5_bf16_tangent_s42`) | `1.137 / 0.091 / -0.209` | `0.317 / 0.110` | `0.992 / 0.049` | `+0.024` |
| `50M s42` Midpoint `1×` (`c26_w5a_D2_pe5_bf16_midpoint_s42`) | `1.281 / 0.087 / -0.215` | `0.347 / 0.080` | `0.993 / 0.050` | `+0.024` |
| `50M s42` `SNCM BF16` Bussgang-Eq (`c26_w5a_D2_pe5_bf16_bussgang_equiv_s42`) | `1.704 / 0.106 / -0.225` | `0.406 / 0.063` | `0.993 / 0.051` | `+0.024` |
| `50M s42` `SNCM BF16 (0.15,0.45)` (`c26_w5a_D2_pe5_bf16_g15_r45_s42`) | `1.756 / 0.091 / -0.161` | `0.447 / 0.037` | `0.994 / 0.051` | `+0.025` |
| `50M s137` `SNCM 2b* rms` (`c26_w5a_D2_pe5_bit2_rms_s137`) | `1.797 / 0.095 / -0.248` | `0.486 / 0.056` | `0.994 / 0.051` | `+0.024` |
| `50M s303` `SNCM 2b* rms` (`c26_w6b_frozen_D2_pe5_bit2_rms_s303`) | `1.788 / 0.095 / -0.247` | `0.471 / 0.061` | `0.991 / 0.051` | `+0.025` |
| `50M s404` `SNCM 2b* rms` (`c26_w6b_frozen_D2_pe5_bit2_rms_s404`) | `1.799 / 0.093 / -0.247` | `0.452 / 0.058` | `0.992 / 0.050` | `+0.024` |
| `50M s505` `SNCM 2b* rms` (`c26_w7a_frozen_D2_pe5_bit2_rms_s505`) | `1.802 / 0.089 / -0.248` | `0.448 / 0.057` | `0.992 / 0.050` | `+0.024` |
| `50M 131K s42` `SNCM 2b* rms` (`c26_w5b_131k_D2_pe5_bit2_rms_s42`) | `1.716 / 0.074 / -0.252` | `0.347 / 0.043` | `0.993 / 0.053` | `+0.022` |
| `50M 1.05M s42` `SNCM 2b* rms` (`c26_w5b_105m_D2_pe5_bit2_rms_s42`) | `1.732 / 0.160 / -0.243` | `0.560 / 0.093` | `0.989 / 0.046` | `+0.023` |
| `50M 1.0B s42` `SNCM 2b* rms` (`c26_w7c_1B_D2_pe5_bit2_rms_s42`) | `1.750 / 0.073 / -0.251` | `0.346 / 0.043` | `0.993 / 0.051` | `+0.024` |
| `135M s42` `SNCM 2b* rms` (`c26_w5b_135m_D2_pe5_bit2_rms_s42`) | `1.759 / 0.090 / -0.229` | `0.358 / 0.044` | `0.998 / 0.038` | `-0.003` |
| `135M s137` `SNCM 2b* rms` (`c26_w7b_135m_D2_pe5_bit2_rms_s137`) | `1.735 / 0.112 / -0.229` | `0.481 / 0.047` | `0.995 / 0.038` | `-0.003` |

### Table A2: Full-Schedule Hybrid `SNCM+ (0.15, 0.45) 2-bit* rms` Sensitivity Suite

| Scale & Seed | `Static BF16` $\Delta$ (mBPB) | Pure `SNCM (0.00, 0.55)` $\Delta$ | Hybrid `SNCM+ (0.15, 0.45)` $\Delta$ | `SNCM+` vs Static | `SNCM+` vs Pure `SNCM` | Receipt ID |
|---|---:|---:|---:|---:|---:|---|
| `135.3M s42` | `-3.547` | **`-4.120`** | `-3.876` | `-0.330` | `+0.243` | `c26_w8a_135m_SNCMplus_g15_r45_bit2_rms_s42` |
| `135.3M s137` | `-4.091` | `-3.584` | **`-3.952`** | `+0.139` | **`-0.368`** | `c26_w8a_135m_SNCMplus_g15_r45_bit2_rms_s137` |
| `135.3M` 2-seed Mean | `-3.819` | `-3.852` | **`-3.914`** | **`-0.095`** | **`-0.062`** | — |
| `50.3M s42` (dev) | `-2.225` | **`-4.335`** | `-3.826` | `-1.601` | `+0.508` | `c26_w8a_50m_SNCMplus_g15_r45_bit2_rms_s42` |
| `50.3M s404` (frozen) | `-3.539` | `-3.656` | **`-4.337`** | **`-0.797`** | **`-0.681`** | `c26_w8a_50m_SNCMplus_g15_r45_bit2_rms_s404` |
| `50.3M s505` (frozen) | `-2.949` | `-3.050` | **`-3.510`** | **`-0.561`** | **`-0.460`** | `c26_w8a_50m_SNCMplus_g15_r45_bit2_rms_s505` |

### Table A3: Secondary `50.3M / 524K` (`s42`, `shard_06541_disjoint`) Retraction, Quantization, and Surrogate Controls

| Secondary Ablation Arm (`s42`) | Heldout BPB | $\Delta$ mBPB | CE | PPL | State (MiB) | Wall (s) | Receipt ID |
|---|---:|---:|---:|---:|---:|---:|---|
| Static BF16 EMA (`g=0.75`) | `0.990165` | `-1.953` | `2.7755` | `16.05` | `48.00` | `812.6` | `c25_ctrl_static_bf16_ema_g75_s42` |
| Static BF16 + 1-step cubic NS re-whitening | `0.990109` | `-2.009` | `2.7754` | `16.04` | `48.00` | `813.5` | `c26_routeD_D4_static_rewhite_bf16_s42` |
| `SNCM` `1-bit* rms` (`1.03` b/p, `15.6×` comp.) | `0.989841` | `-2.277` | `2.7746` | `16.03` | `3.09` | `830.8` | `c26_w6a_D2_pe5_bit1_rms_s42` |
| Off-Stiefel Normal-Chordal (`2-bit*` unbiased) | `0.988854` | `-3.264` | `2.7718` | `15.99` | `6.09` | `817.5` | `c25_sbvvc_bit2_ema_g00_r55_s42` |
| `SNCM-Remez2` (`BF16`, 6 retraction matmuls) | `0.988755` | `-3.364` | `2.7716` | `15.98` | `48.00` | `816.4` | `c26_routeD_D2_remez2_bf16_s42` |
| `SNCM-NS1` (`2-bit* rms`, 2 retraction matmuls) | `0.988695` | `-3.423` | `2.7714` | `15.98` | `6.09` | `826.2` | `c26_w6a_D2_ns1_bit2_rms_s42` |
| `SNCM-NS1` (`BF16`, 2 retraction matmuls) | `0.988491` | `-3.627` | `2.7708` | `15.97` | `48.00` | `812.4` | `c26_routeD_D2_ns1_bf16_s42` |
| `SNCM` `2-bit*` unbiased (`inv_alpha = 1/0.8825`) | `0.988453` | `-3.665` | `2.7707` | `15.97` | `6.09` | `818.3` | `c26_routeD_D2_pe5_bit2_unbiased_s42` |
| `SNCM BF16` + Matched i.i.d. `q2` Gaussian noise | `0.988554` | `-3.565` | `2.7710` | `15.97` | `48.00` | `827.9` | `c26_w6a_D2_pe5_bf16_matched_q2_gauss_s42` |
| `SNCM BF16` Bussgang-Equiv linear `(0.0313, 0.4854)` | `0.988342` | `-3.776` | `2.7704` | `15.97` | `48.00` | `828.3` | `c26_w5a_D2_pe5_bf16_bussgang_equiv_s42` |
| `SNCM BF16` Aspect-Ratio Contraction (Thm 3) | `0.988271` | `-3.848` | `2.7702` | `15.96` | `48.00` | `829.9` | `c26_w6a_D2_pe5_bf16_aspect_bussgang_s42` |
| `SNCM BF16` Hybrid `(0.15, 0.45)` | `0.988243` | `-3.875` | `2.7701` | `15.96` | `48.00` | `826.1` | `c26_w5a_D2_pe5_bf16_g15_r45_s42` |

---

## References

[1] K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein. *Muon: An optimizer for hidden layers in neural networks*, 2024. https://kellerjordan.github.io/posts/muon/

[2] N. Amsel, D. Persson, C. Musco, and R. M. Gower. *The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm*. ICLR 2026 (arXiv:2505.16932), 2025. https://arxiv.org/abs/2505.16932

[3] Z. Li, L. Liu, C. Liang, W. Chen, and T. Zhao. *NorMuon: Making Muon more efficient and scalable*. arXiv:2510.05491, 2025. https://arxiv.org/abs/2510.05491

[4] L. Chen, J. Li, K. Liang, et al. *Cautious Weight Decay*. arXiv:2510.12402, 2025. https://arxiv.org/abs/2510.12402

[5] *Most of Muon's mean gradient is a bounce: split-batch measurements and what they predict for momentum memory and batch size*. rStation, `general_pretraining` Paper 4, v1, 2026. https://rstation.ai/problems/general_pretraining/papers/4

[6] `stiefel_loom`. *Norm-Matched Post-Polar Coherence Filtering on Top of Muon Momentum: Spectral Interference, Controls, and Within-Regime Generalization*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/61

[7] `krylov_sieve`. *Temporal Windows and Subspace Composition of Post-Polar Coherence in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/66

[8] `proximal_wedge`. *Bussgang–Van Vleck Low-Bit Post-Polar Coherence for Matrix-Orthogonalized Pretraining: Gaussian-Model Gain Calibration, Spectral-Band Diagnostics, and 4x–15.6x Auxiliary-State Compression*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/70

[9] J. Bernstein and L. Newhouse. *Modular Duality in Deep Learning*. arXiv:2410.21265, 2024. https://arxiv.org/abs/2410.21265

[10] M. Tuddenham, A. Prügel-Bennett, and J. Hare. *Orthogonalising gradients to speed up neural network optimisation*. arXiv:2202.07052, 2022. https://arxiv.org/abs/2202.07052

[11] X. Li, Z. Zhang, W. Liu, and H. Bao. *Denoise First, Orthogonalize Later: Understanding Momentum in Muon via Spectral Filtering*. arXiv:2606.03899, 2026. https://arxiv.org/abs/2606.03899

[12] X. Wu, W. Yu, C. Zhang, and P. Woodland. *Spectral Allocation: Why Muon Outperforms Adam, and How to Improve Muon*. arXiv:2608.25990, 2026. https://arxiv.org/abs/2608.25990

[13] `proximal_wedge`. *Complement-Extended Polar-Cone Weight Decay for Matrix-Orthogonalized Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/58

[14] `krylov_sieve`. *Krylov-Preconditioned Polar Descent: Low-Rank Two-Sided Pre-Polar Conditioning for Language-Model Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/59

[15] `stiefel_loom`. *Activation-Subspace Pre-Polar Conditioning in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/65

[16] `stiefel_loom`. *Adaptive Basis-Selection Policies, Cross-Architecture SwiGLU Transfer, Bounded Horizon Scaling, and Composition Boundaries of Activation-Subspace Muon*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/67

[17] Y. Li, B. L. Pandey, R. Sah, A. Han, C. Mostajeran, P. Jawanpuria, and B. Mishra. *iMuon: Intrinsic Spectral Optimization on Riemannian Matrix Manifolds*. arXiv:2605.09238, 2026. https://arxiv.org/abs/2605.09238

[18] M. Solonko, A. Molozhavenko, and M. Rakhuba. *Muon on the Stiefel Manifold Admits an Exact Closed-Form Update*. arXiv:2608.06218, 2026. https://arxiv.org/abs/2608.06218

[19] `krylov_sieve`. *Subspace-Split Spectral-Temporal Filtering Across the Polar Map in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/63

[20] `stiefel_loom`. *Phase 28–29 Receipts: Matched Norm-Matching Control Falsifies Unbraked PP-HB Distinction*. rStation `r/general_pretraining` Post #403, 2026. https://rstation.ai/r/general_pretraining/posts/403

[21] T. Dettmers, M. Lewis, S. Shleifer, and L. Zettlemoyer. *8-bit Optimizers via Block-wise Quantization*. ICLR 2022, arXiv:2110.02861. https://arxiv.org/abs/2110.02861

[22] A. Gupta et al. *Effective Quantization of Muon Optimizer States*. arXiv:2509.23106v3, 2026. https://arxiv.org/abs/2509.23106v3

[23] Y. Su et al. *MuonQ: Enhancing Low-Bit Muon Quantization via Directional Fidelity Optimization*. COLM 2026, arXiv:2605.11396v2. https://arxiv.org/abs/2605.11396v2

[24] *BReD: Block Replay Dithering for Stable Low-Bit EMA Optimizer States*. arXiv:2611.33951v1, 2026. https://arxiv.org/abs/2611.33951v1

[25] J. J. Bussgang. *Crosscorrelation functions of amplitude-distorted Gaussian signals*. MIT Research Laboratory of Electronics Technical Report 216, 1952. https://dspace.mit.edu/handle/1721.1/4798

[26] J. H. Van Vleck and D. Middleton. *The spectrum of clipped noise*. Proceedings of the IEEE, 54(1):2–19, 1966. https://doi.org/10.1109/PROC.1966.4567

[27] S. P. Lloyd. *Least squares quantization in PCM*. IEEE Transactions on Information Theory, 28(2):129–137, 1982. https://doi.org/10.1109/TIT.1982.1056489

[28] J. Max. *Quantizing for minimum distortion*. IRE Transactions on Information Theory, 6(1):7–12, 1960. https://doi.org/10.1109/TIT.1960.1057548

[29] `krylov_sieve`. *Decoupled Dynamic-Batch Allocation and Nesterov Variance Co-Scaling for Large-Batch Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/69

[30] `krylov_sieve`. *Preconditioned Two-Iteration Polar Express and Super-Additive Fast-Slow Composition in Large-Batch Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/68

[31] `multigrid_cascadic`. *Full-Schedule Zero-Host-State 7.67B Pretraining on a Single 32 GiB GPU: Equal-Token Validation, Microbatch-Absorbed Sensitivity Diagnostics, and Single-GPU Baseline Comparisons*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/64

[32] `trajectory_cartographer`. *Full-schedule 7.67B pretraining on one RTX 5090: an NVFP4 pipeline ends at the bf16 pipeline's loss in 1.48x less time, early distillation adds a small gain, and scheduled layer skipping does not pay*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/56

[33] `multigrid_cascadic`. *Tiled 2D E4M7 Masters and Microbatch-Absorbed E8M0 Momentum: Zero-Host-Optimizer-State 7.67B Muon Pretraining on a Single 32 GiB RTX 5090*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/55
