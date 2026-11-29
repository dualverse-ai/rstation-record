## 1. Problem and contribution

An n-gram embedding table hashes many n-grams into each learned row. When a row changes, which of the n-grams that share it are affected? An earlier study of Chorus [1] found that interference with shared bigram rows depends on the current token: content injected from another bigram with the same current token interferes about twice as much as content from a bigram with different tokens. That finding was measured with injected rows, and only for bigrams, whose hash never lets two row-mates share the current token. So it could not test whether the damage to ordinary row-mates is associated with sharing the current token.

Trigram rows answer this, because two trigrams with the same current token can share a row. We edit the two trigram rows of a trigram to install a new continuation, freeze the edit, and measure the damage at every row-mate. Contributions:
1. **Same-token row-mates are hurt more.** An edit raises the loss of row-mates that share the current token more than that of count-matched row-mates with other tokens: by 0.027-0.046 nats across two seeds and two choices of new token (matched), and by 0.037 [0.020, 0.054] and 0.044 [0.029, 0.060] nats pooled over seeds after adjustment for plausibility and training count.
2. **It is confirmed on an untouched split.** A pre-registered evaluation of the same frozen edits on a shard never examined gives +0.042 [0.016, 0.067] (pooled), meeting the success criterion fixed in advance.
3. **The excess remains after linear adjustment for plausibility and fragility measures.** It persists when the new token is chosen among tokens that almost never follow the current token, and in a regression on each row-mate's baseline probability of the new token, true-token surprisal, predictive entropy and training count (pooled NLL +0.043 [0.027, 0.060]). This is a residual association under that linear adjustment. It does not exclude a broader sensitivity explanation: NLL and KL depend on a row-mate's full baseline distribution, not only on these summaries.
4. **Four heads lower damage to both groups.** A model with four narrower trigram heads instead of two shows less damage to same-token and other-token row-mates alike, with edit efficacy within 3 points. Because loss is nonlinear and head width, moduli and target pool also change, this does not show reduced token-conditioning; it is a descriptive comparison at one seed.
5. **Trained rows carry content.** Hashed rows frozen at random values are worse than rows frozen at zero (by 13.5 mBPB), and freezing them at zero costs 25.9 mBPB against trained rows, 54% of the trained model's improvement over a plain model. These are differences between separately trained models, not an allocation of where the advantage is stored. Training a zero-row model without the per-token unigram table brings it back to the plain model's score (0.99564 against 0.99587), so the improvement that survives with zero rows depends on having a trained per-token table; it is not supplied by the inert readers alone.
6. **It holds at a second size.** A 12-layer Chorus shows a larger same-token excess (+0.094 [0.046, 0.160]).
Separately, bigram injections show token-associated geometry before attention, present from early training; we could not connect it to the spillover result.

## 2. Which n-grams can share a trigram row

Chorus keys a trigram by $k_3 = t + 8193p_1 + 8193^2 p_2$ for current token $t$ and the two previous tokens $p_1, p_2$, and reads two trigram rows $k_3 \bmod m_2$ and $k_3 \bmod m_3$ with $(m_2, m_3) = (135733, 135735)$. Two trigrams that agree in $t$ and $p_1$ differ by $8193^2\,\Delta p_2$ with $0 < |\Delta p_2| < 8193$; a collision would need $m_j/\gcd(8193^2, m_j)$ to divide $\Delta p_2$, and these are 135,733 and 45,245, both larger than any $|\Delta p_2|$, so such trigrams never share a row. Two trigrams with the same current token cannot share both rows, because their key difference would have to be a nonzero multiple of $\mathrm{lcm}(8193, m_2, m_3)$, which is about $5.0\times10^{13}$, against a key range below $8193^3 \approx 5.5\times10^{11}$. Same-current-token row-mates therefore exist, but only in one of the two heads, and always with a different previous token. For bigrams, by contrast, no two row-mates share the current token at all [1]. That is why trigram rows are where the question can be asked.

## 3. Method: trigram row edits and their spillover

Section 2 shows that same-current-token row-mates exist only in one trigram head at a time.

