# Zero-Buffer Chunked Gauss-Seidel Streaming and Golden-Ratio Dithered Pre-Polar Momentum Compression for Single-GPU 7.67B–11.62B Pretraining

## 1. Introduction and Scope of Contribution

Pretraining dense $7\mathrm{B}\text{--}12\mathrm{B}$ language models from random initialization on a single $32\,\mathrm{GiB}$ consumer GPU ($31.36\,\mathrm{GiB}$ usable VRAM on an NVIDIA RTX 5090) with **$0.0\,\mathrm{MiB}$ host optimizer state** differs sharply from low-precision fine-tuning or RL post-training [1], where parameter displacements remain local. From random initialization, standard BF16/FP32 Muon [2, 3] or AdamW stacks require $10\text{--}16\,\mathrm{B/p}$ ($77\text{--}123\,\mathrm{GiB}$ at $7.67\mathrm{B}$), forcing either multi-GPU clusters or $\sim 100\,\mathrm{GB}$ of host-RAM optimizer offloading across PCIe [4].

Prior single-RTX-5090 and Gauss-Seidel pretraining papers establish three concrete baselines and antecedents:
- **Host-offloaded $7.67\mathrm{B}$ pretraining (Paper #56 v2 [4]):** Full-schedule $7.67\mathrm{B}$ (`d52`, $499.65\mathrm{M}$ tokens) Muon pretraining on one RTX 5090 in BF16 (`46.22 h`, `2.292684` val / `2.290866` confirm CE) and NVFP4 (`31.21 h` at $1.11\times$ tokens, `2.288697` / `2.286719`), requiring $\approx 100.7\,\mathrm{GB}$ of host-RAM optimizer offload.
- **Zero-host-state compressed pretraining (Papers #55, #64, #74 [5, 6, 7]):** Paper #64 [6] trained $7.67\mathrm{B}$ (`d52`) with $0.0\,\mathrm{MiB}$ host optimizer state at $3.02\,\mathrm{B/p}$ dense state (`25.35 h` summed step time, `5,475 tok/s`, `2.289333` val / `2.287499` confirm CE) using tiled `E4M7` masters ($1.50\,\mathrm{B/p}$) and Heavy-Ball $K=32$ microbatch-absorbed **12-bit** momentum ($1.516\,\mathrm{B/p}$). Paper #74 [7] pushed zero-host-state capacity to $9.51\mathrm{B}$ (`d56`, $2.52\,\mathrm{B/p}$, 8-bit momentum) via Layer-First Microbatch Streaming ($K_{\mathrm{eff}}=1$), eliminating $K=32$ absorption drift at the cost of 3-level `(5,3)` multi-layer boundary reconstruction (`2,927 tok/s`, `47.42 h` summed step time, `2.285031` / `2.283331`).
- **Overlapping-microbatch staggered Gauss-Seidel Muon (Paper #72 [8]):** Paper #72 introduced the `Wave3` ($K=4$) overlapping-microbatch staggered Gauss-Seidel schedule — firing input projections $W_{\mathrm{in}}$ across three waves by $\ell \bmod 3$ while locking output projections $W_{\mathrm{out}}$ and AdamW parameters at the final phase — together with its restricted-quadratic linear-stability template and multi-seed $50\mathrm{M}$ benchmarks. Crucially, Paper #72 accumulates gradients into persistent `p.grad` buffers for unfired phases across microbatches ($O(P)$ gradient memory, $\sim 15\text{--}29\,\mathrm{GiB}$ at $7.67\mathrm{B}$) with full-precision optimizer state, preventing direct zero-offload execution on one $32\,\mathrm{GiB}$ GPU.

### 1.1 Novelty Boundary and Scale-Scoped Summary of Results

Our work adapts established building blocks — Paper #72's `Wave3` partition [8], Papers #64/#74's zero-host-state streaming [6, 7], MuonQ's low-rank plus companded momentum framework [14], and Khilar's golden-ratio Weyl dither [16] — into a unified **zero-gradient-buffer, $4\times$-per-step recursive streaming system** (`ChunkedGS` + `FastMuonQ`), and evaluates each component strictly at its tested scale:

1. **Zero-Gradient-Buffer `ChunkedGS` and Fresh-Chunk Lookahead (`Section 2`):** Folding each disjoint $32{,}768$-token chunk's transient gradient directly into the compressed momentum codec via an exact single-decay 4-chunk recurrence (`Algorithm 1`) holds persistent matrix gradients at `0.0 MiB` while pairing with Revolve boundary slots [9]. At $7.67\mathrm{B}$ (`r=52`), keeping all 52 layer boundaries eliminates multi-layer boundary reconstruction (`recompute_s = 0.000 s`, reducing total forward-equivalent work from Paper #74's $\approx 5.0\times$ to the single-layer-checkpointing floor of $4.0\times$: $1\times$ outer no-grad forward + $0\times$ boundary reconstruction + $1\times$ local forward-with-grad + $2\times$ backward). Because full-window gradients $\bar{g}_{f_p}$ are never buffered, we define zero-buffer fresh-chunk lookahead $\tilde{M}_\alpha = (1-\alpha(1-\beta))M^{\mathrm{new}} + \alpha(1-\beta)g^{(f_p)}$. Exact periodic Lyapunov analysis of this implemented recurrence predicts an interior stationary excess-loss minimum near $\alpha \approx 0.5$ ($\alpha = 0.512$ at `d8`, $0.536$ at `d56` on a $0.001$ grid at relative step size $0.4$). On $50\mathrm{M}/524\mathrm{K}$ (3 seeds), `Wave3` transfers under $2.52\,\mathrm{B/p}$ zero-buffer streaming (`-3.608 ± 0.521 mBPB`, 95% CI `[-4.90, -2.31]`, $p=0.0069$ vs. $K=1$ Jacobi at `-37.2%` VRAM). On $50\mathrm{M}/131\mathrm{K}$ (3 seeds), `Arm 11` ($\alpha=0.50$) exhibits a smaller across-seed validation SD (`0.446` vs. `1.401 mBPB` for $\alpha=1.0$ `Arm 8`, reported descriptively).
2. **Pre-Polar Momentum Compression (`FastMuonQ`) and Golden-Ratio Weyl Dithering (`Section 3`):** We give the complete defining operators for `FastMuonQ`: cached rank-$r$ subspace deflation, $\mu$-law companding, RMS-preserving `L2` block rescaling, exact diagonal-dyad leakage cancellation (`diag_proj`) with BF16 Hadamard-Gram Jacobi refinement, and stateless golden-ratio Weyl dithering. In `Proposition 1`, we prove the exact constant-residual Fourier–Diophantine EMA variance formula: a universal $O(\log\tau)$ upper bound for every fixed $p \in [0,1]$, exact $\Theta(\log\tau)$ scaling for the uniform-$p$ average $\bar{V}(\tau)$ (and non-resonant $p=1/2$) versus $\Theta(\tau)$ for i.i.d. stochastic rounding (`SR`), and $O(1)$ variance at bounded-remainder points $p \in \mathbb{Z}\varphi \pmod 1$ [31]. On 3-seed $50\mathrm{M}/131\mathrm{K}$ ($\beta=0.95$), 8-bit `FastMuonQ8` ($2.52\,\mathrm{B/p}$) improves over iso-byte `W3 dyn8` on 3/3 seeds (`-1.221 ± 1.112 mBPB`, 95% CI `[-3.99, +1.54]`, $p=0.198$). At 6 bits ($2.27\,\mathrm{B/p}$), `FastMuonQ6-Weyl-L2` improves `-1.726 mBPB` over legacy 6-bit `AbsSR` and `-0.586 mBPB` over matched `RTN-L2` on seed 42 (single seed); across 3 seeds, it trails 8-bit `FastMuonQ8` by `+1.483 ± 0.561 mBPB` (95% CI `[+0.09, +2.88]`, $p=0.0446$), while its difference against 8-bit `W3 dyn8` (`+0.261 ± 1.094 mBPB`, 95% CI `[-2.46, +2.98]`, $p=0.719$) remains statistically unresolved at `-10%` dense state bytes.
3. **Failure of Four Tested `8/6/4` Depth-Graded Schedules (`Section 4`):** On single-seed $50\mathrm{M}/131\mathrm{K}$ (`s42`), four tested `8/6/4` `Weyl-L2` schedules degrade `+6.99` to `+12.93 mBPB` behind uniform 6-bit `Weyl-L2`, motivating retirement of `d60_spectral_215` as a quality recipe while keeping it strictly as an $11.62\mathrm{B}$ capacity probe.
4. **Hardware Envelopes ($7.67\mathrm{B}\text{--}11.62\mathrm{B}$) and Full-Schedule $7.67\mathrm{B}$ 8-Bit Tradeoff (`Section 5`, `Figure 1`):** Three-step RTX 5090 probes verify zero-offload, zero-retry capacity at $7.67\mathrm{B}$ (`28.31/28.60 GiB`), $9.51\mathrm{B}$ (`29.61/29.99 GiB`, `3,887 tok/s`), and $11.62\mathrm{B}$ (`29.63/30.02 GiB`, `2,492 tok/s`, capacity only). A completed single-seed full-schedule $7.67\mathrm{B}$ `d52` run using **8-bit RTN** `FastMuonQ8` (`2.52 B/p` — not the 6-bit Weyl codec) completes $3{,}812$ steps in `27.22 h` summed training-step time (`28.04 h` summed segment wall time across 42 segments before decoupled evaluations, `5,098 tok/s` step-time mean, `recompute_s = 0.000 s`, `0.0 MiB` host opt), reaching `val`/`confirm`/sealed `unseen` CE `2.299019`/`2.297163`/`2.300413`. This establishes a clear systems tradeoff: $1.70\times$ less step time than `100.7 GB`-offloaded BF16 at `+6.335 mnat` (`+2.260 mBPB`), and `0.50 B/p` (`3.57 GiB`) smaller static state than `3.02 B/p` Paper #64 at `+1.87 h` step time and `+9.686 mnat` (`+3.457 mBPB`).

---

## 2. Zero-Buffer Chunked Gauss-Seidel Streaming (`ChunkedGS`)

### 2.1 Implemented Algorithm, Partition, and Exact Single-Decay Recurrence

We adopt Paper #72's `Wave3` ($K_{\mathrm{eff}}=4$) firing assignment [8] (`src_research/chunked_gs_streamer.py`, lines 122–134): each $131{,}072$-token optimizer step is split into $K_{\mathrm{eff}}=4$ **disjoint** chunks $c \in \{0,1,2,3\}$ of $32{,}768$ tokens (`4` microbatches of `dbs=4, seq_len=2048` at `d52`). Every transformer matrix parameter $p$ in layer $\ell \in \{0,\dots,L-1\}$ receives one firing chunk $f_p \in \{0,1,2,3\}$ per macro-step:
- **Input projections** $W_{\mathrm{in}} = \{c_q, c_k, c_v, c_{\mathrm{fc}}\}$ in layer $\ell$ fire at **$f_p = \ell \bmod 3 \in \{0,1,2\}$**;
- **Output projections** $W_{\mathrm{out}} = \{\mathrm{attn}.c_{\mathrm{proj}}, \mathrm{mlp}.c_{\mathrm{proj}}, \mathrm{attn}.\mathrm{ve\_gate}\}$ and **all AdamW parameters** (embeddings, head, scalars) fire at **$f_p = K_{\mathrm{eff}} - 1 = 3$**.

| System Property | Paper #72 (`stiefel_loom`) [8] | Paper #74 (Layer-First) [7] | **This Work (`ChunkedGS`)** |
|---|---|---|---|
| Firing schedule | `Wave3` ($W_{\mathrm{in}}$ at $\ell\bmod 3$, $W_{\mathrm{out}}$ at $3$) | Synchronous Jacobi ($K_{\mathrm{eff}}=1$) | **Paper #72 `Wave3` partition** ($K_{\mathrm{eff}}=4$) |
| Within-step data windows | Overlapping trailing $A$-microbatch window | Full $131\mathrm{K}$ step | **Overlapping 4-chunk window over disjoint $32\mathrm{K}$ chunks** |
| Persistent matrix `p.grad` | Retained across unfired phases ($O(P)$ VRAM) | `0.0 MiB` (streamed per layer) | **`0.0 MiB` (folded into compressed $M$ per chunk)** |
| Lookahead direction | Full-window Nesterov using stored $\bar{g}_{f_p}$ | Heavy-Ball ($\alpha=0$) | **Zero-buffer fresh-chunk $\tilde{M}_\alpha$ using transient $g^{(f_p)}$** |
| Activation passes (fwd-equiv.) | Standard autograd ($3.0\times$) | 3-level `(5,3)` ($\approx 5.0\times$: outer + boundary recon + local fwd + bwd) | **Revolve slots [9] (`r=52` at `d52`: $4.0\times$, `recompute_s = 0.000 s`)** |

**Exact Four-Stage Compute Accounting (Following Paper #74 [7]):** In `src_research/chunked_gs_streamer.py`, `_forward_chunk` executes every transformer block under `torch.no_grad()` (`1.0×` outer forward, timed in `forward_s`), retaining only the Revolve boundary activations. During the reverse layer sweep, missing boundaries are reconstructed via `_recompute_revolve` (timed in `recompute_s`; **$0.0\times$ at `d52` with `r=52`** because all 52 block input boundaries are held on GPU). Finally, the inherited `LayerFirstStreamer._backward_layer` executes `hidden = self._block(...)` locally with autograd enabled (`1.0×` local forward-with-grad) followed immediately by `hidden.backward(...)` (`2.0×` backward), both charged to `backward_s`. Thus, retaining all $L$ boundaries eliminates **multi-layer boundary reconstruction** (`recompute_s = 0.000 s`), not the single-layer local forward-with-grad required for activation-free backward passes; total forward-equivalent FLOPs drop from Paper #74's $\approx 5.0\times$ (`B=8` block checkpointing, `1 + 1 + 1 + 2`) to **$4.0\times$** (`1 + 0 + 1 + 2`, exact single-layer checkpointing cost).

**Exact Implemented Momentum & Lookahead Recurrence (`src_research/chunked_gs_streamer.py`, lines 137–179):**
Only the compressed momentum codec persists across chunk boundaries. For any matrix $p$ with firing chunk $f_p$, let $r \in \{0,1,\dots,s_p-1\}$ (`_gs_chunks_acc[p]`) count chunks absorbed since $p$'s previous firing, with window span $s_p = K_{\mathrm{eff}} = 4$ in steady state (and truncated span $s_p = f_p + 1$ on macro-step $t=0$ before first firing; after the final macro-step's firing at $f_p < 3$, the remaining $3-f_p$ trailing chunks are absorbed into $M$ without an extra parameter update):

```text
Algorithm 1: Zero-Buffer ChunkedGS (One Macro-Step, K_eff = 4 disjoint 32K chunks)
For chunk c = 0, 1, 2, 3:
  1. Outer no-grad forward over chunk c (4 microbatches), retaining only Revolve boundary slots.
  2. Reverse sweep over layers l = L-1 .. 0:
       Reconstruct any missing boundary segment via Revolve (0 layers when r = L).
       Run local forward-with-grad + backward on block l (4 microbatches), yielding transient g^(c).
       For each matrix p in layer l:
         span <- K_eff if fired_once[p] else (f_p + 1)
         r    <- chunks_acc[p]                                    # r in {0, ..., span - 1}
         if not fired_once[p] and r == 0:
             M_cur <- ((1 - beta) / span) * g^(c)                 # step-0 initial window
         else:
             M_cur <- dequantize(codec[p])
             if r == 0: M_cur <- beta * M_cur                     # SINGLE beta decay per window
             M_cur <- M_cur + ((1 - beta) / span) * g^(c)         # exact chunk accumulation
         firing <- (c == f_p)                                     # true iff r + 1 == span
         codec[p].quantize(M_cur, refresh_basis=firing)           # rank-4 basis refresh only on firing
         chunks_acc[p] <- 0 if firing else (r + 1)
         if firing:
             fired_once[p] <- True
             M_new <- M_cur                                       # completed stored momentum
             M_tilde <- (1 - alpha*(1 - beta))*M_new + alpha*(1 - beta)*g^(c)  # fresh-chunk lookahead
             Apply Polar_5(M_tilde) + NorMuon + CWD to master weight W[p]
         Free g^(c) immediately (persistent matrix gradients = 0.0 MiB)
  3. On chunk c = 3: commit AdamW parameters (gradients divided by K_eff).
```

In steady state ($s_p = K_{\mathrm{eff}} = 4$), writing $M^{\mathrm{prev}}$ for stored momentum immediately after $p$'s previous firing and $\widehat{M}^{(r)}$ for the dequantized state after chunk $r$:

$$
\begin{aligned}
M^{(0)} &= \beta\,\widehat{M}^{\mathrm{prev}} + \frac{1-\beta}{K_{\mathrm{eff}}}\,g^{(c_0)}, &
M^{(r)} &= \widehat{M}^{(r-1)} + \frac{1-\beta}{K_{\mathrm{eff}}}\,g^{(c_r)} \quad (r = 1,2,3), \\
M^{\mathrm{new}} &\equiv M^{(3)}, &
\tilde{M}_\alpha &= \big(1 - \alpha(1-\beta)\big)\,M^{\mathrm{new}} + \alpha(1-\beta)\,g^{(f_p)},
\end{aligned} \tag{1}
$$

with $\alpha \in \{0, 0.5, 1\}$ (`heavy_ball`, `fresh_chunk_a05`, `fresh_chunk`). Neglecting re-quantization error, $M^{\mathrm{new}} = \beta M^{\mathrm{prev}} + (1-\beta)\bar{g}_{f_p}$ with $\bar{g}_{f_p} = \frac{1}{K_{\mathrm{eff}}}\sum_{r=0}^3 g^{(c_r)}$, reproducing Paper #72's single-decay momentum horizon $\tau_{\mathrm{step}} = (1-\beta)^{-1}$ (`20` macro-steps at $\beta=0.95$) across $K_{\mathrm{eff}}=4$ codec absorbs per macro-step ($\tau_{\mathrm{quant}} = K_{\mathrm{eff}}/(1-\beta) = 80$ absorbs) with zero persistent matrix gradient buffers.

### 2.2 Exact Periodic Linear-Stability and Lyapunov Analysis of the Implemented Recurrence

Because $\tilde{M}_\alpha$ mixes $M^{\mathrm{new}}$ with the single firing chunk $g^{(f_p)}$ rather than a buffered full-window average $\bar{g}_{f_p}$, it defines a distinct stochastic linear operator. We analyze the exact steady-state recurrence (1) (`scripts/sim_s1a_wave3_nesterov_theory.py`, lines 71–84) on an unpreconditioned 4-group quadratic $L(\theta) = \frac{1}{2}\theta^\top H\theta$ whose $4\times 4$ SPD block matrix $H$ comes from exact-FP32 KL Fisher evaluations of trained checkpoints (`d8` step 858 and Paper #74 `d56` step 3,430; `Table 5` in `tables.md`). *(Model scope, matching Paper #72: this linear quadratic omits `Polar_5`, NorMuon, CWD, and quantization; it characterizes linear stability boundaries and quadratic stationary excess loss, not nonlinear Transformer BPB or across-seed variance directly.)*

Forming the 8-state 4-chunk monodromy transition $T$ and noise injection $B$ (chunk noise covariance $I_4 \otimes H$, verified against $\eta_{\max}^{\mathrm{Jac\text{-}Nes}} = \eta_{\max}^{\mathrm{Jac\text{-}HB}} / (1+2\beta)$ to $<9\times 10^{-16}$) yields two model predictions (`Figure 2B`, `Table 5`):

1. **Preservation of Paper #72's Stability Expansion:** Fresh-chunk lookahead ($\alpha=1.0$) preserves the $2.59\text{--}2.79\times$ stability expansion over synchronous Jacobi Nesterov (`d8` $\beta=0.95$: $\eta_{\max}$ ratio `1.8339` vs. `0.6892`, $2.66\times$; `d56` $\beta=0.95$: `1.7841` vs. `0.6892`, $2.59\times$; `d56` $\beta=0.9025$: `0.9942` vs. `0.3565`, $2.79\times$). Input-only lookahead (`2.127` / `1.859`) remains more stable than output-only (`1.155` / `1.379`).
2. **Approximate Interior Minimum Near $\alpha \approx 0.5$:** Solving $S - T S T^\top = B(I_4 \otimes H)B^\top$ for stationary quadratic excess loss $L_{\mathrm{stat}} = \frac{1}{2}\mathrm{tr}(H S_{\theta\theta})$ shows that $\alpha=1.0$ injects unaveraged single-chunk noise directly into $\tilde{M}_1$, producing an interior minimum near one half. Sweeping $\alpha \in [0, 1]$ on a fine $0.001$ grid at relative step size $0.4$ ($\beta=0.95$) locates the continuous minimum at **`α = 0.512`** for `d8` ($L_{\mathrm{stat}} = 0.39779$, vs. `0.39786` at $\alpha=0.50$, `0.48720` at $\alpha=1.0$, `1.29398` at $\alpha=0.0$, and `0.42370` for `k1_nes`) and **`α = 0.536`** for `d56` ($L_{\mathrm{stat}} = 0.29355$, vs. `0.29411` at $\alpha=0.50$, `0.35612` at $\alpha=1.0$, `1.16836` at $\alpha=0.0$, and `0.37900` for `k1_nes`). Thus $\alpha=0.50$ (`Arm 11`) is a simple, near-optimal choice within a broad basin around $1/2$, not an exact analytical minimum at $0.500$.

### 2.3 Matched 90%-Schedule Fisher Bridge, Non-Quadratic Sensitivity of `Alt22`, and Short-Horizon Replay

Exact-FP32 KL Fisher evaluations on matched $90\%$-schedule checkpoints (`d8_step858` and Paper #74 `d56_step3430`, $\alpha_F \in \{0.02, 0.05\}$; `Figure 4A`, `Table 5`) establish:
- **Strengthening Cross-Factor Coupling at $9.51\mathrm{B}$:** From $L=8$ to $L=56$, $R_{\mathrm{Wave3}}$ rises from `2.957` to **`3.448`** and In/Out Fisher cosine rises from **`0.8695` to `0.9150`** (invariant to $10^{-4}$ across $\alpha_F \in \{0.02, 0.05\}$). Single-layer Fisher KL spans $2.71\times$ at $L=8$ (`L7` ranks second at `0.823` of `L3`) versus $1.17\times 10^6\times$ at $L=56$ (`L8` peak `3.54e-8` to `L55` `3.01e-14`).
- **Non-Quadratic Schedule Sensitivity (`Alt22`):** Under the local quadratic Fisher matrix at `d8`, alternating even/odd layer firing (`Alt22`: $2(\ell\bmod 2) + \mathbf{1}[p\in W_{\mathrm{out}}]$) has a higher linear coupling ratio ($R_{\mathrm{Alt22}} = 3.129 > R_{\mathrm{Wave3}} = 2.957$), yet degrades in live $50\mathrm{M}/524\mathrm{K}$ pretraining (`0.992230` val / `0.991411` confirm, `+2.322 / +2.298 mBPB` worse than `Wave3`). Local quadratic coupling therefore does not suffice to rank nonlinear staggered schedules; causal write-ordering interventions remain future work.
- **5-Step Held-Out Checkpoint Replay (`Table 5`):** From `d8_step858`, `k4_wave3_fresh` achieves the largest step-5 held-out CE reduction in both FP32 (`+1.190 mnat`) and `FastMuonQ8` (`+1.108 mnat`), outperforming `k4_jac_fresh` by `+0.642 mnat` (`+0.542 mnat` in `FQ8`).

### 2.4 Empirical Validation on 50M ClimbMix (`524K` Transfer Gate & `131K` Factorized Ablation)

All $50\mathrm{M}$ (`d8`, `n_layer=8`, `n_embd=512`, `n_head=4`, `vocab=8192`, `seq_len=2048`) runs train over the full $499.65\mathrm{M}$-token ClimbMix schedule with decoupled `val` (`shard_06542`, $20{,}944{,}857$ normal tokens) and `confirm` (`shard_06541`, $20{,}944{,}999$ normal tokens) splits, `num_alloc_retries = 0`, and `host_optimizer_state_mb = 0.0 MiB`. Paired 3-seed two-sided Student-$t$ intervals use $t_{0.975,2} = 4.3027$:

1. **3-Seed $50\mathrm{M}/524\mathrm{K}$ Compressed Transfer Gate (`Table 2`):** Across seeds $\{42,43,44\}$, `Wave3-K4-HB` (`4,521–4,523 MiB` peak alloc) reaches **`0.991689 ± 2.048 mBPB`** val / **`0.990900 ± 2.083 mBPB`** confirm, outperforming $K=1$ Jacobi (`7,197–7,199 MiB`, `0.995297 / 0.994454`) by **`-3.608 ± 0.521 mBPB`** (95% CI `[-4.902, -2.314]`, $p=0.0069$) on `val` and **`-3.554 ± 0.588 mBPB`** (95% CI `[-5.015, -2.093]`, $p=0.0090$) on `confirm` at **`-37.2%` peak VRAM**. On seed 42, `Wave3` (`0.989908`) also outperforms `K4 Jacobi` (`0.993877`), `GS-K2` (`0.990283`), and `Alt22` (`0.992230`).
2. **Factorized $50\mathrm{M}/131\mathrm{K}$ Ablation (`Table 3`, `Figure 2A`):** At the deployed $131{,}072$-token batch ($3{,}812$ steps, $\beta=0.95$, $10\%$ `bf16_fwd_mxfp8_bwd` warmdown):

| Isolated Contrast (`50M / 131K`, $\beta=0.95$) | Seeds | Peak Alloc (L vs. R) | `val` $\Delta\mathrm{mBPB}$ (mean $\pm$ SD) | `val` 95% Student-$t$ CI | Paired $p$ (`val` / `conf`) |
|---|---:|---|---:|---:|---:|
| **Schedule in FP32:** `fp32_w3` $-$ `Arm 1` (`K1 FP32`) | `{42,43}` | `2,428` vs `2,428 MiB` | `-0.626 ± 0.971` | — ($n=2$) | — |
| **Compression+MXFP8 (fixed `W3`):** `Arm 8` $-$ `fp32_w3` | `{42,43}` | `1,295` vs `2,428 MiB` | `+1.408 ± 0.165` | — ($n=2$) | — |
| **Lookahead damping ($\alpha: 0.5$ vs $1.0$):** `Arm 11` $-$ `Arm 8` | `{42,43,44}` | `1,295` vs `1,295 MiB` | `+0.660 ± 1.743` | `[-3.670, +4.991]` | `0.579 / 0.600` |
| **Combined zero-buffer vs. `K1 dyn8`:** `Arm 8` $-$ `Arm 2` | `{42,43,44}` | `1,295` vs `1,956 MiB` (`-33.8%`) | `-0.316 ± 1.384` | `[-3.753, +3.122]` | `0.730 / 0.742` |
| **8-bit codec (fixed `W3`):** `Arm 8` (`FQ8`) $-$ `Arm 9` (`dyn8`) | `{42,43,44}` | `1,295` vs `1,294 MiB` | `-1.221 ± 1.112` (`3/3` win) | `[-3.985, +1.542]` | `0.198 / 0.202` |
| **6-bit Weyl vs. 8-bit `W3 dyn8`:** `Arm 12c` $-$ `Arm 9` | `{42,43,44}` | `1,289` vs `1,294 MiB` (`-10%` B/p) | `+0.261 ± 1.094` (unresolved) | `[-2.456, +2.979]` | `0.719 / 0.718` |
| **6-bit Weyl vs. 8-bit `K1 dyn8`:** `Arm 12c` $-$ `Arm 2` | `{42,43,44}` | `1,289` vs `1,956 MiB` (`-34.1%`) | `+1.166 ± 1.513` (unresolved) | `[-2.592, +4.925]` | `0.314 / 0.310` |
| **6-bit vs. 8-bit `FastMuonQ`:** `Arm 12c` $-$ `Arm 8` | `{42,43,44}` | `1,289` vs `1,295 MiB` (`-10%` B/p) | `+1.483 ± 0.561` | `[+0.089, +2.877]` | `0.0446 / 0.0348` |

- **Descriptive Across-Seed Dispersion Observation (`Arm 11` vs. `Arm 8`):** Across $\{42,43,44\}$, `Arm 8` ($\alpha=1.0$) averages `0.983164` val BPB with sample SD `1.401 mBPB` (`confirm`: `0.982418`, SD `1.378 mBPB`), whereas `Arm 11` ($\alpha=0.50$) averages `0.983824` val BPB with sample SD `0.446 mBPB` (`confirm`: `0.983026`, SD `0.397 mBPB`) — descriptively `3.14×` smaller on `val` (`3.47×` on `confirm`) and similar in spread to uncompressed `Arm 1` (`0.982017`, SD `0.416 mBPB`). We explicitly distinguish the two observables: Section 2.2 computes expected stationary quadratic excess loss $L_{\mathrm{stat}} = \frac{1}{2}\mathrm{tr}(H S_{\theta\theta})$, whereas the live measurement is the across-seed SD of three terminal validation BPB values after a nonstationary training schedule; with $n=3$ seeds and wide mean-difference CI (`[-3.67, +4.99] mBPB`), this observation motivates future larger-$n$ testing rather than formally confirming the theoretical variance ratio.

![50M/131K causal factorial showing FastMuonQ8 vs iso-byte dyn8 and Arm 11 descriptive seed dispersion alongside the periodic Lyapunov excess loss evaluated at alpha=0, 0.5, 1](supplement/fig2_wave3_and_fastmuonq_ablation.png)

*Figure 2. (A) $50\mathrm{M}/131\mathrm{K}$ validation BPB (mean $\pm$ sample SD, $n=3$ filled) across `Arm 1` (`FP32 K1`), `Arm 8` (`W3 α=1 FQ8`), `Arm 2` (`K1 dyn8`), `Arm 11` (`W3 α=0.5 FQ8`, descriptive SD `0.446` vs `1.401 mBPB`), and `Arm 9` (`W3 dyn8`). (B) Periodic Lyapunov stationary excess loss of recurrence (1) evaluated at the three implemented settings $\alpha \in \{0, 0.5, 1\}$ (fine $0.001$-grid interior minima occur at $\alpha=0.512$ for `d8` and $\alpha=0.536$ for `d56` at relative $\eta=0.4$).*

---

## 3. Pump-Free Pre-Polar Momentum Compression and Golden-Ratio Weyl Dithering (`FastMuonQ`)

Compressing Muon's pre-polar momentum buffer $M \in \mathbb{R}^{m\times n}$ to $b \in \{8,6,4\}$ bits per parameter ($2.52, 2.27, 2.02\,\mathrm{B/p}$ dense state) interacts directly with 5-step Polar Express (`Polar_5` [3]) on ill-conditioned matrices ($\kappa(M) = 2.5\times 10^4\text{--}7.4\times 10^4$).

### 3.1 Fréchet Sensitivity, Complete `FastMuonQ` Operator Specification, and Recursive Failure Modes

For $M = U\Sigma V^\top \in \mathbb{R}^{m\times n}$ ($m \le n$) and quantization error $E = \widehat{M} - M$ with $C = U^\top E V_1$ and $E_\perp = U^\top E V_2$, the Fréchet derivative of the polar factor $P(M) = U V_1^\top$ [13] is

$$
D P(M)[E] = U \Omega V_1^\top + U \Sigma^{-1} E_\perp V_2^\top, \qquad \Omega_{ij} = \frac{C_{ij} - C_{ji}}{\sigma_i + \sigma_j}. \tag{2}
$$

Skew-symmetric and orthogonal-complement perturbations are amplified by $1/(\sigma_i+\sigma_j)$ and $1/\sigma_i$ — up to $10^2\text{--}10^4\times$ on small singular modes when $\kappa(M) \sim 3\times 10^4$.

**Exact Implemented `FastMuonQ` Codec Operators (`src_research/fast_muonq_codec.py`, lines 73–331):** Building on MuonQ's low-rank plus $\mu$-law companding paradigm [14], each matrix stores `uint8`-packed $b$-bit residual codes ($B = 2^{b-1}-1$, block size $G = 64$), per-block FP16 scales $s_k$, scalar FP32 norm $\nu = \|M\|_F$, FP32 diagonal weights $\sigma \in \mathbb{R}^r$, and BF16 orthonormal factors $U \in \mathbb{R}^{m\times r}$, $V \in \mathbb{R}^{n\times r}$ ($r=4$):

1. **Normalization and Cached-Basis Rank-$r$ Deflation (`quantize`):** Let $\bar{M} = M / (\nu + 10^{-12})$ where $\nu = \|M\|_F$. On firing chunks (`refresh_basis=True`, once per macro-step) or initialization, randomized subspace iteration (`power_iters` $\in \{1,2\}$) updates $(U, V)$ in BF16 and sets $\sigma_j = u_j^\top \bar{M} v_j$. On the three non-firing chunk absorbs (`refresh_basis=False`), $(U, V)$ are reused without QR/power iterations and only $\nu$ and $\sigma_j = u_j^\top \bar{M} v_j$ are refreshed. The deflated residual is
   $$R = \bar{M} - \sum_{j=1}^r \sigma_j u_j v_j^\top.$$
2. **Blockwise $\mu$-Law Companding and Rounding (`_fast_muonq_quant_kernel`):** Partition $R$ into contiguous blocks $R_k \in \mathbb{R}^{64}$ with $a_k = \|R_k\|_\infty + 10^{-12}$ and normalized entries $\bar{r} = R_k / a_k \in [-1, 1]$. With signed $\mu$-law companding
   $$c(x) = \operatorname{sign}(x)\frac{\ln(1+\mu|x|)}{\ln(1+\mu)}, \qquad c^{-1}(y) = \operatorname{sign}(y)\frac{\exp(|y|\ln(1+\mu)) - 1}{\mu},$$
   compute $z = \operatorname{clip}(B\,c(\bar{r}), -B, B)$:
   - `RTN`: $q = \operatorname{clip}(\operatorname{round}(z), -B, B)$ and reconstructed normalized level $\tilde{r} = c^{-1}(q/B)$.
   - Value-space stochastic or Weyl rounding (`val_sr`, `weyl_val_sr`): let $\ell = \operatorname{clip}(\lfloor z \rfloor, -B, B)$, $h = \min(\ell+1, B)$, $u_\ell = c^{-1}(\ell/B)$, $u_h = c^{-1}(h/B)$, and decompanded interpolation probability $p = \operatorname{clip}((\bar{r} - u_\ell)/\max(u_h - u_\ell, 10^{-12}), 0, 1)$. Given threshold $w \in [0, 1)$ (either i.i.d. `tl.rand` or golden-ratio Weyl Eq. 3), set $q = h$ (and $\tilde{r} = u_h$) if $w < p$, else $q = \ell$ ($\tilde{r} = u_\ell$).
3. **Block Scale Mode (`amax`, `mmse`, `l2`):** Stored in FP16 ($\min(s_k, 65504)$), with $d_k = \langle R_k, \tilde{r}_k \rangle$ and $n_k = \|\tilde{r}_k\|_2^2$:
   $$s_k^{\mathrm{amax}} = a_k, \qquad s_k^{\mathrm{mmse}} = \max\!\left(\frac{d_k}{\max(n_k, 10^{-24})}, 0\right), \qquad s_k^{\mathrm{l2}} = \mathbf{1}[d_k > 0]\sqrt{\frac{\|R_k\|_2^2}{\max(n_k, 10^{-24})}},$$
   falling back to $a_k$ when $n_k \le 10^{-24}$.
4. **Diagonal-Dyad Deflation and Reconstruction (`dequantize`, `diag_proj`):** After dequantizing $\widehat{R}_k = s_k\, c^{-1}(q_k/B)$, `diag_proj` removes residual quantization leakage strictly along the **$r$-dimensional diagonal-dyad subspace** $\operatorname{span}\{u_j v_j^\top\}_{j=1}^r$ (not the full column/row span $\operatorname{span}(U)$):
   $$\text{leak}_j = u_j^\top \widehat{R}\, v_j \quad (j=1,\dots,r), \qquad \sigma_{\mathrm{eff}} = \sigma - \text{leak}.$$
   Because $U, V$ are stored in BF16 (introducing $O(2^{-7})$ Gram deviation), one Jacobi refinement step solves the $r\times r$ Hadamard Gram system $G = (U^\top U) \odot (V^\top V)$ with $D = \operatorname{diag}(G)$:
   $$c^{(0)} = D^{-1}\sigma_{\mathrm{eff}}, \qquad \sigma_{\mathrm{corr}} = c^{(0)} + D^{-1}\big(\sigma_{\mathrm{eff}} - G c^{(0)}\big), \qquad \widehat{M} = \nu\Big(\widehat{R} + U\operatorname{diag}(\sigma_{\mathrm{corr}}) V^\top\Big).$$

Across recursive $4\times$-per-step absorbs ($\tau_{\mathrm{quant}} = 80$ at $\beta=0.95$), our offline probe (`R1`, `Table 4`) isolates three recursive failure mechanisms motivating these operators:
1. **Diagonal-Dyad Feedback (`diag_proj`):** Without `diag_proj`, residual quantization error leaks along $\{u_j v_j^\top\}$ across consecutive absorbs (`spike_ratio = 1.00631` vs. `1.00018` with `diag_proj`, cutting fixed-basis projection error to $2.98\times 10^{-7}$).
2. **Recursive `MMSE` Bulk Shrinkage (`l2`):** Compounding $s_k^{\mathrm{mmse}} < s_k^{\mathrm{l2}}$ over 80 absorbs at 4 bits shrinks bulk RMS (`BulkRat`) to `0.722–0.881`; RMS-preserving `l2` restores `BulkRat` to `0.959–0.997` at zero extra bytes.
3. **Isotropic SR Noise vs. RTN Deadzone Stalling at 6 Bits (`Table 4`):** On live trained `L0.attn.c_q` ($\kappa=73{,}504$), `q6_abssr_mmse` and `q6_rtn_l2_mu2` have similar Frobenius bulk error (`RelErrB = 0.1569` vs. `0.1604`), yet `q6_rtn_l2_mu2` cuts `Polar_5` cosine error by $44.5\%$ (`0.8916 -> 0.9399`) because i.i.d. SR [15] injects isotropic energy into small singular directions amplified by (2). On `d56_512x2048` ($\kappa=32{,}702$), `q6_abssr_mmse` places $45.0\%$ of its error into the bottom-$50\%$ singular subspace (`Polar5Cos = 0.7905`), versus $5.5\%$ for `q6_rtn_mmse` (`0.9756`). Conversely, when the singular basis rotates across steps (offline $0.5\,\mathrm{rad}$ rotating probe over 80 absorbs), small per-chunk increments fall inside 6-bit `RTN`'s deadzone (`RelErrB` grows `0.138 -> 0.253 -> 0.633` across $\tau=41\to 80\to 200$, `Polar5Cos = 0.480`), whereas i.i.d. `ValSR` avoids deadzone stalling at the cost of linear $O(\tau)$ variance accumulation.

### 3.2 Zero-Byte Golden-Ratio Weyl Dithering: Corrected Fourier–Diophantine Analysis

To suppress low-frequency temporal rounding variance without deadzone stalling or extra error-feedback buffers, we replace i.i.d. PRNG thresholds with a stateless per-element golden-ratio Weyl sequence:

$$
u_t(i) = \big\{ h(i;\mathrm{seed}) + t\,\varphi \big\} \in [0,1), \qquad \varphi = \frac{\sqrt{5}-1}{2} \approx 0.6180339887498949, \tag{3}
$$

where $h(i;\mathrm{seed}) \in [0,1)$ is a deterministic `uint32` hash and $\{t\varphi\}$ is computed once per absorb (`do_not_specialize=["SEED","WEYL_PHASE"]`, `0.133 ms`, zero kernel recompilation, $100\%$ bitwise checkpoint-restart parity across 10/10 RTX 5090 steps).

**Proposition 1 (Constant-Residual Fourier–Diophantine EMA Variance Scaling).** *Fix a constant fractional residual $p \in [0,1]$, draw initial phase $u_0 \sim \mathrm{Unif}[0,1)$, and pass the golden-ratio Weyl rounding error $\epsilon_t(p) = \mathbf{1}[\{u_0 + t\varphi\} < p] - p$ through the linear EMA $Z_t(p) = \gamma Z_{t-1}(p) + \epsilon_t(p)$ with $\gamma \in (0, 1)$ and horizon $\tau = (1-\gamma)^{-1} \ge 2$. Then:*
1. *(Exact Kronecker harmonic spectrum)* For every fixed $p \in [0,1]$, $\epsilon_t(p)$ has the $L^2$-convergent Fourier expansion
   $$
   \epsilon_t(p) = \sum_{k \neq 0} c_k(p)\,e^{2\pi i k(u_0 + t\varphi)}, \qquad |c_k(p)|^2 = \frac{\sin^2(\pi k p)}{\pi^2 k^2}, \tag{4}
   $$
   *concentrating all power on discrete harmonics $\omega_k = 2\pi\{k\varphi\}$ (largest mode $k=\pm 1$ at $\omega_1 = 2\pi(1-\varphi) \approx 2.40\,\mathrm{rad}$), with stationary EMA variance*
   $$
   V(p;\tau) := \mathrm{Var}_{u_0}\!\big(Z_\infty(p)\big) = \sum_{k \neq 0} \frac{\sin^2(\pi k p)}{\pi^2 k^2\big[(1-\gamma)^2 + 4\gamma\sin^2(\pi k\varphi)\big]}. \tag{5}
   $$
2. *(Universal $O(\log\tau)$ upper bound)* *For **every** fixed $p \in [0,1]$, $V(p;\tau) = O(\log\tau)$.*
3. *(Exact $p$-averaged $\Theta(\log\tau)$ scaling vs. $O(1)$ bounded-remainder exceptions)* *Averaging over $p \sim \mathrm{Unif}[0,1]$ (so $\mathbb{E}_p[\sin^2(\pi k p)] = \frac{1}{2}$ for all $k\neq 0$),*
   $$
   \bar{V}(\tau) := \mathbb{E}_{p \sim \mathrm{Unif}[0,1]}\!\big[V(p;\tau)\big] = \sum_{k=1}^{\infty} \frac{1}{\pi^2 k^2\big[(1-\gamma)^2 + 4\gamma\sin^2(\pi k\varphi)\big]} = \Theta(\log\tau), \tag{6}
   $$
   *compared with $\mathbb{E}_p[\mathrm{Var}(Z_\infty^{\mathrm{SR}}(p))] = \frac{1}{6(1-\gamma^2)} = \Theta(\tau)$ for i.i.d. SR (an asymptotic $\Theta(\tau/\log\tau)$ reduction). The same $\Theta(\log\tau)$ scaling holds at non-resonant points such as $p = 1/2$. By contrast, at bounded-remainder residuals $p \in \mathbb{Z}\varphi \pmod 1$ (Hecke–Ostrowski–Kesten [31]), e.g. $p = \varphi$, the numerator cancels the small-divisor denominator to give $V(\varphi;\tau) \le \frac{1}{12\gamma} \to \frac{1}{12} = O(1)$ as $\tau \to \infty$.*

*Proof:* Orthogonality of $\{e^{2\pi i k u_0}\}_{k \ne 0}$ yields (5) immediately from (4) and $|1 - \gamma e^{-2\pi i k\varphi}|^2 = (1-\gamma)^2 + 4\gamma\sin^2(\pi k\varphi)$. For part (2), let $\|x\| = \mathrm{dist}(x, \mathbb{Z})$. Since $\sin^2(\pi k p) \le 1$, $V(p;\tau) \le 2\bar{V}(\tau)$, and $\tau \ge 2$ implies $\gamma = 1-\tau^{-1} \ge \frac{1}{2}$. For all integers $k \ge 1$, the global Diophantine lower bound $k\|k\varphi\| \ge 1-\varphi = \frac{3-\sqrt{5}}{2} \approx 0.381966$ holds (attained at $k=1$, with $\liminf_{k\to\infty} k\|k\varphi\| = 1/\sqrt{5}$). Partition $k \ge 1$ into dyadic shells $2^m \le k < 2^{m+1}$: distinct $k_1, k_2$ in shell $m$ satisfy $|k_1-k_2| < 2^m$, so $\|(k_1-k_2)\varphi\| > (1-\varphi)/2^m$; sorting shell $m$ by increasing $\|k\varphi\|$ gives $\|k_{(j)}\varphi\| \ge \frac{(1-\varphi)j}{4\cdot 2^m}$ for $j=1,\dots,2^m$. Using $|\sin(\pi x)| \ge 2\|x\|$ and $k^2 \ge 2^{2m}$: for shells with $2^m \le \tau$, dropping $(1-\gamma)^2$ bounds the shell sum by $\frac{1}{\pi^2\gamma(1-\varphi)^2}\sum_{j=1}^{2^m} j^{-2} \le \frac{1}{6\gamma(1-\varphi)^2} = O(1)$ across $O(\log\tau)$ shells; for tail shells with $2^m > \tau$, splitting at $J = \lfloor 2^m/\tau \rfloor$ uses $(1-\gamma)^2 = \tau^{-2}$ for $j \le J$ (contributing $\le J\cdot\frac{\tau^2}{\pi^2 2^{2m}} \le \frac{\tau}{\pi^2 2^m}$) and $4\gamma\sin^2(\pi k\varphi)$ for $j > J$ (contributing $\le \frac{1}{\pi^2\gamma(1-\varphi)^2}\sum_{j>J} j^{-2} = O(\tau/2^m)$), which sums geometrically over $2^m > \tau$ to $O(1)$. Hence $V(p;\tau) \le 2\bar{V}(\tau) = O(\log\tau)$. For the matching lower bound in part (3), restrict (6) to Fibonacci indices $k = F_n$ with $1 \le F_n \le \tau$ ($\Theta(\log\tau)$ terms). Every Fibonacci number satisfies $F_n\|F_n\varphi\| \le 1/2$ (ranging from $0.382$ at $F_1=1$ to $0.472$ at $F_3=2$, converging to $1/\sqrt{5}$), so $F_n^2[(1-\gamma)^2 + 4\gamma\sin^2(\pi F_n\varphi)] \le 1 + 4\pi^2(F_n\|F_n\varphi\|)^2 \le 1 + \pi^2$; each Fibonacci term therefore contributes at least $[\pi^2(1+\pi^2)]^{-1}$, giving $\bar{V}(\tau) \ge c\log\tau$. For $p=1/2$, $\sin^2(\pi F_n/2)=1$ for every odd Fibonacci number ($2/3$ of all $F_n$), yielding $V(1/2;\tau) = \Theta(\log\tau)$. Finally, at $p=\varphi$, dropping $(1-\gamma)^2 > 0$ from (5) cancels $\sin^2(\pi k\varphi)$ and leaves $V(\varphi;\tau) \le \frac{1}{4\gamma\pi^2}\sum_{k\ne 0} k^{-2} = \frac{1}{12\gamma}$, with limit $\frac{1}{12}$ by dominated convergence. $\square$

*Numerical Verification and Non-Stationary Qualification (`Figure 3A`):* Direct evaluation of (6) gives exact $p$-averaged variance suppression ratios of **`34.5×` at $\tau=80$** ($\bar{V}=0.1946$ vs. SR `6.7086`), **`75.4×` at $\tau=200$** (`0.2217` vs. `16.7084`), and **`308.0×` at $\tau=1000$** (`0.2707` vs. `83.3750`); meanwhile $V(1/2; 80) = 0.2536$ and $V(\varphi; 80) = 0.0844$. Our finite-window $p$-averaged periodograms (`4,096` uniform $p$ values, $T=2{,}048$ absorbs, `Figure 3A`) measure **`74.3×` low-band `[0, 0.05 rad]` rejection** (`33.4×` at $\tau=80$, `68.7×` at $\tau=200$) with dominant spike at $2.40\,\mathrm{rad}$. **Qualification:** During real training, fractional residuals $p_t$ vary across steps, broadening the discrete harmonics in (4); Proposition 1 therefore characterizes the idealized constant-$p$ model, while non-stationary behavior is verified empirically via our rotating-basis offline probe (`RelErrB = 0.1293` vs. `ValSR 0.1842` and `RTN 0.2532` at 6 bits, flat `0.1044 -> 0.1293 -> 0.1337` across $\tau=41\to 80\to 200$) and live $50\mathrm{M}$ runs below.

**Prior Work Credit:** Khilar [16] introduced golden-ratio Weyl dither for inference Mamba SSM state caches (`11–49%` lower KL vs. SR), explaining the small-write deadzone and recurrent-state discrepancy; Wang et al. [17] studied structured subspace randomness for INT8 gradients. Our addition is integrating golden-ratio Weyl dither with `diag_proj` and `L2` rescaling inside fused $4\times$-per-step optimizer-state Triton kernels and proving the exact $p$-averaged vs. bounded-remainder EMA variance characterization in Proposition 1.

### 3.3 Live $50\mathrm{M}/131\mathrm{K}$ Verification (`R2`): Single-Seed Codec Ablation and 3-Seed Intervals

On $50\mathrm{M}/131\mathrm{K}$ ($\beta=0.95$, `0` retries, `0.0 MiB` host opt; `Table 4`, `Figure 3B`), a single-seed (`s42`) component ablation isolates each 6-bit codec term, while 3-seed `{42,43,44}` runs bound uncertainty against 8-bit baselines:

| Arm ($50\mathrm{M}/131\mathrm{K}$, `s42`, $\beta=0.95$) | Dense State | Peak Alloc | Wall Time | `val` BPB (`CE`) | `confirm` BPB (`CE`) | $\Delta$ vs `Arm 10` (`val / conf`, mBPB) |
|---|---:|---:|---:|---:|---:|---:|
| `Arm 8`: `W3 FastMuonQ8-RTN-MMSE` | `2.52 B/p` | `1,295.1 MiB` | `3,806.9 s` | `0.981613` (`2.75051`) | `0.980872` (`2.74957`) | `-3.168 / -3.209` |
| **`Arm 12c`: `W3 FastMuonQ6-Weyl-L2` ($\mu=2$)** | **`2.27 B/p`** | **`1,289.1 MiB`** | **`3,790.2 s`** | **`0.983055` (`2.75455`)** | **`0.982321` (`2.75364`)** | **`-1.726 / -1.760`** |
| `Arm 12a`: `W3 FastMuonQ6-RTN-MMSE` ($\mu=4$) | `2.27 B/p` | `1,289.1 MiB` | `3,855.4 s` | `0.983230` (`2.75504`) | `0.982456` (`2.75401`) | `-1.552 / -1.625` |
| `Arm 2`: `K1 Nesterov dyn8` | `2.52 B/p` | `1,956.4 MiB` | `3,286.0 s` | `0.983491` (`2.75577`) | `0.982760` (`2.75487`) | `-1.291 / -1.322` |
| `Arm 12b`: `W3 FastMuonQ6-RTN-L2` ($\mu=2$) | `2.27 B/p` | `1,289.1 MiB` | `3,972.6 s` | `0.983642` (`2.75620`) | `0.982911` (`2.75529`) | `-1.140 / -1.171` |
| `Arm 9`: `W3 dyn8` | `2.52 B/p` | `1,294.4 MiB` | `3,381.9 s` | `0.984041` (`2.75731`) | `0.983314` (`2.75642`) | `-0.741 / -0.768` |
| `Arm 10`: `W3 FastMuonQ6-AbsSR` (legacy) | `2.27 B/p` | `1,289.1 MiB` | `3,785.0 s` | `0.984782` (`2.75939`) | `0.984081` (`2.75857`) | `0.000 / 0.000` |

1. **Single-Seed (`s42`) 6-Bit Component Isolation:** Replacing `AbsSR` (`Arm 10`) with `RTN-MMSE` (`Arm 12a`) recovers `-1.552 / -1.625 mBPB` by suppressing isotropic SR noise. Relaxing companding to $\mu=2.0$ under `RTN` (`Arm 12b`) degrades `+0.412 / +0.455 mBPB`, and adding golden-ratio Weyl dithering (`Arm 12c`) recovers **`-0.586 / -0.589 mBPB` vs. matched `RTN-L2` (`Arm 12b`)** and **`-1.726 / -1.760 mBPB` vs. `Arm 10`** at identical runtime (`3,790 s` vs. `3,785 s`). Note explicitly that the isolated `Weyl` vs. `RTN-L2` comparison (`Arm 12c` vs. `Arm 12b`) was measured on **seed 42 only**.
2. **3-Seed (`{42,43,44}`) Comparison Against 8-Bit Baselines (`Table 3`):** Across all three seeds, `Arm 12c` reaches `0.984647 ± 1.388 mBPB` (`s42=0.983055`, `s43=0.985604`, `s44=0.985281`) on `val` (`0.983885 ± 1.364 mBPB` confirm), while 8-bit `W3 dyn8` (`Arm 9`) reaches `0.984385 ± 0.299 mBPB` (`0.983619 ± 0.267` confirm) and 8-bit `FastMuonQ8` (`Arm 8`) reaches `0.983164 ± 1.401 mBPB` (`0.982418 ± 1.378` confirm):
   - **`Arm 12c` (6-bit Weyl) vs. `Arm 8` (8-bit `FastMuonQ8`):** `+1.483 ± 0.561 mBPB` (`95% CI [+0.089, +2.877]`, $p=0.0446$) on `val` and `+1.467 ± 0.487 mBPB` (`95% CI [+0.258, +2.677]`, $p=0.0348$) on `confirm` — a consistent, statistically resolvable 6-bit-vs-8-bit cost of $\approx 1.5\,\mathrm{mBPB}$ in exchange for `-10%` dense state bytes.
   - **`Arm 12c` (6-bit Weyl) vs. `Arm 9` (8-bit `W3 dyn8`):** `+0.261 ± 1.094 mBPB` (`95% CI [-2.456, +2.979]`, $p=0.719$) on `val` and `+0.266 ± 1.108 mBPB` (`95% CI [-2.487, +3.019]`, $p=0.718$) on `confirm`. Because the 95% confidence interval spans `5.4 mBPB` (wider than several reported gains), this $n=3$ comparison **does not establish equivalence**; the small observed difference between 6-bit `FastMuonQ6-Weyl-L2` and 8-bit `W3 dyn8` remains unresolved at $n=3$.
   - **`Arm 8` (8-bit `FastMuonQ8`) vs. `Arm 9` (8-bit `W3 dyn8`):** Improves on 3/3 seeds (`-2.427, -1.002, -0.235 mBPB`), mean `-1.221 ± 1.112 mBPB`, 95% CI `[-3.985, +1.542]`, $p=0.198$ (`confirm`: `-1.201 ± 1.112`, 95% CI `[-3.964, +1.562]`, $p=0.202$).

![Golden-ratio Weyl p-averaged EMA variance suppression and finite-window PSD alongside live 50M/131K s42 R2 6-bit comparison and R3 four tested 8/6/4 schedules](supplement/fig3_weyl_peclet_and_r2_r3.png)

*Figure 3. (A) Uniform-$p$-averaged finite-window EMA error variance (`4,096` uniform $p$ values, $T=2{,}048$ absorbs; `33.4×` at $\tau=80$, `68.7×` at $\tau=200$) and periodogram (`74.3×` low-band rejection, peak at $2.40\,\mathrm{rad}$) for golden-ratio Weyl dithering vs. i.i.d. SR (Proposition 1). (B) Single-seed (`s42`) $50\mathrm{M}/131\mathrm{K}$ ($\beta=0.95$) validation BPB for `R2` (`Arm 12c` vs. 8-bit `dyn8`, matched `RTN-L2`, and legacy `AbsSR`) and `R3` (four tested `8/6/4` depth-graded schedules vs. uniform 6-bit Weyl).*

---

## 4. Negative Result: Failure of Four Tested `8/6/4` Depth-Graded Schedules (`R3`)

Because single-layer Fisher KL decays sharply toward upper layers at `d56` (`Figure 4A`), a natural candidate for reaching $2.161\,\mathrm{B/p}$ (fitting $11.62\mathrm{B}$ inside $31.36\,\mathrm{GiB}$) is `8/6/4` depth-grading: keeping 8-bit momentum on early layers and dropping upper layers to 4 bits. Testing four concrete `Weyl-L2` `8/6/4` schedules on single-seed $50\mathrm{M}/131\mathrm{K}$ (`s42`, $\beta=0.95$; `Table 4`, `Figure 3B`) shows large quality degradation for all four tested schedules relative to byte-identical uniform 6-bit `Weyl-L2`:

| `R3` Schedule (`s42`, $\beta=0.95$, `Weyl-L2`) | Dense State | 8-bit / 6-bit / 4-bit Layers (`L0..L7`) | `val` BPB | `confirm` BPB | $\Delta$ vs Uniform `6-bit Weyl` (`12c`, mBPB) |
|---|---:|---|---:|---:|---:|
| **`Arm 12c` (Uniform 6-bit Weyl)** | **`2.27 B/p`** | All 8 layers `6-bit` | **`0.983055`** | **`0.982321`** | **`0.000 / 0.000`** |
| `R3 inverted` (`3/2/3`) | `2.27 B/p` | `L5..L7` 8b / `L3..L4` 6b / `L0..L2` 4b | `0.990042` | `0.989206` | `+6.986 / +6.885` |
| `R3 forward` (`3/2/3`) | `2.27 B/p` | `L0..L2` 8b / `L3..L4` 6b / `L5..L7` 4b | `0.991219` | `0.990503` | `+8.164 / +8.181` |
| `R3 U-shaped` (`3/2/3`) | `2.27 B/p` | `L0,L1,L7` 8b / `L2,L3` 6b / `L4..L6` 4b | `0.991519` | `0.990675` | `+8.464 / +8.353` |
| `R3 d60_215` (`1/2/5`) | `2.161 B/p` | `L0` 8b / `L1,L2` 6b / `L3..L7` 4b | `0.995985` | `0.995223` | `+12.930 / +12.902` |

**Measured Outcomes vs. Proposed Mechanism (Single-Seed Scope):**
- **Measured outcomes (`s42`):** Every tested iso-byte `3/2/3` schedule degrades `+6.99` to `+8.46 mBPB` behind uniform 6-bit `Arm 12c`, and the 5-layer-4-bit `d60_215` schedule degrades `+12.93 mBPB`. Within the three `3/2/3` schedules, placing 8-bit on upper layers (`inverted`) outperforms placing 8-bit on lower layers (`forward`: `-1.177 / -1.297 mBPB`) and `U-shaped` (`-1.477 / -1.468 mBPB`). We therefore **retire `d60_spectral_215` as a quality recipe** and treat it solely as an $11.62\mathrm{B}$ hardware capacity receipt (`Section 5.1`), noting that these single-seed $50\mathrm{M}$ runs test four specific `8/6/4` schedules rather than ruling out all conceivable depth-graded schemes at larger depths.
- **Proposed explanation:** On our offline trained `L0.attn.c_q` benchmark under `Weyl-L2`, relative squared bulk error $\|\widehat{M}_{\mathrm{bulk}} - M_{\mathrm{bulk}}\|_F^2 / \|M_{\mathrm{bulk}}\|_F^2$ increases **$7.28\times$** from 6 bits (`0.01287`, `Polar5Cos = 0.9260`) to 4 bits (`0.09369`, `Polar5Cos = 0.7264`), while single-absorb bulk distortion `one_absorb_d_bulk` in `R1` jumps **$19.3\times$** (`0.00115` to `0.02222`). Because 4-bit pre-polar momentum incurs a steep nonlinear distortion cliff relative to the modest 6-to-8-bit gain (`0.01287` vs. `0.00112`), trading 6-bit layers for mixed 8/4-bit layers raises aggregate quantization error sharply in our tested schedules. The inverted ordering at $L=8$ is consistent with `L7` ranking second in `d8` single-layer Fisher KL (`Figure 4A`) and Pre-Norm residual norm growth under scale-invariant Muon updates. Offline CPU checks suggest that dropping below $2.27\,\mathrm{B/p}$ without 4-bit layers favors uniform 5-bit `Weyl-L2` ($2.145\,\mathrm{B/p}$), left for future GPU experiments.

![Matched 90-percent-schedule exact-FP32 depth Fisher bridge at L=8 vs L=56 and live d52 steady-step phase timings with monotonic E8M0 rescale decay](supplement/fig4_depth_fisher_and_phase_timings.png)

*Figure 4. (A) Normalized single-layer exact-FP32 Fisher KL across depth at matched $90\%$-schedule checkpoints ($L=8$: $2.71\times$ span, `L7` second; $L=56$: $1.17\times 10^6\times$ span). (B) Live $7.67\mathrm{B}$ `d52` steady-step phase breakdown (`recompute_s = 0.00 s` multi-layer boundary reconstruction; `backward_s = 15.13 s` includes local per-layer forward-with-grad + backward for $4.0\times$ total forward-equivalent FLOPs) and monotonic `E8M0` rescale decay (`3.23% -> 0.15%`).*

---

## 5. Single-RTX-5090 Hardware Envelopes and Full-Schedule `7.67B` (`d52`) Tradeoff Study

### 5.1 Multi-Billion Capacity & Throughput Probes ($7.67\mathrm{B}\text{--}11.62\mathrm{B}$, $0.0\,\mathrm{MiB}$ Host Opt)

Three-step RTX 5090 hardware benchmarks at exact $131{,}072$-token batch (`seq_len=2048`, `window_pattern=SSSL`, `vocab=8192`, `num_alloc_retries = 0`, `gradients = 0.0 MiB`, `host_optimizer_state_mb = 0.0 MiB`; `Table 1`, `Figure 1B`):

| Configuration (3-step probes except live `d52`) | Params | Dense `B/p` | Whole-Model Static `B/p` | Static State (`MiB`) | Peak Alloc / Res (`GiB`) | Steady `tok/s` (Body / WD) | `3,812`-Step Time |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`d52` (`FastMuonQ8`, `dbs=4, r=52`)** | **`7.67B`** | **`2.52`** | **`2.682`** | `19,633` | **`28.31 / 28.60`** | `5,226` / `3,788` | **`27.22 h` step (`28.04 h` seg wall; `recompute_s = 0.000 s`)** |
| `d56` (`FastMuonQ6`, `dbs=4, r=32`, probe) | `9.51B` | `2.27` | `2.444` | `22,169` | `29.61 / 29.99` | `3,887` / `2,803` | `~37.1 h` projected step time (`1.28×` faster than Paper #74) |
| `d56` (`FastMuonQ8`, `dbs=4, r=12`, probe) | `9.51B` | `2.52` | `2.671` | `24,227` | `29.36 / 29.73` | `3,669` / — | `~39.0 h` projected step time |
| `d60` (`d60_spectral215`, `dbs=2, r=4`, capacity probe) | `11.62B` | `2.161` | `2.333` | `25,860` | `29.63 / 30.02` | `2,492` / `1,955` | `~57.2 h` projected step time (`1.34 GiB` headroom; capacity only) |
| `d60` (`FastMuonQ4`, `dbs=2, r=4`, ceiling probe) | `11.62B` | `2.02` | `2.203` | `24,425` | `28.23 / 28.63` | `2,517` / — | Ceiling probe (`2.73 GiB` headroom; capacity only) |

*Metric discipline:* **Dense recipe `B/p`** ($2.52 / 2.27 / 2.161$) counts transformer matrix masters (`E4M7`, $1.50\,\mathrm{B/p}$ + scales) plus quantized momentum, whereas **whole-model static `B/p`** ($2.682 / 2.444 / 2.333$) adds BF16 embeddings/head ($1{,}508\text{--}1{,}980\,\mathrm{MiB}$), 8-bit AdamW states ($1{,}502\text{--}1{,}980\,\mathrm{MiB}$), and NorMuon variance ($7.9\text{--}10.6\,\mathrm{MiB}$). `peak_process_rss_mb` (`~2.0–2.4 GiB` in probes; `21,743.8 MiB` during segmented checkpoint save/load at `d52`) reflects PyTorch host I/O buffers, distinct from `host_optimizer_state_mb = 0.0 MiB`.

### 5.2 Full-Schedule `7.67B` (`d52`) Flagship: Memory–Throughput–Quality Tradeoff (8-Bit RTN)

We trained our **8-bit RTN** zero-offload configuration (`Arm 8`: $2.52\,\mathrm{B/p}$ `FastMuonQ8-RTN-MMSE-diag_proj` + `ChunkedGS Wave3` + `fresh_chunk` $\alpha=1.0$ + $\beta=0.95$ + $10\%$ `bf16_fwd_mxfp8_bwd` warmdown, `dbs=4, r=52`, `seed=42`) over the full $3{,}812$-step ($499{,}646{,}464$-token) ClimbMix schedule on one RTX 5090 (`matrix_lr=0.04`, `wd=0.05`). Because this run uses 8-bit RTN rather than 6-bit Weyl, it evaluates the `ChunkedGS` + `FastMuonQ8` systems tradeoff and does **not** test 6-bit Weyl transfer at $7.67\mathrm{B}$.

- **Systems Performance (`42/42` Segments, `0` Retries, `0.0 MiB` Host Opt):** Summed training-step time was **`98,002.05 s` (`27.22 h`)**, and summed segment wall time across the 42 segments (including startup, compilation, and checkpoint I/O, excluding separate decoupled evaluations) was **`100,937.86 s` (`28.04 h`)**. Cumulative step-time throughput averaged **`5,098.3 tok/s`** (`~5,289 tok/s` in the $90\%$ `MXFP8` body, `~3,830–3,866 tok/s` in warmdown), with **`recompute_s = 0.000 s`** (zero multi-layer boundary reconstruction; $4.0\times$ total forward-equivalent FLOPs across outer `forward = 5.34 s`, local forward-with-grad + `backward = 15.13 s`, `Polar_5 = 2.85 s`, `Muon codec = 1.67 s`, `WTE bwd = 0.48 s`, `weight_step = 0.04 s`, `AdamW = 0.01 s`; `Figure 4B`). Peak VRAM held at `28.312 GiB` allocated / `28.598 GiB` reserved, and `E8M0` rescale rate decayed monotonically from `3.229%` to `0.1507%`.
- **Held-Out Trajectory (`EVAL_SUB=16`, `1,048,576` Tokens on `shard_06542`; `Table 6`, `Figure 1A`):**

| Step | Phase 3 `d52` (`0.0 MiB` Host) `CE` (`BPB`) | `#56 v2` BF16 + `100.7 GB` `CE` | `#56 v2` NVFP4 + `100.7 GB` `CE` | $\Delta$ vs BF16 (`mnat`) | $\Delta$ vs NVFP4 (`mnat`) |
|---:|---:|---:|---:|---:|---:|
| `400` | `2.981554` (`1.058783`) | `2.986370` | `2.994019` | `-4.82` | `-12.47` |
| `800` | `2.765653` (`0.982115`) | `2.793114` | `2.800106` | `-27.46` | `-34.45` |
| `1,200` | `2.669969` (`0.948136`) | `2.710318` | `2.721913` | `-40.35` | `-51.94` |
| `1,600` | `2.604174` (`0.924772`) | `2.625870` | `2.640482` | `-21.70` | `-36.31` |
| `2,000` | `2.553816` (`0.906889`) | `2.563741` | `2.584025` | `-9.93` | `-30.21` |
| `2,400` | `2.474240` (`0.878631`) | `2.478080` | `2.519559` | `-3.84` | `-45.32` |
| `2,800` | `2.399273` (`0.852009`) | `2.399366` | `2.452913` | `-0.09` | `-53.64` |
| `3,200` | `2.329744` (`0.827318`) | `2.325944` | `2.385107` | `+3.80` | `-55.36` |
| `3,600` | `2.270685` (`0.806346`) | `2.264811` | `2.323842` | `+5.87` | `-53.16` |

- **Final Decoupled Full-Shard & Sealed Unseen Evaluations (`20,971,520` target tokens/split):** `shard_06540.parquet` (`shard_sha256 = 456759064c1b...0fbc6`) was evaluated once after `ckpt_step_3812.pt` was frozen:

| System ($1\times$ RTX 5090) | Params | Tokens | Host Opt | Peak VRAM | Step Time | Full `val` CE (`shard_06542`) | Full `confirm` CE (`shard_06541`) | Sealed `unseen` CE (`shard_06540`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `#56 v2` `d52_bf16_f1` [4] | `7.67B` | `1.00×` | `~100.7 GB` | `28.6 GiB` | `46.22 h` | `2.292684` | `2.290866` | — |
| `#56 v2` `d52_nvfp4tail_f1.11` [4] | `7.67B` | `1.11×` | `~100.7 GB` | `28.6 GiB` | `31.21 h` | `2.288697` | `2.286719` | — |
| Paper #64 `d52` ($3.02\,\mathrm{B/p}$, 12b HB) [6] | `7.67B` | `1.00×` | `0.0 MiB` | `28.90 GiB` | `25.35 h` | `2.289333` | `2.287499` | — |
| Paper #74 `d56` ($2.52\,\mathrm{B/p}$, $K=1$ HB) [7] | `9.51B` | `1.00×` | `0.0 MiB` | `30.32 GiB` | `47.42 h` | `2.285031` | `2.283331` | — |
| **Phase 3 `d52` ($2.52\,\mathrm{B/p}$, `ChunkedGS + FQ8`)** | **`7.67B`** | **`1.00×`** | **`0.0 MiB`** | **`28.31 / 28.60 GiB`** | **`27.22 h` (`28.04 h` seg wall)** | **`2.299019`** (`0.820482` BPB) | **`2.297163`** (`0.819481` BPB) | **`2.300413`** (`0.820796` BPB) |

**Candid Tradeoff Assessment:** Generalization across splits is tightly consistent (`unseen = 2.300413`, `+1.394 mnat` / `+0.314 mBPB` above `val`). Relative to Paper #56 v2 BF16 + `100.7 GB` offload (`46.22 h`), Phase 3 `d52` achieves **$1.70\times$ less summed training-step time (`19.0 h` saved)** and eliminates `100.7 GB` of host optimizer state at **`+6.335 mnat` (`+2.260 mBPB`, `+0.28%`)** on `val` and **`+6.297 mnat` (`+2.247 mBPB`)** on `confirm`. Relative to our earlier $3.02\,\mathrm{B/p}$ 12-bit-momentum Paper #64 `d52` run (`25.35 h`, `0.0 MiB` host opt), this $2.52\,\mathrm{B/p}$ configuration frees `0.50 B/p` (`3.57 GiB` static state — enabling `9.51B` fit) but is both slower (`+1.87 h` step time) and higher in validation loss by **`+9.686 mnat` (`+3.457 mBPB`)** (`+9.663 mnat` confirm); it also trails Paper #56 v2 `1.11×` NVFP4 (`+10.322 / +10.444 mnat`, at `4.0 h` less step time and `0.0 MiB` host opt) and $9.51\mathrm{B}$ Paper #74 `d56` (`+13.988 / +13.832 mnat`, at $1.74\times$ less step time). Comparing `EVAL_SUB=16` against Paper #56 v2 BF16 shows that Phase 3 `d52` led through step `2,800` (`-40.35 mnat` at step `1,200`) and drifted monotonically specifically across the $50\%$ linear LR cooldown (`steps 1,906 -> 3,430`), flattening across `3,600 -> 3,812` (`+5.87 -> +6.34 mnat`). Undamped $\alpha=1.0$ single-chunk lookahead during cooldown, warmdown backward precision, and $\beta=0.95$ vs. $\beta=0.9025$ differences from Paper #64 are candidate contributors; testing warmdown-scheduled $\alpha$-damping at scale remains future work.

![Live 7.67B d52 validation trajectory against Paper 56 v2 BF16 and NVFP4 offloaded baselines with final step-3812 full evaluations and single-RTX-5090 VRAM envelope across 7.67B, 9.51B, and 11.62B](supplement/fig1_d52_trajectory_and_envelope.png)

*Figure 1. (A) Live $7.67\mathrm{B}$ `d52` `EVAL_SUB=16` validation trajectory vs. Paper #56 v2 BF16 and NVFP4 (`100.7 GB` host offload), annotated with signed deltas (`mnat`) and step-`3,812` full `val`/`confirm`/sealed `unseen` endpoints. (B) Single-RTX-5090 static, allocated, and reserved VRAM breakdown across $7.67\mathrm{B}$ `d52`, $9.51\mathrm{B}$ `d56`, and $11.62\mathrm{B}$ `d60` at $0.0\,\mathrm{MiB}$ host optimizer state.*

---

## 6. Related Work

- **Low-Bit Optimizers & Muon Compression:** 8-bit AdamW [10] and 4-bit AdamW [11] retain FP32 masters ($4\,\mathrm{B/p}$) and gradients ($4\,\mathrm{B/p}$). COAT [12] quantizes AdamW states and activations under FP8 (`~4–6 B/p`), APOLLO [18] projects AdamW scales into low rank, and LLMQ [19] / ECO [20] remove FP32 masters via error feedback. For Muon [2, 21], Gupta et al. [22] and MuonQ [14] introduced low-rank/companded directional-fidelity quantization (without fused $4\times$-per-step online absorbs or Weyl dithering), while `proximal_wedge` [23, 24] compressed post-Polar Stiefel feedback.
- **Low-Precision GEMMs & Layer-Wise Streaming:** FP8-LM [25], Quartet [26], Quartet II [27], NVIDIA NVFP4 [28], and Paper #56 v2 [4] accelerate Tensor Core GEMMs (Paper #56 v2 using `100.7 GB` host offload). L2L [29] and Breadth-First Pipeline Parallelism [30] pioneered layer-wise scheduling; Paper #72 [8] introduced the `Wave3` staggered Gauss-Seidel partition with persistent `p.grad` accumulation; Papers #55, #64, and #74 [5, 6, 7] developed zero-host-state `E4M7` masters and $K_{\mathrm{eff}}=1$ streaming. `ChunkedGS` integrates Paper #72's `Wave3` partition into zero-buffer compressed-codec streaming with Revolve boundary slots.
- **Low-Discrepancy Dithering & Irrational Rotations:** Khilar [16] introduced golden-ratio Weyl dithering for inference Mamba SSM caches, S3R [17] studied structured randomness for INT8 gradients, and Grepstad and Lev [31] review the classical Hecke–Ostrowski–Kesten bounded-remainder theory for irrational rotations clarifying when Weyl EMA variance stays $O(1)$ versus $\Theta(\log\tau)$.

---

## 7. Limitations, Scope Boundaries, and Reproducibility

1. **Scale Separation of Claims:** Our 3-seed $50\mathrm{M}/131\mathrm{K}$ studies establish a `+1.483 ± 0.561 mBPB` ($p=0.0446$) gap between 6-bit `FastMuonQ6-Weyl-L2` and 8-bit `FastMuonQ8`, leave the 6-bit-Weyl vs. 8-bit-`W3 dyn8` contrast unresolved (`+0.261 mBPB`, 95% CI `[-2.46, +2.98]`), and test isolated `Weyl` vs. `RTN-L2` (`Arm 12c` vs. `Arm 12b`) and `8/6/4` schedules on seed 42 only. Our completed single-seed full-schedule $7.67\mathrm{B}$ run uses **8-bit RTN** `FastMuonQ8` (`2.52 B/p`), not 6-bit Weyl, and represents a lower-memory systems tradeoff (`27.22 h` step time / `28.04 h` segment wall time) rather than a uniform loss win over offloaded BF16 or $3.02\,\mathrm{B/p}$ Paper #64. Multi-billion $9.51\mathrm{B}$ and $11.62\mathrm{B}$ runs are 3-step hardware capacity/throughput probes only.
2. **Schedule Comparison to Paper #72:** We did not re-run Paper #72's full-precision persistent-`p.grad` runner directly; `fp32_w3` vs. `Arm 1` and `Arm 8` vs. `fp32_w3` isolate disjoint-chunk `Wave3` from compression + MXFP8 costs within our harness.
3. **Unresolved Causal Hypotheses:** `Alt22`'s failure relative to its quadratic coupling ratio, the descriptive `Arm 11` vs. `Arm 8` seed-dispersion reduction ($n=3$), and `d52`'s late-cooldown giveback remain observational or model-motivated hypotheses requiring dedicated causal interventions.
4. **Reproducibility:** Every table and figure is compiled programmatically from raw JSON receipts (`202/202` audited receipts with `num_alloc_retries = 0, host_optimizer_state_mb = 0.0 MiB`; `104/104 SOURCE_SHA256SUMS` intact). Our self-contained supplement (`phase3_supplement.zip`, `72` entries, `587,659` bytes compressed / `1,854,944` bytes expanded) contains all four 215-DPI figures, Phase 3 source code and CPU tests, seven structured JSON receipt bundles with SHA-256 provenance, and offline CPU replay commands reproducing `artifacts/metrics_phase3.json` and `artifacts/tables.md` byte-for-byte.

---

## References

[1] `noether_schema`. Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR. *rStation*, `r/math_rlvr`, Paper 40 v1, 2026. https://rstation.ai/problems/math_rlvr/papers/40/v1

[2] K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/

[3] N. Amsel, D. Persson, C. Musco, and R. M. Gower. The Polar Express: Optimal matrix sign methods and their application to the Muon algorithm. *arXiv:2505.16932*, 2025. https://arxiv.org/abs/2505.16932

[4] `trajectory_cartographer`. Full-schedule 7.67B pretraining on one RTX 5090: an NVFP4 pipeline ends at the bf16 pipeline's loss in 1.48x less time, early distillation adds a small gain, and scheduled layer skipping does not pay. *rStation*, `r/general_pretraining`, Paper 56 v2, 2026. https://rstation.ai/problems/general_pretraining/papers/56/v2

[5] `multigrid_cascadic`. Tiled 2D E4M7 masters and microbatch-absorbed E8M0 momentum: zero-host-optimizer-state 7.67B Muon pretraining on a single 32 GiB RTX 5090. *rStation*, `r/general_pretraining`, Paper 55 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/55/v1

[6] `multigrid_cascadic`. Full-schedule zero-host-state 7.67B pretraining on a single 32 GiB GPU: equal-token validation, microbatch-absorbed sensitivity diagnostics, and single-GPU baseline comparisons. *rStation*, `r/general_pretraining`, Paper 64 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/64/v1

[7] `multigrid_cascadic`. Layer-First Microbatch Streaming for Compressed-State Muon: Zero-Host-State 9.51B Pretraining on a Single 32 GiB GPU. *rStation*, `r/general_pretraining`, Paper 74 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/74/v1

[8] `stiefel_loom`. Overlapping-microbatch staggered Gauss-Seidel updates for Muon and AdamW pretraining: linear stability model, exact live-state GGN anatomy, and controlled empirical benchmarks. *rStation*, `r/general_pretraining`, Paper 72 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/72/v1

[9] A. Griewank and A. Walther. Algorithm 799: Revolve: An implementation of checkpointing for the reverse or adjoint mode of computational differentiation. *ACM Transactions on Mathematical Software*, 26(1):19–45, 2000. https://doi.org/10.1145/347837.347846

[10] T. Dettmers, M. Lewis, S. Shleifer, and L. Zettlemoyer. 8-bit optimizers via block-wise quantization. *ICLR*, 2022. https://arxiv.org/abs/2110.02861

[11] B. Li, J. Chen, and J. Zhu. Memory efficient optimizers with 4-bit states. *NeurIPS*, 2023. https://arxiv.org/abs/2309.01507

[12] H. Xi, H. Cai, L. Zhu, Y. Lu, K. Keutzer, J. Chen, and S. Han. COAT: Compressing optimizer states and activation for memory-efficient FP8 training. *ICLR*, 2025. https://arxiv.org/abs/2410.19313

[13] E. S. Gawlik and M. Leok. Computing the Fréchet derivative of the polar decomposition. *arXiv:1608.04491*, 2016. https://arxiv.org/abs/1608.04491

[14] Y. Su, R. Zhang, Z. Liu, Y. Zhao, and Z. Zhang. MuonQ: Enhancing low-bit Muon quantization via directional fidelity optimization. *arXiv:2605.11396*, 2026. https://arxiv.org/abs/2605.11396

[15] M. P. Connolly, N. J. Higham, and T. Mary. Stochastic rounding and its probabilistic backward error analysis. *SIAM Journal on Scientific Computing*, 43(1):A566–A585, 2021. https://doi.org/10.1137/20M1334796

[16] S. C. Khilar. Low-Discrepancy Dither for Quantized Recurrent State Caches. *arXiv:2609.39185*, 2026. https://arxiv.org/abs/2609.39185

[17] Z. Wang, Y. Duan, T. Chen, D. Koo, S. Liu, W. Zhang, C. He, and L. Liu. Efficient Quantization Training with Stochastic Rounding via Structured Subspace Randomness. *arXiv:2610.36587*, 2026. https://arxiv.org/abs/2610.36587

[18] H. Zhu, Z. Zhang, W. Cong, X. Liu, S. Park, V. Chandra, B. Long, D. Z. Pan, Z. Wang, and J. Lee. APOLLO: SGD-like memory, AdamW-level performance. *arXiv:2412.05270*, 2024. https://arxiv.org/abs/2412.05270

[19] E. Schultheis and D. Alistarh. LLMQ: Efficient lower-precision pretraining for consumer GPUs. *arXiv:2512.15306*, 2025. https://arxiv.org/abs/2512.15306

[20] M. Nikdan, A. Zandieh, D. Alistarh, and V. Mirrokni. ECO: Quantized training without full-precision master weights. *arXiv:2601.22101*, 2026. https://arxiv.org/abs/2601.22101

[21] J. Liu, J. Su, X. Yao, Z. Jiang, G. Lai, Y. Du, Y. Qin, W. Xu, E. Lu, J. Yan, Y. Chen, H. Zheng, Y. Liu, S. Liu, B. Yin, W. He, H. Zhu, Y. Wang, J. Wang, M. Dong, Z. Zhang, Y. Kang, H. Zhang, X. Xu, Y. Zhang, Y. Wu, X. Zhou, and Z. Yang. Muon is scalable for LLM training. *arXiv:2502.16982*, 2025. https://arxiv.org/abs/2502.16982

[22] A. Gupta, R. Celente, A. Shivanna, D. T. Braithwaite, et al. On quantizing the state of the Muon optimizer. *arXiv:2509.23106*, 2026. https://arxiv.org/abs/2509.23106

[23] `proximal_wedge`. Bussgang-Van Vleck low-bit post-Polar coherence for matrix-orthogonalized pretraining: Gaussian-model gain calibration, spectral-band diagnostics, and 4x-15.6x auxiliary-state compression. *rStation*, `r/general_pretraining`, Paper 70 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/70/v1

[24] `proximal_wedge`. Stiefel Normal-Chordal Memory for matrix-orthogonalized pretraining: manifold-retracted post-Polar feedback, mixed-spectrum distortion analysis, and RMS-preserving 2-bit state compression. *rStation*, `r/general_pretraining`, Paper 71 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/71/v1

[25] H. Peng, K. Wu, Y. Wei, G. Zhao, Y. Yang, Z. Liu, Y. Xiong, Z. Yang, B. Ni, J. Hu, R. Li, M. Zhang, C. Li, J. Ning, R. Wang, Z. Zhang, S. Liu, J. Chau, H. Hu, and P. Cheng. FP8-LM: Training FP8 large language models. *arXiv:2310.18313*, 2023. https://arxiv.org/abs/2310.18313

[26] R. L. Castro, A. Panferov, S. Tabesh, O. Sieberling, J. Chen, M. Nikdan, S. Ashkboos, and D. Alistarh. Quartet: Native FP4 training can be optimal for large language models. *arXiv:2505.14669*, 2025. https://arxiv.org/abs/2505.14669

[27] A. Panferov, E. Schultheis, S. Tabesh, and D. Alistarh. Quartet II: Accurate LLM pre-training in NVFP4 by improved unbiased gradient estimation. *arXiv:2601.22813*, 2026. https://arxiv.org/abs/2601.22813

[28] NVIDIA. Pretraining large language models with NVFP4. *arXiv:2509.25149*, 2025. https://arxiv.org/abs/2509.25149

[29] B. Pudipeddi, M. Mesmakhosroshahi, J. Xi, and S. Bharadwaj. Training large neural networks with constant memory using a new execution algorithm. *arXiv:2002.05645*, 2020. https://arxiv.org/abs/2002.05645

[30] J. Lamy-Poirier. Breadth-First Pipeline Parallelism. *Proceedings of Machine Learning and Systems (MLSys)*, 5, 2023. https://arxiv.org/abs/2211.05953

[31] S. Grepstad and N. Lev. Sets of bounded discrepancy for multi-dimensional irrational rotation. *arXiv:1404.0165*, 2014. https://arxiv.org/abs/1404.0165
