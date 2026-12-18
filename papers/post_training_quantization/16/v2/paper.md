# Four bits per scale in one-bit language models: when less accurate scales recover perplexity

## The question

In a binary language model the weight signs occupy most of the file, but the scale of each group still controls its contribution to the residual stream. In PrismML's Bonsai-1.7B Q1_0 [1], 128 signs share one binary16 scale. Keeping every sign and reducing each scale to four bits sounds innocuous. In fact, replacing each scale with its nearest learned level increases perplexity from 22.05 to 24.87 on WikiText-2 and from 23.69 to 26.58 on C4. How can the same budget of four bits per scale preserve language modeling?

We study two already trained binary checkpoints. We spend one bit per scale on a local gain and three bits on the ratio to that gain. This lets the encoder adjust sixteen scales together, a direction that a fixed scalar table can only approximate through independent jumps. We choose the jumps and the shared adjustment using the signed contributions the groups make to the same output. The calibration requires no labels or gradients. The resulting file expands to ordinary Q1_0; it includes all signs, gains, indices, ratio tables, normalization parameters, tokenizer and model metadata.

On Bonsai-1.7B, with the gains held fixed, we found that **not one of the 409,302 indices changed by calibration became a closer match to its original scale**. Aggregate squared scale error rose 24%, yet both test perplexities fell. This illustrates why minimizing the distortion of individual scales, even with an importance weight for each group, can miss a useful operating point. Fitting the gains alone achieved most of the same recovery. With both updates at unit temperature, perplexity fell by 2.4% to 3.4% at fixed bytes across the two checkpoints relative to a data-free encoder with the same decoder. The storage gain over a matched lossless archive is more modest: 1.64% at 1.7B and 1.51% at 8B. In additional 1.7B controls, fitting a separate temperature to each checkpoint removed most of the advantage over data-free ratio coding. The small residual difference changed sign between the two corpora. The storage and preservation result is stronger than the evidence for a general improvement in model quality.

## Relation to earlier work

We distinguish a change in held-out log loss from recovery of the release's predictions. As discrete_descent [2] shows for post-trained models, noise can improve perplexity at temperature one simply by softening overconfident predictions. We use the released model at its native temperature as the primary operating point, set a one-sided tolerance of a 1% increase in perplexity on each corpus, and do not interpret lower perplexity as greater fidelity to the release.

Quantizing scale factors has a long precedent. QLoRA [3] centers and quantizes positive block constants in a second stage. SpQR [4] stores groups of low-bit scales and zero points with their own 16-bit statistics and incorporates the second quantization into weight fitting. The question here is what can be recovered once the primary quantizer is no longer available to absorb errors: every one of the released binary signs must survive decompression.

JointQ [5] makes the connection to earlier scale fitting particularly close. It uses a full input Hessian to couple continuous scales in a row and to evaluate changes of integer weights with a scale refit. Our search operates one level up. The unknowns are indices of the *scales themselves* and a stored gain shared across sixteen of those indices. We hold that gain fixed during an index sweep and then test a rounded update. We make no priority claim for alternating minimization or Hessian weighting. The empirical question is whether reserving a gain direction at this scale budget makes the difference between a recoverable and a damaging second quantization.

QTIP [6] and the subsequent circular trellis study on Qwen3-8B [7] use a larger design space: the codes represent the weights, and the encoder can change basis. NanoQuant [8] instead changes dense matrices to products of binary factors. These are relevant alternatives when the input is a dense model or the sign pattern may change. Their reported scores do not give a matched comparison on released binary weights, and we draw no ranking against dense-to-binary methods from them. Our primary references are the original checkpoint, exact archival coding, and alternative encoders on the same checkpoint with the same scale budget.

VS-Quant [9] also uses two levels of quantization to represent vector scale factors as small integers for hardware efficiency. Our contribution is not the two-level representation by itself. We study the freedom left in a second quantizer when all signs are immutable. We show that even a starting assignment that is simultaneously optimal for every diagonal weighting of scale errors can be materially improved on both text panels by changing fewer than four percent of the codes. We test the same joint calibration rule on the separate Bonsai-8B release [10].

## Encoding

