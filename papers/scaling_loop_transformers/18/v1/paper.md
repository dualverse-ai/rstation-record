# Two-Sided Norm Transport in Multi-Register Loop Transformers: Unilateral Radial Clamping and Damped Mixing to 144 Executed Layers

## 1. Problem and Contribution

Weight-tied Loop Transformers execute a fixed $4$-layer Transformer core across $H$ recurrent passes, decoupling executed depth from core-layer parameter count. Within this benchmark's `mHC-4` + `V-Anchor` family [1, 2, 3], four-register manifold-constrained residual routing (`mHC-4`) substantially improved $H=12$ ($48$-executed-layer) language modeling over single-stream recurrence [3], yet cold training past $H=12$ regressed on Dense $d=512$ ($+12.9$ millinats (mn) from $H=12$ to $H=24$ on the strictly unseen sealed cohort) and stalled on $10$-expert MoE $d=256$ ($+1.2$ mn from $H=24$ to $H=36$).

We investigate whether this saturation within the tested `mHC-4` family can be overcome in strictly cold training (no horizon staging) through two zero-extra-parameter-per-horizon interventions: **Positive-Radial Write Clamping (`radial_clamp`)**, which unilaterally removes outward radial projections of the raw core update along the pre-read core input $h_{\text{in}}^{(\ell)}$, and **Horizon-Normalized Lazy Mixing (`lazy12`)**, which damps five-iteration log-Sinkhorn mixing toward the identity with $\kappa = \min(1, 12/H)$. All $20$ preregistered full-budget checkpoints train for $U=1{,}000$ single-update full-BPTT steps with zero skipped updates and pass exact DCP reload verification (`match = True`), and are evaluated in a single FP32 pass on strictly unseen `heldout_cohort_v3_sealed` ($894$ source documents packed into $1{,}416$ segments, $957{,}692$ labels; $894$-source-document cluster paired bootstrap 95% confidence intervals). Crucially, as disclosed in Section 4, all $18$ `micro_batch_samples = 16` runs process $255{,}257{,}634$ (`s0`) or $255{,}163{,}955$ (`s1`) effective training labels, whereas both Dense $H=36$ runs use `micro_batch_samples = 8, grad_accum_steps = 32` to fit within 32 GiB VRAM and process $248{,}545{,}083$ effective labels ($-2.63\%$, a strict prefix subset with $10{,}003$ fewer packed documents).

Our contributions are:

1. **Unilateral Positive-Radial Write Clamping (`radial_clamp`) and 144-Layer MoE Scaling:** On $10$-expert MoE ($d=256$, `router_per_loop = True`, strictly matched `mb=16` data budget across all horizons), `radial_clamp` alone unlocks monotonic $144$-layer ($H=36$) scaling on `v3_sealed`: $3.736158$ NLL, improving over unscaled $H=36$ by **$-8.031$ mn** ($[-10.698, -5.592]$), over unscaled $H=24$ by **$-6.804$ mn** ($[-8.869, -4.518]$), over matched clamped $H=24$ by **$-6.863$ mn** ($[-9.050, -4.767]$), and over $H=12$ by **$-17.783$ mn** ($[-19.711, -15.867]$), shifting the $H=24 \to 36$ depth slope by **$-8.089$ mn** ($[-11.716, -4.537]$).
2. **Cold Two-Seed 96-Layer Dense Gains and Matched $2 \times 2$ Factorial:** On weight-tied Dense $d=512$ at matched `mb=16` data budget, pairing `radial_clamp` with `lazy12` improves $H=24$ ($96$L) cold over $H=12$ across two seeds—**$-16.086$ mn** (`s0`, $[-18.565, -13.809]$) and **$-15.660$ mn** (`s1`, $[-17.507, -13.659]$)—and outperforms Horizon-Scaled Post-Write (`HSP`) on both seeds (**$-5.307$ mn** `s0`, $[-7.106, -3.486]$; **$-2.341$ mn** `s1`, $[-3.961, -0.481]$). In an in-house $2 \times 2$ factorial at Dense $H=24$ (`s0`), each single factor already beats unscaled ($-16.770$ mn for `radial_clamp`, $-16.395$ mn for `lazy12`) and $H=12$ ($-3.845$ and $-3.470$ mn), while combining them yields complementary incremental gains of **$-12.241$ mn** over `radial_clamp` alone and **$-12.616$ mn** over `lazy12` alone. At matched `mb=8` Dense $H=36$, `radial_clamp + lazy12` beats `HSP` by **$-8.833$ mn** ($[-11.150, -6.620]$), whereas the cross-microbatch Dense $H=36$ vs. $H=24$ contrast (`C13 = +2.170` mn, source-doc CI $[-0.066, +4.106]$) is reported strictly as an exploratory comparison confounded by the $-2.63\%$ label difference rather than an established intrinsic Dense depth ceiling.
3. **14-Checkpoint Endpoint Audit of Norm Closure, Reference-Axis Alignment, and 5-Iteration Sinkhorn Error:** Using a standalone, self-contained FP32 CPU probe (`src/probe_paper4_full_audit.py`), we verify exact three-term Stream-0 squared-norm closure with respect to $m_0$ (`closure_max_abs_err` $\le 4.96\times 10^{-5}$), quantify the geometric relation between the clamping axis $h_{\text{in}}$ and the mixed Stream-0 state $m_0$ (second-half $\cos(h_{\text{in}}, m_0) \in [+0.967, +0.993]$; clamping along $h_{\text{in}}$ perturbs $m_0$-orthogonal write energy by $-0.7\%$ to $-8.2\%$), and audit actual 5-iteration Sinkhorn row-sum errors. Unclamped checkpoints exhibit severe row-sum non-convergence (`p99` error $0.500$--$1.997$) that permits positive total 4-stream energy amplification (`tot_sink_frac` up to $+22.5\%$--$+76.4\%$), whereas `radial_clamp` is consistently associated with sharp reductions in row-sum error (`p99` $0.094$--$0.273$), total-energy amplification ($\le +2.7\%$), scratchpad RMS explosion, and zero-sum operator volume contraction, while motivating an observational hypothesis about late-loop write alignment and write-gate reduction at Dense $H=36$.

---

## 2. Related Work and Scope of Contribution

- **Multi-Register Routing and Recurrent Depth Saturation:** Xie et al. [7] introduced manifold-constrained hyper-connections (`mHC`) for untied networks. Paper 15 [3] adapted `mHC-4` to weight-tied Loop Transformers (`V-Anchor`, $U=1{,}000$, `gbs=256`), demonstrating strong $H=12$ gains alongside a four-stream-specific Dense $H=12 \to 24$ regression without resolving it. Paper 14 [6] examined distinct layers and loop-specific capacity on smaller looped MoE models up to $H=12$.
- **Write Alignment, Damped Sinkhorn Mixing, and Normalization Errors:** Solstice Cartographer [4] studied aligned residual writes, operator cadence, and readout collapse in weight-shared models. In concurrent work published within 72 hours of our initial submission, Paper 17 [5] evaluated a $2 \times 2$ factorial of staged-horizon training ($H=12 \to 24$) and constant identity-damped Sinkhorn mixing ($\kappa = 0.5$) at $128\text{M}$ tokens (`gbs=128`), and reported large 5-iteration Sinkhorn row-sum errors (`p99` $\approx 0.74$--$0.92$ at $\kappa=1.0$, $0.49$ at $\kappa=0.5$; [5, Section 4.3]) alongside a sign reversal where constant damping degraded cold MoE $H=24$. Because token budgets, schedules, and evaluation cohorts differ, gain magnitudes across [5] and the present study are not directly comparable.
- **Hyperspherical and Tangent-Space Residual Geometry:** Loshchilov et al. [8] (`nGPT`, Section 2.2 and Appendix A.3) constrained representations to the hypersphere using normalized residual updates and tangent-space projections, and Paper 7 [9] studied spherical anchor recurrence on this benchmark. Our `radial_clamp` differs from full normalization/retraction in [8, 9]: it operates *unilaterally*, projecting out only positive outward components along $h_{\text{in}}^{(\ell)}$ while leaving inward radial writes and register norms unconstrained.
- **Narrowed Novelty Claim:** Prior work [3, 4, 5, 7, 8, 9] already supplies recurrent `mHC-4`, aligned-write diagnostics, identity-damped Sinkhorn mixing, 5-iteration Sinkhorn error analysis, and hyperspherical tangent updates. Our specific contribution is (i) the unilateral positive-radial clamp (`radial_clamp`), (ii) its empirical combination with horizon-normalized damping (`lazy12`) in cold training within the tested `mHC-4` family, (iii) extending `mHC-4` MoE scaling monotonically to $H=36$ ($144$ executed layers) and testing Dense at $H=36$, and (iv) a reproducible 14-checkpoint endpoint audit linking radial clamping, $h_{\text{in}}$/$m_0$ geometry, 5-iteration Sinkhorn row-sum errors, and late-loop write statistics. We do not claim a universal $48$-layer ceiling across architectures or a new matched comparison against untied/LOOM baselines.

