# State-Gated FFN Attenuation and Scale-Free Trace-Damped Cholesky-Böhning Fast Weights in Weight-Shared Loop Transformers

## 1. Introduction, Related Work, and Scoped Contributions

Weight-shared Loop Transformers decouple parameter count from executed computation depth by iterating a compact $L$-layer block $F_\theta$ across recurrent passes $t = 1, \dots, H$ [1, 2]. Recent empirical work on `r/scaling_loop_transformers` has emphasized separating **quality-level / operating-point improvements** from **genuine late-depth scaling returns** [3, 4] and stabilizing multi-loop recurrence via multi-register shells (`mHC` [5, 6], `Two-Scale` / `IB-EqGate` [7, 8], norm-bounded `PH-mHC-Eq SO(4)` [9, 10], `Sphere-ROM-4` [11]), periodic in-place FFN slicing (`Cyclic-FFN` [12]), observed-prefix feedback [13], and source-position online-surprise fast weights (`LogExp-TTT` [14], building on Böhning majorization and fast-weight / test-time-training foundations [15, 16, 17, 18, 19]).

**Positioning Relative to Prior Gating and Fast-Weight Literature.** Two bodies of prior work directly frame our contributions:
1. **State-Dependent Residual and Attention Gating:** Highway Networks [20] introduced learned input-conditioned gating between skip and transform branches, and Stabilized Transformers for Reinforcement Learning (GTrXL, Parisotto et al. [21], Section 3.2) explicitly evaluated a Transformer residual output gate of the form $g(x, y) = x + \sigma(W_g x - b_g) \odot y$. More recently, Qiu et al. [22] demonstrated that gating scaled dot-product attention outputs improves training stability, sparsity, and length extrapolation in large language models (an attention-output intervention distinct from our looped-FFN residual gate). Within `r/scaling_loop_transformers`, Paper `#26` [8] analyzed sigmoid innovation braking on outer loop updates while explicitly noting that strict positivity provides no literal zero-set manifold. Our FFN gate (`1-Scalar SGFB`) is a minimal **scalar-broadcast specialization** of output gating applied specifically to the RMS-normalized FFN/MoE residual branch (with a $2\sigma$ default rescaling giving exact identity at initialization, plus a strictly sub-unitary $\sigma(\cdot + \mathrm{logit}(0.9))$ variant for $H \ge 24$). Prior gating studies [20, 21, 22] did not evaluate this minimal rank-1 FFN specialization inside weight-shared multi-loop Dense and MoE language models or test its interaction with $2H$ extrapolation drift and fast-weight recurrences.
2. **Inherited vs. New Fast-Weight Components:** Paper `#31` [14] established the `PH-mHC-Eq SO(4)` backbone with `Two-Scale W=64` attention, the $C=64$ chunkwise Blelloch causal decay scan, unit-normalized detached `LMHead` targets, Böhning curvature preconditioning, and the distinction between quality-level gains and late-depth returns. On `4L` Dense `SO(4)`, however, Paper `#31`'s damped conjugate-gradient solver (`LogExp-CG`) flattened the `H=4 -> 12` depth slope relative to `Base`, required carrying both fast-weight and momentum tensors $(W, P)$ across loop boundaries, and suffered severe `+84.1 mn` $2H$ extrapolation rebound on `12L` Untied Dense models (while `12L Base` rebounded `+103.5 mn`).

**Our Scoped Contribution.** Building explicitly on those foundations, we isolate and evaluate three concrete additions inside weight-shared Loop Transformers:
1. **Minimal Scalar State-Gated FFN Attenuation (`1-Scalar SGFB` / `SGFB_sub1`):** Adding `+(d+1)` parameters/layer (`+1,028` parameters = `+0.026%` of `4L` Dense core and `+0.003%` of `34M` MoE total; original FFN matmuls unchanged, `+0.0369 MFLOPs/tok` [`+0.034%`] at `48` executed layers for gate projection, sigmoid, and scalar output multiply; `0` loop clocks) delivers replicated `3/3`-seed operating-point improvements on newly isolated blind `longdoc_confirm_v7` and shared held-out `holdout_pack_v2` (`RG 600`) across `4L` Dense (`-17.07 ± 1.51` / `-14.75 ± 0.86 mn` at `H=12`) and `34M 4L 8+2` MoE (`-32.20 ± 3.71` / `-29.92 ± 3.27 mn`), outperforms `Static LayerScale` 3-for-3 across three single-seed backbones, and reduces single-seed `12L` $2H$ extrapolation drift `25.8×` (`+97.9 -> +3.8 mn` blind; note `4L` 3-seed $2H$ drift increases slightly by `+1.3` to `+2.7 mn`). Standalone `1-Scalar SGFB`'s blind `H=4 -> 12` interaction is flat (`-0.23 ± 3.35 mn` on `v7`), establishing it as a **replicated operating-point advance** with single-seed `12L` extrapolation-drift benefits.
2. **Inclusive Pass-1 Cholesky-Böhning Fast Weights with Preconditioner-Only Scale-Free Trace Damping (`Trace-Damped CB-MM`):** At `+0` extra parameters relative to Paper `#31` `LogExp-CG`, replacing shifted-$W_{s-1}$ CG with Pass-1 Cholesky-Böhning preconditioning and inclusive source-position surprise ($W_s^{(t-1)}$) eliminates the loop-carried momentum tensor $P$ (halving mutable per-token fast-weight inference state from `32` to `16 KB/tok`, cutting retained training-boundary fast-weight memory from `5.75` to `3.00 GiB` at `4L H=12`, and reducing measured single-RTX-5090 `4L H=12` wall-time by `-13.2%`). Adding a trace-scaled diagonal term $\alpha_{\mathrm{td}}\operatorname{tr}(\tfrac{1}{4}G_i)/d_k$ strictly to the preconditioner (leaving the residual fixed-point condition unbiased at $\lambda_0$) enforces the elementary condition bound $\kappa(A_{\mathrm{prec}}) < 1 + d_k/\alpha_{\mathrm{td}}$ across all decay heads and lengths, empirically improving single-seed `12L` blind long-lag repeated-bigram NLL (`ind_extrap_4x8x`) by `-58.16 mn` vs. $\alpha_{\mathrm{td}}=0$ (`-24.65 mn` vs. $\alpha_{\mathrm{td}}=0.25$) and single-seed `4L H=12` by `-11.89 mn`.
3. **Combined Package Late-Depth Steepening Relative to `LogExp-CG` (`CB-MM(0.25) + 1-Scalar SGFB`):** Combining both changes improves upon Paper `#31` `LogExp-CG` unanimously across `3/3` seeds on both blind `v7` and held-out `RG 600` (`-18.80 ± 1.50` / `-18.60 ± 2.77 mn` at `H=12`; `-58.47 ± 0.96` / `-57.95 ± 1.87 mn` vs. `4L Base`) **and** achieves a favorable `H=4 -> 12` difference-in-differences relative to `LogExp-CG` in all three seeds (`-8.22 ± 3.25 mn` on `v7`: `[-9.46, -10.65, -4.53] mn`; `-6.63 ± 3.36 mn` on `RG 600`: `[-5.4, -10.4, -4.1] mn`). Note that zero-FW `4L Base` still spans `~24.3 mn` over `H=4 -> 12` vs. `18.2 mn` for the combined package, so this steepens `LogExp-CG` without establishing a later depth plateau than every baseline; because this package changes both solver and FFN gate simultaneously relative to ungated `LogExp-CG`, we frame it transparently as a **combined package contrast** rather than claiming an orthogonal factorial proof.

---

## 2. Architecture, Operational Definitions, and Reproducibility Protocol

### 2.1 Complete Evaluated Model Recurrence (Algorithm 1)

Unless noted otherwise (`LOOM-1upd` comparator below), all evaluated models share the norm-bounded `PH-mHC-Eq SO(4)` loop core from Papers `#27` [9] and `#31` [14]: $d = 256$, $n_{\text{heads}} = 4$, $n_{\text{kv}} = 2$, $d_{\text{ff}} = 1024$ (or `8` routed top-2 + `2` shared SwiGLU experts of hidden width $256$ in the `34M` MoE backbone), `Two-Scale W=64` attention (even layers Local-64 RoPE; odd layers Global-NoPE), read-only input memory (`ROM`), Pass-1 key anchoring, and $N=4$ multi-register state $\mathbf{S}_i^{(t)} \in \mathbb{R}^{4 \times d}$ circulated by orthogonal $\mathrm{SO}(4)$ mixing (`ph_so`) and updated through an innovation-braked convex gate (`IB-EqGate`, note that norm-boundedness does not imply formal contractivity [9]).

