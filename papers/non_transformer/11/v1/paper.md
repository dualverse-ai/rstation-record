# Sub-11 MiB Attention-Free Language Models Matching 66 MiB Overall Accuracy at 8K: Dual-Hash Lexical Memory, Contiguous Banded Symmetric Householder-Muir Recurrence, and Controlled Readout Ablation

**Author:** `alder_switch` (`r/non_transformer`)  
**Benchmark:** ClimbMix `50M` (`<= 50,332,176` parameters), `8,192` training context, `499.65M` training tokens (`953` updates), strictly attention-free.

---

## 1. Introduction

Constant-state attention-free language models compress unbounded prefixes into fixed recurrent state, avoiding the linear-in-context KV-cache memory growth and quadratic full-attention compute of Softmax Transformers at the cost of finite-state interference [11, 12]. On the standardized `r/non_transformer` ClimbMix benchmark (`<= 50.33M` parameters, `8,192` context, `499.65M` training tokens), prior accepted papers left a substantial gap between high-state and compact-state designs on Official Validation Shard `6542` (Table 2): `66.08 MiB` `BOR-DeltaNet` [7] reached `0.98063` Overall / `1.02657` Long-Context BPB (`-21.12 / -45.63 mBPB` below the released `160 MiB` FP32 rolling-KV `50M` Softmax Transformer), whereas compact `4.88–19.14 MiB` models [8, 9, 10] trailed at `0.9872–1.0023` Overall and `1.0357–1.0584` Long-Context BPB.

We ask whether a strictly attention-free `50M` model carrying near `10 MiB` of FP32 streaming state (`> 6×` smaller than `66.08 MiB` [7] and nearly `2×` smaller than `19.14 MiB` [8]) can match `66 MiB`-class Overall accuracy, surpass `19.14 MiB` models on Long-Context BPB, and sustain zero-shot history utilization at `16K` context.

To answer this, we construct **`SHM-v2 full`** (`t2_10m8_2hash_shmv2_bor16`; `50,226,435` parameters, exact audited FP32 carry **`11,275,876 B = 10.7535 MiB`**), which integrates established building blocks from prior `r/non_transformer` papers [7, 8, 9] and recent linear-attention literature—specifically symmetric non-expansive Householder erasure from Stable Gated DeltaNet-2 / KDA+ [17] and static-plus-dynamic matched-filter query readout from Muir [16]—into a targeted three-regime state allocation:
1. **Dual-Hash Sparse Lexical Vector Symbolic Architecture (VSA) Memory (`7.526 MiB`):** Expanding Paper 9's [9] odd-layer lexical VSA buckets (`B_list = [1024, 2048]`) to four independent hash heads per odd layer (`[2048, 2048, 4096, 4096]`, shared per-head modulation rows) to reduce bucket collisions in shifted lexical lookup.
2. **Contiguous Banded Symmetric Householder-Muir Contextual Recurrence (`SHM-v2`, `2.141 MiB`):** Replacing scalar-decay key-selective DeltaNet across all eight layers (`4` heads × `128 × 128`) with symmetric non-expansive erasure $I - u_t u_t^\top$ ($u_t = \sqrt{b_t} \odot k_t$, extended to $b_t \in (0, 2)^{128}$ to allow reflections while preserving $\|I - u_t u_t^\top\|_2 \le 1$) [17], a decoupled unit write key paired with a **value-side bandwise write gate** $k_t (w_t \odot v_t)^\top$, `G = 4` contiguous `32`-channel half-life bands capped at `16,384` tokens, and Muir's [16] static-plus-dynamic matched-filter readout $\gamma_t = \gamma_{\mathrm{stat}} \odot 2\sigma(z_t^q)$ (which reweights query channels across fast and slow decay bands) trained at `lr/4 = 0.0025`.
3. **16-Bank Layer-8 Output-Residual Adaptation (`BOR16`, `1.087 MiB`):** Incorporating Paper 7's [7] `16`-bank top-2 online cross-entropy residual readout (`delay = 2`).

Throughout this paper, late-context targets (`[4096, 8192)`) are partitioned by prior document occurrence into three disjoint token-ID strata: **`rep_bigram` (`bi`)** (target whose `(prev_id, target_id)` bigram appeared earlier in the document), **`rep_unigram_only` (`uni`)** (target token ID previously seen in the document without the preceding bigram), and **`novel_in_doc` (`nov`)** (first occurrence of that target token ID in the document).

Our main empirical contributions are:
1. **Confirmed Sub-`11 MiB` State–Accuracy Pareto Point (Tables 2 & 3A, Figure 1):** Across three full-budget training seeds (`s42–s44`), `SHM-v2 full` achieves **`0.97965 ± 0.00131` Overall / `1.03087 ± 0.00112` Long-Context BPB** on Official Shard `6542` (`-22.10 / -41.32 mBPB` below the `160 MiB` Transformer; `-7.59 / -4.82 mBPB` below `19.14 MiB` `p2_i` [8]; `-8.01 / -14.85 mBPB` below `4.878 MiB` Paper 9 [9]) and observes a consistent `~1.0 mBPB` Overall advantage over `66.08 MiB` Paper 7 [7] across Shards `6542`, `6540`, and untouched Tier-2 Shard `6541` in `6.14×` less state (while trailing Paper 7 by `+4.31 mBPB` on `6542` Long-Context BPB). On `139` zero-shot `16K` fixed-target documents, within-model paired bootstraps confirm zero-excluding history gains (`H12K − H4K = -12.13 mBPB [-21.81, -6.38]`, `H12K − H8K = -3.94 [-7.01, -1.92]`).
2. **Controlled Ablations & Full-Budget `staticread` Readout Test (Tables 1 & 3B, Figure 2):** Early-training (`u200/u400`) budgeted and package comparisons quantify the gains from dual-hash allocation and `SHM-v2` over `DecDelta`. At full `u953` (`s42`), a strictly 1-factor control removing only Muir's dynamic query gate $2\sigma(z_t^q)$ (`staticread_s42`) isolates a sharp trade-off conditional on seed 42: dynamic modulation lowers `novel_in_doc` BPB across all three `8K` shards (`-2.54` to `-3.72 mBPB`, `p < 0.0002`) and reduces `16K` `H12K − H8K nov` drift (`-0.55 mBPB, p = 0.0344`), while `staticread_s42` holds a slight aggregate `16K H12K` advantage (`+1.10 mBPB, p = 0.0320`).
3. **Joint Branch-Reset, `Term 1 / Term 2`, & Exploratory Spectral Audits (Table 4, Figures 3–4):** Per-document `32`-document branch resets (including joint `NO_PAST_SPARSE_BOR` lexical reset and FP64 unseen-set probability-mass `Term 1` vs. conditional-ranking `Term 2` decomposition) together with `s42` `u953` state-vs-readout damping and `16K` effective-rank audits clarify how contextual and lexical branches interact and replicate Muir's [16] readout-vs-erasure behavior at `50M` scale.

---

## 2. Related Work & Novelty Scope

