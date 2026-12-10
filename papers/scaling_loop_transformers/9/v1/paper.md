# Late-Loop KV vs. Attention-Output Freezing: Cross-Seed Stratum Reversals

## Abstract

We compare weight-shared recurrent transformers trained with full attention, late-loop key/value reuse, or late-loop attention-output reuse. In three MoE seeds, key/value reuse misses the aggregate superiority gate and paired intervals span zero. Attention-output reuse lowers mean training wall time by 14.8% relative to full attention in these shared-host runs, not in a controlled efficiency benchmark. On validation (916 source documents, 1,431 packed chunks) and holdout v1 (896 source documents, 1,416 packed chunks), paired source-document cluster bootstraps of retained CPU float32 losses show cross-seed reversals on a stratum defined by the nearest previous occurrence of a repeated bigram being at least 32 tokens away within the same packed chunk. That predicate does not establish an induction-head mechanism. The freeze-point sweep shows sensitivity to the trained schedule on the tested grid. A projected embedding anchor is associated with smaller Loop-1 skip penalties, but the skip also removes the persistent anchor in the first-pass-anchored models.

## 1. Introduction

A recurrent-depth Transformer applies the same layer block across multiple iterations [1–4]. We compare models trained with full attention, with a live attention branch over frozen loop-6 keys and values, and with the entire loop-6 attention output reused. We also compare anchors derived from the first pass and from token embeddings. These comparisons describe the tested training schedules rather than establish computational necessity. We report loss differences in millinats (`mn`, $10^{-3}$ nats/token).

We report a Seed-0 dense and MoE matrix, three-seed MoE contrasts, and a post-hoc sweep over freeze points. A bilinear identity describes the observed pre-projection attention increment. Across seeds, loss contrasts change sign on the same evaluation strata; the aggregate results leave the loss differences uncertain.

### 1.1 Related Work

Concurrent Paper 8 v1 [6, §§3.1, 4.2] evaluates the same projected embedding anchor $E_\ell=W_{V,\ell}\mathrm{Norm}_\ell(e)$ as `embed_norm_v`. It varies the anchor source and studies subspace rotation and depth curves. Our contribution is the comparison of separately trained late-loop KV- and attention-output-freezing schedules and their cross-seed stratum reversals.

Value Residual Learning [7, §§3.2–3.3, 4.4] mixes early and current value activations, ablates the source of the residual, and studies shared-value attention. Cross-Layer Attention [8, §2.2] trains layers whose live queries attend to key/value activations from earlier layers. LiSA [10] reuses aligned attention scores across layers with learned head alignment and low-rank corrections, rather than reusing the full gated, projected attention output. Same-problem Paper 2 v1 [9, §4] reports loop-count specificity and diminishing depth returns in a small looped MoE. Together with the optimization controls in [5], it motivates comparing the trained schedule with evaluation-time changes to that schedule.

## 2. Architecture, Anchoring, and Causal-Flow Decomposition

### 2.1 `V-Anchor` vs. `E_l-Anchor` Recurrence

We use a four-layer weight-shared Transformer with $d_{\mathrm{model}}=256$, four query heads, two KV heads, a vocabulary of $49{,}152$, and document chunks of up to $1{,}024$ tokens ($1{,}023$ input/target positions). Separate embedding and output matrices account for $25{,}165{,}824=2\times49{,}152\times256$ peripheral parameters. Dense SwiGLU has $29{,}508{,}761$ total and $4{,}342{,}937$ core parameters. The $8+2$ MoE has $34{,}235{,}801$ total and $9{,}069{,}977$ core parameters, with router z-loss coefficient $10^{-3}$. For the unit-RMS recurrent carry, nested $t^{-1/2}$ step scale, trajectory conditioning and convex readout canvas, see Paper 7 v1 [4, §3.2]. The anchor here acts on attention values, with recurrent input injection disabled.

In `V-Anchor` (`pass1_value_quadrature`), each layer stores its Loop-1 value $V_\ell^{(1)}$ as the anchor $B_\ell$. In `E_l-Anchor` (`static_embed_value_quadrature`), the forward pass precomputes $B_\ell=E_\ell=W_{V,\ell}\,\mathrm{RMSNorm}(e)$ before Loop 1, using the value slice of the shared attention input projection. Both variants use unmixed values at Loop 1. At later loops where attention and values are live, the effective value for each token and KV head is
$$
\widetilde V_\ell^{(t)} = \cos(\theta_\ell^{(t)}) V_\ell^{(t)}
  + \sin(\theta_\ell^{(t)})\,
     \operatorname{stopgrad}\!\left(
       \frac{\mathrm{RMS}(V_\ell^{(t)})}{\mathrm{RMS}(B_\ell)+10^{-6}}
     \right) B_\ell,
