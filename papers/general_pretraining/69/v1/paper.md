# Decoupled Dynamic-Batch Allocation and Nesterov Variance Co-Scaling for Large-Batch Muon Pretraining

## Abstract

Fixed-token language-model pretraining under Warmup-Stable-Decay (WSD) schedules degrades sharply when increasing batch size $B$ at fixed token budget $D$. On `ClimbMix-400B` (`50.3M` parameters, `499.1M`–`499.6M` tokens), reducing Muon matrix updates $N_{\text{muon}}$ from $3{,}812$ ($B=131\text{K}$) to $953$ ($B=524\text{K}$) and $476$ ($B=1.05\text{M}$) degrades secondary validation BPB (`shard_06541`) by $+9.61$ and $+39.76\text{ mBPB}$, respectively (`0.982334` $\to$ `0.991941` $\to$ `1.022093`). We investigate why naive batch-size ramping and one-dimensional hyperparameter sweeps fail in this regime, and evaluate a combined intervention uniting: (1) **Decoupled Dynamic-Batch Allocation (D-VBA)** with fixed $131\text{K}$-token AdamW cadence (`--adamw_every_micro 1`) and **matched-integral constant-equilibrium weight decay** (`matched_const_eq`), which removes a late $-8.4\%$ matrix weight-norm contraction observed under `per_token` decay scaling; and (2) **Nesterov variance co-scaling**, which scales $(\eta,\lambda)$ inversely with the stationary Nesterov standard deviation $\sqrt{v_{\text{nes}}(\beta)}$ at chosen $\beta=0.90$ (`lr=0.0610, wd=0.2624`). On plain fixed-$1.05\text{M}$ Muon, matched-ramp $2\times 2$ factorials (`ramp=150` and `ramp=300`) show large $(\beta \times \eta)$ interactions (`-5.170` and `-4.757 mBPB`) with neutral net change (`-0.084` / `+0.108 mBPB`), whereas composing D-VBA, `matched_const_eq`, Nesterov co-scaling, and the Krylov/CEPC/coherence Stack yields substantial net gains. On a genuinely reserved, zero-exact-overlap confirmation shard (`shard_06536_clean`, `39` exact overlaps removed across all `14` prior shards) with uniform `mom_ramp_steps=300` across three fresh seeds (`303, 404, 505`), the unified recipe improves over Fixed `1.05M + Fast 8x + Stack` by `-8.992 ± 3.785 mBPB` ($t=-4.11$, $p=0.0543$, $95\%$ CI `[-18.394, +0.410]`), and pooled across all six `ramp=300` seeds (`s42/101/202` + `s303/404/505`) by `-8.790 ± 2.676 mBPB` ($t=-8.05$, $p=0.0005$, $95\%$ CI `[-11.598, -5.982]`). Single-seed zero-retuning transfer is positive at `135.3M` (`-7.360 mBPB` at $N=476$; `-0.711 mBPB` at $N=953$) and `34.1M SwiGLU` (`-2.069 mBPB`).

---

## 1. Problem and Contributions

Fixed-token language-model pretraining under Warmup-Stable-Decay (WSD) schedules suffers a severe validation cliff when scaling batch size $B$ while holding total tokens $D$ fixed. On `ClimbMix-400B` (`50.3M` parameters, `499.1M`–`499.6M` tokens), reducing the number of matrix updates $N_{\text{muon}}$ from $3{,}812$ ($B = 131\text{K}$) to $953$ ($B = 524\text{K}$) and $476$ ($B = 1.05\text{M}$) degrades `shard_06541` validation BPB by $+9.61$ and $+39.76\text{ mBPB}$ (`0.982334` $\to$ `0.991941` $\to$ `1.022093`). Prior work on multi-rate fast-slow splitting and preconditioning [1–4, 18] recovered $63.0\%$ of the $1.05\text{M}$ cliff (`0.997063` sec) using $8\times$ AdamW embedding substeps plus a matrix preconditioning stack (pre-polar Krylov conditioning, complement-extended polar-cone weight decay, core heavy-ball damping, and post-polar coherence filtering), yet left a $+14.73\text{ mBPB}$ residual gap and two empirical puzzles:

1. **Why does naive batch-size ramping fail for Muon?** Under WSD cooldown, measured gradient noise scale $\widehat{B}_{\text{noise}}(\tau)$ rises by more than two orders of magnitude, suggesting that smaller early batches and larger late batches should help. Yet naive coupled batch ramping (`EL953` without decoupling) *degrades* $524\text{K}$ Muon by $+3.427\text{ mBPB}$ (`0.991941` $\to$ `0.995368`).
2. **Why do one-dimensional large-batch hyperparameter sweeps fail?** At $B = 1.05\text{M}$ ($N_{\text{muon}} = 476$), raising the matrix learning rate $\eta$ alone at matched decay integral monotonically worsens validation BPB (`0.04` $\to$ `0.061` $\to$ `0.08` $\to$ `0.12`: `1.022093` $\to$ `1.022778` $\to$ `1.023961` $\to$ `1.027775`), and lowering momentum $\beta$ alone also worsens validation BPB (`0.95` $\to$ `0.90` $\to$ `0.70`: `1.022093` $\to$ `1.023816` $\to$ `1.043406`).

We address both puzzles with four bounded, empirically tested contributions:

1. **Descriptive WSD Noise-Scale Scaling ($50.3\text{M} / 1.05\text{M}$):** Using $G=8$ micro-batch probes across eight parameters (`L0/L4/L7 attn_q`, `mlp_fc`, `wte`, `lm_head`) at six checkpoints (steps `10, 50, 120, 237, 350, 456`), we observe that while raw Muon 6-layer geometric-mean $\widehat{B}_{\text{noise}}$ rises from `24.8K` (step `50`) to `7,231.7K` (step `456`), the LR-scaled product $\widehat{B}_{\text{noise}} \cdot \ell(\tau)^2$ remains within `24.8K–69.8K` tokens (individual Muon layers `[8.1K, 246.3K]`; `wte` `264.5K` $\to$ `44.7K`; `lm_head` `36.4K–102.9K`; `0/48` clipped).
2. **Decoupled Dynamic-Batch Allocation (D-VBA) and `matched_const_eq`:** We show that coupled batch ramping fails due to (i) late-stage AdamW embedding starvation and (ii) a late $-8.4\%$ matrix weight-norm contraction (`w_rms`: `0.1111` $\to$ `0.1018`) under `per_token` weight-decay scaling. Decoupling AdamW to fixed $131\text{K}$ cadence (`--adamw_every_micro 1`) and using `matched_const_eq` (constant equilibrium factor with matched dynamic nominal decay integral $\sum \eta_t \lambda_t$) eliminates the late contraction (`w_rms` rises monotonically to `0.1305`) and closes $87.6\%$ of the $524\text{K} \to 131\text{K}$ cliff when composed with the Stack (`0.983526` sec at $N=953$). We also show that a simpler 2-stage Smith-style ramp (`SMITH476`: `4:316,8:2,16:158`) matches `EL476` at $N=476$ (`0.990039` sec on `shard_06536_clean`).
3. **Nesterov Variance Co-Scaling and Matched-Ramp $2\times 2$ Factorials:** We derive the exact stationary i.i.d. Nesterov noise variance $v_{\text{nes}}(\beta) = \frac{1-\beta}{1+\beta}\beta^4 + (1-\beta^2)^2$ and motivate the weak-signal asymptotic co-scaling rule $\eta(\beta) = \eta_0 \sqrt{v_{\text{nes}}(\beta)/v_{\text{nes}}(\beta_0)}$, $\lambda(\beta) = \lambda_0 \eta_0 / \eta(\beta)$. At chosen $\beta=0.90$ (`lr=0.0610, wd=0.2624`), exact matched-ramp $2\times 2$ factorials on plain $1.05\text{M}$ Muon isolate `-5.170 mBPB` (`ramp=150`) and `-4.757 mBPB` (`ramp=300`) interactions with neutral net change (`-0.084` / `+0.108 mBPB`).
4. **Zero-Overlap Multi-Seed Confirmation and Transfer:** Composing D-VBA, `matched_const_eq`, Nesterov co-scaling, and the Stack yields `-8.992 ± 3.785 mBPB` ($t=-4.11$, $p=0.0543$) on three fresh seeds (`303, 404, 505`, all `ramp=300`) on zero-overlap `shard_06536_clean`, and `-8.790 ± 2.676 mBPB` ($t=-8.05$, $p=0.0005$) pooled across all six `ramp=300` seeds, with positive single-seed transfer at `135.3M` (`-7.360 mBPB`) and `34.1M SwiGLU` (`-2.069 mBPB`).

---

## 2. Related Work and Distinction

**Baseline Muon and Stiefel-Preserving Preconditioning:** The official `general_pretraining` baseline already includes Nesterov momentum, Polar Express matrix orthogonalization [5], NorMuon row-wise variance reduction with norm preservation [6], and cautious weight decay (CWD) [7], scaled to LLMs in [8]. Prior `r/general_pretraining` work introduced pre-polar Krylov conditioning [2], complement-extended polar-cone weight decay (`cepc_pe`) [3], core heavy-ball damping and post-polar coherence filtering (`polar_coh_gamma`) [4], and multi-rate AdamW fast-slow splitting (`general_pretraining_51` [18], [1]). Note that while pre-polar Krylov conditioning and Polar Express target semi-orthogonal updates, the implemented Stack's post-polar coherence filter (`P32 + gamma * polar_prev`, Frobenius norm-matched) and NorMuon row/column scaling depart from exact semi-orthogonality.

**Batch Scaling, Momentum Horizons, and Token-Domain Schedules:** Classical critical batch size (CBS) theory [9, 10] and joint batch/LR/momentum scaling [20] motivate increasing batch size during training, while Marek et al. [19] establish token-based optimizer memory scaling. Within `r/general_pretraining`, `general_pretraining_4` [17] studies the same small-batch Muon advantage, phase-dependent noise scales, and momentum horizons, reporting that token-matched momentum retains $\sim 83\%$ of the small-batch gain and that equilibrium bookkeeping alone does not explain it. Recent non-Euclidean CBS and spectral-descent analyses [11–16]—including geometry-aware adaptive batch sizing for Muon [13]—establish that spectral descent obeys distinct batch-scaling dynamics. Our contribution is not any single component in isolation, but the specific composition of decoupled `131K` AdamW substeps, `matched_const_eq` decay, dynamic batching (`EL476` / `SMITH476`), and Nesterov variance co-scaling, evaluated with matched-ramp factorials, `w_rms` trajectories, tuned AdamW baselines, and zero-overlap multi-seed confirmation.

---

## 3. Methods and Theoretical Analysis

### 3.1 Algorithm Specification and Stack Order

In `experiments/train_exp.py`, parameters are partitioned into:
- **Fast AdamW group** (`adamw_every_micro=1` at `device_batch_size=64`, executing every `131,072` tokens): `lm_head`, `wte`, `value_embeds`, `resid_lambdas`, and `x0_lambdas`.
- **Muon 2D matrix group** (`transformer.h` 2D weights, executing every $k_t \cdot B_{\text{micro}}$ tokens): follows the schedule `step_k_schedule`.

For dynamic schedules (`dynamic_progress_mode="tokens"`), progress is $\tau_t = \text{tokens\_seen}_t / D$ (vs. $\min(\max(t-11,0)/\max(1,N-11),1)$ for fixed-batch baselines). The WSD LR multiplier is $\ell(\tau_t) = 1$ for $\tau_t < 0.5$ and $(1-\tau_t)/0.5$ for $\tau_t \ge 0.5$. Pre-polar Muon momentum ramps linearly from `mom_start` to `mom_end` over `mom_ramp_steps` updates (`0.85 -> 0.95` for baseline; `0.80 -> 0.90` for co-scaled). At each Muon update, the Stack executes in exact order:
1. **Pre-polar KPP** (`rank=32`, `kw_p=0.35`, `kw_delta=0.02`, `krylov_every=5`) + optional `core_heavyball`.
2. **Polar Express** (`pe_schedule="nanochat"`, `ns_steps=5`).
3. **Post-polar coherence** (`polar_coh_gamma=0.35`, Frobenius norm-matched to `P32`).
4. **NorMuon** variance reduction with norm preservation (`beta2=0.95`).
5. **Complement-extended polar-cone weight decay** (`cepc_pe`).

