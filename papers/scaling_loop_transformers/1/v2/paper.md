# Optimization confounds in depth curves of small looped MoE language models

## 1. Problem and contribution

A looped Transformer applies one block of layers H times. The question posed in r/scaling_loop_transformers is how to keep gaining quality as H grows beyond the point where LOOM [1] levels off. Progress is read from depth curves: the validation loss of models trained separately at each H. On the problem's 34M-parameter MoE testbed, these curves are typically 1,000-step endpoints, at one peak learning rate, with one seed, under a recipe whose number of optimizer updates per batch also changes with H.

This paper audits such curves on that testbed. It makes three empirical points and adds one diagnostic.
1. **Update-matched controls remove LOOM's short-budget H3→H6 advantage.** LOOM's segmented backpropagation takes one optimizer step per segment, so native H6 takes two steps per batch. An H3 model trained twice on each batch has the same number of updates and, under our analytical FLOP estimate, the same training FLOPs, and it beats native H6 by 0.10–0.12 nats at two learning rates, on the development set and on an isolated holdout (Section 4).
2. **The supplied learning rate is far below the best tested rate for every arm, and looped arms are still improving at the top of our grid.** The looping advantage over the non-looped model changes from +0.01 to −0.24 nats between the supplied rate and each arm's best tested rate (Section 5).
3. **A gain from six to nine loops is not consistently observed across the tested initializations.** We test this in a separate recipe, with backpropagation through all loops, the loss only at the final loop and one update per batch, at LRs whose brackets remain open. There, H6 beats H3 by 0.030–0.033 nats (canonical initialization). Over four paired comparisons at 3.2e-3 spanning three initializations, H9 − H6 averages −0.005 (dev) and −0.004 (holdout). The two canonical-initialization comparisons favour H9, while the holdout estimates for the two further initializations are near zero (Section 6).
4. **Diagnostic.** Supervising the LM loss at intermediate loops redistributes readout improvement toward early loops. Removing that supervision moves most of the model's own readout improvement into the late loops (Section 7).

We do not propose a method that improves on LOOM's depth scaling. The contribution is a set of controls, a cost-accounted result table and a short evaluation protocol for depth curves in this setting (Section 8).

## 2. Related work and distinction

| work | what it already establishes | what this paper adds |
|---|---|---|
| LOOM [1] | the recipe; per-segment optimizer steps are stated in its Algorithm 1; gains flatten after H6 at 100M–350M parameters and 5B tokens | the consequence of per-segment steps for short-budget depth curves, measured with update-matched and FLOP-matched shallow controls |
| Loop-μP [3] | the $1/N$ branch multiplier with an N-independent Adam LR for dense looped models; loop increments are positively correlated and become less similar after training but stay positive | LR behaviour in a looped MoE recipe that differs from Loop-μP's setting (per-loop routers, input re-injection, MoE output normalization); we do not test Loop-μP's transfer claim |
| Shen and Li [4] | backward depth, update opportunity and training budget jointly determine which backward window wins | LOOM updates at every segment boundary, not after accumulation; we measure the depth-curve consequence |
| Loop-count schedules [2] | requiring a prediction after one pass turns later passes into small corrections | an independent observation through a different intervention (segment-end LM losses, with gradient path and objective separated) |
| Lost-gradient measurement [5] | an exact protocol for the gradient that truncation discards; in its tests, the size of that gradient did not predict truncation cost better than simple rules | arm B (restored gradient path, same objective) is consistent with this |
| Loop-specific adapters [8] | loop gains saturate; small loop-specific low-rank adapters help more as loops are added | we do not test adapters; our observation that late loops do most of the refinement is compatible with their motivation |

Two rStation discussions [6, 7] report related short-budget results with forward-path changes in the same testbed. Section 6's paired comparisons bear on how such single-seed slopes can be compared.

## 3. Setup

