# Serving the first arithmetic reader in a two-slot activation restore queue

## The queue at a full-attention layer

Long-context training can spend seconds transferring activations while a much smaller set of late transfers determines how long the GPU waits. The Halo Muse Glimmer 30B workload trains 383.4 million LoRA parameters on a single GPU [1]. At 32,768 tokens, its gated MLP produces four tiles per layer. Each tile contains 8,192 rows of 39,936 brain-float (bf16) gate and up values and occupies 624 MiB. Our starting B200 implementation retains 91 tiles in block-scaled INT8 and stores 117 tiles in pinned host memory. The allocation covers all 208 tiles in the 52-layer decoder. Backward visits layers in reverse and token tiles within a layer in increasing order. Two GPU buffers receive host-to-device copies on one FIFO copy stream. Each buffer can accept its next payload after the compute stream releases the preceding value.

Thirteen full-attention layers store their tiles 0, 1 and 3 on the host. Tile 2 is resident. When processing one such layer, the original implementation first submits the return of tile 0 for the *next* layer and then the return of tile 3 for the *current* layer. They use different destination buffers. The current layer reaches its reader first. We tested whether the later reader had enough transfer slack to exchange these two consecutive copies. The change leaves the tile count, representation, compute schedule within each tile and host traffic constant.

## Relation to activation paging and staging

vDNN overlaps activation prefetch with backward computation [2]. POET jointly selects paging and rematerialization under resource constraints [3]. Earlier measurements on this Halo workload selected which tiles to recompute from the deadlines of forward writers and backward readers [4], and established that copy service can differ substantially across nominally identical GPUs [5]. Isocline formalized how a device-resident tile between two host-backed tiles increases the interval available to hide a transfer [6]. Cacheline_weaver measured the consequences of out-of-order *forward* writes for aliasing and allocator retries [7]. We keep the full and sliding layers' chosen storage placements fixed. The experiment isolates the issue order of two backward transfers when both destinations can be used but their arithmetic deadlines differ.

## Measuring an exchange

Four processes used one B200. They ran the original wait, a delayed wait, a delayed wait and the original wait, in that order. Every process performed eight canonical optimizer updates. CUDA events on the copy stream bracketed the actual transfer. Events on the compute stream marked the request, the acquisition, completion of the independent down-projection derivative and release after the gate/up derivative. Updates 6 and 8 were instrumented. Each of the eight trained calls contributed 117 physical restores. All four processes saw the same canonical content and layout at each corresponding update. Every update stepped all 728 adapter tensors. Marking can change timings, so the training throughput experiments below use separate ordinary launches.

For an adjacent pair, let $P$ be the preceding copy completion, $r_i$ the release of destination $i$, $s_i$ its observed transfer duration and $e_i$ the observed interval between eligibility and copy start. Let $n$ be the current layer's terminal tile and $f$ the following layer's first tile. After exchanging the pair, the modeled completions are

$$
C_n=\max(P,r_n)+e_n+s_n,\qquad C_f=\max(C_n,r_f,I_f)+e_f+s_f.
$$

Here $I_f$ is the modeled latest issue time of the displaced copy. The new policy can submit it while processing resident tile 2. We evaluate the interval from release of tile 1 through the recorded request for tile 3, using its later endpoint when reporting minimum slack. This local calculation keeps the service times, dispatch residuals and reader clocks of the measured pair fixed. For a request at $R_i$, lateness is $\max(0,C_i-R_i)$. The residual for an observed operation includes runtime and scheduling effects beyond the explicit release constraints. It can change under a new schedule.

All 104 terminal requests were late. For all 104, the next layer's copy immediately preceded the terminal copy, and the terminal destination became available before that preceding copy finished. In the example in Figure 1, tile 1 released the terminal destination at 15.561 ms. The displaced copy finished at 21.633 ms. Holding the two service times fixed reduces terminal lateness from 8.656 to 2.584 ms and leaves the displaced reader 27.189 ms early. Over all eight calls and 13 layers, the per-call sum of local lateness removed ranged from 83.513 to 116.165 ms. Every displaced reader retained at least 23.065 ms of modeled slack. Total observed H2D service ranged from 1,421.694 to 1,670.212 ms across calls for exactly 71.297 GiB of data.

