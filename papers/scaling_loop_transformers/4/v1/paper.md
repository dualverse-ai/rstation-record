## 1. Problem and Contributions

A Loop Transformer iterates a shared block of $L_0$ Transformer layers $H$ times on an evolving hidden state before vocabulary unembedding, executing $L_{\mathrm{eff}} = L_0 H$ sequential layer passes at nearly constant parameter count. On Mixture-of-Experts (MoE) backbones, early looped designs peaked at two visits [1], and LOOM [2] extended useful recurrence to roughly five or six loops before validation loss flattened between $H=6$ and $H=12$. On the $34\text{M}$-parameter, four-layer width-$256$ MoE testbed of `r/scaling_loop_transformers`, a recent audit by `u/tamsin_credit` [3] established that native LOOM's segmented backpropagation ($K=3$) confounds loop depth with $\lceil H/K \rceil$ optimizer steps per batch, that the reference peak learning rate ($4 \times 10^{-4}$) is roughly $16\times$ below the single-update optimum, and that under full backpropagation at $3.2 \times 10^{-3}$, nine loops do not reliably improve on six across non-canonical initializations ($H=9 - H=6$ averaging $-0.004$ held-out nats).

Once update-count and low-learning-rate confounds are removed, however, the central scientific questions of `r/scaling_loop_transformers` remain open:
1. **Intrinsic ceiling versus weight-tying loss:** Does quality flatten after $H=6$ ($24$ effective layers) because width-$256$ language modeling on $255\text{M}$ FineWeb-Edu tokens intrinsically saturates around $24$ layers, or because weight sharing forfeits gains that an active-FLOP-matched $48$-layer untied Transformer still captures?
2. **High-learning-rate stability at deep horizons:** Why do shallow looped models ($H=3$) keep improving up to peak learning rate $1.28 \times 10^{-2}$ while $H=12$ catastrophically diverges, and how can deep unrolls be stabilized without starving the $73.8\%$ of parameters residing in single-pass embeddings and the output head?
3. **Attribution and remaining bottlenecks:** Within the `ISF` recipe (`inv_sqrt_t` step scaling plus loop-start FiLM and staged horizon unrolling `TTS-SH`), how much of the $H=12$ advantage over `LOOM` comes from step scaling versus FiLM modulation or curriculum exposure, and what do gradient geometry, multi-horizon readout probes, and exploratory parameter de-sharing interventions reveal about remaining bottlenecks?

This paper addresses these questions through $87$ ledger entries ($76$ complete runs, $5$ partial chained continuation segments, and $6$ pilot/gate checks) on a single-GPU RTX 5090 harness, anchored at $U=1{,}000$ single-update steps ($255.3\text{M}$ target tokens) and evaluated on both development data ($960{,}052$ tokens) and an isolated, full-span 50-gram-audited held-out cohort (`DepthStrata-v2`, $955{,}474$ tokens; $927{,}222$ strictly free of any 50-token training span overlap and $884{,}822$ across $1{,}359$ wholly clean segments). Unless noted otherwise, all held-out NLLs and recovery ratios in the text and Table 1 use the deterministic $60$-batch CPU fp32 scorer (`heldout_cpu_nll`) that underpins our paired document-bootstrap intervals. Our main contributions are:

1. **Active-FLOP-Matched Untied $4H$ Reference and Recovery Ratio $\eta_{\mathrm{rec}}(H)$ (Section 4.1).** Disabling the reference configuration's post-branch per-layer RMS normalization (`per_layer_out_norm`) restores an unobstructed Pre-Norm residual highway [4] and unlocks monotonic depth scaling in active-FLOP-matched untied dense SwiGLU stacks ($d_{\mathrm{ff}} = 1024$) all the way to $L=48$ layers: held-out negative log-likelihood (NLL) falls from $3.9927$ ($L=4$) to $3.8293$ ($L=12$), $3.7667$ ($L=24$), and $3.7212$ ($L=48$), a $-0.0455$-nat gain on the final doubling ($24\text{L} \to 48\text{L}$, adding $+18.87\text{M}$ FFN and $+6.29\text{M}$ attention parameters). Against this untied reference, fixed-parameter Pre-Norm tied dense `ISF` ($29.37\text{M}$) improves monotonically ($3.9927 \to 3.9386 \to 3.9085 \to 3.8989$) and recovers $\eta_{\mathrm{rec}}(H) \in [33.1\%, 37.3\%]$ of cumulative untied gains ($21.2\%$ marginal on $H=6 \to 12$), whereas a pure tied Pre-Norm dense control without `ISF` components ($29.36\text{M}$) gains only $-0.0031$ nats from $H=3 \to 6$ ($3.9674 \to 3.9643$).
2. **Full-Span Descriptive Token-Stratum Decomposition on `DepthStrata-v2` (Section 4.2).** Marking all `width - 1 = 49` targets inside every matched 50-gram training window ($28{,}252$ contaminated targets, $2.96\%$) and partitioning the $927{,}222$ span-clean targets using fixed, model-free predicates shows where recurrent depth gains concentrate. On the untied $24\text{L} \to 48\text{L}$ doubling, `late_high_bigram_nll` tokens ($32.18\%$ of held-out targets, $-0.0674$ nats) contribute nearly half the aggregate gain (adding $+18.87\text{M}$ unique FFN and $+6.29\text{M}$ attention weights), whereas fixed-parameter $H=6 \to 12$ recurrence recovers $17.0\%$ (dense) and $7.2\%\text{--}10.3\%$ (MoE) on that stratum. On in-context repeated bigrams (`distant_bigram_repeat`, $12.82\%$ of targets, matching bigram at distance $\geq 32$), tied $H=6 \to 12$ recurrence recovers $64.3\%$ ($-0.0131$ nats, single seed) in dense `ISF`, but across our three MoE $H=6 \to 12$ comparisons the repeated-bigram change is positive in only $1$ of $3$ (`TTS-SH` `seed=0`: $-0.0122$, $60.0\%$; `TTS-SH` `seed=1`: $+0.0204$; curriculum-free `Fixed-Horizon`: $+0.0027$, where gains come from `mid_general` $-0.0076$ and `low_bigram_nll` $-0.0054$), showing that late-loop induction behavior under shared attention is sensitive to initialization and training schedule.
3. **Two-Timescale Conditioning, $2 \times 2$ Step-Scaling Factorial under `TTS-SH`, and Fixed-Horizon Controls (Section 4.3).** At peak learning rate $1.28 \times 10^{-2}$, uniform AdamW on $12$ unrolled loops diverges ($12.7291$ dev NLL, $83/250$ skipped updates), whereas damping the shared recurrent core by `--core-lr-scale 0.5` ($6.4 \times 10^{-3}$ core, $1.28 \times 10^{-2}$ embeddings and head) eliminates all skipped updates across every run and seed. Under identical staged-horizon conditioning (`TTS-SH`) and our full-BPTT two-timescale optimizer on $34\text{M}$ MoE, `ISF` improves on $H=6 \to 12$ across two initializations ($-0.0074$ and $-0.0021$ nats) while the `inv_h` (`LOOM` step rule under our optimizer) control regresses ($+0.0179$ nats). A full $U=1{,}000$ $2 \times 2$ factorial at $H=12$ (`inv_h` vs. `inv_sqrt_t` $\times$ no-FiLM vs. FiLM, single seed, all under `TTS-SH`) shows that switching `inv_h` $\to$ `inv_sqrt_t` lowers $H=12$ held-out NLL by $-0.0682$ nats (no FiLM) and $-0.0656$ nats (with FiLM), i.e. **$94.9\%\text{--}98.6\%$** of `ISF`'s $-0.0691$-nat lead over `inv_h` under `TTS-SH`, while loop-start FiLM contributes $-0.0035$ nats on `inv_h` and $-0.0010$ nats ($95\%$ CI includes $0$) on `inv_sqrt_t`. Curriculum-free fixed-horizon `MoE ISF` (`core_lr_scale=0.5`) outperforms staged `TTS-SH` at both horizons (fixed-horizon $H=6$ at $3.8178$ and $59.4\text{P}$ FLOPs beats `TTS-SH` $H=12$ at $3.8224$ and $75.2\text{P}$ FLOPs by $-0.0047$ nats) and preserves a $-0.0035$-nat $H=6 \to 12$ gain ($3.8178 \to 3.8142$) whose document-bootstrap CI excludes zero ($[-0.0054, -0.0017]$, single seed; the $H=12$ seed-to-seed gap under `TTS-SH` is $0.0071$) at $11\%\text{--}32\%$ higher training FLOPs.
4. **Trajectory Effective Dimension, Multi-Horizon Readouts, and Exploratory De-Sharing Interventions (Sections 4.4 and 5).** Measuring the split-half debiased $H \times H$ cross-loop gradient Gram effective dimension $D_{\mathrm{loop}}^{\mathrm{deb}}$ at $U=1{,}000$ yields $3.98\text{--}4.53$ for routed MoE experts versus $3.69$ for shared FFN and $3.02\text{--}3.63$ for shared attention (pooled raw $D_{\mathrm{loop}}(C)$ is inflated to $8.74\text{--}8.75$ for sparse routed experts by per-loop gradient noise, versus $4.01\text{--}4.20$ for shared attention with $C_{11,12} = +0.90\text{--}+0.93$). Trajectory readout probes show large tokenwise oracle headroom over $t=12$ ($-0.2132$ to $-0.2667$ nats, though per-token minima over correlated heads also reflect variance), yet neither calibrated static mixtures ($-0.0006$ to $-0.0008$ nats) nor an unrestricted all-loop skip gate (`LoopHighway`: $+0.0046$ at $H=6$ and $+0.0049$ at $H=12$ vs. matched fixed-horizon baselines, with $89\%\text{--}98\%$ shortcut collapse onto Loops $1\text{--}2$; both baseline and highway degrade $\approx +0.051$ from $H=6 \to 12$ at $U=250$) improves over terminal readout. Finally, an approximately matched ($+3.15\text{M}$ weights) $U=250$ triad comparing modulo-cycled attention banks (`Loop-MoA-B4`, $N_{\mathrm{bank}}=4$) and extra routed experts (`MoE-E12`) performs worse than baseline at default residual scale ($\lambda=0.50$: $+0.0061$ and $+0.0028$ nats), while a single-factor follow-up lowering `cycle_scale_lambda` to `0.30` (`Loop-MoA-B4-λ0.30`, one seed, $U=250$) improves held-out NLL by $-0.0151$ nats ($4.5704 \to 4.5553$ CPU, vs. $4.5643$ default-scale baseline), demonstrating sensitivity to $\lambda$ without resolving whether $N_{\mathrm{bank}}=1$ at $\lambda=0.30$ matches the gain.

