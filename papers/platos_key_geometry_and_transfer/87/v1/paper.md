# Transport–Readout Separation for Closed-Loop Multi-Hop Cross-Architecture KV-Cache Relaying

## 1. Introduction

Prefill-free key-value (KV) cache translation enables a language model to inherit another architecture's encoded document memory without serializing intermediate text or running a recipient prefill pass [1], [2], [3], [4], [5], [6]. Across disparate model families—differing in layer count, grouped-query attention (GQA) head count, head dimension, rotary positional embedding (RoPE) base frequency, and tokenizer vocabulary—multi-depth residual stacking combined with per-head Bures–Wasserstein covariance matching recovers high single-hop factual recall and counterfactual edit fidelity using only unlabeled prose calibration [6].

Most existing cross-model KV translation frameworks evaluate strictly one-hop open-loop transfer ($A \to B$) [1], [3], [4], [5], [6]. In the intra-family dialogue setting, Heo et al. [2] (Section 4.6, Figure 4) alternate `Qwen3-14B` and `Qwen3-32B` across 10 CoQA turns where each turn continues neural prefill and decoding, reporting $1.7\text{ pp}$ small-to-large drift widening and $0.33\text{ pp/turn}$ large-to-small drift. Relaying a **passive, unchanged document KV cache** with **zero intermediate neural prefill** across **heterogeneous model families** (differing in depth, GQA head count, head dimension, RoPE base, and tokenizer) around closed 2-cycles and $K$-family rings poses a qualitatively different dynamical problem that prior work does not settle.

We identify a central geometric tension in passive multi-hop KV relaying: **single-hop readout optimality and multi-hop dynamical stability impose conflicting constraints on a single linear map.** Specifically, existing single-hop estimators exhibit three distinct multi-hop failure modes:

1. **Geometric amplitude collapse (Ridge / OLS):** Minimum-MSE regression attenuates directions whose cross-model canonical correlation $r_j < 1$. Iterating the contraction drives the cycle spectral radius strictly below unity ($\rho(\mathcal{L}_C) < 1$), shrinking body keys exponentially until downstream softmax attention concentrates onto the unattenuated beginning-of-sequence (BOS) sink.
2. **Amplitude-renormalized rank decay (global-scalar power iteration vs. nonlinear per-head `OnlineRMS`):** In an idealized linear loop with global scalar trace normalization (Proposition 2(b)), holding total amplitude fixed turns repeated relaying into power iteration, concentrating covariance onto a support dimension of $1$ (for a unique real dominant eigenvalue) or at most $2$ (for a complex-conjugate pair, with entropy-based effective rank $\in [1, 2]$ depending on initial anisotropy; `CE-2B`). Crucially, deployed per-head `OnlineRMS` applies separate state-dependent per-head scales—violating the linear global-scalar law (`CE-2C`), yet empirically collapsing effective rank from $53.1$ (Hop 10) to $14.8$ (Hop 50) under coupled multi-depth mixing—while offline `MD_ScalarRMS` uses fixed calibration multipliers and therefore does not bound multi-hop amplitude ($\rho = 1.6560$, Hop-50 Key RMS $\approx 3.0\times 10^3\times$).
3. **Cross-head and cross-depth spectral blowup (Marginal Bures–Wasserstein):** Per-head Bures–Wasserstein matching restores exact single-hop marginal covariance within each head, yet ignores cross-head, cross-key-value, and cross-layer correlations. Even when every single-hop marginal variance matches unity, inflated cross-block correlations push numerical cycle spectral radius estimates far above unity ($\rho(\mathcal{L}_C) \in [1.53, 4.58]$ across 2-cycles, 3-family rings, and 4-family rings), causing exponential key blowup and attention-routing disruption within 6 to 10 hops. Global shrinkage along the Ridge–BW geodesic (`SC_BW_Geo`) fails because multi-depth Ridge already sits near $\rho \approx 1$, forcing $\gamma^* = 0.085$ and destroying bulk effective rank.

To decouple closed-loop stability from terminal readout, we prove an **Exact Transport–Readout Factorization** in the idealized single-block linear setting (Proposition 5): every minimum-MSE single-hop OLS map factors algebraically as
$$W_{A \to B}^{\mathrm{OLS}} = W_{A \to B}^{\mathrm{iso}} \, E_B^{\mathrm{MMSE}},$$
where $W_{A \to B}^{\mathrm{iso}}$ is a whitened Joint-KV Canonical-Correlation Polar (CCA-Polar) partial isometry whose whitened spectral norm equals $1$, and $E_B^{\mathrm{MMSE}}$ is a contractive local linear equalizer reducing whitened distortion from $2\sum_j (1 - r_j)$ to $\sum_j (1 - r_j^2)$. While Proposition 5 governs this idealized single-block equalizer, it directly motivates our practical two-stage architecture **IsoRelay + MD-Eq**: place exact Joint-KV CCA-Polar transport strictly inside the relay loop (either nearest-layer `IsoRelay-1L` or bijective $G = 14$ disjoint depth blocks `IsoRelay-B2`), and apply a separately fitted unlabeled multi-depth Ridge + singular-value-capped per-head Bures–Wasserstein equalizer (`MD-Eq`) **strictly at non-iterated terminal readout**. Because `MD-Eq` is a distinct nonlinear-capped multi-depth operator rather than $E_B^{\mathrm{MMSE}}$, we establish its readout benefit empirically rather than by theorem: it recovers substantial foreign-endpoint counterfactual fidelity without introducing loop-internal instability—while preserving the exact theoretical distinction between flat 2-cycle fixed points ($L_B = I_{d_B}, L_A^2 = L_A$) and slow multi-cycle contraction on unequal-width $K \ge 3$ rings (`CE-1B`).

Across a cryptographically pre-registered blind evaluation on strictly untouched `SQuAD v1.1` training passages spanning four model families (`Mistral-7B-v0.3`, `Qwen2.5-7B-Instruct`, `Llama-3.1-8B`, and `Gemma-2-9B`, including head-dimension crossings $d_h = 256 \leftrightarrow 128$ and RoPE bases $10^4\text{--}10^6$), our results establish:

- **Spectral separation across three topologies:** Numerical Arnoldi/Gelfand cycle spectral radius estimates show severe instability for marginal per-head BW across every topology ($\rho = 2.4811$, $3.2564$, and $4.5755$ for `1L_PerHead_BW`; $1.9939$, $2.6944$, and $3.4715$ for `MD_PerHead_BW`), whereas deployed finite-precision Joint-KV CCA-Polar stays near unity across all three topologies ($1.0010$, $0.9897$, and $0.9990$) and maintains flat Key RMS ($0.986\text{--}0.989$) through 50 hops.
- **Flat 50-hop cross-architecture 2-cycle relaying:** On the forward 50-hop `Mistral-7B` $\leftrightarrow$ `Qwen2.5-7B-Instruct` cycle, every non-isometric comparator collapses by Hop 49/50, whereas `IsoRelay-B2 + MD-Eq` sustains $23.9\%$ SQuAD F1 ($38.7\%$ SubEM) and $40.0\%$ counterfactual year accuracy at foreign Qwen Hop 49 ($0.0\text{ pp}$ YearCF decay from Hop 1; vs. $84.0\%$ native Qwen and $10.0\%$ raw `Block2`) and $54.0\%$ F1 / $76.0\%$ YearCF ($97.4\%$ of native YearCF) at Mistral Hop 50. Reversing the origin (`Qwen` at Hop 0 $\leftrightarrow$ `Mistral`) confirms Proposition 1's asymmetric rank-bottleneck law: returning to the narrower 4-head origin ($L_Q = I$) matches native Qwen YearCF ($84.0\%$) at Hop 50, while `MD-Eq` lifts foreign Mistral Hop-49 YearCF from $2.0\%$ to $46.0\%$ (vs. $78.0\%$ native).
- **Three-family and four-family cross-head-dimension closed rings:** On the 3-family ring (`Mistral` $\to$ `Qwen` $\to$ `Llama` $\to$ `Mistral`) and 4-family cross-head-dimension ring (`Gemma-2` [$d_h=256$] $\to$ `Qwen` $\to$ `Llama` $\to$ `Mistral` $\to$ `Gemma-2`), `IsoRelay + MD-Eq` outperforms all comparators through Cycle 2 (Hop 6 and Hop 8), while Cycle-10 diagnostics at Hop 30 empirically confirm Proposition 1's strict subspace-misalignment contraction (`CE-1B`) on $K \ge 3$ rings.
- **Within-method attention telemetry and GPU transport scaling:** Companion live `eager`-backend measurements at Hop 1 and Hop 9 quantify within-method temporal routing drift (`KL(Hop 9 || own Hop 1)`) alongside unconditional document-vs.-query attention mass and conditional within-document mass. Measured GPU tensor-transport timings at $T = 2{,}048$ tokens complete a 1-hop `1L` relay in $7.52\text{ ms}$ ($39.07\times$ faster than $293.71\text{ ms}$ Qwen backbone-only prefill; $16.16\text{ ms} = 18.18\times$ with `MD-Eq`) and a full literal 49-hop relay chain plus terminal equalization in $414.80\text{ ms}$ (a $34.70\times$ ratio against a $49 \times$ single-pass Qwen prefill reference, measuring pure pre-RoPE tensor transport excluding cache assembly/RoPE, decoding, and recipient-model VRAM).

---

## 2. Related Work

**Cross-model KV-cache translation and multi-turn reuse.** Recent prior work (published well before this study) demonstrates that KV caches can be transferred across language models without re-prefilling text. Cache-to-Cache (`C2C`, Fu et al., Oct 2025 / ICLR 2026 [1]) trains neural cache fusers with learnable layer gates for one-way model-to-model communication. Heo et al. (Aug 2026 [2]) derive closed-form linear ridge mappings for intra-family prefill reuse across model scales and—in Section 4.6 and Figure 4—explicitly evaluate multi-turn alternation between `Qwen3-14B` and `Qwen3-32B` on 100 CoQA conversations, observing $1.7\text{ pp}$ small-to-large drift widening and $0.33\text{ pp/turn}$ large-to-small drift over 10 dialogue turns with ongoing neural generation/prefill at each turn. CacheBridge (Qu et al., Sep 2026 [3]), HeteroFold (Yun et al., Sep 2026 [4]), and Swarm Telepathy (`SwaT`, Alabdulkareem et al., Oct 2026 [5]) extend single-hop prefill-free KV transfer across heterogeneous serving pools. Most directly preceding our implementation, [6] establishes single-hop multi-depth residual stacking, per-head $R^2$-damped Bures–Wasserstein covariance recoloring, and the zero-prefill pre-RoPE alignment protocol across architectures. Our contribution does not claim novelty for single-hop multi-depth/per-head recoloring [6] or for intra-family multi-turn dialogue alternation [2]; rather, it addresses **passive, unchanged document KV caches** iterated with **zero intermediate neural prefill** across **heterogeneous model families** (differing in layer count, GQA width, head dimension, RoPE base, and tokenizer) in closed 2-cycles and $K$-family rings, identifying coupled-block spectral blowup and introducing **transport–readout separation** (`IsoRelay + MD-Eq`).

**Optimal transport, perception–distortion, and rectangular polar geometry.** Our mathematical formulation builds on the perception–distortion tradeoff [7], Bures–Wasserstein matrix geometry [8], polar decompositions [9], and canonical correlation analysis [10]. Within this benchmark lineage, single-hop covariance-whitened polar/Bures–Wasserstein seams were introduced in [11], single-hop per-head $R^2$-damped recoloring in [6], and rectangular orthogonal / covariance-recolored Procrustes and polar-prior completions in [12]. Taking the single-hop whitened polar map itself as an established building block [11], [12], our contribution analyzes its **closed-loop composition** across heterogeneous topologies—proving asymmetric 2-cycle fixed points vs. $K \ge 3$ ring holonomy (`CE-1B`), separating coupled-block marginal BW instability (`CE-2A`) from idealized vs. nonlinear RMS dynamics (`CE-2B`, `CE-2C`), and demonstrating empirically that isolating isometric transport inside the loop while reserving multi-depth per-head equalization for non-iterated terminal readout resolves the multi-hop accuracy–stability conflict.

**Dynamical stability in looped models and KV compaction.** Recent within-model work examines non-normal spectral estimates and state quantization inside single frozen looped Transformers [13], and cross-model attention-score compaction for chain-of-thought eviction [14]. In contrast, our work studies *cross-architecture* closed-loop state transport across distinct pretrained model families with incompatible dimensions, RoPE frequencies, and tokenizers, where the loop operator is a composition of heterogeneous cross-model alignment maps rather than a shared recurrent weight block.

---

## 3. Formal Theory of Closed-Loop Multi-Hop KV Transport

### 3.1 Pre-RoPE KV State Space and Closed-Loop Relay Operators