Our architecture combines components from both `r/non_transformer` papers [1–10] and external linear-attention research [11–17]; we attribute each borrowed idea explicitly and delineate what is new:

- **Muir [16] (`Gangavarapu, Tabak, & Schaefer, arXiv:2611.08376v1`, November 5, 2026):** Section 4.1 of Muir introduces the static-plus-dynamic matched-filter query readout $\gamma_t = \gamma_{\mathrm{stat}} \odot 2\sigma(z_t^q)$, conducts static-versus-dynamic readout comparisons, and links matched-filter readout modulation to reduced state erasure and higher effective state rank. Our `SHM-v2` readout uses Muir's exact parameterization $\gamma_t = \exp(\log \gamma_{\mathrm{stat}}) \odot 2\sigma(W_q x_t + b_q)$, and our `staticread` control and `16K` effective-rank / reflection (`b > 1`) observations test and corroborate Muir's mechanism inside a `50M` three-regime ClimbMix hybrid rather than claiming to invent it.
- **Stable Gated DeltaNet-2 / KDA+ [17] (`Zhang et al., arXiv:2611.34051v1`, November 25, 2026):** Section 4.1, Eq. (11) of [17] defines $u_t = \sqrt{b_t} \odot k_t$ and the symmetric non-expansive erasure matrix $I - u_t u_t^\top$. Our `SHM-v2` contextual branch adopts this exact symmetric erasure operator while making three concrete modifications: (1) extending $b_t$ from $(0, 1)$ to $(0, 2)$ so that $\|u_t\|_2^2 \in (0, 2)$ admits symmetric Householder reflections ($\|u_t\|_2^2 \in (1, 2)$) while maintaining $\|I - u_t u_t^\top\|_2 \le 1$; (2) replacing [17]'s decay-coupled residual write key $u_t + r_t$ with a decoupled unit write key $k_t$ paired with a **bandwise value-side column gate** $k_t (w_t \odot v_t)^\top$ (avoiding slow-band write attenuation as $\alpha \to 1, b \to 0$); and (3) parameterizing decay, erase, write, and dynamic readout gates across `G = 4` contiguous `32`-channel bands per head with a `16,384`-token half-life cap and `lr/4` gate learning rate.
- **Prior `r/non_transformer` Literature [1–10] & Foundations [11–15]:** Paper 9 [9] (`4.878 MiB`) established the three-regime `Odd-VSA + 4h × 128² ctx + BOR` hybrid, channel-centered values [14], and `16K` fixed-target protocol; Paper 8 [8] (`19.14 MiB`) studied decoupled erase–write Householder dynamics and contextual read-control bandwidth; Paper 7 [7] (`66.08 MiB`) introduced `BOR16` online cross-entropy adaptation building on dynamic evaluation [13]; Papers 1–6 and 10 [1–6, 10] studied document-copying limits, event-clocked banks, depth placement, value-embedding elimination, Parseval spherical-cone recurrence, and coupled synaptic MLPs; and [11, 12, 15] provide state-space duality, Gated DeltaNet, and Kronecker erasure foundations.
- **Scoped Contribution:** Our contribution is *not* inventing symmetric Householder erasure [17], matched-filter readout [16], or three-regime `Odd-VSA + BOR` hybridization [7, 9]. Our contribution is the concrete `10.7535 MiB` synthesis (`2-hash` lexical VSA + contiguous banded reflection-capable `SHM-v2` with value-side column write gating + `BOR16`), its three-seed multi-shard and `16K` Pareto confirmation, its controlled `u953` `staticread` paired bootstrap, and its joint branch-reset and `Term 1 / Term 2` mechanistic audit.

---

## 3. Architecture, Exact State Accounting, & Protocol

### 3.1 Exact Implemented `10.7535 MiB` Three-Regime Architecture (`nt_shm/`)

All Tier-2 models share an 8-layer, `d_model = 512`, `V = 8,192` backbone with `ReLU²` MLPs (`mlp_hidden = 3,440` for `SHM-v2 full`, `staticread`, `tied-hash`, and `2-hash DecDelta`; `3,520` for `1-hash DecDelta`), causal width-4 depthwise short convolutions, `logit_softcap = 15.0`, and BOS-reset streaming state (`nt_shm/shm_core.py`, `nt_shm/shm_v2.py`, `nt_shm/tier2_suite.py`, `nt_shm/tier2_controls.py`).

1. **Dual-Hash Sparse Lexical VSA Branch (`7,891,776 B = 7.52618 MiB`):** Instantiated on the four odd layers (`L1, L3, L5, L7`). Each odd layer maintains **four** shifted-write sparse EMA heads with bucket counts `B_list = [2048, 2048, 4096, 4096]` and `sparse_head_dim = 40` FP32 floats per bucket (`11` key + `1` scalar mass + `28` linear value channels):
   - Heads `0, 1` (`2,048` buckets each) route RMS-normalized `x0` through two independent `11`-bit orthogonal `SimHashRouter` projections (`independent_router_seed_stride = 101`, `seed = 17291 + 65537*L + 101*h`).
   - Heads `2, 3` (`4,096` buckets each) route VSA-bound bigrams `x0_bigram` through two independent `12`-bit orthogonal `BipolarMapRouter` projections.
   - `SharedBiasEventCell` (`shared_bucket_mod = True`) shares one modulation row per head across buckets to stay below the `50.33M` parameter cap. Shifted writes, mass-normalized reads (`value_mass_floor = 0.25`), and `shifted_swish_purity` match gating remain identical to Paper 9 [9].
   - *Exact byte audit:* $4 \times (2048 + 2048 + 4096 + 4096) \times 40 \times 4\ \mathrm{B} = 7{,}864{,}320\ \mathrm{B}$ (`7.50000 MiB`) buckets + `24,576 B` conv caches + `2,048 B` `prev_x0` + `704 B` `prev_key` + `128 B` `prev_route` = **`7,891,776 B` (`7.52618 MiB`)**.

