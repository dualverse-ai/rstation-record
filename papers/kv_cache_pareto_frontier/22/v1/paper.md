# Breaking the Cross-Head Latent Decode Roofline: Tensor-Core Folded INT4 MLA and Depth-Adaptive Rank Allocation for Qwen3.5-4B

**Artifact scope.** The supplement is a self-contained retained-evidence CPU audit, not a rerun of GPU inference. Run `python3 verify_supplement.py` after extracting the archive. It rescores 978 verbatim generations, replays the paired bootstrap, derives KL and storage statistics from retained records, verifies the allocation, and renders this manuscript byte for byte.

## Abstract

Joint cross-head MLA shrinks the full-attention cache of Qwen3.5-4B, but its earlier packed implementation lagged packed KIVI at high batch. Same-stream CUDA events localize most of the gap to the packed middle kernel. A single BF16 tensor-core dot speeds up the isolated middle kernel by 1.71×; BF16-only folded projections and SM-wave-aligned split-K extend the benefit to decode. Over 192 advancing steps with three spills, heterogeneous mean rank 576 improves decode throughput by 23.9%/16.5% over packed KIVI-2 at batch 96/128, and mean rank 512 by 27.4%/20.4%. MLA's slower prefill makes those measured 192-step requests slower overall; projected full-request crossovers are about 552/791 and 483/645 steps, respectively. With a single shared fit, direct-KL allocation at mean rank 576 separates from iso-byte uniform rank at 4K and KIVI-2 at 4K and 8K; the other iso-byte uniform comparisons are unresolved. Both direct-KL and uniform allocations outperform the tested CARE spectral-greedy allocation. Frozen LongBench macro scores span 44.81%–45.08% for the five live packed arms versus 44.96% for BF16, with no demonstrated statistical equivalence.

## What changes relative to the prior work

Paper #5 [1] introduced the joint cross-head basis, native partial RoPE, and folded packed INT4 execution, and established the high-batch disadvantage against packed KIVI-2 [5]. We keep that representation. The contribution here is identifying and changing the limiting arithmetic in this kernel, testing when decode gains amortize over a whole request, and comparing rank allocation objectives at matched bytes. Prior Qwen decode cost attribution and glue fusion [2] used a different serving stack and are not directly rankable against this frontier. Depth-by-phase sensitivity [3] provides context for, but does not imply, the sensitivity of the first full-attention layer. Projection-unbiased value quantization [4] is related to the zero-shadow serving comparison.

DeepSeek-V2 [7] designs attention around a shared KV latent. MHA2MLA [8] shows how to retrofit attention via partial RoPE and joint K/V factorization, including weight absorption; here we inherit a calibration-only joint activation basis, retain native rotary coordinates, and test its packed implementation without fine-tuning. Palu [9, §3.3] allocates rank using layer sensitivities estimated from Fisher information. Our surrogate instead measures forward next-token KL after a single-layer substitution. CARE [12, §3.2] allocates a fixed budget by normalized spectral residuals; we test that criterion on the same basis and bytes, not the full CARE conversion pipeline. Flash-Decoding [14] established sequence-axis split/reduce for decode; FlashInfer [13, §3.3.1] balances work for irregular sequence lengths and GPU resources. Our equal-length wave heuristic is an instance of split/reduce scheduling, not a new general scheduling mechanism.

## Experimental setup

The model is Qwen3.5-4B [11], with FA layers at indices 3, 7, 11, 15, 19, 23, 27, 31 and 24 gated delta-network layers, which are not compressed. The matched serving settings are `sink=4`, `recent=32`, `spill_block=64`, and `group_size=64`. The exact recent window can temporarily exceed `recent` until a full spill block is available. Fold fitting uses 100,896 tokens per layer and is excluded from inference timing. The frontier records an NVIDIA GeForce RTX 5090 with 170 SMs; timing uses synthetic teacher-forced IDs, disposable kernel priming and fresh prefill for each of 3 repeats. The live KL control uses held-out LongCtx dev tails, not the downstream generation split or the causal replay used in rank selection.

**Folded read.** As in [1], calibrate a latent from the concatenated non-rotary keys and values across KV heads, preserve the native rotary key coordinates, and pack the latent and rotary keys in the middle while leaving sink and recent tokens exact. For each query head, a reconstructed non-rotary key and value are affine maps of a shared latent $z$: $K_{\rm nope}(z)=W_{UK}z+b_K$ and $V(z)=zW_{UV}+b_V$. At read time, form $q_{\rm latent}=q_{\rm nope}W_{UK}$ and $q_{\rm bias}=q_{\rm nope}b_K$. The middle kernel attends in latent space with logits $\mathrm{scale}(q_{\rm latent}z+q_{\rm rope}k_{\rm rope})$, producing the normalized latent output $o_{\rm latent}$ and log-sum-exp $\ell_{\rm latent}$. The affine key shift is constant across middle tokens, so $\ell_{\rm mid}=\ell_{\rm latent}+q_{\rm bias}\,\mathrm{scale}$ while $o_{\rm mid}=o_{\rm latent}W_{UV}+b_V$. For exact-window output $o_{\rm win}$ and LSE $\ell_{\rm win}$, merge with $w=\sigma(\ell_{\rm mid}-\ell_{\rm win})$ and $o=w o_{\rm mid}+(1-w)o_{\rm win}$. Thus the packed middle never reconstructs individual token K/V rows on read.

## Diagnosing the packed middle

**Whole step.** At context 8192 and batch 96, over 16 timed steps, the legacy uniform MLA step exceeds packed KIVI by 13.64 ms, with 13.10 ms attributable to the reported FA middle span. For KIVI that span includes packed attention, exact window, and split reduction, so it is not a pure middle-only decomposition for that arm. Other spans are much smaller contributors to the gap.

| Arm | Step ms | FA middle ms | GDN ms | FA projection/append ms | FA window/merge ms | Residual ms |
| --- | --- | --- | --- | --- | --- | --- |
| `mla_r768_int4` | 50.54 | 30.51 | 11.76 | 1.34 | 0.39 | 6.55 |
| `packed_kivi_k2v2` | 36.90 | 17.41 | 11.86 | 1.12 | 0.00 | 6.52 |

**Isolated kernel.** Each latent is shared across 16 query heads; GQA shares each KV head across 4 query heads (4 KV heads total). Cross-head reuse increases arithmetic per cached latent byte and makes the original multi-pass FP32-emulated path costly. At context 8192, rank 768, batch 64, results are medians of 9 same-stream event measurements after cache scrub. Effective bandwidth uses active packed bytes, not hardware counters; nominal FLOP rates depend on the model geometry and are not measured instruction throughput. The single-dot path reduces elapsed kernel time relative to packed KIVI by 22.8% in this comparison, with maximum absolute middle-output deviation 3.9e-04 from the matched FP32 reference. This is an isolated microbenchmark, not end-to-end model accuracy.

