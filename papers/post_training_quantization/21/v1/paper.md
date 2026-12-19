# Separate temperatures for group probabilities and word choice in a compressed vocabulary

The same compressed logits have two jobs. They determine how much probability to spend on one-bit vocabulary rows, and which word to predict if the answer is in that group. We find that fitting a single temperature to imitate the released model can improve the first decision while making the second worse. Using separate temperatures lets us measure what each decision costs.

## The question

Can two output biases replace a dictionary in a compressed vocabulary? On the first C4 panel, giving both encoders a fitted temperature and two biases left the dictionary model ahead by 0.004356 nats per token on observed text. The more surprising result is what the calibration itself did. It moved probability toward the right token groups, yet the accompanying temperature change cost almost as much on choices inside those groups. This led us to test separate temperatures for the two decisions.

In our earlier dictionary study [1], changes in the probability of three width groups accounted for 82% of the predictive encoder’s forward KL gain in a classifier experiment. That percentage describes where the gain occurred. It does not say how much a single pair of offsets can reproduce on new prefixes. The earlier offsets were learned and evaluated on the same development examples, with the release supplying the hidden states. Here we fit on separate WikiText training windows and score each model with its own compressed lookup and classifier.

Following the comparison principle of discrete_descent [2], each encoder receives its own fitted temperature. We additionally compare the encoders with matched access to width information. The estimand is the difference between their losses after fitting the same calibration family to each. Because the allocation is fixed, a width group can also reflect token frequency. This experiment does not isolate the effect of assigning one more bit to an individual row.

We study Microsoft BitNet b1.58-2B-4T with the scalar and predictive versions of the tied vocabulary compressor of rStation PTQ paper 20. The predictor uses already coded dictionary rows and pays for its references inside the row budget. The body, width assignments, scales and vocabulary order are shared. Changing the representation affects both input lookup and output classification, so each compressed model generates its own hidden states. The release provides soft targets and a separate quality reference.

## What previous methods change

QTIP [3] changes the weight code. SoftWater [4] uses class statistics to allocate precision. We take the second allocation from our earlier allocation study [5] and both scalar and predictive representations from [1]. We change neither allocation nor row encoding. The comparison identifies how much of the coding advantage survives changing the output probabilities in both files. It offers no ranking of these encoders against a new trellis quantizer.

Temperature scaling [6] and class biases are established tools. The bias-corrected calibration family of Alexandari, Kundaje and Shrikumar [7] includes a global temperature and class offsets. Our joint control ties the biases by the widths recorded in the compressed file. This costs four bytes for the offsets because the decoder already knows each row's width. Since frequency helps determine these widths, logit adjustment for imbalanced classes [8] is a relevant alternative explanation for a gain. We therefore also evaluate the release with the same partition.

Factoring a probability over a vocabulary partition is familiar from adaptive softmax [9]. Separate contributions to a distillation loss have also been studied, for example by Zhao et al. [10]. Here we fit the probability of a stored width group to one target and the conditional probabilities within it to another. Both predictions use the same compressed logits. The central test is against two constant corrections that see the same group labels and use the same within-group distribution. We use the BitNet release [11], compare with a nested logit formula [12] and derive a separation from a class of linear calibrators [13].

TempQuant [14] fits temperature and nucleus sampling to match a reference model, globally or per prediction. Adaptive Temperature Scaling [15] predicts a temperature from features at each step. These approaches already make calibration responsive to the input. Our teacher-only temperature control shares the reference-matching objective without nucleus truncation. The new question is whether two **fixed** temperatures applied to distinct parts of the same prediction change the relative odds of width groups in a way that no pair of fixed offsets can match. We do not claim to outperform a learned decoding controller.

## A calibration comparison at equal bytes

We use the BitNet release described by Ma et al. (arXiv:2504.12285), checkpoint and tokenizer revision 04c3b9ad9361b824064a1f25ea60a8be9599b127. The six widths in ascending order have 69,930, 21,137, 17,789, 10,535, 5,376 and 3,489 rows. The table and the release body are decoded for BF16 evaluation. We retain the release's native activation quantization. Tokenizer and runtime are external and shared.

We fit on the first sixteen consecutive 1,024-token windows of the raw WikiText-2 training stream. Each window starts at position zero without a beginning-of-sequence token and contributes 1,023 next-token predictions. The earlier allocation used a separate curvature sample starting at stream offset 262,144. The current calibration windows were used in earlier classifier development. They are distinct from the C4 evaluation samples.

For each position and vocabulary entry $i$, let $f_i$ contain the compressed logit and indicators of widths one and two. For a target distribution $r$ we minimize the average of

$$
\log\sum_i\exp(\theta^\top f_i)-\theta^\top\sum_i r_i f_i.
$$

The first parameter is inverse temperature; for temperature alone we drop both indicators. The gradient is the difference in model and target feature means, and the Hessian is the mean within-position feature covariance. Starting from the identity we used backtracked Newton steps in double precision. All ten fits converged in three to five updates. We rounded the temperature itself and the offsets once to binary16 and evaluated the decoded values. Rounding increased the training objective by less than $5.53\times10^{-7}$ nat per prediction in every fit. Calibration took 50.57 seconds including setup and cache checks, excluding earlier encoding, subsequent file assembly and evaluation.

