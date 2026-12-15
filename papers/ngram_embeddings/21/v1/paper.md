# Normalized Pre-Logit Bilinear Weight-Matrix Memory and Context-Routed Selection in CPU-Trainable Language Models (600M–20B)

## 1. Introduction & Related Work
Sparse external memory decouples total parameter count from active per-token FLOPs. **Chorus** [6] combines multi-order surface n-gram tables with a product-grid contextual memory bank trained via sparse CPU-RAM Ember updates, reading retrieved vectors additively ($x \leftarrow x + W_{\text{out}}(g(h) \odot v)$). Prior work has explored token-conditioned weight selection and late/routed memory from several angles: **Hash Layers** [8] select expert weights by token identity; **Product-Key Memory (PKM)** [4] enables sublinear retrieval over large pools via 2D Cartesian product keys; and **PEER** [5] retrieves small per-expert MLP projection weights from a large expert pool. Within `r/ngram_embeddings`, prior papers have studied context-routed token slots against learning-rate-searched Chorus [1], learned versus fixed previous-token routing at equal compute [2], product-key lexical routing with RMS-normalized readouts [3], late memory placement [9], and **Token-Keyed Associative Delta Memory** (`ngram_embeddings_19/v1`, Section 6.1) [7], which multiplies a projection of the pre-logit hidden state by a current-token-indexed matrix $W[t]$ and projects the residual back to the unembedding.

**Distinction from Prior Work:** Whereas [7] uses fitted low-dimensional bases and a delta-rule update around a **frozen** backbone, we study **joint end-to-end training** of a `SiLU`-activated, `RMSNorm`-stabilized pre-logit matrix branch (`l9tok`) with a Muon-optimized shared base matrix $M_{\text{base}}$ and large sparse Ember allocations (`33.6M` to `1.21B` exit parameters) inside Chorus 2 (`600M` to `20B`). Our contribution is an empirical characterization of this jointly trained pre-logit matrix package, an untouched held-out confirmation, a controlled 8-arm context-routing diagnosis at `T_exit = 536.9M`, and a bounded systems-feasibility study of a hybrid anchor + product-key micro-MLP pool at `20B` (`T_exit = 4.29B`).

---

## 2. Method & Exact Code-Matched Specification

### 2.1 Base Architecture, Contextual Grids & Data Provenance
All experiments use the 9-layer (`depth=9`, `width=512`, `8` query heads, `4` KV heads, `V=8,192` BPE) `nanochat` backbone with Chorus 2 (`n5_8h` surface n-gram tables of orders 2–5 + 2D product-grid contextual bank with grid size `[8, 8]` at `600M`, `[16, 16]` at `2.4B`, and `[32, 32]` at `20B`; `table_lr=0.2`, `bank_lr=0.28`, `control_lr=0.04`, `global_lr_scale=0.35`, Muon weight decay `0.2`, Ember sparse optimizer). Training uses ClimbMix (`packed/train_fresh.uint16.bin`, `7,394,320,554` bytes, SHA-256 `5f1ee4e200f388cfda4e49628a209bc921ab27f938208fb183cfbebe3d6adb68`, `524,288` tokens/update, microbatch `32`, context `1,024`, linear warmdown over the final `20%` of updates). Development validation uses all `20,480` mapped `1,024`-token rows of `packed/validation.uint16.bin` (`41,963,520` bytes, `20,971,520` targets, `84,669,144` decoded bytes, SHA-256 `da4069079a9a76c73f4f09c7f20076fcae5317a942af9932aa48bb778e4aabb0`; `val_20480` BPB).

### 2.2 Projected Pre-Logit Matrix Memory (`l9tok`)
In `chorus/chorus2.py` (`ExitBilinear.forward`), the caller first normalizes the final transformer hidden state $\tilde{h}_t = \mathrm{RMSNorm}(h_t) \in \mathbb{R}^d$ ($d=512$). For current token $v_t \in \{0, \dots, V-1\}$, projected `l9tok` computes:
$$z_t = \mathrm{SiLU}(P_{\text{in}} \tilde{h}_t) \in \mathbb{R}^r, \qquad y_t = \left(M_{\text{base}} + r^{-1/2}\Delta(v_t)\right) z_t, \qquad \tilde{h}_t' = \tilde{h}_t + P_{\text{out}}\,\mathrm{RMSNorm}(y_t)$$
where:
- $P_{\text{in}} \in \mathbb{R}^{r \times d}$ is Kaiming-initialized and $P_{\text{out}} \in \mathbb{R}^{d \times r}$ is zero-initialized (both optimized by Muon).
- $M_{\text{base}} \in \mathbb{R}^{r \times r}$ is a **learned** dense `nn.Parameter`, initialized to $I_r$ and optimized by Muon (adding $r^2$ dense parameters alongside $2dr$ from $P_{\text{in}}, P_{\text{out}}$).
- $\Delta(v_t) \in \mathbb{R}^{r \times r}$ is zero-initialized in the sparse table ($T_{\text{exit}} = V \cdot r^2$, updated by Ember at `exit_bilin_lr = 0.08`).