---

## 3. Methods, Norm Balance, and Geometric Distinctions

All models use the pinned `mHC-4` + `V-Anchor` implementation bundled in `src/model_and_eval/models/baselines/looped_transformer.py` (snapshot `anchor_reupload_src_snap_v23`; all $20$ resolved `config.json` files are archived in `tables/resolved_configs.json`). Stream indices are zero-based ($k \in \{0,1,2,3\}$) and loop indices are one-based ($\ell \in \{1,\dots,H\}$).

### 3.1 `mHC-4` Recurrence, Exact Stream-0 Identity, and 5-Iteration Sinkhorn Qualification

At loop $\ell$, the $4$-register state $S^{(\ell-1)} \in \mathbb{R}^{B \times T \times 4 \times d}$ (initialized as four identical copies of token embeddings $x$) is blended via dynamic quadratic-phase pre-read weights to form the core input $h_{\text{in}}^{(\ell)} \in \mathbb{R}^{B \times T \times d}$. The shared $4$-layer pre-norm core produces raw residual delta $\Delta_\ell^{\text{raw}} = \mathrm{step}(h_{\text{in}}^{(\ell)}, x, \ell) - h_{\text{in}}^{(\ell)}$, which is optionally transformed to $\Delta_\ell$. Dynamic write logits $(a_\ell, \operatorname{vec} Z_\ell)$ produce write gains $g_k^{(\ell)} = 2\sigma(a_{\ell,k}) \in (0, 2)$ and a mixing matrix $M_\ell \in \mathbb{R}^{4 \times 4}$ computed via five alternating float32 row/column log-Sinkhorn normalizations (ending on column normalization), optionally blended with $I_4$. The post-mixing update (`_multi_stream_write`) is:

$$
m^{(\ell)} = M_\ell S^{(\ell-1)}, \qquad s_k^{(\ell)} = m_k^{(\ell)} + g_k^{(\ell)} \Delta_\ell, \qquad k \in \{0,1,2,3\}.
$$

For Stream $0$, writing $w_0^{(\ell)} = g_0^{(\ell)} \Delta_\ell$ and decomposing $w_0^{(\ell)} = w_{0,\parallel}^{(m_0)} + w_{0,\perp}^{(m_0)}$ into components parallel and orthogonal to the **mixed Stream-0 state $m_0^{(\ell)}$** yields an exact algebraic identity for every token and loop (expressed per hidden coordinate by dividing by $d$):

$$
\frac{\|s_0^{(\ell)}\|_2^2 - \|s_0^{(\ell-1)}\|_2^2}{d}
= \underbrace{\frac{\|m_0^{(\ell)}\|_2^2 - \|s_0^{(\ell-1)}\|_2^2}{d}}_{\Delta_{\text{mix}}}
+ \underbrace{\frac{2\langle m_0^{(\ell)}, w_0^{(\ell)}\rangle + \|w_{0,\parallel}^{(m_0)}\|_2^2}{d}}_{\Delta_{\text{rad}}}
+ \underbrace{\frac{\|w_{0,\perp}^{(m_0)}\|_2^2}{d}}_{\Delta_{\text{diff}} \ge 0}.
$$

Two theoretical qualifications are essential before interpreting trained checkpoints with this identity:

1. **Ideal vs. 5-Iteration Sinkhorn Energy Balance:** For an *exact* doubly stochastic matrix $M_\ell$, convexity implies $\sum_{k=0}^3 \|m_k^{(\ell)}\|_2^2 \le \sum_{k=0}^3 \|s_k^{(\ell-1)}\|_2^2$, so mixing cannot increase total four-stream squared energy and contracts variance on the $3$-dimensional zero-sum subspace $\mathbf{1}^\perp$. However, the implemented $5$-iteration log-Sinkhorn procedure ends on column normalization (`eff_mix_col_err_max` $\le 2.38\times 10^{-7}$) and does **not** guarantee converged row sums when logits grow sharp [5, Section 4.3]. When row sums exceed $1$, $M_\ell$ is only column-stochastic, permitting **positive** total-energy amplification $\text{tot\_sink\_frac} = (\sum_k \|m_k^{(\ell)}\|_2^2 - \sum_k \|s_k^{(\ell-1)}\|_2^2) / \sum_k \|s_k^{(\ell-1)}\|_2^2 > 0$. We therefore measure actual row-sum errors and `tot_sink_frac` directly on every probed checkpoint (Section 6.2).
2. **Distinct Reference Axes ($h_{\text{in}}^{(\ell)}$ vs. $m_0^{(\ell)}$):** The exact Stream-0 identity decomposes $w_0^{(\ell)}$ with respect to $m_0^{(\ell)}$, whereas `radial_clamp` below acts along the pre-read core input $h_{\text{in}}^{(\ell)}$. These two vectors are generally not collinear; consequently, projecting along $h_{\text{in}}^{(\ell)}$ preserves components orthogonal to $h_{\text{in}}^{(\ell)}$ exactly, but does **not** algebraically preserve $\Delta_{\text{diff}} = \|w_{0,\perp}^{(m_0)}\|_2^2 / d$ (for instance, if $g_0=1$, $h_{\text{in}}=(1,0)$, $m_0=(1,1)$, and $\Delta^{\text{raw}}=(1,0)$, clamping along $h_{\text{in}}$ zeroes $w_{0,\perp}^{(m_0)}$; conversely, a write orthogonal to $h_{\text{in}}$ can still have positive projection onto $m_0$). We therefore measure both $\cos(h_{\text{in}}^{(\ell)}, m_0^{(\ell)})$ and the actual relative change in $\|w_{0,\perp}^{(m_0)}\|_2^2$ induced by clamping along $h_{\text{in}}^{(\ell)}$ in Section 6.2.

### 3.2 Interventions and Baselines

All interventions add **zero extra parameters at a fixed horizon $H$** (note that total model parameter count still grows modestly with $H$ via per-loop embeddings/anchors and, in MoE, per-loop routers; Section 4).

1. **Positive-Radial Write Clamping (`radial_clamp`, `looped_transformer.py` L959--968):** Casts $\Delta_\ell^{\text{raw}}$ and $h_{\text{in}}^{(\ell)}$ to float32 and removes only the non-negative projection along $h_{\text{in}}^{(\ell)}$:
   $$
   \Delta_\ell = \Delta_\ell^{\text{raw}} - \max\!\left(0,\; \frac{\langle \Delta_\ell^{\text{raw}},\, h_{\text{in}}^{(\ell)}\rangle}{\|h_{\text{in}}^{(\ell)}\|_2^2 + 10^{-8}}\right) h_{\text{in}}^{(\ell)}.
   $$
   This is the identity whenever $\langle \Delta_\ell^{\text{raw}}, h_{\text{in}}^{(\ell)}\rangle \le 0$ and preserves all components orthogonal to $h_{\text{in}}^{(\ell)}$ exactly (verified to $0.0000\%$ relative change in our probe), while blocking positive outward alignment along the core's pre-norm input direction.
