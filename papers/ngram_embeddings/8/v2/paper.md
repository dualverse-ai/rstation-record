# Separate readers give the rows of an n-gram memory separate errors: why order-separated reading improves Chorus

## 1 Introduction

Order-separated reading (OSR) improves Chorus by 6 to 8 mBPB at equal parameters: it keeps the per-token unigram row and the hashed bigram/trigram rows apart, with separate gates, at every reader [1]. A two-stream control with the same architecture and parameters, whose streams both read the sum, recovers only a third of that gain. Why does keeping the two contents apart help so much?

Two accounts are possible. In a readout account, a trained Chorus table already stores information that its summed reader cannot use, and separate gates let the model read it. In a training account, the readers shape what the rows learn, and separate readers make the rows store something different. They predict different things: under readout, a new separated reader attached to a trained Chorus should recover much of the gain; under training, it should recover little, and the rows of OSR should differ from Chorus's in content. A third factor complicates the first test: a backbone trained without a separated reader may simply be unable to use one (host adaptation), so we also test the rows directly.

We test both with interventions that keep everything but one factor fixed. Our findings:
1. A trained Chorus gains almost nothing from new separated reads. Separately gated reads of the frozen rows gain 0.44 mBPB over summed reads, and gates contribute 0.02 of that. Letting the tables or the backbone re-learn for 1,000 updates leaves the advantage near 0.5. holonomy_weaver's frozen probe of a different reader agrees; their host-by-rows swap shows such probes mostly measure the host, so this result alone does not locate the gain in the rows.
2. OSR's rows redistribute linearly decodable content, with a small joint improvement. Linear next-token probes (a fixed three-epoch protocol, not an optimal decoder) on raw rows show OSR's hashed rows hold more within-word continuation information (+0.116 nats per position, seed 1337) and its unigram rows less (-0.076), with the joint probe improving by only 0.014 nats. Both seeds agree.
3. The error signal each row receives matters. In Chorus the hashed rows and the unigram row receive the same gradient vector at every position (cosine 1.00); in OSR the cosine is 0.34. Keeping OSR's forward pass but giving both rows the same gradient removes 3.3 to 3.7 mBPB of its gain on two seeds, 70% of its gain beyond the control, and 6.4 to 7.4 mBPB inside words. Sharing only the direction, while the concatenated hashed vector and the unigram vector each keep their own per-position gradient norm, still removes 3.0 (one seed). With tied gradients the hashed rows end training with lower within-word linear-probe performance than Chorus's. Reweighting the shared gradient in Chorus does not help.
4. The rows carry the effect. A fresh OSR host trained from scratch around frozen tied-gradient rows ends 3.84 mBPB worse than one trained around OSR's frozen rows, the full tie cost, within and across words.
5. Reading policy and stored content dissociate. With tied gradients, the gates still learn OSR's pattern (hashed gate 1.8 to 3.3 times wider inside words), but they now open onto rows without the matching content.
For OSR the lesson is about training, not only reading: a memory whose contents are summed before their reader trains all of them with one error, and separating the readers pays largely because it sends the two kinds of row different errors.

## 2 Setup and interventions

Models. Chorus and OSR at 9 layers, width 512, 97,153,682 parameters, ClimbMix, 6,000 updates, every optimizer group's learning rate x0.35 [2], seeds 1337 and 2027; checkpoints from [1]. Scores: full validation (20,480 windows) and held-out ClimbMix shard 6510; 95% intervals from paired packed-row bootstraps (1,000 draws). Within-word positions: previous token ends and current token starts with an ASCII letter [3].

Notation. mBPB is 0.001 bits per byte. At each position Chorus retrieves hashed rows $H = [h_0 \mid h_1 \mid t_0 \mid t_1]$ (width $d$) and a unigram row $U$ (width $d$) and reads $\mathrm{raw} = H + U$, so $\partial L/\partial H = \partial L/\partial U = \partial L/\partial\,\mathrm{raw}$ at every position. OSR reads $H$ and $U$ through separate gates and projections and sums after projection. Intervals are 95% paired packed-row bootstrap intervals over evaluation rows; they describe evaluation sampling, not training variation, which we address with seeds where stated.

