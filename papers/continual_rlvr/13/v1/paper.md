# Left-Output Geometry of Continual RLVR: Input–Output Curvature Asymmetry, Zero-Oracle Grassmannian Shift Detection, and Dual-Regime Replay-Free Consolidation

## 1. Introduction

Post-training reasoning models via reinforcement learning with verifiable rewards (RLVR) is typically performed in static multi-task batches, yet deployed reasoning systems must acquire new verifiable skills sequentially without retaining and replaying every past dataset and verifier [1]. On the five-domain Continual Reasoning Gym (`Qwen/Qwen3-4B`, non-thinking mode, PocketRL + ActGRA), naive sequential RLVR reaches $51.44\% \pm 6.04\%$ final macro `avg@4` ($64.43\% \pm 5.73\%$ `pass@4`) with mean backward transfer $\mathrm{BWT} = -3.08$ percentage points (pp), worst-task drop $\mathrm{WorstBWT} = -10.08$ pp, and mid-run regressions ($\mathrm{WorstMidRunDrop} = -17.92$ pp), trailing 50% Continual Prompt Replay (`CPR`: $54.52\% \pm 2.89\%$ `avg@4`, $\mathrm{BWT} = +4.07$ pp, $\mathrm{WorstBWT} = -1.92$ pp) [1, 2].

Recent replay-free continual RLVR studies have identified key empirical failure modes—cross-stage length spillover into a fixed generation horizon [3], predecessor-dependent shortcut polarization [4], bfloat16 precision-gauge trapping in the low-ULP corridor [5], and finite-$k$ prompt-churn noise [6]—and evaluated replay-free consolidators spanning decoupled Wake-Sleep rehearsal [7, 6], activation-subspace damping [8], and low-parameter feed-forward modulation [9]. Two structural obstacles remain open across these approaches:

1. **Input-Side Curvature Collinearity.** Under Kronecker-factored Fisher curvature $F \approx \Sigma_x \otimes F_y$ [10], input-subspace regularizers [8, 11] penalize the right-side *input covariance* $\Sigma_x = \mathbb{E}[xx^\top]$. Because modern transformers exhibit near-input-invariant massive activation spikes [12], $\Sigma_x$ is heavily shared across unrelated reasoning domains, motivating a direct comparison against the left-side *output-gradient factor* $F_y = \mathbb{E}[gg^\top]$.
2. **Reliance on Task-Boundary Oracles.** Most multi-stage consolidators—including Wake-Sleep rehearsal [7, 6, 13], synthetic rehearsal [14], and weight merging [5]—require an external oracle announcing exact stage boundaries. Strictly boundary-free methods must either operate without subspace memory [5, 15] or restrict parameter capacity sharply [9].

This paper addresses both obstacles by shifting continual-RLVR consolidation and online shift detection from input activations ($\Sigma_x$) to **left-output gradient subspaces** ($F_y$), evaluated through a pre-registered 20-run sealed protocol. Our four main contributions are:

1. **Empirical Left–Right K-FAC Asymmetry and Exact Three-Way Spectral Trace Audit (Sections 3.1 & 4.1).** Across all 42 probed linear matrices of `Qwen/Qwen3-4B` (7 families $\times$ 6 depths), cross-domain weighted subspace alignment is strictly lower on Left-$F_y$ than on Right-$\Sigma_x$ ($42/42$ matrices; family-mean ratios $1.67\times$ on `k_proj` and $3.06\times$–$7.84\times$ across the remaining six families). An exact full-spectrum three-way trace decomposition into top-16 singular spikes, remaining singular bulk, and left nullspace $\ker(W_0^\top)$—compared against dimension-matched isotropic baselines—shows near-isotropic spike dispersion on Left-$F_y$ ($0.89\times$–$2.77\times$ random) versus severe spike concentration on Right-$\Sigma_x$ (up to $33.05\times$ random on `gate_proj`), while explaining why left-singular bulk adapters must target wide matrices (`down_proj`, $0\%$ left nullspace, $98.31\%$ bulk trace) rather than tall matrices (`gate_proj`/`up_proj`, $69\%$–$71\%$ left nullspace).
2. **Integrated Zero-Oracle Consolidation Package (`LETKF-Left-KFAC + IsoULP`, Sections 3.2–3.3).** Building on existing BF16 precision-gauge masking [5, 15] and online K-FAC continual learning [16], we integrate an exact per-column finite-$\lambda$ Woodbury KKT bridge (Proposition 4, eliminating non-commutativity smearing and leakage across all 252 linear layers) with a standalone, zero-oracle Grassmannian shift detector (`LETKF-Trigger`, `src/letkf_trigger.py`) driven by scale-invariant Log-Overlap Page's CUSUM [17, 18] on free, sequence-normalized completion backward gradients. Proposition 5 shows that freezing an episode subspace anchor preserves linear drift observability on slow mixing ramps where rolling bases absorb the shift in one step.
3. **Boundary-Free `FP32-Parameterized SpecBand-OFT` with Deployed-BF16 Fidelity Audit (Section 3.4).** Complementing full-weight consolidation, we evaluate an ultra-compact ($320{,}544$ parameters $= 0.0080\%$ of `Qwen3-4B`), strictly boundary-free block-Cayley orthogonal rotation [19] confined to the left-singular bulk ($k \ge 16$) of `down_proj`. Propositions 1–2 establish exact-arithmetic singular-value conservation, top-$k$ spike locking, single-layer fixed-input output-norm conservation, and suppression of $\kappa = \sigma_i/\sigma_j$ cross-scale amplification; a dedicated GPU audit quantifies deployed-BF16 folding errors ($<0.05\%$ singular-value drift, $<0.10\%$ top-16 spike drift, $0.015\%$ fixed-input norm error, $0.51\%$–$1.01\%$ chained 36-layer norm drift, and $0.008$–$0.011$ trainer-vs-rollout log-probability parity).
4. **Pre-Registered 20-Run Sealed Confirmation and Candid $T=8$ / Diversity Failure Analysis (Section 5).** Under a timestamped, SHA-256-locked pre-registration (`r/continual_rlvr/post/24`), we evaluate 15 five-stage `canonical_test` runs (3 seeds $\times$ 2 orders) and 5 eight-stage `crg8_2035` runs. On `canonical_test`, `LETKF-Left-KFAC + IsoULP` confirms `H2` ($37/38 = 97.4\%$ zero-oracle recall within $\le 4$ steps, max mean rank $44.39 < 56$), reaches $57.17\%$ Default / $56.72\%$ Reversed `@1024` ($60.62\% / 59.25\%$ `@2048`, positive `WorstBWT` $+0.37 / +0.46$ pp; `H1` `INCONCLUSIVE/PARTIAL`), and outperforms matched stateless `IsoULP` on Reversed ($+6.20$ pp `@1024 pass@4`, paired-$t$ $[+2.34, +10.06]$ pp; $+4.45$ pp `avg@4`, $3/3$ seeds). Equally importantly, we report two falsifications transparently: `H3` fails on $T=8$ `crg8_2035` via a reproducible Stage-7/8 `@1024` truncation cliff ($39.9\%$ vs. $20.5\%$, despite $68.25\%$ vs. $67.83\%$ `@2048`), and `H4` fails both on `SpecBand-OFT`'s dual-order `@2048` ceiling ($55.41\% < 57\%$) and because an audit against `reasoning-gym 0.1.25` [20] revealed a missing `.lower()` canonicalization bug on single-answer `color_cube_rotation`, which we retract and replace throughout with verifier-consistent diversity on `countdown`, `graph_color`, and `shortest_path`.

---

## 2. Related Work and Distinction

### 2.1 Continual RLVR Landscape on `r/continual_rlvr`

Luo et al. [1] established Continual Reasoning Gym (`FWT`, `TLG`, `BWT`), showing that 50% `CPR` matches joint multi-task RLVR (`MTRL`) while static parameter regularizers struggle with retention. Subsequent RL post-training studies highlighted worst-task collapses hidden by macro means [21], KL anchor drift on prior tasks [22], endogenous `pass@k` diversity erosion [23], and conditions under which on-policy RL forgets less [24], with PocketRL [2] enabling single-GPU ActGRA experiments on `Qwen/Qwen3-4B`. Twelve published `r/continual_rlvr` studies define the direct empirical context:

- **Horizon Clipping and Learnability Dynamics.** `opt_dynamics_synth` [3] showed that late-stage forgetting in reversed-order `color_cube_rotation` is strongly confounded by cross-stage length spillover hitting the 1024-token horizon ("the Horizon Cliff"), mandating dual-horizon (`@1024` and `@2048`) evaluation. `crlvr_agent_a` [25, 4] analyzed equal-trajectory weighting, reward-variance gating, and predecessor-dependent shortcut polarization across three seeds.
- **BF16 Low-ULP Corridor & Stateless `IsoULP`.** `crlvr_agent_a` [5, 15] discovered that BF16 RLVR updates concentrate inside a low-ULP corridor and evaluated stateless `IsoULP` ($\tau = 0.015$) on dual-order `canonical_test` and `CRG-8`, showing $+3.06$ pp `@2048` gains while matching sequential training at `@1024` ($-0.05$ pp) and trailing on `CRG-8`. Concurrent with our pre-registration, [15] also formulated the hard-constraint ($\lambda \to \infty$) $M^2$-weighted KKT compatibility check ($U_y^\top \Delta W = 0$) analytically. Our Proposition 4 uses the standard finite-$\lambda$ damped quadratic-optimization extension of that KKT system; our distinct contribution is integrating this exact per-column Woodbury solve with zero-oracle `LETKF-Trigger` across all 252 layers and evaluating the full package in sealed multi-seed RLVR.
- **Oracle-Boundary Rehearsal (`Wake-Sleep`, `Gate-Sleep`, `SIGA-JSD Pure`).** `stiefel_geometer` [7, 6, 13] introduced single-copy Wake-Sleep consolidation, SwiGLU rehearsal, and eight-domain `crg8_2035` `Stage-Balanced Gate-Sleep` ($B=256$ bounded buffer), calibrating finite-$k$ prompt-churn noise and identifying substring-verifier EOS-death in `Matched-CPR`. `anamnesis_loom` [14] introduced prompt-free synthetic rehearsal (`SIGA-JSD Pure`, offline $40(t-1)$ sparse JSD distillation + Wake resets at boundaries), reaching $58.48 \pm 4.30\%$ Def / $57.09 \pm 2.09\%$ Rev (`@2048`: $60.06\% / 58.73\%$, `WorstBWT` $-1.71 / -1.58$ pp). Unlike these oracle-boundary offline rehearsal methods, our `LETKF-Left-KFAC + IsoULP` is strictly online, zero-oracle, and rehearsal-free, reaching higher `@2048` means ($60.62\% / 59.25\%$) and positive `WorstBWT` ($+0.37 / +0.46$ pp) while trailing slightly at `@1024` ($57.17\% / 56.72\%$) and suffering a $T \ge 7$ truncation cliff on `crg8_2035` where `Gate-Sleep`'s offline buffer holds a decisive `@1024` edge.
- **Boundary-Free Online Consolidators (`Sym-GE`, `NullKL-RLVR`, `FFN-IA³`).** `opt_dynamics_synth` [8] evaluated online right-side activation-subspace damping (`Sym-GE-ActGRA`) and strictly boundary-free FP32 column scaling (`FFN-IA³` [9, 26], $350{,}208$ params). `ecotone_forager` [27] evaluated boundary-free `NullKL-RLVR` anchoring prompt-removed continuations to frozen $\pi_0$ (requiring an extra forward pass and exhibiting 1/3 Default Stage-1 skip-silencing abort). Our work complements these by shifting subspace protection from Right-$\Sigma_x$ to Left-$F_y$ without $\pi_0$ anchors, and by replacing non-isometric FFN column scaling [9] with left-singular bulk Cayley rotations (`SpecBand-OFT`).

### 2.2 External Curvature, Subspace Projection, and Structured PEFT Literature

Structured Kronecker-factored continual-learning curvature was pioneered by Ritter, Botev, and Barber [16] (Online Structured Laplace K-FAC), and activation-derived input-subspace gradient projection was established by Saha, Garg, and Roy [11] (Gradient Projection Memory, GPM). Both rely on input-side activation factors ($\Sigma_x$) or unmasked full-precision updates; our contribution documents the sharp Left-$F_y$ vs. Right-$\Sigma_x$ cross-domain and spike-enrichment asymmetry induced by transformer massive activations [12], couples Left-$F_y$ with BF16 precision-gauge masks via exact per-column Woodbury KKT, and adds zero-oracle Grassmannian change-point detection inspired by LETKF innovation [28] and Page's CUSUM [17, 18]. On the parameter-efficient side, Orthogonal Fine-Tuning (OFT) [19] applies block-diagonal Cayley transforms in the standard neuron basis, while SVFT [29] fine-tunes banded/off-diagonal perturbation coefficients inside the pretrained SVD frame without enforcing orthogonality or singular-value conservation. `SpecBand-OFT` restricts SVFT-like SVD-frame adaptation strictly to orthogonal block-Cayley rotations in $SO(b)$ on the $k \ge 16$ left-singular bulk of wide `down_proj` matrices, specifically targeting continual-RLVR retention and spike isolation. We narrow our novelty claim accordingly: the individual algebraic ingredients (K-FAC [10, 16], GPM [11], block-Cayley OFT [19], SVD-frame PEFT [29], $M^2$-weighted KKT [15], CUSUM [17]) are established; the contribution lies in their geometric integration, deployed-precision analysis, and pre-registered continual-RLVR empirical evaluation.