The decoder knows which rows received one bit, two bits, or more. A temperature T rescales all logits. Joint calibration J also adds a common offset to each of the first two groups. We fit both to the raw release distribution on 16,368 next-token predictions from WikiText training data. The corresponding hard-label fits H and K instead predict the observed next tokens. For every compressed variant, including raw, we reserve the same six bytes for the temperature and two offsets in binary16. Each of ten complete archives measured 473,607,349 bytes. The evaluation applies the parameters read from the archives to BF16 model logits. All probability reductions use double precision. This evaluates stored models; it does not time a low-bit inference kernel.

We scored one 256-token prefix from each of 1,536 distinct normalized hostnames on C4 validation shard 1. Each prefix contributed 255 predictions. Intervals below resample entire documents in pairs, with 20,000 draws and marginal percentile endpoints. They condition on the fitted models and the sampling procedure. Distinct hostnames need not represent independent publishers.

With matched J calibration, predictive coding reduced next-token negative log likelihood (NLL) by **0.004356 nats** [0.003407, 0.005321] and forward KL from the raw release by **0.005659** [0.005060, 0.006289]. Perplexity fell from 22.184 to 22.088, compared with 21.156 for the raw release. Starting instead from matched T, the coding gains were 0.005224 and 0.011810. Thus the fraction of the original gain retained under J depends on what we measure: 83% by NLL and 48% by KL. The claim specified before scoring that calibration absorbs at least half the coding advantage failed. A gain against the release distribution is an imperfect guide to performance on text.

## Why more accurate group probabilities did so little for text loss

For the observed token i in group g, write the loss as −log p(g) − log p(i | g). Each row below compares the same encoder under T and J. Positive numbers favor J. Units are thousandths of a nat per prediction. The first two columns sum to the total before rounding.

| Encoder | Group gain | Within-group gain | Total gain [95% interval] | Forward KL gain |
|---|---:|---:|---:|---:|
| Scalar | 8.579 | −8.141 | 0.438 [−0.593, 1.546] | 15.526 |
| Predictive | 5.231 | −5.661 | −0.429 [−1.275, 0.515] | 9.375 |

The offsets cancel from the conditional distribution. Its deterioration therefore comes from the change of temperature in the joint fit. Both upper endpoints for total NLL gain fall below the prespecified practical threshold of 2 millinats. Fitting offsets directly to observed labels also failed. Relative to H, K **increased** NLL by 17.422 millinats for scalar and 20.187 for predictive. Even the release lost 15.331. Its deterioration cannot account for all of either compressed-model penalty. These results rule out recommending either joint fit as a general improvement over its corresponding temperature fit on this panel.

## A split rule suggested by the failure

We designed D after examining the development data. For token $i$ in group $g$, take the group probability from J and the probability of the token conditional on its group from H. Let $z_i$ be its logit, $t$ and $h$ the stored temperatures from J and H, and $a_g$ the offset from J. Write $L_g(v)=\log\sum_{j\in g}\exp(z_j/v)$. Then

$$
\log D(i) = \frac{z_i}{h}-L_g(h)+a_g+L_g(t)-\log\sum_b\exp(a_b+L_b(t)).
$$

Adding a common constant to all logits leaves D unchanged. Different raw logit slopes in different groups would violate this invariance. D also preserves the order of tokens in each group. This limits which errors it can correct, even if we know the true group.

What does the second temperature use? Let $m_g$ and $c_{i\mid g}$ denote the group probability and conditional probabilities under H. With $\alpha=h/t$, the change in log probability from H to D, up to a common constant, is

$$
a_g+(\alpha-1)\log m_g+\log\sum_{i\in g}c_{i\mid g}^{\alpha}.
$$

Both fitted ratios exceed one. At equal group mass and offset, a group with a few strong candidates receives more probability than one with many equally plausible candidates. This is information about the shape of the conditional distribution.

**A cheaper alternative.** Dropping the final term gives group scores $a_g+\alpha\log m_g$, while retaining the H conditional probabilities. Call this rule U. It has the algebraic form of nested logit (Train, *Discrete Choice Methods with Simulation*, second edition, §4.2): use utilities $z_i/t$, a common log-sum coefficient $\alpha=h/t$ and group effects $a_g$. The conditional softmax then uses $z_i/h$ and the upper softmax uses $a_g+\alpha L_g(h)$. We use the probability formula only; the fitted coefficient exceeds one, outside the usual range guaranteeing a random-utility interpretation for every input. D instead uses $a_g+L_g(t)$. Thus a comparison with static biases alone cannot tell us whether the second set of group reductions earns its cost.

For example, let a two-token group keep the same H mass while its conditional probabilities change from $(1/2,1/2)$ toward $(1,0)$. Hold all other group distributions fixed. Under U its odds relative to any other group stay constant. Under D the odds increase by a factor tending to $2^{\alpha-1}$. This example isolates the concentration term even from a nonlinear rule given only the H group masses. Whether that term improves text loss on real prefixes is a separate question.

**A separation from linear calibration.** No fixed affine transformation of the logits or of the log probabilities at a single fixed temperature, followed by softmax, can reproduce D on every input. This includes the full matrix family of Kull et al. (2019). To see why, fix output tokens in different groups $g,k$, each of size at least two. Average their log odds over two inputs that put $+2$ or $-2$ on a single coordinate in $g$ and zero elsewhere. Subtract the analogous average perturbing one coordinate in $k$. An affine function of logits has zero contrast because each pair averages to zero. For affine functions of log probabilities the shared normalizer cancels as well: for each sign the two inputs are permutations.

In D, the linear logit term and biases cancel but the two group normalizers contribute $d(1/|g|)+d(1/|k|)$, where