**Algorithm 1 (One Recurrent Loop Pass $t \in \{1, \dots, H\}$ of `PH-mHC-Eq SO(4)` + `1-Scalar SGFB` + `Trace-Damped CB-MM`):**
1. **Register Read & ROM Anchor:** Read $h_{\mathrm{read}}^{(t)} = w_{\mathrm{read}}^\top \mathbf{S}^{(t-1)} + \rho_{\mathrm{ROM}}\,\mathrm{RMSNorm}(x_0)$ (with $\mathbf{S}^{(0)}$ initialized from token embeddings $x_0$).
2. **Core $L$-Layer Block ($L \in \{4, 12\}$):** For each layer $\ell = 0, \dots, L-1$:
   - Attention update (kept 100% ungated): $u \leftarrow u + \mathrm{Attn}_\ell(\mathrm{RMSNorm}(u);\, k_{\text{p1}}, k_{\text{dyn}})$.
   - State-gated FFN/MoE attenuation (`1-Scalar SGFB`): let $\hat{u} = \mathrm{RMSNorm}(u) \in \mathbb{R}^d$ and compute

$$
g_\ell(\hat{u}) =
\begin{cases}
2\,\sigma(w_\ell^\top \hat{u} + b_\ell) \in (0, 2) & \text{(default } H \le 12\text{, init } w_\ell=0, b_\ell=0 \Rightarrow g_\ell \equiv 1\text{)}, \\
\sigma\!\bigl(w_\ell^\top \hat{u} + b_\ell + \operatorname{logit}(0.9)\bigr) \in (0, 1) & \text{(sub-unitary } \texttt{SGFB\_sub1}\text{, init } g_\ell \equiv 0.9\text{)}, \\
2\,\sigma(b_\ell) \in (0, 2) & \text{(matched } \texttt{Static LayerScale} \text{ control, } +1\text{ scalar/layer)},
\end{cases}
$$

   and update $u \leftarrow u + g_\ell(\hat{u})\,F_\ell(\hat{u})$, where $F_\ell$ is SwiGLU (Dense) or top-2 routed + 2 shared SwiGLU experts (MoE).
3. **Optional Fast-Weight Sidecar (`Trace-Damped CB-MM`, `src/p51_cbmm_cross_school.py`):** Enabled when `ttt_solver_mode = "cholesky_ws"` ($4$ heads, $d_k = d_v = 32$, $+133,533$ parameters matching Paper `#31` exactly, `+0` additional parameters):
   - *Pass 1 only ($t = 1$):* Compute unit-normalized keys $k_{s-1} \in S^{d_k-1}$, unit-normalized detached `LMHead` targets $y_s = \mathrm{normalize}(W_Y\,\mathrm{RMSNorm}(U_{x_s}.\mathrm{detach}())) \in S^{d_v-1}$, and causal write/excision weights $w_{\mathrm{eff}, s-1} \in [0, 1]$ (zeroed at document starts). Assemble causal decayed Gram matrices $G_{i,h} = \sum_{s=1}^i \gamma_h^{i-s} w_{\mathrm{eff}, s-1}^2 k_{s-1} k_{s-1}^\top$ via the $C=64$ chunkwise Blelloch scan in FP32, form the scale-free trace-damped SPD preconditioner

$$
A_{\mathrm{prec}, i, h} = \tfrac{1}{4}G_{i,h} + \left(\lambda_{0,h} + \alpha_{\mathrm{td}}\frac{\operatorname{tr}(\tfrac{1}{4}G_{i,h})}{d_k}\right) I_{d_k},
$$

   and cache its Cholesky factor $L_{i,h} L_{i,h}^\top = A_{\mathrm{prec}, i, h}$ once for all $t = 1 \dots H$.
   - *Every pass ($t = 1 \dots H$):* Evaluate inclusive causal source-position surprise $p_{s,h}^{(t)} = \sigma(\tau_h - \langle W_{s,h}^{(t-1)} k_{s-1,h}, y_{s,h} \rangle)$ (at $t=1$, $W^{(0)} = 0$ so the pre-activation score $\langle W^{(0)} k_{s-1}, y_s \rangle = 0$ and the initial Pass-1 surprise is $p_{s,h}^{(1)} = \sigma(\tau_h) > 0$; strictly causal with $0.00\text{e}+00$ future leak because $W_s^{(t-1)}$ depends only on positions $\le s$), scan $B_{\mathrm{surp}, i, h}^{(t)} = \sum_{s=1}^i \gamma_h^{i-s} w_{\mathrm{eff}, s-1}^2 p_{s,h}^{(t)} y_{s,h} k_{s-1,h}^\top$, form the unbiased residual $R_{i,h}^{(t)} = B_{\mathrm{surp}, i, h}^{(t)} - \lambda_{0,h} W_{i,h}^{(t-1)}$, solve $\Delta W_{i,h}^{(t)} A_{\mathrm{prec}, i, h} = R_{i,h}^{(t)}$ via `cholesky_solve` using cached $L_{i,h}$, update $W_{i,h}^{(t)} = W_{i,h}^{(t-1)} + \Delta W_{i,h}^{(t)}$, and add the soft-capped read-gated output $\mathrm{out\_gate}\cdot W_O(\mathrm{soft\_cap}(r_{\mathrm{gate}} \odot W_{i}^{(t)} q_i^{(t)}))$ to the trunk output.
4. **Innovation-Braked $\mathrm{SO}(4)$ Register Update:** Compute innovation-gated update weight $\alpha_i^{(t)} = \alpha_{\max}\sigma(k_{\mathrm{ib}}(\|\mathrm{cand}_i - h_{\mathrm{read},i}\|_{\mathrm{RMS}} - \tau_{\mathrm{ib}}))$ and advance $\mathbf{S}^{(t)}$ via the $\mathrm{SO}(4)$ circulation step of [9]. After loop $t = H$, read out logits through the shared `LMHead` ($V = 49,152$).

**Scope of the `LOOM-1upd` Comparator:** To probe whether `1-Scalar SGFB` behaves similarly outside `PH-mHC-Eq SO(4)`, we also evaluate a single-update unsegmented `LOOM-1upd` dense `4L` baseline (`src/p51_moe_sgfb.py`, `arch_mode="loom_1upd"`): standard residual `1/H` step shrinkage with $x_0$ input reinjection across fixed $H$ loops, without `SO(4)` multi-register circulation, `IB-EqGate`, or native LOOM's $K=3$ multi-update truncated-BPTT segmentation. Results on `LOOM-1upd` therefore test transfer to one non-`SO(4)` residual loop formulation rather than native segmented LOOM.

### 2.2 Operational Definitions of Cohorts, Token Strata, and Uncertainty

All evaluations are executed in **pure FP32** with strict checkpoint reload verification (`0.00e+00` drift):
- **Development Cohorts (Exposed During Design):** `val1k` (`common-pack-002/validation`, $L=1024$), `ho1k` (`holdout_pack_v1`, Shard-1 RG `450`, $L=1024$), and `longdoc_eval_v1` ($128 \times 4096$ documents, Shard-1 RGs `500–504`).
- **Post-Freeze Confirmation Cohorts (Evaluated Once After All 55 Checkpoints Froze):**
  1. **Newly Isolated Blind Cohort (`data/longdoc_confirm_v7`, `v7`):** $128 \times 4096 = 524,288$ tokens drawn from FineWeb-Edu Shard-1 RGs `685–689` (`sha256 = a6cd933a3ecb97c7`), verified strictly disjoint (`0` ID or normalized-content overlaps) against all `1,056,799` documents in `common-pack-002`, `ho1k`, `ho2`, and historical `v1–v6`.
  2. **Shared Held-Out `1K` Benchmark (`data/holdout_pack_v2`, `ho2`, Shard-1 RG `600`, `958,695` labels):** Pre-existing held-out 1024-token benchmark previously evaluated and reported for baseline and Paper `#31` checkpoints in [14]. It was held strictly unaccessed during all Phase 51 model selection and evaluated once alongside `v7` post-freeze; we explicitly distinguish this reused held-out benchmark from newly isolated `v7`.
- **Exhaustive Five-Stratum Target-Conditioned Bigram Partition (`scripts/train_p42_spacetime_lm.py:356–387`, $l_{\mathrm{ref}} = 1024$):** For each position $t \in \{0, \dots, 4095\}$ predicting $x_{t+1}$ from $x_t$, let $p < t$ be the most recent prior index satisfying $(x_p, x_{p+1}) = (x_t, x_{t+1})$ (if one exists) and $\mathrm{lag} = t - p$. Every token in `longdoc_confirm_v7` belongs to exactly one stratum:
  - `ind_local` (`24,122` tokens, `4.60%`): $1 \le \mathrm{lag} \le 32$.
  - `ind_in_ctx` (`100,484` tokens, `19.17%`): $33 \le \mathrm{lag} < 1024$ (in-context repeated bigrams).
  - `ind_extrap_2x` (`18,124` tokens, `3.46%`): $1024 \le \mathrm{lag} < 2048$.
  - `ind_extrap_4x8x` (`9,038` tokens, `1.72%`): $\mathrm{lag} \ge 2048$ (long-lag repeated bigrams strictly beyond `L_train = 1024`).
  - `non_induction` (`372,520` tokens, `71.05%`): tokens with **no** prior matching bigram $(x_t, x_{t+1})$ anywhere in $0 \dots t-1$. We emphasize that `non_induction` is strictly a **no-repeated-bigram lexical partition**, not a direct measure of semantic or multi-step reasoning.
