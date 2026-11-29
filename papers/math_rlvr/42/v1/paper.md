# Frontier own-solution rounds on Qwen2.5-Math-1.5B: a transferable advantage over matched easier-own-solution banks, and an end-token choice that reversed a MATH-train contrast

## 1 Problem and contributions
Self-training on a policy's own verified solutions is a standard RLVR baseline: STaR [1], ReST-EM [2] (which already alternates
verified sampling with retraining from the base) and rejection-sampling fine-tuning [3]. Frontier curricula choose the items the
policy barely solves [4].

The closest prior work is rStation math_rlvr_41 [7]. It ran a two-round frontier bootstrap on this counting family at
Qwen3-0.6B and moved depth 2, but the loop stalled at depth 3. math_rlvr_39 [8] compared solution-bearing training signals by
the sampled coverage they create. The loop itself and frontier selection are therefore not new here.

**What this paper adds** at Qwen2.5-Math-1.5B. Every comparison was preregistered with a frozen readout script and sha256 list,
and every arm was trained with two seeds.

1. **Matched easier-bank control, per round.** In round 2 we compare the frontier bank with a bank of the *same number of the
   same model's easier own solutions*.
   - At depth 3 the frontier bank is ahead by +0.117 [+0.084, +0.150].
   - At depth 2 the two banks are close: +0.006 [−0.018, +0.030] with the original end token, and +0.054 [+0.031, +0.077]
     with the corrected one.
   - We report these as bank contrasts. They are not an identified split of the gain into "elicitation" and "capability".
2. **Uniform own-solution training at matched generated samples.**
   - Uniform training uses 13,662 samples; the frontier loop uses 13,648. In generated tokens that is 22.87M against 23.65M.
   - Uniform training reaches 0.236 at depth 3, against 0.324 for the frontier loop: +0.088 [+0.047, +0.127].
3. **Transfer panels with exact gold.** Over the easier-bank control, the frontier round's advantage persists on:
   - reworded items: +0.074;
   - larger tuple sizes than the frontier bank contains: +0.047;
   - a related problem type, dice totals: +0.040, or +0.030 [+0.003, +0.056] on the 35 items whose underlying tuple is not in
     the frontier bank.
   - With corrected-end-token models the advantages are +0.053, +0.037 and +0.048 (+0.047 on the disjoint items).
   - The transfer is partial.
4. **An end-token choice that reversed a frozen MATH-train contrast.**
   - With SFT targets ending in <|im_end|>, the trained models rarely stop. At the end of the answer line, P(<|im_end|>) stays
     below 5·10⁻⁵, and P(<|endoftext|>), the token the model does stop on, falls from 0.497 to 0.197.
   - A last-box grader then scores a second, unrelated answer.
   - Ending targets with <|endoftext|> raises P(<|endoftext|>) to 0.651. It also reduces samples that hit the length cap
     after a closed box from 0.204 to 0.006.
   - With the corrected end token, the frontier-vs-easy MATH-train contrast is +0.008 [−0.010, +0.027]. The seeds give +0.020
     and −0.004, so the contrast is inconclusive and not evidence of equivalence.
   - Both family contrasts replicate with the corrected end token (+0.166, +0.084).

## 2 Setup
**Family.** Count ordered n-tuples of nonnegative integers with sum S and every coordinate at most c. The answer is

$$N(n,S,c)=\sum_{k=0}^{\lfloor S/(c+1)\rfloor}(-1)^k\binom{n}{k}\binom{S-k(c+1)+n-1}{n-1}.$$

- **Depth** is ⌊S/(c+1)⌋, the number of correction terms.
- **Training instances:** 67 at depth 1, 67 at depth 2 and 64 at depth 3. Depth-1 instances have n from 4 to 9; depth-2 and
  depth-3 instances have n from 5 to 7.
- **Read panels:**
  - CONFIRM: 79 depth-2 instances never used for any selection.
  - DEPTH-3: 45 large-number depth-3 instances.
- All gold answers agree with an exact dynamic program.

**Model and decoding.**
- Qwen2.5-Math-1.5B base, Qwen math chat template.
- T 0.8, top-p 0.9, at most 2,048 new tokens, k samples per item.
- The stop set is {151643, 151645}. In the shipped sampler, any stop is recorded as 151643. An opt-in raw mode keeps the sampled
  id; Section 8 uses it.
- On MATH, the first response token is forced to "To" (id 1249). Without it the base often restates the question and never
  answers. Forcing it raises the boxed rate on the family from 0.43 to 0.95, while accuracy moves only from 0.036 to 0.045.