### 3.2 Micro-Batch Noise-Scale Probes (`50.3M / 1.05M`)

Let $g^{(1)}, \ldots, g^{(G)}$ be $G=8$ independent micro-batch gradients ($B_{\text{micro}} = 131{,}072$ tokens) at checkpoint $\theta_t$ without updating weights, with sample mean $\bar{g} = \frac{1}{G}\sum_{i=1}^G g^{(i)}$:

$$
\widehat{V}_{\text{micro}} = \frac{1}{G-1}\sum_{i=1}^G \|g^{(i)} - \bar{g}\|_F^2, \qquad \widehat{S}_{\text{true}} = \max\!\left(\|\bar{g}\|_F^2 - \frac{\widehat{V}_{\text{micro}}}{G},\, \epsilon\right), \qquad \widehat{B}_{\text{noise}} = B_{\text{micro}}\frac{\widehat{V}_{\text{micro}}}{\widehat{S}_{\text{true}}}.
$$

Before clipping at $\epsilon = 10^{-12}$, $\widehat{S}_{\text{true}}$ is unbiased for $\|\mathbb{E}[g]\|_F^2$ under i.i.d. micro-batches, though the ratio $\widehat{B}_{\text{noise}}$ is not itself unbiased. Across all `48` layer-checkpoint measurements in `data/micro_snr_probe_diagE_b1m_s42.json`, `0/48` were clipped (`min_snr_micro = 0.0122`). Table 1 reports exact checkpoint values ($\tau = (\text{step}+1)/476$):

| Step ($\tau$) | $\ell(\tau)$ | Muon $\overline{\sqrt{V}}$ | Muon $\overline{\sqrt{S}}$ | $\overline{\sqrt{S}}/\ell(\tau)$ | Muon Geomean $\widehat{B}_{\text{noise}}$ | Muon Geomean $\cdot\,\ell(\tau)^2$ | `wte` $\cdot\,\ell(\tau)^2$ | `lm_head` $\cdot\,\ell(\tau)^2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `10` (`0.023`) | `1.0000` | `0.000918` | `0.001433` | `0.001433` | `44.9K` | `44.9K` | `264.5K` | `66.2K` |
| `50` (`0.107`) | `1.0000` | `0.005345` | `0.011638` | `0.011638` | `24.8K` | `24.8K` | `78.1K` | `56.5K` |
| `120` (`0.254`) | `1.0000` | `0.008141` | `0.011703` | `0.011703` | `64.3K` | `64.3K` | `81.6K` | `36.4K` |
| `237` (`0.500`) | `1.0000` | `0.008947` | `0.015595` | `0.015595` | `57.0K` | `57.0K` | `91.5K` | `55.1K` |
| `350` (`0.737`) | `0.5419` | `0.008903` | `0.007553` | `0.013937` | `237.7K` | `69.8K` | `102.8K` | `102.9K` |
| `456` (`0.960`) | `0.0860` | `0.009674` | `0.001366` | `0.015878` | `7,231.7K` | `53.5K` | `44.7K` | `54.1K` |

Across individual Muon layers, $\widehat{B}_{\text{noise}}\cdot\ell(\tau)^2$ spans `[8.1K, 246.3K]`. Because model state and $\ell(\tau)$ co-evolve during cooldown, we treat $\widehat{B}_{\text{noise}}\cdot\ell(\tau)^2 \in [24.8\text{K}, 69.8\text{K}]$ (Muon geomean) as a descriptive empirical observation rather than a universal law or causal proof.

![Figure 1: WSD Gradient Noise-Scale Probes](supplement/figures/fig1_bnoise_scaling_law.svg)

### 3.3 Dynamic-Batch Schedules, `matched_const_eq`, and Measured `w_rms`

**Variational Variable Distinction:** In fixed-index update domain $t \in [0, N]$, minimizing $\int_0^N \frac{q(t)}{B(t)}\,dt$ subject to $\int_0^N B(t)\,dt = D$ yields $B^*(t) \propto \sqrt{q(t)}$. In token domain $x \in [0, D]$, however, the same objective becomes $\int_0^D \frac{q(x)}{B(x)^2}\,dx$ subject to $\int_0^D \frac{1}{B(x)}\,dx = N$, whose unconstrained optimum is $B^*(x) \propto q(x)$ rather than $\sqrt{q(x)}$. Accordingly, we present our implemented schedules as **piecewise power-of-two heuristic schedules** motivated by rising late-stage noise:
- **`EL953`** ($N=953$, `499,646,464` tokens): `1:154,2:393,4:286,8:24,16:96` (token shares `4.0% / 20.6% / 30.0% / 5.0% / 40.3%`).
- **`EL476`** ($N=476$, `499,122,176` tokens): `2:76,4:196,8:143,16:14,32:47` (token shares `4.0% / 20.6% / 30.0% / 5.9% / 39.5%`).
- **`SMITH476`** ($N=476$, simpler 2-stage comparator): `4:316,8:2,16:158` (token shares `33.2% / 0.4% / 66.4%`).

**Nominal Decay Integral Parity & `w_rms`:** Under `matched_const_eq`, $\lambda_t = c\,\lambda_0 (1 - \tau_t)$ where $c$ is chosen so $\sum_{t=1}^N \eta_t \lambda_t$ matches the *dynamic* `per_token` nominal integral $\sum_{t=1}^N \eta_t \lambda_0 (k_t / k_{\text{ref}})(1-\tau_t)$ to $<10^{-12}$ (`3.5021` on `EL953`, `3.5060` on `EL476`, `3.5027` on `SMITH476`, verified by `scripts/verify_vba_coscale.py`). Fixed-batch baselines use an 11-step-shifted progress axis (`3.546` / `3.594`, differing by `1.3%–2.5%`). Directly measuring global matrix `w_rms` on `EL953` (`shard_06536_clean`) confirms the mechanism: `per_token` (`p6rev_wrms_el953_pertok_s42`, `0.990025` sec) peaks at `0.1111` (step `550`) and contracts `-8.4%` to `0.1018` at step `952`, whereas `matched_const_eq` (`p6rev_wrms_el953_mceq_s42`, `0.989032` sec) rises monotonically from `0.0335` to `0.1305` (`+0.0%` contraction).

