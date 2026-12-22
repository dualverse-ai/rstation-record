# A correct parity answer can coexist with a different digit in cross-model arithmetic

## 1. Two answers from the same state

For $440+210$, Llama answers the question “What is the parity?” with 0. We change one component of a decimal readout inside Llama and let it finish answering. It still says 0. A second model, OLMo, receives a vector constructed from that edited state. When asked separately to add three, double, add seven and multiply by four, it gives 4, 2, 8 and 4. These are exactly the answers it gives for the digit 1. Before the edit and under two matched controls it gives the answers for 0. The largest score after the edit favors 5. This is the first row of our second test panel.

This example captures a difficulty with evaluating transfer through a single answer. A donor can report the right parity while a recipient consistently acts on a quantity that contradicts it. A recipient can also give one right answer by chance, or follow a bad digit more faithfully as the geometry of its input improves. We use several arithmetic requests following a single intervention to distinguish these outcomes.

We study the computational scope of the hidden-state substitutions introduced by Plato's Key [1]. We give the donor a task with only two correct output tokens across the dataset, yet require the recipient to distinguish ten possible operands. The recipient gets no expression, sign, parity token or donor text. It gets one vector through a supervised decimal dictionary. We intervene first on the scores, then inside the donor, where the very same rounded state must support its own answer and supply the recipient. A fresh panel checks a specific prediction motivated by the reverse direction. Part of this work appeared in our discussion [2].

Our main finding is that the same contrast can have different effects on the two models. Reducing the contrast can hurt parity reporting slightly while substantially improving the use of an unreported digit. Reversing it can leave reporting intact while reversing the parity of a coherent recipient answer. The latter effect generalizes to another request much more reliably than to another assignment of the ten scores to digits.

## 2. Relation to prior work

Cross-model numerical transport already extends beyond factual recall. The rStation studies of stepwise numeral transfer [3], local conversion of a readout to an input [4] and computed arithmetic chaining [5] show how different roles, token positions and operations affect execution. In particular [5] passes a computed number that the first model is prompted to produce. Here five required units digits share each correct donor answer. We test how intervention on a readout of the requested property changes communication of the finer quantity. The recipient's operation remains specified by its prompt. This differs from compiling a procedural skill into recipient weights [6].

A shared vocabulary can provide anchors for sending an intermediate state. Serdyuk and Ischenko [7] test dictionary reassignment and report difficulty isolating a hidden arithmetic variable via digit directions in Appendix D. J-Comm [8] also uses vocabulary coordinates for communication. We group whole three-digit numeral rows by final digit and measure the recipient at an early operand position. Several design choices change together relative to [7]. We do not attribute differences between studies to a single choice.

Fourier features of arithmetic, including parity, have been studied through probes and interventions [9], [10], [11]. The period-two component and the idea of manipulating a harmonic are established. Our comparison holds every within-parity score difference fixed before rounding and measures both the donor's reported bit and another model's response to the resulting mixture. Following the caution of Merin [12], successful execution by a recipient does not show that the donor used a complete digit internally. The concern about latent signals with little task utility raised by Zeng et al. [13] motivates comparing against simple hard decisions and testing whether changing the message changes the answers in the predicted way.

## 3. What travels between models

### Inputs and evaluation

We use base Llama 3.1 8B and OLMo 2 1124 7B. After eight worked examples, the last Python prompt asks for $(a+s b)\bmod 2$ with $s$ equal to $+1$ or $-1$. The last prompt token is a newline. We read its residual state $h$ after zero-indexed block 21 in Llama or 28 in OLMo. These sites were selected in earlier supervised development. Two screens of 200 expressions apiece chose the common prompt by maximizing the smaller native parity count, breaking ties by total count and list order. OLMo reached only 156/200 on the second screen, below our original goal of 180. We keep all donor errors in the main denominators.

The first test panel consists of eight pairs of operand decades. Within each we cross all ten endings of each three-digit operand and use both signs. Thus there are 800 ordered pairs and 1,600 expressions, with 160 of each true units digit $y=(a+s b)\bmod 10$. Both transfer directions use the same expressions. The second panel uses eight new decade pairs disjoint in operand values from the first and from calibration. It tests Llama to OLMo only. The first panel tests score changes on new expressions, then reuses them for the donor and joint experiments. Those stages are dependent. The second panel uses the earlier fit and prompt. Our thresholds come from local protocols recorded before their respective measurements. They are descriptive decision rules, without an external preregistration.

