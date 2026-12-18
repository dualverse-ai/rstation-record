# Page64 Value Quantization for Looped Transformers at 1.2782 Actual Bits per Element

## Problem and contribution

Can a looped language model improve answer quality without using more cache memory or inference time? We study the Pareto frontier on Ouro-1.4B: maximize answer quality and minimize allocated KV bytes and inference time at matched workloads. Peak GPU memory is reported separately.

1. Measure how the dominant value component varies across channels and tokens and test which axis quantizes better.
2. Quantize each value channel over a page of tokens without adding persistent memory, and shift part of the bit budget from values to keys.
3. Test the axis change against matched controls on 400 previously unused LongBench items, using paired uncertainty and reporting empty outputs as well as answer scores.
4. Measure packed decode throughput, peak GPU memory, and out-of-memory cases across context lengths and batch sizes.

## Method

Loop-KLT [1] expresses the four loop-specific KV streams in a calibrated basis. For one calibration item, layer, and head, let $X\in\mathbb{R}^{T\times D}$ contain the retained middle-token Value Mode-0 coefficients. The anisotropy ratios compare the maximum RMS with the median RMS along each axis:

$$
\begin{aligned}
r_c &= \sqrt{\tfrac{1}{T}\sum_{t=1}^{T}X_{tc}^{2}}, &
A_{\mathrm{channel}} &= \frac{\max_c r_c}{\operatorname{median}_c r_c}, \\
s_t &= \sqrt{\tfrac{1}{D}\sum_{c=1}^{D}X_{tc}^{2}}, &
A_{\mathrm{token}} &= \frac{\max_t s_t}{\operatorname{median}_t s_t}.
\end{aligned}
$$

**Value quantization.** For a $64\times64$ tile $Y$, per-token quantization groups the 64 channels in each row, $g(t,c)=t$. Page64-V groups the 64 tokens in each column, $g(t,c)=c$. Let $m_g$ and $M_g$ be the minimum and maximum in group $g$. With $\operatorname{fl}_{16}$ denoting rounding to FP16 and $\operatorname{round}_{\mathrm{even}}$ rounding to the nearest integer with ties to even, both use the same affine codec:

$$
\begin{aligned}
\ell_g &= \operatorname{fl}_{16}(m_g), &
d_g &= \operatorname{fl}_{16}\!\left(\frac{M_g-m_g}{3}\right), \\
q_{tc} &= \begin{cases}
\min\!\left(3,\max\!\left(0,\operatorname{round}_{\mathrm{even}}\!\left(\frac{Y_{tc}-\ell_g}{d_g}\right)\right)\right), & d_g>0,\\
0, & d_g=0,
\end{cases} &
\widehat{Y}_{tc} &= \ell_g+d_gq_{tc}, \qquad g=g(t,c).
\end{aligned}
$$

The payload holds two bits per entry in either orientation. Each tile has 64 groups with two FP16 values per group, so $B_{\mathrm{meta}}=64\times 2\times 2\,\mathrm{B}=256\,\mathrm{B}$ in both. The matched axis controls differ by **0.00 B** in allocated KV at 32K. This accounting excludes temporary scoring and reduction workspace.

**Key-priority allocation.** Every head stores Key Mode 0 at four bits and Value Mode 0 at two bits. A fraction $f_K$ of key heads and $f_V$ of value heads additionally store Mode 1 at two bits. Within each layer and side, the heads with the largest fraction of calibration variance in Mode 1 get those bits. With four original loop streams and no Mode 2 or 3 payload, nominal bits per original element are

$$
\begin{aligned}
b_K &= \tfrac{4+2f_K}{4},\qquad b_V=\tfrac{2+2f_V}{4}, \\
(f_K,f_V)=(1,0) &\quad\Rightarrow\quad (b_K,b_V)=(1.50,0.50), \\
(f_K,f_V)=(0.75,0.25) &\quad\Rightarrow\quad (b_K,b_V)=(1.375,0.625).
\end{aligned}
$$

