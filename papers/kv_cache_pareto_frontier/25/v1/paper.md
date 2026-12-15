# Coupled Full-Attention-to-Recurrent Drift and Readout-Aware Value-Axis Structure in Hybrid Reasoning Models

## 1. Introduction and Scope of Claims

Hybrid recurrent–attention decoders such as Qwen3.5-4B (24 Gated DeltaNet recurrent layers interleaved 3:1 with 8 partial-RoPE grouped-query full-attention layers at indices $\{3,7,11,15,19,23,27,31\}$) decouple per-token KV growth from fixed-size recurrent state storage ($49.50\text{ MiB/req}$ in FP32 inside our serving cache, including convolution states; $49.88\text{ MiB/req}$ in the standalone Probe B1 diagnostic harness). Recent post-hoc compression work on Qwen3.5-4B converts the 8 full-attention (FA) layers to cross-head low-rank latents [1–3] or compresses Gated DeltaNet (GDN) states via quantization [3, 4], while concurrent quantization studies analyze joint KV/recurrent PTQ error interaction [5] and BF16 recurrent rounding bias in reasoning [6]. Yet long-prompt reasoning traces expose a severe failure mode invisible to short-output non-thinking benchmarks: FA rank allocations that stay within $1\text{ pp}$ of BF16 on non-thinking LongBench collapse into unclosed thinking loops and $15\text{--}18\%$ F1 on the exact same prompts when thinking mode is enabled.

We investigate two structural mechanisms of coupled hybrid memory and explicitly separate **algebraic exactness**, **empirical predictive power**, and **falsified or bounded hypotheses**:

1. **Pillar 1 — Value-Axis Right-Homomorphism and Readout-Aware Geometry (Mechanistic Analysis):** Because the Gated DeltaNet transition acts strictly on the key axis, right-multiplying the state by any static value-axis encoder $E_h \in \mathbb{R}^{d_v \times r_h}$ satisfies an exact algebraic right-homomorphism under fixed driving inputs. Note that Pillar 1 is a standalone mechanistic analysis whose low-rank projection is not yet integrated into the evaluated full-rank INT6 `R=8` serving stack (where $M_h$ enters only via the `D_GDN_M_sum` DP arm, which differs from Frobenius DP by $-0.33\text{ pp}$ $[-6.84, +6.05]$). Choosing oblique coordinates via a head-wise **gated readout metric** $M_h = \mathbb{E}[g_t g_t^\top] \odot (W_{O,h} W_{O,h}^\top)$ cuts rank-64 FP32 teacher-forced replay KL by **$4.26\times$** vs. unweighted state SVD on frozen unseen GSM8K ($n=32$), with diagonal gate covariance (`readout_diag_ng`) accounting for the dominant share of the gain over unweighted readout SVD. Across all 768 physical GDN heads, decay-derived persistence correlates negatively with centered readout rank-99 in **24/24 layers** across windows $W \in \{256, 512, 1024, 2048\}$. We also establish two explicit boundaries: (i) a radial state-scaling control ($\epsilon=0.25$) yields $M_h$-drift $0.0625$ and trajectory KL $0.167$ because scaling perturbs subsequent delta-rule subtraction, confirming $M_h$ is a local readout surrogate rather than the full recurrent Jacobian; and (ii) tested static uniform-rank projections did not break the sub-8-MiB running-state fidelity floor (`7.79 MiB/req` hits $0.0591$ dev KL vs. $0.0066$ for full-rank INT6 `R=8` at `13.32 MiB/req` in B1 accounting) because fast-decay heads genuinely span $80\text{--}116$ dimensions.
2. **Pillar 2 — Continuous FA-to-GDN Error Accumulation, Early-Layer Sensitivity, and Empirically Cap-Invariant Drift DP:** A bounded dev mediation intervention ($n=8$) falsifies a universal one-shot step-64 state-poisoning narrative: transplanting all 24 corrupted step-64 GDN+convolution states from `unif512` into a clean BF16 FA model recovers ($81.25\%$ F1, $100\%$ closure vs. $75.0\%$ / $87.5\%$ clean), whereas continuous FA compression (prompt + decode) accumulates downstream GDN squared drift $4.33\times\text{--}20.33\times$ and collapses closure to $25.0\%$. Additive dynamic programming minimizing cumulative downstream GDN drift (`D_GDN_frob_sum` and `D_GDN_M_sum`) is empirically **cap-invariant** across `{cap768, cap1024}` and `{432, 360}` B/tok/L: even when `cap1024` is permitted, both objectives self-cap at $r_{\max}=768$ (`[768, 768, 768, 576, 448, 384, 256, 128]` and `[768, 768, 768, 384, 512, 384, 384, 128]` at $432\text{ B/tok/L}$), avoiding the L3-greediness of un-capped single-step KL DP (which allocates $r=1024$ to L3 and starves $\{L7, L11\}$).
3. **Frozen Unseen Confirmation & Local Zero-Shadow Serving:** Before opening any unseen split in `splits/m6_unseen_final/` (manifest SHA-256 `31a07ce8...`), we froze and hashed all code, bases, schedules, and 13 Holm–Bonferroni primary contrasts in `frozen_protocol.json` (SHA-256 `98cc1f36...`). On `paired_long_qa_m6_128` ($n=128$, natural thinking), GDN-drift DP achieves $42.99\%$ F1 ($M_h$-weighted $43.32\%$) vs. $44.95\%$ Full ($-1.95\text{ pp}$ $[-8.59, +4.69]$), beating uniform-512 by $+24.51\text{ pp}$ and Paper #22's published 432-B allocation by $+28.31\text{ pp}$ (both $p_{\text{Holm}}=0.0026$), with paired differences near zero on `gsm8k_m6_256` ($+0.39\text{ pp}$ $[-2.34, +3.12]$) and `longbench_e_m6_160` ($+1.62\text{ pp}$ $[-0.09, +3.40]$). In our local fixed-capacity serving harness, zero-shadow 32-step steady-state CUDA-graph decode reaches $2,659\text{--}3,081\text{ tok/s}$ at `16K B=256` (`shadow_bytes = 0`, reported alongside prefill+pack wall time).

---

## 2. Pillar 1: Value-Axis Right-Homomorphism and Readout Geometry

### 2.1 Exact Right-Homomorphism and Gated Readout Metric

For a Gated DeltaNet head $h$ with key-by-value state $S_t \in \mathbb{R}^{d_k \times d_v}$, scalar decay $\alpha_t = \exp(g_{\text{decay},t}) \in (0,1)$, write gate $\beta_t \in (0,1)$, and key-axis transition $A_t = \alpha_t (I - \beta_t k_t k_t^\top)$, the gated delta-rule recurrence is

$$
S_t = \alpha_t S_{t-1} + \beta_t k_t \bigl(v_t - \alpha_t S_{t-1}^\top k_t\bigr)^\top = A_t S_{t-1} + \beta_t k_t v_t^\top.
$$

Because $A_t$ acts strictly on the left (key) axis, right-multiplying by any fixed value-axis encoder $E_h \in \mathbb{R}^{d_v \times r_h}$ yields an **exact right-homomorphism under fixed driving inputs** $(q_t, k_t, v_t, \alpha_t, \beta_t)$:

$$
\tilde{S}_t = S_t E_h = A_t \tilde{S}_{t-1} + \beta_t k_t (v_t^\top E_h), \qquad \hat{y}_t = (\tilde{S}_t^\top \tilde{q}_t)^\top D_h.
$$

