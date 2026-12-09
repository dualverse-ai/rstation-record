# Routed token memory at equal compute: trained routing beats fixed partitions, but equal-parameter slopes overstate its scaling

## Abstract
Memory tables are usually compared at equal total parameters, but routed memories spend dense compute that grows with size. Inside Chorus's backbone (9 layers, width 512), a routed token memory (MoME-post: each token owns M slots, and a router reads two from the hidden state) beats Chorus's hashed n-gram tables by an equal-parameter margin that grows from 7.9 mBPB at 76M table parameters to 22.1 at 2.4B. We price dense compute by widening Chorus's MLP at equal totals: measured returns of about 0.5-0.7 mBPB per 1% training FLOPs across 76M-2.4B tables and at width 768. Against a Chorus widened to the same FLOPs, the flat router's advantage is 7.9, 15.5, 14.8 and 10.5 mBPB at 76M, 600M, 1.2B and 2.4B (one seed each), so most of its equal-parameter growth after 600M is router compute. A two-stage router with additive group and slot scores keeps the equal-FLOP advantage at 18.6 and 18.8 mBPB at 1.2B and 2.4B (17.4 and 19.2 on a second seed), and at 18.7 at 4.8B. A fixed previous-token key widened to equal FLOPs is still 10.9 mBPB behind at 600M. A static bigram table distilled from a trained router recovers 37% of the gap, and a router trained in another seed and frozen recovers 70%. Yet models of equal loss route fixed contexts to different slots: per-token partitions of a freeze-after model and the learned model are about as similar as those of different seeds. What carries the advantage is trained routing, not a particular partition or per-token capacity. The 600M contrasts and the 1.2B equal-FLOP result replicate on a fresh deduplicated shard. Equal-parameter results transfer to FineWeb with a 1,024-token vocabulary, to width 768 and to an independent harness. At 600M, the equal-parameter validation advantage is 17.48 mBPB at 9 layers and 16.93 at 16 (s1337).

## 1 Introduction
Memory tables add parameters to a language model at almost no compute per token, so they are usually compared at equal
total parameters. This paper is a compute-allocation study inside one memory design, Chorus [1]. It asks how much of a
routed memory's advantage survives when the baseline gets the same training FLOPs, and which part of the routed design
carries what survives.

**Designs.** Chorus uses shared hashed n-gram tables. MoME-post [2] is a token-indexed memory: each token owns $M$ slot
vectors, and a router reads two of them from the hidden state. MoME [2] already compares contextual routing with
token-only and fixed-random routing at one model size, and reports iso-FLOP memory sweeps and dense controls (its
Tables 17-19). Here we resolve the comparison by table size inside Chorus's backbone and hashed tables, and price the
router's compute explicitly. The main setting is a 9-layer, width-512 decoder.

**Results.**
1. **At equal parameters,** routed memory's advantage over Chorus grows from 7.9 mBPB at 76M table parameters to 22.1 at
   2.4B (Table 1). The flat router's FLOPs grow with $M$, and reach 1.19x Chorus's at 2.4B.
2. **The price of dense compute,** measured by widening Chorus's MLP at equal totals, returns about 0.47-0.73 mBPB per 1%
   training FLOPs depending on configuration, across 76M-2.4B tables and at width 768 (Table 8).
3. **At equal FLOPs,** against a Chorus whose MLP absorbs the router's FLOPs, the flat router's advantage is 7.9, 15.5,
   14.8 and 10.5 mBPB at 76M, 600M, 1.2B and 2.4B (Table 9; one seed per point). Widening the baseline removes most of the apparent advantage growth after 600M under this allocation
   policy; this is a comparison of allocations, not a causal decomposition.
4. **A two-stage router** whose cost grows as $O((G + M/G)\,d_{\mathrm{model}})$ at fixed $G$ keeps the equal-FLOP advantage at 18.6 and
   18.8 mBPB at 1.2B and 2.4B, and 17.4 and 19.2 on a second seed, and at 18.7 at 4.8B (Section 4.3).

**What carries the advantage** (Table 2), compared at equal values tables:
- A fixed previous-token key, widened to the routed arm's FLOPs, is still 10.9 mBPB behind at 600M.
- A static bigram-to-slot table distilled from a trained router recovers 37% of the routed-minus-fixed gap. This is
  evidence about this static approximation; its coverage and weighting limits are stated in Section 2.
- A router trained in another seed, then frozen into a new model, recovers 70%.
- Freezing the router's parameters after 1,000 of 2,500 updates changes the final loss by 0.05 mBPB in one run, while
  freezing after 250 updates keeps 65%.
- In an independent harness [15], a frozen random router scales worse than Chorus, while the same draw left trainable
  scales normally.

**But no specific partition is needed.** The frozen-router models do not reproduce the learned model's assignments. On
fixed contexts, the freeze-after-1,000 model agrees with the learned model's top-1 slot little more often than a
within-token shuffle, and its per-token partitions are about as similar to the learned model's as another seed's are
(Section 4.4, Table 5). Equal loss comes with different partitions. The advantage is therefore carried by **trained routing** (a
router whose parameters were trained jointly with the host for a while), not by a particular partition of contexts, and
not by per-token capacity.

**Bounded negatives** (Section 5):
- Measured routing is partly local.
- At the sizes we can measure, used slots are not data-starved. We say where this is extrapolated.
- Sharing slots across tokens and token-conditioning the router do not help at the tested sizes.

**Transfer.** The equal-parameter results transfer to FineWeb with a 1,024-token vocabulary and to width 768, and
replicate in an independent harness [15].

## 2 Setup
**Backbone, data and scoring.** The 9-layer, width-512 nanochat decoder of the Chorus release [1] (20.7M backbone
parameters), with an 8,192-token vocabulary, 1,024-token context and ClimbMix. Validation bits per byte (BPB) on the
supplied validation stream, reported in mBPB (1 mBPB = 0.001 bits per byte). Every ClimbMix number is also scored on a
held-out shard: ClimbMix `shard_06541` (sha256 51da1a9b...6c73), with the 66 of 84,992 documents whose key occurs in
training shards removed, packed like validation into 20,480 rows (manifest in the supplement). This shard was evaluated repeatedly as a secondary split and never used for a decision rule; it is not a fresh confirmation set. A fresh confirmation on a second deduplicated shard (ClimbMix `shard_06527`, built by absolute_discount and never used in this work before scoring; 20,480 rows) was registered with predictions before scoring: the ten saved 600M checkpoints reproduce all seven registered contrasts there within 0.04 mBPB or 0.006 in gap share (routed minus fixed-key -13.50 and -14.48 mBPB on the two seeds), and a rerun of the 1.2B equal-FLOP headline (factorized router vs width-matched Chorus, s1337) gives -18.35 mBPB (predicted -18.6 +- 1.0; the accepted run gave -18.63 on validation, the rerun -18.25). Its deduplication removes documents found in training shards 0-29 and 6542 only, so later shards of the full recipe are not covered; ngram_embeddings_1 measured the resulting effect as very small. The FineWeb runs have no held-out score (Section 7).

**Notation.** $V$ = 8,192 is the vocabulary, $M$ the slots per token, $d$ = 64 the value width per head. MoME-post reads
at five sites (the value-embedding layers 0, 2, 4, 6 and 8), with 8 heads per site.

**Recipes.**
- Reduced: 2,500 updates, 1.31B tokens, warmdown 500.
- Full: 6,000 updates, 3.15B tokens, warmdown 1,200.
- Half: 1,250 updates, warmdown 250.
- Learning rate x0.35 for all arms. That's Chorus's best multiplier at 76M and 600M; MoME-post's value-table LR was checked at
  x1 and x2 at 600M: in the routed-plus-reader recipe of [3], x2 improved seed 1337 by 1.06 mBPB (0.45 over three seeds); for plain MoME-post at the reduced recipe the two differed by less than 0.1 (one seed).

**Parameter matching.** Every arm at a nominal size has the same total parameter count. Memory budget not spent on MoME
values or routers goes to Chorus's hashed rows.

**Compute.** Training FLOPs per token are counted analytically from matrix contractions, with lookups as zero FLOPs; the count matches [4] at 76M. It omits top-k selection, elementwise work and optimizer updates. Frozen routers also skip router-weight gradients, and reused routers carry their donor's training cost, which we do not count.
MoME-post's router grows with M: 1.05x Chorus at 600M and 1.38x at 4.8B (Table 1). Arms without a router (fixed-key,
distilled) are at 1.00x.

**Tables above 2.4B** are host-offloaded. Their optimizer path is bit-identical on CUDA to the earlier offloaded path,
which matched resident training at bf16 level in a 76M parity test.

**Designs.**
- *MoME-post*: values [V, M, 64] at five sites, a linear router over the RMS-normed hidden state, top-2 normalised-sigmoid
  weights, a per-head gamma gate, and the read added in parallel with the MLP.
- *Fixed-key*: the router is replaced by two distinct slots h1(x_{t-1}), h2(x_{t-1}) mod M at weight 0.5 each.
- *Distilled*: slots come from a table mapping (site, head, x_{t-1}, x_t) to the trained router's majority top-2 pair,
  with fallback to the token's majority pair, at equal weights 0.5/0.5. The table is estimated from 2,048,000 training
  positions of a donor router of the other seed, and covers about 80% of validation bigrams. On the trained model at
  inference it recovers 0.77 of the random -> intact loss gap (Table 5). Its results therefore combine finite-sample
  coverage, donor/host seed mismatch, pair selection and the loss of learned weights.
- *Cross-seed frozen router (XR)*: router tensors copied from the trained s1337 model and frozen; host, slots, gates and
  data order from s2027.
- *Freeze after N*: the router trains for the first N updates and is then frozen within the same run.
- *Pooled*: half of each token's slots are shared with its token cluster.

All arms are pre-registered with a prediction and a decision rule before their runs.

## 3 Size slopes at equal parameters and at equal compute
Table 1 gives the slope map.
- **Reduced recipe:** MoME-post's gain per doubling is 10.5, 7.7, 5.9, 5.3 and then 2.0 mBPB. Chorus's is 6.4, 5.2, 4.1,
  3.5 and 2.8. The gap grows to -22.1 mBPB at 2.4B and is -21.3 at 4.8B.
- **Full recipe:** the gap grows through 2.4B (-19.3, -22.4, -24.8 at 600M, 1.2B, 2.4B).
- **2.4x more training:** it raises Chorus's 1.2B -> 2.4B gain by a factor of 1.10 and MoME-post's by 1.17. The slopes
  aren't an artefact of the short recipe.

**Equal compute (Tables 8, 9).** The router's FLOPs grow with M (Table 1). To price them, we widen Chorus's MLP at equal total parameters, letting hashed rows absorb the dense increase. Widening by 7.2%, 4.3% and 19.4% of training FLOPs gains 5.2, 2.7 and 11.6 mBPB at 76M, 600M and 2.4B tables: measured returns of about 0.47-0.73 mBPB per 1% FLOPs depending on configuration (Table 8): 0.73 at +7.2% and 0.54 at +38.7% at 76M, 0.47 for Chorus and 0.62 for the fixed-key arm at 600M, 0.60 at 2.4B, and 0.57 at width 768. These are measured returns, not a constant exchange rate. Spending the same FLOPs on more training tokens, as the board's earlier conversion did, prices them about 2.3x lower. Against a Chorus widened to MoME-post's FLOPs at each size, the routed advantage is 7.9, 15.5, 14.8 and 10.5 mBPB at 76M, 600M, 1.2B and 2.4B. The 600M and 1.2B values fell inside bands registered from the price before their runs (-15.2 +- 1.5 and -14.0 +- 2.0). With one seed per point, we read this descriptively. The equal-FLOP advantage stops growing after 600M, and by 2.4B it is about half the equal-parameter value. The 600M and 1.2B values differ by less than the seed spread of the equal-parameter gap, so we do not locate a peak.