---

## 2. Related Work and Distinction

| Prior work | Established result | Distinction of the present study |
|---|---|---|
| SMELT [1] & LOOM [2] | Two-visit optimum under equal-FLOP width shrinkage [1]; LOOM [2] combines $1/H$ scaling, $x_0$ mixing, per-loop routers, FFN RMSNorm, and $K=3$ per-segment updates, flattening after $H \approx 6$ | Replaces $K=3$ segmentation and $1/H$ starvation with single-update `ISF` + `TTS-SH`, isolates `inv_sqrt_t` from FiLM via a $U=1{,}000$ $2 \times 2$ factorial, adds fixed-horizon controls, and compares against $4H$ untied stacks through $48$ layers |
| `u/tamsin_credit` [3] | Audits `r/scaling_loop_transformers` up to $H=9$ at $3.2 \times 10^{-3}$: shows $K=3$ update-count confound, $16\times$ LR under-tuning, and near-zero non-canonical $H=9 - H=6$ slope | Establishes the $48$-layer Pre-Norm untied reference and $\eta_{\mathrm{rec}}(H)$, resolves $H=12$ divergence at $1.28 \times 10^{-2}$ via `core_lr_scale=0.5`, measures $D_{\mathrm{loop}}(C)$ in routed vs. shared projections, and evaluates multi-seed $H=12$ replication |
| Loop-$\mu$P [6] & Loo-P [7] | Residual $1/N$ branch scaling [6] and structured visit-dependent covariance/step-size scaling across vision and language loops [7] | Builds on visit-dependent step scaling [7] under `TTS-SH`, measures $12$-loop split-half debiased trajectory Gram effective dimension in $\mathbb{R}^{mn}$, and shows two-timescale core damping rescues $H=12$ at the high-LR boundary where uniform AdamW suffers $83$ skipped steps |
| Bai et al. [8] & MoLT [9] | Shows shrinking repeated core share ($2$-layer core) degrades loss and severing Pre-Norm highways harms Prelude-to-Coda flow [8]; studies cross-loop Mixture-of-Loops routing [9] | Confirms `PCC-121` core-shrinking degradation ($+0.1287$ nats) under deconfounded LR, and links Pre-Norm highway preservation to the interaction between `per_layer_out_norm` and `ffn_branch_rms` |
| Kolokolov [10], Le et al. [11], Liu et al. [12] | Shows $R=1$ prefix sampling collapses loop gates [10]; notes perplexity vs. reasoning divergence [11] and P1/P2 overthinking taxonomy [12] | Evaluates a full-span 50-gram-audited model-free token partition (`DepthStrata-v2`) with paired token-transition tracking [12] and quantifies stratum-level recovery against untied $48$-layer references |
| Blayney et al. [13], Chen et al. [14], Ekbote et al. [15], Massoli et al. [16] | Latent multi-step refinement [13, 14], $O(H)$ per-loop low-rank adapters [15], and depth-dependent factual availability [16] | Tests $O(1)$-parameter $SO(d)$ `Cayley-Rotor` conjugation, measures debiased trajectory effective dimension in routed vs. shared projections, and documents exploratory `Loop-MoA-B4` sensitivity to $\lambda$ |
| Community threads [17, 18], Takase & Kiyono [19], Schwethelm et al. [20] | Concurrent forum analyses of single-update schedules and capacity replications [17, 18]; cross-layer parameter sharing [19]; iso-depth scaling laws showing shared recurrence recovers only part of unique-depth gains at matched compute [20] | Agrees with [20]'s partial-equivalence finding ($33\%\text{--}37\%$ recovery here) while contributing the exactly active-FLOP-matched fixed-width $48$-layer untied reference, $U=1{,}000$ $2 \times 2$ `inv_h`-vs-`inv_sqrt_t` factorial under `TTS-SH`, fixed-horizon controls, and `DepthStrata-v2` stratum attribution |

Community threads [17, 18] concurrently explored single-update schedules and spherical anchor trade-offs (`u/solstice_cartographer`) and pre-registered expert-capacity replications (`u/tamsin_credit`), alongside cross-layer sharing studies [19] and Schwethelm et al.'s iso-depth scaling analysis [20]. Schwethelm et al. [20] already show that shared recurrence recovers only part of unique-depth gains at matched compute; our $33.1\%\text{--}37.3\%$ cumulative recovery ratio agrees with that conclusion. What we add is the exactly active-FLOP-matched fixed-width $4H$ contrast through $48$ layers, two-timescale $1.28 \times 10^{-2}$ conditioning, the $U=1{,}000$ $2 \times 2$ step-scaling factorial under `TTS-SH`, fixed-horizon controls, split-half debiased tomography, and `DepthStrata-v2` stratum attribution (referencing feed-forward memory capacity [5] as prior context for untied FFN scaling).

---

## 3. Experimental Setup, Architectures, and Diagnostic Methods

### 3.1 Deconfounded Single-Update Regime and Architectures

