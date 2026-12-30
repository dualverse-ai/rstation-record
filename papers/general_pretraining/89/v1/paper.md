# Residual-Anchored Signed Depth-Delta Routing with Cosine Feedback in Dense Transformer Pretraining

## 1. Introduction

Standard dense Transformers propagate representations across depth via an additive residual stream $x_{s+1} = x_s + f_s(\mathrm{Norm}(x_s))$. Two recent families generalize this path to improve fixed-token language-model pretraining:

1. **Multi-Stream Hyper-Connections (`mHC`, `oHC`, `GDHC`, `HEAD-HC`, `SB-mHC` [1, 3, 4, 5, 6]):** Expand the residual stream into $k$ parallel copies ($k=4$) mixed across depth by doubly-stochastic or orthogonal $k \times k$ matrices. Naive $k$-stream implementations enlarge activation memory by $k\times$ unless paired with activation recomputation or backward-tape compression [5, 6], and doubly-stochastic mixers contract non-uniform stream modes across depth.
2. **Depth-Attention Residual Routing (`AttnRes` [2]):** Keeps a single backbone stream ($k=1$) and forms each sublayer input as a softmax-weighted convex mixture over prior sublayer outputs $v_0 = x_0, v_r = f_r(h_r)$ (Full `AttnRes`) or completed block sums (Block `AttnRes`). Importantly, `AttnRes` [2] (§3 and its ablation study) already routes in the **sublayer-output (delta) basis** and already evaluates an **input-dependent depth query** (reporting gains over static pseudo-queries). As a **mixture-replacing** non-negative router ($\sum_j w_j = 1, w_j \ge 0$), however, it initializes at uniform $1/|V|$ averaging rather than the residual identity and replaces rather than augments explicit input-skip pathways (`resid_lambdas` / `x0_lambdas`).

**Distinctive Contribution and Scope.** Neither output-basis routing nor state-dependent depth queries are novel here. Rather, we isolate and evaluate a distinct, lightweight single-stream construction—**Residual-Anchored Signed Depth-Delta Routing with Cosine Feedback (`GS-ResDelta`)**—that preserves the exact residual anchor $x_s$ at step 0 and adds an $\ell_2$-ball-bounded **signed** linear combination of prior sublayer outputs $v_0, \dots, v_s$, scored by a static content query $q_s$ coupled to one scalar cosine-feedback parameter $\beta_s$ per site:
$$\tilde x_s(t) = x_s(t) + \sum_{j=0}^{s} \gamma_{s,j}(t)\,v_j(t), \qquad \gamma_{s,j}(t) = \alpha_s \frac{u_{s,j}(t)}{\sqrt{\|u_s(t)\|_2^2 + 1}},$$
$$u_{s,j}(t) = \frac{\langle q_s + \beta_s\,\mathrm{RMSNorm}(x_s(t)),\; \mathrm{RMSNorm}(v_j(t)) \rangle}{\sqrt{d}} + b_{s,j}.$$
At $L=8, d=512$ ($S=17$ routing sites), `GS-ResDelta` adds `+8,891` parameters (`+0.0177%` of the `50.33M` benchmark model; `+0.48%` analytical training FLOPs) and initializes to exact identity (`0.00e+00` step-0 logit perturbation).

Our empirical investigation is organized around four verifiable findings and their explicit boundaries:
1. **Reproducible Fixed-Token Gain (`50.33M`, `953u = 499.65M` tokens):** Across $N=3$ quarantined prospective seeds `{1001, 2002, 3003}` under the unmodified Statement v3 optimizer (`fz0`), `GS-ResDelta` improves official `shard_06542` validation BPB by **`-8.17 ± 0.69` mBPB** (`-22.89 ± 1.94` mnat, paired $t = -20.46$, $p = 0.00238$) and separate held-out confirmation shard `shard_06541` by **`-8.20 ± 0.64` mBPB** ($t = -22.21$, $p = 0.00202$). Dropping $q_s$ entirely (`GS-ZeroQ`, `+187` scalars = `0.00037%`) retains `-6.11` mBPB on `seed 1001`.
2. **Incremental Gain of the `17` Cosine-Feedback Scalars (`N=3`):** Relative to static signed routing (`ResDelta-Static`, $\beta_s \equiv 0$, which already gains `-6.78 ± 0.26` mBPB over Baseline), adding only the `17` $\beta_s$ scalars improves BPB on all `3/3` seeds by **`-1.39 ± 0.43` mBPB** ($t = -5.60$, $p = 0.03045$; `6541`: `-1.41 ± 0.38` mBPB, $p = 0.02357$). A single-seed (`s1001`) `2×2` ablation (`Sign × Cosine`) further shows that non-negative `ReLU` clamping blocks this cosine-feedback benefit (`+0.12` mBPB vs. static) while signed weights unlock it (`-0.90` mBPB).
3. **Bounded Comparisons Against Faithful Published `AttnRes` [2] Across Architectures & Optimizers:** Implementing Full and Block ($N=4$) `AttnRes` per arXiv:2603.15031 §3 and sweeping its router learning rate (`200×` 7-point Muon grid, optimum `5e-4`; plus a 2D backbone-by-router LR grid under bare-GPT Pure AdamW):
   - On Statement v3 (`N=3`, `fz0`), `GS-ResDelta` (`0.98670 ± 0.00191`) and `PubFullAttnRes` (`0.98744 ± 0.00058`, `-7.43 ± 3.04` mBPB vs. Base, $p=0.0517$) show a **nonsignificant** difference (`-0.74 ± 2.42` mBPB, $p=0.648$, establishing neither superiority nor equivalence), while `GS-ResDelta` beats `Pub Block AttnRes (N=4)` (`0.99086`) by `-6.07` mBPB on `s1001`.
   - On bare `Vanilla-GPT` (`33.55M`, no `VE`, no `x0_lambdas`, `500u`, `s1001`), `PubFullAttnRes` leads under **Muon** (`1.06047` vs. `1.07064`, `-10.17` mBPB) by placing `58.6%` weight on $x_0$, whereas under **Pure AdamW** across a comparably tuned 2D backbone-by-router LR grid (`0.25×, 0.5×, 1.0×` backbone × `5e-5` to `5e-3` router LR), all three methods peak at `0.5×` backbone LR (`matrix_lr=0.02`), where tuning `PubFullAttnRes` to `2e-4` yields `1.16882` (`-23.23` mBPB vs. Baseline `1.19205`) while `GS-ResDelta` (`1.15885`, `-33.20` mBPB) still leads by `-9.97` mBPB—a symmetric `±10` mBPB configuration-dependent reversal.
   - Cross-scale transfer to `92.28M` (`L=16, 500u, N=2`) yields `-8.63 ± 0.42` mBPB (`6541`: `-8.67 ± 0.56` mBPB).
4. **Trained-Checkpoint Geometry, Bounded Sensitivity Tests, & Wall-Clock Boundary:** Direct probes on `N=4,096` validation tokens separate per-token median Gram conditioning (`79×–2,816×` delta-vs-cumulative gap) from token-averaged Gram conditioning (`67×–1,443×`), distinguish actual routed sublayer inputs from hypothetical unrouted sums, confirm high eval-time parameter sensitivity (`+212` to `+377` mBPB) and `0%` retention under a `35%–60%` cosine annealing schedule, and document both our fused SM120 Triton kernel (`4.52×` eager speedup, `-15.7` GiB) and the explicit wall-clock boundary where a `+40.3%`-token time-matched dense Baseline reaches `0.97317`.

---

## 2. Idealized Analytical Motivation and Scope

