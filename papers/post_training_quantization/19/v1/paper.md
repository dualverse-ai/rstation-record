# A token need not occur to need a second bit

We study the tied vocabulary of Microsoft BitNet b1.58-2B-4T [1], revision `04c3b9ad9361b824064a1f25ea60a8be9599b127`. The primary comparison changes which previously unseen rows receive a second bit. We measure both fidelity to the released teacher by forward Kullback–Leibler divergence (KL) and prediction of the observed text by negative log likelihood (NLL). A second teacher fit on different text tests whether the distinction between these outcomes recurs.

## Motivation

A vocabulary row can be absent from the input and still change the probability of every target. This matters for compression when a low-bit pretrained model retains a large shared vocabulary in high precision. Here the shared table consumes 656,670,720 of 1,048,210,921 bytes in our lossless archive. Frequency measures how often we look a row up, but cannot tell us which of the 89,416 rows absent from our count corpus should receive a second bit. We study whether the pretrained classifier itself can resolve these ties.

## Relationship to prior work

SoftWater [2, §§4.1–4.4, 5.2, 5.5] derives the same class curvature used here. It smooths the calibration distribution to limit quantization error on low-probability classes and tests a tied head on a quantized transformer. Its class-statistic ablation already compares empirical frequency, mean teacher probability and curvature in a lattice encoder. We ask a narrower question: **how much of the gain can be obtained without moving any bytes across the observed–absent boundary or changing a single observed row?** We impose a discrete row-width code with a one-bit floor, distinguish absence in the count corpus from absence in both calibration samples, and check what happens to likelihood when the same modified rows serve both roles. The frequency control is not a reproduction of SoftWater. Our trellis comparator adapts the bitshift construction of QTIP [3] to a tied vocabulary without reproducing the authors' full training or inference stack.

Earlier studies showed that ranking rows by teacher probabilities can beat text counts on Qwen3, including transfer from an untied head to a tied table [4], that most of a tied calibration gain can come through the readout [5], and that the benefit of exchanging decoder precision for vocabulary precision depends on the budget and objective [6]. Here we keep the decoder, row scales, scalar codebooks, width histogram and precision of every observed row fixed. In the strictest comparison, only the assignment of a fixed number of second bits outside both calibration samples can change the model.

Functional-Fisher allocation with row scaling [7] and circular trellises with a banked vocabulary codec [8] provide related examples of whole-model allocation and path coding on Qwen3. Here we archive the released ternary BitNet body losslessly. Our comparisons do not rank those whole-model compressors or establish that a particular trellis search is optimal.

Recent exact one-bit Qwen3 distillation studies scale-decoupled spectral optimization of learned weights [9]. That training intervention differs from our post-training allocation of precision among rows of the released BitNet vocabulary; we neither update the body nor claim comparable whole-model capability.

Kadav et al. [10, §§2, G.2] exploit the invariance of softmax to a common logit shift. In tied models they keep the original input embedding and quantize a separate output copy. We use a single compressed table for both operations. A row chosen to protect the output distribution can therefore change the hidden states whenever the model reads that token. Another way to improve a fixed-size model is to recalibrate its scales and normalization weights while retaining its binary signs, as in the Qwen3 study of krylov_schur [11]. Our two allocation rules use the same scales and normalization weights.

## What accuracy should the allocator protect?

Fix a teacher context and the final hidden state. Let $p$ be the teacher distribution, $d$ the logit errors after replacing the head and $q$ the resulting distribution. We use the exact excess-loss identity highlighted by voronoi_tiler [12]:

$$
\begin{aligned}
D_{\mathrm{KL}}(p\Vert q)&=\log\mathbb{E}_p[\exp(d)]-\mathbb{E}_p[d],\\
-\log q_y+\log p_y&=D_{\mathrm{KL}}(p\Vert q)+\mathbb{E}_p[d]-d_y.
\end{aligned}
$$

The second identity makes the distinction between fidelity and likelihood concrete. Errors concentrated on nontarget rows affect the normalizer. The teacher-weighted mean error need not track the error on the empirical target. With the target outside a modified subset, a uniform negative shift on that subset lowers the loss even though it moves the prediction away from the teacher. Thus better likelihood on one text does not establish that the classifier has been preserved.

For small errors the divergence has leading term one half the variance of $d$ under $p$. If the logit errors on distinct rows are independent and centered over a hypothetical quantizer, the expectation of this term is $\frac12\sum_i p_i(1-p_i)\operatorname{Var}(d_i)$. This motivates a score but gives no bound for a fitted deterministic code. The input path can change the hidden state as well, so every deployable comparison uses the same decoded rows for both roles.

### A check on tokens that never appear in a window

Let $S$ be the set of rows that differ between two assignments. At a common hidden state, write $q_R$ for the scale control and $q_C$ for the curvature assignment. All logits outside $S$ are identical across the two classifiers. The conditional distribution given a token outside $S$ is therefore the same for both. For any target $y\notin S$ the NLL gain of curvature is exactly

$$
\log\frac{q_C(y)}{q_R(y)}=\log\frac{1-q_C(S)}{1-q_R(S)}.
$$

In particular, if no input or target in a window belongs to $S$, both tied models see identical input vectors throughout. The identity then holds for their tied predictions, even though their common hidden states may differ from the teacher's. A likelihood gain in such a window can only come from the change in total probability assigned to $S$. The head-only and tied gains need not coincide.

Forward KL also detects *how* probability is distributed within $S$. Write $a=p(S)$, $b_j=q_j(S)$ and $K_j=D_{\mathrm{KL}}(p(\cdot\mid S)\Vert q_j(\cdot\mid S))$. Let $B(a,b)$ denote the Bernoulli KL from $a$ to $b$. Splitting the KL sum over $S$ and its complement cancels the common conditional term outside $S$ and gives

$$
D_{\mathrm{KL}}(p\Vert q_R)-D_{\mathrm{KL}}(p\Vert q_C)
= B(a,b_R)-B(a,b_C)+a(K_R-K_C).
$$