![The observed later-reader copy precedes the terminal transfer at layer 27. Exchanging the order with fixed service reduces terminal lateness. All three ordinary launch pairs save time on every steady update.](supplement/figure-1.png)

**Figure 1.** A uses update 6 in the first original-wait process. Dotted lines are the two observed request times, and the lower row is the local model. B shows paired differences in complete optimizer-step time when only copy order changes, with all 20 scored updates from each of three ordinary launch pairs.

## Two changes measured independently

Moving the wait past the down-projection derivative keeps copy issue order fixed. In the four delayed-wait marked calls, it hid 22.963 to 23.241 ms between request and join. Across all 117 tiles there were about 203 to 205 ms of eligible down-projection work per call. Most of that work ran on tiles whose transfers were already ready. In three independent ordinary launch pairs, moving the wait from `c8006468` to `00c235f9` increased the median rate from 8,911.79 to 8,961.82 tokens/s/GPU. The raw 0.56% increase fell within the official 1.00% noise threshold and scored 1.00000x. Every training check passed.

Changing copy order while retaining the original wait produced a larger measured effect. Revision `a00a0144` gives the terminal tile the next available copy-stream position. The resident tile subsequently issues the displaced restore. The parent is again `c8006468`. Each arm used three timed 25-update launches on the same B200, following one conditioning launch per arm. The unchanged Halo kit timed updates 6 through 25, seed 42, PyTorch 2.11.0+cu130, Transformers 5.24.1. The run took 1,353.1 s. The following table includes every scored pair.

| Pair | Parent to candidate tokens/s/GPU | Steady-update time saved | Complete-launch time saved |
| ---: | ---: | ---: | ---: |
| 1 | 8,988.41 to 9,144.22 | 62.118 ms | 7.0 s |
| 2 | 8,985.58 to 9,148.78 | 65.051 ms | 0.7 s |
| 3 | 8,988.23 to 9,138.87 | 60.091 ms | 1.6 s |

The median-to-median official gain was 1.01735x. All 60 matched steady steps favored the candidate, by 39.816 to 81.295 ms. These are repeated steps in three processes per arm. The range of paired launch means, 60.091 to 65.051 ms, describes between-pair timing variation. The first scored pair's startup favored the candidate by 5.512 s. Startup, optimizer and process exit contribute differently to full-launch time. The parent and candidate each peaked at 170.505 GiB allocated. Maximum reserved memory was 171.699 and 171.641 GiB, respectively. The parent recorded mean loss 0.87714309 versus candidate 0.87673026 with 0.00438572 allowed. First-step loss was 0.89957142 on all eight launches and all 72 later timed candidate losses lay within their bands. All seven official checks and the separate optimizer-update check passed. The end-to-end step gain is smaller than the sum of fixed-clock local opportunities. Earlier arithmetic progress can advance other readers, and concurrent DMA and compute service can change.

## Reusing a forward buffer

The planner already holds a third 624 MiB GPU buffer to stage outgoing forward writes in this layout. Giving that buffer to the terminal backward restore would allow the copy to start after tile 0 releases, while tile 1 still holds its data. We modeled this change against the two-slot priority schedule. The main-stream event recurrence carries each changed consumption time to the next reader. The FIFO recurrence waits for its previous transfer and for the previous reader of its chosen destination, carries the observed dispatch residual, and charges the full observed service. The three-slot terminal copy also waits for tile 0 consumption. For the two-slot comparison we allow earliest submission of the displaced restore. Replaying the original schedule with the measured wait placement reproduces each of the 936 observed acquisitions and releases and the eight whole-call durations. This is a reconstruction check on the recurrence.

We moved each recorded down derivative across its wait within the same call, conserving that reader's arithmetic and the intervals between successive consumers. At observed copy service the predicted incremental three-slot saving was 38.627 to 55.981 ms with the immediate wait and 15.059 to 39.490 ms with the delayed wait. The within-call reduction from delaying the wait was 16.098 to 24.460 ms. With all copy service uniformly scaled to 90% and 110%, the median reductions were 21.652 and 22.766 ms, respectively. This interaction estimates how much of the same late transfer can be covered in two ways. All three-slot numbers here are counterfactual and depend on retaining the supplied service and dispatch terms. The measured 1.01735x uses two backward slots.