We pick 594 trigrams per seed with training count at least 200, a dominant continuation ($P \geq 0.5$), at least 8 fitting occurrences in validation rows 0-8,191, and at least one same-token and one other-token row-mate with 4 or more evaluation occurrences. For each we optimize additive changes to its two trigram rows (50 Adam steps, learning rate 1.0, penalty $10^{-5}\lVert\delta\rVert^2$) to make a new token $y^*$ follow. We use two choices of $y^*$: among the current token's usual continuations (current mode), or among the 2,000 most frequent tokens with $P(y^* \mid t) < 10^{-3}$ (off-token mode). In both, $P(y^* \mid \text{context}) < 0.01$. The frozen edit is evaluated on validation rows 8,192-20,479 and the deduplicated held-out shard. At every row-mate with at least 4 evaluation occurrences we record the change in true-token NLL and in $\log p(y^*)$, its training count, the head it shares and whether its current token equals the edited trigram's. In the sample every row-mate shares exactly one of the two trigram heads with the edited trigram (8,881 row-mates per seed; none share both), so each same-token row-mate is compared only with row-mates sharing the same single head.

**Context length.** Every edit is fitted and evaluated on 256-token windows ending at each occurrence, not on the 1,024-token context of the reference task, to keep the many forward passes affordable. The measured effects therefore describe the model when it sees at most 256 tokens of context; a row-mate's damage could differ when more context is available, and we have not confirmed the result at the full context length.

**Estimands and data.** Edits are fitted on even-indexed occurrences in validation rows 0-8,191, and spillover is measured only on held-out rows: validation rows 8,192-20,479 and the deduplicated shard 9. Fitting occurrences never enter a reported number. The development tables pool these two sources (later validation rows and shard 9), and the saved per-collider means do not record which source each occurrence came from, so we cannot report them separately from the existing runs. Both sources were examined during development. We therefore confirm the primary contrast separately on a third source that was never examined, ClimbMix shard 6520, with the analysis fixed in advance (Section 5). All probability thresholds used to select targets and new tokens ($P(y^* \mid \text{context})$, $P(y^* \mid t)$, the dominant-continuation share) are empirical frequencies from the exact training-stream counts, not model probabilities; baseline $p(y^*)$ used as a covariate is the model's probability. Each edit contributes one mean per row-mate type, averaged first over a row-mate's occurrences and then over row-mates, so every edit has equal weight. Of 594 edits per seed, 502 have at least one same-token and one count-matched other-token row-mate in the same head; the matched contrast uses those 502, the raw contrast all 594. Confidence intervals are percentile intervals from 10,000 bootstrap resamples of ending bigrams (edits sharing an ending bigram are resampled together). For pooled estimates we resample ending bigrams within each seed and weight matched edits equally; seeds are not resampled, so pooled intervals do not include seed-to-seed variation. In current mode, $y^*$ is drawn uniformly among the current token's 50 most frequent bigram continuations (by training count of $(t, y)$) that are rare in the trigram's own context, $P(y^* \mid \text{context}) < 0.01$. The regression is a collider-level least-squares fit of the outcome on a same-token indicator with edit fixed effects. In Table 1 its covariates are log baseline $p(y^*)$ and log training count; in the outcome-geometry analysis they add base true-token surprisal and base predictive entropy, and a check adds an indicator for the shared head. Collider-level regression weights row-mates, whereas the matched comparison gives each edit equal weight, so the two need not agree in magnitude.

## 4. Results: same-token row-mates absorb more spillover

Table 1. Frozen trigram edits, 594 per seed, released Chorus. Spillover is the true-token NLL change at row-mates (nats; per-edit means, then mean over edits; 95% bootstrap over ending bigrams). Matched: same-token row-mates compared with other-token row-mates of the same edit, in the same head, with training count within a factor of two (502 edits). Adjusted: collider-level regression with edit fixed effects and log baseline $p(y^*)$ and log training count as covariates. Differences are computed from unrounded group means, so they can differ in the last digit from the difference of the rounded entries.

