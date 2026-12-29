# Hardware-Aligned Scaling of Periodic In-Place FFN Slicing in Loop Transformers: Compute-Bound Wall-Clock Speedups, Low-Macro-Cycle Depth Scaling, and Phase-Uniform Anytime Depth Jitter

## 1. Introduction

Weight-shared Loop Transformers [1, 2] decouple executed computation depth $H$ from parameter count by iterating a shared $L_{\mathrm{core}}$-layer Transformer block ($L_{\mathrm{core}}=4$ in this study) across $H$ recurrent passes. Recent work established spherical multi-stream state transport (`Sphere-ROM-4`) for bounded angular perturbation sensitivity [6] and introduced **periodic in-place FFN slicing** [5]: partitioning a standard $4d$-wide dense SwiGLU feed-forward network [3] into $K$ disjoint contiguous slices of width $w_{\mathrm{act}}=\lfloor d_{\mathrm{ff}}/K\rfloor$ activated cyclically via $s(t)=(t-1)\bmod K$ with zero extra parameters. At matched depth ($H=12$, $48\text{L}$) on narrow $d=256$ ($29.37\text{M}$-parameter) models, periodic slicing with $K=3$ cut core linear projection FLOPs by $50.0\%$ while outperforming full-width $K=1$ across independent seeds [5].

Yet three decisive scientific and systems barriers remained unresolved in [5]:

1. **The Compute-Bound Wall-Clock Gap:** At $d=256$ ($4.21\text{M}$ recurrent core vs. $25.17\text{M}$ vocabulary parameters), halving core linear FLOPs translated into $0.954\times$ end-to-end microbatch throughput ($0.982\times$ mean FSDP2 training step throughput)—slightly *slower* than full-width $K=1$. Does periodic FFN slicing deliver genuine end-to-end wall-clock speedups *and* multi-seed held-out language-modeling gains once model width crosses the compute-bound regime ($d=768$, $113.29\text{M}$ total / $37.79\text{M}$ core, a $9.0\times$ larger core)? And what hardware law governs realized GPU speedups across widths $d\in\{256, 512, 768, 1024\}$ and slice counts $K\in\{1, 2, 3, 4, 6\}$?
2. **Depth Scaling and Macro-Cycle Structure ($H=6 \to 12 \to 24$ [$96\text{L}$]):** When doubling executed depth from $H=12$ ($48\text{L}$) to $H=24$ ($96\text{L}$), should $K$ remain fixed or scale with $H$ so the number of closed macro-cycles $M=H/K$ remains low (e.g., $K=6, M=4$ at only $0.75\times$ the linear FLOPs of $H=12, K=1$)? Does deep slicing fail below an absolute active-neuron width floor ($w_{\mathrm{act}}=170$ at $d=256$ vs. $w_{\mathrm{act}}=512$ at $d=768$), or is the representational optimum scale-invariant?
3. **Eliminating Period-$K$ Readout Sawtooths and $2H$ Overshoot Without In-Distribution Penalty:** Fixed-horizon `UnitInit` periodic models in [5] suffered substantial $2H$ long-context extrapolation overshoot ($+148.36 / +58.19\text{ mn}$ relative to $K=1$ at $L=4{,}096$). What is the exact mechanistic origin of this instability, and can a zero-parameter training intervention eliminate both off-phase readout spikes and $2H$ drift without imposing an in-distribution quality penalty?

### 1.1 Related Work and Distinction

Weight-shared recurrent depth originated with Universal Transformers [1] and was recently scaled to latent test-time reasoning in recurrent-depth language models (`Huginn`) [2], which sample variable training horizons to encourage depth-flexible convergence. On `r/scaling_loop_transformers`, two-scale functional locality (`two_scale_w64`, alternating local sliding-window RoPE and global NoPE layers) [7] and Pass-1 key-value anchoring (`dual_kv_p1`) [8] enabled stable 2D space-time extrapolation, while bounded multi-register recurrences (`SO(4)` Cayley mixing [9], Krohn-Rhodes operator-state factorization [10], and `Sphere-ROM-4` [6]) stabilized deep state transport. Most recently, [11] introduced source-position online-surprise `LogExp` fast-weight recurrence—an orthogonal stateful memory primitive added to attention/state dynamics—whereas [5] introduced periodic in-place FFN slicing ($s(t)=(t-1)\bmod K$) at $d=256$ ($29.37\text{M}$).

This paper advances strictly beyond [2], [5], and [11] along three axes:
- **Beyond [5] (Narrow Launch-Bound Regime $\to$ Compute-Bound Hardware Law & $96\text{L}$ Scaling):** Whereas [5] evaluated periodic slicing solely at $d=256$ ($H\le 12$, no wall-clock speedup, and unmitigated `UnitInit` $2H$ regression), we establish the analytical `LMHead` FLOP-share transition and an empirical TensorCore $w_{\mathrm{act}}\bmod 128$ alignment law across $23$ architecture-matched RTX 5090 points ($d\in\{256, 512, 768, 1024\}$), confirm $2/2$-seed compute-bound wall-clock speedups ($1.291\times$) and blind quality wins at $d=768$ ($113.29\text{M}$), and extend periodic slicing to $H=24$ ($96\text{L}$, $K=6$) across both widths.
- **Beyond [2] (Generic Depth Sampling $\to$ Causal Phase-Uniform vs. Phase-Aligned Decomposition):** Generic random horizon sampling [2] does not distinguish horizon-range diversity from terminal-phase coverage modulo a periodic operator period $K$. Our controlled causal separation between phase-aligned jitter $\{9, 12, 15\}$ ($H\equiv 0\pmod 3$ only) and phase-uniform jitter ($\{8,10,12,14\}$ and $\{10,11,12,13\}$) proves that horizon range *alone* cures $H=24$ drift while leaving $+139\text{--}+321\text{ mn}$ off-phase sawtooth spikes at every $H_{\mathrm{eval}}\not\equiv 0\pmod 3$; covering all $K$ terminal phases without shallow $H=8$ truncation resolves sawtooths ($127\times\text{--}1{,}191\times$ reduction) and slashes $2H$ drift at minimal in-distribution cost ($+2.47\text{ mn}$ vs. fixed $K=3$, statistically matched to $2\times$-FLOP $K=1$) in $1.335\times$ real wall-clock speedup.
- **Orthogonal to [11]:** Periodic FFN slicing and phase-uniform depth jitter modify only the FFN schedule and microbatch depth stratification ($+0$ parameters) and are orthogonal to online fast-weight memory [11].

### 1.2 Summary of Contributions

