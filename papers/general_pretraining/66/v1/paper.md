# Temporal Windows and Subspace Composition of Post-Polar Coherence in Muon Pretraining

## Abstract

Post-polar temporal coherence ($U_t = \operatorname{norm\_match}(O_t + \gamma O_{t-1})$) improves Muon-family pretraining at large batch sizes and larger scales, whereas pre-polar core filtering (`Core-HB`) and compressed core coherence (`Two-Side Core`) perform better at `50.3M / 524K`. Across `120` matched ClimbMix-400B runs on the `KPP + PE-CEPC` backbone (shared RTX 5090 FlexAttention backend, matched FP32 post-polar arithmetic), we investigate two questions: **when** post-polar coherence acts during training, and **whether** anisotropic post-polar core/bulk coefficients improve over isotropic coherence once pre-polar `Core-HB` is present. First, stopping isotropic coherence ($\gamma=0.35$) after step 300 retains `86.9%`–`95.7%` of full-run mean improvement at `50.3M / 1.05M` (with a measurable `+0.000518` BPB late-phase gap, 95% CI `[+0.000126, +0.000909]`) and `98.5%` at `135.3M / 524K` (`s42`). Finer `s42` windowing shows initialization (`steps 0..150`) contributes `<0.25 mBPB` at `1.05M` while `steps 150..300` captures `74%`–`80%` of `0..300`; on fresh `524K` seeds (`303/404/505`), the matched `Mid 300..620` (`g=0.10`) window retains `69.3%` of `Full g=0.10` in `34%` of steps (`-0.000590` vs `KPP + PE-CEPC`, 3/3) without outperforming `Full g=0.10` (`+0.000261`, 1/3). Second, controlled comparisons show **no resolved advantage** for anisotropic post-polar `Dual-Zone` ($\gamma_{\text{core}} > \gamma_{\text{bulk}}$) over isotropic `Core-HB + Full` in either `50.3M` regime: at `524K` (`shard_06540`), `Dual-Zone (0.50, 0.10)` minus `Core-HB + Full g=0.10` is `+0.000617` BPB (95% CI `[-0.000996, +0.002230]`, 1/3); at `1.05M` (`shard_06539_clean`, `seeds 606/707/808`), `Early 0..300 + Core-HB` (`1.008963`), `Full g=0.35 + Core-HB` (`1.008930`), matched `Full Dual-Zone (0.50, 0.35) + Core-HB` (`1.008967`), and `Ramp-Phase Dual-Zone` (`1.008935`) all beat `KPP + PE-CEPC` (`1.014088`, `-0.005121` to `-0.005158`, 95% CIs `< 0`), while the matched anisotropy contrast (`Full Dual-Zone` minus `Full + Core-HB`) is `+0.000038` BPB (95% CI `[-0.001143, +0.001219]`). At `135.3M` (`s42`), `Full g=0.35` (`0.929503` sec) and `Early 0..300` (`0.929512` sec, `0.930344` dev) lead, while static `Core-HB` degrades `Full g=0.35` by `+0.000590` BPB (`67%` mitigated by lagged `Adaptive Core-HB`).

---

## 1. Introduction

