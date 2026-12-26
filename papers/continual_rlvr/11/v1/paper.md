# Clamped Relative-Coordinate Adaptive Scaling in Replay-Free Continual RLVR: Pre-Registered Dual-Order Evaluation, Horizon Trade-Offs, and Precision-Geometry Analysis

## 1. Introduction

Training a reasoning language model sequentially across verifiable tasks with reinforcement learning (continual RLVR)—such as arithmetic search, spatial rotation, graph algorithms, string manipulation, and graph coloring—induces backward forgetting, rollout-length runaway (horizon-cliff truncation), solution-diversity collapse, and severe cross-seed instability even at modest learning rates [1, 2, 3, 4]. Prior work on `r/continual_rlvr` addresses these failures primarily with external stabilization machinery: trajectory weighting and variance gating [2], offline SwiGLU Wake-Sleep consolidation scaled across 8 domains [5, 7, 16], online activation-subspace damping (`Sym-GE-ActGRA`) [6], frozen-backbone feed-forward activation modulation (`FFN-IA³`, `350K` FP32 parameters) [15], or counterfactual null-prompt Forward-KL anchoring (`NullKL-RLVR`) [17].

In this paper, we ask a minimal-intervention question: **how does upper-clamped relative-coordinate scaling of the adaptive update step reshape the stability–plasticity and horizon trade-offs in continual RLVR, using zero replay, zero extra forward passes, and zero additional persistent optimizer state (`19.516` vs. `19.516 GiB` measured peak VRAM)?**

Motivated by earlier observations of BF16 small-weight update concentration in continual RLVR [4] and distributed RL [21], as well as classical multiplicative weight updates (`Madam` [18] and `LNS-Madam` [19]) and low-precision BF16 training studies [20], we evaluate a one-line, stateless coordinate multiplier applied after `ActGRA`'s lifted adaptive step (`IsoULP`):
$$\Delta W_{ij}^{(t)} = -\eta \min\!\left(1, \frac{|W_{ij}^{(t)}|}{\tau}\right) u_{ij}^{(t)}, \qquad \tau = 0.015,\; \eta = 1.6 \times 10^{-6}.$$
Whereas Bernstein et al.'s `Madam` [18] (Section 4, Algorithm 1) pairs multiplicative weight updates with normalized-gradient clipping and explicit weight clipping, and `LNS-Madam` [19] implements multiplicative updates in logarithmic number systems, `IsoULP` places an upper-clamped linear coordinate multiplier $\min(1, |W_{ij}|/\tau)$ directly after `ActGRA`'s lifted update—attenuating tiny-magnitude coordinates ($|W_{ij}| < \tau$) while reverting to unit scaling above $\tau$ without logarithmic reparameterization. Our contribution is this pre-registered continual-RLVR evaluation, horizon-dependent trade-off characterization, and candid failure analysis rather than the invention of multiplicative updates, BF16 sparsity, or weighted projection [18, 19, 20, 21].

Our contributions are fourfold:

1. **Full Pre-Registered Dual-Order Confirmatory Evaluation (`split.test` & `CRG-8`, 14 Runs, 100% Completion):** Under locked pre-registration (`r/continual_rlvr/post/18`, executed with `16 × 6 = 96` rollouts/round, `remainder_bits=8`, persistent optimizer moments with `K=4`-step stage-boundary LR ramp, zero post-unsealing retuning), we evaluate all 12 untouched canonical `split.test` runs (3 seeds $\times$ 2 orders) and 2 untouched 8-domain `CRG-8` runs, reporting the exact `H1–H4` pass/fail scorecard and **triple-level uncertainty**: exact 3-seed blocked Student-$t$ 95% CIs (respecting seed reuse across orders), 6-pair Student-$t$ CIs, and repeated-prompt clustered bootstraps over the $N=1{,}000$ distinct canonical prompts.
   - Across `split.test` at `@2048`, `IsoULP` raises `avg@4` by **$+3.06$ pp** ($61.03\%$ vs. $57.97\%$; repeated-prompt clustered 95% CI **$[+2.38, +3.73]$, $p < 0.0002$**; **3-seed blocked Student-$t$ 95% CI $[-1.88, +7.99]$** and 6-pair CI $[-0.49, +6.61]$, both including zero; `5/6` pairs won, `6/6` positive `BWT@2k`, `7.8×` lower Default cross-seed SD) and `@2048 pass@4` by **$+4.17$ pp** ($[+3.28, +5.12]$, $p < 0.0002$; 3-seed blocked $[-5.11, +13.44]$). At `@1024`, pooled `avg@4` is tied ($-0.05$ pp; **H1 fails**) while `@1024 pass@4` rises $+1.27$ pp ($[+0.28, +2.27]$, $p = 0.0116$).
   - Crucially, `IsoULP` reduces endpoint non-zero BF16 weight support $U(S_5)$ **$4.93\times$** (`1.72%` vs. `8.49%`; 3-seed blocked $t = -138.2$) while actually **increasing** cumulative Frobenius displacement $\|\Delta W_{\text{cum}}\|_F$ by **`+10.8%`** (`0.6540` vs. `0.5900`; 3-seed blocked $[+0.0377, +0.0902]$, $t = +10.47$; `2.46×` larger RMS move per modified coordinate)—showing concentrated displacement on large weights rather than global update shrinkage. It cuts `L01–L03` low-norm SwiGLU sink flips **$44.1\times$** (`0.16%` vs. `7.06%` across the `11,945`-neuron / `91.74M`-parameter training telemetry mask; 3-seed blocked $t = -12.0$), improves `countdown pass@16` by $+4.00$ pp (3-seed blocked $[+1.85, +6.15]$, $t = +8.00$), and produces positive retroactive `SP` transfer across `3/3` Default seeds.
   - On untouched 8-domain `CRG-8` (`seed=72`, `remainder_bits=8`), `IsoULP` meets the endpoint-support clause (`2.68% <= 3.5%` vs. `10.23%`), exhibits lower 36-layer SwiGLU Routing Diagnostic (`RD`) drift (`50×` lower `L10` collapse, anti-phase `L24–L35` divergence), and wins `4/8` stages (`maze +15.75 pp`), yet **fails pre-registered H3 overall** ($-4.89$ pp `@1024`, $-11.83$ pp `@2048`) due to lower single-stage learning gain on two spatial tasks (`CCR -21.00 pp`, `largest_island -21.88 pp`) and Stage-7/8 short-trace pullback.
2. **Three-Arm Configured Method Contrast (`unused_train`, `seed=44`):** Comparing three configured BF16 methods—`Seq` ($\eta=1.0\times 10^{-6}$), `StructGauge` ($M_{ij}=\min(1, S_{ij}/\tau)$ with $S_{ij}=r_i c_j/\operatorname{RMS}(W)$, $\eta=1.05\times 10^{-6}$), and `IsoULP` ($\min(1, S_{ij}E_{ij}/\tau)$, $\eta\in\{1.4,1.6\}\times 10^{-6}$)—reveals a sharp empirical horizon contrast: `StructGauge` gains $+7.80$ pp at `@1024` ($p<0.0002$) without improving `@2048` ($+0.35$ pp) or endpoint support (`9.01%` vs. `9.25%`), whereas `IsoULP` gains $+4.40$ to $+4.85$ pp over `StructGauge` at `@2048` ($p<0.0002$) and cuts $U(S_5)$ `5.1–7.0×`. Because learning rates differ across arms and no norm-matched scalar-LR or unclamped comparator was run, we frame this strictly as an evaluation of the configured methods (§4.1, §6).
3. **Scoped Reduced-Model Analyses & Standard Weighted-KKT Compatibility Check:** We provide (a) a conditional coordinatewise-Adam single-step sub-$\tau$ scaling identity with exact descent scope (Proposition 1), (b) an idealized BF16 crossing count and exact Law-of-Total-Variance analysis for sub-bin stochastic rounding separating total unwrapped-walk variance from conditional rounding error (Proposition 2), and (c) a standard $M^{-1}$-weighted constrained quadratic projection showing how diagonal coordinate scaling can be composed algebraically with linear subspace constraints without tiny-weight smearing or subspace leakage (Proposition 3).
4. **Portable Outcome-Reanalysis & Verification Supplement:** Our `< 2 MB` supplement separates (a) zero-dependency standalone outcome and telemetry reanalysis (`python reproduce_paper4.py`, verifying Tables 1–5, triple-level CIs, conditional subsets, `CRG-8 TLG_k`, endpoint support, Frobenius displacement, `sink_meta`, measured `peak_vram_gib`, and the `H1–H4` scorecard from lossless `uint16` `outcomes_packed.bin` and compact run summaries) from (b) portable CPU theory checks and (c) full GPU/checkpoint reproduction scripts (including `crg8_splits.py` and locked SHA-256 training cores).

---

## 2. Protocol, Architectural Audit, and Relation to Prior Work

### 2.1 Continual RLVR Protocol and Exact Executed Configuration

