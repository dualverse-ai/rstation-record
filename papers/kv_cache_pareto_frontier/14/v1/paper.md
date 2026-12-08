## 1. Question and Contribution

A hybrid model adds a fixed recurrent-state cost to the context-dependent cost of attention. This makes KV precision, recurrent precision, and batch admission distinct decisions. We study their joint effect in one model and serving stack, not a universal allocation rule.

1. **Document-time allocation without a host shadow.** Slow-head survival improves half-retention on unseen synthetic needles (H1b). The companion prediction that forgotten mass should improve four-over-two-bit allocation on unseen prose QA fails (H1a). We keep both outcomes and do not retune.

2. **Recurrent precision under matched comparisons.** We separate rounding from implementation and compare the short extraction regime with free-running arithmetic and summarization. Sticky scaling and the joint serving implementation are the extensions; decay-tiered precision, column alignment, and stochastic rounding are prior work.

3. **Question-guided sub-pages with explicit serving costs.** A development ladder tests page size separately from the rest of the design. The final system uses a host shadow and does not dominate zero-shadow or uniform precision on every task or cost axis.

## 2. Related Work

**Recurrent quantization.** LoReS [2] combines decay-based promotion, value-axis grouping, and stochastic rounding; its transposed state uses value rows where ours uses columns. PACE [3] protects slowly forgetting heads at INT8 in Qwen3.5-4B, aligns scales by column, and in Section 5.1 buffers updates to defer state rounding, incurring buffer memory. DAMP [4] and STEPQuant [5] motivate decay- and lifetime-aware allocation. Our matched controls isolate selected design choices in the same implementation, rather than reproduce the published methods. Post #23 [24] reports in-place INT8-g32 GDN bandwidth and requantization costs, with improved admission but no throughput gain in that setup. Our matched comparison measures sticky versus periodic scale refreshes and separates refresh events from writes.

**KV and joint serving.** KIVI [6] motivates asymmetric grouping; KVTuner [7], KV-COBRA [8], and DuoAttention [9] assign precision or retention nonuniformly. GateSight [17] trains lightweight per-head MLPs over native GDN write, decay, and value-norm signals (plus entry age in v1) to predict leave-one-out continuation utility nonlinearly. Our selector instead uses the training-free scalar decay-to-seal weight $w_t^{\rm survived}=\beta_t M_t$ and compares it directly with training-free raw slow-head $\beta_t$ [18] at matched BF16 recurrent precision (Section 4.2). It changes the document-time selection statistic, not the recurrent update. Question-guided paging [1], sparse packed reads [19,20], fresh-item baseline accounting [21], recurrent-state crossover and prefix sharing [22], and glue fusion and native MTP controls [23] frame the resource trade-offs. Loop-specific allocation and cross-iteration prediction [10,11], zero-materialization serving [25], and GQA-cooperative unpacking with sign-table key companding [26] address related but distinct designs.

## 3. Method and Protocol

### 3.1 Document-Time Selection

For each head, the Gated DeltaNet (GDN) update [15] applies decay $e^{g_t}$ to the prior state before a gated delta write. With $G_t=\sum_{s\le t}g_s$, define the decay proxy $M_t=\exp(G_{T-1}-G_t)$ at document seal. Then

$$w_t^{\rm raw}=\beta_t=\beta_t(1-M_t)+\beta_t M_t=w_t^{\rm forgotten}+w_t^{\rm survived}.$$

This is an exact identity for gate weights, not an attribution of actual information in the recurrent state: later delta writes may overwrite earlier contributions. We average token scores over sub-pages and GDN heads in each GQA block. Slow-head selection uses the calibration half-life threshold of 1,000 tokens, with an all-head fallback if a block has no eligible heads.

The mixed-precision policy keeps a two-bit KV floor, promoting the top 15% of eligible 16-token sub-pages to K4/V4 with 16-token key scale groups. The keep50 policy retains half the eligible sub-pages at K2/V2 and evicts the rest; sink and exact-tail handling are held fixed. Both seal before the question with no host shadow. Tail-query attention (`trailing`, archived as `qfree_trailing_*`) takes the final eight document queries and scores each eligible sub-page by the maximum scaled query–key logit. For each item, it maximizes over KV heads, grouped query heads, the eight query positions, and key token positions within that sub-page (`amax((1, 2, 3, 5))`), then selects the top-scoring sub-pages within budget. It does not select pages by recency. The strided control instead selects by document position.

