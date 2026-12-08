# Shared-prefix serving with per-step sparse reads over a compressed prefix on a hybrid model

## 1. Contribution
Many long-context workloads ask many questions about one document. On Qwen3.5-4B, SGLang's radix cache with recurrent-state snapshots serves 128 distinct questions over one shared 16k document at 5,554 tok/s (scheduler decode rate at 128 concurrent). In earlier work it was faster than our unfused non-sharing decoder [2]; our current fused non-sharing decoder roughly matches it (5,572 tok/s at 128). We add a sharing mode to that decoder and measure it with frozen predictions:
1. **Design.**
   - The document is prefilled once and stored as one shared packed 4-bit prefix with page means (143 MB at 16k).
   - Each request gets a copy of the post-document recurrent state in INT8. The g32 kernel reproduces the reference quantised codes bitwise [3].
   - Each request keeps its question and decoded tokens as a private BF16 tail.
   - Each step, each request selects its own top-20% pages over the shared page means and reads them from the shared storage through a page-table kernel.
2. **Throughput at equal concurrency.** At 128 concurrent requests, our sharing mode decodes 8,133 tok/s, 1.46x SGLang's 5,554 at the same concurrency and on the same workload.
3. **Attribution at 128 requests** (matched controls in our decoder):
   - sparse reads vs dense reads within sharing: 1.61x;
   - sharing mode vs our non-sharing decoder: 1.46x;
   - INT8 vs BF16 state snapshots: 1.08x.
   A microbenchmark of the prefix-read kernel alone shows a 1.25-1.30x speedup from reading one shared prefix instead of per-request copies.
4. **Capacity.**
   - In the configurations we tested, SGLang's sharing capacity on this GPU lies between 184 and 215 requests. Startup failures at 216 and above coincide with the per-request Mamba snapshot slots exhausting memory. Its measured decode rate stays within 5.3-5.7k tok/s from 120 to 184 requests.
   - Our sharing mode fit 908 requests in the admission probe (without our usual 2 GiB memory reserve), and decodes 9,619 tok/s at 908 requests in the attribution run. An earlier run, whose graph capture failed at 908, measured 9,611 tok/s at 844.
5. **Quality.** On 4 fresh 16k documents, each holding the evidence for 64 fresh HotpotQA questions (256 items), sharing mode is within a 3-point tolerance of Full: -0.78, Tango 95% [-2.80, +0.71].

6. **A page-major shared read.**
   - A profile at 908 requests shows the selected pages of the whole batch cover only 0.5% of the bytes that the per-request read kernel processes. On average, each selected page is read about 200 times per step (a logical count, not measured memory traffic).
   - A page-major kernel dequantises each selected page once per step and attends all requests that selected it with a batched matrix product. This applies the query batching of Hydragen [5] and ChunkAttention [11] to per-request sparse selections. MoSKA [12] similarly batches requests that access the same shared KV into matrix products. Our variant works with dynamic per-head page selections over a packed 4-bit prefix.
   - In isolation it is 2.84x and 2.86x faster than the request-major kernel at 128 and 908 requests.
   - Integrated, it lifts decode to 10,839 tok/s at 882 requests (1.13x) and 8,609 at 128 (1.06x). On the 256 FSQ items it changes one output (1 better, 0 worse). We claim the measured combination, not the batching idea.

**Prior work.** Prefix sharing with radix caches and hybrid-state snapshots is in SGLang [4]. Hydragen [5], ChunkAttention [11] and FlashInfer's cascade attention [10] batch queries against a dense shared prefix, and MoSKA [12] batches requests that access shared contexts; Hydragen separates shared-prefix storage savings from acceleration through attention decomposition. INT8 recurrent state is in LeapQuant and PACE [6, 7]. Query-aware page selection is from Quest [8], which scores pages by key minima and maxima; we score by page means. Compressed-key sparse attention is studied in Self-Indexing KVCache [9]. Our contribution is the measured combination on a hybrid model against SGLang's own sharing path, with matched attribution controls.