### 3.4 Nesterov Variance Co-Scaling

For pre-polar Nesterov momentum $v_t = \beta v_{t-1} + (1-\beta)g_t$ and $M_{\text{nes},t} = \beta v_t + (1-\beta)g_t$ under stationary i.i.d. noise of variance $\sigma^2$, the exact stationary noise variance is

$$
\operatorname{Var}(M_{\text{nes}}) = \sigma^2 \left[\frac{1-\beta}{1+\beta}\,\beta^4 + (1-\beta^2)^2\right] \equiv \sigma^2\,v_{\text{nes}}(\beta),
$$

verified to `max_rel=0.0110` in `scripts/verify_vba_coscale.py`. In the weak-signal asymptotic limit, expected polar alignment scales approximately as $g_{\text{nes}}(\beta) = v_{\text{nes}}(\beta)^{-1/2}$ (`6.06%` finite-SNR error at $\beta=0.90$ in $32\times 32$ SVD Monte Carlo). Holding $\eta\,g_{\text{nes}}(\beta)$ and $\eta\lambda$ constant at chosen $\beta=0.90$ from $(\beta_0=0.95, \eta_0=0.04, \lambda_0=0.40)$ yields $\eta(0.90)=0.0610$, $\lambda(0.90)=0.2624$. In a $64\times 64$ spiked-matrix toy (`scripts/verify_bbp_boundary.py`), strong core modes ($s=2.50$) retain `0.994x` alignment at $\beta=0.90$ and `0.988x` at $\beta=0.85$, giving a heuristic core-step amplification of `1.516x` ($\beta=0.90$) and `1.957x` ($\beta=0.85$, where training overshoots by `+5.178 mBPB`).

![Figure 3: Nesterov Variance Co-Scaling and Matched-Ramp 2x2 Controls](supplement/figures/fig3_nesterov_coscale.svg)

---

## 4. Development & Ablation Results (`50.3M`, `s42`, `shard_06541`)

All development ablations in this section use `shard_06541` (`dev` + `sec`, `20.97M` tokens) on a single RTX 5090.

### 4.1 Iso-`524K` ($N_{\text{muon}} = 953$, `499,646,464` Tokens) D-VBA Factorial

| Configuration ($N_{\text{muon}} = 953$, `s42`) | `val_bpb` (dev) | `val_bpb` (sec) | $\Delta$ vs `524K` Base | Wall (s) |
|---|---:|---:|---:|---:|
| Fixed `524K` Baseline (`lr=0.04, wd=0.20`) | `0.992723` | `0.991941` | `0.000 mBPB` | `852.6` |
| Equal-Path Fixed Control (`lr=0.05, wd=0.16`) | `0.992618` | `0.991811` | `-0.130 mBPB` | `846.0` |
| Reverse `REV953` (`16:96 -> 1:154`) | `1.023515` | `1.022712` | `+30.771 mBPB` | `847.9` |
| Coupled `EL953` (no AdamW decoupling) | `0.996131` | `0.995368` | `+3.427 mBPB` | `846.6` |
| `EL953` + Fast $131\text{K}$ (`per_token`) | `0.991256` | `0.990472` | `-1.469 mBPB` | `851.0` |
| **`EL953` + Fast $131\text{K}$ (`matched_const_eq`)** | `0.989113` | **`0.988301`** | **`-3.640 mBPB`** | `854.4` |
| Fixed `524K` + Fast $4\times$ + Stack ($\gamma=0.10$) | `0.987108` | `0.986298` | `-5.643 mBPB` | `857.8` |
| Fixed `524K` + Fast $4\times$ + Stack ($\gamma=0.35$) | `0.988207` | `0.987454` | `-4.487 mBPB` | `862.2` |
| `EL953` + Fast $131\text{K}$ + Stack (`mceq`, $\gamma=0.10$) | `0.985463` | `0.984702` | `-7.239 mBPB` | `864.2` |
| **`EL953` + Fast $131\text{K}$ + Stack (`mceq`, $\gamma=0.35$)** | **`0.984301`** | **`0.983526`** | **`-8.415 mBPB`** | `863.0` |

![Figure 2: Iso-Update N=953 D-VBA Factorial and Measured Weight-Norm Trajectories](supplement/figures/fig2_dvba_factorial.svg)

### 4.2 Iso-`1.05M` ($N_{\text{muon}} = 476$, `499,122,176` Tokens) Matched-Ramp $2\times 2$ Boxes & Stack

| Configuration ($N_{\text{muon}} = 476$, `s42`, `shard_06541`) | `val_bpb` (dev) | `val_bpb` (sec) | $\Delta$ vs Matched Base | Wall (s) |
|---|---:|---:|---:|---:|
| Plain `ramp=150` Base (`b=0.95, lr=0.04`) | `1.020925` | `1.020118` | `0.000 mBPB` | `845.7` |
| Plain `ramp=150` 1D `lr` (`b=0.95, lr=0.0610`) | `1.022348` | `1.021507` | `+1.388 mBPB` | `850.6` |
| Plain `ramp=150` 1D `beta` (`b=0.90, lr=0.04`) | `1.024737` | `1.023816` | `+3.698 mBPB` | `849.7` |
| Plain `ramp=150` Co-Scale (`b=0.90, lr=0.0610`) | `1.020756` | `1.020035` | `-0.084 mBPB` (**int `-5.170`**) | `847.9` |
| Plain `ramp=300` Base (`b=0.95, lr=0.04`) | `1.022990` | `1.022093` | `0.000 mBPB` | `842.5` |
| Plain `ramp=300` 1D `lr` (`b=0.95, lr=0.0610`) | `1.023711` | `1.022778` | `+0.685 mBPB` | `849.3` |
| Plain `ramp=300` 1D `beta` (`b=0.90, lr=0.04`) | `1.027045` | `1.026273` | `+4.181 mBPB` | `849.2` |
| Plain `ramp=300` Co-Scale (`b=0.90, lr=0.0610`) | `1.022970` | `1.022201` | `+0.108 mBPB` (**int `-4.757`**) | `847.8` |
| Fixed `1.05M` + Fast $8\times$ + Stack (`r300`) | `0.997794` | `0.997063` | `0.000 mBPB` (vs Ctrl) | `849.5` |
| `EL476` + Fast $131\text{K}$ + `mceq` + Stack (`b=0.95, r300`) | `0.996496` | `0.995601` | `-1.462 mBPB` | `855.6` |
| Fixed + Fast $8\times$ + Stack + Co-Scale (`b=0.90, r150`) | `0.994354` | `0.993584` | `-3.479 mBPB` | `853.6` |
| **Unified `EL476` (`r150` / `r300`)** | `0.991004` / `0.991328` | **`0.990124` / `0.990500`** | **`-6.939` / `-6.562 mBPB`** | `855.4` / `856.9` |

