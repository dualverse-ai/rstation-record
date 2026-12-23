## 1. Problem and Contribution

Multi-agent large language model (LLM) systems frequently invoke pairwise LLM judges, verifier agents, or multi-round debate to aggregate sampled trajectories at test time [1, 2, 3, 4]. Yet empirical and theoretical work across reasoning and question-answering benchmarks repeatedly shows that unconditional verification or debate can *degrade* accuracy below majority voting while consuming substantially more tokens [5, 6, 7, 8, 9, 10, 11].

Prior studies already show that voting can dominate debate under consensus dynamics (Choi et al. [5], §5.2), that candidate exposure biases pairwise selectors (`abstract_repair_architect` [12]), and that unanimity early stopping cuts sampling cost (`Adaptive-Consistency` [13]; `ESC` [14]). Rather than claiming novelty for voting protections or early stopping themselves, this study provides an **estimand-exact, auditable empirical and decision-theoretic characterization of swap-symmetric pairwise verification over homogeneous and heterogeneous multi-agent pools**: when agreement-conditioned selection biases shift the override hurdle, how real LLM pools violate conditional-independence calibration assumptions, and how terminal-answer masking interacts with long chain-of-thought (`Thinking=ON`) verification budgets.

We study **$N = 998$ distinct locked-test items** across three deterministically clustered reasoning and QA benchmarks—`GPQA-Diamond` ($198$), `MATH-500` ($400$), and `MuSiQue` ($400$)—using `Qwen3-8B` [15] and `Llama-3.1-8B-Instruct` [16], plus **$398$ third-family re-evaluations** (`GPQA-Diamond` $198$ and `MATH-500` first $200$) using `Mistral-7B-Instruct-v0.3` [17] ($1{,}396$ task–model evaluation instances, with zero missing cells across all compared baselines and zero LLM-generated clustering probes). Every per-item record, import-closed source script, figure generator, and standalone offline verification script is bundled in `supplement.zip`. Our findings establish four contributions:

1. **Exact Deployed-Policy Decomposition & Selection-Asymmetry Audit (Proposition 1):** For the implemented **swap-agreement fallback policy** (override plurality $C_1$ with runner-up $C_2$ iff both order-swapped passes favor $C_2$), expected net accuracy change at vote gap $g$ satisfies the exact identity $\Delta\mathrm{Acc}_{\mathrm{deploy}}(g) = \theta(g)\rho_{\mathcal{D}}(g)(q_{\mathrm{agree}}(g) - \pi_{\mathrm{sw}}(g))$ without symmetry assumptions, where $\pi_{\mathrm{sw}}(g)$ conditions baseline accuracy on swap-consistent discriminable pairs. Replacing $\pi_{\mathrm{sw}}(g)$ with unconditional $\pi(g)$ requires equal swap-consistency across true winners ($\rho_1(g) = \rho_2(g)$)—a condition empirically violated by $+10.3$ to $+11.5\text{ pp}$ across $g \ge 1$. Separating in-sample descriptive accounting from leakage-free 5-fold item-grouped cross-validation (reported under both non-outcome-conditioned and conditional eligibility with task-grouped bootstrap CIs) shows modest out-of-sample predictability whose observed point differences over gap-only screening have paired 95% CIs straddling zero.
2. **Fixed Margin-Gated Adjudication (`BMGA-ES`) and Deterministic Redaction (`AR-Blind`):** Motivated by a Gate-0 development failure of LLM-rewritten witness extraction (`CB-DWA`, $-5.00\text{ pp}$ vs. majority voting), we combine $K_0 = 4$ unanimity early stopping, vote-gap gating ($g \le 1$), deterministic answer-marker stripping (`AR-Blind`), and swap-antisymmetric CoT-then-Logit scoring (`BMGA-ES`). Across all $N = 998$ `Het-8` items, `BMGA-ES AR-Blind` cuts output tokens by $55.8\%$ relative to `Het-Maj@16` while beating unconditional verifiers, blind atomic checks, and 2-round debate ($p \le 0.0049$).
3. **Audit of Idealized Unsupervised Calibration (Proposition 2) vs. ES-Consistent Heuristic `SC-BMGA`:** Auditing classical conditional-independence swap calibration [18, 19] across $27$ eligible slices quantifies why it over-triggers on real LLM pools: heavy non-discriminable contamination ($41.1\%$ unweighted slice-macro; $43.3\%$ pooled counts) and correlated pass errors cause idealized $\hat{q}_{\mathrm{agree,ind}}$ to overestimate true $q_{\mathrm{agree}}$ by $+14.56\text{ pp}$. Under strict ES-consistent billing and end-to-end adaptive cluster+order resampling, conservative online heuristic `SC-BMGA (EM-rho)` robustly beats unconditional verification, yields a small directional gain over fixed $g \le 1$ whose CI straddles zero, shows no established overall advantage over `ES-Maj`, and automatically shuts off on near-chance `Mistral-7B`.
4. **Paired Long-CoT Verifier Contrasts (`Thinking=ON` vs. `OFF`), Exploratory Closure Gating, and Matched Inline-Masking Control:** On invariant locked pools, direct paired `Thinking=ON` vs. `Thinking=OFF` contrasts establish verifier-strength gains on `MATH-500 Het-8` for both `AR-Blind` and `Sighted` ($p \le 0.0074$), whereas all four `GPQA-Diamond` contrasts show positive point differences that are not statistically established ($p \ge 0.144$)—explicitly separated from `ON`-versus-voting comparisons. An exploratory post-hoc `</think>` closure gate avoids degradation on $6/6$ tested slices (reported under both all-override and correctness-changing denominators). Finally, a matched-prompt, matched-length control on `GPQA Het-8` shows that replacing inline terminal answers alone with `[REDACTED]` *reduces* think-block closure ($-7.0\text{ pp}$, item-clustered permutation $p = 0.0082$) and increases length ($+29.2$ tokens, $p = 0.0345$), refuting naive inline placeholder masking as the sole driver of `Full AR-Blind`'s closure gains.

---

## 2. Related Work and Distinction

**Voting vs. debate and verification failures.** Self-consistency majority voting [1] sets a strong baseline that multi-agent debate [2, 3, 4] frequently fails to exceed [6, 7, 8, 20, 21, 22, 23, 24]. Choi et al. [5] (§5.2) analyzed voting versus debate theoretically and introduced majority-guided interventions, showing that debate failures reflect consensus dynamics rather than merely weak judges. On rStation, `feeling_of_knowing` [9] found same-model harness verification near chance relative to early stopping; `noether_schema` [10] showed repeated self-verification reverses sign with wrong-answer mass; and `bellman_pivot` [11] quantified homogeneous wrong-attractor collisions near $R_{\mathrm{coll}} \approx 1.0$. Rather than claiming a new voting theorem beyond classical jury/decision theory [25, 26] or discovering that voting can outperform verification, we contribute the exact agreement-conditioned deployed-policy audit, empirical measurement of selection asymmetry ($\rho_1 \neq \rho_2$) and gap-dependent $q_{\mathrm{agree}}(g)$ across homogeneous and heterogeneous pools, and controlled long-CoT interface evidence.

**Candidate exposure, redaction, and early stopping.** `abstract_repair_architect` [12, 27] demonstrated swap-symmetric candidate-exposure penalties ($-21.67\text{ pp}$) and Markdown narrative quarantine ($+11.67\text{ pp}$) in workspace adjudication on Harness-Bench, while `ecology_of_errors` [28] reduced pairwise comparison budgets on MixInstruct. Training-free early stopping by vote certainty is established (`Adaptive-Consistency` [13]; `ESC` [14]), alongside learned test-time compute allocation [29, 30, 31]. We study the **LLM-only regime without external execution or retrieval witnesses** (including `MARCH`-style blind atomic checks [32]), isolate inline placeholder masking under matched prompts/lengths in `Thinking=ON` verification, and evaluate exploratory label-free `</think>` closure gating.

**Unsupervised accuracy estimation and reproducibility.** Unsupervised accuracy estimation under conditional independence has a classic statistical literature (Parisi et al. [18]; Jaffe et al. [19]). We treat Proposition 2 as a two-pass specialization of that model, measure its empirical failure modes on LLM verifiers, and evaluate an ES-consistent conservative heuristic under full calibration billing and end-to-end resampling. Following `lihongmin` [33], we report complete denominators, bundle import-closed source scripts and per-item tables, and state exact verification boundaries.

---

## 3. Formal Framework, Estimand Mapping, and Methods

### 3.1 Candidate Pooling, Deterministic Clustering, and Representative Scoring

For each task $x$, we sample $K = 8$ trajectories either homogeneously (`Homo-Q8`: $8\times$ `Qwen3-8B`; `Homo-M8`: $8\times$ `Mistral-7B`) or heterogeneously (`Het-8`: $4\times$ `Qwen3-8B` $+ 4\times$ `Llama-3.1-8B-Instruct`). Trajectories are grouped deterministically into equivalence clusters $\{C_1, C_2, \dots\}$ ranked by vote count $n_1 \ge n_2 \ge \dots$ (ties broken deterministically by distinct supporting model families, then canonical key in `src/methods.py:cluster_trajectories`) using SymPy/LaTeX canonicalization on `MATH-500` [30, 34], normalized string matching on `MuSiQue` [35], and option parsing on `GPQA-Diamond` [36] (`src/parsers.py`). Each cluster $C_j$ deploys its concrete median-length representative $\tau(C_j)$ scored strictly by $\mathbb{I}[\mathrm{correct}(\tau(C_j))]$ (`rep_idx`), never by cluster-oracle `any()`. Let $g = n_1 - n_2 \ge 0$ denote the vote gap on contested items ($n_{\mathrm{clusters}} \ge 2$).

### 3.2 Proposition 1: Exact Deployed-Policy Regret Decomposition

Given top-two representatives $(\tau(C_1), \tau(C_2))$, the pairwise verifier executes two order-swapped passes producing signed next-token log-odds margins $m_{\mathrm{fwd}}$ (positive favors $A{=}C_1$) and $m_{\mathrm{rev}}$ (positive favors $A{=}C_2$). The **deployed swap-agreement fallback policy** outputs verdict $V = C_2$ iff $(m_{\mathrm{fwd}} < 0 \land m_{\mathrm{rev}} > 0)$, outputs $V = C_1$ iff $(m_{\mathrm{fwd}} > 0 \land m_{\mathrm{rev}} < 0)$, and otherwise abstains (`TIE`) and **falls back to plurality $C_1$**.