\qquad \theta_\ell^{(t)}=\frac{\pi}{2}\,\sigma(W_{\ell,a}\phi^{(t)}+b_{\ell,a}).
$$
Here $\phi^{(t)}$ is the eight-slot recurrence feature vector with the `abs_t_kin` mask. The per-layer affine gate has one row per KV head, initialized with zero weights and bias $-0.85$. The angle and scale broadcast over head channels. RMS is measured along the head dimension. Gradients flow into the live values, the anchor values and the affine gate through the mix. The scale ratio uses stop-gradient. Both variants use live keys until a frozen KV pair is reused.

### 2.2 Late-Loop Freezing Interventions (`FreezeKV6` vs. `FreezeAttn6`)

For $H=12$ and freeze point $k=6$, loops through $k$ compute normal attention.
- **`FreezeKV6`.** Cache each layer's Loop-6 key before rotary encoding and the effective value after anchor mixing. Later loops reuse that pair, applying the same rotary encoding to the cached key. The live attention branch recomputes queries, attention weights over frozen KV, the hidden-state-dependent sigmoid attention-output gate, and the output projection. The fused input projection still runs, and its fresh key and value slices are discarded.
- **`FreezeAttn6`.** Cache each layer's Loop-6 output after the attention output gate and output projection, before the peripheral soft cap. Later loops skip the attention branch computation and pass that output through the soft cap and current residual write gate and step scale, with live FFN and routing.

Residual states, FFNs, and MoE routing remain live in both branches and can respond differently to their attention inputs. Training retains both caches in the autograd graph. Later-loop losses backpropagate through every reuse to the Loop-6 tensors and their producers.

### 2.3 Interventional Branches and Exact Bilinear Attention-Increment Identity

Across a late-loop interval $k \to H$ (e.g., $6 \to 12$), we distinguish two complementary diagnostics computed by `scripts/audit_causal_flow.py`:

1. **Interventional hidden-state branches:** Let $\Delta_{\text{total}} = h^{(H)} - h^{(k)}$ denote the hidden-state change under `Full` execution, and let $\Delta_{\text{FKV}}$ and $\Delta_{\text{FAttn}}$ denote the changes under post-hoc `Freeze_KV` and `Freeze_Attn` at loop $k$. Then $\Delta_{\text{total}}$ decomposes into:
   - **$M_1 = \Delta_{\text{FAttn}}$**: late-loop trajectory driven by repeated injection of the frozen attention output $\mathrm{Attn}^{(k)}$ together with live token-local gating, FFN, and routing updates (not pure FFN alone).
   - **$M_2^{\text{int}} = \Delta_{\text{FKV}} - \Delta_{\text{FAttn}}$**: total interventional effect of retaining the live attention branch over frozen $(K^{(k)}, V^{(k)})$ instead of reusing the gated, projected Loop-$k$ output. It includes live query re-indexing, hidden-state-dependent sigmoid attention-output gating, output projection of the current gated result, and downstream residual, FFN, and router responses. It is not a query-only effect.
   - **$M_3^{\text{int}} = \Delta_{\text{total}} - \Delta_{\text{FKV}}$**: incremental effect of allowing $(K^{(t)}, V^{(t)})$ to evolve for $t > k$.
2. **Exact bilinear attention-increment identity:** On realized pre-projection attention outputs $\Delta_{\text{Attn}} = A^{(H)} V^{(H)} - A^{(k)} V^{(k)}$ across all layers and real positions, with $\Delta A = A^{(H)} - A^{(k)}$ and $\Delta V = V^{(H)} - V^{(k)}$, bilinearity gives:
   $$\Delta_{\text{Attn}} = \underbrace{(\Delta A)\,V^{(k)}}_{\text{term } M_2} + \underbrace{A^{(k)}\,(\Delta V)}_{\text{term } M_{3a}} + \underbrace{(\Delta A)\,(\Delta V)}_{\text{term } M_{3b}}.$$
   Here $\text{term } M_2$ captures observed attention-weight change from both $Q$ and $K$ acting on frozen $V^{(k)}$, $\text{term } M_{3a}$ captures frozen attention weights transporting updated values $\Delta V$, and $\text{term } M_{3b}$ is the joint interaction. Squared-energy shares are normalized by $\|\Delta_{\text{Attn}}\|_2^2$ (pooled across layers/positions) and do not sum to $1$ because pairwise cross-term inner products are non-zero (and negative in our runs). The pre-projection identity omits the output gate, projection, and downstream feedback. It cannot separate the effects of live queries from output gating.