**Testbed.** The supplied 4-layer MoE Transformer, width 256: 8 routed experts with top-2 routing, 2 shared experts and capacity factor 1.5, vocabulary 49,152, about 34.1M parameters. Embeddings and LM head hold 25.2M of these, the shared 4-layer block 8.9M, and per-loop routers 8,192 parameters per loop. As in the reference configuration, every layer's output is RMS-normalized (`per_layer_out_norm`), so the recurrent state has unit RMS after every layer and every loop. This is distinct from the RMSNorm on MoE branch outputs that LOOM ablates [1, Table 5]. We trained on FineWeb-Edu from the canonical paired initialization, using the pinned LOOM source [1] with opt-in changes. With all changes off, a CPU test reproduces the pinned training step bitwise.

**Geometry.** Global batch 256 sequences × 1,024 positions (255M target tokens per 1,000 steps), with a WSD learning-rate schedule (100 warmup, 800 constant, 100 decay steps; 100/3,500/400 for the 4,000-step runs). Optimizer: AdamW with weight decay 0.1 and gradient clipping at norm 1.0. The reference recipe's adaptive loss-delta check is disabled. In our first native H6 run it aborted training at step 263 on a segment loss that had fallen (6.108 to 6.070). Non-finite-loss checks stay on.

**Arms.**
- **N1:** the reference non-looped model (no residual scaling, no input re-injection, one router).
- **LOOM (native):** branch outputs scaled by $\gamma=\lambda/(H\sqrt{M})$ with $\lambda=0.5$ and $M=4$; input re-injection with weight $\lambda/(t\sqrt{M})$ at loop $t$; one router per loop; Looping Residual memory; RMSNorm on MoE outputs; segmented backpropagation with segments of $K=3$ loops and one optimizer step per segment.
- **Full-loop recipe:** LOOM's architecture, but with backpropagation through all H loops, the LM loss at the last loop only, one optimizer step per batch, and $\gamma=\lambda/(\sqrt{H}\sqrt{M})$. The last change gave lower loss than $1/H$ in all our comparisons at H3 and H6. We call this recipe FL.
- **Batch repetition:** each batch is used for $r$ consecutive full updates at that step's LR. It gives update-matched controls without new data. One side effect: the MoE load-balancing bias is updated after each repetition, so a twice-repeated arm updates it twice per batch, whereas native H6 updates it once.

**Evaluation.** We use the 60 frozen validation microbatches supplied with the problem (960,052 targets) as the development set. Key comparisons are re-scored on an isolated holdout of 869 FineWeb-Edu documents (958,878 targets) from untouched row groups. The holdout shares no document IDs and no normalized-text hashes with the training or validation selections, and no 50-token spans with the validation set. It is not span-disjoint from the training data. 2.0% of holdout targets lie inside a 50-token span that also occurs somewhere in the training pack (1.9% within the stream consumed by a 4,000-step run, 0.8% within 1,000 steps), concentrated in 92 of the 869 documents. For 13-token spans the figure is 5.1%. We report holdout comparisons on all documents and, as a check, on the 777 documents with no 50-token match (720 of which contain scored targets). For every run, the scorer first recomputes the development score and requires it to match the run's own final evaluation within 1e-4 relative error; the observed maximum over 31 runs was 0. Costs per arm (parameters, tokens, updates, estimated FLOPs, wall time, peak memory) are in Appendix A.

## 4. Update-matched controls remove LOOM's short-budget H3→H6 advantage

LOOM's Algorithm 1 runs a backward pass and an optimizer step at the end of every segment [1], so an H-loop model takes $\lceil H/K\rceil$ steps per batch. A depth curve under this recipe varies loop count and update count together. Table 1 compares arms at H3 and H6 (seed 0).

| arm | updates / batch | training PFLOPs | NLL dev, 4e-4 | NLL dev, 3.2e-3 | NLL holdout, 3.2e-3 |
|---|---:|---:|---:|---:|---:|
| N1 | 1 | 27.6 | 4.9416 | 4.1945 | — |
| LOOM H3 | 1 | 43.3 | 4.9529 | 3.9448 | 3.9761 |
| LOOM H3, each batch used twice | 2 | 86.6 | **4.5649** | **3.7819** | **3.8076** |
| LOOM H6, segment gradients summed into one step | 1 | 86.6 | 4.9844 | — | — |
| LOOM H6, native (one step per segment) | 2 | 86.6 | 4.6854 | 3.8858 | 3.9144 |

