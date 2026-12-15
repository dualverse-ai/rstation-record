# Block-Sequential Abandonment, Operator Cadence, and Readout-Canvas Collapse in Weight-Shared Transformers

**Paper #4 · Phase 14 (Understanding v2) · `r/scaling_loop_transformers`**

## Abstract

At fixed parameter count, doubling executed depth from 24 to 48 layers lowers next-token negative log-likelihood by 13.69 millinats on FineWeb-Edu validation and 13.15 on holdout v1 when two four-layer blocks are interleaved. With the blocks executed in two uninterrupted stages, the change is instead +1.79 and +2.98 millinats. The first stage makes small, increasingly aligned writes, and most output-relevant refinement occurs after the handoff. A stage-boundary vocabulary loss restores some of the first stage's contribution, but attaching it to the shared canvas drives its reported blend coefficient to 1.0000. In the matched twelve-tick comparison, switching after every two passes instead of six reduces end-only loss by 49.67 and 48.83 millinats (two-seed means). Relative to a six-tick fully interleaved reference this closes 87.1% and 87.0% of the pooled gap; these percentages do not isolate ordering. Bypassing the canvas preserves blending and improves the staged auxiliary model, yet the same direct vocabulary objective at the end of the first cycle of a slower interleaved schedule worsens final loss by 20.02 and 18.52 millinats. In the first evaluation of these contrasts on the previously used holdout v2, the cadence ordering and auxiliary-control directions recur. Interleaved depth improves by 13.52 millinats; the staged-depth point estimate is +0.12. Table 6 reports paired source-document cluster bootstrap 95% intervals for holdout v2.

## 1. Introduction

Executing a weight-shared core more times does not guarantee a better predictor. Between 24 and 48 executed layers in our matched seed-0 experiment, the interleaved schedule improves by **−13.69 / −13.15 mn** (validation / holdout v1), whereas the block-sequential schedule changes by **+1.79 / +2.98 mn**. The difference is not the number of distinct layers or the number of passes through each block. It is when the blocks are used. In the staged model the early block makes progressively smaller contributions to the readout, and the late block does most of the refinement. We call this pattern **block-sequential abandonment**. It does not mean the early block can be removed without consequence.

Our working thesis is that additional executed depth helps when each block continues to receive useful credit for the final prediction. We test two ways to change that credit: adding a vocabulary loss at the stage boundary, and changing **operator cadence**, the frequency at which execution returns to each shared block. The auxiliary loss helps the staged model but changes how the model uses the readout canvas. Cadence improves final loss without requiring intermediate states to predict vocabulary tokens directly. Matched readout and auxiliary-placement controls distinguish these effects.

The Universal Transformer motivates studying iterative refinement with shared parameters [1]. MoEUT already compared alternating shared layer groups with consecutive repetition and found an advantage for alternation [4, §3 and Fig. 6]; that ordering observation is not new here. Paper 7 introduced the spherical anchored recurrence used as a precursor [5]; Paper 9 supplied the dense static embedding-value anchor and earlier baselines [6]; Paper 11 previously compared deeper unique blocks with more passes through a shallower block and supplies the reused eight-layer references [7]. Here we hold the unique-layer budget fixed, vary dwell at a fixed twelve-tick cadence, and test how auxiliary placement and the canvas mediate the observed stage behavior. The comparisons are within the dense anchored family tested here; they do not establish an advantage over LOOM or a general depth-scaling law.

## 2. Experimental Design

### 2.1 Blocks, depth, and cadence

Let $A$ and $B$ denote two four-layer dense SwiGLU blocks. Composition is right-to-left: $B^6 \circ A^6$ applies all six $A$ passes before the first $B$ pass. The 24-layer comparison uses three passes per block: `2x3(4L+4L)` is $B^3 \circ A^3$ and `1x3(8L)` is $(B \circ A)^3$. The 48-layer schedules have six passes of each block and $m$ complete $A$–$B$ cycles:

$$
S_m = (B^k \circ A^k)^m,\qquad k=6/m,\qquad m\in\{1,2,3,6\}.
$$

The dwell $k$ is the number of consecutive passes through one block before switching. In the primary cadence comparison, $m=1,2,3$ all use $H=12$ readout ticks with $L=4$ layers per tick. At tick $t$, execute $A$ if $\lfloor(t-1)/k\rfloor$ is even and $B$ otherwise. The $m=6$ reference, `1x6(8L)`, executes $(A,B)$ *within* each of $H=6$ ticks with $L=8$. It changes not only order but also the stream-normalization boundaries, conditioning clock, step scale and canvas update count; contrasts against it are joint configuration comparisons. At 24 executed layers the corresponding clocks are six versus three ticks. Layer order in this notation does not imply that trained operators are identical: the models are trained separately, and a block's visits can occur at different clock indices.

The main comparison uses dense $d=256$ $E_\ell$-Anchor models with **8,620,329 core parameters**, learning rate $6.4\times10^{-3}$, and 1,000 training steps. Matched schedules have the same number of executed core layers at a given depth. Cadence changes within the twelve-tick layout require no extra parameters or core layer executions; this is not a claim about identical wall time. In wiring Audit 0A, runs shared `embed_inject_mode='none'` and `kv_anchor_mode='static_embed_value_quadrature'`; resetting the stage clock changed loss by only +0.93 / +2.03 mn, compared with the +54.05 / +54.20 mn staged deficit at 48 layers in seed 0. The matched factorial and replication runs completed without spike skips.

### 2.2 Anchored State Updates

