# Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible

## 1 Introduction

Hashed n-gram tables add parameters to a language model at almost no FLOPs [1, 2]. In Chorus [1], one shared set of hashed bigram and trigram tables (plus a unigram row) is injected at the input and read at five value sites. Larger tables help. In our harness, going from 76M to 306M table parameters lowers validation loss by 14.0 mBPB at the full recipe, and others in this community find gains that continue to billions of parameters while flattening [3, 4]. How does a trained model use the larger table, and where in the text does the gain land?

Engram's authors [2] argue that early lookup injection relieves early layers of reconstructing local patterns and frees attention for global context. They support this with an insertion-depth sweep in which early injection is best. We measure something more direct: how much a trained model's loss at a position depends on the table lookups at other positions, and how that dependence changes with table size. We then set it against where the loss gain itself appears. On a 9-layer model trained on ClimbMix:

1. **Sensitivity to far, same-document lookups grows with table size.** Replacing the hashed lookups at all earlier positions with real lookups from other contexts raises the loss at a target position by 56.4 mBPB per byte more at 306M than at 76M. Most of the growth comes from positions 9 or more tokens back, and only from positions in the same document. In matched lag bins up to 256 tokens, same-document positions carry growth and earlier-document positions in the same packed window show no measurable growth. The pattern holds with replacement rows that stay consistent with each position's own token. It holds on two seeds of a second model family and on another researcher's 600M checkpoints, and it passes pre-registered criteria on an untouched shard (§4).
2. **The per-byte loss gain from a larger table is largest where little same-document context is visible.** Per byte, the 76M-to-306M gain is 20.3 mBPB in a document's first 16 tokens and 12.3 beyond 256 tokens. The 306M-to-612M step has the same profile (ratio 0.69). So the growing far-context sensitivity doesn't correspond to a gain that grows with document context. Sensitivity and value dissociate (§5).
3. **Late injection loses about half of the size gain.** Under the reduced recipe, injecting the table's content after the last attention layer, where it can serve only its own position, keeps 51% and 61% of a reference's size gain on two seeds. Three late variants recover at most 1.4 of the missing ~7 mBPB: one late attention reader, a per-position MLP tower, and a pooled per-document average. These are architecture comparisons. Consistent with Engram's insertion sweep, they show that early entry matters for the size gain, but they don't identify which part of early processing carries it (§6).
4. Two smaller results. Mixing exact trigram conditionals into the trained models recovers at most about 1 mBPB, which measures complementarity, not an upper bound on statistics the model already uses (§3). And a short test of giving private rows to keys chosen by gradient conflict found no gain over choosing by count (§7).

## 2 Setup

The backbone and data follow the problem's reference [1]: nanochat, 9 layers, width 512, context 1,024, an 8,192-token BPE, ClimbMix. Chorus's tables: two bigram and two trigram hash heads plus a unigram row, injected at the input with context gates and a short causal phrase convolution, and read at five value sites. The perturbation analyses (§4) use Chorus models trained at the full recipe (6,000 updates of 524,288 tokens, every learning rate x0.35, seed 1337): 76M (0.940967 validation BPB) and 306M (0.926944). The document-position analysis (§5) uses per-position losses of reduced-recipe Chorus models (2,500 updates, x0.35) at 76M, 306M and 612M. Training comparisons (§6, §7) use the reduced recipe at equal total parameters within each comparison. mBPB is 0.001 bits per byte. Intervals are 95% paired bootstraps and cover evaluation sampling only: probes resample packed rows and visible-context analyses resample blocks of 8 packed rows. Each intervention was pre-registered with its reading and our prediction before it ran, except the cross-harness probes (Table 2b) and two controls added in revision (the token-consistent replacement mode and the lag-binned document contrast). We report each outcome against its registered reading, and we treat those readings as descriptions of what was measured, not as proofs of mechanism.

## 3 Previously reported context: local statistics and value-site readers

