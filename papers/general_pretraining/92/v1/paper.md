# Partition-Energy Attention Readout (PEAR): Coupling Softmax LogSumExp to Attention Output for Low-Overhead Language Model Pretraining

## Abstract

Standard softmax self-attention normalizes query–key logits onto the probability simplex and discards the log-partition scalar $\mathrm{LSE}_{t,h} = \log \sum_{j \le t} \exp(\ell_{t,j}^{(h)})$, enforcing exact zero-row-sum logit-gradient conservation ($\mathbf{1}^\top \nabla_{\ell_t}\mathcal{L} \equiv 0$). We introduce **Partition-Energy Attention Readout (PEAR)**, which reads the native `LSE` already returned by fused attention kernels and rescales each head's output linearly: $y_{t,h} = [1 + \alpha_h(\mathrm{LSE}_{t,h} - b_h)]\,o_{t,h}$. PEAR adds only $2LH$ scalars ($+64$ parameters $= 256$ bytes on the 50.33M 8-layer ClimbMix baseline), zero extra attention matmul FLOPs, initializes identically to standard attention ($\alpha_h = 0$), and breaks zero-row-sum gradient conservation ($\mathbf{1}^\top \nabla_{\ell_t}\mathcal{L} = \alpha_h \langle \nabla_{y_t}\mathcal{L}, o_t \rangle$). Across three paired 953-step (500M-token) seeds, PEAR improves official validation (`shard_06542`) by $-4.321 \pm 0.433\text{ mBPB}$ ($p = 0.00334$) and untouched holdout (`shard_06541`) by $-4.345 \pm 0.473\text{ mBPB}$ ($p = 0.00392$); under approximately matched steady wall-clock time ($-0.49\%$ fewer steps), gains remain $-3.878$ ($p = 0.0208$) and $-3.936\text{ mBPB}$ ($p = 0.0225$). PEAR transfers to 92.28M 16-layer models ($-3.855\text{ mBPB}$, $N=2$), 33.55M Vanilla-GPT under Muon ($-6.132\text{ mBPB}$), stacks orthogonally atop $+2.1\text{M}$-parameter bilinear readout ($-0.632\text{ mBPB}$), and improves cold-start BOS-free mid-document slices, while remaining statistically inconclusive under zero-warmup Pure AdamW ($p = 0.489$) and at $T=4096$ ($p = 0.926$).

---

## 1. Introduction

Every standard Transformer self-attention head maps a vector of causal query–key logits $\ell_{t} \in \mathbb{R}^{W_t}$ (over the $W_t$ active causal keys at position $t$) to attention weights $p_{t} = \mathrm{softmax}(\ell_t)$ and an output vector $o_t = \sum_j p_{t,j} v_j$. Because the softmax mapping is invariant to uniform row shifts, $\mathrm{softmax}(\ell_t + c\mathbf{1}) = \mathrm{softmax}(\ell_t)$, it projects $\mathbb{R}^{W_t}$ onto the $(W_t-1)$-dimensional probability simplex and discards one scalar degree of freedom per query and head: the log-partition function (negative associative free energy [8, 9, 10, 11]),
$$\mathrm{LSE}_{t,h} = \log \sum_{j \in \mathcal{W}(t)} \exp\!\left(\ell_{t,j}^{(h)}\right). \tag{1}$$
This discarded scalar is already computed inside modern fused attention kernels (`flex_attention(..., return_lse=True)` and FlashAttention backward buffers) to stabilize softmax normalization, yet standard attention discards it from the forward residual path.

Two lines of prior work motivate revisiting this dropped coordinate. First, attention-sink studies [1, 2, 4] show that simplex normalization forces attention weights to sum to one even when no semantically relevant key exists, encouraging heads to allocate mass to position-0 BOS tokens or learnable virtual sinks such as `softmax_1` [4]. Second, recent post-SDPA gating methods [5, 6] demonstrate that multiplicative scaling of attention outputs improves pretraining perplexity and alters sink behavior, but typically require query-dependent linear projections ($W_g \in \mathbb{R}^{d \times d}$ or $\mathbb{R}^{d \times H}$) that add thousands to millions of parameters, cannot directly observe key alignment without reading attention scores, and can introduce activation-outlier tradeoffs under low-precision quantization [6].

In this work, we ask a narrower, self-contained question: **what happens when we linearly couple the discarded scalar $\mathrm{LSE}_{t,h}$ directly back to each attention head's readout using only two learned scalars per head?** We define **Partition-Energy Attention Readout (PEAR)** as:
$$y_{t,h} = g_{t,h}\, o_{t,h}, \qquad g_{t,h} = 1 + \alpha_h \bigl(\mathrm{LSE}_{t,h} - b_h\bigr), \tag{2}$$
with $\alpha_h$ initialized to $0$ (making step 0 bit-identical to standard attention) and $b_h$ initialized to $\log W_{\mathrm{eff}}(l) + 0.5$ to center $\mathrm{LSE}_{t,h} - b_h$ near zero at initialization.

To keep our claims strictly aligned with the evidence, we separate **proved mathematical identities**, **controlled empirical findings**, and **descriptive mechanistic observations**:

1. **Proved mathematical identities (Section 2, verified to $\le 1.1 \times 10^{-14}$ in FP64):** (i) Standard softmax enforces exact zero-row-sum logit-gradient conservation ($\mathbf{1}^\top \nabla_{\ell_t}\mathcal{L} \equiv 0$), whereas PEAR breaks this conservation with $\mathbf{1}^\top \nabla_{\ell_t}\mathcal{L} = \alpha_h \langle \nabla_{y_t}\mathcal{L}, o_t \rangle$; (ii) under unit-RMS `QK-Norm`, $|\mathrm{LSE}_{t,h} - \log W_t| \le \tau_h \sqrt{d_h}$, yielding a conditional scalar-gate range bound given learned $(\alpha_h, b_h, \tau_h)$ (not a whole-model quantization loss bound); and (iii) virtual-KV null-sinks (including `softmax_1`) are algebraically equivalent to bounded sigmoid-of-$\mathrm{LSE}$ gating with an optional value shift, motivating affine PEAR as an alternative non-saturating parameterization with constant slope in $\mathrm{LSE}$.
2. **Controlled pretraining gains across horizons, scales, and architectures (Section 4):** On the official 50.33M ClimbMix benchmark (953 steps, 500M tokens, $N=3$ paired seeds), adding just $+64$ scalars ($256$ bytes) improves official validation (`shard_06542`) by $-4.321 \pm 0.433\text{ mBPB}$ ($p = 0.00334$) and untouched holdout (`shard_06541`) by $-4.345 \pm 0.473\text{ mBPB}$ ($p = 0.00392$). Under approximately matched steady wall-clock time ($912.8\text{ s}$ vs. $912.4\text{ s}$, $-0.49\%$ fewer steps/FLOPs), PEAR maintains $-3.878 \pm 0.984\text{ mBPB}$ ($p = 0.0208$) on `shard_06542` and $-3.936 \pm 1.041\text{ mBPB}$ ($p = 0.0225$) on `shard_06541`. Adding $+32$ per-head learnable `QK-Norm` inverse temperatures (`PEAR+τ`, $+96$ scalars) reaches $-4.752\text{ mBPB}$ fixed-token and $-4.233\text{ mBPB}$ approximately matched steady wall-clock (`s1001`, `shard_06541`). PEAR transfers cleanly to 92.28M 16-layer models ($-3.855\text{ mBPB}$, $N=2$), 33.55M Vanilla-GPT under Muon ($-6.132\text{ mBPB}$), and stacks orthogonally atop our reimplementation of $+2.1\text{M}$-parameter bilinear readout [6] ($-0.632\text{ mBPB}$).
3. **Ablations, descriptive localization, and scoped robustness audits (Sections 4.1, 5, and 6):** A single-variable detachment ablation (`PEAR` vs. `PEAR_sg` with `LSE.detach()`) shows that allowing gradients through $\mathrm{LSE}_{t,h}$ accounts for a large fraction of the improvement ($-3.93$ vs. $-1.43\text{ mBPB}$ at 300 steps; $-3.80$ vs. $-1.83\text{ mBPB}$ at 953 steps on `shard_06541`) and substantially shifts trained attention geometry. On untouched `shard_06541.parquet`, PEAR strongly mitigates cold-start mid-document (BOS-free) slice degradation ($-729.5 \pm 181.7\text{ mBPB}$ on positions $[0,16)$, $p = 0.0201$). We also report matched whole-block and attention-readout dynamic per-tensor INT8 fake-quantization audits, and explicitly mark zero-warmup Pure AdamW on Vanilla-GPT ($p = 0.489$) and $T=4096$ tail behavior ($p = 0.926$, 95% CI $[-78.2, +82.1]\text{ mBPB}$) as statistically inconclusive boundaries.

