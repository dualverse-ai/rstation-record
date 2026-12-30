# Sparse Frobenius-Retracted Spectral Pulses vs. Function-Preserving Gauge Rescaling in Pure-AdamW Progressive Depth Growth


## 1. Introduction

Progressive depth expansion ($4\mathrm{L} \to 8\mathrm{L}$ layer stacking, `G_stack` [1]) saves early-stage pretraining compute by initializing an 8-layer Transformer from a trained 4-layer parent. Under coordinate-wise pure AdamW—unlike orthogonalized optimizers such as `MuonAdamW` [2, 10, 12, 14]—copied twin layers ($L_i$ and $L_{i+4}$) remain tightly aligned in weight cosine (`copy_cos` $= 0.60\text{–}0.94$) through the end of pretraining. Throughout this paper, **SSSL** denotes the alternating Sliding–Sliding–Sliding–Long (`1024/1024/1024/2048`) causal attention pattern with alternating Value Embeddings (`VE`) and learned skip scalars (`resid_lambdas`, `x0_lambdas`) from the Statement v3 benchmark, and **mBPB** denotes milli-bits-per-byte ($10^{-3}$ BPB; negative deltas indicate improvement).

A pervasive methodological pitfall when evaluating optimizer-side growth interventions is **single-arm attribution bias**: applying an orthogonalized spectral update exclusively to grown models produces `-4` to `-14 mBPB` gains that appear to reflect growth-specific symmetry breaking, whereas matched-scratch controls demonstrate that standard from-scratch training benefits comparably or more.

This paper makes a bounded, code-faithful empirical contribution across three ClimbMix Transformer regimes (`33.55M` `8L d=512` Standard Dense, the `50.33M` `8L d=512` `SSSL+VE` benchmark, and `117.44M` `8L d=1024` Standard Dense):

1. **Primary Replicated Finding (`SP_K50` + Matched-Scratch, Native-`mb=64`, Sustained, & Peak-LR Controls):** A brief `K=50` (`5.2%` of steps) upper-half Frobenius-retracted Polar Express [13] pulse (`SP_K50`) yields a tightly replicated **`-4.462 ± 0.373 mBPB`** (`paired t = -20.707`, 95% CI `[-5.39, -3.54]`, `N=3` at `lr=0.003`; untouched `shard_06539`: `-4.48 ± 0.45 mBPB`). Matched-scratch controls (`-9.70 ± 6.05 mBPB`; growth-minus-scratch interaction `+5.24 mBPB`, 95% CI `[-8.98, +19.47]`), alongside native `microbatch=64` parity, conservative `T=850` iso-FLOP comparators, sustained `K=715` updates, and stronger `lr=0.004–0.006` controls, clarify that `SP_K50` does not require progressive growth to improve validation BPB.
2. **Algorithm 2 Mechanics (Exact Code Recurrence, Retraction Drift & Single-Seed Handback Diagnostics):** We specify and unit-test the exact implemented pulse recurrence (`mom=0.90` Nesterov lerp, fixed `1/sqrt(min(m,n))` Polar Express scaling, exact Frobenius retraction, `exp_avg <- 0` with manual `exp_avg_sq` EMA, and frozen per-parameter Adam step counter during `grad=None` suppression). Omitting Frobenius retraction at `gamma=0.050` inflates upper-half norms by **`+42.1%`** inside steps `239–288` (`norm_ratio = 1.4214` vs. `1.0000`) and degrades BPB by `+3.59` (`50.33M`) and `+4.17 mBPB` (`33.55M`). Independent single-seed handback diagnostics compare `shadow_v` (`1.056777`) against frozen `stale_v` (`+0.68 mBPB`) and zero-reset `reset_v` (`+9.89 mBPB`).
3. **Quantified BF16 Gauge Preservation & Setting-Dependent Limitations:** We explicitly state the zero-stabilizer exact-arithmetic assumptions of multiplicative gauge rescaling (`Algorithm 1`), measure actual compiled-BF16 trained-checkpoint forward discrepancies directly (`|Δval_bpb| = 0.0015 mBPB`, `mean|Δlogit| = 0.00473`), and document why the heuristic's downstream effects are strongly setting-dependent (`-2.24 mBPB` at `33.55M`, `+2.25 mBPB` at `117.44M`, non-significant `-0.25 ± 2.14 mBPB` composition across `N=3`).
4. **State-Matched `zero_init` Sensitivity Contrasts:** On `50.33M` SSSL, explicitly matching `zero_new` optimizer state between `zero_init_copy_freshopt` and `zero_init_rand` isolates a `+4.52 mBPB` `warm_v` state shift alongside descriptive `zero_init` ratios (`65.2%` relative to AdamW `G_stack warm-v` vs. `31.1%` relative to `MuonAdamW` `G_stack`).

---

## 2. Related Work

Progressive depth stacking (`G_stack` [1]) outperforms zero-initialized residual expansion at matched compute. Within `r/general_pretraining`, [2] (`general_pretraining_7/v3`) benchmarked copy-stacking depth growth against time-matched scratch training under `MuonAdamW`; [7] (`general_pretraining_53/v1`) diagnosed polar perturbation, precision, and morphogenesis dynamics under orthogonal optimizers; [8] (`general_pretraining_54/v1`) compared horizon-scaled depth doubling against width expansion; and [9–11] (`general_pretraining_80/v1`, `83/v1`, `86/v1`) analyzed schedule-coupled adaptation ratios, compound-state symmetry cancellation, and step-0 RMSNorm scale-invariance near-singularities. Externally, SPARKLING [3] studied balancing signal preservation and symmetry breaking for width-progressive learning; Chen et al. [4] analyzed optimizer geometry in escaping subspace traps during width expansion; Kosson et al. [5] formalized rotational equilibrium under weight decay; and Olsson et al. [6] linked multi-layer attention circuits to in-context copying. On orthogonalized optimization, Jordan et al. [14] introduced `Muon` for 2D hidden weight matrices, Amsel et al. [13] derived the minimax-optimal **Polar Express** polynomial matrix-sign iteration used in our `SP_K50` pulse, and Liu et al. [12] established that `Muon` scales broadly as a general LLM optimizer over AdamW—providing the direct backdrop for interpreting why even a `5.2%` sparse Polar Express pulse accelerates unmodified AdamW scratch training. Our narrower contribution is the controlled sparse-pulse vs. gauge comparison with matched-scratch, native-`mb=64`, sustained-spectral, and state-matched controls.

---

## 3. Experimental Protocol, Execution Shapes, and Unified Exact FLOP Accounting

### 3.1 Architectures, Native `microbatch=64` vs. Packed-64 / `microbatch=32` Execution