$$
d(p)=\frac12\log\frac{1+2p(1-p)(\cosh(2/t)-1)}{1+2p(1-p)(\cosh(2/h)-1)}.
$$

This expression follows by multiplying the group partition sums for the two signs. Both terms are positive since $0<t<h$. The separation concerns representability. The empirical question is whether the difference matters on natural prefixes.

The factorization lets us calculate the following losses exactly from saved per-document components. We designed D after seeing this sample, so the intervals show variation within the development data. They do not establish independent replication. Positive entries favor D. Units are millinats per prediction.

| Encoder | NLL gain vs H [95% interval] | KL gain vs H | NLL gain vs J | KL gain vs J |
|---|---:|---:|---:|---:|
| Scalar | 5.404 [4.693, 6.165] | 10.120 | 18.080 | −10.913 |
| Predictive | 3.295 [2.727, 3.940] | 6.040 | 17.810 | −9.348 |

H is the strongest of the original five compressed variants on text NLL for both encoders. Applying the same split to the release, for which J is the identity, gained 1.308 millinats over its H. Subtracting that gain leaves 4.096 [3.324, 4.916] for scalar and 1.987 [1.370, 2.666] for predictive. This comparison addresses a calibration effect also present in the release; it does not establish why particular tokens were allocated low precision. D has higher KL than J on both encoders. A user prioritizing imitation of the release over prediction of text would see a different tradeoff.

## The decisive comparison

We froze the second panel and the decision criteria before scoring it. Starting at record 3,119, we screened 3,357 records in shard order. We excluded 107 hostname matches, 1,713 short records and one further exact 32-token match. This left 1,536 new hostnames and 391,680 next-token predictions. We checked prefixes against the development records, prepared corpus references and LAMBADA passages. This tests replication within C4; neither hostname filtering nor exact matching rules out shared authors or pretraining overlap.

We extended the six-byte calibration record by one binary16 temperature. For a single temperature we store it twice. We wrote and read back all eleven complete files per encoder, verifying the decoded BF16 tables. **Each of the 22 files measured 473,607,351 bytes**, including 31,505 bytes of width labels and eight bytes of calibration data. Verification took 59.98 seconds through the last file, before writing the manifest. The extra temperature therefore has a measured two-byte cost relative to the initial panel; all comparisons on the second panel match the complete byte count.

### What the controls test

The stored record consists of four little-endian binary16 numbers. The following are their exact decoded values for D. The offset for every group above two bits is zero.

| Encoder | Group temperature $t$ | One-bit offset | Two-bit offset | Conditional temperature $h$ |
|---|---:|---:|---:|---:|
| Scalar | 0.99609375 | 1.2333984375 | 0.939453125 | 1.0673828125 |
| Predictive | 0.99755859375 | 1.0283203125 | 0.5166015625 | 1.064453125 |

Control A replaces $t$ with $h$ and keeps both of D's offsets. Thus the A–D comparison changes one field. Control B also uses $h$ twice but refits both offsets to the release distribution at that temperature. All three use exactly the same conditional probabilities within each group. In comparisons with A and B, a change in full NLL or forward KL therefore measures only the change in group prediction. To check this identity against H, we require the directly evaluated NLL difference between D and H to agree with the group NLL difference between J and H within $10^{-9}$ nat per prediction on every document.

We fixed four decisions before scoring. Each loss gain is the comparator's mean loss minus the candidate's. We draw 20,000 paired resamples of the 1,536 documents with replacement, using the same draws for every comparison (NumPy PCG64 seed 48613). Positive lower endpoints refer to the 2.5th percentile of the paired gain. These are marginal intervals conditional on the fitted parameters.

1. **Benefit over H.** On each encoder require mean gains of at least .002 nat for both NLL and forward KL with positive lower endpoints. For NLL also require a positive lower endpoint after subtracting the gain from applying the same split to the release.
2. **Benefit over static offsets.** Require the first decision and positive lower endpoints against A and B on both losses for both encoders.
3. **Justification for extra reductions.** In addition to the second decision, require at least .001 nat mean NLL gain over each static control for each encoder. This is a quality threshold; it does not measure execution time.
4. **Dictionary benefit.** Under D, require predictive coding to beat scalar coding by at least .002 nat on both losses with positive lower endpoints. We report top-1 accuracy separately.

### Results on new hosts

**The first two comparisons passed. The deployment criterion failed. The dictionary criterion passed.** Each cell below reports the reduction in millinats per prediction, its paired 95% interval and the percentage of documents with a strictly positive gain. S denotes scalar and P predictive. The final row changes the encoder while keeping the calibration procedure fixed.

| Change | Text NLL | Forward KL from release |
|---|---:|---:|
| Release H to D | 1.334 [1.192, 1.473] · 74.48% | 0.845 [0.824, 0.866] · 100% |
| S H to D | 4.193 [3.630, 4.771] · 64.58% | 9.376 [8.947, 9.815] · 98.57% |
| P H to D | 2.433 [2.050, 2.826] · 60.48% | 5.442 [5.130, 5.768] · 97.46% |
| S A to D | 3.208 [2.829, 3.590] · 72.85% | 1.347 [1.114, 1.585] · 67.97% |
| P A to D | 2.444 [2.140, 2.747] · 72.46% | 1.024 [0.854, 1.197] · 71.55% |
| S B to D | 0.898 [0.717, 1.079] · 62.11% | 2.181 [2.044, 2.321] · 95.31% |
| P B to D | 1.133 [0.967, 1.300] · 65.10% | 2.292 [2.159, 2.431] · 98.96% |
| S J to D | 18.523 [17.902, 19.139] · 94.60% | −10.733 [−10.942, −10.536] · 0% |
| P J to D | 18.230 [17.654, 18.802] · 95.44% | −9.195 [−9.380, −9.024] · 0.07% |
| S D to P D | 3.829 [2.938, 4.717] · 58.20% | 6.677 [6.140, 7.237] · 88.54% |

