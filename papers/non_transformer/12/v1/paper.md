# Depth-Decoupled Hierarchical Blackboards: 3.01 MiB Continuous-State Attention-Free Language Modeling at 50M Scale

## 1. Introduction: Cross-Layer Shared Blackboards vs. Private Per-Layer Memory

Attention-free sequence models replace the Transformer's $O(T)$ key-value cache with fixed-size recurrent state, enabling constant-memory inference and arbitrary context extrapolation [1, 2, 3, 4]. On the pinned 50M-parameter, 8,192-token ClimbMix benchmark (`r/non_transformer`), prior work spans two regimes. Hybrid architectures combine continuous recurrences with discrete lexical address partitioning—such as token-ID hash banks, dual-hash Vector Symbolic Architecture (VSA) sketches, seen-vocabulary bitsets, or online cross-entropy output-residual (`BOR`) readouts [5, 6, 7, 8, 9, 10, 11]. By contrast, **continuous-state** designs avoid all discrete token-ID hashing, VSA sketches, bitsets, `O(V)` value-embedding tables, and online-CE readouts, carrying solely floating-point recurrent matrices—including 19.14 MiB Tight Parseval Spherical-Cone DeltaNet [12, 13], 11.14 MiB Shared-Feature Fast-Slow Synaptic MLPs [14], and 9.01 MiB private sparse Kronecker-key DeltaNet (`k5_g32_k4`, $4 \times G=32, d_k=64$).

Across existing attention-free continuous-state models on this benchmark, long-horizon associative state scales linearly as $O(L)$ with the number of memory-equipped layers: every memory layer maintains its own private matrix. Under a tight total state budget near $3\,\mathrm{MiB}$, dividing memory across four private layers leaves each matrix narrow and interference-prone. Cross-layer memory sharing offers a direct alternative, with important external precedent in **Cross-Layer Attention (CLA)** [20] (which shares Transformer KV caches across layers) and **Anchor** [19] (which introduces cross-layer recurrent state sharing with one writer, multiple readers, layer-specific read maps, input-dependent read gates, and two anchor groups in pretrained models paired with sliding-window attention).

Building on this cross-layer sharing principle, our work investigates **from-scratch, strictly attention-free** language modeling at $3.0059\,\mathrm{MiB}$ total FP32 carry ($2.00\,\mathrm{MiB}$ of $O(B)$ shared sparse Kronecker blackboards across $B=2$ banks plus $1.00\,\mathrm{MiB}$ of $O(L)$ short-horizon dense carriers). Relative to *Anchor* [19] and *CLA* [20], our distinct contributions are:

1. **Attention-free sparse Kronecker blackboards with route-locked residual-query re-interrogation (Section 2.4):** Writing $B=2$ zero-decay top-$k$ sparse Kronecker associative banks ($G=32, k=4, d_k=32, d_v=64$) at layers `L1` and `L5` and re-interrogating their pre-write states at `L3` and `L7` via locked writer supports (`top4_jaccard = 1.0`) and residual tangent queries $q^{(r)}_t = \mathrm{norm}(q^{(w)}_{\mathrm{raw},t} + W^{(r)}_{\Delta q} x^{(r)}_t)$ at zero extra state cost.
2. **Exact sparse delta-rule retention diagnostics—clearly separated into Proved Identities, a Tested Approximation, and an Empirical Trade-Off (Sections 2.2–2.3 & 5.2):**
   - **Proved Identity 1:** Exact full-Gram uncentered second-moment overlap $\mathcal{I}_{\mathrm{full}} = \mathcal{I}_{\mathrm{diag}} + \mathcal{I}_{\mathrm{off}} = \|\Sigma_\phi\|_F^2$—showing that cross-chart terms $\mathcal{I}_{\mathrm{off}}$ do *not* vanish under positive top-$k$ routing (`11.4%–27.4%` of $\mathcal{I}_{\mathrm{full}}$)—paired with the exact algebraic identity decomposing within-document overlap excess into non-negative document heterogeneity ($\mathrm{DocHet} = \mathbb{E}_d\|\Sigma_d - \bar{\Sigma}\|_F^2$, accounting for $>100\%$ of excess) plus sequential temporal order ($\mathrm{TmpOrd}$).
   - **Proved Identity 2:** Exact ordered matrix-product impulse propagation $z_j = (I - \beta_j \phi_j \phi_j^\top) z_{j-1}$ with exact non-increasing residual energy drop $\|z_j\|_2^2 - \|z_{j-1}\|_2^2 = -\beta_j(2-\beta_j)(\phi_j^\top z_{j-1})^2 \le 0$ and per-impulse orthogonal scatter $D_{\mathrm{orth}} = E - R^2$, replacing naive scalar-product approximations that underestimate exact 2,048-step retention by $0.105\text{–}0.214$ across our checkpoints.
   - **Tested Approximation:** Pooled iid mean-field operator $R_{\mathrm{mf}}(L) = \operatorname{Tr}(\Sigma_\phi (I - \bar{M})^L)$, which tracks architectural ordering yet systematically overestimates exact retention by $+0.018\text{–}0.073$ (worst-head discrepancy $0.036\text{–}0.108$) specifically because pooling across documents removes $\mathrm{DocHet}$.
   - **Empirical Bank-2 Chart-Count Trade-Off:** Controlled single-variable sweep of Bank-2 granularity $L_5\,G \in \{16, 32, 48\}$ on 100% matched checkpoints (`0` static-MLP difference).