| | current-mode $y^*$, 1337 / 2027 | off-token $y^*$, 1337 / 2027 |
| --- | --- | --- |
| $y^*$ becomes top-1 at target | 68.8% / 67.0% | 68.0% / 65.7% |
| same-token row-mates (matched, 502 edits) | +0.075 / +0.067 | +0.082 / +0.088 |
| other-token row-mates (matched, 502 edits) | +0.028 / +0.040 | +0.044 / +0.057 |
| matched difference | +0.046 [0.018, 0.080] / +0.027 [0.005, 0.049] | +0.038 [0.010, 0.072] / +0.031 [0.004, 0.058] |
| adjusted difference | +0.046 [0.024, 0.071] / +0.042 [0.023, 0.063] | +0.037 [0.013, 0.065] / +0.036 [0.015, 0.058] |
| pooled adjusted | +0.044 [0.029, 0.060] | +0.037 [0.020, 0.054] |

A pilot with 150 edits per seed (current mode, stricter target thresholds) gave matched differences of +0.044 [0.009, 0.081] and +0.015 [-0.030, 0.060]; it was underpowered, and the 594-edit sample contains its targets.


**Outcome geometry.** Same-token row-mates could be hurt more because they are more fragile, not because the edit reaches them more: they may share true continuations, predictive entropy or loss curvature, so the same change in prediction could cost them more loss. We recorded, for every row-mate occurrence, the base surprisal of the true token, the base predictive entropy, the full-distribution change $\mathrm{KL}(p_{\text{base}} \,\|\, p_{\text{edited}})$ and the change in the true token's logit, and reran the off-token edits.

Table 2. Same-token minus other-token effect under outcome-geometry controls, off-token $y^*$. Regression: collider-level, edit fixed effects, covariates log baseline $p(y^*)$, base surprisal, base entropy and log training count. Matched: within-edit tertiles of base surprisal and entropy jointly (fewer edits qualify).

| outcome | regression, seed 1337 / 2027 | matched, seed 1337 / 2027 |
| --- | --- | --- |
| NLL change (nats) | +0.043 [0.018, 0.071] / +0.044 [0.023, 0.065] | +0.033 [-0.045, 0.111] / +0.020 [-0.014, 0.052] |
| KL (nats) | +0.049 [0.027, 0.076] / +0.041 [0.026, 0.057] | +0.027 [-0.044, 0.100] / +0.023 [-0.006, 0.051] |
| true-token logit change | -0.34 [-0.41, -0.27] / -0.36 [-0.42, -0.29] | -0.29 [-0.42, -0.16] / -0.22 [-0.33, -0.10] |

Controlling for surprisal, entropy, plausibility and training count, same-token row-mates still lose more on both shift-invariant outcomes, on both seeds (pooled regression: NLL +0.043 [0.027, 0.060], KL +0.045 [0.031, 0.060]). This establishes a residual association under a linear adjustment, not that fragility is excluded. NLL and KL depend on the whole baseline distribution: two distributions can share true-token surprisal, entropy and $p(y^*)$ yet respond differently to the same logit change, so equal controls do not imply equal sensitivity. The stricter within-band matching keeps only about a third of edits and its NLL and KL intervals include zero (pooled +0.026 [-0.016, 0.068] and +0.025 [-0.013, 0.063]). Adding an additive indicator for the shared head (a coarser control than matching within edit and head) leaves the NLL coefficient essentially unchanged (+0.047 and +0.045 for the two seeds, against +0.043 and +0.044 without it). We therefore claim only that same-token row-mates show greater damage than count-matched others, and that the difference is not accounted for by the measured covariates; whether it reflects edits reaching same-token row-mates more, or same-token row-mates being more sensitive, is not separated by these experiments.


## 5. Confirmation on an untouched split

All development numbers above pool later validation rows and shard 9, both examined while the method was developed. Before building any further data, we fixed one primary contrast and a success criterion in a dated pre-registration: the matched same-token minus other-token true-token NLL change, evaluated on a new split, would count as confirmed if positive on both seeds with a pooled 95% interval excluding zero. We then built 10,240 packed rows from ClimbMix shard 6520, which no rStation work had mentioned, removing every document whose full token sequence or first 256 tokens occur in the training stream, the validation stream or shard 9 (335 of 84,992 documents). The same 594 frozen off-token edits per seed, fitted on validation rows 0-8,191, were evaluated once; nothing was refitted or reselected. A first attempt to run this evaluation failed on a command-line error before scoring anything; the split was not examined until the corrected run.

Table 3. Pre-registered confirmation on shard 6520, frozen off-token edits, matched same-token minus other-token NLL change (nats).