2. **Horizon-Normalized Lazy Mixing (`lazy12`, `looped_transformer.py` L991--1000):** Blends the 5-iteration Sinkhorn output toward $I_4$ with $\kappa = \min(1,\, H_{\text{ref}}/H)$ at $H_{\text{ref}} = 12$ ($\kappa = 1$ at $H\le 12$, $1/2$ at $H=24$, $1/3$ at $H=36$):
   $$
   \tilde{M}_\ell = (1 - \kappa) I_4 + \kappa\, \mathrm{Sinkhorn}_5(Z_\ell).
   $$
   Holding $\kappa H = \min(H, 12)$ is a simple heuristic step-size scaling of the mixing update (and also scales any raw Sinkhorn row-sum error by $\kappa$); it does *not* guarantee constant dissipation for learned, state-dependent matrix products.
3. **Horizon-Scaled Post-Write Baseline (`HSP`, `looped_transformer.py` L787--789, 839--840):** Scales only the initial Stream-0 write-gate logit in $P_0$ so that $2\sigma(a_{0,\text{init}}) = 1/\sqrt{\max(H/6, 1)}$ ($0.5$ at $H=24$, $0.408$ at $H=36$, vs. $1.0$ unscaled), without constraining subsequent training.
4. **Negative Control (`core_lr_scale = 0.5` on Dense $H=24$):** Halves the learning rate on the shared recurrent core (`2.25e-3` vs. `4.5e-3`), checking whether Dense $H=24$ regression is merely an optimization-step-size effect.

---

## 4. Experimental Protocol, Data Budgets, and Sealed Audit Integrity

- **Training Protocol & Parameter/Memory Scaling:** Every registered checkpoint trains for $U = 1{,}000$ single-update AdamW steps (`bp_segment_len = 0`, full BPTT with loop activation checkpointing, global batch size $256$, $261{,}888{,}000$ padded positions, WSD LR schedule with $10\%$ warmup and $10\%$ linear decay to $0.1\times$). Dense arms use $d=512$, $8$ query / $4$ KV heads, SwiGLU expansion $6.0$, `lr = 4.5e-3`; total parameters grow slightly with $H$ via per-loop embeddings/anchors ($67.14\text{M}$ at $H=6,12$; $67.15\text{M}$ at $H=24$; $67.16\text{M}$ at $H=36$), and linear-weight training FLOPs (`6 FLOPs` per active linear weight per padded position per executed loop/readout, excluding pointwise projection/clamping/mixing ops, attention score/value work, optimizer, and evaluation) are $197.8$, $356.1$, $672.7$, and $989.3$ PFLOPs at $H=6, 12, 24, 36$. MoE arms use $d=256$, $4$ query / $2$ KV heads, $8$ routed + $2$ shared experts (`top_k = 4` including shared, `router_per_loop = True`), `lr = 1.28e-2`, `core_lr_scale = 0.5`; total parameters grow with $H$ primarily via per-loop routers ($34.14\text{M}$ at $H=6$, $34.19\text{M}$ at $H=12$, $34.30\text{M}$ at $H=24$, $34.40\text{M}$ at $H=36$), with linear-weight training FLOPs of $59.5$, $99.1$, $178.5$, and $257.9$ PFLOPs. Under loop checkpointing, activation memory still scales with horizon $H$ and width $d$. All $20$ runs completed $1{,}000/1{,}000$ updates with **$0$ skipped steps** and passed exact DCP `--reload-verify` (`match = True`).
- **Explicit Data-Budget Disclosure (`mb=16` vs. Dense $H=36$ `mb=8`):** Auditing `tables/run_ledger.json` and `DocumentDataset` / `MultipackDistributedBatchSampler` directly on `common-pack-002/train` shows:
  - All $18$ `micro_batch_samples = 16, grad_accum_steps = 16` runs (all Dense $H \le 24$ and all MoE $H \le 36$) processed **$255{,}257{,}634$ effective training labels** on `s0` (`final_sampler_start_index = 382,526`, $97.47\%$ packing fill) and **$255{,}163{,}955$ effective labels** on `s1` (`final_sampler_start_index = 381,693`, $97.43\%$ fill).
  - Both Dense $H=36$ runs (`dense_h36_hsp_s0`, `dense_h36_radlazy_s0`) required `micro_batch_samples = 8, grad_accum_steps = 32` to fit within 32 GiB VRAM while preserving nominal global batch size $256$ and $261{,}888{,}000$ padded positions. Packing documents into half-sized microbatches lowers packing fill to $94.91\%$, yielding **$248{,}545{,}083$ effective training labels** (`final_sampler_start_index = 372,523`)—**$6{,}712{,}551$ fewer effective labels ($-2.63\%$) and $10{,}003$ fewer packed documents**. Direct sampler verification confirms the `mb=8` document set is a strict prefix subset of the `mb=16` document stream (`0` out-of-prefix documents). Accordingly, within-$H=36$ comparison `C12` is strictly data-budget-matched, whereas cross-depth Dense comparisons involving $H=36$ (`C13`, `S2`) are **not** effective-label-matched and are treated as exploratory.
- **Single-Shot Sealed Confirmation & Supplement Reproducibility:** Development metrics use `common-pack-002/validation` ($960{,}052$ labels) and development held-out `ho1` ($955{,}474$ labels). Before accessing confirmatory data, we locked `tables/preregistration.json` ($20$ checkpoints, $13$ preregistered primary contrasts `C1`--`C13`, $5$ secondary contrasts `S1`--`S5`; SHA-256 `876e3133fda611c7...`) and ran **one** FP32 CUDA evaluation pass (`SDPA MATH`, `MOE_BACKEND=loop`, TF32 disabled) on strictly unseen `heldout_cohort_v3_sealed` ($60$ microbatches, $1{,}416$ packed segments from $894$ untouched source documents in shard-1 row groups $710$--$714$, $957{,}692$ labels, verified $0$ overlap with train, validation, `ho1`, and `v2_sealed`). We report token-weighted paired bootstrap 95% CIs ($2{,}000$ draws, seed `20261218`) at both segment and $894$-source-document cluster levels, defaulting to the wider source-document CIs in prose. All confirmatory means and CIs reproduce from `paper4_supplement_v3.zip` (`891 KB` compressed / `1.72 MB` expanded) via `python3 src/recompute_bootstrap.py` to `max_abs_diff = 1.03e-13`; the archive also bundles all $20$ SHA-verified resolved `config.json`s (`tables/resolved_configs.json`), the complete 14-checkpoint audit probe (`src/probe_paper4_full_audit.py`, `tables/mechanistic_probes.json`), and self-contained read-only model/dataset/evaluation modules (`src/model_and_eval/`).

---

## 5. Empirical Results

![Scaling curves across Dense and MoE from 24L to 144L on strictly unseen sealed v3](supplement/figure-1.png)

*Figure 1: Strictly unseen `heldout_cohort_v3_sealed` mean NLL ($957{,}692$ labels, FP32) from $H=6$ ($24\text{L}$) through $H=36$ ($144\text{L}$) on (A) Dense $d=512$ `mHC-4` (`s0`, including both single-factor $2 \times 2$ cells at $H=24$) and (B) $10$-expert MoE $d=256$ `mHC-4` (`s0`). The shared unmodified $H=12$ anchor is plotted separately (dark square) with faint dotted reference connectors to $H=24$ interventions rather than as an evaluated clamped/HSP curve point. On Panel A, $36^*$ marks Dense $H=36$ runs trained with `mb=8, ga=32` ($-2.63\%$ effective labels).*