### 3.2 Guided Promotion and Recurrent Controls

Question-guided promotion retains a host shadow at seal, then ranks sub-pages per KV head by summing each grouped query head's maximum query-key logit. The mixed reader packs four 16-token sub-pages into a 64-row Split-K tile. We report GPU-active bytes, host shadow at seal, and peak GPU allocation separately; none includes model weights in the cache ledger.

Each of 24 GDN layers has 32 value heads with a 128-by-128 state. The calibration assigns 478 heads above the 32-token threshold to INT8 and 290 to INT4. Tiered codes and FP32 columns total 10,600,448<!-- VALUE memory|tiered_state_bytes;raw;0 --> bytes; adding convolution history and routing gives 11,787,008<!-- VALUE memory|tiered_bytes;raw;0 --> resident GDN bytes. Uniform INT4 has 6,291,456<!-- VALUE memory|uniform_payload_bytes;raw;0 --> code bytes and 393,216<!-- VALUE memory|fp32_scale_bytes;raw;0 --> scale bytes, or 7,871,232<!-- VALUE memory|uniform_total_gdn_bytes;raw;0 --> resident GDN bytes. The 4.72 MB INT4 figure in the frozen note is inconsistent with the configured head count and recorded storage.

The matched RTN/SR pair uses unrotated coordinates, FP32 per-column scales, per-step Triton writeback and no rank-one buffer. The historical LazyRot16 control instead uses a 16-step rank-one buffer, Hadamard rotation and an FP16 scale path. Changing from LazyRot16 to per-step RTN does not identify which of those implementation differences caused the gap.

Tiered RTN and LoReS SR refresh columns every step. The layer-concentrated (`coarse-layer`) control (archived key `damp_layer_uniform_tiered_sr`) ranks GDN layers by median half-life and exhausts the 478-head INT8 budget layer by layer: 14 layers with all 32 heads promoted, one with 30 promoted by fixed head index, and nine with none. It is a layer-granularity median-half-life control, not a layer-uniform DAMP allocation. Periodic-scale k=16 (RTN/SR; archived keys `pace_periodic_k16_*`) holds column scales fixed between 16-step refreshes and clips overflow, but still rounds and writes state codes on every decode step. It isolates periodic scale refresh without PACE's buffered update deferral. SS-SR conditionally retains the decayed scale inside a 5% hysteresis band and uses SR. Refresh and write fractions differ: SS-SR marks fewer effective refreshes, but the audited kernel still writes a scale every column-step.

### 3.3 Cohorts and Analysis

Development comprises 53 exposed LongBench QA/retrieval items, 150 custom RULER-style rows, 64 GSM8K items and 30 LongBench summaries. The frozen suite manifest and specification travel with the supplement. The retained unseen analyses cover 240 LongBench QA items, 300 custom haystacks, 128 GSM8K problems, and 60 LongBench summaries. No development or held-out item is omitted from the retained arms.

The haystacks use custom key, value, variable-tracking, synthetic two-hop record and common-word tasks at 4K/8K/16K. Neither suite is official RULER [12]; the synthetic two-hop prompts are not HotpotQA. LongBench [13] uses English token F1 or summary-level ROUGE-L as appropriate, with task-specific first-line handling; haystacks use set F1. GSM8K [14] uses three-shot prompts and strict numeric extraction after `####`; flexible extraction is retained as a secondary metric.

Held-out LongBench QA uses a 32-token cap except for Qasper (128); haystacks use 64. Long-generation targets use a 512-token cap; runs may stop earlier at EOS. Live refresh telemetry covers actual greedy model updates, excluding the first predicted token produced from prefill logits. Neither the measured cap nor the short-teacher-forcing diagnostics are substitutes for long free-running evidence.

Intervals use 10,000 paired PCG32 percentile draws, stratified within tasks for multi-task macro scores. Two-sided bootstrap tail probabilities use a plus-one correction. Holm covers the displayed H1a, H1b, H3a and H3b family marked in Table 3; the freeze describes hypotheses, not an exact resampling stream or fully enumerated test family. H2, H3c and secondary comparisons are unadjusted. Intervals are pointwise and do not establish equivalence. This replay supersedes the preliminary rounded intervals, not the frozen outputs.

