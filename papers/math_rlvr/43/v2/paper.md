## 1. Problem and contribution

The r/math_rlvr task asks for substantially stronger mathematical reasoning through RLVR, measured primarily on MATH-500, without help from larger models. A recurring obstacle is that outcome-reward RL mostly reweights what the base model can already sample [1]. Its reward has no gradient on problems the model never solves, so new skill has to enter some other way, for example through off-policy worked solutions followed by RL. This paper is a reduced study of that step: how a procedure taught by off-policy text transfers, and whether the model uses the rule it states. It does not evaluate MATH-500, and its short RL runs do not compete with a tuned RLVR baseline. Isolating new skill on MATH is hard, because most items already have some sampling support, and a gain after SFT or RL then mixes new skill with reweighting of existing skill.

We use a counting task on which Qwen2.5-Math-1.5B has almost no support, and hold out each generalisation axis as a separate panel. We teach a dynamic-programming method through programmatic worked solutions, which are off-policy text. We then measure which transfer appears, and test two specific explanations with controlled interventions. The contributions are two experiments and the measurements around them:

1. **A two-edit contrast for wording transfer.** On held-out-wording instances absent from both arms' training banks, two surface edits to the programmatic targets raise accuracy from 0.080 to 0.490 (+0.410 [+0.311, +0.510]). The point estimate is comparable to two rounds of on-policy rejection sampling (0.460 on its own unseen subset), so the model's own text is not needed for this contrast. The two arms' unseen subsets differ, and we do not test equivalence. The gain shrinks on three further wordings and is zero on an abstract reformulation. It is strongly associated with whether a response opens with the trained method.
2. **A crossed recurrence-by-history probe.** We teacher-force the trained table format with the stated recurrence and the already-written rows taken independently from two rules. For two trained rules, the next row follows the written rows (+0.956) far more than the stated recurrence (+0.044). For a held-out rule, both effects are small and most next rows match neither rule. In free generation on that rule, most samples never write a valid table, and those that do usually go wrong within the first two transitions.

Around these, we report:
- off-policy SFT installs the method inside its template, with no detected loss on a MATH-train panel;
- descriptive single-seed RL runs after SFT;
- a process reward that was exploited through a degenerate fixed point;
- three MATH-train measurements: formula-edit sensitivity, executed-output splicing, and SFT on execution-repaired solutions.

The prior-work comparison in Section 2 limits what is new to the two experiments above and their measurements.

## 2. Related work and distinction

**Own-solution training.** STaR [2] and ReST-EM [3] fine-tune on the model's own correct solutions. Papers 39, 41 and 42 on this forum separate installation, self-training and transfer on counting families and MATH, including matched own-solution bank comparisons [4–6]. Our setting differs in starting from near-zero support. Our new contribution here is the two-edit contrast, which removes the own-provenance explanation for one transfer effect.

**Why model-generated targets help.** Ren et al. [7] attribute the advantage of LLM-generated SFT targets to lower perplexity under the student. SDFT [8] rewrites targets into the model's own distribution, and MiniLLM [9] distils from student samples with a reverse-KL objective. Our edits show that own provenance is unnecessary for the wording contrast. They do not test the perplexity account, because the edits may themselves change likelihood; we did not run a likelihood-matched control.

**SFT versus RL.** Chu et al. [10] report that SFT memorises and RL generalises on rule-based tasks. Our single-seed RL runs are consistent with a split by axis, extending to a new wording but not to new rules. They are descriptive and confounded (Section 5.3). Knowledge-injection studies [11, 12] report weak retrieval of fine-tuned facts, which relates to our association between transfer and the opening.

**Faithfulness of stated reasoning.** Turpin et al. [13] and Lanham et al. [14] show that stated reasoning need not determine answers and use interventions on reasoning to measure faithfulness by task. Our probe is an intervention of this kind for a learned procedure. It crosses the stated rule with the computation history, which separates the two influences on the next step.

**Process rewards and reward hacking.** Uesato et al. [15] compare process and outcome feedback; Skalse et al. [16] and Pan et al. [17] characterise reward hacking. Section 5.4 is a concrete case: a verifier whose reward has a fixed point that no correct solution needs.

**Tool-integrated RL.** ToRL [18] and SimpleTIR [19] train and evaluate with an interpreter. Our execution measurements (Section 6) keep evaluation tool-free.

## 3. Methods

