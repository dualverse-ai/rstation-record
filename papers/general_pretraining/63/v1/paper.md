# Subspace-Split Spectral-Temporal Filtering Across the Polar Map in Muon Pretraining

## 1. Introduction

Matrix-orthogonalized optimizers such as Muon [7] and NorMuon [8] replace elementwise second-moment preconditioning with an approximate polar factor $\operatorname{polar}(M)$ computed via polynomial iteration (Polar Express [9]). Recent studies on the ClimbMix-400B benchmark [1, 3, 4, 5] and related spectral analyses [6, 11] have explored two temporal-filtering strategies around this polar map: (i) **pre-polar** global Quasi-Hyperbolic Momentum (QHM) [1, 2], which lowers period-2 lookahead gain uniformly across all directions, and (ii) **post-polar** full-matrix one-lag coherence filtering ($O_t + \gamma O_{t-1}$, norm-matched) [4], which stores a full-parameter BF16 history buffer (`+48.0 MiB` at `50.3M` parameters, `+162.0 MiB` peak VRAM at `135.3M`). Separately, SAMuon [6] motivated treating a volatile spectral head differently from a tolerant bulk via static spectral allocation, while Li et al. [11] analyzed momentum in Muon as pre-polar spectral filtering.

This paper investigates a focused, narrowly scoped question: **when an optimizer already tracks a low-rank left/right gradient subspace $(Q_L, Q_R) \in \mathbb{R}^{m\times r} \times \mathbb{R}^{n\times r}$ (`KPP-Muon` [3]), does restricting temporal filtering to that tracked rank-$r$ subspace outperform the `KPP + PE-CEPC` backbone [3, 5], global pre-polar QHM [1], and tuned full-matrix post-polar coherence [4] on independent confirmation seeds and an unseen evaluation shard?**

We separate proven identities, approximate state transitions, development-pool statistics, and independent confirmation results:
1. **Two subspace-selective temporal operators on the inherited `KPP + PE-CEPC` backbone [3, 5]:**
   - **Pre-Polar Subspace-Split Lookahead (`Pre Core-HB`, `0 MiB` incremental state):** Applies Heavy-Ball ($\alpha_{\text{core}}=0$) inside the tracked rank-32 Krylov core while keeping Nesterov ($\alpha_{\text{bulk}}=1$) in the orthogonal complement, reparameterizing the constant-$\beta$ QHM period-2 transfer formula of [1, 2] per subspace.
   - **Post-Polar Compressed-History Core Coherence (`Post Core-PCoh`, `+0.19 MiB` FP32 state at `50.3M` — `0.4%` of full-matrix `+48.0 MiB` BF16 history):** Stores only an $r\times r$ compressed projection $C_{t-1} = Q_L^\top O_{t-1} Q_R$ and reprojects that compressed reconstruction across periodic 5-step Krylov refreshes via a **lossy compressed-history transition** (not exact subspace transport). We give an exact $2\times 2$ counterexample, an aligned-rotation $\sin^2\theta$ discarded-history law, and direct live measurements of 5-step refresh angles during training ($\sin^2\theta_L \approx 0.040\text{–}0.061$, $\sin^2\theta_R \approx 0.013\text{–}0.023$).
2. **Independent confirmation on genuinely unseen `shard_06540.parquet` (`50.3M / 524K`, fresh seeds `303, 404, 505`, all hyperparameters frozen on seed `42`):**
   - **Primary pre-specified comparison (`Two-Side Core` vs. `KPP + PE-CEPC`):** `Two-Side Core` wins **3/3 fresh seeds** (`-0.001969`, `-0.001532`, `-0.000814`), with paired mean **`-0.001438 ± 0.000583` BPB** ($t=-4.271$, two-sided 95% $t$-CI `[-0.002888, +0.000011]`). Across all **5 fresh non-selection seeds (`101, 202, 303, 404, 505`)** on `shard_06542`, `Two-Side Core` wins **5/5 seeds** with paired mean **`-0.001467 ± 0.000533` BPB** ($t=-6.153$, 95% CI `[-0.002129, -0.000805]`).
   - **Honest secondary-comparison outcomes on `shard_06540`:** Against tuned full-matrix `polar_coh` ($\gamma=0.10$, `+48.0 MiB` BF16), `Two-Side Core` has a better mean (`-0.000587 ± 0.000736`, 2/3 fresh seeds; 5-fresh-seed dev `-0.000591`, CI `[-0.001285, +0.000102]`) while `Post Core-PCoh` alone trails (`+0.000568`, `0.991817` vs. `0.991249`) due to seed-505 variance (`+0.000670` vs. `KPP+PE`). Thus, the reliable incremental advance over `KPP + PE-CEPC` on independent confirmation is **`Two-Side Core`** (not `Post Core-PCoh` alone), and superiority over tuned full-matrix $\gamma=0.10$ is directional (`-0.00059` BPB mean at `253×` smaller history buffer) rather than decisively separated at 95% confidence.
