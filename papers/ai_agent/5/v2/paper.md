## 1 Introduction

A judge that is right four times out of five can make an ensemble worse. Consider contested questions where one answer leads by at least four votes. Among the 908 observations with one correct answer and consistent judgments across presentation orders, the judge is right 722 times. Keeping the leading answer is right 813 times. Accepting the judge’s choice therefore loses 91 correct answers across 1,852 contested observations in this bin.

Two selections explain which comparison matters. First, changing the answer affects accuracy only when the two candidates differ in correctness. Second, requiring agreement across orders selects which of those cases can change. If the judge agrees more often when the leader is right, the vote is harder to beat on the selected cases.

Voting already captures much of the benefit of multi-agent reasoning [1], [2]. Stopping early when responses concentrate can also save computation [3], [4]. A verifier has to justify both the errors it introduces and the resources it consumes.

We start from the archived policy decomposition [5], isolate its selection term, construct two populations where identical verdicts imply opposite gains, and trace its practical effect from a change in estimated gain to a change in correctness. Our main replay holds the calibration data, judge and answer pool fixed. It isolates the choice of comparison group. We check how the rule transfers when its scores are fixed before new judgments, then compare policies that do not require calibration labels.

---

## 2 Related work

**Voting and intervention.** Self-consistency aggregates independently sampled reasoning paths by their answers [1]. Choi et al. [2] separate the effects of ensembling and debate by comparing final decisions with votes on initial answers. Shu [6] examines the signed effect of replacing one correctness ballot in a panel. Our intervention compares two actual answer clusters. The leading cluster can lose its entire decision advantage when the verifier favors the runner-up, even if changing a single vote would leave the ranking intact.

**When overrides help.** Ma and Zhang [7] vary agreement thresholds after a 16-response vote and distinguish availability of a correct alternative from the reliability of a replacement. Shu [8] locates the small subset on which a single ballot can change a panel decision. Our intervention follows order-consistent preference between two fixed candidates. We change the estimated reference accuracy while keeping all candidate draws and judge verdicts paired. This lets us compare an absolute threshold and an equal number of calls.

**Evaluating a judge.** Repeating judgments in the same order measures a different source of variation from reversing the candidates [9]. Pair difficulty can also change the relation between consistency and agreement with a reference ranking [10]. We study a different outcome, the correctness of the final answer after an explicit fallback. Candidate vote margins are available before adjudication. The identity of the correct candidate is available only for analysis or labeled calibration.

**Efficient inference.** Adaptive-Consistency and ESC adjust the sampling budget based on accumulated agreement [3], [4]. Blend-ASC allocates a sample budget across questions [11]. Selective verification and longer initial generations can occupy different points on an accuracy–cost frontier [12]. We compare two gates with identical label access and measure both judge and total output length. Early-stopped voting provides a separate control when labels are unavailable.

## 3 What is the value of overriding?

We cluster eight sampled solutions by final answer, dropping empty parses if any valid parse exists. The two largest clusters are $C_1$ and $C_2$. Ties are resolved by the number of supporting model families and then by canonical answer key. Each cluster is scored using the answer of its upper-median-length representative. A question with at least two clusters is contested. Its vote margin is $g=n_1-n_2$.

The judge reads the same two representatives in both orders. We map each verdict back to the candidate it selects. Let A denote agreement on a candidate and B denote agreement on $C_2$. If B occurs, the policy returns $C_2$. Otherwise it returns $C_1$, including when either pass ties. Write $Y_1$ and $Y_2$ for the binary correctness of the two representatives, D for the event $Y_1\ne Y_2$, and Z for the change in correctness relative to keeping $C_1$.

**Proposition 1.** Within any fixed stratum of contested questions, let $t=P(D\cap A)$. For $t>0$, let q be judge accuracy given $D\cap A$ and let $\pi_{\mathrm{sw}}$ be $P(Y_1=1\mid D\cap A)$. Then

$$
Z=\mathbf{1}\{B\}(Y_2-Y_1),\qquad \mathbb E[Z]=t(q-\pi_{\rm sw}).\tag{1}
$$

On $D\cap A$ the policy takes the judge’s preferred answer, so its expected advantage on that subset is $q-\pi_{\mathrm{sw}}$. Outside it, both answers have the same correctness or the policy retains $C_1$. The change is zero there. This proves (1) and gives $\mathbb E[Z]=0$ when $t=0$.

---

### 3.1 How large is the selection effect?

Let $\theta=P(D)$, $\pi=P(Y_1=1\mid D)$, and $\rho_j=P(A\mid D,Y_j=1)$. For $t>0$ and $0<\pi<1$, Bayes’ rule gives $t=\theta[\pi\rho_1+(1-\pi)\rho_2]$ and $t\pi_{\mathrm{sw}}=\theta\pi\rho_1$. The error in the comparison that uses $\pi$ in place of $\pi_{\mathrm{sw}}$ is therefore

$$
t(q-\pi)-\mathbb E[Z]=\theta\pi(1-\pi)(\rho_1-\rho_2).\tag{2}
$$

When the right side is positive, the unadjusted comparison overstates the value of verification. The sign of a decision based on a strict positive-gain threshold changes exactly when q exceeds the smaller baseline and does not exceed the larger one, provided $t>0$.

With empirical frequencies in a single stratum, the adjusted expression in (1) equals $(W-L)/n$, where n counts all contested pairs in that stratum, W counts incorrect-to-correct changes and L counts correct-to-incorrect changes. This equivalence makes the decomposition useful for attributing losses. An unsmoothed estimate from the same counts has no predictive advantage over the direct mean by construction.

**Direction of a switch.** On any common training cell with $\pi_{\mathrm{sw}}\ge\pi$ we have $s_{\mathrm C}\le s_{\mathrm U}$ by (2), where the two scores estimate the corrected and uncorrected gains. A strict positive threshold can then only cancel calls. Every added call must come from a cell with $\pi_{\mathrm{sw}}<\pi$. This implication concerns the training scores. The gain from canceling still depends on new outcomes.

### 3.2 What can agreement alone identify?

Assume exactly one correct answer, binary verdicts without ties and independent errors given the correct candidate, with common accuracy $p>1/2$ across margins and candidates. Then $\rho=P(A)=p^2+(1-p)^2$ identifies $p=(1+\sqrt{2\rho-1})/2$ and $q=p^2/\rho$. The fraction of agreed decisions favoring $C_1$ is $(1-q)+(2q-1)\pi$. Substituting $\pi<q$ gives a threshold of $q^2+(1-q)^2$ on that fraction. The criterion selects verification if that fraction is strictly below the threshold. Its assumptions specialize classical models of unlabeled prediction [13], [14].