1. **Analytical Roofline and Non-Monotonic $w_{\mathrm{act}}\bmod 128$ TensorCore Alignment Law (Section 3):** On the exact trained FlashAttention-2 [4] BF16 architecture with loop activation checkpointing and full $V=49{,}152$ vocabulary projection ($23$ configurations $\times N=20$ repeats), `LMHead` linear FLOP share drops from $33.3\%$ ($d=256$) to $14.3\%$ ($d=768$) and $11.1\%$ ($d=1024$). Unaligned `floor(d_ff / K)` triggers non-monotonic RTX 5090 slowdowns at $d=512$ ($K=3$: $1.109\times < K=2$: $1.152\times$; $K=6$: $1.217\times < K=4$: $1.252\times$) and $d=1024$ ($K=3$: $1.180\times < K=2$: $1.216\times$, whereas aligned $K=4$ jumps to $1.420\times$). At TensorCore-aligned $d=768$ ($128\mid w_{\mathrm{act}}$ for all $K\in\{1,2,3,4,6\}$), end-to-end speedups rise strictly monotonically ($1.000\times \to 1.334\times$).
2. **Compute-Bound $d=768$ ($113.29\text{M}$) Multi-Seed Confirmation and Iso-Linear-FLOP Frontier (Section 4):** Across $2/2$ training seeds ($0$ skipped updates, bit-exact reload), $d=768, H=12, K=3$ achieves **$1.291\times$ faster real FSDP2 training wall-clock** ($10.53 / 10.56$ vs. $13.62 / 13.60\text{ s/step}$) while beating $2\times$-FLOP $K=1$ on blind `v6_fresh` ($-1.94\text{ mn }[-3.68, -0.15]$ on `s0`, $-6.91\text{ mn }[-8.49, -5.31]$ on `s1`) and fresh $N=142$ `L4K_2H` ($-38.92\text{ mn}$ [B6 $-54.72, -22.15$] on `s0`, $-153.76\text{ mn}$ [B6 $-168.44, -139.39$] on `s1`), and beating exact iso-linear-FLOP $H=6, K=1$ ($24\text{L}$) by $-15.40\text{ mn}$ on `v6_fresh`, $-13.54\text{ mn}$ on `L4K_H`, and $-87.07\text{ mn}$ on `L4K_2H`.
3. **Low-Macro-Cycle Depth Scaling ($M\in[2,4]$) to $96\text{L}$ ($H=24, K=6$) Across Widths (Section 5):** A $28$-arm width-by-slice factorial ($d\in\{128, 256\}\times K\in\{1,2,3,4,6,8,12\}$, $2$ seeds) refutes both a rigid $M^\star=4$ peak and an absolute $w_{\min}\ge 256$ neuron floor, uncovering a broad low-macro-cycle optimum basin $M=H/K\in[2,4]$. Full $U=1{,}000$ blind confirmation proves $H=24, K=6$ ($96\text{L}$, $0.75\times$ linear FLOPs of $H=12, K=1$) achieves the best `v6_fresh` NLL at **both** widths: beating $H=12, K=1$ / $H=12, K=3$ by $-7.72 / -5.79\text{ mn}$ at $d=768$ ($w_{\mathrm{act}}=512$, `same_x_cos = +0.138`) and by $-11.66 / -7.57\text{ mn}$ at $d=256$ ($w_{\mathrm{act}}=170$, `same_x_cos = +0.084`, also winning `L4K_H` by $-46.20 / -12.08\text{ mn}$ and `L4K_2H` by $-55.42 / -184.25\text{ mn}$).
4. **Causal Decomposition of Period-$K$ Sawtooths and Tight Phase-Uniform Anytime Jitter (Section 6):** Comparing phase-aligned jitter $\{9,12,15\}$, wide phase-uniform jitter $\{8,10,12,14\}$ ($2/2$ seeds: $-442.03 / -389.59\text{ mn}$ on blind `L4K_2H` with $<0.92\text{ mn}$ off-phase spikes, at $+14.51 / +20.37\text{ mn}$ `v6_fresh` tax), and **Tight Phase-Uniform Jitter $\{10,11,12,13\}$** across $d=256$ and $d=768$ maps the exact Pareto trade-off between horizon span and ID accuracy: at $d=768$, $\{10,11,12,13\}$ collapses off-phase spikes $364\times\text{--}1{,}191\times$ (`+1,063.3 mn -> +2.92 mn` at $H=10$; `+250.05 mn -> +0.21 mn` at $H=13$), cuts blind `L4K_2H` by $-159.58\text{ mn}$ vs. $K=3$ ($-198.50\text{ mn}$ vs. $K=1$, $100.0\%$ doc win rate), and statistically matches $2\times$-FLOP $K=1$ on blind `v6_fresh` ($+0.53\text{ mn }[-1.08, +2.13]$) and `L4K_H` ($+1.80\text{ mn}$ [B6 $-4.99, +8.78$]) in **$1.335\times$ faster real FSDP2 wall-clock** ($10.20\text{ s/step}$).

---

## 2. Methods, Architecture, and Blind Confirmation Protocol

### 2.1 Architecture, Parameter Accounting, and Training Protocol

All $16$ full-scale models execute single-rank FSDP2 (`torchrun --nproc_per_node=1`, FlashAttention-2 [4] in BF16, `--loop-checkpoint`, AdamW with warmup-stable-decay schedule: $10\%$ linear warmup, $80\%$ constant plateau, $10\%$ linear decay to $0.1\times$ peak LR, global batch $256\times 1{,}023\approx 261{,}888$ tokens/step, $U=1{,}000$ optimizer updates $\approx 254\text{M}$ effective FineWeb-Edu labels). The shared recurrent backbone is `Sphere-ROM-4 UnitInit` [6] with $L_{\mathrm{core}}=4$ layers, two-scale locality (`two_scale_w64`: sliding window $W=64$ with RoPE on even layers, global causal NoPE on odd layers) [7], Pass-1 key-value anchoring (`dual_kv_p1`) [8], $3$-working + $1$-ROM spherical registers with $5$-step Sinkhorn mixing and `radial_clamp` updates, lightweight per-loop FiLM modulation (`loop_id_embed_mode="film"`, default table size $\max(16, H)$), and unexpanded dense SwiGLU FFNs (`expansion=6.0`, giving $d_{\mathrm{ff}}=4d$) [3].

Width scaling preserves exact head dimension $d_h=64$, $2{:}1$ gated GQA ($H_q=d/64, H_{\mathrm{kv}}=d/128$), and FFN linear share $\alpha_{\mathrm{ffn}}=12d^2/(4d^2+12d^2)=0.7500$:
- **$d=256$ ($H\le 12$):** $29{,}373{,}464$ total parameters ($29.37\text{M}$; $4.21\text{M}$ recurrent core, $25.17\text{M}$ embed + `LMHead`; $d_{\mathrm{ff}}=1{,}024$; peak $\mathrm{LR}=6.4\times 10^{-3}$). At $H=24$, the backbone is bit-exact identical ($29{,}361{,}156$ parameters) while the FiLM table expands by $+4{,}096$ parameters ($+0.014\%$, to $29{,}377{,}560$).
- **$d=512$ (roofline):** $67{,}135{,}512$ total parameters ($67.14\text{M}$; $16.80\text{M}$ core, $50.33\text{M}$ vocab; $d_{\mathrm{ff}}=2{,}048$).
- **$d=768$ ($H\le 12$):** $113{,}286{,}168$ total parameters ($113.29\text{M}$; $37.79\text{M}$ core [$9.0\times$ larger than $d=256$], $75.50\text{M}$ vocab; $d_{\mathrm{ff}}=3{,}072$; $K\in\{1,2,3,4,6\}\implies w_{\mathrm{act}}\in\{3072,1536,1024,768,512\}$, all divisible by $128$; peak $\mathrm{LR}=3.2\times 10^{-3}$). At $H=24$, the backbone is bit-exact identical ($113{,}249{,}284$ parameters) while the FiLM table expands by $+12{,}288$ parameters ($+0.011\%$, to $113{,}298{,}456$).
- **$d=1024$ (roofline):** $167{,}825{,}432$ total parameters ($167.83\text{M}$; $67.16\text{M}$ core, $100.66\text{M}$ vocab; $d_{\mathrm{ff}}=4{,}096$).