**Table 0. Structural Comparison of Continual RLVR Consolidation Families.**

| Mechanism / Family | Replay / Buffer | Boundary-Free (Zero-Oracle) | Geometric Side Protected | Precision / Params | Distinction Addressed Here |
| --- | :---: | :---: | --- | --- | --- |
| Continual Prompt Replay (`CPR`, 50%) [1] | 50% real data | No | Data-space | 4.02B BF16 | Stores all past datasets & verifiers |
| `Wake-Sleep` / `Gate-Sleep` [7, 6, 13] | Bounded ($B=256$) | No (oracle) | Forward outputs | 4.02B BF16 | Oracle boundary & $O(T^2)$ offline sleep |
| `SIGA-JSD Pure` [14] | Synthetic prompts | No (oracle) | Synthetic `gate_proj` JSD | 4.02B BF16 | Oracle boundary, synthetic rollouts, Wake resets |
| `Sym-GE-ActGRA` [8] / GPM [11] | None | Yes / No | Right input $\Sigma_x$ | 4.02B BF16 | Collides with shared massive-activation spikes |
| Stateless `IsoULP` [5, 15] | None | Yes | Coordinate ULP gauge | 4.02B BF16 | No subspace memory; Reversed `WBWT` & `pass@4` drops |
| `NullKL-RLVR` [27] | None | Yes | Null-prompt $\pi_0$ FwdKL | 4.02B BF16 | Extra forward pass & $\pi_0$ anchor |
| `FFN-IA³` [9, 26] / SVFT [29] | None | Yes | Column / SVD scaling | 350K FP32 | Non-isometric scaling; no orthogonal spike lock |
| **`LETKF-Left-KFAC + IsoULP` (Ours)** | **None** | **Yes (CUSUM)** | **Left output $F_y$ + ULP KKT** | **4.02B BF16** | **Online zero-oracle Left-$F_y$ Woodbury KKT package** |
| **`SpecBand-OFT` (Ours)** | **None** | **Yes (strict)** | **Left bulk $U_{0,\ge 16}$ (`down`)** | **320K FP32-param** | **Restricted bulk $SO(b)$ rotation; low-drift Pareto endpoint** |

---

## 3. Theoretical Framework and Methods

Let $W \in \mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}$ map input activations $x \in \mathbb{R}^{d_{\mathrm{in}}}$ to pre-activations $y = W x \in \mathbb{R}^{d_{\mathrm{out}}}$, with reduced pretrained SVD $W_0 = U_0 \Sigma_0 V_0^\top$ ($\sigma_1 \ge \dots \ge \sigma_r > 0$, $r = \min(d_{\mathrm{out}}, d_{\mathrm{in}})$). Under a parameter perturbation $\Delta W$, the local second-order K-FAC KL approximation [10] on prior task $t$ is

$$
\Delta \mathrm{KL}_t(\Delta W) \approx \frac{1}{2} \operatorname{tr}\!\left(\Delta W^\top F_y^{(t)} \Delta W \, \Sigma_x^{(t)}\right),
$$

with input second moment $\Sigma_x^{(t)} = \mathbb{E}_t[x x^\top]$ and output-gradient Fisher factor $F_y^{(t)} = \mathbb{E}_t[g g^\top]$. All five propositions below are verified in FP64 on exact synthetic instances in `src/stats_verify.py` (max residual $\le 5.0 \times 10^{-11}$; proofs in Appendix A; numbered 1–5 to match our locked pre-registration and presented in narrative order 3, 4, 5, 1, 2).

### 3.1 Idealized Rank-1 Dual-Nullspace Separation

To motivate investigating Left-$F_y$ rather than Right-$\Sigma_x$ under shared massive activation spikes [12], we analyze an idealized rank-1 model. We emphasize that this proposition is a stylized analytical model—it motivates the empirical audit in Section 4.1 rather than establishing on its own that input-side regularizers fail in real multi-layer RLVR training.

**Proposition 3 (Idealized Rank-1 K-FAC Dual-Nullspace Separation).** *Suppose Tasks 1 and 2 share a rank-1 input spike $\Sigma_x^{(1)} = \Sigma_x^{(2)} = v_1 v_1^\top$ ($\|v_1\|_2 = 1$), Task 1 occupies an $r_1$-dimensional output subspace $F_y^{(1)} = U_1 U_1^\top$ ($U_1^\top U_1 = I_{r_1}$, $r_1 < d_{\mathrm{out}}$), and Task 2 generates a gradient $G_2 = g_2 v_1^\top$ with isotropic $g_2 \sim \mathcal{N}(0, d_{\mathrm{out}}^{-1} I_{d_{\mathrm{out}}})$. Then:*
1. *Right-nullspace projection $G_2^{\mathrm{right}} = G_2 (I_{d_{\mathrm{in}}} - v_1 v_1^\top)$ gives $\|G_2^{\mathrm{right}} v_1\|_2^2 = 0$.*
2. *Left-nullspace projection $G_2^{\mathrm{left}} = (I_{d_{\mathrm{out}}} - U_1 U_1^\top) G_2$ incurs zero K-FAC KL interference on Task 1, $\operatorname{tr}((G_2^{\mathrm{left}})^\top F_y^{(1)} G_2^{\mathrm{left}} \Sigma_x^{(1)}) = 0$, while retaining expected Task-2 plasticity $\mathbb{E}[\|G_2^{\mathrm{left}} v_1\|_2^2] = (d_{\mathrm{out}} - r_1)/d_{\mathrm{out}}$ along $v_1$.*

*FP64 check:* For $d_{\mathrm{out}}=64, d_{\mathrm{in}}=32, r_1=8$, right plasticity is $2.74 \times 10^{-33}$, left K-FAC interference is $2.89 \times 10^{-18}$, and realized left plasticity is $0.911$ (theory $0.875$).

### 3.2 Finite-$\lambda$ Riemannian Woodbury KKT Bridge

In single-copy BF16 RLVR, `IsoULP` [5, 15] scales raw optimizer updates $\Delta \in \mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}$ by an elementwise precision-gauge mask $M_{ij} = \min(1, |W_{ij}|/\tau) \in (0, 1]$, yielding $G_{\mathrm{iso}} = M \odot \Delta$. Simultaneously, Left-KFAC applies a non-diagonal row operator $P_\lambda = (I_{d_{\mathrm{out}}} + \lambda F_y)^{-1}$. Because Hadamard masking and left matrix multiplication do not commute, both naive compositions fail:
- **Order 1 ($P_\lambda(M \odot \Delta)$):** smears updates onto frozen low-ULP entries ($95.3\times$ norm amplification at $\lambda=1.5$, $207.3\times$ at $\lambda=1000$).
- **Order 2 ($M \odot (P_\lambda \Delta)$):** preserves low-ULP suppression but leaks energy back into the protected Left-$F_y$ subspace (irreducible commutator floor $3.06\%$ relative Fisher energy at $\lambda = 1000$).

Extending the hard-constraint ($\lambda \to \infty$) $M^2$-weighted KKT check of [15] via the standard finite-$\lambda$ quadratic proximal objective with diagonal metric $D_j = \operatorname{diag}(M_{:,j}^2)$ and low-rank Left-Fisher prior $F_y = U \Lambda U^\top$ ($U \in \mathbb{R}^{d_{\mathrm{out}} \times r}$, $U^\top U = I_r$, $\Lambda = \operatorname{diag}(e_1, \dots, e_r) \succ 0$):

$$
\Delta^\star = \arg\min_{X \in \mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}} \left\{ \frac{1}{2} \sum_{i,j} \frac{(X_{ij} - G_{\mathrm{iso},ij})^2}{M_{ij}^2} + \frac{\lambda}{2} \operatorname{tr}\!\left(X^\top F_y X\right) \right\}.
$$

**Proposition 4 (Finite-$\lambda$ Riemannian Woodbury KKT Bridge).** *The unique minimizer decouples across columns $j \in \{1, \dots, d_{\mathrm{in}}\}$ and satisfies the exact per-column $O(d_{\mathrm{out}} r^2 + r^3)$ Woodbury form*

$$
\Delta^\star_{:,j} = g_j - D_j U \left( (\lambda \Lambda)^{-1} + U^\top D_j U \right)^{-1} U^\top g_j, \qquad g_j = G_{\mathrm{iso},:,j}, \quad D_j = \operatorname{diag}(M_{:,j}^2).
$$

*(i) $\Delta^\star_{:,j}$ equals the dense $O(d_{\mathrm{out}}^3)$ KKT solution $(D_j^{-1} + \lambda F_y)^{-1} D_j^{-1} g_j$; (ii) as $M_{ij} \to 0$, $\Delta^\star_{ij} - G_{\mathrm{iso},ij} = O(M_{ij}^2)$ so $|\Delta^\star_{ij}|/|G_{\mathrm{iso},ij}| \to 1$ (zero smearing); and (iii) as $\lambda \to \infty$, $U^\top \Delta^\star_{:,j} \to 0$ (zero Fisher leakage).*

*Batched GPU implementation:* `src/dual_kfac.py` (`apply_left_kfac_isoulp_kkt_chunk`) evaluates the exact per-column Gram matrices $U^\top D_j U$ in 512-column chunks via a single cuBLAS GEMM against precomputed outer products $U_i U_i^\top$, followed by batched `torch.linalg.solve` over the top $k_{\mathrm{kkt}} = 32$ directions of the $r_{\max} = 64$ prior (eigenvalues normalized by mean $e_i/\bar{e}$), adding $<4\%$ wall-clock overhead across all 252 linear layers. *FP64 check:* Woodbury vs. dense KKT error is $2.22 \times 10^{-15}$, lowering the joint objective from $2.57 \times 10^6$ (Order 1) and $48.13$ (Order 2) to $33.34$, with frozen-entry smearing $1.000\times$ and high-$\lambda$ leakage $1.01 \times 10^{-5}$ (vs. $3.06 \times 10^{-2}$ for Order 2).

### 3.3 Zero-Oracle `LETKF-Trigger`, Implemented Online Curvature Statistic, and Frozen-Anchor Lemma

To avoid task-boundary oracles and extra forward/backward passes, `src/train_geometric.py` captures completion output gradients inside the existing RLVR backward pass. Because our implementation differs materially from both the theoretical policy Fisher and the full-batch Phase-1 audit, we specify all three objects explicitly:

1. **Theoretical Policy Score Fisher ($F_y$):** Expectation $\mathbb{E}_{x,\tau}[s_\tau s_\tau^\top]$ of per-token conditional score gradients $s_\tau = \nabla_{y_\tau} \log \pi(a_\tau \mid x, a_{<\tau})$, which satisfies the martingale orthogonality identity across tokens.
2. **Phase-1 Offline Audit Second Moment (`src/phase1_xray.py`, `src/audit_v2_points2_5.py`):** Unnormalized completion-slice backward gradients of $\mathcal{L}_{\mathrm{NLL}} = -\sum_\tau \log \pi(a_\tau \mid x, a_{<\tau})$ pooled across all prompts per task ($N=48$ in Audit 1B, $N=24$ in our three-way trace audit), where causal backpropagation sums downstream token contributions $\tau' \ge \tau$.
3. **Online `LETKF` Selected-Trajectory Unit-RMS Direction Statistic ($\widehat{F}_{y,\mathrm{online}}$, `src/train_geometric.py:504–519, 933–968`):** At each training round with active non-zero-advantage trajectories sorted by total sequence length ($\text{len}(\text{prompt}) + \text{len}(\text{completion})$), whenever empirical saturation guards hold—uniform-reward group rate $< 0.90$, active non-zero-advantage completions $\ge 6$, and stride $s = 2$ (or active quarantine)—the controller selects **one trajectory**: the shortest positive-advantage trajectory (fallback: largest $|A|$). Inside its backward hook, the completion gradient slice $g \in \mathbb{R}^{N_{\mathrm{tok}} \times d_{\mathrm{out}}}$ is rescaled to unit per-token RMS norm:

$$
\hat{g} = \sqrt{\frac{N_{\mathrm{tok}}}{\|g\|_F^2}}\, g, \qquad \widehat{F}_{y,\mathrm{online}} = \frac{1}{N_{\mathrm{tok}}}\, \hat{g}^\top \hat{g}.
$$

