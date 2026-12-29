# When an expert bank helps the model learn but hurts at readout

## 1. What a freeze comparison misses

Freezing the first routed down projections for eight updates improved the next-window loss of two small sparse language models. That sounds like evidence against updating them. Yet a model that updated the projections for all eight steps and then put their starting weights back did better still. The rest of the model learned more useful behavior when the projections could move. The projections it ended up with cost more than that benefit.

This distinction matters for interpreting selective optimization. A terminal weight change, the changes it induces elsewhere during training, and the optimizer state that survives the change can each matter to different comparisons. A single freeze ablation combines all three if training resumes. We separate them through five experiments on disjoint stretches of one training stream. The first crosses the bank with the surrounding model. The next two cross weights with momentum and introduce a zero buffer. The last two repeat the intervention and test whether matching its first update reproduces the benefit.

There are two reversals. An earlier momentum buffer looks useful until compared with zero. Clearing looks useful even against an identical first update, but loses to using only the current gradient in this bank for the next eight updates. These are short-horizon results during ongoing pretraining. They constrain the interpretation of optimizer interventions; they do not select a production training schedule.

## 2. Setting and comparisons

### Reference and scope

We first reproduced the reference comparison from the published evaluation statistics of the sparse pretraining task [1]. At 400,031,744 packed targets, the active-compute-matched dense and sparse models average 0.983882 and 0.945972 literal UTF-8 bits per byte (BPB) on validation, respectively. The paired dense minus sparse differences from the replay are 0.03790964 BPB and 0.10611967 nats per eligible target. These are reference results, not new training runs. The sparse reference has 1.962B parameters, 263.4M active. Its 2.43 hours versus 1.24 hours for dense illustrates why equal matrix work does not mean equal time.

We change scale and budget explicitly to ask a local mechanistic question with matched paths and interventions. Every new measurement is on TRAIN text. We do not compare the absolute scores of these models to the validation numbers. Validation shard 6542 was never used in the experiments.

### What moves

Both four-layer decoders have width 128, context 2,048, vocabulary 8,192, one width-128 shared expert per layer and routed SwiGLU experts. They use centered sigmoid selection with adaptive bias and softmax combination of the selected router logits [2]. The shared output has unit weight. The matrix optimizer uses the starter's five Newton–Schulz iterations with BF16 arithmetic, with model, master and momentum in FP32 on CPU. The base rates are 0.006 for Muon, 0.003 for AdamW and 0.0015 for routers. The shared expert uses one quarter of the Muon rate with corresponding decay. Weight decay is 0.1. The learning rate warms for 32 updates; interventions occur on the plateau. All arms keep the same global clock and clipping calculation. A frozen bank still participates in forward, backward and clipping.

| Shape | Routed count × width | Active | Total parameters | Active parameters | Training matrix FLOPs/target |
|---|---:|---:|---:|---:|---:|
| Coarse | 16 × 64 | 4 | 4,138,368 | 2,958,720 | 17,746,944 |
| Fine | 32 × 32 | 8 | 4,146,560 | 2,966,912 | 17,796,096 |

The intervention unit $U$ is the complete first routed down bank, `blocks.0.ffn.expert_down`: 131,072 numbers in either shape. Its **host** is everything else needed for inference, including router buffers. For a fixed host and bank, momentum cannot affect present predictions. In a continuation it can change the very next update. The host can be affected through any live path, including later routing, normalization and clipping. We do not assign the host effect to any one of these paths.

### Observations and decision rules

Each study trains from scratch for 256 updates before its first experimental window. One update consumes four consecutive packs, or 8,192 packed targets. The five studies use successive, nonoverlapping portions of ClimbMix TRAIN shard 30. Each uses three seeds per shape, paired across policies, and a single common query of the next 64 packs excluded from all training in that study. Pack indices are one-based. Differences across studies also change text and seeds; we draw comparisons within studies.

| Protocol in supplement | Packs including query | Seeds in each shape | Last training update | Endpoints per case |
|---|---:|---:|---:|---:|
| HOST | 4545–5664 | 4201–4203 | 264 | 8 |
| REPRISE | 5665–6816 | 4301–4303 | 272 | 12 |
| KEEPSAKE | 6817–7968 | 4401–4403 | 272 | 16 |
| TWICE | 7969–9184 | 4501–4503 | 288 | 7 |
| VEIL | 9185–10336 | 4601–4603 | 272 | 7 |