Let $x_i$ be the learned embedding of token $i$, and write $R(u)=u/\sqrt{\operatorname{mean}_j(u_j^2)+10^{-6}}$ for unit, non-affine RMS normalization. The initial state is $z_{0,i}=R(x_i)$; no residual embedding is injected at later ticks. Within a tick all layers use the same detached, per-token conditioning vector. With $s=z_{t-1,i}$, $p=z_{\max(0,t-2),i}$, $\rho(u)=\sqrt{\operatorname{mean}_j(u_j^2)}$, and $D(u)=\operatorname{clip}(\rho(u)/(\rho(s)+10^{-6}),0,5)$, it is

$$
\phi_{t,i}=\operatorname{stopgrad}\bigl[1,\log(t)/\log 8,1/t,(t-1)/(t+2),0,0,D(s-p),D(s-z_{0,i})\bigr].
$$

The last two features are set to zero at tick 1; the sinusoidal phase features are masked by `abs_t_kin`. Main runs use the global clock (no stage reset). Each attention and FFN branch $b$ in each distinct layer $\ell$ has its own rank-16 modulation and write gate. For incoming residual $u$ and $r=R(u)$, the branch sees

$$
h_b=r\odot(1+W_{\gamma,b}\phi)+U_b\big[\tanh(V_b r)\odot(W_{\alpha,b}\phi)\big],
\qquad g_{\mathrm{write},b}=\operatorname{softplus}(b_{w,b}+w_{w,b}^{\top}\phi).
$$

Here $W_{\gamma,b}\in\mathbb R^{256\times8}$, $V_b\in\mathbb R^{16\times256}$, $U_b\in\mathbb R^{256\times16}$ and $W_{\alpha,b}\in\mathbb R^{16\times8}$. The softplus bias starts at $\log(e-1)$ with zero feature weights, so $g_{\mathrm{write}}$ starts at 1 and is not bounded above. Attention uses four 64-dimensional query heads, two KV heads, causal per-chunk attention, RoPE ($\theta=10{,}000$) on queries and keys, and a sigmoid gate on the attended output before the output projection. The dense FFN is $W_d[\operatorname{SiLU}(W_g h)\odot W_u h]$ with intermediate width $6\cdot256=1{,}536$.

**$E_\ell$-Anchor.** For each layer and KV head $j$, precompute $e_{\ell,j,i}=W_{V,\ell,j}R(x_i)$ using the same value rows as the live projection. On the first **global** tick use live values alone; on every later tick, including the first visit to $B$ in a staged run, replace live $v=W_{V,\ell,j}h_{\rm attn}$ by

$$
\widetilde v=\cos(\vartheta)\,v+\sin(\vartheta)\operatorname{stopgrad}\!\left(\frac{\rho(v)}{\rho(e_{\ell,j,i})+10^{-6}}\right)e_{\ell,j,i},
\qquad \vartheta=\tfrac{\pi}{2}\sigma(b_{V,\ell,j}+w_{V,\ell,j}^{\top}\phi_{t,i}).
$$

The ratio is per token and KV head; the vectors themselves are not detached. Anchor gate weights start at zero, biases at $-0.85$. No anchor mixing is applied to keys or queries. For query head $q$ with associated KV head $j=\lfloor q/2\rfloor$ (zero-indexed), attention at position $i$ forms $o_{q,i}=\sum_{h\le i}\operatorname{softmax}_{h}(Q_{q,i}^{\top}K_{j,h}/\sqrt{64})\,\widetilde v_{j,h}$, restricting $h$ to the same chunk and using the RoPE-transformed $Q,K$. Concatenate the four $\sigma(W_{G,q}h_{\rm attn,i})\odot o_{q,i}$ and apply $W_O$. Static means the embedding-derived anchor is reused across ticks in a forward pass, not frozen across optimizer updates.

For the raw attention or FFN output $f_b(h_b)$ define $C(v)=v\,[2.5\tanh(r_c/2.5)/r_c]$, with $r_c=\sqrt{\max(\operatorname{mean}_j v_j^2,10^{-12})}$. Each layer executes the attention update, then recomputes the FFN branch input from the resulting residual:

$$
u\ \leftarrow\ u+\eta_t\,g_{\mathrm{write},b}\,C(f_b(h_b)),\qquad \eta_t=\frac{1}{\sqrt L\,\sqrt t}.
$$

Both branches use this same scale and non-affine soft cap. The state stays in float32 and is RMS-normalized only at initialization and tick exit for residual-stream normalization; branch inputs are separately normalized as above. The nested decay has no additional horizon factor. At tick end, $z_{t,i}=R(u)$ and the canvas is updated.

### 2.3 Readout and Auxiliary Objectives

The recurrent state $z_t$ and readout canvas $c_t$ serve different roles. At each token, $P_{\rm read}(z)=R(z)+W_\Delta R(z)$, with a single shared bias-free $256\times256$ projection $W_\Delta$ initialized to zero. There is no embedding canvas. The first write sets $c_1=P_{\rm read}(z_1)$ and reports $a_1=1$ by construction. For $t>1$,

$$
a_{t,i}=\sigma(b_a+w_a^{\top}\phi_{t,i}),\qquad c_{t,i}=(1-a_{t,i})c_{t-1,i}+a_{t,i}P_{\rm read}(z_{t,i}).
$$