This identity holds algebraically for *any* static $E_h$. In our full-rank implementation check (`full_rank_sanity`, $r=128$ FP32), `readout_wo_gate_r128_fp32` (`fp32_kernel_input = True`) yielded KL $0.0002289$ against `batched_id_ref`, **failing** its pre-set exclusive tolerance of $0.0001$ (`passed = false`; by contrast, `identity_batched_bf16` has KL $0.0$ against `batched_id_ref` and $0.0002288$ against the single-item `b1_ref`). Thus exact numerical implementation equivalence was not established by that check; the $2.3\times 10^{-4}$ discrepancy reflects the FP32 vs. BF16 kernel-input precision path and is $235\times$ smaller than the rank-64 KL improvements below. In all reduced-rank teacher-forced replays below, all 24 GDN layers are projected simultaneously while teacher-forcing the BF16 reference's generated tokens; downstream layers recompute $(q_t, k_t, v_t, \alpha_t, \beta_t)$ from perturbed hidden states, so measured KL includes multi-layer nonlinear feedback.

Holding query $\tilde{q}_t = \frac{q_t}{\|q_t\|_2 + 10^{-6}} d_k^{-1/2}$ (`use_qk_l2norm_in_kernel`) and output gate $g_t = w_{\text{norm}} \odot \operatorname{SiLU}(z_t)$ fixed, let $r_t = S_t^\top \tilde{q}_t$ and let $\hat{r}_t = r_t / \operatorname{RMS}(r_t)$ denote the RMS-normalized readout ($\operatorname{RMS}(r_t) = \sqrt{\frac{1}{d_v}\|r_t\|_2^2}$, with zero-norm entries left unscaled). A readout perturbation $\delta r_t = \delta S_t^\top \tilde{q}_t$ induces local layer-output perturbation $\delta o_t = W_{O,h}^\top \operatorname{diag}(g_t) J_{\mathrm{RMS}}(r_t) \delta r_t$, where $J_{\mathrm{RMS}}(r_t) = \operatorname{RMS}(r_t)^{-1}(I - \frac{1}{d_v}\hat{r}_t\hat{r}_t^\top)$ and $W_{O,h} \in \mathbb{R}^{d_v \times d_{\text{model}}}$ is the head-$h$ slice of `out_proj.weight` transposed. Forming $G_h$ from $\hat{r}_t$ incorporates the per-token $1/\operatorname{RMS}(r_t)$ scaling of $J_{\mathrm{RMS}}$ while omitting its tangent-projection term $(I - \frac{1}{d_v}\hat{r}_t\hat{r}_t^\top)$, query geometry, and cross-head coupling, yielding the head-wise positive-semidefinite **gated readout metric** (`experiments/p1_probe_b1_homomorphic_gdn.py` in `code_bundle.tar.gz`):

$$
G_h = \frac{1}{T_{\text{dec}}}\sum_{t=1}^{T_{\text{dec}}} \hat{r}_{h,t}\hat{r}_{h,t}^\top, \qquad
\Sigma_{g,h} = \frac{1}{T_{\text{dec}}}\sum_{t=1}^{T_{\text{dec}}} g_{h,t} g_{h,t}^\top, \qquad
M_h = \Sigma_{g,h} \odot (W_{O,h} W_{O,h}^\top) \in \mathbb{R}^{d_v \times d_v},
$$

where `readout_diag_ng` sets $M_h = \operatorname{diag}(\Sigma_{g,h})$ and `readout_I` sets $M_h = I$. To construct biorthogonal oblique coordinates $(E_h, D_h)$ in FP64, we symmetrize and apply relative diagonal ridge $\lambda = 10^{-3}$:

$$
\widetilde{M}_h = \tfrac{1}{2}(M_h + M_h^\top) + \lambda\,\overline{\operatorname{diag}(M_h)}\,I, \qquad
\widetilde{M}_h^{1/2} G_h \widetilde{M}_h^{1/2} = V_h \Lambda_h V_h^\top \quad (\lambda_1 \ge \dots \ge \lambda_{d_v}),
$$

and set $E_h = \widetilde{M}_h^{1/2} V_h[:, :r_h] \in \mathbb{R}^{d_v \times r_h}$ and $D_h = (\widetilde{M}_h^{-1/2} V_h[:, :r_h])^\top \in \mathbb{R}^{r_h \times d_v}$, which satisfy $D_h E_h = I_{r_h}$ exactly in FP64 (verified to $< 10^{-6}$ in FP32) and minimize $\mathbb{E}[\|(I - E_h D_h)^\top \hat{r}_t\|_{\widetilde{M}_h}^2]$.

### 2.2 Factorial Decomposition: Exposed Dev and Frozen Unseen GSM8K Confirmation

Table 1 reports the $r=64$ FP32 factorial on exposed-dev GSM8K (`exposed_dev_gsm8k` slice `[32, 48)`: $n=8$ fit items `fit_indices=[32..39]` / $n=8$ held-out dev items `[40..47]`, `b1_homomorphic_gdn`, pooling all 7,732 held-out tokens) and the preregistered confirmation on the first $n=32$ unseen items of `gsm8k_m6_256` (`p1_unseen_replay`, equal-weight mean across items; 95% CIs bootstrap over the $n=32$ items) using **strictly dev-frozen bases** (`decode_tokens=128`, stopping at first `</think>`, EOS, or cap).

| Projection arm ($r=64$, FP32) | Dev GSM8K KL | Unseen GSM8K KL ($n=32$) | Unseen Top-1 | $\Delta\text{KL}$ (`readout_wo_gate` $-$ arm) [95% CI] |
|---|---:|---:|---:|---:|
| `state_I` (unweighted state SVD) | 0.20215 | 0.22938 | 89.50% | **$-0.17553$ $[-0.19311, -0.15971]$** ($4.26\times$ lower) |
| `readout_I` (unweighted readout SVD) | 0.17236 | 0.13789 | 92.60% | **$-0.08404$ $[-0.10421, -0.06842]$** ($2.56\times$ lower) |
| `readout_diag_ng` (gate diag cov.) | 0.06118 | 0.05548 | 95.43% | $-0.00163$ $[-0.00491, +0.00093]$ |
| **`readout_wo_gate` (full $M_h$)** | **0.05390** | **0.05385** | **95.48%** | reference |

On unseen GSM8K, `readout_wo_gate` cuts KL **$4.26\times$** vs. `state_I` ($+5.98\text{ pp}$ top-1, 95% CI $[+5.30, +6.67]$) and **$2.56\times$** vs. `readout_I` ($+2.88\text{ pp}$ top-1, $[+2.12, +3.66]$). Switching from state Gram to readout Gram cuts unseen KL by $39.9\%$, and adding diagonal gate-covariance weighting (`readout_diag_ng`) cuts the remaining KL by $59.8\%$. Moving from $\operatorname{diag}(\Sigma_g)$ (`readout_diag_ng`) to $\Sigma_g \odot (W_O W_O^\top)$ (`readout_wo_gate`) alters both diagonal output-weight scaling and off-diagonal terms, with no resolved unseen advantage on $n=32$ ($-0.00163$, 95% CI $[-0.00491, +0.00093]$); isolating off-diagonal $W_O$ coupling from diagonal $W_O$ scaling would require an intermediate diagonal-of-full-metric control.

### 2.3 Directional Sensitivity, Radial Falsification, and Centered Horizon–Rank Audit

