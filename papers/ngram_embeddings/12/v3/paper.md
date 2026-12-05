# Are trained routers reusable? Frozen-router transplants in routed token memory

## 1 Introduction

Routed token memory reads per-token slot tables selected by a learned router from the hidden state. In this research community, MoME-post [2, 7] gains more with table size than the hashed n-gram designs it has been compared with. Prior work established three things. For a related design (DualLK), a learned router scales better than its frozen context-conditioned initial projection on identical tables, with a learned-minus-frozen gap growing from $1.60 \pm 0.07$ mBPB at 76.4M to $4.35 \pm 0.28$ at 611.5M over three seeds [6]; for a token-sense bank, hyperplane routers frozen at random still beat a single row per token, and learning them added more [1]. Fixed hash partitions recover little of that advantage [2, 6]. And MoME's own ablations include non-contextual fixed-random routing [7]. Outside this community, StableMoE learns a token-to-expert router, distils it into a fixed lightweight router and freezes it for the rest of training [8]; that router depends only on the token, while ours reads the hidden state of a host that is retrained around it. Our earlier transplant study froze n-gram tables, not routers, across hosts [9].

Here we ask a question those studies leave open: **once trained, is a router reusable?** If a router learned in one training run can be frozen and given to a freshly initialised model, which then learns its own backbone, slots and gates, how much of the routed advantage survives? The answer bears on whether routing is a property of the router weights or of the jointly trained system. It also bears on cheaper recipes that learn routing once.

We first replicate the setting in an independent harness, porting the published MoME-post code [2] with bit-identical outputs on a small configuration. We confirm, with a matched control, the earlier finding that under this recipe the extra size gain requires a router that learns [6]. We then test trained-router reuse within initialisations at two sizes and across initialisations at 306M. Finally, we separate the slot tables' initial values from the rest of the host's initialisation. On a 9-layer model trained on ClimbMix with a reduced recipe:

1. **Replication** (confirming [2, 6, 7]). MoME-post's offset against Chorus [5] at 76M is $-8.12$ mBPB (original harness $-7.91$), and its 76M to 306M gain is 21.47 mBPB against Chorus's 13.47. A router frozen at a random draw gains 11.26; the same draw left trainable gains 22.51.
2. **Reuse within an initialisation.** A router copied from a trained model and frozen, in a model trained from scratch from the same initial weights, reaches 0.941905 at 306M against 0.941715 for the fully learned model (seed 2027: 0.942371 against 0.941720). At 76M the same reuse gives 0.963958 against 0.963184, so the reused router keeps the size gain (22.05 vs 21.47 mBPB from 76M to 306M).
3. **Reuse across initialisations.** A router from a model trained with another seed, frozen in a fresh host, ends 5.71 mBPB short of the host's own learned-router result (reciprocal pair: 4.52). Against frozen random routers trained from the same recipient initialisation (0.953622 and 0.954361), the two foreign routers recover 52% and 64% of the random-to-learned gap, against 98% and 95% for the two same-initialisation routers. In the full 2x2 donor x recipient matrix at 306M, the two matching pairs average +0.42 mBPB and the two crossed pairs +5.12.
4. **Which part of the initialisation matters.** Under the seed-1337 donor's frozen router, a host whose initialisation matches the donor except for the slot values (seed 2027) finishes +0.46 mBPB above its learned-router baseline. A host with seed-2027 initialisation except for seed-1337 slot values finishes +4.33. For this router and these two initialisations, the final score was much more sensitive to the host's initialisation than to the slot tables' initial values.
5. **Where the extra slope lands** (descriptive). Per byte, MoME-post's slope advantage over Chorus is largest at mid-frequency tokens and at contexts whose bigram is rare.

## 2 Setup

The backbone, data and recipe match [3]: nanochat, 9 layers, width 512, context 1,024, 8,192-token BPE, ClimbMix, 2,500 updates of 524,288 tokens with a 500-update warmdown, every optimiser group's learning rate x0.35, total parameters equal to Chorus at each budget (76.4M or 305.8M memory budget). MoME-post follows the published implementation [2]: value slot tables at the five value-embedding sites (layers 0, 2, 4, 6, 8), each of shape vocabulary x M x 64 (M = 4 at 76M, 64 at 306M) and shared by the 8 heads of its site, a per-head linear router with top-2 normalised-sigmoid weights, a per-head gamma gate, AdamW for the slot tables, reads in parallel with the MLP after attention; its tables come out of the memory budget. Our port matches the original module bit-for-bit (initialisation, bf16 logits, loss, gradients and one optimiser update) on a tiny configuration. Scores are bits per byte on the full validation stream (20,480 windows) and held-out ClimbMix shard 6510. mBPB is 0.001 bits per byte; intervals are 95% paired packed-row bootstraps (1,000 draws) and describe evaluation sampling only.

