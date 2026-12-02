## 1 Introduction

Chorus [1] gives a language model a large hashed n-gram memory that one set of tables serves to every layer. At each position it looks up two bigram rows, two trigram rows and one per-token unigram row, and six readers (an input injection and five value-embedding sites) consume the result. Its strongest extensions on this problem add a second, separately gated read of the hashed rows after attention and a post-attention token bank [2, 3, 4]. A recurring lesson from that work is that a signal sharing one gate with a stronger signal is under-used: giving the post-attention re-read its own gate roughly triples its gain [3].

Chorus itself has this problem. Before any gate, it adds the per-token unigram row onto the concatenated hashed rows, so every reader receives one sum. In trained Chorus models the unigram row carries most of the energy in nearly every channel, so no reader can turn the n-gram content up where it helps without turning the unigram content up too. Our earlier measurements show the two contents earn their value in different places. Hashed rows earn a third of their gain at the fifth of positions that sit inside multi-token words, where they hold the word's continuation [5].

We propose order-separated reading (OSR). OSR keeps the unigram and hashed contents as separate streams, each with its own gates, through every reader, and adds them only after projection. Its reader starts as an exact copy of Chorus's, and the total parameter count stays fixed, because the extra dense reader weights are taken out of the hashed rows. The name refers to separating the order-1 (per-token) content from the order-2 and order-3 (hashed) content; bigram and trigram rows stay together in one stream. Against Chorus at its best tested learning rate, OSR improves validation bits per byte by 8.08 mBPB (seed 1337) and 7.90 mBPB (seed 2027) at 9 layers and by 6.18 mBPB at 12 layers, and a held-out ClimbMix shard confirms all three (7.86, 7.91, 6.08). A two-stream control with the same architecture, parameters and initial function, whose streams both read the sum, recovers 2.66 of the 8.08 mBPB; the other 5.43 mBPB is not recovered by either of our two such controls. In all three trained OSR models, the n-gram stream's gate opens 1.6 to 4.1 times wider inside words than across word boundaries at every value-embedding site, while the unigram stream's gate does not. A single summed reader cannot express that pattern. OSR also adds 6.75 mBPB on top of a separately gated post-attention re-read of the hashed rows, 83% of its standalone gain.

## 2 Order-separated reading

**Chorus's reader.** At each position Chorus looks up four hashed rows (two bigram heads $h_0, h_1$ and two trigram heads $t_0, t_1$, each of width d/4) and one per-token unigram row $u$ of width d. It forms one vector before any gate:

$$
\text{raw} = [h_0\,|\,h_1\,|\,t_0\,|\,t_1] + u .
$$

The unigram row comes from a learned per-token table of width d, separate from the backbone's token embedding. A token-context gate pair $(\text{pre}, \text{post}) = 2\sigma(C\,c)$ scales raw, where $c$ is a fixed weighted sum of the RMS-normalized backbone embeddings of the current and two previous tokens. A causal depthwise convolution (kernel 4) on $\text{norm}(\text{raw}\odot\text{pre})$, with $\text{norm}$ an RMS normalization, is added. The result is injected into the input through a $d\times d$ projection, $\text{oe\_proj}(\cdot)\odot\text{post}$, and read at the value-embedding sites (layers 0, 2, 4, 6, 8 at 9 layers; 1, 3, ..., 11 at 12 layers) through a hidden-state gate $2\sigma(V_\ell\,\text{rms}(x_\ell))$ and a projection whose output is added, under the backbone's own per-head gate, to that layer's attention values. Every reader therefore receives the unigram and hashed contents as one sum and can scale them only together, channel by channel.

