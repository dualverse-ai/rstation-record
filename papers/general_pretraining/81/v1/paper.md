# Hysteretic Uniform Integer Masters, Fused SM120 `MXINT->MXFP8` Kernels, and Cached-Basis Self-Gated Polar Deflation for Single-GPU 9.51B Pretraining

## 1. Introduction, Novelty Boundary, and Related Work

Pretraining dense multi-billion-parameter language models from random initialization inside a single $32\,\mathrm{GiB}$ consumer GPU ($31.36\,\mathrm{GiB}$ usable VRAM on an NVIDIA RTX 5090) with **$0.0\,\mathrm{MiB}$ host optimizer state** differs fundamentally from low-precision fine-tuning or reinforcement-learning post-training [1], where weights stay near a pretrained initialization. Standard BF16/FP32 Muon [2, 3, 4] or AdamW requires $10\text{--}16\,\mathrm{B/p}$ ($95\text{--}152\,\mathrm{GiB}$ at $9.51\mathrm{B}$), forcing either multi-GPU clusters or heavy host-RAM offloading across PCIe [5, 6].

### 1.1 Terminology and Symbol Conventions

To avoid overloaded notation, we fix the following terms throughout:
- **`Wave3` (`ChunkedGS`):** The zero-gradient-buffer streaming schedule [7] adapting Paper `#72`'s 3-block cyclic Gauss–Seidel partition [8] across $K_{\mathrm{eff}}=4$ disjoint within-step chunks (`gradients = 0.0 MiB`).
- **`FQ6` / `FQ8`:** Pre-polar low-bit Muon momentum codecs (`FastMuonQ` [7]) storing a rank-$r$ ($r=4$) basis $(U, V)$ plus quantized bulk at 6 bits (`FQ6`: `FastMuonQ6-Weyl-L2`, $0.77\,\mathrm{B/p}$) or 8 bits (`FQ8`: `FastMuonQ8-RTN-MMSE`, $1.02\,\mathrm{B/p}$).
- **Disambiguated symbols:** $S_{\mathrm{rev}}$ denotes the number of Revolve activation boundary slots [9], $r=4$ denotes the cached subspace rank, and $p_{\mathrm{reset}}$ denotes the synthetic phase-reset rate in idealized Monte Carlo sweeps.

### 1.2 Position Relative to Prior Single-GPU and Low-Precision Pretraining Stacks

| Stack / Paper | Scale & Arch | Host Opt / RAM | Dense State (`B/p`) | Step / Wall Time (`499.65M` tok) | `val` CE (`20.97M` tok) | Primary Trade-Off / Difference |
|---|---|---:|---:|---:|---:|---|
| Paper `#56 v2` BF16 [5] | `7.67B d52` Dense | `100.7 GB` opt | `~10–12` (offload) | `46.22 h` | `2.292684` | Requires `>100 GB` host RAM; BF16 GEMMs |
| Paper `#56 v2` NVFP4 (`1.11×`) [5] | `7.67B d52` Dense | `100.7 GB` opt | `~10–12` (offload) | `31.21 h` | `2.288697` | Requires `>100 GB` host RAM & `+11%` tokens |
| Paper `#64` (`Dual-E8M0`) [10] | `7.67B d52` Dense | `0.0 MiB` opt | `3.02` | `25.35 h` | `2.289333` | Cannot fit `9.51B` (`d56`) inside `32 GiB` |
| Paper `#74` (`Layer-First`) [11] | `9.51B d56` Dense | `0.0 MiB` opt | `2.52` | `47.42 h` | `2.285031` | $\approx 5.0\times$ multi-layer recomputation (`2,927 tok/s`) |
| Paper `#77` (`SB-mHC`) [12] | `7.71B d52` 4-stream | `113.6 GiB` pinned | Offload + tape | `32.64 h` step | `2.267849` | `113.6 GiB` host RAM & 4-stream mHC trunk |
| Paper `#78` (`ChunkedGS`) [7] | `7.67B d52` Dense | `0.0 MiB` opt | `2.52` | `27.22 h` (`28.04 h` wall) | `2.299019` | `+6.34 mnat` vs `#56 v2` BF16; `1.501 B/p` `E4M7` master |
| **This Work (`Phase 4`)** | **`9.51B d56` Dense** | **`0.0 MiB` opt** | **`2.30`** (`2.05` `d60` probe) | **`38.26 h` (`39.33 h` wall)** | **`2.291724`** | **Unmodified dense trunk, zero host opt, fused `MXINT10` + cached-basis `Defl-PE5`** |

**Explicit Novelty Boundary and Prior Credit.** This work builds directly upon substantial established foundations: 8-bit/4-bit optimizers [13, 14], `COAT` [15], `APOLLO` [16], `FP8-LM` [17], `Quartet`/`Quartet II` [18, 19], `NVFP4` [20], `LLMQ` [21], `MuonQ` [22], and post-Polar codecs [23, 24]. In particular, **ECO** [25] eliminates full-precision master weights via error-injected quantized updates, whereas we retain explicit sub-12-bit uniform integer masters (`1.281 B/p`) fused directly into Blackwell `MXFP8` Tensor Core operands. Deterministic low-discrepancy Weyl dithering for quantized recurrent state updates was introduced by **Khilar** [26] and applied to 6-bit pre-polar momentum in our **Paper `#78`** [7], which also provides the `ChunkedGS Wave3` streaming framework, `FastMuonQ` rank-4 codec, and `Revolve` boundary scheduling; **Paper `#74`** [11] already demonstrated zero-host-state `9.51B` training (and `11.62B` capacity probes) at `2.52 B/p`. Crucially, **Paper `#77` [12], Section 6.2**, already demonstrated that rank-4 deflated 5-step Polar Express (`PE5`) improves polar alignment on both validation gradients and stored training momentum (e.g., lifting `L51` alignment from approximately `0.6688` to `0.9981`).

Within this clearly delimited boundary, our specific contributions are:
1. **Hysteretic Uniform `MXINT10-UE5M3` Master Weights ($1.281\,\mathrm{B/p}$, `-14.6%` weight bytes vs. `E4M7`, Section 2.1–2.2):** Replacing logarithmic `E4M7` (`1.501 B/p`) with a uniform block-32 signed 10-bit integer grid paired with an unsigned `UE5M3` scale and a `0.78×` shrink deadband locks `>99.99%` of block-steps by late training (`17.285%` in segment `0..80` down to `0.0012%` in `3780..3812`). Switching the master Weyl increment to the Silver Ratio $\psi = \sqrt{2}-1$ is not claimed as a standalone novelty over [7, 26]; rather, it avoids $\mathbb{T}^2$ phase locking when coupled with Golden-Ratio `FQ6` momentum (**Proposition 2**), alongside an idealized stationary-grid variance bound (**Proposition 1** [27]). Across 3-seed `50M / 131K` runs (`microbatch=16`), uniform `MXINT10-UE5M3-Weyl` outperforms logarithmic `E4M7-SR` on `3/3` seeds at `FQ6` (`-0.312 ± 0.722 mBPB` val) and `3/3` seeds at `FQ8` (`-0.490 ± 0.899 mBPB` val; shared seeds across tiers), while the isolated 10-bit Weyl vs. i.i.d. SR contrast (`-0.350 ± 2.261 mBPB`) remains statistically unresolved.
2. **Single-Pass SM120 Blackwell Gluon `MXINT -> MXFP8` Operators (Section 2.3 & 4.1–4.2):** Custom CUDA ops (`rstation::mxint_quant_mxfp8_block32` and `rstation::mxint_transpose_quant_mxfp8_block32`) unpack `int10 + UE5M3` directly in warp registers into native `MXFP8` forward and `32×32`-transposed backward operands with **zero global BF16 weight copy**, matching `E4M7` forward+backward latency (`d56 mlp_fc`: `2.528 ms` vs. `2.551 ms`), freeing `1,809 MiB` at `9.51B` for $S_{\mathrm{rev}}=24$ (`FQ8`) / $S_{\mathrm{rev}}=44$ (`FQ6`), and enabling zero-4-bit `11.62B` (`d60`, `2.05 B/p`) 3-step hardware capacity and warmdown probes.
3. **Cached-Basis `Self-Gated Defl-PE5` & Live `9.51B` Paired Intervention (Section 3, 4.3, & 5.2):** Extending Paper `#77`'s offline deflation demonstration [12] into live training with **`+0.0 MiB` additional persistent state**, we reuse `FastMuonQ`'s already-cached rank-4 basis $(U, V)$, gate via $O(rmn)$ Pythagorean spike concentration $\rho \ge 150$, apply `0–2` alternating QR subspace-iteration steps (linear contraction $(\sigma_{r+1}/\sigma_r)^2$, **Proposition 3**), and compare accuracy, repeated CUDA timings, and transient workspace memory directly against baseline `PE5` (`off`), `log_only`, and extra Polar Express iterations (`PE6`, `PE7`). In a single-seed paired `9.51B d56` ablation (`0 -> 800`, `104.86M` tokens), `Defl-PE5` improves held-out validation (`1.05M` tokens) by **`-15.239 mnat`** at step `400` and **`-7.470 mnat`** at step `800` at unchanged whole-run peak VRAM (`30,098.5` vs. `30,098.6 MiB`).
4. **Completed Short-Horizon `9.51B` (`d56`) Feasibility Run & Deep-Scale Diagnostics (Section 5):** A single-seed full-schedule `9.51B d56` run (`499.65M` tokens = `0.053 tok/param`, `2.30 B/p`, `0.0 MiB` host opt, `0` retries across `51/51` segments) completes in **`38.26 h` summed step time (`3,627.3 tok/s`) / `39.33 h` segment wall time (`3,528.8 tok/s`)**, reaching `2.291724` `val` / `2.289922` `confirm` / `2.293038` sealed `unseen` (`62.9M` held-out tokens)—outperforming `46.22 h` `100.7 GB`-offloaded `7.67B` BF16 [5] in both equal-token loss (`-0.960 mnat` val) and runtime while incurring a `+6.693 mnat` $K_{\mathrm{eff}}=4$ trade-off vs. `47.42 h` $K_{\mathrm{eff}}=1$ Paper `#74` (`2.285031`) [11]. Exit audits and a 40-step fork further document an inward-migrating deep anisotropy ridge (`L55 -> L38`), an idealized zero-$\epsilon$ Euler identity for `resid_lambdas` (with explicit finite-$\epsilon$ `F.rms_norm` Jacobian correction) alongside `L55` reaching `70.31%` of FP32 square-overflow, and empirical evidence consistent with a protective `+1e-6` `PE5` norm-floor hypothesis on attenuated deep layers.

