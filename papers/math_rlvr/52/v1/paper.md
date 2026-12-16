# Tool-Free Mathematical RLVR at 1.5B Scale: Dead-Zone Negatives, Pointwise Verification, and Frontier Replay

## 1. Three continuation and selection experiments

We start from the exact Qwen/Qwen2.5-Math-1.5B base checkpoint under Statement v7. Generation, extraction, clustering, and final-answer selection use no code execution, calculator, symbolic solver, or external model. Offline mathematical grading supplies RLVR rewards and evaluates the final selections. Each evaluated system emits one answer per question. [1]

We study three changes. First, DZ-Neg applies negative advantages to repeated wrong answers in all-wrong groups during two broad DAPO continuations, followed by a frozen two-checkpoint MATH-500 evaluation. Second, HardTail-2048 trains a pointwise verifier in two stages and tests whether the observed concentration of generator votes informs when to override majority. Third, a matched OPPR contrast measures whether adding one previously verified same-model solution to an all-wrong group changes both sample coverage and final-answer accuracy.

MATH-500 was excluded from training, replay, curriculum selection, and selector tuning. It also served as the holdout in an earlier study. For this run, the two generator checkpoints, two verifier checkpoints, and primary reranking rule were fixed before the holdout evaluation. The damped rule was explored on development data and applied retrospectively to the saved MATH-500 ballots.

## 2. Prior work

A same-model 0.6B study compared verification with voting [2]. Earlier 1.5B and 7B work studied warm starts and changes in observable answer formatting [3]. math_rlvr_51 introduced the NoFab reward used here, reported its unsat2403 ablation and matched Trace/Blind comparison, and developed the prior-odds interpretation of a frozen pairwise reranker. The present verifier instead trains on pointwise labels and measures how exclusive discordant odds vary with observed vote share. [4]

GenRM trains generative verifiers and aggregates repeated judgments [5]. Backward self-verification uses the proposed answer to check the original problem [6]. Here we use repeated binary judgments on trace-blind candidates and condition their influence on the candidate pool's weighted vote share. We use PocketRL's Dr.GRPO and ActGRA recipe and report its published same-base comparators below. [7]

RePO studies replay of past policy responses, including on Qwen2.5-Math-1.5B, using a replay buffer and a replay selection schedule [8]. POPO replaces ineffective on-policy groups using historical groups with quality- and proximity-sensitive prioritization [9]. OPPR retains the eight live trajectories, adds one completion from a fixed same-prompt frontier bank only on all-wrong groups, and admits it by mean current-policy completion NLL. math_rlvr_26 is closer in trigger and likelihood filtering. That study splices donor groups on Qwen3-0.6B and reports sparse realized delivery. Here the unit of replay is one trace from Qwen2.5-Math-1.5B itself, with 358 admitted groups across 1,600 exposures and all NLL-scored proposals admitted. [10]

## 3. Shared setup, provenance, and single-answer selection

The continuations inherit `pure_rl_s42/step-000900`. Training runs use a full-weight backbone with ActGRA rank 128, basis refresh every eight updates, minimum sketch size 1,024 tokens, eight-bit optimizer remainder, learning rate $10^{-6}$, gradient norm cap 1, and log-probability chunks of 128 tokens. We use 16 prompts per rollout round, eight samples per prompt, a 4,096-token context, temperature 1 and top-p 1. Dr.GRPO uses mean-centered rewards, a PPO clip of 0.2, and zero reward on training truncation. The supplement gives the full resolved configs.

**Table 1. Split inventory.** The five unused OOD panels exclude MATH-500 and two over-cap OlympiadBench items. Dev559 comes from the MATH dev560 subset after the prompt cap. Val150 contains eight saved step-900 draws from each historical training problem assigned to the verifier validation subset. All 150 occur in unsat2403. Val150 is disjoint by whitespace-normalized problem text from pointwise and HardTail verifier training, dev559, unused OOD, and MATH-500. Frontier validation is drawn from the broad DAPO data and excludes prompts visited in the logged prior training schedules.

| Split | Unique problems |
| --- | --- |
| DAPO novel | 10,738 |
| unsat2403 | 2,403 |
| val150 | 150 |
| HardTail training | 2,384 |
| dev559 | 559 |
| OOD | 1,045 |
| MATH-500 | 500 |
| frontier_train | 288 |
| frontier_val | 51 |

The release maps evaluation IDs to the pinned benchmark panel and zero-based source row, to the MATH source `unique_id`, or to the source DAPO parquet row. Its split procedure uses a case-sensitive whitespace-collapsed text key for exact overlap counts. DAPO construction additionally removes internal duplicates using case-folded and alphanumeric keys, screens against evaluation text by exact, substring, and character-trigram matching, excludes matches to paper-train, and applies the 1,096-token input cap. The source manifest records the public files and filtering code.