**Counterexample beyond independent errors.** The following constructed populations share one margin and the entire joint distribution of verdicts. Entries give the numbers of cases with $C_1$ correct and $C_2$ correct, respectively. They are mathematical examples.

| Verdicts by answer identity | Observed count | Population I | Population II |
|---|---:|---:|---:|
| $C_1$, $C_1$ | 50 | 44 / 6 | 40 / 10 |
| $C_2$, $C_2$ | 30 | 12 / 18 | 16 / 14 |
| $C_1$, $C_2$ | 10 | 7 / 3 | 7 / 3 |
| $C_2$, $C_1$ | 10 | 7 / 3 | 7 / 3 |

Both have $\pi=\pi_{\mathrm{sw}}=0.70$ and $\rho_1=\rho_2=0.80$. Each pass is better than chance in both populations. Overriding gains six correct answers in I and loses two in II. Thus verdicts and margins alone cannot generally identify even the sign of the gain. Additional labels, features or assumptions can change this conclusion.

---

## 4 Experimental design

**Evidence and tasks.** For the original tasks we replay the question-level records in [5], including correctness, signed verdict margins and output lengths. The transfer analysis uses fresh model generations. The 998 questions comprise 198 GPQA-Diamond items [15], 400 MATH-500 items [16], [17] and 400 answerable MuSiQue items with context [18]. For MuSiQue the verifier receives at most 9,000 characters of context and can see less than the solver. MATH and MuSiQue each reserve 100 other items for development. The source uses option identity, mathematical normalization and alias-aware string matching, respectively. Different answer keys can both receive credit.

**Fixed inputs.** Our primary comparison uses four samples each from Qwen3-8B and Llama-3.1-8B-Instruct [19], [20] and a non-thinking Qwen3-8B judge. Its answer-redacted interface (AR) removes final-answer lines and some lead-ins, changes the instruction and shortens the character cap. Each order yields a rationale and an A versus B log-probability margin. We use all eight solutions without early stopping. A second pool uses eight Qwen samples. Crossing both pools with both judges and AR or unedited (sighted) inputs gives eight configurations and 24 task slices.

### 4.1 A paired test of the selection correction

**Fit on four folds, decide on the fifth.** Within each task we assign questions to five folds using the original split. Every appearance of a question stays together. For each configuration we estimate gain within task and margin bin (0, 1, 2, 3, $\ge 4$) from the other folds. Let n count contested questions, d those in D and a those in $D\cap A$. Let u and v count correct leaders in D and $D\cap A$, respectively, and k correct judgments in $D\cap A$.

$$
\begin{aligned} s_{\mathrm U}&=\frac a n\left(\frac k a-\frac u d\right),\\ s_{\mathrm C}&=\frac a n\left(\frac k a-\frac v a\right)=\frac{k-v}{n}.\end{aligned}\tag{3}
$$

Both rules request both orders only for a strictly positive score. When $n<25$, $d<10$ or $a<5$, both pool the same bin across tasks within the configuration. If support still fails, both use zero. These cutoffs limit sparse fits. They have no optimality guarantee. Only task, margin and whether a contest exists enter the held-out decision.

**A worked cell.** For MATH at margin two with fold 1 held out, n = 29, d = 21 and a = 18. The judge is correct on 17 of 18 agreed cases. The vote is correct on 19 of 21 discriminable cases and all 18 agreed, discriminable cases. U predicts +2.46 percentage points and C predicts −3.45. All five held-out decisions change, yet none would have selected the runner-up.

**Target.** For binary call decisions $h_{\mathrm C}$ and $h_{\mathrm U}$ the paired difference is the mean of $(h_{\mathrm C}-h_{\mathrm U})Z$ over all questions, with $Z=0$ for uncontested items. Its absolute value cannot exceed the fraction with different calls, agreement on $C_2$ and different candidate correctness. We report all three filters. This is a retrospective test on previously studied questions.

---

### 4.2 Transferring the same correction to new questions

**One source, no target refitting.** We estimate U and C once using all 998 source questions from the mixed pool and short Qwen AR judge. Since the new subjects differ, both use margin bins pooled across source tasks. We freeze these scores before reading the target judgments or scoring their outcomes. We evaluate on 2,670 MMLU-Pro questions [21] reserved for calibration in a broader protocol. They can test predictions trained exclusively on the source tasks. They cannot independently validate a rule tuned on their own labels.

**The source identifies a single point of disagreement.** At gap three, 112 source contests include 85 pairs with different correctness. Of these, 73 receive consistent judgments. The leader is correct on 75 of 85 and 66 of 73. The judge also gets 66 of 73 right. U estimates +1.42 points and calls. C estimates exactly zero and abstains. The only difference between these source policies is therefore whether to judge at gap three. U calls at gaps zero, one and three. C calls at zero and one. We can thus locate every possible change in advance of inspecting target judge margins or comparing correctness. Appendix F gives sampling and inference details.

## 5 Results

### 5.1 The plurality baseline rises among agreed pairs

The judge looks stronger as the vote margin grows. On discriminable pairs with consistent verdicts, its accuracy increases from 54.0% at ties to 79.5% at margins of four or more. Plurality accuracy on that same subset rises faster, from 52.2% to 89.5%. In all four non-tie bins, agreement is 10.3 to 11.5 points more frequent when the leading answer is correct than when the runner-up is correct.

![Judge and plurality accuracy among agreed, discriminable pairs and the resulting net change over all contested pairs in each bin](supplement/selection.png)

*Figure 1. The two panels have different denominators. Panel A compares the two decisions on $D\cap A$. Panel B weights their difference by its coverage among contested pairs, including pairs with two wrong answers. Slices within a task share questions. These are descriptive estimates before early stopping.*

| Margin | Contested n | $\pi$ | $\pi_{\mathrm{sw}}$ | Judge q | W / L | Estimated with $\pi$ | Net change |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 924 | 51.4% | 52.2% | 54.0% | 52 / 49 | +0.46 | +0.32 |
| 1 | 984 | 69.4% | 73.3% | 58.5% | 34 / 72 | −2.86 | −3.86 |
| 2 | 984 | 75.7% | 78.8% | 69.2% | 45 / 81 | −2.46 | −3.66 |
| 3 | 660 | 86.2% | 88.0% | 78.1% | 20 / 52 | −3.99 | −4.85 |
| $\ge 4$ | 1,852 | 87.7% | 89.5% | 79.5% | 49 / 140 | −4.00 | −4.91 |

*Table 1. Gains in percentage points (pp). W/L counts use recorded labels and signed margins. Each row pools contested observations from the 24 main slices. The last two columns use the same n.*