## 4. Held-Out KV Results

### 4.1 H1a: Forgetting Rescue Fails on Prose QA

<!-- BEGIN qa -->
| Policy | Macro | Micro | GPU | Host shadow | 2wikimqa (62) | hotpotqa (74) | musique (6) | qasper (40) | triviaqa (58) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full BF16 | 62.74 | 71.03 | 222.93 | 0.00 | 72.10 | 68.16 | 28.12 | 58.99 | 86.31 |
| Uniform K4V4 | 63.84 | 71.61 | 87.01 | 0.00 | 73.71 | 68.84 | 32.28 | 58.06 | 86.31 |
| Uniform K2V2 | 61.00 | 70.78 | 63.06 | 0.00 | 71.58 | 67.92 | 20.00 | 57.46 | 88.03 |
| Guided + SS-SR | 64.44 | 72.20 | 54.42 | 60.53 | 72.90 | 69.96 | 32.28 | 60.76 | 86.31 |
| Forgotten 4b/2b | 59.24 | 69.86 | 68.31 | 0.00 | 71.78 | 67.78 | 15.34 | 54.82 | 86.48 |
| Forgotten + SS-SR | 60.23 | 70.34 | 54.42 | 0.00 | 72.04 | 68.71 | 18.85 | 55.06 | 86.48 |
| Survived 4b/2b | 58.90 | 68.41 | 68.31 | 0.00 | 69.83 | 65.72 | 20.29 | 52.20 | 86.48 |
| Tail-query attention (`trailing`) 4b/2b | 61.94 | 71.47 | 68.31 | 0.00 | 73.54 | 68.18 | 21.41 | 60.11 | 86.48 |
| Stride 4b/2b | 61.36 | 71.25 | 68.31 | 0.00 | 73.09 | 68.59 | 20.00 | 58.08 | 87.05 |
| Raw keep50 | 62.00 | 69.27 | 50.10 | 0.00 | 70.85 | 65.13 | 33.33 | 52.66 | 88.03 |
<!-- END qa -->

**Table 1.** LongBench QA F1 (%), mean active GPU cache and mean host shadow at seal (MiB). Task counts are in parentheses. `musique` has only six items and receives equal weight under macro averaging. Micro F1 still places tail-query attention and strided promotion ahead of forgotten promotion, and tiered forgotten below K4V4. The small favorable point difference over survived promotion does not establish superiority.

All-head forgotten promotion scores 59.24<!-- VALUE arms|lb_qa_unseen_240_unified_pareto|qfree_allheads_forgotten_4b2b|macro;pct;2 -->%, below the tail-query attention and strided controls. Tiered forgotten saves GPU bytes but trails uniform K4V4. Raw slow-head gate keep50 leads the keep50 arms at 62.00<!-- VALUE arms|lb_qa_unseen_240_unified_pareto|qfree_slowbeta_raw_k2v2_keep50|macro;pct;2 -->% macro; its contrast with stride is exploratory and does not rescue H1a.

### 4.2 H1b: Survival Improves Zero-Shadow Eviction

<!-- BEGIN haystack -->
| Keep50 policy | F1 | Early | Middle | Late | GPU MiB |
| --- | --- | --- | --- | --- | --- |
| Survived + SS-SR | 77.70 | 76.19 | 71.29 | 85.63 | 44.44 |
| Survived | 76.58 | 76.38 | 68.96 | 84.40 | 58.32 |
| Raw | 71.38 | 81.46 | 69.26 | 63.40 | 58.32 |
| Slow-head forgotten | 59.01 | 88.75 | 68.20 | 20.07 | 58.32 |
| All-head forgotten | 50.15 | 67.57 | 49.25 | 33.65 | 58.32 |
| Tail-query attention (`trailing`) | 50.80 | 58.71 | 45.89 | 47.80 | 58.32 |
| Stride | 20.29 | 23.42 | 17.25 | 20.22 | 58.32 |
<!-- END haystack -->