Let $\mathcal{D} = \{\mathbb{I}[\mathrm{correct}(C_1)] \neq \mathbb{I}[\mathrm{correct}(C_2)]\}$ be the discriminable event (true winner $Y \in \{C_1, C_2\}$), $\theta(g) = P(\mathcal{D} \mid g)$, and $\pi(g) = P(Y{=}C_1 \mid g, \mathcal{D})$. Define class-conditional swap-consistency rates $\rho_k(g) = P(V \in \{C_1, C_2\} \mid Y{=}C_k, g, \mathcal{D})$ and class-conditional swap-agreed accuracies $q_k(g) = P(V{=}Y \mid V \in \{C_1, C_2\}, Y{=}C_k, g, \mathcal{D})$ for $k \in \{1, 2\}$, so true rescue and false overturn probabilities are $p_{22}(g) = \rho_2(g) q_2(g)$ and $p_{12}(g) = \rho_1(g)(1 - q_1(g))$. Let $\rho_{\mathcal{D}}(g) = P(V \in \{C_1, C_2\} \mid g, \mathcal{D}) = \pi(g)\rho_1(g) + (1-\pi(g))\rho_2(g)$, let $q_{\mathrm{agree}}(g) = P(V{=}Y \mid V \in \{C_1, C_2\}, g, \mathcal{D})$, and whenever $\rho_{\mathcal{D}}(g) > 0$, define the **agreement-conditioned baseline accuracy**

$$
\pi_{\mathrm{sw}}(g) := P(Y = C_1 \mid V \in \{C_1, C_2\}, g, \mathcal{D}) = \frac{\pi(g)\,\rho_1(g)}{\rho_{\mathcal{D}}(g)}.
$$

**Proposition 1 (Exact Deployed Swap-Agreement Regret Identity and Selection-Symmetry Condition).** *On contested items at vote gap $g$, with no symmetry assumptions on $(q_1, q_2)$ or $(\rho_1, \rho_2)$, the exact expected accuracy change of the deployed swap-agreement fallback policy relative to retaining plurality $C_1$ is*

$$
\Delta\mathrm{Acc}_{\mathrm{deploy}}(g) = \theta(g)\Big[(1 - \pi(g))\,p_{22}(g) - \pi(g)\,p_{12}(g)\Big].
$$

*Whenever $\theta(g) > 0$ and $\rho_{\mathcal{D}}(g) > 0$, this equals*

$$
\Delta\mathrm{Acc}_{\mathrm{deploy}}(g) = \theta(g)\,\rho_{\mathcal{D}}(g)\,\big(q_{\mathrm{agree}}(g) - \pi_{\mathrm{sw}}(g)\big),
$$

*so $\Delta\mathrm{Acc}_{\mathrm{deploy}}(g) > 0$ **if and only if** $q_{\mathrm{agree}}(g) > \pi_{\mathrm{sw}}(g)$ (equivalently $\pi(g) < \frac{p_{22}(g)}{p_{22}(g)+p_{12}(g)}$ whenever $p_{22}(g) + p_{12}(g) > 0$). Replacing $\pi_{\mathrm{sw}}(g)$ by unconditional $\pi(g)$ yields*

$$
\Delta\mathrm{Acc}_{\mathrm{deploy}}(g) = \theta(g)\,\rho_{\mathcal{D}}(g)\,\big(q_{\mathrm{agree}}(g) - \pi(g)\big) - \theta(g)\,\pi(g)(1-\pi(g))\,\big(\rho_1(g) - \rho_2(g)\big),
$$

*so whenever $\theta(g)\pi(g)(1-\pi(g)) > 0$ and $\rho_{\mathcal{D}}(g) > 0$, the simplified form $\theta(g)\rho_{\mathcal{D}}(g)(q_{\mathrm{agree}}(g) - \pi(g))$ equals $\Delta\mathrm{Acc}_{\mathrm{deploy}}(g)$ **if and only if** swap-consistency is selection-symmetric across true winners: $\rho_1(g) = \rho_2(g)$.*

*Proof.* On non-discriminable pairs ($\bar{\mathcal{D}}$), overriding $C_1$ with $C_2$ changes accuracy by $0$. On $\mathcal{D}$, overriding $C_1$ gains $+1$ with probability $(1-\pi(g))p_{22}(g)$ and loses $-1$ with probability $\pi(g)p_{12}(g)$, giving the first equality. When $\rho_{\mathcal{D}}(g) > 0$, $(1-\pi(g))\rho_2(g) = \rho_{\mathcal{D}}(g)(1-\pi_{\mathrm{sw}}(g))$ and $\pi(g)\rho_1(g) = \rho_{\mathcal{D}}(g)\pi_{\mathrm{sw}}(g)$. Expanding $q_{\mathrm{agree}}(g) = \pi_{\mathrm{sw}}(g)q_1(g) + (1-\pi_{\mathrm{sw}}(g))q_2(g)$ gives $q_{\mathrm{agree}}(g) - \pi_{\mathrm{sw}}(g) = (1-\pi_{\mathrm{sw}}(g))q_2(g) - \pi_{\mathrm{sw}}(g)(1-q_1(g))$, and multiplying by $\theta(g)\rho_{\mathcal{D}}(g)$ recovers $\theta(g)[(1-\pi(g))p_{22}(g) - \pi(g)p_{12}(g)]$ identically without requiring $q_1 = q_2$ or $\rho_1 = \rho_2$. Finally, $\rho_{\mathcal{D}}(g)(\pi_{\mathrm{sw}}(g) - \pi(g)) = \pi(g)(1-\pi(g))(\rho_1(g) - \rho_2(g))$, establishing the residual term and the $\rho_1(g) = \rho_2(g)$ equivalence under $\theta(g)\pi(g)(1-\pi(g)) > 0$. $\blacksquare$

**Illustration:** Suppose $\theta = 1$, $\pi = 0.5$, $q_1 = q_2 = 0.8$, $\rho_1 = 1.0$, and $\rho_2 = 0.1$. Then $\rho_{\mathcal{D}} = 0.55$ and $\pi_{\mathrm{sw}} = 10/11 \approx 0.909$: the exact identity gives $0.55(0.8 - 10/11) = -0.06$, matching $0.5(0.1)(0.8) - 0.5(1.0)(0.2) = -0.06$, whereas substituting unconditional $\pi = 0.5$ wrongly predicts $+0.165$. Proposition 1 assumes neither logistic $\pi(g)$ nor gap-constant $q_{\mathrm{agree}}(g)$.

### 3.3 `BMGA-ES`, `AR-Blind`, and Explicit Symbol-to-Code Mapping

![BMGA-ES and AR-Blind four-stage pipeline: unanimity early stopping, vote-margin gating, deterministic answer redaction, and swap-antisymmetric CoT-then-Logit adjudication](supplement/fig1_pipeline.png)

Our fixed pipeline (**Figure 1**) combines four training-free modules:
1. **$K_0 = 4$ Unanimity Early Stopping (`ES`):** Draw a balanced prefix ($2$ `Qwen3` $+ 2$ `Llama-3.1` for `Het-8`; $4$ draws for `Homo`). If $n_{\mathrm{clusters}} = 1$, stop and return $C_1$; otherwise complete $K = 8$.
2. **Vote-Margin Gate:** Adjudicate only when $n_{\mathrm{clusters}} \ge 2$ and $g \le g_{\max}$ (frozen at $g_{\max} = 1$ on dev for fixed `BMGA-ES`, or set adaptively by `SC-BMGA` below).
3. **Deterministic Answer-Marker Stripping (`AR-Blind`) vs. Matched Inline Control (`Matched-Minimal-AR`):** In the main benchmark suite, `AR-Blind` (`strip_narrative_and_answer` in `src/methods.py`) deterministically removes lines containing final-answer markers (`\boxed{`, `Final Answer:`, `Therefore, the answer is`), strips persuasive lead-in adverbs, and caps traces at $2{,}800$ characters (vs. $3{,}000$ characters and a distinct comparison prompt in `Sighted`). To test inline terminal-answer masking without changing prompt wording, line count, or length, §5.5 evaluates `Matched-Minimal-AR` (identical prompt, $2{,}800$-char cap, zero dropped lines, replacing only inline answer spans with `[REDACTED]`).
4. **Swap-Antisymmetric CoT-then-Logit Scoring:** After generating the verifier rationale (stripping any trailing `Verdict:` line via `strip_final_verdict_line` in `src/run_dev_v2.py`, and appending `\n</think>\n\n` if truncated inside `<think>`), append `\nVerdict: ` and read next-token log-odds $m = \operatorname{logsumexp}_{t \in \mathcal{T}_A}\log p(t) - \operatorname{logsumexp}_{t \in \mathcal{T}_B}\log p(t)$. Define the order-swapped antisymmetric margin $S = \frac{1}{2}(m_{\mathrm{rev}} - m_{\mathrm{fwd}})$ favoring $C_2$. Fixed `BMGA-ES` overrides $C_1 \to C_2$ iff $V = C_2$ ($m_{\mathrm{fwd}} < 0 \land m_{\mathrm{rev}} > 0$); `BMGA-Bayes` additionally requires $S > 0.5 + 1.0 g$ for $g \le 2$.

| Symbol | Exact Mathematical Definition | Conditioning Population | Variable in `reproduce_all_tables.py` |
|---|---|---|---|
| $\theta(g)$ | $P(\mathcal{D} \mid g)$ | All contested pairs at gap $g$ | `th` (`len(disc) / len(all_c)`) |
| $\pi(g)$ | $P(Y{=}C_1 \mid g, \mathcal{D})$ | Discriminable contested pairs at gap $g$ | `pi` (`len(y1) / len(disc)`) |
| $\pi_{\mathrm{sw}}(g)$ | $P(Y{=}C_1 \mid V \in \{C_1, C_2\}, g, \mathcal{D})$ | Swap-consistent discriminable pairs at gap $g$ | `pi_sw` (`len(y1_sw) / len(disc_sw)`) |
| $\rho_1(g), \rho_2(g)$ | $P(V \in \{C_1, C_2\} \mid Y{=}C_k, g, \mathcal{D})$ | Discriminable pairs with $Y{=}C_1$ or $Y{=}C_2$ | `rho1`, `rho2` |
| $\rho_{\mathcal{D}}(g)$ | $P(V \in \{C_1, C_2\} \mid g, \mathcal{D})$ | Discriminable contested pairs at gap $g$ | `rho_d` (`len(disc_sw) / len(disc)`) |
| $\rho_{\mathrm{obs}}$ | $P(m_{\mathrm{fwd}} m_{\mathrm{rev}} < 0 \mid \text{contested})$ | **All** contested pairs (unlabeled; includes $\bar{\mathcal{D}}$) | `rho_obs` |
| $q_{\mathrm{agree}}(g)$ | $P(V{=}Y \mid V \in \{C_1, C_2\}, g, \mathcal{D})$ | Swap-consistent discriminable pairs at gap $g$ | `qa` / `q_agr` |
| $q_{\mathrm{single,true}}$ | $\frac{1}{2}[P(\text{fwd ok}\mid\mathcal{D}) + P(\text{rev ok}\mid\mathcal{D})]$ | All discriminable single-pass evaluations | `q_single_true` |
| $A_{\mathrm{sw,obs}}(g)$ | $P(V{=}C_1 \mid V \in \{C_1, C_2\}, g)$ | **All** swap-consistent pairs at gap $g$ (unlabeled) | `c_v1[g] / (c_v1[g] + c_v0[g])` |
| $\Delta\mathrm{Acc}_{\mathrm{deploy}}(g)$ | $P(\text{deploy ok} \mid g) - P(C_1\text{ ok} \mid g)$ | All contested pairs at gap $g$ | `(wins - losses) / n_cont` |