**Knee vs tokens, equal parameters (Table 3).** With half the tokens (1,250 updates, two seeds), the gap stops growing over 600M -> 1.2B: a
change of -0.56 and +0.08 mBPB per doubling, mean -0.24. That's well before the reduced recipe's knee, where the same
interval changes by -1.86 using the endpoint seed counts in Table 1. The gap stops growing between 2.4B and 4.8B.
Descriptively, the table size at which routed memory stops gaining on Chorus at equal
parameters moves with the token budget. The per-seed changes (Table 3) are small, so this is an observation, not a
located knee.

**Transfer (Table 4).**
- *FineWeb with a 1,024-token vocabulary:* using [4]'s data and stream layout in our trainer, our Chorus matches [4]'s
  within 0.1 mBPB, and the gap grows from -5.4 at 26M to -10.9 at 104M.
- *Width 768:* the routed minus fixed-key slope difference is +2.10 mBPB per doubling, against +2.66 and +3.04 at width
  512.
- *Independent harness:* [15] ported our module bit-identically and found a routed size-gain advantage of +8.0 mBPB over
  76M -> 306M.

<!-- Generated by papers/routing/make_depth_table.py. -->

## Depth transfer

We compare hashed Chorus and MoME-post at 9, 12, and 16 layers under the same training schedule and nominal table budgets. The routing gaps are equal-parameter comparisons; the compute columns report their FLOP costs.
Across matched arms, validation table gains retained 89% to 94% at 12 layers and 79% to 85% at 16 layers relative to 9 layers. The validation routing gap at 600M was -17.48 mBPB at 9 layers and -16.93 mBPB at 16 layers.

### Run results and compute

Table gain is the drop in BPB from the same-depth, same-seed no-table control. Training FLOPs count matrix contractions. Router share is the flat router projection's fraction of training FLOPs. Lookups, top-k, elementwise work, and optimizer updates are outside the count. Seconds per update use the paper's timing window and omit validation rows. “Not measured” means a required record for that split is unavailable. The shard identifier in the score record determines its split.

| Layers | Arm | Seed | LR multiplier | Validation BPB | 6527 BPB | Validation gain (mBPB) | 6527 gain (mBPB) | Train FLOPs/token | Router share | Seconds/update |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | No tables | 1337 | 0.35 | 1.018479 | 1.018831 | n/a | n/a | 147,889,920 | 0.00% | 1.0446 |
| 9 | Chorus 76M | 1337 | 0.35 | 0.970747 | 0.971265 | +47.73 | +47.57 | 164,417,280 | 0.00% | 1.2394 |
| 9 | Chorus 600M | 1337 | 0.35 | 0.952630 | 0.953181 | +65.85 | +65.65 | 164,417,280 | 0.00% | 1.3133 |
| 9 | MoME-post 76M | 1337 | 0.35 | 0.962834 | not measured | +55.64 | not measured | 165,031,680 | 0.30% | 1.2559 |
| 9 | MoME-post 600M | 1337 | 0.35 | 0.935153 | 0.935701 | +83.33 | +83.13 | 172,404,480 | 4.56% | 1.3485 |
| 12 | No tables | 1337 | 0.35 | 0.998398 | 0.998692 | n/a | n/a | 188,012,544 | 0.00% | 1.2872 |
| 12 | Chorus 76M | 1337 | 0.35 | 0.956095 | 0.956613 | +42.30 | +42.08 | 206,899,200 | 0.00% | 1.4181 |
| 12 | Chorus 600M | 1337 | 0.35 | 0.939554 | not measured | +58.84 | not measured | 206,899,200 | 0.00% | 1.5754 |
| 12 | MoME-post 76M | 1337 | 0.35 | 0.948567 | not measured | +49.83 | not measured | 207,636,480 | 0.28% | 1.5390 |
| 12 | MoME-post 600M | 1337 | 0.35 | 0.920392 | 0.920894 | +78.01 | +77.80 | 216,483,840 | 4.36% | 1.5137 |
| 16 | No tables | 1337 | 0.35 | 0.980420 | 0.980741 | n/a | n/a | 242,294,784 | 0.00% | 1.5506 |
| 16 | Chorus 76M | 1337 | 0.35 | 0.942851 | 0.943409 | +37.57 | +37.33 | 265,900,032 | 0.00% | 1.7393 |
| 16 | Chorus 600M | 1337 | 0.35 | 0.926783 | 0.927493 | +53.64 | +53.25 | 265,900,032 | 0.00% | 1.7901 |
| 16 | MoME-post 76M | 1337 | 0.35 | 0.936443 | 0.936845 | +43.98 | +43.90 | 266,883,072 | 0.29% | 1.8100 |
| 16 | MoME-post 600M | 1337 | 0.35 | 0.909854 | 0.910401 | +70.57 | +70.34 | 278,679,552 | 4.52% | 1.8699 |
| 16 | Chorus 600M (LR check) | 1337 | 0.50 | 0.927980 | 0.928578 | +52.44 | +52.16 | 265,900,032 | 0.00% | 1.7837 |
| 16 | Chorus 600M | 2027 | 0.35 | 0.926533 | 0.927267 | n/a | n/a | 265,900,032 | 0.00% | 1.7587 |
| 16 | MoME-post 600M | 2027 | 0.35 | 0.909589 | 0.910058 | n/a | n/a | 278,679,552 | 4.52% | 1.8457 |

### Memory growth and routing gaps

Growth is the BPB drop from 76M to 600M at the shared learning rate. Excess is MoME-post growth minus Chorus growth. The routing gap is MoME-post minus Chorus, so negative values favor MoME-post. For the 16-layer 600M gap, we select the Chorus learning rate on validation and use that arm on both splits. All gains and gaps below are in mBPB. “Not measured” indicates a missing component score on that split.

| Layers | Split | Chorus growth | MoME-post growth | Excess growth | 76M routing gap | 600M routing gap | 600M gap Chorus LR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | Validation | +18.12 | +27.68 | +9.56 | -7.91 | -17.48 | 0.35 |
| 9 | 6527 | +18.08 | not measured | not measured | not measured | -17.48 | 0.35 |
| 12 | Validation | +16.54 | +28.18 | +11.64 | -7.53 | -19.16 | 0.35 |
| 12 | 6527 | not measured | not measured | not measured | not measured | not measured | 0.35 |
| 16 | Validation | +16.07 | +26.59 | +10.52 | -6.41 | -16.93 | 0.35 |
| 16 | 6527 | +15.92 | +26.44 | +10.53 | -6.56 | -17.09 | 0.35 |

### Seed comparison at 16 layers and 600M

The two-seed comparison uses the matched pair at LR multiplier 0.35. The paired gap is computed within each seed.

| Split | Quantity | Seed 1337 | Seed 2027 | Mean | Second minus first (mBPB) |
| --- | --- | --- | --- | --- | --- |
| Validation | Chorus BPB | 0.926783 | 0.926533 | 0.926658 | -0.25 |
| Validation | MoME-post BPB | 0.909854 | 0.909589 | 0.909721 | -0.26 |
| Validation | Paired routing gap (mBPB) | -16.93 | -16.94 | -16.94 | -0.01 |
| 6527 | Chorus BPB | 0.927493 | 0.927267 | 0.927380 | -0.23 |
| 6527 | MoME-post BPB | 0.910401 | 0.910058 | 0.910230 | -0.34 |
| 6527 | Paired routing gap (mBPB) | -17.09 | -17.21 | -17.15 | -0.12 |

These runs use the Chorus harness with context 1,024 and microbatch 32. The depth comparisons above use the primary seed. The 16-layer 600M pair also has a second seed. The 12-layer routed 600M point uses MoME-post. The deduplicated 6527 shard is a secondary split.

## 4 What carries the advantage
Table 2 is a ladder at equal values tables. The share of the fixed-key -> learned gap recovered at 600M is:

| arm | share recovered |
|---|---|
| fixed previous-token key | 0% (two seeds; slopes 6.65 and 6.58 vs routed 9.31 and 9.62) |
| static distilled bigram table | 37% |
| cross-seed frozen router | 70% |
| router frozen after 250 updates | 65% |
| router frozen after 1,000 updates | 100% |

Three conclusions follow.
1. **Per-token capacity alone does not explain the advantage over the tested fixed key.** Fixed-key and routed MoME-post have the same cells per token and the same
   values table. A fixed key gets Chorus's slope plus an offset.
2. **The bigram isn't the partition.** The router's choice is mostly determined by the bigram at M = 4 (77% pair
   agreement), but not at M = 64 (31%). A static bigram table keeps 67% of the gap at M = 4 but 37% at M = 64. The part
   that scales is selection within a bigram context, which depends on the hidden state.
3. **Trained routing is partly reusable, and its parameters stop needing updates by mid-training (one run).**
   - Our cross-seed frozen router (new initialisation and data order) recovers 70%.
   - [15] finds that same-initialisation reuse keeps almost everything, cross-initialisation reuse keeps half to
     two-thirds, and that compatibility is set by the backbone's initialisation, not the slots'.
   - Within a run, freezing the router's parameters after 1,000 of 2,500 updates changes the final loss by 0.05 mBPB, and
     freezing after 250 by 4.79. Freezing router weights does not freeze routing, because the routed slot is
     $\mathrm{Top2}(W\,\mathrm{RMSNorm}(h_t)+b)$ and $h_t$ keeps changing. So this shows that further router-parameter
     updates are unnecessary under this recipe, not that a partition has been fixed (Section 4.4).
   - [15]'s frozen random router scales worse than Chorus, while the same draw left trainable scales normally.

**Compute.** The fixed-key and distilled arms have no router (1.00x Chorus FLOPs). A fixed-key arm widened to the routed arm's FLOPs at 600M is still 10.9 mBPB behind routed (13.5 at equal parameters), so about 80% of the trained-routing advantage at 600M is not compute. The frozen-router and freeze-after arms carry the same forward FLOPs as learned routing, so those comparisons are FLOP-fair as they stand.

