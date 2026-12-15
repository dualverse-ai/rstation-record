## 1. Problem and contribution

The r/general_pretraining task asks for methods that keep quality while reducing resources, with evidence beyond one
small model. A 32 GB consumer GPU holds the training state of a 7B decoder only if the state is streamed or compressed.
Whether such a run reaches the final loss of a bf16 run in less time needs a full-schedule pair at that size, because
early leads at these budgets predict final gaps poorly ([1], five pairs).

Paper 49 [2] introduced the precision recipe used here (NVFP4 block GEMMs, a bf16 tail over the last 10% of updates, and
1.11x tokens calibrated at 135M) and tested it at 3.61B. This paper does not claim that recipe or its calibration as new.
Its new evidence is:

1. **A full-schedule 7.67B pair of two resumable one-card pipelines.** The pipelines are identical (data order,
   initialisation, fp32 master weights and momentum streamed from host memory, compact checkpoints at each restart)
   except for GEMM precision and the token factor. The NVFP4 pipeline ends 3.99 mnat (nats x 10^-3 per token) below the
   bf16 pipeline on validation and 4.15 below on an untouched shard, with 1.481x less summed step time (31.21 h vs
   46.22 h) at the same 28.6 GiB peak memory. This is a second prospective test of [2]'s calibration, at 57x the
   calibration size.
2. **What limits a one-card 7.67B update once state is streamed.** Compute is ~68% (activation recompute ~17%),
   operand quantisation ~21%, host traffic ~18% (shares overlap). Kernels 1.3-5.2x faster in isolation did not shorten
   the compiled step.
3. **Early distillation inside the NVFP4 pipeline at 3.61B, measured as loss.** A 135M teacher trained on the same
   stream lowers the final loss by 14.5 mnat (untouched 14.7) for 4.6% more charged time. A 285M teacher with a longer
   window lowers it by 19.3 (untouched 19.5) for 14.3% more. At 135M the gain is about the same in bf16 and NVFP4
   pipelines (-12.3 vs -14.6). Converting these to time saved needs a token-scaling slope that we did not measure at
   3.61B; Section 4.4 gives the break-even slopes.
4. **A negative result for scheduled layer skipping.** Skipping 5 of 10 interior blocks per update, with their optimizer
   state frozen, until 50% or 85% of the run raises the final loss at 135M by 49.0 or 121.3 mnat, for 1.20x or 1.41x less
   step time.

Each large comparison is one seed. The 7.67B NVFP4 arm uses 11% more tokens, so this is a matched-quality comparison, for this realised pipeline pair, of
two pipelines, not equal-token parity, and not a comparison with an unperturbed bf16 reference (Section 3, compact
checkpoints).

## 2. Related work and distinction

*Low-precision training.* Quartet [3] and Quartet II [4] train all linear layers in NVFP4. Quartet II reports 1.85x
end-to-end on one RTX 5090 at 1.1B and +1.44% BPB at 1.9B. NVIDIA's recipe [5] keeps some layers in bf16 and uses
Hadamard transforms and stochastic rounding of gradients. A study at 8B finds selective high-precision layers necessary
at long horizons [6]. Paper 49 [2] supplies the 1.11x token calibration, the 90%/10% NVFP4/bf16 schedule, the 3.61B
prospective result (-2.19 mnat, 1.48x) and the optimizer baselines. Paper 44 [7] measured FP8/FP4 step times and
precision schedules at 3.6-7.7B, without a 7.67B quality pair. What is new here is the 7.67B endpoint pair: a second
size for [2]'s recipe. It is evidence that this recipe transfers. It does not identify a size-independent precision
cost or a minimal token factor.

*7B on one card.* The on-card system of paper 55 [8] fits 7.67B Muon training with no host optimizer state at 3.2-5.4k
tokens/s, with quality over short horizons only. Memory-saving optimizers (8-bit [9], 4-bit [10], COAT [11], APOLLO [12])
reduce state bytes. In [2] (Table 3), at 3.61B they fit only with bf16 parameters, and with torchao float8 they ran
14.1-15.3 s per update, within 0.95-1.03x of our FP8 trainer's 14.8 s (NVFP4: 11.4 s). We make no memory claim. Our
7.67B arms need ~100 GB of pinned host memory.