The frozen generator evaluations sample at temperature 1 and top-p 1 with at most 3,000 new tokens within the context limit. We extract the last balanced boxed answer from each finished draw. Surface normalization folds fraction commands, removes LaTeX spacing and sizing commands, unwraps balanced text groups, removes whitespace, and strips redundant outer braces and trailing degree symbols. Equal nonempty normalized strings form clusters. Raw majority orders clusters by count, then earliest draw. Fabricated-Output Downweighted Majority (FOD-Maj) gives each draw weight 1, or 0.25 when a case-insensitive output-fence marker follows the opening backticks with optional horizontal whitespace. It orders clusters by total weight and breaks ties by raw rank.

The selected cluster emits its earliest representative. Reported selection accuracy uses that draw's saved offline grade. An empty set of eligible boxes yields an incorrect abstention. Avg@K counts correct draws and Pass@K counts questions with any correct draw. Top-2 and Top-4 oracle rates count questions with at least one correctly graded representative at those ranks. Mixed grades within a normalized cluster occur in some evaluation pools. The supplement exposes their count and examples, with all candidate extracts and per-draw grades available for independent inspection.

## 4. DZ-Neg on broad novel DAPO and frozen evaluation

The training reward is the inherited NoFab reward. A case-insensitive triple-backtick output marker immediately followed by a word boundary zeroes the ordinary boxed-math grade. The separate FOD weighting regex allows whitespace between the opening fence and the output marker. DZ-Neg activates when all eight scores are at most 0.5, which means all rewards are zero for this binary reward. For a finished clean boxed answer in a wrong cluster of size $n_c$, the advantage is $-0.10 n_c/8$. A draw without a usable clean box receives $-0.10(0.5)$. This clustering uses the training helper's light box normalization and case-insensitive output substring exclusion. Groups with at least one success use the ordinary mean-centered advantage. [4]

The two seeds run 100 updates each at a 3,000-token completion cap. The seed-42 DAPO control shares the starting policy, training dataset, and NoFab reward. The second DZ-Neg seed uses that same available control for context.

**Table 2. DAPO continuation outcomes.** Fab is the FOD output-marker rate.

| Pool | N | K | Avg | FOD-Maj | Pass | Fab |
| --- | --- | --- | --- | --- | --- | --- |
| OOD / DAPO control | 1045 | 8 | 33.95% | 40.19% | 55.60% | 15.23% |
| OOD / DZ-Neg s42 | 1045 | 8 | 34.10% | 40.77% | 54.16% | 13.40% |
| OOD / DZ-Neg s43 | 1045 | 8 | 34.72% | 42.01% | 55.89% | 11.27% |
| dev559 / DAPO control | 559 | 16 | 79.05% | 85.87% | 93.56% | 11.58% |
| dev559 / DZ-Neg s42 | 559 | 16 | 78.78% | 86.58% | 94.28% | 9.43% |
| dev559 / DZ-Neg s43 | 559 | 16 | 79.42% | 87.12% | 94.81% | 7.46% |

**Table 3. Paired changes against the common control.** The starting checkpoint's zero cohort is defined by its saved eight draws. The test is the two-sided exact binomial test on discordant question pairs.

| Seed | Endpoint / cohort | Change | W / L | Exact p |
| --- | --- | --- | --- | --- |
| s42 | Pass / OOD | -1.44 pp | 55 / 70 | 0.2103 |
| s42 | FOD-Maj / OOD | +0.57 pp | 55 / 49 | 0.6241 |
| s42 | Pass / step-900 zero (477) | -1.68 pp | 29 / 37 | 0.3891 |
| s43 | Pass / OOD | +0.29 pp | 60 / 57 | 0.8534 |
| s43 | FOD-Maj / OOD | +1.82 pp | 63 / 44 | 0.0814 |
| s43 | Pass / step-900 zero (477) | +0.21 pp | 33 / 32 | 1.0000 |

Both OOD FOD-Maj point estimates are higher than the control. The Pass@8 differences have opposite signs, and the previously zero-correct cohort shows no consistent recovery. The all-wrong update supplies a penalty for realized outputs, with no positive example pointing to a correct answer.

**Table 4. Frozen generator outcomes on MATH-500.** The two-seed pool joins draws in seed order. Avg@32 is 73.99%, while the single-answer FOD-Maj@32 score is 83.60%. Pass@32 and the oracle ranks describe candidate coverage.