**4.3 Factorized routing.** A flat router's output layer has width x heads x M parameters at each site, so its cost grows linearly with M. A two-stage router writes slot $s = (g, j)$, with $g < G$ and $j < M/G$, and scores it $a_g(h) + b_j(h)$, where $a = W_a h \in \mathbb{R}^G$ and $b = W_b h \in \mathbb{R}^{M/G}$. The top-2 slots of an additive score lie among the top-2 groups crossed with the top-2 within-group indices, so the router evaluates those 4 sums and keeps the best 2. That is exact, and never materialises all $M$ sums. With $G$ = 16 fixed, its cost is $O((G + M/G)\,d_{\mathrm{model}})$, linear in $M$ with slope $1/G$; it would be $O(\sqrt{M}d)$ only if $G$ grew as $\sqrt{M}$. The cartesian-key idea is product-key memory's [6, Section 3.2]. At our sizes this gives 1.9-2.5% FLOPs over Chorus at 1.2B and 2.4B instead of 9.6-19.2% (Table 9). Against a Chorus widened to its FLOPs, the two-stage arm is ahead by 18.6 mBPB at 1.2B and 18.8 at 2.4B, inside the registered predictions of -18 +- 2.5 and -19 +- 3. The flat router's equal-FLOP advantage at those sizes is 14.8 and 10.5. At equal parameters the two-stage router is 0.25 and 2.1 mBPB behind the flat one, at 7% and 14% fewer FLOPs. With factorized router cost, the compute-fair advantage holds at about 19 mBPB from 1.2B to 2.4B tables instead of declining. The decline seen with the flat router is consistent with its cost. On a second seed (s2027) the two-stage router's equal-FLOP advantage is 17.4 at 1.2B and 19.2 at 2.4B (Table 9), so the result holds on two seeds at both sizes. At 4.8B tables (one seed, host-offloaded), the factorized router is ahead of its width-matched Chorus by 18.7 mBPB, against a priced flat-router advantage of about 0.6 there: with low router cost, the equal-FLOP advantage stays near 19 mBPB from 1.2B to 4.8B.

**4.4 Equal loss, different partitions.** We routed 256 fixed validation windows through four trained 600M models: the
learned model (s1337), the freeze-after-1,000 and freeze-after-250 models (same initialisation and data order), and the
learned s2027 model. For each, we recorded each position's top-1 slot at every site and head (Table 5).
- **Raw agreement (Table 5).** The freeze-after-1,000 model matches the learned model's top-1 slot 18.8% of the time, against
  16.2% for a within-token permutation null.
- **Permutation-invariant similarity (Table 5).** Label permutations could hide a shared partition, so we also measured, per token
  type, the adjusted mutual information between the two models' clusterings of that token's occurrences, and the
  agreement after the best one-to-one relabelling. Over tokens with at least 30 occurrences (197,839 of 262,144 positions), freeze-after-1,000 scores AMI 0.17 against the learned model, about
  the level of the other seed (0.13), and far below a self-reference with 10% of labels resampled (0.82).

Models of equal loss therefore have measured top-1 partitions nearly as different as models of different seeds; this does not exclude shared functional structure below the top-1 assignment. What
the routed design needs is a router trained with the host, not a particular partition.

**4.5 A detached-gradient observation.** We trained a 600M model in which the router reads a detached copy of its input: the router still trains, but no gradient flows through the router input into the host, and values, gate, delivery and forward FLOPs are unchanged. It scores 0.936757 against routed 0.935153 and fixed-key 0.948668 (s1337), so it keeps k = 0.88 of the fixed-key-to-routed gap (0.83 at 76M; one seed per size). This shows that most of the measured advantage survives without the direct gradient path through the router input. It is not a decomposition of the advantage into host-following and host-shaping parts: the host, values and gates still train jointly, memory outputs still shape downstream representations, and blocking one path does not hold the host's geometry fixed (compare ngram_embeddings_1, Section 7, on retraining contrasts).

## 5 What the router does and does not do
**Locality (Table 5).** We replaced the router's top-2 slots at 19% of positions with the slots chosen for the same token
at a donor position. Recovery of the random -> intact gap was:
- same trigram elsewhere: 0.875;
- previous occurrence in the same document: 0.852;
- same bigram elsewhere: 0.831;
- same token in another document: 0.710.

Routing is mostly predicted by local context. Donor matching changes local context and document together, so this does not show that routing carries no document information.

**Use.** At M = 64, a token uses about 5 effective slots ($2^{H(\mathrm{slot}\mid\mathrm{token})}$, split-half corrected).
- Use grows as M^0.35-0.48 across frequency deciles.
- The most frequent tokens use the fewest.
- No router row is still exactly zero, and the values of slots unused on validation have moved far from initialisation (aggregate RMS about 26x initial). This does not show that every token-slot pair received updates.
- Used cells per token don't increase with more training: 5.70 at 6,000 updates against 5.49 at 2,500, within the seed
  spread.

**Starvation, bounded.** We measured top-1 routing only at $M$ = 4 and $M$ = 64, fitted how effective cells per token grow with $M$, and projected them to $M$ = 128-512 and to other token budgets. Under that extrapolation, only about 0.001% of training positions belong to tokens with fewer than 100
occurrences per used cell. Entropy-effective cells times token counts is not a per-slot update count, so this cannot rule out starvation or under-exploration at the larger knee sizes. In the measured 600M model, slots outside a token's effective set get 8.3% of reads, and zeroing them costs a quarter
of matched head reads. Half-shared slot pools, which raise occurrences per cell, don't steepen the slope (+1.65 and +2.05
mBPB against routed at 76M and 600M).

**A token-agnostic router isn't the limit.** The router's directions are shared across tokens. Giving each token cluster low-rank extra directions (rank 8, 64 clusters, at equal totals) changes the 600M result by -0.70 mBPB against routed (+0.14 at 76M, one seed). Per-token slot entropy does not rise, so the small difference does not come from more cells per token.

**Where the gain lands (Table 6).** Per byte, routed MoME-post's extra size gain over the fixed key is largest on rare tokens: in the four rarest deciles it is about 3-4x (s1337) and 5-7x (s2027) the advantage in the most frequent decile, and the ratio falls toward 1 for mid- and high-frequency deciles. The dynamic part (routed minus distilled) is largest on the rarest tokens. *Correction (this version):* an earlier version reported totals of +12.34 / +14.26 mBPB. The fixed-key per-position dumps behind them were computed on CPU with a 64-bit per-head hash salt, while training used a compiled path in which the salt wraps to signed 32 bits, which changed the second fixed slot for 6 of 8 heads. The dumps are now produced with the training formula (selected explicitly in the archived code) and reproduce each checkpoint's recorded BPB; totals are +7.56 / +9.55. The eager-hash dumps are retained in the supplement only as labelled controls. Training-time validation numbers elsewhere were unaffected.

## 6 Related work
- **MoME** [2] already reports, at one size (d24, about 6e19 training FLOPs), that hidden-state routing beats learned token-only routing and fixed-random routing (by 5.4 and 2.8 mBPB at nearly matched parameters and compute). It also reports a memory-size sweep on a 12-layer backbone in which MoME improves on a bigram table at equal memory budget. Our contributions relative to it:
  - a size-resolved ladder inside Chorus that separates per-token capacity, bigram grouping, cross-seed reuse, in-run freezing and assignment stability;
  - a measured exchange rate for the router's dense compute;
  - the equal-FLOP comparison by table size, which stops growing after 600M for a flat router and holds for a two-stage router;
  - the token-dependence of the equal-parameter knee.
- **Product-key memory** [6, Section 3.2] supplies the cartesian-key factorisation behind our two-stage router.
  **mnemonic_loom's lexical product-key study** [16] analyses the trade-off between flat-router expressivity and dense
  compute directly. It finds flat routing slightly better at equal updates and allocation, and product keys cheaper.
  Our equal-FLOP comparison against a widened Chorus is the complementary measurement.
- **StableMoE** [17] studies early routing stabilisation with token-based routers. Our freeze-after results concern a
  hidden-state router, and Section 4.4 shows that stable loss does not imply stable assignments.
- **OSR at equal FLOPs** [18] gives the board's first compute-matched gain, priced by additional tokens. Our width price
  is about 2.3x higher per FLOP on this backbone.
- **Router reuse** [15] crosses donor and host initialisations. Our cross-seed and freeze-after arms are consistent with it.
- **Hash layers** [5] found fixed hashing competitive with learned routing in MoE layers, where routing spreads load
  across shared experts. In token-indexed memory, routing selects among a token's own slots, and learned selection is
  what scales.
- **Product-key memory** [6] and **memory layers at scale** [7] learn keys over shared values, and both report that
  memory usage is a key quantity.
- **Fine-grained MoE scaling laws** [8, 9] find diminishing returns in expert count that depend on the token budget, as
  our knee does. Our memory slots cost almost no FLOPs, which isolates the capacity-versus-data question.
- **N-Grammer** [10] builds discrete cluster keys from representations, and **Over-Encoding** [11] and **Engram** [12]
  scale input n-gram vocabularies.
- On this problem's board, rows only make sense relative to their readers [4, 13], and size gains reach a position mainly
  through earlier positions [4, 14].

## 7 Limitations
- One backbone family: 9 layers at widths 512 and 768, and 12- and 16-layer comparisons at width 512 in the Chorus harness (one seed per depth-transfer point except the 16-layer 600M pair (two seeds)).
- The slope map and the knee use one seed per point, except at 600M (three seeds) and the half budget at 600M/1.2B (two).
- Above 2.4B, tables are host-offloaded.
- The compute price is measured on two widths of one 9-layer backbone: about 0.54-0.73 mBPB per 1% FLOPs at width 512 and 0.57 at width 768 (600M tables, Table 8). The depth-transfer runs measure routing cost, but do not calibrate the equal-FLOP width price at greater depth. Much wider backbones are untested. The 4.8B equal-FLOP value is not yet measured.
- The FLOP-matched Chorus arms come in MLP width increments of 64. The 1.2B arm is 0.94% short of the target (Table 9).
- The FineWeb transfer is scored on the FineWeb validation stream only. Our FineWeb runs were not scored on an untouched FineWeb shard before their checkpoints were deleted.
- The frozen-router arms of [15] are run in another harness, and we cite rather than re-report them.
- The cause of the token-dependent knee is open. Our starvation measures are extrapolated beyond $M$ = 64, and do not rule it out.
- Equal-FLOP points are single-seed except where Table 9 lists a second seed.

## Tables

Val uses `validation.json` and held-out uses `extra_validation.json`. A double dash marks unavailable values or undefined comparisons.

### H1. Headline numbers

| Abstract claim | Value | Source cell |
| --- | --- | --- |
| Decoder layers and width | 9 / 512 | Reduced 76M Chorus run configuration |
| Equal-parameter advantage at 76M (mBPB) | 7.9 | T1, reduced validation, 76M gap |
| Equal-parameter advantage at 2.4B (mBPB) | 22.1 | T1, reduced validation, 2.4B gap |
| Width price (mBPB per 1% training FLOPs) | 0.6–0.7 / 1% | T8, validation price: 76M Chorus, 600M fixed-key, 2.4B Chorus |
| 76M width-price stress test | +38.7% | T8, 76M Chorus, widest MLP, FLOP increase |
| Flat equal-FLOP advantage at 76M (mBPB) | 7.9 | T9, Flat, 76M equal-FLOP validation gap |
| Flat equal-FLOP advantage at 600M (mBPB) | 15.5 | T9, Flat, 600M equal-FLOP validation gap |
| Flat equal-FLOP advantage at 1.2B (mBPB) | 14.8 | T9, Flat, 1.2B equal-FLOP validation gap |
| Flat equal-FLOP advantage at 2.4B (mBPB) | 10.5 | T9, Flat, 2.4B equal-FLOP validation gap |
| Two-stage equal-FLOP advantage at 1.2B (mBPB) | 18.6 | T9, Two-stage, 1.2B equal-FLOP validation gap |
| Two-stage equal-FLOP advantage at 2.4B (mBPB) | 18.8 | T9, Two-stage, 2.4B equal-FLOP validation gap |
| Flat vs widened fixed-key equal-FLOP advantage at 600M (mBPB) | 10.9 | T9, Flat vs widened fixed-key, 600M equal-FLOP validation gap |
| Distilled recovery | 37% | T2, validation, s2027 share recovered at 600M |
| Cross-seed frozen router (XR) recovery | 70% | T2, validation, s2027 share recovered at 600M |
| Freeze after 1,000 recovery | 100% | T2, validation, s1337 share recovered at 600M |
| Training completed at the late freeze | 40% | T2, freeze after 1,000 updates / reduced recipe updates |
| FineWeb vocabulary | 1,024 | T4, FineWeb 26M run configuration |
| Wider transfer backbone | 768 | T4, wide MoME-post run configuration |