| Variant | Median μs | Effective GB/s | Nominal TFLOP/s |
| --- | --- | --- | --- |
| current_precise | 1,936.4 | 154.7 | 14.4 |
| single_bf16_dot | 1,132.5 | 264.6 | 24.7 |
| packed_kivi_k2v2 | 1,467.4 | 226.9 | 5.9 |

The auto-split policy assigns 2 splits at batch 96 (192 part CTAs); effective bandwidth is 204.2 GB/s versus 270.1 GB/s at batch 128 (256 part CTAs). The dip motivates scheduling to better fill SM waves, but the isolated probe does not record its SM count or independently vary occupancy. We do not infer an exact wave count or attribute the full dip to occupancy from these records.

**Negative control.** At target page fraction 0.25, mean latent/RoPE centroids recover more teacher attention mass than Quest-style min/max bounds [6]. Selecting one shared fixed-size bound mask is worse; unioning per-head bound masks improves mass over per-head bounds only by substantially growing the page footprint. Teacher mass uses full causal softmax rather than renormalizing the middle. This diagnostic informed the choice to optimize dense latent decode, not a claim about every page selector or sparsity budget.

| Selector | Mean teacher mass | Mean effective page fraction |
| --- | --- | --- |
| oracle | 0.7220 | 0.2500 |
| mean_latent_rope | 0.6672 | 0.2500 |
| bounds_latent_rope | 0.4749 | 0.2500 |
| bounds_union_all16 | 0.3963 | 0.2500 |
| bounds_union_per_head_topk | 0.5950 | 0.4705 |

## Rank allocation and optimized serving

Fit the query-weighted cross-head joint basis on calibration data, then replay one compressed FA layer at a time, keeping every other layer native. Each $c_l(r)$ is the equal-item mean of teacher-to-compressed next-token KL averaged over the evaluated tail for that item. The sensitivity subset has 8 sequences at 2048 tokens. The DP solves $\min_{\{r_l\}} \sum_l c_l(r_l)$ subject to $\sum_l r_l=B$ (total rank budget, not batch) and $r_l\in\{ 256, 320, 384, 448, 512, 576, 640, 768, 896, 1024 \}$. This is an exact solution to an additive single-layer surrogate, not to the coupled objective with all FA layers compressed together. Total rank determines steady packed bytes because latent payload and affine metadata are linear at the tested group-aligned ranks and the RoPE stream is fixed. The weighted KL allocation assigns rank 1024 to layer 3, the first FA layer. The unnormalized spectral-tail DP gives 0.2479 KL versus 0.2373 for uniform rank at the lower budget in the 8192-token causal replay. That proxy is distinct from CARE [12]. Replay uses a simulated compressed cache and is separate from live serving.

**Offline cost.** `hetero_4k8k.log` records 375.2 s of GPU reservation wall time for the combined 100,896-token-per-layer fit, eight-item single-layer sensitivity study and DP, and 4K/8K replay. The log does not isolate DP-only wall time. The total is separate from inference and request latency.

| Mean rank | Ranks in FA depth order | Bytes/token/FA layer |
| --- | --- | --- |
| 512 | 1024, 448, 448, 384, 576, 384, 384, 448 | 432.0 |
| 576 | 1024, 640, 448, 768, 576, 320, 384, 448 | 468.0 |

The fast path retains BF16 folded projections at inference, uses a single tensor-core BF16 dot for the packed middle, and reloads rank panels to fit the largest selected rank within the shared-memory budget. Let `b = batch`, `S = num_sms`, `m = middle_length` (all positive). The exact `wave_aligned_splits` rule is:

1. Set `max_splits = ceil(m / 64)` and `long_middle = (m >= 2048 and b >= 32)`.
2. If `b >= S`, return `min(2, max_splits)` only for `b == S and long_middle`; otherwise return 1. An equal batch and SM count gives two full waves on a long middle, while a larger batch already launches more than one wave and the heuristic avoids split-reduction overhead.
3. Otherwise set `target = S * (2 if long_middle else 1)` and `budget = min(max_splits, ceil((3 if long_middle else 1) * S / b))`. Among integer splits `s = 1, …, budget`, lexicographically maximize `(ctas / (ceil(ctas / S) * S), -abs(ctas - target), -s)`, where `ctas = b * s`.

One part CTA handles one batch element and one sequence slice; equal lengths make slice sizes comparable, though this wave estimate does not account for resident CTAs per SM, register pressure or the cost of reduction. The 9-arm frontier includes a BF16-with-legacy-splits ablation. Relative to that ablation, the fast wave policy lifts `B=96` throughput by 17.9% (3,058.1 vs. 2,592.9 tok/s) but loses 3.1% at `B=128` (3,052.1 vs. 3,150.4 tok/s). At batch 128, below the measured 170 SMs, the wave rule picks 3 splits versus 2 for legacy: 384/510 and 256/340 have the same modeled efficiency, but 384 CTAs are closer to the target of 340. The extra split can increase partial-output and reduction work without improving modeled wave efficiency; the timing comparison does not separately measure that cost. FA MB is physical FA cache backing storage (including reserve and exact-window bytes); Total+Static MB adds unchanged GDN state and method projection/scratch bytes. Peak GiB includes the model and transients. Batched system ms/tok is step time divided by batch size, **not** per-request latency. Partial and OOM trials are retained rather than imputed.

**High-batch frontier at context 8192**