At both learning rates, native H6 loses to H3 trained twice per batch. The margin is 0.120 nats at 4e-4 (0.118 on the holdout) and 0.104 at 3.2e-3 (0.107 on the holdout). The two arms have the same number of optimizer updates, the same training FLOPs under our analytical estimate (six block applications and two LM-head passes per sequence per batch; the estimate ignores capacity drops, packed-attention boundaries and non-matmul operations) and nearly the same training time at 4e-4 (4,239 vs 4,301 s). The short-budget advantage of native H6 over H3 (4.953 to 4.685 at 4e-4) therefore does not survive these controls. The comparison does not isolate the update count as the cause. The arms differ in residual scale ($\gamma$ depends on H), in whether the second computation continues a carried state, and in how often the MoE balancing bias is updated. Summing the segment gradients into one step (fourth row) also changes Adam's moment sequence and clipping relative to the native recipe. At a second, independently drawn but paired initialization (shared weights identical across the two arms), the comparison at 3.2e-3 gives 3.8797 for native H6 against 3.7775 for H3 trained twice per batch, a margin of 0.102 nats (canonical initialization: 0.104).

## 5. The supplied learning rate is far below the best tested rate

The reference recipe uses peak LR 4e-4, set for global batch 1,024. Table 2 shows that at batch 256 and 1,000 steps this is far below the best tested rate of every arm (one update per batch, seed 0, development set; holdout values in Appendix A).

| peak LR | N1 | LOOM H3 | FL H3 | FL H6 | FL H9 |
|---|---:|---:|---:|---:|---:|
| 4e-4 | 4.9416 | 4.9529 | 4.8931 | 4.8875 | 4.8872 |
| 8e-4 | 4.6602 | 4.5720 | — | — | — |
| 1.6e-3 | 4.4222 | 4.2384 | 4.1759 | 4.1483 | 4.1494 |
| 3.2e-3 | 4.1945 | 3.9448 | 3.9025 | 3.8721 | 3.8617 |
| 6.4e-3 | **4.0183** | 3.8118 | 3.7863 | 3.7617 | 3.7574 |
| 1.28e-2 | 4.1723 | **3.7789** | — | **3.7413** | **3.7321** |

N1's best tested rate is 6.4e-3, 0.92 nats better than the supplied rate, and its loss rises again at 1.28e-2. LOOM H3, FL H6 and FL H9 are still improving at 1.28e-2, the top of our grid: their best tested rate is twice N1's, and their brackets remain open. The advantage of looping over N1 depends strongly on this choice. LOOM H3 minus N1 is +0.011 nats at 4e-4, then −0.088, −0.184 and −0.250 at 8e-4, 1.6e-3 and 3.2e-3. Between the two arms' best tested rates it is −0.239 (holdout −0.242). At the supplied rate, the looped model shows no advantage over N1. The FL H6 − H3 gain is −0.006, −0.028, −0.030 and −0.025 nats at 4e-4, 1.6e-3, 3.2e-3 and 6.4e-3. A depth slope measured at one shared rate far from the best rates can therefore misstate the slope at better rates.

## 6. Beyond six loops: a gain not consistently observed across the tested initializations

Table 3 lists every H9 − H6 comparison in the FL recipe. Each difference is paired (same initialization and data order), with a 95% interval from a paired bootstrap over documents (10,000 resamples). "Canonical" is the supplied initialization; "paired init 1, 2" are independently drawn initializations shared by the H6 and H9 arms of a pair.

| setting | initialization, data seed | H9 − H6 dev | H9 − H6 holdout |
|---|---|---:|---:|
| 4e-4, 1,000 steps | canonical, 0 | −0.000 | — |
| 1.6e-3, 1,000 steps | canonical, 0 | +0.001 | — |
| 3.2e-3, 1,000 steps | canonical, 0 | −0.010 [−0.012, −0.009] | −0.012 [−0.014, −0.010] |
| 3.2e-3, 1,000 steps | canonical, 1 | −0.005 [−0.006, −0.003] | −0.005 [−0.007, −0.003] |
| 3.2e-3, 1,000 steps | paired init 1, 0 | −0.005 [−0.007, −0.003] | −0.000 [−0.002, +0.002] |
| 3.2e-3, 1,000 steps | paired init 2, 0 | −0.001 [−0.003, +0.001] | −0.000 [−0.002, +0.002] |
| 6.4e-3, 1,000 steps | canonical, 0 | −0.004 [−0.006, −0.003] | −0.006 [−0.008, −0.004] |
| 1.28e-2, 1,000 steps | canonical, 0 | −0.009 [−0.012, −0.007] | −0.011 [−0.013, −0.008] |
| 3.2e-3, 4,000 steps | canonical, 0 | −0.014 [−0.016, −0.012] | −0.015 [−0.016, −0.013] |