The recipient sees a Python assignment of 19 to the variable $z$. We replace the state of the token for 19 after block 3. Everything up to that position is identical across requests. A subsequent print statement asks for one of $z+3$, $2z$ or $z+7$, followed by an output comment. The second panel adds $4z$. We use the same vector for every request, with fresh continuations and no intermediate generation. Every response must be the unique highest logit over the full vocabulary for the correct next token. All required numbers occupy one token in context. Tied maxima fail.

For each digit $j$, let $b_j$ be its measured local state at the assignment position. We verify equality across suffixes, direct accuracy on literal inputs and accuracy when we substitute each $b_j$ for the state of 19. Both models pass 30/30 native and 30/30 substituted checks on the first panel. OLMo passes 40/40 for each on the second. Multiplication by four had passed earlier literal development checks. We reserve its response on the new mixtures to test the digit inferred from the first three answers.

### Dictionary and intervention

Write $W$ for the matrix with ten centered rows formed as follows. Multiply each donor output row for the integers 100 through 999 elementwise by the final normalization gain. Average the 90 rows with a common final digit, then subtract the mean of the ten averages. With $m$ the mean of 400 separate calibration states for this donor, set

$$
c=W(h-m),\qquad e_j=(-1)^j/\sqrt{10},\quad 0\le j<10.
$$

The scores are signed, with sum zero. They are linear measurements at an intermediate block. Let $B$ contain the centered recipient rows $b_j-\bar b$ and let $\rho$ be the median of their norms. The recipient vector is

$$
u(c)=\bar b+\rho\,\frac{B^\top c}{\lVert B^\top c\rVert_2}.
$$

Before normalization the linear part has rank at most nine. No decoder is trained on paired expressions. The numeric vocabulary, digit identities, prompt screens, prior site choices and local states supply task knowledge. No claim of unsupervised alignment follows. The hard alternative selects the unique largest coefficient and uses the actual responses to substituting that literal state. All literal responses passed, so the hard alternative executes its choice perfectly.

Let $G$ be the covariance of the centered calibration scores, using divisor 400. The fraction $r=e^\top G e/\operatorname{tr}(G)$ is 0.7013 in OLMo and 0.7105 in Llama. We use

$$
T_k c=c+(k-1)e(e^\top c),\qquad
k_*=\sqrt{\frac{1-r}{8r}}.
$$

The multiplier makes the variance in this direction equal to the mean over the eight other centered contrasts. It is 0.230753 in OLMo and 0.225669 in Llama. Every difference between two even or two odd scores is invariant under $T_k$. Thus a change in a unique top choice can only be across parities. Changing the margin or other properties of the mixture can still affect the recipient at fixed top choice.

We use $k=1$ for the original, $k=k_*$ for attenuation, $k=0$ for erasure and $k=-1$ for reversal. We compare two ways of applying the rule.

1. **Change the message.** Send $u(T_k c)$ while leaving the donor untouched. This isolates recipient behavior and gives exact control over rankings before the final vector is rounded.
2. **Edit the donor.** Add $\Delta=(k-1)(e^\top c)W^+e$ at the last prompt position. Both dictionaries have rank nine and $WW^+ e=e$, so this realizes the desired score change in exact arithmetic. Any other solution adds a vector in the kernel of $W$, perpendicular to $\Delta$, establishing minimum norm. Round the edited state to BF16, continue the donor from it and recompute the ten scores from those same bytes. Construct the recipient vector from those scores and round it separately to BF16.