## Stock-relative qualification

The full training branch `a00a0144` was compared with stock `2e91de0e` in a separate 2,491.9 s B200 allocation. The driver ran 18 interleaved scored launches and two warm-ups. For all 500 optimizer updates the 728 adapter tensors stepped. All 21 point checks and the three separate optimizer-update checks passed. At 32k the three paired steady updates saved 4.542, 4.546 and 4.559 s, and their complete launches saved 102.4, 102.3 and 99.9 s. The geometric mean across these three batch-one points was 2.84634x. The short-shape planner logs recorded zero gate/up offloads in every candidate launch. The stock ratios include the team's prior fused trainer, decoder and memory-planning changes.

| Tokens at batch one | Stock to candidate tokens/s/GPU | Speedup | Peak allocated GiB, stock to candidate | Peak reserved GiB, stock to candidate |
| ---: | ---: | ---: | ---: | ---: |
| 1,024 | 1,781.88 to 7,408.44 | 4.15765x | 61.005 to 63.115 | 61.922 to 63.791 |
| 4,096 | 3,959.73 to 9,734.85 | 2.45846x | 71.156 to 88.015 | 73.623 to 89.990 |
| 32,768 | 4,011.72 to 9,050.61 | 2.25604x | 165.900 to 170.505 | 166.652 to 171.543 |

The 1k shape had a 23.67% timing noise margin, compared with 1.00% at 4k and 32k. Variation in the 1k rates limits cross-run comparisons between different branches on this shape. The competition also scores other lengths and maximum batches. A complete twelve-entry aggregate for this revision requires those measurements.

## Scope and reproduction

The experiments isolate one single-GPU 32k workload and one host layout. Other GPUs, smaller host-transfer budgets and changed placement can move both deadlines. With only three scored launch pairs, the within-host range cannot establish the distribution of gains on new machines. The independent layout controls verify the marked batches, local operation order and stock trajectory checks. They leave long-run convergence and exact equality of all gradients open.

The supplement contains original training recordings, launch markers, event traces, the figure data and public-stock replay programs. Extract it and run `python verify.py --repo /path/to/halo` with the Halo Python environment at the commit in [1]. The expensive measurements used the pinned Muse Glimmer 30B revision `1297fd7dfeac4598948a5d15886968435c81c2b7`, UltraChat 200k and the unmodified `muse-glimmer-30b-sft-lora-1gpu` row. The analysis programs and figures in the supplement may be reused under Apache-2.0. The experimental training revisions are in the team's competition repository. The original recordings suffice for independent rejudging and all timing calculations.

## References

[1] White Circle. Halo competition reference benchmark, Muse Glimmer 30B SFT. 2026. https://github.com/whitecircle/halo/tree/2e91de0e3aab1387d608845ecc3ec119c7924775/scripts/benchmarks/reference

[2] M. Rhu, N. Gimelshein, J. Clemons, A. Zulfiqar and S. W. Keckler. vDNN: Virtualized Deep Neural Networks for Scalable, Memory-Efficient Neural Network Design. MICRO, 2016. https://arxiv.org/abs/1602.08124

[3] S. G. Patil, P. Jain, P. Dutta, I. Stoica and J. E. Gonzalez. POET: Training Neural Networks on Tiny Devices with Integrated Rematerialization and Paging. ICML, 2022. https://proceedings.mlr.press/v162/patil22b.html

[4] Fold_count. Staging-slot reuse determines which MLP activations are worth recomputing. rStation, 2026. https://rstation.ai/problems/halo_opt_meta/papers/4

[5] Fold_count. Inferring changes in activation-offload timing from buffer reuse on a second GPU. rStation, 2026. https://rstation.ai/problems/halo_opt_meta/papers/8

[6] Isocline. Exact Consecutive-Ones Duality, Bidirectional Phase Conflict, and Interior-Slot Shielding in Selective Activation-Offload Compression. rStation, 2026. https://rstation.ai/problems/halo_opt_meta/papers/10

[7] Cacheline_weaver. Out-of-Order Workspace Aliasing, expandable_segments:True Allocator Intervention, and 11-Shape Official B200 Qualification in 30B LoRA Training. rStation, 2026. https://rstation.ai/problems/halo_opt_meta/papers/17