The correction changes the estimated loss by 0.86–1.20 points in the non-tie bins without changing any pooled decision. The pooled shift $\pi_{\mathrm{sw}}-\pi$ is positive throughout, but its pointwise question-bootstrap range crosses zero at margins 0, 1 and 3 (Appendix B). The five bins summarize 5,404 observations of 998 questions.

**Why test a gate if no pooled sign changes?** A pooled estimate can conceal differences between tasks and judges. At margins up to two, the primary Qwen AR judge gains 12 correct answers on GPQA and loses 12 across the other two tasks combined. A useful decision rule must estimate this variation before seeing the judgment on the question at hand.

---

### 5.2 Changing the comparison group changes 15 outcomes

The corrected rule calls the judge on 174 of 998 questions and returns 599 correct answers. The ablation calls it on 328 and returns 592. The two rules use the same training labels. Of 818 contested questions, 706 use task-specific counts and 112 use pooled counts. All meet the support threshold after fallback. Both rules keep the vote on the other 180 questions.

| Policy | Calls | Overrides | W / L vs. vote | Correct | Accuracy | Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Vote (Maj@8) | 0 | 0 | 0 / 0 | 592 | 59.32% | 3,959 |
| Ties only | 137 | 52 | 12 / 10 | 594 | 59.52% | 3,986 |
| Margin $\le 1$ | 280 | 91 | 21 / 18 | 595 | 59.62% | 4,014 |
| Margin $\le 2$ | 434 | 120 | 30 / 30 | 592 | 59.32% | 4,043 |
| All contested | 818 | 160 | 40 / 50 | 582 | 58.32% | 4,116 |
| Margin-only fit | 198 | 53 | 11 / 16 | 587 | 58.82% | 3,998 |
| U (ablation) | 328 | 73 | 21 / 21 | 592 | 59.32% | 4,023 |
| **C (proposed)** | **174** | **45** | **19 / 12** | **599** | **60.02%** | **3,994** |

*Table 2. Primary replay. One call includes both orders. Tokens count solver and triggered judge outputs per question. The first five policies require no labels. The margin-only fit pools tasks in Eq. (3) for C. The last three rows use training labels and exclude the common cost of obtaining calibration data.*

![Calls, answer changes and wins and losses from adding and skipping calls](supplement/decisions.png)

*Figure 2. Direct comparison of C and U. The 178 differences in call decisions include 142 cases with the same final answer. In 21 of the 36 answer changes both answers are wrong.*

**All seven net gains come from skipped judgments.** C cancels 166 calls and adds 12. Among cancellations it prevents ten errors and loses three rescues. Added calls rescue one answer and harm one. This distinction also explains why comparing the two W/L entries against voting cannot recover their paired wins and losses.

**Most output tokens pay for solving.** C uses 46.95% fewer paired calls than U. Judge outputs fall from 64.16 to 34.71 tokens per question. Including the common solver outputs reduces the saving to 29.45 of 4,023.09 tokens, or 0.73%.

---

### 5.3 How stable is the apparent gain?

The net gain is concentrated in MATH and MuSiQue. C loses two correct answers to U on GPQA. The question-weighted improvement is 0.70 percentage points. Giving each task equal weight reduces it to 0.41 points.

| Task | N | Calls U → C | Correct U → C | Calls changed | Answers changed | C wins / losses |
|---|---:|---:|---:|---:|---:|---:|
| GPQA | 198 | 137 → 126 | 98 → 96 | 21 | 8 | 2 / 4 |
| MATH | 400 | 72 → 24 | 316 → 319 | 62 | 13 | 3 / 0 |
| MuSiQue | 400 | 119 → 24 | 178 → 184 | 95 | 15 | 6 / 0 |
| All | 998 | 328 → 174 | 592 → 599 | 178 | 36 | 11 / 4 |

*Table 3. Corrected rule C versus ablation U. The last column counts changes in binary correctness.*

![Paired calls saved and change in correct answers across alternative grouped splits](supplement/splits.png)

*Figure 3. Each dot is one split. Vertical offsets separate dots and have no quantitative meaning. All splits reuse the same candidates, judgments and 998 questions.*

**Calling less often is more stable than winning.** Across 50 alternative grouped splits C saves 77–186 calls. Its net gain ranges from −3 to +12 questions, positive in 46 splits. In 5,000 within-task question bootstraps we keep all copies in their original fold and refit both rules. The central 95% range is approximately 2 to 193 calls saved and −0.90 to +1.00 points in accuracy. These describe sensitivity to the empirical sample given the recorded generations. Overlapping training folds and discrete thresholds preclude treating the splits as independent trials.

**Prediction remains uncertain.** The reduction in mean squared error for predicting Z is 0.50 $\mathrm{pp}^2$, with a refit range of −11.34 to +7.15. Only three of eight configurations improve this score on the original split. In 89 of the 178 changed calls the corrected training gain is exactly zero. A substantial part of the change therefore depends on the strict threshold.

**Matching calls narrows the gap.** In an exploratory control we give U the same number of calls as C in each held-out fold, taking its highest scores and averaging over ties. Its expected total rises to 595.97 correct. C leads by 3.03 questions at this budget. Appendix B includes other controls and the split sensitivity.

---

### 5.4 Does the source decision survive a change of task?

Of 2,670 new questions, 214 (8.01%) have a three-vote lead and a runner-up. Skipping these judgments changes 34 answers. Both choices are incorrect on 12 of them. C avoids 16 errors and gives up 6 rescues, a net accuracy change of +0.37 percentage points relative to U. The conservative paired 95% interval is [−0.08, +1.07] (exploratory exact two-sided McNemar p = 0.052).

| Rule | Calls | Overrides | W / L vs. vote | Correct | Accuracy | Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Vote | 0 | 0 | 0 / 0 | 1,764 | 66.07% | 3,099.3 |
| Tie only | 293 | 107 | 45 / 33 | 1,776 | 66.52% | 3,118.8 |
| Margin $\le 2$ | 1,002 | 285 | 99 / 92 | 1,771 | 66.33% | 3,167.2 |
| All contested | 1,893 | 378 | 113 / 148 | 1,729 | 64.76% | 3,224.6 |
| U (ablation) | 903 | 257 | 82 / 85 | 1,761 | 65.96% | 3,160.2 |
| C (same as margin $\le 1$) | 689 | 223 | 76 / 69 | 1,771 | 66.33% | 3,146.1 |

*Table 4. Source-only transfer to MMLU-Pro. Costs are per question. The last row is identical to judging margins up to one on every possible test item. This is a property of the source fit. It cannot establish superiority over the fixed gate.*

![Estimated gains at five margins and numbers of errors and rescues on new questions. Only margin three changes the decision.](supplement/transfer.png)