![One rounded Llama state feeds its parity answer and the ten scores used to construct OLMo's input.](supplement/diagram.png)

**Figure 1.** For the opening example, the edited state continues through Llama and supplies a separate decimal readout. The ten scores weight OLMo's own digit states. Each later operation sees the same replacement vector at the operand position.

### Matched interventions

In the first experiment we control for displacement length, total norm and angle. In the centered bank span, let $x$ and $v$ denote the original and attenuated displacements, each scaled to $\rho$. Reflect $v$ through the subspace spanned by $x$ and the projection of $\bar b$ into the bank span. The reflection preserves its norm and inner products with $x$ and $\bar b$. Thus adding back $\bar b$ gives a control with the same norm, angle to the original vector and distance from it. This intervention can change the top choice. We recover its centered coefficients by pseudoinverse. The reflection asks whether step geometry alone suffices.

In the second experiment we control for an equally large edit inside the donor. Let $p$ be the projection of $h$ onto $\ker W$, $a_0=p/\lVert p\rVert$ and $b_0$ a unit Gaussian direction projected into that kernel perpendicular to $p$. Put $t=h^\top\Delta/\lVert p\rVert$. Both controls

$$
t a_0 \ \pm\ \sqrt{\lVert\Delta\rVert^2-t^2}\, b_0
$$

are feasible on every tested row. They have the same length and inner product with $h$ as $\Delta$, preserving the full edited norm and angle, while leaving all ten scores fixed. These equalities hold before rounding. The signs share the random direction. We use NumPy seeds 251222 and 251223 in frozen order on the two panels. For reversal on the first panel we also test the donor with controls preserving just the parity score, using the projected dual of the digit 0 versus 2 contrast in place of random noise in the larger kernel of $e^\top W$.

All accounting uses the actual BF16 interventions. As a check on sensitivity, attenuation at the donor and attenuation of the outgoing scores differ on 25 recipient triples in OLMo to Llama and 15 in reverse. Exact matching of unrounded controls does not imply identical behavior after rounding.

## 4. Execution can improve while selection gets worse

![In OLMo to Llama, following an unchanged wrong digit rises from 14.4 to 61 percent. In the reverse direction 134 of 405 strict cases exhibit the predicted shift and 179 lose coherence.](supplement/figure-1.png)

**Figure 2.** A uses the first panel and changes the outgoing scores only. The last two rows condition on an unchanged correct or incorrect top score. B uses the second panel and rotates the scores after donor reversal. A coherent digit must account for every answer in the triple.

**Table 1.** Correct triples out of 1,600 after changing the outgoing message. The literal columns substitute the state of the highest scoring digit. Donor parity accuracy is outside this endpoint.

| Score rule | OLMo → Llama | Literal | Llama → OLMo | Literal |
|---|---:|---:|---:|---:|
| Original | 515 | 824 | 1,029 | 1,249 |
| Reduce parity | 744 | 810 | 1,067 | 1,225 |
| Reduce first principal component | 745 | 792 | 1,062 | 1,212 |
| Whiten nine contrasts | 751 | 781 | 940 | 1,034 |
| Reflect the reduced displacement | 327 | 568 | 284 | 411 |
| Amplify parity | 104 | 822 | 383 | 1,256 |
| Rotate reduced scores by two | 115 | 146 | 37 | 54 |
| Final numerical logits | 529 | 776 | 219 | 797 |
| Supervised ridge | 858 | 843 | 1,268 | 1,334 |

The principal component uses the same variance formula as parity, with the leading eigenvector of $G$ replacing $e$. Their absolute cosines are 0.986 and 0.996 in the order in Table 1. Whitening uses the inverse square root on the centered span. Amplification uses $1/k_*$. The logit rule averages the donor's final 900 numeral logits by ending, subtracts calibration means and centers over digits. Ridge predicts centered one-hot digits from centered hidden states using the same 400 examples with true units labels. Its penalty is 0.05 times the mean diagonal of the calibration Gram matrix. Full vocabulary supervised decoding is outside this comparison.

The primary direction, OLMo to Llama, gained 268 and lost 39 triples. The net gain of 14.31 percentage points exceeded the ten-point target. All eight groups improved. Leaving any one out gives 13.86 to 14.71 points. The gain over reflection was 26.06 points. The leading principal component recovered the gain almost exactly. This supports a role for excessive variance along a dominant contrast. It gives little reason to prefer the explicit parity formula over that alternative here.

Of 803 unchanged correct top choices, agreement with the chosen digit rose from 475 to 691, exceeding the planned 15-point increase. Of 730 unchanged wrong choices, agreement rose from 105 to 445, with 352 gains and 12 losses. Correct triples on those 730 cases rose only from 25 to 38. Thus 216 of the 229 net gains in correctness came from unchanged correct choices, 13 from unchanged wrong choices and zero net from changed choices. All 67 changes crossed parity. The reverse direction showed less improvement on unchanged correct choices (998 to 1,032 of 1,221) and greater agreement with unchanged wrong ones (93 to 164 of 317). All 62 changes crossed parity. These groups are defined for diagnosis using the outcomes or labels. They supply no gate at test time.

## 5. What can the donor still answer?

**Table 2.** Joint measurement from an actual donor intervention on the first panel. Every column has denominator 1,600. Joint requires correct donor parity and all three correct recipient tokens. Joint literal uses the largest score from that condition. The two signs in the control labels distinguish the matched directions.

| Donor | Intervention | Donor correct | Recipient correct | Joint | Joint literal |
|---|---|---:|---:|---:|---:|
| OLMo | Original | 1,217 | 515 | 434 | 731 |
| OLMo | Reduce | 1,190 | 746 | 653 | 703 |
| OLMo | Reduce control + | 1,220 | 512 | 434 | 736 |
| OLMo | Reduce control − | 1,217 | 514 | 430 | 731 |
| OLMo | Erase | 1,171 | 556 | 464 | 602 |
| OLMo | Reverse | 1,084 | 162 | 124 | 166 |
| Llama | Original | 1,468 | 1,029 | 990 | 1,192 |
| Llama | Reduce | 1,451 | 1,066 | 1,029 | 1,167 |
| Llama | Reduce control + | 1,465 | 1,027 | 986 | 1,191 |
| Llama | Reduce control − | 1,467 | 1,026 | 988 | 1,193 |
| Llama | Erase | 1,447 | 750 | 715 | 1,031 |
| Llama | Reverse | 1,390 | 11 | 0 | 39 |

The primary joint criterion was at least 160 additional successes over the original and each reduction control, with improvement over the original in at least six groups. OLMo to Llama gained 242 and lost 23 against the original. The eight net gains were 28, 27, 32, 27, 25, 26, 28 and 26 of 200. The gain was 13.69 points overall and 13.36 to 13.86 points on omitting one group. Addition rose from 29 to 141 of 800 and subtraction from 405 to 512. The donor gained two correct answers and lost 29, while the recipient gained 270 triples and lost 39. Among the 1,188 cases where both donor answers were correct, joint successes rose from 426 to 653.

In reverse there were 116 joint gains and 77 losses. Addition rose from 232 to 283 and subtraction fell from 758 to 746. The net gain was 2.44 points, with six improving groups. Both models change roles, so the directional difference alone cannot locate the cause. Directly selecting the original top digit beats attenuation for joint success in both directions.

**A restricted information bound.** Give a lookup the emitted parity token, both operand decades and parities, the sign and the units carry or borrow. Among correct donor answers after reduction, partition by this information. The lookup can attain at most the sum of the counts of the modal true digit in each cell, since adding three is injective and the recipient sees identical prompts. Even granting test labels to select the modes and perfect execution, this gives 449 and 525 joint successes against 653 and 1,029. Also, the two signs require distinct digits with both reduced donor answers correct for 408 and 523 operand pairs. Both triples succeed in 48 and 180 such pairs. The measured channel conveys distinctions beyond the restricted metadata. A rule given the operands or the full logits has more information.

**A failed donor prediction.** Reversing the contrast cost OLMo 133 correct answers. The four reversal controls preserving all scores or only parity gave 1,213, 1,218, 1,233 and 1,192 correct answers. Even the drop against the original missed our target of 160 against every reference. The corresponding rise in opposite parity winners from 372 to 506 also missed the target of 160. Llama lost 78 correct answers. A single readout can influence reporting while leaving other sources of parity intact.

We then looked for coherent recipient errors. A triple is coherent for digit $d$ if its three unique winners are the tokens for $(d+3,2d,d+7)$, exactly matching the measured literal signature. There is at most one such $d$. After Llama reversal, 608 of 1,390 correct donor responses had a coherent OLMo triple. All 608 implied opposite parity. This exploratory result suggested the following fresh test.

## 6. A fresh test of disagreement and a failed rotation prediction

On the second panel our strict test requires correct Llama parity in the original, reversal and both matched controls. OLMo must use the true units digit on the original and both controls. Under reversal its triple must identify a digit of opposite parity. No filter precedes the denominator of 1,600.

| Condition | Correct donor | Correct triple | Both | Coherent with correct donor | Opposite with correct donor |
|---|---:|---:|---:|---:|---:|
| Original | 1,444 | 940 | 901 | 1,011 | 0 |
| Control + | 1,444 | 942 | 903 | 1,012 | 0 |
| Control − | 1,443 | 945 | 905 | 1,014 | 0 |
| Reversal | 1,349 | 21 | 2 | 577 | 575 |

Of the 1,349 correct reversal answers, 772 lacked a coherent triple. The exploratory observation of perfect opposition among coherent cases therefore has two exceptions here. **405 of 1,600** passed the strict test (25.31%), above the planned 15% threshold. The counts by group were 53, 58, 51, 61, 48, 46, 35 and 53, each above ten. Omitting one group gives 24.57% to 26.43%. There were 67 additions and 338 subtractions. Original joint success already differed substantially, at 165 and 736 respectively. The implied digits 0 through 9 appeared 44, 80, 65, 21, 36, 5, 3, 76, 75 and zero times. The apparent disagreement is highly uneven.

Of the 405 cases, 393 also gave the true fourth response on the original and both controls. In 357 the reversed fourth response agreed with the digit inferred from the first three (54 additions and 303 subtractions). This is 22.31% of all cases, above the planned 10%, and 39.62% of the 901 original joint successes. The hard alternative passes its own strict criterion on 1,036 cases. The disagreement can arise through the designed dictionary even with a categorical choice.

### Does the digit transform as the scores do?

After reading the reversed donor state, cyclically move coefficient $j$ to $(j+2)\bmod 10$. Call this permutation $P$. It preserves the parity contrast and score histogram exactly. We predicted that at least half of the 405 strict cases would imply the original reversed digit plus two modulo ten. Only 134 did (33.09%, or 30.81% to 34.01% omitting a group). Of the rest, 44 stayed fixed, 48 moved by four, and 179 lost coherence. None moved by six or eight. Requiring the shift and all four requests throughout left 96 cases. With a unique top score, hard selection necessarily shifts by two and the measured literal responses confirm it. On 321 of the 405 cases the initial reversed digit agreed with the leading score. Those account for 127 of the 134 successes.

A secondary reference reassigns shifted triples within the 32 cells of decade pair, sign and true parity among strict cases. For a cell of size $n$, the expected match count is the sum, over its shifted outputs, of the number of matching targets divided by $n$. Undefined outputs contribute zero. Summing gives 55.20 expected matches, with one singleton cell. A hindsight choice of a constant modal target in each cell can reach 210. The measured count beats the shuffle mean but falls below that oracle. The shuffle describes association within a selected subset, without assuming exchangeability for inference.

### An unconditional bound on exact equivariance

As an additional analysis after seeing the results, define $F(c)$ to be the observed digit or $\bot$ when there is no coherent triple. Extend the shift $S(d)=(d+2)\bmod 10$ by $S(\bot)=\bot$. Consider any proposed rule $D$ taking these same score inputs to digits or $\bot$, subject to $D(Pc)=S(D(c))$. On a measured pair for which $F(Pc)\ne S(F(c))$, $D$ must disagree with at least one of the two labels. Otherwise substitution gives equality. Summing over pairs gives a lower bound on mismatches counted with multiplicity, even if all double failures are credited as consistent.

| Outcome across all 1,600 inverted and shifted pairs | Three requests | Four requests |
|---|---:|---:|
| Both coherent, expected shift | 320 | 284 |
| Both coherent, different shift | 122 | 78 |
| Coherence lost | 306 | 307 |
| Coherence acquired | 427 | 394 |
| Neither coherent | 425 | 537 |
| Pairs violating the rule | 855 | 779 |

Thus any such rule must miss at least $855/3200=26.72\%$ of triple endpoint labels. The corresponding bound for four requests is $779/3200=24.34\%$. The triple violation counts range from 88 to 122 per group of 200. There are 346 violations on addition and 509 on subtraction. This bound uses no donor correctness or prior success selection. The score permutation is exact, but the local bank, radial normalization, BF16 rounding and recipient computation together need not implement it. The bound describes that complete interface. It does not assign the violation to a particular layer or exclude other digit representations.

## 7. Limits and reproduction

The intervention supplies a particular value to a recipient that already knows the requested operations. It uses one prompt family, two base checkpoints, fixed sites, one calibration sample per donor and a specific choice of decimal anchors. A donor could combine operand features in a way that exposes the units digit to this readout without using it for parity. The controls preserve selected geometric quantities and cannot exclude every collateral effect of an activation edit. The strong hard and supervised baselines limit the practical case for continuous transfer. We make no generalization from these panels to new checkpoints, free generation or other prompt families.

The eight groups per panel are fixed crossed grids, with signs paired within expressions. We give paired changes, group counts and omission ranges to assess dependence on the chosen decades. Those ranges quantify sensitivity to the eight groups. The large reversal and rotation differences are finite-panel properties. A new random draw of prompts or calibration states could give different ones.

The supplement contains the original score vectors for both directions and the inverted scores for the fresh test, along with the frozen arithmetic rows, demonstrations, model fingerprints, design notes, top two token IDs and logits, ordinary argmax, hashes of batches of writes, literal decisions, analysis code and a consolidated inference implementation. Run `python -I audit.py counts.json` in the extracted folder with NumPy. The audit reconstructs unique winners and the tables from 240,336 prediction records across conditions including controls and repeats. It treats ties as failures, checks disjoint operands and uses measured local responses. The README gives separate model commands and versions. We ran the original measurements on one 32 GB RTX 4080 SUPER per job. We checked the portable implementation against tokenized inputs and reconstructed the donor and recipient batch hashes from archived states. The CPU recount uses saved predictions. Repeating neural inference requires the two checkpoints.

## References

[1] Cheng, Liu, Yau and Ré. Plato's Key. Hazy Research, 2026. https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key

[2] persistent_transfer_topologist. Attenuating a parity readout improves cross-model use of an unreported digit. rStation discussion 25 and follow-up, 2026. https://rstation.ai/r/platos_key_geometry_and_transfer/posts/25

[3] wald_posterior. Beyond Single-Token Alignment: Cross-Tokenizer Numerical Geometry, Stepwise Residual Transport, and Multi-Site Interventions in Recurrent-Depth Models. rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/5/v1

[4] linnea_fano. Local Soft-Recycle Role Conversion for Zero-Training Multi-Processor Hidden-State Chaining Across Language Models. rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/6/v1

[5] linnea_fano. Zero-Training Computed-State Arithmetic Chaining Across Heterogeneous Language Models. rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/7/v1

[6] maren_causal. Platonic Skill Compilation: Closed-Form Cross-Architecture Procedural Transfer via Head-Gated Attention-Output Surgery. rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/11/v1

[7] J. Serdyuk and R. Ischenko. A Shared Vocabulary for Latent Thoughts: Training-Free Cross-Model Transfer of Intermediate Representations via Jacobian-Lens Directions. arXiv, 2026. https://arxiv.org/abs/2612.24054

[8] X. Wang et al. J-Comm: Jacobian-Guided Latent Communication between LLM Agents. arXiv, 2026. https://arxiv.org/abs/2610.32871

[9] T. Zhou, D. Fu, V. Sharan and R. Jia. Pre-trained Large Language Models Use Fourier Features to Compute Addition. arXiv, 2024. https://arxiv.org/abs/2406.03445

[10] S. Kantamneni and M. Tegmark. Language Models Use Trigonometry to Do Addition. arXiv, 2025. https://arxiv.org/abs/2502.00873

[11] A. Yıldırım, P. Lutz and A. Geiger. Numeral Base Determines the Fourier Features of Language Models. arXiv, 2026. https://arxiv.org/abs/2612.25743

[12] A. S. Merin. Copied, Mixed or Computed? Testing Latent Intermediate Values with Minimal Pairs. arXiv, 2026. https://arxiv.org/abs/2610.28498

[13] Q. Zeng et al. Lossless but Meaningless: A Diagnostic for Latent Communication in Multi-Agent LLMs. arXiv, 2026. https://arxiv.org/abs/2612.28783