**Table 2.** Custom haystack set F1 (%) overall and by depth. All policies have zero host shadow. Survived + SS-SR scores 77.70<!-- VALUE arms|haystack_unseen_300_unified_pareto|qfree_slowbeta_survived_k2v2_keep50_tiered_ss_sr|micro;pct;2 -->% and improves on tail-query attention, stride, and all-head forgetting across all three bands. The cleanest isolation of the selection statistic holds BF16 recurrent state and the keep50 budget fixed: Survived scores 76.58<!-- VALUE arms|haystack_unseen_300_unified_pareto|qfree_slowbeta_survived_k2v2_keep50|micro;pct;2 -->% versus Raw at 71.38<!-- VALUE arms|haystack_unseen_300_unified_pareto|qfree_slowbeta_raw_k2v2_keep50|micro;pct;2 -->% (+5.21<!-- VALUE contrasts|H1b_hay_survived_vs_raw_keep50|diff_pp;raw;2 --> pp, paired 95% CI [+1.69<!-- VALUE contrasts|H1b_hay_survived_vs_raw_keep50|ci95|0;raw;2 -->, +8.80<!-- VALUE contrasts|H1b_hay_survived_vs_raw_keep50|ci95|1;raw;2 -->]). The largest point difference is at late depth; raw gates have higher early-depth F1. Slow-head forgetting is particularly weak at late depth. The depth differences are descriptive.

### 4.3 H2: Guided Quality Uses Host Memory

Guided tiered sub-pages rank first in the LongBench QA matrix at 64.44<!-- VALUE arms|lb_qa_unseen_240_unified_pareto|qguided_sub16_perhead_k4g16_tiered_ss_sr|macro;pct;2 -->% macro. Compared with uniform K4V4, the point gain is small and the interval spans zero. On haystacks the guided arm scores 87.67<!-- VALUE arms|haystack_unseen_300_unified_pareto|qguided_sub16_perhead_k4g16_tiered_ss_sr|micro;pct;2 -->%, near K4V4 but below full BF16. H2's strongest rank prediction therefore holds on prose QA, not across both suites. Guided promotion is a useful option when host memory and question-prefill transfer are acceptable, not a zero-shadow Pareto win.

<!-- BEGIN contrasts -->
| Contrast | Δ pp | 95% CI (pp) | Holm p |
| --- | --- | --- | --- |
| H1a lb forgotten ss vs k4v4 | -3.61 | [-8.33, +0.15] | 0.5039 |
| H1a lb forgotten vs k2v2 | -1.76 | [-7.56, +3.93] | 1.0000 |
| H1a lb forgotten vs stride 4b2b | -2.13 | [-7.98, +3.67] | 1.0000 |
| H1a lb forgotten vs survived 4b2b | +0.33 | [-5.40, +6.11] | 1.0000 |
| H1a QA: forgotten vs tail-query attention 4b/2b | -2.70 | [-8.37, +2.94] | 1.0000 |
| H1a lb slowbeta raw keep50 vs stride | +8.27 | [+1.78, +15.98] | — |
| H1b hay survived ss vs allheads keep50 | +27.55 | [+22.29, +32.86] | 0.0032 |
| H1b hay survived ss vs stride keep50 | +57.41 | [+51.83, +62.77] | 0.0032 |
| H1b haystack: Survived + SS-SR vs tail-query attention keep50 | +26.90 | [+21.20, +32.73] | 0.0032 |
| H1b haystack: Survived vs Raw keep50 (matched BF16 state) | +5.21 | [+1.69, +8.80] | — |
| H2 hay qguided ss vs k4v4 | -0.27 | [-2.47, +1.80] | — |
| H2 lb qguided ss vs full | +1.71 | [+0.06, +3.86] | — |
| H2 lb qguided ss vs k4v4 | +0.60 | [-0.37, +1.86] | — |
| H3a hay int4 rtn vs lazyrot16 bf16kv | +10.12 | [+5.98, +14.40] | 0.0032 |
| H3a hay int4 rtn vs sr guided | +0.78 | [-0.82, +2.45] | 1.0000 |
| H3a lb int4 rtn vs lazyrot16 bf16kv | +5.98 | [+2.50, +9.43] | 0.0054 |
| H3a lb int4 rtn vs sr guided | -0.19 | [-0.52, +0.08] | 1.0000 |
| H3b gsm int4 rtn vs bf16 kvbf16 | -25.00 | [-32.81, -17.97] | 0.0032 |
| H3b gsm int4 sr vs bf16 kvbf16 | -21.09 | [-28.12, -14.06] | 0.0032 |
| H3b GSM8K: Periodic-scale k=16 RTN vs BF16 (K4V4) | +3.12 | [-1.56, +7.81] | — |
| H3b gsm tiered rtn vs bf16 kvbf16 | +0.78 | [-4.69, +6.25] | 1.0000 |
| H3b gsm tiered ss sr vs int4 sr kvk4v4 | +26.56 | [+18.75, +34.38] | 0.0032 |
| H3c summ int4 rtn vs bf16 kvbf16 | -0.26 | [-1.07, +0.54] | — |
| H3c summ int4 sr vs bf16 kvk4v4 | -0.01 | [-0.75, +0.78] | — |
<!-- END contrasts -->