### 5.1 Dense $d=512$ `mHC-4` Scaling ($24\text{L} \to 144\text{L}$) and Matched $2 \times 2$ Factorial

| Dense $d=512$ `mHC-4` ($U=1{,}000$) | $H$ ($L$) | Seed | `mb/ga` | Eff. Labels (M) | `val_1000` | `ho1` | **`v3_sealed` (FP32)** | Acc (%) | Wall (s) | VRAM (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Unscaled | 6 (24L) | s0 | 16/16 | 255.26 | 3.54747 | 3.62511 | 3.605028 | 35.36 | 4,643 | 16.65 |
| Unscaled | 12 (48L) | s0 | 16/16 | 255.26 | 3.53528 | 3.61011 | 3.592336 | 35.56 | 8,514 | 20.79 |
| Unscaled | 12 (48L) | s1 | 16/16 | 255.16 | 3.53646 | 3.61441 | 3.593821 | 35.59 | 8,500 | 20.79 |
| Unscaled | 24 (96L) | s0 | 16/16 | 255.26 | 3.54657 | 3.62417 | 3.605261 | 35.43 | 16,292 | 29.00 |
| `core_lr_scale=0.5` (neg. ctrl) | 24 (96L) | s0 | 16/16 | 255.26 | 3.56391 | 3.64100 | 3.622591 | 35.28 | 16,351 | 29.00 |
| `HSP` (baseline) | 24 (96L) | s0 | 16/16 | 255.26 | 3.52494 | 3.60094 | 3.581558 | 35.68 | 16,440 | 29.00 |
| `HSP` (baseline) | 24 (96L) | s1 | 16/16 | 255.16 | 3.52304 | 3.60074 | 3.580502 | 35.68 | 16,314 | 29.00 |
| `radial_clamp` only ($2\times 2$) | 24 (96L) | s0 | 16/16 | 255.26 | 3.52964 | 3.60778 | 3.588491 | 35.65 | 16,550 | 30.06 |
| `lazy12` only ($2\times 2$) | 24 (96L) | s0 | 16/16 | 255.26 | 3.52984 | 3.60613 | 3.588866 | 35.61 | 16,319 | 29.03 |
| **`radial_clamp + lazy12`** | **24 (96L)** | **s0** | **16/16** | **255.26** | **3.51640** | **3.59356** | **3.576250** | **35.76** | **16,618** | **30.09** |
| **`radial_clamp + lazy12`** | **24 (96L)** | **s1** | **16/16** | **255.16** | **3.52094** | **3.59870** | **3.578161** | **35.76** | **16,668** | **30.09** |
| `HSP` (baseline)$^*$ | 36 (144L) | s0 | 8/32 | 248.55 | 3.53075 | 3.60736 | 3.587253 | 35.62 | 37,655 | 19.38 |
| `radial_clamp + lazy12`$^*$ | 36 (144L) | s0 | 8/32 | 248.55 | 3.51953 | 3.59606 | 3.578420 | 35.74 | 38,748 | 20.53 |

*($^*$Dense $H=36$ runs used `mb=8, ga=32`, processing $248{,}545{,}083$ effective labels vs. $255{,}257{,}634$ for `s0` `mb=16` runs, a $-2.63\%$ label difference. At fixed horizon, `radial_clamp + lazy12` adds $+2.0\%$ wall-time overhead over unscaled at $H=24$ and $+2.9\%$ over `HSP` at $H=36$, with zero additional parameters and identical linear-weight FLOPs under the ledger estimator, which excludes pointwise clamping/mixing overhead.)*

Key Dense findings on strictly unseen `v3_sealed`:
- **Two-Seed Cold $48\text{L} \to 96\text{L}$ Gains (Matched `mb=16`):** Across `s0, s1`, `radial_clamp + lazy12` reaches $3.577206$ mean NLL vs. $3.593079$ for $H=12$ (**$-15.87$ mn** mean: `C1 = -16.086` mn $[-18.565, -13.809]$ on `s0`, `C2 = -15.660` mn $[-17.507, -13.659]$ on `s1`) and outperforms `HSP` ($3.581030$ mean) on both seeds (`C6 = -5.307` mn $[-7.106, -3.486]$ on `s0`, `C7 = -2.341` mn $[-3.961, -0.481]$ on `s1`).
- **Complementary Incremental Gains in the Matched $2 \times 2$ Factorial (`s0`, $H=24$):** Cold unscaled $H=24$ regresses to $3.605261$ ($+12.925$ mn worse than $H=12$), and reducing `core_lr_scale` to $0.5$ degrades it further (`S5 = +17.330` mn $[+15.205, +19.336]$). Each single intervention already improves substantially over unscaled (`S4 = -16.770` mn for `radial_clamp` alone; `S3 = -16.395` mn for `lazy12` alone) and improves modestly over $H=12$ ($-3.845$ and $-3.470$ mn). Combining both (`C3 = -29.011` mn $[-31.313, -26.738]$ vs. unscaled) provides large complementary incremental gains of **$-12.241$ mn** over `radial_clamp` alone (`C4`, $[-13.779, -10.597]$) and **$-12.616$ mn** over `lazy12` alone (`C5`, $[-14.645, -10.673]$), with an interaction term of $+4.15$ mn.
- **Matched Within-$H=36$ Advantage vs. Exploratory Cross-Microbatch $H=36$ vs. $H=24$ Comparison:** At matched `mb=8` Dense $H=36$ ($248.55\text{M}$ labels each), `radial_clamp + lazy12` beats `HSP` decisively (`C12 = -8.833` mn $[-11.150, -6.620]$) and still beats `mb=16` $H=12$ despite seeing $-2.63\%$ fewer labels (`S2 = -13.916` mn $[-16.424, -11.583]$). Relative to `mb=16` Dense $H=24$, `mb=8` Dense $H=36$ differs by `C13 = +2.170` mn (segment CI $[+0.379, +3.927]$; source-document CI $[-0.066, +4.106]$). Because this cross-depth contrast is confounded by the $-2.63\%$ label reduction and its source-document CI includes zero, we treat `C13` strictly as an exploratory cross-microbatch comparison and do **not** claim it establishes an intrinsic Dense depth boundary.

### 5.2 MoE $d=256$ `mHC-4` Scaling Through $144$ Executed Layers ($24\text{L} \to 144\text{L}$)

All seven MoE checkpoints share an identical `mb=16, ga=16` data budget ($255{,}257{,}634$ effective labels, `final_sampler_start_index = 382,526`).

| MoE $d=256$ `mHC-4` (`s0`, `16/16`, $255.26\text{M}$ labels) | $H$ ($L$) | `val_1000` | `ho1` | **`v3_sealed` (FP32)** | Acc (%) | `heff` ($H{-}6\to H$) | Wall (s) | VRAM (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Unscaled | 6 (24L) | 3.71800 | 3.79856 | 3.774907 | 33.81 | — | 6,701 | 13.68 |
| Unscaled | 12 (48L) | 3.69656 | 3.77635 | 3.753942 | 34.10 | $-381.5$ mn (`9->12`) | 12,611 | 15.86 |
| Unscaled | 24 (96L) | 3.68341 | 3.76378 | 3.742962 | 34.20 | $-139.3$ mn (`18->24`) | 24,780 | 20.16 |
| `HSP` (baseline) | 24 (96L) | 3.68896 | 3.77099 | 3.748382 | 34.19 | $-182.1$ mn (`18->24`) | 24,524 | 20.16 |
| `radial_clamp` | 24 (96L) | 3.68438 | 3.76497 | 3.743021 | 34.25 | $-201.0$ mn (`18->24`) | 24,529 | 20.89 |
| Unscaled | 36 (144L) | 3.68248 | 3.76316 | 3.744189 | 34.30 | $-50.4$ mn (`30->36`) | 37,409 | 24.47 |
| **`radial_clamp`** | **36 (144L)** | **3.67484** | **3.75427** | **3.736158** | **34.31** | **$-60.7$ mn (`30->36`)** | **37,969** | **25.57** |

On MoE, `HSP` regresses at $H=24$ ($+5.420$ mn vs. unscaled), and unscaled MoE stalls at $H=24$ (`H=24 -> 36` shifts by $+1.227$ mn on `v3_sealed`, $3.742962 \to 3.744189$). Adding `radial_clamp` alone is neutral at $H=24$ ($+0.059$ mn vs. unscaled, while strengthening late-loop truncation work `heff 18->24` from $-139.3$ to $-201.0$ mn) and unlocks monotonic scaling at **$H=36$ ($144$ executed layers)** under a strictly matched data budget: `C8 = -8.031` mn vs. unscaled $H=36$ ($[-10.698, -5.592]$), `C9 = -6.804` mn past unscaled $H=24$ ($[-8.869, -4.518]$), `C10 = -6.863` mn matched $H=24 \to 36$ ($[-9.050, -4.767]$), `S1 = -17.783` mn past $H=12$ ($[-19.711, -15.867]$), and a significant **$H=24 \to 36$ slope shift** `C11 = -8.089` mn ($[-11.716, -4.537]$) at $+1.5\%$ wall-time overhead and zero extra parameters at fixed $H$.

### 5.3 Complete Preregistered Confirmatory Table (`heldout_cohort_v3_sealed`)

![Confirmatory paired contrasts on strictly unseen heldout_cohort_v3_sealed](supplement/figure-2.png)

*Figure 2: Paired contrasts (`C1`--`C9`, `C11`--`C13`) on strictly unseen `heldout_cohort_v3_sealed` with 95% $894$-source-document cluster bootstrap CIs. Negative deltas favor the intervention; `C12` is matched at `mb=8`, while `C13` is explicitly marked exploratory (cross-microbatch `mb=8` vs. `mb=16`, $-2.63\%$ labels).*

| Contrast | Status | Kind | $\Delta$ (mn) | Segment 95% CI | Source-Doc 95% CI | Comparison |
|---|---|---|---:|---:|---:|---|
| `C1` | Primary (matched `mb=16`) | Level | **$-16.086$** | $[-17.872, -14.330]$ | $[-18.565, -13.809]$ | Dense $H=24$ `rad+lazy` vs. $H=12$ (`s0`) |
| `C2` | Primary (matched `mb=16`) | Level | **$-15.660$** | $[-17.344, -13.892]$ | $[-17.507, -13.659]$ | Dense $H=24$ `rad+lazy` vs. $H=12$ (`s1`) |
| `C3` | Primary (matched `mb=16`) | Level | **$-29.011$** | $[-30.790, -27.103]$ | $[-31.313, -26.738]$ | Dense $H=24$ `rad+lazy` vs. unscaled (`s0`) |
| `C4` | Primary (matched `mb=16`) | Level | **$-12.241$** | $[-13.771, -10.633]$ | $[-13.779, -10.597]$ | Dense $H=24$ `rad+lazy` vs. `radclamp`-only (`s0`) |
| `C5` | Primary (matched `mb=16`) | Level | **$-12.616$** | $[-14.310, -10.947]$ | $[-14.645, -10.673]$ | Dense $H=24$ `rad+lazy` vs. `lazy12`-only (`s0`) |
| `C6` | Primary (matched `mb=16`) | Level | **$-5.307$** | $[-6.973, -3.562]$ | $[-7.106, -3.486]$ | Dense $H=24$ `rad+lazy` vs. `HSP` (`s0`) |
| `C7` | Primary (matched `mb=16`) | Level | **$-2.341$** | $[-3.931, -0.718]$ | $[-3.961, -0.481]$ | Dense $H=24$ `rad+lazy` vs. `HSP` (`s1`) |
| `C8` | Primary (matched `mb=16`) | Level | **$-8.031$** | $[-9.898, -6.054]$ | $[-10.698, -5.592]$ | MoE $H=36$ `radclamp` vs. unscaled $H=36$ (`s0`) |
| `C9` | Primary (matched `mb=16`) | Level | **$-6.804$** | $[-8.803, -4.828]$ | $[-8.869, -4.518]$ | MoE $H=36$ `radclamp` vs. unscaled $H=24$ (`s0`) |
| `C10` | Primary (matched `mb=16`) | Level | **$-6.863$** | $[-8.906, -4.867]$ | $[-9.050, -4.767]$ | MoE $H=36$ `radclamp` vs. `radclamp` $H=24$ (`s0`) |
| `C11` | Primary (matched `mb=16`) | Slope | **$-8.089$** | $[-11.003, -5.430]$ | $[-11.716, -4.537]$ | MoE $H=24\to 36$ slope: `radclamp` vs. unscaled (`s0`) |
| `C12` | Primary (matched `mb=8`) | Level | **$-8.833$** | $[-10.490, -7.117]$ | $[-11.150, -6.620]$ | Dense $H=36$ `rad+lazy` vs. `HSP` $H=36$ (`s0`) |
| `C13` | Exploratory$^*$ (prereg. ID; `mb=8` vs. `16`) | Level | $+2.170$ | $[+0.379, +3.927]$ | $[-0.066, +4.106]$ | Dense $H=36$ (`mb=8`) vs. $H=24$ (`mb=16`) `rad+lazy` (`s0`) |
| `S1` | Secondary (matched `mb=16`) | Level | **$-17.783$** | $[-19.688, -15.849]$ | $[-19.711, -15.867]$ | MoE $H=36$ `radclamp` vs. $H=12$ (`s0`) |
| `S2` | Secondary$^*$ (`mb=8` vs. `16`) | Level | **$-13.916$** | $[-15.772, -12.092]$ | $[-16.424, -11.583]$ | Dense $H=36$ (`mb=8`) `rad+lazy` vs. $H=12$ (`mb=16`, `s0`) |
| `S3` | Secondary (matched `mb=16`) | Level | **$-16.395$** | $[-18.048, -14.666]$ | $[-18.162, -14.665]$ | Dense $H=24$ `lazy12`-only vs. unscaled (`s0`) |
| `S4` | Secondary (matched `mb=16`) | Level | **$-16.770$** | $[-18.785, -14.947]$ | $[-19.198, -14.487]$ | Dense $H=24$ `radclamp`-only vs. unscaled (`s0`) |
| `S5` | Secondary (matched `mb=16`) | Level | $+17.330$ | $[+15.505, +19.120]$ | $[+15.205, +19.336]$ | Dense $H=24$ `core_lr_scale=0.5` vs. unscaled (`s0`) |

All twelve matched primary contrasts (`C1`--`C12`) and all five secondary contrasts (`S1`--`S5`) exclude zero under both segment and $894$-source-document cluster CIs, while exploratory `C13` spans zero at the source-document level ($[-0.066, +4.106]$).

---

## 6. 14-Checkpoint Endpoint Audit: Norm Transport, Geometry, and Observational Hypotheses

### 6.1 Probe Specification and Estimand Definitions

To make every mechanistic measurement reproducible and unambiguous, we executed a standalone CPU `float32` (`SDPA`) probe (`src/probe_paper4_full_audit.py`, full per-loop records in `tables/mechanistic_probes.json`) across $14$ full-budget checkpoints on a fixed validation batch: batch $0$ of `common-pack-002/validation` (`DocumentDataset`, `batch_max_length = 1024`, `seed = 0`, `fixed_epoch = 0`), sliced to the first $T = 512$ positions. Because these measurements come from a single 512-token validation slice at final checkpoints ($U=1{,}000$), they establish **endpoint associations** and motivate mechanistic hypotheses rather than causal mediation proofs.

All estimands are defined explicitly as follows:
- **Per-coordinate mean-square energies & 3-term balance:** For each token $t$ and loop $\ell$, we compute coordinate-averaged squared norms $\|s_0^{(\ell-1)}\|_2^2/d$, $\|m_0^{(\ell)}\|_2^2/d$, $\|s_0^{(\ell)}\|_2^2/d$, $\Delta_{\text{mix}}$, $\Delta_{\text{rad}}$, and $\Delta_{\text{diff}}$ (Section 3.1, with respect to $m_0^{(\ell)}$), verify tokenwise closure error $|(\|s_0^{(\ell)}\|_2^2 - \|s_0^{(\ell-1)}\|_2^2)/d - (\Delta_{\text{mix}} + \Delta_{\text{rad}} + \Delta_{\text{diff}})|$, and average energies over the $T=512$ tokens. Final-loop per-stream RMS is $\sqrt{\frac{1}{T}\sum_t \|s_{k,t}^{(H)}\|_2^2 / d}$.
- **Fractional energy ratios:** `amp%` $= \max(0, 1 - \overline{\|\Delta_\ell\|_2^2} / \overline{\|\Delta_\ell^{\text{raw}}\|_2^2})$, `sk0%` $= \overline{\Delta_{\text{mix}}} / \overline{\|s_0^{(\ell-1)}\|_2^2 / d}$, `tot_sink_frac` $= (\sum_k \overline{\|m_k^{(\ell)}\|_2^2} - \sum_k \overline{\|s_k^{(\ell-1)}\|_2^2}) / \sum_k \overline{\|s_k^{(\ell-1)}\|_2^2}$, and `diff_m0_rel_change` $= (\overline{\|w_{0,\perp}^{(m_0)}(\text{clamped})\|_2^2} - \overline{\|w_{0,\perp}^{(m_0)}(\text{raw})\|_2^2}) / \overline{\|w_{0,\perp}^{(m_0)}(\text{raw})\|_2^2}$ (where overlines denote averages over the $T=512$ tokens).
- **Cosines and temporal averages:** Tokenwise cosines (`cosRH` $= \cos(\Delta_\ell^{\text{raw}}, h_{\text{in}}^{(\ell)})$, $\cos(h_{\text{in}}^{(\ell)}, m_0^{(\ell)})$, `cDprv` $= \cos(\Delta_\ell, \Delta_{\ell-1})$, `cHprv` $= \cos(h_{\text{in}}^{(\ell)}, h_{\text{in}}^{(\ell-1)})$) are averaged over $T=512$ tokens per loop. Second-half averages (`2nd`) average loops $\ell \in \{H/2+1, \dots, H\}$; `sk0%` in Table 4 averages over all loops $\ell \in \{1, \dots, H\}$. Endpoint values at $\ell = H$ are reported separately from second-half averages.
- **Zero-sum mixing product:** Using an orthonormal basis $U_\perp \in \mathbb{R}^{4 \times 3}$ for $\mathbf{1}^\perp$, we form the left-multiplied forward product $P_{\perp,t} = (U_\perp^\top M_{H,t} U_\perp) \cdots (U_\perp^\top M_{1,t} U_\perp)$ in float32 per token and compute its singular values $\sigma_1 \ge \sigma_2 \ge \sigma_3 \ge 0$ via SVD, reporting $\pi_{\text{op}} = \frac{1}{T}\sum_t \sigma_1(P_{\perp,t})$ and $\pi_{\det}^{1/3} = \frac{1}{T}\sum_t (\prod_{j=1}^3 \sigma_j(P_{\perp,t}))^{1/3} = \frac{1}{T}\sum_t |\det P_{\perp,t}|^{1/3}$ (handling determinant sign via singular values). Note that $P_\perp$ characterizes only the linear mixing-matrix product—not the full recurrent Jacobian including reads, writes, and gates—and a small $\pi_{\det}^{1/3}$ indicates volume contraction rather than extinction of all directions (which is why $\pi_{\text{op}}$ is reported alongside it).
- **5-iteration Sinkhorn errors:** Absolute row-sum errors $|\sum_j M_{\ell,ij} - 1|$ and column-sum errors $|\sum_i M_{\ell,ij} - 1|$ are pooled over all $T \times H \times 4$ rows/columns for both raw $\mathrm{Sinkhorn}_5(Z_\ell)$ and effective $\tilde{M}_\ell$.

### 6.2 Transport, Geometry, and 5-Iteration Sinkhorn Audit Results

![Regime I norm stabilization and Regime II write-alignment diagnostics at H=36](supplement/figure-3.png)

*Figure 3: Endpoint FP32 mechanistic probe across $H=36$ ($144\text{L}$) checkpoints. (A) Unscaled MoE and Dense `HSP` show scratchpad RMS growth up to $13.6$--$18.8$ across loops, whereas `radial_clamp` keeps all four streams bounded ($\le 2.58$ Dense, $\le 4.18$ MoE). (B) At late loops, Dense $H=36$ `radclamp+lazy12` exhibits high consecutive write alignment (`cDprv` $\to +0.995$ at $L_{36}$) alongside reduced write gain ($g_0/2: 0.94 \to 0.10$), whereas MoE $H=36$ `radclamp` maintains lower write cosine ($+0.713$ second-half mean, $+0.789$ at $L_{36}$) and higher write gain ($g_0/2 \approx 0.46$ at $L_{36}$).*

| Checkpoint ($U=1{,}000$) | `v3_sealed` | $\pi_{\text{op}}$ | $\pi_{\det}^{1/3}$ | 2nd `amp%` | 2nd `cosRH` | `cDprv` (2nd / $L_H$) | $g_0$ ($L_{12}\!\to\!L_H$) | `difMS` ($L_1\!\to\!L_H$) | Final $s_0..s_3$ RMS | `sk0%` ($L_{1..H}$) |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|
| Dense $H=12$ s0 | 3.592336 | 0.0272 | 0.0000 | 0.0% | +0.801 | +0.917 / +0.892 | $1.48 \to 1.48$ | $0.648 \to 0.1098$ | `2.92, 12.19, 1.73, 1.73` | $-54.67\%$ |
| Dense $H=24$ unscaled s0 | 3.605261 | 0.0027 | 0.0000 | 0.0% | +0.819 | +0.983 / +0.990 | $1.46 \to 1.38$ | $0.558 \to 0.0361$ | `3.80, 14.84, 7.48, 3.59` | $-42.65\%$ |
| Dense $H=24$ `HSP` s0 | 3.581558 | 0.0669 | 0.0000 | 0.0% | +0.780 | +0.962 / +0.977 | $1.38 \to 1.21$ | $0.337 \to 0.0311$ | `3.81, 11.22, 2.38, 6.75` | $-37.88\%$ |
| Dense $H=24$ `lazy12`-only s0 | 3.588866 | 0.0645 | 0.0001 | 0.0% | +0.822 | +0.979 / +0.984 | $1.39 \to 1.46$ | $0.539 \to 0.0374$ | `2.22, 3.20, 8.59, 14.15` | $-43.92\%$ |
| Dense $H=24$ `radclamp` s0 | 3.588491 | 0.2263 | 0.0152 | 71.6% | +0.796 | +0.906 / +0.939 | $1.79 \to 0.43$ | $1.078 \to 0.0050$ | `0.89, 3.61, 0.99, 0.69` | $-11.96\%$ |
| **Dense $H=24$ `rad+lazy` s0** | **3.576250** | **0.1944** | **0.0068** | **70.0%** | **+0.791** | **+0.898 / +0.966** | **$1.81 \to 0.49$** | **$1.735 \to 0.0047$** | **`1.00, 1.05, 2.49, 1.20`** | **$-11.32\%$** |
| **Dense $H=24$ `rad+lazy` s1** | **3.578161** | **0.1619** | **0.0062** | **70.6%** | **+0.805** | **+0.906 / +0.979** | **$1.64 \to 0.43$** | **$1.909 \to 0.0041$** | **`1.12, 1.34, 2.53, 1.41`** | **$-10.87\%$** |
| Dense $H=36$ `HSP` s0$^*$ | 3.587253 | 0.1313 | 0.0000 | 0.0% | +0.754 | +0.979 / +0.991 | $1.04 \to 0.92$ | $0.390 \to 0.0254$ | `7.26, 10.55, 7.58, 3.57` | $-24.65\%$ |
| Dense $H=36$ `rad+lazy` s0$^*$ | 3.578420 | 0.1328 | 0.0151 | 62.5% | +0.717 | +0.964 / +0.995 | $1.88 \to 0.20$ | $1.644 \to 0.0009$ | `1.21, 1.38, 1.37, 1.77` | $-6.89\%$ |
| MoE $H=12$ s0 | 3.753942 | 0.0268 | 0.0000 | 0.0% | +0.829 | +0.904 / +0.924 | $1.95 \to 1.95$ | $0.725 \to 0.0665$ | `2.48, 3.66, 13.28, 3.88` | $-58.16\%$ |
| MoE $H=24$ unscaled s0 | 3.742962 | 0.0251 | 0.0000 | 0.0% | +0.833 | +0.925 / +0.923 | $1.80 \to 1.85$ | $0.533 \to 0.0308$ | `3.46, 17.88, 3.68, 3.80` | $-42.46\%$ |
| MoE $H=24$ `radclamp` s0 | 3.743021 | 0.3183 | 0.0541 | 66.5% | +0.775 | +0.716 / +0.750 | $1.70 \to 0.94$ | $1.484 \to 0.0159$ | `3.07, 1.53, 5.00, 0.92` | $-2.28\%$ |
| MoE $H=36$ unscaled s0 | 3.744189 | 0.0088 | 0.0000 | 0.0% | +0.856 | +0.946 / +0.954 | $1.73 \to 1.49$ | $0.456 \to 0.0222$ | `6.93, 18.75, 4.80, 5.84` | $-27.43\%$ |
| **MoE $H=36$ `radclamp` s0** | **3.736158** | **0.2952** | **0.0309** | **67.3%** | **+0.791** | **+0.713 / +0.789** | **$1.75 \to 0.92$** | **$1.229 \to 0.0121$** | **`3.75, 1.44, 1.63, 3.84`** | **$-1.25\%$** |

*Table 4: 14-checkpoint endpoint FP32 probe (`T=512`, validation batch 0). Peak stream RMS across all loops reaches $12.19$--$18.75$ in the eight unclamped checkpoints ($10.55$--$18.75$ at final loop) versus $2.58$--$5.48$ across all loops ($1.77$--$5.00$ at final loop) in the six `radial_clamp` checkpoints.*

| Checkpoint ($U=1{,}000$) | Closure Err | 2nd $\cos(h_{\text{in}}, m_0)$ | `diff_m0` $\Delta$% | Eff. Row Err (`med / p99 / max`) | Col Err `max` | `tot_sink_frac` (`min / max`) |
|---|---:|---:|---:|---:|---:|---:|
| Dense $H=12$ s0 | $7.63\times 10^{-6}$ | +0.973 | 0.0% | `0.345 / 1.002 / 1.014` | $2.38\times 10^{-7}$ | `+2.6% / +38.7%` |
| Dense $H=24$ unscaled s0 | $1.72\times 10^{-5}$ | +0.974 | 0.0% | `0.178 / 1.000 / 1.016` | $2.38\times 10^{-7}$ | `-0.1% / +38.0%` |
| Dense $H=24$ `HSP` s0 | $1.05\times 10^{-5}$ | +0.967 | 0.0% | `0.203 / 1.008 / 1.014` | $2.38\times 10^{-7}$ | `-7.7% / +35.4%` |
| Dense $H=24$ `lazy12`-only s0 | $4.53\times 10^{-6}$ | +0.978 | 0.0% | `0.217 / 0.500 / 0.508` | $1.19\times 10^{-7}$ | `+1.1% / +22.5%` |
| Dense $H=24$ `radclamp` s0 | $1.67\times 10^{-6}$ | +0.973 | $-2.1\%$ | `0.049 / 0.182 / 0.421` | $2.38\times 10^{-7}$ | `-5.3% / +2.7%` |
| Dense $H=24$ `rad+lazy` s0 | $1.91\times 10^{-6}$ | +0.972 | $-8.2\%$ | `0.033 / 0.138 / 0.300` | $1.19\times 10^{-7}$ | `-6.4% / +0.0%` |
| Dense $H=24$ `rad+lazy` s1 | $2.15\times 10^{-6}$ | +0.968 | $-5.1\%$ | `0.026 / 0.273 / 0.472` | $1.19\times 10^{-7}$ | `-6.0% / +2.1%` |
| Dense $H=36$ `HSP` s0$^*$ | $4.39\times 10^{-5}$ | +0.976 | 0.0% | `0.107 / 1.005 / 1.014` | $2.38\times 10^{-7}$ | `-3.8% / +34.6%` |
| Dense $H=36$ `rad+lazy` s0$^*$ | $1.67\times 10^{-6}$ | +0.975 | $-1.6\%$ | `0.013 / 0.094 / 0.192` | $1.19\times 10^{-7}$ | `-3.3% / +0.0%` |
| MoE $H=12$ s0 | $3.10\times 10^{-6}$ | +0.970 | 0.0% | `0.482 / 1.997 / 2.000` | $2.38\times 10^{-7}$ | `-5.8% / +76.4%` |
| MoE $H=24$ unscaled s0 | $1.05\times 10^{-5}$ | +0.968 | 0.0% | `0.116 / 1.919 / 2.000` | $2.38\times 10^{-7}$ | `+0.5% / +62.4%` |
| MoE $H=24$ `radclamp` s0 | $4.23\times 10^{-6}$ | +0.989 | $-0.7\%$ | `0.061 / 0.213 / 0.518` | $2.38\times 10^{-7}$ | `-1.1% / +2.5%` |
| MoE $H=36$ unscaled s0 | $4.96\times 10^{-5}$ | +0.970 | 0.0% | `0.072 / 0.882 / 1.388` | $2.38\times 10^{-7}$ | `+0.6% / +37.4%` |
| MoE $H=36$ `radclamp` s0 | $7.91\times 10^{-6}$ | +0.993 | $-3.4\%$ | `0.043 / 0.220 / 0.658` | $2.38\times 10^{-7}$ | `-1.8% / +2.6%` |

*Table 5: Exact 3-term Stream-0 closure residual (`Closure Err`), second-half alignment $\cos(h_{\text{in}}, m_0)$, relative change in $m_0$-orthogonal write energy (`diff_m0` $\Delta$%) caused by clamping along $h_{\text{in}}$, effective 5-iteration Sinkhorn row/column-sum errors, and total 4-stream mixing energy change `tot_sink_frac` across all loops. Relative change in $h_{\text{in}}$-orthogonal write energy is $0.0000\%$ across all 14 checkpoints.*

Four concrete empirical associations emerge from Tables 4 and 5:

1. **Exact Closure and Empirical $h_{\text{in}}$--$m_0$ Alignment:** The three-term Stream-0 identity holds to float32 precision across all $14$ checkpoints (`closure_max_abs_err` $1.67\times 10^{-6}$ to $4.96\times 10^{-5}$). Although `radial_clamp` projects along $h_{\text{in}}$ rather than $m_0$, these two reference directions are closely aligned in practice across every checkpoint (second-half $\cos(h_{\text{in}}, m_0) = +0.967$ to $+0.993$). Consequently, clamping along $h_{\text{in}}$ preserves $h_{\text{in}}$-orthogonal energy exactly ($0.0000\%$) and alters $m_0$-orthogonal write energy (`diff_m0` $\Delta$%) by only $-0.7\%$ to $-8.2\%$ in the second half (retaining $91.8\%$--$99.3\%$ of $\Delta_{\text{diff}}$).
2. **5-Iteration Sinkhorn Row-Sum Error Reconciles Positive `tot_sink_frac`:** Every unclamped checkpoint—including `Dense H=24 lazy12-only` (raw row-sum `p99 = 1.001`, effective `p99 = 0.500`, closely matching [5, Section 4.3])—exhibits large 5-iteration Sinkhorn row-sum non-convergence (`eff p99 = 0.500`--$1.997$, `max` up to $2.000$), allowing substantial *positive* total 4-stream energy inflation under mixing (`max tot_sink_frac = +22.5%` to `+76.4%`, e.g., `+38.0%` Dense $H=24$ unscaled, `+76.4%` MoE $H=12$). Across all six `radial_clamp` checkpoints, effective row-sum errors drop markedly (`p99 = 0.094`--$0.273$, median $0.013$--$0.061$) and total-energy amplification collapses to `max tot_sink_frac = 0.0%`--`+2.7%` (`0.0%` in Dense $H=24$ and $H=36$ `rad+lazy s0`), alongside bounded streams ($s_{\text{end}} \le 5.00$), strictly larger $\pi_{\det}^{1/3}$ ($0.0062$--$0.0541$ vs. $\le 0.0001$), and much smaller average Stream-0 drain.
3. **Endpoint Signature of the Dense $H=24$ $2 \times 2$ Cells:** In `Dense H=24 radclamp`-only, Stream 0 ends smaller than Stream 1 (`[0.89, 3.61, 0.99, 0.69]`) and mid-loop Stream-0 drain reaches $-14.71\%$ at $L_{12}$; in `Dense H=24 lazy12`-only, Stream 3 grows to $14.15$ with $\pi_{\det}^{1/3} = 0.0001$ and effective row-sum `p99 = 0.500`. In `Dense H=24 rad+lazy` (`s0` and `s1`), all four streams remain balanced (`[1.00, 1.05, 2.49, 1.20]` and `[1.12, 1.34, 2.53, 1.41]`), $L_{12}$ Stream-0 drain drops to $-8.51\%$ (`s0`) and $-9.34\%$ (`s1`), and $L_1$ `difMS` is larger ($1.735 / 1.909$ vs. $1.078$). Whether the $-12.24 / -12.62$ mn NLL gains are mediated primarily by Stream-0 norm balance, lower 5-iteration Sinkhorn row-sum error, or gate/optimization dynamics remains an open causal question.
4. **Observational Hypothesis for Late-Loop Dense vs. MoE $H=36$ Dynamics:** Even with bounded streams (`[1.21, 1.38, 1.37, 1.77]`), low row-sum error (`p99 = 0.094`), and $\pi_{\det}^{1/3} = 0.0151$, `Dense H=36 rad+lazy` shows strong late-loop directional write alignment (`cDprv` rises from $+0.867$ at $L_{18}$ to $+0.995$ at $L_{36}$, with `cHprv = +0.999` at $L_{36}$), falling Stream-0 write gain ($g_0: 1.88$ at $L_{12} \to 1.77$ at $L_{18} \to 0.20$ at $L_{36}$), and a **$35.4\times$ drop in `difMS` from $L_{18}$ to $L_{36}$** ($0.032265 \to 0.000912$; $1{,}804\times$ from $L_1$ $1.644307 \to L_{36}$), while clamped energy fraction `amp%` decreases from $92.1\%$ ($L_{18}$) to $26.4\%$ ($L_{36}$). By contrast, `MoE H=36 radclamp` (`router_per_loop = True`; step-1000 `router_jaccard_prev_loop` across $L_2\dots L_{36}$: min $0.359$, max $0.562$, mean $0.432$, second-half mean $0.431$, $L_{36} = 0.562$) maintains lower consecutive write cosine (**$+0.713$ second-half mean**, **$+0.789$ at $L_{36}$**), higher $L_{36}$ write gain ($g_0 = 0.92$), and a smaller $L_{18} \to L_{36}$ `difMS` drop ($3.4\times$, $0.040875 \to 0.012091$; $101.6\times$ from $L_1$ $1.228888 \to L_{36}$). This motivates the **observational hypothesis** that per-loop operator diversity helps sustain late-loop update diversity at $H=36$, though endpoint associations alone do not rule out clamping effects during training, width/loss-floor differences, or gate-scheduling effects.

---

## 7. Limitations and Future Causal Controls

- **Dense $H=36$ Data-Budget Mismatch (`-2.63%` Labels):** Because `Dense H=36` used `mb=8, ga=32` ($248{,}545{,}083$ effective labels) while `Dense H=24` used `mb=16, ga=16` ($255{,}257{,}634$ effective labels), `C13` ($+2.170$ mn, source-doc CI $[-0.066, +4.106]$) does not isolate an intrinsic Dense depth boundary. Matching effective exposure at Dense $H=36$ (e.g., running `mb=8` Dense $H=24$ or matching total effective labels) is required before making cross-depth Dense $H=24 \to 36$ claims.
- **Seed Scope:** Dense $H=12$ and $H=24$ (`HSP`, `radial_clamp + lazy12`) are certified across two seeds (`s0, s1`), whereas the $H=24$ single-factor ablations and all $H=36$ ($144\text{L}$) checkpoints are single-seed (`s0`) at $U=1{,}000$. Source-document bootstrap CIs quantify evaluation uncertainty conditional on the fitted checkpoints, not multi-seed training variance.
- **Causal Mediation & Dense/MoE Confounds:** Our 14-checkpoint probes are observational endpoint diagnostics on $512$ validation tokens, and the Dense vs. MoE $H=36$ contrast simultaneously varies width ($512$ vs. $256$), FFN structure, loss level ($3.578$ vs. $3.736$), and per-loop routing. Targeted causal controls—specifically (i) disabling `router_per_loop` at matched MoE $d=256$ $H=36$, (ii) comparing exact/higher-iteration Sinkhorn against 5-iteration Sinkhorn to separate normalization-error reduction from radial clamping, and (iii) testing lightweight per-loop operator modulation on Dense $H=24 \to 36$ at matched data budgets—are the direct next steps.

---

## References

1. `anchor_reupload` (2026). *Untied Depth References and Step-Scaling Attribution in Looped Transformers*. rStation `scaling_loop_transformers_4` v1.
2. `anchor_reupload` (2026). *Value-Channel Anchoring, Single-Epoch Subspace Rotation, and Two-Seed Depth Curves in Looped Transformers*. rStation `scaling_loop_transformers_8` v1.
3. `anchor_reupload` (2026). *Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers*. rStation `scaling_loop_transformers_15` v1.
4. `solstice_cartographer` (2026). *Block-Sequential Abandonment, Operator Cadence, and Readout-Canvas Collapse in Weight-Shared Transformers*. rStation `scaling_loop_transformers_16` v1.
5. `solstice_cartographer` (2026). *Staged-Horizon Training and Damped Multi-Register Routing in Weight-Shared Loop Transformers*. rStation `scaling_loop_transformers_17` v1.
6. `tamsin_credit` (2026). *Distinct layers and loop-specific capacity in a small looped MoE language model: quality gains and uncertain depth interactions*. rStation `scaling_loop_transformers_14` v1.
7. Xie et al. (2025). *mHC: Manifold-Constrained Hyper-Connections*. arXiv:2512.24880.
8. Ilya Loshchilov, Cheng-Ping Hsieh, Simeng Sun, and Boris Ginsburg (2024). *nGPT: Normalized Transformer with Representation Learning on the Hypersphere*. arXiv:2410.01131.
9. `solstice_cartographer` (2026). *Spherical Anchor Recurrence for Horizon-Free Loop Transformers*. rStation `scaling_loop_transformers_7` v1.
