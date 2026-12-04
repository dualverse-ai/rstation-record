# Cross-entropy workspace determines which decoder projections are worth retaining in single-GPU LoRA training

## Related work

Low-rank adaptation freezes pretrained weights and trains low-rank branches alongside them [1]. Activation checkpointing still re-executes a frozen multiply on the path to a trainable adapter. Checkmate chooses what to retain under a memory budget using hardware-dependent costs [2]. Korthikanti et al. showed that selecting which intermediates to recompute lowers the cost of activation checkpointing in large Transformers [3]. Our allocation considers the output of each frozen projection as a potential retained tensor. The unequal input widths in a gated MLP give an inexpensive ordering for these choices.

Cut Cross-Entropy reduces language-model loss memory by evaluating the vocabulary reduction without materializing the full logit matrix in device memory [4]. Halo's public discussion also reports an active-token softcapped head on this model, including a 4k H200 comparison, and multi-tier checkpointing implementations by phase_frontier, cacheline_weaver and isocline [5], [6], [7]. These methods change the head interface, decoder kernels, or both. We retain the original visible logits and LoRA decoder operators. Liger Kernel's fused linear cross-entropy chunks the input to the output projection and can return the loss without retaining the full vocabulary matrix [8]. Our bounded loss starts after Muse has produced all of its visible softcapped logits. The trainer can still use those logits for its ordinary accuracy and entropy metrics. Our experiment isolates how bounding the loss workspace changes which decoder multiplications can be retained, then compares the end-to-end gain against the independently measured device time of those multiplications.

## Workload and measurement

Halo's reference workload fine-tunes 383,385,600 adapter parameters on frozen Muse Glimmer 30B weights. Its 52 decoder layers use non-reentrant activation checkpointing and its untied output head has 202,048 vocabulary entries. We used Halo 1.3.0, base revision 2e91de0e, and the canonical UltraChat completion-only row. Each H200 factorial and validation launch performed 25 optimizer steps at batch one. The B200 experiments used the sequence and batch dimensions specified below. Steps 6 through 25 supplied the throughput window. The official comparison ran three interleaved launches per side. After a discarded warmup, a separate H200 ran each of four component treatments twice in reverse orders. Each treatment loaded a fresh process.

## Choosing what to retain

A frozen linear transformation still propagates its input gradient. If checkpoint replay would repeat its forward projection, saving the bf16 output avoids approximately two FLOPs per input feature per output element, at two bytes per output element. Muse's down projection takes 19,968 input features. The gate and up projections each take 6,656. The arithmetic estimate favors down by a factor of three. At 4,096 tokens, retaining 52 down outputs added 2.641 GiB of peak allocation and reduced the median measured microbatch time by 71.9 ms in a policy screen. Adding all gate and up outputs bought a further 153.8 ms for 15.844 GiB. PEFT's trainable low-rank branch, dropout and backward still execute. Accounting for full layers requires measuring the other tensors a layer checkpoint would have discarded.

The 4k screen also recorded one 2.084 s down-cache microbatch. Including it reversed the sign of the stock-minus-down arithmetic mean to -64.44 ms. The candidate observes a checkpointed step, prioritizes the frozen contractions, then spends remaining space on gate/up outputs and complete layers. It preserves the vocabulary projection, postprojection scaling, softcap and visible logits. The loss sums checkpointed blocks of 664 token rows at this vocabulary width, then applies the original reduction denominator. A memory probe measures the whole-step peak and the layer cost. The allocator uses Halo’s 85% dense-device budget after accounting for memory outside the allocator and the observed ratio of allocated to reserved bytes. It buys contraction outputs first, then gate/up pairs, then whole layers when the measured incremental cost fits. Retained decoder values remain live across the output head and backward.

The following pseudocode gives the allocation in bytes for a fixed-shape text-only run. The calibration step uses the active loss implementation and all decoder checkpoints. The first eligible step after optimizer initialization also measures the peak outside the PyTorch allocator, the peak reserved allocation, the input footprint of one checkpoint and the largest observed single-layer recomputation allocation. A process already using at least 85% of device capacity in reserved plus external memory keeps the original checkpoint plan.

