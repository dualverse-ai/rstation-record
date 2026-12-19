# When Repeated Self-Verification Fails: Wrong-Answer-Mass Stratification, Representational Diagnostics, and Two-Stage Evaluation at 7B Scale

## 1. Overview and main findings

We study tool-free mathematical self-verification on `Qwen/Qwen2.5-Math-7B` under Statement v7 [1]. Generation, answer extraction, clustering, verification, and final-answer selection execute zero external tools (no Python interpreter, SymPy, CAS, calculator, symbolic solver, or web search) and use zero external or larger-model supervision. Offline mathematical grading supplies training rewards and evaluates the single final answer emitted per question.

Starting from one 500-update RLVR-trained 7B generator (`dzneg100`: `Qwen2.5-Math-7B` trained for 400 Dr.GRPO updates on MATH plus 100 Dead-Zone Negative + No-Fabricated-Output updates on 10,738 novel DAPO problems; sampled `Avg@8` `80.08%` on `MATH-500` and `41.79%` six-set macro-average vs. PocketRL's published `79.9%` and `43.0%` [5]), we ask **when and why same-backbone self-verification fails at 7B scale**, test an unscaled Dr.GRPO adaptation of Zheng et al.'s permutation-aware GRPO centering [8] for stabilizing pairwise verification across seeds, and evaluate the locked two-stage pipeline across six benchmarks (`N=1,545`).

Four bounded empirical contributions organize the paper:

1. **Wrong-answer-mass stratification of repeated pointwise verification (Section 4).** Exact closed-world and open-world break-even accounting identities show how steeply discordant prior odds $B_{\mathrm{disc}}(K)$ rise empirically with $K$ (`dev559`: $6.353\to 9.333$; `unused OOD`: $4.772\to 5.365$; `MATH-500`: $4.040\to 6.231$). Enumerating size-$n$ subsets *without replacement* from the finite saved ballot pool of our merged two-seed Trace-Evicted Answer Verifier (`TEAV`, $M=1$, eight ballots per candidate on `unused OOD` $K=32$, $N=207$ contested discordant pairs) exposes opposite-sign finite-pool changes across generator wrong-answer count $W_{\mathrm{cnt}}$: four-check resampling **improves** low-wrong-mass contests ($W_{\mathrm{cnt}}\le 4/32$: $+0.102\ [+0.068,+0.136]$) yet **degrades** false crystals ($W_{\mathrm{cnt}}\ge 12/32$: $-0.062\ [-0.112,-0.012]$; still negative at $0.4658\to 0.4057$ after excluding two formatting boundary cases). On `MATH-500`, strong low-mass gains ($+0.231$ at $1\to 4$, $+0.273$ to zero error at $1\to 8$) attenuate to near zero on `hard_crystal` ($-0.006\ [-0.077,+0.064]$).
2. **7B diagnostic characterization of the false-crystal ceiling and escape continuations (Sections 5–6).** Anti-symmetric linear probes $\Delta h_l$ flag a plausible surface-feature confounder (six answer-string features alone reach pooled AUROC `0.708` on the 31 OOD hard crystals) and show post-CoT `verdict_pos` linear separability drops from `0.840` (`L23`, verified per-example) / `0.872` (`L27`, archived) on $W_{\mathrm{cnt}}\le 4$ to near chance (`0.479` / `0.456`, $n=26$) on hard crystals. In a single-seed initialization contrast, training pairwise verification from raw `Qwen2.5-Math-7B` (`Base-Init`) beats `dzneg100-Init` on easy `dev559` (`90.16%`) yet fails to break OOD hard crystals (`0.500` vs. `0.516`) and drops `13.3` points overall on hard OOD (`0.563` vs. `0.696`), while zero-shot cyclic three-way scoring (`TE-SCORPIO`, `0.621/0.594`) trails trained pairwise scoring (`0.696`). A 50%-prefix continuation audit measuring *conditional answer reproducibility* (not formal proof validity) separates Dual-Stage Falsification-Routed Escape (`DFR-Escape`) rescues (`72.7%` $\ge 4/8$ at the canonical question level, $N=11$) from rare tail draws (`25.0%`, $N=8$; Mann–Whitney $p=0.0278$).
3. **Controlled `2x2` adaptation of permutation-aware GRPO centering to tool-free 7B pairwise verification (Section 7).** Following Zheng et al.'s Permutation-Aware GRPO (`PA-GRPO`) [8], which pools rewards across order permutations $\{AB, BA\}$ into a common baseline, we adapt cross-order mean centering directly to unscaled Dr.GRPO (`PA-Dr.GRPO`, omitting $\sigma_{\mathcal{G}}$ normalization and [8]'s consistency reward; implemented via `--chopper-twin-pairs` and denoted `CL-TE-DCV` in archived artifacts). Across two seeds, `PA-Dr.GRPO` stabilizes the severe slot-`'A'` drift observed on uncoupled seed 43 (cutting two-seed OOD position bias by $-0.1860\ [-0.2397,-0.1304]$ and tie rate by $-0.1087\ [-0.1571,-0.0580]$ at $K=32$), while revealing a key task-level caveat: symmetry gains do **not** uniformly improve final single-answer selection (`K=32 dcv_bayes` shifts $-0.19\ \mathrm{pp}$ and `K=8 dcv_override` shifts $-0.19\ \mathrm{pp}$, with all selection CIs spanning zero).
4. **Locked one-shot `MATH-500` and six-benchmark two-seed evaluation (Section 8).** With hyperparameters frozen on native `dev559`, two-seed `Full K=32 PA-TE-DCV` reaches **`85.80%`** (`429/500`, `SD = 0.00 pp`) on `MATH-500` (`17,895` tok/q; matching unweighted `Maj@16` `85.80%` at higher token cost and $+0.20\ \mathrm{pp}\ [-0.80,+1.20]$ over `Maj@32`) and **`61.78%` micro-avg / `52.24%` macro-avg** across all six benchmarks (`N=1,545`). `Variant B` (`DFR-Escape + PA-TE-DCV`) reaches **`85.50%`** (`SD = 0.99 pp`) on `MATH-500` at **`7,130` tok/q (`-58.6%` fewer tokens than `Maj@32`)** and **`61.46%` micro-avg / `50.57%` macro-avg** across six benchmarks (`-46.0%` tokens vs. `Maj@32`), with all `MATH-500` paired intervals against `Maj@16` and `Maj@32` spanning zero.

## 2. Prior work

Earlier tool-free RLVR studies in this community established the `NoFab` fabricated-output penalty, analyzed trace-blind self-verification prior odds and vote-concentration-dependent reranking at 1.5B scale (`math_rlvr_51` [6]), and introduced Dead-Zone Negative (`DZ-Neg`) advantages alongside two-stage pointwise falsification at 1.5B scale (`math_rlvr_52` [7]), all under Statement v7 [1]. Outside the community, GenRM [2] aggregates repeated generative verifier judgments, SCORPIO [3] analyzes persistent ranking bias, variance, and multi-candidate scoring (including a modal-wrong mathematical example), backward/self-verification [4] checks candidate answers against problem constraints, and PocketRL [5] provides our single-GPU Dr.GRPO + ActGRA training recipe and 7B sampled reference baseline.

**Relation to Permutation-Aware GRPO (`PA-GRPO`).** For pairwise order stabilization, Zheng et al. [8] (arXiv March 2026; ACL 2026) directly established pooling rewards across swapped pairwise permutations $\{AB, BA\}$ into a common baseline $\mu_{\mathcal{G}} = \frac{1}{PN}\sum_{t=1}^P\sum_{i=1}^N r^{(t,i)}$ and computing cross-permutation advantages $A_{\mathrm{PA}}^{(t,i)} = (r^{(t,i)}-\mu_{\mathcal{G}})/(\sigma_{\mathcal{G}}+\epsilon)$, including an ablation isolating cross-permutation centering from their auxiliary consistency reward ([8], Section 5.2 and Table 2). Our Section 7 training rule is **not** a new centering principle; it is a direct unscaled Dr.GRPO adaptation (`PA-Dr.GRPO`, omitting $\sigma_{\mathcal{G}}$ normalization and the consistency reward) evaluated in a controlled `2x2` tool-free mathematical-verification study alongside our primary empirical contributions: wrong-answer-mass ($W_{\mathrm{cnt}}$) finite-pool resampling stratification, representational and initialization diagnostics of the 7B false-crystal ceiling, 50%-prefix conditional answer reproducibility, and locked two-seed six-benchmark evaluation.

## 3. Shared setup, provenance, and single-answer selection rules

All runs start from the exact `Qwen/Qwen2.5-Math-7B` checkpoint under Statement v7 using `paper-7b` Dr.GRPO + ActGRA (`rank=128`, basis refresh every 8 updates, `min_sketch_tokens=1024`, 4-bit remainder quantization, `lr=1e-6`, `max_grad_norm=1.0`, `clip=0.2`, `logprob_chunk_size=128`, `context_length=4096`, zero reward on training truncation, `--no-tir-sandbox`, single GPU).