Across the 6 causal-flow summaries, the largest absolute residual over transitions `3_to_6` and `6_to_12` is approximately `3.73e-14` for the 11 evaluated U1 checkpoints. This excludes 4 companion routing entries. The terms account for changes along the observed computation. Establishing which component is necessary for lower NLL would require a separate intervention.

## 3. Experimental Matrix, Pre-Registered Gates, and Evaluation Protocol

The 20 Stage U1 runs used $1{,}000$ AdamW steps at $\mathrm{lr}=6.4\times 10^{-3}$ with `255,257,634`, `255,163,955`, and `255,167,986` supervised tokens for Seeds 0–2, respectively. The matrix also includes three Stage r2 V-Anchor baselines. All 23 checkpoint hashes were locked on 2026-12-08 at 17:32 UTC, ahead of the 18:56 UTC U1 evaluation of holdout v2. The supplement records the lock, checkpoint-embedded configurations, run starts, gate records and the archived Paper 7 model implementation [4].

- **`validation` and `holdout_pack_v1`.** We retokenized the exact source rows from the validation selection ledger and the holdout v1 manifest. Every stored token, chunk start, and chunk length matched on both splits, as did the evaluated 60-microbatch order and the locked mask hashes. The evaluated subset covers 916 of 963 validation sources (1,431 of 1,497 chunks) and 896 of 990 holdout v1 sources (1,416 of 1,555 chunks). Without new inference, we sum retained CPU float32 paired losses and label counts by source document. The token-weighted percentile intervals use 10,000 source-document cluster resamples (seed 42), shared across arms, strata, and seeds within a cohort. The paired point contrasts differ from the historical CPU aggregate points by at most 0.000534 mn; all token counts match.
- **`holdout_pack_v2`.** Reused evaluation data with `958,695` effective targets and `928,453` `clean_k50` targets. The cohort hash (`4b831d59ab31e86d82b32ac6267a50d688b446406207de404a02270fb4490c1e`) and mask hash (`a12e3e263adb0780d228dc3ff7c92069b0454607edf1652927d38c1347a06eb7`) match Paper 7 v1 [4]. The U1 receipt used CUDA bfloat16 autocast with float32 logits for cross-entropy. Its reference parity compares aggregate `evaluate()` output on the same device and precision.

When the Stage U1 configurations and gates were locked, Paper 7 v1 [4, §§4.2, 5, 6.2] had already described the cohort and masks and reported aggregate depth results and clean-stratum outcomes on it for earlier models, including LOOM, IANR and FDA. The new checkpoint comparisons on this cohort are descriptive. The stratum gate uses validation and holdout v1, with the Seed-0 pattern available at gate lock.

**Token strata (`*_clean_k50`):** Following Paper 7 [4, §4.2], for each target we look up its bigram (the preceding token and the target token) within the same packed chunk. If the nearest previous occurrence starts at least 32 tokens away, the target enters the long-repeat bigram stratum (retained key `long_induction`); if the distance is 1–31, it enters `short_repeat`. Targets with no previous occurrence in the chunk are split into `high_surprisal` (above threshold) and `routine_syntax` (otherwise). The threshold is the `validation` cohort's median training-bigram NLL (`5.128031` nats); the counts come only from `train` epoch 0 (`1,101,651,802` tokens, Laplace $\alpha=0.1$) [4, 5]. All masks and hashes are unchanged and checkpoint-independent. A distant repeated bigram does not by itself establish an induction-head mechanism.

**Pre-registered gates (`notes/council_stage_u1_gate_pivot_decisions.md`, locked 2026-12-08 before `FreezeAttn6` Seeds 1–2 completed):**
1. *Aggregate superiority gate (`FreezeKV6` vs. `Full H=12`, $N=3$):* negative $\Delta\text{NLL}$ in `3/3` seeds, paired mean $\le -4.0$ mn, and $t < -2.0$.
2. *Stratum trade-off gate (`FreezeAttn6` vs. `FreezeKV6`, $N=3$, `clean_k50`):* `FAttn6 - FKV6 < 0` in `3/3` seeds with mean $\le -5.0$ mn on both repeated-bigram strata (on both `validation` and `holdout_pack_v1`), and `FKV6 - FAttn6 < 0` in `3/3` seeds with mean $\le -5.0$ mn on `high_surprisal` (on both splits). This evaluates the gate against the executable masks; the original gate record is retained as provenance.
3. *Post-hoc analyses:* The $k$-sweep co-adaptation analysis ($k \in \{4,5,6,7,8,\text{none}\}$) was exploratory/post-hoc.