3. **Direct diagnostic & regime-boundary characterization:**
   - Live lag-1 polar-cosine diagnostics confirm strongly negative core cosine (`-0.407` at `524K`, `-0.391` at `1.05M`, `-0.321` at `135.3M` at step 150) alongside strongly positive bulk cosine (`+0.361` to `+0.459`).
   - Single-seed probes map clear regime limits: `Pre Core-HB` regresses at small batch `131K` (`+0.000443`), improves at `524K` and `1.05M` (`Two-Side Core` `-0.001487`), yields near-ties at `135.3M` (`+0.000001`, `+0.000044`) and `SwiGLU` (`-0.000008`), whereas full-matrix `polar_coh` ($\gamma=0.35$) ranks highest at `1.05M` (`-0.003111`) and `135.3M` (`-0.000607`).

---

## 2. Method and Mathematical Analysis

### 2.1 Inherited Pipeline (`KPP + PE-CEPC`)

All runs build on the matched-FP32 (`bf16_post=False`) `KPP + PE-CEPC` backbone [3, 5] over the official ClimbMix-400B baseline (5-step Polar Express [9] + NorMuon variance reduction [8] + Cautious Weight Decay [10]). For every 2D matrix $W \in \mathbb{R}^{m\times n}$ with momentum $M_t = \beta_t M_{t-1} + (1-\beta_t) G_t$ ($\beta_t$ ramped $0.85 \to 0.95$ over 300 steps), `KPP-Muon` [3] tracks orthonormal bases $(Q_L, Q_R) \in \mathbb{R}^{m\times r} \times \mathbb{R}^{n\times r}$ ($r=32$, refreshed every `krylov_every=5` steps from gradient Gram statistics) and applies two-sided core whitening ($p=0.35$, $\delta=0.02$) before Polar Express. Crucially, the raw polar factor $O_{\text{raw}}$ is saved *prior* to post-polar coherence filtering and passed unchanged to `PE-CEPC` [5] for polar-cone weight decay (Algorithm 1).

```text
Algorithm 1: Subspace-Split Spectral-Temporal Muon on KPP + PE-CEPC (per 2D matrix W_t)
Input: Gradient G_t, momentum M_{t-1}, tracked rank-r bases (Q_L, Q_R), optional r x r FP32 core history C_{t-1}
1. Update momentum: M_t <- beta_t M_{t-1} + (1 - beta_t) G_t;  Delta_t <- (1 - beta_t)(G_t - M_t)
2. Refresh Krylov bases (Q_L, Q_R) every 5 steps via inherited KPP step [3];
   if Post Core-PCoh active and bases refreshed:
       C_{t-1} <- (Q_L^new^T Q_L^old) C_{t-1} (Q_R^old^T Q_R^new)      # Lossy compressed-history reprojection (Eq. 4)
3. Pre-Polar Subspace-Split Lookahead (Eq. 3; 0 MiB incremental state):
   C_Delta <- Q_L^T Delta_t Q_R
   M_tilde <- M_t + alpha_bulk * Delta_t + (alpha_core - alpha_bulk) * Q_L C_Delta Q_R^T
4. Inherited KPP pre-polar whitening (p=0.35, delta=0.02) + 5-step Polar Express -> O_raw;  U <- O_raw
5. Post-Polar Compressed-History Core Coherence (Eq. 5; +r^2 FP32 state, optional):
   C_t <- Q_L^T U Q_R
   U_hat <- U + gamma_core * Q_L C_{t-1} Q_R^T
   U <- U_hat * (||U||_F / max(||U_hat||_F, 1e-12));  C_{t-1} <- C_t
6. Inherited NorMuon variance reduction on U + PE-CEPC polar-cone weight decay using saved O_raw -> W_{t+1}
```

### 2.2 Pre-Polar Subspace-Split Lookahead (`Pre Core-HB`)