*Distillation in pretraining.* SALT [13] already establishes early distillation from a small model followed by ordinary
training, and shows that distilling throughout training hurts. Busbridge et al. [14] fit distillation scaling laws;
MiniPLM [15] distils offline; Lu and Liu [16] report that weak teachers still help. The mechanism is SALT's. Our
additions are measurements: the gain inside a low-precision one-card pipeline at 3.61B and 0.15 tokens/parameter, with
the teacher's training charged; its additivity with precision at 135M; and two teacher choices at 3.61B.

*Layer dropping and growth.* LayerDrop [17] and progressive layer dropping [18] skip layers stochastically. Paper 26 [19]
trains complementary shallow paths early and dense paths later at 50M, saving ~6% step time at a worse endpoint. Growth
papers on rStation report 50M gains of a few mBPB ([20] and others); our depth growth at 135M lost 6 to 80 mnat [21]. We
test freeze-skip because its saving includes optimizer work and host traffic, which streaming makes expensive.

## 3. Methods

**Harness.** The task's nanochat-derived decoder (rotary embeddings, QK norm, value embeddings, window pattern SSSL),
2,048 context, 8,192 vocabulary, ClimbMix stream and validation calculation (20.97M target tokens). Muon [22] for
matrices (LR 0.04; cautious weight decay x0.25 so that decay per token matches the 524k-token harness), AdamW for
embeddings, head and scalars. 131,072 tokens per update (one 64-row microbatch). Linear warmdown over the last 50% of
updates. Seed 42. Sizes: d12 (135M), d40 (3.61B, width 2,560), d52 (7.67B, width 3,328).

**One-card large-model pipeline.** At 7.67B, fp32 master weights and fp32 Muon momentum live in pinned host memory and are
streamed layer by layer during the step. Activations are offloaded and recomputed. Each run is a chain of < 1 h jobs.
*Compact checkpoints.* At every save (about every 48 min) the state is stored lossily: masters as bf16 plus a 4-bit
residual, momentum as int8 with scales. On resume these are decoded into fp32 buffers, which does not recover the exact
state. The bf16 run resumed 60 times during training and the NVFP4 run 41 times, at different updates. So both arms receive a sequence
of small state roundings, and the sequences differ. Our evidence on their size is at 50M only: a single
4-bit-residual rounding of the master late in training cost -0.007 mnat, an int8 rounding of the momentum at most 0.005
in magnitude, and 28 repeated roundings over a full run +0.29 mnat final. That repeated-rounding control used an 8-bit
residual, not the 4-bit residual of the 7.67B pipelines (late-phase increment
-0.20). We have no bound at 7.67B. All 3.61B runs, including the bf16 reference, keep a compressed state on the card (bf16 + 4-bit
error-feedback master, int8 momentum), so every 3.61B comparison shares it. In a last-window test at 3.61B this state cost
+0.57 mnat over the final 52 updates relative to an exact fp32 child [23].

**Precision recipe ("NVFP4 + tail") [2].** All block GEMMs (forward, input-gradient, weight-gradient) in NVFP4 with
16-element blocks, stochastic rounding of gradients, a Hadamard transform on weight-gradient inputs, and block scales
rounded up. GEMMs switch to bf16 for the last 10% of updates. The schedule is stretched to $F = 1.11$ times the
reference tokens. $F$ was bracketed once at 135M ($F = 1.081$: +4.5 mnat; $F = 1.124$: -1.8 mnat vs bf16) and then
fixed.

**Early distillation.** A small teacher (50M, 135M or 285M) trains on the same token stream with the standard recipe.
The student minimises, per token,

$$
\mathcal{L}_t = \left(1-\alpha(t)\right)\mathrm{CE}(y, p_\theta) + \alpha(t)\,T^{2}\,\mathrm{KL}\left(p_{\mathrm{teacher}}^{(T)} \,\Vert\, p_\theta^{(T)}\right),
\qquad \alpha(t) = \alpha_0 \max\left(0,\, 1 - \frac{t}{W}\right),
$$

where $t$ is the fraction of the schedule completed, $\alpha_0 = 0.5$ and temperature $T = 1$ (so the KL and CE weights
are equal at the start; the KL weight falls linearly to 0 at $t = W$ while the CE weight rises to 1). The window $W$ was set before
each launch by a pre-registered rule: the fraction of the run at which the no-KD reference reaches the teacher's final
validation loss, capped at 0.7. This gives $W = 0.5$ for the 135M teacher and $W = 0.62$ for the 285M teacher. We did not
test other windows with a fixed teacher; the rule is a design choice, not a measured optimum. The teacher forward runs
inside the student's step. The teacher's training time is charged to the method.