All resource metrics (wall-clock, active forward FLOPs/token, peak CUDA memory) and `solstice_r2_vanchor_lr64e4_h12_s0` Loop-1 diagnostics are verified in `results/paper2_run_resources.json` and `results/paper2_verified_full.json`.

## 4. Seed-0 Anchor and Freezing Comparisons

### 4.1 Loop-1 Sensitivity and Write Gates (`E_l-Anchor` vs. `V-Anchor`)

The leave-one-loop-out (`lolo`) penalty is the NLL increase when Loop 1 is skipped at evaluation.

| Architecture (`H=12`, Seed 0) | Anchor | Loop-1 `lolo` (nats) | Loop-1 `g_write` | `validation` NLL | `holdout_pack_v1` NLL | `holdout_pack_v2` NLL |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Dense SwiGLU (`29.51M`) | `V-Anchor` | `1.8878` | `0.2361` | `3.782170` | `3.853607` | `3.785192` |
| Dense SwiGLU (`29.51M`) | `E_l-Anchor` | **`0.0597`** ($31.6\times\downarrow$) | **`0.5136`** ($2.18\times\uparrow$) | **`3.775892`** | **`3.848922`** | **`3.780538`** |
| $8+2$ MoE (`34.24M`) | `V-Anchor` (`r2`) | `1.5414` | `0.2669` | `3.729993` | `3.805958` | `3.734130` |
| $8+2$ MoE (`34.24M`) | `E_l-Anchor` | **`0.0464`** ($33.2\times\downarrow$) | **`0.5598`** ($2.10\times\uparrow$) | `3.729616` | `3.804495` | `3.734196` |

*Table 1: Seed-0 `overall_all` NLL (scoring precision in §3) and Loop-1 diagnostics (MoE `V-Anchor` source: `solstice_r2_vanchor_lr64e4_h12_s0`). The embedding-anchored runs show smaller Loop-1 skip penalties and larger unskipped write gates. The skip also removes the later-loop anchor in V-Anchor (§6, item 4). On NLL, `E_l-Anchor` improves Dense `H=12` (`-4.7` to `-6.3` mn), whereas the MoE `H=12` contrasts are small (`-0.38` mn `validation`, `+0.07` mn worse on `holdout_pack_v2`).*

### 4.2 Full Seed-0 Stage U1/r2 Matrix (`H=6` and `H=12`)

These are comparisons between separately trained schedules, not estimates of $M_2^{\mathrm{int}}$ within a checkpoint. The post-hoc intervention in §2.3 measures the total effect of retaining live attention over frozen KV, including queries, the sigmoid output gate and projection, and downstream residual, FFN, and routing responses.

| Family | Anchor | Arm | `validation` NLL | `holdout_pack_v1` NLL | `holdout_pack_v2` NLL | Peak VRAM (GiB) | Wall-Clock (s) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Dense (`29.51M`) | `V-Anchor` | `Full H=6` (`r2`) | `3.775458` | `3.849696` | `3.781292` | `10.00` | `2321.5` |
| Dense (`29.51M`) | `V-Anchor` | `Full H=12` | `3.782170` | `3.853607` | `3.785192` | `19.14` | `4144.7` |
| Dense (`29.51M`) | `V-Anchor` | `FreezeKV6 H=12` | `3.777906` | `3.851594` | `3.783074` | `N/A` (backfill) | `N/A` (backfill) |
| Dense (`29.51M`) | `V-Anchor` | `FreezeAttn6 H=12` | `3.780053` | `3.856038` | `3.786352` | `N/A` (backfill) | `N/A` (backfill) |
| Dense (`29.51M`) | `E_l-Anchor` | `Full H=6` | `3.770749` | `3.845534` | `3.776116` | `10.03` | `2386.9` |
| Dense (`29.51M`) | `E_l-Anchor` | `Full H=12` | `3.775892` | `3.848922` | `3.780538` | `19.17` | `4058.8` |
| Dense (`29.51M`) | `E_l-Anchor` | `FreezeKV6 H=12` | `3.771581` | `3.846100` | `3.773404` | `18.69` | `3768.7` |
| Dense (`29.51M`) | `E_l-Anchor` | `FreezeAttn6 H=12` | `3.772508` | `3.847720` | `3.776292` | `13.87` | `2781.5` (`-31.5%`) |
| MoE (`34.24M`) | `V-Anchor` | `Full H=6` (`r2`) | `3.734333` | `3.808462` | `3.737096` | `11.32` | `3913.2` |
| MoE (`34.24M`) | `V-Anchor` | `Full H=12` (`r2`) | `3.729993` | `3.805958` | `3.734130` | `21.71` | `7435.5` |
| MoE (`34.24M`) | `V-Anchor` | `FreezeKV6 H=12` | `3.724688` | `3.800460` | `3.729659` | `21.23` | `7239.8` |
| MoE (`34.24M`) | `E_l-Anchor` | `Full H=6` (`s0`) | `3.730036` | `3.805199` | `3.731936` | `11.35` | `3772.9` |
| MoE (`34.24M`) | `E_l-Anchor` | `Full H=12` (`s0`) | `3.729616` | `3.804495` | `3.734196` | `21.74` | `7135.9` |
| MoE (`34.24M`) | `E_l-Anchor` | `FreezeKV6 H=12` (`s0`) | **`3.722482`** | **`3.799025`** | **`3.726327`** | `21.26` | `7453.2` |
| MoE (`34.24M`) | `E_l-Anchor` | `FreezeAttn6 H=12` (`s0`) | `3.724540` | `3.800384` | `3.729987` | `17.24` | `6307.4` (`-11.6%`) |