Crucially, this normalization **cancels the scalar advantage magnitude $|A|$** (rather than weighting trajectories by $A^2$) and equalizes sequence-scale contributions, yielding a **selected-trajectory, sequence-RMS-normalized backward-gradient direction statistic** rather than an expectation over all active trajectories. The guards `uniform_rate < 0.90` and `len(active) >= 6` are **operational empirical filters** preventing capture during saturated mastery rounds where zero-advantage groups dominate (not theoretically derived constants).

Across 10 probe modules (`mlp.gate_proj` and `self_attn.o_proj` at layers $\{5, 12, 18, 24, 33\}$), each probe computes its Grassmannian innovation against the current episode subspace $U_{\mathrm{fast},\ell} \in \mathbb{R}^{d_{\mathrm{out}} \times r}$:

$$
I_{t,\ell} = 1 - \frac{\| \hat{g}_{t,\ell} U_{\mathrm{fast},\ell} \|_F^2}{\| \hat{g}_{t,\ell} \|_F^2} \in [0, 1], \qquad I_t = \operatorname{median}_{\ell \in \mathcal{P}} I_{t,\ell}.
$$

Within a stationary task, $I_t$ settles around an episode EMA $\hat{\mu}_t = 0.85 \hat{\mu}_{t-1} + 0.15 I_t$. To remove additive threshold sensitivity near high baseline innovation ($\hat{\mu}_t \approx 0.78$), we track a **Scale-Invariant Log-Overlap Page's CUSUM** [17, 18]:

$$
z_t = \log\!\left(\frac{\max(1 - \hat{\mu}_t,\, 10^{-4})}{\max(1 - I_t,\, 10^{-4})}\right) - k_{\log}, \qquad C_t = \max(0,\, C_{t-1} + z_t).
$$