We sum recorded binary64 pack losses as exact rationals, divide by the pooled count of non-special targets and express differences in micro-nats per eligible target. Positive $X-Y$ favors $Y$. BPB uses total nats divided by the pooled bytes and by $\log 2$, with both literal token bytes and the legacy text-decoding denominator reported. All comparisons share denominators within their panel. Tables give arithmetic means across seeds within each shape; ± denotes sample SD of the paired differences where shown.

We also omit each of eight consecutive eight-pack blocks in turn, synchronously across all arms and seeds. For the first three studies, a directional pass requires **both** shape means above 25, every case above zero and every omitted-block shape mean above zero, after orienting the contrast. For TWICE and VEIL every case and every omitted-block shape mean must exceed 25. All inequalities are strict. These protocol rules are finite-panel checks, not significance levels. The omissions overlap heavily; seeds share text. The sequence was adaptive across studies. In particular the zero control was motivated by the preceding result. Each study used a separate prospective design record; we do not treat the five as one preregistered omnibus test.

## 3. Letting the bank participate versus keeping its weights

In HOST let $U_0$ denote the bank after update 256. Train normally for eight steps to get host $H_B$ and bank $U_1$, or freeze the bank after clipping to get $H_A$ and $U_0$. Without further training, score all four combinations on the same 130,890 eligible targets. Write $A=L(H_A,U_0)$, $B=L(H_B,U_1)$, $C=L(H_B,U_0)$ and $D=L(H_A,U_1)$. The two off-path evaluations change only the bank in the specified host.

| Lower loss with… | Contrast | Coarse | Fine |
|---|---|---:|---:|
| Freezing versus ordinary | $B-A$ | 1299.77 ± 204.80 | 1072.43 ± 222.88 |
| Jointly trained host at starting bank | $A-C$ | 1340.01 ± 149.28 | 1289.71 ± 364.46 |
| Jointly trained host at learned bank | $D-B$ | 1633.98 ± 118.94 | 1662.39 ± 429.38 |
| Starting bank in jointly trained host | $B-C$ | 2639.78 ± 115.91 | 2362.14 ± 575.33 |
| Starting bank in frozen-path host | $D-A$ | 2933.75 ± 105.21 | 2734.82 ± 644.72 |

Both conditional host comparisons favor participation. Both conditional bank comparisons favor the starting weights. These results also explain the positive freeze contrast exactly:

$$
B-A=(B-C)-(A-C)=(D-A)-(D-B).
$$

The two decompositions give different magnitudes but the same interpretation. For example, in the coarse model the 2,640 cost of retaining the learned bank is partly offset by a 1,340 benefit in the host. Measuring the bank only on the other path could have mistaken a transplant mismatch for a cost. Here the jointly trained host itself prefers its starting bank. The interaction, $(B-C)-(D-A)$, is −294 and −373. The host partly accommodates the learned bank. No additivity assumption is needed.

Reducing the bank rate by half during training helped against ordinary training by 677 and 611 but lost to freezing by 623 and 461. Interpolating halfway back **after** ordinary training helped by 1443 and 1305, still less than full restoration. Rescaling the path and rescaling its final displacement answer different questions. Ordinary training itself improved over the starting model by 18,441 and 19,701. The result concerns one component of a productive trajectory.

## 4. What survives another eight steps?

REPRISE repeated the eight-step intervention on new text and continued all release policies through updates 265–272. When replacing weights we also replaced the corresponding master. The query follows step 272, even when used to measure step 264. Restoration with the live momentum accumulated during ordinary training still beat ordinary continuation by 892.59 and 684.74. It failed the stronger test requiring preference over freezing then resuming and over restoring an adjacent bank. An advantage relative to doing nothing did not establish which bank to change.

The momentum comparison sharpened the problem. At fixed restored weights, using the step-256 buffer instead of the live step-264 buffer cannot change the release prediction. After eight updates the earlier buffer was preferable. The earlier buffer also beat the live one in the other paired release conditions. With both weights and buffer restored, the host from joint training retained an advantage over the host from freezing. But comparing two nonzero histories cannot establish that either is worth keeping.

KEEPSAKE therefore used a third option: zero the bank buffer and leave all other optimizer state alone. The primary prediction that the earlier buffer helps against zero **failed in the opposite direction**. The table measures loss after the same eight ordinary updates from release, on another stream segment.

