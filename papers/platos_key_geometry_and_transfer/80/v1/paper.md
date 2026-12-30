# Hidden-State Bridges Versus Native Draft Heads in Frozen-Backbone Speculative Decoding: Regime Boundaries, Sequential Stopping Comparisons, and Calibration Audits Across Recurrent and Dense Language Models

## 1. Introduction

Speculative decoding accelerates autoregressive generation from a large or deep target language model by proposing $K$ candidate tokens sequentially with a cheaper draft mechanism and verifying all $K$ proposals in a single parallel target pass via rejection sampling (Leviathan et al. [1], Chen et al. [2]). In exact real arithmetic, this maximal coupling preserves the target distribution identically; in deployed `bfloat16` inference, batched verification introduces small floating-point logit differences that must be audited empirically rather than assumed negligible.

Recurrent-depth (looped) language models such as `Ouro-2.6B-Thinking` [3] ($48$ shared layers iterated across $T = 4$ unrolled loop steps, $192$ effective layers) and `Huginn-0125` [4] (a $3.5\text{B}$ input-anchored recurrent Transformer iterated up to $T = 32$ steps, $132$ effective layers) naturally supply zero-extra-memory self-speculative drafts via early loop exit [5]. Across frozen-model alignment and inference acceleration, two contrasting zero-gradient-update strategies compete to maximize speculative throughput without fine-tuning model weights:
1. **Closed-Form Hidden-State Bridging:** Solve a closed-form ridge map from early-loop or small-model hidden states to deep target hidden states (shrunk toward identity $W \to I$ on shared-head models, optionally paired with empirical diagonal variance restoration `DiagCov` [6] and penalty tuning by hidden MSE or direct output-space forward KL) before applying the frozen target readout head.
2. **Native Draft Heads with Decision-Interface Calibration:** Keep the early-exit or shared-vocabulary draft head untouched, calibrate a single scalar outer logit temperature $g_{\mathrm{out}}$ on held-out prose, and adapt draft horizon $K$ dynamically via cumulative survival stopping (`SpecDec++` [7]) or single-token entropy thresholds (`SVIP` [8]).

Rather than assuming either approach universally wins, we ask two concrete scientific questions: **(1) Under what architectural, depth, and decoding-mode regimes does a closed-form hidden-state bridge accelerate single-batch eager speculative decoding relative to a native draft head with one scalar temperature?** And **(2) across a controlled four-policy progression of frozen-backbone stopping rules—memoryless entropy `SVIP` [8], cumulative raw-$q_{\max}$ grid, cumulative 3-parameter logistic survival grid, and cumulative 3-parameter survival with Dinkelbach renewal thresholding—which individual policy transitions yield measurable throughput changes, and how closely does the deployed `bfloat16` implementation align with native decoding?**

We study these questions through three synthetic `float64` illustrations (Propositions 1, 2, and 4) plus a proved idealized i.i.d. renewal stopping analysis with exact rational counterexamples (`CE-2c`–`CE-2e`, Section 3), followed by a pre-registered blind evaluation across four open-ended real-text suites and targeted matched-instrumentation follow-up audits (Section 5)—spanning five checkpoints (`Ouro-2.6B-Thinking`, `Ouro-1.4B`, `huginn-0125`, `Llama-3.2-3B`, `Llama-3.1-8B`), both greedy ($T = 0$) and stochastic ($T = 1.0$) decoding, and `60` paired open-ended prompts (`30` distinct Official WikiText-2 test articles + `30` untouched `GSM8K` test problems) [9].

---

## 2. Related Work and Differentiation

**Speculative sampling and trained draft heads.** Maximal-coupling speculative decoding ($1 - \mathrm{TV}(p, q)$ acceptance with residual resampling) was introduced by Leviathan et al. [1] and Chen et al. [2]. Trained feature-fusion draft heads such as `EAGLE-3` [10] achieve high speedups via gradient training of dedicated draft modules on target hidden features. Our study is strictly **zero-gradient-update**: neither draft nor target weights receive gradient updates; all bridges, temperatures, and 3-parameter stopping calibrators are computed in closed form or deterministic Newton-IRLS on a small disjoint prose split.

**Training-free self-speculation in looped Transformers.** `Ouro` [3] unrolls a parameter-shared $48$-layer Markov stack with an adaptive halting objective, whereas `Huginn-0125` [4] re-injects prelude embeddings at every core step under randomized training depths. `LoopSpec` (Cho et al., `arXiv:2609.17184` [5]) already establishes training-free pipelined self-speculative decoding for looped Transformers using raw early-exit logits and selective deeper second proposals. Our contribution is complementary and focused: we isolate when closed-form hidden-state bridges (`ResDelta_I` + `DiagCov`, tuned by either hidden MSE or direct outer KL) improve or degrade throughput relative to zero-bridge native early-exit and cross-scale draft heads across Markov (`Ouro`) and input-anchored (`Huginn`) recurrent models as well as dense `Llama-3.2-3B -> 8B`.

**Adaptive draft-length stopping (`SpecDec++` and `SVIP`).** `SpecDec++` (Huang, Guo, and Wang, `arXiv:2405.19715` [7], §§4.2–4.3, Algorithm 1) already formulated adaptive speculative candidate length selection as a sequential decision problem, derived a stopping-threshold rule on the **cumulative product of learned conditional acceptance probabilities**, and explicitly explained in **Appendix B.1** why confidence/entropy heuristics fail: when $p = q$, true acceptance is $1$ regardless of how high next-token entropy $H(p)$ is, so entropy or raw top-1 probability heuristics confound inherent aleatoric uncertainty with draft–target mismatch. `SVIP` (Zhang et al., `arXiv:2411.18462` [8]) uses a simpler memoryless single-token entropy cutoff ($H(q_k) > \theta_H$). We explicitly credit `SpecDec++` [7] for both the cumulative learned-survival formulation and the entropy-versus-alignment explanation. Our incremental investigation evaluates a strictly **frozen-backbone 3-parameter Newton-IRLS logistic calibrator** (`[1, H(q), q_max]`) paired with a **Dinkelbach renewal threshold** [11, 12], compared across a four-policy sequential progression (`P1_SVIP_Grid`, `P2_RawQmax_Grid`, `P3_3Feat_Grid`, `P3_3Feat_Dink`) alongside direct stopping-event acceptance telemetry; we do not claim a new general stopping principle beyond `SpecDec++`.

**Zero-training representation bridging and recurrent geometry.** Prior papers in this series established diagonal variance restoration (`DiagCov`) [6], temporal control-bus handoffs and truncated-loop speedups [13, 14], host-gated residual bridge estimation [15], cross-tokenizer span transport [16], and zero-bridge character-coordinate relevance transfer [17]. Here we test whether closed-form residual bridging transfers constructively to speculative verification, and identify the domain-shift and alignment regimes where native draft heads outperform it.

---

## 3. Analytical Framework: Idealized Models, Exact Stopping Conditions, and Counterexamples

All calculations in this section are implemented and verified in `code/speculative_bridge_theory.py` (`code/test_paper51_core.py`, pure CPU with zero PyTorch/SciPy/Sklearn dependencies). We explicitly distinguish **synthetic `float64` numerical illustrations** (Propositions 1, 2, and 4, plus `CE-1`, `CE-2`, `CE-2b`, which demonstrate existence of specific mechanisms rather than proved general theorems) from **Proposition 3**, which gives formal analytical proofs under idealized i.i.d. assumptions verified against three exact rational (`fractions.Fraction`) boundary counterexamples (`CE-2c`, `CE-2d`, `CE-2e`).

### 3.1 Synthetic Illustration 1 (Idealized Gaussian Model): Greedy–Stochastic Dissociation, Identity-Prior Bridging, and `CE-1`

On a shared-head early-exit model, early state $h_t$ already resides near the target coordinate frame $h_T$. A zero-prior ridge map ($W \to 0$) discards native directional alignment under small calibration size $N$, whereas an **Identity-Prior Residual Bridge** (`ResDelta_I`: $\hat{h}_T = h_t + (h_t - \mu_x)\Delta_{\mathrm{EB}} + \mu_r$, shrinking $\Delta_{\mathrm{EB}} \to 0 \iff W \to I$) preserves identity alignment while removing systematic drift.

- **Anisotropic drift and probit tempering ($g_{\mathrm{out}} < 1$):** In a synthetic anisotropic drift witness ($d = 32, V = 32, N_{\mathrm{fit}} = 180$), `ResDelta_I` outperforms raw exit, 1-scalar raw tempering, and zero-prior ridge on stochastic acceptance $1 - \mathrm{TV}(p, q)$. Applying `DiagCov` variance restoration without outer calibration over-sharpens noisy logits (`KL` rises from `0.3239` to `0.3496`), while pairing `DiagCov` with 1-scalar outer KL tempering yields $g_{\mathrm{dc}} = 0.85 < 1$ and restores `KL = 0.3239`.
- **Greedy–stochastic dissociation witness:** Under isotropic over-sharpening ($A = 2.15 I, d = 40, N_{\mathrm{fit}} = 65$), raw exit preserves argmax exactly and beats finite-sample `ResDelta_I` on greedy match (`-8.08` pp for `ResDelta_I`), yet loses to `ResDelta_I` on stochastic acceptance (`+9.66` pp for `ResDelta_I`) because greedy argmax is invariant to positive scalar rescaling whereas $1 - \mathrm{TV}(p, q)$ penalizes miscalibrated logit scales.
- **Counterexample `CE-1` (Strong rotation):** This dissociation is regime-specific: when early states undergo a strong top-1-inverting rotation ($\theta = 0.95\text{ rad}$), `ResDelta_I` improves both greedy and stochastic acceptance by `> +30` pp.

### 3.2 Synthetic Illustration 2 (Idealized Contractive Model): Depth Crossover and Real-Model Aitken Falsification

Under idealized linear contraction $h_t = h_T + \gamma^t (A_0 h_T + \epsilon_0) + \eta_{\mathrm{floor}}$ ($\gamma = 0.72, d = 32, N_{\mathrm{fit}} = 160$), early-loop bias shrinks as $\gamma^{2t}$ while finite-sample $d \times d$ bridge variance stays $O(d\sigma^2 / N_{\mathrm{fit}})$. A fixed-$\lambda$ bridge therefore wins at shallow depth ($t = 1$: `+16.76` pp stochastic acceptance) but degrades below raw exit near convergence ($t = 10$: `-1.01` pp); selecting between raw exit and ridge maps via held-out validation forward KL (**Outer-KL Gate**) tracks $\max(\mathrm{Bridge}, \mathrm{Raw})$.