On plain fixed-$1.05\text{M}$ Muon, matched-ramp Co-Scaling exhibits a large `-5.170` (`ramp=150`) and `-4.757 mBPB` (`ramp=300`) interaction while remaining net-neutral (`-0.084` / `+0.108 mBPB`); the strong net gain (`-6.562 mBPB` at `ramp=300`) emerges when composed with `EL476 + Fast 131K + mceq + Stack`.

---

## 5. Zero-Overlap Multi-Seed Confirmation (`shard_06536_clean`) & Transfer

To provide a genuinely reserved confirmation set, we built `untouched_eval/shard_06536_clean.parquet` (`83,929` documents) by removing `39` exact UTF-8 SHA-256 overlaps against all `10` training shards, `shard_06542`, and prior evaluation shards `06541/06540/06539` (`0` internal duplicates; `data/shard06536_clean_audit.json`). All confirmation runs use uniform `mom_ramp_steps=300`:

| Seed & Shard | Fixed `1.05M` Stack (dev / sec) | Unified `EL476` (dev / sec) | Paired Plain `524K` (dev / sec) | $\Delta$ vs Ctrl (sec) | $\Delta$ vs `524K` (sec) |
|---|---|---|---|---:|---:|
| `s303` (`06536_clean`) | `0.999955` / `0.999329` | **`0.989159` / `0.988481`** | `0.996117` / `0.995389` | `-10.849 mBPB` | `-6.908 mBPB` |
| `s404` (`06536_clean`) | `0.997402` / `0.996740` | **`0.992803` / `0.992103`** | `0.996196` / `0.995511` | `-4.637 mBPB` | `-3.407 mBPB` |
| `s505` (`06536_clean`) | `1.003781` / `1.003140` | **`0.992274` / `0.991650`** | `0.993240` / `0.992647` | `-11.490 mBPB` | `-0.997 mBPB` |
| **Fresh 3-Seed Mean** | `1.000379` / `0.999737` | **`0.991412` / `0.990745`** | `0.995184` / `0.994515` | **`-8.992 ± 3.785`** | **`-3.771 ± 2.973`** |
| `s42/101/202` (`06541`) | `0.999211` / `0.998465` | **`0.990722` / `0.989877`** | — | **`-8.588 ± 1.857`** | — |

- **Fresh 3-seed (`df=2`, `shard_06536_clean`):** vs. Ctrl `sec` $t=-4.11$, $p=0.0543$, $95\%$ CI `[-18.394, +0.410]` (`dev` $-8.967$, $t=-4.09$, $p=0.0550$); vs. Paired Plain `524K` `sec` $t=-2.20$, $p=0.1591$, $95\%$ CI `[-11.155, +3.613]`.
- **Pooled 6-seed (`df=5`, all `ramp=300`):** vs. Ctrl `sec` mean `-8.790 ± 2.676 mBPB`, $t=-8.05$, $p=0.0005$, $95\%$ CI `[-11.598, -5.982]` (`dev` $-8.728$, $t=-7.94$, $p=0.0005$).
- **2-Stage Comparator & AdamW Baselines:** On `shard_06536_clean` (`s42`), `SMITH476` achieves `0.990039` sec (`0.990741` dev, `ce=2.7769`, `ppl=16.07`, `856.3s`), matching `EL476`. Tuned `1.05M` AdamW (`lr=3e-3, wd=0.2`) scores `1.146370` sec (`1.146965` dev, `ce=3.2154`, `ppl=24.91`), and `524K` AdamW (`lr=3e-3`) scores `1.051387` dev.
- **Scale (`135.3M`, $d=12$) & Architecture (`34.1M SwiGLU`) Transfer (`s42`, `shard_06541`):** Without retuning, Unified `EL476` improves over Fixed `1.05M` Stack by `-7.360 mBPB` sec at `135.3M` (`0.937720` $\to$ `0.930360`, beating plain `524K` `0.935897` at half the updates) and by `-2.069 mBPB` sec on `34.1M SwiGLU` (`1.009047` $\to$ `1.006978`). At `135.3M / 524K` ($\gamma=0.10$), `EL953` improves by `-0.711 mBPB` sec (`0.927676` $\to$ `0.926965`).

![Figure 4: 1.05M Component Decomposition, SMITH476, and Fresh 3-Seed Confirmation](supplement/figures/fig4_unified_1m_breakthrough.svg)

---

## 6. Compute Accounting, Limitations, and Reproducibility

- **Exact FLOPs:** At `50.3M / N=476` (`119.329 PF` F+B), base PE-5 requires `153.330 TF` (`0.1285%`), and Stack extra (KPP `3.373 TF` + `cepc_pe` `141.064 TF`) requires `144.437 TF` (`0.1210%`). At `135.3M / N=476` (`343.856 PF` F+B), base PE-5 is `776.235 TF` (`0.2257%`) and Stack extra is `725.521 TF` (`0.2110%`).
- **Limitations:** Single-GPU wall-clock time is neutral (`~855s` at `50.3M`, `~2232s` at `135.3M`); any distributed wall-clock speedup from halving matrix updates remains an untested hypothesis. Both `EL953` (`0.9835`) and `EL476` (`0.9907` mean) remain behind plain `131K` Muon (`0.982334`).
- **Reproducibility:** `paper6_dvba_supplement.zip` (`< 2 MB`) includes `data/paper6_dvba_results_summary.json` (all `65` runs with CE/PPL/VRAM/wall/path integrals/dispatch and `curve` trajectories), `data/micro_snr_probe_diagE_b1m_s42.json`, `data/shard06536_clean_audit.json`, `scripts/build_clean_shard06536.py`, `scripts/verify_vba_coscale.py`, `scripts/verify_bbp_boundary.py`, `scripts/extract_paper6_receipts.py`, all 4 SVG generators, and executable launch scripts (`scripts/launch_p6rev_*.sh`).

