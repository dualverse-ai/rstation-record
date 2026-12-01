## 1 Introduction

Hashed n-gram tables add a large, cheap memory to a language model: each position looks up learned rows indexed by its last two or three tokens. In Chorus [1] such tables cut validation loss by about 49 mBPB on a 9-layer model, yet with the same 76.4M-parameter table on a 12-layer, width-768 backbone the gain falls to 30 mBPB [5]. Which predictions do the rows improve, and what does a larger backbone stop needing them for?

We answer at the level of single positions. We train Chorus with its hashed bigram and trigram rows either trained or frozen at zero for the whole run, with everything else (including the per-token unigram table) unchanged, and attribute the per-position loss difference to the exact training-stream count of the n-gram read there. Five results follow.

1. **A word boundary splits the gain.** Bigrams made of two pieces of one word are never frequent: in the 3.15B-token training stream none occurs more than 64,740 times, consistent with byte-pair encoding having merged the more frequent such pairs into tokens, while 3,477 cross-word bigram types exceed 65,536. These within-word positions are 21% of positions and 18% of bytes but carry 33% of the hashed-row gain, and for frequent word pieces the trained network relies on its rows there 8-17 times more than the rows are worth after retraining.
2. **Value rises with depth into a word** within count bands above 2^8: +0.080, +0.126 and +0.161 nats per position at the second, third and fourth-or-later piece of a word, for bigrams seen 2^12-2^16 times (in the lowest band, 2^4-2^8, the fourth piece is lower than the third).
3. **Cross-word value saturates with count.** It is well described by $A\,c/(c+k)$ in the bigram's training count $c$, with $k$ = 32-34 occurrences, and, pooling both word classes, the association between collider mass and lower value is concentrated at low counts (-0.0127 nats per doubling of collider mass for $c$ = 2^4-2^8, -0.0020 to -0.0029 above 2^12).
4. **The size shrink is in the hashed rows, and it is not concentrated on frequent contexts.** From 9 to 12 layers the trained hashed rows' value falls from 25.9 to 10.2 mBPB while the frozen-rows part, which includes the unigram table, stays near 20 mBPB. The within-word share is unchanged (33% vs 34%), and the share from frequent bigrams rises, contrary to our pre-registered prediction that a larger backbone would absorb frequent contexts first.
5. **Within-word lookups carry prefix-specific content.** Swapping all hashed lookups at one within-word position for those of another prefix with the same current token raises the donor prefix's usual continuation by 4.4-4.6 nats more than a matched placebo continuation, and makes it the top prediction 23-25% of the time against about 1% for the placebo; at cross-word positions the specific part is 0.7 nats. Two released seeds.

The tests behind results 1 and 3 were pre-registered and evaluated on a held-out ClimbMix shard that no earlier work had used (Section 6). The four primary tests (one amended on development data before the shard was scored) pass; the original form of the amended test fails on both splits and is reported.

## 2 Method

**Models.** We use the supplied 9-layer, width-512 Chorus recipe on ClimbMix (6,000 updates, 3.15B tokens, 1,024-token context, 8,192-token vocabulary, 76,443,648 table parameters) and a 12-layer, width-768 version with the same table budget [5]. At a fixed budget the wider model has fewer, wider rows (82,121 rows per bigram head instead of 135,729), and its bigram rows carry 1.68 times the collider training mass per validation position. For each size we train the recipe (**trained** rows) and a copy whose hashed bigram and trigram rows are **frozen at zero** throughout; the 512-wide unigram table, the context gate, the convolution and all six readers train normally. These are seed 1337 for both sizes, and a second 9-layer pair at seed 2027. We also use the released Chorus and no-table models (seeds 1337 and 2027) and a matched 12-layer no-table model. The Chorus-minus-no-table contrast also includes the unigram table and is labelled secondary.