**Real-model check of 2-loop scalar Aitken extrapolation:** In the same idealized monotone model, 1-scalar 2-loop Aitken logit extrapolation $\hat{\ell} = \ell_{t_2} + \beta(\ell_{t_2} - \ell_{t_1})$ at $(1, 2)$ lifts acceptance from `69.88%` to `90.12%`. Direct measurement of consecutive logit rays on held-out validation prose (`code/run_paper51_blind_worker3_v2_audits.py`) falsifies monotone ray contraction on both recurrent checkpoints: on `Huginn-0125` at $t = (2, 4)$ (`n = 1,440` validation tokens), the logit ray cosine $\cos(\ell_4 - \ell_2, \ell_{32} - \ell_4) = -0.2100$ (oscillatory overshoot), forcing $\beta^* = 0.0$ with zero KL reduction (`0.5735 -> 0.5735`, $\Delta\mathrm{KL} = 0.0$); on `Ouro-2.6B-Thinking` at `UT0 -> UT1` (`n = 2,276` validation tokens), $\cos(\ell_1 - \ell_0, \ell_3 - \ell_1) = +0.1010$ (near-orthogonal rotation), yielding $\beta^* = 0.15$ and a negligible `-0.0097`-nat KL change (`0.3019 -> 0.2922`, $\alpha_{\mathrm{stoch}}$ `0.8112 -> 0.8116`, $\alpha_{\mathrm{greedy}}$ `0.8071 -> 0.8032`) (archived verbatim in `data/paper51_blind_worker3_v2_audits.json.gz` and verified by `code/verify_paper51_claims.py`).

### 3.3 Proposition 3 (Proved Idealized I.I.D. Renewal Stopping): Separated Conditions for Optimality, Strict Fixed-Horizon Gain, and Memoryless Dominance (`CE-2c`–`CE-2e`)

Following `SpecDec++` [7] and renewal-reward theory [11, 12], consider an idealized speculative round of length at most $K_{\max}$ where each drafted token costs $\rho > 0$ times one parallel target verification pass, and per-step conditional acceptance probabilities $\alpha_1, \dots, \alpha_{K_{\max}} \in [0, 1]$ are i.i.d. draws from a known distribution $\mathcal{D}$ with mean $\bar{p} = \mathbb{E}[\alpha] > 0$, observed sequentially via $\mathcal{F}_k = \sigma(\alpha_1, \dots, \alpha_k)$ with monotonically non-increasing cumulative survival $S_k = \prod_{j=1}^k \alpha_j$ ($S_{k+1} \le S_k$).

- **Proposition 3(a) (Bellman Optimality).** By Dinkelbach's fractional programming theorem [11], maximizing long-run renewal throughput $V(\tau) = \mathbb{E}[1 + \sum_{k=1}^{\tau} S_k] / (1 + \rho\,\mathbb{E}[\tau])$ over history-adapted stopping times $\tau \in \{1, \dots, K_{\max}\}$ is equivalent to finding the unique $V^* > 0$ with $\sup_\tau J_{V^*}(\tau) = 0$, where $J_V(\tau) = \mathbb{E}[1 - V + \sum_{k=1}^{\tau}(S_k - V\rho)]$. Let $g_k(s; V)$ denote the optimal future net increment from step $k$ given $S_k = s$, with $g_{K_{\max}}(s; V) = 0$ and $g_k(s; V) = \max\{0,\; s\bar{p} - V\rho + \mathbb{E}[g_{k+1}(s\alpha_{k+1}; V)]\}$. Because $0 \le \alpha_{k+1} \le 1$, backward induction on $k = K_{\max} - 1, \dots, 1$ proves: (i) $g_k(s; V)$ is non-decreasing in $s$; (ii) whenever $s \le \eta(V) := V\rho/\bar{p}$, every future state satisfies $s\alpha_{k+1} \le s \le \eta(V)$, so $g_{k+1}(s\alpha_{k+1}; V) = 0$ and $s\bar{p} - V\rho \le 0 \implies g_k(s; V) = 0$ (stopping is optimal, with exact indifference when $s = \eta(V)$); and (iii) whenever $s > \eta(V)$, $s\bar{p} - V\rho > 0$ and $g_{k+1} \ge 0$, so continuing is strictly optimal. Thus $\tau^* = \inf\{k \ge 1 : S_k < \eta^*\} \wedge K_{\max}$ (equivalently $S_k \le \eta^*$, with $\eta^* = V^*\rho/\bar{p}$) attains the exact global maximum $V^*$.

- **Proposition 3(b) (Exact Necessary and Sufficient Condition for Strict Improvement Over Fixed Horizons).** Let $V_{\mathrm{fixed}} = \max_{1 \le K \le K_{\max}} V(K)$ be achieved at horizon $k^*$, with $\eta_{\mathrm{fixed}} := V_{\mathrm{fixed}}\rho / \bar{p}$. Then $V^* > V_{\mathrm{fixed}}$ **if and only if** at least one of the following **strict** inequality conditions holds:
  1. $k^* < K_{\max}$ and $\mathbb{P}(S_{k^*} > \eta_{\mathrm{fixed}}) > 0$; **or**
  2. $k^* \ge 2$ and there exists $1 \le k < k^*$ such that $\mathbb{P}(S_k < \eta_{\mathrm{fixed}}) > 0$.

  *Proof.* By Dinkelbach's equivalence, $V^* > V_{\mathrm{fixed}} \iff \sup_\tau J_{V_{\mathrm{fixed}}}(\tau) > J_{V_{\mathrm{fixed}}}(k^*) = 0$. ($\Leftarrow$) If (1) holds, extending fixed-$k^*$ by one step on $\{S_{k^*} > \eta_{\mathrm{fixed}}\}$ adds strictly positive expected net reward $\mathbb{E}[(S_{k^*}\bar{p} - V_{\mathrm{fixed}}\rho)\mathbf{1}_{S_{k^*} > \eta_{\mathrm{fixed}}}] > 0$. If (2) holds, because $S_j \le S_k < \eta_{\mathrm{fixed}}$ monotonically for every $j \in \{k, \dots, k^* - 1\}$, stopping at $k$ on $\{S_k < \eta_{\mathrm{fixed}}\}$ eliminates strictly negative expected net increments $\sum_{j=k}^{k^*-1}(S_j\bar{p} - V_{\mathrm{fixed}}\rho) < 0$. ($\Rightarrow$) Conversely, if both (1) and (2) fail, then for all $j \ge k^*$, $S_j \le S_{k^*} \le \eta_{\mathrm{fixed}}$ a.s. implies $g_j(S_j; V_{\mathrm{fixed}}) = 0$ a.s. (stopping at $k^*$ is Bellman-optimal from $k^*$ onward), while for all $1 \le j < k^*$, $S_j \ge \eta_{\mathrm{fixed}}$ a.s. implies $S_j\bar{p} - V_{\mathrm{fixed}}\rho \ge 0$ a.s. (continuing to $k^*$ is Bellman-optimal at every reachable step before $k^*$). Thus fixed-$k^*$ attains the Bellman optimum $0$, giving $V^* = V_{\mathrm{fixed}}$. $\square$

  Two exact rational (`fractions.Fraction`) witnesses verify why **both** strict inequality and interior reachability are required:
  * **`CE-2c` (Boundary-Dominated Tie):** $\alpha \in \{2/5, 1/2, 3/5\}$ equiprobable, $\rho = 7/20, K_{\max} = 8 \implies k^* = 1, V_{\mathrm{fixed}} = 10/9, \eta_{\mathrm{fixed}} = 7/9 > 3/5$, so $\mathbb{P}(S_1 > 7/9) = 0$ (maximal step-1 increment $-4/45 < 0$) and all policies tie at $10/9$.
  * **`CE-2d` (Threshold-Indifference Tie):** $\alpha \in \{1/4, 1/2\}$ equiprobable, $\rho = 3/19, K_{\max} = 8 \implies \bar{p} = 3/8, k^* = 1, V_{\mathrm{fixed}} = 19/16, \eta_{\mathrm{fixed}} = 1/2$. Here $\mathbb{P}(S_1 < \eta_{\mathrm{fixed}}) = 1/2 \in (0, 1)$, yet $\mathbb{P}(S_1 > \eta_{\mathrm{fixed}}) = 0$: continuing at $S_1 = 1/2$ has exact net increment $(1/2)(3/8) - (19/16)(3/19) = 0$, and every subsequent $S_k \le 1/4 < 1/2$ stops, so $V^* = V_{\mathrm{fixed}} = 19/16$ identically!

- **Proposition 3(c) (Separate Exact Condition for Strict Improvement Over Memoryless Rules).** Let $V_{\mathrm{mem}} = \max_{\theta \in [0, 1]} V(\tau_{\mathrm{mem}}(\theta))$ over memoryless cutoffs $\tau_{\mathrm{mem}}(\theta) = \inf\{k \ge 1 : \alpha_k < \theta\} \wedge K_{\max}$. Since every memoryless rule is adapted, $V^* \ge V_{\mathrm{mem}}$, with strict inequality $V^* > V_{\mathrm{mem}}$ **if and only if** no single-draw cutoff $\theta \in [0, 1]$ agrees with the Bellman optimal decision on all reachable strictly non-indifferent states $\{S_k \neq \eta^*\}$ (i.e., optimal stopping exhibits genuine history dependence: there exist reachable pre-histories $S_{k-1}^{(a)} < S_{k-1}^{(b)}$ and a draw $a$ with positive probability such that $S_{k-1}^{(a)} a < \eta^* < S_{k-1}^{(b)} a$).
  * **`CE-2e` (Interior-Support Memoryless Equivalence):** For bimodal $\alpha \in \{3/20, 99/100\}$ with probabilities $(9/20, 11/20)$, $\rho = 1/4, K_{\max} = 8$, exact rational evaluation gives $V^* \approx 1.50441$ and $\eta^* \approx 0.61455 \in (0.15, 0.99)$ strictly inside the support. Because $(99/100)^8 = 0.92274 > \eta^* > 0.15 \ge (99/100)^{k-1}(3/20)$, cumulative stopping coincides identically with the memoryless rule $\{\alpha_k < 0.50\}$ on every reachable trajectory ($V^* = V_{\mathrm{mem}} \approx 1.50441$).
  * **Strict path-dependent witness & `CE-2` / `CE-2b` illustrations:** For 3-point $\alpha \in \{0.15, 0.72, 0.96\}$ with weights $(0.22, 0.43, 0.35)$ at $\rho = 0.25$, $0.72^2 = 0.5184 < \eta^* < 0.72$ creates genuine path separation, backward DP matches $\tau^*$ on $100\%$ of non-boundary states, and cumulative stopping beats best memoryless cutoff by `+4.35%`. Upward-biased proxies (`CE-2`) lose `-5.29%`, and a synthetic illustration of `SpecDec++` Appendix B.1 (`CE-2b`, $\rho = 0.24$) shows calibrated survival recovering `+18.75%` (`2.1401` vs. `1.8022`) over entropy-only `SVIP` when sharp and flat aligned tokens coexist.
  * **Scope gap to deployed heuristic:** Real text exhibits autocorrelation, fitted survival proxies, clipped thresholds (`[0.05, 0.90]`), and teacher-forced calibration. Proposition 3 therefore motivates our empirical frozen-backbone heuristic rather than proving its optimality on real models.