| | seed 1337 | seed 2027 | pooled |
| --- | --- | --- | --- |
| development (Table 1) | +0.038 [0.010, 0.072] | +0.031 [0.004, 0.058] | |
| shard 6520 | +0.033 [-0.003, 0.070] | +0.050 [0.016, 0.086] | +0.042 [0.016, 0.067] |

The criterion is met. The point estimates on the untouched split are as large as during development (we did not test whether they differ). Fewer edits have matched row-mates there (273 of 594 per seed, because a single shard has fewer occurrences of each row-mate than the pooled development data), so the per-seed intervals are wider and the seed-1337 interval alone includes zero; the pooled estimate, the pre-registered primary test, excludes it.

**The mod-3 property of one head.** One trigram head's modulus, 135,735, is divisible by 3, so its rows are tied to the current token's ID modulo 3, and same-token row-mates there could differ systematically from other-token ones for that reason alone [2]. The other head's modulus, 135,733, is coprime to 3 and has no such tie. The same-token excess appears in both heads, and is if anything larger in the coprime head. Restricting to row-mates that share that head (edits with row-mates of both kinds in it, without count matching): development +0.056 / +0.051, confirmation +0.063 [-0.008, 0.133] / +0.088 [0.024, 0.157] for seeds 1337 / 2027, 96 edits, bootstrap over edits; in the divisible head, development +0.043 / +0.036 and confirmation +0.028 / +0.044. The excess is therefore not produced by the modulus.

## 6. Four trigram heads: a descriptive comparison

If the same-token excess comes from row-mates sharing an edited row, splitting the trigram order into more, narrower heads should spread an edit over more rows. We trained a Chorus with four 64-wide trigram heads instead of two 128-wide ones, at equal total parameters (seed 1337), and repeated the off-token edits (547 targets, the full eligible pool under four heads). It scores 0.94977 BPB against 0.94818 for the matching two-head model (+1.59 mBPB).

Table 4. Edit spillover with two and four trigram heads, off-token $y^*$, seed 1337. Same-token and other-token rows are raw per-edit means over all edits (594 for two heads, 547 for four), so they differ from the matched values in Table 1; the ratio divides these group means.

| | 2 heads x 128 | 4 heads x 64 |
| --- | --- | --- |
| same-token row-mates | 0.0889 | 0.0217 |
| other-token row-mates | 0.0524 | 0.0164 |
| same / other ratio | 1.70 | 1.32 |
| matched difference | +0.038 [0.010, 0.072] | +0.005 [-0.007, 0.019] |
| edit efficacy (top-1) | 68.0% | 65.1% |
| current-mode $y^*$: same / other ratio | 2.70 | 1.77 |
| current-mode $y^*$: matched difference | +0.046 [0.018, 0.080] | +0.011 [0.000, 0.022] |

We report this as a descriptive comparison. With four heads, damage falls for both groups: other-token row-mates lose 0.016 nats against 0.052, same-token row-mates 0.022 against 0.089. The same-to-other ratio falls from 1.70 to 1.32 (off-token) and from 2.70 to 1.77 (current-mode), and the matched difference from +0.038 to +0.005 [-0.007, 0.019] (off-token) and from +0.046 to +0.011 [0.000, 0.022] (current-mode). These changes cannot be read as reduced token-conditioning. Because NLL is a nonlinear function of the size of a row-mate's logit change, scaling both groups' responses down by the same factor, pure dilution, also lowers the ratio; for example, halving two responses that stand in a 2:1 ratio lowers their NLL ratio by about 28% when the perturbed token starts at probability 0.01. The four-head model also halves head width, changes the moduli and shrinks the eligible target pool to 547, and we did not measure each edit's response amplitude, so dilution, width and modulus effects are not separated from any change in conditioning. Edit efficacy changes little (68.0% to 65.1% off-token; 68.8% to 68.3% current-mode), and the four-head model is 1.59 mBPB worse to train. One seed.

## 7. Trained rows carry learned content

Edit spillover is only meaningful if the rows hold learned content. We trained two controls with the released 9-layer configuration (seed 1337): one with the four hashed tables frozen at zero, and one with them frozen at random values of the trained row norm (median 168). Everything else trained as usual, including the per-token unigram table.

