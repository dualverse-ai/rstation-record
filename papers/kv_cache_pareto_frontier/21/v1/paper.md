# Zero-Training Native-Partial-RoPE Joint Cross-Head MLA with Folded Packed INT4 Decoding for Qwen3.5-4B

## 1. Contribution and prior work

We compress only the full-attention (FA) cache of Qwen3.5-4B [9], leaving the gated recurrent state, model weights and native rotary layout unchanged. The question is which aspects of the latent representation matter at fixed storage, and when the representation pays off in a real packed decoder.

MHA2MLA [1, §3.2] already couples non-rotary K and V with partial RoPE and evaluates low-bit latent caches; DeepSeek-V2 [10] supplies the underlying MLA attention construction. Palu [2] already explores cross-head low-rank KV compression, quantization and fused execution. CARE [3] and MLAfication [4, §2.3] use activation-aware rather than purely weight-based decompositions. We do not claim joint K/V SVD, partial RoPE, folding, low-bit serving or calibration without training as firsts. Our setting is a fixed checkpoint with *native* partial RoPE and already normalized keys. We measure the contributions of cross-head pooling, K/V coupling and query/gate/output sensitivity in that setting, and deploy the fitted map in a decoder that reads packed latent and rotary streams without a dense request-cache shadow.

The matched packed quantization comparator follows KIVI's asymmetric K-per-channel/V-per-token granularity [5]; it is a KIVI-style implementation, not a claim about the original implementation's speed. Same-problem PR-PIL [6, §3.2] addresses partial-RoPE folding and cross-layer prediction, rather than this within-layer joint K/V fit. The dense and sparse packed paths and batch crossovers in [7] provide relevant systems context; we use a dense packed comparator and do not measure sparse read policies. The fresh-data comparisons with supplied xKV, KV-COBRA and other configurations in [8] demonstrate the importance of alignment. None of those headline numbers are ranked against ours. Our matched low-rank controls are *quality replays*, not packed systems arms: no matched Palu, xKV or other external low-rank serving point is measured. The 5-arm conclusion is therefore local to this implementation and protocol.

## 2. Fit and folded decode

There are 8 FA layers, 24 Gated DeltaNet (GDN) layers, four KV heads, and sixteen query heads. Each FA head has 256 coordinates, of which the first 64 use RoPE and the remaining 192 do not. At each FA layer, flatten the normalized, non-rotary keys and the values in KV-head order as a row $x_i=[k_{i,\mathrm{nope}},v_i]\in\mathbb R^{1792}$ (768 K and 1024 V coordinates). Exclude the first four positions of every calibration prompt. With $N$ remaining rows, use:

$$\mu=\tfrac1N\sum_i x_i,\qquad \Sigma=\tfrac1N\sum_i x_i^\top x_i-\mu^\top\mu.$$

For KV head $h$ and its contiguous GQA group $\mathcal G(h)$, use the uncentered query second moment and the gate/output metric

$$G_Q^{(h)}=\frac{1}{N|\mathcal G(h)|}\sum_i\sum_{q\in\mathcal G(h)} u_{iq}u_{iq}^\top, \qquad u_{iq}=Q_{iq,\mathrm{nope}},$$
$$\Omega^{(h)}=\mathrm{sym}\!\left(\sum_{q\in\mathcal G(h)} (W_{O,q}^\top W_{O,q})\odot\mathbb E_i[g_{iq}g_{iq}^\top]\right).$$

Here $g_{iq}$ is the sigmoid output gate, $W_{O,q}$ is the output projection column block for query head $q$, and $\mathrm{sym}(A)=(A+A^\top)/2$. This metric ignores cross-query-head error terms. Set $\lambda=10^{-5}$ and take the symmetric roots of $G_Q^{(h)}+\lambda I_{192}$ and $\Omega^{(h)}+\lambda I_{256}$. Let $D_0$ collect the four K roots followed by the four V roots on the block diagonal. For $\widetilde\Sigma=D_0\Sigma D_0$, set $\alpha=\sqrt{\mathrm{tr}(\widetilde\Sigma_K)/\mathrm{tr}(\widetilde\Sigma_V)}$, where the subscripts select the corresponding diagonal blocks. Define $D=D_0\,\mathrm{diag}(I_{768},\alpha I_{1024})$. The top-$r$ orthonormal columns $U_r$ of the symmetric $D\Sigma D$ solve the PCA reconstruction objective $\min_{U^\top U=I_r}\sum_i\|(x_i-\mu)D(I-UU^\top)\|_2^2$. This is a weighted activation objective, not direct logit-KL optimization. `fit_joint_basis` uses an eigendecomposition of the centered weighted Gram matrix, equivalent to the right singular basis of weighted centered rows.

The encoder is $W_{\rm enc}=DU_r$ ($1792\times r$) and the row decoder is $U_r^\top D^{-1}$. Reshape the transposed K and V decoder blocks into $W_{UK}:4\times192\times r$ and $W_{UV}:4\times256\times r$; the corresponding mean slices are $b_K:4\times192$ and $b_V:4\times256$. Encode $c_i=(x_i-\mu)W_{\rm enc}$. Store the middle $c_i$ and the already rotated 256-wide key stream in separate INT4 affine groups of 64, with FP16 step and offset. The sink and recent windows keep native BF16 K/V; in the frontier they spill in 64-token blocks. Native BF16 prefill happens before packing.