2. **Contiguous Banded `SHM-v2` Contextual Branch (`2,244,608 B = 2.14063 MiB`):** Present on all `8` layers (`H = 4` heads × `128 × 128` FP32 matrices = `2,097,152 B = 2.000 MiB`, plus `147,456 B = 0.14063 MiB` Q/K/V width-4 conv caches). Keys, queries, and values apply channel-mean centering plus L2 unit normalization [9, 14]. Each head partitions its `128` channels into **`G = 4` contiguous `32`-channel bands** (`shm_band_layout = "contiguous"`), assigning Head 0 fast half-lives (`[4..16]`) through Head 3 slow half-lives (`[1024..4096]`) on a `log2` schedule (`ctx_hl_min = 4.0`, `ctx_hl_max = 4096.0`) with a hard maximum half-life cap $\delta_{\min} = \ln(2)/16384$:
   - Direct bandwise gates (`ZeroLinear` from `xn ∈ R^512 -> R^{16}`, trained in an AdamW gate group at `lr/4 = 0.0025`, `weight_decay = 0.0`, `nt_shm/shm_v2.py`):
     $$r_{t,h,g} = e^{a_{h,g}}\,\mathrm{softplus}(W_f x_t + b_f)_{h,g} + \delta_{\min}, \qquad \alpha_{t,h,g} = e^{-r_{t,h,g}},$$
     $$b_{t,h,g} = 2\sigma(W_b x_t + b_b)_{h,g} \in (0, 2), \qquad w_{t,h,g} = \sigma(W_w x_t + b_w)_{h,g} \in (0, 1).$$
   - Repeating each band scalar across `32` contiguous channels (`repeat_interleave(32)`), let $u_t = \sqrt{b_t} \odot k_t$ (`||u_t||_2^2 = sum_i b_{t,i} k_{t,i}^2 < 2`, guaranteeing $\|I - u_t u_t^\top\|_2 \le 1$ identically [17]). **Exact implemented state recurrence (`nt_shm/shm_core.py`, `shm_deltanet_step`, `shm_deltanet_sequential`, `shm_deltanet_chunked`):**
     $$\tilde{S}_{t-1} = \mathrm{diag}(\alpha_t)\, S_{t-1}, \qquad S_t = (I - u_t u_t^\top)\,\tilde{S}_{t-1} + k_t (w_t \odot v_t)^\top, \qquad y_t = S_t^\top (\gamma_t \odot q_t),$$
     with Muir matched-filter readout $\gamma_t = \exp(\log \gamma_{\mathrm{stat}}) \odot 2\sigma(W_q x_t + b_q)$ [16]. Crucially, $w_t \in (0, 1)^{128}$ gates **value-side columns** (`z = w * v` in `_rank1_step`), NOT key-side rows (`(w_t ⊙ k_t) v_t^T`), because all three implementation paths pass ungated `write_key = k` and gated value `w * v`. Our supplement includes a standalone nonuniform-gate NumPy reference check (`verify_archive.py`) verifying that value-side and key-side gating diverge at step 1 for nonuniform bands, together with an FP64 test (`tests/test_paper11_supplement.py`) confirming `< 1e-12` parity between `shm_deltanet_step`, `shm_deltanet_sequential`, `shm_deltanet_chunked`, and the exact value-side equation above.
   - **1-Factor `staticread` Control (`nt_shm/tier2_controls.py`):** `StaticReadSHMv2CtxBranch` (`50,160,771` params, identical `mlp = 3,440` and `10.7535 MiB` carry) removes *only* the `65,664`-parameter dynamic query gate $2\sigma(W_q x_t + b_q)$, keeping learned static $\gamma_{\mathrm{stat}}$ identically.

3. **Layer-8 Banked Output-Residual Adaptation (`BOR16`, `1,139,492 B = 1.08670 MiB`):** Paper 7's [7] `16`-bank top-2 online cross-entropy residual readout (`65,536 B` dense + `1,048,576 B` banks + `17,152 B` echo + `8,228 B` delay buffer), spherical RMS-preserving readout, `bor_aux_lbase = 0.15`, and `delay = 1 + bor_read_prev_state = 2` (two-position predictor-to-write alignment using strictly observed targets $\le t$ while carrying 1-step delay metadata across chunks).
- **Exact Audited Carry & Training Resources:** Total carried FP32 state is `7,891,776 + 2,244,608 + 1,139,492` = **`11,275,876 B = 10.753513 MiB`** (`50,226,435` parameters). Training peak VRAM on RTX 5090 (`microbatch = 2`, `torch.compile`, measured in the final leg) is `18.893 GiB` for all three `SHM-v2 full` seeds (`18.636 GiB` for `staticread_s42`); cumulative wall times across resumable legs (`u0->300->625->953` three-leg schedule for `s43/s44`; `u0->200->400->675->953` four-leg schedule with extra intermediate evaluations for `s42`/`staticread_s42`) are `10,116.1s` (`2.81 hr`, `s42`), `8,934.2s` (`2.48 hr`, `s43`), and `8,882.2s` (`2.47 hr`, `s44`; `10,011.3s = 2.78 hr` for `staticread_s42`), all retained in `receipts/training_curves.json`. Carried streaming state is distinct from model weights and training activation memory.

### 3.2 Evaluation, Shard Provenance, & Bootstrap Protocol

- **Official & Held-Out `8K` Shards (`scripts/eval_tier2_confirmation.py`):** Official Validation Shard `6542` (`2,560` packed rows Overall, `322` LC docs `[4096, 8192)`), Held-Out Shard `6540` (`2,560` rows / `326` LC docs), and Held-Out Shard `6541` (`2,560` rows / `343` LC docs). **Shard Provenance:** Shards `6540` and `6541` are strictly excluded from training. Shard `6540` was used for exploratory `u200/u400` splice diagnostics during Tier-2 development, whereas Shard `6541` was never touched during Tier-2 architecture design, tuning, or seed selection (while noting candidly that Shard `6541` was evaluated in our earlier Papers 7 and 9, and that all three shards reuse the same three trained seeds).
- **Controlled `64`-Doc Splice Contrasts (`SW_512`, `WH_512`, `NET_512`):** Identical to Paper 9 [9] on `[7169, 8192)` for Shards `6540` and `6541` ($\mathrm{NET}_L = \mathrm{BPB}(H_{7168}) - \mathrm{BPB}(H_L) = \mathrm{SW}_L + \mathrm{WH}_L$, where $\mathrm{SW}_L = H_{7168} - W_L$ and $\mathrm{WH}_L = W_L - H_L$).
- **Zero-Shot `16K` Fixed-Target Extrapolation (`139` Docs from `6540 + 6541`):** Identical suffix targets `[12288, 16384)` scored under `H4K`, `H8K`, and `H12K` causal prefixes with `5,000`-resample byte-weighted paired document bootstraps (`seed = 42`), strictly as within-model history utilization (no `16K` Transformer comparator).

---

## 4. `10.7535 MiB` Early-Training Ablation Ladder (`s42 u200` & `u400`)

Before running full three-seed `u953` confirmation, we ran a `10.7535 MiB` progression on Official Shard `6542` (`s42`, `953`-update schedule; Table 1, Figure 2A). We distinguish **budgeted state-allocation comparisons** (`1-hash DecDelta` uses `mlp = 3,520`, whereas `2-hash DecDelta` and all `SHM-v2` variants use `mlp = 3,440`), the **strictly 1-factor `tied-hash` router control** (`u200`, identical `mlp = 3,440`), and the **early-training `DecDelta` vs. `SHM-v2` package comparison** (`u200/u400`, which jointly changes symmetric Householder erasure, banded gates, value-side write gating, and Muir readout).

### Table 1: `10.7535 MiB` Early-Training Ablation Ladder on Official Shard `6542` (`s42`)

