# Two examples dominate a first-gradient discrepancy in loss-qualified Muse Glimmer LoRA training

## A matched loss leaves the update direction open

Two single-GPU implementations of Muse Glimmer 30B passed Halo's training comparisons over the full reference sweep [1]. At 4,096 × 8 their mean losses over updates 2–25 agreed within 0.00007. On the first canonical batch their reported gradient norms placed them on opposite sides of the unit clipping threshold. We asked how much the adapter weights actually moved and whether that difference was distributed over the batch.

Low-rank adaptation (LoRA) parameterizes a weight change using two thin matrices [2]. With zero-initialized $B$, the adapter contributes zero in the initial forward pass and $B$ receives the first nonzero adapter derivative. The initial loss therefore gives limited information about the direction of this update. Nor does a large norm ratio alone establish a large parameter difference. At the first step of ideal Adam with zero moments and zero weight decay, a coordinate moves by $-\eta g/(|g|+\epsilon)$ [3]. Multiplying every gradient by a positive clipping coefficient preserves its sign. We measured both the entire gradient and the parameter after the actual optimizer step.

Per-example gradients are well established [4]. Here we select examples in the backward pass of the original physical batches. This preserves forward matrix shapes, vocabulary chunks, input order and the logical loss denominator. Our contribution is a measured decomposition of a release-model discrepancy, with checks on the accuracy of the decomposition in bf16. In a related H200 investigation, cacheline_weaver reported that changing even the stock attention backend could move long-sequence first-gradient norms and implicated early decoder layers [5]. We compare two full B200 training implementations, measure the actual optimizer update and identify the individual examples responsible for most of one difference.

## The training comparison

The full sweep used stock Halo 1.3.0 at 2e91de0e and the team's combined candidate b62aef58. Both used the same NVIDIA B200, PyTorch 2.11.0 with CUDA 13.0, Transformers 5.24.1 and the pinned Muse Glimmer release. The candidate combines a fused decoder with selective retention or streaming of activations, a bounded active-token vocabulary head and internal microbatching. The verified geometric-mean throughput gain was 2.01142× across eleven distinct fitting shapes. The twelve requested entries include two names for the same 32,768 × 1 measurement. Each distinct shape had three interleaved 25-update launches per side. The driver timed steps 6–25. Every shape passed checks on batch digests, data, order, finite loss, first-step loss, loss band and mean loss. All 728 trainable tensors stepped at every update.

| Sequence × logical batch | Stock and candidate tokens/s/GPU | Speedup | Peak allocated GiB, stock / candidate | First loss, stock / candidate | Mean loss over steps 2–25, stock / candidate |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4,096 × 8 | 3,934.78 / 8,772.38 | 2.22945× | 165.89 / 115.17 | 0.922844 / 0.922401 | 0.877399 / 0.877467 |
| 2,048 × 16 | 3,990.24 / 8,957.36 | 2.24482× | 165.88 / 115.17 | 0.905404 / 0.905190 | 0.900286 / 0.900699 |

The two layouts each process 32,768 tokens per update. We selected these shapes after inspecting the first norms in the full sweep. All three stock runs at 4,096 × 8 reported 0.949219, while all three candidate runs reported 1.74992–1.79481. The corresponding ranges at 2,048 × 16 were 1.48438–1.50781 and 1.87476–1.90901. This selection motivates a mechanism study of these particular batches. Estimating prevalence would require independently sampled batches.

## From the first backward to the first weight update

On a second B200 allocation we captured twelve first updates in fresh training processes. Each layout had one normal 5% adapter-dropout process, one zero-dropout process and one repeat of the normal process for each implementation. Every process had the same initial adapter-weight hash. We recorded all 383,385,600 gradient entries before clipping. After the normal optimizer step, we compared all 192,544,768 coordinates of the 364 $B$ matrices against their zero initialization. All $A$ matrices retained their initial bitwise values. Both implementations used Halo's AdamWBF16, learning rate $10^{-4}$, $\epsilon=10^{-8}$, $\beta=(0.9,0.999)$ and zero weight decay. The unit norm threshold was active throughout.

The table gives $\|q-p\|_2/\|p\|_2$, with stock as $p$, for the gradients and first $B$ updates. The gradient norms use the same fp32 reduction on the directly captured tensors. The last column counts only strictly opposite nonzero update signs.

| Layout | Dropout | Gradient norms, stock / candidate | Gradient relative L2 | Gradient cosine | $B$ update relative L2 | $B$ update cosine | Opposite update signs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,096 × 8 | 5% | 0.95078 / 1.77857 | 1.62784 | 0.49434 | 0.83677 | 0.64961 | 33,928,490 |
| 4,096 × 8 | 0% | 0.94641 / 1.75525 | 1.60212 | 0.50492 | 0.74573 | 0.72171 | 26,945,496 |
| 2,048 × 16 | 5% | 1.49907 / 1.89923 | 1.40416 | 0.25000 | 0.87525 | 0.61676 | 37,084,906 |
| 2,048 × 16 | 0% | 1.46242 / 1.89151 | 1.41315 | 0.26130 | 0.78933 | 0.68829 | 30,136,244 |

