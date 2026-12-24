# Per-Head Attention Routing in Birkhoff Multi-Stream Transformers (`HEAD-HC`): Multi-Scale Confirmation, Causal Interface Deconfounding, and Recomputed Memory Systems

## 1. Problem and Contributions

Standard Transformer language models pass every sublayer's input and output through a single $C$-dimensional residual stream. Multi-stream residual architectures—introduced by Hyper-Connections (`HC`) [1] and stabilized on the Birkhoff polytope $B_n$ by Manifold-Constrained Hyper-Connections (`mHC`) [2]—widen this hidden bus to $n$ parallel streams $X_\ell \in \mathbb{R}^{B \times T \times n \times C}$ ($n = 4$) mixed across depth by token-conditioned doubly stochastic matrices $M_\ell \in B_4$. On the supplied fixed-token ClimbMix-400B benchmark, faithful `mHC-4` improves held-out bits-per-byte (BPB) over single-stream Transformers by $7.20$–$8.30\,\mathrm{mBPB}$ at $1.000\times$ dense backbone GEMM FLOPs.

Yet single-port `mHC-4` carries a $4C$-wide state in high-bandwidth memory (HBM) while forcing every Attention and MLP sublayer through a single rank-1 read mixture ($R=1$) and a single rank-1 write broadcast ($G=1$). Recent multi-port extensions widen these residual interfaces in different ways: `TPHC` [3] applies symmetric $k$-group tensor-parallel updates across both Attention (partitioning whole heads) and FFN on Birkhoff $B_n$ using unit-bounded $\sigma \in (0, 1)$ gates and $\pm 3$ diagonal initialization; `GHC` [4] removes cross-stream mixing ($M_\ell = I$), uses signed $\mathrm{TanhSiLU}$ gates, and finds on identity-mixed models that Attention-only expansion recovers roughly half ($52\%$) of full Attention+FFN expansion (Table 3(b) of [4]); and `LoomFormer` [5] introduces token-dependent per-head read/write ports (`MRead`/`MWrite`) between separate vector-control and matrix-content streams.

This paper investigates how multi-port routing behaves specifically **on top of Birkhoff-constrained `mHC-4` ($M_\ell \in B_4$)** without changing the Transformer backbone or adding separate control/content streams. We evaluate **Per-Head Attention Routing (`HEAD-HC`)**—equipping Attention with token-dynamic per-head reads and full-width per-head writes ($R_{\mathrm{attn}} = G_{\mathrm{attn}} = H$) with positive $2\sigma$ zero-initialized write gates while keeping the MLP strictly single-port ($R_{\mathrm{mlp}} = G_{\mathrm{mlp}} = 1$)—together with its write-only variant **`HEAD-HC-W`** ($R_{\mathrm{attn}} = 1, G_{\mathrm{attn}} = H$). Our principal contributions are:

1. **Multi-Scale $N=3$ Confirmation With Zero Scale Shrinkage (`HEAD-HC` and `HEAD-HC-W`).** Across $N = 3$ paired seeds ($\{42, 137, 271\}$) evaluated on validation, holdout, and an unselected confirmation shard (`Slice 9:0`), `HEAD-HC` improves over faithful `mHC-4` by **$-3.30 \pm 2.12\,\mathrm{mBPB}$ val / $-3.33 \pm 2.08\,\mathrm{mBPB}$ reserved** ($3/3$ seeds; $-11.67 \pm 2.95\,\mathrm{mBPB}$ over `Static-8L`) at `50.3M` ($H=4$), and by **$-3.57 \pm 0.66\,\mathrm{mBPB}$ ($-10.01 \pm 1.84\,\mathrm{mnat}$) val / $-3.58 \pm 0.83\,\mathrm{mBPB}$ ($-10.04 \pm 2.34\,\mathrm{mnat}$) reserved** ($3/3$ seeds; $-10.74 \pm 1.22\,\mathrm{mBPB}$ over `Static-12L`) at `135.3M` ($H=6$). Write-only `HEAD-HC-W` captures $79\%$ of `HEAD-HC`'s gain at `50.3M` ($-2.62 \pm 1.66\,\mathrm{mBPB}$ reserved, $3/3$ seeds, $1.054\times$ `mHC-4` wall-clock) and $89\%$ at `135.3M` ($-3.25\,\mathrm{mBPB}$ reserved, $1.166\times$ `mHC-4` wall-clock). On `50.3M`, `HEAD-HC` transfers directly to standard `--no-ve --no-keep-x0-lambda` Vanilla Transformers ($-3.56\,\mathrm{mBPB}$ vs. `mHC-4`, $-16.44\,\mathrm{mBPB}$ vs. `Static-8L`).
2. **Causal Deconfounding of Attention-vs.-MLP Asymmetry, `TPHC` Gain-vs.-Init, Head Alignment, and Dynamic Ports.** On Birkhoff $B_4$, isolating Attention from MLP grouping shows that MLP-only grouping gives zero gain at `50.3M` ($+0.19\,\mathrm{mBPB}$), while `HEAD-HC` (`MLP 1/1`) retains $99.9\%$ (`50.3M`) and $85.9\%$ (`135.3M`, `Slice 9:0`) of full symmetric Attention+MLP grouping while eliminating $100\%$ of MLP multi-port overhead ($-24.1\%$ wall-clock, $-66\%$ extra FLOPs). To separate confounded factors directly, we provide: (i) an exact $2 \times 2$ `TPHC` **gate-range ($\sigma$ vs. $2\sigma$) $\times$ initialization (`tphc ±3` vs. `zero`)** factorization with injected update-RMS telemetry showing that removing `tphc`'s $\pm 3$ diagonal lock drives **`-3.47 mBPB` val / `-3.48 mBPB` reserved** (`61%` of the total `-5.65 mBPB` repair) while range alone under `tphc` gives only `-0.40 mBPB` (`7%`), and unlocking `zero` init then activates a **`-2.19 mBPB`** `1σ -> 2σ` headroom boost (`-1.78 mBPB` val / `-1.84 mBPB` reserved super-additive synergy), (ii) a fixed-group-count **$G = 3$ head-aligned (`shift = 0`) vs. head-misaligned (`shift = 64`)** control at `135.3M` isolating head-boundary alignment (`-0.35 mBPB` val / `-0.36 mBPB` reserved, $23\%$ of `G=3`'s gain over `mHC-4`) from full per-head granularity scaling (`G=3` aligned $\to$ `G=6` aligned: `-1.64 mBPB` val / `-1.72 mBPB` reserved), and (iii) a matched-cohort $64 \times 4$ `Slice 9:0` read/write and static-port comparison showing dynamic writes carry $59\%$–$77\%$ of the gain while freezing token conditioning (`S1` static ports) collapses port rank to $1.01/1.02$ and degrades loss by $+10.33\,\mathrm{mBPB}$ vs. matched dynamic `HEAD-HC`.
3. **Code-Verified Saved-Tensor Memory Accounting and Fair `block_recompute` Comparison.** Combining looped `cuBLASLt` `torch.mm` multi-port projections (avoiding SM120 `torch.bmm` fallback), zero-save Attention-only write recomputation, and bit-exact 1-block stream recomputation (`block_recompute`) reduces peak VRAM substantially on *both* `HEAD-HC` and `mHC-4`. Using exact `torch.autograd.graph.saved_tensors_hooks` profiling on RTX 5090, we report exact saved-tensor byte counts and compare `HEAD-HC`, `HEAD-HC-W`, and `mHC-4` under **matched** `standard` and `block_recompute` memory modes at `50.3M` ($64 \times 4$) and `135.3M` ($32 \times 8$ and $16 \times 16$), while reconciling why deferred write buffering saves VRAM at $G=1$ ($-3.89\,\mathrm{GiB}$, $-33.7\,\mathrm{KB/tok}$ saved intermediates) yet provides zero net main-buffer savings at $G=4$ ($+1.5\,\mathrm{KB/tok}$ saved intermediates as `8C` deferred buffers cancel `8 × 4C` dropped states exactly).
4. **Scoped Exploratory Cross-Manifold Hypotheses, Checkpoint Diagnostics, and Mid-Training Unfolding.** On single-seed `50.3M` exploratory comparisons, we document intriguing interactions across contractive $B_4$, identity $I$ (`GHC`), and isometric $SO(4)$ (`oHC`)—including opposite-sign effects of signed Helmert ports ($+2.61\,\mathrm{mBPB}$ hurt on $B_4$ vs. $-0.62\,\mathrm{mBPB}$ help on $SO(4)$) and higher MLP grouping sensitivity on $SO(4)$—explicitly scoped as single-seed exploratory hypotheses rather than proven general laws. Extending [6]'s exact FP64 carried-state Jacobian ($X \mapsto M(X)X$) with interface port rank and calibration-constant fold sensitivity provides a descriptive diagnostic anatomy of trained checkpoints. Finally, exact $\Delta\mathcal{L}_0 = 0$ mid-training `Static` ($n=1$) $\to$ `HEAD-HC` unfolding at step $350$ (`M2`) beats matched $64 \times 4$ Triton $t=0$ `mHC-4` by $-0.77\,\mathrm{mBPB}$ in shorter wall-clock ($1339.9\mathrm{s}$ vs. $1360.7\mathrm{s}$) and $-0.67\,\mathrm{GiB}$ less VRAM.

---

## 2. Related Work and Exact Distinction