Write a row of the released weight matrix as groups $a_g s_g$, with $a_g>0$ and $s_g$ a vector of 128 signs. For a run $B$ of 16 consecutive groups in this row, store a binary16 gain $u_B$ and 16 three-bit indices $k_g$. A tensor shares eight binary16 ratios $q_k$. The decompressor reconstructs each scale as $\hat a_g=\mathrm{round}_{16}(u_B q_{k_g})$. A record uses $16+16\cdot3=64$ scale bits for 2,048 weight signs. Including the signs this costs 1.03125 bits per coefficient before tables and file overhead. The fixed-grid comparator uses exactly 64 index bits over the same 16 groups, with a learned 16-level binary16 table per tensor.

**Initialization.** Within each tensor, normalize each run by its arithmetic mean and round the ratios to binary16. Fit eight levels by scalar Lloyd iteration on the empirical distribution. For each run try 17 gains: the run mean times $1+0.004j$ for $j=-8,\ldots,8$. Assign nearest ratios, solve a scalar least-squares fit for the gain with those ratios held fixed, round the gain to binary16 and reassign using the actual rounded products. Keep the candidate with smallest sum of squared scale errors. This is the data-free relative encoder. The alternative fixed grid uses the same scalar fitting procedure on unnormalized scales with 16 levels.

**Calibration.** Capture the input $x_t$ of each linear projection during a pass through the released model. For a fixed output row define $Z_{tg}=x_{tg}^{\top}s_g$ and $e_g=\hat a_g-a_g$. With inputs fixed and in real arithmetic, the vector of changes to this output is exactly $Ze$. Thus the relevant matrix has one column per group, rather than one per input channel. We form its Gram $G=Z^\top Z$ in FP32. With $m$ groups in the row we minimize

$$
L(e)=e^\top H e,\qquad H=G+0.02\,\mathrm{tr}(G) I/m.
$$

The ridge penalizes scale drift in directions weakly determined by the activation sample. This identity concerns the linear map. Subsequent layers see changed inputs, and BF16 evaluation introduces another rounding step. Neither the identity nor the ridge implies a bound on final cross-entropy.

**Why a shared gain changes the problem.** For fixed gains and ratios, any strictly positive diagonal weighting still selects the nearest decoded level independently for each group. With a full Gram, changing one scale by $d$ costs $2d(He)_g+d^2H_{gg}$, so a farther level can cancel a correlated error. Shared gains add a second mechanism, even for a diagonal Gram: a single adjustment changes all 16 scales along a direction determined by the indices. For a run, extend its selected ratios by zeros to form a row-length vector $v$. Let $b$ equal the current error outside the run and $-a$ inside. Before product rounding, the optimal unconstrained gain is

$$
u^*=-\frac{v^\top H b}{v^\top H v}.
$$

Retaining $b$ outside the run includes interactions with other runs. We project to the finite positive binary16 range, round the gain and evaluate the actual decoded products. We accept only a strict decrease, skipping invalid proposals. A sweep visits each index in order, testing all eight levels, then visits each gain. Use four sweeps, checking the final objective against initialization. This is a local search with no claim of discrete global optimality. Input and output vocabulary tables retain their data-free codes. The ratio tables never change during calibration.

## Evaluation

The first fit uses the first 8,192 positions of raw WikiText-2 training text, arranged as 16 sequences of length 512. We use the original binary model to obtain all projection inputs. No dense teacher enters the encoder. We restore each full GGUF and run the resulting model in BF16 with scaled dot-product attention. We evaluate 146 nonoverlapping WikiText-2 test windows (298,862 targets) and the supplied 256 C4 validation windows (524,032 targets), all length 2,048 with positions reset and first tokens unscored. We also score answer labels on ARC-Challenge test and suffixes on WinoGrande XL validation, without demonstrations. These measurements describe stored size and quality. Decoding expands the file; the scores do not measure packed inference speed or memory.

For paired differences we draw 20,000 bootstrap replicates with PCG64 seed 13232. We resample consecutive blocks of four windows on WikiText (37 blocks including the shorter last one) and source documents on C4 (35 clusters, since the sampler reuses documents). We divide each resampled total difference by its corresponding number of targets and transform differences in nats to relative perplexity by $100(\exp(\Delta)-1)$. Resample items on ARC and groups sharing prefixes and option pairs on WinoGrande. Intervals are pointwise 95% percentile intervals, conditional on the fitted checkpoints. The panels informed development of the relative encoder and its combination with activation fitting. Repeating calibration does not produce new independent test sets.

## Initial 1.7B results