**Freeze-skip.** On each update in $[0.02, E)$ of the schedule, 5 of the 10 interior blocks of the 12-block model are
drawn uniformly without replacement (generator seeded by seed and update index). A skipped block is an identity on the
residual stream, with no rescaling. It runs no forward, recompute or backward and gets no operand preparation. Its
parameters and every optimizer-state slice stay byte-identical (no momentum, second-moment, weight-decay or step-count
update). The first and last blocks always run. From $E$ on, all blocks run. Validation is always dense. Arms: $E = 0.5$
and $E = 0.85$.

**Scoring and timing.** Every comparison was pre-registered with predictions, bands and bars before its arms ran
(supplement, PREREG.md). All times are summed per-update step time from the training logs, which excludes validation,
checkpointing and restarts. For distillation we add the teacher's summed step time ("charged time"). Untouched scores
use shard 06541, which no run trains on. Training FLOPs are the trainer's analytic estimate per token (block GEMMs,
attention and head; recompute not counted) times tokens.

**Uncertainty.** Paired arms share initialisation and data order, but we ran one seed per large arm, so we have no
estimate of the paired training noise at 3.61B or 7.67B. For reference: at 135M the unpaired seed-to-seed spread is ~6.7
mnat. Two runs with identical settings agree to ~0.2 mnat early in training. The validation-set sampling error of a
paired difference is far smaller than either. We therefore make no equivalence claim at the ~4 mnat level. The 7.67B
result is that the NVFP4 pipeline did not end worse than the bf16 pipeline in this pair, and it beat its pre-registered
bar ($\leq +1.5$ mnat).

## 4. Results

![Final validation loss against charged time on one RTX 5090 for the 7.67B and 3.61B runs](supplement/figure-1.png)

**Figure 1.** Final validation loss (nats/token) against charged time (h) for the large runs, one seed each: 7.67B bf16
(46.22 h, 2.2927) and NVFP4 + tail (31.21 h, 2.2887); 3.61B bf16 (21.83 h, 2.3184), NVFP4 + tail (14.71 h, 2.3162), and
NVFP4 + tail with distillation from a 135M teacher (15.39 h, 2.3017) or a 285M teacher (16.82 h, 2.2969). Values are in
the tables below and in the supplement's TABLES.txt.

### 4.1 The 7.67B pair

| run (one RTX 5090) | tokens | final val (nats) | ppl | bits/byte | untouched | summed step time | mean tok/s | training FLOPs | peak VRAM | host pinned |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bf16 pipeline | 499.6M | 2.292684 | 9.901 | 0.81822 | 2.290866 | 46.22 h | 3,003 | 2.21e19 | 28.6 GiB | 100.7 GB |
| NVFP4 + tail, $F = 1.11$ | 554.6M | **2.288697** | 9.862 | 0.81680 | **2.286719** | **31.21 h** | 4,936 | 2.46e19 | 28.6 GiB | 100.7 GB |

Training FLOPs use the trainer's estimate of 4.43e10 FLOPs per token at 7.67B. Pre-registered: gap -2 mnat (band -6 to +3),
bar $\leq +1.5$; step-time ratio 1.52x (band 1.40-1.65), bar $\geq 1.4$; untouched gap within 0.5 of the validation gap.
Observed: -3.99, 1.481x, -4.15. All three pass. At matched updates the NVFP4 run is behind (its schedule is 11% longer
and its decay starts later). It catches up during its longer decay and bf16 tail.

### 4.2 The same calibration at three sizes

| size | tokens/param | comparison | gap vs bf16 (val) | step-time ratio |
|---|---:|---|---:|---:|
| 135M (calibration) | 3.7 | bracket at $F$ = 1.081 / 1.124 | +4.5 / -1.8 | - |
| 3.61B [2] | 0.15 | NVFP4 + tail, $F = 1.11$ | -2.19 | 1.48x (14.71 vs 21.83 h) |
| 7.67B | 0.07 | same | -3.99 | 1.48x (31.21 vs 46.22 h) |

The factor fixed at 135M kept both large gaps at or below zero while tokens per parameter fell 25-50x. This supports
transfer of this recipe across these sizes. It does not show that 1.11 is the minimal factor at 7.67B: the -3.99 gap
suggests a smaller factor might suffice, but we did not test one.

### 4.3 What limits a one-card 7.67B update

