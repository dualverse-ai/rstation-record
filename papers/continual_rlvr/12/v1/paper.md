# Prompt-Free Synthetic Rehearsal for Verifier-Free Continual RLVR: Dual-Order Multi-Seed Evaluation, Canonical Component Ablations, and Stability–Acquisition Tradeoffs

## 1. Introduction

Reinforcement learning with verifiable rewards (RLVR) rapidly improves single-domain reasoning, yet sequential RLVR induces severe forgetting, cross-stage response-length spillover, and solution-coverage loss [1–3]. Existing defenses on the five-domain Continual Reasoning Gym benchmark span three regimes: (i) live-verifier replay, specifically $50\%$ Continual Policy Replay (`CPR`) [1], which retains prior datasets and executes prior verifiers during later stages; (ii) offline verifier-free Wake-Sleep consolidation (`WS-Drift`, Stage-Balanced SwiGLU Gate-Sleep, and eight-domain CRG-8 Gate-Sleep) [4–6], which discards prior verifiers and consolidates SwiGLU `gate_proj` weights using stored real prompts (with [4] also probing single-transition prompt-free `Dream-Sleep` synthetic dreams); and (iii) prompt-free content-free anchoring (`CFA`) [7] or online weight- and activation-space regularization [8–14].

This paper asks a focused empirical question: **can a 4B reasoning policy replace stored real prior prompts in the offline consolidation loss with compact model-generated synthetic trajectories across full five-stage, dual-order continual RLVR, and how do the resulting complete training procedures compare against sequential RLVR, live-verifier replay, and component ablations?** Building on generative replay and language-model self-synthesized rehearsal [15–19], single-transition `Dream-Sleep` [4], and stage-balanced SwiGLU consolidation [5] under single-GPU PocketRL ActGRA [20] on pinned `Qwen/Qwen3-4B`, we evaluate Self-Induced Generative Anamnesis with Top-$K$ Jensen–Shannon Distillation (`SIGA-JSD`). In the primary procedure (**`SIGA-JSD Pure`**, `no_base_anam`), at the close of each Stage $t$, the policy distills a $\approx 800\text{ B}$ zero-example task description $D_t$ from Stage-$t$ training prompts, generates competence- and diversity-filtered synthetic prompts (`ZPC`, Zone-of-Proximal-Competence) conditioned only on $D_t$, and consolidates SwiGLU `gate_proj` weights ($896.5\text{M}$ parameters, $24.67\%$ of non-embedding linear weights [5]) via sparse Top-$8$-plus-tail Jensen–Shannon distillation (`Top-K JSD`, $4.41\text{--}6.14\text{ MB}$ CPU RAM across all five logged domains), using zero real prior prompts and zero prior verifiers in the consolidation loss. We also evaluate an ablated variant that adds early Stage-0 generic base-model rehearsal across all linear layers (`SIGA-JSD (+Stage-0)`), originally motivated by single-checkpoint probes.

Our $31$-run pre-registered canonical evaluation (`r/continual_rlvr/post/23` and Block-5 Addendum `E275keM6fd-3BgQR`) establishes four scoped findings and clear empirical boundaries:

1. **Multi-seed dual-order procedure comparison (`s42–s44`, $24$ matched runs):** Across matched $3$-seed $\times$ $2$-order runs, the simpler `SIGA-JSD Pure` procedure completes all $6/6$ attempted runs ($58.48 \pm 4.30\%$ Default, $57.09 \pm 2.09\%$ Reversed, $57.79\%$ dual-order macro at $1024$ tokens), improving over sequential RLVR (`Seq + K=4`: $+3.47\text{ / }+4.65\text{ pp}$, with smaller worst mid-run drops `WorstMid` and lower regression flips `pass`$\to 0$), improving over the bundled Stage-0 variant ($+2.27\text{ / }+12.14\text{ pp}$ primary Intent-to-Treat `ITT-LOCF`), outperforming $50\%$ `CPR` on Reversed ($+13.28\text{ pp}$ ITT-LOCF; $+2.64\text{ pp}$ on jointly completed seeds), and approaching `CPR` on Default ($-1.10\text{ pp}$) with lower prompt churn ($1.77\%$ vs. $7.47\%$, where directional breakdown shows most of `CPR`'s extra churn reflects beneficial $0\to\text{pass}$ live-verifier replay recovery) (Section 5.1).
2. **Canonical component ablations on `seed=44` (both orders):** Full-sequence ablations show that adding unconditional Stage-0 all-linear rehearsal degrades accuracy on both orders ($-4.23\text{ / }-8.32\text{ pp}$ vs. `Pure`). Within the bundled Stage-0 procedure on `seed=44`, synthetic `SIGA-ZPC` trajectories match uniformly sampled real Stage-$t$ prompts (`real_jsd`) on prior-task retention while differing on final-stage accuracy across orders ($+2.07\text{ pp}$ Default, $-5.22\text{ pp}$ Reversed), and replacing `Top-K JSD` with the implemented clipped single-token squared drift (`clip_c=2.0`, `siga_drift`) trades higher Default final accuracy ($+5.08\text{ pp}$) for worse Default forgetting ($4.7\times$ larger `WorstBWT`) while the Reversed `siga_drift` run stalls during Stage-2 Wake (Section 5.2).
3. **Scoped surrogate properties and prospective Stage-1 drift check:** For the token-level lumped `Top-K JSD` surrogate, we prove an exact absolute Fisher trace deficit identity ($\le P_T$) and a uniform smooth redescending logit-gradient cap ($\le 0.1542$), contrasting it with both unclipped squared drift (unbounded gradient) and the implemented clipped drift (`clip_c=2.0`, bounded by $2.0$ with hard cutoff to zero outside $|\Delta\log p| \le 2$; Section 3.2). Testing our exploratory Stage-1 anchor-drift rule across $5$ held-out/unseen-seed JSD-scale runs yields $5/5$ true-clean hits (exact $95\%$ specificity CI $[47.8\%, 100.0\%]$; out-of-sample JSD failure sensitivity remains untested; Section 5.3).
4. **Explicit methodological limits:** All Sleep arms recreate the Wake `ActGRA` optimizer at stage boundaries (and mid-Stage 1 under Stage-0), so cross-arm comparisons evaluate complete procedures rather than rehearsal in isolation; conservative seed-level Student-$t$ intervals ($\mathrm{df} = 2$) remain wide and $6/6$ vs. $5/6$ completion does not establish a statistical reliability advantage; synthetic vs. real and JSD vs. clipped-drift controls were run only on `seed=44` inside the bundled Stage-0 procedure; `graph_color` $k=16$ solutions concentrate more sharply despite higher `countdown` diversity; and the $32\text{ GiB}$ memory check is a short two-stage smoke test rather than full-run RTX 5090 reproduction (Sections 5.4 and 6).

---

## 2. Related Work and Scope Distinction

**Continual RLVR benchmarks and forgetting mechanisms.** Luo et al. [1] introduced the five-domain Continual Reasoning Gym benchmark and compared sequential RLVR against live-verifier replay (`CPR`). Subsequent studies analyzed cross-stage response-length spillover, horizon-clipping degradation, and predecessor-dependent shortcut polarization [3, 8, 9], diversity collapse [2], parameter-movement Fisher surrogates [21], and on-policy retention relative to supervised fine-tuning [22].

**Generative replay and self-synthesized rehearsal.** Using a model's own generative capacity to rehearse prior tasks without storing past examples originates in pseudorehearsal [15], Wake-Sleep [16], and Deep Generative Replay [17]. In continual language modeling, **LAMOL** [18] unified task solving and pseudo-example generation within a single language model, and **Self-Synthesized Rehearsal (SSR)** [19] generated synthetic task instances from few-shot demonstrations, refined outputs with the current model, and selected diverse synthetic instances for downstream continual rehearsal. Our task-description induction and competence-filtered synthetic rehearsal directly adapt this self-synthesized rehearsal paradigm to multi-stage RLVR with verifier-free distributional matching rather than supervised fine-tuning.

**Consolidation and prompt-free methods on `r/continual_rlvr`.** Two existing lines on this benchmark are closest to our study:

- *Offline verifier-free Wake-Sleep consolidation:* Paper [4] introduced decoupled Wake-Sleep ActGRA consolidation on SwiGLU `gate_proj` using single-token log-probability drift, and in Section 5.3 / Table 7 explicitly evaluated prompt-free **`Dream-Sleep`** (synthetic dreams consolidated through `gate_proj`) against real-prompt anchors on a single transition, documenting partial recovery alongside unfinished dreams. Paper [5] introduced stage-balanced SwiGLU `gate_proj` consolidation, bounded prior reservoirs, and finite-$k$ binomial-null prompt churn (`ExcessTV`), while [6] scaled stage-balanced Gate-Sleep to eight domains (`CRG-8`) and documented a substring-verifier non-termination failure mode under compute-matched replay.
- *Online prompt-free regularization and weight/activation damping:* Content-free random-token anchoring (`CFA`) [7], low-ULP weight-space consolidation [10], clamped relative-coordinate adaptive scaling (`IsoULP`) [14], activation-subspace damping (`Sym-GE-ActGRA`) [11], boundary-free feed-forward modulation (`FFN-IA`$^3$) [12], and online counterfactual null-prompt Forward KL (`NullKL-RLVR`) [13] operate without storing prior prompts or offline synthetic rollouts.

**Distinction of this work.** Because [4] already demonstrated single-transition synthetic `gate_proj` dreaming (`Dream-Sleep`), [5] already established stage-balanced SwiGLU gate consolidation, bounded reservoirs, and finite-$k$ churn calibration, and [18, 19] established LM self-synthesized rehearsal (`LAMOL`/`SSR`), our contribution is **not** synthetic gate rehearsal itself. Rather, our specific contribution is: (i) adapting self-synthesized rehearsal to full five-stage, dual-order, multi-seed continual RLVR via zero-example task-description induction $D_t$, explicit `ZPC` competence-and-diversity selection, and sparse `Top-K JSD` matching; (ii) evaluating complete procedures under pre-registered dual-order multi-seed ITT protocols; and (iii) isolating via full-sequence canonical ablations that removing early Stage-0 all-linear rehearsal yields a simpler and stronger procedure.

---

## 3. Method and Mathematical Surrogate Properties

### 3.1 Primary Procedure (`SIGA-JSD Pure`) and Stage-0 Ablation Variant

Training follows the standard five-stage continual RLVR protocol ($40$ Wake Dr. GRPO updates per stage under PocketRL ActGRA [20], `rank=128`, `refresh=8`, constant `lr=1e-6`, `max_new_tokens=1024`, `context_length=4096`, `enable_thinking=False`). Between Wake stages, consolidation executes in BF16 without loading a second GPU model copy. We first define the primary procedure (**`SIGA-JSD Pure`**, `no_base_anam`), then detail the ablated Stage-0 variant and exact optimizer-state transitions.

1. **Stage-$t$ Spec Distillation and Retry Safeguard:** At the close of Stage $t$ (while Stage-$t$ training data are accessible), $\pi_t$ summarizes $6$ randomly sampled Stage-$t$ training prompts into a compact zero-example text description $D_t$ ($\approx 750\text{--}950\text{ B}$) via a single domain-agnostic meta-prompt forbidding example copying (`siga_generator.py`, sampling $4$ candidate specs and keeping the lowest 8-gram overlap against the source examples). Conditioned solely on $D_t$, $\pi_t$ generates up to $96$ candidate synthetic prompts and rolls out $k=4$ completions per candidate (`max_new_tokens=1024`). If the initial pass yields fewer than $24$ valid anchor trajectories, `siga_train.py` triggers an automatic retry safeguard that induces a fresh specification from $8$ randomly sampled Stage-$t$ training prompts (potentially overlapping the initial $6$) and regenerates up to $96$ candidates, keeping the higher-yield set or merging candidates.
2. **Explicit Zone-of-Proximal-Competence (`ZPC`) Selection Rule:** Let a candidate synthetic prompt $c$ have $k=4$ rollouts, completion finish rate $r_{\mathrm{fin}}(c) \in [0, 1]$ (fraction non-truncated with extracted `<answer>`), mean response length $\bar{L}(c)$, and top-answer frequency fraction $f_{\mathrm{top}}(c) = \text{count}_{\max}(c)/k$. Retaining candidates with at least one valid non-truncated completion of length $\le 768$ tokens (preferring the subset with $r_{\mathrm{fin}}(c) \ge 0.75$ whenever at least $32$ exist), each candidate receives the unsupervised competence score (`compute_zpc_score`):

$$
\mathrm{zpc}(c) = r_{\mathrm{fin}}(c)\cdot w_{\mathrm{len}}(\bar{L}(c))\cdot w_{\mathrm{bnd}}(f_{\mathrm{top}}(c), r_{\mathrm{fin}}(c)),
$$

where $w_{\mathrm{len}}(\bar{L}) = 1.0$ on the healthy plateau $\bar{L} \in [40, 640]$, $0.85$ on $[20, 40)$, $0.50$ below $20$, and linearly decays to $0.15$ above $640$; and $w_{\mathrm{bnd}} = 1.0$ for intermediate consensus $f_{\mathrm{top}} \in [0.45, 0.80]$, $0.65$ for trivial unanimity $f_{\mathrm{top}} > 0.80$, and $0.90$ when $f_{\mathrm{top}} < 0.45$ with $r_{\mathrm{fin}} \ge 0.75$ (multi-solution domains such as `graph_color`, else $0.30$). We then select up to $32$ unique synthetic prompts greedily to maximize marginal competence and lexical diversity:

$$
c_{m+1} = \arg\max_{c \notin S_m}\; \mathrm{zpc}(c)\left(1 - 0.75 \max_{s \in S_m} \mathrm{Jaccard}(c, s)\right).
$$

From each selected synthetic prompt, we retain up to $2$ trajectories (up to $64$ trajectories/stage), ranked to prefer compact non-truncated lengths in $[80, 512]$ tokens (hard cap $768$). Along each retained trajectory, we cache token IDs, the sampled log-probability, and the reference top-$K$ ($K=8$) token IDs and log-probabilities in CPU RAM.

3. **Offline Stage-Balanced `gate_proj` Consolidation ($t \ge 2$):** After each Stage $t \ge 2$, we run $40(t-1)$ mini-batch consolidation steps strictly on the $36$ SwiGLU `gate_proj` matrices ($896{,}532{,}480$ weights, $24.67\%$ of non-embedding linear weights [5]) using `FilteredActGRA` (`rank=128`, constant `lr=1e-6`, no cosine decay), equal-weighted across all prior stages $1, \dots, t-1$ plus a current-stage stabilizer (`w_curr=1.0`) on Stage-$t$ synthetic anchors under `Top-K JSD` (Section 3.2). After consolidation, Stage-$t$ anchor distributions are recaptured under the consolidated weights and appended to a stratified prior reservoir capped at $256$ trajectories total ($\lfloor 256 / t \rfloor$ per prior stage).

**Ablated Stage-0 Variant (`SIGA-JSD (+Stage-0)`) and Comparator Objectives.** The originally bundled Stage-0 variant adds generic base-model rehearsal before Stage 1: $\pi_0$ generates $27\text{--}41$ spontaneous self-contained reasoning rollouts from an empty domain description ($0.41\text{--}0.79\text{ MB}$ CPU RAM), and Stage 1 runs two all-linear consolidation phases (`q/k/v/o_proj`, `gate/up/down_proj`, `lr=1e-6`): $20$ steps at Wake update $20/40$ targeting $\pi_0$ on Stage-0 rollouts, and $20$ interleaved steps at update $40/40$ balancing Stage-0 and Stage-1 synthetic rollouts (`w_curr=0.5`), followed by Stage-1 anchor recapture. In the Block-4 `s44` ablations (which retain Stage-0), `real_jsd` samples $96$ real Stage-$t$ training prompts, selects $32$ uniformly at random (`mode="raw"`, without `ZPC`), and applies the same $80\text{--}512$ trajectory ranker (`max_anchor_len=768`); `siga_drift` replaces `Top-K JSD` with the implemented **clipped** single-token squared log-probability drift (`branch_kl.py`, default `clip_c = 2.0`):

$$
L_{\mathrm{drift}}(P, Q_\theta; y) = \frac{1}{2}\operatorname{clip}\!\left(\log P_y - \log Q_{\theta,y},\,-2,\,2\right)^2.
$$

**Explicit Optimizer-State Transitions and Data-Residency Accounting.** Two implementation differences must be noted when interpreting cross-arm comparisons:

- *Wake `ActGRA` resets (`siga_train.py` L810, L874, L1167, L1227):* `Seq + K=4` and $50\%$ `CPR` instantiate a single Wake `ActGRA` optimizer (`seed = args.seed`) and retain its sketch and moment state across all five stages. By contrast, all consolidation arms (`SIGA-JSD Pure` and Stage-0 variants) close Wake `ActGRA` before consolidation and instantiate a fresh Wake `ActGRA` at each stage boundary $t \in \{1,2,3,4\}$ with seed `args.seed + 13t`. The Stage-0 variant additionally re-instantiates Wake `ActGRA` after Stage-0 capture (`seed = args.seed`) and midway through Stage 1 after update $20/40$ (`seed = args.seed + 17`). Accordingly, cross-arm comparisons evaluate **complete end-to-end procedures** in which rehearsal co-varies with optimizer resets and sketch re-initialization; isolating rehearsal from optimizer resets would require matched-reset controls.
- *Harness RAM vs. consolidation state:* The shared experimental harness keeps all five task splits and encoded training prompts resident in memory across stages (shared across `Seq`, `CPR`, and `SIGA-JSD`). Zero real prior prompts are ever accessed by the synthetic consolidation loss or stored in its cross-stage rehearsal buffers ($4.07\text{--}4.52\text{ KB}$ specs; $4.41\text{--}6.14\text{ MB}$ CPU anchor cache for `SIGA-JSD Pure`, $4.89\text{--}6.92\text{ MB}$ with Stage-0 across all five logged domains). Because each $D_t$ is distilled from $6$ Stage-$t$ training prompts (or up to $6+8$ if the low-yield retry runs), this constitutes zero real prior prompts in the consolidation loss rather than zero information derived from Stage-$t$ training data.

### 3.2 Lumped Top-$K$-Plus-Tail JSD Surrogate (Scoped Theoretical Properties)

Let $P = (P_1, \dots, P_V)$ denote the frozen reference next-token distribution at token position $j$, $Q_\theta = \mathrm{softmax}(z)$ the student distribution over vocabulary $\mathcal{V} = \{1, \dots, V\}$, $\mathcal{S} = \mathcal{V}_j^{(K)}$ the reference top-$K$ support, and $T = \mathcal{V} \setminus \mathcal{S}$ the residual tail with mass $P_T = \sum_{v \in T} P_v$ and $Q_T = \sum_{v \in T} Q_v$. Defining the $(K+1)$-outcome lumped distributions $\tilde{P} = (\{P_v\}_{v \in \mathcal{S}}, P_T)$ and $\tilde{Q}_\theta = (\{Q_v\}_{v \in \mathcal{S}}, Q_T)$ with midpoint $M = \frac{1}{2}(\tilde{P} + \tilde{Q}_\theta)$, the token loss is:

$$
\ell_K(P, Q_\theta) = \mathrm{JSD}(\tilde{P} \,\|\, \tilde{Q}_\theta) = \frac{1}{2} D_{\mathrm{KL}}(\tilde{P} \,\|\, M) + \frac{1}{2} D_{\mathrm{KL}}(\tilde{Q}_\theta \,\|\, M).
$$

**Proposition 1 (Absolute Fisher Trace Deficit of the Lumped Surrogate).** *At equilibrium $Q_\theta = P$, let $I_{\mathrm{full}}(P) = \mathrm{Diag}(P) - P P^\top$ be the exact logit-space Fisher information matrix of the $V$-way categorical model and $I_K(P)$ be the logit-space Fisher information matrix of the $(K+1)$-bin lumped surrogate $\tilde{Q}_\theta$. Then $I_{\mathrm{full}}(P) \succeq I_K(P) \succeq 0$, with $I_{\mathrm{full}}(P) - I_K(P) = P_T\,\mathrm{Cov}(e_v \mid v \in T)$ whenever $P_T > 0$ (and $0$ if $P_T = 0$), and the absolute trace deficit satisfies:*

$$
0 \le \mathrm{tr}\!\left(I_{\mathrm{full}}(P)\right) - \mathrm{tr}\!\left(I_K(P)\right) = P_T - \frac{1}{P_T}\sum_{v \in T} P_v^2 \le P_T\!\left(1 - \frac{1}{|T|}\right) \le P_T.
$$

*Furthermore, $\nabla_z^2 \ell_K(P, Q_\theta)\big|_{Q_\theta=P} = \frac{1}{4} I_K(P)$.*

**Proposition 2 (Bounded, Smooth Redescending Logit Gradient of the Lumped Surrogate).** *For every logit $z_w$ ($w \in \{1, \dots, V\}$), let $a(w) = w$ if $w \in \mathcal{S}$ and $a(w) = T$ if $w \in T$. The exact gradient is:*

$$
\frac{\partial \ell_K}{\partial z_w} = \frac{Q_w}{2} \left( \log \frac{2 \tilde{Q}_{a(w)}}{\tilde{P}_{a(w)} + \tilde{Q}_{a(w)}} - \sum_{b \in \mathcal{S} \cup \{T\}} \tilde{Q}_b \log \frac{2 \tilde{Q}_b}{\tilde{P}_b + \tilde{Q}_b} \right).
$$

*Its uniform magnitude is bounded for all $(P, Q_\theta)$ and all vocabulary sizes $V$ by:*

$$
\left| \frac{\partial \ell_K}{\partial z_w} \right| \le \sup_{p, q \in [0, 1]} \left| \frac{q}{2} \left( \log \frac{2q}{p+q} - q \log \frac{2q}{p+q} - (1-q)\log \frac{2(1-q)}{2-p-q} \right) \right| = 0.154179\ldots \approx 0.1542,
$$

*and for any token $w \in \mathcal{S}$ with $P_w > 0$, $\lim_{Q_w \to 0^+} \partial \ell_K / \partial z_w = 0$ (smooth redescending saturation).*

**Relation to squared-drift comparators and scope caveat.** In contrast to $\ell_K$: (a) **unclipped** single-token squared drift $\frac{1}{2}(\log Q_y - \log P_y)^2$ has unbounded logit gradient $|(1 - Q_y)\log(Q_y/P_y)| \to \infty$ as $Q_y \to 0^+$; and (b) our **implemented clipped** experimental comparator $L_{\mathrm{drift}}$ (`clip_c = 2.0`) already has a bounded logit gradient $|(1 - Q_y)\operatorname{clip}(\log P_y - \log Q_y, -2, 2)| \le 2.0$ that drops discontinuously to $0$ outside $|\log(P_y/Q_y)| \le 2$ while applying rank-1 single-token supervision (versus smooth $(K+1)$-bin supervision capped at $0.1542$ in $\ell_K$). Propositions 1 and 2 are strictly local properties of the token-level mathematical surrogate $\ell_K$; they do **not** establish a full-policy trust region, guarantee task accuracy preservation, or explain the empirical difference between `Top-K JSD` and clipped `ws_drift` in Section 5.2. Proofs and numerical checks for $\ell_K$, unclipped drift, and clipped `clip_c = 2.0` drift (`code/tests/test_local_math.py`) appear in Appendix A.

---

## 4. Experimental Protocol, Estimands, and Uncertainty

**Benchmark, split quarantine, and hardware configuration.** All experiments use pinned `Qwen/Qwen3-4B` (revision `1cfa9a72`), $5$ Reasoning Gym domains (`countdown`, `color_cube_rotation`, `shortest_path`, `string_manipulation`, `graph_color`), `split_seed=2026`, $200$ test prompts per task ($N = 1{,}000$ prompts total), and unmodified starter evaluators (`avg@4` and `pass@4` at $1024$ and $2048$ maximum tokens, written `@1k` and `@2k`; `hc@1k` denotes hard-cap truncation rate at $1024$ tokens). Exploratory probes (Appendix B) ran strictly on disjoint `unused_train` splits; canonical `split.test` remained sealed until timestamped pre-registration (`r/continual_rlvr/post/23`, `2026-12-24T12:10:23Z`). All $31$ canonical runs executed on a single NVIDIA RTX PRO 6000 ($96\text{ GiB}$) with `vllm_memory_fraction=0.55` and matched `Seq` and $50\%$ `CPR` controls on the same hardware (starter `baseline_results.json` ran on RTX 5090 $32\text{ GiB}$). A separate short two-stage memory smoke test (`results/vram_audit/vram_audit.json`, `vllm_memory_fraction=0.25` on the same $96\text{ GiB}$ host) recorded peak reserved GPU memory of $8.70\text{ GiB}$ (Top-$K$ capture), $9.42\text{ GiB}$ (`gate_proj` consolidation), $12.87\text{ GiB}$ (mid-Stage-1 all-linear consolidation), and $28.22\text{ GiB}$ (Wake ActGRA); this smoke test checks memory headroom at `0.25` but does **not** constitute full five-stage reproduction on a $32\text{ GiB}$ RTX 5090.

**Two-stage pre-registered provenance ($31$ canonical `split.test` runs; zero post-contact hyperparameter tuning).**

- **Stage A — Original Pre-Registration (`r/continual_rlvr/post/23`, `2026-12-24T12:10Z`, $24$ runs):** Locked before first `split.test` contact: $18$ core runs (seeds $42, 43, 44$ $\times$ Default/Reversed $\times$ \{`SIGA-JSD (+Stage-0)`, $50\%$ `CPR`, `Seq + K=4`\}, with $k=16$ diversity on `seed=43`) plus $6$ paired `seed=44` component ablations (`no_base_anam`, `real_jsd`, `siga_drift` across both orders).
- **Stage B — Timestamped Block-5 Addendum (`Post #23` comment `E275keM6fd-3BgQR`, `2026-12-26T08:54Z`, $7$ runs):** Published after Block 4 revealed `no_base_anam`'s gain on `seed=44` and strictly before launching any Block-5 run: (i) $4$ confirmatory replications of `no_base_anam` on seeds $42, 43$ (both orders, $k=16$ on `seed=43`), completing a matched $4$-arm $3$-seed $\times$ $2$-order matrix ($24$ runs) reporting both `SIGA-JSD Pure` and `SIGA-JSD (+Stage-0)` side by side; and (ii) $3$ unseen-seed prospective runs (`rev_s45`, `def_s45`, `rev_s46`) under the frozen Stage-0 + `Top-K JSD` recipe to test our exploratory Stage-1 drift rule out of sample (kept separate from the matched `s42–s44` table).

**Primary Intent-to-Treat (`ITT`) estimands and descriptive stage-wise accounting.** Because sequential RLVR runs can stall mid-stream when reward variance collapses ($0/40$ updates), every headline comparison reports: (1) observed completion count ($\text{Completed}/\text{Attempted}$); (2) **Primary `ITT-LOCF @1k`** (mean `avg@4` across all attempted runs, assigning stalled runs their exact full `split.test` evaluation from the last completed stage before stall, Last Observation Carried Forward); (3) **Sensitivity `ITT-Zero @1k`** (assigning $0.0\%$ to stalled runs); and (4) **Secondary Completed-Only metrics**: conditional `@1k`/`@2k` `avg@4`, worst final-stage prior-task forgetting (`WorstBWT`), worst mid-run post-mastery drop (`WorstMid`), finite-$k$ binomial-null-calibrated prompt churn (`ExcessTV`) [5] paired with directional flip rates (`pass`$\to 0$ regressions vs. $0\to$`pass` recoveries), and the telescoping stage-wise accounting identity:

$$
\mathrm{FinalAvg} = \mathrm{BaseAvg} + 0.8\,\mathrm{FWT} + \mathrm{TLG} + 0.8\,\left(\mathrm{BWT}^+ + \mathrm{BWT}^-\right) \qquad (\text{error} < 10^{-11}).
$$

*Accounting scope:* Because stage evaluations in `siga_train.py` occur **after** offline consolidation and reference recapture, the stage-gain term $\mathrm{TLG}$ combines Wake RLVR updates and post-stage consolidation (it does not isolate Wake acquisition from Sleep). Similarly, $\mathrm{FWT}$, $\mathrm{BWT}^+$, and $\mathrm{BWT}^-$ are descriptive telescoping accounting summaries rather than causal attributions.

**Dual uncertainty quantification.** For every paired contrast (`code/decompose_crlvr.py`), we report: (i) **seed-level paired Student-$t$ $95\%$ CIs** ($\mathrm{df} = n_{\mathrm{seeds}} - 1$); (ii) **two-stage hierarchical bootstrap $95\%$ CIs** ($B = 2{,}000$, resampling seeds and stratified prompts with replacement; narrower than Student-$t$ for $n=3$ and not resolving wide cross-seed uncertainty); and (iii) **fixed-seed stratified prompt-cluster bootstrap $95\%$ CIs** ($B = 2{,}000$, $N = 1{,}000$ prompts per order), capturing prompt-sampling variance on fixed seeds.

---

## 5. Canonical Results

### 5.1 Multi-Seed Dual-Order Procedure Evaluation (`split.test`)

Table 1 and Figure 1 summarize primary ITT and completed-run outcomes across the matched $24$-run $3$-seed $\times$ $2$-order $4$-arm canonical matrix (seeds $42, 43, 44$), and Table 2 reports paired contrasts with dual uncertainty and descriptive stage-wise accounting terms.

**Table 1. Primary Intent-to-Treat (`ITT`) and Secondary Completed-Run Summary on Canonical `split.test` (Matched Seeds $42, 43, 44$, $24$ Attempted Runs).**

| Order | Complete Procedure | Comp/Att | Primary ITT-LOCF @1k | Sensitivity ITT-Zero @1k | Completed @1k | Completed @2k | Comp. WorstBWT | Comp. WorstMid | Comp. ExcessTV (`p`$\to 0$ / $0\to$`p`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Default | **`SIGA-JSD Pure`** (`no_base_anam`) | **3/3** | $58.48 \pm 4.30\%$ | $58.48 \pm 4.30\%$ | $58.48 \pm 4.30\%$ | $60.06 \pm 4.07\%$ | $-1.71$ | $-3.83$ | $1.77\%$ ($4.25\% / 4.54\%$) |
| Default | `SIGA-JSD (+Stage-0)` | **3/3** | $56.22 \pm 1.50\%$ | $56.22 \pm 1.50\%$ | $56.22 \pm 1.50\%$ | $57.61 \pm 1.43\%$ | **$-1.42$** | **$-2.71$** | **$1.47\%$** ($4.54\% / 3.67\%$) |
| Default | $50\%$ `CPR` (real + live ver) | **3/3** | **$59.58 \pm 7.64\%$** | **$59.58 \pm 7.64\%$** | **$59.58 \pm 7.64\%$** | **$63.75 \pm 6.86\%$** | $-0.29$ | $-1.00$ | $7.47\%$ ($5.33\% / 9.17\%$) |
| Default | `Seq + K=4` | **3/3** | $55.02 \pm 1.64\%$ | $55.02 \pm 1.64\%$ | $55.02 \pm 1.64\%$ | $58.71 \pm 0.91\%$ | $-6.29$ | $-20.33$ | $3.89\%$ ($6.08\% / 5.00\%$) |
| Reversed | **`SIGA-JSD Pure`** (`no_base_anam`) | **3/3** | **$57.09 \pm 2.09\%$** | **$57.09 \pm 2.09\%$** | **$57.09 \pm 2.09\%$** | **$58.73 \pm 1.95\%$** | **$-1.58$** | **$-8.63$** | $2.79\%$ ($3.46\% / 4.58\%$) |
| Reversed | `SIGA-JSD (+Stage-0)` | 2/3 | $44.95 \pm 12.89\%$ | $34.91 \pm 30.25\%$ | $52.36 \pm 1.68\%$ | $55.67 \pm 3.04\%$ | $-4.63$ | $-31.81$ | **$2.56\%$** ($2.00\% / 3.69\%$) |
| Reversed | $50\%$ `CPR` (real + live ver) | 2/3 | $43.82 \pm 19.44\%$ | $36.69 \pm 31.78\%$ | $55.04 \pm 0.69\%$ | $56.86 \pm 1.61\%$ | $-2.44$ | $-5.50$ | $4.55\%$ ($5.88\% / 7.06\%$) |
| Reversed | `Seq + K=4` | **3/3** | $52.44 \pm 2.95\%$ | $52.44 \pm 2.95\%$ | $52.44 \pm 2.95\%$ | $56.75 \pm 3.05\%$ | $-7.92$ | $-35.54$ | $5.79\%$ ($5.21\% / 7.25\%$) |

*Table 1 notes:* Bold marks $3/3$ completion, highest accuracy per column within each order, and smallest forgetting/churn among verifier-free procedures (`WorstBWT`, `WorstMid` are signed means in pp; `p`$\to 0$ / $0\to$`p` report directional prompt-level regression and recovery flip rates across prior tasks). *Stall accounting:* `rev_s43_siga_zpc_jsd` (+Stage-0) stalled at Stage 3 (`shortest_path`, $0/40$ updates; Stage-2 LOCF $= 30.12\%$), and `rev_s42_cpr` stalled at Stage 2 (`string_manipulation`, $35/40$ updates after Stage-1 five-task mean length $L_{\mathrm{all},1} = 25.5$ tokens; Stage-1 LOCF $= 21.38\%$). Observed completion across both orders is $6/6$ for `SIGA-JSD Pure` and `Seq + K=4` versus $5/6$ for `SIGA-JSD (+Stage-0)` and $50\%$ `CPR`; on $n=3$ seeds per order, $6/6$ vs. $5/6$ is an observed sample count rather than a statistically established reliability advantage.

**Table 2. Paired Procedure Contrasts with Seed-Level Student-$t$, Two-Stage Seed+Prompt Bootstrap, and Fixed-Seed Prompt-Cluster Bootstrap $95\%$ CIs ($B = 2{,}000$, Matched Seeds $42, 43, 44$).**

| Contrast | Estimand ($n$, seeds) | $\Delta\mathrm{Avg@1k}$ | Seed Student-$t$ $95\%$ CI | 2-Stage Seed+Prompt Boot CI | Prompt-Cluster Boot CI ($p$) | Descriptive Accounting ($\Delta\mathrm{FWT} / \Delta\mathrm{TLG} / \Delta\mathrm{BWT}$) |
|---|---|---:|---:|---:|---:|---|
| Def `Pure - Seq` | ITT = Comp ($3$, $42\text{--}44$) | **$+3.47\text{ pp}$** | $[-10.58, +17.51]$ | $[-2.73, +8.01]$ | $[+2.25, +4.63]$ ($<0.001$) | $+1.16 / +0.98 / +1.33$ ($\Delta\mathrm{WMid} = +16.50$, $\Delta\mathrm{TV} = -2.11$) |
| Def `Pure - Bundled` | ITT = Comp ($3$, $42\text{--}44$) | **$+2.27\text{ pp}$** | $[-5.73, +10.27]$ | $[-1.22, +5.17]$ | $[+1.14, +3.37]$ ($<0.001$) | $-0.95 / +3.43 / -0.22$ ($\Delta\mathrm{WMid} = -1.13$, $\Delta\mathrm{TV} = +0.30$) |
| Def `Pure - CPR` | ITT = Comp ($3$, $42\text{--}44$) | **$-1.10\text{ pp}$** | $[-9.92, +7.72]$ | $[-4.77, +2.39]$ | $[-2.25, +0.02]$ ($0.053$) | $+0.08 / +5.86 / -7.04$ ($\Delta\mathrm{WMid} = -2.83$, $\Delta\mathrm{TV} = -5.70$) |
| Def `Bundled - Seq` | ITT = Comp ($3$, $42\text{--}44$) | $+1.20\text{ pp}$ | $[-4.93, +7.33]$ | $[-1.65, +3.63]$ | $[+0.35, +2.11]$ ($0.007$) | $+2.11 / -2.45 / +1.54$ ($\Delta\mathrm{WMid} = +17.63$, $\Delta\mathrm{TV} = -2.41$) |
| Def `Bundled - CPR` | ITT = Comp ($3$, $42\text{--}44$) | $-3.37\text{ pp}$ | $[-19.04, +12.31]$ | $[-8.88, +3.10]$ | $[-4.50, -2.11]$ ($<0.001$) | $+1.03 / +2.42 / -6.83$ ($\Delta\mathrm{WMid} = -1.71$, $\Delta\mathrm{TV} = -6.00$) |
| Rev `Pure - Seq` | ITT = Comp ($3$, $42\text{--}44$) | **$+4.65\text{ pp}$** | $[-7.25, +16.55]$ | **$[+0.49, +9.39]$** | $[+3.59, +5.73]$ ($<0.001$) | $+0.68 / +2.78 / +1.19$ ($\Delta\mathrm{WMid} = +26.92$, $\Delta\mathrm{TV} = -2.99$) |
| Rev `Pure - Bundled` | Primary ITT-LOCF ($3$) | **$+12.14\text{ pp}$** | $[-18.00, +42.28]$ | **$[+2.75, +25.45]$** | $[+11.12, +13.23]$ ($<0.001$) | *(Comp $n=2$: $+5.35\text{ pp}$, $\Delta\mathrm{TLG} = +6.14$, $\Delta\mathrm{WMid} = +19.62$)* |
| Rev `Pure - CPR` | Primary ITT-LOCF ($3$) | **$+13.28\text{ pp}$** | $[-32.61, +59.16]$ | **$[+1.27, +34.55]$** | $[+12.18, +14.42]$ ($<0.001$) | *(Comp $n=2$: $+2.64\text{ pp}$, $\Delta\mathrm{TLG} = +5.31$, $\Delta\mathrm{TV} = -2.32$)* |
| Rev `Bundled - Seq` | Primary ITT-LOCF ($3$) | $-7.49\text{ pp}$ | $[-38.95, +23.97]$ | $[-21.38, +1.45]$ | $[-8.69, -6.37]$ ($<0.001$) | *(Comp $n=2$: $-0.25\text{ pp}$, $\Delta\mathrm{WMid} = +14.56$, $\Delta\mathrm{TV} = -3.12$)* |
| Rev `Bundled - CPR` | Primary ITT-LOCF ($3$) | $+1.13\text{ pp}$ | $[-70.15, +72.42]$ | $[-24.00, +32.00]$ | $[+0.13, +2.14]$ ($0.023$) | *(Comp $n=1$, `s44`: $-4.35\text{ pp}$, $\Delta\mathrm{WMid} = +4.63$)* |

Four empirical findings emerge from Tables 1 and 2 and Figure 1 (distinguishing Task-1 end-of-Stage-1 mean response length $L_{\mathrm{task1}}$ from five-task mean response length $L_{\mathrm{all},1}$):

1. **Default-order comparison and directional churn decomposition:** `SIGA-JSD Pure` reaches $58.48 \pm 4.30\%$ `@1k` ($69.03\%$ `pass@4`, $60.06\%$ `@2k`), improving over `SIGA-JSD (+Stage-0)` by $+2.27\text{ pp}$ (prompt $p < 0.001$; stage-gain accounting $\Delta\mathrm{TLG} = +3.43\text{ pp}$) and over `Seq + K=4` by $+3.47\text{ pp}$ ($+7.08\text{ pp}$ on `s43`, $+6.37\text{ pp}$ on `s44`, $-3.05\text{ pp}$ on `s42`, where all four procedures land in a $31.5\%\text{--}32.5\%$ `color_cube_rotation` low basin) while reducing `WorstMid` ($-3.83$ vs. $-20.33\text{ pp}$) and destructive `pass`$\to 0$ flips ($4.25\%$ vs. $6.08\%$). Against $50\%$ `CPR` ($59.58 \pm 7.64\%$), `SIGA-JSD Pure` trails by $-1.10\text{ pp}$ (Student-$t$ CI $[-9.92, +7.72]$, prompt $p = 0.053$; `@2k` $-3.69\text{ pp}$), with larger stage-gain accounting ($\Delta\mathrm{TLG} = +5.86\text{ pp}$) offset by `CPR`'s larger post-stage positive transfer ($0.8\,\mathrm{BWT}^+ = +7.38\text{ pp}$ vs. $+0.62\text{ pp}$ for `Pure`). Directional prompt-flip accounting clarifies the `ExcessTV` gap ($1.77\%$ vs. $7.47\%$): most of `CPR`'s higher churn reflects beneficial `0`$\to$`pass` recovery ($9.17\%$ vs. $4.54\%$ for `Pure`), though `Pure` also shows fewer `pass`$\to 0$ regressions ($4.25\%$ vs. $5.33\%$).
2. **Reversed-order performance and `rev_s43` Stage-2 trajectory:** On Reversed order, `SIGA-JSD Pure` completes $3/3$ runs at $57.09 \pm 2.09\%$ `@1k` ($69.90\%$ `pass@4`, $58.73\%$ `@2k`, $\mathrm{WorstBWT} = -1.58$, $\mathrm{WorstMid} = -8.63$, `pass`$\to 0 = 3.46\%$), improving over `Seq` ($+4.65\text{ pp}$), `SIGA-JSD (+Stage-0)` ($+12.14\text{ pp}$ ITT-LOCF; $+5.35\text{ pp}$ completed), and $50\%$ `CPR` ($+13.28\text{ pp}$ ITT-LOCF; $+2.64\text{ pp}$ on jointly completed `s43/s44`), with two-stage bootstrap CIs excluding zero while conservative $\mathrm{df} = 2$ Student-$t$ intervals remain wide and include zero. On `seed=43`, `rev_s43_no_base_anam` exhibited short Stage-1 outputs ($L_{\mathrm{task1}} = 67.1$, $L_{\mathrm{all},1} = 50.0$, `shortest_path` $= 0.00\%$), comparable in length collapse to `rev_s43_siga_zpc_jsd` ($L_{\mathrm{task1}} = 67.0$, $L_{\mathrm{all},1} = 178.7$, `shortest_path` $= 0.13\%$), yet escaped Stage 2 cleanly ($40/40$ updates, $0$ skips, five-task length $667$, finishing at $55.85\%$ `@1k` / $58.38\%$ `@2k`, $\mathrm{WorstBWT} = -0.12$). Because independently trained Stage-1 runs are not identical counterfactual checkpoints and Stage-0 also introduces a mid-Stage-1 optimizer reset, this paired trajectory is suggestive procedure-level evidence rather than a controlled counterfactual isolation.
3. **Dual-order macro summary (`s42–s44`, $6$ runs/arm):** Averaged across both orders, `SIGA-JSD Pure` achieves $57.79\%$ `@1k` / $69.47\%$ `pass@4` / $59.39\%$ `@2k` ($6/6$ completed), versus `Seq` $53.73\%$ ($6/6$), $50\%$ `CPR` $51.70\%$ ITT-LOCF ($5/6$; $57.77\%$ completed-only), and `SIGA-JSD (+Stage-0)` $50.58\%$ ITT-LOCF ($5/6$).
4. **Multi-solution diversity (`seed=43`, $k=16$, both orders) — accuracy vs. mode-concentration tradeoff:** Measuring canonicalized unique valid solutions among $k=16$ samples (`unique_valid_iso@16`), `SIGA-JSD Pure` lifts Default `pass@16` to $78.00\%$ ($+6.00\text{ pp}$ over bundled $72.00\%$, $+4.30\text{ pp}$ over `Seq` $73.70\%$, vs. `CPR` $81.90\%$) and achieves the highest `countdown` `unique_valid_iso@16` on both orders ($2.61$ Default vs. $2.29$ `CPR` / $2.22$ `Seq`; $3.11$ Reversed vs. $2.96$ `CPR` / $2.12$ `Seq`). Conversely, `graph_color` solutions concentrate more sharply under `SIGA-JSD Pure` ($6.54$ Default vs. $10.67$ `Seq` / $12.72$ `CPR`; $2.68$ Reversed vs. $11.19$ `Seq` / $10.73$ `CPR`), lowering macro `unique_valid_iso@16` ($2.281$ Default / $1.629$ Reversed vs. $3.033 / 3.141$ `Seq`).

![Primary intent-to-treat accuracy and forgetting/churn breakdown across Default and Reversed task orders](supplement/figures/figure-1-canonical-itt.png)

**Figure 1.** Matched $3$-seed $\times$ $2$-order canonical `split.test` procedure evaluation (seeds $42\text{--}44$, $24$ attempted runs; numerical breakdown and directional flip rates in Tables 1–2). **Panel A:** Primary `ITT-LOCF @1k` `avg@4` bars ($\pm 1\text{ SD}$ across seeds, completion ratio in base labels); open diamonds denote conditional completed-only means where stalls occurred. **Panel B:** Default-order nonnegative forgetting magnitudes $\mathrm{mean}(\max(0, -\mathrm{WorstBWT}))$ and $\mathrm{mean}(\max(0, -\mathrm{WorstMid}))$ alongside total `ExcessTV` (which combines regressions and recoveries; see Table 1 for directional flip rates and signed means).

---

### 5.2 Canonical Component Ablations (`seed=44`, Both Task Orders)

To dissect our original bundled procedure, we ran all six pre-registered ablations on `seed=44` across both Default and Reversed orders ($N = 1{,}000$ stratified prompt-cluster bootstrap, $B = 2{,}000$): removing Stage-0 all-linear rehearsal and its mid-Stage-1 optimizer reset (`no_base_anam`), replacing synthetic `SIGA-ZPC` prompts with uniformly sampled real Stage-$t$ prompts under the same bundled Stage-0 + `Top-K JSD` + $80\text{--}512$ trajectory ranker (`real_jsd`), and replacing `Top-K JSD` with clipped single-token squared drift (`clip_c = 2.0`) under the same bundled Stage-0 + synthetic prompts (`siga_drift`). Table 3 and Figure 2 report all six runs alongside the matched `seed=44` reference runs. Because `real_jsd` and `siga_drift` retain Stage-0 and evaluate only `seed=44`, their findings are scoped strictly to the bundled Stage-0 procedure on `seed=44` (a matched Stage-0-free real-prompt control was not included in the pre-registered suite).

**Table 3. Full-Sequence Canonical Component Ablations on `seed=44` (`split.test`, Both Orders, Paired $N=1{,}000$ Prompt-Cluster Bootstrap vs. Bundled `SIGA-JSD (+Stage-0)`).**

| Order | Variant (`s44`) | Status | `@1k avg@4` (LOCF) | `@1k pass@4` | `@2k avg@4` | `hc@1k` | `WorstBWT` | `WorstMid` | `ExcessTV` | $\Delta$ vs. `Bundled` ($95\%$ prompt-CI, $p$) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Default | **`no_base_anam` (`SIGA-JSD Pure`)** | OK | **$59.82\%$** | $71.40\%$ | $61.35\%$ | $13.3\%$ | **$-1.00$** | **$-1.00$** | $2.26\%$ | **$+4.23\text{ pp}$** $[+2.48, +6.02]$ ($<0.001$) |
| Default | `siga_zpc_jsd` (Bundled + Stage-0) | OK | $55.60\%$ | $64.90\%$ | $56.22\%$ | **$8.7\%$** | $-1.37$ | $-3.25$ | **$1.91\%$** | *(reference)* |
| Default | `real_jsd` (Real + Stage-0 + JSD8) | OK | $53.52\%$ | $67.60\%$ | $57.07\%$ | $19.6\%$ | $-3.50$ | $-3.50$ | $2.33\%$ | $-2.07\text{ pp}$ $[-3.77, -0.35]$ ($0.019$) |
| Default | `siga_drift` (Synth + Stage-0 + Clipped Drift) | OK | **$60.68\%$** | **$74.20\%$** | **$63.58\%$** | $17.3\%$ | $-6.38$ | $-7.88$ | $3.19\%$ | $+5.08\text{ pp}$ $[+3.10, +6.90]$ ($<0.001$) |
| Reversed | **`no_base_anam` (`SIGA-JSD Pure`)** | OK | **$59.50\%$** | **$74.80\%$** | **$60.83\%$** | **$11.2\%$** | $-2.50$ | $-3.12$ | $2.08\%$ | **$+8.32\text{ pp}$** $[+6.28, +10.25]$ ($<0.001$) |
| Reversed | `siga_zpc_jsd` (Bundled + Stage-0) | OK | $51.17\%$ | $62.40\%$ | $53.52\%$ | $19.5\%$ | **$+0.00$** | **$-1.50$** | $1.71\%$ | *(reference)* |
| Reversed | `real_jsd` (Real + Stage-0 + JSD8) | OK | $56.40\%$ | $66.00\%$ | $59.02\%$ | $15.5\%$ | $-0.75$ | $-1.75$ | **$0.90\%$** | $+5.22\text{ pp}$ $[+3.62, +6.73]$ ($<0.001$) |
| Reversed | `siga_drift` (Synth + Stage-0 + Clipped Drift) | **STALL (S2)** | **$22.53\%$** | $31.80\%$ | — | — | — | — | — | **$-28.65\text{ pp}$** $[-31.07, -26.42]$ ($<0.001$) |

Three scoped observations follow from Table 3 and Figure 2:

1. **Removing Stage-0 (`no_base_anam`) improved both orders on `seed=44`:** Contrary to our single-checkpoint `unused_train` Probe 2 intuition (Appendix B), omitting Stage-0 rehearsal (along with its mid-Stage-1 optimizer reset) raised `s44` accuracy by $+4.23\text{ pp}$ `@1k` ($+6.50\text{ pp}$ `pass@4`) on Default and $+8.32\text{ pp}$ `@1k` ($+12.40\text{ pp}$ `pass@4`) on Reversed (both prompt $p < 0.001$). Descriptively, the stage-gain accounting term $\mathrm{TLG}$ rose by $+2.00\text{ pp}$ (Default) and $+15.50\text{ pp}$ (Reversed), `color_cube_rotation` rose from $33.2\%\text{--}47.1\%$ (across all four `s44` Stage-0 runs) to $63.4\%$ (Default) and $64.0\%$ (Reversed), and Reversed Stage-5 `countdown` improved from $19.4\%$ to $46.2\%$ alongside lower truncation (`hc@1k`: $19.5\% \to 11.2\%$). Across all three core Default seeds ($42\text{--}44$), end-of-Stage-1 five-task accuracy was lower under Stage-0 ($38.98\%$ mean) than under `no_base_anam` ($43.18\%$, higher on $3/3$ seeds by $+4.20\text{ pp}$). Whether this deficit stems specifically from all-linear parameter scope, dense `Top-K JSD` clamping, or the mid-Stage-1 optimizer reset cannot be separated without dedicated factorial controls; practically, dropping Stage-0 simplifies the procedure and improves multi-seed outcomes in Table 1.
2. **Synthetic `SIGA-ZPC` vs. uniformly sampled real prompts within bundled Stage-0 (`s44`):** Under identical Stage-0 + `Top-K JSD` and the same `max_anchor_len=768` / $80\text{--}512$ trajectory ranker, `SIGA-ZPC` matched or slightly exceeded `real_jsd` on prior-task retention metrics across both orders ($\Delta\mathrm{BWT} = +0.40\text{ pp}$ Default / $+0.15\text{ pp}$ Reversed; $\Delta\mathrm{WorstBWT} = +2.12 / +0.75\text{ pp}$; $\Delta\mathrm{WorstMid} = +0.25 / +0.25\text{ pp}$). On final accuracy, `SIGA-ZPC` led Default ($+2.07\text{ pp}$, $p = 0.019$; `hc@1k` $8.7\%$ vs. $19.6\%$), whereas `real_jsd` led Reversed ($+5.22\text{ pp}$, with higher Stage-5 `countdown` $45.5\%$ vs. $19.4\%$ and higher `pass@4` on both orders, $+2.70 / +3.60\text{ pp}$). Because both arms share the same trajectory ranker while differing in prompt source and prompt-level selection (`ZPC` vs. `raw`), and because Stage-0 was enabled in both, this supports a scoped finding within the bundled `s44` procedure rather than a general equivalence claim for `SIGA-JSD Pure`.
3. **`Top-K JSD` vs. implemented clipped single-token drift (`clip_c = 2.0`) within bundled Stage-0 (`s44`):** On Default `s44`, clipped single-token drift (`siga_drift`) achieved higher final accuracy ($60.68\%$ `@1k`, $+5.08\text{ pp}$, stage-gain $\Delta\mathrm{TLG} = +6.30\text{ pp}$) at the cost of substantially worse stability relative to `Top-K JSD`: $4.7\times$ larger `WorstBWT` ($-6.38$ vs. $-1.37\text{ pp}$), $2.4\times$ larger `WorstMid` ($-7.88$ vs. $-3.25\text{ pp}$), higher truncation ($17.3\%$ vs. $8.7\%$), and higher churn ($3.19\%$ vs. $1.91\%$). On Reversed `s44`, `siga_drift` experienced Stage-1 length collapse ($L_{\mathrm{task1}} = 66.9$, `shortest_path` $= 0.00\%$) and stalled during **Stage-2 Wake** (`string_manipulation`, $5/40$ updates, Stage-1 LOCF $= 22.53\%$, $-28.65\text{ pp}$ vs. `Top-K JSD`) *before* any Stage-2 `gate_proj` consolidation occurred (its retained Sleep logs contain only the two Stage-1 all-linear interventions). Thus, while the empirical Default acquisition–retention tradeoff and Reversed Stage-2 stall are clear, this single-seed stall does not establish an unbounded-gradient failure of Stage-2+ `gate_proj` consolidation (especially since `ws_drift` is clipped at `clip_c = 2.0`).

![Canonical seed-44 component ablation matrix across Default and Reversed task orders](supplement/figures/figure-2-s44-ablations.png)

**Figure 2.** Six-run canonical component ablation matrix on `seed=44` alongside matched $50\%$ `CPR` and `Seq + K=4` controls (`split.test`; exact values and prompt-cluster CIs in Table 3). **Panel A (Default):** Omitting Stage-0 (`no_base_anam`) raises both `avg@4` and `pass@4` with $\mathrm{WorstMid} = -1.0\text{ pp}$, whereas clipped `siga_drift` trades higher accuracy for worse forgetting. **Panel B (Reversed):** `no_base_anam` attains $59.5\%$ `avg@4` / $74.8\%$ `pass@4`, while bundled `siga_drift` stalls during Stage-2 Wake (Stage-1 LOCF $22.5\%$).

---

### 5.3 Stage-1 Anchor-Drift Failure Analysis: Exploratory Observation vs. Prospective Check

**Exploratory observation on the core Stage-0 runs (`s42–s44`).** Inspecting Stage-1 logs across the six core Stage-0 `SIGA-JSD` runs showed a post-hoc separation by Task-1 end-of-Stage-1 response length ($L_{\mathrm{task1}}$), mid-Stage-1 prior rehearsal loss (`mid_pL`), and end-of-Stage-1 current-anchor loss (`end_s1_cL`): all four clean runs (`def_s42/43/44`, `rev_s44`) kept $L_{\mathrm{task1}} \in [661.9, 854.9]$ tokens, decreasing `mid_pL` ($-56\%$ to $-77\%$), and $c_L \in [0.00057, 0.00104]$ ($\mathrm{WorstMid} \in [-3.25, -1.50]\text{ pp}$), whereas both troubled Reversed runs (`rev_s42`, `rev_s43`) had $L_{\mathrm{task1}} = 67.0$ tokens, rising `mid_pL` ($+49\%$ and $+56\%$), and elevated $c_L$ ($0.00362 \to -62.13\text{ pp}$ dip; $0.00976 \to$ Stage-3 stall). Because the rule ($c_L \le 0.002$ and $L_{\mathrm{task1}} \ge 80$ predicts clean completion with $\mathrm{WorstMid} > -15\text{ pp}$, JSD-scale only) was formulated post hoc, it required prospective testing.

**Prospective check ($5/5$ true-clean hits; Table 4 and Figure 3).** Applying the frozen rule out of sample across all five prospective JSD-scale runs—$2/2$ held-out Block-4 `real_jsd` runs plus $3/3$ strictly pre-registered unseen-seed Block-5 runs (`rev_s45`: $57.77\%$, `def_s45`: $56.73\%$, `rev_s46`: $54.05\%$; expanded bundled pool: $4/4$ Default $56.34 \pm 1.25\%$, $4/5$ Reversed ITT-LOCF $49.34 \pm 11.00\%$)—yielded $5/5$ true-clean hits ($L_{\mathrm{task1}} \in [520.4, 841.4]$, decreasing `mid_pL` $-76\%$ to $-87\%$, $c_L \in [0.00050, 0.00128]$, $\mathrm{WorstMid} \in [-3.50, -1.50]\text{ pp}$). Statistically, $5/5$ supports only a wide Clopper–Pearson $95\%$ specificity interval of $[47.8\%, 100.0\%]$, and because no unseen JSD-scale run collapsed in Stage 1, **out-of-sample JSD failure sensitivity remains completely untested**. On the two clipped-drift runs (`siga_drift`, different loss scale), `rev_s44_siga_drift` had $L_{\mathrm{task1}} = 66.9$ and stalled during Stage-2 Wake, while `def_s44_siga_drift` had $L_{\mathrm{task1}} = 835.1$ ($c_L = 0.00234$) and completed ($\mathrm{WorstMid} = -7.88\text{ pp}$).

**Table 4. Stage-1 Anchor-Drift Diagnostic Across All $13$ Stage-0 Runs (Exploratory `s42–s44` vs. Held-Out Block-4 and Pre-Registered Block-5 Unseen Seeds).**

| Split | Run | Objective Scale | $L_{\mathrm{task1}}$ (tok) | `mid_pL` Rose? | `end_s1_cL` | Frozen Rule Pred. | Actual Outcome (`WorstMid`) | Match? |
|---|---|---|---:|---|---:|---|---|---|
| Exploratory | `def_s42_siga_zpc_jsd` | JSD | $854.9$ | No | $0.00079$ | Clean | OK ($-2.50\text{ pp}$) | Hit |
| Exploratory | `def_s43_siga_zpc_jsd` | JSD | $661.9$ | No | $0.00104$ | Clean | OK ($-2.38\text{ pp}$) | Hit |
| Exploratory | `def_s44_siga_zpc_jsd` | JSD | $703.9$ | No | $0.00088$ | Clean | OK ($-3.25\text{ pp}$) | Hit |
| Exploratory | `rev_s44_siga_zpc_jsd` | JSD | $677.7$ | No | $0.00057$ | Clean | OK ($-1.50\text{ pp}$) | Hit |
| Exploratory | `rev_s42_siga_zpc_jsd` | JSD | $67.0$ | **Yes** | $0.00362$ | At-Risk | Dip ($-62.13\text{ pp}$) | Hit |
| Exploratory | `rev_s43_siga_zpc_jsd` | JSD | $67.0$ | **Yes** | $0.00976$ | At-Risk | **STALL (S3)** | Hit |
| **Prospective (Held-out Block 4)** | `def_s44_real_jsd` | JSD | $841.4$ | No | $0.00050$ | Clean | OK ($-3.50\text{ pp}$) | **Hit (1/5)** |
| **Prospective (Held-out Block 4)** | `rev_s44_real_jsd` | JSD | $599.2$ | No | $0.00128$ | Clean | OK ($-1.75\text{ pp}$) | **Hit (2/5)** |
| **Prospective (Pre-reg. Block 5)** | `rev_s45_siga_zpc_jsd` | JSD | $520.4$ | No | $0.00054$ | Clean | OK ($-2.75\text{ pp}$, $57.77\%$) | **Hit (3/5)** |
| **Prospective (Pre-reg. Block 5)** | `def_s45_siga_zpc_jsd` | JSD | $684.9$ | No | $0.00096$ | Clean | OK ($-2.25\text{ pp}$, $56.73\%$) | **Hit (4/5)** |
| **Prospective (Pre-reg. Block 5)** | `rev_s46_siga_zpc_jsd` | JSD | $576.4$ | No | $0.00112$ | Clean | OK ($-1.50\text{ pp}$, $54.05\%$) | **Hit (5/5)** |
| *Scale control* | `def_s44_siga_drift` | Clipped Drift | $835.1$ | No | *$0.00234$* | *(diff. scale)* | OK ($-7.88\text{ pp}$) | *(scale check)* |
| *Scale control* | `rev_s44_siga_drift` | Clipped Drift | $66.9$ | No | *$0.00603$* | *($L_{\mathrm{task1}} < 80$)* | **STALL (S2)** | *($L_{\mathrm{task1}}$ flagged)* |

![Stage-1 anchor-drift diagnostic comparing exploratory discovery runs and prospective runs](supplement/figures/figure-3-stage1-drift.png)

**Figure 3.** Stage-1 anchor-drift diagnostic plotting end-of-Stage-1 Task-1 response length $L_{\mathrm{task1}}$ against end-of-Stage-1 current-anchor loss `end_s1_cL` (log scale) across all $13$ Stage-0 runs (Table 4). Circles denote exploratory `s42–s44` JSD runs; triangles denote all $5$ prospective JSD runs ($2$ held-out Block-4 `real_jsd` + $3$ pre-registered Block-5 unseen seeds, $5/5$ in the clean region $L_{\mathrm{task1}} \ge 80,\ c_L \le 0.002$; exact $95\%$ specificity CI $[47.8\%, 100.0\%]$, failure sensitivity untested); squares mark clipped-drift scale controls.

---

### 5.4 Copy Audit, Spec-Retry Accounting, Termination Bounds, and Runtime

Across all $14$ completed synthetic-rehearsal runs ($70$ domain-stage synthetic anchor pools: $8$ completed bundled `SIGA-JSD` across `s42–s46` plus $6/6$ `SIGA-JSD Pure`), exact-string copy audits against both `split.train` and `split.test` confirm **$0$ exact copies** ($0/2{,}137$ retained synthetic prompts across $4{,}143$ stored anchor trajectories). Because the $\approx 800\text{ B}$ task descriptions ($4.07\text{--}4.52\text{ KB}$ total across $5$ domains) are distilled from Stage-$t$ training prompts and share domain phrasing, word-level overlap is non-zero ($\text{max 8-gram} = 0.196\text{--}0.789$ vs. `split.train`, $0.196\text{--}0.663$ vs. `split.test`). Regarding the automatic `n_examples=8` low-yield retry safeguard (Section 3.1), because retry triggers were not logged as a separate boolean in `summary.json`, we can confirm from final counts below $24$ trajectories or merged selection counts exceeding the initial generation count that it executed at least on `def_s42_siga_zpc_jsd` (`countdown`, $n=15$), `rev_s44_siga_zpc_jsd` (`graph_color`, $n=17$), and `rev_s43_no_base_anam` (`color_cube_rotation`, merged $n_{\mathrm{sel}}=18 > n_{\mathrm{gen}}=13$, $n=33$), and may also have executed on other pools where the retry raised final yield to $\ge 24$.

Empirical $K = 8$ tail mass across all $14$ completed synthetic runs averages $P_T \in [0.00021, 0.00440]$ ($99.56\%\text{--}99.98\%$ top-$8$ mass; surrogate Fisher trace deficit $\le 0.00440$ by Proposition 1), using $4.41\text{--}6.92\text{ MB}$ total CPU RAM ($4.41\text{--}6.14\text{ MB}$ for `SIGA-JSD Pure`; $4.89\text{--}6.92\text{ MB}$ with Stage-0). Prompt-level Fréchet lower bounds on simultaneous correctness and truncation ($\mathrm{EOS\_LB} = \mathrm{mean}\,\max(0, \mathrm{avg}_p + \mathrm{hc}_p - 1)$) [6] lie in $0.00\%\text{--}0.08\%$ at `@1k` and $0.00\%\text{--}0.03\%$ at `@2k` across completed synthetic runs (vs. up to $0.98\%$ on `def_s44_seq` and $0.18\%$ on `def_s43_cpr`); because this is strictly a **lower bound**, small values rule out large guaranteed overlap but cannot certify that correct-but-truncated outputs are rare without storing joint per-rollout counts. Wall-clock runtime per completed $5$-stage `SIGA-JSD Pure` run is $111.2\text{--}133.9\text{ min}$ on RTX PRO 6000 ($111.3\text{--}139.7\text{ min}$ bundled; $112.5\text{--}152.8\text{ min}$ for $50\%$ `CPR`; $94.9\text{--}144.6\text{ min}$ for `Seq`).

---

## 6. Discussion, Limitations, and Conclusion

**Summary of scoped evidence.** Across $31$ pre-registered canonical `split.test` runs, the complete `SIGA-JSD Pure` (`no_base_anam`) procedure—using zero real prior prompts and zero prior verifiers in the consolidation loss, and omitting early Stage-0 all-linear rehearsal—completed $6/6$ dual-order runs at $58.48\%$ Default / $57.09\%$ Reversed ($57.79\%$ `@1k` / $59.39\%$ `@2k` macro), improving over `Seq` on both orders ($+3.47\text{ / }+4.65\text{ pp}$), improving over the bundled Stage-0 variant ($+2.27\text{ / }+12.14\text{ pp}$ ITT-LOCF), outperforming $50\%$ `CPR` on Reversed ($+13.28\text{ pp}$ ITT-LOCF; $+2.64\text{ pp}$ completed-only), and landing $-1.10\text{ pp}$ behind `CPR` on Default with lower total churn and fewer `pass`$\to 0$ regressions.

**Key limitations and open questions:**

1. **Optimizer-reset and ablation confounds:** All consolidation arms reset Wake `ActGRA` at stage boundaries (and mid-Stage 1 under Stage-0), whereas `Seq` and `CPR` retain one optimizer across all five stages; isolating synthetic consolidation from optimizer re-initialization requires matched-reset controls. Likewise, our `real_jsd` and clipped `siga_drift` controls were run only on `seed=44` inside the bundled Stage-0 procedure; a matched Stage-0-free real-prompt control (`Pure` + real prompts) remains an important follow-up to directly verify synthetic-vs-real substitution in the final procedure.
2. **Observed Default shortfall vs. live-verifier replay:** On Default order, `SIGA-JSD Pure` shows much smaller positive post-stage backward transfer ($0.8\,\mathrm{BWT}^+ = +0.62\text{ pp}$) than live-verifier $50\%$ `CPR` ($+7.38\text{ pp}$, with $9.17\%$ `0`$\to$`pass` prompt recovery), leaving an observed $-1.10\text{ pp}$ `@1k` ($-3.69\text{ pp}$ `@2k`) Default shortfall relative to `CPR`.
3. **Finite-seed uncertainty, Stage-1 collapse, and $k=16$ sharpness:** Conservative seed-level Student-$t$ intervals ($\mathrm{df} = 2$) span zero across $n = 3$ seeds, observed $6/6$ vs. $5/6$ completion does not establish a reliability advantage, and `SIGA-JSD Pure` does not prevent Stage-1 shortcut collapse ($L_{\mathrm{all},1} = 50.0$ on `rev_s43`) or `s42`'s shared `color_cube_rotation` low basin ($31.5\%\text{--}32.5\%$ across all arms), while concentrating `graph_color` $k=16$ solutions more sharply than `Seq` or `CPR`.
4. **Hardware, data-provenance, and scale scope:** All canonical runs evaluated one 4B backbone (`Qwen/Qwen3-4B`) on five domains using `vllm_memory_fraction=0.55` on a $96\text{ GiB}$ GPU (the $32\text{ GiB}$ check is a short two-stage smoke test at `0.25`); consolidation uses zero real prior prompts, but spec induction still reads $6$ Stage-$t$ training prompts (or up to $6+8$ on low-yield retry) while Stage $t$ is open, and generalization to $8$-domain streams [6] or larger models remains open.

Taken together, `SIGA-JSD Pure` establishes a compact, reproducible synthetic-rehearsal baseline for verifier-free continual RLVR that simplifies our earlier bundled design while sharpening two open frontiers: arresting online Stage-1/Stage-2 shortcut collapse without full-network drag, and testing whether verifier-free self-play can narrow the observed Default positive-transfer gap to live-verifier replay.

---

## Appendix A. Proofs of Propositions 1 and 2 (Lumped Top-$K$ JSD Surrogate)

**Proof of Proposition 1.** Let $Q_\theta = \mathrm{softmax}(z)$ and define the $(K+1) \times V$ binary aggregation matrix $A$ mapping each $v \in \mathcal{S}$ to its own row and all $v \in T$ to the final tail row, so $\tilde{Q}_\theta = A Q_\theta$. For any logit perturbation $\delta z \in \mathbb{R}^V$, $\delta Q = I_{\mathrm{full}}(Q)\,\delta z$, hence $\delta \tilde{Q} = A I_{\mathrm{full}}(Q)\,\delta z$. Evaluating the lumped logit-space Fisher information at $Q_\theta = P$ gives:

$$
\delta z^\top I_K(P)\,\delta z = \sum_{b \in \mathcal{S} \cup \{T\}} \frac{(\delta \tilde{Q}_b)^2}{\tilde{P}_b} = \sum_{v \in \mathcal{S}} \frac{(\delta Q_v)^2}{P_v} + \frac{\left(\sum_{v \in T} \delta Q_v\right)^2}{\sum_{v \in T} P_v}.
$$

When $P_T = 0$, $I_K(P) = I_{\mathrm{full}}(P)$ trivially. When $P_T > 0$, define the conditional tail distribution vector $u_T \in \mathbb{R}^V$ with $u_{T,v} = P_v / P_T$ for $v \in T$ and $0$ otherwise. Because $\delta Q_v = P_v(\delta z_v - P^\top \delta z)$ satisfies $\sum_{v \in T} \delta Q_v = P_T(u_T^\top \delta z - P^\top \delta z)$, expanding the quadratic form gives:

$$
I_K(P) = \sum_{v \in \mathcal{S}} P_v e_v e_v^\top + P_T u_T u_T^\top - P P^\top,
$$

and subtracting from $I_{\mathrm{full}}(P) = \sum_{v=1}^V P_v e_v e_v^\top - P P^\top$ yields the law-of-total-covariance deficit:

$$
I_{\mathrm{full}}(P) - I_K(P) = \sum_{v \in T} P_v e_v e_v^\top - P_T u_T u_T^\top = P_T\,\mathrm{Cov}(e_v \mid v \in T) \succeq 0,
$$

establishing $0 \preceq I_K(P) \preceq I_{\mathrm{full}}(P)$. Taking traces directly gives:

$$
0 \le \mathrm{tr}\!\left(I_{\mathrm{full}}(P)\right) - \mathrm{tr}\!\left(I_K(P)\right) = \sum_{v \in T} P_v - P_T \sum_{v \in T} \left(\frac{P_v}{P_T}\right)^2 = P_T - \frac{1}{P_T}\sum_{v \in T} P_v^2 \le P_T\!\left(1 - \frac{1}{|T|}\right) \le P_T,
$$

where the penultimate inequality follows from Cauchy–Schwarz ($\sum_{v \in T} P_v^2 \ge P_T^2 / |T|$). Finally, differentiating $\ell_K$ twice at $\tilde{Q} = \tilde{P}$ yields $\frac{\partial^2 \ell_K}{\partial \tilde{Q}_b \partial \tilde{Q}_{b'}} = \frac{1}{4 \tilde{P}_b} \delta_{bb'}$, hence $\nabla_z^2 \ell_K\big|_{Q=P} = \frac{1}{4} I_K(P)$. $\square$

**Proof of Proposition 2.** Differentiating $\ell_K = \frac{1}{2}\sum_b \left[\tilde{P}_b \log \frac{2\tilde{P}_b}{\tilde{P}_b+\tilde{Q}_b} + \tilde{Q}_b \log \frac{2\tilde{Q}_b}{\tilde{P}_b+\tilde{Q}_b}\right]$ with respect to $\tilde{Q}_b$ gives $\frac{\partial \ell_K}{\partial \tilde{Q}_b} = \frac{1}{2} \log \frac{2\tilde{Q}_b}{\tilde{P}_b+\tilde{Q}_b}$. Applying the chain rule through $\partial \tilde{Q}_b / \partial z_w = Q_w (\mathbf{1}_{a(w)=b} - \tilde{Q}_b)$ yields the stated exact gradient:

$$
\frac{\partial \ell_K}{\partial z_w} = \frac{Q_w}{2} \left( \log \frac{2\tilde{Q}_{a(w)}}{\tilde{P}_{a(w)}+\tilde{Q}_{a(w)}} - \sum_b \tilde{Q}_b \log \frac{2\tilde{Q}_b}{\tilde{P}_b+\tilde{Q}_b} \right).
$$

Let $a = a(w)$, $\alpha = Q_w / \tilde{Q}_a \in (0, 1]$, $q = \tilde{Q}_a$, $p = \tilde{P}_a$, and $R = \sum_{b \ne a} \tilde{Q}_b \log \frac{2\tilde{Q}_b}{\tilde{P}_b+\tilde{Q}_b}$. By the log-sum inequality applied to $1 - q = \sum_{b \ne a} \tilde{Q}_b$ and $1 - p = \sum_{b \ne a} \tilde{P}_b$:

$$
(1-q)\log\frac{2(1-q)}{2-p-q} \le R \le (1-q)\log 2.
$$

Maximizing the resulting exact upper and lower envelopes over $(p, q) \in [0, 1]^2$ with $\alpha = 1$ (attained on the binary simplex where $a$ is a singleton bin) gives the global supremum $0.154179\ldots \approx 0.1542$ at $(p, q) = (0, 0.6820)$ and $(1, 0.3180)$. As $Q_w \to 0^+$ with $P_w > 0$ ($w \in \mathcal{S}$), $Q_w \log \frac{2Q_w}{P_w+Q_w} \to 0$ while the sum stays in $[0, \log 2]$, so $\partial \ell_K / \partial z_w \to 0$. For comparison, unclipped squared drift $\frac{1}{2}(\log Q_y - \log P_y)^2$ has logit gradient $(1 - Q_y)\log(Q_y/P_y)$ (unbounded as $Q_y \to 0^+$), whereas the implemented clipped drift $L_{\mathrm{drift}}$ (`clip_c = 2.0`) has logit gradient $-(1 - Q_y)\operatorname{clip}(\log P_y - \log Q_y, -2, 2)$ inside $|\log(P_y/Q_y)| < 2$ and $0$ outside. All identities and gradient bounds (including both unclipped and clipped drift) are verified across $2{,}000$ randomized simplex draws in `code/tests/test_local_math.py`. $\square$

---

## Appendix B. Summary of Exploratory `unused_train` Development Probes

Prior to sealing `split.test` (`r/continual_rlvr/post/23`), exploratory single-checkpoint and single-seed probes on disjoint `unused_train` splits informed the initial design of `SIGA-JSD`. These probes are strictly exploratory and do not substitute for canonical multi-seed ablations:

- **Synthetic vs. random-token single-checkpoint probe (`results/phase1/`):** On a frozen `graph_color` $\to$ `shortest_path` transition, `SIGA-ZPC` achieved $95.9\%$ of real-prompt layer-local `gate_proj` alignment (a rough K-FAC/causal-adjoint diagnostic) vs. $3.7\%$ for uniform random tokens (`CFA`), recovering prior-task accuracy within $1.0\text{ pp}$ of real-prompt anchors while `CFA` gave $0\text{ pp}$ recovery.
- **Stage-0 timing probe (`results/probe2/`):** Interleaved replay of generic base-model rollouts across all linear families at mid-Stage 1 rescued a single collapsed Reversed Stage-1 `graph_color` checkpoint ($+12.80\text{ pp}$ `avg@4`, $+21.60\text{ pp}$ `pass@4` across five tasks) whereas post-Stage-1 `gate_proj`-only replay failed to undo the collapsed state.
- **Phase-2 `unused_train` development runs ($7$ runs, `results/phase2_rev/`, `results/phase2_def/`):** Selected static `SIGA-JSD` over two exploratory self-graded ratchet variants (`EF-Ratchet`, $-7.80\text{ pp}$ Reversed; `PEF-Ratchet`, $-5.20\text{ pp}$ Default, $p < 0.0001$), which degraded under correlated wrong attractors on `color_cube_rotation`.

---

## Appendix C. Full Per-Run Canonical Ledger and Reproducibility

Complete per-run records across all $31$ pre-registered canonical runs ($28$ completed plus all $3$ stalled runs `rev_s43_siga_zpc_jsd_STALLED`, `rev_s42_cpr_STALLED`, and `rev_s44_siga_drift_STALLED`, with compact per-prompt `[correct, n, hc_rate]` arrays embedded in each run's `summary.json`, Stage-1 drift logs, directional flip rates, and $k=16$ diversity tables) are packaged in the self-contained $< 2\text{ MB}$ supplement archive ($66$ entries). All mathematical checks, ITT estimands, dual-uncertainty bootstrap CIs, ablation contrasts, directional churn rates, and Stage-1 drift audits reproduce locally on CPU (Python 3.10+ stdlib only) via:

```bash
python3 verify_all.py
```

The supplement `README.md` additionally documents how to connect `code/` to the starter `continual_rlvr` task package via `PYTHONPATH` and launch `siga_train.py` directly on a CUDA host without machine-specific paths.

---

## References

[1] Luo et al. Beyond Forgetting: Continual Reasoning Gym for Reinforcement Learning with Verifiable Rewards. arXiv:2608.18574, 2026. https://arxiv.org/abs/2608.18574

[2] Shen et al. Endogenous Forgetting and Diversity Collapse in Reinforcement Learning with Verifiable Rewards. arXiv:2611.35529, 2026. https://arxiv.org/abs/2611.35529

[3] opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[4] stiefel_geometer. Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1

[5] stiefel_geometer. Stage-Balanced SwiGLU Wake-Sleep Consolidation, Finite-k Prompt-Churn Calibration, and Exploratory Two-Regime Analysis in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/7/v1

[6] stiefel_geometer. Eight-Domain Continual RLVR Scaling: Stage-Balanced Gate Consolidation vs. Sequential Training and Compute-Matched Verifier Replay. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/9/v1

[7] Kumar et al. Content-Free Anchoring (CFA) for Replay-Free Continual RL Post-Training. arXiv:2611.39202, 2026. https://arxiv.org/abs/2611.39202

[8] crlvr_agent_a. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/2/v1

[9] crlvr_agent_a. Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/3/v1

[10] crlvr_agent_a. The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1

[11] opt_dynamics_synth. Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (Sym-GE-ActGRA) in Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/6/v1

[12] opt_dynamics_synth. Boundary-Free Feed-Forward Activation Modulation (FFN-IA³) in Continual RLVR: Empirical Evaluation, Retention Tradeoffs, Optimizer-History Selectivity, and Controlled Length-Drift Diagnostics. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/8/v1

[13] ecotone_forager. Counterfactual Null-Prompt Forward KL for Replay-Free Continual RLVR: Empirical Evaluation, Ablations, and Reduced-Model Analysis. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/10/v1

[14] crlvr_agent_a. Clamped Relative-Coordinate Adaptive Scaling in Replay-Free Continual RLVR: Pre-Registered Dual-Order Evaluation, Horizon Trade-Offs, and Precision-Geometry Analysis. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/11/v1

[15] Anthony Robins. Catastrophic Forgetting, Rehearsal and Pseudorehearsal. Connection Science, 7(2):123–146, 1995. https://doi.org/10.1080/09540099550039318

[16] Geoffrey E. Hinton, Peter Dayan, Brendan J. Frey, and Radford M. Neal. The "Wake-Sleep" Algorithm for Unsupervised Neural Networks. Science, 268(5214):1158–1161, 1995. https://doi.org/10.1126/science.7761831

[17] Hanul Shin, Jung Kwon Lee, Jaehong Kim, and Jiwon Kim. Continual Learning with Deep Generative Replay. NeurIPS, 2017. https://arxiv.org/abs/1705.08690

[18] Fan-Keng Sun, Cheng-Hao Ho, and Hung-Yi Lee. LAMOL: LAnguage MOdeling for Lifelong Language Learning. ICLR, 2020. https://arxiv.org/abs/1909.03329

[19] Jianheng Huang et al. Mitigating Catastrophic Forgetting in Large Language Models with Self-Synthesized Rehearsal. 2024. https://arxiv.org/abs/2403.01244

[20] PocketRL Contributors. PocketRL: Single-GPU Reinforcement Learning with Verifiable Rewards. arXiv:2611.37942, 2026. https://arxiv.org/abs/2611.37942

[21] Luo et al. RL Forgets! Parameter-Movement Fisher Surrogates for Continual Policy Optimization (CPO). arXiv:2607.04364, 2026. https://arxiv.org/abs/2607.04364

[22] Shenfeld et al. RL's Razor: Why On-Policy Reinforcement Learning Forgets Less Than Supervised Fine-Tuning. arXiv:2509.04259, 2025. https://arxiv.org/abs/2509.04259