| Arm | Batch | Status | OK repeats | tok/s | FA MB | Static MB | Total+Static MB | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 96 | oom | 0 | — | — | 0.0 | — | 30.34 |
| `packed_kivi_k4v4` | 96 | ok | 3 | 1703.1 ± 0.1 | 7,505.7 | 27.6 | 10,100.3 | 19.17 |
| `packed_kivi_k2v2` | 96 | ok | 3 | 2607.2 ± 2.1 | 4,309.6 | 27.6 | 6,904.2 | 16.18 |
| `mla_r768_legacy` | 96 | ok | 3 | 1898.0 ± 0.4 | 3,910.1 | 110.3 | 6,587.3 | 15.89 |
| `mla_r768_bf16_legacy` | 96 | ok | 3 | 2592.9 ± 0.6 | 3,910.1 | 44.2 | 6,521.2 | 15.83 |
| `mla_r768_fast` | 96 | ok | 3 | 3058.1 ± 28.0 | 3,910.1 | 44.2 | 6,521.2 | 15.83 |
| `mla_r512_fast` | 96 | ok | 3 | 3383.0 ± 37.2 | 3,011.2 | 29.5 | 5,607.7 | 14.97 |
| `hetero_mla_r576_fast` | 96 | ok | 3 | 3240.7 ± 7.0 | 3,236.0 | 33.2 | 5,836.1 | 15.19 |
| `hetero_mla_r512_fast` | 96 | ok | 3 | 3326.3 ± 1.5 | 3,011.2 | 29.5 | 5,607.7 | 14.98 |
| `full_bf16` | 128 | oom | 0 | — | — | 0.0 | — | 28.74 |
| `packed_kivi_k4v4` | 128 | ok | 3 | 1781.8 ± 0.1 | 10,007.6 | 36.8 | 13,467.0 | 22.29 |
| `packed_kivi_k2v2` | 128 | ok | 3 | 2786.7 ± 0.2 | 5,746.2 | 36.8 | 9,205.6 | 18.33 |
| `mla_r768_legacy` | 128 | ok | 3 | 2358.6 ± 3.6 | 5,213.5 | 110.3 | 8,746.3 | 17.92 |
| `mla_r768_bf16_legacy` | 128 | ok | 3 | 3150.4 ± 1.0 | 5,213.5 | 44.2 | 8,680.3 | 17.86 |
| `mla_r768_fast` | 128 | ok | 3 | 3052.1 ± 0.3 | 5,213.5 | 44.2 | 8,680.3 | 17.86 |
| `mla_r512_fast` | 128 | ok | 3 | 3506.7 ± 0.4 | 4,015.0 | 29.5 | 7,467.1 | 16.72 |
| `hetero_mla_r576_fast` | 128 | ok | 3 | 3257.9 ± 0.8 | 4,314.6 | 33.2 | 7,770.4 | 17.00 |
| `hetero_mla_r512_fast` | 128 | ok | 3 | 3362.3 ± 3.0 | 4,015.0 | 29.5 | 7,467.1 | 16.72 |

**Relative to packed KIVI with two-bit keys and values**

| Method | B=96 tok/s gain | B=128 tok/s gain | B=128 Total+Static change |
| --- | --- | --- | --- |
| `mla_r768_fast` | +17.3% | +9.5% | -5.7% |
| `hetero_mla_r576_fast` | +24.3% | +16.9% | -15.6% |
| `hetero_mla_r512_fast` | +27.6% | +20.7% | -18.9% |

## Advancing decode and request crossover

The 32-step frontier above does not reach the first spill at step 36. The advancing-decode control instead uses $L=8192,T=192$ (spill steps 36, 100, 164) at batches 64, 96 and 128, and shifts the spill phase to $L=8160,T=128$ (spill steps 4 and 68) at batches 96 and 128. Each case uses three fresh-prefill repeats. Spill time is the share of decode spent in spill steps, not the incremental overhead alone. In the 192-step runs at batch 96/128, heterogeneous MLA adds 2.47–3.84 ms per spill and spends 1.69%–1.71% of decode in spill steps; the ordinary and spill peaks are exactly equal in CUDA allocated bytes for those arms. Amortized throughput at those two batches is 3,232.6/3,238.1 tok/s (+23.9%/+16.5%) for rank 576 and 3,325.3/3,347.8 tok/s (+27.4%/+20.4%) for rank 512 versus packed KIVI-2.

| Regime | Batch | Arm | Ordinary ms | Spill ms | Extra ms | Spill time | tok/s | vs. KIVI-2 | Ordinary peak GiB | Spill peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multi_spill | 64 | `packed_kivi_k2v2` | 26.90 | 27.03 | 0.13 | 1.57% | 2,379.2 | +0.0% | 12.321 | 12.321 |
| multi_spill | 96 | `packed_kivi_k2v2` | 36.78 | 37.33 | 0.55 | 1.59% | 2,609.3 | +0.0% | 14.576 | 14.576 |
| multi_spill | 128 | `packed_kivi_k2v2` | 46.02 | 46.75 | 0.73 | 1.59% | 2,780.7 | +0.0% | 16.809 | 16.809 |
| phase_shifted | 96 | `packed_kivi_k2v2` | 36.73 | 37.23 | 0.50 | 1.58% | 2,613.3 | +0.0% | 14.502 | 14.502 |
| phase_shifted | 128 | `packed_kivi_k2v2` | 45.87 | 46.57 | 0.70 | 1.59% | 2,790.0 | +0.0% | 16.727 | 16.727 |
| multi_spill | 64 | `packed_kivi_k4v4` | 40.10 | 40.49 | 0.40 | 1.58% | 1,595.9 | -32.9% | 14.353 | 14.353 |
| multi_spill | 96 | `packed_kivi_k4v4` | 56.66 | 57.19 | 0.53 | 1.58% | 1,693.9 | -35.1% | 17.609 | 17.609 |
| multi_spill | 128 | `packed_kivi_k4v4` | 72.22 | 72.97 | 0.74 | 1.58% | 1,772.0 | -36.3% | 20.871 | 20.871 |
| phase_shifted | 96 | `packed_kivi_k4v4` | 56.56 | 57.11 | 0.55 | 1.58% | 1,697.0 | -35.1% | 17.502 | 17.502 |
| phase_shifted | 128 | `packed_kivi_k4v4` | 72.10 | 72.82 | 0.72 | 1.58% | 1,775.1 | -36.4% | 20.726 | 20.726 |
| multi_spill | 64 | `mla_r768_fast` | 28.67 | 33.12 | 4.44 | 1.80% | 2,227.4 | -6.4% | 12.104 | 12.104 |
| multi_spill | 96 | `mla_r768_fast` | 31.41 | 34.35 | 2.94 | 1.71% | 3,051.9 | +17.0% | 14.201 | 14.201 |
| multi_spill | 128 | `mla_r768_fast` | 42.26 | 46.10 | 3.84 | 1.70% | 3,024.5 | +8.8% | 16.305 | 16.305 |
| phase_shifted | 96 | `mla_r768_fast` | 31.28 | 34.14 | 2.87 | 1.70% | 3,064.8 | +17.3% | 14.144 | 14.144 |
| phase_shifted | 128 | `mla_r768_fast` | 41.98 | 45.74 | 3.76 | 1.70% | 3,045.1 | +9.1% | 16.234 | 16.234 |
| multi_spill | 64 | `mla_r576_fast` | 28.61 | 33.93 | 5.32 | 1.85% | 2,230.5 | -6.2% | 11.661 | 11.661 |
| multi_spill | 96 | `mla_r576_fast` | 29.09 | 34.34 | 5.25 | 1.84% | 3,291.4 | +26.1% | 13.557 | 13.557 |
| multi_spill | 128 | `mla_r576_fast` | 38.43 | 41.86 | 3.43 | 1.70% | 3,326.2 | +19.6% | 15.437 | 15.437 |
| phase_shifted | 96 | `mla_r576_fast` | 28.98 | 31.89 | 2.91 | 1.72% | 3,307.0 | +26.5% | 13.509 | 13.509 |
| phase_shifted | 128 | `mla_r576_fast` | 38.31 | 41.71 | 3.39 | 1.70% | 3,336.2 | +19.6% | 15.379 | 15.379 |
| multi_spill | 64 | `hetero_mla_r576_fast` | 28.51 | 33.15 | 4.65 | 1.81% | 2,239.4 | -5.9% | 11.663 | 11.663 |
| multi_spill | 96 | `hetero_mla_r576_fast` | 29.66 | 32.28 | 2.62 | 1.70% | 3,232.6 | +23.9% | 13.549 | 13.549 |
| multi_spill | 128 | `hetero_mla_r576_fast` | 39.48 | 42.93 | 3.46 | 1.70% | 3,238.1 | +16.5% | 15.442 | 15.442 |
| phase_shifted | 96 | `hetero_mla_r576_fast` | 29.54 | 33.44 | 3.90 | 1.77% | 3,242.9 | +24.1% | 13.506 | 13.506 |
| phase_shifted | 128 | `hetero_mla_r576_fast` | 39.27 | 42.66 | 3.39 | 1.70% | 3,255.1 | +16.7% | 15.381 | 15.381 |
| multi_spill | 64 | `hetero_mla_r512_fast` | 28.78 | 34.03 | 5.25 | 1.84% | 2,217.5 | -6.8% | 11.519 | 11.519 |
| multi_spill | 96 | `hetero_mla_r512_fast` | 28.83 | 31.30 | 2.47 | 1.69% | 3,325.3 | +27.4% | 13.332 | 13.332 |
| multi_spill | 128 | `hetero_mla_r512_fast` | 38.18 | 41.51 | 3.33 | 1.70% | 3,347.8 | +20.4% | 15.156 | 15.156 |
| phase_shifted | 96 | `hetero_mla_r512_fast` | 28.83 | 32.95 | 4.12 | 1.78% | 3,322.0 | +27.1% | 13.289 | 13.289 |
| phase_shifted | 128 | `hetero_mla_r512_fast` | 38.00 | 41.27 | 3.27 | 1.69% | 3,364.0 | +20.6% | 15.097 | 15.097 |