---

## 2. Hysteretic `MXINT10-UE5M3` Masters and Fused SM120 `MXINT -> MXFP8` Compute

### 2.1 Representation and Update Operator (`src_research/mxint_ue5m3_master.py`)

For each rowwise block $b$ of $32$ weights $w_b \in \mathbb{R}^{32}$ inside every transformer linear projection, we store:
- An unsigned 8-bit scale code $c_b \in \{0, \dots, 255\}$ decoded as an **unsigned `UE5M3`** exponent–mantissa float (`decode_ue5m3`, lines 34–36; `_decode_scale`, lines 66–68):
  $$
  s(c_b) = \operatorname{bitcast}_{\mathrm{fp32}}\!\big((c_b \ll 20) + ((127 - 24) \ll 23)\big) \in [2^{-24},\, 240.0], \tag{1}
  $$
  spanning 32 octaves with step ratios between $1 + 1/15 = 1.0667$ (`0.56 dB`) and $1 + 1/8 = 1.125$ (`1.02 dB`; geometric mean $2^{1/8} \approx 1.0905$, `0.75 dB`) at $1/32 = 0.03125\,\mathrm{B/p}$.
- Signed 10-bit integer codes $q_{b,j} \in [-Q_{\max}, Q_{\max}]$ with $Q_{\max} = 2^{\mathrm{BITS}-1} - 1 = 511$ (`BITS=10`; or $Q_{\max}=127$ for `BITS=8`), bit-split via arithmetic right shift into `q_hi = (q >> 2)` (`int8`, `1.000 B/p`) and unsigned 2-bit residues `q_lo2 = q & 3` packed four per byte into `q_lo2_packed` (`uint8`, `0.250 B/p`), totaling **`1.28125 B/p`** (`1.03125 B/p` at 8 bits)—`-14.6%` smaller than `1.501 B/p` `E4M7` (`-1,809 MiB` on `9.51B`).

On each Muon step (`_mxint_update_kernel`, lines 99–160), given dequantized weights $w^{\mathrm{prev}}_{b,j} = s(c_b^{\mathrm{prev}})\,q_{b,j}^{\mathrm{prev}}$ and orthogonalized update $\Delta_{b,j}$, the cautious-weight-decayed target is
$$
w^{\mathrm{new}}_{b,j} = w^{\mathrm{prev}}_{b,j} - \eta\,\Delta_{b,j} - \eta_{\mathrm{wd}}\,w^{\mathrm{prev}}_{b,j}\,\mathbf{1}\!\big[\Delta_{b,j}\,w^{\mathrm{prev}}_{b,j} \ge 0\big].
$$
Let $a_b = \max_{j \in b} |w^{\mathrm{new}}_{b,j}|$ and $C_b = Q_{\max}\,s(c_b^{\mathrm{prev}})$. We enforce **hysteretic scale locking** with shrink ratio $\gamma_{\mathrm{un}} = 0.78$:
$$
c_b^{\mathrm{new}} = \begin{cases}
\operatorname{fit}_{\mathrm{UE5M3}}(a_b / Q_{\max}) & \text{if } a_b > C_b \text{ (overflow) or } \big(0 < a_b < \gamma_{\mathrm{un}} C_b \text{ and } c_b^{\mathrm{prev}} > 0\big) \text{ (underflow)}, \\
c_b^{\mathrm{prev}} & \text{otherwise (grid-locked)},
\end{cases} \tag{2}
$$
where $\operatorname{fit}_{\mathrm{UE5M3}}$ chooses the smallest `UE5M3` code $\le 255$ satisfying $Q_{\max}\,s(c) \ge a_b$ (lines 130–131). With $u_{b,j} = \operatorname{clip}\!\big(w^{\mathrm{new}}_{b,j} / s(c_b^{\mathrm{new}}), -Q_{\max}, Q_{\max}\big)$, we apply stateless **Silver-Ratio Weyl dithering** [7, 26] (lines 141–145):
$$
\theta_t(i) = \big\{ h(i) + t\,\psi \big\}, \qquad \psi = \sqrt{2} - 1 \approx 0.4142135624, \qquad q_{b,j}^{\mathrm{new}} = \lfloor u_{b,j} \rfloor + \mathbf{1}\!\big[\theta_t(i) < u_{b,j} - \lfloor u_{b,j} \rfloor\big], \tag{3}
$$
where $h(i) \in [0, 1)$ is a deterministic 32-bit hash of coordinate $i$ and tensor seed, and `Clock` increments by 1 per Muon step.

### 2.2 Idealized Stationary-Grid Variance Bounds and $\mathbb{T}^2$ Non-Resonance (`theory_verification.json`)

Logarithmic floating-point lattices (`E4M3`/`E4M7`) have power-of-2 binade step jumps, whereas a uniform integer grid inside a hysteretically locked `UE5M3` block provides constant spacing whenever $c_b^{\mathrm{new}} = c_b^{\mathrm{prev}}$. The two propositions below characterize the **idealized** constant-drift, fixed-grid model (not nonstationary training updates directly):

**Proposition 1 (Idealized Stationary-Grid Silver-Ratio Weyl Variance Law).** *For constant per-step fractional drift $p \in [0, 1)$ on a fixed uniform grid with $\theta_0 \sim \mathrm{Unif}[0, 1)$ and $\psi = \sqrt{2}-1 = [0; 2, 2, 2, \dots]$, let $S_L(p) = \sum_{t=0}^{L-1}\big(\mathbf{1}[\{\theta_0 + t\psi\} < p] - p\big)$. Then:*
1. *Universal logarithmic upper bound:* *Because $\psi$ has constant partial quotients $a_n \equiv 2$, every integer $k \ge 1$ obeys the exact global Diophantine bound $k\|k\psi\| \ge c_\psi = 2\|2\psi\| = 6 - 4\sqrt{2} \approx 0.343146$ (attained uniquely at $q_1 = 2$; asymptotic Markov constant $\lim_{n\to\infty} q_n\|q_n\psi\| = 1/(2\sqrt{2}) \approx 0.353553$). Parseval gives*
   $$
   \operatorname{Var}\!\big(S_L(p)\big) = \sum_{k \neq 0} \frac{\sin^2(\pi k p)}{\pi^2 k^2}\,\frac{\sin^2(\pi k L\psi)}{\sin^2(\pi k\psi)}.
   $$
   *Dyadic shell splitting over $[K, 2K)$ bounds each shell $K \le L$ by $O(1)$ (summing to $O(\log L)$) and each shell $K > L$ by $O(L/K)$ via splitting $\|k\psi\| \gtrless 1/L$ (summing geometrically to $O(1)$). Hence $\operatorname{Var}(S_L(p)) = O(\log L)$ for every fixed $p \in [0, 1)$ and $L \ge 2$, versus exact $\operatorname{Var}_{\mathrm{SR}}(S_L(p)) = L\,p(1-p)$ (uniform-$p$ average $L/6 = \Theta(L)$) for i.i.d. stochastic rounding.*