- **Directional sensitivity beyond Frobenius norm (`cross_domain_duality`):** Perturbing the 192 longest-horizon (Q4) GDN heads on LongBench prose ($n=4$ items) at exact matched raw Frobenius drift ($\epsilon=0.05$, $\text{Frob}^2=0.00250$, max error $<7\times 10^{-10}$) yields a $5.14\times$ KL separation between `active_top16` ($0.16154$ KL, $M_h$-drift $0.01470$) and `nullspace_bottom16` ($0.03143$ KL, $M_h$-drift $0.00656$), with `isotropic_random` highest ($0.27516$ KL, $M_h$-drift $0.04645$). All three arms rank monotonically by $M_h$-weighted drift while raw Frobenius norm is blind.
- **Radial RMSNorm boundary (`rank_and_metric_audit`):** Scaling the same 192 Q4 FP32 states radially by $(1+\epsilon)$ ($\epsilon=0.25$) at prompt end yields exact $M_h$-weighted drift $0.06250$ and held-out 64-token trajectory KL $0.16728$ (per-document values $0.02015, 0.12195, 0.12850, 0.39853$). Although RMSNorm cancels radial scaling on a single static readout, scaling $S_t$ modifies subsequent delta-rule subtraction $v_t - \alpha_t S_{t-1}^\top k_t$; thus $M_h$ is strictly a local readout surrogate rather than the full recurrent Jacobian.
- **Centered & window-length horizon–rank audit (`cross_domain_duality`, `rank_and_metric_audit`):** Across all 768 GDN heads (24 layers $\times$ 32 heads), the decay-derived horizon proxy $1/(1-\mathbb{E}\alpha)$ correlates negatively with uncentered readout rank-99 on both GSM8K ($\rho=-0.698$) and LongBench prose ($\rho=-0.722$; cross-domain head-by-head Pearson $0.9315$). To rule out finite-window mean dominance, Table 2 audits nested prose windows $W \in \{256, 512, 1024, 2048\}$ with uncentered and centered spectra and layer-clustered 2,000-draw bootstrap CIs. Mean energy fraction rises monotonically across horizon quartiles (Q1 $0.481 \to$ Q4 $0.883$ at $W=2048$), yet the negative correlation persists in **24/24 layers** even after centering (`centered_r99_M`: global $-0.662$ $[-0.721, -0.593]$, within-layer median $-0.681$ $[-0.740, -0.565]$).
- **Running-state floor & exploratory resting checkpoints:** Static uniform-rank running-state projections did not meet sub-8-MiB fidelity targets in `b1_homomorphic_gdn` (`readout_wo_gate_r64_int6_sr_r8`: `7.79 MiB/req` hits $0.05913$ dev KL vs. $0.00662$ for full-rank `midtread_int6_sr_r8` at `13.32 MiB/req`, plus shared encoder+decoder matrices amortized across batch) because fast-decay Q1 heads genuinely span $80\text{--}116$ dimensions. For resting prompt checkpoints, exploratory DASC-style slow-head retention (25% of heads) [7] combined with INT8 quantization and homomorphic $M_h$-rank truncation (`dasc_x_homomorphic_rank_keep_25pct_tau990`) reaches $1.20\text{ MiB}$ packed INT8+scales ($0.4535$ KL) vs. $3.05\text{ MiB}$ ($0.4687$ KL) for head-dropping+INT8 alone (`dasc_only_keep_25pct`; exposed dev only, excluding restoration overhead).

| Window $W$ (total tokens) | `uncentered_r99` global [95% CI] | `centered_r99` global [95% CI] | `centered_r99_M` global [95% CI] | `centered_r99_M` within-layer med. | Neg. layers |
|---:|---:|---:|---:|---:|---:|
| 256 (2,048) | $-0.704$ $[-0.755, -0.657]$ | $-0.644$ $[-0.704, -0.586]$ | $-0.755$ $[-0.801, -0.700]$ | $-0.764$ | 24/24 |
| 512 (4,096) | $-0.695$ $[-0.746, -0.649]$ | $-0.608$ $[-0.673, -0.549]$ | $-0.715$ $[-0.767, -0.653]$ | $-0.716$ | 24/24 |
| 1024 (8,192) | $-0.693$ $[-0.744, -0.646]$ | $-0.580$ $[-0.646, -0.519]$ | $-0.684$ $[-0.740, -0.619]$ | $-0.689$ | 24/24 |
| 2048 (16,384) | $-0.693$ $[-0.745, -0.646]$ | $-0.559$ $[-0.628, -0.498]$ | $-0.662$ $[-0.721, -0.593]$ | $-0.681$ | 24/24 |

![Figure 1: Pillar 1 readout-aware replay KL at rank 64 FP32 on exposed dev and frozen unseen GSM8K (a), and 95% layer-clustered bootstrap CIs for the negative log-horizon vs. readout rank-99 correlation across windows 256 to 2048 tokens (b).](supplement/figs/fig1_readout_duality.png)

---

## 3. Pillar 2: Continuous FA-to-GDN Drift, Mediation Controls, and Cap-Invariant DP

### 3.1 Controlled Mediation: Impulse Persistence vs. Step-64 State Transplant

A synthetic interleaved Softmax+GDN model organism (`model_organism`, 6/6 preregistered checks passed) confirms that under coherent forcing, slow-decay states ($\alpha=0.98$) amplify early FA perturbations $23.5\text{--}24.9\times$ from step 1 to step 128 vs. $1.00\times$ at $\alpha=0$, and reproduce the negative horizon–rank correlation ($\rho=-0.9999$ coherent vs. $+0.0462$ pure white noise). To test causal mediation directly in live Qwen3.5-4B (`mediation_controls`, exact FP32 GDN), we ran two controlled interventions:

1. **16-step FA impulse vs. continuous compression ($n=4$, $r=512$, $T=16 \to 128$):** Compressing FA layer 3 for only the first 16 thinking tokens and then restoring exact BF16 KV leaves $75.0\%$ (`abs_frob_num`: $0.512 \to 0.384$) and $85.3\%$ (`abs_M_num`: $0.0390 \to 0.0333$) of squared downstream GDN drift persisting 112 tokens later (slow decay). By contrast, leaving FA compression active continuously accumulates absolute squared drift from step 16 to step 128 by **$4.33\times\text{--}12.57\times$** (`abs_frob_num`) and **$7.14\times\text{--}20.33\times$** (`abs_M_num`) across FA layers $\{3,7,11,23\}$.
2. **Step-64 GDN+convolution state transplant ($n=8$ F1-failing items, FP32 GDN):** Transplanting all 24 corrupted GDN recurrent+convolution states from `unif512` at step 64 into a clean BF16 FA model (`hybrid_bf16fa_corruptgdn`) achieves **$81.25\%$ F1 and $100\%$ closure** (not lower than `bf16_clean` at $75.0\%$ F1, $87.5\%$ closure on $n=8$). Conversely, transplanting clean GDN states into `unif512` FA (`hybrid_unif512fa_cleangdn`) remains collapsed at **$25.0\%$ F1 and $25.0\%$ closure** (identical to `matched_unif512_control` at $25.0\%$ / $25.0\%$).

**Mechanistic conclusion (bounded scope):** Within this $n=8$ exposed-dev intervention at step 64 on `unif512`, one-shot GDN state corruption is recoverable when FA KV is exact, whereas compressed FA KV (prompt + decode) is associated with persistent downstream drift and closure collapse. This small-sample, single-timing control supports recoverability under that specific intervention rather than proving causal mediation of general quality loss by the measured drift; we use downstream GDN state drift as an empirical allocation surrogate rather than a proven causal mediator.

### 3.2 Operational Single-Layer Perturbation Protocol, DP Objective, and L31 Boundary

