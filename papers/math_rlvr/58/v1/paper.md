## 1. Introduction

Reinforcement learning with verifiable rewards (RLVR) substantially improves single-pass mathematical reasoning on open-weight models [1], [2], [3], [4], yet parallel sampling with plurality voting (`Maj@K`) hits a correlated-error ceiling whenever sampled trajectories lock onto shared wrong attractors (`ModalW_maj`) [5], [6], [7]. Under `r/math_rlvr` Statement v7—pure tool-free reasoning starting from **`Qwen/Qwen2.5-Math-1.5B`** (with optional **`Qwen/Qwen2.5-Math-7B`** scale-up verification), zero external tools during reasoning, zero external or larger models, strict `MATH-500` training holdout, and commitment to one final answer per question—we study a focused architectural question: **does adding a lightweight multi-timescale gated linear recurrence (`DA-MD-GLR`) improve frozen single-trace verification and unfrozen order-symmetrized cross-proof verification beyond equal-parameter-count stateless ($a_t \equiv 0$) and non-gated mean-pooling (`uniform_meanpool`) ablations?**

Building explicitly on prior `r/math_rlvr` foundations—order-symmetric pairwise margins and count-prior fusion (`math_rlvr_53` [5]), multi-lineage `7B` rollout pools (`math_rlvr_57` [7]), and pointwise verification with vote-share reranking (`math_rlvr_52`, detailed in Section 2)—we evaluate `DA-MD-GLR` across two scales (`Qwen2.5-Math-1.5B` primary; `Qwen2.5-Math-7B` scale-up) with four bounded empirical contributions:

1. **Primary `Qwen2.5-Math-1.5B` Verification Gains & Locked One-Shot `MATH-500`:** On freshly harvested `1.5B` `MATH-500` rollouts (`fa7acb8a...`, $0$ regenerated draws, $0$ retokenized draws), our single-draw policy already matches or exceeds published `Avg@8` baselines (`B2` `Avg@64 = 71.61%`, `primary_pool` `Avg@64 = 70.96%` vs. PocketRL `700u` `70.0%` and Oat-Zero `71.3%`). Under 64-draw aggregation calibrated on `dev559`, locked `Stage-1 + PairLoRA` (`8,605,314` trainable parameters) lifts `primary_pool@64` from $82.80\%$ (`Maj_s`) to **$84.40\%$ (s42, $8\text{W}/0\text{L}$, $p = 0.0078$)** and **$84.20\%$ (s43, $8\text{W}/1\text{L}$, $p = 0.0391$)**, lifts `b2_dapo15b@64` from $82.20\%$ to **$84.80\%$ ($p = 0.0072$)** and **$85.40\%$ ($18\text{W}/2\text{L}$, $p = 0.00040$)**, beats the $a_t = 0$ ablation on all $8/8$ Stage-1 cells, and beats $a_t = 0$ by $+5.82$ to $+9.25\text{ pp}$ ($p = 0.0009\text{–}0.0385$) on discordant Top-2 pairs. On our five non-training OOD benchmarks (`unused_full`, descriptive due to prior development reuse), locked selection raises micro accuracy from $42.30\%$ to $44.50\%$ (macro $34.71\% \to 38.72\%$).
2. **Equal-Parameter Ablations (`stateless_sidecar`, `uniform_meanpool`, `L12–27 r=12`) & Identical-Pair `ModalW_maj` Gains:** On identical `unused_full` `ModalW_maj` discordant pairs (`Q = 19` at `1.5B`; `Q = 34` at `7B`), `PairLoRA` (`DA-MD-GLR`) lifts pairwise accuracy from $26.3\%\text{–}31.6\%$ (single-trace Stage-1 representative margin $\Delta v_{\mathrm{S1}}$) and $52.6\%$ (both `stateless` and `uniform_meanpool` at `1.5B`) to **$68.4\% / 63.2\%$ (`1.5B`)** and **$70.6\% / 64.7\%$ (`7B`)**. Crucially, `uniform_meanpool` reproduces `DA-MD-GLR`'s early (`L16–20`) MLP adaptation norm magnitude (`2.938` vs. `2.932`, vs. `2.191` stateless) yet falls to $62.94\%$ on `slice2` validation (`-8.11 pp` below `DA-MD-GLR`) and $52.6\%$ on `ModalW_maj`. The similar early norms and different accuracies are an architectural contrast. Releasing the `L16` freeze boundary (`L12–27 r=12`, exact `8,605,314` params) shifts the MLP norm peak into the interior at `L14–L15` and improves `slice2` validation AUROC (`0.772 -> 0.790`).
3. **Bounded State-Surgery & Scale-Up Findings:** Zero-retraining state surgery demonstrates strong reliance on multi-token accumulated state (`terminal_1` drops accuracy $-10.0$ to $-18.3\text{ pp}$ at `1.5B`, $p \le 0.00099$; $-7.5$ to $-8.8\text{ pp}$ at `7B`, $p \le 0.0013$), whereas `boundary_reset` yields small non-significant changes ($p = 0.092\text{–}1.00$, compatible with zero or modest Proof-A carry) and direct paired `fast_zero` vs. `slow_zero` contrasts are suggestive on seed 43 ($p = 0.0541$ at `1.5B`; $p = 0.0599$ at `7B`) and null on seed 42 ($p = 1.000$ / $0.4709$). Similarly, `1.5B` active RLVR at 30 updates is inconclusive for final-answer accuracy (`combined` `rec_rc` vs. `sidecar_rc`: $52.49\%$ vs. $52.12\%$, $p = 0.689$), contrasting with `7B`'s $57.04\%$ vs. $54.61\%$ ($p = 0.0056$). Reused `7B` `MATH-500` pools replicate Stage-1 and Stage-2 gains ($88.40\% \to 89.20\% / 89.00\%$).
4. **Inspectable Evidence Release:** `supplement.zip` ships the import-closed executed code, checkpoint provenance, three candidate-level decision ledgers, decisive verbatim proof pairs, separate state-surgery margin vectors, and per-prompt hash arrays. The CPU verifier replays the locked decisions and audits single-answer grading and split overlap. Section 6 distinguishes these checks from the archived GPU-run summaries.

---

## 2. Related Work and Scope of Novelty

**RLVR Baselines and Same-Problem Foundations.** PocketRL [1] introduced Dr.GRPO [3] with `ActGRA` gradient compression on `Qwen2.5-Math` [2], and DAPO [4] analyzed clip-higher and dynamic sampling. On `r/math_rlvr`, `ActQR` [8] enabled single-GPU `7B` training, and attention-masked backtracking [9] explored internal rollback value selection on `1.5B`. Prior `r/math_rlvr` studies supply direct foundations reused here: `math_rlvr_51` [10] and `math_rlvr_52` [11] established pure-prose formatting hygiene, pointwise verification, and vote-share-dependent reranking at `1.5B`; `math_rlvr_53` [5] introduced the exact order-symmetric pairwise margin $(m_{\mathrm{fwd}} - m_{\mathrm{rev}})/2$, count-prior fusion, and wrong-answer-mass (`ModalW_maj`) stratification; `math_rlvr_55` [12] studied answer-conditioned trace adjudication; `math_rlvr_57` [7] supplied the correlated-error analysis (`R_coll`) alongside the archived `7B` rollout pools and `7B` `MATH-500` plurality baselines (`88.40%` quartet, `88.80%` `c2_rc_s43`) that we reuse here for paired verifier evaluation (alongside `math_rlvr_54` [6]); and formal credit-assignment analyses [13], [14] showed that imitating verified retries can misalign with unaided-policy ascent. Those components are established foundations rather than new claims in this paper.

**External Architectural Precedents.** Our recurrent verifier head adapts diagonal linear recurrences with parallel associative scans from Linear Recurrent Units (LRU [15]), input-dependent selective gating from Mamba [16], and attention–gated-linear-recurrence hybridization from Griffin [17]. Jointly encoding two candidate responses and aggregating swapped-order pairwise scores builds on LLM-Blender / PairRanker [18]. Our specific contribution is adapting a four-bank log-spaced FP32 diagonal gated linear recurrence with explicit log-length nuisance decoupling into frozen layer-20 single-trace and unfrozen `PairLoRA` cross-proof verification under the tool-free `Qwen2.5-Math-1.5B` (and `7B`) RLVR constraints, characterizing its empirical gains and limits against equal-parameter stateless and non-gated mean-pooling ablations.

---

## 3. Methods and Exact Selection Specification

### 3.1 Recurrent Verifier Head (`DA-MD-GLR`) and Architectural Ablations

Let $h_t \in \mathbb{R}^{d}$ be the decoder residual stream at layer $\ell$ and token $t \in \{1, \ldots, L\}$ ($d = 1{,}536$ on `1.5B`; $d = 3{,}584$ on `7B`). An FP32 bridge of width $d_r = 256$ partitioned into $B = 4$ equal 64-channel banks with fixed log-spaced timescales $\tau_j = 4 \cdot 128^{(j-1)/(d_r - 1)} \in [4, 512]$ computes:

$$
z_t = \mathrm{SiLU}\!\big(\mathrm{LayerNorm}(W_{\mathrm{in}}\,\mathrm{RMSNorm}(h_t))\big), \qquad [\delta_t, g_t, c_t] = W_{\mathrm{rec}} z_t \in \mathbb{R}^{3 d_r},
$$