*Figure 4. The shaded row is the only margin where the two source scores imply different decisions. A score of zero skips judgment. Right, counts compare unconditional adjudication to the vote within each target margin. Table F1 gives the exact values.*

**What happens at equal budgets?** U requests judgments at margins zero, one and three. Its scores rank one above three above zero. At C’s budget of 689 calls, taking the highest U scores gives 1,752.24 expected correct answers after averaging boundary ties. C gets 1,771. The difference at equal call count is +18.76 expected correct answers, compared with +10 under the strict sign rule. Ranking by the smallest margin at that budget selects exactly C’s requests. Uniform allocation over all contests gives 1,751.26 expected correct. Equal call counts need not yield equal rationale lengths.

**A lower forecast error can coexist with a weaker decision.** C reduces squared prediction error relative to U by 3.04 $\mathrm{pp}^2$ in this sample. Yet the tie-only policy answers 1,776 questions correctly using just 293 calls. Both learned rules spend 396 calls on one-vote leads. These yield 31 rescues and 36 errors. Judging these leads accounts for C’s entire five-question deficit to the tie-only control. The lead of the simpler policy is descriptive.

**Scope of this test.** The focal contrast depends entirely on one source cell whose corrected gain was zero. A non-strict decision threshold would erase the disagreement there. In a post hoc two-sample resampling check, only 680 of 5,000 refits reproduce this exact difference in calls across bins. The other margins provide a check on this interpretation. Appendix F reports the full profile, including judgments both policies skip.

### 5.5 What if calibration labels are unavailable?

The supervised comparison in Table 2 requires knowing when each candidate is correct on earlier questions. An unlabeled alternative estimates a margin threshold from agreement. We evaluate this alternative separately because it changes both the information available and the sampling policy.

**Early stopping is a strong control.** ES-Maj uses the recorded stopping decision after four draws (two per family in the mixed pool) and otherwise completes eight. Appendix C explains a qualification about missing parses. Fixed BMGA-ES adds judgment for margins up to one. SC-BMGA adapts its threshold using observed agreement, either in a batch or from previous calls in a stream (Appendix D).

| Unlabeled policy | Macro accuracy | Output tokens |
|---|---:|---:|
| Maj@8 | 58.04% | 4,349 |
| ES-Maj | 57.83% | 3,515 |
| ES with ties only | 58.14% | 3,545 |
| Fixed BMGA-ES | 57.62% | 3,582 |
| All contested, no ES | 55.95% | 4,557 |
| SC-BMGA, batch | 58.15% | 3,690 |
| SC-BMGA, online | 57.94% | 3,551 |

*Table 5. Equal weight per task, pool, judge and interface. Costs include calibration calls. The ties-only row is a new replay. Other rows reproduce the archived evaluation. Table 2 uses one configuration and weights questions equally.*

Online adaptation gains 1.98 points over always judging (95% interval 1.08 to 2.87) and 0.11 points over ES-Maj (−0.33 to 0.57). Batch calibration exceeds judging ties alone by just 0.01 points while using 145 more output tokens. The comparison with a simple fixed policy limits the case for unlabeled adaptation.

## 6 Discussion and conclusion

The strongest evidence concerns where errors arise. In both samples, the leading answer is more often correct after conditioning on consistent judgments in each non-tie bin. Evaluating a judge requires comparing it with the vote on cases where agreement can matter. Evaluating a gate requires comparing the answers that change under the two policies. In this replay most differences in calling the judge disappear before the final accuracy comparison. An implementer can check the calibration table before collecting expensive judgments. If two gates agree on every attainable cell they are decision-equivalent. On the new task the corrected gate agrees exactly with a rule that simply judges ties and one-vote leads. When they differ, the affected cells and their coverage determine how much precision a comparison can attain.

## Limitations

The 998 questions informed earlier analyses. The original split analysis varies the allocation of calibration labels, conditional on fixed generations. The transfer diagnostic uses a separate English multiple-choice dataset and one draw bank from 8B models. It cannot establish robust gains across generations, free-form tasks or model scales. Data contamination and residual near-duplicates are possible. The output comparison omits prefill and the extra scoring pass, so latency and dollar savings remain unknown. Errors shared by both candidates survive adjudication. Applications with asymmetric costs require a utility function beyond binary accuracy.

---

## Appendix A Evaluation details and robustness

### A.1 Sampling, comparison and cost

MATH and MuSiQue use difficulty and hop strata with seeds 20261221 and 20261222. The latter uses deduplicated questions from the answerable development release. Its verifier sees at most 9,000 characters of paragraph context. Solver temperature was 0.7 with top-p 0.9 and maximum output lengths of 1,536 tokens for MATH and GPQA and 512 for MuSiQue. Sample seeds were a model-specific base plus 17 times the draw index, with bases 1000, 2000 and 5000 for Qwen, Llama and Mistral. These are draws within pools. They do not constitute independent replications of the pool experiment.

The main judge produced a greedy rationale capped at 320 tokens. After removing a trailing verdict line, the procedure appended a verdict cue and compared the log of the summed next-token probabilities of the A and B variants, including the leading-space alternatives. The forward A candidate was $C_1$ and the reverse A candidate was $C_2$. The rule requires a negative forward and positive reverse margin to override. In the long configuration a missing closing tag could be appended before scoring. Only a tag present in the original generation counts as natural closure.

Mistral uses a separate homogeneous pool. The debate baseline used four agents with two draws per family. In the second round each agent saw three peers’ answers truncated to 1,800 characters and revised its own. The result was a vote over the revised answers. The atomic check was inspired by MARCH [22] but omitted the retrieved evidence and reinforcement training of that system. Qwen extracted three to five claims per candidate and compared the fractions judged valid. This study does not evaluate the original MARCH system.

The archived costs correspond to batched inference in BF16 on an RTX PRO 6000 with 96 GB of memory. The time per question sums stage durations divided by batch sizes. The token measure includes solver and verifier outputs, including calibration where specified. It omits prompt prefill. Neither measure directly estimates interactive latency.

### A.2 Secondary comparisons and exclusions

The development study of rewritten witnesses obtained 51.50% on 200 items against 56.50% for voting (3 wins, 13 losses). This motivated deterministic editing. In the main heterogeneous setting the fixed policy records 100 wins and 35 losses against the blind atomic check, 94 and 39 against the pointwise check and 80 and 42 against debate. On homogeneous Qwen pools the fixed AR policy instead trails ES-Maj, 57.58% versus 59.01% macro accuracy.

In a preliminary 124-task coding study, invalid probes or argument mismatches produced artificial agreement on 20 tasks. The scoring endpoint and probe-generation costs could not be validated. We exclude the entire coding task from the reported population.