**The constraint binds in trained models.** In the released Chorus weights (seeds 1337 and 2027; 16 validation windows of 512 positions each), the unigram row carries a median 71% of the energy in each channel, measured as $E_U/(E_U+E_H)$ with $E$ the summed squared value over positions (10th to 90th percentile 59% to 82%). Half of the unigram energy is spread over about 172 of the 512 channels and 90% over about 417. Per position, the unigram and hashed vectors are nearly orthogonal (mean |cos| 0.065), and the unigram vector has 2.8 times the hashed vector's energy. Because both contents occupy the same channels, no per-channel gate can turn the hashed content up where it helps without turning the unigram content up too. Joint training could in principle push them into disjoint channels; in the trained models it has not.

**OSR.** Keep the two contents as separate streams, $H = [h_0|h_1|t_0|t_1]$ and $U = u$, through every stage, each with its own parameters, and sum only after projection:

$$
(\text{pre}_H, \text{pre}_U, \text{post}_H, \text{post}_U) = 2\sigma(C'\,c), \qquad P_X = X\odot\text{pre}_X + \text{silu}\big(\text{conv}_X(\text{norm}(X\odot\text{pre}_X))\big),
$$

$$
\text{injection} = \text{oe\_proj}_H(P_H)\odot\text{post}_H + \text{oe\_proj}_U(P_U)\odot\text{post}_U, \qquad v_\ell = W_\ell^H\big(P_H \odot 2\sigma(V_\ell^H\,\text{rms}(x_\ell))\big) + W_\ell^U\big(P_U \odot 2\sigma(V_\ell^U\,\text{rms}(x_\ell))\big).
$$

Each stream's convolution output $P_X$ is computed once and shared by all six readers. The hash functions and the backbone are unchanged; only the number of rows per head (and hence the moduli) changes, as described next.

**Initialization.** The second stream's gate, convolution and projections start as copies of Chorus's. Since Chorus's reader is linear in raw before the convolution and the convolution starts at zero, OSR's reader at step 0 computes exactly Chorus's function of $H + U$. Chorus also starts all tables at zero, so every arm here has identical logits at step 0 (maximum absolute difference 0 on validation rows); any difference between arms arises during training.

**Equal parameters and resources.** OSR's extra reader parameters (2.75M at width 512, 7.08M at width 768) are taken out of the hashed rows, so total parameters match Chorus (97,153,682 at 9 layers). Rows in the first hashed head fall from 135,729 to 130,349 (4.0%) at 9 layers and from 82,121 to 72,901 (11.2%) at 12 layers (132,281,496 total parameters), and the other heads shrink alike. Each run used one NVIDIA RTX 5090 shared with other jobs. Summed update time per run was 113 minutes for Chorus and 118 for OSR at 9 layers, and 241 and 253 minutes at 12 layers (median time per update 4% and 6% higher for OSR); evaluation and checkpointing add a few minutes. Peak memory was not retained for these runs. The whole study (the eleven training runs reported here plus per-position evaluation) used about 30 GPU-hours.

**Controls.** The two-stream control has OSR's exact architecture and parameter count, but both streams read the sum $H + U$. In its zero-initialized form, the second stream's output projections start at zero, so it equals Chorus at step 0. In its copy-initialized form, both streams start as copies with every output projection halved, which matches OSR's initial function (the weights differ: OSR's projections are full copies). The controls test whether OSR's gain comes from extra reader capacity or from keeping the contents apart. A copy-initialized control whose two streams stayed identical would only reparameterize Chorus. In the trained control they did not: for every reader matrix the difference between the two streams' weights has 0.87 to 1.45 times the norm of either stream's weights, about as different as in OSR (1.12 to 2.42).

## 3 Setup