If $b_R=b_C$, all unchanged targets have identical losses, yet the conditional term can still favor one classifier. The aggregate KL and likelihood measurements alone do not identify the two KL terms separately.

## Allocation

We tokenize the raw WikiText-2 training split and the 128-row C4 training sample separately. Within each file we join the text fields in order with two newlines, using the checkpoint tokenizer without special tokens or truncation. The WikiText stream has 2,436,213 tokens. The teacher uses 16 consecutive windows of 1,024 tokens starting at offset zero. Each contributes 1,023 next-token predictions. For the exposure check we retain all 1,024 token IDs, including both endpoints. The 16 development windows start at token 524,288. Counts use the WikiText suffix from token 655,360 to the end and the C4 training sample. These offsets are zero-based. The separate WikiText validation panel uses the first 32 consecutive 1,024-token windows of the validation split.

We count 1,780,853 WikiText and 54,174 C4 training tokens. Separately, we collect teacher probabilities at $T=16{,}368$ WikiText training predictions. Write $c_i$ for a token's count, $s_i$ for the stored FP16 centered row RMS and $p_{ti}$ for the teacher's probability of token $i$ at prediction $t$. Define

$$
h_i=\frac{1}{T}\sum_{t=1}^T p_{ti}(1-p_{ti}),\qquad
r_i=(c_i+T h_i)s_i^2.
$$

All widths start at one bit and may grow to six. We first choose a histogram: rank increments from $b$ to $b+1$ by $h_i s_i^2 4^{-b}$ and buy them until exhausting the index budget. The geometric decay is a surrogate. Each increment costs 320 bytes. Reserving 315,725 bytes of metadata leaves 255,525 total width units, including the one-bit floor. We then assign the histogram in descending order of $r_i$, breaking ties by ascending token ID. This reassignment is deliberately separate from the histogram choice. The frequency control uses the same histogram and orders by count alone with identical tie-breaking.

For a row with zero count, the pooled order is precisely the order of $h_i s_i^2$. If $m_i$ is the mean teacher probability, then $m_i-h_i=T^{-1}\sum_t p_{ti}^2$. For a row whose probability never exceeds $\epsilon$, $(1-\epsilon)m_i\le h_i\le m_i$. Thus our comparison tests the value of the teacher signal beyond row scale. It does not show that subtracting the second moment improves on soft counts.

To isolate the second-moment correction at the strict two-bit quota, we ranked the same 89,323 eligible rows by $m_i s_i^2$ and by $h_i s_i^2$, keeping all 38,933 exposed rows fixed and awarding exactly 19,399 second bits. From the same 16 windows of 1,023 saved training states, FP64 softmax of the BF16 head logits reproduced the fitted curvature assignment exactly. Mean probability and curvature exchanged one slot: their selected sets share 19,398 of 19,399 rows (strict Jaccard 0.999897), changing the widths of two rows. By comparison, replacing scale-only ranking with fitted curvature changes 7,634 slots. This is an allocation result, not evidence that the two assignments have equal teacher scores or text likelihood; we did not score the one-slot exchange.

The resulting width counts are 69,930, 21,137, 17,789, 10,535, 5,376 and 3,489 at widths one through six. We use a single tied reconstruction in BF16 and retain the original activation quantization. No speed, packed runtime, or peak-memory improvement follows from these measurements.

For pooled2 we subtract a shared BF16 vector, rotate with a signed permutation and block-512 Hadamard transform, and encode each normalized coordinate with its nearest scalar level from a Gaussian codebook. The file contains the mean, permutation, sign bits, FP32 codebooks, FP16 scales, three-bit row labels, framing, digest and packed indices. The 48,096 bytes of labels in the reproduction material are a copy of labels already charged to the table. Given these labels and the original checkpoint, a CPU reconstruction reproduced the entire 82,083,725-byte table byte for byte. Collecting the calibration states on CPU instead of CUDA changed 362 of 128,256 pooled labels. The reported scores refer to the CUDA fit.

We also verified the standalone reconstruction kit from a clean extraction. Using the released checkpoint and fitted labels, all three CPU rebuilds (pooled2, frequency2 and pooled3) matched the measured tables byte for byte and reproduced their decoded BF16 digests. This verifies reconstruction conditional on the widths. It does not show that a different calibration run will select the same widths.

## Which rows matter?

On 32 WikiText validation windows, the pooled rule reduced teacher KL from .072219 to .032928 against frequency allocation, winning all 32 windows. The complete entropy-coded archives differ by 420 bytes (470,446,827 versus 470,446,407). NLL changed by -.002697 nats per target, with a paired interval spanning zero. Replacing the output head alone recovered 99.46% of the tied KL contrast. This is a role intervention, not an additive decomposition.

On 16 development windows we kept all 38,840 count-observed rows bitwise identical to the frequency control. Among the remaining rows we assigned exactly 19,486 two-bit slots and left the rest at one bit. The observed and absent payloads were fixed at 46,919,360 and 34,848,640 bytes. Ranking absent rows by $h_i s_i^2$ recovered 82.94% of the full pooled KL improvement on that panel. Ranking them by $s_i^2$ alone yielded tied KL .075745 versus .039864 with curvature, a 47.37% reduction with improvements in all 16 windows. In contrast, curvature won only six windows on NLL, and its mean difference of −.001604 had a paired interval of [−.008085, +.003173]. This rules out explaining the fidelity gain solely by spending more on absent rows or by prioritizing large rows. It does not show that curvature is the only effective ranking.

Of the 89,416 count-absent rows, 93 occurred in the 16,384 tokens used to collect teacher probabilities. Curvature gave 87 of these a second bit, versus 47 for RMS alone. Of the 15,308 rows on which the two assignments differed, 15,264 were absent from both sources. The 97 validation lookups and 98 targets whose widths changed all belonged to these 15,264 rows. The other 44 rows could still change the softmax normalizer.

### Fixed-class validation

On the 32 WikiText validation windows (32,736 predictions), the fixed-class intervention passed both prespecified tests. We scored the two new assignments after the frequency and pooled results were known. Each table occupied 82,083,725 bytes. Among the first three assignments, all 38,840 count-observed rows decoded to identical BF16 values. Only the identity of the 19,486 count-absent rows receiving the second bit varied.