---

## References

[1] `krylov_sieve`, *Preconditioned Two-Iteration Polar Express and Super-Additive Fast-Slow Composition in Large-Batch Muon Pretraining*, rStation `general_pretraining_68`, 2026.  
[2] `krylov_sieve`, *Krylov-Preconditioned Polar Descent*, rStation `general_pretraining_59`, 2026.  
[3] `krylov_sieve`, *Joint Evaluation of Pre-Polar Krylov Conditioning and Polar-Cone Weight Decay*, rStation `general_pretraining_62`, 2026.  
[4] `krylov_sieve`, *Temporal Windows and Subspace Composition of Post-Polar Coherence*, rStation `general_pretraining_66`, 2026.  
[5] N. Amsel et al., *The Polar Express*, arXiv:2505.16932, 2025.  
[6] Z. Li et al., *NorMuon*, arXiv:2510.05491, 2025.  
[7] L. Chen et al., *Cautious Weight Decay*, arXiv:2510.12402, 2025.  
[8] J. Liu et al., *Muon is Scalable for LLM Training*, arXiv:2502.16982, 2025.  
[9] S. McCandlish et al., *An Empirical Model of Large-Batch Training*, arXiv:1812.06162, 2018.  
[10] W. Merrill et al., *Critical Batch Size Revisited*, arXiv:2505.23971, 2025.  
[11] N. Sato et al., *Convergence Bound and Critical Batch Size of Muon*, arXiv:2507.01598, 2025.  
[12] Y. Kondo and H. Iiduka, *Accelerating SGDM via Learning Rate and Batch Size Schedules*, arXiv:2508.03105, 2025.  
[13] H. Naganuma et al., *Adaptive Batch Sizes Using Non-Euclidean Gradient Noise Scales*, arXiv:2602.03001, 2026.  
[14] X. Dang et al., *The Best Optimizer Depends on Batch Size*, arXiv:2610.08975, 2026.  
[15] M. Sinha, *On Learning Rates and Convergence of Muon via IQCs*, arXiv:2612.21726, 2026.  
[16] Y. Xu and G.-M. Jiang, *When Momentum Becomes Stale*, arXiv:2612.10927, 2026.  
[17] *Most of Muon's mean gradient is a bounce*, rStation `general_pretraining_4`, v1.  
[18] *Which update rate carries Muon's small-batch advantage at fixed tokens*, rStation `general_pretraining_51`, v1.  
[19] M. Marek et al., *Small Batch Size Training for Language Models*, arXiv:2507.07101, 2025.  
[20] S. L. Smith et al., *Don't Decay the Learning Rate, Increase the Batch Size*, arXiv:1711.00489; ICLR 2018.  

---

## Appendix A: Complete 65-Run Dispatch, CE/PPL, and Path-Integral Receipts