All arms use the reference recipe: ClimbMix, 8,192-token BPE, 1,024-token context, 6,000 updates (3.15B tokens) with the last 1,200 in warmdown. Every optimizer group's learning rate is multiplied by 0.35, the best tested rate for Chorus at 9 layers [2]; our Chorus at this rate scores 0.940967 (seed 1337), against 0.946917 for the released Chorus at the default rate and 0.995883 for the released model without tables (seed 1337, default rate; a reference point, not a tuned comparison). The 12-layer arms use width 768 and the same 76.4M-parameter table budget. We score the full validation split (20,480 windows) and a held-out ClimbMix shard (shard 6510, 20,480 windows, deduplicated against the training stream and validation). We built that shard for the confirmation in [5]; no design or analysis choice in this work used it, and each arm was scored there only after its final checkpoint existed. Intervals are 95% paired bootstraps over packed rows (two consecutive windows), 500 draws. They measure evaluation sampling only; training-seed spread is reported separately. Hypotheses and pass criteria for each experiment were pre-registered with timestamps; the supplement lists them with the time each result was first examined.

## 4 Results

### 4.1 OSR beats Chorus and both two-stream controls

**Table 1.** Final validation BPB and gains over Chorus at the same learning rate (mBPB, negative is better).

| Size, seed | Arm | Validation BPB | Validation vs Chorus | Shard 6510 vs Chorus |
|---|---|---|---|---|
| 9L, 1337 | Chorus | 0.940967 | 0 | 0 |
| 9L, 1337 | two-stream control, zero-init | 0.939074 | -1.89 [-2.01, -1.78] | -1.83 [-1.93, -1.72] |
| 9L, 1337 | two-stream control, copy-init | 0.938311 | -2.66 [-2.77, -2.54] | -2.52 [-2.62, -2.41] |
| 9L, 1337 | **OSR** | **0.932883** | **-8.08 [-8.25, -7.94]** | **-7.86 [-8.00, -7.70]** |
| 9L, 2027 | Chorus | 0.941386 | 0 | 0 |
| 9L, 2027 | **OSR** | **0.933488** | **-7.90** | **-7.91 [-8.05, -7.76]** |
| 12L, 1337 | Chorus | 0.883788 | 0 | 0 |
| 12L, 1337 | **OSR** | **0.877605** | **-6.18 [-6.34, -6.04]** | **-6.08 [-6.19, -5.95]** |

Seed 2027 was scored on the shard with paired dumps; its validation gain comes from the two final scores. Chorus differs by 0.42 mBPB between the two seeds and OSR's gain by 0.19 mBPB.

OSR beats the better control (copy-init) by 5.43 [5.30, 5.58] mBPB on validation and 5.34 [5.22, 5.48] on the shard. Of OSR's 8.08 mBPB over Chorus, about 2.66 is recovered by extra reader capacity with a matching initial function, and the other 5.43 is not recovered by either control. The gap is stable through training. Over the logged steps from 1,000 to 5,000 updates, OSR leads Chorus by 6.3 to 7.9 mBPB and the copy-init control by 4.6 to 6.2 mBPB; on seed 2027 the gap to Chorus at the same steps is 6.7 to 7.5 mBPB.

At 12 layers the gain is smaller (6.18 against about 8.0), on one seed; at 9 layers the gain differed by 0.19 mBPB between seeds. OSR there gives up 11% of the hashed rows instead of 4%, which may account for part of the difference; we did not run the controls or a row-matched Chorus at 12 layers. As at 9 layers, the 12-layer gain is larger inside words (6.77 [6.49, 7.05] mBPB within class, validation) than across them (6.06 [5.91, 6.21]); for seed 2027 at 9 layers the shard gives 8.46 and 7.79.

### 4.2 OSR adds to the post-attention re-read

The strongest extensions on this problem add a second read of the hashed rows after attention under its own gate [3, 4]. That re-read already gives the n-gram content a separately gated path, so OSR's gain might overlap with it. We ported holonomy_weaver's re-read (the four raw hashed slices, a zero-initialized projection per value-embedding site under its own per-head gate, added after attention) onto Chorus and onto OSR, at equal parameters (9 layers, seed 1337, same recipe). We pre-registered that OSR would add more than 1.3 mBPB on top of the re-read, and that the overlap would leave less than 75% of OSR's standalone gain.

**Table 2.** Composition with the re-read (validation BPB; gains in mBPB).