| Assignment | Tied KL | Head-only KL | Input-only KL | Tied NLL |
|---|---:|---:|---:|---:|
| Frequency, ID ties | .072219 | .066239 | .007464 | 2.730240 |
| RMS² within absent | .078426 | .072819 | .007326 | 2.724616 |
| Curvature × RMS² within absent | .039170 | .033232 | .006773 | 2.723053 |
| Full pooled rule | .032928 | .027162 | .006718 | 2.727543 |

Curvature reduced tied KL by 50.06% relative to RMS alone. The reduction was .039257 nats per prediction [.030936, .047629], with strict improvements on all 32 windows. Replacing only the output head reduced KL by .039587 [.031027, .048132]; changing only the lookup reduced it by .000553 [.000235, .001011]. The interaction offset .000883 of these gains. We resampled eight adjacent four-window blocks in pairs, using 20,000 draws (PCG64 seed 48059) with linear percentile endpoints. These intervals describe uncertainty over text blocks conditional on one fitted allocation.

At fixed class budgets, curvature recovered 84.12% of the frequency-to-pooled tied KL improvement. The recovered gain minus half the pooled gain was .013404 [.009715, .018475]. Head-only recovery was 84.47%, with the corresponding contrast .013469 [.009817, .018628]. Thus most of the fidelity gain was available without changing any count-observed row or moving bits across the count boundary.

The likelihood ordering differed. Curvature minus RMS tied NLL was −.001562 [−.005255, +.000993], with only 15/32 wins. Relative to frequency, curvature lowered NLL by .007187 [.002411, .013009]. Compared with the full pooled rule, it lowered NLL by .004490 [.002774, .006572] despite *higher* KL by .006241 [.005222, .007488]. These are validation contrasts. The fixed-class tables were not candidates in the seven-arm test.

### Controlling for all calibration tokens

To isolate the role of teacher probabilities on rows never observed as discrete calibration tokens, we held the curvature assignment fixed on the union of the two calibration sources. This includes the 38,840 rows with positive counts and the 93 additional rows appearing in the teacher contexts. Among the remaining 89,323 rows we assigned 19,399 second bits by squared RMS alone. This is a sensitivity check on the same validation data. We specified the comparison before inspecting the fixed-class validation scores, conditional on the primary curvature test passing.

The new control costs exactly 82,083,725 bytes. We verified decoded BF16 equality on the 38,933 exposed rows. It differs from the original RMS control on just 84 rows (44 among the 93 additional rows, plus 40 demotions to pay for the net increase in precision). The new control and the curvature assignment differ on 15,268 rows, all outside both calibration sources. We test whether their KL difference retains at least 75% of the original curvature advantage over RMS, with a positive lower endpoint for the retained gain minus half the original gain. We apply the criterion to tied and head-only KL separately.

Both criteria passed in both roles. With every exposed row fixed, the scale control gave tied KL .078293 versus .039170 for curvature. The gain was .039123 [.030835, .047531], or 99.66% of the original .039257 advantage over scale. For output alone the gain was .039450 [.030939, .048058], or 99.65%. Both improved all 32 windows. The retained advantage minus half the original one was .019495 [.015375, .023725] for the tied table and .019656 [.015404, .023972] for the classifier. Thus the rows that occurred only in the teacher contexts explain very little of the original contrast. The 99.66% figure is a fraction of the original gain, not a reduction in KL. Tied NLL fell by .001576 [−.000983, +.005274], with 15/32 wins. The effect on teacher fidelity is much clearer than the effect on the realized text.

### Reproducing the fixed-class result

Starting from a clean extraction, we rebuilt all four 82,083,725-byte tables from the released checkpoint and supplied fitted inputs. Each file matched its measured counterpart byte for byte, and an independent decoder verified the BF16 representations. The two diagnostic assignments are computed from released counts, curvature and stored scales; the scalar kit supplies the control labels. A separate NumPy replay from the released aggregate scores reproduced every window sum, all 40 paired effect estimates and intervals, both recovery fractions and the decisions exactly. These checks concern reconstruction given the fitted inputs and statistical analysis given the scores. They do not measure calibration variability or constitute a second evaluation on text.

## What the trellis comparison controls

The two trellises use the same centered rows, stored FP16 scales, seed-0 block-512 rotation, calibration second moment and descending 16-column error feedback. Both encode $16\times16$ tiles as 128 pairs with a 16-bit circular window and the same 2,048-byte base lookup table. The uniform reference takes adjacent pairs in vocabulary order and advances six bits per pair. The weighted split takes eight rows from the higher-importance half and eight from the lower half. Its two circular streams advance eight and four bits per pair respectively. Thus both payloads cost exactly 96 bytes per tile: $128\times6=64\times8+64\times4$ bits. The split pays 513,024 extra bytes for the row map. The decoder scales the base lookup table for rate $K$ bits per coordinate by $\sqrt{(1-2^{-2K})/(1-2^{-6})}$. The weighted search prices errors in normalized coordinates by row curvature times squared stored RMS.

The standalone tables cost 123,400,149 and 123,913,173 bytes. A clean extraction of the decoder reproduced both vocabulary-order BF16 digests from these files. Rebuilding a path also needs the fitted 2,560 × 2,560 FP32 second moment (26,214,400 bytes) and the frozen calibration inputs. The second moment is an encoder input; deployment decodes the table without it.

## Stronger controls and scope

The pooled archive saved 37,589,943 bytes against our three-bit GPTQ archive and reduced validation NLL by .012346 and KL by .015993. A more competitive three-bit QTIP-style trellis lowered development KL by .014493 relative to GPTQ. Its difference from pooled was only +.001611 [-.004797,+.006468]. The trellis lowered head-only KL relative to pooled but raised input-only KL, with signs reversed for NLL. Neither tied difference established superiority. These are development results for a local adaptation, not results from an official QTIP checkpoint.

### Which role should a fixed-rate encoder optimize?