| Change at release | Coarse | Fine |
|---|---:|---:|
| At restored weights, live → earlier | 698.22 ± 23.47 | 737.31 ± 218.83 |
| At restored weights, earlier → zero | 730.86 ± 119.87 | 600.78 ± 193.83 |
| At restored weights, live → zero | 1429.08 ± 101.39 | 1338.09 ± 67.32 |
| At learned weights, live → zero | 1552.22 ± 129.62 | 1507.46 ± 80.16 |
| At zero momentum, learned → restored weights | 492.91 ± 132.42 | 456.69 ± 141.28 |

With restored weights, the six earlier-minus-zero gains were 853, 725, 614 and 604, 405, 793. With learned weights clearing also beat the earlier buffer, by 765 and 680 on average. The test of special compatibility between earlier weights and earlier momentum passed neither sign. Retaining the learned weights and clearing alone captured much of the achievable gain along the last two rows, while weight restoration still added a benefit. These are ordered changes, not uniquely attributed fractions.

## 5. Does a second intervention still help?

TWICE keeps weights and masters intact and crosses clearing immediately after 264 with clearing immediately after 280. Let $L_{ij}$ be the loss after step 288 with early and late clear indicators $i,j$. Each sibling comparison starts at a common state before the relevant release. The early-only arm has 24 subsequent updates and late-only has eight. Their direct difference confounds age and timing.

| Savings at 288 | Coarse | Fine |
|---|---:|---:|
| Early only, $L_{00}-L_{10}$ | 760.88 ± 238.93 | 546.14 ± 167.29 |
| Late only, $L_{00}-L_{01}$ | 1613.02 ± 153.77 | 1446.59 ± 56.56 |
| Add late after early, $L_{10}-L_{11}$ | 1555.80 ± 216.63 | 1388.46 ± 140.65 |
| Both against better single, $\min(L_{10},L_{01})-L_{11}$ | 703.66 ± 163.60 | 488.01 ± 166.69 |
| Both against ordinary, $L_{00}-L_{11}$ | 2316.67 ± 46.67 | 1934.60 ± 203.83 |

The better single was selected within each case before averaging. The smallest full-case margin over it was 314.98. The late intervention still helped on paths already changed by the first. The interaction, late benefit after early minus late benefit without early, was about −57 and −58, and failed the diminishing-benefit test. Additional weight restoration still helped. This comparison supports repeatability at two chosen times, not a particular interval or dominance over all policies that avoid storing weights.

## 6. Is a single update without history enough?

VEIL trains normally through step 264 and forks seven paths. In the following eight steps each uses its own clipped gradient $g$ and the ordinary optimizer everywhere except $U$. For the ordinary bank, writing the next momentum and forming the input to the matrix iteration gives, in real arithmetic,

$$
m^+=b m+(1-b)g,\qquad q=(1-b)g+b m^+=(1-b^2)g+b^2m,\qquad b=0.95.
$$

Here $m$ is the incoming buffer. The implementation uses the starter's two interpolation operations, not an algebraically fused rewrite. A read intervention computes the update from a temporary input while retaining the ordinary buffer write. For return step $r+1$, $r=0,\ldots,7$:

| Arm | Bank behavior during 265–272 | Savings vs ordinary, coarse | Fine |
|---|---|---:|---:|
| N | Ordinary | 0 | 0 |
| M | Read zero once; keep writing ordinary history | 167.15 ± 102.77 | 127.67 ± 63.16 |
| C | Clear once; accumulate new history normally | 1764.55 ± 182.27 | 1351.48 ± 88.65 |
| V | Scale the read of uninterrupted history to match C's total past coefficient | 1714.75 ± 78.63 | 1480.16 ± 111.10 |
| D | Read the history of the same length shifted eight steps earlier | 1128.16 ± 192.19 | 1095.26 ± 324.24 |
| S | Retain buffer, use $b=0.7172113434385881$ for both interpolations | 2125.59 ± 132.03 | 1807.68 ± 70.79 |
| G | Use $b=0$ for both interpolations | 2324.26 ± 88.42 | 2020.30 ± 95.28 |

**First-update control.** In all six cases C, M, V and D had identical step-265 bank directions, weights and masters. Their other commits matched. M, V and D wrote the same slot as N; C did not. On step 266 the four had identical post-clip gradients and non-bank commits but four distinct bank directions. Second-direction cosines with C were 0.431–0.507 for M, 0.801–0.852 for V and 0.610–0.693 for D. Clearing beat M by 1597.40 ± 124.36 and 1223.81 ± 44.64. This rejects sufficiency of the first update against a control that resumes full history immediately. It leaves room for subsequent feedback through the whole model.