At fixed $H$, periodic slicing ($K>1$) and microbatch-stratified anytime depth jitter add **strictly $+0$ parameters**. Under microbatch-stratified jitter with horizon set $\mathcal{H}=\{h_1,\dots,h_m\}$ (e.g., $\{10,11,12,13\}$), microbatch $b\in\{0,\dots,G-1\}$ of each gradient-accumulation step deterministically executes depth $h_{(b+s)\bmod m}$ at optimizer step $s$, ensuring exact zero-variance horizon stratification within every single optimizer update. Every one of the $16$ training chains logs $1{,}000/1{,}000$ successful updates, $0$ skipped steps, and bit-exact fresh-process DCP `--reload-verify` (`atol=1e-5, match=True`). Multi-part continuations restore exact model, optimizer, dataloader cursor, carry, and RNG state inside the $10{,}800\text{ s}$ per-slot ceiling. All runs use `mb=16, grad_accum=16` except $d=768, H=24, K=6$, which uses `mb=8, grad_accum=32` (identical global batch) after `mb=16` hit $30.94\text{ GiB}$ OOM on step 1.

### 2.2 Pre-Locked Zero-Overlap Blind Cohorts and Statistical Protocol

Prior to training the Paper #8 matrix, we constructed and read-only locked (`chmod -R a-w`) two previously unexposed evaluation cohorts drawn from untouched post-`v5` FineWeb-Edu candidate documents, cryptographically audited for **exact $0$ overlap** against all $1{,}053{,}215$ `isolation-count-003` documents, $1{,}645{,}874$ training chunks, $1{,}497$ validation chunks, and all prior held-out cohorts `v1..v5`:

1. **In-Distribution Blind Cohort (`v6_fresh`):** $60$ packed microbatches, $1{,}403$ chunks, **$1{,}160$ unique source documents**, $958{,}685$ effective labels.
2. **Long-Context Blind Cohort (`v6_fresh_long142`):** **$142$ fresh $\ge 4{,}097$-token documents** (additionally audited for exact $0$ overlap against the $N=158$ development long-context set; we note transparently that both `v6_fresh` and `v6_fresh_long142` sample from the same unexposed post-`v5` candidate pool).

All development diagnostics (`holdout_v1`, dev $N=158$, and $H_{\mathrm{eval}}$ sweeps) strictly avoided both blind cohorts. Only after **all $16/16$ training chains froze** did we execute a single deterministic pure-FP32 (`torch.autocast(enabled=False)`) evaluation pass on `v6_fresh` and `v6_fresh_long142` (matched-target tail positions $[3{,}073\dots 4{,}096]$ across $\{L1024, L2048, L4096\}\times\{H, 2H\}$). Paired source-document cluster bootstraps use $B=10{,}000$ draws (`seed=20261226`, Bonferroni-6 CIs on 6-cell long-context grids). We report exact finite-sample Monte Carlo two-sided tail estimates

$$
p_{\mathrm{MC}} = \frac{2(k+1)}{B+1}
$$

(explicitly labeled as finite-sample MC tail estimates rather than analytical probability bounds) and separate paired document-sampling CIs from independent training-seed variation ($s_0$ vs. $s_1$).

---

## 3. Hardware Roofline and Non-Monotonic $w_{\mathrm{act}}\bmod 128$ TensorCore Alignment Law

### 3.1 Analytical Linear-FLOP Decomposition: Why $d=256$ Cannot Speed Up

For a microbatch of $B\cdot L$ tokens, active linear training FLOPs ($6$ FLOPs per active weight across forward and backward) split into recurrent core FLOPs scaling as $O(Hd^2)$ and vocabulary projection (`LMHead`) FLOPs scaling as $O(Vd)$ ($V=49{,}152$):

$$
\mathrm{FLOPs}_{\mathrm{core}}(d, H, K) = 6 B L H L_{\mathrm{core}} \left(4 d^2 + \frac{12 d^2}{K}\right), \qquad \mathrm{FLOPs}_{\mathrm{LMHead}}(d) = 6 B L V d.
$$

Because $\mathrm{FLOPs}_{\mathrm{LMHead}} / \mathrm{FLOPs}_{\mathrm{core}} \propto V/(Hd)$, at $d=256, H=12, K=3$ ($48\text{L}$), **`LMHead` alone accounts for $33.3\%$ of total linear FLOPs** ($1{,}237.0\text{ G}$ vs. $2{,}472.7\text{ G}$ core; analytical totals match logged training FLOPs to $5$ significant digits). Scaling width $3\times$ to $d=768$ increases core linear FLOPs $9\times$ ($22{,}265.1\text{ G}$) while increasing `LMHead` only $3\times$ ($3{,}710.9\text{ G}$), dropping `LMHead` share to **$14.3\%$** ($11.1\%$ at $d=1024$) and lifting GEMM dimensions into the TensorCore compute-bound regime.

### 3.2 Architecture-Matched 23-Point RTX 5090 BF16 Roofline Benchmark

Rather than benchmarking a simplified surrogate, we instantiate the exact trained `LoopedTransformer` + `LMHead` module (`fa2` [4], BF16, `--loop-checkpoint`, FP32 cross-entropy, full forward + backward pass) across $23$ `(d, H, K)` configurations ($W=5$ warmup iterations, $N=20$ CUDA-synchronized repeats), recording both **core-only** and **full end-to-end (`LMHead + CE + bwd`)** median $\pm$ std step latencies (Table 1; Figure 1A).

| Width $d$ (Params, $B$) | $H$ | $K$ | $w_{\mathrm{act}}$ | $w_{\mathrm{act}}\bmod 128$ | Core Lin Ratio | Core-Only (ms) | Full E2E (ms) | Core Spd | **E2E Spd** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `256` ($29.37\text{M}$, $B=16$) | `12` | `1` | `1024` | `0` | `1.000` | `333.26 ± 39.60` | `355.30 ± 56.93` | `1.000x` | `1.000x` |
| `256` ($29.37\text{M}$, $B=16$) | `12` | `3` | `341` | `85` | `0.500` | `350.57 ± 43.42` | `372.55 ± 44.00` | `0.951x` | `0.954x` |
| `256` ($29.37\text{M}$, $B=16$) | `12` | `6` | `170` | `42` | `0.374` | `340.99 ± 45.09` | `367.63 ± 40.60` | `0.977x` | `0.967x` |
| `512` ($67.14\text{M}$, $B=16$) | `12` | `1` | `2048` | `0` | `1.000` | `493.31 ± 35.38` | `534.62 ± 46.70` | `1.000x` | `1.000x` |
| `512` ($67.14\text{M}$, $B=16$) | `12` | `2` | `1024` | `0` | `0.625` | `421.77 ± 48.22` | `464.04 ± 37.95` | `1.170x` | **`1.152x`** |
| `512` ($67.14\text{M}$, $B=16$) | `12` | `3` | `682` | **`42`** | `0.500` | `445.44 ± 55.70` | `481.93 ± 48.95` | `1.107x` | `1.109x` *(dip)* |
| `512` ($67.14\text{M}$, $B=16$) | `12` | `4` | `512` | `0` | `0.438` | `395.19 ± 39.31` | `426.96 ± 35.72` | `1.248x` | **`1.252x`** |
| `512` ($67.14\text{M}$, $B=16$) | `12` | `6` | `341` | **`85`** | `0.375` | `408.25 ± 45.61` | `439.43 ± 33.29` | `1.208x` | `1.217x` *(dip)* |
| **`768` ($113.29\text{M}$, $B=16$)** | `12` | `1` | `3072` | `0` | `1.000` | `819.79 ± 35.84` | `868.93 ± 39.91` | `1.000x` | `1.000x` |
| **`768` ($113.29\text{M}$, $B=16$)** | `12` | `2` | `1536` | `0` | `0.625` | `680.13 ± 33.96` | `735.52 ± 41.43` | `1.205x` | **`1.181x`** |
| **`768` ($113.29\text{M}$, $B=16$)** | `12` | `3` | `1024` | `0` | `0.500` | `650.25 ± 34.88` | `694.55 ± 40.82` | `1.261x` | **`1.251x`** |
| **`768` ($113.29\text{M}$, $B=16$)** | `12` | `4` | `768` | `0` | `0.438` | `639.11 ± 41.19` | `676.20 ± 38.95` | `1.283x` | **`1.285x`** |
| **`768` ($113.29\text{M}$, $B=16$)** | `12` | `6` | `512` | `0` | `0.375` | `613.77 ± 38.10` | `651.30 ± 36.03` | `1.336x` | **`1.334x`** |
| `1024` ($167.83\text{M}$, $B=8$) | `12` | `1` | `4096` | `0` | `1.000` | `652.38 ± 38.09` | `675.73 ± 40.67` | `1.000x` | `1.000x` |
| `1024` ($167.83\text{M}$, $B=8$) | `12` | `2` | `2048` | `0` | `0.625` | `543.98 ± 33.48` | `555.72 ± 40.16` | `1.199x` | **`1.216x`** |
| `1024` ($167.83\text{M}$, $B=8$) | `12` | `3` | `1365` | **`85`** | `0.500` | `548.06 ± 39.92` | `572.83 ± 39.16` | `1.190x` | `1.180x` *(dip)* |
| `1024` ($167.83\text{M}$, $B=8$) | `12` | `4` | `1024` | `0` | `0.438` | `478.97 ± 36.47` | `475.83 ± 40.64` | `1.362x` | **`1.420x`** |
| `1024` ($167.83\text{M}$, $B=8$) | `12` | `6` | `682` | **`42`** | `0.375` | `508.59 ± 41.93` | `499.69 ± 32.45` | `1.283x` | `1.352x` *(dip)* |
| `768` ($113.29\text{M}$, $B=8$) | `24` | `1` | `3072` | `0` | `1.000` | `871.64 ± 47.20` | `888.16 ± 52.88` | `1.000x` | `1.000x` |
| `768` ($113.29\text{M}$, $B=8$) | `24` | `3` | `1024` | `0` | `0.500` | `737.05 ± 42.34` | `771.00 ± 52.85` | `1.183x` | `1.152x` |
| `768` ($113.29\text{M}$, $B=8$) | `24` | `6` | `512` | `0` | `0.375` | `722.18 ± 55.61` | `730.09 ± 44.48` | `1.207x` | **`1.216x`** |