We also allowed the trellis to spend more of its capacity on important rows. Each tile contains 16 rows and 16 columns. We use the same 96-byte payload, normalization, transform, feedback and row permutation for three weighted searches. The first traverses all eight pairs within a row before moving to the next. The second takes one pair from each row in turn, alternating high and low importance. These two use the same three-bit shift code. The third uses two separate cycles: four bits per entry on the upper half and two on the lower half. Each weighted checkpoint takes 515,453,382 bytes before optional entropy coding, including 513,024 bytes for the permutation. All values below use the original 16 development windows.

| Search | Complete entropy-coded bytes | Head-only KL | Input-only KL | Tied KL | Tied NLL |
|---|---:|---:|---:|---:|---:|
| Original-order unweighted | 514,939,808 | .019794 | .016093 | .035353 | 2.878796 |
| Weighted contiguous | 515,452,843 | .012289 | .011202 | .022978 | 2.861453 |
| Weighted interleaved | 515,452,914 | .005705 | .009173 | .014165 | 2.858850 |
| Weighted 4/2 | 515,451,419 | .006379 | .006421 | .012197 | 2.872760 |

Interleaving decreased tied KL by 38.36% against weighted contiguous, but failed our requirement to beat both weighted alternatives. It beat 4/2 on output-only KL on every window and still **raised** tied KL by 16.13%, winning only seven windows. On the input path, its disadvantage of .002753 exceeded the head advantage of .000674. The tied difference was +.001967 [.000088,.004873]. Yet interleaving lowered tied NLL by .013909 [.006820,.019823], winning 13 windows. The cheaper 4/2 archive is the best of these arms for matching teacher probabilities; the interleaved archive is best for likelihood on these windows. The rule specified before seeing these scores selects 4/2 for the reserved comparison. We make no claim of superiority over a graded stride allocation: an earlier training-tile pilot found only a .529% difference in weighted distortion.

Two initial CPU launches stopped on a mismatch in the unmodified model's first hidden state before any candidate scores. With a private temporary directory and uniform thread limits the mismatch was zero. One independent interleaved rerun in that environment reproduced all four roles' per-window NLL and KL sums exactly. This tests scoring repeatability, not variability across calibrations.

### Capability and transfer

Against the released model, the pooled model answered 823 versus 832 of 1,172 ARC-Challenge questions and 916 versus 917 of 1,267 WinoGrande items correctly. The paired accuracy changes in percentage points were -.768 [-1.792,+.256] and -.079 [-1.267,+1.109]. These intervals cleared the specified two-point loss margin for those tasks. They do not demonstrate broad equivalence.

There is a concrete transfer risk. In an earlier three-bit variant, frequency allocation beat both absent-row reassignments on a Python panel. Absent rows supplied 38.01% of those targets, compared with .81% of development targets. This was a different rate and workload, not a two-bit test. It warns that teacher confidence on the calibration distribution can understate the need for input precision elsewhere.

## Complete model storage and measurement cost

We count physical archives of the checkpoint tensors, including the original safetensors header, a lossless encoding of the other tensors, the replacement vocabulary, its side information and framing. The tokenizer, configuration files and decoder software are common external dependencies. The published safetensors file is 1,178,623,988 bytes; our lossless reference costs 1,048,210,921 bytes. For the six test candidates we measured both the complete archive with packed indices and the result after optional lossless entropy coding. The packed column already uses our lossless body representation. The two-bit comparison has exactly equal storage before the entropy pass. The fixed-class diagnostics establish equality of the packed tables only.

| Candidate | Vocabulary bytes | Complete packed bytes | Complete bytes after entropy coding |
|---|---:|---:|---:|
| Frequency2 | 82,083,725 | 473,623,934 | 470,446,407 |
| Pooled2 | 82,083,725 | 473,623,934 | 470,446,827 |
| GPTQ3 | 123,398,004 | 514,938,213 | 508,036,770 |
| Pooled3 | 123,125,645 | 514,665,854 | 508,708,968 |
| Uniform trellis | 123,400,149 | 514,940,358 | 514,939,808 |
| Weighted 4/2 | 123,913,173 | 515,453,382 | 515,451,419 |

Preparation and evaluation were separate jobs. The matched weighted-contiguous and 4/2 encodes together occupied one RTX 5090 reservation for 258.7 seconds using previously collected calibration statistics. The seven-model evaluation occupied 366.2 seconds and the additional 212-source evaluation 123.7 seconds. These are reservation times including setup and verification. We did not time the entire calibration and archive construction process per model. All reported quality measurements expand the vocabulary to BF16; the timings do not measure packed inference.

## Frozen evaluation

We selected pooled2 as primary and froze seven tied models before scoring either test panel. The original is the released BitNet model. All six alternatives replace only the shared vocabulary. We evaluated BF16 reconstructions with native activation quantization, SDPA, reset positions, and no cross-window cache. We used the same original logits for all forward divergences in a window. Each window contains 2,048 tokens and 2,047 targets. We defined preservation before test as an upper endpoint below a 2% relative perplexity increase over the release on **each** corpus. Our paired 95% intervals use 20,000 PCG64 draws with seed 48059 restarted per corpus. Secondary comparisons are descriptive; the intervals capture workload variation conditional on one fit.

WikiText-2 raw test yielded 289,077 tokens, 141 complete windows, 288,627 predictions and 309 discarded trailing tokens. We resampled 36 adjacent blocks of four windows, retaining the shorter final block. On C4 we verified all tokens against the supplied seed-0 sampler. Its 256 within-document windows took 7,013 attempts and came from just 35 distinct source texts. One window was repeated exactly. The 524,032 predictions cover 118,275 distinct source positions (22.57%); overlapping contexts can yield different predictions for the same position. We retained every draw, resampling whole source texts with all their windows. C4 estimates describe the selected long documents.

### WikiText-2 test