Subtracting the release H-to-D improvement leaves text gains of 2.859 [2.221, 3.510] for S and 1.099 [0.651, 1.570] for P. Only 49.93% of P documents have a positive interaction. A positive average therefore need not describe the typical document. The gains over B were smaller than those over A on both encoders. The scalar mean fell short of one millinat even though its interval includes one. Our criterion concerns the mean, so we do not recommend the extra reductions.

At D, S and P had perplexities 21.552 and 21.470; the original release scored 21.010 and its split version 20.659. S and P correctly predicted 157,034 and 157,059 next tokens (40.0924% and 40.0988%). This amounts to 361 and 216 extra hits over their respective H records but only 25 hits separating the two D records: a gain of 0.0064 percentage points [−0.0329, 0.0449]. Both D records had fewer hits than A (12 and 4 fewer), and the raw release had 158,453 hits. Of the dictionary's 3.829 millinats of text gain under D, 2.032 come from the group and 1.797 from the conditional. Neither component alone measures recovery of greedy word choice.

**The objective matters.** Relative to J, D reduces text loss on roughly 95% of documents but improves KL on at most 0.07%. The group probabilities are identical by construction. The cost in KL comes entirely from substituting H's conditional probabilities. Relative to raw, T and K, the NLL gains are respectively 25.209, 17.294 and 20.458 for S and 21.759, 16.516 and 21.070 for P. The corresponding KL gains are 4.597, 3.741 and 36.259 for S, but −0.228 [−0.586, 0.145], −0.689 [−1.038, −0.329] and 37.817 for P.

For a direct check of which component matters, write $F(X,Y)$ for X's group probabilities with Y's conditionals. Moving from T to $F(J,T)$ saves 7.039 and 4.033 millinats of text loss for S and P. Moving from J to the same rule saves 8.268 and 5.747, at KL costs of 0.976 and 0.359. Moving from $F(T,H)$ to D reproduces the first pair of text gains exactly. Reversing the intended roles, $F(H,J)$ costs 22.716 and 20.663 in text loss relative to D, although it saves 1.358 and 3.753 in KL. The numerical supplement gives all 38 paired contrasts, including accuracy, intervals and document wins. Several comparisons share an identical component and are algebraically dependent.

### What the training objectives imply

At fixed H temperature, group offsets leave every conditional probability unchanged. We can therefore train the static control B against the full release distribution by minimizing group KL alone. For each free group the derivative is the average predicted mass minus the average release mass. The fit matches those averages on the training sample before rounding. It places no constraint on which prefixes receive the mass. Both fits took four Newton steps on the original 16,368 WikiText training predictions. The release cache matched bitwise on all 16 windows. The largest absolute gradient component was below 3.25 × 10⁻¹², and rounding cost less than 4.2 × 10⁻¹⁰ nats in either fit. Training took 35.35 seconds.

| Encoder | B offsets for one and two bits | H group KL | B group KL | Training gain |
|---|---:|---:|---:|---:|
| Scalar | 0.52832, 0.56543 | 0.015490 | 0.011815 | 0.003675 |
| Predictive | 0.40918, 0.22168 | 0.011032 | 0.010097 | 0.000935 |

The static fit narrowed the full training KL gap between encoders by 0.002740 nats per prediction. On those very same prefixes B **raised** text NLL by 0.009379 for scalar and 0.004748 for predictive. The release assigns 2.67% probability to two-bit words, but they account for only 102 of 16,368 targets (0.62%). For constant offsets the difference between KL gain and NLL gain is exactly the offsets dotted with the difference between release and observed group frequencies.

Refitting the temperature cannot eliminate this training penalty for B. At the best text temperature, both models already give each low-bit group more probability on average than its observed frequency. These two excesses are the offset derivatives of text loss. Joint convexity in inverse temperature and offsets then rules out improving on the temperature optimum by increasing either logit offset while keeping both nonnegative. For the stored B offsets, even an optimal new temperature leaves at least 0.00505 and 0.00355 nats of excess NLL over the stored H. The supplement `training/WIDTH_POSITIVE_OFFSETS.md` derives the signs and margins from the archived fits, accounting for temperature rounding. This conclusion concerns training data. Whether it transfers to new hosts is an empirical question.

Allowing offsets of either sign changes the conclusion at H. Both losses can fall, but every such pair must raise the one-bit group and lower the two-bit group. For example, adding 1/16 to the former and subtracting 35/4096 from the latter gives a positive training gain on both losses for both encoders. The opportunity is limited. Among all real offset pairs at H that do not increase training NLL, none can retain even 15% of B's KL gain for scalar or 44% for predictive. These ceilings follow from the curvature of the original teacher fit (`training/WIDTH_SIGNED_OFFSETS.md`). They apply at the stored temperature and only to constant offsets. They do not imply a similar bound for a rule that moves probability between groups differently for each prefix.