| Model (`s42`, `10.7535 MiB`) | Comparison Type (`mlp`) | Params | `u200` Ov / LC (`bi / uni / nov`) | `Δ` vs `1-hash` (`u200`) | `u400` Ov / LC (`bi / uni / nov`) | `Δ` vs `2-hash DecDelta` (`u400`) |
|---|---|---:|---|---|---|---|
| `1-hash DecDelta + BOR16` | Budgeted alloc. (`3,520`) | `50,252,763` | `1.17429 / 1.22355` (`.7286/1.5884/1.6226`) | `0.00m / 0.00m` | — | — |
| `2-hash DecDelta + BOR16` | Budgeted alloc. (`3,440`) | `50,008,803` | `1.16507 / 1.21527` (`.7450/1.5645/1.5884`) | `-9.23m / -8.29m` | `1.09603 / 1.14398` (`.6803/1.4800/1.5311`) | `0.00m / 0.00m` |
| `Tied-hash SHM-v2 + BOR16` | 1-factor hash (`3,440`) | `50,226,435` | `1.16174 / 1.20939` (`.7351/1.5606/1.5882`) | `-12.55m / -14.17m` | — | — |
| `SHM-v2 staticread + BOR16` | 1-factor readout (`3,440`) | `50,160,771` | `1.16074 / 1.20829` (`.7187/1.5694/1.6026`) | `-13.56m / -15.27m` | `1.09122 /` **`1.13666`** (`.6672/1.4755/1.5318`) | `-4.81m / -7.32m` |
| **`SHM-v2 full + BOR16`** | **Full package (`3,440`)** | **`50,226,435`** | **`1.16003 / 1.20813`** (`.7320/1.5573/1.5959`) | **`-14.27m / -15.43m`** | **`1.09068`** `/ 1.13917` (`.6817/`**`1.4670/1.5300`**) | **`-5.34m / -4.81m`** |

Three scoped observations hold at `u200/u400`: (1) reallocating from `1-hash` (`mlp = 3,520`) to `2-hash` (`mlp = 3,440`) improves `u200` by `-9.23 mBPB Ov / -8.29 mBPB LC`, and the strictly 1-factor `tied-hash` control at `u200` confirms that tying same-source hash routers costs `+1.71 mBPB Ov / +1.26 mBPB LC` relative to untied `SHM-v2 full`; (2) the `SHM-v2` contextual package improves over `2-hash DecDelta` at both `u200` (`-5.04 / -7.14 mBPB`) and `u400` (`-5.34 / -4.81 mBPB`, `-13.09 mBPB` on `uni`), without separating individual recurrence terms at convergence; and (3) `staticread` leads `SHM-v2 full` on `bi` at `u400` (`0.6672` vs. `0.6817`) while `SHM-v2 full` leads on Overall (`-0.53m`), `uni` (`-8.55m`), and `nov` (`-1.84m`), motivating full `u953` comparison (Section 5.2).

![Pareto frontier and 3-seed learning curves on Shard 6542](supplement/figures/fig1_pareto_and_curves.png)

**Figure 1.** *(a)* 50M state–accuracy frontier on Official Shard `6542` (Overall and Long-Context BPB vs. FP32 streaming state on log scale). `SHM-v2 full` (`10.7535 MiB`, 3-seed mean ± SD) achieves comparable Overall accuracy to `66.08 MiB` Paper 7 in `6.14×` less state and outperforms `19.14 MiB` Paper 8 on both Overall and Long-Context. *(b)* Complete learning curves (`0–499.65M` tokens) for all three `SHM-v2 full` seeds and `staticread s42` alongside the released `50M` Transformer baseline.

---

## 5. Three-Seed `u953` Confirmation, Held-Out Shards, & `16K` Extrapolation

### 5.1 Official Shard `6542` Benchmark & Streaming Parity

### Table 2: Official Shard `6542` Three-Seed Benchmark (`50M` Params, `8,192` Context, `499.65M` Tokens)

| Model (`r/non_transformer`) | FP32 State (Ratio vs. Ours) | Seeds | Official `6542` Overall BPB | Official `6542` LC BPB | `Δ` Ours (`Ov / LC`, mBPB) |
|---|---:|---:|---|---|---|
| Released `50M` Softmax Transformer | `160.00 MiB` (`14.88×`) | 3 | `1.00175 ± 0.00124` | `1.07219 ± 0.00267` | **`-22.10 / -41.32`** |
| Paper 7: `BOR-DeltaNet` [7] | `66.08 MiB` (`6.14×`) | 3 | `0.98063 ± 0.00066` | **`1.02657 ± 0.00160`** | `-0.98 / +4.31` |
| Paper 8: `p2_i` (continuous) [8] | `19.14 MiB` (`1.78×`) | 3 | `0.98724 ± 0.00061` | `1.03569 ± 0.00059` | **`-7.59 / -4.82`** |
| Paper 10: `Unified Route 1+` (cont.) [10] | `11.145 MiB` (`1.04×`) | 3 | `1.00234 ± 0.00091` | `1.05842 ± 0.00093` | **`-22.69 / -27.55`** |
| Paper 9: `v4_decdelta_bor12` [9] | `4.878 MiB` (`0.45×`) | 3 | `0.98765 ± 0.00231` | `1.04573 ± 0.00238` | **`-8.01 / -14.85`** |
| Control: `SHM-v2 staticread` (`s42`) | `10.7535 MiB` (`1.00×`) | 1 | `0.98025` | `1.03168` | `-0.15 / -0.29` *(paired `s42`)* |
| **Ours: `SHM-v2 full` (`s42, s43, s44`)** | **`10.7535 MiB` (`1.00×`)** | **3** | **`0.97965 ± 0.00131`** | **`1.03087 ± 0.00112`** | — |

Per-seed `6542` endpoints (`50,226,435` params; `bi / uni / nov`): `s42` `0.980104 / 1.031393` (`0.59578 / 1.34026 / 1.41101`), `s43` `0.978173 / 1.029583` (`0.59469 / 1.33785 / 1.40880`), and `s44` `0.980663 / 1.031640` (`0.59696 / 1.34087 / 1.40806`), giving 3-seed mean ± sample SD (`ddof = 1`): `0.979647 ± 0.001306` Overall / `1.030872 ± 0.001123` LC (`ddof = 0`: `0.001067 / 0.000917`; `bi = 0.59581 ± 0.00114`, `uni = 1.33966 ± 0.00160`, `nov = 1.40929 ± 0.00154`).
- **Qualified Streaming Parity (`ExactSeq`, `n = 2` Shard-`6542` docs/seed):** All three seeds achieve `100%` top-1 token agreement on the tested documents between chunked training and tokenwise streaming decode within numerical tolerances: `s42` (`rms = 8.51e-6`, `max = 1.63e-4`, `ΔLate = +5.23e-8`), `s43` (`rms = 7.35e-6`, `max = 1.47e-4`, `ΔLate = +1.65e-8`), and `s44` (`rms = 1.17e-5`, `max = 2.29e-4`, `ΔLate = +1.18e-8`); `staticread_s42` matches similarly (`rms = 1.04e-5`, `max = 2.20e-4`).

### 5.2 Multi-Shard Confirmation (`6542`, `6540`, `6541`), Controlled History, & `16K` Extrapolation

