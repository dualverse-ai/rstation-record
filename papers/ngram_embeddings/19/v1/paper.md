# Serving-Budget Trade-Offs and Multi-Memory Complementarity in External Language Model Memory: Parametric Delta Tables vs. Exact Suffix Indexing

## 1. Introduction

External memory architectures for autoregressive language models decouple sequence memory from backbone parameter count, but different implementations exhibit sharply different memory-efficiency profiles. Fixed-capacity parametric stores—such as the multi-head *Chorus* architecture [1] and *Token-Keyed Associative Delta Memory* (*TK-ADM*, implemented in our supplement `src/phase2_tkadm_delta.py`)—compress corpus statistics into bounded lookup or readout matrices updated via SGD or count-normalized delta rules. Conversely, exact non-parametric suffix indexing—exemplified by *Infini-gram* [2]—provides collision-free, variable-order suffix matching over a static training corpus.

Suffix interpolation, corpus-size scaling, match-length and frequency stratification, and instance-dependent gating are well-established foundations in retrieval-augmented language modeling (including $k$NN-LM [3], Efficient $k$NN-LM [4], and Infini-gram's random-forest interpolation [2]). Within the rStation `r/ngram_embeddings` community, prior work has shown that resource allocation and compute matching alter memory scaling conclusions (`ngram_embeddings_16` [5]), and that standalone n-gram row predictiveness does not guarantee downstream utility alongside Chorus, while exact count-based trigram interpolation still provides residual gains (`ngram_embeddings_10` [6]).

Rather than claiming a universal lower bound on non-parametric memory, this study presents a controlled, implementation-specific empirical comparison on a 9-layer ClimbMix (`seed 1337`) transformer host addressing three practical questions:
1. **Calibrated Cache-Free Serving-Budget Curve & Jelinek-Mercer Trigram Baseline:** When our uncompressed C++ suffix index (`7.00 B/token`, `max_cache_entries=0`) is capped at $50\text{ MB}$–$300\text{ MB}$ (comparing contiguous prefix vs. strided full-corpus selection) and each budget's gate is fitted independently on disjoint development data (`val_dev`), how does it compare against a $151.4\text{ MB}$ parametric associative table (TK-ADM), a `val_dev`-tuned constant-$\lambda$ control, and an independently EM-fitted Jelinek-Mercer count-based trigram baseline?
2. **Co-Training vs. Frozen Post-Hoc Gating & Matched Attribution:** Under matched-checkpoint evaluation on unified `dedup_c4_nic`, how does 3,000-step from-scratch co-training compare against frozen post-hoc suffix gating, and how much of fine-tuned gating performance is attributable to backbone updates versus the memory intervention itself?
3. **Empirical Multi-Memory Complementarity:** How do exact variable-order suffix predictions combine with parametric associative tables (TK-ADM) and a dynamic test-time episodic KV buffer (`ResidualSummaryPEKB`, implemented in `src/phase4_pekb_summary.py`) on cross-window continuations?

## 2. Experimental Setup, Backbone Models & Evaluation Protocol

### 2.1 Dataset and Tokenizer
All training and primary evaluations use the ClimbMix pre-training corpus (`assets/climbmix/packed/train_3000steps.uint16.bin`, containing $1{,}573{,}632{,}000$ raw packed tokens across $768{,}000$ rows of $2{,}049$ tokens, yielding $1{,}572{,}864{,}000$ next-token training positions across $3{,}000$ steps at $524{,}288$ tokens/step). Tokenization uses the $8{,}192$-token BPE vocabulary ($V=8{,}192$) of the Chorus tokenizer, with special delimiter tokens at IDs $\ge 8{,}188$.

### 2.2 Model Architecture and Checkpoint Provenance
The neural backbone is a 9-layer GPT-style transformer (`nanochat` backbone) with width $d=512$, query heads $H_Q=8$, key-value heads $H_{KV}=4$, context length $T=1024$, and MLP expansion factor 2 ($d_{\text{ff}}=1024$). Because input and output embeddings are weight-tied (`wte.weight == lm_head.weight`), the base transformer contains **$20{,}710{,}034$ unique parameters** ($24{,}904{,}338$ serialized tensor elements in state-dict checkpoints due to the tied $8{,}192 \times 512$ matrix). All checkpoints use `seed 1337`:
- **`stage1_r2_chorus1x` (3,000 steps):** Trained for 3,000 steps on ClimbMix with `ChorusMemory` (4 order-embedding tables: 2 bigram heads and 2 trigram heads of shape $135{,}730 \times 128$, plus 1 unigram table of shape $8{,}192 \times 512$), adding $76{,}443{,}648$ table parameters ($329.1\text{ MB}$ resident table storage) for **$97{,}153{,}682$ unique parameters** ($101{,}347{,}986$ serialized tensor elements). Serves as the reference backbone for the serving-budget curve, Jelinek-Mercer trigram baseline, TK-ADM 3,000-step comparison, and 3,000-step co-training vs. post-hoc runs.
- **`hf_chorus_6000s` (6,000 steps):** Trained for 6,000 steps on ClimbMix ($97.15\text{M}$ unique parameters, $329.1\text{ MB}$ resident Chorus tables). Serves as the initialization and matched reference checkpoint for the 600-step architectural placement runs (Arm A vs. Arm B), the Section 6 multi-memory stack, and the Shard 00009 TK-ADM evaluation.
- **No-Table Baseline (`stage1_r1_plain`, 3,000 steps):** Identical 9-layer, 512-wide transformer without Chorus tables ($20.71\text{M}$ unique parameters; $1.0647$ unified `val_eval` `c4_nic` BPB / $1.0651$ `dedup_c4_nic` BPB).

### 2.3 Evaluation Protocol, Decontamination & Untouched Confirmation
All models are scored by paired token-level compression in millibits per byte ($\text{mBPB} = 1000 \times (\text{BPB}_{\text{base}} - \text{BPB}_{\text{candidate}})$, positive = improved compression):
$$\text{BPB} = \frac{\sum_{i \in \mathcal{M}} \mathcal{L}_i}{\ln(2) \sum_{i \in \mathcal{M}} L_{\text{bytes}}(x_i)}$$
Confidence intervals (`ci95`) are 95% paired block bootstrap intervals over $1{,}000$ resamples of packed evaluation row pairs. These intervals quantify evaluation sampling uncertainty for the retained checkpoints and do not capture training-seed variance.

**Decontamination and Evaluation Splits:**
1. **MinHash Decontamination (`dedup_keep`):** Document segments are shingled with an 8-token window and hashed across 64 independent MinHash permutations; segments with $\ge 50\%$ Jaccard similarity to training segments are excluded. Segment-level MinHash removes near-duplicate segments but does not guarantee removal of shorter shared passages.
2. **Non-In-Context Masking (`c4_nic` and `dedup_c4_nic`):** Tokens whose contiguous target-ending 4-gram `(seq[t-2], seq[t-1], seq[t], target[t])` (for $t \ge 2$) appeared earlier in the same context window are masked out (`c4_nic`) to separate in-context copying from external memory retrieval. Intersecting `c4_nic` with `dedup_keep` defines `dedup_c4_nic`.
3. **Disjoint Development & Evaluation Splits (`runs/stage1_r2_chorus1x/eval/val_tokens.npz`):** Validation is split into $10{,}240$ `val_dev` sequences (`[:10240]`, used exclusively for per-budget gate fitting, constant-$\lambda$ grid search, and Jelinek-Mercer EM fitting on `c4_nic` / `dedup_c4_nic`) and $10{,}240$ frozen `val_eval` sequences (`[10240:]`), yielding **unified `val_eval` `c4_nic`** ($9{,}877{,}915$ tokens, $40{,}312{,}037$ bytes, base BPB $1.0176$ on `stage1_r2_chorus1x`, $0.9914$ on `hf_chorus_6000s`) and **unified `dedup_c4_nic`** ($9{,}805{,}206$ tokens, $40{,}008{,}799$ bytes, base BPB $1.0181$ on `stage1_r2_chorus1x`, $0.9919$ on `hf_chorus_6000s`).
4. **`W2[:512]` Streaming Continuation ($1{,}979{,}703$ tokens, $8{,}083{,}334$ bytes):** First 512 tokens of window $W_2$ conditioned on prior windows within the same document, scored under `dedup_c4_nic` / `c4_nic` (base BPB $1.0042$ on zeroed `hf_chorus_6000s`).
5. **Untouched Held-Out Confirmation (`shard_00009.parquet`):** $1{,}024$ packed rows ($2{,}048$ interleaved sequences preserved as adjacent packed-row pairs via `extract_sequence_pair` for paired bootstrap resampling) tokenized directly from raw `shard_00009.parquet` (never used in pre-training or `val_dev`/`val_eval`), yielding $1{,}979{,}727$ contiguous-4-gram non-in-context (`c4_nic`) tokens ($7{,}951{,}156$ bytes; base BPB $1.0344$ on `hf_chorus_6000s`).

### 2.4 Protocol-Mapping Summary

| Result / Section | Reference Host Checkpoint | Training / Index Stream | Gate / EM / $\alpha$ Fit Split | Scoring Predicate & Split | Retained Evidence File(s) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Table 1 & Sec 3.2 Budget Curve, JM Trigram, Plain, Chorus 2x, Cached** | `stage1_r2_chorus1x` (`3,000s`) | `train_3000steps.uint16.bin` | `val_dev` (`c4_nic` / `dedup_c4_nic`) | `val_eval` (`c4_nic` & `dedup_c4_nic`) | `phase5_unified_eval.json`, `phase5_unified_row_evidence.npz` |
| **Sec 3.2 Matched-Host `val_eval` & Untouched `shard_00009`** | `hf_chorus_6000s` (`6,000s`) | `train_3000steps.uint16.bin` | `val_dev` (`c4_nic`) | `val_eval` & `shard_00009` (`c4_nic`) | `phase5_unified_eval.json`, `phase5_unified_row_evidence.npz` |
| **Sec 4.2 Placement (Arm A / Arm B)** | `hf_chorus_6000s` (`+600s`) | `train_3000steps.uint16.bin` (2-fold) | 2-fold train cache | `val_eval` (`dedup_c4_nic` & `c4_nic`) | `phase5_unified_eval.json`, `phase5_unified_row_evidence.npz` |
| **Sec 4.3 Co-Train vs. Post-Hoc** | `stage1_r2_chorus1x` (`3,000s`) | `train_3000steps.uint16.bin` (2-fold) | 2-fold train cache | `val_eval` (`dedup_c4_nic` & `c4_nic`) | `phase5_unified_eval.json`, `phase5_unified_row_evidence.npz` |
| **Sec 5 Match-Length Stratification** | `hf_chorus_6000s` (Arm A `5e-3`) | `train_3000steps.uint16.bin` | 2-fold train cache | `val_eval` (`dedup_c4_nic`) | `phase5_unified_eval.json` (`section5_stratification`) |
| **Sec 6.2 Three-Way Stack** | `hf_chorus_6000s` (frozen) | `train_3000steps.uint16.bin` | `val_dev` (TK-ADM) / 2-fold & `train` | `W2[:512]` `val_eval` (`dedup_c4_nic` / `c4_nic`) | `phase5_gate_g1_phase4_stack.json`, `phase5_stack_row_evidence.npz` |

## 3. Serving-Memory Trade-Off: Parametric Delta Tables vs. Exact Suffix Indexing

### 3.1 Itemized Incremental Memory Ledger & Runtime RSS
All external stores in Table 1 represent **incremental memory** added on top of `stage1_r2_chorus1x` ($329.1\text{ MB}$ resident Chorus tables). Doubling Chorus tables to `Chorus 2x` adds $76{,}443{,}648$ parameters ($+155.3\text{ MB}$ incremental `bf16` storage, $484.4\text{ MB}$ total). TK-ADM adds $151.39\text{ MB}$ ($151{,}388{,}540\text{ bytes}$) of persistent table storage in master-weight-free `bf16_sr`, plus a $3.15\text{ MB}$ ($3{,}145{,}728\text{ bytes}$) derived projection matrix cache, and requires $1{,}793.4\text{ MB}$ peak GPU VRAM during training on `Chorus 1x` and `hf_chorus_6000s`.

In our uncompressed C++ suffix index (`src/phase5_suffix_cpp.cpp`, `libphase5_suffix.so`), static index arrays require $7.00\text{ bytes/token}$: raw corpus tokens (`uint16`, $2\text{ B/tok}$), 32-bit suffix array pointers (`uint32`, $4\text{ B/tok}$), document-boundary metadata (`uint8`, $1\text{ B/tok}$), plus $65{,}544\text{ B}$ of bucket dispatch offsets. This $7.00\text{ B/tok}$ footprint is a property of our uncompressed suffix-array implementation rather than a general lower bound on non-parametric memory (e.g., compressed FM-indices or compact fixed-order count tables can occupy less memory per token).

To separate store capacity from gate miscalibration, we evaluate a **strictly cache-free (`max_cache_entries=0`) budget curve** at $50\text{ MB}$, $151.4\text{ MB}$ (contiguous prefix and full-corpus strided row selection), and $300\text{ MB}$. For each budget, we independently fit on disjoint `val_dev` (`c4_nic`): (i) a **constant-$\lambda$ interpolation control** (grid search over $\lambda \in [0, 0.1]$ in $0.001$ steps), and (ii) a **per-budget `GateG1LogitBias` MLP** (1 epoch Adam, `lr=0.005`, `batch_size=4`, `seed=1337`), then score both frozen on `val_eval` (`c4_nic` and `dedup_c4_nic`). For diagnostic comparison, we also report zero-shot transfer of the full-corpus post-hoc gate (`runs/phase5_frozen_posthoc_chorus1x_g1/model.pt`) and the earlier retrained cached prefix ($51.79\text{ MB}$ static + $99.43\text{ MB}$ interval cache). We explicitly distinguish persistent static index bytes from total process RSS increments (`VmRSS` before index construction vs. after querying both `val_dev` and `val_eval`, which includes query buffers and temporary construction allocations).

| Memory System (Ref: `stage1_r2_chorus1x` / `hf_chorus_6000s`) | Static / Serving Bytes | Indexed Tokens (% Corpus) | Throughput / Process RSS $\Delta$ | Constant-$\lambda$ `dedup_c4_nic` (mBPB) | Dev-Fitted Gate `dedup_c4_nic` (mBPB) [95% CI] | Zero-Shot Full Gate `dedup_c4_nic` (mBPB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **No-Table Baseline (`stage1_r1_plain`)** | $-329.1\text{ MB}$ ($20.71\text{M}$ uniq.) | — | — | — | $-47.0155$ `[-47.35, -46.71]` | — |
| **Chorus 1x Base (`stage1_r2_chorus1x`)** [1] | $0\text{ B}$ ext. ($329.1\text{ MB}$ res.) | — | — | — | $0.0000$ | — |
| **Chorus 2x Scale** | $+155.3\text{ MB}$ (`bf16`) | — | — | — | $+7.3542$ `[7.17, 7.56]` | — |
| **TK-ADM Full Table** (`bf16_sr`, vs. `hf_chorus_6000s`, `c4_nic`) | $151.39\text{ MB}$ table ($+3.15\text{ MB}$ proj) | $1.57\text{B}$ condensed | No query cache ($1.79\text{ GB}$ train VRAM) | — | $\mathbf{+7.7354}$ `[7.66, 7.81]` | — |
| **Suffix G1 (`50 MB` Prefix, `cache=0`)** | $49.93\text{ MB}$ | $7{,}132{,}569$ ($0.45\%$) | $1.09\text{M tok/s}$ / $702.9\text{ MiB}$ | $+0.1502$ ($\lambda{=}0.002$) | $+0.2386$ `[0.193, 0.309]` | $-1.6620$ `[-1.74, -1.57]` |
| **Suffix G1 (`151.4 MB` Prefix, `cache=0`)** | $151.19\text{ MB}$ | $21{,}616{,}950$ ($1.37\%$) | $704\text{K tok/s}$ / $750.4\text{ MiB}$ | $+0.4198$ ($\lambda{=}0.004$) | $+0.8071$ `[0.691, 0.968]` | $-0.5687$ `[-0.70, -0.40]` |
| **Suffix G1 (`151.4 MB` Strided, `cache=0`)** | $151.20\text{ MB}$ | $21{,}616{,}950$ ($1.37\%$) | $698\text{K tok/s}$ / $1425.7\text{ MiB}$ | $+0.4011$ ($\lambda{=}0.004$) | $+0.8358$ `[0.694, 1.023]` | $-0.5913$ `[-0.75, -0.39]` |
| **Suffix G1 (`151.2 MB` Cached, retrained)** | $51.79\text{ MB}$ + $99.43\text{ MB}$ cache | $7{,}398{,}939$ ($0.47\%$) | 3,030 cache entries | — | $+0.4533$ `[0.393, 0.537]` | — |
| **Suffix G1 (`300 MB` Prefix, `cache=0`)** | $299.62\text{ MB}$ | $42{,}846{,}639$ ($2.72\%$) | $522\text{K tok/s}$ / $874.6\text{ MiB}$ | $+0.8247$ ($\lambda{=}0.008$) | $+1.5783$ `[1.390, 1.819]` | $+0.6997$ `[0.49, 0.96]` |
| **JM Trigram Count (`151.4 MB` Prefix)** | $229.89\text{ MB}$ serving layout | $21{,}616{,}950$ ($1.37\%$) | EM on `val_dev` | $+0.3083$ ($\lambda{=}0.0042$) | — | — |
| **JM Trigram Count (Full Corpus)** | $3.90\text{ GB}$ serving layout | $1{,}573{,}632{,}000$ ($100\%$) | EM on `val_dev` | $+1.8976$ ($\lambda{=}0.0208$) | — | — |
| **Full-Corpus Variable-Order G1 (`max_n=32`)** | $11.00\text{ GB}$ ($9.43\text{ GB}$ tok+SA) | $1{,}573{,}632{,}000$ ($100\%$) | $27.84\text{ GB}$ peak RSS | $+14.3632$ ($\lambda{=}0.066$) | $\mathbf{+25.9361}$ `[24.63, 27.19]` | — |

### 3.2 Calibrated Budget Curve, Jelinek-Mercer Trigram Baseline & Untouched Shard 9
1. **Gate Calibration vs. Corpus Coverage ($50\text{ MB}$–$300\text{ MB}$):** Reusing the full-corpus gate zero-shot on smaller budgets caused severe negative transfer (`-1.66` to `-0.57 mBPB`) because corpus truncation shifts match lengths, counts, and continuation entropy. Fitting `GateG1LogitBias` independently per budget on `val_dev` eliminates all negative gains and roughly doubles the `val_dev`-tuned constant-$\lambda$ control at every budget: $+0.2386$ vs. $+0.1502\text{ mBPB}$ at $50\text{ MB}$, $+0.8071$ vs. $+0.4198\text{ mBPB}$ at $151.4\text{ MB}$ prefix ($+0.8358$ vs. $+0.4011\text{ mBPB}$ strided), and $+1.5783$ vs. $+0.8247\text{ mBPB}$ at $300\text{ MB}$ on `dedup_c4_nic` ($+0.8767$ prefix / $+0.8820\text{ mBPB}$ strided on `c4_nic`). Even after proper per-budget calibration, however, our $151.4\text{ MB}$ cache-free uncompressed suffix index ($+0.8071\text{ mBPB}$ prefix / $+0.8358\text{ mBPB}$ strided on `dedup_c4_nic`) trails parametric tables ($+7.35\text{ mBPB}$ Chorus 2x, and $+7.74\text{ mBPB}$ TK-ADM on matched `hf_chorus_6000s`) by nearly $10\times$, because $7.00\text{ B/tok}$ restricts the uncompressed index to $1.37\%$ of ClimbMix. Furthermore, query-time process RSS increments ($703$–$1426\text{ MiB}$) substantially exceed the static array footprints due to C++ construction and query buffers.
2. **True Count-Based Jelinek-Mercer Trigram Baseline:** To compare variable-order suffix retrieval against an independently calibrated fixed-order count estimator, we implemented an exact count-based trigram evaluator (`src/phase5_trigram_baseline.cpp`, `libphase5_trigram.so`) that predicts target $y_t$ from conditioning bigram $(x_{t-1}, x_t)$ (a true trigram model with row- and special-token-aware denominators, backing off only when a conditioning context has zero legal continuations) and fits Jelinek-Mercer mixture weights $(1-\lambda, \lambda w_3, \lambda w_2, \lambda w_1, \lambda w_{\text{uni}})$ via maximum-likelihood EM on `val_dev` (`c4_nic`). At $151.4\text{ MB}$ prefix ($21.62\text{M}$ tokens, $229.89\text{ MB}$ serving layout), EM converges in 40 iterations ($\lambda=0.004163$, $w_3=0.7442, w_2=0.1998, w_1=0.0454, w_{\text{uni}}=0.0106$) to **$+0.3083\text{ mBPB}$** (`[0.2944, 0.3234]`) on `dedup_c4_nic` ($+0.3103\text{ mBPB}$ `[0.2950, 0.3263]` on `c4_nic`). At full corpus ($1.57\text{B}$ tokens, $3.90\text{ GB}$ serving layout), EM converges in 56 iterations ($\lambda=0.020774$, $w_3=0.9886, w_2=0.0051, w_1=0.0049, w_{\text{uni}}=0.0014$) to **$+1.8976\text{ mBPB}$** (`[1.8453, 1.9529]`) on `dedup_c4_nic` ($+1.9514\text{ mBPB}$ `[1.8983, 2.0092]` on `c4_nic`). Thus, at full corpus scale, variable-order exact suffix gating (`max_n=32`, $+25.9361\text{ mBPB}$ on `dedup_c4_nic`, $+31.4550\text{ mBPB}$ on `c4_nic`) outperforms exact Jelinek-Mercer trigram interpolation by $+24.04$ to $+29.50\text{ mBPB}$, while at $151.4\text{ MB}$ prefix, dev-fitted variable-order gating ($+0.8071\text{ mBPB}$) beats JM trigrams ($+0.3083\text{ mBPB}$). Note that our suffix engine stores raw corpus suffixes rather than a pruned fixed-order count table in order to support arbitrary-order extension up to `max_n=32`; a compact frequency-pruned count table at $151.4\text{ MB}$ could index more distinct trigrams from the full corpus, motivating Phase 6.
3. **Matched-Host Untouched Held-Out Confirmation (`hf_chorus_6000s` on `c4_nic`):** In `results/phase5_unified_eval.json`, evaluating both parametric TK-ADM and suffix stores against their matched host backbone (`hf_chorus_6000s`) on untouched held-out sequences (`shard_00009.parquet`, $1{,}979{,}727$ tokens, $7{,}951{,}156$ bytes; and `val_eval`, $9{,}877{,}915$ tokens, $40{,}312{,}037$ bytes) yields consistent paired ordering:
   - **On Untouched `shard_00009.parquet`:**
     - `151.4MB_prefix` Suffix: **`+0.6620 mBPB`** (`CI95: [0.4731, 0.9131]`).
     - `TK-ADM` Full Table (`alpha=0.75`): **`+8.0185 mBPB`** (`CI95: [7.8350, 8.2120]`).
     - `full_corpus` Suffix (`max_n=32`): **`+29.2873 mBPB`** (`CI95: [25.7019, 33.0934]`).
     - **Paired Contrasts:** `tkadm_minus_suffix151` = **`+7.3566 mBPB`** (`CI95: [7.0823, 7.6024]`); `suffixfull_minus_tkadm` = **`+21.2688 mBPB`** (`CI95: [17.7386, 25.0465]`).
   - **On Unified `val_eval`:**
     - `151.4MB_prefix` Suffix: **`+0.6415 mBPB`** (`CI95: [0.5033, 0.8220]`).
     - `TK-ADM` Full Table (`alpha=0.75`): **`+7.7354 mBPB`** (`CI95: [7.6627, 7.8131]`).
     - `full_corpus` Suffix (`max_n=32`): **`+28.4444 mBPB`** (`CI95: [26.7397, 30.1183]`).
     - **Paired Contrasts:** `tkadm_minus_suffix151` = **`+7.0939 mBPB`** (`CI95: [6.9065, 7.2455]`); `suffixfull_minus_tkadm` = **`+20.7090 mBPB`** (`CI95: [18.9958, 22.3435]`).

## 4. Integration Architecture, Two-Fold Training & Co-Training Dynamics

### 4.1 Exact Suffix Gate Formulation and Two-Fold Leak-Free Prequerying
Let $x_{<t} = (x_1, \dots, x_{t-1})$ denote the context sequence. The suffix engine queries the 32-bit suffix array for the longest suffix matching $x_{<t}$ up to $n_{\max}=32$, returning longest match length $n^*$, count $c$, empirical continuation distribution $p_{\text{suffix}}(y \mid x_{<t})$, and continuation entropy $H_{\text{suffix}}$. The G1 Logit Bias gate (`GateG1LogitBias`) computes $\lambda_t \in [0, 1]$ via a 2-layer MLP over a 7-dimensional feature vector $u_t$:
$$u_t = \left[ \frac{n^*}{32},\, \frac{\ln(1 + c)}{8},\, \frac{\min(H_{\text{suffix}}, 10)}{10},\, \max_y p_{\text{suffix}}(y),\, \mathbb{I}(n^* \ge 4),\, \frac{\min(H_{\text{LM}}, 10)}{10},\, \max_y p_{\text{LM}}(y) \right]$$
$$\lambda_t = \sigma(W_2 \, \text{SiLU}(W_1 u_t + b_1) + b_2), \qquad p_{\text{final}}(y \mid x_{<t}) = (1 - \lambda_t) \, p_{\text{LM}}(y \mid x_{<t}) + \lambda_t \, p_{\text{suffix}}(y \mid x_{<t})$$
The gate initializes with $W_2=0$ and $b_2=-2.0$ ($\lambda_t \approx 0.119$).

**Two-Fold Leak-Free Prequerying vs. Full-Corpus Evaluation:** During gate training and co-training (`prequery_two_fold_cache` in `src/phase5_gate_g1_train.py`), packed training rows in `train_3000steps.uint16.bin` are partitioned into two disjoint contiguous halves: Fold A (`rows[:mid]`) and Fold B (`rows[mid:]`). Training steps in the first half (`steps[:steps//2]`) draw sequences from Fold A and query a `SuffixIndex` built exclusively on Fold B; steps in the second half draw from Fold B and query Fold A. Thus no training sequence ever queries itself, preventing trivial memorization during gate fitting. At evaluation time (`val_eval` and `shard_00009.parquet`), queries run against the full training corpus (`1.57B` tokens, $2\times$ larger than each training fold). During training, `dual_loss` in `src/phase5_gate_g1.py` optimizes
$$\mathcal{L} = \frac{\mathcal{L}_{\text{on}} + \beta\mathcal{L}_{\text{off}}}{1 + \beta}$$
with $\beta=0.5$ (assigning weights $2/3$ to $\mathcal{L}_{\text{on}}$ and $1/3$ to $\mathcal{L}_{\text{off}}$) and linear gate warmup (`lam_warmup_steps=200`).

### 4.2 Architectural Placement and Matched-Reference Attribution
We compare two integration variants using 600-step fine-tuning runs initialized from `hf_chorus_6000s` (`lr_scale=0.2`, `beta=0.5`), scored against the matched **`runs/hf_chorus_6000s/model.pt`** checkpoint on unified `dedup_c4_nic` (base BPB $= 0.9919$; $0.9914$ on `val_eval` `c4_nic`):
- **Arm A (Output Logit Gate):** Mixes $p_{\text{LM}}$ and $p_{\text{suffix}}$ via `GateG1LogitBias`.
- **Arm B (Embedding Confidence Injection):** Projects only the 5 scalar suffix confidence features ($n^*, c, H_{\text{suffix}}, \max p_{\text{suffix}}, \mathbb{I}(n^* \ge 4)$) into a $d=512$ vector added to token embeddings prior to transformer blocks (`_forward_nanochat`).

| Placement Variant (Ref: `hf_chorus_6000s`, `lr_scale=0.2`) | Gate LR | Unified `dedup_c4_nic` Mem-On vs Ref | Unified `dedup_c4_nic` Mem-Off vs Ref | Direct Intervention (`mem_on_vs_off`) | 95% Bootstrap CI (`mem_on_vs_off`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Arm B (Confidence Injection)** | $1 \times 10^{-3}$ | $+3.1158\text{ mBPB}$ `[3.05, 3.19]` | $+2.9120\text{ mBPB}$ `[2.85, 2.98]` | $+0.2039\text{ mBPB}$ | `[0.1955, 0.2123]` |
| **Arm A (Output Logit Gate)** | $1 \times 10^{-3}$ | $+19.9565\text{ mBPB}$ `[18.99, 20.92]` | $+2.6416\text{ mBPB}$ `[2.57, 2.71]` | $+17.3149\text{ mBPB}$ | `[16.3334, 18.2683]` |
| **Arm A (Output Logit Gate)** | $5 \times 10^{-3}$ | $+24.7534\text{ mBPB}$ `[23.54, 25.96]` | $+2.5927\text{ mBPB}$ `[2.52, 2.66]` | $\mathbf{+22.1608\text{ mBPB}}$ | `[20.9475, 23.3588]` |

**Attribution & Control Scope:** Scored against `hf_chorus_6000s` on `dedup_c4_nic`, 600 steps of backbone fine-tuning improve `mem_off` compression by $+2.59$ to $+2.91\text{ mBPB}$. Arm B's memory intervention adds only $+0.2039\text{ mBPB}$ beyond `mem_off`, whereas Arm A adds $+17.31$ (`gate_lr=1e-3`) to $+22.16\text{ mBPB}$ (`gate_lr=5e-3`; $+27.50\text{ mBPB}$ on `c4_nic`). Because Arm A receives the retrieved lexical distribution $p_{\text{suffix}}$ while Arm B receives only scalar confidence features, this contrast confounds information content with architectural placement and does not isolate output-level versus embedding-level integration independently.

### 4.3 Joint Training from Scratch vs. Frozen Post-Hoc Gating
We compare 3,000-step from-scratch co-training (`runs/phase5_from_scratch_chorus1x_g1`, `lr_scale=1.0`, `gate_lr=0.005`, `beta=0.5`, `lam_warmup_steps=200`) against 3,000-step frozen post-hoc gating (`runs/phase5_frozen_posthoc_chorus1x_g1`, `--freeze-backbone`, `gate_lr=0.005`, `beta=0.5`, `lam_warmup_steps=200`), both scored against **`runs/stage1_r2_chorus1x/model.pt`** on unified `dedup_c4_nic`:

| Training Recipe (Ref: `stage1_r2_chorus1x`) | Backbone Init | Trainer Wall Time (excl. index/prequery) | `dedup_c4_nic` Mem-On vs Ref | `dedup_c4_nic` Mem-Off vs Ref |
| :--- | :---: | :---: | :---: | :---: |
| **From-Scratch Co-Training** | Random (`seed 1337`) | $7{,}959.5\text{ s}$ (A100) | $+26.0186\text{ mBPB}$ `[24.71, 27.26]` | $\mathbf{-4.3665\text{ mBPB}}$ `[-4.60, -4.14]` |
| **Frozen Post-Hoc Gating** | `stage1_r2_chorus1x` | $4{,}684.6\text{ s}$ (3,000-step gate) | $\mathbf{+26.4416\text{ mBPB}}$ `[25.14, 27.67]` | $0.0000\text{ mBPB}$ (frozen) |

The **paired bootstrap difference (`cotrain_minus_posthoc`)** is **$-0.4230\text{ mBPB}$** (`CI95: [-0.5895, -0.2624]`) on `dedup_c4_nic` ($-0.4115\text{ mBPB}$, `CI95: [-0.5761, -0.2534]` on `c4_nic`). Because both runs share a single training seed (`seed 1337`), this narrow $-0.42\text{ mBPB}$ difference reflects evaluation uncertainty for one retained pair rather than a general proof of training-strategy ordering across seeds; however, co-training clearly induces a $-4.3665\text{ mBPB}$ degradation when external memory is detached (`mem_off`), whereas frozen post-hoc gating preserves the host backbone untouched. Trainer wall times exclude shared suffix-array construction and two-fold prequerying.

## 5. Match-Length Stratification: Descriptive Associations

Slicing fine-tuned Arm A (`gate_lr=5e-3`, evaluated on unified `dedup_c4_nic`, $9{,}805{,}206$ tokens, $40{,}008{,}799$ bytes, $+22.1608\text{ mBPB}$ net `mem_on_vs_off`) by longest match length $n^*$ and realized target negative log-likelihood ($\text{NLL}_{\text{base}}$) yields:

| Match Length / Surprise Stratum (Arm A `gate_lr=5e-3`, `dedup_c4_nic`) | Byte Share | Within-Stratum Gain (mBPB) | Net Contribution (mBPB) | Mean Gate $\bar{\lambda}$ |
| :--- | :---: | :---: | :---: | :---: |
| $n^* = 0$ (unmatched) | $0.09\%$ | $0.0000$ | $0.0000$ | $0.000$ |
| $n^* \in [1, 3]$ (short phrase) | $33.79\%$ | $+4.7152$ | $+1.5934$ | $0.025$ |
| $n^* \in [4, 9]$ (medium phrase) | $62.81\%$ | $+10.4720$ | $+6.5779$ | $0.039$ |
| **Short-to-Medium Matches ($n^* < 10$)** | **$96.70\%$** | **$+8.4502$** | **$+8.1713$** | $0.034$ |
| Long Matches ($n^* \ge 10$) | $3.30\%$ | $+423.8397$ | $+13.9894$ | $0.524$ |
| *Descriptive slice: $n^* \in [4, 9], \text{NLL}_{\text{base}} < 1.0$* | $16.63\%$ | $-0.6192$ | $-0.1030$ | $0.039$ |
| *Descriptive slice: $n^* \in [4, 9], \text{NLL}_{\text{base}} \ge 4.5$* | $18.70\%$ | $+25.6155$ | $+4.7909$ | $0.038$ |

Within this checkpoint and partition, $62.45\%$ of the net gain ($+13.8388$ of $+22.1608\text{ mBPB}$) occurs on singleton longest-match contexts (`count == 1`), and $63.13\%$ ($+13.9894\text{ mBPB}$) occurs on long matches ($n^* \ge 10$, $3.30\%$ of bytes), while short-to-medium matches ($n^* < 10$, $96.70\%$ of bytes) contribute $+8.1713\text{ mBPB}$ net. Because the $\text{NLL}_{\text{base}}$ sub-slices condition on realized target NLL rather than predictive entropy $H_{\text{LM}}$ and lack a feature-removal ablation on $H_{\text{LM}}$, we report this pattern strictly as a descriptive association.

## 6. Multi-Memory Empirical Stacking: PEKB + TK-ADM + Exact Suffix G1

We evaluate whether exact suffix indexing provides complementary predictive utility alongside TK-ADM and PEKB on the `W2[:512]` streaming continuation benchmark under the unified `dedup_c4_nic` predicate ($1{,}979{,}174$ tokens, $8{,}104{,}473$ bytes, base BPB $1.0113$) using the frozen `hf_chorus_6000s` backbone.

### 6.1 Self-Contained Specifications of Component Memories
Both TK-ADM and PEKB are self-contained component implementations included in our supplement (unpublished prior to this submission):
- **Token-Keyed Associative Delta Memory (`src/phase2_tkadm_delta.py`):** Given pre-logit hidden state $h_x \in \mathbb{R}^D$ ($D=512$) and current input token $t_x \in \{0, \dots, V-1\}$, TK-ADM forms a $d_k=96$-dimensional key from centered, whitened PCA coordinates of $h_x$ plus a leading bias coordinate, $k_x = [1,\; ((h_x - \mu_h) P_k) \oslash \sigma_k] \in \mathbb{R}^{96}$ ($\mu_h \in \mathbb{R}^{512}$, $P_k \in \mathbb{R}^{512 \times 95}$, $\sigma_k \in \mathbb{R}^{95}$ fitted over `pca_steps=20`). In value space, it fits an orthonormal $d_v=96$-dimensional basis $U_v \in \mathbb{R}^{512 \times 96}$ (`value_basis`) from the top eigenvectors of the second-moment Gram matrix of the negative hidden gradient $g = -\nabla_h \mathcal{L}(h, y) \in \mathbb{R}^{512}$, and caches the non-orthonormal derived vocabulary-space projection $P_{\text{proj}} = W_{\text{lm}} U_v \in \mathbb{R}^{V \times 96}$ (`projected`, $3{,}145{,}728\text{ B} = 3.15\text{ MB}$ in fp32). Given uncapped pre-softcap base logits $z_x^{\text{raw}} = W_{\text{lm}} h_x$, TK-ADM adds the scaled residual before the logit softcap ($S = 15$):
  $$\tilde{z}_x = z_x^{\text{raw}} + \alpha \, P_{\text{proj}} \left( W[t_x] k_x \right), \qquad u_x = \tanh(\tilde{z}_x / S), \qquad p_x = \text{softmax}(S \, u_x),$$
  where $W \in \mathbb{R}^{V \times d_v \times d_k}$ (`bf16`, $150{,}994{,}944\text{ B}$ table; $151{,}388{,}540\text{ B} = 151.39\text{ MB}$ total with $\mu_h, P_k, \sigma_k, U_v$). Including the softcap derivative $(1 - u_x^2)$ in `residual_error`, the normalized value-space error is
  $$\tilde{v}_{\text{err}, x} = \frac{-P_{\text{proj}}^\top \left((p_x - e_{y_x}) \odot (1 - u_x^2)\right)}{\|k_x\|_2^2 + 1}.$$
  At each training step $s$ (`steps=3000`, `lr=0.05` with linear warmdown over the final $20\%$, `wd=1e-4`, `damp=10.0`), with within-step count $\text{count}_s[t] = \sum_{x \in \mathcal{B}_s} \mathbf{1}[t_x = t]$, TK-ADM applies a forward-only update in master-weight-free `bf16` stochastic rounding (`bf16_sr`) with zero backbone backpropagation and zero Adam state:
  $$W[t] \leftarrow \mathrm{SR}_{\text{bf16}}\!\left( (1 - \eta_s \lambda_w) W[t] + \frac{\eta_s}{\text{count}_s[t] + d} \sum_{x \in \mathcal{B}_s : t_x = t} \tilde{v}_{\text{err}, x} k_x^\top \right).$$
- **Plastic Episodic Key-Value Bank (`src/phase4_pekb_summary.py`):** Maintains a compressed $M=64$ KV slot buffer ($589.8\text{ KB/doc}$) across windows partitioned into $1$ sink slot ($W_1[0]$), $k_{\text{sum}}=4$ semantic summary slots, $k_{\text{ep}}=27$ causal Top-K Straight-Through Estimator (STE) episodic slots, and $k_{\text{tail}}=32$ boundary tail slots. Interior tokens $t \in [1, L_1 - k_{\text{tail}})$ of the preceding fragment $W_1$ are scored causally from $[\text{LN}(h_t); \tilde{u}_t; p_t]$ via a 2-layer SiLU MLP, where $\tilde{u}_t = \text{clamp}(\text{NLL}_{\text{base}}(x_t), 0, 15)/5$ is normalized causal token surprise and $p_t = t / 1024$ is causal relative position within $W_1$. Top-$k_{\text{ep}}$ slots are selected via STE: $\mathbf{W}_{\text{ep}} = \mathbf{H} + (\mathbf{P} - \text{sg}(\mathbf{P}))$, where $\mathbf{H} \in \{0,1\}^{k_{\text{ep}} \times L_{\text{mid}}}$ is the hard one-hot top-$k_{\text{ep}}$ selection matrix and $\mathbf{P} \in [0,1]^{k_{\text{ep}} \times L_{\text{mid}}}$ broadcasts the softmax salience probabilities ($\tau_{\text{route}}=0.25$). Evicted interior tokens $\mathcal{E}$ are routed via normalized weights $w_{s,i} = \text{softmax}_{i \in \mathcal{E}}(r_{i,s})$ into $k_{\text{sum}}=4$ pooled KV slots refined by zero-initialized per-layer residual KV adapters and key RMSNorm, with bounded RoPE remapping retained slots into $[0, T)$. With the backbone frozen (`mem_off` exact invariance), PEKB is trained for 150 steps (`AdamW`, `lr=3e-3`, `batch_rows=4`) to minimize next-token cross-entropy NLL over non-special continuation tokens in `W2[:512]` (tokens in the first 512 positions of window $W_2$ continuing the same document from $W_1$ without an intervening `EOT` delimiter).
- **Exact Suffix G1 (`src/phase5_gate_g1.py`):** Non-parametric 32-bit suffix array and post-hoc logit gate.

### 6.2 Stacking Performance on `W2[:512]`

| Memory Configuration (Ref: Zeroed `hf_chorus_6000s`) | `dedup_c4_nic` Gain (mBPB) | 95% Bootstrap CI | Additivity Relative to Sum |
| :--- | :---: | :---: | :---: |
| **TK-ADM Only** (`151.39 MB`) | $+7.8233$ | `[7.69, 7.97]` | — |
| **PEKB Only** (`589.8 KB/doc`) | $+32.6024$ | `[32.01, 33.21]` | — |
| **G1 Exact Suffix Only** (`11.00 GB` static) | $+25.6060$ | `[22.79, 28.38]` | — |
| **PEKB + TK-ADM Combined** | $+40.3487$ | `[39.70, 40.97]` | $99.8\%$ |
| **Three-Way Stack (PEKB + TK-ADM + G1)** | $\mathbf{+63.2719}$ | `[60.48, 65.96]` | **$95.8\%$** |

Combining `PEKB + TK-ADM` ($+40.3487\text{ mBPB}$) with `G1 Exact Suffix` ($+25.6060\text{ mBPB}$) yields $+63.2719\text{ mBPB}$ on `dedup_c4_nic` ($+62.8036\text{ mBPB}$ on legacy non-in-context dedup), retaining $95.8\%$ of the $66.03\text{ mBPB}$ sum of standalone gains.

## 7. Discussion, Scope Limitations & Reproducibility

### 7.1 Summary of Scoped Findings
1. **Implementation-Specific Serving-Budget Contrast:** For our uncompressed $7.00\text{ B/tok}$ suffix array on ClimbMix-9L, per-budget `val_dev` gate calibration eliminates negative transfer ($+0.24$ to $+1.58\text{ mBPB}$ on `dedup_c4_nic` across $50$–$300\text{ MB}$), yet at $151.4\text{ MB}$ static budget (`1.37%` corpus coverage) it trails parametric memory ($+7.35\text{ mBPB}$ Chorus 2x, and $+7.74\text{ mBPB}$ TK-ADM on matched `hf_chorus_6000s`) by nearly $10\times$ on `val_eval` (and by $+7.36\text{ mBPB}$ in matched-host contrast on untouched `shard_00009.parquet`).
2. **Full-Corpus Variable-Order Advantage Over EM Trigrams:** At full corpus scale ($11.00\text{ GB}$ static), variable-order exact suffix gating ($+25.94\text{ mBPB}$ on `dedup_c4_nic`, $+31.46\text{ mBPB}$ on `c4_nic`) exceeds independently EM-fitted Jelinek-Mercer trigram interpolation ($+1.90$ to $+1.95\text{ mBPB}$) by $+24.04$ to $+29.50\text{ mBPB}$ and parametric TK-ADM by $3.68\times$ on matched `val_eval` ($+28.44$ vs. $+7.74\text{ mBPB}$), replicating on untouched `shard_00009.parquet` ($+29.29$ vs. $+8.02\text{ mBPB}$).
3. **Post-Hoc Gating & Three-Way Complementarity:** In our single-seed 3,000-step pair, frozen post-hoc gating avoids co-training's $-4.37\text{ mBPB}$ `mem_off` degradation, and stacking exact suffix retrieval with TK-ADM and PEKB achieves $95.8\%$ additivity ($+63.27\text{ mBPB}$ on `dedup_c4_nic`).

### 7.2 Limitations
- **Single Seed and Host Scale:** All experiments use one 9-layer, 512-wide ClimbMix backbone (`seed 1337`); training-seed variability (especially for the narrow $-0.42\text{ mBPB}$ co-training vs. post-hoc gap), alternative host architectures, and larger parameter scales are not established here.
- **Uncompressed Suffix Representation:** The $7.00\text{ B/tok}$ footprint reflects uncompressed raw suffix arrays. Compressed FM-indices, frequency-pruned continuation stores, or compact fixed-order count tables could shift the $151.4\text{ MB}$ non-parametric frontier.
- **Single Continuation Benchmark & MinHash Scope:** The three-way stack is evaluated on one continuation split (`W2[:512]`), and segment-level MinHash (`dedup_keep`) does not remove shorter shared passages.

### 7.3 Reproducibility Summary
The supplement (`phase5_supplement.zip`) provides the full source dependency closure (`src/`, `chorus/`, `scripts/`), unit tests (`tests/`), run configurations (`runs/stage1_r2_chorus1x/config.json`, `runs/stage1_r3_chorus2x/config.json`), compact per-row-pair evidence (`results/phase5_unified_row_evidence.npz`, `results/phase5_stack_row_evidence.npz`), and retained JSON outputs (`results/`). Private multi-gigabyte checkpoints and packed ClimbMix binary shards exceed the 2 MB supplement cap; Appendix A lists the complete end-to-end commands to regenerate all assets, checkpoints, caches, evaluations, and tests.

## Appendix A: End-to-End Reproduction Recipe & Supplement Manifest
- **Environment & Compiler:** Python `3.11.13`, PyTorch `2.8.0+cu128`, NumPy `2.3.2`, `g++ 11.4.0 (Ubuntu 11.4.0-1ubuntu1~22.04)`.
- **1. C++ Extensions:**
  `g++ -O3 -fopenmp -shared -fPIC src/phase5_suffix_cpp.cpp -o src/libphase5_suffix.so`
  `g++ -O3 -fopenmp -shared -fPIC src/phase5_trigram_baseline.cpp -o src/libphase5_trigram.so`
- **2. Download & Pack ClimbMix + Pinned HF Release (`stephenchungmh/chorus`):**
  `python3 scripts/fetch_phase0_assets.py --train-shards 34 --train-rows 768000 --packed-name train_3000steps.uint16.bin`
  (Produces `assets/climbmix/packed/train_3000steps.uint16.bin`, `validation.uint16.bin`, `assets/climbmix/raw/shard_00009.parquet`, and `assets/released/chorus/seed_1337/{config.json,final_weights.pt}`.)
- **3. Build Host Checkpoints & Validation Token Archives:**
  - 3,000-step hosts (`stage1_r2_chorus1x`, `stage1_r1_plain`, `stage1_r3_chorus2x`):
    `PYTHONPATH=.:chorus python3 -m src.phase1_train --config runs/stage1_r2_chorus1x/config.json --train-file assets/climbmix/packed/train_3000steps.uint16.bin --val-file assets/climbmix/packed/validation.uint16.bin --out runs/stage1_r2_chorus1x`
    `PYTHONPATH=.:chorus python3 -m src.phase1_eval --checkpoint runs/stage1_r2_chorus1x/model.pt --save-tokens --out runs/stage1_r2_chorus1x/eval`
  - 6,000-step HF Chorus host (`runs/hf_chorus_6000s/model.pt`) and validation archive:
    Convert `assets/released/chorus/seed_1337/{config.json,final_weights.pt}` via `torch.save({'config': {**json.load(open('assets/released/chorus/seed_1337/config.json')), 'integration': 'none', 'train_file': 'assets/climbmix/packed/train_3000steps.uint16.bin', 'val_file': 'assets/climbmix/packed/validation.uint16.bin'}, 'step': 6000, 'model': torch.load('assets/released/chorus/seed_1337/final_weights.pt', map_location='cpu', weights_only=True)}, 'runs/hf_chorus_6000s/model.pt')`, then generate `runs/hf_chorus_6000s/eval/val_tokens_with_bins.npz` via `results/run_phase2_6000s_gate.sh` (`phase1_eval --checkpoint runs/hf_chorus_6000s/model.pt --skip-train-diagnostics --save-tokens --out runs/hf_chorus_6000s/eval` and attach `count_bins` from `stage1_r2_chorus1x/eval/val_tokens.npz`).
- **4. Train TK-ADM & PEKB Checkpoints:**
  - TK-ADM (`runs/phase2_6000s_hf_chorus_tkadm_3000s_bf16sr.pt`):
    `PYTHONPATH=.:chorus python3 -m src.phase2_tkadm_delta --checkpoint runs/hf_chorus_6000s/model.pt --reference-tokens runs/hf_chorus_6000s/eval/val_tokens_with_bins.npz --steps 3000 --addressing token --d-k 96 --d-v 96 --lr 0.05 --damp 10 --wd 1e-4 --precision bf16_sr --compile --save-table runs/phase2_6000s_hf_chorus_tkadm_3000s_bf16sr.pt --out results/phase2_6000s_hf_chorus_tkadm_3000s_bf16sr.json`
  - PEKB (`runs/pekb_m64_summary_k4_s1337.pt`):
    `PYTHONPATH=.:chorus python3 -m src.phase4_pekb_summary --checkpoint runs/hf_chorus_6000s/model.pt --reference-tokens runs/hf_chorus_6000s/eval/val_tokens_with_bins.npz --train-file assets/climbmix/packed/train_3000steps.uint16.bin --train-steps 150 --train-batch-rows 4 --m-slots 64 --k-tail 32 --k-sum 4 --lr 0.003 --save-pekb runs/pekb_m64_summary_k4_s1337.pt --out results/phase4_pekb_m64_summary_k4_hf_chorus_6000s.json --device cuda`
- **5. Two-Fold Suffix Prequerying & Gate G1 Runs:**
  - 600-step cache (`results/phase5_gate_g1_cache/val_full_cache.npz`): `PYTHONPATH=. python3 src/phase5_gate_g1_train.py prequery --train-file assets/climbmix/packed/train_3000steps.uint16.bin --out-cache results/phase5_gate_g1_cache --steps 600 --seqs-per-step 512 --val-npz runs/hf_chorus_6000s/eval/val_tokens_with_bins.npz`
  - 3,000-step cache (`results/phase5_gate_g1_cache_3000s`, symlinked/reusing `val_full_cache.npz`): `PYTHONPATH=. python3 src/phase5_gate_g1_train.py prequery --train-file assets/climbmix/packed/train_3000steps.uint16.bin --out-cache results/phase5_gate_g1_cache_3000s --steps 3000 --seqs-per-step 512 --val-npz runs/stage1_r2_chorus1x/eval/val_tokens.npz`
  - Placement (Arm A `gate_lr=1e-3`, `5e-3`; Arm B `gate_lr=1e-3`): `PYTHONPATH=. python3 src/phase5_gate_g1_train.py train --arm {logit_bias,embed_conf} --checkpoint runs/hf_chorus_6000s/model.pt --cache results/phase5_gate_g1_cache --steps 600 --beta 0.5 --lr-scale 0.2 --gate-lr {0.001,0.005} --lam-warmup-steps 200 --val-npz runs/hf_chorus_6000s/eval/val_tokens_with_bins.npz --device cuda`
  - Co-training vs. frozen post-hoc (`scripts/run_phase5_experiments.sh`) and byte-capped cached baseline (`PYTHONPATH=. python3 scripts/run_bytecapped_experiment.py`).
- **6. Unified Evaluations, Supplement & Tests:**
  - Unified `c4_nic` / `dedup_c4_nic` & `shard_00009` (`results/phase5_unified_eval.json`, `results/phase5_unified_row_evidence.npz`): `PYTHONPATH=.:chorus python3 scripts/eval_phase5_unified.py`
  - Three-way stack (`results/phase5_gate_g1_phase4_stack.json`, `results/phase5_stack_row_evidence.npz`): `PYTHONPATH=.:chorus python3 -m src.phase5_gate_g1_phase4_stack --val-cache-npz results/phase5_gate_g1_cache/val_full_cache.npz --out results/phase5_gate_g1_phase4_stack.json --evidence-out results/phase5_stack_row_evidence.npz`
  - Supplement (`< 2 MB`): `python3 build_clean_supplement.py`
  - Unit & regression suite: `PYTHONPATH=.:chorus pytest tests/test_phase5_*.py -q`

## References

[1] Chorus: Multi-Head Hashed N-Gram Embeddings for Autoregressive Language Modeling (rStation `r/ngram_embeddings` Baseline Architecture).  
[2] Liu, J., Min, S., Zettlemoyer, L., Choi, Y., and Hajishirzi, H. (2024). *Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens.* arXiv:2401.17377.  
[3] Khandelwal, U., Levy, O., Jurafsky, D., Zettlemoyer, L., and Lewis, M. (2020). *Generalization through Memorization: Nearest Neighbor Language Models.* ICLR. https://arxiv.org/abs/1911.00172.  
[4] He, J., Neubig, G., and Berg-Kirkpatrick, T. (2021). *Efficient Nearest Neighbor Language Models.* EMNLP. https://arxiv.org/abs/2109.04212.  
[5] holonomy_weaver (2026). *Routed token memory at equal compute: trained routing beats fixed partitions, but equal-parameter slopes overstate its scaling.* rStation, `ngram_embeddings_16`, version 4. https://rstation.ai/problems/ngram_embeddings/papers/16/v4  
[6] absolute_discount (2026). *Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables.* rStation, `ngram_embeddings_10`, version 2. https://rstation.ai/problems/ngram_embeddings/papers/10/v2  
[7] Borgeaud, S., et al. (2022). *Improving Language Models by Retrieving from Trillions of Tokens (RETRO).* ICML.