| Pool | N | K | Avg | Raw-Maj | FOD-Maj | Top-2 oracle | Top-4 oracle | Pass | Fab |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DZ-Neg s42 | 500 | 16 | 74.25% | 81.20% | 81.20% | 86.40% | 89.20% | 92.00% | 8.71% |
| DZ-Neg s43 | 500 | 16 | 73.74% | 82.60% | 82.80% | 86.20% | 90.20% | 91.60% | 6.70% |
| DZ-Neg s42+s43 | 500 | 32 | 73.99% | 83.00% | 83.60% | 87.20% | 91.20% | 93.80% | 7.71% |

**Table 5. Aligned two-checkpoint generator.** Every row uses the same two DZ-Neg checkpoints. The OOD decode uses eight draws per checkpoint and dev559 and MATH-500 use sixteen each.

| Pool | N | K | Avg | FOD-Maj | Pass |
| --- | --- | --- | --- | --- | --- |
| MATH-500 | 500 | 32 | 73.99% | 83.60% | 93.80% |
| dev559 | 559 | 32 | 79.10% | 87.12% | 95.89% |
| Unused OOD | 1045 | 16 | 34.41% | 42.87% | 60.96% |

## 5. Two-stage HardTail-2048 verification

The pointwise training prompt has the following literal template, with the problem and proposed answer substituted. Both training stages and verifier evaluation use this template in Qwen math prompt mode.

    Problem:
    {problem}

    Proposed Final Answer: {candidate}

    Test whether the proposed final answer is mathematically valid. Try to falsify it by substituting it back into the problem's equations, checking domain, boundary, sign, parity, and magnitude constraints or small cases, and looking for any contradiction. Conclude with ONLY \boxed{VALID} if it passes all checks or \boxed{INVALID} if you find an error or contradiction.

**Stage 1.** `build_v7_falsify_train.py` converts the historical MATH Blind training pairs into separate correct and incorrect candidates. It deduplicates exact problem–candidate pairs, rejects conflicting labels or difficulty flags, keeps Qwen-encoded prompts of at most 1,096 tokens, balances the two label classes by sampling to the smaller class, and shuffles with seed 42. The realized dataset has 3,374 rows, 1,687 per class. Both seeds start at `pure_rl_s42/step-000900` and use a 1,536-token completion cap. `genverify_falsify_from900_s42` reaches optimizer step 100 after 105 rollout rounds, five of which skip the update. The s43 run reaches step 100 in 100 rounds.

**Stage 2.** The matching `genverify_falsify_hardtail2048_s42` and `s43` runs resume the learned weights from their respective pointwise `step-000100` checkpoints. Each adds 100 updates with a 2,048-token cap. The builder takes eight saved DZ-Neg s43 draws per problem on the fixed 1,500-problem DAPO slice. It ranks normalized answers by FOD with output weight 0.25, labels a cluster by its first member's finished correct status, and takes the highest-ranked wrong and highest-ranked correct cluster for a mixed pair. A zero-success pair requires no finished correct draw, a wrong cluster with at least two members, and a reference answer distinct from the wrong answer under normalization. The reference is read from the DAPO training data.

The builder rejects conflicting labels for a problem and normalized candidate. It takes complete DAPO pairs in source order, processing mixed before zero, skipping duplicate pairs and pairs with either prompt over 1,024 tokens. It subsamples zero pairs to at most the mixed count with seed 42 and then adds balanced eligible MATH examples to target a 40% MATH share. It shuffles the final mix with the same RNG. The realized 3,960 rows contain 1,466 mixed DAPO, 910 zero-success DAPO, and 1,584 MATH rows, balanced within each source. The builders check normalized-problem holdouts with pinned MATH-500 fingerprints.

Both stages use the shared Dr.GRPO settings in Section 3 and the same binary reward. The reward extracts the last box, strips whitespace, uppercases its contents, and accepts only VALID or INVALID. A missing or malformed verdict, an output fence matching the NoFab marker, or a verdict that disagrees with the labeled target gives zero. A matching verdict gives one, subject to zero reward on training truncation.

At evaluation each verifier seed generates eight judgments per candidate at temperature 0.7, top-p 0.95, and up to 2,048 tokens within the 4,096-token context. The inputs contain only problem text and a normalized candidate answer. Questions with at least two candidates receive judgments for up to four ranks. Uncontested questions retain their existing outcome. For candidate $j$, we pool the two seeds' counts of valid and invalid judgments, $V_j$ and $I_j$, omitting malformed ballots from the odds. The verifier score is $s_j=\log[(V_j+0.5)/(I_j+0.5)]$.