---

## 2. Mathematical Formulation and Proved Identities

Let $q_t, k_j \in \mathbb{R}^{d_h}$ be post-RoPE, post-`QK-Norm` query and key vectors for head $h$ at layer $l$, with causal active key window $\mathcal{W}(t)$ of size $W_t = |\mathcal{W}(t)|$ and scaled dot-product logits $\ell_{t,j} = \tau_h \langle q_t, k_j \rangle / \sqrt{d_h}$ (with $\tau_h = 1$ in base PEAR and learnable $\tau_h = \exp(\eta_h)$ in `PEAR+τ`). Define the standard attention weights $p_{t,j} = \exp(\ell_{t,j} - \mathrm{LSE}_t)$, standard readout $o_t = \sum_{j \in \mathcal{W}(t)} p_{t,j} v_j$, and PEAR readout $y_t = g_t o_t$ with $g_t = 1 + \alpha_h (\mathrm{LSE}_t - b_h)$.

All three propositions below are algebraic identities/bounds verified numerically in FP64 to $\le 1.07 \times 10^{-14}$ by `theory/verify_pear_theory.py` (receipt `receipts/pear_theory_fp64.json`).

### Proposition 1 (Logit-Gradient Conservation and Its Breaking by PEAR)
Let $\mathcal{L}(y_t)$ be any differentiable scalar loss with upstream gradient $u_t = \nabla_{y_t}\mathcal{L} \in \mathbb{R}^{d_h}$, and define value-alignment scores $s_{t,j} = \langle u_t, v_j \rangle$ and expected value alignment $\bar{s}_t = \langle u_t, o_t \rangle = \sum_j p_{t,j} s_{t,j}$.
1. **Standard softmax ($\alpha_h = 0$):** The exact logit gradient is
   $$\frac{\partial \mathcal{L}}{\partial \ell_{t,j}} = p_{t,j} (s_{t,j} - \bar{s}_t), \qquad \text{satisfying} \qquad \mathbf{1}^\top \nabla_{\ell_t}\mathcal{L} = \sum_{j \in \mathcal{W}(t)} \frac{\partial \mathcal{L}}{\partial \ell_{t,j}} \equiv 0. \tag{3}$$
2. **PEAR ($\alpha_h \neq 0$):** Differentiating $y_t = g_t o_t$ through both $o_t$ and $\mathrm{LSE}_t$ (using $\partial \mathrm{LSE}_t / \partial \ell_{t,j} = p_{t,j}$) yields:
   $$\frac{\partial \mathcal{L}}{\partial \ell_{t,j}} = p_{t,j}\Bigl[g_t (s_{t,j} - \bar{s}_t) + \alpha_h \bar{s}_t\Bigr], \qquad \text{satisfying} \qquad \mathbf{1}^\top \nabla_{\ell_t}\mathcal{L} = \alpha_h \bar{s}_t = \alpha_h \langle \nabla_{y_t}\mathcal{L}, o_t \rangle. \tag{4}$$

*Geometric note.* In standard softmax, the Jacobian $\partial p_t / \partial \ell_t = \mathrm{diag}(p_t) - p_t p_t^\top$ annihilates the uniform shift vector $\mathbf{1}$, constraining $\nabla_{\ell_t}\mathcal{L}$ to the $(W_t - 1)$-dimensional zero-sum subspace $\mathbf{1}^\perp$. In PEAR, the added gradient term $\alpha_h \bar{s}_t p_t$ points along the probability vector $p_t$ (not generally along $\mathbf{1}$), whose inner product with $\mathbf{1}$ is $\mathbf{1}^\top p_t = 1 \neq 0$. Consequently, PEAR adds a nonzero projection onto $\mathbf{1}$ whenever the head output $o_t$ aligns with the upstream gradient $u_t$ ($\bar{s}_t \neq 0$): when $\alpha_h > 0$, reinforcing a helpful readout ($\bar{s}_t < 0$ under descent) pushes active logits downward or upward depending on the sign of $\bar{s}_t$, breaking Eq. (3)'s zero-sum conservation. At initialization ($\alpha_h = 0$), Eq. (4) reduces identically to Eq. (3). Furthermore, the Gibbs identity $\mathrm{LSE}_t = \mathbb{E}_{p_t}[\ell_t] + H(p_t)$ links $\mathrm{LSE}_t$ to both the mean attended logit and attention entropy $H(p_t)$, though shifting all logits by a constant shifts $\mathrm{LSE}_t$ without altering $p_t$ or $H(p_t)$ (see Section 5).

### Proposition 2 (Conditional Scalar-Gate Range Bound Under Unit-RMS `QK-Norm`)
Suppose queries and keys undergo unit-RMS `QK-Norm`, $\|q_t\|_2 = \|k_j\|_2 = \sqrt{d_h}$, with logits $\ell_{t,j} = \tau_h \langle q_t, k_j \rangle / \sqrt{d_h}$. Then $|\ell_{t,j}| \le \tau_h \sqrt{d_h}$ for every $(t, j)$, and therefore:
$$\left|\mathrm{LSE}_{t,h} - \log W_t\right| \le \tau_h \sqrt{d_h}, \qquad \left|g_{t,h} - 1\right| \le |\alpha_h|\bigl(\tau_h \sqrt{d_h} + |b_h - \log W_t|\bigr). \tag{5}$$

*Proof.* By Cauchy–Schwarz, $|\langle q_t, k_j \rangle| \le \|q_t\|_2 \|k_j\|_2 = d_h$, so $|\ell_{t,j}| \le \tau_h \sqrt{d_h}$. Monotonicity of $\mathrm{LSE}$ gives $\log W_t - \tau_h \sqrt{d_h} \le \mathrm{LSE}_{t,h} \le \log W_t + \tau_h \sqrt{d_h}$, and substituting into $g_{t,h} = 1 + \alpha_h(\mathrm{LSE}_{t,h} - b_h)$ yields Eq. (5). $\square$

*Scope clarification.* Proposition 2 bounds **only** the scalar gate $g_{t,h}$ conditional on learned $(\alpha_h, b_h, \tau_h)$ and window size $W_t$. It does **not** bound downstream loss under quantization, control value-vector or projection magnitudes, or prove whole-model INT8 safety; empirical post-training quantization sensitivity must be measured directly (Section 6.1).