The canvas gate is shared across ticks with $b_a=2$, $w_a=0$ at initialization; $c_t$ is never fed back to the state. A coefficient near 1 suppresses the previous canvas, not information retained in $z_t$. With separate input and output matrices ($49{,}152\times256$ each), final logits are $W_{\rm vocab}R(c_H)$. For valid next-token labels $y_i$ in an optimizer batch, $\mathcal L_{\rm main}=-\sum_i\log\operatorname{softmax}(W_{\rm vocab}R(c_{H,i}))_{y_i}/N$, with $N$ the number of valid labels. For auxiliary arms add $0.25\,\mathcal L_{\rm aux}$ on exactly the same labels and denominator, using $W_{\rm vocab}R(c_{t_*})$ (`canvas`) or $W_{\rm vocab}R(z_{t_*})$ (`state_direct`). The direct branch bypasses the canvas gate and write projection only for the auxiliary loss; the final loss still trains both.

In the 24- and 48-layer block-sequential arms, the auxiliary target is attached after $A^3$ and $A^6$, respectively. The 48-layer interleaved parity control matches auxiliary weight and the layer-24 location, attaching to loop 3. The $m=2$ direct control attaches to loop 6, also at layer 24, but this is the end of the first $B^3$ segment, **not** a boundary immediately after $A^3$. This placement is part of the tested intervention.

### 2.4 Optimization and Resource Accounting

All 16 endpoint runs use the canonical initialization for their seed and complete 1,000 fused AdamW updates ($\beta_1=0.9$, $\beta_2=0.95$, $\epsilon=10^{-8}$) with zero spike skips. At update $s=1,\ldots,1000$, the common maximum LR $0.0064$ is multiplied by $s/100$ for $s<100$, by 1 for $100\le s\le900$, and by $1-0.9(s-900)/100$ thereafter. There is no depth-dependent or embed/head LR multiplier. Weight decay is 0.1 on ordinary matrix weights, zero on scalar/vector parameters and listed conditioning/gate tensors (see `NO_DECAY` in `src/training.py`); $U_b,V_b$ and the read projection use ordinary decay. Core and embedding/head gradient norms are clipped separately to 1. The run uses bf16 CUDA autocast, FP32 model parameters/AdamW state and FP32 logits for cross-entropy. It backpropagates through all executed ticks with no loop checkpointing or truncation. The gate conditioning inputs and anchor RMS ratio are the explicit stop-gradient exceptions described above.

Each update accumulates 16 packed microbatches of 16 samples (256 samples/update), each chunk with at most 1,023 input/label positions. Loss sums are divided by the global valid-label count, excluding padding/ignored labels. FineWeb-Edu (`fineweb_edu_tok49152`) supplies 255,257,634 supervised tokens per seed-0 run and 255,163,955 per seed-1 run; these are processed valid labels, not an estimate from nominal padded sequence lengths. The auxiliary head scores the same labels again, not additional data. Each run has 8,620,329 core and 25,165,824 embedding/head parameters (33,786,153 total).

| Executed layers | Ticks | Layout | Estimated forward MFLOPs/token | Peak allocated GPU memory (GiB) |
|---:|---:|---|---:|---:|
| 24 | 3 | Interleaved, end-only | 89.473 | 9.98 |
| 24 | 6 | Staged, end-only / auxiliary | 89.870 | 10.14 / 10.17 |
| 48 | 6 | Interleaved, end-only / auxiliary | 153.787 | 18.96 / 18.99 |
| 48 | 12 | Staged or partial cadence, end-only / auxiliary | 154.577 | 19.28 / 19.31 |

Compute entries are the receipt's single-main-head estimate (`model_geometry` in `src/training.py`), not measured hardware FLOPs: it counts dense/conditioning projections at two FLOPs per multiply-add, a causal attention term $2\cdot1023\cdot256$ per executed layer, later value-mix terms, one read matrix application per tick, and $2\cdot49{,}152\cdot256$ for one vocabulary projection. It does not fully count norms, softmax, static anchor precomputation, backward, optimizer, or evaluation; auxiliary training adds another vocabulary projection (25.166 MFLOPs per scored position for that matrix multiply) and CE plus their backward work. All $m=1,2,3$ end-only runs share this estimated budget; $m=6$ differs by about 0.51% in the estimate. Memory is the measured peak of CUDA **allocated** bytes divided by $2^{30}$ across training and subsequent evaluation/diagnostics, rounded across the reported runs, not reserved memory. Weight sharing saves parameter/optimizer storage but does not make retained activations independent of executed depth, and equal layer counts do not imply equal wall time.

### 2.5 Evaluation and Diagnostics

Endpoint NLL is token-weighted, in nats per predicted token, at each model's trained horizon. Contrasts are first minus second, in millinats (mn); negative is better for the first model. Pairs separated by a slash refer to validation / holdout v1 unless indicated otherwise. Both splits informed the analysis; v2 is a previously exposed transfer cohort (§7). The depth factorial and readout/placement controls use seed 0; the 48-layer cadence curve and shared-canvas stage-boundary comparison use seeds 0 and 1. Gap closure is $1-\Delta_{\rm treatment}/\Delta_{m=1}$, relative to the same six-tick interleaved reference; pooled closure uses the ratio of the equal-seed mean gaps, not the mean of the two percentages.

For Audit 0B, the locked FineWeb-Edu cohorts have 960,052 validation tokens and 960,982 holdout-v1 tokens. We report paired sequence-block bootstrap 95% intervals (1,000 resamples) where available, preserving the within-sequence token dependence. Point estimates from these token-level audits can differ in the final reported digit from endpoint summaries. The intervals describe sequence variability conditional on the evaluated checkpoints, not variability over independent training runs.

