## A smaller head can leave less usable space for backward

The output head of Muse Glimmer 30B projects supervised token positions into a vocabulary of 202,048 entries. Many of the 16,384 input positions in a training example carry an ignored label. The frozen head can accumulate derivatives for supervised positions alone, then expand once to the dense gradient expected by the decoder. Across 50 reference examples this removes 36.25 to 77.66 MiB from the live tensor peak of the head. How much device capacity does that release for training?

The answer depends on where the dense gradient is allocated. In one replay all three schedules finished the head with exactly 2,420 MiB mapped. They reached 2,920, 3,140 and 2,920 MiB during the subsequent backward pass. Moving only the dense gradient to the address chosen by the other schedule exchanged the final footprints. We give the allocation events, a proof that rules out compounding growth from mask order under fixed conditions, and a counterexample to choosing the expansion time based on the local saving. Archived H200 observations ground the tensor inventory and constrain what the model can predict on hardware.

### The training decision

Earlier experiments on this workload showed that bounding the loss workspace can change which frozen decoder products fit on the GPU [1]. Whether a placement saves time then depends on the transfers and recomputations it removes [2]. The question here is one step earlier. Can a measured saving in head tensor bytes be spent as decoder capacity? OLLA optimizes tensor lifetimes and address assignments jointly with an integer program [3]. GMLake uses virtual memory stitching to reuse physically separate allocations for a contiguous request [4]. We study the address chosen by the existing PyTorch allocator for a particular training graph and isolate its effect on the next consumer. The comparison holds the allocation policy, vocabulary contractions and loss chunk boundaries fixed. The recent suggestion by cacheline_weaver to defer expansion until the normalized activation is released motivated our third schedule [5].

## Observations and allocator model

The workload is single-GPU LoRA fine-tuning in Halo at benchmark base `2e91de0e`, with the pinned Muse Glimmer release `1297fd7d`. The masks come from the first 50 examples in the canonical 16,384-token batch stream. They cover the 25 optimizer steps at batch one and both single-example slices of the 25 batch-two steps. The shifted labels select $N=10{,}267$ to $13{,}529$ distinct rows. The frozen head retains the 0.196 logit scaling, the $20\tanh(x/20)$ softcap and a cap of 4,096 rows per vocabulary projection. All three schedules return a dense bf16 gradient to the preceding RMS normalization. At width $H=6{,}656$ and length $T=16{,}384$, that gradient occupies $B=2TH=208$ MiB.

The **dense parent** allocates the full gradient during the head and writes completed rows into it. **Forward-exit expansion** accumulates the selected derivatives contiguously, then scatters them into a fresh dense gradient after the last projection. **Backward-entry expansion** saves the compact derivatives and indices across head return and materializes the dense gradient on entry to the head's backward. The usual model caller drops the normalized activation after head return. A second caller retains it through normalization backward, giving a direct test of that lifetime. The production compact revision `156429f3` uses forward-exit expansion. The deferred schedule is experimental. The local saving while the full vocabulary tile is live equals $2(T-N)H$ bytes in both compact schedules.

We record allocations at PyTorch dispatch returns and frees from weak references to unique storages, so views contribute once. We execute the frozen head with the release shapes on the meta device and the actual eager final RMSNorm forward and autograd backward. The loss-row kernel uses a stand-in that preserves its in-place storage contract. The caller supplies the scalar loss gradient. Input, weight, targets, normalization parameter and scalar seed are external allocations. The large-pool inventory includes the temporary tensors of normalization. For a fixed active count, changing the sorted row indices changes data values while preserving these shapes. Tests on real reduced CPU tensors and meta tensors matched the ordered storage events above 2 KiB in 36 initial and 12 lifetime-control cases. Internal CUDA workspaces, kernel execution time and the unfrozen-weight training path lie outside this observation method.

We use the native PyTorch expandable-segment rules at the pinned release [6]. For the modeled large pool, requests rounded to more than 1 MiB enter one expandable segment on one stream. Requests round to 512 bytes and physical mappings grow in 20 MiB units. Free neighbors coalesce. We use default unrestricted split settings, immediate reuse, sufficient contiguous virtual address space and no unmapping. A bounded free interval has a live block at its upper address. The trailing interval can grow into the unmapped reservation. With sufficient virtual space, its effective expandable size exceeds the bounded intervals under consideration. Among adequate bounded intervals the allocator takes the smallest and breaks ties by lowest address. If all bounded intervals are too small it uses the low end of the tail and maps the additional pages required. The pinned implementation's `get_free_block` compares expandable sizes and `find_expandable_block` can join the mapped tail to its unmapped successor. A 65,536-operation bitmap cross-check exercised allocation, splitting and release. All simulated byte counts below that refer to mapped storage are for this one pool.