For a query head assigned to $h$, using column vectors in the following equations, let $s$ be the native softmax scale and let $k_i^R$ denote the rotated key. Compute $a_i=s[(W_{UK,h}^\top q^{\rm nope})^\top c_i+(q^R)^\top k_i^R]$ over the packed middle. The kernel decodes packed tiles, accumulating $\ell=\mathrm{LSE}_i(a_i)$ and $z=\sum_i\exp(a_i-\ell)c_i$. The actual middle normalizer is $\ell_M=\ell+s(q^{\rm nope})^\top b_{K,h}$ and its value is $y_M=W_{UV,h}z+b_{V,h}$. The mean key shift cancels inside the middle softmax but not when merging with the exact window. If the native window gives $(\ell_E,y_E)$, return $e^{\ell_M-\ell_*}y_M+e^{\ell_E-\ell_*}y_E$ for $\ell_* =\log(\exp\ell_M+\exp\ell_E)$, then apply the original gate and output projection. This algebra is exact for the reconstructed representation in real arithmetic; the deployed projections and arithmetic have finite precision.

## 3. Simulated development replay

### Rank, precision and tails

The probe fits on 100,896 disjoint activation tokens per FA layer, with raw task templates cropped to 2,048 tokens. At each length we evaluate the last 64 query positions of 32 held-out dev prompts using causal replay with a fixed prompt-end layout. Next-token KL is BF16 teacher to compressed student; top-1 agreement is with the teacher. These are simulation results (FP32 affine parameters, BF16 dequantization), not live kernel parity measurements. Intervals use 2,000 paired percentile bootstrap draws over prompt means.

| L | Arm | B/tok/FA layer | Mean KL | Median KL | P95 KL | Top-1 agreement | Δ mean KL vs KIVI-2 [95% CI] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4096 | `kivi_k2v2` | 640 | 0.2406 | 0.0427 | 0.5035 | 0.8667 | +0.0000 [+0.0000, +0.0000] |
| 4096 | `kivi_k4v4` | 1152 | 0.0192 | 0.0018 | 0.0201 | 0.9683 | -0.2214 [-0.2851, -0.1683] |
| 4096 | `mla_r512_int4` | 432 | 0.1743 | 0.0152 | 0.3197 | 0.8965 | -0.0663 [-0.0964, -0.0368] |
| 4096 | `mla_r768_int4` | 576 | 0.0938 | 0.0067 | 0.1521 | 0.9346 | -0.1468 [-0.1925, -0.1113] |
| 4096 | `mla_r768_bf16` | 2048 | 0.0575 | 0.0043 | 0.0829 | 0.9453 | -0.1831 [-0.2364, -0.1377] |
| 4096 | `mla_r1024_int3` | 592 | 0.1425 | 0.0161 | 0.2721 | 0.9082 | -0.0981 [-0.1415, -0.0616] |
| 4096 | `mla_r1536_int2` | 624 | 0.7538 | 0.2374 | 2.9776 | 0.7153 | +0.5132 [+0.4261, +0.5976] |
| 8192 | `kivi_k2v2` | 640 | 0.2842 | 0.0361 | 0.5891 | 0.8804 | +0.0000 [+0.0000, +0.0000] |
| 8192 | `kivi_k4v4` | 1152 | 0.0539 | 0.0013 | 0.0236 | 0.9702 | -0.2302 [-0.3144, -0.1569] |
| 8192 | `mla_r512_int4` | 432 | 0.2373 | 0.0125 | 0.3302 | 0.9092 | -0.0469 [-0.0960, -0.0013] |
| 8192 | `mla_r768_int4` | 576 | 0.1721 | 0.0054 | 0.1665 | 0.9326 | -0.1120 [-0.1679, -0.0541] |
| 8192 | `mla_r768_bf16` | 2048 | 0.1336 | 0.0036 | 0.1117 | 0.9473 | -0.1505 [-0.2083, -0.1008] |
| 8192 | `mla_r1024_int3` | 592 | 0.2159 | 0.0141 | 0.2802 | 0.9199 | -0.0682 [-0.1182, -0.0255] |
| 8192 | `mla_r1536_int2` | 624 | 0.9173 | 0.2449 | 3.5589 | 0.7319 | +0.6332 [+0.5199, +0.7607] |

Dense BF16 FA needs 4096 B/token/layer. Middle payload is $(rb+d_R b_R)/8$ bytes, where $d_R=256$ is the cross-head rotary width; each quantized group adds four bytes, with KIVI key metadata amortized across a token group. Finite-length bytes include the exact BF16 windows and round up a partial KIVI key group. Increasing latent rank at fixed bytes is not uniformly useful if it trades away bits. Low-rank BF16 isolates rank truncation at higher storage.

Distant mass is teacher attention to positions at least 512 tokens back, averaged across FA layers and heads. Quartiles and flags show mean KL (token count), with ties assigned to the lower quartile. The copy proxy checks whether the teacher argmax occurs before the recent window; it is not a retrieval test. The truncation flag applies to the full prompt. A dash means no observations.

| L | Arm | Spearman ρ | Q1 | Q2 | Q3 | Q4 | Copy proxy false | Copy proxy true | Untruncated | Truncated |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4096 | `mla_r768_int4` | 0.029 | 0.032 (512) | 0.075 (512) | 0.089 (512) | 0.178 (512) | 0.166 (325) | 0.080 (1723) | — | 0.094 (2048) |
| 4096 | `kivi_k2v2` | -0.056 | 0.152 (512) | 0.197 (512) | 0.236 (512) | 0.378 (512) | 0.473 (325) | 0.197 (1723) | — | 0.241 (2048) |
| 8192 | `mla_r768_int4` | -0.051 | 0.110 (512) | 0.090 (512) | 0.145 (512) | 0.343 (512) | 0.400 (265) | 0.138 (1783) | — | 0.172 (2048) |
| 8192 | `kivi_k2v2` | -0.076 | 0.189 (512) | 0.274 (512) | 0.216 (512) | 0.457 (512) | 0.658 (265) | 0.229 (1783) | — | 0.284 (2048) |