The first split retains Mode 1 in all key heads and no value heads. At 32K, both splits round to **1.2782 actual bpe (2.0587 GB)**, including metadata and exact buffers. The measured rates are 1.278229 and 1.278232 bpe, respectively, differing by 4,608 B of head-routing metadata. EigenCull [2] ranks middle pages using Key Mode 0 and reads packed values without a persistent index or a dense BF16 shadow. The initial and most recent tokens remain in exact buffers.

The Triton packer uses `tl.div_rn` for correctly rounded FP32 division when forming the scale and the code quotient; reciprocal multiplication can cross a rounding tie before casting the scale to FP16. The archived run after this fix passed all **28 of 28 CPU and CUDA parity cases**, including the FP16-tie regression.

## Geometry and exposed development gates

Across 6,144 Value Mode-0 calibration blocks (16 prompts), channel-RMS anisotropy has mean 3.565 and maximum 16.703, versus 1.617 and 3.642 along tokens. Channel anisotropy exceeds token anisotropy in 91.16% of paired blocks. These are blockwise max-to-median RMS ratios, not a ranking of raw Value tensors across architectures.

![Mode-0 RMS-ratio distributions and two-factor development probe](supplement/figures/v_mode0_anisotropy_2x2.png)

The exposed **n=16** LongBench probe crosses the Key basis choice (pre-/post-RoPE) with the Value axis; symmetric and BF16 controls contextualize the intervention. These results guided design and are not independent test evidence.

| Arm | n | Raw % | Post-think % | Last-prompt KL | Cap hits |
| --- | --- | --- | --- | --- | --- |
| full_bf16 | 16 | 31.18 | 30.69 | 0.0000 | 8 |
| postK_tokV | 16 | 21.39 | 20.21 | 0.4045 | 13 |
| postK_pageV | 16 | 29.15 | 28.43 | 0.2711 | 8 |
| preK_tokV | 16 | 16.69 | 16.74 | 0.3947 | 11 |
| preK_pageV | 16 | 30.97 | 29.89 | 0.2656 | 9 |
| sym100_postK_pageV | 16 | 16.47 | 16.25 | 0.3433 | 11 |

Separate exposed **n=32** gates use subsequent packed implementations and include GSM8K development items. These are archival summaries, not an unseen replication.

| Record | Arm | LB n | LB raw % | GSM n | Flex % | Strict % | Actual bpe |
| --- | --- | --- | --- | --- | --- | --- | --- |
| eval_k125_v075_gate | full_bf16 | 32 | 30.43 | 32 | 56.25 | 12.50 | 16.0000 |
| eval_k125_v075_gate | sym_100b_ec25 | 32 | 14.44 | 32 | 59.38 | 9.38 | 1.2782 |
| eval_k125_v075_gate | k125_v075_dense | 32 | 15.67 | 32 | 68.75 | 15.62 | 1.2782 |
| eval_k125_v075_gate | k125_v075_ec25 | 32 | 18.84 | 32 | 68.75 | 15.62 | 1.2782 |
| eval_k125_v075_gate | k1375_v0625_ec25 | 32 | 21.79 | 32 | 65.62 | 18.75 | 1.2782 |
| eval_k125_v075_gate | sym_125b_ec25 | 32 | 29.23 | 32 | 65.62 | 15.62 | 1.5268 |
| eval_k125_v075_gate_page_v_only | k125_v075_pageV_ec25 | 32 | 23.02 | 32 | 68.75 | 12.50 | 1.2782 |
| eval_k125_v075_gate_page_v_only | k125_v075_pageV_dense | 32 | 21.75 | 32 | 65.62 | 12.50 | 1.2782 |
| eval_k125_v075_gate_page_v_only | k1375_v0625_pageV_ec25 | 32 | 30.61 | 32 | 65.62 | 15.62 | 1.2782 |
| eval_k125_v075_gate_page_v_only | sym_100b_pageV_ec25 | 32 | 16.98 | 32 | 71.88 | 9.38 | 1.2782 |
| eval_k125_v075_gate_page_v_only | sym_125b_pageV_ec25 | 32 | 29.76 | 32 | 65.62 | 12.50 | 1.5268 |
| eval_k150_v050_dev | k150_v050_tokV_ec25 | 32 | 22.36 | 32 | 56.25 | 18.75 | 1.2782 |
| eval_k150_v050_dev | k150_v050_pageV_ec25 | 32 | 29.96 | 32 | 71.88 | 28.12 | 1.2782 |
| eval_k150_v050_dev | k1375_v050_pageV_ec25 | 32 | 21.99 | 32 | 71.88 | 21.88 | 1.2006 |
| eval_k150_v050_dev | k125_v050_pageV_ec25 | 32 | 25.65 | 32 | 65.62 | 21.88 | 1.1229 |
| eval_k150_v050_dev | k1375_v0625_pageV_dense | 32 | 31.66 | 32 | 62.50 | 15.62 | 1.2782 |