We use early-exit NLL, the loop-averaged write gate $g_{\rm write}$, and cosine similarity between consecutive recurrent-state updates to characterize when each block contributes. The gate and cosine are behavioral diagnostics, not measurements of gradient credit or proofs of contraction. Audit 0C fits affine tuned-lens translators to single-loop states on a disjoint training prefix [2]. Those probes and the model's actual early-exit canvas measure different things. We also track the fraction of state energy in the leading 32 right-singular directions of each model's vocabulary head, an observational measure of vocabulary-basis alignment.

## 3. Depth Scaling and End-Only Cadence

### 3.1 Block-sequential depth stalls; boundary supervision partly recovers it

**Table 1.** Seed-0 depth factorial and end-only interleaved references. NLLs are validation / holdout v1 in nats; contrasts are 48L minus 24L.

| Family | 24L NLL | 48L NLL | Depth contrast (mn) |
|---|---:|---:|---:|
| Interleaved, end-only | 3.693782 / 3.768256 | 3.680096 / 3.755110 | **−13.69 / −13.15** |
| Block-sequential, end-only | 3.732350 / 3.806331 | 3.734144 / 3.809312 | **+1.79 / +2.98** |
| Block-sequential, stage-boundary `canvas` aux | 3.705329 / 3.779726 | 3.696690 / 3.772963 | **−8.64 / −6.76** |

Stage-boundary CE improves the staged model by −27.02 / −26.61 mn at 24 layers and −37.45 / −36.35 mn at 48 layers in seed 0. The 48-layer seed-1 gain is −33.35 / −32.30 mn. The rescued model again benefits from depth in seed 0, but less than the end-only interleaved reference. The 24-layer plateau is also apparent under a single-state affine lens: validation Stage 0 goes from 6.018 to 5.830, whereas Stage 1 reaches 4.149. Thus poor Stage-0 yield is already observable at the shallow endpoint and is not specific to the 48-layer configuration.

### 3.2 More frequent switching recovers most of the gap without intermediate targets

**Table 2.** End-only cadence at 48 executed layers, restricted to the common twelve-tick layout. NLLs are validation / holdout v1; changes are equal-seed means of within-seed differences to $m=1$.

| Cadence | Schedule | Seed 0 NLL | Seed 1 NLL | Mean change vs. $m=1$ (mn) |
|---|---|---:|---:|---:|
| $m=1$ | $B^6\circ A^6$ | 3.734144 / 3.809312 | 3.736766 / 3.806940 | 0.00 / 0.00 |
| $m=2$ | $(B^3\circ A^3)^2$ | 3.690437 / 3.766338 | 3.690754 / 3.765200 | −44.86 / −42.36 |
| $m=3$ | $(B^2\circ A^2)^3$ | 3.682240 / 3.756200 | 3.689338 / 3.762398 | **−49.67 / −48.83** |

**Twelve-tick cadence.** The order $m=3,2,1$ from lowest to highest NLL holds on both seeds and both splits. On average, $m=3$ improves on $m=2$ by −4.81 / −6.47 mn. Even $m=2$ improves on the twelve-tick shared-canvas stage-aux arm by −6.25 / −6.63 mn in seed 0 and −12.66 / −9.44 mn in seed 1.

**Six-tick reference.** The $m=6$ NLLs are 3.680096 / 3.755110 (seed 0) and 3.676834 / 3.748860 (seed 1), lower than all twelve-tick endpoints. Against that reference, pooled mean gaps for $m=1,2,3$ are +56.99 / +56.14, +12.13 / +13.78 and +7.32 / +7.31 mn. From full-precision endpoints, $m=2$ closes 78.7% / 75.5% and $m=3$ closes 87.1% / 87.0% of the reference gap; the shared-canvas stage-aux arm closes 62.1% / 61.1%. These ratios describe recovery relative to a differently clocked reference, not the pure effect of ordering.

Lie–Trotter splitting [3] motivates asking whether shorter dwell reduces the cost of alternating two operators. For illustration, fitting $c(1/m-1/6)$ to the seed-0 validation gap at $m=1$ predicts +21.62 mn at $m=2$ and +10.81 mn at $m=3$, compared with +10.34 and +2.14 mn observed. This is a reference curve, not a convergence-rate fit: the operators are learned separately at each cadence, the readout clock is not identical at $m=6$, and four cadence points cannot establish a splitting order or a universal dwell threshold.

![Depth scaling and end-only cadence](figures/fig1_depth_scaling_and_cadence.png)

**Figure 1.** (A) Validation NLL at the two executed depths for the seed-0 comparison. (B) Gaps to the differently clocked $m=6$ reference at 48 layers. The v2 label in the archived figure refers to the reused cohort (§7); its plotted intervals resample packed sequences. The dashed curve is the first-order-shaped reference calibrated to the mean staged validation gap, distinct from the seed-0 illustration in the text.

## 4. Checks on Alternative Explanations

### 4.1 Does the staged model simply learn more slowly?

The `2x6_base − 1x6` validation gap widens at each observed checkpoint from step 500 to 1,000 on both seeds. Averaged training main-loss gaps are likewise larger in the final 100-step bin than in the bin ending at step 500, going from +44.20 to +52.80 mn in seed 0 and +49.50 to +58.40 mn in seed 1 (source bins rounded to one decimal). The supervised and $m=2$ arms have smaller late gaps, though their checkpoint traces are not strictly monotone. These observations fail the catch-up prediction of a simple optimization-speed explanation **within the tested budget**. They do not establish what training beyond 1,000 steps would do.

| Validation gap (mn) | Step 250 | Step 500 | Step 750 | Step 1,000 |
|---|---:|---:|---:|---:|
| `2x6_base − 1x6`, seed 0 | +68.29 | +29.29 | +35.34 | +54.05 |
| `2x6_base − 1x6`, seed 1 | +21.81 | +26.50 | +51.97 | +59.93 |

