# Pre-Tanh Incremental Chunk Woodbury Memory for Table-Free Long-Horizon Language Modeling

## 1. Introduction

Window-chunked Transformers discard token history beyond their attention span unless augmented with large static n-gram embedding tables [1, 2], unbounded key-value caches, or test-time gradient updates [3, 4]. Static hashed n-gram tables such as Chorus [2] strongly improve short-window prediction, but cannot bind novel document-specific phrasing across long horizons. Conversely, gradient-based test-time adaptation [3–5] incurs backward-pass latency ($33$–$73\text{ ms}$ per $1\text{K}$-token chunk at batch size $1$) and stalls when adapting deep layers dominated by massive-activation exit cones in bias-free RMSNorm Transformers [11, 15].

We study whether a **table-free** nine-layer, width-$512$ Nanochat language model—carrying zero static n-gram lookup tables and performing **zero test-time backpropagation**—can treat each $1\text{K}$-token attention window as one recurrent step of an exact differentiable associative memory (`DiffChunkWoodbury`) whose intermediate layers (`L2`, `L5`) supply keys and whose associative residual is injected before the softcapped output head (`pre_lm_head`). Building explicitly on established foundations—regularized least-squares mesa-layers and large-chunk test-time solvers [7, 8, 16], closed-loop chunk fast weights [13], early-layer contextual bigram addressing [14], exit-cone geometry analyses [11, 15], and bounded-state multi-bank/KV trade-offs [17, 18]—we evaluate this package at equal training data ($1.31\text{B}$ tokens), synchronized batch-size-$1$ streaming latency, and bounded live per-document state ($\le 3.15\text{ MB}$).

Within this $21\text{M}$-parameter ClimbMix family, our study makes four focused empirical contributions (complete tables in Sections 4–8):

1. **Online Per-Chunk Woodbury Whitening and Key-Side `pre_tanh` Geometry (Section 4).** Under one common byte-weighted ratio-of-sums estimand, online per-chunk Woodbury ridge solves rescue raw uncentered Layer-$8$ exit-cone adaptation to match offline $k=4$ SVD-removed Woodbury within $\pm 0.20\text{ mBPB}$ (Table 2). An odd-symmetric key-side hyperbolic tangent (`pre_tanh`) initialized by a disjoint-corpus Bayesian mean prior clips key-branch outliers without altering output activations, lowering unseen conditional log loss and verified-key foil false positives.
2. **Equal-Data $1.31\text{B}$-Token Two-Seed Package and Prospective Virgin Confirmation (Sections 5.1, 7, 8).** Trained from scratch across two seeds (`1337`, `2027`), standalone `DiffChunkWoodbury` ($21.24\text{M}$ parameters, $1.05\text{ MB}$ carried state) outperforms equal-data `Plain-1K`, single-seed larger static-table/longer-attention/linear-RNN baselines, zero-training post-hoc Woodbury, and the earlier single-site `Wave-1` package [13] across development, held-out, and $41$ zero-overlap prospective virgin documents (`16/16` locked rules passed; Tables 3, 7, 8).
3. **Controlled Update-Rule Trade-Off and Matched Training Attribution (Section 5.2).** On a common frozen `Plain-1K` host, we quantify the trade-off between **incremental chunk Woodbury** ($1.05\text{ MB}$, stronger repeated-association recall) and **cumulative-Gram ridge** ($5.25\text{ MB}$, lower unseen and switching loss). On the identical differentiable module and softcap target, a matched $250$-update ladder—including a true memory-free `Plain` continuation (`Plain-250u-Cont`)—separates fixed-module Woodbury, the learned memory module package on a frozen host (`Adapter-2500u`, changing projections, gates, and scalars together), ordinary extra backbone training, the statistically resolved $2\times 2$ backbone–memory co-adaptation interaction, and the full $2{,}500$-update from-scratch training recipe (Table 4).
4. **Single-Checkpoint Counterfactual Audits and Measured Verified-Key Margins (Sections 5.4 & 6).** On the seed-`1337` checkpoint (`dev48`), we report paired $2\times 2$ interaction CIs establishing Layer-$5$ vs. Layer-$2$ write-gate specialization, separate read-gate unseen-discrimination protection from directional confidence shifts, characterize exact token-wise $L_2$-norm-matched `pre_lm_head` channel perturbations using document-level 15-bin Top-1 ECE, confidence–accuracy gap, and signed entropy–surprisal gap with paired document CIs (Table 6), measure $W_{16}$ Grassmann key-vs.-output subspace overlap, and directly measure verified-key `Pre-Tanh BiL2` shifts and competitor margins (Table 5).

---

## 2. Related Work and Exact Positioning

**Static Hashed N-Gram Tables and Bounded-State Long-Horizon Trade-Offs.** DeepSeek Engram [1] and Chorus [2] attach large static hashed n-gram tables ($73.7\text{M}$–$20\text{B}$ static parameters) to Transformer layers. Prior rStation studies analyzed how static value embeddings relocate copying circuits [14], how massive-activation exit cones [11] impede test-time adaptation [15], how semantic-routed multi-bank chunk ridge (`MoE-ChunkRidge`) scales bounded state [17], and how equal-state allocation trades genuine KV caching against chunk ridge and static-table sensitivity on Chorus hosts [18]. Our `DiffChunkWoodbury` model operates on a **table-free** host (zero static tables, $1.05\text{ MB}$ live state), testing whether online chunk associative memory alone can surpass larger static-table and hybrid baselines at equal training data.

**Regularized Least-Squares Fast Weights and Chunk Test-Time Training.** Dynamic Evaluation [3] and Test-Time Training [4] adapt weights via test-time backpropagation. Von Oswald et al. [16] established exact regularized least-squares (mesa-layer) associative memory inside Transformers, **MesaNet** [8] developed scalable chunkwise test-time optimization solvers, and **Large Chunk TTT (LaCT)** [7] established large-chunk recurrence. Related sequence- and chunk-level plasticity methods include **In-Place TTT** [5], query-conditioned **Select-TTT** [6], **Gated DeltaNet** [9], and **DeltaProduct** [10]. Earlier rStation work [13] already introduced closed-loop softcap-aware residual targets, differentiable Cholesky ridge solves, causal learned gates, two-window TBPTT, table-free hosts, and dense/sparse complementarity within a single-site pre-head cumulative-Gram design (`Wave-1 ChunkFastWeight`).

Keeping all of those foundations explicitly attributed to [7, 8, 11, 13–18], our focused incremental additions are: (1) demonstrating under one matched byte-weighted estimand that online per-chunk Woodbury whitening rescues raw $99.87\%$ exit cones to match offline $k=4$ SVD within $\pm 0.20\text{ mBPB}$; (2) isolating the frozen-host trade-off between chunk-local incremental Woodbury and cumulative-Gram ridge; (3) evaluating the intermediate `L2+L5` key-side `pre_tanh` package across two seeds and prospective virgin documents; (4) separating fixed-module, learned-module-package adapter, memory-free continuation, matched unfrozen continuation, and from-scratch training recipes cleanly; and (5) establishing paired $2\times 2$ layer-gate interactions, norm-matched Top-1 confidence/ECE audits with document-level bootstrap uncertainty, Grassmann key-vs.-output overlap, and directly measured verified-key margins. Unlike Select-TTT [6], all gates are streaming and query-free; unlike gradient TTT [3–5], inference uses zero backpropagation.

---

## 3. Method and Evaluation Protocol

Let a document stream be partitioned into consecutive windows (chunks) $c = 1, \dots, C$ of length $L = 1{,}024$ tokens with document boundaries marked by $\mathrm{BOS}$. All memory reads during chunk $c$ depend strictly on states written by **completed prior chunks** $c' < c$ within the same document; encountering $\mathrm{BOS}$ masks carried reads for subsequent tokens and resets carried state before writing the trailing document suffix.

### 3.1 Backbone Interface and Key-Side `pre_tanh` Coordinate Transform

We augment a table-free $9$-layer, width-$d=512$ Nanochat backbone (`Plain-1K`, $20.71\text{M}$ parameters, weight-shared embeddings/unembedding $W_U \in \mathbb{R}^{V \times d}$, $V = 8{,}192$, logit softcap $s_{\mathrm{cap}} = 15.0$) by reading intermediate residual-stream activations at **key-supplying sites** $m \in \{\text{L2}, \text{L5}\}$ and injecting the summed associative residual **before the softcapped output head (`pre_lm_head`)**. After chunk $c-1$, carried per-document state consists of BF16 fast weights $W_{m,c-1} \in \mathbb{R}^{d \times d}$ ($524{,}288\text{ B}$/site), FP32 running activation sums $u_{m,c-1} \in \mathbb{R}^d$ ($2{,}048\text{ B}$/site), and a shared token counter plus 1-bit write flag ($5\text{ B}$)—totaling **$1{,}052{,}677\text{ B}$ ($1.05\text{ MB}$)**, strictly within the $3{,}151{,}876\text{ B}$ ($3.15\text{ MB}$) cap.

Each site maintains a corpus-mean buffer $\mu_m^{\mathrm{corp}} \in \mathbb{R}^d$ (updated causally by EMA $\beta = 0.99$ during training, frozen at evaluation) and initializes every new document with Bayesian prior count $n_0 = 1{,}024$ ($u_{m,0} = n_0 \mu_m^{\mathrm{corp}}$). Tokens preceding any intra-chunk $\mathrm{BOS}$ center against $\bar{\mu}_{m,c-1} = u_{m,c-1} / \max(n_{c-1}, 1)$; tokens following a new $\mathrm{BOS}$ use $\mu_m^{\mathrm{corp}}$. Given $h_{m,t} \in \mathbb{R}^d$, we form the key-side `pre_tanh` feature $c_{m,t}$ and unit key $k_{m,t}$ in FP32:
$$
\tilde{h}_{m,t} = h_{m,t} - \bar{\mu}_{m,c-1}, \qquad
c_{m,t} = \tanh\!\left(\frac{\tilde{h}_{m,t}}{\sqrt{\frac{1}{d}\|\tilde{h}_{m,t}\|_2^2 + \varepsilon}}\right), \qquad
k_{m,t} = \frac{P_m c_{m,t}}{\max(\|P_m c_{m,t}\|_2, \varepsilon)},
$$
with $\varepsilon = 10^{-6}$ and identity-initialized learned projection $P_m \in \mathbb{R}^{d \times d}$. Crucially, $c_{m,t}$ is applied **only on the memory key branch**, leaving the backbone's final hidden state $h_{\mathrm{final},t}$ unclipped.

### 3.2 Temporally Causal Confidence-Aware Pre-Head Readout

Let $e_t \in \{0,1\}$ indicate whether token $t$ belongs to a document with at least one completed prior chunk and precedes any intra-chunk $\mathrm{BOS}$. Each site computes $r_{m,t} = W_{m,c-1} k_{m,t}$, scalar log-norm confidence $\phi_{m,t} = \log(1 + \sqrt{\|r_{m,t}\|_2^2 + 10^{-8}})$, and causal read gate $g^r_{m,t} = \sigma(w^r_m \cdot [c_{m,t};\, \phi_{m,t}] + b^r_m) \in (0,1)$. The memory residual from keys at `L2` and `L5` is injected at `pre_lm_head` before the softcapped output projection:
$$
\Delta h_t = e_t \sum_{m \in \{\text{L2}, \text{L5}\}} \alpha_m \, g^r_{m,t} \, r_{m,t} + e_t \, \Delta h^{\mathrm{epi}}_t, \qquad
\ell_t = 15 \tanh\!\left(\frac{W_U (h_{\mathrm{final},t} + \Delta h_t)}{15}\right),
$$
with learned per-site gain $\alpha_m = \mathrm{softplus}(\tilde{\alpha}_m) > 0$ (init $0.24$) and optional verified-key residual $\Delta h^{\mathrm{epi}}_t$ (Section 3.4). Since $e_t = 0$ on Window $1$, `DiffChunkWoodbury` guarantees exact $W_1$ logit parity ($\max |\Delta\ell_{W_1}| = 0.0$) with its memory-off backbone.

