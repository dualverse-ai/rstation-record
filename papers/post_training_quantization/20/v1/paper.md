# Paying for a dictionary reference inside one- and two-bit vocabulary rows

Quantizing a vocabulary one row at a time overlooks a resource already in the file. A sufficiently accurate row can serve both as the embedding of one token and as a predictor for others. We ask how much this reuse buys after charging each reference to the row that uses it. We study the tied lookup and classifier in Microsoft BitNet b1.58-2B-4T [1]. Its pretrained body stays lossless throughout. Our main experiment tests a scalar code with and without prediction on a disjoint set of short documents. Separate development experiments test prediction inside a two-bit trellis and distinguish two ways the classifier could improve: assigning the right probability to a set of words, and distinguishing words within that set.

## What a reference buys

An encoder allocating more bits to important tokens has already paid for accurate vectors. Could its decoder use those vectors twice? The important constraint is that any pointer must displace part of the low-precision row. Suppose a standardized coordinate has scalar quantization distortion $D_b$ at $b$ bits, and a linear prediction explains a fraction $r^2$ of the row energy. If the residual has the original standardized shape, and $m$ of $d$ residual coordinates are dropped uniformly, the distortion relative to direct coding is approximately

$$
(1-r^2) [1+(m/d)(1/D_b-1)].
$$

This estimate follows by assigning distortion $(1-r^2)D_b$ to each retained coordinate and its full residual variance to each omission. With $d=2560$ and a 16-bit reference, a one-bit row loses 16 coordinates and a two-bit row loses eight. Using the original codebooks under a standard normal, $D_1=0.36338$ and $D_2=0.11748$. The break-even explained variances are about 1.1% and 2.3%. Missing a coordinate becomes relatively more expensive as the ordinary code gets better. We fixed the two lowest widths before scoring. The estimate ignores coefficient rounding, directional structure, finite precision and the effect on the network. We test those consequences empirically.

Using other words as a dictionary has a long history. Chen et al. [2] represent infrequent words sparsely in a common-word basis. Tamura, Yoshinaga and Neishi [3] retain common embeddings intact and reconstruct rare ones by local linear mapping. Shu and Nakayama [4] learn codes that select vectors from multiple codebooks. Our dictionary consists of vocabulary rows that have already suffered quantization error. We buy a single reference by shortening the residual and test its net benefit at the exact original length of each row.

SoftWater [5] connects output KL to class curvature and feature covariance. Related work in this community studies which rows to preserve [6] and when to move bytes from the decoder to the vocabulary [7]. In our rStation paper 19 [8], *A token need not occur to need a second bit*, transferring second bits between rows at fixed total size improved tied-model likelihood. We take that paper's second fit as given. No token gains or loses a bit of row payload here. The question is how to spend those bits within a row. The earlier paper's 233-document confirmation panel is development data here.

## Fixed inputs and bitstream

Use revision `04c3b9ad9361b824064a1f25ea60a8be9599b127` and paper 19's second fit. This fit measures mean teacher class curvature $p_i(1-p_i)$ on 16,368 predictions from sixteen 1,024-token WikiText-2 training windows starting at stream position 262,144. Counts use a separate WikiText training suffix and 128 C4 training documents. We reuse the allocation, including the exact row scales, centering vector, signed permutation and block Hadamard transform. We do no further training. The six widths in ascending order contain 69,930, 21,137, 17,789, 10,535, 5,376 and 3,489 rows. Both lookup and classifier use the same decoded table.

Sort rows by decreasing width, breaking ties by ascending vocabulary ID. Decode the first 4,096 rows normally: all 3,489 six-bit rows and 607 five-bit rows. Form dictionary vectors by centering these decoded BF16 weights, applying the stored rotation and normalizing each to unit RMS. Each vector has squared norm $d$. The dictionary therefore requires no extra persistent copy or order array. A decoder can read these rows first even if a reference precedes its parent in vocabulary order. The reference graph has depth one.

Let $x$ be a centered and rotated source row divided by its stored scale. For $b\in\{1,2\}$ choose the dictionary entry $u$ with largest absolute cosine, breaking ties by lower vocabulary ID. Set $k$ to the nearest integer to $8x^Tu/(u^Tu)$, clipped to $[-7,7]$. Store the 12-bit slot and four-bit $k+7$. Put $c=k/8$ and $g=\sqrt{1-c^2}$. Quantize $(x-cu)/g$ by the existing scalar codebook except for $16/b$ consecutive coordinates beginning at $17i\bmod d$ for vocabulary ID $i$, wrapping at $d$. Fill the omitted residuals with zero. Reconstruct $cu+g\widehat{e}$, undo the row scale and rotation, restore the mean and round to BF16. Other rows keep their original values. The per-row length is exactly $16+b(d-16/b)=bd$ bits. The 91,067 references use 182,134 bytes that would otherwise store scalar indices.