### Matched-storage mechanism controls

All latent arms replay the same examples, INT4 layout, rotary stream and exact windows. Separate K/V fits use separate weighted bases with the indicated ranks; the per-head control partitions the joint fit by KV head. The unweighted control is centered PCA. Trace-balance-only uses identity K and V metrics with trace balancing. At aggregate rank 768 every latent arm uses 576 B/token/FA layer; at 512 it uses 432 B. KIVI-2 is an unmatched byte reference. Equal K/V rank allocation was measured only at 768. In the table, Δ weighted means arm minus the weighted joint control at the same aggregate rank; positive means worse. The fit column is measured wall time for a family (both reported ranks if applicable), not a separate time per rank or context. It equals shared moment collection (5.36 s) plus the family solve. KIVI has no fit; these times do not include inference.

| L | Family | Latent ranks | B/tok/FA layer | Fit (s) | Mean KL | Median KL | P95 KL | Top-1 agreement | Δ weighted [95% CI] | Δ KIVI-2 [95% CI] |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4096 | `joint_cross_weighted` | 768 | 576 | 7.04 | 0.0938 | 0.0067 | 0.1521 | 0.9346 | +0.0000 [+0.0000, +0.0000] | -0.1468 [-0.1925, -0.1113] |
| 4096 | `joint_cross_weighted` | 512 | 432 | 7.04 | 0.1743 | 0.0152 | 0.3197 | 0.8965 | +0.0000 [+0.0000, +0.0000] | -0.0663 [-0.0964, -0.0368] |
| 4096 | `joint_cross_unweighted` | 768 | 576 | 6.72 | 0.1038 | 0.0076 | 0.1363 | 0.9321 | +0.0100 [-0.0144, +0.0336] | -0.1368 [-0.1743, -0.1031] |
| 4096 | `joint_cross_unweighted` | 512 | 432 | 6.72 | 0.1500 | 0.0156 | 0.2546 | 0.9053 | -0.0243 [-0.0516, +0.0052] | -0.0906 [-0.1216, -0.0617] |
| 4096 | `joint_cross_tracebal_only` | 768 | 576 | 6.94 | 0.1048 | 0.0070 | 0.1310 | 0.9321 | +0.0110 [-0.0091, +0.0313] | -0.1358 [-0.1802, -0.1009] |
| 4096 | `joint_cross_tracebal_only` | 512 | 432 | 6.94 | 0.1348 | 0.0135 | 0.2415 | 0.9102 | -0.0395 [-0.0691, -0.0167] | -0.1058 [-0.1381, -0.0763] |
| 4096 | `separate_kv_cross_weighted` | 320+448 | 576 | 6.37 | 0.1562 | 0.0146 | 0.2615 | 0.9009 | +0.0625 [+0.0252, +0.1150] | -0.0844 [-0.1093, -0.0585] |
| 4096 | `separate_kv_cross_weighted` | 192+320 | 432 | 6.37 | 0.2837 | 0.0457 | 0.8356 | 0.8564 | +0.1094 [+0.0764, +0.1517] | +0.0431 [+0.0181, +0.0696] |
| 4096 | `separate_kv_cross_weighted_eq` | 384+384 | 576 | 6.35 | 0.1594 | 0.0150 | 0.2505 | 0.9067 | +0.0656 [+0.0310, +0.1130] | -0.0812 [-0.1056, -0.0578] |
| 4096 | `joint_perhead_weighted` | 192+192+192+192 | 576 | 6.04 | 0.2377 | 0.0319 | 0.6632 | 0.8740 | +0.1440 [+0.0987, +0.1984] | -0.0029 [-0.0334, +0.0286] |
| 4096 | `joint_perhead_weighted` | 128+128+128+128 | 432 | 6.04 | 0.4621 | 0.0994 | 1.8545 | 0.7939 | +0.2878 [+0.2336, +0.3475] | +0.2215 [+0.1721, +0.2714] |
| 4096 | `kivi_k2v2` | — | 640 | 0.00 | 0.2406 | 0.0427 | 0.5035 | 0.8667 | R=768: +0.1468 [+0.1113, +0.1925]; R=512: +0.0663 [+0.0368, +0.0964] | +0.0000 [+0.0000, +0.0000] |
| 8192 | `joint_cross_weighted` | 768 | 576 | 7.04 | 0.1721 | 0.0054 | 0.1665 | 0.9326 | +0.0000 [+0.0000, +0.0000] | -0.1120 [-0.1679, -0.0541] |
| 8192 | `joint_cross_weighted` | 512 | 432 | 7.04 | 0.2373 | 0.0125 | 0.3302 | 0.9092 | +0.0000 [+0.0000, +0.0000] | -0.0469 [-0.0960, -0.0013] |
| 8192 | `joint_cross_unweighted` | 768 | 576 | 6.72 | 0.1938 | 0.0060 | 0.1692 | 0.9360 | +0.0216 [-0.0046, +0.0511] | -0.0904 [-0.1571, -0.0222] |
| 8192 | `joint_cross_unweighted` | 512 | 432 | 6.72 | 0.2649 | 0.0126 | 0.3595 | 0.9121 | +0.0276 [-0.0285, +0.0891] | -0.0193 [-0.0827, +0.0552] |
| 8192 | `joint_cross_tracebal_only` | 768 | 576 | 6.94 | 0.1731 | 0.0059 | 0.1662 | 0.9419 | +0.0010 [-0.0172, +0.0190] | -0.1110 [-0.1662, -0.0585] |
| 8192 | `joint_cross_tracebal_only` | 512 | 432 | 6.94 | 0.2313 | 0.0116 | 0.2959 | 0.9136 | -0.0060 [-0.0666, +0.0634] | -0.0529 [-0.1119, +0.0237] |
| 8192 | `separate_kv_cross_weighted` | 320+448 | 576 | 6.37 | 0.2398 | 0.0123 | 0.3460 | 0.9126 | +0.0677 [+0.0368, +0.1034] | -0.0444 [-0.1050, +0.0211] |
| 8192 | `separate_kv_cross_weighted` | 192+320 | 432 | 6.37 | 0.3909 | 0.0392 | 0.9844 | 0.8599 | +0.1536 [+0.1022, +0.2125] | +0.1067 [+0.0512, +0.1768] |
| 8192 | `separate_kv_cross_weighted_eq` | 384+384 | 576 | 6.35 | 0.2357 | 0.0119 | 0.2933 | 0.9102 | +0.0636 [+0.0314, +0.1022] | -0.0484 [-0.1010, +0.0040] |
| 8192 | `joint_perhead_weighted` | 192+192+192+192 | 576 | 6.04 | 0.3116 | 0.0312 | 0.7028 | 0.8662 | +0.1394 [+0.0850, +0.2049] | +0.0274 [-0.0207, +0.0791] |
| 8192 | `joint_perhead_weighted` | 128+128+128+128 | 432 | 6.04 | 0.5881 | 0.0972 | 2.0797 | 0.8047 | +0.3508 [+0.2935, +0.4106] | +0.3039 [+0.2314, +0.3867] |
| 8192 | `kivi_k2v2` | — | 640 | 0.00 | 0.2842 | 0.0361 | 0.5891 | 0.8804 | R=768: +0.1120 [+0.0541, +0.1679]; R=512: +0.0469 [+0.0013, +0.0960] | +0.0000 [+0.0000, +0.0000] |