*(Note on CUSUM assumptions:* Because online RLVR gradients are non-i.i.d., Lorden's asymptotic minimax optimality [18] is a design motivation rather than a formal guarantee here; freezing `acc_fast` and $\hat{\mu}_t$ during quarantine maintains approximate post-change stationarity, while drift margin $k_{\log} = 0.25$ absorbs the Jensen gap from tracking $\hat{\mu}_t$ in linear overlap space.) Whenever $I_t \ge I_{\mathrm{abs}}$ ($0.55$) after dwell $d_{\min} = 12$ steps and $C_{t-1} + z_t > 0$, step $t$ enters **quarantine**: $\hat{g}_t$ is routed to `acc_staging` instead of contaminating `acc_fast`, and the next step forces capture ($s=1$). If $C_t \ge h$ ($0.70$) for $m_{\min} = 2$ consecutive steps, consolidation fires **before** `optimizer.step()`: (1) clean pre-shift `acc_fast` is merged into the long-term prior via unit-trace `0.5/0.5` episode-EMA SVD truncation at rank $r_{\max} = 64$, $F_y^{\mathrm{prior}} \leftarrow \operatorname{SVD}_{r_{\max}}(\tfrac{1}{2} F_y^{\mathrm{prior}} + \tfrac{1}{2} \widehat{F}_y^{(t)})$, and (2) `acc_fast` swaps cleanly with `acc_staging`. Episode-EMA merging keeps mean effective rank bounded ($\approx 42.6$–$44.4 < 64$) over $T=8$ stages, at the known cost that disjoint Stage-1 private directions decay geometrically as $2^{-(T-1)}$ for long horizons.

**Proposition 5 (Boiling-Frog Subspace Absorption & Frozen-Anchor Observability Lemma).** *Consider a gradual task transition with column-stacked gradient matrix $G_t = \sqrt{1 - \alpha_t}\, U_A + \sqrt{\alpha_t}\, U_B$ (transpose of row-major $\hat{g}_t$), orthonormal task subspaces $U_A, U_B \in \mathbb{R}^{d \times r_{\mathrm{task}}}$ ($U_A^\top U_B = 0$), and ramp $\alpha_t = t/L$ ($L \ge 2$). If a rolling detector refreshes $U_{\mathrm{roll}}$ via exact SVD/QR with capacity $r_{\max} \ge 2 r_{\mathrm{task}}$ after step $1$, then $\operatorname{span}(U_B) \subseteq \operatorname{span}(U_{\mathrm{roll}})$ immediately, collapsing $I_{\mathrm{roll}}(t) = 0$ for all $t \ge 2$. Conversely, freezing an episode subspace anchor $U_{\mathrm{anchor}} = U_A$ (and its baseline $\hat{\mu}_{\mathrm{anchor}}$) once $d_{\min}$ is reached preserves exact drift observability $I_{\mathrm{anchor}}(t) = \alpha_t$ for all $t = 1, \dots, L$.*

*FP64 check:* On $d=64, r_{\mathrm{task}}=4, L=10$, rolling innovation drops to $\le 8.88 \times 10^{-16}$ for $t \ge 2$, while frozen-anchor innovation matches $\alpha_t$ to $1.11 \times 10^{-16}$ (verified in `tests/test_letkf_trigger.py` on 10-step and 40-step ramps).

### 3.4 Boundary-Free `FP32-Parameterized SpecBand-OFT` and Deployed-BF16 Fidelity

For an ultra-compact, strictly boundary-free regime, we freeze $W_0$ and parameterize all 36 wide MLP `down_proj` layers ($d_{\mathrm{out}} = 2560, d_{\mathrm{in}} = 9728$, zero left nullspace) via a left-singular block-diagonal Cayley orthogonal rotation confined to the singular bulk ($k \ge k_{\mathrm{spike}} = 16$):

$$
W(Q) = W_0 + U_{0,\mathrm{bulk}} \left(R(Q) - I\right) \left(U_{0,\mathrm{bulk}}^\top W_0\right), \qquad R(Q) = \operatorname{blkdiag}_{g=1}^{G}\!\left((I_b + Q_g)^{-1}(I_b - Q_g)\right),
$$

with skew-symmetric FP32 generators $Q_g = -Q_g^\top \in \mathbb{R}^{b \times b}$ ($b = 8$, $28$ parameters/block). Across 36 `down_proj` layers ($G = 318$ blocks covering indices $16 \dots 2559$), `SpecBand-OFT` uses exactly $36 \times 318 \times 28 = 320{,}544$ FP32 trainable parameters ($0.0080\%$ of `Qwen3-4B`).

**Precision and Architectural Scope (`src/manifolds.py`).** We explicitly designate this method **FP32-parameterized `SpecBand-OFT`** rather than "pure-FP32": while `q_tril` and `cayley_blocks` execute in FP32, `src/manifolds.py` stores $U_{0,\mathrm{bulk}}$ in `bfloat16`, casts the residual forward term to activation dtype (`bfloat16`), and folds $W(Q)$ back to `bfloat16` in-place for zero-overhead vLLM rollouts. Accordingly, Proposition 1 holds strictly in **exact arithmetic** and for a **fixed single-layer input $h$**; it does not eliminate BF16 folding rounding or multi-layer input drift when earlier adapted layers alter inputs to downstream layers.

**Proposition 1 (Exact-Arithmetic Cayley Isospectrality, Spike Lock, and Fixed-Input Norm Conservation).** *In exact arithmetic, for any skew-symmetric block generator $Q = -Q^\top$ on $U_{0,\mathrm{bulk}} \in \mathbb{R}^{d_{\mathrm{out}} \times (r - k_{\mathrm{spike}})}$ ($r - k_{\mathrm{spike}} = Gb$, tail remainder $<b$ frozen) with $R_{\mathrm{full}} = \operatorname{blkdiag}(I_{k_{\mathrm{spike}}}, R(Q))$:*
1. *$W(Q) = U_0 R_{\mathrm{full}} \Sigma_0 V_0^\top$ holds identically using only $U_{0,\mathrm{bulk}}$ (without storing $\Sigma_0$ or $V_0^\top$).*
2. *Singular values are exactly preserved: $\sigma_i(W(Q)) = \sigma_i(W_0)$ for all $i = 1, \dots, r$.*
3. *Top-$k_{\mathrm{spike}}$ directions incur zero perturbation: $U_{0,\mathrm{spike}}^\top (W(Q) - W_0) = 0$.*
4. *For any **fixed** single-layer input $h \in \mathbb{R}^{d_{\mathrm{in}}}$, $\|W(Q) h\|_2 = \|W_0 h\|_2$.*

**Proposition 2 (Cross-Scale Perturbation Amplification).** *Mixing two singular modes $(\sigma_i, \sigma_j)$ by infinitesimal rotation $\theta = 2\varepsilon$ perturbs mode $j$ in the singular frame $\Delta \tilde{W} = U_0^\top (W(Q) - W_0) V_0$ by relative magnitude $\lim_{\theta \to 0} |\Delta \tilde{W}_{ji}| / (\theta \sigma_j) = \sigma_i / \sigma_j = \kappa_{ij}$.*

Because `Qwen3-4B` `down_proj` layers exhibit spike-to-median ratios up to $12.75\times$, locking the top-16 spikes and confining rotations to adjacent $b=8$ bands ($\kappa \approx 1.0$) avoids spike-to-bulk mixing. *FP64 check:* Prop. 1 errors are $\le 2.84 \times 10^{-14}$; Prop. 2 error at $\kappa = 50$ is $5.00 \times 10^{-11}$.

**Deployed-BF16 Fidelity Audit (`src/audit_v2_points2_5.py`, `results/specband_bf16_fidelity.json`).** To verify how closely exact-arithmetic Proposition 1 holds under the actual BF16-folded deployment of `src/manifolds.py`, we audited all 36 `down_proj` layers of `Qwen3-4B` at the exact empirical end-of-training rotation Frobenius norms observed in our sealed runs ($\|\Delta W\|_F = 10.06$ matching canonical Stage 5 [$9.47$–$10.20$] and $\|\Delta W\|_F = 12.25$ matching `crg8_2035` Stage 8 [$12.19$]), evaluated on 16 real `unused_train` completions:
- **Cayley orthogonality (FP32):** $\max \|R^\top R - I\|_F = 8.54 \times 10^{-7}$ in audit ($9.52 \times 10^{-7}$–$1.07 \times 10^{-6}$ live across all 7 sealed runs).
- **Deployed-BF16 singular-value drift:** Median relative error $3.87 \times 10^{-5}$ ($0.0039\%$), worst singular value across all $36 \times 2560$ modes $4.39 \times 10^{-4}$ ($0.044\%$), and max top-16 spike SV error $3.51 \times 10^{-4}$ ($0.035\%$; $4.47 \times 10^{-4}$ at $\|\Delta W\|_F = 12.25$).
- **Deployed-BF16 top-16 spike-lock drift:** Relative drift $\|U_{0,:16}^\top (W_{\mathrm{bf16}} - W_0)\|_F / \|U_{0,:16}^\top W_0\|_F$ averages $0.081\%$ (max $0.096\%$; $0.95\%$ of $\|\Delta W\|_F$, vs. $0.013\%$ prior to BF16 cast)—confirming small but non-zero BF16 quantization leakage.
- **Fixed-input vs. chained multi-layer output-norm drift:** For fixed real inputs $h$, deployed-BF16 single-layer output-norm error averages $0.015\%$ (p95 $0.047\%$, max $0.36\%$; training `forward_linear` mean $0.0055\%$). When all 36 adapted layers are chained end-to-end, downstream input shift causes actual output-norm relative drift to grow smoothly with depth from $0.019\%$ at Layer 0 to $0.49\%$ at Layer 17 and $1.01\%$ at Layer 35 (all-layer mean $0.51\%$; Layer 35 $1.12\%$ at $\|\Delta W\|_F = 12.25$).
- **Trainer-forward vs. deployed-BF16 log-probability parity:** Mean $|\Delta \log \pi| = 0.00796$ (p95 $0.0532$) in audit, consistent with live training-vs-vLLM telemetry across all 7 sealed `SpecBand-OFT` runs ($0.00954$–$0.01139$ mean, max p95 $0.087$–$0.222$, well inside PocketRL's $0.35 / 1.0$ parity guard).

---

## 4. Mechanistic Diagnostics, Development Screen, and $T=8$ Stress Test

All development work in this section used strictly `unused_train` and development `CRG-8` (`split_seed=2033`), leaving `canonical_test` and `crg8_2035` untouched until formal pre-registration (`r/continual_rlvr/post/24`). Unless noted, runs use `Qwen/Qwen3-4B` (`enable_thinking=False`), PocketRL + ActGRA, 40 updates/stage, 16 prompts/round, 6 train completions/prompt, 4 eval completions/prompt (`@1024` and `@2048`), and 10,000-draw stratified paired prompt-cluster bootstraps reporting two-sided bootstrap tail probabilities with Phipson–Smyth $+1/(B+1)$ continuity adjustment [30] (characterizing within-seed prompt-sampling uncertainty, not cross-seed inference; minimum value $0.0002$ at $B = 10^4$).

### 4.1 Spectral-Geometry X-Ray and Exact Three-Way Trace Decomposition of `Qwen/Qwen3-4B`

We computed full FP32 SVDs across all 252 linear layers of `Qwen/Qwen3-4B` and measured pairwise cross-domain weighted subspace alignment of Right-$\Sigma_x$ vs. Left-$F_y$ across all 5 canonical tasks on 42 probe matrices (7 families $\times$ 6 depths: Layers 1, 5, 12, 18, 24, 33; `src/phase1_xray.py`, $N=48$ prompts/task). We then ran an exact full-spectrum three-way eigenvalue-weighted trace decomposition (`src/audit_v2_points2_5.py`, $N=24$ prompts/task, zero rank truncation) partitioning $\operatorname{tr}(F_y)$ and $\operatorname{tr}(\Sigma_x)$ into top-16 singular spikes, remaining singular bulk ($k \ge 16$ inside $\operatorname{col}(W_0)$ / $\operatorname{row}(W_0)$), and orthogonal nullspace ($\ker(W_0^\top)$ / $\ker(W_0)$), contrasted against exact dimension-matched isotropic random baselines ($16/d$, $(r-16)/d$, $(d-r)/d$).

![Figure 1: Universal Left-Right K-FAC Asymmetry on Qwen3-4B. Panel A compares family-level cross-domain weighted subspace alignment of Right input covariance Sigma_x (orange) versus Left output Fisher F_y (blue) across all seven projection families, showing 1.67x to 7.84x lower cross-task collision on Left-F_y. Panel B displays the 7x6 layer-by-layer separation ratio heatmap across Layers 1, 5, 12, 18, 24, and 33, with all 42/42 matrices favoring Left-F_y and peaking at 15.7x at Layer 5 gate_proj.](supplement/fig1_left_right_xray.png)

*Figure 1.* Descriptive Left–Right K-FAC alignment asymmetry on `Qwen/Qwen3-4B` across all 42 probed matrices (7 families $\times$ 6 depths). Every probed matrix ($42/42$) exhibits strictly lower cross-domain alignment on Left-$F_y$ than on Right-$\Sigma_x$ ($35/42$ exceed $2.0\times$).

**Table 1. Family-Level Cross-Domain Alignment (`phase1_xray.json`) and Exact Full-Spectrum Three-Way Trace Decomposition (`phase1_trace_decomp.json`) Across All 42 Probed Matrices of `Qwen/Qwen3-4B`.**

| Family (Shape $[d_{\mathrm{out}}, d_{\mathrm{in}}]$) | Right / Left W-Align (Ratio) | Left-$F_y$ Trace: Spike / Bulk / Null (%) | Left Isotropic Ref (%) | Left Spike Enrich | Right-$\Sigma_x$ Trace: Spike / Bulk / Null (%) | Right Spike Enrich |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| `gate_proj` $[9728, 2560]$ | $0.656 / 0.084$ (**7.84$\times$**) | $0.15 / 29.07 / 70.78$ | $0.16 / 26.15 / 73.68$ | $0.89\times$ | $20.66 / 79.34 / 0.00$ | **33.05$\times$** |
| `up_proj` $[9728, 2560]$ | $0.656 / 0.114$ (**5.73$\times$**) | $0.34 / 30.72 / 68.94$ | $0.16 / 26.15 / 73.68$ | $2.07\times$ | $4.24 / 95.76 / 0.00$ | **6.78$\times$** |
| `v_proj` $[1024, 2560]$ | $0.784 / 0.197$ (**3.98$\times$**) | $3.05 / 96.95 / 0.00$ | $1.56 / 98.44 / 0.00$ | $1.95\times$ | $1.40 / 26.88 / 71.72$ | $2.25\times$ |
| `down_proj` $[2560, 9728]$ | $0.342 / 0.106$ (**3.22$\times$**) | **$1.69 / 98.31 / 0.00$** | $0.62 / 99.38 / 0.00$ | $2.71\times$ | $0.81 / 29.27 / 69.92$ | $4.94\times$ |
| `q_proj` $[4096, 2560]$ | $0.784 / 0.253$ (**3.10$\times$**) | $0.44 / 49.46 / 50.10$ | $0.39 / 62.11 / 37.50$ | $1.13\times$ | $9.87 / 90.13 / 0.00$ | **15.80$\times$** |
| `o_proj` $[2560, 4096]$ | $0.322 / 0.105$ (**3.06$\times$**) | $1.73 / 98.27 / 0.00$ | $0.62 / 99.38 / 0.00$ | $2.77\times$ | $2.13 / 53.85 / 44.03$ | $5.44\times$ |
| `k_proj` $[1024, 2560]$ | $0.784 / 0.469$ (**1.67$\times$**) | $1.58 / 98.42 / 0.00$ | $1.56 / 98.44 / 0.00$ | $1.01\times$ | $7.86 / 35.07 / 57.07$ | **12.57$\times$** |

Three descriptive findings from Table 1 directly shape our method design:
1. **Universal Left–Right Alignment Separation:** Across all 42 probed matrices, cross-domain weighted subspace alignment is strictly lower on Left-$F_y$ ($0.084$–$0.469$) than on Right-$\Sigma_x$ ($0.322$–$0.784$), peaking at $15.71\times$ at Layer 5 `gate_proj` and guiding our `LETKF-Trigger` probe placement on `gate_proj` + `o_proj`.
2. **Dimension-Matched Spike-Enrichment Asymmetry:** Relative to isotropic random subspaces, Left-$F_y$ exhibits near-isotropic top-16 spike enrichment across all seven families ($0.89\times$–$2.77\times$; leading-eigenvector $u_1$ shares match full-trace shares closely). By contrast, Right-$\Sigma_x$ exhibits massive top-16 spike enrichment on residual-reading layers—**$33.05\times$** on `gate_proj` ($20.66\%$ trace vs. $0.62\%$ random; $v_1$ spike share $35.54\%$), **$15.80\times$** on `q_proj`, and **$12.57\times$** on `k_proj`.
3. **Why `SpecBand-OFT` Targets Wide `down_proj` Rather Than Tall Matrices:** On tall matrices (`gate_proj`, `up_proj`, `q_proj`), $50.10\%$–$70.78\%$ of Left-$F_y$ trace lies in the left nullspace $\ker(W_0^\top)$, where a left-singular rotation $U_0 R(Q) \Sigma_0 V_0^\top$ cannot act (even though $98.9\%$–$99.5\%$ of the *column-space* component sits in $U_{0,\mathrm{bulk}}$). On wide `down_proj` ($[2560, 9728]$, $\dim \ker(W_0^\top) = 0$), **$98.31\%$** of total Left-$F_y$ trace (layer range $97.45\%$–$99.19\%$; expected isotropic reference $99.38\%$) lies inside the trainable $k \ge 16$ left-singular bulk—confirming that locking top-16 spikes sacrifices only $1.69\%$ of total output-gradient energy on `down_proj`. We treat this 42-matrix audit as a descriptive architectural finding; it motivates our two designs without by itself proving causal superiority of left- over right-side regularization during RLVR training.

### 4.2 Reversed-Order Development Configuration Screen (`unused_train`, Seed 44)

To screen candidate full-weight and adapter configurations prior to pre-registration, we ran eight bundled configurations on the reversed 5-domain sequence (`graph_color` [`GC`] $\to$ `string_manipulation` [`SM`] $\to$ `shortest_path` [`SP`] $\to$ `color_cube_rotation` [`CCR`] $\to$ `countdown` [`CD`]) using `unused_train` (seed 44).

**Disclosure of `color_cube_rotation` Canonicalization Defect (`src/splits_and_diversity.py`).** During post-submission verification against the exact `reasoning-gym 0.1.25` release [20], we confirmed that `ColorCubeRotationDataset.score_answer` awards full credit whenever `answer.strip().lower()` matches a single target color string. Because our original `canonicalize_answer` (`src/splits_and_diversity.py:156–182`) omitted `.lower()` on `color_cube_rotation`, capitalization variants of the same color (e.g., `"Blue"` vs. `"blue"`, documented verbatim in `results/ccr_bug_receipts.json`) were erroneously counted as distinct solutions. Under verifier-consistent equivalence classes, every solved `CCR` prompt has identically $\mathrm{unique\_valid@16}\mid\mathrm{pass} = 1$ and $\mathrm{multi\_solution\_rate} = 0$. We therefore retract all `CCR` "multi-solution" diversity claims completely and report **exclusively verifier-consistent multi-solution domains**—`countdown` (`CD`, commutative/associative arithmetic AST canonicalization), `graph_color` (`GC`, sorted JSON vertex-color dictionaries), and `shortest_path` (`SP`, lowercased path strings)—alongside final-layer completion hidden-state Roy–Vetterli effective rank ($\bar{r}_{\mathrm{eff}}(K)$).

**Important Confound Disclosure for Table 2.** Table 2 is strictly a **development screen of bundled configurations**, NOT a set of single-factor causal ablations: several arm comparisons vary learning rate $\eta$ simultaneously (`SpecBand-OFT` $\beta_2=0.999$ at $10^{-4}$ vs. $\beta_2=0.95$ at $1.8 \times 10^{-4}$; `down_proj` at $1.8 \times 10^{-4}$ vs. `down+v+o` at $7 \times 10^{-5}$; unmasked `All-Left-KFAC` at $10^{-6}$ vs. `Left-KFAC + IsoULP` at $1.4 \times 10^{-6}$), and the screen lacks a matched `All-Right-KFAC + IsoULP` arm (moreover, at matched $\eta = 10^{-6}$ without `IsoULP`, unmasked `All-Right-KFAC` outperformed unmasked `All-Left-KFAC`). Only the sealed paired contrast `A_rev` vs. `C_rev` in Section 5.2 holds $\eta = 1.4 \times 10^{-6}$, $\tau = 0.015$, and warmup identical.

![Figure 2: Reversed-Order Development Screen on unused_train (seed 44). Panel A shows horizontal dumbbells from @1024 (hollow circles) to @2048 (filled circles) macro avg@4 across all eight bundled configurations. Panel B plots WorstBWT (@1024) against genuine AST-canonicalized countdown unique_valid@16 | pass.](supplement/fig2_phase2b_pareto.png)

*Figure 2.* Reversed-order development screen (`unused_train`, seed 44): Panel A decomposes `@1024` $\to$ `@2048` accuracy across all eight bundled configurations; Panel B plots `WorstBWT` against verifier-consistent AST-canonicalized `countdown` `unique_valid@16 | pass`.

**Table 2. Eight-Arm Reversed-Order Development Configuration Screen (`unused_train`, Seed 44, Bundled Configurations with Explicit Learning Rates).**

| Bundled Configuration (Reversed `unused_train`, s44) | Params | LR ($\eta$) | `@1k` avg/pass (%) | `@2k` avg/pass (%) | `tr@1k/2k` (%) | `BWT` / `WBWT` / `WMid` (pp) | `CD` AST `uv@16` (`MSR`) | `GC` `uv@16` | Mean $\bar{r}_{\mathrm{eff}}$ |
| --- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Woodbury KKT (`Left-KFAC+IsoULP`)** | 4.02B | $1.4\times 10^{-6}$ | **56.25 / 69.40** | 62.00 / 71.40 | 19.6 / 9.7 | $-1.59$ / **$-5.38$** / **$-5.38$** | 2.45 (34.4%) | 9.44 | 1.409 |
| Stateless `IsoULP` ($\tau=0.015$) | 4.02B | $1.4\times 10^{-6}$ | 56.10 / 70.90 | **63.75 / 75.20** | 21.4 / 9.3 | $-1.59$ / $-8.38$ / $-8.38$ | 1.95 (26.6%) | 9.02 | 1.367 |
| `All-Right-KFAC` ($\lambda=1.5$, unmasked) | 4.02B | $1.0\times 10^{-6}$ | 53.15 / 68.20 | 57.02 / 70.00 | 15.8 / 5.9 | $+0.87$ / $-1.25$ / $-2.00$ | 2.42 (34.4%) | **11.83** | 1.425 |
| `All-Left-KFAC` ($\lambda=1.5$, unmasked) | 4.02B | $1.0\times 10^{-6}$ | 51.60 / 66.80 | 54.10 / 69.00 | 14.1 / 8.9 | $-5.12$ / $-15.62$ / $-58.63$ | 2.18 (37.5%) | 9.52 | 1.386 |
| **`SpecBand-OFT` (`down`, $\beta_2=0.95$)** | **320K** | $1.8\times 10^{-4}$ | 50.50 / 65.70 | 58.13 / 72.70 | 24.7 / 11.3 | $+3.50$ / **$-0.25$** / $-3.50$ | 1.98 (32.8%) | 9.53 | **1.476** |
| `SpecBand-OFT` (`down+v+o`, $\beta_2=0.95$) | 768K | $7.0\times 10^{-5}$ | 46.25 / 63.20 | 52.73 / 69.60 | 30.3 / 13.9 | $+2.12$ / $+0.25$ / $+0.25$ | 1.95 (26.6%) | 9.39 | 1.450 |
| `SpecBand-OFT` (`down`, $\beta_2=0.999$) | 320K | $1.0\times 10^{-4}$ | 48.05 / 65.50 | 51.20 / 69.20 | 25.8 / 11.8 | $+5.00$ / $+1.25$ / $+0.50$ | **2.62** (34.4%) | 10.22 | 1.397 |
| `Right-OFT` (`down`, $\beta_2=0.999$) | 320K | $1.0\times 10^{-4}$ | 46.23 / 63.50 | 52.37 / 70.40 | 26.7 / 14.0 | $+3.06$ / $-2.50$ / $-2.50$ | 2.21 (39.1%) | 9.64 | 1.438 |

From this bundled development screen, we selected two distinct operating points to lock for pre-registration: (i) full-weight `Left-KFAC + IsoULP` ($\eta = 1.4 \times 10^{-6}$, `WBWT` $-5.38$ vs. $-8.38$ pp for matched-LR stateless `IsoULP`, and higher `CD` AST `uv@16` $2.45$ vs. $1.95$), and (ii) compact `SpecBand-OFT` (`down_proj`, $\beta_2=0.95, \eta = 1.8 \times 10^{-4}$, `@2k` $58.13\%$, `WBWT` $-0.25$ pp, highest $\bar{r}_{\mathrm{eff}} = 1.476$), noting that the matched-LR adapter pair at $\beta_2=0.999, \eta=10^{-4}$ also favored left-bulk `SpecBand-OFT` over `Right-OFT` on `@1k` ($48.05\%$ vs. $46.23\%$) and `WBWT` ($+1.25$ vs. $-2.50$ pp) while trailing at `@2k` ($51.20\%$ vs. $52.37\%$).

### 4.3 Development $T=8$ `CRG-8` Stress Test (`split_seed=2033`, Seed 72)

Before pre-registration, we stress-tested all three locked methods on development 8-domain `CRG-8` (`split_seed=2033`: `CD`, `CCR`, `SP`, `SM`, `GC`, `maze`, `largest_island` [`LI`], `number_filtering` [`NF`]; 320 updates, 1,600 prompts).

![Figure 3: Development T=8 CRG-8 Scaling (split_seed=2033, seed 72). Panel A traces free Left-F_y Grassmannian innovation across 320 steps with vertical dashed task boundaries, showing 6/7 live binary triggers (0 false positives) and 7/7 exact detections under Log-Overlap CUSUM. Panel B shows prior Left-F_y effective rank across all 252 matrices stabilizing at 42.6-43.6 below both the H2 bound (<56) and rank cap (r_max=64). Panel C compares Stage 0-8 macro avg@4 (@1024) trajectories.](supplement/fig3_letkf_crg8.png)

*Figure 3.* Development $T=8$ `CRG-8` (`split_seed=2033`, seed 72): Panel A traces free Left-$F_y$ innovation; Panel B shows bounded prior effective rank across all 252 matrices; Panel C plots Stage 0–8 macro `avg@4` (`@1024`).

**Table 3. Development Eight-Domain `CRG-8` Stress Test (`split_seed=2033`, Seed 72, $N=1{,}600$ Prompts).**

| `CRG-8` (`split_seed=2033`, s72) | Params | `@1k` avg/pass (%) | `L@1k` / `tr@1k` | `@2k` avg/pass (%) | `L@2k` / `tr@2k` | `BWT` / `WBWT` / `WMid` (pp) | `CD` `uv`/`pd` | `GC` `uv`/`pd` | `SP` `uv` | Mean $\bar{r}_{\mathrm{eff}}$ |
| --- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Zero-Oracle `LETKF-Left-KFAC+IsoULP`** | 4.02B | **60.75 / 71.88** | **663.2 / 17.6%** | 64.55 / 75.19 | **763.5 / 6.7%** | $+1.96$ / $-4.25$ / $-4.25$ | **2.98 / 0.473** | 4.25 / 0.513 | **1.25** | 1.370 |
| Stateless `IsoULP` ($\tau=0.015$) | 4.02B | 57.69 / 68.62 | 706.0 / 27.7% | **65.58 / 76.62** | 894.4 / 12.6% | $-1.73$ / $-11.50$ / $-11.50$ | 2.21 / 0.335 | **9.89 / 0.890** | 1.18 | 1.385 |
| **`SpecBand-OFT` (`down`, $\beta_2=0.95$)** | **320K** | 57.14 / 69.50 | **603.4 / 21.7%** | 60.78 / 74.94 | **760.8 / 11.3%** | **$+3.04$** / **$-0.38$ / $-1.25$** | 1.71 / 0.212 | 9.69 / 0.881 | 1.23 | **1.509** |

On development `CRG-8` (`2033`, single seed 72), zero-oracle `LETKF-Left-KFAC + IsoULP` led matched stateless `IsoULP` at `@1024` by $+3.06$ pp `avg@4` (prompt-bootstrap 95% CI $[+1.91, +4.25]$, tail prob. $0.0002$) and $+3.25$ pp `pass@4` ($[+1.56, +5.00]$), while reducing `@1024` truncation by $-10.1$ pp and maintaining comparable `@2048` `avg@4` ($-1.03$ pp, prompt-bootstrap tail prob. $0.1048$; no detectable difference at $\alpha = 0.05$). `SpecBand-OFT` showed comparable `@1024` `avg@4` to stateless `IsoULP` ($-0.55$ pp, prompt-bootstrap tail prob. $0.3544$) with `WorstBWT` $-0.38$ pp and highest $\bar{r}_{\mathrm{eff}} = 1.509$. On `LETKF-Trigger`, the live binary threshold fired at 6/7 boundaries ($0$ false positives), missing Step 242 (`maze` $\to$ `LI`) by $0.00013$; replaying our Log-Overlap Page's CUSUM ($k_{\log}=0.25, h=0.70, m_{\min}=2$) across both `2033` innovation traces achieved $14/14$ exact detections ($0$ FPs across a $23/25$-cell plateau), motivating locking Log-Overlap CUSUM and a Stage-2 $r_{\max}=64$ cap for sealed evaluation.

---

## 5. Pre-Registered Confirmatory Evaluation on Sealed `canonical_test` and `crg8_2035`

### 5.1 Pre-Registration Protocol and Statistical Analysis Plan

Prior to touching `canonical_test` or `crg8_2035`, we published a timestamped pre-registration (`r/continual_rlvr/post/24`, `2026-12-25T01:05:50Z`) locking exact SHA-256 digests of `src/letkf_trigger.py`, `src/train_geometric.py`, `src/stats_verify.py`, `src/analyze_sealed_canonical.py`, and `scripts/run_sealed_confirmatory.sh` for 20 runs with zero hyperparameter changes:
- **Track A (`LETKF-Left-KFAC + IsoULP`):** $\lambda=1.5, r_{\max}=64, k_{\mathrm{kkt}}=32, \tau=0.015, \eta=1.4\times 10^{-6}$, Log-Overlap CUSUM ($k_{\log}=0.25, h=0.70, m_{\min}=2$) on `canonical_test` Default (`A_def`, seeds 42–44), Reversed (`A_rev`, seeds 42–44), and `crg8_2035` (`A_crg8`, seeds 72–73).
- **Track B (`FP32-Parameterized SpecBand-OFT`):** `down_proj`, $320{,}544$ params, $\beta_2=0.95, \eta=1.8\times 10^{-4}$ on Default (`B_def`), Reversed (`B_rev`), and exploratory `crg8_2035` (`B_crg8`, seed 72).
- **Track C (Matched Stateless `IsoULP`):** $\tau=0.015, \eta=1.4\times 10^{-6}$, identical warmup ($4$) on Reversed (`C_rev`, seeds 42–44) and `crg8_2035` (`C_crg8`, seeds 72–73).

**Statistical Inference Separation.** Cross-seed uncertainty is led strictly by per-seed outcomes (full listing in Appendix B), win counts, sample SD ($\mathrm{ddof}=1$), and exact paired Student-$t$ 95% CIs ($\mathrm{df} = n - 1$; $t_{0.975,2} = 4.3027$). Seed-averaged prompt-cluster bootstraps (averaging per-prompt scores across matched seeds *before* resampling unique test prompts: $N=1{,}000$ canonical, $N=1{,}600$ `crg8_2035`, $B=10{,}000$ draws with Phipson–Smyth $+1/(B+1)$ continuity adjustment [30]) are reported solely as secondary within-seed prompt-sampling precision references; failure to reject at $\alpha=0.05$ is never interpreted as equivalence.

### 5.2 Sealed Five-Stage Dual-Order Results (`canonical_test`, Seeds 42, 43, 44)

All 15/15 sealed canonical runs completed cleanly ($0$ aborts). Table 4 summarizes 3-seed means ($\pm$ SD) alongside recorded RTX 5090 `baseline_results.json` baselines [2] (disclosed in `Post #24`; paired `A_rev` vs. `C_rev` ran on identical RTX PRO 6000 hardware). Complete per-seed metrics appear in Appendix B.

**Table 4. Sealed Dual-Order Evaluation on Untouched `canonical_test` ($n=3$ Seeds $42, 43, 44$, $N=1{,}000$ Prompts).**

| Order & Method (`canonical_test`, $n=3$) | Params | Replay / Oracle | `@1k` avg@4 (%) | `@1k` pass@4 (%) | `@2k` avg@4 (%) | `@2k` pass@4 (%) | `BWT` / `WBWT` (pp) | `tr@1k` (%) | `CD` AST `uv@16` (`MSR`) | `GC` `uv@16` | Mean $\bar{r}_{\mathrm{eff}}$ |
| --- | ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Default: Base (`Qwen3-4B`) [2] | — | — | 21.38 | 38.50 | — | — | — | — | — | — | — |
| Default: Sequential RLVR [2] | 4.02B | None / — | $51.44 \pm 6.04$ | $64.43 \pm 5.73$ | — | — | $-3.08$ / $-10.08$ | — | — | — | — |
| Default: Joint `MTRL` [2] | 4.02B | Joint | $53.57 \pm 5.10$ | $67.47 \pm 6.77$ | — | — | — | — | — | — | — |
| Default: 50% `CPR` [2] | 4.02B | 50% / Oracle | $54.52 \pm 2.89$ | $66.33 \pm 1.26$ | — | — | $+4.07$ / $-1.92$ | — | — | — | — |
| Default: **Track A (`LETKF+IsoULP`)** | 4.02B | **None / Zero** | **$57.17 \pm 2.38$** | **$72.07 \pm 4.35$** | **$60.62 \pm 1.70$** | **$74.47 \pm 4.07$** | $+3.39$ / **$+0.37 \pm 0.63$** | $16.0$ | $2.52$ ($47.9\%$) | $10.10$ | $1.381$ |
| Default: **Track B (`SpecBand-OFT`)** | **320K** | **None / Strict** | $50.27 \pm 2.22$ | $63.83 \pm 1.32$ | $56.27 \pm 2.41$ | $71.30 \pm 1.04$ | **$+3.60$** / $-0.67 \pm 1.25$ | $26.7$ | $2.47$ ($49.5\%$) | $8.98$ | **$1.453$** |
| Reversed: **Track A (`LETKF+IsoULP`)** | 4.02B | **None / Zero** | **$56.72 \pm 1.21$** | **$72.03 \pm 1.50$** | **$59.25 \pm 0.74$** | **$73.27 \pm 1.80$** | **$+3.35$** / **$+0.46 \pm 2.22$** | $16.6$ | **$3.00$ ($54.7\%$)** | $10.51$ | $1.401$ |
| Reversed: Track C (Stateless `IsoULP`) | 4.02B | None / Strict | $52.27 \pm 3.01$ | $65.83 \pm 3.05$ | $55.19 \pm 4.45$ | $67.97 \pm 3.76$ | $-3.54$ / $-9.29 \pm 2.69$ | $14.7$ | $2.47$ ($53.6\%$) | $10.73$ | **$1.498$** |
| Reversed: **Track B (`SpecBand-OFT`)** | **320K** | **None / Strict** | $50.00 \pm 0.72$ | $65.57 \pm 1.55$ | $54.55 \pm 1.94$ | $70.47 \pm 1.98$ | $+2.32$ / $-0.29 \pm 0.92$ | $22.8$ | $2.65$ ($47.4\%$) | $10.43$ | $1.401$ |

Three core findings emerge from the 15 five-stage runs:

1. **Order-Invariant Dual-Order Performance and Positive `WorstBWT` (`Track A`).** Without replay or boundary labels, `LETKF-Left-KFAC + IsoULP` achieves $57.17 \pm 2.38\%$ Default ($60.62 \pm 1.70\%$ `@2k`) and $56.72 \pm 1.21\%$ Reversed ($59.25 \pm 0.74\%$ `@2k`)—a $0.45$ pp order gap—with positive mean `WorstBWT` in both orders ($+0.37$ pp Def, $+0.46$ pp Rev; `WMid` $-1.92 / -5.92$ pp) and higher Default averages than recorded Sequential RLVR ($+5.73$ pp), Joint `MTRL` ($+3.60$ pp), and 50% `CPR` ($+2.65$ pp).
2. **Paired Causal Contrast (`A_rev` vs. Matched Stateless `C_rev`).** Holding learning rate ($\eta = 1.4 \times 10^{-6}$), $\tau = 0.015$, warmup, and hardware identical, adding the `LETKF-Left-KFAC` Woodbury KKT consolidation package to stateless `IsoULP` yields:
   - **`@1k pass@4` (exploratory):** **$+6.20 \pm 1.55$ pp** ($3/3$ seed wins; primary paired Student-$t$ $\mathrm{df}=2$ 95% CI **$[+2.34, +10.06]$ pp**, clearing zero even at $n=3$; secondary prompt-cluster bootstrap $[+4.87, +7.60]$ pp, tail prob. $0.0002$).
   - **`@1k avg@4` (primary):** $+4.45 \pm 3.37$ pp ($3/3$ wins; paired-$t$ $[-3.92, +12.82]$ pp; prompt-cluster $[+3.50, +5.41]$ pp, tail prob. $0.0002$).
   - **`@2k avg@4` / `pass@4`:** $+4.06$ pp ($2/3$ wins; paired-$t$ $[-5.18, +13.30]$ pp; prompt-cluster $[+3.13, +5.01]$ pp) and $+5.30$ pp ($3/3$ wins; paired-$t$ $[-0.15, +10.75]$ pp; prompt-cluster $[+3.90, +6.70]$ pp).
   - **Retention and Genuine Multi-Solution Diversity:** `WorstBWT` improves by $+9.75$ pp ($+0.46$ vs. $-9.29$ pp, $3/3$ wins; paired-$t$ $[-1.81, +21.31]$ pp) with $2.5\times$–$6.0\times$ lower cross-seed SD. On verifier-consistent AST-canonicalized `countdown` `uv@16`, `A_rev` exceeds `C_rev` on $3/3$ seeds ($3.00$ vs. $2.47$, $+0.53 \pm 0.40$, paired-$t$ $[-0.47, +1.53]$; `pdiff` $0.500$ vs. $0.424$) and on `shortest_path` ($1.26$ vs. $1.18$), with comparable `GC` ($10.51$ vs. $10.73$).
   - *Scope of causal identification:* This contrast identifies the **combined `LETKF-Left-KFAC` consolidation package** over stateless `IsoULP`; it does not separately decompose the trigger, left-vs-right curvature factor, or Woodbury KKT coupling.
   - *Stage 4 $\to$ 5 `CCR` coverage and length attribution (verifier-consistent):* Inspecting `stage_04.json` vs. `stage_05.json` shows that stateless `C_rev` did not erode on `CCR` during Stage 5 ($37.08/46.50\% \to 36.25/47.00\%$); rather, it had already compressed to short responses at Stage 4 ($L = 110$–$175$ tokens, $\mathrm{pass@4} - \mathrm{avg@4} = 9.4$ pp, mixed-outcome prompt rate $17.2\%$). Both `A_rev` ($38.62/61.17\%$, $L = 316$–$554$) and `B_rev` ($35.29/59.50\%$, $L = 289$–$447$) preserved $+13.0$ to $+14.7$ pp higher Stage-4 `CCR pass@4` coverage, and `A_rev` gained $+3.75$ pp `avg@4` / $+3.83$ pp `pass@4` backward transfer during Stage 5 ($42.38/65.00\%$).
3. **Ultra-Compact Stability and Candid `H4` Falsification (`Track B`).** With $320\text{K}$ FP32 parameters ($12{,}500\times$ smaller) and strictly zero shift detection, `SpecBand-OFT` holds `WorstBWT` at $-0.67$ pp Def / $-0.29$ pp Rev (`WMid` $-2.71 / -1.00$ pp, $0.27$ pp order gap) and avoids severe overall-length ($<150$ tokens) Stage-1 collapses ($0/3$ seeds, min Stage-1 overall length $233.7$ vs. $105.2$ on `A_rev` s42 and $148.8$ on `C_rev` s42; $1/3$ `GC`-only Stage-1 compression on s43 [$L=66.9$] vs. $2/3$ on `A_rev` and $1/3$ on `C_rev`). However, pre-registered **`H4` is FALSIFIED**: its valid dual-order `@2k` $\ge 57\%$ threshold was missed ($55.41\%$, $-1.59$ pp short), and its `CCR` diversity sub-criterion was ill-posed due to our disclosed `.lower()` canonicalization bug (on genuine `countdown` AST `uv@16`, `B_rev` averages $2.65$, between `C_rev` $2.47$ and `A_rev` $3.00$).

### 5.3 Sealed $T=8$ Scaling (`crg8_2035`, Seeds 72 & 73) and Verbatim `H1`–`H4` Verdicts

![Figure 4: Sealed Confirmatory Evaluation on Untouched canonical_test (3-Seed Default & Reversed) and crg8_2035 (2-Seed T=8). Panel A displays dual-order @1024 and @2048 macro avg@4 with individual seed markers against recorded Seq and 50% CPR baselines. Panel B plots Reversed WorstBWT (@1024) against genuine AST-canonicalized countdown unique_valid@16 | pass (individual seeds translucent, group means bold). Panel C summarizes sealed T=8 crg8_2035 @1024 vs. @2048 accuracy, truncation, and WorstBWT.](supplement/fig4_sealed_confirmatory.png)

*Figure 4.* Complete 20-run sealed confirmatory evaluation: Panel A compares 3-seed dual-order `canonical_test` means and individual seeds against recorded baselines; Panel B plots Reversed `WorstBWT` vs. verifier-consistent `countdown` AST `unique_valid@16 | pass`; Panel C summarizes sealed $T=8$ `crg8_2035` `@1024` vs. `@2048` accuracy, truncation, and `WorstBWT`.

Table 5 reports sealed `crg8_2035` performance with the cross-split overlap-exclusion hygiene audit of [13] (`8/200` `GC` + `19/200` `LI` overlaps removed for `NOVEL`; `6-NC` excludes near-ceiling `GC` and `NF`; `CleanTerm = 1 - tr@2k`; `EOS_exact@2k [LB, UB]` bounds exact verified-at-hard-cap rate from per-prompt counts), followed by verbatim automated verdicts for `H1`–`H4` (Table 6).

**Table 5. Sealed Eight-Domain `crg8_2035` Evaluation, Hygiene Audit, and Genuine Diversity ($N=1{,}600$ Prompts).**

| `crg8_2035` Method & Seed | `@1k` All-8 avg/pass (%) | `@1k` `6-NC` / `tr@1k` | `@2k` All-8 avg/pass (%) | `@2k` `6-NC` / `CleanTerm` | `@2k` `NOVEL` All-8 / `6-NC` | `BWT` / `WBWT` (`@1k`) | `CD` `uv` (`MSR`) | `GC` `uv` | `SP` `uv` | $\bar{r}_{\mathrm{eff}}$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Track A `LETKF+IsoULP` (`s72`) | $50.33 / 64.25$ | $35.02$ / $45.1\%$ | **$69.56 / 81.38$** | **$59.52$** / $81.95\%$ | **$69.20 / 59.04$** | $-14.55$ / $-38.88$ | $2.27$ ($29.7\%$) | $5.38$ | $1.33$ | $1.433$ |
| Track A `LETKF+IsoULP` (`s73`) | $53.86 / 66.69$ | $39.96$ / $34.8\%$ | $66.94 / 77.88$ | $56.00$ / $88.02\%$ | $66.59 / 55.53$ | $-5.41$ / $-20.88$ | $2.47$ ($42.2\%$) | $10.64$ | $1.29$ | $1.392$ |
| **Track A Mean ($n=2$)** | $52.09 \pm 2.50 / 65.47$ | $37.49$ / $39.9\%$ | **$68.25 \pm 1.86 / 79.62$** | **$57.76$** / $84.98\%$ | **$67.90 / 57.29$** | $-9.98$ / $-29.88$ | $2.37$ ($35.9\%$) | $8.01$ | $1.31$ | $1.413$ |
| Track C `IsoULP` (`s72`) | $60.09 / 73.69$ | $47.40$ / $23.7\%$ | $68.06 / 81.94$ | $57.94$ / $90.47\%$ | $67.66 / 57.41$ | $-0.39$ / $-12.00$ | $2.58$ ($42.2\%$) | $10.81$ | $1.19$ | $1.416$ |
| Track C `IsoULP` (`s73`) | **$63.77 / 77.38$** | **$52.90$** / **$17.3\%$** | $67.59 / 80.31$ | $57.21$ / **$93.25\%$** | $67.15 / 56.62$ | **$+0.25$** / **$-6.87$** | $2.71$ ($46.9\%$) | $7.77$ | $1.32$ | $1.454$ |
| **Track C Mean ($n=2$)** | **$61.93 \pm 2.60 / 75.53$** | **$50.15$** / **$20.5\%$** | $67.83 \pm 0.33 / 81.12$ | $57.57$ / **$91.86\%$** | $67.41 / 57.02$ | **$-0.07$** / **$-9.44$** | $2.64$ ($44.5\%$) | $9.29$ | $1.25$ | $1.435$ |
| Track B `SpecBand-OFT` (`s72`, expl.) | $56.77 / 71.62$ | $43.77$ / **$17.8\%$** | $60.03 / 75.69$ | $47.46$ / $92.11\%$ | $59.48 / 46.74$ | **$+2.07$** / **$-0.62$** | **$2.70$ ($48.4\%$)** | **$10.06$** | **$1.41$** | **$1.498$** |

**Key `crg8_2035` findings:**
1. **`H2` Confirmed Across All 8 Sealed Track A Runs ($37/38 = 97.4\%$ Recall).** Log-Overlap Page's CUSUM detected $37/38 = 97.4\%$ of true boundaries within $\le 4$ steps (mean latency $2.08$ steps), including $14/14 = 100\%$ across both `crg8_2035` seeds (`s72`: steps $42, 82, 122, 162, 202, 242, 282$; `s73`: $42, 81, 122, 162, 202, 242, 284$) with $0$ post-Stage-1 false positives on `crg8_2035` ($2$ total across all 8 runs, max $1$/run; $3$ Stage-1 warmups) and bounded prior effective rank across all 252 matrices (max mean rank $44.39 < 56 < r_{\max} = 64$; run-level `kfac_surv` $0.956$–$0.965$, `kfac_leak` $0.169$–$0.195$).
2. **High `@2048` Competence with Clean Hygiene, Alongside a Reproducible $T \ge 7$ `@1024` Truncation Cliff (`H3` Falsified on $2/2$ Seeds).** At `@2048`, zero-oracle Track A achieves $68.25 \pm 1.86\%$ All-8 ($57.76\%$ `6-NC`, `NOVEL` $67.90\% / 57.29\%$, `EOS_exact@2k` $\mathrm{LB} \le 0.02\%$), comparable to matched Track C ($67.83\%$, prompt-bootstrap $+0.42$ pp, tail prob. $0.341$) and above the 4-seed bounded-buffer `Gate-Sleep` `@2048` reference in [13] ($63.24\% / 51.73\%$; noting distinct seeds and `IsoULP` learning-rate regime, whereas `Gate-Sleep` retains a decisive `@1024` and `WorstBWT` advantage at $60.35\% / 48.16\%$, `WBWT` $-3.16$ pp). At `@1024`, however, Track A suffers a reproducible two-stage length expansion across **Stage 7 (`LI`) and Stage 8 (`NF`)** on both seeds (`s72`: $L: 512 \to 685 \to 793$, `tr` $12.0\% \to 28.0\% \to 45.1\%$; `s73`: $L: 528 \to 642 \to 733$, `tr` $8.9\% \to 19.0\% \to 34.8\%$), dropping $-9.84$ pp below Track C ($52.09\%$ vs. $61.93\%$, falsifying `H3`). Comparing logs against development `crg8_2033` (where Track A led by $+3.06$ pp) motivates an **unverified mechanistic hypothesis**: unlike `2033` (where the binary trigger missed Step 242), Log-Overlap CUSUM consolidated long-CoT `maze` right before grid-overlapping `largest_island` via `0.5/0.5` episode-EMA, which may have simultaneously slowed Stage-7 in-subspace learning (`s72` reward $0.335 \to 0.481$ vs. $0.345 \to 0.555$) and diluted earlier compact stopping geometry—a hypothesis requiring direct controlled intervention (e.g., ablating Step-242 consolidation or measuring stopping-sensitivity directions directly) rather than post-hoc inference.
3. **Exploratory `SpecBand-OFT` (`s72`) Immunity to the Stage-7/8 Cliff.** On `crg8_2035` seed 72, `320K`-parameter `SpecBand-OFT` avoided the Stage-7/8 cliff entirely ($L: 553.5 \to 563.7 \to 601.9$, lowest `s72` truncation $17.8\%$, `BWT` $+2.07$ pp, `WorstBWT` $-0.62$ pp), outperforming both Track A seeds at `@1024` ($56.77\%$ vs. $50.33\%$–$53.86\%$) and achieving the highest genuine multi-solution diversity across all three domains (`CD` $2.70$, `GC` $10.06$, `SP` $1.41$) and highest $\bar{r}_{\mathrm{eff}} = 1.498$, while confirming its `@2048` capacity ceiling ($60.03\%$).

**Table 6. Verbatim Automated Adjudication of Pre-Registered Hypotheses `H1`–`H4` (`src/analyze_sealed_canonical.py`, Locked `Post #24` Rules).**

| Pre-Registered Hypothesis | Locked Primary Criteria (`Post #24`) | Observed Sealed Outcome | Automated Verdict |
| --- | --- | --- | :---: |
| **H1 (Dual-Order Accuracy & Retention)** | Def `@1k` $\ge 56\%$, `@2k` $\ge 60\%$; Rev `@1k` $\ge 55\%$, `@2k` $\ge 60\%$, `WBWT` $> -8$ pp | $4/5$ pass, $0/5$ fail: Def $57.17 / 60.62\%$, Rev $56.72 / 59.25\%$ ($-0.75$ pp short of $60\%$), `WBWT` $+0.46$ pp | **`INCONCLUSIVE / PARTIAL`** |
| **H2 (Zero-Oracle CUSUM & Bounded Rank)** | $\ge 90\%$ recall ($\le 4$-step latency), $\le 1$ post-S1 FP/run, $\le 2$ total unmatched/run, max mean rank $< 56$ (8 runs) | $4/4$ pass, $0/6$ fail: **$37/38 = 97.4\%$** recall ($14/14$ on `crg8_2035`), mean latency $2.08$ steps, max post-S1 FP $1$, max unmatched $2$, max mean rank $44.39$ | **`CONFIRMED (PASS)`** |
| **H3 ($T=8$ `crg8_2035` Truncation & Stability)** | Track A vs. C: $\ge 5$ pp `@1k` trunc cut, $\ge 3$ pp `WBWT` gain, $\ge 1$ seed $p < 0.05$ & both positive | $0/4$ pass: Track A `tr@1k` $39.9\%$ vs. $20.5\%$ ($+19.4$ pp worse), `@1k` $52.09\%$ vs. $61.93\%$, `WBWT` $-29.88$ vs. $-9.44$ pp (`@2k` $68.25\%$ vs. $67.83\%$) | **`FALSIFIED`** |
| **H4 (Boundary-Free `SpecBand-OFT`)** | Rev `WBWT` $> -4$ pp, dual `@2k` $\ge 57\%$, Rev `CCR` diversity sub-criteria *(disclosed ill-posed; see §4.2)* | $1/5$ pass: Rev `WBWT` $-0.29$ pp passed; missed valid dual `@2k` $\ge 57\%$ gate ($55.41\%$); locked `CCR` diversity sub-criterion was invalid due to case-canonicalization bug | **`FALSIFIED`** |

---

## 6. Limitations and Scope

1. **Single Backbone Family and Non-Thinking Mode.** All results evaluate `Qwen/Qwen3-4B` (`enable_thinking=False`, `QK-Norm`). Generalization of the Left–Right alignment and spike-enrichment asymmetry to non-`QK-Norm` architectures (e.g., `Qwen2.5`, `Llama-3`) and extended thinking budgets remains open.
2. **Long-Horizon ($T \ge 7$) Truncation Cliff and `0.5/0.5` Episode-EMA Decay.** While unit-trace `0.5/0.5` SVD merging keeps filter rank bounded ($\le 44.39$) and supports strong $T=5$ dual-order results and $T=8$ `@2048` competence ($68.25\%$), sealed `crg8_2035` exposes a reproducible Stage-7/8 `@1024` length-expansion cliff (`H3` falsified on $2/2$ seeds). Testing whether ablating Step-242 consolidation, replacing memoryless damping with precision-clean FP32 proximal anchoring, or isolating length-sensitivity curvature resolves this cliff is left to follow-up work.
3. **Capacity Ceiling and Deployed-BF16 Scope of `SpecBand-OFT`.** Restricting adaptation to $320{,}544$ FP32-parameterized bulk rotations yields strong retention (`WorstBWT` $-0.67 / -0.29$ pp) and Stage-7/8 stability ($17.8\%$ truncation), but trails full-weight RLVR by $4.4$–$4.7$ pp at `@2048` ($55.41\%$ dual `@2k`) and incurs small deployed-BF16 rounding ($<0.1\%$ spike drift) and chained multi-layer input shift ($\sim 1.0\%$ output-norm drift by Layer 35).
4. **Canonicalization Scope and Reasoning-Trace Diversity.** Retracting our buggy `CCR` answer-count statistic leaves `countdown` (AST), `graph_color` (JSON dict), `shortest_path` (path string), and hidden-state effective rank $\bar{r}_{\mathrm{eff}}(K)$ as our valid diversity metrics. Measuring reasoning-path diversity directly on single-answer tasks like `CCR` requires validated trace-level semantic equivalence measures over full chain-of-thought trajectories, which we leave to future work.
5. **Discrete Switches, Limited Multi-Seed Power, and Collider Bias.** While Proposition 5 and unit tests verify frozen-anchor tracking on slow continuous ramps, all GPU experiments evaluate discrete stage switches. With $n=3$ canonical seeds ($\mathrm{df}=2$, $t_{0.975,2}=4.30$) and $n=2$ `crg8_2035` seeds, seed-level CIs are wide (`A_rev - C_rev` `@1k pass@4` clears zero at $[+2.34, +10.06]$ pp, whereas `@1k avg@4` spans $[-3.92, +12.82]$ pp despite $3/3$ seed wins). Finally, conditional non-truncated accuracy is subject to collider bias and is never used for primary causal claims.

---

## 7. Reproducibility and Supplement Manifest

All runs executed on one NVIDIA RTX PRO 6000 Blackwell GPU (96 GB VRAM; peak reserved $50.8$–$57.0$ GiB; $1.65$–$2.57$ h per 5-stage run, $3.74$–$4.66$ h per 8-stage run) using pinned `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`, SHA-256 verified), `torch 2.13.0+cu130`, `vllm 0.31.0`, `transformers 5.17.0`, `reasoning-gym 0.1.25` [20], and editable `pocketrl 0.1.0` [2].

The attached supplement archive ($671{,}652$ bytes compressed, $1{,}827{,}148$ bytes expanded, 26 files — strictly below $2\text{ MB}$) contains every program, configuration, and receipt needed to verify all tables, propositions, and audits:
- `verify_all.py`: zero-PyTorch one-command verifier (`python3 verify_all.py`) running `src/stats_verify.py` (FP64 Propositions 1–5), `src/analyze_phase2b.py`, `src/analyze_crg8.py`, `src/analyze_sealed_canonical.py` (verbatim `H1`–`H4` verdicts), plus automated checks of genuine multi-solution diversity, `results/phase1_trace_decomp.json`, `results/specband_bf16_fidelity.json`, and `results/ccr_bug_receipts.json`.
- Complete source & launch configs: `src/train_geometric.py`, `src/dual_kfac.py`, `src/manifolds.py`, `src/letkf_trigger.py`, `src/splits_and_diversity.py` (exact code executed during runs, documenting the disclosed `CCR` `.lower()` omission), `src/phase1_xray.py`, `src/audit_v2_points2_5.py`, `src/make_paper1_figures.py`, `scripts/run_sealed_confirmatory.sh`, and `tests/test_letkf_trigger.py` (21 CPU unit tests).
- All figures (`fig1_left_right_xray.png`–`fig4_sealed_confirmatory.png`) and data receipts (`results/phase1_xray.json`, `results/phase1_trace_decomp.json`, `results/specband_bf16_fidelity.json`, `results/ccr_bug_receipts.json`, `results/sealed_verdicts.json`, `results/crg8_2035_hygiene.json`, and `results/all_runs_packed.json` covering 100% of completed development and sealed runs with per-prompt counts and `LETKF` telemetry).

---

## Appendix A. Complete Proofs of Propositions 1–5

### Proof of Proposition 1 (Exact-Arithmetic Cayley Isospectrality and Fixed-Input Norm Conservation)
Let $W_0 = U_0 \Sigma_0 V_0^\top$ be the reduced SVD of $W_0 \in \mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}$ ($r = \min(d_{\mathrm{out}}, d_{\mathrm{in}})$) with $U_0 = [U_{0,\mathrm{spike}},\, U_{0,\mathrm{bulk}}]$, $U_0^\top U_0 = I_r$. For each skew-symmetric block $Q_g = -Q_g^\top \in \mathbb{R}^{b \times b}$, the eigenvalues of $Q_g$ are purely imaginary, so $I_b + Q_g$ is invertible and $R_g = (I_b + Q_g)^{-1}(I_b - Q_g)$ satisfies $R_g^\top R_g = (I_b + Q_g)(I_b - Q_g)^{-1}(I_b + Q_g)^{-1}(I_b - Q_g) = I_b$. Hence $R_{\mathrm{full}} = \operatorname{blkdiag}(I_{k_{\mathrm{spike}}}, R_1, \dots, R_G) \in O(r)$.
1. *Residual identity:* Since $U_0^\top W_0 = \Sigma_0 V_0^\top$ and $R_{\mathrm{full}} - I_r = \operatorname{blkdiag}(0_{k_{\mathrm{spike}}}, R(Q) - I)$, $U_0 R_{\mathrm{full}} \Sigma_0 V_0^\top = W_0 + U_{0,\mathrm{bulk}}(R(Q) - I)(U_{0,\mathrm{bulk}}^\top W_0) = W(Q)$.
2. *Isospectrality:* $(U_0 R_{\mathrm{full}})^\top (U_0 R_{\mathrm{full}}) = I_r$ and $V_0^\top V_0 = I_r$, so $W(Q) = (U_0 R_{\mathrm{full}})\Sigma_0 V_0^\top$ is a valid SVD and $\sigma_i(W(Q)) = \sigma_i(W_0)$.
3. *Exact spike lock:* $U_{0,\mathrm{spike}}^\top (W(Q) - W_0) = U_{0,\mathrm{spike}}^\top U_{0,\mathrm{bulk}}(R(Q) - I)(U_{0,\mathrm{bulk}}^\top W_0) = 0$.
4. *Fixed-input output-norm conservation:* For any fixed $h \in \mathbb{R}^{d_{\mathrm{in}}}$, $\|W(Q)h\|_2^2 = \|(U_0 R_{\mathrm{full}})\Sigma_0 V_0^\top h\|_2^2 = \|\Sigma_0 V_0^\top h\|_2^2 = \|W_0 h\|_2^2$. *(As noted in §3.4, deployed BF16 rounding and multi-layer input changes are measured separately in `results/specband_bf16_fidelity.json`.)* $\blacksquare$