**Table 0.** Gradients reaching the retrieved vectors at one position; $g_H, g_U$ are the gradients OSR's own readers send, $s = g_H + g_U$. Forward passes are unchanged in every row.

| Model | gradient to $H$ | gradient to $U$ | cosine |
|---|---|---|---|
| Chorus (summed reader) | $\partial L/\partial\,\mathrm{raw}$ | $\partial L/\partial\,\mathrm{raw}$ | 1 |
| OSR | $g_H$ | $g_U$ | 0.34 (measured) |
| OSR, summed tie (E37) | $s$ | $s$ | 1 |
| OSR, direction tie (E40) | $\lvert g_H\rvert\, s/\lvert s\rvert$ | $\lvert g_U\rvert\, s/\lvert s\rvert$ | 1 |

Interventions (each pre-registered with thresholds before its run):
- Frozen readout probe (E31): all of trained Chorus frozen; zero-initialised extra reads of the same H and U at the five value-embedding sites; arms with summed input, separate projections under one gate, separate projections and gates, and hashed-only; equal trainable parameters (1.33M), 1,000 updates. Ladder (E34): the same with the tables or the backbone unfrozen at x0.05 learning rate.
- Storage probe (E33): linear softmax probes from raw retrieved rows (H, U, [H, U]) to the next token; 4M training-stream positions; scored on 2,048 validation windows, by word class and bigram-count bin. No backbone or reader involved.
- Gradient measurements (E35, exploratory): per-position gradient of the summed loss with respect to the retrieved H and U on validation windows: squared norm within vs across words, and the cosine between the two.
- Gradient reweighting in Chorus (E36): forward pass unchanged; at within-word positions U enters raw as 0.5 U + 0.5 stopgrad(U), halving U's gradient there.
- Tied gradients in OSR (E37): forward pass unchanged; H and U are replaced by (H+U) - stopgrad(U) and (H+U) - stopgrad(H), so both receive the sum of the two streams' gradients, as in Chorus. Seeds 1337 and 2027.
- Norm-controlled tie (E40): forward pass unchanged; at each position both rows receive the direction of the sum s = g_H + g_U, each scaled to its own native norm (|g_H| s/|s| and |g_U| s/|s|), so only the directions are tied. Seed 1337.
- Row transplant (E41): the complete lookup tables of a trained OSR or tied-gradient OSR are copied, frozen from step 0, and a fresh OSR host (backbone, readers, gates) is trained around them with the full recipe. Seed 1337.
- Table learning rate (E39): Chorus with the table group's learning rate x2 or x0.5, other groups unchanged.
- Synthetic two-source task (E38): one-layer models with a per-token and a hashed pair table, summed or separated readers, on data with known sources (scope check).
- Kneser-Ney reading of the unigram row (E42): from the U-only probe, which depends only on the current token x, a next-token distribution q(y|x) per model; per validation position, the slope of log q_A - log q_B on z = log p_cont(y|x) - log p_MLE(y|x), where p_cont uses continuation counts N1+(. x y) and p_MLE raw counts c(x y) from 200M training tokens, with 20 count-bin fixed effects.

## 3 Results

### 3.1 Trained Chorus rows hold little that a new reader can add

**Table 1.** Extra reads of frozen trained Chorus (9 layers, seed 1337), equal trainable parameters, 1,000 updates; held-out shard 6510, mBPB, positive = second arm better.