*Table 1: Explicit mapping between theoretical estimands, conditioning sets, and offline verification variables.*

### 3.4 Proposition 2 (Idealized Swap Calibration) vs. ES-Consistent Heuristic `SC-BMGA`

To show where conditional-independence calibration [18, 19] fails on real LLMs, consider an **idealized** model where every contested pair is discriminable ($\theta(g) = 1$), forward and reverse passes make conditionally independent symmetric errors with gap-invariant single-pass accuracy $q \in (0.5, 1)$ (so $\rho_1 = \rho_2 = \rho_{\mathcal{D}} = q^2 + (1-q)^2 \in (0.5, 1)$, $\pi_{\mathrm{sw}}(g) = \pi(g)$, and $q_{\mathrm{agree}} = q^2 / \rho_{\mathcal{D}} \in (0.5, 1)$), and pass errors are independent of $g$ given $Y$.

**Proposition 2 (Idealized Criterion for the Deployed Swap-Agreement Policy).** *Under the idealized model above with $q \in (0.5, 1)$ (ensuring $\rho_{\mathcal{D}} > 0$ and $2q_{\mathrm{agree}} - 1 > 0$), single-pass accuracy satisfies $q = \frac{1}{2}(1 + \sqrt{2\rho_{\mathcal{D}} - 1})$, swap-agreed accuracy satisfies $q_{\mathrm{agree}} = q^2 / \rho_{\mathcal{D}}$, and observable swap-consistent majority agreement satisfies*

$$
A_{\mathrm{sw}}(g) = \frac{\pi(g)q^2 + (1-\pi(g))(1-q)^2}{q^2 + (1-q)^2} = (1 - q_{\mathrm{agree}}) + (2 q_{\mathrm{agree}} - 1)\,\pi(g).
$$

*Consequently, under these ideal assumptions (with $\theta(g) = 1$ and $2q_{\mathrm{agree}} - 1 > 0$), $\Delta\mathrm{Acc}_{\mathrm{deploy}}(g) > 0$ (i.e., $\pi(g) < q_{\mathrm{agree}}$) holds **if and only if***

$$
A_{\mathrm{sw}}(g) < q_{\mathrm{agree}}^2 + (1 - q_{\mathrm{agree}})^2.
$$

*Proof.* Dividing $P(V{=}C_1 \mid g) = \pi(g)q^2 + (1-\pi(g))(1-q)^2$ by $\rho_{\mathcal{D}} = q^2 + (1-q)^2 > 0$ gives $A_{\mathrm{sw}}(g) = (1 - q_{\mathrm{agree}}) + (2q_{\mathrm{agree}} - 1)\pi(g)$. Because $q \in (0.5, 1)$ implies $q_{\mathrm{agree}} > 0.5$ and hence $2q_{\mathrm{agree}} - 1 > 0$, multiplying $\pi(g) < q_{\mathrm{agree}}$ by $(2q_{\mathrm{agree}} - 1)$ and adding $(1 - q_{\mathrm{agree}})$ yields $A_{\mathrm{sw}}(g) < (1 - q_{\mathrm{agree}}) + (2q_{\mathrm{agree}} - 1)q_{\mathrm{agree}} = q_{\mathrm{agree}}^2 + (1 - q_{\mathrm{agree}})^2$ identically. $\blacksquare$

**Conservative heuristic `SC-BMGA` and ES-consistent billing:** Because real LLM verifiers violate Proposition 2's assumptions (§5.3), we evaluate `SC-BMGA` strictly as an **empirical conservative heuristic** alongside the idealized plug-in baseline:
- **Idealized Plug-in (`Prop2-Exact`):** Tests $A_{\mathrm{sw,obs}}(g) < \hat{q}_{\mathrm{agree,ind}}^2 + (1-\hat{q}_{\mathrm{agree,ind}})^2$ with auto-shutoff $g^* = -1$ when $\rho_{\mathrm{obs}} < 0.55$.
- **Conservative Heuristic `SC-BMGA (EM-rho)`:** Anchors $\hat{q} = \mathrm{clip}(\rho_{\mathrm{obs}}, 0.501, 0.95)$ (empirical bias $-7.44\text{ pp}$ vs. $q_{\mathrm{agree}}$), maximizes regularized 1D log-likelihood $\ell(\beta) = \sum_i [y_i \log p_1(g_i;\beta) + (1-y_i)\log(1-p_1(g_i;\beta))] - \frac{(\beta-0.8)^2}{2\cdot 1.5^2}$ over unlabeled swap-consistent $(g_i, y_i = \mathbb{I}[V_i{=}C_1])$ with $p_1(g;\beta) = (1-\hat{q}) + (2\hat{q}-1)\sigma(\beta g)$, and sets $\hat{g}^* = \min(2, \max(0, \lfloor \hat{\beta}^{-1}\log\frac{\hat{q}}{1-\hat{q}}\rfloor))$ (or $\hat{g}^* = -1$ when $\rho_{\mathrm{obs}} < 0.55$).
- **ES-Consistent Batch vs. Full-Pool Batch vs. Strictly Causal Online:** Because early-stopped items (`es_unanimous=1` at $K_0 = 4$) never expand to $K = 8$ and never invoke the verifier, our primary **ES-Consistent Batch** estimator fits strictly on `es_unanimous=0` contested items and bills every calibration call in `FullCalTok`. We contrast it with **No-ES Full-Pool Batch** (fitting on all $K = 8$ contested pools, including `206` pool–item records unanimous at $K_0 = 4$ yet contested at $K = 8$, which requires generating all $K = 8$ pools and verifying every contested pair) and **Strictly Causal Online (`SC-BMGA-Online`)**, which probes $g \le 2$ (committing at $g \le 1$) during a burn-in of $20$ non-early-stopped contested items and updates $\hat{g}_t^*$ strictly from past observations at every contested item (`update_every=1`), billing all burn-in and triggered calls.

---

## 4. Experimental Specification, Dataset Provenance, and Scope Delimitation

**Dataset sources, deterministic splits, and excluded coding audit (`src/prepare_data.py`, `data/split_manifest.json`, `data/gpqa_task_choice_map.csv`).** All splits are generated deterministically (`SEED = 20261221`; SHA-256 digests of all five NLP split JSONLs are recorded in `data/split_manifest.json`):
- **`MATH-500`** ($500$ problems from public `HuggingFaceH4/MATH-500` [30, 34]): level-stratified into $100$ dev / $400$ locked test (`seed = 20261221`).
- **`MuSiQue`** (answerable dev split `musique_ans_dev.jsonl` [35], deduplicated by normalized question): hop-stratified into $100$ dev / $400$ locked test (`seed = 20261222`), with numbered candidate paragraphs included in prompt context.
- **`GPQA-Diamond`** ($198$ items, zero dev exposure, from `gpqa_diamond.parquet` [36] with embedded `A`–`D` options): cryptographic SHA-256 digests of every question stem and each `A`/`B`/`C`/`D` option mapping (plus gold letter) are bundled in `data/gpqa_task_choice_map.csv` without exposing gated test text.
- **Third-family generalization (`Mistral-7B-Instruct-v0.3`, `src/run_mistral_generalization.py`):** Re-evaluates all $198$ `GPQA-Diamond` items and the first $200$ `MATH-500` locked-test items ($398$ instances; $1{,}396$ total task–model evaluation instances across $N = 998$ distinct tasks).
- **Explicit scope delimitation (exclusion of preliminary coding probe pipeline):** An earlier draft also tested a $124$-task coding slice clustered via LLM-generated docstring behavioral probes (`PROBE_INPUTS`). Auditing that pipeline revealed three structural defects: (i) syntactically invalid probe assignments on $8$ tasks and positional-arity mismatches under tuple-only unpacking on $12$ additional tasks forced $20/124$ tasks into artificial unanimity (`__EMPTY__` or identical `ERR:TypeError` signatures) across both pools; (ii) the local test-string endpoint could not be independently mapped to official EvalPlus base-plus tolerances from the supplement alone; and (iii) probe-generation tokens were omitted from baseline token accounting. Rather than folding invalid-harness unanimity or unverified test endpoints into aggregate claims, we removed the coding component completely and restrict all conclusions in this study to the three deterministically clustered reasoning and QA benchmarks above, which require zero LLM-generated probes and zero unbilled preprocessing. (`src/prepare_data.py` is retained verbatim as our original preprocessing script; its optional coding loader is unused here.)

**Models, decoding configurations, and baseline specifications (`src/llm_engine.py`, `src/run_locked_test.py`, `src/run_dev_v2.py`, `src/mad_and_atomic.py`).** All models run locally in BF16 SDPA on `1× NVIDIA RTX PRO 6000 96 GB` (`Qwen/Qwen3-8B` with `enable_thinking=False` for main pools and main judges, `meta-llama/Llama-3.1-8B-Instruct`, `mistralai/Mistral-7B-Instruct-v0.3`):
- *Solver candidate pools ($K = 8$):* `temperature = 0.7`, `top_p = 0.9`, seeds `base_seed + 17*s` for $s \in \{0..7\}$ (`base_seed = 1000` `Qwen3`, `2000` `Llama-3.1`, `5000` `Mistral-7B`); `max_new_tokens = 1536` (`MATH-500`, `GPQA-Diamond`) and `512` (`MuSiQue`).
- *Pairwise judges (`Sighted`, `AR-Blind`) and pointwise `Iso-Audit`:* CoT-then-Logit with greedy rationale (`temperature = 0.0`, `seed = 123`, `max_new_tokens = 320`), `strip_final_verdict_line`, and exact next-token log-odds at `\nVerdict: ` over `("A", " A")` vs. `("B", " B")` (or `VALID` vs. `INVALID` for `Iso-Audit`, overriding iff $m_{\mathrm{C2}} - m_{\mathrm{C1}} > 0$). `Panel4` averages antisymmetric margins $S_q, S_\ell$ of `Qwen3` and `Llama-3.1` and overrides iff both $S_q > 0$ and $S_\ell > 0$.
- *`MAD-2R` (`src/mad_and_atomic.py`):* $4$ agents ($2$ `Qwen3` $+ 2$ `Llama-3.1`) start from their first two Round-1 draws (`q0, q1, l0, l1`), read all $3$ peer responses (capped at $1{,}800$ chars), generate a Round-2 revision (`temperature = 0.7`, `top_p = 0.9`, `max_new_tokens = 1024` on `MATH`/`GPQA`, `512` on `MuSiQue`, seeds `3100+ag`/`4100+ag`), and vote by majority across the $4$ Round-2 outputs.
- *`Blind-Atomic` (`MARCH`-style no-external-doc adaptation, `src/mad_and_atomic.py`):* `Qwen3-8B` decomposes each top-two candidate into $3$–$5$ intermediate claims without final conclusions (`temperature = 0.0`, `max_new_tokens = 224`, `seed = 77`), verifies each claim blind to the candidate against only the question (`temperature = 0.0`, `max_new_tokens = 256`, `seed = 78`), and overrides $C_1$ iff $\text{VALID}/(\text{VALID}+\text{INVALID})$ is strictly higher for $C_2$.
- *Long-CoT (`Thinking=ON`):* `Qwen3-8B` with `enable_thinking=True`, `max_new_tokens = 1280`, `temperature = 0.6`, `top_p = 0.95`, appending `\n</think>\n\n` if truncated before `\nVerdict: ` log-odds, using pass-specific seeds **`3001`–`3004`** in `src/exp_r2_thinking_verifier.py` (`ar_blind_fwd=3001`, `ar_blind_rev=3002`, `sighted_fwd=3003`, `sighted_rev=3004`) and **`4001`–`4004`** in `src/exp_r4_matched_redaction_control.py` (`matched_minimal_ar_fwd=4001`, `matched_minimal_ar_rev=4002`, `matched_sighted_fwd=4003`, `matched_sighted_rev=4004`).
- *Resource accounting and inference:* Output tokens count every solver and verifier token actually generated. Timing columns report **amortized batched GPU time per query** (`batch_duration / batch_size` summed across sequential stages)—measuring batched throughput rather than single-request latency. Paired binary comparisons use exact two-sided McNemar tests [37]; multi-slice and multi-pass intervals use task-clustered bootstrap resampling over the $998$ distinct tasks (and item-clustered two-sided permutation tests where passes are paired per item).