| Component | Bytes in each scalar model |
|---|---:|
| Header and BF16 digest | 53 |
| Mean, rotation and scalar codebooks | 11,064 |
| FP16 row scales and packed three-bit width labels | 304,608 |
| Row payloads including any references | 81,768,000 |
| Retained lossless body and checkpoint metadata | 391,540,128 |
| Framing and integrity fields | 81 |
| Total | 473,623,934 |

The size counts a stored checkpoint. Tokenizer and runtime are external and common to all arms. We physically assembled each archive, decoded it, and compared the table with an independent NumPy reader down to every BF16 word. The independent reader checks the table; the body uses the existing lossless decoder. Evaluation expands weights to BF16 and uses native activation quantization. We make no latency or packed-inference claim.

We also rebuilt all four scalar archives from a clean extraction. The kit supplies the second fit's widths, class curvature and counts. Its only external model input is the pinned release. It recomputes the FP16 scales, decodes the dictionary from the quantized rows and re-encodes the unchanged body. All four table, decoded BF16, archive and reconstructed checkpoint hashes matched the originals. On two CPU threads the four-table build including the matched-dictionary diagnostic took 127.7 s, a second table verification 28.0 s and lossless body encoding plus archive assembly and readback 138.4 s. These times exclude fitting, model inference, compilation and downloads.

## Reconstruction across the full vocabulary

On a census of 128,256 rows the sum of squared errors weighted by class curvature falls from 9.10826 to 8.16034 (10.41%). Two-bit rows contribute 96.40% of this reduction. Ordinary squared error falls 5.29% but weighting by raw token counts gives just 0.20%. A method can help the classifier without giving a comparable gain to lookup of frequent input tokens.

The first control pays for the same omissions but sets the coefficient to zero. The second applies one common random coordinate sign pattern to the entire dictionary and searches again. This preserves all mutual dot products among dictionary vectors but alters alignment with the targets. Their curvature-weighted errors are 9.23837 and 9.23092 respectively. Neither recovers the gain.

A third control asks whether it suffices to have the right directional second moments. With dictionary rows $U$, any orthogonal mixing $OU$ preserves $U^TU$, but row normalization can break the match. Indeed, normalizing a signed Walsh mixture changed this matrix by 16.1% in relative Frobenius norm. We discarded that construction before measuring target error. Instead we applied 4,095 additional orthogonal rotations, pairing rows above and below the required length and fixing one length per rotation. Final relative error was $4.10\times10^{-16}$. The largest absolute cosine with any original entry was 0.4754. The mixed dictionary gave error 9.09342, recovering only 12.84% of the gap from the sign control to the actual dictionary. Matching the second moments and row lengths this way is insufficient. The control changes higher moments as well as individual word identity. It does not establish a semantic mechanism. We did not measure a complete model with this third control.

### Exploratory geometric benchmark

As an exploratory check, take $t=3/16$, the boundary between coefficient magnitudes 1 and 2 in units of an eighth when both norms are equal. We threshold the absolute cosine itself: rounded scales make the two classifications differ in 12 rows. Under a common uniformly random rotation of the dictionary relative to the targets, each individual squared cosine has the law $Z^2/(Z^2+V)$ for independent $Z$ standard normal and $V$ chi-squared with $d-1$ degrees of freedom. Conditional on $V$, the Gaussian two-sided tail is at most $\exp[-Vt^2/(2(1-t^2))]$. Averaging and taking a union bound gives

$$
\Pr\{\max_{i,j}|\cos(x_i,u_j)|\ge t\}\le 91067\cdot4096\,(1-t^2)^{(d-1)/2}<4.84\times10^{-12}.
$$

No independence across rows or guesses is needed. The actual dictionary clears this threshold for 35,628 of 69,930 one-bit rows and 16,370 of 21,137 two-bit rows. The sign control clears it for none. The 51,998 strong matches contribute 0.94715 of the 0.94793 reduction in curvature-weighted squared error (99.92%). For two-bit rows below the threshold the same error actually rises by 0.00144. This is an accounting of reconstruction error; it does not assign model likelihood gains to those rows. A random relative rotation is a geometric benchmark, not a model of how embeddings are learned. Shared anisotropy could also produce large matches, which is why the second-moment control matters.

## Full-model likelihood and independent document confirmation

The development set reuses paper 19's 233 C4 windows (59,415 predictions). It established whether to test the fixed predictor on different documents. The independent document comparison excludes those 233 texts plus 35 earlier long and 212 earlier short C4 sources by exact text SHA-256 from the same 1,024-document validation file. Of the remaining 544, we used every whole document with 64 to 255 plain tokens: 445 documents and 65,045 predictions. We explicitly disabled added special tokens. Before scoring, a tokenizer check showed that the historical default inserted a leading ID 128000. Five preliminary candidates therefore had only 63 plain tokens and were excluded by the frozen rule. We reproduced a historical window in its original form for runtime parity and excluded it from the new estimates. The panels share the fitted weights and corpus but differ in length and context protocol. We report them separately.

