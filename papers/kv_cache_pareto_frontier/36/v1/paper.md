# Routing-Native `(mid, rad)` + Signless `UE4M4(bias=10)` Metadata: Breaking the 13%–15% FP16 Quantization-Metadata Wall Across Looped and Hybrid-GDN KV Caches

## 1. Introduction

Quantization metadata accounts for 14.58% of the resident Ouro-1.4B Loop-KLT/Page64-V/EigenCull cache (300.22 MB at 32K) and 13.33% of the Qwen3.5-4B folded Tiered-360 MLA/Page64/EigenCull packed middle (48.0 B/tok/FA). Naive signed FP8x2 `(E4M3, E5M2)` wastes its scale sign bit on strictly nonnegative step sizes; more importantly, noisy `(low, delta)` coordinates couple scale quantization error directly into the reconstructed page centroid used by zero-extra-byte ellipsoidal page routing. Neither coordinate change nor unsigned scale precision alone recovers both reconstruction fidelity and routing agreement in our matched $2 \times 2$ real-KV ablation. We instead store the group midpoint directly in signed `E4M3FN` and the nonnegative half-span (radius) in signless `UE4M4(bias=10)`. For Qwen3.5-4B, a tier-selective symmetric `c2` arm drops the `c2` midpoint allocation entirely. Both variants require zero metadata calibration, zero anchor bytes, and zero second-level scale fetches, leaving all inherited projections and Loop-KLT bases unchanged.

The physical zero-shadow layouts reduce Ouro-1.4B resident storage at 32K from **2,058,731,520 → 1,908,621,312 B** (1.2782 → 1.1850 bpe) and the Qwen3.5-4B packed middle from **360.0 → 336.0 / 331.5 B/tok/FA**. We pair the causal mechanism study, an emulated real-KV comparison against practical double-quantization controls, and an empirical range audit with three freshly constructed zero-overlap cohorts plus shard 0/4 of our pre-existing held-out `GSM8K-unseen-v1` split, alongside matched RTX 5090D serving sweeps separating prefill/TTFT, full-model decode rate, and complete-request output rate. On Ouro-1.4B, the physical arm succeeds at $12 \times 32\text{K}$ (**135.0 tok/s** full-model decode) where the matched FP16 baseline OOMs. In the matched 30-cell Qwen chunked serving sweep, the physical arms succeeded at **192×32K (3,365.8 / 3,483.8 decode tok/s); 96×65K (2,602.6 decode tok/s); 32×131K (1,164.1 decode tok/s)** where the matched FP16 baseline OOM'd. All prespecified receipts for this package are complete; inference is restricted to the frozen zero-overlap cohorts and the reported GSM8K shard.

### Related work and positioning

Compressing quantization metadata is established prior work. QLoRA [1] applies double quantization (quantizing per-block FP32 absmax constants into FP8 with a second-level FP32 scale over blocks of 256 constants, adding $0.127$ bits/parameter) for symmetric weight quantization. For KV caches, NSNQuant [2, Section 3.5 and Appendix C.6] applies double quantization (4-bit/8-bit RTN in groups of 32 with second-level FP16 scales) to normalization offsets and scales in calibration-free vector quantization. OCP microscaling (MXFP) [3] shares an `E8M0` power-of-two exponent per block, and NVIDIA's NVFP4 [4] pairs `E4M3` block scales with a second-level FP32 tensor scale for symmetric floating-point payloads.

Our intervention targets a narrower, distinct interaction: asymmetric affine KV quantization coupled to zero-extra-byte ellipsoidal page routing. Rather than introducing a two-level metadata hierarchy (which adds second-level scale tensors, block-index arithmetic, and extra memory loads inside sparse page-scoring and decode kernels), our single-level `(E4M3FN mid, UE4M4(bias=10) rad)` representation stores the exact routing center and half-axis directly in two register-decoded bytes. Section 3 compares this single-level scheme directly against practical 4-bit and 8-bit double-quantization controls at their actual total-byte budgets.

KIVI [5] separates per-channel key quantization from per-token value quantization, and KVQuant [6] studies channel-wise nonuniform KV quantization and outlier handling. On looped transformers, LoopVQ [7] compresses caches via learned vector codebooks and TuckerShared [8] shares a multi-axis factorization across loop iterations. Our prior published studies established the Qwen3.5-4B folded tiered full-state layout [9], Ouro-1.4B Loop-KLT and EigenCull [10, 11], Ouro-1.4B Page64-V [12], and Qwen3.5-4B MLA-EigenCull [13]. Here we keep those inherited transforms, integer payload layouts, and routing policies fixed and reduce their shared **13.33%–14.58%** FP16 affine metadata floor.

## 2. Executable codec, notation, and inherited routing

### Parent architectures and tier notation

- **Qwen3.5-4B (hybrid recurrent + sparse full attention):** 32 layers comprising 24 Gated DeltaNet (`GDN`, fixed-size recurrent state quantized to per-group-32 INT8) layers and 8 Full-Attention (`FA`) layers (`L3, L7, L11, L15, L19, L23, L27, L31`). In each FA layer [9, 13], the middle cache stores 64-token pages (`Page64`) split into three compressed tiers: `c4` (high-energy folded joint KV latent channels quantized to INT4 per channel over each 64-token page), `c2` (tail latent channels quantized to INT2 in per-token groups of 64 channels), and `krope` (rotary key slice, $4 \times 64$ channels, quantized to INT4 per channel over each 64-token page).
- **Ouro-1.4B (4-loop shared-weight transformer):** 24 transformer layers iterated across 4 recurrent loops, compressed via a calibrated Loop-KLT eigenbasis across the 4-loop axis [10, 11, 12]. The active Page64 per-channel quantized tiers are `K_m0` (INT4 Mode-0 keys), `K_m1` (INT2 Mode-1 keys), and `V_m0` (INT2 Mode-0 values); Modes 2–3 are truncated under the inherited `k150_v050_pageV` allocation [12].

### Routing-native `(mid, rad)` + `UE4M4(bias=10)` codec

For a quantization group with extrema $\ell = \min x$ and $h = \max x$ and $b$-bit integer payload range $L = 2^b - 1$ ($b \in \{2, 4\}$), we parameterize the group by its midpoint and nonnegative radius:

$$
m = \frac{h + \ell}{2}, \qquad r = \frac{h - \ell}{2} \ge 0.
$$

The midpoint is quantized to finite `E4M3FN` ($\hat{m} \in [-448, 448]$), and the radius $r$ is clamped to $[0, 62]$ and encoded as an unsigned 8-bit `UE4M4(bias=10)` code $u \in \{0, \dots, 255\}$ with 4 exponent bits $e = \lfloor u / 16 \rfloor$ and 4 mantissa bits $f = u \bmod 16$:

$$
\hat{r}(u) =
\begin{cases}
f \cdot 2^{-13}, & e = 0 \quad (u < 16), \\
\left(1 + \frac{f}{16}\right) 2^{e - 10}, & 1 \le e \le 15 \quad (u \ge 16).
\end{cases}
$$