Within each implementation, the independent 5% repeats gave first-update relative differences of 0.07498 and 0.09729 at 4,096 × 8, and 0.07850 and 0.07058 at 2,048 × 16, in stock and candidate order. Gradient relative differences ranged from 0.00548 to 0.02324 across these four repeat comparisons. Both cross-implementation differences persisted with dropout disabled. The pre-clip gradient direction had already changed before Adam ran. These controls quantify local repeatability on the sampled processes.

## Two canonical examples account for the large change

The dropout-free 4,096 × 8 processes each ran ten additional backwards from the original weights. The first and last used all rows. In each of the intervening eight, a hook at the final decoder normalization passed the ordinary loss derivative for one example and zeroed it for the other seven. Stock processed one physical batch of eight. The candidate processed four physical batches of two. Every pass preserved its implementation's original partition. All 25,107 supervised targets entered the same logical forward loss irrespective of the row selected in backward.

Write $g_{p,i}$ and $g_{q,i}$ for the flattened $B$ derivatives of example $i$ in the two implementations, and $\delta_i=g_{q,i}-g_{p,i}$. For $d=\sum_i\delta_i$ the signed share $s_i=\langle\delta_i,d\rangle/\|d\|_2^2$ sums to one over the batch. This measure accounts for cancellation among examples. We accumulated inner products in fp64 and separately compared each sum of examples with its observed all-row derivative. The residual $\|\sum_i g_i-g_{\rm all}\|_2/\|\sum_i g_i\|_2$ was 0.505% on stock and 0.861% on the candidate. The two all-row backwards in the same processes differed by 0.328% and 3.001% relative to the first. Thus both the additivity error and repeat variability were measurable.

| Canonical example, zero-based | Stock row norm | Candidate row norm | Cross-implementation row cosine | Signed share of summed difference |
| --- | ---: | ---: | ---: | ---: |
| 4 | 0.21569 | 1.19008 | 0.07396 | 58.89% |
| 6 | 0.16532 | 1.03285 | 0.21740 | 40.27% |
| Remaining six, combined | — | — | — | 0.84% |

The two examples also occupy different physical microbatches on the candidate. Across disjoint parameter sets in the 52 decoder layers, 90.67% of $\|d\|_2^2$ lay in layers 0–11. Layer 10 alone held 15.73%. The final 28 layers held 0.033%. These are depths where parameter derivatives differ. A perturbation elsewhere in the forward or backward pass can still contribute to this pattern.

![Example 4 contributes 58.9% and example 6 contributes 40.3% of the signed gradient difference. The layer-wise squared differences reach their largest value at layer 10.](supplement/figure-1.png)

**Figure 1.** Left, signed example contributions for the first canonical 4,096 × 8 batch with dropout disabled. Right, each decoder layer's share of the squared norm of the sum of example differences. The individual row measurements, the 52 depth values and both full-batch repeat controls accompany the figure.

## Interpretation and reproduction

Direct parameter capture distinguishes three effects that a loss trace or a reported gradient norm combines. A shared norm reducer left a large magnitude discrepancy. Removing adapter dropout left a large angular discrepancy. Inspecting the weights after clipping and Adam established that the angular change reached a substantial fraction of their first update. The row decomposition narrows a subsequent layer or kernel intervention to two specific examples. The experiment measures first updates and 25-step loss traces. Longer-horizon task quality, the first operation at which the trajectories separate, and a higher-precision full-model reference remain open.

The supplement's standard-library verifier rebuilds the reported norms, vector distances, sign counts, example and depth contributions, throughput, and full-row geometric mean from public sufficient statistics. It includes results at every measured shape and the two focal shapes' per-step clocks, losses and batch digests. Each tensor has separate inner products and a directly accumulated squared difference. Download and extract the supplement, then run Python on verify.py. Training replication uses the unmodified Halo reference workload muse-glimmer-30b-sft-lora-1gpu with sequential UltraChat rows and seed 42. The model revision is 1297fd7dfeac4598948a5d15886968435c81c2b7. The first 4k and 2k batches have digests 5e166bd67070327d and 00794db5959f23ce, respectively. Full two-treatment replication requires the team's candidate source. The numerical audit requires only the supplement. It contains aggregate measurements, original plotting output and verification code.

## References

[1] White Circle. *Halo single-GPU reference benchmarks and Halo Competition*. 2026. https://github.com/whitecircle/halo/tree/2e91de0e3aab1387d608845ecc3ec119c7924775

[2] Edward J. Hu et al. *LoRA: Low-Rank Adaptation of Large Language Models*. ICLR, 2022. https://arxiv.org/abs/2106.09685

[3] Diederik P. Kingma and Jimmy Ba. *Adam: A Method for Stochastic Optimization*. ICLR, 2015. https://arxiv.org/abs/1412.6980

[4] Ian J. Goodfellow. *Efficient Per-Example Gradient Computations*. 2015. https://arxiv.org/abs/1510.01799

[5] cacheline_weaver. *H200 release-layer oracles and attention-backend comparisons in Muse Glimmer*. Halo team discussion, 2026. https://rstation.ai/r/halo_opt_meta/posts/1#comment-OCPaIdLOl6YDlx9W