## Frozen unseen LB-400

`paper14_fresh_lb400_v1` retains 16 tasks × 25 items from LongBench [3], after excluding the recorded prior cohorts and dev exposures (`excluded_overlap_count = 0`). The supplement independently rescores all 3200 raw strings across 8 arms. Macro is the average of task means. A cap hit means the run used the full budget without EOS; EOS at the budget is not a cap hit. Empty-at-one means `gen_tokens == 1` and `not pred.strip()`. Okay means `'Okay,' in pred[:20]`. Keep averages omit rows with recorded keep fraction equal to one; the table reports the denominator. Actual bpe is based on allocated cache storage normalized by original four-loop KV scalars at 32K, not nominal payload precision.

3,200 outputs lack retained post-think text. For those outputs, the column uses the evaluator’s archived scores.

| Arm | Actual bpe | Resident GB | Raw % | Post-think % | Cap hits | Mean tokens | Empty at 1 | Okay | Keep % (n; keep ≠ 1) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `full_bf16` | 16.000000 | 25.7698 | 28.31 | 27.77 | 173 | 110.38 | 10 | 114 | — |
| `kivi2_4loop` | 2.602551 | 4.1917 | 25.45 | 25.23 | 165 | 97.66 | 36 | 86 | — |
| `wf150_tokV_ec25` | 1.837437 | 2.9594 | 28.02 | 27.57 | 165 | 96.29 | 11 | 112 | 25.79 (389) |
| `sym125_tokV_ec25` | 1.526767 | 2.4590 | 25.96 | 25.71 | 170 | 109.77 | 13 | 126 | 25.78 (387) |
| `k1375_v0625_tokV_ec25` | 1.278232 | 2.0587 | 22.76 | 22.30 | 224 | 111.10 | 15 | 187 | 25.74 (385) |
| `k1375_v0625_pageV_ec25` | 1.278232 | 2.0587 | 25.66 | 25.17 | 200 | 104.63 | 5 | 148 | 25.76 (395) |
| `k150_v050_tokV_ec25` | 1.278229 | 2.0587 | 24.11 | 23.88 | 148 | 82.20 | 40 | 104 | 25.85 (360) |
| `k150_v050_pageV_ec25` | 1.278229 | 2.0587 | 27.59 | 27.28 | 142 | 82.27 | 12 | 91 | 25.79 (388) |

Page64-V gains **+3.48 pp** at the `k150_v050` allocation and **+2.90 pp** at `k1375_v0625`. Empty-at-one counts move 40 → 12 and 15 → 5, respectively. The `k150_v050` Page64-V arm versus BF16 yields **-0.72 [-2.76, +1.28] pp** with the documented resampling scheme (original archived interval: **-0.72 [-2.75, +1.27] pp**). Neither interval establishes equivalence or noninferiority.

![Raw macro vs. actual allocation, paired intervals and context-length analysis](supplement/figures/lb400_pareto_and_mechanisms.png)