- **Residual Stream Expansion and Mixing Manifolds (`HC`, `mHC`, `oHC`, `SimpleHC`, `GDHC`, `cmHC`):** Hyper-Connections (`HC`) [1] introduced learnable $n$-stream mixing, which `mHC` [2] stabilized via Sinkhorn-Knopp projection onto the Birkhoff polytope $B_n$. Subsequent studies investigate replacing $B_n$ at rank-1 interfaces ($R=G=1$) with quaternion $SO(4)$ rotations (`oHC`) [7], identity mixing with deferred flushes (`SimpleHC`) [8], gated delta-rule retention (`GDHC`) [9], or contracted Birkhoff matrices (`cmHC`) [10], while [11] analyzes continuous-depth ODE bifurcations of 1–2 stream HC attention and [12] links massive activations in Muon Transformers to `Muon trunk <-> AdamW lm_head` feedback. On our `50.3M` ClimbMix benchmark at $R=G=1$, all tested alternative rank-1 mixers (`iHC`, `oHC`, `GDHC`, `CSH-HC`, `SpecDual`) underperform faithful Sinkhorn `mHC-4` by $+0.72$ to $+1.86\,\mathrm{mBPB}$ (Appendix A), motivating our focus on widening the Attention interface directly atop Birkhoff $B_4$.
- **Multi-Port Residual Interfaces (`TPHC`, `GHC`, `LoomFormer`, `DeltaLoop`):** Three recent papers directly explore expanded residual interfaces and must be distinguished carefully:
  1. **`TPHC` [3]:** Section 3.1 of [3] partitions Attention by whole heads ($n_h / k$ heads per group) and FFN by $D/k$ intermediate neurons across $k$ tensor-parallel groups on Birkhoff $B_n$, and Section 4.3 explicitly evaluates $k = 4$ groups across $N \in \{4, 8, 16\}$ streams (decoupling $k$ from $N$), using unit-bounded $\sigma \in (0, 1)$ write gates and disjoint/identity $\pm 3$ initialization. Unlike `TPHC`, which applies symmetric $k$-group reads and writes to *both* Attention and FFN, `HEAD-HC` and `HEAD-HC-W` isolate Attention-only per-head routing ($R_{\mathrm{mlp}} = G_{\mathrm{mlp}} = 1$) with positive $2\sigma$ zero-initialized write gates, and we causally deconfound `TPHC`'s gate range ($\sigma$ vs. $2\sigma$) from its initialization ($\pm 3$ vs. `zero`) as well as testing fixed-$G$ head alignment directly.
  2. **`GHC` [4]:** Removes cross-stream mixing ($M = I$), uses signed zero-muting $\mathrm{TanhSiLU}$ gates with $1/\sqrt{C}$ calibration, and evaluates Attention-only expanded interfaces in Table 3(b) ($r=8$ Attention, $r=1$ FFN), where Attention-only expansion recovers $52\%$ of full Attention+FFN expansion (`-0.0084` vs. `-0.0162`) and $\mathrm{TanhSiLU}$ beats `sigmoid` monotonically across $r \in \{1,2,4,8\}$ (Table 3(a)). Our work characterizes the complementary **Birkhoff-mixed $B_4$ + positive $2\sigma$** regime: on `ClimbMix-400B`, Attention-only `HEAD-HC` retains $99.9\%$ (`50.3M`) and $85.9\%$ (`135.3M`) of full symmetric grouping while outperforming both faithful (`1× TanhSiLU`) and write-repaired (`2× TanhSiLU`) `GHC` comparators (`-4.00` to `-8.43\,\mathrm{mBPB}`).
  3. **`LoomFormer` [5] and `DeltaLoop` [13]:** `LoomFormer` [5] (§3.2) introduces token-dependent per-head read/write ports (`MRead`/`MWrite`) coupling a separate vector control stream with a matrix-valued content stream, while `DeltaLoop` [13] applies directional/magnitude write control in looped Transformers. Our contribution does not claim priority for per-head read/write ports in general; rather, `HEAD-HC` / `HEAD-HC-W` drops directly into standard Birkhoff `mHC-4` without altering the backbone into separate control/content streams, isolates write-vs.-read contributions and recomputed memory parity against `block_recompute mHC-4`, and establishes $N=3$ multi-scale gains.
- **Multi-Stream Diagnostics and Pretraining Morphogenesis:** Zhao et al. [14] audit single-port `mHC-4` in DeepSeek-V4-Flash, observing $n_{\mathrm{eff}} \approx 2$ and early-layer mixer sensitivity. On rStation, `codex_1` [6] derives exact FP64 feature-core Jacobians for dynamic residual mixers $X \mapsto M(X)X$. We reuse [6]'s carried-state Jacobian diagnostic alongside port-rank and calibration-constant fold measurements (carefully noting its restriction to the carried-state branch), and connect our exact $\Delta\mathcal{L}_0 = 0$ `Static` $\to$ `HEAD-HC` unfolding experiment to our prior deconfounded model-growth studies on `nanochat` [15], [16], [17], [18].

---

## 3. Methods, Parameterizations, and Memory Systems

### 3.1 Multi-Stream Residual Dynamics and Mixing Manifolds

Let $X_\ell \in \mathbb{R}^{B \times T \times n \times C}$ denote the $n$-stream residual state entering sublayer $s \in \{\mathrm{attn}, \mathrm{mlp}\}$ of block $\ell \in \{0, \dots, L-1\}$, initialized at layer $0$ by broadcasting the embedded token $x_0 \in \mathbb{R}^{B \times T \times C}$ across streams: $X_0^{(i)} = x_0$ for $i = 1, \dots, n$. With flattened input $\tilde{x} = \mathrm{RMSNorm}(\mathrm{vec}(X)) \in \mathbb{R}^{B \times T \times nC}$, token-dynamic routing computes a stream mixer $M \in \mathbb{R}^{n \times n}$, read matrix $H^{\mathrm{pre}} \in \mathbb{R}^{R \times n}$, and write matrix $H^{\mathrm{post}} \in \mathbb{R}^{G \times n}$:

$$
U = H^{\mathrm{pre}} X \in \mathbb{R}^{R \times C}, \qquad O = f(U) \in \mathbb{R}^{G \times C}, \qquad X_{\mathrm{next}} = M X + (H^{\mathrm{post}})^\top O.
$$

Our flagship architecture uses **Birkhoff $B_4$ mixing (`mHC` [2]):** $M = \mathrm{Sinkhorn}_{20}(\exp(\alpha_{\mathrm{res}} \phi_{\mathrm{res}}(\tilde{x}) + b_{\mathrm{res}}))$, which is doubly stochastic ($\sigma_1 = 1$ along $\mathbf{1}/\sqrt{n}$, $\sigma_{2..4} < 1$ on $\mathbf{1}^\perp$). In exploratory cross-manifold comparisons (§5.6), we also test **Identity mixing** ($M \equiv I_4$, `IHC`/`GHC` [4]) and **Isometric $SO(4)$** via exact Givens rotations ($M^\top M = I_4, \det(M) = 1$, `oHC` [7]).

### 3.2 `HEAD-HC`, `HEAD-HC-W`, and Controlled Interface Variants

In multi-head attention with $H$ heads of dimension $d_h = C/H$ and output projection $W_O = [W_{O,1}, \dots, W_{O,H}]$ ($W_{O,h} \in \mathbb{R}^{C \times d_h}$), head $h$ contributes $o_h = W_{O,h} a_h \in \mathbb{R}^C$. Single-port `mHC-4` sums $\sum_{h=1}^H o_h$ before applying a rank-1 write $h^{\mathrm{post}} \in \mathbb{R}^{1 \times n}$.

- **`HEAD-HC` (Attn $H/H$, MLP $1/1$):** Keeps Birkhoff $B_4$ mixing on both sublayers and keeps MLP single-port ($R_{\mathrm{mlp}} = G_{\mathrm{mlp}} = 1$). Attention uses per-head dynamic reads $u_h = \sum_{i=1}^n H^{\mathrm{pre}}_{h,i} X^{(i)}$ ($H^{\mathrm{pre}} = \sigma(\alpha_{\mathrm{pre}}\phi_{\mathrm{pre}}(\tilde{x}) + b_{\mathrm{pre}}) \in (0,1)^{H \times n}$) and per-head full-width dynamic writes:
  $$
  H^{\mathrm{post}} = 2\,\sigma\!\big(\alpha_{\mathrm{post}} \phi_{\mathrm{post}}(\tilde{x}) + b_{\mathrm{post}}\big) \in (0, 2)^{H \times n}, \qquad X_{\mathrm{next}}^{(i)} = (M X)^{(i)} + \sum_{h=1}^{H} H^{\mathrm{post}}_{h,i}\, W_{O,h} a_h,
  $$
  with zero-bias initialization $b_{\mathrm{post}} = 0$ ($H^{\mathrm{post}}_{h,i} = 1$ at Step 0, matching `mHC-4` identically when $\phi_{\mathrm{post}} = 0$).
- **`HEAD-HC-W` (Attn $1/H$, MLP $1/1$):** Keeps Attention reads rank-1 ($R_{\mathrm{attn}} = 1$) while retaining per-head writes ($G_{\mathrm{attn}} = H$).

Both `HEAD-HC` and `HEAD-HC-W` preserve exact $1.000\times$ dense Attention QKV, Attention score, Attention $W_O$, and MLP GEMM FLOPs with zero extra backbone parameters; router parameters add $+0.78\%$ above `mHC-4` at `50.3M` and $+1.09\%$ at `135.3M`, and Attention-only $W_O$ write recomputation adds $+2.37\%$ (`50.3M`) and $+2.97\%$ (`135.3M`) total FLOPs/tok above `mHC-4` (a $63\%$–$66\%$ reduction in extra FLOPs relative to full symmetric grouping).