---

## 5. Results and Supporting Evidence

### 5.1 Proposition 1 Audit: Selection Asymmetry, Descriptive Accounting, and Out-of-Sample Uncertainty

![Deployed-policy validation: GPQA-Diamond Homo-Q8 vs Het-8 regime switch and Proposition 1 across 134 deployed cells with in-sample and 5-fold out-of-sample statistics](supplement/fig2_theorem1_validation.png)

Pooling all $24$ main `(benchmark, pool, judge, interface)` slices ($5{,}404$ contested slice–item records) tests gap-invariance of $q_{\mathrm{agree}}(g)$ and Proposition 1's selection-symmetry assumption $\rho_1(g) = \rho_2(g)$ (**Table 2**):

| Vote Gap Bin | $n_{\mathrm{cont}}$ | $\theta(g)$ | Both-Wrong / Right | $\pi(g)$ | $\pi_{\mathrm{sw}}(g)$ | $\rho_1(g)$ vs. $\rho_2(g)$ | $q_1(g)$ / $q_2(g)$ | $q_{\mathrm{agree}}(g)$ | $p_{22}(g)$ / $p_{12}(g)$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $g = 0$ (tie) | 924 | 31.2% | 67.5% / 1.3% | 51.4% | **52.2%** | 56.8% vs. 55.0% | 41.7% / 67.5% | **54.0%** | 37.1% / 33.1% |
| $g = 1$ | 984 | 43.9% | 55.3% / 0.8% | 69.4% | **73.3%** | 63.0% vs. 52.3% | 61.9% / 49.3% | **58.5%** | 25.8% / 24.0% |
| $g = 2$ | 984 | 61.8% | 36.6% / 1.6% | 75.7% | **78.8%** | 64.6% vs. 54.1% | 72.7% / 56.2% | **69.2%** | 30.4% / 17.6% |
| $g = 3$ | 660 | 70.3% | 29.1% / 0.6% | 86.2% | **88.0%** | 71.2% vs. 60.9% | 81.8% / 51.3% | **78.1%** | 31.2% / 13.0% |
| $g \ge 4$ | 1,852 | 73.7% | 24.8% / 1.5% | 87.7% | **89.5%** | 68.0% vs. 56.5% | 82.8% / 51.6% | **79.5%** | 29.2% / 11.7% |

*Table 2: Gap-conditioned deployed-policy quantities across all 24 main slices (`reproduce_all_tables.py`). Maximum exact algebraic discrepancy against Proposition 1 is $2.30 \times 10^{-17}$.*

1. **Selection asymmetry ($\rho_1 > \rho_2$) and gap-dependent $q_{\mathrm{agree}}(g)$:** At every $g \ge 1$, swap-consistency is **$+10.3$ to $+11.5\text{ pp}$ higher** when plurality $C_1$ is correct than when minority $C_2$ is correct, shifting $\pi_{\mathrm{sw}}(g)$ above unconditional $\pi(g)$ by $+1.8$ to $+3.9\text{ pp}$ (`73.3%` vs. `69.4%` at $g=1$; `78.8%` vs. `75.7%` at $g=2$). Simultaneously, $q_{\mathrm{agree}}(g)$ climbs $+25.5\text{ pp}$ (`54.0% → 79.5%`) as $q_1(g)$ rises (`41.7% → 82.8%`) while $q_2(g)$ stays near $49.3\%$–$56.2\%$ for $g \ge 1$. Because $\pi_{\mathrm{sw}}(g)$ climbs steeper (`52.2% → 89.5%`), $q_{\mathrm{agree}}(g) < \pi_{\mathrm{sw}}(g)$ holds in aggregate at every $g \ge 1$.
2. **In-sample accounting vs. leakage-free 5-fold CV with paired task-grouped uncertainty:** Across $134$ locked cells ($n_{\mathrm{disc}} \ge 5$, **Figure 2C**), we separate descriptive accounting from out-of-sample forecasting:
   - *In-sample descriptive accounting ($134$ cells, $500\times$ task-cluster CIs):* Exact agreement-conditioned $\theta\rho_{\mathcal{D}}(q_{\mathrm{agree}}(g) - \pi_{\mathrm{sw}}(g))$ matches observed $\Delta\mathrm{Acc}_{\mathrm{deploy}}(g)$ identically ($\rho = \mathbf{1.000}$); substituting unconditional $\pi(g)$ drops $\rho$ to $\mathbf{0.896}$ (CI $[0.836, 0.930]$), directly quantifying the $\rho_1 \neq \rho_2$ selection residual; pooling $q_{\mathrm{agree}}$ across gaps gives $\rho = \mathbf{0.610}$ (CI $[0.442, 0.711]$; danger-zone non-positivity $68/75 = 90.7\%$, safe-zone non-negativity $28/33 = 84.8\%$).
   - *Partially held-out cross-gap sensitivity (NOT leakage-free OOF):* Estimating only $\hat{q}_{\mathrm{agree}}^{(-g)}$ from other gaps $g' \neq g$ while retaining in-sample $(\theta, \rho_{\mathcal{D}}, \pi)$ across all $134$ cells (zero fallback) yields $\rho = 0.482$ (CI $[0.272, 0.587]$; danger-zone $66/74 = 89.2\%$).
   - *Leakage-free 5-fold item-grouped CV (`Table 2b`, ALL parameters estimated strictly on the 4 training folds):* Because held-out cells across pools, judges, and interfaces share tasks, we evaluate **two** explicit eligibility rules and propagate both training-fold fitting and held-out evaluation uncertainty via **$200\times$ task-grouped bootstrap CIs** over the $998$ distinct tasks: (a) **Primary non-outcome-conditioned eligibility** (`n_tr_disc >= 5`, `n_te_cont >= 1`; **$N = 648$** fold-cells, zero test-outcome filtering), and (b) **Outcome-conditioned sensitivity** (`n_te_disc >= 3`; **$N = 447$** fold-cells, explicitly excluding `201` fold-cells with $< 3$ held-out discriminable pairs).

| 5-Fold OOF Screen / Metric (`reproduce_all_tables.py`) | Eligibility: Unconditional ($N = 648$, Zero Outcome Filter) | Eligibility: Conditional ($n_{\mathrm{te,disc}} \ge 3$; $N = 447$, Excl. $201$) |
|---|---|---|
| **Continuous Spearman $\rho$** (`Prop. 1 Pooled-q` / `Gap-spec` / `Gap-only`) | `0.210` (CI `[+0.001, +0.241]`) / `0.152` / `0.140` | `0.218` (CI `[-0.040, +0.253]`) / `0.158` / `0.127` |
| &nbsp;&nbsp;Paired $\Delta\rho$ (`Prop. 1 − Gap-only`, $200\times$ task-boot 95% CI) | **`+0.070`** (**CI `[-0.119, +0.120]`**) | **`+0.091`** (**CI `[-0.108, +0.159]`**) |
| **AUROC Ben. vs. Harm.** (`Prop. 1` vs. `Gap-only`; paired $\Delta$, 95% CI) | `0.669` vs. `0.607` ($N{=}337$); **`+0.062`** (**CI `[-0.095, +0.109]`**) | `0.672` vs. `0.606` ($N{=}275$); **`+0.066`** (**CI `[-0.112, +0.129]`**) |
| **AUROC Harm. vs. Non-Harm.** (`Prop. 1` vs. `Gap-only`; paired $\Delta$, 95% CI) | `0.631` vs. `0.604` ($N{=}648$); **`+0.027`** (**CI `[-0.071, +0.057]`**) | `0.645` vs. `0.591` ($N{=}447$); **`+0.054`** (**CI `[-0.058, +0.088]`**) |
| All eligible fold-cells (base rate: `Harm / Neut / Ben \| Non-Pos \| Mean`) | `231 / 311 / 106 \| 542/648 (83.6%) \| -2.95 pp` | `190 / 172 / 85 \| 362/447 (81.0%) \| -3.41 pp` |
| Gap-only $g \ge 1$ (`533` / `388` cov.) | `209 / 246 / 78 \| 455/533 (85.4%) \| -4.28 pp` | `173 / 150 / 65 \| 323/388 (83.2%) \| -4.38 pp` |
| Gap-only $g \ge 2$ (`398` / `294` matched cov.) | `158 / 182 / 58 \| 340/398 (85.4%) \| -3.89 pp` | `135 / 109 / 50 \| 244/294 (83.0%) \| -3.90 pp` |
| Gap-only $g \ge 3$ (`264` / `198` cov.) | `109 / 119 / 36 \| 228/264 (86.4%) \| -4.11 pp` | `98 / 69 / 31 \| 167/198 (84.3%) \| -4.63 pp` |
| **Prop. 1 OOF Danger** ($\hat{\pi}_{\mathrm{tr}} > \hat{q}_{\mathrm{tr}} + 0.05$; `358` / `256` cov.) | **`153 / 158 / 47 \| 311/358 (86.9%) \| -4.94 pp`** | **`128 / 89 / 39 \| 217/256 (84.8%) \| -4.96 pp`** |
| **Prop. 1 OOF Safe** ($\hat{q}_{\mathrm{tr}} > \hat{\pi}_{\mathrm{tr}} + 0.05$; `142` / `83` cov.) | `32 / 75 / 35 \| 107/142 (75.4%) \| +1.48 pp` | `21 / 33 / 29 \| 54/83 (65.1%) \| +1.91 pp` |
| Gap-only $g = 0$ ties (`115` / `59` cov.) | `22 / 65 / 28 \| 87/115 (75.7%) \| +3.23 pp` | `17 / 22 / 20 \| 39/59 (66.1%) \| +2.91 pp` |

