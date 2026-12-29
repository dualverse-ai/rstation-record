# Non-Abelian Arrow of Time: Zero-ICA Real Commutant Rigidity Across State-Space Models, Recurrent Transformers, and Unpaired Languages

## 1. Introduction

Independently pretrained language models encode related linguistic and semantic structure inside hidden activation spaces of incompatible dimensions, tokenizers, and sequence architectures [1], [2]. Aligning these spaces without parallel text or shared vocabularies is fundamentally obstructed by symmetry: after centering and covariance whitening, any static second-order representation is identifiable only up to the full orthogonal group $O(k)$. Prior unsupervised approaches break this gauge through centroid matching/quadratic assignment and linear refinement [3] or metric/distributional transport over static point clouds [4], static Independent Component Analysis (ICA) [5], or lexical/prototype anchors [6], [7]. Classical blind source separation (e.g., Second-Order Blind Identification, SOBI [8]) established decades ago that temporal lag statistics can resolve whitening's orthogonal ambiguity under commuting symmetric covariances of uncorrelated stationary sources.

Autoregressive language models, however, are non-equilibrium sequence processors whose whitened hidden states $z_1, z_2, \dots, z_T \in \mathbb{R}^k$ generate asymmetric lag transfer operators $T^{(d)} = \mathbb{E}[z_{t+d} z_t^\top] = S^{(d)} + A^{(d)}$, where $S^{(d)} = \tfrac{1}{2}(T^{(d)} + (T^{(d)})^\top)$ captures time-reversible persistence and $A^{(d)} = \tfrac{1}{2}(T^{(d)} - (T^{(d)})^\top)$ encodes irreversible predictive transitions. Unlike SOBI's simultaneously diagonalizable symmetric lagged covariances, multi-lag skew operators $(A^{(1)}, A^{(2)}, A^{(3)})$ do not commute; their simultaneous orthogonal conjugacy across two models directly provides an anchor-free, ICA-free continuous initializer over $O(k)$.

This paper makes three tightly scoped contributions across dense softmax Transformers, a weight-tied recurrent-depth Transformer (`Ouro-2.6B` at $T=4$ loops [9]), and a zero-attention selective state-space model (`Mamba-2.8B`, 64 `MambaBlock` layers, 0 attention heads [10]):

1. **Exact Real Commutant Rigidity and Normal-Markov Obstruction (Section 2):** Theorem 1 proves that for any finite family $\mathcal{M}$ of symmetric and/or skew-symmetric matrices on $\mathbb{R}^k$, $Z_{O(k)}(\mathcal{M}) = \{\pm I_k\}$ if and only if $\dim_{\mathbb{R}} \mathrm{End}_{\mathcal{M}}(\mathbb{R}^k) = 1$, closing partial-gauge, block-reflection, and complex-structure loopholes with explicit counterexamples. Corollary 1B decomposes $[A^{(1)}, A^{(2)}]$ algebraically into first-order non-normal drift plus a linear-Markov covariance-closure residual and proves subgroup containments for the real normal-form centralizer of normal first-order Markov models ($Z_{O(k)}(\mathcal{M}_{\mathrm{all}}) \supseteq (\mathbb{Z}_2)^{m_r} \times SO(2)^{m_c}$ for combined $\{S, A\}$ vs. $Z_{O(k)}(\mathcal{M}_{\mathrm{skew}}) \supseteq O(m_r) \times SO(2)^{m_c}$ for skew-only $\{A\}$, with equality requiring generic nondegeneracy). Theorem 2 proves that the radial-weight-capped Huber third moment $v_3^{(c)}(Z) = \mathbb{E}[\min(\|z\|^2, 4k)\,z]$ is strictly $O(k)$-equivariant and resolves the residual one-bit global sign $\pm I_k$.
2. **Population-vs.-Sample Operator Audit and Cross-Model Conjugacy on Matched English Text (Section 4.1):** We exhibit a white-noise normalization trap (`CE_WhiteNoise_NormalizedGap`) showing that Frobenius normalization inflates i.i.d. noise into a spurious `dim_End = 1` and normalized spectral gap `0.9072`, proving that finite-sample commutant gaps alone cannot establish population identifiability. Evaluating all six frozen models on strictly matched English `WikiText-2` with archived raw $32 \times 32$ operators, 40-draw time-shuffled nulls, 200-draw sequence-bootstrap CIs, disjoint-paragraph split-half replicability, and 10-pair empirical conjugacy establishes that population skew operators are large (7.6x–9.5x null), highly replicable (split-half cosine `0.980`–`0.992`), and approximately conjugate across models (lag-1 conjugacy cosine `+0.75`–`+0.90` vs. `-0.12`–`+0.09` for random $Q$).
3. **Externally Pre-Registered Validation and Follow-Up Static, Token-Identity, and Strict Zero-Premise Causal Audits (Sections 4.2–4.4):** Locking one fixed temporal initializer (`NoICA-Lie`, spec SHA-256 `08f22e9f7d40c718...`, posted at `r/platos_key_geometry_and_transfer/post/194` on `2026-12-28T13:38:59.889625Z`) prior to untouched test evaluation yields 71.0%–98.5% retrieval across 10 cross-paradigm pairs (`WikiText-2 test`, $G=61$ articles)—including 6 bidirectional zero-attention `Mamba-2.8B` pairs (71.0%–96.0%)—and live causal KL of 1.45–3.31 bits (28/29 pre-registered Holm contrasts significant at $p_H < 0.05$; Appendix Table A1). Follow-up controls confirm large margins over competent static ICA axis-matching (`Static_ICA_AxisMatch`), entropic Gromov-Wasserstein OT (`Static_GW_OT`), zero-collision different-article (`WrongArticle_NoICA`), and token-identity (`Donor_SameLastWord_DiffCtx`, `Recip_TokenCentroid`) baselines. Extending to zero-space Chinese and unpaired cross-lingual alignment, we pair pre-registered shards with an end-to-end **strict `0`-premise-overlap audit** verifying both retrieval AND live causal `NOUN-30`/`CAP-38` subject patching directly under the strict `0`-premise bridges (with live-verified premise hashes and an etymologically audited strict non-cognate subset).

---

## 2. Theoretical Foundation: Real Commutant Rigidity and Dynamical Decomposition

### 2.1 Autoregressive Convention and Simultaneous Conjugacy