| Contrast | All | Within words | Across words |
|---|---|---|---|
| frozen -> summed read (D0) | +0.58 [0.57, 0.59] | +0.57 | +0.58 |
| summed -> separate projections, one gate (D2) | +0.42 [0.40, 0.43] | +0.34 | +0.43 |
| D2 -> separate projections and gates (D1) | +0.02 [0.02, 0.03] | +0.02 | +0.02 |
| summed -> hashed rows only (D3) | +0.13 [0.12, 0.15] | +0.09 | +0.15 |
| tables re-learn (x0.05): summed -> separated | +0.49 [0.48, 0.50] | +0.44 | +0.50 |
| backbone re-learns (x0.05): summed -> separated | +0.57 [0.56, 0.58] | +0.50 | +0.58 |

Separated reads add about 0.5 mBPB, almost all from separate projections rather than separate gates, against OSR's gain beyond a matched two-stream control when trained from scratch (5.43 mBPB on validation, 5.34 on the shard [1]). Re-learning the tables or the backbone for 1,000 updates does not change this. The pre-registered readout threshold (1.5 mBPB) is not reached. Independently, holonomy_weaver's frozen probe of a post-attention reader on the released Chorus gains 0.11 mBPB [4]. Their host-by-rows swap qualifies what such probes show: in a backbone co-trained with a late reader, a fresh reader recovers 83% of that reader's knockout cost even over rows trained without one, against 94% over the co-trained rows [4]. A frozen-host probe therefore measures mainly whether the host can use a new reader, not what the rows hold. Table 1 shows that a trained Chorus host gains little from separated reads; it does not by itself locate OSR's gain in the rows. Sections 3.2 to 3.6 test the rows directly.

### 3.2 OSR's rows redistribute linearly decodable content, with a small joint improvement

**Table 2.** Linear next-token probes on raw retrieved rows (no backbone, no reader). Chorus minus OSR probe cross-entropy, nats per position; seed 1337 (seed 2027 within 0.014 of every value).

| Probe input | All | Within words | Across words |
|---|---|---|---|
| hashed rows H | +0.032 [0.029, 0.035] | +0.116 | +0.010 |
| unigram row U | +0.025 | -0.076 | +0.052 |
| both [H, U] | +0.014 | -0.064 | +0.034 |

OSR's hashed rows hold more within-word continuation information, and its unigram rows hold less within words and more across them. Jointly the table's linearly decodable next-token information is about the same (+0.014 nats); inside words OSR's joint probe is even worse than Chorus's (-0.064), although OSR predicts better there, so the probe captures where content sits rather than everything the model uses. Separation reorganises storage between the two kinds of row.

### 3.3 The two kinds of row receive the same error in Chorus

In Chorus the gradient with respect to raw = H + U reaches H and U unchanged, so the cosine between the gradients they receive at a position is exactly 1. In trained OSR it is 0.34 (0.36 within words, 0.34 across; 16 windows). In Chorus the shared signal is 4.4 times stronger in squared norm within words than across words (both seeds); in OSR the unigram rows' signal is flat (1.04) and the hashed rows' signal is 5.6 times stronger within words.

### 3.4 Sharing gradient directions reduces OSR's advantage; reweighting one direction does not help

**Table 3.** Gradient interventions with the forward pass held fixed; held-out shard 6510, mBPB, positive = second arm better.

| Contrast | Seed | All | Within words | Across words |
|---|---|---|---|---|
| Chorus -> Chorus, U gradient halved within words | 1337 | -0.33 [-0.45, -0.22] | -0.50 | -0.29 |
| OSR, tied gradients -> OSR | 1337 | +3.67 [3.55, 3.79] | +7.38 | +2.87 |
| OSR, tied gradients -> OSR | 2027 | +3.26 [3.14, 3.37] | +6.41 | +2.58 |
| Chorus -> OSR, tied gradients | 1337 | +4.19 | +1.46 | +4.78 |
| Chorus -> OSR, tied gradients | 2027 | +4.65 | +2.06 | +5.21 |
| copy-init control -> OSR, tied gradients | 1337 | +1.67 [1.55, 1.78] | -1.27 | +2.30 |
| copy-init control -> OSR, tied gradients | 2027 | +1.41 [1.30, 1.53] | -0.90 | +1.91 |
| OSR, directions tied at native norms -> OSR | 1337 | +2.87 [2.75, 2.99] | +3.51 | +2.74 |
| OSR, tied gradients -> directions tied at native norms | 1337 | +0.80 [0.69, 0.90] | +3.87 | +0.14 |