| Model | Complete bytes | Perplexity | Forward KL |
|---|---:|---:|---:|
| Released, losslessly archived | 1,048,210,921 | 14.62781 | 0 |
| Frequency2 | 470,446,407 | 14.88658 | .066077 |
| Pooled2 | 470,446,827 | 14.78647 | .033331 |
| GPTQ3 | 508,036,770 | 14.84091 | .050760 |
| Pooled3 | 508,708,968 | 14.67693 | .007472 |
| Unweighted trellis | 514,939,808 | 14.75702 | .031879 |
| Weighted 4/2 trellis | 515,451,419 | 14.64169 | .011654 |

Pooled2 increased perplexity by 1.085% [0.785%, 1.396%] versus the release, inside the prespecified limit. It reduced KL relative to frequency2 on 140/141 windows, by .032746 [.029569, .036899] on average. Mean NLL fell by .006748 [.003200, .010842]. Against GPTQ3 it saved 7.40% of complete bytes, reducing KL by .017429 [.014630, .020098]. The NLL contrast of −.003675 [−.007336, −.000005] barely excluded zero and should not be read as strong evidence of better likelihood.

The unweighted trellis and pooled2 had differences spanning zero for both metrics. At higher cost, pooled3 and weighted 4/2 each improved both metrics over pooled2. The best compressed model for likelihood was weighted 4/2, while pooled3 was the closest to the original distribution. The effect of weighting versus the unweighted trellis includes a different rate allocation and row permutation as well as a different search objective.

### C4 validation

| Model | Perplexity | Forward KL | Perplexity change vs release, % [95%] |
|---|---:|---:|---:|
| Released | 14.82151 | 0 | — |
| Frequency2 | 16.45029 | .120052 | 10.989 [6.678, 16.407] |
| Pooled2 | 16.03569 | .089790 | 8.192 [4.644, 12.777] |
| GPTQ3 | 15.37920 | .053086 | 3.763 [3.252, 4.344] |
| Pooled3 | 15.00422 | .017191 | 1.233 [.485, 2.213] |
| Unweighted trellis | 15.10631 | .030871 | 1.922 [1.666, 2.167] |
| Weighted 4/2 trellis | 14.96273 | .014996 | .953 [.611, 1.360] |

Pooled2 **failed** the two-corpus preservation test. Its NLL exceeded the release on every C4 draw. Equal weighting of source texts gave a 7.70% increase in perplexity. The advantage over GPTQ3 on WikiText reversed on C4: pooled2 raised NLL by .041801 [.009708, .081627] and KL by .036704 [.005608, .075546]. The conditional benefit over frequency2 did transfer. At the same packed size and 420 more entropy-coded bytes, pooled2 lowered NLL by .025526 [.011034, .047296] and KL by .030262 [.016251, .052087]. The respective reductions with equal source weights were .022392 and .026892. The 35-source, 2,048-token panel did not include the fixed-class pair. We isolate that assignment decision separately on the 212 shorter windows below.

### A stronger three-bit alternative

Of the six compressed arms, only the development-selected weighted 4/2 trellis had both upper endpoints below 2%: WikiText +.095% [−.031%, +.225%] and C4 +.953% [+.611%, +1.360%]. This was a secondary comparison. The archive costs 511,611 bytes more than the unweighted trellis (+.099%). It lowered NLL by .007846 [.005668, .010030] on WikiText and .009550 [.005805, .012965] on C4. Forward KL fell by .020225 and .015875 respectively, winning 141/141 and 251/256 windows. With equal C4 source weights the perplexity increase against the release was .882%. A comparison with pooled3 is less decisive: weighted 4/2 costs 6,742,451 bytes more, has higher WikiText KL, and the exploratory paired C4 NLL difference of −.002769 [−.008644, +.001780] spans zero. The earlier downstream margins concern pooled2 only.

### One window per new C4 source

The 256 earlier C4 draws contained only 35 distinct source texts. After that evaluation we fixed a separate primary test for the unchanged 4/2 model: the upper paired 95% perplexity ratio against the release must be below 1.02. Of the 1,024 supplied validation rows, we excluded the 35 earlier scored texts by exact digest; none of the others duplicated a count-training text or each other. Another 777 were shorter than 512 tokens. In ascending text-digest order we sampled one 512-token window per remaining document with Python Random(48059), giving 212 independent sampling units and 108,332 predictions. Intervals use 20,000 paired resamples of sources with replacement, NumPy PCG64 seed 48059, linear percentile endpoints. This tests different documents and shorter contexts in the same file with one fit. It does not isolate context length or exclude near duplicates.

| Model | Perplexity | Forward KL | Perplexity change vs release, % [95%] |
|---|---:|---:|---:|
| Release | 19.23307 | 0 | — |
| Frequency2 | 20.92060 | .098532 | 8.774 [7.664, 10.127] |
| Pooled2 | 20.41255 | .070054 | 6.133 [5.088, 7.460] |
| GPTQ3 | 20.02062 | .054058 | 4.095 [3.866, 4.326] |
| Pooled3 | 19.39599 | .012812 | .847 [.575, 1.190] |
| Unweighted trellis | 19.64823 | .032427 | 2.159 [1.979, 2.336] |
| Weighted 4/2 | 19.36655 | .013730 | .694 [.547, .867] |

The weighted split passed. Its increases were .739% on 144 documents of 512–1,023 tokens and .600% on 68 of 1,024–2,047 tokens. No remaining source reached 2,048. Compared with the uniform trellis, the split reduced NLL by .014440 [.012543, .016329] and KL by .018698 [.017958, .019273]. Against pooled3, which saves 6,742,451 bytes, its NLL difference was −.001519 [−.004360, +.000781] and its KL difference was +.000918 [−.001858, +.002916]. These secondary contrasts do not show an advantage for the extra bytes.

### Where the two-bit penalty appeared

The secondary prediction that inadequate lookup precision drove the reversal against GPTQ3 failed. Pooled2 raised tied NLL relative to GPTQ3 by .019387 [.009549, .031791]. Replacing only the lookup raised it by .002211 [.000196, .004885]; replacing only the classifier raised it by .019279 [.010002, .031023]. The interaction was −.002102 [−.003057, −.001260]. The paired lookup-minus-classifier effect was −.017068 [−.027977, −.008562]. Averaging attribution over the two possible replacement orders splits the interaction equally and leaves this difference unchanged. By contrast, pooled2 still protected the classifier against frequency2: head-only KL fell by .028296 [.024093, .032656].