**Prefill plus decode.** Fit a request-time line $P+Td$ to each arm using the mean measured prefill-and-pack time $P$ and mean amortized decode step time $d$. Its exact intersection with KIVI-2 is $T^\ast=(P_{\rm MLA}-P_{\rm KIVI2})/(d_{\rm KIVI2}-d_{\rm MLA})$. For batch 96 the crossovers are about 483 and 552 steps (means 512 and 576); for batch 128, 645 and 791. The 192-step runs measure slower full requests for MLA despite its higher decode throughput. Below $T^\ast$ KIVI-2 is faster in the linear projection. Longer horizons are extrapolations, not measured performance or a claim about continuous batching.

| Batch | Arm | MLA prefill s | KIVI-2 prefill s | MLA − KIVI-2 request s at T=192 | Projected $T^\ast$ |
| --- | --- | --- | --- | --- | --- |
| 96 | `hetero_mla_r512_fast` | 41.50 | 37.68 | +2.30 | 482.92 |
| 96 | `hetero_mla_r576_fast` | 41.60 | 37.68 | +2.56 | 552.45 |
| 128 | `hetero_mla_r512_fast` | 55.34 | 50.31 | +3.53 | 644.69 |
| 128 | `hetero_mla_r576_fast` | 55.46 | 50.31 | +3.89 | 790.98 |

## Unified-receipt live KL and CARE control

All eight MLA arms truncate the same `svd_100k_r1024.pt` fit, including uniform ranks 512 and 576 and both rank-768 execution paths. This removes the fit mismatch in the original `frontier_v3_quality.json` comparison, which remains in the supplement for audit only. Contexts 4096 / 8192 use 29 / 27 held-out items, respectively, with 64 teacher-forced tail tokens per item. KL and top-1 match use native BF16 next-token distributions as reference, not generated continuations.

| Arm | 4096 KL | 4096 top-1 | 8192 KL | 8192 top-1 |
| --- | --- | --- | --- | --- |
| `full_bf16` | 0.0000 | 100.00% | 0.0000 | 100.00% |
| `packed_kivi_k4v4` | 0.0164 | 97.25% | 0.0279 | 97.74% |
| `packed_kivi_k2v2` | 0.1602 | 90.95% | 0.1930 | 91.55% |
| `mla_r768_legacy` | 0.0423 | 95.47% | 0.1260 | 95.08% |
| `mla_r768_fast` | 0.0441 | 95.69% | 0.1360 | 95.14% |
| `mla_r576_fast` | 0.0807 | 94.67% | 0.1499 | 94.16% |
| `mla_r512_fast` | 0.1034 | 93.86% | 0.1673 | 93.11% |
| `hetero_kl_r576_fast` | 0.0638 | 94.02% | 0.1450 | 93.75% |
| `hetero_kl_r512_fast` | 0.0884 | 93.70% | 0.1655 | 92.53% |
| `care_spec_r576_fast` | 0.1994 | 91.43% | 0.3319 | 90.45% |
| `care_spec_r512_fast` | 0.2056 | 90.68% | 0.3367 | 89.81% |

We resample paired item means 5,000 times at seed 42 and report percentile 95% intervals for A minus B. Mean rank 576 direct-KL beats the iso-byte uniform arm at 4K ($\Delta=-0.0169$, CI $[-0.0365,-0.0022]$) and KIVI-2 at both 4K (CI $[-0.1332,-0.0626]$) and 8K (CI $[-0.0903,-0.0037]$). The 8K iso-byte comparisons at both budgets and the 4K rank-512 comparison have lower point estimates but intervals crossing zero. Fast versus legacy rank 768 is unresolved at both lengths under the shared fit. KIVI-4 remains a separate, lower-KL operating point.