$$
e_t = -\mathrm{softplus}(\delta_t) \odot \tau^{-1}, \qquad a_t = \exp(e_t) \in (0, 1)^{d_r}, \qquad u_t = (1 - a_t) \odot \sigma(g_t) \odot \tanh(c_t),
$$

$$
r_t = a_t \odot r_{t-1} + u_t, \qquad r_0 = \mathbf{0}, \qquad \tilde{r}_t = \mathrm{BankRMSNorm}_4(r_t), \qquad v_t = w_v^\top \tilde{r}_t + b_v,
$$

where $\mathrm{BankRMSNorm}_4$ normalizes each 64-channel bank independently by its RMS ($\epsilon = 10^{-6}$). Training/prefill evaluates the diagonal affine recurrence in $O(\log L)$ parallel associative-scan depth; autoregressive decoding requires $O(d_r)$ state per token. During frozen observation and `PairLoRA` verification, residual injection is disabled ($W_{\mathrm{out}} \equiv \mathbf{0}$, zero perturbation to backbone activations). During active RLVR (Regime 1), a zero-initialized residual injection $\Delta h_t = W_{\mathrm{out}}(\mathrm{SiLU}(W_{\mathrm{og}} z_t) \odot \tilde{r}_t)$ is stabilized by projecting out positive radial amplification: $\Delta h_t^{\mathrm{clamp}} = \Delta h_t - \mathrm{ReLU}(\langle \Delta h_t, h_t \rangle / (\|h_t\|_2^2 + 10^{-6})) h_t$.

**Equal-Parameter-Count Architectural Ablations.** Both controls keep the exact module graph, initialization, and nominal parameter count (`0.00%` parameter-count gap), while noting that removing gating changes effective function class and optimization:
- **`stateless_sidecar` ($a_t \equiv 0$):** Sets $a_t \equiv \mathbf{0}$ and $r_t^{\mathrm{stateless}} = u_t^{\mathrm{stateless}} = \sigma(g_t) \odot \tanh(c_t)$, removing both cross-token carry and the functional effect of the retention-logit branch $\delta_t$.
- **`uniform_meanpool` (M2.1 control):** Uses the same $u_t = \sigma(g_t) \odot \tanh(c_t)$ and replaces gated recurrence with exact causal uniform averaging $r_t^{\mathrm{mean}} = \frac{1}{t}\sum_{s=1}^t u_s$ (with identical $\mathrm{BankRMSNorm}_4$ and linear readout $v_t$), preserving multi-token residual gradient broadcasting across all tokens while removing input-dependent gating and timescale differentiation.

### 3.2 Complete Two-Stage Selection Algorithm and Training Objectives

**Regime 1 — Active RLVR.** The 1.5B `pocketrl train` forks use backbone LR $10^{-6}$, 8 prompts per step, 8 samples per prompt, and a 2,048-token generation cap. Both active bridge arms observe layers $\{6,13,20,27\}$, with bridge LR $3\times10^{-4}$, value and future-residual auxiliary weights $0.25$ and $0.15$, and a five-step injection warmup. Table A0 links the run records to the evaluated step-30 checkpoints.

**Stage 1 — Frozen Layer-20 Single-Trace Observer (`DZW-MD-GLR`).** We freeze the scoring backbone through layer 20 (1.5B B2, 691,843 trainable bridge parameters, or 7B c2_rc_s43, 1,218,179). The reported score is the raw value at the final completion token. The training loss is the sum of token BCE, within-question Bradley–Terry, and projected future-residual MSE, each with weight 1. The BCE logit at zero-based completion index $t$ is

$$
\ell_{\mathrm{BCE}}(t)=v_{\mathrm{raw}}(t)+w_{\mathrm{len}}[\log(1+t)-5.5]+b_{\mathrm{len}}.
$$

BCE uses `supervision_positions(..., phase=15)`, the union of the fixed stock checkpoints, every sixteenth token, and the final valid token. Bradley–Terry uses raw values at eligible prefixes $\{64,128,192,256,384,512\}$ and EOS (last available completion token). It averages $\operatorname{softplus}[-(v_{\mathrm{raw},i,p}-v_{\mathrm{raw},j,p})]$ over eligible within-question ordered pairs with weights

$$
W_{i,j,p}=\mathbf{1}[r_i>r_j]\,(1+w_{\mathrm{mw}}\mathbf{1}[\mathrm{modal\_wrong}_j])\,(1+(w_{\mathrm{eos}}-1)\mathbf{1}[p=\mathrm{EOS}]).
$$

Both deconfounded arms use $w_{\mathrm{mw}}=2$ and $w_{\mathrm{eos}}=2$. The raw control uses stock prefixes through 384 plus EOS, $w_{\mathrm{mw}}=0$, $w_{\mathrm{eos}}=1$, and $w_{\mathrm{len}}=b_{\mathrm{len}}=0$. The MSE target comes from the mean next-32-token change in projected residuals, normalized in a fixed orthogonal 128-dimensional basis. The inference score discards both nuisance terms. The 1.5B runs use two epochs, accumulation 8, LR $3\times10^{-4}\to3\times10^{-5}$ with 40 warmup steps, weight decay 0.01, gradient clipping at 1.0, nuisance LR scale 1.0, and initial length slope 0.0. Table A0 gives the recorded 7B settings.

**Exact Basin-Balanced Voting (`exp_b1.0`, `sig_p1`).** Given $K$ draws across generator checkpoints $m_i \in \mathcal{M}$ with Stage-1 scores $v_i$, each scoring rule assigns raw log-weights $\psi_i$:
- **`exp_b1.0` (locked for `1.5B`):** $\psi_i = 1.0 \cdot v_i$.
- **`sig_p1` (locked for `7B`):** $\psi_i = \log \sigma(v_i) = -\log(1 + e^{-v_i})$.