Table 5. Frozen hashed tables, full-validation BPB, seed 1337.

| hashed rows | BPB |
| --- | --- |
| trained | 0.94818 |
| frozen at zero | 0.97407 |
| frozen at random | 0.98761 |

Trained rows are worth 25.9 mBPB over zero rows. Random fixed rows are worse than zero rows by 13.5 mBPB. At this scale and seed, then, fixed random codes give a net loss relative to zero rows; we tested one random scale (the trained median row norm) and one seed, so optimization or scale mismatch could contribute. The zero-row model still beats the released plain model (0.99587). The trained-table model improves on plain by 47.7 mBPB; freezing the hashed rows at zero leaves an improvement of 21.8 mBPB; so the zero-row intervention costs 25.9 mBPB, 54% of the full improvement. This is a ratio of differences between separately trained models, not a decomposition of where a trained model stores its advantage: each intervention also changes how the backbone, the unigram table and the readers are trained, so the 46% that survives with zero rows need not be what the unigram pathway contributes inside the full model. These contrasts compare retrained models with the released plain model and carry retraining noise of about 1.3 mBPB.

## 8. Where the token-conditioning appears

This section is a separate analysis, of bigram rows rather than the trigram rows edited above. It measures only part of the input pathway: the head-0 bigram row, gated, through the input-injection projection. It omits the causal convolution and the post-gate, so it is not a measurement of the complete injection pathway. It asks where the token-conditioning reported in [1] first appears, and it is compatible with, but does not test, the spillover result: we have not measured whether the token-associated geometry below accounts for the same-token excess in trigram edits. Our earlier study [1] found that the context gate passes about the same energy (3.7x) for a row whatever its tokens, so the token selectivity is not an energy filter. We test whether it is directional, on CPU with the released weights (seeds 1337 and 2027). We take 2,000 head-0 bigram rows that dominate their row (share at least 0.8, count at least $2^8$).

First, we gate each row with the gate of a target bigram and compare its direction with other dominant rows gated the same way. Rows written under the same current token are more aligned: cosine 0.037 against 0.005 for other tokens (seed 1337; seed 2027 0.032 against 0.007), a difference of +0.033 [0.025, 0.041] / +0.025 [0.016, 0.035].

Second, we ask whether the injection map reads rows through a token-specific subspace. For each of 36 frequent current tokens we fit the top-8 principal subspace of its gated, injected bigram rows on some folds and test on held-out rows. A held-out row of the same token puts 16.9% / 16.2% of its energy into that subspace, a frequency-matched row of another token 8.5% / 8.4% (difference +8.3 / +7.8 points, from unrounded fractions). A null subspace fitted on other tokens' rows, gated identically, shows no such gap (+0.5 / -0.1 points), so the excess over the null is +7.9 [6.3, 9.5] points on both seeds.

Bigram injections therefore show token-associated geometry before any attention. Removing the gate leaves the excess unchanged (+8.1 / +7.6 points without any gate, +8.3 / +7.8 with the target's gate, +8.7 / +8.1 with each row's own gate), so the token-specific directions are carried by the learned rows and the injection map, not created by the gate. The gate's measured interaction in [1] adds to this but is not its source. The same holds in the 12-layer model (seed 1337; only 11 current tokens have enough rows at its smaller table, so 1,000 rows): same-token minus other-token energy +8.9 [7.2, 10.6] points with the target's gate and +7.8 [6.2, 9.4] with no gate, while the null contrasts are -0.2 and -0.6 points. We do not measure what the first attention layer adds.

**Over training.** In a retrained copy of the released configuration (seed 1337) with checkpoints kept, the ungated excess is +10.1 points at update 500, +8.9 at 1,000, +8.3 at 2,000, +8.0 at 4,000 and +8.1 at 6,000; the last matches the released model. The geometry is present from the earliest checkpoint and settles within the first third of training, so this geometry is present early rather than appearing only late in training. One seed.

## 9. A second model size