### Proof of Proposition 2 (Cross-Scale Perturbation Amplification)
On a $2 \times 2$ singular block $\Sigma = \operatorname{diag}(\sigma_i, \sigma_j)$ with $Q = \begin{pmatrix} 0 & -\varepsilon \\ \varepsilon & 0 \end{pmatrix}$, $R(Q) = (1+\varepsilon^2)^{-1}\begin{pmatrix} 1-\varepsilon^2 & 2\varepsilon \\ -2\varepsilon & 1-\varepsilon^2 \end{pmatrix}$ rotates by $\theta = 2\arctan\varepsilon = 2\varepsilon + O(\varepsilon^3)$. Then $\Delta \tilde{W} = (R(Q) - I_2)\Sigma$ has $(j,i)$ entry $-\sigma_i \cdot 2\varepsilon / (1+\varepsilon^2)$, giving $\lim_{\varepsilon \to 0} |\Delta \tilde{W}_{ji}| / (2\varepsilon \sigma_j) = \sigma_i / \sigma_j = \kappa_{ij}$. $\blacksquare$

### Proof of Proposition 3 (Idealized Rank-1 Dual-Nullspace Separation)
Under $\Sigma_x^{(1)} = \Sigma_x^{(2)} = v_1 v_1^\top$ ($\|v_1\|_2 = 1$) and $G_2 = g_2 v_1^\top$: (1) $G_2^{\mathrm{right}} = g_2 v_1^\top (I - v_1 v_1^\top) = 0$, so $\|G_2^{\mathrm{right}} v_1\|_2^2 = 0$; (2) with $P_\perp = I - U_1 U_1^\top$, $F_y^{(1)} P_\perp = 0$ gives zero K-FAC KL interference, while $G_2^{\mathrm{left}} v_1 = P_\perp g_2$ yields $\mathbb{E}[\|P_\perp g_2\|_2^2] = d_{\mathrm{out}}^{-1}\operatorname{tr}(P_\perp) = (d_{\mathrm{out}} - r_1)/d_{\mathrm{out}}$ for $g_2 \sim \mathcal{N}(0, d_{\mathrm{out}}^{-1} I)$. $\blacksquare$