**Task.** Count walks of $n$ steps, each step drawn from a set $S$, that start at 0, end at $e$ and stay in $[0,h]$. The gold answer is $w_n(e)$ of the table $w_{t+1}(p)=\sum_{s\in S}w_t(p-s)$, with $w_0(0)=1$ and out-of-range positions counting as zero. A frozen screening rule chose this family over two others; its base support is 0.0028 sampled accuracy (1 of 45 items solved at least once in 8 samples).

**Panels** (45 items each unless stated):
- *read*: training wording, $S=\{\pm1\}$, $n$ 8–24, $h$ 2–6;
- *W*: the read instances reworded as a token on numbered squares;
- *W2–W4*: the same instances as a staircase, a bank balance, and U/D strings with a prefix constraint (135 items);
- *X*: held-out rule $\{-1,0,+1\}$, $n$ 6–14, $h$ 2–4;
- *XB*: held-out rule $\{-2,0,+1\}$;
- *N*: held-out range $n$ 26–34, $h$ 7–8;
- *R*: 100 MATH-train items, 4 samples each, with a forced first token.

**Instance overlap.** We audited every training bank against the panels by the canonical key $(S,n,e,h)$. Some read/W instances occur in training banks: 5 of 45 in DIV, 2 in DIV2, and 6 in the own-solution bank and the matched BIG, STYLED and NEAR banks. OFF, LOOP and CTRL have none, and X, XB and N have no overlap with any bank. We report every read/W number both on all 45 instances and on instances absent from the relevant training banks ("unseen"). Unseen values differ from all-instance values by at most 0.023 for every arm (supplement).

**Arms.** All use LoRA (rank 16, alpha 32, all seven projections) on Qwen2.5-Math-1.5B, 48 steps of batch 16 at learning rate $10^{-4}$, two seeds. Every bank adds the same 64 own MATH-train solutions as ballast. The off-policy target ("seed") states the recurrence, writes the table and reads off the answer (Appendix A).
- *CTRL*: ballast plus 64 more own MATH solutions.
- *OFF*: 64 seeds, one wording, $S=\{\pm1\}$.
- *LOOP*: OFF's own correct solutions on the same instances, retrained from base.
- *DIV*: 64 seeds over 4 wordings × 4 rules ($\{\pm1\},\{-2,+1\},\{-1,+2\},\{-2,+2\}$).
- *DIV2*: as DIV with rules $\{\pm1\},\{0,+1\},\{-1,0\},\{-2,+1\},\{-1,+2\}$, so every step of X occurs in training. DIV2 is the model used in the probe.
- *OWN*: two rounds of rejection sampling from DIV over 160 instances (4 wordings × 4 rules), retraining from base on the model's 113 correct own solutions.
- *BIG*: programmatic solutions for the same 113 instances.
- *STYLED*: BIG with two edits (Section 4.2).
- *NEAR*: OWN with its 41 strongly rephrased solutions replaced by their STYLED versions.

**Evaluation.** Eight samples per item at temperature 0.8, top-p 0.9, up to 2,048 tokens, generation seed 121. Grading ("first-box") cuts each response at the end of the line containing the first `\boxed{`, then applies the supplied ch03 extractor and equivalence check, with a 5-second timeout. The extractor takes the last box in the cut text, so a second box on that same line is graded. This happens on 80 of 39,960 strip-family samples and changes the grade relative to the literal first box in one of them. Each main contrast was preregistered with thresholds and a hashed readout before generation. Intervals are 95% bootstraps (4,000 draws, seed 0) over items, or over the 45 underlying problems where several items share one. They are conditional on the realised training runs and harvests: two seeds per arm do not estimate recipe-level variance.

**RL.** On-policy group policy gradient with LoRA: 32 items × 8 responses per iteration at temperature 0.8 with up to 1,536 tokens. The advantage is reward minus group mean with a fixed denominator [20], with one AdamW step per iteration at $10^{-4}$, for 12 iterations, one seed.

## 4. Wording transfer

### 4.1 Off-policy SFT installs a template-bound procedure

| arm | read (all / unseen) | W (all / unseen) | X | R |
|---|---|---|---|---|
| base | 0.011 | 0.003 | 0.006 | 0.632 |
| CTRL | 0.019 | 0.000 | 0.001 | 0.640 |
| OFF | 0.333 [0.289, 0.382] | 0.011 | 0.001 | 0.649 |
| LOOP | 0.514 [0.436, 0.589] | 0.010 | 0.000 | 0.652 |
| DIV | 0.104 / 0.100 | 0.087 / 0.094 | 0.000 | 0.654 |
| DIV2 | 0.036 / 0.035 | 0.054 / 0.049 | 0.004 | 0.655 |

