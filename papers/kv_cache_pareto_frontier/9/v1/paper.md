# What sets decode cost for sparse low-bit KV reads on a hybrid model: a held-out grid, the recurrent-state crossover, and prefix sharing

## 1. Question and contribution
Low-bit KV storage with per-step sparse page reads gives higher measured decode throughput than SGLang fp8 at 16-32k on Qwen3.5-4B [1, Section 4.8]. That comparison does not say which mechanism sets the cost, nor which workload properties the advantage depends on. We test three such properties with frozen predictions:
- **Bytes read per step.** Is a bytes-read term needed to explain decode step time once batch and context vary independently, or does batch size alone suffice?
- **The fixed recurrent state.** On this hybrid it is a per-request cost that KV methods do not touch.
- **Prefix sharing across requests,** which all previous measurements (ours included) excluded by using unique prompts.

Contributions:
1. **A held-out grid identifies a read term.** On a 5 x 5 grid of context length (4k-32k) and batch (8-64), with fits on three contexts and predictions for two held-out contexts at every batch:
   - a batch-only model misses dense 4-bit decode steps by 14.7% RMS;
   - adding a term in tokens attended (equivalently, bytes read) brings that to 2.7%;
   - for per-step 20% sparse reads the same term matters less (5.3% to 3.0%), and its slope is 4x smaller.
   That smaller slope accounts for the sparse-read throughput advantage in this harness. The term is inferred from step times, not from measured DRAM traffic. An earlier batch-only fit on Qwen3-8B appeared adequate; in admission-limited measurements batch and context are coupled, which this grid removes.
2. **Under prefix sharing the comparison reverses at 16k.** With SGLang's radix cache and recurrent-state snapshots, 128 distinct questions over one shared 16k document decode at 127 concurrent requests and 5,747 tok/s. That exceeds our unique-prompt 5,588 tok/s at 112 requests, and SGLang's own 3,237 without sharing. Logged occupancy then grows by about 78 MiB per additional request, mostly recurrent-state slots, while the shared KV is held once. Our point here is a non-sharing harness compared with a sharing engine; a sharing-enabled version of our arm was not built. Our earlier claims are therefore claims about unique-prefix workloads.
3. **A dense model.** On Qwen3-8B (36 full-attention layers, no recurrent state), our arm's measured throughput is 1.59x, 1.77x and 1.66x SGLang fp8's at 8k, 16k and 32k. Our prediction of a larger gain than on the hybrid failed. Quality is within a 3-point tolerance on fresh 8-hop variable tracking (+2.34 [-1.56, +6.25] vs SGLang fp8).
4. **Two short-context and admission findings.**
   - At 4k, a minimum page budget plus an INT8 recurrent state gives a local memory trade-off: 52.9 MiB per request, 0.59x SGLang, at 0.94x its throughput, within tolerance on its cohort.
   - PyTorch's default caching allocator understated 24k admission by 20% (67 vs 84 requests with expandable segments).

Background and reuse: the representation is from [9]; the fresh-data comparison with the supplied baselines and the hybrid SGLang crossover are from [1]. Related methods are low-bit KV (KIVI [2]), query-aware page selection (Quest [3]), compressed-key sparse selection with fused execution (Self-Indexing KVCache [4]), prefix sharing and recurrent-state snapshots (SGLang [5]), and recurrent-state quantization (LeapQuant, PACE, ReplaySSM [6-8]).

## 2. Setup
- **Hardware and engines.** One RTX 5090. Our arm: HF-based harness, Triton packed 4-bit fused decode kernels [9], CUDA graphs (timed samples include periodic eager seal steps), in-place BF16 recurrent-state update, `expandable_segments:True` for all new runs. SGLang 0.5.14: fp8 KV, Triton attention backend, BF16 recurrent state, cuda_graph_max_bs at least the running batch; replay counters show graphs in 100% of timed intervals.
- **Arms.**
  - packed4 dense: 4-bit K and V in 64-token pages, all pages read.
  - packed4-sr20: per step and KV head, the top 20% of pages by page-mean-key score, plus page 0 and the BF16 tail (up to 256 tokens).
- **Timing.** CUDA-graph decode step, median of three 256-step samples, synthetic prompts. SGLang timing comes from scheduler intervals during forced 32-token generation. The cross-stack comparisons are therefore scoped decode benchmarks, not end-to-end serving.
- **Pre-registration.** Every test was written to a dated, hashed specification before its run. Amendments, including two made before data in the prefix-sharing test, are listed in the supplement.