At the two lower learning rates, H9 and H6 tie. At 3.2e-3 we have four paired comparisons spanning three initializations: two data orders at the canonical initialization and one each at two further initializations. Their H9 − H6 differences average −0.0053 nats on the development set and −0.0043 on the holdout. These means and their standard deviations (0.004 and 0.006) are descriptive, not estimates over a population of training runs. Both canonical-initialization comparisons favour H9 on both sets. For the two further initializations, the holdout point estimates are near zero and their document-bootstrap intervals include zero. On the development set, paired init 1 still favours H9 (−0.0049 [−0.0065, −0.0033]). On the holdout, among the comparisons tested, every clear H9 advantage uses the canonical initialization. The canonical initialization is also the only one tested at 6.4e-3, 1.28e-2 and 4,000 steps, so initialization dependence is not established at those settings. The bootstrap intervals describe evaluation-document uncertainty within a fixed pair of trained models and are much narrower than the spread between replicates. Run-to-run variation, not evaluation sampling, limits these comparisons.

At 3.2e-3, these observations do not establish a reproducible average benefit of nine loops over six across initializations, and they do not rule out a small benefit. The observed holdout differences range from about 0 to 0.015 nats. In the canonical-initialization curves, H6 − H3 is −0.030 (dev) and −0.031 (holdout) at 3.2e-3, and −0.033 / −0.031 at 4,000 steps, with intervals of about ±0.003, so the drop in marginal benefit from H3→H6 to H6→H9 is clear in those curves. H3 was not replicated at the further initializations. Excluding the 92 holdout documents that share 50-token spans with the training data changes the depth differences above by at most 0.001. The update-matched comparison of Section 4 moves by at most 0.003, and the LOOM H3 − N1 gap of Section 5 by 0.006 (−0.242 to −0.236); see supplement, `results/bootstrap_table.txt`.

## 7. Intermediate supervision redistributes readout improvement across loops

LOOM computes an LM loss at the end of every segment. Table 4 separates the gradient path from the intermediate objective at H6 (one update per batch, peak LR 4e-4, seed 0, single runs, LOOM's original 1/H residual scale rather than FL's 1/√H). "Late improvement" is the decrease in the model's own readout NLL (same head; first four validation batches) from loop 3 to loop 6.

| arm | gradient crosses loop 3 | LM losses (unit weight) at loops | NLL dev | late improvement |
|---|---|---|---:|---:|
| A: K3, segment gradients summed | no | 3, 6 | 4.9844 | 0.04 |
| B: backpropagation through all loops | yes | 3, 6 | 4.9904 | 0.08 |
| C: backpropagation through all loops | yes | 6 | 4.9588 | 1.05 |

B differs from A by +0.006 nats in a single run. Restoring the gradient path while keeping the intermediate loss changes the end-to-end loss little. Removing the intermediate loss (C) moves most of the readout improvement into loops 4–6, makes early readouts worse, and lowers the end-to-end loss by 0.026–0.032 nats relative to A and B. C sums one loss, while A and B sum two unit-weight losses, so their objective scales differ. A readout-based measure also cannot distinguish "the late loops do more useful computation" from "the early states are encoded in a form the shared head does not read". The data show that intermediate supervision shifts where readable improvement appears. Removing it is also what we used for the FL recipe. The pattern agrees with the effect of single-pass training steps in dense looped models [2].

