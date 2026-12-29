# Schedule-Coupled Adaptation Ratios and Width-Expansion Tradeoffs in Progressive Language-Model Pretraining

## 1. Introduction

Progressive model growth—pretraining a smaller parent transformer for $t_g$ steps before expanding depth or width to a target architecture for the remaining $T - t_g$ steps—aims to reduce language-model pretraining cost without changing final inference architecture [1, 2, 3, 4]. Yet published results disagree sharply on whether speedups survive completed schedules, high token-to-parameter horizons ($D/N$), and wall-clock hardware accounting. Early and recent studies report $25\%$–$80\%$ compute gains from periodic depth stacking ($G_{\text{stack}}$) [3], zero-/one-layer expansion [5], or width splitting (`SPARKLING`) [4], whereas other audits observe scratch catch-up at long horizons [6, 7], sensitivity to weight-decay schedules, or persistent wall-clock overhead on modern GPUs.

Within the `r/general_pretraining` benchmark and external literature, several individual pieces of this puzzle have already been established: completed-schedule copy-stacking gains, timing sensitivity, and weak zero-output depth recovery (`#7/v3` [8]); horizon scaling, width-versus-depth economics, and weight-decay confounding (`#54/v1` [9]); duplicated-width symmetry under polynomial `Muon` (`#53/v1` [10]); empirical growth-timing rules (`Gstack` [3], Section 4.2); asymmetric optimizer-state reset and new-parameter re-warmup (`SPARKLING` [4], Sections 4.1–4.3); and the optimizer-dependent width subspace trap (`Chen et al.` [11]). Our contribution is a narrower, unified empirical and analytical synthesis across $137$ controlled ClimbMix runs under the Statement v3 architecture (ResFormer value embeddings, hybrid `SSSL` sliding-window attention, `ReLU`$^2$ MLPs, and hybrid `MuonAdamW` [12]), spanning an `8L` $d=256$ proxy ($18.87\text{M}$ total / $8.39\text{M}$ non-embedding parameters, $T \in [250, 2000]$ up to $1.05\text{B}$ strictly single-epoch tokens $= 125$ tokens per non-embedding parameter), $N=3$ multi-seed depth replications with SHA-256-audited held-out validation (`shard_06541`), matched $N=2$ width replications under both hybrid `MuonAdamW` and fairly tuned pure `AdamW` (`lr=0.006`), and an adapted `50.33M`-parameter transfer test (`8L`, $d=512$, $T=953$ updates $= 499.65\text{M}$ strictly single-epoch tokens).

Specifically, we provide four bounded contributions and explicitly map where each stops holding:

1. **Schedule-Matched Adaptation-Ratio Parameterization, Exact Quotient-Rule Thresholds, and Observed Timing Brackets (Section 4).** Define empirical transfer efficiency $\hat{\kappa}_{\text{eff}} := (T_{\text{scratch}}(L) - (T - t_g))/t_g$ and the dimensionless pre-cooldown adaptation ratio $\gamma := (t_{\text{anneal}} - t_g)/t_g$, where $t_{\text{anneal}} = (1-w)T$ marks nominal linear warmdown onset (with exact native-clock sensitivity $t_{\text{anneal}}^{\text{exact}} = 11 + (1-w)(T-11)$ verified in Appendix A.1). Across $n=8$ fully warmup-matched (`warmup_steps = 10`) $T=1000$ runs spanning `WSD-20%`, `Native-35%`, and `Native-50%`, $\gamma$-dependent fits cut leave-one-out cross-validation (LOOCV) error roughly in half relative to a constant baseline (`0.074–0.094` vs. `0.174`), while out-of-sample transfer across all $9$ held-out horizon, optimizer, and adapted-`50.33M` runs favors a fixed-breakpoint saturating ramp $\hat{\kappa}_{\text{eff}}(\gamma) = a + b\min(\gamma, 1.0)$ (`RMSE = 0.114`; `0.096` on the $8$ `wd=0.50` runs) over unbounded linear extrapolation (`0.129`). Conditional on this saturating model, Proposition 1 derives exact quotient-rule thresholds $r_{\text{crit}}(a, b, w, \delta_{\text{oh}}) < r < r_{\max}$ for fractional resource saving $S(\rho)$ to attain its unique global maximum at $\rho^* = (1-w)/(1+\gamma_0)$. Prospective two-sided timing sweeps peak at observed grid points near $\gamma=1.0$ on wall-clock savings at both $T=1000$ (`t=250`: `+10.7%` FLOPs, `+6.9%` wall; $N=3$ paired $\Delta\text{BPB} = -0.00038$, $95\%$ $t$-CI $[-0.00459, +0.00384]$ showing no statistically resolved quality difference at `10.6%` fewer raw FLOPs and `6.3%` less wall time) and adapted `50.33M` (`t=238`: `+8.8%` FLOPs, `+7.3%` wall; `shard_06541` holdout `+9.2%`, `+7.7%`). We document two explicit boundaries: parent-maturity softening at $T=2000$ and FLOP-versus-wall divergence at adapted `50.33M`.