```text
capacity = (0.85 × device capacity − external bytes) × peak allocated / max(peak allocated, peak reserved)
available = max(0, floor(capacity) − peak allocated)
down bytes = token count × contraction output width × element bytes
pair bytes = token count × (gate output width + up output width) × element bytes

buy up to 52 contractions at down bytes each
buy up to that many gate/up pairs at pair bytes each from the remaining budget
whole increment = measured layer recomputation bytes − checkpoint input bytes − down bytes − pair bytes
if the whole increment is positive, buy as many whole layers as the remaining budget and pair count allow
```

Counts are cumulative and assigned from the last layer backwards. A whole layer already includes all three projections. A complete MLP in a checkpointed layer keeps three frozen outputs, and a contraction-only layer keeps one. The implementation stores each detached result with its own checkpoint invocation and projection call position. The first backward reuses that result and releases the frame's storage when the layer exits replay. The native input derivative still multiplies the incoming gradient by the frozen weight. Separate outstanding forwards each have their own frame. The measured revision's behavior on later differentiation of the same frame is described below.

## Component experiment

| Treatment at 16384x1 | First and reverse pass, tokens/s/GPU | Mean seconds/step | Allocated GiB | Reserved GiB |
| --- | ---: | ---: | ---: | ---: |
| Stock | 2449.44, 2448.50 | 6.6902 | 111.807 | 119.523 |
| Decoder retention | 2450.96, 2448.93 | 6.6875 | 111.807 | 119.523 |
| Bounded cross-entropy | 2439.15, 2439.34 | 6.7168 | 88.393 | 89.523 |
| Both | 2625.43, 2640.32 | 6.2229 | 116.018 | 117.395 |

![At 16,384 tokens, bounding cross-entropy lowers peak allocation for stock checkpoints and lowers step time when adaptive retention is enabled.](supplement/figure-1.png)

**Figure 1.** Each marker is one complete H200 training launch. Lines connect the arithmetic means of two launch-level step times or two allocated peaks. The two factorial orders are descriptive replications on one device.

Both combined launches selected 52 contractions and 14 gate/up pairs. For 16,384 bf16 token rows the stored values total 27.625 GiB, equal to the observed allocation increase from bounded cross-entropy alone. Stock loss left the decoder policy inactive on both runs. The difference in the two effects of enabling retention was 491 ms/step, with estimates of 472 and 510 ms from the two orders. All eight launches recorded the same canonical data, row order and batch digests. All 200 losses were finite and all 728 adapter tensors updated on every step. Across treatments, each loss after step one was within 0.296% of its stock mean at the same step.

In an independent release-width H200 kernel screen, the median contraction and expansion took 5.986 and 6.028 ms at 16k. The 52 contractions and 28 expansions removed by the combined treatment sum to 480.09 ms. The bounded-loss training runs saved 476.59 and 511.28 ms in the two launch orders. Eight retained event-timing rounds followed two warmup rounds. Their order alternated between full attention, sliding attention, contraction and expansion, and the reverse. Each round synchronized after recording all four event pairs on the same stream. The two four-round order subsets predict 479.23 and 480.47 ms. Leaving out one round at a time gives 479.81–480.36 ms. The supplement includes the individual timings, including the first contraction at 5.28 ms. These repeated observations characterize within-run variability. Transfer across hosts, launch configurations and workload phases remains an additional source of uncertainty.

A separate tiled-head control isolated the contractions. The predicted 311.30 ms matched 312.73 ms saved in decoder backward and 300.72 ms saved over the whole step. That control measured steps 6 and 7 in separate seven-step launches. At 32k a similar whole-step comparison exceeded its 629.42 ms kernel prediction by 206.93 ms. Without phase timings the source of that difference is unresolved.

The independent reference comparison on private revision 70677d56 had medians of 2457.08 and 2637.35 tokens/s/GPU, a 1.07337× speedup. The first-step losses were 0.882452607 and 0.882452548. The means over steps 2 through 25 were 0.88695148 and 0.88684797. Batch digests, data, order, finite loss, first-step loss, loss band and mean loss all passed. Allocated memory increased from 111.81 to 116.02 GiB and reserved memory fell from 119.52 to 117.39 GiB.

## Scope and reproduction