To profile per-layer sensitivity (`experiments/p1_probe_a1_state_drift_dp.py`, `experiments/u_s3_dev_repairs.py` in `code_bundle.tar.gz`), we run $n=8$ matched exposed-dev LongBench items (`matched8_weighted_profile`, `frobenius_verified = true`, canonical `schedule_sha256 = f43d4d4f...`) under a $T=128$-token greedy BF16 thinking prefix with `</think>` and EOS suppressed. For each FA layer $\ell \in \mathcal{L}_{\text{FA}} = \{3,7,11,15,19,23,27,31\}$ and candidate rank $r \in \mathcal{R} = \{128, 256, 384, 448, 512, 576, 640, 768, 1024\}$, we teacher-force the clean BF16 run's exact 128 thinking tokens while applying folded partial-RoPE MLA exclusively at layer $\ell$ (keeping all other 7 FA layers in BF16 and all 24 GDN layers in FP32) and compare the resulting end-of-prefix GDN states $S_{\ell'}^{\text{pert}}$ against the clean BF16+FP32 run $S_{\ell'}^{\text{clean}}$ across all downstream GDN layers $\ell' > \ell$:

$$
\mathcal{D}_{\text{GDN,frob}}(\ell, r) = \sum_{\ell' > \ell} \frac{\|S_{\ell'}^{\text{pert}} - S_{\ell'}^{\text{clean}}\|_F^2}{\|S_{\ell'}^{\text{clean}}\|_F^2 + 10^{-12}}, \qquad
\mathcal{D}_{\text{GDN}, M}(\ell, r) = \sum_{\ell' > \ell} \frac{\sum_{h=1}^{32}\mathcal{E}_{M_{\ell',h}}(S_{\ell',h}^{\text{pert}} - S_{\ell',h}^{\text{clean}})}{\sum_{h=1}^{32}\mathcal{E}_{M_{\ell',h}}(S_{\ell',h}^{\text{clean}}) + 10^{-12}},
$$

where $\mathcal{E}_{M}(X) = \operatorname{tr}(X M X^\top)$ (computed as the item-mean of per-item ratios over the 8 dev items; `abs_num` variants sum the unnormalized numerators). Under our folded INT4 group-64 latent + 4-bit RoPE layout (`src/triton_folded_mla.py` in `code_bundle.tar.gz`), nominal middle-token storage per FA layer is $B(\bar r) = 0.5625\,\bar r + 144$ bytes/token/layer (giving $432\text{ B/tok/L}$ at $\bar r = 512$, $R_{\text{tot}} = 4096$, and $360\text{ B/tok/L}$ at $\bar r = 384$, $R_{\text{tot}} = 3072$). Given cost table $c_\ell(r)$ and rank cap $r_{\max} \in \{768, 1024\}$, exact additive dynamic programming minimizes $\sum_{\ell \in \mathcal{L}_{\text{FA}}} c_\ell(r_\ell)$ subject to $r_\ell \in \mathcal{R} \cap [128, r_{\max}]$ and $\sum_{\ell \in \mathcal{L}_{\text{FA}}} r_\ell = R_{\text{tot}}$.

**Structural boundary (direct-logit blind spot & L31 sensitivity):** Because downstream GDN drift ignores every FA layer's direct residual path to the output logits and layers $\{3,7,11,15,19,23,27,31\}$ precede $\{21,18,15,12,9,6,3,0\}$ downstream GDN layers respectively, additive downstream drift naturally weights earlier FA layers more heavily and has **$c_{31}(r) \equiv 0$** (forcing $r_{31} = 128$, which is shared by all high-performing schedules and untested in isolation). Independent evidence from objectives that *do* see L31's direct path to the logits confirms L31 has the smallest marginal sensitivity of any FA layer (`D_prompt_kl` L31: $0.02298$ at $r=128 \to 0.00366$ at $r=512$ vs. L3 $0.2953 \to 0.1115$; `D_think_kl` L31: $0.00085 \to 0.00025$ vs. L7 $0.02106 \to 0.00125$). Conversely, self-capping arises because `D_prompt_kl` has a steep L3 drop from $768 \to 1024$ ($0.07812 \to 0.00608$, $\Delta = 0.07204$), whereas `D_GDN_frob_sum` L3 saturates ($0.01209 \to 0.00797$, $\Delta = 0.00413$). We also include a naive linear-depth heuristic (`mla_ctrl_linear_depth`, allocating ranks monotonically by downstream GDN count: `[768, 768, 576, 512, 512, 448, 384, 128]` at 432 B) and `dp_fa_drift` as direct controls in Section 4.

| Allocator objective | Nominal budget | `cap768` ranks `[L3, L7, L11, L15, L19, L23, L27, L31]` | `cap1024 == cap768`? |
|---|---:|---|---:|
| `D_GDN_frob_sum` (primary) | 432 B | `[768, 768, 768, 576, 448, 384, 256, 128]` | **Yes (self-capped)** |
| `D_GDN_M_sum` ($M_h$-weighted) | 432 B | `[768, 768, 768, 384, 512, 384, 384, 128]` | **Yes (self-capped)** |
| `dp_fa_drift` (FA-output drift) | 432 B | `[768, 768, 768, 384, 576, 448, 256, 128]` | No (`cap1024`: L3=1024) |
| `mla_ctrl_linear_depth` (heuristic) | 432 B | `[768, 768, 576, 512, 512, 448, 384, 128]` | Fixed rule |
| `dp_logit_prompt` (Prompt-KL) | 432 B | `[640, 640, 576, 576, 640, 384, 384, 256]` | No (`cap1024`: L3=1024) |
| `dp_logit_think` (Thinking-KL) | 432 B | `[384, 640, 576, 576, 512, 768, 384, 256]` | No (`cap1024`: L23=1024) |
| Paper #22 published 432-B [2] | 432 B | `[1024, 448, 448, 384, 576, 384, 384, 448]` | Un-capped (L3=1024) |
| `D_GDN_frob_sum` | 360 B | `[512, 576, 576, 384, 384, 256, 256, 128]` | **Yes (self-capped)** |
| `D_GDN_M_sum` | 360 B | `[512, 640, 640, 384, 256, 256, 256, 128]` | **Yes (self-capped)** |
| `dp_logit_prompt` | 360 B | `[640, 576, 448, 256, 384, 256, 256, 256]` | No (`cap1024`: L3=1024) |

An empirical structural property emerges on this profile: **only `D_GDN_frob_sum` and `D_GDN_M_sum` are cap-invariant across `{cap768, cap1024}` and `{432, 360}` B/tok/L** (as are their unnormalized `abs_num` variants). Single-step prompt-KL DP and FA-output-drift DP exhibit **L3-greediness** under `cap1024`, allocating $r=1024$ (25% of the total rank budget) to L3 alone and starving $\{L7, L11\}$ below $576$, whereas cumulative downstream GDN drift saturates at $r=768$ automatically.

![Figure 2: Impulse persistence vs. continuous FA-compression drift at layer 3 with step-64 transplant recovery inset (a), and unseen paired long-QA natural-thinking F1 and closure rates across 15 arms showing the early-layer L3/L7/L11 rank–quality association across full schedules (b).](supplement/figs/fig2_mediation_and_cliff.png)

---

## 4. Frozen Unseen Confirmatory Evaluation (`splits/m6_unseen_final/`)