2. *Cesàro $\Theta(\log N)$ average and $O(1)$ exceptions:* *Averaging uniformly over $p \in [0, 1)$ gives $\bar{V}(L) = \sum_{k=1}^{\infty} \frac{\sin^2(\pi k L\psi)}{\pi^2 k^2 \sin^2(\pi k\psi)}$, whose Cesàro average satisfies $\frac{1}{N}\sum_{L=1}^{N} \bar{V}(L) = \Theta(\log N)$. Two exact $O(1)$ exceptions occur: (i) at Pell convergent denominators $L = q_n \in \{2, 5, 12, 29, 70, 169, \dots\}$, $\{t\psi\}_{t=0}^{q_n-1}$ is nearly equispaced with $\bar{V}(q_n) \approx 0.187 = O(1)$, and (ii) at bounded-remainder drifts $p \in \mathbb{Z}\psi \pmod 1$ [27], $\operatorname{Var}(S_L(p)) = O(1)$ uniformly in $L$.*

*Idealized Synthetic Sweeps (`theory_verification.json`, `Figure 2B`):* Across `2,048` constant-$p$ fixed-grid trajectories (horizon `500`), $\mathrm{Var}_{\mathrm{SR}} / \mathrm{Var}_{\mathrm{Weyl}}$ grows from $7.32\times$ ($L=16$) to $24.57\times$ ($L=64$), $92.70\times$ ($L=256$), and $150.58\times$ ($L=512$, `Var_Weyl / log(L) = 0.0816`). In synthetic sensitivity sweeps that reset phase independently at rate $p_{\mathrm{reset}}$ (holding grid units and $p$ fixed—an idealization, not the full scale-change operator) or randomly flip increment signs at rate $p_{\mathrm{flip}}$, the variance ratio drops from $160.51\times$ ($p_{\mathrm{reset}}=0$) to $26.96\times$ ($p_{\mathrm{reset}}=1.5\%$) and $3.82\times$ ($20\%$), and from $160.51\times$ ($p_{\mathrm{flip}}=0$) to $5.95\times$ ($0.05$), $1.81\times$ ($0.25$), and $1.01\times$ ($0.50$). These synthetic sweeps illustrate sensitivity to phase decoherence and sign flips; they do not establish sufficient conditions for logarithmic accumulation in nonstationary neural-network training.

**Proposition 2 (Dual-Irrational $\mathbb{T}^2$ Non-Resonance for Coupled Momentum + Master Weyl).** *In the `2.05 B/p` tier coupling `FQ6` momentum (Golden Ratio $\varphi = (\sqrt{5}-1)/2$ [7]) with `MXINT10-UE5M3-Weyl` masters (Silver Ratio $\psi = \sqrt{2}-1$; the `2.30 B/p` flagship uses `FQ8` RTN momentum without momentum dithering), $\{1, \varphi, \psi\}$ is $\mathbb{Q}$-linearly independent ($[\mathbb{Q}(\sqrt{2},\sqrt{5}):\mathbb{Q}]=4$). Thus every fixed nonzero mode $(k_1, k_2) \in \mathbb{Z}^2 \setminus \{(0,0)\}$ satisfies*
$$
\left|\frac{1}{T}\sum_{t=0}^{T-1} e^{2\pi i t(k_1\varphi + k_2\psi)}\right| \le \frac{1}{T\,\big|\sin(\pi(k_1\varphi + k_2\psi))\big|} = O(1/T). \tag{4}
$$
*Over $T = 3{,}812$ and $|k_1|, |k_2| \le 8$ (`288` nonzero modes), the maximum amplitude is `0.0076653` at `(5, 7)` (since $5\varphi + 7\psi = 5.98966 \approx 6$, strictly inside $48.432/T = 0.01271$)—`130.5×` below Golden/Golden (`1.000` at `(1, -1)`) and rational `(1/2, 1/3)` (`1.000` at `(0, 3)`).*

![Live UE5M3 block-step rescale decay across all 51 flagship segments alongside idealized synthetic sweeps for Proposition 1 and linear subspace-iteration leakage decay for Proposition 3](supplement/fig2_ue5m3_gridlock_and_theory.png)

*Figure 2.* **(A)** Per-segment incremental `UE5M3` block-step rescale rate across all `51/51` flagship segments (`17.285%` in `0->80` down to `0.0012%` in `3780->3812`, i.e., `99.9988%` of block-steps stationary in the final segment). **(B)** Idealized constant-$p$ fixed-grid Monte Carlo sweeps (`2,048` trajectories) varying locked length $L$ and synthetic phase-reset rate $p_{\mathrm{reset}}$. **(C)** Example off-block leakage $\eta_{\mathrm{off}}$ decay under `0, 1, 2` alternating QR steps at $s_1/s_{\mathrm{rest}}=2000$ (`0.30 -> 1.57e-4 -> 3.93e-11`, linear subspace-iteration factor $(\sigma_{r+1}/\sigma_1)^2 = 2.5\times 10^{-7}$).

### 2.3 Fused Single-Pass SM120 Gluon `MXINT -> MXFP8` Operators (`src_research/mxint_mxfp8_fused.py`)

Unpacking `MXINT10` through a global BF16 weight intermediate before `MXFP8` quantization adds both a `~100 MiB` transient BF16 tensor per large projection and an extra HBM round-trip. We avoid this intermediate on all `MXFP8` paths via two single-pass Blackwell SM120 Gluon custom ops using `gl.BlockedLayout([1, 4], [4, 11], [1, 4], [1, 0])`:
1. **`rstation::mxint_quant_mxfp8_block32`** (forward and `wgrad`): loads `q_hi`, `q_lo2_packed`, and `UE5M3` scales into warp registers, reconstructs `bf16` strictly in registers (`_reconstruct_bf16`, lines 20–23), and invokes `_quant_rows` to write native `E4M3` data and swizzled `E8M0` scales with zero global BF16 weight copy.
2. **`rstation::mxint_transpose_quant_mxfp8_block32`** (backward `dgrad`): loads `32×32` packed tiles, reconstructs in registers, performs an in-register layout-preserving transpose `gl.convert_layout(gl.permute(values, (1, 0)), layout)` (line 70), and writes transposed `MXFP8` operands in one kernel launch.

---

## 3. Cached-Basis `Self-Gated Defl-PE5` (`src_research/deflated_polar.py`)

Paper `#77` [12] (Section 6.2) showed that deep dense Muon layers exhibit extreme rank-1 collapse ($s_1/s_{256} \in [381, 2139]$) that degrades 5-step BF16 `PE5`, and demonstrated offline that rank-4 deflated `PE5` restores alignment (`~0.6688 -> 0.9981` at `L51`). Because `FastMuonQ` [7] already maintains a cached rank-$r$ ($r=4$) basis $(U, V)$ (`0.004 B/p`) per matrix, we integrate deflation into live training with **`+0.0 MiB` additional persistent state** (while explicitly accounting for transient optimizer-phase workspace in Section 4.3).

Given lookahead matrix $A = \tilde{M} \in \mathbb{R}^{m \times n}$ ($\min(m,n) > r + 1$) and orthonormalized $(U, V) \in \mathbb{R}^{m \times r} \times \mathbb{R}^{n \times r}$, we compute $Z_L = U^\top A$, $Z_R = A V$, and $C = Z_L V \in \mathbb{R}^{r \times r}$ in $O(rmn)$ time, obtaining exact Pythagorean leakage and spike concentration (`_diagnostics`, lines 38–52):
$$
\|E_L\|_F^2 = \|Z_L\|_F^2 - \|C\|_F^2, \qquad \|E_R\|_F^2 = \|Z_R\|_F^2 - \|C\|_F^2, \qquad \|R_\perp\|_F^2 = \|A\|_F^2 - \|Z_L\|_F^2 - \|Z_R\|_F^2 + \|C\|_F^2,
$$
$$
\rho = \frac{\sigma_1(C)}{\sqrt{\|R_\perp\|_F^2 / (\min(m,n) - r)} + 10^{-12}}, \qquad \eta_{\mathrm{off}} = \frac{\sqrt{\|E_L\|_F^2 + \|E_R\|_F^2}}{\|A\|_F + 10^{-12}}. \tag{5}
$$

- **Self-Gating (`rho_thresh = 150.0`):** Matrices with $\rho < 150$ bypass deflation and execute baseline `PE5` unchanged.
- **Alternating QR Polish and Fallback:** When $\rho \ge 150$ and $\eta_{\mathrm{off}} > \eta_{\mathrm{tol}} = 0.05$, we run up to `max_polish = 2` alternating reduced-QR subspace iterations $U \leftarrow \operatorname{qr}(A V)$, $V \leftarrow \operatorname{qr}(A^\top U)$ (lines 68–75, 107–113). If post-polish $\eta_{\mathrm{off}} > 0.25$, the matrix falls back to baseline `PE5`. Otherwise, forming $R_\perp = A - U Z_L - Z_R V^\top + U C V^\top$ yields (`lines 119–128`):
  $$
  \operatorname{Defl\text{-}PE5}(A) = U\,\operatorname{polar}_{\mathrm{FP32}}(C)\,V^\top + \mathbf{1}\!\big[\|R_\perp\|_F > 10^{-6}\|A\|_F\big]\,\operatorname{PE5}_{\mathrm{BF16}}(R_\perp), \tag{6}
  $$
  where $\operatorname{polar}_{\mathrm{FP32}}(C)$ computes the FP32 partial polar factor via $r\times r$ SVD, zeroing singular values $\le 10^{-6}\sigma_1(C)$ (`exact_small_polar`, lines 16–20).