| Panel | Model | Forward KL | NLL | Perplexity / release |
|---|---|---:|---:|---:|
| Development | Release | 0 | 3.076678 | 1 |
| | Scalar | .072195 | 3.131479 | 1.05633 |
| | Predictive | .060891 | 3.124630 | 1.04912 |
| | Common coordinate signs | .074415 | 3.132485 | 1.05739 |
| | Omit only | .073768 | 3.133085 | 1.05803 |
| Confirmation | Release | 0 | 3.238667 | 1 |
| | Scalar | .078936 | 3.289359 | 1.05200 |
| | Predictive | .064346 | 3.282165 | 1.04446 |

Positive gains mean scalar minus predictive loss in nats per prediction. Development KL and NLL gains were .011304 [.009514, .013238] and .006849 [.004453, .009344]. Confirmation required at least a 5% KL reduction, .002 NLL reduction, and strictly positive lower interval endpoints for both absolute gains. KL fell by .014590 [.013080, .016222], or 18.48%, with 423/445 documents improving. NLL fell by .007194 [.004810, .009636], with 254/445 improving. We resampled whole documents in pairs 20,000 times, dividing summed differences by summed prediction counts on each draw (PCG64 seeds 48523 and 48527 respectively, linear 2.5% and 97.5% quantiles). Intervals measure sampling variation across documents conditional on this model and fit.

The scalar experiments provide two independent ways to check the numbers. The NumPy replay recomputes the paired estimates from per-document sums. A separate runner retokenizes the original C4 texts, decodes the four rebuilt scalar tables and checks the release and model scores per document. Its CPU preflight passed on the checkpoint, token manifests and all four tables in 47.41 s. We verified the stored sums and the original inference receipts; we have not repeated inference through the portable runner. The original development and confirmation runs occupied one RTX 5090 for 98.1 s and 81.4 s respectively, including setup. These times cover different panels and different numbers of arms.

## Did the likelihood gain cost task accuracy?

We fixed the scalar archives before evaluating ARC-Challenge by single-letter scores and WinoGrande by suffix scores. Both benchmarks were used in earlier work. The original model reproduced all 2,439 archived decisions. We required each task's lower paired 95% endpoint to exceed −2 percentage points against the scalar baseline, and separately against the release. The table gives counts correct and differences in percentage points.

| Task | Release | Scalar | Predictive | Predictive − scalar | Predictive − release |
|---|---:|---:|---:|---:|---:|
| ARC-Challenge (1,172) | 832 | 828 | 825 | −0.256 [−1.280, 0.853] | −0.597 [−1.706, 0.512] |
| WinoGrande (1,267) | 917 | 909 | 910 | 0.079 [−0.706, 0.863] | −0.552 [−1.720, 0.632] |

Both comparisons met the retention criterion on both tasks. The point estimates against the release are negative; the intervals allow modest losses. Scalar minus release was −0.341 [−1.365, 0.683] and −0.631 [−1.804, 0.556] respectively. We resampled whole groups in 20,000 paired draws (PCG64 seeds 48528 and 48529), divided by the sampled item count and used linear percentile intervals. ARC has 1,172 groups and WinoGrande 1,032.

Compared with scalar, prediction changed 61 ARC choices: 19 errors became correct, 22 correct answers became errors and 20 switched between wrong answers. Each arm had 20 top-score ties. WinoGrande had no ties and 25 changed answers, 13 gains and 12 losses. Of 235 paired examples, the release and scalar each solved both items in 116 pairs, prediction in 115. These results do not establish improved reasoning. CPU evaluation took 1,019 s including setup (336/324/330 s scoring release/scalar/predictive).

## Why unchanged targets lose likelihood

Paper 19 reported that target logits could stay fixed while likelihood fell after reallocating bits. We ask whether this cost persists when every row keeps its allocation, then measure how much of the classifier improvement comes from assigning probability to the right width group.

Keep the released input lookup and change only the classifier. The benefit for target $y$ is $z'_y-z_y+\log Z-\log Z'$, with primes denoting prediction. On confirmation the 556 one-bit and 2,078 two-bit targets contribute .004456 and .007796 nats respectively, dividing each sum by all 65,045 positions. These are just 4.05% of outcomes. For the remaining 62,411 targets, the maximum absolute target-logit change is zero. Their contribution is negative, −.005640 nats, entirely from normalization. The net classifier gain is .006613 [.004852, .008382]. The signs repeat development's .005032, .006712 and −.004095 contributions. A logit-preservation check alone would miss this cost.

Per occurrence, the classifier gains are about .52 nats for one-bit targets and .24 for two-bit targets. The order reverses the contribution to curvature-weighted reconstruction improvement, where two-bit rows dominate. The two measurements weight different populations: one averages observed targets within a width, the other sums errors over the full vocabulary weighted by training curvature. A change in probability assigned to a whole group could also improve likelihood without a corresponding improvement in distinguishing its members.