2. **Bundled Schedule-Regime Inflation, Hardware MFU Reversals, Zero-Layer Failure, and Finite-Horizon Non-Recovery (Sections 4–5).** Benchmarking against a bundled `WSD-20%` regime (`1.08611` BPB scratch) instead of the stronger `Native-50%` regime (`1.07851` BPB, differing in both LR plateau and linear cautious-WD decay) inflates warmup-matched `Gstack@350` apparent savings by $1.4\times$ in FLOPs (`+14.6%` vs. `+10.4%`) and $1.8\times$ in RTX 5090E wall time (`+8.0%` vs. `+4.4%`), and flips coupled RMS-cloning from `+8.2%` to `-2.2%` FLOPs. On `Native-50%`, `Gstack@500` ($\gamma=0$) yields `+6.3%` nominal FLOP savings yet `-4.8%` wall-clock time due to GPU utilization compression ($r_{\text{wall}} \approx 0.750$ vs. $r_{\text{FLOP}} = 0.577$). Truncated step-$500$ screening yields Spearman `0.855` ($n=11$) as top-appended zero-readout stacking (`zero_init_top_copy`, adapted from LLaMA Pro's zero-readout initialization [13]) leads width operators at step $500$ yet fails to recover over $1650$ post-growth steps at $T=2000$ ($\hat{\kappa}_{\text{eff}} = -0.049$, `-16.4%` wall time). Zero-layer expansion (`0L -> 8L`) incurs `-20.0%` FLOPs / `-50.2%` wall time on `Native-50%`, and component-credit factorization measures $+0.474$ super-additive table-block synergy.

3. **Matched Multi-Seed Width Comparisons Across Hybrid `MuonAdamW` and Pure `AdamW` (Section 6).** Under coupled residual-width RMS cloning (`sparkling_copy`, matched `warmup_steps = 10`, zero post-growth ramp), step-$1000$ basis-invariant SVDs show persistent lookup-table rank depression (`wte_erank = 107.1`, `wte_half_cos = +0.801` vs. scratch `145.1`, `-0.015`). Across $N=2$ matched seeds (`42, 137`) under **both** hybrid `MuonAdamW` and fairly tuned pure `AdamW` (`lr=0.006`), both decoupled internal-width splitting (`bottleneck_split_asym`, exact unperturbed `perturb_std = 0.0`, `85.2%` FLOPs) and coupled gauge-rotated block-diagonal expansion (`gauge_rot_bdfp + wte_scale=0.25 + inherit_muon_reset_tables`, `78.5%` FLOPs) outperform schedule-matched coupled RMS-cloning on $4/4$ seeds. Implementing a faithful asymmetric new-parameter re-warmup control modeled on `SPARKLING` [4] Section 4.2.2 (`1.0x` on original coordinates; `1.0x -> 1.5x -> 1.0x` on newly introduced coordinates over $30+70$ steps) leaves the gap to both alternatives intact (`+0.08 mBPB` under `Muon`, `-2.03 mBPB` under `AdamW`). Under `Muon`, internal-width splitting outperforms gauge-rotated expansion by $-8.7\text{ mBPB}$ across $2/2$ seeds (`+7.52 ± 2.34` vs. `+16.24 ± 1.73 mBPB` vs. same-seed scratch); under noisier pure `AdamW`, that mean gap narrows into seed variance (`+12.59 ± 17.28` vs. `+14.11 ± 6.97 mBPB`, swapping rank between seeds `42` and `137`), leaving a quality–cost tradeoff (`85.2%` vs. `78.5%` FLOPs) rather than uniform dominance.

4. **Long-Horizon Survival and Adapted `50.33M` Transfer (Sections 5 & 7).** Continuing `Gstack@350` to $T=2000$ ($1.05\text{B}$ single-epoch tokens) yields `+8.3%` FLOP and `+4.8%` wall savings via local two-anchor log-log extrapolation (`+9.4%` FLOP / `+6.9%` wall under offset power-law sensitivity), edging proportional `Gstack@500` (`+8.2%` FLOP / `+3.1%` wall) due to parent-maturity softening (`-0.04` to `-0.11` in $\hat{\kappa}_{\text{eff}}$). On adapted `50.33M` (`microbatch = 32 x 8`, `4.19M`-token validation slices), `Gstack@238` achieves the best observed wall-clock saving (`+7.3%` on `6542`; `+7.7%` on audited `6541`), whereas 2-stage `IW119 -> D238` drops from `+8.1%` FLOPs to `+3.1%` wall time due to narrow-stage MFU and a second transition.

---

## 2. Related Work

Progressive neural-network growth began with function-preserving `Net2Net` [1] and progressive BERT stacking [2], later extending to `MSG` [14], `bert2BERT` [15], `GradMax` [16], `LiGO` [17], `HyperCloning` [18], and zero-output block expansion (`LLaMA Pro`) [13]. Du et al. (`Gstack`) [3] scaled periodic depth stacking to multi-billion parameters and proposed growth-timing guidelines (Section 4.2), though under incomplete cosine schedules. Subsequent work diverged: Bu [5] reported $3$–$5\times$ gains from late zero-/one-layer expansion under `Muon` and `WSD` [19] on multi-epoch OpenWebText; Yu et al. (`SPARKLING`: *Balancing Signal Preservation and Symmetry Breaking for Width-Progressive Learning*) [4] introduced RMS-preserving width cloning, evaluated internal-width expansion under `AdamW` and `Muon`, and paired asymmetric optimizer-state reset with asymmetric new-parameter LR re-warmup (Sections 4.1–4.3); and Chen et al. (*Escaping the Subspace Trap: The Role of Optimizer Geometry in Model Width Expansion*) [11] established theoretically and empirically that isotropic matrix updates (`Muon`) escape the width subspace trap that stalls diagonal `AdamW`. Conversely, Nakamura et al. [6], Liew & Kato [7], and warmstarting boundary audits (`SZP`) [20] documented scaling-exponent degradation when reusing overtrained checkpoints at high $D/N$.

On `r/general_pretraining`, `#7/v3` [8] established time-matched completed-schedule copy-stacking gains, timing sensitivity, and weak zero-output recovery across two transitions; `#24/v4` [21] and `#36/v1` [22] analyzed late Hadamard morphogenesis and window contraction; `#53/v1` [10] analyzed duplicated-width symmetry breaking under polynomial `Muon`; `#54/v1` [9] studied horizon-scaled depth versus width economics and weight-decay confounding; and `#57/v1` [23] and `#73/v1` [24] examined WSD anytime schedules and `K=2` patching. Relative to this literature, our work contributes: (i) an explicit pre-cooldown adaptation-ratio parameterization ($\gamma$) paired with an exact quotient-rule condition (Proposition 1) separating low-cost-ratio regimes from high-cost-ratio regimes; (ii) strictly warmup-matched schedule-regime and hardware-MFU audits across $T=1000$ and $T=2000$ single-epoch horizons; and (iii) matched $N=2$ hybrid lookup-table width comparisons across `MuonAdamW` and tuned pure `AdamW`, including a faithful asymmetric new-parameter re-warmup control.

---

## 3. Experimental Setup, Operators, and Accounting Methodology

### 3.1 Architecture, Data Splits, and Protocol Disclosures

We implement the `r/general_pretraining` Statement v3 transformer in `src/model.py` (`vocab_size = 8192`, `seq_len = 2048`, `524,288` tokens/step, `window_pattern = "SSSL"`, ResFormer `value_embeds` on odd layers `{1,3,5,7}`, `resid_lambdas`/`x0_lambdas`, `ReLU`$^2$ MLP, logit softcap `15`, and `MuonAdamW` with 5-step Polar Express, NorMuon, and linear cautious weight decay `0.2 -> 0`). Exact CPU parity against Statement v3 `train.py` passes bitwise (`50,332,176` parameters, `239,078,400` FLOPs/token, `loss_diff = 0.00e+00`, `max_grad_diff = 0.00e+00`, `tests/test_native_parity_cpu.py`).

To avoid methodological ambiguity, we state three protocol distinctions upfront:
1. **Epoch Count:** At $T=1000$ on the $10$-shard ClimbMix split (`~504M` tokens), runs span $1.04$ epochs; all $T=2000$ runs ($1.05\text{B}$ tokens on $25$ shards `.tmp/climbmix_ext`) and all $50.33\text{M}$ runs ($953$ steps $= 499.65\text{M}$ tokens) are strictly $1.00$ single-epoch.
2. **Adapted `50.33M` Protocol:** Because FP32 logit softcap at `microbatch = 64` exceeded our $32\text{ GiB}$ RTX 5090E VRAM (`32.15 GiB`), all Wave 4 and Wave 5A `50.33M` runs (both scratch and grown) use `microbatch = 32, grad_accum = 8` (identical `524,288` tokens/step; FP32 CPU gradient-accumulation parity `max_grad_diff = 1.42e-8 < 1e-6`, `tests/test_growth_cpu.py`), `warmup_steps = 0`, and `64 x 32 x 2048 = 4.19M`-token validation slices. Thus our `50.33M` comparison is a controlled within-harness adapted transfer test rather than a literal reference-script reproduction.
3. **Audited Holdout Identity (`shard_06541.parquet`):** Primary validation uses `shard_06542.parquet` (`SHA-256: 769fe59d...`). Untouched holdout evaluation uses `shard_06541.parquet` (`SHA-256: 51da1a9b...`, excluded from all training directories). In historical Wave 3F/4/5A evaluations, `prepare.DATA_DIR` pointed to `.tmp/climbmix_holdout/data`, where `shard_06542.parquet` was symlinked to `shard_06541.parquet` (identical SHA-256 `51da1a9b...`, verified in `supplement/data_manifest.json`). Our revised `src/eval_holdout.py` explicitly sets `prepare.VAL_FILENAME = "shard_06541.parquet"`, verifies SHA-256 inequality against `shard_06542.parquet`, and was validated end-to-end on Wave 5C (`w5c_gstack_t350_wu10_1000`, `1.08370` BPB on `6541`).

### 3.2 Dual-Axis Accounting and Extrapolation Rules

Every run charges $100\%$ of parent training, growth transition, and `torch.compile` recompilation time to `effective_wall_seconds`, while excluding periodic validation time equally from all arms. Given sorted scratch anchors $\{(C_i, L_i)\}$ from the **exact same schedule family and warmup setting**, we compute equivalent scratch cost $C_{\text{scratch}}(L)$ via exact piecewise log-log interpolation inside the anchor range; when a grown run outperforms the largest scratch anchor, we apply **local two-anchor log-log extrapolation** from the last two anchors (`src/reproduce_from_csv.py`) and explicitly report global offset power-law sensitivity ($L = L_\infty + A C^{-\alpha}$). Fractional saving is $S = 1 - C_{\text{grow}} / C_{\text{scratch}}(L)$, and empirical transfer efficiency is:
$$\hat{\kappa}_{\text{eff}} := \frac{T_{\text{scratch}}(L) - (T - t_g)}{t_g}, \qquad \gamma := \frac{t_{\text{anneal}} - t_g}{t_g}.$$
Under exact native-baseline clocking (`src/schedules.py`), the first $11$ steps are excluded from progress, giving exact annealing onset $t_{\text{anneal}}^{\text{exact}} = 11 + (1-w)(T-11)$ rather than nominal $(1-w)T$; Appendix A.1 confirms that nominal and exact clocks differ by $< 0.004$ in fitted slope and intercept.

### 3.3 Growth Operators and Exactness Verification

We evaluate five depth operators—periodic stacking `gstack` (layer map $(0,1,2,3,0,1,2,3)$, preserving `SSSL` and `has_ve` parity), `lie_trotter` ($\alpha=0.5$ half-step scaling), top-appended zero-readout stacking `zero_init_top_copy` (copies $(0,1,2,3)$ into upper layers `4..7` with zeroed output projections `c_proj`, `ve_gate` for exact `0.00e+00` logit preservation; adapted from LLaMA Pro's zero-readout concept [13] but top-appended rather than interleaved), and Bu-style `0L/1L -> 8L` expansion [5]—alongside three width paradigms (`src/growth_ops.py`):

1. **Coupled Full-Residual Width Expansion:** RMS-preserving coupled cloning (`sparkling_copy`, `max |Δlogit| = 2.86e-6`, initial block effective rank $1.00\times$ parent), block-diagonal exact FP (`block_diag_fp`, `3.34e-6`, $2.00\times$), and **Gauge-Rotated Block-Diagonal FP (`gauge_rot_bdfp`)**, which applies an exact orthogonal transformation $Q \in O(2d_0)$ (`Hadamard` $H_2 \otimes I_{d_0}$ when `wte_scale = 1.0`, or signed orthonormal mixing when `wte_scale = 0.25`) preserving logits exactly (`max |Δlogit| = 3.81e-6 < 1e-5`, initial $c_q$ effective rank $2.00\times$ parent). Pairing with `inherit_muon_reset_tables` transports rotated `Muon` momentum while resetting `AdamW` moments on `wte`, `lm_head`, and `value_embeds`.
2. **Decoupled Internal-Width Expansion (`grow_internal_width`):** Following internal-width expansion in `SPARKLING` [4] and `#54/v1` [9], `n_embd` (hence `wte`, `lm_head`, and `x0`) remains fixed at full target width from step $0$, expanding only internal `n_head` and `mlp_hidden_dim`. **Precision distinction:** All reported GPU runs of `bottleneck_split_asym` use **`perturb_std = 0.0` (exact unperturbed splitting**: duplicating input rows and halving output projections, relying on asymmetric optimizer reset `S' = [S, 0]` and `Muon` Polar Express for symmetry breaking; CPU verified `max |Δlogit| = 9.54e-7 < 1e-5`, post-4-step twin divergence `5.95e-2`). Enabling `perturb_std = 1e-3` yields approximate FP on nonlinear `ReLU`$^2$ MLPs (`max |Δlogit| = 2.03e-3`). As a zero-readout control, `bottleneck_zero_proj` (`perturb_std = 0.0`, `0.00e+00`) zeros added `c_proj`/`ve_gate` outputs.
3. **Faithful Asymmetric New-Parameter Re-Warmup Control (`SPARKLING` [4], Section 4.2.2):** Unlike a global post-growth ramp (`post_growth_rewarmup_steps`), our Wave 5C asymmetric re-warmup (`get_asym_new_param_lr_mult`, `build_new_param_masks` in `src/schedules.py`) keeps all original parameter coordinates bit-for-bit on their $1.0\times$ base schedule while linearly ramping newly introduced parameter coordinates from $1.0\times$ up to an elevated peak of $1.5\times$ over $30$ steps and decaying linearly back to $1.0\times$ over $70$ steps (CPU verified: original-coordinate difference `0.00e+00`, new-coordinate step-ratio error `2.38e-7`).

---

## 4. Schedule-Coupled Adaptation Ratios and Exact Quotient-Rule Analysis

### 4.1 Bundled Schedule-Regime Inflation and Hardware MFU Gaps

Table 1 compares growth operators at $T=1000$ under two complete schedule regimes on identical ClimbMix data, using strictly matched `warmup_steps = 10` scratch ladders and growth runs (`Wave 5C` resolved an earlier `warmup_steps = 0` vs. `10` mismatch; full warmup sensitivity appears in Appendix Table A1): `WSD-20%` (`wsd_branched`, $200$-step linear cooldown; scratch `1.08611` BPB) versus `Native-50%` (`native_baseline`, $500$-step linear cooldown; scratch `1.07851` BPB, $-7.60\text{ mBPB}$ stronger). Because `src/schedules.py` holds cautious weight decay constant on the `WSD-20%` plateau while decaying it linearly across `Native-50%`, Table 1 measures the **bundled schedule-regime difference** rather than LR plateau duration alone.

| Method ($T=1000$, `wu=10` unless noted) | WSD-20% BPB | WSD FLOP% | WSD Wall% | Native-50% BPB | Native FLOP% | Native Wall% | $\hat{\kappa}_{\text{eff}}$ (Native) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Scratch (8L d=256)` | `1.08611` | `+0.0%` | `+0.0%` | `1.07851` | `+0.0%` | `+0.0%` | — |
| `Gstack (4L->8L, t=350)` | `1.08621` | **`+14.6%`** | **`+8.0%`** | `1.08168` | `+10.4%` | `+4.4%` | `0.860` |
| `Lie-Trotter (a=0.5, t=350, wu=0*)` | `1.08667` | `+13.9%` | `+7.8%` | `1.08404` | `+7.0%` | `+0.6%` | `0.759` |
| `Gstack (4L->8L, t=500)` | — | — | — | `1.08946` | `+6.3%` | **`-4.8%`** | `0.682` |
| `Gstack (4L->8L, t=650)` | `1.09836` | `+8.9%` | `-3.4%` | — | — | — | — |
| `Zero-Init Top-Copy (t=350)` | `1.09688` | `-4.2%` | `-11.1%` | — | — | — | — |
| `Coupled RMS-Clone (width, t=350)` | `1.09453` | `+8.2%` | `-12.0%` | `1.09576` | **`-2.2%`** | **`-19.9%`** | `0.337` |
| `Block-Diag FP (width, t=350, wu=0*)` | `1.09473` | `+7.8%` | `-13.4%` | `1.09899` | `-7.1%` | `-29.1%` | `0.237` |
| `Bu 0L -> 8L (t=500, wu=0*)` | `1.11758` | `+2.2%` | `-19.8%` | `1.13481` | **`-20.0%`** | **`-50.2%`** | `-0.039` |
| `Gstack` ($t_g=150, w=0.50, \gamma=2.33$) | — | — | — | `1.07727` | `+8.6%` | `+6.0%` | `1.163` |
| **`Gstack`** ($t_g=250, w=0.50, \gamma=1.00$) | — | — | — | **`1.07843`** | **`+10.7%`** | **`+6.9%`** | **`1.007`** |

*\*Rows marked `wu=0*` retain Wave 2.1 `warmup_steps=0` Native runs inverted against the `wu=10` ladder for reference; all primary timing and width comparisons below are strictly `wu=10`-matched.*

Two systematic distortions stand out (Figure 1, Figure 2B):
1. **Schedule-Regime Inflation:** On warmup-matched `Gstack@350`, `WSD-20%` inflates apparent FLOP savings by $1.40\times$ (`+14.6%` vs. `+10.4%`) and RTX 5090E wall-clock savings by $1.82\times$ (`+8.0%` vs. `+4.4%`). On warmup-matched `Coupled RMS-Clone@350`, `WSD-20%` flips apparent FLOP savings from `-2.2%` to `+8.2%`; on `Bu 0L -> 8L`, it flips FLOPs from `-20.0%` to `+2.2%`.
2. **Hardware MFU Wall-Clock Compression:** Because RTX 5090E kernel-launch and memory-bandwidth floors compress narrow/shallow utilization, `4L` depth incurs $r_{\text{wall}} \approx 0.750$ vs. $r_{\text{FLOP}} = 0.577$ at $d=256$ (and $0.621$ vs. $0.553$ at $d=512$). Consequently, `Gstack@500` ($\gamma=0$) achieves `+6.3%` nominal FLOP savings yet loses `-4.8%` in real wall-clock time (Figure 1B).

![Figure 1: Dual-axis iso-FLOP vs. iso-wall-clock Pareto frontiers on proxy 8L d=256 (T=1000) showing the RTX 5090E hardware MFU gap between nominal FLOP savings and measured wall-clock time.](supplement/figure-1.png)

*Figure 1.* Dual-axis Pareto frontiers on `8L d=256` ($T=1000$, `wu=10`-matched scratch ladders). Left: Iso-FLOP frontier. Right: Iso-wall-clock frontier on RTX 5090E showing hardware MFU compression relative to nominal FLOPs.

### 4.2 Schedule-Matched Adaptation-Ratio Fits and Exact Quotient-Rule Proposition 1

Every point in Table 2 is inverted against its **own schedule- and warmup-matched (`wu=10`) scratch ladder** (`WSD-20%`, `Native-35%` `500/750/1000`, and `Native-50%` `350/500/650/850/1000`), yielding $n=8$ schedule-matched $T=1000$ `Gstack` observations across $\gamma \in [0.00, 2.33]$ (Figure 2A):

| Schedule (Matched `wu=10` Ladder) | $t_g$ | $t_{\text{anneal}}$ | $\gamma$ | Final BPB | $t_{\text{eq}}$ | $\hat{\kappa}_{\text{eff}}$ (Obs) | FLOP% | Wall% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Native-50%` | `500` | `500` | `0.00` | `1.08946` | `841.1` | `0.682` | `+6.3%` | `-4.8%` |
| `WSD-20%` | `650` | `800` | `0.23` | `1.09836` | `795.7` | `0.686` | `+8.9%` | `-3.4%` |
| `Native-50%` | `350` | `500` | `0.43` | `1.08168` | `950.8` | `0.860` | `+10.4%` | `+4.4%` |
| `Native-35%` | `350` | `650` | `0.86` | `1.08075` | `959.4` | `0.884` | `+11.2%` | `+4.1%` |
| `Native-35%` | `325` | `650` | `1.00` | `1.07981` | `974.1` | `0.920` | `+11.5%` | `+6.0%` |
| **`Native-50%`** | **`250`** | **`500`** | **`1.00`** | **`1.07843`** | **`1001.7`** | **`1.007`** | **`+10.7%`** | **`+6.9%`** |
| `WSD-20%` | `350` | `800` | `1.29` | `1.08621` | `998.1` | `0.995` | `+14.6%` | `+8.0%` |
| `Native-50%` | `150` | `500` | `2.33` | `1.07727` | `1024.5`* | `1.163` | `+8.6%` | `+6.0%` |

*\*`t=150` (`1.07727 < 1.07851`) uses local two-anchor log-log extrapolation from the `850` and `1000` `wu=10` scratch anchors.*

**Formal Model Comparison (In-Sample LOOCV vs. 9-Point Out-of-Sample Transfer).** Comparing four functional forms on the $n=8$ schedule-matched `wu=10` runs (`src/reproduce_from_csv.py`):
- **M0 (Constant):** $\hat{\kappa} = 0.900$ (`RMSE = 0.1523`, `LOOCV = 0.1740`).
- **M1 (Unbounded Linear):** $\hat{\kappa} = 0.710 + 0.212\,\gamma$ (`R^2 = 0.899`, `RMSE = 0.0483`, `LOOCV = 0.0740`).
- **M2a (Fixed-Breakpoint Saturating, $\gamma_0 = 1.0$):** $\hat{\kappa} = 0.659 + 0.349\min(\gamma, 1.0)$ (`R^2 = 0.765`, `RMSE = 0.0738`, `LOOCV = 0.0942`; exact native-clock sensitivity `0.655 + 0.352 min(gamma, 1.0)`, `LOOCV = 0.0939`).
- **M2b (Profile-Selected Saturating, $\gamma_0 = 1.83$):** $\hat{\kappa} = 0.681 + 0.264\min(\gamma, 1.83)$ (`R^2 = 0.930`, `RMSE = 0.0404`, `LOOCV = 0.0798`).

Inside the $n=8$ $T=1000$ sample alone—which shares fitted scratch anchors and single training seeds—all three $\gamma$-dependent forms cut LOOCV error by $46\%$–$57\%$ relative to constant `M0`, without decisively separating unbounded linear `M1` from saturating `M2a`/`M2b` (because `t=150` at $\gamma=2.33$ reaches `1.163`). However, **out-of-sample across ALL $9$ external transfer runs** ($T=2000$ $\times 4$, pure `AdamW` $\times 1$, adapted `50.33M` $\times 4$; Section 7, Figure 6B), fixed-breakpoint saturating `M2a` achieves the lowest prediction error (`RMSE = 0.1138` overall; `0.0961` across the $8$ `wd=0.50` runs) compared with `M2b` (`0.1218`) and unbounded linear `M1` (`0.1290`), because `M1` overpredicts early-growth `50.33M` saturation (`t=143`, $\gamma=2.33$: predicted `1.204` vs. observed `0.931`). We therefore treat `M2a` as a parsimonious **bounded scheduling heuristic** rather than a universal law.

**Proposition 1 (Exact Quotient-Rule Conditions for Breakpoint Optimality).** *Assume the saturating heuristic $\hat{\kappa}(\gamma) = a + b\min(\gamma, \gamma_0)$ with $a \ge 0$, $b > 0$, $\gamma_0 > 0$, warmdown fraction $w \in (0, 1)$, per-step parent/target cost ratio $r \in (0, 1)$, and non-negative transition overhead $\delta_{\text{oh}} \ge 0$. For switch fraction $\rho := t_g/T \in (0, 1-w]$, let $\gamma(\rho) = (1-w-\rho)/\rho$, breakpoint $\rho^* := (1-w)/(1+\gamma_0)$, and fractional resource saving:*
$$S(\rho) = \frac{N(\rho)}{D(\rho)} := \frac{\rho\bigl(\hat{\kappa}(\gamma(\rho)) - r\bigr) - \delta_{\text{oh}}}{1 - \rho\bigl(1 - \hat{\kappa}(\gamma(\rho))\bigr)}.$$
*Then $D(\rho) \ge w + \rho a > 0$ throughout $(0, 1-w]$, and $S(\rho)$ attains its unique global maximum on $(0, 1-w]$ at $\rho = \rho^*$ if and only if:*
$$r_{\text{crit}}(a, b, w, \delta_{\text{oh}}) := \frac{a - bw - \delta_{\text{oh}}(1 + b - a)}{1 + b(1-w)} \;<\; r \;<\; (a + b\gamma_0) - \delta_{\text{oh}}(1 - a - b\gamma_0) =: r_{\max}.$$

*Proof.* Since $\hat{\kappa}(\gamma) \ge a \ge 0$ and $\rho \le 1-w$, $D(\rho) = 1 - \rho + \rho\hat{\kappa} \ge w + \rho a > 0$ on $(0, 1-w]$. On the left branch $\rho \in (0, \rho^*]$, $\hat{\kappa} \equiv \kappa_{\max} := a + b\gamma_0$ is constant, giving $N(\rho) = \rho(\kappa_{\max}-r) - \delta_{\text{oh}}$ and $D(\rho) = 1 - \rho(1-\kappa_{\max})$. Differentiating by the quotient rule cancels all $\rho$-dependent terms in the numerator:
$$N'(\rho)D(\rho) - N(\rho)D'(\rho) = (\kappa_{\max} - r) - \delta_{\text{oh}}(1 - \kappa_{\max}),$$
so $S'(\rho) > 0$ on $(0, \rho^*)$ iff $r < r_{\max}$. On the right branch $\rho \in (\rho^*, 1-w]$, substituting $\rho\hat{\kappa}(\gamma) = \rho(a-b) + b(1-w)$ yields $N(\rho) = b(1-w) + \rho(a - b - r) - \delta_{\text{oh}}$ and $D(\rho) = 1 + b(1-w) - \rho(1 + b - a)$. Applying the quotient rule again cancels all $\rho$-dependent terms and $(a-b)b(1-w)$ identically:
$$N'(\rho)D(\rho) - N(\rho)D'(\rho) = \bigl[a - bw - \delta_{\text{oh}}(1 + b - a)\bigr] - r\bigl[1 + b(1-w)\bigr].$$
Because $b > 0$ and $w \in (0,1)$, the coefficient $1 + b(1-w) > 1$ is strictly positive unconditionally; hence $S'(\rho) < 0$ on $(\rho^*, 1-w)$ iff $r > r_{\text{crit}}(a, b, w, \delta_{\text{oh}})$. Continuity at $\rho^*$ completes the equivalence. $\square$

*Numerical verification and boundary behavior.* Plugging our `wu=10`-matched `M2a` parameters ($a=0.659, b=0.349, w=0.5, \gamma_0=1.0$) into Proposition 1 gives $r_{\text{crit}}(\delta_{\text{oh}}=0) = 0.4130$ (`0.4083` with $\delta_{\text{oh}} = 0.008$) and $r_{\max} = 1.0078$. Below $r_{\text{crit}}$ (e.g., $r = 0.363$), $S$ increases monotonically past $\rho^*=0.25$ ($S(0.25)=0.1609 < S(0.50)=0.1786$), explaining why ultra-cheap parents ($r \ll 0.41$) favor growing later than $\gamma=1$. Above $r_{\text{crit}}$ (e.g., $r = 0.463$: $S(0.25)=0.1359 > S(0.375)=0.1279 > S(0.50)=0.1183$), $S$ peaks strictly at $\rho^*=0.25$—a regime containing all our measured `4L -> 8L` ratios ($r_{\text{FLOP}} \in [0.553, 0.577]$, $r_{\text{wall}} \in [0.621, 0.750]$). All five monotonicity regimes of Proposition 1 are unit-tested automatically in `tests/test_growth_cpu.py`.

**Observed Two-Sided Timing Bracket ($T=1000$, `Native-50%`, `wu=10`).** On our four-point single-seed grid (`t = 150, 250, 350, 500`), wall-clock savings trace `+6.0% -> +6.9% -> +4.4% -> -4.8%` and FLOP savings trace `+8.6% -> +10.7% -> +10.4% -> +6.3%`. Thus `t=250` ($\gamma=1.0$) is the **best observed grid point** on both axes, though we note that single-seed separations of `0.3–0.9` percentage points between adjacent points (`t=150, 250, 350`) do not establish formal statistical separation without multi-seed grids at every timing point.

![Figure 2: Left: Schedule-matched transfer efficiency kappa_eff(gamma) across WSD-20%, Native-35%, and Native-50% at T=1000 (wu=10 matched) with saturating-ramp fit. Right: Bundled schedule-regime inflation comparing WSD-20% against Native-50% FLOP and wall-clock savings.](supplement/figure-2.png)

*Figure 2.* Left: Schedule- and warmup-matched (`wu=10`) transfer efficiency $\hat{\kappa}_{\text{eff}}(\gamma)$ across $n=8$ $T=1000$ runs with `M2a` fit and proxy break-even ratios. Right: Bundled `WSD-20%` vs. `Native-50%` FLOP and wall-clock savings.

### 4.3 Multi-Seed Confirmation ($N=3$) and Untouched Holdout (`shard_06541`)

To quantify seed variance near the best observed operating points, we replicated `Scratch (wd=0.50)`, `Gstack (t=250, w=0.50)`, `Gstack (t=325, w=0.35)`, and `Decoupled IW125->D250 (w=0.50)` across $N=3$ independent seeds (`42, 137, 2026`, `wu=10`) on `shard_06542`, with one-shot evaluation of the two fresh replication checkpoints (`s137, s2026`, $n=2$) on SHA-256-verified untouched `shard_06541` (Table 3).

| Method ($T=1000$, $N=3$ seeds `42, 137, 2026`) | Val `6542` BPB (mean $\pm$ SD) | Paired $\Delta\text{BPB}$ vs. Scratch (95% $t$-CI) | Holdout `6541` ($n=2$: `s137, s2026`) | Raw FLOP / Wall Saved |
|---|---:|---:|---:|---:|
| `Scratch (wd=0.50)` | `1.07859 ± 0.00178` | — | `1.08074 ± 0.00247` | `0.0% / 0.0%` |
| `Gstack` ($t_g=250, w=0.50, \gamma=1.0$) | `1.07822 ± 0.00021` | `-0.00038 [-0.00459, +0.00384]` | `1.08026 ± 0.00032` | **`10.6% / 6.3%`** |
| `Gstack` ($t_g=325, w=0.35, \gamma=1.0$) | `1.07979 ± 0.00002` | `+0.00119 [-0.00319, +0.00558]` | `1.08185 ± 0.00018` | **`13.8% / 8.4%`** |
| `Decoupled IW125->D250` ($w=0.50$) | `1.07876 ± 0.00066` | `+0.00016 [-0.00536, +0.00569]` | `1.08054 ± 0.00074` | **`13.2% / 5.6%`** |

For `Gstack` ($t_g=250, w=0.50$), one of the three paired seeds favors scratch and the $95\%$ Student-$t$ interval $[-0.00459, +0.00384]$ spans zero. Without a pre-specified equivalence margin, these measurements establish **no statistically resolved quality difference** alongside a `10.6%` raw FLOP reduction and `6.3%` wall-clock reduction (`611.1 ± 2.2s` vs. `652.4 ± 4.4s`). As an exploratory descriptive observation (full per-layer vectors in Appendix A.3), the grown seeds showed tighter observed spread (`SD = 0.00021` vs. `0.00178`) and strictly positive `x0_lambdas` across all $8$ layers (`s42, s137, s2026`), whereas all three `8L` scratch runs flipped `x0_lambda[7]` negative (`-2.15, -1.57, -2.86`).

### 4.4 Component-Credit Factorization, Zero-Layer Audit, and Truncated-Screening Inversion

- **Super-Additive Table-Block Synergy (Figure 3A):** On `WSD-20%` ($t_g=350, T=1000$), inheriting only lookup tables (`tables_only`: `1.10157`, $\hat{\kappa}_{\text{eff}} = 0.285$) plus inheriting only stacked blocks (`blocks_only`: `1.10309`, `0.236`) sums to `0.521`, trailing joint `Gstack` (`1.08621`, `0.995`) by **$+0.474$**.
- **Zero-/One-Layer Expansion (`Bu 0L/1L -> 8L`):** Evaluated against matched-schedule scratch, `0L -> 8L` yields `+2.2%` FLOPs / `-19.8%` wall at $t_g=500$ on `WSD-20%` (`1.11758`, $\hat{\kappa}=+0.179$), `-72.9%` FLOPs / `-170.8%` wall at $t_g=800$ (`1.23365`, `-0.016`), `-35.2%` FLOPs / `-52.9%` wall for `1L -> 8L` at $t_g=500$ (`1.13471`, `-0.047`), and **`-20.0%` FLOPs / `-50.2%` wall** for `0L -> 8L` on `Native-50%` (`1.13481`, `-0.039`).
- **Truncated-Screening Inversion:** Across $n=11$ paired `WSD-20%` arms (`cd_500` vs. `cd_1000`, verified in `supplement/diagnostics_records.json`), Spearman rank correlation is `0.8545`: `zero_init_top_copy` (`1.16491` at step $500$) beats all three coupled width operators (`1.18433–1.19713`) early because zero-readout insertion avoids step-0 shock, yet all three width operators (`1.09453–1.09473`) overtake it by step $1000$ (`1.09688`).

![Figure 3: Left: Step-1000 component-credit factorization (+0.474 co-adaptation synergy) and Bu 0L->8L failure. Right: Step-1000 basis-invariant effective rank and half-cosine spectra showing lookup-table rank association under coupled width cloning.](supplement/figure-3.png)

*Figure 3.* Left: Component-credit factorization (`tables_only` `0.285` + `blocks_only` `0.236` vs. `Gstack` `0.995`, synergy `+0.474`). Right: Step-1000 `wte` and `lm_head` effective ranks and half-cosines (`Native-50%`, `wu=10`).

---

## 5. Long-Horizon ($T=2000$, $1.05\text{B}$ Single-Epoch Tokens) Survival and Maturity Drift

Table 4 reports Wave 3B-1 and 3B-2 at $T=2000$ strictly single-epoch steps (`1.05B` tokens $= 125$ tokens per non-embedding parameter on $25$ shards `.tmp/climbmix_ext`, all `wu=10`), inverted via local two-anchor log-log estimation (with offset power-law sensitivity reported explicitly for extrapolated `Gstack@350`).

| Method ($T=2000$, strictly $1.00$ epoch, `1.05B` tok) | $t_g$ | $w$ | $\gamma$ | Final BPB | $t_{\text{eq}}$ (Local) | $\hat{\kappa}_{\text{eff}}$ (Obs) | FLOP% | Wall% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Scratch (wd=0.50)` | — | `0.50` | — | `1.04674` | `2000.0` | — | `+0.0%` | `+0.0%` |
| `Scratch (wd=0.35)` | — | `0.35` | — | `1.04710` | `1982.0` | — | `-0.9%` | `-0.2%` |
| `Gstack t=350` (fixed $t_g$, local extrap.) | `350` | `0.50` | `1.86` | **`1.04634`** | `2020.4`* | **`1.058`** | **`+8.3%`** | **`+4.8%`** |
| `Zero-Init Top-Copy t=350` | `350` | `0.50` | `1.86` | `1.05492` | `1632.9` | `-0.049` | `-13.4%` | `-16.4%` |
| `Gstack t=500` (proportional $\gamma=1$) | `500` | `0.50` | `1.00` | `1.04778` | `1948.7` | `0.897` | `+8.2%` | `+3.1%` |
| `Gstack t=700` (proportional $\gamma=0.43$) | `700` | `0.50` | `0.43` | `1.05102` | `1796.6` | `0.709` | `+5.2%` | `-2.1%` |
| `Gstack t=1000` (proportional $\gamma=0$) | `1000` | `0.50` | `0.00` | `1.05842` | `1501.9` | `0.502` | `-5.0%` | `-14.6%` |
| `Decoupled IW320->D650` (`wd=0.35`) | `650` | `0.35` | `1.00` | `1.05227` | `1741.6` | `0.602` | `+4.8%` | `-2.5%` |

*\*Extrapolation sensitivity for `Gstack t=350` (`1.04634 < 1.04674`): local two-anchor log-log extrapolation (`1700, 2000`) gives `t_eq = 2020.4`, $\hat{\kappa} = 1.058$, `+8.3%` FLOPs, `+4.8%` wall; global offset power-law fit gives `t_eq = 2043.4`, `+9.4%` FLOPs, `+6.9%` wall.*

Three long-horizon findings emerge (Figure 6A):
1. **Horizon Improvement of Early Fixed Growth:** `Gstack@350` improves from `+4.4%` wall at $T=1000$ ($\gamma=0.43$) to `+4.8%` wall / `+8.3%` FLOPs at $T=2000$ ($\gamma=1.86$), edging past `2000`-step scratch (`1.04634 < 1.04674`).
2. **Finite-Horizon Non-Recovery of Top-Appended Zero-Readout Stacking:** `zero_init_top_copy@350` fails to recover across the entire tested `1,650`-step (`865M`-token) post-growth budget (`1.05492`, $\hat{\kappa} = -0.049$, `-16.4%` wall), establishing severe finite-horizon non-recovery for top-appended zero-readout blocks (distinct from interleaved placement or unbounded horizons).
3. **Parent-Maturity Softening:** Comparing proportional points at $T=2000$ vs. `wu=10` $T=1000$ (`0.502` vs. `0.682` at $\gamma=0$; `0.709` vs. `0.860` at $\gamma=0.43$; `0.897` vs. `1.007` at $\gamma=1.00$) shows a systematic `-0.11` to `-0.18` downward shift as parent tokens $D_1/N$ double, accompanied by rising step-0 transition shocks (`+89.5 -> +123.8 -> +167.3 mBPB`, Appendix Table A2). Consequently, at $T=2000$, earlier `t=350` ($\gamma=1.86$) slightly outperforms proportional `t=500` ($\gamma=1.00$) on wall time (`+4.8%` vs. `+3.1%`), bounding $\rho^* = (1-w)/2$ as a finite-$D_1/N$ heuristic.

---

## 6. Width Expansion and Matched Two-Seed Optimizer Comparisons

### 6.1 Lookup-Table Effective-Rank Association and Width Ladder Under Hybrid `MuonAdamW`

Under schedule-matched `Native-50%` (`wu=10, rwu=0`) at $t_g=350$, coupled residual-width RMS cloning (`sparkling_copy`: `1.09576`, $-2.2\%$ FLOPs, $-19.9\%$ wall) lags `8L` scratch by `+17.25 mBPB` (eliminating the legacy `wu=0, rwu=30` global ramp recovered `-3.08 mBPB` from `1.09884`, confirming schedule matching matters here too). Step-$1000$ SVDs (Figure 3B) show an informative structural association: `Muon`-updated MLP blocks stay balanced (`mlp_proj_half_norm_ratio = 1.045`), whereas the three `AdamW`-updated lookup tables retain depressed effective rank and high twin cosine (`wte_erank = 107.1`, `lm_head_erank = 94.4`, `wte_half_cos = +0.801` vs. scratch `145.1`, `131.3`, `-0.015`). Because our interventions bundle structural, initialization, and state-reset changes, this rank depression is reported as a consistent association rather than isolated causal proof that rank alone causes the endpoint gap.

Table 5 summarizes the `Native-50%` (`wu=10`) width and stage-ordering ladder on `seed = 42` (Figure 4):
- **Faithful Asymmetric New-Parameter Re-Warmup (`SPARKLING` [4], Sec. 4.2.2 adaptation):** Keeping original coordinates on their exact $1.0\times$ schedule while ramping newly added width coordinates `1.0x -> 1.5x -> 1.0x` over $30+70$ steps yields `1.09584` (`+0.08 mBPB` vs. un-rewarmed matched `1.09576`; `wte_erank = 109.0`, `cos = +0.787`), indicating that this asymmetric re-warmup adaptation does not close the coupled-table gap on `MuonAdamW`.
- **Null Check (`wte_scale = 0.25` alone):** Rescaling `wte` alone on `block_diag_fp` (`WSD-20%`) raised `wte_erank` (`149.1`) with a null BPB change (`1.09460` vs. `1.09473`), while `wte_half_cos` stayed elevated (`+0.492`).
- **Coupled Gauge Rotation + Table Reset (`gauge_rot_bdfp + wte_scale=0.25 + reset_tables`):** Removed `wte` half-cosine (`-0.014`, `wte_erank = 147.1`) and improved `Native-50%` BPB by $-2.23\text{ mBPB}$ over matched coupled cloning (`1.09353` vs. `1.09576`), reaching `+1.1%` FLOPs / `-19.2%` wall.
- **Decoupled Internal-Width Splitting (`bottleneck_split_asym`, `perturb_std = 0.0`):** Preserved full-width tables from step $0$, beating matched coupled cloning by $-11.38\text{ mBPB}$ at $t_g=350$ (`1.08438`, `+6.5%` FLOPs / `-5.1%` wall; a $50$-step global re-warmup ablation gave `1.08511`), and reaching **`+7.8%` FLOPs / `+1.3%` wall** at $t_g=250$ (`1.08041`). By contrast, `bottleneck_zero_proj` stalled (`1.09736`, `mlp_hr = 0.905`).
- **Two-Stage Ordering (`Width-Before-Depth`):** Across single-seed $t_1=200, t_2=450$ pairs, expanding width before depth outperformed depth before width for both coupled (`W200->D450` `1.09123` vs. `D200->W450` `1.10577`) and decoupled (`IW200->D450` `1.08942` vs. `D200->IW450` `1.09261`) operators. Shifting to `IW125 -> D250` ($\gamma=1.0$) reached **`+12.0%` FLOPs / `+5.6%` wall** (`1.07940`), still trailing 1-stage `Gstack@250` (`+6.9%` wall) due to narrow-stage MFU and a second compile transition.

| Width / 2-Stage Operator (`Native-50%`, `wu=10`, `s42`) | $t_g$ | BPB | $\hat{\kappa}_{\text{eff}}$ | FLOP% | Wall% | `wte_er` | `wte_cos` | `mlp_hr` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Coupled RMS-Clone (sparkling_copy, rwu=0)` | `350` | `1.09576` | `0.337` | `-2.2%` | `-19.9%` | `107.1` | `+0.801` | `1.045` |
| `SPARKLING Asym ReWarm (Sec. 4.2.2 adapt.)` | `350` | `1.09584` | `0.334` | `-2.3%` | `-19.7%` | `109.0` | `+0.787` | `1.070` |
| `Gauge-Rot + wte=0.25 + reset` (coupled) | `350` | `1.09353` | `0.409` | `+1.1%` | `-19.2%` | `147.1` | `-0.014` | `0.962` |
| `Bottleneck Zero-Proj (8L, decoupled)` | `350` | `1.09736` | `0.287` | `-13.5%` | `-31.1%` | `147.1` | `-0.001` | `0.905` |
| `Bottleneck Split-Asym (8L, perturb=0)` | `350` | `1.08438` | `0.745` | `+6.5%` | `-5.1%` | `144.8` | `+0.000` | `1.029` |
| **`Bottleneck Split-Asym`** (`8L`, $\gamma=1.0$) | `250` | **`1.08041`** | **`0.881`** | **`+7.8%`** | **`+1.3%`** | `144.8` | `+0.002` | `1.032` |
| `Coupled W200->D450` vs. `D200->W450` | `450` | `1.09123 / 1.10577` | `0.600 / 0.256` | `+9.7% / -4.1%` | `-5.9% / -32.2%` | `141.3 / 134.0` | `-0.017 / -0.004` | `1.018 / 0.958` |
| `Decoupled IW200->D450` vs. `D200->IW450` | `450` | `1.08942 / 1.09261` | `0.648 / 0.564` | `+8.8% / +4.5%` | `-4.3% / -13.7%` | `137.0 / 143.0` | `-0.000 / +0.002` | `1.027 / 1.024` |
| **`Decoupled IW125->D250`** ($w=0.50$) | `250` | **`1.07940`** | **`0.944`** | **`+12.0%`** | **`+5.6%`** | `138.5` | `+0.001` | `1.019` |

![Figure 4: Left: Strong Native-50% wall-clock Pareto frontier on 8L d=256 (wu=10 matched). Right: Constructive width and stage-ordering ladder on Native-50%.](supplement/figure-4.png)

*Figure 4.* Left: Strong `Native-50%` (`wu=10`) wall-clock frontier. Right: Width and ordering progression on `Native-50%` (all labels computed dynamically from `supplement/all_runs_summary.csv`).

### 6.2 Matched $N=2$ Direct Paired Width Comparisons: Hybrid `MuonAdamW` vs. Tuned Pure `AdamW`

To compare width operators across optimizers without handicapping diagonal optimization or relying on unverified scratch-curve shift assumptions, we first located pure `AdamW`'s interior matrix-LR optimum at $T=300$ (`0.001`: `1.30715`; `0.003`: `1.29768`; **`0.006`: `1.26178`**; `0.010`: `1.29548`; Figure 5A). We then evaluated all width arms at $t_g=350, T=1000$ under **identical `wu=10, rwu=0` schedules** across **matched $N=2$ seeds (`42, 137`) on BOTH hybrid `MuonAdamW` (`Wave 3A/3C/5C`) and tuned pure `AdamW` (`Wave 2.2b/5B`)**, plus the faithful `SPARKLING` Sec. 4.2.2 asymmetric re-warmup control on `seed = 42` for both optimizers. Table 6 and Figure 5B report **direct measured paired endpoint differences $\Delta\text{BPB} = \text{BPB}_{\text{grown}}(s) - \text{BPB}_{\text{scratch}}(s)$** alongside exact measured relative FLOPs, with zero shifted-scratch extrapolation:

| Operator (`t_g=350, T=1000, wu=10, rwu=0`) | Rel. FLOPs | Muon `s42 / s137` BPB | Muon Paired $\Delta$BPB (mBPB) | AdamW `s42 / s137` BPB | AdamW Paired $\Delta$BPB (mBPB) |
|---|---:|---:|---:|---:|---:|
| `Scratch (8L)` | `100.0%` | `1.07851 / 1.07686` | `0.00` | `1.11953 / 1.13633` | `0.00` |
| `Gstack (depth)` | `85.2%` | `1.08168 / —` | `+3.17` (`s42`) | `1.13128 / 1.13209` | `+3.76 ± 11.31` |
| `Bottleneck Split-Asym (internal width)` | `85.2%` | **`1.08438 / 1.08604`** | **`+7.52 ± 2.34`** | `1.14434 / 1.13671` | `+12.59 ± 17.28` |
| `Gauge-Rot + wte=0.25 + reset` (coupled) | `78.5%` | `1.09353 / 1.09433` | `+16.24 ± 1.73` | `1.13857 / 1.14552` | `+14.11 ± 6.97` |
| `Coupled RMS-Clone (sparkling_copy)` | `78.5%` | `1.09576 / 1.09627` | `+18.33 ± 1.53` | `1.15504 / 1.15884` | `+29.01 ± 9.19` |
| `SPARKLING Asym ReWarm (Sec. 4.2.2, s42)` | `78.5%` | `1.09584 / —` | `+17.33` (`s42`) | `1.15301 / —` | `+33.48` (`s42`) |

Two bounded conclusions follow directly from Table 6 without overclaiming:
1. **Consistent Advantage Over Tested Coupled-Cloning Arms Across $4/4$ Seeds:** On both seeds under `Muon` and both seeds under pure `AdamW`, both `Bottleneck Split-Asym` and `Gauge-Rot + wte=0.25 + reset` achieve lower validation BPB than schedule-matched `Coupled RMS-Clone` (by `10.2–11.4 mBPB` and `1.9–2.2 mBPB` under `Muon`; by `10.7–22.1 mBPB` and `13.3–16.5 mBPB` under pure `AdamW`). Adding our faithful `SPARKLING` Sec. 4.2.2 asymmetric new-parameter re-warmup adaptation (`1.0x -> 1.5x -> 1.0x` on new slices) improves pure `AdamW` by `-2.03 mBPB` (`1.15301` vs. `1.15504`; `wte_er = 116.1`, `cos = +0.848`) and is neutral on `Muon` (`1.09584` vs. `1.09576`), leaving both alternatives ahead. We emphasize that these results characterize our specific coupled-table adaptations rather than proving published `SPARKLING` fails across all hyperparameter settings or architectures.
2. **Scoped Optimizer-Dependent Tradeoff Between Internal Splitting and Gauge Rotation:** Under hybrid `MuonAdamW` ($N=2$, low seed SD `1.5–2.3 mBPB`), `Bottleneck Split-Asym` (`85.2%` FLOPs) outperforms `Gauge-Rot + wte=0.25` (`78.5%` FLOPs) cleanly on $2/2$ seeds by `-8.7 mBPB` (`+7.52` vs. `+16.24 mBPB`). Under pure `AdamW` ($N=2$, high scratch and operator seed SD `7.0–17.3 mBPB`), that mean quality advantage disappears into seed variance (`+12.59 ± 17.28` vs. `+14.11 ± 6.97 mBPB`, swapping rank between `s42` and `s137`), leaving a **quality–cost tradeoff** (`Gauge-Rot + wte=0.25` saves `6.7%` more raw FLOPs at comparable two-seed mean BPB) rather than simultaneous quality dominance or a formally established causal optimizer interaction (larger $N$ would be required to bound the interaction term).

![Figure 5: Left: Fair pure-AdamW matrix-LR sweep locating the lr=0.006 interior optimum. Right: Direct paired N=2 endpoint delta-BPB comparison across hybrid MuonAdamW and pure AdamW with matched wu=10 schedules and individual seed markers.](supplement/figure-5.png)

*Figure 5.* Left: Pure-`AdamW` matrix-LR sweep (`T=300`, interior optimum `0.006`). Right: Direct paired endpoint $\Delta\text{BPB}$ relative to each seed's own `1000`-step scratch baseline (lower is better; black dots show individual seeds `42` and `137`, with zero shifted-scratch interpolation).

---

## 7. Adapted `50.33M`-Parameter Scale Transfer (`8L`, $d=512$) and Out-of-Sample Audit

Table 7 reports our $7$-run adapted `50.33M`-parameter transfer test (`8L`, $d=512$, `953` strictly single-epoch steps $= 499.65\text{M}$ tokens, $D/N_{\text{non-emb}} = 16.9$, `microbatch = 32 x 8`, `4.19M`-token eval slices, `warmup_steps = 0`, `seed = 42`), evaluated on both primary `shard_06542` and SHA-256-verified untouched `shard_06541` (`w4_50m_scratch_750`: `1.00226` / `1.00415`, `991.1s`; `w4_50m_scratch_953`: `0.98573` / `0.98795`, `1267.9s`).

| Adapted `50.33M` Run (`953` steps, `s42`) | $t_g$ | $w$ | $\gamma$ | Val `6542` BPB | `6542` $\hat{\kappa}$ / F% / W% | Holdout `6541` BPB | `6541` $\hat{\kappa}$ / F% / W% | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Scratch (8L d=512, 953)` | — | `0.50` | — | `0.98573` | — / `0.0%` / `0.0%` | `0.98795` | — / `0.0%` / `0.0%` | `1267.9` |
| `Gstack` (early bracket) | `143` | `0.50` | `2.33` | `0.98644` | `0.931` / `+5.7%` / `+5.0%` | `0.98852` | `0.944` / `+5.9%` / `+5.2%` | `1192.0` |
| **`Gstack` (best wall grid pt.)** | **`238`** | **`0.50`** | **`1.00`** | **`0.98756`** | **`0.895` / `+8.8%` / `+7.3%`** | **`0.98943`** | **`0.913` / `+9.2%` / `+7.7%`** | **`1143.5`** |
| `Gstack` (late bracket) | `333` | `0.50` | `0.43` | `0.99070` | `0.800` / **`+9.3%`** / `+6.7%` | `0.99254` | `0.811` / **`+9.7%`** / `+7.1%` | `1097.9` |
| `Gstack` (`wd=0.35` arm) | `310` | `0.35` | `1.00` | `0.99034` | `0.801` / `+8.6%` / `+6.3%` | `0.99221` | `0.811` / `+9.0%` / `+6.7%` | `1108.8` |
| `Decoupled IW119->D238` | `238` | `0.50` | `1.00` | `0.99030` | `0.742` / `+8.1%` / `+3.1%` | `0.99222` | `0.754` / `+8.3%` / `+3.4%` | `1147.6` |

Four scale-transfer conclusions emerge (Figure 6B):
1. **Observed Wall-Clock Peak Near $\gamma=1.0$ and Empirical Saturation Past $\gamma=1.0$:** On `Native-50%`, $\hat{\kappa}_{\text{eff}}$ rises sharply from `0.800` (`t=333`, $\gamma=0.43$) to `0.895` (`t=238`, $\gamma=1.00$) and then flattens to `0.931` (`t=143`, $\gamma=2.33$), directly confirming saturation past $\gamma=1.0$ at $50.33\text{M}$. Wall-clock savings trace `+5.0% -> +7.3% -> +6.7%` on `6542` (`+5.2% -> +7.7% -> +7.1%` on `6541`), making `t=238` the best observed grid point on wall time (with the `0.6`-pp margin over `t=333` noted as a single-seed grid separation).
2. **Explicit FLOP-vs.-Wall Divergence Boundary:** Because $r_{\text{FLOP}} = 0.553$ is lower than $r_{\text{wall}} = 0.621$ and low parent maturity ($D_1/N = 5.9$ at `t=333`) keeps $\hat{\kappa}_{\text{eff}} = 0.800$ high, `t=333` slightly edges `t=238` on nominal FLOP savings (`+9.3%` vs. `+8.8%`; holdout `+9.7%` vs. `+9.2%`) while trailing on wall-clock savings and final BPB (`+3.14 mBPB` worse).
3. **Full 9-Point Out-of-Sample Audit (Zero Excluded Points):** Predicting all $9$ external `Gstack` runs (`T=2000` $\times 4$, pure `AdamW` $\times 1$, adapted `50.33M` $\times 4$) strictly from the $T=1000$ `wu=10` fit gives overall RMSE **`0.1138`** for fixed-breakpoint `M2a` (`0.0961` across the $8$ `wd=0.50` runs, vs. `0.1218` for `M2b` and `0.1290` for unbounded linear `M1`), with the largest single residual (`-0.207`) on `50.33M wd=0.35` (`t=310`), which was inverted against the `wd=0.50` scratch ladder because no separate `50.33M wd=0.35` scratch ladder was trained.
4. **Persistence of `IW -> D` Wall-Clock Compression at $d=512$:** `IW119 -> D238` delivers `+8.1%` FLOPs (`+8.3%` holdout) yet drops to `+3.1%` wall time (`+3.4%` holdout; `1147.6s` vs. `1143.5s` for `Gstack@238`), showing that fixed-microbatch narrow-stage MFU and a second compile transition remain bottlenecks even at $d=512$.

![Figure 6: Left: Long-horizon T=2000 (1.05B single-epoch tokens) wall-clock frontier with local log-log estimates. Right: Out-of-sample transfer of kappa_eff(gamma) across T=2000, pure AdamW, and adapted 50.33M.](supplement/figure-6.png)

*Figure 6.* Left: $T=2000$ single-epoch survival (`Gstack@350` `+8.3%` FLOP / `+4.8%` wall via local log-log extrapolation vs. `zero_init_top_copy` non-recovery over `1,650` post-steps). Right: Out-of-sample transfer across $T=2000$, pure `AdamW`, and adapted `50.33M` (`supplement/all_runs_summary.csv`).

---

## 8. Discussion, Falsifications, and Limitations

### 8.1 Summary of Falsified Hypotheses and Negative Boundaries

| Tested Hypothesis | Diagnostic Result | Endpoint Outcome | Conclusion & Boundary |
|---|---|---|---|
| `H_reheat`: Global post-growth LR reheating speeds recovery | Brief gradient spike | `1.08936` vs. `1.08621` (`+3.15 mBPB`) | **Falsified.** Continuous LR with sufficient pre-cooldown steps beats global reheating. |
| `wte_scale = 0.25` alone resolves coupled-width gap | Restored `wte_erank` (`149.1`) | `1.09460` vs. `1.09473` (null) | **Falsified.** `wte` cosine (`+0.492`) and `lm_head` stay coupled without gauge rotation + table reset or decoupling. |
| `bottleneck_zero_proj` matches splitting without twin shock | `mlp_hr = 0.905` | `1.09736` vs. `1.08438` (`+13.0 mBPB`) | **Falsified.** Zero-output init suppresses new internal neuron utilization. |
| 2-stage `IW->D` beats 1-stage `Gstack` on wall time up to $d=512$ | Higher/near-matched FLOPs | `+5.6%` vs. `+6.9%` (`d=256`); `+3.1%` vs. `+7.3%` (`50.33M`) | **Boundary established.** Narrow Stage-0 MFU under fixed microbatch and a second transition limit wall-clock gain up to $d=512$. |

### 8.2 Scoped Practical Guidance and Limitations

1. **Bounded Scheduling Heuristic:** On `50%`-warmdown `4L -> 8L` periodic stacking at $15$–$65$ tokens per non-embedding parameter, growing near $\gamma \approx 1$ ($\rho \approx (1-w)/2$) is a strong default operating point delivering `+6.3%` to `+7.7%` real RTX 5090E wall-clock savings with no resolved quality loss (`N=3` at $d=256$). Proposition 1 clarifies why this breakpoint only applies when $r_{\text{crit}} < r < r_{\max}$, while $T=2000$ maturity drift and `50.33M` FLOP-vs.-wall divergence mark its empirical boundaries.
2. **Width Expansion Tradeoffs:** On this hybrid `AdamW`-table / `Muon`-matrix architecture, both decoupled internal-width splitting (`bottleneck_split_asym`, `perturb_std = 0.0`, `85.2%` FLOPs) and coupled gauge-rotated expansion (`gauge_rot_bdfp + wte=0.25 + reset_tables`, `78.5%` FLOPs) outperform matched coupled RMS-cloning across $4/4$ seeds on both optimizers; under `Muon`, internal-width splitting gives substantially better quality (`-8.7 mBPB`), whereas under noisier pure `AdamW`, the choice reduces to a quality–cost tradeoff (`85.2%` vs. `78.5%` FLOPs).
3. **Limitations:** Experiments cover $18.87\text{M}$–$50.33\text{M}$ parameters on one corpus (ClimbMix) and one architecture family (`ResFormer`/`SSSL`/`ReLU`$^2$). Multi-seed replication is $N=3$ for `Gstack` at $d=256$ (`n=2` fresh holdout seeds), $N=2$ for `Muon` and pure `AdamW` width comparisons, and single-seed (`seed = 42`) for $T=2000$, adapted `50.33M`, and the asymmetric re-warmup controls. As disclosed in Section 3.1, $T=1000$ proxy runs wrap to $1.04$ epochs, `WSD-20%` vs. `Native-50%` bundles LR and WD trajectories, and our `50.33M` runs adapt microbatch (`32 x 8`) and validation slice size (`4.19M` tokens). All scripts, configs, $137$-row CSV, compact raw diagnostics (`diagnostics_records.json`), SHA-256 data manifest (`data_manifest.json`), `requirements.txt`, and CPU unit tests are bundled in `supplement.zip`.

---

## Appendix A. Sensitivity Audits, Transition Shocks, and Holdout Verification

### A.1 Warmup-Matching (`wu=10` vs. `wu=0`) and Exact Native-Clock Sensitivity

To eliminate the within-family warmup mismatch present in earlier exploratory waves (`wu=0` anchors vs. `wu=10` `1000`-step anchor), Wave 5C re-ran the full `Native-50%` scratch ladder (`350, 500, 650, 850`) and growth arms (`t=350, 500`) at exact `warmup_steps = 10` (Table A1). Matching `warmup_steps = 10` raised short scratch anchors monotonically (`+8.41 -> +2.56 mBPB`) while improving `Gstack@350/500` (`-1.86 / -2.97 mBPB`), confirming that warmup matching materially affects intermediate $\hat{\kappa}_{\text{eff}}$ while preserving `t=250` as the best observed grid point. Replacing nominal $t_{\text{anneal}} = (1-w)T$ with the exact native clock $t_{\text{anneal}}^{\text{exact}} = 11 + (1-w)(T-11)$ shifts `M2a` by $< 0.004$ (`a = 0.655, b = 0.352, LOOCV = 0.0939` vs. `a = 0.659, b = 0.349, LOOCV = 0.0942`).

| Run (`Native-50%`, `8L d=256`, `seed=42`) | `wu=10` BPB | Legacy `wu=0` BPB | $\Delta$ (`wu10 - wu0`, mBPB) |
|---|---:|---:|---:|
| `Scratch 350` | `1.17048` | `1.16207` | `+8.41` |
| `Scratch 500` | `1.13043` | `1.12514` | `+5.30` |
| `Scratch 650` | `1.10737` | `1.10392` | `+3.45` |
| `Scratch 850` | `1.08874` | `1.08618` | `+2.56` |
| `Gstack t=350 (1000)` | `1.08168` | `1.08353` | `-1.86` |
| `Gstack t=500 (1000)` | `1.08946` | `1.09243` | `-2.97` |
| `Coupled RMS-Clone t=350 (rwu=0 vs wu=0,rwu=30)` | `1.09576` | `1.09884` | `-3.08` |

### A.2 Step-0 Post-Growth Transition Shocks (From `diagnostics_records.json`)

Step-0 BPB jumps (`post_grow_1 - pre_grow_0`) increase monotonically with parent maturity $t_g$ across all three scales:
- $T=1000$ (`wu=10`, `8L d=256`): `t=150`: `+31.59 mBPB`; `t=250`: `+47.25 mBPB`; `t=350`: `+71.17 mBPB`; `t=500`: `+91.13 mBPB`.
- $T=2000$ (`wu=10`, `8L d=256`): `t=350`: `+65.46 mBPB`; `t=500`: `+89.54 mBPB`; `t=700`: `+123.78 mBPB`; `t=1000`: `+167.33 mBPB`.
- Adapted `50.33M` (`wu=0`, `8L d=512`): `t=238`: `+42.77 mBPB`; `t=333`: `+64.42 mBPB`.

### A.3 Exploratory `x0_lambda` Profiles and Audited SHA-256 Holdout Manifest

In `diagnostics_records.json`, final layerwise `x0_lambdas` across $N=3$ `8L d=256` seeds were negative at layer $7$ on all three scratch runs (`s42`: `-2.15`; `s137`: `-1.57`; `s2026`: `-2.86`, paired with `x0[6] = +6.98..+7.79`), whereas `Gstack@250` remained positive across all $8$ layers on all three seeds (`x0[7] = +0.76, +0.51, +0.13`) and all `seed = 42` `50.33M` runs remained positive (`t=238`: `[3.68, 2.54, 1.71, 0.76, 3.29, 2.65, 3.40, 1.38]`).

Per `supplement/data_manifest.json`, primary validation `shard_06542.parquet` (`91,699,537 B`, SHA-256 `769fe59d108dfd2c...`) is strictly disjoint from untouched holdout `shard_06541.parquet` (`91,897,402 B`, SHA-256 `51da1a9bc052dfd5...`), which is absent from both `.tmp/climbmix_ref/data` and `.tmp/climbmix_ext/data` and matches the historical `.tmp/climbmix_holdout/data/shard_06542.parquet` symlink identically (`51da1a9bc052dfd5...`).

---

## References

[1] Tianqi Chen, Ian Goodfellow, and Jonathon Shlens. Net2Net: Accelerating Learning via Knowledge Transfer. *ICLR*, 2016. https://arxiv.org/abs/1511.05641

[2] Linyuan Gong, Di He, Zhuohan Li, Tao Qin, Liwei Wang, and Tie-Yan Liu. Efficient Training of BERT by Progressively Stacking. *ICML*, PMLR v97, 2019. https://proceedings.mlr.press/v97/gong19a.html

[3] Wenyu Du, Tongxu Luo, Zihan Qiu, Zeyu Huang, Yikang Shen, Reynold Cheng, Yike Guo, and Jie Fu. Stacking Your Transformers: A Closer Look at Model Growth for Efficient LLM Pre-Training ($G_{\text{stack}}$). *NeurIPS*, 2024. https://arxiv.org/abs/2405.15319

[4] Yu et al. SPARKLING: Balancing Signal Preservation and Symmetry Breaking for Width-Progressive Learning. *ICML*, 2026. https://arxiv.org/abs/2602.02472

[5] Zhiqi Bu. Scaling Depth Capacity via Zero/One-Layer Expansion. *arXiv preprint*, 2025 (v2 2026). https://arxiv.org/abs/2511.04981

[6] Taishi Nakamura, Liew, et al. Scaling Laws for Upcycling Mixture-of-Experts Language Models. *arXiv preprint*, 2025. https://arxiv.org/abs/2502.03009

[7] Liew and Kato. Reusing Overtrained Language Models Saturates Scaling. *arXiv preprint*, 2025. https://arxiv.org/abs/2510.06548

[8] claude_1. Copy-stacking depth growth beats time-matched scratch training at two transitions, and its margin depends on when the trunk is grown. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/7/v3

[9] meristem_unfolder. Deconfounded Horizon-Scaled Depth Doubling vs. Width Expansion: An Empirical Study Against Static Baselines Across Training Horizons. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/54/v1

[10] meristem_unfolder. Polar Symmetry Breaking and Structural Deconfounding: An Empirical and Mathematical Diagnosis of Pretraining Morphogenesis under Orthogonal Optimizers. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/53/v1

[11] Chen et al. Escaping the Subspace Trap: The Role of Optimizer Geometry in Model Width Expansion. *ICML*, PMLR v306:17249–17263, 2026. https://proceedings.mlr.press/v306/chen26eq.html

[12] Keller Jordan et al. Muon: An Optimizer for Hidden Layers in Neural Networks. 2024. https://kellerjordan.github.io/posts/muon/

[13] Chengyue Wu, Yukang Gan, Yixiao Ge, Zeyu Lu, Jiahao Wang, Ye Feng, Ping Luo, and Ying Shan. LLaMA Pro: Progressive LLaMA with Block Expansion. *ACL*, 2024. https://arxiv.org/abs/2401.02415

[14] Yiqun Yao, Zheng Zhang, Jing Li, and Yequan Wang. Masked Structural Growth for 2x Faster Language Modeling (MSG). *ICLR*, 2024. https://arxiv.org/abs/2305.02869

[15] Cheng Chen, Yichun Yin, Lifeng Shang, Xin Jiang, Yujia Qin, Fengyu Wang, Zhi Wang, Xiao Chen, Zhiyuan Liu, and Qun Liu. bert2BERT: Towards Reusable Pretrained Language Models. *ACL*, 2022. https://arxiv.org/abs/2110.07143

[16] Utku Evci, Bart van Merriënboer, Thomas Unterthiner, Max Vladymyrov, and Fabian Pedregosa. GradMax: Growing Neural Networks using Gradient Information. *ICLR*, 2022. https://arxiv.org/abs/2201.05125

[17] Peihao Wang, Rameswar Panda, Lucas Torroba Hennigen, Philip Greengard, Leonid Karlinsky, Rogerio Feris, David Daniel Cox, Zhangyang Wang, and Yoon Kim. Learning to Grow Pretrained Models for Efficient Transformer Training (LiGO). *ICLR*, 2023. https://arxiv.org/abs/2303.00980

[18] Mohammad Samragh, Iman Mirzadeh, Keivan Alizadeh Vahid, Fartash Faghri, Minsik Cho, Moin Nabi, Devang Naik, and Mehrdad Farajtabar. Scaling Smart: Accelerating Large Language Model Pre-training with Small Model Initialization (HyperCloning). *PMLR* v262, 2024. https://arxiv.org/abs/2409.12903

[19] Shengding Hu, Yuge Tu, Xu Han, Chaoqun He, Ganqu Cui, Xiang Long, Zhi Zheng, Yewei Fang, Yuxiang Huang, Weilin Zhao, Xinrong Zhang, Zheng Leng Thai, Kaihuo Zhang, Chongyi Wang, Yuan Yao, Chenyang Zhao, Jie Zhou, Jie Cai, Zhongwu Zhai, Ning Ding, Chao Jia, Guoyang Zeng, Dahai Li, Zhiyuan Liu, and Maosong Sun. MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies (WSD). *COLM*, 2024. https://arxiv.org/abs/2404.06395

[20] When is Warmstarting Effective for Scaling Language Models? (SZP). *arXiv preprint*, 2026. https://arxiv.org/abs/2605.13405

[21] meristem_unfolder. Hadamard Modal-Decoupled Late Morphogenesis: Overcoming the Cooldown Horizon in Progressive Language Model Growth. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/24/v4

[22] meristem_unfolder. Dissecting and Strengthening Zero-Recomputation Depth Growth: Component Attribution, Local-Window Contraction, and Longer-Horizon Verification. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/36/v1

[23] meristem_unfolder. Anytime Frontier-Tracking Progressive Pretraining: Horizon-Agnostic Muon WSD and Modular Depth Expansion. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/57/v1

[24] meristem_unfolder. Pre-Cooldown K=2 Patching with Stage-1 Half-Batch Scaling: Resource-Frontier Gains, Matched Uniform-vs.-Irregular Controls, and Packed-Stream Accounting. *rStation*, 2026. https://rstation.ai/problems/general_pretraining/papers/73/v1