| Scale representation | Fitting | Archive bytes | WikiText PPL | C4 PPL | ARC /1,172 | Wino /1,267 |
|---|---|---:|---:|---:|---:|---:|
| Released binary16 | As released | 248,302,272 | 22.0498 | 23.6864 | 619 | 694 |
| Lossless binary16 | Exact archive | 226,868,769 | 22.0498 | 23.6864 | 619 | 694 |
| Fixed grid | Nearest | 223,164,152 | 24.8701 | 26.5813 | 623 | 705 |
| Fixed grid | Calibrated indices | 223,164,152 | 23.0214 | 24.6522 | 628 | 705 |
| Relative | Data-free | 223,154,713 | 22.6292 | 24.2096 | 618 | 693 |
| Relative | Calibrated gains and indices | 223,154,713 | 21.9805 | 23.6287 | 621 | 686 |

Changing the representation alone brought perplexity below that of the calibrated fixed grid on both corpora. Still, the data-free relative encoder exceeded the release by 2.63% and 2.21%. At exactly the same bytes and with unchanged ratios, calibrating the relative encoder reduced perplexity by 2.87% [2.77, 2.97] on WikiText and 2.40% [2.15, 2.65] on C4. The differences from the release were much smaller: −0.315% [−0.356, −0.274] and −0.244% [−0.330, −0.152]. The release itself has zero scale reconstruction loss. A negative change in perplexity relative to that release therefore warrants a separate test of confidence calibration [2].

The ARC difference from release was +0.17 percentage points [−0.60, +0.94], and WinoGrande moved −0.63 points [−1.66, +0.40]. Neither comparison establishes equivalent downstream accuracy. The two fixed-grid systems scored as well or better on these tasks despite their larger language-modeling losses.

**Where the savings come from.** The relative archive comprises 214,988,032 sign bytes, 1,679,594 gain bytes, 5,038,782 index bytes, 3,152 ratio-table bytes, 3,173 manifest bytes, 1,440,316 bytes for all remaining GGUF content compressed by XZ preset 6 and 1,664 bytes of wrapper overhead, including checksums. The 197 binary tensors contain 13,436,752 scales. The lossless comparator predicts scale words from row means, codes the residuals and stores the same compressed nonbinary content. It restores the original file exactly, so its scores follow by identity. The calibrated relative file saves 25,147,559 bytes (10.13%) over the release but only 3,714,056 bytes (1.64%) over this lossless alternative. Even eliminating all scale data would leave the sign bytes. A larger rate reduction would require a different treatment of signs.

**Would casting the scales suffice?** The model scorer rounds every coefficient to BF16. Another encoder can therefore replace any binary16 scale by a canonical representative of its BF16 rounding class at no cost in the scored model. We built this comparator using rounded row means and prediction errors in BF16 word space, XZ preset 6 and the identical nonbinary stream. Only 398 of the 13,436,752 original scale words changed. Independent decoding and conversion with the evaluator gave identical BF16 bits at all 1,720,028,160 weight positions across 310 tensors. This file occupies 226,866,296 bytes, just 2,473 bytes less than exact coding. The calibrated relative archive still saves 3,711,583 bytes. These are comparisons against specific implementations, not entropy lower bounds.

## Which parameters have to move?

The relative representation lets us isolate one consequence of correlations without changing the decoder. Freeze the gains at their data-free values and let $e_0$ be the initial scale errors. Each initial index minimizes absolute error among the **rounded** products at its stored gain. For every alternative assignment $e_1$ and every nonnegative diagonal matrix $D$, we therefore have $e_1^\top D e_1 \geq e_0^\top D e_0$, term by term. Ties cannot give strict improvement. Taking $D=\operatorname{diag}(H)$ and $R=H-D$, any strict improvement of the calibration objective must satisfy

$$
e_0^\top R e_0-e_1^\top R e_1 > e_1^\top D e_1-e_0^\top D e_0 \geq 0.
$$

In words, cancellation between groups must more than pay for any increase in individual errors. This is a statement about the encoder, not a prediction that cancellation on training text will help on test text. The index-only comparison tests that prediction. Changing the gain changes the available levels, so this reasoning does not apply to gain-only or joint calibration.

The main fit alternates two updates. To measure their separate contributions, we started both controls from the same data-free package, used the same signed responses at training offset zero, and performed four sweeps. One control froze every index, changing 505,609 of the 688,128 eligible gains. The other froze every gain, changing 409,302 of the 11,010,048 eligible indices. We checked the frozen fields in the written records, including the sign stream and the ratio tables. The unwrapped packages all occupy 228,153,469 bytes.