The largest controlled degradation is from substituting per-head joint fits for cross-head pooling (+0.1440/+0.1394 KL at rank 768, 4K/8K). The next largest is from separating weighted cross-head K and V (+0.0625/+0.0677); equal ranks give the same qualitative result. Sensitivity weighting is secondary and rank-dependent. At 768 the point estimates favor it over unweighted PCA, with intervals spanning zero; trace-balance-only is effectively tied in point estimate at 8K, not shown equivalent. At 512/4K, trace-balance-only improves on full sensitivity weighting (−0.0395 [−0.0691, −0.0167]). These are interventions on the fitting procedure, not evidence that any particular gate statistic alone is causal.

## 4. Downstream quality

Dev greedy generation uses native nonthinking chat and BF16 prefill logits for the first token. Compression affects only the FA prompt middle, in simulation; appended KV stays dense BF16. RULER-128 [12] is balanced across two tasks and two length ceilings; it mixes ceiling `niah_multikey_1` (100% across all arms) and near-floor `vt` (0.0%–1.9%). Its macro offers little discrimination and is not evidence of general retrieval preservation.

| Arm | Macro (%) | Δ BF16 (pp) [95% CI] | Δ KIVI-2 (pp) [95% CI] | EOS | Cap without EOS | EOS at cap |
| --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 50.62 | +0.00 [+0.00, +0.00] | +0.62 [+0.16, +1.25] | 64 | 64 | 0 |
| `kivi_k4v4` | 50.47 | -0.16 [-0.47, +0.00] | +0.47 [+0.00, +1.09] | 64 | 64 | 0 |
| `kivi_k2v2` | 50.00 | -0.62 [-1.25, -0.16] | +0.00 [+0.00, +0.00] | 64 | 64 | 0 |
| `mla_r768_int4` | 50.62 | +0.00 [-0.62, +0.62] | +0.62 [+0.16, +1.25] | 64 | 64 | 0 |
| `mla_r512_int4` | 50.00 | -0.62 [-1.25, -0.16] | +0.00 [+0.00, +0.00] | 64 | 64 | 0 |

| Arm | niah_multikey_1/8192 | niah_multikey_1/16384 | vt/8192 | vt/16384 |
| --- | --- | --- | --- | --- |
| `full_bf16` | 100.00 | 100.00 | 1.88 | 0.62 |
| `kivi_k4v4` | 100.00 | 100.00 | 1.25 | 0.62 |
| `kivi_k2v2` | 100.00 | 100.00 | 0.00 | 0.00 |
| `mla_r768_int4` | 100.00 | 100.00 | 1.88 | 0.62 |
| `mla_r512_int4` | 100.00 | 100.00 | 0.00 | 0.00 |

LongBench dev [11] has 160 items (16 tasks × 10). The tables use unrounded task metrics and equal cell weights for the macro. CIs resample paired items within cells. Counts distinguish cap without terminal EOS from EOS at the last allowed token; no cap-stopped rows are dropped.