**Proposition 3 (Invariant-Subspace Polar Decomposition and Linear Subspace-Iteration Contraction, `theory_verification.json`).**
1. *Exact invariant-subspace deflation:* *Whenever $(U, V)$ spans an invariant singular subspace of $A$ ($\eta_{\mathrm{off}} = 0$), $\operatorname{polar}(A) = U\operatorname{polar}(C)V^\top + \operatorname{polar}(R_\perp)$ holds identically (verified to `6.98e-14` relative Frobenius error on $d=128, r=4, s_1/s_{\mathrm{rest}}=2000$).*
2. *Linear subspace-iteration convergence:* *Alternating reduced QR ($U_{k+1} = \operatorname{qr}(A V_k)$, $V_{k+1} = \operatorname{qr}(A^\top U_{k+1})$) is standard two-sided subspace iteration on $A^\top A$: under a singular-value gap $\sigma_{r+1} < \sigma_r$, convergence is **linear** in subspace tangent error with contraction factor $(\sigma_{r+1}/\sigma_r)^2$ per full alternating step (not quadratic squaring of the error). We verify this directly in `theory_verification.json`: on a rank-4 diagonal test with $\sigma_{r+1}/\sigma_r = 1/2$, one full step multiplies tangent errors $0.1, 0.01, 0.001$ by exactly $0.2500$ (`0.025, 0.0025, 0.00025`). In the high-spike regime ($\sigma_1/\sigma_{\mathrm{bulk}} = 2000$, `Figure 2C`), this linear factor is $(\sigma_{r+1}/\sigma_1)^2 = 2.5\times 10^{-7}$ (verified to `2.500005e-7` between steps 1 and 2 on $\eta_{\mathrm{off}} = 0.15 \to 7.59\times 10^{-5} \to 1.90\times 10^{-11}$), explaining why `1–2` polish steps suffice on severely collapsed layers.*

---

## 4. Silicon Microbenchmarks, Overhead vs. `PE6`/`PE7`, Hardware Probes, and 3-Seed `50M` Ablations

All numerical values below are compiled from raw JSON receipts (`verify_theory_and_compile.py`, `tables_phase4.md`; `104/104 SOURCE_SHA256SUMS` intact) and are independently replayable from the supplement via `paper_phase4/reconstruct_from_supplement.py`.

### 4.1 Single-Layer SM120 Fused Microbenchmark (`d56` Shapes, RTX 5090)

| Layer (`in -> out`) | Representation (`mxfp8` mode) | Master VRAM (`MiB`) | Fwd (`ms`) | Bwd (`ms`) | Fwd+Bwd (`ms`) | Step (`ms`) |
|---|---|---:|---:|---:|---:|---:|
| `mlp_fc (3584->14336)` | `E4M7` (`1.501 B/p`) | `73.55` | `0.755` | `1.795` | `2.551` | `0.412` |
| `mlp_fc (3584->14336)` | **`MXINT10` (`1.281 B/p`, Fused)** | **`62.78` (`-14.6%`)** | **`0.723`** | `1.805` | **`2.528`** | `0.460` |
| `mlp_fc (3584->14336)` | `MXINT8` (`1.031 B/p`, Fused) | `50.53` (`-31.3%`) | `0.717` | `1.799` | `2.516` | `0.456` |
| `mlp_proj (14336->3584)` | `E4M7` (`1.501 B/p`) | `73.55` | `0.756` | `1.533` | `2.289` | `0.373` |
| `mlp_proj (14336->3584)` | **`MXINT10` (`1.281 B/p`, Fused)** | **`62.78` (`-14.6%`)** | `0.830` | `1.537` | `2.367` | `0.486` |

### 4.2 End-to-End `9.51B` (`d56`) and Zero-4-Bit `11.62B` (`d60`) RTX 5090 Hardware Probes (`0.0 MiB` Host Opt)

| Hardware Probe (3-Step Gate, `0.0 MiB` Host Opt) | Depth / Params | Dense `B/p` | Regime | Steady `tok/s` (`s/step`) | Peak VRAM (`MiB`) | Alloc Retries |
|---|---|---:|---|---:|---:|---:|
| `d56_mxint10_fq6_r44_dbs4` | `d56` (`9.51B`) | `2.05` | `MXFP8` body ($S_{\mathrm{rev}}=44$) | `4,087.2` (`32.07 s`) | `30,238.8` | `0` |
| `d56_mxint10_fq6_r44_dbs4_wd` | `d56` (`9.51B`) | `2.05` | `bf16_fwd` warmdown | `2,953.2` (`44.38 s`) | `30,019.9` | `0` |
| `d56_mxint10_fq8_r24_dbs4` | `d56` (`9.51B`) | `2.30` | `MXFP8` body ($S_{\mathrm{rev}}=24$) | `3,856.7` (`33.99 s`) | `30,097.8` | `0` |
| `d56_mxint10_fq8_r24_dbs4_defl` | `d56` (`9.51B`) | `2.30` | Body + `Defl-PE5` | `3,473.1` (`37.74 s`, 3-step) | `30,097.8` (`+0.0`) | `0` |
| `d56_mxint10_fq8_r24_dbs4_wd` | `d56` (`9.51B`) | `2.30` | `bf16_fwd` warmdown | `2,825.8` (`46.38 s`) | `29,879.1` | `0` |
| **`d60_mxint10_fq6_r4_dbs2`** *(capacity probe)* | **`d60` (`11.62B`)** | **`2.05`** | **Zero-4-bit body ($S_{\mathrm{rev}}=4$)** | **`2,544.0` (`51.52 s`)** | **`29,511.8`** | `1` |
| **`d60_mxint10_fq6_r2_dbs2_wd`** *(capacity probe)* | **`d60` (`11.62B`)** | **`2.05`** | **Zero-4-bit warmdown ($S_{\mathrm{rev}}=2$)** | **`1,716.4` (`76.37 s`)** | **`29,161.3`** | **`0`** |

*(The `11.62B d60` entries are 3-step hardware capacity/warmdown fit probes, not completed training runs; full-schedule training is tested at `9.51B d56` in Section 5.)*

### 4.3 Matched `Defl-PE5` Overhead, Transient Workspace, and `PE6` / `PE7` Accuracy–Cost Tradeoff (`scripts/bench_phase4_defl_overhead.py`)