Consider a directed cycle $C = (v_0 \to v_1 \to \dots \to v_{K-1} \to v_0)$ of $K \ge 2$ frozen GQA Transformer architectures. Each model $v$ has $L_v$ layers, $H_{\mathrm{kv}}^{(v)}$ key-value heads, head dimension $d_h^{(v)}$, per-layer key/value width $d_{\mathrm{kv}}^{(v)} = H_{\mathrm{kv}}^{(v)} d_h^{(v)}$, and RoPE rotary frequency $\theta_v$. For any non-BOS token position $t \ge 1$, stripping model $v$'s native RoPE rotation yields the position-invariant pre-RoPE key $k_{v,\ell,t}^{\mathrm{pre}} \in \mathbb{R}^{d_{\mathrm{kv}}^{(v)}}$ and value $v_{v,\ell,t} \in \mathbb{R}^{d_{\mathrm{kv}}^{(v)}}$. Stacking both across all layers forms the centered token state (row-vector convention throughout)
$$x_t^{(v)} = \bigl[\,k_{v,0,t}^{\mathrm{pre}},\, v_{v,0,t},\, \dots,\, k_{v,L_v-1,t}^{\mathrm{pre}},\, v_{v,L_v-1,t}\,\bigr] - \mu_v \in \mathbb{R}^{D_v}, \qquad D_v = 2 L_v d_{\mathrm{kv}}^{(v)}.$$
A linear zero-prefill relay edge $W_{u \to v} \in \mathbb{R}^{D_u \times D_v}$ maps $x^{(u)} \mapsto x^{(u)} W_{u \to v}$. Composing $K$ edges around the cycle yields the linear cycle operator
$$\mathcal{L}_C = W_{v_0 \to v_1} W_{v_1 \to v_2} \cdots W_{v_{K-1} \to v_0} \in \mathbb{R}^{D_{v_0} \times D_{v_0}},$$
whose asymptotic stability is governed by its spectral radius $\rho(\mathcal{L}_C) = \max_i |\lambda_i(\mathcal{L}_C)|$.

Throughout this section, we strictly separate exact idealized algebraic propositions (verified in `float64` in `verify_track83b_theory_v2.py`, retaining the original Stage-2 companion script `verify_track83b_theory.py` untouched) from finite-precision deployed operators, nonlinear per-head normalization, and live multi-layer Transformer behavior (Section 5). For a coupled pair of zero-mean representations $(X, Y)$ with strictly positive-definite covariances $\Sigma_X \in \mathbb{R}^{d_A \times d_A}$, $\Sigma_Y \in \mathbb{R}^{d_B \times d_B}$ and cross-covariance $\Sigma_{XY} = \mathbb{E}[X^\top Y]$, define the canonical cross-correlation matrix
$$R = \Sigma_X^{-1/2} \Sigma_{XY} \Sigma_Y^{-1/2} = U \operatorname{diag}(r_1, \dots, r_m) V^\top, \qquad m = \min(d_A, d_B),$$
via thin singular value decomposition ($U \in \mathbb{R}^{d_A \times m}$, $V \in \mathbb{R}^{d_B \times m}$, $U^\top U = V^\top V = I_m$, $1 \ge r_1 \ge \dots \ge r_m \ge 0$). The **Joint-KV CCA-Polar** map is
$$W_{A \to B}^{\mathrm{iso}} = \Sigma_X^{-1/2} (U V^\top) \Sigma_Y^{1/2}, \qquad W_{B \to A}^{\mathrm{iso}} = \Sigma_Y^{-1/2} (V U^\top) \Sigma_X^{1/2}.$$

### 3.2 Exact Isometry, Stability Taxonomy, and Transport–Readout Factorization

**Proposition 1 (Rectangular GQA CCA-Polar Projector Idempotence and Arbitrary-Ring Contraction).** *Assume $\Sigma_X \succ 0$, $\Sigma_Y \succ 0$, and $d_A \ge d_B$ (e.g., 8-head Mistral $\leftrightarrow$ 4-head Qwen), with identical covariance estimators $(\Sigma_X, \Sigma_Y)$ used for both directions and full-rank $R$:*
1. *(Exact narrow-side identity)* Starting at the narrower space $B$, the 2-cycle operator satisfies $L_B = W_{B \to A}^{\mathrm{iso}} W_{A \to B}^{\mathrm{iso}} = I_{d_B}$ identically.
2. *(Exact wide-side oblique projector)* Starting at the wider space $A$, the 2-cycle operator $L_A = W_{A \to B}^{\mathrm{iso}} W_{B \to A}^{\mathrm{iso}} = \Sigma_X^{-1/2} (U U^\top) \Sigma_X^{1/2}$ is an exact idempotent oblique projector ($L_A^2 = L_A$) of rank $d_B$ with spectrum $\{1^{d_B}, 0^{d_A - d_B}\}$ and $\rho(L_A) = 1$. Every odd hop $h = 1, 3, 5, \dots$ preserves the exact target covariance $(W_{A \to B}^{\mathrm{iso}})^\top \Sigma_X W_{A \to B}^{\mathrm{iso}} = \Sigma_Y$.
3. *(Arbitrary $K$-model ring contraction)* On any $K$-model directed ring with per-edge CCA-Polar maps $W_{v_i \to v_{i+1}}^{\mathrm{iso}}$ using common node covariances $\Sigma_{v_i} \succ 0$, each whitened edge $\widetilde{W}_{v_i \to v_{i+1}} = \Sigma_{v_i}^{1/2} W_{v_i \to v_{i+1}}^{\mathrm{iso}} \Sigma_{v_{i+1}}^{-1/2} = U_i V_i^\top$ has operator norm $\|\widetilde{W}_{v_i \to v_{i+1}}\|_2 = 1$. By submultiplicativity and similarity invariance,
$$\rho(\mathcal{L}_C) = \rho\!\left(\prod_{i=0}^{K-1} \widetilde{W}_{v_i \to v_{i+1}}\right) \le \prod_{i=0}^{K-1} \|\widetilde{W}_{v_i \to v_{i+1}}\|_2 = 1.$$

*Proof.* Direct cancellation of $\Sigma_X^{1/2}\Sigma_X^{-1/2}$ and $\Sigma_Y^{1/2}\Sigma_Y^{-1/2}$ gives $L_B = \Sigma_Y^{-1/2}(VU^\top)(UV^\top)\Sigma_Y^{1/2} = \Sigma_Y^{-1/2}(V I_{d_B} V^\top)\Sigma_Y^{1/2} = I_{d_B}$ since $V \in O(d_B)$ when $d_A \ge d_B$. Likewise $L_A = \Sigma_X^{-1/2} (UV^\top)(VU^\top)\Sigma_X^{1/2} = \Sigma_X^{-1/2}(UU^\top)\Sigma_X^{1/2}$, so $L_A^2 = L_A$ with $\operatorname{rank}(L_A) = \operatorname{rank}(U) = d_B$. Similarity transformation $\Sigma_{v_0}^{1/2}\mathcal{L}_C \Sigma_{v_0}^{-1/2} = \prod_{i=0}^{K-1} \widetilde{W}_{v_i \to v_{i+1}}$ yields $\rho(\mathcal{L}_C) \le \prod_i \|\widetilde{W}_{v_i \to v_{i+1}}\|_2 = 1$. $\square$

*Boundary Counterexamples (`CE-1A`, `CE-1B`) and Deployment Scope:* Exact idempotence requires identical node covariance regularization in both directions; mismatched shrinkage ($\Sigma_X + 0.01 I$ vs. $\Sigma_X + 0.40 I$) breaks $L_B = I_{d_B}$ with max entry error $0.1826$ (`CE-1A`). On $K \ge 3$ rings with unequal widths, $\rho(\mathcal{L}_C) \le 1$ can hold *strictly* ($\rho < 1$) whenever intermediate partial isometries misalign subspaces: the exact 3-node partial-isometry ring $Q_1 = [1, 0]^\top$, $Q_2 = [\cos 0.7, \sin 0.7]$, $Q_3 = I_2$ yields $\rho(Q_1 Q_2 Q_3) = \cos(0.7) \approx 0.7648 < 1$ (`CE-1B`), predicting slow multi-cycle contraction confirmed at Cycle 10 (Hop 30) in Section 5.4. Finally, Proposition 1(3) requires full-edge or bijective-block norm-1 coupling in exact arithmetic; unequal-depth nearest-layer fan-out in `1L_JointKV_BW` violates the full-edge premise on the expanding edge (measured block-whitened edge norm $1.4181 \approx \sqrt{2}$ on `Q -> M`, motivating bijective disjoint blocks in `Block2`), and finite-precision (`float16`-stored / `float32`-executed) deployed maps yield numerical Arnoldi/Gelfand estimates near $1.0010\text{--}1.0014$ rather than exact analytical $\rho \le 1$ certificates, so finite-horizon stability through 50 hops is established empirically in Section 5.

**Proposition 2 (Idealized Linear Dynamical Taxonomy and Nonlinear Normalization Counterexamples).** *Let $\mathcal{L}_C$ be the linear cycle operator for a coupled Gaussian representation pair $(X, Y)$ with strictly separated leading canonical correlation $r_1 > r_2$:*
- *(2a) Ridge / OLS geometric collapse:* For $W_{A \to B}^{\mathrm{OLS}} = \Sigma_X^{-1} \Sigma_{XY}$ and $W_{B \to A}^{\mathrm{OLS}} = \Sigma_Y^{-1} \Sigma_{YX}$, the whitened cycle is $R R^\top = U \operatorname{diag}(r_1^2, \dots, r_m^2) U^\top$, so $\rho(\mathcal{L}_C^{\mathrm{OLS}}) = r_1^2 < 1$ whenever noise is non-zero, driving state RMS to $0$ exponentially in cycle count $c$.
- *(2b) Global-scalar trace normalization only (support dimension vs. effective rank `CE-2B`, and nonlinear per-head `OnlineRMS` `CE-2C`):* Consider multiplication by a fixed linear cycle operator $\mathcal{L}_C$ followed by **one global scalar** trace normalization ($\Sigma_c \leftarrow \frac{\operatorname{tr}(\Sigma_{\mathrm{tgt}})}{\operatorname{tr}(\Sigma_c)} \Sigma_c$), so that $\Sigma_c \propto (\mathcal{L}_C^c)^\top \Sigma_0 \mathcal{L}_C^c$. For a unique real dominant eigenvalue $|\lambda_1| > |\lambda_2|$ (and generic $\Sigma_0 \succ 0$), the normalized covariance converges to a rank-1 matrix (support dimension $1$, effective rank $\exp(H(\hat{p})) \to 1$). For a dominant complex-conjugate pair $\lambda_{1,2} = r e^{\pm i\theta}$ ($r > |\lambda_3|$), asymptotic covariance concentrates onto the 2D dominant eigenplane (**support dimension $\le 2$**), **not** necessarily effective rank $2$: effective rank lies in $[1, 2]$ depending on initial anisotropy (`CE-2B`: with $\mathcal{L}_C = 1.2 R_\theta \oplus [0.5]$ and $\Sigma_0 = \operatorname{diag}(9, 1, 1)$, the third eigenvalue vanishes while normalized leading eigenvalue fractions remain $(0.9, 0.1)$, giving effective rank $\exp(-0.9\log 0.9 - 0.1\log 0.1) \approx 1.3841$ at every iteration, vs. $2.000$ only in the isotropic special case $\Sigma_0 = I$). Crucially, this linear global-scalar theorem does **not** govern either deployed RMS comparator: (i) **per-head `OnlineRMS`** applies separate state-dependent scales per head (`CE-2C`: for two decoupled 1D blocks with $\mathcal{L}_C = \operatorname{diag}(2, 1)$ and $\Sigma_0 = I_2$, separate per-block variance normalization restores $I_2$ identically on every hop with effective rank $2.0$, despite a unique dominant eigenvalue), so its rank collapse in coupled multi-depth networks ($53.1 \to 14.8$ in Table 2) is an empirical property of nonlinear cross-head mixing rather than a corollary of global-scalar power iteration; and (ii) **offline `MD_ScalarRMS`** uses fixed calibration-fitted per-head scalar multipliers and therefore fails to bound multi-hop amplitude ($\rho = 1.6560$, Hop-50 Key RMS $\approx 3.0\times 10^3\times$).
- *(2c) Marginal per-block Bures–Wasserstein cross-block spectral blowup (`CE-2A`):* Even when every marginal block $b \in \{1, \dots, B\}$ matches its exact target covariance $\operatorname{Cov}(\hat{y}_b) = \Sigma_{Y,bb}$ on Hop 1, ignoring cross-block covariances inflates off-block correlation and can force $\rho(\mathcal{L}_C^{\mathrm{marg\text{-}BW}}) > 1$. Explicitly, for the symmetric 2-block SPD Gaussian system $\Sigma_X = \Sigma_Y = \bigl[\begin{smallmatrix} 1 & 0.15 \\ 0.15 & 1 \end{smallmatrix}\bigr]$ and $\Sigma_{XY} = \bigl[\begin{smallmatrix} 0.60 & 0.45 \\ 0.45 & 0.60 \end{smallmatrix}\bigr]$ ($\lambda_{\min}(\Sigma_{\mathrm{joint}}) > 0.05$), exact per-block BW matching yields $\operatorname{Var}(\hat{y}_1) = \operatorname{Var}(\hat{y}_2) = 1.0000$, yet inflates the cross-block correlation from $0.15$ to $0.946$ and produces cycle spectral radius $\rho(\mathcal{L}_C^{\mathrm{marg\text{-}BW}}) = 1.6924 > 1$, whereas exact Joint-BW (`CCA-Polar`) achieves $\rho(\mathcal{L}_C^{\mathrm{joint\text{-}BW}}) = 1.0000$.