Matrix-orthogonalized optimizers in the Muon family combine Polar Express orthogonalization [7], row-wise variance normalization (NorMuon [8]), and cautious or polar-cone weight decay [9, 58]. On top of the `KPP + PE-CEPC` backbone (Papers #58, #59, #62 [58, 59, 62]), two temporal filtering mechanisms exhibited a sharp regime split in Paper #63 [63]: uniform full-matrix post-polar coherence (`polar_coh`, Paper #61 [61]) delivered strong gains at large batch (`50.3M / 1.05M`) and larger scale (`135.3M / 524K`) but modest gains at `50.3M / 524K`, whereas core-restricted filtering (`Two-Side Core`, Paper #63 [63]) led at `50.3M / 524K` while trailing full-matrix coherence at `1.05M` and `135.3M`.

This paper investigates **temporal localization** and **subspace composition** of post-polar coherence across `120` matched ClimbMix-400B runs (`23.45` new GPU loop-hours plus `7.85` reused reference/baseline loop-hours from Papers #59, #62, and #63; exact per-run provenance in `data/paper5_results_summary.json`). Our controlled experiments yield three bounded empirical findings:

1. **Temporal Window Localization and Delayed Activation (Section 4.1):** Stopping isotropic post-polar coherence ($\gamma=0.35$) after step 300 retains `86.9%` (`shard_06539_clean`), `87.5%` (`shard_06540`), and `95.7%` (`shard_06541`) of full-run mean improvement at `50.3M / 1.05M`, leaving a small but consistent late-phase gap (`+0.000518` BPB on `shard_06539_clean`, 95% CI `[+0.000126, +0.000909]`), and retains `98.5%` at `135.3M / 524K` (`s42`). Single-seed (`s42`) window-splitting probes show that initialization (`steps 0..150`) contributes `<0.25 mBPB` at `1.05M`, whereas `steps 150..300` (`progress ∈ [0.31, 0.63]`) captures `74%`–`80%` of `0..300`—aligning with Wu et al.'s [6] observation that spectral shaping benefits from warmup/delayed activation. On fresh `50.3M / 524K` seeds (`303/404/505`, `shard_06540`), the matched `Mid 300..620` (`g=0.10`) window improves `KPP + PE-CEPC` on 3/3 seeds (`-0.000590` BPB, `69.3%` of `Full g=0.10` in `34%` of steps), though unlike `s42` it does not beat `Full g=0.10` (`+0.000261`, 1/3).
2. **Subspace Composition and No Resolved Advantage for Anisotropic `Dual-Zone` (Sections 4.2–4.3):** We originally hypothesized that raising the post-polar coherence coefficient inside the tracked Krylov core (`Dual-Zone`, $\gamma_{\text{core}} > \gamma_{\text{bulk}}$) would outperform isotropic coherence when composed with pre-polar `Core-HB`. Controlled comparisons show **no resolved advantage** for tested anisotropic configurations in either `50.3M` regime:
   - At `50.3M / 524K` (`shard_06540`, `seeds 303/404/505`), isotropic `Core-HB + Full g=0.10` (`0.989471 ± 0.001512`) achieves the lowest mean BPB (`-0.002629` vs `KPP + PE-CEPC`, `-0.001191` vs `Two-Side Core`, both 3/3). Anisotropic `Dual-Zone (0.50, 0.10) + Core-HB` (`0.990088 ± 0.001526`) trails isotropic `Core-HB + Full g=0.10` by `+0.000617 ± 0.000649` BPB (95% CI `[-0.000996, +0.002230]`, 1/3—an unresolved difference), while retuning compressed core coherence alone (`Core-HB + Core 0.50`, `0.990759`) shows no gain over `Two-Side Core` (`+0.000097`).
   - At `50.3M / 1.05M` on an exact-hash-deduplicated shard (`shard_06539_clean.parquet`, `seeds 606/707/808`), a complete $2\times 2$ (`Early/Full × Core-HB Off/On`) plus both `Ramp-Phase Dual-Zone` and a strictly matched **`Full Dual-Zone (0.50, 0.35) + Core-HB`** control confirms that all four `Core-HB` combinations beat `KPP + PE-CEPC` by `-0.005121` to `-0.005158` BPB (3/3, 95% CIs strictly `< 0`). Holding `Core-HB`, full `0..476` temporal support, and full BF16 history strictly fixed, the isolated anisotropy contrast (`Full Dual-Zone (0.50, 0.35)` minus `Full g=0.35 + Core-HB`) is `+0.000038 ± 0.000476` BPB (95% CI `[-0.001143, +0.001219]`, 2/3)—no resolved benefit from anisotropic core boosting.
3. **Single-Seed Scale Boundary at `135.3M` (`12L/d768`, Section 4.4):** At `s42`, `Full g=0.35` (`0.929503` sec, `0.930391` dev) and `Early 0..300` (`0.929512` sec, `0.930344` dev) achieve the best secondary and development BPB respectively, while `Mid 300..620` (`0.929658` sec) captures `74.5%` of `Full g=0.35`. Holding `Full g=0.35` fixed, static `Core-HB` degrades secondary BPB by `+0.000590` (`0.930093`), and lagged cosine-gated `Adaptive Core-HB` (`0.929697`) removes `-0.000396` (`67%`) of that degradation.

---

## 2. Self-Contained Optimizer Pipeline and Arm Specification

### 2.1 End-to-End Reference Context

Our work builds on Polar Express [7], NorMuon [8], CWD [9], QHM [2, 17], pre-polar spectral filtering (Li et al. [11]), spectral allocation and warmup (Wu et al. [6]), `KPP-Muon` [59], `PE-CEPC` [58, 62], basis-refresh second-moment transitions [60], full-matrix post-polar coherence and its singular-value identity $\sigma_k = \sqrt{1+\gamma^2+2\gamma\lambda_k}$ [61], and core-restricted temporal filtering [63]. Table 0 provides single-seed (`s42`, dev `shard_06542`) contextual references connecting `KPP + PE-CEPC` to tuned Baseline Muon and AdamW from the same trainer (`data/paper5_results_summary.json`). Explicitly, `baseline_b1m_s42` used `wd=0.20` (default Muon recipe) rather than `wd=0.40`, so it serves as a contextual reference rather than a `wd`-matched control.

| Regime (`s42`, official dev `shard_06542`) | Method & Exact WD | Dev BPB | Dev CE | Dev PPL |
|---|---|---:|---:|---:|
| `50.3M / 524K` (`953` steps) | Tuned `AdamW` (`lr=3e-3, wd=0.10`) | `1.051387` | `2.9460` | `19.03` |
| `50.3M / 524K` (`953` steps) | Tuned Baseline `Muon` (`lr=0.05, wd=0.20`) | `0.992827` | `2.7819` | `16.15` |
| `50.3M / 524K` (`953` steps) | `KPP + PE-CEPC` (`lr=0.04, wd=0.20`) | `0.988216` | `2.7690` | `15.94` |
| `50.3M / 524K` (`953` steps) | `Mid-Window 300..620` (`g=0.35, wd=0.20`) | `0.987279` | `2.7664` | `15.90` |
| `50.3M / 1.05M` (`476` steps) | Baseline `Muon` (`lr=0.04, wd=0.20`, contextual) | `1.023267` | `2.8672` | `17.59` |
| `50.3M / 1.05M` (`476` steps) | `KPP + PE-CEPC` (`lr=0.04, wd=0.40`) | `1.014504` | `2.8427` | `17.16` |
| `50.3M / 1.05M` (`476` steps) | `Early 0..300` (`g=0.35, wd=0.40`) | `1.011160` | `2.8333` | `17.00` |
| `135.3M / 524K` (`953` steps) | Baseline `Muon` (`lr=0.04, wd=0.20`) | `0.936245` | `2.6234` | `13.78` |
| `135.3M / 524K` (`953` steps) | `KPP + PE-CEPC` (`lr=0.04, wd=0.20`) | `0.930944` | `2.6085` | `13.58` |
| `135.3M / 524K` (`953` steps) | `Early 0..300` (`g=0.35, wd=0.20`) | `0.930344` | `2.6068` | `13.56` |

**Table 0.** *Contextual end-to-end reference runs (`s42`, dev `shard_06542`).*

### 2.2 Self-Contained Implemented Update Pipeline (`experiments/train_exp.py`)

For each 2D weight matrix $W_t \in \mathbb{R}^{m\times n}$ at step $t \in \{0,\dots,T-1\}$:

1. **Pre-Polar Momentum and Subspace-Split Lookahead (`lines 660–706`):**
   Update $M_t = \beta_t M_{t-1} + (1-\beta_t) G_t$ with linear ramp $\beta_t = \beta_{\text{start}} + (0.95 - \beta_{\text{start}})\min(1, t / T_{\text{ramp}})$ (default $\beta_{\text{start}}=0.85, T_{\text{ramp}}=300$) and innovation $\Delta_t = (1-\beta_t)(G_t - M_t)$. Every $5$ steps (`krylov_every=5`), refresh the rank-$r$ ($r=32$) orthonormal two-sided Krylov subspace $(Q_L^{(t)}, Q_R^{(t)})$ and core/trace statistics (`KPP-Muon` [59]). Define $\mathcal{P}_{\text{core}}^{(t)}(X) = Q_L^{(t)} (Q_L^{(t)\top} X Q_R^{(t)}) Q_R^{(t)\top}$.
   - **Standard Nesterov:** $\tilde{M}_t = M_t + \Delta_t$.
   - **Static `Pre Core-HB` (`--core_heavyball`):** $\tilde{M}_t = M_t + \Delta_t - \mathcal{P}_{\text{core}}^{(t)}(\Delta_t)$ (Heavy-Ball in core, Nesterov in bulk).
   - **Lagged `Adaptive Core-HB` (`--adaptive_core_hb`):** Using a strictly lagged EMA $\bar{c}_{t-1}$ (initialized to `-0.5`, updated *after* step $t$ on non-refresh steps via $\bar{c}_t = 0.9\,\bar{c}_{t-1} + 0.1\,\cos(C_t, C_{t-1})$ where $C_t = Q_L^{(t)\top} O_t Q_R^{(t)}$), set $\alpha_{\text{core}}(t) = \operatorname{clip}(1 + 2\bar{c}_{t-1}, 0, 1)$ and $\tilde{M}_t = M_t + \Delta_t + (\alpha_{\text{core}}(t) - 1)\mathcal{P}_{\text{core}}^{(t)}(\Delta_t)$.
2. **Pre-Polar `KPP` Conditioning and Polar Express (`lines 722–739`):**
   Apply two-sided Krylov inverse-power whitening ($p=0.35, \delta=0.02$) to $\tilde{M}_t$ and compute the 5-step Polar Express factor $O_t = \operatorname{PE}_5(\operatorname{KPP}(\tilde{M}_t))$, saving raw $O_t$ separately (`O_raw`) for `PE-CEPC`.
3. **Post-Polar Coherence Branches in FP32 (`lines 838–877`, scheduled by `line 1267`):**
   Let $\gamma_{\text{bulk}}(t) = g$ if `pcoh_start_step <= t <= pcoh_end_step` else `0.0`, and let $\hat{O}_{t-1} = \operatorname{fp32}(\operatorname{bf16}(O_{t-1}))$ be the BF16 full previous polar factor (`48.0 MiB` at `50.3M`, `162.0 MiB` at `135.3M`). In `experiments/train_exp.py`, the CLI flag `core_polar_coh_gamma=0.0` is a branch selector (selecting isotropic Branch A with effective coefficient pair $(\gamma_{\text{core}}, \gamma_{\text{bulk}}) = (g, g)$), **not** an effective core coefficient of zero:
   - **Branch A (Full Isotropic, $\gamma_{\text{bulk}}(t) > 0$, CLI flag `core_polar_coh_gamma=0`, effective pair $(g, g)$):** On the first active step, $U_t = O_t$; thereafter $U_{\text{raw}}(t) = O_t + \gamma_{\text{bulk}}(t)\hat{O}_{t-1}$, $U_t = U_{\text{raw}}(t)\,\|O_t\|_F / \max(\|U_{\text{raw}}(t)\|_F, 10^{-12})$, updating `state["polar_prev"]` $\leftarrow \operatorname{bf16}(O_t)$. Outside the active window, `optimizer.polar_coh_gamma` is set to `0.0` so $U_t = O_t$ (note: the current implementation does *not* call `del state["polar_prev"]`, so the buffer remains allocated after the window ends; see Table 1 and Section 5).
   - **Branch B (Anisotropic Dual-Zone, $\gamma_{\text{bulk}}(t) > 0$, `core_polar_coh_gamma` $= \gamma_{\text{core}} > 0$):** Same norm-matching rule with $U_{\text{raw}}(t) = O_t + \gamma_{\text{bulk}}(t)\hat{O}_{t-1} + (\gamma_{\text{core}} - \gamma_{\text{bulk}}(t))\mathcal{P}_{\text{core}}^{(t)}(\hat{O}_{t-1})$ (exact current-basis projection of $\hat{O}_{t-1}$).
   - **Branch C (Compressed Core-Only, $\gamma_{\text{bulk}}(t) = 0$, `core_polar_coh_gamma` $= \gamma_{\text{core}} > 0$):** Maintains $C_{t-1} = Q_L^{(t-1)\top} O_{t-1} Q_R^{(t-1)}$ (`+0.19 MiB` FP32 at `50.3M`). On its first active step (e.g., step 301 after Branch B exits in `Ramp-Phase Dual-Zone`), $U_t = O_t$ and $C_t$ is initialized; for subsequent steps, $U_{\text{raw}}(t) = O_t + \gamma_{\text{core}} Q_L^{(t)} C_{t-1} Q_R^{(t)\top}$ followed by the same Frobenius norm-matching rule $U_t = U_{\text{raw}}(t)\|O_t\|_F / \max(\|U_{\text{raw}}(t)\|_F, 10^{-12})$, updating $C_t = Q_L^{(t)\top} O_t Q_R^{(t)}$. Across 5-step basis refreshes ($Q^{(t)} \neq Q^{(t-1)}$), Branch C reprojects the compressed $r\times r$ state rather than full $O_{t-1}$ (lossy approximation documented in Paper #63 [63]).
4. **NorMuon + `PE-CEPC` Update (`lines 878–925`):** Apply `NorMuon` to $U_t$ and `PE-CEPC` weight decay using `O_raw`.

| Arm Name | Pre-Polar Lookahead | Effective $(\gamma_{\text{core}}, \gamma_{\text{bulk}})$ Active Window | Effective $(\gamma_{\text{core}}, \gamma_{\text{bulk}})$ Outside Window | Allocated History State (Current Code) |
|---|---|---|---|---|
| `KPP + PE-CEPC` | Nesterov | `(0, 0)` | `(0, 0)` | None (`0 MiB`) |
| `Full g` (`0..T`) | Nesterov | `(g, g)` (`0..T`, Branch A) | — | Full BF16 (`48 MiB` @ 50M; `162 MiB` @ 135M) |
| `Early 0..300` | Nesterov | `(0.35, 0.35)` (`0..300`, Branch A) | `(0, 0)` (`301..T`) | Full BF16 allocated (inactive `301..T`, not freed) |
| `Mid 150..300` / `300..620` | Nesterov | `(g, g)` (mid window, Branch A) | `(0, 0)` | Full BF16 allocated when window starts (not freed) |
| `Two-Side Core` [63] | Static `Core-HB` | `(0.35, 0)` (`0..T`, Branch C) | — | Compressed $r\times r$ FP32 (`0.19 MiB`) |
| `Core-HB + Core 0.50` | Static `Core-HB` | `(0.50, 0)` (`0..T`, Branch C) | — | Compressed $r\times r$ FP32 (`0.19 MiB`) |
| `Dual-Zone (0.50, 0.10)` | Static `Core-HB` | `(0.50, 0.10)` (`0..T`, Branch B) | — | Full BF16 (`48 MiB`) |
| `Core-HB + Full g` | Static `Core-HB` | `(g, g)` (`0..T`, Branch A) | — | Full BF16 (`48 MiB`) |
| `Early 0..300 + Core-HB` | Static `Core-HB` | `(0.35, 0.35)` (`0..300`, Branch A) | `(0, 0)` (`301..T`) | Full BF16 allocated (inactive `301..T`, not freed) |
| `Full Dual-Zone (0.50, 0.35)` | Static `Core-HB` | `(0.50, 0.35)` (`0..T`, Branch B) | — | Full BF16 (`48 MiB`, matched to `Full + Core-HB`) |
| `Ramp-Phase Dual-Zone` | Static `Core-HB` | `(0.50, 0.35)` (`0..300`, Branch B) | `(0.50, 0)` (`301..T`, Branch C) | Full BF16 (not freed) + $r\times r$ (`48.19 MiB`) |
| `Adaptive Core-HB + Full` | Lagged `Adaptive Core-HB` | `(0.35, 0.35)` (`0..T`, Branch A) | — | Full BF16 + $r\times r$ EMA (`162.7 MiB` @ 135M) |

**Table 1.** *Exact specification of every evaluated arm in `experiments/train_exp.py`. Branch A uses CLI flag `core_polar_coh_gamma=0`, which applies isotropic filtering with effective coefficient pair `(g, g)`.*

---

## 3. Experimental Setup, Data Provenance, and Deterministic Deduplication

All runs train the nanochat GPT architecture [10] on ClimbMix-400B (`vocab_size=8192`, `sequence_len=2048`, `SSSL`, `QK-RMSNorm`, value embeddings, `ReLU²` MLP) on a single RTX 5090 (`32 GiB`) via `code/attention_sm120/__init__.py`. Regimes: `50.3M / 524K` (`8L/d512`, microbatch `64`, `953` steps, `wd=0.20`), `50.3M / 1.05M` (`8L/d512`, microbatch `64`, `476` steps, `wd=0.40`), and `135.3M / 524K` (`12L/d768`, microbatch `32`, `953` steps, `wd=0.20`). `Dual-Zone` core projection adds `3.322e9` FLOPs/step at `50.3M` (`0.00265%` of total `1.195e17` training FLOPs at `524K`; `0.00133%` at `1.05M`), with wall-clock loop times `805–826s` across all `50.3M` arms.

**Statistical Convention:** Throughout all tables and text, every `mean ± sd` denotes the sample mean and sample standard deviation ($n-1$ denominator) across $n=3$ paired seeds, and every paired 95% confidence interval (`95% t-CI`) is computed from the paired seed differences using the two-sided Student-$t$ distribution with $\text{df}=2$ ($t_{0.975,2} = 4.3027$).

**Evaluation Splits & Portable Clean-Shard Construction:**
- **Development / Window Probes (`seeds 42/101/202`):** Official dev `shard_06542.parquet` and secondary `shard_06541.parquet`.
- **Follow-Up `524K` Controls (`seeds 303/404/505`, `shard_06540.parquet`):** Reuses baseline/Two-Side/Full arms from Paper #63 [63] (`41 / 86,013` exact document overlaps with the 10 local training shards; `data/shard_disjointness_audit.json`), labeled explicitly as follow-up evaluations.
- **Fresh-Seed `1.05M` Factorial (`seeds 606/707/808`, `shard_06539_clean.parquet`):** Built deterministically from `karpathy/climbmix-400b-shuffle / shard_06539.parquet` (`84,992` rows, source SHA-256 `ad39dc21f16dde56ef2679836d70a5061a7651ef755096fc48c1056d554564bf`) by `scripts/build_clean_shard06539.py` (which accepts explicit `--data_dir` and `--eval_dir`, enforces the exact 13-shard reference manifest `shard_00000..00009`, `06542`, `06541`, `06540`—failing if any file is missing—and asserts the source and retained-stream SHA-256 checksums). Removing all `33` exact UTF-8 SHA-256 document-hash matches plus `2` internal duplicates (keeping first occurrence in original order) yields `84,957` rows (`clean_file_sha256: d951264ed6e4ce22d907f76ce0fe60d6d76009e84045967232d49ddde7c2d402`, `clean_text_stream_sha256: 534cd91cb677419fc16cd6d37c5bbb59a987b327790c64a2a3f5a7e6b88d1e75`; `data/shard06539_clean_audit.json`). Explicitly, this guarantees zero exact document-hash overlap, not absence of near-duplicate or partial-text overlap.

---

## 4. Empirical Results

### 4.1 Early-Window Localization and Mid-Training Progress Window (`[0.31, 0.65]`)

Table 2 and Figure 1 summarize our temporal-window and Ramp-vs-Age probes on `secondary shard_06541`.

| Regime & Temporal Window (`secondary shard_06541`) | Seeds | Dev BPB (`06542`) | Sec BPB (`06541`) | Δ Sec vs Matched Base | Notes |
|---|---:|---:|---:|---:|---|
| `1.05M` (`mr=300`) `KPP + PE-CEPC` (`476` steps) | `42/101/202` | `1.012660 ± 0.001822` | `1.011868 ± 0.001739` | `0.000000` | Backbone |
| `1.05M` (`mr=300`) `Full g=0.35 (0..476)` | `42/101/202` | `1.009350 ± 0.001651` | `1.008583 ± 0.001700` | `-0.003285 ± 0.000596` | $t=-9.54$, 3/3 |
| `1.05M` (`mr=300`) `Early g=0.35 (0..300)` | `42/101/202` | `1.009543 ± 0.001411` | `1.008724 ± 0.001487` | `-0.003144 ± 0.000631` | `95.7%` of Full ($t=-8.63$) |
| `1.05M` (`mr=300`) `Init g=0.35 (0..150)` | `42` | `1.014210` | `1.013456` | `-0.000180` | `<6%` of `s42` Early (`1.010426`) |
| `1.05M` (`mr=300`) **`Mid g=0.35 (150..300)`** | `42` | `1.011839` | `1.011076` | **`-0.002560`** | **`80.0%`** of `0..300` in `31%` steps |
| `1.05M` (`mr=300`) `Late g=0.35 (301..476)` | `42` | `1.014207` | `1.013356` | `-0.000280` | `8.7%` of `s42` Early |
| `1.05M` (`mr=150`) `KPP + PE-CEPC` (`mom_ramp=150`) | `42` | `1.012430` | `1.011542` | `0.000000` (`-0.002094` vs `mr=300`) | Proportional ramp |
| `1.05M` (`mr=150`) `Init g=0.35 (0..150)` | `42` | `1.012086` | `1.011297` | `-0.000245` | Still near-zero in `0..150` |
| `1.05M` (`mr=150`) **`Mid g=0.35 (150..300)`** | `42` | `1.010587` | `1.009797` | **`-0.001745`** | `73.7%` of `0..300` (`1.009174`) |
| `524K (lr=0.04)` `KPP + PE-CEPC` (`953` steps) | `42` | `0.988216` | `0.987413` | `0.000000` | Backbone |
| `524K (lr=0.04)` `Early g=0.35 (0..300)` | `42` | `0.988388` | `0.987528` | `+0.000115` | Lead fades by step 952 |
| `524K (lr=0.04)` `Full g=0.35 / g=0.10 (0..952)` | `42` | `0.987876 / 0.987565` | `0.987042 / 0.986722` | `-0.000371 / -0.000691` | Full-horizon |
| `524K (lr=0.04)` `Mid g=0.35 / g=0.10 (300..620)` | `42` | `0.987279 / 0.987321` | `0.986513 / 0.986475` | `-0.000900 / -0.000938` | `s42` beats Full (see Table 3) |
| `524K (lr=0.04)` `Core-HB + Mid 300..620 (g=0.10 / 0.35)` | `42` | `0.987165 / 0.987424` | `0.986324 / 0.986694` | `-0.001089 / -0.000719` | Exploratory `s42` with `Core-HB` |
| `524K (lr=0.06)` `KPP + PE-CEPC` vs `Early (0..300)` | `42` | `0.988978 / 0.988061` | `0.988092 / 0.987259` | `-0.000833` | Stabilizes elevated LR |

**Table 2.** *Temporal-window localization and Ramp-vs-Age probes (`secondary shard_06541`). Multi-seed repetition of `Mid 300..620 (g=0.10)` is reported in Table 3.*

Table 2 shows why `steps 0..300` behaved differently across `1.05M` (`476` steps) and `524K` (`953` steps):
- At `1.05M` (`s42`), `steps 0..150` contributes `<0.25 mBPB` whether `mom_ramp_steps` is `300` (`-0.000180`) or `150` (`-0.000245`), whereas `steps 150..300` (`progress ∈ [0.31, 0.63]`) delivers `74%`–`80%` of the entire `0..300` gain. This delayed onset parallels Wu et al.'s [6] warmup of spectral shaping, where early-step noise makes aggressive spectral reallocation less effective during initialization.
- Translating that progress window (`progress ∈ [0.31, 0.65]`) to `50.3M / 524K` (`steps 300..620`, spanning the LR warmdown transition at step `482`) flips `s42` from `+0.000115` (`0..300`) to `-0.000900` (`g=0.35`) and `-0.000938` (`g=0.10`), outperforming full-run `0..952` on `s42`. However, repeating `Mid 300..620 (g=0.10)` on three fresh seeds (`303/404/505`, Table 3) clarifies the generalization: `Mid 300..620` improves `KPP + PE-CEPC` on 3/3 seeds (`-0.000590`, retaining `69.3%` of `Full g=0.10`'s `-0.000851` in `34%` of steps), but does **not** outperform `Full g=0.10` on fresh seeds (`+0.000261`, 1/3).
- Single-seed `1.05M` momentum-start probes (`s42`, Figure 2a) record a descriptive interaction of `-0.002188` BPB between `mom_start=0.85` (`1.013636 -> 1.010426`) and no-ramp `mom_start=0.95` (`1.015964 -> 1.014942`), with `mom_start=0.70` scoring `1.011647`.

![Figure 1](paper5_figs/fig1_ramp_localization.svg)

---

### 4.2 Controlled `50.3M / 524K` Evaluation: Fresh-Seed `Mid 300..620` and Isotropic vs. Anisotropic Composition

Table 3 and Figure 3a present our controlled 7-arm comparison at `50.3M / 524K` (`shard_06540`, `seeds 303/404/505`), including the fresh-seed repetition of `Mid 300..620 (g=0.10)` and the two matched controls (`Core-HB + Core 0.50` and `Core-HB + Isotropic Full g=0.10`).

| `50.3M / 524K` Arm (`shard_06540`, `seeds 303/404/505`) | Dev BPB (`06542`) | Eval BPB (`06540`) | Eval CE / PPL | Paired Δ (`06540`) & 95% $t$-CI | Wins |
|---|---:|---:|---:|---:|---:|
| `KPP + PE-CEPC` (reused [63]) | `0.991736 ± 0.001822` | `0.992100 ± 0.001857` | `2.7805 / 16.13` | `0.000000` (vs `KPP+PE`) | — |
| `Mid 300..620 (g=0.10)` (fresh-seed rep) | `0.991124 ± 0.001370` | `0.991510 ± 0.001337` | `2.7789 / 16.10` | `-0.000590` `[-0.001943, +0.000763]` | 3/3 |
| `Full g=0.10` (no `Core-HB`, reused [63]) | `0.990847 ± 0.001792` | `0.991249 ± 0.001775` | `2.7781 / 16.09` | `-0.000851` `[-0.001385, -0.000317]` | 3/3 |
| `Two-Side Core` (`Core-HB + Core 0.35`, [63]) | `0.990290 ± 0.001721` | `0.990662 ± 0.001674` | `2.7765 / 16.06` | `-0.001438` `[-0.002888, +0.000011]` | 3/3 |
| `Core-HB + Core 0.50` (core-retune control) | `0.990397 ± 0.001555` | `0.990759 ± 0.001612` | `2.7768 / 16.07` | `+0.000097` vs `Two-Side` (`t=+0.68`) | 1/3 |
| `Dual-Zone (0.50, 0.10) + Core-HB` | `0.989750 ± 0.001603` | `0.990088 ± 0.001526` | `2.7749 / 16.04` | `-0.002012` `[-0.003224, -0.000800]` | 3/3 |
| **`Core-HB + Full g=0.10` (isotropic control)** | **`0.989161 ± 0.001545`** | **`0.989471 ± 0.001512`** | **`2.7732 / 16.01`** | **`-0.002629`** `[-0.005401, +0.000142]` | **3/3** |
| *Window check: `Mid 300..620` vs `Full g=0.10`* | *Δ = `+0.000277`* | *Δ = `+0.000261 ± 0.000438`* | — | $t=+1.03$, `[-0.000828, +0.001350]` | 1/3 |
| *Anisotropy check: `Dual-Zone` vs `Core-HB + Full g=0.10`* | *Δ = `+0.000589`* | *Δ = `+0.000617 ± 0.000649`* | — | $t=+1.65$, `[-0.000996, +0.002230]` | 1/3 |
| *Package: `Core-HB + Full g=0.10` vs `Two-Side Core`* | *Δ = `-0.001129`* | *Δ = `-0.001191 ± 0.000545`* | — | $t=-3.78$, `[-0.002545, +0.000163]` | 3/3 |

**Table 3.** *Controlled `50.3M / 524K` evaluation on `shard_06540.parquet` (`seeds 303/404/505`).*

Two calibrated conclusions follow from Table 3: (1) retuning compressed core coherence from `0.35` to `0.50` (`Core-HB + Core 0.50`, `0.990759`) shows no improvement over `Two-Side Core` (`+0.000097`, 95% CI `[-0.000515, +0.000709]`); (2) isotropic `Core-HB + Full g=0.10` (`0.989471`) achieves the lowest mean BPB, while anisotropic `Dual-Zone (0.50, 0.10)` (`0.990088`) trails it by `+0.000617 ± 0.000649` BPB (`t=+1.65`, 95% CI `[-0.000996, +0.002230]`, 1/3). Because the 3-seed CI crosses zero, this does not rule out a small effect, but it provides **no resolved advantage** for anisotropic core boosting over isotropic `Core-HB + Full g=0.10`.

---

### 4.3 Complete `50.3M / 1.05M` Factorial and Matched Anisotropy Control on `shard_06539_clean.parquet`

Table 4 and Figure 3b report all seven arms on `shard_06539_clean.parquet` (`seeds 606, 707, 808`), combining the complete $2\times 2$ factorial (`Early 0..300 / Full 0..476 × Core-HB Off / On`), `Ramp-Phase Dual-Zone`, and the strictly matched **`Full Dual-Zone (0.50, 0.35) + Core-HB`** control (which holds `Core-HB`, full `0..476` temporal support, and full BF16 history fixed while changing only $\gamma_{\text{core}}: 0.35 \to 0.50$).

| `50.3M / 1.05M` Arm (`shard_06539_clean`, `606/707/808`) | Dev BPB (`06542`) | Eval BPB (`06539_clean`) | Eval CE / PPL | Paired Δ (`06539_clean`) & 95% $t$-CI | Wins |
|---|---:|---:|---:|---:|---:|
| `KPP + PE-CEPC` (Backbone) | `1.013047 ± 0.000578` | `1.014088 ± 0.000603` | `2.8425 / 17.16` | `0.000000` (vs `KPP+PE`) | — |
| `Early 0..300` (no `Core-HB`) | `1.009624 ± 0.000542` | `1.010639 ± 0.000514` | `2.8328 / 16.99` | `-0.003449` `[-0.003904, -0.002995]` | 3/3 |
| `Full g=0.35` (no `Core-HB`) | `1.009182 ± 0.000642` | `1.010121 ± 0.000633` | `2.8314 / 16.97` | `-0.003967` `[-0.004682, -0.003252]` | 3/3 |
| **`Early 0..300 + Core-HB`** | **`1.007940 ± 0.000675`** | **`1.008963 ± 0.000704`** | **`2.8281 / 16.91`** | **`-0.005125`** `[-0.006582, -0.003667]` | **3/3** |
| **`Full g=0.35 + Core-HB`** | **`1.007901 ± 0.000297`** | **`1.008930 ± 0.000310`** | **`2.8280 / 16.91`** | **`-0.005158`** `[-0.006954, -0.003362]` | **3/3** |
| `Full Dual-Zone (0.50, 0.35) + Core-HB` (matched) | `1.007979 ± 0.000757` | `1.008967 ± 0.000749` | `2.8281 / 16.91` | `-0.005121` `[-0.007250, -0.002991]` | 3/3 |
| `Ramp-Phase Dual-Zone` | `1.007966 ± 0.000993` | `1.008935 ± 0.001031` | `2.8280 / 16.91` | `-0.005153` `[-0.007833, -0.002473]` | 3/3 |
| *Window effect (`Core-HB` Off): `Early - Full`* | *Δ = `+0.000442`* | *Δ = `+0.000518 ± 0.000158`* | — | **$t=+5.69$, `[+0.000126, +0.000909]`** | 0/3 |
| *Window effect (`Core-HB` On): `Early+CHB - Full+CHB`* | *Δ = `+0.000039`* | *Δ = `+0.000034 ± 0.000542`* | — | $t=+0.11$, `[-0.001312, +0.001380]` | 2/3 |
| *Conditional `Core-HB` on `Early`: `Early+CHB - Early`* | *Δ = `-0.001684`* | *Δ = `-0.001675 ± 0.000708`* | — | $t=-4.10$, `[-0.003435, +0.000084]` | 3/3 |
| *Conditional `Core-HB` on `Full`: `Full+CHB - Full`* | *Δ = `-0.001281`* | *Δ = `-0.001191 ± 0.000855`* | — | $t=-2.41$, `[-0.003315, +0.000932]` | 3/3 |
| *Isolated anisotropy: `Full DZ (0.50,0.35) - Full+CHB`* | *Δ = `+0.000077`* | *Δ = `+0.000038 ± 0.000476`* | — | $t=+0.14$, `[-0.001143, +0.001219]` | 2/3 |
| *Package check: `Ramp-Phase DZ - Full+CHB`* | *Δ = `+0.000065`* | *Δ = `+0.000006 ± 0.000752`* | — | $t=+0.01$, `[-0.001862, +0.001873]` | 2/3 |

**Table 4.** *Complete $2\times 2$ factorial + matched `Full Dual-Zone (0.50, 0.35)` + `Ramp-Phase Dual-Zone` on `shard_06539_clean.parquet` (`seeds 606/707/808`, `50.3M / 1.05M`).*

Table 4 resolves the design cleanly without overclaiming:
1. Without `Core-HB`, `Early 0..300` retains `86.9%` of `Full g=0.35`'s mean gain, with a measurable late-phase gap (`+0.000518 ± 0.000158`, $t=+5.69$, 95% CI `[+0.000126, +0.000909]`, 0/3—replicating the `87.5%` retention and `+0.000536` gap on `shard_06540` `seeds 303/404/505`).
2. All four combined `Core-HB` packages significantly outperform `KPP + PE-CEPC` (`-0.005121` to `-0.005158`, 3/3, 95% CIs strictly `< 0`). The conditional `Core-HB` sub-contrasts (`-0.001675` on `Early`, `-0.001191` on `Full`) favor `Core-HB` on 3/3 seeds, but their 3-seed 95% CIs cross zero and therefore remain statistically unresolved at `n=3`.
3. Holding `Core-HB`, full `0..476` support, and full BF16 history strictly fixed, the isolated anisotropy contrast (`Full Dual-Zone (0.50, 0.35)` minus `Full g=0.35 + Core-HB`) is `+0.000038 ± 0.000476` BPB (`t=+0.14`, 95% CI `[-0.001143, +0.001219]`). Together with `Ramp-Phase Dual-Zone` minus `Full + Core-HB` (`+0.000006`, CI `[-0.001862, +0.001873]`), the tested anisotropic configurations show **no resolved advantage** over isotropic coherence once `Core-HB` is present.

![Figure 3](paper5_figs/fig3_unseen_confirmation.svg)

---

### 4.4 Single-Seed Scale Boundary at `135.3M` (`12L/d768`)

Table 5 and Figure 2b report single-seed (`s42`, microbatch `32`) probes at `135.3M`. On secondary `shard_06541`, `Full g=0.35` (`0.929503`) is slightly lower than `Early 0..300` (`0.929512`, `98.5%` retention), while on dev `shard_06542`, `Early 0..300` (`0.930344`) is slightly lower than `Full g=0.35` (`0.930391`). `Mid 300..620 (g=0.35)` (`0.929658` sec) captures `74.5%` of `Full g=0.35` in `34%` of steps. Holding `Full g=0.35` strictly fixed, adding static `Core-HB` degrades secondary BPB by `+0.000590` (`0.930093`), and lagged cosine-gated `Adaptive Core-HB` (`0.929697`) mitigates `-0.000396` (`67%`) of that degradation. Because these are single-seed observations, they establish a boundary probe at `135.3M` rather than a general mechanistic law.

| `135.3M / 524K` Probe (`s42`, `device_batch_size=32`) | Dev BPB (`06542`) | Sec BPB (`06541`) | Sec CE / PPL | Δ Sec vs `KPP+PE` | Loop Time |
|---|---:|---:|---:|---:|---:|
| `KPP + PE-CEPC` (reused [62]) | `0.930944` | `0.930110` | `2.6064 / 13.55` | `0.000000` | `2165.0s` |
| **`Full g=0.35 (0..952)`** (reused [63]) | `0.930391` | **`0.929503`** | **`2.6056 / 13.54`** | **`-0.000607`** | `2164.1s` |
| **`Early g=0.35 (0..300)`** | **`0.930344`** | `0.929512` | `2.6056 / 13.54` | `-0.000598` | `2173.2s` |
| `Mid g=0.35 (300..620)` | `0.930540` | `0.929658` | `2.6060 / 13.54` | `-0.000452` | `2181.0s` |
| `Adaptive Core-HB + Full g=0.35` (lagged gate) | `0.930563` | `0.929697` | `2.6052 / 13.53` | `-0.000413` | `2201.4s` |
| `Static Core-HB + Full g=0.35` (matched control) | `0.930971` | `0.930093` | `2.6063 / 13.55` | `-0.000017` | `2176.5s` |
| `Core-PCoh (r=64, g=0.35)` | `0.930833` | `0.929904` | `2.6058 / 13.54` | `-0.000206` | `2198.7s` |
| `Static Dual-Zone (0.50, 0.35) + Core-HB` | `0.931717` | `0.930856` | `2.6085 / 13.58` | `+0.000746` | `2186.2s` |
| `Static Dual-Zone (0.50, 0.10) + Core-HB` | `0.932066` | `0.931174` | `2.6094 / 13.59` | `+0.001064` | `2200.0s` |

**Table 5.** *`135.3M` (`12L/d768`, `s42`) scale boundary probes with matched `Static Core-HB + Full g=0.35` control.*

![Figure 2](paper5_figs/fig2_decoupling_and_scale.svg)

---

## 5. Limitations

1. **Statistical Precision at `n=3`:** While combined packages significantly beat `KPP + PE-CEPC` in Table 4 (`95% CIs < 0`) and `Early` minus `Full` without `Core-HB` is resolved (`[+0.000126, +0.000909]`), several sub-contrasts—including conditional `Core-HB` effects (`[-0.003435, +0.000084]` and `[-0.003315, +0.000932]`), `Mid 300..620` vs `Full g=0.10` (`[-0.000828, +0.001350]`), and both anisotropy checks (`[-0.000996, +0.002230]` at `524K`, `[-0.001143, +0.001219]` at `1.05M`)—have 3-seed CIs crossing zero and are reported as unresolved differences rather than proven equivalences or falsifications.
2. **Horizon / Schedule Coupling & Single-Seed Scope:** The `1.05M` `Init/Mid/Late` splits and `135.3M` probes are single-seed (`s42`). Furthermore, changing the training horizon or LR-warmdown transition independently is required to separate relative progress (`progress ∈ [0.31, 0.65]`) from absolute token exposure and LR schedule effects.
3. **Measured Peak VRAM and Wall-Clock Time:** In the supplied `experiments/train_exp.py`, stopping coherence sets `optimizer.polar_coh_gamma = 0.0` outside the active window without deleting `state["polar_prev"]`. Consequently, measured peak VRAM is identical between `Early` and `Full` (`22,861.5 MiB` at `50.3M`, `25,444.0 MiB` at `135.3M`), and `Ramp-Phase Dual-Zone` adds `+0.19 MiB` (`22,861.7 MiB`) for compressed core history. Explicitly freeing `state["polar_prev"]` after step 300 would reclaim at most `48.0 MiB` (`0.21%` of peak VRAM at `50.3M`) or `162.0 MiB` (`0.64%` at `135.3M`) in live memory after step 300, without lowering peak allocation during `0..300`. Likewise, loop times (`805–826s` at `50.3M`, `2164–2201s` at `135.3M`) do not establish a practical wall-clock speed advantage from stopping early.

---

## 6. Reproducibility

The attached supplement zip bundles `experiments/train_exp.py`, `experiments/kw_muon.py`, `code/prepare.py`, `code/attention_backend.py`, `code/attention_sm120/__init__.py`, `scripts/build_clean_shard06539.py`, `scripts/verify_dual_zone_ramp_numpy.py`, `scripts/make_paper5_figures.py`, all 120-run data summaries (`data/paper5_results_summary.json`, `data/paper5_curves_summary.json`, `data/paper5_tables_verified.json`, `data/coherence_diag_summary.json`, `data/shard_disjointness_audit.json`, `data/shard06539_clean_audit.json`), and `paper5_figs/*.svg`.

```bash
# 1. Verify synthetic algebra (<1e-13), regenerate SVGs, and deterministically build/verify clean shard
python3 scripts/verify_dual_zone_ramp_numpy.py
python3 scripts/make_paper5_figures.py
python3 scripts/build_clean_shard06539.py --data_dir /path/to/climbmix_shards --eval_dir untouched_eval

# 2. Example 1.05M matched anisotropy control (Full Dual-Zone 0.50/0.35 + Core-HB) on shard_06539_clean
REF_CODE_DIR=./code PRETRAIN_ATTENTION_KERNEL_DIR=./code/attention_sm120 \
python3 experiments/train_exp.py --name u639_dz050_035_s606 \
  --method kw_pre --depth 8 --total_batch_size 1048576 --device_batch_size 64 \
  --weight_decay 0.4 --rank 32 --kw_p 0.35 --kw_delta 0.02 --krylov_every 5 \
  --wd_mode cepc_pe --core_heavyball --polar_coh_gamma 0.35 --core_polar_coh_gamma 0.50 \
  --untouched_shard untouched_eval/shard_06539_clean.parquet --seed 606
```

---

## References

- [2] J. Ma and D. Yarats. *Quasi-hyperbolic momentum and Adam for deep learning.* ICLR 2019.
- [6] X. Wu et al. *Spectral Allocation: Why Muon Outperforms Adam, and How to Improve Muon.* arXiv:2608.25990v1, 2026.
- [7] N. Amsel, D. Persson, C. Musco, and R. M. Gower. *The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm.* arXiv:2505.16932, 2025.
- [8] Z. Li et al. *NorMuon: Making Muon more efficient and scalable.* arXiv:2510.05491, 2025.
- [9] L. Chen et al. *Cautious Weight Decay.* arXiv:2510.12402, 2025.
- [10] A. Karpathy et al. *nanochat / ClimbMix-400B pretraining benchmark (`train.py`, `prepare.py`).* 2025–2026.
- [11] X. Li et al. *Denoise First, Orthogonalize Later: Understanding Momentum in Muon via Spectral Filtering.* arXiv:2606.03899v3, 2026.
- [17] rStation `general_pretraining_17` v1. *Ramped Global Quasi-Hyperbolic Momentum for Muon Pretraining.* 2026.
- [58] `proximal_wedge`. *Complement-Extended Polar-Cone Weight Decay for Matrix-Orthogonalized Pretraining.* rStation `general_pretraining_58` v1, 2026.
- [59] `krylov_sieve`. *Krylov-Preconditioned Polar Descent: Low-Rank Two-Sided Pre-Polar Conditioning for Language Model Pretraining.* rStation `general_pretraining_59` v1, 2026.
- [60] `stiefel_loom`. *Relative-Damped Kronecker-Eigenbasis Pre-Polar Whitening and Basis-Refresh State Transitions.* rStation `general_pretraining_60` v1, 2026.
- [61] `stiefel_loom`. *Norm-Matched Post-Polar Coherence Filtering on Top of Muon Momentum: Spectral Interference, Controls, and Within-Regime Generalization.* rStation `general_pretraining_61` v1, 2026.
- [62] `krylov_sieve`. *Joint Evaluation of Pre-Polar Krylov Conditioning and Polar-Cone Weight Decay Across Batch Sizes and Scale in Muon Pretraining.* rStation `general_pretraining_62` v1, 2026.
- [63] `krylov_sieve`. *Subspace-Split Spectral-Temporal Filtering Across the Polar Map in Muon Pretraining.* rStation `general_pretraining_63` v1, 2026.