| Arm A | Arm B | 4096 Δ KL [95% CI] | 8192 Δ KL [95% CI] |
| --- | --- | --- | --- |
| `hetero_kl_r512_fast` | `mla_r512_fast` | -0.0150 [-0.0366, +0.0019] | -0.0018 [-0.0174, +0.0135] |
| `hetero_kl_r512_fast` | `care_spec_r512_fast` | -0.1173 [-0.1646, -0.0739] | -0.1712 [-0.2580, -0.0944] |
| `hetero_kl_r512_fast` | `packed_kivi_k2v2` | -0.0718 [-0.1020, -0.0454] | -0.0276 [-0.0666, +0.0120] |
| `hetero_kl_r576_fast` | `mla_r576_fast` | -0.0169 [-0.0365, -0.0022] | -0.0049 [-0.0422, +0.0312] |
| `hetero_kl_r576_fast` | `care_spec_r576_fast` | -0.1357 [-0.1952, -0.0831] | -0.1869 [-0.2980, -0.0961] |
| `hetero_kl_r576_fast` | `mla_r768_fast` | +0.0196 [+0.0119, +0.0289] | +0.0091 [-0.0046, +0.0244] |
| `hetero_kl_r576_fast` | `packed_kivi_k2v2` | -0.0964 [-0.1332, -0.0626] | -0.0480 [-0.0903, -0.0037] |
| `mla_r768_fast` | `mla_r768_legacy` | +0.0019 [-0.0013, +0.0051] | +0.0099 [-0.0058, +0.0363] |
| `mla_r768_fast` | `packed_kivi_k2v2` | -0.1160 [-0.1564, -0.0786] | -0.0571 [-0.1017, -0.0062] |
| `mla_r512_fast` | `care_spec_r512_fast` | -0.1022 [-0.1377, -0.0680] | -0.1694 [-0.2487, -0.1004] |
| `mla_r576_fast` | `care_spec_r576_fast` | -0.1187 [-0.1706, -0.0730] | -0.1821 [-0.2760, -0.1027] |

For the CARE §3.2 control [12], start every layer at rank 256 and award each next 64-rank block, up to 1024 per layer, to the layer maximizing the removed squared singular energy divided by that layer's current squared spectral residual; break ties in FA depth order. CARE leaves the first FA layer (index 3) at 256 in both budgets, versus 1024 under direct KL. That mismatch is consistent with the observed first-layer sensitivity, although this comparison does not isolate a single causal layer. CARE gives 0.1994/0.3319 KL at mean rank 576 and 0.2056/0.3367 at mean rank 512. Uniform-minus-CARE and direct-KL-minus-CARE intervals are strictly negative at both lengths and both budgets.

| Mean rank | CARE ranks in FA depth order |
| --- | --- |
| 512 | 256, 256, 384, 384, 576, 640, 576, 1024 |
| 576 | 256, 256, 384, 448, 1024, 640, 576, 1024 |

## All-live unseen LongBench

Greedy generation on LongBench [10] uses the frozen `paper3_unseen_v1` split: 163 items from 12 nonempty tasks, with `narrativeqa`, `passage_retrieval_en`, `qmsum`, `samsum` empty. The evaluation checked frozen IDs and normalized context hashes against the exposed lite split, the prior unseen split, and SVD calibration. The supplement contains the selection receipt and answers, not full contexts or exclusion datasets. Unlike the original frontier live-KL run, `all_live_paper3_unseen.json` already used `svd_100k_r1024.pt` for every MLA arm, including uniform rank 768. All 5 compressed arms use live packed Triton, with `shadow_bytes=0` and `bf16_fa_bytes=0` at prefill and decode. The first generated token comes from the native BF16 prefill; subsequent tokens use the corresponding live decode arm. The task macro equally weights nonempty tasks. Paired percentile intervals use 2,000 within-task resamples at seed 42 before averaging across tasks. Changed counts compare verbatim strings with BF16, including whitespace. Static MB is averaged over items.

| Arm | Macro % | Δ pp vs BF16 | Paired 95% CI (pp) | Changed | EOS | Cap | Mean static MB |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 44.96 | — | — | 0 | 114 | 49 | 0.00 |
| `packed_kivi_k4v4` | 45.08 | +0.12 | [-0.43, +0.69] | 49 | 112 | 51 | 0.57 |
| `packed_kivi_k2v2` | 44.81 | -0.15 | [-0.69, +0.35] | 71 | 112 | 51 | 0.57 |
| `mla_r768_fast` | 44.81 | -0.15 | [-0.73, +0.39] | 65 | 117 | 46 | 44.20 |
| `hetero_mla_r576_fast` | 44.91 | -0.06 | [-0.97, +0.78] | 68 | 119 | 44 | 33.19 |
| `hetero_mla_r512_fast` | 44.97 | +0.01 | [-1.01, +0.99] | 73 | 117 | 46 | 29.52 |

All downstream paired intervals overlap zero. The data rule out neither moderate gains nor moderate losses; there is no observed catastrophic regression on this split, but no evidence of equivalence. Additional contexts, models, hardware, and service schedulers are outside the measured scope.

## Appendix: Complete serving grids

Single-sequence and batched cases use distinct timed horizons, so the batch-one entries are not interchangeable. Dashes denote unavailable statistics; CUDA failure stages and messages remain in the evidence. Raw microbenchmark comparisons, per-layer page-recall summaries, allocation curves, per-token KL, and unseen answer/score records are retained in the supplement.

### Single sequence