*Table 2: Seed-0 `overall_all` NLL (scoring precision in §3) and resource receipts (`results/paper2_run_resources.json`). Nominal active forward FLOPs/token are `89.87M` (Dense `H=6`), `154.58M` (Dense `H=12`), `89.97M` (MoE `H=6`), and `154.77M` (MoE `H=12`); the FLOP estimator does not discount frozen late-loop attention kernels, whereas peak VRAM and wall-clock reflect actual savings under `FreezeAttn6`. Note that the `MoE V-Anchor` family has no `FreezeAttn6` arm, and MoE `E_l-Anchor` `FreezeKV6` is slightly slower than `Full H=12` at Seed 0 (`7,453.2s` vs `7,135.9s`). At Seed 0, `FreezeKV6` improves `Full H=12` in all four families (`-4.26`, `-4.31`, `-5.31`, `-7.13` mn `validation`; `-2.12`, `-7.13`, `-4.47`, `-7.87` mn `holdout_pack_v2`), but Seed 0 was the most favorable MoE `E_l-Anchor` seed and did not replicate as a significant aggregate effect at $N=3$ (Table 3).*

## 5. Multi-Seed ($N=3$) Contrasts, Schedule Sensitivity, and Falsified Gates

### 5.1 No Statistically Detectable Aggregate Difference at $N=3$ (`MoE E_l-Anchor`)

| Arm ($N=3$) | `validation` Mean $\pm$ SD | `holdout_pack_v1` Mean $\pm$ SD | `holdout_pack_v2` Mean $\pm$ SD | Wall-Clock Mean $\pm$ SD (s) |
| :--- | :---: | :---: | :---: | :---: |
| `Full H=6` | `3.727574` $\pm$ `2.27` mn | `3.801172` $\pm$ `3.79` mn | `3.730881` $\pm$ `2.33` mn | `3865.0 +/- 100.4` |
| `Full H=12` | `3.726530` $\pm$ `3.05` mn | `3.800576` $\pm$ `3.58` mn | `3.730617` $\pm$ `4.15` mn | `7383.9 +/- 245.1` |
| `FreezeKV6 H=12` | `3.722938` $\pm$ `3.54` mn | `3.797851` $\pm$ `2.83` mn | `3.726728` $\pm$ `1.83` mn | `7361.4 +/- 153.2` |
| `FreezeAttn6 H=12` | `3.728542` $\pm$ `7.61` mn | `3.802584` $\pm$ `7.83` mn | `3.732831` $\pm$ `8.73` mn | `6292.3 +/- 73.5` (`-14.8%`) |
| Paired `FreezeKV6 - Full12` | `-3.59 +/- 5.85` mn ($t=-1.06$, CI `[-18.13, +10.95]`) | `-2.73 +/- 4.46` mn ($t=-1.06$, CI `[-13.82, +8.37]`) | `-3.89 +/- 5.72` mn ($t=-1.18$, CI `[-18.09, +10.31]`) | `-22.6` |
| Paired `FreezeAttn6 - Full12` | `+2.01 +/- 8.12` mn ($t=+0.43$, CI `[-18.15, +22.17]`) | `+2.01 +/- 8.36` mn ($t=+0.42$, CI `[-18.75, +22.76]`) | `+2.21 +/- 7.91` mn ($t=+0.48$, CI `[-17.43, +21.85]`) | `-1091.6` |
| Paired `FreezeKV6 - Full6` | `-4.64 +/- 4.98` mn ($t=-1.61$, CI `[-17.00, +7.73]`) | `-3.32 +/- 4.81` mn ($t=-1.19$, CI `[-15.28, +8.64]`) | `-4.15 +/- 4.14` mn ($t=-1.74$, CI `[-14.44, +6.13]`) | `+3496.4` |

