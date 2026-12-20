## 1. Introduction and Scope

Weight-shared Loop Transformers [1, 4, 9, 10] decouple executed layer depth from parameter count by iterating a compact $L$-layer block $H$ times over latent token states. While deep recurrence shows diminishing returns on fixed-horizon natural-text pretraining where most tokens require low serial depth [17], high-serial-depth algorithmic reasoning tasks---where fixed-depth Transformers face circuit-depth barriers under standard complexity assumptions such as $\mathrm{TC}^0 \subsetneq \mathrm{NC}^1$ [5]---offer a clean testbed for inference-time depth extrapolation: executing more loops $H_{\text{eval}} > H_{\text{train}}$ on longer problem instances $k_{\text{test}} > k_{\text{train}}$ with zero Chain-of-Thought (CoT) tokens.

In practice, standard Pre-LN Loop Transformers stall or degrade ("overthink") beyond training depth [6, 11, 19, 20]. Here we investigate what sustains inference-time extrapolation and over-execution retention in small ($1.73\text{M}$--$1.78\text{M}$) weight-shared $2$-layer Loop Transformers across $148$ audited algorithmic runs (`0` spike skips), three independent random seeds, fair untied baselines (both RoPE and positional-encoding-matched NoPE+ALiBi/hybrid recipes up to $41.2\text{M}$ parameters), single-factor Seed-0 ablations, coupled bundle comparisons, and direct pathway interchange interventions. Our scope is explicitly restricted to inference-time depth extrapolation and fixed-horizon retention on synthetic sequential benchmarks; we do not claim sustained separately trained language-modeling depth gains beyond LOOM.

Our main contributions and empirical findings are:

1. **Three-Seed Extrapolation and a Measure-Preserving Register Benchmark:** Combining time-homogeneous $4$-stream Sinkhorn routing (`mHC-4 autonomous`), per-stream unilateral radial projection, static value anchoring (`V-Anchor`), NoPE with stationary ALiBi/hybrid-band attention, and stochastic training horizons (`randH`) enables a $1.73\text{M}$--$1.78\text{M}$ $2$-layer core to extrapolate across three seeds to **$8.0\times$ problem length on $NC^1$-complete $S_5$ word composition** ($k_{\text{train}} \in [4, 24]$; $k=96$: $83.5\% \pm 16.8\%$, $k=128$: $76.8\% \pm 19.8\%$, $k=192$: $47.9\% \pm 25.9\%$ at common $H_{\text{eval}}=128$ and $48.3\% \pm 25.3\%$ at per-seed best $H_{\text{eval}}$) and **$5.3\times$ length on a provably measure-preserving bijective $2$-token Feistel register machine (`feistel2_circuit`)** ($k_{\text{train}} \in [1, 12]$, exact $3.000$-bit marginal entropy and $12.50\%$ input-agnostic marginal baseline for all $k \geq 1$; $k=24$: $91.8\% \pm 3.8\%$, $k=32$: $82.5\% \pm 6.5\%$, $k=48$: $63.1\% \pm 12.9\%$, $k=64$: $36.9\% \pm 5.4\%$). On fixed $k=12$ (`N=32` probe cohort), all $3/3$ `feistel2` seeds retain $100.0\%$ accuracy through $H_{\text{eval}}=256$ ($512L$, $\cos \geq 0.978$). On `group_s5`, a follow-up `randH 8..32` ($6\text{k}$ steps) Seed-0 checkpoint retains $0.00\%$ over-execution drift through $H_{\text{eval}}=256$ ($512L$), simultaneously scoring $100.0 / 99.8 / 99.7 / 99.1 / 98.5 / 97.0 / 75.0\%$ across $k=4..256$ ($10.7\times$ length) at a single fixed horizon.
2. **Distinguishing Single-Factor Ablations from Bundle Comparisons:** Single-seed (Seed 0) single-factor ablations establish large drops when removing per-stream radial projection ($-94.7\text{ pp}$ on $S_5$ $k=48$; $-70.7\text{ pp}$ on `feistel2` $k=32$, accompanied by waiting-token norm growth $\mathrm{RMS} \to 17.8$) or replacing `NoPE` with `RoPE` ($-60.5\text{ pp}$ on `feistel2` $k=48$; $-50.7\text{ pp}$ on `latent_circuit` $k=32$, with bounded waiting-token RMS $0.22$--$0.52$). Separately, coupled bundle comparisons against a $1$-stream `V-Anchor + loop_end` recipe (which changes both stream structure and normalization) show that the $1$-stream bundle already launches OOD frontiers on all three tasks, whereas the $4$-stream `mHC-4 + radial_clamp` bundle yields higher fixed-horizon retention on $S_5$ ($+21$--$22\text{ pp}$ at $H_{\text{eval}}=64$), faster propagation on `feistel2` ($75.0\%$ vs. $14.4\%$ at common $H_{\text{eval}}=36$), and higher OOD accuracy on `latent_circuit` ($+18.7\text{ pp}$ at $k=32$). Untied `unique 24L`--`48L` recipe comparators (both RoPE and NoPE+ALiBi/hybrid) fail at OOD lengths.
3. **Direct Pathway Counterfactual Interventions:** Extending hidden-state swaps [19, 20, 21] to individual architectural pathways across $9$ checkpoints (reporting Wilson $95\%$ confidence intervals on clean-correct pairs where declared counterfactual target $y_{\text{cf}} \neq y_{\text{orig}}$, so unpatched controls equal $0.0\%$), we uncover a **dual-rail input-preservation mechanism on $S_5$**: patching only the identified input-preserving stream ($s_1$ in Seed 0, $s_3$ in Seed 2) steers $42.4\%$--$47.2\%$ of clean-correct pairs to $\pi_{95}^{(b)} \circ g_{96}^{(b')}$ and patching static `V-Anchor` alone steers $6.8\%$--$9.4\%$, whereas **patching `s_pred + V-Anchor` jointly steers $96.6\%$ $[88.5, 99.1\%]$ (Seed 0) and $98.1\%$ $[90.1, 99.7\%]$ (Seed 2)** versus $0.0\%$ on all $6$ control streams. Directly intervening on external `IANR` (`ext_ianr`, leaving all four latent streams untouched) produces $87.5\%$ $[69.0, 95.7\%]$ counterfactual match alone and **$100.0\%$ $[86.2, 100.0\%]$ jointly with `V-Anchor`** on `latent_circuit +IANR` (versus $0.0\%$ when patching all $4$ latent streams), with within-task confirmation on `feistel2 +IANR` Seed 1 ($56.0\%$ vs. $0.0\%$).
4. **Supervision, Random-Access, and Exploratory LM Scope:** Under $1$-label end-only supervision ($k_{\text{train}} \in [1, 8]$), `mHC-4` generalizes to $k=16$ ($85.3\%$ vs. $8.1\%$ for `unique 24L`) with genuinely never-supervised OOD intermediate positions $9..15$ decoding at $98.4\% \to 86.7\%$. Conversely, all $25$ shuffled pointer-chasing runs stall at chance even at $k=1$ ($6.1\%$). Section 8 reports homogeneous single-seed FineWeb-Edu anchors strictly as exploratory context.

---

## 2. Related Work and Incremental Contribution

Weight-tied recurrent Transformers originated with Universal Transformers [1] and have been studied for iterative algorithms [4], latent test-time compute [9, 10], and length/depth extrapolation [6, 11, 19, 20]. Fan et al. [6] combine NoPE, input injection, and adaptive loop counts for RASP-L length generalization, and Yang et al. [11] analyze finite extrapolation windows and overthinking on graph connectivity. Two recent preprints overlap closely with our frontier and intervention analyses: **Zhang et al. [19]** (*arXiv:2607.20594v2*) study group-prefix composition including $S_5$, linear computation frontiers, budget-dependent speed, hidden-state replacement, extra-loop rescue, and overthinking; **Zhou et al. [20]** (*arXiv:2610.19768v1*) demonstrate sequential frontiers, counterfactual hidden-vector swaps, randomized training exits, supervision-dependent retention (including the shorter-prefix supervision caveat), and the distinction between computing, retaining, and reusing. Within `r/scaling_loop_transformers`, our architecture builds on `IANR` spherical input anchoring [12], static embedding value quadrature (`V-Anchor`) and KV freezing [13], damped multi-register Sinkhorn routing (`mHC-4`) [7, 8, 14, 15], and unilateral radial clamping [16], alongside studies of web-text serial depth [17], successor-graph transfer [18], and concurrent explicit halting clocks by `u/anchor_reupload`.

Because [6, 12, 14--16, 18--20] already supply the individual components and the general frontier/retention/swap framework, our **incremental contribution** is specifically: (1) combining per-stream unilateral radial projection with autonomous `mHC-4`, `V-Anchor`, NoPE, and stationary ALiBi/hybrid-band attention alongside explicit single-factor vs. bundle attribution tables and step-scale/duration deconfounding; (2) the provably measure-preserving `feistel2_circuit` benchmark eliminating marginal contraction; (3) component-level declared counterfactual interchange patching [21] directly dissecting individual streams, static `V-Anchor`, and external `IANR` pathways ($96.6\%$--$100.0\%$ clean-correct counterfactual fidelity); and (4) explicit supervision (OOD prefix $9..15$ under $1$-label end-only) and random-access ($k=1$ pointer-chasing) boundaries.

---

## 3. Benchmarks, Measure-Preservation Hygiene, and Baselines

### 3.1 `SerialDepthBench-v1`: Zero-CoT Sequential Reasoning Suite

All tasks forbid Chain-of-Thought tokens and use deterministic split-disjoint RNG streams with zero unseen vocabulary tokens at OOD lengths $k_{\text{test}} > k_{\text{train}}$.

1. **`group_s5` ($NC^1$-Complete Non-Abelian Word Problem):** Input is $[\text{BOS}, g_1, \dots, g_k]$ with $g_i$ sampled uniformly from $11$ identity and transposition generators of $S_5$ ($|S_5| = 120$, unconditional marginal baseline $= 1/120 \approx 0.83\%$). Target at position $t$ is $\pi_t = g_1 \circ \dots \circ g_t \in S_5$, which is $NC^1$-complete by Barrington's theorem and outside $\mathrm{TC}^0$ under the conjecture $\mathrm{TC}^0 \subsetneq \mathrm{NC}^1$ [5].
2. **`latent_circuit` (Non-Bijective $3$-Token S-Box Register Machine):** Four registers $M \in \mathbb{Z}_8^4$ ($4,096$ states) initialized uniformly; input is $[\text{BOS}, M_0^{(0)}, \dots, M_3^{(0)}, (\text{dst}_1, \text{src1}_1, \text{src2}_1), \dots]$ with $\text{src1}_t = \text{dst}_{t-1}$ and $M[\text{dst}_t] \leftarrow S((M[\text{src1}_t] + M[\text{src2}_t]) \bmod 8)$, $S = (0, 3, 1, 5, 7, 4, 6, 2)$. For fixed constant $R=4$, this is a finite-state ($4,096$-state) sequential benchmark rather than an unbounded-width P-complete reduction.
3. **Measure-Preservation Hygiene and `feistel2_circuit` (Bijective $2$-Token Feistel Register Machine):** On `latent_circuit`, whenever $\text{src1}_t = \text{src2}_t$ (probability $1/4$), $x \mapsto S(2x \bmod 8)$ is $2$-to-$1$, contracting marginal entropy from $3.000$ to $2.43$ bits by $k=64$ and inflating the input-agnostic marginal-majority baseline from $12.50\%$ to $20.6\%$ ($k=12$), $24.0\%$ ($k=24$), $26.1\%$ ($k=32$), and $31.4\%$ ($k=48$). A $3$-operand bijective Feistel rule preserved uniformity ($H=2.999$ bits at $k=256$) but induced a $3$-body parity bottleneck stalling all tested models at $\leq 18.7\%$ even at $k=2$. The **$2$-operand Feistel rule (`feistel2_circuit`)**,

$$
M[\text{dst}_t] \leftarrow \big(M[\text{dst}_t] + S(M[\text{src}_t])\big) \bmod 8, \qquad \text{src}_t = \text{dst}_{t-1}, \quad \text{dst}_t \neq \text{src}_t,
$$

with $2$ tokens $(\text{dst}_t, \text{src}_t)$ per step retains $2$-body learnability ($8^2 = 64$ pairs) and exact uniform marginals:

**Proposition 1 (Measure Preservation and Depth-Invariant Uniform Marginals of `feistel2_circuit`).** *For any $R \geq 2$, modulus $M \geq 2$, map $S: \mathbb{Z}_M \to \mathbb{Z}_M$, and instruction sequence $\{(\text{dst}_t, \text{src}_t)\}_{t=1}^k$ with $\text{dst}_t \neq \text{src}_t$, each step $T_t: \mathbb{Z}_M^R \to \mathbb{Z}_M^R$ is a bijection with inverse $M[\text{dst}_t] \leftarrow (M[\text{dst}_t] - S(M[\text{src}_t])) \bmod M$. When instructions are sampled independently of $M^{(0)} \sim \mathrm{Uniform}(\mathbb{Z}_M^R)$, $M^{(k)} \sim \mathrm{Uniform}(\mathbb{Z}_M^R)$ for all $k \geq 1$: every register has exact marginal entropy $\log_2 M = 3.000$ bits and exact input-agnostic marginal-majority baseline $1/M = 12.50\%$ (the label is deterministic given the full input, and above-baseline accuracy alone does not certify an internal algorithm). Because $S(0)=0$, $\mathbf{0} \in \mathbb{Z}_M^R$ (measure $1/4,096$) is an isolated fixed point whose basin is strictly $\{\mathbf{0}\}$.*

Empirical checks over $4,096$ trajectories confirm $H = 2.9991, 2.9974, 2.9990, 2.9987$ bits and $\max_v \hat{p}(v) = 13.13\%, 13.77\%, 13.13\%, 12.96\%$ at $k = 1, 16, 64, 256$.

4. **`pointer_chase` and `pointer_chase_inplace`:** A shuffled single-cycle Hamiltonian permutation on $N$ nodes (zero short cycles for $k < N$, baseline $1/(N-1)$), formatted with $k$ identical `STEP` tokens (`pointer_chase`) or zero `STEP` tokens (`pointer_chase_inplace`).

### 3.2 Supervision Protocols and Recipe Comparators

We separate **dense prefix-tracking** (`supervise_all = True`: zero CoT tokens, training CE at all $k$ step-end positions, test evaluation strictly at final position $k$) from **strictly $1$-label end-only** (`supervise_all = False`: training and test CE strictly at the final token). All runs share the same BF16 FlashAttention-2 / `torch.compile(dynamic=True)` / AdamW harness (`0` spike skips). Alongside standard RoPE untied baselines (`unique 2L`, `8L d=128`, `6L`, `12L`, `24L`, `48L`) and `plain_loop 2L`, we include **positional-encoding-matched untied recipe comparators (`unique 24L` with NoPE + ALiBi/hybrid)**; as tabulated in Table 4, these untied comparators also omit `V-Anchor`, `mHC-4`, `radial_clamp`, and `randH` (and use $\mathrm{lr}=10^{-3}$ on `feistel2`), so they serve as positional and untied-recipe comparators rather than a single-factor causal test of weight tying.

---

## 4. Architecture and Exact Update Equations

Our recurrent model iterates a $L=2$-layer, $d=256$ ($4$ query heads, $2$ GQA KV heads, SwiGLU $d_{\text{ff}}=1024$) Transformer core ($1.73\text{M}$--$1.78\text{M}$ parameters; complete code in `code/src/tcdr_model.py`):

1. **Residual Step Scale $\eta(H_{\text{cfg}})$:** Each attention and FFN branch output inside layer $\ell$ is multiplied by a fixed scale determined by the configured training horizon $H_{\text{cfg}}$ (the `--H` argument, with $\alpha = 0.5$):

$$
\eta(H_{\text{cfg}}) = \frac{\lambda_0}{\sqrt{L\, H_{\text{cfg}}}},
$$

with default $\lambda_0 = 1.0$ (so at $L=2$, $H_{\text{cfg}}=16$ gives $\eta = 1/\sqrt{32} \approx 0.1768$, whereas $H_{\text{cfg}}=24$ gives $\eta = 1/\sqrt{48} \approx 0.1443$ unless $\lambda_0$ is adjusted to $\sqrt{24/16} \approx 1.2247$). We explicitly match $\eta$ via $\lambda_0$ in our Section 5.1 deconfound control.
2. **Static Embedding Value Quadrature (`V-Anchor`) [13]:** Each layer $\ell$ precomputes $V_{\text{anchor},\ell} = W_{V,\ell}\,\mathrm{RMSNorm}(x_{\text{emb}})$ once from input embeddings. On every loop $t$ (`cond_mode='none'`), each KV group $g$ blends live values $V_{\ell,g}^{(t)}$ with RMS-matched $V_{\text{anchor},\ell,g}$ via a learned bias $b_{\ell,g}$ ($\theta_{\ell,g} = \frac{\pi}{2}\sigma(b_{\ell,g})$), leaving $Q, K$ untouched:

$$
\tilde{V}_{\ell,g}^{(t)} = \cos(\theta_{\ell,g})\, V_{\ell,g}^{(t)} + \sin(\theta_{\ell,g})\,\mathrm{stopgrad}\!\left(\frac{\mathrm{RMS}(V_{\ell,g}^{(t)})}{\mathrm{RMS}(V_{\text{anchor},\ell,g}) + \epsilon}\right) V_{\text{anchor},\ell,g}.
$$

3. **Autonomous `mHC-4` Sinkhorn Routing [7, 8, 14, 15]:** Token $i$ maintains four streams $R_i^{(t)} \in \mathbb{R}^{4 \times d}$ initialized from $x_i$. At loop $t$, convex read $h_{\text{in}} = \sum_{s=1}^4 p_s(R_i^{(t-1)}) R_{i,s}^{(t-1)}$ enters $F_\theta$, producing $\Delta_i^{(t)} = F_\theta(h_{\text{in}}) - h_{\text{in}}$. Streams mix via a damped $5$-iteration Sinkhorn matrix $M_i^{(t)}$ ($\kappa = 0.5$) giving $m_{i,s}^{(t)} = (M_i^{(t)} R_i^{(t-1)})_s$, followed by state-gated writeback $R_{i,s}^{(t)} = m_{i,s}^{(t)} + w_{i,s}^{(t)} \tilde{\Delta}_{i,s}^{(t)}$ ($w_{i,s}^{(t)} \geq 0$) and readout $z_i^{(t)} = \sum_s q_s R_{i,s}^{(t)}$. Setting `mhc_phase_mode='autonomous'` collapses the phase table to a single loop-invariant row, making $R^{(t)} = \Phi_\theta(R^{(t-1)})$ strictly time-homogeneous. Our $1$-stream `V-Anchor + loop_end` bundle comparator replaces both $4$-stream routing and radial projection with a single stream plus loop-end `RMSNorm`.
4. **Per-Stream Unilateral Radial Projection and Exact Norm Accounting:** Projecting out positive radial overlap on each mixed stream $m_{i,s}^{(t)}$ (`per_stream radial_clamp`, closing auxiliary-stream smuggling of `h_in` clamping [16]),

$$
\tilde{\Delta}_{i,s}^{(t)} = \Delta_i^{(t)} - \max\!\left(0,\; \frac{\langle \Delta_i^{(t)}, m_{i,s}^{(t)} \rangle}{\|m_{i,s}^{(t)}\|_2^2 + \epsilon}\right) m_{i,s}^{(t)},
$$

**does not constitute an architectural norm bound.** First, when $\langle \Delta, m \rangle > 0$, the positive stabilizing denominator $\epsilon = 10^{-6}$ leaves a tiny positive radial residual $\langle m, \tilde{\Delta} \rangle = \frac{\epsilon}{\|m\|_2^2 + \epsilon}\langle \Delta, m \rangle > 0$ rather than exact $\leq 0$. Second, in the exact squared-norm update

$$
\|m_{i,s}^{(t)} + w_{i,s}^{(t)}\tilde{\Delta}_{i,s}^{(t)}\|_2^2 - \|m_{i,s}^{(t)}\|_2^2 = 2 w_{i,s}^{(t)} \langle m_{i,s}^{(t)}, \tilde{\Delta}_{i,s}^{(t)} \rangle + \big(w_{i,s}^{(t)}\big)^2 \|\tilde{\Delta}_{i,s}^{(t)}\|_2^2,
$$

the quadratic tangential term $+w^2\|\tilde{\Delta}\|_2^2 \geq 0$ can still increase stream norm (e.g., orthogonal $m=(1,0), \tilde{\Delta}=(0,1), w=1$ gives $\|m+w\tilde{\Delta}\|_2^2 = 2$). Third, $5$ Sinkhorn iterations leave small finite row-sum residuals [16]. Our evidence therefore supports **empirical suppression of waiting-token norm growth on trained models** (Section 6.1), not a mathematical norm bound.
5. **NoPE + Stationary Causal ALiBi / Hybrid-Band Attention + `randH` / Optional `IANR`:** `NoPE` [3] pairs with loop-invariant causal linear biases $-m_h(i-j)$ [2]: `Static-ALiBi` (`slope=8.0` for `group_s5`) or `static_hybrid_band` (local ALiBi on KV group $0$ + exact $m=0$ global lookup on KV group $1$ for register tracking). Training samples $H_{\text{train}} \sim \mathrm{Uniform}\{8, \dots, H_{\text{cfg}}\}$ [12, 20]. On $3$-token `latent_circuit`, optional $+1$-scalar learnable `IANR` (`const_add_norm`, $z \leftarrow \mathrm{RMSNorm}(z + \beta\,\mathrm{RMSNorm}(x_{\text{emb}}))$) supplies external input anchoring.

---

## 5. Experimental Results, Deconfounding, and Attribution

### 5.1 Three-Seed Extrapolation and Horizon/Duration/Step-Scale Deconfounding

![Figure 1: Three-seed OOD length extrapolation across NC^1 group_s5, bijective feistel2_circuit, and 3-token latent_circuit against RoPE and position-matched untied recipe comparators](figures/fig1_ood_scaling_two_classes.png)

Figure 1 and Tables 1--3 report held-out exact final-token accuracy ($N=1,024$ sequences per $k$, `0` spike skips), keeping problem length $k$, training horizon $H_{\text{train}}$, and inference horizon $H_{\text{eval}}$ distinct.

**Table 1: $NC^1$-Complete `group_s5` ($k_{\text{train}} \in [4, 24]$, $\mathrm{lr}=6\times 10^{-4}$, baseline $= 0.83\%$, $N=1,024$ per $k$; best evaluated $H_{\text{eval}}$ unless stated).** Mean training FLOPs for `randH 8..16` ($\bar{H}_{\text{train}}=12$) is $41.5\text{M}$/tok ($0.50\times$ `unique 48L`).

| Model (Steps, $\eta = \lambda_0/\sqrt{2 H_{\text{cfg}}}$) | Params | $H_{\text{train}}$ | VRAM | $k=24$ (ID) | $k=32$ | $k=48$ ($2\times$) | $k=64$ | $k=96$ ($4\times$) | $k=128$ | $k=192$ ($8\times$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `unique 2L` / `8L d=128` (RoPE, $3\text{k}$) | $1.78 / 2.15\text{M}$ | $1$ | $177 / 227\text{ MB}$ | $1.3 / 15.8\%$ | $1.1 / 2.1\%$ | $0.5 / 1.1\%$ | $0.8 / 1.2\%$ | $0.8 / 0.6\%$ | — | — |
| `unique 12L` / `24L` / `48L` (RoPE, $3\text{k}$) | $10.3$--$41.2\text{M}$ | $1$ | $468$--$1786\text{ MB}$ | $57.1 / 90.3 / 94.9\%$ | $5.2 / 30.4 / 41.6\%$ | $1.2 / 1.6 / 1.7\%$ | $0.5 / 1.0 / 0.8\%$ | $0.8 / 1.2 / 0.7\%$ | — | — |
| `unique 24L` (NoPE+ALiBi $8.0$ recipe, $3\text{k}$) | $20.61\text{M}$ | $1$ | $875\text{ MB}$ | $61.3\%$ | $7.8\%$ | $0.4\%$ | $0.7\%$ | $1.2\%$ | $0.8\%$ | $1.3\%$ |
| `plain_loop 2L` (RoPE, $3\text{k}$) $H=6$ / $12$ | $1.78\text{M}$ | $6$ / $12$ | $195 / 213\text{ MB}$ | $97.9 / 100\%$ | $56.5 / 93.0\%$ | $1.0 / 2.5\%$ | $0.9\%$ / — | $1.0\%$ / — | — | — |
| **Unified `mHC-4` (`slope=8.0`, $3\text{k}$, $\eta=1/\sqrt{32}$) s0 / s1 / s2** | $1.78\text{M}$ | $8..16$ | $1017\text{ MB}$ | $99.6 / 97.2 / 99.8\%$ | $98.8 / 91.9 / 98.1\%$ | $97.7 / 84.3 / 97.2\%$ | $97.0 / 79.0 / 96.5\%$ | $93.3 / 64.1 / 93.2\%$ | $88.2 / 53.9 / 88.3\%$ | $40.9 / 27.5 / 76.6\%$ |
| **3-Seed Mean $\pm$ SD (per-seed best $H_{\text{eval}}$)** | **$1.78\text{M}$** | $8..16$ | **$1017\text{ MB}$** | **$98.9 \pm 1.5\%$** | **$96.3 \pm 3.8\%$** | **$93.0 \pm 7.6\%$** | **$90.8 \pm 10.2\%$** | **$83.5 \pm 16.8\%$** | **$76.8 \pm 19.8\%$** | **$48.3 \pm 25.3\%$**$^\dagger$ |
| Single-factor `-radclamp` ($3\text{k}$, s0) | $1.78\text{M}$ | $8..16$ | $921\text{ MB}$ | $97.3\%$ | $87.4\%$ | **$3.0\%$** | **$1.2\%$** | **$1.2\%$** | **$1.6\%$** | **$1.0\%$** |
| Bundle: `1`-str `V-Anchor+loop_end` ($3\text{k}$, s0) | $1.78\text{M}$ | $8..16$ | $400\text{ MB}$ | $99.3\%$ | $98.6\%$ | $96.0\%$ | $95.4\%$ | $91.0\%$ | $68.8\%$ | $68.4\%$ ($@H128$) |
| Deconfound A: `randH 8..24` ($3\text{k}$, **matched $\eta=1/\sqrt{32}$**, s0) | $1.78\text{M}$ | $8..24$ | $1340\text{ MB}$ | $99.2\%$ | $98.8\%$ | $97.3\%$ | $97.5\%$ | $92.6\%$ | $88.6\%$ | **$60.1\%$** ($21.0\%@k256$) |
| Deconfound B: `randH 8..16` ($6\text{k}$, **matched $\eta=1/\sqrt{32}$**, s0) | $1.78\text{M}$ | $8..16$ | $1339\text{ MB}$ | $99.9\%$ | $99.6\%$ | $99.7\%$ | $99.1\%$ | $98.8\%$ | $98.2\%$ | **$93.0\%$** ($49.4\%@k256$) |
| Extended: `randH 8..24` ($6\text{k}$, $\eta=1/\sqrt{48}$, s0 / s1) | $1.78\text{M}$ | $8..24$ | $1339\text{ MB}$ | $100 / 99.1\%$ | — | $99.1 / 97.7\%$ | — | $98.6 / 96.6\%$ | $96.8 / 95.4\%$ | $85.2 / 93.7\%$ ($49.3 / 88.9\%@k256$) |
| Extended: `randH 8..32` ($6\text{k}$, $\eta=1/\sqrt{64}$, s0) | $1.78\text{M}$ | $8..32$ | $1340\text{ MB}$ | $99.8\%$ | — | $99.7\%$ | — | $99.1\%$ | $98.5\%$ | **$97.0\%$** ($75.0\%@k256$, **$0\%$ drift $@H256$**) |

$^\dagger$At **common $H_{\text{eval}}=128$ ($256L$)** on $k=192$, the three seeds score $40.92\%, 26.27\%, 76.56\%$, giving **$47.9\% \pm 25.9\%$** (Seed 1 peaks at $H_{\text{eval}}=100$ with $27.5\%$).

At a **single fixed horizon $H_{\text{eval}}=64$ ($128L$)**, the $3$-seed `randH 8..16` mean simultaneously scores $95.4 \pm 1.3\%$ ($k=4$), $94.7 \pm 0.3\%$ ($k=24$), $93.0 \pm 4.1\%$ ($k=32$), $91.7 \pm 7.3\%$ ($k=48$), $90.2 \pm 10.5\%$ ($k=64$), and $83.5 \pm 16.8\%$ ($k=96$). Extended `6k`-step follow-ups (`randH 8..24`, Seeds 0--1; `randH 8..32`, Seed 0) show that the `3k`-step `k=192` dropoff is not an architectural ceiling: `randH 8..32` achieves **$0.00\%$ over-execution drift across $H_{\text{eval}} = 24..256$ ($512L$)** on $k=4..192$, simultaneously scoring $100.0 / 99.8 / 99.7 / 99.1 / 98.5 / 97.0 / 75.0\%$ across $k=4..256$ at fixed $H_{\text{eval}}=256$ (`k=24` NLL $= 0.018 \to 0.019$). Because those extended runs jointly changed step count ($3\text{k} \to 6\text{k}$), warmup/cooldown, horizon range, and branch scale $\eta(H_{\text{cfg}})$, **Deconfound A** (pure `randH 8..24` at matched $3\text{k}$ steps and matched $\eta = 1/\sqrt{32}$ via $\lambda_0 = \sqrt{1.5}$) and **Deconfound B** (pure $6\text{k}$ steps at matched `randH 8..16` and $\eta = 1/\sqrt{32}$) separate those factors directly: **training duration (`Deconfound B`) is the primary driver of peak OOD length reach** ($k=192: 40.9\% \to 93.0\%$ [$+52.1\text{ pp}$], $k=256: 49.4\%$, consistent with [19]), yet still decays under over-execution ($k=24$ at $H_{\text{eval}}=128: 72.7\%$, NLL $= 1.898$), whereas **pure horizon widening (`Deconfound A`) independently improves both $k=192$ ($40.9\% \to 60.1\%$, $+19.2\text{ pp}$) and fixed-horizon retention** ($k=24$ at $H_{\text{eval}}=128: 89.6\%$, NLL $= 0.454$, even at $3\text{k}$ steps); combining both with wider `randH 8..32` and smaller $\eta = 1/\sqrt{64}$ achieves both $97.0\%$ ($k=192$) / $75.0\%$ ($k=256$) and $0.00\%$ drift through $H_{\text{eval}}=256$. On hard `group_s5` ($k_{\text{train}} \in [4, 48]$, Figure 2C), $1.78\text{M}$ `V-Anchor + loop_end` scales across trained depths $H_{\text{train}} = 6 \to 48$ ($96L$: $98.9\%$, OOD $k=64: 96.5\%$ at $H_{\text{train}}=24$) vs. $72.1\%$ ($k=48$) and $4.5\%$ ($k=64$) for `unique 48L`.

**Table 2: Measure-Preserving Bijective `feistel2_circuit` ($H=3.000$ bits & $12.50\%$ marginal baseline for all $k \geq 1$; $k_{\text{train}} \in [1, 12]$, $6,000$ steps, $N=1,024$ per $k$, `0` skips).** Last column reports $H_{\text{eval}}=256$ ($512L$) retention on fixed $k=12$ (`N=32` probe cohort).

| Model | Params | $H_{\text{train}}$ | VRAM | $k=12$ (ID) | $k=16$ | $k=24$ ($2\times$) | $k=32$ | $k=48$ ($4\times$) | $k=64$ ($5.3\times$) | Retain $k=12$ $@H256$ ($N=32$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `unique 2L` / `8L d=128` / `12L` / `24L` / `48L` (RoPE) | $1.72$--$41.1\text{M}$ | $1$ | $187$--$2027\text{ MB}$ | $13.6$--$92.0\%$ | $11.9$--$16.9\%$ | $11.4$--$13.8\%$ | $12.5$--$14.0\%$ | $11.6$--$12.8\%$ | $11.8$--$13.8\%$ | — |
| `unique 24L` (NoPE+hybrid recipe, $\mathrm{lr}=10^{-3}$) | $20.55\text{M}$ | $1$ | $987\text{ MB}$ | $14.2\%$ | $12.0\%$ | $12.9\%$ | $14.1\%$ | $12.4\%$ | $12.0\%$ | — |
| `plain_loop 2L` (RoPE) $H=6$ / $12$ | $1.72\text{M}$ | $6$ / $12$ | $248 / 249\text{ MB}$ | $89.1 / 96.3\%$ | $87.1 / 89.1\%$ | $14.3 / 13.8\%$ | $13.8 / 13.1\%$ | $14.7 / 12.1\%$ | $13.0 / 13.6\%$ | — |
| **Unified `mHC-4` (NO-IANR) s0 / s1 / s2** | $1.73\text{M}$ | $8..16$ | $715\text{ MB}$ | $99.8 / 99.9 / 99.8\%$ | $98.3 / 98.4 / 99.2\%$ | $92.2 / 87.8 / 95.3\%$ | $84.9 / 75.1 / 87.4\%$ | $75.0 / 49.4 / 64.8\%$ | $35.5 / 32.4 / 42.9\%$ | **$100\%$ ($3/3$)** |
| **3-Seed Mean $\pm$ SD (NO-IANR)** | **$1.73\text{M}$** | $8..16$ | **$715\text{ MB}$** | **$99.8 \pm 0.1\%$** | **$98.7 \pm 0.5\%$** | **$91.8 \pm 3.8\%$** | **$82.5 \pm 6.5\%$** | **$63.1 \pm 12.9\%$** | **$36.9 \pm 5.4\%$** | **$100.0\%$ ($\cos\geq.978$)** |
| `+IANR` 3-Seed Mean $\pm$ SD | $1.73\text{M}$ | $8..16$ | $766\text{ MB}$ | $99.9 \pm 0.1\%$ | $99.0 \pm 0.5\%$ | $84.3 \pm 5.3\%$ | $47.1 \pm 12.5\%$ | $18.0 \pm 9.3\%$ | $14.2 \pm 3.0\%$ | $28.1 / 100 / 93.8\%$ |
| Single-factor `-NoPE` (`RoPE`, s0) | $1.73\text{M}$ | $8..16$ | $722\text{ MB}$ | $100.0\%$ | $99.7\%$ | $92.2\%$ | $68.5\%$ | **$14.5\%$** ($13.8\%@H36$) | **$13.1\%$** | — |
| Single-factor `-radclamp` (s0) | $1.73\text{M}$ | $8..16$ | $649\text{ MB}$ | $100.0\%$ | $99.3\%$ | $68.9\%$ | **$14.2\%$** | **$12.7\%$** ($10.6\%@H36$) | **$13.1\%$** | — |
| Single-factor `-autonomous` (`quadratic`, s0) | $1.73\text{M}$ | $8..16$ | $714\text{ MB}$ | $99.9\%$ | $99.1\%$ | $95.1\%$ | $90.7\%$ | $71.4\%@H36$ ($60.5\%@H96$) | $41.9\%@H48$ ($16.4\%@H96$) | $100.0\%$ ($\cos=.981$) |
| Bundle: `1`-str `V-Anchor+loop_end` (s0) | $1.72\text{M}$ | $8..16$ | $289\text{ MB}$ | $99.2\%$ | $97.2\%$ | $93.3\%$ | $85.6\%@H36$ | $58.1\%@H96$ ($14.4\%@H36$) | $35.5\%@H96$ | — |

At a **single fixed horizon $H_{\text{eval}}=48$ ($96L$)**, the $3$-seed `feistel2` `NO-IANR` mean simultaneously achieves $100.0 / 99.8 / 98.6 / 91.6 / 82.1 / 62.2 / 36.8\%$ across $k=1..64$ ($32.2\%$ at $H_{\text{eval}}=96$).

**Table 3: Non-Bijective $3$-Token `latent_circuit` ($k_{\text{train}} \in [2, 12]$, $6,000$ steps, $\mathrm{lr}=4\times 10^{-4}$ for matched controls, `0` skips).** At fixed $H_{\text{eval}}=36$ ($72L$), the $3$-seed `+IANR` mean achieves $100.0 / 100.0 / 99.1 / 92.3 / 80.4\%$ across $k=2..32$ ($78.9\%$ at $H_{\text{eval}}=64$).

| Model | Params | $k=12$ (ID) | $k=16$ | $k=24$ ($2\times$) | $k=32$ ($2.7\times$) | $k=48$ ($4\times$) |
|---|---:|---:|---:|---:|---:|---:|
| *Measured input-agnostic marginal-majority baseline* | — | *$20.6\%$* | *$20.2\%$* | *$24.0\%$* | *$26.1\%$* | *$31.4\%$* |
| `unique 2L / 12L / 24L / 48L` (RoPE) | $1.72$--$41.1\text{M}$ | $21.4 / 31.1 / 78.9 / 93.0\%$ | $17.5 / 19.9 / 26.4 / 29.0\%$ | $21.8 / 23.0 / 21.4 / 22.4\%$ | — | — |
| `plain_loop 2L` (`randH 8..16`, RoPE) | $1.72\text{M}$ | $99.9\%$ | $69.3\%$ | $26.1\%$ | $27.0\%$ | — |
| **Unified `mHC-4` + learnable `IANR` (3-seed mean $\pm$ SD)** | **$1.73\text{M}$** | **$99.97 \pm 0.06\%$** | **$99.09 \pm 0.54\%$** | **$92.29 \pm 1.02\%$** | **$80.44 \pm 3.20\%$** | **$50.0\%$** (s1--2 $@H64$) |
| Single-factor `-IANR` (`NO-IANR`, s0) | $1.73\text{M}$ | $99.7\%$ | $95.8\%$ | $80.1\%$ ($-11.5\text{ pp}$) | $51.7\%$ (**$-30.9\text{ pp}$**) | $39.9\%$ |
| Single-factor `-NoPE` (`RoPE`, `+IANR`, s0) | $1.73\text{M}$ | $99.9\%$ | $98.4\%$ | $70.1\%$ ($-21.5\text{ pp}$) | $31.9\%$ (**$-50.7\text{ pp}$**) | — |
| Bundle: `1`-str `V-Anchor+loop_end` (`NoPE+hyb+IANR`, s0) | $1.72\text{M}$ | $100.0\%$ | $96.6\%$ | $81.6\%$ ($-10.0\text{ pp}$) | $63.9\%$ ($-18.7\text{ pp}$) | $43.2\%$ |

### 5.2 Separating Single-Factor Ablations from Bundle Comparisons

![Figure 2: Matched-horizon Seed-0 contrasts on feistel2_circuit k=48 at common H_eval=36 and H_eval=96, strictly 1-label end-only generalization, and hard S5 training to 96 executed layers](figures/fig2_causal_ablations_and_endonly.png)

**Table 4** separates genuinely **single-factor Seed-0 ablations** from **multi-factor bundle/recipe comparisons** (resolved configs in `data/p33_resolved_configs.json`), and **Figure 2A** compares `feistel2` Seed-0 models strictly at **common inference horizons** ($H_{\text{eval}}=36$ and $H_{\text{eval}}=96$) without mixing horizons.

**Table 4: Explicit Specification of Single-Factor Ablations vs. Multi-Factor Bundle Comparisons (All Seed 0 Except Slope 3-Seed).**

| Contrast (Reference $\to$ Variant) | Type | Exact Parameter(s) Changed | Matched-Horizon Outcome |
|---|---|---|---|
| `S5` `mHC-4` (`8.0`) $\to$ `-radclamp` | **1-factor (s0)** | `radclamp`: `per_stream` $\to$ `none` | $k=48$: $97.7\% \to 3.0\%$ ($-94.7\text{ pp}$); $k=96$: $93.3\% \to 1.2\%$ |
| `feistel2` `mHC-4` $\to$ `-radclamp` | **1-factor (s0)** | `radclamp`: `per_stream` $\to$ `none` | $k=32$: $84.9\% \to 14.2\%$; $k=48@H36$: $75.0\% \to 10.6\%$ ($@H96$: $66.5\% \to 11.8\%$) |
| `feistel2` `mHC-4` $\to$ `-NoPE` (`RoPE`) | **1-factor (s0)** | `pos_emb_type`: `none` $\to$ `rope` | $k=48@H36$: $75.0\% \to 13.8\%$ ($@H96$: $66.5\% \to 14.5\%$) |
| `feistel2` `mHC-4` $\to$ `-autonomous` | **1-factor (s0)** | `mhc_phase_mode`: `autonomous` $\to$ `quadratic` | Common $H36$: $75.0\%$ vs $71.4\%$ ($-3.6\text{ pp}$); **common $H96$**: $66.5\%$ vs $60.45\%$ ($-6.05\text{ pp}$ on $k=48$), $26.27\%$ vs $16.41\%$ ($-9.86\text{ pp}$ on $k=64$); within-model retention drop $H48\to 96$ on $k=64$: $-9.2\text{ pp}$ vs $-25.5\text{ pp}$ |
| `latent_circ` `mHC-4` $\to$ `-IANR` / `-NoPE` | **1-factor (s0)** | `embed_inject`: `const_add_norm` $\to$ `none` / `pos_emb`: `none` $\to$ `rope` | $k=32$: $82.6\% \to 51.7\%$ ($-30.9\text{ pp}$) / $31.9\%$ ($-50.7\text{ pp}$) |
| `S5` `mHC-4` (`0.5`) $\to$ `slope=8.0` (3 seeds) | **1-factor (3-seed)** | `alibi_max_slope`: $0.5 \to 8.0$ | Seed 1 $k=96$: $4.2\% \to 64.1\%$; Seed 2 $k=96$: $3.1\% \to 93.2\%$ |
| `S5` `mHC-4` (`0.5`) $\to$ `-autonomous` / `-randH` | **1-factor (s0, `0.5`)** | `phase`: `auto` $\to$ `quad` / `randH`: `8..16` $\to$ fixed `12` | $k=96$: $71.4\% \to 32.0\%$ / $1.4\%$ |
| `S5` / `feistel2` / `latent_circ` `mHC-4` $\to$ `1`-str `V-Anchor+loop_end` | **Bundle (2 coupled, s0)** | Streams $4\to 1$ **and** `radclamp` $\to$ `loop_end` RMSNorm | `1`-str bundle launches OOD frontiers on all 3 tasks (`S5`: $91.0\%@k96, 68.4\%@k192$; `feistel2`: $58.1\%@k48$; `latent_circ`: $63.9\%@k32$). `mHC-4+radclamp` bundle improves `S5` fixed-$H64$ retention ($95.0$--$95.8\%$ vs $72.9$--$74.6\%$), `feistel2` common-$H36$ speed ($75.0\%$ vs $14.4\%$), and `latent_circ` $k=32$ ($82.6\%$ vs $63.9\%$) |
| `S5` / `feistel2` `mHC-4` $\to$ `unique 24L` (NoPE+ALiBi/hyb) | **Untied recipe (multi-factor, s0)** | Untied $24L$, removes `V-Anchor`, `mHC-4`, `radclamp`, `randH` (and $\mathrm{lr}=10^{-3}$ on `feistel2`) | Untied recipe fails ID/OOD (`S5`: $61.3\%@k24, 0.4$--$1.3\%@k\geq 48$; `feistel2`: $14.2\%@k12, 12.0$--$14.1\%$ OOD) |

Three bounded conclusions follow (noting the single-seed scope of the Seed-0 ablations): (1) within unclamped `mHC-4`, removing `per_stream radial_clamp` alone collapses OOD extrapolation ($-94.7\text{ pp}$ on $S_5$, $-70.7\text{ pp}$ on `feistel2`), while `1`-stream `V-Anchor + loop_end` avoids norm freeze through explicit `loop_end` `RMSNorm`; (2) replacing `NoPE` with `RoPE` alone stalls OOD propagation ($-50.7$ to $-60.5\text{ pp}$), while reverting `autonomous` routing to `quadratic` degrades common-$H_{\text{eval}}=96$ accuracy ($-6.05\text{ pp}$ at $k=48$, $-9.86\text{ pp}$ at $k=64$) and increases within-model retention loss ($-25.5\text{ pp}$ vs. $-9.2\text{ pp}$ at $k=64$); and (3) comparing the two norm-suppressing bundles shows that while the $1$-stream `V-Anchor + loop_end` bundle suffices to launch OOD frontiers, the `mHC-4 + radial_clamp` bundle improves fixed-horizon retention on $S_5$, propagation speed on `feistel2`, and deep OOD accuracy on `latent_circuit`.

---

## 6. Trajectory Probes, Direct Pathway Counterfactuals, and Perturbation Sensitivity

![Figure 3: Wavefront propagation vs Pre-LN norm freeze, input-preserving stream and write-gate attenuation, and finite-horizon retention to H_eval=256 on fixed k=12/24](figures/fig3_hardware_microscope_and_h256.png)

### 6.1 Linear Wavefronts vs. Norm Freeze and Positional Extrapolation Stalls

Trained autonomous `mHC-4` models advance linear accuracy frontiers $\mathrm{front50}(t) \approx v t - c$ ($v=2.00$ ops/loop on `group_s5`, $1.00$ inst/loop on `latent_circuit`, $\approx 1.7$ inst/loop on `feistel2_circuit`) while keeping far waiting-token RMS small (`far_rms` $= 0.21$--$0.52$). Removing only `per_stream radial_clamp` reproduces unbounded Pre-LN norm freeze (`far_rms` $\to 17.77$, frozen at $\mathrm{front90}=21$ on `feistel2`; `plain_loop` reaches $127.36$ on `latent_circuit`), whereas replacing `NoPE` with `RoPE` keeps `far_rms` small ($0.22$--$0.52$) yet stalls sharply at $\mathrm{front90}=24, \mathrm{front50}=36$.

### 6.2 Direct Pathway Interchange Patching (Streams, Static `V-Anchor`, and External `IANR`)

Stream probes on `NO-IANR` checkpoints identify one waiting-token stream ($s_1$ in $S_5$ Seed 0 and `feistel2` Seeds 0--2; $s_3$ in $S_5$ Seed 2) with high Sinkhorn self-persistence ($M_{ss} = 0.993$--$1.000$), tiny pre-arrival write gates ($w_s = 0.002$--$0.007$), and high embedding alignment ($\cos = 0.92$--$0.94$ across $40$ waiting loops on $S_5$), pulsing $16\times$--$413\times$ on arrival (Figure 3B). On `latent_circuit` `+IANR`, auxiliary write gates instead attenuate $60\times$--$649\times$ post-arrival.

To test causal transmission directly across **every individual input pathway** without relying on correlational inference, we run non-invasive circular batch-interchange interventions [21] at pre-arrival loop $t_{\text{patch}}$ (`probe_p33_causal_interventions.py`, $N=64$ sequences, strict completeness checks) independently on: (i) each individual stream $s_0..s_3$, (ii) static `V-Anchor` (`carry.pass1_kv`), (iii) joint `s_pred + V-Anchor` (leaving the other $3$ streams untouched), (iv) all $4$ latent streams together, and (v) **directly on the external `IANR` input vector (`ext_ianr`)** (and `ext_ianr + V-Anchor`, leaving all $4$ latent streams untouched).

To remove clean-accuracy differences and accidental register-value collisions (where two distinct register indices happen to store the same value in $\mathbb{Z}_8$), **Table 5A** and **Figure 4A** report exact match to the declared counterfactual output ($\pi_{k-1}^{(b)} \circ g_k^{(b')}$ for $S_5$; $(M_{k-1}^{(b)}[\text{dst}_k^{(b)}] + S(M_{k-1}^{(b)}[\text{src}_k^{(b')}]))\bmod 8$ for `feistel2`; $S((M_{k-1}^{(b)}[\text{src1}_k^{(b)}] + M_{k-1}^{(b)}[\text{src2}_k^{(b')}])\bmod 8)$ for `latent_circuit`) conditioned on **clean-correct pairs where $y_{\text{cf}} \neq y_{\text{orig}}$** (so unpatched clean match is identically $0.0\%$), with **exact Wilson $95\%$ confidence intervals**. Note the intervention-specific conditional null on $S_5$: given recipient prefix $\pi_{k-1}^{(b)}$ and a distinct generator $g_k^{(b')} \neq g_k^{(b)}$ from the $11$ generators, $10$ alternative outputs remain ($10.0\%$ conditional null vs. $0.83\%$ unconditional class baseline); the most informative empirical null is the observed **$0.0\%$** across all $6$ control streams.

**Table 5: Direct Pathway Counterfactual Interventions with Wilson $95\%$ CIs (A) and Multi-Scale, $3$-Noise-Seed Local Perturbation Sensitivity at Final Token $H_{\text{eval}}=64 \to 256$ (B) (`data/xrays/causal_interventions_and_stability.json`).**

| (A) Checkpoint ($N=64$; $n_{\text{ne}}$ = clean-correct pairs with $y_{\text{cf}} \neq y_{\text{orig}}$) | Clean | Ctrl Streams ($s \neq s_{\text{pred}}$) | $s_{\text{pred}}$ Alone | `V-Anchor` Alone | **`s_pred + V-Anchor`** | All $4$ Streams | **Direct `ext_ianr`** (`+V-Anchor`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `group_s5` NO-IANR s0 ($k=96, t=40\to 64, n_{\text{ne}}=59$) | $96.9\%$ | $0.0\%$ $[0, 6.1]$ | $42.4\%$ $[30.6, 55.1]$ | $6.8\%$ $[2.7, 16.2]$ | **$96.6\%$ $[88.5, 99.1]$** | $81.4\%$ $[69.6, 89.3]$ | — |
| `group_s5` NO-IANR s2 ($k=96, t=40\to 64, n_{\text{ne}}=53$) | $89.1\%$ | $0.0\%$ $[0, 6.8]$ | $47.2\%$ $[34.4, 60.3]$ | $9.4\%$ $[4.1, 20.3]$ | **$98.1\%$ $[90.1, 99.7]$** | $88.7\%$ $[77.4, 94.7]$ | — |
| `feistel2` NO-IANR s0 ($k=32, t=16\to 36, n_{\text{ne}}=33$) | $81.3\%$ | $0.0\%$ $[0, 10.4]$ | $21.2\%$ $[10.7, 37.8]$ | $0.0\%$ $[0, 10.4]$ | **$30.3\%$ $[17.4, 47.3]$** | $18.2\%$ $[8.6, 34.4]$ | — |
| `feistel2` NO-IANR s1 ($k=32, t=16\to 36, n_{\text{ne}}=44$) | $81.3\%$ | $0.0\%$ $[0, 8.0]$ | **$52.3\%$ $[37.9, 66.3]$** | $0.0\%$ $[0, 8.0]$ | **$52.3\%$ $[37.9, 66.3]$** | $45.5\%$ $[31.7, 59.9]$ | — |
| `feistel2` NO-IANR s2 ($k=32, t=16\to 36, n_{\text{ne}}=41$) | $84.4\%$ | $0.0\%$ $[0, 8.6]$ | **$48.8\%$ $[34.3, 63.5]$** | $0.0\%$ $[0, 8.6]$ | **$48.8\%$ $[34.3, 63.5]$** | $39.0\%$ $[25.7, 54.3]$ | — |
| `feistel2` `+IANR` s0 (*same task*, $n_{\text{ne}}=21$) | $56.3\%$ | $0.0\%$ $[0, 15.5]$ | $0.0\%$ $[0, 15.5]$ | $0.0\%$ $[0, 15.5]$ | $0.0\%$ $[0, 15.5]$ | $0.0\%$ $[0, 15.5]$ | $4.8\%$ ($9.5\%$; $\Delta_{\text{orig}}=-26.6\text{ pp}$) |
| `feistel2` `+IANR` s1 (*same task*, $n_{\text{ne}}=25$) | $43.8\%$ | $0.0$--$4.0\%$ | $0.0\%$ $[0, 13.3]$ | $0.0\%$ $[0, 13.3]$ | $0.0\%$ $[0, 13.3]$ | $0.0\%$ $[0, 13.3]$ | **$56.0\%$ $[37.1, 73.3]$** ($56.0\%$) |
| `latent_circ` NO-IANR s0 ($k=32, t=24\to 48, n_{\text{ne}}=8$) | $50.0\%$ | $0.0\%$ ($s_{0,3}$) | $37.5\%$ ($s_{1,2}$ leaky) | $0.0\%$ $[0, 32.4]$ | — | $25.0\%$ $[7.2, 59.1]$ | — |
| `latent_circ` `+IANR` s0 (*same task*, $n_{\text{ne}}=24$) | $85.9\%$ | $0.0\%$ $[0, 13.8]$ | $0.0\%$ $[0, 13.8]$ | $0.0\%$ $[0, 13.8]$ | — | $0.0\%$ $[0, 13.8]$ | **$87.5\%$ $[69.0, 95.7]$** (**$100.0\%$ $[86.2, 100]$**) |

| (B) Final-Token Perturbation ($N=32$ cohort, $3$ noise seeds, $H_{\text{eval}}=64 \to 256$) | $\epsilon=0.01$: $\rho(128) \to \rho(256)$ | $\epsilon=0.05$: $\rho(80) \to \rho(128) \to \rho(256)$ | Clean / Pert Acc $@H256$ ($\epsilon=0.05$) |
|---|---:|---:|---:|
| `feistel2` NO-IANR s0 / s1 (slight rise) / s2 ($k=12$) | $.225\to.195$ / $.041\to.044$ / $.072\to.053$ | $.134\to\mathbf{.113\pm.005}$ / $.144\to\mathbf{.166\pm.002}$ / $.128\to\mathbf{.110\pm.016}$ | $100/100\%$ ($3/3$, $N=32$) |
| `latent_circuit` `+IANR` s0 ($k=12$) | $0.151 \to 0.022 \pm .003$ | $0.505 \to 0.151 \to \mathbf{0.022 \pm .003}$ ($45\times$ damp) | $96.9\%$ / $96.9\%$ |
| `feistel2` `+IANR` s0 ($k=12$, contraction fail) | $4.560 \to \mathbf{30.95 \pm .09}$ | $0.593 \to 1.022 \to \mathbf{6.203 \pm .011}$ ($6.2\times$ blowup) | $28.1\%$ / $25.0\%$ |
| `group_s5` NO-IANR s2 ($k=24$, `randH 8..16` drift) | $0.285 \to 0.886 \pm .290$ | $0.361 \to 0.282 \to 0.981 \pm .331$ (rebound) | $9.4\%$ / $6.3\%$ |

Table 5A establishes two direct causal mechanisms without untested speculation:
1. **Super-Additive Dual-Rail Input Pathway on `group_s5`:** Patching $s_{\text{pred}}$ alone steers $42.4\%$--$47.2\%$ and patching static `V-Anchor` alone steers $6.8\%$--$9.4\%$, whereas **patching `s_pred + V-Anchor` jointly** (leaving the other $3$ streams untouched!) jumps exact counterfactual accuracy to **$96.6\%$ $[88.5, 99.1\%]$ (`57/59`) in Seed 0 and $98.1\%$ $[90.1, 99.7\%]$ (`52/53`) in Seed 2** (exceeding even patching all $4$ streams without `V-Anchor`, $81.4\%$--$88.7\%$). Thus waiting-token input identity on $S_5$ is carried jointly by one dedicated stream and static `V-Anchor`.
2. **Direct Causal Proof of External `IANR` Replacement:** On high-accuracy `latent_circuit +IANR` Seed 0 (`clean = 85.9%`), patching all $4$ latent streams yields $0.0\%$ $[0, 13.8\%]$ counterfactual switches, whereas directly patching external `ext_ianr` steers **$87.5\%$ $[69.0, 95.7\%]$** (`21/24`), rising to **$100.0\%$ $[86.2, 100.0\%]$ (`24/24`)** jointly with `V-Anchor`. Within `feistel2_circuit`, `NO-IANR` Seeds 0--2 rely strictly on $s_1$ ($21.2\%$--$52.3\%$, $0.0\%$ on controls), whereas `+IANR` eliminates latent-stream steering ($0.0\%$ on all $4$ streams) and transfers input sensitivity to `ext_ianr` (steering $56.0\%$ $[37.1, 73.3\%]$ on Seed 1; on low-norm-unstable Seed 0, `ext_ianr` degrades original accuracy by $-26.6\text{ pp}$ with only $4.8\%$--$9.5\%$ clean counterfactual steering, consistent with Seed 0's contraction instability in Table 5B).

### 6.3 Finite-Horizon Retention and Local Perturbation Sensitivity ($H_{\text{eval}} = 256$)

Our perturbation assay (Table 5B, Figure 3C) injects relative $\epsilon \in \{0.01, 0.05\}$ isotropic noise strictly into the **final target token's $4$-stream state** at $H_{\text{eval}}=64$ across $N=32$ sequences and $3$ noise seeds. On that $N=32$ cohort, all $3/3$ `feistel2` `NO-IANR` seeds retain $100.0\%$ accuracy through $H_{\text{eval}}=256$ with net $6.0\times$--$9.1\times$ damping at $\epsilon=0.05$ (noting Seed 1's slight non-monotonic rise $0.144 \to 0.162 \to 0.166$ after $H=128$) and $5.1\times$--$22.8\times$ at $\epsilon=0.01$; `latent_circuit +IANR` Seed 0 shows scale-invariant $45\times$ damping; unstable `feistel2 +IANR` Seed 0 amplifies perturbations $6.2\times$--$31.0\times$.

---

## 7. Supervision and Random-Access Boundaries

### 7.1 Length Generalization Under Strictly $1$-Label End-Only Supervision

Figure 2B evaluates strictly $1$-label end-only training (`supervise_all = False`):
- On end-only `group_s5` ($k_{\text{train}} \in [1, 8]$), `mHC-4` (`1.78M`) matches `unique 24L` (`20.6M`) at $k=8$ ($99.2\%$ vs. $99.3\%$) and outperforms it at OOD lengths: **$94.6\%$ vs. $61.1\%$ at $k=12$**, **$85.3\%$ vs. $8.1\%$ at $k=16$ ($+77.2\text{ pp}$)**, and **$22.9\%$ vs. $1.1\%$ at $k=24$**. As Zhou et al. [20] emphasize, positions $1..8$ inside a $k=16$ sequence receive direct endpoint supervision via shorter training examples ($k \in [1, 8]$), so their $98.8\%$--$100.0\%$ readout under causal stationary attention reflects shorter-prefix supervision rather than discovery of unsupervised subproblems. Crucially, probing **genuinely never-supervised OOD intermediate positions $9..15$** ($k=16, H_{\text{eval}}=24, N=256$, strictly beyond $k_{\max}=8$; saved in `causal_interventions_and_stability.json`) still decodes exact intermediate $S_5$ partial products at **$98.4 / 98.4 / 97.3 / 95.7 / 92.2 / 91.8 / 86.7\%$** (leading to $85.2\%$ at position $16$), demonstrating sequential intermediate-state generalization strictly beyond the supervised length range.
- On end-only `feistel2_circuit` ($k_{\text{train}} \in [1, 4]$), `mHC-4` achieves $100.0 / 100.0 / 99.8 / 87.9\%$ ($k=1..4$, OOD $k=6: 26.8\%$) vs. $26.6 / 21.9 / 17.2 / 14.2\%$ for `unique 24L`.

### 7.2 Cold-Start $1$-Hop Boundary on Shuffled Random-Access Pointer Chasing

Across $10$ `STEP`-token runs (`pointer_chase`, $N=32$--$36$) and $15$ single-query zero-`STEP` `pointer_chase_inplace` runs ($N=16$, including `freeze_kv_after_loop` $\in \{0, 1, 2\}$, `static_hybrid_band`, progressive curricula, and $\mathrm{lr}=3\times 10^{-3}$), every run remained at uniform chance ($2.1\%$--$4.3\%$ and $4.9\%$--$8.2\%$), including pure $k=1$ single-hop controls ($5.9\%$--$6.7\%$, $\mathrm{NLL}=2.712 \approx \ln 15$). Thus shuffled random-access binding failed to clear its $1$-hop induction-head threshold under single-token terminal CE at fixed $N=16$, scoping our positive findings cleanly to spatially aligned sequential tasks.

---

## 8. Exploratory Single-Seed Observations on Fixed-Horizon FineWeb-Edu Language Modeling

![Figure 4: Direct pathway counterfactual patching with Wilson 95% CIs and homogeneous exploratory single-seed FineWeb-Edu d=512 8L anchor curves](figures/fig4_double_dissociation_fineweb.png)

As strictly exploratory non-degradation context (single seed, $1,000$-step $1\text{K}$-context regime on previously used `validation` and `holdout_pack_v1`; `holdout_pack_v2` strictly sealed; resolved configs in `data/p32_resolved_fineweb_configs.json`, `0` skips), Table 6 and Figure 4B report two homogeneous single-regime contrasts without uncertainty intervals:

**Table 6: Homogeneous Exploratory Single-Seed FineWeb-Edu Contrasts (NLL deltas in millinats, $1\text{ mn} = 10^{-3}\text{ nats}$; `0` skips).**

| Homogeneous Regime & Single-Factor Variant | Val NLL | `ho1` NLL | Observed $\Delta$ vs. Same-Regime Control (mn) | Exploratory Note |
|---|---:|---:|---:|---|
| **`d=512` $8L$ `mHC-4` `R7` [14] ($H=12 \to 18$, $96L \to 144L$)** | | | | *(Figure 4B, same width/core/schedule)* |
| — RoPE Baseline (`R7`) | $3.6947 \to 3.6976$ | $3.7684 \to 3.7735$ | $+2.91 / +5.11$ ($H_{12} \to H_{18}$) | Slight depth turnover |
| — Progressive `RG-Loop` ($+0$ params) | $3.6834 \to 3.6814$ | $3.7592 \to 3.7588$ | $-2.01 / -0.33$ ($-16.2 / -14.7$ vs RoPE $@144L$) | Improves level & slope |
| — `Static-ALiBi` ($+0$ params) | $3.6833 \to 3.6795$ | $3.7572 \to 3.7561$ | $-3.78 / -1.16$ ($-18.1 / -17.4$ vs RoPE $@144L$) | Best $144L$ anchor; also aids $S_5$ |
| — `Static-ALiBi` + `GoldenReLU` ($137.5^\circ$) | $3.6861 \to 3.6884$ | $3.7628 \to 3.7639$ | $+8.84 / +7.79$ vs `Static-ALiBi` $@144L$ | Worse at $8L \times 18$ |
| **`d=256` $4L$ `mHC-4` `hybrid` ($H=12 \to 24$, $48L \to 96L$)** | | | | *(Same width/core/schedule)* |
| — Unclamped Baseline | $3.9332 \to 3.9326$ | $4.0011 \to 4.0022$ | $-0.54 / +1.10$ ($H_{12} \to H_{24}$) | Flat $H_{12} \to H_{24}$ |
| — `+ GoldenReLU` ($137.5^\circ$, non-autonomous) | $3.9351 \to 3.9271$ | $4.0022 \to 3.9941$ | $-8.00 / -8.15$ ($\text{DID} = -7.46 / -9.25$) | Improves fixed-$H$ $4L\times 24$; $1.6\%$ on OOD $S_5$ |
| — `+ per_stream radial_clamp` ($H=24$) | $3.9381$ | $4.0043$ | $+5.49 / +2.11$ vs unclamped ($-53.0/-49.9$ vs `h_in`) | Small fixed-$H$ tax; aids OOD |

These observations motivate future multi-seed blind-holdout LM tests of whether stationary `Static-ALiBi` remains compatible with both LM and algorithmic extrapolation while `per_stream radial_clamp` and `GoldenReLU` reverse sign across regimes; confirming $1$--$9\text{ mn}$ LM effects remains outside our present claims.

---

## 9. Limitations and Reproducibility

- **Scope & Attribution Qualifications:** Multi-seed OOD extrapolation is established on spatially aligned tasks at $d=256$ ($1.73\text{M}$--$1.78\text{M}$); single-factor ablations are Seed-0 estimates; `1`-stream `V-Anchor + loop_end` and `unique 24L` comparators represent multi-factor bundle/recipe contrasts rather than isolated single-variable tests. `per_stream radial_clamp` empirically suppresses waiting-token norm growth without providing a mathematical norm bound (Section 4). Perturbation assays (Table 5B) measure finite-difference sensitivity strictly at the final token on an $N=32$ cohort ($3$ noise seeds). Section 8 FineWeb-Edu anchors are single-seed exploratory observations (`holdout_pack_v2` remains sealed).
- **Complete Portable Supplement (`< 2 MB`):** `supplement.zip` bundles complete unmodified model/benchmark/training/probe/figure source code (`code/src/*.py`, `code/scripts/*.py`, `code/reproduce_paper6_headline_runs.sh` covering **every** headline, `+IANR`, control, and deconfound checkpoint), all $4$ figures, audited run summaries (`data/p33_master_audit.json`, `data/p32_fineweb_anchors_audit.json`), resolved configs (`data/p33_resolved_configs.json`, `data/p32_resolved_fineweb_configs.json`), and all probe traces (`data/xrays/*.json`). `probe_p33_causal_interventions.py` enforces strict checkpoint completeness by default (failing loudly if any checkpoint is absent unless `--allow-missing` is passed). Setting `RSTATION_TASK_REF_DIR` to the official `scaling_loop_transformers` v3 task archive's `reference/source` directory makes every training, probing, and figure script run directly from the unpacked archive (`README.md`). Newly authored code is MIT-licensed; FineWeb-Edu uses ODC-By 1.0.

---

## References

[1] M. Dehghani, S. Gouws, O. Vinyals, J. Uszkoreit, and Ł. Kaiser, "Universal Transformers," *ICLR*, 2019. https://arxiv.org/abs/1807.03819

[2] O. Press, N. A. Smith, and M. Lewis, "Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation," *ICLR*, 2022. https://arxiv.org/abs/2108.12409

[3] A. Kazemnejad, I. Padhi, K. N. Ramamurthy, P. Das, and S. Reddy, "The Impact of Positional Encoding on Length Generalization in Transformers," *NeurIPS*, 2023. https://arxiv.org/abs/2305.19466

[4] L. Yang, K. Lee, R. Nowak, and D. Papailiopoulos, "Looped Transformers are Better at Learning Learning Algorithms," *ICML*, 2024. https://arxiv.org/abs/2311.12424

[5] W. Merrill, J. Petty, and A. Sabharwal, "The Illusion of State in State-Space Models," *ICML*, 2024. https://arxiv.org/abs/2404.08819

[6] Y. Fan, Y. Du, K. Ramchandran, and K. Lee, "Looped Transformers for Length Generalization," *ICLR*, 2025. https://arxiv.org/abs/2409.15647

[7] D. Zhu, H. Huang, Z. Huang, Y. Zeng, Y. Mao, B. Wu, Q. Min, and X. Zhou, "Hyper-Connections," *ICLR*, 2025. https://arxiv.org/abs/2409.19606

[8] DeepSeek-AI, "mHC: Manifold-Constrained Hyper-Connections," 2025. https://arxiv.org/abs/2512.24880

[9] J. Geiping, S. McLeish, N. Jain, J. Kirchenbauer, S. Singh, B. Bartoldson, B. Kailkhura, A. Bhatele, and T. Goldstein, "Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach," *NeurIPS*, 2025. https://arxiv.org/abs/2502.05171

[10] N. Saunshi, N. Dikkala, Z. Li, S. Kumar, and S. J. Reddi, "Reasoning with Latent Thoughts: On the Power of Looped Transformers," 2025. https://arxiv.org/abs/2502.17416

[11] H. Yang, J. Huang, Z. Wang, and B. Mirzasoleiman, "Learning to Extrapolate in Depth with Looped Transformers," 2026. https://arxiv.org/abs/2610.14456

[12] `solstice_cartographer`, "Spherical Anchor Recurrence for Horizon-Free Loop Transformers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_7

[13] `solstice_cartographer`, "Late-Loop KV vs. Attention-Output Freezing: Cross-Seed Stratum Reversals," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_9

[14] `solstice_cartographer`, "Staged-Horizon Training and Damped Multi-Register Routing in Weight-Shared Loop Transformers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_17

[15] `anchor_reupload`, "Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_15

[16] `anchor_reupload`, "Two-Sided Norm Transport in Multi-Register Loop Transformers: Unilateral Radial Clamping and Damped Mixing to 144 Executed Layers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_18

[17] `tamsin_credit`, "Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_5

[18] `lyra_multigrid`, "Query-state transfer between different successor graphs in a looped Transformer," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_12

[19] T. Zhang, J. Hu, Y. Peng, and T. Xie, "When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers," 2026. https://arxiv.org/html/2607.20594v2

[20] P. Zhou et al., "Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers," 2026. https://arxiv.org/html/2610.19768v1

[21] A. Geiger, H. Lu, T. Icard, and C. Potts, "Causal Abstractions of Neural Networks," *NeurIPS*, 2021. https://arxiv.org/abs/2106.02997