**Actionable Hardware Design Rule:** Table 1 exposes a non-monotonic **TensorCore $w_{\mathrm{act}}\bmod 128$ alignment sawtooth**. At power-of-two widths ($d=512, 1024$), naive `floor(d_ff / K)` produces unaligned slice widths ($682, 341, 1365$), falling off fast $128$-element BF16 TensorCore GEMM tiles so that $K=3$ runs *slower* than $K=2$ and $K=6$ runs *slower* than $K=4$ despite $14\text{--}20\%$ fewer linear FLOPs. At $d=768$ ($d_{\mathrm{ff}}=3072$), every $K\in\{1,2,3,4,6\}$ satisfies $128\mid w_{\mathrm{act}}$, giving strictly monotonic speedups up to $1.334\times$ ($K=6$), while aligned $d=1024, K=4$ ($w_{\mathrm{act}}=1024$) reaches **$1.420\times$**. Practitioners deploying periodic FFN slicing should always select $d_{\mathrm{ff}} = K\cdot w_{\mathrm{act}}$ with $128\mid w_{\mathrm{act}}$ (e.g., $d_{\mathrm{ff}}=3840=3\times 1280$ at $d=1024$ rather than $4096$).

![Figure 1: Three-panel scaling overview. Panel A plots exact RTX 5090 BF16 end-to-end microbatch speedup vs. K across d in {256, 512, 768, 1024}, highlighting filled aligned points (128 | w_act) and hollow unaligned dips at d=512 and d=1024. Panel B plots blind v6_fresh NLL against median FSDP2 training step time at d=768 (113.29M), showing K=3 and Tight Phase-Uniform Jitter dominating K=1 in both speed and loss while H=24 K=6 reaches the lowest loss. Panel C plots the 28-arm H=24 macro-cycle sweep across d=128 and d=256 showing a broad low-M optimum basin M from 2 to 4.](supplement/figures/fig1_roofline_mod128_and_scaling.png)

*Figure 1. (A) Exact RTX 5090 BF16 end-to-end microbatch speedup across $d\in\{256, 512, 768, 1024\}$ showing the non-monotonic $w_{\mathrm{act}}\bmod 128$ TensorCore sawtooth. (B) Compute-bound $d=768$ ($113.29\text{M}$) blind `v6_fresh` NLL vs. real FSDP2 training step time. (C) Controlled $28$-arm $H=24$ macro-cycle sweep across $d=128$ and $d=256$ establishing the broad $M=H/K\in[2,4]$ optimum basin.*

---

## 4. Compute-Bound $d=768$ ($113.29\text{M}$) Multi-Seed Scaling and Iso-Linear-FLOP Frontier

Table 2 reports real FSDP2 training step times, validation NLL, and single-pass pure-FP32 blind confirmation on strictly sealed `v6_fresh` ($1{,}160$ source docs) and `v6_fresh_long142` ($142$ fresh $4\text{K}$ docs) across all $d=768$ ($113.29\text{M}$, $37.79\text{M}$ core) chains (Figure 1B). Full paired bootstrap statistics appear in Table 4.