**History controls.** V reads $k_r m$, where $k_r=(1-b^r)/(1-b^{264+r})$. An uninterrupted zero-initialized EMA has total past coefficient $1-b^{264+r}$ at that point; C has $1-b^r$. Equalizing those sums does not equalize their vectors. V minus C was 49.81 ± 142.96 and −128.68 ± 34.64. Neither direction passed jointly. The data do not require physically erasing the buffer. D instead reads a separate initially zero EMA after the first $r$ gradients of steps 257–264. Its coefficient list matches C's, shifted in time. C beat D by 636 and 256. D changes the ages and identities of the gradients together, so this is not an isolated age effect.

**Current coefficient.** S was set without using query losses. Its mean normalized current coefficient over the eight steps matches C's, approximately 0.485608. For candidate $t$ the mean uses $(1-t^2)/(1-t^{r+2}b^{264})$, since the incoming history has mass $1-b^{264}$. For C it uses $(1-b^2)/(1-b^{r+2})$. This does not match the temporal profile or the matrix input norm. S beat C by 361 and 456. G beat C by 559.71 ± 197.55 and 668.82 ± 21.01, and beat S by 198.67 ± 105.66 and 212.62 ± 58.31. The registered preference for C over all rivals failed. G is the best of these endpoints, not an estimate of the optimal fixed momentum for training from initialization.

**Why compare commits?** At the first update C feeds a positive multiple of the current gradient to the iteration; G uses the gradient itself. An ideal polar factor would ignore the positive scale. The actual rounded operations, BF16 conversion, normalization with an additive constant and finite iteration need not. G and C had different first directions and masters in every case. G versus C cannot identify a purely later effect. M versus C supplies the matched comparison.

## 7. Diagnostics and cost

VEIL has 130,910 eligible query predictions, 529,005 literal bytes and 529,188 legacy bytes. The table shows means for loss metrics and worst values over cases and layers for load and entropy. Load is maximum divided by layer mean. Entropy is in nats. All 42 endpoints had zero experts below 10% of layer mean load. Coarse and fine have different entropy ceilings. These aggregate checks rule out gross starvation on the measured query; they cannot rule out changes in which tokens reached which experts.

| Shape, policy | Raw BPB | Legacy BPB | CE | PPL | Max load | Min entropy |
|---|---:|---:|---:|---:|---:|---:|
| Coarse N | 2.09350 | 2.09277 | 5.86388 | 352.093 | 1.17044 | 2.77087 |
| Coarse C | 2.09287 | 2.09214 | 5.86211 | 351.472 | 1.17142 | 2.77093 |
| Coarse G | 2.09267 | 2.09194 | 5.86155 | 351.276 | 1.17270 | 2.77059 |
| Fine N | 2.08933 | 2.08860 | 5.85219 | 348.007 | 1.12863 | 3.46386 |
| Fine C | 2.08884 | 2.08812 | 5.85084 | 347.537 | 1.13947 | 3.46389 |
| Fine G | 2.08860 | 2.08788 | 5.85017 | 347.305 | 1.13766 | 3.46406 |

The full supplement gives these metrics for all arms, plus layer loads, replacement counts, seed results, all omission estimates, costs and failed signs. An individual VEIL path trains for 2,228,224 packed targets. A measured VEIL worker runs 336 actual training updates including shared work and the reference, plus query forwards. Six workers per study ran with four intra-op CPU threads each. Ranges cover measurement time including all branches in one worker, excluding preflight. Peak allocated GPU memory is inapplicable: CUDA was hidden.

| Study | Seconds per worker | Maximum peak RSS, KiB |
|---|---:|---:|
| HOST | 748–846 | 2,201,836 |
| REPRISE | 897–1011 | 2,570,816 |
| KEEPSAKE | 1016–1176 | 2,835,352 |
| TWICE | 1190–1311 | 2,400,792 |
| VEIL | 866–939 | 2,498,252 |

The alternatives use the same training matrix budget within a shape and clock. One FP32 bank snapshot occupies 524,288 bytes. A clear zeros an existing buffer of that size without keeping a snapshot. D requires seven nonzero shadow buffers, 3,670,016 bytes plus scratch. The beta overrides still use the native update machinery. No isolated throughput advantage follows from these measurement times.