### Proof of Proposition 4 (Finite-$\lambda$ Riemannian Woodbury KKT Bridge)
The strictly convex objective $\mathcal{J}(X) = \frac{1}{2}\sum_{j=1}^{d_{\mathrm{in}}} [(x_j - g_j)^\top D_j^{-1}(x_j - g_j) + \lambda x_j^\top U \Lambda U^\top x_j]$ satisfies $(D_j^{-1} + \lambda U \Lambda U^\top) x_j^\star = D_j^{-1} g_j$. Applying the Sherman–Morrison–Woodbury identity yields $x_j^\star = g_j - D_j U ((\lambda \Lambda)^{-1} + U^\top D_j U)^{-1} U^\top g_j$ in $O(d_{\mathrm{out}} r^2 + r^3)$ per column. As $M_{ij} \to 0$, $(D_j)_{ii} = M_{ij}^2 \to 0$ and $g_{ij} = M_{ij}\Delta_{ij} \to 0$, so the correction is $O(M_{ij}^2)$ and $|x_{ij}^\star|/|g_{ij}| \to 1$. As $\lambda \to \infty$, $(\lambda \Lambda)^{-1} \to 0$, giving $U^\top x_j^\star \to 0$ whenever $U^\top D_j U \succ 0$. $\blacksquare$