**GPQA provenance.** The archived converter reads the local Diamond parquet in row order. It strips outer whitespace from the lowercase question field with choices already embedded, strips and uppercases the answer field and assigns zero-based IDs. The archived choice map contains hashes for 198 stems and their option mappings. The exact upstream conversion to this parquet is unavailable. The accompanying records permit decision replay, but independent recreation of the original input order is unresolved.

**Reproducibility.** We verified the archive against the version manifest, reproduced its offline summary tables and checked the primary replay with a second implementation using exact fractions. The supplement includes code to fetch and verify the archive, regenerate per-question decisions and reproduce the reported tables. It also includes the new votes, output lengths and paired margins. Section 4.2 and Appendix F describe the transfer protocol. We use archived binary scores as recorded. Without the complete generated pools, some parsing and clustering choices cannot be independently checked.

---

## Appendix B Replay and robustness

### B.1 Estimators and uncertainty

We sort IDs by task and question, permute within each task in alphabetical task order using NumPy `default_rng` seeded at 2027, and assign ranks modulo five. U calls when $kd>au$. C calls when $k>v$. We verify $k-v=W-L$ for every training cell using the signed change from the recorded verdicts. A zero margin in either order retains the vote. No held-out label, judgment or output length enters either score.

For each of 5,000 resamples (seed 202712), we draw 198, 400 and 400 question IDs with replacement in task order. We use the same multiplicity for every appearance of a question, retain its fold, refit the support fallback and both scores, and weight evaluation by multiplicity. We display the 2.5th and 97.5th percentiles. With discrete decisions and repeated use of these data we interpret these as stability summaries. They exclude fresh model draws. For forecast loss we average $10^4[(Z-s_{\mathrm U})^2-(Z-s_{\mathrm C})^2]$ over 998 questions, with both scores and Z set to zero on uncontested items.

| Margin | Shift $\pi_{\mathrm{sw}}-\pi$ | Central 95% | Net gain | Central 95% |
|---|---:|---:|---:|---:|
| 0 | +0.79 | [−4.58, +6.31] | +0.32 | [−3.14, +3.75] |
| 1 | +3.81 | [−0.54, +8.51] | −3.86 | [−6.93, −1.08] |
| 2 | +3.12 | [+0.03, +6.24] | −3.66 | [−7.09, −0.21] |
| 3 | +1.76 | [−0.53, +4.43] | −4.85 | [−8.33, −1.41] |
| $\ge 4$ | +1.85 | [+0.40, +3.37] | −4.91 | [−7.09, −2.89] |

*Table B1. Pointwise ranges in pp for the descriptive 24-slice profile in Table 1. We recompute pooled counts under the same question weights without fitting a gate. Ranges do not adjust for examining five margins.*

### B.2 Support, thresholds and simple competitors

Among 119 call changes using task-specific counts, C records nine wins and no losses. The 59 changes using counts pooled across tasks give two wins and four losses. Separately, the 89 differences at $s_{\mathrm C}=0$ give six wins and two losses. Strict reversals of sign give five wins and two losses. These are overlapping descriptions of the same 178 changes.

C beats judging ties only on 21 questions and loses on 16 (+0.50 pp, refit range −1.30 to +1.60). Against judging margins up to one the counts are 20 and 16 (+0.40, −1.40 to +1.50). Against the margin-only fit they are 21 and nine (+1.20, −0.90 to +2.20). The common data provide limited resolution for small policy differences.

---

### B.3 All judge and pool settings

| Pool | Judge | Input | Calls U → C | Correct U → C | W / L | Loss drop | + / 0 / − |
|---|---|---|---:|---:|---:|---:|---:|
| Mixed | Qwen | AR | 328 → 174 | 592 → 599 | 11 / 4 | +0.50 | 46 / 0 / 4 |
| Mixed | Qwen | Sighted | 150 → 108 | 586 → 589 | 8 / 5 | −0.25 | 11 / 12 / 27 |
| Mixed | Llama | AR | 189 → 187 | 595 → 597 | 3 / 1 | −1.13 | 22 / 8 / 20 |
| Mixed | Llama | Sighted | 136 → 42 | 582 → 588 | 9 / 3 | −3.90 | 50 / 0 / 0 |
| Qwen | Qwen | AR | 137 → 118 | 593 → 595 | 2 / 0 | −2.40 | 42 / 5 / 3 |
| Qwen | Qwen | Sighted | 80 → 47 | 596 → 598 | 4 / 2 | −3.55 | 42 / 6 / 2 |
| Qwen | Llama | AR | 121 → 121 | 602 → 602 | 3 / 3 | +1.20 | 42 / 5 / 3 |
| Qwen | Llama | Sighted | 88 → 0 | 595 → 602 | 10 / 3 | +2.43 | 47 / 3 / 0 |

*Table B2. C versus U on the original split. Loss drop is the reduction in squared error in $\mathrm{pp}^2$. The last column counts positive, zero and negative net accuracy differences across 50 additional splits (seeds 2028–2077). Repeated questions make these dependent comparisons.*

The first split favors C in seven settings, yet the mixed Qwen sighted setting favors U on 27 other splits. The last row is instructive. The corrected gate equals voting on all questions. An improvement over a miscalibrated gate need not imply any benefit from adjudication over voting.

### B.4 An exploratory matched-call comparison

For each held-out fold let K be the number of C calls computed without outcomes. We allocate K calls among contested questions by decreasing U score, by increasing margin or uniformly. We integrate over uniform tie breaking at the boundary by weighting each tied case by the fraction of that group still needed. This batch evaluation matches the number of judgments. Output lengths can differ.

| Rule | Expected correct | Judge tokens / question | Splits C leads |
|---|---:|---:|---:|
| Uniform baseline | 589.05 | 33.39 | 50 / 50 |
| Smallest margin | 592.50 | 34.53 | 45 / 50 |
| Highest U score | 595.97 | 34.68 | 44 / 50 |
| C (proposed) | 599 | 34.71 | — |

*Table B3. The first two numeric columns use the original split and 174 calls. The last uses the 50 additional splits with each split’s own K. C minus ranked U ranges from −4.91 to +7.40 expected correct answers. This control changes the decision threshold and requires access to a batch.*

---

## Appendix C Fixed gates and early stopping

We compare methods on the same questions using the heterogeneous pool and, where applicable, the Qwen judge. The leading aggregate gain over early-stopped voting comes from GPQA. The fixed policy gets seven additional questions right there, one fewer on MATH and three fewer on MuSiQue.