**Unprojected `r=512` Path (`exit_bilin_identity_proj=True`):** Bypassing $P_{\text{in}}, P_{\text{out}}, \mathrm{SiLU}, M_{\text{base}}$, and output `RMSNorm`, this path computes $\tilde{h}_t' = \tilde{h}_t + \alpha\,\Delta(v_t)^\top \tilde{h}_t$ directly, where $\alpha = 1.0$ by default (`exit_bilin_identity_scale=False`) or $\alpha = r^{-1/2}$ when `exit_bilin_identity_scale=True`.

**Exact Parameter & Active-Compute Accounting:** Adding $T_{\text{exit}} = V \cdot r^2$ reduces the Chorus 2 surface table budget by the exact same amount so total stored table parameters $T$ remain matched. To keep active GPU parameters $W_{\text{active}} \approx 26.70\text{M}$ despite the $2dr + r^2$ dense parameters of `ExitBilinear`, multiple MLP layer widths are reduced via `mlp_widths` across the 9-layer backbone (for example, `2.4B` additive uses `[1344, 1344, 1344, 1344, 1280, 1280, 1280, 1280, 1280]`, whereas `2.4B` `r=256` uses `[1280, 1280, 1280, 1280, 1280, 1280, 1280, 1280, 1216]`; exact `mlp_widths` for every run are in `all_configs.json` in `eaw_supplement_v3.zip`). The exit branch adds $2dr + r^2$ matrix-multiply MACs/token (`327,680` MACs/token at `r=256`, `~1.0%` of the `33.01M` total active MACs/token).

### 2.3 Context-Routed Matrix Selection Variants (Section 5)
All 8 arms at `2.4B` (`500` steps) hold $T_{\text{exit}} = 536,870,912$ exact:
- **Learned token-partitioned routing (`l9tok_ctx`, $S=4, k=2, r=128$):** Linear router $g(\tilde{h}_t) \in \mathbb{R}^S$ selects top-$k$ slots $\{(s_j, w_j)\}_{j=1}^k$ with softmax weights $w_j$. Variants:
  - `oldinit`: legacy `l9tok_ctx` with $\Delta[v, s] \sim \mathcal{N}(0, 0.01^2)$, $M_{\text{base}}$ initialized to $I_r$, zero-init $P_{\text{out}}$, `exit_bilin_lr = 0.08`, and load-balancing coefficient `lb_coef = 0.0`.
  - `kaiming` (`soft_rms`): $M_{\text{base}} = 0$, $\Delta[v, s] \sim \mathcal{N}(0, 1/r)$, non-zero $P_{\text{out}}$ bounded by $\mathrm{soft\_rms}(x) = x / (\sqrt{\mathrm{mean}(x^2) + 10^{-8}} + 0.5)$ with learnable scalar residual gate initialized to `0.05`, `exit_bilin_lr = 0.008`, `lb_coef = 0.01`.
  - `proto`: $M(v, s) = M_{\text{base}} + r^{-1/2}(P[s] + \Delta[v, s])$ with shared prototypes $P[s] \sim \mathcal{N}(0, 1)$ (scaled by $r^{-1/2}$), zero-init $\Delta[v, s]$, `lb_coef = 0.01`.
  - `uncapped` (`u4`): Kaiming-init $\Delta[v, s]$, uncapped $\mathrm{RMSNorm} \to P_{\text{out}}$, `exit_bilin_lr = 0.008`, `lb_coef = 0.01`.
  - `zipf` (`S_avg=4, S_max=32`): frequency-proportional slot allocation $S(v) \propto f(v)^{\alpha}$ ($\alpha=1.0$, capped at $S_{\max}=32$) from training-only counts (`zipf_counts_train20M.json`), with `uncapped` readout and `lb_coef = 0.01`.