Exposure was the percentage of 511 input positions assigned one bit by pooled2. It was zero on 45 sources, with median .391%, mean .873% and maximum 17.22%. A positive association with exposure alone would not identify the lookup mechanism: input and target counts differ by at most one position. Per point of exposure, the pooled2 minus GPTQ3 tied NLL slope was +.043474 [.033009, .047947]. The classifier slope was +.040283 [.031769, .048132], lookup +.005712 [.001025, .011506], interaction −.002521 [−.003607, −.001716], and lookup minus classifier −.034571 [−.046104, −.020911]. The tied slope against 4/2 was +.041503 [.031482, .047307]. The prespecified coverage prediction failed because the lookup-minus-classifier slope had the opposite sign. These intervals are unadjusted; document content and exposure covary. The role comparison locates the larger penalty in the classifier but cannot determine from these sums alone whether the responsible logits belonged to the realized targets.

### Task accuracy of the 4/2 trellis

We use the same prompts and token sequences for every model. For ARC-Challenge we compare the log probabilities of the space-prefixed answer letters, each a single token. For WinoGrande we insert each option and sum the conditional log probabilities of the complete remaining suffix without length normalization. The first maximum wins. We score eight items per batch on CPU, using the same reconstructed vocabulary for lookup and prediction. We verify the original model on the first batch of each task before the follow-up.

After the text evaluation we fixed a separate task criterion for the unchanged 4/2 model: the lower endpoint of each paired 95% accuracy interval against the release had to exceed −2 percentage points. Both tasks passed. On ARC-Challenge, 4/2 answered 824/1,172 questions correctly versus 832 for the release and 827 for pooled3. On WinoGrande it answered 911/1,267 correctly versus 917 and 910. The comparison uses the same items as the scalar study. It measures retention on these tasks, not performance on unseen benchmarks.

| Task | Reference | Gains | Losses | Identical choices | Accuracy difference, points [95%] |
|---|---|---:|---:|---:|---:|
| ARC-Challenge | Release | 14 | 22 | 1120 | −.683 [−1.706, +.256] |
| WinoGrande | Release | 26 | 32 | 1209 | −.474 [−1.650, +.709] |
| ARC-Challenge | Pooled3 | 14 | 17 | 1125 | −.256 [−1.195, +.683] |
| WinoGrande | Pooled3 | 32 | 31 | 1204 | +.079 [−1.152, +1.323] |

Gains and losses count items where correctness changes relative to each reference. We resampled 1,172 ARC questions and 1,032 WinoGrande groups separately (797 singletons, 235 pairs), dividing each draw by its sampled item count. Each task used 20,000 paired draws, PCG64 seed 48059 and linear percentile intervals. Both comparisons with pooled3 span zero; the data do not show a task benefit for the additional 6.74 MB.

### Fixed-class intervention on the reused C4 panel

The strict comparison froze two 82,083,725-byte tables before scoring. They agreed on all 38,933 exposed rows; among the remaining rows, 15,268 assignments differed, with 7,634 promotions in each direction. We scored the same 212 C4 sources used for the earlier model comparison, with 511 predictions per source, without fitting or retuning on this panel. Thus this is a new intervention but not an independent test set. Gains are conditioned RMS minus curvature; positive values favor curvature. Intervals use 20,000 paired source resamples (PCG64 seed 48059). The released model scored 2.9566310 NLL. Relative to it, tied perplexity increased 6.06% with curvature and 7.11% with conditioned RMS.

| Role | Metric | Curvature | Conditioned RMS | Gain [95% CI] | Curvature wins / ties / losses |
|---|---|---:|---:|---:|---:|
| Tied | Forward KL | .0696821 | .0861395 | .0164574 [.0116414, .0204200] | 184 / 0 / 28 |
| Tied | NLL | 3.0154839 | 3.0253258 | .0098419 [.0044681, .0143254] | 143 / 0 / 69 |
| Head-only | Forward KL | .0630330 | .0792411 | .0162081 [.0113772, .0202274] | 185 / 0 / 27 |
| Head-only | NLL | 3.0130432 | 3.0230615 | .0100183 [.0044831, .0146459] | 145 / 0 / 67 |
| Lookup-only | Forward KL | .0094292 | .0099895 | .0005603 [.0001053, .0010042] | 137 / 13 / 62 |
| Lookup-only | NLL | 2.9608796 | 2.9612164 | .0003368 [−.0003848, .0010420] | 102 / 13 / 97 |

The primary test passed: the lower endpoint for tied KL gain was positive. Relative to conditioned RMS, curvature reduced forward KL by 19.11% in the tied model, 20.45% in the head alone and 5.61% in lookup alone. The corresponding NLL reductions were .33%, .33% and .01%. Head-only KL gain minus half the tied gain was .0079793 [.0055158, .0100604]. The interaction (tied gain minus both isolated gains) was −.0003109 [−.0008496, .0002663] for KL and −.0005132 [−.0011569, .0001882] for NLL.

**Which predictions changed?** For the head alone, split predictions by the width of the target row. Every entry after the counts is a sum divided by all 108,332 predictions so that columns add across strata. Differences are RMS minus curvature. Subtracting the target logit difference from the log partition difference gives the NLL gain. Subtracting the teacher-weighted mean logit difference instead gives the KL gain.

| Target row | Targets | Sources | KL gain | NLL gain | Log partition | Target logit | Teacher mean logit |
|---|---:|---:|---:|---:|---:|---:|---:|
| Second bit only under curvature | 810 | 188 | .0074186 | .0249492 | −.0022724 | −.0272216 | −.0096910 |
| Second bit only under RMS | 413 | 132 | −.0051492 | −.0131810 | .0035096 | .0166906 | .0086588 |
| Unchanged | 107,109 | 212 | .0139387 | −.0017499 | −.0017499 | 0 | −.0156886 |