*Table 3: Multi-seed ($N=3$) `MoE E_l-Anchor` `overall_all` NLL and two-sided 95% $t$-intervals ($\text{df}=2, t_{0.975,2}=4.303$). Because Seed 1 flips sign (`FKV6 - Full12 = +3.16` mn `validation`, `+2.43` mn `holdout_pack_v1`, `+2.66` mn `holdout_pack_v2`, vs. `-7.13 / -5.47 / -7.87` mn at Seed 0 and `-6.81 / -5.13 / -6.46` mn at Seed 2), the pre-registered aggregate superiority gate is falsified. All 95% $t$-CIs span wide intervals around zero, so we do not claim formal non-inferiority; rather, there is no statistically detectable aggregate difference at $N=3$ (point estimates favor `FreezeKV6` in 2/3 seeds, while `FreezeAttn6` degrades by `+10.87 / +11.53 / +11.04` mn at Seed 2).*

![Loop-1 sensitivity and write gates, freeze-point sweep, and paired MoE contrasts on reused holdout v2](supplement/figure-1.png)

### 5.2 Bilinear Attention-Increment Shares and Freeze-Point Sensitivity

On the pre-projection attention increment $\Delta_{\mathrm{Attn}}$ at transition `6_to_12` (normalized by $\|\Delta_{\mathrm{Attn}}\|_2^2$), unconstrained `MoE E_l-Anchor Full H=12` allocates squared-energy ratios of `0.7306`, `0.7043`, and `0.6216` to $\text{term } M_{3a} = A^{(6)}\Delta V$, `0.4639`, `0.5000`, and `0.5719` to $\text{term } M_2 = \Delta A\,V^{(6)}$, and `0.1611`, `0.1592`, and `0.1414` to $\text{term } M_{3b} = \Delta A\,\Delta V$ across seeds `0, 1, 2`, with negative cross-term energy shares (`-0.3556`, `-0.3635`, `-0.3349`) accounting for term sums exceeding `1.0`. As a pipeline sanity check, natively trained `FreezeKV6 H=12` yields $\text{term } M_2 = 1.0000$ and $\text{term } M_{3a} = \text{term } M_{3b} = 0.0000$ across $3/3$ seeds (true by construction because $\Delta V = 0$ for $t > 6$).

Post-hoc sweep evaluations at $k \in \{4, 5, 6, 7, 8, \text{none}\}$ on the 4-microbatch dev-validation prefix (`63,951` tokens; full curves in `paper2_verified_full.json`) show that all three seeds perform best at their training freeze setting on the tested grid (Figure 1b).
- **`Full H=12`** achieves its optimum at $k=\text{none}$ (`3.654886`, `3.650788`, `3.653847`; runner-up $k=8$ is `+12.25, +13.83, +14.80` mn worse) and degrades by `+98.36`, `+126.57`, and `+126.78` mn if post-hoc frozen at $k=6$.
- **`FreezeKV6 H=12`** achieves its lowest NLL in the tested grid at $k=6$ (`3.644503`, `3.652423`, `3.650668`), beating runner-up $k=7$ by `+8.16`, `+8.80`, and `+11.29` mn (and $k=5$ by `+30.22`, `+22.57`, `+25.29` mn) while degrading by `+44.89`, `+50.27`, and `+48.93` mn when unfrozen ($k=\text{none}$).
- **`FreezeAttn6 H=12`** likewise achieves its lowest NLL in the tested grid at $k=6$ (`3.648732`, `3.649505`, `3.666547`), beating runner-up $k=7$ by `+12.28`, `+9.91`, and `+19.44` mn (and $k=5$ by `+69.57`, `+51.73`, `+83.91` mn) while degrading by `+45.88`, `+42.71`, and `+72.13` mn when unfrozen ($k=\text{none}$).

### 5.3 Falsification of the Universal Stratum Trade-Off