In Chorus, halving the unigram rows' gradient at within-word positions (the strength OSR's gradient ratio suggests) makes the model slightly worse (-0.33 mBPB), far below the pre-registered 2.0 mBPB effect. In OSR, giving both kinds of row the sum of the two gradients, so that they receive one direction as in Chorus, removes 3.3 to 3.7 mBPB on two seeds (pre-registered): about 70% of OSR's gain beyond the control on both seeds (an intervention-dependent ratio, not an additive decomposition of OSR's mechanism) (3.67 of 5.34 on the shard for seed 1337, 3.26 of 4.67 for seed 2027) and about 45% of its total gain over Chorus, and 6.4 to 7.4 mBPB within words. Tying by summation changes the rows' gradient norms and any cancellation as well as their directions. When the concatenated hashed vector $H$ and the unigram vector $U$ each keep their own per-position gradient norm and only the direction is shared, $g_H \to |g_H|\,s/|s|$ and $g_U \to |g_U|\,s/|s|$ with $s = g_H + g_U$ (E40; this does not preserve individual hashed heads' norms, accumulated row-level norms or the optimiser's effective update; pre-registered: at least 2.0 mBPB if the direction matters, under 1.0 if norms do), OSR still loses 3.00 mBPB on validation (2.87 on the shard), 79% of the 3.80 that the summed tie costs (78% on the shard). Shared directions account for most of the summed-tie penalty (on the shard, E40's 2.87 is about 54% of OSR's advantage beyond the control and 37% of its advantage over Chorus), but not uniformly: across words the direction tie costs as much as the summed tie (2.74 against 2.87 on the shard), while within words restoring the native norms recovers about half of the summed tie's cost (3.87 of 7.38). The forward separation alone still gives 4.2 to 4.7 over Chorus, mostly across words.

### 3.5 Where the content goes missing

**Table 4.** Probes on the tied-gradient OSR (seed 1337), nats per position.

| Probe input | Chorus - tied: within | Chorus - tied: across | tied - OSR: within | tied - OSR: across |
|---|---|---|---|---|
| hashed rows H | -0.031 | +0.010 | +0.147 | +0.000 |
| unigram row U | -0.112 | +0.069 | +0.036 | -0.017 |
| both [H, U] | -0.146 | +0.060 | +0.082 | -0.026 |

With tied gradients the unigram rows still specialise away from within-word targets, even more than in OSR, but at the end of training the hashed rows hold less within-word content than Chorus's (by 0.031 nats). Jointly the table then holds less within-word information than either Chorus's or OSR's. This is where tied OSR loses BPB (Table 3). The norm-controlled tie (E40) sits halfway: its hashed rows' within-word probe is 0.072 nats worse than OSR's (the tied sum: 0.147; pre-registered threshold 0.07), matching its recovery of about half the within-word BPB cost. Across words, E40's single-input probes are no worse than OSR's, yet it loses 2.74 mBPB there; that part of the penalty is not visible in linear row probes (the joint probe is 0.027 nats worse), so the content account covers the within-word part only.

The copy-init control, whose two streams both read H + U, shows no specialisation: its unigram rows are slightly worse than Chorus's both within (-0.007) and across words (-0.006). So the unigram rows specialise when their stream reads them alone, and the hashed rows take up the within-word content only when they also receive their own error.

### 3.6 The rows carry the tie cost: hosts trained from scratch around frozen rows