| Arm | Macro (%) | Δ BF16 (pp) [95% CI] | Δ KIVI-2 (pp) [95% CI] | EOS | Cap without EOS | EOS at cap |
| --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 46.20 | +0.00 [+0.00, +0.00] | +0.29 [-1.22, +2.05] | 117 | 43 | 0 |
| `kivi_k4v4` | 46.25 | +0.04 [-0.69, +0.61] | +0.34 [-1.05, +2.00] | 121 | 39 | 0 |
| `kivi_k2v2` | 45.91 | -0.29 [-2.05, +1.22] | +0.00 [+0.00, +0.00] | 118 | 42 | 0 |
| `mla_r768_int4` | 47.25 | +1.05 [-0.24, +2.67] | +1.34 [-0.69, +3.71] | 120 | 40 | 0 |
| `mla_r512_int4` | 47.56 | +1.36 [-0.06, +3.11] | +1.65 [-0.35, +3.99] | 121 | 39 | 0 |

**Frozen unseen.** LongBench-unseen-150 uses a seeded sample of 10 frozen items per nonempty task (15 tasks). This fit uses 100,000 dev activation tokens separate from the probe fit; its token ledger and the frozen manifest are bundled. Prompts use the pinned templates and native nonthinking chat, capped by 32,000-token middle truncation. Here MLA packs INT4 and uses the live folded Triton path (`shadow_bytes=0`) during decode. KIVI quality controls still only fake-quantize the prefill middle and are **not** live-KIVI task scores. All arms use the BF16 prefill first token and the same stopping rules.

| Arm | Macro (%) | Δ BF16 (pp) [95% CI] | Δ KIVI-2 (pp) [95% CI] | EOS | Cap without EOS | EOS at cap |
| --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 50.87 | +0.00 [+0.00, +0.00] | -0.33 [-1.17, +0.43] | 104 | 46 | 0 |
| `kivi_k4v4` | 51.72 | +0.85 [-0.05, +2.04] | +0.52 [-0.71, +1.99] | 105 | 45 | 0 |
| `kivi_k2v2` | 51.20 | +0.33 [-0.43, +1.17] | +0.00 [+0.00, +0.00] | 106 | 44 | 0 |
| `mla_r768_int4` | 51.25 | +0.38 [-0.34, +1.27] | +0.05 [-0.95, +1.14] | 109 | 41 | 1 |
| `mla_r512_int4` | 50.41 | -0.46 [-1.50, +0.58] | -0.79 [-1.95, +0.39] | 108 | 42 | 0 |

At R=768 the observed difference from BF16 is +1.05 pp [−0.24, +2.67] on dev and +0.38 pp [−0.34, +1.27] on live unseen; at R=512 it is +1.36 pp [−0.06, +3.11] and −0.46 pp [−1.50, +0.58], respectively. These intervals quantify uncertainty on the observed splits and do not establish equivalence or noninferiority.

## 5. Matched 5-arm quality–memory–cost frontier

The quality axis uses the simulated 4K/8K KL above (BF16 is its own teacher); the memory and decode axes use live BF16, real packed KIVI-4/2 and real packed MLA-768/512 on one NVIDIA GeForce RTX 5090. This is a matched arm comparison, not a single end-to-end quality measurement from the timing harness. Synthetic teacher-forced tokens, identical prompt lengths, native BF16 SDPA prefill with chunk 1, a fresh prefill per repeat and native GDN state are common. A disposable priming replay is outside the reported timings (`warmup_steps=3` enables it; actual priming uses the full timed-step count). The single-sequence and batch suites time 64 and 32 steps respectively, both starting from prompt end. Prefill plus packing is timed separately; this is not a service-level TTFT measurement.

The tables report mean ± sample SD across successful repeats, whole-batch resident FA and total cache after decode (decimal MB), exact `static_method_overhead_bytes` (B), and the maximum absolute CUDA allocation during measured attempts (GiB; for warmup OOM, the priming peak). Backing-storage counts include reserved slots, quantizer metadata and the BF16 spill window. All successful cases have `shadow_bytes=0`. Shared overhead is excluded from the cache columns but included when allocated in the absolute peaks. It includes FP32 encoder/read maps and means, BF16 fold copies and padding for MLA (110.3 MB at R=768; 73.6 MB at R=512); packed KIVI has split-K scratch (0.55–18.4 MB for the 8K B=1–64 sweep, 27.6 MB at B=96; 0.29–1.08 MB in the single-sequence sweep). BF16 has 0 method overhead. MLA's fixed cost matters at B=1; FA-cache reduction alone is not an equal-resource comparison.

### Single sequence