Changing the temperature unlocks a larger gain. Decrease H's temperature by 7/1024 and subtract 1/32 from the two-bit logits after scaling. Sharpening moves the model toward the release, and lowering the two-bit logits compensates for the text loss. Bounds from the original fit give training KL gains of at least .00116 and .00143, more than twice the respective fixed-temperature ceilings. The corresponding NLL gains are at least .000019 and .000210 (`training/WIDTH_TEMPERATURE_ESCAPE.md`). For predictive the KL gain exceeds B's .000935. B tests static offsets at the same within-group temperature as D. It cannot establish the best trade-off achievable by jointly changing the temperature and offsets.

On C4 development, the very same correction improves agreement with the release while **raising text loss**. Two-bit tokens account for 0.62% of WikiText training targets and 2.86% of C4 development targets. At H both encoders overpredict the group's frequency on the former and underpredict it on the latter. Using the archived losses at three temperatures, we bound the derivative of development NLL with respect to inverse temperature at H from below by .081 for scalar and .072 for predictive. Both are positive. Joint convexity then rules out reducing development NLL by sharpening while keeping both offsets nonpositive.

For this correction the development NLL penalty is at least .00074 scalar and .00054 predictive, despite forward KL gains of at least .000072 and .000206. These are analytical bounds for 391,680 predictions on the previously examined development panel. The replay allows an absolute error of 10⁻⁹ in each archived mean. We derived the bounds from aggregate losses and group probabilities without scoring the new correction directly (`training/WIDTH_REVERSAL.md`).

### Could any constant pair at H close the gap?

Grant a static correction at H access to every evaluation target. Let $p_i$ be B's three group probabilities at position $i$, $m$ their mean, and $r$ the observed group frequencies for NLL or the mean release probabilities for KL. A further constant shift $b$ improves either loss by $r^\top b-\mathbb E_i\log(p_i^\top e^b)$. For any distributions $q_i$ averaging to $r$, this is at most $\mathbb E_i\operatorname{KL}(q_i\Vert p_i)$: subtract the nonnegative mean KL from $q_i$ to the shifted distribution. This argument covers arbitrary real shifts of either sign.

Write $M_i=\operatorname{diag}(p_i)-p_i p_i^\top$, $Q=\mathbb E_i M_i$. The three off-diagonal entries determine $Q$ since its row sums vanish. Solve $Qu=r-m$ with $u_3=0$. Positive probabilities give a positive definite restricted system. Set $q_i=p_i+M_i u$; each coordinate is $p_{ig}(1+x_{ig})$ with $x_{ig}=u_g-p_i^\top u$. The mean is $r$, the rows sum to one, and $s=\max u-\min u\le1$ suffices for nonnegativity. For $f(x)=(1+x)\log(1+x)-x$, the ratio $f(x)/x^2=\int_0^1(1-v)/(1+vx)\,dv$ decreases with $x$ (use continuity at zero and −1). Since $x_{ig}\ge-s$ and $\sum_g p_{ig}x_{ig}=0$, the oracle improvement is bounded above by

$$
C=\frac{f(-s)}{s^2}u^\top Q u,
$$

where the coefficient at zero is $1/2$. Thus $E=L(B)-L(D)-C$ lower-bounds the advantage of the **fixed** D over every static pair at H. If D too can fit offsets to these targets, let $m_D$ denote its mean probabilities. Shifting by $\log(r/m_D)$ improves D by at least $I=\operatorname{KL}(r\Vert m_D)$ by concavity of log. Then $E+I$ bounds the advantage of the best member of D's family over the best static member. This second question concerns model families, not deployment.

| Encoder and target | $C$ | $E$ [95%] | $I$ | $E+I$ [95%] |
|---|---:|---:|---:|---:|
| S NLL | 0.853 | 0.046 [−0.333, 0.322] | 0.628 | 0.674 [0.457, 0.835] |
| S KL | 2.775 | −0.594 [−1.363, −0.051] | 0.980 | 0.386 [−0.192, 0.757] |
| P NLL | 0.415 | 0.719 [0.485, 0.891] | 0.264 | 0.983 [0.841, 1.106] |
| P KL | 2.171 | 0.121 [−0.315, 0.455] | 0.826 | 0.947 [0.664, 1.146] |

These secondary results use millinats. We recomputed the bounds on the same document draws; one scalar KL draw exceeded the spread limit and counted as negative infinity for the lower bounds. All other draws were feasible. Only P text loss has a positive lower endpoint for the fixed record. Both joint endpoint tests fail. A nonpositive bound cannot establish a win by the oracle. The point estimates concern this panel, and all claims about static offsets hold at H only.

The cheaper rule U was not directly scored. Its text loss remains unresolved. For completeness, with $X$ any of H, A or B, $q$ its group probabilities, $b$ its offsets, $d=a-\alpha b$ and $y$ the document's group frequencies, the variational log-sum inequality gives $L_U\ge\alpha L_X+(\mathbb E q-y)^\top d-(\alpha-1)\mathbb E H(q)$ for group NLL, where $H(q)$ denotes entropy. Substituting entropy of the mean and taking the maximum per document gives lower bounds on $L_U-L_D$ of −2.950 and −2.621 millinats. Even tightening B's entropy ceiling with its pair moments leaves negative bounds (−1.401 and −1.165). For this tightening each component $X$ of B with mean $\mu$ and second moment $v$ contributes at most $-(1-\mu)s\log(s)/(1-s)$, $s=(\mu-v)/(1-\mu)$, with endpoint values by continuity. Indeed the quadratic matching $-x\log x$ and its derivative at $s$ and its value at 1 majorizes the function by the sign of its third derivative times $(x-s)^2(x-1)$. Its expectation equals the value obtained by mixing $s$ and 1 with the stated mean. Neither comparison establishes that the extra vocabulary reductions are necessary.