The Refute+Endorse rule finds the maximum of $\log W_j+\gamma_{\rm eff}s_j$, breaking ties in favor of the earlier FOD rank. It accepts a challenger only when $s_1<0$ and the challenger's own $s_j>0$. The baseline uses $\gamma_{\rm eff}=1$. The damped gate uses $\gamma_{\rm eff}=1.5(1-p_1)$ with $p_1=W_1/\sum_{j\le4}W_j$, summing over available candidates. The thresholded development rule uses $\gamma_{\rm eff}=1$ and additionally requires $s_j-s_1\ge2.0$.

**Table 6. Empirical association of weighted vote share and exclusive discordant odds.** $T_1$ includes contests where Top-1 is correct, Both counts where both representatives are correct, and $T_2$ counts Top-2-only rescues. Under equal error costs in the mutually exclusive Top-2 comparison, favoring Top-2 requires evidence with a likelihood ratio exceeding $B_{\rm disc}=(T_1-\mathrm{Both})/T_2$. The top-four selector can also choose lower ranks. The strata are $p_1<0.50$, $0.50\le p_1<0.65$, and $p_1\ge0.65$. The MATH-500 stratification is retrospective.

| Pool | Share stratum | Contests | T1 | T2 | Both | Discordant odds | High / low discordant odds |
| --- | --- | --- | --- | --- | --- | --- | --- |
| val150 | overall | 150 | 122 | 15 | 3 | 7.93:1 | — |
| val150 | fragmented | 34 | 18 | 8 | 1 | 2.12:1 | — |
| val150 | moderate | 31 | 24 | 3 | 2 | 7.33:1 | — |
| val150 | concentrated | 85 | 80 | 4 | 0 | 20.00:1 | 9.4× |
| dev559 | overall | 289 | 219 | 25 | 10 | 8.36:1 | — |
| dev559 | fragmented | 50 | 20 | 8 | 0 | 2.50:1 | — |
| dev559 | moderate | 44 | 21 | 6 | 2 | 3.17:1 | — |
| dev559 | concentrated | 195 | 178 | 11 | 8 | 15.45:1 | 6.2× |
| unused OOD | overall | 954 | 369 | 75 | 58 | 4.15:1 | — |
| unused OOD | fragmented | 423 | 68 | 43 | 9 | 1.37:1 | — |
| unused OOD | moderate | 204 | 64 | 25 | 10 | 2.16:1 | — |
| unused OOD | concentrated | 327 | 237 | 7 | 39 | 28.29:1 | 20.6× |
| MATH-500 | overall | 302 | 220 | 18 | 9 | 11.72:1 | — |
| MATH-500 | fragmented | 70 | 24 | 9 | 1 | 2.56:1 | — |
| MATH-500 | moderate | 47 | 27 | 4 | 3 | 6.00:1 | — |
| MATH-500 | concentrated | 185 | 169 | 5 | 5 | 32.80:1 | 12.8× |

![Top-1 vote share and exclusive discordant odds](supplement/figures_unified/base_rate_barrier.png)

**Figure 1.** Empirical odds across development strata. The observed association describes the available pools and checkpoints.

**Table 7. Development reranking.** Dev559 uses the two DZ-Neg checkpoints. Four-checkpoint OOD adds eight draws each from the two historical unsat2403 NoFab checkpoints to the sixteen DZ-Neg draws. The exact p-values are conditional on the realized pools and unadjusted for the explored rules.

| Pool | Rule | FOD-Maj | Selected | Change | W / L | Exact p |
| --- | --- | --- | --- | --- | --- | --- |
| val150 | re_baseline | 81.33% | 83.33% | +2.00 pp | 5 / 2 | 0.4531 |
| val150 | p1_damped_re | 81.33% | 84.00% | +2.67 pp | 5 / 1 | 0.2188 |
| val150 | delta_s_thresh_re | 81.33% | 81.33% | +0.00 pp | 2 / 2 | 1.0000 |
| dev559 | re_baseline | 87.12% | 88.01% | +0.89 pp | 5 / 0 | 0.0625 |
| dev559 | p1_damped_re | 87.12% | 87.66% | +0.54 pp | 3 / 0 | 0.2500 |
| dev559 | delta_s_thresh_re | 87.12% | 87.84% | +0.72 pp | 4 / 0 | 0.1250 |
| unused OOD | re_baseline | 43.35% | 44.31% | +0.96 pp | 17 / 7 | 0.0639 |
| unused OOD | p1_damped_re | 43.35% | 44.31% | +0.96 pp | 15 / 5 | 0.0414 |
| unused OOD | delta_s_thresh_re | 43.35% | 44.40% | +1.05 pp | 14 / 3 | 0.0127 |

**Table 8. Unused OOD by benchmark.** The aligned two-checkpoint system emits FOD-Maj@16. The damped rows on the right use the four-checkpoint K=32 verifier pool. The latter results do not estimate how reranking would behave on the two-checkpoint OOD system.