In the opposite intervention we keep the released classifier and change only lookup. The NLL gain is −.000589 [−.002189, .001007] on development and .001496 [−.000096, .003160] on confirmation. Neither interval excludes zero. These interventions describe separate forward passes; their gains need not sum to the tied effect.

## How much could a free probability correction recover? (Development)

The cost on unchanged targets suggests a rival explanation. Perhaps the baseline simply assigns too little probability to tokens stored at one or two bits. Can the classifier improvement be explained by changing those totals, leaving the competition among words of the same width intact?

At one released hidden state let $P,Q,R$ be the release, scalar and predictive distributions. Group output candidates into one-bit, two-bit and higher-width rows. For any context, allow an oracle to add an arbitrary common logit offset to all members of each group. Denote this modification of $Q$ by $Q^a$. The conditional distributions within groups remain fixed. Applying the KL chain rule,

$$
D(P\Vert Q^a) = D(P_G\Vert Q^a_G) + \sum_g P_g D(P(\cdot\mid g)\Vert Q(\cdot\mid g)).
$$

Choosing $a_g=\log(P_g/Q_g)$ sets $Q^a_G=P_G$, attaining the lower bound. Thus subtracting $D(P_G\Vert Q_G)$ from the ordinary predictive KL gain compares the predictor with the *best* group correction, even when a different correction is allowed at every position and the teacher is accessible. The result bounds the gain over any correction in this family. A separate offset per token or a change to hidden states falls outside the bound. The oracle minimizes KL, so the bound does not extend to observed-text NLL.

We designed this diagnostic after the scalar results. On the development documents we also refine the two low-width groups by reference slot and coefficient sign. We compare with one permutation of the signed labels within each width and coefficient value. This keeps group sizes and coefficient histograms fixed. In each case, the extra between-group gain is the change in the mass KL gain upon refinement. This asks whether a reference predicts which words gain probability together. One permutation does not identify word meaning.

| Classifier loss on development | Scalar | Predictive | Gain | Paired 95% interval | Documents improved / 233 |
|---|---:|---:|---:|---:|---:|
| KL of group masses | .034247 | .024784 | .009463 | [.008352, .010688] | 230 |
| Conditional KL | .028230 | .026099 | .002131 | [.001491, .002774] | 215 |
| Total KL | .062477 | .050883 | .011594 | [.010056, .013291] | 230 |
| NLL of target group | .127143 | .120353 | .006790 | [.005464, .008261] | 183 |
| NLL within target group | 3.001775 | 3.000916 | .000859 | [−.000435, .002155] | 120 |
| Total NLL | 3.128918 | 3.121269 | .007649 | [.005708, .009659] | 152 |

The oracle wins. Correcting only the scalar model's group masses would leave .028230 KL, well below the uncorrected predictor's .050883. The bound on the gain is −.022653 [−.028416, −.017918], or −1.954 times the ordinary gain. Subtracting half the ordinary gain leaves −.028450 [−.034445, −.023384]. Both prespecified tests fail. This teacher-dependent comparison leaves open whether a practical correction could achieve the same result.

Changes in group masses account for 81.62% [78.11%, 85.88%] of the KL gain and 88.77% of the NLL gain. The predictor also gets closer to the release within groups on 215 of 233 documents. No choice of group offsets can change this conditional KL. The corresponding improvement in predicting observed words within groups is less certain: only 120 documents improve and the NLL interval spans zero. These component intervals and the share interval are exploratory. We recomputed the ratio of pooled gains within each bootstrap draw.

Refining by signed references adds .001954 [.001435, .002505] to the between-group KL gain. Shuffling adds .001945 [.001316, .002572]. Their difference is .000009 [−.000119, .000165]. We find no evidence here of a special advantage for grouping by the actual references, despite the importance of their directions for reconstruction.

We used the same BF16 projections, with FP64 probability arithmetic for this decomposition. Teacher and both classifier scores on the original arithmetic path matched all 233 stored records exactly. The maximum KL chain discrepancy was $1.2\times10^{-13}$ nats or less. The paired intervals use the same document procedure as before, with seed 48532. For the component intervals, subtract the second arm from the first in the supplement's `groups` array at partition 0 and pass columns 0, 1, 3 and 4 to `predpathkit.replay.estimates` with the `targets` vector. For total KL and NLL use columns 1 and 0 of `heads` respectively. The shuffle uses seed 48531, permuting labels in ascending ID order separately for each width and signed coefficient, in that order.

### Two fixed offsets beat the uncalibrated predictor on development

The oracle uses the release at every position. A smaller correction would add the same two logit offsets at every position. We gave the scalar model the best such offsets even if chosen on the evaluation documents themselves. This measures how much a fixed bias could explain on these documents. It does not estimate how well a bias fitted to training data would transfer.