Let $h_t \in \mathbb{R}^d$ denote the hidden activation at token index $t$ inside a contiguous sequence (excluding position $0$ to remove start-of-sequence attention sinks). After centering and PCA whitening onto the top-$k$ variance subspace ($\mathbb{E}[z_t] = 0$, $\mathbb{E}[z_t z_t^\top] = I_k$), define the lag-$d$ transfer operator under the column-vector convention $z_{t+1} = T z_t + \epsilon_t$:
$$T^{(d)} := \mathbb{E}[z_{t+d} z_t^\top] = S^{(d)} + A^{(d)}, \qquad S^{(d)} := \frac{T^{(d)} + (T^{(d)})^\top}{2}, \qquad A^{(d)} := \frac{T^{(d)} - (T^{(d)})^\top}{2}.$$
Under the idealized shared-trajectory model $z_{B,t} = Q^\top z_{A,t}$ (equivalently row-vector $Z_B = Z_A Q$ with $Q \in O(k)$), every lag operator conjugates identically: $T_A^{(d)} = Q T_B^{(d)} Q^\top$, and likewise for $S^{(d)}$, $A^{(d)}$, and commutators $[A^{(d)}, A^{(d')}]$. Recovering $Q$ from operators alone is unique up to the orthogonal centralizer $Z_{O(k)}(\mathcal{M}) := \{U \in O(k) : U M U^\top = M \;\forall M \in \mathcal{M}\}$. In real language models spanning distinct tokenizers and languages, exact conjugacy is an idealization whose empirical accuracy must be measured directly (Section 4.1).

### 2.2 Theorem 1 (Exact Real Commutant Rigidity Over Continuous $O(k)$)

> **Theorem 1.** Let $k \ge 1$ and let $\mathcal{M} = \{M^{(1)}, \dots, M^{(m)}\} \subset \mathbb{R}^{k \times k}$ be any finite family such that every $M^{(r)}$ is either symmetric ($M^\top = M$) or skew-symmetric ($M^\top = -M$). Define the real endomorphism algebra $\mathrm{End}_{\mathcal{M}}(\mathbb{R}^k) := \{X \in \mathbb{R}^{k \times k} : [X, M^{(r)}] = 0 \;\forall r\}$. Then:
> $$Z_{O(k)}(\mathcal{M}) = \{\pm I_k\} \iff \dim_{\mathbb{R}} \mathrm{End}_{\mathcal{M}}(\mathbb{R}^k) = 1.$$

**Proof.** ($\Leftarrow$) Since $I_k \in \mathrm{End}_{\mathcal{M}}(\mathbb{R}^k)$, $\dim \mathrm{End} = 1$ forces $\mathrm{End}_{\mathcal{M}}(\mathbb{R}^k) = \mathbb{R} I_k$. Any $U \in Z_{O(k)}(\mathcal{M})$ satisfies $U = \lambda I_k$ with $U^\top U = I_k$, so $\lambda \in \{\pm 1\}$.

($\Rightarrow$) Suppose $Z_{O(k)}(\mathcal{M}) = \{\pm I_k\}$ and $X \in \mathrm{End}_{\mathcal{M}}(\mathbb{R}^k)$. Transposing $X M = M X$ with $M^\top = \pm M$ cancels the sign, giving $M X^\top = X^\top M$. Thus both $X_{\mathrm{sym}} = \tfrac{1}{2}(X + X^\top)$ and $X_{\mathrm{skew}} = \tfrac{1}{2}(X - X^\top)$ lie in $\mathrm{End}_{\mathcal{M}}(\mathbb{R}^k)$. For all $t \in \mathbb{R}$, $\exp(t X_{\mathrm{skew}}) \in Z_{O(k)}(\mathcal{M}) = \{\pm I_k\}$, so differentiating at $t=0$ forces $X_{\mathrm{skew}} = 0$. By the real spectral theorem, $X_{\mathrm{sym}} = \sum_j \lambda_j \Pi_j$ with orthogonal eigenprojectors $\Pi_j$ that are Lagrange polynomials in $X_{\mathrm{sym}}$ and hence commute with every $M \in \mathcal{M}$. If $X_{\mathrm{sym}}$ had two distinct eigenvalues, then $0 \neq \Pi_1 \neq I_k$ and the reflection $R = I_k - 2\Pi_1 \in Z_{O(k)}(\mathcal{M}) \setminus \{\pm I_k\}$ would contradict the hypothesis. Thus $X = \lambda I_k$ and $\dim_{\mathbb{R}} \mathrm{End}_{\mathcal{M}}(\mathbb{R}^k) = 1$. $\square$

**Algebraic counterexamples and finite-sample caution.** Verified to $< 10^{-13}$ in `code/verify_theory_track71_v2.py`: non-commutativity alone is insufficient (`CE_NonCommuting_PartialGauge`, $k=6$: $\|[A,B]\|_F = 1.4142 > 0$ yet $\dim Z_{\mathfrak{so}} = 1$, continuous $SO(2)$ ambiguity); block-reducible local rigidity (`CE_BlockReducible`, $k=8$) gives $\dim Z_{\mathfrak{so}} = 0$ yet $\dim \mathrm{End} = 2$ with block reflection $R = \mathrm{blkdiag}(I_4, -I_4)$; and real embeddings of $\mathfrak{u}(4) \subset \mathfrak{so}(8)$ (`CE_ComplexStructure`) retain a continuous $U(1)$ circle ($\dim \mathrm{End} = 2, \dim Z_{\mathfrak{so}} = 1$). Boundary cases $k=1, 2, 3$ match Theorem 1 exactly.

Crucially, Theorem 1 is an **exact algebraic statement about population operators**, NOT a self-certifying finite-sample statistical test. In `CE_WhiteNoise_NormalizedGap` ($N = 30,000$ i.i.d. $\mathcal{N}(0, I_{32})$ white-noise vectors with zero population lag operators), empirical whitening and Frobenius normalization to $\sqrt{k}$ yield spurious `dim_End = 1` and normalized second-smallest Kronecker singular value $\sigma_{k^2-1}^{\mathrm{norm}} = 0.9072$—**larger than real language models**—purely from isotropic sampling noise. In contrast, unnormalized $\|A^{(1)}\|_F = 0.1264$, unnormalized $\sigma_{k^2-1}^{\mathrm{raw}} = 0.0209$, and disjoint split-half cosine `+0.0041` expose the null immediately. Section 4.1 therefore replaces normalized gaps with unnormalized null comparisons, split-half replicability, and cross-model conjugacy.

### 2.3 Corollary 1B (Linear-Markov Closure Identity and Real Normal-Form Obstruction)

> **Corollary 1B.** Let $T^{(1)} = S^{(1)} + A^{(1)}$ and $T^{(2)} = S^{(2)} + A^{(2)}$ be the lag-1 and lag-2 transfer operators, and define the **linear-Markov covariance-closure residual** $\Delta A_2^{\mathrm{lin}} := A^{(2)} - (S^{(1)} A^{(1)} + A^{(1)} S^{(1)})$. Then identically:
> $$[A^{(1)}, A^{(2)}] = \underbrace{[(A^{(1)})^2, S^{(1)}]}_{N\;(\text{1st-Order Non-Normal Drift})} + \underbrace{[A^{(1)}, \Delta A_2^{\mathrm{lin}}]}_{M\;(\text{Linear-Markov Closure Residual})}.$$
> Moreover, let $T^{(1)}$ be a **normal** operator ($[T^{(1)}, (T^{(1)})^\top] = 0$) whose real normal form comprises $m_r$ one-dimensional real eigenspaces and $m_c$ two-dimensional rotation planes ($k = m_r + 2m_c$), and suppose the process satisfies linear Markov closure $T^{(d)} = (T^{(1)})^d$ for all $d \ge 1$. Then both $N$ and $M$ vanish at every lag, all operators in $\mathcal{M}_{\mathrm{all}} = \{S^{(d)}, A^{(d)}\}_{d \ge 1}$ mutually commute, and $\dim_{\mathbb{R}} \mathrm{End}_{\mathcal{M}_{\mathrm{all}}}(\mathbb{R}^k) \ge m_r + 2m_c = k$, so $Z_{O(k)}(\mathcal{M}_{\mathrm{all}})$ cannot collapse to $\{\pm I_k\}$ for any $k \ge 2$. Specifically:
> 1. For the **combined symmetric+skew family** $\mathcal{M}_{\mathrm{all}}$, $Z_{O(k)}(\mathcal{M}_{\mathrm{all}})$ **contains** $(\mathbb{Z}_2)^{m_r} \times SO(2)^{m_c}$ (continuous Lie dimension $\ge m_c$; purely discrete sign flips when $m_c = 0$ with distinct real eigenvalues; equality holds under generic nondegeneracy of distinct eigenvalues and distinct rotation angles).
> 2. For the **skew-only family** $\mathcal{M}_{\mathrm{skew}} = \{A^{(d)}\}_{d \ge 1}$, every $A^{(d)}$ vanishes identically on the $m_r$-dimensional real subspace, so $Z_{O(k)}(\mathcal{M}_{\mathrm{skew}})$ **contains** $O(m_r) \times SO(2)^{m_c}$ (continuous Lie dimension $\ge \binom{m_r}{2} + m_c$).

**Proof.** Expanding $(T^{(1)})^2 = ((S^{(1)})^2 + (A^{(1)})^2) + (S^{(1)} A^{(1)} + A^{(1)} S^{(1)})$ identifies the skew part of $(T^{(1)})^2$ as $S^{(1)} A^{(1)} + A^{(1)} S^{(1)}$; direct multiplication gives $[A^{(1)}, S^{(1)} A^{(1)} + A^{(1)} S^{(1)}] = [(A^{(1)})^2, S^{(1)}]$, and adding $[A^{(1)}, \Delta A_2^{\mathrm{lin}}]$ yields the exact identity. If $T^{(1)}$ is normal, there exists $U \in O(k)$ such that $U^\top T^{(1)} U = \mathrm{blkdiag}(\lambda_1, \dots, \lambda_{m_r}, R_1, \dots, R_{m_c})$ where each $\lambda_i \in \mathbb{R}$ and each $R_j = r_j \begin{pmatrix} \cos\theta_j & -\sin\theta_j \\ \sin\theta_j & \cos\theta_j \end{pmatrix}$. Every power $(T^{(1)})^d$ and its transpose share this exact block decomposition, so every $S^{(d)}$ and $A^{(d)}$ commutes with independent $\pm 1$ reflections on the $m_r$ real axes and independent $SO(2)$ rotations on the $m_c$ complex planes, giving $\dim \mathrm{End} \ge m_r + 2m_c = k$ and $Z_{O(k)}(\mathcal{M}_{\mathrm{all}}) \supseteq (\mathbb{Z}_2)^{m_r} \times SO(2)^{m_c}$. For skew-only $\mathcal{M}_{\mathrm{skew}}$, the real $m_r \times m_r$ block of every $A^{(d)} = \tfrac{1}{2}((T^{(1)})^d - ((T^{(1)})^\top)^d)$ is identically zero, yielding $Z_{O(k)}(\mathcal{M}_{\mathrm{skew}}) \supseteq O(m_r) \times SO(2)^{m_c}$. $\square$

**Explicit verification of real eigenspaces (`verify_theory_track71_v2.py`):** On the stationary normal Gaussian VAR(1) with $T = \mathrm{diag}(0.2, 0.5)$ ($m_r = 2, m_c = 0$, `CE_NormalRealDiag_VAR1`), $\dim \mathrm{End}(\mathcal{M}_{\mathrm{all}}) = 2$ while $\dim Z_{\mathfrak{so}}(\mathcal{M}_{\mathrm{all}}) = 0$ (purely discrete $(\mathbb{Z}_2)^2$ reflections; $\mathrm{diag}(1,-1)$ commutes with error `0.0`), whereas skew-only $\mathcal{M}_{\mathrm{skew}} = \{0\}$ retains $\dim Z_{\mathfrak{so}} = 1$ (full $O(2)$). On mixed normal VAR(1) with $k=6, m_r=2, m_c=2$ (`CE_NormalMixed_VAR1`), $\dim \mathrm{End}(\mathcal{M}_{\mathrm{all}}) = 6$ with $\dim Z_{\mathfrak{so}}(\mathcal{M}_{\mathrm{all}}) = 2 = m_c$ vs. $\dim Z_{\mathfrak{so}}(\mathcal{M}_{\mathrm{skew}}) = 3 = \binom{2}{2} + 2$.

**Scope note on $\Delta A_2^{\mathrm{lin}}$ and signed projections:** Failure of linear covariance closure ($\Delta A_2^{\mathrm{lin}} \neq 0$) does NOT prove non-Markovian memory in a nonlinear dynamical system: a nonlinear first-order Markov chain, PCA projection, nonstationarity, or finite-sample error can all produce $\Delta A_2^{\mathrm{lin}} \neq 0$. Furthermore, because $C = N + M$ satisfies $\|C\|_F^2 = \|N\|_F^2 + \|M\|_F^2 + 2\langle N, M\rangle_F$, the quantities $\langle C, N\rangle_F / \|C\|_F^2$ and $\langle C, M\rangle_F / \|C\|_F^2$ are **signed projection shares** that sum algebraically to $1$ (and may lie outside $[0, 1]$ when the cross term $2\langle N, M\rangle_F / \|C\|_F^2$ is negative). Table 1 reports both signed projections and the explicit cross term with 95% sequence-bootstrap CIs.

### 2.4 Theorem 2 ($O(k)$-Equivariant Huber Third Moment) and Proposition 3 (Algebraic Spike-Energy Cap + Synthetic Illustration)

> **Theorem 2.** Define the **radial-weight-capped Huber third moment** $v_3^{(c)}(Z) := \mathbb{E}[\min(\|z\|^2, c)\,z]$ for any fixed weight cap $c > 0$ (we fix $c = 4k$; the radial weight $\min(\|z\|^2, c)$ is capped at $c$ to damp heavy-tailed outliers while the summand retains linear $O(\|z\|)$ growth rather than being globally bounded). Then: (i) $v_3^{(c)}(Z Q) = v_3^{(c)}(Z) Q$ identically for every $Q \in O(k)$; (ii) $v_3^{(c)}(-Z) = -v_3^{(c)}(Z)$; (iii) if $Z \stackrel{d}{=} -Z$ (centrosymmetric), $v_3^{(c)}(Z) = 0$; and (iv) whenever $Z_B = Z_A Q^*$ with $v_3^{(c)}(Z_B) \neq 0$, $s^* = \mathrm{sign}(\langle v_3^{(c)}(Z_A \hat{Q}), v_3^{(c)}(Z_B)\rangle)$ recovers $+Q^*$ from $\hat{Q} \in \{\pm Q^*\}$ without ICA.

**Proof.** Because $\|Q^\top z\|^2 = \|z\|^2$ for all $Q \in O(k)$, the weight $w(\|z\|^2) = \min(\|z\|^2, c)$ is $O(k)$-invariant and even in $z$. Linearity of expectation gives (i)–(iii); substituting $\hat{Q} = s Q^*$ gives $\langle v_3^{(c)}(Z_A \hat{Q}), v_3^{(c)}(Z_B)\rangle = s \|v_3^{(c)}(Z_B)\|^2$, proving (iv). $\square$

Verified numerically (`O_k` equivariance error `1.31e-14`, odd parity error `0.0`); empirically across all 17 Stage-2 pairs, 48D cosine margins fall in `[0.1583, 0.8118]` (stream norm-to-SE `1.0x`–`5.7x`) with **`99.4%–100.0%`** 1,000-draw cluster-bootstrap sign stability across all 12 deployed bridges (Appendix Table A2).

> **Proposition 3 (Algebraic Bulk-Isometric Spike-Energy Cap) and Synthetic Spike-Hijack Illustration.** Let $\Sigma = \sum_{j=1}^d \lambda_j u_j u_j^\top$ with $\lambda_1 \ge \dots \ge \lambda_d > 0$, let $\tau > 0$ be any spectral threshold strictly exceeding the bulk eigenvalues ($\lambda_{r+1} \le \tau < \lambda_r$), and define the bulk-isometric clipped map $C_\tau(x) := \sum_{j=1}^d \min(1, \sqrt{\tau / \lambda_j}) (u_j^\top x) u_j$. Then algebraically: (i) $C_\tau$ acts as the exact identity on the bulk subspace $\mathrm{span}(u_{r+1}, \dots, u_d)$ (preserving all bulk inner products isometrically), and (ii) the transformed spike subspace energy is capped identically at $\sum_{j=1}^r \mathrm{Var}(u_j^\top C_\tau(x)) = r \tau$ (verified to `2.04e-14` and `2.91e-15`). *Synthetic illustration (`verify_theory_track71_v2.py`):* In a concrete synthetic model with $r_{\mathrm{sp}} = 3$ unaligned outlier axes of scale $\sigma_{\mathrm{sp}} \gg 1$ appended to an aligned bulk, unwhitened ambient cosine retrieval collapses to `0.5%` while bulk-isometric clipping recovers `99.2%`; this synthetic construction illustrates why raw ambient `TokProc` degrades relative to whitened `WP96` and `TokASBW` on outlier-heavy mid-layer checkpoints (`Qwen2.5-7B` Mid50, Section 4.4).

---

## 3. Fixed Temporal Initializer, Matched Controls, and Operational Protocol

### 3.1 Single Fixed Deployment Policy (`NoICA-Lie`) and Readout Abbreviations

We pre-registered one hyperparameter-locked pipeline (`code/track71_nonabelian_pipeline.py`) with zero parallel text, zero token strings, zero FastICA, and zero discrete QAP. Abbreviations used throughout: **`WP96`** = 96-dimensional whitened Wasserstein-Procrustes alignment; **`CSLS`** = Cross-domain Similarity Local Scaling (`knn=10`); **`Traj3`** = 3-step concatenated-trajectory mutual-CSLS matching ($w_{\mathrm{side}}=0.35$); **`BaryK8`** = soft-$K$ barycentric refinement ($K=8, \tau=20.0, \alpha=0.05$); **`W_proc`** (`TokProc`) = radius-matched orthogonal Procrustes ambient bridge $\hat{y} = \mu_B + (r_B / r_A)(h_A - \mu_A) U V^\top$; **`W_asbw`** (`TokASBW`) = covariance-whitened affine symmetric Bures-Wasserstein ambient bridge.

1. **Whitening:** On each model's unlabeled calibration stream ($N_{\mathrm{cal}} = 30{,}000$ pos-0-excluded tokens), compute centered PCA-whitened trajectories $Z_A, Z_B \in \mathbb{R}^{N_{\mathrm{cal}} \times 96}$.
2. **Monolingual Coarse-to-Fine Continuous Riemannian $O(k)$ Initialization (`solve_noica_coarse_to_fine`, English & Chinese Late85):** Extract four normalized skew operators $\mathcal{A}_k = \{A^{(1)}, A^{(2)}, A^{(3)}, [A^{(1)}, A^{(2)}]\}$ on $k=32$. Run 16-start bidirectional Riemannian gradient ascent on $O(32)$ with polar retraction (`240` steps, `lr=0.5`), resolve $\pm Q_{32}$ via Theorem 2 `v3_huber`, lift to $O(48)$ via entropic Sinkhorn WP (`(32, 0.10, 8) -> (48, 0.08, 8)` on $2{,}000$ tokens), polish on $\mathcal{A}_{48}$, re-verify sign via `v3_huber`, and lift to `WP96` (`(48, 0.10, 12) -> (96, 0.08, 12)`).
3. **Cross-Lingual Mid50 Continuous Riemannian $O(48)$ Initialization (`solve_noica_xl`, Unpaired Languages):** Because cross-lingual token rates differ across languages, the cross-lingual Mid50 initializer operates directly at $k = 48$ using six normalized skew operators: token lags $A^{(1)}, A^{(2)}, A^{(3)}, A^{(5)}$, commutator $[A^{(1)}, A^{(2)}]$, and premise-to-hypothesis discourse skew $A_{\mathrm{disc}} = \tfrac{1}{2}(T_{\mathrm{disc}} - T_{\mathrm{disc}}^\top)$ computed from each sentence pair's mean-pooled premise and hypothesis states (using zero cross-lingual correspondence). Sixteen-start Riemannian gradient ascent on $O(48)$ (`260` steps, `lr=0.5`) followed by Theorem 2 `v3_huber` sign selection on sentence-pooled representations and Sinkhorn WP lifting (`(48, 0.10, 10) -> (96, 0.08, 12)`) yields `WP96`.
4. **5-Round Ambient Trajectory Unfolding:** Using `WP96` solely to seed mutual-CSLS pairs, run 5 fixed rounds of `Traj3` matching (`top_m = [25k..45k]` on 100k English streams, `[15k..30k]` on 50k XNLI streams; $\alpha = [0.35, 0.20, 0.12, 0.08, 0.05]$) followed by `BaryK8`, producing our single fixed primary bridge `W_proc` (secondary `W_asbw` reported side-by-side without headline selection).

### 3.2 Supervision Accounting, Competent Static Baselines, and Matched Temporal Controls

| Arm | Family | Parallel Text | Token Strings | Initializer Signal Used (Before Identical `WP96` + 5-Round `Traj3 + BaryK8`) |
|---|---|---:|---:|---|
| `Static_ICA_AxisMatch` | Follow-Up | 0 | 0 | 48D skewness-canonicalized FastICA + Hungarian assignment on standardized static skewness, excess kurtosis, and deciles (0 temporal order) |
| `Static_GW_OT` | Follow-Up | 0 | 0 | 8-start Entropic Gromov-Wasserstein OT on $K=64$ spherical k-means prototypes of static 32D clouds -> polar Procrustes (0 temporal order) |
| `Static_PCA_WP` | Pre-Reg | 0 | 0 | Best of 8 random $O(32)$ Sinkhorn WP seeds on static whitened clouds |
| `Static_ICA_WP` | Pre-Reg | 0 | 0 | Best of 8 random $O(32)$ WP seeds conjugated into a 48D FastICA basis (random-seed ICA baseline; not axis-matched ICA) |
| `TimeShuf_Matched` | Pre-Reg | 0 | 0 | Same skew operators & 16 restarts computed on randomly permuted streams |
| `TimeRev_Matched` | Pre-Reg | 0 | 0 | Same skew operators & 16 restarts with Model B reversed within each document |
| `SymOnly_Matched` | Pre-Reg | 0 | 0 | Trace-free reversible symmetric operators $\tilde{S}^{(1..3)}$ only |
| `SkewICA_QAP` | Pre-Reg | 0 | 0 | 48D FastICA + 24-start discrete QAP over skew lag operators |
| **`NoICA-Lie` (Ours)** | **Pre-Reg** | **0** | **0** | **Continuous Riemannian conjugacy on non-Abelian skew operators + `v3_huber`** |

Because downstream `Traj3` unfolding uses ordered token streams identically across all nine arms, `Static_ICA_AxisMatch`, `Static_GW_OT`, `Static_PCA_WP`, `TimeShuf_Matched`, and `TimeRev_Matched` directly test whether ordered unfolding alone can align models without a valid temporal initializer.

### 3.3 Operational Live-Causal Protocol, Token-Identity Controls, and Worked Example

On untouched `WikiText-2 test` ($N = 200$ 24-word prefixes across $G = 61$ Wikipedia articles), Donor $A$ runs prefix $x_i$ to its late-85% tap $\ell_A$ (`L27/32` Llama-3.1 & Mistral, `L35/42` Gemma-2, `L44/48` loop-4 Ouro-2.6B, `backbone.layers` index `54` Mamba-2.8B). Recipient $B$ processes $x_i$ natively (retaining its native causal KV/recurrent state on positions $0 \dots L-2$) while a single forward hook at $\ell_B$ overwrites **only the final-token residual vector** with $\hat{h}_{B,i} = \mu_B + (h_{A,i} - \mu_A) W$, yielding next-token distribution $q_i$ evaluated against $B$'s clean distribution $p_i$ (gold $y_i^* = \arg\max p_i$) via Causal KL $\mathrm{KL}(p_i \| q_i)$ (bits $\downarrow$) and open-class content accuracy ($\ge 3$ alphabetic characters, excluding stopwords).

To separate genuine contextual transfer from retained prefix context and current-token lexical identity (cf. *TransLatent* [2]), we evaluate four targeted causal controls alongside `SelfOracle` (`max KL = 0.00805 bits` across all four recipients; exact per-item selection records archived in `compact_receipts/stage2_control_selection_records.json.gz`):
1. `MeanState` *(pre-registered)*: overwrites final position with constant $\mu_B$;
2. `WrongArticle_NoICA` *(follow-up, `0/200` collisions)*: injects `NoICA-Lie`-mapped donor state from a strictly different Wikipedia article (exact 200-entry permutation archived and live-verified for `0/200` collisions; supersedes the pre-registered cyclic shift-by-17 control, which had `17/200` same-article collisions and remains archived);
3. `Donor_SameLastWord_DiffCtx` *(follow-up)*: injects Donor $A$'s `NoICA-Lie`-mapped vector extracted from a *different* training paragraph ending in the exact same final word $w_i$ (exact matched training stream indices and covered subsets archived);
4. `Recip_TokenCentroid` *(follow-up)*: overwrites final position with Recipient $B$'s own uncontextualized training-stream mean activation for exact final token ID $w_i$ (exact token IDs, counts, and covered subsets archived).

**Literal Worked Example (`Mamba-2.8B -> Gemma-2-9B`, `WikiText-2 test` Item #3, `= Ise @-@ class battleship =`):** Given *"The Ise @-@ class battleships ( 伊勢型戦艦 , Ise @-@ gata senkan ) were a pair of dreadnought battleships built for the Imperial Japanese"*, `Gemma-2-9B`'s clean prediction is **`"Navy"`**. Overwriting `L35`'s final token with `MeanState` yields `"the"` (`KL = 8.68b`); `TimeShuf_Matched` yields `"the"` (`KL = 10.16b`); zero-attention `Mamba-2.8B`'s mapped vector via `NoICA-Lie` emits **`"Navy"`** at Top-1 (`KL = 0.75b`).

### 3.4 Pre-Registration, Grouping Disjointness Audit, and Confirmatory vs. Follow-Up Inference

Frozen text manifests, model config hashes, core pipeline SHA-256 hashes, and the `M = 29` Primary Confirmatory Holm Family were locked in `prospective_spec_track71_v1.json` (SHA-256 `08f22e9f7d40c7187f533f90e4f25a4e1926ca94e378e9f7ba7a0988c4192837`) and posted at `r/platos_key_geometry_and_transfer/post/194` (`2026-12-28T13:38:59.889625Z`) prior to untouched test evaluation. Direct grouping-identifier audits (`stage2_v2_grouping_audit.json`, live-checked from bundled hash arrays) establish exact boundary conditions:
- **`WikiText-2`:** `0` shared paragraphs and **`0` shared articles** between train shards and test (`|art(A)| = 29`, `|art(B)| = 24`, `|art(test)| = 61`), `0` shared paragraphs between shards A and B, and **`1` boundary article** split across paragraph index 600 between shards A and B.
- **`XNLI` (5 languages):** `0` shared pairs and **`0` shared premises** between train shards and test (`G = 250` unique test premises per language), `0` shared `(premise, hypothesis)` pairs between train shards A (`rows 0..6999`) and B (`rows 7000..13999`), and **`283`–`289` (`4.1%`) recurring premises** appearing with different hypotheses across train shards A and B. Section 4.4 therefore runs an end-to-end **strict `0`-premise-overlap audit** removing every recurring premise from shard A (`|A_strict| = 6706`, `|B_strict| = 7000`, exact retained indices and canonical premise hashes bundled in `xnli_hash_commitments.npz` and live-verified to `0` overlap across `en/fr/es`) and evaluating BOTH retrieval AND live causal `NOUN-30`/`CAP-38` patching directly with the strict `0`-premise bridges.

All inferential tests use two-sided cluster-level paired sign-flip tests (`50,000` Monte Carlo draws, `seed = 71`) and 10,000-draw cluster-bootstrap 95% CIs. Global Holm-Bonferroni adjustment (`p_H`, Appendix Table A1) applies strictly to the pre-registered $M = 29$ primary confirmatory family; post-registration follow-up controls (`Static_ICA_AxisMatch`, `Static_GW_OT`, `WrongArticle_NoICA`, `Donor_SameLastWord_DiffCtx`, `Recip_TokenCentroid`, and strict `0`-premise XNLI) are clearly labeled as follow-up audits and reported with raw two-sided cluster sign-flip $p$-values (`p_raw`).

---

## 4. Empirical Results

### 4.1 Matched English Population Dynamics, Null Audits, and Cross-Model Conjugacy

![Matched English Population Skew Operator Signal vs Null and Cross-Model Empirical Conjugacy](figures/fig1_commutant_rigidity_and_corollary1b.png)

Table 1 and Figure 1 evaluate all six frozen models strictly on **matched English `WikiText-2`** ($N_{\mathrm{cal}} = 30{,}000, k = 32$; raw $32 \times 32$ operator matrices archived in `stage2_operator_matrices_32x32.npz` and independently recomputed offline by `verify_receipts.py`):

| Model (Matched EN WT2, $k=32$) | Paradigm | $\lVert A^{(1)}\rVert_F$ [95% CI] (vs. Null) | Split-Half $\cos(A_1 / [A_1,A_2])$ | Raw $\sigma_{k^2-1}$ vs. Null | Signed Proj $N / M$ [$M$ 95% CI] | Cross $2\langle N,M\rangle/\lVert C\rVert^2$ ($\cos$) |
|---|---|---:|---:|---:|---:|---:|
| Llama-3.1-8B | Dense Softmax | 1.18 [1.15, 1.23] (9.2x) | 0.989 / 0.963 | 0.0180 vs 0.0209 (0.9x) | 90.0% / 10.0% [6.0%, 14.5%] | -2.2% (-0.034) |
| Mistral-7B-v0.3 | Dense Softmax | 1.16 [1.13, 1.20] (9.1x) | 0.987 / 0.966 | 0.0199 vs 0.0209 (1.0x) | 82.4% / 17.6% [14.5%, 21.3%] | +4.1% (+0.058) |
| Gemma-2-9B | Dense Softmax | 1.21 [1.19, 1.25] (9.4x) | 0.990 / 0.969 | 0.0229 vs 0.0210 (1.1x) | 87.0% / 13.0% [10.1%, 16.9%] | -0.7% (-0.010) |
| Qwen2.5-7B | Dense Softmax | 1.23 [1.20, 1.26] (9.5x) | 0.992 / 0.975 | 0.0143 vs 0.0209 (0.7x) | 94.5% / 5.5% [2.3%, 8.7%] | -8.1% (-0.132) |
| Ouro-2.6B (T=4) | Recurrent Tied | 1.13 [1.10, 1.17] (8.7x) | 0.989 / 0.969 | 0.0180 vs 0.0209 (0.9x) | 88.3% / 11.7% [8.2%, 15.3%] | +4.5% (+0.079) |
| Mamba-2.8B | 0-Attn Selective SSM | 0.97 [0.95, 1.03] (7.6x) | 0.980 / 0.951 | 0.0145 vs 0.0210 (0.7x) | 73.5% / 26.5% [20.6%, 31.5%] | +1.0% (+0.011) |

Three empirical conclusions emerge cleanly:
1. **Strong, reproducible population skew dynamics across all three paradigms:** Unnormalized lag-1 skew norms $\|A^{(1)}\|_F \in [0.97, 1.23]$ exceed exact 40-draw `TimeShuf` nulls (`0.128`–`0.130`) by **7.6x–9.5x** with tight 95% sequence-bootstrap CIs, and disjoint-paragraph split-half replicability reaches **`0.980`–`0.992`** for $A^{(1)}$ and **`0.951`–`0.975`** for $[A^{(1)}, A^{(2)}]$ (versus `~0.00` for `TimeShuf` nulls).
2. **Why raw finite-sample $\sigma_{k^2-1}$ does NOT beat isotropic white noise:** Across all six models, unnormalized $\sigma_{k^2-1}^{\mathrm{raw}} \in [0.0143, 0.0229]$ sits at **0.7x–1.1x** of the matched `TimeShuf` null (while normalizing the null yields spurious $\sigma_{k^2-1}^{\mathrm{norm}} \approx 0.91$–`0.92`). Real language-model skew energy concentrates in leading semantic/syntactic modes while trailing PCA directions sit near the finite-sample floor; consequently, finite-sample rank or normalized gap diagnostics alone do NOT certify population identifiability.
3. **Direct cross-model conjugacy and Corollary 1B closure decomposition:** Across all 10 Stage-2 pairs (Figure 1b; Appendix Table A2), the deployed `NoICA-Lie` maps align lag-1 skew operators with empirical conjugacy cosine **`+0.75`–`+0.90`** (lag-2: `+0.61`–`+0.81`), compared against `-0.13`–`+0.08` for `TimeShuf` and `-0.12`–`+0.09` for random $Q \in O(32)$—directly validating approximate cross-model compatibility across Softmax, Recurrent `Ouro-2.6B`, and Zero-Attention `Mamba-2.8B`. On matched English `WikiText-2`, Corollary 1B's exact identity holds to $< 10^{-6}$ in float32 archival precision ($< 10^{-14}$ in float64) on all six models: signed projection shares fall in `73.5%`–`94.5%` for first-order non-normal drift $N$ and `5.5%`–`26.5%` for the linear-Markov closure residual $M$, with explicit cross terms $2\langle N, M\rangle / \|C\|^2 \in [-8.1%, +4.5%]$; we report this decomposition descriptively without attributing `Mamba-2.8B`'s residual to any specific architectural mechanism.

### 4.2 Prospective Cross-Paradigm Retrieval vs. Competent Static and Temporal Baselines

![Prospective Stage-2 Retrieval With Competent Static and Temporal Controls Across 10 Pairs](figures/fig2_rule82_matched_controls_and_ssm.png)

Table 2 reports untouched `WikiText-2 test` ($N = 200, G = 61$ articles) Top-1 retrieval across all 10 pairs, including both follow-up competent static aligners (`Static_ICA_AxisMatch` and `Static_GW_OT`):

| Pair (WT2 TEST, $N=200$, $G=61$) | Static-ICA-Axis | Static-GW-OT | Static-PCA | TimeShuf | TimeRev | SymOnly | SkewICA+QAP | **NoICA-Lie Proc (T1/T5)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Llama-3.1 -> Mistral-7B | 2.0% | 8.5% | 3.0% | 1.5% | 0.0% | 91.0% | 95.5% | **96.0% / 99.0%** |
| Llama-3.1 -> Gemma-2 | 1.0% | 0.5% | 1.0% | 2.5% | 3.0% | 75.0% | 98.0% | **98.0% / 98.5%** |
| Ouro-2.6B -> Gemma-2 | 1.5% | 3.5% | 0.5% | 0.0% | 2.0% | 97.0% | 98.0% | **97.5% / 99.5%** |
| Ouro-2.6B -> Mistral-7B | 2.5% | 8.5% | 0.5% | 1.0% | 1.0% | 37.5% | 97.0% | **98.5% / 100.0%** |
| Mamba-2.8B -> Gemma-2 | 1.0% | 2.5% | 0.5% | 0.0% | 1.5% | 28.5% | 49.0% | **89.5% / 95.5%** |
| Mamba-2.8B -> Mistral-7B | 7.0% | 1.0% | 0.5% | 0.5% | 1.5% | 32.5% | 55.5% | **71.0% / 83.5%** |
| Mamba-2.8B -> Ouro-2.6B | 3.0% | 6.0% | 2.0% | 4.0% | 2.0% | 10.0% | 74.5% | **96.0% / 100.0%** |
| Ouro-2.6B -> Mamba-2.8B | 5.5% | 3.0% | 0.0% | 1.0% | 3.0% | 0.0% | 26.0% | **92.5% / 99.5%** |
| Mistral-7B -> Mamba-2.8B | 7.0% | 0.5% | 1.0% | 0.0% | 0.5% | 1.0% | 62.5% | **78.0% / 90.0%** |
| Llama-3.1 -> Mamba-2.8B | 4.5% | 7.0% | 0.5% | 1.5% | 0.5% | 1.0% | 71.5% | **81.5% / 86.5%** |

Every text-free static and shuffled/reversed temporal baseline fails across all 10 pairs despite receiving the identical 5-round ordered `Traj3 + BaryK8` unfolding: follow-up `Static_ICA_AxisMatch` achieves **1.0%–7.0%**, follow-up `Static_GW_OT` achieves **0.5%–8.5%**, `Static_PCA_WP` achieves 0.0%–3.0%, pre-registered `Static_ICA_WP` achieves 0.0%–5.0%, `TimeShuf_Matched` achieves 0.0%–4.0%, and `TimeRev_Matched` achieves 0.0%–3.0%. Reversible `SymOnly_Matched` exhibits sharp substrate heterogeneity—reaching 37.5%–97.0% across Dense/Recurrent pairs while dropping to 0.0%–32.5% across the six `Mamba-2.8B` pairs (including 0.0%–1.0% on all three `-> Mamba-2.8B` directions). In contrast, `NoICA-Lie` succeeds on **10/10 pairs** (96.0%–98.5% on Dense/Recurrent pairs and **71.0%–96.0%** across all **6/6 bidirectional Zero-Attention `Mamba-2.8B` pairs**, outperforming `SkewICA_QAP` [26.0%–74.5%] by **`+10.0` to `+66.5` pp** on every SSM pair; secondary `W_asbw` matches closely and is archived in receipts).

### 4.3 Live Causal Transfer: Separating Contextual Transfer From Current-Word Identity

![Live Causal Transfer vs Static, Temporal, 0-Collision WrongArticle, and Token-Identity Controls](figures/fig3_live_causal_three_paradigms.png)

Table 3 reports live GPU forward-hook intervention across all 10 pairs ($N = 200, G = 61$ articles; `SelfOracle max KL`: `Mistral = 0.00125b`, `Gemma-2 = 0.00324b`, `Ouro = 0.00000b`, `Mamba = 0.00805b`):

| Pair (Live Causal, $G=61$ Articles) | Mean KL | WrongArt (0 col) | ICA-Axis / GW-OT | TimeShuf | SkewICA | Donor SameWord (cov) | Recip TokCent (cov) | **NoICA-Lie KL (b)** | **Content T1/T20** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Llama-3.1 -> Mistral-7B | 7.61 | 11.23 | 7.99 / 7.64 | 9.22 | 2.47 | 7.57 | 5.24 | **2.10** | **18.9% / 62.2%** |
| Llama-3.1 -> Gemma-2 | 7.90 | 13.86 | 10.64 / 10.73 | 10.73 | 1.49 | 7.87 | 5.28 | **1.45** | **30.5% / 84.2%** |
| Ouro-2.6B -> Gemma-2 | 7.90 | 14.44 | 12.06 / 10.42 | 11.64 | 1.67 | 8.84 | 5.28 | **1.53** | **32.9% / 80.5%** |
| Ouro-2.6B -> Mistral-7B | 7.61 | 11.25 | 8.16 / 7.43 | 9.59 | 2.10 | 7.44 | 5.24 | **1.92** | **20.3% / 68.9%** |
| Mamba-2.8B -> Gemma-2 | 7.90 | 13.59 | 11.21 / 9.17 | 12.10 | 4.11 | 7.94 | 5.28 | **2.00** | **24.4% / 76.8%** |
| Mamba-2.8B -> Mistral-7B | 7.61 | 10.86 | 6.83 / 8.63 | 8.42 | 3.97 | 7.26 | 5.24 | **3.31** | **6.8% / 41.9%** |
| Mamba-2.8B -> Ouro-2.6B | 7.01 | 11.16 | 7.55 / 7.80 | 8.15 | 4.01 | 7.55 | 5.53 | **2.35** | **18.1% / 61.1%** |
| Ouro-2.6B -> Mamba-2.8B | 7.11 | 10.89 | 8.32 / 8.75 | 9.55 | 6.10 | 7.36 | 5.12 | **2.76** | **9.5% / 52.7%** |
| Mistral-7B -> Mamba-2.8B | 7.09 | 10.68 | 7.38 / 8.24 | 9.68 | 4.10 | 7.60 | 5.12 | **3.28** | **5.4% / 41.9%** |
| Llama-3.1 -> Mamba-2.8B | 7.11 | 11.07 | 7.88 / 7.79 | 9.30 | 3.18 | 7.41 | 5.12 | **2.55** | **17.6% / 60.8%** |

Two distinct causal conclusions follow cleanly from Table 3 and Appendix Table A3:
1. **Substantial gains over pre-registered and follow-up static, temporal, and wrong-article controls:** `NoICA-Lie` (`W_proc`) lowers live next-token KL to **1.45–3.31 bits** (6 `Mamba-2.8B` pairs: 2.00–3.31 bits vs. `SkewICA_QAP` 3.18–6.10 bits; secondary `W_asbw`: 1.79–4.01 bits), compared with 7.01–7.90 bits (`MeanState`), 10.68–14.44 bits (`WrongArticle_NoICA`, strictly `0/200` same-article collisions), 6.83–12.06 bits (`Static_ICA_AxisMatch`), 7.43–10.73 bits (`Static_GW_OT`), and 8.15–12.10 bits (`TimeShuf_Matched`). All **20/20** pre-registered live KL Holm contrasts (`NoICA-Lie` vs. `TimeShuf_Matched` and `Static_ICA_WP`) are significant ($p_H \le 0.0006$), and all follow-up contrasts vs. `Static_ICA_AxisMatch`, `Static_GW_OT`, and `WrongArticle_NoICA` achieve $p_{\mathrm{raw}} = 2.00 \times 10^{-5}$ on 10/10 pairs. Open-class content recovery reaches **5.4%–32.9%** Top-1 and **41.9%–84.2%** Top-20.
2. **Quantifying lexical current-token identity vs. contextual transfer (Appendix Table A3):** Both follow-up token-identity controls reveal real late-tap lexical structure that `MeanState` and `WrongArticle` miss. On the covered subsets where the final test word appears in training streams (`Donor_SameLastWord_DiffCtx`: covered KL **7.26–8.84 bits**, Content T1 0.0%–3.7%; native `Recip_TokenCentroid`: covered KL **5.12–5.53 bits**, Content T1 1.4%–8.5%), lexical current-token identity alone recovers a meaningful fraction of the gap below `MeanState`. Crucially, however, `NoICA-Lie` on the identical covered subsets achieves **1.42–3.57 bits**—beating `Donor_SameLastWord_DiffCtx` on **10/10 pairs** (all $p_{\mathrm{raw}} \le 2.00e-05$) and beating Recipient's *own* uncontextualized native `Recip_TokenCentroid` on **10/10 pairs** at $p_{\mathrm{raw}} < 0.05$ (full per-pair breakdown and selection-record coverage in Appendix Table A3). Late-tap transfer therefore combines strong current-token lexical transport with statistically significant contextual computation beyond the final word.

### 4.4 Zero-Space Chinese, Zero-Bitext Cross-Lingual Alignment, and End-to-End Strict `0`-Premise Causal Audit

![Zero-Space Chinese, Zero-Bitext Cross-Lingual Retrieval With Strict 0-Premise Audit, and Live Subject Patching](figures/fig4_zerospace_zh_and_zerobitext_crosslingual.png)

Table 4 reports untouched `XNLI test` ($N = 250, G = 250$ unique test premises) across zero-space Chinese, five pre-registered zero-bitext cross-lingual pairs, and our follow-up **strict `0`-premise-overlap audit** (`|A_strict| = 6706`, `|B_strict| = 7000`, `0` shared premises live-verified across `en/fr/es`):

| Pair (XNLI TEST, $G=250$) | Regime | Static Ctrl | TimeShuf / GW-OT | TimeRev / Shuf | WP96 (T1) | **Unfolded TokProc (T1/T5)** |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5(zh) -> Gemma-2(zh) | Zero-Space ZH | 0.8% | 0.0% | 0.0% | 4.8% | **18.4% / 35.6%** |
| Llama-3.1(zh) -> Gemma-2(zh) | Zero-Space ZH | 0.4% | 0.4% | 0.4% | 42.0% | **80.0% / 90.8%** |
| Qwen2.5(fr) -> Gemma-2(es) | Zero-Bitext XL | 0.4% | 0.8% | 0.0% | **43.6%** | **98.4% / 100.0%** |
| Llama-3.1(en) -> Gemma-2(fr) | Zero-Bitext XL | 0.8% | 0.0% | 0.4% | **26.4%** | **90.0% / 99.2%** |
| Llama-3.1(en) -> Gemma-2(de) | Zero-Bitext XL | 0.4% | 0.4% | 0.8% | **3.2%** | **11.2% / 34.4%** |
| Qwen2.5(en) -> Gemma-2(fr) | Zero-Bitext XL | 0.4% | 0.4% | 0.4% | **70.4%** | **20.0% / 34.4%** |
| Qwen2.5(en) -> Gemma-2(zh) | Zero-Bitext XL | 0.0% | 0.4% | 1.2% | **4.8%** | **0.4% / 5.2%** |
| Qwen2.5(fr) -> Gemma-2(es) *(Strict 0-Prem)* | 0-Prem XL Audit | 0.4% (ICA-Ax) | 0.8% (GW-OT) | 0.8% (Shuf) | **52.8%** | **81.6% / 94.0%** |
| Llama-3.1(en) -> Gemma-2(fr) *(Strict 0-Prem)* | 0-Prem XL Audit | 0.4% (ICA-Ax) | 1.6% (GW-OT) | 0.8% (Shuf) | **38.8%** | **44.8% / 70.4%** |

- **Zero-Space Chinese (`XNLI-zh test`, $G = 250$):** `NoICA-Lie` reaches **18.4% / 35.6%** (`Qwen2.5(zh) -> Gemma-2(zh)`) and **80.0% / 90.8%** (`Llama-3.1(zh) -> Gemma-2(zh)`) vs. near-zero static/shuffled/reversed controls ($p_H = 0.0006$ and $p_H = 0.0006$).
- **Zero-Bitext Cross-Lingual Retrieval & Strict `0`-Premise Audit (`XNLI test`, $G = 250$):** On the pre-registered shards, `NoICA-Lie` reaches **98.4% / 100.0%** (`FR -> ES`), **90.0% / 99.2%** (`EN -> FR`), and **11.2% / 34.4%** (`EN -> DE`, where pre-registered `WP96 = 3.2%` is non-significant prior to unfolding) vs. 0.0%–0.8% for controls; on `Qwen2.5(en) -> Gemma-2(fr)`, whitened `WP96 = 70.4%` and `TokASBW = 70.0%` survive `Qwen2.5`'s Mid50 outliers while raw `TokProc` drops to `20.0%` (consistent with Proposition 3's spike-hijack illustration), and cross-script `Qwen2.5(en) -> Gemma-2(zh)` reaches `WP96 = 4.8%`. Removing the `4.1%` recurring train premises (`Strict 0-Prem`) confirms both substantial zero-premise alignment and unfolding sensitivity: `NoICA-Lie` achieves **`WP96 = 52.8% -> TokProc = 81.6% / 94.0%`** on `FR -> ES` and **`WP96 = 38.8% -> TokProc = 44.8% / 70.4%`** on `EN -> FR` versus `Static_ICA_AxisMatch` (`0.4%`, `0.4%`), `Static_GW_OT` (`0.8%`, `1.6%`), and `TimeShuf_Strict0Prem` (`0.8%`, `0.8%`), while showing honestly that recurring train premises boosted unfolding on pre-registered shards (`98.4%` vs. `81.6%` on `FR -> ES`; `90.0%` vs. `44.8%` on `EN -> FR`).
- **End-to-End Live Causal Subject Patching Under BOTH Pre-Registered and Strict `0`-Premise Bridges (`Gemma-2-9B @ L21 Mid50`, Table 5):**

| Pair (Gemma-2 L21 Mid50) | Suite & Bridge | CleanCF | TimeShuf | WrongItem | **NoICA-Lie (LP; T1/T5/T20)** | $\Delta$LP vs WrongItem | Sample T1 Hits |
|---|---|---:|---:|---:|---:|---:|---|
| Qwen2.5(fr) -> Gemma-2(es) | NOUN-30 (Pre-Reg) | -20.52b | -13.74b | -13.43b | **-1.79b** (70.0%/86.7%/100.0%) | +11.65b (p=2.00e-05) | perro->perro, agua->agua, sol->sol, fuego->fuego |
| Qwen2.5(fr) -> Gemma-2(es) | **NOUN-30 (Strict 0-Prem)** | -20.52b | -15.57b | -14.38b | **-1.30b** (86.7%/96.7%/100.0%) | +13.07b (p=2.00e-05) | perro->perro, agua->agua, sol->sol, fuego->fuego |
| Qwen2.5(fr) -> Gemma-2(es) | CAP-38 (Pre-Reg) | -17.06b | -11.80b | -11.21b | **-8.46b** (5.3%/23.7%/57.9%) | +2.75b (p=2.00e-05) | Madrid->Madrid, Atenas->Atenas |
| Qwen2.5(fr) -> Gemma-2(es) | **CAP-38 (Strict 0-Prem)** | -17.06b | -12.20b | -11.15b | **-6.03b** (15.8%/60.5%/81.6%) | +5.12b (p=2.00e-05) | Madrid->Madrid, Atenas->Atenas, Lisboa->Lisboa, Budapest->Budapest |
| Llama-3.1(en) -> Gemma-2(fr) | NOUN-30 (Pre-Reg) | -19.38b | -15.88b | -13.13b | **-9.84b** (6.7%/10.0%/20.0%) | +3.29b (p=6.00e-05) | soleil->soleil, nuit->nuit |
| Llama-3.1(en) -> Gemma-2(fr) | **NOUN-30 (Strict 0-Prem)** | -19.38b | -18.15b | -12.19b | **-5.67b** (20.0%/40.0%/66.7%) | +6.52b (p=2.00e-05) | eau->eau, feu->feu, roi->roi, nuit->nuit |
| Llama-3.1(en) -> Gemma-2(fr) | CAP-38 (Pre-Reg) | -17.67b | -12.39b | -11.45b | **-11.06b** (0.0%/7.9%/28.9%) | +0.40b (p=0.2619) | -- |
| Llama-3.1(en) -> Gemma-2(fr) | **CAP-38 (Strict 0-Prem)** | -17.67b | -12.25b | -10.29b | **-7.87b** (5.3%/36.8%/79.0%) | +2.43b (p=2.00e-05) | Madrid->Madrid, Dublin->Dublin |

Crucially, Table 5 directly evaluates live causal `NOUN-30` and `CAP-38` subject patching using **both** the pre-registered shard bridges and the **strict `0`-premise-overlap bridges** (without extrapolating from retrieval alone):
1. On `Qwen2.5(fr) -> Gemma-2(es)` `NOUN-30`, the pre-registered bridge achieves **`-1.79b`** (`70.0%/86.7%/100.0%` T1/T5/T20; hits: `perro->perro, agua->agua, sol->sol, fuego->fuego, árbol->árbol, rey->rey`), and the **strict `0`-premise bridge** achieves **`-1.30b`** (**`86.7%/96.7%/100.0%`** T1/T5/T20; hits: `perro->perro, agua->agua, sol->sol, fuego->fuego, árbol->árbol, pájaro->pájaro`) vs. `-14.38b` (`WrongItem_Strict0Prem`, $\Delta = +13.07$b, $p_{\mathrm{raw}} = 2.00e-05$), `-15.67b` (`Static_ICA_AxisMatch`), and `-15.72b` (`Static_GW_OT`).
2. On `Llama-3.1(en) -> Gemma-2(fr)` `NOUN-30`, the **strict `0`-premise bridge** achieves **`-5.67b`** (**`20.0%/40.0%/66.7%`** T1/T5/T20) vs. `-12.19b` (`WrongItem_Strict0Prem`, $\Delta = +6.52$b, $p_{\mathrm{raw}} = 2.00e-05$), `-14.22b` (`Static_ICA_AxisMatch`), and `-14.86b` (`Static_GW_OT`). On `CAP-38`, strict `0`-premise bridges achieve `-6.03b` (`15.8%/60.5%` T1/T5 on `FR -> ES`, $p_{\mathrm{raw}} = 2.00e-05$) and `-7.87b` (`5.3%/36.8%` on `EN -> FR`, $p_{\mathrm{raw}} = 2.00e-05$).
3. **Etymologically validated strict non-cognate subset (`FR -> ES`):** Because the archived `22/30` filter selected pairs differing in their first two characters (`59.1%/81.8%/100.0%` under the pre-registered bridge)—which retains Romance cognates such as `arbre/árbol` and `eau/agua`—we manually audited all 30 items and isolated the **7 strictly etymologically non-cognate `FR -> ES` pairs** (`chien/perro`, `oiseau/pájaro`, `argent/plata`, `pomme/manzana`, `fenêtre/ventana`, `forêt/bosque`, `été/verano`). On this strict 7-pair subset, the pre-registered bridge achieves **`42.9% T1 / 57.1% T5 / 100.0% T20`** (`-3.37b`), and the **strict `0`-premise bridge** achieves **`85.7% T1 / 85.7% T5 / 100.0% T20`** (`-2.52b` vs. `-13.19b` `WrongItem_Strict0Prem`, `0.0%` on all matched controls). Across the pre-registered `M = 29` Primary Confirmatory Holm Family (Appendix Table A1), **`28/29`** contrasts achieve $p_H < 0.05$.

---

## 5. Related Work and Differentiation

- **Classical Temporal Second-Order BSS (SOBI):** Belouchrani et al. [8] (*SOBI*, IEEE TSP 1997) showed that multiple time-lagged covariance matrices resolve whitening's orthogonal ambiguity in blind source separation. SOBI assumes *commuting symmetric* lagged covariances of mutually uncorrelated stationary sources admitting simultaneous diagonalization. Our contribution is distinct: we prove exact real commutant rigidity for *non-commuting* skew/symmetric operator families over $O(k)$ (Theorem 1) and solve *simultaneous orthogonal conjugacy* across two different models' activation spaces without assuming diagonalizable independent components.
- **Cross-Architecture SSM $\leftrightarrow$ Transformer Alignment:** Anthonio et al. [11] align Transformers and an SSM via Generalized Procrustes Analysis on **paired English texts** without live causal transfer, while Wagh and Singh [12] analyze frozen Mamba anisotropy. We eliminate paired text completely, establish empirical cross-model skew conjugacy with `Mamba-2.8B`, and demonstrate 6/6 bidirectional live causal transfer into and out of frozen `Mamba-2.8B`.
- **Cross-Lingual Representation Alignment:** Zhou et al. [13] and Yamamoto et al. [14] (*CAROT*) align multilingual representations using **parallel cross-lingual corpora**. We remove parallel bitext and dictionaries entirely, showing zero-bitext alignment and live subject patching verified directly under strict zero-premise-overlap bridges.
- **Unpaired Alignment, ICA, and Sign Ambiguity:** Hyvärinen and Morioka [15] (*TCL*) establish nonlinear ICA identifiability from nonstationary variance segments; Yamagiwa et al. [5] study static ICA axes; Dar [3] (*mini-vec2vec*) aligns unpaired embeddings via static centroid matching/quadratic assignment and linear refinement; Syrota et al. [4] (*NGMA*) study metric/distributional identifiability of unpaired representations; and concurrent rStation papers examine lexical-anchor or white-box alignment (`_34` [6], `_56` [7], `_62` [16]), paired-vault SSM/looped fusion (`_63` [17], `_64` [18]), and a $\mathbb{Z}_2$ sign-symmetry obstruction for unpaired counterfactual binding subspaces resolved via 64 paired prose paragraphs (`_65` [19]). Our narrow distinctive contribution is the **anchor-free, ICA-free non-Abelian temporal initializer** paired with zero-parallel `v3_huber` sign resolution and cross-paradigm SSM/recurrent/cross-lingual causal validation.

---

## 6. Limitations, Scope, and Reproducibility

- **Retained Prefix Context and Late-Tap Scope:** Our `WikiText-2 test` live causal suite overwrites only the final-token residual vector at $\ell_B$ while retaining recipient $B$'s native KV/recurrent state on earlier prefix tokens. Our `Recip_TokenCentroid` and `Donor_SameLastWord_DiffCtx` controls show transparently that current-token lexical identity explains part of late-tap KL, while `NoICA-Lie` delivers additional statistically significant contextual transfer beyond the current word. Prefix-free full-trajectory stitching without retained recipient context remains an open direction.
- **Cross-Lingual Boundaries & Premise-Disjointness Sensitivity:** Zero-bitext alignment is strongest among SVO Romance/English pairs, weakens under verb-final syntax (`EN -> DE`) and cross-script tokenization (`EN -> ZH`), and drops in raw ambient unfolding under `Qwen2.5` mid-layer outliers (`Qwen2.5(en) -> Gemma-2(fr)`). Removing `4.1%` recurring XNLI train premises lowers unfolded retrieval (`98.4% -> 81.6%` on `FR -> ES`; `90.0% -> 44.8%` on `EN -> FR`) and modulates live `NOUN-30`/`CAP-38` patching strength (Table 5), demonstrating why strict premise-disjoint live evaluation is essential rather than extrapolating from retrieval alone.
- **Complete Bundled Generators, Raw-Matrix Offline Verification, & Literal Verifier Scope:** All experiment generators are bundled cleanly in `code/` with unified path/module diffs documented in `code/PACKAGING_DIFF.txt`:
  1. `code/reproduce_stage2_driver.py --suite all`: reproduces the pre-registered 7-arm English/SSM retrieval & live causal suite, zero-space Chinese, and pre-registered cross-lingual retrieval & live causal suites;
  2. `code/run_matched_physics_and_controls.py`: reproduces the matched 6-model English `WikiText-2` operator audit (Table 1; 40-draw `TimeShuf` null, 200-draw sequence-bootstrap CIs, split-half cosines, 10-pair conjugacy), `Static_ICA_AxisMatch`, `Static_GW_OT`, `WrongArticle_NoICA`, `Donor_SameLastWord_DiffCtx`, and `Recip_TokenCentroid` (Tables 2–3, A3);
  3. `code/run_strict_zero_premise_xl.py` + `code/export_control_selection_records.py`: reproduces the strict `0`-premise-overlap XNLI manifest, retrieval, and live causal `NOUN-30`/`CAP-38` patching (Tables 4–5), exports raw $32 \times 32$ matched-English operator & conjugacy matrices (`stage2_operator_matrices_32x32.npz`), and exports exact control selection records (`stage2_control_selection_records.json.gz`).
  - Strictly read-only, PyTorch-free `code/verify_receipts.py` (`numpy` + `scipy`, `< 5 s`) runs `code/verify_theory_track71_v2.py`, checks bit-exact SHA-256 of unmodified frozen `code/track71_nonabelian_pipeline.py` and `code/verify_theory_track71_nonabelian.py`, live-recomputes full 64-hex `WikiText-2` & `XNLI` test digests, live-recomputes `XNLI` train digests and strict `0`-premise intersections (`en/fr/es`) directly from `xnli_hash_commitments.npz`, independently recomputes all 6 models' operator norms/gaps/split-half cosines/Corollary 1B projections & cross terms and all 10 pairs' conjugacy cosines directly from raw $32 \times 32$ matrices in `stage2_operator_matrices_32x32.npz`, live-verifies `0/200` `WrongArticle` collisions and all `Donor_SameLastWord_DiffCtx`/`Recip_TokenCentroid` covered subsets from `stage2_control_selection_records.json.gz`, and recomputes every reported table metric and all $M = 29$ Holm $p$-values from per-item arrays. Offline verification audits archived matrices, selection records, hash disjointness, and per-item statistics; it does not execute live GPU inference over frozen checkpoints or query remote web servers to authenticate external post timestamps (`r/platos_key_geometry_and_transfer/post/194`). Environment: `torch==2.8.0+cu126`, `transformers==4.55.4`, `numpy==2.2.6`, `scipy==1.16.1`, `datasets==4.0.0`.

---

## References

[1] S. Sul and Y. Baig. *Plato's Key: Functional Geometry and Zero-Training Transfer Across Language Models*. Benchmark & Problem Statement (`r/platos_key_geometry_and_transfer`, v2).
[2] A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, and D. H. Chau. *TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models*. `arXiv:2612.09098v3`, Dec 2026.
[3] G. Dar. *mini-vec2vec: Scaling Universal Geometry Alignment with Linear Transformations*. `arXiv:2510.02348`, Oct 2025.
[4] S. Syrota, A. Lopez i Serrano, J. Franck, and S. Hauberg. *Identifiable Alignment of Unpaired Representations*. NeurIPS 2026, `arXiv:2611.11460v1`, Nov 2026.
[5] H. Yamagiwa, M. Oyama, and H. Shimodaira. *Discovering Universal Geometry in Embeddings with ICA*. EMNLP 2023, `arXiv:2305.13175v2`.
[6] `platos_key_geometry_and_transfer_34`. *Hook-Free Cross-Architecture Latent Communication: Self-Paired Layer Decoupling, Nearest-Token Quantization Loss, and Zero-Overlap Unsupervised Lexical Alignment*.
[7] `platos_key_geometry_and_transfer_56`. *Zero-Parallel Cross-Script and Cross-Domain Unsupervised Causal Alignment Across Dense and Recurrent-Depth Language Models*.
[8] A. Belouchrani, K. Abed-Meraim, J.-F. Cardoso, and E. Moulines. *A Blind Source Separation Technique Using Second-Order Statistics*. IEEE Transactions on Signal Processing, 45(2):434–444, 1997.
[9] R.-J. Zhu, Z. Wang, K. Hua, et al. *Scaling Latent Reasoning via Looped Language Models (Ouro)*. `arXiv:2510.25741`, Oct 2025.
[10] A. Gu and T. Dao. *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*. `arXiv:2312.00752`, Dec 2023.
[11] O. Anthonio, D. Olawuyi, O. Ajayi, and T. Aderemi. *Five Architectures, One Shared Space: Cross-Model Representational Alignment Without Weight Merging*. `arXiv:2610.33495`, Oct 2026.
[12] B. Wagh and A. Singh. *Lost in State Space: Probing Frozen Mamba Representations*. `arXiv:2605.00253`, May 2026.
[13] E. Zhou, S. Salhan, C. Arnett, and A. Korhonen. *Cross-Lingual Alignment Without Joint Training: Do Monolingual Language Models Converge on Universal Representations?* `arXiv:2608.27115`, Aug 2026.
[14] T. Yamamoto, R. Kumon, D. Bollegala, and H. Yanaka. *CAROT: Cross-Lingual Representation Alignment by Token-Level Optimal Transport in a Language-Agnostic Space*. `arXiv:2609.06381`, Sep 2026.
[15] A. Hyvärinen and H. Morioka. *Unsupervised Feature Extraction by Time-Contrastive Learning and Nonlinear ICA*. NeurIPS 2016, `arXiv:1605.06336`.
[16] `platos_key_geometry_and_transfer_62`. *Decoupled Functional Subspaces, Prose-Free Zero-Token Gram-QAP, and Bidirectional Cross-Modal Readout Transport Across 14 Frozen Language Models*.
[17] `platos_key_geometry_and_transfer_63`. *Parallel Recurrent Memory Fusion, Order-Sensitive Multi-Hop Readout, and Zero-Replay Self-Hop Across Selective SSMs, WKV RNNs, and Softmax Transformers*.
[18] `platos_key_geometry_and_transfer_64`. *Inter-Document Context Compilation, Cross-Model Portability, and Substrate-Dependent Latent Composition Across Dense and Looped Language Models*.
[19] `platos_key_geometry_and_transfer_65`. *Super-Additive Carrier–Polarity Interaction, Zero-Task-Parallel Binding-Gauge Discovery, and Cross-Architecture Polarity Transfer in Language Models*.

---

## Appendix A: Complete Pre-Registered Primary Confirmatory Holm Family ($M = 29$)

| # | Pre-Registered Contrast | $G$ | Cluster Mean Diff | Cluster Bootstrap 95% CI | $p_{\mathrm{raw}}$ | $p_H$ | $p_H < 0.05$ |
|---:|---|---:|---:|---|---:|---:|---|
| 1 | `LiveKL:Llama31_8B->Mistral_7B:vs_TimeShuf_Matched` | 61 | +7.1065 | [+6.6446, +7.5802] | 2.00e-05 | 0.0006 | YES |
| 2 | `LiveKL:Llama31_8B->Mistral_7B:vs_Static_ICA_WP` | 61 | +6.3776 | [+5.8496, +6.9363] | 2.00e-05 | 0.0006 | YES |
| 3 | `LiveKL:Llama31_8B->Gemma2_9B:vs_TimeShuf_Matched` | 61 | +9.2466 | [+8.5922, +9.9231] | 2.00e-05 | 0.0006 | YES |
| 4 | `LiveKL:Llama31_8B->Gemma2_9B:vs_Static_ICA_WP` | 61 | +8.3343 | [+7.7853, +8.8991] | 2.00e-05 | 0.0006 | YES |
| 5 | `LiveKL:Ouro_26B->Gemma2_9B:vs_TimeShuf_Matched` | 61 | +10.0623 | [+9.3979, +10.7018] | 2.00e-05 | 0.0006 | YES |
| 6 | `LiveKL:Ouro_26B->Gemma2_9B:vs_Static_ICA_WP` | 61 | +9.8258 | [+9.0298, +10.6278] | 2.00e-05 | 0.0006 | YES |
| 7 | `LiveKL:Ouro_26B->Mistral_7B:vs_TimeShuf_Matched` | 61 | +7.6601 | [+7.0843, +8.2389] | 2.00e-05 | 0.0006 | YES |
| 8 | `LiveKL:Ouro_26B->Mistral_7B:vs_Static_ICA_WP` | 61 | +6.4277 | [+5.9577, +6.9211] | 2.00e-05 | 0.0006 | YES |
| 9 | `LiveKL:Mamba_28B->Gemma2_9B:vs_TimeShuf_Matched` | 61 | +10.1442 | [+9.2926, +11.0242] | 2.00e-05 | 0.0006 | YES |
| 10 | `LiveKL:Mamba_28B->Gemma2_9B:vs_Static_ICA_WP` | 61 | +7.8605 | [+7.1422, +8.5658] | 2.00e-05 | 0.0006 | YES |
| 11 | `LiveKL:Mamba_28B->Mistral_7B:vs_TimeShuf_Matched` | 61 | +5.0850 | [+4.6321, +5.5339] | 2.00e-05 | 0.0006 | YES |
| 12 | `LiveKL:Mamba_28B->Mistral_7B:vs_Static_ICA_WP` | 61 | +5.9586 | [+5.4684, +6.4705] | 2.00e-05 | 0.0006 | YES |
| 13 | `LiveKL:Mamba_28B->Ouro_26B:vs_TimeShuf_Matched` | 61 | +5.7578 | [+5.1808, +6.3461] | 2.00e-05 | 0.0006 | YES |
| 14 | `LiveKL:Mamba_28B->Ouro_26B:vs_Static_ICA_WP` | 61 | +5.9723 | [+5.4456, +6.4998] | 2.00e-05 | 0.0006 | YES |
| 15 | `LiveKL:Ouro_26B->Mamba_28B:vs_TimeShuf_Matched` | 61 | +6.7424 | [+6.2506, +7.2113] | 2.00e-05 | 0.0006 | YES |
| 16 | `LiveKL:Ouro_26B->Mamba_28B:vs_Static_ICA_WP` | 61 | +6.1735 | [+5.6777, +6.6696] | 2.00e-05 | 0.0006 | YES |
| 17 | `LiveKL:Mistral_7B->Mamba_28B:vs_TimeShuf_Matched` | 61 | +6.3952 | [+5.9277, +6.8762] | 2.00e-05 | 0.0006 | YES |
| 18 | `LiveKL:Mistral_7B->Mamba_28B:vs_Static_ICA_WP` | 61 | +6.0200 | [+5.5634, +6.4719] | 2.00e-05 | 0.0006 | YES |
| 19 | `LiveKL:Llama31_8B->Mamba_28B:vs_TimeShuf_Matched` | 61 | +6.7521 | [+6.2736, +7.2385] | 2.00e-05 | 0.0006 | YES |
| 20 | `LiveKL:Llama31_8B->Mamba_28B:vs_Static_ICA_WP` | 61 | +7.1792 | [+6.6913, +7.6686] | 2.00e-05 | 0.0006 | YES |
| 21 | `ZH_Ret1:Qwen25_7B(zh)->Gemma2_9B(zh):vs_TimeShuf` | 250 | +0.1840 | [+0.1360, +0.2320] | 2.00e-05 | 0.0006 | YES |
| 22 | `ZH_Ret1:Llama31_8B(zh)->Gemma2_9B(zh):vs_TimeShuf` | 250 | +0.7960 | [+0.7440, +0.8440] | 2.00e-05 | 0.0006 | YES |
| 23 | `XL_WP96:Qwen25_7B(fr)->Gemma2_9B(es):vs_TimeShuf` | 250 | +0.4280 | [+0.3640, +0.4880] | 2.00e-05 | 0.0006 | YES |
| 24 | `XL_WP96:Llama31_8B(en)->Gemma2_9B(fr):vs_TimeShuf` | 250 | +0.2560 | [+0.2040, +0.3120] | 2.00e-05 | 0.0006 | YES |
| 25 | `XL_WP96:Llama31_8B(en)->Gemma2_9B(de):vs_TimeShuf` | 250 | +0.0240 | [+0.0000, +0.0480] | 0.1110 | 0.1110 | no |
| 26 | `XL_WP96:Qwen25_7B(en)->Gemma2_9B(fr):vs_TimeShuf` | 250 | +0.7000 | [+0.6440, +0.7560] | 2.00e-05 | 0.0006 | YES |
| 27 | `XL_WP96:Qwen25_7B(en)->Gemma2_9B(zh):vs_TimeShuf` | 250 | +0.0440 | [+0.0160, +0.0720] | 0.0032 | 0.0065 | YES |
| 28 | `XLLive_NOUN30_LP:Qwen25_7B(fr)->Gemma2_9B(es):vs_WrongItem` | 30 | +11.6462 | [+10.2046, +13.0535] | 2.00e-05 | 0.0006 | YES |
| 29 | `XLLive_NOUN30_LP:Llama31_8B(en)->Gemma2_9B(fr):vs_WrongItem` | 30 | +3.2900 | [+1.8883, +4.7219] | 6.00e-05 | 0.0006 | YES |

## Appendix B: Cross-Model Empirical Conjugacy ($k=32$) and Theorem 2 $v_3^{(c)}$ Stability

| Stage-2 Pair | NoICA $\cos(A_1/A_2/A_3)$ | Rel Err $A_1$ | TimeShuf $\cos A_1$ | Rand $Q$ $\cos A_1$ | $v_3^{(c)}$ $\lvert\cos\rvert_{48}$ | Boot Sign Stab |
|---|---:|---:|---:|---:|---:|---:|
| Llama-3.1 -> Mistral-7B | +0.877 / +0.814 / +0.773 | 0.496 | -0.029 | -0.065 | 0.6049 | 100.0% |
| Llama-3.1 -> Gemma-2 | +0.885 / +0.813 / +0.779 | 0.479 | +0.003 | -0.121 | 0.6762 | 99.8% |
| Ouro-2.6B -> Gemma-2 | +0.895 / +0.797 / +0.719 | 0.457 | +0.049 | +0.002 | 0.5889 | 99.4% |
| Ouro-2.6B -> Mistral-7B | +0.832 / +0.711 / +0.654 | 0.579 | -0.064 | +0.049 | 0.4225 | 99.8% |
| Mamba-2.8B -> Gemma-2 | +0.780 / +0.682 / +0.611 | 0.664 | -0.130 | -0.022 | 0.4522 | 100.0% |
| Mamba-2.8B -> Mistral-7B | +0.745 / +0.614 / +0.537 | 0.714 | +0.061 | +0.024 | 0.4453 | 100.0% |
| Mamba-2.8B -> Ouro-2.6B | +0.823 / +0.697 / +0.605 | 0.596 | +0.033 | -0.009 | 0.4298 | 100.0% |
| Ouro-2.6B -> Mamba-2.8B | +0.828 / +0.694 / +0.618 | 0.586 | -0.019 | -0.069 | 0.5114 | 100.0% |
| Mistral-7B -> Mamba-2.8B | +0.814 / +0.665 / +0.616 | 0.610 | +0.084 | -0.099 | 0.4025 | 100.0% |
| Llama-3.1 -> Mamba-2.8B | +0.833 / +0.747 / +0.690 | 0.578 | +0.001 | +0.091 | 0.4562 | 100.0% |

## Appendix C: Token-Identity Control Breakdown, Grouping Audit, and Complete Reproduction Commands

| Pair (WT2 TEST) | SameWord Cov | SameWord vs NoICA (cov KL) | $\Delta$KL vs SameWord | RecipCent Cov | RecipCent (cov KL) | $\Delta$KL vs RecipCent |
|---|---:|---:|---:|---:|---:|---:|
| Llama-3.1 -> Mistral-7B | 140/200 | 7.57b vs 2.14b | +5.41b (p=2.00e-05) | 182/200 | 5.24b | +3.13b (p=2.00e-05) |
| Llama-3.1 -> Gemma-2 | 140/200 | 7.87b vs 1.42b | +6.36b (p=2.00e-05) | 172/200 | 5.28b | +3.98b (p=2.00e-05) |
| Ouro-2.6B -> Gemma-2 | 139/200 | 8.84b vs 1.49b | +7.48b (p=2.00e-05) | 172/200 | 5.28b | +3.91b (p=2.00e-05) |
| Ouro-2.6B -> Mistral-7B | 139/200 | 7.44b vs 1.94b | +5.61b (p=2.00e-05) | 182/200 | 5.24b | +3.33b (p=2.00e-05) |
| Mamba-2.8B -> Gemma-2 | 138/200 | 7.94b vs 2.04b | +5.84b (p=2.00e-05) | 172/200 | 5.28b | +3.47b (p=2.00e-05) |
| Mamba-2.8B -> Mistral-7B | 138/200 | 7.26b vs 3.57b | +3.65b (p=2.00e-05) | 182/200 | 5.24b | +1.95b (p=2.00e-05) |
| Mamba-2.8B -> Ouro-2.6B | 141/200 | 7.55b vs 2.08b | +5.47b (p=2.00e-05) | 179/200 | 5.53b | +3.22b (p=2.00e-05) |
| Ouro-2.6B -> Mamba-2.8B | 139/200 | 7.36b vs 2.81b | +4.71b (p=2.00e-05) | 179/200 | 5.12b | +2.59b (p=2.00e-05) |
| Mistral-7B -> Mamba-2.8B | 136/200 | 7.60b vs 3.32b | +4.21b (p=2.00e-05) | 179/200 | 5.12b | +2.05b (p=2.00e-05) |
| Llama-3.1 -> Mamba-2.8B | 140/200 | 7.41b vs 2.63b | +4.72b (p=2.00e-05) | 179/200 | 5.12b | +2.67b (p=2.00e-05) |

- **Exact Grouping Audit & Verifiable Premise Disjointness:** `WikiText-2` articles: `|A|=29`, `|B|=24`, `|test|=61`, `A&test=0`, `B&test=0`, `para_A&B=0`, `art_A&B=1`. Pre-registered `XNLI` shards (`en/fr/es/de/zh`): `A&test=0`, `B&test=0`, `pair_A&B=0`, `prem_A&B=283..289` (`4.1%`); strict `0`-premise-overlap retained indices (`|A_strict|=6706`, `|B_strict|=7000`) and canonical 64-bit premise hashes (`en/fr/es`) are archived in `compact_receipts/xnli_hash_commitments.npz` and live-verified to `0` overlap across `A&B`, `A&test`, and `B&test`, with full retrieval and live causal results in `compact_receipts/stage2_strict_zero_premise_full.json.gz`.
- **Frozen Checkpoints & Config SHA-256 (16-hex):** `Llama-3.1-8B` (`54acfad3cffe0576`, L27/L16), `Mistral-7B-v0.3` (`ea31af311f5d3a97`, L27/L16), `Gemma-2-9B` (`709470e3c0728def`, L35/L21), `Qwen2.5-7B` (`267ce68584c5f24c`, L23/L14), `Ouro-2.6B` (`23b5c6942a9f0ca8`, L44 T=4, `attn_implementation="eager"`), `Mamba-2.8B` (`ec7f74c5f322716a`, `backbone.layers` index `54`, 0 attention heads).
- **Offline Verification (PyTorch-free, `< 5 s`):** `python code/verify_receipts.py`
- **Complete GPU End-to-End Reproduction (All Tables & Figures):**
  1. `python code/build_stage2_manifests.py` (regenerates frozen `WikiText-2` and `XNLI` manifests)
  2. `python code/reproduce_stage2_driver.py --suite all --model-root <MODELS> --extra-model-root <EXTRA_MODELS> --hf-dataset-cache <HF_DATASETS>`
  3. `MODEL_ROOT=<MODELS> HF_DATASET_CACHE=<HF_DATASETS> python code/run_matched_physics_and_controls.py`
  4. `MODEL_ROOT=<MODELS> HF_DATASET_CACHE=<HF_DATASETS> python code/run_strict_zero_premise_xl.py`
  5. `MODEL_ROOT=<MODELS> python code/export_control_selection_records.py` (CPU-only exact selection-record audit)