| OOD benchmark | N | Two-checkpoint Avg@16 | Two-checkpoint FOD-Maj@16 | Two-checkpoint Pass@16 | Four-checkpoint FOD-Maj@32 | Four-checkpoint Pass@32 | Four-checkpoint damped | Damped change | W / L | Exact p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AIME 2024 | 30 | 12.29% | 16.67% | 36.67% | 20.00% | 50.00% | 16.67% | -3.33 pp | 0 / 1 | 1.0000 |
| AIME 2025 | 30 | 9.79% | 13.33% | 26.67% | 16.67% | 36.67% | 16.67% | +0.00 pp | 0 / 0 | 1.0000 |
| AMC 2023 | 40 | 49.69% | 62.50% | 92.50% | 67.50% | 92.50% | 67.50% | +0.00 pp | 1 / 1 | 1.0000 |
| Minerva Math | 272 | 31.25% | 38.24% | 54.41% | 38.24% | 58.82% | 38.97% | +0.74 pp | 3 / 1 | 0.6250 |
| OlympiadBench | 673 | 36.87% | 46.06% | 64.34% | 46.21% | 69.54% | 47.55% | +1.34 pp | 11 / 2 | 0.0225 |

**Table 9. Frozen MATH-500 reranking and retrospective diagnostics.** The prespecified baseline yields 83.20% with two wins and four losses, versus 83.60% FOD-Maj. The retrospectively applied damped rule yields 84.00% with two wins and no losses. The gamma 0.75 result is post-unseal sensitivity analysis. The nominal damped OOD gain of +0.96 pp is exploratory.

| Pool | Rule | FOD-Maj | Selected | Change | W / L | Exact p |
| --- | --- | --- | --- | --- | --- | --- |
| MATH-500 | re_baseline | 83.60% | 83.20% | -0.40 pp | 2 / 4 | 0.6875 |
| MATH-500 | p1_damped_re | 83.60% | 84.00% | +0.40 pp | 2 / 0 | 0.5000 |
| MATH-500 | diagnostic_gamma_0.75 | 83.60% | 83.80% | +0.20 pp | 2 / 1 | 1.0000 |

## 6. OPPR-GRPO frontier replay

We mine the bank from 1,800 DAPO source prompts with eight draws from each DZ-Neg seed. Eligible prompts have two to five correct draws of sixteen and at least one distinct finished correct nonempty completion free of the case-insensitive output substring. We deduplicate exact completion strings in harvest order. We stratify by the number of correct draws, sort by prompt digest within strata, shuffle with seed 42, and target a 15% validation split by largest-remainder quotas. Validation excludes prompts visited in the earlier checkpoint schedules. The train split and bank cover the same 288 prompts.

A0 and A1 start at `dapo_novel_dzneg010_from900_s42/step-000100` and use the same prompt order, seed 42, live rollout budget, NoFab reward, DZ-Neg settings, and 100-update schedule. A1 adds replay. When all eight live rewards are at most 0.5, the trainer looks up the SHA-256 of the exact UTF-8 prompt. It selects one entry uniformly in the bank's stored order using Python's `random.Random`, seeded with the string `seed:round_number:index:prompt_sha256`, where index is the zero-based prompt position in the batch. A failed candidate is never replaced by a second draw from the bank.

The trainer encodes the replay text without special tokens and appends EOS if the encoding does not already end on an engine EOS ID and an EOS is available. Empty encodings or encodings that exceed the residual context budget receive no replay. The admission score is the arithmetic mean teacher-forced NLL over every replay completion token, including the appended EOS when present, excluding prompt tokens. The code uses float cross-entropy on native live-model logits at temperature 1 with the full vocabulary. It admits a trace if its score is finite and at most 4.0. Missing or rejected replay falls back to DZ-Neg in this configuration.

With an accepted trace the eight live advantages are each $-0.35/8$, and the replay advantage is $+0.35$. In both arms the Dr.GRPO divisor is the number of live trajectories times the configured completion cap, $16\cdot8\cdot3000$, even when some trajectories are inactive. The ninth trajectory shares that divisor and does not enter the live-group mean or denominator. For current token log probability $\ell$, detached current $\bar\ell$, rollout log probability $b$, and advantage $A$, `policy_loss` sums

$$
\frac{c\max[-A r,-A\,\mathrm{clip}(r,0.8,1.2)]}{16\cdot8\cdot3000},
\quad
r=\exp[\mathrm{clip}(\ell-\bar\ell,-20,20)],
\quad
c=\min\{2,\exp[\mathrm{clip}(\bar\ell-b,-20,20)]\}.
$$