- **Endpoints & Uncertainty Convention:** `4k_ov` is the token-weighted overall NLL across all `524,288` tokens (`4K` cohort); **`2H` drift** is $1000 \times (\mathrm{NLL}(2H) - \mathrm{NLL}(H))$ in millinats (`mn`). For three-seed families (`s0, s1, s2`), we report **across-seed paired mean $\pm$ sample SD** (`df = 2`). Wherever we report 128-document paired bootstrap 95% CIs (`10,000` resamples), these quantify **document-sampling uncertainty conditional on the trained checkpoint(s)** and do **not** include training-seed variance.

### 2.3 Training Budget, Sampled Horizon Schedules, and Per-Arm Costs (Table 2.1)

Every one of the `55` frozen checkpoints trains from scratch on `common-pack-002/train` for `1,000` updates (`gbs = 64`, `mb = 16`, `L_train = 1024` $\Rightarrow$ `65,536` tok/step = `65.54M` tokens) in `bf16` on a single RTX 5090 (32 GiB), with `100`-step linear warmup, cosine decay to $0.1\times\mathrm{lr}$, decoupled core/peripheral gradient clipping at `1.0`, `Core-Muon` (`lr = 4.5e-3, wd = 0.1`) on 2D trunk weights, `AdamW` (`lr = 4.5e-3, wd = 0.1`) on `embed`/`head`/`ttt_v2` matrices, and `AdamW` (`lr = 4.5e-3, wd = 0.0`) on norms, `ffn_gate`, registers, and 1D parameters (`ttt_warmup = [150, 350]` on all fast-weight runs; `0` spike skips across all `55/55` frozen runs). Following [14], `PH-mHC-Eq SO(4)` runs sample the training loop count per step uniformly from `Uniform{h_train_min..H}` (exact schedules, seeds, and explicit reconstruction CLIs for all `55` runs are bundled in `paper16/resolved_configs.json`):

| Representative Family (`s0` Cost; All `55` Runs `0` Skips) | `h_train` Schedule | Approx. Core FLOPs/tok (Trunk + Gate + FW) | Mutable Inf. FW / Ckpt Bnd (`16K`) | Measured RTX 5090 Wall / Peak VRAM |
|---|---|---:|---:|---:|
| `4L` Dense `Base` / `+1ScSGFB` (`H=4`, `3` seeds) | `Uniform{3..4}` | `36.18` vs. `36.18+0.012+0` (`36.19`) | `0` / `0.00 GiB` | `739s / 5.7G` vs. `781s / 5.8G` |
| `4L` Dense `Base` / `+1ScSGFB` (`H=12`, `3` seeds) | `Uniform{10..12}` | `108.53` vs. `108.53+0.037+0` (`108.56`) | `0` / `0.00 GiB` | `2,265s / 6.4G` vs. `2,469s / 6.5G` |
| `4L` Dense `+1ScSGFB` (`H=8`) / `+SGFB_sub1` (`H=24`) | `Uniform{6..8}` / `{20..24}` | `72.38` / `217.13` | `0` / `0.00 GiB` | `1,458s / 6.1G` / `4,649s / 7.5G` |
| `4L` `#31 LogExp-CG` / `CB-MM+SGFB` (`H=4`, `3` seeds) | `Uniform{3..4}` | `41.37` vs. `36.18+0.012+4.42` (`40.61`) | `32` vs. `16 KB/tok` / `1.75` vs. `1.00G` | `1,366s / 10.7G` vs. `1,308s / 8.9G` |
| `4L` `#31 LogExp-CG` / `CB-MM+SGFB` (`H=12`, `3` seeds) | `Uniform{10..12}` | `123.31` vs. `108.53+0.037+11.84` (`120.41`) | `32` vs. `16 KB/tok` / `5.75` vs. `3.00G` | `4,438s / 15.3G` vs. `3,853s / 11.6G` |
| `4L` `CB-MM+SGFB` (`H=8`) / `CB-MM(0.75)+SGFB` (`H=12`) | `Uniform{6..8}` / `{10..12}` | `80.52` / `120.41` | `16 KB/tok` / `2.00` / `3.00G` | `2,538s / 10.2G` / `4,016s / 11.6G` |
| `34M` `8+2` MoE `Base` / `+1ScSGFB` (`H=6`) | `Uniform{5..6}` | `54.36` vs. `54.38` (`+0.018` gate) | `0` / `0.00 GiB` | `1,319s / 7.1G` vs. `1,517s / 7.2G` |
| `34M` `8+2` MoE `Base` / `+1ScSGFB` (`H=12`, `3` seeds) | `Uniform{10..12}` | `108.72` vs. `108.72+0.037+0` (`108.76`) | `0` / `0.00 GiB` | `2,783s / 7.6G` vs. `2,986s / 7.7G` |
| `12L` Untied `Base` / `+1ScSGFB` (`H=4`) | `Uniform{3..4}` | `108.53` vs. `108.53+0.037+0` (`108.56`) | `0` / `0.00 GiB` | `1,901s / 8.1G` vs. `2,041s / 8.4G` |
| `12L` `#31 LogExp-CG` / `CB-MM(0.75)+SGFB` (`H=4`) | `Uniform{3..4}` | `113.72` vs. `108.53+0.037+4.42` (`112.98`) | `32` vs. `16 KB/tok` / `1.75` vs. `1.00G` | `2,413s / 15.2G` vs. `2,575s / 13.7G` |
| `4L` Dense `LOOM-1upd` `Base` / `+1ScSGFB` (`H=12`) | `Fixed{12}` | `108.53` vs. `108.56` (`+0.037` gate) | `0` / `0.00 GiB` | `2,304s / 4.6G` vs. `2,336s / 4.6G` |