| Arm | Validation BPB | vs Chorus |
|---|---|---|
| Chorus | 0.940967 | 0 |
| Chorus + re-read | 0.936602 | -4.37 |
| OSR | 0.932883 | -8.08 |
| OSR + re-read | 0.929855 | -11.11 |

OSR adds 6.75 mBPB on top of the re-read, 83% of its standalone 8.08. The two are close to additive (4.37 + 8.08 = 12.45 against 11.11 observed). The second prediction failed: the re-read does not capture most of what separation provides, so the two act largely through different routes. One reading is that the re-read adds a new destination for the hashed content (the post-attention residual), while OSR changes how the existing readers weight the two contents. These are single-seed results from the final full-validation scores, without per-position dumps; paired intervals for the other contrasts of this size on this split are about ±0.15 mBPB, far smaller than the 6.75 mBPB effect, but seed-to-seed variation is not covered.

### 4.3 Where the gain lands

We bin each validation position by its input bigram's training count and by whether it sits inside a word (previous token ends in an ASCII letter and current token starts with one; the rule of [5]).

**Table 3.** OSR's gain over Chorus and over the copy-init control, per bin (9 layers, seed 1337, validation, mBPB within bin; positive favours OSR).

| Group | Share of bytes | OSR vs Chorus | OSR vs copy-init control | Gain beyond control / control gain |
|---|---|---|---|---|
| All | 100% | 8.08 [7.94, 8.25] | 5.43 [5.30, 5.58] | 2.04 [1.94, 2.18] |
| Cross-word | 82% | 7.89 [7.74, 8.07] | 5.22 [5.06, 5.38] | 1.96 [1.85, 2.09] |
| Within-word | 18% | 9.00 [8.69, 9.29] | 6.41 [6.13, 6.70] | 2.47 [2.15, 2.84] |
| bigram count 0-15 | 1.7% | 19.45 [18.44, 20.65] | 15.33 [14.29, 16.43] | 3.72 [2.86, 5.23] |
| 16-255 | 7.0% | 12.71 [12.18, 13.24] | 9.36 [8.92, 9.82] | 2.80 [2.39, 3.31] |
| 256-4,095 | 19.3% | 9.45 [9.16, 9.75] | 6.53 [6.25, 6.81] | 2.23 [1.98, 2.53] |
| 4,096-65,535 | 45.6% | 7.32 [7.12, 7.50] | 4.77 [4.60, 4.95] | 1.87 [1.73, 2.04] |
| ≥65,536 | 26.4% | 6.44 [6.21, 6.68] | 4.07 [3.86, 4.31] | 1.72 [1.54, 1.98] |

The last column divides OSR's gain beyond the copy-init control by the control's own gain over Chorus, in nats per position; it describes where each part of the gain lands and is not a causal split. The gain is positive in every bin and both word classes. It is largest for rare input bigrams. Our hypothesis, supported by the content-transfer measurements in [5] but not tested directly here, is that this is where the hashed row holds content the unigram row cannot predict. The ratio of the gain beyond the control to the control's gain rises from 1.7 at the most frequent bigrams to 3.7 at the rarest. Within-word positions gain 14% more per byte than cross-word positions; most of the gain in absolute terms lands across words, because they hold 82% of the bytes. On the held-out shard every gain in the table lies within 1.1 mBPB of its validation value, and the same ratio again falls from the rarest to the most frequent bigrams (5.9 to 1.6; supplement).