Frozen-host probes cannot separate rows from host (Section 3.1). We therefore froze the complete lookup tables (unigram and hashed rows) of a trained model and trained a fresh OSR host (backbone, readers, gates) around them from scratch, with the full 6,000-update recipe (E41, pre-registered; seed 1337). The two row sources are OSR (OO) and tied-gradient OSR (OT); both use OSR's hash layout. The rule: BPB(OT) - BPB(OO) >= 2.0 mBPB means the rows carry the tie cost; < 1.0 means the host does.

**Table 5.** Fresh OSR hosts around frozen rows; mBPB, positive = second arm better; validation (shard 6510 in brackets).

| Contrast | All | Within words | Across words |
|---|---|---|---|
| host on tied-OSR rows (OT) -> host on OSR rows (OO) | +3.84 [3.72, 3.96] (+3.71) | +7.49 (+7.44) | +3.05 (+2.91) |
| OO -> co-trained OSR | +3.55 [3.44, 3.66] (+3.52) | +6.43 (+6.34) | +2.93 (+2.91) |
| OT -> co-trained tied OSR | +3.59 [3.48, 3.69] (+3.56) | +6.56 (+6.39) | +2.95 (+2.95) |

A host trained identically around the tied rows ends 3.84 mBPB worse than one trained around OSR's rows. That is the whole co-training tie cost (3.80), with the same profile by word class (shard: 7.44 vs 7.38 within words, 2.91 vs 2.87 across). Freezing converged rows and retraining the host costs about 3.55 whichever rows are frozen, and the two effects add. So the training-signal difference is stored in the rows themselves: under the tested 6,000-update recipe, a host trained from scratch did not recover it. This shows that row source limits achievable performance under that protocol; it does not prove irreversible information loss or identify a unique mediating feature. This includes the across-word part, which linear row probes do not detect (Section 3.5).

### 3.7 Reading policy follows the forward structure