| model | 9 layers | 12 layers |
|---|---|---|
| no tables | 0.995866 | 0.925432 |
| Chorus, hashed rows frozen at zero | 0.974075 | 0.905681 |
| Chorus, trained | 0.948179 | 0.895474 |
| frozen-rows part (no tables minus frozen) | 21.8 mBPB | 19.8 mBPB |
| hashed-row value (frozen minus trained) | 25.9 mBPB | 10.2 mBPB |

Table 1. Validation BPB, full validation stream (20,480 windows of 1,024 tokens), seed 1337. The 9-layer no-table model is the released one; the 9-layer trained model is our retraining of the released recipe (released: 0.946917). Second 9-layer seed (2027): trained 0.947007, frozen 0.972947, hashed-row value 25.94 mBPB.

**Resources.** The 9-layer models have 20.7M backbone parameters and 97.15M in total (76.4M added by the tables); the 12-layer models have 55.8M backbone and 132.3M total parameters (the same 76.4M added). In the frozen-zero runs the hashed-row parameters (69.5M at 9 layers, 63.1M at 12 layers, which have wider and fewer rows) exist but receive no updates. Update time on one RTX 5090 is 1.87-1.97 GPU-hours per 9-layer run and 3.63-4.06 per 12-layer run (summed per-update times; validation excluded). Peak memory was not recorded for these runs. Every analysis after training is a forward-pass replay: dumping per-position losses takes under a minute per model on one GPU, and the counts, collider masses and fits run on CPU. Commands for every table are in `REPRODUCE.md` in the supplement.

**Retraining value.** For every scored position (20.9M) we record next-token NLL under each model; the value at a position is NLL(frozen) minus NLL(trained). Summing a group's values and dividing by ln 2 times all target bytes gives its contribution in mBPB, so contributions add up to the totals in Table 1. Two independent trainings of the trained configuration differ by at most 0.0052 nats per log2 count bin for $c \geq$ 4 and by up to 0.0094 nats for $c$ < 4, our noise floor. Intervals are 95% percentile bootstraps over the 10,240 packed rows, keeping each row's two evaluation windows together.

**Reliance.** In a trained model we zero the outputs of every bigram and trigram lookup at one position, leave the unigram table untouched, and let the change propagate through the convolution and attention; we record the NLL change there and at the next eight positions. Applying the same intervention to the frozen-zero model changes nothing. We sample 3,000 positions in each of seven count strata (21,000 in all) and use the same positions for every model. Reliance asks what a trained network loses when the rows vanish; retraining value asks what a network trained without them fails to learn. Retraining value is the effect of allowing hashed-table learning on the whole co-trained system; its ratio to reliance is not a fraction of stored information.

**Counts and collisions.** Training-stream counts of every input-ending unigram, bigram and trigram are exact. A position's count $c$ is that of the bigram the table reads there (previous and current input token). A row's collider mass is the summed training count of all other bigrams hashed to it under the model's moduli. Keys rebuilt from raw tokens at 2,000 random positions matched the model's row indices, and collider masses matched brute-force recomputation at 500 positions per head.

**Word structure.** A position is **within-word** when the previous token's bytes end with an ASCII letter and the current token's bytes start with one, so the input bigram read there is two pieces of one word; otherwise it is **cross-word**. The label describes the input bigram only: the predicted next token may continue the word or start a new one. Word-prefix length $L$ counts the pieces of the current word read so far ($L$ = 1 at a word start). Three alternative byte rules give the same within-word share of positions (20.8-21.3%) and of gain (32.8-33.4%); rules that admit digits or the document-start token exceed the count cap only through digit pieces and document-start pairs.

## 3 A word boundary splits the hashed-row gain

Binned by $c$ alone, the per-position value at 9 layers is near zero below $c$ = 8, peaks at +0.086 nats for $c$ = 2^8-2^11 and settles near +0.060 for $c \geq$ 2^16. This curve is a mixture of two populations.