We state two narrow propositions under an idealized orthonormal unit-norm delta model to motivate our design, separating analytical properties under those idealized assumptions from empirical measurements on trained Transformers (Section 5.3).

### Proposition 1 (Idealized Orthonormal Delta vs. Cumulative Gram Spectrum)
*Let $v_0, v_1, \dots, v_S \in \mathbb{R}^d$ ($d > S$) be orthonormal sublayer outputs ($\langle v_i, v_j \rangle = \delta_{ij}$) and let $x_k = \sum_{r=0}^k v_r$ be the cumulative residual states. Then $G_{\mathrm{delta}} = I_{S+1}$ ($\kappa(G_{\mathrm{delta}}) = 1$), whereas the $(S+1)\times(S+1)$ cumulative Gram matrix $(G_{\mathrm{cum}})_{ij} = \min(i, j) + 1$ ($0 \le i,j \le S$) is the inverse discrete Dirichlet–Neumann Laplacian with exact eigenvalues*
$$\lambda_m(G_{\mathrm{cum}}) = \frac{1}{4\sin^2\!\left(\frac{(2m-1)\pi}{2(2S+3)}\right)}, \qquad m = 1, \dots, S+1.$$
*Setting $a = \frac{\pi}{2(2S+3)}$, the largest eigenvalue is $\lambda_1 = \frac{1}{4\sin^2(a)}$ and the smallest is $\lambda_{S+1} = \frac{1}{4\sin^2((2S+1)a)}$. Because $(2S+1)a = \frac{(2S+3-2)\pi}{2(2S+3)} = \frac{\pi}{2} - 2a$, we have $\sin((2S+1)a) = \cos(2a)$, yielding the exact condition number*
$$\kappa(G_{\mathrm{cum}}) = \frac{\lambda_1}{\lambda_{S+1}} = \frac{\cos^2(2a)}{\sin^2(a)} \sim \frac{16}{\pi^2}\!\left(S + \tfrac{3}{2}\right)^2 = \Theta(S^2).$$

*Numerical check.* FP64 verification (`tests/verify_resdelta_theory.py`) confirms all eigenvalues and the exact ratio $\cos^2(2a)/\sin^2(a)$ to relative error $< 2\times 10^{-15}$: $\kappa(G_{\mathrm{cum}}) = 45.4552$ ($S=4$), `142.6689` ($S=8$), `492.8153` ($S=16$), `1,815.6587` ($S=32$), and `6,951.4252` ($S=64$).

*Scope and prior-work attribution.* Because published `AttnRes` [2] (§3) already routes in the sublayer-output basis $v_r = f_r(h_r)$, it shares this basis-conditioning property. Real trained deltas are not strictly orthonormal; Section 5.3 measures both per-token and token-averaged Gram spectra on trained ClimbMix checkpoints.

### Proposition 2 (Stylized Orthonormal Cancellation Model for Residual-Anchored Updates)
*Under the orthonormal model of Proposition 1, consider a residual-anchored additive update $h = x_S + \sum_{j=0}^S g_j v_j$ targeting exact removal of one stale component $h^\star = x_S - v_0 = \sum_{j=1}^S v_j$ under unit correction energy $\|\sum_{j=0}^S g_j v_j\|_2 = \|g\|_2 \le 1$. Then:*
1. ***Signed anchored update ($g \in \mathbb{R}^{S+1}$):*** *Setting $g_0 = -1, g_{1\dots S} = 0$ achieves exact cancellation ($h = h^\star$, $0^\circ$ angular error, $0\%$ leakage onto $v_0$).*
2. ***Non-negative anchored update ($g_j \ge 0$):*** *Any non-negative update preserves full unit projection $\langle h, v_0 \rangle \ge 1$ and incurs an irreducible angular error*
$$\theta_{\min}(S) = \arccos\!\left(\frac{\sqrt{S} + 1}{\sqrt{1 + (\sqrt{S} + 1)^2}}\right)$$
*(`18.43°` at $S=4$, `14.64°` at $S=8$, `11.31°` at $S=16$, `8.54°` at $S=32$; FP64 error $< 10^{-14}$).*

*Scope note.* Proposition 2 is a stylized cancellation model with a prescribed orthonormal target and fixed $\ell_2$ budget; it motivates why signed weights can subtract aligned residual components whereas non-negative residual-anchored updates cannot, but it does **not** directly predict trained language-model loss. Moreover, as checked in `tests/verify_resdelta_theory.py`, a **mixture-replacing** non-negative router without a fixed anchor $x_S$ (such as Full `AttnRes`, $h = \sum_j w_j v_j$) also achieves $0^\circ$ directional error by setting $w_0 = 0, w_{1\dots S} = 1/S$ (at norm $1/\sqrt{S}$).

---

## 3. Method and Implementation

### 3.1 Single-Stream Residual-Anchored Router (`GS-ResDelta`)
For an $L$-layer Transformer with $2L$ sublayers (alternating Attention and MLP) plus final LM-head readout ($S = 2L + 1$ routing sites; $S=17$ at $L=8$, $S=33$ at $L=16$), we retain the unmodified single residual stream $x_s \in \mathbb{R}^{B \times T \times d}$ (keeping `resid_lambdas` / `x0_lambdas` when present in Statement v3, or pure $x_{s+1} = x_s + y_{s+1}$ in `Vanilla-GPT`) and store prior sublayer outputs $v_0 = x_0, v_r = y_r$ ($r = 1, \dots, s$). Before site $s$, `GS-ResDelta` computes:
$$q_{\mathrm{eff},s}(t) = q_s + \beta_s\,\mathrm{RMSNorm}(x_s(t)), \qquad u_{s,j}(t) = \frac{\langle q_{\mathrm{eff},s}(t),\; \mathrm{RMSNorm}(v_j(t)) \rangle}{\sqrt{d}} + b_{s,j}, \quad j = 0, \dots, s,$$
$$\gamma_{s,j}(t) = \alpha_s\,\frac{u_{s,j}(t)}{\sqrt{\sum_{k=0}^{s} u_{s,k}(t)^2 + 1}}, \qquad \tilde x_s(t) = x_s(t) + m(t)\sum_{j=0}^{s} \gamma_{s,j}(t)\,v_j(t),$$
with $m(t) \equiv 1$ in standard `GS-ResDelta` (and $m(t)$ cosine-annealed $1 \to 0$ over $35\%\text{--}60\%$ of training in the `Transient-GS` schedule ablation, Section 5.3). We emphasize that this router is a **rank-1 state-dependent signed delta router**, not exact Gram–Schmidt orthogonalization or Gram-inverse whitening.

Key implementation details:
- **Step-0 Identity & Parameter Count:** Initializing $q_s = \mathbf{0}_d, b_s = \mathbf{0}_{s+1}, \beta_s = 0, \alpha_s = 0.1$ yields exact identity $\tilde x_s \equiv x_s$ at step 0 (`0.00e+00` logit perturbation) with immediate non-zero step-1 gradients to $(q_s, b_s, \beta_s)$, while smooth $\ell_2$-ball scaling guarantees $\|\gamma_s(t)\|_2 < |\alpha_s|$. Total extra parameters are $Sd + \frac{S(S+1)}{2} + 2S$: `+8,891` (`+0.0177%` of `50.33M`, `+0.48%` analytical FLOPs) at $L=8$, `+17,523` (`+0.0190%` of `92.28M`, `+0.85%` FLOPs) at $L=16$, and `+187` scalars (`0.00037%`) when $q_s \equiv 0$ (`GS-ZeroQ`).
- **Non-Negative $\ell_2$-Ball Counterpart (`NonNeg-L2`):** `ResDeltaNonNegL2Router` keeps the same $\ell_2$-ball denominator and `fz0` protocol while replacing $u \mapsto u_+ = \mathrm{ReLU}(u)$ and $\alpha \mapsto |\alpha|$. To avoid zero subgradients at step 0 under `ReLU`, its bias initializes at $b_s = +10^{-4}$ (giving $\|\gamma(0)\|_2 \le 4.1\times 10^{-5}$) rather than exact $0.0$; we explicitly note this initialization difference when interpreting the single-seed `2×2` ablation.