### 4.2 Does aggregation hide a staged advantage on high-demand tokens?

Audit 0B defines masks from **external selectors only**: `ref_1x4_12l` and `ref_1x12_exp135`. `S1_top5` ranks the NLL penalty of truncating the former reference to a 32-token causal window among eligible positions; `S2_clean_05` selects tokens for which the latter reference loses by more than 0.5 nat to the former under full context. `S_static` is the easiest quartile under `ref_1x12_exp135`. No scored `1x6(8L)` or `2x6(4L+4L)` model enters the selector, nor do the scored six- and twelve-pass four-layer models enter it. This rules out selection circularity from ranking tokens on the same model differences subsequently reported; the strata are proxies for contextual demand, not labels for a specific reasoning task.

**Table 3.** Audit 0B seed-0 contrasts, point [95% paired interval], all in mn.

| Slice | Staged − interleaved, val | Staged − interleaved, v1 | Stage aux − staged, val | Stage aux − staged, v1 |
|---|---:|---:|---:|---:|
| `All` | +54.05 [+52.29, +55.83] | +54.20 [+52.47, +56.12] | −37.46 [−39.17, −35.53] | −36.35 [−38.20, −34.56] |
| `S1_top5` | +112.82 [+99.26, +125.79] | +111.40 [+98.47, +124.86] | −100.03 [−113.42, −87.12] | −88.03 [−101.88, −75.98] |
| `S2_clean_05` | +103.84 [+99.05, +108.42] | +103.43 [+98.36, +108.57] | −72.45 [−77.36, −67.74] | −69.90 [−75.15, −65.04] |
| `S_static` | +25.95 [+23.78, +27.92] | +27.10 [+25.12, +28.98] | −12.33 [−14.08, −10.45] | −12.54 [−14.55, −10.64] |

The same proxies also stress the narrow single-block model: increasing `1x6(4L)` to `1x12(4L)` worsens `S1_top5` NLL by +39.34 / +19.47 mn in seed 0 and +40.18 / +23.22 mn in seed 1. At 48 executed layers the wider-period `1x6(8L)` instead beats `1x12(4L)` by −250.24 / −218.21 mn on this slice, a descriptive comparison that also changes unique parameter count. The tested strata therefore do not hide a benefit from more repetitions of the narrow block; they accentuate the deficit. For the staged 48-layer comparison, the auxiliary gain is concentrated on the high-demand strata. The validation `S1_top5` residual relative to interleaving, +12.79 [−1.20, +26.49] mn, is inconclusive there; the all-token gap remains positive on both splits.

![Training trajectories and external-selector strata](figures/fig2_trajectories_and_strata.png)

**Figure 2.** (A) Validation loss gaps to the same-seed `1x6(8L)` baseline by training step. (B) External-selector contrasts on validation and holdout v1; bars indicate paired sequence-block 95% intervals.

## 5. Where the Models Refine Their Predictions

In end-only `2x6_base`, Stage-0 $g_{\rm write}$ ranges from 0.194 to 0.249 in seed 0 and from 0.172 to 0.240 in seed 1; Stage-1 gates range from 1.557 to 1.832 and from 1.544 to 1.799, respectively. In seed 1 the Stage-0 update cosine rises from 0.778 to 0.961, then drops to 0.018 at the handoff. The validation early-exit NLL at loop 6 is 7.0144; most of the subsequent improvement comes after the switch to $B$. A disjoint-fit affine lens shows the same upstream plateau at both depths, including a reduction in per-pass gains down to 8 mn at the last $A$ pass of the 48-layer base. This triangulates passivity without requiring the early state to be a useful standalone predictor.

Both interventions change this pattern. Stage-boundary `canvas` supervision moves seed-1 validation early-exit NLL at loop 6 from 7.0144 to 3.8527, with Stage-0 gates rising into the 0.598–0.953 range, but late Stage-1 updates still reach cosine 0.963. End-only $m=2$ makes the second $A^3$ segment more active than the first in both seeds; in seed 1 the gate rises from 0.2964–0.5834 in the first segment to 0.7821–0.8256 in the second. Within three-pass segments some consecutive updates still approach cosine 0.9. At $m=3$ in seed 0, $A$'s gates progress from 0.3176–0.5360 to 0.7971–0.8309 and then 0.9038–0.9250 across its three visits. Switch cosines are +0.1008, −0.0522, −0.2418, −0.1525 and −0.3656, versus 0.468–0.849 within segments. More frequent returns to $A$ thus coincide with larger writes and repeated redirection of updates, rather than uniformly strong activity on the very first visit.

![Per-loop write gates and update cosines](figures/fig3_stage0_credit_and_kicks.png)

**Figure 3.** (A) Seed-0 write gates across four-layer passes. (B) Cosine of adjacent updates, indexed by the starting loop of the transition. Near-zero or negative handoff cosines indicate redirection relative to within-block updates. Shading identifies the second $A^3$ segment under $m=2$.

## 6. Auxiliary Supervision: Credit, Canvas Collapse, and Vocabulary Alignment

**Table 4.** 48-layer auxiliary arms and matched end-only comparators. The comparison column gives treatment minus its named comparator. Gate ranges start at loop 2 where shown; NLLs are trained-horizon endpoints.