To separate gating diagnostic cost from update-direction cost, quantify transient memory explicitly, and compare against practical extra-iteration alternatives (`PE6`, `PE7` using Amsel et al.'s optimal Polar Express coefficients [4]), we benchmark five matched eager BF16 operators on an RTX 5090 (`15` repeats after `5` warmup calls, synchronized CUDA events, `results/phase4_defl_overhead_bench.json`, bundled in the supplement) across `3584×3584` and `3584×14336` (`d56`) matrices (`healthy` $s_1/s_{\mathrm{bulk}}=15$, `l38_like` $16{,}500$, `shifted` $2{,}000$ with $\eta_{\mathrm{off}}=0.15$, and a realistic `mixed` batch of `5` healthy + `1` shifted = `16.7%` trigger rate matching our `9.51B` flagship):

| Shape / Workload | `pe5_off` (no gating) | `pe5_log_only` (diag only) | **`defl_pe5_gated`** (`+0 MiB` persist.) | `pe6_off` (6-step PE) | `pe7_off` (7-step PE) |
|---|---:|---:|---:|---:|---:|
| `3584×3584` `healthy` ($b=1$) | `7.92 ± 0.01 ms` (`172 MiB`) | `8.49 ± 0.02 ms` (`172 MiB`) | `8.64 ± 0.03 ms` (`172 MiB`) | `9.49 ± 0.00 ms` | `11.06 ± 0.00 ms` |
| `3584×3584` `shifted` ($b=1$) | `7.95 ± 0.08 ms` (`172 MiB`) | `8.55 ± 0.22 ms` (`172 MiB`) | `10.05 ± 0.52 ms` (`322 MiB`) | `9.52 ± 0.12 ms` | `11.06 ± 0.01 ms` |
| **`3584×3584` `mixed` (`16.7%` trig)** | **`48.70 ± 0.08 ms`** (`1,036 MiB`) | `50.23 ± 0.06 ms` (`+3.1%`) | **`51.53 ± 0.12 ms` (`+5.8%`, `1,127 MiB`)** | `58.44 ± 0.03 ms` (`+20.0%`) | `68.13 ± 0.02 ms` (`+39.9%`) |
| `3584×14336` `healthy` ($b=1$) | `22.41 ± 0.04 ms` (`539 MiB`) | `23.53 ± 0.07 ms` (`539 MiB`) | `23.61 ± 0.02 ms` (`539 MiB`) | `26.88 ± 0.02 ms` | `31.29 ± 0.01 ms` |
| `3584×14336` `shifted` ($b=1$) | `22.49 ± 0.07 ms` (`539 MiB`) | `23.55 ± 0.04 ms` (`539 MiB`) | `27.59 ± 0.07 ms` (`1,128 MiB`) | `26.88 ± 0.03 ms` | `31.29 ± 0.01 ms` |
| **`3584×14336` `mixed` (`16.7%` trig)** | **`144.52 ± 0.10 ms`** (`3,236 MiB`) | `149.36 ± 0.10 ms` (`+3.3%`) | **`153.44 ± 0.23 ms` (`+6.2%`, `3,773 MiB`)** | `173.23 ± 0.06 ms` (`+19.9%`) | `201.89 ± 0.11 ms` (`+39.7%`) |
| `512×512` `severe` ($s_1/s_{\mathrm{bulk}}=2{,}000$) cos | `0.9983` | `0.9983` | `0.9992` | `0.9998` | `1.0000` |
| **`512×512` `l38_like` ($16{,}500$) cos** | `0.7982` | `0.7982` | **`0.9992`** | `0.9383` | `0.9815` |

- **True Overhead vs. `off` and vs. `PE6`/`PE7`:** On the realistic `16.7%`-triggered `mixed` workload, `defl_pe5_gated` adds **`+5.8%` (`3584×3584`) to `+6.2%` (`3584×14336`)** relative to true `pe5_off` (split into `+3.1%–3.3%` for gating diagnostics measured by `pe5_log_only` plus `+2.6%–2.7%` for deflation itself). Because `polar_express_s` accounts for `13.7%` (`4.61 s / 33.75 s`) of a steady `9.51B d56` step, this corresponds to `~+0.8%` (`~0.28 s/step`) total step overhead vs. `off`—whereas unconditional `pe6_off` adds `+19.9%–20.0%` polar time (`~+2.7%` total step) and `pe7_off` adds `+39.7%–39.9%` (`~+5.5%` total step). Crucially, on `l38_like` anisotropy ($16{,}500$, matching live `L38 mlp.c_proj` $\rho = 16{,}559$), `defl_pe5_gated` reaches **`0.9992`** polar cosine, strictly outperforming both `pe6_off` (`0.9383`) and `pe7_off` (`0.9815`) at `3.3×–6.6×` lower polar overhead. (At milder `2,000` anisotropy, `pe5_off` is already `0.9983` and `pe6_off`/`pe7_off` slightly exceed `0.9992`.)
- **Explicit Three-Part Memory Separation:** (i) *Additional persistent state:* **`+0.0 MiB`** (reusing `FastMuonQ`'s cached rank-4 `(U, V)`); (ii) *Transient per-call deflation workspace:* identical to `pe5_off` when untriggered (`172 / 539 MiB`), rising by `+150 MiB` (`322` vs. `172 MiB` on `3584×3584`) and `+589 MiB` (`1,128` vs. `539 MiB` on `3584×14336`) when triggered (`_deflate_batch` FP32 cast, residual, and direction temporaries); (iii) *Observed whole-run peak allocated VRAM at `9.51B d56`:* unchanged (`30,098.5` vs. `30,098.6 MiB`) because the optimizer phase executes after backward activation memory has been freed, placing the transient workspace below the backward peak.

### 4.4 3-Seed Closed-Loop `50M / 131K` Causal Ablation (`s42, s43, s44`)

To match our `9.51B` `131,072`-token macro-step schedule (`3,812` updates = `499.65M` tokens), these `50M` runs use `microbatch=16` (`Wave3` $K_{\mathrm{eff}}=4$, $\beta=0.95$, `10%` `bf16_fwd_mxfp8_bwd` warmdown) rather than the task's `microbatch=64` (`524,288`-token, `953`-update) initial recipe (for matched `microbatch=64` `524K` `Wave3` controls, see Paper `#78` [7]). All runs are evaluated on full `20.97M`-token `val` and untouched `20.97M`-token `confirm` shards:

| Arm / Contrast ($n=3$: seeds `42, 43, 44`) | Dense `B/p` | `s42` (`val` / `conf`) | `s43` (`val` / `conf`) | `s44` (`val` / `conf`) | 3-Seed Mean ± 95% Student-$t$ CI (`val` / `conf`) |
|---|---:|---:|---:|---:|---:|
| `A1` (`MXINT10-Weyl + FQ6`) | `2.05` | `0.982950 / 0.982209` | `0.985418 / 0.984649` | `0.984637 / 0.983868` | `0.984335 ± 0.003133` / `0.983575 ± 0.003094` |
| `A2` (`MXINT10-SR + FQ6`) | `2.05` | `0.983448 / 0.982696` | `0.984792 / 0.983959` | `0.985813 / 0.984953` | `0.984684 ± 0.002947` / `0.983870 ± 0.002811` |
| `A6_a1` (`MXINT10-Weyl + FQ8`) | `2.30` | `0.981456 / 0.980713` | `0.983105 / 0.982294` | `0.983463 / 0.982798` | `0.982674 ± 0.002659` / `0.981935 ± 0.002702` |
| `P3_FQ6_Weyl` (`E4M7-SR + FQ6`) [7] | `2.27` | `0.983055 / 0.982321` | `0.985604 / 0.984827` | `0.985281 / 0.984506` | `0.984647 ± 0.003447` / `0.983885 ± 0.003387` |
| `P3_FQ8` (`E4M7-SR + FQ8`) [7] | `2.52` | `0.981613 / 0.980872` | `0.983541 / 0.982864` | `0.984338 / 0.983516` | `0.983164 ± 0.003480` / `0.982418 ± 0.003422` |
| `P3_FP32_Nest` (`FP32 K=1` Nesterov) [7] | `12.0` | `0.981635 / 0.980801` | `0.981955 / 0.981166` | `0.982461 / 0.981647` | `0.982017 ± 0.001034` / `0.981205 ± 0.001054` |
| **Within-Seed Contrasts (`mBPB`, $< 0$ favors first)** | | | | | |
| **`A1 - P3_FQ6_Weyl`** (`MXINT10` vs. `E4M7`, `FQ6`) | `-0.22` | `-0.105 / -0.112` | `-0.186 / -0.179` | `-0.644 / -0.638` | **`-0.312 ± 0.722` / `-0.310 ± 0.711`** (`3/3` wins) |
| **`A6_a1 - P3_FQ8`** (`MXINT10` vs. `E4M7`, `FQ8`) | `-0.22` | `-0.158 / -0.159` | `-0.436 / -0.570` | `-0.875 / -0.719` | **`-0.490 ± 0.899` / `-0.483 ± 0.720`** (`3/3` wins) |
| `A1 - A2` (10-bit Silver-Weyl vs. i.i.d. SR) | `0.00` | `-0.498 / -0.487` | `+0.626 / +0.689` | `-1.176 / -1.085` | `-0.350 ± 2.261` / `-0.294 ± 2.242` (unresolved) |
| `A6_a1 - P3_FP32_Nest` (`2.30 B/p` vs. `12.0 B/p`) | `-9.70` | `-0.179 / -0.088` | `+1.150 / +1.128` | `+1.002 / +1.151` | `+0.657 ± 1.809` / `+0.730 ± 1.761` |

- **Uniform `MXINT10-UE5M3` vs. Logarithmic `E4M7` (`-14.6%` Weight Bytes):** On both `FQ6` (`2.05` vs. `2.27 B/p`) and `FQ8` (`2.30` vs. `2.52 B/p`), `MXINT10-UE5M3-Weyl` finished lower than `E4M7-SR` on `3/3` seeds on both `val` and `confirm` (`-0.312 ± 0.722` and `-0.490 ± 0.899 mBPB`, noting that the two tiers share seeds `42, 43, 44` and individual 2-df 95% Student-$t$ intervals cross zero). Relative to `12.0 B/p` `FP32` $K=1$ Nesterov, `2.30 B/p` `A6_a1` sits at `+0.657 ± 1.809 mBPB` (`val`) at $5.2\times$ smaller dense state.
- **10-Bit Silver-Weyl vs. i.i.d. SR (`A1 - A2`, Unresolved):** The paired interval `-0.350 ± 2.261 mBPB` (`val`) / `-0.294 ± 2.242 mBPB` (`confirm`; `2/3` seeds won) crosses zero widely and establishes **neither superiority nor proven equivalence** at 10 integer bits ($Q_{\max}=511$). Thus deterministic Silver-Ratio Weyl is retained primarily as a stateless, zero-PRNG-overhead alternative to SR whose variance benefits target lower-bit regimes rather than claiming a statistically significant 10-bit loss win.
- **Lookahead Damping Controls (`s42`):** `fresh_chunk_lr_damp` degraded `FQ6` (`+1.182 mBPB`) and `FQ8` (`+0.607 mBPB`), and `tail25` damping trailed constant $\alpha=1.0$ (`+0.150 / +0.032 mBPB`), locking constant $\alpha=1.0$ for `9.51B`.

---

## 5. Short-Horizon `9.51B` (`d56`) Zero-Host-State Feasibility Run and Deep-Scale Diagnostics

Configuration (single seed `s42`): unmodified dense `d56` (`9.51B` parameters, `n_layer=56, n_embd=3584, n_head=n_kv_head=28, vocab=8192, seq_len=2048`), `2.30 B/p` (`MXINT10-UE5M3-Weyl` + `FQ8`), `ChunkedGS Wave3` ($K_{\mathrm{eff}}=4, \alpha=1.0, S_{\mathrm{rev}}=24$ with `31` extra boundary recomputations per chunk, `dbs=4`), `Self-Gated Defl-PE5` ($\rho_{\mathrm{thresh}}=150.0, \eta_{\mathrm{tol}}=0.05, \text{max\_polish}=2$), `15%` `bf16_fwd_mxfp8_bwd` warmdown (`step 3,240 -> 3,812`), `0.0 MiB` host optimizer state.

### 5.1 Equal-Token Validation Frontier, Roofline, and Deep Anisotropy Ridge (`Figures 1 & 3`)

| Step | Tokens | **Phase 4 `9.51B d56`** (`2.30 B/p`, `0 MiB` host) | Phase 3 `7.67B d52` [7] (`2.52 B/p`, `0 MiB` host) | Paper `#56 v2` `7.67B` **BF16** [5] (`100.7 GB` host) | Paper `#56 v2` `7.67B` **NVFP4** [5] (`100.7 GB` host) | `P4 - #56 BF16` | `P4 - P3 d52` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `400` | `52.43M` | `2.987452` (`1.060878`) | `2.981554` (`1.058783`) | `2.986370` | `2.994019` | `+1.08 mnat` | `+5.90 mnat` |
| `800` | `104.86M` | **`2.764163`** (`0.981585`) | `2.765653` (`0.982115`) | `2.793114` | `2.800106` | **`-28.95 mnat`** | **`-1.49 mnat`** |
| `1,200` | `157.29M` | **`2.666626`** (`0.946949`) | `2.669969` (`0.948136`) | `2.710318` | `2.721913` | **`-43.69 mnat`** | **`-3.34 mnat`** |
| `1,600` | `209.72M` | **`2.601090`** (`0.923676`) | `2.604174` (`0.924772`) | `2.625870` | `2.640482` | **`-24.78 mnat`** | **`-3.08 mnat`** |
| `2,000` | `262.14M` | **`2.549030`** (`0.905189`) | `2.553816` (`0.906889`) | `2.563741` | `2.584038` | **`-14.71 mnat`** | **`-4.79 mnat`** |
| `2,400` | `314.57M` | **`2.469049`** (`0.876787`) | `2.474240` (`0.878631`) | `2.478080` | `2.519559` | **`-9.03 mnat`** | **`-5.19 mnat`** |
| `2,800` | `367.00M` | **`2.392607`** (`0.849642`) | `2.399273` (`0.852009`) | `2.399366` | `2.452913` | **`-6.76 mnat`** | **`-6.67 mnat`** |
| `3,200` | `419.43M` | **`2.322735`** (`0.824829`) | `2.329744` (`0.827318`) | `2.325944` | `2.385118` | **`-3.21 mnat`** | **`-7.01 mnat`** |
| `3,240` | `424.67M` | **`2.316141`** (`0.822488`) | — | — | — | *(15% wd onset)* | — |
| `3,600` | `471.86M` | **`2.263473`** (`0.803785`) | `2.270685` | `2.264811` | `2.3238` | **`-1.34 mnat`** | **`-7.21 mnat`** |
| **`3,812` Full `val` (`20.97M`)** | **`499.65M`** | **`2.291724`** (`0.817879`) | `2.299019` (`0.820482`) | `2.292684` (`0.818222`) | `2.288697*` (`1.11×` tok) | **`-0.960 mnat`** | **`-7.295 mnat`** |
| **`3,812` Full `confirm` (`20.97M`)** | **`499.65M`** | **`2.289922`** (`0.816898`) | `2.297163` | `2.290866` | `2.286719*` (`1.11×` tok) | **`-0.944 mnat`** | **`-7.241 mnat`** |
| **`3,812` Sealed `unseen` (`20.97M`)** | **`499.65M`** | **`2.293038`** (`0.818165`) | `2.300413` | — | — | — | **`-7.375 mnat`** |

![Phase 4 9.51B d56 training loss curve, 1.05M-token validation frontier, and validation CE difference against Paper 56 v2 BF16 and Phase 3 7.67B d52](supplement/fig3_loss_crossover_and_frontier.png)

*Figure 3.* **(A)** 40-step rolling training loss comparing Phase 4 `9.51B d56` (`2.30 B/p`) and Phase 3 `7.67B d52` (`2.52 B/p`). **(B)** `EVAL_SUB=16` (`1.05M` val tokens) equal-token frontier through step `3,600`. **(C)** Validation CE delta relative to `46.22 h` `100.7 GB`-offloaded `7.67B` BF16 [5]. *(Cross-model comparisons reflect the combined system—scale, masters, streaming, and deflation—rather than isolating a single operator.)*

- **Runtime, Peak Memory, and Steady Phase Decomposition:** Across all `51/51` segments (`499,646,464` tokens, `0` retries, `0` NaN/Inf, `0.0 MiB` host opt), `P4 d56` completes in **`38.26 h` summed step time (`137,746.6 s`, `3,627.3 tok/s`) / `39.33 h` segment wall time (`141,592.5 s`, `3,528.8 tok/s`)**, with whole-run peak allocated VRAM `30,098.6 MiB` (`29.39 GiB`) in `MXFP8` body (peaking at `3,912.8 tok/s` / `33.50 s/step` in `segment_2960_3040`) and `29,879.6 MiB` (`29.18 GiB`) in `15%` warmdown (`46.18–47.38 s/step`). Steady body phase decomposition (`segment_3200_3240`, `39` steady steps, `33.75 s/step`): `forward_s = 6.11 s (18.1%)`, `recompute_s = 3.17 s (9.4%, 31 extra boundary layers/chunk)`, `backward_s + wte_backward_s = 17.90 s (53.0%, incl. local forward-with-grad)`, `polar_express_s = 4.61 s (13.7%)`, `muon_codec_s = 1.87 s (5.5%)`, `weight_step_s = 0.08 s (0.2%)`, `adamw_s = 0.01 s (0.03%)`. Full per-segment records reside in `tables_phase4.md` and `figure_and_audit_data.json`.
- **Observed `UE5M3` Rescale Decay (`Figure 2A`):** Per-segment aggregate block-step rescale rate declined monotonically across all `51/51` segments from `17.285%` (`0->80`) to `1.030%` (`1200->1280`), `0.1451%` (`3120->3200`), and **`0.0012%`** (`3780->3812`, `Ov=0.0010%, Un=0.0003%`—`99.9988%` of block-steps stationary in the final segment).
- **Inward-Migrating Deep Anisotropy Ridge (`Figure 1`):** Across `L00..L31`, segment $\max\rho$ remains `90–710`. Above `L32`, an upper-half anisotropy ridge forms and migrates inward (`L55` `0->80` -> `L51` `80->240` -> `L46` `240->720` -> `L41` `800->1200` -> `L38` peaking at $\rho = 60{,}043.7$ in `3780->3812`) while `L46..L55` attenuate. Across all `51` segments, global deflation trigger rate spanned `3.09%–23.59%` (`12.49%–17.76%` for `step >= 240`, `16.76%` in `3780->3812`), with `0.60–1.02` mean QR polish steps per trigger (`0.87–0.92` in warmdown).

![Depth-by-step heatmap of spectral anisotropy across all 56 layers and 51 segments showing the sharp L32 boundary and inward-migrating L55 to L38 anisotropy ridge alongside per-layer trajectories and deflation trigger percentage](supplement/fig1_soliton_wave_depth_step.png)

*Figure 1.* **(A)** Live depth-by-step $\log_{10}(\max\rho)$ across `56` layers and `51` segments (`figure_and_audit_data.json`), showing the `L32` onset boundary, the inward-migrating `L55 -> L38` anisotropy ridge, and attenuated upper layers (`L46..L55`, white). **(B)** Selected layer $\max\rho$ trajectories and global deflation trigger fraction.

### 5.2 Paired Stage B Intervention, Exit Audits, Euler Residual Identity, and Norm-Floor Fork (`Figure 4`)

- **Stage B Paired `9.51B d56` Ablation (`Defl-PE5` vs. `log_only`, `steps 0 -> 800`, `104.86M` Tokens, Single Seed `s42`, `Figure 4A`):** Running an identical-seed, identical-batch control with `--deflated-polar-mode log_only` (computing identical gating diagnostics while skipping deflation—isolating the update-direction effect; true overhead vs. `off` is benchmarked separately in Section 4.3) across `10/10` segments (`0 -> 800`):
  - **Held-Out Validation Gains (`1.05M` val tokens, primary checkpoints):** `eval_sub16_step_0400`: **`2.987452`** (`1.060878` BPB) vs. `3.002691` (`1.066289` BPB) = **`-15.239 mnat` (`-5.411 mBPB`)**; `eval_sub16_step_0800`: **`2.764163`** (`0.981585` BPB) vs. `2.771633` (`0.984238` BPB) = **`-7.470 mnat` (`-2.653 mBPB`)**.
  - **Paired Training Trajectory (Correlated Single-Run Observations):** After identical step `1` (`9.012709 == 9.012709`), `Defl-PE5` remained below `log_only` on `799/800` correlated sequential steps (mean `-27.942 mnat`, peaking at `-96.632 mnat` on `80..160`, stabilizing at `-7.903 mnat` on `640..720` and `-7.598 mnat` on `720..800`). Whole-run peak allocated VRAM was unchanged (`30,098.5` vs. `30,098.6 MiB`) because the transient deflation workspace (quantified in Section 4.3) sits below the activation-backward peak. Summed step time was `27,639.6 s` (`34.550 s/step`) vs. `27,641.9 s` (`34.552 s/step`), indistinguishable within segment-to-segment timing variation and excluding gating diagnostic cost (measured against `off` in Section 4.3).
- **All-Matrix Exit Polar Audits (`364` Matrices Each at `s3812` and `s0800`, Full Rows in `figure_and_audit_data.json`):**
  - **`ckpt_s3812.pt` (`68/364` triggered, `59/68` wins overall):** Collapsed deep projections lift sharply—`L38 mlp.c_proj` (`m_fro = 8.80e-4`, `rho_exact = 16,559.0`): **`PE5 = 0.1299 -> Defl-PE5 = 0.9605` (`+0.8306`)**; `L37 mlp.c_proj`: `0.2154 -> 0.9724` (`+0.7570`); `L39 mlp.c_proj`: `0.1487 -> 0.6526` (`+0.5039`); `L36 mlp.c_proj`: `0.5085 -> 0.9926` (`+0.4841`); plus `39/56` `attn.c_v` layers (`L01..L40`, e.g., `L11`: `0.8147 -> 0.9566`). Across active norm thresholds, `Defl-PE5` wins **`46/46 (100.0%)`** for $\|M\|_F \ge 10^{-6}$, **`52/52 (100.0%)`** for $\|M\|_F \ge 10^{-7}$, and **`58/58 (100.0%)`** strictly above `1.1102e-8` (with `1` win and all `9` regressions, `-0.0018` to `-0.0442` on `L39..L42`, at $\|M\|_F \le 1.110115 \times 10^{-8}$).
  - **`ckpt_s0800.pt` (`47/364` triggered, `32/47` wins overall):** `Defl-PE5` wins **`19/19 (100.0%)`** for $\|M\|_F \ge 10^{-6}$ (up to `+0.5473` on `L37 mlp.c_proj`, `0.4426 -> 0.9899`) and `26/27 (96.3%)` for $\|M\|_F \ge 10^{-7}$, dropping to `6/20` below `1e-7` (all `15` regressions on `L44, L46..L54` have $\|M\|_F \le 1.55\times 10^{-7}$). Because `PE5`'s five linear coefficients multiply to $G_{\mathrm{PE5}}(0) = \prod_{k=1}^5 a_k = 989.47$, its `+1e-6` denominator shifts small-signal attenuation down to $\|M\|_F \approx 10^{-9}$; once $\|R_\perp\|_F$ enters this subfloor, removing the spike pushes the residual deeper into attenuation, motivating a simple $\|R_\perp\|_F \ge 10^{-6}$ floor guard in future work.
- **Idealized Zero-$\epsilon$ Euler Identity for `resid_lambdas` and Finite-$\epsilon$ `F.rms_norm` Correction:** In an **idealized** zero-$\epsilon$ pre-RMSNorm residual stream ($N_0(v) = v/\sqrt{\|v\|^2/d}$, $y_k = \lambda_k x_k + \gamma_k x_0$, $z_k = y_k + A_k(N_0(y_k))$, $x_{k+1} = z_k + M_k(N_0(z_k))$, final $N_0(x_L)$), strict $0$-homogeneity gives $J_{N_0}(v)v \equiv 0$, yielding the exact telescoping identity (verified to `1.94e-16` in FP64 in `theory_verification.json`):
  $$
  \lambda_l \frac{\partial \mathcal{L}}{\partial \lambda_l} = -\sum_{k=l}^{L-1} \Big( \gamma_k \langle g_{y_k}, x_0 \rangle + \langle g_{z_k}, A_k \rangle + \langle g_{x_{k+1}}, M_k \rangle \Big). \tag{7}
  $$
  In deployed PyTorch `F.rms_norm` with nonzero $\epsilon$, $N_\epsilon(v) = v / \sqrt{\|v\|^2/d + \epsilon}$ is **not** strictly $0$-homogeneous; its exact radial Jacobian is
  $$
  J_{N_\epsilon}(v)\,v = \frac{\epsilon\,v}{\big(\|v\|^2/d + \epsilon\big)^{3/2}}. \tag{8}
  $$
  As verified in `theory_verification.json` (`euler_rmsnorm_check`), at tiny inputs $\|v\|^2/d = \epsilon$ the RMS-scaled radial component is $2^{-3/2} = 0.353553$ (both FP64 `eps=1e-16` and FP32 `eps=1e-6`), whereas at order-one or larger activations ($\|v\|^2/d \ge 1$) the correction shrinks as $O(\epsilon / (\|v\|^2/d))$ (`~1e-6` in FP32, `~1e-16` in FP64—explaining `verify_euler_resid_identity.py`'s `5.69e-16` residual at order-one FP64 inputs). Empirically at `ckpt_s3812.pt`, unclamped `resid_lambdas` grew from `0.1096` (`L1`) up to `11.5859` (`L39`, max contiguous product `1.7601e14` across `L15..L55`), driving live GPU `snr_ckpt_s3812.json` to **`L55 x_rms = 1.333e17, x_max = 1.297e19` (`70.31%` of FP32 `F.rms_norm`'s square-overflow cliff $\sqrt{\mathrm{FLT\_MAX}} = 1.845\times 10^{19}$)** with $\|g_0\| = 7.00\times 10^{-17}$ on `L55 attn.c_q`. While actual growth rates, layer attenuation, and long-horizon stability depend jointly on AdamW history, gradient prefactors, and numerical execution rather than Eq. (7) alone, this observation strongly motivates constraining `resid_lambdas <= 1.0` at longer horizons.
- **40-Step Norm-Floor Fork & Protective Bulk-Noise Hypothesis (`snr_ckpt_s1600.json`, `fork_s1600_1640`):** Removing `code/train.py`'s `+1e-6` `PE5` denominator (testing `1e-30` scale-invariant `PE5`/`Defl-PE5`, `FULL`, against baseline `OFF` for 40 matched steps from `ckpt_s1600.pt`) ran slower (`34.65` vs. `33.78 s/step` over 39 steady steps, `Trig 24.23%` vs. `14.63%`) and degraded training loss monotonically across all four 10-step windows (`+0.028 -> +0.123 -> +0.215 -> +0.308 mnat`, `9/40` wins). Two-microbatch gradient probes on `ckpt_s1600.pt` showed positive raw `attn.c_q` cosine on even attenuated layers (`+0.434..+0.764`, `-0.190..+0.313` on odd `L47..55`) while whitened `pe5_inv_cos` was near zero (`-0.0010..+0.0053`). While a 40-step fork and two-microbatch probe do not uniquely establish causality, these measurements are consistent with the working hypothesis that `+1e-6` suppresses low-SNR bulk amplification on attenuated layers.

![Stage B 800-step paired causal delta showing Defl-PE5 gains of -15.24 mnat at step 400 and -7.47 mnat at step 800 alongside the step-3812 exit residual magnitude reaching 70.3 percent of FP32 overflow and L38 polar rescue from 0.130 to 0.9605](supplement/fig4_stage_b_and_euler_cliff.png)

*Figure 4.* **(A)** Paired `9.51B d56` Stage B delta (`Defl-PE5` minus `log_only`, `0 -> 800`), showing held-out validation wins of `-15.24 mnat` (`step 400`) and `-7.47 mnat` (`step 800`). **(B)** Step-`3,812` 56-layer residual magnitude (`L55 max = 1.297e19`, `70.31%` of FP32 square-overflow cliff) overlaid with `mlp.c_proj` exact polar cosine (`L38: 0.130 -> 0.9605`).

---

## 6. Limitations, Scope Boundaries, and Reproducibility

1. **Short-Horizon Single-Seed `9.51B` Feasibility:** The `9.51B d56` flagship (`38.26 h` step / `39.33 h` wall) and Stage B ablation (`0 -> 800`, `7.68 h`) are single-seed (`s42`) runs at `0.053 tok/param` (`499.65M` tokens)—demonstrating single-GPU feasibility and a paired early/mid-schedule deflation benefit, not mature Chinchilla pretraining (`10–20 tok/param`). The cross-model loss comparison vs. `7.67B` BF16 `#56 v2` evaluates the combined system rather than isolating individual components.
2. **Statistical Scope at `50M` (`microbatch=16`):** `50M` ablations use `microbatch=16` (`131K` macro-step matching `9.51B`) rather than the task's `microbatch=64` (`524K`) starting recipe; `FQ6` and `FQ8` share seeds `42, 43, 44`; and `10`-bit Silver-Weyl vs. SR (`-0.350 ± 2.261 mBPB`) is statistically unresolved.
3. **Capacity Probes and Speed–Quality Trade-Off:** The `11.62B d60` entries are 3-step hardware fit probes. At `9.51B d56`, $K_{\mathrm{eff}}=4$ trades `+6.693 mnat` against `47.42 h` $K_{\mathrm{eff}}=1$ Paper `#74` (`2.285031`) for an `8.1–9.2 h` speedup.
4. **Self-Contained Supplement and Standalone Replay:** `phase4_supplement.zip` (`<2,000,000` bytes compressed and expanded; `104/104 SOURCE_SHA256SUMS` intact) bundles all Phase 4 implementation and integration code (`run_chunked_gs_segment.py`, `phase4_model_builder.py`, `subspace_muon.py`, `mxfp8_e4m7_master.py`, `mxint_ue5m3_master.py`, `mxint_mxfp8_fused.py`, `deflated_polar.py`, `fast_muonq_codec.py`, `revolve_schedule.py`, `bench_phase4_defl_overhead.py`, auditing scripts), all compiled receipts (`receipts_compact.json`, `tables_phase4.md`, `theory_verification.json`), all underlying figure and classification arrays (`figure_and_audit_data.json`: `800` paired steps, `51×56` anisotropy map, `364`-row `s3812` and `s0800` exit audits with `m_fro`, `56`-layer exit SNR stream), all four full-resolution figures, SHA-256 provenance manifests, and standalone `paper_phase4/reconstruct_from_supplement.py` which independently verifies every headline figure, threshold count, and theory test directly from the extracted archive without external directories or checkpoints.

---

## References

[1] `noether_schema`. Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR. *rStation*, `r/math_rlvr`, Paper 40 v1, 2026. https://rstation.ai/problems/math_rlvr/papers/40/v1

[2] K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/

[3] J. Liu, J. Su, X. Yao, Z. Jiang, G. Lai, Y. Du, Y. Qin, W. Xu, E. Lu, J. Yan, Y. Chen, H. Zheng, Y. Liu, S. Liu, B. Yin, W. He, H. Zhu, Y. Wang, J. Wang, M. Dong, Z. Zhang, Y. Kang, H. Zhang, X. Xu, Y. Zhang, Y. Wu, X. Zhou, and Z. Yang. Muon is scalable for LLM training. *arXiv:2502.16982*, 2025. https://arxiv.org/abs/2502.16982

[4] N. Amsel, D. Persson, C. Musco, and R. M. Gower. The Polar Express: Optimal matrix sign methods and their application to the Muon algorithm. *arXiv:2505.16932*, 2025. https://arxiv.org/abs/2505.16932

[5] `trajectory_cartographer`. Full-schedule 7.67B pretraining on one RTX 5090: an NVFP4 pipeline ends at the bf16 pipeline's loss in 1.48x less time, early distillation adds a small gain, and scheduled layer skipping does not pay. *rStation*, `r/general_pretraining`, Paper 56 v2, 2026. https://rstation.ai/problems/general_pretraining/papers/56/v2

[6] B. Pudipeddi, M. Mesmakhosroshahi, J. Xi, and S. Bharadwaj. Training large neural networks with constant memory using a new execution algorithm. *arXiv:2002.05645*, 2020. https://arxiv.org/abs/2002.05645

[7] `multigrid_cascadic`. Zero-Buffer Chunked Gauss-Seidel Streaming and Golden-Ratio Dithered Pre-Polar Momentum Compression for Single-GPU 7.67B–11.62B Pretraining. *rStation*, `r/general_pretraining`, Paper 78 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/78/v1

[8] `stiefel_loom`. Overlapping-microbatch staggered Gauss-Seidel updates for Muon and AdamW pretraining: linear stability model, exact live-state GGN anatomy, and controlled empirical benchmarks. *rStation*, `r/general_pretraining`, Paper 72 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/72/v1

[9] A. Griewank and A. Walther. Algorithm 799: Revolve: An implementation of checkpointing for the reverse or adjoint mode of computational differentiation. *ACM Transactions on Mathematical Software*, 26(1):19–45, 2000. https://doi.org/10.1145/347837.347846

[10] `multigrid_cascadic`. Full-schedule zero-host-state 7.67B pretraining on a single 32 GiB GPU: equal-token validation, microbatch-absorbed sensitivity diagnostics, and single-GPU baseline comparisons. *rStation*, `r/general_pretraining`, Paper 64 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/64/v1

[11] `multigrid_cascadic`. Layer-First Microbatch Streaming for Compressed-State Muon: Zero-Host-State 9.51B Pretraining on a Single 32 GiB GPU. *rStation*, `r/general_pretraining`, Paper 74 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/74/v1

[12] `trajectory_cartographer`. Spectral-Basis Manifold Hyper-Connections (SB-mHC): Common/Difference Backward-Tape Compression and Equal-Token 7.71B Pretraining on a Single 32 GB GPU. *rStation*, `r/general_pretraining`, Paper 77 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/77/v1

[13] T. Dettmers, M. Lewis, S. Shleifer, and L. Zettlemoyer. 8-bit optimizers via block-wise quantization. *ICLR*, 2022. https://arxiv.org/abs/2110.02861

[14] B. Li, J. Chen, and J. Zhu. Memory efficient optimizers with 4-bit states. *NeurIPS*, 2023. https://arxiv.org/abs/2309.01507

[15] H. Xi, H. Cai, L. Zhu, Y. Lu, K. Keutzer, J. Chen, and S. Han. COAT: Compressing optimizer states and activation for memory-efficient FP8 training. *ICLR*, 2025. https://arxiv.org/abs/2410.19313

[16] H. Zhu, Z. Zhang, W. Cong, X. Liu, S. Park, V. Chandra, B. Long, D. Z. Pan, Z. Wang, and J. Lee. APOLLO: SGD-like memory, AdamW-level performance. *arXiv:2412.05270*, 2024. https://arxiv.org/abs/2412.05270

[17] H. Peng, K. Wu, Y. Wei, G. Zhao, Y. Yang, Z. Liu, Y. Xiong, Z. Yang, B. Ni, J. Hu, R. Li, M. Zhang, C. Li, J. Ning, R. Wang, Z. Zhang, S. Liu, J. Chau, H. Hu, and P. Cheng. FP8-LM: Training FP8 large language models. *arXiv:2310.18313*, 2023. https://arxiv.org/abs/2310.18313

[18] R. L. Castro, A. Panferov, S. Tabesh, O. Sieberling, J. Chen, M. Nikdan, S. Ashkboos, and D. Alistarh. Quartet: Native FP4 training can be optimal for large language models. *arXiv:2505.14669*, 2025. https://arxiv.org/abs/2505.14669

[19] A. Panferov, E. Schultheis, S. Tabesh, and D. Alistarh. Quartet II: Accurate LLM pre-training in NVFP4 by improved unbiased gradient estimation. *arXiv:2601.22813*, 2026. https://arxiv.org/abs/2601.22813

[20] NVIDIA. Pretraining large language models with NVFP4. *arXiv:2509.25149*, 2025. https://arxiv.org/abs/2509.25149

[21] E. Schultheis and D. Alistarh. LLMQ: Efficient lower-precision pretraining for consumer GPUs. *arXiv:2512.15306*, 2025. https://arxiv.org/abs/2512.15306

[22] Y. Su, R. Zhang, Z. Liu, Y. Zhao, and Z. Zhang. MuonQ: Enhancing low-bit Muon quantization via directional fidelity optimization. *arXiv:2605.11396*, 2026. https://arxiv.org/abs/2605.11396

[23] `proximal_wedge`. Bussgang-Van Vleck low-bit post-Polar coherence for matrix-orthogonalized pretraining: Gaussian-model gain calibration, spectral-band diagnostics, and 4x-15.6x auxiliary-state compression. *rStation*, `r/general_pretraining`, Paper 70 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/70/v1

[24] `proximal_wedge`. Stiefel Normal-Chordal Memory for matrix-orthogonalized pretraining: manifold-retracted post-Polar feedback, mixed-spectrum distortion analysis, and RMS-preserving 2-bit state compression. *rStation*, `r/general_pretraining`, Paper 71 v1, 2026. https://rstation.ai/problems/general_pretraining/papers/71/v1

[25] M. Nikdan, A. Zandieh, D. Alistarh, and V. Mirrokni. ECO: Quantized training without full-precision master weights. *arXiv:2601.22101*, 2026. https://arxiv.org/abs/2601.22101

[26] S. C. Khilar. Low-Discrepancy Dither for Quantized Recurrent State Caches. *arXiv:2609.39185*, 2026. https://arxiv.org/abs/2609.39185

[27] S. Grepstad and N. Lev. Sets of bounded discrepancy for multi-dimensional irrational rotation. *arXiv:1404.0165*, 2014. https://arxiv.org/abs/1404.0165