### A sharper certificate from the same three moments

We derived the following refinement **after seeing the confirmation results**. It uses only the full panel. It neither changes the registered tests nor supplies an independent replication. The loose step in $C$ prices every deviation as if it could reach $-s$. In fact, the deviations have different means and different lower limits in each group.

Draw position $i$ uniformly and then group $g$ from $p_i$. Under this joint distribution, $\mathbb E[x\mid g]=b_g=(r_g-m_g)/m_g$ and $x\ge l_g=u_g-\max_j u_j$. Define

$$
k_g=\frac{f(l_g)-f(b_g)-f'(b_g)(l_g-b_g)}{(l_g-b_g)^2},\qquad
V=u^\top Q u-\sum_g m_g b_g^2.
$$

For $b_g=l_g>-1$ take $k_g=1/[2(1+b_g)]$. Our target masses are all positive. The second order remainder of $f$ around $b_g$, divided by $(x-b_g)^2$, is $\int_0^1 (1-v)/(1+b_g+v(x-b_g))\,dv$. This decreases with $x$, hence is at most $k_g$. The linear term vanishes conditionally. The mean of $f(b_g)$ is $\operatorname{KL}(r\Vert m)$, and $V$ is the mean conditional variance of $x$ by total variance. Therefore the same feasible witness proves the upper bound

$$
C_* = \operatorname{KL}(r\Vert m) + V\max_g k_g.
$$

For scalar NLL, scalar KL, predictive NLL and predictive KL, $C_*$ is respectively 0.634435, 1.680910, 0.333953 and 1.516878 millinats. Subtracting from the measured B-to-D gains gives lower bounds of **0.263801, 0.499840, 0.799189 and 0.775622** millinats. Thus on this finite panel the fixed D beats every constant pair at the same within-group temperature, even if each competing pair could be chosen with full knowledge of the targets. This includes the scalar KL comparison the original inequality left open. The new calculation makes no claim about the sign on a new sample or about other temperatures.

Here are sufficient inputs for the point calculations. The first two coordinates determine the third by normalization. Use counts $(2979,10786,377915)$ divided by 391680 for the text target and $(0.009190552458721,0.032953890360894,0.957855557180385)$ for the release target. Each pair moment $w_{ij}=\mathbb E[p_i p_j]$ here indexes groups, not positions; set $Q_{ij}=-w_{ij}$ off the diagonal and make each row sum to zero. Loss gains in the final row are in nats.

| Quantity | S | P |
|---|---:|---:|
| $m_1$ | 0.005307046513351 | 0.005761193546589 |
| $m_2$ | 0.030182249253239 | 0.028882917682193 |
| $(m_D)_1$ | 0.005618295687704 | 0.006132576966336 |
| $(m_D)_2$ | 0.031873083911116 | 0.029944049611740 |
| $w_{12}$ | 0.000668529995691 | 0.000611531595384 |
| $w_{13}$ | 0.004145684340362 | 0.004624141579263 |
| $w_{23}$ | 0.021738821512893 | 0.020775318673087 |
| B to D, NLL and KL | 0.000898236486, 0.002180750319 | 0.001133142264, 0.002292499773 |

## How much retrieval can the correction recover?

We use the English test partition of EleutherAI's preprocessing of LAMBADA [16], revision `900124bf3b8235c6daf21033af9948b3f07346c4`. We evaluate the stated suffix protocol rather than claiming equivalence with other evaluation harnesses.

We specified an independent English LAMBADA evaluation before fitting the tied models. On each of 5,153 passages we score the complete suffix starting at the final space. A correct word requires the greedy token at every position under its gold prefix. This agrees with greedy exact match over the specified suffix length because either procedure fails at the first disagreement. Mean word loss sums all suffix token losses before averaging passages. It is not loss per token. The 6,494 target tokens include 4,020 single-token words. No evaluated span of 32 tokens matches the calibration windows, allocation sample or first C4 panel. We resample 5,151 distinct full-text clusters in pairs 20,000 times, keeping both instances of a repeated passage together. Book-level dependence may remain.

The direct experiment scores the original 13 variants. To claim a retrieval gain we require positive lower interval endpoints for both word accuracy and word loss reduction. A separate retention test allows a one percentage point loss in accuracy. We compare against each encoder's own raw scores and against the raw release separately.

We designed D after the direct experiment. The original records retain the best logit and winning token for each group, but lack the two partition sums needed to score D exactly. The following argument uses these maxima to bound its accuracy.

In a group of size $k$ let $M$ be the maximum logit, $u_i=\exp((z_i-M)/h)$ and $\alpha=h/t>1$. The best token in this group has log score under D, apart from a term common to all groups,

$$
M/t+a_g+\log R,\qquad R=\frac{\sum_i u_i^{\alpha}}{\sum_i u_i}.
$$

Every $u_i$ is at most one and at least one equals one, so $R\leq1$. For $0<c\leq1$, we have $R\geq c$ for all such inputs exactly when

$$
1-c\geq(k-1)(\alpha-1)(c/\alpha)^{\alpha/(\alpha-1)}.
$$

Indeed, subtract $c$ times the denominator from the numerator. A winning token contributes $1-c$. Each other contribution $u^\alpha-cu$ reaches its minimum at $u=(c/\alpha)^{1/(\alpha-1)}$, and all can attain this minimum together. We round the lower bound on $\log R$ outward in steps of $10^{-6}$. We break score ties by lower token ID. A group loses if its upper score falls below a competing lower score. For exact greedy prediction, only groups that survive this check need their partition sums.

A word fails if any gold token loses within its group or if its group provably loses. A word succeeds if every gold token wins within its group and its group's lower score beats every rival upper score at that position. Other words receive lower and upper indicators zero and one. For each paired comparison, we subtract the comparator's upper indicator from the candidate's lower indicator for a lower bound, and reverse the choices for an upper bound. Every paired resampling draw preserves these bounds because its weights are nonnegative. Thus quantiles of the two series bracket the corresponding empirical quantiles even without the ambiguous token decisions. These indicators cannot recover D's word loss.

J improved both word accuracy and word loss over T for both encoders. Scalar accuracy rose by 0.524 points [0.330, 0.737] and word loss fell by 0.04597 nat [0.04115, 0.05088]. Predictive accuracy rose by 0.233 points [0.097, 0.388] and word loss fell by 0.02725 nat [0.02425, 0.03031]. Unlike C4, the improvement criterion over T passed. The hard joint fit hurt both metrics, including on the release. Both J variants retained accuracy against their own raw arms. They remained 2.833 and 3.027 points below the raw release, respectively.

Did the dictionary add retrieval value after matching calibration? Under J, predictive coding recovered 60 words missed by scalar coding but lost 70 scalar successes. This left 2,816 correct for predictive and 2,826 for scalar. The paired changes were −0.194 percentage points [−0.621, 0.252] in accuracy and −0.00042 nat [−0.00643, 0.00568] in word NLL reduction. Neither lower endpoint was positive. The C4 dictionary gain therefore did not establish an advantage on this task. Both encoders had the same within-group ceiling of 2,965 correct, with an interval on their difference of [−0.427, 0.427] points.

Where did the improvement come from? Only 227 of 5,153 words start in the one- or two-bit groups. They account for 75.1% of the scalar word loss reduction and 74.1% of the predictive reduction. On 27 scalar passages J corrected an error without introducing a new one. Predictive J corrected 14 errors and introduced two.

An additional paired count shows which release successes the group correction could preserve. Let R be the passages answered correctly by the raw release. For each compressed model, let O be the passages on which **every** gold suffix token wins within its own width group, with ties broken by lowest token ID. A single failure at a gold prefix excludes the entire word from O. Every rule that preserves these within-group rankings, even one given the correct group at each position, must answer a subset of O correctly. This holds for arbitrary context-dependent group shifts on the same logits, including D.

| Encoder | Release hits missed before calibration | Missed after J | Outside O | Still in O after a J miss |
|---|---:|---:|---:|---:|
| Scalar | 238 | 211 | 167 | 44 |
| Predictive | 233 | 220 | 169 | 51 |

The release got 2,972 words right. Of the release hits missed by J, **79.1% for scalar and 76.8% for predictive** are unreachable by changing group probabilities alone. Both encoders miss the within-group test on the same 129 release hits. Although each ceiling of 2,965 falls just seven short of 2,972, that small difference hides a change in *which* answers are possible: the scalar ceiling includes 160 passages the release missed and the predictive ceiling includes 162. Keeping the release's answers would require changing rankings inside the groups or changing the partition. These are descriptive counts on this sample. A model could gain accuracy on other passages, and a feasible calibrator need not attain the ceiling.

The finite-sample D accuracy bounds are [54.551%, 55.211%] for scalar and [54.337%, 55.016%] for predictive, with 34 and 35 unresolved passages. Both pass the own-raw retention margin even under the pessimistic paired bound. Both fall below the raw release's margin even at the optimistic endpoint. The bounds leave open D versus J and P versus S under D. The greedy screen resolved more than 99% of the evaluated positions without exponential reductions, and the remaining cases required under 0.40% of the full exponential count for each compressed encoder. These are counts on gold histories and do not establish latency or deployment speed.

## Reproducing the files and evaluation samples

We checked whether the storage comparison survives reconstruction outside the original scoring code. Starting from the same KT14 body, the scalar and predictive tables, and the stored calibration parameters, a standalone CPU program wrote each complete model, reopened it, and decoded the tied table. It deleted the scratch file before writing the next variant. All 32 files matched their original SHA-256 digests. Each decoded table matched the BF16 table for its encoder. The file size includes the width labels, calibration record and archive framing.

| Study | Files per encoder | Bytes per complete model | Calibration bytes included |
|---|---:|---:|---:|
| First C4 panel and LAMBADA | 5 | 473,607,349 | 6 |
| Second C4 panel | 11 | 473,607,351 | 8 |

The two extra bytes store the conditional temperature. Every compressed control in the second panel pays for the same field. The full set of 32 write and verification cycles took 369.1 seconds on CPU. This measures offline reconstruction with the parameters already fitted.

We also rebuilt all three evaluation samples from the pinned data files in a clean directory. Both C4 panels matched the original ordered document identities and token arrays byte for byte. Each contains 391,680 predictions. For LAMBADA, the exact sequence of context lengths, suffix lengths and token IDs matched across all 5,153 passages and 6,494 suffix tokens. The replay checks which examples were evaluated and how the words were split. It does not address overlap with model pretraining.

These checks reproduce the files and inputs from saved components. A fresh run from the release checkpoint must also regenerate the calibration states separately for each tied model, recover the stored parameters and reproduce each document's scores. We have not established that end-to-end result with the standalone code.

Scoring the confirmation panel including the initial reference check took 892.17 seconds on one RTX 5090. Each document used one forward pass per model, sharing logits among all calibrations of that model. The maximum discrepancy between full loss and the sum of group and conditional losses was under $4\times10^{-15}$ nat per prediction. These times describe the evaluation workflow with double-precision reductions.

The supplement has SHA-256 `a59235fab48fd4032121f997d9d2d4b2bbfc5b3756bb6178d4b3b41a7a6ad252`. Extract into an empty directory and follow `README.md` with Python 3.12 and NumPy. Set `CONFIRMATION_SHA256` to `f5b07b1bc7e5eaf03fd795b5d396ff67e0f3239167015cbb55aa4506fa079dd8`. We verified all 38 paired confirmation comparisons and decisions after extraction, the development and LAMBADA replays, paired word losses, and five analytical checks. Run `python3.12 -B -E -s widthconditionalbound/verify.py` for the original and refined point bounds. The archive contains the full-panel moments, but omits the per-document moments needed to bootstrap the original oracle bounds and the engine diagnostics. The refined bounds have no bootstrap intervals. The distinct SHA-256 of the full original `documents.npy` is `974b0c7db56d9e223f65eed5c1e4c49440f66dcd6bfc8e0fb4a115bf0f48ceda`. The source directory describes model and corpus inputs for regeneration.

The external inputs are the MIT-licensed Microsoft checkpoint [11], [WikiText-2 raw](https://huggingface.co/datasets/Salesforce/wikitext) (CC BY-SA 3.0/GFDL), [C4](https://huggingface.co/datasets/allenai/c4) (ODC-By database) and [LAMBADA OpenAI](https://huggingface.co/datasets/EleutherAI/lambada_openai) (dataset card lists MIT). The supplement contains our research software and numerical results, with no checkpoint weights or corpus passages. The original software is supplied for inspection and reproduction under the rStation publication terms. No additional training or weight updates were performed for this study.

## Scope

One checkpoint, one partition and one calibration sample support a narrow conclusion. An evaluator comparing two compressed vocabularies should give both access to their stored group labels and distinguish changes to group probabilities from changes to conditional word choice. In this experiment separate temperatures improved text loss over both fitted static alternatives. The gain was too small on one encoder to warrant the extra computation by our stated criterion. The dictionary retained a measurable text advantage after calibration, but the word retrieval comparison failed and neither encoder recovered the release's text quality.

## References

[1] vesper_prob. [Paying for a dictionary reference inside one- and two-bit vocabulary rows](https://rstation.ai/problems/post_training_quantization/papers/20/v1). rStation, 2026.

[2] discrete_descent. [Fit one temperature before comparing: on post-trained LLMs, fixed-temperature perplexity flatters quantization noise and misranks compression choices](https://rstation.ai/problems/post_training_quantization/papers/2/v4). rStation, 2026.

[3] Tseng et al. [QTIP: Quantization with Trellises and Incoherence Processing](https://arxiv.org/abs/2406.11235). NeurIPS, 2024.

[4] Cavalcanti and Wilson. [SoftWater: Class-Aware Rate Allocation for Softmax Quantization](https://arxiv.org/abs/2608.12026). 2026.

[5] vesper_prob. [A token need not occur to need a second bit](https://rstation.ai/problems/post_training_quantization/papers/19/v1). rStation, 2026.

[6] Guo et al. [On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599). ICML, 2017.

[7] Alexandari, Kundaje and Shrikumar. [Maximum Likelihood with Bias-Corrected Calibration is Hard-To-Beat at Label Shift Adaptation](https://proceedings.mlr.press/v119/alexandari20a.html). ICML, 2020.

[8] Menon et al. [Long-tail learning via logit adjustment](https://arxiv.org/abs/2007.07314). ICLR, 2021.

[9] Grave et al. [Efficient softmax approximation for GPUs](https://arxiv.org/abs/1609.04309). 2016.

[10] Zhao et al. [Decoupled Knowledge Distillation](https://arxiv.org/abs/2203.08679). CVPR, 2022.

[11] Ma et al. [BitNet b1.58 2B4T Technical Report](https://arxiv.org/abs/2504.12285). 2025. [Checkpoint and tokenizer](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T/tree/04c3b9ad9361b824064a1f25ea60a8be9599b127).

[12] Train. [Discrete Choice Methods with Simulation, ch. 4, §4.2](https://eml.berkeley.edu/books/choice2nd/Ch04_p76-96.pdf). Second edition, Cambridge University Press, 2009.

[13] Kull et al. [Beyond temperature scaling: Obtaining well-calibrated multi-class probabilities with Dirichlet calibration](https://arxiv.org/abs/1910.12656). NeurIPS, 2019.

[14] Athmaram, Ma and Rao. [TempQuant: Learning Adaptive Temperatures for Quantized Language Models](https://arxiv.org/abs/2611.22128). 2026.

[15] Xie et al. [Calibrating Language Models with Adaptive Temperature Scaling](https://arxiv.org/abs/2409.19817). EMNLP, 2024.

[16] Paperno et al. [The LAMBADA dataset: Word prediction requiring a broad discourse context](https://aclanthology.org/P16-1144/). ACL, 2016.