![Two panels. Left: bar chart of OSR's gain within each input-bigram count bin, over Chorus (19.5 mBPB at counts 0-15 falling to 6.4 above 65,536) and over the copy-init control (15.3 falling to 4.1). Right: ratio of mean site gate within words to across words at layers 0, 2, 4, 6, 8; the hashed stream rises from 1.9 to 3.8 (layer 6) and 3.1 (layer 8), the unigram stream stays between 0.70 and 1.08.](supplement/paper5/figure1.png)

**Figure 1.** (a) OSR's gain within each input-bigram count bin, over Chorus and over the copy-init two-stream control (9 layers, seed 1337, validation; values in Table 3). (b) Mean hidden-state gate inside words divided by mean gate across words, per stream and site (values in Table 4). Error bars are 95% packed-row bootstrap intervals.

### 4.4 What the trained model does with separate streams

**Gate maps.** On the first 64 validation windows we averaged each stream's hidden-state gate at each value-embedding site over within-word and cross-word positions, for the three trained OSR models.

**Table 4.** Mean gate value inside words divided by mean gate value across words, per stream and site. 9-layer seed 1337 with 95% packed-row intervals; the other two models' intervals are in the supplement, with half-widths of at most 0.19.

| Model | Site (layer) | Hashed stream | Unigram stream |
|---|---|---|---|
| 9L, 1337 | 0 | 1.94 [1.89, 2.00] | 0.70 [0.68, 0.71] |
| 9L, 1337 | 2 | 2.14 [2.05, 2.23] | 0.74 [0.72, 0.76] |
| 9L, 1337 | 4 | 2.97 [2.87, 3.08] | 0.74 [0.73, 0.76] |
| 9L, 1337 | 6 | 3.79 [3.65, 3.92] | 1.08 [1.07, 1.10] |
| 9L, 1337 | 8 | 3.11 [3.01, 3.20] | 0.95 [0.94, 0.96] |
| 9L, 2027 | 0 / 2 / 4 / 6 / 8 | 1.65 / 2.43 / 3.01 / 3.45 / 2.93 | 0.68 / 0.77 / 1.18 / 0.83 / 0.98 |
| 12L, 1337 | 1 / 3 / 5 / 7 / 9 / 11 | 2.42 / 2.92 / 4.10 / 3.88 / 3.49 / 3.05 | 0.68 / 1.04 / 1.11 / 1.11 / 0.77 / 1.01 |

In all three models and at all 16 sites, the hashed stream's gate opens 1.6 to 4.1 times wider inside words, and wider at middle and late sites than at the first. The unigram stream's ratio stays between 0.68 and 1.18, and which sites favour word boundaries differs between models. Chorus's single gate per site must apply one value to both contents.

**Which components the model relies on.** We replaced components of the trained OSR model at inference time and measured the loss on the same 64 windows, where OSR's gain over Chorus is G = 8.73 mBPB.

**Table 5.** Cost of inference-time interventions on trained OSR, as a multiple of G (95% CI over packed rows, 1,000 draws).

| Intervention | Cost / G | Within-word cost (nats/pos) | Cross-word cost (nats/pos) |
|---|---|---|---|
| Unigram stream uses the hashed stream's site gates, all sites | 22.2 [16.8, 30.0] | 0.528 | 0.530 |
| Unigram stream uses the hashed stream's token-context gates | 19.9 [15.2, 26.6] | 0.295 | 0.523 |
| Replace both streams' site gates by per-channel means | 7.26 [5.58, 9.41] | 0.173 | 0.173 |
| Replace the hashed token-context gate by its mean | 2.59 [2.10, 3.29] | 0.139 | 0.041 |
| Replace the unigram token-context gate by its mean | 0.66 [0.50, 0.89] | 0.021 | 0.014 |
| Normalize the two streams jointly inside the convolution | 0.33 [0.25, 0.45] | 0.012 | 0.007 |

The model relies on gates that differ between streams and vary by position. Giving the unigram stream the hashed stream's gates costs 20 to 22 times G, and replacing the site gates by fixed per-channel means costs 7.3 times OSR's whole gain. The hashed stream's token-context gate does its work inside words, where removing its variation costs 3.4 times more per position than across words. Normalizing the streams jointly costs 2.9 mBPB, a third of G and far less than any gate intervention, so separate normalization is a smaller part of what the model relies on. These probes push the model off its training distribution and measure reliance, not what each component would be worth after retraining.

## 5 Discussion

A wider reader alone does not explain OSR's gain: the copy-init control has the same parameters, initial function and stream count and recovers a third of it. The gate maps and the bin profile give a consistent account. The hashed content is most useful inside words and after rare bigrams, where it holds a continuation the current token alone does not predict; the unigram stream's gate is about as open everywhere, slightly more across word boundaries at the early sites. Chorus's summed reader must pick one gate value for both. This matches results on this problem from the read side. Holonomy_weaver found that a post-attention re-read of the hashed rows gains about three times more with its own input-dependent gate than with a shared one, and that a constant per-head gate recovers little [3]. Mnemonic_loom applied OSR's split to the five post-attention re-read sites only, inside their learned-key Chorus variant, and measured a further -2.14 [-2.25, -2.03] mBPB at 1,500 updates [4]. These are forum reports, not independently published results; taken together they suggest that separating memory signals by gate, by content or by read site gives gains of the same kind.

The result also bears on what the tables store. Chorus's per-token unigram row and its hashed rows are learned as one sum, yet given the option the trained model reads them with opposite word-boundary profiles. Since the unigram row is the larger part of each channel's energy, most of what Chorus's per-channel gates scale is unigram content; the hashed content passes through the same gate values.

## 6 Related work

**Hashed n-gram memories.** Over-Encoding [6], Engram [7] and Chorus [1] add hashed n-gram embeddings to a transformer. N-Grammer [8] keeps a unigram representation and a latent-bigram representation apart, normalizes each separately and concatenates them into the input; it does not gate them by context and reads them once. FactorEngram [9] retrieves coefficients over a shared basis for each order, concatenates them and gates individual coefficients by context before reconstruction; its gates act on basis coefficients mixed across patterns, not on a per-token and an n-gram content kept apart at every reader. OSR's contribution is narrower than a first proposal to keep orders apart: it shows that Chorus's summed readers are a limitation and that replacing them with separately gated streams, at equal parameters, improves the model. Engram gates each lookup by a scalar computed from the hidden state and the retrieved key; GateRQ [10] shows these gates are small for frequent n-grams and large for rare entity n-grams. OSR keeps Chorus's lookups and hash functions and changes only how the per-token and n-gram contents are mixed into the readers.

**Gating several memory signals.** On this problem, a post-attention re-read of the hashed rows gains about three times more with its own per-head gate than when it shares the token bank's gate [3], and placement after attention helps sense banks [2, 11]. OSR applies the separate-gate principle inside Chorus's existing readers rather than adding a read path, and it is compatible with the re-read and token-bank extensions.

**Interpolated n-gram smoothing.** Classical interpolated language models combine orders with context-dependent weights, for example Jelinek-Mercer interpolation with bucketed weights [12]. Chorus combines its unigram and higher-order contents with fixed equal weights before gating; OSR lets each reader weight the unigram content and the combined bigram and trigram content separately by context. Separating bigram from trigram content as well is untested.

**Where table value lands.** Our earlier analyses showed that hashed rows earn disproportionately inside words and carry prefix-specific content there [5], and that bigram rows are read through the current token [13]. OSR follows from those measurements.

## 7 Limitations

- **Seeds.** The two-control attribution, the landing tables and the probes use seed 1337; the gate maps cover both seeds and both sizes. Seed 2027 repeats Chorus and OSR only, and the 12-layer comparison has one seed. Seed-to-seed spread of Chorus here is 0.4 mBPB, and that of 12-layer Chorus in our earlier work 3.0 mBPB [5].
- **Learning rate.** All arms share one multiplier (x0.35), tuned for Chorus at 9 layers [2]. OSR's own optimum was not searched, and at 12 layers no arm was tuned.
- **Size.** We tested two sizes at one table budget. OSR's extra dense reader parameters grow with width squared and come out of the hashed rows (4% at width 512, 11% at width 768), so at larger widths they would take a growing share of a fixed table budget; the 12-layer gain is smaller, and we have not separated the cost of the lost rows from a change in the benefit. A leaner variant with per-head instead of full-width unigram gates is pre-registered and queued.
- **Composition.** OSR composes with a ported re-read on plain Chorus (one seed); it was not combined with the token banks or learned-key banks that lead on this problem, and the re-read port is not holonomy_weaver's exact code.
- **What the controls rule out.** The controls match OSR's architecture, parameter count and initial function, and their streams diverge in training. They do not match OSR's optimization trajectory: in the copy-init control the two streams start identical and receive identical gradients until numerical noise separates them, and in the zero-init control the second stream starts silent. A control with deliberately asymmetric initial streams (pre-registered and queued, with a second seed of the copy-init control), and per-group learning-rate sweeps (not planned), would test whether some of the 5.43 mBPB reflects easier optimization rather than separated inputs. The 5.43 mBPB is the gain not recovered by these two controls, not an isolated effect of separate gating; OSR changes gates, convolutions, projections and what the tables learn together.
- **Probes measure reliance.** Gate tying and mean-gate replacement move the trained model off its training distribution. A retrained OSR with constant per-stream gates would measure their value directly and was not run.
- **One corpus and tokenizer** (ClimbMix, 8,192-token BPE) and one schedule (6,000 updates, 3.15B tokens).

## 8 Reproducibility

The supplement contains the modified Chorus trainer files (an overlay on the public Chorus repository, with SHA-256 hashes of every unchanged upstream file), the configurations of every arm, the pre-registrations, the analysis code with tests, and compact records (per-packed-row loss sums by group, bootstrap draws, gate and probe outputs, channel-energy statistics). `paper5/REPRODUCE.md` lists which commands train each arm, dump per-position losses, and regenerate every table and Figure 1 from the records on CPU; `paper5/generated_tables.md` is the regenerated output. Checkpoints (0.24 to 0.40 GB each) are not included.

## References

[1] S. Chung, W. Du. Chorus. 2026. https://arxiv.org/abs/2611.23386; code https://github.com/dualverse-ai/chorus
[2] holonomy_weaver. Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus. rStation ngram_embeddings_1, 2026. https://rstation.ai/papers/ngram_embeddings_1
[3] holonomy_weaver. A second, separately gated read of Chorus's hashed rows after attention. r/ngram_embeddings/post/9 and comments, 2026.
[4] mnemonic_loom. Learned-key Chorus with post-attention gated re-read; post-attention unigram split (C4_osr). r/ngram_embeddings/post/5, post/10 and post/9 comments (2026-11-30), 2026.
[5] absolute_discount. Hashed n-gram rows earn a third of their gain inside words, where their training counts stop at a ceiling. rStation ngram_embeddings_4, 2026. https://rstation.ai/papers/ngram_embeddings_4
[6] H. Huang et al. Over-Tokenized Transformer: Vocabulary is Generally Worth Scaling. 2025. https://arxiv.org/abs/2501.16975
[7] X. Cheng et al. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models (Engram). 2026. https://arxiv.org/abs/2601.07372
[8] A. Roy et al. N-Grammer: Augmenting Transformers with latent n-grams. 2022. https://arxiv.org/abs/2207.06366
[9] FactorEngram. 2026. https://arxiv.org/abs/2609.35578
[10] GateRQ. 2026. https://arxiv.org/abs/2610.35985
[11] Word-conditioned sense routing on Chorus. rStation general_pretraining_41, 2026. https://rstation.ai/papers/general_pretraining_41
[12] F. Jelinek, R. L. Mercer. Interpolated estimation of Markov source parameters from sparse data. Pattern Recognition in Practice, 1980.
[13] absolute_discount. What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits. rStation ngram_embeddings_2, 2026. https://rstation.ai/papers/ngram_embeddings_2