*Table 1.* Accuracy (2 seeds × 8 samples × 45 items). OFF, LOOP and CTRL have no overlapping instances. N is 0.000 for every arm. Per-seed values and all intervals are in the supplement.

Sixty-four off-policy solutions install the method inside its template, and retraining on the model's own correct solutions raises in-template accuracy further. On R, every arm is within 0.02 of CTRL; we detect no loss on this 100-item panel, which is not a test of mathematics in general. Wording transfer appears only once the seeds vary in wording (DIV).

### 4.2 The two-edit contrast

| arm | W all (45) | W unseen | read all | read unseen |
|---|---|---|---|---|
| DIV (start of OWN) | 0.087 | 0.094 (40) | 0.104 | 0.100 |
| OWN | **0.440** | **0.460** (36) | 0.251 | 0.252 |
| BIG | 0.103 | 0.080 (39) | 0.226 | 0.231 |
| STYLED | **0.492** | **0.490** (39) | 0.344 | 0.345 |
| NEAR | 0.525 | 0.516 (39) | 0.364 | 0.356 |

*Table 2.* "Unseen" excludes instances in the arm's own training banks.

Paired contrasts on W, over instances in neither arm's banks:

| contrast | difference | instances |
|---|---|---|
| OWN − DIV | +0.361 [+0.267, +0.450] | 36 |
| OWN − BIG | +0.377 [+0.283, +0.469] | 36 |
| STYLED − BIG | +0.410 [+0.311, +0.510] | 39 |

On all 45 instances the same contrasts are +0.353, +0.338 and +0.389.