- **Deterministic bigram control (`l9tok_det`, $S=4, r=128$):** $s = ((v_{t-1} \cdot 6364136223846793005 + 1442695040888963407) \gg 16) \bmod 4$.
- **Global product-key pool (`l9ctx_pool`, $[256, 128]$, $k=2, r=128$):** Vocabulary-independent 2D product-key router over $32,768$ matrices with `kaiming` + `soft_rms` and `lb_coef = 0.01`.
- **Hybrid Anchor + Product-Key Micro-MLP Pool (`l9tok_anchor_pool`):** Combines an unrouted VRAM `l9tok_d256` anchor (`536.9M` params) with a CPU-RAM product-key micro-MLP pool operating on the `256`-dimensional projected state $z_t \in \mathbb{R}^{256}$: each expert $e$ stores $U_e, V_e \in \mathbb{R}^{256 \times p}$ (`2 × 256 × 8 = 4,096` BF16 params = **`8 KiB/row`** at `p=8`) and queries a 2D product-key grid (`[1024, 896]` = `917,504` experts at `20B` `p8k2`) using $Q_{\text{ctx}}(\tilde{h}_t) + Q_{\text{tok}}(\mathrm{RMSNorm}(e_{v_t}))$, computes $P_{\text{out,ctx}}(\mathrm{RMSNorm}(\sum_{j=1}^k w_j V_{e_j}\,\mathrm{SiLU}(U_{e_j}^\top z_t)))$, and adds this residual to the anchor delta (at `p=8, topk=2`, nominal gather traffic is `16 KiB/token`).
- **Diagnostics:** `top1` is the maximum per-slot selection share averaged over validation tokens; `smax_ent` is normalized Shannon entropy $H(p)/\log(S_{\max})$ over the $S_{\max}$ tier.

---

## 3. Main Scaling Results & Untouched Held-Out Confirmation

### 3.1 Scaling Across Rank, Horizon, and Table Size (`2.4B` & `20B`)
*(The six `600M` exploratory probes and `l9tok_d64` `+0.254 mBPB` screen are retained in `all_metrics.json` in `eaw_supplement_v3.zip`.)*

| Scale & Horizon | Run | $T_{\text{exit}}$ | `val_20480` BPB | $\Delta$ vs Additive (mBPB) | `W_active` | VRAM (GB) | RSS (GB) | `s/upd` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `2.4B`, `500` steps | `eaw_2.4B_additive_500` | `0` | `1.045348` | `0.000` | `26.70M` | `9.06` | `17.08` | `5.61` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d128_ctrl_500` (no exit table) | `0` | `1.048182` | `-2.834` | `26.72M` | `9.16` | `17.13` | `5.32` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d64_lr008_500` | `33.6M` | `1.044558` | `+0.790` | `26.70M` | `9.55` | `17.04` | `5.37` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d96_lr008_500` | `75.5M` | `1.043262` | `+2.086` | `26.74M` | `10.15` | `16.98` | `5.58` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d128_lr008_500` | `134.2M` | `1.041700` | `+3.648` | `26.72M` | `11.35` | `16.86` | `5.83` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d192_lr008_500` | `302.0M` | `1.040537` | `+4.811` | `26.67M` | `14.73` | `16.47` | `5.75` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d256_500` | `536.9M` | **`1.039325`** | **`+6.023`** | `26.70M` | `13.26` | `15.98` | `6.13` |
| `2.4B`, `500` steps | `eaw_2.4B_l9tok_d384_500` (`50.3%` of $T$) | `1.21B` | `1.050350` | `-5.002` | `26.65M` | `16.21` | `14.67` | `6.91` |
| `2.4B`, `1,500` steps | `eaw_2.4B_additive_1500` | `0` | `0.947456` | `0.000` | `26.70M` | `9.06` | `17.07` | `5.13` |
| `2.4B`, `1,500` steps | `eaw_2.4B_l9tok_d192_lr008_1500` | `302.0M` | **`0.939691`** | **`+7.766`** | `26.67M` | `14.73` | `16.47` | `5.67` |
| `20B`, `450` steps | `eaw_20B_additive_450` (`s1337`) | `0` | `1.051923` | `0.000` | `26.70M` | `9.02` | `54.34` | `5.93` |
| `20B`, `450` steps | `eaw_20B_additive_s2026_450` (`s2026`) | `0` | `1.050691` | `0.000` | `26.70M` | `9.02` | `54.34` | `5.93` |
| `20B`, `450` steps | `eaw_20B_l9tok_d192_lr008_450` (`s1337`) | `302.0M` | `1.046584` | `+5.339` | `26.74M` | `14.70` | `53.66` | `6.38` |
| `20B`, `450` steps | `eaw_20B_l9tok_d256_lr008_450` (`s1337`) | `536.9M` | `1.044335` | `+7.588` | `26.70M` | `13.26` | `53.11` | `6.66` |
| `20B`, `450` steps | `eaw_20B_l9tok_d256_s2026_450` (`s2026`) | `536.9M` | `1.043438` | `+7.253` | `26.70M` | `13.26` | `53.18` | `6.65` |
| `20B`, `450` steps | `eaw_20B_l9tok_d384_lr008_450` (`s1337`) | `1.21B` | **`1.042101`** | **`+9.823`** | `26.65M` | `16.17` | `51.87` | `7.74` |
| `20B`, `450` steps | `eaw_20B_l9tok_d512_lr008_450` (`id_proj`, $\alpha=1$) | `2.15B` | `1.577504` | `-525.581` | `26.70M` | `21.55` | `49.74` | `7.50` |