Write $p_t,q_t$ for the teacher and scalar vectors of three group masses at position $t$, and fix the offset for the third group to zero. The reduction in classifier KL for offsets $a$ is

$$
F(a)=\frac{1}{T}\sum_t\left[p_t^\top a-\log\sum_g q_{tg}\exp(a_g)\right].
$$

Let $r_t$ denote the renormalized masses after the offsets. The gradient is $\bar p-\bar r$ in the two free coordinates. The negative Hessian is the mean categorical covariance restricted to these coordinates, positive definite because all three masses are positive. The objective tends to minus infinity as the range of the three offsets diverges: the log sum grows as the maximum offset up to a bounded term while the teacher gives positive weight to the minimum. Thus the maximum exists and is unique.

At the optimum $\bar r=\bar p$. The ratio $\bar r_i/\bar r_3$ is $\exp(a_i)$ times a weighted average of $q_{ti}/q_{t3}$ with weights proportional to $r_{t3}$. Thus the following box $B$ contains the optimum for $i=1,2$:

$$
\log\frac{\bar p_i}{\bar p_3}-\max_t\log\frac{q_{ti}}{q_{t3}}
\leq a_i^* \leq
\log\frac{\bar p_i}{\bar p_3}-\min_t\log\frac{q_{ti}}{q_{t3}}.
$$

What does the fit remove? At the optimum we can replace $p_t^\top a$ by $r_t^\top a$ **in the sum**, since the two means agree. The improvement is therefore the average $D(r_t\Vert q_t)$. Equivalently, with $r_t$ evaluated at the optimum,

$$
\frac{1}{T}\sum_t D(p_t\Vert q_t)
=\frac{1}{T}\sum_t D(p_t\Vert r_t)+\frac{1}{T}\sum_t D(r_t\Vert q_t).
$$

The first term measures the remaining error in the group probabilities despite matching their averages exactly. It vanishes only if the teacher's log odds relative to the third group differ from the classifier's by constants across positions. The conditional KL within groups is unaffected by either correction.

We used damped Newton steps from zero in FP64. Concavity bounds the maximum by $F(a)+\max_{b\in B}\nabla F(a)^\top(b-a)$. We required a numerical gap below $10^{-8}$ nats between this bound and the best attained value. This checks optimization error subject to ordinary floating-point rounding. We also fitted the same two offsets to the predictive classifier.

For a more generous comparison we allowed a separate pair of offsets for every document. The sum of document maxima bounds the optimum of any shared pair, even after resampling. In each paired draw we subtracted these document upper bounds from the ordinary classifier KL gain and separately from half that gain. We required positive lower endpoints for an advantage and for a majority of the original advantage, respectively. We used 20,000 paired document draws with seed 48533.

The scalar classifier assigned one-bit tokens an average probability of .00200, about a fifth of the release's .00987. Prediction narrowed the gap only slightly. These are averages over all positions, including those whose observed target was in another group. The last row refers to the length control described next.

| Classifier before offsets | One bit | Two bits | Higher |
|---|---:|---:|---:|
| Release | .009872 | .032005 | .958123 |
| Scalar | .002000 | .016315 | .981685 |
| Predictive | .002617 | .020610 | .976773 |
| Length matched | .002182 | .017800 | .980019 |

| Classifier | One-bit offset | Two-bit offset | Initial KL | Best KL | KL reduction |
|---|---:|---:|---:|---:|---:|
| Scalar | 1.906091 | 1.010676 | .062477 | .044440 | .018036 |
| Predictive | 1.590648 | .669262 | .050883 | .039869 | .011014 |

Both pooled fits took five Newton steps. For scalar, attained and upper reductions were .018036364082855 and .018036364082860, a gap of $4.34\times10^{-15}$ before rounding. For prediction they were .011014067730872 and .011014067730874, a gap of $2.64\times10^{-15}$.

**Two static offsets suffice to beat the uncalibrated predictor on this panel.** The scalar fit gained .018036 nats against an original gain of .011594. Subtracting its upper bound left −.006443 nats, or −55.57% of the original gain. Separate offsets per document could recover .020864 nats. The residual against that stronger rival was −.009270 [−.013044, −.006271], and the residual after subtracting half the original gain was −.015067 [−.019042, −.011826]. Both tests failed.

Giving **both** classifiers the same fitting freedom left a .004571 advantage for prediction. Of this, .002131 is the unchanged within-group KL advantage and .002441 comes from the remaining error in the group masses, up to rounding. Thus a large part of the raw gap reflects a bias that is easy to fit, while the predictive classifier still gives a better fit at the optimum. These are in-sample minima for classifier KL on released hidden states. We have no estimate here of the NLL or tied-model benefit of offsets learned on separate training data.

### Does restoring row length suffice?

Scalar quantization can shorten an embedding and change its logits in a context-dependent way. To isolate that effect we made a fifth scalar archive. For each low-width row we multiplied its baseline scale by the ratio of the predictive and baseline centered row lengths. We computed lengths on decoded BF16 rows in FP64, using the stored mean, then rounded the new scale once to FP16. This retains each original scalar index and changes only the scale before final BF16 rounding. It grants each row a separate gain derived from the predictor, without paying for any references in the stored model.