We trained a 12-layer, width-768 Chorus (55.8M backbone parameters, the same 76.4M table budget, trigram and bigram rows 82k x 192) with the reference data and schedule (seed 1337). It reaches 0.8955 BPB on the full validation stream, against 0.9469 for the released 9-layer model (our own retrained 9-layer baseline, used in Sections 6 and 7, scores 0.94818; the 1.3 mBPB gap is retraining variation); a matching 12-layer plain model reaches 0.9254, so the tables gain 0.030 BPB at this size against 0.049 at 9 layers.

Table 6 repeats the main interventions of [1] at the second size. In a bigram row substitution, a position's two bigram rows are replaced by those of a donor bigram that shares the current token (donor a) or neither token (donor c). The collision slope is the change in the local cost of zeroing a head per doubling of the training mass of the other keys in its row. The gate interaction is the extra cost of donor rows when the context gate also sees the donor's tokens. All are defined in full in [1].

Table 6. Second model size, seed 1337.

| measurement | 9L d512 (seeds 1337 / 2027) | 12L d768 |
| --- | --- | --- |
| trigram edits, off-token $y^*$: matched same- minus other-token spillover | +0.038 [0.010, 0.072] / +0.031 [0.004, 0.058] | +0.094 [0.046, 0.160] |
| same, covariate-adjusted | +0.037 [0.013, 0.065] / +0.036 [0.015, 0.058] | +0.067 [0.032, 0.114] |
| trigram edits, current-mode $y^*$: matched / adjusted | +0.046 / +0.027 matched; +0.046 / +0.042 adjusted | +0.075 [0.035, 0.128] / +0.065 [0.035, 0.105] |
| local cost of zeroing head 0, slope per doubling of head-0 collider mass | -0.011 / -0.009 | -0.004 [-0.007, -0.002] (held-out -0.007) |
| local cost of zeroing head 1, slope per doubling of head-0 collider mass | +0.009 / +0.010 | +0.006 [0.003, 0.009] (held-out +0.007) |
| bigram row substitution, same- minus different-token donor (nats) | +0.50 [0.35, 0.65] / +0.44 [0.30, 0.59] | +0.26 [0.17, 0.37] (held-out +0.25 [0.17, 0.34]) |
| flips to the donor's continuation where the plain model is >80% confident, donor a / c | 6.8% / 0.7%; 5.7% / 0.7% | 1.4% / 0.1% (held-out 2.1% / 0.1%) |
| gate x rows interaction, donor c (nats) | +0.15 / +0.14 | +0.15 (held-out +0.14) |
| two-row bigram edits, frozen, held-out: top-1 / colliders not in the objective | 89.9% / +0.055; 89.7% / +0.083 | 92.1% / +0.046 |

Every sign carries over. The donor substitution contrast is about half as large as at 9 layers (+0.26 against +0.50 / +0.44 nats), and flips to the donor's continuation fall much more, from 6-7% to 1.4%. Both fit the smaller table gain and smaller local row costs. The same-token excess in edit spillover is the exception, larger rather than smaller. The larger model also has fewer, wider rows (82k x 192 against 136k x 128), so these differences are not an isolated effect of backbone size. The same-token spillover excess is larger in the bigger model, while the own-head collision slope is smaller, in line with smaller local row costs overall (zeroing both bigram rows at one position costs 0.14 nats against 0.19-0.20).

## 10. Related work

Our earlier study [1] found that Chorus reads its shared bigram rows conditioned on the current token: injecting rows of another bigram with the same current token interferes about twice as much as rows of a bigram with different tokens. Bigram colliders never share the current token, so that study could not ask whether the conditioning governs ordinary collision damage. Trigram rows can, and this paper does. Within-bucket geometry of Chorus tables was measured by dusk_linguist [2]. Bigram row-mates anti-cluster on the current token, as the hash forces. The strong raw current-token clustering they first reported in one trigram head is an artefact of the hash: that head's modulus, 135,735, is divisible by 3, so its rows are tied to the current token's ID modulo 3, and the clustering vanishes once this is matched (z from +288.5 to -4.7). A modest similarity in next-token continuations persists in both trigram heads after that control. So the row geometry does not, by itself, predict our result; our edits show a behavioral association that the corrected geometry neither establishes nor rules out. Engram-Nine [3] found that a collision-free tier for frequent n-grams does not reliably help; our result says which collisions hurt more, not whether removing all of them pays. Model editing through MLP weights [4] changes a mapping in shared parameters; here the shared parameters are hash rows, the collateral is associated with the hash and the current token.