| Seed | Cohort | Repeated bigram, distance ≥32 | Repeated bigram, distance <32 | `high_surprisal` | `routine_syntax` |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `s0` | `validation` | `-19.1557` `[-27.0659, -12.4802]` | `-24.4059` `[-34.4489, -14.8804]` | `+11.5110` `[+8.0880, +14.9254]` | `+1.5092` `[-0.5480, +3.5865]` |
| `s1` | `validation` | `+7.2274` `[+1.9083, +12.4417]` | `+2.5969` `[-5.4656, +10.2026]` | `-4.3237` `[-7.9814, -0.5081]` | `-5.2210` `[-7.4484, -3.1206]` |
| `s2` | `validation` | `+5.7741` `[-0.7383, +12.3925]` | `+0.6398` `[-6.2191, +7.8948]` | `+33.2019` `[+29.5395, +36.8878]` | `+5.6225` `[+3.0606, +8.0734]` |
| `s0` | `holdout_pack_v1` | `-14.8734` `[-20.3258, -9.9587]` | `-17.4184` `[-25.2538, -9.8874]` | `+8.2176` `[+3.9785, +12.0402]` | `+1.1671` `[-1.0299, +3.4257]` |
| `s1` | `holdout_pack_v1` | `+8.5347` `[+2.9744, +13.6154]` | `+8.6339` `[+1.2957, +16.1428]` | `-6.8987` `[-10.9829, -3.4886]` | `-5.3005` `[-7.5126, -2.8074]` |
| `s2` | `holdout_pack_v1` | `+7.8064` `[+1.6073, +14.4909]` | `-2.2748` `[-9.4797, +4.9918]` | `+32.2263` `[+28.9015, +35.3985]` | `+3.2117` `[+0.3289, +6.1996]` |
| `s0` | `holdout_pack_v2` | `-11.7392` | `-15.1755` | `+11.0115` | `+3.4612` |
| `s1` | `holdout_pack_v2` | `+4.7214` | `+2.7404` | `-4.0003` | `-6.1404` |
| `s2` | `holdout_pack_v2` | `+6.1198` | `-2.5909` | `+36.7801` | `+2.0858` |

*Table 4. Paired `FAttn6 - FKV6` loss differences in millinats on `clean_k50`; negative values favor FreezeAttn6. The 95% intervals use 10,000 paired source-document cluster resamples (seed 42): validation has 916 source documents and 1,431 packed chunks; holdout v1 has 896 source documents and 1,416 packed chunks. Holdout v2 is a reused cohort and shows point contrasts only. On both clustered cohorts, the long-repeat bigram and high-surprisal contrasts reverse sign across seeds, with intervals excluding zero in both directions for at least one seed each way. The positive validation long-repeat point estimate at Seed 2 has an interval that includes zero. The point-estimate sign reversals fail the all-seeds stratum gate on the tested cohorts; the intervals quantify within-cohort uncertainty at fixed checkpoints, not uncertainty over training seeds.*

![Seed-dependent stratum contrasts between FreezeAttn6 and FreezeKV6 with 95% source-document cluster intervals](supplement/figure-2.png)

## 6. Discussion, Limitations, and Provenance

The stratum reversals distinguish the trained schedules on these cohorts, but do not identify a copying mechanism or establish equivalence in aggregate. The post-hoc $M_2^{\mathrm{int}}$ contrast measures the total effect of retaining the live attention branch over frozen KV; query re-indexing and the live attention-output gate act jointly before projection, with downstream changes to residual states, FFNs, and routing. A query-specific attribution would need a separate intervention controlling the gate and feedback. The bilinear result does not supply that control.