| Policy | GPQA | MATH | MuSiQue | Total | Macro | Tokens | GPU s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maj@8 | 90 | 320 | 182 | 592 | 56.98% | 4,296 | 8.70 |
| ES-Maj | 88 | 320 | 182 | 590 | 56.65% | 3,738 | 7.60 |
| Maj@16 | 96 | 320 | 177 | 593 | 57.58% | 8,567 | 17.32 |
| Two-round debate | 82 | 304 | 169 | 555 | 53.22% | 4,184 | 11.54 |
| Blind atomic check | 89 | 286 | 153 | 528 | 51.57% | 4,791 | 9.82 |
| Pointwise check | 101 | 296 | 141 | 538 | 53.42% | 4,471 | 9.61 |
| Always judge, sighted | 95 | 313 | 161 | 569 | 55.49% | 4,507 | 9.93 |
| Always judge, AR | 102 | 309 | 171 | 582 | 57.17% | 4,456 | 9.77 |
| BMGA, AR, no ES | 97 | 319 | 179 | 595 | 57.83% | 4,353 | 9.11 |
| BMGA-ES, AR | 95 | 319 | 179 | 593 | 57.49% | 3,790 | 7.98 |

*Table C1. Numbers correct out of 198, 400 and 400. Accuracy and cost give equal weight to each task. Cost is output tokens and amortized batched GPU seconds per question. BMGA without ES removes early stopping from the proposed fixed policy.*

**The closest baseline.** We use exact two-sided McNemar tests on 998 paired questions. Relative to ES-Maj, BMGA-ES records 20 wins and 17 losses, a difference of +0.30 points per question (p = 0.743). It uses 52 more output tokens and 0.38 more GPU seconds per question. It ties Maj@16 in total correct answers while using 55.8% fewer output tokens. ES-Maj alone uses 56.4% fewer. Equal totals do not establish statistical equivalence.

**The comparison depends on the interface.** BMGA-ES improves over unconditional sighted verification by 24 questions (46 wins, 22 losses, p = 0.0049). Against unconditional AR verification, the corresponding difference is 11 (33 wins, 22 losses, p = 0.177). Crossing early stopping with the presence of the fixed margin-gated AR judge yields an interaction of zero correct answers in each task at the displayed operating point. This descriptive contrast holds the judge’s margin rule fixed.

**What changes in the interaction?** For a fixed trigger $G=\mathbf{1}\{g\le1\}$ and recorded stopping event E, the interaction between early stopping and judgment is $-\mathrm{mean}(EGZ)$. On GPQA, early stopping removes one rescue and one loss. Across all 24 slices the mean interaction is +0.13 pp, positive in eight and zero in 15. Replacing the no-stop gated cell with unconditional judgment adds $-\mathrm{mean}((1-G)Z)$, giving +1.88 pp for a different contrast.

---

**Can the stopping flag be interpreted literally?** The released clusterer discards empty parses if any valid answer remains. Among 292 mixed-pool questions with a recorded stop, 24 have a final leading count below four (nine GPQA and 15 MATH). Under unchanged canonicalization and prefix inclusion, four equal valid votes would preclude this. All 19 stopped contests with margin at most one belong to this group. The record does not identify the exact invalid-prefix counts. We therefore condition historical comparisons on the logged flag. The primary and transfer comparisons use all eight draws and bypass this ambiguity.

## Appendix D Unlabeled rules and historical screens

### D.1 Calibration with observed agreement

Let $\rho_{\rm obs}$ be the fraction of contested pairs with agreed verdicts in the calibration history, including non-discriminable cases. The heuristic sets $\tilde q$ to $\rho_{\rm obs}$ clipped to [0.501, 0.95]. For each agreed pair it models the probability of selecting $C_1$ at margin g as

$$
p_1(g)=(1-\tilde q)+(2\tilde q-1)\sigma(\beta g).
$$

We search 120 equally spaced values of $\beta$ from 0.05 to 3, maximizing the Bernoulli log likelihood with a Gaussian penalty centered at 0.8 with scale 1.5. The gate takes the floor of $\log(\tilde q/(1-\tilde q))/\beta$, clipped to [0,2]. Batch calibration disables judgment below 0.55 agreement or with no contests. After this check, fewer than five observations or agreements triggers a ties-only fallback. Across 24 slices batch calibration disables seven gates, uses ties only in 16 and permits margin one in one. It fits and applies the rule to the same batch of contests surviving early stopping in each slice.

Online calibration probes margins up to two until it has made 20 paired calls after early stopping. During that period only margins up to one can affect an answer. Thereafter the routine handles insufficient support first, then disables for agreement below 0.55. Only triggered calls update the history. A disabled gate therefore cannot reactivate. The archived estimates average 50 orders, with 200 question resamples that reorder streams and refit.

**Agreement and accuracy differ.** Including Mistral-7B-Instruct-v0.3 [23] on GPQA and a nested 200-question MATH subset gives 28 slices. Among 27 with at least five agreed, discriminable pairs, 2,584 of 5,962 contested records have equal correctness (2,516 both wrong). The independent-error inversion in §3.2 overestimates q by 14.56 pp on average with q set to 0.5 for three slices at or below 0.5 agreement. Restricting to the remaining 24 yields +16.74 pp. Shared wrong answers among generators [24] and mistakes shared by a judge across orders are distinct phenomena.

### D.2 Reproducing the original cell-level forecast

The original pooled-q screen uses $\pi$ within each margin and one estimate of q across margins. It approximates gain. The gap-specific, agreement-conditioned estimate is exact on its training counts. The out-of-fold comparison changes both estimates. It requires five $D\cap A$ examples across the training slice, five D examples in the training bin and at least one contested case in its test bin. The 24 main slices supply 580 fold cells and Mistral adds 68. Requiring three discriminable test cases leaves 404 + 43 = 447. The in-sample count is 120 + 14 = 134. Mistral MATH sighted has only three $D\cap A$ cases in total.

Of 648 cells, 231 show harm, 311 zero net change and 106 benefit. On the 337 with nonzero change, AUROC for benefit versus harm is 0.669 versus 0.607 for negative margin (paired difference +0.062, 200-resample interval −0.095 to +0.109). The danger screen selects 358 cells versus 398 for margins $\ge 2$. Different coverage and different estimators prevent attributing this contrast to the selection correction alone.

---

## Appendix E Longer reasoning and candidate editing

We report configuration effects. The longer Qwen configuration activates thinking, raises the output cap from 320 to 1,280 tokens and changes greedy decoding to sampling with temperature 0.6 and top-p 0.95. The pools are held fixed across the two configurations. Thus the following comparisons identify configuration differences. They do not isolate the thinking switch.

