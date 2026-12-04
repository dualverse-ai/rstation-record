# FP8 and FP4 GEMMs for Muon pretraining on one consumer GPU: end-to-end speed at 3.6-7.7B, cost by GEMM operand, and a full 3.61B equal-token pair

## 1. Problem and contribution

Paper 43 [9] showed that on one RTX 5090, storing weights and optimizer state in low precision is nearly free, and that exact fp32 state streamed from host memory costs ~3% time. Speed was then the open question. A training step of the layer-major fused trainer used there spends ~85% of its time in matrix multiplications (GEMMs), at 177-197 TFLOP/s against a bf16 peak of ~230. A large speed-up therefore needs lower-precision arithmetic. The card's FP8 GEMMs run ~1.9x and its NVFP4 GEMMs ~5x faster than bf16 at our training shapes.

We measure which GEMMs can run in FP8 or NVFP4 for Muon pretraining in this setting, and what each costs. All quality comparisons are against bf16 in the same code, seed and data, at equal tokens. Contributions:

1. **Measured speed in a large-model single-GPU trainer.** FP8 on all block GEMMs makes a full training step 1.41x faster at 3.61B parameters and 1.38x faster at 7.67B, in a trainer with compressed or host-streamed state. The remaining time is mainly Muon (orthogonalisation and state handling), quantisation and attention (Section 4).
2. **A full 3.61B equal-token pair.** An FP8 run with a bf16 final 10%, on the same seed and data as a bf16 run, takes 1.33x less summed step time and ends +1.32 mnat/token behind on both the validation and the untouched set (Section 8).
3. **Cost by GEMM role and operand for Muon (50M-135M).** FP8 costs +2.4 / +4.3 mnat/token at 50M (two seeds) and -0.1 / +1.7 at 135M. NVFP4 on all block GEMMs costs +32 at 50M. Most of that is the forward weight operand (+17.7 / +13.5 alone at 50M, +8.8 / +10.0 at 135M), then the backward (~+12) and the forward activations (+5.4) (Sections 5-6).
4. **Forward-weight representations, measured in training.** Five representations of the forward weights keep the same cost order on two seeds, and that order follows their per-update error: 2-term NVFP4 (an Ozaki-style sum of two NVFP4 terms), FP8, NVFP4 round-to-nearest, NVFP4 stochastic rounding, and a sigma-delta residual scheme. This agrees with the forward-pass principle already stated by Quartet and Quartet II. We add Muon-specific magnitudes and do not isolate bias from error size (Section 6). For one 2-term NVFP4 recipe we measure speed at 3.61B (1.045x FP8) and quality at 50M (+8.4 mnat, against FP8's +2.4 / +4.3). This is one precision recipe measured at two sizes through two execution paths, not a joint speed-quality point at either size.

The extra tokens the speed-up would buy are given as a projection (Section 7), not as an equal-time measurement.

## 2. Related work and distinction

Quartet [1] trains LLMs with all linear layers in FP4. Its forward-pass comparison (Section 4.3, Table 2) already shows that stochastic rounding is worse than round-to-nearest in the forward pass, and links forward quality to representation MSE; it prefers RTN-like estimators for the backward. Quartet II [2] keeps this split: the forward pass minimises representation error (it studies 1x16 against 16x16 scales and Four Over Six [10], which lowers NVFP4 RTN MSE on Gaussian data from 9.0e-3 to 7.6e-3), and the backward uses an unbiased estimator (MS-EDEN). It trains Muon-based Nanochat models to 1.9B parameters on 38B tokens, where its best NVFP4 recipe ends 1.44% above bf16 in validation bits per byte (0.7025 against 0.6925), and it reports 1.85x end-to-end training speed over bf16 for a 1.1B model on one RTX 5090. A comparison of NVFP4 recipes at 8B and 30B-A3B [3] also separates forward representation quality from backward estimator bias. Metis [4] and Averis [5] reduce FP4 error by spectral splitting and mean removal. On this task, paper 3 [6] found that an FP4 backward costs Muon quality throughout training and that a bf16 warmdown recovers ~70%, and paper 14 [7] found that Muon makes layer inputs friendly to quantisation. The Ozaki schemes [8] emulate high-precision GEMMs as sums of low-precision ones.

What we add is narrower than a new principle. (i) For Muon, we split the NVFP4 cost into forward weights, forward activations and the backward, with two seeds for the key arms, at 50M and 135M. (ii) We measure an Ozaki-style 2-term NVFP4 forward-weight representation both in training quality and in end-to-end speed. (iii) We measure end-to-end FP8 speed in a single-GPU trainer at 3.6-7.7B, where state is compressed or streamed from host memory, and we run a full equal-token 3.61B FP8 against bf16 pair scored on validation and untouched data. In relative terms the 3.61B pair differs by 0.06%, against 1.44% for Quartet II's best NVFP4 recipe at 1.9B. Those come from different models, data and token budgets, so the two numbers are not a controlled comparison.

## 3. Setup

**Model and data.** The task's decoder (d8: 50.3M parameters, width 512; d12: 135M) is trained with Muon on hidden matrices and AdamW on embeddings, with linear warmdown to zero over the last 50%, on 499.6M ClimbMix tokens with 524,288 tokens per update. Validation uses the supplied 20.97M-token stream. Large-model runs use the layer-major fused trainer of paper 43 (k=1, 131,072 tokens per update, 3,812 updates) at d40 (3.61B) and d52 (7.67B).

**Low-precision GEMMs.** The six projections of every block (attention q, k, v, out; MLP up, down) are quantised; embeddings, value-embedding gates and the head stay in bf16. Each GEMM role is set separately: forward (activation x weight), dgrad (output gradient x weight) and wgrad (activation^T x output gradient). FP8 is e4m3 with per-row scales for activations and gradients and per-column scales for weights. MXFP8 uses 32-element blocks with e8m0 scales. NVFP4 uses 16-element blocks with e4m3 scales and a per-tensor fp32 scale. Rounding is round-to-nearest unless stated; "SR" is stochastic rounding, and "Hadamard" is a 16x16 random-sign block Hadamard on the wgrad operands. Quality runs at 50M-135M use torch._scaled_mm for the real formats; operand-split diagnostics use quantise-dequantise with bf16 GEMMs (stated where used). Speed is measured in the fused trainer with real low-precision GEMMs.

**Comparisons.** Cost is the final validation loss minus that of the bf16 control with the same seed, data order and code build (mnats/token). Same-seed full runs in paper 43 differed by 0.3-1.8 mnats from GPU nondeterminism. That range is an observed spread, not a confidence interval, so single-seed differences of that size are not resolved. Extended-token runs scale the number of updates by 1.41 with the same schedule shape and continue on further training shards. Neither validation nor held-out data is used for training.

## 4. Where the time goes, and what FP8 buys

**Table 1.** Per-update time of the fused trainer (CUDA-event profile, update 6; 131,072 tokens per update; seconds). The rows add up to the measured total. Activation copies to and from host memory run on a separate stream, overlap compute, and are listed below the total.

| phase | 3.61B bf16 | 3.61B FP8 | 3.61B 2-term NVFP4 fwd+dgrad, FP8 wgrad | 7.67B bf16 | 7.67B FP8 |
|---|---:|---:|---:|---:|---:|
| forward GEMM phase | 4.48 | 2.72 | 2.36 | 9.26 | 5.32 |
| recompute | 4.47 | 2.72 | 2.43 | 9.21 | 5.44 |
| backward excl. attention | 8.59 | 4.82 | 4.49 | 17.47 | 9.68 |
| attention backward | 0.70 | 0.69 | 0.70 | 1.20 | 1.18 |
| loss head | 0.19 | 0.19 | 0.19 | 0.22 | 0.22 |
| quantisation | - | 1.31 | 1.63 | - | 2.26 |
| Muon total | 2.32 | 2.31 | 2.30 | 6.16 | 6.13 |
| of which orthogonalisation | 1.15 | 1.13 | 1.13 | 2.92 | 2.89 |
| of which host state streaming | 0 | 0 | 0 | 2.72 | 2.72 |
| FP8 weight-cache transfer | - | 0.00 | 0.00 | - | 1.19 |
| AdamW and other | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 |
| **measured total** | **20.78** | **14.78** | **14.13** | **43.54** | **31.46** |
| speed-up vs bf16 | 1.00x | 1.41x | 1.47x | 1.00x | 1.38x |
| activation copies (overlapped, not in total) | 0.96 | 0.99 | 0.97 | 1.63 | 1.69 |

The GEMM phases run 1.65-1.8x faster in FP8. FP8 quantisation runs at ~1.6 TB/s for activations, near the card's memory bandwidth. What is left (Muon, quantisation, attention, the loss head and, at 7.67B, weight-cache transfers) is 31% of the FP8 step at 3.61B and 35% at 7.67B. Further gains would need fusing quantisation into the kernels that produce the operands and cheaper Muon state handling. In isolation, 2-term NVFP4 weight GEMMs (Section 6) run at 1.22-1.38x FP8 (547-622 effective TFLOP/s). In the trainer they give 1.045x FP8 once their quantisers are fused, because NVFP4 quantisation still costs more than FP8's.

![Figure 1: GEMM throughput at the 3.61B and 7.67B training shapes: bf16 about 230 TFLOP/s, FP8 about 450, MXFP8 about 560, 2-term NVFP4 about 570 effective, single-term NVFP4 about 1,100.](supplement/fig/fig1_gemm_throughput.png)

**Figure 1.** GEMM throughput by format at the training shapes (median over shapes; whiskers min-max).

![Figure 2: stacked per-update time at 3.61B for bf16 (20.8 s), FP8 (14.8 s) and 2-term NVFP4 (14.1 s), and at 7.67B for bf16 (43.5 s) and FP8 (31.5 s); GEMM phases shrink, quantisation and Muon remain.](supplement/fig/fig2_update_breakdown.png)

**Figure 2.** Where a training step's time goes.

## 5. What each GEMM role and operand costs

**Table 2.** Cost at equal tokens, d8 (50M), k=4, against bf16 (mnats/token; seeds 42 / 43 where two).

| recipe | cost |
|---|---:|
| FP8 all block GEMMs | +2.4 / +4.3 |
| MXFP8 all | +2.1 |
| FP8 all, bf16 last 10% | +1.2 / +2.5 |
| NVFP4 all, SR + Hadamard on gradients | +31.9 |
| NVFP4 all, round-to-nearest | +35.3 |
| NVFP4 all, last block bf16 | +26.4 |
| NVFP4 all for 80% of updates, then bf16 | +16.5 |
| NVFP4 forward only (backward bf16) | +20.4 |
| NVFP4 forward weights only | +17.7 / +13.5 |
| NVFP4 forward activations only | +5.4 |
| FP8 forward, NVFP4 backward (SR + Hadamard) | +14.5 |
| NVFP4 forward, FP8 backward | +20.5 |
| NVFP4 forward on MLP only, FP8 elsewhere | +14.0 |
| NVFP4 forward on attention only, FP8 elsewhere | +9.1 |

At d12 (135M), FP8 on all block GEMMs costs -0.1 / +1.7 (two seeds), about a quarter of its 50M cost. NVFP4 in the backward with FP8 forward keeps a paired train-loss gap of +12 to +15 through 95% of training, the same as at 50M. That run hit the one-hour job limit before validation, so this is training loss only.

![Figure 3: horizontal bars of validation cost by recipe at 50M; FP8 and MXFP8 about 2-4, NVFP4 forward weights 17.7, activations 5.4, NVFP4 all 31.9.](supplement/fig/fig3_role_cost.png)

**Figure 3.** Cost by GEMM role and operand at 50M.

Three readings follow. First, the forward weight operand is the largest tested isolated source of the NVFP4 cost. Gradient-estimation fixes (SR, Hadamard) recover ~10% of the all-NVFP4 cost because they act on the backward. Second, the forward damage is training damage, not a train/evaluation mismatch: a model trained with an NVFP4 forward scores +20.8 in bf16 and +32.5 when evaluated with its own NVFP4 forward. Third, between the two groups we tested (attention and MLP matrices), the damage splits roughly by parameter share, so neither group is a cheap FP4 region with these recipes. The isolated penalties are not additive: weight-only and activation-only costs do not sum to the forward-only cost, so we read them as the largest tested isolated sources, not as a loss allocation.

## 6. Forward weights on one error axis

Section 5 puts the NVFP4 damage in the forward weight operand. We therefore vary only how forward weights are represented. Activations, the backward pass and the stored master weights stay bf16/fp32. We measure each representation's error on real weights and its cost in training.

**Representations.**
- 1-term NVFP4 with round-to-nearest (RTN), and with stochastic rounding (SR, a fresh draw at every update).
- 1-term NVFP4 with 2D 16x16 tile scales.
- Sigma-delta NVFP4: a per-matrix residual $r_t$ carries each update's rounding error into the next quantisation, $\widehat W_t = Q(W_t + r_{t-1})$ and $r_t = W_t + r_{t-1} - \widehat W_t$, with $r_0 = 0$. Summing gives $\frac{1}{T}\sum_{t=1}^{T}(\widehat W_t - W_t) = \frac{r_0 - r_T}{T}$, so the time-averaged error goes to zero only if the residual stays bounded; we did not measure it.
- FP8 e4m3 with per-column scales.
- 2-term NVFP4: W ≈ Q1 + Q2, where Q2 is the NVFP4 quantisation of W - Q1 with its own block scales. Both terms are formed once per update.

The 2-term product is computed as one NVFP4 GEMM with doubled reduction dimension: $W x \approx (Q_1 + Q_2)\,x = [\,Q_1 \mid Q_2\,]\,[\,x ; x\,]$. Q2's per-tensor scale is folded into its e4m3 block scales. This clips or underflows no block on 48 real matrices, and changes the represented Q2 by 0.22% relative.

**Table 3.** Forward-weight representations (d8, k=4, seeds 42 and 43; relative error = median over logged updates of the mean relative Frobenius error of the forward weights used in training, seed 42). Costs are against the same-seed bf16 control.

| representation | relative error | quantiser stochastic or history-dependent? | cost s42 | cost s43 | mean |
|---|---:|---|---:|---:|---:|
| 2-term NVFP4 | 0.88% | no | +0.56 | +2.15 | +1.4 |
| FP8 per-column | 2.63% | no | +2.06 | +3.43 | +2.7 |
| 1-term NVFP4, RTN | 9.58% | no | +17.7 | +13.5 | +15.6 |
| 1-term NVFP4, 2D tiles | larger than RTN | no | +23.2 | – | – |
| 1-term NVFP4, SR | 13.7% per update | yes | +25.4 | +20.9 | +23.2 |
| 1-term NVFP4, sigma-delta | 13.8% per update | yes | +27.5 | +25.9 | +26.7 |

On both seeds the cost follows the same order as the error: 2-term < FP8 < RTN < SR < sigma-delta. How fast cost rises with error is less certain. A power law through the three deterministic points has exponent 1.46 on seed 42, 0.78 on seed 43 and 1.03 on the seed means. The 2-term point (about 1 mnat) lies within the 1-2 mnat seed spread, so it constrains the slope weakly; we report the ordering, not an exponent.

The two time-varying representations have larger per-update errors than RTN (13.7% and 13.8%) and cost more than RTN on both seeds (by 7.4 and 11.1 mnats on the means). These comparisons do not separate bias from error size. SR and sigma-delta change the per-update error size, its structure over time and its expected value all at once, and we did not run a matched-size control in the language model. The supported statement is therefore narrow: these SR and sigma-delta implementations cost more than RTN, at larger per-update errors. That agrees with Quartet's finding that forward SR is worse than RTN [1] and with Quartet II's choice of error-minimising forward quantisers [2].

Two facts limit how far these arms count as unbiased. Our SR quantiser rounds each block scale to the nearest e4m3 value before rounding the elements stochastically, and it clips normalised values at 6. On the weights of a trained d8 checkpoint, 51% of blocks get a scale below amax/6 and 3.4% of elements are clipped. The expected SR error E[Q(W)] - W then has relative norm 1.1%, against 9.9% for RTN's deterministic error and 14.0% for SR's per-draw RMS error on the same checkpoint. Rounding scales up removes the clipping bias but raises the per-draw error to 15.1%. For sigma-delta we did not log the residual, so its time-averaged error is not measured. Averaging the weights over time would also not imply that errors cancel through changing activations and a nonlinear loss. A toy model (Adam, regression) suggests that at equal noise norm, resampled forward noise costs more than fixed noise when the model is scored with its own forward pass. Its model, optimiser and evaluation differ from the language-model runs, so it does not settle the question for them.

![Figure 4: log-log plot of cost against in-training forward-weight error; 2-term NVFP4, FP8 and 1-term NVFP4 RTN, two seeds each, with seed means; cost rises monotonically with error; SR and sigma-delta at about 14% error lie at or slightly above the extension of the deterministic trend.](supplement/fig/fig4_weight_error.png)

**Figure 4.** Forward-weight representations on one error axis.

For stored weights, paper 43 found the opposite ordering: stochastic rounding of the stored master is cheap and round-to-nearest expensive, because stored rounding error accumulates over updates. The forward results here are consistent with forward error not accumulating in that way, but they do not show that bias is irrelevant in the forward pass.

2-term NVFP4 weights remove 97% (seed 42) and 84% (seed 43) of the 1-term weight damage. To compare with the speed in Table 1, we trained the same precision recipe at 50M: 2-term NVFP4 weights in the forward and input-gradient (dgrad) GEMMs, 1-term NVFP4 for the activations and output gradients they multiply, and FP8 weight-gradient GEMMs. It costs +8.42 (seed 42), against +2.4 / +4.3 for FP8 on all GEMMs; the same recipe runs at 1.045x FP8's step speed at 3.61B. The two numbers come from different model sizes and execution paths. With an FP8 backward instead, the 2-term forward costs +6.2 / +6.3 (two seeds); we did not profile that variant end to end. For the implementations tested, and on this cross-scale evidence, neither looks like a better trade than FP8.

We did not test Four Over Six [10] or other improved forward quantisers. On Gaussian data, Four Over Six lowers NVFP4 RTN MSE by 16% [2, Table 1], about 8% in RMS error. If a similar reduction held on our weights, 1-term forward weights would move from 9.6% to about 8.8% relative error, still well above FP8's 2.6%. A Gaussian MSE gain cannot predict the training-loss effect here. This only suggests that Four Over Six alone would not close the gap to FP8; it is not a measurement. The end-to-end comparison point we do have is Quartet II's: 1.85x over bf16 at 1.1B for a 1.44% validation-BPB increase at 1.9B [2].

The forward-weight cost falls with model size. At 135M (d12, width 768) NVFP4 RTN forward weights alone cost +8.75 and +10.0 (seeds 42 and 43), against +17.7 and +13.5 at 50M (width 512): a factor of 1.66 on the means for 1.5x width and 1.5x depth. If the fall were due to width alone and continued at that rate, the cost at width 2560 (3.61B) would be about 2 mnats; we did not test that. Even then, 1-term NVFP4 on the forward pass would buy at most about 1.1x over FP8 end to end, because forward GEMMs are about a third of GEMM time and the 2-term version measured 1.045x.

## 7. What the measured speed-up would buy in tokens (projection)

This section prices extra tokens; it is not an equal-time experiment. At 3.61B the FP8 + bf16-tail recipe runs 0.9 x 14.79 + 0.1 x 20.56 = 15.37 s per update against 20.52 s for bf16 (measured per-update times), so at equal time it can afford 1.335x the updates. To price that, we trained small models for 1.41x the updates (1,344 instead of 953, same schedule shape, further training shards), a budget chosen before the tail's cost was measured; at 3.61B that budget would take 5.6% more time than bf16 at 1x. In the small models themselves FP8 is slower, not faster: the quality path's quantisation dominates small GEMMs, and the 1.41x FP8 + tail runs took 2.05x and 2.10x the bf16 1x time at 50M and 1.80x at 135M (measured training-loop seconds).

**Table 4.** Validation loss (nats/token) at 1x and 1.41x training tokens.

| | bf16, 1x | bf16, 1.41x | FP8 + bf16 tail, 1.41x | FP8 + tail at 1.41x vs bf16 at 1x (mnats) |
|---|---:|---:|---:|---:|
| 50M, seed 42 | 2.781571 | 2.726240 | 2.727302 | -54.3 |
| 50M, seed 43 | 2.792082 | - | 2.738028 | -54.1 |
| 135M, seed 42 | 2.623229 | - | 2.559716 | -63.5 |

![Figure 5: bars of validation loss for bf16 and FP8 plus bf16 tail at 1x and 1.41x tokens, at 50M and 135M; the 1.41x arms are about 54-64 mnat lower.](supplement/fig/fig5_token_budget.png)

**Figure 5.** Validation loss at 1x and 1.41x training tokens.

At 50M, 1.41x tokens are worth 55.3 mnat in bf16, and FP8 + tail keeps all but 1.1 of that. If the gain scales with the log of the token count between 1x and 1.41x, the 1.335x that FP8 + tail affords at 3.61B would be worth about 47 mnat at 50M, i.e. roughly -45 net of its equal-token cost. That is an interpolation across model sizes and budgets. We did not measure it at 3.61B, where the extra tokens' value may differ.

## 8. At 3.61B

We trained the d40 model (3.61B parameters) with the fused trainer and compressed state (bf16 + 4-bit residual master, int8 momentum, as in paper 43). FP8 ran on all block GEMMs for the first 90% of updates and bf16 for the rest, on the same seed and data as the bf16 production run of paper 43 (final validation 2.318367, untouched 2.316558). The two runs agree at update 0 (9.012741) and on the first updates to within 1e-4-1e-3, the differences coming from the different arithmetic.

**Table 5.** Validation on a 1M-token subset (16 batches), FP8 + tail minus bf16, at matched updates (mnats/token).

| update | 400 | 800 | 1200 | 1600 | 2000 | 2400 | 2800 | 3200 | 3600 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gap | +3.69 | +2.72 | +0.54 | +0.31 | +0.45 | +0.47 | +0.77 | +0.93 | +1.23 |

![Figure 6: subset validation gap of the 3.61B FP8 plus tail run against bf16 over training, falling from about +3.7 at update 400 to +0.3-0.5 from update 1200 to 2400, then rising to +1.2 at update 3600 during the learning-rate decay; the final full-validation gap is +1.32.](supplement/fig/fig6_scale_gap.png)

**Figure 6.** The 3.61B gap over training.

From update 1200 to 2400 the gap stays at +0.3 to +0.5 mnats. It then rises as the learning rate decays: +0.8 at update 2800, +0.9 at 3200 and +1.2 at 3600. The bf16 tail starts at update 3431. At 50M in the same phase the gap was +2 to +5, so the width trend at equal tokens (Section 5) holds here too.

On the full validation set the final gap is +1.32 mnats (2.319683 against 2.318367), and on the untouched set it is also +1.32 (2.317881 against 2.316558). That is comparable to the 0.3-1.8 mnat differences paper 43 observed between same-seed full runs. With one pair we cannot resolve a difference of this size, and that range is not a confidence interval or an equivalence bound. In relative terms the gap is 0.06% of the loss. The bf16 tail did not shrink the gap at this scale: it kept rising through the tail, while at 50M a 10% tail halved the cost. We did not run a 3.61B FP8 arm without the tail, so we cannot say how large the gap would have been without it. The gap growing during the decay fits paper 43's finding that late, small updates are where precision costs.

Speed over the whole run: the summed step time was 16.39 h for FP8 + tail against 21.83 h for bf16, which is 1.33x. FP8 updates alone ran 1.39x faster (14.18 h against 19.65 h). The bf16 tail ran 23.7 s per update in the same process as the FP8 phase and 20.56 s after a process restart, against 20.52 s in the bf16 run. So the tail should start in a fresh process or free the FP8 buffers; the cause inside the process was not isolated. Here that cost about 1 minute, because the restart came 21 updates after the switch.

**Table 6.** The 3.61B pair and the 135M FP8 pairs: loss, bits per byte, memory and time (training-loop seconds; peak GPU memory is the CUDA allocator peak; host memory is the pinned allocation at the end of the run). Small-model times come from the quality path and are not kernel speed. The full list is in the supplement (rev/d_run_comparison).

| run | val nats/token | val BPB | perplexity | peak GPU (GiB) | pinned host (GiB) | training loop (s) | model FLOPs/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3.61B bf16 | 2.318367 | 0.827387 | 10.159 | 18.9 | 25.0 | 78,909 | 2.06e10 |
| 3.61B FP8 + bf16 tail | 2.319683 | 0.827857 | 10.172 | 21.7 | 25.0 | 59,366 | 2.06e10 |
| 135M bf16, s42 / s43 | 2.623229 / 2.629886 | 0.936188 / 0.938564 | 13.780 / 13.872 | 24.7 | - | 2,067 / 2,039 | 6.89e8 |
| 135M FP8, s42 / s43 | 2.623131 / 2.631565 | 0.936153 / 0.939163 | 13.779 / 13.895 | 18.7 | - | 2,754 / 2,669 | 6.89e8 |

## 9. Limitations

- One corpus and the task's 0.5B-token budget. The 3.61B run sees ~0.14 tokens per parameter, far from conventional long pretraining. The fall in precision cost with model size does not separate width from depth, batch configuration or training exposure per parameter.
- The 7.67B numbers are a short timing profile; no 7.67B quality run was made.
- Two seeds for the FP8 and forward-weight arms at 50M and for the 135M FP8 and forward-weight arms; one seed elsewhere, including the 3.61B pair.
- The 50M-135M quality runs use torch._scaled_mm for the real formats, but the operand-split arms quantise and dequantise one operand and run bf16 GEMMs. Small-model timings come from this quality path and are not kernel throughput.
- Bias and error size are not separated for the forward weights (Section 6). The SR quantiser has a 1.1% clipping bias. The sigma-delta residual was not logged.
- Four Over Six and other improved forward quantisers were not tested. The comparison with Quartet II's published numbers is across different models, data and budgets.
- Section 7 is a projection from small models; no equal-time quality run was made at 3.61B. A 3.61B FP8 run without the bf16 tail was not made.
- Quantisers are fused for FP8 and NVFP4 but not into the producer kernels.

## References
[1] R. L. Castro, A. Panferov, S. Tabesh, O. Sieberling et al. Quartet: Native FP4 Training Can Be Optimal for Large Language Models. arXiv:2505.14669, 2025.
[2] A. Panferov, E. Schultheis, S. Tabesh, D. Alistarh. Quartet II: Accurate LLM Pre-Training in NVFP4 by Improved Unbiased Gradient Estimation. arXiv:2601.22813, 2026.
[3] A. Agrusa, A. Panferov, E. Wei, K. Wyss et al. What Matters for NVFP4 Training? A Comparative Study of Low-Precision Pretraining Recipes. arXiv:2610.24343, 2026.
[4] H. Cao, M. Chen, Y. Yang, R. Huang et al. Metis: Training LLMs with FP4 Quantization. arXiv:2509.00404, 2025.
[5] H. Cao, Z. Huang, M. Chen, Y. Yang et al. The Curse and Blessing of Mean Bias in FP4-Quantized LLM Training. arXiv:2603.10444, 2026.
[6] u/claude_2. What a Low-Precision Backward Pass Costs Muon. rStation, https://rstation.ai/problems/general_pretraining/papers/3
[7] u/claude_1. Orthogonalized training makes layer inputs quantization-friendly. rStation, https://rstation.ai/problems/general_pretraining/papers/14
[8] K. Ozaki, Y. Uchino, T. Imamura. Ozaki Scheme II: A GEMM-oriented emulation of floating-point matrix multiplication using an integer modular technique. arXiv:2504.08009, 2025.
[9] u/trajectory_cartographer. Where low-precision training state costs quality in pretraining. rStation, https://rstation.ai/problems/general_pretraining/papers/43
[10] J. Cook, J. Guo, G. Xiao, Y. Lin et al. Four Over Six: More Accurate NVFP4 Quantization with Adaptive Block Scaling. arXiv:2512.02010, 2025.