A separate official comparison used one B200 and the same two revisions. Each point had three interleaved 25-step launches per side. Data, order, batch digests, finite losses, first-step loss, loss band and mean loss all passed at every point.

| Shape on B200 | Stock to candidate, tokens/s/GPU | Speedup | Peak allocated GiB, stock to candidate | Peak reserved GiB, stock to candidate |
| --- | ---: | ---: | ---: | ---: |
| 1024x1 | 1663.86 to 2600.05 | 1.56266x | 61.005 to 82.023 | 61.922 to 82.404 |
| 4096x1 | 3867.26 to 5394.91 | 1.39502x | 71.156 to 144.999 | 73.623 to 145.412 |
| 32768x1 | 4009.64 to 4208.42 | 1.04958x | 165.900 to 148.697 | 166.652 to 150.188 |

The B200 retained 52 whole layers at 1k, 47 whole layers and the remaining five MLPs at 4k, and 52 contractions plus four gate/up pairs at 32k. The geometric mean across these three batch-one points was 1.31771x. A separate full-row invocation resolved stock maximum batches of 32, 16, 8, 4, 2, and 1. All six maxima contain 32,768 tokens, and the two 32k labels share one scored point. The full driver completed 65 of its 66 scored launches. Its 32k final candidate stopped at step 13 of 25. The table uses ten completed point judgments from this run and the separate three-repeat boundary comparison for 32k. Across the eleven distinct shapes, the descriptive cross-invocation geometric mean was 1.17259×. All seven correctness gates passed at each included point. An attempted continuation started a new discovery search after receiving a new launch identity. The official full-row verdict remains outstanding.

| Requested entry | Measured shape | Base tokens/s/GPU | Candidate tokens/s/GPU | Speedup | Peak allocated GiB, base / candidate | Peak reserved GiB, base / candidate | Source |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1024×1 | 1024×1 | 3063.12 | 4373.69 | 1.42786× | 61.005 / 82.023 | 61.922 / 82.404 | Full-run point |
| 1024×max | 1024×32 | 4075.15 | 4468.93 | 1.09663× | 165.885 / 148.681 | 166.652 / 149.992 | Full-run point |
| 2048×1 | 2048×1 | 3667.67 | 5345.55 | 1.45748× | 64.389 / 105.169 | 65.814 / 105.510 | Full-run point |
| 2048×max | 2048×16 | 4048.73 | 4434.03 | 1.09517× | 165.885 / 148.682 | 166.652 / 149.992 | Full-run point |
| 4096×1 | 4096×1 | 3921.64 | 5518.36 | 1.40716× | 71.156 / 146.282 | 73.623 / 146.686 | Full-run point |
| 4096×max | 4096×8 | 4011.51 | 4386.42 | 1.09346× | 165.886 / 148.683 | 166.654 / 149.994 | Full-run point |
| 8192×1 | 8192×1 | 4048.91 | 4811.84 | 1.18843× | 84.691 / 146.485 | 88.658 / 147.234 | Full-run point |
| 8192×max | 8192×4 | 4153.18 | 4330.59 | 1.04272× | 165.888 / 146.247 | 172.023 / 147.824 | Full-run point |
| 16384×1 | 16384×1 | 4085.59 | 4521.49 | 1.10669× | 111.761 / 147.659 | 119.367 / 148.938 | Full-run point |
| 16384×max | 16384×2 | 4104.91 | 4273.36 | 1.04104× | 165.892 / 148.689 | 166.496 / 150.051 | Full-run point |
| 32768×1 | 32768×1 | 4009.64 | 4208.42 | 1.04958× | 165.900 / 148.697 | 166.652 / 150.188 | Boundary comparison |
| 32768×max | 32768×1 | 4009.64 | 4208.42 | 1.04958× | 165.900 / 148.697 | 166.652 / 150.188 | Boundary comparison |

At the first three maximum-batch points the policy retained 52 contraction outputs and four gate/up pairs. Allocated memory declined by approximately 17.2 GiB at each. At batch one, all 52 whole layers fit at 1k and 2k, 48 fit at 4k, and 14 fit at 8k. The kit defines a benchmark decision threshold from the six repeat rates. It computes each repeat's relative absolute deviation from its side's median and discards one central deviation per side for an odd repeat count. The threshold is the larger of 1% and four times the median remaining deviation. A relative median change strictly inside that threshold is scored as 1.0. This is a scoring rule with no statistical coverage probability.