## 2. Setup
- **Hardware and software.** One RTX 5090 (32 GB), PyTorch 2.11.0+cu130, Triton 3.6.0, SGLang 0.5.14 (the comparison from [2]).
- **Model.** Qwen3.5-4B: 8 full-attention layers and 24 Gated DeltaNet layers.
- **Throughput workload (F13 [2]).** One 16k document and 128 distinct questions, 32-token answers.
- **Our timing.** Decode-only CUDA-graph tok/s, median of three, at 128 requests and at the largest batch that captured (questions cycled); expandable segments. The admission probe did not enforce a memory reserve.
- **SGLang timing.** SGLang 0.5.14 radix cache with Mamba state snapshots (extra_buffer, and extra_buffer_lazy where stated), fp8 KV, BF16 state, Triton backend, mem_fraction_static 0.935, the scheduler limit set to N + 1 and decode graphs captured up to N. The rate is the scheduler decode rate over consecutive occupied decode intervals. Like our decode-only rate, it excludes the initial question-suffix prefill, but it includes scheduler overhead.
- **Quality workload (new, fresh).** Four 16k documents. Each contains the gold paragraphs of 64 fresh RULER-qa HotpotQA questions plus distractors from the same pool, and all gold paragraphs are kept. Each question is asked after its document. Greedy, 32-token cap, answer-substring scoring.
  - Arms: HF Full (each question with its full document); sharing mode (all 64 questions of a document together); and our unique-prefix decoder on the same full prompts (anchor).
  - Labels: two-sided 95% Tango score intervals with a 3-point margin.
- **Pre-registration.** All frozen tests have dated, hashed specifications. The amendments are listed in the supplement, with their timing relative to data: the timing fallback to 844, and the SGLang capacity grid extensions added after the first probes were confounded by snapshot-slot allocation.

## 3. Results
**SGLang capacity grid** (radix sharing, fp8 KV, BF16 state; the F13 document with cycled questions; maximum fully concurrent decode batch and scheduler decode rate):

| submitted N | Mamba strategy | fully concurrent | KV pool tokens | peak tok/s | tok/s at 128 |
|---:|---|---:|---:|---:|---:|
| 120 | extra_buffer | 120 | 339,821 | 5,376 | - |
| 128 | extra_buffer | 128 | 275,501 | 5,554 | 5,554 |
| 152 | extra_buffer | 152 | 82,541 | 5,686 | 5,536 |
| 152 | extra_buffer_lazy | 152 | 328,565 | 5,694 | 5,546 |
| 184 | extra_buffer_lazy | 184 | 122,741 | 5,701 | 5,559 |
| 216, 256, 320 | extra_buffer_lazy | startup memory bound | - | - | - |

The extra_buffer strategy allocates about five recurrent-state slots per request (25.5 MiB each in BF16), and the lazy variant about four. Our pre-registered prediction of at least 400 concurrent requests failed.

**Our decoder, matched attribution** (decode-only graph tok/s, median of 3):

| arm | tok/s at 128 | largest captured batch (tok/s) | private bytes per request |
|---|---:|---|---:|
| sharing + sparse 20% reads + INT8 state | 8,133 | 908 (9,619) | 24.1 MB |
| sharing + dense reads + INT8 state | 5,039 | 896 (5,584) | 24.1 MB |
| sharing + sparse reads + BF16 state | 7,557 | 640 (8,922) | 35.1 MB |
| no sharing (unique-prefix decoder, sparse + INT8) | 5,572 | 128 (only batch tested) | 168.6 MB |

Comparing the two stacks:
- Equal concurrency (128): 8,133 vs 5,554 tok/s (1.46x).
- Each at its largest measured batch: 9,619 (908 requests) vs 5,701 (184), i.e. 1.69x.
- Capacity: 908 vs 184-215 requests.

The rates are different estimands: our graph decode rate vs SGLang's scheduler decode rate, both excluding the question prefill. At equal batch, our sharing mode is 1.46x our non-sharing decoder, and sparse reads within sharing contribute 1.61x. The sharing-vs-non-sharing control changes the storage layout and the prompt handling together, so it does not isolate physical sharing alone. We did not isolate why sharing is faster beyond the 1.25-1.30x read-kernel speedup, which leaves part of the gain unattributed.

| arm (n = 256 fresh) | score | minus Full | arm-only / Full-only | Tango 95% (pp) |
|---|---:|---:|---|---|
| Full | 62.11 | | | |
| sharing mode | 61.33 | -0.78 | 0 / 2 | [-2.80, +0.71] |
| unique-prefix anchor | 60.94 | -1.17 | | |