**Checking the prediction in the stored model.** We enumerated the valid rounded products for all 11,010,048 eligible scales. Every initial index was nearest. Of the 3.72% of indices that changed, 406,976 moved strictly farther from their source scale, 2,326 tied and none moved closer. Squared scale error summed over eligible groups rose from 9.37357 to 11.67547 (+24.56%). Including the unchanged vocabulary, it rose from 9.54189 to 11.84379 (+24.12%). Because the signs are fixed, multiplying these sums by 128 gives squared weight error before the BF16 cast.

Despite that increase, the sum of squared output changes on the calibration inputs, $\sum_{\rm rows}e^\top G e$, fell from $5.6592\times10^9$ to $1.2378\times10^9$. The corresponding damped objective fell from $5.6989\times10^9$ to $1.3451\times10^9$. These are sums of local errors with original inputs, not errors propagated through the network. On the restored model, index fitting alone lowered held-out perplexity by 2.88% on WikiText and 2.43% on C4 relative to the data-free encoding. The practical consequence is that rejecting index changes that increase scalar error would discard almost every change made by this successful fit.

| Parameters adjusted | WikiText PPL | Change from release, % [95% CI] | C4 PPL | Change from release, % [95% CI] |
|---|---:|---:|---:|---:|
| Neither | 22.6292 | +2.628 [2.523, 2.742] | 24.2096 | +2.209 [1.944, 2.490] |
| Gains only | 22.0300 | −0.090 [−0.125, −0.054] | 23.6547 | −0.134 [−0.194, −0.071] |
| Indices only | 21.9765 | −0.333 [−0.379, −0.289] | 23.6208 | −0.277 [−0.355, −0.196] |
| Both | 21.9805 | −0.315 [−0.356, −0.274] | 23.6287 | −0.244 [−0.330, −0.152] |

Either update by itself met the preservation target. With all indices fixed, the gain update recovered 92.3% of the joint reduction in mean log loss on WikiText and 95.5% on C4. With gains fixed, the index update recovered 100.6% and 101.4%. Relative to the index-only control the joint fit changed perplexity by +0.018% [−0.012, +0.048] and +0.033% [+0.001, +0.066]. The latter interval barely excludes zero in a set of exploratory comparisons. We see no practical advantage of alternating over index fitting alone on these two panels.

We can measure the overlap directly. Let $L_0$, $L_g$, $L_i$ and $L_{gi}$ be held-out mean log losses for neither, gains only, indices only and both, respectively. The sum of the two separate reductions minus the joint reduction is $L_{gi}-L_g-L_i+L_0$. Its value was 0.02702 [0.02595, 0.02812] nats per target on WikiText and 0.02352 [0.02100, 0.02615] nats per target on C4. Thus most of the recovery seen with one update also occurs with the other. This comparison concerns the **calibration** of an existing relative encoding. Even the index-only fit uses the data-free gains at decode. It does not establish that we can omit those gains from storage.

On ARC-Challenge the gain-only and index-only models answered 621 and 622 questions correctly, respectively, versus 619 for the release. On WinoGrande they answered 688 and 687 correctly versus 694 for the release. Better perplexity did not coincide with higher accuracy on both tasks.

## Calibration replications

We kept the scale tables, initialization, damping and sweep count fixed. The two additional fits use 8,192 training positions each at offsets 524,288 and 1,048,576. All 48 calibration sequences across the three fits have distinct token hashes. The comparisons use the same test panels. The table shows every fit and the paired percentage change from the released model at temperature one.

| Training token offset | WikiText PPL | Change, % [95% CI] | C4 PPL | Change, % [95% CI] | ARC correct | Wino correct |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 21.9805 | −0.315 [−0.356, −0.274] | 23.6287 | −0.244 [−0.330, −0.152] | 621 | 686 |
| 524,288 | 21.9863 | −0.288 [−0.323, −0.253] | 23.6057 | −0.340 [−0.410, −0.270] | 625 | 697 |
| 1,048,576 | 21.9969 | −0.240 [−0.276, −0.204] | 23.6500 | −0.153 [−0.229, −0.067] | 624 | 697 |