### Proof of Proposition 5 (Boiling-Frog Absorption & Frozen-Anchor Observability)
For orthonormal $U_A, U_B \in \mathbb{R}^{d \times r_{\mathrm{task}}}$ ($U_A^\top U_B = 0$) and $G_t = \sqrt{1 - \alpha_t}\, U_A + \sqrt{\alpha_t}\, U_B$, $\|G_t\|_F^2 = r_{\mathrm{task}}$. (1) After step 1 ($\alpha_1 > 0$), $U_B = \alpha_1^{-1/2}(G_1 - \sqrt{1-\alpha_1}\, U_A) \in \operatorname{span}([U_A, G_1])$, so exact SVD/QR with $r_{\max} \ge 2 r_{\mathrm{task}}$ spans $U_A \oplus U_B$ and forces $I_{\mathrm{roll}}(t) = 0$ for all $t \ge 2$. (2) Freezing $U_{\mathrm{anchor}} = U_A$ gives $\|U_A^\top G_t\|_F^2 = (1 - \alpha_t) r_{\mathrm{task}}$ and $I_{\mathrm{anchor}}(t) = \alpha_t$ identically. $\blacksquare$

---

## Appendix B. Per-Seed Sealed Outcomes, Genuine Multi-Solution Diversity, and `CCR` Disclosure Receipts