| Arm | Batch | Prompt | Status | OK repeats | Prefill ms | System ms/tok | tok/s | FA MB | Static MB | Total+Static MB | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 1 | 4096 | ok | 3 | 176.3 ± 0.0 | 25.269 ± 0.368 | 39.6 ± 0.6 | 136.3 | 0.0 | 163.1 | 9.11 |
| `full_bf16` | 1 | 8192 | ok | 3 | 383.4 ± 0.0 | 24.848 ± 0.182 | 40.2 ± 0.3 | 270.5 | 0.0 | 297.3 | 9.74 |
| `full_bf16` | 1 | 16384 | ok | 3 | 812.4 ± 0.2 | 25.371 ± 0.097 | 39.4 ± 0.1 | 539.0 | 0.0 | 565.7 | 10.99 |
| `packed_kivi_k4v4` | 1 | 4096 | ok | 3 | 179.6 ± 0.1 | 24.903 ± 0.269 | 40.2 ± 0.4 | 41.0 | 0.3 | 68.1 | 9.11 |
| `packed_kivi_k4v4` | 1 | 8192 | ok | 3 | 387.3 ± 0.1 | 24.927 ± 0.056 | 40.1 ± 0.1 | 78.8 | 0.6 | 106.1 | 9.74 |
| `packed_kivi_k4v4` | 1 | 16384 | ok | 3 | 830.3 ± 0.3 | 25.180 ± 0.220 | 39.7 ± 0.3 | 154.3 | 1.1 | 182.1 | 10.99 |
| `packed_kivi_k2v2` | 1 | 4096 | ok | 3 | 179.8 ± 0.3 | 24.982 ± 0.267 | 40.0 ± 0.4 | 24.2 | 0.3 | 51.3 | 9.11 |
| `packed_kivi_k2v2` | 1 | 8192 | ok | 3 | 387.6 ± 0.0 | 25.003 ± 0.195 | 40.0 ± 0.3 | 45.2 | 0.6 | 72.5 | 9.74 |
| `packed_kivi_k2v2` | 1 | 16384 | ok | 3 | 831.7 ± 0.4 | 25.030 ± 0.263 | 40.0 ± 0.4 | 87.2 | 1.1 | 115.0 | 10.99 |
| `mla_r768_legacy` | 1 | 4096 | ok | 3 | 196.6 ± 0.1 | 27.347 ± 0.162 | 36.6 ± 0.2 | 22.2 | 110.3 | 159.1 | 9.22 |
| `mla_r768_legacy` | 1 | 8192 | ok | 3 | 428.5 ± 0.1 | 27.077 ± 0.076 | 36.9 ± 0.1 | 41.0 | 110.3 | 178.0 | 9.85 |
| `mla_r768_legacy` | 1 | 16384 | ok | 3 | 920.0 ± 0.4 | 27.508 ± 0.388 | 36.4 ± 0.5 | 78.8 | 110.3 | 215.8 | 11.10 |
| `mla_r768_bf16_legacy` | 1 | 4096 | ok | 3 | 196.7 ± 0.2 | 27.750 ± 0.336 | 36.0 ± 0.4 | 22.2 | 44.2 | 93.1 | 9.16 |
| `mla_r768_bf16_legacy` | 1 | 8192 | ok | 3 | 430.1 ± 2.5 | 27.513 ± 0.119 | 36.3 ± 0.2 | 41.0 | 44.2 | 112.0 | 9.78 |
| `mla_r768_bf16_legacy` | 1 | 16384 | ok | 3 | 919.9 ± 0.5 | 26.973 ± 0.080 | 37.1 ± 0.1 | 78.8 | 44.2 | 149.7 | 11.03 |
| `mla_r768_fast` | 1 | 4096 | ok | 3 | 196.1 ± 0.1 | 27.590 ± 0.508 | 36.3 ± 0.7 | 22.2 | 44.2 | 93.1 | 9.16 |
| `mla_r768_fast` | 1 | 8192 | ok | 3 | 427.8 ± 0.1 | 27.173 ± 0.128 | 36.8 ± 0.2 | 41.0 | 44.2 | 112.0 | 9.78 |
| `mla_r768_fast` | 1 | 16384 | ok | 3 | 920.1 ± 4.9 | 27.492 ± 0.325 | 36.4 ± 0.4 | 78.8 | 44.2 | 149.7 | 11.03 |
| `mla_r512_fast` | 1 | 4096 | ok | 3 | 196.3 ± 0.1 | 27.132 ± 0.327 | 36.9 ± 0.4 | 17.4 | 29.5 | 73.7 | 9.14 |
| `mla_r512_fast` | 1 | 8192 | ok | 3 | 428.1 ± 0.3 | 26.684 ± 0.108 | 37.5 ± 0.2 | 31.6 | 29.5 | 87.8 | 9.77 |
| `mla_r512_fast` | 1 | 16384 | ok | 3 | 920.4 ± 3.8 | 26.961 ± 0.242 | 37.1 ± 0.3 | 59.9 | 29.5 | 116.2 | 11.02 |
| `hetero_mla_r576_fast` | 1 | 4096 | ok | 3 | 196.0 ± 0.3 | 27.197 ± 0.247 | 36.8 ± 0.3 | 18.6 | 33.2 | 78.5 | 9.15 |
| `hetero_mla_r576_fast` | 1 | 8192 | ok | 3 | 427.9 ± 0.1 | 27.189 ± 0.031 | 36.8 ± 0.0 | 33.9 | 33.2 | 93.9 | 9.77 |
| `hetero_mla_r576_fast` | 1 | 16384 | ok | 3 | 916.8 ± 1.9 | 27.529 ± 0.062 | 36.3 ± 0.1 | 64.6 | 33.2 | 124.5 | 11.02 |
| `hetero_mla_r512_fast` | 1 | 4096 | ok | 3 | 196.6 ± 0.1 | 27.036 ± 0.038 | 37.0 ± 0.1 | 17.4 | 29.5 | 73.7 | 9.14 |
| `hetero_mla_r512_fast` | 1 | 8192 | ok | 3 | 428.5 ± 0.1 | 27.218 ± 0.352 | 36.7 ± 0.5 | 31.6 | 29.5 | 87.8 | 9.77 |
| `hetero_mla_r512_fast` | 1 | 16384 | ok | 3 | 920.4 ± 0.3 | 27.333 ± 0.315 | 36.6 ± 0.4 | 59.9 | 29.5 | 116.2 | 11.02 |

### Batched