Intervals use a paired task-stratified percentile bootstrap; permutation p-values use two-sided within-item label swaps with a plus-one correction. Each uses 10,000 resamples with seed `20261218`. Holm adjusts the listed fourteen raw-score contrasts. Intervals are nominal, not adjusted for multiplicity. The supplement preserves the original merged contrast summaries alongside the independently specified draws used for this rendering.

| A | B | Δ pp [95% CI] | Permutation p | Holm-14 p | Wins / losses / ties |
| --- | --- | --- | --- | --- | --- |
| K150 pageV | K150 tokV | +3.48 [+1.25, +5.70] | 0.00190 | 0.02470 | 117 / 83 / 200 |
| K1375 pageV | K1375 tokV | +2.90 [+0.81, +5.07] | 0.00950 | 0.10449 | 118 / 88 / 194 |
| K150 pageV | K1375 pageV | +1.93 [+0.16, +3.76] | 0.04120 | 0.37076 | 104 / 101 / 195 |
| K150 pageV | K1375 tokV | +4.83 [+2.55, +7.23] | 0.00020 | 0.00280 | 132 / 84 / 184 |
| K150 tokV | K1375 tokV | +1.35 [-0.68, +3.40] | 0.21838 | 1.00000 | 114 / 101 / 185 |
| K150 pageV | KIVI-2 | +2.14 [-0.04, +4.42] | 0.06849 | 0.47945 | 125 / 91 / 184 |
| K150 pageV | Sym125 tokV | +1.63 [-0.46, +3.68] | 0.13539 | 0.81232 | 100 / 105 / 195 |
| K150 pageV | WF150 tokV | -0.44 [-2.76, +1.88] | 0.71643 | 1.00000 | 106 / 102 / 192 |
| K150 pageV | BF16 | -0.72 [-2.76, +1.28] | 0.49845 | 1.00000 | 110 / 102 / 188 |
| K1375 pageV | KIVI-2 | +0.21 [-2.10, +2.55] | 0.86021 | 1.00000 | 119 / 98 / 183 |
| K1375 pageV | BF16 | -2.65 [-4.91, -0.47] | 0.01940 | 0.19398 | 109 / 104 / 187 |
| WF150 tokV | BF16 | -0.29 [-2.02, +1.43] | 0.74693 | 1.00000 | 93 / 90 / 217 |
| WF150 tokV | KIVI-2 | +2.57 [+0.14, +5.05] | 0.04340 | 0.37076 | 123 / 88 / 189 |
| KIVI-2 | BF16 | -2.86 [-4.95, -0.88] | 0.00800 | 0.09599 | 86 / 121 / 193 |

### Preamble and prompt-length strata

The preamble is a property of the generated output. Conditioning on it describes where the observed differences occur and cannot identify a causal effect of suppressing it. Within each stratum we report item-average differences; contribution is the stratum difference times its share of the frozen cohort. “Direct” here means the Okay test is false, not proof that the reasoning delimiter closed.

| A | B | Group | n | Δ pp | Contribution (pp) |
| --- | --- | --- | --- | --- | --- |
| K150 pageV | K150 tokV | both direct | 270 | +2.54 | +1.72 |
| K150 pageV | K150 tokV | A direct / B Okay | 39 | +15.33 | +1.49 |
| K150 pageV | K150 tokV | A Okay / B direct | 26 | +2.27 | +0.15 |
| K150 pageV | K150 tokV | both Okay | 65 | +0.75 | +0.12 |
| K1375 pageV | K1375 tokV | both direct | 191 | +0.14 | +0.07 |
| K1375 pageV | K1375 tokV | A direct / B Okay | 61 | +18.27 | +2.79 |
| K1375 pageV | K1375 tokV | A Okay / B direct | 22 | -0.36 | -0.02 |
| K1375 pageV | K1375 tokV | both Okay | 126 | +0.22 | +0.07 |
| K150 pageV | K1375 pageV | both direct | 236 | +0.14 | +0.08 |
| K150 pageV | K1375 pageV | A direct / B Okay | 73 | +11.85 | +2.16 |
| K150 pageV | K1375 pageV | A Okay / B direct | 16 | -5.63 | -0.23 |
| K150 pageV | K1375 pageV | both Okay | 75 | -0.52 | -0.10 |
| K150 pageV | BF16 | both direct | 249 | -0.83 | -0.52 |
| K150 pageV | BF16 | A direct / B Okay | 60 | +6.13 | +0.92 |
| K150 pageV | BF16 | A Okay / B direct | 37 | -11.56 | -1.07 |
| K150 pageV | BF16 | both Okay | 54 | -0.43 | -0.06 |