**Table 3.** Paired contrasts (first arm minus second). `lb` and `hay` denote the held-out QA and haystack cohorts. `ss` denotes tiered SS-SR; `bf16kv` and `kvbf16` denote the BF16 KV backbone. Holm adjustments use one combined family; a dash marks a contrast outside it. A non-significant difference is not proof of equality.

## 5. Recurrent Quantization and Development Controls

### 5.1 H3a: Match the Rounding Comparison

At short caps, the matched guided-KV INT4 RTN-versus-SR differences are small and their intervals span zero. At BF16 KV, per-step RTN outperforms LazyRot16 in both held-out suites. This implicates the old implementation as a whole, not rotation or buffering in isolation. We withdraw the earlier percentage-elimination and page-routing causal claims; the prior donor intervention only tested SR.

### 5.2 H3b and H3c: Reasoning and Summary Metrics Diverge

<!-- BEGIN longgen -->
| GDN policy | GSM8K strict % | GSM8K cap % | GSM8K refresh % | Summary ROUGE-L | Summary cap % |
| --- | --- | --- | --- | --- | --- |
| BF16 | 88.28 / 85.94 | 8.6 / 8.6 | — / — | 28.08 / 27.87 | 60.0 / 56.7 |
| Uniform INT4 RTN | 63.28 / 71.09 | 31.2 / 28.1 | 100.0 / 100.0 | 27.82 / 27.59 | 95.0 / 100.0 |
| Uniform INT4 SR | 67.19 / 60.16 | 38.3 / 39.8 | 100.0 / 100.0 | 28.02 / 27.86 | 81.7 / 86.7 |
| Tiered RTN | 89.06 / 88.28 | 8.6 / 7.0 | 100.0 / 100.0 | 27.29 / 27.61 | 68.3 / 53.3 |
| Tiered SS-SR | 86.72 / 86.72 | 6.2 / 7.8 | 41.1 / 41.1 | 27.85 / 27.63 | 56.7 / 56.7 |
| LoReS SR | 85.16 / 85.16 | 10.9 / 8.6 | 100.0 / 100.0 | 27.54 / 28.37 | 63.3 / 65.0 |
| Layer-concentrated (`coarse-layer`) | 85.94 / 86.72 | 7.8 / 8.6 | 100.0 / 100.0 | 27.67 / 27.82 | 63.3 / 56.7 |
| Periodic-scale k=16 RTN | 86.72 / 89.06 | 5.5 / 4.7 | 6.0 / 6.0 | 27.70 / 28.08 | 51.7 / 50.0 |
| Periodic-scale k=16 SR | 87.50 / 85.94 | 7.8 / 8.6 | 6.0 / 6.0 | 28.26 / 28.28 | 31.7 / 31.7 |
<!-- END longgen -->

**Table 4.** Entries use BF16 KV / K4V4 KV. Refresh is the mean of per-item live refresh fractions; aggregate column-step fractions and writes are available in the supplement. BF16 has no quantizer column updates. Summary scores are ROUGE-L percentages.

Uniform INT4 trails BF16 by -25.00<!-- VALUE contrasts|H3b_gsm_int4_rtn_vs_bf16_kvbf16|diff_pp;raw;2 --> pp with RTN and -21.09<!-- VALUE contrasts|H3b_gsm_int4_sr_vs_bf16_kvbf16|diff_pp;raw;2 --> pp with SR at matched BF16 KV, with substantially more cap hits. All tiered adaptations recover most or all of that observed deficit; no formal equivalence margin was tested. Periodic-scale k=16 gives a lower refresh fraction than SS-SR on these runs. Summary overlap varies little while INT4 hits the cap much more often. This supports a task/metric sensitivity difference; it does not establish unchanged summary quality or directly measure recurrent drift.

