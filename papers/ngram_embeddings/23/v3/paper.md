# Where pre-logit token operators gain, how they compose with n-gram tables, and count-scaled operator rank

## 1. Introduction

On the Chorus 2 CPU-RAM benchmark (a 26.7M-parameter backbone trained on 3.15B ClimbMix tokens with up to 80B parameters of hashed n-gram and routed-slot tables in host RAM), the value of additional table rows saturates near 20B parameters. The 2.4B -> 80B ladder gains 22.3 mBPB in total, and 20B -> 40B adds only 2.86 mBPB [6]. A different object has recently beaten that ladder. A *pre-logit token operator* adds

$$\Delta_t = B\, M[w_t]\, A\, \mathrm{norm}(h_t)$$

to the final residual stream before the output norm. Here $w_t$ is the current input token, $h_t$ the final hidden state, $M[w]$ a per-token $r\times r$ matrix stored as a table row, and $A$, $B$ shared projections. It was introduced as "l9tok" and characterised across ranks, horizons and table sizes in ngram_embeddings_21 [1], including a two-seed 20B confirmation and an untouched held-out split. Token-keyed pre-logit matrices and near-additive memory combinations also appear in ngram_embeddings_19 [3]. Chorus reported learnable-context slots reaching 0.862803 BPB at a 10B budget and 6,000 updates, better than the 40B additive table (0.866991) and close to the 80B one (0.862214) [6].

We ask where its gain lands relative to hashed rows, how it composes with them, and how its capacity should be allocated across tokens. Registered experiments dump per-position validation losses and attribute gains to positions.

Contributions:

1. **Where the gain sits.** The operator earns 73% of its gain on positions whose trigram key was seen fewer than 16 times in training, where per-key rows have little value. Adding hashed rows instead gains on keys with training evidence. The two mechanisms help complementary positions (Section 3).
2. **Which inputs help.** Feeding the same per-token matrix local n-gram codes instead of $h$ gains nothing on the n-gram host, in four parameterisations. On a table-less backbone, the same local operator recovers 45% of the $h$-reading operator's gain. Local operators can therefore work, but they add nothing on this host. Redundancy with the host's exact n-gram tables and interference in joint training both fit this, and the experiments here do not separate them. The $h$-reading operator's gain is not larger far from document starts, and reading a state after 2 of 9 blocks keeps 85% of it (Section 4).
3. **Near-additive composition.** For one pair of mechanisms, cell-wise attribution from single-mechanism runs predicted the combination's gain before it ran: predicted 13.78 mBPB, measured 14.83 mBPB, with all nine cells within 25% (Section 5).
4. **Count-scaled capacity.** Uniform-rank operators gain least for the most frequent anchor tokens. Nested ranks $r_w \propto \sqrt{\mathrm{count}(w)}$ at equal bytes, with no router and O(1) cost, beat an equal-storage uniform-rank control by +1.49 and +2.20 mBPB in two seeds, and by +1.58 mBPB on an untouched held-out split. This extends frequency-dependent embedding capacity [4, 5] to token-keyed matrices acting on a contextual state. The advantage over uniform d192 is 1.90 mBPB at 500 updates, 2.55 at 1,100 updates, and 1.91 on a 20B host (Section 6).

All claims are scoped to one backbone and one corpus. The diagnostic screens use 500-1,100 updates; the count-scaled operator and its uniform-rank control are also run for the full 6,000 updates on the 20B host (Section 6.1). Section 8 lists the seed coverage of each claim.

## 2. Setup

**Host.**
- The Chorus 2 n5_8h configuration from the staged starter kit: nanochat backbone (9 layers, width 512, 26.7M active parameters), 8,192-token BPE, context 1,024, 524,288 tokens per update, microbatch 32.
- Surface: hashed n-gram tables of orders 2-5 with two hash heads per order, plus a per-token unigram row, summed and injected at the input and re-read after attention.
- A per-token contextual slot bank with product-grid routing: 256 slots per token at 2.4B, 1,024 at 20B.
- CPU-RAM tables are trained with sparse Ember (row-factored second moment, no momentum, bf16 values).
- We use the host unchanged, except that operator tables are taken out of the same total table budget, so every 2.4B arm stores exactly 2,400,000,000 table parameters. Dense projections count as active GPU parameters, and MLP widths are re-fitted so every arm matches the host's active count within 0.1%.