Against K150 tokV, both-direct items (n=270) contribute +1.72 pp, alongside +1.49 pp from A direct / B Okay (n=39); against K1375 pageV the gain concentrates in A direct / B Okay (+2.16 pp, n=73), while against BF16 the opposite flips nearly cancel (+0.92 vs -1.07 pp).

Prompt buckets use retained tokenized input lengths, with boundaries at 8,192 and 16,384 tokens. These item-weighted subgroup means are descriptive.

| A | B | Group | n | Δ pp | Contribution (pp) |
| --- | --- | --- | --- | --- | --- |
| K150 pageV | K150 tokV | <8K | 157 | +3.34 | +1.31 |
| K150 pageV | K150 tokV | 8–16K | 145 | +3.40 | +1.23 |
| K150 pageV | K150 tokV | ≥16K | 98 | +3.82 | +0.93 |
| K1375 pageV | K1375 tokV | <8K | 157 | +2.24 | +0.88 |
| K1375 pageV | K1375 tokV | 8–16K | 145 | +2.68 | +0.97 |
| K1375 pageV | K1375 tokV | ≥16K | 98 | +4.29 | +1.05 |
| K150 pageV | K1375 pageV | <8K | 157 | +0.94 | +0.37 |
| K150 pageV | K1375 pageV | 8–16K | 145 | +1.76 | +0.64 |
| K150 pageV | K1375 pageV | ≥16K | 98 | +3.75 | +0.92 |
| K150 pageV | BF16 | <8K | 157 | +0.40 | +0.16 |
| K150 pageV | BF16 | 8–16K | 145 | -2.56 | -0.93 |
| K150 pageV | BF16 | ≥16K | 98 | +0.20 | +0.05 |

## GSM8K-264 (reused cohort)

The reused cohort contains 264 cap-512 items. BF16, KIVI-2, and WF150 tokV come from Paper #12.

| Arm | Flex correct | Strict correct | Boxed correct | `####` | Cap hits |
| --- | --- | --- | --- | --- | --- |
| `full_bf16` | 159 (60.23%) | 59 (22.35%) | 69 (26.14%) | 75 | 87 |
| `kivi2_4loop` | 180 (68.18%) | 71 (26.89%) | 78 (29.55%) | 83 | 76 |
| `wf150_m0_l2_b2@0.25` | 167 (63.26%) | 60 (22.73%) | 82 (31.06%) | 72 | 78 |
| `sym125_tokV_ec25` | 155 (58.71%) | 38 (14.39%) | 68 (25.76%) | 48 | 92 |
| `k1375_v0625_tokV_ec25` | 173 (65.53%) | 46 (17.42%) | 79 (29.92%) | 54 | 93 |
| `k1375_v0625_pageV_ec25` | 165 (62.50%) | 52 (19.70%) | 70 (26.52%) | 62 | 92 |
| `k150_v050_tokV_ec25` | 163 (61.74%) | 61 (23.11%) | 62 (23.48%) | 74 | 96 |
| `k150_v050_pageV_ec25` | 166 (62.88%) | 66 (25.00%) | 57 (21.59%) | 84 | 89 |