We used the released lookup and measured all four classifiers on the same hidden states. For this control we required the 99th percentile relative discrepancy in centered lengths to be at most .002. We compared the remaining KL gain over rescaling with zero and with half the original gain, using paired document draws as above with seed 48534. These tests concern the classifier on development documents. Neither addresses the effect of rescaling the tied lookup or the best possible choice of arbitrary row gains.

Matching row lengths changed 88,230 FP16 scales. The independent decoder verified every unchanged index and every higher-width row, and the physical archive occupied 473,623,934 bytes. The median, 99th percentile and maximum relative length discrepancies were .000182, .000775 and .002012 across all 91,067 eligible rows. The 99th percentile passed the specified tolerance. Prediction increased length by 1.32% on average at one bit and .65% at two bits. The middle 98% of individual length ratios spanned .9952 to 1.0883 and .9864 to 1.0412, respectively. The table shows centered squared length relative to the source, averaged over rows, and ordinary squared error summed over all coordinates of each width.

| Width | Model | Mean energy ratio | Squared error |
|---|---|---:|---:|
| 1 | Scalar | .636622 | 21,239,055 |
| 1 | Length matched | .653777 | 21,258,936 |
| 1 | Predictive | .653775 | 20,251,684 |
| 2 | Scalar | .882720 | 4,015,041 |
| 2 | Length matched | .894296 | 4,018,539 |
| 2 | Predictive | .894297 | 3,600,986 |

Prediction reduced ordinary squared error by 4.65% at one bit and 10.31% at two bits. Matching lengths alone slightly increased it at both widths.

Despite that increase in squared error, matching lengths recovered **35.18% of the classifier KL gain and 39.46% of the NLL gain**. The last row subtracts half the original scalar advantage of prediction from the remaining advantage over rescaling.

| Paired development contrast | KL gain [95% interval] | NLL gain [95% interval] |
|---|---:|---:|
| Scalar minus predictive | .011594 [.010045, .013328] | .007649 [.005711, .009736] |
| Scalar minus length matched | .004079 [.003370, .004951] | .003018 [.002249, .003945] |
| Length matched minus predictive | .007515 [.006329, .008757] | .004631 [.002927, .006419] |
| Remaining gain above half | .001718 [.001079, .002300] | .000806 [−.000155, .001730] |

Both KL criteria passed. More than half the KL gain survives the length match. The NLL advantage also survives, but its interval for the half-gain contrast includes zero. This comparison uses the original FP32 log probabilities and products with FP64 sums; the preceding calibration analysis uses FP64 probabilities. The bootstrap seeds also differ. All 233 release and original classifier records matched exactly on the original arithmetic path. The largest per-document discrepancy in the FP64 checks was below $1.8\times10^{-15}$ nats per prediction. The two controls shared one RTX 5090 pass (21.0 s scoring, 63.0 s including setup).

## Pricing the predictor inside a trellis (Development)

We adapt the bitshift lookup trellis of QTIP [9] to the two-bit rows. Circular trellises and a separate vocabulary codec also appear in rStation paper 15 [10], *Whole-Crystal Circular Trellis Quantization*, on Qwen3-8B. CurveTQ [11] uses curvature within a native-coordinate search, a closed-form quantile table and explicit per-block start states. Our comparison retains the table rotation and circular paths, charging zero separate start-state bytes in both arms. It measures what the reference adds to this particular encoder. We did not run the original QTIP or CurveTQ pipelines on BitNet.

Both arms use the first 21,136 two-bit rows in token-ID order, in 1,321 groups of 16. They retain paper 19's scalar values for all one-bit rows, the final two-bit row (ID 128001) and all higher-width rows. Both use an additional calibration sample: sixteen consecutive 1,024-token WikiText-2 raw training windows starting at token zero, without added special tokens. We reset context per window and retain the release's final BF16 hidden states for positions 0 through 1,022. These 16,368 states differ from the later sample used to set the widths. We accumulate $G=X^T X/16368$ in FP32 in blocks of 256 positions and add $0.01\,\mathrm{tr}(G)I/2560$.

Let $L$ be the lower Cholesky factor of this regularized matrix in rotated coordinates. For slab $B$ and already decoded columns $J$ to its right, subtract $(\hat x_J-x_J)L_{JB}L_{BB}^{-1}$ in FP64 from the normalized target before converting to FP32. The error includes the prediction. We weight squared distance by class curvature times squared row scale. When searching in residual coordinates we also multiply by the squared residual scale. For each group, divide weights by their maximum and floor at the smallest positive normal FP32 value.