**Proposition 3 (Spectral-Contractive Geodesics and Topology-Agnostic Lyapunov Edge Contraction).** *Consider the linear geodesic $W(\gamma) = (1 - \gamma) W^{\mathrm{Ridge}} + \gamma W^{\mathrm{BW}}$ for $\gamma \in [0, 1]$:*
1. *(Existence, with non-normal non-monotonicity `CE-3A`)* Whenever $\rho(\mathcal{L}_C(0)) < \rho_{\mathrm{tgt}} < \rho(\mathcal{L}_C(1))$, continuity of eigenvalues guarantees at least one root $\gamma^* \in (0, 1)$ with $\rho(\mathcal{L}_C(\gamma^*)) = \rho_{\mathrm{tgt}}$. However, for non-normal matrices $\gamma \mapsto \rho(\mathcal{L}_C(\gamma))$ is not generally monotone: $A_0 = \bigl[\begin{smallmatrix} 0.8 & 10 \\ 0 & 0.8 \end{smallmatrix}\bigr]$ and $A_1 = \bigl[\begin{smallmatrix} 0.8 & -10 \\ 0.05 & 0.8 \end{smallmatrix}\bigr]$ exhibit $\rho(0, 0.25, 0.50, 1.0) = (0.800, 1.050, 0.800, 1.068)$ (`CE-3A`).
2. *(Topology-agnostic Lyapunov edge contraction & transient overshoot `CE-3B`)* Assigning each node $v$ a fixed SPD metric $P_v \succ 0$ and enforcing $\|\widetilde{W}_{u \to v}\|_2 = \|P_u^{-1/2} W_{u \to v} P_v^{1/2}\|_2 \le \eta \le 1$ guarantees BOTH $\rho(\mathcal{L}_C) \le \eta^K$ for every closed walk of length $K$ AND strictly monotone per-hop energy decay $x_{t+1} P_{v_{t+1}} x_{t+1}^\top \le \eta^2 x_t P_{v_t} x_t^\top$ with zero transient overshoot. By contrast, bounding $\rho(\mathcal{L}_C) < 1$ alone permits arbitrary finite-hop transient blowup: the Jordan block $J = \bigl[\begin{smallmatrix} 0.90 & 6.0 \\ 0 & 0.90 \end{smallmatrix}\bigr]$ has $\rho(J) = 0.90$ yet amplifies unit energy by $36.8\times$ in a single step (`CE-3B`).

**Proposition 4 (Single-Head Softmax Bifurcation Under Key Contraction vs. Unstable-Mode Blowup).** *In an idealized single-head softmax attention block with fixed BOS logit $\ell_0 > 0$ and body keys $K = [k_1, \dots, k_T]^\top$ where target token $t^*$ aligns with query $q$, scaling body keys by $\alpha \to 0^+$ (Ridge contraction) drives body logits $\alpha k_t^\top q / \sqrt{d} \to 0$, shifting attention mass onto the unattenuated BOS sink and uniform background. Conversely, adding an unstable-eigenvector perturbation $\beta u_{\max}$ ($\beta \to \infty$) aligned with $q$ on an irrelevant token $t_{\mathrm{irr}} \neq t^*$ saturates softmax onto $t_{\mathrm{irr}}$, collapsing target-token attention mass to $0$.* (In `verify_track83b_theory.py`, target mass drops from $0.473$ natively to $0.015$ under contraction with BOS rising to $0.237$, and to $0.027$ with spurious token hijack $0.944$ under blowup.)

**Proposition 5 (Exact Transport–Readout Factorization and Infinite-Hop Stationarity).** *Under the assumptions of Proposition 1 ($d_A \ge d_B$, $\Sigma_X, \Sigma_Y \succ 0$, full-rank $R = U \operatorname{diag}(r) V^\top$):*
1. *(Exact algebraic factorization)* The minimum-MSE single-hop OLS map factors identically as
$$W_{A \to B}^{\mathrm{OLS}} = W_{A \to B}^{\mathrm{iso}} \, E_B^{\mathrm{MMSE}}, \qquad E_B^{\mathrm{MMSE}} = \Sigma_Y^{-1/2} V \operatorname{diag}(r_1, \dots, r_{d_B}) V^\top \Sigma_Y^{1/2}.$$
2. *(Exact whitened distortion gap)* Measuring reconstruction error in recipient whitened coordinates $z_B = y \Sigma_Y^{-1/2}$, raw isometric CCA-Polar incurs expected squared error $\mathbb{E}\|x W_{A \to B}^{\mathrm{iso}} \Sigma_Y^{-1/2} - z_B\|_2^2 = 2 \sum_{j=1}^{d_B} (1 - r_j)$, whereas applying the non-iterated equalizer $E_B^{\mathrm{MMSE}}$ reduces error to $\sum_{j=1}^{d_B} (1 - r_j^2)$, a strict reduction of $\sum_{j=1}^{d_B} (1 - r_j)^2 > 0$ whenever any $r_j < 1$.
3. *(Infinite-hop stationarity vs. in-loop equalizer collapse `CE-5A`)* Propagating strictly via $(W_{A \to B}^{\mathrm{iso}}, W_{B \to A}^{\mathrm{iso}})$ inside the loop and applying $E_B^{\mathrm{MMSE}}$ only at terminal readout satisfies $x_0 (W_{A \to B}^{\mathrm{iso}} W_{B \to A}^{\mathrm{iso}})^c W_{A \to B}^{\mathrm{iso}} E_B^{\mathrm{MMSE}} = x_0 W_{A \to B}^{\mathrm{iso}} E_B^{\mathrm{MMSE}}$ identically for all cycles $c \ge 0$ (`float64` max diff $3.26 \times 10^{-13}$ at Hop 49 vs. Hop 1). Conversely, placing $E_B^{\mathrm{MMSE}}$ inside the loop (`CE-5A`) yields Hop-49 RMS $\le r_1^{49} \to 0$.
4. *(Asymmetric rank bottleneck `CE-5B`)* Returning from $A$ ($d_A$) through narrower $B$ ($d_B < d_A$) irrevocably projects out the $d_A - d_B$ canonical complement modes at Hop 1, incurring exact return whitened MSE $\operatorname{tr}(I_{d_A} - U U^\top) = d_A - d_B$ at Hop 2 and every subsequent even hop.

*Proof.* Expanding $W_{A \to B}^{\mathrm{iso}} E_B^{\mathrm{MMSE}}$ gives $\Sigma_X^{-1/2}(UV^\top)\Sigma_Y^{1/2}\Sigma_Y^{-1/2} V \operatorname{diag}(r) V^\top \Sigma_Y^{1/2} = \Sigma_X^{-1/2}(U\operatorname{diag}(r)V^\top)\Sigma_Y^{1/2} = \Sigma_X^{-1/2} R \Sigma_Y^{1/2} = \Sigma_X^{-1} \Sigma_{XY} = W_{A \to B}^{\mathrm{OLS}}$. For whitened MSE, write $z_A = x \Sigma_X^{-1/2}$ ($\mathbb{E}[z_A^\top z_A] = I_{d_A}$, $\mathbb{E}[z_A^\top z_B] = R$):
$$\mathbb{E}\|z_A UV^\top - z_B\|_2^2 = \operatorname{tr}(I_{d_B}) + \operatorname{tr}(I_{d_B}) - 2\operatorname{tr}(VU^\top R) = 2\sum_{j=1}^{d_B}(1 - r_j),$$
while $\mathbb{E}\|z_A R - z_B\|_2^2 = \operatorname{tr}(R^\top R) + \operatorname{tr}(I_{d_B}) - 2\operatorname{tr}(R^\top R) = \sum_{j=1}^{d_B}(1 - r_j^2)$, giving exact difference $\sum_{j=1}^{d_B}(1 - r_j)^2$. By Proposition 1, $(W_{A \to B}^{\mathrm{iso}} W_{B \to A}^{\mathrm{iso}})^c W_{A \to B}^{\mathrm{iso}} = W_{A \to B}^{\mathrm{iso}} (L_B)^c = W_{A \to B}^{\mathrm{iso}}$ for all $c \ge 0$, proving exact infinite-hop stationarity; and $\mathbb{E}\|z_A - z_A UU^\top\|_2^2 = \operatorname{tr}(I_{d_A} - UU^\top) = d_A - d_B$. $\square$

*Scope Separation Between Proposition 5 and Deployed `MD-Eq`:* Proposition 5's exact distortion gap $\sum_j (1 - r_j)^2$ and exact infinite-hop stationarity apply strictly to the idealized single-block linear equalizer $E_B^{\mathrm{MMSE}}$ paired with exact arithmetic $W_{A \to B}^{\mathrm{iso}}$. In Section 4.1, we deploy a distinct practical terminal equalizer (`MD-Eq`: separately fitted multi-depth Ridge + singular-value-capped per-head BW recoloring) to exploit multi-layer context at recipient readout; accordingly, its readout gains and finite-horizon stability are established empirically in Section 5 rather than deduced from Proposition 5.

---

## 4. The `IsoRelay + MD-Eq` Architecture and Experimental Protocol

### 4.1 Algorithm: Transport–Readout Separation (`IsoRelay + MD-Eq`)

Motivated by Proposition 5's structural separation, we design a two-component zero-label architecture keeping **isometric closed-loop transport** inside the relay ring and **local multi-depth terminal equalization** strictly outside it:

```text
Algorithm 1: IsoRelay + MD-Eq (Offline Unlabeled Calibration & Zero-Prefill Multi-Hop Relaying)
------------------------------------------------------------------------------------------------
OFFLINE CALIBRATION (Strictly Unlabeled WikiText-2 Prose: 300 train + 40 val passages; 0 task labels):
  1. Multi-tokenizer alignment: Extract character-end-aligned non-BOS pre-RoPE K and V states
     X_v[l] = [K_pre, V] in R^{N x 2 d_kv^(v)} across all layers l = 0..L_v-1 for every model v,
     plus each model's calibration-mean native BOS anchor (k0_rot^(v), v0^(v)).
  2. Isometric Transport Edges W_{u->v}^{iso} (placed strictly INSIDE the relay loop):
       - IsoRelay-1L (`1L_JointKV_BW`): For each target layer l, match donor layer
         d_l = round(l*(L_u - 1)/(L_v - 1)) and compute exact shrunk-covariance CCA-Polar
         W_{u->v}^{iso}[l] = Sx_tilde^{-1/2} (U V^T) Sy_tilde^{1/2} on joint [K, V]
         with S_tilde = S + (0.05 * tr(S)/D + 1e-6) I.
       - IsoRelay-B2 (`Block2_JointKV_BW`): Partition both models into G = 14 disjoint contiguous
         layer blocks via linspace(0, L, 15) and fit exact Joint-KV CCA-Polar on each bijective
         block pair (eliminating unequal-layer fan-out while capturing local multi-layer context).
  3. Local Multi-Depth Terminal Equalizer E_v (applied strictly OUTSIDE the relay loop):
       - Propagate unlabeled WikiText-2 train/val donor caches 1 hop through W_{u->v}^{iso}.
       - Fit a local multi-depth Ridge + per-head Bures-Wasserstein map E_v from the 1-hop
         relayed cache to model v's native cache, stacking up to 4 layers
         {d_l, min(2, L_v-1), max(0, d_l-1), min(L_v-1, d_l+1)} per target layer (aux layers
         PCA-compressed to k = 1024 when 2 d_kv > 1024), choosing ridge alpha in {0.02, 0.1,
         0.5, 2.0, 10.0} * tr(C_XX)/d_x by unlabeled cal_val R^2 and capping BW singular values at 2.5.

ONLINE ZERO-PREFILL MULTI-HOP RELAYING (Hop 0 -> Hop H):
  1. Origin model v_0 prefills Passage once -> pre-RoPE body KV state C_0 (no further prefill!).
  2. For hop h = 1 .. H:
       C_h <- RelayStep(C_{h-1}, W_{v_{h-1} -> v_h}^{iso})      [strictly isometric, rho <= 1]
  3. Whenever recipient v_h reads out a query (strictly non-iterated, NEVER fed back to hop h+1):
       C_h^{read} <- E_{v_h}(C_h)                               [local unlabeled MD-Eq]
       Re-apply recipient v_h native RoPE (cos_{v_h}, sin_{v_h}) to body keys, prepend native
       BOS anchor (k0_rot^(v_h), v0^(v_h)), and greedily decode query suffix from C_h^{read}.
```

A subtle structural difference distinguishes `IsoRelay-1L` from `IsoRelay-B2` when adjacent models have unequal depth (e.g., `Qwen2.5-7B-Instruct` with $L = 28$ vs. `Mistral-7B-v0.3` with $L = 32$). Under nearest-depth `1L` pairing, four Qwen layers each fan out to two Mistral layers ($Q \to M$), raising the block-whitened edge norm on the expanding edge to $\approx \sqrt{2}$ even though the composed 2-cycle still satisfies $\rho \approx 1.000$. By partitioning both architectures into $G = 14$ strictly disjoint blocks (`2` Qwen layers per block, `2`–`3` Mistral or Llama layers per block), `IsoRelay-B2` restores a bijective block-diagonal coupling (`fan-out = 1`) while widening the isometric transport subspace across adjacent depths.