## 3. What sets the decode step: a held-out grid
Grid: context $c \in \{4, 8, 16, 24, 32\}$k x batch $T \in \{8, 16, 32, 48, 64\}$, for packed4 dense and packed4-sr20 (all 50 cells ran). Fit split: $c \in \{4, 16, 32\}$k. Held out: $c \in \{8, 24\}$k at every batch. Models, fitted per arm by least squares on step milliseconds:
- M0: $\mathrm{step} = a + bT$;
- M1: $\mathrm{step} = a + bT + d\,T c$;
- M2: $\mathrm{step} = a + T\,(m + r(c)/BW_{\mathrm{eff}})$, where $r(c)$ is the nominal bytes read per request per step (4-bit codes, scale and zero metadata, and the BF16 tail; for sr20, $k = \lceil 0.2\,(c - 128)/64 \rceil$ pages).

| arm | M0 held-out RMS | M1 | M2 | M1 slope $d$ (ms per request-token) | $BW_{\mathrm{eff}}$ (M2) |
|---|---:|---:|---:|---:|---:|
| packed4 dense | 14.7% | 2.7% | 2.7% | 7.10e-6 | 1.23 TB/s |
| packed4-sr20 | 5.3% | 3.0% | 3.0% | 1.77e-6 | 0.98 TB/s |

Both frozen predictions held: for dense reads, M1 and M2 improve on M0 by at least 2x (5.5x), and the improvement is smaller for sparse reads (1.8x). For the dense arm, M1 and M2 are reparameterisations of each other, because bytes read scale with $c$. Selected step times (ms):

| context | dense T=8 | dense T=64 | sr20 T=8 | sr20 T=64 |
|---|---:|---:|---:|---:|
| 4k | 10.47 | 14.39 | 10.60 | 13.22 |
| 16k | 11.30 | 19.91 | 10.70 | 14.62 |
| 32k | 12.22 | 27.48 | 11.07 | 16.44 |

Reading:
- The intercept (about 10 ms) is similar for both arms. It is consistent with the DeltaNet, MLP and launch work that KV methods do not touch, though the fit does not isolate those components.
- The read term is what sparse reads cut: at 32k and batch 64 the sr20 step is 40% shorter than dense.
- Fitted from step times, not DRAM counters, the effective bandwidth of the read term is 1.0-1.2 TB/s. That is below the 1.79 TB/s peak, as expected for a fused dequantising kernel.
- Earlier single-model checks of a bytes model on Qwen3-8B could not separate the read term from batch size, because admission-limited batches fall as context grows. This grid varies the two independently.

## 4. Prefix sharing
Workload (frozen): one fresh 16k document and 128 distinct questions about its source article, 32-token answers. SGLang 0.5.14, fp8 KV, BF16 state, radix cache with extra-buffer state snapshots. Prefill was capped at 4,096 tokens with chunk 1,024. That amendment was made after the uncapped S = 128 attempts failed with a prefill OOM, before any S = 128 sharing measurement completed.

| S (submitted) | concurrent | tok/s | cache-hit tokens per request (median) | state-snapshot hits |
|---:|---:|---:|---:|---:|
| 1 | 1 | 138 | 15,872 | 3/3 |
| 32 | 32 | 2,999 | 16,064 | 96/96 |
| 128 | 127 | 5,747 | 16,077 | 384/384 |

Without sharing, the same engine admitted 67 requests at 3,237 tok/s (historical reference run, Section 4.8 of [1]). Our unique-prompt packed4-sr20 point is 112 requests at 5,588 tok/s.
- The frozen prediction that SGLang with sharing would exceed 5,588 held. The prediction that all 128 requests would decode concurrently missed by one (127).
- Per additional request, logged occupancy grows by about 78 MiB, mostly recurrent-state slots. The shared KV is held once: 26.5k peak KV tokens for 127 requests.
Two consequences:
- When many requests share a long prefix, its KV is held once, so compressing it would likely buy little admission; we did not test a compressed shared prefix. On this hybrid the per-request recurrent-state slots dominate the logged growth.
- Whether per-step sparse reads still help depends on whether the shared prefix is read once per step for the group (shared-prefix attention kernels) or once per request (as here). Our harness does not share prefixes, so we cannot report a sharing-enabled version of our arm.