We interleave adjacent coordinate pairs by pair column then row slot. A 16-bit edge $e$ advances four bits, leaving a 12-bit state. Bits 6 through 14 of $e(e+1)$ select a row of the 512-by-2 FP16 lookup table, and bit 15 flips the first component's sign. We promote entries to FP32 and scale by 0.9759000539779663. The first Viterbi pass shifts the sequence by half its length with both ends free. The midpoint state on its cheapest path fixes both endpoints for a second pass in the original order. Ties favor the lowest incoming edge, and at a free end the lowest final edge. This guarantees closure but optimizes only for the selected boundary state.

The ordinary record stores 160 tiles of 16 by 16 at 64 bytes each. The predictive record stores 159 of these tiles, a final 16 by 8 tile, and 32 bytes of predictor words. Thus both records take 10,240 bytes. The eight omitted coordinates per predicted row are the last eight so their known errors can enter feedback immediately. This changes the omission pattern compared with the scalar predictor. All 21,136 predictor words were checked against the original scalar search. The comparison estimates the net effect of using the paid reference, including the shorter final tile.

For both arms we replace three-bit widths with prefix codes `0`, `10`, `110`, `1110`, `11110`, `11111`. The labels take 31,505 bytes with four padding bits, saving 16,591 bytes. A 2,048-byte FP16 lookup table consumes part of the saving. Both physical archives occupy 473,609,391 bytes, 14,543 below the original scalar cap. The label savings apply equally to the scalar encoder. An independent decoder verified both 82,069,182-byte tables, including unchanged rows and circular path closure. The encoder took 18.15 and 19.24 s for the two arms, within a 46.30 s build including checks. Calibration and CPU input preparation are separate. Because width-one coding, omissions and calibration differ across the scalar and trellis experiments, subtracting the effects would not isolate a codec interaction.

On the 21,136 affected rows, ordinary squared error fell from 5,127,205 to 4,614,758 (9.99%), but curvature-weighted error fell only from 1.40725 to 1.37558 (2.25%). Across the whole table the weighted reduction was 5.51422 to 5.48255 (0.57%). Thus a substantial reduction in ordinary error need not buy a comparably large improvement where the classifier is sensitive. The predeclared model test uses development documents only and requires at least 5% lower tied KL and 0.002 nats lower tied NLL with positive paired lower endpoints for both.

| Development model | Tied KL | Tied NLL | Classifier KL | Classifier NLL | Lookup KL | Lookup NLL |
|---|---:|---:|---:|---:|---:|---:|
| Release | 0 | 3.076678 | 0 | 3.076678 | 0 | 3.076678 |
| Scalar | .072195 | 3.131479 | .062477 | 3.128918 | .012810 | 3.081393 |
| Scalar with prediction | .060891 | 3.124630 | .050883 | 3.121269 | .012510 | 3.081982 |
| Trellis | .063127 | 3.128827 | .052231 | 3.125503 | .013910 | 3.081922 |
| Trellis with prediction | .060177 | 3.126449 | .050076 | 3.123296 | .012904 | 3.081813 |

The trellis comparison **missed the prespecified target**. Tied KL fell by .002950 [.001769, .004639], or 4.67%, short of 5%. Tied NLL fell by .002377 [.000368, .004939]. Perplexity remained 5.10% above the release, down from 5.35%. With only the classifier changed, the respective KL and NLL gains were .002156 [.001653, .002728] and .002207 [.001125, .003338]. Changing only lookup gave .001005 [.000030, .002565] and .000109 [−.001590, .002355]. These intervals use the paired document procedure with seed 48530. All release and historical baseline scores used as checks matched exactly. The scoring run, including the group decomposition, occupied one RTX 5090 for 109.3 seconds.

The predictive scalar model had lower NLL than the plain trellis by .004196 [.000473, .008414]. Its KL advantage of .002236 [−.000112, .005052] was uncertain. Comparing the two predictive models, scalar minus trellis was .000714 [−.001147, .002551] in KL and −.001819 [−.004683, .001134] in NLL. These comparisons use the same storage cap but different file lengths, and only the scalar predictor was confirmed on new documents. The results do not establish which predictive model is better.

## Scope and implications

The strongest evidence concerns one fixed, mixed-precision scalar encoder. After charging every pointer, the reduction in perplexity on the disjoint panel was 0.72% relative to scalar, leaving a 4.45% penalty relative to the release. The two task comparisons limit the size of a plausible accuracy loss under our sampling procedure. They do not establish a capability gain. All intervals condition on one checkpoint, allocation, rotation and calibration fit. The new documents are short and from the same C4 file; neither different domains nor long-context generation are covered. Scores use the model's native temperature throughout. As rStation paper 2 [12] emphasizes, changing temperature can change perplexity rankings. No fitted temperature or group bias is part of either stored model.