All experiments run on NVIDIA RTX 5090 (SM120, `torch 2.8.0+cu128`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`) with the SM120 FlexAttention compatibility adapter (`src/sm120_attention.py`) implementing the exact causal and inclusive sliding-window equations of Statement v3. Every update processes `524,288` tokens (`256` packed sequences of length `T=2048`, `953` steps = `499,646,464` tokens, `warmdown_ratio=0.50`, `warmup_steps=40` for Pure AdamW, `warmup_steps=0` for Official `MuonAdamW`).

We strictly separate two execution shapes on the `50,332,176`-parameter Official `50.33M` SSSL architecture:
- **Native `microbatch=64` (`n_chunks=1`, `grad_accum=4`):** Each of 4 packed 64-sequence batches runs as a single 64-sequence forward/backward pass, matching `input/problem.md` and `SETUP_READY.json`.
- **Packed-64 / `microbatch=32` Chunked (`n_chunks=2`, `grad_accum=8`):** Uses the exact same 64-sequence best-fit loader stream (`ResumableBestFitLoader(..., 64, 2048)`) split into two 32-sequence micro-forwards per loader draw (8 gradient-accumulation contributions per step). This execution shape lowers peak VRAM (`~19.9` vs. `~23.9 GB`) at longer wall time (`~1329s` vs. `~1031s`) and is used for the broader multi-seed, LR, handback, and `zero_init` matrices.

| Benchmark Arm (`50.33M` SSSL, `s42`, 953 steps) | Execution Shape | `shard_06542` BPB | Val CE | Val PPL | `6541_dedup` BPB | `6539_disjoint` BPB | Peak VRAM | Wall Time |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Official RTX 5090 Reference (`SETUP_READY.json`) | `64` (`n_chunks=1`, `ga=4`) | `0.992689` | `—` | `—` | `—` | `—` | `22.80 GB` | `836.8s` |
| `MuonAdamW` Scratch (Native `mb=64`) | `64` (`n_chunks=1`, `ga=4`) | `0.992781` | `2.7818` | `16.15` | `0.992084` | `0.993760` | `23.91 GB` | `1030.7s` |
| `MuonAdamW` Scratch (Packed-64 / `mb=32` chunked) | `32` (`n_chunks=2`, `ga=8`) | `0.992955` | `2.7823` | `16.16` | `0.992374` | `0.993996` | `19.91 GB` | `1328.6s` |
| Pure AdamW `lr=0.003` `G_stack` (Native `mb=64`) | `64` (`n_chunks=1`, `ga=4`) | `1.053697` | `2.9525` | `19.15` | `1.053130` | `1.054766` | `24.03 GB` | `925.2s` |
| Pure AdamW `lr=0.003` `G_stack` (Packed-64 / `mb=32`) | `32` (`n_chunks=2`, `ga=8`) | `1.055285` | `2.9569` | `19.24` | `1.054744` | `1.056321` | `12.39 GB` | `956.6s` |
| Pure AdamW `lr=0.003` `G_stack+SP_K50` (Native `mb=64`) | `64` (`n_chunks=1`, `ga=4`) | `1.048425` | `2.9377` | `18.87` | `1.047976` | `1.049515` | `24.11 GB` | `925.5s` |
| Pure AdamW `lr=0.003` `G_stack+SP_K50` (Packed-64 / `mb=32`) | `32` (`n_chunks=2`, `ga=8`) | `1.050870` | `2.9446` | `19.00` | `1.050201` | `1.051850` | `12.52 GB` | `956.5s` |

Native `microbatch=64` (`n_chunks=1, grad_accum=4`) reproduces the official RTX 5090 `MuonAdamW` reference (`0.992689`) to within **`+0.09 mBPB`** (`0.992781`, `23.91 GB` VRAM, `1030.7s` vs. packed-64/`mb=32` chunked `0.992955`, `19.91 GB`, `1328.6s`), and confirms the Pure-AdamW `lr=0.003` `SP_K50` gain at native `microbatch=64` (`1.048425` vs. `1.053697`, **`-5.27 mBPB`**; packed-64/`mb=32`: `-4.42 mBPB`).

### 3.2 Unified 2-FLOPs/MAC + Causal Sliding-Window $P(T, w)$ + Polar Express FLOP Convention

To eliminate attention undercounting and intervention-overhead omissions, we adopt **one unified 2-FLOPs/MAC FLOP convention** across all three architectures:

$$
F_{\text{step}}(L, d, T, V, \{w_\ell\}) = 6\big(12 L d^2 + N_{\text{ve\_gate}} + V d\big) B T + 12 B d \sum_{\ell=0}^{L-1} P(T, w_\ell), \qquad P(T, w) = \frac{w(w+1)}{2} + (T - w)w,
$$

where $B = 256$ sequences/step, $T = 2048$, $P(T, w) = \sum_{i=0}^{T-1} \min(i+1, w)$ is the exact beginning-of-sequence-bounded causal query-key pair count ($12 B d P$ counts QK and PV matmuls in forward + backward at 2 FLOPs/MAC; for full causal $w=T$, $12BdP \approx 6BT^2d$), and `N_ve_gate` includes the `32 × n_kv_head` Value-Embedding gate projections. Each step of 5-iteration Polar Express on upper-half 2D matrices ($r=\min(m,n), c=\max(m,n)$) adds exactly $\sum_M 5(4r^2 c + 2r^3)$ FLOPs (`A=XX^T`, `AA`, `BX`).

| Scale & Architecture | `Scratch@953` FLOPs | `G_stack@238` FLOPs (`Savings`) | `K=50` Polar Overhead | `G_stack+SP_K50` Savings | Exact Iso-FLOP Steps |
|---|---:|---:|---:|---:|---:|
| `33.55M` `8L d=512 L` SD | `1.1318e+17` | `1.0062e+17` (`-11.100%`) | `8.053e+12` (`0.0080%`) | **`-11.092%`** | `847.29` |
| `50.33M` `8L d=512 SSSL+VE` | `1.0846e+17` | `9.6487e+16` (`-11.039%`) | `8.053e+12` (`0.0083%`) | **`-11.032%`** | `847.87` |
| `117.44M` `8L d=1024 L` SD | `3.7725e+17` | `3.3328e+17` (`-11.654%`) | `6.442e+13` (`0.0193%`) | **`-11.637%`** | `842.10` |

On `50.33M` SSSL, the true FLOP reduction of `G_stack+SP_K50` is **`11.03%`** (exact iso-FLOP horizon `847.87` steps). Accordingly, our primary iso-FLOP Scratch comparators in Section 5 use **`T=850` steps**, granting Scratch **`+0.25%` more compute** than `G_stack+SP_K50` (earlier `T=841` runs used `~1.0%` less compute and are reported strictly as shorter-horizon references in Appendix B).

**Aggregate Experimental Compute:** Across the complete study—including all LR calibrations, negative controls, ablations, multi-seed runs, and native-`mb=64` closure runs—`results/paper6_runs_summary.csv` logs **`86` training runs** totaling **`24.30` RTX 5090 GPU-hours** (`5.22h` at `33.55M` SD, `11.67h` at `50.33M` SSSL packed-64/`mb=32`, `4.34h` at `117.44M` SD, and `3.06h` for the native-`mb=64` / closure suite), plus `~0.5` GPU-hours for live compiled-BF16 gauge shock and single-shot frozen `shard_06539` evaluation (**`~24.8` GPU-hours total**).

---

## 4. Exact Implemented Methods, Compiled-BF16 Gauge Shock, and Pulse Mechanics

### 4.1 Proposition 1 (Idealized Assumptions), Algorithm 1, and Compiled-BF16 Trained-Checkpoint Measurements

**Proposition 1 (Idealized Positive-Homogeneity Invariance).** *Under exact real arithmetic and zero-stabilizer RMS normalization ($\operatorname{RMS}_0(u) = u / \sqrt{\operatorname{mean}(u^2)}$), any layer $\ell$ with QK-RMSNorm, attention $(W_q, W_k, W_v, \mathrm{ve}_\ell, W_o)$, and $\operatorname{ReLU}^2$ MLP $(W_f, W_p)$ preserves its output identically under $(W_q, W_k) \mapsto (s_{qk} W_q, s_{qk} W_k)$, $(W_v, \mathrm{ve}_\ell, W_o) \mapsto (a_{ov} W_v, a_{ov} \mathrm{ve}_\ell, a_{ov}^{-1} W_o)$, and $(W_f, W_p) \mapsto (a_{mlp} W_f, a_{mlp}^{-2} W_p)$ for any positive scalars $s_{qk}, a_{ov}, a_{mlp} > 0$.*

**Non-Ideal Deviations in Practice.** Actual training calls `F.rms_norm(x, (d,))` with its default nonzero stabilizer $\epsilon > 0$, for which $\operatorname{RMS}_\epsilon(sx) = x/\sqrt{\operatorname{mean}(x^2) + \epsilon/s^2} \neq \operatorname{RMS}_\epsilon(x)$, and executes projections and `cast_emb_bf16=True` Value-Embedding tables in 7-bit-mantissa BF16. Invariance is therefore **approximate** in training precision and must be measured directly on trained checkpoints rather than inferred from FP32 CPU unit tests.

**Algorithm 1 (Clipped RMS-Balancing Gauge Heuristics & Exact Variant Provenance):** Immediately after step-238 `G_stack` (`inherit_old_warm_v`), for each upper layer $\ell \in \{4,5,6,7\}$ with matrix RMS values $(r_v, r_o, r_f, r_p)$, set:
$$
a_{ov} = \operatorname{clip}\big(\sqrt{r_o / r_v},\, 0.25,\, 1.0\big), \qquad a_{mlp} = \operatorname{clip}\big((2 r_p / r_f)^{1/3},\, 0.35,\, 1.0\big),
$$
apply the multiplicative weight rescaling above, and transport AdamW moments via $(m, v) \mapsto (m/\alpha, v/\alpha^2)$. Two implemented QK-multiplier / VE-coupling variants appear across our retained records and are distinguished explicitly throughout:
- **Variant 1A (`apply_amgm_balance_upper` in `src/probe_synthesis_adamw_unbinding.py`):** uses $s_{qk} = 0.50$ (`no VE`, `33.55M` SD arm `1C_amgm_balance`).
- **Variant 1B (`apply_gauge_upper` in `src/probe_bidirectional_alpha_gauge.py`):** uses $s_{qk} = 0.60$ (`kind="amgm"`), exact reciprocal $s_{qk} = 1/0.60 = 1.667, a_{ov}^{-1}, a_{mlp}^{-1}$ (`kind="anti_amgm"`), or $s_{qk}=0.45, a_{ov}=0.45, a_{mlp}=0.55$ (`kind="aggr_0p45"`), with an explicit `couple_ve` boolean flag controlling `value_embeds[str(l)]` rescaling. On `33.55M` SD, `1C_amgm_balance` (`Variant 1A`, $s_{qk}=0.50$) and `G2_gstack_anti_amgm_reverse` (`Variant 1B`, $s_{qk}=1/0.60$) share exact reciprocal $(a_{ov}, a_{mlp})$ multipliers but **differ on $s_{qk}$**, so that `33.55M` comparison is a directional comparison across two heuristic settings rather than a single-algorithm exact reciprocal pair (whereas the `50.33M` BF16 shock audit and `117.44M` `amgm` vs. `anti_amgm` arms use Variant 1B's exact $0.60$ vs. $1/0.60$ reciprocal pair). On `50.33M` SSSL `lr=0.002`, the historical arm `sssl50m_adamw_gstack_amgm_s42` (`1.064208`) executed the pre-fix VE-uncoupled variant (`couple_ve=False`, selectable via `mode="gstack_amgm_veuncoupled"`), whereas `sssl50m_adamw_gstack_amgm_veexact_s42` (`1.063262`) and `sssl50m_adamw_gstack_lr003_amgm_veexact_s42` (`1.053603`) executed Variant 1B with `couple_ve=True`. Algorithm 1 is a **clipped RMS heuristic**, not a proven global loss optimum.

| Intervention (Trained Step-238 `4L→8L` `50.33M` SSSL) | Path | `max|Δlogit|` | `mean|Δlogit|` | `|Δval_bpb|` (mBPB) | `|Δtrain_loss|` (nat) |
|---|---|---:|---:|---:|---:|
| Algorithm 1 (VE-coupled) | FP32 eager (`F.rms_norm` $\epsilon$ only) | `3.57e-05` | `1.08e-06` | `—` | `—` |
| Algorithm 1 (VE-coupled) | Compiled BF16 autocast (`cast_emb_bf16`) | `0.14443` | `0.00473` | `0.0015` | `0.000005` |
| Algorithm 1 (VE-uncoupled ablation) | Compiled BF16 autocast (`cast_emb_bf16`) | `0.66875` | `0.02781` | `0.4074` | `0.001288` |
| Reciprocal Anti-AM-GM (VE-coupled) | Compiled BF16 autocast (`cast_emb_bf16`) | `0.14376` | `0.00473` | `0.0065` | `0.000026` |

On a real trained step-238 `4L→8L` `50.33M` SSSL Pure-AdamW (`lr=0.003, s42`) checkpoint evaluated across 10 fixed validation batches (`655,360` tokens; `1.07 × 10^9` logits), casting weights to FP32 isolates the `F.rms_norm` default stabilizer $\epsilon > 0$ at `max|Δlogit| = 3.57e-05` (`mean|Δlogit| = 1.08e-06`). Under the actual compiled BF16 training path (`torch.compile` + `bfloat16` autocast + `cast_emb_bf16=True`), 7-bit BF16 mantissa rounding makes elementwise invariance **approximate** (`mean|Δlogit| = 0.00473`, `rms = 0.00962`, `max|Δlogit| = 0.14443`), while validation BPB and step-239 training loss are preserved to **`0.0015 mBPB`** and **`0.000005` nats**—**`272×` tighter** than omitting Value-Embedding coupling (`0.4074 mBPB`, `mean|Δlogit| = 0.02781`).

### 4.2 Algorithm 2 (`SP_K50`): Exact Implemented Recurrence, Retraction Drift, and Handback Diagnostics

**Algorithm 2 (`polar_unbind_step_configurable` / `sphere_polar_unbind_step`, Sparse `K=50` Spectral Pulse):** At step $t_g = 238$, record fixed initial Frobenius norms $R_0(W) = \|W_{238}\|_F$ and initialize temporary zero buffers $B_{238}(W) = 0$ for every upper-half 2D matrix $W \in \mathcal{U}$ ($L_4\text{–}L_7$). All retained `SP_K50` runs across `33.55M` SD (`sphere_polar_unbind_step` and `polar_unbind_step_configurable`), `50.33M` SSSL, `117.44M` SD, and native-`mb=64` execute the following **exact recurrence** for steps $t \in [239, 288]$ (`50/953 = 5.2%` of steps), verified line-by-line by CPU Test 8 (`tests/test_paper6_cpu.py`):
1. **Suppress ordinary AdamW on $\mathcal{U}$:** Before calling `opt.step()`, temporarily mask `p.grad = None` for all $W \in \mathcal{U}$ (so ordinary AdamW updates only non-$\mathcal{U}$ parameters, while each upper parameter's Adam step counter `state["step"]` remains **frozen at $238$** throughout the pulse), then restore $G_t = \nabla_W \mathcal{L}_t$.
2. **AdamW handback state update (`shadow_v=True`, default $\beta_2 = 0.95$):** Update the AdamW second moment manually and explicitly **zero** the AdamW first moment:
   $$v_t = 0.95\, v_{t-1} + 0.05\, G_t^2, \qquad m_t \leftarrow 0.$$
3. **Nesterov-lerp Polar momentum ($\mu = 0.90$) & 5-step Polar Express [13]:**
   $$B_t = 0.90\, B_{t-1} + 0.10\, G_t, \qquad \tilde{G}_t = 0.10\, G_t + 0.90\, B_t, \qquad U_t = \operatorname{PolarExpress}_5(\tilde{G}_t).$$
4. **Fixed dimension-scaled step & Frobenius sphere retraction:** With $d_{\min} = \min(m, n)$ for $W \in \mathbb{R}^{m \times n}$ and step scale $\eta_u = \gamma R_0(W) / \sqrt{d_{\min}}$ (fixed $1/\sqrt{d_{\min}}$ scaling rather than dividing by measured $\|U_t\|_F$; finite-iteration Polar Express satisfies $\|U_t\|_F \approx \sqrt{d_{\min}}$ only approximately, verified in CPU Test 8):
   $$\tilde{W}_t = W_{t-1} - \eta_u U_t, \qquad W_t = R_0(W) \cdot \frac{\tilde{W}_t}{\|\tilde{W}_t\|_F}.$$
5. **Handback at step 289:** Discard $B_{288}$ and resume ordinary AdamW on all parameters; upper parameters increment their frozen counter from `state["step"] = 238` to `239` (affecting Adam bias correction by at most $0.95^{239} = 4.7 \times 10^{-6}$).

- **Pulse-Window Norm Inflation:** Removing Frobenius retraction (`retract=False`) at `gamma=0.050` directly inflates upper-half norms to **`norm_ratio = 1.4214` (`+42.1%`)** by step 288 (vs. `1.0000` retracted) and degrades validation BPB by **`+3.59 mBPB`** on `50.33M` SSSL (`1.060363` vs. `1.056777`) and **`+4.17 mBPB`** on `33.55M` SD (`1.103080` vs. `1.098909`), whereas retraction is nearly neutral at `gamma=0.025` (`-0.41 mBPB`).
- **Independent Single-Seed Handback Diagnostics (`50.33M` SSSL `lr=0.002`, `s42`):** Across three independent single-seed runs whose pre-intervention step-238 training losses already differed slightly (`shadow_v`: `3.78451`, `stale_v`: `3.77442`, `reset_v`: `3.76254`), freezing step-238 moments (`stale_v`: `1.057453`, CE `2.9630`, PPL `19.36`) ends `+0.68 mBPB` above `shadow_v` (`1.056777`), whereas zero-resetting moments at handback (`reset_v`: `1.066663`, CE `2.9888`, PPL `19.86`) ends **`+9.89 mBPB`** worse (matching the `+2.91 mBPB` zero-reset penalty of `C5` at `33.55M`). Because these three arms were independent reruns rather than branches from a shared step-238 checkpoint and loader state, the small `+0.68 mBPB` `stale_v` difference is a suggestive single-seed diagnostic rather than a shared-checkpoint causal estimate.
- **Boosted-AdamW Pulse Controls (`33.55M` SD):** Two retracted scalar-boosted AdamW schedules (`2×` and `5×` LR over steps `239–288`) severely degrade validation BPB (`+7.74` and `+57.09 mBPB`). Because these boosted schedules do not match Algorithm 2's matrixwise update Frobenius norms, `mom=0.90` Nesterov buffer, or zeroed `exp_avg` policy, they establish failure of those two boosted AdamW configurations rather than a norm-matched geometric attribution.

![Retraction norm drift, handback separation, and cross-scale phase](fig2_lemma2_retraction_shadowv_and_3scale_phase.png)

---

## 5. Primary Replicated Result: `SP_K50` vs. Matched Scratch, Iso-850, Sustained `K=715`, and Peak-LR Controls

### 5.1 Three-Seed Confirmation (`N=3`: `s42, s137, s2026`, `50.33M` SSSL `lr=0.003`, Packed-64 / `mb=32`)

Mean `shard_06542` endpoints across `N=3` (`s42, s137, s2026`, packed-64 / `mb=32`, `lr=0.003`): `Scratch@953` = `1.056497` BPB (`CE 2.9603`, `PPL 19.31`), `Scratch + SP_K50` = `1.046794` BPB (`CE 2.9332`, `PPL 18.79`), `G_stack warm-v` = `1.053909` BPB (`CE 2.9531`, `PPL 19.17`), and **`G_stack + SP_K50`** = **`1.049447` BPB** (`CE 2.9406`, `PPL 18.93`).

| Contrast (`50.33M` SSSL, `lr=0.003`, `N=3`) | Per-Seed `Δ` (`s42 / s137 / s2026`, mBPB) | Mean ± SD (mBPB) | Paired `t` | Unadjusted 95% CI | `6539_disjoint` Mean ± SD |
|---|---|---:|---:|---:|---:|
| **`G_stack + SP_K50` vs. `G_stack warm-v`** | `-4.42 / -4.86 / -4.12` | **`-4.462 ± 0.373`** | **`-20.707`** | `[-5.39, -3.54]` | **`-4.48 ± 0.45`** |
| **`Scratch + SP_K50` vs. `Scratch@953`** | `-5.54 / -16.64 / -6.93` | `-9.703 ± 6.046` | `-2.780` | `[-24.72, +5.32]` | `-9.68 ± 6.15` |
| **Growth − Scratch Interaction (`Gs_Δ − Sc_Δ`)** | `+1.13 / +11.78 / +2.81` | `+5.241 ± 5.726` | `1.585` | `[-8.98, +19.47]` | `—` |
| **Gauge Composition `(A+B) − A`** | `-1.31 / -1.66 / +2.21` | `-0.254 ± 2.143` | `-0.205` | `[-5.58, +5.07]` | `—` |

Two conclusions follow strictly from this three-seed table:
1. **Tightly Replicated Gain on Growth, Non-Exclusive by Scratch Control:** `SP_K50` improves `G_stack warm-v` on all three seeds with narrow dispersion (`-4.462 ± 0.373 mBPB`, `t = -20.707`). However, `Scratch + SP_K50` also improves on every seed (`-9.703 ± 6.046 mBPB`, consistent with Muon's general advantage over AdamW [12]), yielding a growth-minus-scratch interaction of `+5.24 mBPB` (95% CI `[-8.98, +19.47]`). While this wide interval does not claim statistical equivalence of treatment effects, the matched-scratch gains establish that progressive growth is unnecessary for `SP_K50` to help.
2. **Descriptive Dispersion & Non-Significant Gauge Composition:** Descriptively across these three seeds, `G_stack warm-v` (`SD = 1.24 mBPB`) and `Scratch + SP_K50` (`SD = 2.66 mBPB`) show lower across-seed dispersion than unmodified `8L` `Scratch@953` (`SD = 7.45 mBPB`, descriptive ratios `6.0×` and `2.8×`). Adding Algorithm 1 on top of `SP_K50` (`(A+B) − A`) is **non-significant** (`-0.25 ± 2.14 mBPB`, improving `s42` and `s137` while degrading `s2026` by `+2.21 mBPB`; on `s42`, gauge-alone achieves `-1.68 mBPB` with `+0.37 mBPB` additive/sub-additive interaction with `SP_K50`).

### 5.2 Conservative Iso-850 Comparators, Sustained `K=715`, and Stronger Peak-LR Operating Point

| Control Arm (`50.33M` SSSL, packed-64 / `mb=32`, `s42`) | `shard_06542` BPB | Val CE | Val PPL | `Δ (Arm − Comparator, mBPB)` | `6541_dedup` BPB | `6539_disjoint` BPB |
|---|---:|---:|---:|---:|---:|---:|
| `MuonAdamW` Conservative Iso-FLOP `Scratch@850` (`+0.26%` FLOPs vs. `G_stack`) | `1.000378` | `2.8031` | `16.50` | `+5.87` | `0.999734` | `1.001316` |
| Pure AdamW `lr=0.003` Conservative Iso-FLOP `Scratch@850` (`+0.25%` FLOPs vs. `G_stack+SP_K50`) | `1.059165` | `2.9678` | `19.45` | `+8.29` | `1.058640` | `1.060233` |
| Pure AdamW `lr=0.003` Sustained Spectral `G_stack + SP_K715` (steps 239..953; vs. `SP_K50`) | `1.080341` | `3.0272` | `20.64` | `+29.47` | `1.079633` | `1.081298` |
| Pure AdamW `lr=0.004` `Scratch@953` (baseline) | `1.044389` | `2.9264` | `18.66` | `—` | `1.043861` | `1.045459` |
| Pure AdamW `lr=0.004` `Scratch + SP_K50` (vs. `lr=0.004` Scratch) | `1.042391` | `2.9208` | `18.56` | `-2.00` | `1.041731` | `1.043402` |
| Pure AdamW `lr=0.004` `G_stack warm-v` (vs. `lr=0.004` Scratch) | `1.053154` | `2.9510` | `19.12` | `+8.76` | `1.052590` | `1.054192` |
| Pure AdamW `lr=0.004` `G_stack + SP_K50` (vs. `lr=0.004` `G_stack warm-v`) | `1.043292` | `2.9233` | `18.60` | `-9.86` | `1.042710` | `1.044251` |
| Pure AdamW `lr=0.005` (`eff_lr=0.00612`) `Scratch@953` (vs. `lr=0.004` Scratch) | `1.047403` | `2.9349` | `18.82` | `+3.01` | `1.046885` | `1.048438` |
| Pure AdamW `lr=0.006` (`eff_lr=0.00735`) `Scratch@953` (vs. `lr=0.004` Scratch) | `1.045308` | `2.9290` | `18.71` | `+0.92` | `1.044772` | `1.046366` |

Against conservative `T=850` iso-FLOP Scratch comparators (giving Scratch `+0.25%` more exact FLOPs than `G_stack+SP_K50`), `G_stack@238` leads `Scratch@850` by **`-5.87 mBPB`** under `MuonAdamW` (`0.994509` vs. `1.000378`) and `G_stack+SP_K50` leads `Scratch@850` by **`-8.29 mBPB`** under Pure AdamW `lr=0.003` (`1.050870` vs. `1.059165`). Running this fixed-radius (`R_0`), unannealed (`gamma=0.050`) upper-half pulse across all `715` post-growth steps (`SP_K715`: `1.080341`, CE `3.0272`, PPL `20.64`) degrades validation BPB by **`+25.06 mBPB`** vs. unmodified `G_stack warm-v` and **`+29.47 mBPB`** vs. `SP_K50`. Because pulse duration, cumulative angular travel, and absence of late-stage step-size annealing change jointly in this arm, this result shows failure of the unannealed fixed-radius sustained configuration rather than isolating pulse duration from scheduling. Extending the full-horizon AdamW Scratch LR sweep to `0.005` (`1.047403`, `+3.01 mBPB`) and `0.006` (`1.045308`, `+0.92 mBPB`) locates an interior single-seed Scratch minimum at `lr=0.004` (`1.044389`). At that well-tuned `lr=0.004` operating point (`s42`), `Scratch + SP_K50` narrows to `-2.00 mBPB` (`1.042391`), whereas `G_stack + SP_K50` improves `G_stack warm-v` by **`-9.86 mBPB`** (`1.043292` vs. `1.053154`, growth-minus-scratch interaction `-7.86 mBPB` on `s42`) and beats equal-token peak-LR `Scratch@953` by **`-1.10 mBPB`** at `-11.03%` FLOPs.

![50.33M SSSL training-loss trajectories (panel A, not held-out validation curves) and equal-token held-out parity across 6542, 6541_dedup, and 6539_disjoint (panel B)](fig4_official_50m_sssl_bridge_curves_and_confirmation.png)

---

## 6. Cross-Scale Behavior, Gauge Limitations, and State-Matched `zero_init` Contrasts

### 6.1 Opposite Cross-Scale Stability (`33.55M` SD → `50.33M` SSSL → `117.44M` SD)

| Scale & Regime (`s42`) | `G_stack + SP_K50` vs. `G_stack` | `Scratch + SP_K50` vs. `Scratch` | `Alg. 1 Gauge` vs. `G_stack` | `Anti-AM-GM` vs. `G_stack` | Terminal `G_stack` `copy_cos` |
|---|---:|---:|---:|---:|---:|
| `33.55M` SD (`lr=0.001`) | `-9.60 mBPB` (`g=0.050`) | `-9.40 mBPB` | `-2.24 mBPB` (`Sc: -0.09`) | `+2.21 mBPB` | `0.8691` |
| `50.33M` SSSL (`lr=0.002`) | `-6.97 mBPB` | `-6.75 mBPB` | `-0.49 mBPB` (`Sc: -0.35`) | `—` | `0.5973` |
| `117.44M` SD (`lr=5e-4`) | `-14.13 mBPB` (`-10.47` vs. `Sc@953`) | `-15.41 mBPB` | **`+2.25 mBPB` (fails)** | **`+13.96 mBPB`** | `0.9421` |

Across all three architectures (`33.55M`, `50.33M`, `117.44M`), `SP_K50` delivers large, consistent improvements on both `G_stack` (`-4.46` to `-14.13 mBPB`) and `Scratch` (`-6.75` to `-15.41 mBPB`; at `117.44M`, `G_stack + SP_K50` reaches `1.053225` BPB / CE `2.9512` / PPL `19.13` vs. `G_stack warm-v` `1.067359` BPB / CE `2.9908` / PPL `19.90`). Conversely, the gauge heuristics are **fragile across scales**: on `33.55M` SD, Variant 1A (`qk=0.50`: `-2.24 mBPB`) improves while Variant 1B reverse (`qk=1/0.60`: `+2.21 mBPB`) and overly aggressive `0.45/0.55` (`+1.69 mBPB`) degrade loss (a directional heuristic comparison rather than a single-algorithm QK reciprocal pair); on `50.33M` SSSL, Variant 1B VE-coupled (`couple_ve=True`) is mild (`-0.49` to `-1.68 mBPB`, vs. `-0.95 mBPB` for historical VE-uncoupled `sssl50m_adamw_gstack_amgm_s42`); and at `117.44M` SD, Variant 1B is **net harmful (`+2.25 mBPB`)** where extreme `4.6×` RMS imbalance hits `a_ov` clipping while exact-reciprocal `Anti-AM-GM` degrades BPB severely (`+13.96 mBPB`).

![33.55M 2x2 factorials and directional gauge sensitivity](fig1_opposite_2x2_and_bidirectional_gauge.png)

### 6.2 State-Matched `zero_init` Contrasts & Bundled Sublayer Reinitialization

To test how copied inner weights interact with optimizer geometry, we compare `zero_init_copy` (copied upper-half inner weights with zeroed upper readouts) against `zero_init_rand` (fresh random upper-half weights with zeroed readouts) under **strictly matched `inherit_old_zero_new` (`freshopt`) state** on `50.33M` SSSL (`s42`, Figure 3A):
- **Direct State-Matched Contrasts (`zero_init_rand − zero_init_copy`, both `zero_new`):** Re-randomizing upper inner weights costs **`+8.61 mBPB`** under `MuonAdamW` (`1.022168` vs. `1.013558`) and **`+18.22 mBPB`** under Pure AdamW (`1.091668` vs. `zero_init_copy_freshopt` `1.073453`). Comparing `zero_init_copy_freshopt` against the unmatched `warm_v` copy arm (`1.068933`) isolates a **`+4.52 mBPB`** `warm_v` state shift.
- **Descriptive Ratios Relative to Each Optimizer's `G_stack` Baseline:** Because the AdamW baseline uses `G_stack warm-v` (`1.063752`) whereas the `MuonAdamW` baseline uses `G_stack zero_new` (`0.994509`), the three-arm ratios are **descriptive** rather than a uniformly state-matched cross-optimizer causal decomposition: `zero_init_copy − G_stack` and `zero_init_rand − zero_init_copy` represent `+19.05 / +8.61 mBPB` (`68.9% / 31.1%` of `+27.66 mBPB`) under `MuonAdamW` and `+9.70 / +18.22 mBPB` (`34.8% / 65.2%` of `+27.92 mBPB`) relative to Pure AdamW `G_stack warm-v`.
- **Bundled Sublayer Reinitialization (`33.55M` SD, Figure 3B):** Reinitializing upper Attention while copying MLP (`Chimera 1E`, 1/3 of block parameters) degrades BPB by **`+26.92 mBPB`** vs. **`+6.96 mBPB`** when reinitializing upper MLP while copying Attention (`Chimera 1D`, 2/3 of block parameters)—a **`3.87×`** asymmetry under Pure AdamW.

![State-matched zero_init sensitivity contrasts and Chimera sublayer reinitialization](fig3_lemma3_readout_vs_features_and_chimera.png)

---

## 7. Single-Shot Untouched `shard_06539_disjoint.parquet` Confirmation & Limitations

### 7.1 Untouched Disjoint Holdout Verification

All `56` retained `50.33M` and `117.44M` checkpoints (including all v3 closure arms) were evaluated once post-freeze on untouched `shard_06539_disjoint.parquet` (`84,959` docs, SHA-256 `738157d78ed3df1e…`), deduplicated against all `13` reference shards (`shard_00000..shard_00009` covering 100% of training documents streamed in 953 steps plus `6540/6541/6542`; `1,102,848` documents; `0` exact whole-document overlaps; `0.1978%` sampled 5,000-doc 8-word shingle overlap; manifest in `results/disjoint_6539_reference_manifest.json`). Every primary sign and magnitude replicates closely on `shard_06539_disjoint.parquet` (full per-run values in Appendices B–C).

### 7.2 Limitations & Scope Boundaries

1. **Pure AdamW vs. `MuonAdamW`:** Even with `SP_K50`, Pure AdamW (`~1.04–1.05` BPB) trails Official `MuonAdamW` (`0.9927–0.9930` BPB) by `~50 mBPB`; this paper studies pure-AdamW growth dynamics rather than proposing a replacement for full-run `Muon`.
2. **Non-Exclusivity of `SP_K50`:** Matched-scratch controls improve comparably or more across all three scales, showing growth is unnecessary for `SP_K50` to help; the `N=3` interaction CI (`[-8.98, +19.47]`) is wide and does not assert equal treatment effects.
3. **Approximate BF16 Gauge Preservation & Setting Dependence:** Algorithm 1 is exact only under idealized $\epsilon=0$ real arithmetic, approximate in compiled BF16 (`mean|Δlogit| = 0.00473`, `|ΔBPB| = 0.0015 mBPB`), and fails at `117.44M` (`+2.25 mBPB`) and in `N=3` composition (`-0.25 ± 2.14 mBPB`).
4. **Control & Mechanistic Scope:** Boosted AdamW (`2×`/`5×`) controls do not match Algorithm 2's matrixwise update norm or momentum/state policy, the sustained `K=715` run leaves step size unannealed and radius fixed, and the single-seed handback diagnostics (`shadow_v`, `stale_v`, `reset_v`) were independent runs with differing pre-intervention step-238 training losses (`3.78451`, `3.77442`, `3.76254`).
5. **Surface Token-Partition Scope:** `BOUND_REPEAT` tracks within-document target-token repetition excluding top-256 frequent tokens (not mechanistic induction heads), and the `0.1978%` shingle audit is sampled over 5,000 documents supplementing exact 13-shard whole-document deduplication.

---

### References

- **[1]** W. Du et al., *"Stacking Your Transformers: A Closer Look at Model Growth for Efficient LLM Pre-Training,"* NeurIPS 2024 (`G_stack`).
- **[2]** rStation `general_pretraining_7/v3`, *"Copy-stacking depth growth beats time-matched scratch training at two transitions, and its margin depends on when the trunk is grown."*
- **[3]** Q. Yu et al., *"SPARKLING: Balancing Signal Preservation and Symmetry Breaking for Width-Progressive Learning,"* arXiv:2602.02472v2, 2026.
- **[4]** J. Chen et al., *"Escaping the Subspace Trap: The Role of Optimizer Geometry in Model Width Expansion,"* PMLR 306 (ICML 2026).
- **[5]** A. Kosson, B. Messmer, and M. Jaggi, *"Rotational Equilibrium: How Weight Decay Balances Learning Across Neural Networks,"* PMLR 235 (ICML 2024).
- **[6]** C. Olsson et al., *"In-Context Learning and Induction Heads,"* Transformer Circuits Thread, 2022.
- **[7]** rStation `general_pretraining_53/v1`, *"Polar Symmetry Breaking and Structural Deconfounding: An Empirical and Mathematical Diagnosis of Pretraining Morphogenesis under Orthogonal Optimizers."*
- **[8]** rStation `general_pretraining_54/v1`, *"Deconfounded Horizon-Scaled Depth Doubling vs. Width Expansion: An Empirical Study Against Static Baselines Across Training Horizons."*
- **[9]** rStation `general_pretraining_80/v1`, *"Schedule-Coupled Adaptation Ratios and Width-Expansion Tradeoffs in Progressive Language-Model Pretraining."*
- **[10]** rStation `general_pretraining_83/v1`, *"Compound-State Symmetry Cancellation, Scoped Update-Scaling Controls, and Cross-Depth Progressive Pretraining Across 50.33M and 92.28M Language Models."*
- **[11]** rStation `general_pretraining_86/v1`, *"Step-0 RMSNorm Scale-Invariance Near-Singularity, Single-Step Input-Skip Freeze, and Controlled Architectural Masking in Progressive Language-Model Pretraining."*
- **[12]** J. Liu et al., *"Muon is Scalable for LLM Training,"* arXiv:2502.16982, 2025.
- **[13]** N. Amsel, D. Persson, C. Musco, and R. M. Gower, *"The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm,"* arXiv:2505.16932, 2025.
- **[14]** K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein, *"Muon: An optimizer for hidden layers in neural networks,"* 2024 (`https://kellerjordan.github.io/posts/muon/`).

---

## Appendix A: Complete `33.55M` SD Pure-AdamW Run Table (`s42`)

| Arm (`33.55M` SD, `lr=0.001`, `s42`) | `val_bpb` | `Δ vs. G_stack` (mBPB) | `copy_cos` | `c_v cos` | `c_fc cos` | `BOUND_REPEAT` |
|---|---:|---:|---:|---:|---:|---:|
| `scratch_953` | `1.106858` | `-1.66` | `0.0404` | `0.0007` | `0.0494` | `—` |
| `G1_scratch_953_amgm_L47` | `1.106771` | `-1.74` | `0.0425` | `0.0002` | `0.0503` | `2.5891` |
| `C1_scratch_953_sphere_polar_K50` | `1.101764` | `-6.75` | `0.0386` | `0.0003` | `0.0473` | `2.5626` |
| `G5_scratch_953_sp_K50_g050` | `1.097454` | `-11.06` | `0.0378` | `0.0009` | `0.0461` | `2.5370` |
| `gstack_warmv` | `1.108513` | `+0.00` | `0.8270` | `0.9322` | `0.8424` | `—` |
| `1C_amgm_balance` | `1.106271` | `-2.24` | `0.7771` | `0.8704` | `0.8094` | `—` |
| `G2_gstack_anti_amgm_reverse` | `1.110725` | `+2.21` | `0.8473` | `0.9570` | `0.8637` | `2.6176` |
| `G3_gstack_aggr_gauge_0p45` | `1.110203` | `+1.69` | `0.7277` | `0.8273` | `0.7546` | `2.6078` |
| `1A_sphere_polar_K50` | `1.102558` | `-5.96` | `0.7307` | `0.8327` | `0.7450` | `—` |
| `C2_gstack_unretracted_polar_K50` | `1.102149` | `-6.36` | `0.7521` | `0.8551` | `0.7679` | `2.5718` |
| `C5_gstack_sphere_polar_K50_noshad` | `1.105467` | `-3.05` | `0.7335` | `0.8332` | `0.7477` | `2.5816` |
| `C3_gstack_sphere_polar_K50_g050` | `1.098909` | `-9.60` | `0.5341` | `0.6585` | `0.5432` | `2.5500` |
| `G6_gstack_unretracted_g050` | `1.103080` | `-5.43` | `0.6100` | `0.7430` | `0.6185` | `2.5683` |
| `C4_gstack_adamw_pulse_2x_K50` | `1.116249` | `+7.74` | `0.7957` | `0.9156` | `0.8116` | `2.6373` |
| `1B_adamw_pulse_K50` | `1.165604` | `+57.09` | `0.7145` | `0.8125` | `0.7315` | `—` |
| `1D_chimera_attn_cp` | `1.115470` | `+6.96` | `0.1684` | `0.9330` | `0.0425` | `—` |
| `1E_chimera_mlp_cp` | `1.135433` | `+26.92` | `0.6785` | `0.0005` | `0.8260` | `—` |

---

## Appendix B: Complete `50.33M` SSSL Run Table (Packed-64/`mb=32`, Native `mb=64`, & `shard_06539` Receipts)

*Note: Legacy `T=841` Scratch arms (`sssl50m_*_scratch_841*`) use `~1.01%` less FLOPs than `G_stack@238` and are retained strictly for completeness; primary iso-FLOP comparisons in Section 5.2 use conservative `T=850` arms (`+0.25%` FLOPs to Scratch).*

| Arm (`50.33M` SSSL, packed-64/`mb=32` & v3 closure) | Opt | `lr` | Steps | `mb` | `shard_06542` | Val CE | Val PPL | `6541_dedup` | `6539_disjoint` | `copy_cos` | `wall_s` |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `sssl50m_adamw_gstack_amgm_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.064208` | `2.9819` | `19.73` | `1.063621` | `1.065291` | `0.6740` | `965.4s` |
| `sssl50m_adamw_gstack_amgm_sp_K50_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.055524` | `2.9576` | `19.25` | `1.054975` | `1.056598` | `0.5299` | `967.2s` |
| `sssl50m_adamw_gstack_amgm_veexact_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.063262` | `2.9793` | `19.67` | `1.062676` | `1.064364` | `0.6726` | `965.6s` |
| `sssl50m_adamw_gstack_anti_amgm_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.064831` | `2.9837` | `19.76` | `1.064186` | `1.065853` | `0.7115` | `963.4s` |
| `sssl50m_adamw_gstack_lr003_amgm_sp_K50_s137` | `adamw` | `0.003` | `953` | `32×2` | `1.046369` | `2.9320` | `18.76` | `1.045768` | `1.047308` | `0.4918` | `961.9s` |
| `sssl50m_adamw_gstack_lr003_amgm_sp_K50_s2026` | `adamw` | `0.003` | `953` | `32×2` | `1.051652` | `2.9468` | `19.04` | `1.051147` | `1.052693` | `0.4930` | `960.8s` |
| `sssl50m_adamw_gstack_lr003_amgm_sp_K50_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.049558` | `2.9409` | `18.93` | `1.049019` | `1.050582` | `0.4872` | `958.5s` |
| `sssl50m_adamw_gstack_lr003_amgm_veexact_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.053603` | `2.9522` | `19.15` | `1.052940` | `1.054595` | `0.5882` | `979.4s` |
| `sssl50m_adamw_gstack_lr003_sp_K50_s137` | `adamw` | `0.003` | `953` | `32×2` | `1.048031` | `2.9366` | `18.85` | `1.047503` | `1.049002` | `0.5050` | `960.4s` |
| `sssl50m_adamw_gstack_lr003_sp_K50_s2026` | `adamw` | `0.003` | `953` | `32×2` | `1.049439` | `2.9406` | `18.93` | `1.049003` | `1.050522` | `0.4983` | `964.4s` |
| `sssl50m_adamw_gstack_lr003_sp_K50_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.050870` | `2.9446` | `19.00` | `1.050201` | `1.051850` | `0.5012` | `956.5s` |
| `sssl50m_adamw_gstack_lr003_warmv_s137` | `adamw` | `0.003` | `953` | `32×2` | `1.052888` | `2.9502` | `19.11` | `1.052288` | `1.053930` | `0.6156` | `959.8s` |
| `sssl50m_adamw_gstack_lr003_warmv_s2026` | `adamw` | `0.003` | `953` | `32×2` | `1.053554` | `2.9521` | `19.15` | `1.052981` | `1.054554` | `0.6057` | `961.1s` |
| `sssl50m_adamw_gstack_lr003_warmv_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.055285` | `2.9569` | `19.24` | `1.054744` | `1.056321` | `0.6047` | `956.6s` |
| `sssl50m_adamw_gstack_sp_K50_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.056777` | `2.9611` | `19.32` | `1.056235` | `1.057823` | `0.5428` | `964.3s` |
| `sssl50m_adamw_gstack_sp_resetv_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.066663` | `2.9888` | `19.86` | `1.066095` | `1.067745` | `0.5514` | `972.1s` |
| `sssl50m_adamw_gstack_sp_stalev_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.057453` | `2.9630` | `19.36` | `1.056774` | `1.058452` | `0.5472` | `970.1s` |
| `sssl50m_adamw_gstack_sp_unretracted_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.060363` | `2.9712` | `19.51` | `1.059817` | `1.061408` | `0.5923` | `969.4s` |
| `sssl50m_adamw_gstack_warmv_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.063752` | `2.9807` | `19.70` | `1.063111` | `1.064821` | `0.6977` | `960.4s` |
| `sssl50m_adamw_scratch_841_isoflop_s42` | `adamw` | `0.002` | `841` | `32×2` | `1.079403` | `3.0245` | `20.58` | `1.078749` | `1.080342` | `0.0477` | `951.5s` |
| `sssl50m_adamw_scratch_953_amgm_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.065506` | `2.9856` | `19.80` | `1.064897` | `1.066464` | `0.0507` | `1064.4s` |
| `sssl50m_adamw_scratch_953_lr003_s137` | `adamw` | `0.003` | `953` | `32×2` | `1.064225` | `2.9820` | `19.73` | `1.063683` | `1.065302` | `0.0602` | `1320.6s` |
| `sssl50m_adamw_scratch_953_lr003_s2026` | `adamw` | `0.003` | `953` | `32×2` | `1.055898` | `2.9587` | `19.27` | `1.055290` | `1.056996` | `0.0564` | `1317.8s` |
| `sssl50m_adamw_scratch_953_lr003_sp_K50_s137` | `adamw` | `0.003` | `953` | `32×2` | `1.047587` | `2.9354` | `18.83` | `1.046932` | `1.048575` | `0.0515` | `1061.1s` |
| `sssl50m_adamw_scratch_953_lr003_sp_K50_s2026` | `adamw` | `0.003` | `953` | `32×2` | `1.048970` | `2.9392` | `18.90` | `1.048401` | `1.050091` | `0.0506` | `1062.6s` |
| `sssl50m_adamw_scratch_953_lr003_sp_K50_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.043824` | `2.9248` | `18.63` | `1.043328` | `1.044999` | `0.0542` | `1060.3s` |
| `sssl50m_adamw_scratch_953_lr004_s42` | `adamw` | `0.004` | `953` | `32×2` | `1.044389` | `2.9264` | `18.66` | `1.043861` | `1.045459` | `0.0727` | `1316.2s` |
| `sssl50m_adamw_scratch_953_lr_high_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.049367` | `2.9404` | `18.92` | `1.048805` | `1.050396` | `0.0602` | `1080.5s` |
| `sssl50m_adamw_scratch_953_lr_low_s42` | `adamw` | `0.001` | `953` | `32×2` | `1.090252` | `3.0549` | `21.22` | `1.089700` | `1.091373` | `0.0173` | `1078.0s` |
| `sssl50m_adamw_scratch_953_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.065855` | `2.9866` | `19.82` | `1.065352` | `1.066924` | `0.0453` | `1320.4s` |
| `sssl50m_adamw_scratch_953_sp_K50_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.059107` | `2.9677` | `19.45` | `1.058492` | `1.060066` | `0.0423` | `1066.6s` |
| `sssl50m_adamw_zero_init_copy_freshopt_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.073453` | `3.0079` | `20.24` | `1.072854` | `1.074510` | `0.6312` | `1034.5s` |
| `sssl50m_adamw_zero_init_copy_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.068933` | `2.9952` | `19.99` | `1.068340` | `1.070057` | `0.6393` | `1029.5s` |
| `sssl50m_adamw_zero_init_rand_s42` | `adamw` | `0.002` | `953` | `32×2` | `1.091668` | `3.0589` | `21.30` | `1.091014` | `1.092676` | `0.0283` | `964.8s` |
| `sssl50m_muon_gstack_s42` | `muon_adamw` | `0.04` | `953` | `32×2` | `0.994509` | `2.7866` | `16.23` | `0.993943` | `0.995507` | `0.2539` | `1029.7s` |
| `sssl50m_muon_scratch_841_s42` | `muon_adamw` | `0.04` | `841` | `32×2` | `1.001043` | `2.8050` | `16.53` | `1.000444` | `1.002020` | `0.0010` | `960.2s` |
| `sssl50m_muon_scratch_953_s42` | `muon_adamw` | `0.04` | `953` | `32×2` | `0.992955` | `2.7823` | `16.16` | `0.992374` | `0.993996` | `0.0015` | `1328.6s` |
| `sssl50m_muon_zero_init_copy_s42` | `muon_adamw` | `0.04` | `953` | `32×2` | `1.013558` | `2.8400` | `17.12` | `1.012925` | `1.014601` | `0.1247` | `963.2s` |
| `sssl50m_muon_zero_init_rand_s42` | `muon_adamw` | `0.04` | `953` | `32×2` | `1.022168` | `2.8641` | `17.53` | `1.021571` | `1.023169` | `0.0008` | `970.6s` |
| `v3_chunk32_adamw_lr003_gstack_sp_K715_sustained_s42` | `adamw` | `0.003` | `953` | `32×2` | `1.080341` | `3.0272` | `20.64` | `1.079633` | `1.081298` | `0.1231` | `1030.8s` |
| `v3_chunk32_adamw_lr003_scratch_iso850_s42` | `adamw` | `0.003` | `850` | `32×2` | `1.059165` | `2.9678` | `19.45` | `1.058640` | `1.060233` | `0.0615` | `954.3s` |
| `v3_chunk32_adamw_lr004_gstack_sp_K50_s42` | `adamw` | `0.004` | `953` | `32×2` | `1.043292` | `2.9233` | `18.60` | `1.042710` | `1.044251` | `0.4622` | `974.0s` |
| `v3_chunk32_adamw_lr004_gstack_warmv_s42` | `adamw` | `0.004` | `953` | `32×2` | `1.053154` | `2.9510` | `19.12` | `1.052590` | `1.054192` | `0.5383` | `1033.7s` |
| `v3_chunk32_adamw_lr004_scratch_sp_K50_s42` | `adamw` | `0.004` | `953` | `32×2` | `1.042391` | `2.9208` | `18.56` | `1.041731` | `1.043402` | `0.0631` | `1074.7s` |
| `v3_chunk32_adamw_lr005_scratch_953_s42` | `adamw` | `0.005` | `953` | `32×2` | `1.047403` | `2.9349` | `18.82` | `1.046885` | `1.048438` | `0.0654` | `1062.1s` |
| `v3_chunk32_adamw_lr006_scratch_953_s42` | `adamw` | `0.006` | `953` | `32×2` | `1.045308` | `2.9290` | `18.71` | `1.044772` | `1.046366` | `0.0766` | `1059.3s` |
| `v3_chunk32_muon_scratch_iso850_s42` | `muon_adamw` | `0.04` | `850` | `32×2` | `1.000378` | `2.8031` | `16.50` | `0.999734` | `1.001316` | `0.0012` | `958.7s` |
| `v3_native64_adamw_lr003_gstack_sp_K50_s42` | `adamw` | `0.003` | `953` | `64×1` | `1.048425` | `2.9377` | `18.87` | `1.047976` | `1.049515` | `0.4986` | `925.5s` |
| `v3_native64_adamw_lr003_gstack_warmv_s42` | `adamw` | `0.003` | `953` | `64×1` | `1.053697` | `2.9525` | `19.15` | `1.053130` | `1.054766` | `0.6034` | `925.2s` |
| `v3_native64_muon_scratch_953_s42` | `muon_adamw` | `0.04` | `953` | `64×1` | `0.992781` | `2.7818` | `16.15` | `0.992084` | `0.993760` | `0.0012` | `1030.7s` |

---

## Appendix C: Complete `117.44M` SD Run Table & Token-Partition Counts

| Arm (`117.44M` SD, `lr=5e-4`, `s42`, `mb=32`) | `shard_06542` | Val CE | Val PPL | `6541_dedup` | `6539_disjoint` | `copy_cos` | `c_v cos` | `BOUND_REPEAT` | `wall_s` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `p6_117m_adamw_scratch_953_s42` | `1.063694` | `2.9805` | `19.70` | `1.063059` | `1.064682` | `0.0198` | `0.0007` | `2.4213` | `2979.1s` |
| `p6_117m_adamw_scratch_953_sp_K50_s42` | `1.048281` | `2.9373` | `18.87` | `1.047696` | `1.049382` | `0.0173` | `-0.0005` | `2.3428` | `2747.2s` |
| `p6_117m_adamw_gstack_warmv_s42` | `1.067359` | `2.9908` | `19.90` | `1.066797` | `1.068388` | `0.9421` | `0.9799` | `2.4346` | `2522.8s` |
| `p6_117m_adamw_gstack_amgm_s42` | `1.069611` | `2.9971` | `20.03` | `1.069000` | `1.070624` | `0.9047` | `0.9383` | `2.4418` | `2457.2s` |
| `p6_117m_adamw_gstack_anti_amgm_s42` | `1.081317` | `3.0299` | `20.69` | `1.080669` | `1.082272` | `0.9585` | `0.9869` | `2.5052` | `2462.5s` |
| `p6_117m_adamw_gstack_sp_K50_s42` | `1.053225` | `2.9512` | `19.13` | `1.052627` | `1.054200` | `0.5865` | `0.7158` | `2.3632` | `2466.6s` |

On `shard_06542.parquet` (`20,971,520` target positions; `20,944,857` non-special scored tokens), target-token partition counts are `FIRST_OCC = 9,668,232` (`46.2%`), `COMMON_REPEAT = 7,494,069` (`35.8%`), and `BOUND_REPEAT = 3,782,556` (`18.1%`, subdivided into `Gap 1–64`, `Gap 65–512`, and `Gap 513–2048`).

---

## Appendix D: Reproducibility, Data Preparation & Exact Training Commands

1. **Standalone CPU Verification (< 15s, zero GPU required):** Unpack `paper6_supplement.zip` and run:
   ```bash
   python tests/test_paper6_cpu.py
   python src/reproduce_paper6.py
   ```
   Test 8 in `tests/test_paper6_cpu.py` directly exercises `polar_unbind_step_configurable` and `sphere_polar_unbind_step` line-by-line against Section 4.2's exact recurrence (`mom=0.90` Nesterov lerp, fixed `1/sqrt(min(m,n))` scaling, exact Frobenius retraction, `exp_avg <- 0`, manual `exp_avg_sq`, frozen Adam `step` counter during `grad=None` suppression) and checks Gauge Variants 1A (`qk_alpha=0.50`) and 1B (`qk_alpha=0.60`, `couple_ve=True/False`). All raw per-run receipts (`summary.json`, `trajectory.jsonl`, `holdout_dedup_eval.json`, `frozen_disjoint_6539_eval.json`, and `bf16_trained_gauge_shock.json`) are bundled losslessly inside `paper6/raw_records/`.
2. **Official Statement v3 Data, `prepare.py`, & Extra Holdout Shards:** Obtain `prepare.py`, ClimbMix parquet shards (`shard_00000..shard_00009`, `shard_06542.parquet`), and the BPE-8192 tokenizer from the `r/general_pretraining` Statement v3 problem kit, place raw `shard_06541.parquet` and `shard_06539.parquet` under `$PRETRAIN_HOLDOUT_ROOT/data/`, and configure:
   ```bash
   export PRETRAIN_CODE_DIR=/path/to/statement_v3/code      # directory containing prepare.py
   export PRETRAIN_DATA_ROOT=/path/to/climbmix_ref          # contains data/shard_*.parquet and tokenizer/
   export PRETRAIN_HOLDOUT_ROOT=/path/to/climbmix_holdout   # contains data/shard_06541.parquet & shard_06539.parquet
   python src/build_dedup_holdout.py --train_dir "$PRETRAIN_DATA_ROOT/data" --val_primary "$PRETRAIN_DATA_ROOT/data/shard_06542.parquet" --holdout_in "$PRETRAIN_HOLDOUT_ROOT/data/shard_06541.parquet" --holdout_out "$PRETRAIN_HOLDOUT_ROOT/data/shard_06541_dedup.parquet"
   python src/build_disjoint_6539.py --ref_data_dir "$PRETRAIN_DATA_ROOT/data" --holdout_dir "$PRETRAIN_HOLDOUT_ROOT/data"
   ```
   (`_load_env()` in `src/probe_synthesis_adamw_unbinding.py` and both holdout builders read `PRETRAIN_DATA_ROOT` and `PRETRAIN_HOLDOUT_ROOT` directly, falling back to `.tmp/climbmix_ref` and `.tmp/climbmix_holdout` when unset.)
3. **Exact Tested Training & Evaluation Commands (RTX 5090 SM120, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`):**
   ```bash
   # 33.55M SD Pure AdamW (lr=0.001, s42)
   python -u src/probe_synthesis_adamw_unbinding.py --stage calibrate
   python -u src/probe_synthesis_adamw_unbinding.py --stage probe1 --lr 0.001
   python -u src/probe_synthesis_probe1_controls.py --lr 0.001
   python -u src/probe_bidirectional_alpha_gauge.py --lr 0.001

   # 50.33M SSSL Packed-64 / mb=32 Suites (lr=0.002 & lr=0.003 N=3 + Muon + Controls)
   python -u src/run_phasec_sssl50m_bridge.py --stage cal_adamw
   python -u src/run_phasec_sssl50m_bridge.py --stage bridge_s42 --lr 0.002 --gamma 0.050
   python -u src/run_phasec_sssl50m_bridge.py --stage controls_s42 --lr 0.002 --gamma 0.050
   python -u src/run_phasec_sssl50m_bridge.py --stage muon_bridge
   python -u src/run_phasec_sssl50m_bridge.py --stage lr003_2x2_s42 --gamma 0.050
   python -u src/run_phasec_sssl50m_bridge.py --stage multiseed_lean5_s137 --lr 0.003 --gamma 0.050
   python -u src/run_phasec_sssl50m_bridge.py --stage multiseed_lean5_s2026 --lr 0.003 --gamma 0.050
   python -u src/run_phasec_sssl50m_bridge.py --stage reviewer_v2_controls --gamma 0.050

   # 117.44M SD Pure AdamW (lr=5e-4, s42)
   python -u src/run_phasec_117m_bridge.py --stage part1_growth
   python -u src/run_phasec_117m_bridge.py --stage part2_scratch

   # Native mb=64, Compiled-BF16 Gauge Shock, Iso-850, Sustained K=715, Peak-LR 0.004/0.005/0.006
   python -u src/run_paper6_v3_closure.py --stage partA
   python -u src/run_paper6_v3_closure.py --stage partB1
   python -u src/run_paper6_v3_closure.py --stage partB2

   # Single-Shot Frozen Confirmation on Untouched shard_06539_disjoint.parquet
   python -u src/eval_frozen_disjoint_6539.py --roots results/phasec_sssl50m_bridge results/phasec_117m_adamw_bridge results/paper6_v3_closure --holdout_root "$PRETRAIN_HOLDOUT_ROOT" --delete_ckpt_after
   ```