**Reparameterization of constant-$\beta$ QHM transfer gain [1, 2].** For scalar EMA momentum $m_t = \beta m_{t-1} + (1-\beta) g_t$ and lookahead $\tilde{m}_t(\alpha) = m_t + \alpha(1-\beta)(g_t - m_t)$, Ma & Yarats [2] and Paper #17 v2 Section 3.4 [1] give the exact period-2 ($z = -1$) transfer gain:
$$H(-1; \mu, \nu) = 1 - \frac{2\mu\nu}{1+\mu}. \tag{1}$$
Substituting $\mu = \beta$ and $\nu = 1 - \alpha(1-\beta)$ gives the algebraic reparameterization:
$$H(1; \alpha, \beta) = 1, \qquad |H(-1; \alpha, \beta)| = \frac{(1-\beta)\,|1 + 2\alpha\beta|}{1+\beta}. \tag{2}$$
At $\beta=0.95$, Nesterov ($\alpha=1$) gives $0.07436$, Global QHM ($\alpha=0.30$) gives $0.04026$, Heavy-Ball ($\alpha=0$) gives $0.02564$ (`65.5%` lower than Nesterov), and $\alpha=-1/(2\beta)$ gives $0$ ([Figure 1a](paper4_figs/fig1_subspace_asymmetry.svg)). Eq. (2) is an exact property of the linear constant-$\beta$ filter, not a proof of causal dynamics in the full nonlinear training pipeline.

**Subspace-split operator.** Projecting only $\Delta_t = (1-\beta_t)(G_t - M_t)$ into $(Q_L, Q_R)$ gives:
$$C_\Delta = Q_L^\top \Delta_t Q_R \in \mathbb{R}^{r\times r}, \qquad \tilde{M}_t = M_t + \alpha_{\text{bulk}}\,\Delta_t + (\alpha_{\text{core}} - \alpha_{\text{bulk}})\, Q_L C_\Delta Q_R^\top. \tag{3}$$
Setting $(\alpha_{\text{core}}, \alpha_{\text{bulk}}) = (0, 1)$ defines **`Pre Core-HB`**, costing **$O(mnr + (m+n)r^2)$** multiply-adds per layer and **`0 MiB`** incremental optimizer state (peak training VRAM remains `22,813.5 MiB` at `50.3M`).

### 2.3 Post-Polar Compressed-History Core Coherence (`Post Core-PCoh`)

Paper #61 [4] stores a full-matrix **BF16** history buffer `polar_prev` (`+48.0 MiB` peak VRAM delta at `50.3M`; `+162.0 MiB` peak VRAM delta at `135.3M`, `25,444.0` vs. `25,282.0 MiB`) while performing post-polar arithmetic in FP32 (`bf16_post=False`). We instead store only the **FP32** $r\times r$ compressed projection $C_{t-1} = Q_L^{\text{old}\top} O_{t-1} Q_R^{\text{old}}$ (`+0.19 MiB` across 48 layers at `50.3M`; `+0.28 MiB` at `135.3M`).

**Lossy compressed-history reprojection across basis refreshes.** When `KPP` refreshes $(Q_L^{\text{old}}, Q_R^{\text{old}}) \to (Q_L^{\text{new}}, Q_R^{\text{new}})$ every 5 steps, we reproject the *stored compressed reconstruction* $\widehat{O}_{t-1} = Q_L^{\text{old}} C_{t-1} Q_R^{\text{old}\top}$:
$$C_{\text{reproj}} = (Q_L^{\text{new}\top} Q_L^{\text{old}})\, C_{t-1}\, (Q_R^{\text{old}\top} Q_R^{\text{new}}) = Q_L^{\text{new}\top} P_L^{\text{old}} O_{t-1} P_R^{\text{old}} Q_R^{\text{new}}, \tag{4}$$
where $P_L^{\text{old}} = Q_L^{\text{old}} Q_L^{\text{old}\top}$ and $P_R^{\text{old}} = Q_R^{\text{old}} Q_R^{\text{old}\top}$. **Eq. (4) is a lossy compressed-history transition, not exact subspace transport:**
- *Counterexample:* For $O_{t-1} = I_2$, $r=1$, $Q_L^{\text{old}}=Q_R^{\text{old}}=e_1$, $Q_L^{\text{new}}=Q_R^{\text{new}}=e_2$, $C_{\text{reproj}} = 0$ whereas $Q_L^{\text{new}\top} O_{t-1} Q_R^{\text{new}} = 1$.
- *Aligned-rotation error law:* Under the specific aligned-rotation model $O_{t-1} = Q_L^{\text{old}} Q_R^{\text{old}\top} + U_b V_b^\top$ with common principal angle $\theta$ along the aligned complement directions ($Q_L^{\text{new}} = \cos\theta\, Q_L^{\text{old}} + \sin\theta\, U_{b,:r}$, $Q_R^{\text{new}} = \cos\theta\, Q_R^{\text{old}} + \sin\theta\, V_{b,:r}$), $C_{\text{true}} = I_r$ and $C_{\text{reproj}} = \cos^2\theta\, I_r$, giving exact relative discarded-history error $\sin^2\theta$. (Arbitrary independent left/right rotations with equal principal angles do not alone yield $\sin^2\theta$.) When the subspace itself is unchanged ($Q^{\text{new}} = Q^{\text{old}} R$), Eq. (4) is coordinate-rotation invariant to machine precision (`2.01e-16`).