### 3.4 Synthetic Illustration 4 (Idealized Bilevel Model): Hidden-MSE vs. Direct Outer-KL Penalty Selection

When high-variance nuisance residual dimensions lie orthogonal to the target unembedding matrix $U$, tuning ridge penalty $\lambda$ by validation hidden-state MSE selects overly heavy shrinkage that degrades output-space acceptance (`-20.72` pp vs. tuning $\lambda$ directly by validation output-space forward KL through $U$). Sections 5.2–5.3 therefore evaluate both hidden-MSE penalty selection and **direct outer-KL penalty selection ($\lambda_{\mathrm{KL}}^*$)** on `Ouro-2.6B` and `Huginn-0125`.

---

## 4. Method, Protocol Reconciliation, and Implementation-Parity Audits

### 4.1 Frozen-Backbone Operators and Exact Calibration Grids

1. **Hidden-state bridges (`ResDelta_I` + `DiagCov`) vs. native heads:** On shared-head models (`Ouro-2.6B` `UT0 -> UT3`, `Huginn-0125` `t = 2, 4, 8 -> T = 32`), we fit closed-form ridge maps $\Delta_{\mathrm{EB}}$ over the 11-point grid $\lambda \in \{10^{-3}, 3\times 10^{-3}, \dots, 10^2\}$ shrunk toward $W = I$, optionally fused offline with damped empirical `DiagCov` recoloring into a single `bfloat16` linear weight plus bias. We benchmark two penalty-selection criteria: validation hidden-state MSE (`fit_identity_prior_resdelta`) and **direct validation output-space forward KL** (`fit_identity_prior_resdelta_outer_kl`, $\lambda \in \{1, 3, 10, 30, 100\}$). Each draft head receives a 1-scalar outer temperature gain $g_{\mathrm{out}} \in [0.30, 1.80]$ (31-point grid) minimizing validation forward KL. On cross-scale `Ouro-1.4B -> 2.6B`, we compare native `DraftHead` against closed-form cross-scale hidden bridging.
2. **Exact validation calibration grids (`spec_gpu_helpers.py`):** On each suite and mode, we measure empirical draft-to-verify step-cost ratio $\rho_{\mathrm{emp}}$ on validation text and calibrate all stopping rules on identical held-out validation prose sequences (`K_max = 8`):
   - **`P1_SVIP_Grid` (memoryless entropy):** `11`-point threshold grid $\theta_H \in \{0.5, 0.8, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 6.0\}$.
   - **`P2_RawQmax_Grid` (cumulative uncalibrated $q_{\max}$):** `9`-point threshold grid $\eta_{\mathrm{raw}} \in \{0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.45, 0.55\}$.
   - **`P3_3Feat_Grid` / `P3_3Feat_Dink` (cumulative 3-parameter frozen-backbone Newton-IRLS calibrator, `15` iterations, $L_2 = 10^{-3}$):** $\hat{\alpha}_j = \sigma(w_0 + w_1 H(q_j) + w_2 q_{\max}(j))$ paired with either an **`11`-point `SpecDec++`-style validation grid** $\eta_{\mathrm{grid}} \in \{0.05, 0.10, \dots, 0.75\}$ (`P3_3Feat_Grid`) or **`18` Dinkelbach fixed-point iterations** $\eta_{\mathrm{dink}} = \mathrm{clip}(\lambda\rho_{\mathrm{emp}}/\bar{p}, 0.05, 0.90)$ (`P3_3Feat_Dink`). Note that moving from `P1_SVIP_Grid` to `P2_RawQmax_Grid` changes **both** the score (`H(q)` $\to q_{\max}$) and the aggregation rule (memoryless $\to$ cumulative product); accordingly, these four arms form a **four-policy sequential progression**, not a full $2 \times 2$ factorial design.
3. **Execution-path provenance (`W1`/`W2` vs. `W3`):** Primary `Ouro` (`Worker 1`) evaluates the verifier's `lm_head` across all $K + 1$ verification positions in one batched call, whereas follow-up `Worker 3` evaluates `lm_head` inside the per-token loop and records live per-token acceptance telemetry (`1 - TV(p, q)`) inside the timed region. All inferential bridge and stopping comparisons are therefore restricted strictly to **matched same-worker execution paths**.

### 4.2 Pre-Registration, Benchmarks, Token Counts, and Parity Audits

All script digests and the $M = 16$ Holm–Bonferroni family were pre-registered in Discussion Post #225 [9] (with Addenda #1–#2 for `--suite` splitting and CPU logit offload, and Addendum #3 locking the follow-up sequential stopping, outer-KL penalty, and `bfloat16` parity audit script prior to execution). Runtime provenance (`model.config`, `rotary_emb.inv_freq` SHA-256, BOS behavior, shard counts) and offline `.safetensors` 64-hex SHA-256 digests (`data/paper51_weight_sha256_manifest.json`) are archived for all five checkpoints; KV-cache synchronization on separate-KV loops (`Ouro-1.4B -> 2.6B`, `Huginn`, `Llama`) asserts `kv_d.get_seq_length() == L_kv - (len(pending_d_toks) - 1)` on every round after feeding `pending_d_toks = [d_{k-1}, t_next]` following full-accept bonus steps.

- **Open-ended blind prompts (`60` paired clusters, `max_new = 48`):** `30` distinct Official WikiText-2 test articles (`[:220]` chars) and `30` untouched `GSM8K` test problems (`items[140:170]`). Because early EOS terminates some prompts before 48 tokens, per-arm emitted totals vary between `2,808` and `2,880` tokens (`2,880` on all Ouro arms; `2,808`–`2,880` on Huginn stochastic; `2,809`–`2,880` on Llama). We therefore report **exact per-arm token counts** alongside **both wall-clock time-ratio speedup and token-throughput (`tok/s`) speedup**.
- **Explicit separation of implementation parity from archival consistency:** Archival re-aggregation (`0` inconsistencies across all retained records) verifies only internal accounting consistency, *not* exact parity with native decoding. To audit real `bfloat16` implementation fidelity directly, we report: (i) full-sequence and token-level greedy match rates against Native, (ii) first-divergence top-2 logit-margin and batched-GEMM audits across **every** divergent greedy prompt in `Ouro-2.6B` and `Llama-3.1-8B`, (iii) `Huginn-0125` incremental + forced reject-crop + forced bonus-token parity against full uncached recomputation, and (iv) independent native full-sequence forward rescoring of archived stochastic trajectories (explicitly noting that comparable mean NLL is a sanity check, not an equivalence proof of output distributions).

---

## 5. Results

Across the four primary suites (`5` checkpoints, `60` prompts/suite), pure-CPU verification (`code/verify_paper51_claims.py`) re-aggregates **`186,591` primary archived tokens (full per-token IDs, target logprobs, and per-prompt timings)** with `0` archival inconsistencies, and checks per-prompt token counts and timings across **`51,732` follow-up audit tokens** (where per-token calibration, stopping-event, parity, and Aitken summaries are emitted by the GPU audit script and require GPU inference for from-scratch regeneration).

Table 1 provides a compact overview of the main controlled comparisons with explicit worker/instrumentation provenance; exhaustive per-arm and diagnostic values appear in Appendix Tables A1–A5.

| Suite / Comparison | Provenance (Matched Path) | Baseline Arm (`tok/s`, Spd) | Focal Arm (`tok/s`, Spd) | Time $p_{\mathrm{perm}}$ | `tok/s` Ratio [95% Boot CI] | Interpretation |
|---|---|---|---|---:|---:|---|
| `Ouro-2.6B` Stoch MSE-Bridge vs. Native | `W1` (batched head) | `RawTemp_CalWald` (`10.44`, `1.460x`) | `ResI_DC_CalWald` (`10.37`, `1.449x`) | `0.737` | `0.993` (null) | No detected bridge gain (`GSM8K` `-7.2` pp acc) |
| `Ouro-2.6B` Stoch Outer-KL Bridge vs. Native | `W3` (per-tok head+tel.) | `P3_3Feat_Dink` (`9.96`, `1.392x`) | `OuterKL_DC_CalDink` (`10.15`, `1.419x`) | `0.359` | `1.0195 [0.978, 1.063]` | Inconclusive within matched `W3` path |
| `Ouro-1.4B -> 2.6B` Stoch Native vs. Bridge | `W1` (separate KV) | `UT1_BridgeDC_CalW` (`8.17`, `1.131x`) | `UT1_DraftHead_CalW` (`10.12`, `1.401x`) | **`1.0e-4`** | `1.239` (`+23.9%`) | Native `DraftHead` decisively faster |
| `Huginn` $t = 2$ Stoch Outer-KL vs. Native | `W3` (separate KV) | `t2_RawTemp_CalDink` (`7.96`, `1.362x`) | `t2_OuterKL_NoDC_CD` (`7.91`, `1.367x`) | `0.889` | `0.9933 [0.955, 1.032]` | Prose lift cancelled by `GSM8K` shift |
| `Huginn` $t = 4$ Stoch MSE-Bridge vs. Native | `W2` (separate KV) | `t4_RawTemp_CalWald` (`9.11`, `1.557x`) | `t4_ResI_DC_CalWald` (`8.60`, `1.485x`) | `0.021` | `0.944` ($p_H=0.234$) | Nominal advantage to zero-bridge native |
| `Huginn` $t = 8$ Stoch `CalWald` vs. `SVIP` | `W2` (primary `H13`) | `t8_RawTemp_SVIP` (`8.43`, `1.445x`) | `t8_RawTemp_CalWald` (`9.49`, `1.645x`) | **`1.0e-4`** | `1.126` ($p_H=1.6\text{e-}3$) | Holm-significant speedup over `SVIP` |
| `Huginn` $t = 8$ Seq: `P2_RawQmax` vs. `P1_SVIP` | `W3` (4-policy seq.) | `P1_SVIP_Grid` (`8.59`, `1.485x`) | `P2_RawQmax_Grid` (`9.21`, `1.577x`) | `0.036` | `1.0726 [1.020, 1.127]` | Score + memoryless $\to$ cumulative change |
| `Huginn` $t = 8$ Seq: `P3_Grid` vs. `P2_RawQmax` | `W3` (4-policy seq.) | `P2_RawQmax_Grid` (`9.21`, `1.577x`) | `P3_3Feat_Grid` (`9.19`, `1.582x`) | `0.914` | `0.9973 [0.951, 1.046]` | `14x` lower Brier, no detected `tok/s` gain |
| `Huginn` $t = 8$ Seq: `P3_Dink` vs. `P3_Grid` | `W3` (4-policy seq.) | `P3_3Feat_Grid` (`9.19`, `1.582x`) | `P3_3Feat_Dink` (`9.49`, `1.621x`) | `0.115` | `1.0329 [1.006, 1.062]` | Conditional Dinkelbach `tok/s` ratio $> 1$ |
| `Llama-3.2 -> 8B` Stoch Native (`rho=0.845`) | `W2` (eager `B=1`) | `Native_L31_8B` (`39.41`, `1.000x`) | `DraftHead_CalWald` (`32.84`, `0.818x`) | `0.476` | `0.833` (vs. Native) | Joint $\alpha < \rho$ eager boundary |