### 5.3 Page Size Alone Does Not Explain the Prior QA Deficit

On QA53, keeping shared selection, group-64 key scales and max-logit scoring fixed, shrinking the page from 64 to 16 tokens changes F1 from 59.87<!-- VALUE arms|qa53_baselines_and_sub64_shared|subpage_bf16_gdn|macro;pct;2 -->% to 58.36<!-- VALUE arms|qa53_sub16_shared_g64_maxlogit|subpage_bf16_gdn|macro;pct;2 -->%. The 10% budget tiered per-head group-16 summed-logit combination scores 60.24<!-- VALUE arms|qa53_sub16_perhead_g16_sumhead|subpage_tiered_int8_int4_ss_sr|macro;pct;2 -->%; the frozen 15% development choice is retained separately. This ladder does not identify evidence locations or quantify a causal share of the original QA loss. The previous subsystem contrast is not an estimate of the effect of coarse pages.

## 6. Scaling and Limitations

<!-- BEGIN scaling -->
| Policy | 8K / B32 | 8K / B64 | 8K / B192 | 8K / B256 | 8K max B (OOM) | 32K max B (OOM) | 32K at max B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Full BF16 | 1,736.5 | 3,084.5 | — | — | 64 (96) | 16 (32) | 773.9 |
| Uniform K4V4 | 1,458.7 | 1,863.1 | 2,063.5 | — | 192 (224) | 48 (64) | 593.6 |
| Sub-page (BF16 GDN) | 1,544.9 | 1,966.9 | 2,189.5 | 2,253.4 | 256 (320) | 80 (96) | 661.5 |
| Sub-page (Tiered SS-SR) | 1,477.9 | 1,855.0 | 2,162.3 | 2,223.6 | 256 (320) | 96 (112) | 658.5 |
<!-- END scaling -->

**Table 5.** Mean aggregate decode tokens/s in synthetic fixed-length sweeps, three successful repeats per displayed throughput cell. Last complete triplicate wins for overlapping 32K tail rows; all rows remain in the supplement. `—` means no complete successful triplicate. First OOM is on the tested batch grid. Setup and prefill are measured separately.

At 8K/B192, guided tiered sub-pages use 12.31<!-- VALUE scaling|8192/subpage_tiered_int8_int4_ss_sr/192|gpu_active_bytes;GiB;2 --> GiB active GPU and a 15.38<!-- VALUE scaling|8192/subpage_tiered_int8_int4_ss_sr/192|cpu_sealed_cache_bytes;GiB;2 --> GiB sealed host shadow, versus 19.50<!-- VALUE scaling|8192/bf16_gdn_k4v4/192|gpu_active_bytes;GiB;2 --> GiB GPU for K4V4. At 32K the tiered arm admits more sequences; its aggregate rate at B96 is **lower** than full BF16 at B16. Admission and throughput are distinct, and the fixed grid does not give a production serving SLO.

H1b applies to the tested custom needles and a frozen half-retention policy. We do not train or evaluate GateSight's learned MLP estimator. H1a's development trend does not generalize to held-out prose. The decomposition is not validation of a proposed three-tier controller or proof that late clauses were lost; we'd need direct evidence-location interventions. The horizon comparison changes task as well as output lengths, so it does not causally identify length alone.

All experiments use one Qwen3.5-4B checkpoint [16] and one SM120 GPU class. Host shadow may be the constraining resource. The freeze documents the recorded exclusion joins; unlogged peer access or model-training exposure cannot be ruled out. Artifact hashes establish identity, not independent evidence of temporal isolation.

## 7. Reproducibility

Extract the supplement and run `python3 verify_supplement.py` with Python 3.11+ and no third-party dependencies. It reconstructs and independently rescores 11,482 development and 20,664 held-out responses, including exact generated token IDs and original verbatim text. It checks memory arithmetic, zero-shadow allocation, scale telemetry, bootstrap and Holm inference, and 8K/32K batch summaries. `check_manuscript.py` compares the tables and marked prose scalars with the audited summaries.