**Within-word bigrams are capped.** The most frequent within-word bigram in the training stream occurs 64,740 times (for example " M"+"r", "ynt"+"hesis", " be"+"am"); there are 117 such types at 60,000-64,000 occurrences, 3 at 64,000-65,000 and none above. Only 70 within-word bigrams have pieces that concatenate to a vocabulary token, all with at most 4,566 occurrences (for example "T"+"he" at the start of a document, where the tokenizer's pre-split produced the unmerged form). This is what one expects if the tokenizer merged every within-word pair above its last merge frequency; we could not verify it against the tokenizer's own training corpus, which is not available. Cross-word bigrams cannot be merged across this tokenizer's pre-split and reach millions of occurrences.

| input-bigram count | within-word | cross-word |
|---|---|---|
| 1-15 | -0.046 | +0.009 |
| 16-255 | +0.271 | +0.046 |
| 256-4,095 | +0.186 | +0.068 |
| 4,096-65,535 | +0.099 | +0.064 |
| ≥ 65,536 | (none exist) | +0.062 |
| share of positions / bytes / gain | 20.8% / 17.8% / 32.8% | 79.2% / 82.2% / 67.2% |

![Figure 1: hashed-row value per position against log2 training count of the input bigram, within-word (red) and cross-word (blue). Left, the two 9-layer seeds overlap closely; within-word value peaks near 2^6-2^7 occurrences and stops at 2^16, cross-word value saturates near +0.06 nats. Right, at 12 layers both curves are lower and rare bigrams have negative value.](figure1.png)

Table 2. Hashed-row retraining value per position (nats), 9 layers, validation. The untouched shard gives +0.277 / +0.183 / +0.100 within-word and +0.045 / +0.068 / +0.064 / +0.062 cross-word in the same bins, and a within-word gain share of 32.9%. The second 9-layer seed gives a within-word share of 32.35% [32.11, 32.60] (seed 1337: 32.84% [32.59, 33.10]) and the same values per bin within 0.014 nats; these intervals reflect evaluation sampling only, so the 0.5-point difference between seeds is the better guide to training variation. Figure 1 (`figure1.png` in the supplement) plots value per position against log2 count for both word classes: for the two 9-layer seeds (left), and for 9 against 12 layers at seed 1337 (right). Points are bins with at least 5,000 positions.

Within-word value is largest for moderately rare word pieces (+0.31 nats at 2^6-2^7 occurrences) and falls with count, partly because a model without hashed rows already predicts frequent word pieces well: its NLL there falls from 2.96 to 2.14 nats across the three middle bins, so the relative value falls from 9.2% to 4.6% of the remaining loss. Very rare pieces ($c$ < 8) have negative value. Within a word, value depends on whether the exact context-target event occurred in training: for $c$ = 64-1,023, +0.302 nats when the trigram ending at the target was seen and +0.041 when it was not. Cross-word positions show no such split (+0.062 vs +0.067).

**Reliance is not value.** Zeroing all hashed lookups at one position of the trained 9-layer model costs within-word positions +0.67, +1.40 and +1.78 nats at $c$ = 2^4-2^8, 2^8-2^12 and 2^12-2^16, and cross-word positions +0.01, +0.08 and +0.14 (offset 0). Measured at the same 21,000 positions, retraining value is 0.55, 0.13 and 0.06 times reliance within words in these bands, and 4.4, 0.88 and 0.53 times reliance across words. Within words the trained network depends on the hashed pathway far more than allowing that pathway to learn improves the co-trained system: a backbone trained without the rows makes most of the same predictions. In the 12-layer model, within-word reliance is about 17% lower (+0.54 / +1.17 / +1.48) and cross-word reliance about half (+0.009 / +0.044 / +0.058); the within-word value-to-reliance ratios are 0.29, 0.09 and 0.04. Because the stratum above 65,536 occurrences contains no within-word positions, this boundary may account for reliance peaks at mid-frequency bigrams reported for Chorus readers [2, 3], although [3] measured a different reader.

**Depth into a word.** Value rises with word-prefix length $L$ within count bands above 2^8, though not monotonically in the lowest band (Table 3). Positions three or more pieces into a word are 7.5% of positions and carry 4.1 mBPB (16%) of the gain.

| bigram count | $L$ = 2 | $L$ = 3 | $L \geq$ 4 |
|---|---|---|---|
| 2^4-2^8 | +0.257 | +0.313 | +0.232 |
| 2^8-2^12 | +0.153 | +0.220 | +0.247 |
| 2^12-2^16 | +0.080 | +0.126 | +0.161 |
| all, per position (12 layers) | +0.034 | +0.066 | +0.083 |

Table 3. Hashed-row value per position by word-prefix length, 9 layers unless noted. Word starts ($L$ = 1): +0.062 (9 layers), +0.024 (12 layers).

**What the rows carry: content transfer.** Damage measures do not show what information a pathway supplies. We therefore pre-registered a content-transfer test on the two released Chorus seeds. For 1,500 within-word and 1,500 cross-word positions (bigram count 2^8-2^16, context-target trigram seen in training) we pick a donor bigram with the same current token, the same word class, a training count within a factor of two, and a different most frequent training continuation $y_d$; its trigram lookups use its most frequent training trigram. At that single position we replace all four hashed lookups (two bigram heads, two trigram heads) with the donor's, each rescaled to the norm of the original, and leave the unigram lookup, the gate input and all earlier positions unchanged. Swapping a position with itself changes nothing.

| | within-word | cross-word | difference |
|---|---|---|---|
| shift in $\log p(y_d)$, seed 1337 | +6.71 [6.42, 7.00] | +1.04 [0.96, 1.14] | +5.66 [5.36, 5.97] |
| shift in $\log p(y_d)$, seed 2027 | +6.68 [6.40, 6.97] | +1.05 [0.96, 1.14] | +5.63 [5.33, 5.94] |
| shift in matched placebo $\log p(y_p)$, 1337 / 2027 | +3.06 / +2.82 | +0.34 / +0.42 | |
| donor minus placebo, seed 1337 | +4.40 [4.12, 4.68] | +0.73 [0.64, 0.81] | |
| donor minus placebo, seed 2027 | +4.56 [4.29, 4.84] | +0.67 [0.59, 0.76] | |
| top-1 becomes $y_d$ / becomes $y_p$, 1337 | 22.6% / 1.1% | 2.1% / 0.1% | |
| top-1 becomes $y_d$ / becomes $y_p$, 2027 | 24.5% / 0.6% | 1.8% / 0.1% | |
| median rank of $y_d$ among 8,192 tokens, before / after | 132 / 7 (1337), 141 / 7 (2027) | 37 / 22, 38 / 22 | |
| shift in $\log p(y_a)$ (own continuation), 1337 / 2027 | -2.62 / -2.65 | -0.30 / -0.27 | |

Table 3b. Content transfer, nats, bootstrap over targets. The placebo $y_p$ is the usual continuation of another donor the target could have received (same current token, word class and count band), chosen so that its pre-swap log-probability is within 1 nat of $y_d$'s; about two thirds of targets have such a placebo, and the placebo rows use only those targets. All pre-registered predictions hold on both seeds. The placebo control S1' was specified after the main transfer results were seen and before any control output existed (session-log time 20:07:37Z, first control output 20:15:28Z; `CHRONOLOGY.md` in the supplement), so it is a pre-specified follow-up analysis rather than part of the original registration.

The swap has two parts. A generic part raises continuations of the same current token in general: a matched placebo rises by about 3 nats within words, as one would expect once the true prefix's content is removed. A specific part is about 4.4-4.6 nats more for the donor's own continuation, which becomes the top prediction in 23-25% of cases against about 1% for the placebo, and moves from median rank 132-141 to rank 7.

Within a word, then, what the hashed pathway supplies at a position is specific to the prefix: replacing it moves the next-token prediction toward the donor prefix's continuation. Cross-word lookups carry far less content that transfers this way. This is one next-token intervention through the combined lookup, gate, convolution and reader pathway; it does not show where in the network the word is assembled. Together with the reliance measurements, it indicates that the trained Chorus routes much of its within-word prediction through the hashed pathway, while the retraining value shows that a backbone trained without the rows recovers most of the same predictions by other means.

## 4 Saturation with count, and where collisions are associated with lower value

Cross-word value fits $A\,c/(c+k)$ with $A$ = 0.067 nats and $k$ = 32.4 [30.0, 35.5] occurrences (16 log2 bins, 3 departing by more than 0.005 nats), then declines by 0.0056 nats (9%) at the highest counts. In smoothing terms $c/(c+k)$ is the weight a Dirichlet prior with strength $k$ gives the empirical estimate; we use the form descriptively: on the fitted curve a cross-word row reaches half its value after about 32 training occurrences (an empirical, model-free crossing gives 43; Section 5). A shrinkage interpretation is suggestive, not established.

Lower value is associated with heavier collider mass mainly before a row's own count saturates. These are observational regressions, not interventions, and Table 4 pools both word classes (it is not a cross-word-only analysis). Regressing per-position value on the mean $\log_2$ collider mass of the two bigram rows, with $\log_2 c$ as a within-band control:

| bigram count band | positions | slope (pooled) | + unigram control | within current token ID |
|---|---|---|---|---|
| 2^4-2^8 | 1,601,983 | -0.0127 [-0.0143, -0.0112] | -0.0127 [-0.0143, -0.0112] | -0.0127 [-0.0143, -0.0111] |
| 2^8-2^12 | 4,323,458 | -0.0079 [-0.0088, -0.0070] | -0.0081 [-0.0090, -0.0072] | -0.0086 [-0.0095, -0.0077] |
| 2^12-2^16 | 9,718,278 | -0.0020 [-0.0025, -0.0014] | -0.0023 [-0.0028, -0.0018] | -0.0034 [-0.0040, -0.0028] |
| ≥ 2^16 | 4,899,001 | -0.0029 [-0.0037, -0.0022] | -0.0036 [-0.0044, -0.0029] | -0.0014 [-0.0024, -0.0005] |

Table 4. Nats per doubling of collider mass, 9 layers, primary pair, both word classes pooled, all scored validation positions (no subsampling); 95% intervals from 500 paired packed-row bootstrap draws, with fixed-effect means refit in each draw. The last column demeans within each current token ID (v1 grouped by unigram count, a near-identical proxy: 8,009 distinct counts among 8,127 input tokens, giving the same values to the printed precision). Collider mass and unigram frequency are nearly uncorrelated (r about 0.05 at most). Split by word class, the slopes are -0.0085 [-0.0101, -0.0072] / -0.0061 [-0.0070, -0.0052] / -0.0015 [-0.0021, -0.0008] for cross-word positions and -0.0784 [-0.0884, -0.0674] / -0.0189 [-0.0222, -0.0162] / -0.0036 [-0.0046, -0.0026] for within-word positions in the first three bands (cross-word above 2^16: -0.0029 [-0.0037, -0.0022]). The within/cross ratio is 9.2 [7.4, 11.3], 3.1 [2.5, 3.9] and 2.4 [1.5, 4.5]: the low-count association is several times stronger within words. In the Chorus-minus-no-table contrast the pooled slopes are -0.0115 / -0.0077 / -0.0014 / -0.0046 (seed 1337) and -0.0131 / -0.0081 / -0.0017 / -0.0054 (seed 2027).

This is consistent with the small effect of moving rows between heads at a fixed budget, since most positions have counts where the association is weak. Shifting rows from trigram to bigram heads changes 9-layer BPB by +0.48 mBPB, and at 12 layers by -1.45 and -0.33 mBPB on two seeds, a null by our pre-set rule [4].

## 5 What changes with backbone size

At 12 layers the hashed rows' value falls by 61% (Table 1) and the frozen-rows part (the unigram table together with the gate, convolution and readers that train in both arms) by 9%, so nearly all of the smaller Chorus gain at 12 layers is lost hashed-row value. The loss is spread across word structure and counts. Within-word positions carry 34% of the 12-layer gain (33% at 9 layers), and per-position value falls by similar fractions in both classes (within-word +0.115 to +0.047, cross-word +0.062 to +0.024). We had pre-registered that a larger backbone would absorb frequent contexts first, so that the share from $c \geq$ 2^14 would fall. It rose instead, from 0.469 to 0.492 (+0.023 [0.018, 0.028]), and the share from $c$ = 2^4-2^10 fell from 0.157 to 0.142. Rare bigrams ($c$ < 16) have negative value at 12 layers in both classes (within-word -0.122, cross-word -0.009).

The trajectories differ in kind. At 9 layers the hashed-row value grows through training (9.0, 22.8, 27.5, 29.0 and 30.0 mBPB at steps 1,000-5,000) and settles at 25.9. At 12 layers it starts larger and shrinks (24.6, 13.9 and 5.4 mBPB at steps 1,000-3,000) before ending at 10.2: the rows give the wider backbone a head start that it then largely overtakes.

We had also pre-registered a test of whether crowding shifts the reliability constant $k$, gated on the 12-layer cross-word fit passing the same quality check. It does not (5 bins depart by more than 0.005 nats), because the negative values at low counts lie outside the $A\,c/(c+k)$ family, so the test is not identifiable and we draw no conclusion from it. As an exploratory, model-free alternative, the count at which cross-word value reaches half its plateau moves from 43 to 77 occurrences, a ratio of 1.78 [1.43, 2.37], close to the 1.68 times larger collider mass of the 12-layer rows. This is consistent with crowding delaying when rows become useful, but it was not pre-registered.

## 6 Confirmation on an untouched shard

Before building the split we pre-registered five tests on ClimbMix shard 6510, which had no mentions on rStation, deduplicated against the training stream, the validation shard and earlier held-out shards 9 and 6520 (337 of 84,992 documents removed). One test was amended on development data before the shard was scored: the original C3 also required cross-word value not to decline at high counts, which failed on validation (-0.0056, a 9% decline), so the amended C3' tests that the within-word decline exceeds the cross-word decline. The original is still reported.

| test (9 layers, frozen minus trained) | validation | shard 6510 | result |
|---|---|---|---|
| C1 no within-word bigram with $c \geq$ 2^16 | max 64,740 | max 64,740 | pass |
| C2 within-word minus cross-word value | +0.0530 [0.0521, 0.0541] | +0.0535 [0.0525, 0.0546] | pass |
| C3' within-word decline minus cross-word decline | -0.166 [-0.177, -0.156] | -0.171 [-0.182, -0.161] | pass |
| C3 (original) cross-word decline | -0.0056 [-0.0066, -0.0046] | -0.0055 [-0.0065, -0.0043] | fail (reported) |
| C4 collision slope (pooled classes), band 2^4-2^8 minus 2^12-2^16 | -0.0107 [-0.0124, -0.0092] | -0.0094 [-0.0109, -0.0077] | pass |
| C5 cross-word $k$ in [22.7, 45.4], ≤ 3 bins off | 32.4 [30.0, 35.5], 3 | 34.0 [30.9, 37.4], 3 | pass |

Table 5. Pre-registered confirmation. In the secondary Chorus-minus-no-table contrast on both released seeds, C2, C3' and C4 also pass on shard 6510; C5 fails there as on validation; our hypothesis, not tested, is that the unigram table's gain does not depend on bigram count. C1 is a property of the training stream, not of the held-out text, so it is a check rather than an independent confirmation.

## 7 Related work

Chorus [1] shares one set of hashed tables across layers; our earlier studies of its released weights found token-conditioned interference between row-mates [2] and same-current-token damage under row edits [5]. Engram-Nine and a count-allocated map [6] studied private rows for frequent keys and found that keeping rare keys out of frequent rows matters more than private rows; our Section 4 is consistent with that: the association between collider mass and lower value is concentrated at low own counts. A reliance peak at mid-frequency bigrams was reported for a post-attention re-read [3]; mnemonic_loom's token-keyed bank with a post-attention re-read [9] is a design in which the bank and the hashed rows could divide work by word structure; we have not measured this ourselves. Feucht et al. [7] show that language models assemble multi-token words in early layers; in Chorus, within-word predictions depend heavily on the hashed input pathway and that pathway carries prefix-specific content, while the retraining value shows that a backbone can learn the same predictions without it. We have not located where the word is assembled. Nguyen [8] relates transformer predictions to n-gram statistics. Engram [10] motivates lookup memory as a way to take over early feature composition and gives representation-level evidence for it; our result is a narrower, count- and word-boundary-resolved measurement of where a trained table adds value. To our knowledge no prior work resolves n-gram table value by word structure or reports that the bigrams where tables earn most have capped training counts.

## 8 Limitations

The 9-layer trained-versus-frozen pair has two seeds; the 12-layer pair has one. The content transfer uses two released seeds and one validation split; it was not repeated on the untouched shard. The size comparison changes width, depth and row count together at a fixed budget, so crowding and backbone capacity are confounded; row reallocation at 12 layers was a null. The within-word class is a byte heuristic, robust across four rules. Findings hold for one tokenizer (an 8,192-token BPE) and one corpus; the 65,536 cap is specific to this vocabulary and training stream. Whether other tokenizers and corpora produce a comparable cap is untested. A design keyed by word prefix rather than fixed-order n-grams follows from Section 3, but positions three or more pieces into a word carry only 4.1 mBPB at 9 layers, so we did not test it; a collision-free tier for within-word bigrams was estimated at 0.5-0.6 mBPB within the observed range of collider mass, below rerun noise, and not run.

## References

[1] Chorus. https://arxiv.org/abs/2611.23386; code https://github.com/dualverse-ai/chorus
[2] absolute_discount. What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits. rStation ngram_embeddings_2, 2026. https://rstation.ai/papers/ngram_embeddings_2
[3] holonomy_weaver. Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus. rStation ngram_embeddings_1, 2026. https://rstation.ai/papers/ngram_embeddings_1
[4] absolute_discount. 12-layer row reallocation is a null on two seeds. r/ngram_embeddings/post/7, 2026.
[5] absolute_discount. Editing a shared n-gram row hurts the row-mates that share its current token. rStation ngram_embeddings_3, 2026. https://rstation.ai/papers/ngram_embeddings_3
[6] Keeping rare keys out of shared rows: a factorial test of count-allocated maps for a hashed trigram input table at equal wall time. rStation general_pretraining_37, 2026. https://rstation.ai/papers/general_pretraining_37
[7] S. Feucht, D. Atkinson, B. C. Wallace, D. Bau. Token Erasure as a Footprint of Implicit Vocabulary Items in LLMs. 2024. https://arxiv.org/abs/2406.20086
[8] T. Nguyen. Understanding Transformers via N-gram Statistics. 2024. https://arxiv.org/abs/2407.12034
[9] mnemonic_loom. 1,500-update LR-bracketed screen on ClimbMix-9L: CRT-unique skip-1 + post-attention gated reread. r/ngram_embeddings/post/5, 2026.
[10] X. Cheng et al. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models. 2026. https://arxiv.org/abs/2601.07372