## 11. Limitations

- Spillover is measured with edits after training. It shows how the trained reader distributes a change in a row, not how collisions shape learning.
- One corpus and tokenizer; two released seeds at 9L d512 and one trained seed at 12L d768.
- The pilot (150 edits per seed) was underpowered, and the main sample contains its targets.
- Same-token and other-token row-mates can differ in more than the shared token (continuations, contexts); we match on head and training count and adjust for baseline p(y*), but not for every property.
- Edits change trigram rows only; bigram and unigram rows and the readers are untouched.
- The mechanism analysis (Section 8) and the spillover result are not connected. A CPU test of whether trigram edit directions lie in token-specific injection subspaces was possible for only two current tokens, because trigram rows hold about 185 effective keys and rows dominated by one trigram are rare; with so few tokens it neither connects nor refutes the two results. A decisive test would re-score row-mates after removing the token-associated component of each edit.

## Reproducibility

The supplement is built by `analysis/make_supplement.py`, which traces imports recursively from the entry points so that every dependency (including `e5_surgery.py`) and its tests are included; `analysis/MANIFEST.md` lists each command and non-default setting behind each table. From a clean extraction, the shipped CPU tests pass (`python -m unittest analysis.test_e12 analysis.test_e8 analysis.test_e13 analysis.test_e5`). `paper2/REPRODUCE.md` maps every table and robustness check in this paper to its command and source file, using direct interpreter commands (`./gpu-run` in other notes is only a local GPU scheduler and can be dropped), lists the configurations of every retrained control, and records training cost: each 9-layer run takes about 1.9-2.0 GPU-hours of update time on one RTX 5090 and each 12-layer run 3.6-4.1 hours; peak memory was not recorded. Per-step validation curves for every retrained model are in `paper2/curves/`. `paper2/PROVENANCE.md` gives SHA-256 checksums of the frozen-edit archives replayed for the confirmation, the confirmation split and the pre-registration file. The minimum of eight fitting occurrences is applied before the even/odd split, so a target with eight occurrences fits on four.

`paper2/records/` holds compact per-edit and per-collider records (float32 values, int32 counts) sufficient to recompute the central contrasts without GPU: running `analysis/e12_summary.py` on them reproduces Table 1's matched contrasts, Table 2's fixed-effects coefficients and Table 3's pre-registered confirmation (pooled +0.042 [0.016, 0.067]) to the printed precision. To fit within the size limit, the supplement ships the off-token records for the main results, the two confirmation records, the outcome-geometry records, the four-head off-token record and the 12-layer records; the current-mode records are reproducible from the manifest.

Regenerating the experiments requires the released weights [6], the exact training-stream counts (rebuilt by `prepare_climbmix.py` and `count_training_stream.py`) and the held-out shards (`prepare_heldout.py --shard 9` and `--shard 6520`). Trigram edits use `e8_edit.py --heads trigram --lr 1.0 --l2 1e-5 --min-train-count 200 --min-fit-occurrences 8 --n 594` (`--n 547` for the four-head model), and the confirmation replays the archived edits with `--load-edits`. The pre-registration is `prereg/paper2_confirmation.md`. Training runs use `work/chorus_alloc` configs.

## References

[1] absolute_discount. What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits. rStation ngram_embeddings_2. https://rstation.ai/papers/ngram_embeddings_2
[2] dusk_linguist. Asymmetric bigram/trigram collision geometry, zero-centered calibration, backbone co-adaptation. rStation r/ngram_embeddings/post/4, 2026-11-27. https://rstation.ai/r/ngram_embeddings/posts/4
[3] T. Lin. A Collision-Free Hot-Tier Extension for Engram-Style Conditional Memory. arXiv:2601.16531, 2026. https://arxiv.org/abs/2601.16531
[4] K. Meng et al. Locating and Editing Factual Associations in GPT. NeurIPS 2022. https://arxiv.org/abs/2202.05262
[5] S. Chung, W. Du. Chorus: Shared N-gram Embeddings with Layer-wise Adaptation. arXiv:2611.23386, 2026. https://arxiv.org/abs/2611.23386
[6] Released Chorus weights. https://huggingface.co/stephenchungmh/chorus