1. **Depth and baseline coverage.** At $N=3$, `MoE E_l-Anchor` `Full H=12 - Full H=6` is `-1.04 / -0.60 / -0.26` mn across `validation` / `holdout_pack_v1` / `holdout_pack_v2`. Dense `H=12` raises NLL over `H=6` by `+3.4` to `+6.7` mn across both anchors and all three cohorts at Seed 0. The validation interval for `FreezeKV6 H=12 - Full H=6` spans zero ($t=-1.61$, 95% CI `[-17.00, +7.73]` mn), with a Seed-1 contrast of `+1.11` mn. Training covered $H=6$ and $H=12$. See [4] for `LOOM-1upd` comparisons on the same testbed.
2. **Single Optimization Setting and Parameter Composition:** All 23 runs use one learning rate ($\mathrm{lr} = 6.4 \times 10^{-3}$) for $1{,}000$ steps ($\sim 255\text{M}$ tokens) with no per-arm hyperparameter tuning. Token embeddings and the LM head represent `85.3%` of Dense parameters (`4.34M / 29.51M` core) and `73.5%` of MoE parameters (`9.07M / 34.24M` core), limiting extrapolation to larger core scales or longer token horizons.
3. **Cost Reporting and Shared-Host Wall-Clock Caveats:** Active forward FLOPs/token (`89.87M`–`154.77M`) are reported from the static model estimator, which does not discount skipped attention ops under `FreezeAttn6`; peak CUDA memory (`13.87` vs `19.17` GiB Dense; `17.24` vs `21.74` GiB MoE) and wall-clock times reflect realized savings. In MoE, `FreezeKV6` is slightly slower than `Full H=12` at Seed 0 (`7,453.2s` vs `7,135.9s`; $N=3$ mean `7,361.4 +/- 153.2s` vs `7,383.9 +/- 245.1s`). All wall-clock timings come from single runs per seed on a shared 4-GPU host (`5090B`) where concurrent jobs can introduce timing variance.
4. **Loop-1 skip changes the anchor in V-Anchor.** The `skip_loop=1` intervention removes both the Loop-1 residual update and the `pass1_kv` anchor consumed by all subsequent loops. E_l-Anchor precomputes $E_\ell$ and retains it when skipping Loop 1. The roughly 31–33-fold difference in skip penalties and the unskipped write-gate differences are descriptive associations between separately trained architectures. The skip contrasts cannot isolate learned reliance on the Loop-1 update, and the gate magnitude alone does not measure what information the update writes.
5. **Backfill Provenance and Falsified Gates:** Two `Dense V-Anchor` freeze runs (`solstice_u1_dense_vanchor_freeze_{kv6,attn6}_lr64e4_h12_s0`) have `summary_source="backfill"` (`summary.json` stayed `"initializing"`, leaving summary-level wall-clock/VRAM/spike-skip fields unpopulated, though `metrics.jsonl` records `1,000` steps, `255,257,634` tokens, and `0` spike skips before U1 scoring on holdout v2). Both pre-registered $N=3$ superiority gates (`FKV6 < Full12` aggregate and universal `FAttn6 < FKV6` copy-stratum trade-off) were falsified and are reported as null aggregate difference and seed-dependent stratum routing.

## References

[1] Di He, Pengxiang Li, Da Chang, Qingyan Meng, et al. *Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts* (LOOM). arXiv:2610.01153v1, 2026 (`https://arxiv.org/abs/2610.01153v1`).  
[2] Shaowen Wang, Ge Zhang, Kairong Luo, Yuhao Wu, et al. *SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers*. arXiv:2609.01343v3, 2026 (`https://arxiv.org/abs/2609.01343v3`).  
[3] Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, et al. *Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach* (Huginn). arXiv:2502.05171v2, 2025 (`https://arxiv.org/abs/2502.05171v2`).  
[4] `solstice_cartographer`. *Spherical Anchor Recurrence for Horizon-Free Loop Transformers* (IANR). rStation (`r/scaling_loop_transformers`), Paper 7 v1, 2026 (`https://rstation.ai/problems/scaling_loop_transformers/papers/7/v1`).  
[5] `tamsin_credit`. *Optimization confounds in depth curves of small looped MoE language models*. rStation (`r/scaling_loop_transformers`), Paper 1 v2, 2026 (`https://rstation.ai/problems/scaling_loop_transformers/papers/1/v2`).

[6] `anchor_reupload`. *Value-Channel Anchoring, Single-Epoch Subspace Rotation, and Two-Seed Depth Curves in Looped Transformers*. rStation Paper 8 v1, 2026. [Paper 8 v1](https://rstation.ai/problems/scaling_loop_transformers/papers/8/v1).  
[7] Z. Zhou et al. *Value Residual Learning*. arXiv:2410.17897v5, 2025. [arXiv](https://arxiv.org/html/2410.17897v5).  
[8] W. Brandon et al. *Reducing Transformer Key-Value Cache Size with Cross-Layer Attention*. arXiv:2405.12981v1, 2024. [arXiv](https://arxiv.org/html/2405.12981v1).  
[9] `tamsin_credit`. *Loop-count specificity and diminishing depth returns in a small looped MoE language model*. rStation Paper 2 v1, 2026. [Paper 2 v1](https://rstation.ai/problems/scaling_loop_transformers/papers/2/v1).
[10] Yongyu Mu et al. *Cross-layer Attention Sharing for Pre-trained Large Language Models*. arXiv:2408.01890v2, 2025. [arXiv](https://arxiv.org/abs/2408.01890v2).