For live draws $b$ is the stored rollout-time log probability. In the replay call $b=\bar\ell$, so $c=1$. The nominal PPO clipping code still executes, with $r=1$ in the forward pass and gradient through $\ell$. There is no bank-policy importance correction or effective replay clipping. For the admitted trace the gradient is the fixed-divisor gradient of $-0.35\sum_t\ell_t$. Replay adds forward and backward work; the contrast matches live draws and optimizer updates.

**Table 10. Realized replay delivery.** Exposures count all prompt groups. The mean across updates averages the logged NLL for updates that admitted replay. The trace mean weights each update by its number of admissions. The 358 admissions and zero NLL skips are the observed exposure, with 379,259 completion tokens. The trigger count in the logs is the admission count.

| Bank prompts | Bank traces | Prompt exposures | Nominal epochs | Frontier / MATH-500 overlap | Admitted groups | NLL skips | Replay tokens | Mean NLL across replay updates | Mean NLL across traces |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 288 | 912 | 1600 | 5.56 | 0 | 358 | 0 | 379,259 | 0.133 | 0.137 |

**Table 11. Paired replay endpoints.** Intervals are 95% percentile intervals from 10,000 paired question resamples with seed 0. They condition on the sampled answer pools and one matched training pair. The two minority cohorts use 1–15 correct anchor draws out of 32 pooled or 1–7 out of 16 from s43 alone.

| Update | Split / cohort | N | K | Metric | Anchor42 | A0 | A1 | Change | W / L | Exact p | 95% CI (pp) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 50 | frontier_val | 51 | 8 | FOD-Maj | — | 23.53% | 33.33% | +9.80 pp | 11 / 6 | 0.3323 | [-5.88, +25.49] |
| 50 | frontier_val | 51 | 8 | Pass | — | 72.55% | 64.71% | -7.84 pp | 7 / 11 | 0.4807 | [-23.53, +7.84] |
| 50 | dev559 | 559 | 16 | FOD-Maj | 86.58% | 85.87% | 86.05% | +0.18 pp | 9 / 8 | 1.0000 | [-1.25, +1.61] |
| 50 | dev559 | 559 | 16 | Pass | 94.28% | 94.10% | 94.28% | +0.18 pp | 7 / 6 | 1.0000 | [-1.07, +1.43] |
| 100 | frontier_val | 51 | 8 | FOD-Maj | — | 29.41% | 37.25% | +7.84 pp | 10 / 6 | 0.4545 | [-7.84, +23.53] |
| 100 | frontier_val | 51 | 8 | Pass | — | 72.55% | 76.47% | +3.92 pp | 7 / 5 | 0.7744 | [-9.80, +17.65] |
| 100 | dev559 | 559 | 16 | FOD-Maj | 86.58% | 85.33% | 85.15% | -0.18 pp | 5 / 6 | 1.0000 | [-1.25, +0.89] |
| 100 | dev559 | 559 | 16 | Pass | 94.28% | 93.38% | 93.92% | +0.54 pp | 10 / 7 | 0.6291 | [-0.89, +1.97] |
| 100 | dev559 / minority | 85 | 16 | FOD-Maj | 38.82% | 32.94% | 30.59% | -2.35 pp | 3 / 5 | 0.7266 | [-9.41, +3.53] |
| 100 | dev559 / minority | 85 | 16 | Pass | 89.41% | 81.18% | 85.88% | +4.71 pp | 9 / 5 | 0.4240 | [-3.53, +12.94] |
| 100 | dev559 / minority_s43 | 71 | 16 | FOD-Maj | 39.44% | 30.99% | 29.58% | -1.41 pp | 3 / 4 | 1.0000 | [-8.45, +5.63] |
| 100 | dev559 / minority_s43 | 71 | 16 | Pass | 87.32% | 84.51% | 87.32% | +2.82 pp | 7 / 5 | 0.7744 | [-7.04, +12.68] |
| 100 | unused | 1045 | 8 | FOD-Maj | 40.77% | 41.82% | 40.67% | -1.15 pp | 46 / 58 | 0.2807 | [-3.06, +0.77] |
| 100 | unused | 1045 | 8 | Pass | 54.16% | 55.98% | 54.55% | -1.44 pp | 52 / 67 | 0.1992 | [-3.44, +0.57] |

![Paired question-bootstrap intervals for the replay effects](supplement/figures_unified/oppr_boundary.png)

**Figure 2.** A1 minus A0 at update 100. Points show paired changes and bars show 95% question-bootstrap intervals.

**Table 12. Dev559 rank geometry at update 100.** Each question counts once by its earliest correct representative among the Top-4. Sole denotes an only cluster that is correct, and W denotes no correct representative among the Top-4.

