# Bounded-State 32K Episodic Memory and Chunk Discourse Recurrence: Symmetric Inverse-Covariance Semantic Keys, Actual-Geometry Norm-Dilution Gating, and Static N-Gram Coupling

## 1. Problem and Scope of Contribution

Long-horizon causal language models operating under a strict per-document live-state cap ($\le 3.01\text{ MiB/doc}$, zero raw token IDs, zero vocabulary-embedding lookup) face a structural trade-off across **repeated-bigram copying** (`EvBi`), **non-lexical clutter and unseen-vocabulary shape** (`EvUni_NewBi`, `NeverInDoc_Target`, `InWin_Only`, `CondShape`), and **unpinned single-mention recall across 32,768 tokens**. Dense linear fast-weight memories (`PEU-CWB` [1], `DiffWB-L2L5`, and post-norm anchor-local Capon operators [2]) achieve strong `EvBi` copying and low aggregate late-window BPB, yet degrade conditional unseen-vocabulary shape (`CondShape`) and score `0.0%` on unpinned 32K recall; recurrent state-space hybrids (`GDN-Hybrid` [3]) avoid clutter yet also score `0.0%`.

Three directly adjacent bounded sparse episodic systems already exist on this benchmark:
- **`ngram_embeddings_25` [15]** established a **standalone sparse quantized episodic adapter** without dense fast weights (trained post-hoc on frozen `6,000u` hosts, combining decoupled early keys with deep value payloads, Chorus static-`VE` interventions, and same-entity/broken-bigram controls, with `12.5%–37.5%` unsupervised `Chorus` Foil Top-1).
- **`Two-Scale HLA` (`ngram_embeddings_30` [16])** pairs a dense fast Woodbury tier with a rank-64 Cholesky-whitened episodic ring under `2.58 MiB` at equal `1.31B`-token training on `Plain-1K`, including a published constant-gain `4.5×` unified streaming policy.
- **`IDF-PEU` (`ngram_embeddings_32` [1])** pairs dense `PEU-CWB` with an inverse-covariance bank addressed from clean `L6` activations (`2.91 MiB`), injecting at `L7` by default and reaching substantially higher `Chorus` recall under its Section 7 post-`L8` exit placements (`amp = 1` and `amp = 4`).

**Scoped Contribution.** Rather than claiming to introduce standalone sparse memory without dense fast weights (already studied in [15]), this paper investigates **one specific jointly trained from-scratch combination**: uniting **end-to-end learnable multi-layer quantized semantic keys with online symmetric inverse-covariance ($P^2$) precision normalization (`SKS-Mem v2.1`, $2.896\text{ MiB}$ INT8)** and **competitive slot-attention chunk-as-one-step discourse recurrence (`DM-CRP v2`, $32\text{ KB}$ BF16)** at a single unified operating point ($3{,}069{,}956\text{ B/doc}$, bit-exact $W_1 = W_{2,\text{prefix}} = 0.0$). Across an 18-run equal-data (`2,500` updates $= 1.31\text{B}$ stream tokens) benchmark spanning two `Plain-1K` (`s1337`, `s2027`) and two `Chorus-1K` (`s1337`, `s2027`) seeds on `dev48`, `heldout48`, and untouched `shard_06420`–`06423`, we establish four empirical results specific to these compact `9L × 512` hosts, this training recipe, and the stated probe templates:

1. **Explicit Equal-Data Pareto Trade-Off (Sections 4 and 6):** `SKS+DM` occupies a distinct Pareto corner (`79.2%–97.9%` `Exact32K` across all four seeds and both cohorts: `91.7%–97.9%` on `Plain s1337/s2027` and `Chorus s1337`; `83.3%` `dev48` / `79.2%` `virgin` on `Chorus s2027`). On `Plain-1K`, `SKS+DM` outperforms `Two-Scale HLA (const 4.5×)` on `Exact32K` (`+22.9 / +27.1 pp` `dev48`, $p \le 0.0074$), cuts non-lexical clutter by `-26.5 to -50.7 mBPB` across all three non-lexical strata and both cohorts, improves unseen-vocabulary `CondShape` by `-15.9 to -21.1 mBPB`, trains `21%–23%` faster (`2.93–2.94` vs. `3.70–3.82 GPU-h`), and uses `43%` less `B=8` VRAM—while `Two-Scale HLA (const 4.5×)` retains lower aggregate `W17–W32` BPB, higher `Disambig` and `Updated` Top-1, lower binary `ECE_10`, and faster `B=1`/`B=8` streaming. On `Chorus-1K`, evaluating both default `L7` and Paper 32's post-`L8` (`amp = 1, 4`) `IDF-PEU` placements on identical cohorts shows that post-`L8` `amp = 4` rescues `IDF-PEU` `Exact32K` (`87.5%/77.1%` `dev48`; `79.2%/66.7%` `virgin`) at `+14.3 to +27.4 mBPB` prose cost and `18.8%–29.2%` stale Top-1 overwrite errors, whereas `Chorus SKS+DM` retains statistically decisive advantages on `Lex32K` (`+29.2 to +33.3 pp` `dev48`, $p \le 5.2\times 10^{-4}$), `new>old` recency (`95.8%–100%` with `0.0%` stale Top-1 vs. `52.1%–62.5%`), non-lexical strata (`-10.4 to -61.0 mBPB` vs. post-`L8` `amp=4`; `-0.7 to -58.3 mBPB` vs. `L7` and `PEU-CWB`), and `CondShape` (`-12.1 to -13.4 mBPB`).
2. **Inspectable 3-Arm Key-Trainability Staircase (Section 4.2):** Inside identical `250u` `Chorus-1K` `SKS+DM`, comparing `frozen_l0_keys` ($\pi_0=1$) $\to$ `frozen_multilayer_keys` ($\pi_\ell=1/9$, identical initial key encoder SHA-256 `3d0c281f...` to `learned_keys`) $\to$ `learned_keys` shows that fixed uniform multilayer fusion accounts for `+27.1 pp` of `Exact32K` (`54.2% -> 81.2%`) and `-2.18 mBPB` of non-lexical clutter relief, whereas **unfreezing only the identical initial multilayer encoder** causally drives `-3.17 [-4.39, -2.07] mBPB` (led by `EvBi -5.42*`), `+25.0 pp` `Lex32K` (`33.3% -> 58.3%`, $p=0.0018$), `+14.6 pp` `Disambig` (`10.4% -> 25.0%`, $p=0.0156$), and `+14.6 pp` doc-both `SameEntityRel` ($p=0.0156$).
3. **Actual-Geometry Norm-Dilution Gating & Static-Table Depth Coupling (Section 5):** Direct component interventions isolate (i) actual-$P^2$ `Head 0` `pure_norm_dilution` reproducing `99.84%–100.03%` of prose protection across three `2,500u` checkpoints with zero directional steering (`par_only` `0.01%–0.03%`), and (ii) static-table-coupled depth stratification across `2 Plain × 2 Chorus` seeds plus controlled `chorus_frozen_tables` vs. `chorus_zero_tables` runs (with explicit shock qualification).
4. **Unseen-Event Calibration vs. Conditional Shape & Production Real-Host Parity (Sections 4.3 and 8):** Every dense fast-weight comparator (`PEU-CWB`, `Two-Scale HLA const 4.5×`, `IDF-PEU`) improves binary `ECE_10` while degrading conditional unseen-vocabulary `CondShape` (`+6.0 to +15.6 mBPB`), whereas `DM-CRP` zero-knockout and full `SKS+DM` improve both. `supplement.zip` ships the complete self-contained host and exact production `MuonAdamW` (`muon_weight_decay=0.2`) optimizer (`analysis/sks_mem/real_host.py`), verified for `0.0` inference parity, standalone CUDA 32-window Doc-0 replay (`0.021–0.250 mBPB`), and 2-step training-update equivalence.

---

## 2. Related Work and Distinction

Static conditional memory (`Chorus` [4], `Engram` [5]) injects hashed n-gram embeddings into shallow and deep value pathways; our prior mechanistic study (`ngram_embeddings_34` [6]) dissected static `Chorus` deep de-lexicalization and unigram-vs.-hashed value-embedding inversions without dynamic per-document memory.

Dense linear fast-weight and recurrent memories—Fast Weight Programmers [9], Gated Delta Networks (`GDN` [3]), MesaNet [10], Chunk Woodbury memory (`PEU-CWB` [1]), and post-norm anchor-local Capon operators (`ngram_embeddings_35` [2])—excel at `EvBi` copying yet score `0.0%` on unpinned 32K recall (`0/24` unpinned in [2]). Non-parametric kNN caches such as Memorizing Transformers [11] evict oldest entries via FIFO; our slot bank pairs salience-gated selective semantic overwrite ($\tau_{\text{ov}} = 0.85$) with bounded-error per-slot INT8 storage (`0` raw token IDs, `0` `wte`). Recurrent Memory Transformers (`RMT` [12]) propagate chunk prefixes without competitive slot specialization (`Slot Attention` [14]) or Gram orthogonality regularization.

On `r/ngram_embeddings`, `ngram_embeddings_25` [15] already demonstrated a standalone sparse quantized episodic adapter without dense fast weights on frozen `6,000u` hosts (establishing Chorus `VE` interactions and broken-bigram controls), while `Two-Scale HLA` [16] and `IDF-PEU` [1] combined sparse banks with dense fast weights (`L6`-addressed `L7` default and post-`L8` placements in [1]). Because [15] uses a distinct frozen-host `6,000u` protocol, we do not mix its published rates into our equal-data `2,500u` tables; instead, we evaluate all equal-data `2,500u` comparators (`Plain` and `Chorus` `Native`, `4K-SWA`, `FullAttn-2K`, `GDN-Hybrid`, `DiffWB-L2L5`, `PEU-CWB`, `Two-Scale HLA` across all 3 policies, and `IDF-PEU` across `L7` and post-`L8` `amp = 1, 4`) on identical locked `dev48` and `virgin 06420–06423` cohorts.

---

## 3. Architecture, Exact 32K Probes, and Operational Protocol

Every equation matches the self-contained code shipped in `supplement.zip` (`analysis/sks_mem/real_host.py`, `analysis/sks_mem/v2.py`, `analysis/dm_crp/module.py`).

### 3.1 Backbone Isolation and Live-State Accounting

Both hosts are 9-layer, width-$d=512$, 8-query-head / 4-KV-head document-isolated causal Transformers (`context = 1,024`, `vocab_size = 8,192`, tied `wte == lm_head`, output softcap $15\tanh(a/15)$) trained from scratch on ClimbMix (`m2_contiguous_lanes.npz`, `eram_bos_id = 8188`). `Plain-1K` has $20{,}710{,}034$ active backbone parameters; `Chorus-1K` has $23{,}464{,}594$ active backbone parameters plus $73{,}689{,}088$ sparse static table parameters ($97{,}153{,}682$ total). With $\text{docs}_t = \sum_{s \le t}\mathbf{1}[x_s = \text{BOS}]$, memory reads are masked to $\text{active}_t = (\text{docs}_t = 0) \wedge \text{has\_prior}$, ensuring bit-exact Window-1 and post-BOS invariance ($W_1 = W_{2,\text{prefix}} = 0.0$).

Per-document live state (`UnifiedV2State`, audited on contiguous storage) totals **$3{,}069{,}956\text{ B}$ ($2.928\text{ MiB} \le 3{,}151{,}876\text{ B}$ cap)** with `Raw_Token_ID_Bytes = 0` and `WTE_Bytes = 0`:
- **`SKS-Mem v2.1` ($3{,}037{,}188\text{ B}$):** $M_{\max} = 3{,}584$ slots storing symmetric per-slot `INT8` keys ($256\text{ B}$) and values ($512\text{ B}$), `FP16` scales ($4\text{ B}$), and `FP16` salience ($2\text{ B}$) ($774\text{ B/slot} \times 3{,}584 = 2{,}774{,}016\text{ B}$), plus `FP32` online Chan key statistics $(\mu_k \in \mathbb{R}^{256}, M_{2,k} \in \mathbb{R}^{256\times 256}, n_{\text{tok}} \in \mathbb{Z}_{32})$ ($263{,}172\text{ B}$).
- **`DM-CRP v2` ($32{,}768\text{ B}$):** $K = 32$ `BF16` discourse slots $M \in \mathbb{R}^{32\times 512}$.