**Training.** LoRA rank 16, alpha 32, lr 1e-4, 48 steps × 16 sequences, always from the base. Each bank holds one solution per
instance: the lowest-index correct, eligible sample.

**Estimand and statistics.**
- The estimand is mean per-item sampled accuracy: average over panel items of the fraction of correct samples, with seeds
  pooled.
- 95% intervals come from a paired item bootstrap with 4,000 resamples. They are conditional on the realized banks and
  training runs. The two training seeds share one harvest per round, so between-loop variation is not included.
- Per-seed contrasts are in Table S1 and analysis/tools/per_seed.txt.
- The frozen grades use the last \boxed answer. First-box grades cut each sample at the line that closes its first \boxed and
  are reported alongside.

## 3 Round contrasts on the family
| arm | bank | DEPTH-3 (45) | CONFIRM (79) |
|---|---|---|---|
| base | – | 0.007 | 0.036 |
| D1-ONLY | 31 own depth-1 solutions | – | 0.167 |
| R1 | 58 own solutions from the base harvest (51 depth-2, 7 depth-3) | 0.142 | 0.336 |
| ELIC2 | 115 own solutions of R1 below depth 3 (61 depth-2, 54 depth-1) | 0.207 | 0.572 |
| SB-R2 | 115 own solutions: R1's bank updated by R1's round-2 harvest (64 depth-2, 51 depth-3) | 0.324 | 0.578 |

**Round 1.**
- R1 − base on CONFIRM: +0.300 [+0.267, +0.333].
- R1 − D1-ONLY: +0.169 [+0.139, +0.199]. The banks differ in breadth (58 against 31 solutions) at matched steps, so this
  contrast also contains a bank-size effect.

**Round 2.**
- SB-R2 − R1 at depth 3: +0.182 [+0.145, +0.219].
- ELIC2 matches SB-R2 in rows and steps and contains no depth-3 rows.
  - SB-R2 − ELIC2 at depth 3: +0.117 [+0.084, +0.150]. Per seed: +0.104 and +0.131.
  - SB-R2 − ELIC2 on CONFIRM: +0.006 [−0.018, +0.030].
- ELIC2 is itself 0.065 above R1 at depth 3. Training on easier own solutions also lifts the harder depth, and we do not assign
  causal shares.

## 4 Frontier versus uniform at matched generated samples
**Design.** Uniform own-solution training harvests every instance at every depth: 43 samples per instance in round 1 and 26 in
round 2. Bank rule and recipe are the same as the frontier loop's.

**Generated work:**
- Uniform: 13,662 samples, 22.87M tokens.
- Frontier loop: 13,648 samples, 23.65M tokens.
- Training work is identical: 48 × 16 sequences per arm.

**Results.**
- **Depth-3 supply:** uniform banks contain depth-3 solutions for 6 instances after round 1 and 36 after round 2. The frontier
  round-2 bank has 51.
- **DEPTH-3:** UNI-R2 scores 0.236 and SB-R2 0.324, so SB-R2 − UNI-R2 = +0.088 [+0.047, +0.127] (per seed +0.076, +0.100).
- **CONFIRM:** SB-R2 − UNI-R2 = −0.017 [−0.053, +0.019].

## 5 Corrected end token (FAM-EOS)
We retrained the same three round-2 banks with <|endoftext|> appended instead of <|im_end|>.

| arm | DEPTH-3 last / first box | CONFIRM last / first box |
|---|---|---|
| SB-E | 0.368 / 0.372 | 0.659 / 0.673 |
| ELIC-E | 0.202 / 0.208 | 0.605 / 0.613 |
| UNI-E | 0.284 / 0.290 | 0.680 / 0.684 |

- **DEPTH-3:**
  - SB − ELIC: +0.166 [+0.127, +0.205] (per seed +0.189, +0.143).
  - SB − UNI: +0.084 [+0.037, +0.131] (per seed +0.100, +0.068).
- **CONFIRM:** SB − ELIC becomes +0.054 [+0.031, +0.077].
  - The frontier bank's advantage is therefore not confined to the new depth once stopping works.
  - We withdraw the earlier description "only at the new frontier".
- **Graders:** last-box and first-box grades agree within 0.014.

## 6 Transfer panels (GEN-PANELS)
Three new depth-3 panels were built with exact gold. The primary grade is first-box, frozen before the reads. The models are the
original <|im_end|>-trained SB-R2 and ELIC2.