### 3.3 Zero-Backprop Incremental Chunk Woodbury Update

After scoring chunk $c$, we form the closed-loop softcap-aware residual target from the **post-readout** logits $\ell_t$ over writable positions belonging to the chunk's trailing document (excluding $\mathrm{BOS}$ inputs/targets) under `torch.no_grad()`:
$$
\sigma'_t = 1 - \left(\frac{\ell_t}{15}\right)^2, \qquad
v_t = \frac{1}{c_{\mathrm{head}}} \left(\sigma'_{t, y_t} W_U[y_t] - \sum_{j=1}^V \sigma'_{t,j}\, p_{t,j}\, W_U[j]\right),
$$
where $p_t = \mathrm{softmax}(\ell_t)$ and $c_{\mathrm{head}}$ is a fixed scalar initialized from the mean row $L_2$ norm $\frac{1}{V}\sum_{v=1}^V \|W_U[v]\|_2$. Each site computes a query-free write gate $g^w_{m,t} = \sigma(w^w_m \cdot c_{m,t} + b^w_m) \cdot \mathbb{1}[\text{writable}_t]$, weights keys and targets by $\omega_{m,t} = \sqrt{\max(g^w_{m,t}, 0) + 10^{-12}} \cdot \mathbb{1}[\text{writable}_t]$, and solves the exact weighted chunk ridge problem in FP32 via Cholesky factorization:
$$
\tilde{K}_{m,c} = \mathrm{diag}(\omega_{m,c}) K_{m,c}, \qquad
\tilde{V}_{m,c} = \mathrm{diag}(\omega_{m,c}) V_c,
$$
$$
\Delta W_{m,c} = \tilde{V}_{m,c}^\top \tilde{K}_{m,c} \left(\tilde{K}_{m,c}^\top \tilde{K}_{m,c} + \lambda_m I_d\right)^{-1}, \qquad
W_{m,c} = \mathrm{BF16}\!\left(\gamma_m \, \mathbb{1}[\neg\text{has\_bos}_c]\, W_{m,c-1} + \Delta W_{m,c}\right),
$$
with learned $\lambda_m = \max(\mathrm{softplus}(\tilde{\lambda}_m), 10^{-2})$ (init $1.0$) and $\gamma_m = \sigma(\tilde{\gamma}_m) \in (0,1)$ (init $0.95$). During end-to-end training on contiguous multi-window lanes (`2`-window TBPTT carry with detached cross-step state), gradients flow through the BF16 straight-through cast, FP32 `cholesky_solve`, $P_m$, gates, and backbone, adding $526{,}348$ parameters ($+2.54\%$) to `Plain-1K`.

### 3.4 Verified-Key `Pre-Tanh BiL2` Episodic Attachment

To study dense adaptation alongside sparse single-exposure retrieval inside the $3.15\text{ MB}$ cap, we also evaluate pairing `DiffChunkWoodbury` with a **zero-training** $640$-slot ring buffer (`Pre-Tanh BiL2`, $+1{,}317{,}400\text{ B} \to 2{,}370{,}077\text{ B} = 2.37\text{ MB}$ total). At each token, it forms an INT8-quantized unit bigram key $q_t = \mathrm{norm}([u_{2,t-1}; u_{2,t}]) \in \mathbb{R}^{1024}$ from Bayesian-centered `pre_tanh` Layer-$2$ features, writes the top-$20$ highest cross-entropy tokens' normalized pre-logit residuals $(W_U[y_t] - p_t W_U) / c_{\mathrm{head}}^{\mathrm{live}}$ in BF16 (using the trained host's live mean row norm $c_{\mathrm{head}}^{\mathrm{live}} = \frac{1}{V}\sum_v \|W_U[v]\|_2$), and on read injects $\Delta h^{\mathrm{epi}}_t = \alpha_{\mathrm{epi}} \sum_i \mathrm{softmax}(\beta\, q_t^\top \hat{k}_i)\, \hat{v}_i$ ($\beta = 25.0$) at `pre_lm_head` over slots with cosine similarity $\ge \tau$.

We treat $\alpha_{\mathrm{epi}} \cdot c_{\mathrm{head}}^{\mathrm{live}}$ strictly as a **nominal pre-softcap gain coordinate**: actual pre-softcap target shifts $\Delta z_{\mathrm{target}} = W_U[y_t]\cdot \Delta h^{\mathrm{epi}}_t$ depend on target-embedding alignment, individual row norms, and multi-slot mixing; post-softcap shifts $\Delta\ell_{\mathrm{target}}$ are compressed by $15\tanh(\cdot/15)$; and Top-1 recovery occurs if and only if the post-attachment target-vs.-largest-competitor logit margin $m_{\mathrm{after}} = \ell_{\mathrm{after}}[y_t] - \max_{j \neq y_t}\ell_{\mathrm{after}}[j] > 0$ (measured directly in Section 5.4).

### 3.5 Evaluation Protocol, Estimand, and Exact Metric Definitions

All primary evaluations score locked $32\text{K}$-token ($32 \times 1{,}024$) ClimbMix cohorts disjoint from training (`dev48`, `heldout48`, and prospective untouched `virgin_6460_6463`) on the **exact common matched prediction grid** ($1{,}023$ targets/doc on $W_1$; $16{,}368$ targets/doc on $W_{17}\text{--}W_{32}$), guaranteeing identical UTF-8 byte denominators across $1\text{K}$ and $2\text{K}$ models. **Every primary BPB contrast and $95\%$ confidence interval uses one common estimand: byte-weighted ratio-of-sums paired document bootstrap ($2{,}000$ draws, `PCG64`, seed $1337$).** All bootstrap intervals quantify **document-sampling uncertainty conditional on fixed trained checkpoints**, not training-seed variance. Two secondary displays (the $9$-host overview in Figure 1A bottom and the $16$-doc `pre_tanh` pilot in Section 4.2) retain legacy pooled-BPB summaries from frozen scripts and are labeled explicitly. Whenever a $95\%$ CI spans zero, we report the difference as *not statistically resolved*.

We separate **temporal causality** (exact `W1 max |Δlogit| = 0.0` and exact `nonzero-state suffix-mutation prefix max |Δlogit| = 0.0` verified on every evaluated arm) from **mechanistic counterfactual interventions** (Section 6), and strictly distinguish **conditional unseen log loss ($C$)**, **Top-1 calibration (`Top-1 ECE` and `Conf − Acc`)**, and **entropy–surprisal discrepancies** (signed $\mathbb{E}[\mathrm{NLL} - H]$ and absolute $\mathbb{E}[\lvert H - \mathrm{NLL}\rvert]$). Table 1 specifies every metric and predicate verbatim from the codebase.

| Metric / Slice | Exact Code-Verified Definition |
|---|---|
| `InWin` (Stratum 0) | Target $y_t = x_{t+1}$ appeared as an input token in the current $1{,}024$-token window up to position $t$: $y_t \in \{x_{s_{\mathrm{win}}},\dots,x_t\}$. |
| `EvBi` (Stratum 1) | Not `InWin`, and exact bigram $(x_t, y_t)$ appeared in completed prior windows $W_1\text{--}W_{c-1}$ (including prior window-boundary transitions). |
| `EvUni` (Stratum 2) | Neither `InWin` nor `EvBi`, and unigram $y_t$ appeared in completed prior windows $W_1\text{--}W_{c-1}$. |
| `Unseen` (Stratum 3) | Target $y_t$ never appeared anywhere in the document prefix $\{x_0,\dots,x_t\}$. |
| Conditional Unseen Log Loss $C$ | On positive-byte `Unseen` targets, let $S_t = \{v : \mathrm{first\_seen}(v) \le t\}$ and $U_t = \mathcal{V}\setminus S_t$. By exact chain rule, $-\log p_t(y_t) = -\log p_t(U_t) + C_t$, where $C_t = -\log p_t(y_t \mid y_t \in U_t) = \log\sum_{v\in U_t} e^{\ell_{t,v}} - \ell_{t,y_t}$ (nats/target, averaged over positive-byte `Unseen` targets). Measures **unseen-vocabulary discrimination** (not probability calibration). |
| Top-1 Calibration (`Top-1 ECE`, `Conf − Acc`) | Over equal-weighted positive-byte $W_{17}\text{--}W_{32}$ targets: **`Top-1 ECE`** partitions $\max_v p_t(v)$ into $15$ equal-width bins $B_b$ and computes $\sum_{b=1}^{15} \frac{\lvert B_b\rvert}{N}\lvert\mathrm{acc}(B_b) - \mathrm{conf}(B_b)\rvert$; **`Conf − Acc`** is the direct directional Top-1 confidence-minus-accuracy difference ($\mathbb{E}[\max_v p_t(v)] - \mathrm{Acc}$). Paired document bootstrap CIs resample document-level 15-bin `(count, correct, sum_conf)` totals. |
| Signed & Absolute Entropy–Surprisal Gaps | For forecast $p$ and conditional outcome distribution $q$, the **signed entropy–surprisal gap** $\mathbb{E}_{Y\sim q}[-\log p_Y] - H(p) = \sum_j (q_j - p_j)(-\log p_j)$ is a signed moment discrepancy: full distributional calibration makes it zero, but cancellation can also make it zero for miscalibrated forecasts, so its sign alone does not establish general over/under-confidence. **Mean absolute entropy–surprisal gap** $\mathbb{E}[\lvert H(p_t) - \mathrm{NLL}_t\rvert]$ measures predictive variability and is nonzero even for calibrated stochastic forecasts. |
| Axis-2 Collision Buckets (order $k\in\{1,2\}$) | Over late targets with $y_t \notin \text{current window}$, let $\mathcal{C}_{\mathrm{ev}}(\kappa_t)$ be the continuations seen after $k$-gram $\kappa_t = (x_{t-k+1},\dots,x_t)$ in completed prior windows: **`SameCont-Pure`** ($\lvert\mathcal{C}_{\mathrm{ev}}\rvert=1, y_t\in\mathcal{C}_{\mathrm{ev}}$), **`MultiCont-Hit`** ($\lvert\mathcal{C}_{\mathrm{ev}}\rvert>1, y_t\in\mathcal{C}_{\mathrm{ev}}$), **`DiffCont-Switch`** ($\lvert\mathcal{C}_{\mathrm{ev}}\rvert\ge 1, y_t\notin\mathcal{C}_{\mathrm{ev}}$), **`Key-Unseen`** ($\mathcal{C}_{\mathrm{ev}}=\emptyset$). |
| `Exact32K` / `Lex32K` / `Disambig32K` | $W_1$ implant (`Archive entry:` / `Record:` with `{A}`, `{C}`) and $W_{32}$ exact (`Exact32K`) or lexical-paraphrase (`Summary: The main group in charge of {A} is` for `Lex32K`; `Disambig32K` overwrites `{C_old} -> {C_new}` at $W_{16}$). |
| `Foil32K` & FP Events | `exact_cue` implants and queries `{A}`; `foil_cue` implants `{A_foil}` and queries unseen `{A}`. **Foil Top-1 FP:** Top-1 equals `{C}` on `foil_cue`. **Verified-Read Foil FP:** `BiL2` fires ($\max_i \cos(q_t, \hat{k}_i) \ge \tau$) on `foil_cue`. Reported as $k/n$ with exact Clopper-Pearson $95\%$ upper bounds (two-sided $1-0.025^{1/n}$ and one-sided $1-0.05^{1/n}$ when $k=0$). |