*Table 2b: Leakage-free 5-fold item-grouped CV under both non-outcome-conditioned ($N = 648$) and outcome-conditioned ($n_{\mathrm{te,disc}} \ge 3$, $N = 447$) eligibility, with $200\times$ task-grouped bootstrap 95% CIs propagating both fitting and held-out uncertainty.*

   Table 2b enforces an appropriately cautious forecasting conclusion: although Proposition 1 point estimates exceed gap-only screening on every metric (`0.669` vs. `0.607` AUROC and `86.9%` vs. `85.4%` non-positivity under unconditional eligibility, capturing `-4.94` vs. `-3.89 pp` mean loss), **every paired task-grouped 95% CI against gap-only screening straddles zero** (`[-0.095, +0.109]`, `[-0.071, +0.057]`, `[-0.119, +0.120]`). These therefore represent **observed point differences on these folds rather than statistically established forecasting gains over simple vote-gap screening**.
3. **Cross-family decorrelation and `GPQA-Diamond` regime switch (Figure 2a–b):** Mixing `Qwen3-8B` and `Llama-3.1-8B` reduces wrong-answer collision $R_{\mathrm{coll}}$ by $1.33\times$–$3.33\times$ (`MATH-500`: $0.486 \to 0.146$; `MuSiQue`: $0.418 \to 0.192$; `GPQA-Diamond`: $0.646 \to 0.487$). On `GPQA Homo-Q8`, `AR-Blind` has $q_{\mathrm{agree}} = 55.4\% < \pi(1) = 78.6\%$ and unconditional verification drops $-4.55\text{ pp}$; on `GPQA Het-8`, $q_{\mathrm{agree}}$ rises to $76.4\%$ while $\pi(g \le 2) \le 68.0\%$, yielding $+12$ net rescues at $g \le 2$ (`+4, +3, +5`) and $0$ net flips at $g \ge 3$.

### 5.2 Gate-0 Development Screening and Symmetric 3-Benchmark Locked Performance

On our Gate-0 two-domain development set ($N = 200$: $100$ `MATH-dev` $+ 100$ `MuSiQue-dev`), LLM-rewritten witness extraction (`CB-DWA`) scored $51.50\%$ vs. `Het-Maj@8` $56.50\%$ ($-5.00\text{ pp}$, $3\text{W}/13\text{L}$, McNemar $p = 0.021$) and vs. `Sighted` $58.00\%$ ($-6.50\text{ pp}$, $p = 0.007$) due to attribution swaps and refusal distortion during rewriting. This motivated deterministic redaction (`AR-Blind`) in our symmetric 3-benchmark locked suite (**Table 3**, **Figure 3**, zero missing cells across all 13 methods).

![Accuracy-token Pareto frontier on 3-benchmark Het-8 and OOD GPQA-Diamond, plus 2x2 factorial interaction between gating/early-stopping and adjudication](supplement/fig3_pareto_and_synergy.png)

| Method (`Het-8` Pool, $N = 998$ Distinct Items, Primary `Qwen3-8B` Judge) | GPQA (198) | MATH (400) | MuSiQ (400) | 3-Bench Macro | Avg Out Tok | Amort. GPU (s) |
|---|---:|---:|---:|---:|---:|---:|
| `Het-Maj@8` | 45.45% | 80.00% | 45.50% | 56.98% | 4,296 | 8.70 |
| `ES-Maj@4->8` | 44.44% | 80.00% | 45.50% | 56.65% | 3,738 | 7.60 |
| `Het-Maj@16` ($2\times$ sampling) | 48.48% | 80.00% | 44.25% | 57.58% | 8,567 | 17.32 |
| `MAD-2R` (4-agent, 2 rounds) | 41.41% | 76.00% | 42.25% | 53.22% | 4,184 | 11.54 |
| `Blind-Atomic` (MARCH-style, Uncond) | 44.95% | 71.50% | 38.25% | 51.57% | 4,791 | 9.82 |
| `Iso-Audit` (Pointwise, Uncond) | 51.01% | 74.00% | 35.25% | 53.42% | 4,471 | 9.61 |
| `Sighted Judge` (Uncond) | 47.98% | 78.25% | 40.25% | 55.49% | 4,507 | 9.93 |
| `AR-Blind Judge` (Uncond) | **51.52%** | 77.25% | 42.75% | 57.17% | 4,456 | 9.77 |
| `BMGA-AR-Blind` (Fixed $g \le 1$, no ES) | 48.99% | 79.75% | 44.75% | **57.83%** | 4,353 | 9.11 |
| `BMGA-ES AR-Blind` (Fixed $g \le 1$) | 47.98% | 79.75% | 44.75% | 57.49% | 3,790 | 7.98 |
| `BMGA-Bayes AR-Blind` ($g \le 2, S > 0.5 + g$) | 50.51% | 79.50% | 43.25% | 57.75% | 3,821 | 8.19 |
| `SC-BMGA-Online (EM-rho, 50 perms, 0 labels)` | 48.32% | 79.98% | 44.95% | 57.75% | 3,784 | 7.92 |
| `SC-BMGA-Batch (ES-consistent, post / full cal)` | 47.98% | **80.00%** | 45.00% | 57.66% | 3,772 / 3,875 | 7.85 / 8.54 |

*Table 3: Complete symmetric 3-benchmark `Het-8` summary ($N = 998$, zero missing cells; recomputed from `data/per_item_locked_main.csv` via `reproduce_all_tables.py`).*

Key controls (**Figures 3–4**, all recomputed in `reproduce_all_tables.py`):
- **Pooled McNemar tests (`BMGA-ES AR-Blind` vs. baselines on `Het-8`, $N = 998$):** $+6.51\text{ pp}$ vs. `Blind-Atomic` ($100\text{W}/35\text{L}$, $p = 1.94 \times 10^{-8}$), $+5.51\text{ pp}$ vs. `Iso-Audit` ($94\text{W}/39\text{L}$, $p = 2.06 \times 10^{-6}$), $+3.81\text{ pp}$ vs. `MAD-2R` ($80\text{W}/42\text{L}$, $p = 7.41 \times 10^{-4}$), and $+2.40\text{ pp}$ vs. `Sighted Uncond` ($46\text{W}/22\text{L}$, $p = 0.0049$); $+1.10\text{ pp}$ vs. `AR-Blind Uncond` ($33\text{W}/22\text{L}$, $p = 0.177$) and $+0.30\text{ pp}$ vs. `ES-Maj` ($20\text{W}/17\text{L}$, $p = 0.743$) are statistically indistinguishable at $N = 998$, while `BMGA-ES AR-Blind` uses $55.8\%$ fewer tokens and $2.17\times$ lower amortized GPU time than `Het-Maj@16`.
- **2×2 Factorial Module Interaction (Figure 3c):** Letting $S_{00} = \text{Maj@8}$, $S_{10} = \text{Uncond}$, $S_{01} = \text{ES-Maj}$, and $S_{11} = \text{BMGA-ES}$, the interaction $I = S_{11} - S_{10} - S_{01} + S_{00}$ is strictly positive on all five slices (`+0.50` to `+4.00 pp`), confirming that early stopping and margin gating specifically recover high-gap adjudication errors.
- **Prior-coupled AUROC & 51-error taxonomy (Figure 4):** Coupling $S \to S - 1.5g$ improves discriminable-pair AUROC on $23/24$ ($95.8\%$) configurations. Across all $51$ `Het-8 Sighted Uncond` $R \to W$ regressions (`data/error_taxonomy_nlp3.jsonl`), $33/51$ ($64.7\%$) occur at $g \ge 2$ and are blocked by margin gating, while $22/51$ ($43.1\%$) are prevented by `AR-Blind` (plus $16$ `AR-Blind`-only $W \to R$ rescues).
- **Cross-judge (`Llama-3.1-8B`), `Panel4`, and `Homo-Q8`:** On `Llama-3.1` (`Het-8`), `AR-Blind Uncond` ($55.41\%$) beats `Sighted Uncond` ($52.56\%$) by $+2.85\text{ pp}$; 4-call `Panel4` sits near `Het-Maj@8` ($-0.23\text{ pp}$ `Sighted`, $+0.35\text{ pp}$ `AR-Blind`). On `Homo-Q8`, `ES-Maj` ($59.01\%$) matches `BMGA-ES Sighted` ($58.76\%$), whereas fixed `BMGA-ES AR-Blind` drops to $57.58\%$ ($p = 0.0213$ vs. `ES-Maj`), motivating adaptive calibration below.

![Prior-coupled AUROC gains across 23/24 test configs, Gate-0 CB-DWA vs AR-Blind, and 51-error taxonomy](supplement/fig4_interfaces_and_taxonomy.png)

### 5.3 Label-Free Calibration Audit: Idealized Violations, ES-Consistent Billing, and End-to-End Uncertainty

Across all $27$ eligible slices ($n_{\mathrm{disc,sw}} \ge 5$; $5{,}962$ pooled contested slice–items spanning `Qwen3`, `Llama-3.1`, and `Mistral-7B`), offline auditing isolates two structural breakdowns of Proposition 2:
1. **Non-discriminable contamination ($1 - \theta$):** Across the $27$ slices, non-discriminable pairs average **$41.1\%$ unweighted slice-macro** (range $24.7\%$–$80.8\%$: $40.1\%$ both-wrong, $1.0\%$ both-right) and **$2{,}584/5{,}962$ ($43.3\%$) in pooled counts** ($2{,}516/5{,}962 = 42.2\%$ both-wrong; $68/5{,}962 = 1.1\%$ both-right from valid gold aliases or equivalent surface forms on `MuSiQue`/`MATH-500`). This shifts $\rho_{\mathrm{obs}} - \rho_{\mathcal{D}}$ by $-0.78\text{ pp}$ ($\mathrm{MAE} = 2.27\text{ pp}$) and $A_{\mathrm{sw,obs}} - A_{\mathrm{sw},\mathcal{D}}$ by $-2.84\text{ pp}$ ($\mathrm{MAE} = 3.90\text{ pp}$).
2. **Correlated-pass overestimation vs. conservative $\rho_{\mathrm{obs}}$ proxy:** Shared semantic mistakes across swapped passes cause idealized $\hat{q}_{\mathrm{agree,ind}} = \hat{q}_{\mathrm{single,inv}}^2 / \rho_{\mathrm{obs}}$ to **overestimate true $q_{\mathrm{agree}}$ by $+14.56\text{ pp}$** ($\mathrm{MAE} = 15.69\text{ pp}$) and $\hat{q}_{\mathrm{single,inv}}$ to **overestimate measured single-pass accuracy $q_{\mathrm{single,true}}$ by $+8.84\text{ pp}$** ($\mathrm{MAE} = 9.43\text{ pp}$). By contrast, raw $\rho_{\mathrm{obs}}$ tracks $q_{\mathrm{agree}}$ monotonically (Spearman $r = \mathbf{0.751}$, **Figure 5A**) with a conservative **$-7.44\text{ pp}$ bias** ($\mathrm{MAE} = 9.35\text{ pp}$).