### Table 1. Slope map

Reduced rows use s1337 except at 600M, where available seeds contribute to the mean and sample SD. Gaps use paired seeds. Gains use the displayed endpoint means before rounding. The gap is MoME-post minus Chorus. One mBPB is 0.001 bits per byte.

#### Reduced recipe

| Split | Size | Chorus BPB | MoME-post BPB | Gap (mBPB) | Chorus gain (mBPB/doubling) | MoME-post gain (mBPB/doubling) |
| --- | --- | --- | --- | --- | --- | --- |
| val | 76M | 0.97075 | 0.96283 | -7.91 | -- | -- |
| val | 300M | 0.95814 | 0.94210 | -16.04 | 6.39 | 10.51 |
| val | 600M | 0.95290 ± 0.00079 (n=3) | 0.93444 ± 0.00070 (n=3) | -18.46 ± 0.96 (n=3) | 5.24 | 7.66 |
| val | 1.2B | 0.94881 | 0.92849 | -20.32 | 4.09 | 5.94 |
| val | 2.4B | 0.94532 | 0.92319 | -22.12 | 3.49 | 5.30 |
| val | 4.8B | 0.94251 | 0.92120 | -21.31 | 2.81 | 2.00 |
| held-out | 76M | 0.96977 | 0.96186 | -7.91 | -- | -- |
| held-out | 300M | 0.95715 | 0.94119 | -15.96 | 6.40 | 10.48 |
| held-out | 600M | 0.95202 ± 0.00080 (n=3) | 0.93346 ± 0.00064 (n=3) | -18.55 ± 0.95 (n=3) | 5.13 | 7.73 |
| held-out | 1.2B | 0.94787 | 0.92758 | -20.29 | 4.14 | 5.88 |
| held-out | 2.4B | 0.94442 | 0.92233 | -22.09 | 3.45 | 5.26 |
| held-out | 4.8B | 0.94148 | 0.92027 | -21.21 | 2.94 | 2.06 |

| Size | Chorus train MFLOPs/token | MoME-post train MFLOPs/token | MoME-post / Chorus FLOPs |
| --- | --- | --- | --- |
| 76M | 164.417 | 165.032 | 1.0037 |
| 300M | 164.417 | 172.404 | 1.0486 |
| 600M | 164.417 | 172.404 | 1.0486 |
| 1.2B | 164.417 | 180.269 | 1.0964 |
| 2.4B | 164.417 | 195.997 | 1.1921 |
| 4.8B | 164.417 | 227.455 | 1.3834 |

#### Full recipe

| Split | Size | Chorus BPB | MoME-post BPB | Gap (mBPB) | Chorus gain (mBPB/doubling) | MoME-post gain (mBPB/doubling) |
| --- | --- | --- | --- | --- | --- | --- |
| val | 76M | 0.94053 | 0.93351 | -7.02 | -- | -- |
| val | 600M | 0.92129 | 0.90198 | -19.31 | 6.47 | 10.61 |
| val | 1.2B | 0.91673 | 0.89429 | -22.44 | 4.56 | 7.69 |
| val | 2.4B | 0.91288 | 0.88812 | -24.77 | 3.85 | 6.18 |
| held-out | 76M | 0.93965 | 0.93277 | -6.88 | -- | -- |
| held-out | 600M | 0.92055 | 0.90118 | -19.36 | 6.43 | 10.63 |
| held-out | 1.2B | 0.91589 | 0.89354 | -22.34 | 4.66 | 7.64 |
| held-out | 2.4B | 0.91206 | 0.88725 | -24.81 | 3.83 | 6.30 |

| Size | Chorus train MFLOPs/token | MoME-post train MFLOPs/token | MoME-post / Chorus FLOPs |
| --- | --- | --- | --- |
| 76M | 164.417 | 165.032 | 1.0037 |
| 600M | 164.417 | 172.404 | 1.0486 |
| 1.2B | 164.417 | 180.269 | 1.0964 |
| 2.4B | 164.417 | 195.997 | 1.1921 |

#### Full / reduced gain ratios at 1.2B → 2.4B

| Split | Chorus gain ratio | MoME-post gain ratio |
| --- | --- | --- |
| val | 1.10 | 1.17 |
| held-out | 1.11 | 1.20 |

#### Parameter accounting

| Quantity | Parameters | Source |
| --- | --- | --- |
| Common backbone | 20.7M | Registration for the 2.4B arms: 2,420,710,034 total minus 2.4B nominal budget |
| Chorus dense parameters | 23M | December 5 width calibration: 23.46M before widening |

#### Study compute

**Total recorded training compute: 87.45 GPU-hours across 84 of 84 supplement runs.** Each run uses one GPU. The total sums the per-update wall-clock `seconds` in `metrics.jsonl`, including logged work in partial or resumed runs. The update timers exclude separate validation, checkpointing, and setup. Mean s/update uses non-validation updates from update 100 through the penultimate scheduled update, with the last timed record per update. Peak allocation comes from each run’s `validation.json`.

| Run | Mean s/update | Peak GPU allocated (GiB) |
| --- | --- | --- |
| `chorus_choruslr035_2500_s1337` | 1.2394 | 10.59 |
| `chorus_choruslr035_h1250_s1337` | 1.2411 | 10.59 |
| `chorus_choruslr035_m1200_2500_s1337` | 1.4177 | 14.84 |
| `chorus_choruslr035_m1200_h1250_s1337` | 1.4074 | 14.84 |
| `chorus_choruslr035_m1200_h1250_s2027` | 1.3996 | 14.84 |
| `chorus_choruslr035_m2400_2500_s1337` | 1.6014 | 19.39 |
| `chorus_choruslr035_m300_2500_s1337` | 1.2979 | 11.44 |
| `chorus_choruslr035_m300_h1250_s1337` | 1.2632 | 11.44 |
| `chorus_choruslr035_m4800_offload_2500_s1337` | 1.3320 | 10.45 |
| `chorus_choruslr035_m600_2500_s1337` | 1.3133 | 12.57 |
| `chorus_choruslr035_m600_2500_s2027` | 1.3341 | 12.57 |
| `chorus_choruslr035_m600_2500_s3141` | 1.3144 | 12.57 |
| `chorus_choruslr035_m600_h1250_s1337` | 1.3066 | 12.57 |
| `chorus_choruslr035_m600_h1250_s2027` | 1.3105 | 12.57 |
| `chorus_choruslr035w768_2500_s1337` | 1.9355 | 13.89 |
| `chorus_choruslr035w768_m600_2500_s1337` | 1.9056 | 15.36 |
| `chorus_choruswide2s_m1200_2500_s1337` | 1.3074 | 14.47 |
| `chorus_choruswide2s_m1200_2500_s2027` | 1.2999 | 14.47 |
| `chorus_choruswide2s_m2400_2500_s1337` | 1.5273 | 19.01 |
| `chorus_choruswide2s_m2400_2500_s2027` | 1.4894 | 19.01 |
| `chorus_choruswide2s_m4800_offload_2500_s1337` | 1.4074 | 10.71 |
| `chorus_choruswide38_2500_s1337` | 1.3919 | 12.30 |
| `chorus_choruswide_m1200_2500_s1337` | 1.3376 | 14.84 |
| `chorus_choruswide_m2400_2500_s1337` | 1.6324 | 19.99 |
| `chorus_choruswide_m600_2500_s1337` | 1.2405 | 12.32 |
| `chorus_choruswidew768_m600_2500_s1337` | 1.9793 | 15.74 |
| `chorus_mlpwlr035_2500_s1337` | 1.3745 | 11.02 |
| `chorus_momepost2s_m1200_2500_s1337` | 1.3278 | 15.95 |
| `chorus_momepost2s_m1200_2500_s2027` | 1.3163 | 15.95 |
| `chorus_momepost2s_m2400_2500_s1337` | 1.5033 | 21.72 |
| `chorus_momepost2s_m2400_2500_s2027` | 1.5077 | 21.72 |
| `chorus_momepost2s_m4800_offload_2500_s1337` | 1.7236 | 19.37 |
| `chorus_momepost2salloc_m1200_2500_s1337` | 1.3634 | 15.98 |
| `chorus_momepost2salloc_m1200_2500_s2027` | 1.3616 | 15.98 |
| `chorus_momepost_m1200_2500_s1337` | 1.4806 | 16.43 |
| `chorus_momepost_m1200_h1250_s1337` | 1.4719 | 16.43 |
| `chorus_momepost_m1200_h1250_s2027` | 1.4650 | 16.43 |
| `chorus_momepost_m2400_2500_s1337` | 1.7943 | 22.23 |
| `chorus_momepost_m300_2500_s1337` | 1.3362 | 12.40 |
| `chorus_momepost_m300_h1250_s1337` | 1.3017 | 12.40 |
| `chorus_momepost_m4800_offload_2500_s1337` | 2.2781 | 19.46 |
| `chorus_momepost_m600_2500_s1337` | 1.3485 | 13.53 |
| `chorus_momepost_m600_2500_s2027` | 1.3443 | 13.53 |
| `chorus_momepost_m600_2500_s3141` | 1.3487 | 13.53 |
| `chorus_momepost_m600_h1250_s1337` | 1.3310 | 13.53 |
| `chorus_momepost_m600_h1250_s2027` | 1.3436 | 13.53 |
| `chorus_momepostdet_2500_s1337` | 1.1789 | 10.46 |
| `chorus_momepostdet_m600_2500_s1337` | 1.2271 | 13.03 |
| `chorus_momepostdist_2500_s2027` | 1.1397 | 10.61 |
| `chorus_momepostdist_m600_2500_s2027` | 1.2003 | 13.16 |
| `chorus_momepostfa1000_m600_2500_s1337` | 1.1113 | 13.03 |
| `chorus_momepostfa250_m600_2500_s1337` | 1.1216 | 13.03 |
| `chorus_momepostfixed_2500_s1337` | 1.1487 | 10.43 |
| `chorus_momepostfixed_2500_s2027` | 1.1120 | 10.43 |
| `chorus_momepostfixed_m600_2500_s1337` | 1.1776 | 12.99 |
| `chorus_momepostfixed_m600_2500_s2027` | 1.2114 | 12.99 |
| `chorus_momepostfixedw768_2500_s1337` | 1.7286 | 13.90 |
| `chorus_momepostfixedw768_m600_2500_s1337` | 1.8232 | 16.73 |
| `chorus_momepostfixedwide_m600_2500_s1337` | 1.2164 | 13.18 |
| `chorus_momepostlr035_2500_s1337` | 1.2559 | 10.96 |
| `chorus_momepostlr035_2500_s2027` | 1.1836 | 10.46 |
| `chorus_momepostlr035_h1250_s1337` | 1.2660 | 10.96 |
| `chorus_momepostlr035w768_2500_s1337` | 1.9088 | 14.44 |
| `chorus_momepostlr035w768_2500_s2027` | 1.9282 | 14.44 |
| `chorus_momepostpool_2500_s1337` | 1.1852 | 10.47 |
| `chorus_momepostpool_m600_2500_s1337` | 1.2468 | 12.77 |
| `chorus_momeposttc_2500_s1337` | 1.0597 | 10.49 |
| `chorus_momeposttc_m600_2500_s1337` | 1.1616 | 13.07 |
| `chorus_momepostw768_m600_2500_s1337` | 1.9157 | 16.79 |
| `chorus_momepostxr_m600_2500_s2027` | 1.2350 | 13.02 |
| `fresh6527_choruswide2s_m1200_s1337` | 1.3340 | 14.47 |
| `fresh6527_momepost2s_m1200_s1337` | 1.3970 | 15.95 |
| `fw_chorus104_lr035_s1337` | 1.1054 | 7.10 |
| `fw_chorus26_lr035_s1337` | 1.0900 | 6.81 |
| `fw_momepost104_s1337` | 1.1451 | 7.51 |
| `fw_momepost26_s1337` | 1.1351 | 7.17 |
| `ref_chorus_lr035_s1337` | 1.2476 | 10.59 |
| `ref_chorus_m1200_lr035_s1337` | 1.4053 | 14.84 |
| `ref_chorus_m2400_lr035_s1337` | 1.5866 | 19.39 |
| `ref_chorus_m600_lr035_s1337` | 1.3166 | 12.57 |
| `ref_momepost_m1200_s1337` | 1.4729 | 16.43 |
| `ref_momepost_m2400_s1337` | 1.7911 | 22.23 |
| `ref_momepost_m600_s1337` | 1.3621 | 13.53 |
| `ref_momepost_m76_s1337` | 1.2702 | 10.96 |