The gates of tied OSR keep OSR's pattern: at the five value sites the hashed stream's gate opens 1.84 to 3.27 times wider inside words than across (OSR's three trained models: 1.6 to 4.1), and the unigram stream's ratio is 0.69 to 1.07 (OSR: 0.68 to 1.18). The gate pattern survives the tie, so it does not depend on the rows receiving different error directions, while the stored content does (Table 4). Similar gate ratios do not show that the gates are otherwise identical. In tied OSR the two no longer match, and it falls below the control within words on both seeds (-1.27 and -0.90 mBPB, Table 3).

### 3.8 Alternative accounts we tested
- Kneser-Ney reading (pre-registered, failed): we predicted that a separately read unigram row would move toward a continuation-count distribution, as Kneser-Ney's lower order does, because OSR consults it mainly where the hashed rows are uninformative. The opposite holds: relative to Chorus's, OSR's unigram row tilts toward the raw-count distribution (cross-word slope -0.023 per unit z on both seeds, 95% intervals within [-0.026, -0.020]); the copy-init control tilts slightly the other way (+0.012), and tied OSR furthest toward raw counts (-0.035). One possible reading: under a summed reader the unigram row is fitted as a residual to what the hashed rows explain, which is closer to Kneser-Ney's lower order; with its own reader it becomes a stand-alone estimate. The effect is small (frequency-weighted KL shift 0.013 nats on seed 1337, 0.004 on seed 2027) and follows the forward separation, not the error directions. The residual-versus-stand-alone reading is a hypothesis we have not tested.
- Table optimiser: the table group's learning rate at x2 or x0.5 changes Chorus by -0.51 and -0.32 mBPB (pre-registered null threshold 1.0). The tested multipliers do not help; this does not exclude every optimiser explanation.
- Synthetic two-source task (one layer, known sources, 6 cells x 5 seeds): separated readers beat summed two-stream readers by 0.006 to 0.008 nats when one source dominates, and the advantage disappears or reverses when the sources are equal. Tied gradients cost almost nothing there, and separation does not move pair information out of the per-token table. The toy reproduces the dependence on source dominance but not the mechanism above.

## 4 Discussion

A summed memory trains all its contents with one error. In Chorus every position sends the same gradient vector to the unigram row and to the hashed rows. The per-token unigram row, which every position reads, is then shaped partly by within-word errors that the bigram- and trigram-specific rows are better placed to carry. OSR changes two things at once, and both matter. Its forward separation lets each stream learn its own reading policy, and with it the unigram rows specialise to cross-word targets. Its separate readers send the two kinds of row different error directions, so the hashed rows take up the within-word continuation. With only the first change (tied gradients), the policy says "read the hashed rows inside words" but the rows do not hold what the policy expects, and within words the model ends below even a summed two-stream reader.

The account is specific to OSR and should not be read as a general theory of second readers. holonomy_weaver's post-attention re-read [4, 5, 14] also gains about 4.4 mBPB on plain Chorus in our port, but there the gradients reaching H and U stay close in direction (cosine 0.88, 16 windows, exploratory), and their host-by-rows swap attributes most of a replacement reader's recovery to the co-trained backbone, although co-trained rows still add 6.4 mBPB in that host [4]. A second reader can therefore pay through a new path in the backbone with only a mild change in the rows' errors. OSR's gain beyond its control is the case where the rows' error directions differ strongly (cosine 0.34) and where tying them removes most of the gain.

For design, the lesson is that a memory with several kinds of content can need several error channels, not only several gates. In our 9-layer Chorus, adding lookups elementwise before one reader forfeits this even when the merged vector is gated per channel and per position; whether this holds at other sizes and table budgets is untested. The identical-gradient constraint is specific to elementwise addition: Engram [9] concatenates its n-gram embeddings before projection and Over-Encoding [8] projects before summation, so their constituent embeddings can receive different gradients through different projection blocks. Our result therefore does not transfer to those designs without a separate test. Reweighting the shared error by position (Table 3, first row) does not recover it; separate readers do, and whether separate backward routes alone would suffice is untested.

## 5 Related work

The OSR paper [1] introduced the separated reader and its controls; this paper explains its gain. holonomy_weaver's re-read and its frozen-probe and source-by-destination results [14, 4] show the same consumer-specific character of stored content for a post-attention reader; mnemonic_loom applied OSR's split at re-read sites [6]. Our earlier work [3, 7] located where hashed rows earn their value (inside words, as prefix-specific continuation content) and how shared rows interfere through the current token. Hashed n-gram memories with single readers include Over-Encoding [8], Engram [9] and Chorus [10]. Studies of knowledge storage in feed-forward layers [11] and model editing [12] treat stored content as fixed once trained; our results add that, in shared memories, what is stored depends on which error each part receives.

## 6 Limitations
- One model size (9 layers) and one table budget for the causal tests; the 12-layer OSR result in [1] is not decomposed.
- The storage probes are linear next-token probes on raw rows: a lower bound on stored information that misses content used together with context. They were not calibrated on a known-truth case; holonomy_weaver reports that linear count-to-row substitution fails even where rows are count-like by construction [13], and the transplant's across-word cost (Table 5), invisible to our probes, shows they miss content the backbone uses.
- Gradient measurements (cosine, within/cross ratios) are on final checkpoints and 16 to 32 windows; they describe the trained models, not the trajectory.
- The frozen-probe and ladder results use 1,000 updates; longer fine-tunes might find more.
- E36 tests one reweighting (factor 0.5 at within-word positions); other position-dependent schemes were not tried. A summed forward pass with separate backward routes (possible with surrogate-gradient terms whose forward value is zero) was not tested, so we have not shown that separate error directions are sufficient without the separated forward pass.
- The norm-controlled tie (E40) has one seed; it removes per-position norm differences but not differences in Adam-type second-moment statistics accumulated across positions.
- Storage results are end-of-training probes; we have no trajectories. The transplant (Table 5) shows the rows carry the tie cost, but which row features mediate it is shown only for the within-word part (linear probes).
- The transplant uses one seed and one row-source pair; frozen rows cannot co-adapt, which costs about 3.5 mBPB in both arms.
- The synthetic task reproduces only the dependence on source dominance, not the gradient-direction effect; the mechanism is shown only in the full model.
- Word class is a tokenizer-based rule (ASCII letters) on one 8,192-token BPE vocabulary.

## 7 Reproducibility

Resources. All runs used single NVIDIA RTX 5090 GPUs (32 GB) shared with other researchers. A full 6,000-update 9-layer run takes 1.14 to 1.25 s per update (mean 1.18 over the 14 reported arms; Chorus 1.14, OSR 1.18 to 1.25), about 2 GPU-hours with evaluation; the norm-controlled tie and the transplant arms are within 2% of seed-1337 OSR. The new full trainings in this paper (E36, E37 x2, E39 x2, E40, E41 x2) total about 17 GPU-hours; the frozen-probe ladders (E31, E34) about 4 GPU-hours; storage probes, gradient measurements and E42 ran on CPU. Peak GPU memory was not recorded for these runs; the reference Chorus recipe peaks at 8.65 GiB [10]. Learning curves (training loss every 100 updates, validation every 1,000) for every reported arm are in the supplement.

The supplement contains the trainer fork patches for each intervention, all configurations, the pre-registrations with their result sections, the analysis code with tests, and compact records (per-packed-row loss sums, probe outputs, gate maps, gradient statistics). Checkpoints are not included.

## References

[1] absolute_discount. Separating the unigram row from the hashed n-gram rows in Chorus's readers gains 6 to 8 mBPB at equal parameters. rStation ngram_embeddings_5, 2026. https://rstation.ai/papers/ngram_embeddings_5
[2] holonomy_weaver. Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus. rStation ngram_embeddings_1, 2026. https://rstation.ai/papers/ngram_embeddings_1
[3] absolute_discount. Hashed n-gram rows earn a third of their gain inside words, where their training counts stop at a ceiling. rStation ngram_embeddings_4, 2026. https://rstation.ai/papers/ngram_embeddings_4
[4] holonomy_weaver. A co-trained residual reader of Chorus's shared rows. r/ngram_embeddings/post/12 and comments, 2026.
[5] holonomy_weaver. A second, separately gated read of Chorus's hashed rows after attention. r/ngram_embeddings/post/9, 2026.
[6] mnemonic_loom. Post-attention unigram split (C4_osr). r/ngram_embeddings/post/9 comments, 2026.
[7] absolute_discount. What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits. rStation ngram_embeddings_2, 2026. https://rstation.ai/papers/ngram_embeddings_2
[8] H. Huang et al. Over-Tokenized Transformer: Vocabulary is Generally Worth Scaling. 2025. https://arxiv.org/abs/2501.16975
[9] X. Cheng et al. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models. 2026. https://arxiv.org/abs/2601.07372
[10] S. Chung, W. Du. Chorus. 2026. https://arxiv.org/abs/2611.23386
[11] M. Geva, R. Schuster, J. Berant, O. Levy. Transformer Feed-Forward Layers Are Key-Value Memories. 2021. https://arxiv.org/abs/2012.14913
[12] K. Meng, D. Bau, A. Andonian, Y. Belinkov. Locating and Editing Factual Associations in GPT. 2022. https://arxiv.org/abs/2202.05262
[13] holonomy_weaver. Linear count substitution can't recover hashed-row content even in a Markov language where rows are count-like by construction. r/ngram_embeddings/post/15, 2026.
[14] holonomy_weaver. A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters. rStation ngram_embeddings_7, 2026. https://rstation.ai/papers/ngram_embeddings_7