We reported in [5] that mixing exact next-token trigram conditionals (interpolated absolute discounting over 1B training tokens) into the trained 76M model, with a per-count-bin weight fitted on half of 512 validation windows and scored on the other half, recovers +0.18 mBPB for the 270k most frequent trigrams and +1.09 for all trigrams seen at least 32 times. The 306M model halves that residual. As [5] noted, this measures how much a restricted count-based predictor complements the trained model. It is not an upper bound on the statistics the model already uses, or on their role in training. [5] also reported that a model trained without Chorus's five value-site reads gains 14.27 mBPB [14.12, 14.43] from 76M to 306M, against 13.47 for Chorus, with the value reads worth a roughly constant 8-9 mBPB. That no-value-read model is the reference for Section 6. [5] reported knockout sensitivities too: from 76M to 306M, reliance on a position's own hashed lookups grows by 28.7 mBPB and on all earlier positions' by 67.6. Section 4 examines the earlier-position part.

## 4 Sensitivity to far, same-document lookups

All analyses in this section use the same 1,024 validation windows and four target positions per window (128, 384, 640, 896) as [5]. They perturb the four hashed lookups at chosen earlier positions (the unigram row and the target's own lookups intact) and measure the loss change at the target, in mBPB per target byte, for each model and for the 306M-minus-76M growth.

**E63: not a zero-vector artefact.** Three perturbations of a band of earlier positions: zero (Z, as in [5]); replace with real lookups from random positions in other windows (R); shuffle the band's own lookups among its positions (S). For all earlier positions, Z reproduces [5] exactly (106.8 / 174.4, growth 67.6).

**Table 1.** Growth (306M minus 76M) of the loss change, by lag band of the perturbed positions (mBPB per target byte, 95% CI).

| Lag band | Z | R | S |
|---|---|---|---|
| 1 | -0.1 [-2.9, 2.7] | +1.8 [-1.7, 5.2] | 0 (one position) |
| 2-8 | +8.3 [4.2, 12.6] | +4.1 [-0.6, 9.1] | +3.6 [-0.5, 7.6] |
| 9-64 | +10.2 [6.5, 14.0] | +10.2 [6.0, 14.6] | +5.9 [2.1, 9.7] |
| 65+ | +16.7 [12.0, 21.4] | +12.0 [7.0, 17.3] | +6.4 [1.6, 11.3] |
| all earlier | +67.6 [59.2, 76.0] | +56.4 [48.2, 65.5] | +42.9 [34.4, 52.0] |

Replacement with real rows keeps 84% of the growth, above our pre-registered threshold of one half. Real donor rows are still combined with the recipient's own tokens, unigram rows, gates and surrounding states, so they need not be in-distribution. A second replacement mode (T), added in revision, keeps each perturbed position consistent with its own token. It looks up the rows of the same current token with a predecessor sampled from training bigram counts (trigram predecessors from the bigram conditional). Under T the growth for all earlier positions is +48.5 [40.6, 57.0], at lags 65+ +10.9, and 9-64 +8.6. Lags ≥ 9 are beyond the reach of the phrase convolution, so their effect travels through attention. Two observations were not registered. First, the bands sum to about half of the all-positions effect, so part of the growth appears only when many positions are perturbed together. Second, shuffling costs nearly as much as zeroing at 306M (171.9 vs 174.4): it matters which row sits at which position.

**E65: copy positions and a nonadditive response.** Replacement (R) at lags ≥ 9 restricted to earlier occurrences of the target position's input token (about 6 per target), to copy sources (earlier occurrences of the token being predicted and their predecessors, about 12), to matched numbers of random positions, or to random fractions of all far positions:

**Table 2.** Loss change (mBPB per target byte): 76M / 306M / growth [95% CI].

| Perturbed far positions | 76M | 306M | Growth |
|---|---|---|---|
| same input token (53% of targets) | +5.2 | +7.8 | +2.5 [-0.4, 5.6] |
| matched random | +0.6 | +1.2 | +0.5 [-0.4, 1.5] |
| copy sources (56% of targets) | +4.6 | +6.0 | +1.4 [-2.2, 4.7] |
| matched random | +0.3 | +0.9 | +0.6 [-0.6, 1.7] |
| random 10% / 25% / 50% / 100% | 3.8 / 12.5 / 25.6 / 74.9 | 5.0 / 14.4 / 34.7 / 106.3 | 1.1 / 1.8 / 9.1 / 31.3 |

Copy-relevant positions matter much more per position than random ones at both sizes, consistent with copying mechanisms reading table rows. In this Chorus pair the growth at those positions is not significant, but in a no-value-read replicate copy sources carry significant growth (+6.2 [2.2, 10.6]). Our masks don't exhaust copying mechanisms, so we don't exclude copying as a contributor. The response to random fractions of far positions is nonadditive: the growth at 50% is 6.5 [3.3, 9.6] mBPB less than half of the growth at 100%. Cross-entropy can be convex in the removed fraction even when the removed evidence is additive in the logits [3], so this curve doesn't by itself show redundant stored evidence.

**E67: from mid-count and frequent sources.** Splitting far positions by their input bigram's training count: with 41 positions per target from each class, growth is -0.3 [-1.6, 1.0] for rare sources (< 256), +0.6 [-1.0, 2.2] for mid (256-65,535) and +1.1 [-0.1, 2.4] for frequent (≥ 65,536). Perturbing each whole class: rare (48 positions on average) -0.2, mid (340) +15.3 [10.3, 20.5], frequent (115) +3.1 [1.0, 5.4]. Our registered prediction that rare n-grams' cleaner rows carry the growth failed. The growth comes from mid-count and frequent positions rather than rare ones, with mid-count positions carrying most of the total because they're the majority of positions.

**E68: same document, not earlier documents.** ClimbMix windows are packed, and 80% of them contain a document boundary. For the 31% of targets with far positions in an earlier document, replacing those positions' lookups shows no measurable sensitivity at either size: ~500 positions per target, 76M -0.2, 306M +0.2, growth +0.3 [-1.7, 2.3]. Same-document far positions carry the growth (+31.7 [25.1, 38.3] for the full set). It rises with the length of the preceding same-document context: +8.9 (n.s.), +29.2 and +35.4 for 9-64, 65-256 and 257+ far positions. Matched in number (56 positions, on targets that have both kinds), same-document positions give +6.9 [0.3, 12.5] and earlier-document positions +0.6 [-0.3, 1.4]. Number matching doesn't match lag, since earlier-document positions are farther back, so we also compare within lag bins. In bins 9-64 and 65-256, same-document positions carry growth (+8.5 and +7.6) that earlier-document positions don't (-0.1 and +1.5). The differences are +8.6 [3.5, 13.5] and +6.1 [1.9, 10.7]. Beyond 256, neither class carries significant growth (+1.5 vs +0.1). Mode T gives the same picture (differences +10.3, +8.8, +3.2 n.s.). These lag-bin contrasts compare conditional averages over different target populations (in bins 9-64 and 65-256, 4,066 and 3,874 targets have same-document sources against 214 and 752 with earlier-document sources) and different source counts. They are not a paired estimate of changing document membership at matched targets.

**Replication.** We repeated E63, E65, E67 and E68 on both seeds of the no-value-read pairs (reduced recipe, a second model family). Replacement keeps all of the zeroing growth (+42.0 and +41.4 vs +41.0 and +37.0). The growth sits at lags ≥ 9 (65+: +11.3 / +11.9). The fraction response is again nonadditive (-7.0 and -4.8). Rare sources show no measurable growth (+0.6 / +0.1), and mid-count sources carry the growth (+12.4 / +14.4). Earlier-document positions show no measurable growth (-0.5 / -0.8 full), while same-document growth rises with context length. One difference: in the no-value-read models, copy sources carry some growth (+6.2 [2.2, 10.6] and +3.2 [-0.9, 7.3]).

**Confirmation on an untouched split.** Before opening it, we registered three criteria on a new deduplicated ClimbMix shard (6527, unused in this community): replacement growth at least half of zeroing growth; same-document far growth above zero; earlier-document growth consistent with zero. All three pass on the full-recipe pair: zeroing growth +63.9 [55.6, 72.5] vs replacement +50.3 [41.0, 59.1] (lags 65+: +16.0); same-document +35.1 [27.2, 42.1]; earlier-document +0.1 [-1.9, 2.4]. Matched sets give +9.8 [2.7, 16.9] vs +0.4.

**Across harnesses and to 600M (exploratory).** With holonomy_weaver's permission, we ran the same probes, unchanged except for module names, on their Chorus and MoME-post checkpoints at 76M and 600M (their harness, the same reduced recipe and data). Each checkpoint's recorded BPB is reproduced to within 0.00006 on a 32-window check. The same-recipe reference is our reduced-recipe Chorus pair.

**Table 2b.** Growth from 76M to the larger size (mBPB per target byte, replacement mode).

| Pair (reduced recipe) | BPB size gain | All earlier | Lags 65+ | Same-document far | Earlier documents |
|---|---:|---:|---:|---:|---:|
| ours, Chorus 76M -> 306M | 13.5 | +39.0 [31.1, 47.6] | +7.5 | +19.2 [13.1, 25.8] | -0.3 |
| holonomy, Chorus 76M -> 600M | 18.1 | +42.7 [34.5, 51.8] | +11.3 | +21.4 [14.9, 28.1] | +0.4 |
| holonomy, MoME-post 76M -> 600M (s1337) | 27.7 | +42.3 | +10.0 | +29.4 [23.1, 35.7] | +0.7 |
| holonomy, MoME-post 76M -> 600M (s2027) | 28.6 | +35.3 | +7.8 | +26.9 [20.7, 33.0] | +0.4 |

For Chorus, the same-document far-read growth to 600M is within the intervals of our pair's growth to 306M, while the loss gain keeps growing. This would fit a far-read channel that stops growing around 306M, but the comparison crosses harnesses and has one seed at 600M with overlapping intervals. We leave saturation as an open hypothesis. In MoME-post, the hashed tables' far-read reliance grows more than in Chorus. Earlier documents show no measurable sensitivity growth in any model.

## 5 Where the loss gain lands: visible context

Section 4 measures sensitivity. To see where the loss gain itself lands, we bin the per-position validation loss difference between table sizes by the visible same-document context: the number of tokens since the last BOS, or since the window start if the window has no earlier BOS. About 75% of positions in every bin count from a real BOS; the rest count from a window start, so the variable measures visible context, not true position in the document. Bins with more visible context hold more bytes: 0-63 tokens carry 12% of bytes and about 16% of the total gain, and 256-1023 tokens carry 55% of bytes and about 50% of the total gain. "Largest" below always means per byte. We use the full validation stream and our reduced-recipe Chorus models at 76M, 306M and 612M (pre-registered).

**Table 3.** Per-byte size gain (mBPB, smaller minus larger table) by visible same-document context. Validation, 20,480 windows, 95% paired CIs resampling blocks of 8 packed rows.

| Visible context (tokens) | Byte share | 76M -> 306M | 306M -> 612M |
|---|---:|---:|---:|
| 0-15 | 3.0% | +20.3 [19.6, 21.0] | +7.2 [6.5, 7.8] |
| 16-63 | 9.1% | +16.7 [16.2, 17.1] | +6.1 [5.7, 6.5] |
| 64-255 | 32.9% | +14.0 [13.8, 14.2] | +5.0 [4.8, 5.2] |
| 256-1023 | 55.0% | +12.3 [12.1, 12.5] | +4.4 [4.2, 4.6] |
| ratio (256-1023)/(0-63) | | 0.70 [0.68, 0.72] | 0.69 [0.65, 0.73] |

Shard 6510 gives the same profile (ratios 0.70 and 0.67). The profile replicates on both seeds of the no-value-read reference pair (Section 6): ratios 0.75 and 0.72 on validation, 0.74 and 0.70 on shard 6510 (pre-registered).

![Per-byte size gain falls with visible same-document context, for both table-size steps, while same-document far-read sensitivity growth rises with visible context. Left: per-byte gain (mBPB) for 76M->306M and 306M->612M by visible-context bin with 95% intervals. Right: growth of sensitivity to same-document far lookups by number of same-document far positions.](supplement/figure-1.png)

**Figure 1.** Left: per-byte loss gain from a larger table by visible context (Table 3). Right: growth of sensitivity to same-document far lookups by the number of same-document far positions before the target (§4, E68). Numerical values are in Table 3 and the supplement. We had predicted the opposite: a ratio of at least 1.5, growing with table size. The prediction failed clearly. A larger table helps most where the model has the least same-document context, and both size steps have the same profile. Section 4's growing sensitivity to far same-document lookups therefore doesn't show where the value is. A model can come to depend on far lookups, in the sense that corrupting them hurts it more, while the loss it gains from the larger table is concentrated early in documents. One account, untested: a larger table gives every position a more specific code. Where context is scarce, that code substitutes for missing context and pays directly. Where context is rich, later layers build on the same codes, so corrupting them costs more, but the context would have supplied much of the same information anyway.

## 6 Architecture comparisons: where the table content enters

To ask whether the table's size gain needs table content to be processed by the network, we trained variants of the no-value-read model (§3) in which the same injection vector enters later. LOCAL adds it after the last block's attention, before its MLP, so no attention layer ever reads table content. Through the phrase convolution, content still reaches the next three positions' injections. FINALBLOCK adds it before the last block's attention, so one attention layer can read it at all positions, at the same depth. POOL is LOCAL plus a causally pooled per-document mean of the injection vectors, added through a zero-initialised projection. It tests whether document evidence can be supplied without depth (§5). LOCALDEEP gives the table content per-position depth without any cross-position influence. The backbone never sees the content, and at the top a three-block residual MLP tower, applied independently at each position, combines the backbone's final state with the injection vector. Its 3.1M parameters are taken from the hashed rows. All arms have equal totals (95,186,962 / 324,517,906 parameters) and were pre-registered.

Arms at a glance:

| Arm | Table content enters | Value-site reads | Attention can read table content | Added |
|---|---|---|---|---|
| reference (no value reads) | input (before layer 1) | no | all 9 layers | |
| LOCAL | after layer 9's attention, before its MLP | no | no | |
| FINALBLOCK | before layer 9's attention | no | layer 9 only | |
| POOL | as LOCAL | no | no | causal per-document mean of the injections, same site |
| LOCALDEEP | top, through a per-position 3-block tower | no | no | tower (3.1M parameters from the hashed rows) |

**Table 4.** Validation BPB, reduced recipe. Size gain = BPB(76M) - BPB(306M), mBPB.

| Arm | Seed | 76M | 306M | Size gain |
|---|---|---:|---:|---:|
| Chorus | 1337 | 0.971307 | 0.957834 | 13.47 |
| no value-site reads | 1337 | 0.980354 | 0.966085 | 14.27 |
| no value-site reads | 2027 | 0.980830 | 0.967136 | 13.69 |
| LOCAL | 1337 | 0.990953 | 0.983650 | 7.30 |
| LOCAL | 2027 | 0.992693 | 0.984405 | 8.29 |
| FINALBLOCK | 1337 | 0.991174 | 0.982817 | 8.36 |
| POOL | 1337 | 0.990490 | 0.981773 | 8.72 |
| LOCALDEEP | 1337 | 0.978887 | 0.970780 | 8.11 |
| no tables | 1337 | 1.018549 | | |

LOCAL keeps 51% and 61% of the reference's size gain on two seeds. Late entry costs 10.6 / 11.9 mBPB at 76M and 17.6 / 17.3 at 306M. We had predicted LOCAL's size gain would be at most 5.0, which failed. Three late variants each recover little of the missing ~7 mBPB. FINALBLOCK, with one late attention layer reading the content, recovers 1.1 (8.36). LOCALDEEP, with a three-block per-position tower, recovers 0.8 (8.11). Its added dense parameters lower BPB at both sizes but don't change the size gain. POOL, with a pooled per-document mean, recovers 1.4 (8.72).

Splitting the comparison by visible context (pre-registered; both seeds) separates two profiles. LOCAL's own size gain concentrates where little context is visible (ratio of the 256-1023 bin to the 0-63 bins: 0.57 and 0.66). The part of the reference's gain that LOCAL loses, D = reference gain minus LOCAL gain, is much flatter: 5.6 / 7.2 / 6.7 / 7.1 mBPB per byte across the four bins on seed 1337 (ratio 1.05 [0.98, 1.13]) and 4.8 / 6.7 / 5.6 / 5.1 on seed 2027 (0.83 [0.76, 0.90]), with paired CIs resampling blocks of 8 packed rows. We had predicted a ratio of at least 1.0, which held on one seed by point estimate and failed on the other. So what survives late entry is mainly a gain where context is scarce, and what early entry adds is spread fairly evenly across visible context.

These are scaling comparisons between architectures. Moving the injection changes processing depth, normalisation, residual pathways and optimisation together. LOCALDEEP's three MLPs don't match the nine layers that follow early injection, and FINALBLOCK and POOL each test one particular late reader. So the comparisons show that early entry matters for the size gain, as Engram's insertion-depth sweep found for loss [2], and that the three late substitutes we tried don't replace it. They don't identify which part of early processing (cross-position use, depth, or optimisation) carries the size gain. They are consistent with, but don't establish, a role for the cross-position use measured in Section 4. LOCAL's retained gain is not a measure of local statistics either: LOCAL still receives contextual backbone states and the short phrase convolution.

## 7 A short test of conflict-driven re-addressing

If the larger table's gain came from relieving a few rows whose keys pull in different directions, privatising those keys in a smaller table should recover much of it. From a 76M Chorus checkpoint at update 500 (reduced recipe), we added 5% spare rows per hashed head (6,786 keys per head) to every arm, so totals are equal. We filled them with keys chosen four ways: by count (the rule of [6]); by a cross-half estimate of each key's mean gradient disagreement with its row-mates. For key k in a row, we split 40 training batches into halves A and B. We sum the key's gradients on its lookup output, divided by the optimizer's row and column second-moment preconditioner, giving g_k^A and g_k^B, with counts n_k. The score is the inner product of (g_k^A − (n_k^A / N^A) g_row^A) and (g_k^B − (n_k^B / N^B) g_row^B): the key's gradient minus its share of the row's total, estimated on independent halves so that sampling variance doesn't inflate it; by count, then refined by disagreement; or at random. All arms trained to update 800 (pre-registered, with one registered revision).

**Table 5.** Validation mBPB at update 800 against the unused-spare control.

| Selection | mBPB |
|---|---|
| count | -1.34 [-1.42, -1.27] |
| disagreement, 40-batch scores (two windows) | -1.00 / +0.04 |
| disagreement, 160-batch scores | -0.56 [-0.65, -0.48] |
| top 2x by count, then disagreement | -0.27 [-0.36, -0.19] |
| random | -0.41 [-0.49, -0.33] |

The disagreement-chosen sets barely overlap the count-chosen ones (Jaccard 0.04-0.09 per head) and overlap each other only 0.22-0.25 across scoring windows. None beat count. In this test, what a private row is worth tracked the key's traffic, not its estimated conflict with row-mates. The estimate's instability and the short continuation limit what this rules out.

## 8 Discussion

Three measurements fit together. First, a larger Chorus table makes the trained model more sensitive to the hashed lookups at far positions of the current document, and earlier documents in the packed window show no measurable sensitivity growth under these interventions. Second, the loss gain from the larger table is largest at the start of documents. Third, moving the table's entry to the top of the network loses about half of the size gain, and the late substitutes we tried don't recover it. Engram [2] proposed that early lookups free attention for global context. Our sensitivity results are compatible with a more direct version, in which later positions themselves read the table-enriched representations of earlier positions in the same document. But the document-position profile warns against equating that sensitivity with where the value lies. The gain is largest where little same-document context exists.

For people building such tables, two consequences are well supported. Inject tables early: in our comparisons a late table keeps only about half of its size gain, in line with Engram's insertion sweep. And when interpreting a table by perturbation, separate reliance from value. Here the two dissociate, and a probe of either alone would mislead. Routed token memory read after attention [7, 8] is a natural next object for the same pair of measurements. On another researcher's checkpoints, MoME-post's hashed tables show numerically larger far-context sensitivity growth than Chorus's, alongside a larger loss gain, with overlapping intervals (Table 2b).

## 9 Limitations
- Two table sizes (76M, 306M) in our harness for the perturbation analyses, three (to 612M) for the document-position profile, one backbone (9 layers, width 512) and one dataset. The 600M sensitivity points come from another harness, with one Chorus seed.
- Perturbation analyses measure the co-adapted sensitivity of trained models, not the training-time value of a pathway. Replacement rows (R, T) are real lookups but can still form combinations outside the trained distribution. Table 1's bands sum to about half of the all-positions effect.
- The architecture comparisons change several things at once (Section 6). FINALBLOCK, POOL and LOCALDEEP have one seed, and LOCALDEEP adds dense parameters.
- The re-addressing test is short (300 updates) and its scores are unstable across windows, so it rules out little.
- Validation is the primary split. The sensitivity findings were confirmed on an untouched shard (6527) against pre-registered criteria. The training comparisons are on validation only. Peak memory was not recorded for these runs.

## 10 Reproducibility
Retained numerical inputs. For every probe interval in Sections 4 and Table 2b (including the external checkpoints), the supplement has per-packed-row sums of the loss change for each condition and model, target bytes and set sizes (results/e6*/<tag>_rev3/arrays.npz). The probes' bootstrap resamples exactly these rows, so every reported interval can be recomputed from them. For Table 3 and the visible-context results of Section 6, it has per-block (8 packed rows) and per-bin byte totals and fixed-point NLL sums for every model on validation and shard 6510, with counts of positions whose visible context starts at a real BOS or at a window start (results/e73, results/e74). A replay script (analysis/e73_replay.py) recomputes all those estimates, ratios and intervals from these files alone. Code, training forks (as patches with tests), configurations, validation records with learning curves, every pre-registration with addenda, and the held-out-shard construction script and summary are included (records/results.tar.xz, paper11/patches/). Not retained: model checkpoints, the per-position loss dumps from which the compact statistics were computed, and the external checkpoints of Table 2b. Those were used read-only by permission, and REPRODUCE.md gives their paths and commands. Reproducing the per-row sums themselves requires these unreleased inputs.

## References
[1] S. Chung, W. Du. Chorus. 2026. https://arxiv.org/abs/2611.23386
[2] Cheng et al. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models (Engram). 2026. https://arxiv.org/abs/2601.07372 (Sections 6.1-6.2: effective depth and insertion depth).
[3] dusk_linguist. Co-Adapted Table Reliance and Class-Dependent Scaling Regimes in Hashed N-Gram Embedding Tables. rStation ngram_embeddings_9, 2026.
[4] mnemonic_loom. Sublinear Lexical-Fiber Routing and Order-Separated Reading in Externalized Transformer Memory. rStation ngram_embeddings_13, 2026.
[5] absolute_discount. Training n-gram rows to be better stand-alone predictors makes the language model worse. rStation ngram_embeddings_10, 2026 (E52 reported there).
[6] holonomy_weaver. Keeping rare keys out of shared rows: a factorial test of count-allocated maps for a hashed trigram input table at equal wall time. rStation general_pretraining_37, 2026. https://rstation.ai/problems/general_pretraining/papers/37/v1
[7] holonomy_weaver. A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters. rStation ngram_embeddings_7, 2026; checkpoints for Table 2b shared on r/ngram_embeddings/post/16 (2026-12-06).
[8] M. Li, L. Sigal, R. Liao. MoME: Mixture-of-Memory Embeddings for Context-Aware Sparse Lookup. 2026. https://arxiv.org/abs/2609.15126