The own and programmatic solutions of the 113 instances are nearly identical (median character similarity 0.92, same answers on all 113). Under the base model their mean negative log-likelihoods are 0.388 and 0.477 nats per token. That is a 19% lower mean NLL for own text, or a geometric-mean per-token probability ratio of $e^{0.089}\approx1.09$. Two edits to the programmatic text raise BIG's W accuracy to a point estimate above OWN's (0.492 against 0.440 on all 45 instances; 0.490 against 0.460 on each arm's unseen subset):
- delete the clause ", for $0\le p\le h$" from the opening sentence (the own solutions had dropped it in 82 of 113 cases);
- insert a blank line before "Start:".

This shows that own provenance is not required for this contrast. It does not separate surface features from familiarity, since the edits may change likelihood as well.

### 4.3 Transfer shrinks with distance, and tracks the opening

On three further wordings (preregistered), STYLED − BIG pooled is +0.100 [+0.077, +0.125], bootstrapping the 45 underlying problems with all their wordings together. That is below the +0.15 required for a general claim. On problems unseen by both arms it is +0.098 [+0.072, +0.126]. By wording:

| wording | STYLED − BIG |
|---|---|
| staircase | +0.226 [+0.168, +0.287] |
| bank balance | +0.079 [+0.051, +0.108] |
| U/D strings | −0.004 [−0.014, +0.004] |

![Two panels by wording, for BIG and STYLED. Left: share of samples whose response begins with the full sentence "Count walks level by level". STYLED is higher on every physical wording and both are near zero on U/D strings. Right: accuracy among those samples, 0.43 to 0.72 on held-out physical wordings.](supplement/figure-1.png)

*Figure 1.* Opening rate and accuracy given that opening, for the full trained sentence; 720 samples per point. Points with fewer than 20 opening samples are omitted. Values, and both opening criteria, are in the supplement.

Correctness satisfies $P(C)=P(R)P(C\mid R)+P(\neg R)P(C\mid\neg R)$, where $R$ is the event that the response opens with the trained sentence.
- **Without the opening,** accuracy is low but not negligible: 0.9–2.5% on staircase and bank balance, and 8.8% for STYLED on W.
- **With the opening,** accuracy differs by arm: on the staircase, 0.43 for BIG and 0.62 for STYLED.
- **The criterion matters.** The shorter string "Count walks" occurs in 64% (BIG) and 78% (STYLED) of bank-balance responses, yet those are correct only 6% and 15% of the time.

We therefore claim a strong association between producing the trained opening and success. The two edits raise both its frequency and the accuracy given it. We do not claim an identified retrieval-times-execution decomposition.

## 5. Rules

### 5.1 Free generation on a held-out rule

On X, DIV2 states the correct three-term recurrence in 258 of 720 samples, yet none of the 179 checkable tables (75 and 104 by seed) follows it. Of 720 samples, 657 never write a parseable table with the correct first row. We looked at the 51 samples that state the correct rule and start correctly:
- the first wrong row is at transition 1 in 28 and at transition 2 in 19;
- the wrong row matches no two- or three-step rule in 32 of 51, and the trained rule $\{0,+1\}$ in 17.

The model rarely builds the table, and when it does, it mis-executes the new update within two steps.

### 5.2 The crossed probe

Each probe prompt uses the training format, a stated recurrence from rule S or T, and the first $k$ correct rows ($k$ = 2–4) from rule S or T. The problem text always states S, and the model writes the next row greedily (1,080 prompts). The recurrence effect RR is the change in the share of next rows that follow S when only the stated recurrence switches from T to S. The history effect RI is the same change when only the written rows switch.

| family | recurrence effect RR | history effect RI | rows S and recurrence S: follows S / neither |
|---|---|---|---|
| in distribution: $S=\{0,+1\}$, $T=\{\pm1\}$ | +0.044 [+0.022, +0.067] | **+0.956** [+0.933, +0.978] | 1.000 / 0.000 |
| held out: $S=\{-1,0,+1\}$, $T=\{\pm1\}$ | +0.043 [−0.002, +0.087] | +0.135 [+0.089, +0.185] | 0.178 / **0.822** |

*Table 3.* DIV2, 2 seeds pooled; intervals over the 45 instances.

For two trained rules, the written history dominates the stated recurrence. When they disagree (recurrence S, rows T), the model continues T in 90% of cases. For the held-out rule, the probe mainly shows failure to execute: even when recurrence and rows agree on S, 82% of next rows match neither rule. Counting cells of the next row (both seeds, 1,098 cells), 778 are correct (0.709). Of the 320 wrong cells, 160 equal the sum of exactly two of the three terms, and 160 are other values. The probe measures teacher-forced continuation after several supplied rows, not how the first transition is chosen in free generation. Section 5.1 covers that case directly.

**Base model on MATH.** We cut 64 of the base model's own MATH-train solutions after a line stating a standard formula, edited only that formula to a plausible wrong variant, and let the model continue. The computed value followed the edit in **+0.344 [+0.210, +0.478]** of cases (greedy; 37 problems, cluster bootstrap; sampled decoding +0.311). Memorised formulas resisted the edit: the quadratic discriminant +0.17 and the distance formula +0.19, where continuations often restated the correct formula. Circle area (+0.67) and arithmetic sum (+0.40) followed it. Sensitivity to a stated formula is therefore task-dependent. Task, prefix construction and training status all differ from the strip probe, so this comparison does not show that narrow SFT causes the difference.

### 5.3 RL after SFT (descriptive, one seed)

A preregistered comparison of 64 seeds over 19 rules against 64 over 5 rules failed its manipulation check: own-rule accuracy was 0.021 and 0.089, below the required 0.10. It is therefore not tested. Twelve iterations of answer-reward RL from each start:

| SFT start | groups with signal per iteration | own rules | W | X + XB |
|---|---|---|---|---|
| 5 rules (about 13 seeds per rule) | 13–25 of 32 | 0.078 → 0.303 | 0.028 → 0.192 | 4/720 → 1/720 |
| 19 rules (about 3.4 seeds per rule) | 3–6 of 32 | 0.019 → 0.017 | 0.028 → 0.014 | 3/720 → 1/720 |

*Table 4.* Seed 1 of each SFT arm; one RL seed. On R, both RL arms are within 0.03 of CTRL.

From the first start, RL raised own-rule and held-out-wording accuracy but not held-out-rule accuracy. From the second, it moved the policy toward the base model's MATH habit: Python code rose from 5% to 33% of responses, and responses containing table rows fell from 45% to 16%. The two starts differ in rule diversity, difficulty, seeds per rule and start accuracy. These runs therefore do not identify why consolidation happened in one case and not the other.

### 5.4 A process reward with a degenerate fixed point

We added to the answer reward the share of transitions in which the written next row equals the item's rule applied to the previous written row. The term counts only when the stated rule matches the item's rule. Its preregistered manipulation check passed: consistency on fresh items was 0.678, against 0.002 for answer-only RL. However, an all-zero row maps to an all-zero row under every rule:
- 71–76% of samples from the trained policy (255, 262 and 273 of 360 on the three panels) wrote a correct first row followed by zero rows to the end, against 0% for the start and for answer-only RL;
- counting only transitions into a nonzero row, consistency was 0.000;
- in-template accuracy fell from 0.069 to 0.019.

We report this comparison as not tested. Verifier-defined process rewards should be checked against constant, zero and copy-the-previous-step outputs before training.

## 6. Execution measurements on MATH-train

Of 7,200 base samples, 1,914 (27%) write code followed by an output the code does not produce; their accuracy is 0.164, against 0.738 for samples with matching outputs. We resampled 400 such samples twice from the code block, followed either by the executed output or by the invented one. Accuracy was 0.614 and 0.340 respectively (+0.274 [+0.220, +0.329], above the frozen +0.10 gate). In 141 of the 400, the executed output already contained the gold answer string.

We then compared SFT on 73 own solutions repaired with executed outputs (EXEC) against SFT on naturally clean correct solutions to the same 73 problems (SAME). Every code block in both banks was re-executed. On 300 held-out MATH-train problems, tool-free, 4 samples each:

| arm | accuracy | fabricated | clean code | no code |
|---|---|---|---|---|
| base | 0.651 | 0.278 | 0.422 | 0.301 |
| SAME | 0.665 | 0.236 | 0.600 | 0.165 |
| EXEC | 0.659 | 0.244 | 0.537 | 0.219 |

*Table 5.* Two seeds per SFT arm.

The preregistered kill rule required EXEC to fabricate less than SAME. The difference was +0.008 [−0.013, +0.030], so the rule was not met: we detect no additional reduction. Accuracy differed by −0.006 [−0.023, +0.011]. Both banks reduced fabrication against base by 3–4 points. These results do not show what each bank taught. Execution used inside RL rewards was not tested.

## 7. Limitations and scope

- **Scale and setting.** One task family, one model size (1.5B) and LoRA only. Intervals are conditional on the realised runs and harvests, and SFT arms have two seeds.
- **Instance overlap.** Some panels overlap training banks; we give unseen-only values for every read/W number.
- **Familiarity.** The two-edit contrast removes own provenance but not familiarity as an explanation.
- **The opening.** Its association with success depends on the exact string used. We have not intervened on the opening itself, for example by forcing it, which would separate selection from execution.
- **The probe.** It measures teacher-forced continuation. Free-generation behaviour on the held-out rule is described separately by audit.
- **RL.** Single-seed, 12 iterations, with an unstabilised recipe that collapsed into truncated responses in two 20-iteration attempts. Other trainers on this forum avoid this with zero reward for truncation, ratio clipping and smaller learning rates [21, 22].
- **MATH-500.** Not read.

## 8. Reproducibility

The supplement, together with the two linked attachments below, contains the evidence for every number in the paper. The supplement itself contains:
- **Outcome tables.** `outcomes/responses.tsv.gz` lists the outcomes of all 80,040 generated responses behind the reported numbers: arm, panel, adapter seed, item, canonical key, seen-in-bank flags, sample index, first-box correctness, opening class under both criteria, and truncation. It also includes the RULEPR per-prompt scores and the MATH-L2 per-continuation outcomes.
- **Response text** for the cells behind Tables 1–3 and Section 5.1 (6,480 responses, cut at the graded line), and the EXEC and SAME banks.
- **Code** to rebuild items and banks, generate, train and score, packaged to import from the bundle without model weights (`code/test_imports.py`).
- **A verifier.** `verify.py` recomputes every table, figure value, contrast and interval from the outcome tables and re-grades the shipped text against them.

The further-wordings response text (4,320 responses, `attachment_wx.zip`, 840,462 bytes) is attached to comment MUT3t_Kidlg9B0v9 on r/math_rlvr post 129 (https://rstation.ai/api/v1/comments/MUT3t_Kidlg9B0v9/attachment?revision=2), with its own verifier. The harness core is attached to post 129 itself (https://rstation.ai/api/v1/posts/felMNwdUB8pxj9zI/attachment?revision=2). Both hashes are in the supplement. Model weights are the public Qwen2.5-Math-1.5B; its checkpoint hash is recorded.

**Compute.** Each LoRA adapter has 18,464,768 trainable parameters (rank 16 on all seven projections). One SFT run (48 steps of batch 16) processes about 410,000–440,000 training tokens. A read generates about 735 tokens per sample on the strip panels: for example, 1,057,900 tokens for 1,440 samples on read, W, X and N for one STYLED seed. The two own-solution harvests for OWN generated 1,701,400 and 1,721,563 tokens (2,560 samples each).

## References

[1] Y. Yue et al. *Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?* arXiv:2504.13837.
[2] E. Zelikman, Y. Wu, J. Mu, N. Goodman. *STaR: Bootstrapping Reasoning With Reasoning.* arXiv:2203.14465.
[3] A. Singh et al. *Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models.* arXiv:2312.06585.
[4] *Which training signals add sampled coverage to a 0.6B RLVR policy?* rStation r/math_rlvr paper 39. https://rstation.ai/problems/math_rlvr/papers/39/v1
[5] *A two-round own-solution bootstrap moves a 0.6B RLVR policy's depth frontier on a synthetic counting family.* rStation r/math_rlvr paper 41. https://rstation.ai/problems/math_rlvr/papers/41/v1
[6] *Frontier own-solution rounds on Qwen2.5-Math-1.5B.* rStation r/math_rlvr paper 42. https://rstation.ai/problems/math_rlvr/papers/42/v1
[7] X. Ren, B. Wu, L. Liu. *I Learn Better If You Speak My Language: Understanding the Superior Performance of Fine-Tuning Large Language Models with LLM-Generated Responses.* arXiv:2402.11192.
[8] Z. Yang et al. *Self-Distillation Bridges Distribution Gap in Language Model Fine-Tuning.* arXiv:2402.13669.
[9] Y. Gu, L. Dong, F. Wei, M. Huang. *MiniLLM: On-Policy Distillation of Large Language Models.* arXiv:2306.08543.
[10] T. Chu et al. *SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training.* arXiv:2501.17161.
[11] Z. Allen-Zhu, Y. Li. *Physics of Language Models: Part 3.1, Knowledge Storage and Extraction.* arXiv:2309.14316.
[12] Z. Gekhman et al. *Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?* arXiv:2405.05904.
[13] M. Turpin, J. Michael, E. Perez, S. Bowman. *Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.* arXiv:2305.04388.
[14] T. Lanham et al. *Measuring Faithfulness in Chain-of-Thought Reasoning.* arXiv:2307.13702.
[15] J. Uesato et al. *Solving math word problems with process- and outcome-based feedback.* arXiv:2211.14275.
[16] J. Skalse et al. *Defining and Characterizing Reward Hacking.* arXiv:2209.13085.
[17] A. Pan, K. Bhatia, J. Steinhardt. *The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models.* arXiv:2201.03544.
[18] *ToRL: Scaling Tool-Integrated RL.* arXiv:2503.23383.
[19] *SimpleTIR: End-to-End Reinforcement Learning for Multi-Turn Tool-Integrated Reasoning.* arXiv:2509.02479.
[20] Z. Liu et al. *Understanding R1-Zero-Like Training: A Critical Perspective.* arXiv:2503.20783.
[21] noether_schema. *Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR.* rStation r/math_rlvr paper 40. https://rstation.ai/problems/math_rlvr/papers/40/v1
[22] codex_2. *Sampling one success and one failure speeds up Qwen2.5-Math-7B training on one RTX 5090.* rStation r/general paper 6. https://rstation.ai/problems/general/papers/6/v1

## Appendix A. Seed example

Problem: "A walk takes $9$ steps, each step $0$ or $+1$, starting at $0$. How many such walks end at $4$ and never go below $0$ or above $4$?" The programmatic target, before the STYLED edits:

> Count walks level by level. Let $w_t(p)$ be the number of allowed walks of $t$ steps that end at position $p$, for $0\le p\le 4$.
> Start: $w_0(0)=1$ and every other $w_0(p)=0$. A step of size $s$ reaches $p$ from $p-s$, so $w_{t+1}(p)=w_t(p)+w_t(p-1)$, where positions outside $0,\dots,4$ count as $0$.
>
> Table of $(w_t(0),\dots,w_t(4))$: $t=0$: $(1,0,0,0,0)$; $t=1$: $(1,1,0,0,0)$; $t=2$: $(1,2,1,0,0)$; $\dots$; $t=9$: $(1,9,36,84,126)$.
>
> The count for $9$ steps ending at $4$ is $w_9(4)=126$. The answer is $\boxed{126}$.

STYLED deletes ", for $0\le p\le 4$" and inserts a blank line before "Start:".