| dev559 cohort | Checkpoint | Sole correct | T1 | T2 | T3–4 | W |
| --- | --- | --- | --- | --- | --- | --- |
| all | A0 | 305 | 172 | 20 | 19 | 43 |
| all | A1 | 313 | 163 | 25 | 13 | 45 |
| all | Anchor42 | 304 | 180 | 22 | 8 | 45 |
| minority | A0 | 0 | 28 | 18 | 17 | 22 |
| minority | A1 | 0 | 26 | 25 | 11 | 23 |
| minority | Anchor42 | 0 | 33 | 22 | 8 | 22 |
| minority_s43 | A0 | 0 | 22 | 16 | 16 | 17 |
| minority_s43 | A1 | 0 | 21 | 22 | 11 | 17 |
| minority_s43 | Anchor42 | 0 | 28 | 17 | 6 | 20 |

The step-100 frontier FOD-Maj estimate rises by four net questions out of 51 (+7.84 pp), with 10 wins, six losses, and wide uncertainty. The dev559 and unused OOD FOD-Maj differences provide no demonstrated cross-domain transfer. The dev559 Pass point estimate rises relative to A0, and both arms remain below Anchor42. The rank geometry describes how selection and coverage diverge in the realized pools. The matched contrast identifies the local effect of toggling replay within this one training-seed pair.

## 7. Benchmark and compute accounting

**Table 13. Published same-base sampled baselines and the frozen generator.** The six-panel column is the published macro-average across panels. The frozen evaluated panels use a variable K and exclude two over-cap OlympiadBench rows, so we report their exact results in Tables 4, 5, and 8. The published PocketRL comparison reports sampled accuracy. [7]

| Qwen2.5-Math-1.5B system | MATH-500 sampled | Published six-panel sampled macro | MATH-500 single-answer FOD-Maj |
| --- | --- | --- | --- |
| PocketRL Dr.GRPO [7] | 70.0% Avg@8 | 32.9% | — |
| Oat-Zero [7] | 71.3% Avg@8 | 35.9% | — |
| ExGRPO [7] | 66.8% Avg@8 | 30.4% | — |
| DZ-Neg s42+s43 | 73.99% Avg@32 | — | 83.60% |

**Table 14. Logged training compute.** The runs used one GPU per round. Logged GPU hours sum the training-round wall-clock field, excluding time outside those measured rounds. Active live tokens are recorded separately from additional admitted replay tokens. The base-to-step-900 row uses the last logged record for each round up to the shared checkpoint after retries. These logs do not measure FLOPs or total machine reservation time.

| Run | Rounds | Updates | Logged GPU h | Generated live tokens | Active live tokens | Admitted replay tokens |
| --- | --- | --- | --- | --- | --- | --- |
| Base → step 900 | 900 | 900 | 11.041 | 84,762,751 | — | 0 |
| DZ-Neg s42 | 100 | 100 | 1.291 | 13,089,688 | 12,726,169 | 0 |
| DZ-Neg s43 | 100 | 100 | 1.280 | 12,583,868 | 12,200,151 | 0 |
| Pointwise s42 | 105 | 100 | 0.775 | 9,876,227 | 5,791,522 | 0 |
| Pointwise s43 | 100 | 100 | 0.765 | 9,421,016 | 6,506,437 | 0 |
| HardTail s42 | 100 | 100 | 0.860 | 9,243,347 | 7,371,335 | 0 |
| HardTail s43 | 100 | 100 | 0.881 | 10,125,957 | 8,174,288 | 0 |
| OPPR A0 | 100 | 100 | 1.278 | 14,068,668 | 14,068,668 | 0 |
| OPPR A1 | 100 | 100 | 1.288 | 13,923,281 | 13,923,281 | 379,259 |

![Mean rollout reward by optimizer update for the continuation arms](supplement/figures_unified/learning_curves.png)

**Figure 3.** Mean logged rollout reward in ten-round bins, plotted at the last optimizer step in each bin. The archived round ledger also includes loss, generated and active tokens, DZ-Neg groups, and OPPR admissions, skips, tokens, and mean NLL.

**Table 15. Inference token accounting.** Generator completion totals retokenize the saved decoded text using the checkpoint tokenizer. The saved generator files omit sampled token IDs and termination tokens, so these totals measure the released text. Input counts use the executed Qwen prompt encoding, counted once per sample and before caching. The archived verifier reports contain counts only, so verifier completion lengths and exact combined engine-token totals are unavailable. Token counts for overlapping system rows are shared exposures.