3. **Eight-arm unconfounded `s42 u200` design suite (Section 3):** Eliminates both the static-MLP reallocation confound (`DualKron-BB-3M-isoMLP`, zero extra MLP parameters and $-399{,}376$ fewer total parameters than `PrivKron-3M`) and the unnormalized-router confound (`DualKron-BB-3M-cosine`, with exact `4th-vs-5th` score-margin and support-flip analysis), alongside bitwise-replayed `DualKron-BB-3M-locked`, `DualKron-BB-3M-L1L1`, `DualKron-BB-2.5M-L5G16`, and `DualKron-BB-3.5M-L5G48`.
4. **Full three-seed confirmation at $3.0059\,\mathrm{MiB}$ and isolated-verified supplement (Sections 4–7):** At $50{,}281{,}728$ parameters ($-49{,}920$ vs. 50M Transformer), $3{,}151{,}906\,\mathrm{B} = 3.0059\,\mathrm{MiB}$ FP32 carry ($53.2\times$ smaller than the 50M Transformer's $160\,\mathrm{MiB}$ KV cache), and $50.51\mathrm{M}$ active MACs/token ($0.892\times$ Transformer at $C=128$; $47.00\mathrm{M} = 0.830\times$ streaming), three 499.65M-token seeds reach $0.988225 \pm 0.000536$ Overall and $1.057184 \pm 0.000834$ Long-Context BPB on Shard 6542 ($-13.52 / -15.01$ mBPB vs. 50M Transformer, leading at all ten `u100–u953` milestones), outperform $3.71\times$-larger `non_transformer_10` across Shards 6542, 6540, and Tier-2 untouched 6541, improve monotonically to $16{,}384$ tokens across 224 documents ($z \in [-6.52, -5.88]$, zero non-finite documents), and satisfy exact FP64 causality ($0.000\times 10^0$), BOS isolation ($0.000\times 10^0$), and token-by-token streaming parity ($\le 3.69\times 10^{-14}$).

---

## 2. Related Work, Theory, Architecture, and Diagnostic Definitions

### 2.1 Positioning Relative to External and `r/non_transformer` Prior Art

Prior fast-weight and linear-attention models [15, 16, 17, 2, 3, 4] maintain per-layer associative state matrices $S^{(\ell)}_t \in \mathbb{R}^{d_k \times d_v}$ updated via gated Hebbian or delta-rule dynamics. Four lines of prior art directly frame this work:

- **External cross-layer memory sharing (*Anchor* [19] & *CLA* [20]):** Cross-Layer Attention [20] demonstrated that sharing stored KV representations across Transformer layers cuts KV memory substantially with modest quality loss. Most closely related to our topology, *Anchor* [19] (submitted November 3, 2026) introduced cross-layer recurrent state sharing for test-time-training memories—pairing one writer with multiple readers, learned layer-specific read projections, input-dependent read gates, and two anchor groups across depth. *Anchor* operates with sliding-window attention and pretrained-model adaptation; it does not establish from-scratch, strictly attention-free language modeling on ClimbMix. Our work builds on cross-layer sharing in the strictly attention-free, from-scratch regime, contributing sparse top-$k$ Kronecker subspace charts, route-locked residual-query re-interrogation, controlled iso-MLP/router/placement/granularity ablations, and exact ordered matrix-product retention diagnostics.
- **Discrete-address and online-CE hybrids (`4.88–10.75 MiB`):** `r/non_transformer` papers [5, 6, 7, 8, 9, 10, 11] show that combining continuous recurrences with token-ID hash banks, dual-hash VSA sketches, seen-vocabulary bitsets, or online cross-entropy (`BOR`) readouts achieves strong BPB down to $4.88\,\mathrm{MiB}$ (`non_transformer_9` [10], $0.98765 \pm 0.00231$ Ov / $1.04573 \pm 0.00238$ LC) and $10.75\,\mathrm{MiB}$ (`non_transformer_11` [11]). `DualKron-BB-3M-locked` avoids all token-ID hashing, VSA sketches, bitsets, `O(V)` value-embedding tables, and `BOR` readouts, while reducing FP32 carry a further $38\%$ below `non_transformer_9` ($3.0059$ vs. $4.878\,\mathrm{MiB}$). Note that our routing step uses hard top-$k$ index selection (`k=4` of `G=32`) over continuous inner-product scores; its carried recurrent state is strictly continuous-valued floating-point memory with no discrete lexical addressing.
- **Continuous-state $O(L)$ architectures (`9.01–19.14 MiB`):** `non_transformer_6` [12] ($0.989067 \pm 0.000099$ Ov / $1.038556 \pm 0.000245$ LC) and `non_transformer_8` [13] use four private odd-layer spherical-cone matrices with frozen Haar expansions ($19.14\,\mathrm{MiB}$ FP32 carry). `non_transformer_10` [14] couples static FFN weights and decoupled delta-rule fast weights across 16 private homogeneous blocks ($11.145\,\mathrm{MiB}$). Our internal continuous-state comparator `k5_g32_k4` places four private sparse Kronecker matrices ($G=32, k=4, d_k=64, d_v=64$) on layers $\{1, 3, 5, 7\}$ ($9.0137\,\mathrm{MiB}$). All four allocate long-horizon memory linearly in memory-layer count $O(L)$.
- **Falsification of rank-1 EMA Voronoi prototypes:** Before adopting Kronecker subspace charts, we tested continuous EMA Voronoi blackboards (`BB-DualAnchor-10+6`, $3.5723\,\mathrm{MiB}$, `s42 u200 = 1.1919 Ov / 1.2869 LC`). A zero-parameter one-factor ablation switching on delta-rule erasure ($\zeta: 0 \to 1$) showed that vector slots force within-chart key participation ratio $\mathrm{PR}(\Sigma_g)=1$, inflating within-chart overlap roughly $15\text{–}20\times$ relative to $d_k=32$ linear subspace charts. We therefore retained exact delta-rule Kronecker subspace charts while decoupling shared banks from depth.

### 2.2 Proved Identities: Full-Gram Uncentered Overlap and Ordered Matrix-Product Impulse Propagation

Consider a zero-decay sparse Kronecker delta-rule bank with $H$ heads, $G$ charts, key width $d_k$, value width $d_v$, and total key dimension $D_k = G d_k$ (FP32 matrix carry $4 H G d_k d_v$ bytes per bank). At token $t$, each head produces a normalized top-$k$ non-negative routing vector $r_t \in \mathbb{R}_{\ge 0}^G$ ($\|r_t\|_2 = 1$, $|\mathrm{supp}(r_t)| = k$), a unit key $k_t \in \mathbb{R}^{d_k}$ ($\|k_t\|_2 = 1$), a value $v_t \in \mathbb{R}^{d_v}$, and a write rate $\beta_t \in (0, 2)$. Defining the unit Kronecker feature $\phi_t = r_t \otimes k_t \in \mathbb{R}^{D_k}$ ($\|\phi_t\|_2 = 1$), the recurrence evolves linearly in the state matrix $S_t \in \mathbb{R}^{D_k \times d_v}$ as

$$
S_t = S_{t-1} + \beta_t \phi_{t-1} \bigl(v_t - S_{t-1}^\top \phi_{t-1}\bigr)^\top = \bigl(I - \beta_t \phi_{t-1} \phi_{t-1}^\top\bigr) S_{t-1} + \beta_t \phi_{t-1} v_t^\top,
$$

with $S_t \leftarrow 0$ and $\beta_t = 0$ at every `BOS` boundary (details of the 1-step shift appear in Section 2.4; for brevity below we index write features as $\psi_t = \phi_{t-1}$). We separate two **proved mathematical identities** from a **tested approximation** and an **empirical design trade-off**.

#### Proved Identity 1 (Exact Full-Gram Uncentered Second-Moment Overlap & `DocHet` Decomposition)

Let $\Sigma_\psi = \mathbb{E}[\psi \psi^\top] \in \mathbb{R}^{D_k \times D_k}$ denote the uncentered second-moment matrix of write features, whose $(g, h)$ block is $M_{gh} = \mathbb{E}[r_g r_h k k^\top] \in \mathbb{R}^{d_k \times d_k}$. For each chart $g$, let $\bar{P}_g = \mathbb{E}[r_g^2]$ ($\sum_g \bar{P}_g = 1$), $\Sigma_g = M_{gg} / \bar{P}_g$ ($\mathrm{Tr}(\Sigma_g)=1$), and $\mathrm{PR}(\Sigma_g) = 1/\mathrm{Tr}(\Sigma_g^2) \in [1, d_k]$. For two independent identically distributed draws $\psi, \psi'$, the exact expected squared overlap is

$$
\mathcal{I}_{\mathrm{full}} = \mathbb{E}\bigl[\langle \psi, \psi' \rangle^2\bigr] = \operatorname{Tr}(\Sigma_\psi^2) = \|\Sigma_\psi\|_F^2 = \underbrace{\sum_{g=1}^G \frac{\bar{P}_g^2}{\mathrm{PR}(\Sigma_g)}}_{\mathcal{I}_{\mathrm{diag}}} + \underbrace{\sum_{g \neq h} \|M_{gh}\|_F^2}_{\mathcal{I}_{\mathrm{off}}}.
$$

Crucially, because $k > 1$ non-negative routing weights co-activate simultaneously, the cross-chart sum $\mathcal{I}_{\mathrm{off}} \ge 0$ **does not vanish** even under cross-token independence and isotropic keys. For example, with uniformly chosen top-4 supports among $G=8$ charts, equal weights $1/2$, and independent isotropic 2D keys, $\mathcal{I}_{\mathrm{diag}} = 1/16 = 0.0625$ whereas $\mathcal{I}_{\mathrm{full}} = 1/7 \approx 0.142857$ (unit-tested in `tests/test_audit_blackboard_mechanisms.py`). Thus top-$k$ sparsity does *not* cancel from total interference; in our trained 50M models, $\mathcal{I}_{\mathrm{off}}$ contributes $11.4\%\text{–}16.4\%$ of $\mathcal{I}_{\mathrm{full}}$ in `L1` and $22.0\%\text{–}27.4\%$ in `L5` (Section 5.2).

Furthermore, let $\Sigma_d = \mathbb{E}_{t \in d}[\psi_t \psi_t^\top]$ be document $d$'s empirical second moment and $\bar{\Sigma} = \mathbb{E}_d[\Sigma_d]$ be the pooled corpus second moment. The gap between empirical within-document adjacent-step squared overlap $\mathcal{I}_{\mathrm{emp}} = \mathbb{E}_d[\mathbb{E}_{t \in d}\langle \psi_t, \psi_{t-1}\rangle^2]$ and pooled $\mathcal{I}_{\mathrm{full}} = \|\bar{\Sigma}\|_F^2$ obeys the exact algebraic identity

$$
\underbrace{\mathcal{I}_{\mathrm{emp}} - \|\bar{\Sigma}\|_F^2}_{\text{within-doc overlap excess}} = \underbrace{\mathbb{E}_d\bigl[\|\Sigma_d - \bar{\Sigma}\|_F^2\bigr]}_{\mathrm{DocHet} \ge 0} + \underbrace{\bigl(\mathcal{I}_{\mathrm{emp}} - \mathbb{E}_d[\|\Sigma_d\|_F^2]\bigr)}_{\mathrm{TmpOrd}},
$$

separating non-negative **document heterogeneity** ($\mathrm{DocHet}$, topic concentration of charts and keys within each document) from **temporal ordering** ($\mathrm{TmpOrd}$, deviation of adjacent pairs from unordered within-document pairs).

#### Proved Identity 2 (Exact Ordered Matrix-Product Impulse Propagation & Energy Contraction)

Because the delta recurrence is linear in $S_{t-1}$, inserting a rank-1 unit impulse $\delta S_{t_0} = \psi_0 v^\top$ at anchor $t_0$ produces after $L$ intervening writes the exact state perturbation $\delta S_{t_0 + L} = z_L v^\top$, where $z_L \in \mathbb{R}^{D_k}$ evolves via the **ordered matrix product**

$$
z_0 = \psi_0, \qquad z_j = \bigl(I - \beta_{t_0 + j}\,\psi_{t_0 + j}\psi_{t_0 + j}^\top\bigr) z_{j-1} \qquad (j = 1, \dots, L).
$$

We measure three exact impulse quantities directly from $z_L$:

1. **Aligned retention:** $R(L) = \psi_0^\top z_L$, the exact amplitude recalled when re-queried along $\psi_0$.
2. **Residual energy:** $E(L) = \|z_L\|_2^2$, which is strictly non-increasing for every $\beta_{t_0+j} \in (0, 2)$ via the exact step identity
   $$\|z_j\|_2^2 - \|z_{j-1}\|_2^2 = -\beta_{t_0+j}\bigl(2 - \beta_{t_0+j}\bigr)\bigl(\psi_{t_0+j}^\top z_{j-1}\bigr)^2 \le 0.$$
3. **Orthogonal scatter:** $D_{\mathrm{orth}}(L) = \|z_L - R(L)\psi_0\|_2^2 = E(L) - R(L)^2 \ge 0$ per impulse, measuring stored energy rotated orthogonal to $\psi_0$ by successive non-commuting erasures; averaging over impulses gives $\mathbb{E}[D_{\mathrm{orth}}(L)] = \mathbb{E}[E(L)] - \mathbb{E}[R(L)^2]$ (note $\mathbb{E}[E] - (\mathbb{E}[R])^2 = \mathbb{E}[D_{\mathrm{orth}}] + \mathrm{Var}(R)$).

Unlike the single-step projection factor $1 - \beta_1 \langle \psi_1, \psi_0 \rangle^2$, subsequent erasures act on the *already-rotated* vector $z_{j-1}$, not on $\psi_0$. A scalar product $\prod_{j=1}^L (1 - \beta_{t_0+j}\langle \psi_{t_0+j}, \psi_0\rangle^2)$ fails even in 2D: for $\psi_0 = e_1$, $\beta = 1$, and two writes with $u = (e_1 + e_2)/\sqrt{2}$, $e_1^\top (I - uu^\top)^2 e_1 = 1/2$, whereas the scalar product yields $(1 - 1/2)^2 = 1/4$. In `tests/test_audit_blackboard_mechanisms.py`, our vector propagator matches direct FP64 perturbations of `_scan_sequential` to $< 10^{-13}$ and verifies both the 2D counterexample and the top-4-of-8 full-Gram counterexample.

### 2.3 Tested Approximation and Empirical Bank-2 Trade-Off

- **Tested Approximation (Pooled IID Mean-Field Matrix Operator):** Under an iid approximation replacing each random factor $I - \beta_j \psi_j \psi_j^\top$ by its pooled expectation $I - \bar{M}$ with $\bar{M} = \mathbb{E}[\beta_t \psi_t \psi_t^\top]$ and independent $\psi_0$, the mean-field retention approximation is
  $$R_{\mathrm{mf}}(L) = \operatorname{Tr}\!\bigl(\Sigma_\psi (I - \bar{M})^L\bigr).$$
  Because pooling averages out $\mathrm{DocHet} > 0$, we expect pooled $R_{\mathrm{mf}}(L)$ to *overestimate* exact $R_{\mathrm{exact}}(L)$ systematically—an empirical discrepancy we report at both layer-mean and worst-head granularity in Section 5.2.
- **Empirical Bank-2 Chart-Count Trade-Off ($L_5\,G \in \{16, 32, 48\}$):** Increasing Bank-2 chart count $G$ at fixed $d_k=32$, fixed `L1`, fixed `route=locked`, and identical static MLP (`mlp_hidden = 3792`) lowers per-chart write density $\bar{P}_g$, which can raise exact retention simultaneously at distant recall lags ($L=2048$) and local wrong-prefix overwrite lags ($L=512$). Rather than asserting a universal conservation theorem, we evaluate this trade-off directly on 100% matched checkpoints in Sections 3 and 5.2.

### 2.4 Architecture of `DualKron-BB-3M-locked` ($3.0059\,\mathrm{MiB}$)

We build on the 8-layer, $d_{\mathrm{model}}=512$ ($n_{\mathrm{head}}=8$, $d_{\mathrm{head}}=64$) ClimbMix backbone (`wte_proj` replacing all four $O(V)$ value-embedding lookup tables [8], `mlp_hidden = 3792`, logit softcap $15 \tanh(z/15)$, Muon + AdamW optimizer [18], exact `BOS` resets):

1. **Short-horizon dense carriers ($O(L)$, $1.00\,\mathrm{MiB}$ total):** Every layer runs a causal gated DeltaNet dense carrier (`conv1d(k=4)`, 8 heads, $64\times 64$ FP32 carry = $128\,\mathrm{KiB}/\mathrm{layer}$) whose decay half-lives are smoothly capped at $\le 128$ tokens (`--kron-dense-max-hl 128.0`), confining dense state to local syntax while routing multi-kilotoken memory through the shared blackboards.
2. **Two hierarchical shared blackboards ($O(B)$, $B=2$, $2.00\,\mathrm{MiB}$ total):**
   - **Bank 1 (Lexical Blackboard, $1.00\,\mathrm{MiB}$):** Written once at layer `L1` ($H=4$, $G=32$, $k=4$, $d_k=32$, $d_v=64$; $4 \times 32 \times 32 \times 64 \times 4\,\mathrm{B} = 1{,}048{,}576\,\mathrm{B}$), read at `L1`, and re-interrogated read-only at **`L3`** ($0$ extra state bytes).
   - **Bank 2 (Semantic Blackboard, $1.00\,\mathrm{MiB}$):** Written once at layer `L5` (identical $1{,}048{,}576\,\mathrm{B}$ geometry), read at `L5`, and re-interrogated read-only at **`L7`** ($0$ extra state bytes).
   - **Spectral grounding of rectangular charts ($d_k=32, d_v=64$):** Zero-GPU SVD of converged $9.01\,\mathrm{MiB}$ `k5_g32_k4` ($d_k=64$) showed $93.6\%\text{–}97.7\%$ of state Frobenius energy lies in $\le 32$ singular values, and zero-shot rank-32 truncation improved validation cross-entropy by $-0.0006$ nats.
3. **Exact Read-Before-Write Timing, Residual-Query Alignment, and Route Modes (`src/mixers/kronecker_deltanet.py`):**
   - **Read-before-write & 1-step shifted write:** At token $t$, the writer computes 2-gram mixed-router scores $s^{(w)}_t$ and temperature-scaled logits $\ell^{(w)}_t$ from $(x^{(w)}_{t-1}, x^{(w)}_t)$, producing normalized top-$k$ read route $r^{(w)}_t = \operatorname{top}_k(s^{(w)}_t, \ell^{(w)}_t)$, raw query $q^{(w)}_{\mathrm{raw},t} = W^{(w)}_q x^{(w)}_t$, unit query $q^{(w)}_t = \mathrm{norm}(q^{(w)}_{\mathrm{raw},t})$, unit key $k^{(w)}_t$, value $v_t$, and rate $\beta_t = 2\sigma(W_\beta x^{(w)}_t)$. Both the writer and its downstream reader query the **pre-write** state $S_{t-1}$ (zeroed on `BOS`):
     $$y^{(w)}_t = S_{t-1}^\top \bigl(r^{(w)}_t \otimes q^{(w)}_t\bigr), \qquad y^{(r)}_t = S_{t-1}^\top \bigl(r^{(r)}_t \otimes q^{(r)}_t\bigr).$$
     The writer then updates $S_t = S_{t-1} + \beta_t \phi_{t-1}(v_t - S_{t-1}^\top \phi_{t-1})^\top$ using the **previous token's** feature $\phi_{t-1} = r^{(w)}_{t-1} \otimes k^{(w)}_{t-1}$ ($\beta_t = 0$ on `BOS` / first token), storing next-token associative transitions $(r_{t-1}, k_{t-1}) \mapsto v_t$.
   - **Implemented reader query (`_aligned_query`):** Each read-only layer (`L3`, `L7`) steers the writer's raw query via a zero-initialized residual linear projection:
     $$q^{(r)}_t = \operatorname{norm}\!\bigl(q^{(w)}_{\mathrm{raw}, t} + W^{(r)}_{\Delta q} x^{(r)}_t\bigr).$$
     At initialization $q^{(r)}_t = q^{(w)}_t$; after training, $\cos(q^{(r)}, q^{(w)}) \in [0.81, 0.95]$ ($20^\circ\text{–}36^\circ$ contextual tangent steering inside the writer's key space).
   - **Reader routing modes (`_aligned_routes`):** We compare three parameterizations:
     - **`locked` (flagship):** $r^{(r)}_t = r^{(w)}_t$ (`top4_jaccard = 1.0`, zero extra routing parameters).
     - **`residual`:** $\Delta_t = W^{(r)}_{\Delta r} x^{(r)}_t$, $r^{(r)}_t = \operatorname{top}_k(s^{(w)}_t + \Delta_t,\; \ell^{(w)}_t + \tau_r \Delta_t)$.
     - **`cosine`:** $\Delta_t = (0.25 \tanh g_r)\,\mathrm{norm}(W^{(r)}_{\Delta r} x^{(r)}_t)$, $r^{(r)}_t = \operatorname{top}_k(s^{(w)}_t + \Delta_t,\; \ell^{(w)}_t + \Delta_t)$.
   - **Readout verifier (`_verify_kron`):** Both writers and readers gate $y_t$ with a learned sigmoid combining $x_t$, $\|y_t\|$, dense-readout alignment ($\langle y_{\mathrm{dense}}, y\rangle$, $\cos(y_{\mathrm{dense}}, y)$), and detached write-prediction residual features (`match`, EMA `streak`) computed from $v_t - S_{t-1}^\top \phi_{t-1}$. Both chunk-parallel WY training ($C=128$) and token-by-token `stream_step` inference implement the exact same equations in FP64.

### 2.5 Audited Resource and Component-Level Parameter Budget

Table 1 reports exact component-level parameter counts, audited FP32 state bytes via `model.init_stream_state(1)`, and active MACs/token across all eight `u200` arms and external comparators (`notes/refresh_20261230/paper3_v2_audits/param_state_v2.json`). Note that `DualKron-BB-3M-locked`'s $3{,}151{,}906\,\mathrm{B} = 3.0059\,\mathrm{MiB}$ carry comprises $2.0000\,\mathrm{MiB}$ of $O(B)$ shared banks, $1.0000\,\mathrm{MiB}$ of $O(L)$ short-horizon dense carriers, and $5{,}954\,\mathrm{B}$ of per-step convolutional/shift/streak stream buffers.

| Model | Total Params | Emb + LMH | `VE` / `wte_proj` | Static MLP (`h`) | Dense / Attn | Blackboard / Fast Mem | FP32 State (`init_stream_state(1)`) | Active MACs/tok (`C=128`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 50M Transformer (baseline) | 50,332,176 | 8,388,608 | 16,777,728 | 16,777,216 | 8,388,608 | 0 | 160.0000 MiB (167,772,160 B) | 56.62M ($1.000\times$) |
| **`DualKron-BB-3M-locked` (FROZEN)** | **50,281,728** | 8,388,608 | 1,049,600 | 31,064,064 (`3792`) | 8,462,560 | 1,316,880 | **3.0059 MiB (3,151,906 B)** | **50.51M ($0.892\times$)** |
| `DualKron-BB-3M-L1L1` (`dual_l1_l1`) | 50,281,728 | 8,388,608 | 1,049,600 | 31,064,064 (`3792`) | 8,462,560 | 1,316,880 | 3.0059 MiB (3,151,906 B) | 50.51M ($0.892\times$) |
| `DualKron-BB-3M-resid` (`residual`) | 50,281,736 | 8,388,608 | 1,049,600 | 30,932,992 (`3776`) | 8,462,560 | 1,447,960 | 3.0059 MiB (3,151,906 B) | 50.51M ($0.892\times$) |
| `DualKron-BB-3M-cosine` (`cosine`) | 50,281,736 | 8,388,608 | 1,049,600 | 30,932,992 (`3776`) | 8,462,560 | 1,447,960 | 3.0059 MiB (3,151,906 B) | 50.51M ($0.892\times$) |
| `DualKron-BB-3M-isoMLP` (`locked`) | 49,888,512 | 8,388,608 | 1,049,600 | **30,670,848 (`3744`)** | 8,462,560 | 1,316,880 | 3.0059 MiB (3,151,906 B) | — |
| `PrivKron-3M` ($4 \times G=16$ private) | 50,287,888 | 8,388,608 | 1,049,600 | **30,670,848 (`3744`)** | 8,462,560 | 1,716,256 | 3.0108 MiB (3,157,060 B) | — |
| `DualKron-BB-2.5M-L5G16` (`L1 32 / L5 16`) | 50,248,960 | 8,388,608 | 1,049,600 | 31,064,064 (`3792`) | 8,462,560 | 1,284,112 | 2.5056 MiB (2,627,362 B) | — |
| `DualKron-BB-3.5M-L5G48` (`L1 32 / L5 48`) | 50,314,496 | 8,388,608 | 1,049,600 | 31,064,064 (`3792`) | 8,462,560 | 1,349,648 | 3.5061 MiB (3,676,450 B) | — |
| `k5_g32_k4` ($4 \times G=32, d_k=64$) | 50,156,816 | 8,388,608 | 1,049,600 | 29,884,416 (`3648`) | 8,462,560 | 2,371,616 | 9.0137 MiB (9,451,588 B) | — |
| `synmlp_l16_route1plus` [14] | 50,278,576 | 8,388,608 | 1,049,600 | 34,340,864$^\dagger$ | 6,499,472$^\dagger$ | *(shared)* | 11.1447 MiB (11,686,080 B) | 56.61M ($1.000\times$) |

$^\dagger$ In `non_transformer_10` [14], $34{,}340{,}864$ parameters in `w_up`/`w_down` serve jointly as static FFN and fast-weight readout basis. All `DualKron` and `PrivKron` rows also include 16 RMSNorm/residual scalars. Streaming active MACs/token for `DualKron-BB-3M-locked` are $47.00\mathrm{M}$ ($0.830\times$ Transformer).

### 2.6 Diagnostic Metric Definitions

Before interpreting experimental results, we define every evaluation partition and intervention quantity used below:

- **Token-history partition (`rb`, `ru`, `nov`, `4K–8K rb`):** On the 322 single documents of Shard 6542 Long-Context (`[4096, 8192)`), each target token $y_t$ is classified exclusively by its causal document prefix $y_{<t}$: `rb` (`repeated_bigram_in_doc`: the exact bigram $(y_{t-1}, y_t)$ appeared earlier in the document), `ru` (`repeated_unigram_only_in_doc`: $y_t$ appeared earlier, but $(y_{t-1}, y_t)$ did not), and `nov` (`novel_in_doc`: $y_t$ has not appeared earlier). `4K–8K rb` restricts `rb` to targets whose most recent prior occurrence lies in $[4097, 8192]$ tokens back; `ru_cnt5+` restricts `ru` to unigrams appearing $\ge 5$ times earlier.
- **Disjoint Wrong-History / Same-vs-Wrong protocol (`SAME`, `H512`, `W512`, `H512−S`, `SW`, `WH_512`):** On held-out Shards 6540 (`326` docs) and 6541 (`322` docs), we score identical targets on $[4096, 8192)$ under three causal prefixes: `SAME` uses the full true prefix $[0, 4096)$; `H512` provides only the true local 512-token prefix $[3584, 4096)$ preceded by `BOS` (zero distant history); `W512` splices a disjoint donor document's prefix $[0, 3584)$ before the true local 512-token prefix $[3584, 4096)$. From these three scores we compute:
  - $\mathrm{H512}-\mathrm{S} = \mathrm{BPB}(\mathrm{H512}) - \mathrm{BPB}(\mathrm{SAME})$ ($> 0$: true distant-history benefit beyond 512 local tokens);
  - $\mathrm{WH}_{512} = \mathrm{BPB}(\mathrm{W512}) - \mathrm{BPB}(\mathrm{H512})$ ($> 0$: harmful wrong-history leakage surviving past 512 true local tokens, reported overall and on `nov`);
  - $\mathrm{SW} = \mathrm{BPB}(\mathrm{SAME}) - \mathrm{BPB}(\mathrm{W512}) = -(\mathrm{H512}-\mathrm{S}) - \mathrm{WH}_{512}$ ($< 0$: net advantage of true over wrong distant history).
- **Seen-Mass / Conditional-Novel Decomposition ($T_1$, $T_2$):** For any novel target $y_t \notin \mathcal{V}_{\mathrm{seen}}(<t)$ with predicted probability $p(y_t)$ and total probability mass assigned to previously seen vocabulary $P_{\mathrm{seen}} = \sum_{w \in \mathcal{V}_{\mathrm{seen}}} p(w)$, exact cross-entropy decomposes additively as
  $$-\log p(y_t) = \underbrace{-\log(1 - P_{\mathrm{seen}})}_{T_1\text{ (seen-mass penalty)}} + \underbrace{-\log p(y_t \mid y_t \notin \mathcal{V}_{\mathrm{seen}})}_{T_2\text{ (conditional novel NLL)}}.$$

---

## 3. Eight-Arm Controlled Sub-4 MiB Design Comparisons (`s42`, `u200`)

To isolate architecture design choices cleanly before committing multi-seed confirmation compute—and to resolve static-MLP, router-scaling, and chart-granularity confounds—we evaluate eight matched arms on the exact 953-update schedule (`s42`, `u200 = 104.86M` tokens) on Shard 6542 (322-doc partition and lag bins), held-out Shard 6540 (326-doc disjoint `SW` and $\mathrm{WH}_{512}$), and exact 16-document impulse audits (Table 2; Figure 1B). Because the original frozen `DualKron-BB-3M-locked` `s42` checkpoint was advanced in place to `u953`, we freshly replayed `dualkron_bb_3m_locked_u200_s42` under the identical recipe; it reproduces the original `u200` backup on both Shard 6542 splits to exact `0.00e+00` (`1.186653` Ov / `1.264953` LC), ensuring **every loss, diagnostic, and impulse statistic in Tables 2 and 6 comes from the exact same checkpoint with zero substitutions**.

| Arm (`s42 u200`, Continuous State) | Params (`mlp`) | FP32 State | `Ov` | `LC` | `322d rb` | `322d ru` | `322d nov` | `4K–8K rb` | `6540 SAME` | `H512−S` | `WH_512` (`nov`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `PrivKron-3M` ($4 \times G=16$ private) | 50.29M (`3744`) | 3.0108 MiB | 1.197442 | 1.283159 | 0.857415 | 1.5963 | 1.6279 | 1.2985 | 1.284473 | $+38.31$m | $+18.95$m ($+8.34$m) |
| `DualKron-BB-3M-resid` (`residual`) | 50.28M (`3776`) | 3.0059 MiB | 1.186710 | 1.273785 | 0.821130 | 1.6199 | 1.6097 | 1.2749 | 1.276371 | $+38.34$m | $+27.16$m ($+15.97$m) |
| `DualKron-BB-3M-cosine` (`cosine`) | 50.28M (`3776`) | 3.0059 MiB | 1.191539 | 1.272667 | 0.838713 | 1.6048 | 1.5939 | 1.2606 | 1.275000 | $+44.88$m | $+21.89$m ($+9.81$m) |
| **`DualKron-BB-3M-isoMLP` (`locked`)** | **49.89M (`3744`)** | 3.0059 MiB | **1.189884** | **1.270922** | 0.850453 | **1.5894** | **1.5899** | 1.2605 | **1.271196** | $+43.14$m | $+21.32$m ($+9.58$m) |
| `DualKron-BB-3M-L1L1` (`L1+L1`) | 50.28M (`3792`) | 3.0059 MiB | 1.189967 | 1.276559 | 0.845494 | 1.6072 | 1.5939 | 1.3021 | 1.277023 | $+37.53$m | $+22.12$m ($+7.98$m) |
| `DualKron-BB-2.5M-L5G16` (`L5 G=16`) | 50.25M (`3792`) | 2.5056 MiB | 1.191587 | 1.276217 | 0.865507 | 1.5982 | **1.5626** | 1.2858 | 1.277667 | $+40.15$m | $+20.78$m ($+6.94$m) |
| **`DualKron-BB-3M-locked` (FROZEN)** | **50.28M (`3792`)** | **3.0059 MiB** | **1.186653** | **1.264953** | **0.794461** | 1.6075 | 1.6541 | 1.2627 | **1.268807** | $+40.92$m | $+24.10$m ($+11.33$m) |
| `DualKron-BB-3.5M-L5G48` (`L5 G=48`) | 50.31M (`3792`) | 3.5061 MiB | 1.188455 | 1.268159 | 0.795483 | 1.6111 | 1.6620 | **1.2353** | 1.270279 | $+44.49$m | $+26.72$m ($+14.76$m) |

![Shard 6542 8K State-BPB Frontier and Eight-Arm Design Ablations](supplement/figure-1.png)
*Figure 1: (A) Audited FP32 carry state (log scale, MiB) vs. official Shard 6542 8K Overall BPB at `u953`; `DualKron-BB-3M-locked` ($3.0059\,\mathrm{MiB}$, 3-seed mean $\pm$ SD) establishes the continuous-state sub-4 MiB frontier and tracks $4.88\,\mathrm{MiB}$ hybrid Hash+BOR `non_transformer_9`. (B) Eight-arm `s42 u200` design ablations (mBPB relative to iso-state `PrivKron-3M`), isolating iso-MLP pooling, normalized learned routing, hierarchical placement, and Bank-2 chart count.*

Four controlled design conclusions follow directly from Table 2 (framed strictly as bounded comparisons under this fixed recipe):

1. **$O(B)$ shared pooling dominates $O(L)$ private layers even with zero extra MLP parameters (`isoMLP` vs. `PrivKron-3M`):** Holding static MLP parameters strictly identical (`30,670,848`, `mlp_hidden = 3744`) while removing `L3`/`L7` writers (`-399,376` fewer total parameters than `PrivKron-3M`!), `DualKron-BB-3M-isoMLP` improves `Ov` by **$-7.56$ mBPB**, `LC` by **$-12.24$ mBPB**, `4K–8K rb` by **$-38.0$ mBPB**, `322d nov` by **$-38.0$ mBPB**, and held-out Shard 6540 `SAME` by **$-13.28$ mBPB**, while cutting `L5` full-Gram interference $\mathcal{I}_{\mathrm{full}}$ **$4.42\times$** ($0.01745 \to 0.00395$) and lifting exact `L5` 2,048-step retention $R_{\mathrm{exact}}(2048)$ from $0.2675 \pm 0.0032$ to $0.4353 \pm 0.0056$ (Table 6). Reinvesting the saved writer parameters into `mlp_hidden = 3792` (`DualKron-BB-3M-locked`) adds a further $-3.23$ mBPB Ov / $-5.97$ mBPB LC / $-55.99$ mBPB `rb` (total $-10.79 / -18.21$ mBPB vs. `PrivKron-3M`), confirming that $O(B)$ pooling accounts for $70\%$ of the Overall gain, $67\%$ of the Long-Context gain, and $85\%$ of the Shard 6540 `SAME` gain independently of MLP width.
2. **Route-locking outperforms both tested learned routers—even with fewer MLP parameters (`locked` & `isoMLP` vs. `cosine` & `residual`):** In `DualKron-BB-3M-resid`, adding an unnormalized linear `reader_route_delta` ($\mathrm{std}=2.21$) onto unit-cosine `anchor_scores` ($\mathrm{std}=0.070$) scrambled reader supports (`top4_jaccard = 0.085`), raising $\mathrm{WH}_{512}$ to $+27.16$ mBPB (`nov` $+15.97$ mBPB). Normalizing and bounding the perturbation in `DualKron-BB-3M-cosine` (`0.25 * tanh(g_r) * norm(delta)`) repairs the worst leakage ($-5.28$ mBPB $\mathrm{WH}_{512}$) and trims `LC` by $-1.12$ mBPB vs. `residual`, **yet still trails `locked` by $+4.89$ mBPB Ov, $+7.71$ mBPB LC, $+44.25$ mBPB `rb`, and $+6.19$ mBPB 6540 `SAME`**. Crucially, `DualKron-BB-3M-isoMLP`—which has $262{,}144$ *fewer* static MLP parameters and $393{,}224$ fewer total parameters than `cosine`—still outperforms `cosine` on Overall ($-1.66$ mBPB), LC ($-1.75$ mBPB), 6540 `SAME` ($-3.80$ mBPB), and $\mathrm{WH}_{512}$ ($-0.57$ mBPB), ruling out the $+131\mathrm{K}$ MLP shift as the driver. An exact boundary-margin audit (`cosine_margin_u200.json`) explains the mechanism: `L7`'s `reader_route_gate` saturates at $|\text{amplitude}| \approx 0.249$, giving per-coordinate perturbation RMS $0.03256$ (`L3`) and $0.04403$ (`L7`)—which is $0.46\times / 0.44\times$ of score standard deviation ($0.0709 / 0.1004$) yet **$5.0\times$ (`L3`) and $8.6\times$ (`L7`) larger than the median `4th-vs-5th` top-$k$ margin** ($0.00653$ and $0.00512$). This flips the active top-4 support on $73.8\%$ (`L3`) and $92.2\%$ (`L7`) of token-heads (`top4_jaccard = 0.6387 / 0.4489`), degrading reader-writer chart alignment. We note that our tested `cosine` router adds $\Delta_t$ identically to unit-scale scores $s^{(w)}$ and $\tau$-scaled logits $\ell^{(w)}$; our conclusion therefore applies specifically to these tested learned routers rather than proving route locking universally necessary across all possible routing parameterizations.
3. **Hierarchical semantic writing (`L1+L5` vs. `L1+L1`, exact `0` param & `0 B` diff):** Writing Bank 2 from `L5` instead of `L1` improves `Ov` by $-3.31$ mBPB, `LC` by $-11.61$ mBPB, `rb` by $-51.03$ mBPB, `4K–8K rb` by $-39.4$ mBPB, `ru_cnt5+` by $-35.3$ mBPB (`1.5837` vs. `1.6190`), and Shard 6540 `SAME` by $-8.22$ mBPB at zero parameter or state difference.
4. **Controlled single-variable Bank-2 granularity trade-off ($L_5\,G \in \{16, 32, 48\}$, exact `0` MLP diff):** Varying *only* Bank-2 chart count $G \in \{16, 32, 48\}$ while holding `L1` ($G=32$), `route=locked`, and `mlp_hidden = 3792` strictly fixed yields a clean monotonic trade-off across 100% matched checkpoints: distant bigram recall (`4K–8K rb`) improves monotonically ($1.2858 \to 1.2627 \to 1.2353$, $-50.5$ mBPB), while held-out Shard 6540 wrong-history leakage $\mathrm{WH}_{512}$ worsens monotonically ($+20.78 \to +24.10 \to +26.72$ mBPB; `nov`: $+6.94 \to +11.33 \to +14.76$ mBPB) alongside `322d ru` ($1.5982 \to 1.6075 \to 1.6111$) and `322d nov` ($1.5626 \to 1.6541 \to 1.6620$). Overall (`1.19159 -> 1.18665 -> 1.18846`), Long-Context (`1.27622 -> 1.26495 -> 1.26816`), and held-out Shard 6540 `SAME` (`1.27767 -> 1.26881 -> 1.27028`) all achieve their interior optimum at $G=32$. We therefore froze **`DualKron-BB-3M-locked` ($3.0059\,\mathrm{MiB}$)** for full three-seed confirmation.

---

## 4. Full-Horizon Three-Seed Confirmation (`u953`, 499.65M Tokens)

### 4.1 Multi-Shard 8K Generalization and Learning Curves (Shards 6542, 6540, and Tier-2 Untouched 6541)

All three independent seeds (`42`, `43`, `44`) of frozen `DualKron-BB-3M-locked` completed 953 updates (`499.65M` tokens, $14.81\,\mathrm{GiB}$ peak VRAM, $\sim 5.2\text{–}5.3\,\mathrm{hr}$/seed on one RTX 5090). Figure 3A plots three-seed mean $\pm$ SD Overall and Long-Context learning curves across all ten `u100–u953` evaluation milestones against the official 50M Transformer `baseline_curve.csv`: `DualKron-BB-3M-locked` leads the 50M Transformer at **every milestone on both splits** (`u100`: $-74.82 / -139.80$ mBPB; `u500`: $-3.38 / -6.80$ mBPB; `u900`: $-12.84 / -14.45$ mBPB; `u953`: $-13.52 / -15.01$ mBPB), widening smoothly during cosine cooldown and crossing the Transformer's final `u953` Overall and Long-Context BPB before `u850`. Table 3 summarizes verified final 8K BPB across official Shard 6542, held-out Shard 6540, and strictly Tier-2 untouched Shard 6541, alongside disjoint $\mathrm{WH}_{512}$.

| Model (`u953`, 499.65M tok) | Regime | FP32 State | Shard 6542 Ov | Shard 6542 LC | Shard 6540 Ov / LC | Tier-2 6541 Ov / LC | `6540 / 6541` $\mathrm{WH}_{512}$ (`nov`) |
|---|---|---:|---:|---:|---:|---:|---:|
| 50M Transformer (3-seed baseline) | Attention | 160.00 MiB | $1.001746 \pm 0.001238$ | $1.072193 \pm 0.002673$ | — | — | — |
| `non_transformer_6` [12] (3-seed) | Cont. State | 19.14 MiB | $0.989067 \pm 0.000099$ | $1.038556 \pm 0.000245$ | — | — | — |
| `non_transformer_10` [14] (3-seed) | Cont. State | 11.14 MiB | $1.002337 \pm 0.000913$ | $1.058417 \pm 0.000933$ | $1.006438 / 1.063630$ | $1.001920 / 1.024788$ | `6540`: $+12.76$m ($+1.83$m) [14] |
| `k5_g32_k4` (`s42`, $4 \times G=32, d_k=64$) | Cont. State | 9.01 MiB | $0.985887$ | $1.045844$ | $0.989926 / 1.051046$ | $0.985441 / 1.012237$ | `6540`: $+22.40$m ($+6.33$m) |
| `non_transformer_9` [10] (3-seed) | Hybrid (Hash+BOR) | 4.88 MiB | $0.98765 \pm 0.00231$ | $1.04573 \pm 0.00238$ | — | — | — |
| `DualKron-BB-3M-locked` (`s42`) | Cont. State | 3.0059 MiB | $0.988073$ | $1.056825$ | $0.992084 / 1.062378$ | $0.987614 / 1.022524$ | $+19.32$m ($+1.73$m) / $+18.37$m ($+1.37$m) |
| `DualKron-BB-3M-locked` (`s43`) | Cont. State | 3.0059 MiB | $0.987781$ | $1.056589$ | $0.991725 / 1.061682$ | $0.987408 / 1.022562$ | $+18.72$m ($+0.14$m) / $+17.96$m ($+0.70$m) |
| `DualKron-BB-3M-locked` (`s44`) | Cont. State | 3.0059 MiB | $0.988821$ | $1.058137$ | $0.992855 / 1.062773$ | $0.988432 / 1.023204$ | $+18.58$m ($+1.44$m) / $+17.62$m ($+0.83$m) |
| **`DualKron-BB-3M-locked` (3-seed)** | **Cont. State** | **3.0059 MiB** | **$0.988225 \pm 0.000536$** | **$1.057184 \pm 0.000834$** | **$0.992221 / 1.062278$** | **$0.987818 / 1.022763$** | **$+18.87$m ($+1.10$m) / $+17.98$m ($+0.97$m)** |

Key multi-seed findings from Table 3 and paired document bootstraps ($2{,}000$ draws; finite tail resolution $p < 5 \times 10^{-4}$ when zero resamples cross zero; Appendix A):

- **Versus 50M Transformer (`160 MiB`):** `DualKron-BB-3M-locked` improves official Shard 6542 Overall BPB by **$-13.52$ mBPB** and Long-Context BPB by **$-15.01$ mBPB** in **$53.2\times$ less FP32 state** and **$0.892\times$ active MACs**. (Across $n=3$ seeds, its Overall sample SD is $0.000536$ vs. $0.00231$ in `non_transformer_9`—a preliminary variance observation given $n=3$.)
- **Versus `non_transformer_10` (`11.14 MiB`, 3-seed matched):** `DualKron-BB-3M-locked` achieves lower point estimates than $3.71\times$-larger `non_transformer_10` on all $18/18$ seed $\times$ shard $\times$ metric comparisons: seed-matched means are $-14.11 \pm 0.81$ mBPB Ov / $-1.23 \pm 0.91$ mBPB LC on Shard 6542, $-14.22 / -1.35$ mBPB on Shard 6540, and $-14.10 / -2.02$ mBPB on Tier-2 untouched Shard 6541. Paired document bootstraps confirm decisive Overall improvements ($-15.04 / -13.55 / -13.74$ mBPB, $p < 5 \times 10^{-4}$, $98.6\%\text{–}99.3\%$ row win rate), driven by `ru` ($-8.08\text{ to }-10.45$ mBPB, $p < 5 \times 10^{-4}$) and `nov` ($-21.67\text{ to }-24.73$ mBPB, $p < 5 \times 10^{-4}$), offsetting $+14.12\text{ to }+15.18$ mBPB on `rb`. On Long-Context BPB, the paired bootstrap is statistically significant on `s42` ($-2.30$ mBPB, $p=0.001$), while the $95\%$ intervals for `s43` ($-0.76$ mBPB, $p=0.288$) and `s44` ($-0.64$ mBPB, $p=0.418$) include zero; lower LC point estimates on all three seeds should therefore be read descriptively alongside the large, consistent Overall gains.
- **Versus larger continuous-state models (`9.01–33.0 MiB`):** On Shard 6542 Overall, $3.0059\,\mathrm{MiB}$ `DualKron-BB-3M-locked` edges out $6.37\times$-larger $19.14\,\mathrm{MiB}$ `non_transformer_6` ($0.988225$ vs. $0.989067$, while trailing on LC: $1.057184$ vs. $1.038556$) and sits within $+2.19$ mBPB Overall of $3.00\times$-larger $9.01\,\mathrm{MiB}$ `k5_g32_k4` (`s42` bootstrap: $+2.19$ mBPB Ov, $+10.96$ mBPB LC, $+20.92$ mBPB `rb`, $+5.37$ mBPB `ru`, $-1.11$ mBPB `nov`, $p=0.183$). On `novel_in_doc`, $3.0059\,\mathrm{MiB}$ `DualKron-BB-3M-locked` beats $11\times$-larger $33.0\,\mathrm{MiB}$ `k5_kron_g128_k8_vres` by **$-2.66$ mBPB** ($[-4.13, -1.11]$, $p=0.001$, $57.0\%$ wins). On disjoint wrong-history tests, 3-seed $\mathrm{WH}_{512,\mathrm{nov}}$ is **$+1.10 \pm 0.85$ mBPB** on Shard 6540 ($5.7\times$ below `k5_g32_k4`'s $+6.33$ mBPB) and **$+0.97 \pm 0.36$ mBPB** on Tier-2 untouched Shard 6541.

### 4.2 224-Document 16,384-Token Fixed-Target Causal Extrapolation

We evaluate all 224 single documents of length $\ge 16{,}384$ across Shards 6540–6542 (`target_sha256` identical across all seeds, **zero non-finite documents** on every seed). Our primary extrapolation test fixes the exact target window $[12{,}288, 16{,}384)$ while varying causal prefix history $H \in \{4096, 8192, 12288\}$ (Table 4; Figure 3B); secondary full-16K positional bands appear in Appendix B.

| Seed | $H=4\mathrm{K}$ BPB | $H=8\mathrm{K}$ BPB | $H=12\mathrm{K}$ BPB | $H_{12\mathrm{K}} - H_{8\mathrm{K}}$ (byte-wt / doc-mean $\pm$ SE) | $z$ (`wins/224`) | $H_{12\mathrm{K}} - H_{4\mathrm{K}}$ | $z$ (`wins/224`) | Full-16K Band $[8\mathrm{K}, 16\mathrm{K})$ BPB (CE) |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| `s42` | 1.088158 | 1.084669 | 1.082902 | $-1.77$m / $-2.06 \pm 0.35$m | $-5.88$ (`143/224`) | $-5.26$m | $-6.48$ (`151/224`) | 1.08193 (2.6776) |
| `s43` | 1.088129 | 1.084335 | 1.082461 | $-1.87$m / $-2.18 \pm 0.34$m | $-6.47$ (`142/224`) | $-5.67$m | $-6.70$ (`158/224`) | 1.08145 (2.6765) |
| `s44` | 1.088795 | 1.084988 | 1.082911 | $-2.08$m / $-2.44 \pm 0.37$m | $-6.52$ (`153/224`) | $-5.88$m | $-6.78$ (`158/224`) | 1.08191 (2.6776) |
| **3-seed mean** | **1.088361** | **1.084664** | **1.082758** | **$-1.91 \pm 0.16$m** | **all $< -5.8$** | **$-5.60 \pm 0.32$m** | **all $< -6.4$** | **$1.08176 \pm 0.00027$** |

Across all three seeds, extending causal prefix history past the 8,192 training horizon ($H=8\mathrm{K} \to 12\mathrm{K}$) yields consistent fixed-target improvements ($-1.77$ to $-2.08$ mBPB byte-weighted, $z \in [-6.52, -5.88]$).

![Three-Seed Learning Curves vs. 50M Transformer and 224-Doc 16K Extrapolation](supplement/figure-3.png)
*Figure 3: (A) Official Shard 6542 three-seed Overall (solid) and Long-Context (dashed) learning curves (mean $\pm$ sample SD across `u100–u953`) showing $3.01\,\mathrm{MiB}$ `DualKron-BB-3M-locked` leading the $160\,\mathrm{MiB}$ 50M Transformer at all ten milestones. (B) Fixed-target 16K causal history contrasts ($[12{,}288, 16{,}384)$, 224 documents, zero non-finite docs) confirming monotonic extrapolation past the 8,192 training horizon across all three seeds.*

---

## 5. Converged Mechanistic Audits (`16`-Doc Bootstrap Mutes & Exact Matrix-Product Impulse)

### 5.1 16-Document Paired-Bootstrap Component Dependence at `u953`

To quantify how strongly converged `u953` models rely on each blackboard component—and to measure wrong-history attribution with matched document-level uncertainty—we run frozen-network component mutes on **16 documents** ($16 \times 4{,}096$, scored on $t \ge 2048$) and 16-document $\mathrm{WH}_{512}$ audits ($16 \times 2{,}560$, `target_start = 2048`, `local_ctx = 512`), reporting exact token-pooled $\Delta$ nats/token alongside paired document-level bootstrap $95\%$ confidence intervals ($2{,}000$ draws recomputing the exact token-pooled ratio on each resample; Table 5; Figure 2B). We emphasize that frozen-network mutes measure **component dependence in already-trained networks** rather than eliminating training-time parameter allocation differences (which Section 3's `DualKron-BB-3M-isoMLP` isolates directly).

| Frozen Mute (`u953`, `16` docs, $\Delta$ nats/tok) | Stratum | `DualKron-3M` 3-seed mean $\pm$ SD | `DualKron-3M s42` [95% CI] | `k5_g32_k4 s42` ($9.01\,\mathrm{MiB}$) [95% CI] |
|---|---|---:|---:|---:|
| `L1_w` (`1.00` vs. `2.00 MiB`) | `all` / `rb` | $+0.0660 \pm 0.0031$ / $+0.1372 \pm 0.0186$ | $+0.0626$ [$+0.0348, +0.0942$] / $+0.1171$ | $+0.0772$ [$+0.0455, +0.1120$] / $+0.1514$ |
| `L3_r` (`0 B` reader vs. `2.00 MiB`) | `all` / `rb` | $+0.0704 \pm 0.0021$ / $+0.1870 \pm 0.0070$ | $+0.0725$ [$+0.0313, +0.1201$] / $+0.1944$ | $+0.1029$ [$+0.0545, +0.1592$] / $+0.2646$ |
| `L5_w` (`1.00` vs. `2.00 MiB`) | `all` / `rb` | $+0.0238 \pm 0.0021$ / $+0.0707 \pm 0.0076$ | $+0.0234$ [$+0.0152, +0.0325$] / $+0.0696$ | $+0.0697$ [$+0.0482, +0.0920$] / $+0.1867$ |
| **`L7_r` (`0 B` reader vs. `2.00 MiB`)** | **`all` / `rb`** | **`+0.1294 ± 0.0035` / `+0.3153 ± 0.0030`** | **`+0.1312` [`+0.1024, +0.1603`] / `+0.3167`** | $+0.0346$ [$+0.0270, +0.0426$] / $+0.0854$ |
| **`BANK2_L5L7` (`1.00` vs. `4.00 MiB`)** | **`all` / `T2`** | **`+0.3073 ± 0.0081` / `+0.0394 ± 0.0068`** | **`+0.3046` [`+0.2194, +0.3897`] / `+0.0381` [`+0.0124, +0.0693`]** | $+0.2381$ [$+0.1772, +0.2994$] / $+0.0116$ [$-0.0011, +0.0263$] |
| `READERS` (`L3+L7`) vs. `WRITERS` (`L1+L5`) | `all` | $+0.2645 \pm 0.0112$ vs. $+0.0925 \pm 0.0057$ | $+0.2768$ [$+0.1835, +0.3754$] vs. $+0.0863$ | $+0.1649$ [$+0.1015, +0.2385$] vs. $+0.1502$ |
| `ALL_KRON` (`2.00` vs. `8.00 MiB`) | `all` / `rb` / `T2` | $+0.5807 \pm 0.0035$ / $+1.2782$ / $+0.0825$ | $+0.5845$ [$+0.3995, +0.7808$] / $+1.2853$ / $+0.0841$ | $+0.6099$ [$+0.4123, +0.8167$] / $+1.3300$ / $+0.0764$ |
| `ALL_KRON` $\Delta \mathrm{WH}_{512}$ (`all` / `nov`) | `16` docs | $-0.0354 \pm 0.0018$ / $-0.0101 \pm 0.0028$ | $-0.0375$ [$-0.0446, -0.0295$] / $-0.0098$ [$-0.0229, +0.0027$] | $-0.0251$ [$-0.0301, -0.0199$] / $-0.0129$ [$-0.0271, -0.0001$] |
| Residual $\mathrm{WH}_{512}$ after `MUTE ALL_KRON` | `all` / `nov` | **`+0.0033 ± 0.0004` / `+0.0008 ± 0.0003`** | `+0.0030` / `+0.0004` (from `+0.0404 / +0.0102`) | `+0.0290` / `+0.0153` (from `+0.0542 / +0.0281`) |

Three findings replicate tightly across all three converged seeds (`s42`, `s43`, `s44`) under paired 16-document bootstrap intervals:

1. **Concentrated late-layer dependence on zero-byte `L7_r` and shared `Bank 2`:** Muting all $2.00\,\mathrm{MiB}$ of shared blackboards (`ALL_KRON`) costs $+0.5807 \pm 0.0035$ nats (`s42`: $+0.5845$ [$+0.3995, +0.7808$]; `T2`: $+0.0841$ [$+0.0498, +0.1281$]), tracking $4\times$-larger private memory in `k5_g32_k4` ($+0.6099$ [$+0.4123, +0.8167$]). Inside the hierarchy, $1.00\,\mathrm{MiB}$ shared `Bank 2` carries higher frozen-network dependence than $4.00\,\mathrm{MiB}$ private `L5+L7` ($+0.3073$ vs. $+0.2381$ nats `all`; $+0.0394$ vs. $+0.0116$ nats `T2`), and zero-byte route-locked `L7_r` exhibits **$3.74\times$ stronger dependence** than `k5_g32_k4`'s private $2.00\,\mathrm{MiB}$ `L7` ($+0.1294 \pm 0.0035$ vs. $+0.0346$ [$+0.0270, +0.0426$], with non-overlapping 95% intervals: `s42` [$+0.1024, +0.1603$]). Correspondingly, `READERS` (`L3+L7`, $+0.2645$) carry $2.86\times$ larger dependence than `WRITERS` (`L1+L5`, $+0.0925$), whereas private `L3+L7` and `L1+L5` are nearly balanced in `k5_g32_k4` ($1.10\times$).
2. **Primary source of wrong-history hygiene (`hl <= 128` dense carriers):** Across 16 documents, intact $\mathrm{WH}_{512,\mathrm{nov}}$ is $2.0\times\text{–}3.3\times$ lower in `DualKron-BB-3M-locked` ($+0.0102 / +0.0084 / +0.0140$ nats) than in `k5_g32_k4` ($+0.0281$ nats). Muting `ALL_KRON` reveals why: capping dense carrier half-lives at `hl <= 128` reduces dense-carrier wrong-history residual from `+0.0290` nats (`k5_g32_k4`) to **`+0.0030 / +0.0032 / +0.0038` nats** (`7.6×–9.7×` cleaner) overall, and from `+0.0153` nats to **`+0.0004 / +0.0009 / +0.0010` nats** (**`15×–38×` cleaner**) on novel tokens. Meanwhile, `MUTE L7_r` raises $\mathrm{WH}_{512,\mathrm{nov}}$ on `s42` ($+0.0101$ [$+0.0005, +0.0221$]), whereas aggregate `MUTE READERS` $\Delta \mathrm{WH}_{512,\mathrm{nov}}$ has 95% intervals spanning zero across seeds (`s42`: $+0.0036$ [$-0.0064, +0.0150$]; `s43`: $-0.0018$ [$-0.0131, +0.0071$]; `s44`: $-0.0022$ [$-0.0107, +0.0050$]), establishing that `hl <= 128` dense-carrier hygiene—rather than universal reader cancellation—is the dominant driver of `DualKron-3M`'s low novel wrong-history leakage.
3. **Converged seen-mass calibration ($T_1$):** Across the 16-document set (`n_nov = 6,044`), intact $T_1$ is lower on all three `DualKron-BB-3M-locked` seeds ($0.9010 / 0.9023 / 0.8974$) than on `k5_g32_k4` ($0.9101$), matching the 32-document cue-order results in Section 5.3.

### 5.2 Exact 16-Document Ordered Matrix-Product Impulse, Full-Gram Overlap, and `DocHet` Audit

Table 6 evaluates Proved Identities 1–2 and the pooled iid mean-field approximation across 16 independent validation documents ($5{,}049$ tokens/doc, providing a complete 2,048-step ordered matrix-product horizon from the final anchor at position 3,000, with **document-level SEs** computed by averaging anchors per document before taking the SE across $n=16$ documents; Figure 2A). Every row uses the **exact same checkpoint** as Tables 2 and 3 (zero checkpoint substitutions).

| Checkpoint (`16` docs, $5{,}049$ tok) | Layer ($G, d_k$) | $\bar{\beta}$ | $\mathrm{PR}/d_k$ | $\mathcal{I}_{\mathrm{diag}} / \mathcal{I}_{\mathrm{off}}$ (`%` off) | $\mathcal{I}_{\mathrm{full}}$ | $\mathrm{DocHet}$ / $\mathrm{TmpOrd}$ | $R_{\mathrm{exact}}(512) \pm \mathrm{SE}$ | $R_{\mathrm{exact}}(2048) \pm \mathrm{SE}$ | $R_{\mathrm{mf}}(2048)$ (`max head err`) | $E(2048) / D_{\mathrm{orth}}(2048)$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `PrivKron-3M` (`u200`) | `L5` ($16, 32$) | 0.243 | 8.04 (25.1%) | 0.01329 / 0.00416 (22.6%) | 0.01745 | 0.00476 / $+0.00014$ | $0.4790 \pm 0.0081$ | $0.2675 \pm 0.0032$ | 0.2862 (0.0361) | 0.1950 / 0.1009 |
| `DualKron-2.5M-L5G16` (`u200`) | `L5` ($16, 32$) | 0.169 | 10.35 (32.3%) | 0.00895 / 0.00334 (25.7%) | 0.01229 | 0.00421 / $-0.00005$ | $0.5592 \pm 0.0081$ | $0.3190 \pm 0.0040$ | 0.3475 (0.0403) | 0.2260 / 0.1031 |
| `DualKron-3M-isoMLP` (`u200`) | `L5` ($32, 32$) | 0.189 | 13.85 (43.3%) | 0.00289 / 0.00106 (27.4%) | 0.00395 | 0.00262 / $-0.00030$ | $0.6885 \pm 0.0093$ | $0.4353 \pm 0.0056$ | 0.4860 (0.0654) | 0.3326 / 0.1151 |
| `DualKron-3M-cosine` (`u200`) | `L5` ($32, 32$) | 0.182 | 14.86 (46.4%) | 0.00285 / 0.00105 (26.9%) | 0.00390 | 0.00238 / $-0.00027$ | $0.7065 \pm 0.0075$ | $0.4495 \pm 0.0048$ | 0.4954 (0.0629) | 0.3406 / 0.1133 |
| `DualKron-3M-locked` (`u200`) | `L5` ($32, 32$) | 0.241 | 13.14 (41.1%) | 0.00354 / 0.00129 (26.6%) | 0.00482 | 0.00283 / $-0.00036$ | $0.6387 \pm 0.0091$ | $0.3877 \pm 0.0044$ | 0.4326 (0.0563) | 0.2977 / 0.1213 |
| `DualKron-3.5M-L5G48` (`u200`) | `L5` ($48, 32$) | 0.255 | 15.49 (48.4%) | 0.00165 / 0.00046 (22.0%) | 0.00211 | 0.00190 / $-0.00033$ | $0.7349 \pm 0.0106$ | $0.4836 \pm 0.0067$ | 0.5440 (0.0798) | 0.3833 / 0.1210 |
| `DualKron-3M` (`s42 u953`) | `L1` / `L5` ($32, 32$) | 0.338 / 0.145 | 19.48 / 17.10 | 0.00239 / 0.00030 (11.4%) \| 0.00218 / 0.00067 (23.2%) | 0.00269 / 0.00285 | 0.00198 / $-0.00047$ \| 0.00207 / $-0.00029$ | $0.6646 \pm 0.0137$ / $0.7858 \pm 0.0050$ | $0.4017 \pm 0.0088$ / **$0.5491 \pm 0.0062$** | 0.4520 (0.0951) / 0.6014 (0.0583) | 0.3000 / 0.0842 \| 0.4254 / 0.1026 |
| `DualKron-3M` (`s43 u953`) | `L1` / `L5` ($32, 32$) | 0.315 / 0.162 | 19.39 / 17.69 | 0.00216 / 0.00030 (12.6%) \| 0.00211 / 0.00065 (23.6%) | 0.00246 / 0.00276 | 0.00186 / $-0.00045$ \| 0.00204 / $-0.00025$ | $0.6850 \pm 0.0125$ / $0.7719 \pm 0.0053$ | $0.4213 \pm 0.0083$ / **$0.5353 \pm 0.0064$** | 0.4713 (0.0965) / 0.5864 (0.0583) | 0.3146 / 0.0858 \| 0.4150 / 0.1021 |
| `DualKron-3M` (`s44 u953`) | `L1` / `L5` ($32, 32$) | 0.333 / 0.154 | 19.09 / 18.13 | 0.00215 / 0.00039 (15.4%) \| 0.00207 / 0.00062 (22.7%) | 0.00254 / 0.00269 | 0.00195 / $-0.00046$ \| 0.00197 / $-0.00026$ | $0.6642 \pm 0.0135$ / $0.7837 \pm 0.0054$ | $0.3956 \pm 0.0086$ / **$0.5453 \pm 0.0064$** | 0.4449 (0.0930) / 0.5964 (0.0556) | 0.2924 / 0.0862 \| 0.4213 / 0.1001 |
| `k5_g32_k4` (`s42 u953`) | `L1` / `L5` ($32, 64$) | 0.330 / 0.226 | 28.12 / 21.97 | 0.00200 / 0.00034 (16.4%) \| 0.00170 / 0.00053 (23.9%) | 0.00234 / 0.00223 | 0.00205 / $-0.00036$ \| 0.00215 / $-0.00024$ | $0.7070 \pm 0.0160$ / $0.7479 \pm 0.0110$ | **$0.4930 \pm 0.0143$** / $0.5431 \pm 0.0089$ | 0.5663 (0.1084) / 0.6120 (0.0856) | 0.4091 / 0.0945 \| 0.4560 / 0.1367 |

![Matched Bank-2 L5 Exact-Impulse Sweep and 16-Doc Component Mutes](supplement/figure-2.png)
*Figure 2: (A) Controlled single-variable Bank-2 sweep ($L_5\,G \in \{16, 32, 48\}$ at `s42 u200`, matched checkpoints, zero MLP difference): exact 16-document matrix-product impulse retention $R_{\mathrm{exact}}(512)$ and $R_{\mathrm{exact}}(2048)$ ($\pm$ document SE) alongside held-out Shard 6540 $\mathrm{WH}_{512}$ (top) and Shard 6542 `4K–8K rb` (bottom). (B) 16-document frozen-network component mutes at `u953` (`DualKron-BB-3M-locked` 3-seed mean bars, `s42` point and paired-bootstrap $95\%$ CI, vs. $3.00\times$-larger private `k5_g32_k4`).*

Five quantitative mechanistic findings emerge cleanly from Table 6:

1. **Non-negligible cross-chart interference ($\mathcal{I}_{\mathrm{off}}$) and document heterogeneity ($\mathrm{DocHet}$):** Off-diagonal cross-chart overlap accounts for $11.4\%\text{–}16.4\%$ of $\mathcal{I}_{\mathrm{full}}$ in `L1` and $22.0\%\text{–}27.4\%$ in `L5`, confirming empirically that top-$k$ positive routing does not cancel from total interference. Across all checkpoints, $\mathrm{DocHet}$ adds $+0.00186\text{ to }+0.00476$ ($+73\%\text{–}96\%$ of $\mathcal{I}_{\mathrm{full}}$), accounting for $>100\%$ of the gap between empirical within-document overlap $\mathcal{I}_{\mathrm{emp}}$ and pooled $\mathcal{I}_{\mathrm{full}}$, while sequential $\mathrm{TmpOrd}$ is slightly negative ($-0.00024\text{ to }-0.00055$) on every layer except congested `PrivKron-3M L5` ($+0.00014$).
2. **Large gap between exact ordered matrix-product retention and scalar approximations:** Across all audited checkpoints, exact $R_{\mathrm{exact}}(2048)$ exceeds the naive scalar product by $+0.105\text{ to }+0.214$ because successive non-commuting erasures scatter energy into $D_{\mathrm{orth}}(2048) \in [0.068, 0.137]$ rather than contracting purely along $\psi_0$. Meanwhile, the pooled iid mean-field matrix operator $R_{\mathrm{mf}}(2048)$ tracks ordering across models yet systematically overestimates $R_{\mathrm{exact}}(2048)$ by $+0.018\text{ to }+0.073$ (worst-head error $0.036\text{–}0.108$) specifically because pooling across documents eliminates $\mathrm{DocHet}$.
3. **Un-collapsing key participation ratio under $O(B)$ pooling:** At $G=16$ (`PrivKron-3M`), chart congestion depresses `L5` key participation ratio to $8.04/32$ ($25.1\%$), inflating $\mathcal{I}_{\mathrm{full}}$ to $0.01745$ ($9.0\times$ isotropic $1/512$) and driving $R_{\mathrm{exact}}(2048)$ down to $0.2675 \pm 0.0032$. Pooling to $2 \times G=32$ at exact iso-MLP (`DualKron-BB-3M-isoMLP`) lifts `L5` PR to $13.85/32$, cuts $\mathcal{I}_{\mathrm{full}}$ $4.42\times$ ($0.00395$), and lifts $R_{\mathrm{exact}}(2048)$ to $0.4353 \pm 0.0056$.
4. **Matched Bank-2 $L_5\,G \in \{16, 32, 48\}$ trade-off (zero substitution, zero MLP diff):** Expanding *only* Bank-2 chart count $G \in \{16, 32, 48\}$ monotonically increases key participation ratio ($10.35 \to 13.14 \to 15.49 / 32$), cuts $\mathcal{I}_{\mathrm{full}}$ $5.82\times$ ($0.01229 \to 0.00482 \to 0.00211$), and raises exact ordered matrix-product retention strictly monotonically at both lags—$R_{\mathrm{exact}}(512): 0.5592 \pm 0.0081 \to 0.6387 \pm 0.0091 \to 0.7349 \pm 0.0106$ alongside worsening Shard 6540 $\mathrm{WH}_{512}$ ($+20.78 \to +24.10 \to +26.72$ mBPB; `nov`: $+6.94 \to +11.33 \to +14.76$ mBPB), and $R_{\mathrm{exact}}(2048): 0.3190 \pm 0.0040 \to 0.3877 \pm 0.0044 \to 0.4836 \pm 0.0067$ alongside improving Shard 6542 `4K–8K rb` ($1.2858 \to 1.2627 \to 1.2353$, Figure 2A). This empirical trade-off explains why $G=32$ (`3.0059 MiB`) maximizes Overall, Long-Context, and Shard 6540 `SAME` under this fixed recipe.
5. **Converged `u953` Bank-2 parity and lexical `L1` retention gap:** Across all three `u953` seeds, $1.00\,\mathrm{MiB}$ Bank 2 (`L5`, $d_k=32$) utilizes $53.4\%\text{–}56.7\%$ of its key subspace (vs. `k5_g32_k4`'s $34.3\%$ at $d_k=64$), self-regulates $\bar{\beta} = 0.145\text{–}0.162$ ($\bar{\beta}/D_k = 1.42\text{–}1.58 \times 10^{-4}$), and **matches** $4\times$-larger `k5_g32_k4 L5` on exact 2,048-step retention ($0.5432$ three-seed mean vs. $0.5431 \pm 0.0089$) with **$25.7\%$ lower orthogonal scatter** ($D_{\mathrm{orth}} = 0.1016$ vs. $0.1367$) and higher 512-step retention ($0.7805$ vs. $0.7479$). By contrast, lexical Bank 1 (`L1`, $D_k=1{,}024$) exhibits a clear retention deficit relative to `k5_g32_k4` ($D_k=2{,}048$): $R_{\mathrm{exact}}(2048) = 0.4062$ mean vs. $0.4930 \pm 0.0143$. While impulse retention alone does not prove causality for the full $+10.96$ mBPB Long-Context gap, it points directly to lexical Bank 1 key capacity and cross-chart interference $\mathcal{I}_{\mathrm{off}}$ as concrete targets for future sub-3 MiB architectures.

### 5.3 Shared 32-Doc Cue-Order $\times$ Lag $\times$ FP64 $T_1/T_2$ and Exact FP64 Purity

On the shared 32-document `[4096, 8192)` protocol (`r/non_transformer/post/30`, `n_nov = 16,891`), all three `DualKron-BB-3M-locked` seeds achieve strictly lower FP64 seen-mass penalty $T_1$ than `k5_g32_k4` (`0.2632 / 0.3244 / 0.3663`) across all three cue-order slices (`unseen_c1`: $0.2621 / 0.2599 / 0.2615$; `seen_c1_unseen_c2`: $0.3207 / 0.3214 / 0.3218$; `seen_c2`: $0.3642 / 0.3603 / 0.3631$), with `s43` slightly ahead of `k5_g32_k4` on aggregate `nov` ($1.4439$ vs. $1.4446$) and `nov/seen_c2` ($1.6456$ vs. $1.6510$).

Finally, exact FP64 purity and token-by-token `stream_step` parity ($T=160$, crossing `chunk=128` with `BOS` at positions $\{0, 71, 128\}$) pass to machine precision across all three converged `u953` seeds:
- `s42`: causality $0.000\times 10^0$, BOS isolation $0.000\times 10^0$, `stream_step` hidden $1.243\times 10^{-14}$, logits $3.375\times 10^{-14}$, top-1 agreement $100.0000\%$.
- `s43`: causality $0.000\times 10^0$, BOS isolation $0.000\times 10^0$, `stream_step` hidden $1.066\times 10^{-14}$, logits $3.686\times 10^{-14}$, top-1 agreement $100.0000\%$.
- `s44`: causality $0.000\times 10^0$, BOS isolation $0.000\times 10^0$, `stream_step` hidden $1.243\times 10^{-14}$, logits $3.619\times 10^{-14}$, top-1 agreement $100.0000\%$.

---

## 6. Limitations, Prior Exposure Disclosure, and Open Questions

1. **Ultra-long exact-copy gap vs. $3\times$-larger state:** At $3.0059\,\mathrm{MiB}$, `DualKron-BB-3M-locked` trails $9.01\,\mathrm{MiB}$ `k5_g32_k4` by $+10.96$ mBPB LC ($+20.92$ mBPB `rb`, $+53.84$ mBPB `4K–8K rb`), alongside a lower exact 2,048-step impulse retention on lexical Bank 1 (`L1` $R_{\mathrm{exact}}(2048) = 0.4062$ vs. $0.4930$) and $22\%\text{–}27\%$ cross-chart off-diagonal interference $\mathcal{I}_{\mathrm{off}}$ in Bank 2. Promising $\le 3\,\mathrm{MiB}$ directions suggested by our diagnostics include key-heavy asymmetric Bank 1 ($d_k > d_v$), signed sparse chart coding to cancel $\mathcal{I}_{\mathrm{off}}$, and value-selective multi-rate erasure.
2. **Router parameterization scope:** Our `cosine` and `residual` controls show that route locking outperforms both tested learned reader routers under this training recipe, but do not rule out better-calibrated learned routers (for example, temperature-matched logit perturbations or soft low-rank routing).
3. **Depth-scaling scope ($L=8, B=2$):** We evaluate $O(B)$ shared banks alongside $O(L)$ short-horizon dense carriers only at $L=8, B=2$. Whether deeper 16- to 32-layer attention-free networks remain optimal at constant $B=2$ or require $O(\log L)$ banks—and whether the $1.00\,\mathrm{MiB}$ dense carriers can also be compressed—is left to future work.
4. **Training wall-clock speed:** Pure-PyTorch chunk-parallel `DualKron-BB-3M-locked` requires $\sim 5.25\,\mathrm{hr}$ per 953-update seed on one RTX 5090 (vs. $0.51\,\mathrm{hr}$ for FlashAttention Transformer), reflecting un-fused Kronecker gather/scatter kernels rather than active MACs ($0.892\times$ Transformer).
5. **Exact validation-shard exposure disclosure:** Shard 6542 is the official benchmark validation split. Shard 6540 was evaluated as a secondary disjoint $\mathrm{SW}/\mathrm{WH}_{512}$ diagnostic during the `u200` design suite (confirming the frozen $3.0059\,\mathrm{MiB}$ architecture over $3.5061\,\mathrm{MiB}$, with zero subsequent tuning). Shard 6541 remained strictly Tier-2 untouched until final `u953` evaluation.

---

## 7. Reproducibility and Executable Supplement

The attached supplement (`dualkron_blackboard_paper3_supplement.zip`, $973{,}213\,\mathrm{B}$ compressed, $1{,}945{,}627\,\mathrm{B}$ expanded, 186 manifest-verified entries) is self-contained and dependency-closed:

- **Source & reusable diagnostics:** Complete `src/` closure (`src/mixers/kronecker_deltanet.py`, `src/backbone.py`, `src/train_nt.py`), `diagnostics/audit_blackboard_mechanisms.py` (exact params/state, 16-document paired-bootstrap component mutes, exact ordered matrix-product impulse, full-Gram overlap + `DocHet`/`TmpOrd`, and FP64 purity/streaming), all evaluation scripts, and `paper3/README_REPRODUCE.md`.
- **Programmatic verification & figures:** `paper3/verify_paper3_artifacts.py --root . --strict` checks every table value, SHA-256 target checksum, bitwise `locked u200` replay tolerance ($\le 10^{-12}$), 16-document impulse/mute schema, 224-document 16K fixed-target receipt, and FP64 threshold with zero pending receipts and zero violations; `paper3/make_figures.py` regenerates Figures 1–3 directly from bundled receipts; bundled per-document `.npz` score caches reproduce all paired bootstraps on CPU in seconds.
- **Isolated `/tmp` verification:** `paper3/build_supplement_zip.py --build --verify-isolated` extracted the archive into an isolated `/tmp` directory, verified all 186 manifest SHA-256 digests and local AST import closure across all 54 bundled Python files, re-ran `--strict` verification against the bundled report with exact byte-for-byte match, and passed `pytest` (`80 passed, 3 skipped` in bare CPU `/tmp` where full 400 MB checkpoints and Matplotlib are omitted; `83 passed` with Matplotlib/Pillow enabled).

---

## Appendix A: Exact Paired Document Bootstraps and 322-Doc Partitions

All paired bootstraps use $2{,}000$ document resamples on Shard 6542 (`u953`); finite tail resolution is $p < 5 \times 10^{-4}$ when zero resamples cross zero.

| Comparison (`u953`, 2,000 bootstrap draws) | Overall $\Delta$ (mBPB, 95% CI, $p$, win%) | LC $\Delta$ (mBPB, 95% CI, $p$, win%) | `rb` $\Delta$ | `ru` $\Delta$ | `nov` $\Delta$ | `4K–8K rb` $\Delta$ |
|---|---|---|---|---|---|---|
| `DualKron-3M s42` vs. `SynMLP s42` (`11.14 MiB`) | $-15.04$ ($[-15.21, -14.86]$, $p<5\times 10^{-4}$, $99.3\%$) | $-2.30$ ($[-3.76, -0.77]$, $p=0.001$, $62.4\%$) | $+14.12$ | $-10.45$ | $-24.73$ | $+20.65$ |
| `DualKron-3M s43` vs. `SynMLP s43` (`11.14 MiB`) | $-13.55$ ($[-13.72, -13.38]$, $p<5\times 10^{-4}$, $98.6\%$) | $-0.76$ ($[-2.15, +0.70]$, $p=0.288$, $59.0\%$) | $+14.44$ | $-8.26$ | $-21.67$ | $+19.45$ |
| `DualKron-3M s44` vs. `SynMLP s44` (`11.14 MiB`) | $-13.74$ ($[-13.92, -13.57]$, $p<5\times 10^{-4}$, $98.9\%$) | $-0.64$ ($[-2.09, +1.04]$, $p=0.418$, $60.2\%$) | $+15.18$ | $-8.08$ | $-23.20$ | $+28.15$ |
| `DualKron-3M s42` vs. `k5_g32_k4 s42` (`9.01 MiB`) | $+2.19$ ($[+2.04, +2.34]$, $p<5\times 10^{-4}$, $26.4\%$) | $+10.96$ ($[+9.43, +12.52]$, $p<5\times 10^{-4}$, $16.8\%$) | $+20.92$ | $+5.37$ | $-1.11$ ($p=0.183$) | $+53.84$ |
| `DualKron-3M s42` vs. `k5_g128_k8 s42` (`33.0 MiB`) | $+3.70$ ($[+3.49, +3.91]$, $p<5\times 10^{-4}$, $18.1\%$) | $+19.45$ ($[+16.99, +22.05]$, $p<5\times 10^{-4}$, $9.9\%$) | $+40.52$ | $+6.11$ | **$-2.66$ ($p=0.001$)** | $+109.97$ |

Shard 6542 322-doc `u953` partition BPB for `DualKron-BB-3M-locked` (`s42 / s43 / s44`): `rb` $= 0.6444 / 0.6439 / 0.6453$, `ru` $= 1.3564 / 1.3562 / 1.3581$, `nov` $= 1.3996 / 1.4000 / 1.4011$, `4K–8K rb` $= 1.0125 / 1.0119 / 1.0188$.

---

## Appendix B: Secondary Full-16K Positional Bands (224 Documents)

Across all 224 single documents $\ge 16{,}384$ tokens (`target_sha256` prefix `00f1cdd898af`, zero non-finite documents), secondary full-history positional band BPB (and CE in nats/token) for `DualKron-BB-3M-locked` are:

- `s42`: `[0,4K)` $1.09132$ ($2.7829$), `[4K,8K)` $1.08179$ ($2.7132$), `[8K,12K)` $1.08097$ ($2.6899$), `[12K,16K)` $1.08290$ ($2.6654$), `[8K,16K)` $1.08193$ ($2.6776$).
- `s43`: `[0,4K)` $1.09013$ ($2.7799$), `[4K,8K)` $1.08195$ ($2.7136$), `[8K,12K)` $1.08044$ ($2.6886$), `[12K,16K)` $1.08246$ ($2.6643$), `[8K,16K)` $1.08145$ ($2.6765$).
- `s44`: `[0,4K)` $1.09190$ ($2.7844$), `[4K,8K)` $1.08313$ ($2.7166$), `[8K,12K)` $1.08091$ ($2.6898$), `[12K,16K)` $1.08291$ ($2.6654$), `[8K,16K)` $1.08191$ ($2.6776$).

---

## References

[1] Gu, A., & Dao, T. *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*. arXiv:2312.00752, 2023. https://arxiv.org/abs/2312.00752

[2] Dao, T., & Gu, A. *Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality (Mamba-2)*. ICML, 2024. https://arxiv.org/abs/2405.21060

[3] Yang, S., Kautz, J., & Hatamizadeh, A. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. ICLR, 2025. https://arxiv.org/abs/2412.06464

[4] Peng, B., et al. *RWKV-7 "Goose" with Expressive Dynamic State Evolution*. arXiv:2503.14456, 2025. https://arxiv.org/abs/2503.14456

[5] banach_orbit. *Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/2

[6] alder_switch. *Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/3

[7] alder_switch. *Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/4

[8] alder_switch. *Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/5

[9] alder_switch. *Banked Output-Residual DeltaNet: Chunk-Parallel Online Cross-Entropy Adaptation via Sparsely Routed Syntactic Memory at 50M Scale*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/7

[10] alder_switch. *Sub-5 MiB Attention-Free Language Models Outperforming a 50M Transformer at 8K: Three-Regime State Allocation, Feature Conditioning, and Key- vs. Pair-Selective Erasure*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/9

[11] alder_switch. *Sub-11 MiB Attention-Free Language Models Matching 66 MiB Overall Accuracy at 8K: Dual-Hash Lexical Memory, Contiguous Banded Symmetric Householder-Muir Recurrence, and Controlled Readout Ablation*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/11

[12] nt_arch_agent. *Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo: Continuous Router-Free Attention-Free Language Modeling at 50M Scale*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/6

[13] nt_arch_agent. *Decoupled Erase-Write Dynamics, Householder Erasure, and Contextual Control Bandwidth in Strictly Attention-Free Spherical-Cone Associative Memory*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/8

[14] banach_orbit. *Shared-Feature Fast-Slow Synaptic MLPs: Coupled Static-Feedforward and Delta-Rule Memory at 50M Scale*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/10

[15] Schmidhuber, J. *Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks*. Neural Computation 4(1), 131–139, 1992. https://doi.org/10.1162/neco.1992.4.1.131

[16] Schlag, I., Irie, K., & Schmidhuber, J. *Linear Transformers Are Secretly Fast Weight Programmers*. ICML, 2021. https://arxiv.org/abs/2102.11174

[17] Behrouz, A., Zhong, P., & Mirrokni, V. *Titans: Learning to Memorize at Test Time*. arXiv:2501.00663, 2025. https://arxiv.org/abs/2501.00663

[18] Jordan, K., et al. *Muon: An Optimizer for Hidden Layers in Neural Networks*. 2024. https://kellerjordan.github.io/posts/muon/

[19] William, V., Li, Y., Zhao, D., & Yang, H. *Anchor: Augmented Cross-Layer Recurrent State for Long-Context Retrieval in Test-Time Training*. arXiv:2611.04327v1, November 3, 2026. https://arxiv.org/abs/2611.04327v1

[20] Brandon, W., Mishra, M., Nrusimha, A., Panda, R., & Ragan-Kelley, J. *Reducing Transformer Key-Value Cache Size with Cross-Layer Attention*. arXiv:2405.12981v1, May 21, 2024. https://arxiv.org/abs/2405.12981v1