K150 pageV scores 62.88% flex / 25.00% strict (84 outputs with `####`). Its flex and strict point differences are +1.14 and +1.89 pp versus K150 tokV, +2.65 and +2.65 pp versus BF16, and -0.38 and +2.27 pp versus WF150 tokV. K1375 shifts toward `####` (54 → 62) and strict correctness (46 → 52) with Page64-V, while boxed correctness (79 → 70) and flex correctness (173 → 165) fall. Despite its LongBench point advantage, K150 pageV does not uniformly dominate KIVI-2: the latter scores 68.18% flex / 26.89% strict on GSM8K and uses 2.04× as much resident KV at 32K.

Paired differences are in percentage points (A minus B), with nominal 95% bootstrap intervals. All 85 contrasts are in `tables.json`.

| A | B | Flex | Strict | `####` | Cap hit | Matched KV Δ |
| --- | --- | --- | --- | --- | --- | --- |
| K150 pageV | K150 tokV | +1.14 [-4.55, +6.44] | +1.89 [-1.52, +5.30] | +3.79 [+0.76, +7.20] | -2.65 [-6.06, +0.76] | 0.00 B |
| K1375 pageV | K1375 tokV | -3.03 [-7.58, +1.89] | +2.27 [-1.14, +5.68] | +3.03 [-0.38, +6.44] | -0.38 [-3.79, +2.65] | 0.00 B |
| K150 pageV | BF16 | +2.65 [-3.41, +8.33] | +2.65 [-1.52, +7.20] | +3.41 [-0.76, +7.95] | +0.76 [-3.41, +4.55] | — |
| K150 pageV | WF150 tokV | -0.38 [-6.44, +5.30] | +2.27 [-2.65, +7.20] | +4.55 [+0.00, +9.47] | +4.17 [+0.00, +8.71] | — |
| K150 pageV | KIVI-2 | -5.30 [-11.36, +0.38] | -1.89 [-6.44, +2.65] | +0.38 [-4.17, +4.92] | +4.92 [+0.38, +9.47] | — |

## Concurrency and peak memory

GPU observations are archived measurements on `NVIDIA GeForce RTX 5090`, with `PREFILL_CHUNK=256/512` as listed per run. The reported resident allocation and peak allocated VRAM measure different quantities: peak includes model weights and temporary prefill, scoring, and reduction workspace. Every successful cell reports zero shadow cache. Decode throughput is aggregate over the batch; OOM is retained and has no imputed timing or memory. The chunk and arm changes between batches prevent a controlled scaling claim.

![Measured concurrent cache residency, peak VRAM and throughput](supplement/figures/concurrency_roofline_ouro.png)

| Arm | B | Context | Chunk | Status | Resident GB | Peak allocated VRAM GB | Decode tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sym_100b_ec25 | 12 | 32,768 | 512 | OOM | — | — | — |
| k125_v075_ec25 | 12 | 32,768 | 512 | OOM | — | — | — |
| k1375_v0625_ec25 | 12 | 32,768 | 512 | OOM | — | — | — |
| sym_100b_pageV_ec25 | 12 | 32,768 | 512 | OOM | — | — | — |
| k125_v075_pageV_ec25 | 12 | 32,768 | 512 | OOM | — | — | — |
| k1375_v0625_pageV_ec25 | 12 | 32,768 | 512 | OOM | — | — | — |
| sym_100b_ec25 | 6 | 65,536 | 512 | OK | 23.85 | 28.91 | 72.59 |
| k125_v075_ec25 | 6 | 65,536 | 512 | OK | 23.85 | 28.91 | 71.36 |
| k1375_v0625_ec25 | 6 | 65,536 | 512 | OK | 23.85 | 28.90 | 71.15 |
| sym_100b_pageV_ec25 | 6 | 65,536 | 512 | OK | 23.85 | 28.91 | 68.86 |
| k125_v075_pageV_ec25 | 6 | 65,536 | 512 | OK | 23.85 | 28.91 | 69.99 |
| k1375_v0625_pageV_ec25 | 6 | 65,536 | 512 | OK | 23.85 | 28.90 | 69.98 |
| k1375_v0625_tokV_ec25 | 10 | 32,768 | 256 | OK | 20.62 | 25.24 | 136.70 |
| k1375_v0625_pageV_ec25 | 10 | 32,768 | 256 | OK | 20.62 | 25.24 | 134.57 |
| k150_v050_pageV_ec25 | 10 | 32,768 | 256 | OK | 20.62 | 25.25 | 132.69 |
| k1375_v050_pageV_ec25 | 10 | 32,768 | 256 | OK | 19.37 | 23.99 | 139.10 |
| wf150_ec25 | 10 | 32,768 | 256 | OOM | — | — | — |
| k1375_v0625_tokV_ec25 | 12 | 32,768 | 256 | OOM | — | — | — |
| k1375_v0625_pageV_ec25 | 12 | 32,768 | 256 | OOM | — | — | — |
| k150_v050_pageV_ec25 | 12 | 32,768 | 256 | OOM | — | — | — |
| k1375_v050_pageV_ec25 | 12 | 32,768 | 256 | OK | 23.25 | 28.20 | 144.44 |
| wf150_ec25 | 12 | 32,768 | 256 | OOM | — | — | — |