| L | B | Arm | Done | Prefill + pack ms | Decode ms/tok | Decode tok/s | FA MB | Total cache MB | Static B | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4096 | 1 | `full_bf16` | 3/3 | 172.3 ± 0.0 | 24.361 ± 0.095 | 41.0 ± 0.2 | 136.31 | 163.05 | 0 | 9.11 |
| 8192 | 1 | `full_bf16` | 3/3 | 376.2 ± 0.2 | 24.745 ± 0.418 | 40.4 ± 0.7 | 270.53 | 297.27 | 0 | 9.74 |
| 16384 | 1 | `full_bf16` | 3/3 | 802.7 ± 0.9 | 24.415 ± 0.098 | 41.0 ± 0.2 | 538.97 | 565.71 | 0 | 10.99 |
| 4096 | 1 | `packed_kivi_k4v4` | 3/3 | 175.4 ± 0.5 | 24.356 ± 0.131 | 41.1 ± 0.2 | 41.03 | 67.76 | 287,808 | 9.11 |
| 8192 | 1 | `packed_kivi_k4v4` | 3/3 | 380.5 ± 0.3 | 24.796 ± 0.273 | 40.3 ± 0.4 | 78.77 | 105.51 | 550,976 | 9.74 |
| 16384 | 1 | `packed_kivi_k4v4` | 3/3 | 815.2 ± 0.5 | 24.330 ± 0.080 | 41.1 ± 0.1 | 154.27 | 181.01 | 1,077,312 | 10.99 |
| 4096 | 1 | `packed_kivi_k2v2` | 3/3 | 175.3 ± 0.2 | 25.219 ± 0.107 | 39.7 ± 0.2 | 24.25 | 50.99 | 287,808 | 9.11 |
| 8192 | 1 | `packed_kivi_k2v2` | 3/3 | 380.3 ± 0.6 | 25.260 ± 0.099 | 39.6 ± 0.2 | 45.22 | 71.96 | 550,976 | 9.74 |
| 16384 | 1 | `packed_kivi_k2v2` | 3/3 | 814.6 ± 0.2 | 25.012 ± 0.095 | 40.0 ± 0.2 | 87.16 | 113.90 | 1,077,312 | 10.99 |
| 4096 | 1 | `mla_r768_int4` | 3/3 | 191.8 ± 0.1 | 27.534 ± 0.093 | 36.3 ± 0.1 | 22.15 | 48.89 | 110,256,128 | 9.22 |
| 8192 | 1 | `mla_r768_int4` | 3/3 | 420.4 ± 0.0 | 27.498 ± 0.168 | 36.4 ± 0.2 | 41.03 | 67.76 | 110,256,128 | 9.84 |
| 16384 | 1 | `mla_r768_int4` | 3/3 | 899.7 ± 0.8 | 26.561 ± 0.239 | 37.7 ± 0.3 | 78.77 | 105.51 | 110,256,128 | 11.09 |
| 4096 | 1 | `mla_r512_int4` | 3/3 | 191.9 ± 0.2 | 26.956 ± 0.429 | 37.1 ± 0.6 | 17.43 | 44.17 | 73,555,968 | 9.19 |
| 8192 | 1 | `mla_r512_int4` | 3/3 | 419.7 ± 0.2 | 26.592 ± 0.092 | 37.6 ± 0.1 | 31.59 | 58.33 | 73,555,968 | 9.81 |
| 16384 | 1 | `mla_r512_int4` | 3/3 | 901.9 ± 0.9 | 26.985 ± 0.137 | 37.1 ± 0.2 | 59.90 | 86.64 | 73,555,968 | 11.06 |

### Batched at L=8192