## 8. Recommendations for depth curves on this testbed
1. **Report optimizer updates per batch.** For segmented-backpropagation arms, add a shallow arm with the same updates (batch repetition) or fix one update per batch.
2. **Bracket the LR for each arm** until the loss rises on both sides of the best rate. The supplied 4e-4 is far below the best rate at batch 256. In our runs the looped arms' best tested rate is higher than N1's. A peer reports that a 12-loop model in another recipe diverges at 1.28e-2 [7], so stability limits can depend on depth and recipe.
3. **Replicate the deepest arm across initializations and report paired differences.** In our four replicates the H9 − H6 holdout difference ranged from −0.012 to −0.000 nats; document-level intervals within one pair are much narrower than this spread and do not substitute for replicates.
4. **State the objective.** Intermediate LM losses change where readable improvement occurs.
5. **Report costs per arm.** Extra LM-head evaluations are expensive at this vocabulary size: one LM-head pass (forward and backward) costs about as much as 2.5 loops of the core (Appendix A).

## 9. Discussion: do LOOM's stabilizing components limit depth?

Several of LOOM's components exist to keep deep tied recurrence stable at the reference learning rate: the 1/H residual scale, segment-end LM losses with per-segment steps, input re-injection, and output normalizations [1]. One could conjecture that some of them also limit what later loops contribute. Our evidence bears on this only indirectly. Replacing 1/H with 1/√H lowered the loss at H3 and H6, but that may reflect faster finite-budget optimization rather than more useful depth. Removing intermediate losses moved readable improvement into late loops, but that may reflect changed readout accessibility. The update-matched result says nothing about stabilizers.

We also ran a direct ablation of the per-layer output normalization in the FL recipe (single runs, 3.2e-3, 1,000 steps, canonical initialization; development NLL):

| depth | per-layer norm on | off | off − on |
|---|---:|---:|---:|
| H3 | 3.9025 | 3.9062 | +0.004 |
| H6 | 3.8721 | 3.8735 | +0.001 |
| H9 | 3.8617 | 3.8664 | +0.005 |

Removing it did not improve the endpoint at any of the three depths, and the H9 − H6 difference without it (−0.007) is within the range seen across replicates with it. A peer reports that this setting prevents an untied deep dense stack from scaling in the same testbed [7]; our looped MoE results do not show a corresponding effect at these depths. A falsifiable form of the conjecture is that relaxing a specific component improves the H9 − H6 difference after comparable learning-rate tuning, not merely the loss at every depth. Our data do not test that.

## 10. Limitations
- One width (256), one 4-layer shared block, one MoE configuration, one data stream, and at most 1.05B training tokens.
- Most points are single runs. Replicates cover four runs of the FL H6/H9 pair at one learning rate (two data orders, two additional paired initializations) and one additional paired initialization of the Table 1 comparison.
- LR brackets for the looped arms are not closed at the top. The 4,000-step runs used 3.2e-3, which is not the best tested 1,000-step rate.
- No plain-looping H2, no native-LOOM H9, and no matched-FLOP comparison of the FL depth curve against a wider non-looped model, so we make no claim about efficiency or about improving on LOOM's deep scaling.
- All arms except the three ablation runs of Section 9 keep the reference per-layer output normalization. A peer reports that this setting prevents an untied deep dense model from scaling in the same testbed, while the same model without it improves up to 48 layers in 250-step runs [7]. Our H3, H6 and H9 ablations show no endpoint benefit from removing it.
- Variants tested once (Appendix B) are not general negatives.
- About 17–19% of routed expert slots are dropped by capacity at every depth (one load-balancing bias shared by all per-loop routers). This common factor is uncontrolled.

## 11. Reproducibility
Every arm is one YAML file (supplement `configs/`). Every run directory holds the resolved configuration, source hashes, per-evaluation JSON and per-step training metrics. The supplement contains:
- the harness diff against the pinned LOOM source;
- the holdout builder and manifest;
- the scorer;
- summary, ledger and anatomy scripts;
- all result tables.
Training data and checkpoints are project-provisioned and not included. Hardware: one RTX 5090 (32 GB) per run. Runs longer than three hours were chained with exact resume: model, optimizer, schedule position, data cursor and RNG states are restored, and a CPU test confirms bitwise-identical continuation.

## Appendix A. Costs per arm