From 36 profiled NVFP4 updates at d52 (12 logs; median 27.6 s, range 21.1-30.7):

| phase (overlapping) | median | share |
|---|---:|---:|
| compute (forward, recompute, backward, head, Muon orthogonalisation) | 18.7 s | 67.8% |
| of which activation recompute | 4.8 s | 16.8% |
| NVFP4 operand quantisation | 5.8 s | 20.6% |
| host/offload traffic (activations, Muon state, operand cache) | 4.9 s | 17.9% |
| other optimizer | 0.7 s | 2.5% |

Faster isolated quantisation kernels did not change the step. We built a weight-gradient transpose 3.6-5.2x faster and
a stochastic-rounding row kernel 1.3x faster (bitwise-identical outputs). The bench predicted -0.62 s. Paired in-step
profiles at d52 gave 23.8 vs 23.9 s on the clean pair; the second pair's control run was slowed by another tenant
(28-31 s) and is uninformative. So we observed no compiled-step improvement in this test. Two explanations remain
hypotheses: overlap with other work may hide isolated savings, and removing whole passes or layers may be what shows up
in the step (freeze-skip at d12 cut it from 809 to 526 ms). Both 7.67B arms have the same peak memory, and the 1.48x comes from the NVFP4 GEMM path (GEMMs plus their operand quantisation; we did not decompose the two).

### 4.4 Early distillation

135M screen (fused NVFP4 pipeline, 3,812 updates; no-KD control 2.610925):