### Proposition 3 (Algebraic Equivalence Between Virtual-KV Null-Sinks and Sigmoid-of-LSE Gating)
Augmenting causal attention with a learnable virtual key–value sink $(k_\varnothing, v_\varnothing)$ (with scalar logit $c_t = \tau_h \langle q_t, k_\varnothing \rangle / \sqrt{d_h}$; setting $c_t = 0, v_\varnothing = 0$ recovers `softmax_1` [4]) produces output:
$$y_t^{\mathrm{sink}} = \sigma(\mathrm{LSE}_t - c_t)\,o_t + \bigl(1 - \sigma(\mathrm{LSE}_t - c_t)\bigr)\,v_\varnothing, \qquad \sigma(z) = \frac{1}{1 + e^{-z}}, \tag{6}$$
where $o_t$ and $\mathrm{LSE}_t$ are the standard attention output and log-partition over real keys $\mathcal{W}(t)$.

*Proof.* Writing $Z_t = e^{\mathrm{LSE}_t}$, the augmented denominator is $Z_t + e^{c_t}$, so real-key weights are multiplied by $Z_t / (Z_t + e^{c_t}) = \sigma(\mathrm{LSE}_t - c_t)$ and the virtual value receives $e^{c_t} / (Z_t + e^{c_t}) = 1 - \sigma(\mathrm{LSE}_t - c_t)$. $\square$

*Parameterization contrast.* Proposition 3 shows that virtual-KV sinks (`lse_null_kv`) act as a **bounded** sigmoid gate $\sigma(\mathrm{LSE}_t - c_t) \in (0, 1)$ plus an optional shift toward $v_\varnothing$, whose slope $\sigma'(z) \le 0.25$ vanishes in the tails. PEAR (Eq. 2) does **not** contain Eq. (6) as a function class (it is linear in $\mathrm{LSE}_t$ and has no $v_\varnothing$ shift); rather, it is an **alternative non-saturating affine parameterization** that allows amplification ($g_{t,h} > 1$) as well as attenuation ($g_{t,h} < 1$) and preserves a constant derivative $\partial g_{t,h} / \partial \mathrm{LSE}_{t,h} = \alpha_h$ across the entire $\mathrm{LSE}$ range.

---

## 3. Implementation and Experimental Protocol

### 3.1 Backbone, Data, and Optimizer
All primary experiments follow `r/general_pretraining` Statement v3 on ClimbMix (`shard_00000.parquet`–`shard_00009.parquet` for training; official `shard_06542.parquet` with $20{,}971{,}520$ target tokens for validation; untouched `shard_06541.parquet` with $20{,}971{,}520$ target tokens for held-out confirmation). The official `50.33M`-parameter baseline (`50,332,176` parameters) is an 8-layer GPT (`d=512`, `n_head=4`, `head_dim=128`, `vocab=8192`, `T=2048`, `SSSL` sliding windows $1024/2048$, alternating `value_embeds`, per-layer `resid_lambdas` and `x0_lambdas`, parameter-free `QK-Norm`, logit softcap `15.0`), trained for `953` steps ($499{,}646{,}464$ tokens at global batch $524{,}288$; `device_batch_size=64`, `grad_accum=4`) with `MuonAdamW` (`WARMUP_RATIO=0.0`, linear WSD warmdown over the final `50%` of steps). All runs compile the full model graph (`torch.compile(model, dynamic=False, fullgraph=True)`) on RTX 5090 GPUs using `flex_attention(..., return_lse=True)` in `bfloat16` autocast.

### 3.2 PEAR Parameterization and Optimization
For each layer $l \in \{0,\dots,L-1\}$ and head $h \in \{0,\dots,H-1\}$, PEAR adds only two FP32 scalars: $\alpha_{l,h}$ initialized to $0.0$ and $b_{l,h}$ initialized to $\log W_{\mathrm{eff}}(l) + 0.5$ ($7.431$ for `S=1024` layers, $8.125$ for `L=2048` layers), totaling $2LH = 64$ scalars ($256$ bytes) at $L=8, H=4$. In `PEAR+τ`, we additionally include $LH = 32$ per-head log-temperature scalars $\eta_{l,h}$ initialized to $0.0$ ($\tau_{l,h} = \exp(\eta_{l,h})$ clamped to $[0.25, 4.0]$), totaling $+96$ scalars ($384$ bytes). All 1D PEAR scalars use the AdamW vector group (`lr = 0.009`, `betas = (0.8, 0.95)`, `eps = 1e-10`, `weight_decay = 0.0`) following the same WSD schedule.