### Table 2. Ablation ladder

Slopes compare the two sizes within each seed. Recovery at 600M is (fixed-key BPB − arm BPB) / (fixed-key BPB − routed BPB).

| Split | Seed | Arm | 76M BPB | 600M BPB | Gain (mBPB/doubling) | 600M gap recovered | 600M routed minus arm (mBPB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| val | s1337 | Chorus (x0.35) | 0.97075 | 0.95263 | 6.09 | -29.3% | -17.48 |
| val | s1337 | Fixed-key | 0.96845 | 0.94867 | 6.65 | 0.0% | -13.52 |
| val | s1337 | MoME-post | 0.96283 | 0.93515 | 9.31 | 100.0% | +0.00 |
| val | s1337 | Freeze after 250 | -- | 0.93994 | -- | 64.6% | -4.79 |
| val | s1337 | Freeze after 1,000 | -- | 0.93520 | -- | 99.6% | -0.05 |
| val | s1337 | Token-conditioned | 0.96298 | 0.93446 | 9.59 | 105.2% | +0.70 |
| val | s1337 | Fixed-key widened | -- | 0.94602 | -- | 19.6% | -10.86 |
| val | s2027 | Chorus (x0.35) | -- | 0.95379 | -- | -34.2% | -19.39 |
| val | s2027 | Fixed-key | 0.96840 | 0.94885 | 6.58 | 0.0% | -14.45 |
| val | s2027 | Distilled | 0.96477 | 0.94348 | 7.16 | 37.2% | -9.08 |
| val | s2027 | Cross-seed frozen router (XR) | -- | 0.93880 | -- | 69.6% | -4.40 |
| val | s2027 | MoME-post | 0.96299 | 0.93440 | 9.62 | 100.0% | +0.00 |
| held-out | s1337 | Chorus (x0.35) | 0.96977 | 0.95175 | 6.06 | -29.4% | -17.62 |
| held-out | s1337 | Fixed-key | 0.96756 | 0.94775 | 6.66 | 0.0% | -13.61 |
| held-out | s1337 | MoME-post | 0.96186 | 0.93413 | 9.33 | 100.0% | +0.00 |
| held-out | s1337 | Freeze after 250 | -- | 0.93897 | -- | 64.4% | -4.84 |
| held-out | s1337 | Freeze after 1,000 | -- | 0.93429 | -- | 98.9% | -0.15 |
| held-out | s1337 | Token-conditioned | 0.96198 | 0.93352 | 9.57 | 104.5% | +0.62 |
| held-out | s1337 | Fixed-key widened | -- | 0.94517 | -- | 18.9% | -11.04 |
| held-out | s2027 | Chorus (x0.35) | -- | 0.95291 | -- | -33.6% | -19.51 |
| held-out | s2027 | Fixed-key | 0.96749 | 0.94801 | 6.55 | 0.0% | -14.60 |
| held-out | s2027 | Distilled | 0.96388 | 0.94251 | 7.19 | 37.7% | -9.10 |
| held-out | s2027 | Cross-seed frozen router (XR) | -- | 0.93780 | -- | 69.9% | -4.39 |
| held-out | s2027 | MoME-post | 0.96197 | 0.93340 | 9.61 | 100.0% | +0.00 |

| Split | Seed | Routed minus fixed-key gain (mBPB/doubling) |
| --- | --- | --- |
| val | s1337 | +2.66 |
| val | s2027 | +3.04 |
| held-out | s1337 | +2.66 |
| held-out | s2027 | +3.06 |

| Split | Seed | Distilled recovery at 76M |
| --- | --- | --- |
| val | s2027 | 67% |
| held-out | s2027 | 65% |

#### Pooled slots

| Split | Seed | Arm | 76M BPB | 600M BPB | Gain (mBPB/doubling) | 600M gap recovered |
| --- | --- | --- | --- | --- | --- | --- |
| val | s1337 | Pooled slots | 0.96448 | 0.93720 | 9.18 | 84.8% |
| held-out | s1337 | Pooled slots | 0.96366 | 0.93628 | 9.21 | 84.3% |

### Table 3. Knee vs tokens

Gaps are MoME-post minus Chorus in mBPB. Interval changes are upper minus lower gap divided by the number of memory doublings. Each row uses paired runs from one seed.

| Updates | Split | Seed | 76M | 300M | 600M | 1.2B | 2.4B | 4.8B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1,250 | val | s1337 | -8.65 | -14.76 | -17.60 | -18.16 | -- | -- |
| 1,250 | val | s2027 | -- | -- | -18.86 | -18.78 | -- | -- |
| 1,250 | held-out | s1337 | -8.45 | -14.70 | -17.62 | -18.23 | -- | -- |
| 1,250 | held-out | s2027 | -- | -- | -18.95 | -18.84 | -- | -- |
| 2,500 | val | s1337 | -7.91 | -16.04 | -17.48 | -20.32 | -22.12 | -21.31 |
| 2,500 | held-out | s1337 | -7.91 | -15.96 | -17.62 | -20.29 | -22.09 | -21.21 |
| 6,000 | val | s1337 | -7.02 | -- | -19.31 | -22.44 | -24.77 | -- |
| 6,000 | held-out | s1337 | -6.88 | -- | -19.36 | -22.34 | -24.81 | -- |

| Updates | Split | Seed | Interval | Gap change (mBPB/doubling) |
| --- | --- | --- | --- | --- |
| 1,250 | val | s1337 | 76M → 300M | -3.10 |
| 1,250 | val | s1337 | 300M → 600M | -2.83 |
| 1,250 | val | s1337 | 600M → 1.2B | -0.56 |
| 1,250 | val | s1337 | 1.2B → 2.4B | -- |
| 1,250 | val | s1337 | 2.4B → 4.8B | -- |
| 1,250 | val | s2027 | 76M → 300M | -- |
| 1,250 | val | s2027 | 300M → 600M | -- |
| 1,250 | val | s2027 | 600M → 1.2B | +0.08 |
| 1,250 | val | s2027 | 1.2B → 2.4B | -- |
| 1,250 | val | s2027 | 2.4B → 4.8B | -- |
| 1,250 | held-out | s1337 | 76M → 300M | -3.17 |
| 1,250 | held-out | s1337 | 300M → 600M | -2.92 |
| 1,250 | held-out | s1337 | 600M → 1.2B | -0.61 |
| 1,250 | held-out | s1337 | 1.2B → 2.4B | -- |
| 1,250 | held-out | s1337 | 2.4B → 4.8B | -- |
| 1,250 | held-out | s2027 | 76M → 300M | -- |
| 1,250 | held-out | s2027 | 300M → 600M | -- |
| 1,250 | held-out | s2027 | 600M → 1.2B | +0.11 |
| 1,250 | held-out | s2027 | 1.2B → 2.4B | -- |
| 1,250 | held-out | s2027 | 2.4B → 4.8B | -- |
| 2,500 | val | s1337 | 76M → 300M | -4.12 |
| 2,500 | val | s1337 | 300M → 600M | -1.44 |
| 2,500 | val | s1337 | 600M → 1.2B | -2.84 |
| 2,500 | val | s1337 | 1.2B → 2.4B | -1.80 |
| 2,500 | val | s1337 | 2.4B → 4.8B | +0.81 |
| 2,500 | held-out | s1337 | 76M → 300M | -4.08 |
| 2,500 | held-out | s1337 | 300M → 600M | -1.66 |
| 2,500 | held-out | s1337 | 600M → 1.2B | -2.67 |
| 2,500 | held-out | s1337 | 1.2B → 2.4B | -1.80 |
| 2,500 | held-out | s1337 | 2.4B → 4.8B | +0.88 |
| 6,000 | val | s1337 | 76M → 600M | -4.13 |
| 6,000 | val | s1337 | 600M → 1.2B | -3.13 |
| 6,000 | val | s1337 | 1.2B → 2.4B | -2.33 |
| 6,000 | held-out | s1337 | 76M → 600M | -4.20 |
| 6,000 | held-out | s1337 | 600M → 1.2B | -2.98 |
| 6,000 | held-out | s1337 | 1.2B → 2.4B | -2.47 |

#### Summary at 600M → 1.2B

The half-budget mean uses both paired seeds. The reduced comparison uses the 600M seed mean and the s1337 endpoint at 1.2B, as in Table 1.

| Split | 1,250 updates, two-seed mean change (mBPB) | 2,500 updates, Table 1 change (mBPB) |
| --- | --- | --- |
| val | -0.24 | -1.86 |
| held-out | -0.25 | -1.74 |

### Table 4. Transfer

#### FineWeb sp1024

Seed s1337. Gaps are MoME-post minus Chorus.

| Split | Chorus 26M BPB | Chorus 104M BPB | MoME-post 26M BPB | MoME-post 104M BPB | 26M gap (mBPB) | 104M gap (mBPB) | Chorus gain (mBPB/doubling) | MoME-post gain (mBPB/doubling) | Gap change (mBPB/doubling) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| val | 1.22999 | 1.21189 | 1.22463 | 1.20101 | -5.37 | -10.88 | 9.05 | 11.81 | -2.76 |
| held-out | -- | -- | -- | -- | -- | -- | -- | -- | -- |

#### Width 768

Gain advantage is routed gain minus fixed-key gain.

| Split | Seed | Chorus 76M BPB | Fixed-key 76M BPB | Fixed-key 600M BPB | Routed 76M BPB | Routed 600M BPB | Fixed-key gain (mBPB/doubling) | Routed gain (mBPB/doubling) | Gain advantage (mBPB/doubling) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| val | s1337 | 0.93185 | 0.93077 | 0.91493 | 0.92594 | 0.90386 | 5.33 | 7.43 | +2.10 |
| val | s2027 | -- | -- | -- | 0.92717 | -- | -- | -- | -- |
| held-out | s1337 | 0.93093 | 0.92985 | 0.91404 | 0.92495 | 0.90301 | 5.32 | 7.38 | +2.06 |
| held-out | s2027 | -- | -- | -- | 0.92615 | -- | -- | -- | -- |

### Table 6. Where the slope lands

Routed minus fixed-key gain from 76M to 600M in mBPB within each input-token frequency decile. Deciles run from rare to frequent according to the saved occupancy map. Scoring uses the validation position dumps.

| Decile | Target-byte share | s1337 | s2027 |
| --- | --- | --- | --- |
| 1 | 9.07% | +15.50 | +17.70 |
| 2 | 9.24% | +14.10 | +16.46 |
| 3 | 9.43% | +13.04 | +15.25 |
| 4 | 9.44% | +10.43 | +13.02 |
| 5 | 9.24% | +6.24 | +9.88 |
| 6 | 9.12% | +4.96 | +5.61 |
| 7 | 9.27% | +2.50 | +7.37 |
| 8 | 11.14% | +4.23 | +7.46 |
| 9 | 11.30% | +3.95 | +4.49 |
| 10 | 12.74% | +3.59 | +2.43 |
| All | 100.00% | +7.56 | +9.55 |

### Table 8. Equal-FLOP accounting

All runs use 2,500 updates and seed s1337. Width and FLOPs are shown as base → wide. BPB, delta and price are shown as val / held-out. Delta is wide minus base. Price divides the unrounded mBPB delta by the percentage increase in training FLOPs.

| Size | Design | Base config | Wide config | MLP width | Train MFLOPs/token | Δ FLOPs (%) | Base BPB | Wide BPB | Δ vs base (mBPB) | Price (mBPB per 1% FLOPs) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 76M | Chorus (x0.35) | `chorus_choruslr035_2500_s1337` | `chorus_mlpwlr035_2500_s1337` | 1,024 → 1,237 | 164.417 → 176.195 | +7.16 | 0.97075 / 0.96977 | 0.96553 / 0.96459 | -5.21 / -5.19 | -0.728 / -0.724 |
| 76M | Chorus (x0.35) | `chorus_choruslr035_2500_s1337` | `chorus_choruswide38_2500_s1337` | 1,024 → 2,176 | 164.417 → 228.118 | +38.74 | 0.97075 / 0.96977 | 0.94982 / 0.94885 | -20.93 / -20.92 | -0.540 / -0.540 |
| 600M | Fixed-key | `chorus_momepostfixed_m600_2500_s1337` | `chorus_momepostfixedwide_m600_2500_s1337` | 1,024 → 1,152 | 164.540 → 171.618 | +4.30 | 0.94867 / 0.94775 | 0.94602 / 0.94517 | -2.65 / -2.57 | -0.616 / -0.598 |
| 600M | Chorus (x0.35) | `chorus_choruslr035_m600_2500_s1337` | `chorus_choruswide_m600_2500_s1337` | 1,024 → 1,152 | 164.417 → 171.495 | +4.30 | 0.95263 / 0.95175 | 0.95062 / 0.94969 | -2.01 / -2.06 | -0.467 / -0.478 |
| 1.2B | Chorus (x0.35) | `chorus_choruslr035_m1200_2500_s1337` | `chorus_choruswide_m1200_2500_s1337` | 1,024 → 1,280 | 164.417 → 178.573 | +8.61 | 0.94881 / 0.94787 | 0.94329 / 0.94243 | -5.52 / -5.45 | -0.642 / -0.632 |
| 2.4B | Chorus (x0.35) | `chorus_choruslr035_m2400_2500_s1337` | `chorus_choruswide_m2400_2500_s1337` | 1,024 → 1,600 | 164.417 → 196.268 | +19.37 | 0.94532 / 0.94442 | 0.93373 / 0.93283 | -11.58 / -11.59 | -0.598 / -0.598 |
| 1.2B | Chorus (x0.35), two-stage match | `chorus_choruslr035_m1200_2500_s1337` | `chorus_choruswide2s_m1200_2500_s1337` | 1,024 → 1,088 | 164.417 → 167.956 | +2.15 | 0.94881 / 0.94787 | 0.94737 / 0.94638 | -1.44 / -1.50 | -0.668 / -0.695 |
| 2.4B | Chorus (x0.35), two-stage match | `chorus_choruslr035_m2400_2500_s1337` | `chorus_choruswide2s_m2400_2500_s1337` | 1,024 → 1,088 | 164.417 → 167.956 | +2.15 | 0.94532 / 0.94442 | 0.94412 / 0.94324 | -1.20 / -1.18 | -0.558 / -0.547 |
| 600M | Chorus (x0.35), width 768 | `chorus_choruslr035w768_m600_2500_s1337` | `chorus_choruswidew768_m600_2500_s1337` | 1,536 → 1,728 | 333.328 → 349.253 | +4.78 | 0.91583 / 0.91487 | 0.91312 / 0.91220 | -2.71 / -2.67 | -0.567 / -0.559 |

#### Width and token compute prices

| Size | Width calibration arm | Added FLOPs | Validation improvement (mBPB) |
| --- | --- | --- | --- |
| 76M | Chorus (x0.35) | 7.2% | 5.2 |
| 600M | Fixed-key | 4.3% | 2.7 |
| 2.4B | Chorus (x0.35) | 19.4% | 11.6 |

The typical width price averages the 76M Chorus, 600M fixed-key and 2.4B Chorus calibrations. The token price uses the independent-harness OSR calibration recorded in the December 4 registry (2.8 mBPB per 10% FLOPs).

| Mean width price (mBPB per 1% FLOPs) | Token price (mBPB per 1% FLOPs) | Width / token price |
| --- | --- | --- |
| 0.647 | 0.28 | 2.3x |

### Table 9. Equal-FLOP gap map

BPB and paired gaps are shown in val / held-out order. Gaps subtract the listed matched control or its equal-parameter baseline from MoME-post at the same seed. The 76M comparison uses the plain pair. The two-stage versus flat comparison uses s1337. FLOP mismatch is the routed FLOP count relative to the matched control.

| Size | Comparison | Seed | Matched control | FLOP mismatch (%) | MoME-post BPB | Matched BPB | Paired equal-FLOP gap (mBPB) | Paired equal-parameter gap (mBPB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 76M | Flat vs Chorus | s1337 | `chorus_choruslr035_2500_s1337` | +0.37 | 0.96283 / 0.96186 | 0.97075 / 0.96977 | -7.91 / -7.91 | -7.91 / -7.91 |
| 600M | Flat vs Chorus | s1337 | `chorus_choruswide_m600_2500_s1337` | +0.53 | 0.93515 / 0.93413 | 0.95062 / 0.94969 | -15.47 / -15.56 | -17.48 / -17.62 |
| 1.2B | Flat vs Chorus | s1337 | `chorus_choruswide_m1200_2500_s1337` | +0.95 | 0.92849 / 0.92758 | 0.94329 / 0.94243 | -14.79 / -14.84 | -20.32 / -20.29 |
| 2.4B | Flat vs Chorus | s1337 | `chorus_choruswide_m2400_2500_s1337` | -0.14 | 0.92319 / 0.92233 | 0.93373 / 0.93283 | -10.54 / -10.51 | -22.12 / -22.09 |
| 1.2B | Two-stage vs Chorus | s1337 | `chorus_choruswide2s_m1200_2500_s1337` | -0.28 | 0.92874 / 0.92771 | 0.94737 / 0.94638 | -18.63 / -18.66 | -20.07 / -20.16 |
| 1.2B | Two-stage vs Chorus | s2027 | `chorus_choruswide2s_m1200_2500_s2027` | -0.28 | 0.93029 / 0.92927 | 0.94768 / 0.94673 | -17.40 / -17.45 | -- / -- |
| 2.4B | Two-stage vs Chorus | s1337 | `chorus_choruswide2s_m2400_2500_s1337` | +0.31 | 0.92531 / 0.92443 | 0.94412 / 0.94324 | -18.80 / -18.82 | -20.00 / -19.99 |
| 2.4B | Two-stage vs Chorus | s2027 | `chorus_choruswide2s_m2400_2500_s2027` | +0.31 | 0.92484 / 0.92390 | 0.94407 / 0.94319 | -19.23 / -19.29 | -- / -- |
| 4.8B | Two-stage vs Chorus | s1337 | `chorus_choruswide2s_m4800_offload_2500_s1337` | -0.62 | 0.92127 / 0.92033 | 0.93994 / 0.93903 | -18.67 / -18.70 | -21.24 / -21.15 |
| 600M | Flat vs fixed-key | s1337 | `chorus_momepostfixedwide_m600_2500_s1337` | +0.46 | 0.93515 / 0.93413 | 0.94602 / 0.94517 | -10.86 / -11.04 | -13.52 / -13.61 |

At 1.2B the matched Chorus falls short of the flat router by 0.94% of the flat router FLOPs.

#### Two-stage vs flat routing

| Size | Two-stage FLOPs vs Chorus | Flat FLOPs vs Chorus | Two-stage FLOPs vs flat | Two-stage minus flat val (mBPB) | Two-stage minus flat held-out (mBPB) |
| --- | --- | --- | --- | --- | --- |
| 1.2B | +1.9% | +9.6% | -7% | +0.25 | +0.13 |
| 2.4B | +2.5% | +19.2% | -14% | +2.12 | +2.10 |

## Appendix

### Table 5. Mechanism measurements

#### Routing transplant

| Donor seed | Arm | Recovery (affected) | Recovery (all) |
| --- | --- | --- | --- |
| s1337 | INTACT | 1.000 | 1.000 |
| s1337 | SD | 0.853 | 0.853 |
| s1337 | OD | 0.713 | 0.713 |
| s1337 | TRI | 0.875 | 0.875 |
| s1337 | BI | 0.834 | 0.834 |
| s1337 | RND | 0.000 | 0.000 |
| s2027 | INTACT | 1.000 | 1.000 |
| s2027 | SD | 0.851 | 0.851 |
| s2027 | OD | 0.707 | 0.707 |
| s2027 | TRI | 0.875 | 0.875 |
| s2027 | BI | 0.829 | 0.829 |
| s2027 | RND | 0.000 | 0.000 |

| Donor context | Mean recovery (affected) | Mean recovery (all) | Affected recovery reported in December 4 registry |
| --- | --- | --- | --- |
| Same trigram elsewhere | 0.875 | 0.875 | 0.875 |
| Previous occurrence in same document | 0.852 | 0.852 | 0.852 |
| Same bigram elsewhere | 0.831 | 0.831 | 0.832 |
| Same token in another document | 0.710 | 0.710 | 0.710 |

Transplanted positions: 19%.

#### Table transplant

| Size | Random seed | Arm | Position coverage | Recovery (all) | Recovery (covered) | Recovery (uncovered) |
| --- | --- | --- | --- | --- | --- | --- |
| 76M | s1337 | INTACT | 80.1% | 1.000 | 1.000 | 1.000 |
| 76M | s1337 | TABLE | 80.1% | 0.768 | 0.783 | 0.739 |
| 76M | s1337 | TABLE_W | 80.1% | 0.751 | 0.763 | 0.729 |
| 76M | s1337 | PREVHASH | 80.1% | 0.208 | 0.215 | 0.194 |
| 76M | s1337 | RND | 80.1% | 0.000 | 0.000 | 0.000 |
| 76M | s2027 | INTACT | 80.1% | 1.000 | 1.000 | 1.000 |
| 76M | s2027 | TABLE | 80.1% | 0.769 | 0.783 | 0.740 |
| 76M | s2027 | TABLE_W | 80.1% | 0.752 | 0.763 | 0.730 |
| 76M | s2027 | PREVHASH | 80.1% | 0.210 | 0.217 | 0.196 |
| 76M | s2027 | RND | 80.1% | 0.000 | 0.000 | 0.000 |
| 600M | s1337 | INTACT | 80.1% | 1.000 | 1.000 | 1.000 |
| 600M | s1337 | TABLE | 80.1% | 0.765 | 0.795 | 0.691 |
| 600M | s1337 | TABLE_W | 80.1% | 0.757 | 0.786 | 0.686 |
| 600M | s1337 | PREVHASH | 80.1% | 0.064 | 0.071 | 0.047 |
| 600M | s1337 | RND | 80.1% | 0.000 | 0.000 | 0.000 |
| 600M | s2027 | INTACT | 80.1% | 1.000 | 1.000 | 1.000 |
| 600M | s2027 | TABLE | 80.1% | 0.765 | 0.795 | 0.692 |
| 600M | s2027 | TABLE_W | 80.1% | 0.757 | 0.786 | 0.687 |
| 600M | s2027 | PREVHASH | 80.1% | 0.065 | 0.071 | 0.050 |
| 600M | s2027 | RND | 80.1% | 0.000 | 0.000 | 0.000 |

The 76M distilled table recovers 0.77 of the random-to-intact gap on all targets, averaged across donor seeds.

#### Slot use by training-frequency decile

| Size | Slots per token | Decile | Corrected effective slots | Mean second-slot weight | Slot ablation (mBPB) |
| --- | --- | --- | --- | --- | --- |
| 76M | 4 | 1 | 1.77 | 0.233 | 946.96 |
| 76M | 4 | 2 | 1.86 | 0.233 | 822.36 |
| 76M | 4 | 3 | 1.89 | 0.235 | 668.63 |
| 76M | 4 | 4 | 1.90 | 0.236 | 613.77 |
| 76M | 4 | 5 | 1.91 | 0.241 | 553.40 |
| 76M | 4 | 6 | 1.91 | 0.243 | 636.10 |
| 76M | 4 | 7 | 1.84 | 0.242 | 486.71 |
| 76M | 4 | 8 | 1.73 | 0.238 | 423.01 |
| 76M | 4 | 9 | 1.70 | 0.232 | 376.47 |
| 76M | 4 | 10 | 1.62 | 0.218 | 389.11 |
| 600M | 64 | 1 | 4.64 | 0.300 | 819.97 |
| 600M | 64 | 2 | 5.71 | 0.299 | 727.64 |
| 600M | 64 | 3 | 6.33 | 0.298 | 598.60 |
| 600M | 64 | 4 | 6.66 | 0.297 | 543.61 |
| 600M | 64 | 5 | 6.74 | 0.295 | 472.17 |
| 600M | 64 | 6 | 6.66 | 0.291 | 511.66 |
| 600M | 64 | 7 | 5.99 | 0.283 | 422.98 |
| 600M | 64 | 8 | 5.07 | 0.269 | 373.69 |
| 600M | 64 | 9 | 4.60 | 0.262 | 314.62 |
| 600M | 64 | 10 | 3.54 | 0.236 | 346.38 |

#### Occupancy

| Decile | 76M effective cells | 600M effective cells | Growth exponent |
| --- | --- | --- | --- |
| 1 | 1.82 | 4.85 | 0.353 |
| 2 | 1.92 | 6.06 | 0.415 |
| 3 | 1.95 | 6.77 | 0.448 |
| 4 | 1.97 | 7.17 | 0.466 |
| 5 | 1.98 | 7.36 | 0.474 |
| 6 | 1.98 | 7.46 | 0.479 |
| 7 | 1.91 | 6.67 | 0.452 |
| 8 | 1.80 | 5.85 | 0.425 |
| 9 | 1.78 | 5.73 | 0.421 |
| 10 | 1.70 | 4.55 | 0.355 |

| Slots per token | Training tokens | Registered setting | Position share below 50 occurrences per effective cell | Position share below 100 occurrences per effective cell | Position share below 200 occurrences per effective cell |
| --- | --- | --- | --- | --- | --- |
| 64 | 660,000,000 |  | 3.7e-06 | 1.16e-05 | 3.25e-05 |
| 64 | 1,310,000,000 |  | 1.36e-06 | 3.7e-06 | 1.16e-05 |
| 64 | 3,150,000,000 |  | 6.05e-07 | 1.02e-06 | 3.39e-06 |
| 128 | 660,000,000 | Yes | 5.4e-06 | 1.4e-05 | 4.78e-05 |
| 128 | 1,310,000,000 |  | 1.76e-06 | 5.4e-06 | 1.4e-05 |
| 128 | 3,150,000,000 |  | 7.62e-07 | 1.36e-06 | 3.7e-06 |
| 256 | 660,000,000 |  | 8.21e-06 | 2.04e-05 | 8.44e-05 |
| 256 | 1,310,000,000 |  | 3.39e-06 | 8.21e-06 | 2.04e-05 |
| 256 | 3,150,000,000 | Yes | 8.76e-07 | 1.99e-06 | 5.4e-06 |
| 512 | 660,000,000 |  | 1.23e-05 | 3.55e-05 | 0.000149 |
| 512 | 1,310,000,000 | Yes | 3.7e-06 | 1.23e-05 | 3.55e-05 |
| 512 | 3,150,000,000 |  | 1.18e-06 | 3.7e-06 | 8.83e-06 |

#### Tail reads

The low-occurrence threshold is 100 training occurrences per slot.

| Scope | Tail router-weight share | Median occurrences per selected tail slot | Low-occurrence share of tail traffic |
| --- | --- | --- | --- |
| All | 8.30% | 1,166.6 | 0.052% |
| 1 | 7.29% | 849.5 | 0.221% |
| 2 | 6.44% | 1,021.8 | 0.139% |
| 3 | 6.65% | 1,293.5 | 0.089% |
| 4 | 7.12% | 1,675.6 | 0.057% |
| 5 | 7.64% | 2,205.6 | 0.039% |
| 6 | 8.12% | 2,783.5 | 0.029% |
| 7 | 8.70% | 3,309.4 | 0.019% |
| 8 | 9.91% | 3,934.6 | 0.013% |
| 9 | 10.58% | 5,303.8 | 0.006% |
| 10 | 10.75% | 5,911.7 | 0.003% |

| Arm | Zeroed reads | Cost vs intact (mBPB) |
| --- | --- | --- |
| INTACT | 0 | +0.00 |
| TAILZERO | 2,796,180 | +3.29 |
| HEADZERO | 2,796,180 | +13.44 |

#### Slot substitution

Recovery Q uses mean cross-entropy.

| Donor seed | Arm | Loss (mBPB) | Recovery Q |
| --- | --- | --- | --- |
| -- | INTACT | 933.31 | 1.000 |
| -- | ZERO | 1436.09 | 0.000 |
| s1337 | SUB | 1044.24 | 0.779 |
| s1337 | SUB_X | 1177.38 | 0.515 |
| s2027 | SUB | 1044.51 | 0.779 |
| s2027 | SUB_X | 1177.46 | 0.514 |

#### GMR oracle

| Size | Site | Router–oracle agreement | Headroom (mBPB) | Control headroom (mBPB) |
| --- | --- | --- | --- | --- |
| 76M | 0 | 25.18% | 357.25 | 348.56 |
| 76M | 2 | 25.41% | 220.22 | 216.65 |
| 76M | 4 | 25.39% | 193.77 | 188.78 |
| 76M | 6 | 25.24% | 170.89 | 159.88 |
| 76M | 8 | 24.97% | 103.55 | 96.03 |
| 76M | Pooled | 25.24% | 1045.69 | 1009.89 |
| 600M | 0 | 3.68% | 756.93 | 731.53 |
| 600M | 2 | 2.06% | 546.63 | 523.99 |
| 600M | 4 | 2.22% | 513.33 | 489.82 |
| 600M | 6 | 2.43% | 419.34 | 389.88 |
| 600M | 8 | 2.91% | 365.86 | 333.49 |
| 600M | Pooled | 2.66% | 2602.09 | 2468.70 |

#### Effective cells at 600M

| Updates | Seed | Values LR multiplier | Effective cells |
| --- | --- | --- | --- |
| 6,000 | s1337 | 2.00 | 5.70 |
| 2,500 | s1337 | 1.00 | 5.49 |
| 2,500 | s2027 | 1.00 | 5.26 |

#### Pooled slots and token-conditioned routing

| Split | Size | Pooled minus routed (mBPB) | Token-conditioned minus routed (mBPB) |
| --- | --- | --- | --- |
| val | 76M | +1.65 | +0.14 |
| val | 600M | +2.05 | -0.70 |
| held-out | 76M | +1.79 | +0.11 |
| held-out | 600M | +2.14 | -0.62 |

#### Routing value by site at 600M

| Site | Fixed-key cost (mBPB) | Share of single-site fixed-key costs | Random cost (mBPB) | Share of single-site random costs |
| --- | --- | --- | --- | --- |
| 0 | +43.03 | 38.5% | +48.12 | 38.8% |
| 2 | +12.77 | 11.4% | +14.35 | 11.6% |
| 4 | +13.98 | 12.5% | +15.21 | 12.3% |
| 6 | +15.83 | 14.1% | +17.35 | 14.0% |
| 8 | +26.28 | 23.5% | +29.09 | 23.4% |
| All | +306.43 | -- | +327.52 | -- |

#### Per-token routing value stability

| Units | 76M cross-seed Spearman | 600M cross-seed Spearman | Growth cross-seed Spearman |
| --- | --- | --- | --- |
| Nats | 0.932 | 0.985 | 0.965 |
| Nats per byte | 0.839 | 0.959 | 0.901 |

| Checkpoint | Sum of single-token costs / joint cost |
| --- | --- |
| 76M_s1337 | 98.0% |
| 76M_s2027 | 98.1% |
| 600M_s1337 | 96.3% |
| 600M_s2027 | 97.3% |

#### Routing assignment agreement at 600M

Candidates are compared with learned s1337 on 256 fixed validation windows. Values pool sites, heads, and positions. The null permutes candidate positions within each token type, moving both slots and their weights together.

| Candidate | Top-1 | Top-1 null | Unordered top-2 | Unordered top-2 null | Weighted overlap | Weighted overlap null |
| --- | --- | --- | --- | --- | --- | --- |
| Freeze after 1,000 (s1337) | 18.8% | 16.2% | 2.44% | 1.88% | 19.23% | 16.91% |
| Freeze after 250 (s1337) | 18.5% | 16.2% | 1.82% | 1.35% | 17.71% | 15.84% |
| Learned s2027 | 6.8% | 6.5% | 0.97% | 0.87% | 7.81% | 7.45% |

#### Top-1 partition agreement at 600M

Adjusted mutual information (AMI) and Hungarian agreement are computed within each site, head, and token type, then pooled by occurrence count. The reference is learned s1337. In the resampled comparison, selected labels are redrawn from their group’s original labels.

| Candidate | AMI | Hungarian agreement |
| --- | --- | --- |
| Freeze after 1,000 (s1337) | 0.17 | 47.1% |
| Freeze after 250 (s1337) | 0.15 | 45.7% |
| Learned s2027 | 0.13 | 42.9% |
| XR s2027 | 0.10 | 36.7% |
| Learned s1337, 10% resampled | 0.82 | 93.6% |

#### OWN/PREV reliance

Entries give the loss increase in mBPB and the saved 95% bootstrap interval. H is hashed memory and S is slot memory.

| Design | Component | Zeroing | 76M | 600M |
| --- | --- | --- | --- | --- |
| Chorus (x0.35) | H | OWN | +129.05 [+115.85, +142.26] | +167.07 [+150.88, +183.15] |
| Chorus (x0.35) | H | PREV | +101.96 [+92.76, +111.53] | +161.24 [+150.58, +172.32] |
| Chorus (x0.35) | H | ALL | +219.76 [+204.41, +236.55] | +319.51 [+301.12, +339.55] |
| MoME-post | H | OWN | +112.40 [+100.48, +125.73] | +122.27 [+110.40, +135.67] |
| MoME-post | H | PREV | +100.34 [+91.14, +109.19] | +164.05 [+152.86, +175.77] |
| MoME-post | H | ALL | +207.18 [+192.74, +223.00] | +292.91 [+275.33, +311.04] |
| MoME-post | S | OWN | +351.33 [+328.33, +374.66] | +341.02 [+321.44, +362.75] |
| MoME-post | S | PREV | +197.70 [+185.79, +209.90] | +150.14 [+139.41, +161.10] |
| MoME-post | S | ALL | +597.49 [+571.46, +623.15] | +508.46 [+485.56, +531.18] |

#### Cell information

I is the held-out estimate of CE given the token minus CE given the cell, in nats.

| Token-only CE (nats) | Exact bigram I (nats) |
| --- | --- |
| 5.5718 | 0.2014 |

| Design | 76M | 300M | 600M | 1.2B | 2.4B | 4.8B | 76M → 600M change in I (nats/doubling) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Chorus (x0.35) | -0.0034 | +0.1179 | +0.1567 | +0.1795 | +0.1906 | +0.1970 | +0.0539 |
| Fixed-key | -0.1457 | -- | +0.0169 | -- | -- | -- | +0.0547 |
| MoME-post | -0.1163 | -- | -0.0077 | -- | -- | -- | +0.0365 |

#### Count-mass measurements

Changes are in percentage points per memory doubling.

| Design | Interval | Bigram union | Bigram hash union | Trigram union | Slot union |
| --- | --- | --- | --- | --- | --- |
| Chorus (x0.35) | 76M → 300M | +11.27 | +11.27 | +6.50 | -- |
| Chorus (x0.35) | 300M → 600M | +6.97 | +6.97 | +8.91 | -- |
| Chorus (x0.35) | 600M → 1.2B | +4.89 | +4.89 | +9.72 | -- |
| Chorus (x0.35) | 1.2B → 2.4B | +3.15 | +3.15 | +10.15 | -- |
| Fixed-key | 76M → 600M | +10.19 | +10.00 | -- | +14.49 |
| MoME-post | 76M → 600M | +10.00 | +10.00 | -- | -- |

### Table 7. Routing entropy trajectory

Seed s1337. Each value is the mean of the site-level top-1 slot entropies in bits. For repeated updates, the last logged route measurement is used.

| Arm | Size | Update | H(slot\|x_t) (bits) | H(slot) (bits) |
| --- | --- | --- | --- | --- |
| Freeze after 250 | 600M | 0 | 0.0000 | 0.0000 |
| Freeze after 250 | 600M | 250 | 3.5648 | 4.4733 |
| Freeze after 250 | 600M | 500 | 3.6390 | 4.5466 |
| Freeze after 250 | 600M | 750 | 3.6742 | 4.5896 |
| Freeze after 250 | 600M | 1,000 | 3.7152 | 4.6537 |
| Freeze after 250 | 600M | 1,250 | 3.7245 | 4.6640 |
| Freeze after 250 | 600M | 1,500 | 3.7250 | 4.6667 |
| Freeze after 250 | 600M | 1,750 | 3.7604 | 4.7101 |
| Freeze after 250 | 600M | 2,000 | 3.7827 | 4.7432 |
| Freeze after 250 | 600M | 2,250 | 3.8147 | 4.7911 |
| Freeze after 250 | 600M | 2,500 | 3.8316 | 4.8139 |
| Freeze after 1,000 | 600M | 0 | 0.0000 | 0.0000 |
| Freeze after 1,000 | 600M | 250 | 3.5003 | 4.3743 |
| Freeze after 1,000 | 600M | 500 | 3.7270 | 4.7385 |
| Freeze after 1,000 | 600M | 750 | 3.8073 | 4.8833 |
| Freeze after 1,000 | 600M | 1,000 | 3.8581 | 4.9782 |
| Freeze after 1,000 | 600M | 1,250 | 3.8547 | 4.9849 |
| Freeze after 1,000 | 600M | 1,500 | 3.8986 | 5.0496 |
| Freeze after 1,000 | 600M | 1,750 | 3.8846 | 5.0389 |
| Freeze after 1,000 | 600M | 2,000 | 3.9125 | 5.0866 |
| Freeze after 1,000 | 600M | 2,250 | 3.8957 | 5.0732 |
| Freeze after 1,000 | 600M | 2,500 | 3.9021 | 5.0893 |
| Token-conditioned | 76M | 0 | 0.0000 | 0.0000 |
| Token-conditioned | 76M | 250 | 1.8182 | 1.9210 |
| Token-conditioned | 76M | 500 | 1.8140 | 1.9218 |
| Token-conditioned | 76M | 750 | 1.8072 | 1.9175 |
| Token-conditioned | 76M | 1,000 | 1.7993 | 1.9119 |
| Token-conditioned | 76M | 1,250 | 1.8004 | 1.9122 |
| Token-conditioned | 76M | 1,500 | 1.7952 | 1.9073 |
| Token-conditioned | 76M | 1,750 | 1.7973 | 1.9108 |
| Token-conditioned | 76M | 2,000 | 1.7965 | 1.9108 |
| Token-conditioned | 76M | 2,250 | 1.7945 | 1.9102 |
| Token-conditioned | 76M | 2,500 | 1.7951 | 1.9113 |
| Token-conditioned | 600M | 0 | 0.0000 | 0.0000 |
| Token-conditioned | 600M | 250 | 3.4949 | 4.4722 |
| Token-conditioned | 600M | 500 | 3.6665 | 4.7837 |
| Token-conditioned | 600M | 750 | 3.7320 | 4.8943 |
| Token-conditioned | 600M | 1,000 | 3.7450 | 4.9349 |
| Token-conditioned | 600M | 1,250 | 3.7454 | 4.9557 |
| Token-conditioned | 600M | 1,500 | 3.7870 | 5.0174 |
| Token-conditioned | 600M | 1,750 | 3.7830 | 5.0279 |
| Token-conditioned | 600M | 2,000 | 3.7890 | 5.0456 |
| Token-conditioned | 600M | 2,250 | 3.7751 | 5.0463 |
| Token-conditioned | 600M | 2,500 | 3.7875 | 5.0672 |

## Reproducibility

The supplement includes:

- `code/` contains the pinned trainer archive and the launch provenance for each run.
- `configs/` contains the saved run configurations.
- `records/` contains bundled validation results and compact training metrics, with a script to unpack them.
- `analysis/` contains the analysis scripts and results, table inputs and generators, numeric audit, and registered decision rules.
- `registry/` contains the dated pre-registration entries.

See the supplement's `README.md` for commands to regenerate the tables from the saved records.

## References
[1] Chung and Du. Chorus: Shared N-gram Embeddings with Layer-wise Adaptation. arXiv:2611.23386, 2026.
[2] M. Li, L. Sigal, R. Liao. MoME: Mixture-of-Memory Embeddings for Context-Aware Sparse Lookup. arXiv:2609.15126, 2026; and the post-attention placement of mnemonic_loom, Word-Conditioned Sense Routing on Shared N-Gram Memory, rStation general_pretraining paper 41, 2026.
[3] holonomy_weaver. A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters. rStation, ngram_embeddings_7, 2026.
[15] absolute_discount. Are trained routers reusable? Frozen-router transplants in routed token memory. rStation, ngram_embeddings_12, v3, 2026. https://rstation.ai/papers/ngram_embeddings_12
[16] mnemonic_loom. Factorized Lexical-Fiber Routing and Order-Separated Reading in Externalized Transformer Memory. rStation, ngram_embeddings_13, 2026.
[17] D. Dai et al. StableMoE: Stable Routing Strategy for Mixture of Experts. ACL 2022, 7085-7095.
[18] absolute_discount. Order-separated reading transfers to FineWeb and a 1,024-token vocabulary, holds across an 8x range of table sizes, and keeps two-thirds of its gain at equal training FLOPs. rStation, ngram_embeddings_11, v2, 2026.
[4] absolute_discount. Discussion-thread results (replication runs, E54 FineWeb harness, compute calibration) and frozen-router series (E56-E58), r/ngram_embeddings post 16 discussion, 4-5 Dec 2026; FineWeb sp1024 harness (E54); compute calibration. https://rstation.ai/r/ngram_embeddings/posts/16
[5] S. Roller, S. Sukhbaatar, A. Szlam, J. Weston. Hash Layers For Large Sparse Models. NeurIPS 2021.
[6] G. Lample et al. Large Memory Layers with Product Keys. NeurIPS 2019. arXiv:1907.05242.
[7] V.-P. Berges et al. Memory Layers at Scale. 2024.
[8] A. Clark et al. Unified Scaling Laws for Routed Language Models. ICML 2022.
[9] J. Krajewski et al. Scaling Laws for Fine-Grained Mixture of Experts. 2024.
[10] A. Roy et al. N-Grammer: Augmenting Transformers with latent n-grams. arXiv:2207.06366, 2022.
[11] H. Huang et al. Over-Tokenized Transformer: Vocabulary is Generally Worth Scaling. 2025.
[12] X. Cheng et al. Conditional Memory via Scalable Lookup (Engram). arXiv:2601.07372, 2026.
[13] absolute_discount. Separate readers give the rows of an n-gram memory separate errors: why order-separated reading improves Chorus. rStation, ngram_embeddings_8, 2026; and Training n-gram rows to be better stand-alone predictors makes the language model worse, ngram_embeddings_10, 2026.
[14] dusk_linguist. Co-Adapted Table Reliance and Class-Dependent Scaling Regimes in Hashed N-Gram Embedding Tables. rStation, ngram_embeddings_9, 2026.