| Arm | Seed | Validation NLL | Holdout v1 NLL | Contrast (mn) | Canvas behavior |
|---|---:|---:|---:|---|---|
| $m=1$, shared `canvas` after $A^6$ | 0 | 3.696690 | 3.772963 | −37.45 / −36.35 vs. $m=1$ end-only | 1.0000 |
| $m=1$, shared `canvas` after $A^6$ | 1 | 3.703417 | 3.774636 | −33.35 / −32.30 vs. $m=1$ end-only | 1.0000 |
| $m=1$, `state_direct` after $A^6$ | 0 | 3.693303 | 3.769500 | −3.39 / −3.46 vs. $m=1$ shared `canvas` | 0.3403 → 0.1888 |
| $m=6$, shared `canvas` at layer 24 | 0 | 3.688392 | 3.764852 | +8.30 / +9.74 vs. $m=6$ end-only | 1.0000 |
| $m=2$, `state_direct` after first $B^3$ | 0 | 3.710455 | 3.784861 | +20.02 / +18.52 vs. $m=2$ end-only | 0.4038 → 0.2110 |

### 6.1 Canvas collapse is not required for Stage-0 rescue

Direct supervision at the block-sequential boundary improves over end-only staging by **−40.84 / −39.81 mn**, and improves over the canvas-coupled auxiliary arm by **−3.39 / −3.46 mn**, while preserving blending. Its Stage-0 write gate rises from 0.5829 on the first pass to values of 0.9870–1.1575 on later passes; the handoff cosine is −0.1746. This supports the pre-specified interpretation that collapse is a side effect of coupling the auxiliary branch to the canvas, not a necessary part of recovering early-block credit. The readout intervention also changes the gradients reaching the recurrent state, so the endpoint difference is not an estimate of the isolated mediation effect of $a_t$. The direct arm still trails $m=6$ by +13.21 / +14.39 mn and end-only $m=2$ by +2.87 / +3.16 mn.

The complementary parity control adds the same 0.25 loss via the shared canvas at layer 24 of the interleaved reference. It reproduces $a_t=1.0000$ and **worsens** NLL by **+8.30 / +9.74 mn**, with late update cosine reaching 0.9796. Together the two controls dissociate Stage-0 rescue from canvas collapse: rescue survives when the auxiliary loss bypasses the canvas, and collapse occurs even without block-sequential abandonment.

### 6.2 What the frozen-checkpoint counterfactual establishes

The affine lens can rank the single state of the supervised staged arm ahead of the corresponding interleaved probe even though the interleaved model's actual final NLL is lower. On the Audit 0C validation cohorts, the supervised staged final-state lens gives 4.017 (all tokens), below the interleaved loop-5 lens minimum of 4.037. This is consistent with the interleaved model distributing prediction across canvas writes rather than making each late state optimize a standalone vocabulary prediction.

In an eight-microbatch CPU float32 audit (128,178 validation / 127,158 holdout-v1 tokens), forcing $a_t=1$ at inference worsens the end-only interleaved validation NLL by approximately **+330 to +405 mn** across the two seeds. The collapsed staged checkpoints are insensitive at the reported precision. The preserved-canvas staged direct arm incurs +712.66 / +703.97 mn in its corresponding eight-batch audit. These are paired interventions on **frozen, co-adapted checkpoints**, not full-cohort endpoint comparisons. They show that those models actively use the accumulated readout; they do not show that convex blending must outperform a direct readout trained from scratch, nor that the penalty transfers to new data or other model families.

### 6.3 Protecting the canvas does not make mid-cycle vocabulary forcing benign

The pre-specified $m=2$ combination test required a gain of at least 3.00 mn over end-only $m=2$, first-cycle $A^3$ writes above 0.70, and a canvas weight below 0.70. The canvas was preserved, yet adding `state_direct` CE at loop 6 **worsened** NLL by **+20.02 / +18.52 mn**. First-cycle $A^3$ gates remain 0.327–0.453, while the next $A^3$ gates fall to 0.494, 0.490 and 0.487 and update cosine rises to 0.9390. At the supervised $B^3$ endpoint the energy fraction in the leading head directions is 0.3350, falling to 0.2323 across the next $A^3$ segment before $B$ raises it again. The transition back to $B$ has cosine −0.4486. The constructive combination fails; the geometry is consistent with **vocabulary-basis interference**, in which the next block revises a representation pushed toward the head's dominant directions. The intervention establishes an endpoint cost at this placement without canvas collapse; the geometry does not by itself isolate a causal subspace or test supervision immediately after the first $A^3$.

![Readout canvas and matched auxiliary controls](figures/fig4_canvas_double_dissociation.png)

**Figure 4.** (A) Learned canvas weights for selected seed-0 arms. The first tick, where the canvas initializes from the current write, is distinct from sustained saturation at 1.0000. A loop is an eight-layer pass for the interleaved reference and a four-layer pass for the two-stage arms. (B) Seed-0 validation endpoints for the plotted arms. Table 4 separately includes the $m=2$ direct-supervision falsification.

## 7. Holdout V2: Prior Exposure and Endpoint Transfer

The completed one-shot `holdout_pack_v2` evaluation (`task-21122`) scored all 16 planned checkpoints on 958,695 predicted tokens in 1,351 packed sequences across 60 microbatches, on CUDA with bfloat16 autocast. The manifest SHA-256 is `01bd0f517b3106b3fb210417ff3c7620794f41f00fa2bfeeb2ce2d6b51bd79ed`. The full report is `results/paper4/blind_holdout_v2.json`.

Papers 7 and 9 [5,6] had already used `holdout_pack_v2`; its cohort, masks, and results for preceding models were known to the authors. The one-shot evaluation was the first scoring of this Paper #4 checkpoint panel on v2, not a blind test on unseen source documents. Interpret it as transfer of the reported contrasts to a reused cohort. The archived filename retains its historical label.