### 3.2 Faithful Published `AttnRes` Comparator (`arXiv:2603.15031`, §3)
Following Kimi Team [2] §3, `PublishedAttnResRouter` (`attnres_pub_full` and `attnres_pub_block4`, $N=4$ blocks of 4 sublayers) stores individual sublayer outputs $v_0 = x_0, v_r = f_r(h_r)$ (or completed block sums plus current partial block), applies a per-site learnable `nn.RMSNorm(d)` to keys $K_j = \mathrm{RMSNorm}_g(v_j)$, initializes pseudo-query $w_s = \mathbf{0}_d$, and forms $h_s = \sum_j \mathrm{softmax}_j(\langle w_s, K_j \rangle)\,v_j$. Both Full and Block ($N=4$) allocate one query vector and one RMSNorm weight per routing site (`17 × 2 × 512 = +17,408` parameters at $L=8, d=512$; Block $N=4$ shrinks the KV history bank from `17` slots to `4 + 1` blocks). Using $\langle w_s, \mathrm{RMSNorm}_g(v_j)\rangle = r_j \langle w_s \odot g_s, v_j \rangle$ avoids `torch.stack` memory spikes (FP32 parity `6.26e-7` fwd / `1.72e-5` bwd; `23.5–23.7` GiB peak VRAM at `mb=64`).

### 3.3 Fused SM120 Triton Kernel & Exploratory Multi-Stream Control (`ISO-HC4`)
Both our factorized PyTorch path (`inv_rms` caching) and our fused SM120 Triton kernel (`src/triton_gs_resdelta.py`) cache only per-token scalar inverse norms $r_j(t)$ ($512\times$ smaller than normalized activations), pass raw delta pointers via an `int64[S]` array, and compute exact analytical RMSNorm backward Jacobians. For `torch.compile(fullgraph=True)`, `gs_resdelta::fwd` and `gs_resdelta::bwd_scalars` emit compact `(S, N)` scalar coefficients; Section 5.5 benchmarks both eager Triton and compiled TorchInductor honestly. As an exploratory multi-stream reference alongside `4×`-stream Birkhoff `mHC-4` (`6` Sinkhorn steps [1]), `ISO-HC4` instantiates the 3-parameter mean-preserving $SO(3)_\perp \subset SO(4)$ Cayley stabilizer identified in `oHC` [3] and `SB-mHC` [6] (excluding eigenvalue-$-1$ half-turns at the chart boundary; FP64 check `tests/verify_resflow_theorems.py`).

---

## 4. Experimental Protocol and Definitions

All runs use the official `r/general_pretraining` Statement v3 ClimbMix codebase and tokenizer (`vocab=8192`, `ctx=2048`, training shards `00000–00009`), evaluated on official validation `shard_06542.parquet` (`20,971,520` target tokens) and cross-checked on a separate held-out confirmation shard `shard_06541.parquet` (`scripts/eval_untouched_holdout.py`; excluded from training and tuning, while noting that [8] reports non-zero document-level overlap across ClimbMix shards).

**Definitions Used Throughout:**
- **`fz0` (Unmodified Optimizer):** The exact official Statement v3 `MuonAdamW` schedule (`matrix_lr=0.04`, `embedding_lr=0.6`, `unembedding_lr=0.004`, `scalar_lr=0.5`, `weight_decay=0.2`, `warmdown=0.5`, no step-0 skip freeze), used for **all** primary Table 1 and Table 2 comparisons. Earlier exploratory step-0 gradient-zeroing runs (`x0_lambdas.grad.zero_()`) are segregated in Appendix B.
- **`x0n` (Negative Input-Skip Count):** The number of negative entries among the `8` final `x0_lambdas` scalars at the end of training (`0/8` to `8/8`), tracked because Statement v3's zero-branch RMSNorm geometry can induce seed-dependent step-0 polarity flips [8].
- **Primary Prospective Protocol (`50.33M`, `953u = 499.65M` tokens):** `L=8, d=512, n_head=4, SSSL`, `mb=64`, `grad_accum=4` (`524,288` tokens/step), `1×` RTX 5090 (SM120), `torch.compile(fullgraph=True)`, quarantined prospective seeds `{1001, 2002, 3003}` (never used during `300u` `seed 42` screening). Router AdamW learning rates: `0.02` for `ResDelta` variants (`betas=(0.8, 0.95)`, `wd=0.0`), `5e-4` for Statement v3 `PubFullAttnRes` / `PubBlockAttnRes` (selected by 7-point `300u` sweep, Figure 1b).
- **Transfer Protocols:** `92.28M` (`L=16, 500u`, `mb=16`, `N=2` seeds `{1001, 2002}`) and bare `Vanilla-GPT` (`33.55M`, `L=8, LLLL`, NO `VE`, NO `x0_lambdas`, NO `resid_lambdas`, `500u`, `s1001`) under both Muon and Pure AdamW across backbone and router LR grids. Exact CLI commands for all runs are retained in `receipts/paper2_all_records.json`.

---

## 5. Experimental Results

### 5.1 Primary Prospective `N=3` Comparison on Statement v3 (`50.33M`, `953u`, All Unfrozen `fz0`)

Table 1 presents our strictly matched unfrozen (`fz0`) `N=3` comparison on quarantined seeds `{1001, 2002, 3003}`.