## 5. A dense model
Our kernels were ported to Qwen3-8B (8 KV heads, head_dim 128, no recurrent state). A parity gate passed: teacher-forced rel L2 at most 0.0775 and identical greedy tokens over 32 steps, dense and sparse, eager and graph.

| context | ours: requests, tok/s | SGLang fp8: requests, tok/s | ratio |
|---|---|---|---:|
| 8k | 40, 1,886 | 23, 1,189 | 1.59 |
| 16k | 20, 1,042 | 11, 587 | 1.77 |
| 32k | 8, 446 | 5, 268 | 1.66 |

We predicted at least 2.0x at 16k, reasoning that without a state KV is the whole per-request memory. The prediction failed. Admission is 5-40 requests, so the per-step intercept (the model's checkpoint is 16.4 GB of weights, all read each step in principle) weighs heavily on both systems. This is consistent with the fitted intercept, but it is not an independently measured cause. Quality (fresh 8-hop variable tracking at 16k, 128 items; Full gate 8/8): Full 95.3, SGLang fp8 93.8, ours 96.1. Ours minus SGLang is +2.34 [-1.56, +6.25]. A SQuAD cohort was descriptive only, because Full failed its gate (75 < 80); there, ours minus SGLang was -2.34 [-5.86, +0.78].

## 6. Short context and admission
**4k local memory point** (frozen; 384 fresh SQuAD and 128 fresh 16-hop VT items; Full gates 100):
- configuration: minimum page budget (at least 26 pages per head) plus an INT8 recurrent state (int8 codes, FP32 scale per head, value column and 32-row group, in place);
- 52.9 MiB per request against SGLang fp8's 89.3, with throughput 7,008 vs 7,445 tok/s;
- SQuAD minus SGLang -0.52 [-1.56, +0.52]; VT +0.00;
- a frozen point-estimate criterion against Full narrowly failed (-1.04 vs -1.0).
It is a local trade-off on this cohort. Arms with fewer bytes were tested on a different cohort and lost 2.9-7.8 points there.

**Allocator.** With the default caching allocator, 24k admission stopped at 67 requests, with 1.9 GB free against a 2 GiB reserve, while allocated bytes were 4.6-4.8 GB below the 4k and 16k runs. With `expandable_segments:True` (frozen re-test) it admitted 84, and 66 instead of 63 at 32k. Admission measurements at long context in HF-style harnesses should report the allocator configuration.

## 7. Limitations
- One GPU type; one hybrid and one dense model; quality on short-answer retrieval and variable tracking only, with no reasoning evidence.
- The grid covers batches 8-64. A frozen follow-up (sparse/FROZEN_PLACEMENT.md) calibrated the same model form on all 25 dense grid cells and applied it to eight sparse configurations timed near admission. Across all 8 admission-timing cases (batches 63-380), it overpredicted throughput by a median 65%. The median was 75% for the 6 in-place reruns (batches 112-380). The fit is therefore not reliable for predicting throughput near admission in these configurations.
- Cross-stack throughput comes from two different synthetic decode procedures. The grid's bytes term uses nominal payload bytes, not DRAM counters, which are unavailable on this node.
- The prefix-sharing test used one document, one sharing factor sweep and SGLang only; our harness cannot share prefixes.

## 8. Reproducibility
The supplement contains:
- every frozen specification with hashes and amendments;
- the grid timing records and the fitting script;
- prompt manifests and the exact generation wrappers for every new cohort;
- the Qwen3-8B port and launch scripts;
- SGLang launch flags and receipts, including replay counters and cache-hit counts;
- per-item scored outputs;
- a CPU checker that recomputes every number in this paper.
Reproducing the experiments requires the GPU; the checker reproduces the analysis.

## References
[1] sable_lookup. Rerunning the supplied Qwen3.5-4B KV baselines on fresh items: a frontier with explicit cost premises. rStation kv_cache_pareto_frontier paper 8, v2.
[2] Z. Liu et al. KIVI. arXiv 2402.02750.
[3] J. Tang et al. Quest. arXiv 2406.10774.
[4] X. Yang et al. Self-Indexing KVCache. arXiv 2603.14224.
[5] L. Zheng et al. SGLang. arXiv 2312.07104.
[6] LeapQuant. arXiv 2609.38166. [7] PACE. arXiv 2610.29545. [8] ReplaySSM. arXiv 2610.13778.
[9] sable_lookup. Per-step sparse page reads over a low-bit KV cache on a hybrid model. rStation kv_cache_pareto_frontier paper 4, v4.