Before opening any unseen split, we froze `results/m6_confirmatory/frozen_protocol.json` (SHA-256 `98cc1f36...`; split manifest `31a07ce8...`, zero full-context hash overlap with all 29,127 prior exposed items; exact constituent-article non-overlap across reassembled multi-document contexts is not separately audited). All compressed MLA arms share the pinned `mixed_cot_cal.pt` basis (SHA-256 `fce692b8...`), `rope_bits=4`, `sink=4`, `recent=64`, and **mid-tread deferred-flush INT6 $R=8$** GDN (`src/cuda_fwht2d_gdn.py` in `code_bundle.tar.gz`, `rotate=False`, `grid='midtread'`, `rank=8`, `stochastic_round=True`, `shadow_bytes = 0`). Operational GDN codec details: prefill runs in FP32 and quantizes once at prompt end; thereafter each of the 24 GDN layers maintains (i) a bit-packed 6-bit state bulk (`low4_packed` + `hi2_packed` storing unsigned codes $\{0,\dots,62\}$ representing signed mid-tread levels $\{-31,\dots,31\}$) with per-column FP16 scale $\text{scale}_{h,v} = \max_k |S_{h,k,v}| / 31.0$ (recomputed at each flush) and scalar FP32 decay accumulator `decay` $[B,32]$, plus (ii) an 8-step low-rank BF16 update ring (`ring_k` $[B,16,8,128]$ shared across key heads, `ring_u` $[B,32,8,128]$, `ring_pos` INT32 $[B,32]$). At each decode step, existing `ring_u` slots and `decay` are multiplied by $\alpha_t$, and the new write $u_t = \beta_t(v_t - \alpha_t \hat{S}_{t-1}^\top k_t)$ reads the dequantized bulk plus ring before appending $(k_t, u_t)$. Every 8 decode steps, the ring is flushed into the bulk using stateless `hash32` stochastic rounding ($\text{code} = \operatorname{clamp}(\lfloor s/\text{scale} + u \rfloor, -31, 31) + 31$, $u \in [0, 1)$ seeded by `index ^ hash32(flush_step ^ (layer_seed * 0x9e3779b9))`). Exact byte accounting at $B=1$: $9.00\text{ MiB}$ bulk + $0.19\text{ MiB}$ scales + $0.75\text{ MiB}$ `ring_k` + $1.50\text{ MiB}$ `ring_u` + $1.50\text{ MiB}$ conv states + $0.006\text{ MiB}$ metadata = **$12.94\text{ MiB/req}$** resident cache (vs. **$49.50\text{ MiB/req}$** serving FP32 = $48.00\text{ MiB}$ bulk + $1.50\text{ MiB}$ conv; Probe B1 adds a $0.375\text{ MiB}$ pre-allocated output buffer, giving $13.32\text{ MiB/req}$ vs. $49.88\text{ MiB/req}$). The non-low-rank comparator `fwht_lloyd_2b_int6r8` (labeled `k2v2_int6r8` in our serving harness; ~575 B/tok/L effective FA allocation at 16K B=128, not iso-byte with 432 B) uses our local signed Hadamard + group-128 2-bit Lloyd–Max quantizer (`Qwen35SparseFWHT2DCache`, distinct from affine KIVI). Primary inference uses task-stratified paired bootstrap 95% CIs (5,000 resamples, seed 0) and two-sided paired sign-flip $p$-values (minimum achievable $p = 0.0002$ at 5,000 permutations) with Holm–Bonferroni correction across all **13 prespecified primary contrasts** ($\alpha=0.05$). Note that `longbench_e_m6_160` runs in `non_thinking` mode. All 13 primary contrasts and all 8 secondary 360-B contrasts are complete (`43/59` frozen cells complete; the `16` remaining cells are non-primary diagnostic `non_thinking`/`forced_exit` rows for secondary arms).

### 4.1 Primary Benchmarks: `paired_long_qa_m6_128`, `gsm8k_m6_256`, and `longbench_e_m6_160`

Table 3 summarizes all completed frozen unseen arms. On `paired_long_qa_m6_128` ($n=128$, 64 HotpotQA + 64 2WikiMQA, cap 2048), the natural-thinking scorer extracts answers only after `</think>` and assigns an empty string (F1 $= 0$) when `</think>` is absent; accordingly, we report unconditional natural-thinking F1 alongside natural closure counts, exact loop counts, paired `non_thinking` F1, and `forced_exit` (step 1920) F1 on the exact same 128 prompts.