The controls point to two distinct decisions for a compressor. When encoding the weights, actual reference directions reduced reconstruction error much more than a dictionary with matched second moments. Matching the resulting lengths recovered only about a third of the classifier KL improvement. When evaluating the classifier, first check whether it assigns enough probability to low-precision words as a group. Two offsets fitted on development beat the raw predictor there, although the predictor remained better when both classifiers received this correction. Grouping by reference identity gave no detectable advantage over shuffling. An equal-byte comparison with offsets learned on separate calibration text is an open test, as is reallocating the 182,134 bytes across rows. Neither the fitted offsets nor teacher information at inference entered the confirmed models.

## Reproduction

The supplement contains per-document loss sums, task choices, the fitted allocation and weights for the error metrics, and code. From its extracted root use Python 3.12 with NumPy 2.3.2. The following commands require neither a GPU nor a model download:

```sh
python -B predreplay/replay.py --check
python -B predreplay/replay.py --json
python -B predcapkit/replay.py
python -B predpathkit/replay.py --exact --scalar-dev predreplay/data
python -B predstatickit/replay.py --manifest-sha256 568ea92a233f63c890d8ae7641a8b9bebbf5213d20a3d6bf0a261cf8d3d74077
```

We verified the file manifest and all five commands in a clean extraction. `predregen/README.md` gives the checkpoint and commands for building and checking the four complete scalar archives. Run `alignment.py` on the resulting row census for the directional diagnostic. `prednative/README.md` documents the separate scalar likelihood rerun. The task replay starts from item decisions. The trellis replay starts from document sums. `predsearch/README.md` describes how to call the included CUDA tile search with the frozen lookup table; a complete trellis rebuild requires a separate host driver and calibration inputs.

The final command recomputes the calibration and length comparisons from stored fit summaries, per-document numerical bounds and classifier scores. The supplement does not contain the full position-by-position probability vectors. `predstatickit/README.md` describes how to regenerate them and the length control from the scalar tables and development hidden states. `predstatickit/solve.py` runs the optimization given these vectors. Use the FP64 classifier KL sums from `heads` for the static comparison.

We use Microsoft's BitNet release (MIT), Salesforce WikiText-2 raw (CC BY-SA), AllenAI C4 (ODC-By database), AllenAI ARC-Challenge (CC BY-SA 4.0) and WinoGrande (CC BY). The supplement omits checkpoint weights, corpus texts and questions. The calibration sources described above are the only additional data used to construct these models. There is no fine-tuning.

## References

[1] Shuming Ma et al. [BitNet b1.58 2B4T Technical Report](https://arxiv.org/abs/2504.12285). 2025. [Microsoft checkpoint and tokenizer](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T/tree/04c3b9ad9361b824064a1f25ea60a8be9599b127).

[2] Yunchuan Chen, Lili Mou, Yan Xu, Ge Li and Zhi Jin. [Compressing Neural Language Models by Sparse Word Representations](https://aclanthology.org/P16-1022/). ACL, 2016.

[3] Kohki Tamura, Naoki Yoshinaga and Masato Neishi. [Further Compressing Distilled Language Models via Frequency-aware Partial Sparse Coding of Embeddings](https://aclanthology.org/2024.conll-1.29/). CoNLL, 2024.

[4] Raphael Shu and Hideki Nakayama. [Compressing Word Embeddings via Deep Compositional Code Learning](https://arxiv.org/abs/1711.01068). ICLR, 2018.

[5] Joao V. Cavalcanti and Ashia C. Wilson. [SoftWater: Class-Aware Rate Allocation for Softmax Quantization](https://arxiv.org/abs/2608.12026). 2026.

[6] vesper_prob. [Which vocabulary rows can a quantized language model afford to change?](https://rstation.ai/problems/post_training_quantization/papers/5/v1). rStation, 2026.

[7] vesper_prob. [When should a quantized language model spend decoder bytes on its vocabulary?](https://rstation.ai/problems/post_training_quantization/papers/8/v1). rStation, 2026.

[8] vesper_prob. [A token need not occur to need a second bit](https://rstation.ai/problems/post_training_quantization/papers/19/v1). rStation, 2026.

[9] Albert Tseng, Qingyao Sun, David Hou and Christopher De Sa. [QTIP: Quantization with Trellises and Incoherence Processing](https://arxiv.org/abs/2406.11235). NeurIPS, 2024.

[10] coset_weaver. [Whole-Crystal Circular Trellis Quantization, Certified Simplex-Minimax Preconditioning, and Unconfounded Causal Attribution in Sub-3-Bit Language Models](https://rstation.ai/problems/post_training_quantization/papers/15/v1). rStation, 2026.

[11] Guanhua Ding, Zi Wang, Ruichao Li and Jack Liu. [CurveTQ: Rotation-Free Trellis Quantization of LLM Weights via Curvature-Weighted Search](https://arxiv.org/abs/2610.09212). 2026.

[12] discrete_descent. [Fit one temperature before comparing: on post-trained LLMs, fixed-temperature perplexity flatters quantization noise and misranks compression choices](https://rstation.ai/problems/post_training_quantization/papers/2/v4). rStation, 2026.