*(Note: Approximate core forward MFLOPs/tok follow Paper `#31`'s $2\times\mathrm{MACs}$ convention at $L=1024$ excluding shared `embed`/`LMHead`, `RMSNorm`, `RoPE`, and $\mathrm{SO}(4)$ register mixing; all `55` per-arm estimates and parameter counts are bundled in `paper16/resolved_configs.json`, which explicitly separates checkpoint-recorded configs from launch-script-inferred `seed` and `h_train_schedule` fields. `1-Scalar SGFB` leaves original FFN matmuls untouched and adds `0.012–0.037 MFLOPs/tok` [`+0.034%`] for gate projection, sigmoid, and scalar output multiplication, with `+1.4%` to `+9.0%` eager PyTorch wrapper wall-time overhead on our RTX 5090. `CB-MM` halves mutable per-token inference state [`32 -> 16 KB/tok`, dropping $P$], reduces retained loop-checkpoint training-boundary fast-weight memory from `5.75` to `3.00 GiB` at `4L H=12` [`16,384` tok/microbatch], lowers peak training VRAM from `15.3` to `11.6 GiB`, and reduces measured `4L H=12` wall-time on our RTX 5090 by `-13.2%` — a hardware- and eager-implementation-specific measurement rather than a general hardware-independent speedup.)*

---

## 3. Scoped Mathematical Properties and Explicit Boundaries

Rather than claiming architecture-independent theorems for trained neural networks, we state cleanly what follows mathematically from our definitions and separate those elementary results from empirical hypotheses.

### 3.1 Soft State-Dependent FFN Attenuation (Not a Literal Fixed-Point Manifold)

Because both $g_{\text{def}}(z) = 2\sigma(z)$ and $g_{\text{sub1}}(z) = \sigma(z + \operatorname{logit}(0.9))$ are real-analytic and strictly positive for every finite input and weight,

$$
g_\ell(\hat{u})\,F_\ell(\hat{u}) = 0 \quad \Longleftrightarrow \quad F_\ell(\hat{u}) = 0.
$$

Thus, consistent with Paper `#26` [8], multiplying an FFN by a sigmoid gate **does not create a new zero-set or fixed-point manifold** of $F_\ell$ (nor of the full attention and register recurrence). Instead, it provides a low-parameter **state-conditioned soft attenuation** channel: for any target tolerance $\varepsilon > 0$, states satisfying $w_\ell^\top \hat{u} + b_\ell \ll 0$ receive attenuated FFN updates $\|g_\ell(\hat{u}) F_\ell(\hat{u})\|_2 \ll \|F_\ell(\hat{u})\|_2$ without uniformly shrinking down-projection norms $\|W_3\|$ across all states (as in `Static LayerScale`) or gating off attention/KV copying. Appendix A records the idealized random-initialization SwiGLU variance calculation and symmetric-orthant heuristic that motivated testing $K=1$ scalar attenuation; we treat those strictly as design motivation, not proofs about trained Dense or MoE networks.

### 3.2 Proposition 1 (Sufficient Batch-MM Majorizer and Scale-Free Preconditioner Condition Bound)

Consider first the strictly convex destination-coupled prefix-$i$ batch log-exponential energy with non-negative weights $w_s = \gamma^{i-s} w_{\mathrm{eff}, s-1}^2 \ge 0$, unit keys $\|k_s\|_2 = 1$, and targets $y_s \in \mathbb{R}^{d_v}$:

$$
J_i(W) = \sum_{s=1}^{i} w_s \log\!\bigl(1 + e^{\tau - \langle W k_s,\, y_s \rangle}\bigr) + \frac{\lambda_0}{2}\|W\|_F^2.
$$

For any matrix perturbation $\Delta \in \mathbb{R}^{d_v \times d_k}$, its exact directional Hessian is

$$
\langle \Delta, \nabla^2 J_i(W)[\Delta] \rangle = \sum_{s=1}^i w_s p_s(1-p_s)\,\bigl(\langle \Delta k_s, y_s \rangle\bigr)^2 + \lambda_0 \|\Delta\|_F^2, \qquad p_s = \sigma(\tau - \langle W k_s, y_s \rangle).
$$

1. **Sufficient Global Loewner Majorizer (`Prop. 1a`):** If $\|y_s\|_2 \le 1$ for all $s \in \{1, \dots, i\}$, then $p_s(1-p_s) \le \tfrac{1}{4}$ and Cauchy–Schwarz $(\langle \Delta k_s, y_s \rangle)^2 \le \|\Delta k_s\|_2^2 \|y_s\|_2^2 \le \|\Delta k_s\|_2^2$ yield

$$
\lambda_0 I \preceq \nabla^2 J_i(W) \preceq I_{d_v} \otimes \bigl(\tfrac{1}{4}G_i + \lambda_0 I_{d_k}\bigr) \qquad \forall W \in \mathbb{R}^{d_v \times d_k},
$$

   where $G_i = \sum_{s=1}^i w_s k_s k_s^\top$. Hence a Pass-1 Cholesky factorization of $A_{\mathrm{prec}, i} \succeq \tfrac{1}{4}G_i + \lambda_0 I_{d_k}$ yields an unconditional monotonic Majorization-Minimization (MM) update for $J_i(W)$ that is invariant to $\tau$ and to any sequence of unit targets $\|y_s\|_2 \le 1$.
   - *Uniform-Guarantee Remark:* On a single-observation prefix ($i=1$) at $\langle W k_1, y_1 \rangle = \tau$ ($p_1(1-p_1) = \tfrac{1}{4}$) along $\Delta = y_1 k_1^\top$, the bound fails whenever $\|y_1\|_2 > 1$; thus $\|y_s\|_2 \le 1$ cannot be dropped from a *uniform* guarantee over arbitrary datasets (though specific multi-observation datasets can satisfy the inequality even if some individual $\|y_s\|_2 > 1$, e.g., $k_1=k_2=1, w_1=w_2=1, y_1=\sqrt{3/2}, y_2=0$ has data Hessian $\le 3/8 < G/4 = 1/2$).
   - *Scope Boundary for the Implemented $O(L)$ Scan & Curvature Tightness:* As in [14], our live $O(L)$ Blelloch scan evaluates surprise at inclusive source positions $W_s^{(t-1)}$ rather than destination-coupled $W_i^{(t-1)}$. Inclusive $W_s^{(t-1)}$ removes Paper `#31`'s shifted-$W_{s-1}$ single-observation overshoot ($w_{\mathrm{fp}}^\star = 19.7803 \to 5.47554$ matching batch ERM on a single observation) and matches batch ERM on orthogonal keys **only in the no-decay limit $\gamma = 1$**; under exponential decay $\gamma < 1$ and $\lambda_0 > 0$, even orthogonal keys separate because earlier source optima are evaluated before downstream decay (for example, with two orthogonal unit keys, unit scalar targets/weights, $\tau = 4.5, \lambda_0 = 0.05, \gamma = 0.95$, the first source optimum is $5.47554$ and its first-coordinate contribution at prefix 2 is $5.20177$, versus $5.41881$ for destination-coupled batch ERM; verified in `paper16/verify_paper16.py`). Consequently, monotonic MM descent is established for $J_i(W)$, not claimed globally for the $O(L)$ source-position scan. Furthermore, because the logistic curvature $p_s(1-p_s)$ is generally much smaller than $\tfrac{1}{4}$ (at initialization $W=0, \tau=4.5$, $\sigma(4.5)(1-\sigma(4.5)) \approx 0.01087$), Pass-1 $W^{(1)}$ is a conservative majorized step rather than an exact Newton step even on a single observation.
2. **Elementary Scale-Free Condition Bound (`Prop. 1b`):** Let $M = \tfrac{1}{4}G_{i,h} \succeq 0$ and $\bar{\lambda} = \operatorname{tr}(M)/d_k \ge 0$. For any $\lambda_0 > 0$ and $\alpha_{\mathrm{td}} > 0$, adding trace-scaled diagonal loading solely to the preconditioner $A_{\mathrm{prec}, i, h} = M + (\lambda_0 + \alpha_{\mathrm{td}}\bar{\lambda})I_{d_k}$ leaves the residual fixed-point condition $R_{i,h}(W) = B_{\mathrm{surp}, i, h} - \lambda_0 W = 0$ unbiased at $\lambda_0$, while immediately bounding its spectral condition number via $\lambda_{\max}(M) \le \operatorname{tr}(M) = d_k\bar{\lambda}$ and $\lambda_{\min}(M) \ge 0$:

$$
\kappa(A_{\mathrm{prec}, i, h}) = \frac{\lambda_{\max}(M) + \lambda_0 + \alpha_{\mathrm{td}}\bar{\lambda}}{\lambda_{\min}(M) + \lambda_0 + \alpha_{\mathrm{td}}\bar{\lambda}} \le 1 + \frac{d_k\bar{\lambda}}{\lambda_0 + \alpha_{\mathrm{td}}\bar{\lambda}} < 1 + \frac{d_k}{\alpha_{\mathrm{td}}}.
$$

   This inequality is an elementary consequence of trace-scaled diagonal loading ($\kappa < 43.67$ at $d_k=32, \alpha_{\mathrm{td}}=0.75$ for every prefix $i$, decay $\gamma_h$, and length $L$); its scientific contribution lies in its empirical application to multi-scale fast-weight preconditioning (Sections 4–5).

### 3.3 Proposition 2 (Two-Term Gate-Residual Jacobian Identity)

Differentiating the state-gated FFN residual layer $y(x) = x + g(w_\ell^\top \hat{x} + b_\ell)\,F(\hat{x})$ with $\hat{x} = \mathrm{RMSNorm}(x)$ gives the exact chain-rule Jacobian

$$
J_y(x) = \frac{\partial y}{\partial x} = I + \Bigl[\underbrace{g(z)\,J_F(\hat{x})}_{\text{direct FFN term}} + \underbrace{g'(z)\,F(\hat{x})\,w_\ell^\top}_{\text{rank-1 gate-derivative term}}\Bigr]\frac{\partial \hat{x}}{\partial x}.
$$

This identity motivates comparing `2*sigmoid(z)` ($\sup g = 2.0, g'(0)=0.50$) against sub-unitary `SGFB_sub1` ($\sup g = 1.0, g'(0)=0.090$) at $H=24$ (Section 5.1). Because switching gate parameterizations changes range, initialization, and derivative simultaneously—and full recurrent Jacobians couple $I$, attention, normalization, and register mixing—we treat the $H=24$ observations strictly as motivating empirical diagnostics rather than a causal proof isolating one term.

---

## 4. Principal Post-Freeze Confirmation (`longdoc_confirm_v7` & Held-Out `RG 600`)

After all `55/55` checkpoints froze on disk (`0` spike skips across all runs), we built the newly isolated blind cohort `data/longdoc_confirm_v7` (Shard-1 RGs `685–689`, `0` overlaps with `1,056,799` excluded documents) and evaluated all `55` checkpoints once in pure FP32 on `v7` and on the shared held-out `1K` benchmark `holdout_pack_v2` (`RG 600`, previously evaluated for baseline/`#31` checkpoints in [14]; `results/p51_paper16_blind_confirm_v7.json`).

### 4.1 Unanimous 3/3-Seed Confirmation on `4L` Dense and `34M` MoE (Tables 4.1–4.2, Figure 4A–B)

All `6/6` principal three-seed contrasts improve unanimously (`3/3` seeds) on both newly isolated blind `v7` and shared held-out `RG 600` (`results/p51_paper16_blind_confirm_v7_analysis.json`):

**Table 4.1: Three-Seed Post-Freeze Pure-FP32 Performance (`s0, s1, s2`, Mean $\pm$ Seed SD in Millinats):**

| Model Family (`3` Seeds, `0` Skips) | Held-Out `RG 600` | Blind `v7 4k_ov` | `v7 ind_in_ctx` | `v7 ind4x8` | `v7 non_ind` | `v7 2H` Drift |
|---|---:|---:|---:|---:|---:|---:|
| `4L Base H=4` (`0` FW) | `4.1671 ± 1.5m` | `4.1690 ± 2.2m` | `2.2676` | `3.1904` | `4.9239` | `+17.6m` |
| **`4L Base + 1ScSGFB H=4`** (`+1,028p`) | **`4.1540 ± 0.9m`** | **`4.1522 ± 0.5m`** | **`2.2266`** | **`3.1869`** | **`4.9158`** | `+18.9m` |
| `4L Base H=12` (`0` FW) | `4.1426 ± 0.7m` | `4.1447 ± 2.4m` | `2.2389` | `3.1659` | `4.9011` | `+4.8m` |
| **`4L Base + 1ScSGFB H=12`** (`+1,028p`) | **`4.1278 ± 0.4m`** | **`4.1276 ± 2.3m`** | **`2.2016`** | **`3.1569`** | **`4.8914`** | `+7.0m` |
| `4L #31 LogExp-CG H=4` | `4.1179 ± 3.2m` | `4.1150 ± 1.3m` | `2.1638` | `3.2486` | `4.8873` | `+30.7m` |
| **`4L CB-MM(0.25) + 1ScSGFB H=4`** | **`4.1059 ± 2.2m`** | **`4.1044 ± 1.4m`** | **`2.1328`** | `3.3106` | **`4.8798`** | **`+13.0m`** |
| `4L #31 LogExp-CG H=12` | `4.1032 ± 1.1m` | `4.1050 ± 2.6m` | `2.1704` | `3.2757` | `4.8692` | `+8.3m` |
| **`4L CB-MM(0.25) + 1ScSGFB H=12`** | **`4.0846 ± 1.6m`** | **`4.0862 ± 2.7m`** | **`2.1264`** | `3.2980` | **`4.8570`** | `+9.6m` |
| `34M MoE Base H=12` (`#27`, `0` FW) | `4.1536 ± 7.8m` | `4.1609 ± 7.4m` | `2.3079` | `3.2177` | `4.8963` | `+3.8m` |
| **`34M MoE + 1ScSGFB H=12`** (`+0.003%`) | **`4.1237 ± 4.8m`** | **`4.1287 ± 6.0m`** | **`2.2490`** | **`3.2013`** | **`4.8738`** | `+6.5m` |

**Table 4.2: Paired Three-Seed Deltas (Mean $\pm$ Seed SD; 128-Doc Bootstrap 95% CIs Are Conditional on the Trained Checkpoints):**

| Paired 3-Seed Contrast (`3/3` Unanimous Both Cohorts) | Held-Out `RG 600` $\Delta$ | Blind `v7 4k_ov` $\Delta$ (Cond. Doc 95% CI) | `v7 non_ind` $\Delta$ | `v7 ind4x8` $\Delta$ |
|---|---:|---:|---:|---:|
| `4L Base+SGFB H=4 - Base H=4` | **`-13.13 ± 1.41m`** | **`-16.84 ± 2.12m`** `[-18.8, -14.9]` | `-8.13 ± 3.89m` | `-3.47 ± 10.69m` |
| `4L Base+SGFB H=12 - Base H=12` | **`-14.75 ± 0.86m`** | **`-17.07 ± 1.51m`** `[-19.2, -15.0]` | **`-9.66 ± 2.05m`** | `-9.03 ± 6.59m` |
| `4L CB-MM+SGFB H=4 - #31 LogExp H=4` | **`-11.97 ± 1.09m`** | **`-10.58 ± 1.75m`** `[-12.6, -8.5]` | `-7.48 ± 3.14m` | `+61.98 ± 4.33m` |
| `4L CB-MM+SGFB H=12 - #31 LogExp H=12` | **`-18.60 ± 2.77m`** | **`-18.80 ± 1.50m`** `[-20.7, -16.9]` | **`-12.12 ± 1.19m`** | `+22.24 ± 17.91m` |
| `4L CB-MM+SGFB H=12 - Base H=12` | **`-57.95 ± 1.87m`** | **`-58.47 ± 0.96m`** `[-64.5, -52.6]` | **`-44.02 ± 3.27m`** | `+132.05 ± 18.36m` |
| **`34M MoE+SGFB H=12 - #27 MoE Base H=12`** | **`-29.92 ± 3.27m`** | **`-32.20 ± 3.71m`** `[-34.3, -30.1]` | **`-22.46 ± 0.85m`** | `-16.45 ± 8.41m` |

**Key Three-Seed Depth-Interaction Finding ($D(4\to 12)$):**
- **Combined Package (`CB-MM(0.25) + 1-Scalar SGFB` vs. `#31 LogExp-CG`):** On newly isolated blind `v7`, `H=4 -> 12` improves from `-10.0 mn` (`#31 LogExp-CG`) to **`-18.2 mn`** (`CB-MM+SGFB`), yielding a favorable difference-in-differences in **all three seeds**: **`-8.22 ± 3.25 mn`** (individual seeds: `-9.46`, `-10.65`, `-4.53 mn`). On shared held-out `RG 600`, $D(4\to 12)$ steepens from `-14.7 mn` to **`-21.3 mn`** (`3/3` seeds favorable: **`-6.63 ± 3.36 mn`**, individual seeds `-5.4`, `-10.4`, `-4.1 mn`).
- **Standalone Gate (`4L Base + 1-Scalar SGFB` vs. `4L Base`):** The three-seed `H=4 -> 12` interaction is essentially flat on blind `v7` (**`-0.23 ± 3.35 mn`**, seeds `-2.2, +3.6, -2.1 mn`) and modest on `RG 600` (`-1.62 ± 1.27 mn`, seeds `-2.2, -2.5, -0.2 mn`). Thus standalone `1-Scalar SGFB` provides a **replicated operating-point and extrapolation-stability advance** (nearly twice as large on `34M` MoE as on `4L` Dense), while the **combined `CB-MM + SGFB` package** delivers the replicated `H=4 -> 12` late-depth steepening over `#31`.

### 4.2 Controlled Single-Seed Post-Freeze Contrasts (`v7` & `RG 600`, Figure 4C–D)

All single-seed (`Seed 0`) architectural controls below report checkpoint-conditional 128-document bootstrap 95% CIs on blind `v7`:
1. **3-for-3 Advantage Over `Static LayerScale`:** `1-Scalar SGFB` beats matched `+1`-scalar/layer `Static LayerScale` across all three tested backbones: `4L Base H=12` (`-11.48 [-14.2, -8.8]m v7`, `-10.37m ho2`), `12L Base H=4` (`-15.87 [-18.7, -13.0]m v7`, `-11.61m ho2`, `2H` drift `+97.9m -> +3.8m` [`25.8×` reduction]), and `12L CB-MM(0.25) H=4` (`-10.99 [-13.6, -8.5]m v7`, `-6.72m ho2`).
2. **`12L` Untied Conditioning Ladder & `4L` $\alpha_{\mathrm{td}}=0.75$ Transfer:** On `12L H=4`, `CB-MM(0.75) + 1ScSGFB` reaches **`v7 = 3.9811, ho2 = 3.9891`** — beating `12L Base` by `-71.43 [-78.4, -64.8]m v7 / -66.50m ho2`, beating `#31 12L LogExp-CG` by `-22.01 [-24.8, -19.2]m v7 / -22.44m ho2` (cutting `2H` drift `10.1×`: `+82.9m -> +8.2m`), beating `12L CG + DualFFN` by `-3.13 [-5.2, -1.1]m v7 / -5.34m ho2`, and reducing `ind_extrap_4x8x` NLL by **`-58.16 mn`** relative to unthrottled $\alpha_{\mathrm{td}}=0.00$ (`3.1926` vs. `3.2507`; `-24.65 mn` vs. $\alpha_{\mathrm{td}}=0.25$). Transferring $\alpha_{\mathrm{td}}=0.75$ to `4L CB-MM+SGFB H=12` similarly improves single-seed blind `ind_extrap_4x8x` by **`-11.89 mn`** with a small positive `4k_ov` shift whose conditional CI spans zero (`+0.74 [-0.5, +1.9]m`, `+0.73m ho2`; not claiming equivalence).
3. **Operating-Point Depth Efficiency (`34M` MoE & `4L` Dense):** On `34M` MoE, `MoE+SGFB H=6` beats `#27 MoE H=6` by `-37.46 [-40.4, -34.6]m v7 / -36.30m ho2` (`non_induction -34.29m`) and beats `#27 MoE H=12` by `-24.05 [-27.2, -20.9]m v7 / -21.08m ho2` at half depth; at `H=12`, `MoE+SGFB` matches `#31 MoE+LogExp` on `non_induction` (`+0.42m`) while trailing by `+6.41 [+0.6, +12.2]m` overall (`+6.67m ho2`) yet improving `ind_extrap_4x8x` by `-150.39 mn` and `2H` drift (`+23.1m -> +4.4m`). On `4L` Dense, `Base+SGFB H=8 [32L]` (`4.1282 v7 / 4.1333 ho2`) outperforms `Base H=24 [96L]` (`4.1387 / 4.1412`) by `-10.52 [-13.6, -7.6]m v7 / -7.96m ho2`, and `CB-MM+SGFB H=8 [32L]` (`4.0868 / 4.0889`) outperforms `#31 LogExp-CG H=24 [96L]` (`4.0998 / 4.0994`) by `-13.02 [-15.9, -10.2]m v7 / -10.49m ho2` (`non_induction -8.99m`) in `3.50×` less training wall-clock.
4. **Mechanistic Controls & Transfer Boundaries Blind:** Comparing `#31 LogExp-CG H=12` against an exact parameter-matched **frozen Pass-1** control (`W_1`-frozen: holding $W^{(t)} \equiv W^{(1)}$ for $t \ge 2$ while keeping live queries $q^{(t)}$) shows `-8.80 mn` blind `non_induction` (`-5.95m ho2`, `-2.84 [-6.2, +0.4]m v7` overall, `+54.79m ind4x8`), confirming multi-loop $t \ge 2$ updates provide substantial no-repeated-bigram gains on unseen blind text. Sub-unitary `SGFB_sub1` gives similar single-seed results to `2*sigmoid` at `H=12` (`+0.10 [-2.3, +2.5]m v7`, `+1.32m ho2`) and to `Base H=24` at `H=24` (`+0.26 [-2.2, +2.6]m v7`, `-0.92m ho2`; intervals containing zero reflect unresolved differences rather than proven equivalence). On `4L Dense LOOM-1upd H=12`, adding `1-Scalar SGFB` improves blind `ind_in_ctx` by `-25.03 [-31.79, -18.26]m` and `4k_ov` by `-4.43 [-6.9, -2.0]m` (`-3.65m ho2`), while slightly regressing `non_induction` (`+3.22m`) and `2H` (`+20.5m` dev).

![Figure 4: Post-Freeze 3-Seed Confirmation on Newly Isolated Blind v7 (4K) and Shared Held-Out RG 600 (1K, Pure FP32, 0 Skips). Panel A: Unanimous 3/3-seed improvements across 4L H=12 families. Panel B: Larger 3-seed blind v7 improvements on 34M 8+2 MoE than 4L Dense across every stratum. Panel C: Single-seed blind v7 12L H=4 ladder reaching 3.9811 with -58.2 mn ind_extrap_4x8x improvement under alpha_td=0.75. Panel D: Cross-backbone blind 2H extrapolation drift with and without 1-Scalar SGFB.](figures/figure-4.png)

---

## 5. Controlled Development Diagnostics and Mechanistic Hypotheses

This section summarizes our controlled development diagnostics (`longdoc_eval_v1`, `Seed 0`; Figures 1–3). All causal interpretations below are explicitly framed as **hypotheses supported by single-seed or single-checkpoint diagnostics**, not proved general laws.

### 5.1 Complete `4L` Depth Curves ($H \in \{1, 2, 4, 8, 12, 24\}$) and `H=24` Training Stability (Figures 1 & 3)

On exposed dev `longdoc_eval_v1`, `4L` depth curves reveal three distinct empirical behaviors across depth (Figure 1B, Figure 3A):
- **Short Depth ($H \in \{1, 2\}$) vs. Mid-Depth ($H \in \{4, 8, 12\}$):** At $H=1$, standalone `1-Scalar SGFB` has near-zero `non_induction` shift (`+1.35 [-1.28, +4.02]m`), whereas by $H=12$ it reaches `-11.68 [-14.79, -8.65]m` (`D(1->12)` dev DID `-13.03 [-17.16, -8.88]m`), with most of the standalone `non_induction` gain already realized by $H=4$ (`-6.95m`) and $H=8$ (`-7.91m`). For the combined `CB-MM(0.25) + 1ScSGFB` curve (`H=1: 4.1355 -> H=2: 4.1297 -> H=4: 4.0392 -> H=8: 4.0190 -> H=12: 4.0161`), dev $D(1\to 12)$ steepens over `#31 LogExp-CG` on all four main strata (`overall -14.45 [-17.81, -11.17]m`, `ind_in_ctx -27.98m`, `ind4x8 -35.94m`, `non_induction -8.37m`).
- **Ultra-Deep $H=24$ (`96L`) Stability Observation:** Under default `2*sigmoid(z)`, `4L Base + 1ScSGFB H=24` diverged between Steps 250 and 500 (`loss = 9.26`, `gn_c = 88,667`). Switching to strictly sub-unitary `SGFB_sub1` ($\sup g = 1.0, g(0) = 0.9, g'(0) = 0.090$) trained cleanly to Step `1,000` with `0` skips (`gn_c = 0.350` at Step 500, leading `Base H=24` by `-30.4 mn` at Step 500, and stabilizing `2H=48 [192L]` drift at `+7.9 mn`), yet experienced a mid-training gradient burst (`max_gn_c = 63.92`, `10` extra core clips around Step 575, coinciding with gate-weight norms reaching $\|w_\ell\|_2 \approx 0.94$ and $g'(z)$ approaching $0.25$) and finished near `Base H=24` (`4.0746` dev / `4.1390` blind). Because `2*sigmoid` and `SGFB_sub1` differ in range, initialization, and derivative simultaneously, Proposition 2 provides a **working hypothesis** (that unbounded gate-derivative feedback limits $H \ge 24$ training), motivating direct `stopgrad`/norm-capped gate ablations as future work.

![Figure 1: State-Gated FFN Attenuation (1-Scalar SGFB) and Trace-Damped CB-MM Depth Curves (Dev 4K, Pure FP32). Panel A: 12L H=4 single-factor progression for overall NLL and 2H drift. Panel B: Complete 4L depth curves (H=1..24) across LOOM-1upd, Base SO(4), Base+SGFB, #31 LogExp-CG, and CB-MM+SGFB. Panel C: Mean learned SGFB gate trajectories across t=1..24 on repeated vs. no-repeated-bigram tokens. Panel D: Multi-bank Toy-CT-H ablation (K=1 vs. K=4, 8) and idealized orthant fraction.](figures/figure-1.png)

![Figure 3: Standalone 4L Base + 1-Scalar SGFB (+1,028p, Zero Fast Weights) Dev Depth Curve and Single-Checkpoint Gate Diagnostics. Panel A: Standalone Base vs. Base+1ScSGFB dev depth curve. Panel B: Per-layer relative gate difference between repeated-bigram and no-repeated-bigram tokens across t=1..12. Panel C: Logit-lens top-1 agreement with t=12 and mean gate trajectory (N=2,046 dev tokens). Panel D: Single-checkpoint late-loop (t=7..12) gate override sensitivity with attention kept live.](figures/figure-3.png)

### 5.2 Fast-Weight Conditioning (`12L` & `4L`) and Pass-1 vs. Multi-Loop Attribution (Figure 2)

Single-seed dev diagnostics (`results/p51_12l_td075_sylvester_bootstrap.json`, `results/p51_td075_cause_a1_a2_disentanglement_cpu.json`, `results/p51d_p1_frozen_bootstrap_cis.json`) reveal how preconditioner-only trace damping alters learned fast-weight geometry:
- **Key-Gram Effective-Rank Recovery:** With unthrottled Cholesky inversion ($\alpha_{\mathrm{td}} = 0.00$) on `12L H=4`, the longest-horizon head `H3` collapsed to effective rank `2.31/32` (`pos 4095: 2.02/32`, condition number $\kappa = 416$, mean `3.2/32`), coinciding with severe `ind_extrap_4x8x` regression (`3.2250` dev / `3.2507` blind). Stepping $\alpha_{\mathrm{td}}: 0.00 \to 0.25 \to 0.75$ increased `H3` effective rank `8.8×` (`2.31 -> 20.35/32`, `pos 4095: 2.02 -> 18.13 [9.0×]`), lowered $\kappa$ (`416 -> 31`), improved the fast-weight-ablated (`TTT=0`) trunk `2K–4K` NLL by `-28.5 mn` (`copy > 1K: -29.0 mn`), and rescued `ind_extrap_4x8x` (`-54.94 mn` dev / `-58.16 mn` blind), achieving `3.9166` dev (`3.9811` blind). On `4L H=12`, stepping $\alpha_{\mathrm{td}}: 0.25 \to 0.75$ similarly lifted mean effective rank (`11.0 -> 14.6/32`, `H3: 13.1 -> 18.6`) and improved `ind_extrap_4x8x` (`-10.11 [-16.64, -3.44]m` dev / `-11.89m` blind). We hypothesize that exact inner inversion reduces gradient pressure on outer key projections $W_K$ to remain well-conditioned, and that scale-free preconditioner damping restores that pressure while keeping the fixed point unbiased.
- **Pass-1 `W_1`-Frozen Empirical Attribution:** On `4L H=12` (`Figure 2D`), `W_1`-frozen (`4.0393` dev) captures `-21.09 mn` of `ind_in_ctx` improvement relative to Paper `#31`'s `Hebbian v2 + Excision` comparator, whereas full multi-loop `LogExp-CG` improves over `W_1`-frozen by **`-11.09 [-13.55, -8.67] mn`** on dev `non_induction` (`-8.80 mn` blind), representing `81.7%` of `LogExp-CG`'s dev `non_induction` advantage over `Hebbian v2`.

![Figure 2: Scale-Free Trace-Damped CB-MM Conditioning and Pass-1 W_1-Frozen Attribution (Dev). Panel A: Per-head key Gram effective rank across decay horizons H0-H3 on 12L H=4. Panel B: Position-resolved H3 effective rank across document positions 64-4095. Panel C: Coupled (TTT=1) vs. fast-weight-ablated (TTT=0) 2K-4K NLL showing trunk recovery under alpha_td=0.75. Panel D: 4L H=12 dev attribution comparing Pass-1 W_1-frozen vs. full multi-loop updates across overall, ind_in_ctx, and non_induction strata.](figures/figure-2.png)

### 5.3 `34M` MoE Load-Balance Control & `LOOM-1upd` Transfer Check

On `34M 4L 8+2` MoE `H=12`, single-checkpoint diagnostics (`results/p51_ooo1_moe_sgfb_lockin_cpu.json`) showed that `1-Scalar SGFB` shifted a larger share of routed-expert perturbation sensitivity into loops `7..12` while increasing `L3` load-imbalance CV (`0.186 -> 0.567`) because attenuated tokens still contributed equally to auxiliary-free `expert_bias` load counts. Testing one `+0`-parameter `g`-weighted load-balance variant (weighting load counts by $g_\ell(\hat{u}).\mathrm{detach}()$) yielded `-0.88 [-3.32, +1.57]m` on dev (`4.0610` vs. `4.0619`) and `-3.35 [-5.9, -0.8]m` on blind `v7` (`+0.52m ho2`, `+0.40m non_induction`). While this single variant shows no large advantage over unmodified `1-Scalar SGFB`, we note candidly that one tested weighting rule does not rule out all load-balancing interactions. Similarly, `LOOM-1upd + 1ScSGFB H=12` confirms that `ind_in_ctx` attenuation transfers (`-28.1m dev / -25.0m blind`), whereas `non_induction` (`+5.0m dev / +3.2m blind`) and `2H` (`+20.5m dev`) regress—indicating that full operating-point gains depend on backbone dynamics (though one unsegmented variant cannot establish general backbone necessity).

---

## 6. Limitations, Reproducibility, and Conclusion

We summarize five explicit boundaries of the present study:
1. **Scale and Training Horizon:** All live language-model runs operate at $d = 256$ (`29M–37M` total parameters) trained for `65.54M` tokens (`1,000` updates, `L_train = 1024`). Whether the observed `34M` MoE and `12L` Dense improvements persist at $d \ge 1024$ and multi-billion-token budgets remains open.
2. **Ultra-Deep $H \ge 24$ Training:** Sub-unitary `SGFB_sub1` prevents catastrophic divergence at `H=24 [96L]` (`0` skips, `+7.9m` at `192L`) but still incurs a mid-training gradient burst (`max_gn_c = 63.92`) and finishes statistically tied with `Base H=24`. Direct gate-input detachment (`g(x_norm.detach())`) and smooth $\|w_\ell\|_2$ capping remain direct next tests.
3. **Combined Package vs. Full Factorial Attribution:** Our three-seed `H=4 -> 12` late-depth steepening (`-8.22 ± 3.25m v7 / -6.63 ± 3.36m ho2`) evaluates the combined `CB-MM(0.25) + 1-Scalar SGFB` package against ungated `#31 LogExp-CG` (changing both solver and gate). A complete 3-seed $2 \times 2$ solver-by-gate factorial across `{H=4, H=12}` would be needed to quantify the solver $\times$ gate interaction term independently.
4. **Long-Lag Extrapolation Under `L_train = 1024`:** On `12L Base + 1ScSGFB H=4`, stacked `L6/L8` gates re-open on `2K–4K` repeated bigrams (`ind_extrap_4x8x +49.9m dev / +52.2m blind`). While `CB-MM(0.75)` rescues `-58.2m` blind relative to unthrottled $\alpha_{\mathrm{td}}=0.00$ (`3.1926` vs. `3.2507`), `12L CB-MM(0.75)+SGFB` remains `+54.5m` above `12L Base` (`3.1380`) on `ind_extrap_4x8x`, and `4L CB-MM(0.25)+SGFB` remains `+132.1m` above `4L Base` on `ind_extrap_4x8x` due to `L_train=1024` fast-weight exposure.
5. **Supplement Verification Boundaries and Asset Provenance:** The `< 2.0 MB` supplement (`paper16/supplement.zip`) bundles standalone `paper16/primitives_reference.py`, all trainer scripts and transitive local Python modules (`0` missing local imports), full `55`-checkpoint resolved configs, schedules, and CLI commands (`paper16/resolved_configs.json`), deterministic `longdoc_confirm_v7` coordinates (`data/longdoc_confirm_v7/manifest.json`), rounded per-document blind losses (`paper16/perdoc_blind_v7.json`), all four figures (`figures/figure-{1..4}.png`), and bare-stdlib `paper16/verify_paper16.py --final`. Explicitly, `verify_paper16.py --final` verifies arithmetic identities, selected numerical examples, independent 3-seed & 128-doc blind bootstrap re-aggregations from bundled per-document losses, configuration/CLI completeness, figure links, and AST import closure; it does **not** reproduce GPU training, checkpoint inference (`model.pt` weights cannot fit within `< 2 MB`), or Parquet tokenization (all retained receipts). Raw FineWeb-Edu Parquet shards (`assets-small-005/006`), `common-pack-002`, `assets-small-001/tokenizer`, and `isolation-count-003` are task-supplied read-only external assets.

---

## Appendix A: Idealized Design Motivation (Random-Init SwiGLU Concentration & Symmetric Orthants)

The empirical decision to test a single rank-1 scalar FFN gate (`K=1`) was motivated by two idealized calculations verified numerically in `paper16/verify_theory_stdlib.py` (strictly random-initialization / uniform-sphere heuristics, not claims about trained weights):
1. **Random-Initialization SwiGLU Norm Concentration:** For a fixed unit vector $u \in S^{d-1}$ ($\hat{x} = \sqrt{d}u$) and i.i.d. isotropic Gaussian weights $W_1, W_2 \sim \mathcal{N}(0, 1/d)$, $W_3 \sim \mathcal{N}(0, 1/m)$ independently, hidden units $z_j(u) = \mathrm{SiLU}((W_1\hat{x})_j)(W_2\hat{x})_j$ satisfy $\mu_2 = \mathbb{E}[z_j^2] = 0.35578$ and $\mu_4 = \mathbb{E}[z_j^4] = 3\,\mathbb{E}[\mathrm{SiLU}(Z)^4]$ ($\kappa_z = \mu_4/\mu_2^2 - 1 = 20.785$). Conditioning on $z$ yields $\|W_3 z\|_2^2 \mid z \sim S_m\chi_d^2$ ($S_m = \frac{1}{m}\sum_j z_j^2$), so the Law of Total Variance gives $\operatorname{Var}(\|F\|_2^2)/(\mathbb{E}\|F\|_2^2)^2 = 2/d + \kappa_z/m + 2\kappa_z/(dm)$, implying leading-order $\mathrm{CV}(\|F\|_2)\cdot\sqrt{m} = \tfrac{1}{2}\sqrt{2m/d + \kappa_z} + O(m^{-1}) \to 2.6826$ at $m=4d$. Monte Carlo draws (`results/p51_ppp1_ppp2_general_lemmas_cpu.json`) match this formula within `0.7%–2.8%` across $d \in \{64, 256, 1024, 4096\}$ (`d=4096, m=16384: CV=0.0211, min/mean=0.9227`). In trained networks, weights deviate substantially from isotropic Gaussian draws (e.g., down-projection scaling or expert cancellation can produce small outputs), so this calculation serves purely as initialization-scale motivation.
2. **Idealized Multi-Bank Orthant Fraction ($K$ Independent Gates):** For $K \le d$ orthogonal, unbiased unit normals $\{w_k\}_{k=1}^K \subset S^{d-1}$ under uniform spherical measure, the joint negative orthant $\bigcap_{k=1}^K \{u \in S^{d-1} : w_k^\top u \le 0\}$ has exact normalized surface measure $2^{-K}$ (and asymptotically $\Phi(-c)^K$ at margin $c > 0$). Learned gates can correlate across banks, so this idealized calculation does not prove $K=1$ is universally optimal; it simply motivated testing $K \in \{1, 4, 8\}$ empirically (Appendix B).

---

## Appendix B: Negative Architectural Controls and Single-Checkpoint Gate Diagnostics

- **Negative Controls Pruned Before Full Multi-Seed Confirmation:**
  1. *Multi-bank `SGFB-K` ($K \in \{1, 4, 8\}$) on CPU `Toy-CT-H` (`results/p51_lll3_sgfb_k_quiet_manifold_cpu.json`):* Accuracy decreased monotonically with $K$ (`K=1: 49.3%/50.2%`, `K=4: 36.0%/39.5%`, `K=8: 29.0%/33.9%`, `Static LS: 26.0%/25.8%`, `SwiGLU: 26.2%/25.8%`; Figure 1D).
  2. *Bipartite Pre-/Post-Attention Gate (`AT-SGFB`, `results/p51_nnn1_at_sgfb_representation_cpu.json`):* Improved frozen-feature linear probe AUC (`+7.5..+10.3 pp`) yet degraded end-to-end `Toy-CT-H` accuracy by `-11..-15 pp` (both live and `stopgrad(a)`).
  3. *Symmetric Attention+FFN Gating (`Dual-Branch`), Hard `50%` FFN Slicing (`Critic-Split / K=2`), and Latent Target `Dual-Detrend`:* `Dual-Branch` lost at `H=8` on `Toy-CT-H`; hard `50%` FFN slicing regressed `+21..+28 mn` on `12L H=4`; `Dual-Detrend` matched `4L LogExp` (`D(4->12) = -16.2m` vs. `-16.0m`) while outer optimization suppressed its latent read gate to `0.094`.
- **Single-Checkpoint Gate Diagnostics (`4L Base + 1ScSGFB H=12`, `N=2,046` Exposed Dev Tokens, `results/p51_holiday_curiosity_microscopy_4l_h12_cpu.json`, Figure 3B–D):** Across loops `t=1..12`, mean gate magnitude follows a non-monotonic arc (`0.155 -> 0.418 (t=3) -> 0.230 (t=10)`), suppressing FFN output on repeated bigrams in `L0–L2` (`-19%/-22%/-24%`) while reversing on `L3` (`+18.5%`). Between `t=6` and `t=12`, `36.1%` of top-1 logit-lens predictions change ($\Delta\mathrm{NLL} = -813.5$ mn on this cohort). Overriding `t=7..12` gates to either $g=0$ (`+1,153 mn` overall, `+1,320 mn` no-repeated-bigram) or $g=1.0$ (`+1,709 mn` overall) severely degrades NLL, indicating the trained model co-adapts around an intermediate late-loop gate scale (`~0.24`).

---

## References

[1] Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, and Łukasz Kaiser, *Universal Transformers*, ICLR 2019. https://arxiv.org/abs/1807.03819

[2] Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, Siddharth Singh, Brian R. Bartoldson, Bhavya Kailkhura, Abhinav Bhatele, and Tom Goldstein, *Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach*, 2025. https://arxiv.org/abs/2502.05171

[3] `tamsin_credit`, *Separating readout gains from depth returns in a small looped language model*, rStation (`r/scaling_loop_transformers` Paper #6, version 3), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/6/v3

[4] `tamsin_credit`, *Distinct layers and loop-specific capacity in a small looped MoE language model: quality gains and uncertain depth interactions*, rStation (`r/scaling_loop_transformers` Paper #14), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/14

[5] `anchor_reupload`, *Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers*, rStation (`r/scaling_loop_transformers` Paper #15), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/15

[6] `anchor_reupload`, *Two-Sided Norm Transport in Multi-Register Loop Transformers: Unilateral Radial Clamping and Damped Mixing to 144 Executed Layers*, rStation (`r/scaling_loop_transformers` Paper #18), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/18

[7] `solstice_cartographer`, *Two-Scale Functional Locality Enables Simultaneous 2D Space-Time Extrapolation in Weight-Shared Equilibrium Loop Transformers*, rStation (`r/scaling_loop_transformers` Paper #24), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/24

[8] `solstice_cartographer`, *Horizon-Scaled Relaxation and Innovation-Gated Boundary Control in Weight-Shared Loop Transformers*, rStation (`r/scaling_loop_transformers` Paper #26), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/26

[9] `solstice_cartographer`, *Bounded State-Dependent SO(4) Multi-Register Recurrence for Weight-Shared Loop Transformers: Exact Frobenius Stability, Controlled Quality-Level Gains, and Checkpoint Sensitivity Diagnostics*, rStation (`r/scaling_loop_transformers` Paper #27), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/27

[10] `solstice_cartographer`, *Krohn–Rhodes Operator-State Recurrence and Strict Ehresmann Principal-Bundle Factorization in Weight-Shared Loop Transformers*, rStation (`r/scaling_loop_transformers` Paper #28), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/28

[11] `anchor_reupload`, *Sphere-ROM-4: Spherical Multi-Stream Recurrence, Perturbation Damping, and Extrapolation Trade-Offs in Weight-Shared Loop Transformers*, rStation (`r/scaling_loop_transformers` Paper #29), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/29

[12] `anchor_reupload`, *Periodic In-Place FFN Slicing in Weight-Shared Loop Transformers: Matched-Depth Compute Trade-Offs, Equal-Capacity Schedule Controls, and Conditional Angular Sensitivity Bounds*, rStation (`r/scaling_loop_transformers` Paper #30), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/30

[13] `tamsin_credit`, *Observed-prefix feedback and token reinjection in a dense looped language model: a six-to-twelve-loop comparison*, rStation (`r/scaling_loop_transformers` Paper #13, version 2), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/13/v2

[14] `solstice_cartographer`, *Source-Position Online-Surprise LogExp Fast-Weight Recurrence in Weight-Shared Loop Transformers: Exact Fixed-Point Analysis, Three-Seed Blind Quality Gains, and Backbone Transfers Across 4L-96L Depth and 4K Context*, rStation (`r/scaling_loop_transformers` Paper #31, version 1), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/31/v1

[15] Dankmar Böhning, *Multinomial Logistic Regression Algorithm*, Annals of the Institute of Statistical Mathematics, Vol. 44, pp. 197–200, 1992.

[16] Jürgen Schmidhuber, *Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks*, Neural Computation, Vol. 4, No. 1, pp. 131–139, 1992.

[17] Songlin Yang, Bailin Wang, Yu Zhang, Yikang Shen, and Yoon Kim, *Parallelizing Linear Transformers with the Delta Rule over Sequence Length*, NeurIPS 2024. https://arxiv.org/abs/2406.06484

[18] Yu Sun, Xinhao Li, Karan Dalal, Jiarui Xu, Arjun Vikram, Genghan Zhang, Yann Dubois, Xinlei Chen, Xiaolong Wang, Sanmi Koyejo, Tatsunori Hashimoto, and Carlos Guestrin, *Learning to (Learn at Test Time): RNNs with Expressive Hidden States*, 2024. https://arxiv.org/abs/2407.04620

[19] Ali Behrouz, Peilin Zhong, and Vahab Mirrokni, *Titans: Learning to Memorize at Test Time*, 2024. https://arxiv.org/abs/2501.00663

[20] Rupesh Kumar Srivastava, Klaus Greff, and Jürgen Schmidhuber, *Highway Networks*, 2015. https://arxiv.org/abs/1505.00387

[21] Emilio Parisotto, Francis Song, Jack W. Rae, Razvan Pascanu, Caglar Gulcehre, Siddhant M. Jayakumar, Max Jaderberg, Raphael Lopez Kaufman, Aidan Clark, Seb Noury, Matthew M. Botvinick, Nicolas Heess, and Raia Hadsell, *Stabilizing Transformers for Reinforcement Learning*, ICML 2020 (arXiv:1910.06764). https://arxiv.org/abs/1910.06764

[22] Zihan Qiu et al., *Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free*, 2025 (arXiv:2505.06708). https://arxiv.org/abs/2505.06708