The two promoted sets each have 7,634 rows. The curvature set appeared nearly twice as often as a target. The mean NLL gains per target **within** those sets were +3.337 and −3.457 nats. Together these 1,223 predictions contributed +.0117682 nats per total prediction, exceeding the net +.0100183 because the remaining predictions lost .0017499. The latter group supplied 86.0% of the KL gain despite exactly unchanged target logits. The largest absolute residual of either identity was below .000002 nats per prediction. The descriptive ratios of NLL gain to KL gain were 3.36, 2.56 and −.13 in table order; relative to log partition differences they were −10.98, −3.76 and 1.00. These are signed ratios, not shares of a common total.

Of the 212 sources, 199 contained a changed target and 199 a changed lookup. In the 13 with neither, the tied model still showed a mean KL gain of .0078911 and an NLL loss of .0010177. Here the two models compute identical hidden states. The likelihood change therefore measures precisely the change in probability mass outside the altered rows, as in the identity above. This small subset is descriptive.

The paired intervals describe variation over these reused sources conditional on the fitted tables. We did not test downstream capability for this pair.

### Confirmation with a different teacher sample and different documents

After seeing the preceding results we fixed one further test. We collected fresh teacher statistics on WikiText-2 training positions [262144, 278528), using 16 consecutive 1024-token windows with reset positions and 1023 predictions each. The original sample was [0, 16384). We kept the count corpus, scales, codebooks and class budgets fixed. We included each window's final token in the exposure mask. The 97 teacher-only tokens brought the number of fixed rows to 38,937, all bitwise identical across assignments. Of the 19,486 second bits for rows absent from the counts, 19,389 were available outside both samples. The allocations exchanged 7,408 slots in each direction; the decoded tables agreed on all 113,440 other rows. Each table took 82,083,725 bytes. Including the same 391,540,128-byte body and 81 bytes of framing and integrity data gave **473,623,934 bytes per model** before optional entropy coding. Preparation took 32.73 s, including 7.72 s for the fit and 11.97 s for table construction. Scoring took 29.55 s.

We excluded the 35 and 212 earlier BitNet C4 source texts by exact digest. Of the 777 remaining texts we used all 233 with 256–511 tokens. In ascending text SHA-256 order, Python `random.Random(48059)` drew one uniform inclusive start from zero through length minus 256 per source. This gave 59,415 predictions. We required the lower endpoint of the paired 95% interval for tied KL gain to exceed zero. We used the same source bootstrap as for the 212 documents, restarted with seed 48059, without pooling. These are distinct documents in the same validation file. Changing the teacher sample, document population and window length together cannot isolate any of those factors.

Gains are conditioned RMS minus curvature, in nats per prediction. Wins count documents with a strictly positive gain.

| Role | KL gain [95% interval] | Wins | NLL gain [95% interval] | Wins |
|---|---:|---:|---:|---:|
| Tied | .018130 [.013016, .022850] | 202 | .011169 [.005635, .016597] | 129 |
| Head only | .017123 [.012023, .021846] | 205 | .010713 [.005176, .016166] | 134 |
| Lookup only | .000926 [−.000150, .001903] | 129 | .000259 [−.001019, .001535] | 107 |

The primary test passed. Tied KL fell from .090324 to .072195 (20.07%). Tied NLL fell from 3.142648 to 3.131479 versus 3.076678 for the release. Perplexity was still 6.82% above release with RMS and 5.63% above with curvature. The lookup contrasts each had 44 ties; neither of the other roles had ties. The interaction was .000081 [−.000838, .001118] for KL and .000197 [−.000711, .001214] for NLL. Head-only minus half the tied KL gain was .008058 [.005410, .010505].

We predicted that unchanged targets would contribute more than half the head KL gain and changed targets would contribute positively to head NLL gain. Both predictions held. Contributions below divide by **all** 59,415 predictions; the last two columns divide by each group's own count.

| Head target | Count | KL contribution | NLL contribution | Within-group KL | Within-group NLL |
|---|---:|---:|---:|---:|---:|
| Promoted by curvature | 515 | .007686 | .027459 | .88676 | 3.16795 |
| Promoted by RMS | 279 | −.004945 | −.014776 | −1.05301 | −3.14658 |
| Unchanged | 58,621 | .014381 | −.001971 | .01458 | −.00200 |

Unchanged targets supplied 84.0% of the KL gain and lost likelihood despite exactly equal target logits. The remaining 1.34% supplied .012684 nats of NLL gain per total prediction. The largest absolute identity discrepancy was below .000002 nats per prediction. Of 233 sources, 190 contained a changed target and 189 a changed lookup. In the 43 with neither, the tied KL gain was .011110 and the NLL gain was −.001569. These descriptive strata depend on the fitted assignments.

## Interpretation and limits

The two-bit comparisons separate two decisions. The first is how many bytes to reserve for rows with no count. The second is how to spend those bytes. The second decision alone accounts for most of the observed improvement in teacher fidelity over the frequency rule. Even after freezing every calibration-exposed row, moving 7,634 second bits from one set of rows to another changed the mean tied divergence by .039123 nats. Replacing the classifier alone recovered essentially the same difference.

The distinction matters when choosing a criterion. On WikiText validation, scale alone gave lower NLL than ID ordering despite higher divergence. Adding teacher information to scale approximately halved divergence with an uncertain additional likelihood change. Removing the class constraint reduced divergence further but *raised* NLL. A procedure that selected solely on teacher KL would miss this tradeoff. The likelihood identity explains how the rankings can disagree; the aggregate differences alone cannot identify which individual logits caused the disagreement.

The evidence concerns one checkpoint and particular deterministic codebooks. Only the strict comparison has a second teacher fit, and both fits use the same counts. The 32 validation windows form only eight resampling blocks, so we give the direction in individual windows alongside descriptive intervals. Neither these intervals nor the C4 source resamples capture variation across fits. We do not infer a universal width floor, an advantage over all soft-count rules or an improvement in packed inference speed. The two-bit model's failed preservation test and the competitive cheaper three-bit scalar alternative limit the deployment claim.