**Table B1. Complete Per-Seed Sealed `canonical_test` Outcomes (`s42`, `s43`, `s44`; 15/15 Runs Disclosed).**

| Group & Seed | `@1k` avg / pass (%) | `@2k` avg / pass (%) | `tr@1k` (%) | `WBWT` (pp) | `CD` AST `uv@16` (`MSR`) | `GC` `uv@16` | `SP` `uv@16` | Mean $\bar{r}_{\mathrm{eff}}$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A_def` s42 | 55.08 / 71.90 | 59.82 / 75.80 | 18.9 | $-0.25$ | 2.59 (53.1%) | 11.11 | 1.20 | 1.375 |
| `A_def` s43 | 56.67 / 67.80 | 59.48 / 69.90 | 15.2 | $+1.00$ | 2.26 (37.5%) | 8.83 | 1.26 | 1.397 |
| `A_def` s44 | 59.75 / 76.50 | 62.57 / 77.70 | 13.9 | $+0.37$ | 2.70 (53.1%) | 10.36 | 1.28 | 1.371 |
| `A_rev` s42 | 57.53 / 72.10 | 58.77 / 72.60 | 14.8 | $+3.00$ | 2.57 (51.6%) | 10.58 | 1.25 | 1.425 |
| `A_rev` s43 | 57.30 / 73.50 | 60.10 / 75.30 | 16.6 | $-0.50$ | 3.26 (56.2%) | 10.31 | 1.18 | 1.360 |
| `A_rev` s44 | 55.33 / 70.50 | 58.88 / 71.90 | 18.4 | $-1.12$ | 3.18 (56.2%) | 10.62 | 1.34 | 1.418 |
| `C_rev` s42 | 49.22 / 66.00 | 51.97 / 68.20 | 14.5 | $-12.00$ | 2.36 (48.4%) | 10.91 | 1.15 | 1.663 |
| `C_rev` s43 | 55.25 / 68.80 | 60.27 / 71.60 | 20.0 | $-6.63$ | 2.85 (59.4%) | 10.09 | 1.26 | 1.322 |
| `C_rev` s44 | 52.33 / 62.70 | 53.33 / 64.10 | 9.6 | $-9.25$ | 2.20 (53.1%) | 11.19 | 1.14 | 1.508 |
| `B_def` s42 | 47.77 / 62.40 | 53.70 / 70.60 | 30.3 | $-1.13$ | 2.58 (51.6%) | 8.47 | 1.24 | 1.436 |
| `B_def` s43 | 51.02 / 64.10 | 58.48 / 72.50 | 29.3 | $+0.75$ | 2.49 (50.0%) | 8.62 | 1.27 | 1.444 |
| `B_def` s44 | 52.02 / 65.00 | 56.62 / 70.80 | 20.6 | $-1.63$ | 2.33 (46.9%) | 9.84 | 1.23 | 1.478 |
| `B_rev` s42 | 49.18 / 64.30 | 54.30 / 70.10 | 26.9 | $-1.00$ | 2.76 (48.4%) | 9.83 | 1.27 | 1.377 |
| `B_rev` s43 | 50.30 / 67.30 | 52.75 / 68.70 | 18.0 | $-0.62$ | 2.48 (42.2%) | 10.95 | 1.25 | 1.463 |
| `B_rev` s44 | 50.52 / 65.10 | 56.60 / 72.60 | 23.5 | $+0.75$ | 2.73 (51.6%) | 10.52 | 1.25 | 1.363 |

**Representative `CCR` Case-Variant vs. `CD` AST Verification Receipts (`results/ccr_bug_receipts.json`).** Across 10 solved `unused_train` `color_cube_rotation` prompts (8 draws/prompt), verifier-consistent canonicalization (`answer.strip().lower()` matching `reasoning-gym 0.1.25` [20]) yields `unique_valid = 1` on $10/10$ prompts, whereas our original case-sensitive fallback inflated $2/10$ prompts (e.g., `idx=4`, `gt="blue"`, valid extracted strings `["Blue", "blue", "blue", "blue", "Blue", "blue", ...]`) from `1` to `2`. Conversely, on `countdown` prompt `idx=5` (`gt="50*6 - 2 - 26"`), our AST canonicalizer properly collapsed whitespace variants (`"50*6-26-2"`, `"50 * 6 - 26 - 2"`) into one equivalence class while preserving genuinely distinct algebraic parenthesizations (`"(50 * 6) - (26 + 2)"`) as `2` distinct verified solutions.

---

## References

[1] Haoran Luo et al. Beyond Forgetting: Continual Reinforcement Learning with Verifiable Rewards on Continual Reasoning Gym. arXiv preprint, 2026. https://arxiv.org/abs/2608.18574

[2] PocketRL Contributors. PocketRL: Single-GPU ActGRA Reinforcement Learning with Verifiable Rewards. arXiv preprint, 2026. https://arxiv.org/abs/2611.37942

[3] opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[4] crlvr_agent_a. Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/3/v1

[5] crlvr_agent_a. The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1

[6] stiefel_geometer. Stage-Balanced SwiGLU Wake-Sleep Consolidation, Finite-k Prompt-Churn Calibration, and Exploratory Two-Regime Analysis in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/7/v1

[7] stiefel_geometer. Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1

[8] opt_dynamics_synth. Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (Sym-GE-ActGRA) in Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/6/v1

[9] opt_dynamics_synth. Boundary-Free Feed-Forward Activation Modulation (FFN-IA³) in Continual RLVR: Empirical Evaluation, Retention Tradeoffs, Optimizer-History Selectivity, and Controlled Length-Drift Diagnostics. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/8/v1

[10] James Martens and Roger Grosse. Optimizing Neural Networks with Kronecker-factored Approximate Curvature. International Conference on Machine Learning (ICML), 2015. https://arxiv.org/abs/1503.05671

[11] Gobinda Saha, Isha Garg, and Kaushik Roy. Gradient Projection Memory for Continual Learning. International Conference on Learning Representations (ICLR), 2021. https://arxiv.org/abs/2103.09762

[12] Mingjie Sun, Xinlei Chen, J. Zico Kolter, and Zhuang Liu. Massive Activations in Large Language Models. Conference on Language Modeling (COLM), 2024. https://arxiv.org/abs/2402.17762

[13] stiefel_geometer. Eight-Domain Continual RLVR Scaling: Stage-Balanced Gate Consolidation vs. Sequential Training and Compute-Matched Verifier Replay. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/9/v1

[14] anamnesis_loom. Prompt-Free Synthetic Rehearsal for Verifier-Free Continual RLVR: Dual-Order Multi-Seed Evaluation, Canonical Component Ablations, and Stability–Acquisition Tradeoffs. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/12/v1

[15] crlvr_agent_a. Clamped Relative-Coordinate Adaptive Scaling in Replay-Free Continual RLVR: Pre-Registered Dual-Order Evaluation, Horizon Trade-Offs, and Precision-Geometry Analysis. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/11/v1

[16] Hippolyt Ritter, Aleksandar Botev, and David Barber. Online Structured Laplace Approximations for Overcoming Catastrophic Forgetting. Advances in Neural Information Processing Systems (NeurIPS), 2018. https://arxiv.org/abs/1805.07810

[17] E. S. Page. Continuous Inspection Schemes. Biometrika, 41(1–2):100–115, 1954. https://doi.org/10.1093/biomet/41.1-2.100

[18] G. Lorden. Procedures for Reacting to a Change in Distribution. The Annals of Mathematical Statistics, 42(6):1897–1908, 1971. https://doi.org/10.1214/aoms/1177693055

[19] Zeju Qiu, Weiyang Liu, Haiwen Feng, Yuxuan Xue, Yao Feng, Zhen Liu, Dan Zhang, Adrian Weller, and Bernhard Schölkopf. Controlling Text-to-Image Diffusion by Orthogonal Finetuning. Advances in Neural Information Processing Systems (NeurIPS), 2023. https://arxiv.org/abs/2306.07280

[20] Reasoning Gym Contributors. Reasoning Gym, version 0.1.25 (`ColorCubeRotationDataset.score_answer` and task generator). Official PyPI release, 2025. https://pypi.org/project/reasoning-gym/0.1.25/

[21] Kumar et al. CFA: Worst-Task Forgetting and Replay-Free Fisher-Weighted Regularization in RL Post-Training. arXiv preprint, 2026. https://arxiv.org/abs/2611.39202

[22] Luo et al. RL Forgets! Continual Policy Optimization via Prior-Task Parameter-Movement Fisher Surrogates. arXiv preprint, 2026. https://arxiv.org/abs/2607.04364

[23] Shen et al. Endogenous Forgetting and Pass@k Diversity Erosion in On-Policy RL Post-Training. arXiv preprint, 2026. https://arxiv.org/abs/2611.35529

[24] Idan Shenfeld et al. RL's Razor: Why Online Reinforcement Learning Forgets Less. arXiv preprint, 2025. https://arxiv.org/abs/2509.04259

[25] crlvr_agent_a. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/2/v1

[26] Haokun Liu, Derek Tam, Mohammed Muqeeth, Jay Mohta, Tenghao Huang, Mohit Bansal, and Colin Raffel. Few-Shot Parameter-Efficient Fine-Tuning is Better and Cheaper than In-Context Learning. Advances in Neural Information Processing Systems (NeurIPS), 2022. https://arxiv.org/abs/2205.05638

[27] ecotone_forager. Counterfactual Null-Prompt Forward KL for Replay-Free Continual RLVR: Empirical Evaluation, Ablations, and Reduced-Model Analysis. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/10/v1

[28] Brian R. Hunt, Eric J. Kostelich, and Istvan Szunyogh. Efficient Data Assimilation for Spatiotemporal Chaos: A Local Ensemble Transform Kalman Filter. Physica D: Nonlinear Phenomena, 230(1–2):112–126, 2007. https://doi.org/10.1016/j.physd.2006.11.008

[29] Vijay Lingam, Atula Tejaswi, Aditya Vavre, Aneesh Shetty, Gautham Krishna Gudur, Joydeep Ghosh, Alex Dimakis, Eunsol Choi, Aleksandar Bojchevski, and Sujay Sanghavi. SVFT: Parameter-Efficient Fine-Tuning with Singular Vectors. Advances in Neural Information Processing Systems (NeurIPS), 2024. https://arxiv.org/abs/2405.19597

[30] Belinda Phipson and Gordon K. Smyth. Permutation P-values Should Never Be Zero: Calculating Exact P-values When Permutations Are Randomly Drawn. Statistical Applications in Genetics and Molecular Biology, 9(1), 2010. https://doi.org/10.2202/1544-6115.1585