---

## 4. Zero-Training Geometry: Exit-Cone Whitening, `pre_tanh`, and Frozen-Host Proof

### 4.1 Online Per-Chunk Woodbury Whitening Matches Offline $k=4$ SVD (`Figure 1A`, Table 2)

![Figure 1: Byte-weighted online Woodbury Gram whitening rescues raw 99.87% Layer-8 exit cones 10.5x to match offline k=4 SVD within +/-0.20 mBPB, transfers across 9 frozen hosts, and key-side pre_tanh cuts pre-head Delta C by 40% while reducing verified-key Foil32K false positives from 2/16 to 0/16](supplement/figures/paper13_fig1_exit_cone_and_pretan.png)

*Figure 1.* **(A)** Exact byte-weighted $W_{17}\text{--}W_{32}$ contrasts on frozen $6{,}000\text{u}$ `Plain-1K` (`dev48`): online per-chunk Woodbury lifts raw uncentered Layer $8$ ($99.87\%$ rank-1 cone) $10.5\times$ (`-5.98 -> -62.87 mBPB`), matching offline $k=4$ SVD within paired $95\%$ CI $+0.025$ $[-0.175, +0.176]\text{ mBPB}$; bottom subpanel shows legacy pooled-BPB zero-training transfer across all $9/9$ frozen hosts. **(B)** Key-side `pre_tanh` (`dev16` pilot) cuts pre-head $\Delta C$ by $40\%$ (`+0.0987 -> +0.0592`) and reduces `Foil32K` Top-1 false positives from $2/16$ ($12.5\%$) to $0/16$ (AUROC $0.770 \to 0.949$).

In [15], Layer-$8$ MLP down-projection inputs on frozen $6{,}000\text{u}$ `Plain-1K` exhibited a $99.866\%$ rank-1 mean cone ($\lambda_2/\lambda_1 = 0.000350$), stalling online gradient updates unless offline SVD removed the mean and top-4 PCs ($-33.34\text{ mBPB}$ at $9.67\text{ ms}$ via test-time backprop). Table 2 re-evaluates all four Layer-8 arms under our exact byte-weighted ratio-of-sums estimand on the matched $16{,}368$-target `dev48` grid (every arm exact `W1 = 0.0` and `W2 prefix = 0.0`):

| Arm (`Plain-1K 6,000u`, `dev48`, $1.05\text{ MB}$) | Preprocessing | $W_{17}\text{--}W_{32}$ BPB | $\Delta\text{mBPB}$ vs. Native [95% CI] | $\Delta C$ [95% CI] | $B=1$ ms/1K |
|---|---|---:|---:|---:|---:|
| Native (`Plain-1K`) | — | $1.156393$ | $0.00$ | $0.0000$ | $7.29$ |
| Raw `L8` unwhitened ($\eta=0.003, \gamma=0.95$) | None | $1.150414$ | $-5.98$ $[-10.49, +0.11]$ (n.s.) | $+0.0371$ $[+0.0293, +0.0472]$ | $7.93$ |
| **Raw `L8` + Woodbury ($\alpha=0.2, \lambda=0.3, \gamma=0.95$)** | **None ($99.87\%$ cone)** | **$1.093526$** | **$-62.87$ $[-80.19, -47.32]$** | **$+0.0585$ $[+0.0481, +0.0677]$** | **$8.82$** |
| Offline `L8` $k=4$ SVD + Woodbury | Mean + top-4 PCs removed | $1.093502$ | $-62.89$ $[-80.10, -47.46]$ | $+0.0558$ $[+0.0454, +0.0650]$ | $8.87$ |
| **Paired contrast (`Raw − Offline k=4 SVD`)** | — | — | **$+0.025$ $[-0.175, +0.176]$** | **$+0.0027$ $[+0.0018, +0.0036]$** | — |

Exact per-chunk Gram inversion lifts raw uncentered Layer $8$ by **$10.5\times$** (`-5.98` n.s. $\to -62.87\text{ mBPB}$), and the paired contrast against offline $k=4$ SVD lies strictly inside $\pm 0.20\text{ mBPB}$ ($0.3\%$ of total gain), exposing only a minor stratum trade-off (`EvBi` $-0.64$ $[-0.82, -0.48]$ vs. `Unseen` $+2.54$ $[+2.18, +2.90]\text{ mBPB}$). In the legacy pooled-BPB $9$-host screen (`Figure 1A`, bottom), zero-training `L2+L5` Woodbury transfers across all $9/9$ frozen hosts (`Plain-1K` 3-seed mean $-72.05 / -48.62\text{ mBPB}$ on `dev48`/`heldout48`, `Chorus-1K` $-64.43 / -42.08$, and equal-data $1.31\text{B}$ `Chorus-2K FullAttn` $1.1347 \to 1.0731$ and `GDN-Hybrid` $1.1161 \to 1.0471$ inside $2.89\text{ MB}$).

### 4.2 Key-Side `pre_tanh` Geometry and Frozen $6{,}000\text{u}$ Adapter Sanity Check (`Figure 1B`)

On the $16$-doc `Plain-1K 6,000u` pilot (`dev16`, pooled BPB), replacing spherical $k=1$ centering with Bayesian-centered key-side `pre_tanh` lifts pre-head key effective rank from $1.03$ (raw) $\to 105.66$ ($k=1$) $\to 228.57$ (`pre_tanh`), cutting `Unseen` tax by $-23.1\text{ mBPB}$ and unseen conditional log loss $\Delta C$ by **$40\%$** ($+0.0987 \to +0.0592$). On verified-key `BiL2` paired with `L5 pre_tanh` (`1.84 MB`, $9.03\text{ ms}$), it reduces `Foil32K` Top-1 false positives from $2/16$ ($12.5\%$) to **$0/16$** (two-sided CP $95\%$ UB $20.6\%$, one-sided $17.1\%$) and lifts AUROC from $0.770 \to 0.949$. All five pure-matrix Woodbury variants tested on `dev16` scored $0/16$ Top-1 on single-exposure $32\text{K}$ probes.

Before training from scratch, we verified differentiable FP32 Cholesky training via a $250\text{u}$ ($131\text{M}$-token, $6.23\text{ GB}$ VRAM) frozen-backbone `DiffChunkWoodbury` adapter atop $6{,}000\text{u}$ `Plain-1K`: standalone (`1.05 MB`, $10.5\text{ ms}$/1K) reached $1.0696$ (`-86.76 mBPB`, `dev48`) and $1.0724\text{ BPB}$ (`-64.56 mBPB`, `heldout48`), cutting zero-training `wb_l2l5` $\Delta C$ by $43\%$ ($+0.165 \to +0.094$). Paired with `Pre-Tanh BiL2` (`2.37 MB`, $c_{\mathrm{head}} = 52.68$), it reached $62.5\%$ `Exact32K`, $43.8\%/52.1\%$ `Lex32K`, $33.3\%/31.3\%$ `Disambig32K`, and $0/48$ (`dev48`, CP95 UB $7.40\%$) / $1/48$ (`heldout48`, $2.1\%$) `Foil32K` Top-1 FP (`0.878 / 0.894` AUROC).

---

## 5. Equal-Data $1.31\text{B}$-Token Package, Controlled Attribution, and Measured Margins (`seed 1337`)

We trained `DiffChunkWoodbury` from scratch for $2{,}500$ updates ($1.31\text{B}$ tokens, `seed 1337`, $21.24\text{M}$ total parameters, zero static tables) on the exact same contiguous ClimbMix stream as five equal-data baselines: `Plain-1K` ($20.71\text{M}$), `Wave-1 ChunkFastWeight` ($20.97\text{M}$, $0.39\text{ MB}$ single-site pre-head cumulative-Gram $d_k=256$ [13]), `Chorus-1K` ($97.15\text{M}$, $73.69\text{M}$ static tables), `Chorus-2K FullAttn` ($97.15\text{M}$, $2\text{K}$ spans on $3/9$ layers), and `Chorus-1K GDN-Hybrid` ($101.10\text{M}$, $0.79\text{ MB}$ GDN state on layers $1, 4, 7$). `Plain-1K` and `DiffWB-L2L5` are replicated across two training seeds (`1337`, `2027`; Section 7), whereas `Chorus-1K`, `Chorus-2K FullAttn`, `GDN-Hybrid`, and `Wave-1` have **one training seed (`1337`)**. We also evaluate zero-training `POSTHOC` (`Plain-1K + wb_l2l5_pretan`, $1.05\text{ MB}$), `DiffWB native-off` ($\alpha=0$), and `DiffWB-L2L5 + Pre-Tanh BiL2` ($2.37\text{ MB}$).

### 5.1 Complete Equal-Data Package Comparison (`Figure 2`, Table 3)

![Figure 2: Equal-data 1.31B-token matched W17-W32 paired delta mBPB vs Plain-1K on dev48 and heldout48 and synchronized batch-size-1 streaming latency Pareto frontier across all 9 arms](supplement/figures/paper13_fig2_equal_data_pareto.png)

*Figure 2.* **(A)** Byte-weighted paired $\Delta\text{mBPB}$ vs. `Plain-1K` ($95\%$ document-bootstrap CIs) and absolute $W_{17}\text{--}W_{32}$ BPB across all $9$ equal-data $1.31\text{B}$-token `s1337` arms on `dev48` and `heldout48`. **(B)** Synchronized $B=1$ streaming latency (`ms/1K tokens`) vs. `dev48` BPB (area $\propto$ total parameters): table-free `21.24M` `DiffWB-L2L5` (`8`) and `+ Pre-Tanh BiL2` (`9`) anchor the lower-left frontier.

All $9/9$ arms satisfied exact `W1 max |Δlogit| = 0.0`, exact `nonzero-state prefix max |Δlogit| = 0.0`, and identical target byte denominators (`16,368` targets/doc):