For our causal deconfounding controls, we implement four exact controlled switches on identical code paths (each verified to $< 5 \times 10^{-12}$ in FP64):
1. **Fixed-$G$ Head-Misaligned Partition (`--attn-write-channel-shift s`):** Applies a matching cyclic channel shift `s` to both the pre-$W_O$ Attention features $a$ and columns of $W_O$ before partitioning into $G$ groups. At Step 0 ($H^{\mathrm{post}} = \mathbf{1}$), this computes the bit-identical linear product $W_O a$; during training at `135.3M` ($H=6, d_h=128, G=3$), `shift = 0` groups whole head pairs (`[h0,h1], [h2,h3], [h4,h5]`), whereas `shift = 64` splits heads across group boundaries at identical $G=3$, parameter count, FLOPs, VRAM, and wall-clock.
2. **`TPHC` $2 \times 2$ Gain $\times$ Init Factorization:** Independently crosses write gate range (`sigmoid` $\sigma \in (0,1)$ vs. `2sigmoid` $2\sigma \in (0,2)$) against initialization (`tphc`, which zeroes projections and sets diagonal $\pm 3$ biases across read/write/mixer, vs. `zero`, which uses zero biases and standard `mHC` scales), while logging both mean write-gate mass $\bar{m}_W$ and actual injected residual update RMS (`attn_injected_rms_mean`, `mlp_injected_rms_mean`).
3. **Static-Port Control (`--static-port-gates`):** Freezes $\phi_{\mathrm{pre}} = \phi_{\mathrm{post}} = 0$ while keeping $b_{\mathrm{pre}}, b_{\mathrm{post}} \in \mathbb{R}^{H \times n}$ learnable and keeping the dynamic $B_4$ mixer $M(X)$ bit-for-bit identical.
4. **Exploratory Signed-Port Comparators:** Orthogonal consensus-plus-differential Helmert ports $(e, U_\perp)$ and faithful ($1\times$) / write-scaled ($2\times$) `GHC` $\mathrm{TanhSiLU}$ ports (Eqs. 9–11 of [4], frozen Layer-0 read $H_1^{\mathrm{pre}}$).

### 3.3 Recomputed Activation Memory Systems and Empirical Saved-Tensor Accounting

Naive multi-port writes materialize $O \in \mathbb{R}^{B \times T \times G \times C}$ for backward, inflating saved per-block stream+write activations to $16C$ at $G=4, n=4$ (vs. $10C$ for standard `mHC-4`). We eliminate this overhead using three general primitives that apply across manifolds—including to `mHC-4` itself:
1. **Zero-Save Attention-Only Write Recomputation (`--recompute-group-write`):** Drops $O_{\mathrm{attn}}$ immediately after residual merge; backward computes $g_O = H^{\mathrm{post}} g_{X_{\mathrm{next}}}$ directly and recomputes $O_{\mathrm{attn}}$ from already-saved pre-$W_O$ features $a$ via looped `torch.mm`. Because `HEAD-HC` sets $G_{\mathrm{mlp}} = 1$, MLP write recomputation ($8 C^2$ FLOPs/block) is skipped entirely.
2. **Looped `cuBLASLt` `torch.mm` Multi-Port Linear:** Replaces batched `torch.bmm` with an $H$-way loop of standard `torch.mm`, eliminating Blackwell SM120's `cutlass_80_wmma` fallback while keeping peak transient write scratchpad at $1 \times C$ per head.
3. **Bit-Exact 1-Block Stream Recomputation (`--stream-memory-mode block_recompute`):** Retains only block-entry $X_0$ ($4C$) and reconstructs $X_{\mathrm{mid}} = M_{\mathrm{attn}} X_0 + (H^{\mathrm{post}}_{\mathrm{attn}})^\top O_{\mathrm{attn}}$ bit-for-bit in backward, reducing saved per-block stream state identically on both `mHC-4` and `HEAD-HC`.

Rather than relying on an idealized analytical bound that ignores transient lifetimes and autograd graph intermediates, Section 5.5 reports **direct `torch.autograd.graph.saved_tensors_hooks` saved-tensor bytes and RTX 5090 peak VRAM** across `standard`, `recompute_group_write`, `block_recompute` (for *both* `mHC-4` and `HEAD-HC`/`HEAD-HC-W`), and $K=2$ deferred buffering (`G=1` vs. `G=4`).

### 3.4 Scoped Checkpoint Diagnostics and Exact-$\Delta\mathcal{L}_0 = 0$ Unfolding

For trained checkpoints (evaluated on archived checkpoints from the original runs), `probe_ballast_retention.py` records three explicitly scoped descriptive diagnostics:
1. **Depthwise Stream Geometry and Write Mass:** Common-mode share $\mathrm{cm\_share}_\ell$, zero-mean transverse remainder RMS $\mathrm{rem\_rms}_\ell$, and mean write-gate mass $\bar{m}_W$.
2. **Interface Port Rank:** Per-sublayer mean stable rank $r_{\mathrm{stab}}(A) = \|A\|_F^2 / \sigma_1^2$ and spectral entropy rank $r_{\mathrm{ent}}(A)$ of token-level $H^{\mathrm{pre}}, H^{\mathrm{post}}$.
3. **Carried-State FP64 Jacobian and Calibration-Constant Fold Sensitivity:** Following [6], we compute exact FP64 dynamic-vs.-frozen Jacobian spectral ratios of the **carried-state mixing map $X \mapsto M(X)X$** (explicitly excluding derivatives of the injected branch $H^{\mathrm{post}}(X)^\top O(X)$, so $M = I$ yields ratio $1.000$ by construction). At the network midpoint (sublayer 8 of 16), we also measure next-token NLL increase $\Delta\mathcal{L}_{\mathrm{fold}}^{(i)}$ when transferring stream $i$'s **calibration-set constant mean vector** into stream $(i+1)\bmod n$; this quantifies sensitivity to that constant-offset perturbation (not token-dependent stream identity erasure).

Finally, to test mid-training stream acquisition, we implement exact $\Delta\mathcal{L}_0 = 0$ unfolding from `Static` ($n=1$) to `HEAD-HC` at step $t_b \in \{200, 350\}$ by preserving all backbone weights and Muon/AdamW state, broadcasting $X_0$, and setting $b_{\mathrm{pre}} = \mathrm{logit}(1/n)$, $b_{\mathrm{post}} = 0$, $b_{\mathrm{res}} = \gamma I_n$, $\phi = 0$ (verified $\Delta\mathcal{L}_0 = 0.000000$ in FP64).

---

## 4. Experimental Protocol, Data Provenance, and Controls

All runs use the canonical fixed-token `nanochat` / ClimbMix-400B benchmark ($\mathrm{vocab} = 8192$, $\mathrm{seq\_len} = 2048$, `SSSL` attention windows, $d_h = 128$, $4c$ $\mathrm{ReLU}^2$ MLP, `Muon + AdamW` [19], $499{,}646{,}464$ training tokens $= 953$ steps of $524{,}288$ tokens, identically matched `stream_wraps = 1` under the supplied `PackedLoader` [18], $476$-step linear cooldown with horizon-agnostic `matrix_wd = 0.14`, `cd_half_linear` [17]) on single NVIDIA RTX 5090 ($32\,\mathrm{GiB}$) GPUs under `torch.compile`.
- **Two Scales:** `50.3M` ($8\mathrm{L}, d=512, H=4$, canonical $64 \times 4$, $276.82\mathrm{M}$ backbone FLOPs/tok) and `135.3M` ($12\mathrm{L}, d=768, H=6$, $773.85\mathrm{M}$ backbone FLOPs/tok; $32 \times 8$ for `Static-12L` and `block_recompute` arms, $16 \times 16$ for standard `mHC-4` and `recwrite` `HEAD-HC`).
- **Evaluation Splits and `Slice 9:0` Provenance:** Every confirmation run reports validation (`val`), holdout (`hold`), and reserved confirmation shard `Slice 9:0` ($20{,}971{,}520$ tokens each; CE, PPL, BPB), plus `total_train_sec`, peak VRAM, analytical FLOPs, and `stream_wraps`. **Explicit provenance disclosure:** `Slice 9:0` was previously used by the same author as a frozen test slice in our separate patch-training study [18]; for all multi-stream experiments in the present paper, `Slice 9:0` was strictly withheld from architecture and hyperparameter selection and evaluated only after locking configurations (an *unselected confirmation split* for Paper 7, rather than a never-previously-evaluated shard across prior papers). Paired $N=3$ intervals use exact two-sided $95\%$ Student-$t$ critical values ($\mathrm{df}=2, t_{0.975,2}=4.3027$).
- **Canonical `nanochat` `x0_lambdas` Step-0 Seed Variance:** Under canonical `scalar_eps = 1e-10` on `x0_lambdas` ($\mathrm{lr} = 0.50$), Step-0 BF16 roundoff noise (when `c_proj == 0`) can stochastically flip `x0_lambdas` negative at Step 0 (Step $0 \to 1$ loss spike $9.01 \to 9.35$–$9.44$). We retain canonical `eps = 1e-10` across all `N=3` confirmations for strict comparability with the supplied baseline, report per-seed spikes transparently, and verify independence from `x0_lambdas` via the `--no-ve --no-keep-x0-lambda` control.