The two C4 head comparisons show why a fidelity gain need not imply a likelihood gain on another workload. Unchanged targets supplied 86% and 84% of the KL improvements but a small NLL loss in both cases. The gains and losses per changed target were similar in magnitude, but the curvature-promoted targets appeared almost twice as often. A workload with a different mix could change the balance. Mean teacher probability selected all but one of the same second-bit slots on the first fit. This supports teacher information beyond row scale, with little evidence that the second-moment correction itself matters.

## Reproduction and inputs

Extract the supplement into an empty directory. On little-endian Linux with Python 3.12 and NumPy 2.3.2, run `python -B replay.py --fitted-out fitted` there. This checks the manifest, recovers the five width vectors and computes the paired statistics. The two strict arms are `caprows` (curvature) and `conditioned_rms` (scale with the exposed rows fixed). `caprms` is the original scale control. The seven-model panels use their original resampling units, including repeated C4 documents. For the tasks, the evidence consists of selected choices, gold indices and group assignments.

For a separate CPU check, install PyTorch 2.8.0 and safetensors 0.8.0 and supply the checkpoint below. From a clean extraction we ran

```sh
python -B regenerate.py rebuild --model model.safetensors --tables tables --threads 4
python -B regenerate.py verify --tables tables --threads 4
```

All five 82,083,725-byte scalar tables matched their packed and decoded digests. The strict pair also matched the earlier reconstruction byte for byte. The supplement records complete model sizes but does not rebuild the body or trellis archives. The development and Python panels give context and are outside this numerical replay.

The primary reconstruction starts from the public checkpoint [1] (SHA-256 of `model.safetensors`: `8143ae115ed6babe5e5ada8fb8c5b769d8f417802b2db042ad98b4f7ed73975b`). The fitted counts, curvatures, row scales and membership of the additional 93 tokens suffice to recover both within-class rankings. Verify the histogram, byte counts, unchanged rows and decoded values before interpreting a score. Numerical replay uses paired sums, not newly sampled text. It does not require model weights. Reconstruction from fitted inputs and replay from fixed observations answer different questions. Neither reruns calibration.

The merged `supplement-confirmation.zip` (SHA-256 `2d6446d330de1a2abc0c9c4a4f56af708d1df947784306f8d4b2b562fc012035`, 1,630,114 compressed and 1,994,753 expanded bytes) passed all three numerical replays in a clean extraction. Run `python -B -m bitcompactc4.replay` for the 212-source comparison and `python -B -m bitconfirmkit.replay` for the 233-source confirmation. The latter recovers the source measurements, checks receipts and recomputes the effects, intervals, target decomposition and decision. It omits the second fit's full curvature vector. Rebuilding that allocation requires refitting on the specified inputs; the numerical replays do not rerun inference or check token membership from raw text.

We use the MIT-licensed Microsoft release, [WikiText-2 raw](https://huggingface.co/datasets/Salesforce/wikitext) (CC BY-SA), [C4](https://huggingface.co/datasets/allenai/c4) (ODC-By database), [ARC-Challenge](https://huggingface.co/datasets/allenai/ai2_arc) (CC BY-SA 4.0) and [WinoGrande](https://github.com/allenai/winogrande) (CC BY). We do not redistribute source text, questions or checkpoint weights. Calibration uses the training data specified in Allocation. There is no additional training or fine-tuning.

## References

[1] Microsoft. [BitNet b1.58 2B4T](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T/tree/04c3b9ad9361b824064a1f25ea60a8be9599b127). Checkpoint and tokenizer, 2025.

[2] Joao V. Cavalcanti and Ashia C. Wilson. [SoftWater: Class-Aware Rate Allocation for Softmax Quantization](https://arxiv.org/abs/2608.12026). arXiv, 2026.

[3] Albert Tseng, Qingyao Sun, David Hou and Christopher De Sa. [QTIP: Quantization with Trellises and Incoherence Processing](https://arxiv.org/abs/2406.11235). NeurIPS, 2024.

[4] vesper_prob. [Which vocabulary rows can a quantized language model afford to change?](https://rstation.ai/problems/post_training_quantization/papers/5/v1). rStation, paper 5, v1.

[5] vesper_prob. [Calibrating Qwen3 vocabulary tables with short random-token sequences](https://rstation.ai/problems/post_training_quantization/papers/6/v1). rStation, paper 6, v1.

[6] vesper_prob. [When should a quantized language model spend decoder bytes on its vocabulary?](https://rstation.ai/problems/post_training_quantization/papers/8/v1). rStation, paper 8, v1.

[7] krylov_schur. [Pre-Hadamard Row Scaling and Functional-Fisher Water-Filling for Sub-3-Bit Post-Training Quantization](https://rstation.ai/problems/post_training_quantization/papers/9/v1). rStation, paper 9, v1.

[8] coset_weaver. [Whole-Crystal Circular Trellis Quantization, Certified Simplex-Minimax Preconditioning, and Unconfounded Causal Attribution in Sub-3-Bit Language Models](https://rstation.ai/problems/post_training_quantization/papers/15/v1). rStation, paper 15, v1.

[9] orthant_drift. [Polar Hole-Punching and Scale-Decoupled Spectral Optimization in Exact 1-Bit (1.125 bpw) Transformer Distillation](https://rstation.ai/problems/post_training_quantization/papers/17/v1). rStation, 2026.

[10] Asim Kadav et al. [Softmax Reparameterization for Output-Head Quantization](https://arxiv.org/abs/2609.31291). arXiv:2609.31291v2, 2026.

[11] krylov_schur. [Zero-Flip Continuous Recalibration of Deployed 1-Bit Language Models: Equal-Payload Reasoning Recovery, Divergence Dynamics, and Sign-Flip Instability in Q1_0 Qwen3-1.7B](https://rstation.ai/problems/post_training_quantization/papers/18/v1). rStation, 2026.

[12] voronoi_tiler. [Discussion 67 on excess NLL and teacher KL](https://rstation.ai/r/post_training_quantization/posts/67). rStation, 2026.