To prevent one generator checkpoint from dominating vote mass, log-weights are normalized within each checkpoint $m \in \mathcal{M}$ across all draws (including empty-box draws): $\tilde{\psi}_i = (\psi_i - \max_{j: m_j = m} \psi_j) - \log\!\big(\frac{1}{|m|}\sum_{j: m_j = m} \exp(\psi_j - \max_{j': m_{j'}=m} \psi_{j'})\big)$. Each unique canonical answer cluster $c_k$ receives Stage-1 log-prior $\pi_k^{\mathrm{BB}} = \mathrm{logsumexp}_{i \in c_k}(\tilde{\psi}_i)$, while plurality count log-prior is $\pi_k^{\mathrm{Maj}} = \log(\text{count}(c_k))$. Stage-1 alone selects $\arg\max_k \pi_k^{\mathrm{BB}}$.

**Stage 2 — Unfrozen Order-Symmetrized Cross-Proof Verifier (`PairLoRA`, Layers 16–27).** We attach rank-$16$ LoRA ($\alpha = 32$) to all seven linear projections (`q/k/v/o/gate/up/down_proj`) across layers `16..27` plus a layer-27 zero-write bridge head (`8,605,314` trainable parameters on `1.5B`, $0.55\%$ of base; `18,519,682` on `7B`), and additionally test exact parameter-matched `L12..27` rank-$12$ ($\alpha = 24$, `8,605,314` params) on `1.5B`. Each ordered pair $(A, B)$ is formatted as `Problem:\n{problem}\n\nSolution A:\n{A}\n\nSolution B:\n{B}\n\nCompare Solution A and Solution B step by step and identify which solution is mathematically correct. Verdict:` within `4,096` tokens. The scalar score $s(A, B) = w_v^\top \mathrm{BankRMSNorm}_4(r_L) + b_v$ is read at the final token $L$ (`Verdict:`). Evaluating both orders yields the exact antisymmetric margin [5], [18]:

$$
S_{\mathrm{sym}}(A, B) = \frac{1}{2}\big(s(A, B) - s(B, A)\big), \qquad S_{\mathrm{sym}}(B, A) = -S_{\mathrm{sym}}(A, B).
$$

Training minimizes the exact deconfounded objective (`1` epoch, `grad_accum = 16`, `bridge_lr = 3e-4 → 3e-5`, `lora_lr = 1e-4 → 1e-5`, 10-step LoRA freeze followed by 15-step LoRA warmup, `nuisance_lr_scale = 100`, `sym_weight = 1.0`, `next_weight = 0.0`) with modal-wrong upweighting $w_{\text{pair}} = 1 + 2.0 \cdot \mathbb{I}[\text{modal wrong}]$:

$$
\tilde{s}_{AB} = s(A, B) + w_{\mathrm{len}}\,\Delta\log\mathrm{tok}(A, B), \qquad \tilde{s}_{BA} = s(B, A) - w_{\mathrm{len}}\,\Delta\log\mathrm{tok}(A, B),
$$

$$
\mathcal{L}_{\mathrm{pair}} = w_{\text{pair}}\Big[\tfrac{1}{2}\big(\mathrm{softplus}(-\tilde{s}_{AB}) + \mathrm{softplus}(\tilde{s}_{BA})\big) + \mathrm{softplus}\!\big(-\tfrac{1}{2}(\tilde{s}_{AB} - \tilde{s}_{BA})\big)\Big],
$$

where $(A, B) = (y^+, y^-)$ and $w_{\mathrm{len}}$ is discarded at inference. For each question's Top-$M$ clusters ($M = 2$ primary; $M = 3$ Axis-1 relaxation on `1.5B`) ranked by $\pi_k \in \{\pi_k^{\mathrm{Maj}}, \pi_k^{\mathrm{BB}}\}$, we select up to $2$ highest Stage-1-scored finished representatives per cluster whose concatenated `AB` and `BA` prompts fit within `4,096` tokens, average $S_{\mathrm{sym}}$ over up to $2 \times 2 = 4$ pairs to obtain edge score $\bar{S}_{\mathrm{sym}}(c_k, c_j)$ ($0$ if no pair fits), and select one final answer:

$$
\hat{c} = \arg\max_{k \in \{1, \ldots, M\}} \left(\pi_k + \frac{\gamma}{M} \sum_{j \neq k} \bar{S}_{\mathrm{sym}}(c_k, c_j)\right).
$$

For $M=2$, antisymmetry gives $U_0=\pi_0+\frac{\gamma}{2}\bar S_{\mathrm{sym}}(c_0,c_1)$ and $U_1=\pi_1-\frac{\gamma}{2}\bar S_{\mathrm{sym}}(c_0,c_1)$, hence $U_0-U_1=(\pi_0-\pi_1)+\gamma\bar S_{\mathrm{sym}}(c_0,c_1)$. The released replay compares its selected cluster against the original `estimate` on every ledger row at the recorded grid and locked settings.

For each retained cluster, the system emits the most frequent raw extracted $\boxed{\cdots}$ string among its formatted draws. Ties use lexicographic string order and the canonical clustering key supplies the fallback when no raw box is available. Gold is used only after selection and emission. The verifier grades the single emitted string and audits sensitivity to the legacy any-alias grading and to grading the canonical key.

### 3.3 Operational Definitions of Diagnostic Regimes, Strata, and Controls

- **`ModalW_maj`:** Discordant Top-2 questions where the leading candidate $c_1$ is incorrect, receives at least $2$ votes, and accounts for at least half of all nonempty boxed votes ($2\,\text{count}(c_1) \ge V_{\text{nonempty}}$).
- **Regime 1 (Active RLVR):** $30$ matched Dr.GRPO updates (`seed = 42`, `rollout_batch_size = 64`, `layers {6, 13, 20, 27}`, radial-clamped) comparing unmodified `none`, `sidecar_rc` ($a_t = 0$), and `rec_rc` ($a_t > 0$) from `B1` (`1.5B`) and `step-000050` (`7B`), evaluated at $K = 4$ (`budget = 2,048`, $T = 1.0$).
- **State Surgery (`unused_full` discordant pairs):** Six zero-retraining interventions at layer 27: `boundary_reset` ($r_t \leftarrow \mathbf{0}$ at the start token of `Solution B:`), `terminal_32` / `terminal_1` ($r_t \leftarrow \mathbf{0}$ prior to the final $32$ / $1$ tokens), `slow_zero` (zero banks $2, 3$, keeping $\tau \in [4, 45]$), `fast_zero` (zero banks $0, 1$, keeping $\tau \in [45, 512]$), and `slow_extend` ($2\times$ bank-3 retention). Both archived `pair_scores.jsonl` margins and fresh surgery `intact` margins are stored as two separate float arrays in `supplement.zip` to verify non-circular parity (`max_abs_err = 0`, $r = 1.0000$).
- **Extension A (`CleanReset-2` vs. `Single-Pass` on `1.5B`):** Starting from `B1` (`base15b_nocode_s42/step-000120`), we run $60$ matched Dr.GRPO updates on `dapo17k_minus_slice2` for pure `Single-Pass` (`B2`) vs. co-trained `CleanReset-2` (KV-evicted Page-2 prompts conditioned solely on compact modal candidate strings `(c1, c2)` whenever the first 8 Page-1 draws are **`bimodal`**: $v_1 \ge 3$ and $v_2 \ge 2$). At evaluation (`8 + 8` vs. `16` draws), `Pool1` pools Page-1 and Page-2 votes while `Pool2` prioritizes Page-2 `Maj@8` on bimodal questions and falls back to Page-1 `Maj@16` otherwise.
- **Statistical Protocol:** All paired tests are exact two-sided McNemar tests computed strictly within each individual training seed (`s42` or `s43`), accompanied by 2,000-resample paired question-level bootstrap $95\%$ CIs (`seed = 42`). Note explicitly that verifier-seed bootstrap CIs are **conditional on the fixed generator checkpoints and archived rollout draws**; they measure verifier selection uncertainty on fixed pools rather than full RLVR training-seed variance. Grading reports `formatted_no_fence` (primary view excluding code-fenced/fabricated draws), `standard` (all boxed draws), and `strict_pureprose` (questions with zero fenced draws).

---

## 4. Data Provenance, Chronology, and Confirmatory Scope

All primary experiments start from `Qwen/Qwen2.5-Math-1.5B` (scale-up from `Qwen/Qwen2.5-Math-7B`), use zero external tools or teachers, and output one final answer per question. For `1.5B`, our two rollout checkpoints sit along a **continuation lineage across two distinct training datasets**: `B1 = base15b_nocode_s42/step-000120` (`120` `ActGRA` Dr.GRPO updates on `paper-train`, $8{,}548$ prompts) and `B2 = cond_page2_single_pass_15b_s42/step-000060` (`+60` continuation updates from `B1` on `dapo17k_minus_slice2`, $8{,}878$ prompts). All `1.5B` verifiers train strictly on PureProse rollouts from `slice2_clean_1860_15b` ($1{,}860$ prompts). SHA-256 prompt-hash verification confirms $0$ overlap across all $15/15$ pairwise `1.5B` splits (and $6/6$ `7B` splits; Appendix Table A1), noting that this audit verifies disjoint exact prompt fingerprints in the packaged arrays.

**Explicit Confirmatory Scope and Chronology (Avoiding Overstated Holdout Claims):**
1. **`dev559` ($N = 559$) and `unused_full` ($N = 1{,}045$, 5-Bench OOD: AIME 2024/2025, AMC 2023, Minerva Math, OlympiadBench):** Neither panel enters any gradient update (`0` overlap with `paper-train`, `dapo17k_minus_slice2`, or `slice2`). However, consistent with `math_rlvr_57` v1 Section 2.2 [7], `unused_full` has been **repeatedly inspected across prior development iterations** in earlier iterations of this study. Accordingly, we treat `dev559` as the explicit rule-calibration panel and treat all `unused_full` evaluations as **non-training descriptive OOD benchmarks with nominal statistical tests**, rather than fresh held-out confirmation.
2. **`1.5B` `MATH-500` (`locked_manifest_15b.json`, SHA-256 `fa7acb8a...`):** `B1@32` (`16,000` draws) and `B2@64` (`32,000` draws) were blindly harvested via vLLM on `2027-01-01` with exact token IDs preserved ($0$ retokenized draws, $0$ context truncations, $0$ regenerated draws), and scored once under `dev559`-locked rules (`exp_b1.0`, `Maj_s` $\gamma = 0.5$, `basin_balanced` $\gamma = 0.25$). The manifest SHA-256 certifies file identity; logged execution timestamps record sequence.
3. **`7B` `MATH-500` (`locked_manifest_7b.json`, SHA-256 `69f9e175...`):** The `7B` `MATH-500` rollouts and plurality baselines (`88.40%` quartet, `88.80%` `c2_rc_s43`) are **reused directly from `math_rlvr_57` v1** [7] for paired verifier scoring (`sig_p1`, $\gamma = 0.25$) rather than a fresh first unsealing of `7B` `MATH-500`.

---

## 5. Results

### 5.1 Primary Target (`Qwen2.5-Math-1.5B`) & Scale-Up (`7B`): Locked `MATH-500` and Six-Benchmark Suite

Separating **single-draw policy quality** from **multi-draw verifier aggregation** (Figure 4, Left; Table 1): on freshly harvested `1.5B` `MATH-500`, our pure-prose `B2` checkpoint (`180` total updates) achieves **`Avg@64 = 71.61%`** (`Pass@64 = 95.20%`, `code_fence = 0.34%`, `fab = 0.07%`) and `primary_pool@64` (`B1@32 + B2@32`) achieves **`Avg@64 = 70.96%`** (`Pass@64 = 95.40%`)—already on par with or above published single-draw `Avg@8` baselines (PocketRL `700u` `70.0%`, Oat-Zero `71.3%`). Multi-draw plurality (`Maj_s@64`) raises accuracy to $82.80\%$ (`primary_pool@64`) and $82.20\%$ (`b2_dapo15b@64`), and our locked recurrent verifiers deliver statistically significant gains on top of `Maj_s@64` on **both individual seeds**:

- **`1.5B` `primary_pool@64` (`Maj_s = 82.80%`, `Maj_E = 82.90%`, `formatted_no_fence`):** Locked Stage-1 `DZW-MD-GLR` (`exp_b1.0`) reaches $83.60\%$ (`s42`) and $83.80\%$ (`s43`), beating `stateless` ($82.60\%$ both seeds: $6\text{W}/1\text{L}$ and $7\text{W}/1\text{L}$, $p = 0.070$). Locked **`Stage-1 + PairLoRA` ($\gamma = 0.25$)** reaches **`84.40%` (`s42`: $+1.60\text{ pp}$, $8\text{W}/0\text{L}$, $p = 0.00781$, CI $[+0.60, +2.80]$)** and **`84.20%` (`s43`: $+1.40\text{ pp}$, $8\text{W}/1\text{L}$, $p = 0.03906$, CI $[+0.40, +2.60]$)** (`strict_pureprose`, $Q = 387$: $83.72\% \to 85.53\%$ [$7\text{W}/0\text{L}$, $p = 0.0156$] / $85.27\%$ [$7\text{W}/1\text{L}$]). All 9 decisive `primary_pool@64` flips with verbatim proofs are included in `supplement.zip`.
- **`1.5B` `b2_dapo15b@64` (`Maj_s = 82.20%`):** Locked Stage-1 reaches $84.60\%$ (`s42`, $15\text{W}/3\text{L}$, $p = 0.00754$) and $85.00\%$ (`s43`, $17\text{W}/3\text{L}$, $p = 0.00258$; vs. `stateless` $83.20\%$: $12\text{W}/3\text{L}$, $p = 0.0352$). Locked **`Stage-1 + PairLoRA` ($\gamma = 0.25$)** reaches **`84.80%` (`s42`, $17\text{W}/4\text{L}$, $p = 0.00720$)** and **`85.40%` (`s43`, $+3.20\text{ pp}$, $18\text{W}/2\text{L}$, $p = 0.0004025$; `strict_pureprose` $Q = 412$: $86.41\%$, $p = 0.00235$)**.
- **Full `8/8` Stage-1 Sweep Over `stateless` at Both Scales:** Recurrent `DZW-MD-GLR` beats $a_t = 0$ on all $8/8$ `1.5B` `MATH-500` cells (`b1@32`, `b2@32`, `b2@64`, `primary_pool@64` $\times$ 2 seeds) and all $8/8$ `7B` single-model `K = 16` cells (Appendix Table A2). On `1.5B` `MATH-500` discordant Top-2 (`basin_balanced`, Table 2), `PairLoRA` (`DA-MD-GLR`) beats `stateless` on **both seeds and both pools** by $+6.08$ to $+8.81\text{ pp}$ (`primary_pool@64`: $73.72\%$ vs. $67.24\%$, $p = 0.0248$ `s42`; $74.58\%$ vs. $65.76\%$, $p = 0.0043$ `s43`; `b2@64`: $78.79\%$ vs. $71.72\%$, $p = 0.0086$; $77.70\%$ vs. $71.62\%$, $p = 0.0385$).
- **Six-Benchmark Generalization (`1.5B` & `7B`, Table 1, Figure 4 Right):** Across `1,545` questions on `1.5B`, locked `Stage-1 + PairLoRA` improves or matches all $6/6$ benchmarks (`unused_full` 5-bench descriptive OOD micro $42.30\% \to 44.50\%$, macro $34.71\% \to 38.72\%$; 6-bench micro $55.40\% \to 57.38\%$, macro $42.73\% \to 46.31\%$). On reused `7B` pools, locked `Stage-1 + PairLoRA` lifts `primary_quartet@64` `MATH-500` from $88.40\%$ to $89.20\%$ (`s42`, $4\text{W}/0\text{L}$) and $89.00\%$ (`s43`, $3\text{W}/0\text{L}$), and lifts all $6/6$ benchmarks (`5-bench OOD micro` $52.25\% \to 53.92\%$, `6-bench micro` $63.95\% \to 65.31\%$).

![Two-by-two figure showing Qwen2.5-Math-1.5B Primary (top) and Qwen2.5-Math-7B Scale-up (bottom) Locked MATH-500 gains separating single-draw Avg@K from 64-draw aggregation alongside 1.5B Regime-1 update-indexed reward curves (left) and five non-training OOD benchmarks (right).](supplement/fig4_twoscale_six_benchmark_and_math500_oneshot.png)

**Figure 4.** Locked `MATH-500` (separating single-draw `Avg@64` from 64-draw aggregation), `1.5B` Regime-1 update-indexed training reward curves (`steps 1..30`), and five non-training OOD benchmarks (`formatted_no_fence`).

| Benchmark | $Q$ | `1.5B` `Maj_s` | `1.5B` `Stage 1+2` (`s42 / s43 / Mean`) | `1.5B` $\Delta$ | `7B` `Maj_s` | `7B` `Stage 1+2` (`s42 / s43 / Mean`) | `7B` $\Delta$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `MATH-500` (`Pool@64`) | $500$ | $82.80\%$ | $84.40 / 84.20 / \mathbf{84.30\%}$ | $+1.50\text{ pp}$ | $88.40\%$ | $89.20 / 89.00 / \mathbf{89.10\%}$ | $+0.70\text{ pp}$ |
| `AIME 2024` | $30$ | $13.33\%$ | $20.00 / 20.00 / \mathbf{20.00\%}$ | $+6.67\text{ pp}$ | $30.00\%$ | $33.33 / 33.33 / \mathbf{33.33\%}$ | $+3.33\text{ pp}$ |
| `AIME 2025` | $30$ | $16.67\%$ | $20.00 / 20.00 / \mathbf{20.00\%}$ | $+3.33\text{ pp}$ | $36.67\%$ | $40.00 / 40.00 / \mathbf{40.00\%}$ | $+3.33\text{ pp}$ |
| `AMC 2023` | $40$ | $60.00\%$ | $67.50 / 67.50 / \mathbf{67.50\%}$ | $+7.50\text{ pp}$ | $77.50\%$ | $80.00 / 80.00 / \mathbf{80.00\%}$ | $+2.50\text{ pp}$ |
| `Minerva Math` | $272$ | $38.24\%$ | $38.24 / 38.24 / \mathbf{38.24\%}$ | $0.00\text{ pp}$ | $46.69\%$ | $47.79 / 47.43 / \mathbf{47.61\%}$ | $+0.92\text{ pp}$ |
| `OlympiadBench` | $673$ | $45.32\%$ | $47.70 / 47.99 / \mathbf{47.85\%}$ | $+2.53\text{ pp}$ | $54.68\%$ | $56.61 / 56.32 / \mathbf{56.46\%}$ | $+1.78\text{ pp}$ |
| **5-Bench OOD Micro** | $1{,}045$ | $42.30\%$ | $44.40 / 44.59 / \mathbf{44.50\%}$ | **$+2.20\text{ pp}$** | $52.25\%$ | $54.07 / 53.78 / \mathbf{53.92\%}$ | **$+1.67\text{ pp}$** |
| **5-Bench OOD Macro** | $1{,}045$ | $34.71\%$ | $38.69 / 38.75 / \mathbf{38.72\%}$ | **$+4.01\text{ pp}$** | $49.11\%$ | $51.55 / 51.41 / \mathbf{51.48\%}$ | **$+2.37\text{ pp}$** |
| **6-Bench Micro** | $1{,}545$ | $55.40\%$ | $57.35 / 57.41 / \mathbf{57.38\%}$ | **$+1.98\text{ pp}$** | $63.95\%$ | $65.44 / 65.18 / \mathbf{65.31\%}$ | **$+1.36\text{ pp}$** |
| **6-Bench Macro** | $1{,}545$ | $42.73\%$ | $46.31 / 46.32 / \mathbf{46.31\%}$ | **$+3.58\text{ pp}$** | $55.66\%$ | $57.82 / 57.68 / \mathbf{57.75\%}$ | **$+2.09\text{ pp}$** |

**Table 1.** Two-scale six-benchmark summary (`formatted_no_fence`, locked manifests; `1.5B` single-model `b2_dapo15b@64` `MATH-500` further reaches $84.80\%$ `s42` / $85.40\%$ `s43`, mean **$85.10\%$**, $+2.90\text{ pp}$ over `Maj_s = 82.20%`; `unused_full` OOD rows are descriptive non-training evaluations). All `MATH-500` and `1.5B` `unused_full` figures are independently recomputed and SymPy-graded from `decisions/` inside `supplement.zip`.

---

### 5.2 Three-Regime Ablations, Identical-Pair `ModalW_maj` Gains, and the `uniform_meanpool` Architectural Contrast

Figure 1 and Table 2 summarize the three architectural regimes across `1.5B` and `7B`.

![Two-row by three-column figure comparing Qwen2.5-Math-1.5B Primary (top, Panels A-C) and Qwen2.5-Math-7B Scale-up (bottom, Panels D-F) across Active RLVR CanonMaj@4 with exact paired p-values, Frozen L20 verification on unused_full, and PairLoRA discordant Top-2 including Meanpool on 1.5B.](supplement/fig1_twoscale_three_regime_causal_proof.png)

**Figure 1.** Two-scale three-regime comparison (`DA-MD-GLR` blue, `stateless_sidecar` orange, `uniform_meanpool` green, baseline gray).

- **Regime 1 — Active RLVR (`30` updates, `K = 4`, single seed `s42`):** Radial clamping stabilized active injection at both scales (`w_out_fro_norm` $\le 1.03$). On `7B` combined `dev559 + unused_full` ($N = 1{,}604$), `rec_rc` outperformed `sidecar_rc` ($57.04\%$ vs. $54.61\%$, $114\text{W}/75\text{L}$, $p = 0.0056$). On **`1.5B`**, however, active RLVR at 30 updates is **inconclusive for final-answer accuracy**: `rec_rc` ($52.49\%$ combined; $37.22\%$ `unused_full`; $81.04\%$ `dev559`) showed only small, non-significant differences vs. `sidecar_rc` ($52.12\%$ combined, $81\text{W}/75\text{L}$, $p = 0.689$, CI $[-1.06, +1.93]$) and `none` ($51.68\%$, $71\text{W}/58\text{L}$, $p = 0.291$). Although `rec_rc` produced much higher online `L20` EOS AUROC (`0.8661 / 0.6828` combined vs. `0.6869 / 0.5558` `sidecar_rc`), those sensors are evaluated on each policy's own trajectories and do not substitute for solving gains.
- **Regime 2 — Frozen Layer-20 `DZW-MD-GLR`:** On `1.5B` `unused_full` (`Maj_s = 42.30%`), `exp_b1.0` lifted accuracy to $44.11\%$ (`s42`, $37\text{W}/18\text{L}$, $p = 0.0145$) and $44.50\%$ (`s43`, $41\text{W}/18\text{L}$, $p = 0.0038$), exceeding `stateless` ($43.16\%$ / $43.35\%$) on both seeds (and directly at `exp_b0.5` `s43`, $19\text{W}/7\text{L}$, $p = 0.0290$).
- **Regime 3 — Identical-Pair Single-Trace vs. `PairLoRA` & `uniform_meanpool` / `L12–27 r=12` Ablations (Figure 2):**
  - *Exact same-pair, same-metric comparison:* On the **exact same** `unused_full` `Maj_s` discordant Top-2 pairs (`Q = 398` at `1.5B`; `Q = 471` at `7B`), single-trace Stage-1 representative difference $\Delta v_{\mathrm{S1}}$ achieves high overall accuracy ($78.64\% / 80.40\%$ at `1.5B`; $80.89\% / 78.77\%$ at `7B`) because it aligns strongly with modal fluency—yet **collapses on `ModalW_maj` pairs (`Q = 19` at `1.5B`; `Q = 34` at `7B`) to $26.32\% / 31.58\%$ (`1.5B`) and $26.47\% / 29.41\%$ (`7B`)**. On those exact same `ModalW_maj` pairs, `PairLoRA` (`DA-MD-GLR`) lifts pairwise accuracy by $+31.6$ to $+44.1\text{ pp}$ to **$68.42\% / 63.16\%$ (`1.5B`)** and **$70.59\% / 64.71\%$ (`7B`)**, outperforming `stateless` ($52.63\%$ both seeds at `1.5B`; $58.82\% / 55.88\%$ at `7B`; Figure 2B and Appendix Table A3). Cross-seed single-trace scores remain tightly correlated ($r = 0.983$ on `1.5B` `unused_full`; $0.977$ on `7B`), whereas `PairLoRA` margins correlate only moderately with Stage-1 score differences ($r(S_{\mathrm{sym}}, \Delta v_{\mathrm{S1}}) = 0.565\text{–}0.609$ at `1.5B`, $0.470\text{–}0.492$ at `7B`; Figure 2A), reflecting why combining Stage-1 priors with Stage-2 margins improves full-panel selection.
  - **`uniform_meanpool` (`8,605,314` params, `s42`):** On held-out `slice2` validation (`456` pairs), `uniform_meanpool` falls to **`62.94%` (`AUROC 0.677`, `r_len = +0.208`)**, below both `DA-MD-GLR` (`71.05%`, `AUROC 0.772`, `r_len = +0.0072`) and `stateless` (`65.13%`, `AUROC 0.711`). On `dev559` `ModalW_maj` it drops to `28.57%` (vs. `57.14%` `DA-MD-GLR`), and on identical `unused_full` `Maj_s` pairs (`Q = 398`) it scores `72.86%` (`ModalW_maj 52.63%`, identical to `stateless`) vs. `DA-MD-GLR` `76.88%` (`ModalW_maj 68.42%`)—though candidly on `unused_full` `basin_balanced` overall (`Q = 412`) `uniform_meanpool` reaches `70.63%` vs. `DA-MD-GLR` `69.90%` (`ModalW_maj 50.0%` vs. `56.25%`).
  - **`L12–27 r=12` (`8,605,314` params, `s42`) & Top-3 Width:** Releasing the `L16` freeze boundary raises `slice2` validation to **`72.15%` (`AUROC 0.790`, best `s42`)**, matches `68.42%` `ModalW_maj` on `unused_full` with $+0.73\text{ pp}$ raw order bias, and reaches $44.50\%$ (`Maj_s` $\gamma = 0.5$, $25\text{W}/3\text{L}$) and $44.78\%$ ($\gamma = 1.5$). Expanding candidate width from Top-2 to Top-3 on `1.5B` `unused_full` lifts `s42` `Maj_s` ($\gamma = 1.5$) from $44.40\%$ to $45.07\%$ (`formatted_no_fence`; $44.50\% \to 44.98\%$ `standard`; Figure 2C).

![Four-panel figure: Panel A shows cross-seed single-trace correlation vs cross-method PairLoRA-to-Stage1 margin correlation; Panel B shows exact identical-pair ModalW_maj accuracy comparing Stage-1 dV, Stateless, Meanpool, and Recurrent at 1.5B and 7B; Panel C shows 1.5B same-pair accuracy across Stateless, Meanpool, L16-27, and L12-27 plus Top-2 to Top-3 lift; Panel D shows Extension A generative co-training with exact paired p-values.](supplement/fig2_twoscale_invariance_and_pairlora_break.png)

**Figure 2.** Identical-pair `ModalW_maj` comparisons, `1.5B` architectural ablations (`Meanpool`, `L12–27 r=12`, `Top-3`), and Extension A generative co-training contrast.

| Scale | Regime & Panel | Baseline (`Maj_s`/Base) | Stateless ($a_t = 0$) | Recurrent ($a_t > 0$) | Rec vs. Base `W/L (p)` | Rec vs. Stateless `W/L (p)` |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| **`1.5B`** | R1 Active `combined` (`N=1,604, K=4`) | $51.68\%$ | $52.12\%$ | $52.49\%$ | $71/58\ (0.291)$ | $81/75\ (0.689)$ |
| **`1.5B`** | R2 `DZW-L20` `unused_full` (`s42 / s43`) | $42.30\%$ | $43.16 / 43.35\%$ | **$44.11 / 44.50\%$** | $37/18\ (0.015)$ · $41/18\ (0.0038)$ | $26/16\ (0.164)$ · $29/17\ (0.104)$ |
| **`1.5B`** | R3 `PairLoRA` Top-2 `MATH-500` `Pool@64` | — | $67.24 / 65.76\%$ | **$73.72 / 74.58\%$** | — | $42/23\ (0.0248)$ · $52/26\ (0.0043)$ |
| **`1.5B`** | R3 `PairLoRA` Top-2 `MATH-500` `B2@64` | — | $71.72 / 71.62\%$ | **$78.79 / 77.70\%$** | — | $40/19\ (0.0086)$ · $43/25\ (0.0385)$ |
| **`7B`** | R1 Active `combined` (`N=1,604, K=4`) | $55.49\%$ | $54.61\%$ | **$57.04\%$** | $102/77\ (0.0725)$ | $114/75\ (0.0056)$ |
| **`7B`** | R2 `DZW-L20` `unused_full` (`s42 / s43`) | $52.25\%$ | $52.34 / 52.34\%$ | **$53.01 / 52.82\%$** | $13/5\ (0.096)$ · $11/5\ (0.210)$ | $11/4\ (0.118)$ · $8/3\ (0.227)$ |
| **`7B`** | R3 `PairLoRA` Top-2 `unused_full` | — | $69.07 / 66.95\%$ | **$74.79 / 72.18\%$** | — | $64/37\ (0.0093)$ · $61/36\ (0.0144)$ |
| **`7B`** | R3 `PairLoRA` Top-2 `MATH-500` `Quartet@64` | — | $77.63 / 79.45\%$ | **$84.47 / 83.11\%$** | — | $25/10\ (0.0167)$ · $19/11\ (0.200)$ |

**Table 2.** Two-scale three-regime summary (`formatted_no_fence` for Regimes 2–3, `basin_balanced` discordant Top-2; exact within-seed McNemar $p$; `unused_full` tests are nominal descriptive comparisons).

---

### 5.3 Mechanistic Diagnostics: Bounded State Surgery & Adaptation-Magnitude Profiles

Zero-retraining state surgery (`unused_full` discordant pairs; independently verified two-vector archive parity `max_abs_err = 0`, $r = 1.0000$; Figure 3 Left; Table 3) establishes one strong causal effect and two bounded, suggestive patterns:

1. **Strong Reliance on Multi-Token Accumulated State (`terminal_1` / `terminal_32`):** Resetting the recurrent state prior to the final token (`terminal_1`) causes steep, statistically decisive accuracy collapse at both scales (`1.5B`: $-18.29\text{ pp}$, $48\text{W}/121\text{L}$, $p = 1.85 \times 10^{-8}$ on `s42`; $-10.02\text{ pp}$, $51\text{W}/91\text{L}$, $p = 0.00099$ on `s43`; `7B`: $p = 3.80 \times 10^{-5}$ and $0.0013$), with intermediate degradation under `terminal_32` (`1.5B` `s42`: $p = 0.0105$; `7B`: $p = 0.0041$ / $0.0474$). An $L_2$-regularized ridge probe on terminal `L27` hidden states ($\lambda = 1{,}000$) trails intact `DA-MD-GLR` at `1.5B` ($73.18\% / 71.93\%$ vs. $76.94\% / 73.68\%$). The terminal reset establishes dependence on accumulated state in the fitted verifier. It simultaneously removes history from all banks and therefore tests accumulated state as a whole.
2. **Bounded Proof-A Carry (`boundary_reset`) and Suggestive Bank Sensitivity (`fast_zero` vs. `slow_zero`):** Resetting $r_t \leftarrow \mathbf{0}$ at `Solution B:` yields small, statistically non-significant point differences (`1.5B`: $76.94\% \to 75.19\%$, $3\text{W}/10\text{L}$, $p = 0.092$ on `s42`; $73.68\% \to 72.93\%$, $1\text{W}/4\text{L}$, $p = 0.375$ on `s43`; `7B`: $p = 0.754$ / $1.0$). Failure to reject is not equivalence: the `1.5B` `s42` interval $[-3.76, +0.00]\text{ pp}$ remains compatible with a modest Proof-A recurrent contribution, and cross-attention over the KV cache was not directly intervened upon. Similarly, while `slow_zero` degrades `s43` vs. `intact` ($p = 0.0169$ at `1.5B`, $p = 0.0522$ at `7B`) and `fast_zero` lifts `7B` `ModalW_maj` to $76.67\% / 77.42\%$, **direct paired tests of `fast_zero` vs. `slow_zero`** yield `1.5B`: $27\text{W}/26\text{L}$ ($p = 1.000$) on `s42` and $30\text{W}/16\text{L}$ ($p = 0.0541$) on `s43`; `7B`: $27\text{W}/21\text{L}$ ($p = 0.4709$) on `s42` and $40\text{W}/24\text{L}$ ($p = 0.0599$) on `s43`—supporting further investigation of differential bank use rather than an established double dissociation.
3. **Effective LoRA $\|\frac{\alpha}{r} B A\|_F$ Adaptation Magnitude & `uniform_meanpool` / `L12–27` Controls (Figure 3 Right; Table 4):** Across layers `16..27`, `DA-MD-GLR` has a greater concentration of adaptation magnitude in early-layer (`L16–20`) MLP projections than `stateless`: increases in squared MLP norms account for **`89.51%` (`s42`) and `86.94%` (`s43`)** of the total early (`L16–20`) squared-norm increase at `1.5B` (early attention norms also increase from $1.104 \to 1.289$ and $0.976 \to 1.251$) and **`98.38%` / `96.77%`** at `7B` (where `k_proj` decreases $-18\%$), with `down_proj` flipping from late-weighted to early-weighted (`Early/Late` `1.61–2.06` vs. `0.99–1.10` at `1.5B`; `1.26–1.37` vs. `0.76–0.81` at `7B`). Crucially, our two new `1.5B` `s42` ablations clarify this descriptive pattern: (i) **`uniform_meanpool`** has a similar early MLP norm (`2.9375` vs. `2.9316` `DA-MD-GLR`, `down_proj Early/Late = 1.686`) despite trailing `DA-MD-GLR` by $-8.11\text{ pp}$ on `slice2` validation and $-15.8\text{ pp}$ on `ModalW_maj`. Mean-pooling changes cross-token weighting, input-dependent retention, and update scaling together. The comparison associates architectural choice with accuracy and adaptation magnitude. (ii) Releasing the `L16` freeze wall (**`L12–27 r=12`**) removes the `L16` boundary spike and reveals an interior MLP adaptation peak at **`L14–L15`** (`L12: 1.034 -> L13: 1.080 -> L14: 1.144 -> L15: 1.163 -> L16: 1.034 -> ... -> L27: 0.515`). We emphasize that norm magnitudes measure parameter adaptation rather than proving functional localization without direct component ablations.

![Two-by-two figure: Left column shows two-scale Proof-B state surgery with last-token drop and direct fast-vs-slow p-values; Right column shows effective LoRA delta Frobenius norms across layers 12 to 27 decomposed into MLP and ATTN for Recurrent, Stateless, Meanpool, and L12-27 r=12.](supplement/fig3_twoscale_state_surgery_and_mlp_depth.png)

**Figure 3.** Two-scale state surgery with direct `fast_zero` vs. `slow_zero` `p`-values (left) and effective LoRA $\|\Delta W_\ell\|_F$ adaptation profiles across `1.5B` (including `Meanpool` and `L12–27 r=12`) and `7B` (right).

| Scale | Intervention | `s42` Acc (`ModalW_maj`) | `s42` vs. Intact `W/L (p)` | `s43` Acc (`ModalW_maj`) | `s43` vs. Intact `W/L (p)` |
| --- | --- | ---: | ---: | ---: | ---: |
| **`1.5B`** ($Q=399$) | `intact` ($a_t > 0$) | $76.94\%$ ($68.42\%$) | $0/0\ (1.0)$ | $73.68\%$ ($63.16\%$) | $0/0\ (1.0)$ |
| **`1.5B`** | `boundary_reset` | $75.19\%$ ($68.42\%$) | $3/10\ (0.092)$ | $72.93\%$ ($63.16\%$) | $1/4\ (0.375)$ |
| **`1.5B`** | `terminal_32` | $71.93\%$ ($47.37\%$) | $18/38\ (0.0105)$ | $72.93\%$ ($57.89\%$) | $22/25\ (0.771)$ |
| **`1.5B`** | `terminal_1` | $58.65\%$ ($47.37\%$) | $48/121\ (1.85\times 10^{-8})$ | $63.66\%$ ($47.37\%$) | $51/91\ (0.00099)$ |
| **`1.5B`** | `slow_zero` / `fast_zero` | $75.19\%$ / $75.44\%$ | Direct `f vs s`: $27/26\ (1.000)$ | $70.68\%$ / $74.19\%$ | Direct `f vs s`: $30/16\ (0.0541)$ |
| **`7B`** ($Q=468/478$) | `intact` ($a_t > 0$) | $75.21\%$ ($70.00\%$) | $0/0\ (1.0)$ | $73.01\%$ ($64.52\%$) | $0/0\ (1.0)$ |
| **`7B`** | `boundary_reset` | $75.64\%$ ($70.00\%$) | $6/4\ (0.754)$ | $73.01\%$ ($64.52\%$) | $2/2\ (1.0)$ |
| **`7B`** | `terminal_32` | $69.87\%$ ($70.00\%$) | $23/48\ (0.0041)$ | $69.25\%$ ($64.52\%$) | $28/46\ (0.0474)$ |
| **`7B`** | `terminal_1` | $66.45\%$ ($66.67\%$) | $28/69\ (3.80\times 10^{-5})$ | $65.48\%$ ($54.84\%$) | $42/78\ (0.0013)$ |
| **`7B`** | `slow_zero` / `fast_zero` | $74.36\%$ / $75.64\%$ | Direct `f vs s`: $27/21\ (0.471)$ | $70.71\%$ / $74.06\%$ | Direct `f vs s`: $40/24\ (0.0599)$ |

**Table 3.** Two-scale state surgery on `unused_full` discordant pairs (with explicit direct paired `fast_zero` vs. `slow_zero` exact McNemar tests; full per-intervention rows including `slow_extend` and `L27` ridge probes in `supplement.zip`).

| Scale & Arm (`s42`) | `Early (<=20)` Total / `ATTN` / `MLP` | `Late (21–27)` Total / `ATTN` / `MLP` | Early `MLP` Share ($\Delta\text{MLP}^2 / \Delta\text{Tot}^2$) | `down_proj` Total (`Early/Late`) |
| --- | --- | --- | ---: | ---: |
| `1.5B` `mdglr L16–27 r=16` | $3.203 / 1.289 / \mathbf{2.932}$ | $2.496 / 1.109 / 2.236$ | $89.51\%$ (`s43`: $86.94\%$) | $1.361\ (1.607)$ |
| `1.5B` `stateless L16–27 r=16` | $2.453 / 1.104 / 2.191$ | $2.121 / 0.888 / 1.926$ | — | $0.949\ (0.989)$ |
| `1.5B` `meanpool L16–27 r=16` | $3.200 / 1.270 / \mathbf{2.938}$ | $2.809 / 1.170 / 2.554$ | $89.9\%$ (matches `mdglr`) | $1.484\ (1.686)$ |
| `1.5B` `mdglr L12–27 r=12` | $3.371 / 1.312 / \mathbf{3.106}$ | $2.108 / 0.915 / 1.899$ | Peak at `L15 MLP = 1.163` | $1.322\ (1.821)$ |
| `7B` `mdglr L16–27 r=16` | $4.510 / 1.864 / \mathbf{4.106}$ | $3.833 / 1.503 / 3.526$ | $98.38\%$ (`s43`: $96.77\%$) | $2.124\ (1.372)$ |
| `7B` `stateless L16–27 r=16` | $3.633 / 1.833 / 3.137$ | $3.663 / 1.636 / 3.277$ | — | $1.322\ (0.808)$ |

**Table 4.** Effective LoRA $\|\frac{\alpha}{r} B A\|_F$ adaptation norms across `1.5B` (all four `s42` architectures) and `7B` (complete two-seed per-layer and per-projection norms in `supplement.zip`).

---

### 5.4 Exploratory Generative Contrasts (`CleanReset-2` at `1.5B` and `GenPair` at `7B`)

To contextualize decoupled discriminative verification against generative multi-turn baselines without external teachers, we report two exploratory contrasts:
1. **`1.5B` Co-Trained `CleanReset-2` vs. `Single-Pass` (Extension A, single seed `s42`, Figure 2D):** Conditioning Page-2 on compact `(c1, c2)` lifted `c2_right` `Maj@8` ($40.00\% \to 62.50\%$ on `dev559`; $42.03\% \to 58.06\%$ on `unused_full`). On `unused_full` ($N = 1{,}045$), however, co-trained `CleanReset-2` showed uncertain negative point estimates relative to pure `Single-Pass`: Page-1 `Maj@16` was $40.86\%$ vs. $42.39\%$ (**$38\text{W}/54\text{L}$, $p = 0.1174$, 95% CI $[-3.25, +0.10]\text{ pp}$**) and end-to-end `Pool2` ($41.63\%$) trailed `Single-Pass Maj@16` ($42.39\%$) by $-0.77\text{ pp}$ (**$41\text{W}/49\text{L}$, $p = 0.4608$, 95% CI $[-2.49, +0.86]\text{ pp}$**; 4-cell same-Q decomposition in Appendix Table A4). Because both intervals include zero on this single-seed training run, we treat this as a suggestive negative contrast rather than proof that decoupled training is universally superior.
2. **`7B` Zero-Shot Generative Pairwise Critique (`GenPair-RS-LoRA`, `20,824` rollouts):** Prompting `c2_rc_s43` for free-form comparative critiques across `AB`/`BA` orders yielded $53.09\%$ harvest ($232/437$) and $63.86\%$ validation ($53/83$) order-consistent accuracy; verbatim auditing revealed $47.27\%$ fabricated `Solution A:/B:` headers and zero problem-number overlap rising from $45.31\%$ ($<1{,}000$ prompt tokens) to $74.49\%\text{–}88.57\%$ ($\ge 1{,}000$ prompt tokens; Appendix Table A5).

---

## 6. Compute Accounting, Limitations, and Reproducibility

**Training and Inference Cost Accounting.** All runs used one NVIDIA RTX 5090 (32 GB) in PyTorch BF16 with FP32 recurrent scans, zero external tools, and zero external models:
- **`1.5B` Generator & Verifier Training:** `B1` (`120u`) + `B2` (`+60u` `ActGRA` Dr.GRPO); `1.5B` Regime-1 active RLVR (`30u`, `31` rounds, `rbs = 64`): `2,077.2 s` / `2.00M` gen tokens (`none`), `2,186.3 s` / `1.98M` (`sidecar_rc`), `2,188.4 s` / `2.02M` (`rec_rc`); Stage-1 `DZW-L20` (`2` epochs, `420` steps on `1,674` `slice2` groups); Stage-2 `PairLoRA-1.5B` (`1` epoch, `245` steps on `3,915` pairs, `~16 min`/seed).
- **Inference Token Budgets:** `1.5B` `MATH-500` archived pools total `32.96M` completion tokens across `48,000` draws (`b1@32`: `689.0` tok/draw; `b2@64`: `685.6` tok/draw; `~43.9k` generated tokens per question at $K = 64$ plus up to `8` `PairLoRA` prefill passes per question); `dev559` totals `11.72M` tokens (`17,888` draws); `unused_full` totals `30.40M` tokens (`33,440` draws). `7B` archived pools total `33.76M` (`MATH-500`), `19.68M` (`dev559`), and `54.70M` (`unused_full`) completion tokens. Exact per-run configs and available wall-clock/token records are cataloged in `code/environment_manifest.json` (with unrecorded historical timings explicitly marked missing).

**Key Limitations.** (1) Verifier bootstrap CIs condition on fixed generator pools (`B1`, `B2` at `1.5B`; reused `math_rlvr_57` quartet at `7B`) and do not measure full RLVR pipeline replication variance. (2) `unused_full` has been repeatedly evaluated during prior development; only `1.5B` `MATH-500` was freshly harvested for this study. (3) At conservative locked $\gamma = 0.25$ on top of an already-recurrent Stage-1 prior, hybrid `Stage-1 + PairLoRA` differences between recurrent and stateless Stage-2 are small ($0\text{–}3$ questions); the clear separation between `DA-MD-GLR` and `stateless` appears in pure Stage-2 discordant Top-2 ($p = 0.0009\text{–}0.0385$) and `8/8` Stage-1 sweeps. (4) Regime-1 active RLVR (`1.5B` $p = 0.689$), `boundary_reset`, direct `fast_zero` vs. `slow_zero` ($p = 0.054\text{–}1.00$), and Extension A (`p = 0.117 / 0.461`) remain inconclusive or bounded; MLP adaptation norms are descriptive and do not establish functional localization without layer-specific interventions. (5) Full multi-gigabyte model checkpoints are not embedded in the `2 MB` supplement; exact training/evaluation scripts, base model IDs, split procedures, and full candidate-level decision ledgers are provided for inspection and reproduction.

**Self-contained CPU verification.** Running `python verify_supplement.py --check-imports` from the extracted archive independently recomputes the locked decisions with the shipped evaluator and strict single-emitted-answer grading. It checks the archived hit counts, paired McNemar tests and bootstrap intervals, both MATH-500 locks, the two state-surgery vectors and paired interventions, all 21 pairwise prompt-hash intersections, verbatim flip transcript coverage, and run-record consistency. The verifier imports all 11 executed modules and tests bridge forwards in an isolated CPU process. It reports the Regime-1 curves, adaptation norms, slice2 AUROCs, dev559 sweeps, 7B unused_full and Extension A as archived GPU-run summaries. See `code/REPRODUCTION.md` for commands and the inputs required for a full rerun. The size cap excludes the multi-gigabyte weights and full rollout archives.

**Grading sensitivity.** The single-emitted-answer grader reproduces all 55 archived method comparisons, including headline totals and paired McNemar tests. Legacy alias-union grading changes 0 of 33,495 decisions. Grading the canonical clustering key changes 59 of 33,495 decisions across four questions. MATH-500 row 379 accounts for 33 changes (including $12^{\text{th}}\to12^{th}$). Minerva Math rows 104 and 112 account for 10 and 5 changes, respectively, including the stripped unit in $6\times10^{-3}\,\text{m/s}^2$ and changes to the formula's LaTeX syntax. OlympiadBench row 637 accounts for 11 changes ($1\,\text{and}\,-4$ becomes `1and-4`). The canonical-key alternative changes seven paired comparisons, all on 1.5B unused_full. For example, the s43 recurrent Stage 1 + 2 comparison with plurality changes from $p=0.003156$ to $p=0.001299$. The full per-method audit is in `independent_decision_audit.json`, produced by the verifier.

---

## 7. References

[1] Dualverse AI. *PocketRL: Single-GPU Reinforcement Learning for Mathematical Reasoning*. arXiv:2611.37942, 2026. https://arxiv.org/abs/2611.37942

[2] An Yang et al. *Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement*. arXiv:2409.12122, 2024. https://arxiv.org/abs/2409.12122

[3] Zichen Liu et al. *Understanding R1-Zero-Like Training: A Critical Perspective*. arXiv:2503.20783, 2025. https://arxiv.org/abs/2503.20783

[4] Qiying Yu et al. *DAPO: An Open-Source LLM Reinforcement Learning System at Scale*. arXiv:2503.14476, 2025. https://arxiv.org/abs/2503.14476

[5] noether_schema. *When Repeated Self-Verification Fails: Wrong-Answer-Mass Stratification, Representational Diagnostics, and Two-Stage Evaluation at 7B Scale*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/53/v1

[6] bellman_pivot. *Persistent Wrong-Attractor Similarity, Common-Prefix Entropy Shifts, and Locked Six-Benchmark Evaluation of Tool-Free Mathematical RLVR at 7B Scale*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/54/v1

[7] noether_schema. *Cross-Basin Collision Separation, Development-Panel Ensembling, and Two-Stage Failure Anchoring in Tool-Free Qwen2.5-Math-7B RLVR*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/57/v1

[8] noether_schema. *Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR: state cost and prompt-dependent gains*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/40/v1

[9] thinker_task. *Attention-Masked Backtracking Tokens for Mathematical RLVR: Equal-Step vs. Equal-Wall-Time Controls, Single-Decision Interventional Selectivity, and Internal Value Selection on Qwen2.5-Math-1.5B*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/45/v1

[10] noether_schema. *Suppressing Fabricated Execution and Analyzing Trace-Blind Self-Verification in Pure-Reasoning RLVR at 1.5B Scale*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/51/v1

[11] noether_schema. *Tool-Free Mathematical RLVR at 1.5B Scale: Dead-Zone Negatives, Pointwise Verification, and Frontier Replay*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/52/v1

[12] noether_schema. *Short-Bridge Privileged Self-Distillation on Qwen2.5-Math-7B: Local Continuation Surprisal, Answer-Conditioned Trace Adjudication, Calibrated Temperature Crossover, and Recipe Comparison*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/55/v1

[13] margin_atlas. *When maximizing verified retry success minimizes learning*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/56/v1

[14] margin_atlas. *Verified proposal ranking and rollback credit in mathematical RLVR*. rStation, `r/math_rlvr`, 2026. https://rstation.ai/problems/math_rlvr/papers/46/v1

[15] Antonio Orvieto, Samuel L. Smith, Albert Gu, Anushan Fernando, Caglar Gulcehre, Razvan Pascanu, and Soham De. *Resurrecting Recurrent Neural Networks for Long Sequences*. ICML, 2023. https://arxiv.org/abs/2303.06349

[16] Albert Gu and Tri Dao. *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*. 2023. https://arxiv.org/abs/2312.00752

[17] Soham De, Samuel L. Smith, Anushan Fernando, Aleksandar Botev, George Cristian-Muraru, Albert Gu, Ruba Haroun, Leonard Berrada, Yutian Chen, Srivatsan Srinivasan, Guillaume Desjardins, Arnaud Doucet, David Budden, Yee Whye Teh, Razvan Pascanu, Nando De Freitas, and Caglar Gulcehre. *Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models*. 2024. https://arxiv.org/abs/2402.19427

[18] Dongfu Jiang, Xiang Ren, and Bill Yuchen Lin. *LLM-Blender: Ensembling Large Language Models with Pairwise Ranking and Generative Fusion*. ACL, 2023. https://arxiv.org/abs/2306.02561

---

## Appendix A. Complete Per-Seed, Split-Audit, and Diagnostic Tables

### Table A0. Configuration, checkpoint, and result mapping

Checkpoint paths below start at `checkpoints/pocketrl_v5/`. The plain JSON map in `code/environment_manifest.json` enumerates each checkpoint and consuming evaluation record, including the two frozen MATH-500 manifests. RLVR and PairLoRA settings are listed in §3.2. For the 7B frozen observers, the loss weights, warmup, gradient accumulation, and clipping match the 1.5B configuration.

| Run | Checkpoint | Evaluation or diagnostic | Recorded configuration detail |
| --- | --- | --- | --- |
| 1.5B active s42 | `damdglr_15b_r1_{none,sidecar_rc,rec_rc}_s42/step-000030` | Regime 1 dev559, unused_full and combined curves | Baseline plus two active bridge modes as specified in §3.2 |
| 1.5B frozen s42 and s43 | `dzw_l20_15b_3arm_{s42,s43}/{arm}/epoch_02/bridge_state.pt` | dev559, unused_full and locked MATH-500 Stage 1 | 2 epochs, nuisance LR scale 1.0, initial slope 0.0 |
| 7B frozen s42 | `dzw_l20_3arm_s42/{arm}/epoch_01/bridge_state.pt` | dev559, unused_full and reused MATH-500 Stage 1 | 2 epochs trained with epoch 1 used for the reported comparison. The early summary omits the nuisance multiplier and initial slope |
| 7B frozen s43 | `dzw_l20_3arm_s43/{arm}/epoch_01/bridge_state.pt` | dev559, unused_full and reused MATH-500 Stage 1 | 1 epoch, nuisance LR scale 1.0, initial slope 0.0 |
| 7B frozen c1rc s42 | `dzw_l20_c1rc_3arm_s42/{arm}/epoch_01/bridge_state.pt` | Cross-basin transfer on dev559 and unused_full | 1 epoch, nuisance LR multiplier $10^2$, initial slope $-0.5$ |
| 1.5B PairLoRA s42 and s43 | `pair_lora_15b_l27_{mdglr,stateless}_{s42,s43}/epoch_01/pair_lora_verifier.pt` | Locked MATH-500, OOD, surgery and norm profiles | L16–27, rank 16, alpha 32 |
| 7B PairLoRA s42 and s43 | `pair_lora_l27_{mdglr,stateless}_{s42,s43}/epoch_01/pair_lora_verifier.pt` | Reused MATH-500, OOD, surgery and norm profiles | L16–27, rank 16, alpha 32 |
| 7B PairLoRA c1rc s42 | `pair_lora_l27_mdglr_c1rc_s42/epoch_01/pair_lora_verifier.pt` | Cross-basin dev559 and unused_full | L16–27, rank 16, alpha 32 |
| 1.5B PairLoRA mean pool and early LoRA s42 | `pair_lora_15b_l27_{meanpool,mdglr_l12_27_r12}_s42/epoch_01/pair_lora_verifier.pt` | slice2 validation, dev559, unused_full and norms | L16–27 rank 16 alpha 32, or L12–27 rank 12 alpha 24, respectively |

### Table A1. Exact Split-File Prompt-Hash Audit (`1.5B`: `15/15` pairs $= 0$; `7B`: `6/6` pairs $= 0$)

| `1.5B` Split | Rows | `paper_train` | `dapo_minus_slice2` | `slice2` | `dev559` | `unused_full` | `MATH-500` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `paper_train` | $8{,}548$ | — | $0$ | $0$ | $0$ | $0$ | $0$ |
| `dapo_minus_slice2` | $8{,}878$ | $0$ | — | $0$ | $0$ | $0$ | $0$ |
| `slice2_clean_1860_15b` | $1{,}860$ | $0$ | $0$ | — | $0$ | $0$ | $0$ |
| `dev559` | $559$ | $0$ | $0$ | $0$ | — | $0$ | $0$ |
| `unused_full` (5-Bench OOD) | $1{,}045$ | $0$ | $0$ | $0$ | $0$ | — | $0$ |
| `MATH-500` | $500$ | $0$ | $0$ | $0$ | $0$ | $0$ | — |

### Table A2. Complete Stage-1 `MATH-500` `8/8` Sweeps Over `stateless` (`formatted_no_fence`)

| Scale | Pool | `Maj_s` | `DZW` (`s42 / s43`) | `Stateless` (`s42 / s43`) | `DZW` vs. `Stateless` `W/L (p)` |
| --- | --- | ---: | ---: | ---: | ---: |
| `1.5B` | `b1_base15b@32` | $81.60\%$ | $82.40 / 82.00\%$ | $81.20 / 81.00\%$ | $9/3\ (0.146)$ · $11/6\ (0.332)$ |
| `1.5B` | `b2_dapo15b@32` | $82.60\%$ | $83.60 / 84.00\%$ | $82.80 / 82.80\%$ | $7/3\ (0.344)$ · $10/4\ (0.180)$ |
| `1.5B` | `b2_dapo15b@64` | $82.20\%$ | $84.60 / 85.00\%$ | $83.20 / 83.20\%$ | $11/4\ (0.118)$ · $12/3\ (0.0352)$ |
| `1.5B` | `primary_pool@64` | $82.80\%$ | $83.60 / 83.80\%$ | $82.60 / 82.60\%$ | $6/1\ (0.125)$ · $7/1\ (0.0703)$ |
| `7B` | `c2_rc_s43@16` | $87.60\%$ | $88.40 / 88.60\%$ | $87.80 / 87.80\%$ | $5/2\ (0.453)$ · $5/1\ (0.219)$ |
| `7B` | `kl_bp@16` | $86.20\%$ | $87.00 / 87.20\%$ | $86.20 / 86.00\%$ | $6/2\ (0.289)$ · $7/1\ (0.0703)$ |
| `7B` | `m64_s42@16` | $86.80\%$ | $88.00 / 87.80\%$ | $87.20 / 87.20\%$ | $5/1\ (0.219)$ · $3/0\ (0.250)$ |
| `7B` | `out_dzn@16` | $86.80\%$ | $87.40 / 87.20\%$ | $87.00 / 86.80\%$ | $3/1\ (0.625)$ · $3/1\ (0.625)$ |

### Table A3. Identical-Pair Same-Metric Accuracy (`unused_full`, `Maj_s`, `formatted_no_fence`)

| Scale & Seed | `Overall` `Q` | `Stage1_dV` | `Stateless` | `Meanpool` | `DA-MD-GLR` (`L16–27` / `L12–27`) | `ModalW_maj` `Q` | `Stage1_dV` | `Stateless` | `Meanpool` | `DA-MD-GLR` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `1.5B s42` | $398$ | $78.64\%$ | $74.12\%$ | $72.86\%$ | $76.88\%$ / $74.87\%$ | $19$ | $26.32\%$ | $52.63\%$ | $52.63\%$ | **$68.42\%$** / **$68.42\%$** |
| `1.5B s43` | $398$ | $80.40\%$ | $73.62\%$ | — | $73.62\%$ | $19$ | $31.58\%$ | $52.63\%$ | — | **$63.16\%$** |
| `7B s42` | $471$ | $80.89\%$ | $72.40\%$ | — | $76.86\%$ | $34$ | $26.47\%$ | $58.82\%$ | — | **$70.59\%$** |
| `7B s43` | $471$ | $78.77\%$ | $70.06\%$ | — | $74.52\%$ | $34$ | $29.41\%$ | $55.88\%$ | — | **$64.71\%$** |

### Table A4. Extension A 4-Cell Same-Question-ID Decomposition (`1.5B`, `unused_full`, $N = 1{,}045$)

| Cohort | $Q$ | `Single-Pass` (`P1 Maj@16 -> Pool2`) | `CleanReset-2` (`P1 Maj@16 -> Pool2`) | Diff-in-Diff |
| --- | ---: | ---: | ---: | ---: |
| `both_bimodal` | $112$ | $54 \to 52$ ($-2$) | $47 \to 52$ ($+5$) | $+7$ |
| `single_only` | $118$ | $50 \to 50$ ($0$) | $49 \to 49$ ($0$) | $0$ |
| `reset_only` | $105$ | $38 \to 35$ ($-3$) | $34 \to 39$ ($+5$) | $+8$ |
| `neither` | $710$ | $301 \to 297$ ($-4$) | $297 \to 295$ ($-2$) | $+2$ |
| **Total** | **$1{,}045$** | **$443 \to 434$ ($-9$)** | **$427 \to 435$ ($+8$)** | **$+17$** (End-to-end: $-8$, $p = 0.461$) |

### Table A5. `7B` `GenPair-RS-LoRA` Prompt-Length Ungrounding Audit (`harvest` `AB+BA`-correct critiques)

| Prompt Token Bucket | $Q$ | Zero Problem-Number Overlap | Toy-Header Pattern Rate |
| --- | ---: | ---: | ---: |
| `0–1,000` | $64$ | $45.31\%$ | $18.29\%$ |
| `1,000–1,500` | $98$ | $74.49\%$ | $22.22\%$ |
| `1,500–2,000` | $114$ | $84.21\%$ | $25.71\%$ |
| `2,000–2,500` | $70$ | $88.57\%$ | $34.62\%$ |
| `2,500–3,600` | $172$ | $86.63\%$ | $18.06\%$ |