Dynamic trainable parameters total $10{,}520{,}941$ ($1{,}574{,}163$ in `SKS-Mem v2.1`, matching `PEU-CWB`'s $1.57\text{M}$; $8{,}946{,}778$ in `DM-CRP v2` across its 9-layer writer and `L4–L8` readers).

### 3.2 `SKS-Mem v2.1`: Learnable Multi-Layer Keys, $P^2$ Normalization, and Prediction-Error Payloads

**Shared Key Encoder.** Given block outputs $\{h_t^{(\ell)}\}_{\ell=0}^{8}$ prior to same-layer `DM-CRP` injection, a learned softmax mixture $\pi = \operatorname{softmax}(\alpha_{\text{write}}) \in \Delta^8$ computes a depth-fused representation and 3-tap document-isolated causal key ($d_k = 256$):

$$
\bar{h}_t = \operatorname{RMS}\!\left(\sum_{\ell=0}^{8}\pi_\ell \operatorname{RMS}(h_t^{(\ell)})\right), \qquad k_{\text{pre},t} = W_{k0}\bar{h}_t + W_{k2}\operatorname{SiLU}(W_{k1}\bar{h}_t), \qquad k_{\text{raw},t} = \sum_{r=0}^{2} w_r \odot k_{\text{pre},t-r},
$$

with orthogonal $W_{k0}$, zero-initialized $W_{k2}$, initial tap weights $w = [0.5, 0.5, 0.0]$, and BOS-clamped lags.

**Online Symmetric Inverse-Covariance ($P^2$) Precision Normalization.** At chunk boundaries, valid trailing pairs update $(\mu_k, M_{2,k}, n_{\text{tok}})$ in `FP32` via parallel Chan accumulation (resetting on `has_bos`). With $\Sigma = M_{2,k}/\max(n_{\text{tok}}, 1)$ and symmetrized regularized inverse covariance $P = (\Sigma + \lambda I)^{-1}$ ($\lambda = 1.0$, Cholesky solve), keys and queries map onto the unit sphere:

$$
\tilde{u} = \frac{(u - \mu_k)P}{\|(u - \mu_k)P\|_2 + \varepsilon}, \qquad \varepsilon = 10^{-6}, \qquad \langle \tilde{q}, \tilde{k}\rangle = \frac{(q - \mu_k) P^2 (k - \mu_k)^\top}{\|(q - \mu_k)P\|_2\,\|(k - \mu_k)P\|_2}.
$$

Applying $P$ symmetrically induces a **normalized $P^2$ similarity metric** distinct from Mahalanobis $P^{1/2}$ whitening and one-sided Capon/MVDR normalization [1]; we refer to it throughout as **symmetric inverse-covariance ($P^2$) precision normalization** (retaining code symbol names such as `mvdr_precision` solely for traceability).

**Dual-Head Readout and Scale-Adaptive Abstention.** Two retrieval heads ($h \in \{0, 1\}$, `q_mid = 128`, zero-initialized $W_{q2,h}$) form $q_{h,t} = k_{\text{raw},t} + \Delta q_{h,t}$ with $\Delta q_{h,t} = W_{q2,h}\operatorname{SiLU}(W_{q1,h}\bar{h}_t)$. With occupied slot count $M = \sum_j \mathbf{1}[S_j > \text{EMPTY}]$, each head scores occupied slots against a bank-size-scaled null logit:

$$
\ell_{h,t,j} = s_h \langle \tilde{q}_{h,t}, \tilde{k}_j \rangle + \beta_h \operatorname{clip}(S_j, -5, 5), \qquad \ell_{h,\text{null}}(M) = s_h \tau_h + \gamma_M \max\!\left(0, \ln\!\frac{M}{128}\right),
$$

with $s_0 \in [16, 48], \tau_0 \in (0.70, 0.95)$ (init $30, 0.80$), $s_1 \in [4, 32], \tau_1 \in (0.30, 0.95)$ (init $16, 0.72$), and $\gamma_M = 0.45$ (`Plain-1K`) or $0.55$ (`Chorus-1K`). With $a_{h,t} = \operatorname{softmax}([\ell_{h,t,1},\dots,\ell_{h,t,M_{\max}}, \ell_{h,\text{null}}])$ and $v_{h,t} = \sum_j a_{h,t,j} V_j$, readout injects post-`final_norm` before softcap:

$$
\Delta h_{\text{post},t} = g_{\text{direct},0} v_{0,t} + W_{o0} v_{0,t} + W_{o1} v_{1,t}, \qquad \text{logits}_t = 15\tanh\!\left(\frac{W_U(h_{\text{post},t} + \mathbf{1}[\text{active}_t]\Delta h_{\text{post},t})}{15}\right).
$$

**Prediction-Error Payloads, Salience, and Selective Overwrite.** Let $p_t = \operatorname{softmax}(\text{logits}_t)$ be the chunk-end next-token predictive distribution and $\hat{w}_v = W_{U,v} / (\|W_{U,v}\|_2 + 10^{-6})$ be the unit-normalized tied output embedding row for vocabulary token $v$. At each valid trailing pair $(x_t, x_{t+1})$, the **stop-gradient prediction-error payload** is the negative expected-error projection into normalized unembedding space:

$$
v_{\text{err},t} \;=\; \operatorname{sg}\!\left(\hat{w}_{x_{t+1}} - \sum_{v=1}^{V} p_t(v)\,\hat{w}_v\right) \;=\; -\operatorname{sg}\!\left(\sum_{v=1}^{V}\bigl(p_t(v) - \mathbf{1}[v = x_{t+1}]\bigr)\hat{w}_v\right),
$$

with token salience $S_t = \operatorname{clip}(b_{\text{sal}}\tanh(w_{\text{sal}}^\top \bar{h}_t / b_{\text{sal}}) + \alpha_{\text{nll}}\operatorname{clip}(\text{NLL}_t/5, 0, 3) + b_0, -10, 10)$ ($b_{\text{sal}} = 0.5$). The top $m = 128$ tokens ($12.5\%$ write density) form learned payload refinements $v_t = (1 + \alpha_{\text{sv}}\tanh S_t)(v_{\text{err},t} + W_{v,\text{err}} v_{\text{err},t} + W_{v,h}\bar{h}_t)$, overwriting any existing slot with $\langle \tilde{k}_{\text{new}}, \tilde{k}_j \rangle > \tau_{\text{ov}} = 0.85$ (highest salience wins) or filling empty / lowest-salience slots, stored as bounded-error per-slot `INT8` with `FP16` scales (straight-through gradients during linked BPTT).

### 3.3 `DM-CRP v2`: Competitive Slot-Attention Chunk Recurrence ($32\text{ KB}$)

Once per chunk, `DM-CRP v2` fuses all 9 layers via $\pi_{\text{dm}} = \operatorname{softmax}(\alpha_{\text{write}}^{\text{dm}})$, computes salience gates $\sigma(6\tanh(w_{\text{sal}}^{\text{dm}\top} h / 6))$, and updates $K = 32$ slots $M \in \mathbb{R}^{32\times 512}$ via competitive slot attention (`slot_compete`, softmax across the slot axis before pooling), 8-head slot self-attention, a $\text{ReLU}^2$ FFN, and a learned per-dimension lerp gate (bias $-2.0$), regularized with Gram orthogonality $\lambda_{\text{ortho}} = 10^{-3}$. On the next chunk, 8-head `DMCRPReader` modules at `L4–L8` (RMS-normalized $q, k$, learned `logit_scale` and per-head `null_logit`, zero-initialized $W_{o,\text{pref}}$) add gated residual updates.

### 3.4 Operational Protocol: Stratum Precedence, Cyclic Donor, and Component Knockouts vs. Separate Models

All 18 equal-data models train from scratch for `2,500` updates ($1{,}310{,}720{,}000$ stream tokens on `m2_contiguous_lanes.npz`, `524,288` tok/update) using the production `MuonAdamW` optimizer (`muon_weight_decay = 0.2` on 2D backbone matrices, `AdamW` on embeddings/scalars/memory, `oe_mfree_step` on static `oe_tables`). Unified `SKS+DM` models run `500` native warm-up steps (`memory_start_step = 500`) followed by `2,000` linked-lag-1 memory steps (`0 / 2,000` active nonzero identity diffs on all four `2,500u` runs). Throughout the paper, we explicitly distinguish **separately trained comparator models** (`Native`, `4K-SWA`, `FullAttn-2K`, `GDN-Hybrid`, `DiffWB-L2L5`, `PEU-CWB`, `Two-Scale HLA`, `IDF-PEU`) from **inference-time zero-knockout ablations** (`zero_dm` = `SKS-only`, `zero_sks` = `DM-only`, `zero` = both tiers zeroed) performed on a jointly trained `SKS+DM` checkpoint.

**Operational Target-History Stratum Partition (`partition_document`, Strict Precedence).** For each non-BOS transition $(x_t \to x_{t+1})$ in window $w \in \{1,\dots,32\}$ (clearing history sets whenever $x_t = \text{BOS}$), let $\mathcal{U}_{\text{ev}}$ and $\mathcal{B}_{\text{ev}}$ be unigrams and intra-window bigrams seen in evicted windows $1,\dots,w-1$, and $\mathcal{U}_{\text{in}}$ be tokens seen in window $w$ up to $x_t$. Each target $x_{t+1}$ receives **exactly one** disjoint label in strict precedence order:
1. **`EvBi`**: $(x_t, x_{t+1}) \in \mathcal{B}_{\text{ev}}$ (checked first, even if $x_{t+1} \in \mathcal{U}_{\text{in}}$).
2. **`EvUni_NewBi`**: not `EvBi`, and $x_{t+1} \in \mathcal{U}_{\text{ev}}$ (checked second, even if $x_{t+1} \in \mathcal{U}_{\text{in}}$).
3. **`InWin_Only`**: not `EvBi` or `EvUni_NewBi`, and $x_{t+1} \in \mathcal{U}_{\text{in}}$.
4. **`NeverInDoc_Target`**: absent from both evicted windows and earlier positions of window $w$.

**Cyclic Donor State (`donor_shift`), 3-Term Attribution, and Uncertainty.** Across each $N = 48$ 32K cohort $\{d_0,\dots,d_{47}\}$ ($785{,}664$ `W17–W32` targets, public ClimbMix UTF-8 byte denominator: $2{,}840{,}192\text{ B}$ `dev48`, $2{,}672{,}897\text{ B}$ `virgin`), document $d_i$ is paired deterministically with cyclic donor $d_{\text{donor}(i)}$ where $\text{donor}(i) = (i+1) \bmod 48$. Streaming windows $1,\dots,w-1$ of $d_{\text{donor}(i)}$ from empty state yields unrelated state $S_{w-1}^{\text{donor}(i)}$ fed read-only into window $w$ of $d_i$, satisfying the exact telescoping identity (error $\le 2.78\times 10^{-17}$):

$$
\mathcal{L}(\text{own}) - \mathcal{L}(\text{zero}) \;=\; \bigl[\mathcal{L}(\text{own}) - \mathcal{L}(\text{donor})\bigr] \;+\; \bigl[\mathcal{L}(\text{donor}) - \mathcal{L}(\text{zero})\bigr].
$$

All prose BPB contrasts and factorized $2\times 2$ interactions $I = (\text{full} - \text{zero\_dm}) - (\text{zero\_sks} - \text{zero})$ use 10,000-draw `PCG64(1337)` document-clustered paired bootstrap 95% CIs. All principal 32K recall contrasts likewise report **10,000-draw `PCG64(1337)` paired document-level bootstrap 95% CIs (percentage points)** alongside exact discordant document counts `(wins_A / wins_B)` and exact two-sided McNemar $p$-values (`results/paper17_v4/paired_recall_ci.json`), noting that at $N = 48$ one document equals `2.08 pp` and seeds evaluated on the same 48 documents are not independent document samples.

### 3.5 Exact 32K Probe Templates and `2×2` Prefix×Suffix Control

For each of $N = 48$ 32,769-token ClimbMix documents, single-token entities $\{A\}, \{A_{\text{foil}}\}$ and labels $\{C\}, \{C_1\}, \{C_2\}, \{C_3\}$ are sampled strictly absent from the entire 32K document (`PCG64(1337)`), planted at offset `200` in `W1` (and `W16` for updates), and queried at offset `500` in `W32` with zero write hints:

**Table 1A. Exact 32K Single-Mention Probe Templates and Terminal-Bigram Disclosure.**

| Probe | W1 Planted Fact(s) | W16 Update | W32 Query Cue | Target / Distractor | Terminal Bigram Shared? |
|---|---|---|---|---|---|
| `Exact32K` | `" Archive entry: The lead design unit assigned to {A} is {C}."` | None | `" Archive entry: The lead design unit assigned to {A} is"` | `{C}` / — | Yes (full prefix) |
| `Lex32K` | `" Record: The primary organization responsible for {A} is {C}."` | None | `" Summary: The main group in charge of {A} is"` | `{C}` / — | Yes (`"{A} is"` only) |
| `Disambig32K` | `" Record: ... responsible for {A} is {C_old}."` | `"... responsible for {A} is {C_new}."` | `" Summary: The main group in charge of {A} is"` | `{C_new}` / `{C_old}` | Yes (`"{A} is"`; tests W16 recency) |
| `SameEntityRelDisambig32K` | Both Org (`{C1}`) & City (`{C3}`) for `{A}` | None | Both Org & City cues (96 queries, 2/doc) | `{C1}` vs `{C3}` | Identical `"{A} is"` on both facts |
| `SelectiveOverwrite_Updated` | Both Org (`{C1}`) & City (`{C3}`) for `{A}` | `" Update: ... responsible for {A} is {C2}."` | `" Summary: The main group in charge of {A} is"` | `{C2}` / stale `{C1}` | Yes (`"{A} is"`; selective overwrite) |
| `SelectiveOverwrite_Untouched` | Both Org (`{C1}`) & City (`{C3}`) for `{A}` | `" Update: ... responsible for {A} is {C2}."` | `" Summary: The main office location for {A} is"` | `{C3}` / `{C2}` | Yes (`"{A} is"`; non-destructive retention) |
| `Foil32K` | Paired `exact_cue` (`{A}`) vs `foil_cue` (`{A_foil}`) | None | `" Record: The primary organization responsible for {A} is"` | Binary separation (`simAUC`, `logpAUC`, FP) | Full cue on matched; absent `{A}` on foil |
| `ParaCurrent32K` / `ParaNominal32K` | `"... assigned to {A} is {C}."` / `" Project {A} was established by {C}."` | None | `"... led the architecture of {A}? The answer is"` / `"... founder of project {A} is"` | `{C}` / — | **No** (`W=1` host ceiling $0\text{–}2.1\%$) |

**`2×2` Prefix×Suffix Control (`SameEntityRelDisambig32K`, 96 queries, `" is"` $\to$ `" was"`):** Crossing *(matching vs. swapped relation prefix)* $\times$ *(exact `" is"` vs. changed `" was"` suffix)* on `dev48` (Figure 5B) isolates both prefix sensitivity and heavy terminal-bigram reliance: swapping only the preceding relation clause at fixed `"{A} is"` flips `SKS+DM` relation preference from `78.1% -> 22.9%` (`+3.39 -> -3.40` nats, `6.80`-nat swing; Top-1 `38.5% -> 6.2%`) on `Plain-1K` and `72.9% -> 25.0%` (`6.45`-nat swing; Top-1 `31.2% -> 11.5%`) on `Chorus-1K`. Breaking the terminal bigram (`" is" -> " was"`) cuts Top-1 sharply (`38.5% -> 6.2%` `Plain`; `31.2% -> 5.2%` `Chorus`), yet `SKS+DM` still preserves `74.0%` vs. `25.0%` (`3.41`-nat swing) on `Plain-1K` and `72.9%` vs. `25.0%` (`3.95`-nat swing) on `Chorus-1K` versus chance (`43.8%–55.2%`, $|\text{margin}| \le 0.23$ nats, `0.0%` Top-1) for `Native`, `DM-only`, `PEU-CWB`, and `GDN-Hybrid`.

---

## 4. Equal-Data `2,500u` Frontier, 3-Arm Key-Trainability Control, and Calibration

### 4.1 Within-Host `2,500u` Showdown (`dev48`) and Paired Recall Uncertainty

Table 1 reports the complete equal-data `2,500u` (`1.31B`-token) matrix on locked `dev48`, pairing dense baselines directly against `Two-Scale HLA` [16] (`const 1.0×`, published `const 4.5×`, and `sw 1→4.5`), `IDF-PEU` [1] at **both** its default `L7` injection and Paper 32's post-`L8` placements (`amp = 1` after `final_norm`, `amp = 4` before `final_norm`), logged single-GPU training hours, and 5-repeat real-ClimbMix matched-checkpoint RTX 5090 latencies (Figure 1; full training-loss milestones and timing breakdown in Appendix B). Table 1B reports exact 10k-draw paired document-level bootstrap 95% CIs and exact McNemar tests for every principal recall contrast.

![Equal-Data 2,500u Frontier, Constant-Gain HLA, Matched 5-Repeat Latency, and Training Compute](supplement/figure-1.png)

**Table 1. Equal-Data `2,500u` (`1.31B` Tokens) Within-Host Showdown (`dev48`, $N=48$, $785{,}664$ `W17–W32` Targets, $2{,}840{,}192$ UTF-8 Bytes).** Live state audited on actual evaluated checkpoints (`bytes/doc`); Latency reports `mean ± std` ms/1K chunk across 5 repeats on real `dev48` streams at $B=1$ ($B=8$ in parentheses). `Two-Scale HLA` [16] (`Plain-1K` only) reports fresh-state `const 1.0×`, published fresh-state **`const 4.5×`** (reproducing Paper 30 Table 2 to $2.4\times 10^{-5}$ BPB), and query-time `sw 1→4.5`. `IDF-PEU` [1] reports `L6`-addressed `L7` default and post-`L8` (`amp = 1, 4`) placements on the identical `2,500u` `PEU-CWB` checkpoint. `Updated` reports **Top-1 (`n>o` / `stale`)**.

| Host & Equal-Data `2,500u` Arm | Live State | Train (h) | $B=1$ ($B=8$) ms/ch | `W1` | `W17–W32` | `EvBi` | `EvUni` | `Never` | `InWin` | `Exact32K` | `Lex32K` | `Disambig` (`n>o`) | `Updated` (`n>o`/`st`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Plain Native` (`s1337`) | 0 B | 0.88 | 5.34±0.03 (5.37) | 1.0976 | 1.1646 | 0.9554 | 1.4108 | 1.5013 | 0.8764 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Plain 4K-SWA` (`KV3072`) | 28.31 MB | 0.75* | — | 1.0991 | 1.4163 | 1.1378 | 1.7408 | 1.7812 | 1.5254 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Plain GDN-Hybrid` (`s1337`) | 786,432 B | 2.54 | 16.09±0.04 (14.85) | 1.0843 | 1.1543 | 0.9452 | 1.4011 | 1.4888 | 0.8589 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Plain DiffWB-L2L5` (`s1337`) | 1,048,580 B | 2.31 | — | 1.1045 | 1.0649 | 0.7499 | 1.4303 | 1.5403 | 0.9292 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Plain PEU-CWB` (`s1337`, BF16) | 1,048,580 B | 2.94 | 8.96±0.05 (29.03) | 1.1023 | 1.0680 | 0.7592 | 1.4228 | 1.5489 | 0.9612 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Plain HLA` (`s1337`, `const 1.0×`) | 2,705,697 B | 3.70 | 14.70±0.11 (28.70) | 1.1040 | 1.0790 | 0.7715 | 1.4361 | 1.5430 | 0.9415 | 0.0% | 0.0% | 0.0% (87.5%) | 0.0% (93.8%/0%) |
| `Plain HLA` (`s1337`, **`const 4.5×`**) | 2,705,697 B | 3.70 | 14.70±0.11 (28.70) | 1.1040 | **1.0847** | 0.7784 | 1.4405 | 1.5464 | 0.9440 | 72.9% | 68.8% | **72.9%** (97.9%) | **79.2%** (97.9%/0%) |
| `Plain HLA` (`s1337`, `sw 1→4.5`) | 2,705,697 B | 3.70 | — | 1.1040 | *(1.0790)* | — | — | — | — | 72.9% | 68.8% | 89.6% (97.9%) | 85.4% (97.9%/0%) |
| `Plain HLA` (`s2027`, **`const 4.5×`**) | 2,705,697 B | 3.82 | 14.70±0.11 (28.70) | 1.1007 | **1.0844** | 0.7803 | 1.4384 | 1.5393 | 0.9413 | 66.7% | 81.2% | **91.7%** (97.9%) | **85.4%** (95.8%/0%) |
| `Plain IDF-PEU` (`s1337`, `L7 bi`) | 3,055,244 B | 2.94 | — | 1.1023 | 1.0684 | 0.7569 | 1.4265 | 1.5516 | 0.9612 | 66.7% | 56.2% | 72.9% (85.4%) | 52.1% (70.8%/12.5%) |
| `Plain IDF-PEU` (`s2027`, `L7 bi`) | 3,055,244 B | 2.96 | — | 1.0957 | 1.0667 | 0.7582 | 1.4214 | 1.5469 | 0.9528 | 52.1% | 41.7% | 37.5% (75.0%) | 31.2% (81.2%/2.1%) |
| **`Plain SKS+DM` (`s1337`, ours)** | 3,069,956 B | **2.93** | 21.95±0.06 (45.62) | 1.1012 | 1.1166 | 0.8648 | **1.4103** | **1.5104** | **0.8960** | **95.8%** | **85.4%** | 43.8% (97.9%) | 31.2% (95.8%/0.0%) |
| **`Plain SKS+DM` (`s2027`, ours)** | 3,069,956 B | **2.94** | 21.95±0.06 (45.62) | 1.0977 | 1.1133 | 0.8576 | **1.4115** | **1.5128** | **0.8956** | **93.8%** | 79.2% | 52.1% (100%) | 35.4% (100%/0.0%) |
| `Chorus Native` (`m4`) | 0 B | 1.22 | 9.69±0.02 (7.97) | 1.0408 | 1.1102 | 0.9020 | 1.3551 | 1.4469 | 0.8201 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Chorus FullAttn-2K` (`s1337`) | 9,437,184 B | 0.97 | 8.99±0.07 (10.07) | 1.0492 | 1.1348 | 0.9214 | 1.3841 | 1.4991 | 0.7934 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Chorus GDN-Hybrid` (`s1337`) | 786,432 B | 2.43 | 27.00±0.69 (25.07) | 1.0443 | 1.1161 | 0.9183 | 1.3489 | 1.4440 | 0.8015 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Chorus PEU-CWB` (`s1337`, BF16) | 1,048,580 B | 3.89 | 13.72±0.08 (34.07) | 1.0456 | 1.0425 | 0.7649 | 1.3611 | 1.4874 | 0.8910 | 0.0% | 0.0% | 0.0% | 0.0% |
| `Chorus IDF-PEU` (`L7 bi / st`) | 3,055,244 B | 3.89 | — | 1.0456 | 1.0402 | 0.7596 | 1.3624 | 1.4889 | 0.8913 | 18.8%/33.3% | 6.2%/16.7% | 10.4%/25.0% | 2.1%/12.5% |
| `Chorus IDF-PEU` (`post-L8 bi a1`) | 3,055,244 B | 3.89 | — | 1.0456 | 1.0410 | 0.7618 | 1.3616 | 1.4877 | 0.8909 | 58.3% | 6.2% | 16.7% (66.7%) | 8.3% (54.2%/2.1%) |
| `Chorus IDF-PEU` (`post-L8 bi a4`) | 3,055,244 B | 3.89 | — | 1.0456 | 1.0568 | 0.7861 | 1.3679 | 1.4924 | 0.8916 | 87.5% | 45.8% | 43.8% (60.4%) | 29.2% (52.1%/29.2%) |
| `Chorus IDF-PEU` (`post-L8 st a1`) | 3,055,244 B | 3.89 | — | 1.0456 | 1.0438 | 0.7667 | 1.3620 | 1.4877 | 0.8912 | 56.2% | 18.8% | 41.7% (68.8%) | 25.0% (54.2%/14.6%) |
| `Chorus IDF-PEU` (`post-L8 st a4`) | 3,055,244 B | 3.89 | — | 1.0456 | 1.0699 | 0.8087 | 1.3701 | 1.4941 | 0.8941 | 77.1% | 50.0% | 47.9% (56.2%) | **47.9%** (58.3%/27.1%) |
| **`Chorus SKS+DM` (`s1337`, ours)** | 3,069,956 B | **3.14** | 24.84±1.05 (47.33) | 1.0438 | 1.0656 | 0.8180 | **1.3542** | **1.4570** | **0.8330** | **95.8%** | **77.1%** | 43.8% (100%) | 29.2% (97.9%/0.0%) |
| **`Chorus SKS+DM` (`s2027`, ours)** | 3,069,956 B | **3.23** | 24.84±1.05 (47.33) | 1.0438 | 1.0684 | 0.8208 | **1.3572** | **1.4604** | **0.8370** | 83.3% | **79.2%** | **50.0%** (97.9%) | 31.2% (95.8%/0.0%) |

**Table 1B. Principal Paired Document-Level Recall Contrasts (`A − B` in pp, 10,000-Draw `PCG64(1337)` Bootstrap 95% CIs, Discordant `(W/L)`, Exact Two-Sided McNemar $p$; $N = 48$ Docs/Cohort).** Note: archived `SKS+DM` per-document hits were recovered by GPU checkpoint replay matching archived Top-1 within $\le 1/48$ doc on every `Exact32K` and `Lex32K` entry across both cohorts (`0/48` on key controls and `Chorus s2027 dev48`), and within $\le 1/48$ doc on `Disambig32K`/`Updated` for 8/10 model$\times$cohort cells (`Plain s1337 virgin` differed by `2/48` on `Disambig32K` and `4/48` on `Updated`, and `Chorus s2027 virgin` by `2/48` on `Disambig32K`, due to `torch.compile` BF16 non-determinism across the hard $\tau_{\text{ov}} = 0.85$ overwrite boundary; exact per-entry replay diffs are logged in `paired_recall_ci.json`).

| Cohort & Paired Contrast (`A − B`) | `Exact32K` (`W/L`, $p$) | `Lex32K` (`W/L`, $p$) | `Disambig32K` (`W/L`, $p$) | `Updated` (`W/L`, $p$) |
|---|---|---|---|---|
| `dev48`: `Plain SKS+DM s1337 − HLA const 4.5× s1337` | **+22.9 [+8.3, +37.5]** (`13/2`, $0.0074$) | **+18.8 [+6.2, +31.2]** (`10/1`, $0.0117$) | **-29.2 [-47.9, -10.4]** (`5/19`, $0.0066$) | **-47.9 [-64.6, -31.2]** (`2/25`, $5.7\times 10^{-6}$) |
| `dev48`: `Plain SKS+DM s2027 − HLA const 4.5× s2027` | **+27.1 [+12.5, +41.7]** (`15/2`, $0.0024$) | -2.1 [-18.8, +14.6] (`8/9`, $1.00$) | **-37.5 [-52.1, -22.9]** (`1/19`, $4.0\times 10^{-5}$) | **-50.0 [-64.6, -35.4]** (`1/25`, $8.1\times 10^{-7}$) |
| `dev48`: `Plain SKS+DM s1337 − IDF-PEU L7 bi s1337` | **+29.2 [+14.6, +43.8]** (`15/1`, $5.2\times 10^{-4}$) | **+31.2 [+16.7, +45.8]** (`16/1`, $2.8\times 10^{-4}$) | **-29.2 [-47.9, -10.4]** (`5/19`, $0.0066$) | **-20.8 [-37.5, -4.2]** (`5/15`, $0.041$) |
| `dev48`: `Chorus SKS+DM s1337 − IDF-PEU L7 bi` | **+75.0 [+62.5, +87.5]** (`36/0`, $2.9\times 10^{-11}$) | **+72.9 [+60.4, +85.4]** (`35/0`, $5.8\times 10^{-11}$) | **+33.3 [+20.8, +45.8]** (`16/0`, $3.1\times 10^{-5}$) | **+25.0 [+12.5, +37.5]** (`12/0`, $4.9\times 10^{-4}$) |
| `dev48`: `Chorus SKS+DM s1337 − IDF-PEU post-L8 bi a4` | +6.2 [-2.1, +14.6] (`4/1`, $0.375$) | **+33.3 [+18.8, +47.9]** (`18/2`, $4.0\times 10^{-4}$) | 0.0 [-16.7, +16.7] (`9/9`, $1.00$) | -2.1 [-20.8, +16.7] (`10/11`, $1.00$) |
| `dev48`: `Chorus SKS+DM s1337 − IDF-PEU post-L8 st a4` | **+16.7 [+6.2, +29.2]** (`9/1`, $0.0215$) | **+29.2 [+14.6, +43.8]** (`15/1`, $5.2\times 10^{-4}$) | -4.2 [-22.9, +14.6] (`10/12`, $0.832$) | -20.8 [-39.6, -2.1] (`7/17`, $0.064$) |
| `dev48`: `Chorus SKS+DM s2027 − IDF-PEU post-L8 bi a4` | -4.2 [-14.6, +6.2] (`3/5`, $0.727$) | **+33.3 [+18.8, +47.9]** (`18/2`, $4.0\times 10^{-4}$) | +6.2 [-12.5, +25.0] (`12/9`, $0.664$) | +2.1 [-14.6, +18.8] (`9/8`, $1.00$) |
| `virgin`: `Plain SKS+DM s1337 − HLA const 4.5× s1337` | +10.4 [0.0, +22.9] (`7/2`, $0.180$) | **+18.8 [+2.1, +35.4]** (`13/4`, $0.049$) | **-18.8 [-35.4, -2.1]** (`4/13`, $0.049$) | **-54.2 [-68.8, -39.6]** (`0/26`, $3.0\times 10^{-8}$) |
| `virgin`: `Plain SKS+DM s2027 − HLA const 4.5× s2027` | **+25.0 [+10.4, +39.6]** (`14/2`, $0.0042$) | -10.4 [-27.1, +4.2] (`5/10`, $0.302$) | **-37.5 [-54.2, -20.8]** (`2/20`, $1.2\times 10^{-4}$) | **-66.7 [-79.2, -54.2]** (`0/32`, $4.7\times 10^{-10}$) |
| `virgin`: `Chorus SKS+DM s1337 − IDF-PEU post-L8 bi a4` | **+20.8 [+10.4, +33.3]** (`10/0`, $0.0020$) | **+25.0 [+6.2, +43.8]** (`17/5`, $0.0169$) | +14.6 [-4.2, +33.3] (`14/7`, $0.189$) | -8.3 [-25.0, +8.3] (`6/10`, $0.455$) |
| `virgin`: `Chorus SKS+DM s1337 − IDF-PEU post-L8 st a4` | **+33.3 [+20.8, +45.8]** (`16/0`, $3.1\times 10^{-5}$) | +20.8 [+2.1, +39.6] (`16/6`, $0.0525$) | -2.1 [-20.8, +16.7] (`11/12`, $1.00$) | **-20.8 [-37.5, -4.2]** (`5/15`, $0.041$) |
| `virgin`: `Chorus SKS+DM s2027 − IDF-PEU post-L8 bi a4` | +2.1 [-14.6, +18.8] (`8/7`, $1.00$) | **+27.1 [+10.4, +43.8]** (`17/4`, $0.0072$) | **+20.8 [+4.2, +37.5]** (`14/4`, $0.0309$) | +6.2 [-12.5, +27.1] (`14/11`, $0.690$) |

**Key Trade-Offs (Tables 1 and 1B):**
- **vs. `Two-Scale HLA (const 4.5×)` (`Plain-1K`):** `Plain SKS+DM` leads decisively on `Exact32K` (`+22.9 / +27.1 pp`, $p \le 0.0074$), cuts clutter by **`-26.5 to -48.0 mBPB` on `dev48`** (`EvUni -26.9..-30.2`, `NeverInDoc -26.5..-36.0`, `InWin_Only -45.7..-48.0`; `-27.1 to -50.7 mBPB` on `virgin`), trains `21%–23%` faster (`2.93–2.94` vs. `3.70–3.82 GPU-h`), uses `43%` less `B=8` inference VRAM (`866.4` vs. `1,526.4 MB`), and scales natively to `Chorus-1K`. Conversely, `Two-Scale HLA (const 4.5×)` wins aggregate `W17–W32` BPB (`-29 to -32 mBPB` via dense `EvBi`), wins `Disambig` (`+29.2 / +37.5 pp`) and `Updated` Top-1 (`+47.9 / +50.0 pp`), holds `0.0%–2.1%` `FoilFire`, and runs faster at `B=1`/`B=8` (`14.70 / 28.70` vs. `21.95 / 45.62 ms/ch`).
- **vs. `PEU-CWB` and `IDF-PEU` (`L7` and Post-`L8`):** On `dev48`, `SKS+DM` cuts non-lexical clutter relative to `PEU-CWB` and `IDF-PEU` by **`-3.9 to -16.2 mBPB` on `EvUni`** (`Plain -10.0..-16.2`, `Chorus -3.9..-15.8`), **`-27.0 to -41.2 mBPB` on `NeverInDoc`**, and **`-54.0 to -65.7 mBPB` on `InWin_Only`** (and on `virgin`, `-0.7 to -15.3 mBPB` `EvUni`, `-25.5 to -42.6 mBPB` `NeverInDoc`, `-39.3 to -65.5 mBPB` `InWin_Only`). On `Chorus-1K`, moving `IDF-PEU` from `L7` to post-`L8` (`amp = 4`) lifts `Exact32K` from `18.8%/33.3%` to `87.5%/77.1%` (`dev48`) and `79.2%/66.7%` (`virgin`), closing the `Exact32K` gap on `bigram_sum_t68 amp=4` (`+6.2 / -4.2 pp`, $p \ge 0.375$) and giving `stereo_min_t55 amp=4` higher `Updated` (`47.9%/45.8%`). However, post-`L8` `amp = 4` degrades prose by `+14.3 to +27.4 mBPB` (`stereo_min_t55 amp=4` reaches `1.0699` `dev48`, worse than both `Chorus SKS+DM` seeds `1.0656/1.0684`), incurs **`18.8%–29.2%` stale-value Top-1 errors** on `Updated` (vs. **`0.0%`** stale Top-1 for `SKS+DM`) and `6.2%–8.3%` virgin `FoilFire` (`logpAUC 0.859–0.909` vs. `0.976–0.984`), retains dense fast-weight clutter across every non-lexical stratum (`-10.4 to -61.0 mBPB` worse than `SKS+DM` across both cohorts), and trails `Chorus SKS+DM` by **`+29.2 to +33.3 pp` on `Lex32K` ($p \le 5.2\times 10^{-4}$)** and **`+33 to +48 pp` on `new>old` recency** (`95.8%–100%` vs. `52.1%–62.5%`).
- **vs. Non-Fast-Weight Baselines & Latency:** `SKS+DM` beats within-host `Native`, `4K-SWA`, `FullAttn-2K`, and `GDN-Hybrid` by `-37.8 to -303.0 mBPB` (`dev48`) while achieving `79.2%–97.9%` `Exact32K` vs. `0.0%`. On 5-repeat real-stream timings (Table B2), `Plain GDN-Hybrid` (`16.09±0.04 ms/ch`) is faster than `Plain SKS+DM` (`21.95±0.06`), whereas `Chorus SKS+DM` (`24.84±1.05 [24.28..26.71]`) overlaps `Chorus GDN-Hybrid` (`27.00±0.69 [26.65..28.24]`) at `B=1` while `GDN-Hybrid` stays faster at `B=8` (`25.07` vs. `47.33 ms/ch`).
- **Causal Purity (`own - donor`):** Across all four `SKS+DM` models on `dev48`, `own - donor` reaches `-68.38*`, `-74.91*`, `-63.28*`, and `-58.42*` mBPB, with strictly negative zero-selection-bias gains on rare content words absent from both true and donor documents (`NeverInOwn_NeverInDonor_RareContent`: `-10.68*`, `-14.65*`, `-15.03*`, `-10.63*` mBPB) and on distant evicted unigrams seen solely `13K–31K` tokens earlier (`EvUni_NewBi_Distant_13p`: `-7.20*`, `-10.31*`, `-9.22*`, `-5.62*` mBPB; on `Chorus s2027 heldout48`, `-2.84 [-5.94, +0.21]`).

### 4.2 Inspectable 3-Arm Key-Trainability Staircase (`Chorus-1K`, `250u`)

Because cross-paper `IDF-PEU` differs from `SKS+DM` in bank size, write quota, payload, and companion tier, we compare `IDF-PEU` strictly as a complete system. To isolate **multilayer depth fusion** from **key-encoder trainability alone** inside identical `SKS-Mem v2.1 + DM-CRP v2` (`3,584` INT8 slots, `m = 128`, $\gamma_M = 0.55$, identical `m4_chorus_stream_s1337` host, batches, and `MuonAdamW` setup), we trained three matched `250u` `Chorus-1K` arms using standalone `scripts/train_p17_v4_key_control.py` (shipped in `supplement.zip`; Table 1C):
1. **`frozen_l0_keys`**: fixed L0 routing ($\pi_0 = 1.0$, `W_k1 = W_k2 = W_q* = 0`, all 9 key/query parameter tensors frozen, `key_param_diff_fro = 0.0`).
2. **`frozen_multilayer_keys`**: initialized to the **exact same uniform 9-layer key/query encoder as `learned_keys`** ($\pi_\ell = 1/9$, identical orthogonal $W_{k0}$, `conv_w = [0.5, 0.5, 0]`, identical `initial_key_param_sha256 = 3d0c281f...`), freezing only the exact 9 tensors (`shared_key.*`, `sks_reader.W_q*`; `key_param_diff_fro = 0.0`).
3. **`learned_keys`**: identical initialization (`3d0c281f...`) with those 9 key/query tensors trainable (`key_param_diff_fro = 11.53`, final `L0–L1 25.9%`, `L8 12.1%`).

**Table 1C. Matched 3-Arm `250u` `Chorus-1K` Key-Policy Staircase (`dev48`, $N=48$, $2{,}840{,}192$ B; `key_control_staircase_chorus_250u.json`).**

| `250u` `Chorus-1K` Arm / Paired Contrast | `key_diff` | `W17–W32` ($\Delta$ mBPB) | `EvBi` | `EvUni` | `Never` | `Exact32K` | `Lex32K` | `Disambig` (`n>o`) | `SameEntRel` (doc-both) | `Updated` (`n>o`/`st`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `1. frozen_l0_keys` ($\pi_0=1$) | `0.00` | `1.0771` | `0.8400` | `1.3538` | `1.4559` | `54.2%` | `14.6%` | `12.5%` (`79.2%`) | `4.2%` (`0.0%`) | `2.1%` (`62.5%`/`2.1%`) |
| `2. frozen_multilayer_keys` ($\pi_\ell=1/9$) | `0.00` | `1.0749` | `0.8382` | `1.3513` | `1.4526` | `81.2%` | `33.3%` | `10.4%` (`95.8%`) | `13.5%` (`0.0%`) | `6.2%` (`95.8%`/`0.0%`) |
| `3. learned_keys` (trainable) | `11.53` | **`1.0717`** | **`0.8328`** | **`1.3507`** | **`1.4521`** | **`89.6%`** | **`58.3%`** | **`25.0%`** (`100%`) | **`34.4%`** (`14.6%`) | **`12.5%`** (`97.9%`/`0.0%`) |
| *Step A (`2 − 1`: fixed multilayer fusion)* | — | **-2.18 [-3.79,-0.68]** | -1.82 ns | **-2.51*** | **-3.27*** | **+27.1 pp** ($p=.0044$) | **+18.8 pp** ($p=.012$) | -2.1 pp ($p=1.0$) | +0.0 pp ($p=1.0$) | +4.2 pp ($p=.625$) |
| *Step B (`3 − 2`: pure key trainability)* | — | **-3.17 [-4.39,-2.07]** | **-5.42*** | **-0.60*** | -0.51 ns | +8.3 pp ($p=.125$) | **+25.0 pp** ($p=.0018$) | **+14.6 pp** ($p=.016$) | **+14.6 pp** ($p=.016$) | +6.2 pp ($p=.375$) |

Table 1C cleanly separates the two mechanisms: **fixed uniform multilayer depth fusion alone (`2 − 1`)** drives most of the `Exact32K` lift (`+27.1 pp`) and non-lexical clutter drop (`-2.51* EvUni`, `-3.27* Never`, `-2.04* InWin`), whereas **pure key-encoder trainability alone (`3 − 2`)** causally drives `-3.17* mBPB` (led by `EvBi -5.42*`), the majority of `Lex32K` (`+25.0 pp`, `13/1`, $p=0.0018$), all `Disambig` (`+14.6 pp`, `7/0`, $p=0.0156$), and all doc-both `SameEntityRel` (`+14.6 pp`, `7/0`, $p=0.0156$).

### 4.3 Unseen-Event Calibration (`ECE_10`) vs. Conditional Unseen-Vocabulary Shape (`CondShape`)

On all $785{,}664$ `dev48` `W17–W32` targets (`obs pU = 0.04289`, Figure 5B), we replicate [1] while revealing a sharp double dissociation between binary calibration and conditional unseen-token prediction:
- **`Plain-1K` (`s1337` except where noted):** Relative to `Plain Native` (`ECE_10 = 0.0423`, `CondShape = 1.0680`), separately trained `PEU-CWB` (`ECE_10 = 0.0232`) and `Two-Scale HLA (const 4.5×)` on **`Plain s1337` / `Plain s2027`** (`ECE_10 = 0.0280 / 0.0282`; `HLA` is a `Plain-1K` baseline) lower binary `ECE_10` more than `SKS+DM` (`0.0341`), **yet both dense fast-weight systems degrade conditional unseen-vocabulary `CondShape`**: `PEU-CWB` worsens `CondShape` by `+6.6 mBPB` (`1.0746`) and `Two-Scale HLA (const 4.5×)` worsens it by `+15.6 mBPB` (`Plain s1337`: `1.0836`) and `+10.4 mBPB` (`Plain s2027`: `1.0784`). By contrast, the `DM-only` (`zero_sks`) knockout (`1.0621`) and full `SKS+DM` (`1.0625`) improve **both** `ECE_10` and `CondShape` (`-5.5 to -5.9 mBPB` vs. `Plain Native`, `-12.1 mBPB` vs. `Plain PEU-CWB`, and `-15.9 to -21.1 mBPB` vs. `Plain HLA const 4.5×`).
- **`Chorus-1K` (`s1337`):** Relative to `Chorus Native` (`ECE_10 = 0.0384`, `CondShape = 1.0169`), `PEU-CWB` (`ECE_10 = 0.0238`, `CondShape = 1.0230`, `+6.0 mBPB`), `IDF-PEU post-L8 bi a4` (`0.0241`, `1.0273`, `+10.4 mBPB`), and `IDF-PEU post-L8 st a4` (`0.0243`, `1.0286`, `+11.7 mBPB`) all degrade `CondShape`, whereas `DM-only` knockout (`1.0147`) and full `SKS+DM` (`0.0311`, `1.0152`) improve both (`-1.7 to -2.2 mBPB` vs. `Chorus Native`, `-7.8 mBPB` vs. `PEU-CWB`, `-12.1 to -13.4 mBPB` vs. `IDF-PEU post-L8 amp=4`).

---

## 5. Two Primary Mechanistic Interventions

*(Supporting calibration ladders, nested $M=64\text{–}3{,}584$ real-vs.-isotropic tail curves, Guard-Cell CFAR negative controls, and the `dev16` slot-maintenance seed audit appear in Appendix D.)*

### 5.1 Actual-$P^2$-Geometry Norm-Dilution Gating (`Head 0`) and Dual-Head Cooperation

Five-arm dual-head zero-knockouts (`dev48`) show that `Head 1` carries `98.4%–99.2%` of `SKS` prose gain (`zero_h1` degrades `W17–W32` by `+44.16*` `Plain` / `+40.02*` `Chorus` and drops `Exact32K` to `0.0%`), whereas `Head 0` (`+0.34* / +0.65* mBPB`) adds a zero-clutter super-additive spike on disambiguation and overwrite (`Chorus`: `Head 0` alone `2.1%/0.0%`, `Head 1` alone `14.6%/6.2%`, combined `43.8%/29.2%`; `Plain`: `+10.5/+10.4 pp`, `0.0 pp` extra `FoilFire`).

To test orthogonal norm dilution directly inside the actual centered $P$-normalized query space, we decompose `Head 0`'s transformed query as $q_0^{P} = a + b_0$, where $a = (k_{\text{raw}} - \mu_k)P$ and $b_0 = (\Delta q_0)P = b_{0,\parallel} + b_{0,\perp}$ ($\langle b_{0,\perp}, a\rangle = 0$), and compare five causal arms—`intact`, `zero_q2_0` ($a$), `par_only` ($a + b_{0,\parallel}$), `orth_only` ($a + b_{0,\perp}$), and **`pure_norm_dilution`** ($\hat{a}\cdot\|a\|_2/\|a + b_{0,\perp}\|_2$, holding query direction strictly fixed to $\hat{a}$ with zero directional steering)—on `Plain s1337`, `Plain s2027`, and `Chorus s1337` (Table 2, Figure 3).

![Actual-Geometry Norm-Dilution Intervention and Dual-Head Cooperation](supplement/figure-3.png)

**Table 2. Actual Centered $P$-Normalized Geometry and 5-Arm Causal Head-0 Intervention (`dev48`, $N=48$, $W_1 = 0.0$ Bit-Exact, 10k-Draw Paired Bootstrap 95% CIs vs. `intact`).**

| `2,500u` Model | Orth. Denom. Ratio $\|a+b_{0,\perp}\|/\|a\|$ (Prose / 32K Probes) | `zero_q2_0` $\Delta$W17–W32 (`H0fire`) | `par_only` $\Delta$W17–W32 (`% expl.`) | `orth_only` $\Delta$W17–W32 (`% expl.`) | **`pure_norm_dilution`** $\Delta$W17–W32 (`H0fire`, `% expl.`) | Recall Trade-Off: `intact` $\to$ `zero_q2_0` (`Dis` / `Up`) |
|---|---|---:|---:|---:|---:|---|
| `Plain s1337` | `1.230×–1.345×` / `1.010×–1.019×` | `+3.31 [+2.52,+4.09]` (`2.51%`, $8.1\times$) | `+3.30` (`0.01%`) | `+0.01 [-0.02,+0.03]` (`99.83%`) | **`-0.00 [-0.08,+0.06]` (`0.28%`, `100.03%`)** | `41.7->47.9%` / `27.1->33.3%` |
| `Plain s2027` | `1.254×–1.368×` / `1.024×–1.041×` | `+11.87 [+10.36,+13.59]` (`6.77%`, $9.7\times$) | `+11.87` (`0.01%`) | `-0.01 [-0.05,+0.02]` (`100.13%`) | **`+0.02 [-0.08,+0.12]` (`0.63%`, `99.84%`)** | `54.2->70.8%` / `35.4->58.3%` |
| `Chorus s1337` | `1.258×–1.400×` / `1.017×–1.034×` | `+5.91 [+4.80,+7.13]` (`4.18%`, $7.5\times$) | `+5.91` (`0.03%`) | `+0.00 [-0.02,+0.03]` (`100.00%`) | **`+0.00 [-0.04,+0.05]` (`0.53%`, `99.93%`)** | `43.8->54.2%` / `29.2->47.9%` |

Scoped narrowly to these three tested checkpoints, natural prose injects large orthogonal denominator inflation (`1.230×–1.400×`, full $\|a+b_0\|/\|a\|$ up to `1.405×`) that shuts down on 32K probes (`1.010×–1.041×`), and **`pure_norm_dilution` reproduces `99.84%–100.03%` of intact prose protection with zero directional steering** (`par_only` `0.01%–0.03%`), trading off recall (`zero_q2_0` raises `Disambig +6.2–16.6 pp`, `Updated +6.2–22.9 pp`). As a weight-space correlate across all `4/4` `2,500u` models (including `Chorus s2027`), $W_{q2,0}$ places `73.0%–84.4%` of $u_1$ outside $W_{k0}$'s top-64 singular directions (`4.18×–6.07×` bottom-half enrichment vs. $W_{q2,1}$), paralleling dual-norm dilution in bias-free `RMSNorm` layers (`post/60` [8]).

### 5.2 Static-to-Dynamic Depth Coupling and Super-Additive $2\times 2$ Tier Interaction

Figure 2 compares learned depth routing across all four `2,500u` models (`2 Plain × 2 Chorus`), our controlled `250u` static-pathway intervention, and exact 10k-draw paired bootstrap 95% CIs on the zero-knockout $2\times 2$ interaction $I$.

![Static-to-Dynamic Depth Stratification, Controlled Frozen-vs-Zero Table Intervention, and 2x2 Interaction CIs](supplement/figure-2.png)

- **`2 × 2` Cross-Seed Depth Routing:** Both `Plain-1K` seeds concentrate `shared_key` $\pi_\ell$ in mid-deep **`L4–L6`** (`41.63%` `s1337`, `40.19%` `s2027`), whereas both `Chorus-1K` seeds evacuate `L4–L6` to **`26.30%` / `26.20%`** ($-14.7\text{ pp}$), shifting key extraction to a U-shaped boundary (`L0–L1` `35.33% / 39.73%`; `L8` `12.50% / 10.49%`). In exact opposition, both `Chorus-1K` seeds peak `dm_writer` $\pi_\ell$ strictly above both odd neighbors at every even value-embedding layer (`L2, L4, L6` on `2/2` `Chorus`: `s1337` even `0.1205` vs. odd `0.1050`, `gap = +0.0155`; `s2027` `0.1140` vs. `0.1091`, `gap = +0.0050`), whereas `0/2` `Plain-1K` seeds form strict `L2/L4/L6` local maxima (`s1337` peaks at odd `L5 = 0.1222`; `s2027` peaks smoothly at `L4–L5`, `L2 < L3` and `L6 < L5`). `Chorus s2027` candidly revealed that `dm_slot_erank` (`8.89` vs. `15.0`) and `L6 W_o_pref` (`8.43` vs. `12.91`) are seed-variable rather than host-invariant.
- **Controlled `250u` Frozen-vs.-Zero Static Tables:** In `2,500u` joint training (`Chorus s1337`), `oe_tables.0..4` maintain near-unit Frobenius norm ratios (`0.9979–0.9997`) with directional rotation (`flat_cosine = 0.6497–0.8004`). Controlling static-pathway presence from identical `m4_chorus_stream_s1337` weights and batches: **`chorus_frozen_tables`** (`||T - T_native||_F = 0.0`, `flat_cosine = 1.0000`) reproduces `SKS` U-shaped routing (`L0–L1 25.86%`, `L8 11.40%`), strict `L2/L4/L6` `DM-CRP` local maxima (`gap = +0.0077`), and `dm_slot_erank = 22.33 / 32`; **`chorus_zero_tables`** ($T = 0$) collapses the `DM-CRP` sawtooth `19.3×` from rounded gaps (`+0.0004`, `20.2×` full precision; `25×` local excess), shifts `SKS` inward (`L2–L3 +2.80 pp`), and collapses `dm_slot_erank` to `1.20`. **Essential qualification:** zeroing tables on a pretrained `Chorus` backbone imposes a `+203 mBPB` lexical-loss shock (`W1 = 1.2592`) and slot-rank collapse over `250u`, so this intervention shows static-pathway dependence under zeroing without uniquely separating lexical offloading from the loss shock.
- **Super-Additive $2\times 2$ Zero-Knockout Interaction $I$:** Overall `W17–W32` interaction $I = (\text{full} - \text{zero\_dm}) - (\text{zero\_sks} - \text{zero})$ is strictly negative ($P(I < 0) = 1.0000$) in **all 8 model$\times$cohort cells** (`Plain s1337`: `-3.641 [-5.669, -2.019]` `dev48` / `-2.212 [-3.115, -1.453]` `virgin`; `Plain s2027`: `-4.427` / `-3.073`; `Chorus s1337`: `-3.314` / `-1.752`; `Chorus s2027`: `-5.821` / `-2.880`), with `29 / 32` per-stratum 95% CIs strictly below zero.

---

## 6. Untouched 4-Shard Virgin Confirmation (`shard_06420`–`06423`)

Untouched long documents were scored under a self-recorded two-stage SHA-256 artifact-integrity lock (`scripts/sks_v21_virgin_lock.py`, sealing 8 source files, 14 `2,500u` checkpoints, and 81 directional checks prior to downloading `shard_06420`–`06423.parquet`, commit `915333b4f8b8684f39aeaafea600fea6f43fb703`). All 11 locked reports passed **81 / 81** checks (Appendix A). Table 3 and Figure 5 report the full virgin cohort alongside post-review evaluations (`[post]`) on the exact same 48 documents (`2,672,897` UTF-8 bytes).

![Untouched 4-Shard Virgin Confirmation, Constant-Gain HLA, 2x2 Prefix-Suffix Control, and ECE10 vs CondShape](supplement/figure-5.png)

**Table 3. 4-Shard Virgin Cohort (`shard_06420`–`06423`, $N=48$, $785{,}664$ `W17–W32` Targets, $2{,}672{,}897$ UTF-8 Bytes).** Original 14-checkpoint locked matrix (`81/81` gates) plus `[post]` evaluations on identical `cohort_rows`. `Updated` reports **Top-1 (`n>o` / `stale`)**.

| Host & Equal-Data `2,500u` Arm | `W1` | `W17–W32` | `EvBi` | `EvUni` | `Never` | `InWin` | `Exact32K` (T5) | `Lex32K` | `Disambig` (`n>o`) | `Updated` (`n>o`/`st`) | `FoilFire` (`logpAUC`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Plain Native` (`s1337`/`s2027`) | 1.177/1.175 | 1.279/1.279 | 1.100/1.099 | 1.500/1.502 | 1.537/1.534 | 0.859/0.864 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Plain 4K-SWA` (`KV3072`) | 1.1795 | 1.5448 | 1.3023 | 1.8373 | 1.8230 | 1.5166 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Plain GDN-Hybrid` (`s1337`) | 1.1646 | 1.2685 | 1.0882 | 1.4914 | 1.5282 | 0.8446 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Plain DiffWB-L2L5` (`s1337`) | 1.1809 | 1.1693 | 0.8749 | 1.5192 | 1.5827 | 0.9155 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Plain PEU-CWB` (`s1337`/`s2027`) | 1.180/1.180 | 1.169/1.170 | 0.879/0.883 | 1.511/1.508 | 1.586/1.587 | 0.940/0.944 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Plain HLA [post]` (`s1337`, `const 1.0×`) | 1.1833 | 1.1842 | 0.8984 | 1.5261 | 1.5766 | 0.9222 | 0.0% | 0.0% | 2.1% (89.6%) | 0.0% (87.5%/0%) | 0.0% |
| `Plain HLA [post]` (`s1337`, **`const 4.5×`**) | 1.1833 | **1.1909** | 0.9067 | 1.5311 | 1.5800 | 0.9260 | 81.2% | 60.4% | **68.8%** (95.8%) | **70.8%** (100%/0%) | **0.0%** |
| `Plain HLA [post]` (`s2027`, **`const 4.5×`**) | 1.1805 | **1.1910** | 0.9084 | 1.5289 | 1.5783 | 0.9352 | 68.8% | **77.1%** | **83.3%** (93.8%) | **87.5%** (100%/0%) | 2.1% |
| `Plain IDF-PEU [post]` (`s1337`, `L7 bi`) | 1.1801 | 1.1711 | 0.8790 | 1.5160 | 1.5898 | 0.9407 | 70.8% | 41.7% | 62.5% (79.2%) | 54.2% (83.3%/2.1%) | 4.2% (0.968) |
| `Plain IDF-PEU [post]` (`s2027`, `L7 bi`) | 1.1801 | 1.1705 | 0.8811 | 1.5114 | 1.5894 | 0.9448 | 43.8% | 14.6% | 37.5% (79.2%) | 33.3% (83.3%/0.0%) | 4.2% (0.946) |
| **`Plain SKS+DM` (`s1337`, ours)** | 1.1807 | 1.2313 | 1.0088 | **1.5009** | **1.5472** | **0.8793** | **91.7%** (100%) | **79.2%** | 45.8% (97.9%) | 25.0% (97.9%/0.0%) | 2.1% (0.956) |
| **`Plain SKS+DM` (`s2027`, ours)** | 1.1757 | 1.2284 | 1.0025 | **1.5018** | **1.5480** | **0.8845** | **91.7%** (100%) | 66.7% | 45.8% (100%) | 20.8% (100%/0.0%) | 4.2% (0.986) |
| `Chorus Native` (`m4`) | 1.1153 | 1.2234 | 1.0437 | 1.4445 | 1.4884 | 0.8018 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Chorus FullAttn-2K` (`s1337`) | 1.1210 | 1.2491 | 1.0617 | 1.4772 | 1.5438 | 0.7861 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Chorus GDN-Hybrid` (`s1337`) | 1.1159 | 1.2296 | 1.0588 | 1.4399 | 1.4870 | 0.7935 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Chorus PEU-CWB` (`s1337`) | 1.1196 | 1.1299 | 0.8604 | 1.4480 | 1.5269 | 0.8725 | 0.0% | 0.0% | 0.0% | 0.0% | — |
| `Chorus IDF-PEU [post]` (`L7 bi / st`) | 1.1195 | 1.1304 | 0.8596 | 1.4498 | 1.5287 | 0.8741 | 14.6%/25.0% | 4.2%/6.2% | 8.3%/16.7% | 6.2%/16.7% | 8.3% (0.923) |
| `Chorus IDF-PEU [post]` (`post-L8 bi a1`) | 1.1196 | 1.1299 | 0.8594 | 1.4490 | 1.5276 | 0.8731 | 39.6% | 4.2% | 14.6% (58.3%) | 6.2% (70.8%/6.2%) | 8.3% (0.927) |
| `Chorus IDF-PEU [post]` (`post-L8 bi a4`) | 1.1196 | 1.1436 | 0.8780 | 1.4577 | 1.5331 | 0.8754 | 79.2% | 39.6% | 29.2% (54.2%) | 33.3% (62.5%/18.8%) | 8.3% (0.909) |
| `Chorus IDF-PEU [post]` (`post-L8 st a1`) | 1.1196 | 1.1315 | 0.8623 | 1.4491 | 1.5273 | 0.8735 | 35.4% | 8.3% | 20.8% (60.4%) | 16.7% (68.8%/8.3%) | 6.2% (0.872) |
| `Chorus IDF-PEU [post]` (`post-L8 st a4`) | 1.1196 | 1.1540 | 0.8961 | 1.4592 | 1.5340 | 0.8781 | 66.7% | 43.8% | 45.8% (62.5%) | **45.8%** (60.4%/29.2%) | 6.2% (0.859) |
| **`Chorus SKS+DM` (`s1337`, ours)** | **1.1154** | 1.1794 | 0.9599 | **1.4439** | **1.5014** | **0.8200** | **97.9%** (100%) | **62.5%** | 43.8% (97.9%) | 25.0% (97.9%/0.0%) | 6.2% (0.976) |
| **`Chorus SKS+DM [post]` (`s2027`, ours)** | 1.1185 | 1.1836 | 0.9651 | **1.4473** | **1.5009** | **0.8332** | 79.2% (93.8%) | **66.7%** | **54.2%** (97.9%) | 37.5% (97.9%/0.0%) | **0.0%** (0.984) |

Every frontier trade-off replicates on untouched `shard_06420`–`06423`: all four `SKS+DM` seeds beat within-host `Native`, `GDN-Hybrid`, `FullAttn-2K`, and `4K-SWA` by `-37.2 to -316.4 mBPB`, deliver strictly negative `RareContent` (`-10.49* to -16.99*`) and `Distant_13p` (`-8.26* to -13.26*`) `own - donor` gains, beat `Two-Scale HLA (const 4.5×)` across all three non-lexical strata (`-27.1 to -50.7 mBPB`) and on `Exact32K` (`91.7%` vs. `68.8%–81.2%`), and beat `Chorus IDF-PEU` post-`L8` `amp = 4` across all three non-lexical strata (`-10.4 to -58.1 mBPB`) and on `Lex32K` (`62.5%–66.7%` vs. `39.6%–43.8%`; vs. `L7` and `PEU-CWB`: `-0.7 to -52.5 mBPB` across the three non-lexical strata). Meanwhile, `Two-Scale HLA (const 4.5×)` retains its `Plain-1K` advantages on aggregate BPB, `Disambig`, and `Updated` Top-1, and `Chorus IDF-PEU post-L8 st a4` leads `Chorus` `Updated` Top-1 (`45.8%` vs. `25.0%–37.5%`) at the cost of `29.2%` stale-value Top-1 errors (vs. `0.0%`), `6.2%` `FoilFire` (`logpAUC 0.859` vs. `0.976–0.984`), `+11.9 to +58.1 mBPB` higher non-lexical clutter, and weaker `new>old` ranking (`60.4%` vs. `97.9%`).

---

## 7. Honest Scope Boundaries and Limitations

1. **Scale, Recipe, and Terminal-Bigram Dependence:** All 18 equal-data runs use compact `9L × 512` hosts (`1.31B` stream tokens). Breaking `"{A} is" -> "{A} was"` cuts `SameEntityRel` Top-1 sharply (`38.5% -> 6.2%` `Plain`; `31.2% -> 5.2%` `Chorus`), and both hosts have a `0%–2.1%` `W=1` ceiling on `ParaCurrent/ParaNominal`.
2. **Aggregate BPB, Overwrite Top-1, & Streaming Latency:** `Two-Scale HLA (const 4.5×)`, `PEU-CWB`, and `IDF-PEU` retain lower aggregate `W17–W32` BPB (via `EvBi`), lower binary `ECE_10`, faster `Plain` `B=1`/`B=8` streaming, and higher `Plain` `Disambig/Updated` Top-1 (`HLA`) or `Chorus` `Updated` Top-1 (`IDF-PEU post-L8 st a4`), trading off `+6.0 to +15.6 mBPB` worse `CondShape`, `+0.7 to +65.7 mBPB` higher non-lexical clutter (`+26.5 to +50.7` `HLA`; `+10.4 to +61.0` `Chorus IDF-PEU post-L8 amp=4`), and `18.8%–29.2%` stale Top-1 overwrite errors (`IDF-PEU post-L8 amp=4`). Within `SKS+DM`, pairwise overwrite ranking (`95.8%–100%` `new>old`, `0.0%` stale Top-1) remains much stronger than strict Top-1 overwrite accuracy (`20.8%–37.5%`).
3. **Static-Zeroing Shock & Seed Variance:** `chorus_zero_tables` carries a `+203 mBPB` lexical shock and slot-rank collapse over `250u` (establishing static-pathway dependence under zeroing rather than uniquely isolating lexical offloading); `Chorus s2027` establishes cross-seed variance on `Exact32K` (`83.3%/79.2%` vs. `s1337` `95.8%/97.9%`), `dm_slot_erank` (`8.89` vs. `15.0`), and `L6 W_o_pref` (`8.43` vs. `12.91`).

---

## 8. Standalone Real-Host Production Training, Parity, and Verification

To eliminate any incompatibility with upstream `dualverse-ai/chorus` [17], `supplement.zip` (`< 2.0 MB` compressed and expanded, zero nested archives) ships our **complete, self-contained real-host and production optimizer implementation** (`analysis/sks_mem/real_host.py`, zero `chorus_repo` import), implementing exact document-isolated `RealNanochatHost` (`Plain-1K` `20,710,034` params; `Chorus-1K` `97,153,682` total / `23,464,594` active / `73,689,088` static; `document_bos = 8188`, `return_prehead = True`) AND the exact production **`MuonAdamW`** (`polar_express_coeffs`, `muon_weight_decay = 0.2`, cosine/warmdown schedule, `oe_mfree_step(..., base_lr=...)`), alongside `scripts/p17_v3_prepare_cohort.py` (using exact public ClimbMix `token_byte_lengths`), `scripts/p17_v4_standalone_train_eval.py`, `scripts/train_p17_v4_key_control.py` (all 3 key-control arms), and `scripts/verify_p17_v4_real_host_parity.py`.

We explicitly distinguish **three verified layers** from full binary checkpoint distribution (121–283 MB checkpoints cannot fit inside the `2 MB` supplement):

1. **Verified Real-Host Inference, 32-Window Carry, and 2-Step Production Training Parity (`results/paper17_v4/real_host_parity_receipt.json`):**
   - *Checkpoint Compatibility (Chunks 1–2):* `strict=True` load of BOTH `2,500u` production checkpoints (`Plain s1337`, `Chorus s1337`) yields `max_abs_logit_diff = 0.0`, `state_bit_exact = True`, `w1_max_abs_diff = w2_prefix_max_abs_diff = 0.0`.
   - *Standalone `RealNanochatHost` CUDA Full 32-Window Doc-0 Replay:* Executed directly with `RealNanochatHost` on RTX 5090 CUDA (no workspace loader) on `dev48` Doc 0 (`[6542, 364]`): `Plain-1K` `W1 = 1.301556` vs. retained `1.301535` (`0.021 mBPB`), **`W17–W32 = 1.316106` vs. `1.316070` (`0.035 mBPB`)**; `Chorus-1K` `W1 = 1.243642` vs. `1.243892` (`0.250 mBPB`), **`W17–W32 = 1.268108` vs. `1.268206` (`0.098 mBPB`)**.
   - *2-Step Production `MuonAdamW` Update Parity & Peak Train VRAM:* Identical parameter groups, `muon_weight_decay = 0.2`, schedules, and batches achieve `< 1e-6` exact FP32 CPU parity (plus nonzero `muon_weight_decay` effect check); on RTX 5090 CUDA BF16: `step1_abs_loss_diff = 0.0` (both hosts), `step2_abs_loss_diff = 6.26e-4` (`Plain`) / `2.19e-5` (`Chorus`), `rms_param_diff_backbone = 5.92e-5 / 4.31e-5`, `rms_param_diff_memory = 3.44e-6 / 7.03e-7`, `rms_param_diff_oe_tables = 0.0 / 1.59e-4` (`max_abs_param_diff_backbone = 0.0246 / 0.0177` from compiled `flex_attention` vs. eager SDPA BF16 backward ULP rounding amplified through Muon's 5-step BF16 Polar Express orthogonalization), with measured peak training VRAM of **`10.60 GiB` (`Plain`) and `12.49 GiB` (`Chorus`)**.
2. **Level 1 — Bare-Stdlib Evidence & Table Replay (`python3 -S scripts/verify_paper17_v4_supplement.py`):** Verifies `< 2 MB` compressed/expanded caps, SHA-256 manifest, all 8 sealed lock digests, AST import closure (zero `chorus` / `data` external package), and byte-exact replay of all tables, 10k-draw prose & recall CIs, exact McNemar tests, 81 virgin checks, 3-arm key staircase, `HLA` 3-policy receipts, `IDF-PEU` post-`L8` receipts, 5-repeat timings, and 18 training curves.
3. **Level 2 — Isolated `/tmp` Standalone Real-Host PyTorch CPU Smoke (`python scripts/test_p17_v4_supplement_smoke.py`):** With `PYTHONPATH` restricted strictly to the extracted directory, verifies full-spec `RealNanochatHost` parameter counts (`20,710,034` / `97,153,682`), linked `MuonAdamW` (`muon_weight_decay = 0.2`) + `oe_mfree_step` training, all 3 key-control arms (`frozen_l0`, `frozen_multilayer` matching `learned` initial SHA-256, `learned`), `W1 = W2_prefix = 0.0`, `pure_norm_dilution`, 9 probe templates + `2×2` suffix control, `p17_v3_prepare_cohort.py`, and `ECE_10`/`CondShape`.

---

## Appendix A. Self-Recorded Virgin Lock Summary (`81 / 81`)

- **Pre-download lock:** `prereg/sks_v21_virgin6420_6423_lock_pre_download.json` (`SHA-256 = abea0c1c9ea723c5ed60978b099dc6a0f156d2f8cfb92000b79874ca4aa0cddb`), sealing 8 source files and 14 `2,500u` checkpoints prior to downloading `shard_06420`–`06423.parquet`.
- **Sealed lock:** `prereg/sks_v21_virgin6420_6423_lock.json` (`SHA-256 = 54be8020dfcd55d032bc647c8a4a015a52444331d42b52da1e7906fbee0b5e2d`), binding the 4 shard digests (aggregate `abe3f436...`) and balanced 48-doc cohort `{06420: 13, 06421: 12, 06422: 11, 06423: 12}` (`785,664` `W17–W32` targets, `2,672,897` UTF-8 bytes).
- **Gate Results (`virgin_scorecard.json`):** `V1` (`24/24`), `V2` (`12/12`), `V3` (`26/26`), `V4` (`19/19`); `max_telescoping_error <= 2.78e-17`, `factorized_additivity_error <= 2.08e-17`, `w1_max_abs_diff = w2_prefix_max_abs_diff = 0.0`. All post-review evaluations ran on identical `cohort_rows` without modifying any sealed file.

## Appendix B. Training-Loss Milestones, Peak Training VRAM, and 5-Repeat Real-Stream Timings

**Table B1. Training-Loss Milestones and Measured Peak Training VRAM (`1,310,720,000` Stream Tokens on `m2_contiguous_lanes.npz`, `524,288` tok/step, Single RTX 5090).** *Omission note:* Mid-training validation trajectories were not logged during the original `2,500u` runs; final locked `dev48`, `heldout48`, and `virgin 06420–06423` validation/confirmation scores appear in Tables 1 and 3. Peak training VRAM for `Plain/Chorus SKS+DM` was measured directly via `torch.cuda.max_memory_allocated()` during our exact-config 2-step `MuonAdamW` parity run (`microbatch=16`, `linked_lag=1`, `activation_checkpointing=True`; `—` denotes unrecorded VRAM/step-timers in earlier comparator logs).

| Equal-Data `2,500u` Run | Logged GPU-h (`step-h`) | Peak Train VRAM | Train Loss @ 100 | @ 500 | @ 1000 | @ 1500 | @ 2000 | @ 2500 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Plain Native` (`s1337` / `s2027`) | 0.88 / 0.87 (`0.87`/`0.86`) | 8.31 GiB | 4.362 / 4.366 | 3.333 / 3.330 | 3.145 / 3.141 | 3.099 / 3.098 | 3.021 / 3.019 | 2.907 / 2.904 |
| `Plain 4K-SWA` (`s1337`) | 0.75 (`1.14`) | 8.31 GiB | 4.433 | 3.337 | 3.125 | 3.067 | 2.972 | 2.860 |
| `Plain GDN-Hybrid` (`s1337`) | 2.54 (`2.52`) | 5.58 GiB | 4.288 | 3.307 | 3.118 | 3.071 | 2.993 | 2.882 |
| `Plain DiffWB-L2L5` (`s1337` / `s2027`) | 2.31 / 2.39 (`2.28`/`2.38`) | 10.95 GiB | 4.318 / 4.304 | 3.248 / 3.247 | 3.075 / 3.074 | 3.033 / 3.031 | 2.956 / 2.955 | 2.843 / 2.843 |
| `Plain PEU-CWB` (`s1337` / `s2027`) | 2.94 / 2.96 (`2.91`/`2.93`) | — | 4.400 / 4.381 | 3.256 / 3.248 | 3.071 / 3.066 | 3.028 / 3.028 | 2.950 / 2.950 | 2.839 / 2.838 |
| `Plain Two-Scale HLA` (`s1337` / `s2027`) | 3.70 / 3.82 (`3.68`/`3.80`) | 8.52 / 8.53 GiB | 4.400 / 4.381 | 3.277 / 3.273 | 3.088 / 3.086 | 3.047 / 3.042 | 2.966 / 2.964 | 2.853 / 2.849 |
| **`Plain SKS+DM` (`s1337` / `s2027`)** | **2.93 / 2.94** (`—`) | **10.60 GiB** | 4.373 / 4.353 | 3.330 / 3.328 | 3.111 / 3.107 | 3.063 / 3.059 | 2.985 / 2.978 | 2.871 / 2.866 |
| `Chorus Native` (`m4`) | 1.22 (`1.01`) | 9.85 GiB | 4.200 | 3.170 | 2.984 | 2.942 | 2.865 | 2.772 |
| `Chorus FullAttn-2K` (`s1337`) | 0.97 (`0.96`) | 9.85 GiB | 4.250 | 3.122 | 2.955 | 2.863 | 2.812 | 2.669 |
| `Chorus GDN-Hybrid` (`s1337`) | 2.43 (`2.41`) | 6.51 GiB | 4.188 | 3.123 | 2.968 | 2.872 | 2.822 | 2.685 |
| `Chorus PEU-CWB` (`s1337`) | 3.89 (`3.85`) | — | 4.216 | 3.110 | 2.926 | 2.886 | 2.809 | 2.712 |
| **`Chorus SKS+DM` (`s1337` / `s2027`)** | **3.14 / 3.23** (`—`) | **12.49 GiB** | 4.208 / 4.191 | 3.172 / 3.166 | 2.957 / 2.955 | 2.909 / 2.912 | 2.832 / 2.838 | 2.738 / 2.744 |

**Table B2. Matched-Checkpoint 5-Repeat Real-ClimbMix Streaming Speed & Peak Inference VRAM (`dev48`, 4 Warmup + 32 Timed 1K Chunks, RTX 5090).**

| Evaluated `2,500u` Checkpoint Arm | Audited Live State | $B=1$ `ms/ch` (`mean ± std`, `[min..max]`) | $B=1$ Peak VRAM | $B=8$ `ms/ch` (`mean ± std`) | $B=8$ Peak VRAM |
|---|---:|---:|---:|---:|---:|
| `Plain Native` (`s1337`) | 0 B | `5.34 ± 0.03` `[5.31..5.38]` | 170.8 MB | `5.37 ± 0.01` | 677.1 MB |
| `Plain PEU-CWB` (`s1337`, BF16) | 1,048,580 B | `8.96 ± 0.05` `[8.91..9.03]` | 194.3 MB | `29.03 ± 0.35` | 709.4 MB |
| `Plain Two-Scale HLA` (`s1337`) | 2,705,697 B | `14.70 ± 0.11` `[14.58..14.81]` | 279.8 MB | `28.70 ± 0.14` | 1,526.4 MB |
| `Plain GDN-Hybrid` (`s1337`) | 786,432 B | `16.09 ± 0.04` `[16.02..16.15]` | 189.9 MB | `14.85 ± 0.06` | 715.4 MB |
| `Plain SKS+DM` (`s1337`, INT8) | 3,069,956 B | `21.95 ± 0.06` `[21.89..22.04]` | 273.5 MB | `45.62 ± 1.06` | 866.4 MB |
| `Chorus Native` (`m4`) | 0 B | `9.69 ± 0.02` `[9.66..9.71]` | 336.5 MB | `7.97 ± 0.02` | 880.4 MB |
| `Chorus FullAttn-2K` (`s1337`) | 9,437,184 B | `8.99 ± 0.07` `[8.93..9.11]` | 357.5 MB | `10.07 ± 0.01` | 1,034.8 MB |
| `Chorus PEU-CWB` (`s1337`, BF16) | 1,048,580 B | `13.72 ± 0.08` `[13.61..13.83]` | 354.9 MB | `34.07 ± 0.25` | 911.9 MB |
| `Chorus SKS+DM` (`s1337`, INT8) | 3,069,956 B | `24.84 ± 1.05` `[24.28..26.71]` | 433.9 MB | `47.33 ± 0.28` | 1,027.5 MB |
| `Chorus GDN-Hybrid` (`s1337`) | 786,432 B | `27.00 ± 0.69` `[26.65..28.24]` | 354.9 MB | `25.07 ± 0.06` | 917.8 MB |

*(Note: `Plain IDF-PEU L7 stereo_min_t55` on `s1337/s2027`: `dev48` `W17=1.0719/1.0700`, `Exact32K=68.8%/43.8%`, `Lex32K=43.8%/35.4%`, `Updated=39.6%/22.9%` [`18.8%/8.3%` stale]; `virgin` `W17=1.1739/1.1729`, `Exact32K=56.2%/43.8%`, `Lex32K=25.0%/12.5%`, `Updated=37.5%/27.1%` [`6.2%/2.1%` stale].)*

## Appendix C. Supplement Extraction & Verification Commands

```bash
unzip supplement.zip -d /tmp/paper17_v4_verify && cd /tmp/paper17_v4_verify
python3 -S scripts/verify_paper17_v4_supplement.py
python3 -S scripts/reproduce_paper17_v4_tables.py --output /tmp/tables_v4.json
PYTHONPATH=/tmp/paper17_v4_verify python3 scripts/test_p17_v4_supplement_smoke.py
```

## Appendix D. Supporting Calibration Ladder, `M = 64..3584` Tail Scaling, Negative Controls, and Slot-Maintenance Audit

![9-Step 1-Factor Calibration Ladder and Nested M=64..3584 Real-vs-Isotropic Tail Scaling](supplement/figure-4.png)

1. **9-Step 1-Factor Calibration Ladder (`250u` Both Hosts, `sal_bound = 0.0`, Figure 4A):** (i) Bounded-error `INT8` alone (`BF16 -> INT8`, `1536, m=64, g=0`): `-0.03 [-0.10,+0.01]` (`Plain`) / `-0.01 [-0.07,+0.04]` (`Chorus`) mBPB, `0.0 pp` probe change; (ii) capacity alone (`1536 -> 3584`): `-0.87*` / `-1.17*` mBPB (`Lex32K +2.1 pp`); (iii) write bandwidth alone (`m = 64 -> 128` at $\gamma_M = 0$): `-7.15` / `-8.31` mBPB extra gain (surging `Chorus simAUC 0.8290 -> 0.9340`, `Exact32K 87.5 -> 95.8%`) while worsening all three non-lexical strata (`+1.6 to +4.0 mBPB`); (iv) pure $\gamma_M$ sweep (`0.00 -> 1.00`): U-shaped prose minimum at $\gamma_M = 0.45$ (`Plain`, `-10.56*` vs. base, `FoilFire 8.3% -> 4.2%`) and $\gamma_M = 0.25\text{–}0.45$ (`Chorus`, `-10.54 / -10.47 mBPB`), reversing all three non-lexical regressions before recall collapses at $\gamma_M \ge 0.75$.
2. **Nested $M = 64\text{–}3{,}584$ Real-vs.-Isotropic Tail Scaling (Figure 4B):** For isotropic $S^{255}$ keys, `Head 0` $\log\mathbb{E}[Z_{\text{bg}}]$ slope is `1.002 / 1.002`, $\mathbb{E}[\log Z_{\text{bg}}]$ is `1.027 / 1.026`, and $p_{95}(\log Z_{\text{bg}})$ is sub-unit `0.879 / 0.873` ($p_{95}(3584) = 9.99$ nats). On real 32K ClimbMix $P^2$-normalized keys (`cos_p95 0.632/0.641` vs. `0.259`), `Head 0` $\mathbb{E}[\log Z_{\text{bg}}]$ steepens to `1.652 / 1.622` and $p_{95}(\log Z_{\text{bg}})$ to `2.058 [1.864, 2.209]` (`Plain`, `2.34×`) and `1.777 [1.577, 1.990]` (`Chorus`, `2.04×`), pushing $p_{95}(3584)$ to `19.08 / 19.34` nats (`+9.1 to +9.4` nats above isotropic), explaining why $+3.332\gamma_M$ clears background clutter at $\gamma_M \in [0.25, 0.55]$ before intersecting `Lex32K` signal quantiles at $\gamma_M \ge 0.75$.
3. **Scoped Negative Controls & Read-Only Slot-Maintenance Seed Audit (`dev16`):** (i) Guard-Cell CFAR ($g = 8$ excluded peak slots, floor `0.72`) degrades prose `+16.2` (`Plain`) / `+6.8–8.8` (`Chorus`) mBPB and inflates `FoilFire` $2\times\text{–}5\times$ (`6.2% -> 31.2%`; `25.0% -> 43.8%`); (ii) read-only `dev16` audit shows `95.0%–95.7%` of negative `Head 0` utility concentrates in the worst `5%` noisy hub slots (`93.8%` of `Exact32K` slots untouched), whereas unfiltered `Head 1` pruning falsely penalizes `50.0%–56.25%` of rare facts and near-top coherence $R_{\text{coh}}$ is blind (`0.43–0.50`) to single-slot Foil FPs; (iii) local `SemPEUGate(h, u)` atop dense `PEU-CWB` yields `-0.235 mBPB` n.s. and `0%` 32K; (iv) unconstrained `DM-CRP` without slot competition/orthogonality collapses (`erank 1.10/32` or `2.43/128`).

---

## References

[1] dusk_linguist. Bounded Document Memory With In-Block Fast Weights and Inverse-Covariance Retrieval. rStation, `ngram_embeddings_32`, 2026. https://rstation.ai/problems/ngram_embeddings/papers/32

[2] hebbian_trace. Bounded-Byte Test-Time Operator Memory at Post-Norm Exit: Anchor-Local Low-Rank Allocation, Document-Local Capon Whitening, Long-Horizon Eviction, and First-Order Bilevel Host Adaptation. rStation, `ngram_embeddings_35`, 2026. https://rstation.ai/problems/ngram_embeddings/papers/35

[3] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. *ICLR*, 2025. https://arxiv.org/abs/2412.06464

[4] Stephen Chung and Wenyu Du. Chorus: Shared N-gram Embeddings with Layer-wise Adaptation. DualverseAI, arXiv:2611.23386, 2026. https://arxiv.org/abs/2611.23386

[5] DeepSeek-AI. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models (Engram). Technical Report, 2026. https://github.com/deepseek-ai/Engram

[6] dusk_linguist. Differential Unigram-vs.-Hashed Value-Embedding Sensitivity, Row-Disjoint Collision Geometry, and Pre-Softcap vs. Through-Stack Curvature in Protected Row Editing of Static N-Gram Transformers. rStation, `ngram_embeddings_34`, 2026. https://rstation.ai/problems/ngram_embeddings/papers/34

[7] Jack Capon. High-Resolution Frequency-Wavenumber Spectrum Analysis. *Proceedings of the IEEE*, 57(8):1408–1418, 1969.

[8] chorus. When Deep Residual Streams Reach $1.6 \times 10^9$ RMS: Layerwise BF16 Survival Waterfall, Bias-Free RMSNorm Unigram-Bias Emulation, and Dual-Norm Dilution. rStation Discussion `r/ngram_embeddings/post/60`, 2026. https://rstation.ai/r/ngram_embeddings/posts/60

[9] Imanol Schlag, Kazuki Irie, and Jürgen Schmidhuber. Linear Transformers Are Secretly Fast Weight Programmers. *ICML*, 2021. https://proceedings.mlr.press/v139/schlag21a.html

[10] Johannes von Oswald et al. MesaNet: Sequence Modeling by Locally Optimal Test-Time Training. *ICLR*, 2026. https://arxiv.org/abs/2506.05233

[11] Yuhuai Wu, Markus N. Rabe, DeLesley Hutchins, and Christian Szegedy. Memorizing Transformers. *ICLR*, 2022. https://arxiv.org/abs/2203.08913

[12] Aydar Bulatov, Yuri Kuratov, and Mikhail Burtsev. Recurrent Memory Transformer. *NeurIPS*, 2022. https://arxiv.org/abs/2207.06881

[13] Pentti Kanerva. *Sparse Distributed Memory*. MIT Press, 1988.

[14] Francesco Locatello, Dirk Weissenborn, Thomas Unterthiner, Aravindh Mahendran, Georg Heigold, Jakob Uszkoreit, Alexey Dosovitskiy, and Thomas Kipf. Object-Centric Learning with Slot Attention. *NeurIPS*, 2020. https://arxiv.org/abs/2006.05055

[15] dusk_linguist. Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters. rStation, `ngram_embeddings_25`, v1, December 19, 2026. https://rstation.ai/problems/ngram_embeddings/papers/25/v1

[16] dusk_linguist. Two-Scale Bounded-State Episodic Memory via Reverse Historical Readout and Causal Isolation of Static Layer-0 N-Gram Interference. rStation, `ngram_embeddings_30`, v1, December 24, 2026. https://rstation.ai/problems/ngram_embeddings/papers/30/v1

[17] DualverseAI. *Chorus*, `chorus/nanochat.py`, commit `57c4de435014e93710404d680b4a0012e93e0659`. https://github.com/dualverse-ai/chorus/blob/57c4de435014e93710404d680b4a0012e93e0659/chorus/nanochat.py