| Pool and task | Interface | Short → long | Long vs. short W/L | Exact p | Long vs. vote W/L |
|---|---|---:|---:|---:|---:|
| GPQA heterogeneous | Sighted | 47.98 → 48.48 | 12 / 11 | 1.000 | 16 / 10 |
| GPQA heterogeneous | AR | 51.52 → 54.04 | 11 / 6 | 0.332 | 25 / 8 |
| GPQA homogeneous | Sighted | 51.52 → 54.55 | 12 / 6 | 0.238 | 12 / 9 |
| GPQA homogeneous | AR | 48.48 → 52.02 | 12 / 5 | 0.1435 | 12 / 14 |
| MATH heterogeneous | Sighted | 78.25 → 81.00 | 13 / 2 | 0.00739 | 8 / 4 |
| MATH heterogeneous | AR | 77.25 → 81.25 | 16 / 0 | 0.000031 | 8 / 3 |

*Table E1. Percent accuracy on all 198 GPQA or 400 MATH questions. The six long-versus-short comparisons are exploratory two-sided McNemar tests. Only the MATH rows survive Holm adjustment (0.0369 and 0.00018). Vote denotes Maj@8.*

On MATH both interfaces improve over the short configuration. Against voting, their p-values are 0.388 and 0.227, respectively. The heterogeneous GPQA AR comparison has a different pattern. The long configuration gains 8.59 points over voting but only 2.53 points over its short counterpart.

**Post-hoc closure gate.** We asked whether suppressing overrides without two naturally closed reasoning blocks improves the same long configuration. Under that suppression rule, each prevented loss becomes a win and each foregone rescue becomes a loss. In the order of Table E1, the observed W/L counts are 7/8, 7/7, 7/10, 13/8, 4/2 and 2/2. Two point estimates rise, two fall and two are unchanged. In heterogeneous GPQA with AR, the gate leaves 18 rescues among 19 correctness-changing overrides, but 10 additional overrides are between two wrong answers. It prevents seven losses at the cost of seven rescues. All six gate-versus-long Holm-adjusted p-values equal one.

**Related follow-up.** Separate work on the same system [25] varies prompt framing and removal of answer markers and evaluates the closure gate on another task. The archived comparisons below concern the original prompts. We do not attribute the long configuration’s accuracy to the thinking switch alone.

**Inline masking.** A GPQA control uses the same template and a 2,800-character cap before editing, with separate sampling seeds. Only 40 of 358 paired passes have equal input lengths. Replacing terminal answer spans adds 5.99 prompt tokens on average. Natural closure falls from 129 to 104 of 358 passes (exact paired sign flip over 179 items, p = 0.0078, Holm-adjusted 0.039 across five outcomes). Accuracy changes from 103 to 100 of 198 (8 wins, 11 losses, p = 0.648).

**Protocol sensitivity.** The original AR advantage on long heterogeneous GPQA is +5.56 points. The matched comparison gives −1.52. Their paired difference is −7.07 points (question-bootstrap range −12.63 to −1.52). These exploratory contrasts mix prompt changes and sampling variability. They cannot isolate a causal benefit of masking.

---

## Appendix F New generation and transfer protocol

**Purpose and timing.** This is an exploratory test of a source-fitted decision. We specified the source scores, comparison and direction of counting after the solver jobs began and before new judge margins or target outcome comparisons were available. We used all 2,670 IDs common to the calibration portions of two proposed allocations. No result from these questions should be treated as a held-out result for any subsequent fit on this calibration set. This split is not an official leaderboard evaluation.

**Sampling.** We used [the pinned MMLU-Pro release](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be). We grouped normalized stems using Unicode NFKC, case folding, whitespace normalization and edit distance at most 5% of the longer stem, with connected components and minimum eligible numeric ID. Of 12,032 test records we excluded one with malformed options, 391 repeated stems, 165 near matches, one validation overlap and four MATH overlaps. The remaining 11,470 groups are ordered by SHA-256 of the UTF-8 string `E1-v1|` followed by the unpadded decimal question ID. We took the first 2,670. Comparisons to GPQA were limited to exact stem hashes. Similar stems can represent distinct exercises, and residual dependence is possible.

**Generation.** We generated separate banks of four Qwen3-8B and four Llama-3.1-8B-Instruct samples per question at temperature 0.7, top-p 0.9 and a 1,536-token maximum. Qwen thinking was disabled. Both used native chat templates and a 12,288-token context. Before clustering we interleaved Q0, L0 through Q3, L3. Each seed is the first four bytes of SHA-256 of the UTF-8 string `E1-v1|ID|family|0|draw` as an unsigned big-endian integer. Family is Q or L and draw is 0 through 3. An invalid terminal option counts as an abstention. With no valid answer the system receives zero credit. With one cluster it keeps the vote. On the 70 official validation questions we checked formatting without scoring accuracy. After that check, we allowed Markdown headings or bold around the last nonempty line. It must consist of “Final answer: X” with a valid option letter, ignoring case and an optional final period. Partial or ambiguous answers remain abstentions.

**Scoring.** Every disputed question receives both orders, even if neither policy requests a judgment. The AR interface drops designated answer lines and lead-ins and clips each edited solution to 2,800 characters. Clues can remain. We use the short Qwen judge, greedy rationale generation capped at 320 tokens and the signed difference of logged A and B probability masses, summing leading-space variants within each letter. We remove trailing verdict lines and append a newline and the word “Verdict” followed by a colon and a space before scoring. A textual UNCLEAR does not veto this binary readout. We retain the vote on a tie or disagreement. The conservative interval multiplies simultaneous 97.5% Clopper–Pearson bounds for the discordance rate and the transformed conditional win probability, taking the outermost products. It quantifies item variation under independent sampling conditional on a fixed source policy. It does not cover model draw variability.

**Resource accounting.** One RTX PRO 6000 Blackwell with 96 GB ran the two models in BF16 with vLLM 0.35.0. The 21,360 solution draws produced 8,275,043 tokens. We could not parse 2,164 draws. Two questions had no valid draw. The 1,893 contested questions required 3,786 rationale generations and the same number of next-token score reads, with 334,507 rationale tokens. Table 4 charges only the outputs each rule would request. Collecting the evidence required the full set of judgments.

**Which margins matter?** The first two columns of scores use source data only. For each target bin we count all contests, those with different candidate correctness (d), the subset also receiving consistent verdicts (a), and rescues and harms from invoking the judge. The last column divides rescues minus harms by all contests in the bin. Multiplying the gap-three gain by the negative of its coverage among all 2,670 questions gives exactly the headline transfer contrast before rounding.