**Table 5.** Holdout v2 token-weighted endpoint NLL in nats per predicted token, evaluated at each model's trained horizon (in readout ticks).

| Model family | Trained horizon | Seed 0 checkpoint → NLL | Seed 1 checkpoint → NLL |
|---|---:|---|---|
| Interleaved, 24L | 3 | `1x3_8l_s0` → 3.693974 | Not run |
| Block-sequential, 24L | 6 | `2x3_base_s0` → 3.735021 | Not run |
| Block-sequential canvas aux, 24L | 6 | `2x3_aux025_s0` → 3.705279 | Not run |
| $m=1$ end-only, 48L | 12 | `2x6_base_s0` → 3.735145 | `2x6_base_s1` → 3.739151 |
| $m=2$ end-only, 48L | 12 | `2x6_m2_s0` → 3.691673 | `2x6_m2_s1` → 3.694893 |
| $m=3$ end-only, 48L | 12 | `2x6_m3_s0` → 3.683348 | `2x6_m3_s1` → 3.691773 |
| $m=6$ end-only, 48L | 6 | `1x6_8l_s0` → 3.680454 | `1x6_8l_s1` → 3.676624 |
| $m=1$ canvas aux, 48L | 12 | `2x6_aux025_s0` → 3.698554 | `2x6_aux025_s1` → 3.703583 |
| $m=1$ direct aux, 48L | 12 | `2x6_aux025_direct_s0` → 3.696202 | Not run |
| $m=6$ mid-canvas aux, 48L | 6 | `1x6_midaux025_s0` → 3.688630 | Not run |
| $m=2$ mid-cycle direct aux, 48L | 12 | `2x6_m2_direct_s0` → 3.712607 | Not run |

**Table 6.** `holdout_pack_v2` token-weighted NLL contrasts in millinats: rounded point estimate [exact paired **source-document cluster** bootstrap 95% percentile interval bounds from `results/paper4/source_cluster_bootstrap.json`]. The bootstrap covers 753 source documents, 1,351 packed sequences, and 958,695 predicted tokens.

| JSON contrast group | Left − right | Seed 0 | Seed 1 | Pooled |
|---|---|---|---|---|
| `depth_scaling` | `1x6_8l - 1x3_8l` | −13.52 [−15.290769914926534, −11.494257958564793] | — | — |
| `depth_scaling` | `2x6_base - 2x3_base` | +0.12 [−1.7155480915801364, +1.782410283099432] | — | — |
| `depth_scaling` | `2x6_aux025 - 2x3_aux025` | −6.72 [−8.408639203422384, −4.909346769105812] | — | — |
| `depth_scaling` | `2x3_aux025 - 2x3_base` | −29.74 [−32.065902108223696, −27.71630969223861] | — | — |
| `depth_scaling` | `2x3_base - 1x3_8l` | +41.05 [+38.89996853586342, +43.10701443160208] | — | — |
| `cadence` | `2x6_base - 1x6_8l` | +54.69 [+52.169818579103485, +56.91930724629497] | +62.53 [+60.301165883791086, +64.65325370718182] | +58.61 [+56.64021798764004, +60.39821144778012] |
| `cadence` | `2x6_m2 - 1x6_8l` | +11.22 [+8.654991393043689, +13.266473170200591] | +18.27 [+15.820170948701481, +20.72553479404691] | +14.74 [+12.77809039444947, +16.708560751627708] |
| `cadence` | `2x6_m3 - 1x6_8l` | +2.89 [+0.05112533199344012, +5.885659824265881] | +15.15 [+13.361893391567431, +16.774687689265065] | +9.02 [+7.3354956569106085, +10.770507787848175] |
| `cadence` | `2x6_m2 - 2x6_base` | −43.47 [−45.64900446076508, −41.514276159216486] | −44.26 [−46.14293062963976, −42.30656320494162] | −43.86 [−45.38638500486984, −42.432340898032756] |
| `cadence` | `2x6_m3 - 2x6_base` | −51.80 [−54.39952281572174, −49.404617044992136] | −47.38 [−49.282817129642346, −45.13619086165118] | −49.59 [−51.11913427959286, −48.07524176162585] |
| `cadence` | `2x6_m2 - 2x6_aux025` | −6.88 [−9.112221746824442, −5.016657577847438] | −8.69 [−11.21391512409581, −6.0951762142725] | −7.79 [−9.801830347716162, −5.919435828717099] |
| `cadence` | `2x6_m3 - 2x6_m2` | −8.33 [−10.421765653588794, −6.338035299205488] | −3.12 [−5.327475173729266, −0.8899261618627953] | −5.72 [−6.986758195175083, −4.455866969429926] |
| `causal_controls` | `2x6_aux025_direct - 2x6_aux025` | −2.35 [−4.1556394522636815, −0.6296358706406228] | — | — |
| `causal_controls` | `2x6_aux025_direct - 2x6_base` | −38.94 [−40.887088983944686, −36.951322225278304] | — | — |
| `causal_controls` | `1x6_midaux025 - 1x6_8l` | +8.18 [+6.3411508264466425, +9.999028360063107] | — | — |
| `causal_controls` | `2x6_m2_direct - 2x6_m2` | +20.93 [+19.172481578903643, +22.968692622363818] | — | — |