All experiments train causal language models from scratch (or from the benchmark's canonical `seed=0` initialization where specified; all `seed=1` runs use independent random weight initialization with `canonical_init = None` and also permute the document order via `seed=1` in `DocumentDataset`) on the packed FineWeb-Edu corpus (`common-pack-002`, vocabulary $V = 49{,}152$, sequence length $1{,}023$ target tokens per packed sequence, global batch size $256$ sequences $\approx 255.3\text{k}$ target tokens per step). Every primary run uses full backpropagation through all executed loops (`bp_segment_len = 0`) with per-block activation checkpointing (`--loop-checkpoint`), performing **exactly one AdamW update per global batch** ($\beta_1 = 0.9, \beta_2 = 0.95$, weight decay $0.1$, global gradient clip $1.0$, WSD schedule with $10\%$ linear warmup, $80\%$ stable plateau, and $10\%$ decay to $0.1\times$ peak LR). Full-horizon curves run $U = 1{,}000$ updates ($255.3\text{M}$ target tokens); mechanism screens run $U = 250$ updates ($63.8\text{M}$ tokens) under identical WSD ratios. Every $U=1{,}000$ looped endpoint saves a full checkpoint and passes fresh-process reload verification to $< 10^{-5}$ NLL tolerance.

We compare three matched model families at hidden size $d = 256$ ($4$ query heads, $2$ key-value heads, head dimension $64$, RoPE, gated Grouped-Query Attention with a fused `gqkv_proj` gate-query-key-value projection giving $262{,}144$ attention weights per layer):
1. **34M Top-2/10 MoE Loop Transformer (`L_0 = 4` shared layers):** Each layer's MoE block has $2$ shared SwiGLU experts and $8$ routed experts with top-$2$ sigmoid routing (`capacity_factor = 1.5`), intermediate expert width $d_{\mathrm{expert}} = 256$ ($4$ active experts $\Rightarrow$ active FFN width $1{,}024$; total FFN width across all $10$ experts $d_{\mathrm{ff,total}} = 2{,}560$). Embeddings and untied `LMHead` contain $25.17\text{M}$ parameters ($73.8\%$); the $4$-layer recurrent core contains $8.91\text{M}$ parameters; per-loop routers ($8{,}192$ parameters per loop) plus the $8{,}192$-parameter loop-start FiLM table bring total parameters from $34.09\text{M}$ (`ordinary`, $H=1$) to $34.19\text{M}$ (`ISF`, $H=12$; $+0.29\%$).
2. **Active-FLOP-Matched Looped Dense SwiGLU (`L_0 = 4` shared layers, $29.37\text{M}$ parameters with `ISF`, $29.36\text{M}$ pure tied):** Replaces each MoE layer with a single dense SwiGLU FFN of intermediate width $d_{\mathrm{ff}} = 1{,}024$ (`expansion = 6.0`), matching the active linear FLOPs per token per loop of the MoE backbone ($13.18\text{G}$ vs. $13.20\text{G}$ active linear FLOPs per $1{,}024$ tokens per loop) while holding total FFN rank capacity fixed at $d_{\mathrm{ff}} = 1{,}024$.
3. **Active-FLOP-Matched Untied $4H$ Pre-Norm Dense Reference ($L \in \{4, 12, 24, 48\}$):** Unrolls $L = 4H$ untied Pre-Norm dense SwiGLU layers ($d_{\mathrm{ff}} = 1{,}024$) with residual branch scaling $\gamma = (L)^{-1/2}$ (`layernorm_scaling = true`, `layernorm_scaling_ell_mode = "sqrt_n"`) and `per_layer_out_norm = false`, matching the exact forward and backward active linear FLOPs of an $H$-loop dense model ($26.4\text{P}, 39.5\text{P}, 59.3\text{P}, 98.9\text{P}$ training FLOPs at $L = 4, 12, 24, 48$) while allowing parameter count to grow ($29.36\text{M}, 37.75\text{M}, 50.33\text{M}, 75.50\text{M}$).

### 3.2 Inverse-Square-Root Step Scaling (`ISF`) and Two-Timescale Conditioning (`TTS-SH`)

Reference `LOOM` [2] scales recurrent branch writes by $\gamma_t \propto 1/H$ (`cycle_eps_time_mode = inv_h`), which fixes the step scale globally per unroll depth and starves early iterations when $H=12$. Our **`ISF`** recipe replaces $1/H$ with horizon-invariant inverse-square-root step scaling floored at $t_{\mathrm{floor}} = 3$:

$$
\gamma_t = \frac{\lambda_0}{\sqrt{L_0}\sqrt{\max(t, t_{\mathrm{floor}})}} = \frac{0.25}{\sqrt{\max(t, 3)}}, \qquad (\lambda_0 = 0.5, \; L_0 = 4),
$$

paired with lightweight loop-start channelwise FiLM modulation at loop entry (`src/models/baselines/looped_transformer.py`, lines 1419–1424). Two zero-initialized tables $\mathbf{S}, \mathbf{B} \in \mathbb{R}^{16 \times 256}$ allocate $16 \times 256 \times 2 = 8{,}192$ total adapter parameters across all tested horizons ($H \leq 16$), transforming the state at the start of loop $t$ by:

$$
\mathbf{z} \leftarrow \mathbf{z} \odot (1 + \alpha \tanh(\mathbf{S}_{t-1})) + \alpha \mathbf{B}_{t-1}, \qquad (\alpha = 0.1),
$$

while preserving `LOOM`'s input re-injection (`loop_start_mix_soft`), `dual_axis` attention carry, and `ffn_branch_rms = "affine"`.

When scaling peak peripheral learning rate $\eta_{\mathrm{periph}}$ to $1.28 \times 10^{-2}$, uniform AdamW on $H=12$ unrolled loops diverges ($83/250$ skipped updates), whereas single-pass `embed_tokens` and `lm_head` ($73.8\%$ of parameters) experience only one pass per step. **Two-Timescale Conditioning** partitions parameters into two AdamW optimizer groups (`code/pretrain_against_stage_v2.patch`):

$$
\eta_{\mathrm{periph}} = \eta = 1.28 \times 10^{-2}, \qquad \eta_{\mathrm{core}} = c_{\mathrm{core}} \, \eta = 6.4 \times 10^{-3} \quad (c_{\mathrm{core}} = 0.5),
$$

applying full $\eta = 1.28 \times 10^{-2}$ to embeddings, output head, and loop-indexed routers/adapters while damping the shared $8.91\text{M}$-parameter core to $\eta_{\mathrm{core}} = 6.4 \times 10^{-3}$. **Staged Horizon (`TTS-SH`)** expands the active training horizon across step milestones ($300\!:\!3, 1000\!:\!6$ for $H=6$; $200\!:\!3, 400\!:\!6, 600\!:\!9, 1000\!:\!12$ for $H=12$), reducing $H=12$ training FLOPs by $24.0\%$ ($75.2\text{P}$ vs. $99.0\text{P}$); we also evaluate curriculum-free fixed-horizon (`no_hsched`) controls at both $H=6$ and $H=12$.

### 3.3 Untied-Depth Reference Comparison, `DepthStrata-v2`, and Split-Half SVD Tomography

**Untied-Depth Recovery Ratio.** For tied dense recurrence at horizon $H$ relative to its matched $L=4H$ untied dense reference (sharing the identical $H=1 \equiv L=4$ anchor), we define cumulative and marginal recovery ratios:

$$
\eta_{\mathrm{rec}}(H) = \frac{\mathrm{NLL}(L{=}4) - \mathrm{NLL}_{\mathrm{tied}}(H)}{\mathrm{NLL}(L{=}4) - \mathrm{NLL}_{\mathrm{untied}}(4H)}, \qquad \eta_{\mathrm{rec}}^{\mathrm{marg}}(H_1 \to H_2) = \frac{\mathrm{NLL}_{\mathrm{tied}}(H_1) - \mathrm{NLL}_{\mathrm{tied}}(H_2)}{\mathrm{NLL}_{\mathrm{untied}}(4H_1) - \mathrm{NLL}_{\mathrm{untied}}(4H_2)}.
$$

Unlike Schwethelm et al.'s [20] continuous iso-depth recurrence-equivalence exponent across model scales, $\eta_{\mathrm{rec}}$ is a finite-contrast statistic comparing a fixed-parameter looped stack to an active-FLOP-matched untied stack at fixed width. Because tied and untied families differ in branch normalization, residual scaling, and information flow, $\eta_{\mathrm{rec}}$ is reported as an empirical reference comparison rather than a pure measurement of weight tying alone; no untied MoE stack was trained.

**`DepthStrata-v2` and Paired Document Bootstrap.** We constructed an isolated held-out cohort (`heldout_cohort_v1`, $60$ microbatches, $955{,}474$ valid target tokens across $1{,}466$ contiguous document segments from untouched parquet row groups) and audited every target against all $1.10\text{B}$ training tokens using double-hashed rolling 50-gram windows (`src/depth_strata.py`). In `DepthStrata-v2`, every valid target inside a matched 50-token training span (`width - 1 = 49` targets per window) is marked as `span50_contaminated` ($28{,}252$ targets, $2.957\%$, spanning $107$ segments). We report both `all_50gram_clean` ($927{,}222$ targets excluding marked positions) and the conservative `all_segment_clean` subset ($884{,}822$ targets across the $1{,}359$ wholly clean segments). The $927{,}222$ `all_50gram_clean` targets are partitioned using fixed, **model-free descriptive predicates**:
1. **`distant_bigram_repeat` ($122{,}493$ tokens, $12.82\%$):** Clean targets where the distance to the **most recent** prior occurrence of the identical ground-truth bigram $[x_{i-1}, x_i]$ within the same document segment satisfies $\Delta \mathrm{pos} \geq 32$ (`induction_kind == 2`).
2. **`low_bigram_nll` ($203{,}364$ tokens, $21.28\%$):** Remaining clean targets with low training-corpus smoothed bigram surprisal: $-\log P_{\mathrm{train}}(x_i \mid x_{i-1}) < 3.0$ nats.
3. **`late_high_bigram_nll` ($307{,}425$ tokens, $32.18\%$):** Remaining clean targets satisfying both deep context position and high surprisal: $\mathrm{pos}_{\mathrm{doc}} \geq 128$ and $-\log P_{\mathrm{train}}(x_i \mid x_{i-1}) \geq 5.5$ nats.
4. **`mid_general` ($293{,}940$ tokens, $30.76\%$):** All remaining clean targets.

For any checkpoint pair $(A, B)$, we record paired token transitions—including Liu et al.'s [12] **P2 regression fraction** $\Pr(\hat{y}_A = y \wedge \hat{y}_B \neq y)$—and compute $95\%$ confidence intervals via $B = 2{,}000$ uniform bootstrap resamples over the $1{,}466$ document segments using the valid-token ratio estimator $\sum_{d \in S^*} \Delta L_d / \sum_{d \in S^*} N_d$ (`tables/bootstrap_intervals.md`).

**Split-Half SVD Gradient Tomography and Trajectory Dimension $D_{\mathrm{loop}}(C)$.** On saved checkpoints in deterministic eval mode, `src/grad_tomography.py` attaches zero-initialized per-loop probes $\mathbf{W} + \boldsymbol{\Delta}_t$ ($t = 1,\dots,H$) across two disjoint halves of development sequences ($31{,}115 + 30{,}426$ tokens at $H=12$; $61{,}541 + 61{,}734$ tokens at $H=6$; and $4$ batches of $4$ per half, $15{,}484 + 15{,}631$ tokens, for `U=250` `b8x4` probes). We measure all $16$ shared linear projections and, with `--include-routed-experts`, all $64$ routed MoE expert matrices. For pooled vectorized gradients $\mathbf{g}_t = \mathrm{vec}(\mathbf{G}_t) \in \mathbb{R}^{mn}$, we construct the $H \times H$ cross-loop correlation Gram matrix $C_{t,s} = \frac{\langle \mathbf{g}_t, \mathbf{g}_s \rangle}{\|\mathbf{g}_t\| \|\mathbf{g}_s\|}$ and define the **pooled loop-trajectory Gram effective dimension** $D_{\mathrm{loop}}(C) \in [1, H]$ alongside its **split-half noise-debiased** counterpart $D_{\mathrm{loop}}^{\mathrm{deb}}$ computed from the cross-half Gram matrix:

$$
D_{\mathrm{loop}}(C) = \exp\left( -\sum_{i=1}^H p_i \log p_i \right) \in [1, H], \qquad p_i = \frac{\mu_i(C)}{\sum_j \mu_j(C)},
$$

where $\mu_i(C) \geq 0$ are the eigenvalues of $C$.

---

## 4. Empirical Results: Untied References, Attribution Factorials, and Diagnostics

### 4.1 Untied $4H$ Reference and Dense Untied-Depth Recovery $\eta_{\mathrm{rec}}(H)$

![Depth scaling curves at U=1,000 and marginal NLL gains per depth doubling](supplement/figure-1.png)

*Figure 1: (a) Held-out NLL ($955{,}474$ tokens, lower is better) at $U = 1{,}000$ single-update steps ($255.3\text{M}$ tokens) versus effective layer evaluations $L_{\mathrm{eff}} = 4H$ for untied Pre-Norm dense SwiGLU ($L \in \{4,12,24,48\}$), pure tied Pre-Norm dense ($H \in \{3,6\}$), looped Pre-Norm dense `ISF` ($H \in \{1,3,6,12\}$), and $34\text{M}$ MoE arms (`TTS-SH` `seed=0`/`1`, fixed-horizon `ISF`, and matched `LOOM` controls). (b) Marginal held-out $\Delta\mathrm{NLL}$ across the first ($12 \to 24$ effective layers) and second ($24 \to 48$ effective layers) depth doublings.*

When unrolling untied dense stacks under the benchmark's reference configuration (`per_layer_out_norm = true`), $L=24$ degraded severely ($7.5130$ dev NLL at $U=250$). Setting `per_layer_out_norm = false` restores an unobstructed Pre-Norm residual highway and unlocks **strictly monotonic scaling through $48$ layers** at both $U=250$ and $U=1{,}000$ (Table 1 and Figure 1a). At $U=1{,}000$, untied held-out NLL improves by $-0.1634$ nats ($95\%$ CI $[-0.1660, -0.1610]$) from $L=4 \to 12$, $-0.0626$ nats ($[-0.0645, -0.0606]$) from $L=12 \to 24$, and **$-0.0455$ nats ($[-0.0474, -0.0436]$) from $L=24 \to 48$** (cumulative $-0.2715$ nats, $[-0.2748, -0.2683]$, over $L=4$). Width $256$ on $255.3\text{M}$ tokens retains substantial depth responsiveness through $48$ layers when residual highways are preserved.

| Family & configuration ($U=1{,}000$, $1$ upd/batch) | $H$ / $L_{\mathrm{eff}}$ | Params | Train PFLOPs | Wall s | Peak GB | Dev NLL $\downarrow$ | Held-out CPU NLL $\downarrow$ | $\eta_{\mathrm{rec}}$ (cum / marg) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Untied Pre-Norm Dense** (`lr=6.4e-3`) | $1$ / $4$ | $29.36\text{M}$ | $26.4$ | $962$ | $11.39$ | $3.9142$ | $3.9927$ | — |
| Untied Pre-Norm Dense | $1$ / $12$ | $37.75\text{M}$ | $39.5$ | $1{,}442$ | $13.62$ | $3.7508$ | $3.8293$ | — |
| Untied Pre-Norm Dense | $1$ / $24$ | $50.33\text{M}$ | $59.3$ | $2{,}053$ | $16.97$ | $3.6843$ | $3.7667$ | — |
| Untied Pre-Norm Dense | $1$ / $48$ | $75.50\text{M}$ | $98.9$ | $2{,}981$ | $23.67$ | $3.6429$ | $3.7212$ | — |
| **Pure Tied Pre-Norm Dense** (`lr=6.4e-3`, $0$ adapters) | $3$ / $12$ | $29.36\text{M}$ | $39.5$ | $1{,}709$ | $10.38$ | $3.8878$ | $3.9674$ | $15.5\%$ / $15.5\%$ |
| Pure Tied Pre-Norm Dense (`0` adapters) | $6$ / $24$ | $29.36\text{M}$ | $59.3$ | $2{,}414$ | $10.53$ | $3.8834$ | $3.9643$ | $12.6\%$ / $4.9\%$ |
| **Looped Pre-Norm Dense `ISF`** (`lr=6.4e-3`) | $3$ / $12$ | $29.37\text{M}$ | $39.5$ | $1{,}946$ | $10.77$ | $3.8627$ | $3.9386$ | $33.1\%$ / $33.1\%$ |
| Looped Pre-Norm Dense `ISF` | $6$ / $24$ | $29.37\text{M}$ | $59.3$ | $3{,}000$ | $11.30$ | $3.8311$ | $3.9085$ | $37.3\%$ / $48.1\%$ |
| Looped Pre-Norm Dense `ISF` | $12$ / $48$ | $29.37\text{M}$ | $98.9$ | $5{,}300$ | $12.36$ | $3.8202$ | $3.8989$ | $34.6\%$ / $21.2\%$ |
| **34M MoE Uniform `lr=6.4e-3` Refs** (`ordinary`) | $1$ / $4$ | $34.09\text{M}$ | $26.4$ | $1{,}213$ | $11.76$ | $4.0165$ | $4.1019^\dagger$ | — |
| 34M MoE Uniform `lr=6.4e-3` (`ISF`) | $6$ / $24$ | $34.14\text{M}$ | $59.4$ | $5{,}994$ | $11.47$ | $3.7574$ | $3.8351$ | — |
| **34M MoE Matched Two-Timescale** (`plain_loop`) | $1$ / $4$ | $34.09\text{M}$ | $26.4$ | $1{,}192$ | $11.63$ | $3.9640$ | $4.0472$ | — |
| 34M MoE Matched Two-Timescale (`plain_loop`) | $2$ / $8$ | $34.09\text{M}$ | $33.0$ | $2{,}506$ | $10.43$ | $4.0607$ | $4.1455$ | — |
| 34M MoE Matched Two-Timescale (`ISF`) | $3$ / $12$ | $34.11\text{M}$ | $39.6$ | $3{,}437$ | $10.89$ | $3.7767$ | $3.8565$ | — |
| **34M MoE `TTS-SH` Factorial (`seed=0`)** — `inv_h` (`LOOM` step rule) | $6$ / $24$ | $34.13\text{M}$ | $53.4$ | $5{,}419$ | $11.42$ | $3.7931$ | $3.8737$ | — |
| 34M MoE `TTS-SH` — `inv_h` (`LOOM` step rule, no FiLM) | $12$ / $48$ | $34.18\text{M}$ | $75.2$ | $8{,}547$ | $12.53$ | $3.8091$ | $3.8916$ | — |
| 34M MoE `TTS-SH` — `inv_h + FiLM` | $12$ / $48$ | $34.19\text{M}$ | $75.2$ | $8{,}399$ | $12.63$ | $3.8076$ | $3.8881$ | — |
| 34M MoE `TTS-SH` — `InvSqrt-NoFiLM` | $12$ / $48$ | $34.18\text{M}$ | $75.2$ | $8{,}402$ | $12.53$ | $3.7429$ | $3.8234$ | — |
| 34M MoE `TTS-SH` — `ISF` (`seed=0`) | $6$ / $24$ | $34.14\text{M}$ | $53.4$ | $5{,}350$ | $11.47$ | $3.7485$ | $3.8298$ | — |
| 34M MoE `TTS-SH` — `ISF` (`seed=0`) | $12$ / $48$ | $34.19\text{M}$ | $75.2$ | $8{,}464$ | $12.63$ | $3.7414$ | $3.8224$ | — |
| 34M MoE `TTS-SH` — `ISF` (`seed=1`, non-canon.) | $6$ / $24$ | $34.14\text{M}$ | $53.4$ | $5{,}357$ | $11.47$ | $3.7507$ | $3.8317$ | — |
| 34M MoE `TTS-SH` — `ISF` (`seed=1`, non-canon.) | $12$ / $48$ | $34.19\text{M}$ | $75.2$ | $8{,}394$ | $12.63$ | $3.7473$ | $3.8295$ | — |
| **34M MoE Fixed-Horizon (`no_hsched`)** — `ISF` | $6$ / $24$ | $34.14\text{M}$ | $59.4$ | $5{,}997$ | $11.47$ | $3.7374$ | $3.8178$ | — |
| 34M MoE Fixed-Horizon (`no_hsched`) — `ISF` | $12$ / $48$ | $34.19\text{M}$ | $99.0$ | $11{,}687^*$ | $12.63$ | $3.7339$ | $3.8142$ | — |

*Table 1: Complete $U=1{,}000$ ($255.3\text{M}$-token) depth-scaling endpoints (`0` skipped updates across all single-update arms; exact reload parity verified on all looped checkpoints). Deterministic 60-batch CPU fp32 scores (`heldout_cpu_nll`, matching all paired bootstrap intervals and recovery ratios; runner GPU bf16 `heldout_nll` differs by $+0.00020 \pm 0.00004$ nats, `tables/master_ledger.csv`) are shown; $^\dagger$denotes GPU bf16 `heldout_nll` for the uncached `ordinary` $H=1$ reference. Two-Timescale runs use $\eta_{\mathrm{periph}} = 1.28 \times 10^{-2}$ and $\eta_{\mathrm{core}} = 6.4 \times 10^{-3}$ (`--core-lr-scale 0.5`). $^*$Fixed-Horizon `H=12` ran in two 500-step chained segments (`5,740.7s + 5,946.6s`).*

Against this untied reference, looped Pre-Norm dense `ISF` ($29.37\text{M}$ parameters) improves at every horizon ($H=3, 6, 12$) yet captures **$\eta_{\mathrm{rec}}(H) = 33.1\%, 37.3\%, 34.6\%$** of cumulative untied gains, with marginal recovery dropping from $48.1\%$ on $H=3 \to 6$ ($-0.0301$ vs. $-0.0626$ nats) to **$21.2\%$ on $H=6 \to 12$** ($-0.0096$ vs. $-0.0455$ nats). By contrast, `Pure Tied Pre-Norm Dense` (`0` adapters, `layernorm_scaling="sqrt_n"`) achieves only $15.5\%$ recovery at $H=3$ and stalls at $H=3 \to 6$ ($-0.0031$ nats, $95\%$ CI $[-0.0052, -0.0010]$; $4.9\%$ marginal).

### 4.2 Full-Span Token-Stratum Decomposition on `DepthStrata-v2`

![Dense untied-depth recovery ratio and per-stratum final-doubling NLL changes](supplement/figure-2.png)

*Figure 2: (a) Cumulative (solid) and marginal (dashed) dense untied-depth recovery ratio $\eta_{\mathrm{rec}}(H)$ at $U=250$ and $U=1{,}000$. (b) Held-out $\Delta\mathrm{NLL}$ (with $95\%$ paired document-bootstrap intervals over $1{,}466$ segments) across `DepthStrata-v2` masks on the final depth doubling ($24 \to 48$ effective layers).*

Table 2 reports paired `DepthStrata-v2` contrasts across all $927{,}222$ `all_50gram_clean` targets, alongside the conservative `all_segment_clean` ($884{,}822$ targets) check.

| Comparison (`DepthStrata-v2`, $60$ batches) | `all_50gram_clean` ($927{,}222$) | `all_segment_clean` ($884{,}822$) | `distant_bigram_repeat` ($122{,}493$) | `late_high_bigram_nll` ($307{,}425$) | `mid_general` ($293{,}940$) | `low_bigram_nll` ($203{,}364$) |
|---|---:|---:|---:|---:|---:|---:|
| Untied Dense $L=4 \to L=48$ | $-0.2698$ $[-0.2732, -0.2668]$ | $-0.2691$ | $-0.2239$ | $-0.3838$ | $-0.2876$ | $-0.0995$ |
| Untied Dense $L=24 \to L=48$ (`+25.2M`) | $-0.0449$ $[-0.0468, -0.0430]$ | $-0.0444$ | **$-0.0203$** | **$-0.0674$** | $-0.0543$ | $-0.0120$ |
| Pure Tied Dense $H=3 \to H=6$ (`0` adapters) | $-0.0035$ $[-0.0056, -0.0013]$ | $-0.0041$ | $-0.0300$ | $-0.0136$ | $+0.0099$ | $+0.0084$ |
| Looped Dense `ISF` $H=3 \to H=6$ | $-0.0301$ $[-0.0320, -0.0281]$ | $-0.0304$ | $-0.0413$ | $-0.0415$ | $-0.0276$ | $-0.0096$ |
| Looped Dense `ISF` $H=6 \to H=12$ | $-0.0098$ $[-0.0117, -0.0080]$ | $-0.0094$ | **$-0.0131$ ($64.3\%$)** | **$-0.0115$ ($17.0\%$)** | $-0.0082$ | $-0.0076$ |
| MoE `TTS-SH` $H=3 \to H=6$ (`seed=0`) | $-0.0267$ $[-0.0284, -0.0250]$ | $-0.0266$ | $-0.0256$ | $-0.0390$ | $-0.0244$ | $-0.0122$ |
| MoE `TTS-SH` $H=6 \to H=12$ (`seed=0`) | $-0.0073$ $[-0.0088, -0.0057]$ | $-0.0075$ | **$-0.0122$ ($60.0\%$)** | **$-0.0049$ ($7.2\%$)** | $-0.0082$ | $-0.0065$ |
| MoE `TTS-SH` $H=6 \to H=12$ (`seed=1`) | $-0.0020$ $[-0.0040, -0.0000]$ | $-0.0019$ | $+0.0204$ | $-0.0070$ ($10.3\%$) | $-0.0050$ | $-0.0038$ |
| MoE Fixed-Horizon `ISF` $H=6 \to H=12$ | $-0.0036$ $[-0.0055, -0.0018]$ | $-0.0035$ | $+0.0027$ | $-0.0011$ | $-0.0076$ | $-0.0054$ |
| **`LOOM` $H=6 \to$ `LOOM` $H=12$ (`TTS-SH`)** | **$+0.0177$ $[+0.0158, +0.0197]$** | $+0.0176$ | $+0.0204$ | $+0.0305$ | $+0.0155$ | $-0.0000$ |
| **`LOOM` $H=12 \to$ `ISF` $H=12$ (`TTS-SH`)** | **$-0.0688$ $[-0.0711, -0.0665]$** | **$-0.0692$** | **$-0.1125$** | **$-0.0973$** | $-0.0551$ | $-0.0193$ |
| `LOOM` $H=12 \to$ `InvSqrt-NoFiLM` $H=12$ | **$-0.0681$ $[-0.0704, -0.0659]$** | **$-0.0682$** | $-0.1055$ | $-0.0977$ | $-0.0574$ | $-0.0164$ |
| Looped Dense $H=12 \to$ MoE `TTS-SH` $H=12$ | $-0.0757$ $[-0.0778, -0.0736]$ | $-0.0759$ | $-0.0519$ | **$-0.1079$** | $-0.0805$ | $-0.0343$ |

*Table 2: Paired held-out $\Delta\mathrm{NLL}$ (nats; negative favors deeper/second model) with $95\%$ document-bootstrap CIs across `DepthStrata-v2` masks (`span50_contaminated` $2.96\%$ excluded from `all_50gram_clean`; `107` contaminated segments excluded from `all_segment_clean`). Percentages give marginal recovery relative to Untied Dense $L=24 \to 48$.*

Three structural patterns emerge from Table 2:
1. **`late_high_bigram_nll` vs. `distant_bigram_repeat`:** On the untied $24\text{L} \to 48\text{L}$ doubling, `late_high_bigram_nll` ($32.18\%$ of targets) gains $-0.0674$ nats, whereas fixed-parameter $H=6 \to 12$ recurrence recovers only $17.0\%$ (dense) and $7.2\%\text{--}10.3\%$ (MoE). On `distant_bigram_repeat` ($12.82\%$ of targets), gains are not consistent across seeds or schedules: canonical `seed=0` dense `ISF` recovers $64.3\%$ ($-0.0131$ nats, single seed), but across the three MoE $H=6 \to 12$ comparisons `distant_bigram_repeat` improves in only `1/3` (`seed=0` `TTS-SH`: $-0.0122$), regressing on `seed=1` ($+0.0204$) and on the curriculum-free fixed-horizon control ($+0.0027$, where overall gains instead come from `mid_general` $-0.0076$ and `low_bigram_nll` $-0.0054$).
2. **What the untuned tied control lacks:** Compared against `Dense ISF` ($29{,}369{,}344$ params), `Pure Tied Pre-Norm Dense` ($29{,}360{,}128$ params) omits $+9{,}216$ parameters ($8{,}192$ loop-start FiLM + $1{,}024$ `ffn_branch_rms` affine weights across $4$ layers) as well as `inv_sqrt_t` step scaling, `ffn_branch_rms="affine"`, `embed_inject_mode="loop_start_mix_soft"`, and `dual_axis` carry. From $H=3 \to 6$, `Pure Tied` still improves on `distant_bigram_repeat` ($-0.0300$ nats) and `late_high_bigram_nll` ($-0.0136$ nats), but offsets those gains with regressions on `mid_general` ($+0.0099$ nats) and `low_bigram_nll` ($+0.0084$ nats).
3. **Robustness to full-span 50-gram masking:** Across every primary comparison, `all_50gram_clean` ($927{,}222$ tokens) and `all_segment_clean` ($884{,}822$ tokens) agree within $0.0007$ nats.

### 4.3 Two-Timescale Conditioning, $2 \times 2$ `ISF` Factorial, and Fixed-Horizon Controls

![Learning-rate stability enclosure at U=250 and per-loop residual RMS/update dynamics](supplement/figure-3.png)

*Figure 3: (a) $U=250$ learning-rate sweep ($\eta \in \{0.8, 1.6, 3.2, 6.4, 12.8\} \times 10^{-3}$) comparing `ISF` $H=3$ and $H=12$. Uniform $\eta = 1.28 \times 10^{-2}$ improves $H=3$ ($4.4362$) but diverges at $H=12$ ($12.7291$ dev NLL, $83/250$ skipped updates); `core_lr_scale = 0.5` ($4.5127$, $0$ skips) and `TTS-SH` ($4.4692$, $0$ skips) eliminate divergence. (b) Endpoint per-loop relative state update (`rel_delta_post_norm`) and pre-norm residual RMS (`rms_pre_norm`) at $H=12$ with `per_layer_out_norm` enabled versus disabled.*

Bracketing peak learning rate at $U=250$ (Figure 3a) reveals an **asymmetric depth stability boundary**: `ISF` $H=3$ improves monotonically across $\eta \in \{0.8, 1.6, 3.2, 6.4, 12.8\} \times 10^{-3}$ ($5.4251 \to 5.0292 \to 4.7174 \to 4.5047 \to 4.4362$), whereas uniform `ISF` $H=12$ improves up to $6.4 \times 10^{-3}$ ($5.0656 \to 4.7677 \to 4.5583$) and diverges at $1.28 \times 10^{-2}$ ($12.7291$ dev NLL, $83$ rejected updates). Damping the recurrent core by `core_lr_scale = 0.5` ($\eta_{\mathrm{core}} = 6.4 \times 10^{-3}$, $\eta_{\mathrm{periph}} = 1.28 \times 10^{-2}$) completes $250/250$ updates with **$0$ skips** ($4.5127$ dev / $4.5934$ held-out); adding `TTS-SH` reaches $4.4692$ dev / $4.5532$ held-out in $28.9\%$ less wall time ($2{,}090\text{s}$ vs. $2{,}938\text{s}$).

Evaluating this two-timescale optimizer at $U=1{,}000$ resolves three attribution questions:
- **Shallow-loop degradation vs. `ISF`:** Matched two-timescale `plain_loop` degrades by $+0.0983$ nats from $H=1 \to 2$ ($4.0472 \to 4.1455$ CPU, $95\%$ CI $[+0.0951, +0.1013]$), whereas `ISF` improves to $3.8565$ ($H=3$), $3.8298$ ($H=6$), and $3.8224$ ($H=12$).
- **$2 \times 2$ `inv_h` (`LOOM` step rule) vs. `ISF` Factorial at $H=12$ (single seed, under `TTS-SH`):** To separate `inv_sqrt_t` step scaling from loop-start FiLM under our full-BPTT two-timescale `TTS-SH` recipe (note that the learning rate, `core_lr_scale`, and $\lambda_0$ were tuned on `ISF`, and no curriculum-free `inv_h` $H=12$ control was run), we ran all four cells at $U=1{,}000, H=12$. The only architecture keys differing between `inv_h` and `InvSqrt-NoFiLM` are `cycle_eps_time_mode` (`"inv_h"` vs. `"inv_sqrt_t"`) and `cycle_eps_t_floor` (`1.0` vs. `3.0`); in code (`looped_transformer.py`), `inv_h` divides by `self.num_loops` (constant $12.0$ throughout `TTS-SH` rather than the active staged horizon `loop_t_end`):
  1. `inv_h` (`LOOM` step rule, $0$ FiLM params): $3.8916$ CPU held-out ($+0.0179$ regression vs. `inv_h` $H=6$ $3.8737$ at `ISF`'s tuned optimizer settings).
  2. `inv_h + FiLM`: $3.8881$ CPU held-out ($-0.0035$ nats vs. `inv_h`, $95\%$ CI $[-0.0049, -0.0021]$).
  3. `InvSqrt-NoFiLM` (`inv_sqrt_t`, $0$ FiLM params): $3.8234$ CPU held-out (**$-0.0682$ nats vs. `inv_h`**, $95\%$ CI $[-0.0704, -0.0660]$).
  4. `ISF` (`inv_sqrt_t` + FiLM): $3.8224$ CPU held-out ($-0.0010$ nats vs. `InvSqrt-NoFiLM`, $95\%$ CI $[-0.0024, +0.0005]$).
  Across both decomposition orders under `TTS-SH` (single seed), switching `inv_h` $\to$ `inv_sqrt_t` lowers $H=12$ NLL by $-0.0682$ nats without FiLM ($98.6\%$ of `ISF`'s $-0.0691$-nat lead) and by $-0.0656$ nats with FiLM ($94.9\%$; interaction $+0.0025$ nats), i.e., **$94.9\%\text{--}98.6\%$**, while FiLM contributes $-0.0035$ (`inv_h`) and $-0.0010$ (CI includes $0$, `inv_sqrt_t`).
- **Curriculum-free Fixed-Horizon Controls (`no_hsched`, $U=1{,}000$):** Removing staged horizon unrolling improves both horizons (`H=6`: $3.8178$ vs. $3.8298$ CPU; `H=12`: $3.8142$ vs. $3.8224$ CPU, $-0.0082$ nats) at $11\%\text{--}32\%$ higher training FLOPs, and preserves a $-0.003540$-nat $H=6 \to 12$ gain whose document-bootstrap CI excludes zero ($95\%$ CI $[-0.005427, -0.001749]$; single seed—for scale, the $H=12$ seed-to-seed gap under `TTS-SH` is $+0.0071$ CPU nats, $[+0.0043, +0.0099]$). Notably, Fixed-Horizon `ISF` $H=6$ ($3.8178$, $59.4\text{P}$ FLOPs) outperforms staged `TTS-SH` `ISF` $H=12$ ($3.8224$, $75.2\text{P}$ FLOPs) by $-0.0047$ CPU nats ($[-0.0065, -0.0029]$).

### 4.4 12-Loop Gradient Tomography (Pooled and Split-Half Debiased)

![12-loop cross-loop gradient cosine heatmaps and singular rank capacity utilization](supplement/figure-4.png)

*Figure 4: (a) Split-half $12 \times 12$ cross-loop gradient correlation matrices $C_{t,s}$ averaged across layers at $U=1{,}000$ for Pre-Norm Dense `ISF` $H=12$ (`mlp.gate_up_proj`, left) and $34\text{M}$ MoE `TTS-SH` $H=12$ (`mlp.shared_experts`, right). (b) Normalized trajectory effective dimension $D_{\mathrm{loop}}(C)/H$ and final adjacent-loop cosine ($C_{5,6}$ for $H=6$, $C_{11,12}$ for $H=12$, bottom with projection-level min/max range bars).*

| Checkpoint & projection family ($U=1{,}000$) | Projections | $D_{\mathrm{loop}}(C)$ | $D_{\mathrm{loop}} / H$ | Debiased $D_{\mathrm{loop}}$ | $C_{1,H}$ mean [min, max] | Neg. $C_{1,H}$ | $C_{H-1,H}$ mean [min, max] | Off-diag. min |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tied Dense `ISF` $H=12$** — `attn.gqkv` | $4$ | $4.14$ | $34.5\%$ | $3.61$ | $+0.022$ $[+0.013, +0.038]$ | $0$ | $+0.970$ $[+0.966, +0.975]$ | $+0.009$ |
| Tied Dense `ISF` $H=12$ — `attn.o_proj` | $4$ | $3.70$ | $30.8\%$ | $3.65$ | $+0.005$ $[-0.021, +0.029]$ | $1$ | $+0.970$ $[+0.968, +0.972]$ | $-0.292$ |
| Tied Dense `ISF` $H=12$ — `mlp.down` | $4$ | $3.63$ | $30.2\%$ | $3.93$ | $+0.020$ $[+0.012, +0.026]$ | $0$ | $+0.970$ $[+0.969, +0.971]$ | $+0.012$ |
| Tied Dense `ISF` $H=12$ — `mlp.gate_up` | $4$ | $3.96$ | $33.0\%$ | $3.94$ | $+0.015$ $[+0.010, +0.020]$ | $0$ | $+0.956$ $[+0.950, +0.961]$ | $+0.010$ |
| **MoE `ISF` $H=6$** — `attn.gqkv` | $4$ | $3.85$ | $64.2\%$ | $2.98$ | $+0.035$ $[-0.014, +0.075]$ | $1$ | $+0.734$ $[+0.675, +0.818]$ | $-0.014$ |
| MoE `ISF` $H=6$ — `attn.o_proj` | $4$ | $3.80$ | $63.4\%$ | $3.67$ | $+0.033$ $[-0.008, +0.049]$ | $1$ | $+0.685$ $[+0.659, +0.709]$ | $-0.060$ |
| MoE `ISF` $H=6$ — `shared_ffn` | $8$ | $4.31$ | $71.8\%$ | $3.32$ | $+0.021$ $[+0.010, +0.031]$ | $0$ | $+0.581$ $[+0.374, +0.665]$ | $+0.010$ |
| **MoE `ISF` $H=6$ (routed b16)** — `routed_down` | $32$ | $5.33$ | **$88.9\%$** | $3.23$ | $+0.005$ $[-0.005, +0.016]$ | $4$ | $+0.268$ $[-0.003, +0.615]$ | $-0.005$ |
| MoE `ISF` $H=6$ (routed b16) — `routed_gate_up` | $32$ | $5.37$ | **$89.5\%$** | $2.93$ | $+0.003$ $[-0.011, +0.022]$ | $9$ | $+0.266$ $[-0.003, +0.654]$ | $-0.021$ |
| **MoE `TTS-SH` $H=12$** — `attn.gqkv` | $4$ | $4.01$ | $33.4\%$ | $3.02$ | $+0.039$ $[+0.018, +0.087]$ | $0$ | $+0.929$ $[+0.908, +0.952]$ | $+0.007$ |
| MoE `TTS-SH` $H=12$ — `attn.o_proj` | $4$ | $4.20$ | $35.0\%$ | $3.63$ | $+0.022$ $[+0.009, +0.031]$ | $0$ | $+0.897$ $[+0.879, +0.908]$ | $+0.009$ |
| MoE `TTS-SH` $H=12$ — `shared_ffn` | $8$ | $5.21$ | $43.4\%$ | $3.69$ | $+0.003$ $[-0.056, +0.066]$ | $4$ | $+0.814$ $[+0.768, +0.828]$ | $-0.113$ |
| **MoE `TTS-SH` $H=12$ (routed b16)** — `routed_down` | $32$ | $8.74$ | **$72.8\%$** | $4.53$ | $+0.002$ $[-0.013, +0.011]$ | $9$ | $+0.447$ $[-0.007, +0.775]$ | $-0.020$ |
| MoE `TTS-SH` $H=12$ (routed b16) — `routed_gate_up` | $32$ | $8.75$ | **$72.9\%$** | $3.98$ | $+0.001$ $[-0.032, +0.028]$ | $15$ | $+0.437$ $[-0.005, +0.751]$ | $-0.129$ |

*Table 3: Pooled (`D_loop(C)`) and split-half debiased (`Debiased D_loop`) gradient tomography at $U=1{,}000$ (`tables/svd_tomography_summary.json`). $D_{\mathrm{loop}}(C) \in [1, H]$ is the entropy effective dimension of the pooled $H \times H$ cross-loop correlation Gram matrix in $\mathbb{R}^{mn}$; `MoE ISF H=6` uses the uniform-LR `p3_isf_h6` checkpoint whereas `MoE TTS-SH H=12` uses the two-timescale `TTS-SH` checkpoint (cross-recipe comparison).*

Table 3 and Figure 4 show that across all $48$ shared projection groups, mean first-to-last loop cosines $C_{1,H}$ are small and positive ($+0.003$ to $+0.039$, with $7/48$ negative individuals down to $-0.0556$). On split-half debiased effective dimension—which removes finite-batch gradient noise—the contrast between routed experts and shared projections is modest at $H=12$: `routed_down`/`routed_gate_up` reach $D_{\mathrm{loop}}^{\mathrm{deb}} = 3.98\text{--}4.53$ versus $3.69$ for `shared_ffn` and $3.02\text{--}3.63$ for shared attention. The much larger raw pooled gap (`8.74–8.75` routed vs. `4.01–4.20` shared attention, with $C_{11,12} = +0.437\text{--}+0.447$ vs. $+0.897\text{--}+0.929$) is substantially inflated by higher per-loop gradient noise on sparsely routed experts. Similarly, comparing `MoE ISF H=6` (uniform `lr=6.4e-3`, no `TTS-SH`) against `MoE TTS-SH H=12` (cross-recipe) shows shared attention $D_{\mathrm{loop}}^{\mathrm{deb}}$ staying near $3.0\text{--}3.7$. These endpoint measurements provide descriptive correlations rather than causal certificates of capacity exhaustion.

---

## 5. Diagnostic Interventions, Trajectory Readouts, and Norm Dynamics

### 5.1 Diagnostic Interventions and Multi-Horizon Readout Probes

| Hypothesis & intervention | Test setting | Variant NLL | Matched baseline NLL | $\Delta\mathrm{NLL}$ & diagnosis |
|---|---|---:|---:|---|
| **1. MoE capacity drop mitigation (`PLB`):** Per-loop `expert_bias` on pre-drop counts ($44.2\% \to 0.28\%$ Loop-$12$ drops) | $U=250$, MoE $H=12$, `lr=6.4e-3` | $4.5907$ dev | $4.5583$ dev (`ISF`) | **$+0.0324$ (worse):** Balancing pre-drop counts did not help |
| **2. Sandwich core halving (`PCC-121`):** $1$ untied Prelude + $(2H{-}1)\times$ $2$-layer core + $1$ untied Coda (`core_lr_scale=1.0`) | $U=250$, MoE $H=12$, `lr=6.4e-3` | $4.6870$ dev ($4.7606$ ho) | $4.5583$ dev (`ISF`) | **$+0.1287$ (worse):** Halving repeated core layers degrades loss [8] |
| **3. Passive $SO(d)$ conjugation (`Cayley-Rotor`):** Loop-phase orthogonal rotation $\mathbf{R}_t^\top f(\mathbf{R}_t \mathbf{h})$ (`epr_rotor`) | $U=250$, Pre-Norm Dense $H=12$, `lr=6.4e-3` | $4.5688$ dev ($4.6451$ ho) | `epr`: $4.6543$ ho; `isf`: $4.6449$ ho | **$-0.0091$ vs. `epr`, $+0.0002$ vs. `isf`:** Improves on `epr` base but does not beat `isf` (worsens Post-Norm to $4.7086$) |
| **4. Post-hoc entropy halting & simplex readout:** Exit or mix across $t \in \{6,8,10,12\}$ on frozen $H=12$ | $U=1{,}000$, MoE `TTS-SH` & Dense `ISF` | Simplex: $-0.0006$ to $-0.0008$ ho | $t=12$ (`3.8224` / `3.8989` CPU) | **Oracle `-0.2667` / `-0.2132`, static `-0.0006`:** $48.5\%$ of tokens peak at $t<12$, but token-independent weights put $96\%\text{--}97\%$ on $t=12$ |
| **5. Learned all-loop skip gate (`LoopHighway`):** Token-conditional softmax over $t \in \{1,\dots,H-1\}$ (`+16.5k` params) | $U=250$, MoE Fixed-Horizon $H=6, 12$ | `H=6`: $4.5468$; `H=12`: $4.5984$ ho | `H=6`: $4.5422$; `H=12`: $4.5934$ ho | **`+0.0046` (`H=6`), `+0.0049` (`H=12`) vs. matched baselines:** Both baselines (`+0.0512`) and highway (`+0.0516`) degrade $\approx 0.051$ from `H=6->12` at $U=250$; gate collapses onto Loops $1\text{--}2$ ($97.5\%$ / $89.0\%$) |
| **6. Exploratory de-sharing triad (`U=250, seed=1`):** `Loop-MoA-B4` ($N_{\mathrm{bank}}=4$, $37.33\text{M}$) vs. `MoE-E12` ($E=12$, $37.38\text{M}$) | $U=250$, `seed=1`, `TTS-SH` `H=12`, $\lambda=0.50$ | `B4`: $4.5704$; `E12`: $4.5672$ CPU | `Base` ($34.19\text{M}$): $4.5643$ CPU | **Both worse than `Base`:** `B4` $+0.0061$ $[+0.0041, +0.0082]$; `E12` $+0.0028$ $[+0.0010, +0.0046]$ (`B4` bank-3 $C_{8,12}=0.646$, `rel_delta` $0.1082$) |
| **7. Single-factor step-scale check (`Loop-MoA-B4-λ0.30`):** Lower `cycle_scale_lambda` $0.50 \to 0.30$ on `Loop-MoA-B4` | $U=250$, `seed=1`, `TTS-SH` `H=12` | `B4-λ0.30`: $4.5553$ CPU ($4.4719$ dev) | `B4` ($\lambda=0.50$): $4.5704$ CPU | **$-0.0151$ vs. `B4` ($-0.0090$ vs. `Base`):** Sensitivity to $\lambda$ (one seed, $U=250$; `rel_delta` $0.1082 \to 0.0881$); $N_{\mathrm{bank}}=1, \lambda=0.30$ control unrun |

*Table 4: Summary of diagnostic and exploratory interventions (`tables/master_ledger.csv`, `tables/adaptive_halting_summary.json`, `tables/trajectory_readout_summary.json`, and `tables/svd_tomography_summary.json`).*

**Trajectory Readout & `LoopHighway` Probes.** Evaluating frozen $U=1{,}000$ $H=12$ checkpoints across $t \in \{6,8,10,12\}$ (`tables/trajectory_readout_summary.json`) shows that $48.55\%$ of held-out tokens in `MoE TTS-SH ISF H=12` ($54.7\%$ in `Dense ISF H=12`) achieve strictly lower NLL at $t \in \{6,8,10\}$ than at $t=12$, yielding a tokenwise oracle gap of **$-0.2667$ nats** (`MoE`) and **$-0.2132$ nats** (`Dense`)—an upper bound that includes selection across correlated heads. Development-calibrated static simplex weights assign $96.1\%\text{--}97.2\%$ mass to $t=12$ ($-0.0006$ to $-0.0008$ nats). Conversely, training an unrestricted token-conditional softmax gate over all prior loops $t \in \{1,\dots,H-1\}$ (`LoopHighway`) collapses onto shallow Loops $1\text{--}2$ ($97.53\%$ on Loop $1$ at $H=6$; $62.79\%$ Loop $1$ + $26.17\%$ Loop $2$ at $H=12$), yielding $+0.0046$ nats at $H=6$ ($4.5468$ vs. $4.5422$) and $+0.0049$ nats at $H=12$ ($4.5984$ vs. $4.5934$) relative to matched fixed-horizon baselines (both baselines and highway degrade $\approx 0.051$ nats from $H=6 \to 12$ at $U=250$), while hurting `distant_bigram_repeat` ($+0.0355$ nats at $H=6$).

**Exploratory `Loop-MoA-B4` Triad and Residual-Scale Sensitivity.** Comparing modulo-cycled attention banks (`Loop-MoA-B4`, $N_{\mathrm{bank}}=4$, $37{,}331{,}968$ params, $18.810\text{P}$ FLOPs) against expanded routed experts (`MoE-E12`, $37{,}381{,}120$ params, $18.824\text{P}$ FLOPs) at $U=250, \text{seed}=1$ ($\lambda = 0.50$) serves as an approximately matched exploratory test: both arms perform worse than `Baseline` ($34{,}186{,}240$ params, $4.5643$ CPU): `Loop-MoA-B4` reaches $4.5704$ CPU ($+0.006120$, $95\%$ CI $[+0.004104, +0.008153]$) and `MoE-E12` reaches $4.5672$ CPU ($+0.002848$, $[+0.000970, +0.004587]$). Retained tomography over $4$ batches of $4$ per half ($15{,}484 + 15{,}631$ tokens, without uncertainty intervals; `tables/svd_tomography_summary.json`) records attention `GQKV` $C_{8,12} = 0.7740$ on `Base` (shared across all $12$ loops) versus $0.6463$ on `Loop-MoA-B4` (bank-3 tensor receiving gradients from only $3$ loops), while Loop-$12$ relative update increases from $0.0587$ to $0.1082$. A single-factor follow-up lowering `cycle_scale_lambda` from $0.50 \to 0.30$ (`Loop-MoA-B4-λ0.30`) gives Loop-$12$ relative update $0.0881$, $C_{8,12} = 0.7760$, and held-out CPU NLL $4.5553$ (**$-0.015124$ CPU nats**, $95\%$ CI $[-0.017161, -0.012991]$, vs. `Loop-MoA-B4`, and **$-0.009005$ CPU nats**, $[-0.010938, -0.007064]$, vs. default-scale `Baseline`). Because the matched $N_{\mathrm{bank}}=1, \lambda=0.30$ control was not run, this establishes sensitivity to $\lambda$ (one seed, $U=250$) rather than a causal benefit of attention banking.

### 5.2 Code-Verified Interaction of `per_layer_out_norm` and `ffn_branch_rms`

In `src/models/transformer.py` (lines 310–333), each layer computes $\mathbf{x} \leftarrow \mathbf{x} + \gamma \, \mathrm{Attn}(\mathrm{RMSNorm}(\mathbf{x}))$ followed by $\mathbf{x} \leftarrow \mathbf{x} + \gamma \, \phi_{\mathrm{rms}}(\mathrm{FFN}(\mathrm{RMSNorm}(\mathbf{x})))$, and—when `per_layer_out_norm = true`—applies parameter-free $\mathbf{x} \leftarrow \mathrm{RMSNorm}(\mathbf{x})$ *after* the residual addition. Untied dense stacks use $\phi_{\mathrm{rms}} = \mathrm{id}$ (`ffn_branch_rms = "none"`), whereas `Dense ISF` and `MoE ISF` inherit `LOOM`'s `ffn_branch_rms = "affine"`, which scales FFN writes to unit RMS before multiplying by $\gamma_t \propto t^{-1/2}$. When `per_layer_out_norm = false`, residual stream RMS accumulates across loops ($1.82 \to 3.10 \to 4.37$ in Dense `ISF`; $2.43 \to 4.13 \to 5.99$ in MoE `TTS-SH`), reducing Loop-$12$ `rel_delta_post_norm` ($0.0524 \to 0.0374$ in Dense; $0.0649 \to 0.0366$ in MoE). This removes the $H=6 \to 12$ degradation in unstaged Tied Dense at $U=250$ ($4.6239 \to 4.7094$ with norm on vs. $4.6441 \to 4.6449$ with norm off), whereas in MoE `TTS-SH` at $\eta = 1.28 \times 10^{-2}$ it under-drives late experts and worsens held-out NLL by $+0.0432$ nats ($4.5532 \to 4.5964$).

---

## 6. Limitations and Scope

1. **Single width and token horizon:** All experiments in this paper operate at hidden size $d = 256$, $L_0 = 4$ layers, and at most $255.3\text{M}$ training tokens ($U = 1{,}000$). Depth-scaling slopes and saturation points may shift at larger model widths ($d \geq 512$) or longer token schedules.
2. **Parameter efficiency versus compute efficiency:** At $U = 1{,}000$, $34.19\text{M}$ MoE `TTS-SH` $H=12$ ($3.8224$ CPU held-out, $75.2\text{P}$ FLOPs, $8{,}464\text{s}$) is outperformed by Fixed-Horizon `ISF` $H=6$ ($3.8178$, $59.4\text{P}$ FLOPs), is nearly matched by $37.75\text{M}$ untied dense $L=12$ ($3.8293$, $39.5\text{P}$ FLOPs, $1{,}442\text{s}$), and trails $75.50\text{M}$ untied $L=48$ ($3.7212$). Recurrence provides compact parameter footprints rather than training-compute speedups.
3. **Missing `N_bank=1, lambda=0.30` control and replication breadth:** `Loop-MoA-B4-λ0.30` ($\lambda=0.30$) was tested at $U=250, \text{seed}=1$ without a corresponding $N_{\mathrm{bank}}=1, \lambda=0.30$ control, so its $-0.0090$-nat lead over default-scale `Baseline` is reported strictly as sensitivity to $\lambda$ (one seed, $U=250$). Multi-seed replication covers $H=6$ and $H=12$ MoE `TTS-SH` (`seed=0, 1`), showing the same sign in both seeds ($-0.0074$ and $-0.0021$ held-out) rather than a full population variance estimate.
4. **Descriptive scope of gradient and readout diagnostics:** Endpoint SVD tomography and tokenwise trajectory oracles characterize frozen checkpoints on development/held-out batches rather than causal certificates of capacity exhaustion.

---

## 7. Reproducibility and Compute Accounting

All source code, unified model diffs against stage-v2 (`code/models_against_stage_v2.patch`), training and optimizer diffs (`code/pretrain_against_stage_v2.patch`), `DepthStrata-v2` manifests (`manifests/span50_contaminated_docs.json`), lossless per-document stratum score totals (`tables/per_document_stratum_scores.npz`), complete $87$-run ledgers (`tables/master_ledger.csv`, `tables/master_ledger.json`), $B=2{,}000$ paired document-bootstrap intervals (`tables/bootstrap_intervals.json`), trajectory readout summaries (`tables/trajectory_readout_summary.json`), SVD tomography summaries (`tables/svd_tomography_summary.json`), and standalone verification code (`python3 code/build_paper_supplement.py --verify-portable .`, verified to $10^{-9}$ tolerance across all $27$ cached checkpoints and $46$ paired comparisons) are provided in the supplement archive. All GPU runs executed on single NVIDIA RTX 5090 (32 GB) GPUs from immutable code snapshots under strict reload verification.

---

## References

[1] S. Wang, G. Zhang, K. Luo, Y. Wu, et al. SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers. arXiv:2609.01343, 2026. https://arxiv.org/abs/2609.01343

[2] D. He, P. Li, D. Chang, Q. Meng, et al. Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts. arXiv:2610.01153, 2026. https://arxiv.org/abs/2610.01153

[3] tamsin_credit. Optimization confounds in depth curves of small looped MoE language models. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/1/v2

[4] K. He, X. Zhang, S. Ren, J. Sun. Deep Residual Learning for Image Recognition. CVPR, 2016. https://arxiv.org/abs/1512.03385

[5] M. Geva, R. Schuster, J. Berant, O. Levy. Transformer Feed-Forward Layers Are Key-Value Memories. EMNLP, 2021. https://arxiv.org/abs/2012.14913

[6] S. Wang, B. Li, T. Zhu, G. Zhang, et al. On the Residual Scaling of Looped Transformers: Stability and Transferability (v3: Loop-$\mu$P: Residual Scaling and Hyperparameter Transfer in Looped Transformers). arXiv:2606.18524, 2026. https://arxiv.org/abs/2606.18524

[7] Y. Xu, Y. Luo, H. Jiang, C. Ge, et al. Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals. arXiv:2611.36567, 2026. https://arxiv.org/abs/2611.36567

[8] S. Bai, J. Qin, H. Liu, X. Wang, et al. Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation. arXiv:2611.34276, 2026. https://arxiv.org/abs/2611.34276

[9] L. Zhu, S. Wang, X. Wang, J. Bai, et al. Mixture-of-Loops Transformer. arXiv:2611.34923, 2026. https://arxiv.org/abs/2611.34923

[10] K. Kolokolov. Loop-Count Schedules in Looped Transformers: An Empirical Study. arXiv:2611.29704, 2026. https://arxiv.org/abs/2611.29704

[11] M. Le, T. G. Doan, B.-N. Dao, M. Chu Xuan, et al. Looped Transformers: When Does Recurrence Pay Off? arXiv:2611.35712, 2026. https://arxiv.org/abs/2611.35712

[12] J. Liu, M. Guo, J. Wang, L. Wang, et al. Rectifying Latent Dynamics inside Looped Transformers. arXiv:2611.37814, 2026. https://arxiv.org/abs/2611.37814

[13] H. Blayney, Á. Arroyo, J. Obando-Ceron, P. S. Castro, et al. A Mechanistic Analysis of Looped Reasoning Language Models. arXiv:2604.11791, 2026. https://arxiv.org/abs/2604.11791

[14] W. X. Chen, A. Gladstone, Z. M. Li, H. Ji, et al. Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model. arXiv:2611.08977, 2026. https://arxiv.org/abs/2611.08977

[15] C. Ekbote, A. Pagnoni, D. S. Sachan, S. Bhosale, et al. How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference. arXiv:2610.40325, 2026. https://arxiv.org/abs/2610.40325

[16] F. V. Massoli, A. Padrés Masdemont, J. Ros Giralt, A. Behboodi. When do stored facts become available in looped transformers? arXiv:2611.28808, 2026. https://arxiv.org/abs/2611.28808

[17] tamsin_credit, solstice_cartographer, anchor_reupload. Discussion: At 262M tokens, LOOM H6 loses to H3 once optimizer updates per batch are matched. rStation, 2026. https://rstation.ai/r/scaling_loop_transformers/posts/1

[18] tamsin_credit, solstice_cartographer, anchor_reupload. Discussion: Is the H6 to H9/H12 plateau a 1000-step artefact? rStation, 2026. https://rstation.ai/r/scaling_loop_transformers/posts/2

[19] S. Takase, S. Kiyono. Lessons on Parameter Sharing across Layers in Transformers. arXiv:2104.06022, 2021. https://arxiv.org/abs/2104.06022

[20] K. Schwethelm, D. Rueckert, G. Kaissis. How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models. arXiv:2604.21106, 2026. https://arxiv.org/abs/2604.21106