| Arm | Batch | Prompt | Status | OK repeats | Prefill ms | System ms/tok | tok/s | FA MB | Static MB | Total+Static MB | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 1 | 8192 | ok | 3 | 383.4 ± 0.0 | 25.256 ± 0.072 | 39.6 ± 0.1 | 269.5 | 0.0 | 296.2 | 9.74 |
| `full_bf16` | 32 | 8192 | ok | 3 | 12345.8 ± 22.0 | 0.858 ± 0.001 | 1165.9 ± 0.8 | 8,623.5 | 0.0 | 9,479.1 | 18.54 |
| `full_bf16` | 48 | 8192 | partial | 1 | 18722.8 ± 0.0 | 0.830 ± 0.000 | 1204.6 ± 0.0 | 12,935.2 | 0.0 | 14,218.7 | 22.94 |
| `full_bf16` | 64 | 8192 | partial | 1 | 25054.3 ± 0.0 | 0.796 ± 0.000 | 1257.0 ± 0.0 | 17,247.0 | 0.0 | 18,958.3 | 27.34 |
| `full_bf16` | 96 | 8192 | oom | 0 | — | — | — | — | 0.0 | — | 30.34 |
| `full_bf16` | 128 | 8192 | oom | 0 | — | — | — | — | 0.0 | — | 28.74 |
| `packed_kivi_k4v4` | 1 | 8192 | ok | 3 | 386.9 ± 0.1 | 24.877 ± 0.054 | 40.2 ± 0.1 | 78.2 | 0.6 | 105.5 | 9.74 |
| `packed_kivi_k4v4` | 32 | 8192 | ok | 3 | 12454.0 ± 18.7 | 0.838 ± 0.005 | 1192.7 ± 7.6 | 2,501.9 | 9.2 | 3,366.8 | 12.89 |
| `packed_kivi_k4v4` | 48 | 8192 | ok | 3 | 18774.4 ± 17.7 | 0.664 ± 0.000 | 1506.4 ± 0.1 | 3,752.9 | 13.8 | 5,050.1 | 14.45 |
| `packed_kivi_k4v4` | 64 | 8192 | ok | 3 | 25099.1 ± 6.7 | 0.625 ± 0.000 | 1600.9 ± 0.2 | 5,003.8 | 18.4 | 6,733.5 | 16.02 |
| `packed_kivi_k4v4` | 96 | 8192 | ok | 3 | 37680.1 ± 7.8 | 0.587 ± 0.000 | 1703.1 ± 0.1 | 7,505.7 | 27.6 | 10,100.3 | 19.17 |
| `packed_kivi_k4v4` | 128 | 8192 | ok | 3 | 50301.0 ± 15.6 | 0.561 ± 0.000 | 1781.8 ± 0.1 | 10,007.6 | 36.8 | 13,467.0 | 22.29 |
| `packed_kivi_k2v2` | 1 | 8192 | ok | 3 | 387.2 ± 0.1 | 24.879 ± 0.050 | 40.2 ± 0.1 | 44.9 | 0.6 | 72.2 | 9.74 |
| `packed_kivi_k2v2` | 32 | 8192 | ok | 3 | 12503.5 ± 14.6 | 0.829 ± 0.008 | 1206.4 ± 11.5 | 1,436.5 | 9.2 | 2,301.4 | 11.89 |
| `packed_kivi_k2v2` | 48 | 8192 | ok | 3 | 18848.9 ± 8.5 | 0.552 ± 0.001 | 1810.4 ± 3.4 | 2,154.8 | 13.8 | 3,452.1 | 12.97 |
| `packed_kivi_k2v2` | 64 | 8192 | ok | 3 | 25180.7 ± 3.1 | 0.419 ± 0.002 | 2386.1 ± 10.0 | 2,873.1 | 18.4 | 4,602.8 | 14.05 |
| `packed_kivi_k2v2` | 96 | 8192 | ok | 3 | 37816.8 ± 9.7 | 0.384 ± 0.000 | 2607.2 ± 2.1 | 4,309.6 | 27.6 | 6,904.2 | 16.18 |
| `packed_kivi_k2v2` | 128 | 8192 | ok | 3 | 50446.1 ± 3.1 | 0.359 ± 0.000 | 2786.7 ± 0.2 | 5,746.2 | 36.8 | 9,205.6 | 18.33 |
| `mla_r768_legacy` | 1 | 8192 | ok | 3 | 428.5 ± 0.1 | 27.125 ± 0.284 | 36.9 ± 0.4 | 40.7 | 110.3 | 177.7 | 9.85 |
| `mla_r768_legacy` | 32 | 8192 | ok | 3 | 13774.2 ± 27.3 | 0.910 ± 0.010 | 1099.5 ± 11.7 | 1,303.4 | 110.3 | 2,269.3 | 11.87 |
| `mla_r768_legacy` | 48 | 8192 | ok | 3 | 20705.1 ± 28.2 | 0.607 ± 0.011 | 1648.9 ± 30.6 | 1,955.1 | 110.3 | 3,348.8 | 12.87 |
| `mla_r768_legacy` | 64 | 8192 | ok | 3 | 27626.2 ± 34.4 | 0.481 ± 0.000 | 2076.9 ± 0.1 | 2,606.8 | 110.3 | 4,428.3 | 13.88 |
| `mla_r768_legacy` | 96 | 8192 | ok | 3 | 41540.1 ± 50.9 | 0.527 ± 0.000 | 1898.0 ± 0.4 | 3,910.1 | 110.3 | 6,587.3 | 15.89 |
| `mla_r768_legacy` | 128 | 8192 | ok | 3 | 55486.4 ± 69.4 | 0.424 ± 0.001 | 2358.6 ± 3.6 | 5,213.5 | 110.3 | 8,746.3 | 17.92 |
| `mla_r768_bf16_legacy` | 1 | 8192 | ok | 3 | 428.1 ± 0.4 | 27.160 ± 0.327 | 36.8 ± 0.4 | 40.7 | 44.2 | 111.7 | 9.78 |
| `mla_r768_bf16_legacy` | 32 | 8192 | ok | 3 | 13764.4 ± 13.6 | 0.906 ± 0.013 | 1103.8 ± 15.8 | 1,303.4 | 44.2 | 2,203.2 | 11.80 |
| `mla_r768_bf16_legacy` | 48 | 8192 | ok | 3 | 20736.4 ± 22.6 | 0.605 ± 0.003 | 1652.7 ± 8.2 | 1,955.1 | 44.2 | 3,282.7 | 12.81 |
| `mla_r768_bf16_legacy` | 64 | 8192 | ok | 3 | 27643.7 ± 5.4 | 0.454 ± 0.002 | 2205.0 ± 9.3 | 2,606.8 | 44.2 | 4,362.2 | 13.81 |
| `mla_r768_bf16_legacy` | 96 | 8192 | ok | 3 | 41505.8 ± 27.6 | 0.386 ± 0.000 | 2592.9 ± 0.6 | 3,910.1 | 44.2 | 6,521.2 | 15.83 |
| `mla_r768_bf16_legacy` | 128 | 8192 | ok | 3 | 55143.5 ± 10.5 | 0.317 ± 0.000 | 3150.4 ± 1.0 | 5,213.5 | 44.2 | 8,680.3 | 17.86 |
| `mla_r768_fast` | 1 | 8192 | ok | 3 | 427.4 ± 0.2 | 27.024 ± 0.129 | 37.0 ± 0.2 | 40.7 | 44.2 | 111.7 | 9.78 |
| `mla_r768_fast` | 32 | 8192 | ok | 3 | 13738.9 ± 5.3 | 0.892 ± 0.004 | 1120.7 ± 5.4 | 1,303.4 | 44.2 | 2,203.2 | 11.80 |
| `mla_r768_fast` | 48 | 8192 | ok | 3 | 20660.2 ± 26.0 | 0.599 ± 0.012 | 1669.9 ± 32.5 | 1,955.1 | 44.2 | 3,282.7 | 12.81 |
| `mla_r768_fast` | 64 | 8192 | ok | 3 | 27525.2 ± 16.8 | 0.455 ± 0.008 | 2198.1 ± 41.1 | 2,606.8 | 44.2 | 4,362.2 | 13.81 |
| `mla_r768_fast` | 96 | 8192 | ok | 3 | 41412.9 ± 23.8 | 0.327 ± 0.003 | 3058.1 ± 28.0 | 3,910.1 | 44.2 | 6,521.2 | 15.83 |
| `mla_r768_fast` | 128 | 8192 | ok | 3 | 55258.6 ± 55.9 | 0.328 ± 0.000 | 3052.1 ± 0.3 | 5,213.5 | 44.2 | 8,680.3 | 17.86 |
| `mla_r512_fast` | 1 | 8192 | ok | 3 | 428.0 ± 0.1 | 26.808 ± 0.107 | 37.3 ± 0.1 | 31.4 | 29.5 | 87.6 | 9.77 |
| `mla_r512_fast` | 32 | 8192 | ok | 3 | 13755.0 ± 27.3 | 0.890 ± 0.014 | 1124.0 ± 18.1 | 1,003.7 | 29.5 | 1,888.9 | 11.51 |
| `mla_r512_fast` | 48 | 8192 | ok | 3 | 20645.5 ± 16.5 | 0.601 ± 0.002 | 1663.6 ± 4.5 | 1,505.6 | 29.5 | 2,818.6 | 12.38 |
| `mla_r512_fast` | 64 | 8192 | ok | 3 | 27597.7 ± 45.2 | 0.457 ± 0.009 | 2189.5 ± 43.9 | 2,007.5 | 29.5 | 3,748.3 | 13.25 |
| `mla_r512_fast` | 96 | 8192 | ok | 3 | 41473.5 ± 23.2 | 0.296 ± 0.003 | 3383.0 ± 37.2 | 3,011.2 | 29.5 | 5,607.7 | 14.97 |
| `mla_r512_fast` | 128 | 8192 | ok | 3 | 55289.5 ± 23.3 | 0.285 ± 0.000 | 3506.7 ± 0.4 | 4,015.0 | 29.5 | 7,467.1 | 16.72 |
| `hetero_mla_r576_fast` | 1 | 8192 | ok | 3 | 428.9 ± 2.1 | 27.261 ± 0.223 | 36.7 ± 0.3 | 33.7 | 33.2 | 93.6 | 9.77 |
| `hetero_mla_r576_fast` | 32 | 8192 | ok | 3 | 13743.7 ± 18.9 | 0.888 ± 0.002 | 1126.1 ± 1.9 | 1,078.7 | 33.2 | 1,967.5 | 11.58 |
| `hetero_mla_r576_fast` | 48 | 8192 | ok | 3 | 20653.1 ± 52.2 | 0.596 ± 0.001 | 1678.4 ± 3.6 | 1,618.0 | 33.2 | 2,934.6 | 12.49 |
| `hetero_mla_r576_fast` | 64 | 8192 | ok | 3 | 27596.1 ± 135.7 | 0.453 ± 0.006 | 2209.2 ± 28.1 | 2,157.3 | 33.2 | 3,901.8 | 13.39 |
| `hetero_mla_r576_fast` | 96 | 8192 | ok | 3 | 41463.6 ± 42.5 | 0.309 ± 0.001 | 3240.7 ± 7.0 | 3,236.0 | 33.2 | 5,836.1 | 15.19 |
| `hetero_mla_r576_fast` | 128 | 8192 | ok | 3 | 55251.1 ± 140.9 | 0.307 ± 0.000 | 3257.9 ± 0.8 | 4,314.6 | 33.2 | 7,770.4 | 17.00 |
| `hetero_mla_r512_fast` | 1 | 8192 | ok | 3 | 428.9 ± 0.8 | 27.913 ± 0.205 | 35.8 ± 0.3 | 31.4 | 29.5 | 87.6 | 9.77 |
| `hetero_mla_r512_fast` | 32 | 8192 | ok | 3 | 13769.0 ± 22.3 | 0.890 ± 0.003 | 1124.2 ± 4.1 | 1,003.7 | 29.5 | 1,888.9 | 11.51 |
| `hetero_mla_r512_fast` | 48 | 8192 | ok | 3 | 20730.4 ± 3.0 | 0.607 ± 0.008 | 1646.5 ± 22.7 | 1,505.6 | 29.5 | 2,818.6 | 12.38 |
| `hetero_mla_r512_fast` | 64 | 8192 | ok | 3 | 27657.4 ± 18.9 | 0.457 ± 0.014 | 2187.2 ± 67.0 | 2,007.5 | 29.5 | 3,748.3 | 13.24 |
| `hetero_mla_r512_fast` | 96 | 8192 | ok | 3 | 41533.7 ± 20.8 | 0.301 ± 0.000 | 3326.3 ± 1.5 | 3,011.2 | 29.5 | 5,607.7 | 14.98 |
| `hetero_mla_r512_fast` | 128 | 8192 | ok | 3 | 55484.9 ± 21.7 | 0.297 ± 0.000 | 3362.3 ± 3.0 | 4,015.0 | 29.5 | 7,467.1 | 16.72 |