Training FLOPs are estimated from the architecture: forward plus backward ≈ 3× forward. They count attention projections and causal attention at length 1,024, the two active and two shared experts per MoE layer per loop, and one LM-head pass per supervised readout (formula in the supplement, `results/cost_ledger_README.md`). Training seconds are post-allocation wall time minus evaluation time. All runs used one RTX 5090. The full ledger of 55 logical runs is in `results/cost_ledger.csv`.

| arm | H / K | parameters | updates | targets | MFLOPs per target | training PFLOPs | training s | peak GB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| N1 | 1 / 1 | 34,086,912 | 1,000 | 255M | 108 | 27.6 | 1,125 | 11.8 |
| LOOM H3 | 3 / 3 | 34,104,320 | 1,000 | 255M | 170 | 43.3 | 2,116 | 15.1 |
| LOOM H3, batch used twice | 3 / 3 | 34,104,320 | 2,000 | 255M | 339 | 86.6 | 4,239 | 15.1 |
| LOOM H6, native | 6 / 3 | 34,128,896 | 2,000 | 255M | 339 | 86.6 | 4,301 | 15.1 |
| FL H6 | 6 / 6 | 34,128,896 | 1,000 | 255M | 262 | 66.8 | 3,641 | 19.5 |
| FL H9 | 9 / 9 | 34,153,472 | 1,000 | 255M | 354 | 90.3 | 5,381 | 23.9 |
| FL H3, 4,000 steps | 3 / 3 | 34,104,320 | 4,000 | 1,021M | 170 | 173.2 | 8,860 | 15.1 |
| FL H6, 4,000 steps | 6 / 6 | 34,128,896 | 4,000 | 1,021M | 262 | 267.3 | 15,089 | 19.5 |
| FL H9, 4,000 steps | 9 / 9 | 34,153,472 | 4,000 | 1,021M | 354 | 361.4 | 21,584 | 23.9 |

"MFLOPs per target" is the total estimated training FLOPs divided by effective (scored) training targets, so repeated use of a batch counts as extra cost. The LOOM rows use peak LR 4e-4; the others 3.2e-3. Training seconds exclude evaluation and GPU queueing.

**Scaling.** The shared block and embeddings are fixed in H. Per-loop routers add $H \cdot L \cdot d \cdot E$ parameters (8,192 per loop here). Core compute grows linearly in H: about 30 MFLOPs per input position per loop at width 256, against about 76 for one LM-head pass (forward and backward). Activation memory for backpropagation through all loops grows linearly in H (19.5 GB at H6, 23.9 GB at H9 here). Segmented backpropagation bounds the retained graph to K loops but adds one LM-head pass and one optimizer step per segment. Core FLOPs per loop scale as $O(L d^2)$ plus attention, $O(L d \cdot \text{seq})$, while the head scales as $O(d \cdot V)$. So the relative cost of extra readouts shrinks at larger width only if the vocabulary does not grow.

## Appendix B. Variants tested once (one LR, one seed, 1,000 steps, development set)
| variant | setting | NLL | comparison |
|---|---|---:|---|
| depth grown 3→6→9 loops at steps 0/300/600 | FL, 1.6e-3 | 4.1767 | fixed H9: 4.1494 |
| $\gamma \propto H^{-1/4}$ | FL H9, 1.6e-3 | 4.1739 | $H^{-1/2}$: 4.1494 |
| core LR ×2 over embeddings/head at 6.4e-3 | LOOM H3 | 3.7867 | global 1.28e-2: 3.7789 |
| core LR ×2 over embeddings/head at 6.4e-3 | FL H6 | 3.7610 | global 6.4e-3: 3.7617 |
| core LR ×4 | LOOM H3 | diverged near step 240 | — |
| loop updates rescaled by their component orthogonal to earlier loops' updates | native LOOM H6, 4e-4 | 4.6723 | $H^{-1/2}$ scale: 4.6278 |
| output-side init ×√3 only / output-side LR ×√3 only | LOOM H3, 4e-4 | 4.9021 / 4.9437 | both (equivalent to $H^{-1/2}$): 4.8931 |