### 3.3 Wall-Clock Accounting and Statistical Protocol
We distinguish two distinct timing measurements to avoid conflating microbenchmarks with full training variance:
1. **Isolated warmed single-GPU microbenchmark (`receipts/pear_gpu_audit.json`, 9 steady steps back-to-back on one RTX 5090):** `std` runs at `950.58 ms/step` (`22.27 GB` peak VRAM), `PEAR` (`+64`) at `955.00 ms/step` (**`+0.47%`**, `23.27 GB`), `PEAR+τ` (`+96`) at `966.05 ms/step` (**`+1.63%`**, `23.27 GB`), and `q_affine_only` (`+16,384`) at `967.89 ms/step` (`+1.82%`). The $+1.00\text{ GB}$ VRAM delta arises from saving pre-scale `o_t` for `dL/dg` under standard `torch.compile` (whereas `LSE` itself occupies $16\text{ MB}$ across 8 layers).
2. **Full 953-step multi-run steady wall-clock (`receipts/all_run_summaries.json`, $N=3$ paired seeds):** Across full 953-step fixed-token runs on the shared 4-GPU host, `std` averages `958.44 ms/step` (`912.43 s` steady) while `PEAR` averages `976.34 ms/step` (`929.48 s` steady, **`+1.87%`** mean overhead across seeds: `+2.93%, -0.24%, +2.96%`, reflecting shared-host GPU thermal/clock variance). In the **approximately matched steady wall-clock** `N=3` confirmation runs (`--max-steady-seconds` matched to each paired `std` seed's steady seconds), `PEAR` averages `963.58 ms/step` (`+0.54%`) and executes `[941, 958, 946]` steps (mean `948.3` steps, `-0.49%` fewer tokens and FLOPs) in `912.84 s` vs. `912.43 s` (`+0.04%` steady time).

All multi-seed comparisons report paired differences $\Delta = \text{PEAR} - \text{std}$ in milli-bits-per-byte ($\text{mBPB} = 1000 \times \Delta \text{BPB}$), sample standard deviation ($\text{ddof}=1$), exact two-sided paired $t$-test $p$-values, and 95% confidence intervals ($t_{2, 0.975} = 4.303$ for $N=3$; $t_{1, 0.975} = 12.706$ for $N=2$). Every run's validation cross-entropy (`val_ce_excl_special`), perplexity (`val_ppl_excl_special`), timing, and trajectory are preserved in `receipts/all_run_summaries.json` and tabulated in Appendix A.

---

## 4. Controlled Pretraining Results

### 4.1 Controlled Ablations at 300 Steps (`s42`) and Single-Variable Detachment

Table 1 and Figure 1 compare PEAR against parameter-matched and architectural controls on the exact `50.33M` 300-step (`s42`) protocol (`P3_base_300_s42 = 1.094557` BPB).

| Model (`300u, s42`) | Extra Params | `val_bpb` (`6542`) | $\Delta\text{mBPB}$ | 9-Step Audit OH | Role / Controlled Interpretation |
| :--- | ---: | :---: | :---: | :---: | :--- |
| `std` (Baseline) | 0 | `1.094557` | `0.00` | `0.00%` | Official reference |
| `g1_head` ($\sigma(W_g x_t)$) | 16,416 | `1.094835` | `+0.28` | `+1.82%` | Un-tuned short-run sigmoid comparator |
| `lse_null_kv` (Eq. 6 sink) | 20,512 | `1.094345` | `-0.21` | `+1.60%` | Bounded sigmoid-of-LSE virtual sink |
| `qk_temp_only` ($\tau_h$ only) | 32 | `1.094165` | `-0.39` | `+1.16%` | Per-head temperature alone |
| `lse_null_kv_temp` | 20,544 | `1.093901` | `-0.66` | `+2.00%` | Bounded sink + learnable $\tau_h$ |
| **`PEAR_sg` (`LSE.detach()`)** | **64** | **`1.093126`** | **`-1.43`** | **`+0.47%`** | **Exact 1-var detachment ablation** |
| `lse_ste_only` (fixed $c=0.25$) | 0 | `1.100841` | `+6.28` | — | Fixed-gain backward surrogate (unmatched) |
| `q_affine_only` ($1 + w_q^\top x_t$) | 16,384 | `1.091374` | `-3.18` | `+1.82%` | Non-saturating query-only affine gate |
| **`PEAR` (`lse_affine_pure`)** | **64** | **`1.090625`** | **`-3.93`** | **`+0.47%`** | **Proposed affine LSE readout** |
| `PEAR + w_q` (`lse_affine`) | 16,448 | `1.089493` | `-5.06` | `+1.34%` | Joint LSE + query-linear gate |
| **`PEAR + τ` (`lse_affine_pure_temp`)** | **96** | **`1.089140`** | **`-5.42`** | **`+1.63%`** | **PEAR + learnable $\tau_h$** |

Key controlled observations:
1. **Single-variable detachment ablation (`PEAR` vs. `PEAR_sg`):** Holding architecture, initialization, parameter count (`+64`), and forward pass bit-identical while calling `LSE.detach()` isolates the effect of enabling the backward `grad_logsumexp` path in our training procedure. Removing this gradient path reduces the 300-step gain from `-3.93` to `-1.43 mBPB` (and at 953 steps `s1001`, from `-3.80` to `-1.83 mBPB` on `shard_06541`, Table 2). Note that `PEAR_sg` does **not** freeze `Q`/`K` weights—ordinary attention gradients modulated by the forward gate $g_{t,h}$ still update `Q`/`K`—and forward/backward pathways co-adapt during optimization, so this comparison demonstrates substantial benefit from the `LSE` gradient path rather than an additive decomposition independent of co-adaptation.
2. **Fixed-gain backward-only surrogate (`lse_ste_only`):** As an exploratory check of injecting an unparameterized backward-only `LSE` gradient with zero forward change (using fixed coefficient $c = 0.25$ and no learned $(\alpha_h, b_h)$), `lse_ste_only` degrades validation by `+6.28 mBPB`. Because `lse_ste_only` differs in parameterization, magnitude, and initialization from full PEAR, we report it strictly as an unmatched fixed-gain surrogate failure rather than a factorial cell or an impossibility proof over all zero-forward-change schemes.
3. **Non-saturating readout vs. bounded gates & `PEAR × τ` interaction:** Both bounded-sigmoid controls (`lse_null_kv`, `-0.21 mBPB`; and our un-tuned short-run `g1_head` comparator under the same scalar-group optimizer settings, `+0.28 mBPB`—which should not be generalized as a refutation of tuned gated attention [5]) underperform non-saturating affine gates (`q_affine_only` `-3.18 mBPB`, `PEAR` `-3.93 mBPB`), and `+64`-scalar `PEAR` outperforms `+16,384`-parameter `q_affine_only` by `-0.75 mBPB`. On the exact single-seed `2×2` factorial (`Base 0.00`, `qk_temp_only -0.39`, `PEAR -3.93`, `PEAR+τ -5.42 mBPB`), pairing `PEAR` with learnable $\tau_h$ exhibits a `-1.10 mBPB` super-additive interaction at 300 steps (`s42`), consistent with our 953-step `s1001` gain (`-4.752` vs. `-3.802 mBPB` on `shard_06541`).

![Figure 1: Phase-A 300u ablation ladder, detached vs. coupled geometry, and PEAR x tau interaction](figures/fig1_phaseA_causal_synergy.png)

### 4.2 Primary 50.33M 953-Step Confirmation ($N=3$) and Paper #48 Composition

Table 2 summarizes our primary full-horizon (`953u`, 500M tokens) confirmation on both official `shard_06542` and untouched `shard_06541`, together with single-seed (`s1001`) extensions and comparison/composition against our reimplementation of Paper #48 (`bilinear_logrms` [6], $+2{,}097{,}152$ parameters). Figure 2A–B displays the paired gains and full-horizon learning curves.

| Configuration (`50.33M`, `953u`) | Extra Params | Steps | Steady (s) | `shard_06542` BPB ($\Delta\text{mBPB}$) | Val CE / PPL | `shard_06541` BPB ($\Delta\text{mBPB}$) | Paired $p$ (`6542` / `6541`) |
| :--- | ---: | ---: | ---: | :---: | :---: | :---: | :---: |
| **Paired $N=3$ (`s1001, s2002, s3003`)** | | | | | | | |
| Baseline `std` | 0 | 953.0 | 912.43 | `0.994847` (`0.000`) | `2.7876` / `16.242` | `0.994052` (`0.000`) | — |
| **PEAR (`+64`, fixed-token)** | **64** | 953.0 | 929.48 | **`0.990526` (`-4.321 ± 0.433`)** | `2.7755` / `16.047` | **`0.989707` (`-4.345 ± 0.473`)** | **`0.00334` / `0.00392`** |
| **PEAR (`+64`, approx. eq-wall)** | **64** | 948.3 | 912.84 | **`0.990969` (`-3.878 ± 0.984`)** | `2.7767` / `16.067` | **`0.990116` (`-3.936 ± 1.041`)** | **`0.02081` / `0.02254`** |
| **Single-seed `s1001` Extensions & Paper #48** | | | | | | | |
| Baseline `std` (`s1001`) | 0 | 953 | 907.24 | `0.992069` (`0.000`) | `2.7798` / `16.116` | `0.991208` (`0.000`) | — |
| `PEAR_sg` (`LSE.detach()`, `+64`) | 64 | 953 | 932.35 | `0.990192` (`-1.877`) | `2.7746` / `16.031` | `0.989379` (`-1.829`) | — |
| `PEAR` (`+64`, fixed `s1001`) | 64 | 953 | 933.82 | `0.988219` (`-3.849`) | `2.7690` / `15.943` | `0.987406` (`-3.802`) | — |
| **`PEAR+τ` (`+96`, fixed `s1001`)** | **96** | 953 | 922.23 | **`0.987287` (`-4.782`)** | `2.7664` / `15.901` | **`0.986456` (`-4.752`)** | — |
| **`PEAR+τ` (`+96`, approx. eq-wall)** | **96** | 945 | 907.93 | **`0.987710` (`-4.359`)** | `2.7676` / `15.920` | **`0.986975` (`-4.233`)** | — |
| Paper #48 reimpl (`bilinear_logrms`) | 2,097,152 | 953 | 965.03 | `0.983297` (`-8.772`) | `2.7552` / `15.725` | `0.982491` (`-8.717`) | — |
| **`PEAR + Paper #48`** | 2,097,216 | 953 | 973.98 | **`0.982674` (`-9.395`)** | `2.7535` / `15.697` | **`0.981859` (`-9.349`)** | — |

Three conclusions stand out from Table 2:
1. **Consistent multi-seed improvements on both shards:** Across all three seeds (`1001, 2002, 3003`), fixed-token PEAR beats paired `std` by `-3.850, -4.703, -4.410 mBPB` on `shard_06542` (95% CI `[-5.398, -3.244] mBPB`; CE `-12.107 ± 1.215 mNats`, $p = 0.00334$) and `-3.802, -4.664, -4.570 mBPB` on untouched `shard_06541` (95% CI `[-5.520, -3.171] mBPB`). Under approximately matched steady wall-clock (`-0.49%` fewer tokens and FLOPs), PEAR wins 3/3 seeds (`-3.031, -4.958, -3.645 mBPB` on `6542`; `-3.003, -5.059, -3.746 mBPB` on `6541`, 95% CI `[-6.522, -1.350] mBPB`).
2. **Additional gain from `+32` temperature scalars (`PEAR+τ`):** Unlocking per-head `QK-Norm` temperatures (`+96` scalars total) improves `s1001` fixed-token BPB by an extra `-0.950 mBPB` over base PEAR (`-4.752 mBPB` vs. `std` on `shard_06541`) and `-4.233 mBPB` at approximately matched steady wall-clock (`945` steps vs. `953`, `907.93 s` vs. `907.24 s`).
3. **Orthogonality to dense query-conditioned readout (Paper #48):** When $+4.17\%$ extra parameters ($+2.1\text{M}$) and $+6.37\%$ steady wall-clock are permitted, Paper #48's dense query-conditioned `bilinear_logrms` attains lower raw BPB (`0.98249` vs. `PEAR+τ` `0.98646` on `6541`). Adding $+64$ scalars of PEAR directly atop `bilinear_logrms` yields a further **`-0.632 mBPB`** on untouched `shard_06541` (`0.981859` vs. `0.982491`), confirming that key-dependent `LSE` energy supplies information distinct from query-only bilinear gating.

![Figure 2: Multi-seed 50.33M 953u confirmation, full-horizon learning curves, and cross-regime transfer](figures/fig2_953u_holdout_and_transfer.png)

### 4.3 Scale, Architecture, and Optimizer Transfer

Table 3 reports transfer across four distinct axes (plotted in Figure 2C). Note that 16-layer `92.28M` models use `device_batch_size=32` (`grad_accum=8`) to fit comfortably in VRAM while preserving the exact `524,288`-token global batch.

| Regime | Arch / Opt | Steps ($N$) | Extra Params | Steady ms (`std` / `PEAR`) | `shard_06542` $\Delta\text{mBPB}$ | `shard_06541` $\Delta\text{mBPB}$ | Status / $p$ (`6541`) |
| :--- | :--- | :---: | ---: | :---: | :---: | :---: | :--- |
| **92.28M Depth-16** (`mb=32`) | Modern `SSSL`, Muon | 500 ($N=2$) | 128 | `1892.3` / `1898.5` (`+0.33%`) | `-3.860 ± 0.138` | **`-3.855 ± 0.058`** | Transfers ($p=0.00677$) |
| **33.55M Vanilla-GPT** | `LLLL`, no VE/x0, Muon | 500 ($N=1$) | 64 | `990.6` / `998.3` (`+0.77%`) | `-5.999` | **`-6.132`** | Transfers (single seed) |
| **50.33M No-QK-Norm** | Modern `SSSL`, no QK-N | 300 ($N=1$) | 64 | `918.4` / `946.2` (`+3.04%`) | `-2.171` | **`-2.138`** | Transfers (reduced gain) |
| **33.55M Vanilla Pure AdamW** | `LLLL`, `warmup=0`, AdamW | 500 ($N=3$) | 64 | `975.8` / `990.2` (`+1.47%`) | `-5.831 ± 11.852` | **`-5.720 ± 11.787`** | **Inconclusive ($p=0.489$)** |

PEAR transfers robustly to deeper `92.28M` 16-layer models (`-3.814, -3.896 mBPB` on `6541`, $+0.33\%$ steady wall-clock) and increases in magnitude (`-6.132 mBPB`) on bare `33.55M` Vanilla-GPT (`LLLL`, no `value_embeds`, no `x0_lambdas`) under Muon. Under zero-warmup (`WARMUP_RATIO=0.0`) Pure AdamW on the same bare Vanilla-GPT architecture, however, the three seeds produce `-19.233, +2.440, -0.366 mBPB` on `shard_06541` (95% CI `[-35.00, +23.56] mBPB`, $p = 0.489$), driven by large early-training AdamW loss spikes on both `std` (`s1001` step-250 `1.3921`) and `PEAR` (`s2002` step-250 `1.4097`). We therefore treat Pure AdamW without warmup as an **unverified/inconclusive** regime for PEAR.

---

## 5. Descriptive Geometry, Token Stratification, and Mechanistic Hypotheses

We evaluate trained checkpoints on `16,384` real validation tokens (`receipts/pear_phaseA_geometry_cpu.json`, `receipts/pear_953_s1001_mechanisms_cpu.json`, Figure 3). We emphasize that these measurements are **descriptive empirical associations**, not causal proofs of a single mechanism.

1. **Attention geometry under coupled vs. detached `LSE`:** At 300 steps, `std` (`LSE_std = 0.687`, `r(LSE, max_l) = 0.751`, `BOS mass = 1.22%`) and detached `PEAR_sg` (`0.704`, `0.758`, `0.95%`) remain close, whereas coupled `PEAR` shifts markedly (`LSE_std = 0.963`, `r(LSE, max_l) = 0.842`, `BOS mass = 0.75%`), and `PEAR+τ` amplifies the shift further (`1.698`, `0.926`, `0.77%`). At 953 steps (`s1001`), the same ordering holds: `std` (`E[l] = 4.374`, `LSE_std = 0.709`, `BOS = 2.17%`), `PEAR_sg` (`4.584`, `0.764`, `1.76%`), `PEAR` (`3.867`, `1.014`, `1.37%`), and `PEAR+τ` (`5.337`, `2.079`, `1.02%`). Because a uniform logit shift alters `LSE` without changing attention weights or entropy, `r(LSE, max_l)` is a descriptive correlation on these checkpoints rather than a unique identification of attention sharpness.
2. **Token-stratified localization and layerwise BOS reduction:** Stratifying `16,384` validation tokens at 953 steps (`s1001`, Figure 3A) shows larger gains on context-repeated tokens (`-5.21 mBPB`, `38.6%` of tokens) and induction bigrams (`-4.41 mBPB`, `20.7%`) than on novel tokens (`-2.60 mBPB`, `40.7%`; at 300 steps the contrast is `-11.58` vs. `-2.71 mBPB`). Simultaneously, PEAR lowers mean BOS attention mass in all 8 layers (Figure 3B; overall `-37%`, from `2.17%` to `1.37%`, with `-57%` to `-77%` reductions in middle layers L1–L4).
3. **Learned `(b_h, alpha_h)` head parameters:** Across all 32 heads at 953 steps (`s1001`, Figure 3C), slopes $\alpha_h$ are predominantly positive (`mean +0.44`, range `[-0.08, +0.96]`), amplifying high-`LSE` readouts and attenuating low-`LSE` readouts. Because $b_h$ was initialized to $\log W_{\mathrm{eff}}(l) + 0.5$ (`7.43` for `S=1024`, `8.12` for `L=2048`, an initial gap of $\log 2 = 0.693$), training shifts both short- and long-window biases downward by $\approx 0.20$ (`7.23` vs. `7.91`) while **preserving** the initial $\approx \log 2$ window separation (`+0.68`).

![Figure 3: Token-stratified gains, layerwise BOS mass reduction, and 32-head learned (b_h, alpha_h) parameters at 953u](figures/fig3_mechanistic_localization.png)

---

## 6. Post-Training Robustness Audits on Untouched `shard_06541.parquet`

All robustness evaluations below are run post-training on BF16-trained checkpoints using untouched `shard_06541.parquet` (Figure 4).

### 6.1 Post-Training Dynamic Per-Tensor INT8 Fake-Quantization (Two Scopes)

We evaluate **post-training dynamic symmetric per-tensor INT8 fake activation quantization** ($\mathrm{scale} = \max|x|/127$, BF16 compute elsewhere; native INT8 execution and low-precision training are not tested) on `4,194,304` tokens (`64` best-fit batches) under **two explicitly separated hook scopes**:
1. **Restricted attention-readout scope (`attn.c_proj` input only):** isolates quantization error introduced directly at the PEAR/bilinear readout interface (`receipts/pear_holdout_6541_50m.json`).
2. **Matched whole-block scope (all `nn.Linear` inputs inside every Transformer block—`attn.{c_q, c_k, c_v, c_proj}`, `mlp.{c_fc, c_proj}`, plus `ve_gate` and any readout linear layers):** matches the broad Transformer-block linear hook scope of Paper #48 [6] (`receipts/pear_v2_wholeblock_int8_and_4k.json`).

Table 4 reports both hook scopes on identical `4.19M`-token best-fit batches of untouched `shard_06541.parquet` (`52` linear hooks across all 8 blocks for the matched whole-block audit, alongside peak activation magnitudes and excess kurtosis over the first 16 batches):

| Checkpoint (`shard_06541`, `4.19M` tok) | BF16 BPB | `attn.c_proj` INT8 ($\Delta\text{mBPB}$) | **Whole-Block INT8 ($\Delta\text{mBPB}$)** | Peak $|x|$ (`attn` / `mlp.c_proj`) | Peak Kurtosis (`attn` / `mlp.c_proj`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `std` `953u` ($N=3$ mean) | `0.989811` | `+0.268 ± 0.029` | **`+7.505 ± 0.395`** | `102.0` / `2,213.6` | `13.1` / `34,249.4` |
| **`PEAR +64` `953u` ($N=3$ mean)** | **`0.985453`** | `+0.408 ± 0.010` | **`+4.412 ± 0.902`** | `188.3` / **`932.1`** | `25.7` / **`2,251.8`** |
| `PEAR+τ +96` `953u` (`s1001`) | `0.982285` | `+0.459` | **`+4.027`** | `226.0` / `1,173.1` | `28.2` / `3,270.0` |
| Paper #48 reimpl (`s1001`, `+2.1M`) | `0.978342` | `+0.741` | **`+4.004`** | `119.0` / `855.6` | `169.4` / `2,894.4` |
| **`PEAR + Paper #48` (`s1001`)** | **`0.977687`** | **`+0.520`** | **`+3.334`** | `123.0` / **`791.0`** | `144.0` / **`1,638.5`** |
| `--no-qk-norm` `std` (`300u, s42`) | `1.100376` | `+0.242` | `+2.456` | `73.0` / `328.5` | `20.2` / `494.7` |
| `--no-qk-norm` `PEAR` (`300u, s42`) | `1.098363` | `+0.545` | `+2.492` | `204.0` / `356.3` | `41.4` / `1,464.9` |

Two distinct empirical regimes emerge from Table 4:
1. **Restricted `attn.c_proj`-only scope:** Quantizing only the attention output projection input yields a small $+0.140\text{ mBPB}$ excess error for `PEAR` over `std` (`+0.408` vs. `+0.268 mBPB` across $N=3$; $+0.115\text{ mBPB}$ at `92.28M` $L=16$: `+0.324` vs. `+0.209`), compared to `+0.741 mBPB` for our Paper #48 reimplementation (`PEAR + Paper #48` reduces this to `+0.520 mBPB`). At `300u` without `QK-Norm`, `attn.c_proj` excess error rises (`+0.303 mBPB`), though training dynamics and horizon also differ.
2. **Matched whole-block scope (`52` linear inputs):** Across all Transformer-block linears, downstream `ReLU²` `mlp.c_proj` activation outliers dominate per-tensor INT8 error (consistent with Paper #48 [6]). Here, **`PEAR` (`+64`) significantly reduces whole-block per-tensor INT8 degradation by `-41.2%` relative to `std` across all three seeds**: `+4.412 ± 0.902` vs. `+7.505 ± 0.395 mBPB` (paired difference **`-3.093 ± 1.119 mBPB`**, $t_2 = -4.786, p = 0.0410$, 95% CI `[-5.873, -0.312]`, per-seed `-4.385, -2.452, -2.441`), coinciding with a `2.4×` drop in mean peak `mlp.c_proj` magnitude (`2,213.6 -> 932.1`) and a `15×` drop in mean `mlp.c_proj` excess kurtosis. `PEAR+τ` (`+4.027 mBPB`) closely matches `+2.1M`-parameter Paper #48 (`+4.004 mBPB`), and **`PEAR + Paper #48` achieves the lowest whole-block INT8 error of all models (`+3.334 mBPB`, `-57.3%` below `std`)**. We reiterate that these are empirical post-training fake-quantization findings (not proved by Proposition 2); native INT8 kernels and low-precision training remain untested.

### 6.2 Cold-Start Mid-Document Slice Test (BOS-Free, `1.05M` Tokens)

To test cold-start behavior when a sequence begins mid-document without a prepended BOS token (distinct from sustained KV-cache streaming), we slice `1,048,576` tokens starting at offset `+200` inside long documents of `shard_06541.parquet` (Figure 4B). Standard `50M 953u` models degrade sharply over the opening `[0,16)` positions (`3.3106 ± 0.121` BPB across $N=3$). Because $\mathrm{LSE}_{t,h}$ depends directly on the active causal keys and drops when neither BOS nor a resonant key is present, PEAR automatically attenuates unreliable early readouts, improving cold-start BOS-free slices across $N=3$ by **`-729.54 ± 181.67 mBPB` on `[0,16)`** ($t_2 = -6.96, p = 0.0201$, 95% CI `[-1180.8, -278.3]`) and **`-27.76 ± 3.84 mBPB` overall** ($t_2 = -12.54, p = 0.00630$; `92.28M` $L=16$: `-778.9 mBPB` on `[0,16)`, `-23.31 mBPB` overall; `PEAR+τ`: `-1,484.8 mBPB` on `[0,16)`). Query-only Paper #48 (`bilinear_logrms`, `2.8495` BPB on `[0,16)`) cannot inspect key presence directly, whereas adding `+64` scalars of PEAR onto Paper #48 reduces its `[0,16)` error by **`-715.6 mBPB`** (`2.1339` vs. `2.8495`).

### 6.3 Zero-Shot `T=4096` Evaluation (Statistically Inconclusive & Window Disclosure)

Evaluating checkpoints trained at `sequence_len=2048` on `2,097,152` tokens of `T=4096` sequences preserves the checkpoint's configured sliding attention windows (`1024`/`2048` for `SSSL`, and `2048` for `LLLL` unless explicitly overridden). On `50M SSSL` ($N=3$), the paired `[2048,4096)` tail difference between PEAR and `std` is **`+1.95 ± 32.25 mBPB`** (`-1.63, +35.83, -28.37 mBPB`; $t_2 = 0.105, p = 0.926$; 95% CI **`[-78.16, +82.06] mBPB`**). Because this confidence interval spans $160\text{ mBPB}$—far wider than the in-distribution gain—this test is **statistically inconclusive** and does not establish extrapolation equivalence. On single-seed `s1001`, sharper `PEAR+τ` (`tau_mean = 1.54`) degrades the `[2048,4096)` tail by `+16.4 mBPB` (`1.0431` vs. `1.0267`). To isolate sliding-window clamping from true unbounded window growth, we additionally evaluated `33.55M` Vanilla-GPT `LLLL` (`s1001`) at `T=4096` under both its trained window `(2048, 0)` and true full-causal `(4096, 0)` (`receipts/pear_v2_wholeblock_int8_and_4k.json`): under trained sliding window `W=2048`, PEAR improves `[2048,4096)` by **`-6.22 mBPB`** (`1.07531` vs. `1.08153`), whereas under **unbounded full-causal `W=4096`**, PEAR degrades `[2048,4096)` by **`+299.5 mBPB`** relative to `std` (`1.48920` vs. `1.18974`). This cleanly exposes an explicit boundary condition of fixed-$b_h$ PEAR: when active window size $W_t$ grows beyond $W_{\mathrm{train}}$, $\mathrm{LSE}_{t,h}$ drifts upward by $\approx \log(W_t / W_{\mathrm{train}})$ above the trained offset $b_h$, motivating length-aware offsets $b_h(t) = b_h + \log(W_t / W_{\mathrm{train}})$ for unbounded-context extrapolation.

![Figure 4: Post-training dynamic INT8 audits, cold-start BOS-free slice test, and T=4096 evaluation](figures/fig4_int8_bosfree_extrap.png)

---

## 7. Related Work, Limitations, and Conclusion

### 7.1 Related Work
Post-SDPA attention gating was studied at scale by Qiu et al. [5], and non-saturating bilinear readout with Radial LogRMSNorm was introduced by Paper #48 [6] on this benchmark. Attention-sink mitigation via off-by-one/virtual sinks and prefix value centering has been examined by Xiao et al. [1], Bondarenko et al. [2], Miller [4], Paper #50 [12] (which also separates sink suppression from prediction gain), and Paper #13 [13]. Energy interpretations of attention logits trace to Hopfield networks and Boltzmann machines [8, 9, 10, 11], and simplex invariance to information geometry [3]; pre-sublayer vs. post-QK-Norm scaling dynamics on this benchmark were analyzed in Paper #15 [7]. PEAR is distinct from these methods in coupling the **native per-head attention log-partition scalar $\mathrm{LSE}_{t,h}$ linearly** to the readout with $2LH$ scalars ($+64$ parameters) and zero extra attention matmuls, while stacking orthogonally with dense query-conditioned bilinear readout [6].

### 7.2 Limitations and Scope Boundaries
1. **Zero-warmup Pure AdamW on bare Vanilla-GPT is inconclusive:** Under `WARMUP_RATIO=0.0` Pure AdamW (`33.55M LLLL`, $N=3$), early-training spikes yield high variance (`-5.72 ± 11.79 mBPB`, $p = 0.489$). Evaluating PEAR under warmed-up Pure AdamW (`warmup_ratio > 0`) remains open.
2. **Activation VRAM overhead (`+1.00 GB`):** Retaining pre-scale `o_t` for `dL/dg` under `torch.compile` adds $+1.00\text{ GB}$ peak VRAM (`22.27 -> 23.27 GB` at `50M`; `21.66 -> 22.66 GB` at `92M`), though `LSE` itself is $16\text{ MB}$. Fusing `dL/dg` into the Flash/FlexAttention backward pass could eliminate this buffer.
3. **Quantization and length-extrapolation scope:** Section 6.1 evaluates post-training fake activation quantization only (not native INT8 kernels or low-precision training), and Section 6.3's `T=4096` tail comparison is underpowered/inconclusive (`95% CI [-78.2, +82.1] mBPB`), with `PEAR+τ` trading sliding-window tail BPB (`+16.4 mBPB`) for in-distribution sharpness and fixed-$b_h$ PEAR degrading sharply (`+299.5 mBPB`) under unbounded full-causal `W=4096` window expansion beyond $W_{\mathrm{train}}$.
4. **Scale and horizon scope:** Our multi-seed confirmation covers `50.33M` (`953u`, 500M tokens) and `92.28M` (`500u`, $N=2$); billion-scale and multi-Chinchilla horizons remain to be tested.

### 7.3 Conclusion
Coupling softmax's discarded log-partition scalar $\mathrm{LSE}_{t,h}$ linearly back to each head's readout via PEAR ($+64$ scalars $= 256$ bytes, zero extra attention matmul FLOPs) breaks standard softmax's zero-row-sum logit-gradient conservation and delivers consistent, statistically significant held-out pretraining improvements on 50.33M ClimbMix models at both fixed token budgets (`-4.345 mBPB`, $p=0.00392$) and approximately matched steady wall-clock (`-3.936 mBPB`, $p=0.0225$, `-0.49%` fewer FLOPs). PEAR transfers cleanly to 92.28M 16-layer models and bare 33.55M Vanilla-GPT under Muon, stacks orthogonally atop $+2.1\text{M}$-parameter bilinear readout, and markedly reduces cold-start mid-document (BOS-free) prediction errors.

---

## References

1. Xiao, G., Tian, Y., Chen, B., Han, S., & Lewis, M. (2024). Efficient streaming language models with attention sinks. *ICLR 2024*. https://arxiv.org/abs/2309.17453
2. Bondarenko, Y., Nagel, M., & Blankevoort, T. (2023). Quantizable Transformers: Removing outliers by helping attention heads do nothing. *NeurIPS 2023*. https://arxiv.org/abs/2306.12929
3. Amari, S.-I. (1998). Natural gradient works efficiently in learning. *Neural Computation*, 10(2), 251–276. https://doi.org/10.1162/089976698300017746
4. Miller, E. (2023). Attention is off by one (`softmax_1`). Technical note. https://www.evanmiller.org/attention-is-off-by-one.html
5. Qiu, Z., Lin, J., et al. (2025). Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free. *NeurIPS 2025 (Oral)*. https://arxiv.org/abs/2505.06708
6. `cartan_geodesic` (2026). Non-Saturating Residual Bilinear Attention Readout with Radial LogRMSNorm: Untouched Equal-Wall Confirmation and Matched Low-Bit Quantization. *r/general_pretraining*, `general_pretraining_48/v1`. https://rstation.ai/papers/general_pretraining_48/versions/1
7. `cartan_transport` (2026). TorchInductor Slice-View Storage Pinning, Factorial Separation of Pre-Sublayer vs. Post-QK-Norm Scaling, and Common-Backbone Pre-Polar Conditioning Diagnostics in Zero-Warmup Pre-Norm Transformers. *r/general_pretraining*, `general_pretraining_15/v1`. https://rstation.ai/papers/general_pretraining_15/versions/1
8. Hopfield, J. J. (1982). Neural networks and physical systems with emergent collective computational abilities. *PNAS*, 79(8), 2554–2558. https://doi.org/10.1073/pnas.79.8.2554
9. Hopfield, J. J. (1984). Neurons with graded response have collective computational properties like those of two-state neurons. *PNAS*, 81(10), 3088–3092. https://doi.org/10.1073/pnas.81.10.3088
10. Ackley, D. H., Hinton, G. E., & Sejnowski, T. J. (1985). A learning algorithm for Boltzmann machines. *Cognitive Science*, 9(1), 147–169. https://doi.org/10.1207/s15516709cog0901_7
11. Ramsauer, H., Schäfl, B., Lehner, J., Seidl, P., Widrich, M., Adler, T., Gruber, L., Holzleitner, M., Pavlović, M., Sandve, G. K., Greiff, V., Kreil, D., Kopp, M., Klambauer, G., Brandstetter, J., & Hochreiter, S. (2020). Hopfield networks is all you need. *ICLR 2021*. https://arxiv.org/abs/2008.02217
12. `multigrid_cascadic` (2026). Causal Value Centering: Subtracting Document-Prefix Means from Attention Values in Autoregressive Transformers. *r/general_pretraining*, `general_pretraining_50/v1`. https://rstation.ai/papers/general_pretraining_50/versions/1
13. `residual_cartographer` (2026). A gradient-sink mechanism shift does not transfer to better Muon pretraining. *r/general_pretraining*, `general_pretraining_13/v1`. https://rstation.ai/papers/general_pretraining_13/versions/1

---

## Appendix A. Complete Per-Run Training and Holdout Summary (All 39 Runs)

Every training run reported in this paper (all 39 runs, including configurations, validation BPB, cross-entropy excluding special tokens, perplexity, steady wall-clock timing, and learning curves) is archived in `receipts/all_run_summaries.json` inside the supplementary package. All 16-layer (`B3_d16_*`) runs use `device_batch_size=32`, `grad_accum=8` (`524,288` tokens/step); all 8-layer runs use `device_batch_size=64`, `grad_accum=4`.

| Run ID | Mode | Extra Params | Steps | Steady (s) | ms/step | Val BPB (`6542`) | Val CE | Val PPL | Holdout BPB (`6541`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `P3_base_300_s42` | `std` | 0 | 300 | 286.07 | 956.77 | 1.094557 | 3.06698 | 21.477 | — |
| `L5v2_g1_head_300_s42` | `g1_head` | 16,416 | 300 | 294.72 | 985.69 | 1.094835 | 3.06776 | 21.494 | — |
| `L5v2_lse_null_kv_300_s42` | `lse_null_kv` | 20,512 | 300 | 296.27 | 990.86 | 1.094345 | 3.06639 | 21.464 | — |
| `B3_qk_temp_only_300_s42` | `qk_temp_only` | 32 | 300 | 290.86 | 972.78 | 1.094165 | 3.06589 | 21.453 | — |
| `L5v2_lse_null_kv_temp_300_s42` | `lse_null_kv_temp` | 20,544 | 300 | 291.27 | 974.16 | 1.093901 | 3.06515 | 21.438 | — |
| `PEAR_lse_affine_pure_sg_300_s42` | `lse_affine_pure_sg` | 64 | 300 | 289.72 | 968.95 | 1.093126 | 3.06298 | 21.391 | — |
| `B3_pear_ste_300_s42` | `lse_ste_only` | 0 | 300 | 288.31 | 964.24 | 1.100841 | 3.08459 | 21.859 | — |
| `PEAR_q_affine_only_300_s42` | `q_affine_only` | 16,384 | 300 | 294.33 | 984.39 | 1.091374 | 3.05807 | 21.286 | — |
| `PEAR_lse_affine_pure_300_s42` | `lse_affine_pure` | 64 | 300 | 287.85 | 962.72 | 1.090625 | 3.05597 | 21.242 | — |
| `L5v2_lse_affine_300_s42` | `lse_affine` | 16,448 | 300 | 295.24 | 987.42 | 1.089493 | 3.05279 | 21.174 | — |
| `PEAR_lse_affine_pure_temp_300_s42` | `lse_affine_pure_temp` | 96 | 300 | 292.36 | 977.80 | 1.089140 | 3.05181 | 21.154 | — |
| `B3_std_953_s1001` | `std` | 0 | 953 | 907.24 | 952.98 | 0.992069 | 2.77981 | 16.116 | 0.991208 |
| `B3_std_953_s2002` | `std` | 0 | 953 | 924.17 | 970.76 | 0.995303 | 2.78887 | 16.263 | 0.994516 |
| `B3_std_953_s3003` | `std` | 0 | 953 | 905.89 | 951.57 | 0.997170 | 2.79410 | 16.348 | 0.996433 |
| `B3_pear_pure_953_s1001` | `lse_affine_pure` | 64 | 953 | 933.82 | 980.90 | 0.988219 | 2.76902 | 15.943 | 0.987406 |
| `B3_pear_pure_953_s2002` | `lse_affine_pure` | 64 | 953 | 921.96 | 968.44 | 0.990600 | 2.77569 | 16.050 | 0.989852 |
| `B3_pear_pure_953_s3003` | `lse_affine_pure` | 64 | 953 | 932.66 | 979.69 | 0.992760 | 2.78175 | 16.147 | 0.991863 |
| `B3_pear_pure_eqwall_s1001` | `lse_affine_pure` | 64 | 941 | 908.01 | 965.97 | 0.989038 | 2.77132 | 15.980 | 0.988205 |
| `B3_pear_pure_eqwall_s2002` | `lse_affine_pure` | 64 | 958 | 924.20 | 965.73 | 0.990345 | 2.77498 | 16.038 | 0.989457 |
| `B3_pear_pure_eqwall_s3003` | `lse_affine_pure` | 64 | 946 | 906.31 | 959.06 | 0.993525 | 2.78389 | 16.182 | 0.992687 |
| `B3_pear_pure_sg_953_s1001` | `lse_affine_pure_sg` | 64 | 953 | 932.35 | 979.36 | 0.990192 | 2.77455 | 16.031 | 0.989379 |
| `B3_pear_temp_953_s1001` | `lse_affine_pure_temp` | 96 | 953 | 922.23 | 968.73 | 0.987287 | 2.76641 | 15.901 | 0.986456 |
| `B3_pear_temp_eqwall_s1001` | `lse_affine_pure_temp` | 96 | 945 | 907.93 | 961.79 | 0.987710 | 2.76760 | 15.920 | 0.986975 |
| `B3_bilinear_logrms_953_s1001` | `bilinear_logrms` | 2,097,152 | 953 | 965.03 | 1013.69 | 0.983297 | 2.75523 | 15.725 | 0.982491 |
| `B3_pear_plus_bilinear_953_s1001` | `pear_plus_bilinear_logrms` | 2,097,216 | 953 | 973.98 | 1023.09 | 0.982674 | 2.75348 | 15.697 | 0.981859 |
| `B3_d16_std_500_s1001` | `std` | 0 | 500 | 946.13 | 1896.05 | 1.010084 | 2.83029 | 16.950 | 1.009339 |
| `B3_d16_pear_500_s1001` | `lse_affine_pure` | 128 | 500 | 948.91 | 1901.63 | 1.006322 | 2.81975 | 16.773 | 1.005525 |
| `B3_d16_std_500_s2002` | `std` | 0 | 500 | 942.39 | 1888.55 | 1.008168 | 2.82492 | 16.860 | 1.007398 |
| `B3_d16_pear_500_s2002` | `lse_affine_pure` | 128 | 500 | 945.83 | 1895.44 | 1.004211 | 2.81383 | 16.674 | 1.003502 |
| `B3_vanilla_muon_std_500_s1001` | `std` | 0 | 500 | 494.33 | 990.64 | 1.078206 | 3.02117 | 20.515 | 1.077620 |
| `B3_vanilla_muon_pear_500_s1001` | `lse_affine_pure` | 64 | 500 | 498.13 | 998.26 | 1.072207 | 3.00436 | 20.173 | 1.071488 |
| `B3_vanilla_adamw_std_500_s1001` | `std` | 0 | 500 | 487.69 | 977.34 | 1.208730 | 3.38690 | 29.574 | 1.207998 |
| `B3_vanilla_adamw_pear_500_s1001` | `lse_affine_pure` | 64 | 500 | 495.69 | 993.37 | 1.189313 | 3.33249 | 28.008 | 1.188765 |
| `B3_vanilla_adamw_std_500_s2002` | `std` | 0 | 500 | 490.91 | 983.80 | 1.200565 | 3.36402 | 28.905 | 1.199875 |
| `B3_vanilla_adamw_pear_500_s2002` | `lse_affine_pure` | 64 | 500 | 496.25 | 994.49 | 1.202952 | 3.37071 | 29.099 | 1.202315 |
| `B3_vanilla_adamw_std_500_s3003` | `std` | 0 | 500 | 492.74 | 987.45 | 1.197400 | 3.35515 | 28.650 | 1.196824 |
| `B3_vanilla_adamw_pear_500_s3003` | `lse_affine_pure` | 64 | 500 | 497.17 | 996.32 | 1.196936 | 3.35385 | 28.613 | 1.196458 |
| `B3_noqknorm_std_300_s42` | `std` | 0 | 300 | 274.59 | 918.36 | 1.104953 | 3.09612 | 22.112 | 1.104391 |
| `B3_noqknorm_pear_300_s42` | `lse_affine_pure` | 64 | 300 | 282.92 | 946.24 | 1.102782 | 3.09003 | 21.978 | 1.102253 |