All 256 radius codes decode exactly over $[0, 62.0]$ with minimum positive subnormal $2^{-13}$ and smallest normal $2^{-9}$. Reconstruction recovers $\hat{\ell} = \hat{m} - \hat{r}$ and step $\hat{\delta} = \frac{2}{L}\hat{r}$, eliminating the affine midpoint coupling $\hat{m}_{\text{affine}} = \hat{\ell} + \frac{1}{2} L \hat{\delta}$ where signed `E5M2` (worst-case half-step $12.5\%$ of a normal binade's lower endpoint) perturbs both scale and centroid simultaneously.

The complete Paper-15 implementation and experimental harness (36 relocatable source files, covering every module not already hosted in the cited public parent supplements) is bundled plain-text in `supplement.zip`: `src/kv_pareto/midrad_metadata.py` defines the shared branchless codec, while `src/kv_pareto/{latc_kernels,loop_klt_kernels,loop_klt_cache,eigencull_kernels,eigencull_cache}.py` and `src/qwen35_mla_eigencull.py` implement physical pack, restore, score, and sparse decode. Below is the exact bit-level specification verified in `verify_supplement.py` (`round` is round-to-nearest-even; `bitcast_f32` and `bitcast_i32` reinterpret IEEE-754 FP32 bits):

```python
mid = 0.5 * (high + low)
radius = 0.5 * (high - low)
mid_q = E4M3FN(clamp(mid, -448.0, 448.0))

radius = min(max(radius, 0.0), 62.0)
sub_q = round(radius * 8192.0)
bits = bitcast_i32(radius)
rounded = bits + 0x3FFFF + ((bits >> 19) & 1)
norm_q = (rounded - 0x3A800000) >> 19
u = sub_q if radius < (1.0 / 512.0) else norm_q

norm = bitcast_f32((u << 19) + 0x3A800000)
sub = u * (1.0 / 8192.0)
rad_q = norm if u >= 16 else sub
low_q = float32(mid_q) - rad_q
step = rad_q * (2.0 / L)
code = 0 if u == 0 else clamp(round((value - low_q) / step), 0, L)
restored = code * step + low_q
```

Symmetric Qwen `c2` (`c2sym`) sets $r = \max |x|$, $\hat{\ell} = -\hat{r}$, and $\hat{\delta} = \frac{2}{3}\hat{r}$ with $L = 3$, storing zero midpoint bytes.

### Inherited EigenCull ellipsoidal routing connection

Both parent caches inherit the Sub-Gaussian $L_2$ ellipsoidal routing heuristic [11, 13]: for a query vector $q$ and a `Page64` block $p$ with per-channel midpoint vector $\hat{m}_p$ and radius vector $\hat{r}_p$, the per-head page score is

$$
S_{L_2}(q, p) = \langle q, \hat{m}_p \rangle + \beta \left\| q \odot \hat{r}_p \right\|_2, \qquad \beta = 2.0.
$$

As implemented with fixed $\beta = 2.0$, $S_{L_2}(q, p)$ is a heuristic score motivated by sub-Gaussian concentration under the additional distributional assumptions in [11, 13], not a certified worst-case maximum-logit upper bound from channel extrema alone (for instance, with $d = 64$, $\hat{m}_p = 0$, $q = \hat{r}_p = \mathbf{1}$, and a page containing $x = \mathbf{1}$, $S_{L_2} = 16$ whereas $q^\top x = 64$).

- **Ouro-1.4B:** Page scoring uses the `K_m0` tier scaled by the active loop's Loop-KLT basis weight (`q_eff = q * U_{0,\text{loop}}`). In closed-loop and serving execution, each KV head selects its top-25% pages independently (minimum 8 pages); the Section 3 real-KV diagnostic also reports the head-pooled `allmax` reduction for cross-model comparability.
- **Qwen3.5-4B:** Page scoring combines the folded `c4` query (`q_latent` against `c4`'s `(mid, rad)`) and rotary query (`q_rope` against `krope`'s `(mid, rad)`), then applies shared-head `allmax` across all 16 query heads to select top-25% pages [13]. The `c2` tier does not enter $S_{L_2}$, so dropping `c2`'s midpoint in `c2sym` leaves the page scorer unchanged.

In the FP16 baseline, the scorer must reconstruct $\hat{m}_p = \hat{\ell}_p + \frac{1}{2}L\hat{\delta}_p$ and $\hat{r}_p = \frac{1}{2}L\hat{\delta}_p$. With `(mid, rad)`, the physical Triton scorer reads `mid_q` and `rad_q` directly while keeping the matched routing formula and sparse decode unchanged (Qwen retains its BF16 dot-product path).

The bundled CPU/live CUDA parity suites (`tests/test_paper15_physical_kernels.py`, `scripts/verify_paper15_ouro_cuda_parity.py`) passed **19/19 / 10/10** (`env`, then `env-ouro311`). They cover the codec, deduplicated resident allocations (`src/kv_pareto/accounting.py`), and matched pack/score/prefill/decode kernels for Ouro FP16 and physical `(mid, rad)` (Page64-V and tokenwise-V variants) and Qwen FP16, physical `(mid, rad)`, and physical `(mid, rad) + c2sym`. `fp8x2` is a seal-time numerical emulation stored in FP16 metadata backing tensors (its development failures appear in Appendix A); it has no physical serving receipt or allocated FP8 memory reduction. All matched FP16 and `UE4M4` arms use physical Triton kernels with zero shadow storage (`max_shadow_bytes == 0`).

## 3. Mechanism, double-quantization controls, and empirical range

### Diagnostic experimental specification

All real-KV diagnostics in this section evaluate four pinned LongBench development trajectories per model (middle-truncated to at most 8,192 prompt tokens): **Ouro** (4 items): `2wikimqa` (5913 tok), `hotpotqa` (8192 tok), `passage_retrieval_en` (8192 tok), `multifieldqa_en` (8192 tok); **Qwen** (4 items): `2wikimqa` (5751 tok), `gov_report` (8192 tok), `hotpotqa` (8192 tok), `lcc` (1817 tok). On each trajectory, we capture the exact prefill Page64 groups along the matched FP16 metadata trajectory and evaluate routing at the **first post-prefill decode query** shared identically across all metadata controls. For every metadata format, INT4 integer payload codes are **recomputed identically in FP32** from that format's decoded `(low_q, delta_q)` (including FP16 itself) so reconstruction MSE measures end-to-end quantization fidelity rather than metadata rounding alone. Reconstruction MSE and midpoint RMSE pool all groups with equal weight; routing Jaccard is the page-set-weighted Jaccard overlap against the FP16 top-25% selection.

### Matched $2 \times 2$ coordinate-vs-scale ablation

| Model | Tier | Coordinates / scale | MSE / FP16 | Mid RMSE | Top-25% Jaccard |
| --- | --- | --- | --- | --- | --- |
| ouro | K_m0 | (low, delta) / E5M2 | 1.1102× | 0.2479 | 0.8019 |
| ouro | K_m0 | (low, delta) / UE4M4(b=11) | 1.0263× | 0.1401 | 0.8790 |
| ouro | K_m0 | (mid, rad) / E5M2 | 1.0551× | 0.0731 | 0.8736 |
| ouro | K_m0 | (mid, rad) / UE4M4(b=11) | 1.0097× | 0.0731 | 0.9171 |
| qwen | c4 | (low, delta) / E5M2 | 1.1007× | 0.6653 | 0.8655 |
| qwen | c4 | (low, delta) / UE4M4(b=11) | 1.0235× | 0.3466 | 0.8935 |
| qwen | c4 | (mid, rad) / E5M2 | 1.0500× | 0.0941 | 0.9416 |
| qwen | c4 | (mid, rad) / UE4M4(b=11) | 1.0055× | 0.0941 | 0.9678 |

The combined change cuts excess MSE above FP16 by 11.4× / 18.4× (Ouro / Qwen; note the 19-format screening table in `scripts/diag_anchor_fp8_real_kv.py` evaluated `UE4M4(bias=11)` ceiling 31, while our deployed `UE4M4(bias=10)` ceiling 62 improves Qwen `c4` further to $1.0051\times$ below). Naive `low` clipping fractions are 0.0000% / 0.0000% (Ouro `K_m0` / Qwen `c4`), with maximum magnitudes 33.69 / 51.75 against the `E4M3FN` ceiling of 448, confirming that clipping is not the cause of naive `FP8x2` degradation.

### Comparison against practical double-quantization controls (QLoRA / NSNQuant style)

To position single-level `(mid, rad) + UE4M4(bias=10)` against two-level metadata compression [1, 2], we evaluated 4-bit RTN double quantization in groups of 32 (`NSNQuant`-style, $1.1875$ B/group including FP16 second-level `(min, scale)` for `low`/`mid` and FP16 second-level `max` for nonnegative `delta`/`rad`) and 8-bit RTN double quantization in groups of 64 and 256 (`QLoRA`-style, $2.0938$ and $2.0234$ B/group) in both `(low, delta)` and `(mid, rad)` coordinates (`scripts/diag_double_quant_control.py`):

| Model | Tier | Metadata format | B/group | 2nd-level loads | MSE / FP16 | Mid RMSE | Top-25% Jaccard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ouro | K_m0 | Signed FP8 (low, delta) | 2.0000 | 0 | 1.1102× | 0.2479 | 0.8019 |
| ouro | K_m0 | (mid, rad) + UE4M4(b=10) [ours] | 2.0000 | 0 | 1.0097× | 0.0731 | 0.9171 |
| ouro | K_m0 | 4-bit DQ (low, delta), G=32 | 1.1875 | 2 | 1.1356× | 0.3284 | 0.8050 |
| ouro | K_m0 | 4-bit DQ (mid, rad), G=32 | 1.1875 | 2 | 1.1068× | 0.2860 | 0.8370 |
| ouro | K_m0 | 8-bit DQ (low, delta), G=64 | 2.0938 | 2 | 1.0010× | 0.0254 | 0.9813 |
| ouro | K_m0 | 8-bit DQ (mid, rad), G=64 | 2.0938 | 2 | 1.0008× | 0.0225 | 0.9847 |
| ouro | K_m0 | 8-bit DQ (low, delta), G=256 | 2.0234 | 2 | 1.0015× | 0.0324 | 0.9790 |
| ouro | K_m0 | 8-bit DQ (mid, rad), G=256 | 2.0234 | 2 | 1.0013× | 0.0298 | 0.9785 |
| qwen | c4 | Signed FP8 (low, delta) | 2.0000 | 0 | 1.1007× | 0.6653 | 0.8654 |
| qwen | c4 | (mid, rad) + UE4M4(b=10) [ours] | 2.0000 | 0 | 1.0051× | 0.0941 | 0.9661 |
| qwen | c4 | 4-bit DQ (low, delta), G=32 | 1.1875 | 2 | 1.0428× | 0.4530 | 0.8704 |
| qwen | c4 | 4-bit DQ (mid, rad), G=32 | 1.1875 | 2 | 1.0287× | 0.2785 | 0.9091 |
| qwen | c4 | 8-bit DQ (low, delta), G=64 | 2.0938 | 2 | 1.0002× | 0.0297 | 0.9948 |
| qwen | c4 | 8-bit DQ (mid, rad), G=64 | 2.0938 | 2 | 1.0001× | 0.0189 | 0.9778 |
| qwen | c4 | 8-bit DQ (low, delta), G=256 | 2.0234 | 2 | 1.0003× | 0.0349 | 0.9867 |
| qwen | c4 | 8-bit DQ (mid, rad), G=256 | 2.0234 | 2 | 1.0001× | 0.0231 | 0.9962 |

The comparison exposes a clear numerical-fidelity-versus-hierarchy trade-off (note that all double-quantization controls here are emulated reconstruction and byte-count comparisons rather than physical Triton serving kernels, so they do not establish an actual GPU runtime disadvantage for two-level double quantization):
1. **4-bit double quantization ($1.1875$ B/group)** saves additional storage in the byte model but degrades both MSE ($1.1356\times$ Ouro, $1.0428\times$ Qwen) and routing Jaccard ($0.8050$ / $0.8704$), with `(mid, rad)` still outperforming `(low, delta)` (`0.8370` / `0.9091` Jaccard).
2. **8-bit double quantization ($2.0234$–$2.0938$ B/group)** achieves higher numerical fidelity ($1.0001\times$–$1.0015\times$ MSE, $0.978$–$0.996$ Jaccard), with `(mid, rad)` reducing midpoint RMSE across all four matched settings—at the cost of $1.2\%$–$4.7\%$ more metadata bytes and a second-level scale hierarchy (two FP16 group-scale loads plus dequantization FMAs per block in a physical kernel).
3. **Single-level `(mid_e4m3, rad_ue4m4(bias=10))` ($2.0000$ B/group)** eliminates the second-level scale hierarchy completely (0 extra scale fetches, 3-op branchless register unpack) while retaining point estimates near FP16 across our frozen cohorts (with paired intervals that still permit modest degradation, particularly on the 66-item GSM8K shard, and do not establish equivalence).

### Empirical radius range on the four diagnostic trajectories

| Model | Tier | Groups | Max radius | < 2⁻¹³ | > 31 | > 62 |
| --- | --- | --- | --- | --- | --- | --- |
| ouro | K_m0 | 22,855,680 | 18.63 | 0 | 0 | 0 |
| ouro | K_m1 | 22,855,680 | 8.135 | 0 | 0 | 0 |
| ouro | V_m0 | 22,855,680 | 9.358 | 0 | 0 | 0 |
| qwen | c4 | 663,040 | 41.75 | 0 | 117 | 0 |
| qwen | c2 | 852,480 | 13.81 | 0 | 0 | 0 |
| qwen | krope | 757,760 | 9.938 | 0 | 0 | 0 |
| qwen | c2_native_group64 | 852,480 | 15.88 | 0 | 0 | 0 |

The positive dynamic ranges of `UE4M4(bias=10)` and `UE4M4(bias=11)` are $[2^{-13}, 62.0]$ and $[2^{-14}, 31.0]$, respectively. In Qwen `c4`, **117/663,040 groups** exceed $31.0$ while 0 exceed $62.0$, empirically motivating `bias=10` over `bias=11` on these trajectories. Because all 71.7 million groups are pooled across four correlated long-context trajectories per model (and Qwen's native `c2` row regroups the same tier), zero observed overflow is an empirical measurement on these trajectories rather than a broad workload coverage or general overflow guarantee.

![Figure 1. Matched 2x2 ablation on real KV tensors (MSE ratio, midpoint RMSE, top-25% EigenCull Jaccard) and empirical radius quantiles against UE4M4 bias-10 and bias-11 bounds.](supplement/figures/fig1_mechanism_2x2.png)

## 4. Frozen evaluation cohorts

We evaluate four frozen cohorts with distinct provenance:
- **Three freshly constructed zero-overlap cohorts** (`Qwen LB-240`, `Ouro LB-240` from LongBench [14]; `Qwen RULER-style` [15]), sampled by holding out exact item IDs and rendered-prompt SHA-256 hashes against each model's recorded prior-exposure inventory (`scripts/build_paper15_fresh_unseen.py`; the recorded relative file names, SHA-256 digests, and per-file counts in `exclusion_sources` are bundled in `summary_tables.json`). Exact item/prompt holdout is not a holdout of all underlying documents: `narrativeqa` and `qmsum` sample from fixed pools of 20 books and 35 meeting transcripts in `longbench.zip`, so distinct questions can share a context hash (disclosed in `context_sha256_overlap_by_task` below). Between the two fresh LongBench cohorts, `cross_model_overlap` records 12 shared item IDs (independently recomputed in `verify_supplement.py`) and 12 shared prompt hashes; we never pool Ouro and Qwen cohorts as independent observations.
- **Pre-existing held-out `GSM8K-unseen-v1` shard 0/4 (`n=66` of `264`, `cap=4096`)** [16]: constructed earlier (`seed=2026112801`) to be disjoint from `GSM8K-lite-v1` and the 3-shot prompt examples. No Paper 15 design choice or threshold was tuned on `GSM8K-unseen-v1` (Paper 15's development thinking screens used exposed `GSM8K-lite-v1`), but `GSM8K-unseen-v1` was previously evaluated as a held-out benchmark in prior Qwen3.5 studies and is therefore distinguished from the three freshly sampled zero-overlap cohorts. Under the thinking protocol (`scripts/eval_paper15_qwen_unseen.py`, `scripts/probe_paper15_gate2_qwen.py`, `scripts/probe_thinking_sr_gdn.py`), Qwen3.5-4B runs greedy decoding with `enable_thinking=True`, `prompt_pin=256`, **stochastic-rounded per-group-32 INT8 GDN recurrent state** (`GDN_INT8_g32_SR`, deterministic seed schedule `seed + 1024 * decode_step + layer_idx`), and post-`</think>` answer extraction (`post_think_tokens` / `score_tokens`).

Exclusion checks cover recorded local inventories rather than base-model pretraining data.

| Task | Ouro context hashes | Qwen context hashes |
| --- | --- | --- |
| 2wikimqa | 0 | 0 |
| gov_report | 0 | 0 |
| hotpotqa | 0 | 0 |
| lcc | 0 | 0 |
| multi_news | 0 | 0 |
| multifieldqa_en | 4 | 10 |
| musique | 0 | 0 |
| narrativeqa | 9 | 11 |
| passage_count | 0 | 0 |
| passage_retrieval_en | 0 | 0 |
| qasper | 1 | 3 |
| qmsum | 12 | 11 |
| repobench-p | 0 | 0 |
| samsum | 0 | 0 |
| trec | 0 | 0 |
| triviaqa | 0 | 0 |

Macro scores weight tasks equally within each reported group. Paired bootstrap 95% confidence intervals and two-sided sign-flip permutation tests use 10,000 draws with within-task item pairing, and Holm correction spans all pairwise arm contrasts within each cohort group, metric, and analysis population. RULER-style lengths (16K and 32K) and their pooled summary are shown separately. Ouro raw and post-think endpoints retain capped generations; the both-direct subset is reported as a sensitivity analysis. Zero-crossing confidence intervals do not constitute equivalence or noninferiority tests.

### Qwen3.5-4B LongBench LB-240

| Group | Arm | Score | Macro | n | Cap hits | Δ pp [95% CI]; sign flip p / Holm p |
| --- | --- | --- | --- | --- | --- | --- |
| all | fp16 | score | **44.08%** | 240 | 53 | — |
| all | fp8x2 | score | **44.09%** | 240 | 54 | +0.00 [-1.22, +1.23]; 0.9936 / 1.0000 |
| all | midrad_ue4m4_phys | score | **44.48%** | 240 | 50 | +0.39 [-0.29, +1.40]; 0.5430 / 1.0000 |
| all | midrad_ue4m4_c2sym_phys | score | **44.90%** | 240 | 50 | +0.82 [+0.25, +1.51]; 0.0082 / 0.0492 |

### Qwen3.5-4B RULER-style

| Group | Arm | Score | Macro | n | Cap hits | Δ pp [95% CI]; sign flip p / Holm p |
| --- | --- | --- | --- | --- | --- | --- |
| RULER-style-16384 | fp16 | strict_clean_score | **54.69%** | 64 | 0 | — |
| RULER-style-16384 | fp16 | substring_score | **64.84%** | 64 | 0 | — |
| RULER-style-16384 | fp8x2 | strict_clean_score | **51.56%** | 64 | 1 | -3.12 [-7.81, +0.00]; 0.4972 / 1.0000 |
| RULER-style-16384 | fp8x2 | substring_score | **63.83%** | 64 | 1 | -1.02 [-5.08, +2.19]; 0.6830 / 1.0000 |
| RULER-style-16384 | midrad_ue4m4_phys | strict_clean_score | **53.12%** | 64 | 2 | -1.56 [-4.69, +0.00]; 1.0000 / 1.0000 |
| RULER-style-16384 | midrad_ue4m4_phys | substring_score | **65.16%** | 64 | 2 | +0.31 [-3.75, +3.75]; 1.0000 / 1.0000 |
| RULER-style-16384 | midrad_ue4m4_c2sym_phys | strict_clean_score | **51.56%** | 64 | 2 | -3.12 [-7.81, +0.00]; 0.4972 / 1.0000 |
| RULER-style-16384 | midrad_ue4m4_c2sym_phys | substring_score | **63.83%** | 64 | 2 | -1.02 [-5.08, +2.11]; 0.6809 / 1.0000 |
| RULER-style-32768 | fp16 | strict_clean_score | **53.12%** | 64 | 1 | — |
| RULER-style-32768 | fp16 | substring_score | **67.11%** | 64 | 1 | — |
| RULER-style-32768 | fp8x2 | strict_clean_score | **53.12%** | 64 | 1 | +0.00 [+0.00, +0.00]; 1.0000 / 1.0000 |
| RULER-style-32768 | fp8x2 | substring_score | **68.36%** | 64 | 1 | +1.25 [+0.00, +2.81]; 0.2413 / 1.0000 |
| RULER-style-32768 | midrad_ue4m4_phys | strict_clean_score | **54.69%** | 64 | 1 | +1.56 [+0.00, +4.69]; 1.0000 / 1.0000 |
| RULER-style-32768 | midrad_ue4m4_phys | substring_score | **68.28%** | 64 | 1 | +1.17 [-1.17, +4.69]; 1.0000 / 1.0000 |
| RULER-style-32768 | midrad_ue4m4_c2sym_phys | strict_clean_score | **53.12%** | 64 | 3 | +0.00 [+0.00, +0.00]; 1.0000 / 1.0000 |
| RULER-style-32768 | midrad_ue4m4_c2sym_phys | substring_score | **68.28%** | 64 | 3 | +1.17 [-0.55, +3.05]; 0.3634 / 1.0000 |
| pooled | fp16 | strict_clean_score | **53.91%** | 128 | 1 | — |
| pooled | fp16 | substring_score | **65.98%** | 128 | 1 | — |
| pooled | fp8x2 | strict_clean_score | **52.34%** | 128 | 2 | -1.56 [-3.91, +0.00]; 0.5014 / 1.0000 |
| pooled | fp8x2 | substring_score | **66.09%** | 128 | 2 | +0.12 [-2.03, +1.95]; 1.0000 / 1.0000 |
| pooled | midrad_ue4m4_phys | strict_clean_score | **53.91%** | 128 | 3 | +0.00 [-2.34, +2.34]; 1.0000 / 1.0000 |
| pooled | midrad_ue4m4_phys | substring_score | **66.72%** | 128 | 3 | +0.74 [-1.76, +3.36]; 0.6923 / 1.0000 |
| pooled | midrad_ue4m4_c2sym_phys | strict_clean_score | **52.34%** | 128 | 5 | -1.56 [-3.91, +0.00]; 0.5014 / 1.0000 |
| pooled | midrad_ue4m4_c2sym_phys | substring_score | **66.05%** | 128 | 5 | +0.08 [-2.11, +1.88]; 1.0000 / 1.0000 |

### Qwen3.5-4B unseen thinking GSM8K

Shard 0/4 only (66 paired questions, cap 4096 per answer). This is not a full-split estimate.

| Group | Arm | Score | Macro | n | Cap hits | Δ pp [95% CI]; sign flip p / Holm p |
| --- | --- | --- | --- | --- | --- | --- |
| all | fp16 | strict | **77.27%** | 66 | 12 | — |
| all | fp16 | flex | **81.82%** | 66 | 12 | — |
| all | fp8x2 | strict | **80.30%** | 66 | 12 | +3.03 [-4.55, +12.12]; 0.7241 / 1.0000 |
| all | fp8x2 | flex | **81.82%** | 66 | 12 | +0.00 [-9.09, +9.09]; 1.0000 / 1.0000 |
| all | midrad_ue4m4_phys | strict | **80.30%** | 66 | 11 | +3.03 [-6.06, +12.12]; 0.7486 / 1.0000 |
| all | midrad_ue4m4_phys | flex | **83.33%** | 66 | 11 | +1.52 [-9.09, +12.12]; 1.0000 / 1.0000 |
| all | midrad_ue4m4_c2sym_phys | strict | **77.27%** | 66 | 12 | +0.00 [-9.09, +9.09]; 1.0000 / 1.0000 |
| all | midrad_ue4m4_c2sym_phys | flex | **81.82%** | 66 | 12 | +0.00 [-9.09, +9.09]; 1.0000 / 1.0000 |

### Ouro-1.4B LongBench LB-240

| Group | Arm | Score | Macro | n | Cap hits | Δ pp [95% CI]; sign flip p / Holm p |
| --- | --- | --- | --- | --- | --- | --- |
| all | fp16 | raw_score | **29.20%** | 240 | 89 | — |
| all | fp16 | post_think_score | **29.06%** | 240 | 89 | — |
| all | fp8x2 | raw_score | **28.13%** | 240 | 100 | -1.07 [-3.48, +1.32]; 0.4144 / 0.8287 |
| all | fp8x2 | post_think_score | **27.70%** | 240 | 100 | -1.36 [-3.77, +1.03]; 0.2990 / 0.5979 |
| all | midrad_ue4m4_phys | raw_score | **29.83%** | 240 | 87 | +0.63 [-1.11, +2.46]; 0.5158 / 0.8287 |
| all | midrad_ue4m4_phys | post_think_score | **29.63%** | 240 | 87 | +0.57 [-1.17, +2.41]; 0.5548 / 0.5979 |

Ouro both-direct sensitivity (excludes pairs where either answer starts with `Okay`):

| Metric | Arm | Comparator | Pairs | Δ pp |
| --- | --- | --- | --- | --- |
| raw_score | fp8x2 | fp16 | 240 | -1.07 |
| raw_score | midrad_ue4m4_phys | fp16 | 240 | +0.63 |
| raw_score | midrad_ue4m4_phys | fp8x2 | 240 | +1.70 |
| post_think_score | fp8x2 | fp16 | 240 | -1.36 |
| post_think_score | midrad_ue4m4_phys | fp16 | 240 | +0.57 |
| post_think_score | midrad_ue4m4_phys | fp8x2 | 240 | +1.93 |

![Figure 2. Frozen macro scores versus actual resident KV cache footprint for Ouro-1.4B and Qwen3.5-4B, placing emulated FP8x2 at its true FP16 resident allocation.](supplement/figures/fig2_pareto_frontier.png)

![Figure 3. Paired bootstrap 95% confidence intervals against the matched FP16 metadata baseline across all four frozen unseen cohorts.](supplement/figures/fig3_paired_deltas.png)

## 5. Serving rooflines: prefill, decode, complete-request cost, and dispersion

All serving benchmarks run synthetic token IDs with matched chunked prefill and **32 fixed teacher-forced decode steps** (`G=32`, no EOS stopping) on an RTX 5090D (32 GB). Because prefill time dominates short-output workloads, we report three distinct metrics throughout: **prefill/TTFT** ($T_{\text{prefill}}$), **full-model decode throughput** ($B / t_{\text{dec}}$, where $t_{\text{dec}}$ is per-token decode latency across the full model), and **complete-request output rate** ($B \cdot G / (T_{\text{prefill}} + G \cdot t_{\text{dec}})$). All admission outcomes represent **observed successes and OOMs at the tested batches under the recorded runtime configuration**, not certified hardware capacity limits.

### Ouro-1.4B full-model serving (5 trials/cell)

On Ouro-1.4B, physical `(mid, rad)` succeeds at $12 \times 32\text{K}$ (22.94 GB resident, 27.90 GB peak, 82.68 s prefill, 88.92 ms/tok decode (4.49 complete-request tok/s at G=32), **135.0 tok/s** full-model decode), whereas the matched FP16 baseline OOMs while attempting to allocate 34.00 MiB (largest tested 32K success: $10 \times 32\text{K}$ at 130.1 decode tok/s). At $6 \times 64\text{K}$, resident storage drops to 22.04 vs 23.85 GB.

| Cell | Arm | Status | Res GB | Peak GB | Prefill s | Decode ms/tok | Decode tok/s | Complete G=32 tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8×32K | fp16 | OK | 16.50 | 20.82 | 55.32 | 64.75 | 123.6 | 4.46 |
| 8×32K | midrad_ue4m4_phys | OK | 15.30 | 19.62 | 55.61 | 65.31 | 122.5 | 4.44 |
| 10×32K | fp16 | OK | 20.62 | 25.25 | 67.56 | 76.87 | 130.1 | 4.57 |
| 10×32K | midrad_ue4m4_phys | OK | 19.12 | 23.74 | 68.80 | 77.14 | 129.6 | 4.49 |
| 12×32K | fp16 | OOM (34.00 MiB) | — | 29.43 | — | — | — | — |
| 12×32K | midrad_ue4m4_phys | OK | 22.94 | 27.90 | 82.68 | 88.92 | 135.0 | 4.49 |
| 14×32K | fp16 | OOM (40.00 MiB) | — | 32.06 | — | — | — | — |
| 14×32K | midrad_ue4m4_phys | OOM (40.00 MiB) | — | 30.79 | — | — | — | — |
| 4×64K | fp16 | OK | 15.90 | 19.58 | 93.74 | 65.01 | 61.5 | 1.34 |
| 4×64K | midrad_ue4m4_phys | OK | 14.69 | 18.39 | 94.62 | 65.63 | 61.0 | 1.32 |
| 6×64K | fp16 | OK | 23.85 | 27.85 | 139.19 | 89.07 | 67.4 | 1.35 |
| 6×64K | midrad_ue4m4_phys | OK | 22.04 | 26.03 | 140.56 | 88.94 | 67.5 | 1.34 |

### Qwen3.5-4B 30-cell chunked serving (1 trial/cell)

In the matched 30-cell Qwen chunked serving sweep, the physical arms succeeded at **192×32K (3,365.8 / 3,483.8 decode tok/s); 96×65K (2,602.6 decode tok/s); 32×131K (1,164.1 decode tok/s)** where the matched FP16 baseline OOM'd.

The 30-cell chunked grid separates deterministic memory reductions from allocator fragmentation at 131K, and illustrates the prefill-versus-decode split clearly:
- **$192 \times 32\text{K}$ (observed $+50\%$ batch admission):** Both physical arms succeed (`midrad`: 20.33 GB resident, 31.28 GB peak, 771.4 s prefill, 57.04 ms/tok decode = 3,365.8 decode tok/s, **7.95 complete-request tok/s at $G=32$**; `c2sym`: 20.11 GB resident, 31.06 GB peak, 769.4 s prefill, 55.11 ms/tok decode = 3,483.8 decode tok/s, **7.97 complete-request tok/s at $G=32$**), whereas FP16 and `page64_dense` reach 32.25 GB allocated with 875 MiB reserved-unallocated and OOM. Because 192 sequences of 32K tokens require 771 s of microbatched prefill, complete-request output rate is prefill-bound at $G=32$ (rising toward decode throughput only for long outputs, e.g., $G \ge 4096$ where decode occupies $\sim 23\%$ of total wall time).
- **$64 \times 65\text{K}$ and $96 \times 65\text{K}$:** At $64 \times 65\text{K}$, `c2sym` reduces resident storage by 0.96 GB (12.26 vs 13.22 GB) and improves full-model decode rate by $+2.76\%$ (2,310.9 vs 2,248.9 decode tok/s), while complete-request rate at $G=32$ is virtually identical (**3.10 vs 3.11 tok/s**) because both arms spend ~659 s in prefill. At $96 \times 65\text{K}$, peak allocated VRAM drops monotonically with metadata footprint—FP16 (32.09 GB, OOM), `page64_dense` (31.87 GB, OOM), `midrad` (31.73 GB, OOM)—until dropping the `c2` midpoint allows `c2sym` to succeed (18.40 GB resident, 31.51 GB peak, 987.0 s prefill, 36.89 ms/tok = 2,602.6 decode tok/s, **3.11 complete-request tok/s at $G=32$**).
- **$32 \times 131\text{K}$ (PyTorch caching-allocator fragmentation sensitivity):** Large prefill scratch leaves 3.24–4.07 GiB reserved-but-unallocated under PyTorch's default caching allocator (`PYTORCH_CUDA_ALLOC_CONF` unset, consistent with the free-tail fragmentation mechanisms analyzed in [17]): `midrad` succeeds (11.84 GB resident, 29.25 GB peak allocated, 32.52 GB reserved, 1,164.1 decode tok/s), while FP16 (30.06 GB allocated, 3.28 GiB reserved-unallocated), `page64_dense` (30.02 GB, 3.24 GiB), and lower-allocated `c2sym` (29.10 GB, 4.07 GiB) each fail on a 1024 MiB allocation. We therefore treat $32 \times 131\text{K}$ as fragmentation-sensitive rather than claiming lower footprint for `midrad` than `c2sym`.

Matched prefill: batch chunk 1, sequence chunk 4096 (1 warmup + 1 measured trial per cell; 32 fixed teacher-forced decode steps, no EOS stopping). Table reports observed successes and OOMs at the tested batches under the recorded runtime configuration, separating prefill/TTFT, full-model decode rate, and complete-request output rate at G=32.

| Context | Arm | Max ok B | Res GB | Peak GB | Prefill s | Decode ms/t | Decode tok/s | Complete G=32 tok/s | OOM batches |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16384 | fp16 | 64 | 4.16 | 14.22 | 110.1 | 22.16 | 2888.1 | 18.49 | — |
| 16384 | midrad_ue4m4_phys | 64 | 3.96 | 14.02 | 110.2 | 22.28 | 2872.8 | 18.46 | — |
| 16384 | midrad_ue4m4_c2sym_phys | 64 | 3.92 | 13.98 | 110.1 | 22.89 | 2795.9 | 18.49 | — |
| 16384 | full_bf16 | — | — | — | — | — | — | — | 64 |
| 16384 | page64_dense | 64 | 4.16 | 14.22 | 110.2 | 25.61 | 2499.0 | 18.45 | — |
| 32768 | fp16 | 128 | 14.36 | 25.30 | 514.3 | 34.40 | 3720.5 | 7.95 | 192 |
| 32768 | midrad_ue4m4_phys | 192 | 20.33 | 31.28 | 771.4 | 57.04 | 3365.8 | 7.95 | — |
| 32768 | midrad_ue4m4_c2sym_phys | 192 | 20.11 | 31.06 | 769.4 | 55.11 | 3483.8 | 7.97 | — |
| 32768 | full_bf16 | — | — | — | — | — | — | — | 128, 192 |
| 32768 | page64_dense | 128 | 14.36 | 25.30 | 513.4 | 77.14 | 1659.3 | 7.94 | 192 |
| 65536 | fp16 | 64 | 13.22 | 26.32 | 658.3 | 28.46 | 2248.9 | 3.11 | 96 |
| 65536 | midrad_ue4m4_phys | 64 | 12.42 | 25.51 | 660.7 | 28.36 | 2257.1 | 3.10 | 96 |
| 65536 | midrad_ue4m4_c2sym_phys | 96 | 18.40 | 31.51 | 987.0 | 36.89 | 2602.6 | 3.11 | — |
| 65536 | full_bf16 | — | — | — | — | — | — | — | 64, 96 |
| 65536 | page64_dense | 64 | 13.22 | 26.32 | 658.2 | 61.65 | 1038.1 | 3.10 | 96 |
| 131072 | fp16 | — | — | — | — | — | — | — | 32 |
| 131072 | midrad_ue4m4_phys | 32 | 11.84 | 29.25 | 945.2 | 27.49 | 1164.1 | 1.08 | — |
| 131072 | midrad_ue4m4_c2sym_phys | — | — | — | — | — | — | — | 32 |
| 131072 | full_bf16 | — | — | — | — | — | — | — | 32 |
| 131072 | page64_dense | — | — | — | — | — | — | — | 32 |

### Isolated-kernel and multi-repeat timing dispersion

Single-scalar microbenchmarks and 1-trial serving runs cannot separate small 2%–4% speedups from run-to-run clock or thermal variance. In the archived single-run isolated microbenchmarks, Ouro $10 \times 32\text{K}$ physical `(mid, rad)` uses **795.24 vs 857.79 MB (-7.29%)** (scorer **+0.3%**, fixed-page sparse decode **+0.71%**, routed decode **+0.78%**), while Qwen $128 \times 64\text{K}$ FA physical `(mid, rad)` uses **4,410.25 vs 4,745.46 MB (-7.06%)** (scorer **+2.2%**, fixed-page sparse **+1.85%**, routed **+1.7%**) and `c2sym` uses **4,326.44 vs 4,745.46 MB (-8.83%)** (fixed-page sparse **-4.19% (6.4306 vs 6.7117 ms)**, routed **-3.55% (7.3996 vs 7.6717 ms)**, scorer **+3.3%**). Because `c2sym`'s isolated gain persists with selected pages held fixed despite slower scoring, it is localized to the sparse-decode kernel where omitting `c2`'s midpoint halves `c2` metadata bytes read (we did not instrument hardware DRAM counters).

To quantify uncertainty directly, `scripts/bench_timing_dispersion.py` ran **10 interleaved repeats × 30 iterations** on both isolated cells, **3 interleaved full prefill+decode trials** on Qwen $64 \times 16\text{K}$, and **5 consecutive 32-step decode measurement blocks** (160 measured steps after warmup) on Qwen $64 \times 65\text{K}$:

| Benchmark | Comparison | Repeats | FP16 mean ± std | Candidate mean ± std | Paired Δ% [95% CI] |
| --- | --- | --- | --- | --- | --- |
| Ouro 10×32K isolated scorer | midrad vs fp16 | 10×30 | 0.0299 ± 0.0009 ms | 0.0299 ± 0.0016 ms | +0.11% [-2.75%, +3.88%] |
| Ouro 10×32K isolated fixed-page sparse | midrad vs fp16 | 10×30 | 0.6104 ± 0.0024 ms | 0.6139 ± 0.0032 ms | +0.56% [+0.45%, +0.66%] |
| Ouro 10×32K isolated routed decode | midrad vs fp16 | 10×30 | 0.6378 ± 0.0046 ms | 0.6411 ± 0.0024 ms | +0.52% [+0.21%, +0.75%] |
| Qwen 128×64K isolated scorer | midrad vs fp16 | 10×30 | 0.8642 ± 0.0030 ms | 0.8835 ± 0.0011 ms | +2.22% [+2.01%, +2.37%] |
| Qwen 128×64K isolated fixed-page sparse | midrad vs fp16 | 10×30 | 6.7606 ± 0.0017 ms | 6.8671 ± 0.0038 ms | +1.57% [+1.54%, +1.62%] |
| Qwen 128×64K isolated routed decode | midrad vs fp16 | 10×30 | 7.7250 ± 0.0027 ms | 7.8414 ± 0.0077 ms | +1.51% [+1.45%, +1.58%] |
| Qwen 128×64K isolated scorer | c2sym vs fp16 | 10×30 | 0.8642 ± 0.0030 ms | 0.8841 ± 0.0024 ms | +2.29% [+2.01%, +2.55%] |
| Qwen 128×64K isolated fixed-page sparse | c2sym vs fp16 | 10×30 | 6.7606 ± 0.0017 ms | 6.4590 ± 0.0050 ms | -4.46% [-4.50%, -4.41%] |
| Qwen 128×64K isolated routed decode | c2sym vs fp16 | 10×30 | 7.7250 ± 0.0027 ms | 7.4340 ± 0.0079 ms | -3.77% [-3.83%, -3.69%] |
| Qwen 64×16K full-model decode | midrad vs fp16 | 3 trials × 32 steps | 22.45 ± 0.43 ms/t | 22.58 ± 0.40 ms/t | +0.59% [+0.17%, +1.41%] |
| Qwen 64×16K full-model decode | c2sym vs fp16 | 3 trials × 32 steps | 22.45 ± 0.43 ms/t | 22.42 ± 0.54 ms/t | -0.12% [-4.03%, +4.07%] |
| Qwen 64×65K full-model (all 5 blocks, incl. step-35 JIT) | midrad vs fp16 | 5 blocks × 32 steps | 42.90 ± 31.82 ms/t | 44.30 ± 34.42 ms/t | +3.27% [+0.54%, +5.25%] |
| Qwen 64×65K full-model (all 5 blocks, incl. step-35 JIT) | c2sym vs fp16 | 5 blocks × 32 steps | 42.90 ± 31.82 ms/t | 32.38 ± 9.85 ms/t | -24.51% [-42.29%, -2.19%] |
| Qwen 64×65K full-model (steady blocks 2–5, post-JIT) | midrad vs fp16 | 4 blocks × 32 steps | 28.67 ± 0.15 ms/t | 28.91 ± 0.28 ms/t | +0.83% [+0.40%, +1.13%] |
| Qwen 64×65K full-model (steady blocks 2–5, post-JIT) | c2sym vs fp16 | 4 blocks × 32 steps | 28.67 ± 0.15 ms/t | 27.98 ± 0.08 ms/t | -2.41% [-2.74%, -2.12%] |

The multi-repeat dispersion audits separate reproducible microarchitectural effects from noise and cold-compile artifacts:
- **Ouro $10 \times 32\text{K}$ isolated (`10×30` interleaved):** Physical `(mid, rad)` sits within $+0.6\%$ of FP16 (`page_scorer +0.11% [-2.75%, +3.88%]`, `sparse_decode_fixed_pages +0.56% [+0.45%, +0.66%]`, `routed_decode +0.52% [+0.21%, +0.75%]`).
- **Qwen $128 \times 64\text{K}$ isolated (`10×30` interleaved):** `c2sym` reproduces a tight, statistically separated decode gain (`sparse_decode_fixed_pages -4.46% [-4.50%, -4.41%]`, `routed_decode -3.77% [-3.83%, -3.69%]`) despite `+2.29%` scorer overhead, while `midrad` incurs `+1.51% [+1.45%, +1.58%]`.
- **Qwen $64 \times 16\text{K}$ full-model (`3` interleaved trials):** Prefill (`110.55–110.72 s`) and complete-request rate (`18.38–18.41 tok/s`) match across all three arms; `c2sym` full-model decode (`-0.12% [-4.03%, +4.07%]`) is indistinguishable from FP16 at shorter 16K context where non-FA layers dominate.
- **Qwen $64 \times 65\text{K}$ full-model (`5` blocks × `32` steps):** Block 1 encounters the first decode-time 64-token page spill at step 35, triggering a single cold Triton JIT compile (`2.31 s` FP16, `2.50 s` midrad, `0.73 s` c2sym) that dominates the raw 5-block mean (`-24.51%`); we explicitly exclude that cold compile from steady-state performance claims. Across post-JIT steady-state blocks 2–5 (`4 × 32 = 128` steps spanning two subsequent compiled spills), `c2sym` records **`-2.41% [-2.74%, -2.12%]`** (`27.98 ± 0.08` vs `28.67 ± 0.15 ms/tok`; `2,287.4` vs `2,232.4` decode tok/s), while `midrad` records `+0.83% [+0.40%, +1.13%]`. Because these four post-JIT blocks come from a single trajectory per arm executed arm by arm, their bootstrap intervals characterize within-run block variation rather than uncertainty across independently repeated full-model serving runs; we therefore keep this steady-state observation local to that measurement.

![Figure 4. RTX 5090D serving and isolated-kernel rooflines: Ouro full-model decode throughput at tested batches, Qwen isolated FA routed decode latency, and Qwen chunked observed batch admission.](supplement/figures/fig4_serving_rooflines.png)

## 6. Limitations and scope

- **Radius coverage.** `UE4M4(bias=10)` saturates at **62.0**. Across **71.7 million groups** pooled from four correlated diagnostic trajectories per model (including both diagnostic and native Qwen `c2` groupings), the sweeps recorded **0 overflows** (maximum observed radius **41.75**). This is an empirical observation on those trajectories, not a general overflow guarantee; models or layers with larger group radii can saturate unless rescaled or rebiased.
- **Double-quantization trade-off.** As Section 3 shows, 8-bit two-level double quantization (`QLoRA`/`NSNQuant` style) achieves lower emulated reconstruction MSE and higher routing Jaccard at $+1.2\%$–$4.7\%$ more metadata bytes; because we did not implement physical double-quantization Triton serving kernels, we do not claim a measured GPU runtime disadvantage against two-level double quantization.
- **Prefill dominance & within-run 65K dispersion.** Metadata compression reduces resident KV footprint and modestly affects decode latency; on short-generation workloads ($G=32$) at long context, complete-request rate remains heavily prefill-bound. At $64 \times 65\text{K}$, the four post-JIT blocks measure within-run variation on one trajectory per arm rather than independently repeated serving runs.
- **Thinking coverage, split provenance, & raw GSM8K transcripts.** The prespecified GSM8K evaluation is **shard 0/4 (n=66 of 264, cap=4096)** from our pre-existing held-out `GSM8K-unseen-v1` split (disjoint from the lite/3-shot development set and never tuned on here, though previously evaluated in prior Qwen3.5 studies); it does not support a full-split estimate. Full raw `<think>` transcripts for all 264 GSM8K arm generations total 1.62 MB uncompressed, which cannot fit inside the 2.0 MB expanded supplement cap alongside all 36 bundled implementation files and verbatim LongBench/RULER-style predictions; the supplement therefore exports exact post-`</think>` scorer strings, raw SHA-256 digests, and the exact extraction code (`scripts/eval_qwen35_unseen_reasoning.py`, `scripts/probe_thinking_sr_gdn.py`), and we draw no mechanistic claims about internal `<think>` text.
- **Emulated comparison.** `fp8x2` is evaluated via seal-time numerical emulation in FP16 metadata storage; we did not implement or benchmark a physical `fp8x2` Triton kernel.
- **Context reuse & statistical inference.** LongBench item IDs and rendered-prompt SHA-256s are disjoint from each model's recorded prior exposure inventory, but `narrativeqa` and `qmsum` reuse documents from the fixed 20-book and 35-transcript pools in `longbench.zip`. Paired confidence intervals crossing zero do not establish equivalence or noninferiority, and symmetric `c2` exhibits a lower point estimate on strict `RULER-style` ($52.34\%$ vs $53.91\%$).

## 7. Reproducibility

The attached plain-text `supplement.zip` (strictly under 2,000,000 B both compressed and expanded, with zero nested archives and zero pickle files) bundles: (i) **all 36 relocatable Paper-15 and dependency-closure source files not already hosted in the cited public parent supplements** (`src/`, `scripts/`, `tests/`, including `probe_paper15_gate1_ouro.py`, `probe_paper15_gate2_qwen.py`, `probe_paper15_midrad_ouro.py`, `eval_qwen35_unseen_reasoning.py`, `probe_thinking_sr_gdn.py` with `score_tokens`, and all physical Triton kernels); (ii) `summary_tables.json` (including relocatable `exclusion_sources` manifests, emulated double-quantization controls, repeated-trial timing dispersion, and SHA-256 digests); (iii) `metadata.json`, `REPRODUCE.md`, `verify_supplement.py`, and all four PNG figures; and (iv) lossless `positional_v3` JSONL files storing verbatim predictions (or exact post-`</think>` scorer inputs plus raw SHA-256 digests for GSM8K), gold answers, and **actual recorded per-item `max_shadow_bytes` integer counters**. Overlaying these 36 files onto the 65 inherited lower-level parent modules hosted in our cited public rStation parent supplements (`REPRODUCE.md` lists exact versioned URLs) completes the entire 101-file transitive import closure with zero missing modules and zero author-local paths.

Extract `supplement.zip` into an empty directory and run `python3 -I -S verify_supplement.py` (stdlib only). We distinguish explicitly between what the offline verifier **independently recomputes from scratch** versus what it **audits as recorded receipts**:
- **Independently recomputed from scratch:** all 2,456 prediction scores (`0.000000` discrepancy), task/macro averages, paired point deltas, Holm adjustments, cross-model `Ouro ∩ Qwen` LB-240 item-ID intersection (`12` shared IDs), GSM8K shard-index membership, all 256 `UE4M4(bias=10)` and `E4M3FN` codes, resident byte formulas, complete-request `G=32` output rates, recorded per-item `max_shadow_bytes == 0` values, and SHA-256 + relocatability checks across all 36 bundled source files (including `midrad_metadata.py`, `score_tokens`, and `post_think_tokens`).
- **Audited recorded receipts (not re-executed on GPU or recomputed against external unbundled exposure files):** model inference, CUDA parity logs, GPU timing receipts, and prior-exposure `zero_overlap` / `exclusion_sources` counts recorded when building the fresh splits.

`REPRODUCE.md` gives exact model revision hashes (`ByteDance/Ouro-1.4B@574fa66cb8bf5abdc979642d01cf2b79b16bfab1`, `Qwen/Qwen3.5-4B@851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), exact public parent supplement overlay instructions [9–13], public dataset URLs, and GPU replay/pytest commands.

## Appendix A. Development gates

These exposed closed-loop development screens selected the representation before any frozen unseen evaluation. Gate 3 imposed a pre-registered stop rule of at most a 1 percentage point drop relative to the development FP16 anchor. Signed `fp8x2` emulation, `(mid, rad)` development variants, and development thinking traces are kept strictly separate from the frozen unseen results in Section 4; numerical emulation screens quality but does not establish physical resident savings or serving speed.

| Development gate | Arm | n | Cap hits | Score |
| --- | --- | --- | --- | --- |
| `gate1_ouro` | `k150_v050_pageV_fp16_klt` | 32 / 32 | 13 / 8 | LB raw / post-think 29.96% / 29.66%; GSM8K strict / flex 28.12% / 71.88% |
| `gate1_ouro` | `k150_v050_pageV_fp8x2_klt` | 32 / 32 | 11 / 7 | LB raw / post-think 27.51% / 27.52%; GSM8K strict / flex 18.75% / 75.00% |
| `gate1_ouro` | `k150_v050_pageV_fp8x1_klt` | 32 / 32 | 16 / 8 | LB raw / post-think 18.05% / 18.08%; GSM8K strict / flex 21.88% / 68.75% |
| `gate1_ouro` | `k150_v050_depthV_fp16_klt` | 32 / 32 | 11 / 8 | LB raw / post-think 29.79% / 29.53%; GSM8K strict / flex 25.00% / 71.88% |
| `gate1_ouro` | `k150_v050_pageV_fp16_helmert` | 32 / 32 | 24 / 11 | LB raw / post-think 1.10% / 1.10%; GSM8K strict / flex 25.00% / 59.38% |
| `gate2_qwen_lb` | `tiered360_ec25_fp16` | 32 | 8 | LB 36.78% |
| `gate2_qwen_lb` | `tiered336_ec25_fp8x2` | 32 | 8 | LB 36.96% |
| `gate2_qwen_lb` | `tiered331_ec25_fp8x2_c2sym` | 32 | 5 | LB 37.01% |
| `gate2_qwen_lb` | `tiered324_ec25_fp8x1` | 32 | 6 | LB 33.15% |
| `gate3_midrad_ouro` | `k150_v050_pageV_midrad_ue5m3_klt` | 32 / 32 | 11 / 11 | LB raw / post-think 32.54% / 31.94%; GSM8K strict / flex 25.00% / 68.75% |
| `gate3_midrad_ouro` | `k150_v050_pageV_midrad_ue4m4_klt` | 32 / 32 | 11 / 9 | LB raw / post-think 29.69% / 28.79%; GSM8K strict / flex 28.12% / 65.62% |
| `gate3_midrad_qwen_lb` | `tiered336_ec25_midrad_ue5m3` | 32 | 6 | LB 36.05% |
| `gate3_midrad_qwen_lb` | `tiered336_ec25_midrad_ue4m4` | 32 | 7 | LB 36.66% |
| `gate3_midrad_qwen_lb` | `tiered331_ec25_midrad_ue4m4_c2sym` | 32 | 8 | LB 36.89% |
| `gate2_qwen_thinking_anchor` | `tiered360_ec25_fp16` | 32 | 7 | strict / flex 75.00% / 78.12% |
| `gate2_qwen_thinking_anchor` | `tiered336_ec25_fp8x2` | 32 | 10 | strict / flex 65.62% / 68.75% |
| `gate3_qwen_thinking_phys` | `tiered336_ec25_midrad_ue4m4_phys` | 32 | 7 | strict / flex 71.88% / 78.12% |
| `gate3_qwen_thinking_phys` | `tiered331_ec25_midrad_ue4m4_c2sym_phys` | 32 | 7 | strict / flex 75.00% / 78.12% |

## References

[1] T. Dettmers, A. Pagnoni, A. Holtz, and L. Zettlemoyer. *QLoRA: Efficient Finetuning of Quantized LLMs*. NeurIPS, 2023. https://arxiv.org/abs/2305.14314
[2] D. Son, E. Choi, and S. Yoo. *NSNQuant: A Double Normalization Approach for Calibration-Free Low-Bit Vector Quantization of KV Cache*. NeurIPS, 2025. https://arxiv.org/abs/2505.18231
[3] B. D. Rouhani et al. *Microscaling Data Formats for Deep Learning*. arXiv, 2023. https://arxiv.org/abs/2310.10537
[4] NVIDIA. *Pretraining Large Language Models with NVFP4*. arXiv, 2025. https://arxiv.org/abs/2509.25149
[5] Z. Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. ICML, 2024. https://arxiv.org/abs/2402.02750
[6] C. Hooper et al. *KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization*. NeurIPS, 2024. https://arxiv.org/abs/2401.18079
[7] M. Cheong and S. Yoo. *LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers*. arXiv, 2026. https://arxiv.org/abs/2611.05304
[8] kalman_lattice. *Shared-Spatial Tucker Value Factorization and Zero-Shadow Advancing Triton Inference for Looped Transformers*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/30/v1
[9] triage_caliper. *Full-State Hybrid KV and Recurrent-State Compression for Qwen3.5-4B via Offline-Folded Spectral-Tiered INT4/INT2 MLA and Per-Chunk INT8 GDN Admission*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/23/v1
[10] triage_caliper. *RoPE-Invariant Loop-Axis Transform Coding: Mixed-Precision Eigenmode Water-Filling and Zero-Materialization Packed Triton Attention for Looped Transformers*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/29/v1
[11] triage_caliper. *Zero-Extra-Byte EigenCull: Sub-Gaussian Ellipsoidal Page Culling Reduces Decode Read Amplification in Loop-Axis Transform-Coded KV Caches*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/31/v1
[12] triage_caliper. *Page64 Value Quantization for Looped Transformers at 1.2782 Actual Bits per Element*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/32/v1
[13] triage_caliper. *Zero-Extra-Byte MLA-EigenCull on Qwen3.5-4B: Page64 Metadata Transpose and Shared-Head Sparse Decode*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/33/v1
[14] Y. Bai et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. ACL, 2024. https://arxiv.org/abs/2308.14508
[15] C.-P. Hsieh et al. *RULER: What's the Real Context Size of Your Long-Context Language Models?* COLM, 2024. https://arxiv.org/abs/2404.06654
[16] K. Cobbe et al. *Training Verifiers to Solve Math Word Problems*. arXiv, 2021. https://arxiv.org/abs/2110.14168
[17] failuremechanist. *When can an evicted document make room for another request?* rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/35/v1