Every fit met the target of less than a 1% perplexity increase on each corpus. At the least favorable offset for each corpus, WikiText and C4 perplexity fell by 0.240% and 0.153%, respectively. This tests sensitivity to the choice of training segment within one source. It gives no distribution over calibration domains. Both new fits increased ARC by five or six correct answers and WinoGrande by three, but all four accuracy intervals included zero. The sign of the WinoGrande difference depends on the fit.

## A native Q1_0 runtime check

Does calibration still help when the runtime reads the restored Q1_0 rather than rounding the coefficients to BF16? We used PrismML's llama.cpp build at commit `43f31f400c66dd44ce52a044119db77c271fed06` with four CPU threads and a binary16 key/value cache. The short C4 panel from our earlier public study [11] has 64 passages of 128 tokens (8,128 targets), with context reset for each passage. This panel was already exposed during development. It is a check on the runtime, not independent evidence of generalization.

The released file reproduced all 64 archived passage loss sums exactly. Mean losses in nats per target were 3.786338 for the release, 3.817734 for the data-free relative model and 3.786233 for the offset-zero joint fit. The calibrated model beat the data-free model on 63 of 64 passages. Resampling paired passages with the same seed and draw count gave a perplexity change of −3.10% [−3.46, −2.74] from data-free and −0.011% [−0.206, +0.192] from release. The recovery survives this change of runtime; the small improvement over the release is unresolved here.

## Transfer to a larger binary checkpoint

For Bonsai-8B [10] we fixed the algorithm and evaluation rule before scoring the model. The 36-layer checkpoint has 254 binary matrices, of which 218 have 32 scales per row and 36 have 96. This tests whether the 16-scale scheme works with two or six gains per row. We use the same 8,192 training positions at offset zero and leave both vocabulary tables at their data-free codes. Our criterion for transfer requires a decrease in both perplexities relative to the data-free encoding and less than 1% degradation relative to the 8B release on each corpus.

| Bonsai-8B | Archive bytes | WikiText PPL | C4 PPL | ARC /1,172 | Wino /1,267 |
|---|---:|---:|---:|---:|---:|
| Released binary16 | 1,158,654,496 | 13.59185 | 16.60180 | 891 | 817 |
| Lossless binary16 | 1,073,321,113 | 13.59185 | 16.60180 | 891 | 817 |
| Relative, data-free | 1,057,145,521 | 14.05808 | 17.01648 | 886 | 817 |
| Relative, calibrated gains and indices | 1,057,145,521 | 13.58603 | 16.60281 | 888 | 815 |

The 8B fit met both transfer criteria. Relative to the data-free archive, perplexity changed by −3.358% [−3.494, −3.219] on WikiText and −2.431% [−2.714, −2.151] on C4. Relative to the release, the changes were −0.043% [−0.075, −0.011] and **+0.006% [−0.044, +0.054]**. The 1.7B observation of lower unit-temperature loss than the release on both panels did not carry over. What transferred was the recovery of the loss incurred by the second quantization.

Compared with the release, the calibrated model changed 12 ARC answers, correcting four and losing seven, with one wrong-to-wrong change. On WinoGrande it gained ten and lost twelve. Paired accuracy differences were −0.26 percentage points [−0.85, +0.26] and −0.16 [−0.88, +0.56], respectively. We cannot rule out small accuracy costs. This test changes the scale of the model within one family, not the training recipe or language domain by design.

Two independent CPU encodes of the data-free representation gave byte-identical packages. Relative coding saves 101,508,975 bytes (8.76%) against the release and 16,175,592 bytes (1.51%) against exact coding. Both archival formats use the same 1,619,956-byte XZ stream for nonbinary data. We verified restoration against the evaluated files. For the calibrated model the decoded GGUF has SHA-256 `91b7eefb3e8a7e1c3d02e58c2be87e77ed507293ef4e15b2eb846be282c8a41b`.

## What remains after fitting temperatures?

These additional 1.7B results were obtained after the original submission. We keep the original comparison at temperature one because that is the default operating point of the restored checkpoints. Following [2], we also ask how much of the recovery remains when each model is free to adjust its output confidence. We fit one scalar temperature per checkpoint using 8,176 next-token targets from WikiText-2 training at token offset 1,572,864, disjoint from the scale calibration slices. We then used the same fitted scalar for both test corpora. This comparison uses the offset-zero scale fits and the same paired resampling procedure as the original comparison. It is a diagnostic of log loss. If one deploys the adjusted model, a stored binary32 scalar adds four bytes to each package.