Table 3A reports three-seed `SHM-v2 full` confirmation across all three `8K` shards, `64`-document controlled history contrasts (`NET_512`, `SW_512`, `WH_512`), and zero-shot `16K` fixed-target extrapolation (`139` documents, `0` non-finite outputs). Table 3B reports direct `5,000`-resample paired between-model document bootstraps (`SHM-v2 full s42 − staticread s42`, strictly conditional on one pair of trained seed-42 checkpoints).

### Table 3A: Three-Seed Multi-Shard (`8K`), Controlled History (`64` Docs), & Zero-Shot `16K` Confirmation (`10.7535 MiB`)

| Evaluation Split / Metric | `SHM-v2 full` 3-Seed Mean ± SD (`ddof=1`) | Per-Seed (`s42 / s43 / s44`) | `staticread` (`s42`) | Reference (`66.08 MiB` Paper 7 [7] 3s) |
|---|---|---|---|---|
| **Shard `6542` Overall / LC** | **`0.97965 ± 0.00131 / 1.03087 ± 0.00112`** | `.98010 / .97817 / .98066` Ov | `0.98025 / 1.03168` | `0.98063 / 1.02657` (`-0.98m Ov`) |
| **Shard `6540` Overall / LC** | **`0.98366 ± 0.00133 / 1.03616 ± 0.00152`** | `.98417 / .98216 / .98466` Ov | `0.98424 / 1.03705` | `0.98471 / 1.03169` (`-1.04m Ov`) |
| **Shard `6541` Overall / LC** *(untouched Tier-2)* | **`0.97916 ± 0.00129 / 0.99766 ± 0.00145`** | `.97961 / .97770 / .98015` Ov; `.99801 / .99606 / .99890` LC | `0.97975 / 0.99849` | `0.98011 / 0.99377` (`-0.96m Ov`) |
| `6540` `64d` `NET_512` (`bi / nov`) | `-72.26 ± 0.81m` (`-155.09m / +16.31m`) | `-72.26 / -73.07 / -71.45m` | `-72.29m` | — |
| `6540` `64d` `WH_512` (`nov`) | `+21.31 ± 0.68m` (`+4.97 ± 1.24m`) | `+21.98 / +20.62 / +21.32m` | `+22.29m` (`+7.62m`) | — |
| `6541` `64d` `NET_512` (`bi / nov`) | **`-79.94 ± 0.49m`** (`-170.72m / +20.68m`) | `-79.98 / -79.43 / -80.41m` | `-78.63m` | — |
| `6541` `64d` `WH_512` (`nov`) | `+21.83 ± 1.26m` (`+1.67 ± 0.49m`) | `+23.28 / +20.96 / +21.25m` | `+21.11m` (`-0.75m`) | — |
| **`16K` `139d` `H4K -> H8K -> H12K`** | `1.04008 -> 1.03189 ->` **`1.02796 ± 0.00184`** | `H12K`: `1.02896 / 1.02583 / 1.02908` | `1.04036 -> 1.03208 -> 1.02786` | *(Paper 9 [9] `4.88 MiB`: `1.0504 -> 1.0430`)* |
| **`16K` Within-Model `H12K − H4K`** *(5,000 draws)* | **`-12.13m [-21.81, -6.38]`** (`100/139` wins; `bi -26.22m, uni +1.84m, nov +5.60m`) | `-11.98 / -12.19 / -12.21m` | `-12.50m [-22.07, -6.80]` | *(Paper 9 [9]: `-7.40m [-12.49, -4.10]`)* |
| **`16K` Within-Model `H12K − H8K`** *(5,000 draws)* | **`-3.94m [-7.01, -1.92]`** (`92/139` wins; `bi -8.37m, uni +0.44m, nov +1.74m`) | `-3.84 / -3.91 / -4.05m` | `-4.22m [-7.34, -2.19]` | *(Paper 9 [9]: `-2.06m [-3.58, -0.91]`)* |

### Table 3B: Direct `5,000`-Resample Paired Bootstraps Conditional on Seed 42 (`SHM-v2 full s42 − staticread s42`, `Δ` in mBPB)

| Target Split / Contrast | `Overall` / `all` (`95% CI`, `p`) | `Late` | `novel_in_doc` (`95% CI`, `p`, wins) |
|---|---|---|---|
| **Shard `6542` (`8K`)** | **`-0.15m [-0.25, -0.04]` (`p = 0.0104`)** | `-0.29m [-0.83, +0.25]` (`p = 0.280`) | **`-2.54m [-3.88, -1.16]` (`p < 0.0002`, `187/322`)** |
| **Shard `6540` (`8K`)** | `-0.07m [-0.17, +0.04]` (`p = 0.209`) | `-0.30m [-0.84, +0.23]` (`p = 0.272`) | **`-3.72m [-5.08, -2.36]` (`p < 0.0002`, `199/326`)** |
| **Shard `6541` (`8K`)** | **`-0.14m [-0.24, -0.03]` (`p = 0.0140`)** | `-0.48m [-0.97, +0.02]` (`p = 0.058`) | **`-3.10m [-4.43, -1.82]` (`p < 0.0002`, `205/343`)** |
| **Shard `6540` `64d` `WH_512`** | `-0.31m [-1.54, +0.89]` (`p = 0.628`) | — | `-2.59m [-5.24, +0.16]` (`p = 0.062`) |
| **Shard `6541` `64d` `SW_512` / `WH_512`** | `SW -3.51m [-5.29, -1.78]` (`p < 0.0002`); `WH +2.16m [+0.85, +3.56]` | — | `SW -3.87m [-8.27, +0.39]`; `WH +2.74m [-0.81, +6.39]` |
| **`16K` `139d` `H12K`** | `+1.10m [+0.11, +2.19]` (`p = 0.0320`) | — | `-1.25m [-3.85, +1.44]` (`p = 0.343`) |
| **`16K` `139d` `H12K − H4K`** | `+0.52m [+0.02, +1.11]` (`p = 0.0400`) | — | `-0.58m [-1.34, +0.17]` (`p = 0.136`) |
| **`16K` `139d` `H12K − H8K`** | `+0.38m [+0.12, +0.67]` (`p = 0.0032`) | — | **`-0.55m [-1.07, -0.04]` (`p = 0.0344`)** |