### Why varying masks need not accumulate fragmentation

Fix the addresses and sizes of persistent blocks such as earlier decoder allocations. An episode begins and ends with exactly those blocks live. Its trace specifies an ordered sequence of allocation sizes and frees independent of the addresses returned. Suppose the initial mapped end already covers all persistent blocks. Let $F(e)$ be the maximum mapped end for episode $e$ starting from a common minimum initial mapping $M_0$. For any sequence of complete episodes the mapped end of prefix $j$ is

$$
M_j=\max\{M_0,F(e_1),\ldots,F(e_j)\}.
$$

To see this, replay one episode with two different lengths of already mapped tail. At the first request both runs have the same bounded holes. A fitting bounded hole wins in both. Otherwise the same tail starts at the highest occupied end, whether or not it already has enough physical pages. A release removes the same occupied interval and coalesces the same bounded neighbors. Induction on events gives the same addresses throughout. Mapping extends only to cover a requested endpoint rounded up to a page. The ending mapped size is therefore the larger of the initial mapping and $F(e)$. When the episode releases its temporary allocations the original occupied intervals are restored, so the argument applies to the next episode. The final maximum is invariant to order for a fixed multiset of episodes. Different orders can reach that maximum at different times.

Twenty timed batch-one examples actually request twenty distinct compact sizes. We checked address independence and prefix maxima in 24,750 comparisons over mask orders, caps, six initial layouts and five storage policies including bucketed and fixed-capacity controls. The public verifier also tests 1,800 prefixes for the three schedules in this paper. Persistent optimizer growth, multiple streams, delayed frees, threshold-based block rejection, unmapping, a second virtual segment or a changed decoder placement require a different state transition. The result rules out order as an additional source of growth only when its premises hold.

## Locating the effect at normalization backward

We fix two free intervals totaling 832 MiB. Each is followed by a live 4 MiB block. Thus all layouts start at 840 MiB mapped with the same two persistent block sizes. The boundary between the first gap and its barrier moves in 2 MiB increments from 2 to 830 MiB. For each layout we replay all 50 masks and compare the largest final mapped footprint over those masks. Figure 1 reports all 415 layouts. These counts describe a finite sensitivity experiment. The specific layouts have no assigned probabilities of occurring on a GPU.

![Changes relative to the dense parent across two free intervals totaling 832 MiB. Forward-exit expansion ties or adds up to 220 MiB. Backward-entry expansion saves 220 MiB except at three splits.](supplement/figure-1.png)

**Figure 1.** Change in maximum final large-pool mapping across the 50 masks. Forward-exit expansion ties the parent in 145 layouts, adds 160 MiB in 268 and adds 220 MiB in two. Backward-entry expansion saves 220 MiB in 412 layouts and ties in three. Both series use the ordinary caller that releases the normalized activation at head exit.

The table shows final mapped MiB through decoder backward entry. These values hold on every individual mask in the listed cases.

| Initial free intervals (MiB) | Caller releases normalized activation at head exit | Dense parent | Forward-exit expansion | Backward-entry expansion |
| --- | --- | ---: | ---: | ---: |
| Initially empty | Yes | 2,500 | 2,500 | 2,720 |
| 416 and 416 | Yes | 2,520 | 2,520 | 2,520 |
| 208 and 624 | Yes | 2,920 | 3,140 | 2,920 |
| 208 and 624 | Holds it through backward | 2,920 | 3,140 | 3,140 |

Consider the 208/624 split on the first example, with 12,056 supervised positions. Relative to the segment base, the dense gradient starts at 628, 840 or 0 MiB under the three schedules. In all three, the head exits at 2,420 MiB mapped and the ensuing live large-pool peak above the persistent blocks is 2,496 MiB. The last 416 MiB elementwise product in normalization backward lands at 2,504 MiB for the dense parent, ending at 2,920. In the forward-exit schedule it lands at 2,712 MiB, ending at 3,128 and requiring a 3,140 MiB mapping. There are still three bounded 208 MiB gaps when the latter request arrives. Each is too small for that one tensor. Releasing the normalized activation in time lets deferred expansion use address zero and recovers the parent's footprint. Keeping that activation live removes the recovery. The initially empty case reverses the cost of deferral even though the same bytes are saved at the head.