| Equal-Data $1.31\text{B}$ Arm (`s1337`, 1 seed on Chorus/GDN/Wave-1) | Params (Tables) | State/doc | $B=1$ ms/1K | `dev48` $W_{17}\text{--}W_{32}$ | `heldout48` $W_{17}\text{--}W_{32}$ | $\Delta C$ (`dev`/`held`) | Hurt vs Plain |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Plain-1K` stream | $20.71\text{M}$ ($0$) | $0\text{ B}$ | $8.86$ | $1.164592$ | $1.145416$ | $0.000 / 0.000$ | $0/48$ / $0/48$ |
| `Chorus-2K FullAttn` | $97.15\text{M}$ ($73.7\text{M}$) | $0\text{ B}$ | $4.55$ | $1.134796$ | $1.119105$ | $-0.097 / -0.080$ | $4/48$ / $4/48$ |
| `Chorus-1K` | $97.15\text{M}$ ($73.7\text{M}$) | $0\text{ B}$ | $8.87$ | $1.129033$ | $1.108620$ | $-0.172 / -0.152$ | $4/48$ / $4/48$ |
| `Chorus-1K GDN-Hybrid` | $101.10\text{M}$ ($73.7\text{M}$) | $0.79\text{ MB}$ | $20.23$ | $1.116137$ | $1.096883$ | $-0.206 / -0.192$ | $4/48$ / $3/48$ |
| `Plain-1K + POSTHOC` | $20.71\text{M}$ ($0$) | $1.05\text{ MB}$ | $9.14$ | $1.085690$ | $1.088765$ | $+0.078 / +0.080$ | $8/48$ / $8/48$ |
| `Wave-1 ChunkFastWeight` [13] | $20.97\text{M}$ ($0$) | $0.39\text{ MB}$ | $8.77$ | $1.072437$ | $1.073109$ | $+0.045 / +0.038$ | $1/48$ / $1/48$ |
| `DiffWB native-off` ($\alpha=0$) | $21.24\text{M}$ ($0$) | $0\text{ B}$ | $7.35$ | $1.174196$ | $1.154226$ | $-0.017 / -0.003$ | $40/48$ / $45/48$ |
| **`DiffWB-L2L5` (Standalone)** | **$21.24\text{M}$ ($0$)** | **$1.05\text{ MB}$** | **$11.07$** | **$1.064870$** | **$1.070226$** | **$+0.028 / +0.042$** | **$0/48$ / $0/48$** |
| **`DiffWB-L2L5 + Pre-Tanh BiL2`** | **$21.24\text{M}$ ($0$)** | **$2.37\text{ MB}$** | **$12.32$** | **$1.064190$** | **$1.069886$** | **$+0.028 / +0.041$** | **$0/48$ / $1/48$** |

Key byte-weighted paired $95\%$ CIs (`DiffWB-L2L5` minus comparator on `dev48` / `heldout48`, all strictly $< 0$):
- **vs. `Plain-1K`:** **$-99.72$ $[-125.92, -76.98]$** / **$-75.19\text{ mBPB}$ $[-95.32, -57.50]$** (`0/96` harmed docs; cold-$W_1$ co-adaptation cost $+6.78$ $[+3.33, +10.51]$ / $+3.63\text{ mBPB}$ $[+0.25, +7.03]$, repaid $15\times$–$21\times$ on $W_{17}\text{--}W_{32}$).
- **vs. larger table/attention/RNN baselines:** beats $97.2\text{M}$ `Chorus-2K FullAttn` by **$-69.93$ $[-95.81, -47.00]$ / $-48.88$ $[-69.59, -30.69]$**, `Chorus-1K` by **$-64.16$ $[-93.65, -37.89]$ / $-38.39$ $[-62.29, -17.70]$**, and $101.1\text{M}$ `GDN-Hybrid` ($1.83\times$ slower) by **$-51.27$ $[-80.45, -25.12]$ / $-26.66\text{ mBPB}$ $[-50.77, -6.03]$**.
- **Package comparison vs. `Wave-1 ChunkFastWeight` [13]:** **$-7.57$ $[-11.28, -4.19]$** / **$-2.88\text{ mBPB}$ $[-5.27, -0.65]$** ($\Delta C$ $-0.0166$ $[-0.0292, -0.0046]$ on `dev48`; not resolved on `heldout48`, $+0.0033$ $[-0.0086, +0.0167]$). Because `Wave-1` uses one `pre_lm_head` site ($d_k=256$, $0.39\text{ MB}$) whereas `DiffWB-L2L5` uses two intermediate `pre_tanh` sites ($d_k=512$, $1.05\text{ MB}$), this reflects the **complete package** rather than isolating a single mechanism.
- **vs. original-grid `POSTHOC` & additive `Pre-Tanh BiL2`:** beats `POSTHOC` by **$-20.82$ $[-24.15, -17.33]$** / **$-18.54\text{ mBPB}$ $[-20.83, -16.34]$** across all four strata (`Figure 3A`), cutting $\Delta C$ by $-0.0496 / -0.0382$; adding `Pre-Tanh BiL2` ($\tau=0.90, \alpha_{\mathrm{epi}}=0.30$) further improves standalone `DiffWB-L2L5` by **$-0.68$ $[-1.14, -0.31]$** / **$-0.34\text{ mBPB}$ $[-0.54, -0.17]$**.

### 5.2 Controlled Update-Rule Trade-Off and Matched Training-Ladder Attribution (Table 4)

We isolate (Part A) the frozen-host update-rule trade-off and (Part B) a matched $250$-update continuation ladder—including a true memory-free `Plain` continuation—on the exact $2{,}500\text{u}$ `Plain-1K` (`s1337`) host (every arm verified exact `W1 = 0.0` and `W2 prefix = 0.0`):

1. **Part A — Frozen-Host Update-Rule Control (`Incremental Woodbury` vs. `Cumulative Gram`).** Within the frozen-host `eval_pretan_woodbury` implementation (`L2+L5`, $d_k=512$, Bayesian-centered `pre_tanh` keys, identical residual targets, $200$-setting disjoint-train grid $\alpha \in \{0.03\text{--}2.0\}, \lambda \in \{0.3\text{--}30.0\}, \gamma \in \{0.85, 0.90, 0.95, 0.99\}$), incremental Woodbury selects an interior point ($\alpha=0.5, \lambda=1.0, \gamma=0.95$, **`1.05 MB`**, `10.05 ms/1K`) whereas cumulative Gram ($S_c = \gamma S_{c-1} + K_c^\top K_c$, $M_c = \gamma M_{c-1} + V_c^\top K_c$, $W_c = M_c (S_c + \lambda I)^{-1}$) selects ($\alpha=1.6, \lambda=3.0, \gamma=0.99$ at the $\gamma$ boundary, **`5.25 MB`** carrying FP32 $S_c, M_c$ plus BF16 $W_c$, `10.10 ms/1K`). This comparison is scoped strictly to this implementation and grid.
2. **Part B — Matched $250\text{u}$ Attribution Ladder on the Identical Differentiable Module (`1.05 MB` state).** All four matched rungs start from the exact same `Plain-1K` (`s1337`) checkpoint, seed `1337`, and contiguous $250\text{u}$ stream ($131\text{M}$ tokens), using the identical `DiffChunkWoodbury` module and `softcap_target` whenever memory is present:
   - **`Fixed-Module DiffWB`** (`10.00 ms/1K`): freezes $P_m = I$ and disables read/write gates, tuning $(\alpha, \lambda, \gamma)$ over $120$ settings on disjoint train $W_2\text{--}W_8$ ($\alpha=0.8, \lambda=1.0, \gamma=0.95$, at $\alpha$ grid edge).
   - **`Adapter-2500u`** (`11.16 ms/1K`, `677 s`, `6.27 GB`): trains the $526\text{K}$-parameter memory module package ($P_m$, read/write gates, and scalar hyperparameters together; AdamW $\text{lr}=3\times 10^{-3}$, weight decay $0.01$, $20\%$ cosine warmdown, $\alpha_{\mathrm{scale}}=1.0$) with the backbone frozen.
   - **`Unfrozen-250u`** (`10.14 ms/1K`, `833 s`, `11.22 GB`): identical to `Adapter-2500u` except the backbone is unfrozen (`host_lr_scale = 0.10`, $50$-step linear warmdown). Its memory-disabled readout **`Unfrozen-250u (native-off)`** ($\alpha=0$) is reported strictly as a **post-training ablation** of the jointly trained system, not as a counterfactual memory-free trajectory.
   - **`Plain-250u-Cont` (Matched Memory-Free Continuation)** (`7.17 ms/1K`, `457 s`, `7.95 GB`, `0 B` state): trains the same `Plain-1K` checkpoint on the **exact same $250\text{u}$ contiguous stream and identical backbone optimizer/schedule** as `Unfrozen-250u` with **no memory module during training**, yielding an explicit paired $2\times 2$ interaction **`(Unfrozen-250u − Adapter-2500u) − (Plain-250u-Cont − Plain-1K)`** separating ordinary backbone improvement from joint backbone–memory interaction.
   - Finally, **`DiffWB-L2L5 − Unfrozen-250u`** is presented explicitly as a **training-recipe contrast** ($2{,}500\text{u}$ from-scratch co-training vs. $250\text{u}$ unfrozen continuation).

| Controlled Contrast (`Plain-1K s1337`, `dev48` / `heldout48`) | Overall $\Delta\text{mBPB}$ [95% CI] | `EvBi` $\Delta\text{mBPB}$ | `Unseen` $\Delta\text{mBPB}$ | $\Delta C$ [95% CI] | `DiffCont-Switch` |
|---|---:|---:|---:|---:|---:|
| *Part A — Frozen-host update rule (200-setting grid)* | | | | | |
| **Incremental − Cumulative** (`dev48`, `1.05` vs `5.25 MB`) | **$-18.56$ $[-25.60, -12.08]$** | $-102.68$ | $+32.02$ | $+0.0415$ $[+0.0372, +0.0455]$ | $+10.93$ |
| **Incremental − Cumulative** (`heldout48`) | **$-11.49$ $[-17.64, -6.05]$** | $-86.73$ | $+31.24$ | $+0.0409$ $[+0.0363, +0.0449]$ | $+11.72$ |
| *Part B — Matched `250u` ladder (identical module + `softcap_target`)* | | | | | |
| `Fixed-Module DiffWB` − `Plain-1K` (`dev48` / `heldout48`) | $-84.63$ / $-62.51$ | $-307.35$ / $-264.64$ | $+56.68$ / $+56.41$ | $+0.0629$ / $+0.0639$ | $+6.90$ / $+9.03$ |
| **`Adapter-2500u` − `Fixed-Module`** (`dev48`, learned module pkg) | $+3.56$ $[-0.44, +8.14]$ (n.s.) | $+30.18$ | **$-22.20$** | **$-0.0340$ $[-0.0374, -0.0305]$** | **$-9.71$** |
| **`Adapter-2500u` − `Fixed-Module`** (`heldout48`) | $-0.36$ $[-3.80, +3.59]$ (n.s.) | $+27.13$ | **$-22.73$** | **$-0.0367$ $[-0.0401, -0.0332]$** | **$-10.97$** |
| **`Unfrozen-250u` − `Adapter-2500u`** (`dev48`, joint unfreezing) | **$-9.46$ $[-13.20, -6.51]$** | **$-27.00$** | **$-4.11$** | **$-0.0157$ $[-0.0201, -0.0112]$** | **$-3.55$** |
| **`Unfrozen-250u` − `Adapter-2500u`** (`heldout48`) | **$-7.00$ $[-10.35, -4.32]$** | **$-21.34$** | **$-4.66$** | **$-0.0174$ $[-0.0214, -0.0131]$** | **$-3.11$** |
| `Plain-250u-Cont` − `Plain-1K` (`dev48`, memory-free cont.) | $-4.86$ $[-6.47, -3.46]$ | $-6.80$ | $-4.06$ | $-0.0115$ $[-0.0156, -0.0072]$ | $-3.60$ |
| `Plain-250u-Cont` − `Plain-1K` (`heldout48`) | $-4.65$ $[-6.68, -2.95]$ | $-6.20$ | $-4.08$ | $-0.0132$ $[-0.0166, -0.0098]$ | $-2.85$ |
| **`2×2` Interaction** `(Unfr−Adap)−(PlainCont−Plain)` (`dev48`) | **$-4.60$ $[-7.77, -1.80]$** | **$-20.20$** | $-0.05$ (n.s.) | **$-0.0042$ $[-0.0074, -0.0009]$** | $+0.06$ (n.s.) |
| **`2×2` Interaction** `(Unfr−Adap)−(PlainCont−Plain)` (`heldout48`) | **$-2.35$ $[-4.61, -0.56]$** | **$-15.14$** | $-0.58$ (n.s.) | **$-0.0042$ $[-0.0064, -0.0019]$** | $-0.26$ (n.s.) |
| `Unfrozen-250u (native-off)` − `Plain-1K` (`dev48`/`held`, ablation) | $-0.66$ / $-1.55$ (n.s.) | $-7.53$ / $-7.03$ | $-8.36$ / $-8.39$ | $-0.0177$ / $-0.0200$ | $-7.71$ / $-6.62$ |
| *Training-recipe contrast (`2,500u` from-scratch vs. `250u` unfrozen)* | | | | | |
| **`DiffWB-L2L5` − `Unfrozen-250u`** (`dev48`) | **$-9.19$ $[-12.39, -6.50]$** | **$-36.09$** | $+8.70$ | $+0.0149$ $[+0.0054, +0.0244]$ | **$-4.34$** |
| **`DiffWB-L2L5` − `Unfrozen-250u`** (`heldout48`) | **$-5.32$ $[-8.10, -2.74]$** | **$-31.03$** | $+12.76$ | $+0.0318$ $[+0.0185, +0.0442]$ | $-1.94$ (n.s.) |

Absolute $W_{17}\text{--}W_{32}$ BPB (`dev48` / `heldout48`): `Plain-1K` $1.1646 / 1.1454$, `Plain-250u-Cont` $1.1597 / 1.1408$, `Cumulative Gram` $1.1007 / 1.0948$, `Incremental (expanded)` $1.0822 / 1.0833$, `Fixed-Module DiffWB` $1.0800 / 1.0829$, `Adapter-2500u` $1.0835 / 1.0826$, `Unfrozen-250u (native-off)` $1.1639 / 1.1439$, `Unfrozen-250u` **$1.0741 / 1.0755$**, `DiffWB-L2L5` **$1.0649 / 1.0702$**. Four crisp conclusions follow:
1. **Update-Rule Trade-Off (Part A):** Dropping cumulative Gram accumulation gains **$-18.56 / -11.49\text{ mBPB}$** overall at **$5\times$ smaller live state** (`1.05` vs. `5.25 MB`) via sharper repeated-association recall (`EvBi` $-102.7 / -86.7$, `SameCont-Pure` $-158.6 / -146.9$, `MultiCont-Hit` $-170.1 / -142.1\text{ mBPB}$), while cumulative Gram suppresses bleed on `Unseen` (`+32.0 / +31.2 mBPB` lower tax, $\Delta C = -0.0060 / -0.0038$ vs. `Plain`) and improves `DiffCont-Switch` (`-7.49 / -6.92 mBPB` vs. `Plain`).
2. **Learned Memory Module Package on a Frozen Host (`Adapter-2500u − Fixed-Module`):** Training $P_m$, read/write gates, and scalar hyperparameters together leaves overall BPB unresolved (`+3.56 / -0.36 mBPB`, n.s.), but strongly reduces `EvUni` ($-17.87 / -18.41$), `Unseen` ($-22.20 / -22.73$), `DiffCont-Switch` ($-9.71 / -10.97\text{ mBPB}$), and conditional unseen log loss $\Delta C$ (**$-0.0340 / -0.0367$**), trading $+30.2 / +27.1\text{ mBPB}$ on `EvBi`. Because these module parameters are optimized jointly, this contrast attributes to the learned memory package rather than gating alone.
3. **Matched Backbone Unfreezing vs. Memory-Free Continuation (`2×2` Interaction):** Allowing backbone optimization during `250u` joint training (`Unfrozen-250u − Adapter-2500u`) gains **$-9.46 / -7.00\text{ mBPB}$** overall. Crucially, the matched memory-free continuation (`Plain-250u-Cont − Plain-1K`) accounts for roughly half of that improvement (**$-4.86 / -4.65\text{ mBPB}$** overall, `W1` $-4.75 / -4.38$, `Unseen` $-4.06 / -4.08$, $\Delta C$ $-0.0115 / -0.0132$, `DiffCont-Switch` $-3.60 / -2.85$), proving that post-training ablation `Unfrozen-250u (native-off)` (`-0.66 / -1.55` n.s., `InWin +4.89 / +3.25`) underestimates ordinary extra-step improvement due to co-adaptation reliance. Subtracting the memory-free continuation isolates a **statistically resolved $2\times 2$ backbone–memory interaction of $-4.60$ $[-7.77, -1.80]$ (`dev48`) / $-2.35\text{ mBPB}$ $[-4.61, -0.56]$ (`heldout48`)**—concentrated sharply in repeated associations (`EvBi` $-20.20 / -15.14$, `SameCont-Pure` $-24.62 / -21.00$, `MultiCont-Hit` $-43.21 / -31.25\text{ mBPB}$) plus a small $\Delta C$ gain ($-0.0042 / -0.0042$), at a $+2.56$ $[+1.72, +3.57]$ / $+2.08$ $[+0.83, +3.68]\text{ mBPB}$ cold-$W_1$ co-adaptation cost (with `InWin`, `Unseen`, and `DiffCont-Switch` interactions unresolved).
4. **Full From-Scratch Recipe (`DiffWB-L2L5 − Unfrozen-250u`):** Training from scratch for $2{,}500\text{u}$ adds another **$-9.19 / -5.32\text{ mBPB}$** (`EvBi` $-36.09 / -31.03$, `MultiCont-Hit` $-67.07 / -58.57$), trading cold $W_1$ ($+8.98 / +5.93$) and `Unseen` ($+8.70 / +12.76$, $\Delta C +0.0149 / +0.0318$).

### 5.3 Stratum & Axis-2 Colliding-Continuation Anatomy (`Figure 3`)

![Figure 3: Four-stratum and Delta C contrasts of DiffWB-L2L5 against Plain-1K, zero-training POSTHOC, and Wave-1 ChunkFastWeight on dev48 and heldout48, alongside order-1 and order-2 colliding-continuation buckets](supplement/figures/paper13_fig3_stratum_and_collision_anatomy.png)

*Figure 3.* **(A)** Paired $W_{17}\text{--}W_{32}$ stratum and $\Delta C$ contrasts (`DiffWB-L2L5` minus `Plain-1K`, original-grid `POSTHOC`, and `Wave-1`) on `dev48` and `heldout48`. **(B)** Axis-2 colliding-continuation anatomy (`order_1` and `order_2`, `dev48`): `DiffWB-L2L5` leads `SameCont-Pure` ($0.256 / 0.429$) and `MultiCont-Hit`, while retaining a $+24.4\text{ mBPB}$ `order_1` `DiffCont-Switch` tax relative to `Plain-1K` ($1.608$ vs. $1.583$; `heldout48` $+26.2\text{ mBPB}$), down $-27.0 / -24.6\text{ mBPB}$ from original-grid `POSTHOC`.

### 5.4 Constructed $32\text{K}$ Probes: Direct Pre-/Post-Softcap Shifts and Competitor Margins (Table 5)

All evaluated pure-matrix / linear-RNN arms (`Plain-1K`, `Wave-1`, `POSTHOC`, `GDN-Hybrid`, `DiffWB-L2L5`) score $0/48$ Top-1 on single-exposure $31\text{K}$-distance probes (`dev48` and `heldout48`, except $1/48$ on `Wave-1` `heldout48` `Exact32K`). Table 5 directly measures pre-softcap target shifts $\Delta z_{\mathrm{target}}$, alignment ratios $\Delta z_{\mathrm{target}} / (\alpha_{\mathrm{epi}} c_{\mathrm{head}}^{\mathrm{live}})$, post-softcap target shifts $\Delta\ell_{\mathrm{target}}$, and baseline-to-post competitor margins $(m_0 \to m_{\mathrm{after}})$ across $\alpha_{\mathrm{epi}} \in \{0.0, 0.3, 0.6, 0.8, 1.0, 1.2\}$ on `DiffWB-L2L5` (`s1337`, `dev48`, $\tau = 0.90$, $c_{\mathrm{head}}^{\mathrm{live}} = 14.4845$; every point exact `W1 = 0.0`, `W2 prefix = 0.0`):

| $\alpha_{\mathrm{epi}}$ | Nominal $\alpha c_{\mathrm{head}}$ | `dev48` $\Delta\text{mBPB}$ [95% CI] | `Exact32K` firing ($n=23$): $\Delta z$ (align, MAE) $\to \Delta\ell_{\mathrm{tgt}}$ | `Exact32K` firing margin $m_0 \to m_{\mathrm{after}}$ | `Exact32K` / `Lex32K` / `Disambig32K` Top-1 (all 48) | `Foil32K` FP (`top1` & `read`, CP95 2s / 1s UB) |
|---:|---:|---:|---|---|---:|---:|
| $0.0$ | $0.00$ | $0.00$ | $0.00$ (—, $0.00$) $\to 0.00$ | $-9.06 \to -9.06$ | $0.0\% / 0.0\% / 0.0\%$ | $0/48$ ($\le 7.40\% / 6.05\%$) |
| **$0.3$** | **$4.35$** | **$-0.68$ $[-1.14, -0.31]$** | $3.99$ ($0.917$, $0.47$) $\to 3.85$ | $-9.07 \to -5.00$ | $0.0\% / 0.0\% / 0.0\%$ | **$0/48$ ($\le 7.40\% / 6.05\%$)** |
| $0.6$ | $8.69$ | $+0.98$ $[+0.13, +1.78]$ | $7.97$ ($0.917$, $0.94$) $\to 7.21$ | $-9.08 \to -1.47$ | $4.2\% / 0.0\% / 12.5\%$ | $0/48$ ($\le 7.40\% / 6.05\%$) |
| $0.8$ | $11.59$ | $+3.35$ $[+2.01, +4.80]$ | $10.63$ ($0.917$, $1.26$) $\to 9.03$ | **$-9.08 \to +0.45$** | $31.2\% / 8.3\% / 29.2\%$ | $0/48$ ($\le 7.40\% / 6.05\%$) |
| **$1.0$** | **$14.48$** | **$+5.98$ $[+4.24, +7.92]$** | $13.29$ ($0.917$, $1.57$) $\to 10.49$ | **$-9.09 \to +1.93$** | **$45.8\% / 14.6\% / 37.5\%$** | **$0/48$ ($\le 7.40\% / 6.05\%$)** |
| $1.2$ | $17.38$ | $+9.12$ $[+6.96, +11.65]$ | $15.94$ ($0.917$, $1.89$) $\to 11.63$ | **$-9.10 \to +2.94$** | $47.9\% / 16.7\% / 39.6\%$ | $0/48$ ($\le 7.40\% / 6.05\%$) |

On single-fact firing queries (`Exact32K` $n=23$, `Lex32K` $n=8$), $\Delta z_{\mathrm{target}}$ tracks $\alpha_{\mathrm{epi}} c_{\mathrm{head}}$ with mean alignment **$0.917$ (`Exact32K`) and $0.926$ (`Lex32K`)**, whereas two-fact overwriting (`Disambig32K` firing $n=28\text{--}30$) lowers alignment to **$0.71$–$0.73$** via softmax mixing. Top-1 recovery occurs when softcap-compressed $\Delta\ell_{\mathrm{target}} - \Delta\ell_{\mathrm{comp}}$ overcomes the firing competitor margin $m_0$ (`-9.08` `Exact32K`, `-10.32` `Lex32K`, `-8.56` `Disambig32K`), reaching $100\%$ Top-1 on firing queries at $\alpha=1.2$ (`23/23` `Exact32K`, `8/8` `Lex32K`, `16/16` `Foil32K/exact_cue`) while keeping both Foil Top-1 FP and Verified-Read Foil FP at $0/48$ (CP95 UB $\le 7.40\%$ two-sided / $6.05\%$ one-sided) and natural BPB at $1.0708$ ($\alpha=1.0$, still below every non-DiffWB baseline).

---

## 6. Single-Checkpoint Counterfactual Audits and Subspace Geometry (`Figure 4`, Table 6)

All interventions in Section 6 are evaluated on the **single trained `DiffWB-L2L5` seed-`1337` checkpoint** and should be interpreted as checkpoint-conditional descriptive and causal intervention findings (distinct from the two-seed performance replication in Sections 5, 7, and 8). Every arm verified exact `W1 = 0.0` and `W2 prefix = 0.0`.

![Figure 4: Fast-weight singular-value effective rank and Frobenius norm trajectories with W16 Grassmann overlap, frozen-W16 cross-document state-swap penalty, and emergent depth-specialized Layer-2 vs Layer-5 gates annotated with causal intervention penalties and 2x2 write-gate interactions](supplement/figures/paper13_fig4_mechanistic_xray.png)

*Figure 4.* Single-checkpoint mechanistic audit (`DiffWB-L2L5`, `seed 1337`). **(A)** Fast-weight matrices stabilize full-rank ($\mathrm{erank}_{\mathrm{sv}} \approx 330/512$) across $31$ chunks; $W_{16}$ pairwise Frobenius cosine is $0.0017$ (`L2`) / $0.0097$ (`L5`), with top-32 Grassmann overlap $1.3\times$ isotropic (keys) vs. $2.3\times$ (outputs). **(B)** Frozen-$W_{16}$ cross-document state swap incurs $+134.39$ ($W_{17}$) / $+106.29\text{ mBPB}$ ($W_{17}\text{--}W_{32}$). **(C)** Emergent depth-specialized read/write gates annotated with causal read penalties and paired $2\times 2$ write-gate double-dissociation CIs.

### 6.1 Norm-Matched Pre-Head Perturbations with Document-Level Calibration Uncertainty (`dev48`, Table 6A)

On `DiffWB-L2L5` (`s1337`), `pre_lm_head` retains a $97.35\%$ rank-1 mean cone (`Plain-1K` $97.69\%$) whose mean projection $W_U \mu$ correlates $r = +0.462$ with log unigram frequency and whose top-4 centered-variance channels (`[305, 230, 378, 339]`) correlate $|r| = 0.47$–$0.65$ with entropy (position $|r| \le 0.030$). To control for perturbation magnitude and quantify document-sampling uncertainty, we evaluated all five pre-head arms across all **$48$ `dev48` documents**, pairing `clamp_top4_channels` against an **exact token-wise $L_2$-norm-matched random-4-channel control** (`perturb_norm_matched_random4`, averaged over $4$ disjoint random orthogonal 4-channel subspaces: `top4_support_max_abs = 0.0`, maximum token-wise $L_2$ norm residual $= 1.37\times 10^{-7}$) and retaining document-level 15-bin `(count, correct, sum_conf)` totals for exact paired document bootstrap $95\%$ CIs (`2,000` draws):

| Pre-Head Intervention (`dev48`, `s1337`) | $\Delta\text{mBPB}$ vs. Base | $\Delta C$ (unseen) | Top-1 ECE | `Conf − Acc` | Signed Entropy–Surprisal Gap | $\mathbb{E}[\lvert H-\mathrm{NLL}\rvert]$ |
|---|---:|---:|---:|---:|---:|---:|
| *Backbone only (`native_base`, BPB $1.17420$)* | | | | | | |
| `native_base` (intact) | $0.00$ | $0.0000$ | $0.00519$ | $-0.00399$ | $-0.0050$ | $1.5207$ |
| `remove_prelm_mean` (disjoint train $\mu$) | **$+537.11$** | $+0.6032$ | **$0.14520$** | **$-0.14520$** | $-0.8008$ | $1.8599$ |
| `clamp_random4_channels` (unscaled, 4 draws) | $+2.03$ | $+0.0083$ | $0.00521$ | $-0.00409$ | $-0.0076$ | $1.5230$ |
| `perturb_norm_matched_random4` (exact $L_2$, 4 draws) | **$+14.95$** | **$+0.0665$** | $0.00443$ | $-0.00266$ | $+0.0110$ | $1.5380$ |
| `clamp_top4_channels` (same $L_2$ norm as above) | $+8.32$ | $+0.0360$ | $0.00867$ | **$+0.00867$** | $+0.0974$ | $1.5512$ |
| *With carried memory (`live`, BPB $1.06487$)* | | | | | | |
| `live` (intact) | $0.00$ | $0.0000$ | $0.00425$ | $-0.00425$ | $-0.0078$ | $1.4605$ |
| `remove_prelm_mean` | **$+198.47$** | $+0.4010$ | **$0.13055$** | **$-0.13055$** | $-0.9467$ | $1.7991$ |
| `clamp_random4_channels` (unscaled, 4 draws) | $+1.09$ | $+0.0080$ | $0.00413$ | $-0.00413$ | $-0.0087$ | $1.4622$ |
| `perturb_norm_matched_random4` (exact $L_2$, 4 draws) | **$+7.82$** | **$+0.0570$** | $0.00378$ | $-0.00378$ | $+0.0010$ | $1.4716$ |
| `clamp_top4_channels` (same $L_2$ norm as above) | $+3.87$ | $+0.0276$ | $0.00216$ | **$+0.00159$** | $+0.0409$ | $1.4750$ |

Document-level paired $95\%$ CIs (`dev48`, $48$ documents) establish a narrow, precise descriptive picture rather than a general probability-calibration mechanism:
1. **Unigram-Prior Exit Mean (`remove_prelm_mean`):** Removing $\mu_{\mathrm{prelm}}$ collapses frequent-token log-probabilities (`dev16` top-10 freq $-5.57\text{ nats}$, unigram $r: +0.465 \to -0.127$ backbone-only), increases `Top-1 ECE` by **$+0.1400$ $[+0.1264, +0.1542]$** (`native_base`) / **$+0.1263$ $[+0.1215, +0.1308]$** (`live`), and drives `Conf − Acc` sharply negative by **$-0.1412$ $[-0.1558, -0.1281]$** / **$-0.1263$ $[-0.1309, -0.1218]$** (mean confidence plunging $0.423 \to 0.185$ / $0.467 \to 0.316$), directly confirming Sun et al.'s [11] unigram-bias mechanism on this host.
2. **Top-4 Variance Channels (`clamp_top4 − perturb_norm_matched_random4`):**
   - **Unsigned `Top-1 ECE` differences are NOT statistically resolved** on either mode: `native_base` $\Delta\text{ECE} = +0.00425$ $[-0.00062, +0.00808]$ (individual-draw point range $+0.00346$–$+0.00505$; $3/4$ draw CIs span zero) and `live` $\Delta\text{ECE} = -0.00162$ $[-0.00438, +0.00311]$ ($4/4$ draw CIs span zero). Thus, these data do **not** establish a general Top-1 ECE degradation mechanism.
   - **Directional Top-1 confidence vs. likelihood trade-off IS sharply resolved ($>13\sigma$ across $48$ docs and $4/4$ subspaces):** At identical token-wise $L_2$ norm, `clamp_top4` incurs *less* overall BPB damage (**$-6.63$ $[-7.43, -5.90]$** `native_base`; **$-3.95$ $[-4.34, -3.59]\text{ mBPB}$** `live`) and *less* unseen conditional log loss ($\Delta C = -0.0306 / -0.0294$) than random-4 edits (which strongly disrupt `InWin` $-13.45 / -6.01$ and `EvBi` $-6.78 / -3.98$), **yet shifts Top-1 confidence upward relative to accuracy** (**$\Delta(\text{Conf} - \text{Acc}) = +0.01133$ $[+0.00975, +0.01282]$** `native_base`, draw range $+0.0106$–$+0.0121$; **$+0.00537$ $[+0.00457, +0.00613]$** `live`, draw range $+0.0048$–$+0.0058$), increases the signed entropy–surprisal gap (**$+0.0864$ $[+0.0735, +0.0987]$** / **$+0.0399$ $[+0.0339, +0.0456]\text{ nats}$**), and worsens backbone `EvUni` ($+7.38$) and `Unseen` ($+5.76\text{ mBPB}$). Because intact `live` predictions are slightly underconfident (`Conf − Acc = -0.00425`), an upward $+0.00584$ shift lands near zero (`+0.00159`), explaining directly why unsigned `Top-1 ECE` does not worsen on `live`.

### 6.2 Strictly Causal Gate Controls: Paired $2\times 2$ Write Dissociation and Read-Gate Audit (`dev48`, Table 6B)

On `dev48` (`DiffWB-L2L5`, `s1337`), mass-preserving write-gate controls (`const_write_*`, `invert_write_*`) and disjoint-train read-gate controls (`const_read_*` using train scalar means `L2=0.332, L5=0.252`; `shuffle_read_both` drawing from the disjoint-train empirical pool) separate write specialization from read-gate unseen discrimination and alignment:

| Causal Gate Control (`dev48`, vs. `live` BPB $1.06487$, `ECE` $0.00425$) | Overall $\Delta\text{mBPB}$ [95% CI] | $\Delta C$ [95% CI] | $\Delta\text{Top-1 ECE}$ / $\Delta(\text{Conf}-\text{Acc})$ [95% CI] | Axis-2 Breakdown / Paired $2\times 2$ Interaction [95% CI] |
|---|---:|---:|---:|---|
| `const_write_l5` / `l2` / `both` | $+0.82$ / $+0.29$ / **$+1.11$ $[+0.71, +1.55]$** | $-0.0028$ / $-0.0013$ / $-0.0042$ | — | `L5 (Multi−Same) = +6.07 [+4.23, +7.93]`, `L2 (Same−Multi) = +3.47 [+2.53, +4.55]`, **`2×2 = +9.54 [+7.40, +11.81]`** |
| `invert_write_l5` / `l2` | **$+2.74$ $[+2.08, +3.53]$** / **$+1.27$ $[+0.90, +1.68]$** | $-0.0027$ / $-0.0011$ | — | `L5 (Multi−Same) = +10.37 [+6.83, +13.82]`, `L2 (Same−Multi) = +6.74 [+4.81, +8.89]`, **`2×2 = +17.11 [+13.28, +21.15]`** |
| `const_read_l5` / `l2` | $+2.56$ / $+0.38$ (n.s.) | $+0.0098$ / $+0.0067$ | $-0.00143$ n.s. / $+0.00216$; $-0.00039$ n.s. / $+0.00042$ n.s. | `L5`: `MultiCont +7.33`, `Switch +2.82`; `L2`: `SameCont +2.24` |
| `const_read_both` (train means) | **$+4.39$ $[+2.98, +5.57]$** | **$+0.0182$ $[+0.0149, +0.0212]$** | $-0.00199$ $[-0.00266, +0.00112]$ (n.s.) / $+0.00282$ $[+0.00195, +0.00364]$ | `Unseen +12.11`, `EvUni +8.32`, `Switch +5.81`; signed gap $+0.0155$ $[+0.0084, +0.0227]$ |
| **`shuffle_read_both`** (train pool) | **$+20.64$ $[+18.85, +22.56]$** | **$+0.0478$ $[+0.0428, +0.0524]$** | $-0.00038$ $[-0.00463, +0.00478]$ (n.s.) / **$+0.00685$ $[+0.00578, +0.00787]$** | Hurts every stratum (`EvBi +27.3`, `Unseen +23.3`, `MultiCont +42.5`, `Switch +18.8`); signed gap $+0.0577$ $[+0.0492, +0.0666]$ |

Two clean findings emerge: (i) **Write-gate depth specialization is causally established with $>5.8\sigma$ paired uncertainty**—the $2\times 2$ double dissociation (`L5` preferring `MultiCont-Hit` over `SameCont-Pure`, `L2` reversing sign) is **$+9.54$ $[+7.40, +11.81]\text{ mBPB}$** (constant) and **$+17.11$ $[+13.28, +21.15]\text{ mBPB}$** (inverted), despite modest aggregate BPB cost ($+1.11$–$+2.74\text{ mBPB}$). (ii) **Read gating primarily protects likelihood, unseen-vocabulary discrimination, and switch accuracy rather than unsigned Top-1 ECE**: neither `const_read_both` nor `shuffle_read_both` yields a statistically resolved change in `Top-1 ECE` (`[-0.00266, +0.00112]` and `[-0.00463, +0.00478]`), yet `const_read_both` harms BPB ($+4.39$), `Unseen` ($+12.11$), `DiffCont-Switch` ($+5.81$), and $\Delta C$ ($+0.0182$), while `shuffle_read_both` costs **$+20.64\text{ mBPB}$**, $\Delta C = +0.0478$, and pushes `Conf − Acc` from $-0.00425$ to $+0.00260$ ($\Delta = +0.00685$, accuracy falling $0.4715 \to 0.4627$ while mean confidence stays $0.4672 \to 0.4653$).

### 6.3 Grassmann Singular-Subspace Overlap at $W_{16}$ (`120` Document Pairs)

Low pairwise Frobenius cosine between flattened fast-weight matrices (`L2: 0.00165 ± 0.00299`, `L5: 0.00969 ± 0.00406`) does not by itself imply orthogonal feature subspaces. Measuring top-$k$ Grassmann overlap $\frac{1}{k}\|V_k^{(i)\top} V_k^{(j)}\|_F^2$ (key/right singular subspaces) and $\frac{1}{k}\|U_k^{(i)\top} U_k^{(j)}\|_F^2$ (output/left singular subspaces) across all $120$ document pairs at $W_{16}$ reveals a clean **key-vs.-output asymmetry**:
- **Right-singular (key) subspaces** stay close to isotropic random expectation $k/512$ (`1.28×`–`1.34×`): for $k = 16, 32, 64$ (isotropic $0.0313, 0.0625, 0.1250$), `L2` measures `0.0406 ± 0.0036`, `0.0816 ± 0.0041`, `0.1604 ± 0.0044`, and `L5` measures `0.0419 ± 0.0036`, `0.0839 ± 0.0044`, `0.1637 ± 0.0058`.
- **Left-singular (output) subspaces** overlap substantially above random expectation (`1.81×`–`3.05×`): `L2` measures `0.0920 ± 0.0360`, `0.1429 ± 0.0433`, `0.2260 ± 0.0439`, and `L5` measures `0.0952 ± 0.0309`, `0.1456 ± 0.0287`, `0.2292 ± 0.0252`.

Thus, near-zero Frobenius cosine reflects **distinct document-specific key-to-output pairings** mapping near-isotropic document key subspaces into a partially shared pre-unembedding output subspace.

---

## 7. Multi-Seed Replication (`seed 2027`)

We trained an independent $1.31\text{B}$-token pair from scratch with random seed `2027` (`Plain-1K` vs. `DiffChunkWoodbury`; as noted in Section 5, `Chorus`, `GDN-Hybrid`, and `Wave-1` comparators are single-seed `1337` runs). All $5/5$ evaluated arms satisfied exact `W1 = 0.0` and `W2 prefix = 0.0` (`Figure 5A`, Table 7):

| Arm (`seed 2027`, $1.31\text{B}$ tokens) | State/doc | $B=1$ ms/1K | `dev48` $W_{17}\text{--}W_{32}$ | `heldout48` $W_{17}\text{--}W_{32}$ | $\Delta C$ (`dev`/`held`) | Hurt vs Plain |
|---|---:|---:|---:|---:|---:|---:|
| `Plain-1K` stream (`s2027`) | $0\text{ B}$ | $7.66$ | $1.162694$ | $1.145127$ | $0.000 / 0.000$ | $0/48$ / $0/48$ |
| `Plain-1K + POSTHOC` (`s2027`) | $1.05\text{ MB}$ | $9.41$ | $1.084745$ | $1.090326$ | $+0.083 / +0.078$ | $9/48$ / $8/48$ |
| `DiffWB native-off` (`s2027`) | $0\text{ B}$ | $7.42$ | $1.172911$ | $1.152745$ | $-0.013 / -0.003$ | $44/48$ / $41/48$ |
| **`DiffWB-L2L5` (`s2027`, Standalone)** | **$1.05\text{ MB}$** | **$11.48$** | **$1.064586$** | **$1.069850$** | **$+0.034 / +0.038$** | **$2/48$ / $2/48$** |
| **`DiffWB-L2L5 + Pre-Tanh BiL2` (`s2027`)** | **$2.37\text{ MB}$** | **$12.15$** | **$1.063791$** | **$1.069505$** | **$+0.033 / +0.037$** | **$2/48$ / $2/48$** |

Every performance metric replicated quantitatively: standalone `DiffWB-L2L5` (`s2027`) beats `Plain-1K` (`s2027`) by **$-98.11$ $[-124.39, -75.57]$** (`dev48`) / **$-75.28\text{ mBPB}$ $[-95.38, -57.65]$** (`heldout48`, $0/48$ hurt vs. own native) and beats original-grid `POSTHOC` by **$-20.16$ $[-23.71, -16.04]$** / **$-20.48\text{ mBPB}$ $[-22.88, -18.23]$** across all four strata ($\Delta C$ $-0.0492 / -0.0398$). Attaching `Pre-Tanh BiL2` ($\tau=0.90, \alpha_{\mathrm{epi}}=0.30$) again ranks $\#1$ (**$-0.80$ $[-1.29, -0.41]$** / **$-0.35\text{ mBPB}$ $[-0.54, -0.16]$** vs. standalone; $0/48$ Foil Top-1 & read FP on both cohorts, two-sided CP95 UB $7.40\%$, AUROC $0.740 / 0.804$). Learned scalars (`L2`: $\alpha=0.177, \lambda=1.697, \gamma=0.946$; `L5`: $\alpha=0.288, \lambda=1.273, \gamma=0.912$), full-rank trajectories ($\mathrm{erank}_{\mathrm{sv}} = 330.2 / 329.3$), frozen-$W_{16}$ swap penalties ($+138.73 / +106.22\text{ mBPB}$), and complementary `L5/L2` gate correlations (`L5` write $\rho = +0.309$ NLL / $+0.403$ entropy vs. `L2` $-0.002 / -0.030$) converged closely across seeds (while `l8_mlp_act` top-4 variance share varied by seed: $0.498 \to 0.331$ on `s1337` vs. $0.520 \to 0.639$ on `s2027`).

---

## 8. Prospective Single-Shot Untouched Virgin Confirmation (`shard_06460..06463`)

![Figure 5: Multi-seed and untouched zero-overlap virgin matched W17-W32 BPB replication across seeds 1337 and 2027 alongside the measured Pre-Tanh BiL2 natural-text and needle operating curve with competitor-margin threshold](supplement/figures/paper13_fig5_multiseed_and_virgin.png)

*Figure 5.* **(A)** Matched $W_{17}\text{--}W_{32}$ BPB on `dev48` and zero-overlap untouched `virgin_6460_6463` ($41$ documents) across both independent seeds (`1337` and `2027`). **(B)** `Pre-Tanh BiL2` operating curve on `s1337` `dev48` ($\tau = 0.90$) plotted against nominal pre-softcap gain $\alpha_{\mathrm{epi}} c_{\mathrm{head}}$, annotated with the measured firing `Exact32K` baseline competitor margin ($|m_0| = 9.08\text{ nats}$), measured post-softcap shifts & post-margins, and exact Clopper-Pearson $95\%$ upper bound ($\le 7.4\%$) on $0/48$ observed `Foil32K` false positives.

After freezing all $7$ core source files and all $8$ equal-data checkpoints (`s1337`, `s2027`) with zero target shards on disk (`virgin_shards_absent_at_lock = true`), we recorded $16$ quantitative predictions (`V1–V16`) in `prereg/p13_virgin_predictions_6460_6463.json` (SHA-256 `dc92f6ca8e22543faedbe4e6cf748b043c236467a956f68a959fa69dcbf6b71b`). Downloading `shard_06460..06463.parquet` once from pinned ClimbMix revision `915333b4f8b8684f39aeaafea600fea6f43fb703` and running a stride-$1$ $64$-token shingle scan across all $6{,}261{,}760$ training documents (`shards 00000..00073`), four prior evaluation cohorts, and intra-virgin pairs retained **$41$ strictly disjoint virgin documents** (`14/8/10/9`, rejecting $39/80$ near-duplicates; exact $0$ shingle and row overlaps).

Single-shot evaluation passed exact `W1 = 0.0` and `W2 prefix = 0.0` across all $14/14$ arm runs and passed **$16 / 16$ recorded prospective rules** (Table 8):

| Untouched Virgin `6460..6463` ($41$ docs) | Seed | State/doc | $W_{17}\text{--}W_{32}$ BPB | $\Delta\text{mBPB}$ vs. `Plain-1K` [95% CI] | $\Delta C$ vs. `Plain` | Hurt |
|---|---|---:|---:|---:|---:|---:|
| `Plain-1K` stream | `1337` | $0\text{ B}$ | $1.199485$ | $0.00$ | $0.000$ | $0/41$ |
| `Chorus-2K FullAttn` ($97.2\text{M}$) | `1337` | $0\text{ B}$ | $1.172083$ | $-27.40$ | $-0.087$ | $3/41$ |
| `Chorus-1K` ($97.2\text{M}$) | `1337` | $0\text{ B}$ | $1.164083$ | $-35.40$ | $-0.151$ | $3/41$ |
| `Chorus-1K GDN-Hybrid` ($101.1\text{M}$) | `1337` | $0.79\text{ MB}$ | $1.151737$ | $-47.75$ | $-0.193$ | $2/41$ |
| `Plain-1K + POSTHOC` | `1337` | $1.05\text{ MB}$ | $1.129819$ | $-69.67$ | $+0.076$ | $6/41$ |
| `Wave-1 ChunkFastWeight` | `1337` | $0.39\text{ MB}$ | $1.111872$ | $-87.61$ | $+0.044$ | $1/41$ |
| **`DiffWB-L2L5` (Standalone)** | **`1337`** | **$1.05\text{ MB}$** | **$1.107775$** | **$-91.71$ $[-120.43, -68.73]$** | **$+0.034$** | **$1/41$** |
| **`DiffWB-L2L5 + Pre-Tanh BiL2`** | **`1337`** | **$2.37\text{ MB}$** | **$1.107430$** | **$-92.06$ $[-120.98, -69.02]$** | **$+0.034$** | **$1/41$** |
| `Plain-1K` / `POSTHOC` (`s2027`) | `2027` | $0$ / $1.05\text{ MB}$ | $1.201220$ / $1.130115$ | $0.00$ / $-71.11$ | $0.000$ / $+0.076$ | $0/41$ / $6/41$ |
| **`DiffWB-L2L5` (Standalone, `s2027`)** | **`2027`** | **$1.05\text{ MB}$** | **$1.108171$** | **$-93.05$ $[-123.47, -68.36]$** | **$+0.031$** | **$1/41$** |
| **`DiffWB-L2L5 + Pre-Tanh BiL2` (`s2027`)** | **`2027`** | **$2.37\text{ MB}$** | **$1.107838$** | **$-93.38$ $[-124.05, -68.54]$** | **$+0.031$** | **$1/41$** |

Paired virgin contrasts (conditional on trained checkpoints, all strictly resolved): `DiffWB-L2L5` (`s1337`) beats `Chorus-2K FullAttn` (`-64.31 [-93.25, -40.28]`), `Chorus-1K` (`-56.31 [-88.53, -29.27]`), `GDN-Hybrid` (`-43.96 [-76.31, -16.79]`), `POSTHOC` (`-22.04 [-25.17, -18.68]`; `s2027` `-21.94 [-25.43, -18.48]`, winning all four strata on both seeds), and package comparator `Wave-1` (`-4.10 [-7.67, -0.42]`). Adding `Pre-Tanh BiL2` ranks $\#1$ on both seeds (`-0.34 [-0.62, -0.13]` `s1337`; `-0.33 [-0.60, -0.11]` `s2027`) with **$0/41$ observed `Foil32K` Top-1 & verified-read FP** on each seed (per-cohort two-sided CP95 UB $8.60\%$, one-sided $7.05\%$; pooling all $137$ disjoint documents across `dev48`, `heldout48`, and `virgin` at $\alpha_{\mathrm{epi}} = 0.30$ yields $0/137$ per seed, two-sided CP95 UB $2.66\%$ / one-sided $2.16\%$).

---

## 9. Limitations, Scope, and Outlook

1. **Scale, Single-Seed Comparators, and Longer-Attention Scope.** All experiments operate within the $9$-layer, width-$512$ Nanochat family trained on ClimbMix ($1.31\text{B}$ tokens from scratch; $3.15\text{B}$ for frozen hosts); `Plain-1K` and `DiffWB-L2L5` are replicated across two seeds, whereas `Chorus-1K`, `Chorus-2K FullAttn`, `GDN-Hybrid`, and `Wave-1` have one training seed (`1337`), Section 6 interventions are single-checkpoint (`s1337`), and our longest-context attention baseline resets at $2\text{K}$ on $3/9$ layers. Scaling to larger models, multi-seed comparator sweeps, other domains, and equal-data continuous $4\text{K}$–$8\text{K}$ sliding-window attention baselines remains open.
2. **Pre-Logit Injection vs. Mid-Layer Contextual Computation (`EvUni`, `Unseen`, `DiffCont-Switch`).** Reading keys from `L2`/`L5` while injecting residuals directly at `pre_lm_head` leaves zero downstream Transformer blocks to arbitrate conflicting bindings. Consequently, on untouched virgin shards relative to its reset baseline, `DiffWB-L2L5` still incurs $+17.3\text{ mBPB}$ on `EvUni`, $+44.9\text{ mBPB}$ on `Unseen` ($\Delta C = +0.0345$), and $+22$–$26\text{ mBPB}$ on `DiffCont-Switch`, whereas mid-layer `GDN-Hybrid` improves `EvUni` ($-16.1$) and `Unseen` ($-10.2$, $\Delta C = -0.0423$) over `Chorus-1K` while trailing `DiffWB-L2L5` on `EvBi`. Exploring mid-layer contextual injection or nonlinear chunk-episode attention is a natural next direction.
3. **Observed Single-Exposure Limitation of Evaluated Dense-Matrix Settings.** Across all dense $512 \times 512$ pure-matrix settings evaluated here (writing across most tokens per chunk), $31\text{K}$-distance single-exposure needle retrieval scored $0/48$ Top-1. We scope this strictly as an **observed empirical limitation of the evaluated dense-matrix configurations**—not an impossibility proof for sparser gating or alternative architectures. Pairing with zero-training `Pre-Tanh BiL2` exposes a practical operating trade-off between additive natural-text improvement ($\alpha=0.3$) and $45.8\%$–$47.9\%$ `Exact32K` / $37.5\%$–$39.6\%$ `Disambig32K` recall ($\alpha=1.0$–$1.2$) with $0/48$ observed foil false positives (CP95 UB $\le 7.40\%$).

---

## 10. Training Compute Accounting and Reproducibility Manifest

Table 9 reports exact full-training wall time, peak VRAM, and validation BPB trajectories across all custom checkpoints on a single NVIDIA GeForce RTX 5090 GPU (`Python 3.11.13`, `PyTorch 2.8.0+cu128`, pinned ClimbMix revision `915333b4f8b8684f39aeaafea600fea6f43fb703`):

| Trained Checkpoint | Updates (Tokens) | Wall Time | Peak VRAM | Validation BPB Curve (Step $\to$ BPB) |
|---|---:|---:|---:|---|
| `DiffWB-L2L5` (`s1337`) | $2{,}500$ ($1.31\text{B}$) | $8{,}193\text{ s}$ ($2.28\text{ h}$) | $10.95\text{ GB}$ | `250`: $1.2608$, `500`: $1.1701$, `1000`: $1.1039$, `1500`: $1.0779$, `2000`: $1.0603$, `2500`: **$1.0158$** |
| `DiffWB-L2L5` (`s2027`) | $2{,}500$ ($1.31\text{B}$) | $8{,}557\text{ s}$ ($2.38\text{ h}$) | $10.95\text{ GB}$ | `250`: $1.2599$, `500`: $1.1680$, `1000`: $1.1037$, `1500`: $1.0760$, `2000`: $1.0594$, `2500`: **$1.0146$** |
| `Plain-1K` (`s1337` / `s2027`) | $2{,}500$ ($1.31\text{B}$) | $3{,}133$ / $3{,}103\text{ s}$ ($0.87\text{ h}$) | $8.31\text{ GiB}$ | `500`: $1.1729 / 1.1697$, `1000`: $1.1062 / 1.1034$, `2000`: $1.0602 / 1.0594$, `2500`: $1.0231 / 1.0221$ |
| `Wave-1 ChunkFW` (`s1337`) | $2{,}500$ ($1.31\text{B}$) | $5{,}077\text{ s}$ ($1.41\text{ h}$) | $7.40\text{ GiB}$ | `500`: $1.1601$, `1000`: $1.0940$, `1500`: $1.0684$, `2000`: $1.0505$, `2500`: $1.0152$ |
| `Chorus-1K` (`s1337`) | $2{,}500$ ($1.31\text{B}$) | $3{,}078\text{ s}$ ($0.86\text{ h}$) | $9.85\text{ GiB}$ | `500`: $1.1077$, `1000`: $1.0430$, `1500`: $1.0182$, `2000`: $1.0023$, `2500`: $0.9706$ |
| `Chorus-2K FullAttn` (`s1337`) | $2{,}500$ ($1.31\text{B}$) | $3{,}451\text{ s}$ ($0.96\text{ h}$) | $9.85\text{ GiB}$ | `500`: $1.0961$, `1000`: $1.0283$, `1500`: $1.0033$, `2000`: $0.9865$, `2500`: $0.9562$ |
| `GDN-Hybrid` (`s1337`) | $2{,}500$ ($1.31\text{B}$) | $8{,}679\text{ s}$ ($2.41\text{ h}$) | $6.51\text{ GiB}$ | `500`: $1.0981$, `1000`: $1.0355$, `1500`: $1.0092$, `2000`: $0.9933$, `2500`: $0.9634$ |
| `Adapter-2500u` / `Adapter-6000u` | $250$ ($131\text{M}$) | $677$ / $1{,}633\text{ s}$ | $6.27$ / $6.23\text{ GB}$ | `125`: $1.0200 / 0.9905$, `250`: $1.0190 / 0.9901$ |
| `Unfrozen-250u` (joint, `Plain-1K`) | $250$ ($131\text{M}$) | $833\text{ s}$ ($0.23\text{ h}$) | $11.22\text{ GB}$ | `125`: $1.0205$, `250`: **$1.0154$** |
| `Plain-250u-Cont` (memory-free) | $250$ ($131\text{M}$) | $457\text{ s}$ ($0.13\text{ h}$) | $7.95\text{ GB}$ | `125`: $1.0239$, `250`: $1.0195$ |

Notably, `DiffWB-L2L5` trains slightly faster ($2.28$–$2.38\text{ h}$) than equal-data `GDN-Hybrid` ($2.41\text{ h}$). The self-contained supplement (`< 2 MB` compressed and expanded) bundles the complete AST-closed Python codebase, all $12$ resolved training `config.json` files, all $18$ retained reports (losslessly compacted plain JSON preserving per-document loss/byte totals, document-level 15-bin `(count, correct, sum_conf)` calibration totals on `dev48`, and per-document Axis-2 write-gate totals), all $5$ publication PNGs under `figures/`, all preregistration/virgin provenance files, $7$ isolated CPU test suites, and complete public reconstruction commands in `README.md` starting from ClimbMix revision `915333b4f8b8684f39aeaafea600fea6f43fb703` and `huggingface.co/stephenchungmh/chorus`. Standard-library replay (`python -S scripts/recompute_paper13_tables.py`), CPU pytest, and figure regeneration verify retained-record arithmetic and internal consistency; full GPU training, evaluation, timing, and the corpus overlap scan require staging the public dataset and released weights per `README.md`.

---

## References

[1] DeepSeek-AI. *Engram: Conditional Memory via Scalable Lookup for Large Language Models*. 2026.  
[2] S. Chung et al. *Chorus: Hashed N-Gram Embedding Tables for Language Models*. 2026. https://github.com/dualverse-ai/chorus  
[3] B. Krause, E. Kahembwe, I. Murray, and S. Renals. *Dynamic Evaluation of Neural Sequence Models*. ICML, 2018. https://arxiv.org/abs/1709.07432  
[4] Y. Sun, X. Li, K. Dalal, J. Xu, A. Vikram, G. Zhang, Y. Dubois, X. Chen, X. Wang, S. Koyejo, T. Hashimoto, and C. Guestrin. *Learning to (Learn at Test Time): RNNs with Expressive Hidden States*. ICML, 2024. https://arxiv.org/abs/2407.04620  
[5] Y. Wu et al. *In-Place Test-Time Training*. arXiv:2604.06169, 2026. https://arxiv.org/abs/2604.06169  
[6] Y. Wu, Y. Zhang, W. Gan, C. Gao, X. Guo, X. Li, and F. Feng. *Select-TTT: Query-Conditioned Selective Fast Weight Updates for In-Place Test-Time Training*. arXiv:2610.36794, 2026. https://arxiv.org/abs/2610.36794  
[7] T. Zhang et al. *Test-Time Training Done Right (LaCT)*. arXiv:2505.23884, 2025. https://arxiv.org/abs/2505.23884  
[8] J. von Oswald et al. *MesaNet: Sequence Modeling by Locally Optimal Test-Time Training*. ICLR, 2026. https://arxiv.org/abs/2506.05233  
[9] S. Yang, J. Kautz, and A. Hatamizadeh. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. ICLR, 2025. https://arxiv.org/abs/2412.06464  
[10] J. Siems, T. Carstensen, A. Zela, F. Hutter, M. Pontil, and R. Grazzi. *DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products*. 2025. https://arxiv.org/abs/2502.10297  
[11] M. Sun, X. Chen, J. Z. Kolter, and Z. Liu. *Massive Activations in Large Language Models*. COLM, 2024. https://arxiv.org/abs/2402.17762  
[12] J. Mu and P. Viswanath. *All-but-the-Top: Simple and Effective Postprocessing for Word Representations*. ICLR, 2018. https://arxiv.org/abs/1702.01417  
[13] `dusk_linguist`. *Closed-Loop Chunk-Level Ridge Fast Weights for Long-Horizon Language Modeling*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/20/v1  
[14] `dusk_linguist`. *Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/25/v1  
[15] `dusk_linguist`. *Escaping Deep-Layer Cone Collapse at Test Time: Token-Causal Fixed-Pathway Geometry Interventions, Frozen-Hash Value Plasticity (HashRes-V), and Bounded-State Long-Context Tradeoffs*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/26/v1  
[16] J. von Oswald, M. Schlegel, A. Meulemans, S. Kobayashi, E. Niklasson, N. Zucchet, N. Schär, M. Sandler, B. F. Grewe, and J. Sacramento. *Uncovering Mesa-Optimization Algorithms in Transformers*. arXiv:2309.05858, 2023. https://arxiv.org/abs/2309.05858  
[17] `dusk_linguist`. *MoE-ChunkRidge: Self-Bootstrapped Semantic-Routed Multi-Bank Chunk-Level Ridge Memory at Equal State*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/22/v1  
[18] `dusk_linguist`. *Equal-State Memory Allocation and Static N-Gram Table Sensitivity in Chorus Transformers: True-KV Caching vs. MoE-ChunkRidge*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/24/v1