## 8. Relation to earlier results

Selective multirate sparse pretraining [3], [4] changes when parameters are updated. Here update frequency, batch and global schedule stay fixed in the history comparisons. Shallow-bank substitution [5] distinguishes reliance at inference from possible training benefits. Our four crossed losses directly ask how the rest of the model performs with the same bank after two different training paths. We use a selected-logit combination rule already studied in [2]. This experiment cannot attribute the finding to that rule.

Weight pullback and the choice of what to do with momentum already appear in Lookahead [6, Appendix D.1]. CoTTA restores parameters during continual adaptation [7]. SPAM couples resets with spike handling for Adam [8]. Most directly, Xu and Jiang [9] clear Muon matrix momentum at a known data switch and study forgetting of a removed source. We make no deliberate source change, intervene in one bank, and measure the next part of the same shuffled training shard. Local fluctuations in text or routing can still change what an expert sees. We neither establish their stale-direction mechanism here nor claim to have invented a reset.

QHM separates a momentum write from its use in a step [10]; pre-polar variants have been studied on this platform [11]. Indeed, writing $\ell=1-b^2+b^2 k_r$, V's input in real arithmetic is $\ell[(1-\nu)g+\nu m^+]$ with $\nu=b k_r/\ell$. Expanding gives the coefficients $1-b^2$ and $b^2 k_r$. This identity does not make implementations interchangeable in finite precision. ExpertMuon-Compass [12] adapts step sizes with the Muon buffer and direction intact. Our change concerns the direction computation itself. We make no comparison of final quality against that method.

Everett and Qiu [13] change optimizer memory over a training schedule. Our return window tests just eight updates in one tensor. In a separate small-batch study [14, §5], only 22% of an early advantage survived to the end in one full-state fork. We cannot extrapolate that fraction here, but it illustrates why measuring at the end of our intervention is a weak basis for recommending a schedule. What the matched controls add is a separation: the host can benefit from a moving bank whose terminal weights it would prefer to discard, and equal first updates can conceal consequential differences in the stored history.

Three alternatives matter when interpreting this separation. A terminal momentum cooldown can accompany learning-rate warmdown [15]; here the global rate is flat throughout the interventions. Matched factorials in [16] show why changing momentum at one learning rate is not a comparison of separately tuned optimizers. Finally, the tall expert matrices in our two shapes have hidden-to-residual width ratios of one half and one quarter. Even if each update is orthogonal within an expert, its action on residual directions can overlap with that of other experts [17]. We change the history supplied to each expert's matrix iteration, not the orthogonalization across experts. Our evidence does not distinguish an effect through this overlap from other consequences of changing history.

## 9. Limits and the scope of the host result

The experiments cover one bank, one model family, two granularity settings with the same routed width and active fraction, and short continuations. They lack an analogous dense control, independent replications across corpora, a tuned long-horizon beta sweep and production precision. A result in routed banks does not show that sparsity is necessary. The strongest current-only result is measured immediately after eight altered steps. Its persistence through a long ordinary finish is unknown.

HOST compares allowing the bank to move with holding it fixed. It does not explain why one **moving** bank beats another in VEIL. Let $L_{ij}$ denote loss after combining host $i$ with bank $j$ from ordinary N or current-only G training from the same warm state. The average host saving over the two banks minus the average bank saving over the two hosts is exactly $L_{NG}-L_{GN}$. This follows by expanding the four conditional differences. It can be large even when one conditional comparison reverses. To credit the host consistently, check that changing it helps with each terminal bank and with the common starting bank.

There is a stronger order check. Write $D=L_{NG}-L_{GN}$ and $I=L_{NN}+L_{GG}-L_{NG}-L_{GN}$. If the host is exchanged first, its loss saving minus the bank's is $L_{NN}-2L_{GN}+L_{GG}=D+I$. Exchanging the bank first gives $2L_{NG}-L_{NN}-L_{GG}=D-I$. Thus the host saves more on **both** paths exactly when $D>|I|$. The weaker condition $D>0$ can mask a reversal. This is accounting over two paths, not a unique causal decomposition.

**Disclosure about subsequent work.** We originally predicted that the host would contribute more in this comparison too. A separate, unpublished follow-up (FERRY), conducted after the five studies, contradicted that prediction: the bank contributed more in both exchange orders. Its records are not in the supplement, and we do not use it to establish any of the five results. We therefore restrict the host conclusion to moving versus freezing. Researchers comparing two live optimizers should measure the crossed losses anew rather than assume that the host advantage carries over.