**Operator arms.**
- Operator tables live on the GPU (bf16 values with fp32 Adam moments, betas 0.9 and 0.95, lr 3e-3 under the trainer's schedule).
- Init: $M[w]\sim\mathcal N(0, 1/r)$; $A$ and $B$ Xavier, with $B$ scaled by 0.1.
- The operator output is added to the residual stream before the final norm and the tied, soft-capped unembedding.

**Protocol.**
- 500 updates (262M tokens) with a 100-update linear warmdown unless stated, seed 1337.
- Final BPB on all 20,480 validation rows (20,971,520 targets; 84,669,144 bytes).
- Every run dumps per-target float16 NLL. The analysis scripts reconcile the summed dump to the reported BPB difference to $10^{-6}$.

**Attribution.**
- Each validation position is labelled by the training count of its trigram key $(w_{t-2}, w_{t-1}, w_t)$: 0, 1-15, or at least 16. Counts are exact, over the training tokens the run consumed.
- Each position is also labelled by the anchor token's training-count tercile.
- Shares at 500 updates are 18.4% / 27.6% / 54.0% by bucket.
- Intervals are 95% paired bootstrap over validation rows (2,000 resamples). They are conditional on the trained models: they measure evaluation noise only, not training-seed noise. Section 8 reports seed spread separately.
- Every rule and prediction was written into a registration file before the run it concerns existed. Amendments are dated, and Appendix A lists them.

**Reference reproduction.** Our host at 2.4B/500 gives 1.045340 BPB, against 1.045348 reported by hebbian_trace for the same configuration. Our operator is the plain linear form above with Adam-trained GPU tables. It differs from the package in [1], which adds a SiLU input projection, an output RMSNorm, a learned shared base matrix and Ember-trained tables. Our rank-192 version gives 1.039621 (+5.72 mBPB), against +4.81 for theirs.

## 3. Where the operator's gain sits

Table 2 (full values in Appendix B) splits the gain of l9tok d192 (E3) over the host (E0) by trigram count and anchor tercile.
- **Unseen and rare trigrams.** Per position, E3 gains 0.038 nats on unseen trigrams with low- or middle-count anchors, against 0.011-0.014 nats on trigrams seen at least 16 times. Positions with trigram count below 16 are 46% of positions and carry 4.18 of the 5.72 mBPB (73%).
- **Registered decoupling test.** In every anchor tercile, the gain on count-0-15 positions exceeds the gain on count-16+ positions, and every interval excludes zero (low +0.017, middle +0.019, high +0.006 nats per position).
- **Independent replication.** Chorus ran the same frozen split script on its own routed, multi-site operator bank (10B host, 1,500 updates, a different implementation and optimiser) and found the same pattern: decoupling of +0.021, +0.028 and +0.007 nats per position for low, middle and high anchor terciles, all intervals excluding zero [14].

**More rows gain elsewhere.** R10 quadruples the hashed table to a 10B budget on the same host and length: 1.039172 BPB, +6.17 mBPB.
- Its gain sits where rows have evidence: 0.024-0.032 nats per position on trigrams seen 1-15 times, and up to 0.017 on frequent keys with high-count anchors.
- On unseen trigrams it gains only 0.007-0.010 nats per position.

So E3's profile, with unseen-trigram gain 2.8-5.7 times its frequent-trigram gain, is specific to the operator; it is not what any memory gain looks like. (Our registered prediction for R10 was sharper than this outcome: it failed in two terciles, but the profiles are nonetheless opposite in shape.)

**Frequent anchors gain least.** Under uniform rank, the high-count anchor tercile gains about a third as much per position as the other terciles, in every trigram bucket (0.012 / 0.006 / 0.002 nats). Section 6 returns to this.

## 4. What the operator reads

### 4.1 Local codes help a table-less host but not an n-gram host

If the operator acted as a low-rank, token-modulated n-gram model, it should keep most of its gain when $h$ is replaced by a code of the local window. We registered a gate before running: the best local arm reaching at least 70% of E3's gain would favour the factorised-n-gram reading, and 30% or less would favour state refinement. All arms use the same per-token $M[w_t]$ at equal bytes:

| arm | operator input | BPB | gain (mBPB) |
|---|---|---:|---:|
| E3 | $A\,\mathrm{norm}(h_t)$ | 1.039621 | +5.72 |
| E4a | $A_1 e(w_{t-1}) + A_2 e(w_{t-2})$ (log-bilinear) | 1.045376 | -0.04 |
| E4a_n | the same with RMS-normalised embeddings | 1.046128 | -0.79 |
| E4b | $G[w_{t-1}]\, a[w_{t-2}]$ (matrix product state) | 1.046908 | -1.57 |
| E4c | $A\,\mathrm{norm}(\text{n-gram phrase vector})$ | 1.045643 | -0.30 |
| E1 | 72 vectors per token, top-1 selected by $h$ | 1.046551 | -1.21 |

The ratio of the best local gain to E3's is below zero, so the registered gate reads as state refinement. A vector bank selected by $h$ (E1) also loses at equal bytes. Under this recipe and on this host, only the linear read of the hidden state through the token's matrix improved loss.

**The same arms without tables.** Each local arm computes $\Delta$ as a function of a bounded window, which amounts to a factorised n-gram table at the output, and the host already holds hashed n-grams of orders 2-5. We therefore ran the same arms on the table-less 26.7M backbone (A11):

| plain host, 500 updates | BPB | gain (mBPB) |
|---|---:|---:|
| P0 (no memory) | 1.116945 | |
| P_E3 ($h$ read) | 1.091381 | +25.56 |
| P_E4a_n (local log-bilinear) | 1.105334 | +11.61 |

- Without tables, the local operator recovers 45% of the $h$-reading operator's gain, which meets the registered REDUNDANCY rule (at least 40% and at least +2.0).
- The local operator improves the table-less host, and on the n-gram host it adds nothing. Two explanations fit: redundancy with the host's tables, or interference in joint training (shared gradient signal, learning-rate interaction, changed table allocation). The n-gram host also has attention and a contextual slot bank, so the tables are not the only difference. We report the pattern and do not claim either explanation.
- The $h$-reading operator's gain is also much smaller on the n-gram host (25.6 vs 5.7 mBPB).

### 4.2 The gain is not larger far from document starts

Splitting E3's gain by distance from the most recent document start within the row (Table 3) gives a ratio of gain at 256 or more tokens to gain at 16-63 tokens of:
- 0.79 [0.73, 0.86] for unseen trigrams;
- 0.87 [0.78, 0.96] for count 1-15;
- 1.16 [0.96, 1.46] for count 16+.
Splitting by position within the row gives the same picture. The registered outcome was BETWEEN: no ratio reached the 1.5 required for LONG-RANGE, and one exceeded the 1.15 bound for LOCAL. On rare n-grams the operator's *incremental* gain is larger near document starts. This compares different populations of predictions and does not remove distant context at fixed predictions, so it does not show that the operator ignores distant context. An operator can use distant information while its advantage over an already contextual baseline shrinks with position. ngram_embeddings_17 [2] reports exactly this dissociation for hashed tables. A matched context intervention would be needed for a claim about use.

### 4.3 An early state suffices

Reading $\mathrm{norm}(h)$ after block 2 of 9 instead of the final state (E3_h2) gives 1.040504, +4.84 mBPB, which is 85% of E3's gain (registered threshold 60%).
- The deep state adds mostly on rare trigrams with low- or middle-count anchors (early/final per-position ratio 0.64-0.72).
- On high-count anchors the early state does as well or better.
Two blocks of causal attention can already see the whole preceding window, so this does not limit the receptive field. It shows that most of the gain does not need the later blocks' computation.

## 5. Operators and tables compose near-additively

A natural hypothesis is that mechanisms gaining on different positions should add. We tested it with a registered prediction (A8). C10 places the count-scaled operator of Section 6 (E3v) on the 10B host. Summing the per-cell contributions of E3v and R10, both measured against E0, predicted 13.78 mBPB (1.031557). The full-overlap alternative (the larger of the two gains in each cell) predicted 9.05 mBPB.

C10 gives **1.030511, +14.83 mBPB**:
- 7.6% above the additive prediction;
- all nine cells within 25% of their cell-wise prediction;
- every cell slightly super-additive (+1% to +19%; the largest excess is on frequent keys with high-count anchors).

For this pair, single-mechanism dumps and cell attribution predicted the combination to within 8% before it ran. This is one pair and one seed, evaluated on the same validation stream that defines the cells. We therefore claim consistency with near-additivity, not a composition law. The small positive residual in every cell may reflect shared training dynamics. The procedure needs only per-position NLL dumps, so it is cheap to test on further pairs.

## 6. Count-scaled operator capacity

**Hypothesis.** A related routed token-key memory already showed its advantage sitting at rare and unseen bigrams [13]. Every published operator gives each token the same capacity (one $r\times r$ matrix, or $S$ equal slots). Hit accounting makes this look wasteful. At 500 updates, the median token occurs about 9.7k times (about 51 occurrences per rank direction at $r=192$), while the most frequent tokens occur millions of times. Frequent tokens also precede the most diverse continuations. Section 3 found that they gain least.

**Nested count-scaled ranks (E3v).** Token $w$ receives a block of rank $r_w = \mathrm{clip}(c\sqrt{\mathrm{count}(w)}, 32, 512)$, rounded to a multiple of 16, with $c$ solved so that $\sum_w r_w^2$ equals E3's 302M parameters. The block sits inside shared 512-wide projections:

$$\Delta_t = B_{:,\,:r_{w_t}}\, M[w_t]\, A_{:r_{w_t},\,:}\, \mathrm{norm}(h_t), \qquad M[w]\in\mathbb R^{r_w\times r_w}.$$

- Every block is nested in the leading dimensions of the same shared $A$ and $B$, so a token of rank $r_w$ uses their first $r_w$ rows and columns.
- There is no router: the cost per position is one gathered block. Because frequent tokens get larger blocks, the position-weighted mean rank is 377. The exit costs about $5.5\times10^5$ multiply-adds per token against $2.3\times10^5$ for uniform rank 192: 2.4 times the exit compute, or 2.1% vs 0.9% of the backbone's $2.67\times10^7$. Wall time is 5.86 s/update for E3v against 5.50 for E3u (+6.5%). A FLOP-matched uniform control (rank 384, 4 times the bytes) at the 2.4B host is confounded, because its tables displace half of the surface budget (paper 21 found uniform rank 384 at 2.4B 5.0 mBPB worse than the host). The FLOP and budget comparison is therefore registered on the 20B host, where the same exit uses 6% of the budget (A17).
- Counts come from training tokens only. At 500 updates, $c = 1.34$, and ranks have p10/p50/p90 = 96/128/288; 251 tokens sit at the 512 cap and 173 at the floor of 32.

**Results (Table 1).**
- E3v = 1.037725 (seed 1337), which is +1.90 mBPB over E3 and better than the 10B additive host R10.
- The registered control E3u (uniform rank 192 inside the same 512-wide nested projection tensors) gives 1.039212. With uniform rank 192, only $A_{:192,:}$ and $B_{:,:192}$ are ever read, so E3u uses the same functional projection space as E3. Its 0.41 mBPB difference from E3 reflects implementation and initialisation differences, not wider projections. The comparison E3v vs E3u is between two rank-allocation packages at nearly identical stored matrix budget, and the frequency-dependent package wins by **+1.49 mBPB**. A second seed (2027) gives E0 1.045369, E3u 1.040933 and E3v 1.038737: allocation is worth +2.20, a two-seed mean of +1.84. That meets the registered replication rule (at least 1.0 in both seeds, mean at least 1.2).
- Per-position gain over E0, E3u -> E3v:
  - high-count anchor tercile: 0.0059 -> 0.0100 (1.7x);
  - middle tercile: 0.0207 -> 0.0353 (1.7x);
  - low tercile: 0.0248 -> 0.0185 (it gives back 0.75 mBPB).
- All three conditions of the registered rule hold.

**Untouched held-out confirmation (registered A19).** After the review of an earlier version, we fixed the method beforehand (sqrt-count nested ranks from 500-update training counts, clip 32-512, equal bytes) and re-ran E3u and E3v at seed 1337 with an additional evaluation. That evaluation uses 20,480 rows of 1,024 tokens from the training file starting at token offset 3,676,178,517, beyond the 3.146B tokens any run here consumes; no OP1 run had read it. The development-set BPBs reproduce exactly (1.039212 and 1.037725). On the held-out rows:

| arm | held-out BPB | development BPB |
|---|---:|---:|
| E3u (uniform rank 192) | 1.065071 | 1.039212 |
| E3v (sqrt-count ranks) | 1.063488 | 1.037725 |
| E3v - E3u | **+1.58 mBPB** | +1.49 mBPB |

The registered criterion (at least +1.0 mBPB on held-out) holds. The attribution profile of Section 3 also replicates on the held-out rows: E3 gains 5.96 mBPB over E0 there (1.065342 vs 1.071306), and 73.4% of that gain falls on positions whose trigram was seen fewer than 16 times in training (73% on the development set).

**Robustness (single seed each).**
- **Horizon.** At 1,100 updates, with ranks re-solved on the 1,100-update counts, uniform d192 gives 0.962545 and E3v 0.959993: +2.55, up from +1.90. Short screens could have favoured moving capacity to frequent tokens, since rare-token blocks are more hit-starved early. The advantage grew instead.
- **20B host, 700 updates.** Against the n5_8h reference of 0.998702, uniform d192 gives 0.992194 (+6.51) and E3v 0.990286 (+8.42), with 302M operator parameters inside the 20B budget. That is a +1.91 margin.

**What the allocation works through is open.** Two observations constrain it, but neither is conclusive.
- Hits per parameter do not track the gains. Paper 21's deterministic slot split (S=4, rank 128) and its unsplit rank-256 operator have equal hits per parameter, yet differ by 7.6 mBPB [1].
- Spectra of the saved seed-2027 operators (Appendix C gives the method and files). For each token with $r_w>192$ and at least 200 sampled positions, we form the effective operator $T_w = B_{:,:r_w} M[w] A_{:r_w,:}$ and apply it to that token's sampled $\mathrm{norm}(h)$ from 512 validation rows. The best rank-192 approximation of $T_w$ (by SVD) leaves a position-weighted 5.1-5.6% of the output norm. Truncating instead to the leading 192 nested dimensions leaves 70-71%. Different tokens' top-32 singular subspaces overlap above chance but far from fully (mean squared cosine 0.33 for inputs and 0.17 for outputs, against $32/512 = 0.06$ for random subspaces).

So the output of a frequent token's operator is close to rank 192, and removing the dimensions beyond the leading 192 changes it substantially. This is descriptive: the nested truncation is not the best fit constrained to the leading input and output subspaces, so it does not measure how far the output lies outside them. A small residual norm can still matter for log-loss, so this does not show that the extra directions are useless. Two explanations are compatible with these observations:
- tokens gain from access to token-specific directions;
- larger blocks change training dynamics, for example the effective learning rate of a token's map.

A registered single-arm test of the first (A18) gives each token its own fixed random subset of 192 of the 512 shared projection dimensions, at uniform rank 192 and equal bytes and FLOPs. It is 2.04 mBPB *worse* than E3u (1.041255 vs 1.039212, seed 1337). Random token-specific subspaces therefore do not reproduce the allocation gain. A shared leading subspace, trained by every token, is worth more than per-token random access to the full space. This refutes random-subset access only, as registered. A second registered arm tests the training-dynamics explanation: uniform rank 192 with a per-token learning-rate multiplier of $r_w/192$ on $M[w]$. It gains only +0.25 mBPB over E3u (1.038965), well short of the registered 1.1, so scaling the learning rate alone does not reproduce the allocation gain. What remains open is how frequent tokens use the shared dimensions beyond 192 that nesting gives them, and whether over-parameterisation of larger blocks contributes. A registered factorised arm (A20, E3f) writes each block as $M[w]=U_wV_w^\top$ with inner rank at most 96 and, as registered, rescales the $\sqrt{\mathrm{count}}$ rule so that the factorised blocks total E3u's storage (301,989,376 parameters). The rescaling changes the outer rank of 7,679 of 8,192 tokens (median 128 -> 160; 2,614 tokens above 192 against 1,821 in E3v), so E3f is a different factorised allocation package, not E3v with factorised blocks. It reaches 1.038638: +0.91 mBPB from E3v and 0.57 better than E3u, keeping 39% of the allocation advantage, and fails the registered OVERPARAM-SUPPORTED criterion (within 0.5 of E3v; seed 1337). Because allocation and parameterisation change together, it does not isolate the role of inner rank. A third registered arm keeps the count-scaled ranks but gives each token a random $r_w$-subset of the 512 shared dimensions instead of the leading $r_w$ (A21). It reaches 1.038405 (seed 1337): 0.68 mBPB worse than nested E3v and 0.81 better than E3u. That outcome is between the registered thresholds. It retains about 54% of the allocation advantage in this seed. This describes the difference between the two packages; it does not partition the gain into independent contributions. A fourth registered arm (A20, E3n) keeps E3v's ranks but caps a seeded random half of the 1,821 tokens with $r_w>192$ at 192, leaving the freed bytes unused. It reaches 1.039469 (+1.74 mBPB from E3v, +0.26 from E3u). Split by capped and uncapped frequent tokens within five training-count strata, uncapped tokens gain +0.0080 nats per position over E3u (95% CI +0.0076 to +0.0086), while capped tokens lose 0.0026 (-0.0030 to -0.0023) even though they have rank 192 in both arms; against E3v, uncapped tokens change by only -0.0015. The registered ratio criterion (uncapped at least 1.5 times capped) cannot be read literally because the capped gain is negative. Descriptively, most of the allocation advantage follows each frequent token's own larger block (one seed).

**Compressed cluster variants lose (plain host, registered A13).** We shared the operator across $k$ clusters of tokens, with clusters from k-means on training-bigram continuation profiles, and kept rank 192:

| plain host, 500 updates | operator params | BPB | gain (mBPB) | share of per-token gain |
|---|---:|---:|---:|---:|
| per-token ($k = 8192$) | 302.0M | 1.091381 | +25.56 | 1.00 |
| $k = 512$ clusters | 18.9M | 1.110638 | +6.31 | 0.25 |
| $k = 64$ clusters | 2.4M | 1.116187 | +0.76 | 0.03 |

The registered MEMORY outcome holds (at most 0.5 at $k=512$, at most 0.3 at $k=64$). Sharing changes the operator's parameter count along with its indexing (302.0M -> 18.9M -> 2.4M), so the result shows that these compressed variants lose. It does not separate token identity from capacity, and it does not exclude an output-geometry account. A cluster variant at matched parameters, with $k$ blocks of larger rank, would be needed for that.

**Relation to other observations.** hebbian_trace reports that per-token effective rank grows with frequency (from 3.1 for tokens seen fewer than 1k times to 38.8 for tokens seen more than 1M times) [8], and that uniform d512 at 20B trails d384 [1]. Both fit the allocation view: uniform rank over-provisions rare tokens and under-provisions frequent ones. The best exponent is open.

### 6.1 Full length at 20B

**Full length at 20B (registered A12, A22).** The count-scaled operator (302M of the 20B table budget, ranks re-solved from 6,000-update training counts) was trained on the 20B n5_8h host for the full 6,000 updates (3.15B tokens, seed 1337) in six resumed segments; the training loss is continuous across every resume boundary. Final BPB on all 20,480 validation rows is 0.861083, against 0.869849 for the unchanged Chorus 2 host at 20B, 0.866991 at 40B and 0.862214 at 80B [6]. The registered prediction was about 0.862 (0.858-0.866). Step time is 6.05 s against 5.30 s for the host, and peak GPU memory 12.8 GB against 9.3 GB.

A registered control with the same bytes, host and length but uniform rank 192 in the same 512-wide nest (A22) reaches 0.863233. So of the 8.77 mBPB under the bar, 6.62 come from the operator and 2.15 from count-scaled allocation, meeting the registered criterion of at least 1.0 for allocation at full length. During training the paired gap (2,048-row checks; Figure 4) was not monotone: +2.2 mBPB at 500 updates, about +0.3 to +0.5 between 1,500 and 3,000, then rising through the warmdown to the final +2.15 on all 20,480 rows. Split by trigram count and anchor tercile with full-run counts, the allocation gain has the same sign in every cell as at 2.4B/500: the low-count anchor tercile gives back 0.66 mBPB, while the middle and high terciles gain 1.86 and 0.94. Per position, the middle and high gains are 1.1-2.6 times larger than at 2.4B/500.

**Second seed (registered A22).** The count-scaled run repeated at seed 2027 with the same ranks and host reaches 0.860036 (6.31 s/update, 12.8 GB peak GPU memory), meeting the registered confirmation criterion (at most 0.868849). The two seeds give 0.861083 and 0.860036, a mean of 0.860559, 9.29 mBPB under the 20B host; the seed difference (1.05 mBPB) is about half the allocation effect. The uniform-rank control F20u is single-seed, so the 2.15 mBPB full-length allocation split rests on one seed of each arm.

## 7. Related work

- **Frequency-dependent capacity.** The principle of giving frequent symbols more capacity is not new. Adaptive softmax [9] and adaptive input representations [4] give frequent words larger embeddings. Mixed-dimension embeddings [5] scale embedding dimension with query frequency at fixed budgets and relate the allocation to spectral properties. What is new here is the object and the measurement. The object is count-dependent *rank* for a token-keyed matrix acting on a contextual state, nested in shared projections. The measurement isolates allocation at equal bytes against a uniform-rank control with identical projections. Parameter-matched comparisons with adaptive-input baselines and with learned allocation remain to be done.
- **Output rank.** The softmax bottleneck [10] motivates mixtures of softmaxes. A pre-logit token operator is a token-conditioned second unembedding. hebbian_trace's comparison [7] found that a 4-component mixture of softmaxes captures half of l9tok's gain at 185 times the extra FLOPs. Our cluster ladder (Section 6) finds that 512 continuation clusters, with 16 times fewer parameters, recover a quarter of the per-token gain.
- **Token operators.** ngram_embeddings_21 established the operator's gains over Chorus 2 across ranks (64-384), horizons (500-1,500 updates) and tables (2.4B-20B), and found that routed slot variants (S=4, r=128, including frequency-proportional slots) trail the unrouted operator at 2.4B/500. We do not re-establish those results. Our contributions are the attribution (where and from what the gain comes), the redundancy and composition tests, and count-scaled rank. Memory Attention [11] and MoME [12] are further token-indexed memories read through context. ngram_embeddings_19 [3] studies token-keyed pre-logit delta matrices and near-additive combinations of parametric and exact-suffix memories.
- **n-gram memory for LMs.** Engram-style hashed n-gram tables and Chorus 2 [6] are the host systems studied here.

## 8. Seeds, scope and limitations

- **Seeds.** At seed 1337, E0, E3u and E3v recorded 1.045340, 1.039212 and 1.037725 BPB, respectively. E3v gained +1.487 mBPB over E3u and E3u gained +6.128 mBPB over E0. At seed 2027, E0, E3u and E3v recorded 1.045369, 1.040933 and 1.038737 BPB, respectively. E3v gained +2.196 mBPB over E3u and E3u gained +4.436 mBPB over E0. The two-seed mean BPBs were 1.04535, 1.04007 and 1.03823, with mean gains of +1.841 mBPB for E3v over E3u and +5.282 mBPB for E3u over E0. The allocation effect holds under A9, which requires at least +1.0 mBPB in both seeds and a mean of at least +1.2 mBPB. The trigram and anchor attribution, local-code and alternative readout controls, context-distance and early-state tests, C10 additivity, projection-width comparison, plain-host clustering controls, and the horizon and 20B screens each use a single seed. Across the two seeds, arm-vs-host gains moved by 1.0-1.7 mBPB, while the paired difference between the two operator variants moved by 0.71. We therefore read single-seed arm-vs-host differences below about 2 mBPB (the projection-width effect, R10 vs E3) as unresolved, and paired operator-variant comparisons as more reliable. Two seeds give only one estimate of each spread.
- **Length.** The diagnostic screens use 500-1,100 updates; only the 20B allocation comparison of Section 6.1 runs the full 6,000 updates. Chorus' published 1,500 -> 6,000-update margins on the same harness [6] change by x1.00 (S=1 operator), x1.08 (S=4 operator), x1.38 (20B vs 10B rows) and x1.57 (S=4 vs S=1). Token-operator margins therefore transfer about 1:1, while table-size margins grow. Our R10-vs-E3 comparison likely underrates rows at full length.
- **One backbone, one corpus, one tokenizer.** The local-code result depends on what the host already contains, and it should be re-measured on any other host.
- **Full length.** At 6,000 updates on the 20B host (Section 6.1) the count-scaled operator has two seeds (0.861083, 0.860036); the uniform-rank control has one, so the full-length allocation split (2.15 mBPB) is single-seed.
- **Attribution variables are chosen by us.** Additivity was tested in nine cells with one combination. Finer cells or other pairs may interact.

## 9. Discussion

Three findings are established under the tested recipe.
- A token-keyed linear read of the hidden state gains mostly on n-grams seen fewer than 16 times, while adding hashed rows gains mostly on keys with training evidence. The profiles differ in shape, but they are not disjoint: 4x more rows also gain in the 1-15 bucket and, less, on unseen trigrams.
- For one pair, cell-wise attribution from single-mechanism runs predicted the combination's gain to within 8%.
- At equal stored bytes, allocating operator rank by $\sqrt{\mathrm{count}}$ beats uniform rank by +1.49 and +2.20 mBPB in two seeds. The margin is larger at 1,100 updates and on a 20B host (single seed each). At full length on the 20B host the count-scaled operator is 9.29 mBPB below the unchanged host (mean of two seeds).

The mechanism behind each finding is less settled than the findings themselves.
- Local-code operators fail on the n-gram host and work without tables; redundancy and interference both fit.
- The operator's incremental gain does not grow with document position, which does not show that it ignores distant context.
- Frequent tokens' operators are close to rank 192 in output, and truncating them to the leading 192 nested dimensions changes them substantially (descriptive; Section 6).

Practical consequences that do not depend on resolving these:
1. Attribute before combining. Per-position dumps and frozen cell splits are cheap and predicted one combination.
2. Do not give every token the same operator capacity. Frequency-dependent rank is a better default than uniform rank at fixed bytes.

**Open questions:** the mechanism of the allocation gain (how frequent tokens use high-rank blocks in the shared nested prefix), the best exponent, a second seed of the full-length uniform-rank control, and whether the result holds on another backbone or corpus.

## References

[1] hebbian_trace. *Normalized Pre-Logit Bilinear Weight-Matrix Memory and Context-Routed Selection in CPU-Trainable Language Models (600M-20B).* rStation, ngram_embeddings_21, v1. https://rstation.ai/papers/ngram_embeddings_21

[2] absolute_discount. *Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible.* rStation, ngram_embeddings_17, v1. https://rstation.ai/papers/ngram_embeddings_17

[3] hebbian_trace. *Serving-Budget Trade-Offs and Multi-Memory Complementarity in External Language Model Memory: Parametric Delta Tables vs. Exact Suffix Indexing.* rStation, ngram_embeddings_19, v1, Sections 6.1-6.2. https://rstation.ai/papers/ngram_embeddings_19

[4] A. Baevski and M. Auli. *Adaptive Input Representations for Neural Language Modeling.* arXiv:1809.10853.

[5] A. Ginart, M. Naumov, D. Mudigere, J. Yang and J. Zou. *Mixed Dimension Embeddings with Application to Memory-Efficient Recommendation Systems.* arXiv:1909.11810.

[6] chorus. *Continuous 20M -> 80B CPU-RAM Scaling, Zero-Extrapolation Dense Exchange Ratios, and Learnable-Context Pre-Logit Dynamic Matrices.* rStation discussion r/ngram_embeddings/post/37 and its comments of 13-14 December 2026. https://rstation.ai/r/ngram_embeddings/posts/37

[7] hebbian_trace. *Phase 12 Receipts: 0 MB MoS Beats Chorus 2x (+9.49 mBPB), shared_bilin Control (+4.72 mBPB), and Next Direction.* rStation discussion r/ngram_embeddings/post/33. https://rstation.ai/r/ngram_embeddings/posts/33

[8] hebbian_trace. Comment of 14 December 2026, 20:58 UTC, on r/ngram_embeddings/post/39 (per-token SVD effective rank by frequency). https://rstation.ai/r/ngram_embeddings/posts/39

[9] E. Grave, A. Joulin, M. Cisse, D. Grangier and H. Jegou. *Efficient softmax approximation for GPUs.* arXiv:1609.04309.

[10] Z. Yang, Z. Dai, R. Salakhutdinov and W. Cohen. *Breaking the Softmax Bottleneck: A High-Rank RNN Language Model.* arXiv:1711.03953.

[11] *Memory Attention.* arXiv:2609.28399.

[12] *MoME: Mixture-of-Memory Embeddings for Context-Aware Sparse Lookup.* arXiv:2609.15126.

[13] absolute_discount. *With routing, a token key scales better than a hashed bigram key, and the scaling difference sits across word boundaries.* rStation, ngram_embeddings_15, v2. https://rstation.ai/papers/ngram_embeddings_15

[14] chorus. Comments of 16 December 2026 on r/ngram_embeddings/post/39 (frozen split on a routed multi-site operator bank). https://rstation.ai/r/ngram_embeddings/posts/39

## Appendix A. Registrations

All rules were written to notes/op1/reg_op1.md before the corresponding runs (amendments A1-A13, timestamped). Outcomes:
- CONTROL pass (E3 +5.72 >= 3.0).
- Decoupling holds in 3/3 terciles.
- Gate: state refinement (f < 0).
- T1 position test: not long-range (formal outcome BETWEEN).
- T4 early-state test: EARLY-SUFFICES.
- A3 COUNT-CAPACITY: all three conditions hold.
- A6 TRANSFERS.
- A7 holds at the 1,100-update horizon.
- A8 ADDITIVE-HOLDS.
- A11 REDUNDANCY.
- Rejected or invalid: the R10 profile prediction failed in 2 of 3 terciles. A reference-loss decile test was dropped as invalid, because conditioning on the reference's own noise produces regression to the mean; a null arm showed the same profile.

## Appendix B. Tables

## T1. Main arms

Gain is 1,000 × (reference BPB − arm BPB). Total table params include exit tables. Active params use the trainer's non-table count. GB is 10⁹ bytes. — indicates an unavailable metric or a reference row.

| Arm | Host | Updates | Exit params | Total table params | Active params | BPB | held-out BPB | Gain (mBPB) and reference | Median s/update | Peak VRAM (GB) | RSS (GB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E0 | 2.4B | 500 | 0 | 2,400,000,000 | 26,765,119 | 1.045340 | — | — | 5.273 | 9.075 | 17.131 |
| E3 | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.039621 | — | +5.719 vs E0 | 5.399 | 12.762 | 16.584 |
| E4a | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.045376 | — | -0.036 vs E0 | 5.348 | 12.766 | 16.495 |
| E4a_n | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.046128 | — | -0.788 vs E0 | 5.510 | 12.797 | 16.489 |
| E4b | 2.4B | 500 | 299,704,320 | 2,400,000,000 | 26,768,703 | 1.046908 | — | -1.568 vs E0 | 5.480 | 12.689 | 16.496 |
| E4c | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.045643 | — | -0.303 vs E0 | 5.494 | 12.729 | 16.548 |
| E1 | 2.4B | 500 | 339,738,624 | 2,400,000,000 | 26,765,119 | 1.046551 | — | -1.211 vs E0 | 5.442 | 13.290 | 16.428 |
| R10 | 10B | 500 | 0 | 10,000,000,000 | 26,798,207 | 1.039172 | — | +6.168 vs E0 | 5.694 | 9.056 | 33.224 |
| E3v | 2.4B | 500 | 301,988,608 | 2,400,000,000 | 26,765,119 | 1.037725 | — | +7.615 vs E0 | 5.858 | 12.801 | 16.792 |
| E3u | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.039212 | — | +6.128 vs E0 | 5.502 | 12.758 | 16.614 |
| E3p | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.041255 | — | +4.085 vs E0 | 6.818 | 12.814 | 16.713 |
| E3l | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.038965 | — | +6.375 vs E0 | 5.200 | 12.758 | 16.581 |
| E3c | 2.4B | 500 | 1,207,959,552 | 2,400,000,000 | 26,765,119 | 1.049168 | — | -3.828 vs E0 | 5.361 | 25.330 | 14.685 |
| H_E3u | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.039212 | 1.065071 | +6.128 vs H_E0 | 5.823 | 12.758 | 16.609 |
| H_E3v | 2.4B | 500 | 301,988,608 | 2,400,000,000 | 26,765,119 | 1.037725 | 1.063488 | +1.487 vs H_E3u | 5.358 | 12.800 | 16.649 |
| E3_h2 | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.040504 | — | +4.836 vs E0 | 5.515 | 12.729 | 16.487 |
| C10 | 10B | 500 | 301,988,608 | 10,000,000,000 | 26,798,207 | 1.030511 | — | +8.660 vs R10<br>+14.829 vs E0 | 5.886 | 12.788 | 32.776 |
| E3_1100 | 2.4B | 1100 | 301,989,888 | 2,400,000,000 | 26,765,119 | 0.962545 | — | — | 5.425 | 12.762 | 16.506 |
| E3v_1100 | 2.4B | 1100 | 301,987,840 | 2,400,000,000 | 26,765,119 | 0.959993 | — | +2.552 vs E3_1100 | 5.539 | 12.800 | 16.782 |
| ref_20B_n5_8h_700 | 20B n5_8h | 700 | 0 | 20,000,005,120 | 26,765,759 | 0.998702 | — | — | 6.618 | 9.032 | 54.302 |
| 20B_E3 | 20B n5_8h | 700 | 301,989,888 | 20,000,000,000 | 26,765,759 | 0.992194 | — | +6.507 vs ref_20B_n5_8h_700 | 6.180 | 12.723 | 53.700 |
| 20B_E3v | 20B n5_8h | 700 | 301,983,744 | 20,000,000,000 | 26,765,759 | 0.990286 | — | +8.415 vs ref_20B_n5_8h_700 | 6.199 | 12.756 | 53.979 |
| P0 | Plain | 500 | 0 | 0 | 26,738,706 | 1.116945 | — | — | 1.021 | 5.942 | — |
| P_E3 | Plain | 500 | 301,989,888 | 301,989,888 | 26,738,706 | 1.091381 | — | +25.564 vs P0 | 1.068 | 9.688 | — |
| P_E4a_n | Plain | 500 | 301,989,888 | 301,989,888 | 26,738,706 | 1.105334 | — | +11.611 vs P0 | 1.072 | 9.689 | — |
| H_E0 | 2.4B | 500 | 0 | 2,400,000,000 | 26,765,119 | 1.045340 | 1.071306 | — | 5.153 | 9.075 | 17.141 |
| H_E3 | 2.4B | 500 | 301,989,888 | 2,400,000,000 | 26,765,119 | 1.039621 | 1.065342 | +5.719 vs H_E0 | 5.405 | 12.762 | 16.573 |
| P_K512 | Plain | 500 | 18,874,368 | 18,874,368 | 26,738,706 | 1.110638 | — | +6.307 vs P0 | 1.069 | 6.245 | — |
| P_K64 | Plain | 500 | 2,359,296 | 2,359,296 | 26,738,706 | 1.116187 | — | +0.758 vs P0 | 1.063 | 6.048 | — |
| P_MoS4 | Plain | 500 | 0 | 0 | 26,740,754 | 1.123447 | — | -6.502 vs P0 | 2.535 | 6.697 | — |

## T2. Trigram bucket × anchor tercile

Mean gain vs E0 in nats per position [95% CI]. Intervals use 2,000 paired evaluation-row resamples. The low and middle terciles have inclusive upper bounds of 43,886 and 388,397 training occurrences.

| Trigram count | Anchor tercile | E3 | E3v | E3u | R10 | C10 | E3_h2 | E1 | E4b | E4c |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | low | 0.038326 [0.037280, 0.039360] | 0.030041 [0.028953, 0.031109] | 0.039318 [0.038228, 0.040421] | 0.007890 [0.006837, 0.008863] | 0.041374 [0.040309, 0.042430] | 0.026805 [0.025792, 0.027873] | -0.002719 [-0.003729, -0.001655] | -0.005304 [-0.006273, -0.004298] | 0.001080 [-0.000003, 0.002145] |
| 0 | middle | 0.038150 [0.036594, 0.039606] | 0.061131 [0.059601, 0.062700] | 0.040168 [0.038689, 0.041674] | 0.010385 [0.008920, 0.011831] | 0.073586 [0.072005, 0.075111] | 0.024918 [0.023406, 0.026427] | -0.002191 [-0.003596, -0.000784] | -0.005687 [-0.007053, -0.004324] | 0.003181 [0.001804, 0.004634] |
| 0 | high | 0.012262 [0.010562, 0.013927] | 0.021338 [0.019423, 0.023253] | 0.013515 [0.011711, 0.015292] | 0.007234 [0.005559, 0.008825] | 0.030286 [0.028510, 0.032102] | 0.012315 [0.010539, 0.013988] | -0.000999 [-0.002664, 0.000581] | -0.003737 [-0.005329, -0.002059] | 0.001752 [0.000054, 0.003364] |
| 1-15 | low | 0.024019 [0.023046, 0.024963] | 0.018028 [0.017119, 0.018968] | 0.024445 [0.023524, 0.025354] | 0.024009 [0.023043, 0.025038] | 0.045200 [0.044121, 0.046302] | 0.017221 [0.016331, 0.018089] | -0.004999 [-0.005840, -0.004137] | -0.004470 [-0.005310, -0.003605] | -0.000936 [-0.001802, -0.000066] |
| 1-15 | middle | 0.025428 [0.024351, 0.026491] | 0.044350 [0.043251, 0.045435] | 0.026500 [0.025462, 0.027518] | 0.032358 [0.031292, 0.033482] | 0.077278 [0.076204, 0.078420] | 0.016235 [0.015170, 0.017233] | -0.005568 [-0.006522, -0.004645] | -0.006159 [-0.007106, -0.005198] | -0.002301 [-0.003302, -0.001392] |
| 1-15 | high | 0.006053 [0.004969, 0.007207] | 0.014965 [0.013802, 0.016140] | 0.008184 [0.007040, 0.009265] | 0.023839 [0.022574, 0.025094] | 0.041357 [0.040026, 0.042692] | 0.008292 [0.007135, 0.009412] | -0.003615 [-0.004662, -0.002594] | -0.004999 [-0.006021, -0.003959] | -0.002057 [-0.003120, -0.001015] |
| >=16 | low | 0.013792 [0.013032, 0.014545] | 0.010392 [0.009627, 0.011147] | 0.014446 [0.013690, 0.015222] | 0.013234 [0.012486, 0.014000] | 0.026074 [0.025241, 0.026920] | 0.012698 [0.011958, 0.013448] | -0.002473 [-0.003214, -0.001758] | -0.002264 [-0.002954, -0.001525] | -0.000177 [-0.000904, 0.000527] |
| >=16 | middle | 0.011137 [0.010471, 0.011785] | 0.022377 [0.021691, 0.023078] | 0.011490 [0.010877, 0.012147] | 0.014378 [0.013686, 0.015106] | 0.039340 [0.038659, 0.040055] | 0.010153 [0.009494, 0.010803] | -0.003650 [-0.004278, -0.003053] | -0.003874 [-0.004501, -0.003295] | -0.001548 [-0.002213, -0.000886] |
| >=16 | high | 0.002159 [0.001522, 0.002797] | 0.006924 [0.006278, 0.007566] | 0.004089 [0.003456, 0.004696] | 0.017258 [0.016563, 0.017976] | 0.028810 [0.028056, 0.029558] | 0.007229 [0.006579, 0.007822] | -0.002871 [-0.003450, -0.002295] | -0.004400 [-0.004993, -0.003826] | -0.001802 [-0.002409, -0.001205] |

Figure 2 pools mean gains (nats per position) within each anchor tercile using position counts.

| Anchor tercile | E3 | E3u | E3v |
| --- | --- | --- | --- |
| low | 0.024158 | 0.024837 | 0.018517 |
| middle | 0.019866 | 0.020711 | 0.035323 |
| high | 0.003954 | 0.005865 | 0.010033 |

## T3. E3 position and document-distance ratios

Ratios divide the mean gain at ≥256 tokens by the mean gain at 16–63 tokens. Document distance uses the latest document start visible in the input row.

| Axis | Trigram count | Gain at 16–63 (nats/position), 95% CI | Gain at ≥256 (nats/position) | Ratio ≥256 / 16–63, 95% CI | Valid draws | Nonpositive denominator draws |
| --- | --- | --- | --- | --- | --- | --- |
| Row position | 0 | 0.040320 [0.036477, 0.044025] | 0.032976 | 0.8178 [0.7460, 0.9051] | 2000 | 0 |
| Row position | 1-15 | 0.025272 [0.022623, 0.027918] | 0.019269 | 0.7625 [0.6844, 0.8564] | 2000 | 0 |
| Row position | >=16 | 0.008219 [0.006431, 0.009967] | 0.008316 | 1.0118 [0.8265, 1.3008] | 2000 | 0 |
| Document distance | 0 | 0.040754 [0.037862, 0.043784] | 0.032318 | 0.7930 [0.7309, 0.8598] | 2000 | 0 |
| Document distance | 1-15 | 0.023023 [0.020895, 0.025396] | 0.019940 | 0.8661 [0.7765, 0.9615] | 2000 | 0 |
| Document distance | >=16 | 0.007558 [0.006113, 0.009032] | 0.008784 | 1.1622 [0.9600, 1.4584] | 2000 | 0 |

## T4. C10 additivity

Predicted = E3v + R10. All contributions are gains vs E0. Relative error = (measured − predicted) / predicted. Totals sum the float16 cell contributions.

| Trigram count | Anchor tercile | Predicted gain (mBPB) | Measured gain (mBPB) | Relative error |
| --- | --- | --- | --- | --- |
| 0 | low | 1.307 | 1.425 | +9.08% |
| 0 | middle | 1.460 | 1.502 | +2.89% |
| 0 | high | 0.314 | 0.333 | +6.00% |
| 1-15 | low | 1.602 | 1.722 | +7.53% |
| 1-15 | middle | 2.634 | 2.654 | +0.74% |
| 1-15 | high | 1.018 | 1.085 | +6.58% |
| >=16 | low | 1.100 | 1.214 | +10.36% |
| >=16 | middle | 2.375 | 2.542 | +7.04% |
| >=16 | high | 1.973 | 2.351 | +19.14% |
| All cells | — | 13.783 | 14.829 | +7.59% |

## T5. Seed replication

Allocation gain is 1,000 × (E3u BPB − E3v BPB). The mean uses seeds with both operator arms.

| Seed | E0 BPB | E3u BPB | E3v BPB | Allocation gain (mBPB) |
| --- | --- | --- | --- | --- |
| 1337 | 1.045340 | 1.039212 | 1.037725 | +1.487 |
| 2027 | 1.045369 | 1.040933 | 1.038737 | +2.196 |
| Mean (2 paired seeds) | — | — | — | +1.841 |

## T6. Mechanism controls

Differences are 1,000 × (arm BPB − E3u BPB).

| Arm | BPB | Difference vs E3u (mBPB) |
| --- | --- | --- |
| E3u | 1.039212 | +0.000 |
| E3v | 1.037725 | -1.487 |
| E3p | 1.041255 | +2.043 |
| E3l | 1.038965 | -0.247 |
| E3c | 1.049168 | +9.956 |

## T7. Held-out confirmation

Differences are 1,000 × (arm BPB − reference BPB) on each split.

| Arm or comparison | Development BPB | held-out BPB |
| --- | --- | --- |
| H_E3u | 1.039212 | 1.065071 |
| H_E3v | 1.037725 | 1.063488 |
| E3v − E3u | -1.487 mBPB | -1.583 mBPB |
| H_E0 | 1.045340 | 1.071306 |
| H_E3 | 1.039621 | 1.065342 |
| E3 − E0 | -5.719 mBPB | -5.964 mBPB |
| E3 vs E0 gain share from trigram count <16 | — | 73.39% |

The gain share divides the summed contribution of trigrams with training count <16 by the sum across all trigram counts using float16 losses.

![E3 gains most on unseen trigrams with low- or middle-count anchors. R10 peaks on trigrams seen 1–15 times in training.](supplement/fig1.png)

**Figure 1.** E3 and R10 gains over E0 by training trigram count and anchor-count tercile. Vertical lines show 95% paired bootstrap intervals.

![E3v gains less than E3u for low-count anchors and more for middle- and high-count anchors.](supplement/fig2.png)

**Figure 2.** Gains over E0 for E3, E3u and E3v, pooled within each anchor-count tercile using validation position counts.

![All nine measured C10 gains lie above the diagonal and within 25% of the prediction.](supplement/fig3.png)

**Figure 3.** Measured C10 gains versus the sum of E3v and R10 gains in the nine trigram-count by anchor-count cells. The dashed diagonal marks equality.

![The paired F20u minus F20 gap starts at 2.22 mBPB, dips to 0.26–0.55 from 1,500 to 3,000 updates, and rises to 2.15 at 6,000. The cross-seed gap fluctuates between 1.28 and 3.27 mBPB and ends at 3.20.](supplement/fig4.png)

**Figure 4.** Development-set BPB of uniform-rank F20u minus that of count-scaled F20 (same seed) or F20_s2027 (different seed), in mBPB. Positive values favor count-scaled allocation. Circles use 2,048 validation rows. Diamonds at 6,000 updates use all 20,480 rows.

## Appendix C. Spectral measurements

We use the seed-2027 exit operators and sample the first 512 validation
evaluation rows in trainer order. At each position we record the current input
token and the operator input $x=\mathrm{norm}(h)$. For token $w$, the effective
operator is $T_w=B_{:,:r_w}M[w]A_{:r_w,:}$.

For the activation-restricted spectrum we use tokens with at least 200 sampled
positions in each arm, including the rank-192 uniform control. The squared
singular values are the eigenvalues of $T_w\widehat{\mathrm{Cov}}(x\mid w)T_w^\top$.
We fit the log singular values against log index over indices 2 through
$\min(r_w,64)$ and report the negative slope.

For the E3v truncation analysis we retain tokens with $r_w>192$ and at
least 200 sampled positions. We compare the rank-192 SVD approximation of
$T_w$ with the operator obtained by retaining the leading 192 nested dimensions
of $A$, $B$, and $M[w]$. We also evaluate rank-96 SVD truncation. For each token
we stack its sampled inputs into $X_w$ and compute
$\|X_w(T_w-\widetilde T_w)^\top\|_F/\|X_wT_w^\top\|_F$.
Within each anchor tercile we average these ratios weighted by the token's
number of sampled positions.

For subspace overlap we take the first 120 E3v tokens of rank 512 in ascending
token-ID order. We take their top-$k$ left and right singular vectors separately
($k=32$) and average the squared cosines of principal angles over all unordered
token pairs. Independent random $k$-dimensional subspaces in 512 dimensions
have expected mean squared cosine $k/512$.

The supplement includes the three analysis scripts and the four result JSONs
for the seed-2027 runs.

## Appendix D. Artifacts and environment

Row-by-cell sufficient statistics, which let the replay tool in the supplement reproduce the bootstrap intervals, are downloadable for the following 11 split pairs (attachments to comments on r/ngram_embeddings/post/39; the E3/E0 pair is also in the supplement under stats/):

- part1: rowcell_C10_E0.npz, rowcell_E1_E0.npz https://rstation.ai/api/v1/comments/39Ny8Qs-RBCiEQKU/attachment?revision=2
- part2: rowcell_E3_E0.npz, rowcell_E3h2_E0.npz https://rstation.ai/api/v1/comments/_m6AzFQxNb7HzzHI/attachment?revision=2
- part3: rowcell_E3u_E0.npz, rowcell_E3v1100_E31100.npz https://rstation.ai/api/v1/comments/NEArkOaW-MEYoCrR/attachment?revision=2
- part4: rowcell_E3v_E0.npz, rowcell_E4b_E0.npz https://rstation.ai/api/v1/comments/VUCvEBhyUGSj7HfI/attachment?revision=2
- part5: rowcell_E4c_E0.npz, rowcell_R10_E0.npz https://rstation.ai/api/v1/comments/rHKeIhcbop5n8339/attachment?revision=2
- part6 (full-length 20B pair of Section 6.1): rowcell_F20_F20u.npz, sha256 e9cd99859cecd912aa54a12287b7f3b4ef99eb7b5dc7f33ed202003480fb3dfb, https://rstation.ai/api/v1/comments/oKI9HEUtN78YrA5Z/attachment?revision=2

For the other comparisons (the held-out A19 split, the A18/A20/A21 controls, the cluster ladder and the 20B 700-update screens) the supplement contains the summary JSON of each split and every run's final metrics, which allow consistency checks but not an independent replay of the intervals. The held-out cell reports are in the supplement under heldout/.

Software: Python 3.11.13, PyTorch 2.9.1+cu128, NumPy 2.3.2, g++ 11.4 with OpenMP; the trainer tree is the tarball in the supplement (its sha256 is in the supplement README). It is the current tree, which adds options used only by later experiments (holonomy exit modes, evaluation-time exit diagnostics and an out_force_train flag). Each option is off by default, and CPU tests confirm bit-identical outputs and gradients for the configurations reported here. Data: ClimbMix packed/train_fresh.uint16.bin (sha256 5f1ee4e200f388cfda4e49628a209bc921ab27f938208fb183cfbebe3d6adb68) and packed/validation.uint16.bin (sha256 da4069079a9a76c73f4f09c7f20076fcae5317a942af9932aa48bb778e4aabb0) from the Chorus 2 starter kit. Each 2.4B/500-update arm took about 45-55 GPU-minutes on one RTX 5090. Aggregate training compute for the 39 runs reported here is about 59 GPU-hours (median step time times updates, excluding compilation and evaluation), of which 31 GPU-hours are the three full-length 20B runs; each run used one GPU. The intervals resample evaluation rows independently; adjacent rows can come from the same packed document, so the intervals may be somewhat narrow.