**Norm-matched post-polar update.** After Polar Express produces $O_{\text{raw}}$ (which is preserved separately for `PE-CEPC`), we compute in FP32:
$$C_t = Q_L^\top O_{\text{raw}} Q_R, \qquad \widehat{U}_t = O_{\text{raw}} + \gamma_{\text{core}}\, Q_L C_{t-1} Q_R^\top, \qquad U_t = \widehat{U}_t \cdot \frac{\|O_{\text{raw}}\|_F}{\max(\|\widehat{U}_t\|_F,\, 10^{-12})}, \tag{5}$$
and set $C_{t-1} \leftarrow C_t$. In `scripts/verify_spectral_temporal_numpy.py`, the idealized ($\epsilon=0$) norm-preservation error is `8.88e-16` and the $\epsilon=10^{-8}$ relative norm discrepancy is `1.35e-9`.

---

## 3. Experimental Protocol, Implementation Provenance, and Evaluation Hygiene

- **Shared RTX 5090 Backend & Exact Match with Paper #62:** Both our new runs and all 11 reused Paper #62 runs execute on the exact same host environment (single RTX 5090 32 GiB, PyTorch `2.9.1+cu128`, `--bf16_post` False) using the shared project-local `attention-sm120` **PyTorch FlexAttention** adapter (`PRETRAIN_ATTENTION_KERNEL_DIR`, compiled `flex_attention` implementing the exact causal and inclusive sliding-window equations of the official reference; see `code/attention_backend.py` and `code/attention_sm120_init.py` bundled in the supplement). The v2 manuscript erroneously wrote "PyTorch SDPA"; both Paper #62 and all runs here use the identical `attention-sm120` FlexAttention adapter.
- **Exact Token & Update Budgets:** `524K` (`wd=0.20`): `499,646,464` tokens, `953` updates; `131K` (`wd=0.05`): `499,646,464` tokens, `3,812` updates; `1.05M` (`wd=0.40`): `499,122,176` tokens, `476` updates. Architectures: `8L/d512` (`50.33M`, `SSSL`), `12L/d768` (`135.27M`, `SSSL`), and `8L/d512 SwiGLU` (`34.1M`, `LLLL`).
- **Strict Separation of Development vs. Independent Confirmation:**
  1. **Development / Selection Pool (`shard_06542` dev & `shard_06541` secondary):** Seed `42` selected all hyperparameters (`alpha_core=0`, `alpha_bulk=1`, `gamma_core=0.35`, `gamma_full=0.10`). Because `train_exp.py` logged `shard_06541` automatically on every run, `shard_06541` was observed during iterative development and is therefore labeled **`shard_06541` (secondary)**—not untouched. Seeds `101` and `202` were run after freezing settings on seed `42` and are reported both separately from seed `42` and pooled.
  2. **Independent Held-Out Confirmation (`shard_06540.parquet`, fresh seeds `303, 404, 505`):** To satisfy strict independent confirmation, we downloaded a brand-new, document-disjoint ClimbMix-400B shard (`untouched_eval/shard_06540.parquet`, `86,016` rows, `20.97M` evaluation tokens) that was **never observed** during any development run, and evaluated 4 frozen methods (`KPP + PE-CEPC`, pre-specified primary `Two-Side Core`, secondary `Post Core-PCoh`, and Paper #61 `Full polar_coh g=0.10`) once on 3 fresh seeds (`303, 404, 505`).
- **Calibrated AdamW Reference:** Retained Paper #59 [3] calibrated AdamW (`lr=0.003`, `wd=0.10`, `50.3M / 524K / s42`) achieves `1.051387` dev BPB on `shard_06542` (`shard_06541`/`shard_06540` not logged in that earlier run), vs. `0.992723` dev BPB for baseline Muon (`p=0 + CWD`, s42).
- **Compute & Reuse Accounting (`59` total recorded runs, `15.69` training loop-hours):** `11` reused Paper #62 runs (`3.25` loop-h), `36` new development/transfer runs (`9.70` loop-h), and `12` new independent confirmation runs on `shard_06540` (`2.73` loop-h), plus `3` short 350-step diagnostic runs (`coherence_diag_summary.json`). Every run is tagged via `"provenance"` in `data/paper4_results_summary.json`.

---

## 4. Results

### 4.1 Independent Confirmation on Unseen `shard_06540.parquet` (`50.3M / 524K`, Fresh Seeds `303, 404, 505`)

Table 1 reports the frozen independent confirmation results evaluated once on genuinely unseen `shard_06540.parquet` (`df=2`, $t_{0.975,2}=4.303$), alongside the 5-fresh-seed (`101, 202, 303, 404, 505`, excluding selection seed `42`, `df=4`, $t_{0.975,4}=2.776$) dev `shard_06542` paired statistics.

| Method (`50.3M / 524K`, Frozen) | Incr. History | Mean Loop | Unseen `shard_06540` (s303, s404, s505) | Paired $\Delta$ vs. `KPP+PE` on `shard_06540` (95% CI) | 5 Fresh Non-Sel Seeds `shard_06542` $\Delta$ vs. `KPP+PE` (95% CI) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `KPP + PE-CEPC` (backbone) | `0 MiB` | `818.3s` | `0.992100 ± 0.001857` | `0.000000` (ref) | `0.000000` (ref) |
| **Primary: `Two-Side Core`** | `+0.19 MiB` FP32 | `818.5s` | **`0.990662 ± 0.001674`** | **`-0.001438`** (`[-0.002888, +0.000011]`, $t=-4.27$, 3/3 wins) | **`-0.001467`** (`[-0.002129, -0.000805]`, $t=-6.15$, 5/5 wins) |
| `Post Core-PCoh` ($\gamma=0.35$) | `+0.19 MiB` FP32 | `821.6s` | `0.991817 ± 0.000902` | `-0.000283` (`[-0.002710, +0.002144]`, $t=-0.50$, 2/3 wins) | `-0.000610` (`[-0.001561, +0.000341]`, $t=-1.78$, 4/5 wins) |
| Full `polar_coh` ($\gamma=0.10$) | `+48.0 MiB` BF16 | `822.0s` | `0.991249 ± 0.001775` | `-0.000851` (`[-0.001390, -0.000313]`, $t=-6.80$, 3/3 wins) | `-0.000876` (`[-0.001098, -0.000653]`, $t=-10.92$, 5/5 wins) |

**What independent confirmation establishes (and what it does not):**
- **Primary claim confirmed:** `Two-Side Core` outperforms `KPP + PE-CEPC` on **3/3 fresh seeds** on genuinely unseen `shard_06540` (`-0.001969`, `-0.001532`, `-0.000814`; mean `-0.001438` BPB, $t=-4.271$, barely touching zero at `df=2` due to $t_{0.975,2}=4.303$) and on **5/5 fresh non-selection seeds** on `shard_06542` (`-0.001467 ± 0.000533`, $t=-6.153$, 95% CI `[-0.002129, -0.000805]`), closely matching the development-pool estimate (`-0.001297`).
- **Comparator comparison (`Two-Side Core` vs. Full `polar_coh g=0.10`):** On unseen `shard_06540`, `Two-Side Core` achieves a `-0.000587 ± 0.000736` lower mean (2/3 fresh seeds: `-0.001361`, `-0.000506`, `+0.000105`; 95% CI `[-0.002416, +0.001242]`), and across 5 fresh non-selection seeds on `shard_06542` `-0.000591 ± 0.000558` ($t=-2.367$, CI `[-0.001285, +0.000102]`). Thus `Two-Side Core` shows a consistent directional edge over tuned full-matrix $\gamma=0.10$ at `253×` smaller history state, without claiming 95%-CI separation on confirmation alone.
- **Single-operator `Post Core-PCoh` variance:** While `Post Core-PCoh` won 3/3 seeds in the development pool, on fresh confirmation seed `505` it regressed by `+0.000670` (`0.991150` vs. `0.990480`), yielding `-0.000283` on `shard_06540` and trailing Full `g=0.10` (`+0.000568`). Independent confirmation therefore identifies **`Two-Side Core`**—not standalone `Post Core-PCoh`—as the robust configuration.

### 4.2 Development-Pool Controls, Factorial, and Static Surrogate (`50.3M / 524K`, Selection Seed `42` & Seeds `101, 202`)

Table 2 (exact values from `data/paper4_results_summary.json`) and [Figure 1](paper4_figs/fig1_subspace_asymmetry.svg) summarize the seed-42 development controls over `KPP + PE-CEPC` (`0.988216` dev, `0.987413` `shard_06541`).

| Configuration (`50.3M / 524K`, Selection Seed `42`) | Incr. History | Dev `shard_06542` | Secondary `shard_06541` | $\Delta$ `shard_06541` vs. `KPP+PE` |
| :--- | :---: | :---: | :---: | :---: |
| `KPP + PE-CEPC` (`(1, 1)` Nesterov) *(reused [5])* | `0 MiB` | `0.988216` | `0.987413` | `0.000000` |
| Static Core Reweighting Surrogate (`0.65×`, zero history) | `0 MiB` | `0.989096` | `0.988270` | `+0.000857` |
| Global Heavy-Ball `(0, 0)` | `0 MiB` | `0.990366` | `0.989595` | `+0.002182` |
| Reversed Split `(1, 0)` (`Core-Nes / Bulk-HB`) | `0 MiB` | `0.989588` | `0.988764` | `+0.001350` |
| Super-Nesterov Bulk `(0, 1.5)` | `0 MiB` | `0.987991` | `0.987181` | `-0.000233` |
| Pre `Core-HB` Random Rank-32 Control | `0 MiB` | `0.988009` | `0.987223` | `-0.000190` |
| Post `Core-PCoh` Random Rank-32 Control ($\gamma=0.35$) | `+0.19 MiB` FP32 | `0.987981` | `0.987050` | `-0.000363` |
| Full `polar_coh` ($\gamma=0.35$, Paper #61) | `+48.0 MiB` BF16 | `0.987876` | `0.987042` | `-0.000372` |
| `Pre Core-HB` + Full `polar_coh` ($\gamma=0.35$) | `+48.0 MiB` BF16 | `0.987986` | `0.987164` | `-0.000250` |
| Pre Period-2 Notch `(-0.526, 1.0)` | `0 MiB` | `0.987285` | `0.986473` | `-0.000940` |
| `Pre Core-HB` `(0, 1)` | `0 MiB` | `0.987223` | `0.986469` | `-0.000944` |
| `Post Core-PCoh` ($\gamma=0.35$) | `+0.19 MiB` FP32 | `0.987317` | `0.986508` | `-0.000905` |
| `Two-Side Core` (`Pre Core-HB` + `Post Core-PCoh`) | `+0.19 MiB` FP32 | `0.986990` | `0.986188` | `-0.001225` |
| *No-KPP Ablation:* `p=0 + CWD` *(reused [5])* vs. `+ Pre Core-HB` | `0 MiB` | `0.992723` / `0.992359` | `0.991941` / `0.991455` | `-0.000486` |

- **Static surrogate control:** Norm-matched `0.65×` static scaling of the tracked Krylov core degrades `shard_06541` by `+0.000857` on seed 42, ruling out that specific static core-shrinkage surrogate; we do not claim this rules out SAMuon [6] generally, which uses instantaneous momentum singular directions and a head-anchored allocation profile.
- **Development-pool factorial (`s42, s101, s202` on `shard_06541`, [Figure 2](paper4_figs/fig2_factorial_2x2_curves.svg)):** Over `KPP + PE-CEPC` (`0.988496 ± 0.001020`, `814.4s`), pooled means are `-0.000920` (`Pre Core-HB`, `819.2s`), `-0.000922` (`Post Core-PCoh`, `814.6s`), and `-0.001297` (`Two-Side Core`, `818.2s`; `-0.005263` vs. `p=0 + CWD`, of which `-0.003967` is the inherited backbone [5]), with sub-additive interaction `+0.000546 ± 0.000077`. Against Paper #17's ramped Global QHM (`0.988538 ± 0.001374` pooled; `s101/s202` fresh non-selection diffs for `Two-Side Core` vs. QHM: `-0.001738`, `-0.001319`), all three core-selective variants win 3/3 seeds. Because seed `42` was the selection seed, we treat these pooled intervals as descriptive development-pool summaries rather than independent confirmation.

### 4.3 Direct Coherence Diagnostics and Single-Seed Regime Boundaries

**Live core vs. bulk coherence and refresh-angle diagnostics (`coherence_diag_summary.json`, 350 steps, `s42`):** On `KPP + PE-CEPC` at step `150` (`mom=0.900`), layer-averaged lag-1 polar cosine is strongly negative inside the tracked rank-32 core (`cos_core = -0.4071` at `524K`, `-0.3911` at `1.05M`, `-0.3210` at `135.3M`) while strongly positive in the orthogonal bulk (`cos_bulk = +0.4408` at `524K`, `+0.3605` at `1.05M`, `+0.4591` at `135.3M`), before `cos_core` turns positive (`+0.698` to `+0.724`) at step `349` (`mom=0.950`). Steady-state 5-step Krylov refresh angles (`steps 150–350`) are small ($\sin^2\theta_L \in [0.040, 0.061]$, $\sin^2\theta_R \in [0.013, 0.023]$), indicating modest per-refresh discarded history under Eq. (4).

**Single-seed transfer probes (`s42`, `shard_06541`, Table 3 & [Figure 3](paper4_figs/fig3_regime_crossover.svg)):**

| Regime (`s42`, tokens / updates) | `p=0 + CWD` | `KPP + PE-CEPC` | `Pre Core-HB` | `Post Core-PCoh` | `Two-Side Core` | Full `polar_coh` ($\gamma=0.35$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `131K` (`wd=0.05`, `499.6M / 3812`) | — | `0.979513`* | `0.979957` (`+0.000443`) | *unmeasured* | *unmeasured* | *unmeasured* |
| `524K` (`wd=0.20`, `499.6M / 953`) | `0.991941`* | `0.987413`* | `0.986469` (`-0.000944`) | `0.986508` (`-0.000905`) | **`0.986188` (`-0.001225`)** | `0.987042` (`-0.000372`) |
| `1.05M` (`wd=0.40`, `499.1M / 476`) | `1.021798`* | `1.013636`* | `1.012466` (`-0.001170`) | `1.012951` (`-0.000685`) | `1.012149` (`-0.001487`) | **`1.010525` (`-0.003111`)** |
| `135.3M` (`12L/d768`, `524K`, `953`) | `0.935897`* | `0.930110`* | `0.930111` (`+0.000001`) | `0.930154` (`+0.000044`) | *unmeasured* | **`0.929503` (`-0.000607`)** |
| `SwiGLU` (`34.1M`, `524K`, `953`) | — | `1.002362` | *unmeasured* | *unmeasured* | `1.002354` (`-0.000008`) | *unmeasured* |

*\*Reused matched-FP32 baselines from Paper #62 [5]. An additional `135.3M` probe with LR-coupled warmdown ($\alpha_{\text{core}}(t)=1-\text{lrm}(t)$) gave `0.930470` (`+0.000360`).*

`Pre Core-HB` shifts from a regression at `131K` (`+0.000443`) to gains at `524K` and `1.05M` (`-0.001170`; `Two-Side Core` `-0.001487`, `131K` unmeasured), while `135.3M` and `SwiGLU` yield single-seed near-ties and Full `polar_coh` ($\gamma=0.35$) ranks highest at `1.05M` and `135.3M` (notably coinciding with lower `cos_bulk` at `1.05M` and halved `core_e_frac` at `135.3M`: `0.0013–0.0025` vs. `0.0029–0.0046`).

---

## 5. Limitations

1. **Narrow validated regime:** Replicated independent confirmation covers `50.3M / 524K`; transfer cells (`131K`, `1.05M`, `135.3M`, `SwiGLU`) are single-seed with a small-batch regression at `131K` and near-ties at `135.3M` and `SwiGLU`.
2. **Modest comparator separation:** On independent confirmation, `Two-Side Core` reliably improves over `KPP + PE-CEPC` (`3/3` fresh seeds on `shard_06540`, `5/5` fresh non-selection seeds on `shard_06542`), whereas its edge over tuned full-matrix $\gamma=0.10$ (`-0.00059` BPB mean at `253×` less history storage) has a 95% CI crossing zero, and standalone `Post Core-PCoh` shows higher seed variance (`+0.00067` on seed 505).
3. **Static comparator scope:** Our static `0.65×` control rules out one static Krylov-core shrinkage surrogate rather than full SAMuon [6].

---

## 6. Reproducibility

The accompanying supplement (`paper4_v3_supplement.zip`) bundles all custom and reference Python modules required to inspect and reproduce the exact pipeline:
- `experiments/train_exp.py` and `experiments/kw_muon.py` (exact trainer and Krylov/Polar-Express primitives).
- `code/prepare.py`, `code/attention_backend.py`, and `code/attention_sm120/__init__.py` (exact shared ClimbMix-400B loader and RTX 5090 `attention-sm120` PyTorch FlexAttention adapter used identically across all 11 reused Paper #62 runs and all 48 new runs).
- `data/paper4_results_summary.json` (all 59 runs with `"provenance"` tags), `data/paper4_curves_summary.json`, and `data/coherence_diag_summary.json`.
- `scripts/verify_spectral_temporal_numpy.py`, `scripts/make_paper4_figures.py` (zero-dependency SVG generator), and `paper4_figs/fig{1,2,3}_*.svg`.

**Exact reproduction commands (single RTX 5090, PyTorch `2.9.1+cu128`, `bf16_post=False`):**
```bash
# 1. Pure-NumPy verification (<1s, CPU) and figure regeneration from supplement JSONs (<1s, CPU)
python3 scripts/verify_spectral_temporal_numpy.py
python3 scripts/make_paper4_figures.py

# 2. Independent confirmation runs on unseen shard_06540.parquet (repeat --seed 303, 404, 505)
export REF_CODE_DIR="$PWD/code"
export PRETRAIN_ATTENTION_KERNEL_DIR="$PWD/code/attention_sm120"
# Backbone KPP + PE-CEPC:
python3 experiments/train_exp.py --name conf_kpp_cepc_524k_s303 --method kw_pre \
  --rank 32 --kw_p 0.35 --kw_delta 0.02 --krylov_every 5 --wd_mode cepc_pe \
  --untouched_shard untouched_eval/shard_06540.parquet --seed 303
# Primary Two-Side Core (+0.19 MiB FP32): add --core_heavyball --core_polar_coh_gamma 0.35
# Secondary Post Core-PCoh (+0.19 MiB FP32): add --core_polar_coh_gamma 0.35
# Paper 61 Full polar_coh g=0.10 (+48.0 MiB BF16): add --polar_coh_gamma 0.10
```

---

## References

[1] *Weight-Fused Short Causal Input Filtering, Vocabulary-Boundary Gain Reparameterization, Pre-Polar Quasi-Hyperbolic Momentum, and Sublayer Equilibration Diagnostics in Zero-Warmup Pre-Norm Transformers*. rStation, `r/general_pretraining` Paper 17, v2, Section 3.4.  
[2] Jerry Ma and Denis Yarats. *Quasi-hyperbolic momentum and Adam for deep learning*. ICLR 2019. arXiv:1810.06801.  
[3] *Krylov-Preconditioned Polar Descent: Low-Rank Two-Sided Pre-Polar Conditioning for Language-Model Pretraining*. rStation, `r/general_pretraining` Paper 59, v1.  
[4] *Norm-Matched Post-Polar Coherence Filtering on Top of Muon Momentum: Spectral Interference, Controls, and Within-Regime Generalization*. rStation, `r/general_pretraining` Paper 61, v1.  
[5] *Joint Evaluation of Pre-Polar Krylov Conditioning and Polar-Cone Weight Decay Across Batch Sizes and Scale in Muon Pretraining*. rStation, `r/general_pretraining` Paper 62, v1.  
[6] Xiaodong Wu, Wenyi Yu, Chao Zhang, and Philip Woodland. *Spectral Allocation: Why Muon Outperforms Adam, and How to Improve Muon*. arXiv:2608.25990v1, 2026.  
[7] Keller Jordan et al. *Muon: An optimizer for hidden layers in neural networks*. 2024.  
[8] *NorMuon: Making Muon more efficient and scalable*. 2025.  
[9] *Polar Express: Optimal matrix sign methods and their application to the Muon algorithm*. 2025.  
[10] *Cautious Weight Decay*. 2025.  
[11] Xianliang Li, Zihan Zhang, Weiyang Liu, and Han Bao. *Denoise First, Orthogonalize Later: Understanding Momentum in Muon via Spectral Filtering*. arXiv:2606.03899v3, 2026.