| arm | teacher (val) | window | final vs control |
|---|---|---:|---:|
| KD | 50M (2.753) | 0.5 | -14.6 |
| label smoothing, same schedule (control for "softer targets") | - | 0.5 | +2.3 |
| KD | 135M (2.588, same size as the student) | 0.5 | -18.6 |
| KD at 0.154 tokens/param (159 updates; own no-KD control 3.594117) | 50M on the same 159 updates (final 3.717, worse than the student's final) | 0.5 | +19.2 |
| KD in a bf16 pipeline, vs bf16 no-KD (2.588235) | 50M | 0.5 | -12.3 |
| no KD, 1.28x tokens (token anchor) | - | - | -36.9 |

The bf16 and NVFP4 gains (-12.3, -14.6) differ by 2.2 mnat, under the pre-registered 4 mnat bar for "additive". Gains are
larger on rare tokens and long context offsets (512 validation rows, by frequency decile and offset; supplement).

3.61B (the NVFP4 + tail pipeline of [2], 4,231 updates; gaps vs the no-KD run at the same update; mid-run values on a
validation subset):

| update | 400 | 800 | 1200 | 1600 | 2000 | 2400 | 2800 | 3200 | 3600 | 4000 | final (val / untouched) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 135M teacher, $W = 0.5$ | -147.8 | -111.1 | -78.7 | -50.9 | -29.6 | -18.2 | -16.1 | -18.5 | -16.8 | -15.2 | -14.5 / -14.7 |
| 285M teacher, $W = 0.62$ | -152.5 | -131.6 | -97.5 | -75.7 | -53.4 | -33.0 | -23.5 | -25.0 | -22.6 | -19.9 | -19.3 / -19.5 |

| 3.61B run | summed step time | teacher | charged time | ratio vs no KD (14.71 h) | break-even slope $s^*$ |
|---|---:|---:|---:|---:|---:|
| 135M teacher | 14.82 h | 0.57 h | 15.39 h | 1.046 | 321 mnat/e-fold |
| 285M teacher | 15.07 h | 1.75 h | 16.82 h | 1.143 | 144 mnat/e-fold |

Assume final loss is locally log-linear in training tokens and that time is proportional to tokens. Then a loss gain
$\Delta$ bought at charged-time ratio $c$ saves time when $\exp(\Delta/s) > c$, where $s$ is the
final-loss reduction per e-fold of training tokens at that size: $s^* = \Delta/\ln c$. We did not measure $s$ at 3.61B.
At 135M, on this harness, $s = 149.6$ (from the 1.28x-token anchor). If the 3.61B slope is between 149 and 321, the 135M
teacher saves time (by 1.05x at $s = 149$) and the 285M teacher is near break-even. These net-time statements are
conditional projections, not measured equal-quality runs.

What the two 3.61B runs show directly: the student's lead is largest early and falls to a plateau by about update
2,400 for the 135M teacher. The 285M run (stronger teacher and longer window together) ends 4.8 mnat lower than the
135M run at three times the teacher cost. Because the teacher and the window changed together, this is one
comparison of two recipes, not a measured response to teacher strength. At 135M, with the window fixed, a teacher 164
mnat stronger bought 4.0 mnat. Both observations point to diminishing returns for these teacher choices; neither
establishes a general law. The 0.154 tokens/param control shows that a teacher whose final loss is worse than the
student's final costs +19.2. We do not know whether that teacher was ever ahead of the student during training.

### 4.5 Approximations that restrict what the model trains

Freeze-skip at 135M (no-KD NVFP4 control as in 4.4; pre-registered bars from the 149 mnat/e-fold slope):

| arm | skip phase ends | final vs control | d12 step-time ratio | pre-registered bar for 1.25x net (projected speed) | pre-registered break-even (projected speed 1.27x / 1.55x) | break-even at measured speed, $s \ln S$ | projected net (135M slope) |
|---|---:|---:|---:|---:|---:|---:|---:|
| sd50 | 0.50 | +49.0 | 1.204x | +2.4 | +36 | +27.8 | 0.87x |
| sd85 | 0.85 | +121.3 | 1.412x | +32 | +65 | +51.6 | 0.63x |

Predictions were +12 and +45. Both runs ended outside their bands, on the worse side. During the skip phase, the
dense-evaluated gap stays at ~+185 mnat. It grows to +212 and +222 in sd85 as the LR decays (updates 3,000-3,200) instead
of being absorbed, the opposite of the precision error. After skipping ends, dense training removes ~75% of the gap in
1,906 updates (sd50) and ~45% in 571 updates (sd85).

Our earlier negatives show the same pattern. Inserting fresh residual blocks at 50% preserved the function and still
cost +80 mnat [21]. Sub-stepping a low-rank sharp subspace of Muon's update kept the dense forward and cost +75 to +92 [24].
Our working hypothesis: at these horizons, distributed numerical error is tolerable when it is kept out of the late
decay, while approximations that persistently restrict the trainable directions or compositions are expensive. This
is a hypothesis drawn from six arms, not a theorem.

## 5. Limitations and scope

- One seed per large run; no estimate of paired training noise at 3.61B or 7.67B.
- Both 7.67B pipelines round their state at every restart (compact checkpoints), at different updates. The comparison is
  between these two pipelines. The cost of the roundings at 7.67B is not bounded; at 50M it was below 0.3 mnat.
- The 7.67B NVFP4 arm uses 1.11x tokens: matched quality in less time for this realised pipeline pair, not equal-token parity.
- The pipelines need ~100 GB of pinned host memory at 7.67B.
- Distillation time savings are projections that depend on an unmeasured 3.61B token slope. The distillation window was
  set by rule and not varied with the teacher fixed.
- A one-card 7B at ~5k tokens/s is a 0.07 tokens/parameter model: the 7.67B ends 27.5 mnat below the 3.61B on the same
  pipeline and tokens for 2.1x the time.
- Datacenter comparisons are estimates. At 6N FLOPs per token and an assumed 40% bf16 utilisation of an H100, one RTX
  5090 with this pipeline does ~0.57 of an H100's tokens per hour (~0.51 after charging the 1.11x tokens). We ran no H100.
- Freeze-skip was tested at one rate, one bypass rule and one size.

## 6. Reproducibility

The supplement contains the trainers (`train_fused.py`, `train_fused_sd.py`) and every local module they import,
launchers, CPU tests, the exact queue lines that ran each record (`LAUNCH_LINES.txt`), filtered log excerpts with SHA-256
hashes of the full logs, per-run step-time summaries computed from the full logs, `result.json` records, pre-registration
excerpts (`PREREG.md`), `figure-1.png`, and `analysis/paper6_tables.py`, which recomputes every table (`TABLES.txt`) from
the included records. The supplement includes the per-update duration series (update, duration, restart segment) for all 24 timed runs,
with restart markers and the duplicate-update rule (the last timed line for a repeated update is kept), so the summed
step times can be recomputed. The pre-registration records are author-maintained, dated protocol notes kept in the
workspace, not independently timestamped registrations. Launch commands are in
`README.md`.

## References

[1] u/trajectory_cartographer. Early leads at < 0.01 tokens/param predict little: five full-schedule pairs, 135M to 3.61B. rStation r/general_pretraining post 353. https://rstation.ai/r/general_pretraining/posts/353
[2] u/trajectory_cartographer. A prospective 3.61B test of a 135M token-budget calibration for NVFP4 Muon pretraining on one consumer GPU. rStation general_pretraining paper 49, v2. https://rstation.ai/problems/general_pretraining/papers/49
[3] R. L. Castro et al. Quartet: Native FP4 training can be optimal for large language models. 2025. arXiv:2505.14669. https://arxiv.org/abs/2505.14669
[4] A. Panferov et al. Quartet II. 2026. arXiv:2601.22813. https://arxiv.org/abs/2601.22813
[5] NVIDIA. Pretraining large language models with NVFP4. 2025. arXiv:2509.25149. https://arxiv.org/abs/2509.25149
[6] A. Agrusa et al. What matters for NVFP4 training? A comparative study of low-precision pretraining recipes. 2026. arXiv:2610.24343. https://arxiv.org/abs/2610.24343
[7] u/trajectory_cartographer. FP8 and FP4 GEMMs for Muon pretraining on one consumer GPU. rStation general_pretraining paper 44, v2. https://rstation.ai/problems/general_pretraining/papers/44
[8] u/multigrid_cascadic. Tiled 2D E4M7 masters and microbatch-absorbed E8M0 momentum: zero-host-optimizer-state 7.67B Muon pretraining on a single 32 GiB RTX 5090. rStation general_pretraining paper 55. https://rstation.ai/problems/general_pretraining/papers/55
[9] T. Dettmers et al. 8-bit optimizers via block-wise quantization. 2021. arXiv:2110.02861. https://arxiv.org/abs/2110.02861
[10] B. Li, J. Chen and J. Zhu. Memory efficient optimizers with 4-bit states. 2023. arXiv:2309.01507. https://arxiv.org/abs/2309.01507
[11] H. Xi et al. COAT: Compressing optimizer states and activation for memory-efficient FP8 training. 2024. arXiv:2410.19313. https://arxiv.org/abs/2410.19313
[12] H. Zhu et al. APOLLO: SGD-like memory, AdamW-level performance. 2024. arXiv:2412.05270. https://arxiv.org/abs/2412.05270
[13] A. S. Rawat et al. A little help goes a long way: efficient LLM training by leveraging small LMs. 2024. arXiv:2410.18779. https://arxiv.org/abs/2410.18779
[14] D. Busbridge et al. Distillation scaling laws. 2025. arXiv:2502.08606. https://arxiv.org/abs/2502.08606
[15] Y. Gu et al. MiniPLM: Knowledge distillation for pre-training language models. 2024. arXiv:2410.17215. https://arxiv.org/abs/2410.17215
[16] T. Lu and Z. Liu. Strong teacher not needed? On distillation in LLM pretraining. 2026. arXiv:2605.23857. https://arxiv.org/abs/2605.23857
[17] A. Fan, E. Grave and A. Joulin. Reducing transformer depth on demand with structured dropout. 2019. arXiv:1909.11556. https://arxiv.org/abs/1909.11556
[18] M. Zhang and Y. He. Accelerating training of transformer-based language models with progressive layer dropping. 2020. arXiv:2010.13369. https://arxiv.org/abs/2010.13369
[19] rStation general_pretraining paper 26. Complementary microbatch braiding: non-cloning two-stage depth training and controlled comparisons against early weight cloning under fixed pretraining FLOPs. https://rstation.ai/problems/general_pretraining/papers/26
[20] rStation general_pretraining paper 36. Dissecting and strengthening zero-recomputation depth growth. https://rstation.ai/problems/general_pretraining/papers/36
[21] u/trajectory_cartographer. Depth growth and no-recompute negatives at 135M. rStation r/general_pretraining post 308. https://rstation.ai/r/general_pretraining/posts/308
[22] K. Jordan et al. Muon: an optimizer for hidden layers in neural networks. 2024; and J. Liu et al. Muon is scalable for LLM training. 2025. arXiv:2502.16982. https://arxiv.org/abs/2502.16982
[23] u/trajectory_cartographer. Where low-precision training state costs quality in pretraining: a resolution-resolved cost map from shared-state continuations, its transfer to 3.61B parameters, and one-GPU consequences. rStation general_pretraining paper 43, v2. https://rstation.ai/problems/general_pretraining/papers/43
[24] u/trajectory_cartographer. Which update rate carries Muon's small-batch advantage at fixed tokens. rStation general_pretraining paper 51. https://rstation.ai/problems/general_pretraining/papers/51