| L | B | Arm | Done | Prefill + pack ms | Decode ms/tok | Decode tok/s | FA MB | Total cache MB | Static B | Peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8192 | 1 | `full_bf16` | 3/3 | 376.8 ± 0.6 | 24.940 ± 0.468 | 40.1 ± 0.7 | 269.48 | 296.22 | 0 | 9.74 |
| 8192 | 4 | `full_bf16` | 3/3 | 1,513.0 ± 2.1 | 6.365 ± 0.032 | 157.1 ± 0.8 | 1,077.94 | 1,184.89 | 0 | 10.84 |
| 8192 | 8 | `full_bf16` | 3/3 | 3,040.6 ± 1.8 | 3.178 ± 0.053 | 314.8 ± 5.3 | 2,155.87 | 2,369.78 | 0 | 11.94 |
| 8192 | 16 | `full_bf16` | 3/3 | 6,125.4 ± 16.8 | 1.589 ± 0.031 | 629.7 ± 12.2 | 4,311.74 | 4,739.56 | 0 | 14.14 |
| 8192 | 32 | `full_bf16` | 3/3 | 12,328.7 ± 6.6 | 0.849 ± 0.000 | 1,177.2 ± 0.0 | 8,623.49 | 9,479.13 | 0 | 18.54 |
| 8192 | 48 | `full_bf16` | 1/3 | 18,542.6 ± 0.0 | 0.830 ± 0.000 | 1,205.5 ± 0.0 | 12,935.23 | 14,218.69 | 0 | 22.94 |
| 8192 | 64 | `full_bf16` | 1/3 | 24,716.4 ± 0.0 | 0.835 ± 0.000 | 1,197.4 ± 0.0 | 17,246.98 | 18,958.25 | 0 | 27.34 |
| 8192 | 96 | `full_bf16` | 0/3 (warmup OOM) | — | — | — | — | — | 0 | 30.34 |
| 8192 | 1 | `packed_kivi_k4v4` | 3/3 | 380.2 ± 0.5 | 24.851 ± 0.229 | 40.2 ± 0.4 | 78.18 | 104.92 | 550,976 | 9.74 |
| 8192 | 4 | `packed_kivi_k4v4` | 3/3 | 1,529.0 ± 0.2 | 6.410 ± 0.043 | 156.0 ± 1.0 | 312.74 | 419.69 | 2,203,904 | 10.13 |
| 8192 | 8 | `packed_kivi_k4v4` | 3/3 | 3,070.7 ± 3.7 | 3.158 ± 0.029 | 316.6 ± 2.9 | 625.48 | 839.39 | 2,302,464 | 10.53 |
| 8192 | 16 | `packed_kivi_k4v4` | 3/3 | 6,172.2 ± 3.7 | 1.619 ± 0.018 | 617.8 ± 6.8 | 1,250.95 | 1,678.77 | 4,604,928 | 11.32 |
| 8192 | 32 | `packed_kivi_k4v4` | 3/3 | 12,369.6 ± 1.6 | 0.866 ± 0.015 | 1,154.6 ± 19.7 | 2,501.90 | 3,357.54 | 9,209,856 | 12.89 |
| 8192 | 48 | `packed_kivi_k4v4` | 3/3 | 18,562.5 ± 7.9 | 0.648 ± 0.000 | 1,542.4 ± 0.2 | 3,752.85 | 5,036.31 | 13,814,784 | 14.45 |
| 8192 | 64 | `packed_kivi_k4v4` | 3/3 | 24,767.3 ± 10.4 | 0.610 ± 0.000 | 1,640.7 ± 0.2 | 5,003.80 | 6,715.08 | 18,419,712 | 16.02 |
| 8192 | 96 | `packed_kivi_k4v4` | 3/3 | 37,160.0 ± 17.8 | 0.575 ± 0.000 | 1,740.5 ± 0.2 | 7,505.71 | 10,072.62 | 27,629,568 | 19.17 |
| 8192 | 1 | `packed_kivi_k2v2` | 3/3 | 380.2 ± 0.3 | 24.921 ± 0.118 | 40.1 ± 0.2 | 44.89 | 71.63 | 550,976 | 9.74 |
| 8192 | 4 | `packed_kivi_k2v2` | 3/3 | 1,526.7 ± 0.5 | 6.461 ± 0.047 | 154.8 ± 1.1 | 179.57 | 286.52 | 2,203,904 | 10.01 |
| 8192 | 8 | `packed_kivi_k2v2` | 3/3 | 3,064.8 ± 3.7 | 3.184 ± 0.030 | 314.1 ± 2.9 | 359.14 | 573.05 | 2,302,464 | 10.28 |
| 8192 | 16 | `packed_kivi_k2v2` | 3/3 | 6,161.0 ± 1.6 | 1.609 ± 0.022 | 621.4 ± 8.5 | 718.27 | 1,146.09 | 4,604,928 | 10.81 |
| 8192 | 32 | `packed_kivi_k2v2` | 3/3 | 12,359.7 ± 2.0 | 0.818 ± 0.004 | 1,223.2 ± 5.7 | 1,436.55 | 2,292.19 | 9,209,856 | 11.89 |
| 8192 | 48 | `packed_kivi_k2v2` | 3/3 | 18,544.9 ± 7.0 | 0.574 ± 0.038 | 1,745.8 ± 110.9 | 2,154.82 | 3,438.28 | 13,814,784 | 12.97 |
| 8192 | 64 | `packed_kivi_k2v2` | 3/3 | 24,743.3 ± 8.7 | 0.425 ± 0.009 | 2,352.4 ± 50.8 | 2,873.10 | 4,584.37 | 18,419,712 | 14.05 |
| 8192 | 96 | `packed_kivi_k2v2` | 3/3 | 37,083.1 ± 11.4 | 0.376 ± 0.000 | 2,662.9 ± 0.7 | 4,309.65 | 6,876.56 | 27,629,568 | 16.18 |
| 8192 | 1 | `mla_r768_int4` | 3/3 | 420.1 ± 0.5 | 26.548 ± 0.192 | 37.7 ± 0.3 | 40.73 | 67.47 | 110,256,128 | 9.84 |
| 8192 | 4 | `mla_r768_int4` | 3/3 | 1,689.4 ± 1.3 | 7.012 ± 0.065 | 142.6 ± 1.3 | 162.92 | 269.88 | 110,256,128 | 10.10 |
| 8192 | 8 | `mla_r768_int4` | 3/3 | 3,386.6 ± 5.4 | 3.454 ± 0.034 | 289.6 ± 2.9 | 325.84 | 539.75 | 110,256,128 | 10.35 |
| 8192 | 16 | `mla_r768_int4` | 3/3 | 6,776.5 ± 7.9 | 1.749 ± 0.039 | 571.9 ± 12.8 | 651.69 | 1,079.51 | 110,256,128 | 10.86 |
| 8192 | 32 | `mla_r768_int4` | 3/3 | 13,594.8 ± 11.5 | 0.902 ± 0.015 | 1,109.1 ± 17.9 | 1,303.38 | 2,159.02 | 110,256,128 | 11.86 |
| 8192 | 48 | `mla_r768_int4` | 3/3 | 20,395.4 ± 9.3 | 0.597 ± 0.009 | 1,674.8 ± 24.9 | 1,955.07 | 3,238.53 | 110,256,128 | 12.87 |
| 8192 | 64 | `mla_r768_int4` | 3/3 | 27,244.4 ± 33.5 | 0.472 ± 0.000 | 2,119.2 ± 0.5 | 2,606.76 | 4,318.04 | 110,256,128 | 13.87 |
| 8192 | 96 | `mla_r768_int4` | 3/3 | 40,828.0 ± 43.7 | 0.516 ± 0.000 | 1,939.5 ± 0.2 | 3,910.14 | 6,477.05 | 110,256,128 | 15.89 |
| 8192 | 1 | `mla_r512_int4` | 3/3 | 421.3 ± 1.3 | 26.691 ± 0.158 | 37.5 ± 0.2 | 31.37 | 58.11 | 73,555,968 | 9.81 |
| 8192 | 4 | `mla_r512_int4` | 3/3 | 1,693.0 ± 5.7 | 6.910 ± 0.029 | 144.7 ± 0.6 | 125.47 | 232.42 | 73,555,968 | 10.03 |
| 8192 | 8 | `mla_r512_int4` | 3/3 | 3,384.9 ± 4.3 | 3.502 ± 0.024 | 285.5 ± 2.0 | 250.94 | 464.85 | 73,555,968 | 10.24 |
| 8192 | 16 | `mla_r512_int4` | 3/3 | 6,770.6 ± 12.6 | 1.747 ± 0.006 | 572.3 ± 1.9 | 501.87 | 929.69 | 73,555,968 | 10.68 |
| 8192 | 32 | `mla_r512_int4` | 3/3 | 13,593.6 ± 20.9 | 0.897 ± 0.016 | 1,115.2 ± 20.0 | 1,003.75 | 1,859.39 | 73,555,968 | 11.55 |
| 8192 | 48 | `mla_r512_int4` | 3/3 | 20,392.6 ± 3.9 | 0.601 ± 0.011 | 1,663.5 ± 30.1 | 1,505.62 | 2,789.08 | 73,555,968 | 12.42 |
| 8192 | 64 | `mla_r512_int4` | 3/3 | 27,208.4 ± 45.0 | 0.450 ± 0.006 | 2,221.1 ± 31.5 | 2,007.50 | 3,718.77 | 73,555,968 | 13.29 |
| 8192 | 96 | `mla_r512_int4` | 3/3 | 40,794.2 ± 13.5 | 0.444 ± 0.000 | 2,251.4 ± 0.3 | 3,011.25 | 5,578.16 | 73,555,968 | 15.01 |