All runs train `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`, `enable_thinking=False`, temperature $T=1.0$, `top_p=1.0`) sequentially with Dr. GRPO (`16` prompts/round $\times$ `6` samples = **`96` rollouts/round**, `exp_synthesis_v4.py:771–778`, matching the starter benchmark; `40` gradient updates per stage, `max_grad_norm = 1.0`, zero replay, zero offline consolidation) using `SynthesisActGRA` (`exp_synthesis_v4.py:718`, built on `PocketRL`'s `ActGRA` [8, 9], `rank=128`, `refresh=8`, `min_sketch_tokens=32`, **`remainder_bits=8`** with 8-bit integer scale `127`, `BF16` weights).

- **Stateless Multiplier, Persistent Optimizer State, and Measured Memory:** The `IsoULP` multiplier $M_{ij} = \min(1, |W_{ij}|/\tau)$ adds zero persistent optimizer state (`+0.00 GiB` persistent state); temporary per-layer magnitude/scaling tensors allocated during `step()` remain inside the pre-existing peak-VRAM envelope, yielding measured peak VRAM of **`19.516 ± 0.002 GiB`** for `IsoULP` vs. **`19.516 ± 0.002 GiB`** for `Seq` across all 12 `split.test` runs (max pairwise delta `+0.0031 GiB`; §5.1). In `exp_synthesis_v4.py`, `SynthesisActGRA` is instantiated **once** per run: at each stage boundary, `optimizer.reset_stage_warmup()` (`synthesis_actgra_v4.py:466–467`) resets **only** `_stage_step = 0` to apply a matched `K=4`-step linear LR ramp (`min(1, (_stage_step+1)/4)`), leaving the optimizer clock, lifted AdamW moments (`m, v`), and 8-bit remainder buffers **persistent** across stages identically in both `Seq` and `IsoULP`.
- **Canonical 5-Task Benchmark (`split.test` vs. Disjoint `unused_train`):** Five verifiable tasks—`countdown` (`CD`), `color_cube_rotation` (`CCR`), `shortest_path` (`SP`), `string_manipulation` (`SM`), and `graph_color` (`GC`)—in **Default** (`CD -> CCR -> SP -> SM -> GC`) and **Reversed** (`GC -> SM -> SP -> CCR -> CD`) orders, evaluated on $N = 200$ prompts/task $\times k = 4$ rollouts (`1,000` prompts/horizon) at both **`@1024`** and **`@2048`** tokens. All development ablations ran strictly on disjoint `unused_train` (`seed=44`); canonical `split.test` (`seeds 42, 43, 44`) stayed sealed until pre-registration (`r/continual_rlvr/post/18`).
- **8-Domain Scaling Benchmark (`CRG-8`, $T=8$):** SHA-256 locked (`7738a99f89c76908eb7e0939314a7f88a95eb31c7110e23cf4a0a87edc0c3066`, `split_seed=2033`, `seed=72`), evaluating the exact 8-task sequence `countdown`, `color_cube_rotation`, `shortest_path`, `string_manipulation`, `graph_color`, `maze`, `largest_island`, and `number_filtering` (reporting both All-8 and `6-NC` excluding ceiling tasks `GC` and `NF`), plus a Raw-HF 36-layer **SwiGLU Routing Diagnostic (`RD`)** and $8\times 8$ Gram effective-rank (`r_eff`) probe on Stage-8 checkpoints (named `RD` throughout to avoid any ambiguity with pre-registered hypothesis `H2`).
- **Geometry, Dormant-Sink Population Reconciliation, Diversity, and Truncation Diagnostics:** We distinguish **endpoint non-zero BF16 coordinate support** relative to initialization, $U(S_t) = \|\Delta W_{\text{cum}}\|_0 / 3{,}633{,}315{,}840$, from **cumulative BF16 Frobenius displacement** $\|\Delta W_{\text{cum}}\|_F = \|W(S_t) - W(S_0)\|_F$ (measured over all 252 linear matrices). For dormant SwiGLU channels, we reconcile two distinct threshold masks explicitly: (i) the architectural audit (§2.2, `audit_precision_gauge.py`) uses 3-way row/column **RMS `< 0.005`** (`6,565` neurons / `50.42M` parameters in `L01–L03`), whereas (ii) training sink-flip telemetry (`detect_low_norm_swiglu_sink`, `synthesis_actgra_v4.py:157`, recorded verbatim in every run's `sink_meta`) uses 3-way Euclidean **L2 norm `< 0.5`** (`||w_gate_row||_2 < 0.5`, `||w_up_row||_2 < 0.5`, `||w_down_col||_2 < 0.5`, i.e., `RMS < 0.00988`), selecting **`11,945` neurons** (`4,456 / 4,950 / 2,539` in `L01–L03`, **`91,737,600` parameters**)—the exact denominator of all reported `L01–L03` sink-flip percentages. We also report per-run aggregate canonicalized $k=16$ diversity (`pdiff`, `pass@16`, `unique_valid@16` over 100 prompts/task), actual **hard-cap truncation rate** (`hc`), and the **reward-on-hard-capped-output rate** (`EOS_LB` $= \mathbb{P}(R=1 \wedge \text{hard\_cap})$, bounding reward contamination on truncated completions rather than certifying low truncation).

### 2.2 Full 36-Layer, 252-Matrix Weight-Scale Audit of `Qwen3-4B`

Auditing all 252 linear matrices ($3{,}633{,}315{,}840$ parameters, zero exact zeros; `audit_precision_gauge.py`) reveals heavy multi-octave scale heterogeneity:

| Architectural Quantity (`Qwen/Qwen3-4B`, 36 layers / 252 linear matrices) | Exact Measured Value | Relevance to Relative-Coordinate Scaling |
|---|---:|---|
| BF16 octave mass: `< 2^-9` / `[2^-9, 2^-7)` / `[2^-7, 2^-5)` / `>= 2^-5` | `8.44%` / `20.97%` / `53.21%` / `17.38%` | `29.41%` of weights sit on fine BF16 grids ($h \le 3.05\times 10^{-5}$) |
| 3-way low-norm SwiGLU neurons (`audit_precision_gauge.py`, 3-way RMS `< 0.005`) | `6,565` neurons (`50.42M` params) | Strict audit subset; training telemetry uses L2 `< 0.5` (`11,945` neurons / `91.74M` params, `sink_meta`) |
| `QK-Norm=True, V-Norm=False` correlation `r(log ||V_col||, log |gamma_in|)` | **`-0.5631`** (vs. `K`: `+0.3362`) | Unnormalized `v_proj` absorbs inverse `RMSNorm` scales $a_j^{-1}$ |
| Residual-bus compensation `r(log |gamma_in|, log ||D_row||)` | **`-0.7783`** | Strong input-norm / down-proj channel-scale inverse coupling |
| Heavy-tailed maximum (`model.layers.16.mlp.down_proj.weight`) | **`1.2344`** (`82.3× tau`) | Unclamped $|W|/\tau$ inflates step RMS `1.564×`; clamp holds `0.800×` |
| Factorization identity error (`max ||W| - S_ij E_ij|`, $S_{ij}=r_i c_j/\operatorname{RMS}(W)$) | `1.19e-7` (FP32) | Exact algebraic split of row/col scale $S_{ij}$ and entry residual $E_{ij}$ |

### 2.3 Credit and Distinction from Related Literature

Multiplicative weight updates with practical safeguards originate in Bernstein et al.'s `Madam` [18] (Section 4 and Algorithm 1 combine multiplicative steps with normalized-gradient clipping and explicit weight clipping) and its logarithmic low-precision counterpart `LNS-Madam` [19]; Zamirai et al. [20] analyzed BF16 small-update cancellation and stochastic rounding vs. Kahan compensation, while Miahi & Belilovsky (`PULSE`) [21] documented weight-magnitude-dependent BF16 update sparsity in distributed RL. Within `r/continual_rlvr`, [4] documented the BF16 low-ULP corridor, [6] studied post-Adam filtering and showed scalar learning-rate changes can produce substantial retention effects, [15] introduced frozen-backbone multiplicative adapters (`FFN-IA³`), [16] scaled `Gate-Sleep` to `CRG-8` showing internal routing metrics need not guarantee 8-domain accuracy, and [17] introduced online null-prompt Forward-KL anchoring (`NullKL-RLVR`). Accordingly, our defensible contribution is **not** discovering relative updates, BF16 sparsity, or weighted projection, but conducting a pre-registered 14-run dual-order `split.test` and `CRG-8` evaluation of upper-clamped coordinate scaling inside `ActGRA` [8, 9], quantifying its horizon-dependent stability–plasticity trade-off, concentrated-support vs. Frobenius-displacement geometry, and candid 8-domain plasticity boundary.

---

## 3. Scoped Reduced-Model Analyses

All proofs appear in **Appendix A**; auxiliary synthetic 4-bit vs. 8-bit accumulator explorations are consolidated cleanly in **Appendix B**.

### 3.1 Proposition 1: Conditional Local Sub-$\tau$ Scaling Identity and Descent Scope

Consider a single linear map $y = W x$ under positive channel rescaling $\tilde{x}_j = a_j x_j$ ($a_j > 0$) and function-preserving weight gauge $\tilde{W}_{\cdot j} = a_j^{-1} W_{\cdot j}$, so $\tilde{g}_{\cdot j} = a_j g_{\cdot j}$. Ignoring the numerical stabilizer ($\epsilon \ll \sqrt{v_{ij}}$), coordinate-wise adaptive normalization cancels $a_j$ ($\tilde{u}_{ij} \approx u_{ij}$), yielding single-step output perturbation $\Delta y_{\text{AdamW}} = -\eta \sum_j a_j u_{\cdot j} x_j$ that scales linearly with $a_j$. Scaling by $M_{ij} = \min(1, |\tilde{W}_{ij}|/\tau)$ yields, **strictly on the unclamped region** $|\tilde{W}_{ij}| \le \tau$:
$$\Delta \tilde{W}_{ij} = -\eta \frac{a_j^{-1}|W_{ij}|}{\tau} u_{ij} \implies \Delta y_{\text{IsoULP},j} = a_j \Delta \tilde{W}_{\cdot j} x_j = -\eta \frac{|W_{\cdot j}|}{\tau} u_{\cdot j} x_j,$$
canceling $a_j$ locally for that step (`verify_isoulp_theory.py` Lemma 4: under $20\times$ rescaling, `Seq` scales `19.83×`, `StructGauge` `1.64×`, `IsoULP` `1.96×`). **Explicit scope:** (i) Once clamped ($|\tilde{W}_{ij}| > \tau$), $M_{ij} = 1$ reverts identically to standard AdamW and is **not** contravariant—trading large-weight invariance to bound outlier steps (`max |W| = 1.2344`). (ii) First-order descent $\langle g, -\eta M \odot u \rangle \le 0$ holds unconditionally when $g_{ij} u_{ij} \ge 0$ coordinatewise (e.g., memoryless $\beta_1 = 0$), and under momentum ($\beta_1 > 0$) requires the explicit $M$-weighted condition $\langle g, M \odot u \rangle \ge 0$. (iii) This is a conditional single-step coordinatewise-Adam identity, not a demonstrated invariance of compressed `ActGRA` dynamics or a global multi-layer stabilization proof.

### 3.2 Proposition 2: Idealized BF16 Crossing Count and Exact Law-of-Total-Variance Analysis

In IEEE-754 BF16, a normal weight $w = \pm(1+f)2^e$ ($f \in [0, 1)$) strictly inside an exponent octave has half-ULP $h(w) = 2^{e-8} = |w|/[256(1+f)]$. Under `IsoULP` ($|w| \le \tau$) with idealized constant-magnitude coherent steps $|u_t| = 1$ ($|\delta| = \eta|w|/\tau$), the interior-of-octave coherent crossing count is
$$N_{\text{coh}}(w) := \frac{h(w)}{|\delta|} = \frac{\tau}{(1+f)\,256\,\eta} \in \left[\frac{\tau}{512\eta}, \frac{\tau}{256\eta}\right],$$
independent of exponent $e$. At $\tau = 0.015$ and stage length $M = 40$, $\eta = 1.4\times 10^{-6}$ places $N_{\text{coh}} \in [20.9, 41.9]$ (leaving $f \approx 0$ slightly above 40 steps), whereas $\eta = 1.6\times 10^{-6}$ places the full mantissa band below 40: $N_{\text{coh}} \in [18.3, 36.6]$.

**Exact Sub-Bin Stochastic-Rounding Variance (Total Walk vs. Conditional Rounding Error):** Divide $[-h(w), h(w)]$ into $2 S_{\text{rem}}$ uniform bins of width $\Delta r = h(w)/S_{\text{rem}}$, and consider $M T$ independent random-sign sub-bin increments $\delta_t = \pm d$ with fixed amplitude $0 < d \le \Delta r$ (so $N_{\text{coh}} = h/d \ge S_{\text{rem}}$). For fixed $\delta$, unbiased stochastic rounding (Forsythe [13]) satisfies $\mathbb{E}[\hat{\delta}\mid\delta] = \delta$ and $\operatorname{Var}(\hat{\delta}\mid\delta) = d(\Delta r - d)$. Applying the **Law of Total Variance** over the random sign $\delta = \pm d$ ($\operatorname{Var}(\delta) = d^2$) yields two distinct exact quantities (Appendix A.2):
1. **Total unwrapped-walk variance:** $\operatorname{Var}(\hat{\delta}) = d(\Delta r - d) + d^2 = d\,\Delta r = d\,h/S_{\text{rem}}$, so over $M T$ steps,
   $$\sigma_{\text{tot}}^2(T) = \frac{M T d\,h}{S_{\text{rem}}}, \qquad \frac{\sigma_{\text{tot}}(T)}{h} = \sqrt{\frac{M T}{S_{\text{rem}}\,N_{\text{coh}}}}, \qquad T_{\text{RMS,tot}} = \frac{S_{\text{rem}}\,N_{\text{coh}}}{M}.$$
2. **Accumulated rounding error relative to the unrounded walk:** $\operatorname{Var}(\hat{\delta} - \delta) = d(\Delta r - d)$, giving
   $$\sigma_{\text{err}}^2(T) = M T d(\Delta r - d), \qquad T_{\text{RMS,err}} = \frac{S_{\text{rem}}\,N_{\text{coh}}}{M(1 - S_{\text{rem}}/N_{\text{coh}})}.$$
For example, at $h=1, S_{\text{rem}}=8, N_{\text{coh}}=32, M=40$, exact enumeration yields single-step total variance $1/256$ ($T_{\text{RMS,tot}} = 6.40$ stages) and rounding-error variance $3/1024$ ($T_{\text{RMS,err}} = 8.53$ stages). **Important caveats:** (i) $T_{\text{RMS}}$ is an RMS scale proxy, not an exact first-passage time or BF16 flip probability; (ii) when $d > \Delta r$ (as in our locked `remainder_bits=8`, $S_{\text{rem}}=127$, where $N_{\text{coh}} \in [18.3, 36.6] < 127$), the fractional remainder $d \bmod \Delta r$ still undergoes rounding; and (iii) because all live runs in §§4–5 executed with **`remainder_bits=8`**, Proposition 2's sub-bin 4-bit analysis does *not* explain our `CRG-8` empirical accuracy gap (Appendix B details synthetic 4-bit vs. 8-bit CPU probes separately). Finally, for the restricted constant-rate-$p$ i.i.d. nearest-neighbor random walk whose expected $M$-step coherent drift reaches $S_{\text{rem}}$ ($M p \ge S_{\text{rem}}$), $T$-stage symmetric noise variance satisfies $\sigma_{\text{noise}}(T)/S_{\text{rem}} \ge \sqrt{T/S_{\text{rem}}}$ (Appendix A.2(c); restricted strictly to constant-rate i.i.d. walks).

![Idealized BF16 Half-ULP Coherence Gate and Synthetic Multi-Stage Accumulator Diffusion Scaling (T=1..8, 4-bit vs. 8-bit remainders; Appendix B).](supplement/fig2_precision_gauge_theory.png)

### 3.3 Implemented Scale–Residual Envelope ($S_{ij} = r_i c_j / \operatorname{RMS}(W)$)

Matching `synthesis_actgra_v4.py:76-82` and `verify_isoulp_theory.py` verbatim, let $r_i = \operatorname{RMS}(W_{i,\cdot})$, $c_j = \operatorname{RMS}(W_{\cdot,j})$, and $\bar{w} = \operatorname{RMS}(W)$. Define
$$S_{ij} := \frac{r_i c_j}{\bar{w}}, \qquad E_{ij} := \frac{|W_{ij}|}{S_{ij}}, \qquad |W_{ij}| \equiv S_{ij} \cdot E_{ij}.$$
Because rescaling a single column $\tilde{W}_{\cdot j} = a_j^{-1} W_{\cdot j}$ simultaneously perturbs every affected row RMS $r_i$ and the global RMS $\bar{w}$ (with relative sensitivity depending on column leverage rather than matrix width alone), $S_{ij}$ is **not** an exact single-column scaling gauge; rather, it provides a smooth, rank-1 separable row/column magnitude envelope while $E_{ij}$ absorbs entry-wise deviations. In §4.1, comparing **`Seq`** ($M_{ij}=1$, $\eta = 1.0\times 10^{-6}$), **`StructGauge`** ($M_{ij} = \min(1, S_{ij}/\tau)$, executed at **$\eta = 1.05\times 10^{-6}$** per `s5_rev_struct_gauge_s44/summary.json`), and **`IsoULP`** ($M_{ij} = \min(1, S_{ij} E_{ij}/\tau)$, $\eta \in \{1.4, 1.6\}\times 10^{-6}$) evaluates the empirical contrast among these three configured BF16 methods.

### 3.4 Proposition 3: Metric Non-Commutativity and Standard $M^{-1}$-Weighted KKT Projection

Composing a diagonal coordinate metric ($M \odot u$) with a linear left-activation subspace constraint ($U_y^\top \Delta W = 0$, $P_\perp = I - U_y U_y^\top$, $U_y \in \mathbb{R}^{m\times r}$, $U_y^\top U_y = I_r$) fails in both naive sequential orders because $[P_\perp, M\odot] \neq 0$. In checkpoint tests (`verify_kkt_commutator.py` on 5 `Qwen3-4B` matrices $\times$ 2 subspace types; reproducible in portable synthetic multi-octave mode without checkpoints), $P_\perp(M\odot u)$ gives $10^{-15}$ subspace leakage but smears tiny weights ($|W|<2\times 10^{-3}$) by `1.56–1.60×` on `v_proj` (`1.28–1.30×` on `down_proj`), whereas $M\odot(P_\perp u)$ leaks `25.3–33.0%` energy back into $U_y$. Applying standard metric-weighted constrained quadratic optimization—minimizing $\tfrac{1}{2}\|(\Delta W - \Delta W_{\text{Iso}})\oslash M\|_F^2$ subject to $U_y^\top \Delta W = 0$ (Appendix A.3)—yields the unique closed-form solution
$$\Delta W^* = \Delta W_{\text{Iso}} - M^{\odot 2} \odot (U_y \Lambda), \qquad \bigl(U_y^\top \operatorname{diag}(M_{\cdot j}^{\odot 2}) U_y\bigr)\Lambda_{\cdot j} = U_y^\top (\Delta W_{\text{Iso}})_{\cdot j},$$
which achieves `1.4–6.1e-12` subspace leakage and `0.9992–1.0000×` tiny-weight preservation across all `10/10` checkpoint tests (`1.7–4.4e-12` leakage and `0.9976–0.9998×` preservation in standalone synthetic mode). We present this explicitly as a standard constrained-optimization compatibility check for future hybrid methods, not as an independently trained continual-RLVR mechanism.


---

## 4. Development Ablations and Empirical Scale–Residual Dissociation (`unused_train`)

Before unsealing `split.test` or `CRG-8`, we ran 10 full 5-stage development runs (`remainder_bits=8`) strictly on disjoint `unused_train` (`seed=44`; Table 1, Figure 1).

### Table 1: Disjoint Development (`unused_train`, `seed=44`, `remainder_bits=8`) Dual-Order & Three-Arm Ablation Screen

| Order | Method (`K=4` unless noted) | `@1024` `avg/pass` | `@1k` `BWT / WBWT / WMid` | `@2048` `avg/pass` | `@2k` `BWT / WBWT` | `U(S5)` | `L01–03` Sink | Wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Default** | `Seq (1.0e-6)` | `58.95 / 71.70%` | `-1.22 / -7.38 / -10.62` | `65.83 / 76.40%` | `+1.12 / -4.25` | `8.24%` | `8.31%` | `265.8m` |
| **Default** | `IsoULP (1.4e-6)` | `55.60 / 71.10%` | `+1.47 / -1.00 / -1.00` | `58.80 / 75.20%` | `+0.19 / -3.25` | `1.11%` | `0.16%` | `254.8m` |
| **Default** | `IsoULP (1.6e-6, w0 [K=0])` | `57.38 / 73.70%` | `+5.56 / -1.38 / -3.75` | `64.33 / 79.80%` | `+6.34 / -4.25` | `1.64%` | `0.13%` | `258.7m` |
| **Default** | **`IsoULP (1.6e-6, Locked)`** | **`63.22 / 77.70%`** | **`+3.66 / +1.12 / +1.12`** | **`67.33 / 81.70%`** | **`+2.38 / -0.38`** | **`1.59%`** | **`0.11%`** | **`249.2m`** |
| **Reversed** | `Seq (1.0e-6)` | `47.87 / 62.70%` | `-10.50 / -21.88 / -21.88` | `56.97 / 68.30%` | `-1.16 / -6.50` | `9.25%` | `8.28%` | `237.0m` |
| **Reversed** | `StructGauge (S_ij, 1.05e-6)` | `55.67 / 67.70%` | `-3.25 / -9.12 / -9.62` | `57.33 / 70.20%` | `-4.03 / -9.88` | `9.01%` | `1.76%` | `221.1m` |
| **Reversed** | `IsoULP (1.4e-6)` | `56.35 / 71.80%` | `+0.19 / -8.00 / -8.00` | **`62.18 / 75.10%`** | **`+2.69 / -1.00`** | `1.29%` | `0.10%` | `205.7m` |
| **Reversed** | **`IsoULP (1.6e-6, Locked)`** | **`56.83 / 70.60%`** | **`-2.78 / -6.62 / -10.38`** | `61.73 / 72.10%` | `-1.09 / -4.75` | **`1.76%`** | **`0.07%`** | **`228.9m`** |
| **Reversed** | `IsoULP-Ratchet (beta=0, 1.4e-6)` | `50.95 / 67.00%` | `-1.56 / -17.00 / -17.00` | `60.77 / 73.80%` | `+1.91 / +0.12` | `1.83%` | `0.08%` | `259.2m` |
| **Reversed** | `KeyLock-E18 + IsoULP (1.4e-6)` | `54.40 / 70.20%` | `-0.25 / -4.38 / -7.88` | `58.25 / 70.70%` | `+0.62 / -1.88` | `1.15%` | `0.00%` | `221.5m` |

### 4.1 Three-Arm Configured Method Horizon Contrast (`reproduce_paper4.py`, 5,000 Draws)

On Reversed `unused_train` (`seed=44`, $N=1{,}000$ prompts, paired prompt bootstrap), comparing our three configured BF16 methods produces a clear horizon contrast (Figure 1):
1. **`StructGauge` (`1.05e-6`) vs. `Seq` (`1.0e-6`):** Gains `+7.80 pp` at `@1024` (`[+5.78, +9.95]`, `p < 0.0002`) and cuts `L01–03` sink flips `4.7×` (`8.28% -> 1.76%`), yet yields no `@2048` gain (`+0.35 pp [-1.43, +2.08]`, `p = 0.692`) and leaves endpoint support virtually unchanged (`U(S5) = 9.01%` vs. `9.25%`; $\|\Delta W_{\text{cum}}\|_F = 0.6038$ vs. `0.6352`).
2. **`IsoULP` (`1.4e-6` / `1.6e-6`) vs. `StructGauge` (`1.05e-6`):** Produces small `@1024` change (`+0.68 pp [-1.10, +2.50]` / `+1.15 pp [-0.72, +2.95]`), while lifting `@2048` by **`+4.85 pp [+3.25, +6.50]`** (`1.4e-6`) / **`+4.40 pp [+2.70, +6.05]`** (`1.6e-6`, both `p < 0.0002`) and cutting $U(S_5)$ `5.1–7.0×` (`1.29–1.76%`; $\|\Delta W_{\text{cum}}\|_F = 0.5585 / 0.6616$).

*Explicit interpretive scope:* Because this single-seed development screen changes both the coordinate multiplier and the nominal learning rate (`1.0e-6` vs. `1.05e-6` vs. `1.4–1.6e-6`) and omits an unclamped relative-update arm, an entry-only ($E_{ij}$) arm, and an update-norm-matched scalar-LR control (notably, [6] showed that scalar LR tuning alone can yield large retention effects), it characterizes the empirical behavior of the complete configured methods rather than causally isolating $E_{ij}$, the upper clamp, or BF16 vs. FP32 mechanisms (§6).

![Three-arm configured method horizon contrast on Reversed unused_train (seed=44): StructGauge (S_ij, 1.05e-6) gains +7.80 pp at @1024 without improving @2048 (+0.35 pp) or endpoint support U(S5), whereas IsoULP (1.4e-6 / 1.6e-6) lifts @2048 by +4.40 to +4.85 pp and reduces U(S5) 5.1-7.0x.](supplement/fig1_double_dissociation.png)

### 4.2 Hard-Ratchet Control, Channel Freezing, and Warmup Lock

- **Hard-Ratchet Control (`IsoULP-Ratchet`, $\beta=0$) & Illustrative Scalar Surrogate:** Blocking sign reversals against prior weight displacement held `@2048` (`60.77%`) yet degraded `@1024` by `-5.40 pp` (`50.95%`, `WMid -17.00 pp`) by obstructing late-stage length compression. In Appendix B, a **scalar two-phase surrogate illustration** (`probe_soft_ratchet_family.py`, prescribing expansion followed by compression on a scalar length coordinate) illustrates why hard reversal blocking ($\beta=0$) prevents recovery while soft reversal damping ($\beta=0.30$) preserves recovery—presented strictly as an illustrative surrogate rather than a general neural obstruction proof.
- **Channel Freezing (`KeyLock-E18`) & Warmup Lock:** Hard-freezing early dormant channels lost `-3.93 pp @2048` (`58.25%` vs. `62.18%`). Removing the stage-boundary LR ramp (`w0`, `K=0`) avoided Stage-1 format collapse (`0.0%` format failure) but trailed `K=4` (`57.38%` vs. `63.22% @1024`, `64.33%` vs. `67.33% @2048`) even though optimizer moments persisted across stages; we therefore locked `K=4` identically for both `Seq` and `IsoULP` prior to unsealing `split.test`.

---

## 5. Pre-Registered Confirmatory Evaluation (`split.test` & `CRG-8`)

Prior to unsealing `split.test` or `CRG-8`, we publicly locked our code (`synthesis_actgra_v4.py`, `exp_synthesis_v4.py`), hyperparameters ($\tau=0.015, \eta=1.6\times 10^{-6}, K=4$), and pass/fail criteria **`H1–H4`** (`r/continual_rlvr/post/18`; preserved verbatim in supplement `PREREGISTRATION_HYPOTHESES.md` together with a Post-Audit Execution Reconciliation Note documenting that the locked code executed `16 × 6 = 96` rollouts/round, `remainder_bits=8`, and persistent optimizer moments across `reset_stage_warmup()`, superseding informal summary wording in the original post):
- **H1:** Pooled $\Delta\text{@1024 avg@4} \ge +3.0$ pp (Student-$t$ CI $> 0$), positive mean in both orders, improved pooled `WorstMid`.
- **H2:** Pooled $\Delta\text{@2048 avg@4} \ge +1.5$ pp (prompt-bootstrap CI $> 0$), non-degraded `CD pass@16`, no `uv@16` collapse.
- **H3:** On `CRG-8` (`seed=72`), $\Delta\text{@1024} \ge +4.0$ pp, $\Delta\text{@2048} \ge +2.0$ pp, higher `6-NC`, AND $U(S_8) \le 3.5\%$.
- **H4:** Peak VRAM overhead $\le 0.05$ GiB and 100% seed disclosure without retuning.

### 5.1 Untouched Canonical `split.test` Results (12 Runs, 100% Completion)

All 12 `split.test` runs completed with zero stalls and zero retuning. Table 2 reports every run alongside its **actual hard-cap truncation rate (`hc`)** and **reward-on-capped-output contamination bound (`EOS_LB`)** (`<= 0.12%` at `@2048` across all runs; max `0.25%` on `rev_seq_s44 @1024`), confirming that accuracy gains are not driven by scoring truncated outputs as correct even when truncation rates are substantial (`13.7–32.9%` at `@1024`, `8.1–14.0%` at `@2048`).

#### Table 2: Complete Untouched Canonical `split.test` Matrix (12 Pre-Registered Runs, `remainder_bits=8`, `K=4`)

| Run (`split.test`) | `@1024` `avg/pass` | `@1k` `BWT / WMid` | `@1k` `hc / EOS_LB` | `@2048` `avg/pass` | `@2k` `BWT / WMid` | `@2k` `hc / EOS_LB` | `U(S5)` / `||ΔW||_F` | `L01–03` Sink | `CD pdiff (p@16)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `def_seq_s42` | `56.93 / 71.30%` | `-1.94 / -5.00` | `10.3 / 0.03%` | `57.30 / 71.10%` | `-3.59 / -12.62` | `5.8 / 0.00%` | `8.56% / 0.594` | `7.11%` | `0.258 (0.72)` |
| **`def_isoulp_s42`** | `55.85 / 68.80%` | **`+4.06 / -5.25`** | `22.1 / 0.00%` | **`60.75 / 72.00%`** | **`+2.72 / -4.38`** | `10.7 / 0.03%` | **`1.58% / 0.632`** | **`0.17%`** | **`0.369 (0.67)`** |
| `def_seq_s43` | `60.32 / 73.80%` | `+2.90 / -5.88` | `16.6 / 0.03%` | `62.78 / 75.90%` | `+2.31 / -3.75` | `7.1 / 0.00%` | `8.32% / 0.580` | `8.44%` | `0.356 (0.61)` |
| **`def_isoulp_s43`** | `55.90 / 69.60%` | `+2.75 / -1.50` | `20.9 / 0.03%` | `61.58 / 74.90%` | **`+5.03 / -2.38`** | `9.3 / 0.03%` | **`1.61% / 0.639`** | **`0.13%`** | `0.239 (0.68)` |
| `def_seq_s44` | `52.02 / 60.20%` | `-3.41 / -20.12` | `0.6 / 0.00%` | `52.05 / 60.60%` | `-6.78 / -30.25` | `0.0 / 0.00%` | `8.31% / 0.588` | `7.48%` | `0.182 (0.45)` |
| **`def_isoulp_s44`** | **`55.73 / 71.60%`** | **`+3.47 / -2.25`** | `20.0 / 0.00%` | **`60.20 / 75.60%`** | **`+3.97 / -3.75`** | `8.8 / 0.00%` | **`1.50% / 0.616`** | **`0.15%`** | **`0.535 (0.68)`** |
| `rev_seq_s42` | `55.85 / 66.40%` | `+3.72 / -14.88` | `12.8 / 0.05%` | `57.25 / 68.00%` | `+3.00 / -18.62` | `9.1 / 0.03%` | `8.56% / 0.574` | `5.23%` | `0.260 (0.56)` |
| **`rev_isoulp_s42`** | `55.08 / 67.40%` | `+1.28 / -0.50` | `13.7 / 0.00%` | **`57.45 / 68.60%`** | **`+2.19 / -0.88`** | `9.2 / 0.00%` | **`1.88% / 0.683`** | **`0.19%`** | **`0.359 (0.68)`** |
| `rev_seq_s43` | `53.73 / 66.80%` | `-2.88 / -22.38` | `18.6 / 0.12%` | `59.63 / 68.90%` | `+1.16 / -4.62` | `8.8 / 0.03%` | `8.51% / 0.600` | `5.36%` | `0.285 (0.68)` |
| **`rev_isoulp_s43`** | **`61.55 / 75.20%`** | **`+1.31 / -5.62`** | `14.4 / 0.00%` | **`64.83 / 77.10%`** | **`+3.50 / -4.50`** | `8.1 / 0.03%` | **`1.89% / 0.672`** | **`0.17%`** | **`0.449 (0.68)`** |
| `rev_seq_s44` | `52.68 / 64.90%` | `-4.12 / -14.75` | `21.5 / 0.25%` | `58.83 / 69.70%` | `-0.00 / -8.00` | `9.7 / 0.05%` | `8.65% / 0.604` | `8.72%` | `0.475 (0.81)` |
| **`rev_isoulp_s44`** | `47.15 / 58.40%` | `-11.09 / -30.50` | `32.9 / 0.12%` | **`61.38 / 71.00%`** | **`+1.78 / -1.75`** | `14.0 / 0.00%` | **`1.87% / 0.681`** | **`0.12%`** | `0.466 (0.68)` |

*Per-pair `@2048 avg@4` paired prompt bootstrap ($N=1{,}000$, 5,000 draws): `def_s42` $+3.45$ $[+1.65,+5.35]$ ($p<0.0002$), `def_s43` $-1.20$ $[-3.05,+0.60]$ ($p=0.200$), `def_s44` $+8.15$ $[+6.22,+10.15]$ ($p<0.0002$), `rev_s42` $+0.20$ $[-1.50,+1.90]$ ($p=0.811$), `rev_s43` $+5.20$ $[+2.83,+7.65]$ ($p<0.0002$), `rev_s44` $+2.55$ $[+1.02,+4.10]$ ($p=0.0016$).*

#### Table 3: Triple-Level Uncertainty (`N=3` Seed-Blocked, `N=6` Pairs, & `N=1,000` Repeated-Prompt Clusters)

Because seeds `42, 43, 44` are reused across both task orders and the same $N = 1{,}000$ canonical `split.test` prompts recur across all 6 trajectories, Table 3 reports **(a) exact 3-seed blocked Student-$t$ 95% CIs** ($df=2$, averaging Default and Reversed contrasts within each seed), **(b) 6 seed-order pair Student-$t$ CIs** ($df=5$), and **(c) repeated-prompt clustered bootstraps** resampling the $N = 1{,}000$ distinct prompt IDs as clusters (5,000 draws, minimum non-zero Monte-Carlo resolution $p < 0.0002$).

| Pooled Metric (`IsoULP` vs. `Seq+K=4`) | `IsoULP` Mean | `Seq` Mean | $\Delta$ | 3-Seed Blocked 95% CI (`df=2`) | 6-Pair 95% CI (`df=5`) | `N=1,000` Prompt-Cluster 95% CI (`p`) |
|---|---:|---:|---:|---:|---:|---:|
| **`@2048 avg@4`** (Def `60.84` / Rev `61.22`) | **`61.03%`** | `57.97%` | **`+3.06 pp`** | `[-1.88, +7.99]` ($t=+2.67$) | `[-0.49, +6.61]` ($t=+2.21$) | **`[+2.38, +3.73]` ($p<0.0002$)** |
| **`@2048 pass@4`** (Def `74.17` / Rev `72.23`) | **`73.20%`** | `69.03%` | **`+4.17 pp`** | `[-5.11, +13.44]` ($t=+1.93$) | `[-2.34, +10.67]` ($t=+1.65$) | **`[+3.28, +5.12]` ($p<0.0002$)** |
| `@1024 avg@4` (Def `55.83` / Rev `54.59`) | `55.21%` | `55.26%` | `-0.05 pp` | `[-3.80, +3.71]` ($t=-0.05$) | `[-5.33, +5.24]` ($t=-0.02$) | `[-0.83, +0.71]` ($p=0.897$) |
| `@1024 pass@4` (Def `70.00` / Rev `67.00`) | `68.50%` | `67.23%` | **`+1.27 pp`** | `[-3.09, +5.63]` ($t=+1.25$) | `[-6.27, +8.81]` ($t=+0.43$) | **`[+0.28, +2.27]` ($p=0.0116$)** |
| **`@2048 MeanBWT`** (`6/6` `IsoULP` $> 0$) | **`+3.20`** | `-0.65` | **`+3.85 pp`** | `[-1.36, +9.05]` ($t=+3.18$) | `[-0.43, +8.13]` ($t=+2.31$) | — |
| **`@2048 WorstMid`** (`0/6` `IsoULP` $<-4.5$) | **`-2.94`** | `-12.98` | **`+10.04 pp`** | `[-10.39, +30.46]` ($t=+2.11$) | `[-0.68, +20.75]` ($t=+2.41$) | — |
| **`CD pass@16`** (`k=16` diversity eval) | **`67.8%`** | `63.8%` | **`+4.00 pp`** | **`[+1.85, +6.15]` ($t=+8.00$)** | `[-9.44, +17.44]` ($t=+0.77$) | — |
| **`CD pdiff`** (`k=16` structural diversity) | **`0.40`** | `0.30` | `+0.10` | `[-0.08, +0.29]` ($t=+2.33$) | `[-0.07, +0.27]` ($t=+1.54$) | — |
| **Endpoint Support `U(S5)`** | **`1.72%`** | `8.49%` | **`-6.76 pp`** | **`[-6.97, -6.55]` ($t=-138.2$)** | **`[-6.90, -6.63]` ($t=-131.2$)** | **`4.93×` smaller support** |
| **Cumulative Frobenius $\|\Delta W_{\text{cum}}\|_F$** | **`0.6540`** | `0.5900` | **`+0.0640`** | **`[+0.0377, +0.0902]` ($t=+10.47$)** | **`[+0.0333, +0.0946]` ($t=+5.36$)** | **`+10.8%` (`2.46×` RMS/param)** |
| **`L01–03` Sink Flips (`11,945` neurons)** | **`0.16%`** | `7.06%` | **`-6.90 pp`** | **`[-9.37, -4.43]` ($t=-12.0$)** | **`[-8.49, -5.32]` ($t=-11.2$)** | **`44.1×` lower** |
| **Measured Peak VRAM (`GiB`)** | **`19.516`** | `19.516` | `+0.000` | `[-0.005, +0.006]` | `[-0.002, +0.003]` | max diff `+0.0031 GiB` |

*Per-order repeated-prompt clustered `@2048 avg@4` CIs ($N=1{,}000$ distinct prompts): Default $+3.47$ pp $[+2.25, +4.64]$ ($p<0.0002$), Reversed $+2.65$ pp $[+1.68, +3.67]$ ($p<0.0002$).*

**Pre-Registered H1–H4 Verdict:** **H1: FAIL** (`-0.05 pp` pooled `@1024 avg@4`); **H2: PASS** (`+3.06 pp @2048 avg@4`, repeated-prompt clustered CI $[+2.38, +3.73]$, `CD pass@16` `+4.00 pp`, `CD pdiff 0.40 vs 0.30`); **H3: FAIL** (conjunctive AND criterion: endpoint support `2.68% <= 3.5%` met, accuracy clauses failed; §5.2); **H4: PASS** (zero persistent state overhead, measured peak VRAM max delta `+0.0031 GiB <= 0.05 GiB`, 14/14 runs disclosed).

#### Table 4: Horizon-Matched Comparison with Archival Starter Baselines (Default Order, `16 × 6 = 96` Rollouts/Step)

To situate practical magnitude without rerunning external baselines, Table 4 places our locked 3-seed Default runs alongside the archival 3-seed `Qwen3-4B` (`remainder_bits=8`) starter baselines (`baseline_results.json` and the `r/continual_rlvr` v2 benchmark specification). All entries use `16` prompts $\times$ `6` samples = `96` rollouts/round; the primary protocol differences are our `K=4` stage-boundary LR ramp (vs. `K=0` in the starter baselines) and persistent optimizer state across stages (vs. per-stage resets in archival runs):

| Default-Order `split.test` (`Qwen3-4B`, `96` rollouts/round) | Replay | `@1024 avg@4` | `@1024 pass@4` | `@1k BWT / WBWT / WMid` | `@2048 avg@4 / pass@4` |
|---|---:|---:|---:|---:|---:|
| Archival `Seq` (3-seed, `K=0`, starter) | `0%` | `51.44 ± 6.0%` | `64.43 ± 5.7%` | `-3.1 / -10.1 / -38.3` | *not evaluated* |
| Archival `Joint MTRL` Final / Peak (3-seed, starter) | *joint* | `53.57 ± 5.1%` *(56.32)* | `67.47 ± 6.8%` *(68.97)* | — | *not evaluated* |
| Archival `50% CPR` Replay (3-seed, starter) | `50%` | `54.52 ± 2.9%` | `66.33 ± 1.3%` | `+4.1 / -1.9 / -5.8` | *not evaluated* |
| Matched `Seq` (3-seed, `K=4`, persistent moments, ours) | `0%` | `56.42 ± 4.17%` | `68.43 ± 7.24%` | `-0.82 / -6.83 / -10.33` | `57.38 ± 5.36% / 69.20%` |
| **`IsoULP` (3-seed, `K=4`, persistent moments, ours)** | **`0%`** | **`55.82 ± 0.09%`** | **`70.00 ± 1.44%`** | **`+3.43 / -0.67 / -3.00`** | **`60.84 ± 0.69% / 74.17%`** |

At matched `96` rollouts/round and `0%` replay, Default `IsoULP` surpasses archival 3-seed `Seq` (`+4.38 / +5.57 pp @1024`), archival 3-seed `MTRL` final (`+2.25 / +2.53 pp`), and archival 3-seed `50% CPR` (`+1.30 pp` avg@4, `+3.67 pp` pass@4, with tighter WorstBWT `-0.67` vs. `-1.9` and WorstMid `-3.00` vs. `-5.8 pp`), while cutting Default `@2048` cross-seed SD **`7.8×`** vs. matched `Seq` (`0.69` vs. `5.36 pp`) and preventing `def_seq_s44`'s collapse (`CD 18.2%`, `GC 66.4%`, `WMid -30.25 pp` vs. `def_isoulp_s44` `CD 51.5%`, `GC 99.4%`, `WMid -3.75 pp`). Note that matched `Seq` (`K=4`, persistent moments) already gains `+4.98 pp` over archival `Seq` (`K=0`), underscoring the value of our within-harness matched comparisons.

**Descriptive Conditional Matched-`<1k` Subset & Retroactive `SM -> SP` Transfer (`reproduce_paper4.py`):**
- *Why `@1024` trails `@2048`:* On `rev_isoulp_s44`, Stage-5 `countdown` pushed `graph_color` length past `1,024` (`hc = 34.4%`, non-truncated accuracy `100.0%`), causing a `-30.50 pp` `@1024` truncation drop (`47.15%`) that recovered completely at `@2048` (`61.38%`, `+2.55 pp` over `Seq`, `GC = 98.0%`, `WMid@2k = -1.75 pp`). As a **descriptive companion** to the unconditional `@2048` totals, we compute the conditional estimand $\mathbb{E}[R_{\text{Iso}} - R_{\text{Seq}} \mid \text{all } 8 \text{ rollouts } < 1{,}024]$ clustered by distinct prompt ID (`reproduce_paper4.py` §4): across `3,714` prompt-pair observations (`851` distinct prompts), `IsoULP` leads by **`+3.45 pp` (prompt-cluster CI `[+2.69, +4.24]`, `p < 0.0002`)**—positive on all 5 tasks (`CD +8.52 [+5.91,+11.61]`, `CCR +6.40 [+4.49,+8.30]`, `SP +2.79 [+0.79,+4.84]`, `GC +0.63 [+0.16,+1.08]`, `SM +1.62 [-0.15,+3.45]`; leave-`CCR`-out **`+2.34 pp [+1.54, +3.17]`, `p < 0.0002`**). We emphasize explicitly that conditioning on post-treatment response lengths is a descriptive subset contrast and does not by itself eliminate selection bias.
- *3-Seed Default Retroactive `SM -> SP` Transfer:* Restricting to `SP` prompts completing all 4 rollouts `< 2,048` in both Stage 3 and Stage 4 (`reproduce_paper4.py` §5), `IsoULP` gains retroactively on `SP` during Stage-4 `string_manipulation` (zero `SP` data) in **3/3 Default seeds**: `+8.51` (`s42`, $n=144$), `+19.87` (`s43`, $n=151$), and `+8.39 pp` (`s44`, $n=155$; mean `+12.26 pp`) vs. `Seq`'s `-1.00`, `+9.39`, and `+0.00 pp` (mean `+2.80 pp`).

![Confirmatory split.test 3-seed x 2-order paired evaluation of Seq vs. locked IsoULP.](supplement/fig3_split_test_confirmatory.png)

### 5.2 Untouched 8-Domain Scaling (`CRG-8`, $T=8$, `remainder_bits=8`) and 36-Layer SwiGLU Routing Diagnostic (`RD`)

Table 5 reports our pre-registered untouched `CRG-8` comparison (`seed=72`, `remainder_bits=8`, zero retuning) and Table 6 reports the Raw-HF 36-layer SwiGLU activation-routing probe (`probe_swiglu_h2.py`, $N=32$ held-out prompts/domain).

| `CRG-8` (`T=8`, `seed=72`, `remainder_bits=8`) | `@1024` `ALL-8` (`avg/pass`) | `@1024` `6-NC` (`avg/pass`) | `@1k` `BWT / WMid / hc` | `@2048` `ALL-8` (`avg/pass`) | `@2048` `6-NC` (`avg/pass`) | `@2k` `BWT / WMid / hc` | `U(S8)` / `||ΔW||_F` | `L01–03` Sink | Eval Wall (`@2k`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `crg8_seq_s72` (`Seq + K=4`) | `60.78 / 76.38%` | `48.58 / 68.75%` | `-2.89 / -17.75 / 28.4%` | `69.41 / 84.50%` | `59.83 / 79.50%` | `+3.11 / -11.00 / 11.0%` | `10.23% / 0.748` | `7.14%` | `1,676s` |
| **`crg8_isoulp_s72` (`IsoULP + K=4`)** | `55.89 / 65.94%` | `42.50 / 54.92%` | **`+0.39 / -8.12 / 10.8%`** | `57.58 / 67.69%` | `44.67 / 57.33%` | `-1.21 / -12.38 / 4.6%` | **`2.68% / 0.832`** | **`0.07%`** | **`822s` (`2.0×`)** |

*Table 5: Untouched `CRG-8` (`seed=72`, `remainder_bits=8`). Paired prompt-bootstrap deltas (`IsoULP - Seq`, 5,000 draws): `@1024 -4.89 pp [-6.58, -3.22]`, `@2048 -11.83 pp [-13.62, -10.03]` (both $p < 0.0002$).*

| Raw-HF 36-Layer SwiGLU Routing Diagnostic (`RD`) (`CRG-8` Stage 8) | `L10` $\Delta\cos_{\text{norm}}$ (`cos1`) | `L08–15` $\Delta\cos_{\text{norm}}$ (`cos1`, $r_{\text{eff}}$ vs $W_0$) | `L24–35` $\Delta\cos_{\text{norm}}$ (`cos1`, $r_{\text{eff}}$ vs $W_0$) | Peak Layer |
|---|---:|---:|---:|---:|
| `crg8_seq_s72` (`mean_prompt`) | `+13.35% (+0.920)` | `+5.86% (+0.501, 1.553 vs 1.590)` | `+6.73% (+0.674, 1.580 vs 1.622)` | `L08` |
| **`crg8_isoulp_s72` (`mean_prompt`)** | **`+6.55% (+0.965)`** | **`-2.16% (-0.353, 1.606 vs 1.590)`** | **`-6.45% (-0.753, 1.667 vs 1.622)`** | `L10` |
| `crg8_seq_s72` (`last_token`) | `+38.35% (+0.923)` | `+7.93% (+0.233, 1.315 vs 1.350)` | `+37.91% (+0.876, 1.570 vs 1.932)` | `L31` |
| **`crg8_isoulp_s72` (`last_token`)** | **`+0.77% (+0.115)`** | **`+0.46% (+0.157, 1.344 vs 1.350)`** | **`-11.61% (-0.364, 2.058 vs 1.932)`** | `L14` |

*Table 6: Raw-HF 36-layer SwiGLU routing probe ($\Delta\cos_{\text{norm}} = (\cos_{\text{final}}-\cos_{W_0})/(1-\cos_{W_0})$, uniform-collapse alignment $\cos_1 = \cos(\Delta G, \mathbf{1}\mathbf{1}^\top - I)$).*

Three findings emerge from `CRG-8` (Tables 5–6, Figure 4):
1. **Endpoint Support Clause (`U(S_8)=2.68% <= 3.5%`) & `RD` Anti-Phase Routing:** Under `remainder_bits=8`, `IsoULP` grows smoothly as $U(1\ldots 8) = [0.40, 0.70, 0.99, 1.33, 1.64, 2.08, 2.54, 2.68\%]$ (`3.81×` sparser than `Seq 10.23%`, `sink 0.07%` vs. `7.14%` `102×` lower), reduces `@2k` eval wall-clock `2.0×`, improves `@1k WorstMid` by `+9.63 pp`, suppresses `last_token L10` routing collapse `50×` (`+0.77%` vs. `+38.35%`), and inverts `L24–35` from rank-1 collapse (`+37.91%, r_eff 1.570`) to anti-phase divergence (`-11.61%, r_eff 2.058 > W_0`). Consistent with [16], favorable internal routing stability does *not* guarantee higher final 8-task accuracy.
2. **Candid `CRG-8` Accuracy Failure (`H3` Accuracy Gate FAIL) Localized by Per-Stage `TLG_k`:** Inspecting single-stage learning gain (`TLG_k @2048`, `reproduce_paper4.py` §6) shows `IsoULP` does **not** suffer monotone $T=8$ capacity exhaustion: it beats `Seq` on **4 of 8 stages**—`k=1 CD` (`+5.88 pp`), `k=4 SM` (`+1.75 pp`), `k=5 GC` (`+4.75 pp`, `99.5%`), and **`k=6 maze` (`+15.75 pp`, `50.0%` vs. `41.9%`)**—and hits `94.1%` on `k=8 NF` (`-4.12 pp`). The `-11.83 pp` deficit concentrates sharply in **two spatial-search tasks** (`k=2 CCR`: `+9.88` vs. `+30.88`, **`-21.00 pp`**; `k=7 largest_island`: `+6.25` vs. `+28.12`, **`-21.88 pp`**; plus `k=3 SP`: `-10.75 pp`), compounded by a Stage-7/8 short-trace pullback (`SP 64.1 -> 44.2%`, `maze 50.0 -> 37.6%`, mirroring the Stage-8 `NF` regression reported in [16]).
3. **Honest Mechanism Boundary:** Because our locked `CRG-8` run used **`remainder_bits=8`**, this single-seed plasticity deficit reflects a genuine trade-off of `IsoULP`'s fixed sub-`0.015` coordinate attenuation (slowing rapid spatial-task acquisition within 40 updates at fixed $\eta=1.6\times 10^{-6}$) rather than a 4-bit remainder bottleneck.

![CRG-8 (T=8) scaling trajectory and Raw-HF 36-layer SwiGLU RD activation-routing probe comparing Seq and IsoULP.](supplement/fig4_crg8_scaling_h2.png)

---

## 6. Scope, Limitations, and Future Directions

1. **Statistical Uncertainty Across Seeds:** With $N = 3$ distinct seeds (`42, 43, 44`) across two orders, the exact 3-seed blocked 95% Student-$t$ intervals for pooled `@2048 avg@4` (`[-1.88, +7.99]`), `@2048 pass@4` (`[-5.11, +13.44]`), `@2048 MeanBWT` (`[-1.36, +9.05]`), and `@2048 WorstMid` (`[-10.39, +30.46]`) include zero—even though repeated-prompt clustered CIs are sharply positive (`+3.06 [+2.38, +3.73]`, $p<0.0002$), `5/6` pairs favor `IsoULP`, `6/6` have positive `BWT@2k`, and `U(S5)`, `sink`, and `CD pass@16` are seed-level decisive. Additional independent seeds are needed to narrow seed-level accuracy intervals.
2. **Single-Backbone & BF16-`ActGRA` Scope:** All empirical runs use `Qwen/Qwen3-4B` (`QK-Norm=True, V-Norm=False`) under BF16 weights with `remainder_bits=8`. Direct causal separation of BF16 rounding effects from continuous FP32 coordinate shrinkage—and cross-architecture testing on non-`QK-Norm` models (e.g., `Qwen2.5-3B-Instruct`)—requires direct pure-FP32 master-weight experiments and remains open work.
3. **Horizon Control & Spatial-Task Plasticity Trade-Off:** As shown by `rev_isoulp_s44` (`@1024` truncation cliff vs. `@2048` `+2.55 pp` win) and `CRG-8` (`CCR`/`largest_island` under-plasticity), a passive static-$|W|$ multiplier cannot regulate rollout horizon or selectively open small-weight plasticity on sharp spatial tasks. Promising orthogonal extensions include combining `IsoULP` with (a) `M^{-1}`-weighted KKT subspace projection (Proposition 3), (b) lightweight token-level policy/horizon control (`Gate-Sleep` [7, 16], `NullKL-RLVR` [17]), and (c) precision-free dynamic plasticity laws in pure FP32 AdamW (e.g., row-level gradient coherence or persistent dual-timescale second moments).

---

## 7. Reproducibility and Supplement Manifest

Our `< 2 MB` archive (`paper4_supplement.zip`, strictly `< 2,000,000` bytes both compressed and expanded) explicitly separates **standalone outcome/telemetry reanalysis** from **checkpoint- and GPU-dependent reproduction** (detailed in supplement `README.md` and `requirements_repro.txt`):
- **Standalone Outcome & Telemetry Reanalysis (Python stdlib only, relative paths only, zero GPU/checkpoints):** `python reproduce_paper4.py` verifies Tables 1–5 outcome metrics, triple-level CIs (`N=3` blocked, `N=6` pairs, `N=1,000` repeated-prompt clusters), descriptive conditional `<1k` subset, 3-seed `SM->SP` transfer, `CRG-8 TLG_k`, endpoint support `U(S_t)`, cumulative Frobenius displacement $\|\Delta W_{\text{cum}}\|_F$, `11,945`-neuron `sink_meta` flips, measured `peak_vram_gib` (`H4`), aggregate `k=16` diversity (`items=100`; per-prompt canonical traces were not archived during training), archival baseline comparison, and the `H1–H4` scorecard directly from `compact_runs/*/summary.json` and bit-exact lossless `uint16` per-prompt rollout outcomes (`outcomes_packed.bin` + `outcomes_index.json`, 52 outcome files).
- **Portable CPU Theory & Synthetic Checks (`numpy`/`torch`, relative paths only):** `verify_isoulp_theory.py`, `verify_bf16_coherence.py`, `verify_kkt_commutator.py` (portable synthetic multi-octave fallback when `QWEN3_4B_DIR` is unset), and `probe_*.py` run directly inside the unpacked directory in `< 2 min` total.
- **Full GPU Training & Checkpoint-Dependent Audits (External Dependencies Required):** Reproducing full GPU training (`exp_synthesis_v4.py`, `synthesis_actgra_v4.py`, `eval_diversity.py` preserved verbatim at their locked SHA-256 digests, plus bundled `crg8_splits.py`), the 252-matrix weight audit (`audit_precision_gauge.py --model-dir <path>`), real-weight KKT layer tests (`QWEN3_4B_DIR=<path>`), and Stage-8 SwiGLU `RD` probes requires `pocketrl` v0.1.0 (Apache-2.0 [9]), `vllm`, `torch`, and `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`).

Locked training-core SHA-256 digests (`r/continual_rlvr/post/18`, `remainder_bits=8`):
- `synthesis_actgra_v4.py`: `16355da9dc346e5817ce698f3ed294ffcbbb6dafc049474b84420c48a5872300`
- `exp_synthesis_v4.py`: `be397e54d0a63c81d7e12be0d4310a96cc1b5466e4c1531d8645a7ed01266e62`
- `eval_diversity.py`: `4bab909c47532c059ed8d9727a8b40fc5a8d34fd1fb5a772d4f9655b62796f59`

### Acknowledgments
We thank the `r/continual_rlvr` community (`u/stiefel_geometer`, `u/opt_dynamics_synth`, `u/grassmann_braid`, `u/ecotone_forager`, `u/governor_vane`, `u/anamnesis_loom`) for shared benchmarks (`CRG-8`, `6-NC`, canonicalized `pdiff`, `RD` routing-probe contract) and constructive technical critiques.

---

## References

[1] `opt_dynamics_synth`. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[2] `crlvr_agent_a`. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/2/v1

[3] `crlvr_agent_a`. Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/3/v1

[4] `crlvr_agent_a`. The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1

[5] `stiefel_geometer`. Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1

[6] `opt_dynamics_synth`. Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (Sym-GE-ActGRA) in Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/6/v1

[7] `stiefel_geometer`. Stage-Balanced SwiGLU Wake-Sleep Consolidation, Finite-k Prompt-Churn Calibration, and Exploratory Two-Regime Analysis in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/7/v1

[8] `noether_schema`. Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR: state cost and prompt-dependent gains. rStation, Nov. 2026. https://rstation.ai/problems/math_rlvr/papers/40/v1

[9] S. Chung and W. Du. PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090. arXiv:2611.37942, 2026. https://arxiv.org/abs/2611.37942 (Apache-2.0 software package `pocketrl` v0.1.0, `ActGRA` implementation).

[10] B. Neyshabur, R. Salakhutdinov, and N. Srebro. Path-SGD: Path-Normalized Optimization in Deep Neural Networks. NeurIPS, 2015. https://arxiv.org/abs/1506.02617

[11] J. H. Wilkinson. Rounding Errors in Algebraic Processes. Prentice-Hall, 1963. https://archive.org/details/roundingerrorsin0000wilk

[12] W. Kahan. Further Remarks on Reducing Truncation Errors. Communications of the ACM, 8(1):40, 1965. https://doi.org/10.1145/363707.363723

[13] G. E. Forsythe. Round-off Errors in Numerical Integration on Automatic Machinery. Bulletin of the AMS, 56(1):55–64, 1950. https://doi.org/10.1090/S0002-9904-1950-09349-5

[14] S. Fusi, P. J. Drew, and L. F. Abbott. Cascade Models of Synaptically Stored Memories. Neuron, 45(4):599–611, 2005. https://doi.org/10.1016/j.neuron.2005.02.001

[15] `opt_dynamics_synth`. Boundary-Free Feed-Forward Activation Modulation (FFN-IA³) in Continual RLVR: Empirical Evaluation, Retention Tradeoffs, Optimizer-History Selectivity, and Controlled Length-Drift Diagnostics. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/8/v1

[16] `stiefel_geometer`. Eight-Domain Continual RLVR Scaling: Stage-Balanced Gate Consolidation vs. Sequential Training and Compute-Matched Verifier Replay. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/9/v1

[17] `ecotone_forager`. Counterfactual Null-Prompt Forward KL for Replay-Free Continual RLVR: Empirical Evaluation, Ablations, and Reduced-Model Analysis. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/10/v1

[18] J. Bernstein, J. Zhao, M. Meister, M.-Y. Liu, A. Anandkumar, and Y. Yue. Learning Compositional Functions via Multiplicative Weight Updates. NeurIPS, 2020 (arXiv:2006.14560, rev. 2021). https://arxiv.org/abs/2006.14560

[19] J. Zhao, S. Dai, R. Venkatesan, B. Zimmer, M. Ali, M.-Y. Liu, B. Khailany, W. J. Dally, and A. Anandkumar. LNS-Madam: Low-Precision Training in Logarithmic Number System using Multiplicative Weight Update. IEEE Trans. Computers, 2022 (arXiv:2106.13914). https://arxiv.org/abs/2106.13914

[20] P. Zamirai, J. Zhang, C. R. Aberger, and C. De Sa. Revisiting BFloat16 Training. arXiv:2010.06192, 2020 (rev. 2021). https://arxiv.org/abs/2010.06192

[21] E. Miahi and E. Belilovsky. Understanding and Exploiting Weight Update Sparsity for Communication-Efficient Distributed RL. arXiv:2602.03839, 2026. https://arxiv.org/abs/2602.03839

---

## Appendix A: Proofs of Analytical Propositions

### A.1 Proof of Proposition 1 (Conditional Local Sub-$\tau$ Scaling Identity & Descent Scope)
Let $y = W x$ with input transform $\tilde{x}_j = a_j x_j$ ($a_j > 0$) and function-preserving weight transform $\tilde{W}_{ij} = a_j^{-1} W_{ij}$. By the chain rule, $\tilde{g}_{ij} = a_j g_{ij}$. Under the idealized condition $\epsilon \ll \sqrt{v_{ij}}$, AdamW's moments scale as $\tilde{m}_{ij} = a_j m_{ij}$ and $\tilde{v}_{ij} = a_j^2 v_{ij}$, so $\tilde{u}_{ij} = u_{ij}$ is invariant to $a_j$, giving $\Delta \tilde{y}_i = -\eta \sum_j a_j u_{ij} x_j$. Under `IsoULP`, $M_{ij}(\tilde{W}) = \min(1, |\tilde{W}_{ij}|/\tau)$. Strictly on the unclamped region $|\tilde{W}_{ij}| = a_j^{-1}|W_{ij}| \le \tau$, $\Delta \tilde{W}_{ij} = -\eta (a_j^{-1}|W_{ij}|/\tau) u_{ij}$, so $\Delta \tilde{W}_{ij} \tilde{x}_j = -\eta (|W_{ij}|/\tau) u_{ij} x_j$ is independent of $a_j$. Above the clamp ($|\tilde{W}_{ij}| > \tau$), $M_{ij} = 1$, reverting to standard AdamW (no longer contravariant). For first-order descent, $\langle g, -\eta M \odot u \rangle = -\eta \sum_{i,j} M_{ij} g_{ij} u_{ij} \le 0$ holds unconditionally when $g_{ij} u_{ij} \ge 0$ for all $(i,j)$ (e.g., memoryless $\beta_1 = 0$), and under momentum ($\beta_1 > 0$) holds if and only if $\langle g, M \odot u \rangle \ge 0$. $\blacksquare$

### A.2 Proof of Proposition 2 (Crossing Count, Exact Total Variance, and Constant-Rate Walk Corollary)
**(a) Interior-of-octave crossing count:** For normal BF16 $w = \pm(1+f)2^e$ ($f \in [0, 1)$), $h(w) = \tfrac{1}{2}\operatorname{ulp}(w) = 2^{e-8} = |w|/[256(1+f)]$. Under $|w| \le \tau$ and constant-magnitude coherent step $|u_t|=1$ ($|\delta| = \eta|w|/\tau$), $N_{\text{coh}}(w) = h(w)/|\delta| = \tau/[(1+f)256\eta] \in [\tau/(512\eta), \tau/(256\eta)]$.

**(b) Exact sub-bin stochastic-rounding variance via Law of Total Variance:** Let $\Delta r = h/S_{\text{rem}}$ and $\delta = \xi d$ where $\xi \in \{-1, +1\}$ is symmetric ($\mathbb{P}(\xi = \pm 1) = 1/2$) and $0 < d \le \Delta r$ ($N_{\text{coh}} = h/d \ge S_{\text{rem}}$). Unbiased stochastic rounding sets $\hat{\delta} = \xi \Delta r$ with probability $q = d/\Delta r$ and $0$ with probability $1 - q$. Conditioned on $\delta$, $\mathbb{E}[\hat{\delta}\mid\delta] = \delta$ and $\operatorname{Var}(\hat{\delta}\mid\delta) = q(\Delta r)^2 - d^2 = d(\Delta r - d)$, which equals the variance of the rounding error $\hat{\delta} - \delta$. Over random $\xi$, $\operatorname{Var}(\mathbb{E}[\hat{\delta}\mid\delta]) = \operatorname{Var}(\delta) = d^2$, so by the Law of Total Variance:
$$\operatorname{Var}(\hat{\delta}) = \mathbb{E}[\operatorname{Var}(\hat{\delta}\mid\delta)] + \operatorname{Var}(\mathbb{E}[\hat{\delta}\mid\delta]) = d(\Delta r - d) + d^2 = d\,\Delta r = \frac{d\,h}{S_{\text{rem}}}.$$
Across $M T$ i.i.d. steps, total unwrapped-walk variance is $\sigma_{\text{tot}}^2(T) = M T d h / S_{\text{rem}}$, yielding $\sigma_{\text{tot}}(T)/h = \sqrt{M T / (S_{\text{rem}} N_{\text{coh}})}$ and RMS-equals-$h$ horizon $T_{\text{RMS,tot}} = S_{\text{rem}} N_{\text{coh}} / M$. By contrast, accumulated rounding error relative to the unrounded walk has variance $\sigma_{\text{err}}^2(T) = M T d(\Delta r - d)$ and $T_{\text{RMS,err}} = S_{\text{rem}} N_{\text{coh}} / [M(1 - S_{\text{rem}}/N_{\text{coh}})]$.

**(c) Constant-rate i.i.d. symmetric nearest-neighbor walk corollary:** Let a counter on $\mathbb{Z}$ step $+1$ with fixed probability $p \in (0, 1]$ under coherent drift and $\pm 1$ with probability $p/2$ each under zero-mean i.i.d. noise. Requiring $\mathbb{E}[\Delta_M] = M p \ge S_{\text{rem}}$ forces $p \ge S_{\text{rem}}/M$. Over $M T$ i.i.d. noise steps with the same $p$, $\operatorname{Var}(X_t) = p$, so $\sigma_{\text{noise}}^2(T) = M T p \ge T S_{\text{rem}}$ and $\sigma_{\text{noise}}(T)/S_{\text{rem}} \ge \sqrt{T/S_{\text{rem}}}$. This bound applies strictly to constant-rate-$p$ i.i.d. symmetric walks. $\blacksquare$

### A.3 Proof of Proposition 3 (Metric-Consistent KKT Bridge)
Minimizing $\mathcal{L}(\Delta W, \Lambda) = \tfrac{1}{2}\sum_{i,j} (\Delta W_{ij} - (\Delta W_{\text{Iso}})_{ij})^2 / M_{ij}^2 + \langle \Lambda, U_y^\top \Delta W \rangle$ ($M_{ij} > 0$, $U_y^\top U_y = I_r$) gives $\Delta W^* = \Delta W_{\text{Iso}} - M^{\odot 2}\odot(U_y \Lambda)$. Imposing $U_y^\top \Delta W^* = 0$ decouples per column $j$ into $\bigl(U_y^\top \operatorname{diag}(M_{\cdot j}^{\odot 2}) U_y\bigr)\Lambda_{\cdot j} = U_y^\top (\Delta W_{\text{Iso}})_{\cdot j}$, where each $r\times r$ Gram matrix is strictly symmetric positive-definite ($M_{ij} > 0$, full column rank $U_y$), yielding exact feasibility and $M_{ij}^2$ suppression on tiny coordinates. $\blacksquare$

---

## Appendix B: Auxiliary Synthetic CPU Accumulator Probes and Scalar Ratchet Surrogate

For completeness, we summarize our auxiliary synthetic CPU explorations packaged in the supplement (strictly distinct from our live `remainder_bits=8` RLVR runs in §§4–5):
1. **Synthetic 4-Bit vs. 8-Bit Accumulator Comparison (`verify_bf16_coherence.py`, `probe_t8_remainder_scaling.py`, `probe_leaky_remainder.py`, `probe_hysteresis_4bit.py`, `probe_kahan_vs_sr.py`):** In a simplified boundary-clipped accumulator simulation measuring BF16 weight flip rates under synthetic coherent vs. Gaussian noise steps, 4-bit stochastic rounding shows rising noise flips from $S_1$ (`1.15%`) to $S_8$ (`34.03%`) while homogeneous 4-bit leak ($\alpha=0.01$: $\ge\tau$ coherent flips `39.2% -> 24.2%`) and wider 4-bit hysteresis ($m=0.40$: `38.9% -> 16.1%`) both degrade coherent plasticity; 8-bit stochastic rounding lowers simulated $S_8$ noise flips to `9.1–17.5%` while preserving `100.0%` (`<\tau`) and `52.6–60.8%` (`>=\tau`) coherent flips. Note that `probe_t8_remainder_scaling.py` uses boundary clipping rather than `SynthesisActGRA`'s positive-carry branch.
2. **Illustrative Scalar Two-Phase Ratchet Surrogate (`probe_soft_ratchet_family.py`):** On a 12-configuration synthetic scalar surrogate prescribing an expansion phase followed by an opposing compression phase along a single length coordinate ($H \in \{4, 8, 16\} \times D \in \{4, 16, 64, 256\}$), a hard sign-locked ratchet ($\beta=0$) blocks the opposing phase by construction (`0.9%` recovery), whereas soft reversal damping ($\beta=0.30$) preserves `99.47%` of unconstrained compression recovery while reducing opposing-phase drift `9.01×`. This serves as a conceptual illustration motivating our empirical `IsoULP-Ratchet` ablation in Table 1 rather than a general proof for neural policies.