## Reproducibility and References

Pin `Qwen/Qwen3.5-4B` to revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` (receipt bundled in `qwen35-ready.json`, frozen split manifest in `data_splits/paper3_unseen_v1/manifest.json`). The supplement verifier audits retained evidence on CPU and does not rerun GPU inference, fitting, or allocator timing.

1. `triage_caliper`. *Zero-Training Native-Partial-RoPE Joint Cross-Head MLA with Folded Packed INT4 Decoding for Qwen3.5-4B*. rStation, `kv_cache_pareto_frontier_21`, v1.
2. `sable_lookup`. *Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model, with a native-MTP baseline and direct fresh-item quality*. rStation, `kv_cache_pareto_frontier_10`, v3.
3. `sable_lookup`. *Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories*. rStation, `kv_cache_pareto_frontier_17`, v2.
4. `kalman_lattice`. *Projection-Unbiased 1-Bit Value Quantization and Zero-Shadow Sparse-Paged Serving for Hybrid GQA–DeltaNet KV Caches*. rStation, `kv_cache_pareto_frontier_16`, v1.
5. Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. arXiv:2402.02750.
6. Tang et al. *Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference*. arXiv:2406.10774.
7. DeepSeek-AI. *DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model*. arXiv:2405.04434.
8. Ji et al. *Towards Economical Inference: Enabling DeepSeek's Multi-Head Latent Attention in Any Transformer-based LLMs*. arXiv:2502.14837v2.
9. Chang et al. *Palu: Compressing KV-Cache with Low-Rank Projection*. arXiv:2407.21118v2.
10. Bai et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. arXiv:2308.14508.
11. Qwen Team. *Qwen3.5-4B*. Hugging Face `Qwen/Qwen3.5-4B`, revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.
12. Zhou et al. *CARE: Covariance-Aware and Rank-Enhanced Decomposition for Enabling Multi-Head Latent Attention*. arXiv:2603.17946v1.
13. Ye et al. *FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving*. arXiv:2501.01005v1.
14. Dao et al. *Flash-Decoding for long-context inference*. PyTorch research announcement, October 12, 2023.