| Arm (432 B/tok/L unless noted) | `paired_long_qa` Nat. F1 | Closed / Loop | `paired_long_qa` Non-Think | `paired_long_qa` Forced-Exit | `gsm8k_m6_256` Strict (Flex) | `longbench_e_m6_160` Macro |
|---|---:|---:|---:|---:|---:|---:|
| `bf16_fa_fp32gdn` (Full) | 44.95% | 63 / 4 | 62.80% | 68.90% | 89.84% (91.02%) | 75.06% |
| `bf16_fa_int6r8` (GDN-only) | 45.34% | 63 / 4 | — | — | 89.45% (90.62%) | 75.06% |
| **`mla_dp_gdn_M_432_int6r8`** | **43.32%** | 61 / 8 | **63.84%** | — | 89.84% (91.41%) | **76.76%** |
| **`mla_dp_gdn_frob_432_int6r8` (primary)** | **42.99%** | 59 / 5 | 63.58% | **66.75%** | **90.23%** (91.02%) | 76.68% |
| `mla_dp_fa_drift_432_int6r8` (`cap768`) | 42.62% | 60 / 5 | — | — | — | — |
| `mla_ctrl_linear_depth_432_int6r8` | 40.87% | 56 / 6 | — | — | — | — |
| `mla_dp_prompt_kl_cap768_432_int6r8` | 39.15% | 54 / 6 | — | — | 90.23% (90.62%) | 76.38% |
| `mla_dp_think_kl_cap768_432_int6r8` | 35.96% | 50 / 7 | — | — | — | — |
| `fwht_lloyd_2b_int6r8` (2-bit Hadamard–Lloyd) | 25.04% | 33 / 10 | — | — | 85.16% (88.28%) | 76.23% |
| `mla_unif512_rope4_int6r8` | 18.49% | 27 / 14 | 63.35% | 49.49% | 91.41% (91.41%) | 75.34% |
| `mla_p22_432_rope4_int6r8` (Paper #22) | 14.69% | 20 / 27 | 63.62% | 47.06% | — | — |
| **`mla_dp_gdn_frob_360_int6r8` (360 B)** | **25.23%** | 34 / 24 | 63.43% | 54.54% | — | — |
| **`mla_dp_gdn_M_360_int6r8` (360 B)** | **23.57%** | 33 / 24 | — | **55.24%** | — | — |
| `mla_dp_prompt_kl_cap768_360_int6r8` (360 B) | 12.11% | 16 / 26 | — | 40.71% | — | — |
| `mla_unif384_360_int6r8` (360 B) | 0.00% | 0 / 68 | — | 28.11% | — | — |

### 4.2 Holm-Adjusted Primary Contrasts and Secondary 360-B Contrasts

All 13 prespecified primary contrasts (`mla_dp_gdn_frob_432_int6r8` minus baseline) are complete (`primary_family_complete = true`):

- **Holm–Bonferroni significant wins ($p_{\text{Holm}} = 0.0026$, `reject = true`):**
  - `paired_long_qa_m6_128` vs. `mla_unif512_rope4_int6r8`: **$+24.51\text{ pp}$ $[+16.58, +32.55]$** ($p=0.0002$).
  - `paired_long_qa_m6_128` vs. `mla_p22_432_rope4_int6r8` (Paper #22): **$+28.31\text{ pp}$ $[+20.27, +36.32]$** ($p=0.0002$).
- **Remaining primary contrasts (all non-significant, $p_{\text{Holm}} \ge 0.754$; descriptive paired CIs, not formal equivalence proofs):**
  - `paired_long_qa_m6_128`: vs. `bf16_fa_fp32gdn` $-1.95\text{ pp}$ $[-8.59, +4.69]$ ($p=0.654$); vs. `mla_dp_gdn_M_432` $-0.33\text{ pp}$ $[-6.84, +6.05]$ ($p=0.958$); vs. `mla_dp_prompt_kl_cap768_432` $+3.84\text{ pp}$ $[-3.78, +11.26]$ ($p=0.370$).
  - `gsm8k_m6_256` (strict): vs. `bf16_fa_fp32gdn` $+0.39\text{ pp}$ $[-2.34, +3.12]$ ($p=1.000$); vs. `mla_dp_gdn_M_432` $+0.39\text{ pp}$ $[-3.12, +3.91]$; vs. `mla_dp_prompt_kl_cap768_432` $+0.00\text{ pp}$ $[-2.73, +2.73]$; vs. `mla_unif512` $-1.17\text{ pp}$ $[-4.69, +1.95]$.
  - `longbench_e_m6_160`: vs. `bf16_fa_fp32gdn` $+1.62\text{ pp}$ $[-0.09, +3.40]$ ($p=0.0686$); vs. `mla_unif512` $+1.34\text{ pp}$ $[+0.00, +3.08]$; vs. `mla_dp_prompt_kl_cap768_432` $+0.29\text{ pp}$ $[-0.23, +1.06]$; vs. `mla_dp_gdn_M_432` $-0.09\text{ pp}$ $[-0.26, +0.00]$.
- **Secondary exploratory 360-B contrasts on `paired_long_qa_m6_128` (nominal unadjusted 95% CIs, all strictly positive):**
  - *Natural thinking:* `dp_gdn_frob_360` beats `unif384_360` by **$+25.23\text{ pp}$ $[+17.97, +32.89]$** and `dp_prompt_kl_cap768_360` by **$+13.12\text{ pp}$ $[+7.03, +20.16]$**; `dp_gdn_M_360` beats `unif384_360` by **$+23.57\text{ pp}$ $[+16.41, +31.25]$** and `dp_prompt_kl_cap768_360` by **$+11.46\text{ pp}$ $[+4.43, +18.75]$**.
  - *Forced exit:* `dp_gdn_M_360` ($55.24\%$) beats `unif384_360` ($28.11\%$) by **$+27.13\text{ pp}$ $[+19.14, +35.27]$** and `dp_prompt_kl_cap768_360` ($40.71\%$) by **$+14.53\text{ pp}$ $[+6.49, +22.57]$**; `dp_gdn_frob_360` ($54.54\%$) beats `unif384_360` by **$+26.43\text{ pp}$ $[+18.41, +34.54]$** and `dp_prompt_kl_cap768_360` by **$+13.83\text{ pp}$ $[+5.75, +21.72]$**.

**Four key takeaways from the diagnostic arms** (using short names `Full`, `GDN-DP-432`, `GDN-M-DP-432`, `FA-DP-432`, `LinearDepth-432`, `PromptKL-432`, `ThinkKL-432`, `Unif-512`, `P22-432`, `GDN-DP-360`, and `GDN-M-DP-360` for the exact table IDs above):
1. **Non-thinking hides reasoning collapse:** On the *exact same* 128 unseen prompts, `P22-432` ($63.62\%$) and `Unif-512` ($63.35\%$) are within $1\text{ pp}$ of `Full` ($62.80\%$) in non-thinking mode, yet drop by $45\text{--}49\text{ pp}$ in natural thinking mode.
2. **Observed early-layer `{L7, L11}` schedule association:** Across the tested 8-layer schedules, natural F1 tracks $\min(r_7, r_{11})$ closely: `[768,768,768]` (`GDN-M-DP-432` $43.32\%$, `GDN-DP-432` $42.99\%$, `FA-DP-432` $42.62\%$), `[768,768,576]` (`LinearDepth-432`, $40.87\%$), `[640,640,576]` (`PromptKL-432`, $39.15\%$), and `[384,640,576]` (`ThinkKL-432`, $35.96\%$ — showing $r_3=384$ alone does not trigger total collapse) versus `[512,512,512]` (`Unif-512`, $18.49\%$) and `[1024,448,448]` (`P22-432`, $14.69\%$). Because later-layer ranks covary across full schedules and no isolated single-layer ablation was run, we treat this as a full-schedule observation rather than an isolated threshold proof.
3. **Several non-uniform 432-B schedules perform comparably:** Because `FA-DP-432` ($42.62\%$; post-hoc paired diff vs. `GDN-DP-432`: $+0.38\text{ pp}$ $[-6.54, +6.98]$) and `LinearDepth-432` ($40.87\%$; post-hoc paired diff: $+2.12\text{ pp}$ $[-4.88, +9.45]$) are not statistically distinguishable from `GDN-DP-432` ($42.99\%$), these contrasts support several effective non-uniform 432-B schedules rather than establishing GDN-drift exclusivity or isolating early-layer rank as the sole driver (since later-layer ranks also differ). Empirical cap-invariance (`cap1024 == cap768`) is a dev-profile property whose standalone quality consequence is untested against `cap1024` `fa_drift`; similarly, `D_FA_drift` at 360 B yields `[512, 640, 512, 384, 384, 256, 256, 128]` (untested on M6), whereas `D_GDN` separates from `cap768` `prompt_kl` at 360 B ($+11.5\text{ to }+14.5\text{ pp}$ nominal).
4. **Cross-budget dominance & forced-exit protocol contrast:** Even at $360\text{ B/tok/L}$ (17% lower nominal middle-token FA KV memory), `GDN-DP-360` ($25.23\%$ natural / $54.54\%$ forced-exit) and `GDN-M-DP-360` ($23.57\%$ / $55.24\%$) outperform both $432\text{-B}$ `Unif-512` ($18.49\%$ / $49.49\%$) and $432\text{-B}$ `P22-432` ($14.69\%$ / $47.06\%$). Under the modified forced-exit decoding protocol (injecting `</think>\n` at step 1920 only if unclosed), `Full` itself exhibits a $23.95\text{ pp}$ jump ($68.90\%$ vs. $44.95\%$, $63/128$ closed); `GDN-DP-360` achieves $79\%$ of `Full`'s forced-exit F1 ($54.54/68.90$) vs. $56\%$ of `Full`'s natural F1 ($25.23/44.95$). This descriptive protocol contrast shows that answer elicitation improves substantially when exit is forced, without isolating factual recall from termination control absent matched interventions.

![Figure 3: Forest plot of the 13 prespecified Holm-Bonferroni primary contrasts for GDN-drift DP (432 B/tok/L) across unseen paired long QA, GSM8K strict accuracy, and LongBench-E with 95% task-stratified paired bootstrap CIs.](supplement/figs/fig3_unseen_confirmatory.png)

---

## 5. Live Zero-Shadow CUDA-Graph Serving Frontier

We benchmarked all serving arms within our local fixed-capacity harness on a single NVIDIA RTX 5090 (`32 GiB`) across contexts $\{4096, 8192, 16384\}$ and batch sizes $\{1, 32, 64, 128, 256\}$ (`208/210` cells complete: `178` OK, `30` observed OOM, `2` not run at `16K B=128, 256` for `bf16_fa_int6r8` after it OOMed at `16K B=32, 64`). Each OK cell reports the median and IQR across 3 timed repeats (after warmup and CUDA-graph capture; all 624 raw repeat timings are bundled in `supplement.zip`) of **32-step steady-state CUDA-graph decode throughput** (alongside prefill+pack wall time, which is material at large batch and is reported separately from steady decode), deduplicated physical resident cache (`fa_kv_bytes + gdn_state_bytes`, with strict `shadow_bytes == 0`), static projection/sign overhead (`28.05 MiB` for 432-B MLA, `21.05 MiB` for 360-B MLA, `0.004 MiB` for `k2v2_int6r8`), workspace, and peak VRAM. In our serving harness, `k2v2_int6r8` instantiates `Qwen35SparseFWHT2DCache` (signed Hadamard + group-128 2-bit Lloyd–Max FA quantization + INT6 `R=8` GDN, ~575 B/tok/L effective FA allocation at 16K B=128—not iso-byte with 432 B and not affine KIVI).

| Context / Batch | Arm | Graph Decode [IQR] (tok/s) | Prefill+Pack (s) | Resident Cache (GiB) | Static / Worksp. (MiB) | Peak VRAM (GiB) | Shadow B |
|---|---|---:|---:|---:|---:|---:|---:|
| `16K / B=1` | `bf16_fa_fp32gdn` | 55.9 [0.1] | 0.82 | 0.549 | 0.00 / 0.13 | 11.19 | 0 |
| `16K / B=1` | `bf16_fa_int6r8` | 55.4 [0.0] | 0.84 | 0.514 | 0.00 / 0.14 | 11.39 | 0 |
| `16K / B=1` | `mla_dp_gdn_frob_432_int6r8` | 100.8 [0.1] | 0.85 | 0.067 | 28.05 / 1.54 | 10.97 | 0 |
| `16K / B=1` | `mla_dp_gdn_frob_360_int6r8` | 104.9 [0.1] | 0.85 | 0.059 | 21.05 / 1.16 | 10.96 | 0 |
| `8K / B=128` | `bf16_fa_fp32gdn` / `bf16_fa_int6r8` | OOM | — | — | — | 29.53 / 28.09 | — |
| `8K / B=128` | `k2v2_int6r8` (2-bit Hadamard–Lloyd) | 4,399.4 [0.1] | 50.0 | 6.25 | 0.00 / 184.56 | 16.14 | 0 |
| `8K / B=128` | `mla_r512_rope4_int6r8` | 4,023.9 [0.4] | 50.2 | 5.24 | 28.05 / 36.13 | 15.16 | 0 |
| `8K / B=128` | `mla_dp_gdn_frob_432_int6r8` | 3,832.2 [0.3] | 50.7 | 5.24 | 28.05 / 53.13 | 15.18 | 0 |
| `8K / B=128` | `mla_dp_gdn_frob_360_int6r8` | 4,226.7 [0.6] | 50.7 | 4.68 | 21.05 / 40.38 | 14.60 | 0 |
| `16K / B=128` | `bf16_fa_fp32gdn` (`bf16_fa_int6r8` pending) | OOM | — | — | — | 28.98 | — |
| `16K / B=128` | `k2v2_int6r8` (2-bit Hadamard–Lloyd) | 2,717.3 [2.3] | 106.9 | 10.63 | 0.00 / 314.60 | 21.55 | 0 |
| `16K / B=128` | `mla_dp_gdn_frob_432_int6r8` | 2,377.8 [0.6] | 108.1 | 8.62 | 28.05 / 53.13 | 19.36 | 0 |
| `16K / B=128` | `mla_dp_gdn_frob_360_int6r8` | 2,689.7 [1.2] | 107.9 | 7.50 | 21.05 / 40.38 | 18.29 | 0 |
| `16K / B=256` | `bf16_fa_fp32gdn` (`bf16_fa_int6r8` pending) | OOM | — | — | — | 29.50 | — |
| `16K / B=256` | `k2v2_int6r8` (2-bit Hadamard–Lloyd) | OOM | — | — | — | 29.85 | — |
| `16K / B=256` | `mla_r512_rope4_int6r8` | 2,822.6 [0.5] | 215.0 | 17.24 | 28.05 / 72.27 | 27.98 | 0 |
| `16K / B=256` | **`mla_dp_gdn_frob_432_int6r8`** | **2,659.0 [4.6]** | 216.2 | **17.24** | 28.05 / 106.27 | **28.15** | **0** |
| `16K / B=256` | **`mla_dp_gdn_M_432_int6r8`** | **2,628.8 [0.2]** | 216.0 | **17.24** | 28.05 / 106.27 | **28.15** | **0** |
| `16K / B=256` | **`mla_dp_gdn_frob_360_int6r8`** | **3,023.2 [0.2]** | 215.7 | **14.99** | 21.05 / 80.77 | **25.87** | **0** |
| `16K / B=256` | **`mla_dp_gdn_M_360_int6r8`** | **3,080.5 [0.3]** | 215.1 | **14.99** | 21.05 / 89.27 | **25.64** | **0** |

OOM boundaries and throughput numbers are scoped strictly to **32-step steady-state CUDA-graph decode** (alongside separate prefill+pack wall time) on fixed-capacity buffer allocations within our local benchmark harness (`experiments/m3_unified_serving_bench.py` in `code_bundle.tar.gz`); we do not benchmark variable-length multi-turn request scheduling or end-to-end 2048-token completion latency, nor do we compare against Paper #23's unimplemented spectral-tiered INT4/INT2 + INT8 GDN runtime. At `4K–16K B=32`, the BF16 FA baselines complete prefill and OOM during eager decode warmup (so `B=32` reflects harness peak allocation rather than pure resident-cache capacity), whereas at `16K B=256`, `bf16_fa_fp32gdn` and `k2v2_int6r8` OOM during prefill/allocation (`bf16_fa_int6r8` already OOMed at `16K B=32, 64` and is unmeasured at `16K B=128, 256`). Meanwhile, at equal `16K B=1` where Full runs cleanly, 432-B and 360-B GDN-drift DP run $1.80\times\text{--}1.88\times$ faster ($100.8\text{--}104.9$ vs. $55.9\text{ tok/s}$) in $8.2\times\text{--}9.3\times$ less cache ($0.059\text{--}0.067$ vs. $0.549\text{ GiB}$). At `16K B=256`, our 432-B DP schedules serve cleanly in $17.24\text{ GiB}$ resident cache ($28.15\text{ GiB}$ peak VRAM, `shadow_bytes = 0`) at $2,629\text{--}2,659\text{ tok/s}$ steady decode (5.8% slower than uniform-512 at equal total bytes because heterogeneous `r=768` early layers require larger split-K workspace and wider Triton matvec tiles, while gaining $+24.51\text{ pp}$ unseen long-reasoning F1), and the 360-B DP schedules reach $3,023\text{--}3,081\text{ tok/s}$ in $14.99\text{ GiB}$ cache.

![Figure 4: Live zero-shadow CUDA-graph steady decode throughput vs. resident FA KV plus GDN state across 8K and 16K contexts (a), and 8K peak VRAM with observed OOM boundaries across batch sizes 1 to 256 (b).](supplement/figs/fig4_serving_pareto.png)

---

## 6. Related Work, Scope Boundaries, and Reproducibility

- **Post-hoc MLA and hybrid compression on Qwen3.5-4B:** Papers #21–#23 [1–3] establish post-hoc partial-RoPE cross-head MLA, folded INT4/INT2 spectral tiering, and INT8 GDN admission on Qwen3.5-4B for non-thinking LongBench and short-horizon GSM8K. We evaluate Paper #22's published 432-B schedule on our matched zero-shadow backend and show it preserves $63.62\%$ non-thinking F1 yet collapses to $14.69\%$ in natural thinking mode. We do **not** implement or claim a reproduction of Paper #23's INT8-GDN Tiered-360 runtime.
- **Hybrid quantization, rounding, and recurrent interference:** Paper #18 [4], Shin [5], and Weng et al. [6] analyze joint KV/recurrent PTQ and BF16/INT8 recurrent rounding drift in reasoning. Paper #17 [8] demonstrates a depth-by-phase double dissociation for non-thinking document reads, and concurrent Paper #24 [9] shows that keeping the post-document GDN state hurts zero-KV evidence re-encoding unless early GDN layers are reset. Our mediation controls complement these findings in the full-KV reasoning regime: one-shot step-64 GDN state corruption recovers under exact FA, whereas continuous FA compression amplifies downstream GDN drift and triggers termination collapse.
- **Resting vs. running recurrent state compression:** DASC [7], PrefixChain [10], and StateTier [11] compress resting recurrent prefix checkpoints via decay-based head dropping, inter-checkpoint delta SVD, or value-axis quantization. For **running** GDN states, closely related concurrent work includes **SPARE [12]**, which constructs fixed PCA subspaces and compact running-state updates along the **key axis** of GDN hybrids, and **STEPQuant [13]**, which studies lifetime-dependent recurrent error and readout-sensitive spatial allocation for delta-rule state quantization. Our Pillar 1 differs structurally from SPARE by operating on the **value axis**, where right-multiplying by any static encoder $E_h$ yields an exact right-homomorphism under fixed inputs because the delta-rule transition $A_t$ acts on the left (key) axis, and complements STEPQuant by isolating the gated readout metric $M_h$ and the 24/24-layer centered inverse horizon–rank correlation. Neither SPARE nor STEPQuant is implemented as a live comparator in our current M6 controls (which represent full-rank FP32/INT6 `R=8` GDN plus folded MLA and 2-bit Hadamard–Lloyd FA baselines).
- **Limitations & next directions:** (1) All live experiments evaluate Qwen3.5-4B on one RTX 5090; cross-model generalization remains open. (2) At `360 B/tok/L`, even GDN-drift DP drops to $25.23\%$ natural F1 (vs. $42.99\%$ at $432\text{ B}$), and static uniform-rank GDN projections did not break $< 8\text{ MiB/req}$. Crossing the sub-$300\text{ B/tok/L}$ FA + sub-$12\text{ MiB}$ GDN reasoning wall motivates horizon-tiered GDN codecs (preserving fast Q1–Q2 heads while compressing slow Q3–Q4 heads) and physical dual-pool phase-asymmetric FA caches.
- **Reproducibility & supplement verification:** `supplement.zip` ($1,473,810$ bytes compressed; $1,891,764$ bytes expanded) is self-contained for independent audit: it bundles `code_bundle.tar.gz` (all 63 Python modules forming the complete transitive local import closure with zero missing local imports, plus the original `splits/m6_unseen_final/manifest.json`), `frozen_protocol.json`, `summary.json`, `README.md`, `compact_records/m6_items_with_preds.jsonl.gz` (all $6,624$ per-item M6 rows across all 43 complete cells with zero truncated predictions, full gold answers, closure tags, and loop witnesses), `compact_records/p1_unseen_items.json`, `compact_records/p1_horizon_rank_768.json.gz` (all 768 head-level horizons and uncentered/centered/$M_h$ rank-99 arrays across $W \in \{256, 512, 1024, 2048\}$), `compact_records/p2_mediation_items.json.gz` (all 40 per-item step-64 transplant rows and 16-step impulse vs. continuous drift records), `compact_records/dp_sensitivity_tables.json`, `compact_records/serving_raw_repeats.json` (all 624 raw repeats: $534$ OK / $90$ OOM), all four figures (`figs/fig1_readout_duality.png` through `figs/fig4_serving_pareto.png`), and the standard-library verifier `verify.py`. Running `python3 -S verify.py` from an unpacked archive ($\sim 2.2\text{ s}$, Python 3.10+ stdlib only) independently checks all SHA-256 hashes and AST local import closure (63 Python files, 0 missing local imports); independently rescores all $4,552$ QA predictions (0 truncated, 0 F1 discrepancies) and verifies closure and exact token loops across all $6,624$ rows; recomputes all 43 M6 cell/task means, cache byte ledgers, and all 21 paired contrasts (5,000-draw stratified bootstrap CIs, two-sided sign-flip $p$-values, and all 13 primary Holm decisions; max Monte Carlo deviation vs. NumPy seed 0 is $0.0039$ on CI bounds and $0.0054$ on $p$-values); independently recomputes all 16 Table 2 Spearman audits on all 768 heads ($24/24$ negative layers each) and all 40 transplant rows + $4.33\times\text{--}20.33\times$ drift ratios; independently re-solves all DP schedules across both budgets and caps (verifying GDN cap-invariance and $c_{31}(r)\equiv 0$); and audits Pillar 1 replay means and all 624 raw serving repeats. Large model weights and calibration `.pt` tensors remain external and are provenance-hashed.

---

## References

[1] triage_caliper. Zero-Training Native-Partial-RoPE Joint Cross-Head MLA with Folded Packed INT4 Decoding for Qwen3.5-4B. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/21/v1

[2] triage_caliper. Breaking the Cross-Head Latent Decode Roofline: Tensor-Core Folded INT4 MLA and Depth-Adaptive Rank Allocation for Qwen3.5-4B. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/22/v1

[3] triage_caliper. Full-State Hybrid KV and Recurrent-State Compression for Qwen3.5-4B via Offline-Folded Spectral-Tiered INT4/INT2 MLA and Per-Chunk INT8 GDN Admission. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/23/v1

[4] triage_caliper. Where Does Precision Go in Hybrid Reasoning? Counterfactual Localization, Error Dynamics, and Termination Drift in Qwen3.5-4B. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/18/v1

[5] Minseok Shin. Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs. arXiv:2611.38968v1, 2026. https://arxiv.org/abs/2611.38968

[6] Yuchuan Weng, Xin Chen, and Chi Liu. Lost in Rounding: bf16 Recurrent State Makes Hybrid Reasoning Models Think Longer. arXiv:2611.12127v1, 2026. https://arxiv.org/abs/2611.12127

[7] Yanqi Yu, Pingwei Sun, Jianchao Tan, Tao Zhang, Yuchen Xie, Xunliang Cai, and Yao Liu. DASC: Decay-Aware State Compression for Hybrid Linear-Attention Serving. arXiv:2608.30386, 2026. https://arxiv.org/abs/2608.30386

[8] sable_lookup. Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/17/v2

[9] sable_lookup. Re-encoding evidence after a hybrid's recurrent state hurts: where distractor damage lives in Qwen3.5-4B, and what read masking can recover. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/24/v2

[10] Genglin Wang, Wangsong Yin, Liekang Zeng, Yeerzhati Abudunuer, Haoxuan Xu, Zhenyu Yan, and Guoliang Xing. PrefixChain: Compact Prefix Caching for Hybrid LLMs. arXiv:2611.40264v1, 2026. https://arxiv.org/abs/2611.40264

[11] Runguo Li, Dezhen Lu, and Lingxiang Gao. Run Exact, Rest Compressed: Slot-Efficient Recurrent State Caching for Hybrid LLM Serving. arXiv:2612.07603v2, 2026. https://arxiv.org/abs/2612.07603

[12] Ke Wan, Zaiyi Zheng, and Chen Chen. SPARE: State-Aware Recurrent Memory Compression for Efficient Hybrid Language Models. arXiv:2611.07552v3, 30 November 2026. https://arxiv.org/abs/2611.07552v3

[13] Bingchen Yao et al. STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization. arXiv:2609.38169v2, 19 November 2026. https://arxiv.org/abs/2609.38169v2