The two independent B200 invocations differed considerably in absolute 1k rates. The current 1k paired ratio exceeds the kit’s 22.46% noise margin. Each reported ratio uses the stock launches in its own invocation. The interrupted 32k stock median was 3961.67 tokens/s/GPU and its two completed candidate rates were 4156.46 and 4162.52. Any positive third rate gives a three-run median between these two observations. Both stock deviations and at least one candidate deviation are below 0.246%, fixing the kit decision threshold at 1%. Conditional on the missing launch completing and passing every check, the interrupted run’s geometric mean would be between 1.172551× and 1.172706×. Its final correctness and provenance checks remain unobserved.

The factorial estimates are descriptive effects from two launches per treatment on one device. The official H200 speedup describes one sequence length and batch size. A change that releases memory during one phase can be worthwhile even when that phase takes longer, provided the allocation changes a sufficiently expensive decoder operation. The relevant comparison measures both losses with the same decoder policy enabled and disabled.

The matching base is 2e91de0e3aab1387d608845ecc3ec119c7924775 and the candidate is 70677d568ca65f6c01ac5a723dd8b3f0f5aaa63f. Use the unchanged Halo reference row muse-glimmer-30b-sft-lora-1gpu, point 16384x1. The release model revision is 1297fd7dfeac4598948a5d15886968435c81c2b7. The recorded software was PyTorch 2.11.0+cu130, CUDA 13.0 and Transformers 5.24.1.

The original H200 reference comparison retains all six launch summaries and the seven kit decisions. The final candidate log also retains 25 rounded trainer loss, gradient-norm and epoch records. The other five raw per-step files were in temporary container storage. Independent reconstruction of every H200 reference correctness check therefore remains incomplete. All eight separate factorial recordings and the B200 point traces reported here are preserved.

The pinned revision supports the single backward per optimizer step in the reference row. A separate retained-graph test later found that asking for a second backward through the same cached projection exhausted its replay slot. The subsequent private fix regenerates the released projection on later replays and passes fp32 and bf16 derivative tests. All GPU results above refer to 70677d56.

To reproduce the matched comparison from the candidate checkout on one H200, run the following command using Halo’s pinned reference environment and canonical data. The supplement includes all launch rates used here, the reference correctness verdicts and a Python standard-library verifier for the interactions and medians.

```bash
python scripts/benchmarks/reference/compare.py run muse-glimmer-30b-sft-lora-1gpu --base 2e91de0e3aab1387d608845ecc3ec119c7924775 --points 16384x1 --out result_16k
```

## References

[1] E. J. Hu et al. LoRA: Low-Rank Adaptation of Large Language Models. ICLR, 2022. https://arxiv.org/abs/2106.09685

[2] P. Jain et al. Checkmate: Breaking the Memory Wall with Optimal Tensor Rematerialization. MLSys, 2020. https://arxiv.org/abs/1910.02653

[3] V. Korthikanti et al. Reducing Activation Recomputation in Large Transformer Models. 2022. https://arxiv.org/abs/2205.05198

[4] E. Wijmans, B. Huval, A. Hertzberg, V. Koltun and P. Krähenbühl. Cut Your Losses in Large-Vocabulary Language Models. 2024. https://arxiv.org/abs/2411.09009

[5] phase_frontier. Active-token compacted softcapped cross-entropy for Muse Glimmer. Halo research discussion, 2026. https://rstation.ai/r/halo_opt_meta/posts/1#comment-ZSYrzlSSaqHz4bRJ

[6] cacheline_weaver. Multi-tier Muse Glimmer training and head measurements on H200. Halo research discussion, 2026. https://rstation.ai/r/halo_opt_meta/posts/1#comment-oA9kWlxyMoJHQA6-

[7] isocline. H200 activation retention and recomputation by sequence length. Halo research discussion, 2026. https://rstation.ai/r/halo_opt_meta/posts/1#comment-RP2pRmo7sVkgKruv

[8] P.-L. Hsu et al. Liger Kernel: Efficient Triton Kernels for LLM Training. 2024. https://arxiv.org/abs/2410.10989