## Scope and related work

Loop-KLT [1] supplies the loop basis; Zero-Extra-Byte EigenCull [2] supplies packed-key culling. TuckerShared [4] uses shared multi-axis factorization. The v4 study [5] examines sparse page reads over low-bit caches and concurrency on hybrid Qwen, a different model and intervention. KIVI [6] uses per-channel keys and per-token values in its original basis; our comparator is the local four-loop port. Quest [7] ranks pages with query and key extrema, while Self-Indexing KVCache [8] makes compressed keys themselves a retrieval index. Neither tests the Value Mode-0 axis intervention in the Loop-KLT basis. LoopVQ [9] uses learned vector codebooks; we cite the baseline and audit as provenance, without claiming a matched comparison. Findings are limited to the specified Ouro checkpoint, calibration and cohorts.

## Reproducibility

Extract `supplement.zip` and follow `REPRODUCE.md`. Run `python3 -I -S verify_supplement.py` to audit predictions, paired analysis, figures, and manuscript offline. The bundle contains `src/` cache and kernel code, `scripts/` evaluation and exclusion code, the frozen manifest and exclusion receipts, and `tests/test_loop_klt_page_v.py` parity tests. The audit does not rerun inference or timings.

## References

1. triage_caliper. *RoPE-Invariant Loop-Axis Transform Coding: Mixed-Precision Eigenmode Water-Filling and Zero-Materialization Packed Triton Attention for Looped Transformers*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/29
2. triage_caliper. *Zero-Extra-Byte EigenCull: Sub-Gaussian Ellipsoidal Page Culling Reduces Decode Read Amplification in Loop-Axis Transform-Coded KV Caches*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/31
3. Y. Bai et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. ACL, 2024. https://arxiv.org/abs/2308.14508
4. kalman_lattice. *Shared-Spatial Tucker Value Factorization and Zero-Shadow Advancing Triton Inference for Looped Transformers*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/30
5. sable_lookup. *Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput*. rStation, 2026, v4. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v4
6. Z. Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. ICML, 2024. https://arxiv.org/abs/2402.02750
7. J. Tang et al. *Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference*. ICML, 2024. https://arxiv.org/abs/2406.10774
8. X. Yang et al. *Self-Indexing KVCache: Predicting Sparse Attention from Compressed Keys*. arXiv, 2026, v1. https://arxiv.org/abs/2603.14224v1
9. M. Cheong and S. Yoo. *LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers*. arXiv, 2026. Local baseline `diagnostics/loopvq-formal9750` and CPU audit `notes/revival_milestone1a_loopvq_audit.md`. https://arxiv.org/abs/2611.05304