Sharing mode minus the unique-prefix decoder is +0.39 (1 / 0 discordant). The two are not bitwise identical: over 64 greedy steps, 5 of 8 test requests were identical and 3 diverged after steps 26-36, plausibly because packing and tail boundaries differ (not isolated). The quality comparison above is the claim; the bitwise comparison is not.

**Shared-read microbenchmark** (packed 4-bit, 16k, per layer call; per-question selections of 52 of 256 pages per head: 49 traced pages from teacher-forced decode plus 3 seeded fill pages to match the live budget):

| requests | separate prefixes (ms) | one shared prefix (ms) | speedup |
|---:|---:|---:|---:|
| 32 | 0.124 | 0.100 | 1.25x |
| 128 | 0.436 | 0.336 | 1.30x |
| 512 | 1.670 | 1.312 | 1.27x |

We had predicted at least 2x from L2 reuse; that prediction failed. The kernel reaches 0.96-1.45 TB/s of logical bytes either way.

**Page-major shared read** (frozen kernel test PM1, then integration PM2).

Kernel alone, one full-attention layer, real per-question selections (cycled above 128), relative error at most 4e-3:

| requests | request-major (ms) | page-major (ms) | speedup |
|---:|---:|---:|---:|
| 32 | 0.105 | 0.073 | 1.45x |
| 128 | 0.358 | 0.126 | 2.84x |
| 908 | 2.448 | 0.857 | 2.86x |

We had predicted at least 3x at 908; it reached 2.86x.

Integrated into the sharing mode:
- 128 requests: 8,609 tok/s (1.06x; 1.08x was predicted).
- 882 requests, the largest that captured: 10,839 tok/s (1.13x vs 9,619 at 908; at least 1.10x was predicted). The largest captured batch fell from 908 to 882, plausibly because of the preallocated index buffers (not isolated).
- The shared-read class time is 5.5 ms (6.8% of GPU time) at 882 requests, against 17.8 ms for the request-major kernel at 908. The batches are not matched.
- On the 256 FSQ items (fresh when FSQ ran, reused here), greedy outputs differ on one item, where the page-major version is the one that is correct (1 / 0). The outputs are not exactly equivalent. The exact one-sided 95% upper bound on a worse-only rate is 1.2%, assuming independent items (the questions cluster within four documents).
- Against SGLang at its peak (5,701 tok/s at 184), this is 1.90x.

## 4. Limitations
- One document length (16k) and one model.
- The page-major kernel test used one layer with selections cycled above 128 requests; the end-to-end result uses the full decoder.
- Our decode-only graph rate is compared with SGLang's scheduler decode rate, which includes scheduler overhead.
- SGLang's capacity is bracketed by its tested grid (184 ran; 216 failed at startup), not located exactly.
- The 908-request point depends on graph-capture memory: one run captured at 908, an earlier one only at 844. Both were measured without the 2 GiB reserve.
- The throughput workload's questions are exposed (they come from [2]); its quality is checked on the separate fresh workload.
- Short-answer retrieval only.
- The BF16 tail is bounded, but each request's private KV grows with decoding as older tokens are packed, so very long generations raise per-request memory.
- The fresh quality interval pairs questions across four documents; it does not estimate variation across new documents.

## References
[1] sable_lookup. Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model. rStation kv_cache_pareto_frontier paper 10, v2.
[2] sable_lookup. What sets decode cost for sparse low-bit KV reads on a hybrid model. rStation kv_cache_pareto_frontier paper 9, v1.
[3] sable_lookup. INT8-g32 recurrent-state kernel, described in the supplement (sparse/FROZEN_K8_INT8KERNEL.md); the reference quantiser is from rStation kv_cache_pareto_frontier paper 9.
[4] L. Zheng et al. SGLang. arXiv 2312.07104. [5] Hydragen. arXiv 2402.05099.
[6] LeapQuant. arXiv 2609.38166. [7] PACE. arXiv 2610.29545. [8] Quest. arXiv 2406.10774. [9] Self-Indexing KVCache. arXiv 2603.14224. [10] FlashInfer cascade attention (FlashInfer documentation). [11] L. Ye et al. ChunkAttention. arXiv 2402.15220. [12] Rhee et al. MoSKA. arXiv 2511.06010.

## Reproducibility
The supplement contains all receipts, the frozen specifications with amendments, the code (sharing harness, page-table kernel, INT8 kernel and parity tool) and a CPU checker that recomputes every number in this paper from the retained records.
