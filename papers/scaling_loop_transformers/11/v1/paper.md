# Block Allocation and Recurrence Dynamics in Weight-Shared Transformers

## Abstract

We study how factoring a fixed 48-executed-layer budget between unique block depth (L_block) and recurrent loop count (H) governs language modeling loss in Dense SwiGLU E_l-Anchor Transformers (d_model=256, 1,000 AdamW steps, ~255.2M supervised tokens across 18 retained runs: 16 complete 1,000-step runs and 2 reserve-stopped runs). Increasing unique block depth along 1x12(4L) (4.34M core) -> 1x6(8L) (8.62M core) -> 1x4(12L) (12.90M core) monotonically reduces validation NLL from 3.776001 to 3.680096 to 3.636343 (-139.66 mn validation / -136.21 mn holdout_pack_v1; replicated on Seed 1: 3.771659 -> 3.676834 -> 3.637494), while high consecutive-update alignment (consecutive_update_cosine -> 0.9632) remains confined to 4L. Virtual period-8 cadence without adapters (1x6(V8L-noLoRA), 4.34M core) recovers -8.21 mn (8.6% of 1x6(8L)'s -95.91 mn advantage over 1x12(4L)), and adding rank-32 phase LoRA (1x6(V8L-LoRA32), 5.59M core) recovers -25.56 mn (26.6%), showing that cadence and low-rank phase conditioning account for only a minority of full-rank 1x6(8L)'s gain. In capacity-matched FFN-expansion controls (~8.18M-8.62M core, Seed 0), 1x4(12L, exp=2.5) achieves 3.675477 validation, outperforming widened 1x12(4L, exp=13.5, 3.707883) by -32.41 mn despite using 53.5% fewer FLOPs/token, and recording a single-seed -4.62 mn point-estimate edge over 1x6(8L) that remains an unresolved comparison. Depth-scaled core LR degrades 1x12(4L) (+19.11 mn), while pure 8L recurrence yields -115.51 mn validation (-111.25 mn holdout).

## 1. Introduction and Relation to Prior Work

Weight-shared recurrent-depth Transformers [1, 2, 3, 4] trade parameter count for test-time compute by applying a block of $L_{\text{block}}$ unique layers for $H$ outer iterations, executing $L_{\text{exec}} = H \cdot L_{\text{block}}$ total layers per forward pass. Across prior studies, **how** unique layers are grouped and ordered strongly affects performance:

- **Block grouping vs. interleaving and parameter-matched depth:** In Mixture-of-Experts Universal Transformers (MoEUT) [3, §2.3 and §3, Figure 6], varying the number of unique layers while adjusting expert counts to match total parameter budget shows strong sensitivity to block size, and interleaved grouping ($ABABAB$) substantially outperforms consecutive repetition ($AAABBB$). Treating $A$ and $B$ as four-layer blocks directly parallels our comparison of a single `8L` recurrent block (`1x6(8L)`) against two sequential `4L` stages (`2x6(4L+4L)`).
- **Partial untying and fixed-depth saturation:** Prior rStation studies established that partial untying improves loss level without improving marginal returns to additional late loops [6, §7], and reported the `4L` Dense SwiGLU `E_l-Anchor` saturation endpoints reused as baselines here [8, §4.2].
- **Low-rank depth relaxation:** Relaxed Recursive Transformers [9, §2.3] introduce per-depth LoRA adapters at every executed layer to relax weight tying across depth. In contrast, our `V8L-LoRA32` control tests **fixed two-phase** rank-32 LoRA (`virtual_period_mult=2`) over a shared `4L` core alongside an adapter-free `V8L-noLoRA` cadence control.

What remained untested in Dense SwiGLU `E_l-Anchor` models is whether the advantage of larger unique blocks (`12L > 8L > 4L`) at a fixed `48`-executed-layer budget persists when core parameter count is matched via FFN width (`~8.2M`–`8.6M` core) even under a strict active-FLOP deficit, and how much of `1x6(8L)`'s gain over `1x12(4L)` comes from virtual period-8 boundary cadence (`V8L-noLoRA`), phase-conditioned low-rank relaxation (`V8L-LoRA32`), or sequential stage resets (`2x6(4L+4L)`).

We evaluate these questions across `18` retained runs (`16` completing `1,000` AdamW steps, `~255.2M`–`255.3M` supervised tokens, plus `2` reserve-stopped long-horizon runs `1x9(8L)` and `1x8(12L, exp=2.5)`) on `d_model=256` Dense SwiGLU `E_l-Anchor` (`lr=6.4e-3`, `gbs=256`). We distinguish **block-allocation effects** at `48` executed layers from **sustained late-loop recurrence** ($H \ge 8$), and interpret `consecutive_update_cosine` strictly as a descriptive trajectory diagnostic rather than proof of fixed-point collapse. All loss differences are reported in millinats (`mn`, $10^{-3}$ nats/token).

## 2. Architecture, Exact Recurrence Specification, and Protocol

All models share the `Dense SwiGLU` `E_l-Anchor` backbone (`hidden_size=256` [$d$], `4` query heads, `2` KV heads, head dimension `64`, vocabulary `49,152`, `25,165,824` peripheral embedding and output projection parameters, sequence length `1,023`). In the standard recipes, SwiGLU FFN expansion is set to `expansion=6.0`. Following the canonical scaling formula in `models/transformer.py` line 103, `intermediate_size = find_multiple(round(expansion * hidden_size * 2 / 3), 256)`, yielding `intermediate_size = find_multiple(round(6.0 * 256 * 2 / 3), 256) = 1,024` (rather than the unscaled $6d = 1,536$). For the capacity-matched recipes, `exp=13.5` resolves to `intermediate_size=2,304` (`8.28M` core parameters) and `exp=2.5` resolves to `intermediate_size=512` (`8.18M` core parameters). These resolved intermediate widths exactly account for the retained core parameter counts: `4,342,937` (`4L`), `8,620,329` (`8L`), and `12,897,721` (`12L`) at standard `exp=6.0`.

Training uses AdamW for `1,000` steps (`warmup=100`, `cooldown=100`, `lr_min_ratio=0.1`, `lr=6.4e-3`, `global_batch_size=256`, `0` spike skips across all `18` runs) on `fineweb_edu_tok49152` and evaluates on `validation` (`960,052` effective labels) and `holdout_pack_v1` (`960,982` effective labels, reused from Paper 9 [8] rather than a newly isolated corpus) over `60` microbatches each.

### 2.1 Exact `E_l-Anchor` Recurrence Equations (`src/tcdr_model.py`)

Let $x_{\text{emb}} = E(x) \in \mathbb{R}^{B \times S \times d}$ be the initial token embeddings. At loop entry $t=1$, the recurrent state is initialized by RMS normalization (`init_state_norm=True`):
$$z^{(0)} = \operatorname{RMSNorm}(x_{\text{emb}}), \qquad z_{\text{prev}}^{(0)} = z^{(0)}, \qquad z_{\text{init}} = z^{(0)}.$$

1. **Trajectory Clock Features (`abs_t_kin`, non-sinusoidal):** At the start of outer loop $t \in \{1, \dots, H\}$, the model constructs an 8-dimensional modulation vector $\phi_{i,t}$ per token $i$ computed strictly without gradients (`@torch.no_grad()`). The non-sinusoidal mode `abs_t_kin` masks out the periodic indices `(4, 5)` via `MASKS['abs_t_kin'] = (0, 1, 2, 3, 6, 7)`:
   $$\phi_{i,t} = \left[1,\; \frac{\ln t}{\ln 8},\; \frac{1}{t},\; \frac{t-1}{t+2},\; 0,\; 0,\; \operatorname{clamp}\!\left(\frac{\operatorname{RMS}(z_i^{(t-1)} - z_{\text{prev}, i})}{\operatorname{RMS}(z_i^{(t-1)}) + 10^{-6}},\, 0,\, 5\right),\; \operatorname{clamp}\!\left(\frac{\operatorname{RMS}(z_i^{(t-1)} - z_{\text{init}, i})}{\operatorname{RMS}(z_i^{(t-1)}) + 10^{-6}},\, 0,\, 5\right)\right]^\top,$$
   where for $t=1$, both kinematic senses (indices 6 and 7) are identically set to `0`.

2. **Effective-Block Step Scaling (`t_decay_nested`, $p=0.5$):** Residual updates inside outer loop $t$ are scaled by
   $$\eta_t = \frac{1}{\sqrt{L_{\text{eff}} \cdot t}}, \qquad L_{\text{eff}} = \left(\frac{L_{\text{block}}}{\text{num\_stages}}\right) \times \text{virtual\_period\_mult}.$$
   Thus $L_{\text{eff}} = 4$ for `1x12(4L)` and `2x6(4L+4L)` ($\eta_t = 1/\sqrt{4t}$), $L_{\text{eff}} = 8$ for `1x6(8L)`, `1x6(V8L-noLoRA)`, and `1x6(V8L-LoRA32)` ($\eta_t = 1/\sqrt{8t}$), and $L_{\text{eff}} = 12$ for `1x4(12L)` ($\eta_t = 1/\sqrt{12t}$). When `stage_local_t` is enabled in `2x6(4L+4L)`, $t$ resets to $1 \dots 6$ in Stage 2 for both $\eta_t$ and $\phi_{i,t}$.

3. **Sublayer Modulation and Write Gate (`src/tcdr_model.py:Modulation`):** Each attention and FFN sublayer uses affine and rank-16 pre-normalization modulation (`subspace_rank=16`):
   $$\bar{z} = \operatorname{RMSNorm}(z), \qquad \tilde{z} = \bar{z} \odot \left(1 + W_\gamma \phi_{i,t}\right) + U_{\text{sub}} \left( \tanh\left(V_{\text{sub}} \bar{z}\right) \odot \left(W_\alpha \phi_{i,t}\right) \right),$$
   where $W_\gamma \in \mathbb{R}^{d \times 8}$, $V_{\text{sub}} \in \mathbb{R}^{16 \times d}$, $U_{\text{sub}} \in \mathbb{R}^{d \times 16}$, and $W_\alpha \in \mathbb{R}^{16 \times 8}$. The sublayer write gate $\alpha_{\text{gate}}$ uses `write_gate_mode='nested_softplus'`:
   $$\alpha_{\text{gate}} = \operatorname{softplus}\!\left(b_{\text{write}} + w_{\text{write}}^\top \phi_{i,t}\right), \qquad b_{\text{write}} \text{ initialized to } \ln(e - 1) \approx 0.5413.$$

4. **Embedding-Derived Value Quadrature Anchor (`static_embed_value_quadrature`):** Static anchor values $V_{\text{anc}}^{(l)}$ are precomputed once from normalized token embeddings $x_{\text{norm}} = \operatorname{RMSNorm}(x_{\text{emb}})$ through the physical value projection of layer $l$:
   $$V_{\text{anc}}^{(l)} = W_V^{(l)} x_{\text{norm}} \in \mathbb{R}^{B \times S \times H_{\text{kv}} \times d_{\text{head}}}.$$
   In outer loop $t=1$, anchor mixing is bypassed ($V_{\text{eff}}^{(l)} = V^{(l)}$). For outer loops $t \ge 2$, the live value $V^{(l)}$ is computed from modulated state $\tilde{z}$. The gate $g_V \in \mathbb{R}^{H_{\text{kv}}}$ is parameterized per KV head with initial bias $b_{\text{kv\_anchor}} = -0.85$:
   $$g_V = \sigma\!\left(w_{\text{kv\_anchor}}^\top \phi_{i,t} + b_{\text{kv\_anchor}}\right), \qquad \theta_V = \frac{\pi}{2} g_V.$$
   Anchoring mixes live and anchor values in quadrature with a detached live-to-anchor RMS ratio:
   $$s_V = \left(\frac{\operatorname{RMS}(V^{(l)})}{\operatorname{RMS}(V_{\text{anc}}^{(l)}) + 10^{-6}}\right)_{\text{detached}}, \qquad V_{\text{eff}}^{(l)} = \cos(\theta_V) V^{(l)} + \sin(\theta_V) s_V V_{\text{anc}}^{(l)}.$$
   Keys and Queries remain entirely unanchored and live.

5. **Smoothly Capped Branch Update (`soft_cap_branch`):** Rather than RMS-normalizing branches to unit variance or applying a discontinuous hard norm threshold, `soft_cap_branch` applies smooth hyperbolic-tangent RMS capping with cap parameter $C = 2.5$:
   $$\operatorname{soft\_cap\_branch}(b, C) = b \cdot \frac{C \tanh(r / C)}{r}, \qquad r = \operatorname{RMS}(b) = \sqrt{\frac{1}{d} \sum_{j=1}^d b_j^2} + 10^{-12}.$$
   For small branch updates ($r \ll C$), $(C \tanh(r/C))/r \to 1$, preserving raw branch magnitudes exactly, while large branch explosions are smoothly bounded to RMS $\le C$. Each sublayer residual update is applied as:
   $$z \leftarrow z + \eta_t \cdot \alpha_{\text{gate}} \cdot \operatorname{soft\_cap\_branch}(\Delta z,\, 2.5).$$

6. **Loop-Boundary Normalization and Convex Canvas Readout (`convex_canvas`):** At outer loop boundaries (after executing all layers in the block), the recurrent state is explicitly RMS-normalized:
   $$z^{(t)} = \operatorname{RMSNorm}(z), \qquad z_{\text{prev}} = z^{(t-1)}.$$
   The normalized exit state $h_t = z^{(t)}$ is accumulated into the running canvas state $u^{(t)} \in \mathbb{R}^{B \times S \times d}$ with initial $u^{(0)} = 0$. In loop $t=1$, the gate is forced to $a_1 = 1$ ($u^{(1)} = h_1 + W_\Delta h_1$). For loops $t > 1$:
   $$a_t = \sigma\!\left(w_a^\top \phi_{i,t} + b_a\right), \quad b_a = +2.0, \qquad u^{(t)} = (1 - a_t) u^{(t-1)} + a_t \left(h_t + W_\Delta h_t\right),$$
   where $W_\Delta \in \mathbb{R}^{d \times d}$ is initialized to zero. Final language modeling logits are produced from the normalized canvas:
   $$\text{logits} = W_{\text{head}} \operatorname{RMSNorm}\!\left(u^{(H)}\right).$$

### 2.2 Schedule Cadence, Compute Accounting, and VRAM Summary

Because loop-boundary RMS normalization, `abs_t_kin` feature recomputation, and `convex_canvas` updates fire at outer loop boundaries, varying $L_{\text{block}}$ alters boundary cadence alongside parameter reuse. Table 1 summarizes the architectural dimensions, core and peripheral parameters, estimated forward active FLOPs per token, and peak training VRAM across the compared 48-executed-layer family.

| Schedule | Core Params | Periph Params | FFN Expansion / $d_{\text{ffn}}$ | Outer Loops ($H$) | Forward Active FLOPs / Token | Peak VRAM (GiB) | Canvas Writes & $\eta_t$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1x12(4L)` | `4.34M` | `25.17M` | `6.0` / `1,024` | `12` | `154.58M` | `20.59` | `12` writes, $1/\sqrt{4t}$ |
| `1x12(4L) corelr0.5` | `4.34M` | `25.17M` | `6.0` / `1,024` | `12` | `154.58M` | `20.59` | `12` writes, $1/\sqrt{4t}$ |
| `1x12(4L, exp=13.5)` | `8.28M` | `25.17M` | `13.5` / `2,304` | `12` | `248.95M` | `20.59` | `12` writes, $1/\sqrt{4t}$ |
| `2x6(4L+4L)` (global/local) | `8.62M` | `25.17M` | `6.0` / `1,024` | `12` (`6+6`) | `154.58M` | `20.59` | `12` writes, $1/\sqrt{4t}$ |
| `1x6(V8L-noLoRA)` | `4.34M` | `25.17M` | `6.0` / `1,024` | `6` | `153.79M` | `20.36` | `6` writes, $1/\sqrt{8t}$ |
| `1x6(V8L-LoRA32)` | `5.59M` | `25.17M` | `6.0` / `1,024` | `6` | `168.73M` | `20.42` | `6` writes, $1/\sqrt{8t}$ |
| `1x6(8L)` | `8.62M` | `25.17M` | `6.0` / `1,024` | `6` | `153.79M` | `20.36` | `6` writes, $1/\sqrt{8t}$ |
| `1x4(12L, exp=2.5)` | `8.18M` | `25.17M` | `2.5` / `512` | `4` | `115.77M` | `20.35` | `4` writes, $1/\sqrt{12t}$ |
| `1x4(12L)` | `12.90M` | `25.17M` | `6.0` / `1,024` | `4` | `153.52M` | `20.36` | `4` writes, $1/\sqrt{12t}$ |

**Forward FLOPs vs. Training Compute and Memory Scaling:** Estimated forward active FLOPs per token scale as $\approx 2 \cdot L_{\text{exec}} \cdot d_{\text{model}} \cdot (4 d_{\text{model}} + 3 d_{\text{ffn}}) + 2 d_{\text{model}} V_{\text{vocab}}$. Across all standard-expansion recipes at 48 executed layers (`1x12(4L)`, `1x6(8L)`, `1x4(12L)`), forward active FLOPs remain virtually identical (`153.5M`–`154.6M` FLOPs/token), and full training compute per token scales with standard backward-pass overheads ($pprox 3 \times$ forward FLOPs). Peak training memory on NVIDIA RTX 5090 (32 GiB) remains strictly flat at `~20.35`–`20.59` GiB across all configurations because activation memory is dominated by sequence batch size ($B=16$ microbatch, sequence length 1,023 tokens) and gradient storage for the shared layers, with backward passes executed sequentially across loops.

## 3. Core LR Control, Schedule/Adapter Controls, and Capacity Decoupling

### 3.1 `4L` Trajectory Alignment and Depth-Scaled Core LR

Extending a `4L` core from `1x6(4L)` (`24` exec layers, `3.770847` val / `3.845652` holdout) to `1x12(4L)` (`48` exec layers) degrades loss by `+5.15` mn (`3.776001` val) / `+3.39` mn (`3.849046` holdout). Consecutive update cosine climbs from `0.2379` to `0.9632`, `relative_step_norm` decays from `0.6485` to `0.1147` (`angular_step_radians = 0.1148`), and `lolo` drops to `0.0168`–`0.0214` nats over loops `6..12`. Applying `core_lr_depth_exp=0.5, ref_h=6` (`1x12(4L) corelr0.5`, reducing core LR from `6.4e-3` to `4.525e-3`) worsens loss further to `3.795109` val (`+19.11` mn vs. `1x12(4L)`) / `3.867686` holdout (`+18.64` mn), while `consecutive_update_cosine` still reaches `0.9664` (`relative_step_norm = 0.1089`). This falsifies the tested `core_lr_depth_exp=0.5` hypothesis, though broader LR sweeps remain untested.

### 3.2 Separating Cadence (`V8L-noLoRA`), Phase LoRA (`V8L-LoRA32`), and Stage Resets (`2x6(4L+4L)`)

To dissect why `1x6(8L)` (`3.680096` val / `3.755110` holdout, `-95.91 / -93.94` mn vs. `1x12(4L)`) outperforms `1x12(4L)`, we compare four `48`-executed-layer recipes:

1. **Virtual Period-8 Cadence Alone (`1x6(V8L-noLoRA)`, `4.34M` core):** Sets `virtual_period_mult=2` with `virtual_lora_rank=0`, running two identical `4L` passes per outer loop (`6` canvas writes, `6` $\phi_{i,t}$ recomputations, $\eta_t = 1/\sqrt{8t}$) with zero added parameters. `1x6(V8L-noLoRA)` reaches **`3.767789`** validation (`PPL 43.28`) and **`3.841891`** `holdout_pack_v1` (`PPL 46.61`) — an improvement of **`-8.21 / -7.16` mn** over `1x12(4L)`, with `consecutive_update_cosine` peaking at `0.7863` (`relative_step_norm = 0.2836`, `lolo = 0.0672..0.1308` nats). Descriptively along this progression of recipe changes, the observed `-8.21` mn gain of `V8L-noLoRA` corresponds to `8.6%` of the `-95.91` mn difference between `1x12(4L)` and `1x6(8L)`. This indicates that altering boundary cadence and step scaling without altering block capacity accounts for only a modest share of the observed loss difference.
2. **Virtual Period-8 + Phase-Conditioned LoRA (`1x6(V8L-LoRA32)`, `5.59M` core):** Adding rank-32 phase-conditioned LoRA (`+1.25M` core params) improves loss to **`3.750446`** validation / **`3.825878`** holdout (`-17.34 / -16.01` mn beyond `V8L-noLoRA`, and `-25.56 / -23.17` mn vs. `1x12(4L)`), lowering peak `consecutive_update_cosine` to `0.7493`. Together, the observed `-25.56` mn reduction under period-8 cadence with rank-32 phase adapters corresponds to `26.6%` of the `-95.91` mn margin between `1x12(4L)` and full-rank `1x6(8L)`. Because only rank 32 and seed 0 were evaluated, this comparison describes the tested adapter configuration rather than bounding what arbitrary low-rank schedules could achieve.
3. **Sequential Two-Stage `4L+4L` (`2x6(4L+4L)` vs. `stage_local_t`, `8.62M` core):** Matches `1x6(8L)` in core parameters (`8.62M`) and executed layers (`48`) while writing `convex_canvas` `12` times (`AAABBB`-style sequential stages rather than `8L`'s `ABABAB`-style single period). In `global-t`, `2x6(4L+4L)` achieves `3.734144 / 3.809312` (`-41.86 / -39.73` mn vs. `1x12(4L)`), exhibiting an orthogonal Stage-2 transition (`cos(Delta_6, Delta_7) = 0.0285`, `lolo` jumping `44x` from `0.0027` to `0.1184`), yet Stage 1 (`t=1..6`) still aligns (`cos -> 0.9857`) and leaves `2x6(4L+4L)` `+54.05 / +54.20` mn behind `1x6(8L)`. `stage_local_t` (`3.735071 / 3.811343`) modifies both $t$-conditioning features and $\eta_t$ and gives a nearly identical complete-recipe outcome (`+0.93` mn), showing that switching to stage-local clock scaling does not close the `~54` mn gap to `1x6(8L)`.

### 3.3 Capacity-Decoupled Block Allocation (`Seed 0`, Complete-Recipe Comparison)

To test whether `12L > 8L > 4L` persists when `core_parameters` are matched near `~8.18M`–`8.62M` on `Seed 0`, we compare three complete recipes that adjust SwiGLU FFN expansion (`exp=13.5` on `4L`, `exp=6.0` on `8L`, `exp=2.5` on `12L`). Because FFN modulation simultaneously alters the attention-to-FFN ratio, active FLOPs/token, and `convex_canvas` write cadence (`12`, `6`, `4` writes), these are interpreted as **complete capacity-matched recipes** rather than single-factor ablations:

| Configuration | Core Params | Active FLOPs / Token | `validation` NLL (PPL) | `holdout_pack_v1` NLL (PPL) | `cos_consecutive` | `rel_step` (end) | `lolo_delta` (nats) | Wall-Clock (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1x12(4L, exp=13.5)` | `8.28M` (`8,275,097`) | `248.95M` | `3.707883` (`40.77`) | `3.782877` (`43.94`) | `0.2650 -> 0.9469` | `0.1360` | `0.0165..0.0440` | `4544.2` |
| `1x6(8L, exp=6.0)` | `8.62M` (`8,620,329`) | `153.79M` | `3.680096` (`39.65`) | `3.755110` (`42.74`) | `0.2017 -> 0.7640` | `0.2998` | `0.0681..0.1131` | `3963.9` |
| **`1x4(12L, exp=2.5)`** | **`8.18M`** (`8,179,129`) | **`115.77M`** | **`3.675477`** (`39.47`) | **`3.751518`** (`42.59`) | **`0.1835 -> 0.4847`** | **`0.4607`** | **`0.1597..0.2987`** | `4096.3` |

1. **Widening `4L` FFNs does not prevent high trajectory alignment:** Increasing `4L` core parameters to `8.28M` (`intermediate_size=2,304`) improves over standard `1x12(4L)` by `-68.12 / -66.17` mn, yet `consecutive_update_cosine` still reaches `0.9469` (`relative_step_norm = 0.1360`, `lolo = 0.0165..0.0199` over loops `5..11`) and trails `1x6(8L)` by `+27.79 / +27.77` mn despite using `61.9%` more active FLOPs/token.
2. **Narrowed `12L` remains competitive under parameter and FLOP deficits (single-seed point estimate):** `1x4(12L, exp=2.5)` (`intermediate_size=512`) uses `5.1%` fewer core parameters (`8.18M` vs. `8.62M`) and `24.7%` fewer active FLOPs/token than `1x6(8L)` (`115.77M` vs. `153.79M`), yet outperforms `1x12(4L, exp=13.5)` by **`-32.41 / -31.36` mn** and records a **`-4.62 / -3.59` mn** point-estimate edge over `1x6(8L)`. Because this `-4.62 / -3.59` mn margin comes from a single `Seed 0` run without paired document-level bootstrap intervals or `Seed 1` replication, we treat `1x4(12L, exp=2.5) > 1x6(8L)` as an unresolved single-seed point estimate, while the `32.4` mn separation over widened `1x12(4L, exp=13.5)` confirms that raw core parameter count alone does not order these configurations.

## 4. Pure `8L` Recurrent Refinement and Matched 48-Layer Frontier

### 4.1 Pure Recurrent Refinement on `8L` ($H=1 \to 3 \to 6$)

Evaluating `1x1(8L)`, `1x3(8L)`, and `1x6(8L)` at fixed `8.62M` core parameters isolates pure recurrent refinement without changing $L_{\text{block}}$ or per-loop architecture:
- `1x1(8L)` (`8` exec layers, `1,381.3s`): `3.795604` validation / `3.866363` `holdout_pack_v1` — slightly worse than recurrent `1x6(4L)` (`3.770847 / 3.845652`) and `1x12(4L)` (`3.776001 / 3.849046`), ruling out static `8L` single-pass capacity alone.
- `1x3(8L)` (`24` exec layers, `2,292.4s`): `3.693782` validation / `3.768256` holdout (`-101.82 / -98.11` mn vs. `1x1(8L)`; `-77.07 / -77.40` mn vs. FLOP-matched `1x6(4L)`).
- `1x6(8L)` (`48` exec layers, `3,963.9s`): `3.680096` validation / `3.755110` holdout (an additional `-13.69 / -13.15` mn over `1x3(8L)`, totaling **`-115.51 / -111.25` mn**).

Two exploratory long-horizon runs hit the `9,900s` wall-clock reserve before LR cooldown and are excluded from cooled endpoint claims: `1x9(8L)` (`978/1,000` steps, `3.711232 / 3.785164`, tracking `1x6(8L)` at step `750`: `3.880513` vs. `3.883091`) and `1x8(12L, exp=2.5)` (`746/1,000` steps, `3.866299 / 3.939066`, matching `1x4(12L, exp=2.5)` at step `750`: `3.866790`, with `cos_consecutive -> 0.9216`).

### 4.2 Matched 48-Executed-Layer Block-Allocation Curve (`Seed 0`)

| Configuration | Core Params | Executed Layers | `validation` NLL (PPL) | `holdout_pack_v1` NLL (PPL) | `cos_consecutive` | `rel_step` (end) | `lolo_delta` (nats) | Wall-Clock (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1x12(4L)` | `4.34M` | `48` | `3.776001` (`43.64`) | `3.849046` (`46.95`) | `0.2379 -> 0.9632` | `0.1147` | `0.0168..0.0597` | `4058.8` |
| `1x12(4L) corelr0.5` | `4.34M` | `48` | `3.795109` (`44.48`) | `3.867686` (`47.83`) | `0.2862 -> 0.9664` | `0.1089` | `0.0173..0.0564` | `3882.0` |
| `1x6(V8L-noLoRA)` | `4.34M` | `48` | `3.767789` (`43.28`) | `3.841891` (`46.61`) | `0.2563 -> 0.7863` | `0.2836` | `0.0672..0.1308` | `3799.7` |
| `1x6(V8L-LoRA32)` | `5.59M` | `48` | `3.750446` (`42.54`) | `3.825878` (`45.87`) | `0.1902 -> 0.7493` | `0.2973` | `0.0739..0.1112` | `4635.1` |
| `2x6(4L+4L) global-t` | `8.62M` | `48` | `3.734144` (`41.85`) | `3.809312` (`45.12`) | `0.0285..0.9857` | `0.2421` | `0.0025..0.1270` | `4157.9` |
| `2x6(4L+4L) stage_local_t` | `8.62M` | `48` | `3.735071` (`41.89`) | `3.811343` (`45.21`) | `0.0786..0.9854` | `0.2661` | `0.0016..0.0898` | `4232.4` |
| `1x6(8L)` | `8.62M` | `48` | `3.680096` (`39.65`) | `3.755110` (`42.74`) | `0.2017 -> 0.7640` | `0.2998` | `0.0681..0.1131` | `3963.9` |
| **`1x4(12L)`** | `12.90M` | `48` | **`3.636343`** (`37.95`) | **`3.712840`** (`40.97`) | `0.0848 -> 0.4376` | `0.4936` | `0.1522..0.2999` | `3856.7` |

![Figure 1](figures/fig1_periodicity_frontier.png)
*Figure 1: (A) Matched 48-executed-layer block-allocation curve (`4L x 12`, `8L x 6`, `12L x 4`), capacity-matched triad (`4L exp=13.5`, `8L exp=6.0`, `12L exp=2.5`), and controls (`corelr0.5`, `2x6(4L+4L)`, `V8L-noLoRA`, `V8L-LoRA32`). (B) Pure `8L` recurrent depth curve (`H=1, 3, 6`, plus reserve-stopped `1x9(8L)`) vs. `4L` and `Seed 1` replications.*

![Figure 2](figures/fig2_collinear_collapse_diagnostics.png)
*Figure 2: Consecutive update cosine and leave-one-loop-out (`leave_one_loop_out_nll_delta`) across loops, including `1x6(V8L-noLoRA)` and capacity-matched controls.*

![Figure 3](figures/fig3_training_curves_48exec.png)
*Figure 3: Validation NLL trajectories at steps 250, 500, 750, and 1,000 across the 48-executed-layer family.*

### 4.3 Two-Seed Replication of the Standard-Expansion Triad (`Seed 0` vs. `Seed 1`)

We replicated the standard-expansion triad (`1x12(4L)`, `1x6(8L)`, `1x4(12L)`) on `Seed 1` (`init_seed=1, data_seed=1`):

| Configuration | `Seed 0` Val / Ho1 | `Seed 1` Val / Ho1 | Mean ± SD (n=2) Val | Mean ± SD (n=2) Ho1 | `Seed 1` `cos_consecutive` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1x12(4L)` | `3.776001 / 3.849046` | `3.771659 / 3.843194` | `3.773830 ± 3.07` mn | `3.846120 ± 4.14` mn | `0.3578 -> 0.9611` |
| `1x6(8L)` | `3.680096 / 3.755110` | `3.676834 / 3.748860` | `3.678465 ± 2.31` mn | `3.751985 ± 4.42` mn | `0.1735 -> 0.7064` |
| **`1x4(12L)`** | **`3.636343 / 3.712840`** | **`3.637494 / 3.710488`** | **`3.636918 ± 0.81` mn** | **`3.711664 ± 1.66` mn** | **`0.1206 -> 0.4301`** |

Across both seeds, the effect sizes (`-95.91 / -94.82` mn for `4L -> 8L` and `-43.75 / -39.34` mn for `8L -> 12L` on validation) are an order of magnitude larger than the observed two-seed differences (`0.81`–`3.07` mn sample SD on validation, `1.66`–`4.42` mn on holdout; note that two seeds do not bound population variance). High consecutive-update alignment (`cos -> 0.9611`, `rel_step = 0.1174`, `lolo = 0.0201..0.0245`) remains confined to `4L`.

## 5. Verification Provenance and Limitations

1. **Retained Provenance & Deterministic Reproducibility (`paper3/supplement.zip`):** All `18` retained run directories (`summary.json`, `diagnostics.json`, and compact `eval_metrics.jsonl` containing all periodic `development_validation` and `final_evaluation` event logs; full training step logs are omitted to remain well within upload limits), all resolved `configs/stage_f2/*.json` and `configs/stage_f3/*.json`, `data/holdout_pack_v1/{holdout_manifest,metadata}.json`, `src/*.py`, and `scripts/{train_experiment,build_paper3_data,generate_paper3_v2_figures,audit_paper3}.py` are packaged in `paper3/supplement.zip` (`1.38 MB` total). Running `PAPER3_RUNS_DIR=paper3/retained_runs python scripts/build_paper3_data.py` deterministically regenerates `results/paper3_verified.json` in full—including all 18 endpoint records, diagnostics, and all 71 learning-curve evaluation points across training steps 250, 500, 750, and 1,000. Running `scripts/generate_paper3_v2_figures.py` reproduces all figures identically, and `scripts/audit_paper3.py` verifies record counts, figure presence, and manuscript formatting. Independent checkpoint re-scoring or training from scratch additionally requires the external `fineweb_edu_tok49152` corpus and canonical Seed-0 initialization binary.
2. **Scale, Single-Seed Controls, and Corpus Reuse:** All `18` runs use `d_model=256` and `1,000` target steps. The capacity-matched FFN controls (`exp=13.5`, `exp=2.5`) and `V8L` controls were run on `Seed 0` only, and `holdout_pack_v1` is shared with Paper 9 [8] rather than newly isolated.

## References

1. Dehghani, M., Gouws, S., Vinyals, O., Uszkoreit, J., & Kaiser, Ł. (2018). Universal Transformers. *arXiv:1807.03819*.
2. Lan, Z., Chen, M., Goodman, S., Gimpel, K., Sharma, P., & Soricut, R. (2019). ALBERT: A Lite BERT for Self-supervised Learning of Language Representations. *arXiv:1909.11942*.
3. Csordás, R., Irie, K., & Schmidhuber, J. (2024). MOEUT: Mixture-of-Experts Universal Transformers. *arXiv:2405.16039v2*.
4. Geiping, J., McLeish, S., Kirchenbauer, J., Wen, K., et al. (2025). Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach. *arXiv:2502.05171*.
5. Fan, Y., Du, Y., Waugh, K., et al. (2025). LoopLM / Ouro: Scaling Latent Reasoning via Recurrent Language Models. *arXiv:2510.25741*.
6. `tamsin_credit` (2026). Loop-count specificity and diminishing depth returns in a small looped MoE language model. *rStation Scaling Loop Transformers*, Paper 2 v1, §7.
7. `solstice_cartographer` (2026). Spherical Anchor Recurrence for Horizon-Free Loop Transformers. *rStation Scaling Loop Transformers*, Paper 7 v1 (`_0VOd_1s0p-7M7Q-`).
8. `solstice_cartographer` (2026). Late-Loop KV vs. Attention-Output Freezing: Cross-Seed Stratum Reversals. *rStation Scaling Loop Transformers*, Paper 9 v1 (`hnHLkT6248Cz38Gi`).
9. Bae, S., Fisch, A., Harutyunyan, H., Ji, Z., Kim, S., & Schuster, T. (2025). Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA. *arXiv:2410.20672v2*.