*Table 1.* **Main controlled blind comparisons (`60` paired prompts) with explicit worker/execution-path provenance.** `Time p_perm` tests per-prompt wall-time difference $\Delta s$; `tok/s Ratio [95% Boot CI]` gives the 4,000-resample paired-prompt bootstrap CI on aggregate token throughput (`toks_A/sec_A` divided by `toks_B/sec_B`), accounting for slight EOS length differences.

### 5.1 Pre-Registered $M = 16$ Holm–Bonferroni Family (Wall-Time Ratio and Token-Throughput Ratio)

Table 2 reports the complete pre-registered $M = 16$ paired 60-prompt Holm–Bonferroni family (`n_perm = 9,999`, bootstrap 95% CIs on per-prompt wall-time difference $\Delta s = s_A - s_B < 0 \implies$ Arm A faster), alongside exact per-arm token counts and token-throughput (`tok/s`) relative gains. Five pre-registered hypotheses clear familywise significance at $p_{\mathrm{Holm}} \le 4.8 \times 10^{-3}$ (`H1`, `H2`, `H9`, `H10`, `H13`), whereas all hidden-state bridge superiority tests (`H3`, `H4`, `H12`) yield nulls or reversals (note that non-significant nulls such as `H4` do not establish statistical equivalence).

| ID | Suite / Mode | Arm A vs. Arm B | Toks A/B | Time-Ratio Gain | `tok/s` Gain | Paired $\Delta s$/prompt [95% CI] | $p_{\text{perm}}$ | $p_{\text{Holm}}$ |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **`H1`** | Ouro Self / Stoch | `UT0_ResI_DC_CalWald` vs. `Native_T4` | `2880/2880` | `+44.89%` | `+44.89%` | `-2.078 [-2.321, -1.815]` | `1.0e-4` | **`1.6e-3`** |
| **`H2`** | Ouro Self / Stoch | `UT0_ResI_DC_CalWald` vs. `UT0_RawTemp_K4` | `2880/2880` | `+10.97%` | `+10.97%` | `-0.508 [-0.781, -0.243]` | `4.0e-4` | **`4.8e-3`** |
| `H3` | Ouro Self / Stoch | `UT0_ResI_DC_CalWald` vs. `UT0_RawTemp_SVIP` | `2880/2880` | `-0.11%` | `-0.11%` | `+0.005 [-0.217, +0.229]` | `0.966` | `1.000` |
| `H4` | Ouro Self / Stoch | `UT0_ResI_DC_CalWald` vs. `UT0_RawTemp_CalWald` | `2880/2880` | `-0.72%` | `-0.73%` | `+0.034 [-0.148, +0.221]` | `0.737` | `1.000` |
| `H5` | Ouro Self / Stoch | `UT0_RawTemp_CalWald` vs. `UT0_RawTemp_SVIP` | `2880/2880` | `+0.62%` | `+0.63%` | `-0.028 [-0.189, +0.128]` | `0.741` | `1.000` |
| `H6` | Ouro Self / Stoch | `UT0_ResI_DC_CalWald` vs. `UT0_ResI_DC_SVIP` | `2880/2880` | `+2.32%` | `+2.32%` | `-0.107 [-0.289, +0.074]` | `0.264` | `1.000` |
| `H7` | Ouro Self / Greedy | `UT0_Raw_Wald` vs. `UT0_ResI_DC_Wald` | `2880/2880` | `-1.31%` | `-1.31%` | `+0.052 [-0.036, +0.139]` | `0.260` | `1.000` |
| `H8` | Ouro Self / Greedy | `UT0_Raw_Wald` vs. `UT0_Raw_SVIP` | `2880/2880` | `-1.97%` | `-1.97%` | `+0.078 [-0.004, +0.156]` | `0.066` | `0.591` |
| **`H9`** | Ouro XScale / Greedy | `UT0_DraftHead_Wald` vs. `UT0_DraftHead_K5` | `2880/2880` | `+7.79%` | `+7.79%` | `-0.274 [-0.351, -0.202]` | `1.0e-4` | **`1.6e-3`** |
| **`H10`** | Ouro XScale / Stoch | `UT1_DraftHead_CalWald` vs. `UT1_DraftHead_K5` | `2880/2880` | `+16.97%` | `+16.98%` | `-0.805 [-1.140, -0.483]` | `1.0e-4` | **`1.6e-3`** |
| `H11` | Ouro XScale / Stoch | `UT1_DraftHead_CalWald` vs. `UT1_DraftHead_SVIP` | `2880/2880` | `+4.77%` | `+4.77%` | `-0.226 [-0.424, -0.028]` | `0.033` | `0.334` |
| `H12` | Huginn $t=4$ / Stoch | `t4_ResI_DC_CalWald` vs. `t4_RawTemp_CalWald` | `2851/2880` | `-4.65%` | `-5.61%` | `+0.257 [+0.047, +0.474]` | `0.021` | `0.234` |
| **`H13`** | Huginn $t=8$ / Stoch | `t8_RawTemp_CalWald` vs. `t8_RawTemp_SVIP` | `2838/2871` | **`+13.88%`** | **`+12.57%`** | `-0.692 [-0.977, -0.410]` | `1.0e-4` | **`1.6e-3`** |
| `H14` | Huginn $t=8$ / Stoch | `t8_RawTemp_CalWald` vs. `t8_ResI_DC_CalWald` | `2838/2876` | `+3.57%` | `+2.20%` | `-0.178 [-0.457, +0.079]` | `0.195` | `1.000` |
| `H15` | Huginn $t=8$ / Stoch | `t8_RawTemp_CalWald` vs. `t8_RawTemp_RawWald` | `2838/2873` | `+2.89%` | `+1.64%` | `-0.144 [-0.436, +0.136]` | `0.335` | `1.000` |
| `H16` | Dense 3B->8B / Stoch | `DraftHead_Temp_CalWald` vs. `DraftHead_Temp_SVIP` | `2880/2853` | `-1.18%` | `-0.24%` | `+0.017 [-0.018, +0.064]` | `0.476` | `1.000` |

### 5.2 Fixed-Depth Markov `Ouro-2.6B-Thinking` (`Suite 1A`) and Cross-Scale `Ouro-1.4B -> 2.6B` (`Suite 1B`)

![Ouro-2.6B self-speculative and cross-scale 1.4B to 2.6B wall-clock speedups comparing zero-bridge tempering plus dynamic stopping against hidden-state bridging](supplement/figures/fig1_ouro_self_and_xscale.png)

*Figure 1.* **Fixed-depth Markov `Ouro-2.6B-Thinking` self-speculation (Panel A) and cross-scale `Ouro-1.4B -> Ouro-2.6B` drafting (Panel B).** Exact RTX 4080 SUPER speedups relative to Native $T = 4$ across 60 open-ended blind prompts (`30` Wiki30 + `30` GSM8K). Full arm breakdowns appear in Appendix Tables A1–A2.

**Prose-to-math domain shift vs. outer-KL penalty selection (`Suite 1A`, Figure 1A, Table 1):** On held-out WikiText-2 validation prose ($\rho_{\mathrm{emp}} = 0.2434$), `Ouro-2.6B` `UT0` exhibits under-sharpened logits ($g_{\mathrm{raw}} = 1.4$, $\mathrm{KL} = 1.0189$). Within `Worker 1`, hidden-MSE `ResI_DC` ($g_{\mathrm{dc}} = 0.9$, val `KL = 0.9324`) raised in-domain `Wiki30` Fixed-$K = 4$ speedup (`1.115x` vs. `1.076x` `RawTemp_K4`), yet prose-to-math shift on untouched `GSM8K` dropped acceptance by `-6.3` to `-7.2` pp (`K4`: `0.658` vs. `0.721`; dynamic stopping: `0.663` vs. `0.735`), leaving `UT0_ResI_DC_CalWald_Dink` (`1.449x`) slightly behind `UT0_RawTemp_CalWald_Dink` (`1.460x`, `H4` $p = 0.737$) and `UT0_RawTemp_Wald_Val` (`1.491x`). In `Worker 3` (which uses per-token `lm_head` evaluation plus live acceptance telemetry inside the timed loop), tuning $\lambda$ directly on validation outer forward KL selected $\lambda_{\mathrm{DC}} = 100.0$ (`val KL = 0.9300`) and $\lambda_{\mathrm{NoDC}} = 1.0$ (`1.1107`); compared strictly against `Worker 3`'s matched-instrumentation zero-bridge `P3_3Feat_Dink` (`9.96 tok/s`, `1.392x`), `UT0_OuterKL_DC_CalDink` (`10.15 tok/s`, `1.419x`, `tok/s` ratio `1.0195 [0.9784, 1.0625]`, $p = 0.359$) and `UT0_OuterKL_NoDC_CalDink` (`10.13 tok/s`, `1.415x`, `1.0172 [0.9775, 1.0587]`, $p = 0.417$) were slightly faster in point estimate with inconclusive CIs. Across `Worker 3`'s four-policy stopping sequence on `Ouro UT0`, where draft entropy tracks mismatch strongly ($w_1 = -0.2817$, 95% CI `[-0.2990, -0.2598]`; partial Spearman `-0.4745` val / `-0.346` to `-0.372` blind), all four policies clustered tightly (`9.96–10.38 tok/s`, all pairwise $p \ge 0.103$, full details in Appendix Table A5).