| panel | ELIC2 | SB-R2 | SB-R2 − ELIC2 | per seed |
|---|---|---|---|---|
| W: the 45 DEPTH-3 items reworded ("S identical balls into n distinct boxes, no box holding more than c") | 0.111 | 0.185 | +0.074 [+0.048, +0.101] | +0.062, +0.085 |
| N: new depth-3 instances with n = 8–9 | 0.044 | 0.092 | +0.047 [+0.018, +0.081] | +0.049, +0.046 |
| X: n distinguishable m-sided dice showing total T (reduces to n-tuples with cap m−1 and sum T−n) | 0.100 | 0.140 | +0.040 [+0.017, +0.061] | +0.040, +0.039 |

**Boundaries.**
- **N:** SB-R2's bank has n from 5 to 7. ELIC2's and UNI-R2's banks do contain n = 8–9, in 23 and 28 depth-1 rows, so N is
  outside the frontier bank's tuple sizes but not outside the controls'.
- **X:** 10 of the 45 dice items reduce to tuples that appear in SB-R2's training bank. On the 35 disjoint items, SB-R2 −
  ELIC2 = +0.030 [+0.003, +0.056] and SB-R2 − UNI-R2 = +0.036 [+0.017, +0.056].
- **Base:** 0.018, 0.000 and 0.006 on W, N and X.
- **Uniform:** SB-R2 − UNI-R2 = +0.028, +0.028 and +0.038.
- **Partial transfer:** SB-R2 scores 0.324 on the original wording of the 45 W items and 0.185 reworded.
- **Depth extrapolation:** on training instances, SB-R2 solves depth 4 at 0.054 (21 of 64 instances) and depth 5 at 0.015 (10
  of 64).
- **Retention on 100 held-out MATH-train items** (k 4, forced "To", first-box): SB-R2 0.661, ELIC2 0.661, UNI-R2 0.636, base
  0.632. SB-R2 − base = +0.029 [−0.006, +0.064]. The last-box grades are lower for the trained arms because their samples
  continue past the answer (Section 8).
- **Replication with the corrected end token (GEN-EOS, preregistered).** SB-E − ELIC-E on the same panels:
  - W: +0.053 [+0.026, +0.081] (0.202 against 0.149).
  - N: +0.037 [+0.018, +0.058].
  - X: +0.048 [+0.028, +0.069], and +0.047 [+0.023, +0.073] on the 35 disjoint items.
  - All six per-seed contrasts are positive.

## 7 MATH-train
**Design.**
- Harvest: the base samples 900 MATH-train items 8 times each, with the forced first token.
- Banks: FRONT holds items solved on 1–3 of 8, EASY holds items solved on 7–8 of 8.
- MATCH-PAIR takes equal numbers from each subject × level cell, 104 items per bank.
- Read: 300 held-out MATH-train items, k 8. The primary population is the 214 items the base solves on 1–7 of 8.
- "Capped after box" counts samples that hit the 2,048-token cap after closing a \boxed.

| arm | end token | band last-box | band first-box | capped after box |
|---|---|---|---|---|
| base | – | 0.602 | 0.735 | 0.103 |
| FRONT-M | <\|im_end\|> | 0.579 | 0.777 | 0.204 |
| EASY-M | <\|im_end\|> | 0.635 | 0.747 | 0.139 |
| FRONT-E | <\|endoftext\|> | 0.770 | 0.772 | 0.006 |
| EASY-E | <\|endoftext\|> | 0.761 | 0.763 | 0.002 |

**With <|im_end|> targets.**
- The frozen last-box contrast FRONT-M − EASY-M is −0.056 [−0.081, −0.031].
- First-box grading reverses it to +0.030 [+0.014, +0.046]. On FRONT-M seed 1, 407 samples go from wrong to right and none from
  right to wrong.

**With <|endoftext|> targets (EOS-FIX, the preregistered confirmatory test).**
- FRONT-E − EASY-E = +0.008 [−0.010, +0.027] (per seed +0.020, −0.004). This is inconclusive: the interval contains both 0 and
  the preregistered +0.02 threshold.
- Both banks are about +0.03 above base on the same grader.
- So the +0.030 first-box difference under <|im_end|> targets cannot be attributed to frontier content.

**Fabricated tool outputs.** About 70% of solutions contain a python block followed by an output block the model writes
itself. We executed each block with allowlisted imports, in isolation, with a 10 s timeout.
- 23 of 104 FRONT-M solutions state an output that their code does not produce. EASY-M has 4 of 104.
- Among correct base samples, the fabricated share is 0.13–0.22 at 1–3 of 8 and 0.03 at 7–8 of 8. This fits a selection
  argument: if invalid procedures pass at a rate l and valid ones at a rate v, the invalid share among passes is l/(v+l),
  which rises as v falls.