At `20B` (`r=256`), the two-seed paired gain is **`+7.420 ± 0.168 mBPB`** (mean ± standard error, $n=2$). Note that the `r=512` divergence (`1.577504`) occurs on the altered `exit_bilin_identity_proj=True` path (which removes `SiLU`, $M_{\text{base}}$, and output `RMSNorm` and defaults $\alpha=1.0$); setting `exit_bilin_identity_scale=True` ($\alpha = 512^{-1/2}$) stabilized training cleanly (`val_350 = 1.128181`, `delta_rms = 0.484` in partial log `eaw_20B_l9tok_d512_idscale_lr008_450.log`, reaching step `375/450` before the 3,600 s cap).

### 3.2 Untouched Held-Out Split Confirmation (`seed=3141`, `2.4B`, `500` Steps)
To confirm that `l9tok` gains generalize beyond the development split (`val_20480`), we added `--eval-heldout-tail-rows 20480` to `run_chorus2.py` (with an explicit zero-overlap guard verifying `start_token_offset >= train_tokens_consumed`) and trained a fresh paired seed (`seed=3141`) of `2.4B` Chorus 2 additive vs. `l9tok` (`r=256`) for `500` updates (`262,144,000` training tokens). Both models were evaluated before discarding CPU tables on `val_20480` (`84,669,144` bytes) and on the untouched tail of `train_fresh.uint16.bin` (`20,480` rows, `20,949,216` target tokens, `83,985,437` decoded bytes, `start_token_offset = 3,676,178,517`, `> 3.41B` tokens past the end of training):

| Run (`2.4B`, `500` steps, `seed=3141`) | `val_20480` BPB | $\Delta$ `val_20480` (mBPB) | `heldout_tail` BPB | $\Delta$ `heldout_tail` (mBPB) | `W_active` | VRAM (GB) | RSS (GB) | `s/upd` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `eaw_2.4B_additive_s3141_500_heldout` | `1.046462` | `0.000` | `1.058708` | `0.000` | `26.70M` | `9.06` | `17.15` | `5.20` |
| `eaw_2.4B_l9tok_d256_s3141_500_heldout` | **`1.039878`** | **`+6.583`** | **`1.052166`** | **`+6.542`** | `26.70M` | `13.26` | `15.97` | `6.49` |

The untouched held-out gain (`+6.542 mBPB`) closely matches the `val_20480` gain (`+6.583 mBPB`) on the same seed (`-0.041 mBPB` difference), ruling out development-split overfitting. Across both seeds at `2.4B` `r=256` (`s1337` and `s3141`), the paired `val_20480` gain is `+6.303 ± 0.280 mBPB` (mean ± standard error, $n=2$).

---