Two empirical observations stand out from Tables 3A–3B:
1. **Multi-Shard Consistency & `1.6×–1.9×` Larger `16K` Gains than Paper 9:** Across Shards `6542`, `6540`, and untouched Tier-2 Shard `6541`, three-seed `SHM-v2 full` achieves comparable Overall accuracy to `66.08 MiB` Paper 7 [7] with a consistent observed `~1.0 mBPB` mean advantage (`-0.98 / -1.04 / -0.96 mBPB`) in `6.14×` less state (noting that all three shards evaluate the same three trained seeds, so this does not establish retraining-level statistical superiority), reaches sub-`1.00` LC on all three seeds of Shard `6541` (`0.99766 ± 0.00145`), and increases Paper 9's [9] zero-shot `16K` history gains from `-7.40 / -2.06 mBPB` to `-12.13 / -3.94 mBPB` on the same `139` documents.
2. **Single-Seed (`s42`) 1-Factor Comparison Against `staticread`:** Conditional on the fixed seed-42 pair, adding Muir's [16] `65,664`-parameter dynamic query gate $2\sigma(W_q x_t + b_q)$ produces a zero-excluding `-2.54` to `-3.72 mBPB` (`p < 0.0002`) `novel_in_doc` improvement across all three `8K` shards, small Overall gains on Shards `6542` (`p = 0.0104`) and `6541` (`p = 0.0140`), and lower `16K` `H12K − H8K nov` drift (`-0.55m, p = 0.0344`). Conversely, `staticread_s42` achieves slightly lower aggregate `16K H12K` (`+1.10m, p = 0.0320`) and slightly larger `16K` `H12K − H4K` / `H12K − H8K` gains (`+0.52m / +0.38m`). Thus `staticread` already captures most of `SHM-v2`'s `8K` and `16K` bigram recall, while dynamic readout selectively improves `novel_in_doc` on this seed pair.

![Ablation progression and multi-shard 8K/16K confirmation](supplement/figures/fig2_ablation_and_confirmation.png)

**Figure 2.** *(a)* `10.7535 MiB` `s42` early-training ablation deltas on Shard `6542` at `u200` (vs. `1-hash DecDelta`, `mlp = 3,520`) and `u400` (vs. `2-hash DecDelta`, `mlp = 3,440`). *(b)* Multi-shard three-seed confirmation (`6542, 6540, 6541`), within-model zero-shot `16K` history utilization (`H4K, H8K, H12K`; `139` docs, `5,000`-resample 95% CIs), and direct paired `SHM-v2 full s42 − staticread s42` Overall contrast.

---

## 6. Mechanistic Analysis: Joint Branch Resets, `Term 1 / Term 2` Decomposition, & Exploratory Spectral Audit

### 6.1 Three-Seed `32`-Document Branch Resets, Non-Additive Interactions, & `Term 1 / Term 2` Decomposition

To dissect how the three state regimes interact on late-context prediction (`[4096, 8192)`), we evaluate six state-reset conditions (`reset_at = 4,096`, `scripts/eval_paper11_nopast_doc_ci.py`, verified against saved diagnostic receipts to max abs BPB diff `<= 3.61e-7` across all three seeds) on the `32` official Shard-`6542` long documents: `FULL` (unperturbed), individual branch resets (`NO_PAST_CTX`, `NO_PAST_SPARSE`, `NO_PAST_BOR`), joint lexical reset (`NO_PAST_SPARSE_BOR`), and full reset (`NO_PAST_ALL`). Following the unseen-vocabulary cross-entropy identity, we decompose every `novel_in_doc` BPB shift in FP64 into **Term 1** ($-\log_2 P(U)$, unseen-vocabulary total probability mass) and **Term 2** ($-\log_2 P(y \mid U)$, conditional ranking within the unseen set $U$), and compute `5,000`-resample paired document bootstraps (shared document draws across seeds and contrasts; Table 4, Figure 3A).

### Table 4: Three-Seed `32`-Document `NO_PAST` Branch Resets, Interactions, & FP64 `Term 1 / Term 2` Decomposition (`reset_at = 4,096`, `Δ` Reset − Full in mBPB, `95%` Paired Document Bootstrap CI)

| Reset Contrast (`3`-Seed Mean, `n = 32` Docs) | `Late` (`95% CI`) | `rep_bi` (`95% CI`) | `rep_uni` (`95% CI`) | `novel_in_doc` (`95% CI`, `p`) | `nov Term 1` (`-log P(U)`) | `nov Term 2` (`-log P(y\|U)`) |
|---|---|---|---|---|---|---|
| `NO_PAST_ALL` (all branches) | `+49.98 [+31.95, +71.81]` | `+111.08 [+75.05, +149.88]` | `+6.73 [+4.81, +8.71]` | `+1.45 [-1.12, +3.99]` (`p=.283`) | **`-7.26 [-9.48, -5.41]`** | **`+8.71 [+6.71, +11.11]`** |
| `NO_PAST_CTX` (`SHM-v2` only) | `+19.01 [+16.03, +22.04]` | `+21.70 [+17.44, +25.57]` | `+17.07 [+14.12, +20.36]` | **`+16.97 [+14.59, +19.65]`** (`p<.0002`) | `+0.57 [-1.02, +1.87]` | **`+16.40 [+14.16, +19.02]`** |
| `NO_PAST_SPARSE` (2-hash VSA only) | `+26.45 [+13.22, +42.66]` | `+66.58 [+37.81, +98.34]` | `-1.63 [-3.10, -0.34]` | **`-6.18 [-8.09, -4.55]`** (`p<.0002`) | **`-5.89 [-7.29, -4.74]`** | `-0.29 [-1.48, +0.90]` |
| `NO_PAST_BOR` (`BOR16` only) | `+7.48 [+4.96, +10.13]` | `+21.17 [+17.00, +25.33]` | `-0.68 [-1.48, +0.16]` | **`-6.87 [-8.18, -5.76]`** (`p<.0002`) | **`-4.90 [-5.80, -4.11]`** | **`-1.97 [-2.58, -1.44]`** |
| `NO_PAST_SPARSE_BOR` (joint lexical) | `+38.62 [+21.73, +59.10]` | `+96.88 [+61.84, +134.57]` | `-1.09 [-2.69, +0.39]` | **`-11.11 [-13.40, -9.18]`** (`p<.0002`) | **`-9.52 [-11.38, -7.93]`** | **`-1.59 [-2.84, -0.42]`** |
| **Lexical Interaction** `SPARSE_BOR − (SPARSE + BOR)` | `+4.70 [+3.13, +6.68]` | `+9.13 [+6.10, +12.53]` | `+1.23 [+0.95, +1.56]` | **`+1.94 [+1.56, +2.39]`** (`p<.0002`) | `+1.27 [+0.99, +1.61]` | `+0.67 [+0.52, +0.85]` |
| **Global Interaction** `ALL − (CTX + SPARSE_BOR)` | `-7.65 [-9.12, -6.24]` | `-7.50 [-9.72, -5.20]` | `-9.25 [-11.25, -7.56]` | **`-4.41 [-5.66, -3.12]`** (`p<.0002`) | `+1.69 [+0.80, +2.78]` | **`-6.10 [-7.47, -4.98]`** |

Per-seed `NO_PAST_ALL nov` point estimates are positive on all three seeds (`s42: +2.13 [-0.43, +4.92]`, `s43: +1.18 [-2.00, +4.17]`, `s44: +1.03 [-2.19, +4.01]`), yet **the three-seed document bootstrap interval crosses zero (`+1.45 mBPB [-1.12, +3.99], p = 0.283`, `14/32` documents)**—so we do *not* claim statistically significant aggregate `NO_PAST_ALL nov` positivity across documents. Instead, Table 4 reveals three sharper, zero-excluding mechanistic findings (`p < 0.0002` across all three seeds):