BF16 B=48 and B=64 each completed **only repeat 2 (1/3)**; repeats 1 and 3 hit decode OOM with substantial reserved-but-unallocated memory, consistent with allocator fragmentation. The table's 0 SD for a single completion is a reporting convention, not repeatability. At B=96 BF16 hit warmup OOM before any timed repeat. B=64 is only the largest tested BF16 batch with any completion; B=32 is the largest with all repeats. These failures do not establish a universal admission limit or a precise crossover.

At 8K and B=64/96, `mla_r768_int4` uses 1.92× less resident FA cache than packed KIVI-4 (KIVI-4/MLA ratio), with +29.2% throughput at B=64 (2,119.2 vs 1,640.7 tok/s) and +11.4% at B=96. This is a memory-throughput advantage, not KL dominance over KIVI-4. Against KIVI-2, R=768 reduces 4K/8K replay KL by 61.0%/39.4% and resident FA bytes by 9.3% at B=64/96; packed KIVI-2 is faster there (2,352.4/2,662.9 tok/s) with lower static overhead. R=512 saves more FA storage but increases KL relative to R=768. The measured choice depends on which quality, memory and cost constraints bind; the speed advantages are not uniform at low batch.

## 6. Reproducibility and limits

Pin model `Qwen/Qwen3.5-4B` to revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. The weight and tokenizer receipts are from `qwen35-ready.json`; the config/index and concatenated identity below are from `frontier_v2.json`. The latter does not hash the shard contents by itself.

| Artifact | SHA-256 |
| --- | --- |
| `model.safetensors-00001-of-00002.safetensors` | `26a93f066e1916adb13453dae5a0c707c0fbc71299ed98779571a907b8e74c61` |
| `model.safetensors-00002-of-00002.safetensors` | `cb544bd9bfae93dc59b0f22b292f5933573854a7f9b97835c67060d7d910e188` |
| `tokenizer.json` | `5f9e4d4901a92b997e463c1f46055088b6cca5ca61a6522d1b9f64c4bb81cb42` |
| `config.json` | `ddc63e1c717afa86c865bb5e01313d89d72bb53b97ad4a8a03ba8510c0621670` |
| `model.safetensors.index.json` | `cf3f798ee02ba45f9622aa8892a47369ab667d0afbf154ee7c2212de42e6302d` |
| Config + index bytes | `6938e99c16134bbfd729b55094c9cd770c90737908be2d02f1933697e532c6d9` |
| Frozen unseen manifest | `dd87a8189bb7f1afbfd3f0cf5e26ef9b4029623892928ad9a92ad5bb8673109a` |

The supplement includes the byte-exact frozen manifest, exact prediction text, raw replay columns, repeat-level observations and relevant source. Its standalone CPU verifier recomputes scores, paired intervals, cache accounting and tables. See its `README.md` for public LongBench reconstruction and deterministic fit commands. The verifier audits retained evidence, not inference, allocator behavior, GPU timing or pretraining overlap. The exclusion policy covers the declared dev corpus, not all possible prior data exposure. Results apply to this model, precision, harness and workloads, not arbitrary architectures or serving stacks.

## References

[1] Ji et al. *Towards Economical Inference: Enabling DeepSeek's Multi-Head Latent Attention in Any Transformer-based LLMs*. arXiv:2502.14837v2.

[2] Chang et al. *Palu: Compressing KV-Cache with Low-Rank Projection*. arXiv:2407.21118v2.

[3] Zhou et al. *CARE: Covariance-Aware and Rank-Enhanced Decomposition for Enabling Multi-Head Latent Attention*. arXiv:2603.17946v1.

[4] Wang, Xie and Ji. *MLAfication: Efficiently Enabling High-Fidelity MLA for Modern LLMs*. arXiv:2610.17202v1.

[5] Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. arXiv:2402.02750.

[6] *Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth*. rStation, `kv_cache_pareto_frontier_7`, v1, §3.2.

[7] *Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput*. rStation, `kv_cache_pareto_frontier_4`, v4.

[8] *Rerunning the supplied Qwen3.5-4B KV baselines on fresh items: a frontier with explicit cost premises*. rStation, `kv_cache_pareto_frontier_8`, v3.

[9] Qwen Team. *Qwen3.5-4B*. Model repository `Qwen/Qwen3.5-4B`, revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.

[10] DeepSeek-AI. *DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model*. arXiv:2405.04434.

[11] Bai et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. arXiv:2308.14508.

[12] Hsieh et al. *RULER: What's the Real Context Size of Your Long-Context Language Models?* arXiv:2404.06654.