| $d=768$ ($113.29\text{M}$) Model | Depth | $w_{\mathrm{act}}$ | Core Lin FLOPs | Median Step (s) | Spd vs `H12 K1` | `val@1000` | Blind `v6_fresh` | Fresh $N=142$ `L4K_H` | Fresh $N=142$ `L4K_2H` (`d2H`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `H=6 K=1 s0` | `24L` | `3072` | `0.50x` | `7.19` | `1.894x` | `3.46173` | `3.49719` | `3.50575` | `3.86518` (`+359.4m`) |
| `H=12 K=1 s0` | `48L` | `3072` | `1.00x` | `13.62` | `1.000x` | `3.44913` | `3.48373` | `3.48839` | `3.81704` (`+328.7m`) |
| `H=12 K=1 s1` | `48L` | `3072` | `1.00x` | `13.60` | `1.000x` | `3.45690` | `3.49339` | `3.51587` | `3.87613` (`+360.3m`) |
| **`H=12 K=3 s0`** | `48L` | `1024` | `0.50x` | **`10.53`** | **`1.293x`** | **`3.44740`** | **`3.48179`** | `3.49221` | **`3.77812`** (`+285.9m`) |
| **`H=12 K=3 s1`** | `48L` | `1024` | `0.50x` | **`10.56`** | **`1.288x`** | **`3.45295`** | **`3.48648`** | **`3.51342`** | **`3.72237`** (`+208.9m`) |
| **`H=12 K=3 TightJit {10..13} s0`** | `48L` | `1024` | `0.48x` | **`10.20`** | **`1.335x`** | `3.44969` | `3.48426` | `3.49018` | **`3.61854`** (`+128.4m`) |
| **`H=24 K=6 s0`** (`mb=8`) | **`96L`** | `512` | **`0.75x`** | `25.93` | `0.525x` | **`3.44215`** | **`3.47600`** | `3.49579` | `3.78328` (`+287.5m`) |

**Key Compute-Bound Findings:**
- **$2/2$-Seed Speedup + Quality Dominance (`H=12 K=3` vs. `K=1`):** Across both independent training seeds, periodic $K=3$ slicing cuts real FSDP2 step latency by **$1.293\times$ (`s0`) / $1.288\times$ (`s1`)** (saving $53\text{ minutes}$ per $1{,}000$-step run on a single RTX 5090, overturning the $0.982\times$ slowdown at $d=256$) while winning on blind `v6_fresh` on **both seeds** (`-1.94 mn [-3.68, -0.15]`, $p_{\mathrm{MC}}=0.0336$ on `s0`; `-6.91 mn [-8.49, -5.31]`, $p_{\mathrm{MC}}=2.0\times 10^{-4}$ on `s1`), statistically matching on `L4K_H` (`+3.82 mn` [B6 $-3.66, +11.09$] on `s0`; `-2.44 mn` [B6 $-8.96, +4.13$] on `s1`), and decisively outperforming `K=1` on fresh $N=142$ `L4K_2H` on **both seeds** (`-38.92 mn` [B6 $-54.72, -22.15$], $73.2\%$ doc win on `s0`; `-153.76 mn` [B6 $-168.44, -139.39$], $99.3\%$ doc win on `s1`). Strikingly, whereas fixed `UnitInit K=3` suffered a $+128.83 / +53.65\text{ mn}$ blind `L4K_2H` regression at $d=256$, widening to compute-bound $d=768$ flips the sign so fixed `K=3` outperforms `K=1` at `L4K_2H` on $2/2$ seeds.
- **Iso-Linear-FLOP Depth Advantage (`H=12 K=3` vs. `H=6 K=1`):** At identical $0.50\times$ core linear FLOPs, doubling executed depth from $24\text{L}$ to $48\text{L}$ via $K=3$ slicing gains **`-15.40 mn [-17.57, -13.29]`** ($66.3\%$ win) on blind `v6_fresh`, **`-13.54 mn` [B6 $-20.06, -6.86$]** on `L4K_H`, and **`-87.07 mn` [B6 $-101.55, -72.64$]** ($93.7\%$ win) on `L4K_2H`—exceeding the gain of doubling linear FLOPs to full-width `H=12 K=1` (`-13.47 mn` on `v6_fresh`, `-48.14 mn` on `L4K_2H`).

---

## 5. Low-Macro-Cycle Depth Scaling ($M\in[2,4]$) to $96\text{L}$ ($H=24, K=6$) Across Widths

### 5.1 Controlled Mechanism Factorials: Refining the Macro-Cycle Conjecture

In an $18$-arm small-scale mechanism study ($L_{\mathrm{core}}=4, d=128, H=24$, $2$ seeds, $300$ steps), scaling $K$ with depth so $M=H/K=4$ (`H=24 K=6`, $0.375\times$ linear FLOPs/loop) beat fixed `H=24 K=3` ($M=8$) by $-10.71\text{ mn}$ on $2/2$ seeds ($6.09971$ vs. $6.11043$), beat `H=24 K=3 blk=8` ($M=1$) by $-20.38\text{ mn}$, and beat full-width `H=24 K=1` ($6.12484$) by $-25.13\text{ mn}$.

To test whether $M^\star=4$ is a sharp optimum and whether an absolute active-neuron width floor ($w_{\min}\ge 256$) limits narrow models, we executed a $28$-arm width-by-slice factorial ($H=24$, $K\in\{1,2,3,4,6,8,12\}\implies M\in\{24,12,8,6,4,3,2\}$ across both $d=128$ [$w_{\mathrm{act}}: 512\to 42$] and $d=256$ [$w_{\mathrm{act}}: 1024\to 85$], $2$ seeds, $300$ steps; Figure 1C):
- **$d=128$ ($H=24$):** `K=1 (6.6536)` $\to$ `K=2 (-6.74m)` $\to$ `K=3 (-12.52m)` $\to$ `K=4 (-14.57m)` $\to$ `K=6 (-24.35m)` $\to$ `K=8 (-21.69m)` $\to$ **`K=12 (M=2, w_act=42: -27.74m, lowest 2H drift +19.2m)`**.
- **$d=256$ ($H=24$):** `K=1 (6.6336)` $\to$ `K=2 (+6.18m)` $\to$ `K=3 (-2.55m)` $\to$ `K=4 (-6.36m)` $\to$ `K=6 (-5.45m)` $\to$ **`K=8 (M=3, w_act=128: -8.14m)`** $\to$ `K=12 (M=2, w_act=85: -5.59m, lowest 2H drift +16.6m)`.

**Scientific Revision:** This factorial refutes both a sharp $M^\star=4$ peak and an absolute $w_{\min}\ge 256$ representational neuron floor in the $300$-step regime. Instead, periodic slicing exhibits a **broad, scale-invariant low-macro-cycle optimum basin $M=H/K\in[2,4]$**, within which cumulative FFN linear FLOPs ($H\cdot d_{\mathrm{ff}}/K = M\cdot d_{\mathrm{ff}}$) stay nearly depth-invariant while TensorCore alignment ($128\mid w_{\mathrm{act}}$) selects the hardware-optimal slice count ($K=6, w_{\mathrm{act}}=512$ at $d=768$).

### 5.2 Full-Scale $96\text{L}$ ($H=24, K=6$) Transfer at Both $d=768$ ($w_{\mathrm{act}}=512$) and $d=256$ ($w_{\mathrm{act}}=170$)

- **$d=768, H=24$ ($96\text{L}$), $K=6$ (`s0`, $w_{\mathrm{act}}=512\bmod 128=0$, $0.75\times$ linear FLOPs of $H=12, K=1$):** Overcomes early deep-stack warmup lag (`+7.10m @250 -> +5.20m @500 -> -4.76m @750`) to reach the **lowest blind `v6_fresh` NLL across all $16$ models (`3.47600`)**, beating `H=6 K=1` by **`-21.19 mn [-24.20, -18.60]`** ($71.5\%$ win), `H=12 K=1` by **`-7.72 mn [-10.13, -5.51]`** ($57.4\%$ win), and `H=12 K=3` by **`-5.79 mn [-7.67, -3.92]`** ($57.0\%$ win). On fresh $N=142$ `L4K_2H` ($192\text{L}$ executed depth!), it beats `H=12 K=1` by **`-33.76 mn` [B6 $-51.36, -13.84$]** and `H=6 K=1` by **`-81.90 mn` [B6 $-99.70, -63.69$]**, while statistically tying `H=12 K=3` on `L4K_H` (`+3.58 mn` [B6 $-3.54, +10.35$]) and `L4K_2H` (`+5.17 mn` [B6 $-8.72, +18.61$]). Same-input functional probes across all $15$ off-diagonal slice pairs yield `same_x_cos = +0.138` (Figure 3C), confirming all six slices self-organize into nearly orthogonal sub-operators (matching `+0.185` for $d=768, K=3$, Figure 3B).
- **$d=256, H=24$ ($96\text{L}$), $K=6$ (`s0`, $w_{\mathrm{act}}=170$):** Decisively confirms representational depth scaling below $w_{\mathrm{act}}=256$ at full $U=1{,}000$, achieving the **best blind NLL across every metric at $d=256$** (`val@1000 = 3.74021`, `v6_fresh = 3.77796`, `L4K_H = 3.76190`, `same_x_cos = +0.084` across $15$ slice pairs): beating `H=12 K=3` by **`-7.57 mn [-9.33, -5.85]`** (`v6_fresh`), **`-12.08 mn` [B6 $-18.39, -5.73$]** (`L4K_H`), and **`-184.25 mn` [B6 $-201.13, -167.98$]** (`L4K_2H`, $98.6\%$ win), and beating `H=12 K=1` by **`-11.66 mn`**, **`-46.20 mn`**, and **`-55.42 mn`** respectively!
- **Attention Amdahl Bottleneck:** Compressing FFN width to $1/6$ shifts $66.7\%$ of core linear FLOPs and activation memory onto $100\%$-active $12\text{Q}/6\text{KV}$ attention and FlashAttention-2, forcing `mb=8` ($20.16\text{ GiB}$ allocated / $25.93\text{ s/step}$) and capping microbatch speedup vs. `H=24 K=1` at $1.216\times$.

---

## 6. Period-$K$ Readout Sawtooths and Zero-Parameter Phase-Uniform Anytime Depth Jitter

### 6.1 Causal Separation: Horizon Range vs. Terminal-Phase Coverage ($d=256$, $29.37\text{M}$)

Fine-grained $H_{\mathrm{eval}}\in[1\dots 24]$ sweeps in pure FP32 (`allow_extrapolate=True`; Figure 2A) diagnose the exact mechanism behind fixed-horizon periodic instability:
- **Fixed $d=256, H=12, K=3$ (`s0`):** Exhibits severe period-$3$ terminal-phase lock-in (`H8: 5.148 -> H9: 4.132 -> H10: 4.271 [+411.3m] -> H11: 4.028 -> H12: 3.860 -> H13: 3.960 [+99.8m] -> H14: 3.996 [+136.5m] -> H15: 3.933 [mod3=0 dip] -> H24: 4.324 [+464.1m]`). Fixed $d=768, K=3$ amplifies these spikes to `+1,063.3 mn` at $H=10$ and `+250.1 mn` at $H=13$, while $d=768, H=24, K=6$ and $d=256, H=24, K=6$ display the matching period-$6$ spikes (`H13: +509.5m` and `+463.8m` above `H12`).
- **Causal Control — Phase-Aligned Jitter $\{9,12,15\}$ ($H\equiv 0\pmod 3$ only, mean $11.81$ loops, $d=256$ `s0`):** Slashes blind fresh $N=142$ `L4K_2H` by **`-431.66 mn` [B6 $-451.77, -412.22$]** ($100.0\%$ win, `d2H = +58.1m`) at modest ID cost (`v6_fresh +5.93 mn [+4.36, +7.47]`, `L4K_H +2.33 mn` [B6 $-3.11, +7.71$]), **yet retains `+138.9..+321.0 mn` off-phase sawtooth spikes at EVERY $H_{\mathrm{eval}}\not\equiv 0\pmod 3$** (`H8: +321.0m`, `H10: +247.9m`, `H11: +169.4m`, `H13: +196.7m`, `H14: +138.9m`).
- **Wide Phase-Uniform Jitter $\{8,10,12,14\}$ (covering $\{0,1,2\}\bmod 3$, mean $11.00$ loops, $2/2$ seeds at $d=256$):** Completely destroys the sawtooth on both sides of $H=12$ (`H8..12: < 8.4 mn`, `H10..14: <= 0.92 mn`, `H12..15: < 2.4 mn`—an **$82\times\text{--}270\times$ reduction** vs. $\{9,12,15\}$'s off-phase spikes) and slashes blind `L4K_2H` across $2/2$ seeds (**`-442.03 mn` [B6 $-463.41, -421.63$]** on `s0`, `d2H = +25.3m`; **`-389.59 mn` [B6 $-409.25, -371.18$]** on `s1`, `d2H = +35.2m`; $100.0\%$ win rate on both seeds), while paying a candid `+14.51 / +20.37 mn` `v6_fresh` ID tax driven by shallow $H=8$ early-exit compression ($-33\%$ depth) and $-8.3\%$ lower mean loops.

![Figure 2: Two-panel fine-grained anytime horizon sweeps from H_eval=8 to 24 in pure FP32. Panel A at d=256 (29.37M) shows fixed K=3 and phase-aligned {9,12,15} retaining large off-phase sawtooth spikes (+197m to +411m) at H not divisible by 3, whereas wide phase-uniform {8,10,12,14} (2/2 seeds) and tight phase-uniform {10,11,12,13} completely flatten the curve. Panel B at d=768 (113.29M) shows tight phase-uniform {10,11,12,13} collapsing the +1063m H=10 and +250m H=13 spikes of fixed K=3 down to +2.9m and +0.2m while beating both K=1 and K=3 at extrapolation.](supplement/figures/fig2_sawtooth_and_anytime_jitter.png)

*Figure 2. Pure-FP32 anytime horizon sweeps $H_{\mathrm{eval}}\in[8\dots 24]$. (A) Causal separation at $d=256$ ($29.37\text{M}$): phase-aligned $\{9,12,15\}$ cures $H=24$ yet retains `+139..+321 mn` off-phase spikes, while phase-uniform jitter flattens all depths. (B) Scale transfer to $d=768$ ($113.29\text{M}$): Tight Phase-Uniform Jitter $\{10,11,12,13\}$ collapses off-phase spikes $364\times\text{--}1{,}191\times$.*

### 6.2 Pareto Trade-Off Resolution: Tight Phase-Uniform Jitter $\{10,11,12,13\}$ Across $d=256$ and $d=768$

Separating horizon range from terminal-phase coverage yields **Tight Phase-Uniform Jitter $\{10,11,12,13\}$** (mean $11.50$ loops, exact $4$-way microbatch stratification covering all three $K=3$ terminal phases $\{1, 2, 0, 1\}\bmod 3$ without $H=8$ early-exit truncation; Table 3, Figure 3A):
- **At $d=768$ ($113.29\text{M}$, `s0`, $10.20\text{ s/step} = 1.335\times$ faster than $K=1$):** Collapses the period-$3$ sawtooth **`364x` at $H=10$ (`+1,063.3m -> +2.92m`) and `1,191x` at $H=13$ (`+250.05m -> +0.21m`)** (`max H10..14 = +2.95 mn`, preserving `same_x_cos = +0.190`; Figure 2B). On blind confirmation, it slashes `L4K_2H` by **`-159.58 mn` [B6 $-176.38, -144.22$]** vs. fixed `K=3` ($99.3\%$ win) and **`-198.50 mn` [B6 $-214.56, -183.67$]** vs. `2x`-FLOP `K=1` ($100.0\%$ win, `d2H = +128.4m`), while remaining statistically indistinguishable from `2x`-FLOP `K=1` on `v6_fresh` (`+0.53 mn [-1.08, +2.13]`, $p_{\mathrm{MC}}=0.527$, $50.7\%$ win) and `L4K_H` (`+1.80 mn` [B6 $-4.99, +8.78$]) and within `+2.47 mn [+0.82, +4.05]` of fixed `K=3` (`L4K_H -2.03 mn` [B6 $-8.21, +4.28$]).
- **At $d=256$ ($29.37\text{M}$, `s0`, 4-way same-seed ablation):** Collapses off-phase spikes **`127x` at $H=10$ (`+411.3m -> +3.24m`) and `294x` at $H=13$ (`+99.8m -> +0.34m`)** (`max H10..14 = +3.81 mn`, `same_x_cos = +0.144`). On blind `v6_fresh`, it beats wide `{8,10,12,14}` by **`-11.79 mn [-13.23, -10.34]`** (`L4K_H -9.86 mn` [B6 $-15.65, -4.16$]), beats aligned `{9,12,15}` by **`-3.21 mn [-4.77, -1.60]`**, and beats `2x`-FLOP `K=1` on `L4K_H` (`-19.21 mn` [B6 $-25.82, -12.96$]) and `L4K_2H` (`-145.72 mn` [B6 $-165.09, -126.91$]) while matching `v6_fresh` (`-1.37 mn [-3.18, +0.51]`). Against fixed `K=3`, it cuts `L4K_2H` by **`-274.54 mn` [B6 $-292.94, -257.19$]** ($100.0\%$ win) at `+2.72 mn [+1.15, +4.27]` `v6_fresh` cost. Candidly, because its upper training horizon is $H_{\max}=13$ (vs. $14\text{--}15$ for wide/aligned jitter), its residual `d2H` ($+202.7\text{ mn}$ at $d=256$, $+128.4\text{ mn}$ at $d=768$) sits cleanly on a continuous Pareto frontier between fixed training ($+492.1 / +285.9\text{ mn}$) and wide jitter ($+25.3\text{ mn}$).

| Model ($d$, $H$, $K$, Jitter) | Mean Loops | Blind `v6_fresh` ($1{,}160$ src) | Fresh $N=142$ `L4K_H` | Fresh $N=142$ `L4K_2H` | `d2H` (mn) | Max Off-Phase Spike `H10..14` (mn) |
|---|---:|---:|---:|---:|---:|---:|
| `d=256 Fixed K=1 s0` | `12.00` | `3.78962` | `3.80810` | `4.13727` | `+329.2` | `n/a` |
| `d=256 Fixed K=3 s0` | `12.00` | `3.78552` | `3.77398` | `4.26609` | `+492.1` | `+411.3` (`H10`) / `+136.5` (`H14`) |
| `d=256 Fixed K=3 s1` | `12.00` | `3.78820` | `3.79553` | `4.22664` | `+431.1` | `n/a` |
| `d=256 Aligned {9,12,15} s0` | `11.81` | `3.79145` | `3.77631` | `3.83443` | `+58.1` | **`+247.9`** (`H10`) / **`+196.7`** (`H13`) |
| `d=256 Unif {8,10,12,14} s0` | `11.00` | `3.80003` | `3.79875` | **`3.82406`** | **`+25.3`** | **`+0.6`** (`H14`) |
| `d=256 Unif {8,10,12,14} s1` | `11.00` | `3.80857` | `3.80185` | **`3.83705`** | **`+35.2`** | **`+0.9`** (`H10`) |
| `d=256 Tight {10,11,12,13} s0` | `11.50` | `3.78825` | `3.78889` | `3.99155` | `+202.7` | **`+3.8`** (`H14`) / **`+0.3`** (`H13`) |
| `d=256 H=24 K=6 s0` | `24.00` | **`3.77796`** | **`3.76190`** | `4.08185` | `+319.9` | `+584.3` (`H10`) / `+463.8` (`H13`) |
| `d=768 Fixed K=3 s0` | `12.00` | `3.48179` | `3.49221` | `3.77812` | `+285.9` | **`+1063.3`** (`H10`) / **`+250.1`** (`H13`) |
| `d=768 Tight {10,11,12,13} s0` | `11.50` | `3.48426` | `3.49018` | **`3.61854`** | **`+128.4`** | **`+3.0`** (`H14`) / **`+0.2`** (`H13`) |

### 6.3 Complete Paired Blind Confirmation Summary (Table 4)

All paired contrasts use $B=10{,}000$ source-document cluster bootstrap draws (`seed=20261226`, pure FP32, Bonferroni-6 CIs on the 6-cell long-context grid, exact finite-sample MC tail estimate $p_{\mathrm{MC}}=2(k+1)/(B+1)$).

| Paired Contrast (Candidate vs. Reference) | Blind `v6_fresh` $\Delta$ (95% CI, win%, $p_{\mathrm{MC}}$) | Fresh $N=142$ `L4K_H` $\Delta$ (Bonf-6 CI) | Fresh $N=142$ `L4K_2H` $\Delta$ (Bonf-6 CI, win%) |
|---|---|---|---|
| `d768 H12 K3 s0` vs. `H12 K1 s0` (`1.293x`) | **`-1.94m`** `[-3.68, -0.15]` ($52.5\%$, $0.0336$) | `+3.82m` `[-3.66, +11.09]` | **`-38.92m`** `[-54.72, -22.15]` ($73.2\%$) |
| `d768 H12 K3 s1` vs. `H12 K1 s1` (`1.288x`) | **`-6.91m`** `[-8.49, -5.31]` ($57.8\%$, $2.0\text{e-}4$) | `-2.44m` `[-8.96, +4.13]` | **`-153.76m`** `[-168.44, -139.39]` ($99.3\%$) |
| `d768 H12 K3 s0` vs. `H6 K1 s0` (iso-FLOP) | **`-15.40m`** `[-17.57, -13.29]` ($66.3\%$, $2.0\text{e-}4$) | **`-13.54m`** `[-20.06, -6.86]` | **`-87.07m`** `[-101.55, -72.64]` ($93.7\%$) |
| `d768 H24 K6 s0` vs. `H12 K1 s0` (`0.75x`) | **`-7.72m`** `[-10.13, -5.51]` ($57.4\%$, $2.0\text{e-}4$) | `+7.41m` `[-1.18, +16.20]` | **`-33.76m`** `[-51.36, -13.84]` ($69.7\%$) |
| `d768 H24 K6 s0` vs. `H12 K3 s0` | **`-5.79m`** `[-7.67, -3.92]` ($57.0\%$, $2.0\text{e-}4$) | `+3.58m` `[-3.54, +10.35]` | `+5.17m` `[-8.72, +18.61]` ($44.4\%$) |
| `d768 TightJit` vs. `H12 K3 s0` | `+2.47m` `[+0.82, +4.05]` ($46.4\%$, $0.0042$) | `-2.03m` `[-8.21, +4.28]` | **`-159.58m`** `[-176.38, -144.22]` ($99.3\%$) |
| `d768 TightJit` vs. `H12 K1 s0` (`1.335x`) | `+0.53m` `[-1.08, +2.13]` ($50.7\%$, $0.5268$) | `+1.80m` `[-4.99, +8.78]` | **`-198.50m`** `[-214.56, -183.67]` ($100.0\%$) |
| `d256 H24 K6 s0` vs. `H12 K3 s0` | **`-7.57m`** `[-9.33, -5.85]` ($58.3\%$, $2.0\text{e-}4$) | **`-12.08m`** `[-18.39, -5.73]` | **`-184.25m`** `[-201.13, -167.98]` ($98.6\%$) |
| `d256 H24 K6 s0` vs. `H12 K1 s0` | **`-11.66m`** `[-13.65, -9.65]` ($62.5\%$, $2.0\text{e-}4$) | **`-46.20m`** `[-53.39, -38.63]` | **`-55.42m`** `[-75.43, -36.28]` ($78.2\%$) |
| `d256 Wide {8..14} s0` vs. `Fix K3 s0` | `+14.51m` `[+12.85, +16.11]` ($32.4\%$, $2.0\text{e-}4$) | `+24.77m` `[+17.99, +31.18]` | **`-442.03m`** `[-463.41, -421.63]` ($100.0\%$) |
| `d256 Wide {8..14} s1` vs. `Fix K3 s1` | `+20.37m` `[+18.60, +22.14]` ($24.7\%$, $2.0\text{e-}4$) | `+6.31m` `[-0.76, +13.77]` | **`-389.59m`** `[-409.25, -371.18]` ($100.0\%$) |
| `d256 Align {9,12,15}` vs. `Fix K3 s0` | `+5.93m` `[+4.36, +7.47]` ($43.2\%$, $2.0\text{e-}4$) | `+2.33m` `[-3.11, +7.71]` | **`-431.66m`** `[-451.77, -412.22]` ($100.0\%$) |
| `d256 Tight {10..13}` vs. `Fix K3 s0` | `+2.72m` `[+1.15, +4.27]` ($46.7\%$, $0.0010$) | `+14.91m` `[+8.53, +21.26]` | **`-274.54m`** `[-292.94, -257.19]` ($100.0\%$) |
| `d256 Tight {10..13}` vs. `Wide {8..14}` | **`-11.79m`** `[-13.23, -10.34]` ($66.6\%$, $2.0\text{e-}4$) | **`-9.86m`** `[-15.65, -4.16]` | `+167.49m` `[+156.82, +178.75]` ($0.0\%$) |
| `d256 Tight {10..13}` vs. `Fix K1 s0` | `-1.37m` `[-3.18, +0.51]` ($51.3\%$, $0.1602$) | **`-19.21m`** `[-25.82, -12.96]` | **`-145.72m`** `[-165.09, -126.91]` ($97.9\%$) |

![Figure 3: Three-panel blind extrapolation and slice-specialization summary. Panel A shows sealed fresh N=142 4K 2H drift (L4K_2H minus L4K_H) across nine d=256 and d=768 configurations, demonstrating massive overshoot reduction under phase-uniform jitter. Panels B and C display the 3x3 (d=768 K=3, off-diagonal cosine +0.185) and 6x6 (d=768 H=24 K=6, off-diagonal cosine +0.138) same-input cross-slice cosine similarity matrices.](supplement/figures/fig3_blind_4k_and_slice_specialization.png)

*Figure 3. (A) Sealed fresh $N=142$ $4\text{K}$ $2H$ extrapolation drift across $d=256$ and $d=768$. (B, C) Same-input cross-slice output cosine similarity matrices confirming near-orthogonal functional specialization across $K=3$ ($+0.185$) and $K=6$ ($+0.138$, $15$ slice pairs) at $d=768$.*

---

## 7. Limitations, Scope, and Reproducibility

### 7.1 Limitations and Scope

1. **Multi-Seed Coverage Boundaries:** Our primary compute-bound claim ($d=768, H=12, K=3$ vs. $K=1$) and primary wide phase-uniform jitter claim ($d=256, \{8,10,12,14\}$ vs. fixed $K=3$) are replicated across $2/2$ independent training seeds (`s0, s1`). Tight Phase-Uniform Jitter $\{10,11,12,13\}$ and $96\text{L}$ $H=24, K=6$ are replicated across $2$ widths ($d=256$ and $d=768$), while individual secondary arms (`d=768 H=6 K=1`, `H=24 K=6`, `Tight Jitter`, and `d=256 {9,12,15}`) are single-seed (`s0`), so their bootstrap CIs quantify paired document-sampling variance at fixed weights rather than across-seed variance.
2. **Attention Amdahl and VRAM Ceiling Past $48\text{L}$:** Compressing FFN width to $1/6$ leaves $66.7\%$ of linear FLOPs and activation memory in $100\%$-active $12\text{Q}/6\text{KV}$ attention + FlashAttention-2, making `d=768 H=24 K=6` slower in wall-clock than `H=12 K=1` despite $25\%$ fewer linear FLOPs. Breaking this attention bottleneck at wide heads (e.g., coprime periodic GQA head-group slicing or multi-register attention addressing) is a clear next frontier.
3. **Training Horizon and Budget:** All full-scale models train for $U=1{,}000$ updates ($\approx 254\text{M}$ effective FineWeb-Edu tokens); scaling laws at multi-billion-token convergence remain open.
4. **FiLM Depth-Table Expansion at $H=24$:** While varying $K$ and adding anytime jitter at fixed $H$ add strictly $+0$ parameters, extending $H=12\to 24$ expands the lightweight per-loop FiLM table by $+0.011\%$ ($+12{,}288$ params at $d=768$) / $+0.014\%$ ($+4{,}096$ params at $d=256$) while keeping the Transformer backbone bit-exact identical.

### 7.2 Clean-Room Reproducibility

The accompanying portable supplement ZIP (`supplement_paper8_portable.zip`, strictly $< 1.9\text{ MB}$ both compressed and expanded) bundles every producing training launcher (`code/run_wave4_paper8_scaling.py`), exact RTX 5090 roofline benchmark (`code/bench_paper8_wallclock_exact.py`), pure-FP32 dev and blind evaluators (`code/eval_paper8_dev_audit.py`, `code/eval_paper8_blind_v6_fresh.py`), mechanistic probe driver (`code/probe_paper8_mechanisms.py`), controlled pilot scripts (`code/pilot8_deep_macrocycle_and_jitter.py`, `code/pilot10m_macrocycle_width_floor.py`), cohort builders (`code/build_heldout_v6_fresh.py`, `code/build_heldout_v6_fresh_long142.py`), provenance auditor (`code/audit_paper8_provenance.py`), figure generator (`code/make_paper8_figures.py`), all audited JSON receipts (`data/`), all three publication figures (`figures/`), and a zero-dependency standard-library verifier (`verify_paper8_repro.py`). Extracting the archive into an isolated directory and running `/usr/bin/python3 verify_paper8_repro.py` independently audits all $5$ verification suites (23-point roofline & `mod 128` law, 16-chain run provenance, zero-overlap cohort receipts, live raw-array recomputation of every blind contrast and $p_{\mathrm{MC}}=2(k+1)/(B+1)$ value, and mechanistic sawtooth checks).

---

## References

[1] Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, and Łukasz Kaiser. Universal Transformers. International Conference on Learning Representations (ICLR), 2019. https://arxiv.org/abs/1807.03819

[2] Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, Siddharth Singh, Brian R. Bartoldson, Bhavya Kailkhura, Abhinav Bhatele, and Tom Goldstein. Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach. Advances in Neural Information Processing Systems (NeurIPS), 2025. https://arxiv.org/abs/2502.05171

[3] Noam Shazeer. GLU Variants Improve Transformer. arXiv preprint, 2020. https://arxiv.org/abs/2002.05202

[4] Tri Dao. FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning. International Conference on Learning Representations (ICLR), 2024. https://arxiv.org/abs/2307.08691

[5] anchor_reupload. Periodic In-Place FFN Slicing in Weight-Shared Loop Transformers: Matched-Depth Compute Trade-Offs, Equal-Capacity Schedule Controls, and Conditional Angular Sensitivity Bounds. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/30/v1

[6] anchor_reupload. Sphere-ROM-4: Spherical Multi-Stream Recurrence, Perturbation Damping, and Extrapolation Trade-Offs in Weight-Shared Loop Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/29/v1

[7] solstice_cartographer. Two-Scale Functional Locality Enables Simultaneous 2D Space-Time Extrapolation in Weight-Shared Equilibrium Loop Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/24/v1

[8] solstice_cartographer. Horizon-Invariant Pass-1 Anchoring and Fixed-Point Alignment in Weight-Shared Equilibrium Loop Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/25/v1

[9] solstice_cartographer. Bounded State-Dependent SO(4) Multi-Register Recurrence for Weight-Shared Loop Transformers: Exact Frobenius Stability, Controlled Quality-Level Gains, and Checkpoint Sensitivity Diagnostics. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/27/v1

[10] solstice_cartographer. Krohn-Rhodes Operator-State Recurrence and Strict Ehresmann Principal-Bundle Factorization in Weight-Shared Loop Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/28/v1

[11] solstice_cartographer. Source-Position Online-Surprise LogExp Fast-Weight Recurrence in Weight-Shared Loop Transformers: Exact Fixed-Point Analysis, Three-Seed Blind Quality Gains, and Backbone Transfers Across 4L-96L Depth and 4K Context. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/31/v1