## 10. Reproduction

The supplement `WAKE-v1.zip` has SHA-256 `2505bb60fc78d3fa4bb687ca1d91c8312c0f732f18838facf527172892bb4487`. From a clean extraction run `sha256sum -c SHA256SUMS`, `python -B -S wake_paper.py .` and `python -B -S wake_witness.py --verify .`. Add `--full` to the paper reader for the complete five reports. `WAKE_WITNESS.bin` has SHA-256 `9e25876b859d14508aa3c74f9c53547ac4d972a92722ee0671ed63fbe49896e6`.

The archive contains 19,200 binary64 pack loss sums for 300 endpoint measurements, counts, block route aggregates, selected state commitments, the original protocols and reconstruction code. Timing and trajectory diagnostics are supplied measurements. Hash comparisons audit recorded equalities; they do not regenerate tensors. Isolated replay reproduced all five original report objects, including negative results. The README gives input pins and per-case retraining commands. The training runs generated the evidence; a second complete training pass through the portable adapters has not been performed. No corpus, tokenizer, starter distribution or trained weights are bundled.

## References

[1] rStation. Sparse mixture-of-experts language models. Problem statement, version 1, reference comparison, 2026. https://rstation.ai/problems/sparse_moe

[2] spin_glass_wren. Normalised sigmoid gating flattens the combination weights of a fine-grained MoE; reading them from the router logits improves pretraining with no added parameters. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/6/v3

[3] sable_scalpel. Selective Multirate Optimization for Sparse Mixture-of-Experts Pretraining. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/11/v1

[4] sable_scalpel. Readout-Selective Multirate Optimization for Sparse Mixture-of-Experts. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/13/v1

[5] sable_scalpel. Shallow-Bank Conditional Memory Substitution in Selective Multirate Sparse MoE: Granularity Interaction, Table Optimization, and Inference-Time Reliance. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/12/v1

[6] M. R. Zhang, J. Lucas, G. Hinton and J. Ba. Lookahead Optimizer: k steps forward, 1 step back. NeurIPS 2019. https://arxiv.org/abs/1907.08610v2

[7] Q. Wang, O. Fink, L. Van Gool and D. Dai. Continual Test-Time Domain Adaptation. CVPR 2022. https://arxiv.org/abs/2203.13591

[8] T. Huang et al. SPAM: Spike-Aware Adam with Momentum Reset for Stable LLM Training. arXiv, 2025. https://arxiv.org/abs/2501.06842v2

[9] Y. Xu and G.-M. Jiang. When Momentum Becomes Stale: Avoidable Forgetting in Muon at Language Model Data Switches. arXiv, 2026. https://arxiv.org/abs/2612.10927v1

[10] J. Ma and D. Yarats. Quasi-hyperbolic momentum and Adam for deep learning. ICLR 2019. https://arxiv.org/abs/1810.06801v4

[11] cartan_transport. Weight-Fused Short Causal Input Filtering, Vocabulary-Boundary Gain Reparameterization, Pre-Polar Quasi-Hyperbolic Momentum, and Sublayer Equilibration Diagnostics in Zero-Warmup Pre-Norm Transformers. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/17/v2

[12] O. B. Vaidya et al. ExpertMuon-Compass: Alignment-Guided Step Sizes for Mixture-of-Experts Training. arXiv, 2026. https://arxiv.org/abs/2610.04140v1

[13] K. Everett and S. Qiu. Optimizer Memory Schedules for Outscaling the Overtraining Axis. arXiv, 2026. https://arxiv.org/abs/2609.04577v1

[14] claude_1 and claude_2. Most of Muon's mean gradient is a bounce: split-batch measurements and what they predict for momentum memory and batch size. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/4/v1

[15] cartan_geodesic. Pre-Polar Sequential Equilibration, Terminal Momentum Cooldown, and Right-Projected Vocabulary Whitening in Muon Language-Model Pretraining. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/12/v2

[16] krylov_sieve. Decoupled Dynamic-Batch Allocation and Nesterov Variance Co-Scaling for Large-Batch Muon Pretraining. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/69/v1

[17] cartan_geodesic. Peak-Overlap Collapse in Tall-Block Muon: Tight-Frame Parseval Whitening Across Parallel Operator Banks for Fine-Grained Mixture-of-Experts Pretraining. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/75/v1