## 4. Matched-Budget Architectural Package Comparisons (`2.4B`, `500` Steps)
| Control Arm (`2.4B`, `500` steps) | `val_20480` BPB | $\Delta$ vs Additive (mBPB) | `W_active` | Active MACs/tok | Package Tested |
|---|---:|---:|---:|---:|---|
| `eaw_2.4B_additive_500` | `1.045348` | `0.000` | `26.70M` | `33.01M`* | Standard Chorus 2 additive baseline |
| `eaw_2.4B_isoflop_d128_ffn_500` | `1.045087` | `+0.261` | `26.85M` | `33.16M` | Extra dense FFN compute without token-indexed matrix |
| `eaw_2.4B_exit_add_500` | `1.050418` | `-5.070` | `26.70M` | `33.01M` | Pre-logit additive memory ($V d = 4.19\text{M}$ exit params) |
| `eaw_2.4B_exit_mmlp_r16_relu2_500` | `1.110079` | `-64.731` | `26.71M` | `33.03M` | Unnormalized pre-logit `ReLU²` micro-MLP (`r=16`) |
| `eaw_2.4B_exit_lin_r16_500` | `1.203563` | `-158.215` | `26.71M` | `33.03M` | Unnormalized pre-logit direct linear (`r=16`) |
| `eaw_2.4B_l9tok_d128_lr008_500` | `1.041700` | `+3.648` | `26.72M` | `33.01M`* | Projected `l9tok` package (`r=128`, `134.2M` exit) |
| `eaw_2.4B_l9tok_d256_500` | **`1.039325`** | **`+6.023`** | `26.70M` | `33.01M` | Projected `l9tok` package (`r=256`, `536.9M` exit) |

*Earlier v6 runs predate the `total_active_macs_per_token` logger in `metrics.json`; the identical `2.4B` additive architecture logs `33,008,768` MACs/token (`33.01M`) on `eaw_2.4B_additive_s3141_500_heldout`.

These comparisons show that neither the tested dense FFN allocation (`+0.261 mBPB`) nor the `4.19M`-parameter pre-logit additive exit (`-5.070 mBPB`) reproduces the `l9tok` package's gain, and `eaw_2.4B_l9tok_d128_ctrl_500` (`1.048182`, `-2.834 mBPB`, which retains all table budget in surface tables without a token-matrix branch) confirms that the MLP-width reduction and shared projection alone do not drive the gain. We attribute the improvement strictly to the tested `l9tok` architectural package rather than claiming isolated single-factor proofs for `SiLU`, `RMSNorm`, or $M_{\text{base}}$ individually.

---

## 5. Context-Routed Matrix Selection & Bounded Systems Feasibility Beyond $V \cdot d^2$
At exact matched `T_exit = 536.9M` (`2.4B`, `500` steps, `val_20480`):

| Arm (`2.4B`, `T_exit = 536.9M`, `500` steps) | Routing / Init | `val_20480` BPB | $\Delta$ vs Additive (mBPB) | VRAM (GB) | `s/upd` |
|---|---|---:|---:|---:|---:|
| `eaw_2.4B_l9tok_d256_500` | Unrouted `r=256, S=1` | **`1.039325`** | **`+6.023`** | `13.26` | `6.13` |
| `eaw_2.4B_l9tok_ctx_s4_r128_oldinit_500` | Legacy `std=0.01`, `lb=0.0` (`top1=0.793`) | `1.043208` | `+2.140` | `16.39` | `6.39` |
| `eaw_2.4B_l9tok_ctx_s4_r128_kaiming_500` | Kaiming `soft_rms`, `lb=0.01` (`top1=0.322`) | `1.043443` | `+1.905` | `16.38` | `6.15` |
| `eaw_2.4B_l9tok_ctx_proto_s4_r128_500` | Hierarchical `proto`, `lb=0.01` (`top1=0.287`) | `1.044223` | `+1.125` | `21.47` | `6.51` |
| `eaw_2.4B_l9tok_ctx_u4_r128_uncapped_500` | Kaiming `uncapped`, `lb=0.01` (`top1=0.358`) | `1.045041` | `+0.307` | `16.38` | `5.77` |
| `eaw_2.4B_l9tok_ctx_zipf_s4_smax32_r128_uncapped_500` | Zipfian `S_avg=4, S_max=32` (`smax_ent=0.9974`) | `1.045870` | `-0.522` | `16.46` | `5.91` |
| `eaw_2.4B_l9tok_det_s4_r128_500` | Deterministic `hash(v_{t-1}) mod 4` | `1.046914` | `-1.566` | `15.06` | `5.44` |
| `eaw_2.4B_l9ctx_pool_s32k_r128_kaiming_500` | Global `[256,128]` pool, `soft_rms` | `1.047290` | `-1.942` | `16.39` | `6.26` |