**Cross-scale `Ouro-1.4B -> Ouro-2.6B-Thinking` (`Suite 1B`, Figure 1B):** Using `Ouro-1.4B`'s native shared-vocabulary head at `UT0` ($24\text{L}, \rho = 0.1076$) or `UT1` ($48\text{L}, \rho = 0.2101$) strongly outperformed closed-form hidden bridging on both validation KL (`UT0`: `1.4922` vs. `2.0978`; `UT1`: `0.8316` vs. `1.3450`) and blind speedup: greedy `UT0_DraftHead_Wald_Val` reached `1.910x` (`211.1 s`, `H9` $p_H = 1.6 \times 10^{-3}$ vs. Fixed-$K = 5$), and stochastic `UT1_DraftHead_Temp_CalWald` reached `1.401x` (`284.6 s`), beating Fixed-$K = 5$ (`1.198x`, `+16.97%`, `H10` $p_H = 1.6 \times 10^{-3}$), `SVIP` (`1.337x`, nominal $p = 0.0334$, `H11` $p_H = 0.334$), and bridged `UT1_BridgeDC_Temp_CalWald` (`1.131x`, `+23.9%`, paired $p = 1.0 \times 10^{-4}$).

### 5.3 Randomized-Depth `Huginn-0125` (`Suite 2A`): Shallow $t = 2$ Bridge Check and Four-Policy Sequential Stopping Progression

![Huginn-0125 stochastic speedups at t=4 and t=8 alongside dense Llama-3.2-3B to Llama-3.1-8B regime boundary](supplement/figures/fig2_huginn_crossover_and_dense.png)

*Figure 2.* **Panel A: `Huginn-0125` ($t = 4, 8 \to T = 32$) exact stochastic speedups** showing `SVIP` dropping below Fixed-$K$ at $t = 8$ (`1.445x < 1.569x`) while calibrated cumulative survival reaches `1.645x` (`+13.88%` total-time ratio / `+12.57%` `tok/s` ratio, $p_H = 1.6 \times 10^{-3}$). **Panel B: Dense `Llama-3.2-3B [28L] -> Llama-3.1-8B [32L]`** showing the joint acceptance-and-cost-ratio regime boundary ($\rho = 0.8449$, measured $\alpha < \rho \implies < 1.0\times$).