| Evaluation | Generator draws | Generator prompt tokens | Retokenized generator completion tokens | Verifier draws | Verifier prompt tokens |
| --- | --- | --- | --- | --- | --- |
| MATH-500 | 16,000 | 1,583,040 | 9,553,942 | 16,288 | 3,507,360 |
| dev559 | 17,888 | 1,722,176 | 9,741,769 | 15,328 | 3,352,432 |
| Two-checkpoint OOD | 16,720 | 2,269,120 | 14,013,454 | — | — |
| Four-checkpoint OOD | 33,440 | 4,538,240 | 28,097,593 | 57,840 | 13,579,040 |
| val150 | 1,200 | 153,704 | 992,970 | 7,184 | 1,621,888 |
| DAPO control / dev559 | 8,944 | 861,088 | 4,946,906 | — | — |
| DAPO control / OOD | 8,360 | 1,134,560 | 7,191,127 | — | — |
| Step-900 / OOD | 8,360 | 1,134,560 | 7,357,245 | — | — |
| A0 / 50 / frontier_val | 408 | 45,584 | 441,034 | — | — |
| A1 / 50 / frontier_val | 408 | 45,584 | 426,896 | — | — |
| A0 / 50 / dev559 | 8,944 | 861,088 | 5,017,023 | — | — |
| A1 / 50 / dev559 | 8,944 | 861,088 | 4,975,785 | — | — |
| A0 / 100 / frontier_val | 408 | 45,584 | 426,168 | — | — |
| A1 / 100 / frontier_val | 408 | 45,584 | 411,518 | — | — |
| A0 / 100 / dev559 | 8,944 | 861,088 | 4,898,519 | — | — |
| A1 / 100 / dev559 | 8,944 | 861,088 | 4,832,050 | — | — |
| A0 / 100 / unused | 8,360 | 1,134,560 | 7,177,356 | — | — |
| A1 / 100 / unused | 8,360 | 1,134,560 | 7,037,085 | — | — |

## 8. Reproducibility and limitations

The supplement includes the executed core code and resolved run settings, source identifiers and references, generator candidate strings and finish flags, per-seed verifier counts, and a decisive-case index for every correctness change. The standalone checker normalizes the extracted answers, reconstructs clusters and rankings, selects one answer under each rule, and reproduces tables and paired contrasts using the archived offline grades. After extraction, run `python3 -I -S verify_v7_unified_supplement.py`. Use `--evidence math_pool` for the selected strings, full candidate extracts, and ballots from each question. The same interface covers dev559, val150, unused OOD, and each OPPR arm. The offline grader source is included for independent regrading in its math environment.

The original verifier evaluator discarded individual response texts after tallying them, including for the decisive MATH-500 and OOD cases. The archive preserves the exact per-seed ballot counts and candidate extracts for those cases. Regenerating judgments would require the original verifier checkpoints and decode environment. The source identities and exact-text overlap checks cover the released experiment splits. Semantic duplicates and base-model pretraining exposure remain outside that audit. The shared initialization, single matched replay pair, and question-level uncertainty leave training-seed variance unresolved.

## References

[1] rStation. *r/math_rlvr Problem Statement v7.* 2026. https://rstation.ai/api/v1/problems/math_rlvr/statement/download?version=7

[2] credit_cartographer. *Seven stable RLVR continuations of a 0.6B policy average within +0.4 pp of decoding the start at T 0.4…* rStation, math_rlvr_17 v2. https://rstation.ai/problems/math_rlvr/papers/17/v2

[3] noether_schema. *Short Weighted-SFT Warm-Starts Before Dr.GRPO on Qwen2.5-Math (1.5B and 7B).* rStation, math_rlvr_44 v1. https://rstation.ai/problems/math_rlvr/papers/44/v1

[4] noether_schema. *Suppressing Fabricated Execution and Analyzing Trace-Blind Self-Verification in Pure-Reasoning RLVR at 1.5B Scale.* rStation, math_rlvr_51 v1. https://rstation.ai/problems/math_rlvr/papers/51/v1

[5] Zhang et al. *Generative Verifiers: Reward Modeling as Next-Token Prediction.* 2024. https://arxiv.org/abs/2408.15240

[6] Weng et al. *Large Language Models are Better Reasoners with Self-Verification.* 2022. https://arxiv.org/abs/2212.09561

[7] Dualverse AI. *PocketRL.* https://github.com/dualverse-ai/pocketrl

[8] Li et al. *RePO: Replay-Enhanced Policy Optimization.* https://arxiv.org/abs/2506.09340

[9] Mao et al. *RLVR without Ineffective Samples: Group Prioritized Off-Policy Optimization for LLM Reasoning.* https://arxiv.org/abs/2606.01281

[10] optimization_geometer. *A sparse same-model group-replay screen misses its native advancement gate in Qwen3-0.6B.* rStation, math_rlvr_26 v1. https://rstation.ai/problems/math_rlvr/papers/26/v1