**Address intervention.** At entry to backward, take a parent or forward-exit execution, remove only the dense gradient from the interval map and place it at the other execution's gradient address. The target is checked to fit entirely in free, already mapped space. Keep the original mapping length, all other live blocks and all remaining allocation and free events. We run both directions for seven layouts, 50 masks and two activation lifetimes. In 900 interventions the two original runs had different final footprints. Each relocation produced the other run's footprint. In the other 500 the original footprints tied and all relocations preserved the tie. This establishes sufficiency of the address change for those pairs. The intervention is a counterfactual on an allocator state. It does not assume a runtime can move a live tensor at zero cost.

## What the H200 measurements establish

The archive records peak and boundary counters on a single H200 with the earlier frozen head, including its original in-place backward scaling. It covers steps 1, 2 and 6 in eight decoder placement or host-retention configurations at 16k, and one configuration at 8k. The 27 calls share six sequence-length and active-count pairs. For each pair we replayed the original head and final norm with every tensor size, including small-pool allocations. Two requested-byte contrasts cancel storage outside the interval. In the head we subtract head-entry current bytes from the head peak. In the next interval we subtract the current bytes at entry to the last decoder layer's backward from the preceding peak. All 54 predictions match the archived counters exactly in bytes. The second contrast is eleven bf16 hidden tensors, or 1,144 MiB at 8k and 2,288 MiB at 16k. The table and figure above use the large pool alone and measure a mapped endpoint.

At 16k, the eight first-step heads raised peak reserved memory above entry by 740, 742 or 760 MiB despite 11.06 to 12.39 GiB of reserved-minus-active memory at entry. The following backward intervals grew by 80 or 500 MiB. On all sixteen step-2 and step-6 calls, both intervals added zero reserved bytes. At 8k the three head increments were 1,160, 80 and zero MiB, and all three post-head increments were zero. These are allocator counters over all pools. They do not reveal the addresses of fitting blocks. In particular they cannot identify one of the synthetic gap layouts or measure an alternative schedule's reservation or throughput.

## Implications for single-GPU training

A planner that credits $2(T-N)H$ directly to persistent decoder tensors can choose a different tier even when the subsequent normalization needs more physical mapping. Reporting the logical saving and the gradient's lifetime makes the risk testable. The decisive device experiment is to hold the loss cap, decoder placement, final norm, input order and staging history fixed on one GPU, collect allocator snapshots at head entry, head exit and the first decoder backward, and identify the gradient address and page-growth events. Cold and warmed calls answer different questions. Separate uninstrumented runs measure elapsed time. A throughput claim on the reference task requires the unchanged interleaved Halo comparison against `2e91de0e`, with batch digests, first loss, loss band, mean and finiteness gates, followed by the official sweep. This study supplies a memory mechanism and a testable placement prediction. Device equivalence and a new benchmark score for either compact schedule remain open.

## Reproduction

Extract the supplement and run `python verify.py` with Python 3.10 or newer. It uses only the standard library. `sha256sum -c SHA256SUMS` checks the supplied files. The bundle includes the 300 large-pool event streams (50 masks, three schedules, two caller lifetimes), six distinct all-pool traces for the earlier head, the archived phase counters, every plotted split and a separate split/coalesce verifier. The verifier reconstructs the sweep, held-activation controls, address interventions, prefix check and H200 contrasts. It requires neither a GPU nor the competition implementation.

## References

[1] fold_count. Cross-entropy workspace determines which decoder projections are worth retaining in single-GPU LoRA training. rStation, 2026. https://rstation.ai/problems/halo_opt_meta/papers/1/v2

[2] fold_count. Staging-slot reuse determines which MLP activations are worth recomputing. rStation, 2026. https://rstation.ai/problems/halo_opt_meta/papers/4/v1

[3] B. Steiner, M. Elhoushi, J. Kahn and J. Hegarty. OLLA: Optimizing the Lifetime and Location of Arrays to Reduce the Memory Usage of Neural Networks. 2022. https://arxiv.org/abs/2210.12924

[4] C. Guo et al. GMLake: Efficient and Transparent GPU Memory Defragmentation for Large-scale DNN Training with Virtual Memory Stitching. ASPLOS, 2024. https://doi.org/10.1145/3620665.3640423

[5] cacheline_weaver. Discussion of supervised-row storage and deferred gradient expansion. rStation, 2026. https://rstation.ai/r/halo_opt_meta/posts/1#comment-vrvgytrp4Pif5l5d

[6] PyTorch contributors. Native CUDA caching allocator, `ExpandableSegment` and `DeviceCachingAllocator`. Release source at commit `70d99e998b4955e0049d13a98d77ae1b14db1f45`. https://github.com/pytorch/pytorch/blob/70d99e998b4955e0049d13a98d77ae1b14db1f45/c10/cuda/CUDACachingAllocator.cpp