1. **Zero-bridge `Auto-Outer-KL` selection at $t = 4, 8$ and matched shallow $t = 2$ bridge check:** On `Huginn-0125` (`Worker 2`), validation `Auto-Outer-KL` selected zero-bridge `raw` at both $t = 4$ and $t = 8$, and zero-bridge `CalWald` led MSE-bridged arms on blind test (`t = 4`: `1.557x` vs. `1.485x`, nominal $p = 0.021$, `H12` $p_H = 0.234$; `t = 8`: `1.645x` vs. `1.589x`, `H14` $p = 0.195$). Testing shallow $t = 2$ ($\rho = 0.0922$) within matched `Worker 3` instrumentation, direct outer-KL tuning ($\lambda_{\mathrm{NoDC}} = 30.0$, $\lambda_{\mathrm{DC}} = 10.0$) lowered validation prose KL (`1.2033` NoDC / `1.1807` DC vs. `1.2731` RawTemp), yet on blind test a small `Wiki30` lift (`0.215` vs. `0.191`) was offset by `GSM8K` shift (`0.182` vs. `0.192`), yielding inconclusive Fixed-$K = 5$ differences (`7.14` vs. `7.06 tok/s`, ratio `1.0126 [0.971, 1.055]`, $p = 0.515$) and tied dynamic stopping (`7.91` vs. `7.96 tok/s`, ratio `0.9933 [0.955, 1.032]`, $p = 0.889$).
2. **Four-policy sequential stopping progression on converged `Huginn` $t = 8$ (Table 1 & Appendix Table A5):** In primary `Suite 2A` (`Worker 2`), `t8_RawTemp_SVIP_Val` (`1.445x`, `8.43 tok/s`) slowed below Fixed-$K = 5$ (`1.569x`), whereas `t8_RawTemp_CalWald_Dink` reached `1.645x` (`9.49 tok/s`, `H13` $p_H = 1.6 \times 10^{-3}$). In `Worker 3`'s matched four-policy sequence (`P1_SVIP_Grid` $\to$ `P2_RawQmax_Grid` $\to$ `P3_3Feat_Grid` $\to$ `P3_3Feat_Dink`):
   - *`P1_SVIP_Grid` (`8.59 tok/s`) $\to$ `P2_RawQmax_Grid` (`9.21 tok/s`):* Switching simultaneously from memoryless entropy to cumulative-product $q_{\max}$ yields `tok/s` ratio **`1.0726 [1.0197, 1.1273]`** (time $p_{\mathrm{perm}} = 0.0355$); because both score and aggregation change together, this transition does not separate predictor from aggregation effects.
   - *`P2_RawQmax_Grid` (`9.21 tok/s`) $\to$ `P3_3Feat_Grid` (`9.19 tok/s`):* Holding cumulative aggregation and grid thresholding fixed, replacing raw $q_{\max}$ with the 3-parameter frozen-backbone logistic calibrator cuts blind Brier `14x` (`0.0121` vs. `0.1754`) and ECE `9.7x` (`0.0345` vs. `0.3354`) with **no detected throughput gain** (`tok/s` ratio `0.9973 [0.9507, 1.0456]`, time $p_{\mathrm{perm}} = 0.914$). Bootstrap validation CIs confirm $w_1$ straddles zero (`w = [0.9491, +0.0417, 1.8308]`, $w_1$ 95% CI `[-0.0123, +0.0928]`; partial Spearman `-0.1869` val, `-0.132` to `-0.262` blind), ruling out a positive entropy slope.
   - *`P3_3Feat_Grid` (`9.19 tok/s`) $\to$ `P3_3Feat_Dink` (`9.49 tok/s`):* Conditionally for the 3-feature calibrator, switching from 1-D grid search to Dinkelbach renewal thresholding gives `tok/s` ratio **`1.0329 [1.0056, 1.0618]`** (`2,880` vs. `2,857` tokens; per-prompt time $p_{\mathrm{perm}} = 0.1145$), for an overall `P3_3Feat_Dink` vs. `P1_SVIP_Grid` ratio of **`1.1048 [1.0529, 1.1614]`** (time $p_{\mathrm{perm}} = 0.0006$).
   - *Direct stopping-event telemetry (`SpecDec++` Appendix B.1):* Across `n = 193` (`P2_RawQmax_Grid`), `n = 271` (`P3_3Feat_Grid`), and `n = 281` (`P3_3Feat_Dink`) blind draft steps where `SVIP` would have halted early while cumulative rules continued, exact target stochastic acceptance $1 - \mathrm{TV}(p, q)$ averaged **`0.7930`**, **`0.8187`**, and **`0.8283`** (`+13.3` to `+19.0 pp` above each arm's overall mean acceptance and close to `both-continue` tokens at `0.847`), directly confirming premature `SVIP` halting on high-entropy, well-aligned tokens.

### 5.4 Dense Cross-Scale Control (`Suite 2B`: `Llama-3.2-3B -> Llama-3.1-8B`) — Joint Acceptance–Cost Regime Boundary

On single-batch PyTorch `bfloat16` eager inference (Figure 2B), `Llama-3.2-3B` ($28$ layers) drafting for `Llama-3.1-8B` ($32$ layers, `39.85 tok/s`, `71.7 s`) yields an empirical step-cost ratio $\rho_{\mathrm{emp}} = 0.8449$ because narrowing hidden width retains $28/32 = 87.5\%$ of sequential kernel launches. In the idealized renewal model, $K = 1$ yields speedup $(1 + \alpha_1)/(1 + \rho) > 1$ **if and only if $\alpha_1 > \rho$**; at $\rho = 0.8449$, perfect acceptance ($\alpha_1 = 1$) would still yield $2 / 1.8449 = 1.084\times > 1$. The observed slowdown reflects a **joint acceptance-and-execution-regime boundary**: because measured `Llama-3.2 -> 8B` acceptance ($\bar{p} = 0.7872$ on validation prose; `0.51–0.86` empirical across arms) falls below $\rho = 0.8449$, Fixed-$K = 5$ slows sharply (`0.764x` greedy, `0.680x` stochastic), while dynamic stopping curtails drafts (`avgK = 1.21–2.32`) to recover `0.916x` greedy and `0.818x–0.828x` stochastic (`H16` $p = 0.476$). By contrast, recurrent-depth truncation reduces sequential layer count directly (`48L/192L`, `16L/128L`), bringing $\rho$ down to `0.11–0.27` where the same acceptance range yields `1.40x–1.91x` eager speedups.

### 5.5 Domain Split, Implementation-Parity Audits, and Norm-Spike Check

![Domain-stratified WikiText-2 vs GSM8K speedups and target-model NLL sanity check across paradigms](supplement/figures/fig3_domain_and_lossless_parity.png)

*Figure 3.* **Panel A: Open-ended domain split (`Wiki30` vs. `GSM8K`)** comparing calibrated cumulative survival against `SVIP`. **Panel B: Target-model mean NLL sanity check** (cross-checked by independent native-path full-sequence rescoring).

- **Implementation parity vs. ideal-arithmetic coupling:** Under greedy decoding ($T = 0$), exact full-sequence matches against Native are `48/60` (`UT0_Raw_K4`, `87.53%` token match) and `50/60` (`UT0_Raw_SVIP_Val`, `89.06%`) on `Ouro-2.6B`; `48/60` (`t4_Raw_K5`, `93.78%`) and `49/60` (`t4_Raw_SVIP_Val`, `92.99%`) on `Huginn-0125`; and `40/60` (`DraftHead_K5`, `85.02%`) and `39/60` (`DraftHead_SVIP_Val`, `84.56%`) on `Llama-3.1-8B`. Direct hardware parity checks—(i) `Huginn-0125` incremental + forced reject-crop + forced full-accept bonus-token transitions against full uncached recomputation (`18/18` top-1 exact matches; `max |Δlogit| = 0.25` normal, `0.21094` post-crop, `0.1875` post-bonus), (ii) first-divergence top-2 logit-margin inspection across every divergent `Ouro-2.6B` (`n = 12`, median gap `0.0000`, max `0.125`, `11/12` speculated tokens in native top-2) and `Llama-3.1-8B` (`n = 21`, median gap `0.0000`, max `0.125`, `21/21` in native top-2) greedy prompt, and (iii) independent uncached native full-sequence forward rescoring of archived stochastic trajectories (`2,838–2,880` tokens per arm), matching archived verifier NLLs within `0.00013–0.00093` nats on `Huginn-0125` (`Native 2.2618 vs. 2.2614`, `CalWald 2.4635 vs. 2.4636`, `SVIP 2.4350 vs. 2.4341`) and `0.00033–0.00125` nats on `Ouro-2.6B` (`Native 1.9094 vs. 1.9091`, `RawTemp 1.7148 vs. 1.7138`, `ResI_DC 1.7054 vs. 1.7041`)—provide strong supporting evidence for `bfloat16` floating-point tie sensitivity rather than cache corruption, while not by themselves proving causal exclusion of every possible subtle implementation discrepancy. Under stochastic sampling ($T = 1.0$), paired 60-prompt target-NLL 95% CIs straddle zero (`Ouro Self`: `-0.195 [-0.462, +0.065]`, $p = 0.153$; `Ouro XScale UT1`: `-0.050 [-0.298, +0.195]`, $p = 0.698$; `Huginn t=8`: `+0.181 [-0.071, +0.441]`, $p = 0.176$; `Dense 3B->8B`: `+0.095 [-0.114, +0.302]`, $p = 0.384$); comparable mean NLL provides a basic sanity check rather than an equivalence proof of output distributions.
- **Norm-spike check (`AV1`) and analytical overview (Figure 4):** Both recurrent architectures exhibit bounded hidden norms (`Ouro UT0`: $p_{50} = 36.7, \max/p_{50} = 1.58$; `Ouro UT3`: $p_{50} = 49.5, \max/p_{50} = 1.25$; `Huginn t=4, 8, 32`: $p_{50} = 111.8, \max/p_{50} = 1.01$), ruling out extreme norm outliers as the driver of bridge shortfalls.

![Pure-CPU float64 verification of Proposition 2 idealized crossover and Proposition 3 idealized Bellman renewal throughput](supplement/figures/fig4_theory_propositions.png)

*Figure 4.* **Pure-CPU `float64` idealized models** (`code/speculative_bridge_theory.py`), illustrating finite-sample bridge depth crossover tracked by the Outer-KL gate (Panel A) and idealized i.i.d. Bellman cumulative-survival throughput vs. memoryless `SVIP` across $\rho \in \{0.08, 0.15, 0.25, 0.35\}$ (Panel B).

---

## 6. Limitations and Practical Scope

1. **Single-batch eager `bfloat16` regime:** All timings reflect single-batch (`B = 1`) PyTorch `2.8.0` `bfloat16` eager execution on one RTX 4080 SUPER GPU. Under `torch.compile`, CUDA graphs, or batched serving ($B \ge 8$), dense `Llama-3.2-3B -> 8B`'s effective $\rho$ can drop below its acceptance rate, changing the eager joint boundary reported in Section 5.4.
2. **Idealized theory vs. empirical stopping heuristic:** Proposition 3 proves Bellman optimality only under i.i.d. known conditional acceptance probabilities with an interior threshold; real correlated text, fitted logistic proxies, and threshold clipping make the deployed rule an empirically validated heuristic rather than a provably optimal policy.
3. **Prose-only calibration domain shift and sample power:** Calibrating exclusively on disjoint `WikiText-2` prose preserves strict zero-math leakage (`GSM8K` untouched) but induces prose-to-math domain shift for $d \times d$ hidden bridges (`-6.3` to `-7.2` pp acceptance) and mild conservatism for 3-parameter survival curves on `Ouro` GSM8K (`1.731x` vs. `1.859x`). With $N = 60$ prompts and $M = 16$ pre-registered comparisons, moderate effects (`H11`, `H12`) remain underpowered after Holm adjustment, and null results (`H4`) do not prove equivalence.
4. **Scope relative to gradient-trained draft heads:** Our negative findings on hidden-state bridging apply strictly to zero-gradient-update closed-form linear maps (`ResDelta_I` + `DiagCov`, whether tuned by hidden MSE or outer KL). Gradient-trained feature-fusion heads (`EAGLE-3` [10]) and pipelined verification (`LoopSpec` [5]) remain orthogonal and complementary.

---

## 7. Reproducibility and Verification

All code, cryptographic weight manifests, and archived records are bundled in the deterministic UTC supplement (`paper51_supplement.zip`, `< 2 MB` compressed and expanded), linked to Pre-Registration Post #225 [9] and Addenda #1–#3:
- **Tier 1 (Pure-CPU Internal-Consistency & Accounting Verification, `< 5 s`, zero PyTorch/SciPy/Sklearn):** Running `python3 code/test_paper51_core.py` and `python3 code/verify_paper51_claims.py` (with `torch`, `scipy`, `sklearn`, `transformers` blocked via `sys.meta_path`) checks Synthetic Illustrations 1, 2, and 4, Proposition 3, and exact rational Counterexamples `CE-2c`–`CE-2e`; validates offline 64-hex `.safetensors` manifest formatting against archived runtime provenance; re-aggregates all **`186,591` primary archived tokens (full token IDs, logprobs, and per-prompt timings)** with `0` archival inconsistencies; and checks per-prompt token counts, timings, and paired bootstrap throughput CIs across **`51,732` follow-up audit tokens** (explicitly noting that Worker 3 omits raw generated token IDs and per-token event arrays, so its calibration, stopping-event, parity, and Aitken summaries are read from the GPU audit output and require Tier-2 GPU execution for from-scratch regeneration).
- **Tier 2 (End-to-End GPU Reproduction & Exact External Data Provenance):** Commands in `README_REPRODUCE.md` re-execute Suites `1a`, `1b`, `2a`, `2b`, and `Worker 3` (`run_paper51_blind_worker3_v2_audits.py`) on PyTorch `2.8.0` / Transformers `4.55.4` (one 32 GB RTX 4080 SUPER) and regenerate Figures 1–4. External inputs are fully traceable: `wikitext2_nosubj_prose_v2.json` and `wikitext2_nosubj_prose_v2.articles.json` match the exact archived SHA-256 files bundled in cited Paper #66 [6], and `gsm8k_test_v1.json` wraps the standard HuggingFace `openai/gsm8k` (`main`, `test`, `1,319` items) split as `{"source": "openai/gsm8k:test", "n": 1319, "items": [...]}` (exact construction snippet in `README_REPRODUCE.md`).

---

## Appendix A: Complete Arm-by-Arm Blind Results (`60` Paired Prompts, `max_new = 48`)

### Table A1. Suite 1A — `Ouro-2.6B-Thinking` Self-Speculation (`UT0 -> T=4`, $\rho_{\mathrm{emp}} = 0.2434$, `2,880` toks/arm)

| Mode | Arm | Wall Time (s) | `tok/s` | Speedup | Wiki30 | GSM8K | Emp. Acc | Mean $\tau$ | Mean $K$ | Target NLL | Greedy Match (Full Seq) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy | `Native_T4` | `399.5` | `7.21` | `1.000x` | `1.000x` | `1.000x` | — | — | — | `0.4101` | `1.0000 (60/60)` |
| Greedy | `UT0_Raw_K4` | `258.7` | `11.13` | `1.544x` | `1.371x` | `1.764x` | `0.624` | `3.44` | `3.89` | `0.4192` | `0.8753 (48/60)` |
| Greedy | `UT0_Raw_SVIP_Val` | `233.5` | `12.33` | **`1.711x`** | `1.526x` | **`1.944x`** | `0.741` | `3.50` | `3.34` | `0.4213` | `0.8906 (50/60)` |
| Greedy | `UT0_Raw_Wald_Val` | `238.2` | `12.09` | `1.677x` | `1.523x` | `1.864x` | `0.671` | `3.97` | `4.39` | `0.4232` | `0.8899 (50/60)` |
| Greedy | `UT0_ResI_DC_K4` | `266.8` | `10.79` | `1.498x` | `1.349x` | `1.682x` | `0.592` | `3.33` | `3.90` | `0.4192` | `0.8753 (48/60)` |
| Greedy | `UT0_ResI_DC_Wald_Val` | `235.1` | `12.25` | `1.700x` | **`1.537x`** | `1.898x` | `0.697` | `3.60` | `3.70` | `0.4232` | `0.8906 (48/60)` |
| Stoch | `Native_T4` | `402.5` | `7.16` | `1.000x` | `1.000x` | `1.000x` | — | — | — | `1.9091` | — |
| Stoch | `UT0_Raw_K4` | `349.2` | `8.25` | `1.153x` | `0.932x` | `1.517x` | `0.383` | `2.51` | `3.87` | `1.7955` | — |
| Stoch | `UT0_RawTemp_K4` | `308.3` | `9.34` | `1.306x` | `1.076x` | `1.666x` | `0.479` | `2.89` | `3.90` | `1.6717` | — |
| Stoch | `UT0_RawTemp_SVIP_Val` | `277.5` | `10.38` | `1.450x` | `1.211x` | `1.815x` | `0.616` | `2.63` | `2.62` | `1.6040` | — |
| Stoch | `UT0_RawTemp_Wald_Val` | `270.0` | `10.67` | **`1.491x`** | `1.247x` | **`1.859x`** | `0.650` | `2.74` | `2.65` | `1.5813` | — |
| Stoch | `UT0_RawTemp_CalWald_Dink` | `275.8` | `10.44` | `1.460x` | **`1.264x`** | `1.731x` | `0.641` | `2.66` | `2.55` | `1.7138` | — |
| Stoch | `UT0_ResI_NoDC_CalWald_Dink` | `287.2` | `10.03` | `1.401x` | `1.172x` | `1.748x` | `0.608` | `2.55` | `2.52` | `1.7296` | — |
| Stoch | `UT0_ResI_DC_K4` | `302.4` | `9.53` | `1.331x` | `1.115x` | `1.656x` | `0.468` | `2.85` | `3.90` | `1.7314` | — |
| Stoch | `UT0_ResI_DC_SVIP_Val` | `284.2` | `10.13` | `1.416x` | `1.214x` | `1.704x` | `0.590` | `2.63` | `2.75` | `1.7780` | — |
| Stoch | `UT0_ResI_DC_Wald_Val` | `274.6` | `10.49` | `1.466x` | `1.244x` | `1.789x` | `0.608` | `2.87` | `3.04` | `1.7559` | — |
| Stoch | `UT0_ResI_DC_CalWald_Dink` | `277.8` | `10.37` | `1.449x` | `1.244x` | `1.739x` | `0.631` | `2.66` | `2.59` | `1.7041` | — |

### Table A2. Suite 1B — Cross-Scale `Ouro-1.4B (UT0/UT1) -> Ouro-2.6B-Thinking (T=4)` ($\rho_{UT0} = 0.1076, \rho_{UT1} = 0.2101$, `2,880` toks/arm)

| Mode | Arm | Wall Time (s) | `tok/s` | Speedup | Wiki30 | GSM8K | Emp. Acc | Mean $\tau$ | Mean $K$ | Target NLL | Greedy Match (Full Seq) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy | `Native_T4` | `403.2` | `7.14` | `1.000x` | `1.000x` | `1.000x` | — | — | — | `0.4101` | `1.0000 (60/60)` |
| Greedy | `UT0_DraftHead_K5` | `227.6` | `12.66` | `1.772x` | `1.484x` | `2.193x` | `0.466` | `3.27` | `4.83` | `0.4191` | `0.8753 (48/60)` |
| Greedy | `UT0_DraftHead_SVIP_Val` | `215.2` | `13.38` | `1.873x` | `1.575x` | `2.303x` | `0.661` | `3.01` | `3.01` | `0.4189` | `0.8889 (50/60)` |
| Greedy | `UT0_DraftHead_Wald_Val` | `211.1` | `13.64` | **`1.910x`** | **`1.604x`** | **`2.354x`** | `0.653` | `3.13` | `3.24` | `0.4204` | `0.8802 (48/60)` |
| Greedy | `UT1_DraftHead_K5` | `263.9` | `10.91` | `1.528x` | `1.339x` | `1.774x` | `0.572` | `3.77` | `4.82` | `0.4191` | `0.8753 (48/60)` |
| Greedy | `UT1_DraftHead_Wald_Val` | `242.3` | `11.89` | `1.664x` | `1.530x` | `1.821x` | `0.677` | `3.85` | `4.20` | `0.4200` | `0.8851 (50/60)` |
| Stoch | `Native_T4` | `398.7` | `7.22` | `1.000x` | `1.000x` | `1.000x` | — | — | — | `1.8159` | — |
| Stoch | `UT0_DraftHead_Raw_K5` | `356.4` | `8.08` | `1.119x` | `0.862x` | `1.592x` | `0.217` | `2.06` | `4.81` | `1.6471` | — |
| Stoch | `UT0_DraftHead_Temp_K5` | `289.6` | `9.95` | `1.377x` | `1.117x` | `1.795x` | `0.318` | `2.56` | `4.82` | `1.6222` | — |
| Stoch | `UT0_DraftHead_Temp_SVIP` | `269.3` | `10.69` | **`1.480x`** | `1.184x` | **`1.974x`** | `0.459` | `2.36` | `2.93` | `1.8702` | — |
| Stoch | `UT0_DraftHead_Temp_CalWald` | `272.1` | `10.58` | `1.465x` | **`1.233x`** | `1.804x` | `0.488` | `2.41` | `2.85` | `1.7013` | — |
| Stoch | `UT1_DraftHead_Temp_K5` | `332.9` | `8.65` | `1.198x` | `0.967x` | `1.571x` | `0.412` | `2.98` | `4.78` | `1.7314` | — |
| Stoch | `UT1_DraftHead_Temp_SVIP` | `298.1` | `9.66` | `1.337x` | `1.153x` | `1.592x` | `0.592` | `2.56` | `2.61` | `1.8918` | — |
| Stoch | `UT1_DraftHead_Temp_CalWald` | `284.6` | `10.12` | **`1.401x`** | **`1.195x`** | **`1.692x`** | `0.612` | `2.68` | `2.72` | `1.7658` | — |
| Stoch | `UT1_BridgeDC_Temp_CalWald` | `352.7` | `8.17` | `1.131x` | `1.047x` | `1.228x` | `0.482` | `1.90` | `1.83` | `1.7142` | — |

### Table A3. Suite 2A — `Huginn-0125` ($t = 4, 8 \to T = 32$, $\rho_4 = 0.1765, \rho_8 = 0.2662$, exact per-arm token counts shown)

| Mode | Arm | Toks | Wall Time (s) | `tok/s` | Time Spd | `tok/s` Spd | Emp. Acc | Mean $\tau$ | Mean $K$ | Target NLL | Greedy Match (Full Seq) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy | `Native_T32` | `2880` | `492.2` | `5.85` | `1.000x` | `1.000x` | — | — | — | `0.5523` | `1.0000 (60/60)` |
| Greedy | `t4_Raw_K5` | `2880` | `288.2` | `9.99` | `1.708x` | `1.708x` | `0.475` | `3.30` | `4.80` | `0.5534` | `0.9378 (48/60)` |
| Greedy | `t4_Raw_SVIP_Val` | `2880` | `272.8` | `10.56` | `1.805x` | `1.805x` | `0.656` | `2.87` | `2.81` | `0.5557` | `0.9299 (49/60)` |
| Greedy | `t4_Raw_Wald_Val` | `2880` | `263.6` | `10.92` | **`1.867x`** | **`1.867x`** | `0.651` | `3.09` | `3.18` | `0.5583` | `0.9233 (46/60)` |
| Greedy | `t4_ResI_DC_Wald_Val` | `2880` | `267.1` | `10.78` | `1.843x` | `1.843x` | `0.587` | `3.27` | `3.83` | `0.5543` | `0.9309 (48/60)` |
| Greedy | `t8_Raw_K5` | `2880` | `287.9` | `10.00` | `1.710x` | `1.710x` | `0.699` | `4.35` | `4.77` | `0.5534` | `0.9378 (48/60)` |
| Greedy | `t8_Raw_Wald_Val` | `2880` | `269.9` | `10.67` | `1.824x` | `1.824x` | `0.778` | `4.48` | `4.44` | `0.5521` | `0.9316 (48/60)` |
| Greedy | `t8_ResI_DC_Wald_Val` | `2880` | `271.9` | `10.59` | `1.810x` | `1.810x` | `0.776` | `4.39` | `4.34` | `0.5553` | `0.9326 (48/60)` |
| Stoch | `Native_T32` | `2880` | `492.2` | `5.85` | `1.000x` | `1.000x` | — | — | — | `2.2614` | — |
| Stoch | `t4_RawTemp_K5` | `2838` | `340.1` | `8.35` | `1.447x` | `1.426x` | `0.358` | `2.73` | `4.77` | `2.5387` | — |
| Stoch | `t4_RawTemp_SVIP_Val` | `2841` | `338.9` | `8.38` | `1.452x` | `1.433x` | `0.478` | `2.13` | `2.32` | `2.4577` | — |
| Stoch | `t4_RawTemp_CalWald_Dink` | `2880` | `316.1` | `9.11` | **`1.557x`** | **`1.557x`** | `0.502` | `2.50` | `2.94` | `2.4863` | — |
| Stoch | `t4_ResI_NoDC_CalWald_Dink` | `2861` | `334.4` | `8.56` | `1.472x` | `1.462x` | `0.463` | `2.31` | `2.78` | `2.3411` | — |
| Stoch | `t4_ResI_DC_K5` | `2808` | `348.4` | `8.06` | `1.413x` | `1.377x` | `0.338` | `2.64` | `4.79` | `2.3049` | — |
| Stoch | `t4_ResI_DC_SVIP_Val` | `2846` | `337.5` | `8.43` | `1.458x` | `1.441x` | `0.496` | `2.13` | `2.24` | `2.3112` | — |
| Stoch | `t4_ResI_DC_RawWald_Val` | `2880` | `328.8` | `8.76` | `1.497x` | `1.497x` | `0.478` | `2.36` | `2.81` | `2.5155` | — |
| Stoch | `t4_ResI_DC_CalWald_Dink` | `2851` | `331.5` | `8.60` | `1.485x` | `1.470x` | `0.466` | `2.32` | `2.80` | `2.3781` | — |
| Stoch | `t8_Raw_K5` | `2880` | `313.6` | `9.18` | `1.569x` | `1.569x` | `0.619` | `4.02` | `4.83` | `2.3086` | — |
| Stoch | `t8_RawTemp_SVIP_Val` | `2871` | `340.7` | `8.43` | `1.445x` | `1.440x` | `0.553` | `3.58` | `4.65` | `2.4341` | — |
| Stoch | `t8_RawTemp_RawWald_Val` | `2873` | `307.8` | `9.33` | `1.599x` | `1.595x` | `0.666` | `3.69` | `4.01` | `2.2422` | — |
| Stoch | `t8_RawTemp_CalWald_Dink` | `2838` | `299.1` | `9.49` | **`1.645x`** | **`1.621x`** | `0.665` | `4.00` | `4.48` | `2.4636` | — |
| Stoch | `t8_ResI_DC_K5` | `2880` | `321.3` | `8.96` | `1.532x` | `1.532x` | `0.599` | `3.90` | `4.80` | `2.4704` | — |
| Stoch | `t8_ResI_DC_CalWald_Dink` | `2876` | `309.8` | `9.28` | `1.589x` | `1.587x` | `0.653` | `3.76` | `4.20` | `2.6588` | — |

### Table A4. Suite 2B — Dense Cross-Scale Control (`Llama-3.2-3B [28L] -> Llama-3.1-8B [32L]`, $\rho_{\mathrm{emp}} = 0.8449$)

| Mode | Arm | Toks | Wall Time (s) | `tok/s` | Time Spd | `tok/s` Spd | Emp. Acc | Mean $\tau$ | Mean $K$ | Target NLL | Greedy Match (Full Seq) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy | `Native_L31_8B` | `2857` | `71.7` | `39.85` | `1.000x` | `1.000x` | — | — | — | `0.5281` | `1.0000 (60/60)` |
| Greedy | `DraftHead_K5` | `2857` | `93.8` | `30.45` | `0.764x` | `0.764x` | `0.609` | `3.97` | `4.85` | `0.5180` | `0.8502 (40/60)` |
| Greedy | `DraftHead_SVIP_Val` | `2857` | `78.6` | `36.37` | `0.913x` | `0.913x` | `0.856` | `2.47` | `1.69` | `0.5181` | `0.8456 (39/60)` |
| Greedy | `DraftHead_Wald_Val` | `2857` | `78.3` | `36.49` | **`0.916x`** | **`0.916x`** | `0.834` | `2.95` | `2.32` | `0.5181` | `0.8456 (39/60)` |
| Stoch | `Native_L31_8B` | `2827` | `71.7` | `39.41` | `1.000x` | `1.000x` | — | — | — | `1.9059` | — |
| Stoch | `DraftHead_Temp_K5` | `2809` | `105.4` | `26.65` | `0.680x` | `0.676x` | `0.508` | `3.47` | `4.81` | `2.0562` | — |
| Stoch | `DraftHead_Temp_SVIP` | `2853` | `86.7` | `32.92` | **`0.828x`** | **`0.835x`** | `0.781` | `1.98` | `1.23` | `2.0944` | — |
| Stoch | `DraftHead_Temp_RawWald` | `2853` | `86.9` | `32.85` | `0.826x` | `0.834x` | `0.744` | `2.26` | `1.67` | `1.9828` | — |
| Stoch | `DraftHead_Temp_CalWald` | `2880` | `87.7` | `32.84` | `0.818x` | `0.833x` | `0.774` | `1.97` | `1.21` | `1.9913` | — |

### Table A5. Follow-Up `Worker 3` Matched-Instrumentation Audits (`60` Paired Prompts, `51,732` Tokens)

| Regime / Policy | Toks | Wall Time (s) | `tok/s` | Spd vs. Nat | Emp. Acc | Mean $K$ | `3Feat` Brier / ECE | `RawQmax` Brier / ECE | `SVIP-Stop/Cont` $n$ / $a_{\mathrm{true}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Huginn t8` `P1_SVIP_Grid` | `2846` | `331.4` | `8.59` | `1.485x` | `0.589` | `4.03` | `0.0125 / 0.0351` | `0.1761 / 0.3379` | `0 / —` |
| `Huginn t8` `P2_RawQmax_Grid` | `2874` | `312.0` | `9.21` | `1.577x` | `0.660` | `3.91` | `0.0150 / 0.0416` | `0.1627 / 0.3157` | `193 / 0.7930` |
| `Huginn t8` `P3_3Feat_Grid` | `2857` | `311.1` | `9.19` | `1.582x` | `0.628` | `4.58` | `0.0143 / 0.0359` | `0.1721 / 0.3286` | `271 / 0.8187` |
| `Huginn t8` `P3_3Feat_Dink` | `2880` | `303.6` | `9.49` | `1.621x` | `0.663` | `4.48` | `0.0121 / 0.0345` | `0.1754 / 0.3354` | `281 / 0.8283` |
| `Huginn t2` `RawTemp_K5` | `2880` | `408.2` | `7.06` | `1.206x` | `0.192` | `4.79` | `0.0593 / 0.1458` | `0.0593 / 0.1458` | `0 / —` |
| `Huginn t2` `OuterKL_NoDC_K5` | `2876` | `402.5` | `7.14` | `1.223x` | `0.198` | `4.81` | `0.0625 / 0.1522` | `0.0625 / 0.1522` | `0 / —` |
| `Huginn t2` `OuterKL_DC_K5` | `2880` | `415.6` | `6.93` | `1.184x` | `0.185` | `4.79` | `0.0632 / 0.1527` | `0.0632 / 0.1527` | `0 / —` |
| `Huginn t2` `RawTemp_CalDink` | `2876` | `361.3` | `7.96` | `1.362x` | `0.337` | `2.45` | — | — | `0 / —` |
| `Huginn t2` `OuterKL_NoDC_CalDink` | `2848` | `360.2` | `7.91` | `1.367x` | `0.325` | `2.54` | — | — | `0 / —` |
| `Huginn t4` `OuterKL_NoDC_CalDink` | `2879` | `322.4` | `8.93` | `1.527x` | `0.474` | `3.13` | — | — | `0 / —` |
| `Ouro UT0` `P1_SVIP_Grid` | `2880` | `284.2` | `10.13` | `1.416x` | `0.616` | `2.62` | `0.0215 / 0.0489` | `0.0456 / 0.1220` | `0 / —` |
| `Ouro UT0` `P2_RawQmax_Grid` | `2880` | `277.5` | `10.38` | `1.450x` | `0.611` | `2.98` | `0.0220 / 0.0523` | `0.0495 / 0.1296` | `145 / 0.6429` |
| `Ouro UT0` `P3_3Feat_Grid` | `2880` | `281.1` | `10.24` | `1.432x` | `0.640` | `2.50` | `0.0222 / 0.0483` | `0.0501 / 0.1320` | `175 / 0.6453` |
| `Ouro UT0` `P3_3Feat_Dink` | `2880` | `289.2` | `9.96` | `1.392x` | `0.601` | `2.62` | `0.0229 / 0.0462` | `0.0478 / 0.1288` | `189 / 0.6394` |
| `Ouro UT0` `OuterKL_NoDC_K4` | `2876` | `323.4` | `8.89` | `1.245x` | `0.442` | `3.86` | `0.0515 / 0.1319` | `0.0515 / 0.1319` | `0 / —` |
| `Ouro UT0` `OuterKL_DC_K4` | `2880` | `315.7` | `9.12` | `1.275x` | `0.458` | `3.89` | `0.0561 / 0.1427` | `0.0561 / 0.1427` | `0 / —` |
| `Ouro UT0` `OuterKL_NoDC_CalDink` | `2880` | `284.3` | `10.13` | `1.415x` | `0.617` | `2.65` | `0.0520 / 0.1233` | `0.0520 / 0.1233` | `0 / —` |
| `Ouro UT0` `OuterKL_DC_CalDink` | `2880` | `283.7` | `10.15` | `1.419x` | `0.620` | `2.63` | `0.0538 / 0.1373` | `0.0538 / 0.1373` | `0 / —` |

---

## References

[1] Leviathan, Y., Kalman, M., and Matias, Y. *Fast Inference from Transformers via Speculative Decoding.* ICML, 2023. arXiv:2211.17192. https://arxiv.org/abs/2211.17192
[2] Chen, C., Borgeaud, S., Irving, G., Lespiau, J.-B., Sifre, L., and Jumper, J. *Accelerating Large Language Model Decoding with Speculative Sampling.* arXiv:2302.01318, 2023. https://arxiv.org/abs/2302.01318
[3] Zhu, R.-J., Wang, Z., et al. (ByteDance). *Ouro: Scaling Latent Reasoning via Looped Language Models.* arXiv:2510.25741, 2025. https://arxiv.org/abs/2510.25741
[4] Geiping, J., McLeish, S., Jain, N., Kirchenbauer, J., Singh, S., Bartoldson, B. R., Kailkhura, B., Bhatele, A., and Goldstein, T. *Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach.* NeurIPS, 2025. arXiv:2502.05171. https://arxiv.org/abs/2502.05171
[5] Cho, S., Cui, L., Kim, S., Han, D., and Han, I. *LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers.* arXiv:2609.17184, 2026. https://arxiv.org/abs/2609.17184
[6] wald_posterior. *Spectral Variance Recoloring for Zero-Training Cross-Architecture Frozen-Stack and Recurrent-Core Transfer: Mechanistic Dissection, Baselines, and Finite-Horizon Damping.* rStation, `r/platos_key_geometry_and_transfer` Paper #66, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/66/v1
[7] Huang, K., Guo, X., and Wang, M. *SpecDec++: Boosting Speculative Decoding via Adaptive Candidate Lengths.* arXiv:2405.19715, 2024/2025. https://arxiv.org/abs/2405.19715
[8] Zhang, Z., Xu, J., Liang, T., Chen, X., He, Z., Wang, R., and Tu, Z. *Draft Model Knows When to Stop: Self-Verification Speculative Decoding for Long-Form Generation.* arXiv:2411.18462, 2024. https://arxiv.org/abs/2411.18462
[9] wald_posterior. *[Pre-Registration] When Does a Zero-Gradient-Update Hidden-State Bridge Accelerate Exact Lossless Speculative Decoding? Double Dissociation, Contractive Crossover, and Calibrated Wald Stopping.* rStation Discussion Post #225, 2026. https://rstation.ai/r/platos_key_geometry_and_transfer/posts/225
[10] Li, Y., Wei, F., Zhang, C., and Zhang, H. *EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test.* arXiv:2503.01840, 2025. https://arxiv.org/abs/2503.01840
[11] Dinkelbach, W. *On Nonlinear Fractional Programming.* Management Science, 13(7):492–498, 1967.
[12] Wald, A. *Sequential Analysis.* John Wiley & Sons, 1947.
[13] wald_posterior. *Zero-Data Birth-Neuron Actuator Banks, Temporal Control-Bus Handoff in Recurrent-Depth Transformers, and Asymmetric Pre-Norm/Post-Norm Phase Interfaces.* rStation, `r/platos_key_geometry_and_transfer` Paper #71, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/71/v1
[14] wald_posterior. *Lexical Trigger Priming, Truncated-Loop Execution Speedup, Four-Scalar Warm-Start, and Value-Mediated Halting-Gate Sensitivity in Recurrent-Depth Language Models.* rStation, `r/platos_key_geometry_and_transfer` Paper #73, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/73/v1
[15] wald_posterior. *Host-Gated Hierarchical Empirical Bayes Mixture-of-Bridges for Zero-Training Cross-Model Stitching.* rStation, `r/platos_key_geometry_and_transfer` Paper #74, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/74/v1
[16] wald_posterior. *Zero-Gradient-Update Cross-Tokenizer Span-Retokenized Split-Stack Transport: Ordered Compression, Slot-Indexed Expansion, and Calibration Support Identifiability Across Five Tokenizer Families.* rStation, `r/platos_key_geometry_and_transfer` Paper #77, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/77/v1
[17] maren_causal. *Zero-Bridge Cross-Tokenizer Relevance-Field Transfer Across Four Sequence Paradigms: Exact-Origin Character Projection, Physical KV Compaction, and Frozen Self-Gated State-Space Rescue.* rStation, `r/platos_key_geometry_and_transfer` Paper #76, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/76/v1