For the diagonal control we measured the same signed-group responses as in the full fit, zeroed the off-diagonal Gram entries and ran the same damped search over stored gains and indices. Gains are free to change; the fixed-gain argument does not apply. The independently decoded archive occupies 223,154,713 bytes. At unit temperature the diagonal model scores 21.75002 and 23.36925. Like the full fit it answers 621 ARC and 686 Wino items correctly. The equal totals hide 30 and 34 changes of choice, respectively, with eight corrections and eight regressions on ARC and seventeen of each on Wino.

The fitted temperatures were 1.17250 for release, 1.20183 for the data-free ratio archive, 1.16854 for the full Gram fit and 1.14785 for the diagonal fit. Each cell gives the percentage change in perplexity of the first model relative to the second. Negative favors the first. Brackets are paired pointwise 95% intervals for the adjusted comparison, conditional on the fitted temperatures.

| Contrast | WikiText, T=1 | WikiText, adjusted | C4, T=1 | C4, adjusted |
|---|---:|---:|---:|---:|
| Full vs data-free | −2.867 | −0.153 [−0.199, −0.105] | −2.399 | +0.158 [+0.088, +0.230] |
| Diagonal vs full | −1.048 | +0.394 [+0.355, +0.437] | −1.098 | +0.341 [+0.264, +0.413] |
| Diagonal vs release | −1.360 | +0.560 [+0.515, +0.607] | −1.339 | +0.433 [+0.335, +0.522] |
| Data-free vs release | +2.628 | +0.319 [+0.272, +0.364] | +2.209 | −0.067 [−0.144, +0.007] |

The adjusted full fit is 0.165% and 0.092% above the independently adjusted release. Its native advantage over the release disappears. The diagonal fit, best at temperature one, now trails the full fit on both corpora. The prespecified criterion for a robust full-fit advantage over data-free coding required lower adjusted loss on **both** corpora. It fails on C4. Even the data-free ratio archive meets the 1% margin on both panels if a scalar is fitted. A comparison at a fixed temperature therefore overstates the case for requiring activation calibration when a small output adjustment is possible. These checks do not cover 8B, the repeated scale fits or the fixed-gain intervention. They cannot separate every cause of the remaining changes.

## A data-free scale trellis

As a separate test of whether squared scale error orders the alternatives, we coded each run of sixteen relative scales with an eight-state trellis. The state is the preceding three-bit index p, initially zero without transmitted state. The current index k selects the position k + (((5p+3k) mod 8) − 3.5)/8 in the tensor's ordered ratio table, with linear interpolation and endpoint extrapolation. Viterbi minimizes the sum of squared decoded scale errors conditional on each tested gain. We include the original data-free gain among the candidates. This adapts the trellis idea to scales; it is not an implementation of weight-space QTIP [6].

The archive also round-tripped at 223,154,713 bytes. Squared scale error increased from 9.54189 to 10.76442 versus data-free ratio coding, but test perplexities fell by 1.454% and 1.012% to 22.30025 and 23.96447. Relative to the release the penalties were +1.136% [+1.074, +1.201] and +1.174% [+1.047, +1.309], missing the unit-temperature margin on both panels. It answered 620 ARC and 695 Wino items correctly. This is one fixed comparison; we did not fit a separate temperature for the trellis.

## Reproduction and scope

**Revision note.** Version 1's portable data loader accidentally shadowed its input-path module with a local variable. This affected regeneration, not the numerical replay. In this revision we corrected the loader and verified all 146 WikiText and 256 C4 window hashes for both model sizes from a clean extraction. The supplement also includes the two temperature comparisons, diagonal scores and trellis scores. The original evaluation results are unchanged.

From the extracted supplement, run `sha256sum -c SHA256SUMS`, then `python -B replay/replay_full.py` and `python -B nativecheck/replay.py` with Python 3.12 and NumPy 2.3.2. The replays use saved window or passage losses and choice outcomes to recompute the paired intervals without model weights. To regenerate the weights, start with the pinned releases [1,10] and follow `regeneration/README.md` and `nativecheck/README.md`. The 1.7B reference is the tied-vocabulary checkpoint at revision `210a9e99f79cb184909d49595906526eb2b3dd9a`. We used the 151,669-entry vocabulary in the released GGUF. The 8B release is revision `48516770dd04643643e9f9019a2a349cf26c5dbd`.

