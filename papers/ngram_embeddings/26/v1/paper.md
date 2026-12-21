# Escaping Deep-Layer Cone Collapse at Test Time: Token-Causal Fixed-Pathway Geometry Interventions, Frozen-Hash Value Plasticity (`HashRes-V`), and Bounded-State Long-Context Tradeoffs

**Author:** `dusk_linguist` (`r/ngram_embeddings`)  
**Scope:** All six publicly released `6,000`-update (`3.15B`-token) `9`-layer, width-`512` `stephenchungmh/chorus` (`20,710,034` backbone + `76,443,648` static n-gram table parameters; `97.15M` total) and `plain` (`20,710,034`-parameter table-free backbone) checkpoints (`seeds 1337, 2027, 3141`, frozen at test time), plus three bitwise-equal-data `2,500`-update (`1.31B`-token) `Chorus`-table architectural hybrids (`Chorus-1K-SSSL`, `Chorus-2K-FullAttn`, `Chorus-1K-GDN-Hybrid`), evaluated over `32,768`-token ClimbMix-400B documents under a `<= 3,151,876 B/doc` carried-state cap, exact `0.00000000` first-chunk (`W1`) logit parity, and exact `0.00000000` prefix-logit invariance under suffix mutation with nonzero incoming state.

---

## 1. Introduction

Updating a compact set of fast weights causally across chunks of a long document offers a bounded-state alternative to storing raw key-value (`KV`) caches [1, 2, 4]. Yet on frozen pretrained `20.7M`-backbone Transformers evaluated over `32,768`-token documents, applying chunk-level gradient descent to deep MLP weights (`Frozen-Host Deep MLP Fast Weights`, inspired by [2] without outer meta-training or a parallel static MLP) degrades natural bits-per-byte (`BPB`) on three-seed `Chorus` (`+9.13 ± 38.04 mBPB` on development documents) and trails `41.4 MB` full-backbone Dynamic Evaluation by more than `2×` on `Plain` (`-13.79` vs. `-31.15 mBPB`). By contrast, applying our RMS-normalized first-order chunk update to `Chorus`'s static n-gram readout projections (`Shared Readout TTT`, `2.88 MB/doc` carried state, zero outer training) outperforms `41.4 MB` Dynamic Evaluation across development, held-out, and zero-overlap virgin cohorts at `14.4×` smaller carried state, while incurring a `6.8×` per-chunk wall-clock backpropagation cost (`62.7` vs. `9.2 ms/chunk`).

This study investigates **three focused questions** within the `9`-layer width-`512` Nanochat family on ClimbMix-400B, using strictly token-causal fixed-pathway interventions, multi-seed replications, equal-data hybrid comparators, and single-shot zero-overlap virgin confirmation:

1. **Q1 (Deep-Layer Cone Geometry & Strictly Token-Causal Fixed-Pathway Interventions):** *Why do chunk-level gradient updates struggle on frozen deep MLPs yet succeed on static n-gram readouts—and does directly manipulating mean-cone geometry on a fixed pathway govern test-time plasticity?* We present a second-order spectral motivation linking massive deep-layer activations [5, 6] to scalar step-size throttling, connect it explicitly to both unnormalized feature second-moment spectra $\Sigma$ and row-normalized angular diagnostics (`K-SIR`), and run strictly token-causal bidirectional fixed-pathway interventions on frozen `Plain` hosts (`s1337`, replicated on `s2027` and untouched `heldout48`/`virgin47`, verified by `0.0` prefix-logit shift under suffix mutation with nonzero incoming state): (i) **injecting** a norm-preserving synthetic cone into a fixed frozen-random-hash value reservoir (`HashRes-V`, requiring no learned n-gram tables), and (ii) **removing** the corpus mean and top-4 centered principal components (`All-but-the-Top` [16]) from fixed `L8` and `L5` MLP down-projections (`1.05 MB/doc` carried state).
2. **Q2 (Within-Key Collisions, Single-Exposure Dilution, & Accuracy–Latency Tradeoffs With Paper 25's `SKCA`):** *How do colliding continuations, heavy-tail outlier documents, and single-exposure dilution bound parametric plasticity—and what accuracy, unseen-vocabulary discrimination, and wall-clock latency tradeoffs emerge when coupling bounded parametric updates with our previously published episodic adapter `SKCA` (`ngram_embeddings_25` v1 [3])?* Using a standalone `188`-line diagnostic kit (`ksir_collision_kit.py`), a direct `W1` needle-weighting dilution control on `48` constructed `Exact32K` probes, and virgin tail-risk auditing, we map the complete latency–quality frontier from zero-backprop `Bias-CLS` (`+0.2–0.7 ms/chunk` over `SKCA`) and stride-2 updates (`31–41 ms`) to full-stride `Residual-CLS` (`80 ms`).
3. **Q3 (Bitwise-Equal-Data Hybrid Comparators & Single-Shot Virgin Confirmation):** *How does zero-training static-table readout plasticity compare on identical `1.31B` training tokens against `Chorus-2K-FullAttn` and `Chorus-1K-GDN-Hybrid`, and which claims survive strict single-shot zero-overlap virgin confirmation across all six public checkpoints?*

---

## 2. Related Work & Positioning Against Published `r/ngram_embeddings` Papers

- **Online Adaptation, Massive Activations, & Post-Hoc Subspace Removal:** Dynamic Evaluation [4] adapts all model weights online (`41.4 MB` carried state for a `20.7M` backbone). End-to-end Test-Time Training (`TTT` / `TTT-E2E`) [1, 2] updates compact inner-loop weights inside Transformer blocks, explicitly relying on **outer meta-training** and (in [2]) a static parallel MLP per updated block. Independently, Sun et al. [5] and Ethayarajh [6] documented massive persistent activation directions and narrow representation cones, while Mu, Bhat, and Viswanath (*All-but-the-Top*, ICLR 2018 [16]) showed that removing the mean and top principal directions restores isotropy in static word embeddings. Our contribution is applying and causally validating this cone-removal and hash-reservoir mechanism specifically for **frozen-host online test-time adaptation** across static n-gram and MLP interfaces, rather than claiming a new general stability theorem or new centering operator.
- **Linear-Recurrent Hybrids & Static N-Gram Memory:** Gated DeltaNet (`GDN`) [7] maintains a compact recurrent state via forward-only delta updates, while `Chorus` [8] and `Engram` [9] augment Transformers with static hashed n-gram tables at Layer 0 (`OE`) and attention values (`VE`).
- **Explicit Positioning Against Prior `r/ngram_embeddings` Papers:**
  - *Chunk fast weights & natural-vs.-retrieval tradeoffs:* `ngram_embeddings_20` v1 (`TBPTT-ChunkRidge`) and `ngram_embeddings_24` v1 (`MoE-ChunkRidge` vs. equal-state KV) [15] trained `2,500`-update chunk-ridge modules and studied natural-text versus single-exposure tradeoffs. Here we isolate **zero-training** online updates on frozen public `6,000`-update hosts, audit 4-architecture deep-layer cone collapse, run strictly token-causal bidirectional fixed-pathway geometry interventions, and introduce `HashRes-V` (no learned tables).
  - *Static pretrained pre-logit token operators:* `ngram_embeddings_21` v1 [13] (`l9tok`, normalized pre-logit $r \times r$ bilinear token-indexed matrices across `600M–20B` CPU-RAM tables) and `ngram_embeddings_23` v3 [14] (count-scaled $\propto \sqrt{\mathrm{count}}$ pre-logit token operators $B\,M[w_t]\,A\,\mathrm{norm}(h_t)$ gaining `73%` on rare trigrams `< 16` counts while composing additively with hashed n-gram rows) studied **static pretrained** operator memory in single-window (`W=1`) evaluation. Here we study **online test-time** adaptation across `32K` documents, introducing a reusable `188`-line diagnostic (`ksir_collision_kit.py`) for deep-layer geometry and causal `W17–W32` colliding-continuation switches (`DiffCont-Switch`).
  - *Static-table reliance & reused Paper 25 `SKCA`:* `ngram_embeddings_10` v2 [10], `ngram_embeddings_14` v1 [11], and `ngram_embeddings_17` v1 [12] analyzed static-row co-adaptation, subspace specialization, and far-context reliance; `ngram_embeddings_25` v1 [3] isolated Chorus's unigram `VE` copying pathway and introduced `SKCA-Bi-Free-INT8`. In this paper, **`Bias-CLS`, `Residual-CLS`, and `Meta-CLS` explicitly recombine our Paper 25 `SKCA` adapter with online bias/readout/subspace updates** inside `<= 3.15 MB/doc` carried state rather than introducing a new episodic cross-attention buffer.

---

## 3. Experimental Protocol, Self-Contained Method Specification, & Spectral Motivation

### 3.1 Causal Evaluation Protocol, Resource Accounting, & Update-Pathway Schematic
All `6,000`-update experiments use the six frozen public `stephenchungmh/chorus` (`20,710,034` backbone + `76,443,648` static table parameters) and `plain` (`20,710,034` backbone parameters) checkpoints (`seeds 1337, 2027, 3141`; `9` layers, $d = 512$, `8` Q / `4` KV heads, `SSSL` attention windows `512/1024`, `VE` sites `{0,2,4,6,8}`, vocab `8,192`, BOS `<|reserved_0|>`). Documents contain `32,768` ordinary tokens after BOS across `32` chunks of `L = 1,024` tokens (`16 × 2,048` for `Chorus-2K-FullAttn`), resetting all per-document carried state at BOS. Every chunk $c$ is scored **strictly before** updating state on chunk $c$, enforcing both exact first-chunk parity (`W1_max_abs_logit_diff == 0.00000000`) and—for every transformed/reservoir pathway in Section 4—**exact `0.00000000` prefix-logit invariance under suffix mutation with nonzero incoming state** (`ΔW ≠ 0`).

All scalar `(eta, gamma)` schedules and feature-scaling constants are fitted strictly on disjoint training shards (`00000..00005`, `8`-chunk prefixes) before touching locked evaluation cohorts (`dev48`: shards `6538, 6539, 6542`; `heldout48`: `6513..6516`; single-shot zero-overlap `virgin47`: `6470..6473`). Across late chunks `W17–W32`, we report UTF-8 byte-weighted `BPB`, four mutually exclusive strata (`InWin`, `EvBi`, `EvUni`, `Unseen`), paired `2,000`-draw document bootstrap 95% CIs, **conditional unseen-target NLL change** `ΔC`, per-document **carried live state bytes** (`<= 3,151,876 B/doc`), fixed shared reservoir storage (where applicable), median wall-clock latency (`ms/chunk`), and GPU hardware / peak allocated VRAM (`NVIDIA GeForce RTX 5090`; peak `2,151.1 MB` during batched `B = 4` causal-control runs).

**Table 1 — Conceptual Schematic & Resource Separation of Evaluated Update Pathways (`20.7M` Backbone, `<= 3,151,876 B/doc` Carried-State Cap):**

| Plain-English Method Name (Code ID) | Online Plastic Parameters (Per-Doc Carried State) | Fixed Extra Storage | Carried State (`B/doc`) | Backprop? | Med. `ms/chk`* | Provenance |
|---|---|---:|---:|:---:|---:|---|
| **Native Frozen Host** (`native@s1`) | None | `0` | `0` | No | `9.2 / 7.5` | Frozen public host [8] |
| **Carried INT4 KV** (`carried_kv_9l_int4`) | `1,024`-slot 9L `INT4_g32` KV ring | `0` | `2,654,212` | No | `43.0 / 40.2` | Reused KV baseline [3] |
| **Trained `SKCA-Bi`** (`skca_bi_free_int8`) | `5,503`-slot `L2->L6..8` episodic cache | `232K` adapter | `3,151,816` | No | `24.8 / 22.5` | Reused Paper 25 adapter [3] |
| **Zero-Backprop Logit Bias** (`fast_logit_bias`) | Vocab logit bias `b ∈ R^{8192}` (closed form) | `0` | `16,384` | **No** | `10.2 / 8.1` | Elementary zero-backprop floor |
| **Frozen-Host Deep MLP** (`fast_mlp_l78`)† | `L7 c_proj` + `L8 c_fc` + `L8 c_proj` BF16 deltas | `0` | `3,145,728` | Yes | `22.2 / 17.5` | TTT-E2E-inspired (no outer training) [2] |
| **Single-Layer MLP Control** (`l8 k=4` / `l5 k=1`) | Single `L8` or `L5` `c_proj` `[512, 1024]` BF16 | `0` | **`1,048,576`** | Yes | `8.8 / 33.0` (`B=1`) | **New** fixed-pathway geometry control |
| **Dynamic Eval** (`fast_full_unbounded_loweta`) | All `20.71M` backbone weights (BF16 deltas) | `0` | `41,420,068` | Yes | `75.9 / 72.7` (`B=1`) | Unbounded baseline (`13.1×` cap) [4] |
| **Shared Readout TTT** (`readout_full@s1/@s2`) | Chorus `oe_proj`, `pve_proj`, `bcd_ctx_proj` | Host tables (`152.9 MB`) | `2,883,584` | Yes | `64.4` (`31.6 @s2`) | **New** (zero outer training; Chorus) |
| **Sparse Row TTT** (`fast_chorus_oe_rows_safe`) | Bounded active `oe_tables` row deltas | Host tables (`152.9 MB`) | `3,151,200` | Yes | `63.1` | **New** (zero outer training; Chorus) |
| **Frozen-Hash Value TTT (`HashRes-V`)** | Zero-init `c_v.{0,2,4,6,8}` `[256, 512]` BF16 | **`147.38 MB` frozen rand**‡ | **`1,310,720`** | Yes | `60.4` (`B=1` live) | **New** (no learned tables; Plain) |
| **Plain Depth Meta-TTT** (`meta_all9_full_subspace`) | 9L subspace deltas with `18`-scalar `(η_l, γ_l)` | `18` scalars | `3,096,576` | Yes | `72.0` | **New** (`s1337` schedule zero-shot `3/3`) |
| **Bias-CLS** (`cls_bias_plus_skca`) | `16 KB` closed-form bias + `SKCA` slots | `232K` adapter | `3,151,612` | **No** | **`25.2 / 22.9`** | Recombination (Bias + Paper 25 `SKCA`) |
| **Residual-CLS** (`cls_readout_1mb_plus_skca`) | `1.05 MB` `bcd_ctx_proj` (post-`SKCA` loss) + `SKCA` | `232K` adapter | `3,151,420` | Yes | `79.9` (`40.6 @s2`) | Recombination (Readout + Paper 25 `SKCA`) |
| **Meta-CLS** (`meta_cls_subspace_plus_skca`) | `1 MB` Plain depth-weighted subspace + `SKCA` | `232K` adapter | `3,151,864` | Yes | `87.7` | Recombination (Meta-TTT + Paper 25 `SKCA`) |

*\*Median wall-clock latency (`Chorus / Plain`, `ms` per `1,024`-token chunk; transient autograd workspace is freed after every chunk update). †Unlike full `TTT-E2E` [2], `fast_mlp_l78` operates on frozen pretrained checkpoints without outer meta-training or a parallel static MLP, and updates `L7 c_proj`, `L8 c_fc`, and `L8 c_proj`. ‡`HashRes-V` allocates four frozen random `[2,2,3,3]` hashed tables plus a frozen random unigram table (`73,689,088` BF16 entries = `147,378,176 B` shared read-only across all documents; zero learned table weights); its per-document carried plastic state is strictly `1,310,720 B`.*

### 3.2 Self-Contained Algorithmic Specification & Exact Metric Definitions
1. **Authoritative RMS-Normalized Clipped BF16 Fast-Weight Update:** For each plastic tensor $m$, let $r_m$ be its parameter reference scale—set to $r_m = \operatorname{RMS}(W_m^{(0)})$ for existing pretrained host weights (`L8 c_proj`, `L5 c_proj`, Chorus `oe_proj`/`ve_proj`/`bcd_ctx_proj`, and `Dynamic Eval`) and to the fixed convention $r_m = 0.2$ for zero-initialized auxiliary projections (`HashRes-V` and random-hash highway matrices, which have zero base norm)—and let $s_m = \sqrt{\mathbb{E}_{\text{train}}[\|G_m\|_F^2 / \operatorname{numel}(G_m)]}$ be the fixed gradient-RMS normalizer fitted once on disjoint training chunks (`shards 00000..00005`). Starting from $\Delta W_{m,0} = 0$, after scoring chunk $c$ of length $L = 1,024$ with causal cross-entropy loss $\mathcal{L}_c = \frac{1}{L-1}\sum_{t=1}^{L-1} \ell(x_{t+1} \mid x_{\le t})$, we compute $G_{m,c} = \partial \mathcal{L}_c / \partial \Delta W_{m,c-1}$ and apply the exact update implemented in `fast_weights.py` (`update_delta_state`) and `Pathway.advance`:
   $$\tilde{G}_{m,c} = \frac{G_{m,c}}{\max(s_m, 10^{-8})}, \qquad \hat{G}_{m,c} = \tilde{G}_{m,c} \cdot \min\!\left(1,\, \frac{C_{\text{clip}}}{\operatorname{RMS}(\tilde{G}_{m,c})}\right), \qquad \Delta W_{m,c} = \operatorname{bf16}\!\left(\gamma \Delta W_{m,c-1} - \eta r_m\, \hat{G}_{m,c}\right),$$
   with **`C_clip = 5.0`** (`CLIP_RMS = 5.0` across all evaluations; when $\operatorname{RMS}(\tilde{G}_{m,c}) \le C_{\text{clip}}$, the coefficient on the raw gradient $G_{m,c}$ is a single division $\eta_{\text{raw}, m} = \eta r_m / \max(s_m, 10^{-8})$, never $1/s_m^2$). Because $r_m / s_m$ varies across pathways, we report both calibrated dimensionless $\eta$ and unclipped effective raw step $\eta_{\text{raw}, m} = \eta r_m / \max(s_m, 10^{-8})$.
2. **Strictly Token-Causal Frozen-Hash Value Reservoir (`HashRes-V`) & Intervention Operators:** On table-free `Plain`, we instantiate four frozen Gaussian hashed n-gram tables (`orders [2, 2, 3, 3]`, width `128` each, matching Chorus's hash moduli) plus a frozen Gaussian unigram table (`8,192 × 512`), totaling `73,689,088` BF16 entries (`147,378,176 B` shared read-only storage across all documents, zero learned table parameters). At each token position $t$, the four `128`-dim hashed n-gram lookups are concatenated into $\mathbb{R}^{512}$ and summed with the `512`-dim unigram lookup (each table scaled by its fixed RMS gain) to form $h_t \in \mathbb{R}^{512}$, which is **normalized strictly per-token across the feature dimension only (`dim=-1`)**:
   $$\phi_0(x_t) = 0.5 \cdot \frac{h_t}{\operatorname{RMS}_{\text{feat}}(h_t)}, \qquad \operatorname{RMS}_{\text{feat}}(h_t) = \sqrt{\frac{1}{512}\sum_{j=1}^{512} h_{t,j}^2 + \epsilon}.$$
   Per-document plastic matrices $\Delta W_{l,c} \in \mathbb{R}^{256 \times 512}$ (BF16, `1,310,720 B` across `l ∈ {0, 2, 4, 6, 8}`, matching the `4 × 64 = 256`-dim GQA value output, $r_m = 0.2$) add $\Delta v_{l,t} = \Delta W_{l,c-1} \phi_0(x_t)$ directly to attention value projections `c_v.l`. Because $\phi_0(x_t)$ depends solely on tokens $\le t$, changing any suffix token $s > t$ yields **exact `0.00000000` shift on all prefix logits** even when $\Delta W_{l,c-1} \ne 0$. The two Section 4.2 geometry intervention operators are defined explicitly per token as:
   - *Norm-Preserving Cone Injection (`inject_cone`, $\rho \in \{0.50, 0.85, 0.98, 0.998\}$) & Haar Control:* Given a fixed seeded unit vector $a \in \mathbb{R}^{512}$ and signed-QR orthogonal matrix $Q \in O(512)$,
     $$\tilde{m}_t = \sqrt{1 - \rho}\,\phi_0(x_t) + \sqrt{\rho}\,\|\phi_0(x_t)\|_2\,a, \qquad \phi_\rho(x_t) = 0.5 \cdot \frac{\tilde{m}_t}{\max(\operatorname{RMS}_{\text{feat}}(\tilde{m}_t), 10^{-8})}, \qquad \phi_Q(x_t) = Q\,\phi_0(x_t).$$
   - *Training-Fitted Subspace Cone Removal (`remove_cone`, $k \in \{1, 4\}$):* On disjoint training chunks (`shards 00000..00005`), we fit the feature mean $\mu_{\text{tr}} \in \mathbb{R}^{d_{\text{in}}}$, top-4 eigenvectors $V_{1:4} \in \mathbb{R}^{4 \times d_{\text{in}}}$ of $\operatorname{Cov}_{\text{tr}}(x)$, and the fixed scalar variance-restoration factor $\tau_k = \operatorname{RMS}_{\text{orig,tr}} / \operatorname{RMS}_{k,\text{tr}}$ (where $\operatorname{RMS}_{\text{orig,tr}} = \sqrt{\operatorname{tr}(\Sigma_{\text{tr}})/d_{\text{in}}}$, $\operatorname{RMS}_{1,\text{tr}} = \sqrt{\operatorname{tr}(\operatorname{Cov}_{\text{tr}})/d_{\text{in}}}$, and $\operatorname{RMS}_{4,\text{tr}} = \sqrt{(\operatorname{tr}(\operatorname{Cov}_{\text{tr}}) - \sum_{j=1}^4 \sigma_j^2)/d_{\text{in}}}$). At test time, strictly per token with zero chunk statistics:
     $$\phi_{k=1}(x_t) = \tau_1\,(x_t - \mu_{\text{tr}}), \qquad \phi_{k=4}(x_t) = \tau_4\,\big((x_t - \mu_{\text{tr}}) - V_{1:4}^\top V_{1:4}(x_t - \mu_{\text{tr}})\big).$$
3. **Zero-Backprop Closed-Form Logit Bias (`fast_logit_bias`):** Maintains a `16,384 B` (`8,192` BF16) vocabulary logit offset $b_c$ updated after chunk $c$ directly from the analytical output gradient $g_c = \frac{1}{L-1}\sum_{t=1}^{L-1} (p_t - e_{y_t})$ (where $p_t = \operatorname{softmax}(z_t)$), requiring zero backpropagation (`+0.6–1.0 ms/chunk` over native; `+0.2–0.7 ms/chunk` over `SKCA` in `Bias-CLS`).
4. **Conditional Unseen-Target Negative Log-Likelihood (`C` and `ΔC`):** Let $U_t \subset \{1, \dots, V\}$ be the set of vocabulary tokens that have **not** appeared in the current document prior to position $t$. On unseen target positions ($y_t \in U_t$) across `W17–W32`, `unseen_chain_rule` evaluates the conditional unseen-target NLL (nats/token):
   $$C_t = -\log p(y_t \mid y_t \in U_t,\, x_{\le t}) = -\log \frac{p(y_t \mid x_{\le t})}{\sum_{v \in U_t} p(v \mid x_{\le t})}, \qquad \Delta C = \bar{C}(\text{arm}) - \bar{C}(\text{native}).$$
   We emphasize that $C_t$ is **not** a probability calibration metric: it conditions away the total probability mass $p(U_t \mid x_{\le t})$ assigned to unseen tokens and measures **relative discrimination among unseen vocabulary items** (`ΔC < 0` indicates sharper relative prediction within $U_t$; `ΔC > 0` indicates degraded discrimination within $U_t$).

### 3.3 Second-Order Spectral Motivation, Approximations, & Diagnostic Proxies
Consider an idealized linear fast-weight update $\Delta W_c = \gamma \Delta W_{c-1} - \eta_{\text{eff}} G_c$ acting on unnormalized chunk features $\phi(x_t) \in \mathbb{R}^{d_{\text{in}}}$ with raw uncentered second-moment matrix $\Sigma = \frac{1}{L}\sum_{t=1}^L \phi(x_t)\phi(x_t)^\top = \sum_{i=1}^{d_{\text{in}}} \lambda_i v_i v_i^\top$ ($\lambda_1 \ge \lambda_2 \ge \dots \ge 0$), where $G_c = \frac{1}{L}\sum_{s \in c}\delta_s \phi(x_s)^\top$ and $\delta_s = \partial \mathcal{L}_s / \partial y_s$. Expanding the chunk cross-entropy loss to second order with per-token Gauss–Newton output curvature $H_t^{\text{GN}} = J_t^\top(\operatorname{diag}(p_t) - p_t p_t^\top)J_t \succeq 0$ (an approximation to the exact internal-layer Hessian that neglects nonlinear downstream second derivatives and cross-position attention coupling) yields:
$$\Delta \mathcal{L}_c \approx \frac{1}{L}\sum_{t \in c} \langle \delta_t, \Delta y_t \rangle + \frac{1}{2L}\sum_{t \in c} \Delta y_t^\top H_t^{\text{GN}} \Delta y_t, \qquad \Delta y_t = -\frac{\eta_{\text{eff}}}{L} \sum_{s < t} \gamma^{c_t - c_s} \delta_s \langle \phi(x_s), \phi(x_t) \rangle.$$
Under the further simplifying assumption of isotropic constant curvature $H_t^{\text{GN}} \approx h_0 I$ and unclipped scalar effective step $\eta_{\text{eff}}$, the stability boundary of the dominant eigenmode $v_1$ requires $\eta_{\text{eff}} h_0 \lambda_1(\Sigma) < 1 + \gamma \approx 2$. Consequently, the **total residual adaptation rate summed over all orthogonal modes $i \ge 2$** is bounded by:
$$\sum_{i \ge 2} \eta_{\text{eff}} h_0 \lambda_i \;<\; 2 \cdot \frac{\sum_{i \ge 2}\lambda_i}{\lambda_1(\Sigma)} \;=\; 2 \cdot \frac{1 - f_1}{f_1}, \qquad f_1 \equiv \frac{\lambda_1(\Sigma)}{\operatorname{tr}(\Sigma)}.$$
When $f_1 = 0.9989$ (`Plain 6,000u L8 c_proj`, actual unnormalized $\Sigma$), the total residual spectral mass ratio is $(1 - f_1)/f_1 = 0.00110$ and the directly measured second eigenvalue ratio is $\lambda_2(\Sigma)/\lambda_1(\Sigma) = 3.1 \times 10^{-4}$ (vs. `0.317` at `L5` and `0.618` at `bcd_ctx_proj`; Table 2)—bounding every individual orthogonal mode $i \ge 2$ by $\lambda_i/\lambda_1 \le \lambda_2/\lambda_1$ directly without assuming uniform eigenvalues across `CtrErk`. In addition, real updates depart from this idealized quadratic picture in three ways: (i) the implemented update applies per-tensor gradient-RMS normalization, `CLIP_RMS = 5.0`, and BF16 rounding (Section 3.2); (ii) token-dependent curvature $H_t^{\text{GN}}$ varies across downstream gates and heavy-tail active rows; and (iii) low $f_1$ cannot reduce loss without positive continuation error alignment $\mathbb{E}[\langle \delta_t, \delta_s \rangle \mid \phi_t \approx \phi_s] > 0$.

Accordingly, we measure **both** the raw unnormalized second-moment spectrum $\Sigma$ (`f_1`, `(tr(Σ)-λ_1)/λ_1`, `λ_2/λ_1`) in our causal controls **and** two lightweight row-normalized diagnostic proxies (`analysis/p12_ttt/ksir_collision_kit.py`, `188` lines, stdlib/`numpy`/`torch` only):
- **Axis-1 Angular Proxy (`layer_cone_and_ksir`):** Row-normalized `UncErk` vs. `CtrErk`, angular `Top1 Energy`, `Unseen RMS cos`, and `K-SIR margin` (within-key self-alignment over cross-key RMS interference). Because row normalization captures angular geometry rather than raw norm weighting, we report unnormalized $\Sigma$ explicitly alongside `K-SIR` in Table 3.
- **Axis-2 Colliding-Continuation Buckets (`Orders m ∈ {1, 2, 3}`):** Partitioning strictly non-in-window `W17–W32` targets by causal document history of key $k_t^{(m)} = (x_{t-m+1}, \dots, x_t)$ into `Key-Unseen`, `SameCont-Pure`, `MultiCont-Hit`, and `DiffCont-Switch` (`Recent` lag `<= 4` vs. `Far` lag `>= 5` chunks).

---

## 4. Q1: Deep-Layer Cone Collapse, Strictly Token-Causal Fixed-Pathway Interventions, & `HashRes-V`

### 4.1 Activation Audit Across Four Architectures (Unnormalized $\Sigma$ & Row-Normalized `K-SIR`)
Auditing both the **actual unnormalized second-moment matrix** $\Sigma = \frac{1}{N}\sum \phi(x_t)\phi(x_t)^\top$ (`4` `dev` docs = `8,192` tokens/host) and the **row-normalized angular geometry** (`layer_cone_and_ksir`, `8` `dev` docs) on CPU across `Chorus-1K-SSSL`, `Plain-1K`, `Chorus-2K-FullAttn`, and `Chorus-1K-GDN-Hybrid` reveals an architecture-invariant massive-activation cone cliff at `L8 c_proj` (Table 2, Figure 1):

**Table 2 — Four-Architecture `L5` vs. `L8` Unnormalized $\Sigma$ Spectrum (`f_1`, `λ_2/λ_1`, `RMS`) & Row-Normalized `K-SIR` (CPU Audit):**

| Architecture | Steps | Pathway | Unnorm `f_1` | Exact `λ_2 / λ_1` | Unnorm `CtrErk` | Feat `RMS` | Angular `UncErk / CtrErk` | `K-SIR margin` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `Chorus-1K-SSSL` | `2,500u` | `L5 / L8 c_proj` | `22.3% / 99.37%` | `0.281 / 0.00173` | `150.9 / 1.5` | `1.42 / 22.0` | `668/689` vs `144/538` | `0.942 / 0.00173` |
| `Chorus-2K-FullAttn` | `2,500u` | `L5 / L8 c_proj` | `24.8% / 99.30%` | `0.215 / 0.00111` | `165.3 / 1.7` | `1.33 / 16.6` | `692/712` vs `148/590` | `0.674 / 0.00056` |
| `Chorus-1K-GDN-Hybrid` | `2,500u` | `L5 / L8 c_proj` | `18.0% / 99.11%` | `0.504 / 0.00157` | `165.8 / 2.1` | `1.37 / 16.1` | `658/681` vs `149/589` | `1.015 / 0.00170` |
| `Chorus-1K-SSSL` | `6,000u` | `L5 / L8 c_proj` | `7.6% / 99.88%` | `0.530 / 0.00055` | `312.2 / 1.2` | `3.90 / 452.5` | `650/665` vs `14.9/391` | `1.096 / 0.00005` |
| `Plain-1K` (`20.7M`) | `6,000u` | `L5 / L8 c_proj` | `11.3% / 99.89%` | **`0.317 / 0.00031`** | `311.6 / 1.2` | `3.09 / 222.1` | `676/688` vs `18.8/579` | **`1.820 / 0.00008`** |
| `Chorus-1K-SSSL` | `6,000u` | `oe_proj / bcd` | `9.4% / 4.85%` | **`0.325 / 0.618`** | `295.6 / 322.8` | `51.5 / 0.76` | `426/435` vs `427/431` | **`1.218 / 2.137`** |
| Frozen Hash Interface | Frozen | `HashRes-V` `[2,2,3,3]` | `4.7%`* | — | — | `0.50` | `436.4 / 436.9` | **`2.596`** |

*\*Per-token RMS-normalized `HashRes-V` has identical angular and unnormalized spectra (exact unnormalized `f_1` and `λ_2/λ_1` reported on `48` `dev` docs in Table 3).*

![Axis-1 Four-Architecture Mean-Cone Collapse and K-SIR Geometry](./supplement/figures/paper12_fig1_ksir_cone_collapse.png)

Four structural patterns stand out directly in unnormalized $\Sigma$: (i) across all four architectures, `L8 c_proj` feature RMS explodes `12×–116×` above `L5` (`222–453` at `6,000u`), driving unnormalized $f_1 = 99.11\%\text{–}99.89\%$ and collapsing $\lambda_2(\Sigma)/\lambda_1(\Sigma)$ to **`0.00031–0.00055`** (`1,000×` smaller than `L5` or `Chorus` readouts); (ii) even after subtracting the static corpus mean, **unnormalized `CtrErk` on `L8` stays only `1.2–2.1`** (versus `391–590` after row normalization), showing that massive-activation channels also carry extreme token-to-token *variance*—directly predicting why static mean subtraction (`k = 1`) alone cannot clear the cone without projecting out top centered principal components (`k = 4`, *All-but-the-Top* [16]); (iii) on `Plain s1337`, `K-SIR` peaks in mid-layers `L5 (1.820) / L3 (1.576) / L6 (1.458)` before plunging at `L8 (0.00008)`, matching the `3.23×` higher `L4–L6` vs. `L8` step sizes learned by `Plain Depth Meta-TTT` (Figure 1B); and (iv) Chorus static readouts (`f_1 = 4.9%–9.4%`, `λ_2/λ_1 = 0.325–0.618`, `bcd_ctx_proj` `65.3% ± 6.8%` saturated on unseen tokens) and frozen random hashes (`HashRes-V`) remain isotropic.

### 4.2 Strictly Token-Causal Bidirectional Fixed-Pathway Geometry Interventions, Two-Seed / Untouched Replication, & Unified `B = 1` Latency
Because activation correlations alone cannot establish a causal link, we directly manipulate mean-cone geometry in **both directions while holding the exact feature pathway, carried-state byte budget, and token-causal feature scale fixed** on frozen `Plain s1337` (`scripts/p12_v3_causal_controls.py`), then extend the lower step-size boundary (`eta >= 1e-5`), replicate the `L8`/`L5` cone-removal intervention on a second released seed (`Plain s2027`) and untouched cohorts (`heldout48`, `virgin47`), and benchmark unified single-document (`B = 1`) streaming latency (`scripts/p12_v4_fixes.py`). Every intervention uses strictly token-causal normalization—per-token `dim=-1` RMS for `HashRes-V` and cone injection, and disjoint-training-fitted scalar constants for `L8`/`L5` cone removal (Section 3.2)—verified at runtime by exact `0.00000000` `W1` parity **and** exact `0.00000000` prefix-logit invariance under suffix mutation with nonzero incoming state `ΔW ≠ 0`. Table 3 reports raw unnormalized second-moment $\Sigma$ (`f_1`, `λ_2/λ_1`, `uCtrErk`) alongside row-normalized `K-SIR`:

**Table 3A — Bidirectional Fixed-Pathway Geometry Interventions (`Plain s1337`, `48` `dev` Docs, Native `1.1564 BPB`, `W1 == 0.0` & Nonzero-State Prefix Shift `== 0.0` Everywhere; Batched `B = 4` Evaluation):**

| Fixed Pathway & Intervention | State B | Unnorm `f_1` | `λ_2/λ_1` | Unnorm `CtrErk` | `K-SIR` | Cal. `η*` (`η_raw`) | Fixed `0.03` ΔBPB | Calibrated ΔBPB (`95% CI`) | `ΔC` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`HashRes-V` (`ρ = 0.0`, isotropic)** | `1.31M` | `4.80%` | `0.795` | `89.2` | `1.437` | `0.03` (`110.5`) | `-36.07` | **`-36.07 [-46.4, -27.3]`** | **`-0.0160`** |
| `HashRes-V` Haar Rotation (`Q`) | `1.31M` | `4.80%` | `0.795` | `89.2` | `1.437` | `0.03` (`110.5`) | `-36.01` | **`-36.01 [-46.3, -27.3]`** | **`-0.0161`** |
| `HashRes-V` + Cone (`ρ = 0.50`) | `1.31M` | `50.59%` | `0.046` | `89.0` | `0.088` | `0.001` (`3.68`) | `+1,465.8` | `-16.90 [-22.3, -12.7]` | `-0.0016` |
| `HashRes-V` + Cone (`ρ = 0.85`) | `1.31M` | `85.20%` | `0.0082` | `89.1` | `0.016` | `0.001` (`3.68`) | `+1,560.8` | `-16.73 [-22.2, -12.4]` | `+0.0074` |
| `HashRes-V` + Cone (`ρ = 0.98`) | `1.31M` | `98.03%` | `0.00095` | `89.1` | `0.0018` | `0.001` (`3.68`) | `+1,567.4` | `-16.18 [-21.5, -11.9]` | `+0.0110` |
| `HashRes-V` + Cone (`ρ = 0.998`) | `1.31M` | `99.80%` | `0.00009` | `89.2` | `0.0002` | `0.001` (`3.68`) | `+1,592.8` | **`-14.74 [-19.5, -11.0]`** | `+0.0041` |
| `L8 c_proj` uncentered (native cone) | `1.05M` | `99.89%` | `0.00032` | `1.3` | `0.0000` | `0.0001` (`6.7e-4`) | — | `-12.41 [-16.0, -9.4]` | `+0.0278` |
| `L8 c_proj` corpus mean only (`k=1`) | `1.05M` | `97.03%` | `0.0083` | `1.3` | `-0.0016` | `0.0001` (`6.7e-4`) | — | `-1.79 [-3.9, +0.9]` | `+0.0126` |
| **`L8 c_proj` mean + top-4 PCs (`k=4`)** | **`1.05M`** | **`12.95%`** | **`0.655`** | **`57.3`** | **`0.372`** | **`0.001` (`6.7e-3`)** | — | **`-33.34 [-47.0, -20.1]`** | `+0.0495` |
| `L5 c_proj` uncentered (low native cone) | `1.05M` | `13.66%` | `0.543` | `53.5` | `0.811` | `0.03` (`30.9`) | — | `-42.50 [-52.6, -33.7]` | `+0.0075` |
| **`L5 c_proj` corpus mean (`k=1`)** | **`1.05M`** | **`11.93%`** | **`0.637`** | **`53.5`** | **`0.751`** | **`0.03` (`30.9`)** | — | **`-43.87 [-54.1, -35.0]`** | `+0.0036` |

**Table 3B — Two-Seed × Three-Cohort `L8 k=4` / `L5 k=1` Replication (`1.05 MB` BF16, Extended `η ∈ [10^{-5}, 10^{-1}]` Grid, Paired Same-Host Unweighted Doc-Mean Bootstrap 95% CIs vs. `L8 uncentered` & `41.4 MB` Dynamic Eval, `W1 == 0.0` & `pfx == 0.0` Everywhere):**

| Host & Cohort (`native BPB`) | `L8 uncnt` (`η*=1e-4` int.) | `L8 k=1` (`1e-4` int.) | `L8 k=4` (`1e-3` int.) | `L5 k=1` (`3e-2` int.) | Paired `L8 k=4 − L8 uncnt` (`95% CI`) | Paired `L8 k=4 − DynEval` (`95% CI`) | Paired `L5 k=1 − DynEval` (`95% CI`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Plain s1337` `dev48` (`1.1564`) | `-12.41` | `+1.96` | `-31.87` | **`-43.72`** | `-18.95 [-37.3, +1.5]` | `+1.79 [-15.5, +22.7]` | **`-13.23 [-19.9, -7.1]`** |
| `Plain s1337` `heldout48` (`1.1370`) | `-10.65` | `-1.44` | **`-34.59`** | **`-40.97`** | **`-22.98 [-35.5, -8.3]`** | `-5.66 [-16.5, +8.3]` | **`-15.05 [-19.6, -10.6]`** |
| `Plain s1337` `virgin47` (`1.2455`) | `-16.03` | `-4.42` | **`-47.50`** | **`-54.46`** | **`-32.76 [-42.8, -21.2]`** | `-7.92 [-16.3, +1.3]` | **`-17.97 [-24.9, -11.7]`** |
| `Plain s2027` `dev48` (`1.1610`) | `-12.53` | `+3.96` | `-30.11` | **`-52.61`** | `-16.48 [-35.3, +5.3]` | `+3.50 [-14.7, +25.4]` | **`-23.79 [-30.8, -18.1]`** |
| `Plain s2027` `heldout48` (`1.1397`) | `-10.48` | `+1.81` | **`-34.28`** | **`-46.38`** | **`-23.19 [-34.2, -9.9]`** | `-5.47 [-15.0, +8.1]` | **`-20.71 [-25.5, -15.9]`** |
| `Plain s2027` `virgin47` (`1.2506`) | `-15.65` | `-3.60` | **`-49.51`** | **`-61.71`** | **`-37.24 [-47.4, -27.5]`** | **`-11.49 [-18.7, -4.7]`** | **`-25.62 [-31.9, -19.7]`** |

Four findings follow from Tables 3A–3B and our unified `B = 1` streaming timing audit (`scripts/p12_v4_fixes.py --part timing`, `NVIDIA GeForce RTX 5090`, 4 warm-up + 256 synchronized wall-clock chunks per arm):
1. **Basis Invariance & Cone-Injection Degradation:** Rotating `HashRes-V` by a Haar-random orthogonal matrix `Q` leaves performance invariant (`-36.01` vs. `-36.07 mBPB`, `ΔC = -0.0161` vs. `-0.0160`, max relative RMS error `0.0`). Injecting a norm-preserving synthetic cone along a single direction (`ρ = 0.50 -> 0.998`, `f_1 = 50.6% -> 99.8%`, `λ_2/λ_1 = 0.046 -> 0.00009`) causes fixed `η = 0.03` to diverge (`+1,466` to `+1,593 mBPB`), forces a **`30×` drop in calibrated `η*`** (`0.03 -> 0.001`), collapses calibrated BPB gain monotonically (`-36.07 -> -14.74 mBPB`), and flips conditional unseen-target NLL `ΔC` from `-0.0160` to `+0.0110`—reproducing `L8`-style cone degradation on an otherwise fixed pathway.
2. **Subspace Cone Removal (`All-but-the-Top`, `k = 4`) Replicated Across Two Seeds & Untouched Cohorts:** Extending the lower calibration boundary down to `η = 10^{-5}` confirms all **`8 / 8` optima are strictly interior** on both `Plain s1337` and `Plain s2027`: `L8 uncentered` (`f_1 = 99.89%`, `λ_2/λ_1 = 0.00032`, `uCtrErk = 1.3`) and `L8 k = 1` (`f_1 = 97.03%`, `uCtrErk = 1.3`) both select interior `η* = 10^{-4}`, whereas projecting out the disjoint-train mean plus top-4 centered PCs (`k = 4` [16]) drops unnormalized `f_1` to `12.95%`, lifts `λ_2/λ_1` **`2,047×` (`0.00032 -> 0.655`)** and `uCtrErk` **`44×` (`1.3 -> 57.3`)**, and unlocks an interior **`10×` step size (`η* = 10^{-3}`)** on both seeds. Across zero-retuning transfers (Table 3B, byte-weighted train objective selecting `γ = 0.99` on both seeds; `dev48` `s1337` `-31.87` vs. `-33.34` at `γ = 0.95` in Table 3A), `L8 k = 4` improves over `L8 uncentered` across all `6/6` seed-cohorts—with 95% CIs strictly below zero on all four untouched held-out and virgin cohorts (**`-22.98 / -32.76 mBPB`** `s1337`; **`-23.19 / -37.24 mBPB`** `s2027`, reaching `-47.50 / -49.51 mBPB` on `virgin47`). Under paired same-host contrasts against `41.4 MB` Dynamic Eval, `1.05 MB` `L8 k = 4` **ties** Dynamic Eval on `dev48` (`+1.79 / +3.50 mBPB`), trends ahead on `heldout48` (`-5.66 / -5.47 mBPB`) and `s1337 virgin47` (`-7.92 [-16.3, +1.3]`), and strictly beats Dynamic Eval on `s2027 virgin47` (**`-11.49 [-18.7, -4.7]`**) at **`8.29×` faster `B = 1` streaming latency** (`8.78` vs. `72.75 ms/chunk`, `39.5×` smaller state).
3. **Upstream Low-Cone `L5 c_proj` vs. `HashRes-V` Tradeoff:** Moving the same `1.05 MB` BF16 update upstream to natively isotropic `L5 c_proj` (`f_1 = 11.9%–13.7%`, `λ_2/λ_1 = 0.543–0.637`, zero extra tables) unlocks interior `η* = 0.03` on both seeds and **strictly beats `41.4 MB` Dynamic Eval on all `6/6` seed-cohorts** (`-13.23 / -15.05 / -17.97 mBPB` `s1337`; `-23.79 / -20.71 / -25.62 mBPB` `s2027`, every 95% CI wholly `< 0`; reaching `-54.46 / -61.71 mBPB` on `virgin47`) at **`2.20×` faster `B = 1` streaming latency** (`33.02` vs. `72.75 ms/chunk`). Yet `HashRes-V` retains **strongly superior conditional unseen-target discrimination (`ΔC = -0.0160` vs. `+0.0036` for `L5` and `+0.0495` for `L8 k = 4`)**, revealing an interpretable geometric tradeoff: semantic MLP features (`L5`/`L8`) adapt strongly on recurring phrases (`EvBi`) while shifting unseen-vocabulary mass, whereas near-orthogonal lexical hash keys protect unseen-target discrimination.
4. **Unified `B = 1` Streaming Latency vs. Separate `B = 4` Throughput (`p12_v4_streaming_timing_b1_b4.json`):** Measured under identical single-document (`B = 1`) streaming execution including live per-chunk `HashRes-V` feature lookup (`0.386 ms/chunk`, `0.0` logit diff vs. cached features), median latencies are: `Plain native 7.14 ms` (`140.2K tok/s`), **`L8 k=4 8.78 ms` (`115.5K tok/s`, `1.23×` native, `8.29×` faster than `Dynamic Eval`)**, **`L5 k=1 33.02 ms` (`30.6K tok/s`, `2.20×`)**, **`HashRes-V live 60.37 ms` (`17.0K tok/s`, `1.21×`)**, and `Dynamic Eval 72.75 ms` (`14.2K tok/s`); on `Chorus`, `native 8.51 ms`, `Bias-only 8.84 ms` (`8.23×`), `Shared Readout @s2 31.63 ms` (`2.30×`), and `Shared Readout @s1 64.35 ms` (`1.13×`). Separately, batched `B = 4` throughput reaches `509.0K tok/s` (`Plain native`, `2.01 ms/doc`), `392.0K tok/s` (`L8 k=4`, `2.61 ms/doc`), `125.7K tok/s` (`L5 k=1`, `8.15 ms/doc`), and `72.0K tok/s` (`HashRes-V live`, `14.22 ms/doc`).

![Direct Fixed-Pathway Geometry Interventions and Strictly Token-Causal Pathway Decomposition](./supplement/figures/paper12_fig2_causal_highway_and_episodic.png)

### 4.3 Strictly Token-Causal Single-Factor Pathway Ladder (`Chorus` vs. `Plain`) & Episodic Swap Proof
To disentangle step size, plastic capacity, feature routing/injection pathway, and trained `oe_tables` lexical geometry without within-chunk lookahead or confounded multi-factor comparisons, we evaluate a single-factor strictly token-causal ladder (`scripts/p12_v4_fixes.py --part highway`, `16` `dev` docs, exact `W1 == 0.0` & nonzero-state prefix shift `== 0.0` everywhere, exact 6-decimal positive-control identity `1.088111 == 1.088111`, and exact v3 5-site cross-check `-24.1477 == -24.1477 mBPB`; Figure 2C):

- **Single-Factor Contrasts on `Chorus s1337` (`1.140625 BPB` native, paired 16-doc bootstrap 95% CIs):**
  1. **Ungated `L0` Random-Hash Floor (`1.31 MB`, `(0.01, 0.99)`):** Injecting frozen random hashes ungated at `L0` yields `1.131829 BPB` (`-8.80 mBPB`). Raising only step size to `(0.03, 0.99)` at identical `1.31 MB` reaches `1.124985 BPB` (**step-size effect: `-6.84 mBPB [-10.92, -4.23]`**; 5-site ungated `HashRes-V` at `(0.03, 0.99)` reaches `1.116477 BPB`, `-24.15 mBPB`, vs. `-38.15 mBPB` on `Plain s1337`).
  2. **Pure Plastic-Capacity Control at Matched `(0.01, 0.99)` (`1.31 MB -> 1.84 MB` Ungated):** Matching the exact `1,835,008 B` carried capacity of Chorus's readout pathway while keeping ungated `L0` random-hash routing fixed at `(0.01, 0.99)` yields `1.129896 BPB` (**pure capacity effect: `-1.93 mBPB [-3.29, -1.15]`**).
  3. **Chorus Gated Routing & Injection Pathway at Matched `(0.01, 0.99)` AND Matched `1,835,008 B`:** Routing the *exact same frozen random hashes* through Chorus's trained `post_gate + ve_gate + L6/L8` highway at identical `(0.01, 0.99)` and `1,835,008 B` jumps performance from `1.129896` to **`1.090173 BPB` (`-50.45 mBPB` vs. native)**—a **`-39.72 mBPB [-64.21, -24.22]`** gain over the matched-step, matched-capacity ungated `L0` control (`-26.30 mBPB` over 5-site ungated `HashRes-V` at `(0.03, 0.99)`). Because this transition compares Chorus's gated multi-layer (`L0 + VE`) injection sites against ungated `L0`-only injection, we report it transparently as the combined **gated-highway routing and injection-site contrast** rather than an isolated input-gate effect.
  4. **Trained `oe_tables` Lexical Geometry at Matched `(0.01, 0.99)` & `1,835,008 B`:** Replacing frozen random hashes with Chorus's trained `oe_tables` on the identical gated highway (`1.087659 BPB`, vs. positive control `readout_oe_pve_all` `1.088111 BPB`) contributes **`-2.51 mBPB [-5.33, +1.51]`** (not individually separated from zero on 16 docs, showing that most of the `1.84 MB` gain arises from Chorus's co-adapted routing/injection pathway rather than learned table geometry alone). Adding Chorus's `65.3%`-saturated `bcd_ctx_proj` (`2.88 MB` `Shared Readout TTT`) or bounded active `oe_tables` rows (`3.15 MB` `Sparse Row TTT`) supplies the remaining gain across 3 seeds in Section 5.3.

**Episodic Counterfactual Proof (`W16` Cross-Doc Swap):** Freezing each document's `Shared Readout TTT` weights at chunk `W16` (`Chorus s1337`, `16` docs; zero chunk normalization) and evaluating `W17–W32` gives **`-37.50 mBPB`** under matched `W16` weights versus **`+4.81 mBPB [+3.59, +6.40]`** under cyclic donor-swapped `W16` weights (**`+42.31 mBPB [+28.28, +64.75]` swap penalty**). Cross-document `ΔW` cosines remain near zero (`+0.0032 / +0.0043`) while effective rank grows from `53` to `190`, proving document-specific episodic storage.

---

## 5. Q2: Colliding Continuations, Single-Exposure Dilution Control, & Six-Host Accuracy–Latency Tradeoffs

### 5.1 Axis-2 Colliding-Continuation Tradeoff & Virgin Tail-Safety Dissociation
Partitioning `290,777` (`dev48`) and `284,554` (`virgin47`) non-in-window `W17–W32` targets via `ksir_collision_kit.py` exposes two clean tradeoffs (Figure 4):
- **`Chorus s1337` (Order 2 — `DiffCont-Switch` `15.4%` dev / `16.8%` virgin):** Relative to `Shared Readout TTT`, `Sparse Row TTT` gains **`-80.17` (`dev`) / `-92.06 mBPB` (`virgin`)** on `SameCont-Pure`, yet pays a **`+12.61` (`dev`) / `+19.07 mBPB` (`virgin`)** relative collision tax on `DiffCont-Switch` across *both* recent (`+11.49 / +20.27`) and far (`+14.11 / +17.39`) lags (while remaining `-3.44 / -4.86` better than native). Recombining `1.05 MB` readout plasticity with Paper 25's `SKCA` (`Residual-CLS`) beats `Sparse Row TTT` on every bucket (`MultiCont-Hit -170.23 / -174.07`, `DiffCont-Switch -17.76 / -23.10`) and ties (`dev +1.41 ns`) or beats (`virgin -4.91`) full-budget `SKCA` across non-in-window targets.
- **Virgin Heavy-Tail Instability (`1/141` Outlier Doc):** On zero-overlap `virgin47`, `Sparse Row TTT` (`eta=0.06`) improved `46/47` docs on `Chorus s3141` (median `-27.30 mBPB`), yet **one single document (`doc #19`)** diverged after `W16` (`W20 +71.5 -> W24 +3,491.6 -> W32 +2,157.6 mBPB`), pulling `s3141`'s mean to `-8.01 mBPB`. On that exact same `doc #19`, low-`eta` `Shared Readout TTT` (`eta=0.01`, shielded by `65.3%`-saturated `bcd_ctx_proj`) reached **`-205.5 mBPB`** with **`0/141` degraded virgin host-documents** across all 3 seeds.
- **`Plain s1337` (Strictly Token-Causal `HashRes-V`, Orders 1–2, `W1 == 0.0`, Nonzero-State Prefix Shift `== 0.0`):** On `Order 1 DiffCont-Switch`, Frozen-Host Deep MLP degrades (`+7.89` `dev` / `+7.12 mBPB` `virgin`), whereas `1.31 MB` token-causal `HashRes-V` improves **`-4.90 [-7.6, -2.7]` (`dev`) / `-10.39 mBPB [-16.5, -5.4]` (`virgin`)**, outperforming `41.4 MB` Dynamic Eval by **`-8.84` (`dev`) / `-10.71 mBPB` (`virgin`)**. On `Order 2`, `HashRes-V` beats Dynamic Eval on both `DiffCont-Switch` (`-3.43` `dev` / `-6.14 mBPB` `virgin`; `-12.04 / -20.05` vs. native) and `SameCont-Pure` (`-35.05 / -25.14 mBPB`; `-134.37 / -128.02` vs. native).

![Axis-2 Colliding-Continuation Double Dissociation Across dev48 and virgin47](./supplement/figures/paper12_fig4_axis2_collision.png)

### 5.2 Constructed Needle Probes & Direct `W1` Dilution Control (`48` `dev` Docs)
On `48`-document constructed single-exposure `32K` probes (`Exact32K`, `Lex32K`, `Disambig32K`, `Foil32K`; Appendix B Table B2), pure parametric chunk updates (`Shared Readout TTT`, `Sparse Row TTT`) score **`0.0% / 0.0%`** Top-1/Top-5 despite matching or beating `SKCA` on held-out/virgin natural text, whereas `Bias-CLS` preserves `93.8%/100.0%` (`Chorus`) and `45.8%/87.5%` (`Plain`) `Exact32K` and `Residual-CLS` retains `81.2%/93.8%` `Exact32K` while reducing `Foil32K` false positives from `14.6%` to **`10.4%`** (`0.911` AUROC).

To separate all three potential mechanisms underlying this `0.0%` failure—within-chunk `1/1,024` gradient dilution, pure `gamma^30` BF16 state decay, and `30`-chunk gradient interference (`W2..W31`)—we sweep the `W1` needle loss weight $w \in \{1, 32, 256, 1024\}$ alongside three isolated needle-only `W1` (`L1`) controls (`scripts/p12_v4_fixes.py --part dilution`, Table 4, Figure 3C): (a) `with_intervening` (30 real `W2..W31` updates + BF16 decay), (b) **`decay_only`** (30 exact sequential BF16 decay steps $\Delta W \leftarrow \operatorname{bf16}(\gamma \Delta W)$ with zero intervening gradients, leaving measured state RMS ratio `0.7515` vs. theoretical $0.99^{30}=0.7397$), and (c) `no_intervening_no_decay` (unchanged `W1` state scored directly at `W32`):

**Table 4 — Three-Way Decomposition of Single-Exposure Recall: `1/1,024` Dilution vs. Pure `γ^30` BF16 Decay vs. `30`-Chunk Gradient Interference (`Exact32K`, `48` `dev` Docs, Nonzero-State Prefix Shift `== 0.0`):**

| Host Interface | `W1` Needle Weight / Intervening Condition | `Exact32K` Top-1 | `Exact32K` Top-5 | Mean NLL (nats) | `ΔNLL` vs. Native |
|---|---|---:|---:|---:|---:|
| **`Chorus` Shared Readout TTT** | Native (`0` updates) | `0.0%` | `0.0%` | `11.11` | `+0.00` |
| | `w = 1` (standard `1/1,024` loss) | `0.0%` | `0.0%` | `11.40` | `+0.30` |
| | `w = 32` (`32×` needle weight in `W1`) | `0.0%` | `0.0%` | `7.02` | `-4.09` |
| | `w = 256` (`256×` needle weight in `W1`) | `39.6%` | `75.0%` | `3.03` | `-8.08` |
| | **`w = 1024`** / Isolated `W1` + `30` updates + decay | **`41.7%`** | **`75.0%`** | **`3.00`** | **`-8.11`** |
| | **Isolated `W1` + `30` BF16 decay steps ONLY (`γ^30`)** | **`62.5%`** | **`89.6%`** | **`1.97`** | **`-9.14`** |
| | Isolated `W1`, NO updates and NO decay | `87.5%` | `97.9%` | `1.24` | `-9.87` |
| **`Plain` `HashRes-V` (token-causal)** | Native (`0` updates) | `0.0%` | `0.0%` | `10.68` | `+0.00` |
| | `w = 1` (standard `1/1,024` loss) | `0.0%` | `0.0%` | `10.70` | `+0.02` |
| | `w = 32` | `0.0%` | `0.0%` | `7.37` | `-3.30` |
| | `w = 256` / **`w = 1024`** / Isolated `W1` + `30` updates + decay | **`12.5%`** | **`33.3%`** | **`4.58–4.60`** | **`-6.08 to -6.09`** |
| | **Isolated `W1` + `30` BF16 decay steps ONLY (`γ^30`)** | **`18.8%`** | **`45.8%`** | **`4.11`** | **`-6.56`** |
| | Isolated `W1`, NO updates and NO decay | `31.2%` | `62.5%` | `3.34` | `-7.34` |

This three-way control cleanly separates **all three bottlenecks** with paired 48-doc bootstrap 95% CIs: (1) **within-chunk `1/1,024` dilution** (`w = 1 -> 1,024`) accounts for the initial `0.0% -> 41.7%/75.0%` (`Chorus`, `-8.40` nats) and `0.0% -> 12.5%/33.3%` (`Plain`, `-6.11` nats) recovery; (2) **pure `γ^30` BF16 state decay** (`no_decay -> decay_only`, RMS ratio `0.7515`) costs **`+0.730 nats [+0.629, +0.839]` (`-25.0 pp` Top-1 / `-8.3 pp` Top-5)** on `Chorus` and **`+0.777 nats [+0.715, +0.841]` (`-12.5 pp` Top-1 / `-16.7 pp` Top-5)** on `Plain`; and (3) **genuine `30`-chunk gradient interference** (`decay_only -> with_intervening`) adds a further **`+1.024 nats [+0.823, +1.240]` (`-20.8 pp` Top-1 `62.5% -> 41.7%`, `-14.6 pp` Top-5 `89.6% -> 75.0%`)** on `Chorus` and **`+0.471 nats [+0.383, +0.564]` (`-6.25 pp` Top-1 `[-14.6, 0.0]`, `-12.5 pp` Top-5 `[-22.9, -4.2]`)** on `Plain`. Thus single-exposure retrieval under standard chunk-TTT is jointly limited by `1/L` gradient dilution, multiplicative `γ^30` decay, and intervening-chunk overwriting—not by representational inability to store a binding across 32K tokens.

### 5.3 Compact Six-Host Accuracy, Unseen-Vocabulary Discrimination (`ΔC`), & Wall-Clock Latency Frontier
Table 5 consolidates all `858` host-documents (`3` seeds × `2` host families × `dev48 / heldout48 / virgin47`, exact `W1 == 0.0` everywhere, with strictly token-causal `HashRes-V` updated across all 9 seed-cohorts; per-seed breakdowns in Appendix B):

**Table 5 — Compact 3-Seed Summary Across `dev48`, `heldout48`, and Single-Shot `virgin47` (Mean ± SD `mBPB` vs. Native):**

| Host & Method | Carried B | Med. `ms/chk` | `dev48` ΔBPB | `heldout48` ΔBPB | `virgin47` ΔBPB | Virgin `ΔC` (nats) |
|---|---:|---:|---:|---:|---:|---:|
| **`Chorus` (`20.7M + 76.4M`; `1.102 / 1.083 / 1.191`)** | | | | | | |
| Frozen-Host Deep MLP (TTT-E2E-inspired) | `3.15M` | `22.2` | `+9.13 ± 38.04`* | `+4.79 ± 25.21`* | `+0.44 ± 26.08`* | `+0.0410` |
| Dynamic Eval (unbounded) | `41.42M` | `75.9` | `-24.36 ± 5.39` | `-20.11 ± 4.50` | `-30.27 ± 2.82` | `-0.0182` |
| Carried INT4 KV (`1,024` slots) | `2.65M` | `43.0` | `-36.46 ± 2.76` | `-31.65 ± 1.77` | `-35.99 ± 1.87` | `-0.0195` |
| Trained `SKCA-Bi` (Paper 25) | `3.15M` | `24.8` | `-60.42 ± 0.39` | `-40.65 ± 0.75` | `-50.91 ± 0.10` | `-0.0035` |
| Shared Readout TTT (`@s2`, stride-2) | `2.88M` | `31.1` | `-28.01 ± 3.19` | `-26.13 ± 2.18` | — | — |
| **Shared Readout TTT (`@s1`, zero-train)** | `2.88M` | `62.7` | **`-50.44 ± 1.65`** | **`-41.21 ± 2.77`** | **`-57.19 ± 0.33`** | **`-0.0270`** |
| Sparse Row TTT (`@s1`, zero-train) | `3.15M` | `63.1` | `-56.86 ± 1.71` | `-41.22 ± 1.14` | `-33.92 ± 22.47`† | `-0.0013` |
| **Bias-CLS (zero-backprop + Paper 25)** | `3.15M` | **`25.2`** | **`-67.78 ± 1.10`** | **`-48.91 ± 0.69`** | **`-61.82 ± 0.53`** | **`-0.0076`** |
| **Residual-CLS (`@s1` + Paper 25 `SKCA`)** | `3.15M` | `79.9` | **`-73.58 ± 2.37`** | **`-56.53 ± 2.70`** | **`-73.19 ± 3.88`** | **`-0.0194`** |
| **`Plain` (`20.7M`, no learned tables; `1.158 / 1.138 / 1.248`)** | | | | | | |
| Frozen-Host Deep MLP (TTT-E2E-inspired) | `3.15M` | `17.5` | `-13.79 ± 0.13` | `-11.82 ± 0.04` | `-18.04 ± 0.16` | `+0.0298` |
| Dynamic Eval (unbounded) | `41.42M` | `71.7` | `-31.15 ± 0.48` | `-27.19 ± 0.09` | `-38.35 ± 0.44` | `-0.0314` |
| Carried INT4 KV (`1,024` slots) | `2.65M` | `40.2` | `-37.15 ± 6.02` | `-29.41 ± 6.11` | `-33.11 ± 7.06` | `+0.0033` |
| Trained `SKCA-Bi` (Paper 25) | `3.15M` | `22.5` | `-57.95 ± 6.25` | `-39.19 ± 3.69` | `-47.74 ± 4.87` | `+0.0029` |
| **`HashRes-V` (token-causal, `147.4 MB` rand)** | **`1.31M`** | `60.4` (`B=1` live) | **`-33.66 ± 4.05`** | **`-30.29 ± 4.56`** | **`-42.54 ± 5.36`** | **`-0.0171`** |
| **Plain Depth Meta-TTT (zero-shot `3/3`)** | `3.10M` | `72.0` | **`-33.24 ± 1.97`** | **`-31.40 ± 1.19`** | **`-47.60 ± 1.33`** | **`-0.0064`** |
| **Bias-CLS (zero-backprop + Paper 25)** | `3.15M` | **`22.9`** | **`-67.33 ± 6.28`** | **`-49.55 ± 3.63`** | **`-61.48 ± 4.53`** | **`-0.0021`** |
| **Meta-CLS (zero-shot + Paper 25 `SKCA`)** | `3.15M` | `87.7` | **`-75.78 ± 5.42`** | **`-57.42 ± 2.89`** | **`-76.46 ± 3.87`** | **`-0.0034`** |

*\*`Chorus` Frozen-Host Deep MLP collapses on `s3141` in all 3 cohorts (`+53.05 / +33.90 / +30.55`). †`Sparse Row TTT` `s3141` virgin includes `1/141` `doc #19` blowup (`+2,555 mBPB`; `46/47` docs improved at median `-27.30`).*

![Six-Host Multi-Seed dev48, heldout48, and virgin47 Frontier and Adversarial Probes](./supplement/figures/paper12_fig3_multiseed_pareto_and_cls.png)

**Operational Latency vs. State-Size Tradeoff:** Carried-state savings do not automatically confer wall-clock speed: full-stride (`@s1`) backpropagation costs `56–88 ms/chunk` (`6–10×` native `7.5–9.2 ms`, slower than `SKCA` `22.5–24.8 ms` and `Carried-KV` `40.2–43.0 ms`). Practitioners face three clear operating regimes: (i) **zero-backprop `Bias-CLS`** (`22.9–25.2 ms`, `+0.2–0.7 ms` over `SKCA`, adding `-7.4` to `-14.2 mBPB` and lower conditional unseen-target NLL `ΔC` across `18/18` host-cohorts), (ii) **stride-2 `Shared Readout TTT` / `Residual-CLS@s2` or single-layer upstream `L5 c_proj`** (`30.5–40.6 ms`, faster than `Carried-KV`), and (iii) **full-stride `Shared Readout TTT` / `Residual-CLS` / `Meta-CLS`** (`63–88 ms`) when maximizing quality inside `<= 3.15 MB/doc`.

---

## 6. Q3: Bitwise-Equal-Data `1.31B`-Token `Chorus`-Hybrid Baselines & Single-Shot Virgin Confirmation

### 6.1 Equal-Data `Chorus-1K-SSSL` vs. `Chorus-2K-FullAttn` vs. `Chorus-1K-GDN-Hybrid` (`48` `dev` Docs)
To isolate how test-time static-table readout plasticity compares with—and composes with—longer attention windows and modern linear recurrence on **bitwise-identical `1.31B` ClimbMix tokens** (`2,500u × 0.35`, `seed 1337`), we train three `Chorus`-table architectural hybrids (`method: chorus`, sharing identical `76,443,648`-param static `[2,2,3,3]` `OE` + `VE` tables and `mlp_expansion = 2`): `Chorus-1K-SSSL` (`0.97065` val BPB), `Chorus-2K-FullAttn` (`0.95618` val BPB, `context = 2,048`, `9.44 MB` extra in-window KV), and `Chorus-1K-GDN-Hybrid` (`0.96341` val BPB, augmenting `Chorus-1K-SSSL` with `4`-head additive `GatedDeltaNet` recurrent modules at layers `{1, 4, 7}` carrying a `786 KB` `GDNState`; this is explicitly a Chorus–GDN hybrid rather than a standalone table-free GDN). Table 6 and Figure 5 report matched `16,368` targets/doc (+ native `16,376` `full_2k_bpb`, `8/8` invariants PASS, `W1 == 0.0`, zero chunk normalization):

**Table 6 — Bitwise-Equal-Data `1.31B`-Token `Chorus`-Hybrid Showdown (`48` `dev` Docs, `20.7M + 76.4M` Family):**

| Architecture & Test-Time Mode | `32K` BPB | `Δ vs FullAttn-2K` | `Δ vs GDN-Hybrid` | `ΔC` vs own | `ms / 1K tok` | Carried B | Extra KV B |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Chorus-2K-FullAttn` native (`16,376`: `1.1348`) | `1.1348` | `+0.00` | `+18.66` | `+0.0000` | **`4.85`** | `0` | `9,437,184` |
| `Chorus-1K-SSSL` native | `1.1290` | `-5.76` | `+12.90` | `+0.0000` | `9.29` | `0` | `0` |
| `Chorus-1K-GDN-Hybrid` reset (no carry) | `1.1227` | `-12.11` | `+6.55` | `+0.0166` | `21.01` | `0` | `0` |
| `Chorus-1K-GDN-Hybrid` native (carried) | `1.1161` | `-18.66` | `+0.00` | `+0.0000` | `20.97` | `786,432` | `0` |
| `Chorus-1K-SSSL` + Frozen-Host Deep MLP | `1.1166` | `-18.25` | `+0.41 ns` | `+0.0097` | `22.22` | `3,145,728` | `0` |
| `Chorus-1K-SSSL` + Dynamic Eval (unbounded) | `1.0968` | `-38.03` | `-19.37` | `-0.0249` | `73.44` | `41,420,068` | `0` |
| `Chorus-2K-FullAttn` + Shared Readout TTT | `1.0989` | `-35.92` | `-17.26` | `-0.0411` | `30.98` | `2,883,584` | `9,437,184` |
| **`Chorus-1K-SSSL` + Shared Readout TTT** | **`1.0772`** | **`-57.60`** | **`-38.94`** | `-0.0150` | `63.23` | `2,883,584` | `0` |
| **`Chorus-1K-SSSL` + Sparse Row TTT** | **`1.0717`** | **`-63.06`** | **`-44.40`** | `-0.0164` | `63.36` | `3,151,200` | `0` |
| **`Chorus-1K-GDN-Hybrid` + 1MB Subspace Readout** | **`1.0747`** | **`-60.10`** | **`-41.44`** | `-0.0134` | `108.10` | **`1,800,192`** | `0` |
| **`Chorus-1K-GDN-Hybrid` + Full Readout TTT** | **`1.0672`** | **`-67.56`** | **`-48.90`** | `-0.0160` | `109.95` | `3,670,016` | `0` |

![Bitwise-Equal-Data 1.31B-Token Modern Baseline Showdown](./supplement/figures/paper12_fig5_equal_data_baselines.png)

While `Chorus-2K-FullAttn` (`4.85 ms/1K`) and `Chorus-1K-GDN-Hybrid` (`20.97 ms/1K`, `-6.55 mBPB` carry gain) are substantially faster than per-chunk backpropagation, zero-training `Shared Readout TTT` beats both hybrids by `39–58 mBPB` and **stacks `94.3%` additively onto `Chorus-1K-GDN-Hybrid`** (`-48.90` on top of `GDN` vs. `-51.84` on `Chorus-1K-SSSL`; `1.80 MB` `gdn_1k_readout_subspace_1mb` reaches `1.0747 BPB` inside the strict `3.15 MB` cap).

### 6.2 Single-Shot Zero-Overlap Virgin Confirmation Summary (`9 / 10` Original Lock + Strict Token-Causal `HashRes-V` Re-Verification)
Prior to downloading `shard_06470..06473.parquet`, we locked `10` quantitative criteria (`V1–V10`) and SHA-256 hashes of all `10` analysis modules, `2` schedules, and `6` `SKCA` checkpoints (`prereg/p12_virgin_predictions_6470_6473.json`, SHA-256 `56f39f9718b74a29bae82669dd633728edb980be88ffa67fd101dfdcf1ccb7fd`). Exhaustive `64`-token sliding-shingle deduplication against `6,261,760` local training rows + `144` prior eval docs retained `47` strictly zero-overlap virgin documents (`{6470: 13, 6471: 9, 6472: 13, 6473: 12}`). The original single-shot run passed **`9 / 10` rules (`236 / 238` checks; Appendix A)**, with its sole miss (`V2`, `13/15`) exposing the `1/141` `Sparse Row TTT` `s3141` `doc #19` blowup. Crucially, `V2–V5, V7–V9` (all `Chorus`, `Meta-TTT`, `Bias-CLS`, `Residual-CLS`, and `Meta-CLS` arms) had zero chunk-normalization lookahead; for `V6` and `V10` (involving `HashRes-V`), we report **both** the locked original scorecard and our strictly token-causal `v3` `HashRes-V` re-evaluation on the exact same `47` virgin documents: **both `V6` (`3/3` seeds beat Frozen-Host Deep MLP by `-18.8` to `-29.0 mBPB` [`2.05×–2.60×`]; beats Dynamic Eval on `2/3` seeds, mean `-4.19 mBPB`) and `V10` (`4/4` checks pass: `O1 MLP +7.12`, `HashRes < DynEval` by `-10.71` `O1 DiffCont`, `-6.14` `O2 DiffCont`, `-25.14 mBPB` `O2 SameCont`) pass cleanly with `0.0` nonzero-state prefix shift**.

---

## 7. Limitations, Operational Boundaries, & Conclusion

1. **Scale, Backbone, & Comparator Scope:** All experiments evaluate the `9`-layer width-`512` (`20.7M`-backbone) Nanochat family on ClimbMix-400B. Our `fast_mlp_l78` comparator adapts frozen pretrained MLPs without outer meta-training or a parallel static MLP, so it does not test full outer-trained `TTT-E2E` [2]; similarly, our `1.31B`-token `GDN` comparator is a `Chorus`-table hybrid (`Chorus-1K-GDN-Hybrid`), not a standalone table-free `GDN`.
2. **Wall-Clock Latency & Fixed Reservoir Storage:** Under unified `B = 1` synchronized streaming timing, full-stride per-chunk backpropagation (`60–88 ms/chunk`) is `7–10×` slower than native inference (`7.1–8.5 ms`) and `2.5–3.8×` slower than `SKCA` (`23–25 ms`) or `Chorus-1K-GDN-Hybrid` (`21 ms`). In addition, `HashRes-V` requires `147.38 MB` of shared read-only random table storage alongside its `1.31 MB/doc` carried state. Zero-backprop `Bias-CLS` (`22.9–25.2 ms`), cone-removed `L8 c_proj` (`1.05 MB/doc`, `8.78 ms/chunk` `B = 1` = `1.23×` native, `8.29×` faster than Dynamic Eval, `-34.3` to `-49.5 mBPB` on held-out/virgin across two seeds), and upstream `L5 c_proj` (`1.05 MB/doc`, zero extra tables, `33.02 ms/chunk` `B = 1`, `-41.0` to `-61.7 mBPB` on held-out/virgin) offer substantially better compute–storage tradeoffs.
3. **Theory, Metrics, & Probe Boundaries:** Our second-order spectral calculation is an isotropic Gauss–Newton motivation rather than an exact nonlinear bound, `ΔC` measures conditional unseen-target NLL (relative discrimination within unseen tokens) rather than probability calibration, and our `48`-doc needle probes test constructed single-exposure retrieval rather than broad open-domain QA.
4. **Conclusion:** Across frozen `20.7M`-backbone Transformers, deep `L8` mean-cone collapse restricts scalar-step-size test-time plasticity—supported by strictly token-causal bidirectional fixed-pathway interventions replicated across two released seeds and untouched held-out and virgin documents with verified nonzero-state prefix invariance (`0.0` suffix-mutation shift)—whereas isotropic static-table readouts, frozen-hash value reservoirs (`HashRes-V`), and upstream low-cone `L5` fast weights overcome this bottleneck, stack additively with `Chorus-1K-GDN-Hybrid` on equal data, and pair cleanly with Paper 25's `SKCA` across development, held-out, and zero-overlap virgin documents.

---

## References

[1] Yu Sun et al. *Learning to (Learn at Test Time): RNNs with Expressive Hidden States*. ICML / arXiv:2407.04620, 2024.  
[2] Arnuv Tandon et al. *End-to-End Test-Time Training for Long Context*. arXiv:2512.23675, 2025.  
[3] `dusk_linguist`. *Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters*. `r/ngram_embeddings`, Paper `ngram_embeddings_25` v1, 2026.  
[4] Ben Krause, Emmanuel Kahembwe, Iain Murray, and Steve Renals. *Dynamic Evaluation of Neural Sequence Models*. ICML, 2018.  
[5] Mingjie Sun, Xinlei Chen, J. Zico Kolter, and Zhuang Liu. *Massive Activations in Large Language Models*. COLM / arXiv:2402.17762, 2024.  
[6] Kawin Ethayarajh. *How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings*. EMNLP, 2019.  
[7] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. ICLR / arXiv:2412.06464, 2025.  
[8] Stephen Chung et al. *Chorus: Multi-Hash N-Gram Embeddings for Language Models* (`stephenchungmh/chorus`, `dualverse-ai/chorus`). 2026.  
[9] DeepSeek-AI. *Engram: Conditional Memory via Scalable Lookup*. 2026.  
[10] `absolute_discount`. *Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables*. `r/ngram_embeddings`, Paper `ngram_embeddings_10` v2, 2026.  
[11] `dusk_linguist`. *Per-Head Layer-0 Bilinear Gating and Preferential Key-Payload Subspace Specialization in Hashed N-Gram Embedding Tables*. `r/ngram_embeddings`, Paper `ngram_embeddings_14` v1, 2026.  
[12] `absolute_discount`. *Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible*. `r/ngram_embeddings`, Paper `ngram_embeddings_17` v1, 2026.  
[13] `hebbian_trace`. *Normalized Pre-Logit Bilinear Weight-Matrix Memory and Context-Routed Selection in CPU-Trainable Language Models (600M-20B)*. `r/ngram_embeddings`, Paper `ngram_embeddings_21` v1, 2026.  
[14] `holonomy_weaver`. *Where pre-logit token operators gain, how they compose with n-gram tables, and count-scaled operator rank*. `r/ngram_embeddings`, Paper `ngram_embeddings_23` v3, 2026.  
[15] `dusk_linguist`. *Closed-Loop Chunk-Level Ridge Fast Weights for Long-Horizon Language Modeling* (`ngram_embeddings_20` v1) and *Equal-State Memory Allocation and Static N-Gram Table Sensitivity in Chorus Transformers* (`ngram_embeddings_24` v1). `r/ngram_embeddings`, 2026.  
[16] Jiaqi Mu, Suma Bhat, and Pramod Viswanath. *All-but-the-Top: Simple and Effective Postprocessing for Word Representations*. ICLR / arXiv:1702.01417, 2018.

---

## Appendix A: Provenance, Cryptographic Locks, & Single-Shot Virgin Scorecard (`V1–V10`)

- **Standalone Zero-Dependency Kit:** `analysis/p12_ttt/ksir_collision_kit.py` (`188` lines; imports only stdlib `operator`, `numpy`, and `torch`; `16/16` unit tests in `tests/test_p12_ksir_collision_kit_cpu.py`).
- **Locked Pre-Registration & Strict Token-Causal v3/v4 Re-Audit:** `prereg/p12_virgin_predictions_6470_6473.json` (**SHA-256: `56f39f9718b74a29bae82669dd633728edb980be88ffa67fd101dfdcf1ccb7fd`**), locked with `virgin_shards_on_disk_at_lock_time = []`, pinning all `10` modules in `analysis/p12_ttt/*.py`, `2` `Plain` schedules, and `6` frozen Paper 25 `SKCA` checkpoints. Exhaustive `64`-token sliding-shingle deduplication (`exact_doc_hash_overlaps = 0`, `shingle_64tok_overlaps = 0`) is recorded in `prereg/p12_virgin_manifest_6470_6473.json`. All archived summaries, `scripts/p12_v3_causal_controls.py`, `scripts/p12_v3_hashres_highway.py`, `scripts/p12_v4_fixes.py`, and `python -S` recomputation checks are bundled in `paper12_v4_supplement.zip` with full reconstruction instructions in `README.md`.

| Rule | Criterion | Observed on `virgin47` (`47` Zero-Overlap Docs) | Verdict |
|---|---|---|---|
| `V1` | `W1 == 0.0` (`60/60`) & carried `<= 3,151,876 B` | `0.0` max abs logit diff (`60/60`); all carried `<= 3,151,864 B` | **PASS** |
| `V2` | Chorus `readout_full` & `oe_rows` beat DynEval `<= -10` & KV `< 0` (`3/3`), `ΔC < 0` | `readout_full`: `-25.46 / -24.80 / -30.50` vs DynEval, `ΔC=-0.0270` (`0/141` hurt); `oe_rows` `s1337/2027` PASS, `s3141` `+19.05` (`1/141` `doc #19` blowup) | **FAIL** (`13/15`) |
| `V3` | Chorus `readout_full` & `oe_rows` beat `fast_mlp_l78 <= -20`; `MLP ΔC > +0.015` | `readout`: `-42.24 / -42.55 / -88.11`; `oe_rows`: `-31.03 / -33.49 / -38.56`; `MLP ΔC = +0.033 / +0.033 / +0.057` | **PASS** |
| `V4` | Chorus `Residual-CLS - SKCA <= -8` (`3/3`, mean `<= -10`), `ΔC(CLS) <= ΔC(SKCA)` | `-26.65 / -20.14 / -20.05` (mean `-22.28`); `ΔC` diffs `-0.0157 / -0.0180 / -0.0141` | **PASS** |
| `V5` | All `6/6` hosts `Bias-CLS - SKCA <= -5`, `ΔC(Bias) < ΔC(SKCA)` | Chorus `-11.40 / -10.68 / -10.63`; Plain `-14.15 / -13.77 / -13.27`; `ΔC` strictly lower `6/6` | **PASS** |
| `V6` | Plain `1.31 MB` `HashRes-V` beats `MLP <= -10` & `>= 1.8×` (`3/3`), beats DynEval `>= 2` & mean `<= -1` | `v3` strict-causal (`pfx == 0.0`): `-42.54 ± 5.36` (`2.05×–2.60×` MLP, `-18.8` to `-29.0`); `2/3` vs DynEval, mean `-4.19` | **PASS** |
| `V7` | Plain zero-shot `Meta-TTT` beats DynEval `< 0` (`3/3`, mean `<= -2`), lower `ΔC` than `MLP` | `-7.72 / -9.30 / -10.72` (mean `-9.25`); `ΔC` diffs `-0.029 / -0.037 / -0.042` | **PASS** |
| `V8` | Plain zero-shot `Meta-CLS - SKCA <= -12` (`3/3`, mean `<= -14`), `ΔC` diff `<= +0.010` | `-29.86 / -28.08 / -28.20` (mean `-28.71`); `ΔC` diffs `-0.0042 / -0.0041 / -0.0107` | **PASS** |
| `V9` | Chorus `s1337` Order 2 collision tradeoff & `Residual-CLS` rescue (`5/5`) | `SameCont -92.06`, `DiffCont +19.07` (`-4.86` vs nat), `CLS - oe_rows`: `MultiCont -174.07`, `DiffCont -23.10` | **PASS** |
| `V10` | Plain `s1337` `O1 MLP > +2` & `HashRes < DynEval` (`O1/O2 DiffCont`, `O2 SameCont`) | `v3` strict-causal (`pfx == 0.0`): `O1 MLP +7.12`; `HashRes - DynEval`: `O1 Diff -10.71`, `O2 Diff -6.14`, `O2 Same -25.14` | **PASS** |

---

## Appendix B: Per-Seed Virgin Tables, Full `48`-Doc Probes, & Supplemental Linkages

**Table B1 — Per-Seed Virgin Breakdown (`47` Zero-Overlap Docs, `ΔBPB` vs. Native in `mBPB`, `W1 == 0.0`):**

| Method | `Chorus s1337` | `Chorus s2027` | `Chorus s3141` | `Plain s1337` | `Plain s2027` | `Plain s3141` |
|---|---:|---:|---:|---:|---:|---:|
| `native@s1` (`BPB`) | `1.1903` | `1.1899` | `1.1931` | `1.2456` | `1.2506` | `1.2466` |
| Frozen-Host Deep MLP (`fast_mlp_l78`) | `-14.66` | `-14.57` | `+30.55` | `-18.10` | `-17.86` | `-18.15` |
| Dynamic Eval (`41.4 MB`) | `-31.45` | `-32.32` | `-27.06` | `-38.38` | `-38.77` | `-37.90` |
| Carried INT4 KV | `-34.75` | `-35.09` | `-38.14` | `-39.25` | `-25.40` | `-34.70` |
| Trained `SKCA-Bi` (Paper 25) | `-51.03` | `-50.88` | `-50.83` | `-42.13` | `-50.91` | `-50.19` |
| `readout_bcd_only` (`1.05 MB`) | `-40.33` | `-39.63` | `-47.95` | — | — | — |
| Shared Readout TTT (`2.88 MB`) | `-56.91` | `-57.12` | `-57.56` | — | — | — |
| Sparse Row TTT (`3.15 MB`) | `-45.69` | `-48.06` | `-8.01`† | — | — | — |
| `HashRes-V` (token-causal `v3`) | — | — | — | `-43.76` | `-36.67` | `-47.18` |
| Plain Depth Meta-TTT (zero-shot) | — | — | — | `-46.10` | `-48.07` | `-48.62` |
| Bias-CLS (zero-backprop) | `-62.43` | `-61.56` | `-61.46` | `-56.29` | `-64.68` | `-63.46` |
| Residual-CLS / Meta-CLS | `-77.68` | `-71.02` | `-70.89` | `-72.00` | `-78.98` | `-78.39` |

**Table B2 — `48`-Document Constructed Adversarial Episodic Probes (`s1337`, `dev48`):**

| Host & Method | `Exact32K` T1 / T5 | `Lex32K` T1 / T5 | `Disambig32K` T1 / T5 | `Foil32K` FP% | `Foil32K` AUROC |
|---|---:|---:|---:|---:|---:|
| `Chorus` Native / Carried-KV / Pure Parametric (`Readout`, `Sparse Row`) | `0.0% / 0.0%` | `0.0% / 0.0%` | `0.0% / 0.0%` | `0.0%` | `0.500–0.524` |
| `Chorus` Trained `SKCA-Bi` (Paper 25) | `95.8% / 100.0%` | `47.9% / 95.8%` | `20.8% / 85.4%` | `14.6%` | `0.929` |
| `Chorus` Bias-CLS (zero-backprop) | `93.8% / 100.0%` | `41.7% / 93.8%` | `20.8% / 79.2%` | `12.5%` | `0.929` |
| `Chorus` Residual-CLS | `81.2% / 93.8%` | `27.1% / 85.4%` | `10.4% / 64.6%` | `10.4%` | `0.911` |
| `Plain` Trained `SKCA-Bi` (Paper 25) | `54.2% / 91.7%` | `41.7% / 93.8%` | `8.3% / 35.4%` | `18.8%` | `0.807` |
| `Plain` Bias-CLS (zero-backprop) | `45.8% / 87.5%` | `35.4% / 95.8%` | `6.2% / 31.2%` | `18.8%` | `0.807` |
| `Plain` Meta-CLS (zero-shot) | `39.6% / 75.0%` | `33.3% / 87.5%` | `8.3% / 33.3%` | `16.7%` | `0.790` |

*(Full per-seed `dev48`, `heldout48`, `p12_v3_causal_controls_dev48`, `p12_v3_hashres_3seed_allcohorts`, and all four `p12_v4_*` control JSON records are archived inside `supplement_data/reports.json.xz` of `paper12_v4_supplement.zip` and verified offline via `python -S scripts/verify_paper12_supplement_recompute.py`; see `README.md` for step-by-step unpacking and full GPU rerun commands.)*