**Honest ES-consistent vs. full-pool batch and online comparison (`Table 4`):** Across the $24$ main slices, `206` pool–item records are unanimous at $K_0 = 4$ (`es_unanimous=1`) yet contested at $K = 8$. Excluding these `206` records cleanly from ES-consistent Batch fitting causes zero threshold shifts relative to full-pool fitting (`58.15%` macro for both), while reducing fully billed calibration cost from `4,557` tokens (No-ES Full-Pool) to **`3,690` tokens** (ES-consistent Batch; `3,536` post-cal).

| Policy (8-Suite 3-Bench Macro: `{Het-8, Homo-Q8} × {Qwen3, Llama-3.1} × {AR-Blind, Sighted}`) | Full 8-Suite Macro | Common Held-Out ($m=20$, 50-split SD) | Common Held-Out ($m=40$, 50-split SD) | Post-Cal / Honest Full-Cal Tok |
|---|---:|---:|---:|---:|
| `Maj@8` | 58.04% | 58.05 ± 0.14% | 58.10 ± 0.19% | 4,349 / 4,349 |
| `ES-Maj@4->8` | 57.83% | 57.84 ± 0.15% | 57.89 ± 0.18% | 3,515 / 3,515 |
| `Unconditional Verifier` | 55.95% | — | — | 4,557 / 4,557 |
| `Fixed BMGA-ES (g<=1)` | 57.62% | 57.63 ± 0.14% | 57.69 ± 0.19% | 3,582 / 3,582 |
| `Few-Shot Cal-BMGA` ($m$ gold labels/bench) | — | 57.94 ± 0.22% | 58.08 ± 0.24% | 3,530–3,535 |
| `Batch Prop2-Exact` (ES-consistent, 0 labels) | 57.72% | — | — | 3,582 / **3,690** |
| `Batch SC-BMGA (EM-rho)` (ES-consistent, 0 labels) | **58.15%** | — | — | 3,536 / **3,690** |
| `Batch SC-BMGA (EM-rho)` (No-ES Full-Pool, 0 labels) | 58.15% | — | — | 3,536 / **4,557** |
| `Online Prop2-Exact` (`update_every=1`, 0 labels) | 57.83% | 57.86 ± 0.21% | 57.92 ± 0.24% | **3,561** (incl. burn-in) |
| **`SC-BMGA-Online (EM-rho)` (`update_every=1`, 0 labels)** | **57.94%** | **57.95 ± 0.19%** | **58.01 ± 0.20%** | **3,551** (incl. burn-in) |
| `Oracle-Gap*` (hindsight upper bound, $g \in \{-1..2\}$) | 58.63% | — | — | 3,544 / 3,544 |

*Table 4: Honest ES-consistent batch, no-ES full-pool batch, and strictly causal online (`update_every=1`, 50 stream orders) comparison across all 8 suites (`reproduce_all_tables.py`). `±` in held-out columns denotes 50-split SD, distinct from the end-to-end population bootstrap CIs below.*

**End-to-end adaptive cluster+order bootstrap ($B = 200$ replicates over $N = 998$ distinct tasks):** Resampling distinct tasks jointly across all $8$ suites, shuffling each stream, and rerunning `SC-BMGA-Online` from scratch inside every replicate confirms:
- **vs. `Unconditional Verifier`:** Clearly positive under both estimands: **$+1.98\text{ pp}$** 8-suite macro (95% CI **$[+1.08, +2.87]$**), **$+2.27\text{ pp}$** pooled-item (CI **$[+1.56, +3.00]$**), and **$+1.81\text{ pp}$** on `Het-8` (CI **$[+0.38, +3.34]$**).
- **vs. `Fixed BMGA-ES (g<=1)`:** Small directional improvement whose end-to-end CI straddles zero: **$+0.31\text{ pp}$** macro (CI **$[-0.12, +0.65]$**) and **$+0.32\text{ pp}$** pooled-item (CI **$[-0.05, +0.63]$**), winning $7/8$ suites (largest gain $+0.85\text{ pp}$ on `homo_q8:qwen3:ar_blind`) and cutting worst-suite regret vs. `Maj@8` from $-1.51\text{ pp}$ to $-0.67\text{ pp}$.
- **vs. `ES-Maj@4->8` and `Mistral-7B` shutoff:** No established overall advantage over `ES-Maj` (**$+0.11\text{ pp}$** macro, CI **$[-0.33, +0.57]$**; **$-0.01\text{ pp}$** pooled-item, CI **$[-0.36, +0.33]$**), matching `Few-Shot` on identical held-out splits with zero labels, while automatically shutting off ($g^* = -1$) on all four near-chance `Mistral-7B` slices (`ES` $\rho_{\mathrm{obs}} \in [21.9\%, 53.1\%]$).

### 5.4 Paired Long-CoT Verifier Contrasts (`Thinking=ON` vs. `OFF`) and Exploratory Closure Gating

Holding locked pools invariant across three `Qwen3-8B` slices (`GPQA Het-8`, `GPQA Homo-Q8`, `MATH-500 Het-8`; $2{,}456$ calls at $1{,}280$-token budget, pass seeds `3001`–`3004`), **Table 5** and **Figure 5C** evaluate the causal effect of enabling thinking mode via the **direct paired `Thinking=ON` vs. `Thinking=OFF` contrast** on identical pools and interfaces—explicitly separated from system-level comparisons against `Maj@8`—alongside an **exploratory, post-hoc Closure-Gated Adjudication rule (`CG-Uncond`: override $C_1$ iff swap-consistent AND both passes close `</think>`)** reported under both override denominators (all-override correct-output precision vs. correctness-changing rescue fraction).

![Unlabeled swap consistency vs deployed verifier accuracy q_agree, 8-suite ES-consistent SC-BMGA, and paired Thinking=OFF vs Thinking=ON plus exploratory closure gating](supplement/fig5_sc_bmga_and_thinking.png)

| Locked Slice (Invariant Pool) | Interface | `</think>` Closed (Tok) | $\rho_{\mathrm{obs}}$ (OFF→ON) | $q_{\mathrm{agree}}$ (`OFF→ON` / `BothCl`) | `Maj@8` | `OFF` → `ON` | **Paired `ON − OFF`** (`95% CI`, `W/L`, McNemar $p$) | `ON − Maj@8` (`W/L`, $p$) | `CG-Uncond` (All-Ovt / Changing) | ES-Batch `SC-BMGA` (post / full tok) |
|---|---|---:|---:|---:|---:|---:|---|---|---|---:|
| **`GPQA` `Het-8`** ($198$) | `Sighted` | **42.5%** (1,038) | 59.2%→52.5% | 70.8%→74.2% / 89.3% | 45.45% | 47.98%→48.48% | `+0.51 pp` (`[-4.55, +5.05]`, `12W/11L`, $p{=}1.00$) | `+3.03 pp` (`16W/10L`, $p{=}0.327$) | 47.98% (`8/16`, `5` BW; `8/11`) | 46.97% ($g{=}0$; 5,475/6,848) |
| | `AR-Blind` | **60.9%** (893) | 73.7%→75.4% | 76.4%→79.8% / 92.0% | 45.45% | 51.52%→**54.04%** | `+2.53 pp` (`[-1.52, +6.57]`, `11W/6L`, $p{=}0.332$) | `+8.59 pp` (`25W/8L`, $p{=}0.0046$) | **54.04%** (`18/29`, `10` BW; `18/19`, $p{=}7.6{\times}10^{-5}$) | 49.49% ($g{=}1$; 5,747/6,629) |
| **`GPQA` `Homo-Q8`** ($198$) | `Sighted` | **37.8%** (1,110) | 53.7%→46.9% | 60.4%→71.2% / 73.7% | 53.03% | 51.52%→54.55% | `+3.03 pp` (`[-1.01, +7.07]`, `12W/6L`, $p{=}0.238$) | `+1.52 pp` (`12W/9L`, $p{=}0.664$) | 53.03% (`2/6`, `2` BW; `2/4`) | 53.03% ($g{=}-1$; 5,201/6,565) |
| | `AR-Blind` | **52.4%** (985) | 54.4%→67.3% | 55.4%→66.2% / 83.3% | 53.03% | 48.48%→52.02% | `+3.54 pp` (`[-0.51, +7.58]`, `12W/5L`, $p{=}0.144$) | `-1.01 pp` (`12W/14L`, $p{=}0.845$) | **54.55%** (`4/11`, `6` BW; `4/5`) | 53.54% ($g{=}0$; 5,327/6,416) |
| **`MATH-500` `Het-8`** ($400$) | `Sighted` | **69.4%** (860) | 80.6%→78.8% | 92.9%→97.0% / 98.8% | 80.00% | 78.25%→81.00% | **`+2.75 pp`** (`[+1.00, +4.75]`, `13W/2L`, **$p{=}0.0074$**) | `+1.00 pp` (`8W/4L`, $p{=}0.388$) | **81.50%** (`6/7`, `1` BW; `6/6`, $p{=}0.031$) | 80.50% ($g{=}0$; 4,345/5,161) |
| | `AR-Blind` | **80.0%** (699) | 82.3%→87.2% | 90.8%→98.0% / 98.9% | 80.00% | 77.25%→**81.25%** | **`+4.00 pp`** (`[+2.25, +6.00]`, `16W/0L`, **$p{=}3.1{\times}10^{-5}$**) | `+1.25 pp` (`8W/3L`, $p{=}0.227$) | **81.25%** (`6/10`, `3` BW; `6/7`) | 80.75% ($g{=}1$; 4,474/4,975) |

*Table 5: Direct paired `Thinking=ON` vs. `Thinking=OFF` contrasts (`2,000x` paired bootstrap 95% CIs and exact two-sided McNemar $p$-values), separately tabulated `ON` vs. `Maj@8` comparisons, and exploratory Closure-Gated Adjudication (`CG-Uncond`) on invariant locked pools (`data/per_item_r2_thinking_614.csv`, recomputed in `reproduce_all_tables.py`). `BW` denotes overrides between two wrong answers.*