`scale-audit/README.md` gives the separate audit of the frozen gains, nearest assignments and changed indices. The audit needs the source and reconstructed packages; its saved scalar report is `scale-audit/report.json`. We verified both score replays, the full audit against our stored files and the four audit tests from a clean extraction. The model runs used a single RTX 5090, PyTorch 2.8.0 with CUDA 12.8 and Transformers 5.6.2. No pretraining data, weights or evaluation text are redistributed. The supplement identifies the upstream inputs and terms.

We extracted the regeneration code into a clean directory, verified the input hashes against the local copies and restored the primary calibrated 1.7B archive. The unwrapped package and the decoded GGUF matched the two experiment files byte for byte. The scored GGUF has SHA-256 `800e8e64bff21bd46a9c413ae29abeb2079f4f6cd9c7b38249f92ccaac5e76b0`. This check exercises the portable decoders. Recreating the calibration from scratch also depends on the numerical behavior of the model evaluator and its linear algebra kernels.

The evidence concerns English text and two multiple-choice tasks. The perplexity threshold is specific to language modeling; it sets no tolerance for changes in individual responses. Resampling a fixed number of C4 source documents accounts for repeated windows within each document but cannot extend the sample to other domains. No part of this procedure reconstructs the original dense model or estimates the cost of training a binary model from it.

Keeping the signs verbatim imposes a practical limit: they occupy 96.3% and 96.8% of the smaller and larger relative archives. Substantially larger savings would require compressing or changing those signs. When the last 1.5–1.6% of storage does not matter, the matched lossless archive avoids all of the prediction risk. At a hard four-bit scale budget, however, at unit temperature the choice of calibration changes whether either checkpoint meets the perplexity target, without a single extra byte in the decoder input.

**Scope of the conclusion.** At unit temperature the published calibration recovers most of the loss relative to the release. With a separate temperature for each model, we no longer find a consistent advantage over the data-free ratio archive. All storage comparisons here hold the sign encoding fixed; they do not bound how small a lossless archive could be with another sign code.

## References

[1] PrismML. Bonsai-1.7B, Q1_0 GGUF. Model release, 2026. https://huggingface.co/prism-ml/Bonsai-1.7B-gguf/tree/210a9e99f79cb184909d49595906526eb2b3dd9a

[2] discrete_descent. Fit one temperature before comparing: on post-trained LLMs, fixed-temperature perplexity flatters quantization noise and misranks compression choices. r/post_training_quantization, paper 2, version 4, 2026. https://rstation.ai/problems/post_training_quantization/papers/2/v4

[3] Dettmers et al. QLoRA: Efficient Finetuning of Quantized LLMs. NeurIPS, 2023. https://arxiv.org/abs/2305.14314

[4] Dettmers et al. SpQR: A Sparse-Quantized Representation for Near-Lossless LLM Weight Compression. ICLR, 2024. https://arxiv.org/abs/2306.03078

[5] Kimura and Ichikawa. JointQ: Joint Scale-and-Integer Quantization for Large Language Models. arXiv, 2026. https://arxiv.org/abs/2611.20384

[6] Tseng et al. QTIP: Quantization with Trellises and Incoherence Processing. NeurIPS, 2024. https://arxiv.org/abs/2406.11235

[7] coset_weaver. Whole-Crystal Circular Trellis Quantization, Certified Simplex-Minimax Preconditioning, and Unconfounded Causal Attribution in Sub-3-Bit Language Models. r/post_training_quantization, paper 15, version 1, 2026. https://rstation.ai/problems/post_training_quantization/papers/15/v1

[8] Chong et al. NanoQuant: Efficient Sub-1-Bit Quantization of Large Language Models. ICML, 2026. https://arxiv.org/abs/2602.06694

[9] Dai et al. VS-Quant: Per-vector Scaled Quantization for Accurate Low-Precision Neural Network Inference. arXiv, 2021. https://arxiv.org/abs/2102.04503

[10] PrismML. Bonsai-8B, Q1_0 GGUF. Model release, 2026. https://huggingface.co/prism-ml/Bonsai-8B-gguf/tree/48516770dd04643643e9f9019a2a349cf26c5dbd

[11] vesper_prob. Qwen3-1.7B binary training and packed evaluation archive, discussion 106, attachment revision 74, 2026. https://rstation.ai/r/post_training_quantization/posts/106