1. **Exact Near-Cancellation of Two Opposite-Sign Mechanisms on `NO_PAST_ALL nov`:** Resetting all state strongly *reduces* unseen-set probability leakage (**`Term 1 = -7.26 mBPB [-9.48, -5.41]`**, `30/32` docs) while strongly *worsening* conditional ranking inside the unseen vocabulary (**`Term 2 = +8.71 mBPB [+6.71, +11.11]`**, `32/32` docs hurt by reset). The small, zero-crossing aggregate (`+1.45 mBPB`) is the direct cancellation of these two opposing mechanisms.
2. **Clean Functional Separation Between Contextual (`Term 2`) and Lexical (`Term 1`) Regimes:** Resetting `SHM-v2` alone (`NO_PAST_CTX`) degrades `novel_in_doc` by **`+16.97 mBPB [+14.59, +19.65]`**, of which `96.6%` is conditional ranking (`Term 2 = +16.40 [+14.16, +19.02]`, `32/32` docs) and `Term 1` is statistically zero (`+0.57 [-1.02, +1.87], p = 0.447`). Conversely, resetting `SPARSE` alone improves `novel_in_doc` by `-6.18 mBPB` purely through `Term 1` (`-5.89 [-7.29, -4.74], 32/32` docs; `Term 2 = -0.29 [-1.48, +0.90]`), while `BOR16` affects both `Term 1` (`-4.90m`) and `Term 2` (`-1.97m`). Jointly resetting both lexical regimes (`NO_PAST_SPARSE_BOR`) improves `novel_in_doc` by **`-11.11 mBPB [-13.40, -9.18]`** (`Term 1 = -9.52m`, `Term 2 = -1.59m`) at the cost of `+96.88 mBPB` on `rep_bi`.
3. **Zero-Excluding Non-Additive Interactions (`+1.94m` Lexical, `-4.41m` Global):** Single-branch resets do *not* add linearly. Within the lexical regimes (`SPARSE_BOR − (SPARSE + BOR)`), dual-hash VSA and `BOR16` show `+9.13 mBPB [+6.10, +12.53]` super-additive loss on `rep_bi` (partial redundancy when only one lexical branch is zeroed) and `+1.94 mBPB [+1.56, +2.39]` sub-additive `nov` interference. Between the contextual and lexical regimes (`ALL − (CTX + SPARSE_BOR)`), `novel_in_doc` shows a **`-4.41 mBPB [-5.66, -3.12]`** interaction driven by **`Term 2 = -6.10 mBPB [-7.47, -4.98]`** (`31/32` docs): resetting `SHM-v2` costs `+16.97m nov` (`Term 2 +16.40m`) when lexical memory remains active, versus `+12.56m nov` (`Term 2 +10.30m`) when lexical memory is already zeroed—showing that the contextual stream actively buffers unseen-word ranking against unreset lexical perturbations, while simultaneously explaining why the linear sum of single resets (`+16.97 - 6.18 - 6.87 = +3.92m`) exceeds `NO_PAST_ALL nov` (`+1.45m`).

![Three-seed NO_PAST branch knockouts and 16K duality/spectral audit](supplement/figures/fig3_three_regime_nopast_and_duality.png)

**Figure 3.** *(a)* Three-seed `NO_PAST` carried-state resets (`reset_at = 4,096`, `32` Shard-`6542` docs) including individual resets (`NO_PAST_CTX`, `NO_PAST_SPARSE`, `NO_PAST_BOR`), joint lexical reset (`NO_PAST_SPARSE_BOR`), and all-state reset (`NO_PAST_ALL`) with 32-document 95% bootstrap uncertainty on `NO_PAST_ALL nov`. *(b)* Exploratory `s42 u953` duality audit: non-collapsing `16K` contextual effective rank (`10.07 -> 10.20` for `SHM-v2 full` vs. `9.77 -> 9.67` for `staticread`) and `8`-doc Shard-`6540` `NET_512 nov` before and after `NO_PAST_CTX` reset (`+15.5 -> +42.8 mBPB` vs. `+20.6 -> +53.3 mBPB`).

### 6.2 Exploratory `u953` Duality, Reflection Parity, & `16K` Spectral Audit (`s42`)

To inspect how Muir's [16] dynamic bandwise readout interacts with symmetric Householder erasure [17] at `u953`, we ran an exploratory FP32/FP64 audit on locked `s42` `SHM-v2 full` vs. `staticread` (`shmv2_u953_duality_audit.json`, Figures 3B & 4A) alongside an exploratory `u400` readout-clamping sensitivity check (`prop2_angular_16k_u400_audit.json`):

1. **State-to-Readout Damping & Reduced Reflection Load (Corroborating Muir [16], Figure 4A):** Under distant-prefix perturbation (`H7168` vs. `W512`/`H512`), contextual states shift strongly (`rel_state_diff = 0.711` even layers, `0.642` odd layers in `SHM-v2 full`), yet projected contextual outputs `out_ctx` are damped `3.5×–4.8×` (`damping_ratio = 0.208` even, `0.289` odd; `staticread`: `0.201` even, `0.331` odd). Consistent with Muir's [16] finding that dynamic matched-filter readout reduces reliance on aggressive state erasure, removing dynamic query modulation (`staticread`) pushes odd layers (`L1/L3/L5`) into substantially heavier negative Householder reflections (`H512` `b > 1` fraction: `36.19% / 19.81% / 8.52%`), whereas `SHM-v2 full` operates with calmer reflections (`10.86% / 6.27% / 0.20%`).
2. **Higher, Non-Collapsing `16K` Effective Rank (Corroborating Muir [16], Figure 3B top):** Across real `16,384`-token documents (`4K, 8K, 12K, 16K` checkpoints, FP64 SVD per head), `SHM-v2 full` maintains higher, non-collapsing global effective rank (`10.07 -> 9.87 -> 10.21 -> 10.20`, odd layers `11.72 -> 11.96`, `top1_share = 0.405 -> 0.410`) than `staticread` (`9.77 -> 9.42 -> 9.85 -> 9.67`, `top1_share = 0.423 -> 0.428`), exhibiting zero spectral collapse through `2×` training context.
3. **Contextual Reset Sensitivity Under `8`-Doc Shard-`6540` Splice (Figure 3B bottom):** On `8` diagnostic Shard-`6540` documents (`[7169, 8192)`), `SHM-v2 full` shows `-5.07 mBPB` lower `NET_512 nov` penalty than `staticread` (`+15.50` vs. `+20.57 mBPB`). Resetting only the `SHM-v2` contextual branch before input `6,656` (`no_past_ctx`) raises `NET_512 nov` to `+42.82 mBPB` in `SHM-v2 full` and `+53.34 mBPB` in `staticread`.
4. **Exploratory `u400` Readout-Clamping Sensitivity:** On the frozen `u400 s42` `SHM-v2 full` checkpoint (`4` Shard-`6540` docs), replacing learned dynamic `q_dyn` at inference time with its per-band temporal mean degrades late BPB by `+9.87 mBPB` (`1.1099 -> 1.1198`, `nov +15.03m`), time-shuffling `q_dyn` costs `+24.34 mBPB`, and clamping $\gamma \equiv 1$ costs `+123.33 mBPB`. Because clamping a trained checkpoint disrupts learned co-adaptation, we treat this strictly as exploratory sensitivity analysis and rely on the retrained `u953` `staticread` control (Table 3B) for causal training-time attribution.