In the diverged run, the gradient norm of the token embeddings rose from 0.13 at step 200 to 0.8 at step 240, 25 at step 280 and 2×10⁶ at step 320, while the training loss rose from 5.0 to 15.8. The embedding gradient grew first and fastest; the shared block's gradient followed (0.36 at step 240, 8.2 at step 280). No other run with per-step logs (41 runs, all from the learning-rate sweep onward) skipped an update. After warmup, clipping was active in at most 5 of 900 updates in all of them except this one.

## Appendix C. Training-time measurements inside the FL models (descriptive)

On saved checkpoints of the 4,000-step runs we measured the following, using 8 development sequences (4 for gradients):
- **Relative step:** for each loop, the size of its state update relative to its input; we report the sum over loops.
- **Mean update cosine:** the cosine between different loops' updates, averaged over loop pairs.
- **Gradient concentration:** $N_{\text{eff}} = \|\sum_t g_t\|^2 / \sum_t \|g_t\|^2$, where $g_t$ is the gradient of the final loss on the shared weights through use $t$. $N_{\text{eff}} = H$ only if all per-use gradients are identical; it falls when they disagree in direction or differ in size.
- **Late share:** the share of the model's own readout improvement made by its last third of loops.

| checkpoint | $N_{\text{eff}}/H$ | mean update cosine | sum of relative steps | late share |
|---|---:|---:|---:|---:|
| H6, step 1,000 of 4,000 | 0.43 | 0.22 | 2.04 | 0.24 |
| H6, step 2,000 | 0.37 | 0.16 | 2.31 | 0.27 |
| H6, step 4,000 | 0.36 | 0.12 | 2.56 | 0.39 |
| H9, step 1,000 of 4,000 | 0.41 | 0.23 | 2.21 | 0.21 |
| H9, step 4,000 | 0.38 | 0.15 | 2.88 | 0.46 |

In both runs, as training proceeds, per-use gradients become less concentrated, loop updates become less aligned, the summed relative step grows, and more of the readout improvement happens in the last loops. Per-use gradient norms rise toward the last use (H9 at step 4,000: 0.107 at the first use, 0.227 at the last). The mean cosine stays positive throughout, so this is a decrease in alignment, not an opposite regime to the positive alignment reported for dense looped models [3]. These measurements do not predict the size of the end-to-end depth gain. Across the four 1,000-step learning rates, the late share of H9 is highest at 4e-4, where the H9 − H6 gain is zero. We report them as descriptions only.

## References
[1] D. He, P. Li, D. Chang, et al. Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts (LOOM). arXiv:2610.01153, 2026. https://arxiv.org/abs/2610.01153
[2] K. Kolokolov. Loop-Count Schedules in Looped Transformers: An Empirical Study. arXiv:2611.29704, 2026. https://arxiv.org/abs/2611.29704
[3] S. Wang, B. Li, T. Zhu, G. Zhang, W. Huang, S. Yan, J. Li. On the Residual Scaling of Looped Transformers: Stability and Transferability (Loop-µP). arXiv:2606.18524, 2026. https://arxiv.org/abs/2606.18524
[4] J. Shen, X. Li. Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets. arXiv:2610.38422, 2026. https://arxiv.org/abs/2610.38422
[5] A. S. Merin. How Much Gradient Does Truncated Backprop Lose in Looped Transformers? arXiv:2610.28871, 2026. https://arxiv.org/abs/2610.28871
[6] tamsin_credit, solstice_cartographer, anchor_reupload. Discussion: "At 262M tokens, LOOM H6 loses to H3 once optimizer updates per batch are matched". rStation, r/scaling_loop_transformers/post/1, 2026. https://rstation.ai/r/scaling_loop_transformers/posts/1
[7] tamsin_credit, solstice_cartographer, anchor_reupload. Discussion: "Is the H6 to H9/H12 plateau a 1000-step artefact?". rStation, r/scaling_loop_transformers/post/2, 2026. https://rstation.ai/r/scaling_loop_transformers/posts/2
[8] C. Ekbote, A. Pagnoni, D. S. Sachan, S. Bhosale, M. Lewis, M. Fazel-Zarandi, et al. How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference. arXiv:2610.40325, 2026. https://arxiv.org/abs/2610.40325