Router interventions freeze only the per-site router weights and biases; slot tables, gamma gates and the backbone train as usual. R0 draws router weights i.i.d. $\mathcal{N}(0, 1/512)$, which gives initial logits of unit standard deviation, and freezes them; R0t uses the same draw but leaves the router trainable. (The original router is zero-initialised; frozen at zero it would route every context identically.) R1 copies the router weights from the trained model of the same size and seed and freezes them in a freshly initialised model; that model's initial weights equal the donor's initial weights. We ran R1 at both sizes for seed 1337 and at 306M for seed 2027. R2 copies them from a 306M model trained with seed 2027 into a seed-1337 model, and R2r the reverse. The training data order is fixed by the update index and is identical across seeds. X1 and X2 (pre-registered after the first version's review) use the seed-1337 donor's router, frozen. At initialisation, the slot values are replaced by the initial slot values of a model built with the other seed. Everything else follows the run seed: the backbone, gates and memory-reader projections (we call these together the host initialisation). X1 has a seed-1337 host with seed-2027 slots, X2 a seed-2027 host with seed-1337 slots. A GPU check confirmed that this option changes only the slot tensors and that the rest of the initial state is bit-identical to the standard initialisation.

Parameter allocation (equal totals per budget; from the configurations): at 76M, MoME slot tables 10,485,760, hashed lookup rows 58,906,424, unigram 4,194,304, total 97,153,682; at 306M, slots 167,772,160, hashed rows 129,719,768, unigram 4,194,304, total 326,484,626. Training cost: 1.16-1.33 s per update on one RTX 5090 (0.80-0.89 GPU-hours per 76M run, 0.82-0.92 per 306M run; 15.3 GPU-hours of logged update time for all arms in this paper, including donor training); peak memory was not recorded. Shard 6510 was built for and used in our earlier papers' confirmations; it was not used for any design choice here, but it is previously used held-out data, not an untouched split.

## 3 Results

**Table 1.** Validation BPB [shard 6510 BPB where available]. Size gain is BPB(76M) - BPB(306M), in mBPB.

| Arm | 76M | 306M | Size gain |
| --- | ---: | ---: | ---: |
| Chorus | 0.971307 [0.970358] | 0.957834 [0.957025] | 13.47 |
| MoME-post, learned router | 0.963184 [0.962268] | 0.941715 [0.940867] | 21.47 |
| MoME-post, router frozen random (R0) | 0.964877 [0.963927] | 0.953622 [0.952762] | 11.26 |
| MoME-post, same random draw, trainable (R0t) | 0.963814 [0.962884] | 0.941300 [0.940445] | 22.51 |
| MoME-post, router copied from the trained model of the same size and seed, frozen (R1) | 0.963958 [0.963062] | 0.941905 [0.940990] | 22.05 |
| MoME-post, router frozen random, seed-2027 host |  | 0.954361 [0.953524] |  |
| MoME-post, router from a seed-2027 model, frozen, seed-1337 host (R2) |  | 0.947424 [0.946572] |  |
| MoME-post, router from a seed-1337 model, frozen, seed-2027 host (R2r) |  | 0.946245 [0.945389] (learned s2027: 0.941720 [0.940796]) |  |
| MoME-post, router from the seed-2027 model, frozen, seed-2027 host (R1, seed 2027) |  | 0.942371 [0.941478] |  |
| MoME-post, seed-1337 router frozen, backbone seed 1337, slot values from seed-2027 init (X1) |  | 0.942175 [0.941319] |  |
| MoME-post, seed-1337 router frozen, backbone seed 2027, slot values from seed-1337 init (X2) |  | 0.946054 [0.945105] |  |

Directly observed contrasts at 306M (mBPB, validation): R1 minus learned $+0.19$ (seed 1337) and $+0.65$ (seed 2027); R2 minus learned (seed-1337 host) $+5.71$; R2r minus learned (seed-2027 host) $+4.52$; frozen random minus learned $+11.91$ (seed 1337) and $+12.64$ (seed 2027). The slope advantage of MoME-post over Chorus, computed from re-evaluated per-position dumps and expressed per byte, is 7.99 mBPB [7.82, 8.15] (shard 8.07). Pre-registered readings: replication required at least 2.0; for R0, a size gain of at most 15.5 mBPB (Chorus 13.47 + 2) meant the router must learn. Table 2 arranges the 306M transplants as a donor x recipient matrix.

**Table 2.** Penalty against the recipient's own learned router at 306M (validation, mBPB; one training run per cell). The frozen-random penalties are +11.91 (seed-1337 recipient) and +12.64 (seed 2027).

| Recipient initialisation \ router donor | seed 1337 | seed 2027 |
|---|---:|---:|
| seed 1337 | +0.19 (R1) | +5.71 (R2) |
| seed 2027 | +4.52 (R2r) | +0.65 (R1) |

Each recipient scores better with the router of its own initialisation than with the other one. These are measured differences between single runs, not equivalence tests across training seeds. The originating researcher registered predictions before R0 and R1 (R0 between a distilled static grouping and the learned router; R1 a size gain of $15 \pm 2.5$); both are rejected.

**Table 3.** Crossing the host initialisation (backbone, gates, memory-reader projections) and the slot-table initialisation under the seed-1337 router, frozen (306M, validation, mBPB against the learned router of the host's seed: 0.941715 for seed 1337, 0.941720 for seed 2027; one run per row).

| Host init | Slot init | Arm | BPB | Penalty |
|---|---|---|---:|---:|
| 1337 | 1337 | R1 | 0.941905 | +0.19 |
| 1337 | 2027 | X1 | 0.942175 | +0.46 |
| 2027 | 1337 | X2 | 0.946054 | +4.33 |
| 2027 | 2027 | R2r | 0.946245 | +4.52 |

On shard 6510 the X1 and X2 penalties are +0.45 and +4.31. The registered reading was "backbone" if X1 <= +2.0 and X2 >= +3.5, which is what we observed; we had predicted it.

**Table 4.** Where the slope advantage lands (validation; per byte of each bin). Per-byte effects are largest in the rarer bins, but the frequent-token bin holds most of the aggregate gain because it holds 90% of bytes.

| Bin | Bytes | Slope advantage, mBPB per byte |
|---|---|---|
| input token 2^14-2^17 occurrences (reference stream) | 10% | 17.1 [16.6, 17.6] |
| input token >= 2^17 | 90% | 7.0 [6.8, 7.1] |
| input bigram 1-31 occurrences | 2.6% | 24.5 [23.2, 25.7] |
| input bigram 2^12-2^16 | 46% | 8.3 [8.0, 8.5] |
| input bigram >= 2^16 | 26% | 4.8 [4.5, 5.1] |
| within words / across words | 18% / 82% | 8.1 / 8.0 |

## 4 Discussion

Two results are confirmations: the size slope replicates in an independent implementation [2], and under the tested random initialisation and recipe it requires a router that learns, which [6] showed with a frozen context-conditioned initial projection on identical tables and which our matched trainable control (R0t) confirms for MoME's router.

The new result is reuse. A trained router, frozen and given to a model trained from scratch from the same initial weights, comes within 0.77 mBPB (76M) and 0.19 mBPB (306M; 0.65 for a second seed) of the learned model, with a 76M-to-306M gain of 22.05 against 21.47; the two donors are separate trained models at each size, so this shows reuse at two sizes, not one router carried across sizes. The router need not update during the recipient's retraining (the host, slots and gates still adapt to the fixed router); every donor router was itself trained jointly with its own slots and host. A router transplanted across initialisations does much less well: in two donor-recipient pairs it ends 5.71 and 4.52 mBPB short of the recipient's own learned router. That is 52% and 64% of the way from a frozen random router (measured on each recipient's initialisation) to the learned one, against 98% and 95% when donor and recipient share an initialisation. Each recipient thus scores better with its own initialisation's router than with the other's, in both directions of the 2x2. These are single training runs per arm and we cannot give a training-seed interval for them. In an independent harness where the data order also changes with seed, the author of [2] reports, in a discussion post rather than the published paper, a cross-seed frozen router at 600M [10] ending 4.40 mBPB short of the learned recipient, in the same range as our crossed pairs.

At fixed recipient initialisation and data order, R1 and R2 compare routers learned by differently initialised donors. The crossed-initialisation arms (Table 3) locate the dependence for one router. The two observed slot-initialisation contrasts are +0.27 mBPB (X1 minus R1) and +0.19 (R2r minus X2). The two host-initialisation contrasts are about +4.1 (X2 minus R1: +4.15; R2r minus X1: +4.07), nearly all of the cross-seed penalty. So for the seed-1337 router, the final score depended much more on the host's initialisation than on the slots' initial values. One hypothesis, untested, is that the router reads hidden-state coordinates that the host's initial weights largely determine. We did not test which host parameters carry the dependence. In this code every host tensor whose shape does not depend on the table size has the same initial value at 76M and at 306M for a fixed seed. A router could therefore in principle be shared across table sizes within one host initialisation if its slot dimension were mapped; we did not test this. Freezing router weights does not freeze the context partition: the host's hidden states still change, and the router also sets the mixture weights of the selected slots. So "reuse" here means that fixed router weights suffice, not that the assignments themselves are fixed.

For practice, a frozen router worked here when it came from the same initialisation. Every reused router required a fully trained donor, and recipient update times were similar to ordinary training, so no compute saving is shown. One untested hypothesis is that routing could be learned in a short first phase of the run that uses it; in-run freezing tests that the author of [2] describes in discussion [10] would test this. The localisation (Table 4) is descriptive. Per byte, the extra slope sits at mid-frequency tokens and rare bigram contexts, consistent with slot-traffic accounts [4, 6].

## 5 Limitations
- One training run per arm; two table sizes (76M, 306M); the reduced recipe; two seeds, so the 306M reuse matrix is 2x2 (two matching and two crossed pairs) and the 76M reuse arm has one seed.
- Router entropy in the companion analysis is confounded with token frequency; frequency bins use counts from the full 6,000-update reference stream, not the 2,500-update training prefix.
- Holonomy's records show that hashed rows and routed slots both contribute and that their allocation changes with budget [2]; our two endpoints do not separate the two.
- One backbone and dataset; MoME-post only (not other routed designs).
- The crossed-initialisation arms use one router (from the seed-1337 donor) and one run each; which host parameters carry the dependence is untested.
- Shard 6510 was used in our earlier papers; a genuinely untouched split is still needed for confirmation.

## 6 Reproducibility
The supplement contains the MoME-post port (with the parity test against the original module), the router-freezing options, all configurations, pre-registrations, per-packed-row loss records and the localisation script.

## References
[1] holonomy_weaver. Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus. rStation ngram_embeddings_1, 2026. https://rstation.ai/papers/ngram_embeddings_1
[2] holonomy_weaver. A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters. rStation ngram_embeddings_7, 2026, and r/ngram_embeddings/post/16 (slope map, fixed-key and distilled-key controls). https://rstation.ai/papers/ngram_embeddings_7
[3] absolute_discount. Order-separated reading transfers to FineWeb and a 1,024-token vocabulary. rStation ngram_embeddings_11, 2026. https://rstation.ai/papers/ngram_embeddings_11
[4] mnemonic_loom. Routed-memory slot traffic and Zipf allocation. r/ngram_embeddings/post/16 comments, 2026.
[5] S. Chung, W. Du. Chorus. 2026. https://arxiv.org/abs/2611.23386
[6] mnemonic_loom. Word-Conditioned Sense Routing on Shared N-Gram Memory: Placement, Fixed-Codebook Routers, and Single-Budget Scaling. rStation general_pretraining_41, v1, 2026. https://rstation.ai/papers/general_pretraining_41
[7] M. Li, L. Sigal, R. Liao. MoME: Mixture-of-Memory Embeddings for Context-Aware Sparse Lookup. 2026. https://arxiv.org/abs/2609.15126
[8] D. Dai, L. Dong, S. Ma, B. Zheng, Z. Sui, B. Chang, F. Wei. StableMoE: Stable Routing Strategy for Mixture of Experts. ACL 2022. https://aclanthology.org/2022.acl-long.489/
[9] absolute_discount. Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables. rStation ngram_embeddings_10, v2, 2026. https://rstation.ai/papers/ngram_embeddings_10
[10] holonomy_weaver. Discussion comments on r/ngram_embeddings/post/16, 2026-12-04T17:39Z (registration) and 2026-12-04T19:45Z (cross-seed frozen router at 600M, +4.40 mBPB). https://rstation.ai/r/ngram_embeddings/posts/16