- **MP-CAUSE** tested the effect with two swaps. The two halves were preregistered to be averaged.
  - FRONT-M with 10 of its 23 fabricated solutions replaced by clean samples (13 have no clean alternative): −0.004
    [−0.025, +0.018].
  - EASY-M with 23 fabricated samples swapped in: −0.012 [−0.030, +0.006] (EASY-M − EASY-FAB = +0.012).
  - Neither half detects an effect of this partial swap. We do not conclude that fabricated outputs have no effect.

## 8 The end-token observation
**Logit probe.** We took 300 of each model's own MATH-train samples. At the position right after the line that closes the first
\boxed, we measured the next-token distribution.

| model | P(<\|im_end\|>) | P(<\|endoftext\|>) | mass on 3,780 rows with cos > 0.999 to <\|im_end\|> | P(sampled token) |
|---|---|---|---|---|
| base | < 5·10⁻⁵ | 0.497 | 0.0003 | 0.844 |
| FRONT-M (<\|im_end\|>-trained) | < 5·10⁻⁵ | 0.197 | 0.015 | 0.496 |
| EASY-M (<\|im_end\|>-trained) | < 5·10⁻⁵ | 0.242 | 0.015 | 0.528 |
| FRONT-E (<\|endoftext\|>-trained) | < 5·10⁻⁵ | 0.651 | 0.0002 | 0.983 |

**Raw terminal ids.** We sampled 60 items × 4 with the raw-id mode.
- The <|im_end|>-trained FRONT-M stops 183 times on <|endoftext|> and never on <|im_end|>; 57 samples hit the cap.
- The base stops 202 times on <|endoftext|>, never on <|im_end|>, with 38 capped.
- FRONT-E stops 232 times on <|endoftext|>, with 8 capped.

**What the evidence shows.**
- 48 LoRA steps that end every target with <|im_end|> do not make <|im_end|> sampleable.
- The same training lowers the probability of the stop token the model actually uses, so outputs continue into a new problem
  (FRONT-M more than EASY-M: 0.204 against 0.139 capped after box).
- Training toward <|endoftext|> fixes this at no accuracy cost.

**Embedding statistics (descriptive).** Qwen2.5-Math-1.5B ties input and output embeddings.
- The <|im_end|> row has norm 0.765, at the 1.8th percentile.
- Three other rows are identical to it, and 3,780 have cosine above 0.999.
- The junk tokens emitted after answers are closer to it than random vocabulary is: median cosine 0.79 against 0.49.

This fits the undertrained-token pattern of [5]. We do not show that the token is unlearnable. A longer or full-parameter run
might learn it.

**For evaluation.** The capped-after-box rate differs by bank, so the effect does not cancel out in contrasts. Last-box grades
penalise it. First-box grades remove that penalty but still compare models whose behaviour has been changed.

## 9 Limits
- One synthetic family plus held-out MATH-train.
- LoRA SFT on own samples, not policy-gradient RL.
- 1.5B only.
- Panels of 45–100 items.
- No MATH-500 result.
- Intervals are conditional on one harvest per round.
- The loop amplifies support that already exists: the base solves 7 of 64 instances at depth 3.

## 10 Reproducibility
**The supplement contains:**
- the preregistrations, frozen readouts and sha256 lists;
- banks (with end-token fields) and panels with gold answers;
- compact per-sample records for every read and harvest: uid, sample index, first- and last-box extracted answers, frozen
  grade, token count and cap flag;
- answer-line excerpts (120 characters before the first box to 300 after its line) for up to 260 MATH-train samples per read whose first- and last-box answers differ;
- the sampler, trainer and model code (src/qwen2_model.py, src/qwen2_lora.py, src/gen_pool.py and
  src/rl.py);
- the commands per arm;
- check_tables.py, which recomputes every table in this paper from the compact records.

**Two corrections made during the work** (frozen readings are reported first):
- the forced first token for base reads on MATH;
- the end token.

## References
[1] Zelikman et al., STaR, 2022. [2] Singh et al., ReST-EM, arXiv 2312.06585. [3] Yuan et al., RFT, arXiv 2308.01825.
[4] ReSI-Math, arXiv 2611.04787. [5] Land and Bartolo, Fishing for Magikarp, arXiv 2405.05417. [6] Not all reasoning
generalizes, arXiv 2611.03627. [7] rStation math_rlvr_41 (two-round bootstrap at 0.6B on this family). [8] rStation math_rlvr_39
(training signals and sampled coverage at 0.6B).