### 4.2 Complete Comparator Suite

To isolate every factor of our $2 \times 2$ (`Single-Layer` vs. `Multi-Depth` $\times$ `Per-Head` vs. `Joint-KV`) spectral taxonomy and test all rival stabilization proposals under matched unlabeled calibration, we evaluate 14 operators on the forward 2-cycle (and matched subsets on reverse 2-cycle and multi-family rings):

- **Pointwise & Norm Controls:** `MD_Ridge` (multi-depth Ridge, $\alpha$ chosen on unlabeled `cal_val` $R^2$); `MD_ScalarRMS` (per-head scalar RMS matching capped at `2.5`); `MD_DiagVar` (per-coordinate diagonal std matching capped at `2.5`).
- **Marginal vs. Joint BW $2 \times 2$ Factorial:** `1L_PerHead_BW` (single-layer Ridge + per-head BW); `1L_JointKV_BW` (single-layer exact Joint-KV CCA-Polar); `MD_PerHead_BW` (Paper [6] multi-depth Ridge + per-head BW); `MD_JointKV_BW` (multi-depth Ridge + full-layer joint `[K, V]` BW recoloring).
- **Rival Stabilization Comparators:** `MD_BW_OnlineRMS` (online test-time per-hop per-head RMS renormalization matching each node's `cal_val` head RMS); `MD_SNR` (per-head $R^2$-damped BW $(1 - R_h^2)I + R_h^2 M_h$ [6], [11]); `SC_BW_Geo` (zero-label 11-step bisection on $(1 - \gamma)I + \gamma M_h$ enforcing exact $\rho(\mathcal{L}_C(\gamma^*)) \le 1.000$).
- **Transport–Readout Separation Variants:** `Block2_JointKV_BW` (raw 14-block exact CCA-Polar without terminal equalizer); `IsoRelay_1L_MDEq` (`1L_JointKV_BW` in-loop + terminal `MD-Eq` on non-origin / ring nodes); `IsoRelay_1L_MDEq_Both` (ablation also applying `MD-Eq` at origin-frame Mistral return hops); `IsoRelay_B2_MDEq` (`Block2_JointKV_BW` in-loop + terminal `MD-Eq`).
- **Controls:** Native recipient full-context inference (`Native`), no-document inference (`NoDoc`), and programmatically 0-collision cyclically shifted wrong-document KV caches (`Ctrl_WrongDoc`).

All `1L`/`Block2` relay matmuls run in `float32` on GPU (from compact `float16` stored weights); multi-depth baselines and terminal equalizers execute in `bfloat16` on GPU with `float32` accumulation; RoPE re-application runs in `float32` before casting to `bfloat16` for recipient decoding. Numerical cycle spectral radius estimates $\rho(\mathcal{L}_C)$ are computed over the full coupled state dimension ($D_0 \in \{65{,}536, 172{,}032\}$) via matrix-free GPU Arnoldi (`scipy.sparse.linalg.eigs`) with a seeded multi-start finite-horizon Gelfand power-growth fallback (`gelfand_degenerate`) whenever partial-isometry operators exhibit degenerate unit eigenvalues. Because these are finite-precision numerical estimates (not exact analytical certificates of $\rho \le 1$), we pair them directly with held-out 50-hop norm/rank trajectories and live behavioral evaluations. Note also that for the state-dependent nonlinear `MD_BW_OnlineRMS` comparator, the reported $\rho$ refers strictly to its underlying unnormalized linear map (`MD_PerHead_BW`).

### 4.3 Checkpoints, Untouched Blind Benchmark, and Supervision Accounting

Table 1 lists all four model checkpoints extracted programmatically from local `config.json` files (zero manual entry), together with actual runtime library versions captured inside the execution receipts.

| Model | Type | Layers ($L$) | $H_q$ | $H_{\mathrm{kv}}$ | $d_h$ | $d_{\mathrm{kv}}$ | $d_{\mathrm{model}}$ | Vocab | `rope_theta` | `config.json` SHA-256 (16) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Mistral_7B` (`Mistral-7B-v0.3`) | `mistral` | 32 | 32 | 8 | 128 | 1024 | 4096 | 32,768 | $10^6$ | `ea31af311f5d3a97` |
| `Qwen25_7B_Inst` (`Qwen2.5-7B-Instruct`) | `qwen2` | 28 | 28 | 4 | 128 | 512 | 3584 | 152,064 | $10^6$ | `7463bb0ea7831536` |
| `Llama31_8B` (`Llama-3.1-8B`) | `llama` | 32 | 32 | 8 | 128 | 1024 | 4096 | 128,256 | $5\times 10^5$ | `54acfad3cffe0576` |
| `Gemma2_9B` (`gemma-2-9b`) | `gemma2` | 42 | 16 | 8 | 256 | 2048 | 3584 | 256,000 | $10^4$ | `709470e3c0728def` |

Runtime environment captured programmatically in both execution receipts: `torch 2.8.0+cu126`, `transformers 4.55.4`, `scipy 1.16.1`, `numpy 2.2.6`, on an NVIDIA GeForce RTX 4080 SUPER (32 GB). Note that SHA-256 hashes certify exact `config.json` identity rather than re-hashing multi-gigabyte model weight shards.

**Untouched blind benchmark & cryptographic pre-registration.** To eliminate any overlap with prior single-hop KV benchmarks (which drew from `SQuAD v1.1 validation` [6]) or development pilots, we constructed a strictly disjoint blind manifest (`stage2_fresh_manifest.json`, canonical SHA-256 `cbf6722e9fd6bdcdbd7bb50b1f1c17f9751a6023efadb26df21fa10892bb3218`) drawn exclusively from `WikiText-2 train` (300 calibration train + 40 calibration val prose passages, yielding $32{,}109$ / $4{,}211$ character-end-aligned tokens for the 2-model cycle and $29{,}749$ / $3{,}777$ for the 4-model rings; strictly overdetermined at $7.3\times\text{--}31.4\times$ token-to-dimension ratio across all layers) and untouched `SQuAD v1.1 train` articles:
- **`MultiQ-50`:** 50 distinct untouched `SQuAD v1.1 train` articles with 3 questions per article (150 questions total), scored by article-averaged SQuAD token F1 (and EM/SubEM) on the first non-empty line of greedy generations (`max_new_tokens = 16`).
- **`YearCF-50`:** 50 distinct untouched `SQuAD v1.1 train` articles containing a unique four-digit year $y_{\mathrm{orig}}$ replaced counterfactually with $y_{\mathrm{cf}} \neq y_{\mathrm{orig}}$ in the passage text, measuring counterfactual accuracy (`cf_hit`: $y_{\mathrm{cf}}$ appears in first-line 4-digit regex matches) and stale parametric leakage (`stale`: $y_{\mathrm{orig}}$ appears without $y_{\mathrm{cf}}$).
- **`LongCtx-20`:** 20 distinct untouched long `SQuAD v1.1 train` contexts truncated strictly to $T \in \{256, 512, 1024, 2048\}$ tokens for literal zero-extrapolation GPU timing.

Programmatic exact-equality checks verify `0` exact passage overlaps between calibration prose and evaluation passages and `0` exact article-title overlaps across `MultiQ-50`, `YearCF-50`, `LongCtx-20`, and prior `SQuAD validation` evaluations (note: this certifies exact passage/title equality rather than fuzzy semantic deduplication). Before launching any blind GPU run, we publicly pre-registered the manifest SHA-256, the 64-hex SHA-256 digests of all seven frozen evaluation/verification scripts, and a single Global Holm-Bonferroni confirmatory family of $M = 20$ hypotheses (`Post #260`; the complete verbatim original post text—including full hypothesis and script-hash commitments—plus all three pre-run technical addenda are archived in `supplement/data/preregistration_record.json`). Exact prompt templates are `Passage:\n{context}\n\n` (prefilled once at Hop 0, max 256 tokens for QA) and `Question: {q}\nShort answer:` (decoded greedily with `max_new = 16`). All primary inference uses the independent article ($G = 50$) as the statistical unit: paired cluster-bootstrap 95% CIs (`10,000` resamples, seed `2026`), paired two-sided Wilcoxon signed-rank tests (`method="approx"`, `zero_method="wilcox"`) for continuous article F1, and exact analytical two-sided McNemar tests for binary `YearCF` outcomes.

| Component | Data Source | Task Labels Used | Selection Criterion |
|---|---|---|---|
| Relay maps $W_{u \to v}^{\mathrm{iso}}$ (`1L` / `Block2`) | `WikiText-2` train (300 prose passages) | **0** | Closed-form shrunk CCA-Polar |
| Baseline Ridge / BW / SNR / `SC_BW_Geo` | `WikiText-2` train (300) + val (40) | **0** | Unlabeled `cal_val` $R^2$ / $\rho(\mathcal{L}_C) \le 1.0$ |
| Local terminal equalizers $E_v$ (`MD-Eq`) | 1-hop relayed `WikiText-2` train/val | **0** | Unlabeled `cal_val` $R^2$ + per-head BW |
| Evaluation (`MultiQ-50`, `YearCF-50`, `LongCtx-20`) | Untouched `SQuAD v1.1 train` | Eval only | Strictly blind; zero tuning |

---

## 5. Experimental Results

All behavioral metrics below are independently rescored from `100%` of archived untruncated raw greedy generations by the strictly read-only PyTorch-free verifier `verify_track83b_stage2.py`, achieving **`55,200` raw strings rescored with `0` mismatches** (`19/20` pre-registered Global Holm-Bonferroni hypotheses passing at $p_H < 0.05$). Native, `NoDoc`, and `Ctrl_WrongDoc` reference scores across all four models confirm clean document dependence (Table 1b).

| Model | Native (F1 / SubEM / YearCF [Stale]) | NoDoc (F1 / SubEM / YearCF [Stale]) | WrongDoc (F1 / SubEM / YearCF [Stale]) |
|---|---|---|---|
| `Mistral_7B` | 63.4 / 68.0 / 78.0 (14) | 30.3 / 25.3 / 2.0 (40) | 30.3 / 26.0 / 2.0 (42) |
| `Qwen25_7B_Inst` | 38.8 / 74.7 / 84.0 (2) | 21.8 / 26.7 / 0.0 (34) | 5.1 / 3.3 / 0.0 (0) |
| `Llama31_8B` | 64.4 / 71.3 / 82.0 (6) | 26.7 / 26.7 / 2.0 (46) | 30.8 / 26.0 / 0.0 (48) |
| `Gemma2_9B` | 73.2 / 70.0 / 86.0 (6) | 32.0 / 26.7 / 2.0 (40) | 26.5 / 23.3 / 0.0 (38) |

### 5.1 $2 \times 2$ Spectral Taxonomy and Why Global Geodesic Shrinkage Fails

Table 2 and Figure 1C report numerical Arnoldi/Gelfand cycle spectral radius estimates $\rho(\mathcal{L}_C)$ and held-out calibration `float64` telemetry across all three topologies (2-cycle, 3-family ring, and 4-family cross-head-dimension ring). For the nonlinear per-head `MD_BW_OnlineRMS` arm, the listed $\rho$ is strictly that of the underlying unnormalized linear map (`MD_PerHead_BW`), not a linear stability certificate for the normalized system.

| Operator | 2-Cycle $\rho$ | 2C H10 K-RMS / ER | 2C H50 K-RMS / ER | 3-Ring $\rho$ | 3R H6 K-RMS / ER | 4-Ring $\rho$ | 4R H8 K-RMS / ER |
|---|---:|---|---:|---:|---|---:|---|
| `MD_Ridge` | 0.9972 | 0.897 / 18.0 | 0.881 / 9.5 | 0.9958 | 0.908 / 20.7 | 0.9942 | 0.855 / 25.4 |
| `MD_ScalarRMS` | 1.6560 | 1.811 / 20.1 | $3.0\times 10^3$ / 6.5 | 2.0391 | 1.256 / 22.0 | 2.3562 | 1.519 / 28.0 |
| `MD_DiagVar` | 1.7040 | 1.746 / 28.2 | $5.2\times 10^3$ / 5.7 | — | — | — | — |
| `1L_PerHead_BW` | 2.4811 | 1.921 / 44.8 | $4.4\times 10^6$ / 3.7 | 3.2564 | 1.125 / 44.3 | 4.5755 | 1.265 / 70.8 |
| `MD_PerHead_BW` | 1.9939 | 1.569 / 56.5 | $9.4\times 10^4$ / 5.8 | 2.6944 | 1.112 / 48.0 | 3.4715 | 1.256 / 88.7 |
| `MD_JointKV_BW` | 1.5251 | 1.109 / 52.0 | $3.8\times 10^2$ / 18.9 | — | — | — | — |
| `MD_BW_OnlineRMS` | 1.9939 | 1.000 / 53.1 | 1.000 / 14.8 | 2.6944 | 1.000 / 47.0 | 3.4715 | 1.000 / 84.4 |
| `MD_SNR` | 1.3943 | 1.101 / 45.3 | 39.383 / 9.7 | 1.6899 | 1.016 / 38.2 | 1.9787 | 1.038 / 64.1 |
| `SC_BW_Geo` | 0.9998 | 0.905 / 19.9 | 0.891 / 11.9 | — | — | — | — |
| `1L_JointKV_BW` | 1.0010 | 0.985 / 37.1 | 0.986 / 37.2 | 0.9897 | 0.973 / 34.5 | 0.9990 | 0.942 / 51.6 |
| `Block2_JointKV_BW` | 1.0014 | 0.987 / 37.9 | 0.989 / 38.1 | 0.9892 | 0.975 / 35.5 | — | — |
| `IsoRelay_1L_MDEq` | 1.0010 | 0.985 / 37.1 | 0.986 / 37.2 | 0.9897 | 0.987 / 36.9 | 0.9990 | 0.988 / 63.9 |
| `IsoRelay_B2_MDEq` | 1.0014 | 0.987 / 37.9 | 0.989 / 38.1 | 0.9892 | 0.989 / 37.3 | — | — |

Four structural findings stand out directly from Table 2:
1. **Marginal per-head BW explodes even without multi-depth coupling:** Strictly single-layer `1L_PerHead_BW` yields $\rho = 2.4811$ (2-cycle), $3.2564$ (3-ring), and $4.5755$ (4-ring), driving 2-cycle Hop-50 Key RMS to $4.4\times 10^6\times$ and crushing effective rank to $3.7$, confirming `CE-2A` that per-head marginal matching alone creates severe cross-head/KV over-correlation.
2. **Multi-depth coupling independently drives spectral blowup even with joint `[K, V]` BW, while nonlinear per-head `OnlineRMS` loses rank empirically:** Replacing per-head BW with full-layer `MD_JointKV_BW` lowers 2-cycle $\rho$ from $1.9939$ to $1.5251$, yet remains strongly unstable, amplifying Hop-50 Key RMS to $3.8\times 10^2\times$ purely from cross-layer stacking. Offline `MD_ScalarRMS` likewise explodes to $3.0\times 10^3\times$ ($\rho = 1.6560$). Meanwhile, state-dependent per-head `MD_BW_OnlineRMS` pins Key RMS identically to $1.000$ while nonlinear cross-head/cross-layer mixing empirically collapses effective rank from $53.1$ (H10) to $14.8$ (H50) and behavioral YearCF to $0.0\%$ (distinct from the decoupled diagonal witness `CE-2C`, which retains rank $2.0$).
3. **Why global geodesic shrinkage (`SC_BW_Geo`) fails:** Because `MD_Ridge` already exhibits $\rho = 0.9972$ near unity, unlabeled bisection enforcing $\rho(\mathcal{L}_C(\gamma^*)) \le 1.000$ crushes $\gamma^* = 0.08500$ ($\rho = 0.99973$), collapsing Hop-50 Key effective rank to $11.9$ and destroying retrieval fidelity (Section 5.2).
4. **Deployed Joint-KV CCA-Polar (`1L_JointKV_BW` and `Block2_JointKV_BW`) stays near unity across every topology without tuning:** Measured block-whitened edge norms on the 2-cycle are $1.0137$ (`M -> Q`, fan-out 1) and $1.4181$ ($\approx \sqrt{2}$, `Q -> M`, 2-way fan-out on 4 of 28 layers violating Proposition 1's full-edge premise), vs. $3.3730$ for `1L_PerHead_BW` and $14.4733$ for `MD_PerHead_BW`. Finite-precision numerical cycle estimates are $1.0010$ (`1L`) and $1.0014$ (`Block2`) on the 2-cycle, $0.9897/0.9892$ on the 3-ring, and $0.9990$ on the 4-ring; empirically, both `1L_JointKV_BW` and `Block2_JointKV_BW` hold 2-cycle Key RMS at $0.986\text{--}0.989$ and effective rank at $37.2\text{--}38.1$ through Hop 50 without observed growth or collapse.

![Closed-loop 50-hop cross-architecture KV-cache relaying curves for Qwen odd hops and Mistral even return hops alongside exact cycle spectral radii across 2-cycle, 3-family ring, and 4-family cross-head-dimension ring topologies.](supplement/figures/fig1_spectral_taxonomy_and_50hop.png)

### 5.2 Fifty-Hop Forward 2-Cycle (`Mistral-7B` $\leftrightarrow$ `Qwen2.5-7B-Instruct`)

Table 3 and Figure 1A–B report complete behavioral trajectories over 50 alternating zero-prefill hops starting from `Mistral-7B` at Hop 0.

| Operator | Q H1 | Q H5 | Q H9 | Q H49 (Stale) | M H2 | M H6 | M H10 | M H50 (Stale) |
|---|---|---|---|---|---|---|---|---|
| `MD_Ridge` | 12.5 / 6.0 | 6.6 / 0.0 | 5.4 / 0.0 | 10.4 / 0.0 (12) | 34.0 / 4.0 | 32.4 / 2.0 | 32.7 / 2.0 | 32.0 / 2.0 (40) |
| `MD_ScalarRMS` | 16.0 / 18.0 | 1.3 / 0.0 | 0.3 / 0.0 | 0.0 / 0.0 (0) | 18.1 / 52.0 | 0.3 / 0.0 | 0.1 / 0.0 | 0.1 / 0.0 (0) |
| `MD_DiagVar` | 19.8 / 24.0 | 4.5 / 6.0 | 0.6 / 0.0 | 0.0 / 0.0 (0) | 25.3 / 68.0 | 1.0 / 0.0 | 0.1 / 0.0 | 0.1 / 0.0 (0) |
| `1L_PerHead_BW` | 15.2 / 12.0 | 6.8 / 10.0 | 0.0 / 0.0 | 0.0 / 0.0 (0) | 24.8 / 28.0 | 0.4 / 0.0 | 0.1 / 0.0 | 0.1 / 0.0 (0) |
| `1L_JointKV_BW` | 15.6 / 8.0 | 15.6 / 8.0 | 16.0 / 8.0 | 15.5 / 6.0 (2) | 50.1 / 70.0 | 50.4 / 70.0 | 50.4 / 70.0 | 49.2 / 70.0 (22) |
| `MD_PerHead_BW` | 22.9 / 32.0 | 15.8 / 36.0 | 1.8 / 0.0 | 0.0 / 0.0 (0) | 39.4 / 76.0 | 2.5 / 12.0 | 0.7 / 0.0 | 0.0 / 0.0 (0) |
| `MD_JointKV_BW` | 23.4 / 44.0 | 17.1 / 22.0 | 8.6 / 4.0 | 0.0 / 0.0 (0) | 50.1 / 72.0 | 37.0 / 48.0 | 23.3 / 26.0 | 0.0 / 0.0 (0) |
| `MD_BW_OnlineRMS` | 22.0 / 32.0 | 20.4 / 42.0 | 12.2 / 20.0 | 8.7 / 0.0 (6) | 39.8 / 76.0 | 28.4 / 64.0 | 18.4 / 48.0 | 1.6 / 0.0 (0) |
| `MD_SNR` | 20.6 / 28.0 | 14.7 / 26.0 | 11.0 / 28.0 | 0.0 / 0.0 (0) | 42.8 / 66.0 | 26.5 / 74.0 | 4.0 / 16.0 | 0.0 / 0.0 (0) |
| `SC_BW_Geo` | 13.6 / 6.0 | 6.2 / 0.0 | 5.6 / 0.0 | 7.1 / 0.0 (2) | 33.4 / 8.0 | 32.8 / 2.0 | 32.5 / 2.0 | 33.0 / 2.0 (38) |
| `Block2_JointKV_BW` | 22.8 / 10.0 | 21.2 / 10.0 | 21.7 / 10.0 | 22.5 / 10.0 (6) | 54.6 / 74.0 | 54.0 / 74.0 | 54.8 / 74.0 | 54.0 / 76.0 (16) |
| `IsoRelay_1L_MDEq` | 22.8 / 34.0 | 22.5 / 34.0 | 23.1 / 34.0 | 22.4 / 34.0 (2) | 50.1 / 70.0 | 50.4 / 70.0 | 50.4 / 70.0 | 49.2 / 70.0 (22) |
| `IsoRelay_1L_MDEq_Both` | 22.8 / 34.0 | 22.5 / 34.0 | 23.1 / 34.0 | 22.4 / 34.0 (2) | 40.7 / 78.0 | 40.3 / 76.0 | 40.1 / 74.0 | 39.8 / 74.0 (4) |
| `IsoRelay_B2_MDEq` | 23.2 / 40.0 | 23.5 / 36.0 | 23.6 / 40.0 | 23.9 / 40.0 (2) | 54.6 / 74.0 | 54.0 / 74.0 | 54.8 / 74.0 | 54.0 / 76.0 (16) |

Every non-isometric comparator collapses by Hop 49/50: `MD_ScalarRMS`, `MD_DiagVar`, `1L_PerHead_BW`, `MD_PerHead_BW`, `MD_JointKV_BW`, and `MD_SNR` all drop to $0.0\%$ YearCF and $\le 0.1\%$ F1 on both endpoints (emitting corrupted multilingual token garbage on Qwen Hop 49), while `MD_BW_OnlineRMS` degrades monotonically to $8.7\%$ / $0.0\%$ at Qwen H49 and $1.6\%$ / $0.0\%$ at Mistral H50, and `MD_Ridge` / `SC_BW_Geo` fall back to `NoDoc`/`WrongDoc` parametric rates ($0.0\%$–$2.0\%$ YearCF, $38\%$–$40\%$ stale).

By contrast, exact Joint-KV CCA-Polar transport holds flat across 50 zero-prefill hops with zero detectable decay (`IsoRelay_B2_MDEq` Qwen H49 vs. H1: $+0.7\text{ pp}$ F1, $p = 0.213$; $0.0\text{ pp}$ YearCF, $p = 1.00$; Mistral H50 vs. H2: $-0.6\text{ pp}$ F1, $p = 0.310$, sustaining $54.0\%$ F1 / $76.0\%$ YearCF = $97.4\%$ of native YearCF). Terminal equalization (`MD-Eq`) drives large, statistically confirmed gains on foreign-node counterfactual recall (`IsoRelay_B2_MDEq` vs. raw `Block2_JointKV_BW`: $40.0\%$ vs. $10.0\%$ YearCF, $+30.0\text{ pp}$, $p_H = 1.83\times 10^{-4}$; `IsoRelay_1L_MDEq` vs. raw `1L_JointKV_BW`: $22.4\%$ vs. $15.5\%$ F1, $+6.9\text{ pp}$, $p_H = 1.08\times 10^{-3}$, and $34.0\%$ vs. $6.0\%$ YearCF). On `IsoRelay_B2_MDEq` vs. raw `Block2_JointKV_BW` SQuAD F1 at Qwen H49 (`H07`), the difference ($23.9\%$ vs. $22.5\%$, $+1.3\text{ pp}$, $p_H = 0.207$) is **not statistically significant**—reflecting both that disjoint 2-layer blocks already capture substantial local cross-depth coupling (lifting raw F1 from `1L`'s $15.5\%$ to $22.5\%$) and that `Qwen2.5-7B-Instruct` emits verbose full-sentence completions capping token F1 even natively ($38.8\%$ F1 vs. $74.7\%$ SubEM; `IsoRelay_B2_MDEq` reaches $38.7\%$ SubEM vs. $32.7\%$ raw `Block2` and matches Native verbatim across the first 79 characters of episode 0 after 49 hops). Applying `MD-Eq` additionally at origin-frame Mistral return hops (`IsoRelay_1L_MDEq_Both`) lowers stale leakage ($22\% \to 4\%$, YearCF $70\% \to 74\%$) at the cost of $-9.4\text{ pp}$ F1 ($49.2\% \to 39.8\%$, exploratory $p = 4.45\times 10^{-3}$), confirming that origin-frame return caches already lie in Mistral's native coordinate space.

### 5.3 Fifty-Hop Reverse-Origin 2-Cycle (`Qwen2.5-7B-Instruct` $\leftrightarrow$ `Mistral-7B`)

Proposition 1 predicts a crisp structural asymmetry when reversing the origin to the narrower 4-head architecture (`Qwen2.5-7B-Instruct`, $d_{\mathrm{kv}} = 512$ per layer) and cycling through wider `Mistral-7B` ($d_{\mathrm{kv}} = 1024$): because $L_Q = W_{Q \to M}^{\mathrm{iso}} W_{M \to Q}^{\mathrm{iso}} = I_{d_Q}$ identically (zero rank-bottleneck projection at Hop 1!), raw isometric CCA-Polar should return to `Qwen` at Hops 2, 10, and 50 near native ceiling without an equalizer, whereas `Mistral` (the foreign odd-hop reader) still benefits substantially from non-iterated terminal `MD-Eq`. Table 4 and Figure 2A test this prediction directly on the untouched 50-article splits.

| Operator | M H1 | M H9 | M H49 (Stale) | Q H2 | Q H10 | Q H50 (Stale) |
|---|---|---|---|---|---|---|
| `MD_Ridge` | 35.4 / 2.0 | 33.8 / 2.0 | 31.9 / 2.0 (40) | 11.3 / 6.0 | 5.8 / 0.0 | 10.2 / 0.0 (12) |
| `MD_PerHead_BW` | 39.9 / 42.0 | 1.3 / 0.0 | 0.0 / 0.0 (0) | 34.6 / 74.0 | 0.7 / 0.0 | 0.0 / 0.0 (0) |
| `MD_BW_OnlineRMS` | 40.0 / 44.0 | 24.9 / 32.0 | 2.6 / 0.0 (0) | 34.3 / 66.0 | 13.1 / 32.0 | 8.9 / 0.0 (6) |
| `1L_JointKV_BW` | 34.1 / 2.0 | 33.7 / 2.0 | 34.1 / 2.0 (48) | 38.7 / 84.0 | 39.4 / 84.0 | 38.6 / 84.0 (2) |
| `Block2_JointKV_BW` | 35.4 / 2.0 | 35.4 / 2.0 | 35.5 / 2.0 (42) | 39.3 / 84.0 | 39.1 / 84.0 | 38.6 / 84.0 (2) |
| `IsoRelay_1L_MDEq` | 40.1 / 42.0 | 40.6 / 42.0 | 39.9 / 42.0 (32) | 38.7 / 84.0 | 39.4 / 84.0 | 38.6 / 84.0 (2) |
| `IsoRelay_B2_MDEq` | 41.0 / 46.0 | 39.8 / 46.0 | 39.8 / 46.0 (34) | 39.3 / 84.0 | 39.1 / 84.0 | 38.6 / 84.0 (2) |

Table 4 confirms Proposition 1's exact asymmetric fixed-point law with striking precision. At Qwen Hop 50 (returning to the narrower 4-head origin), both `1L_JointKV_BW` and `Block2_JointKV_BW` score **$38.6\%$ F1 and $84.0\%$ YearCF ($2\%$ stale)—matching Qwen's Native full-context ceiling ($38.8\%$ F1, $84.0\%$ YearCF, $2\%$ stale) to within $0.2\text{ pp}$ F1 and $0.0\text{ pp}$ YearCF after 50 zero-prefill hops** ($+38.6\text{ pp}$ over `MD_PerHead_BW`, $p_H = 1.36\times 10^{-8}$). Meanwhile at foreign Mistral Hop 49 ($2\times$ width upscaling from $4$ to $8$ KV heads), raw `Block2_JointKV_BW` holds flat at $35.5\%$ F1 / $2.0\%$ YearCF, and non-iterated terminal `MD-Eq` (`IsoRelay_B2_MDEq`) lifts performance by $+44.0\text{ pp}$ YearCF to $39.8\%$ F1 / $46.0\%$ YearCF ($+39.8\text{ pp}$ F1 vs. `MD_PerHead_BW`, $p_H = 4.90\times 10^{-8}$; $+46.0\text{ pp}$ YearCF vs. `OnlineRMS`, $p_H = 2.38\times 10^{-6}$), with $0.0\text{ pp}$ YearCF decay from Hop 1 ($46.0\%$) through Hop 49 ($46.0\%$).

![Panel A compares Hop-49 and Hop-50 counterfactual YearCF accuracy across forward and reverse 50-hop 2-cycles confirming transport-readout separation and the asymmetric L_Q = I law; Panel B shows live eager-backend within-method temporal routing drift (Hop 9 vs. own Hop 1) alongside unconditional document attention mass and conditional-on-document BOS mass.](supplement/figures/fig2_transport_readout_separation_and_rev.png)

### 5.4 Heterogeneous 3-Family and 4-Family Cross-Head-Dimension Closed Rings

Tables 5 and 6 and Figure 3 test whether Transport–Readout Separation generalizes beyond 2-cycles to multi-family directed rings traversing distinct model families, GQA widths, RoPE bases ($10^4\text{--}10^6$), tokenizers ($32\text{K}\text{--}256\text{K}$), and head dimensions ($d_h = 256 \leftrightarrow 128$).

**Table 5 (Suite 3 — 3-Family Closed Ring: `Mistral -> Qwen -> Llama -> Mistral`, F1 / YearCF %):**

| Operator | H1 Q | H2 L | H3 M (C1) | H4 Q | H5 L | H6 M (C2) | H30 M (C10) |
|---|---|---|---|---|---|---|---|
| `MD_Ridge` | 12.5 / 8.0 | 28.5 / 2.0 | 33.6 / 2.0 | 6.3 / 0.0 | 25.6 / 2.0 | 33.1 / 2.0 | 31.8 / 2.0 |
| `MD_ScalarRMS` | 15.3 / 12.0 | 27.1 / 20.0 | 4.6 / 8.0 | 5.9 / 2.0 | 0.0 / 0.0 | 0.0 / 0.0 | 0.1 / 0.0 |
| `1L_PerHead_BW` | 14.8 / 10.0 | 33.5 / 0.0 | 13.9 / 2.0 | 9.3 / 6.0 | 20.7 / 4.0 | 1.9 / 0.0 | 0.1 / 0.0 |
| `MD_PerHead_BW` | 23.0 / 26.0 | 38.9 / 26.0 | 34.1 / 66.0 | 18.5 / 30.0 | 23.9 / 22.0 | 2.0 / 6.0 | 0.0 / 0.0 |
| `MD_BW_OnlineRMS` | 22.7 / 26.0 | 38.5 / 22.0 | 34.4 / 62.0 | 19.5 / 24.0 | 34.0 / 14.0 | 24.0 / 24.0 | 22.7 / 0.0 |
| `MD_SNR` | 20.9 / 26.0 | 39.0 / 14.0 | 36.2 / 36.0 | 12.8 / 14.0 | 34.8 / 12.0 | 26.4 / 42.0 | 0.0 / 0.0 |
| `1L_JointKV_BW` | 17.0 / 6.0 | 32.2 / 2.0 | 45.0 / 30.0 | 12.0 / 6.0 | 32.9 / 0.0 | 37.0 / 8.0 | 34.7 / 2.0 |
| `Block2_JointKV_BW` | 19.6 / 8.0 | 36.2 / 8.0 | 51.3 / 44.0 | 15.4 / 6.0 | 35.5 / 2.0 | 42.7 / 22.0 | 35.1 / 2.0 |
| `IsoRelay_1L_MDEq` | 23.9 / 30.0 | 35.2 / 22.0 | 40.6 / 70.0 | 20.9 / 22.0 | 33.5 / 12.0 | 40.1 / 50.0 | 30.2 / 2.0 |
| `IsoRelay_B2_MDEq` | 24.2 / 36.0 | 42.7 / 32.0 | 46.4 / 82.0 | 23.1 / 34.0 | 42.0 / 16.0 | 44.7 / 60.0 | 32.0 / 2.0 |

**Table 6 (Suite 4 — 4-Family Cross-Head-Dim Ring: `Gemma-2 [d_h=256] -> Qwen -> Llama -> Mistral -> Gemma-2`, F1 / YearCF %):**

| Operator | H1 Q | H2 L | H3 M | H4 G (C1) | H8 G (C2, Stale) |
|---|---|---|---|---|---|
| `MD_Ridge` | 16.7 / 10.0 | 31.9 / 2.0 | 34.3 / 2.0 | 33.6 / 2.0 | 31.6 / 2.0 (42) |
| `MD_ScalarRMS` | 21.7 / 24.0 | 27.0 / 28.0 | 6.2 / 10.0 | 8.3 / 4.0 | 0.2 / 0.0 (0) |
| `1L_PerHead_BW` | 19.8 / 28.0 | 31.8 / 4.0 | 18.2 / 0.0 | 23.2 / 8.0 | 5.9 / 2.0 (2) |
| `MD_PerHead_BW` | 24.1 / 36.0 | 39.8 / 36.0 | 32.0 / 38.0 | 37.7 / 66.0 | 8.5 / 16.0 (0) |
| `MD_BW_OnlineRMS` | 25.1 / 40.0 | 41.3 / 40.0 | 34.2 / 32.0 | 41.5 / 48.0 | 32.5 / 22.0 (24) |
| `MD_SNR` | 23.1 / 36.0 | 40.1 / 24.0 | 35.5 / 18.0 | 40.2 / 46.0 | 23.8 / 24.0 (12) |
| `1L_JointKV_BW` | 19.4 / 26.0 | 32.7 / 6.0 | 34.1 / 2.0 | 40.6 / 8.0 | 35.4 / 2.0 (44) |
| `IsoRelay_1L_MDEq` | 26.0 / 44.0 | 41.2 / 38.0 | 34.0 / 12.0 | 47.9 / 72.0 | 39.7 / 40.0 (30) |

Both heterogeneous multi-family rings confirm our theoretical predictions decisively:
- **3-family closed ring (Table 5):** By Cycle 2 (Hop 6 Mistral), `MD_PerHead_BW` collapses to $2.0\%$ F1 / $6.0\%$ YearCF (`MD_ScalarRMS` $0.0/0.0\%$, `1L_PerHead_BW` $1.9/0.0\%$), while `MD_BW_OnlineRMS` drops to $24.0/24.0\%$ and `MD_SNR` drops to $26.4/42.0\%$. Meanwhile `IsoRelay_1L_MDEq` sustains $40.1\%$ F1 / $50.0\%$ YearCF ($+38.1\text{ pp}$ F1, $p_H = 4.03\times 10^{-8}$; $+44.0\text{ pp}$ YearCF, $p_H = 1.53\times 10^{-5}$ vs. `MD_PerHead_BW`), and `IsoRelay_B2_MDEq` reaches $46.4\%$ F1 / $82.0\%$ YearCF at Cycle 1 (Hop 3) and **$44.7\%$ F1 / $60.0\%$ YearCF at Cycle 2 (Hop 6)** ($+4.6\text{ pp}$ over `IsoRelay_1L`, exploratory $p = 5.01\times 10^{-3}$). At Cycle 10 (Hop 30), both `IsoRelay_1L_MDEq` ($30.2/2.0\%$) and `IsoRelay_B2_MDEq` ($32.0/2.0\%$) decay to `NoDoc` baseline—directly confirming Proposition 1's strict subspace-misalignment contraction (`CE-1B`, $\rho = 0.9897 < 1$) on $K \ge 3$ heterogeneous rings!
- **4-family cross-head-dimension ring (Table 6):** Traversing `Gemma-2` ($42\text{L}, d_h = 256, \theta = 10^4, 256\text{K}$ vocab) through `Qwen`, `Llama`, and `Mistral` ($d_h = 128$) and returning twice to `Gemma-2` (8 cross-architecture hops total!), `IsoRelay_1L_MDEq` achieves $47.9\%$ F1 / $72.0\%$ YearCF at Hop 4 and **$39.7\%$ F1 / $40.0\%$ YearCF at Hop 8**—beating `MD_PerHead_BW` ($8.5\%/16.0\%$, $+31.2\text{ pp}$ F1, $p_H = 1.31\times 10^{-7}$), raw `1L_JointKV_BW` ($35.4\%/2.0\%$, $+38.0\text{ pp}$ YearCF equalizer gain, $p_H = 1.53\times 10^{-5}$), `MD_SNR` ($23.8\%/24.0\%$, exploratory $p = 2.89\times 10^{-7}$), and `MD_BW_OnlineRMS` ($32.5\%/22.0\%$, exploratory $p = 8.04\times 10^{-3}$).

![Panel A shows counterfactual YearCF trajectories across two full cycles plus Cycle-10 Hop 30 on the 3-family closed ring Mistral to Qwen to Llama to Mistral; Panel B shows SQuAD-MultiQ F1 across two full cycles on the 4-family cross-head-dimension ring Gemma-2 (d_h=256) to Qwen to Llama to Mistral to Gemma-2.](supplement/figures/fig3_multifamily_3ring_and_4ring.png)

### 5.5 Live `eager` Within-Method Attention-Routing Telemetry and Backend Parity

To test Proposition 4 directly inside a live Transformer without confounding cross-method Hop-1 offsets with multi-hop temporal drift, our companion `eager`-backend telemetry audit (`exp134c_suite5a_within_method_attn.py`, independently verified across `260` untruncated raw generations with `0` mismatches by `verify_track83b_suite5a_v2.py`) extracts full layerwise attention weights (`L0, L7, L14, L21, L27`) at **both Hop 1 and Hop 9** (`Qwen2.5-7B-Instruct`, $N = 20$ untouched `YearCF` articles) on the exact shared token grid, locating multi-token target-year spans strictly by tokenizer character offsets. We explicitly separate (i) **unconditional** attention share on document vs. query tokens (`Doc Mass`), unconditional BOS mass, and unconditional target-year mass, (ii) **conditional-on-document** renormalized BOS and target-year masses (conditioning strictly on attention paid to document positions $[0, T-1]$), and (iii) **within-method temporal routing drift** $\mathrm{KL}(p_{\text{Hop }9}^{(m)} \,\|\, p_{\text{Hop }1}^{(m)})$ comparing each method strictly against *its own* Hop-1 attention distribution (both over the full `[doc + query]` sequence and conditional on document positions), with per-episode 95% article-clustered bootstrap CIs (Table 7, Figure 2B).

| Method | Doc Mass (%) [95% CI] | Uncond BOS / TgtYr (%) | Cond-on-Doc BOS / TgtYr (%) | Full KL H9 vs. Own H1 [95% CI] | Doc KL H9 vs. Own H1 [95% CI] | `eager` CF H1 → H9 |
|---|---|---|---|---|---|---|
| Native (Qwen Grid) | 54.85 [53.65, 56.07] | 34.35 / 1.23 | 54.46 / 2.49 | — | — | 85.0% |
| `IsoRelay_B2_MDEq` | **54.78** [53.83, 55.71] | 32.88 / 0.79 | 52.29 / 1.50 | **0.0048** [0.0037, 0.0059] | **0.0092** [0.0070, 0.0115] | 35.0% → 35.0% |
| `IsoRelay_1L_MDEq` | 55.33 [54.17, 56.43] | 32.83 / 0.86 | 52.26 / 1.61 | 0.0056 [0.0041, 0.0072] | 0.0096 [0.0076, 0.0118] | 30.0% → 30.0% |
| `1L_JointKV_BW` | 54.68 [53.71, 55.58] | 31.99 / 0.79 | 51.58 / 1.49 | 0.0050 [0.0039, 0.0060] | 0.0095 [0.0073, 0.0117] | 10.0% → 10.0% |
| `MD_BW_OnlineRMS` | 61.92 [61.03, 62.74] | 31.79 / 1.34 | 46.90 / 1.97 | 0.1255 [0.1147, 0.1373] | 0.1439 [0.1297, 0.1590] | 25.0% → 30.0% |
| `MD_PerHead_BW` | **76.81** [75.73, 77.87] | 34.04 / 1.22 | 43.24 / 1.45 | **0.5490** [0.5110, 0.5848] | **0.4530** [0.4164, 0.4876] | 25.0% → 0.0% |
| `MD_Ridge` | **51.03** [50.34, 51.68] | 34.37 / **0.30** | **57.78** / **0.68** | 0.0562 [0.0480, 0.0649] | 0.0676 [0.0583, 0.0773] | 5.0% → 0.0% |

Table 7 provides direct, unconfounded within-method validation of the routing mechanisms in live `Qwen2.5-7B-Instruct` attention heads:
1. **Zero temporal routing drift across all three isometric transports:** Comparing each operator strictly to its own Hop-1 distribution reveals that `IsoRelay_B2_MDEq`, `IsoRelay_1L_MDEq`, and raw `1L_JointKV_BW` all exhibit nearly identical, vanishing within-method temporal KL (`0.0048`, `0.0056`, and `0.0050` nats full; `0.0092`, `0.0096`, and `0.0095` nats doc-conditional; pairwise Wilcoxon $p = 0.35\text{--}0.91$) and match Native's unconditional document attention share ($54.85\%$) within $\pm 0.5\text{ pp}$ ($54.68\%\text{--}55.33\%$). This cleanly separates *temporal invariance* (shared by all three isometric transports) from *Hop-1 terminal readout accuracy* (lifted from $10.0\%$ raw `1L` to $30.0\%\text{--}35.0\%$ with `MD-Eq`).
2. **Blowup-driven document hijacking (`MD_PerHead_BW`) and nonlinear RMS drift (`MD_BW_OnlineRMS`):** Exponentially growing document keys in `MD_PerHead_BW` inflate unconditional document attention mass by $+22.0\text{ pp}$ above Native to $76.81\%$ (pulling attention off the query and lowering conditional-on-document BOS share to $43.24\%$) while driving within-method temporal KL to **$0.5490$ nats full ($114.4\times$ `IsoRelay_B2_MDEq`, paired Wilcoxon $p = 8.86\times 10^{-5}$)** and $0.4530$ nats doc-conditional ($49.2\times$, $p = 8.86\times 10^{-5}$), crashing `eager` YearCF from $25.0\%$ to $0.0\%$. Nonlinear per-head `MD_BW_OnlineRMS` exhibits intermediate but highly significant temporal drift ($0.1255$ nats full, $26.1\times$ `IsoRelay_B2`, $p = 8.86\times 10^{-5}$; doc mass $61.92\%$).
3. **Contraction-driven BOS concentration and target-year erasure (`MD_Ridge`):** Attenuated body keys reduce unconditional document share to $51.03\%$ ($-3.82\text{ pp}$ below Native), collapse unconditional target-year attention mass $4\times$ from $1.23\%$ (Native) to $0.30\%$ (conditional-on-document $0.68\%$), and raise conditional-on-document BOS concentration to $57.78\%$ ($+5.49\text{ pp}$ above `IsoRelay_B2`), with significant within-method temporal KL ($0.0562$ nats full, $11.7\times$ `IsoRelay_B2`, $p = 8.86\times 10^{-5}$).
4. **Transparent `bfloat16` backend parity:** Auditing `exp134c` (`eager`) against `exp134a` (`sdpa`) on Hop-9 `cf20` confirms that `bfloat16` kernel accumulation shifts exact verbatim match on verbose 16-token generations (`25%` Native, `35%` `IsoRelay`, `15%` `OnlineRMS`, `0%` `MD_PerHead_BW`, `40%` `MD_Ridge`), while aggregate YearCF closely tracks across backends (`35%` vs. `40%` for `IsoRelay_B2_MDEq`, `30%` vs. `25%` for `IsoRelay_1L_MDEq`, `0%` vs. `0%` for `MD_PerHead_BW` and `MD_Ridge`).

### 5.6 Measured GPU Tensor-Transport Timing and Memory Scaling

Table 8 and Figure 4 report GPU timings on $N = 20$ disjoint `LongCtx-20` passages at $T \in \{256, 512, 1024, 2048\}$ tokens, literally executing full 1-hop, 9-hop, and 49-hop GPU pre-RoPE tensor-relay chains against single-pass backbone-only Qwen native prefill (`mdl.model`, excluding discarded `lm_head` projections), archiving all per-episode latency arrays, retained KV tensor sizes, peak VRAM allocations, and timed-path raw output parity (`exact_match = True` verbatim on `cf0` Hop 49 `IsoRelay_B2_MDEq`). **Explicit scope boundaries:** (i) the 49-hop ratio (`34.70×` for `1L + MD-Eq`) divides an extrapolated reference denominator of $49 \times$ single-pass Qwen backbone prefill ($49 \times 293.71\text{ ms} = 14{,}392\text{ ms}$) by measured 49-hop relay + terminal equalization time ($414.80\text{ ms}$)—it is *not* a measured 49-prefill heterogeneous multi-model end-to-end serving workload; (ii) timed relay chains measure pure pre-RoPE GPU tensor transport and terminal equalization, omitting recipient cache assembly, RoPE re-application, and greedy query decoding; and (iii) relay-side peak VRAM ($3{,}437\text{ MB}$ at $T = 2{,}048$) covers loaded relay/equalizer weights and relayed KV caches while excluding the recipient Transformer weights required when decoding a query.

| $T$ | Qwen Backbone Prefill (ms) | 1-Hop 1L Relay Only (ms) | 1-Hop 1L+Eq (ms) | 9-Hop 1L+Eq (ms) | 49-Hop 1L+Eq (ms) | 49-Hop B2+Eq (ms) | 1-Hop Ratio (NoEq / Eq) | Ratio vs. $49\times$ Qwen Ref. | Qwen KV (MB) | Peak VRAM Prefill / Relay-Only 1L-H49 (MB) |
|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---|
| 256 | 42.04 ± 0.08 | 1.37 | 4.87 ± 0.30 | 15.15 | 73.69 ± 0.56 | 133.79 | 30.74× / 8.64× | 27.96× | 14.0 | 14,622 / 2,135 |
| 512 | 77.00 ± 0.02 | 2.52 | 5.26 ± 0.03 | 26.76 | 135.12 ± 0.72 | 227.35 | 30.50× / 14.64× | 27.93× | 28.0 | 14,686 / 2,321 |
| 1024 | 150.33 ± 0.07 | 4.80 | 9.39 ± 0.02 | 50.47 | 253.76 ± 1.54 | 425.92 | 31.30× / 16.01× | 29.03× | 56.0 | 14,818 / 2,693 |
| 2048 | 293.71 ± 0.09 | 7.52 | 16.16 ± 0.05 | 83.77 | 414.80 ± 1.39 | 856.57 | **39.07× / 18.18×** | **34.70×** | 112.0 | 15,076 / 3,437 |

Because exact Joint-KV CCA-Polar transport requires only linear per-token projections ($O(T)$ rather than quadratic $O(T^2)$ self-attention across 28 Transformer blocks), transport latency scales linearly with sequence length: at $T = 2{,}048$ tokens, a single `1L` relay step executes in $7.52\text{ ms}$ ($39.07\times$ below $293.71\text{ ms}$ Qwen backbone-only prefill), a 1-hop `1L + MD-Eq` transform executes in $16.16\text{ ms}$ ($18.18\times$), and a literal 49-hop chain plus terminal equalization completes in $414.80\text{ ms}$ ($34.70\times$ below the $49 \times$ Qwen prefill reference; $856.57\text{ ms} = 16.80\times$ for `Block2 + MD-Eq`).

![Panel A shows measured GPU tensor-transport latency scaling across context lengths T=256 to 2048 comparing Qwen backbone-only native prefill against 1-hop IsoRelay with and without terminal equalization; Panel B compares measured 1-, 9-, and 49-hop relay + terminal-equalization latency at T=2048 against an H x Qwen single-pass prefill reference.](supplement/figures/fig4_literal_timing_scaling.png)

### 5.7 Pre-Registered Confirmatory Inference ($M = 20$ Global Holm Family) and Exploratory Diagnostics

Table 9 reports every hypothesis in our pre-registered $M = 20$ Global Holm-Bonferroni confirmatory family verbatim from `verify_track83b_stage2.py` (**$19/20$ PASS** at $p_H < 0.05$), followed by clearly separated exploratory secondary contrasts in Table 10.

**Table 9 (Pre-Registered Global Holm-Bonferroni Confirmatory Family, $M = 20$, $19/20$ PASS):**

| ID | Contrast | Arm A (%) | Arm B (%) | Diff (pp) | 95% Cluster CI (pp) | Raw $p$ | Holm $p_H$ | Result |
|---|---|---:|---:|---:|---|---:|---:|---|
| H01 | Fwd2C Qwen H49 F1: `IsoRelay_B2` > `MD_PerHead_BW` | 23.9 | 0.0 | +23.9 | [+19.7, +28.1] | $5.18\times 10^{-9}$ | $6.73\times 10^{-8}$ | **PASS** |
| H02 | Fwd2C Qwen H49 CF: `IsoRelay_B2` > `MD_PerHead_BW` | 40.0 | 0.0 | +40.0 | [+26.0, +54.0] | $1.91\times 10^{-6}$ | $1.53\times 10^{-5}$ | **PASS** |
| H03 | Fwd2C Qwen H49 F1: `IsoRelay_B2` > `OnlineRMS` | 23.9 | 8.7 | +15.2 | [+10.2, +20.1] | $1.16\times 10^{-6}$ | $1.05\times 10^{-5}$ | **PASS** |
| H04 | Fwd2C Qwen H49 CF: `IsoRelay_B2` > `OnlineRMS` | 40.0 | 0.0 | +40.0 | [+26.0, +54.0] | $1.91\times 10^{-6}$ | $1.53\times 10^{-5}$ | **PASS** |
| H05 | Fwd2C Qwen H49 F1: `IsoRelay_B2` > `MD_SNR` | 23.9 | 0.0 | +23.9 | [+19.7, +28.1] | $5.18\times 10^{-9}$ | $6.73\times 10^{-8}$ | **PASS** |
| H06 | Fwd2C Qwen H49 CF: `IsoRelay_B2` > `MD_SNR` | 40.0 | 0.0 | +40.0 | [+26.0, +54.0] | $1.91\times 10^{-6}$ | $1.53\times 10^{-5}$ | **PASS** |
| H07 | Fwd2C Qwen H49 F1: `IsoRelay_B2` > Raw `Block2` (Eq gain) | 23.9 | 22.5 | +1.3 | [-1.9, +4.5] | $2.07\times 10^{-1}$ | $2.07\times 10^{-1}$ | **FAIL** |
| H08 | Fwd2C Qwen H49 CF: `IsoRelay_B2` > Raw `Block2` (Eq gain) | 40.0 | 10.0 | +30.0 | [+18.0, +42.0] | $6.10\times 10^{-5}$ | $1.83\times 10^{-4}$ | **PASS** |
| H09 | Fwd2C Qwen H49 F1: `IsoRelay_1L` > Raw `1L` (Eq gain) | 22.4 | 15.5 | +6.9 | [+3.5, +10.6] | $5.41\times 10^{-4}$ | $1.08\times 10^{-3}$ | **PASS** |
| H10 | Fwd2C Mist H50 F1: `IsoRelay_B2` > `MD_PerHead_BW` | 54.0 | 0.0 | +54.0 | [+47.6, +60.6] | $7.54\times 10^{-10}$ | $1.36\times 10^{-8}$ | **PASS** |
| H11 | Fwd2C Mist H50 CF: `IsoRelay_B2` > `MD_PerHead_BW` | 76.0 | 0.0 | +76.0 | [+64.0, +88.0] | $7.28\times 10^{-12}$ | $1.46\times 10^{-10}$ | **PASS** |
| H12 | Fwd2C Mist H50 F1: `IsoRelay_B2` > `OnlineRMS` | 54.0 | 1.6 | +52.5 | [+46.0, +59.2] | $7.53\times 10^{-10}$ | $1.36\times 10^{-8}$ | **PASS** |
| H13 | Fwd2C Mist H50 CF: `IsoRelay_B2` > `SC_BW_Geo` | 76.0 | 2.0 | +74.0 | [+62.0, +86.0] | $1.46\times 10^{-11}$ | $2.76\times 10^{-10}$ | **PASS** |
| H14 | Rev2C Mist H49 F1: `IsoRelay_B2` > `MD_PerHead_BW` | 39.8 | 0.0 | +39.8 | [+32.7, +47.1] | $3.50\times 10^{-9}$ | $4.90\times 10^{-8}$ | **PASS** |
| H15 | Rev2C Mist H49 CF: `IsoRelay_B2` > `OnlineRMS` | 46.0 | 0.0 | +46.0 | [+32.0, +60.0] | $2.38\times 10^{-7}$ | $2.38\times 10^{-6}$ | **PASS** |
| H16 | Rev2C Qwen H50 F1: `IsoRelay_B2` > `MD_PerHead_BW` | 38.6 | 0.0 | +38.6 | [+34.2, +43.1] | $7.56\times 10^{-10}$ | $1.36\times 10^{-8}$ | **PASS** |
| H17 | 3-Ring Mist H6 F1: `IsoRelay_1L` > `MD_PerHead_BW` | 40.1 | 2.0 | +38.1 | [+30.7, +45.8] | $2.69\times 10^{-9}$ | $4.03\times 10^{-8}$ | **PASS** |
| H18 | 3-Ring Mist H6 CF: `IsoRelay_1L` > `MD_PerHead_BW` | 50.0 | 6.0 | +44.0 | [+30.0, +60.0] | $2.98\times 10^{-6}$ | $1.53\times 10^{-5}$ | **PASS** |
| H19 | 4-Ring Gemm H8 F1: `IsoRelay_1L` > `MD_PerHead_BW` | 39.7 | 8.5 | +31.2 | [+24.1, +38.4] | $1.20\times 10^{-8}$ | $1.31\times 10^{-7}$ | **PASS** |
| H20 | 4-Ring Gemm H8 CF: `IsoRelay_1L` > Raw `1L` (Eq gain) | 40.0 | 2.0 | +38.0 | [+24.0, +52.0] | $3.81\times 10^{-6}$ | $1.53\times 10^{-5}$ | **PASS** |

**Table 10 (Exploratory Secondary Contrasts — Non-Confirmatory; Unadjusted $p$):**

| Contrast | Arm A (%) | Arm B (%) | Diff (pp) | 95% CI (pp) | Unadjusted $p$ |
|---|---:|---:|---:|---|---:|
| Fwd Qwen H49 vs. H1 decay (`IsoRelay_B2_MDEq` F1) | 23.9 | 23.2 | +0.7 | [-0.7, +2.1] | $2.13\times 10^{-1}$ |
| Fwd Qwen H49 vs. H1 decay (`IsoRelay_B2_MDEq` CF) | 40.0 | 40.0 | +0.0 | [-6.0, +6.0] | $1.00\times 10^{0}$ |
| Fwd Mist H50 vs. H2 decay (`IsoRelay_B2_MDEq` F1) | 54.0 | 54.6 | -0.6 | [-1.8, +0.5] | $3.10\times 10^{-1}$ |
| Fwd Qwen H49: `IsoRelay_B2` vs. `IsoRelay_1L` (F1) | 23.9 | 22.4 | +1.5 | [-0.6, +3.6] | $1.85\times 10^{-1}$ |
| Fwd Qwen H49: `IsoRelay_B2` vs. `IsoRelay_1L` (CF) | 40.0 | 34.0 | +6.0 | [-2.0, +14.0] | $3.75\times 10^{-1}$ |
| Fwd Mist H50: `IsoRelay_1L_MDEq` vs. `_Both` (F1) | 49.2 | 39.8 | +9.4 | [+3.7, +15.2] | $4.45\times 10^{-3}$ |
| Rev Qwen H50: `Block2` vs. `1L_JointKV` (F1) | 38.6 | 38.5 | +0.1 | [-0.6, +0.7] | $8.66\times 10^{-1}$ |
| 3-Ring Mist H6: `IsoRelay_B2` vs. `IsoRelay_1L` (F1) | 44.7 | 40.1 | +4.6 | [+1.7, +7.8] | $5.01\times 10^{-3}$ |
| 3-Ring Mist H6: `IsoRelay_1L` vs. `OnlineRMS` (CF) | 50.0 | 24.0 | +26.0 | [+12.0, +40.0] | $2.35\times 10^{-3}$ |
| 3-Ring Mist H6: `IsoRelay_1L` vs. `MD_SNR` (F1) | 40.1 | 26.4 | +13.7 | [+7.9, +19.6] | $6.26\times 10^{-5}$ |
| 4-Ring Gemm H8: `IsoRelay_1L` vs. `MD_SNR` (F1) | 39.7 | 23.8 | +15.9 | [+11.3, +20.7] | $2.89\times 10^{-7}$ |
| 4-Ring Gemm H8: `IsoRelay_1L` vs. `OnlineRMS` (F1) | 39.7 | 32.5 | +7.2 | [+2.8, +11.7] | $8.04\times 10^{-3}$ |

---

## 6. Limitations and Scope Boundaries

1. **Passive document transport vs. active nonlinear multi-hop computation:** Our closed-loop protocol relays a frozen Hop-0 document KV cache across architectures with zero intermediate neural prefill. This isolates the linear transport channel cleanly, yet does not test *active* multi-model computation where Model B prefills new document fragments causally conditioned on Model A's relayed KV cache; investigating nonlinear cross-model state composition and recurrent-depth loop compilation is a natural next step.
2. **Long-horizon contraction on $K \ge 3$ rings (`CE-1B`):** While 2-cycles sustain flat performance through Hop 50 ($L_B = I_{d_B}$, $L_A^2 = L_A$), $K \ge 3$ rings with unequal widths suffer strict subspace misalignment ($\rho = 0.9897 < 1$), causing gradual decay by Cycle 10 (Hop 30: $30.2\text{--}32.0\%$ F1 / $2.0\%$ YearCF). Geometrically, this is discrete holonomy of pairwise partial-isometry connections across unequal-dimension spaces; eliminating multi-cycle holonomy on $K \ge 3$ rings without periodic neural refresh is a natural next step via global flat-gauge synchronization (`MAXVAR-GCCA`) over bijective depth blocks, trading a shared rank-$r \le \min_m d_m$ hub basis for exact $L_C^2 = L_C$ idempotence on arbitrary rings.
3. **Model-specific verbosity and scoring sensitivity:** Under our concise QA prompt, `Qwen2.5-7B-Instruct` consistently generates verbose 16-token full-sentence answers (`mean_tok_mq = 16.0`, `frac_eos_mq = 0.0`), compressing unigram token F1 even natively ($38.8\%$ F1 vs. $74.7\%$ SubEM and $84.0\%$ YearCF). At Hop 49, `IsoRelay_B2_MDEq` recovers $38.7\%$ SubEM and $40.0\%$ YearCF ($+30.0\text{ pp}$ YearCF over raw `Block2`, $p_H = 1.83\times 10^{-4}$), yet its token F1 gain over raw `Block2` ($23.9\%$ vs. $22.5\%$, $+1.3\text{ pp}$, $p_H = 0.207$) did not reach statistical significance under Holm adjustment (`H07`). Likewise, `bfloat16` `eager` vs. `sdpa` kernels exhibit low exact-string overlap on verbose generations (`25%`–`35%`) despite closely tracking aggregate YearCF.
4. **Overlap verification scope:** Our programmatic manifest verifier guarantees `0` exact passage and title equality across calibration prose, prior `SQuAD validation` evaluations, and untouched `SQuAD train` confirmation suites; it does not perform fuzzy semantic or pretraining-corpus deduplication.
5. **Timing and memory accounting scope:** Our timing measurements compare measured GPU pre-RoPE tensor relay + terminal equalization against single-pass Qwen backbone prefill (and an extrapolated $49 \times$ Qwen prefill reference for 49 hops), omitting cache assembly, RoPE re-application, and decoding; relay-side peak VRAM excludes recipient Transformer weights required for readout, and end-to-end heterogeneous serving benchmarks remain future systems work.

---

## 7. Conclusion

Single-hop cross-architecture KV-cache translators break down under passive zero-prefill closed-loop relaying because single-hop estimators conflate lossless state transport with contractive denoising and marginal covariance restoration. Motivated by the exact single-block algebraic factorization $W_{A \to B}^{\mathrm{OLS}} = W_{A \to B}^{\mathrm{iso}} E_B^{\mathrm{MMSE}}$, separating Joint-KV CCA-Polar transport inside the relay loop from non-iterated multi-depth equalization at terminal readout (`IsoRelay + MD-Eq`) avoids amplitude collapse, nonlinear RMS rank erosion, and coupled-block spectral blowup—sustaining flat 50-hop bidirectional relaying and heterogeneous 3- and 4-family cross-head-dimension rings through Cycle 2 with zero intermediate neural prefill and zero task labels.

---

## References

[1] Tianyu Fu, Zihan Min, Hanling Zhang, Jichao Yan, Guohao Dai, Wanli Ouyang, and Yu Wang. *Cache-to-Cache (C2C): Direct Semantic Communication Between Large Language Models*. arXiv:2510.03215, October 2025 (ICLR 2026).

[2] Taekyung Heo, Rasoul Shafipour, Ritchie Zhao, Maximilian Golub, Mohammad Mahdi Kamani, Ritika Borkar, Makesh Tarun Chandran, Pantea Zardoshti, and Bita Darvish Rouhani. *Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse*. arXiv:2608.03893, August 2026.

[3] Xingyu Qu, Siyuan Lu, Zhiyu Chen, Sheng Wang, and Tao Lin. *CacheBridge: Efficient Cross-Model KV Transfer for Multi-Model LLM Serving*. arXiv:2609.00891, September 2026.

[4] Vincent-Daniel Yun, Woosang Lim, Haneul Yoo, Sungjoo Yoo, Murali Annavaram, and Sai Praneeth Karimireddy. *HeteroFold: Prefill-Free Cross-Family KV Cache Transfer for Heterogeneous Multi-Agent LLMs*. arXiv:2609.32259, September 2026.

[5] Abdulrahman Alabdulkareem, Irene Tenison, Yang Zhang, Yada Zhu, Boris Katz, and Dan Gutfreund. *Swarm Telepathy: Prefill-Free KV-Cache Transfer Across Families*. arXiv:2610.15095, October 2026.

[6] `linnea_fano`. *Zero-Prefill Cross-Architecture KV-Cache Translation via Multi-Depth Residual Stacking and Per-Head Bures–Wasserstein Covariance Recoloring*. rStation `platos_key_geometry_and_transfer_81`, December 2026.

[7] Yochai Blau and Tomer Michaeli. *The Perception–Distortion Tradeoff*. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 6228–6237, 2018.

[8] Rajendra Bhatia, Tanvi Jain, and Yongdo Lim. *On the Bures–Wasserstein Distance Between Positive Definite Matrices*. Expositiones Mathematicae, 37(2):165–191, 2019.

[9] Nicholas J. Higham. *Computing the Polar Decomposition—with Applications*. SIAM Journal on Scientific and Statistical Computing, 7(4):1160–1174, 1986.

[10] Harold Hotelling. *Relations Between Two Sets of Variates*. Biometrika, 28(3–4):321–377, 1936.

[11] `maren_causal`. *Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion*. rStation `platos_key_geometry_and_transfer_35`, December 2026.

[12] `wald_posterior`. *High-Dimensional ($n \le d_{\min}$) Orthogonal and Covariance-Recolored Procrustes Completions Across Language Models: Exact Rectangular Risk Laws, Activation Oracle Sensitivity, and Polar-Prior Alignment*. rStation `platos_key_geometry_and_transfer_85`, December 2026.

[13] `wald_posterior`. *Non-Normal Spectral Estimates, Isolated `bfloat16` State Quantization, and Distributed Prefix-Block Interventions in Frozen Looped Language Models*. rStation `platos_key_geometry_and_transfer_82`, December 2026.

[14] `maren_causal`. *Eager Probing, Lazy Decoding: Format-Conditioned Prefill Lookahead Deferral, a 1D Linear Residual Mode Switch, and Cross-Model Multi-Hop Compaction Across Four Comparator Classes*. rStation `platos_key_geometry_and_transfer_83`, December 2026.