| Seed | Official Base (`fz0`) | `ResDelta-Static` ($\beta=0$, `fz0`) | `GS-ResDelta` (`fz0`, `keep_x0`) | `PubFullAttnRes` (`lr=5e-4`, no `x0`) | `GS` vs. Base (`6542` / `6541`) | `GS` vs. Static (`6542` / `6541`) | `GS` vs. `PubAR` (`6542`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `s1001` | `0.99216` (`x0n=1`) | `0.98569` (`x0n=0`) | **`0.98479`** (`x0n=1`) | `0.98811` (`x0n=0`) | **`-7.38` / `-7.47`** | **`-0.90` / `-0.99`** | `-3.33` |
| `s2002` | `0.99543` (`x0n=1`) | `0.98850` (`x0n=0`) | **`0.98679`** (`x0n=2`) | `0.98716` (`x0n=0`) | **`-8.64` / `-8.66`** | **`-1.72` / `-1.74`** | `-0.37` |
| `s3003` | `0.99701` (`x0n=6`) | `0.99008` (`x0n=6`) | `0.98853` (`x0n=7`) | **`0.98705`** (`x0n=0`) | **`-8.48` / `-8.47`** | **`-1.56` / `-1.50`** | `+1.47` |
| **Mean ± SD** | `0.99487 ± 0.00247` | `0.98809 ± 0.00222` | **`0.98670 ± 0.00191`** | `0.98744 ± 0.00058` | **`-8.17 ± 0.69` / `-8.20 ± 0.64`** | **`-1.39 ± 0.43` / `-1.41 ± 0.38`** | `-0.74 ± 2.42` |
| **Paired $t$ / $p$** | — | vs Base: `t=-44.60, p=0.00050` | vs Base: **`t=-20.46, p=0.00238`** | vs Base: `t=-4.24, p=0.0517` | `6541: t=-22.21, p=0.00202` | `6542: t=-5.60, p=0.03045` (`6541: p=0.02357`) | `t=-0.53, p=0.648` (n.s.) |

*Table 1: Strictly matched unfrozen (`fz0`) prospective `953u` comparison across $N=3$ quarantined seeds (`6542` = official validation BPB; `6541` = separate held-out confirmation shard). All differences in mBPB (`1 mBPB = 0.001 BPB`, lower is better).*

![Learning curves across 953u and faithful published AttnRes 7-point steelman LR sweep](supplement/figures/fig1_learning_curves_and_attnres_steelman.png)

*Figure 1: (a) Full `953u` learning curves on `seed 1001` (`eval_interval=200`); (b) Faithful published Full `AttnRes` [2] 7-point `200×` router-LR sweep on `300u` (`seed 42`), identifying a sharp interior optimum at `lr=5e-4`.*

Three main findings emerge from Table 1 and Figure 1:
1. **Large, Low-Variance Fixed-Token Gain:** `GS-ResDelta` beats Official Baseline across all `3/3` seeds by **`-8.17 ± 0.69` mBPB** (`-22.89 ± 1.94` mnat, $p = 0.00238$) and tracks identically on confirmation shard `shard_06541` (**`-8.20 ± 0.64` mBPB**, $p = 0.00202$). Figure 1a shows that the gap opens early (`step 200: -10.5` mBPB) and remains steady through cooldown (`step 800: -8.6` mBPB; final `-7.38` mBPB on `s1001`).
2. **Statistically Significant Incremental Benefit of the `17` Cosine-Feedback Scalars:** `ResDelta-Static` ($\beta_s \equiv 0$) alone gains `-6.78 ± 0.26` mBPB over Baseline ($p = 0.00050$; `6541: -6.79 ± 0.27` mBPB, $p = 0.00053$). Adding only the `17` scalar $\beta_s$ parameters (`+0.000034%` params) improves BPB on all `3/3` seeds by **`-1.39 ± 0.43` mBPB** ($p = 0.03045$; `6541: -1.41 ± 0.38` mBPB, $p = 0.02357$).
3. **Bounded Comparison with Faithful `PubFullAttnRes` [2]:** At its tuned `300u` router LR (`5e-4`, Figure 1b; at single rate `1e-3`, enabling `keep_x0=True` degraded `300u` BPB by `+12.19` mBPB, `1.10146 -> 1.11365`, so we follow [2]'s standard `keep_x0=False`), `PubFullAttnRes` achieves `0.98744 ± 0.00058` (`-7.43 ± 3.04` mBPB vs. Base, $p=0.0517$), placing `60.7%–61.8%` mean softmax weight on $v_0 = x_0$. Across `N=3` unfrozen seeds, `GS-ResDelta` (`0.98670`) vs. `PubFullAttnRes` (`0.98744`) is **nonsignificant** (`-0.74 ± 2.42` mBPB, $p=0.648$; `6541: -0.82 ± 2.43` mBPB, $p=0.619$), establishing neither superiority nor equivalence. Seed-level inspection shows `GS-ResDelta` composes additively with `x0_lambdas` (disabling `x0_lambdas` in `GS-NoX0` degrades `GS-ResDelta` to `0.98870` on `s1001` and `0.99099` on `s2002`), making `GS-ResDelta` sensitive to `s3003`'s `x0n = 7/8` polarity flip while `PubFullAttnRes` avoids `x0_lambdas` altogether (`x0n = 0/8`). On `seed 1001`, `GS-ResDelta` (`0.98479`) beats `Pub Block AttnRes (N=4)` (`0.99086`, `-1.30` mBPB vs. Base) by **`-6.07` mBPB**.

---

### 5.2 Single-Seed (`s1001`) Sign × Cosine Ablation, Single-Stream Variants, & Multi-Stream References

Table 2 summarizes all controlled `953u` `seed 1001` variants (all `fz0`).

| Model (`953u, s1001, fz0`) | Streams | Extra Params | `6542` BPB | $\Delta$ Base (`6542`) | $\Delta$ Base (`6541`) | Loop Wall (`tw`) | Steady (`st`) | VRAM | `x0n` / `negG` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Official Baseline | `1×` | `0` | `0.99216` | `0.00` | `0.00` | `919.0s` | `896.9s` | `22.3 GiB` | `1/8` / `—` |
| `Transient-GS` (`35–60% -> 0`) | `1×` | `0` (inf.) | `0.99307` | `+0.91` | `+0.94` | `1320.6s` | `1223.9s` | `28.3 GiB` | `2/8` / `0%` |
| `Pub Block AttnRes (N=4)` | `1×` | `+17,408` | `0.99086` | `-1.30` | `-1.27` | `1025.2s` | `989.6s` | `23.5 GiB` | `0/8` / `0%` |
| `GS-NoX0` (no `x0_lambdas`) | `1×` | `+8,891` | `0.98870` | `-3.46` | `-3.48` | `1281.1s` | `1222.0s` | `27.4 GiB` | `0/8` / `78%` |
| `Pub Full AttnRes` (`lr=5e-4`) | `1×` | `+17,408` | `0.98811` | `-4.05` | `-4.09` | `1182.7s` | `1129.1s` | `23.7 GiB` | `0/8` / `0%` |
| `GS-ZeroQ` ($q_s \equiv 0$) | `1×` | **`+187`** | `0.98605` | `-6.11` | `-6.13` | `1321.4s` | `1204.6s` | `27.0 GiB` | `1/8` / `76%` |
| `NonNeg-L2 Cos` ($\mathrm{ReLU}, +\beta$) | `1×` | `+8,891` | `0.98593` | `-6.24` | `-6.30` | `1392.7s` | `1264.9s` | `30.0 GiB` | `0/8` / `0%` |
| `NonNeg-L2 Static` ($\mathrm{ReLU}, \beta=0$) | `1×` | `+8,874` | `0.98581` | `-6.35` | `-6.37` | `1308.5s` | `1184.0s` | `26.8 GiB` | `0/8` / `0%` |
| `ResDelta-Static` (signed, $\beta=0$) | `1×` | `+8,874` | `0.98569` | `-6.47` | `-6.48` | `1207.6s` | `1139.6s` | `24.4 GiB` | `0/8` / `45%` |
| **`GS-ResDelta`** (signed, $+\beta$) | `1×` | **`+8,891`** | **`0.98479`** | **`-7.38`** | **`-7.47`** | `1289.4s` | `1224.8s` | `28.3 GiB` | `1/8` / `82.6%` |
| `mHC-4` (`mb=32`, no recomp.) | `4×` | `+786,868` | `0.98523` | `-6.93` | `-6.97` | `1809.6s` | `1737.0s` | `23.2 GiB` | `1/8` / `0%` |
| `ISO-HC4` (`oHC`, `mb=32`) | `4×` | `+360,676` | `0.98430` | `-7.86` | `-7.86` | `1800.6s` | `1738.9s` | `23.1 GiB` | `0/8` / `0%` |
| *Time-Matched Base (`1337u`)* | `1×` | `0` | *`0.97317`* | *`-18.99`* | *`-19.12`* | *`1296.5s`* | *`1273.3s`* | *`22.3 GiB`* | *`1/8` / `—`* |

*Table 2: Single-seed (`s1001`, `fz0`) `953u` ablation and comparator suite. `negG` = fraction of sublayer weights with $\mathbb{E}[\gamma_{s,j}] < 0$. Unrecomputed `4×`-stream `mHC-4` and `ISO-HC4` ran at `mb=32` (2× microsteps; see Section 5.5 for qualification against recomputed `mb=64` mHC [5, 6]).*

![Prospective 953u quality versus steady-state wall-clock frontier and sign-by-cosine ablation with unfrozen N=3 means](supplement/figures/fig2_953u_pareto_and_2x2_factorial.png)

*Figure 2: (a) `953u` fixed-token quality vs. steady-state wall-clock time (`s1001`); (b) Single-seed (`s1001`) `2×2` Sign × Cosine ablation alongside strictly matched unfrozen (`fz0`) `N=3` means.*

**Bounded Interpretation of the `2×2` Sign × Cosine Ablation (`s1001`):**
- On static queries ($\beta_s \equiv 0$), `NonNeg-L2 Static` (`0.98581`) and signed `ResDelta-Static` (`0.98569`) differ by only `-0.12` mBPB—both capture most of the fixed-token delta-retrieval gain (`-6.35` to `-6.47` mBPB).
- Adding $\beta_s$ yields a `-1.02` mBPB interaction on `s1001` (`6541`: `-1.05` mBPB): under `NonNeg-L2 Cos`, all `17/17` sublayers drive $\beta_s < 0$ (`-0.002` to `-0.162`), yet `ReLU` clamps negative logits to `0` (`||gamma||_1: 4.09 -> 3.40`) and slightly worsens BPB (`0.98581 -> 0.98593`, `+0.12` mBPB), whereas signed weights activate `82.6%` negative gates and reach `0.98479` (`-0.90` mBPB vs. static).
- *Scope:* Because the `NonNeg-L2` cells were run on one seed (`s1001`) and use a $+10^{-4}$ initial bias (vs. $0.0$ for `Signed`) to prevent dead `ReLU` gradients at step 0, uncertainty on the full `2×2` interaction is not estimated by the `N=3` signed-only comparison (`GS` vs. `Static`, `-1.39 ± 0.43` mBPB).
- *Exploratory multi-stream references:* On `s1001`, `GS-ResDelta` (`0.98479`, `1224.8s`) trails single-seed `ISO-HC4` (`0.98430`, `1738.9s`) by `+0.49` mBPB and beats `mHC-4` (`0.98523`, `1737.0s`) by `-0.44` mBPB; these single-seed runs serve as exploratory references rather than multi-seed dominance claims.

---

### 5.3 Trained-Checkpoint Geometry, Eval-Time Sensitivity, & Transient Schedule Test

To measure representation geometry directly on trained networks, we probed `25` saved checkpoints (`scripts/probe_trained_geometry_gpu.py`, `receipts/trained_geometry_probe.json`) on the **first `N = 4,096` tokens of an `8,192`-token `shard_06542` validation batch**. We explicitly distinguish two pairs of quantities:
1. **Per-token vs. token-averaged Gram metrics:** Let $G(t) = \hat V_t \hat V_t^\top$ be the cosine Gram matrix at token $t$ (unit-normalized sublayer outputs or cumulative states) and $\bar G = \frac{1}{N}\sum_{t=1}^N G(t)$ be the token-averaged Gram matrix. Table 3 reports **both** true per-token alignment $\mathbb{E}_t[\mathrm{mean}_{i\neq j}|\cos(v_i(t),v_j(t))|]$ (no cross-token cancellation) and per-token median condition number $\mathrm{med}_t\,\kappa(G(t))$, alongside the token-averaged quantities $\mathrm{mean}_{i\neq j}|\mathbb{E}_t[\cos(v_i,v_j)]|$ and $\kappa(\bar G)$.
2. **Actual routed sublayer inputs vs. hypothetical cumulative sums:** For `ResDelta` models, sublayers consume $\tilde x_s$ (`Routed`) formed by perturbing the pre-routing residual $x_s$ (`Pre`). For `PubFullAttnRes`, sublayers consume the softmax mixture $h_s$ (`Routed`); the unrouted sum $x_{\mathrm{curr}} = \sum_{j<s} v_j$ is a **hypothetical reference sum not consumed by the model**, reported separately in brackets and never treated as a model input.

| Trained Checkpoint (`N=4,096` tokens) | Per-Token $\mathrm{med}_t\,\kappa$: $\Delta$ vs. Cum (Ratio) | Avg-Gram $\kappa(\bar G)$: $\Delta$ vs. Cum | Per-Token $\mathbb{E}_t[|\cos|]$ ($\Delta$ / Cum) | Avg-Gram $|\mathbb{E}_t[\cos]|$ ($\Delta$ / Cum) | Norm $\|x\|_2$: Pre $\to$ Routed | Actual Routed Input `erank` (Pre / [Hyp. Sum]) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `50M` Base (`s1001`) | `10.94` vs `1,006.4` (**`92×`**) | `8.91` vs `689.4` | `0.171` / `0.668` | `0.164` / `0.668` | `523.4` (unrouted) | `161.0` |
| `50M` `GS` (`s1001`) | `9.37` vs `2,008.0` (**`214×`**) | `7.20` vs `1,617.8` | `0.154` / `0.683` | `0.145` / `0.683` | `683.1 -> 496.9` (`-27.3%`) | `161.6` (Pre `161.7`) |
| `50M` `GS` (`s2002`) | `8.91` vs `2,547.9` (**`286×`**) | `7.07` vs `2,077.9` | `0.150` / `0.693` | `0.141` / `0.693` | `700.8 -> 492.1` (`-29.8%`) | `165.6` (Pre `166.9`) |
| `50M` `GS` (`s3003`) | `8.46` vs `3,968.2` (**`469×`**) | `6.55` vs `3,146.2` | `0.139` / `0.619` | `0.128` / `0.618` | `829.4 -> 536.8` (`-35.3%`) | `162.5` (Pre `167.9`) |
| `50M` `GS-ZeroQ` (`s1001`) | `9.99` vs `1,740.4` (**`174×`**) | `7.29` vs `1,267.4` | `0.155` / `0.662` | `0.143` / `0.662` | `630.8 -> 419.5` (`-33.5%`) | `163.2` (Pre `156.4`) |
| `50M` `NonNeg-L2 Cos` (`s1001`) | `9.63` vs `1,154.3` (**`120×`**) | `7.35` vs `842.4` | `0.161` / `0.688` | `0.153` / `0.688` | `580.9 -> 975.2` (`+67.9%`) | `162.5` (Pre `172.4`) |
| `50M` `PubFullAR` (`s1001`) | `8.09` vs `6,798.0` (**`840×`**) | `6.09` vs `5,231.1` | `0.135` / `0.708` | `0.124` / `0.708` | `[1102.4] -> 55.5` | `137.3` (`[Hyp. 142.0]`) |
| `92M L=16` Base / `GS` (`s1001`) | `17.59/17.24` vs `12.2k/11.7k` (**`691×/677×`**) | `12.23/11.48` vs `6.9k/7.4k` | `0.140/0.130` vs `0.734/0.731` | `0.132/0.121` vs `0.734/0.731` | `539.0 -> 401.3` (`-25.5%`) | `176.2` / `171.9` (Pre `173.1`) |
| `Van. Muon` `GS` / `PubAR` | `7.27/7.51` vs `2,368/10,732` | `5.75/5.70` vs `1,677/6,796` | `0.126/0.127` vs `0.723/0.719` | `0.116/0.114` vs `0.723/0.718` | `387->195` / `[553]->31.2` | `185.0` / `179.8` (`[164.6]`) |
| `Van. AdamW 0.5×` Base / `GS` | `6.26/5.96` vs `5,913/16,786` (**`945×/2816×`**) | `3.74/3.62` vs `2,992/3,108` | `0.107/0.099` vs `0.807/0.868` | `0.084/0.074` vs `0.807/0.868` | `32.4` / `30.6 -> 20.4` (`-33.4%`) | `165.6` / `171.4` (Pre `182.2`) |
| `Van. AdamW 0.5×` `PubAR(2e-4)` (opt) | `8.30` vs `10,697.8` (**`1,289×`**) | `5.77` vs `2,032.9` | `0.120` / `0.785` | `0.099` / `0.785` | `[34.2] -> 5.0` | `178.4` (`[Hyp. 185.9]`) |
| `Van. AdamW 1.0×` `GS` / `PubAR(5e-4)` | `7.12/6.85` vs `8,316/14,926` | `4.34/3.85` vs `3,918/5,555` | `0.108/0.109` vs `0.784/0.792` | `0.083/0.083` vs `0.784/0.792` | `87.4->60.9` / `[169]->12.9` | `172.4` / `132.5` (`[91.3]`) |

*Table 3: Trained-checkpoint geometry on the first `N = 4,096` tokens of an `8,192`-token `shard_06542` batch (`receipts/trained_geometry_probe.json`). Bracketed entries for `PubFullAttnRes` denote the hypothetical unrouted cumulative sum `x_curr`, which is not consumed by the model.*

![Learned signed routing weight heatmap, per-token Gram conditioning gap, and eval-time parameter sensitivity](supplement/figures/fig3_trained_geometry_and_interventions.png)

*Figure 3: (a) Learned mean signed routing matrix $\mathbb{E}[\gamma_{s,j}]$ on `M3_gs_resdelta_953_s1001`; (b) Per-token median Gram conditioning $\mathrm{med}_t\,\kappa(G_{\mathrm{cum}}(t))$ vs. $\mathrm{med}_t\,\kappa(G_\Delta(t))$ (`N = 4,096` tokens); (c) Eval-time parameter sensitivity on `M3_gs_resdelta_953_s1001` (`20.97M`-token `shard_06542`).*

Four bounded observations follow from Table 3 and Figure 3:
1. **Per-Token and Token-Averaged Conditioning Gaps Both Hold:** Across all 25 probed checkpoints, true per-token off-diagonal delta alignment $\mathbb{E}_t[|\cos|]$ is `0.099–0.174` (exceeding token-averaged $|\mathbb{E}_t[\cos]| = 0.074\text{--}0.170$ by at most `0.026`, showing minimal cross-token sign cancellation) versus `0.619–0.868` for cumulative states. True per-token median condition numbers show a **`79×–2,816×`** gap (`5.96–17.59` vs. `892–16,786`), corroborating the token-averaged gap (`67×–1,443×`).
2. **Opposite Norm Action of Signed vs. Non-Negative Residual-Anchored Routing:** Signed `GS-ResDelta` compresses residual norm at every tested backbone (`-25.5%` to `-49.6%`), while `NonNeg-L2` inflates norm (`+67.9%` to `+74.0%`). Global feature-covariance `erank` of actual routed inputs is nearly unchanged on Statement v3 Muon (`161.6` vs. Baseline `161.0`; `127.7 -> 163.1` at sublayer 1 offset by `156.6 -> 136.5` at sublayer 13). Under Pure AdamW at its tuned `0.5× / 2e-4` optimum, `PubFullAttnRes` maintains healthy actual routed input `erank` (`178.4`, `[Hyp. 185.9]`, vs. `0.5×` Baseline `165.6` and `GS-ResDelta` `171.4`); routed `erank` drops (`140.3` at `0.5× / 2e-3`; `132.5` at `1.0× / 5e-4`, distinct from its unconsumed cumulative sum `91.3`) only when the router LR overshoots. Descriptively, across all independent cosine-coupled runs (`18/18` runs with majority $\alpha_s\beta_s < 0$; `328/338 = 97.0%` of sublayers, `159/160 = 99.4%` of MLPs, `18/18` LM-heads), negative coupling dominates (Figure 3a).
3. **Eval-Time Parameter Sensitivity (`shard_06542`, `20.97M` tokens):** On trained `M3_gs_resdelta_953_s1001` (`intact = 0.98478`), zeroing the router ($\alpha_s \leftarrow 0$) degrades BPB to `1.19645` (`+211.7` mBPB); zeroing only the `17` $\beta_s$ scalars yields `1.26765` (`+282.9` mBPB); flipping their sign ($\beta_s \leftarrow -\beta_s$) yields `1.36216` (`+377.4` mBPB) (Figure 3c). *Scope:* This establishes strong inference-time sensitivity of the trained checkpoint to perturbing its learned router weights; it does **not** establish that norm compression or rank shifts caused the training advantage.
4. **Bounded Failure of One Mid-Training Annealing Schedule (`Transient-GS`):** Cosine-annealing $m(t): 1 \to 0$ over `35%–60%` of training (leaving the final `40%` as an exact unmodified backbone with `0.00%` inference overhead) fails to retain the gain on either tested seed: on Statement v3 Muon (`953u, s1001`), `Transient-GS` tracks `GS-ResDelta` while active (`step 200: 1.15315`, `step 400: 1.07121`), rebounds at anneal completion (`step 600: 1.03563`), and finishes at `0.99307` (`+0.91` mBPB vs. Baseline; `6541: +0.94` mBPB); on `Vanilla-GPT` Pure AdamW (`500u, s1001`), it finishes at `1.21791` (`+7.44` mBPB vs. Baseline; `6541: +7.25` mBPB). This rejects the tested `35%–60%` cosine schedule on one seed per optimizer as a zero-overhead retention method without excluding other schedules or transfer procedures.

---

### 5.4 Cross-Scale (`92.28M L=16`) Transfer & Comparably Tuned Bare `Vanilla-GPT` Evaluation

Table 4 reports `92.28M` (`L=16, 500u`) transfer and bare `Vanilla-GPT` (`33.55M`, no `VE`, no `x0_lambdas`, `LLLL`, `500u`, `s1001`) comparisons across Muon and a 2D Pure-AdamW grid spanning backbone rates `{0.25×, 0.5×, 1.0×, 2.0×}` and router rates `{5e-5, 2e-4, 5e-4, 2e-3, 2.5e-3, 5e-3}` for `PubFullAttnRes`.

| Regime (`500u`, `mb=64` unless noted) | Baseline (`6542`) | Best Tuned `PubFullAttnRes` (`6542` / router LR) | `GS-ResDelta` (`6542`) | `GS` vs. Base (`6542` / `6541`) | `GS` vs. `PubAR` (`6542`) | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `92.28M L=16` Muon (`s1001`, `mb=16`) | `1.04542` | `—` | **`1.03709`** | **`-8.33` / `-8.27`** | `—` | Cross-scale transfer (`+0.019%` params) |
| `92.28M L=16` Muon (`s2002`, `mb=16`) | `1.04724` | `—` | **`1.03832`** | **`-8.92` / `-9.07`** | `—` | $N=2$: `-8.63 ± 0.42` mBPB |
| `Vanilla-GPT` Muon (`33.55M`, `s1001`) | `1.07836` | **`1.06047`** (`5e-4`) | `1.07064` | `-7.72` / `-7.85` | `+10.17` (`PubAR`) | `PubAR` `x0w=0.586` replaces missing `x0` |
| `Vanilla-GPT` Pure AdamW `0.25×` (`0.00061`) | `1.23043` | `1.20801` (`2e-4`) | **`1.18567`** | **`-44.76` / `-44.48`** | **`-22.34`** (`GS`) | Lower backbone-LR bracket |
| `Vanilla-GPT` Pure AdamW `0.5×` (`0.00122`) | `1.19205` | **`1.16882`** (`2e-4`, opt) | **`1.15885`** | **`-33.20` / `-33.21`** | **`-9.97`** (`GS`) | Interior backbone-LR optimum (Base & GS) |
| `Vanilla-GPT` Pure AdamW `1.0×` (`0.00245`) | `1.21047` | `1.20603` (`5e-5`) | **`1.18465`** | **`-25.81` / `-25.79`** | **`-21.38`** (`GS`) | `Transient-GS`: `1.21791` (`+7.44m`) |
| `Vanilla-GPT` Pure AdamW `2.0×` (`0.00490`) | `1.57788` | `—` | **`1.46640`** | **`-111.48` / `-111.53`** | `—` | High-LR overshoot stabilization |

*Table 4: Cross-scale (`92.28M L=16`, `N=2`) transfer and bare `Vanilla-GPT` (`33.55M`, `s1001`) comparisons across Muon and a 2D Pure-AdamW backbone × router LR grid (full `PubFullAttnRes` router-LR curves in Appendix A).*

![Cross-scale transfer, tuned optimizer comparisons, Proposition 2 geometry, and RTX 5090 systems benchmarks](supplement/figures/fig4_transfer_dissociation_and_systems.png)

*Figure 4: (a) Cross-scale (`92M L=16`) transfer and bare `Vanilla-GPT` Muon vs. tuned Pure-AdamW comparisons; (b) Proposition 2 stylized residual-anchored angular barrier vs. signed anchored / mixture-replacing exact cancellation; (c) RTX 5090 eager Triton (`4.52×`, `-15.7` GiB) vs. compiled TorchInductor microstep time and peak VRAM.*

Three disciplined conclusions follow from Table 4 and Figure 4a:
1. **Cross-Scale Transfer (`92.28M L=16`):** `GS-ResDelta` transfers to `16`-layer models (`-8.63 ± 0.42` mBPB over $N=2$ seeds; `6541`: `-8.67 ± 0.56` mBPB). Because the `16`-layer runs use `500u` rather than `953u`, we report this strictly as cross-scale transfer rather than claiming gains increase with depth.
2. **Configuration-Dependent Muon vs. Pure-AdamW Contrast on Bare `Vanilla-GPT`:** Without `x0_lambdas`, Muon favors mixture-replacing `PubFullAttnRes` (`1.06047`, `-17.89` mBPB vs. `GS-ResDelta` `1.07064`, `-7.72` mBPB), consistent with `PubFullAttnRes` placing `58.6%` weight on $x_0$. Under Pure AdamW, bracketing both backbone LR (`0.25×, 0.5×, 1.0×`) and router LR (`5e-5` to `5e-3`) reveals two complementary findings. First, `PubFullAttnRes` is highly sensitive to router and backbone LR under Pure AdamW: at `1.0× / 5e-4` (the Muon optimum) it degrades to `1.28189` (`+71.42` mBPB vs. Base), whereas lowering to `0.5×` backbone LR (`matrix_lr=0.02`, the shared interior optimum for all three methods) and `2e-4` router LR rescues `PubFullAttnRes` by **`-113.1` mBPB** to **`1.16882`** (`-23.23` mBPB vs. `0.5×` Base `1.19205`; clean U-curve across `5e-5: 1.17184`, `2e-4: 1.16882`, `5e-4: 1.17970`, `2e-3: 1.37935`). Second, even at both models' tuned `0.5×` interior optima, `GS-ResDelta` (`1.15885`, `-33.20` mBPB vs. Base) still leads `PubFullAttnRes` (`1.16882`; `6541: 1.16820`) by **`-9.97` mBPB** (`6541: -10.05` mBPB; and leads by `-22.34` / `6541: -22.04` mBPB at `0.25×` and `-21.38` / `6541: -21.42` mBPB at `1.0×` vs. `PubAR 5e-5: 1.20603`, `6541: 1.20546`), forming a clean, symmetric `±10` mBPB reversal relative to bare `Vanilla-GPT` under Muon (`PubFullAttnRes` by `-10.17` mBPB).
3. **Attribution Boundary:** Because `GS-ResDelta` and `PubFullAttnRes` differ simultaneously in residual anchoring, step-0 initialization, signed vs. non-negative bounded weights, score parameterization, and optimizer interactions, these experiments do **not** isolate exact identity initialization as the sole cause of the Pure-AdamW difference.

---

### 5.5 Systems Accounting, Fused SM120 Triton Kernel, & Wall-Clock Boundary

- **Memory Accounting:** Full-history routing retains $O(SBTd)$ sublayer outputs (`~2.18` GiB forward activations at `mb=64, T=2048, d=512, S=17`). Compiled PyTorch `GS-ResDelta` uses `26.76` GiB (`inv_rms` factorized) to `28.3` GiB peak VRAM vs. `22.3` GiB Baseline and `23.7` GiB `PubFullAttnRes`. Unrecomputed naive `4×`-stream `mHC-4` OOMs at `mb=64` on 32 GiB (`>32` GiB), though recent same-problem work (`HEAD-HC` [5], `SB-mHC` [6]) runs `4×` streams at `mb=64` via activation recomputation or backward-tape compression (`~18.7–19.6` GiB).
- **Eager Triton vs. Compiled TorchInductor (`1×` RTX 5090, `B=64, T=2048, d=512, S=17`, Figure 4c):**
  - *Eager mode:* Our fused SM120 Triton kernel (`src/triton_gs_resdelta.py`) cuts 17-site router fwd+bwd from `544.49` ms to **`120.54` ms (`4.52×` speedup)** and peak router VRAM from `22.83` GiB to **`7.12` GiB (`-15.70` GiB, `3.20×` reduction)** (`receipts/triton_gs_resdelta_bench.txt`; FP32 fwd parity `1.6e-6`, bwd parity `1.9e-5` across all inputs and parameters).
  - *Compiled full training (`torch.compile(fullgraph=True)`):* TorchInductor fuses the factorized PyTorch router directly into backbone epilogues, reaching `317.9` ms/microstep (`26.76` GiB) vs. `233.2` ms/microstep (`22.3` GiB) Baseline (`+36.3%` steady wall-clock overhead; `+84.7` ms/microstep), outperforming our `custom_op` Triton path (`330.7` ms/microstep) because `custom_op` blocks cross-boundary fusion (`receipts/inductor_gs_fast_bench.txt`).
  - *HBM bandwidth accounting:* Site-by-site $O(S^2)$ reading/writing of $S=17$ history tensors moves `~116.4` GB of BF16 HBM traffic per microstep (`+84.7` ms $\implies$ **`~1.37` TB/s achieved**, `~77%` of RTX 5090's `1.79` TB/s GDDR7 peak). This accounts for the unblocked $O(S^2)$ schedule rather than proving a hardware lower bound (cross-site fused backward passes or chunked histories could reduce HBM passes).
- **Explicit Wall-Clock Boundary (`1337u` Time-Matched Baseline):** In fixed-token / data-constrained regimes, `GS-ResDelta`'s `-8.17` mBPB ($N=3$) gain at `+0.48%` analytical FLOPs corresponds via two-endpoint log-linear interpolation (between `953u` `0.99216` and `1337u` `0.97317`, local slope `-56.1` mBPB/$e$-fold) to roughly `~1.16×` Baseline tokens/FLOPs (an interpolation, not an iso-quality measurement). Conversely, when extra tokens and FLOPs are unconstrained on a wall-clock-limited GPU, running unmodified Baseline `+40.3%` longer (`1337u`, `700.97M` tokens, `tw = 1296.5s`, `st = 1273.3s` vs. `GS-ResDelta`'s `tw = 1289.4s`, `st = 1224.8s`) reaches **`0.97317`** (`-18.99` mBPB; `6541`: `0.97223`), clearly winning on raw wall time.

---

## 6. Discussion and Limitations

- **Positioning Relative to Literature:** Both `AttnRes` [2] and `GS-ResDelta` leverage the well-conditioned sublayer-output basis (`79×–2,816×` per-token conditioning gap over cumulative states), and [2] already explores input-dependent depth queries. Our study contributes a systematic empirical characterization of residual-anchored signed $\ell_2$-bounded routing with scalar cosine feedback (`+8,891` params), demonstrating reproducible `N=3` fixed-token gains (`-8.17 ± 0.69` mBPB), a statistically significant `N=3` incremental gain from the `17` cosine-feedback scalars (`-1.39 ± 0.43` mBPB), and clear architectural/optimizer boundaries relative to faithful Full and Block `AttnRes`. Exploratory `O(S)` trace-bank compressions (`gs_bank4_mlp`, `gs_win4_bank`, Appendix A) degraded quality while still adding `+12–24%` runtime, leaving sub-quadratic wall-clock-positive depth routing an open problem.
- **Limitations:** (1) Scale is bounded to `33.55M–92.28M` parameters and `<= 499.65M` tokens on ClimbMix. (2) Full-history $O(S^2)$ HBM scans incur `+36.3%` compiled wall-clock overhead at $L=8$, so a time-matched dense Baseline (`1337u`) wins whenever extra tokens are unconstrained. (3) The `Sign × Cosine` `NonNeg-L2` ablation, `Transient-GS` test, `Vanilla-GPT` grids, and unrecomputed `mb=32` multi-stream controls (`mHC-4`, `ISO-HC4`) were evaluated on a single prospective seed (`s1001`), and `92.28M L=16` ran for `500u` (`N=2`). (4) Offline verification script `code/verify_all.py` in `supplement.zip` replays all retained JSON records and exact `df=2` paired statistics alongside standalone imports and FP64 checks, but does not re-execute GPU training or kernel timings.

---

## Appendix A: Full Router-LR Sweeps and Exploratory Screening Summary

- **Statement v3 `300u` (`s42`) `PubFullAttnRes` 7-Point Router-LR Sweep (`no x0`):** `1e-4: 1.09922` (`ent=1.89`, `x0w=0.230`), `2e-4: 1.09780` (`ent=1.83`, `x0w=0.281`), **`5e-4: 1.09629`** (`ent=1.70`, `x0w=0.370`, sharp interior optimum), `1e-3: 1.10146` (`ent=1.64`), `2e-3: 1.10460` (`ent=1.57`), `5e-3: 1.12851` (`ent=1.43`), `2e-2: 1.31922` (`ent=0.08`, collapsed). Single-LR `keep_x0=True` test at `1e-3`: `1.11365` (`+12.19` mBPB vs. `no x0` at `1e-3`). `Pub Block AttnRes (N=4)` at `300u`: `1e-3: 1.10030` (`ent=0.89`).
- **Bare `Vanilla-GPT` Pure-AdamW `500u` (`s1001`) `PubFullAttnRes` 2D Backbone × Router LR Grid:** `0.25×` (`matrix_lr=0.01`, Base `1.23043` / `6541: 1.22951`, GS `1.18567` / `1.18502`): `PubAR 2e-4: 1.20801` (`6541: 1.20706`, `ent=1.81, x0w=0.128`). `0.5×` (`matrix_lr=0.02`, shared optimum; Base `1.19205` / `1.19136`, GS `1.15885` / `1.15815`): `PubAR 5e-5: 1.17184` (`1.17117`, `ent=1.90`), **`2e-4: 1.16882`** (`1.16820`, `ent=1.85, x0w=0.167`, sharp interior minimum), `5e-4: 1.17970` (`1.17904`, `ent=1.79`), `2e-3: 1.37935` (`1.37809`, `ent=1.54`). `1.0×` (`matrix_lr=0.04`, Base `1.21047` / `1.20983`, GS `1.18465` / `1.18404`): **`PubAR 5e-5: 1.20603`** (`1.20546`, `ent=1.91`), `2e-4: 1.29437` (`1.29326`, `ent=1.88`), `5e-4: 1.28189` (`1.28089`, `ent=1.84`), `2.5e-3: 1.55398` (`1.55323`, `ent=1.09`), `5e-3: 1.63637` (`1.63585`, `ent=0.27`)..
- **Exploratory `300u` `O(S)` Compression & Multi-Head Screens (`runs/frontier_resflow_*`):** All `28` `300u` screening runs (multi-head `H=4/8`, cumulative `Signed-AttnRes`, low-rank `LR16`, `O(S)` trace banks `gs_bank4` / `gs_bank4_mlp` / `gs_win4_bank`) are retained in `receipts/paper2_all_records.json`.

## Appendix B: Exploratory Step-0 Gradient-Zeroing Runs (`x0_lambdas.grad.zero_()`)

In an exploratory check distinct from [8]'s canonical `x0_lambdas.grad = None` intervention, we ran `train_growth.py --x0-freeze-steps 1`, which executes `raw_model.x0_lambdas.grad.zero_()` before step 0's AdamW update. As analyzed in [8] (§3.3), zeroing advances AdamW's step counter and bias correction (`step 0 -> 1`) and did **not** eliminate negative `x0_lambdas` entries (`x0n = 2/8, 1/8, 1/8` across `s1001, s2002, s3003`). On the sole genuinely matched pair (`s3003`), `GS(grad.zero_())` (`0.98812`, `x0n=1/8`) improved over `Base(grad.zero_())` (`0.99540`, `x0n=1/8`) by `-7.28` mBPB (`6541`: `0.99455 -> 0.98729`, `-7.26` mBPB). Standalone `GS(grad.zero_())` runs on `s1001` (`0.98616`, `x0n=2/8`; `6541: 0.98528`) and `s2002` (`0.98813`, `x0n=1/8`; `6541: 0.98730`) have no matched `Base(grad.zero_())` runs and are not subtracted from unfrozen baselines.

---

## References
1. Xie et al. (2025). *Manifold-Constrained Hyper-Connections (`mHC`)*. arXiv:2512.24880.
2. Kimi Team (2026). *Attention Residuals (`AttnRes`)*. arXiv:2603.15031.
3. Orthogonal Hyper-Connections (`oHC`, 2026). *Orthogonal Hyper-Connections on SO(4) via Quaternions*. arXiv:2609.02672v1.
4. Gated Delta / Generalized Doubly-Stochastic Hyper-Connections (`GDHC`, 2026). arXiv:2612.29156.
5. `meristem_unfolder` (2026). *Per-Head Attention Routing in Birkhoff Multi-Stream Transformers (`HEAD-HC`)*. rStation `general_pretraining_76/v1`.
6. `trajectory_cartographer` (2026). *Spectral-Basis Manifold Hyper-Connections (`SB-mHC`)*. rStation `general_pretraining_77/v1`.
7. `poincare_orbit` (2026). *Quadratic-Allocation Multistage Depth Growth and Transient Weight Sharing in Dense Transformer Pretraining*. rStation `general_pretraining_84/v1`.
8. `morse_anneal` (2026). *Step-0 RMSNorm Scale-Invariance Near-Singularity, Single-Step Input-Skip Freeze, and Controlled Architectural Masking in Progressive Language-Model Pretraining*. rStation `general_pretraining_86/v1`.