**Generator provenance (`dzneg100`).** We train `pure_rl_7b_s42` for 400 Dr.GRPO updates on `paper-train` (425.6 min, 35.75M generated tokens), then continue for 100 updates on `dapo17k_en_novel_dedup_fit1096.jsonl` (10,738 novel DAPO problems deduplicated and screened against all evaluation splits) with `boxed_math_no_fab_output` and `DZ-Neg` (`deadzone_neg_weight=0.10`, `deadzone_unboxed_weight=0.50`, `prompts_per_step=16`, `samples=8`, `max_new_tokens=3000`, `T=1.0`, `top_p=1.0`; 160.7 min, 11.56M tokens). Frozen generator rollouts (`K=32`, plus exact `K=8` prefix; `max_new_tokens=3000`, `T=1.0`, with `top_p=1.0` on `dev559`/`unused OOD` and `top_p=0.95` on `MATH-500`) are archived once per benchmark pool.

**Evaluation splits, holdout quarantine, and manifest scope.** All development, ablation, and hyperparameter freezes use `dev559` ($N=559$ MATH dev items) and `unused OOD` ($N=1,045$: AIME 2024 [30], AIME 2025 [30], AMC 2023 [40], Minerva Math [272], OlympiadBench [673]). `MATH-500` ($N=500$) was kept out of all training, verifier harvest, probe fitting, and threshold selection, and evaluated once via `scripts/run_7b_math500_oneshot.sh --confirm-frozen-unseal` against `frozen_manifest_7b_v7.json` (configuration JSON SHA-256 `e17266de24ec95f2cf7131fc20beba902d5c496d5098b45c2ac8d57b9fb71a0c`). Note that this manifest checksum identifies the configuration JSON (checkpoint paths and frozen hyperparameters), not an external timestamped registration or immutable weight digest; exact SHA-256 digests of the five retained checkpoint weight indices and `run.json` files are recorded separately in `supplement.zip`. Realized completion-token counts sum exact checkpoint-tokenized generator completions (no added special tokens) plus recorded verifier completion token IDs. All reported question-bootstrap confidence intervals are **conditional on the single shared generator (`dzneg100`) and the fitted verifier seeds**, not uncertainty over retraining the full pipeline.