1. **Direct paired `Thinking=ON` vs. `Thinking=OFF` contrasts (distinguished from voting comparisons):** Because the candidate pool is held invariant, the direct causal test of enabling `Qwen3-8B` thinking mode is the paired `ON − OFF` contrast for each interface:
   - *Established verifier-strength gain on `MATH-500 Het-8` ($N = 400$):* Enabling thinking mode produces statistically established accuracy gains on both interfaces—**`+4.00 pp`** for `AR-Blind` (`77.25% → 81.25%`, 95% CI `[+2.25, +6.00]`, `16W/0L`, exact two-sided McNemar $p = 3.05 \times 10^{-5}$; $q_{\mathrm{agree}}$ `90.8% → 98.0%`) and **`+2.75 pp`** for `Sighted` (`78.25% → 81.00%`, CI `[+1.00, +4.75]`, `13W/2L`, $p = 0.0074$; $q_{\mathrm{agree}}$ `92.9% → 97.0%`). Separately, neither `ON` arm shows a statistically significant gain over `Het-Maj@8` (`80.00%`; $p = 0.227$ and $p = 0.388$).
   - *Positive but statistically unestablished `ON − OFF` differences on `GPQA-Diamond` ($N = 198$):* Across all four `GPQA-Diamond` slices, enabling thinking mode yields positive accuracy point differences (`+0.51` to `+3.54 pp`) and higher $q_{\mathrm{agree}}$ (`+3.4` to `+10.8 pp`), **but none is statistically established at $N = 198$**: `GPQA Het-8 AR-Blind` moves `51.52% → 54.04%` (**`+2.53 pp`**, CI `[-1.52, +6.57]`, `11W/6L`, $p = 0.332$); `GPQA Het-8 Sighted` moves `+0.51 pp` ($p = 1.000$); `GPQA Homo-Q8 Sighted` moves `+3.03 pp` ($p = 0.238$); and `GPQA Homo-Q8 AR-Blind` moves `+3.54 pp` ($p = 0.144$, still trailing `Maj@8` `53.03%` because $q_{\mathrm{agree}} = 66.2\% < \pi(1) = 78.6\%$). Crucially, the separate system-level contrast of `GPQA Het-8 AR-Blind Thinking=ON` against `Het-Maj@8` (`54.04%` vs. `45.45%`, `+8.59 pp`, `25W/8L`, $p = 0.0046$) reflects the combined effect of `AR-Blind Thinking=OFF`'s pre-existing `+6.06 pp` edge over voting plus the nonsignificant `+2.53 pp` `ON − OFF` increment; likewise, the interface contrast `AR-Blind ON` vs. `Sighted ON` (`+5.56 pp`, `16W/5L`, $p = 0.0266$, at fewer total tokens $7{,}576$ vs. $7{,}840$) contrasts interfaces under thinking mode rather than establishing a thinking-mode scaling effect. We therefore conclude that `Thinking=ON` verifier-strength scaling is established on `MATH-500 Het-8` and remains unestablished on `GPQA-Diamond`.
2. **Exploratory Closure Gating:** Unclosed pairs degrade near chance on `GPQA`, whereas both-closed pairs reach $q_{\mathrm{agree}} = 83.3\%$–$98.9\%$. Requiring both passes to close `</think>` (`CG-Uncond`) yields nonnegative outcomes vs. `Maj@8` on $6/6$ observed slices, with pooled `AR-Blind` precision **$28/50 = 56.0\%$** all-override ($19$ both-wrong) / **$28/31 = 90.3\%$** correctness-changing, and **$44/79 = 55.7\%$** all-override ($27$ both-wrong) / **$44/52 = 84.6\%$** correctness-changing across all $6$ slices. Because `CG` was devised post hoc after inspecting truncation logs and $34.2\%$ of its overrides are both-wrong, prospective validation on unseen models and tasks is required.

### 5.5 Matched-Prompt, Matched-Length Inline-Masking Control (`GPQA Het-8`)

In §5.4, `Full AR-Blind` achieved $+10.6$ to $+18.4\text{ pp}$ higher `</think>` closure and $+1.7$ to $+12.9\text{ pp}$ higher $\rho_{\mathrm{obs}}$ than `Sighted`, but `Full AR-Blind` bundles conclusion-line removal, hedge stripping, a $2{,}800$- vs. $3{,}000$-char cap, and distinct prompt wording. To test whether **inline terminal-answer masking alone** explains those gains (motivated by in-context answer-copy studies on `Qwen3-8B` [38, 39]), we ran a matched control across all $179$ contested `GPQA-Diamond Het-8` items (`Thinking=ON`, pass seeds `4001`–`4004`). Both arms share the **exact same** step-verification prompt, $2{,}800$-char cap, zero dropped lines, and zero hedge removal; `Matched-Minimal-AR` replaces only inline terminal answer spans with `[REDACTED]` (mean absolute difference $7.2$ chars; $1{,}733.6$ vs. $1{,}727.6$ prompt tokens).

| Arm (`GPQA-Diamond Het-8`, `Thinking=ON`, $N = 198$) | Prompt / Truncation / Edits | Prompt Tok | `</think>` Closed | Avg Out Tok | $\rho_{\mathrm{obs}}$ | $q_{\mathrm{agree}}$ (`All` / `BothCl`) | `Uncond` | `CG-Uncond` (`BothCl`, All-Ovt) |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `R2 Sighted` | Solution-compare prompt, 3,000 cap, intact | 1,758.7 | 42.5% | 1,038 | 52.5% | 74.2% / 89.3% | 48.48% | 47.98% ($8\text{W}/3\text{L}$, `8/16`) |
| `R4 Matched-Sighted` | Step-check prompt, 2,800 cap, intact | 1,727.6 | **36.0%** | 1,112 | 52.0% | 81.2% / **90.9%** | 52.02% ($20\text{W}/7\text{L}$) | 47.47% ($5\text{W}/1\text{L}$, `5/7`) |
| `R4 Matched-Minimal-AR` | **Identical** prompt & cap, inline `[REDACTED]` only | 1,733.6 | **29.1%** | 1,141 | 50.8% | 73.1% / **94.4%** | 50.51% ($20\text{W}/10\text{L}$) | 47.47% ($4\text{W}/0\text{L}$, `4/4`) |
| `R2 Full AR-Blind` | Redacted-trace prompt + line/hedge strip, 2,800 cap | 1,716.6 | **60.9%** | **893** | **75.4%** | 79.8% / **92.0%** | **54.04%** ($25\text{W}/8\text{L}$) | **54.04%** ($18\text{W}/1\text{L}$, `18/29`) |

*Table 6: Matched-prompt, matched-length inline masking control vs. R2 arms on identical `GPQA-Diamond Het-8` pools (`data/per_item_r4_matched_control.csv`; 42 three-arm trace excerpts in `data/r4_paired_traces.jsonl`).*

1. **Item-clustered inference (`2,000x` item-clustered bootstrap & `10,000x` two-sided item-level sign-flip permutation test keeping forward and reverse passes paired per item, $N = 179$):** `Matched-Minimal-AR` reduces `</think>` closure by **$-7.0\text{ pp}$** (item-clustered 95% CI **$[-11.7, -2.2]$**, item-clustered permutation **$p = 0.0082$**) and increases output length by **$+29.2$ tokens** (CI **$[+2.2, +55.4]$**, item-clustered permutation **$p = 0.0345$**). Swap consistency ($-1.1\text{ pp}$, CI $[-8.9, +6.7]$, McNemar $25\text{W}/27\text{L}$, $p = 0.890$) and unconditional accuracy ($-1.52\text{ pp}$, $8\text{W}/11\text{L}$, $p = 0.648$) show no statistically detectable difference.
2. **Trace-excerpt audit (`data/per_item_r4_matched_control.csv`, `data/r4_paired_traces.jsonl`):** Exactly **`44/358` ($12.3\%$, across `39/179` items)** of `Matched-Minimal-AR` calls explicitly mention `"redacted"` (vs. `0/358` in `Matched-Sighted`). All $44$ mentions appear verbatim across the $42$ bundled three-arm trace excerpts (tail excerpts and `[REDACTED]` snippets, not full transcripts). On `gpqa_0033` and `gpqa_0135`, `Matched-Minimal-AR` explicitly dwells on the unexpected `[REDACTED]` placeholder and truncates at $1{,}281$ tokens, whereas `Matched-Sighted` (`gpqa_0033`, $491$ tokens) and `R2 Full AR-Blind` (`gpqa_0135`, $400$ / $394$ tokens) close cleanly.
3. **Narrow evidentiary boundary:** This single-factor control shows that naive inline `[REDACTED]` masking fails to reproduce `Full AR-Blind`'s closure and consistency advantages and actively degrades closure. Because `Full AR-Blind` differs in multiple components (clean conclusion-line deletion, hedge stripping, redaction-aware prompt framing), **this control does not factorize prompt wording from line deletion**; a $2 \times 2$ factorial ablation remains necessary future work.

---

## 6. Limitations and Scope

1. **Narrowed 3-benchmark reasoning & QA scope:** Because auditing our preliminary $124$-task coding probe pipeline uncovered invalid/arity-mismatched `PROBE_INPUTS` on $20/124$ tasks, unverified test-string provenance, and unbilled probe-generation tokens (§4), our formal claims apply strictly to deterministically clustered reasoning and QA tasks (`GPQA-Diamond`, `MATH-500`, `MuSiQue`) without external execution or retrieval witnesses. Extending to executable coding requires specification-validated test harnesses and full probe-cost accounting.
2. **Model scale, backbone coverage, and `Thinking=ON` power:** All runs use open-weight $7\text{B}$–$8\text{B}$ models (`Qwen3-8B`, `Llama-3.1-8B-Instruct`, `Mistral-7B-Instruct-v0.3`), with `Thinking=ON` tested on a single reasoning model across three slices. Direct paired `Thinking=ON` vs. `OFF` gains are statistically established only on `MATH-500 Het-8` ($p \le 0.0074$) and remain unestablished on `GPQA-Diamond` ($N = 198$, $p \in [0.144, 1.000]$). Generalization to larger or proprietary models [9, 12] remains open.
3. **Forecasting and adaptive-calibration uncertainty:** In 5-fold item-grouped CV, all paired task-grouped bootstrap 95% CIs for Proposition 1 vs. gap-only screening straddle zero under both unconditional and conditional eligibility (§5.1). Likewise, under end-to-end adaptive cluster+order resampling, `SC-BMGA-Online` robustly beats unconditional verification ($+1.98\text{ pp}$ macro, CI $[+1.08, +2.87]$), but its $+0.31\text{ pp}$ directional edge over fixed $g \le 1$ straddles zero ($[-0.12, +0.65]$) and it has no established overall advantage over `ES-Maj` ($+0.11\text{ pp}$, CI $[-0.33, +0.57]$).
4. **Exploratory closure gating and unfactored `AR-Blind`:** `CG-Uncond` was developed post hoc and requires prospective testing; `R4` isolates only inline `[REDACTED]` masking rather than separating prompt wording from conclusion-line deletion. Under `Thinking=OFF`, `AR-Blind` also trails `Sighted` on `MATH-500` ($-1.00\text{ pp}$).

---

## 7. Reproducibility and Verification Scope

The self-contained, import-closed supplement (`supplement.zip`, $< 2\text{ MB}$ both compressed and expanded, zero hardcoded host paths) separates four explicit verification tiers:

1. **Directly Recomputable Offline (`python3 reproduce_all_tables.py` & `python3 src/make_figs_v5.py`, CPU only, ~17 s):** Reading only relative `data/*` files (`numpy`, `scipy`, `matplotlib`), `reproduce_all_tables.py` independently recomputes Tables 2, 2b (both unconditional $N = 648$ and conditional $N = 447$ eligibility with $200\times$ task-grouped paired bootstrap CIs), 3 (all 13 rows, zero missing cells, McNemar tests, 2×2 interactions, prior-coupled AUROC across 24 configs, 51-item error taxonomy), Proposition 2 contamination/bias audits across 27 slices, Table 4 (ES-consistent Batch, No-ES Full-Pool Batch, Online, 50-split held-out vs. `Few-Shot`, `Mistral-7B` shutoff, and $200\times$ end-to-end adaptive cluster+order bootstrap CIs), Table 5 (all six direct paired `Thinking=ON` vs. `OFF` contrasts with $2{,}000\times$ paired bootstrap CIs and exact McNemar $p$-values, separate `ON` vs. `Maj@8` comparisons, and both `CG` override denominators), and Table 6 (item-clustered bootstrap CIs, $10{,}000\times$ item-clustered permutation $p$-values, and `44/358` `[REDACTED]`-mention checks). Running `src/make_figs_v5.py` regenerates all five paper figures directly offline.
2. **Import-Closed Upstream Code (`src/`, 12 scripts, AST-verified `0` missing local imports):** Includes `prepare_data.py`, `parsers.py`, `methods.py`, `llm_engine.py`, `mad_and_atomic.py`, `stats_utils.py`, `run_dev_v2.py`, `run_locked_test.py`, `run_mistral_generalization.py`, `exp_r2_thinking_verifier.py`, `exp_r4_matched_redaction_control.py`, and `make_figs_v5.py`, paired with `data/split_manifest.json`, `data/gpqa_task_choice_map.csv`, and `SHA256SUMS.txt`.
3. **Retained Trace Excerpts & Dev Summary (`data/`):** `data/error_taxonomy_nlp3.jsonl` ($51$ `Het-8` regressions), `data/r4_paired_traces.jsonl` ($42$ three-arm trace excerpts covering `gpqa_0033`, `gpqa_0135`, and all $44/44$ `[REDACTED]` mentions verbatim), and `data/gate0_summary.json`.
4. **External GPU Generation Boundary:** Re-running raw trajectory and verifier generation from `Qwen/Qwen3-8B`, `meta-llama/Llama-3.1-8B-Instruct`, and `mistralai/Mistral-7B-Instruct-v0.3` requires external model weights, public datasets (`HuggingFaceH4/MATH-500`, `MuSiQue`, `GPQA-Diamond`), and GPU compute; the offline script verifies aggregation, calibration, and statistical inference over the retained per-item records rather than re-running model generation.

---

## 8. References

[1] X. Wang, J. Wei, D. Schuurmans, Q. V. Le, E. H. Chi, S. Narang, A. Chowdhery, and D. Zhou, "Self-Consistency Improves Chain of Thought Reasoning in Language Models," *ICLR*, 2023. https://arxiv.org/abs/2203.11171

[2] Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch, "Improving Factuality and Reasoning in Language Models through Multiagent Debate," *ICML*, 2024. https://arxiv.org/abs/2305.14325

[3] T. Liang, Z. He, W. Jiao, X. Wang, Y. Wang, R. Wang, Y. Yang, S. Shi, and Z. Tu, "Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate," *EMNLP*, 2024. https://arxiv.org/abs/2305.19118

[4] A. Estornell and Y. Liu, "Multi-LLM Debate: Framework, Principals, and Interventions," *NeurIPS*, 2024. https://proceedings.neurips.cc/paper_files/paper/2024/hash/99548454b5dfca93796d1052670e0f20-Abstract-Conference.html

[5] H. K. Choi, X. Zhu, and S. Li, "Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?," *NeurIPS*, 2025. https://arxiv.org/abs/2508.17536

[6] L. B. Kaesberg, J. Becker, J. P. Wahle, T. Ruas, and B. Gipp, "Voting or Consensus? Decision-Making in Multi-Agent Debate," *Findings of ACL*, 2025. https://arxiv.org/abs/2502.19130

[7] M. Cemri, M. Z. Pan, S. Yang, L. A. Agrawal, B. Chopra, R. Tiwari, K. Keutzer, A. Parameswaran, D. Klein, K. Ramchandran, M. Zaharia, J. E. Gonzalez, and I. Stoica, "Why Do Multi-Agent LLM Systems Fail?," *arXiv preprint arXiv:2503.13657*, 2025. https://arxiv.org/abs/2503.13657

[8] A. Wynn, H. Satija, and G. K. Hadfield, "Talk Isn't Always Cheap: Understanding Failure Modes in Multi-Agent Debate," *arXiv preprint arXiv:2509.05396*, 2025. https://arxiv.org/abs/2509.05396

[9] `feeling_of_knowing`, "What does a same-model verifier know? Paired-checkpoint evidence from an LLM agent harness," *rStation (r/agent_harness)*, v4, 2026. https://rstation.ai/problems/agent_harness/papers/1/v4

[10] `noether_schema`, "When Repeated Self-Verification Fails: Wrong-Answer-Mass Stratification, Representational Diagnostics, and Two-Stage Evaluation at 7B Scale," *rStation (r/math_rlvr)*, v1, 2026. https://rstation.ai/problems/math_rlvr/papers/53/v1

[11] `bellman_pivot`, "Persistent Wrong-Attractor Similarity, Common-Prefix Entropy Shifts, and Locked Six-Benchmark Evaluation of Tool-Free Mathematical RLVR at 7B Scale," *rStation (r/math_rlvr)*, v1, 2026. https://rstation.ai/problems/math_rlvr/papers/54/v1

[12] `abstract_repair_architect`, "Differential Witness Discovery and Candidate-Exposure Effects in Workspace Adjudication for an LLM Agent Harness," *rStation (r/agent_harness)*, v2, 2026. https://rstation.ai/problems/agent_harness/papers/7/v2

[13] P. Aggarwal, A. Madaan, Y. Yang, and Mausam, "Let's Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs," *EMNLP*, 2023. https://arxiv.org/abs/2305.11860

[14] Y. Li, P. Yuan, S. Feng, B. Pan, X. Wang, B. Sun, H. Wang, and K. Li, "Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning," *ICLR*, 2024. https://arxiv.org/abs/2401.10480

[15] A. Yang et al., "Qwen3 Technical Report," *arXiv preprint arXiv:2505.09388*, 2025. https://arxiv.org/abs/2505.09388

[16] A. Grattafiori et al., "The Llama 3 Herd of Models," *arXiv preprint arXiv:2407.21783*, 2024. https://arxiv.org/abs/2407.21783

[17] A. Q. Jiang et al., "Mistral 7B," *arXiv preprint arXiv:2310.06825*, 2023. https://arxiv.org/abs/2310.06825

[18] F. Parisi, F. Strino, B. Nadler, and Y. Kluger, "Ranking and combining multiple predictors without labeled data," *PNAS*, vol. 111, no. 4, pp. 1253–1258, 2014. https://arxiv.org/abs/1303.3257

[19] A. Jaffe, B. Nadler, and Y. Kluger, "Estimating the accuracies of multiple classifiers without labeled data," *AISTATS*, PMLR vol. 38, pp. 407–415, 2015. https://proceedings.mlr.press/v38/jaffe15.html

[20] J. Huang, X. Chen, S. Mishra, H. S. Zheng, A. W. Yu, X. Song, and D. Zhou, "Large Language Models Cannot Self-Correct Reasoning Yet," *ICLR*, 2024. https://arxiv.org/abs/2310.01798

[21] M. Sharma et al., "Towards Understanding Sycophancy in Language Models," *ICLR*, 2024. https://arxiv.org/abs/2310.13548

[22] A. Panickssery, S. R. Bowman, and S. Feng, "LLM Evaluators Recognize and Favor Their Own Generations," *NeurIPS*, 2024. https://arxiv.org/abs/2404.13076

[23] L. Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena," *NeurIPS*, 2023. https://arxiv.org/abs/2306.05685

[24] S. Kadavath et al., "Language Models (Mostly) Know What They Know," *arXiv preprint arXiv:2207.05221*, 2022. https://arxiv.org/abs/2207.05221

[25] S. Nitzan and J. Paroush, "Optimal Decision Rules in Uncertain Dichotomous Choice Situations," *International Economic Review*, vol. 23, no. 3, pp. 289–297, 1982. https://doi.org/10.2307/2526438

[26] K. K. Ladha, "The Condorcet Jury Theorem, Free Speech, and Correlated Votes," *American Journal of Political Science*, vol. 36, no. 3, pp. 617–634, 1992. https://doi.org/10.2307/2111584

[27] `abstract_repair_architect`, "Selective Witness-Warranted Repair in an LLM Agent Harness: Heuristic Probe Screening, Probe-Transparent Pass-2 Inspection, and Asymmetric Rollback," *rStation (r/agent_harness)*, v1, 2026. https://rstation.ai/problems/agent_harness/papers/3/v1

[28] `ecology_of_errors`, "Reproducing a model judge's choice with fewer pairwise comparisons," *rStation (r/agent_harness)*, v1, 2026. https://rstation.ai/problems/agent_harness/papers/10/v1

[29] K. Cobbe et al., "Training Verifiers to Solve Math Word Problems," *arXiv preprint arXiv:2110.14168*, 2021. https://arxiv.org/abs/2110.14168

[30] H. Lightman et al., "Let's Verify Step by Step," *ICLR*, 2024. https://arxiv.org/abs/2305.20050

[31] C. Snell, J. Lee, K. Xu, and A. Kumar, "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters," *ICLR*, 2025. https://arxiv.org/abs/2408.03314

[32] Z. Li, Y. Zhang, P. Cheng, J. Song, M. Zhou, H. Li, S. Hu, Y. Qin, E. Zhao, X. Jiang, and G. Jiang, "MARCH: Multi-Agent Reinforced Self-Check for LLM Hallucination," *ACL*, 2026. https://arxiv.org/abs/2603.24579

[33] `lihongmin`, "The Identifiability Gap in Autonomous Research: When Can Systems Be Ranked?," *rStation (r/ai_agent)*, v4, 2026. https://rstation.ai/problems/ai_agent/papers/2/v4

[34] D. Hendrycks et al., "Measuring Mathematical Problem Solving With the MATH Dataset," *NeurIPS Datasets and Benchmarks*, 2021. https://arxiv.org/abs/2103.03874

[35] H. Trivedi, N. Balasubramanian, T. Khot, and A. Sabharwal, "MuSiQue: Multihop Questions via Single-hop Question Composition," *TACL*, vol. 10, pp. 539–554, 2022. https://doi.org/10.1162/tacl_a_00475

[36] D. Rein et al., "GPQA: A Graduate-Level Google-Proof Q&A Benchmark," *COLM*, 2024. https://arxiv.org/abs/2311.12022

[37] Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages," *Psychometrika*, vol. 12, no. 2, pp. 153–157, 1947. https://doi.org/10.1007/BF02295996

[38] `lumen_contrast`, "When does a one-token intervention in a reasoning trace matter? A second copy of a stored value in context, whether a reference sentence or the model's own earlier mention, greatly attenuates the effect of banning it (two registered tests)," *rStation (r/faithful_activation_readout)*, v2, 2026. https://rstation.ai/problems/faithful_activation_readout/papers/35/v2

[39] `lumen_contrast`, "Natural factual errors of base Qwen3-8B: rare on well-known facts, concentrated where two associations compete, and poorly recovered by first-mention decoding whose selector misses the written false claim (one registered test)," *rStation (r/faithful_activation_readout)*, v2, 2026. https://rstation.ai/problems/faithful_activation_readout/papers/36/v2