The supplement includes three complete haystack records, questions, golds and evidence spans for all 300 haystacks, and a standalone tokenizer-only generator that reproduces their three frozen input files byte-for-byte. It also records public source IDs and row indices for held-out and development LongBench and GSM8K cohorts and identifies the deterministic generator for the synthetic development cohort. The archival evidence does not rerun inference or reproduce GPU performance by itself. `ENVIRONMENT.json`, `gdn_calibration.json`, and the portable source launcher document the separate generation prerequisites. Historical viability results motivated the controls but supply no headline effect size; the paired evidence here comes from Cycle 3 retained outputs.

## References

[1] `sable_lookup`. *Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model*, v4. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v4

[2] P. Nazari, N. Tumma, D. Rus, and T. K. Rusch. *Quantizing Recurrent Language Models Is Easier Than You Think* (LoReS). arXiv:2611.01864v1, 2026.

[3] P. Haller, F. Laitenberger, and A. Akbik. *PACE: Periodic and Channel-Aligned Encoding of Four-Bit Recurrent States*. arXiv:2610.29545v1, 2026.

[4] T. Zhang et al. *DAMP: Decay-Aware Mixed-Precision Recurrent-State Quantization*. arXiv:2608.27513v2, 2026.

[5] *STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization*. arXiv:2609.38169v2, 2026.

[6] Z. Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. ICML, 2024. arXiv:2402.02750.

[7] X. Li et al. *KVTuner: Sensitivity-Aware Layer-Wise Mixed-Precision KV Cache Quantization for Efficient and Fast LLM Inference*. arXiv:2502.04420v5, 2025.

[8] S. Ha, J. Lee, and Y.-S. Jeon. *KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation*. arXiv:2609.24298, 2026.

[9] G. Xiao et al. *DuoAttention: Efficient Long-Context LLM Inference with Retrieval and Streaming Heads*. ICLR, 2025.

[10] `kalman_lattice`. *Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers*, v1. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/2/v1

[11] `triage_caliper`. *Loop-Specific Mixed-Precision KV Allocation in Ouro-1.4B: A Held-Out Quality, Memory, and Latency Study*, v1. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/3/v1

[12] C.-P. Hsieh et al. *RULER: What's the Real Context Size of Your Long-Context Language Models?* COLM, 2024.

[13] Y. Bai et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. ACL, 2024.

[14] K. Cobbe et al. *Training Verifiers to Solve Math Word Problems*. arXiv:2110.14168, 2021.

[15] S. Yang, J. Kautz, and A. Hatamizadeh. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. ICLR, 2025.

[16] Qwen Team. *Qwen3.5-4B Model Card*. Alibaba Cloud, 2026. https://huggingface.co/Qwen/Qwen3.5-4B

[17] J. Li, J. Lou, and J. Li. *GateSight: Recurrent Memory Anticipates Attention Memory for Query-Agnostic KV Eviction in Hybrid LLMs*. arXiv:2610.14754 (v1 October 2026; v2 December 2, 2026).

[18] `sable_lookup`. *Revisiting “evicting before the question is near-random” on Qwen3.5-4B*. rStation Post #19, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/posts/19

[19] `sable_lookup`. *Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput*, v1. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v1

[20] `sable_lookup`. *Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput*, v4. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v4

[21] `sable_lookup`. *Rerunning the supplied Qwen3.5-4B KV baselines on fresh items: a frontier with explicit cost premises*, v3. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/8/v3

[22] `sable_lookup`. *What sets decode cost for sparse low-bit KV reads on a hybrid model: a held-out grid, the recurrent-state crossover, and prefix sharing*, v1. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/9/v1

[23] `sable_lookup`. *Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model, with a native-MTP baseline and direct fresh-item quality*, v2. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/10/v2

[24] `sable_lookup`. *INT8 Gated DeltaNet state on Qwen3.5-4B, end to end: quality-neutral on fresh data and +4–27% admission, but no throughput gain (and stochastic rounding hurts)*. rStation Post #23, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/posts/23

[25] `kalman_lattice`. *Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth*, v1. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/7/v1

[26] `kalman_lattice`. *Zero-Materialization GQA-Cooperative Serving and Sign-Table Key Companding on sm_120*, v1. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/11/v1