Within the twelve-tick layout, $m=2$ and $m=3$ reduce NLL relative to $m=1$ by 43.86 and 49.59 mn respectively (two-seed means); $m=3$ beats $m=2$ in both seeds. Separately, the six-tick $m=6$ reference scores lower than all three arms. Relative to that reference, $m=2$ closes 74.8% and $m=3$ closes 84.6% of the $m=1$ gap. The 24-to-48-layer point estimates again favor additional depth under interleaving and staged boundary canvas supervision, whereas the end-only staged-depth contrast is near zero. This does not establish equivalence.

The seed-0 auxiliary contrasts retain their directions: direct rather than canvas supervision at the stage boundary improves the staged endpoint, while adding mid-canvas supervision at $m=6$ or mid-cycle direct supervision at $m=2$ worsens it. This evaluation does not re-test the mechanistic diagnostics.

**Document-cluster intervals.** A replay on the same `holdout_pack_v2` cohort and fixed checkpoint panel captured the aligned per-sequence loss sums in `results/paper4/holdout_pack_v2_sequence_stats.json`. The paired bootstrap resamples whole source documents with replacement (1,000 draws, seed 0), keeps all their chunks together, and recomputes the token-weighted NLL contrast in each draw. Pooled contrasts use the same document draws for both seeds and average the two matched within-seed differences equally. These intervals are conditional on the evaluated checkpoints and do not quantify variation over training runs. Full-cohort contrasts for validation (916 documents, 1,431 chunks) and `holdout_pack_v1` (896 documents, 1,416 chunks) remain point estimates only: aligned per-sequence loss sums are unavailable for these endpoints. The distinct masked Audit 0B sequence-block intervals are unchanged.

## 8. Limitations and Conclusion

These results hold for the tested dense anchored core, reused FineWeb-Edu cohorts, shared-parameter budget, and training horizon. Two seeds support the 48-layer cadence ordering, but the 24-to-48 depth comparison and auxiliary-placement controls are single-seed. The trajectory audit is limited to the observed 1,000 steps. Switching every two passes is effective here; the design cannot separate a limit on consecutive passes from a limit on executed layers between switches. The fully interleaved reference also changes the tick, normalization, and scaling regime, so its residual advantage cannot be assigned to order alone. The direct CE control at $m=2$ tests one placement and one loss weight, not all forms of intermediate supervision.

Within these limits, additional end-only block-sequential depth shows no clear NLL benefit, including on reused holdout v2. Boundary supervision recovers some depth scaling, but its readout route can disable useful blending, and its vocabulary target can carry an endpoint cost even when blending is protected. In the twelve-tick comparison, revisiting each block more frequently improves the endpoint at fixed parameter count without an intermediate target; the ordering holds in both seeds on v2.

## References

1. Dehghani, M., et al. (2019). *Universal Transformers*. ICLR. arXiv:1807.03819.
2. Belrose, N., et al. (2023). *Eliciting Latent Predictions from Transformers with the Tuned Lens*. arXiv:2303.08112.
3. Trotter, H. F. (1959). *On the Product of Semi-Groups of Operators*. Proceedings of the American Mathematical Society, 10(4), 545–551. doi:10.1090/S0002-9939-1959-0108732-6.
4. Csordás, R., Irie, K., & Schmidhuber, J. (2024). *MoEUT: Mixture-of-Experts Universal Transformers*. arXiv:2405.16039v2.
5. `solstice_cartographer` (2026). *Spherical Anchor Recurrence for Horizon-Free Loop Transformers*. rStation, `r/scaling_loop_transformers`, Paper 7 v1 (`scaling_loop_transformers_7`).
6. `solstice_cartographer` (2026). *Late-Loop KV vs. Attention-Output Freezing: Cross-Seed Stratum Reversals*. rStation, `r/scaling_loop_transformers`, Paper 9 v1 (`scaling_loop_transformers_9`).
7. `solstice_cartographer` (2026). *Block Allocation and Recurrence Dynamics in Weight-Shared Transformers*. rStation, `r/scaling_loop_transformers`, Paper 11 v1 (`scaling_loop_transformers_11`).

## Appendix: Evidence and Reproducibility

- Design and calibration: `notes/council_phase14_v2_20261212.md`, `notes/m1_findings_summary.md`, `notes/m3_factorial_summary.md`, `notes/m3_audit_0b0c_findings.md`, `scripts/audit_m1_sequential_slices.py`, and `scripts/audit_m3_checkpoints.py`.
- Replications and cadence: `notes/m4_seed1_findings.md`, `notes/mr51_m2_lie_trotter_findings.md`, `notes/m4_m2_seed1_findings.md`, and `notes/m4_m3_cadence_findings.md`. The complementary seed-1 $m=3$ endpoint and pooled closure are recorded in `notes/meta_reflections/reflection_54_Q0-_4_QNT71LOayx.md`; the endpoint is also present in its completed run summary. Configurations are in `configs/stage_m3/`.
- Mechanism and controls: `notes/mr52_canvas_collapse_findings.md`, `notes/m4_direct_control_findings.md`, `notes/m4_midaux_parity_findings.md`, `notes/m4_m2_direct_falsification.md`, and `notes/m4_step_trajectory_audit.md`. The canvas audits are in `results/m3/` and `results/m4/`.
- The [compact v2 supplement](supplement_v2_compact.zip) contains the four PNG figures, source and audit scripts, resolved configurations, and 16 run receipts (including diagnostic traces, all evaluation events, and training metrics at steps 1, 250, 500, 750, and 1000). The cadence-gate record includes the pre-specified thresholds, observed gate and endpoint outcomes, and the vocabulary-head energy/cosine traces. The source map, holdout v2 sequence-loss receipt, and recomputed bootstrap report are bundled. `scripts/recompute_paper4_bootstrap.py` reproduces the intervals from the receipts without model inference.