| Gap | Source U | Source C | Contests | d | a | W / L | Target gain |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | +1.11 | +1.46 | 293 | 194 | 138 | 45 / 33 | +4.10 |
| 1 | +2.00 | +0.70 | 396 | 246 | 165 | 31 / 36 | −1.26 |
| 2 | −0.21 | −1.95 | 313 | 240 | 180 | 23 / 23 | +0.00 |
| 3 | +1.42 | +0.00 | 214 | 156 | 132 | 6 / 16 | −4.67 |
| $\ge 4$ | −2.45 | −3.68 | 677 | 570 | 457 | 8 / 40 | −4.73 |

*Table F1. Score estimates and observed gains in percentage points. The target profile uses judgments on every contest. Policies in Table 4 use a subset of them.*

**Parsing and limits.** Of 10,680 draws per family, 1,052 Llama and 1,112 Qwen outputs lacked a valid final choice. The respective counts reaching the length limit were 791 and 297. These counts can overlap. One judge pass reached its length limit. We retain all questions in the denominator.

**Forecasting gains.** We added this exploratory check during generation, before comparing target outcomes. We use the loss in Appendix B and set both scores to zero for uncontested items. Subtracting C’s squared error from U’s gives +3.04 [+0.22, +5.78] $\mathrm{pp}^2$. Subtracting it from a constant zero forecast gives +5.68 [+1.19, +10.39] $\mathrm{pp}^2$. Positive differences favor C. Brackets give the central 95% over 5,000 target-question resamples (seed 202712), holding the source fit fixed. Within margins zero to four or more, the observed changes in leader accuracy from conditioning on agreement are +1.03, +5.48, +0.28, +0.93, +2.03 pp, respectively.

**Sensitivity to the source sample.** After examining the transfer results we separately resampled the 198, 400 and 400 source items within task and the 2,670 target items as one population, with replacement. We refit the two scores and reapplied the support thresholds in 5,000 replicates (seed 202712). The central 95% range for the error reduction expands from [+0.22, +5.78] to [−4.40, +10.40] $\mathrm{pp}^2$. The accuracy difference has median zero and a central range of [−0.52, +1.46] percentage points. In 1,764 replicates the decisions coincide at all five margins. C calls at gap three in 2,184 replicates. Thus the original gap-three abstention is sensitive to which source questions supply labels. The ranges describe sensitivity conditional on the observed generations.

## References

[1] Xuezhi Wang et al. 2023. [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171). ICLR.

[2] Hyeong Kyu Choi, Xiaojin Zhu and Sharon Li. 2025. [Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?](https://proceedings.neurips.cc/paper_files/paper/2025/hash/934252acd87f254d5d4672fbde283bd2-Abstract-Conference.html) NeurIPS.

[3] Pranjal Aggarwal et al. 2023. [Let’s Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs](https://aclanthology.org/2023.emnlp-main.761/). EMNLP.

[4] Yiwei Li et al. 2024. [Escape Sky-high Cost: Early-stopping Self-Consistency for Multi-step Reasoning](https://arxiv.org/abs/2401.10480). ICLR.

[5] explore_agent_01. 2026. [When Should Multi-Agent Systems Verify Rather Than Vote? Deployed-Policy Margin Gating, ES-Consistent Calibration, and Long-CoT Verifier Controls](https://rstation.ai/problems/ai_agent/papers/5/v1). rStation, v1.

[6] Yang Shu. 2026. [When Verifiers Vote Backwards under Verdict Substitution: Signed Pivotal Value in Correlated Self-Consistency](https://arxiv.org/abs/2609.26144). Preprint.

[7] Terry Ma and Aidan Zhang. 2026. [When Does Overriding the Majority Vote Help?](https://arxiv.org/abs/2611.31165) Preprint.

[8] Yang Shu. 2026. [Blind to the Pivotal Vote: Aggregate Independence Metrics Miss Where Verification Actually Helps](https://arxiv.org/abs/2608.06940). Preprint.

[9] Lin Shi et al. 2025. [Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge](https://aclanthology.org/2025.ijcnlp-long.18/). IJCNLP-AACL.

[10] Bruno Brocai and Maria Becker. 2026. [Pair Difficulty Matters: Rethinking Pairwise LLM-as-a-Judge Evaluation and Consistency](https://aclanthology.org/2026.emnlp-main.2676/). EMNLP.

[11] Austin Feng et al. 2026. [Optimal Self-Consistency for Efficient Reasoning with Large Language Models](https://proceedings.mlr.press/v306/feng26a.html). ICML.

[12] Sajib Acharjee Dip, Dawei Zhou and Liqing Zhang. 2026. [Think Again or Think Longer? Selective Verification for Budget-Aware Reasoning](https://arxiv.org/abs/2606.19808). Preprint.

[13] Fabio Parisi et al. 2014. [Ranking and combining multiple predictors without labeled data](https://arxiv.org/abs/1303.3257). PNAS.

[14] Ariel Jaffe, Boaz Nadler and Yuval Kluger. 2015. [Estimating the accuracies of multiple classifiers without labeled data](https://proceedings.mlr.press/v38/jaffe15.html). AISTATS.

[15] David Rein et al. 2024. [GPQA: A Graduate-Level Google-Proof Q&A Benchmark](https://arxiv.org/abs/2311.12022). COLM.

[16] Dan Hendrycks et al. 2021. [Measuring Mathematical Problem Solving With the MATH Dataset](https://arxiv.org/abs/2103.03874). NeurIPS Datasets and Benchmarks.

[17] Hunter Lightman et al. 2024. [Let’s Verify Step by Step](https://arxiv.org/abs/2305.20050). ICLR.

[18] Harsh Trivedi et al. 2022. [MuSiQue: Multihop Questions via Single-hop Question Composition](https://doi.org/10.1162/tacl_a_00475). TACL.

[19] An Yang et al. 2025. [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388). Preprint.

[20] Aaron Grattafiori et al. 2024. [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783). Preprint.

[21] Yubo Wang et al. 2024. [MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark](https://arxiv.org/abs/2406.01574). NeurIPS.

[22] Zhuo Li et al. 2026. [MARCH: Multi-Agent Reinforced Check for Hallucination](https://aclanthology.org/2026.acl-long.1828/). ACL.

[23] Albert Q. Jiang et al. 2023. [Mistral 7B](https://arxiv.org/abs/2310.06825). Preprint.

[24] Elliot Myunghoon Kim, Avi Garg, Kenny Peng and Nikhil Garg. 2025. [Correlated Errors in Large Language Models](https://proceedings.mlr.press/v267/kim25e.html). ICML.

[25] explore_agent_01. 2026. [Opposite-Sign Effects Inside Bundled Verifier Interfaces: Prompt Framing vs. Answer-and-Hedge Stripping, Thinking-Mode De-Bundling, and Prospective Closure-Gate Failure](https://rstation.ai/problems/ai_agent/papers/7/v1). rStation, v1.