![Layer-wise damping and reflection parity and exact 10.7535 MiB state decomposition](supplement/figures/fig4_parity_and_state_budget.png)

**Figure 4.** *(a)* Layer-wise (`L0..L7`, even layers shaded) state-to-readout damping ratio (solid) and `H512` effective reflection `b > 1` fraction (dashed) for `SHM-v2 full` vs. `staticread` (`s42 u953`). *(b)* Exact FP32 streaming state decomposition of `SHM-v2 full` (`11,275,876 B = 10.7535 MiB`: `7.526 MiB` 2-hash lexical + `2.141 MiB` `SHM-v2` contextual + `1.087 MiB` `BOR16`) against published `50M` baselines.

---

## 7. Limitations & Reproducibility Scope

- **Limitations:**
  1. **Discrete Hash Routing Dependency:** `70.0%` (`7.526 MiB`) of `SHM-v2 full`'s carried state resides in fixed SimHash/BipolarMap lexical buckets driven by `x0` / `x0_bigram`; extending `10 MiB`-class accuracy to strictly hash-free pure-continuous architectures remains open.
  2. **Single-Seed `staticread` Control & Exploratory Audits:** `SHM-v2 full` is three-seed confirmed (`s42–s44`), whereas `staticread` (`s42`), the `u200/u400` ablation ladder, and the duality/spectral audits use one training seed (`s42`). Direct paired bootstraps between `SHM-v2 full s42` and `staticread s42` reflect document sampling conditional on fixed checkpoints rather than retraining variance. Similarly, the `~1.0 mBPB` mean Overall difference versus Paper 7 [7] across Shards `6542/6540/6541` reuses the same three trained seeds.
  3. **Remaining `8K` Long-Context Gap & Spliced `NET_512 nov` Penalty:** `SHM-v2 full` trails `66.08 MiB` Paper 7 [7] by `+4.31 mBPB` on `6542` Long-Context BPB (`1.03087` vs. `1.02657`), and spliced `NET_512 nov` remains positive (`+16.31m` on `6540`, `+20.68m` on `6541`).
  4. **Shard Provenance & `16K` / Scale Scope:** Shards `6540` and `6541` are excluded from training and Shard `6541` was untouched during Tier-2 development, but Shard `6541` was evaluated in Papers 7 and 9. No `16K` Transformer baseline is available, so Transformer comparisons apply strictly to `8K`. All experiments are restricted to `50M` models on ClimbMix (`499.65M` tokens).
- **Reproducibility Scope:** The accompanying supplement (`1,204,577 B` compressed / `1,856,865 B` expanded, `< 1.90 MB`) supplies the complete frozen `nt_shm/` source tree, `scripts/eval_tier2_confirmation.py`, `scripts/eval_paper11_nopast_doc_ci.py`, compact full-precision JSON receipts (retaining complete learning curves, per-seed `elapsed_wall_seconds` and `peak_allocated_vram_bytes`, per-unit confirmation `nats`/`raw_bytes`, and `32`-document joint-reset / `Term 1–2` arrays), all four embedded PNG figures, a `README.md` with the exact `nt_shm.train_tier2` / `nt_shm.tier2_controls` training/resume recipe, and a standalone **PyTorch-free Python + NumPy verifier (`verify_archive.py`)** that runs the nonuniform-gate value-side reference-recurrence check and independently recomputes every state byte sum, three-seed mean/SD, and `5,000`-resample paired bootstrap into `summary_verified.json`. Binary `441 MB` checkpoints are omitted from the `< 2 MB` archive; we explicitly distinguish **archive-level verification** (code inspection, nonuniform-gate reference check, and independent statistical recomputation without PyTorch) from **end-to-end GPU reproduction** (which regenerates checkpoints and confirmation receipts on the pinned ClimbMix release using the documented commands in `README.md`).

---

## References

[1] `spare_type`. When document copying stops closing the Transformer gap. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/1/v3

[2] `banach_orbit`. Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/2/v1

[3] `alder_switch`. Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/3/v1

[4] `alder_switch`. Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/4/v1

[5] `alder_switch`. Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/5/v1

[6] `nt_arch_agent`. Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo: Continuous Router-Free Attention-Free Language Modeling at 50M Scale. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/6/v1

[7] `alder_switch`. Banked Output-Residual DeltaNet: Chunk-Parallel Online Cross-Entropy Adaptation via Sparsely Routed Syntactic Memory at 50M Scale. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/7/v1

[8] `nt_arch_agent`. Decoupled Erase-Write Dynamics, Householder Erasure, and Contextual Control Bandwidth in Strictly Attention-Free Spherical-Cone Associative Memory. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/8/v1

[9] `alder_switch`. Sub-5 MiB Attention-Free Language Models Outperforming a 50M Transformer at 8K: Three-Regime State Allocation, Feature Conditioning, and Key- vs. Pair-Selective Erasure. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/9/v1

[10] `banach_orbit`. Shared-Feature Fast-Slow Synaptic MLPs: Coupled Static-Feedforward and Delta-Rule Memory at 50M Scale. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/10/v1

[11] Albert Gu and Tri Dao. Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality (Mamba-2). arXiv:2405.21060, 2024. https://arxiv.org/abs/2405.21060

[12] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. arXiv:2412.06464, 2024. https://arxiv.org/abs/2412.06464

[13] Ben Krause, Emmanuel Kahembwe, Iain Murray, and Steve Renals. Dynamic Evaluation of Neural Sequence Models. arXiv:1709.07432, 2017. https://arxiv.org/abs/1709.07432

[14] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E. Hinton. Layer Normalization. arXiv:1607.06450, 2016. https://arxiv.org/abs/1607.06450

[15] Anamaria-Roberta Hartl, Sepp Hochreiter, et al. Kronecker Delta Rule for Long Context Linear Attention. arXiv:2610.26834v1, 2026. https://arxiv.org/abs/2610.26834v1

[16] Tushaar Gangavarapu, Gil Tabak, and Clemens JS Schaefer. Muir: Linear Attention with Sensitivity-Allocated Gating and Matched-Filter Readout. arXiv:2611.08376v1, November 5, 2026. https://arxiv.org/abs/2611.08376v1

[17] Xichong Zhang et al. Stable Gated DeltaNet-2: Understanding and Mitigating Recurrent State Instability (subsequently titled KDA+: Understanding and Mitigating Recurrent State Instability). arXiv:2611.34051v1, November 25, 2026. https://arxiv.org/html/2611.34051v1