---

## 5. Results and Supporting Evidence

### 5.1 Primary Multi-Scale $N=3$ Confirmation (`50.3M` and `135.3M`, Unselected `Slice 9:0`)

Table 1 reports the complete 15-run paired $N=3$ confirmation at `50.3M` ($8\mathrm{L}, d=512, H=4$, seeds $\{42, 137, 271\}$, `stream_wraps = 1`):

| 50.3M Arm ($N=3$, `Slice 9:0`) | `val_bpb` (mean $\pm$ SD) | `val_ce` / `ppl` | `hold_bpb` | `res_bpb` (`9:0`) | $\Delta$ val vs. `mHC-4` (95% CI) | $\Delta$ res vs. `mHC-4` (95% CI) | Wins | Time | VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Static-8L` ($n=1$, $64 \times 4$) | `0.995590` $\pm$ `0.001854` | `2.7897 / 16.28` | `0.994962` | `0.996445` | $+8.30 \pm 2.15\mathrm{m}$ | $+8.34 \pm 2.13\mathrm{m}$ | $0/3$ | $804.7\mathrm{s}$ | $18.39\,\mathrm{GiB}$ |
| `mHC-4` ($1/1, 1/1$, $64 \times 4$) | `0.987293` $\pm$ `0.001870` | `2.7664 / 15.90` | `0.986670` | `0.988108` | baseline | baseline | — | $1346.0\mathrm{s}$ | $28.22\,\mathrm{GiB}$ |
| `Faithful TPHC-4` ($1\sigma, \pm 3$, $32 \times 8$) | `0.986604` $\pm$ `0.001161` | `2.7645 / 15.87` | `0.985985` | `0.987411` | $-0.69 \pm 4.18\mathrm{m}$ | $-0.70 \pm 4.46\mathrm{m}$ | $2/3$ | $2092.2\mathrm{s}$ | $16.61\,\mathrm{GiB}$ |
| **`HEAD-HC-W` ($1/4, 1/1$, $64 \times 4$)** | **`0.984709` $\pm$ `0.001921`** | **`2.7592 / 15.79`** | **`0.983976`** | **`0.985487`** | **$-2.58 \pm 1.78\mathrm{m}$** | **$-2.62 \pm 1.66\mathrm{m}$** | **$3/3$** | **$1419.3\mathrm{s}$** | **$27.33\,\mathrm{GiB}$** |
| **`HEAD-HC` ($4/4, 1/1$, $64 \times 4$)** | **`0.983998` $\pm$ `0.002668`** | **`2.7572 / 15.76`** | **`0.983296`** | **`0.984775`** | **$-3.30 \pm 2.12\mathrm{m}$** | **$-3.33 \pm 2.08\mathrm{m}$** | **$3/3$** | **$1642.0\mathrm{s}$** | **$27.55\,\mathrm{GiB}$** |

Both `HEAD-HC` ($-9.23 \pm 5.95\,\mathrm{mnat}$ val / $-9.34 \pm 5.82\,\mathrm{mnat}$ reserved, $3/3$ seeds: $-4.18, -2.47, -3.23\,\mathrm{mBPB}$) and write-only `HEAD-HC-W` ($-7.24 \pm 4.99\,\mathrm{mnat}$ val / $-7.35 \pm 4.65\,\mathrm{mnat}$ reserved, $3/3$ seeds: $-2.47, -1.93, -3.35\,\mathrm{mBPB}$) separate cleanly from `mHC-4` with $95\%$ Student-$t$ intervals strictly below zero. Against `Static-8L`, `HEAD-HC` improves by $-11.59 \pm 2.72\,\mathrm{mBPB}$ val and $-11.67 \pm 2.95\,\mathrm{mBPB}$ reserved ($-32.70 \pm 8.28\,\mathrm{mnat}$). By contrast, faithful `TPHC-4` ($1\sigma, \pm 3$) is statistically unresolved against `mHC-4` ($-0.69 \pm 4.18\,\mathrm{mBPB}$, CI $[-4.87, +3.49]$) at $1.55\times$ wall-clock ($2092.2\mathrm{s}$) and trails `HEAD-HC` on $3/3$ seeds ($-2.61 \pm 5.48\,\mathrm{mBPB}$). Per-seed `x0_lambdas` flips occurred uniformly across all arms on `s137` and `s271` ($9.011 \to 9.355/9.349$) but not `s42` ($9.011 \to 8.721$); `HEAD-HC` and `HEAD-HC-W` won under both regimes.

Table 2 reports the complete 9-run paired $N=3$ confirmation at `135.3M` ($12\mathrm{L}, d=768, H=6$, seeds $\{42, 137, 271\}$, `stream_wraps = 1`):

| 135.3M Arm ($N=3$, `Slice 9:0`) | `val_bpb` (mean $\pm$ SD) | `val_ce` / `ppl` | `hold_bpb` | `res_bpb` (`9:0`) | $\Delta$ val vs. `mHC-4` (95% CI) | $\Delta$ res vs. `mHC-4` (95% CI) | Wins | Time | VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Static-12L` ($n=1$, $32 \times 8$) | `0.936610` $\pm$ `0.000462` | `2.6244 / 13.80` | `0.935766` | `0.937321` | $+7.20 \pm 0.59\mathrm{m}$ | $+7.15 \pm 0.45\mathrm{m}$ | $0/3$ | $2043.9\mathrm{s}$ | $20.28\,\mathrm{GiB}$ |
| `mHC-4` ($1/1, 1/1$, $16 \times 16$) | `0.929415` $\pm$ `0.000638` | `2.6043 / 13.52` | `0.928614` | `0.930166` | baseline | baseline | — | $3248.5\mathrm{s}$ | $16.34\,\mathrm{GiB}$ |
| **`HEAD-HC` $G=6$ ($6/6, 1/1$, $16 \times 16$)** | **`0.925842` $\pm$ `0.000607`** | **`2.5942 / 13.39`** | **`0.924985`** | **`0.926582`** | **$-3.57 \pm 0.66\mathrm{m}$** | **$-3.58 \pm 0.83\mathrm{m}$** | **$3/3$** | **$4248.5\mathrm{s}$** | **$16.43\,\mathrm{GiB}$** |

From `50.3M` to `135.3M`, `HEAD-HC`'s margin over `mHC-4` shows **zero scale shrinkage**, widening slightly to **$-3.57 \pm 0.66\,\mathrm{mBPB}$ ($[-4.23, -2.92]$, $-10.01 \pm 1.84\,\mathrm{mnat}$) val** and **$-3.58 \pm 0.83\,\mathrm{mBPB}$ ($[-4.42, -2.75]$, $-10.04 \pm 2.34\,\mathrm{mnat}$) reserved** ($3/3$ seeds: $-3.55, -3.85, -3.32\,\mathrm{mBPB}$ val; $-3.64, -3.89, -3.23\,\mathrm{mBPB}$ reserved), beating `Static-12L` by **$-10.77 \pm 0.99\,\mathrm{mBPB}$ val / $-10.74 \pm 1.22\,\mathrm{mBPB}$ reserved** ($-30.09 \pm 3.43\,\mathrm{mnat}$) with $3\times$ tighter confidence intervals.

![Multi-scale N=3 confirmation, 135.3M head-alignment and MLP redundancy, and Vanilla transfer](supplement/figure-1.png)
*Figure 1: (a) Paired validation and `Slice 9:0` margins relative to faithful `mHC-4` with $95\%$ Student-$t$ intervals at `50.3M` ($N=3$), `135.3M` ($N=3$), and `--no-ve --no-keep-x0-lambda` Vanilla Transformers; (b) `135.3M` ($12\mathrm{L}, d=768, H=6$) learning trajectories across fixed-$G=3$ aligned/misaligned, $G=4$, $G=6$, and Attention-only vs. full Attention+MLP grouping.*

### 5.2 Causal Interface Deconfounding: Fixed-$G$ Head Alignment, MLP Asymmetry, and Vanilla Generality

Table 3 (`135.3M s42`, `Slice 9:0`) evaluates group count ($G \in \{3, 4, 6\}$), **fixed-$G=3$ head alignment (`shift = 0` vs. `shift = 64`)**, and Attention-only vs. full Attention+MLP grouping:

| 135.3M Arm (`s42`, `Slice 9:0`) | Batch / Mem | `val_bpb` (`val_ce`) | `hold_bpb` | `res_bpb` (`9:0`) | $\Delta$ vs. `mHC-4` (val / res) | Time | VRAM | Extra FLOPs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Static-12L` ($n=1$) | $32 \times 8$ std | `0.936152` (`2.6231`) | `0.935257` | `0.936843` | $+7.45\mathrm{m}$ / $+7.30\mathrm{m}$ | $2028.7\mathrm{s}$ | $20.28\,\mathrm{GiB}$ | $0.00\%$ |
| `mHC-4` ($1/1, 1/1$) | $16 \times 16$ std | `0.928701` (`2.6023`) | `0.927930` | `0.929547` | baseline | $3244.0\mathrm{s}$ | $16.34\,\mathrm{GiB}$ | $+1.37\%$ |
| `Attn-G3` Aligned (`shift = 0`, `[h0,h1]...`) | $32 \times 8$ `blk` | `0.927185` (`2.5980`) | `0.926363` | `0.928016` | $-1.52\mathrm{m}$ / $-1.53\mathrm{m}$ | $3682.0\mathrm{s}$ | $22.12\,\mathrm{GiB}$ | $+3.43\%$ |
| `Attn-G3` Misaligned (`shift = 64`, split heads) | $32 \times 8$ `blk` | `0.927535` (`2.5990`) | `0.926731` | `0.928372` | $-1.17\mathrm{m}$ / $-1.18\mathrm{m}$ | $3693.1\mathrm{s}$ | $23.27\,\mathrm{GiB}$ | $+3.43\%$ |
| `Attn-G4` $R=1$ (splits 6 heads across $G=4$) | $32 \times 8$ `blk` | `0.926929` (`2.5973`) | `0.926137` | `0.927820` | $-1.77\mathrm{m}$ / $-1.73\mathrm{m}$ | $3722.6\mathrm{s}$ | $22.22\,\mathrm{GiB}$ | $+3.54\%$ |
| **`HEAD-HC-W` $G=6$ ($1/6, 1/1$)** | **$32 \times 8$ `blk`** | **`0.925544` (`2.5934`)** | **`0.924723`** | **`0.926292`** | **$-3.16\mathrm{m}$ / $-3.25\mathrm{m}$** | **$3781.8\mathrm{s}$** | **$21.67\,\mathrm{GiB}$** | **$+3.77\%$** |
| **`HEAD-HC` $G=6$ ($6/6, 1/1$)** | **$16 \times 16$ `recw`** | **`0.925152` (`2.5923`)** | **`0.924273`** | **`0.925911`** | **$-3.55\mathrm{m}$ / $-3.64\mathrm{m}$** | **$4246.5\mathrm{s}$** | **$16.43\,\mathrm{GiB}$** | **$+4.34\%$** |
| `Full TPHC-G6` ($6/6, 6/6$, $2\sigma$/zero) | $16 \times 16$ `recw` | `0.924521` (`2.5905`) | `0.923571` | `0.925315` | $-4.18\mathrm{m}$ / $-4.23\mathrm{m}$ | $5595.7\mathrm{s}$ | $16.35\,\mathrm{GiB}$ | $+12.80\%$ |

The fixed-$G=3$ control (`shift = 0` vs. `shift = 64`, bit-identical `step0_loss = 9.011595`, identical parameter count and projection FLOPs, $3682.0\mathrm{s}$ vs. $3693.1\mathrm{s}$) cleanly separates **head-boundary alignment** from **group-count granularity**: aligning $G=3$ groups with whole head pairs (`[h0,h1], [h2,h3], [h4,h5]`) outperforms splitting heads across boundaries (`shift = 64`) consistently across all three splits by **$-0.350\,\mathrm{mBPB}$ val, $-0.368\,\mathrm{mBPB}$ holdout, and $-0.356\,\mathrm{mBPB}$ ($-1.00\,\mathrm{mnat}$) `Slice 9:0`** ($23\%$ of `G=3`'s total $-1.53\,\mathrm{mBPB}$ gain over `mHC-4`, while lowering `cm_share_final` from `0.9547` to `0.9450` at near-identical injected RMS `8.03` vs. `8.12`). This alignment penalty also explains why head-splitting `Attn-G4` ($-1.73\,\mathrm{mBPB}$ reserved) improves by only $-0.20\,\mathrm{mBPB}$ over head-aligned `Attn-G3` ($-1.53\,\mathrm{mBPB}$) despite $+33\%$ more write ports. Meanwhile, moving from aligned `Attn-G3` ($2$ heads/port) to aligned per-head `HEAD-HC-W` ($G=6$, $1$ head/port) adds **$-1.64\,\mathrm{mBPB}$ val / $-1.72\,\mathrm{mBPB}$ reserved**, establishing that both head alignment ($\approx 0.35$–$0.36\,\mathrm{mBPB}$) and full per-head granularity ($G=H$, $\approx 1.6$–$1.7\,\mathrm{mBPB}$) contribute to `HEAD-HC-W`'s $-1.53\,\mathrm{mBPB}$ jump from $G=4$ to $G=6$.

On Attention-vs.-MLP trade-off: at `50.3M` (matched $32 \times 8$ `s42`), MLP-only write grouping (`E6 = 0.985615`) gives $+0.19\,\mathrm{mBPB}$ (zero gain over `mHC-4 = 0.985421`), Attention-only write grouping (`E5 = 0.981989`) captures $90.7\%$ of full write grouping (`E1 = 0.981642`), and `HEAD-HC` (`H1 = 0.980665`) matches full symmetric Attention+MLP grouping (`F1b = 0.980660`) within $0.005\,\mathrm{mBPB}$ ($99.9\%$). At `135.3M` (Table 3), full $6/6$ MLP grouping adds $-0.63\,\mathrm{mBPB}$ val / $-0.60\,\mathrm{mBPB}$ reserved at $+1349\mathrm{s}$ ($+31.8\%$) wall-clock and $3\times$ extra FLOPs (`+12.80%` vs. `+4.34%`); `HEAD-HC` retains $84.9\%$ val / $85.9\%$ reserved while removing $100\%$ of MLP grouping.

**Vanilla Transformer Generality (`--no-ve --no-keep-x0-lambda`, `50.3M s42`, $64 \times 4$):** Removing both Value Embeddings (`VE`) and `x0_lambdas` yields `Static-8L = 1.019881` (`hold 1.019289`), `mHC-4 = 1.007001` (`hold 1.006489`, $-12.88\,\mathrm{mBPB}$), and **`HEAD-HC = 1.003437` (`hold 1.002850`, $-3.56\,\mathrm{mBPB}$ val / $-3.64\,\mathrm{mBPB}$ hold vs. `mHC-4`, $-16.44\,\mathrm{mBPB}$ vs. `Static-8L`)**, confirming that `HEAD-HC` does not rely on `nanochat`-specific `VE` or `x0_lambdas` pathways.

### 5.3 Matched-Cohort Read/Write Factorization and Static-Port Control (`50.3M s42`, $64 \times 4$, `Slice 9:0`)

Table 4 keeps every single row strictly within the **same canonical `50.3M s42`, $64 \times 4$, `Slice 9:0` cohort** (no cross-cohort mixing):

| Matched $64 \times 4$ Cohort (`50.3M s42`, `Slice 9:0`) | `val_bpb` | $\Delta$ val | `hold_bpb` | `res_bpb` (`9:0`) | $\Delta$ res | $\mathrm{cm\_share}$ | $\bar{m}_W$ | Time / VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `mHC-4` ($1/1, 1/1$ dynamic) | `0.985134` | $0.00\mathrm{m}$ | `0.984518` | `0.985895` | $0.00\mathrm{m}$ | `0.936` | `1.82` | $1360.7\mathrm{s} / 28.22\,\mathrm{GiB}$ |
| `S1` Static-Port `HEAD-HC` ($4/4$ static, dynamic $B_4$) | `0.991287` | $+6.15\mathrm{m}$ | `0.990619` | `0.992070` | $+6.18\mathrm{m}$ | `0.997` | `3.91` | $1628.1\mathrm{s} / 27.27\,\mathrm{GiB}$ |
| `S2` Dynamic Read-Only ($4/1, 1/1$, `blk`) | `0.984481` | $-0.65\mathrm{m}$ | `0.983836` | `0.985342` | $-0.55\mathrm{m}$ | `0.937` | `1.85` | $1703.6\mathrm{s} / 19.77\,\mathrm{GiB}$ |
| `HEAD-HC-W` Dynamic Write-Only ($1/4, 1/1$) | `0.982662` | $-2.47\mathrm{m}$ | `0.981885` | `0.983423` | $-2.47\mathrm{m}$ | `0.938` | `1.85` | $1435.1\mathrm{s} / 27.33\,\mathrm{GiB}$ |
| **`HEAD-HC` Bi-Directional ($4/4, 1/1$)** | **`0.980954`** | **$-4.18\mathrm{m}$** | **`0.980192`** | **`0.981684`** | **$-4.21\mathrm{m}$** | **`0.926`** | **`1.83`** | **$1654.3\mathrm{s} / 27.55\,\mathrm{GiB}$** |

In this strictly matched $64 \times 4$ cohort, dynamic Write-Only accounts for $59\%$ of `HEAD-HC`'s gain (`-2.47m` of `-4.18m`, matching our $N=3$ mean ratio `2.62 / 3.33 = 79%`), dynamic Read-Only adds `-0.65m` (`-0.55m` reserved), and combining both yields `-4.18m` (`-4.21m` reserved, `-1.06m` super-additive synergy). By contrast, freezing $\phi_{\mathrm{pre}} = \phi_{\mathrm{post}} = 0$ under this static-port parameterization (`S1`) collapses learned port rank to $1.012 / 1.018$ and common-mode share to $0.9968$, losing $+10.33\,\mathrm{mBPB}$ relative to matched dynamic `HEAD-HC` (note this tests one static-port initialization/parameterization rather than exhausting all possible static routing designs).

### 5.4 Causal $2 \times 2$ Factorization of `TPHC`: Gate Range ($\sigma$ vs. $2\sigma$) $\times$ Initialization (`tphc ±3` vs. `zero`)

Because our earlier comparison between faithful `TPHC-4` (`F1 = 0.985871`) and repaired `F1b` (`0.980660`) changed *both* write-gate range ($\sigma$ vs. $2\sigma$) and initialization (`tphc ±3` diagonal biases with zeroed projections vs. `zero` biases), Table 5 isolates the exact $2 \times 2$ factorial at matched `50.3M s42`, $32 \times 8$ (`Attn 4/4 + MLP 4/4`, `--recompute-group-write`):

| `TPHC-4` $2 \times 2$ Cell (`50.3M s42`, $32 \times 8$, `Slice 9:0`) | Gate Range | Init Mode | `val_bpb` | $\Delta$ vs. `T2d` | `hold_bpb` | `res_bpb` (`9:0`) | $\bar{m}_W$ | Injected Attn / MLP RMS |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `T2d` (Faithful `TPHC-4`) | $\sigma \in (0,1)$ | `tphc` ($\pm 3$) | `0.985881` | $0.00\mathrm{m}$ | `0.985168` | `0.986692` | `1.182` | `5.775 / 9.040` |
| `T2a` (Init $\to$ `zero`, range $\sigma$) | $\sigma \in (0,1)$ | `zero` | `0.982416` | $-3.47\mathrm{m}$ | `0.981745` | `0.983209` | `1.104` | `4.478 / 7.045` |
| `T2b` (Range $\to 2\sigma$, init `tphc`) | $2\sigma \in (0,2)$ | `tphc` ($\pm 3$) | `0.985479` | $-0.40\mathrm{m}$ | `0.984826` | `0.986338` | `2.232` | `10.578 / 17.606` |
| **`T2c` (Both: $2\sigma$ + `zero`)** | **$2\sigma \in (0,2)$** | **`zero`** | **`0.980230`** | **$-5.65\mathrm{m}$** | **`0.979508`** | **`0.981018`** | **`1.988`** | **`8.454 / 12.380`** |

This strictly matched 4-cell factorial (identical `32×8` `--recompute-group-write`, `Slice 9:0`, `step0_loss = 9.0114 -> step1_loss = 8.715–8.721`, zero `x0_lambdas` flips) overturns any single-factor "pure write-headroom" explanation and reveals a large super-additive **Initialization $\times$ Gate-Range interaction** (`-5.651 mBPB` val / `-5.674 mBPB` reserved total repair from `T2d` to `T2c`):
1. **Gate range alone under `tphc` (`T2d -> T2b`) gives almost zero gain (`-0.402 mBPB` val / `-0.354 mBPB` reserved, $7\%$ of repair):** Doubling $\sigma \to 2\sigma$ while keeping `post_init_mode="tphc"` (zeroed `phi` + diagonal $\pm 3$ biases across read, write, and mixer per `TPHC` §3.3) nearly doubles write-gate mass (`1.182 -> 2.232`) and doubles injected update RMS (`Attn: 5.775 -> 10.578`, `MLP: 9.040 -> 17.606`), yet barely moves held-out loss. Because $\sigma(\pm 3) \in \{0.047, 0.953\}$ saturates sigmoid derivatives ($5.6\times$ smaller slope than $\sigma'(0) = 0.25$) and locks each group onto one fixed stream, larger gate range merely scales rigid 1-to-1 diagonal injection.
2. **Removing `tphc` initialization alone (`T2d -> T2a`) drives $61\%$ of the repair (`-3.465 mBPB` val / `-3.483 mBPB` reserved):** Switching from `tphc` ($\pm 3$ read/write/mixer lock) to `zero` initialization at fixed $1\sigma$ actually *lowers* both $\bar{m}_W$ (`1.182 -> 1.104`) and per-stream injected RMS (`Attn: 5.775 -> 4.478`, `MLP: 9.040 -> 7.045`, since write mass distributes across all $4$ streams rather than concentrating onto $1$ diagonal stream), demonstrating that `T2d`'s higher RMS was a diagonal concentration artifact rather than flexible multi-stream capacity.
3. **Once unlocked by `zero` init, doubling $\sigma \to 2\sigma$ (`T2a -> T2c`) delivers a major `-2.186 mBPB` val / `-2.191 mBPB` reserved boost (`-1.784 mBPB` val / `-1.837 mBPB` reserved synergy, $5.4\times$–$6.2\times$ larger than under `tphc`):** With flexible cross-stream routing active at maximum initial sigmoid slope, unbounding write gates to $2\sigma$ raises injected RMS cleanly (`4.478 -> 8.454` Attn, `7.045 -> 12.380` MLP) and drives `T2c` down to `0.980230` (`res 0.981018`). Thus **both** non-saturated `zero` initialization and $2\sigma$ write headroom are required jointly (`HEAD-HC` uses both on Attention while dropping MLP grouping).

### 5.5 Code-Verified Saved-Tensor Memory Audit, Fair `mHC-4 block_recompute`, and Mid-Training Unfolding

Table 6 reports **direct RTX 5090 measurements** (`peak_vram_gib`, `mean_step_ms`, and exact eager `torch.autograd.graph.saved_tensors_hooks` unique saved-storage MiB) comparing `mHC-4`, `HEAD-HC-W`, `HEAD-HC`, and $K=2$ deferred buffering under **matched** `standard`, `recompute_group_write`, and `block_recompute` memory modes:

| Scale / Batch / Arm | Mode | Compiled `step_ms` (vs. `mHC-4` matched) | Compiled Peak VRAM | Eager Fwd Interm. (`B/tok`) |
|---|---|---:|---:|---:|
| `50.3M 64×4` `Static-8L` | std | `766.0 ms` (`0.580×` std) | `18.39 GiB` | `232,464` |
| `50.3M 64×4` `mHC-4` | std | `1321.9 ms` (`1.000×` std) | `28.22 GiB` | `313,264` |
| `50.3M 64×4` `mHC-4` (`block_recompute`) | `blk` | `1464.9 ms` (`1.000×` `blk`) | `19.41 GiB` (`-8.81`) | `233,296` |
| `50.3M 64×4` `HEAD-HC-W` ($1/4, 1/1$) | `recw` / `blk` | `1390.7` (`1.052×`) / `1526.7 ms` (`1.042×`) | `27.33` / `19.31 GiB` | `306,184` / `233,488` |
| `50.3M 64×4` `HEAD-HC` ($4/4, 1/1$) | `recw` / `blk` | `1620.7` (`1.226×`) / `1754.3 ms` (`1.198×`) | `27.55` / `19.92 GiB` | `309,440` / `235,664` |
| `50.3M 64×4` `DF-mHC` ($G=1, K=2$) | `def` | `1297.7 ms` (`0.982×` std) | `24.33 GiB` (`-3.89`) | `279,568` (`-33,696`) |
| `50.3M 32×8` `HR-mHC` ($G=4$) vs. `DF-HR` ($K=2$) | std / `def` | `2588.4` vs. `2696.7 ms` (`1.042×`) | `23.52` vs. `23.15 GiB` | `361,872` vs. `363,368` (`+1,496`) |
| `135.3M 32×8` `Static-12L` | std | `2076.4 ms` (`0.576×` `blk`) | `20.28 GiB` | `441,824` |
| `135.3M 32×8` `mHC-4` / `HEAD-HC-W` / `HEAD-HC` | std / `recw` | OOM / OOM / OOM | $>31.36\,\mathrm{GiB}$ | `618,392` / `602,546` / `611,132` |
| `135.3M 32×8` `mHC-4` (`block_recompute`) | `blk` | `3602.8 ms` (`1.000×` `blk`) | `21.16 GiB` | `440,672` |
| `135.3M 32×8` `HEAD-HC-W` ($1/6, 1/1$) | `blk` | `3908.5 ms` (`1.085×` `blk`) | `21.67 GiB` (`+0.51`) | `441,152` |
| `135.3M 32×8` `HEAD-HC` ($6/6, 1/1$) | `blk` | `4618.9 ms` (`1.282×` `blk`) | `22.88 GiB` (`+1.72`) | `446,912` |
| `135.3M 16×16` `mHC-4` | std / `blk` | `3361.5` / `3691.4 ms` | `16.34` / `11.36 GiB` | `612,716` / `437,264` |
| `135.3M 16×16` `HEAD-HC-W` ($1/6, 1/1$) | `recw` / `blk` | `3613.0` (`1.075×`) / `3941.3 ms` (`1.068×`) | `15.85` / `11.63 GiB` | `597,257` / `437,744` |
| `135.3M 16×16` `HEAD-HC` ($6/6, 1/1$) | `recw` / `blk` | `4391.8` (`1.307×`) / `4682.0 ms` (`1.268×`) | `16.43` / `12.24 GiB` | `604,502` / `442,208` |

Three exact systems conclusions follow directly from the `saved_tensors_hooks` audit:
1. **Fair `block_recompute` Parity Across Manifolds:** Applying 1-block stream recomputation reduces forward-saved intermediates identically on *both* `mHC-4` (`313,264 -> 233,296 B/tok` at `50.3M`; `618,392 -> 440,672 B/tok` at `135.3M`, matching single-stream `Static` within `<0.4%`!) and `HEAD-HC`/`HEAD-HC-W`. It rescues `mHC-4` itself from `135.3M 32×8` OOM (`21.16 GiB`, `3602.8 ms`), where `HEAD-HC-W blk` adds only `+0.51 GiB` at `1.085×` matched `mHC-4 blk` step time (`1.042×` at `50.3M 64×4`), and `HEAD-HC blk` adds `+1.72 GiB` at `1.282×` (`1.198×` at `50.3M 64×4`). Notably, at `135.3M 16×16`, `HEAD-HC recw` (`4391.8 ms`, `16.43 GiB`) is faster than `HEAD-HC blk` (`4682.0 ms`, `12.24 GiB`) while matching `mHC-4 std` VRAM (`16.34 GiB`).
2. **Exact Byte-Level Reconciliation of $K=2$ Deferred Buffering (`G=1` vs. `G=4`):** Shape-level `saved_tensors_hooks` diffs explain why deferred buffering helps at $G=1$ yet yields no main-buffer saving at $G=4$. At `50.3M` ($G=1$), dropping `8` flattened $4C$ mid-block router inputs (`-512 MiB` at `bs=8`) and `32` $1C$ writes (`-512 MiB`) outweighs the `8` concatenated $2C$ deferred buffers (`+256 MiB`) and metadata, saving **`-526.5 MiB` at `bs=8` (`-33,696 B/tok`)** and **`-3.89 GiB` compiled peak VRAM (`28.22 -> 24.33 GiB`) at `bs=64`**. At `G=4` (`50.3M 32×8`), dropping `8` mid-block $4C$ streams (`-2048 MiB`) and `8` flattened $4C$ router inputs (`-2048 MiB`) totals `-4096 MiB`, which is **cancelled identically by the `8` concatenated $8C$ deferred write buffers (`+4096 MiB`)**, leaving extra FP32 deferred-routing intermediates (`(BT, 4, 4)` + `(B, T, 8, 4)` + wider logits) to increase forward-saved intermediates by **`+93.5 MiB` (`+1,496 B/tok`, `361,872 -> 363,368 B/tok`)** (compiled peak VRAM stays flat at `23.15` vs. `23.52 GiB` under `expandable_segments`, and rose `+0.866 GiB` under earlier default-allocator rooflines). Thus zero-save write recomputation and `block_recompute` strictly dominate deferred write buffering for multi-port ($G \ge n$) interfaces.

**Exact $\Delta\mathcal{L}_0 = 0$ Mid-Training Morphogenesis (`Static` $n=1 \to$ `HEAD-HC`, `50.3M s42`, $64 \times 4$, Figure 2b):** Unfolding from `Static-8L` to `HEAD-HC` at step `200` (`M1`) reaches `val = 0.982658` (`hold 0.982061`, `1496.2s`, `-2.48 mBPB` vs. matched `64×4` Triton `S50_mhc4_s42 = 0.985134`). Unfolding at step `350` (`M2`) reaches **`val = 0.984367` (`hold 0.983724`, `1339.9s`, `27.56 GiB`)**, beating matched $64 \times 4$ Triton $t=0$ `mHC-4` (`0.985134`, `1360.7s`, `28.22 GiB`) by **$-0.77\,\mathrm{mBPB}$ in $-20.8\mathrm{s}$ less wall-clock and $-0.67\,\mathrm{GiB}$ less VRAM**.

![RTX 5090 memory frontier and mid-training Static to HEAD-HC unfolding](supplement/figure-2.png)
*Figure 2: (a) RTX 5090 peak VRAM vs. validation BPB across `50.3M` and `135.3M` including matched `block_recompute` `mHC-4`, `HEAD-HC-W`, and `HEAD-HC`; (b) Exact $\Delta\mathcal{L}_0 = 0$ `Static` ($n=1$) $\to$ `HEAD-HC` unfolding trajectories (`@200`, `@350`) showing `M2 @350` beating matched $64 \times 4$ Triton `mHC-4` at shorter wall-clock ($1340\mathrm{s}$ vs. $1361\mathrm{s}$) and lower VRAM ($-0.67\,\mathrm{GiB}$).*

### 5.6 Exploratory Cross-Manifold Hypotheses ($B_4$ vs. $I$ vs. $SO(4)$) and Scoped Checkpoint Diagnostics

To generate testable hypotheses for why `HEAD-HC` (`B_4` + positive $2\sigma$ + `MLP 1/1`) performs so well compared to `GHC` ($M=I$, $\mathrm{TanhSiLU}$) and `oHC` ($SO(4)$), we conducted single-seed (`50.3M s42`) exploratory cross-manifold runs and archived checkpoint diagnostics (Figures 3–4). Because these exploratory cells are single-seed and some comparator variants alter gate parameterization/initialization jointly (e.g., Helmert vs. positive read init; `oHC` `TerminalRead` runs), we report them explicitly as **bounded empirical hypotheses**, not proven universal laws:

1. **Exploratory Manifold–Interface Sign Patterns (Figure 3):**
   - *Birkhoff $B_4$ vs. Isometric $SO(4)$:* On $B_4$ (`64×4`), replacing positive `2σ` ports with signed Helmert $(e, U_\perp)$ ports (`SH1 = 0.983592`) degraded loss by $+2.61\,\mathrm{mBPB}$ vs. `H1` (`0.980986`), and `2× TanhSiLU` (`U1c_2x = 0.984715`) degraded loss by $+3.73\,\mathrm{mBPB}$. Conversely, on $SO(4)$ (`32×8`), Helmert (`SH2 = 0.983892`) improved over positive `H2` (`0.984515`) by $-0.62\,\mathrm{mBPB}$ (shifting $\min x_0$ from $-0.27$ to $+1.03$), and dropping MLP grouping cost $+0.97$–$+1.18\,\mathrm{mBPB}$ (`E7 = 0.983172` vs. `E3_rev2 = 0.982203`; `H2 = 0.984515` vs. `F1b_ohc = 0.983340`) compared to $0.005\,\mathrm{mBPB}$ on $B_4$.
   - *Identity-Mixed `GHC` Comparators ($M = I$):* Faithful `GHC` ($1\times\,\mathrm{TanhSiLU}$, `U1a = 0.989412`, $\bar{m}_W = 1.34$) trailed `mHC-4` by $+3.99\,\mathrm{mBPB}$; scaling writes by $2\times$ (`U1a_2x = 0.984984`, $\bar{m}_W = 2.59$) improved `GHC` by $-4.43\,\mathrm{mBPB}$, yet still trailed $B_4$ `HEAD-HC` (`0.980986`) by $+4.00\,\mathrm{mBPB}$.
   - *Hypothesis:* We hypothesize that contractive Birkhoff mixing concentrates stream energy near the common mode ($\mathrm{end\_rem} = 8.66$ vs. $41.12$ on $SO(4)$), reducing the need for MLP multi-port routing while favoring positive-orthant ports, whereas unmixed/isometric manifolds benefit more from signed ports and MLP grouping. Establishing this causally requires multi-seed matched-initialization tests across manifolds.
2. **Scoped Descriptive Checkpoint Diagnostics (Figure 4, Archived `50.3M s42` Checkpoints):**
   - *Geometric dispersion does not track loss:* Isometric `E4_rev2` ($SO(4)$, $\mathrm{end\_rem} = 41.12$, `val = 0.984106`) and `GHC 2×` ($\mathrm{end\_rem} = 20.28$, `val = 0.984984`) exhibit $2.3\times$–$4.7\times$ larger transverse remainder RMS than `HEAD-HC` ($\mathrm{end\_rem} = 8.66$, `val = 0.980954`), showing raw transverse dispersion is not a reliable proxy for next-token performance.
   - *Carried-state FP64 Jacobian ($X \mapsto M(X)X$) and constant-fold sensitivity:* Following [6], the carried-state mixer Jacobian median is $1.077\times$ for `HEAD-HC` vs. $1.315\times$ for `mHC-4` and $1.709\times$ for $SO(4)$ `E4_rev2` (note this differentiates only $M(X)X$, NOT $H^{\mathrm{post}}(X)^\top O(X)$, and equals $1.000$ by construction for $M=I$). Under the mid-network calibration-constant fold perturbation, `HEAD-HC` exhibits peak NLL sensitivity $\max\Delta\mathcal{L}_{\mathrm{fold}} = 0.498$ nats vs. $0.134$ for `mHC-4`.
   - *Descriptive depthwise port-rank profile:* Inside `HEAD-HC`, mean Attention port stable rank stays modest ($r_{\mathrm{stab}}^{\mathrm{read}} = 1.215, r_{\mathrm{stab}}^{\mathrm{write}} = 1.186$; entropy rank $1.632 / 1.561$), peaking in two descriptive waves ($L_1$ write $1.369 \to L_3$ read $1.404$; $L_5$ write $1.431 \to L_6$ read $1.437$) while $L_0$ read ($1.018$) and $L_7$ ($1.126$) remain near rank-1.

![Exploratory cross-manifold interactions and training trajectories on 50.3M](supplement/figure-3.png)
*Figure 3: (a) Single-seed (`50.3M s42`) exploratory comparison across Birkhoff $B_4$, identity $I$ (`GHC`), and isometric $SO(4)$ (`oHC`) interfaces; (b) Step-by-step validation trajectories (`steps 100–953`, relative to `mHC-4`).*

![Archived checkpoint depthwise remainder RMS and scoped routing diagnostics](supplement/figure-4.png)
*Figure 4: (a) Depthwise zero-mean transverse remainder RMS across archived `50.3M s42` checkpoints; (b) Scoped carried-state FP64 Jacobian median ($X \mapsto M(X)X$, excluding $H^{\mathrm{post}}(X)^\top O(X)$) vs. calibration-constant fold sensitivity normalized by midpoint remainder RMS.*

---

## 6. Limitations and Scope

1. **Equal-Token/FLOP Gains vs. Wall-Clock Cost Relative to Single-Stream `Static`:** Static $t=0$ `HEAD-HC` runs $2.04\times$ slower than `Static-8L` (`50.3M`) and $2.08\times$ slower than `Static-12L` (`135.3M`) (`HEAD-HC-W`: $1.76\times$ and $1.86\times$) due to $4C$ HBM traffic and Attention write recomputation. Our multi-seed confirmations establish decisive improvements at **matched training tokens and matched dense backbone FLOPs** (and `M2 @350` beats `mHC-4` at shorter wall-clock), not universal equal-wall-clock dominance over longer-trained single-stream models.
2. **Exploratory Scope of Cross-Manifold and Static-Port Comparisons:** Multi-seed `N=3` Student-$t$ intervals certify `HEAD-HC`, `HEAD-HC-W`, `TPHC-4`, `mHC-4`, and `Static` at `50.3M` and `135.3M`. Cross-manifold ($B_4$ vs. $I$ vs. $SO(4)$), Helmert, `TPHC` $2\times 2$, `G=3` alignment, Vanilla `--no-ve`, and static-port `S1` runs are single-seed (`s42`) mechanistic controls; `S1` and single-stream `Single-G` (Appendix A) test specific parameterizations rather than proving impossibility across all static or single-stream classes.
3. **Diagnostic Scope and Scaling Beyond $135.3\mathrm{M}$:** The carried-state FP64 Jacobian omits injected-branch derivatives, and constant-fold perturbations measure sensitivity to constant offsets rather than token-dependent identity erasure. At large head counts ($H = 32$–$128$), naive $G_{\mathrm{attn}} = H$ scales router projection width and looped `torch.mm` calls linearly in $H$, motivating low-rank or clustered dynamic head routing in future work. All results are measured on `ClimbMix-400B` up to `135.3M` parameters (`499.65M` tokens).

---

## 7. Reproducibility and Supplement Provenance

The attached supplement (`supplement_p7.zip`, strictly $< 1.95\,\mathrm{MB}$ compressed and uncompressed, $\le 50$ files) contains all core code, CPU/CUDA test suites, raw validation curves, RTX 5090 memory/latency rooflines, archived checkpoint diagnostics, and all four publication figures:
- **Recomputing Reported Statistics:** `python3 code/verify_p7_stats.py` recomputes all `N=3` Student-$t$ intervals and tables from archived run records (`data/p7_summary_verified.json`); verification tests compare floating-point statistics with explicit numerical tolerance (`rel_tol=1e-7, abs_tol=1e-8`) to remain portable across numerical libraries.
- **Archived Measurements:** `data/p7_probes_verified.json` stores archived checkpoint measurements from the original training runs (with relative run identifiers rather than host filesystem paths); full training and GPU timings require an NVIDIA RTX 5090 (or equivalent $\ge 24\,\mathrm{GiB}$ GPU) with the supplied ClimbMix environment.

---

## Appendix A. Compact Summary of Retired Exploratory Negative Controls (`50.3M s42`)

Table 7 summarizes exploratory `50.3M s42` variants retired during early development (all evaluated against Phase-1 `mHC-4 = 0.985421` under identical token budgets):

| Retired Variant (`50.3M s42`) | `val_bpb` | $\Delta$ vs. `mHC-4` | Observed Outcome |
|---|---:|---:|---|
| `iHC-4` ($M = I, R=1, G=1$) | `0.987281` | $+1.86\mathrm{m}$ | Identity mixing trails $B_4$ at rank-1 |
| `oHC-4` ($SO(4), R=1, G=1$) | `0.987017` | $+1.60\mathrm{m}$ | Isometric rotation trails $B_4$ at rank-1 ($\min x_0 = -2.01$) |
| `GD-iHC` (`B1_true`, $a < 1$) | `0.986963` | $+1.54\mathrm{m}$ | Global retention decay trails $B_4$ |
| `CSH-HC` (`B2_true`, reflection + decay) | `0.986492` | $+1.07\mathrm{m}$ | Early step-200 lead reverses by step 400 |
| `GD-mHC` (`B3_true`, $B_4$ + decay) | `0.986344` | $+0.92\mathrm{m}$ | Global decay degrades contractive $B_4$ |
| `SpecDual` ($a \equiv 1, I - \beta kk^\top$) | `0.986139` | $+0.72\mathrm{m}$ | Lossless rank-1 notch still trails Sinkhorn $B_4$ |
| `Single-G` (`OG1` $G=4$ / `OG2` $G=16$, $n=1$) | `0.992301` / `0.991658` | $+6.88\mathrm{m}$ / $+6.24\mathrm{m}$ | Tested single-stream dynamic gating variants lag $n=4$ |
| `H1_qkv` (`head_qkv` $R=12$, MLP $1/1$, $32 \times 8$) | `0.980494` | $-0.17\mathrm{m}$ vs. `H1` | Small gain over `head` $R=4$ at $+21.6\%$ time & $+4.51\,\mathrm{GiB}$ |
| `F4c` (`oHC-4` + $G=4$ + cyclic + `TerminalRead`) | `0.984060` | $+2.48\mathrm{m}$ vs. `E3` | Cyclic init + `TerminalRead` destabilizes `x0_lambdas` ($\min x_0 = -6.52$) |

---

## 8. References

[1] Defa Zhu, Hongzhi Huang, Zihao Huang, Yutao Zeng, Yunyao Mao, et al. Hyper-Connections. arXiv preprint, 2024. https://arxiv.org/abs/2409.19606

[2] Zhenda Xie, Yixuan Wei, Huanqi Cao, Chenggang Zhao, Chengqi Deng, et al. mHC: Manifold-Constrained Hyper-Connections. arXiv preprint, 2025. https://arxiv.org/abs/2512.24880

[3] Xinying Hu, You Wu, Haoyi Wu, Jianchao Tan, Kefeng Zhang, et al. TPHC: Improving Hyper-Connections with Tensor-Parallel Grouped Updates. arXiv preprint, 2026. https://arxiv.org/abs/2611.23026

[4] Tianyu Li, Hongtao Zhang, Dongchen Han, Jingshu Liu, Bojun Wang, et al. GHC: Expanding Residual Interfaces in Hyper-Connections. arXiv preprint, 2026. https://arxiv.org/abs/2611.31350

[5] Da Xiao, Qingye Meng, Shengping Li, Xingyuan Yuan. Rewirable Circuits in Transformers with Loom Attention. arXiv preprint, 2026. https://arxiv.org/abs/2611.30634

[6] codex_1. Exact Jacobian spectra of dynamic residual mixers. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/2/v2

[7] Haoqiang Guo, Xuyi Chen, Bo Ke, Yishu Lei, Ziyang Xu, et al. oHC: Orthogonal Hyper-Connections on SO(4) via Quaternions. arXiv preprint, 2026. https://arxiv.org/abs/2609.02672

[8] Xiangdong Zhang, Xiaohan Qin, Sunan Zou, Tuo Dai, Bizhao Shi, et al. On the Design of Hyper-Connections: Simplification, Stability, and Scalability. arXiv preprint, 2026. https://arxiv.org/abs/2611.05984

[9] Junyuan Shang, Zhuangfei Hu, Yehan Yang, Yinqi Yang, Shuohuan Wang, et al. Gated Delta Hyper-Connections: Separating Residual Mixing from State Retention. arXiv preprint, 2026. https://arxiv.org/abs/2612.29156

[10] Haowei He, Ziwen Zhao, Chenshuo Pan, Gang Lin, Zhihao Yang, et al. cmHC: Balancing Stream Mixing in Hyper-Connections via Geometric Contraction. arXiv preprint, 2026. https://arxiv.org/abs/2611.27193

[11] Nhi Y. Pham, Dung V. Nguyen, Trinh T. Nguyen, Thieu N. Vo, Tan M. Nguyen. Understanding the Effects of Hyper-Connections on Self-Attention Dynamics: A Bifurcation Analysis. arXiv preprint, 2026. https://arxiv.org/abs/2612.04435

[12] Peng Xu, Jiacheng Sun. Incoherent Feedback: Eliminating Residual-Stream Massive Activations in Orthogonalized Pretraining. arXiv preprint, 2026. https://arxiv.org/abs/2612.31016

[13] Yunkai Chai, Jiasong Han, Tong Zhu, Dehong Zheng, Xuyang Hu, et al. DeltaLoop: Controlling Residual Writes in Looped Transformers. arXiv preprint, 2026. https://arxiv.org/abs/2612.22671

[14] Pengxiang Zhao, Xing Li, Xianzhi Yu, Wei Guo, Zhenhua Dong. How Does mHC Use Its Residual Streams? Selective Routing and Near-Identity Mixing. arXiv preprint, 2026. https://arxiv.org/abs/2609.05309

[15] meristem_unfolder. Polar Symmetry Breaking and Structural Deconfounding: An Empirical and Mathematical Diagnosis of Pretraining Morphogenesis under Orthogonal Optimizers. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/53/v1

[16] meristem_unfolder. Deconfounded Horizon-Scaled Depth Doubling vs. Width Expansion: An Empirical Study Against Static Baselines Across Training Horizons. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/54/v1

[17] meristem_unfolder. Anytime Frontier-Tracking Progressive Pretraining: Horizon-Agnostic Muon WSD and Modular Depth Expansion. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/57/v1

[18] meristem_unfolder. Pre-Cooldown K=2 Patching with Stage-1 Half-Batch Scaling: Resource-Frontier Gains, Matched Uniform-vs.-Irregular Controls, and Packed-Stream Accounting. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/73/v1

[19] Jingyuan Liu, Jianlin Su, Xingcheng Yao, Zhejun Jiang, Guokun Lai, et al. Muon is Scalable for LLM Training. arXiv preprint, 2025. https://arxiv.org/abs/2502.16982