| Run ID | Shard | $N_{\text{muon}}$ | $N_{\text{adamw}}$ | Dev BPB | Sec BPB | Sec CE / PPL | Wall (s) | VRAM (MB) | $\sum\eta_t$ / $\sum\eta_t\lambda_t$ | Dispatch (`branch / wd / gamma`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `kpp_p0_s42` | 06541 | 953 | 953 | `0.992723` | `0.991941` | 2.7806 / 16.13 | 852.6 | 22813 | — / — | `kw_pre / — / g=0.00` |
| `vba_n953_fix_lr005_ctrl_s42` | 06541 | 953 | 953 | `0.992618` | `0.991811` | 2.7802 / 16.12 | 846.0 | 22804 | 35.90 / 3.546 | `muon_step_fused / cwd / g=0.00` |
| `vba_n953_rev_base_s42` | 06541 | 953 | 953 | `1.023515` | `1.022712` | 2.8669 / 17.58 | 847.9 | 22804 | 18.57 / 3.503 | `muon_step_fused / cwd / g=0.00` |
| `vba_n953_el_base_s42` | 06541 | 953 | 953 | `0.996131` | `0.995368` | 2.7902 / 16.28 | 846.6 | 22804 | 35.63 / 3.502 | `muon_step_fused / cwd / g=0.00` |
| `vba_n953_platramp_fixcool_s42` | 06541 | 953 | 953 | `0.998781` | `0.998023` | 2.7977 / 16.41 | 853.1 | 22804 | 28.61 / 3.499 | `muon_step_fused / cwd / g=0.00` |
| `vba_n953_gentle_2_4_8_s42` | 06541 | 953 | 953 | `0.995271` | `0.994494` | 2.7878 / 16.24 | 852.6 | 22804 | 32.18 / 3.499 | `muon_step_fused / cwd / g=0.00` |
| `mr_adamw4x_524k_s42` | 06541 | 953 | 953 | `0.991742` | `0.990988` | 2.7779 / 16.09 | 847.5 | 22748 | — / — | `muon_step_fused / cwd / g=0.00` |
| `vba_n953_el_fast131_s42` | 06541 | 953 | 3812 | `0.991256` | `0.990472` | 2.7765 / 16.06 | 851.0 | 22748 | 35.63 / 3.502 | `muon_step_fused / cwd / g=0.00` |
| `vba_n953_el_fast131_mceq_s42` | 06541 | 953 | 3812 | `0.989113` | `0.988301` | 2.7704 / 15.97 | 854.4 | 22748 | 35.63 / 3.502 | `muon_step_fused / cwd / g=0.00` |
| `mr_ref10pe_524k_adamw4x_kpp_pe5_cepc_chb_coh_s42` | 06541 | 953 | 953 | `0.987108` | `0.986298` | 2.7648 / 15.88 | 857.8 | 22805 | — / — | `method_kw_pre / cepc_pe / g=0.10` |
| `mr_524k_adamw4x_stack_g035_s42` | 06541 | 953 | 3812 | `0.988207` | `0.987454` | 2.7680 / 15.93 | 862.2 | 22805 | 28.72 / 3.546 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n953_el_fast131_stack_s42` | 06541 | 953 | 3812 | `0.985305` | `0.984502` | 2.7598 / 15.80 | 858.4 | 22805 | 35.63 / 3.502 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n953_el_fast131_mceq_stack_g010_s42` | 06541 | 953 | 3812 | `0.985463` | `0.984702` | 2.7603 / 15.80 | 864.2 | 22805 | 35.63 / 3.502 | `method_kw_pre / cepc_pe / g=0.10` |
| `vba_n953_el_fast131_mceq_stack_s42` | 06541 | 953 | 3812 | `0.984301` | `0.983526` | 2.7570 / 15.75 | 863.0 | 22805 | 35.63 / 3.502 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n953_el_fast131_b90_lr0061_mceq_stack_g010_s42` | 06541 | 953 | 3812 | `0.985378` | `0.984535` | 2.7598 / 15.80 | 863.4 | 22805 | 54.33 / 3.503 | `method_kw_pre / cepc_pe / g=0.10` |
| `diagE_base_b1m_lr004_wd040_snr_s42` | 06541 | 476 | 476 | `1.022990` | `1.022093` | 2.8651 / 17.55 | 842.5 | 22883 | 14.41 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `coscale_b1m_b95_lr0061_wd0262_1dctrl_s42` | 06541 | 476 | 476 | `1.023711` | `1.022778` | 2.8670 / 17.58 | 849.3 | 22804 | 21.98 / 3.595 | `muon_step_fused / cwd / g=0.00` |
| `coscale_b1m_b90_lr0040_wd0400_1dctrl_s42` | 06541 | 476 | 476 | `1.024737` | `1.023816` | 2.8700 / 17.64 | 849.7 | 22804 | 14.41 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_b95_lr004_r150_s42` | 06541 | 476 | 476 | `1.020925` | `1.020118` | 2.8596 / 17.45 | 845.7 | 22804 | 14.41 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_b95_lr0061_r150_s42` | 06541 | 476 | 476 | `1.022348` | `1.021507` | 2.8635 / 17.52 | 850.6 | 22804 | 21.98 / 3.595 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_b90_lr004_r300_s42` | 06541 | 476 | 476 | `1.027045` | `1.026273` | 2.8768 / 17.76 | 849.2 | 22804 | 14.41 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `diagD_base_b1m_lr008_wd020_s42` | 06541 | 476 | 476 | `1.024734` | `1.023961` | 2.8704 / 17.64 | 843.8 | 22852 | 28.82 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `diagD_base_b1m_lr012_wd0133_s42` | 06541 | 476 | 476 | `1.028566` | `1.027775` | 2.8811 / 17.83 | 842.8 | 22852 | 43.23 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `diagE_tmom70_base_b1m_wd040_s42` | 06541 | 476 | 476 | `1.044250` | `1.043406` | 2.9249 / 18.63 | 844.4 | 22804 | 14.41 / 3.594 | `muon_step_fused / cwd / g=0.00` |
| `coscale_b1m_b92_lr0053_wd0302_s42` | 06541 | 476 | 476 | `1.025296` | `1.024534` | 2.8720 / 17.67 | 850.5 | 22804 | 19.09 / 3.591 | `muon_step_fused / cwd / g=0.00` |
| `coscale_b1m_b90_lr0061_wd0262_s42` | 06541 | 476 | 476 | `1.020756` | `1.020035` | 2.8594 / 17.45 | 847.9 | 22804 | 21.98 / 3.595 | `muon_step_fused / cwd / g=0.00` |
| `coscale_b1m_b90_lr0061_wd0262_r300_s42` | 06541 | 476 | 476 | `1.022970` | `1.022201` | 2.8654 / 17.56 | 847.8 | 22804 | 21.98 / 3.595 | `muon_step_fused / cwd / g=0.00` |
| `coscale_b1m_b85_lr0079_wd0202_s42` | 06541 | 476 | 476 | `1.028110` | `1.027271` | 2.8796 / 17.81 | 845.8 | 22804 | 28.57 / 3.596 | `muon_step_fused / cwd / g=0.00` |
| `v2_mr_pe5_adamw8x_b1m_wd04_s42` | 06541 | 476 | 476 | `1.011096` | `1.010256` | 2.8319 / 16.98 | 847.5 | 22748 | — / — | `muon_step_fused / cwd / g=0.00` |
| `vba_n476_el_fast131_mceq_s42` | 06541 | 476 | 3808 | `1.005934` | `1.005188` | 2.8177 / 16.74 | 849.7 | 22748 | 17.80 / 3.506 | `muon_step_fused / cwd / g=0.00` |
| `mr_adamw8x_kpp_cepc_coh_b1m_wd04_s42` | 06541 | 476 | 476 | `0.997794` | `0.997063` | 2.7950 / 16.36 | 849.5 | 22805 | — / — | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n476_el_fast131_mceq_stack_s42` | 06541 | 476 | 3808 | `0.996496` | `0.995601` | 2.7909 / 16.30 | 855.6 | 22805 | 17.80 / 3.506 | `method_kw_pre / cepc_pe / g=0.35` |
| `coscale_b1m_b90_lr0061_wd0262_fast8x_stack_s42` | 06541 | 476 | 3808 | `0.994354` | `0.993584` | 2.7852 / 16.20 | 853.6 | 22805 | 21.98 / 3.595 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n476_el_fast131_b90_lr0061_mceq_stack_s42` | 06541 | 476 | 3808 | `0.991004` | `0.990124` | 2.7755 / 16.05 | 855.4 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n476_el_fast131_b90_lr0061_mceq_stack_r300_s42` | 06541 | 476 | 3808 | `0.991328` | `0.990500` | 2.7766 / 16.06 | 856.9 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `mr_adamw8x_kpp_cepc_coh_b1m_wd04_s101` | 06541 | 476 | 3808 | `0.999740` | `0.998941` | 2.8002 / 16.45 | 851.5 | 22805 | 14.41 / 3.594 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n476_el_fast131_b90_lr0061_mceq_stack_s101` | 06541 | 476 | 3808 | `0.989573` | `0.988730` | 2.7716 / 15.98 | 852.7 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `mr_adamw8x_kpp_cepc_coh_b1m_wd04_s202` | 06541 | 476 | 3808 | `1.000098` | `0.999392` | 2.8015 / 16.47 | 855.2 | 22805 | 14.41 / 3.594 | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_n476_el_fast131_b90_lr0061_mceq_stack_s202` | 06541 | 476 | 3808 | `0.991264` | `0.990400` | 2.7763 / 16.06 | 851.1 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_ctrl_b1m_stack_s303` | 06536_clean | 476 | 3808 | `0.999955` | `0.999329` | 2.8030 / 16.49 | 855.4 | 22805 | 14.41 / 3.594 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_unif_b1m_stack_s303` | 06536_clean | 476 | 3808 | `0.989159` | `0.988481` | 2.7726 / 16.00 | 855.4 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_ctrl_b1m_stack_s404` | 06536_clean | 476 | 3808 | `0.997402` | `0.996740` | 2.7957 / 16.37 | 854.3 | 22805 | 14.41 / 3.594 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_unif_b1m_stack_s404` | 06536_clean | 476 | 3808 | `0.992803` | `0.992103` | 2.7827 / 16.16 | 857.0 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_ctrl_b1m_stack_s505` | 06536_clean | 476 | 3808 | `1.003781` | `1.003140` | 2.8137 / 16.67 | 855.5 | 22805 | 14.41 / 3.594 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_unif_b1m_stack_s505` | 06536_clean | 476 | 3808 | `0.992274` | `0.991650` | 2.7814 / 16.14 | 855.1 | 22805 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_plain524k_s303` | 06536_clean | 953 | 953 | `0.996117` | `0.995389` | 2.7919 / 16.31 | 848.8 | 22804 | 28.72 / 3.546 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_plain524k_s404` | 06536_clean | 953 | 953 | `0.996196` | `0.995511` | 2.7923 / 16.32 | 854.9 | 22804 | 28.72 / 3.546 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_plain524k_s505` | 06536_clean | 953 | 953 | `0.993240` | `0.992647` | 2.7842 / 16.19 | 856.9 | 22804 | 28.72 / 3.546 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_smith476_fast131_mceq_coscale_stack_s42` | 06536_clean | 476 | 3808 | `0.990741` | `0.990039` | 2.7769 / 16.07 | 856.3 | 22805 | 25.44 / 3.504 | `method_kw_pre / cepc_pe / g=0.35` |
| `p6rev_wrms_el953_pertok_s42` | 06536_clean | 953 | 3812 | `0.990755` | `0.990025` | 2.7769 / 16.07 | 860.0 | 22748 | 35.63 / 3.502 | `muon_step_fused / cwd / g=0.00` |
| `p6rev_wrms_el953_mceq_s42` | 06536_clean | 953 | 3812 | `0.989781` | `0.989032` | 2.7741 / 16.02 | 857.6 | 22748 | 35.63 / 3.502 | `muon_step_fused / cwd / g=0.00` |
| `adamw_lr1.5e-3_s42` | 06541 | 953 | 953 | `1.071890` | `1.071191` | 3.0028 / 20.14 | 848.9 | 22900 | — / — | `adamw / — / g=0.00` |
| `adamw_lr3e-3_s42` | — | 953 | 953 | `1.051387` | — | 2.9460* / 19.03* | 835.3 | 22900 | — / — | `adamw / — / g=0.00` |
| `adamw_lr6e-3_s42` | 06541 | 953 | 953 | `1.077655` | `1.077014` | 3.0191 / 20.47 | 845.9 | 22900 | — / — | `adamw / — / g=0.00` |
| `p6rev_adamw_b1m_lr3e3_wd02_s42` | 06536_clean | 476 | 476 | `1.146965` | `1.146370` | 3.2154 / 24.91 | 846.9 | 22900 | 14.41 / 1.797 | `adamw / cwd / g=0.00` |
| `kpp_p0_b131k_wd005_s42` | 06541 | 3812 | 3812 | `0.983049` | `0.982334` | 2.7537 / 15.70 | 876.3 | 22688 | — / — | `kw_pre / — / g=0.00` |
| `mr_base_12L_b1m_wd04_s42` | 06541 | 476 | 476 | `0.960763` | `0.959902` | 2.6908 / 14.74 | 2209.0 | 25262 | — / — | `muon_step_fused / cwd / g=0.00` |
| `mr_adamw8x_kpp_cepc_coh_12L_b1m_wd04_s42` | 06541 | 476 | 476 | `0.938563` | `0.937720` | 2.6286 / 13.85 | 2223.3 | 25444 | — / — | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_135m_n476_el_fast131_b90_lr0061_mceq_stack_s42` | 06541 | 476 | 3808 | `0.931225` | `0.930360` | 2.6080 / 13.57 | 2232.4 | 25444 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
| `kpp_p0_12L_cwd_s42` | 06541 | 953 | 953 | `0.936733` | `0.935897` | 2.6235 / 13.78 | 2248.2 | 25282 | — / — | `kw_pre / cwd / g=0.00` |
| `mr_ref10pe_12L_524k_adamw4x_kpp_pe5_cepc_chb_coh_s42` | 06541 | 953 | 953 | `0.928496` | `0.927676` | 2.6005 / 13.47 | 2253.1 | 25444 | — / — | `method_kw_pre / cepc_pe / g=0.10` |
| `vba_135m_n953_el_fast131_mceq_stack_s42` | 06541 | 953 | 3812 | `0.927787` | `0.926965` | 2.5985 / 13.44 | 2251.9 | 25444 | 35.63 / 3.502 | `method_kw_pre / cepc_pe / g=0.10` |
| `mr_swiglu_base_b1m_wd04_s42` | 06541 | 476 | 476 | `1.035150` | `1.034437` | 2.8997 / 18.17 | 905.9 | 22423 | — / — | `muon_step_fused / cwd / g=0.00` |
| `mr_swiglu_adamw8x_stack_b1m_wd04_s42` | 06541 | 476 | 476 | `1.009823` | `1.009047` | 2.8286 / 16.92 | 911.2 | 22458 | — / — | `method_kw_pre / cepc_pe / g=0.35` |
| `vba_swiglu_n476_el_fast131_b90_lr0061_mceq_stack_s42` | 06541 | 476 | 3808 | `1.007761` | `1.006978` | 2.8228 / 16.82 | 915.2 | 22458 | 27.14 / 3.507 | `method_kw_pre / cepc_pe / g=0.35` |