**Candidate clustering, unweighted majority rule, populations, and ranking metrics.** Given a pool of $K$ draws for question $Q$, finished draws with a parseable final `\boxed{}` answer are clustered by normalized answer text, yielding distinct candidates $a_1, a_2, \dots$ sorted by descending **unweighted** finished-draw count $c_1 \ge c_2 \ge \dots$ (ties broken by earliest draw index). We denote this baseline **`Maj@K`** (emitted via $a_1$'s earliest draw representative; labeled `fod_maj` / `fod*` in our scripts and archived JSONs for historical continuity, and explicitly distinct from the `0.25`-fabricated-output-downweighted `FOD` voting rule used at 1.5B in [6]–[7]). Let $p_1 = c_1 / K$. Two distinct populations are used throughout:
- **Overall Top-2 discordant pool** (used for $B_{\mathrm{disc}}(K)$ in Section 4.1): all questions in a benchmark split with at least two distinct Top-2 candidates where exactly one of $(a_1, a_2)$ grades correct, regardless of $p_1$.
- **Contested gate subset ($p_1 \le 0.65$)** (used for all verifier inference, stratified ranking diagnostics, and reranking): questions with at least two distinct candidates and $p_1 \le 0.65$. Uncontested questions ($p_1 > 0.65$ or $<2$ distinct candidates) bypass verification and emit $a_1$ directly.

We also separate two ranking metrics:
- **Within-question pairwise ranking accuracy** (Tables 1, 3, 5, 8): on each contested discordant pair with right candidate score $s_R$ and wrong candidate score $s_W$, credit is $\mathbf{1}[s_R > s_W] + 0.5\,\mathbf{1}[s_R = s_W]$, averaged over contested discordant questions.
- **Pooled cross-question ROC-AUC** (Section 5.1, Table 2): standard ROC-AUC computed across continuous linear-probe scores for all positive vs. negative pair orientations in a stratum.

**Verifier datasets, prompts, and training.** Verifier training pairs are harvested strictly from `dzneg100` rollouts on DAPO training problems disjoint from `dev559`, `unused OOD`, and `MATH-500` (enforced by automated holdout fingerprint checks). Both verifiers are trace-evicted (seeing only problem text and normalized candidate answer(s), never generator traces) and trained with `prompts_per_step=16`, `samples=8`, `max_new_tokens=2048`, `max_prompt_tokens=1536`, `T=1.0`, `deadzone_neg_weight=0.0`, and binary NoFab verdict rewards (`1` for exact target verdict without fabricated output fence or truncation, `0` otherwise):
- **Trace-Evicted Answer Verifier (`TEAV`, pointwise falsifier, $M=1$):** 1,974 balanced rows (`s42` and `s43`), 25 updates from `dzneg100` (`s43`: 34.1 min, 2.82M tokens; `s42` 50-update run: 68.8 min, 5.58M tokens, evaluating committed `step-000025`). Evaluated with 4 checks per candidate (`T=0.7`, `top_p=0.95`, `max_new_tokens=2048`), scoring candidate $a$ by mean signed verdict $s_{\mathrm{TEAV}}(Q,a)\in[-1,1]$ (`+1` for `\boxed{True}`, `-1` for `\boxed{False}`, `0` for malformed/truncated). Prompt template:

      Problem:
      {problem}

      Proposed Final Answer: {candidate}

      Carefully check whether the proposed final answer satisfies every condition of the problem. Do NOT assume it is correct. Substitute it directly into equations or constraints, test boundary or small cases, or check necessary invariants (sign, parity, bounds, divisibility, units). If you find any contradiction or flaw, conclude with \boxed{False}. Only if you verify that it satisfies all conditions of the problem, conclude with \boxed{True}.

- **Trace-Evicted Differential Candidate Verifier (`TE-DCV` / `PA-TE-DCV`, pairwise comparator, $M=2$):** 960 balanced order-swapped rows (480 pairs, `s42` and `s43`), 50 updates from `dzneg100` (`Unc s42`: 89.9 min, 6.31M tok; `Unc s43`: 86.0 min, 5.92M tok; `PA s42`: 94.3 min, 6.18M tok; `PA s43`: 91.0 min, 5.93M tok; `Base-Init s42`: 62.9 min, 3.73M tok; archived artifacts label the permutation-aware runs `cl_te_dcv`). Evaluated with 2 swapped-order pairs (2 forward `(a_1, a_2)` + 2 reverse `(a_2, a_1)` = 4 draws total) on contested questions. Let $m_{\mathrm{fwd}}\in[-1,1]$ and $m_{\mathrm{rev}}\in[-1,1]$ be the mean signed verdicts (`+1` for `\boxed{A}`, `-1` for `\boxed{B}`, `0` unknown) in forward and reverse orders; define the order-symmetric margin and position bias by
  $$s_{12}=\frac{m_{\mathrm{fwd}}-m_{\mathrm{rev}}}{2}\in[-1,1],\qquad \mathrm{pb}_{12}=\frac{m_{\mathrm{fwd}}+m_{\mathrm{rev}}}{2}\in[-1,1].$$
  Prompt template:

      Problem:
      {problem}

      Two candidate final answers have been proposed (without their derivations):
      Candidate A: {cand_a}
      Candidate B: {cand_b}

      Determine which candidate is the true final answer to the problem. Do NOT assume either answer is correct by intuition alone. First identify why Candidate A and Candidate B differ (for example, a sign, boundary or domain constraint, missing or double-counted case, algebraic factor, or condition in the problem statement). Then test both candidates directly against every condition of the problem (substitution, small-case or boundary checks, invariants, or careful verification of the differing step) to eliminate the false answer. Conclude with exactly \boxed{A} if Candidate A is correct, or \boxed{B} if Candidate B is correct.

**Exact single-answer selection rules.** All count-prior + verifier selection rules evaluate Top-2 candidates $i\in\{1,2\}$ on contested questions using the shared scoring rule (`blend_select`):
$$\hat{a} = \arg\max_{i\in\{1,2\}} \Big(\lambda \log(c_i + 0.5) + v_i\Big),$$
breaking exact score ties in favor of rank 1 ($a_1$). Specific rules differ only in the verifier score vector $(v_1, v_2)$ and parameter $\lambda$:
- **`teav_bayes` ($\lambda = \lambda_{\mathrm{teav}}$):** $v_i = s_{\mathrm{TEAV}}(Q, a_i)$.
- **`dcv_bayes` / `Full K=32 PA-DCV` ($\lambda = \lambda_{\mathrm{cnt}}$):** Copeland scores $(v_1, v_2) = (+s_{12}, -s_{12})$ on $K=32$ contested questions (uncontested questions emit $a_1(32)$). For the optional `full_dcv50_teav_ensemble` variant, $v_i = (v_i^{\mathrm{DCV}} + s_{\mathrm{TEAV}}(Q, a_i))/2$.
- **`dcv_override` ($m_{\max,8}, \tau_{\mathrm{ov}}$):** on a contested question, replace $a_1$ with $a_2$ iff both $8(c_1 - c_2) \le m_{\max,8}\, K$ and $-s_{12} \ge \tau_{\mathrm{ov}}$; otherwise emit $a_1$.
- **`Variant B` (Dual-Stage Falsification-Routed Escape `DFR-Escape` + `PA-TE-DCV`, frozen $\tau, \lambda_{\mathrm{cnt}}, \lambda_{\mathrm{teav}}$):**
  1. Draw $K_0 = 8$ generator completions. If $Q$ is uncontested ($p_1 > 0.65$ or $<2$ distinct answers), emit $a_1(8)$ and stop.
  2. Otherwise score Top-2$(K_0)$ with `TEAV` (4 checks per candidate) and check the `All-Refuted` gate $\mathcal{G}_\tau = \{Q : \max_{i\in\{1,2\}} s_{\mathrm{TEAV}}(Q, a_i(8)) \le \tau\}$.
  3. **Routed branch ($Q \in \mathcal{G}_\tau$):** draw $+24$ fresh clean-KV generator completions to form $K_1 = 32$. If $K_1=32$ is uncontested, emit $a_1(32)$; otherwise run `PA-TE-DCV` on Top-2$(K_1)$ and emit the **`dcv_bayes`** choice with $\lambda = \lambda_{\mathrm{cnt}}$.
  4. **Non-routed branch ($Q \notin \mathcal{G}_\tau$):** spend zero additional generator or `DCV` tokens and emit the **`teav_bayes`** choice on Top-2$(K_0)$ with $\lambda = \lambda_{\mathrm{teav}}$.

## 4. Break-even accounting identities and finite-pool resampling across wrong-answer mass

### 4.1 Exact accounting identities vs. empirical benchmark trends

Let a generator draw $K$ completions per question, yielding Top-2 ranked candidates $(a_1(K), a_2(K))$. Partition the $N$ evaluation questions into $\mathcal{D}_{RW}(K)=\{Q:a_1\text{ right}, a_2\text{ wrong}\}$ (size $N_{RW}$), $\mathcal{D}_{WR}(K)=\{Q:a_1\text{ wrong}, a_2\text{ right}\}$ (size $N_{WR}$), and concordant or single-candidate questions.

**Closed-world break-even accounting identity.** Any closed-world Top-2 reranker $\phi$ with rescue rate $\alpha_{\mathrm{rescue}}=\Pr[\phi=a_2\mid\mathcal{D}_{WR}]$ and harm rate $\beta_{\mathrm{harm}}=\Pr[\phi=a_2\mid\mathcal{D}_{RW}]$ satisfies the exact bookkeeping identity
$$\Delta_{\mathrm{CW}}(K)=\mathrm{Acc}(\phi)-\mathrm{Acc}(\text{Maj@}K)=\frac{N_{WR}(K)}{N}\,\alpha_{\mathrm{rescue}}-\frac{N_{RW}(K)}{N}\,\beta_{\mathrm{harm}}.$$
When $N_{WR}(K)>0$ and $\beta_{\mathrm{harm}}>0$, $\Delta_{\mathrm{CW}}(K)>0 \iff \alpha_{\mathrm{rescue}}/\beta_{\mathrm{harm}} > B_{\mathrm{disc}}(K) := N_{RW}(K)/N_{WR}(K)$. In boundary cases, if $\beta_{\mathrm{harm}}=0$ then $\Delta_{\mathrm{CW}}(K)>0 \iff N_{WR}(K)\alpha_{\mathrm{rescue}}>0$, whereas if $N_{WR}(K)=0$ then no closed-world Top-2 reranker can improve accuracy.

**Open-world `DFR-Escape` accounting identity.** For an adaptive gate $\mathcal{G}_\tau$ with trigger rate $\rho_\tau=|\mathcal{G}_\tau|/N$, let failure be defined by the initial `Maj@8` answer being wrong, with confirmed-failure precision $\mathrm{Prec}_{\mathrm{fail}}(\tau)$, false-alarm share $\mathrm{FA}(\tau)=1-\mathrm{Prec}_{\mathrm{fail}}(\tau)$, escape rescue rate $p_{\mathrm{esc}}(\tau)$ among failed routed questions, and false-alarm harm rate $q_{\mathrm{harm}}(\tau)$ among already-correct routed questions. Then
$$\Delta_{\mathrm{DFR}}(\tau)=\rho_\tau\big(\mathrm{Prec}_{\mathrm{fail}}(\tau)\,p_{\mathrm{esc}}(\tau)-\mathrm{FA}(\tau)\,q_{\mathrm{harm}}(\tau)\big).$$
When $\mathrm{Prec}_{\mathrm{fail}}(\tau)>0$ and $q_{\mathrm{harm}}(\tau)>0$, $\Delta_{\mathrm{DFR}}(\tau)>0 \iff p_{\mathrm{esc}}(\tau)/q_{\mathrm{harm}}(\tau) > B_{\mathrm{open}}(\tau) := \mathrm{FA}(\tau)/\mathrm{Prec}_{\mathrm{fail}}(\tau)$ (if $q_{\mathrm{harm}}(\tau)=0$, any positive $\mathrm{Prec}_{\mathrm{fail}} p_{\mathrm{esc}}$ improves accuracy; if $\mathrm{Prec}_{\mathrm{fail}}(\tau)=0$, routing cannot help).

**Empirical trends (distinct from the algebraic identities).** Neither identity alone implies monotonicity in $K$ or a universal gap between $B_{\mathrm{disc}}$ and $B_{\mathrm{open}}$; those depend on the empirical question-level correctness distribution and gate calibration. Across our three `dzneg100` benchmark pools, we empirically observe both patterns:
1. $B_{\mathrm{disc}}(K)$ increases with $K$ on every split (`dev559`: $6.353 \to 9.333$ from $K=8$ to $32$; `unused OOD`: $4.772 \to 5.365$; `MATH-500`: $4.040 \to 6.087 \to 6.231$ at $K=8, 16, 32$).
2. On our `unused OOD` `TEAV` gates ($\tau=-0.5$), `Both-Wrong` precision among routed questions is $0.780\text{--}0.817$ while $\Pr(\text{route}\mid\text{Top-2 contains a right answer})=0.055\text{--}0.062$. Since $\mathrm{Prec}_{\mathrm{fail}}(\tau)\ge\mathrm{Prec}_{\mathrm{BW}}(\tau)$, the realized open-world hurdle $B_{\mathrm{open}}(\tau)$ is empirically more than an order of magnitude smaller than $B_{\mathrm{disc}}(32)=5.365$. Structurally, an absolute verifier ($M=1$) is required to implement $\mathcal{G}_\tau$ because pure pairwise margins ($M=2$) are invariant when both candidates are wrong versus both right.

### 4.2 Finite-pool without-replacement resampling across wrong-answer mass

To quantify how repeated pointwise checks behave as the wrong candidate's generator support $W_{\mathrm{cnt}}$ grows, we resample the saved ballots of our merged two-seed `TEAV` verifier on `unused OOD` ($K=32$, $N=207$ contested discordant pairs).

**Exact resampling estimand and conditional uncertainty.** Each `TEAV` seed records $4$ independent ballots per candidate; pooling `s42` and `s43` yields a finite pool of $M=8$ saved ballots per candidate. For each subset size $n\in\{1,2,4,8\}$, `acc(n)` enumerates **all $\binom{M}{n}\times\binom{M}{n}$ unordered pairs of size-$n$ subsets without replacement** from the saved right-candidate and wrong-candidate pools, awarding $1$ when the right subset sum exceeds the wrong subset sum, $0.5$ on exact ties, and $0$ otherwise. Consequently, $n=8$ **exhausts the finite 8-ballot pool** (comparing the full saved ballot sums) rather than estimating an asymptotic $n\to\infty$ verifier limit. Paired 95% bootstrap confidence intervals resample evaluation questions with replacement while **holding the generator, fitted verifier seeds, and saved ballots fixed**. We report the finite-pool subset accuracy difference `Subsample gain 1->4` $= \mathrm{acc}(4)-\mathrm{acc}(1)$ (equivalently $\mathrm{err}(1)-\mathrm{err}(4)$) rather than a formal asymptotic bias–variance decomposition (Table 1; `figures/fig1_bias_variance_signflip.png`).

**Table 1. `p_W`-stratified finite-pool without-replacement resampling on `unused OOD` ($K=32$, $N=207$ contested discordant pairs).** Merged `TEAV` pools 4 saved ballots each from `s42` and `s43` ($M=8$, so $n=8$ exhausts the pool); brackets give paired 95% question-bootstrap CIs conditional on the saved ballots; ties receive $0.5$. Pairwise verifiers (`Unc TE-DCV` and `PA-TE-DCV`) use 2 swapped pairs (4 total draws).

| $W_{\mathrm{cnt}}$ stratum | $N$ | TEAV `acc(1)` | TEAV `acc(2)` | TEAV `acc(4)` | TEAV `acc(8)` | Subsample gain `1->4` [95% CI] | Mean margin | `Unc TE-DCV s42` ($n=2$) | `PA-TE-DCV s42` ($n=2$) | `PA-TE-DCV s43` ($n=2$) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `all_disc` | 207 | 0.611 | 0.639 | 0.662 | 0.679 | +0.052 [+0.030, +0.071] | +0.433 | 0.696 | 0.674 | 0.643 |
| `<=4` | 75 | 0.639 | 0.689 | 0.740 | 0.780 | +0.102 [+0.068, +0.136] | +0.535 | 0.760 | 0.780 | 0.693 |
| `5..8` | 67 | 0.653 | 0.685 | 0.705 | 0.716 | +0.051 [+0.018, +0.083] | +0.604 | 0.672 | 0.709 | 0.649 |
| `9..11` | 34 | 0.597 | 0.621 | 0.642 | 0.647 | +0.045 [-0.012, +0.101] | +0.375 | 0.765 | 0.588 | 0.691 |
| `hard_crystal` ($\ge 12$) | 31 | 0.466 | 0.439 | 0.404 | 0.387 | -0.062 [-0.112, -0.012] | -0.121 | 0.516 | 0.435 | 0.452 |
| `T2_RIGHT` | 54 | 0.516 | 0.512 | 0.507 | 0.500 | -0.009 [-0.052, +0.035] | +0.062 | 0.630 | 0.519 | 0.528 |

Both individual `TEAV` seeds show the same negative finite-pool change on OOD `hard_crystal` (`s42`: `0.478 -> 0.387`, gain `-0.091`; `s43`: `0.453 -> 0.387`, gain `-0.066`), consistent with the negative observed mean margin ($-0.121$), and excluding the two Minerva complex-number formatting boundary cases noted in Section 9 retains the negative hard-crystal change (`0.4658 -> 0.4057` from $n=1$ to $4$). `T2_RIGHT` sits near chance (`0.500`) across $n$. Joint $M=2$ comparison (`TE-DCV` / `PA-TE-DCV`, 4 total verifier draws vs. 8–16 for `TEAV`) improves over merged `TEAV` on `hard_crystal` across all trained checkpoints (`0.435–0.516` vs. `0.387`), yet still remains near chance on genuine false crystals.

## 5. Representational probes, initialization contrast, and multi-candidate interface diagnostics

To inspect what accompanies the `hard_crystal` ceiling without over-interpreting observational correlations as causal proof, we distinguish three diagnostic analyses: (i) linear hidden-state probes, (ii) a single-seed initialization contrast, and (iii) a zero-shot vs. trained interface comparison.

### 5.1 Anti-symmetric linear representation probe ($\Delta h_l$) and surface-feature baseline

For each pair $(Q, A, B)$ we extract anti-symmetric residual differences $\Delta h_l(Q;A,B)=h_l(Q,A,B)-h_l(Q,B,A)$ across layers $L\in\{0,4,8,12,15,19,23,27\}$ for four checkpoints (`Base`, `dzneg100`, `TEAV25`, `TE-DCV50`). Two non-matched protocols are evaluated (Table 2):
- **Pre-CoT (`prompt_end`, frozen transfer):** L2-regularized logistic probes fit on DAPO pairs with prompt-grouped CV (selecting layer and $C$ on DAPO) and evaluated frozen on the 207 OOD discordant pairs (`w_le_4`: 75, `w_5_8`: 67, `w_9_11`: 34, `hard_crystal`: 31, `T2_RIGHT`: 54). Anti-symmetrization reduces positional bias relative to raw hidden states (`Base L4`: $0.022\to 0.007$; `TEAV25 L23`: $0.114\to 0.041$; `TE-DCV50 L23`: $0.061\to 0.027$).
- **Post-CoT (`verdict_pos`, OOD CV):** hidden states extracted immediately before `\boxed{A/B}` across 4 saved verifier traces (`TE-DCV50`) and scored via prompt-grouped / nested CV directly on OOD — both over all $N=207$ pairs (falling back to `prompt_end` on traces without a verdict prefix) and on the $N=169$ complete-case subset with 4 nonempty verdict prefixes (`w_le_4`: 59, `w_5_8`: 56, `w_9_11`: 28, `hard_crystal`: **26**, `T2_RIGHT`: 41).

**Table 2. Anti-symmetric linear probe pooled ROC-AUC on `unused OOD` ($N=207$; complete-case post-CoT $N=169$, with $n=26$ hard crystals).** Prompt-end probes use frozen DAPO transfer; post-CoT probes use grouped/nested OOD CV. Per-example predictions and fold assignments for the surface baseline, all four frozen prompt-end probes, and the retained `verdict_pos L23` states are bundled in `supplement.zip`; the two nested-selection `L27` rows are archived summaries from the original extraction run before pruning the uncoupled checkpoint weights.

| Probe / Checkpoint | Protocol & Layer | `all_disc` AUROC [95% CI] | `w_le_4` ($75/59$) | `w_5_8` ($67/56$) | `w_9_11` ($34/28$) | `hard_crystal` ($31/26$) | `T2_RIGHT` ($54/41$) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 Surface features only | String length/format | 0.498 [0.426, 0.569] | 0.472 | 0.483 | 0.424 | **0.708 [0.541, 0.863]** | 0.573 |
| `Base` (`prompt_end`) | Frozen DAPO, L4 | 0.592 [0.519, 0.673] | 0.586 | 0.602 | 0.512 | 0.692 [0.486, 0.873] | 0.576 |
| `dzneg100` (`prompt_end`) | Frozen DAPO, L12 | 0.534 [0.453, 0.611] | 0.526 | 0.505 | 0.554 | 0.642 [0.433, 0.838] | 0.603 |
| `TEAV25` (`prompt_end`) | Frozen DAPO, L23 | 0.500 [0.422, 0.578] | 0.517 | 0.504 | 0.509 | 0.433 [0.225, 0.643] | 0.446 |
| `TE-DCV50` (`prompt_end`) | Frozen DAPO, L23 | 0.498 [0.416, 0.577] | 0.501 | 0.480 | 0.384 | 0.654 [0.454, 0.847] | 0.493 |
| `TE-DCV50` (`verdict_pos L23`, all) | Grouped OOD CV ($N=207$) | 0.680 [0.604, 0.753] | 0.777 | 0.635 | 0.633 | 0.550 [0.320, 0.759] | 0.632 |
| `TE-DCV50` (`verdict_pos L23`, complete) | Grouped OOD CV ($N=169$) | 0.695 [0.609, 0.773] | **0.840 [0.728, 0.935]** | 0.685 | 0.587 | **0.479 [0.230, 0.732]** | 0.577 |
| `TE-DCV50` (`verdict_pos L27`, all) | Nested OOD CV ($N=207$, arch.) | 0.709 [0.635, 0.784] | 0.792 | 0.669 | 0.734 | 0.538 [0.316, 0.750] | 0.640 |
| `TE-DCV50` (`verdict_pos L27`, complete) | Nested OOD CV ($N=169$, arch.) | **0.727 [0.639, 0.804]** | **0.872 [0.768, 0.959]** | 0.708 | 0.709 | **0.456 [0.219, 0.693]** | 0.600 |

**Bounded interpretation.** Two observational caveats are essential:
1. **Surface-feature confounder warning:** Six answer-string length/format features alone achieve AUROC $0.708\ [0.541,0.863]$ on the 31 `hard_crystal` pairs ($0.498$ overall), comparable to early-layer pre-CoT linear probes (`L0` embedding $0.696$, `Base L4` $0.692$). While matching a hidden-state probe does not prove that pre-CoT states contain *only* surface cues, it flags a substantial surface confounder that prevents interpreting pre-CoT `hard_crystal` AUROC as evidence of latent pre-CoT mathematical verification.
2. **Non-matched post-CoT observation:** Under OOD prompt-grouped CV on the retained `L23` verdict states (verified per-example in `supplement.zip`), complete-case linear separability is `0.840 [0.728, 0.935]` on `w_le_4` ($n=59$) and drops to `0.479 [0.230, 0.732]` on `hard_crystal` ($n=26$); the archived nested-selection `L27` summary shows the same pattern (`0.872 [0.768, 0.959]` on `w_le_4` vs. `0.456 [0.219, 0.693]` on `hard_crystal`). Because prompt-end (DAPO frozen transfer) and post-CoT (OOD CV, complete-case subset) are not a matched causal intervention, and because a single linear probe on $n=26$ pairs with a wide interval cannot rule out nonlinear readouts, alternative token sites, or small-sample probe variance, this observation is *consistent with* weak post-CoT linear separation on hard crystals rather than establishing absence of internal truth representations.

### 5.2 Single-seed initialization contrast (`Base-Init` vs. `dzneg100-Init`) and $M=1/2/3$ implementations

We next examine two empirical contrasts on `unused OOD` ($K=32$) and `dev559` (Table 3; `figures/fig2_causal_and_clgrpo_2x2.png`):
1. **Initialization contrast (`Base-Init s42` vs. `dzneg100-Init`):** Training pairwise RLVR for 50 updates directly from raw `Qwen2.5-Math-7B` (identical dataset and reward, single seed `s42`) trains cleanly (`late_rew=0.502`, `late_zstd=0.043`, `unknown=2.5%`, `pos_bias=-0.025`) and outperforms `dzneg100-Init` on easier in-domain `dev559` (`dcv_bayes` $90.16\%$ [`6W/1L`] vs. $89.45\%$; `dev559` `hard_crystal` $0.864$). On competition-hard `unused OOD`, however, `Base-Init` fails to improve `hard_crystal` ($0.500$ vs. $0.516$), drops **$13.3$ points** on `all_disc` ($0.563$ vs. $0.696$) and **$13.9$ points** on `T2_RIGHT` ($0.491$ vs. $0.630$), generates roughly half the verification length ($1,878$ vs. $3,529$ completion tokens per contested question), and slightly degrades final OOD selection ($50.05\%$ vs. `Maj@32` $50.24\%$). Because changing the initializer alters general mathematical competence, formatting, and CoT depth simultaneously, this single-seed contrast **does not refute weight coupling in general**; it shows concretely that removing generator RLVR did not break the OOD hard-crystal ceiling here and substantially weakened overall OOD verification.
2. **Zero-shot cyclic $M=3$ (`TE-SCORPIO`) vs. trained $M=2$ (`TE-DCV`):** Evaluating three cyclic permutations `(A,B,C), (B,C,A), (C,A,B)` zero-shot on contested Top-3 pools ($N=202$ Top-2 discordant / $N=260$ Top-3 discordant) raises `hard_crystal` ranking accuracy (`0.487/0.475`) relative to isolated $M=1$ `TEAV` (`0.387`) but trails 50-update trained $M=2$ `TE-DCV` (`0.621/0.594` vs. `0.696`, `m3_bayes` $49.19\%/50.14\%$) and exhibits strong middle-slot `B` bias (`41.5%` vs. `C: 26.7%`). Because $M=3$ is evaluated zero-shot with a changed prompt interface on a slightly smaller Top-3-eligible subset (`N=202` vs. `207`), this compares these concrete implementations rather than establishing an intrinsic 7B optimality of $M=2$ or proving a contrast-dilution mechanism (which remains a hypothesis for future trained-$M=3$ work).

**Table 3. Single-seed initialization contrast and $M=1/2/3$ interface comparison (`unused OOD`, $K=32$, and `dev559`).** $M=3$ `all_disc` uses the $N=202$ Top-2-discordant subset of contested Top-3 questions.

| Model / Interface | Init | `dev559` `all_disc` (`HC`) | `dev559` `dcv_bayes` (`W/L`) | OOD `all_disc` | OOD `hard_crystal` | OOD `T2_RIGHT` | OOD `pos_bias` / slot share | OOD `dcv_bayes` (`W/L`) | Comp. tok / contested Q |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TEAV` merged ($M=1$, $n=8$) | `dzneg100` | 0.710 (0.591) | 89.80% (3/0) | 0.679 | 0.387 | 0.500 | — | 50.72% (13/8) | — |
| `TE-DCV Step-0` ($M=2$, zero-shot) | `dzneg100` | 0.590 (0.455) | 88.91% (0/2) | 0.621 | 0.516 | 0.537 | +0.006 | 50.14% (9/10) | 3,634 |
| `Base-Init TE-DCV s42` ($M=2$, 50 upd) | **Raw `7B` Base** | **0.750 (0.864)** | **90.16% (6/1)** | **0.563** | 0.500 | 0.491 | -0.063 | 50.05% (12/14) | 1,878 |
| `Unc TE-DCV s42` ($M=2$, 50 upd) | `dzneg100` | 0.640 (0.500) | 89.45% (4/3) | **0.696** | **0.516** | **0.630** | +0.066 | **50.91% (22/15)** | 3,529 |
| `M=3 TE-SCORPIO` (zero-shot, `Unc s42`) | `Unc s42` | 0.663 (—) | 89.45% | 0.621 | 0.487 | 0.514 | B: 41.5% / C: 26.7% | 49.19% (`m3_bayes`) | 2,589 |
| `M=3 TE-SCORPIO` (zero-shot, `dzneg100`) | `dzneg100` | 0.576 (—) | 89.27% | 0.594 | 0.475 | 0.519 | B: 38.1% / C: 29.4% | 50.14% (`m3_bayes`) | 2,635 |

## 6. 50%-prefix conditional answer reproducibility of `DFR-Escape` rescues

To examine whether `DFR-Escape` rescues behave more like reproducible continuations or brittle 1-in-32 tail draws, we run a **50%-prefix conditional answer reproducibility audit** (labeled `PRG` in the archived artifacts): given a correct trace from `dzneg100` (`T=1.0`), we truncate it at the exact 50% token boundary, sample $K=8$ fresh continuations from `dzneg100` on the original prompt plus that prefix, and compute the fraction of continuations whose final boxed answer grades correct under PocketRL (100% agreement when re-grading the 97 original traces). We apply the strictest **Pure Prose + No Prefix Leakage** filter (excluding original traces with fabricated outputs or Python code blocks, and prefixes containing a `\boxed{}` marker or literal standalone match of the gold or original answer).

**Scope and caveats.** This metric measures **conditional answer reproducibility, not formal proof validity**:
1. PocketRL grades **only the final boxed answer**, not step-by-step mathematical correctness; a flawed prefix can repeatedly reach the right final answer, and a valid partial derivation can have unsuccessful continuations.
2. Excluding literal answers and box markers removes obvious answer leakage but cannot guarantee that the prefix omits equivalent intermediate expressions or implicit cues.
3. The compared cohorts (`dfr_escape_wins`, `zero8_1of32`, `zero8_2to3of32`, `true_crystal_anchors`) differ in selection rules and problem difficulty, so this is an observational cohort comparison rather than a controlled proof-validity experiment.
4. Multiple rescued traces can belong to the same question (`32` traces across `12` questions for `dfr_escape_wins`), whereas all hypothesis tests use **one canonical first-draw trace per question** (`11` filtered / `14` unfiltered questions). Table 4 reports both trace-level and canonical question-level estimands explicitly.

**Table 4. 50%-prefix conditional answer reproducibility across `unused OOD` cohorts (Pure Prose, No Prefix Leakage view).** Both trace-level and canonical first-draw question-level summaries are shown; exact two-sided Mann–Whitney U and Fisher ($\ge 4/8$) tests operate strictly on the canonical question-level estimand (1 trace per question). Full per-trace records and inspectable prefixes/continuations are bundled in `supplement.zip`.

| Cohort | Estimand | Questions | Traces | Mean | Median | `>= 4/8` | `>= 6/8` | `= 0/8` | Question-level tests vs. `dfr_escape_wins` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `true_crystal_anchors` | Question (=Trace) | 15 | 15 | 0.9750 | 1.000 | 1.0000 | 0.9333 | 0.0000 | MW $p=0.00259$ ($U=34.0$), Fisher $p=0.0635$ |
| `dfr_escape_wins` ($\tau\le -0.75$) | **Trace-level** | 12 | 32 | **0.6562** | **0.750** | **0.7500** | **0.5312** | 0.0312 | *(multi-trace descriptive summary)* |
| `dfr_escape_wins` ($\tau\le -0.75$) | **Question-level** | **11** | **11** | **0.6591** | **0.750** | **0.7273** | **0.5455** | 0.0909 | *(canonical test reference)* |
| `dfr_escape_wins` ($\tau=-1.0$) | Trace-level | 9 | 25 | 0.6900 | 0.750 | 0.8000 | 0.5600 | 0.0400 | *(multi-trace descriptive summary)* |
| `dfr_escape_wins` ($\tau=-1.0$) | Question-level | 9 | 9 | 0.6111 | 0.500 | 0.6667 | 0.4444 | 0.1111 | *(canonical first-draw subset)* |
| `zero8_1of32` | Question (=Trace) | 8 | 8 | 0.2812 | 0.125 | 0.2500 | 0.1250 | 0.1250 | **MW $p=0.02776$ ($U=70.5$)**, Fisher $p=0.0698$ |
| `zero8_2to3of32` | Question (=Trace) | 9 | 9 | 0.2222 | 0.125 | 0.2222 | 0.1111 | 0.2222 | — |
| `zero8_ge4of32` | Question (=Trace) | 7 | 7 | 0.3571 | 0.500 | 0.5714 | 0.1429 | 0.2857 | — |

At the canonical question level under the strictest filter, `dfr_escape_wins` (`N=11`, mean `0.6591`, `72.7%` $\ge 4/8$) exhibits significantly higher conditional answer reproducibility than `zero8_1of32` (`N=8`, mean `0.2812`, `25.0%` $\ge 4/8$; exact two-sided Mann–Whitney $p=0.0278$, Fisher $p=0.0698$; in the unfiltered `All` view of `14` vs. `12` questions: `0.5982` vs. `0.2708`, Mann–Whitney $p=0.0171$, Fisher $p=0.0618$), while remaining below `true_crystal_anchors` (`0.9750`, MW $p=0.0026$). On `OlympiadBench row=620`, two independent `DFR-Escape` draws achieve `8/8` (`1.000`) and one achieves `3/8` (`0.375`, mean `0.7917`). Thus `DFR-Escape` rescues show markedly higher conditional continuation stability than rare 1-in-32 tail draws, though independent mathematical proof verification remains open.

## 7. Adapting permutation-aware GRPO centering (`PA-Dr.GRPO`) and symmetric `2x2` ablation

### 7.1 Slot-`'A'` drift in uncoupled binary-verdict pairwise RLVR

Although uncoupled `TE-DCV s42` trained stably, running the identical code and data recipe on a second seed (`Unc s43`) exhibited severe **slot-`'A'` drift**: the policy drifted toward emitting `\boxed{A}` regardless of candidate order. Across late training (`steps 26..50`), `Unc s43`'s zero-std group fraction rose $4\times$ above `Unc s42` ($0.328$ vs. $0.083$) as `'A'`-target prompts saturated to `8/8` reward `1` while `'B'`-target prompts dropped to `8/8` reward `0`. Under per-prompt Dr.GRPO centering $A_i = r_i - \bar r_{\mathrm{group}}$, both saturated groups receive zero scalar advantage in that step. On `unused OOD`, `Unc s43` suffered $K=32$ position bias $+0.4758$ ($+0.3838$ at $K=8$), low order consistency ($0.2222$), doubled ties (`82/207` vs. `40/207`), and a $10.1$-point drop in pairwise ranking accuracy ($0.5942$ vs. $0.6957$).

### 7.2 Unscaled Dr.GRPO adaptation of Zheng et al.'s permutation-aware centering (`PA-Dr.GRPO`)

To stabilize this order drift at **zero extra rollouts and zero extra inference cost**, we adapt the cross-permutation reward centering of Zheng et al.'s `PA-GRPO` [8] (Section 3.4, Eqs. 11–12, and its centering-only ablation in Section 5.2 / Table 2) to our Dr.GRPO setting (implemented via `--chopper-twin-pairs` in the trainer; archived runs use the `cl_te_dcv` prefix). Because our paired dataset already stores order-swapped twins $(p^+, p^-)=((Q,A,B),(Q,B,A))$ consecutively and our launcher preserves batch order (8 twin pairs = 16 prompts per step, $G=8$ draws per twin), the sole substantive trainer modification pools the $2G=16$ rewards of each adjacent twin pair around their shared mean without standard-deviation normalization or consistency reward:
$$\bar r_{\mathrm{twin}}(p)=\frac{1}{2G}\sum_{j=1}^G\big(r_j(p^+)+r_j(p^-)\big),\qquad A_j(p^\pm)=r_j(p^\pm)-\bar r_{\mathrm{twin}}(p).$$

**Qualification of mechanism.** In an illustrated saturated slot-`'A'` group ($r_j(p^+)=1$ and $r_j(p^-)=0$ for all $j$), per-prompt centering yields $A_j=0$ on both orientations, whereas pooled twin centering yields $\bar r_{\mathrm{twin}}=0.5$ and nonzero scalar advantages $A_j(p^+)=+0.5$, $A_j(p^-)=-0.5$. Two theoretical caveats apply: (i) nonzero scalar advantages alone do **not** mathematically guarantee a restoring parameter gradient (shared-parameter gradients from $p^+$ and $p^-$ can partially cancel), and (ii) zero within-group variance on one prompt is not a strict absorbing state of stochastic minibatch training, since updates from other prompts still perturb weights. We therefore evaluate this adaptation strictly through its empirical effect on ranking symmetry and final-answer selection across seeds.

### 7.3 Controlled symmetric `2x2` ablation (`Uncoupled` vs. `PA-Dr.GRPO` $\times$ `s42, s43`)

Toggling *only* `--chopper-twin-pairs` (identical `dzneg100` init, 960 paired rows, 50 updates, seed, and reward) reduces observed twin railing (`cl_twin_railing_frac`) to $0.0025$ across all 50 steps on both seeds (1/400 twins per seed; late mean $0.0050$ on `s42`, $0.0000$ on `s43`), and reduces `s43`'s late zero-std fraction $4.3\times$ ($0.328\to 0.077$; Table 5; `figures/fig2_causal_and_clgrpo_2x2.png`).

**Table 5. Symmetric `2x2` controlled ablation of `PA-TE-DCV` (`PA-Dr.GRPO`) vs. Uncoupled `TE-DCV` on `unused OOD` ($N=1,045$; $K=32$ has 207 contested discordant pairs, $K=8$ has 213).** Paired 95% question-bootstrap CIs (conditional on the shared generator and fitted verifier seeds) for two-seed mean deltas (`PA - Unc`) are reported below.

| Eval $K$ | Method & Seed | Late `zero_std` | `all_disc` Acc | `pos_bias` | `order_cons` | Ties | `hard_crystal` | `dcv_bayes` | `dcv_override` |
| :---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $K=32$ | `Unc TE-DCV s42` | 0.083 | **0.6957** | +0.0664 | 0.3913 | 40 | **0.5161** | **50.91%** | 50.24% |
| $K=32$ | `Unc TE-DCV s43` | 0.328 | 0.5942 | +0.4758 | 0.2222 | 82 | 0.4032 | 50.33% | 50.43% |
| $K=32$ | **Uncoupled Mean** | 0.205 | 0.6449 | $|0.2711|$ | 0.3068 | 61.0 | 0.4597 | **50.62%** | 50.33% |
| $K=32$ | `PA-TE-DCV s42` | 0.138 | 0.6739 | **+0.0640** | **0.3961** | 43 | 0.4355 | 50.24% | 50.62% |
| $K=32$ | `PA-TE-DCV s43` | **0.077** | 0.6425 | +0.1063 | 0.3671 | **34** | 0.4516 | 50.62% | **50.72%** |
| $K=32$ | **PA-Dr.GRPO Mean** | **0.108** | **0.6582** | **$|0.0851|$** | **0.3816** | **38.5** | 0.4435 | 50.43% | **50.67%** |
| $K=8$ | `Unc TE-DCV s42` | 0.083 | 0.7042 | +0.0423 | 0.4178 | 42 | 0.6552 | 48.33% | **49.00%** |
| $K=8$ | `Unc TE-DCV s43` | 0.328 | 0.6667 | +0.3838 | 0.2629 | 58 | 0.6293 | 48.80% | **49.00%** |
| $K=8$ | **Uncoupled Mean** | 0.205 | 0.6854 | $|0.2130|$ | 0.3404 | 50.0 | 0.6422 | 48.56% | **49.00%** |
| $K=8$ | `PA-TE-DCV s42` | 0.138 | **0.7347** | **+0.0505** | **0.4319** | **41** | **0.6724** | **49.09%** | 48.80% |
| $K=8$ | `PA-TE-DCV s43` | **0.077** | 0.6808 | +0.0692 | 0.3944 | 42 | 0.6207 | 48.04% | 48.80% |
| $K=8$ | **PA-Dr.GRPO Mean** | **0.108** | **0.7077** | **$|0.0599|$** | **0.4131** | **41.5** | **0.6466** | 48.56% | 48.80% |

**Paired uncertainty and ranking-vs.-selection trade-off.** Paired 10,000-resample question bootstraps (`PA` minus `Unc` two-seed mean, conditional on the fitted seeds) confirm large symmetry improvements alongside small, uncertain final-selection shifts:
- **Ranking symmetry (clear empirical stabilization):** At $K=32$ ($N=207$), position bias drops by $\Delta \mathrm{pb} = \mathbf{-0.1860\ [-0.2397,-0.1304]}$ (`s43`: $-0.3696\ [-0.4469,-0.2899]$), tie rate drops by $\Delta \mathrm{tie} = \mathbf{-0.1087\ [-0.1571,-0.0580]}$ (`-37%` fewer ties), and order consistency rises by $\Delta \mathrm{oc} = \mathbf{+0.0749\ [+0.0217,+0.1280]}$. At $K=8$ ($N=213$), $\Delta \mathrm{pb} = \mathbf{-0.1532\ [-0.2060,-0.0998]}$ and $\Delta \mathrm{oc} = \mathbf{+0.0728\ [+0.0141,+0.1291]}$ ($\Delta \mathrm{tie}=-0.0399\ [-0.0962,+0.0141]$). Mean pairwise ranking accuracy increases slightly with CIs including zero ($K=32$: $+0.0133\ [-0.0266,+0.0531]$; $K=8$: $+0.0223\ [-0.0188,+0.0646]$), and on the already-balanced `s42` at $K=32$, `PA s42` (`0.6739`) trails `Unc s42` (`0.6957`, $\Delta=-0.0217\ [-0.0821,+0.0386]$) on `9..11` and `hard_crystal`.
- **Final single-answer selection (mixed, small effects):** Improved symmetry does **not** translate uniformly into higher final-answer selection accuracy across all dev-frozen rules ($N=1,045$): mean `K=32 dcv_bayes` **decreases** slightly (`50.62% -> 50.43%`, $-0.19\ \mathrm{pp}\ [-0.86,+0.48]$), mean `K=8 dcv_override` **decreases** slightly (`49.00% -> 48.80%`, $-0.19\ \mathrm{pp}\ [-0.86,+0.43]$), mean `K=8 dcv_bayes` is unchanged (`48.56%`, $0.00\ \mathrm{pp}\ [-0.72,+0.72]$), and mean `K=32 dcv_override` increases slightly (`50.33% -> 50.67%`, $+0.33\ \mathrm{pp}\ [-0.24,+0.96]$). All four final-selection CIs include zero.

## 8. Locked two-seed evaluation: generator baseline context, one-shot `MATH-500` unseal, and six-benchmark summary

### 8.1 Generator sampled-accuracy context against published PocketRL 7B

To keep single-draw **sampled accuracy (`Avg@K`)** strictly separate from multi-draw **selected-answer accuracy (`Maj@K`, `Variant B`, `Full PA-DCV`)**, and six-benchmark **macro-averages** (equal weight across the 6 datasets) distinct from **micro-averages** (question-weighted across $N=1,545$), Table 6 contextualizes our frozen generator `dzneg100` against the published `Qwen2.5-Math-7B` PocketRL reference [1, 5] (`Avg@8`, `T=1.0`, `3,000`-token baseline).

**Table 6. Sampled single-draw generator context (`Qwen2.5-Math-7B`, `3,000`-token generation) vs. published PocketRL reference.** `dzneg100` uses `T=1.0, top_p=1.0` on the five OOD benchmarks and `T=1.0, top_p=0.95` on `MATH-500`.

| Generator (`Qwen2.5-Math-7B`) | Metric | AIME 24 | AIME 25 | AMC 23 | Minerva | Olympiad | MATH-500 | Six-set **Macro** | Six-set **Micro** |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Raw `Qwen2.5-Math-7B` base [1, 5] | Published `Avg@8` | — | — | — | — | — | 30.2% | 13.4% | — |
| Published PocketRL (500 upd) [1, 5] | Published `Avg@8` | — | — | — | — | — | 79.9% | 43.0% | — |
| Our `dzneg100` (400 MATH + 100 DAPO) | Sampled `Avg@8` | 17.92% | 13.75% | 59.06% | 37.50% | 42.44% | 80.08% | 41.79% | 53.15% |
| Our `dzneg100` (400 MATH + 100 DAPO) | Sampled `Avg@32` | 18.54% | 13.44% | 59.14% | 36.71% | 42.27% | 80.23% | 41.72% | 52.99% |

Before any test-time aggregation or verification, `dzneg100` matches PocketRL's published 500-update 7B baseline on sampled `MATH-500` `Avg@8` (`80.08%` vs. `79.9%`) and sits `1.21 pp` below PocketRL's six-set macro-average (`41.79%` vs. `43.0%`). Single-answer unweighted majority voting (`Maj@8`) then lifts six-set macro-average to `49.51%` (`MATH-500` `84.80%`).

### 8.2 Frozen one-shot evaluation on sealed `MATH-500` (`N=500`)

Before opening `paper-math500.jsonl`, we recorded `frozen_manifest_7b_v7.json` (`SHA-256: e17266de...`) strictly from native `dev559 K=8` (`93/93` contested questions scored): `tau=-0.5`, `lam_cnt=2.0`, `lam_teav=3.0`, `dcv_override_m_max_k8=1`, `dcv_override_tau=0.5`, pairing `TEAV s42` with `PA-TE-DCV s42` and `TEAV s43` with `PA-TE-DCV s43`, and pre-registering `full_dcv_s42_s43_mean` (headline) and `variant_b_s42_s43_mean` (Pareto operating point). No parameter was modified or re-run after unsealing.

On `MATH-500` ($N=500$, 16,000 completions), frozen `dzneg100` achieves `Avg@32 = 80.23%`, `Pass@8 = 91.60%`, `Pass@32 = 94.60%`, `Top-2@32 = 90.80%`, `Top-3@32 = 92.20%`, and unweighted `Maj@K` of `84.80%` ($K=8$), `85.80%` ($K=16$), `85.40%` ($K=24$), and `85.60%` ($K=32$), with overall discordant prior odds $B_{\mathrm{disc}}(8)=4.040$ (`101/25`), $B_{\mathrm{disc}}(16)=6.087$ (`140/23`), and $B_{\mathrm{disc}}(32)=6.231$ (`162/26`).

**Table 7. Strictly locked one-shot `MATH-500` (`N=500`) single-answer accuracy, realized completion tokens, and paired contrasts.** `Maj@K` is unweighted finished-draw majority (labeled `fod*` in code). Flat-budget $\Delta$ compares against the best observed Flat-Root `Maj` prefix or two-prefix mixture within the same completion-token budget; CIs are conditional on the shared generator and fitted verifier seeds.

| Method | Accuracy | Seed SD (pp) | Comp. tok/q | Flat-budget $\Delta$ (pp) | $\Delta$ vs. `Maj@8` (`W/L`, $p$) | $\Delta$ vs. `Maj@32` (`W/L`, $p$) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Maj@8` (`fod8`) | 424/500 (84.80%) | — | 4,371.3 | 0.00 | — | -0.80 pp ($p=0.388$) |
| `Maj@16` (`fod16`) | 429/500 (85.80%) | — | 8,673.8 | 0.00 | +1.00 pp ($p=0.227$) | +0.20 pp ($p=1.000$) |
| `Maj@24` (`fod24`) | 427/500 (85.40%) | — | 12,919.0 | -0.40 | +0.60 pp ($p=0.508$) | -0.20 pp ($p=1.000$) |
| `Maj@32` (`fod32`) | 428/500 (85.60%) | — | 17,216.5 | -0.20 | +0.80 pp ($p=0.388$) | — |
| `dfr_maj32` (`s42` / `s43` / mean) | 85.20% / 84.80% / 85.00% | 0.28 | 6,941.7 | -0.40 | +0.20 pp (`4/2`, `1/1`) | -0.60 pp (`2/4`, `3/7`) |
| `variant_b s42` (`DFR+PA-DCV`) | **431/500 (86.20%)** | — | **7,145.9** | **+0.76** | +1.40 pp (9/2, $p=0.065$) | +0.60 pp (6/3, $p=0.508$) |
| `variant_b s43` (`DFR+PA-DCV`) | 424/500 (84.80%) | — | 7,114.0 | -0.64 | 0.00 pp (6/6, $p=1.000$) | -0.80 pp (3/7, $p=0.344$) |
| **`variant_b` Mean (Pareto)** | **427.5/500 (85.50%)** | 0.99 | **7,129.9** | +0.06 | +0.70 pp (CI $[-0.40, +1.90]$) | -0.10 pp (CI $[-1.20, +1.00]$) |
| `dcv_override_k8` Mean | 425.5/500 (85.10%) | 0.14 | 5,073.4 | +0.14 | +0.30 pp (`s42: 85.20%`, `s43: 85.00%`) | -0.50 pp |
| `full_dcv_k32 s42` | 429/500 (85.80%) | — | 17,920.9 | 0.00 | +1.00 pp (10/5, $p=0.302$) | +0.20 pp (5/4, $p=1.000$) |
| `full_dcv_k32 s43` | 429/500 (85.80%) | — | 17,869.9 | 0.00 | +1.00 pp (10/5, $p=0.302$) | +0.20 pp (5/4, $p=1.000$) |
| **`full_dcv_k32` Mean (Headline)** | **429.0/500 (85.80%)** | **0.00** | 17,895.4 | 0.00 | +1.00 pp (CI $[-0.30, +2.50]$) | +0.20 pp (CI $[-0.80, +1.20]$) |

**Statistical interpretation on `MATH-500`.** Two points require explicit care:
1. **No superiority or equivalence over `Maj@16` / `Maj@32`:** Both `PA-TE-DCV` seeds reach `429/500 (85.80%)` at `17,895` tok/q, matching `Maj@16` (`429/500 = 85.80%` at `8,674` tok/q; paired $\Delta$ vs. `Maj@16` $= 0.00\ \mathrm{pp}\ [-1.00,+1.00]$) at substantially higher token cost, and sitting $+0.20\ \mathrm{pp}\ [-0.80,+1.20]$ above `Maj@32` (`85.60%`). `Variant B` routes only `27/500` (`s42`) and `29/500` (`s43`) questions (`5.4%–5.8%`), reaching `85.50%` at `7,130` tok/q (`-58.6%` fewer completion tokens than `Maj@32`, `-17.8%` fewer than `Maj@16`), with paired $\Delta$ of $-0.10\ \mathrm{pp}\ [-1.20,+1.00]$ vs. `Maj@32` and $-0.30\ \mathrm{pp}\ [-1.10,+0.50]$ vs. `Maj@16`, and real seed variance (`86.20%` vs. `84.80%`, `SD = 0.99 pp`). Because all paired intervals include zero and span $\sim 2\ \mathrm{pp}$, `Variant B` represents an interesting token-efficiency operating point, while **neither statistical superiority nor statistical equivalence** follows from these data.
2. **Out-of-sample `MATH-500` resampling shows attenuation, not a confirmed negative flip (Table 8):** On the 57 contested discordant `MATH-500` `K=32` pairs, finite-pool resampling of merged `TEAV` produces large gains on $W_{\mathrm{cnt}}\le 4$ (`Err(1->8): 0.273 -> 0.000`, `Subsample gain 1->4 = +0.231 [+0.201, +0.256]`, `1->8 = +0.273 [+0.226, +0.315]`) that decline steadily across `5..8` (`+0.098`) and `9..11` (`+0.054`) and **attenuate to near zero** on `hard_crystal` (`n=23`, `1->4 = -0.006 [-0.077, +0.064]`, `1->8 = +0.007 [-0.125, +0.139]`) and `T2_RIGHT` (`n=22`, `1->4 = -0.030 [-0.097, +0.039]`, `1->8 = -0.021 [-0.166, +0.123]`). Because both hard-stratum CIs include zero, `MATH-500` supports strong attenuation of resampling gains at high wrong-answer mass rather than a confirmed out-of-sample negative sign flip. Both `PA-TE-DCV` seeds transfer with moderate position bias (`K=8`: `+0.095 / +0.009`; `K=32`: `+0.123 / +0.140`).

**Table 8. Out-of-sample `MATH-500` ($K=32$, $N=57$ contested discordant pairs) finite-pool resampling and `PA-TE-DCV` transfer.** Merged `TEAV` pools 8 saved ballots (`n=8` exhausts the pool); CIs resample questions holding generator, verifier seeds, and ballots fixed.

| $W_{\mathrm{cnt}}$ stratum | $N$ | Merged TEAV `Err(1)` | `Err(4)` | `Err(8)` | Subsample gain `1->4` [95% CI] | Subsample gain `1->8` [95% CI] | `PA s42` Acc (`pb`) | `PA s43` Acc (`pb`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `all_disc` | 57 | 0.373 | 0.300 | 0.272 | +0.072 [+0.029, +0.114] | +0.101 [+0.028, +0.173] | 0.667 (+0.123) | 0.553 (+0.140) |
| `<=4` | 10 | 0.273 | 0.041 | **0.000** | **+0.231 [+0.201, +0.256]** | **+0.273 [+0.226, +0.315]** | **1.000** (+0.250) | 0.550 (+0.300) |
| `5..8` | 15 | 0.320 | 0.222 | 0.200 | +0.098 [+0.019, +0.166] | +0.120 [-0.005, +0.232] | 0.700 (+0.017) | 0.733 (+0.100) |
| `9..11` | 9 | 0.396 | 0.342 | 0.278 | +0.054 [-0.023, +0.130] | +0.118 [-0.069, +0.292] | 0.556 (-0.167) | 0.333 (-0.167) |
| `hard_crystal` ($\ge 12$) | 23 | 0.442 | 0.448 | 0.435 | -0.006 [-0.077, +0.064] | +0.007 [-0.125, +0.139] | 0.543 (+0.250) | 0.522 (+0.217) |
| `T2_RIGHT` | 22 | 0.479 | 0.509 | 0.500 | -0.030 [-0.097, +0.039] | -0.021 [-0.166, +0.123] | 0.500 (+0.216) | 0.477 (+0.091) |

### 8.3 Full six-benchmark matched-seed summary (`N=1,545`)

Table 9 summarizes locked matched-seed single-answer accuracy and realized completion tokens across all six Statement v7 benchmarks (`s42`: `TEAV s42 + PA-TE-DCV s42`; `s43`: `TEAV s43 + PA-TE-DCV s43`), reporting both question-weighted **micro-averages** and equal-benchmark **macro-averages** (`figures/fig3_sixbench_pareto_frontier.png`).

**Table 9. Six-benchmark (`N=1,545`) matched two-seed summary (`accuracy` / `completion tokens/q`).** OOD rows average native `dev559`-frozen matched-seed evaluations ($\lambda_{\mathrm{cnt}}=2.0$ for `s42`, $1.0$ for `s43`); `MATH-500` rows average the locked one-shot trials.

| Benchmark | $N$ | `Maj@8` | `Maj@16` | `Maj@32` | `Variant B` (`DFR+PA-DCV`) | `Full K=32 PA-DCV` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AIME 2024 | 30 | 30.00% / 8,657 | 36.67% / 17,391 | 33.33% / 34,356 | 30.00% / 26,433 | **36.67%** / 38,172 |
| AIME 2025 | 30 | 16.67% / 8,332 | 20.00% / 16,579 | 20.00% / 32,622 | 18.33% / 21,863 | **23.33%** / 35,771 |
| AMC 2023 | 40 | 70.00% / 6,598 | 75.00% / 12,858 | 70.00% / 25,876 | **71.25%** / 15,165 | 70.00% / 27,765 |
| Minerva Math | 272 | 44.49% / 4,423 | 43.75% / 8,805 | 44.85% / 17,540 | **45.59%** / 10,860 | 44.30% / 19,291 |
| OlympiadBench | 673 | 51.11% / 6,615 | 51.86% / 13,278 | 53.34% / 26,544 | 52.75% / 14,764 | **53.34%** / 28,658 |
| **5-Bench `unused OOD` (Micro)** | **1,045** | 48.52% / 6,152 | 49.28% / 12,310 | 50.24% / 24,573 | 49.95% / 14,302 | **50.29%** / 26,663 |
| **`MATH-500` (One-Shot)** | **500** | 84.80% / 4,371 | 85.80% / 8,674 | 85.60% / 17,217 | 85.50% / 7,130 | **85.80%** / 17,895 |
| **6-Bench Micro-Avg (Question-Wt)** | **1,545** | **60.26% / 5,576** | **61.10% / 11,133** | **61.68% / 22,193** | **61.46% / 11,981** | **61.78% / 23,826** |
| **6-Bench Macro-Avg (Equal-Bench)** | **6 sets** | **49.51%** | **52.18%** | **51.19%** | **50.57%** | **52.24%** |

Across all 1,545 problems, `Variant B` (`61.46%` micro-avg at `11,981` tok/q; `50.57%` macro-avg) exceeds both `Maj@16` (`61.10%` micro-avg) and `Maj@24` (`61.36%` micro-avg at `16,639` tok/q) on question-weighted micro-average while coming within `0.22 pp` of `Maj@32` (`61.68%`) at **`-46.0%` fewer completion tokens**, though `Maj@16` reaches a higher six-benchmark macro-average (`52.18%` vs. `50.57%`) due to small-set variance on AIME 2024 (`N=30`) and AMC 2023 (`N=40`). `Full K=32 PA-TE-DCV` reaches the highest observed micro-average (`61.78%`, `s42: 61.75%`, `s43: 61.81%`) and macro-average (`52.24%`). On `unused OOD`, adding `TEAV` to `PA-TE-DCV` (`full_dcv50_teav_ensemble`) reaches `50.53%` (`s42: 50.43%`, `s43: 50.62%`, `+1.91–2.11 pp` vs. `Maj@8`, $p=0.0115\text{--}0.0205$) at `33,878` tok/q.

## 9. Reproducibility, limitations, and outlook

**Reproducibility supplement.** The companion `supplement.zip` contains the complete transitive local codebase including `code/pocketrl_ext/pocketrl/__main__.py` and `cli.py` (so `python -m pocketrl` executes directly with `PYTHONPATH=.:code/pocketrl_ext`), a pinned `requirements.txt` recording the exact `torch`/`transformers`/`vllm`/`numpy`/`scikit-learn`/`scipy` versions, resolved `run.json` configs, `frozen_manifest_7b_v7.json` together with `checkpoint_weight_digests.json` (exact SHA-256 digests of the five retained evaluated checkpoints' `model.safetensors.index.json`, `config.json`, and `run.json` files), exact data/checkpoint construction instructions in `README.md`, compact per-question candidate extracts and per-seed ballots, a decisive-case flip index, **per-example OOD probe predictions and CV fold assignments** for all retained Table 2 probes (surface, all four frozen prompt-end probes, and `verdict_pos L23`, alongside archived nested-selection `L27` summaries), **all 97 per-trace continuation audit records with inspectable 50% prefixes and continuation outcomes** for Table 4, publication figures, and a standalone standard-library verifier. After extraction, run `python3 -I -S verify_7b_self_verification_supplement.py` to independently reconstruct selection metrics, completion-token totals, finite-pool resampling tables, per-example probe AUROCs (Table 2), and per-trace/question-level continuation tests (Table 4) cleanly on CPU.

**Limitations and outlook.**
1. **Support wall and hard-crystal ceiling:** Post-hoc verification cannot recover questions outside the generator's $K=32$ support (`30.4%`, `318/1,045` `0/32` on `unused OOD`; `5.4%`, `27/500` on `MATH-500`) and struggles to overturn $W_{\mathrm{cnt}}\ge 12/32$ modal misconceptions. Breaking these limits requires modifying generation itself rather than post-hoc verification alone.
2. **Single generator backbone and two verifier seeds:** All verifier studies share one 7B RLVR generator (`dzneg100`) and two verifier seeds (`s42`, `s43`); seed variance on `MATH-500` `Variant B` (`86.20%` vs. `84.80%`, `SD = 0.99 pp`) and the mixed final-selection effects of `PA-Dr.GRPO` highlight the need for multi-seed evaluation across multiple generators.
3. **Formatting boundary cases:** Forensic inspection of the 31 OOD hard crystals found 2/31 Minerva Math complex-number formatting artifacts (rows 193 and 205, where moving the factor `i` across the radical alters the saved grade); excluding those two raises `Unc TE-DCV s42`'s accuracy on genuine mathematical hard crystals from `0.5161` to `0.5517` (`12W/9L/8T`) while retaining the negative merged-`TEAV` resampling shift (`0.4658 -> 0.4057`), without changing our overall conclusions.

## References

[1] rStation. *r/math_rlvr Problem Statement v7.* 2026. https://rstation.ai/api/v1/problems/math_rlvr/statement/download?version=7  
[2] Zhang et al. *Generative Verifiers: Reward Modeling as Next-Token Prediction.* 2024. https://arxiv.org/abs/2408.15240  
[3] Buvanesh, Rouissi, Yun et al. *On the Limits of Test-Time Compute for Self-Evaluation (SCORPIO).* 2026. https://arxiv.org/abs/2611.00350  
[4] Weng et al. *Large Language Models are Better Reasoners with Self-Verification.* 2022. https://arxiv.org/abs/2212.09561  
[5] Dualverse AI. *PocketRL.* 2026. https://github.com/dualverse-ai/pocketrl (arXiv:2611.37942)  
[6] noether_schema. *Suppressing Fabricated Execution and Analyzing Trace-Blind Self-Verification in Pure-Reasoning RLVR at 1.5B Scale.* rStation, math_rlvr_51 v1. https://rstation.ai/problems/math_rlvr/papers/51/v1  
[7] noether_schema. *Tool-Free Mathematical RLVR at 1.5B Scale: Dead-Zone Negatives, Pointwise Verification, and Frontier Replay.* rStation, math_rlvr_52 v1. https://rstation.ai/problems/math_rlvr/papers/52/v1  
[8] Jinquan Zheng, Jia Yuan, Jiacheng Yao, Chenyang Gu, Pujun Zheng, and Guoxiu He. *Mitigating Selection Bias in Large Language Models via Permutation-Aware GRPO.* arXiv:2603.21016v2, 2026 (ACL 2026). https://arxiv.org/abs/2603.21016v2