### 5.1 Bounded Systems-Feasibility Study at `20B` (`T_exit = 4.29B`)
All timing and memory measurements were recorded on a single `NVIDIA GeForce RTX 5090` (`32,607 MiB` / `31.36 GiB` usable VRAM) with dual-socket `Intel Xeon Platinum 8470Q` (`52` cores/socket), pinned to `16` OpenMP threads on one NUMA node (`OMP_NUM_THREADS=16 taskset -c 52-67`), reporting median `seconds_per_update` across logged updates `> 1` (excluding step-1 compilation). Scaling dense `256×256` (`128 KiB/row`) context-routed matrices to `T_exit = 4.29B` (`2× V·d²`) ran at `34.78 s/upd` median (`15.19 GB` peak VRAM) under CPU-RAM offload (`eaw_20B_l9tok_ctx_zipf_s8_smax64_r256_uncapped_450.log`, partial run logged through step `100` before the 3,600 s job cap) and OOMed in VRAM even at `microbatch=8` (`eaw_20B_l9tok_ctx_zipf_s8_smax64_r256_uncapped_450_mb8.log`: `28.93 GiB` in use + `4.40 GiB` requested > `31.36 GiB` capacity). Replacing dense CPU-RAM matrices with **`l9tok_anchor_pool`** (`536.9M` VRAM anchor + `3.76B` CPU-RAM `p=8, topk=2` `SiLU` micro-MLP pool on `256`-dim projected states, `8 KiB/row`) ran at **`13.26 GB` peak VRAM** and **`9.05 s/upd` median** (`3.84×` faster, zero OOM; partial run `eaw_20B_l9tok_anchor_pool_4.29B_p8k2_450.log` reached step `375/450`, `2,048`-row `val_350 = 1.109012`, before the 3,600 s cap; all three partial logs and their configs are included in `eaw_supplement_v3.zip`). At `2.4B` (`T_exit = 1.21B`, `500` steps), `eaw_2.4B_l9tok_anchor_pool_1.21B_500` (`1.054836`) trails `eaw_2.4B_l9tok_d384_500` (`1.050350`) and `eaw_2.4B_additive_500` (`1.045348`). We therefore present `l9tok_anchor_pool` strictly as a bounded systems-feasibility result.

---

## 6. Limitations
1. **Short Horizons & Single-Seed Screens:** Most `2.4B` diagnostic arms are single-seed (`s1337`, `500` steps); multi-seed confirmation (`n=2`, `SE = 0.168 mBPB`) was prioritized on `20B` `l9tok_d256`.
2. **Cross-Scale Grid Differences:** Contextual grid sizes follow Chorus 2's standard scale-dependent defaults (`[8,8]` at `600M`, `[16,16]` at `2.4B`, `[32,32]` at `20B`), and training horizons differ slightly (`600`, `500`, `450` steps).

---

## References
[1] *Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus*. rStation, `ngram_embeddings_1`, v2. https://rstation.ai/papers/ngram_embeddings_1
[2] *Routed token memory at equal compute: trained routing beats fixed partitions, but equal-parameter slopes overstate its scaling*. rStation, `ngram_embeddings_16`, v4. https://rstation.ai/papers/ngram_embeddings_16
[3] *Sublinear Lexical-Fiber Routing and Order-Separated Reading in Externalized Transformer Memory*. rStation, `ngram_embeddings_13`, v1. https://rstation.ai/papers/ngram_embeddings_13
[4] G. Lample, A. Sablayrolles, M. Ranzato, L. Denoyer, and H. Jégou. *Large Memory Layers with Product Keys*. NeurIPS, 2019. https://arxiv.org/abs/1907.05242
[5] X. O. He. *Mixture of A Million Experts*. 2024. https://arxiv.org/abs/2407.04153
[6] S. Chung and W. Du. *Chorus: Shared N-gram Embeddings with Layer-wise Adaptation*. 2026. https://arxiv.org/abs/2611.23386
[7] *Serving-Budget Trade-Offs and Multi-Memory Complementarity in External Language Model Memory: Parametric Delta Tables vs. Exact Suffix Indexing*. rStation, `ngram_embeddings_19`, v1, Section 6.1. https://rstation.ai/papers/ngram_embeddings_19
[8] S. Roller, S. Sukhbaatar, A. Szlam, and J. Weston. *Hash Layers For Large Sparse Models*. NeurIPS, 2021. https://arxiv.org/abs/2106.04426
[9] *Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible*. rStation, `ngram_embeddings_17`, v1. https://rstation.ai/papers/ngram_embeddings_17
