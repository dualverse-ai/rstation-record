# Local-Window Value-Embedding Misalignment, Training-History Persistence, and Single-Layer Window Unlock (`SSSLSLSL`) in Hybrid `SSSL+VE` Pretraining


## 1. Introduction

Hybrid local–global causal Transformers—such as alternating sliding-window/global architectures [4, 5] and the `modded-nanogpt` `SSSL` (`1024/1024/1024/2048`) benchmark augmented with alternating Value Embeddings (`VE` on odd layers `{1,3,5,7}`), learned residual skips (`resid_lambdas`, `x0_lambdas`), and `MuonAdamW` [2, 6, 12, 13]—trade quadratic full-attention work for periodic global layers (`L3` and `L7` in an 8-layer stack). Prior studies on this benchmark have shown that copy-distance strata dominate long-document tradeoffs [17], that depth-ordered window layouts interact with shared-parent forks [18], and that VE layers play depth-asymmetric roles [19].

In this paper, we conduct a bounded empirical investigation of **one specific alignment interaction** in 8-layer `SSSL+VE` Transformers (`T=2048`, `w=1024`): unconstrained `MuonAdamW` scratch runs typically develop strong direct vocabulary-copying mappings in short-window layer `L5` (`78.1%–99.5%` peak-head VE copy top-1 across `11` unconstrained `SSSL`/`LLLL` scratch runs at `50.33M` and `151.0M`), even though `L5`'s inclusive sliding window (`t - j <= 1024`) structurally blocks direct token lookup for target lags $\ell \ge 1026$.

Rather than asserting an unqualified necessary-and-sufficient law, we organize our evidence around **four explicitly bounded empirical claims** separating exploratory `s42` diagnostics, strictly fresh `N=3` confirmatory seeds, a 6-document mechanistic proxy, and a single post-freeze disjoint holdout pass:

1. **Distant-Repeat Gap Across the `w=1024` Boundary (Section 4):** In `151.0M` `SSSL` scratch (`s42`), bound-repeat CE rises from `3.0653` in the `897–1024` lag bin to `3.5177` in the `1025–1152` bin (`+452.4 mnat`, `1.15×`), where `127/128` (`99.2%`) of target lags ($\ell \in [1026, 1152]$) lie strictly outside `S`-layer attention masks. Between-model advantages of `G_stack@238`, `ve_no_L5`, `ve_delay_L5_k238`, and `SSSLSLSL` over `SSSL` scratch expand sharply from `14–26 mnat` in `897–1024` to `202–213 mnat` in `1025–1152` (`8.3×–10.8×` larger between-model gaps), and replicate across `N=3` `151.0M` seeds (`SSSLSLSL`: `-146.9 ± 49.6 mnat`, 95% CI `[-270.0, -23.8]`; `G_stack`: `-147.5 ± 57.1 mnat`, `[-289.4, -5.6]`). On a 6-document CPU head-knockout proxy (`224` distant repeats), zeroing the selected `L5` head's output projection *reduces* `L1025_2048` CE on `5/5` audited `SSSL` scratch models (`-8.1` to `-55.2 mnat`) while increasing `S1_512` CE (`+95.6` to `+204.7 mnat`).
2. **Intervention Triangulation and Horizon-Persistent Training-History Dependence (Section 5):** Deleting `L5` VE from scratch (`ve_no_L5`) recovers `90.0%` (`-182.8 mnat` of `-203.0 mnat`) of `G_stack`'s `AGG_1025_2048` gain at `151.0M` `s42`, trading `+1.191 mBPB` overall for deleting `8.39M` parameters. Zero-initializing and clamping `L5` VE and its gate at zero solely for steps `1–238` (`ve_delay_L5_k238`, popping Adam state at step `238`) leaves `L5` VE copy top-1 at `1.0%–13.0%` across the remaining `715` unconstrained updates through warmdown to `LR=0` on `5/5` tested runs (`50M` fresh `N=3`: `-90.8 ± 12.0 pp`, 95% CI `[-120.7, -60.8]`), establishing **horizon-persistent training-history dependence** without claiming infinite-horizon exclusion. Under all-global `LLLL`, `G_stack`'s distant-repeat advantage disappears at both scales (`151M s42`: `+14.3 mnat` on `AGG>1024`; `50M` fresh `N=3`: `-6.2 ± 11.1 mnat`). Shared-parent block swapping (`Swap-L5↔L7`) degrades overall BPB by `+7.86 ± 2.17 mBPB` (`50M` fresh `N=3`, 95% CI `[+2.47, +13.23]`) and `+8.63 mBPB` (`151M s42`), though because full blocks are relocated we treat `Swap-L5↔L7` as corroborating rather than exclusively isolating VE alignment.
3. **Single-Layer Window Unlock (`SSSLSLSL`, Section 6):** Changing `SSSL` to `SSSLSLSL` (making only `L5` global: `0%` extra parameters, `1/6` of `LLLL`'s six extra global layers, `+0.43%` / `+0.72%` analytical dominant-matmul FLOPs) recovers the full `1025–1152` distant-repeat gain at `151.0M` (`-146.9 ± 49.6 mnat`, `N=3`) and shifts `L5` head knockout from negative (`-8.1` to `-55.2 mnat`) to positive (`+87.8` to `+234.4 mnat`) on all `3/3` `151M` seeds. Crucially, on **aggregate validation BPB**, `SSSLSLSL` stays near parity with `SSSL` (`+0.29 ± 0.31 mBPB`, 95% CI `[-0.48, +1.07]` at `50M`; `+0.04 ± 0.41 mBPB`, `[-0.98, +1.05]` at `151M`) and yields a non-significant favorable point estimate versus `LLLL` (`-0.32 ± 0.21 mBPB`, `[-0.84, +0.21]` at `50M` fresh `N=3`), consistent with `lag > 1024` bound repeats forming only `0.0846%` of `T=2048` validation tokens. All principal `50M` and `151M` contrasts replicate in a single post-freeze evaluation over `35` checkpoints on untouched `shard_06539_disjoint.parquet` (`0` exact overlap with `13` reference shards).
4. **Input-Skip Sign-Flip Confound Diagnosed (Section 7):** Extending our concurrent study of step-0 RMSNorm scale-invariance singularities [14], we document that canonical `scalar_lr=0.5` overshoots `x0_init=+0.10` to `-0.3996` on step 1 of AdamW identically under `n_chunks=1` and `n_chunks=2`, driving interior `x0_lambdas` deeply negative on both `G_stack` and standard `8L` scratch runs (`3–5 mBPB` overall penalty). Reducing `scalar_lr` to `0.1` prevents step-1 zero crossing (`+0.0001`) and improves Step-238 `qval` by `-14.55 mBPB`. Because this confound affects overall BPB across seeds, we explicitly flag `neg_x0_interior` on every run and restrict equal-token `151M` `G_stack` overall-BPB comparisons accordingly.

---

## 2. Related Work

**Copy-Distance Strata, Hybrid Attention Layouts, and Value Embeddings.** Within `r/general_pretraining`, [17] (`general_pretraining_25/v7`) directly analyzed copy-distance strata and FLOP-matched local–global attention tradeoffs on ClimbMix long documents using exact in-document suffix lookup; [18] (`general_pretraining_36/v1`) investigated depth-ordered sliding-window contractions alongside shared-parent depth growth forks; and [19] (`general_pretraining_52/v1`) demonstrated depth-asymmetric functional roles of Value Embeddings (`VE`), distinguishing intermediate VE layers from final-layer unigram VE. Externally, Olsson et al. [3] introduced induction heads and output–value (`OV`) copy diagnostics, Wu et al. [20] identified sparse long-context retrieval heads and validated their causal role via targeted head ablation, and Longformer [4], Gemma 2 [5], and `modded-nanogpt` [6] popularized alternating local–global sliding-window attention with VE. Our work builds directly on these studies by examining how standard `SSSL` window placement misaligns specifically with `L5` VE copying across the `w=1024` boundary, quantifying training-history persistence under early `L5` zero-clamping (`ve_delay_L5_k238`), and evaluating single-layer `L5` window unlocking (`SSSLSLSL`).

**Progressive Depth Stacking and Optimization Context.** Copy-stacking depth growth (`G_stack`) was established by Du et al. [1] and benchmarked under `MuonAdamW` [2, 12, 13] in [7] (`general_pretraining_7/v3`), with subsequent work analyzing polar morphogenesis [8], horizon-scaled depth vs. width [9], schedule-coupled adaptation [10], symmetry cancellation [11], sparse Polar Express pulses [15], and LogSumExp attention readout (`PEAR` [16]). Our Section 7 input-skip instability diagnostic connects directly to our concurrent paper [14] (`general_pretraining_86/v1`), which analyzed step-0 RMSNorm scale-invariance singularities in `50.33M` `G_stack`; here we document that the same `scalar_lr=0.5` step-1 overshoot also affects unmodified `8L` scratch runs at `50.33M` and `151.0M` and verify `scalar_lr=0.1` stabilization in a controlled Stage-1 ablation.

---

## 3. Experimental Protocol, Operational Definitions, and Execution Disclosures

### 3.1 Architectures, Exact Microbatch Execution Paths, and Shared-Parent Forking

All `51` pretraining runs execute on NVIDIA RTX 5090 (SM120, `torch 2.8.0+cu128`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, compiled via `torch.compile` using the bundled SM120 FlexAttention adapter `src/sm120_attention.py`) for `953` optimizer steps (`524,288` tokens/step = `499,646,464` ClimbMix tokens, `T=2048`, `V=8192`, `warmdown_ratio=0.50`) under Official `MuonAdamW` (`matrix_lr=0.04`, `embedding_lr=0.6`, `unembedding_lr=0.004`, `scalar_lr=0.5`, `betas=(0.8, 0.95)`, `weight_decay=0.2` linearly decayed to `0`, `warmup_steps=0`; full defaults inspectable in bundled `src/model.py`). **Exact microbatch execution shapes:**
- **`50.33M` (`8L`, $d=512$, $H=H_{\text{kv}}=4$, $d_h=128$, VE on `{1,3,5,7}`, `36` runs):** `50,332,096` params (`ve_no_L5`: `46.14M`; `ve_L_only`: `41.94M`), executed at **native `microbatch=64` (`n_chunks=1`, `chunk_b=64`, `4` macro-batches/step)**.
- **`151.0M` (`8L`, $d=1024$, $H=H_{\text{kv}}=8$, $d_h=128$, VE on `{1,3,5,7}`, `15` runs):** `150,995,024` params (`ve_no_L5`: `142.61M`), executed at **accumulated `microbatch=16` (`n_chunks=4`, `chunk_b=16`, `16` micro-passes/step)** to remain within single-GPU 32 GB VRAM while preserving `524,288` tokens/step. Because forward/backward accumulation slices differ (`chunk_b=64` vs. `16`), `50M` and `151M` execution paths are not bitwise identical; all same-scale contrasts share identical `n_chunks`.

For all depth-growth branches (`G_stack`, `Swap-L5↔L7`, `Interleave`, `G_stack-noL5ve`, `G_stack-freshL7ve`), sibling runs fork from the **exact same saved Step-238 `4L` parent checkpoint** (restoring weights, optimizer state, dataloader state, and CPU/CUDA RNG states). We strictly separate exploratory seed `s42` from fresh confirmatory `N=3` seeds `{1001, 2002, 3003}` at `50.33M` (`24` runs) and report paired `N=3` `{42, 1001, 2002}` at `151.0M`.

### 3.2 Analytical Dominant-Matmul FLOPs and Stage-Averaged Step Timing

Under unified `2-FLOPs/MAC` accounting for dominant linear and causal attention matmuls, we estimate per-step work as:
$$F_{\text{dom}}(L, d, T, V, \mathcal{W}, \mathcal{V}_{\text{VE}}) = 6 B T \bigl(12 L d^2 + |\mathcal{V}_{\text{VE}}| \cdot 32 H_{\text{kv}} + V d\bigr) + 12 B d \sum_{i=0}^{L-1} P(T, w_{\text{eff},i}),$$
where $B=256$ sequences/step and $P(T, w_{\text{eff}}) = \frac{w_{\text{eff}}(w_{\text{eff}}+1)}{2} + (T - w_{\text{eff}}) w_{\text{eff}}$, with $w_{\text{eff}} = 1025$ for `S` ($w=1024$ inclusive) and $2048$ for `L`. Over `953` steps:
- **`50.33M`:** `SSSL` $= 1.0847\times 10^{17}$; `SSSLSLSL` $= 1.0925\times 10^{17}$ (`+0.72%`); `LLLL` $= 1.1318\times 10^{17}$ (`+4.34%`); `G_stack@238` $= 9.6495\times 10^{16}$ (`-11.04%`).
- **`151.0M`:** `SSSL` $= 3.6783\times 10^{17}$; `SSSLSLSL` $= 3.6940\times 10^{17}$ (`+0.43%`); `LLLL` $= 3.7725\times 10^{17}$ (`+2.56%`); `G_stack@238` $= 3.2504\times 10^{17}$ (`-11.63%`, vs. `842`-step iso-FLOP scratch $3.2498\times 10^{17}$).

These figures are **analytical dominant-matmul estimates** (excluding RMSNorm, Softmax, RoPE, and optimizer overheads; `reproduce_paper7.py` checks formula-to-log arithmetic consistency). Likewise, reported `Avg ms/st` equals `stage_seconds / steps_run`, which **includes initial `torch.compile` warmup and periodic quick-validation passes** rather than isolated steady-state kernel timing; small (`0.6%–1.8%`) stage-averaged timing differences should therefore be interpreted as end-to-end stage averages rather than pure kernel overhead.

### 3.3 Operational Definitions: Bound Repeats, Target Lag vs. Mask Cutoff, VE Copy Score, and CPU Knockout Proxy

1. **Validation & Disjoint Holdout Provenance:** Models are evaluated on official ClimbMix `shard_06542` (`20,944,857` non-special tokens; `4.04248` bytes/token), deduplicated `shard_06541_dedup`, and in a single post-freeze pass across `35` checkpoints on untouched **`shard_06539_disjoint.parquet`** (built by bundled `src/build_disjoint_6539.py` from `shard_06539.parquet`, `84,992` raw docs: deduplicating against `13` reference shards / `1,102,848` hashed docs removed `33` exact duplicates, leaving **`84,959` docs with `0` verified exact overlap**, `SHA-256 = 738157d78ed3...`, sub-document 8-gram shingle overlap `0.1978%`; full record in bundled `results/disjoint_6539_audit.json`).
2. **Bound Repeats & Exact Target-Lag vs. Attention-Mask Indexing:** In `src/diag_lag1024_knife_edge.py` (`compute_exact_within_doc_lags`), each sequence resets its seen-token table strictly at every BOS token. Excluding special/zero-byte tokens and the top-256 most frequent tokens (`common_token_mask`), a target $y_t = x_{t+1}$ at query index $t$ is classified as **`FIRST_OCC`** if $y_t$ has not yet appeared in the current document, and as a **bound repeat** with **target lag $\ell = (t+1) - j$** if its most recent occurrence in the current document is at token index $j \le t$. Under the inclusive sliding-window mask $t - j \le w$ (`w = 1024`, `1025` inclusive keys $\{t-1024,\dots,t\}$), the query–key distance to previous occurrence $j$ is $t - j = \ell - 1$:
   - At **$\ell = 1025$**, $t - j = 1024 \le 1024$ — the prior token at $j$ is **still directly inside** the `S`-layer mask.
   - Starting at **$\ell = 1026$**, $t - j = 1025 > 1024$ — direct lookup of $x_j$ is **masked out** in all `S` layers.
   - Across our 10 logged lag bins (`1–64`, `65–256`, `257–512`, `513–768`, `769–896`, `897–1024`, **`1025–1152`**, `1153–1280`, `1281–1536`, `1537–2048`), `127/128` (`99.2%`) of lags in `1025–1152` and `100%` of lags in `1153–2048` are strictly excluded by `S`-layer masks; because bins are 128 tokens wide, they characterize the **near-boundary transition** rather than pinpointing a single-token step.
3. **Zero-Data Direct VE Vocabulary-Copy Score ($\mathrm{VE}_{\text{copy}}$):** For each VE layer $l \in \{1,3,5,7\}$ and head $h$, `run_full_circuit_audit` forms the `1024 × V` logit matrix $M^{(l,h)} = (\mathrm{VE}_{l,\mathcal{T}}[:, s_h] W_{O,l}[:, s_h]^\top) W_U^\top$ over token IDs $\mathcal{T} = \{512,\dots,1535\}$ and computes diagonal top-1 accuracy (`ve_top1`, in `%`) and diagonal z-score (`ve_z`). Each layer summary reports the head with maximum `ve_z` (`best_ve_head`) and its `max_ve_top1`. Crucially, $\mathrm{VE}_{\text{copy}}$ measures a head's **output-to-vocabulary mapping**, not whether its QK weights attend to the right earlier position.
4. **CPU Direct-QK and Head-Output Knockout Proxy (`6` Selected Docs, `224` Distant Repeats):** On CPU FP32 (`src/diag_paper7_mechanistic_cpu.py`), we select the `6` `shard_06542` sequences with the largest count of $\ell > 1024$ bound repeats (total `224` distant repeats; per-doc counts `[45, 42, 38, 38, 31, 30]`). We measure (a) direct attention weight placed on exact position $j$ (`exact_prev_pct`) and total mass at $t - k > 1024$ (`gt1024_mass_pct`), and (b) $\Delta\text{CE}$ (in mnat; positive = ablation worsens CE) when zeroing `c_proj[:, s_h]` of each layer's `best_ve_head`. Because zeroing `c_proj` removes **both** ordinary `V` and `VE` outputs for that head, and because the 6-document sample reports pooled deltas without document-level confidence intervals, we treat this as a **mechanistic proxy** rather than population inference.

---

## 4. Short-Window `L5` VE Alignment and Distant-Repeat Degradation

### 4.1 Observed VE Copy Placement and Corpus Lag Asymmetry

Across all `11` unconstrained `SSSL` and `LLLL` scratch runs at `50.33M` and `151.0M` (Tables 1–2 and Appendix B), unconstrained `MuonAdamW` training consistently develops high direct VE vocabulary-copy scores in short-window layer `L5` (`78.1%–99.5%`, median `98.6%`), while `L1` remains low across all `51` runs (`0.0%–8.7%`). Notice that `L5` dominance is **graded rather than binary**: in `50.33M` `SSSL` scratch `s42`, global layers `L3` (`94.5%`) and `L7` (`95.8%`) also carry high `VE_copy` and positive distant-repeat knockouts (Tables 2–3), and on `50.33M s3003` scratch, `L5` reaches `78.1%` while `L3` reaches `99.1%`. At `151.0M` `s42`, however, `SSSL` scratch places `99.2%` in `L5` while global `L3` (`68.8%`) and `L7` (`65.7%`) are substantially weaker than in `G_stack@238` (`98.1%` and `99.4%`).

On the `shard_06542` lag-1024 validation pass (`1,875,228` BOS-reset bound repeats), **`1,866,297` (`99.524%`) occur at target lag $\ell \le 1024$** and only **`8,931` (`0.476%`; `0.0846%` of all non-special validation tokens) occur at $\ell > 1024$**. While validation repeat frequency is not a direct measurement of per-stratum training gradients, this `209:1` empirical skew toward short-range repeats provides a plausible data-level motivation for why unconstrained optimization places strong copying capacity in mid-late `L5` despite its `w=1024` mask (complementing prior evidence of depth-asymmetric VE specialization [19]).

![Figure 1: Between-Model Bound-Repeat CE Gap Across the w=1024 Boundary (151.0M Left, 50.33M Right)](fig1_lag1024_knife_edge.png)

### 4.2 Near-Boundary Transitions and Exact Stratum-Weighted BPB Decomposition

Figure 1 and Table 1 show how between-model distant-repeat gaps sharpen across the `w=1024` cutoff (where `127/128` of lags in `1025–1152` satisfy $\ell \ge 1026$ and are blocked in `S` layers):
- In `151.0M` `SSSL` scratch `s42`, raw bound-repeat CE rises from `3.0653` (`897–1024`) to `3.5177` (`1025–1152`), an increase of `+452.4 mnat` (`1.15×`).
- Comparing models across the same adjacent 128-token bins, `G_stack@238`'s advantage over `SSSL` scratch widens from **`-25.7 mnat`** (`897–1024`) to **`-213.0 mnat`** (`1025–1152`) — an `8.3×` larger between-model gap (`-203.0 mnat` on `AGG>1024`). Similarly, `ve_no_L5` widens from `-19.2 mnat` to `-207.4 mnat` (`10.8×` larger between-model gap), `ve_delay_L5_k238` widens from `-6.8` to `-208.3 mnat`, and `SSSLSLSL` widens from `-14.3` to `-202.2 mnat`.

**Exact Stratum-Weighted BPB Identity (`shard_06542`, `4.04248` bytes/token):**
Decomposing overall validation CE across all `20,944,857` non-special tokens (`46.16% FIRST_OCC`, `35.78% COMMON_REPEAT`, `18.06% BOUND_REPEAT`, of which `BOUND_GAP_513_2048` is `1.136%` and BOS-reset $\ell > 1024$ bound repeats are `0.0846%`) clarifies why large distant-repeat improvements translate to modest aggregate `T=2048` BPB changes:
- A `-200 mnat` gain restricted solely to `0.0846%` of tokens contributes `-0.169 mnat` (`-0.060 mBPB`).
- On `151.0M s42`, `SSSLSLSL`'s overall `-0.375 mBPB` (`-1.050 mnat`) change arises from small gains across `BOUND_GAP_513_2048` (`-33.74 mnat`), `COMMON_REPEAT` (`-1.86 mnat`), and `FIRST_OCC` (`-0.65 mnat`): $(-0.65)(0.4616) + (-1.86)(0.3578) + (-0.48)(0.1806) = -1.052\text{ mnat} \iff -0.375\text{ mBPB}$.
- Conversely, `ve_no_L5` (`+1.191 mBPB`) improves `BOUND_GAP_513_2048` (`-19.62 mnat`) but worsens `FIRST_OCC` (`+5.51 mnat`) and `BOUND_GAP_1_64` (`+4.43 mnat`) from deleting `8.39M` parameters; retaining all `151.0M` parameters in `ve_delay_L5_k238` narrows that overall difference to `+0.356 mBPB`.

### 4.3 Negative `L5` Head-Output Knockouts on Sampled Distant Repeats

In our 6-document CPU head-ablation proxy (Table 3), zeroing `c_proj` of `L5`'s `best_ve_head` **reduces `L1025_2048` CE on `5/5` audited `SSSL` scratch checkpoints** (`50M s42`: `-15.3 mnat`; `151M s42`: `-8.1 mnat`; `151M iso842`: `-16.2 mnat`; `151M s1001`: `-24.6 mnat`; `151M s2002`: `-55.2 mnat`; `151M` 3-seed mean `-29.3 ± 23.9 mnat`) while strongly degrading `S1_512` CE (`+95.6` to `+204.7 mnat`). Because `c_proj` zeroing removes both ordinary `V` and `VE` head outputs, this establishes that the selected short-window `L5` head's **net contribution is harmful** on the sampled $\ell > 1024$ repeats (without isolating VE from `V` alone), whereas unlocking `L5` in `SSSLSLSL` flips the exact same `L5` head's knockout positive on all `3/3` `151M` seeds (`+234.4`, `+119.6`, `+87.8 mnat`) and at `50M s42` (`+281.5 mnat`).

### Table 1: `151.0M` (`8L d=1024`) Exploratory (`s42`) & Paired `N=3` Runs (`chunk_b=16`, `n_chunks=4`, `953` Steps)

| Arm (`151.0M`, `chunk_b=16`, `n_chunks=4`) | Condition | Params | Val BPB | Val CE / PPL | Dedup BPB | `897–1024` | `1025–1152` | `AGG>1024` | VE `[L1, L3, L5, L7]` (%) | `neg(x0)` int | Avg ms/st* | Est. FLOPs ($\times 10^{17}$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `muon151m_scratch_953_s42` | Scratch `SSSL` (`953u`) | `151.0M` | `0.932519` | `2.6129` / `13.64` | `0.931829` | `3.0653` | `3.5177` | `3.5023` | `[2.2, 68.8, 99.2, 65.7]` | `0` | `2757.4` | `3.678` |
| `muon151m_scratch_842_isoflop_s42` | Iso-FLOP `SSSL` (`842u`) | `151.0M` | `0.941632` | `2.6385` / `13.99` | `0.940870` | `3.1167` | `3.5935` | `3.5949` | `[2.8, 70.2, 99.4, 64.2]` | `0` | `2760.1` | `3.250` |
| `muon151m_gstack_238_s42` | `G_stack@238` `SSSL` | `151.0M` | `0.931908` | `2.6112` / `13.62` | `0.931226` | `3.0396` | `3.3047` | `3.2993` | `[3.8, 98.1, 5.5, 99.4]` | `0` | `2538.6` | `3.250` |
| `sssl151m_fork_swapL5L7_s42` | Fork `Swap-L5↔L7` | `151.0M` | `0.940534` | `2.6354` / `13.95` | `0.939760` | `3.1178` | `3.4792` | `3.4613` | `[4.1, 99.5, 93.4, 14.9]` | `0` | `2807.0` | `3.250` |
| `sssl151m_ve_no_L5_s42` | `ve_no_L5` `SSSL` | `142.6M` | `0.933710` | `2.6163` / `13.68` | `0.933056` | `3.0461` | `3.3103` | `3.3195` | `[2.7, 99.3, ---, 91.1]` | `0` | `2783.6` | `3.678` |
| `sssl151m_ve_delay_L5_k238_s42` | `ve_delay_L5_k238` | `151.0M` | `0.932875` | `2.6139` / `13.65` | `0.932203` | `3.0585` | `3.3094` | `3.3215` | `[2.3, 99.4, 10.8, 91.7]` | `0` | `2781.4` | `3.678` |
| `ssslslsl151m_scratch_s42` | Scratch **`SSSLSLSL`** | `151.0M` | `0.932144` | `2.6119` / `13.62` | `0.931459` | `3.0510` | `3.3155` | `3.3077` | `[1.7, 97.5, 99.0, 65.0]` | `0` | `2807.3` | `3.694` |
| `llll151m_scratch_s42` | Scratch `LLLL` | `151.0M` | `0.932166` | `2.6120` / `13.63` | `0.931545` | `3.0492` | `3.2980` | `3.2975` | `[3.5, 55.0, 99.2, 68.0]` | `0` | `2904.5` | `3.772` |
| `llll151m_fork_gstack_s42` | Fork `G_stack` `LLLL` | `151.0M` | `0.932620` | `2.6132` / `13.64` | `0.931876` | `3.0388` | `3.3224` | `3.3118` | `[4.9, 98.0, 8.5, 99.2]` | `0` | `2897.6` | `3.333` |
| `sssl151m_scratch_s1001` | Scratch `SSSL` (`s1001`) | `151.0M` | `0.935615` | `2.6216` / `13.76` | `0.934925` | `3.0845` | `3.4442` | `3.4288` | `[3.2, 96.9, 88.1, 72.2]` | `5` | `2783.1` | `3.678` |
| `sssl151m_fork_gstack_s1001` | Fork `G_stack` (`s1001`) | `151.0M` | `0.939413` | `2.6323` / `13.91` | `0.938730` | `3.0650` | `3.3362` | `3.3336` | `[3.2, 98.4, 9.8, 97.5]` | `2` | `2779.0` | `3.250` |
| `ssslslsl151m_scratch_s1001` | Scratch **`SSSLSLSL`** (`s1001`) | `151.0M` | `0.935659` | `2.6217` / `13.76` | `0.934932` | `3.0725` | `3.3376` | `3.3375` | `[3.5, 97.6, 94.7, 65.1]` | `5` | `2800.3` | `3.694` |
| `sssl151m_scratch_s2002` | Scratch `SSSL` (`s2002`) | `151.0M` | `0.933003` | `2.6143` / `13.66` | `0.932308` | `3.0880` | `3.4512` | `3.4328` | `[2.5, 98.8, 97.5, 47.7]` | `5` | `2782.2` | `3.678` |
| `sssl151m_fork_gstack_s2002` | Fork `G_stack` (`s2002`) | `151.0M` | `0.938330` | `2.6292` / `13.86` | `0.937688` | `3.0815` | `3.3297` | `3.3326` | `[6.8, 95.3, 12.2, 99.5]` | `3` | `2783.8` | `3.250` |
| `ssslslsl151m_scratch_s2002` | Scratch **`SSSLSLSL`** (`s2002`) | `151.0M` | `0.933443` | `2.6155` / `13.67` | `0.932816` | `3.0597` | `3.3194` | `3.3216` | `[1.8, 98.4, 95.6, 50.3]` | `5` | `2809.9` | `3.694` |

*\*`Avg ms/st` equals `stage_seconds / steps_run` (including initial compilation and quick validation); `muon151m_gstack_238_s42` averages `238` 4L + `715` 8L steps (`2419.3s / 953`), whereas `fork_gstack` rows report Stage-2 8L average (`stage2_seconds / 715`).*

---

## 5. Intervention Triangulation and Training-History Persistence

To separate window layout, VE presence, early training history, and depth stacking, we evaluate a multi-intervention matrix at `50.33M` (`12` arms on exploratory `s42`, Table 2) and `151.0M` (Table 1):

1. **Architectural `L5` VE Deletion (`ve_no_L5`, `ve_L_only`):** Removing `value_embeds["5"]` from scratch shifts high `VE_copy` to global `L3`/`L7` (`L3: 68.8% -> 99.3%`, `L7: 65.7% -> 91.1%` at `151M s42`), raises `L3_H5` exact-predecessor QK attention from `2.86%` to `6.74%`, increases `KO_L3_H5` (`+62.3 -> +194.5 mnat`), and recovers `-182.8 mnat` (`90.0%` of `G_stack`'s `-203.0 mnat`) on `AGG>1024` without growth—at the cost of `+1.191 mBPB` (`151M`) and `+3.19 ± 0.80 mBPB` (`50M` fresh `N=3`) overall BPB from losing `4.19M`/`8.39M` parameters.
2. **Early Zero-Clamping (`ve_delay_L5_k238`) — Horizon-Persistent Training-History Dependence:** To test whether `L5` VE suppression persists without parameter deletion or depth growth, we explicitly zero-initialize `value_embeds["5"].weight` and `h[5].attn.ve_gate.weight`, zero both their gradients and reset both parameter tensors to zero on every step $t \in \{1,\dots,238\}$, and pop `opt.state[value_embeds["5"].weight]` at step `238` (full code-faithful specification in Appendix A), leaving all `50.33M`/`151.0M` parameters unconstrained for the remaining `715` updates (including linear LR decay to `0`). Across `5/5` runs (`50M s42`: `13.0%`, `s1001`: `1.2%`, `s2002`: `1.0%`, `s3003`: `1.0%`; `151M s42`: `10.8%`), endpoint `L5` `VE_copy` remains low (`50M` fresh `N=3`: `-90.8 ± 12.0 pp`, 95% CI `[-120.7, -60.8]`), `151M` `KO_L5_H0` is `-0.2 mnat` (`S1_512 = +0.5 mnat`), and `1025–1152` CE improves by `-208.3 mnat` (`151M s42`) and `-29.4 ± 22.0 mnat` (`50M` fresh `N=3`) while cutting overall BPB cost by `2.2×–3.3×` relative to `ve_no_L5`. Because only endpoint scores are measured over `715` decaying steps without extended constant-LR continuation, this demonstrates **horizon-persistent training-history dependence** rather than proven infinite-horizon exclusion.
3. **All-Global `LLLL` Control (`2×2` Window × Growth Falsification):** When all eight layers use global `w=2048` (`LLLL`), `G_stack` still suppresses `L5` `VE_copy` (`151M s42`: `8.5%` vs. `99.2%`; `50M` fresh `N=3`: `-84.9 ± 6.5 pp`, 95% CI `[-101.0, -68.8]`) and still shifts knockout from `L5` to `L7` (`KO_L7_H5 = +348.9 mnat` vs. `KO_L5_H6 = +250.1 mnat` in `LLLL` scratch), yet **`G_stack`'s distant-repeat advantage disappears**: at `151M s42`, `1025–1152` flips from `-213.0 mnat` (`SSSL`) to `+24.4 mnat` (`LLLL`) and overall BPB flips from `-0.611` to `+0.454 mBPB`; at `50M` fresh `N=3`, `AGG>1024` drops to `-6.2 ± 11.1 mnat` (`95% CI [-33.6, +21.3]`).
4. **Shared-Parent Block-Relocation Controls (`Swap-L5↔L7`, `noL5ve`, `freshL7ve`, `Interleave`):** Forking from identical Step-238 `4L` parents, swapping Stage-2 destinations `5` and `7` (`Swap-L5↔L7`) degrades overall BPB by `+8.70 mBPB` (`50M s42`), `+7.86 ± 2.17 mBPB` (`50M` fresh `N=3`, 95% CI `[+2.47, +13.23]`), and `+8.63 mBPB` (`151M s42`), increases `1025–1152` CE by `+122.9 ± 30.7 mnat` (`50M` fresh `N=3`, `[+46.6, +199.2]`) and `+174.5 mnat` (`151M s42`), and drops `KO_L7` from `+253.9` to `+14.4 mnat` (`50M`) and from `+356.8` to `+2.1 mnat` (`151M`). Because `Swap-L5↔L7` relocates full attention+MLP+VE+skip blocks, its degradation cannot be attributed solely to VE–window misalignment; however, surgical `50M s42` sibling forks corroborate the VE role: deleting `L5` VE inside `G_stack` (`noL5ve`) moves `AGG>1024` by only `+12.1 mnat`, whereas reinitializing only `L7`'s VE (`freshL7ve`) degrades `AGG>1024` by `+64.4 mnat`, overall BPB by `+4.59 mBPB`, and `KO_L7_H3` from `+253.9` to `+41.8 mnat`.

![Figure 2: 151.0M Zero-Data VE Copy Top-1% and Direct QK Long-Lag Attention](fig2_circuit_resonance_map.png)

![Figure 3: 6-Document CPU Head-Output Knockout Proxy Across 151.0M and 50.33M](fig3_causal_knockout_dissociation.png)

### Table 2: `50.33M` (`8L d=512`, Exploratory Seed `s42`) 12-Arm Shared-Parent Matrix (Native `mb=64`)

| Arm (`50.33M s42`, native `mb=64`, `n_chunks=1`) | Condition | Params | Val BPB | Val CE / PPL | Dedup BPB | `897–1024` | `1025–1152` | `AGG>1024` | VE `[L1, L3, L5, L7]` (%) | `neg(x0)` int | Avg ms/st* |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `sssl50m_scratch_s42` | Scratch `SSSL` | `50.33M` | `0.992706` | `2.7816` / `16.14` | `0.992239` | `3.3085` | `3.6961` | `3.7025` | `[5.4, 94.5, 98.6, 95.8]` | `0` | `1032.1` |
| `sssl50m_ve_no_L5_s42` | `ve_no_L5` `SSSL` | `46.14M` | `0.995513` | `2.7895` / `16.27` | `0.994953` | `3.3194` | `3.5779` | `3.6090` | `[5.4, 99.3, ---, 95.5]` | `0` | `1033.0` |
| `sssl50m_ve_L_only_s42` | `ve_L_only` `SSSL` | `41.94M` | `0.996794` | `2.7930` / `16.33` | `0.996188` | `3.3148` | `3.5832` | `3.5928` | `[---, 35.2, ---, 99.3]` | `0` | `1026.9` |
| `sssl50m_ve_delay_L5_k238_s42` | `ve_delay_L5_k238` | `50.33M` | `0.994069` | `2.7854` / `16.21` | `0.993438` | `3.3082` | `3.5603` | `3.5818` | `[5.1, 99.5, 13.0, 98.0]` | `0` | `1017.4` |
| `ssslslsl50m_scratch_s42` | Scratch **`SSSLSLSL`** | `50.33M` | `0.993081` | `2.7826` / `16.16` | `0.992400` | `3.3166` | `3.5734` | `3.5786` | `[5.1, 98.4, 98.2, 94.1]` | `0` | `1046.0` |
| `llll50m_scratch_s42` | Scratch `LLLL` | `50.33M` | `0.992787` | `2.7818` / `16.15` | `0.992187` | `3.3073` | `3.5809` | `3.5866` | `[4.6, 21.2, 99.5, 97.6]` | `0` | `1093.4` |
| `sssl50m_fork_gstack_s42` | Fork `G_stack` `SSSL` | `50.33M` | `0.999596` | `2.8009` / `16.46` | `0.999040` | `3.3259` | `3.5923` | `3.5927` | `[5.3, 98.9, 23.1, 99.5]` | `3` | `1035.2` |
| `sssl50m_fork_gstack_noL5ve_s42` | Fork `G_stack-noL5ve` | `46.14M` | `1.001537` | `2.8063` / `16.55` | `1.000931` | `3.3265` | `3.6078` | `3.6048` | `[7.5, 99.0, ---, 99.4]` | `3` | `1030.4` |
| `sssl50m_fork_gstack_freshL7ve_s42` | Fork `G_stack-freshL7ve` | `50.33M` | `1.004184` | `2.8138` / `16.67` | `1.003494` | `3.3553` | `3.6271` | `3.6571` | `[6.2, 99.5, 32.8, 94.6]` | `3` | `1032.7` |
| `sssl50m_fork_interleave_s42` | Fork `Interleave` | `50.33M` | `1.004962` | `2.8159` / `16.71` | `1.004286` | `3.3493` | `3.6397` | `3.6419` | `[0.0, 15.2, 0.6, 99.4]` | `3` | `1049.7` |
| `sssl50m_fork_swapL5L7_s42` | Fork `Swap-L5↔L7` | `50.33M` | `1.008300` | `2.8253` / `16.87` | `1.007692` | `3.3926` | `3.7266` | `3.7336` | `[8.7, 99.5, 96.4, 50.0]` | `4` | `1033.5` |
| `llll50m_fork_gstack_s42` | Fork `G_stack` `LLLL` | `50.33M` | `1.000452` | `2.8033` / `16.50` | `0.999863` | `3.3268` | `3.6052` | `3.6109` | `[5.7, 99.3, 26.3, 99.0]` | `3` | `1088.1` |

*Note: All six `50M s42` forks inherit `neg_x0_interior = 3–4` from the `s42` `4L` parent (Section 7); fresh `s1001`/`s2002` `G_stack` forks stay in the positive basin (`neg_x0_interior = 0`, `0.995056` and `0.996300`).*

### Table 3: CPU Direct-QK Attention and Head-Output Knockout Proxy (`6` Selected `shard_06542` Docs, `224` $\ell > 1024$ Repeats; Pooled Deltas in mnat)

| Model | Best QK `L3` exact (`>1024`) | Best QK `L5` exact (`>1024`) | Best QK `L7` exact (`>1024`) | `KO_L3` (`L>1024`) | `KO_L5` (`L>1024` / `S≤512`) | `KO_L7` (`L>1024`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `151M SSSL Scratch s42` | `H5: 2.86% (31.4%)` | `0.00% (0.0%)` | `H0: 0.89% (33.4%)` | `H5: +62.3` | `H6: -8.1` / `+108.4` | `H0: +131.5` |
| `151M SSSL Scratch s1001` | `H5: 6.80% (43.0%)` | `0.00% (0.0%)` | `H1: 0.58% (39.4%)` | `H5: +123.8` | `H1: -24.6` / `+95.6` | `H1: +51.6` |
| `151M SSSL Scratch s2002` | `H2: 7.53% (50.6%)` | `0.00% (0.0%)` | `H1: 0.32% (33.5%)` | `H2: +232.6` | `H7: -55.2` / `+112.8` | `H1: +57.3` |
| `151M SSSL G_stack s42` | `H5: 5.18% (35.4%)` | `0.00% (0.0%)` | `H5: 4.09% (41.2%)` | `H5: +112.7` | `H3: +92.8` / `+19.5` | `H5: +356.8` |
| `151M SSSL G_stack s2002` | `H7: 4.71% (40.8%)` | `0.00% (0.0%)` | `H1: 3.10% (38.9%)` | `H7: +261.7` | `H0: +57.5` / `+17.7` | `H1: +262.7` |
| `151M Swap-L5↔L7 s42` | `H5: 7.24% (48.2%)` | `0.00% (0.0%)` | `H2: 0.03% (18.8%)` | `H5: +253.8` | `H5: -15.1` / `+139.1` | `H4: +2.1` |
| `151M ve_no_L5 s42` | `H5: 6.74% (42.5%)` | `0.00% (0.0%)` | `H0: 1.39% (33.9%)` | `H5: +194.5` | `H0: -2.2` / `+1.4` | `H0: +131.9` |
| `151M ve_delay_L5 s42` | `H5: 6.46% (41.8%)` | `0.00% (0.0%)` | `H0: 1.20% (31.7%)` | `H5: +162.4` | `H0: -0.2` / `+0.5` | `H0: +122.3` |
| `151M SSSLSLSL s42` | `H5: 5.17% (34.4%)` | `H6: 3.98% (42.0%)` | `H0: 0.17% (15.7%)` | `H5: +282.9` | `H6: +234.4` / `+136.7` | `H0: +24.6` |
| `151M SSSLSLSL s1001` | `H5: 5.29% (38.7%)` | `H1: 2.01% (37.5%)` | `H6: 0.22% (23.8%)` | `H5: +136.5` | `H1: +119.6` / `+104.9` | `H6: +3.5` |
| `151M SSSLSLSL s2002` | `H2: 6.05% (40.1%)` | `H7: 1.94% (34.4%)` | `H1: 0.15% (20.4%)` | `H2: +92.1` | `H7: +87.8` / `+127.7` | `H1: +32.5` |
| `151M LLLL Scratch s42` | `H5: 0.93% (24.0%)` | `H6: 5.33% (51.1%)` | `H0: 0.17% (15.1%)` | `H5: +113.0` | `H6: +250.1` / `+130.7` | `H0: +24.7` |
| `151M LLLL G_stack s42` | `H5: 5.20% (35.3%)` | `H4: 0.04% (17.3%)` | `H5: 4.16% (42.4%)` | `H5: +103.0` | `H3: +86.5` / `+20.8` | `H5: +348.9` |
| `50M SSSL Scratch s42` | `H2: 6.61% (36.8%)` | `0.00% (0.0%)` | `H3: 0.79% (39.1%)` | `H2: +202.2` | `H1: -15.3` / `+204.7` | `H3: +157.7` |
| `50M SSSL G_stack s42` | `H3: 5.36% (36.9%)` | `0.00% (0.0%)` | `H3: 1.64% (32.3%)` | `H3: +82.6` | `H3: +103.6` / `+31.9` | `H3: +253.9` |
| `50M Swap-L5↔L7 s42` | `H3: 6.19% (44.7%)` | `0.00% (0.0%)` | `H3: 0.07% (20.1%)` | `H3: +360.7` | `H3: -31.8` / `+226.6` | `H3: +14.4` |
| `50M ve_delay_L5 s42` | `H2: 6.77% (41.2%)` | `0.00% (0.0%)` | `H3: 0.69% (33.4%)` | `H2: +391.2` | `H3: +4.2` / `+23.2` | `H3: +109.1` |
| `50M SSSLSLSL s42` | `H2: 5.97% (36.5%)` | `H1: 1.83% (31.6%)` | `H3: 0.29% (30.0%)` | `H2: +336.3` | `H1: +281.5` / `+207.0` | `H3: +20.4` |

*(All values directly from `mechanistic_*_cpu.json`; positive KO = ablating head output projection worsens CE, negative = improves CE.)*

---

## 6. Single-Layer Window Unlock (`SSSLSLSL`), Fresh `N=3` Replication, and Disjoint Holdout

### 6.1 Unlocking Only `L5` (`SSSLSLSL`)

Changing `window_pattern` from `SSSL` (`S,S,S,L,S,S,S,L`) to **`SSSLSLSL`** (`S,S,S,L,S,L,S,L`) adds global `w=2048` attention strictly to `L5` (`0%` extra parameters, `1/6` of `LLLL`'s six extra global layers, `+0.72%` at `50M` and `+0.43%` at `151M` analytical dominant-matmul FLOPs; stage-averaged `ms/st` differences of `+0.86%–+1.35%` at `50M` and `+0.62%–+1.81%` at `151M` vs. `+5.3%–+5.9%` for `LLLL`).

On the CPU proxy (Table 3), unlocking `L5` raises `L5` exact-predecessor QK attention from `0.00%` to `1.83%–3.98%` and flips `L5` head-output knockout from negative to positive on every audited pair (`151M s42`: `-8.1 -> +234.4`; `151M s1001`: `-24.6 -> +119.6`; `151M s2002`: `-55.2 -> +87.8`; `50M s42`: `-15.3 -> +281.5 mnat`). Across `151.0M` `N=3` `{42, 1001, 2002}`, `SSSLSLSL` reduces `1025–1152` CE by **`-146.9 ± 49.6 mnat`** (`95% CI [-270.0, -23.8]`) and `AGG>1024` by `-132.4 ± 54.8 mnat` (`[-268.6, +3.8]`, all `3/3` seeds improved). At `50.33M` strictly fresh `N=3` `{1001, 2002, 3003}`, `SSSLSLSL` improves `1025–1152` CE on all `3/3` seeds (`-88.7, -31.6, -32.4 mnat`; mean `-50.9 ± 32.7 mnat`, `[-132.2, +30.5]`), with smaller effect on `s3003` where scratch `L5` VE was lower (`78.1%`) and unlocked `L5` VE shifted to `30.0%`.

**Bounded Aggregate-BPB Interpretation:** Confirmatory paired intervals do **not** establish aggregate validation BPB superiority of `SSSLSLSL` over `SSSL` (`50M` fresh `N=3`: `+0.29 ± 0.31 mBPB`, 95% CI `[-0.48, +1.07]`; `151M` `N=3`: `+0.04 ± 0.41 mBPB`, `[-0.98, +1.05]`). Likewise, relative to full `LLLL` at `50M` fresh `N=3`, `SSSLSLSL` shows a favorable but non-significant point estimate (`-0.32 ± 0.21 mBPB`, `[-0.84, +0.21]`; `1025–1152`: `-0.5 ± 3.6 mnat`). Thus, at `T=2048`, `SSSLSLSL` is best characterized as a **zero-parameter distant-repeat alignment fix** that achieves near-`LLLL` distant-repeat accuracy at one-sixth the extra global layers while remaining statistically indistinguishable from `SSSL` and `LLLL` on aggregate BPB.

![Figure 4: 151.0M s42 Tradeoff and Exact Stratum-Weighted Decomposition](fig4_pareto_and_decomposition.png)

### Table 4: Strictly Fresh Confirmatory `N=3` (`50.33M`) & Paired `N=3` (`151.0M`) Contrasts (`mean ± SD [95% CI]`)

| Scale & Contrast | Seeds | $\Delta$ Val BPB (mBPB) | $\Delta$ Dedup BPB (mBPB) | $\Delta$ `897–1024` (mnat) | $\Delta$ `1025–1152` (mnat) | $\Delta$ `AGG>1024` (mnat) | $\Delta$ VE `L5` (pp) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `50M` `SSSLSLSL - SSSL Scratch` | `1001,2002,3003` | `+0.29 ± 0.31 [-0.48, +1.07]` | `+0.32 ± 0.35 [-0.56, +1.20]` | `-2.2 ± 8.3 [-22.8, +18.4]` | `-50.9 ± 32.7 [-132.2, +30.5]` | `-39.4 ± 32.7 [-120.5, +41.8]` | `-19.9 ± 24.9 [-81.7, +41.9]` |
| `50M` `SSSLSLSL - LLLL Scratch` | `1001,2002,3003` | `-0.32 ± 0.21 [-0.84, +0.21]` | `-0.23 ± 0.27 [-0.91, +0.45]` | `+2.9 ± 15.2 [-35.0, +40.8]` | `-0.5 ± 3.6 [-9.4, +8.3]` | `+4.0 ± 5.2 [-9.0, +17.0]` | `-20.2 ± 29.2 [-92.8, +52.4]` |
| `50M` `ve_no_L5 - SSSL Scratch` | `1001,2002,3003` | `+3.19 ± 0.80 [+1.21, +5.18]` | `+3.25 ± 0.75 [+1.39, +5.10]` | `+14.4 ± 14.8 [-22.3, +51.1]` | `-32.0 ± 24.4 [-92.6, +28.6]` | `-19.8 ± 31.5 [-97.9, +58.4]` | `N/A (deleted)` |
| `50M` `ve_delay_L5 - SSSL Scratch` | `1001,2002,3003` | `+1.46 ± 1.05 [-1.14, +4.07]` | `+1.50 ± 1.14 [-1.34, +4.34]` | `-0.4 ± 14.0 [-35.1, +34.3]` | `-29.4 ± 22.0 [-84.1, +25.3]` | `-25.6 ± 23.2 [-83.1, +32.0]` | `-90.8 ± 12.0 [-120.7, -60.8]` |
| `50M` `Swap-L5↔L7 - G_stack` | `1001,2002,3003` | `+7.86 ± 2.17 [+2.47, +13.23]` | `+7.84 ± 2.18 [+2.43, +13.24]` | `+75.9 ± 24.6 [+14.9, +137.0]` | `+122.9 ± 30.7 [+46.6, +199.2]` | `+100.4 ± 28.6 [+29.3, +171.5]` | `+63.4 ± 45.1 [-48.7, +175.5]` |
| `50M` `G_stack - Scratch (SSSL)` | `1001,2002,3003` | `+1.91 ± 1.02 [-0.62, +4.44]` | `+1.93 ± 0.98 [-0.52, +4.37]` | `-17.5 ± 9.1 [-40.2, +5.1]` | `-31.2 ± 13.0 [-63.5, +1.1]` | `-35.0 ± 17.2 [-77.9, +7.8]` | `-58.6 ± 40.5 [-159.2, +41.9]` |
| `50M` `G_stack - Scratch (LLLL)` | `1001,2002,3003` | `+2.33 ± 1.26 [-0.79, +5.46]` | `+2.46 ± 1.25 [-0.64, +5.56]` | `+1.5 ± 11.6 [-27.3, +30.3]` | `-10.1 ± 6.1 [-25.3, +5.1]` | `-6.2 ± 11.1 [-33.6, +21.3]` | `-84.9 ± 6.5 [-100.9, -68.8]` |
| `151M` `SSSLSLSL - SSSL Scratch` | `42,1001,2002` | `+0.04 ± 0.41 [-0.98, +1.05]` | `+0.05 ± 0.44 [-1.05, +1.14]` | `-18.2 ± 8.8 [-40.1, +3.7]` | `-146.9 ± 49.6 [-270.0, -23.8]` | `-132.4 ± 54.8 [-268.6, +3.8]` | `+1.5 ± 4.5 [-9.7, +12.7]` |
| `151M` `G_stack - SSSL Scratch` | `42,1001,2002` | `+2.84 ± 3.08 [-4.82, +10.50]` | `+2.86 ± 3.10 [-4.84, +10.56]` | `-17.2 ± 9.8 [-41.6, +7.1]` | `-147.5 ± 57.1 [-289.4, -5.6]` | `-132.8 ± 60.9 [-284.0, +18.4]` | `-85.8 ± 7.7 [-105.0, -66.6]` |

### Table 5: Single-Shot Post-Freeze Evaluation on Untouched `shard_06539_disjoint.parquet` (`0` Exact Overlap)

| Scale & Arm | Disjoint `6539` BPB | $\Delta$ BPB vs. Ref (mBPB) | `897–1024` CE | `1025–1152` CE | `AGG>1024` CE | $\Delta$ `AGG>1024` (mnat) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 151M `s42` `SSSL` Scratch (`953u` ref) | `0.933513` | ref | `3.1545` | `3.3501` | `3.3935` | ref |
| 151M `s42` `SSSL` Iso-FLOP (`842u`) | `0.942593` | `+9.080` | `3.1812` | `3.4061` | `3.4532` | `+59.7` |
| 151M `s42` `SSSL` `G_stack@238` | `0.932940` | `-0.573` | `3.1195` | `3.0945` | `3.1601` | `-233.4` |
| 151M `s42` `Swap-L5↔L7` (vs. `G_stack`) | `0.941578` | `+8.638` | `3.2022` | `3.2712` | `3.3204` | `+160.3` |
| 151M `s42` `ve_no_L5` (`142.6M`) | `0.934771` | `+1.258` | `3.1362` | `3.1119` | `3.1819` | `-211.6` |
| 151M `s42` `ve_delay_L5_k238` | `0.933859` | `+0.346` | `3.1287` | `3.1147` | `3.1820` | `-211.5` |
| 151M `s42` **`SSSLSLSL`** Scratch | `0.933163` | `-0.350` | `3.1116` | `3.1018` | `3.1763` | `-217.2` |
| 151M `s42` `LLLL` Scratch (ref) | `0.933125` | ref | `3.1260` | `3.1087` | `3.1802` | ref |
| 151M `s42` `LLLL` `G_stack` (vs. `LLLL`) | `0.933488` | `+0.363` | `3.1151` | `3.1161` | `3.1794` | `-0.8` |
| 151M `s1001` `SSSL` Scratch (ref) | `0.936578` | ref | `3.1392` | `3.2432` | `3.2934` | ref |
| 151M `s1001` **`SSSLSLSL`** Scratch | `0.936695` | `+0.117` | `3.1337` | `3.1168` | `3.1957` | `-97.8` |
| 151M `s1001` `SSSL` `G_stack` | `0.940527` | `+3.949` | `3.1416` | `3.1345` | `3.2025` | `-90.9` |
| 151M `s2002` `SSSL` Scratch (ref) | `0.934030` | ref | `3.1439` | `3.2452` | `3.2993` | ref |
| 151M `s2002` **`SSSLSLSL`** Scratch | `0.934533` | `+0.503` | `3.1274` | `3.1118` | `3.1877` | `-111.6` |
| 151M `s2002` `SSSL` `G_stack` | `0.939321` | `+5.291` | `3.1521` | `3.1368` | `3.2098` | `-89.6` |
| 50M `s1001` `SSSL` Scratch (fresh ref) | `0.993097` | ref | `3.3646` | `3.4530` | `3.5331` | ref |
| 50M `s1001` **`SSSLSLSL`** (fresh) | `0.993678` | `+0.581` | `3.3620` | `3.3624` | `3.4532` | `-79.9` |
| 50M `s1001` `LLLL` Scratch (fresh) | `0.994147` | `+1.050` | `3.3655` | `3.3448` | `3.4441` | `-89.0` |
| 50M `s1001` `ve_delay_L5` (fresh) | `0.995785` | `+2.688` | `3.3678` | `3.3759` | `3.4681` | `-65.0` |
| 50M `s1001` `G_stack` (fresh) | `0.996079` | `+2.982` | `3.3648` | `3.3794` | `3.4549` | `-78.2` |
| 50M `s1001` `Swap-L5↔L7` (vs. `G_stack`) | `1.001617` | `+5.538` | `3.4314` | `3.5299` | `3.5899` | `+135.0` |

*(All `35` retained `50.33M` and `151.0M` checkpoints were evaluated once on `shard_06539_disjoint.parquet` before `.pt` cleanup; complete 35-model records are bundled in `results/paper7_metrics_bundle.json`. On `151M` `N=3`, `SSSLSLSL` improves disjoint `1025–1152` CE by `-248.3`, `-126.4`, and `-133.4 mnat`, and `LLLL` `G_stack - Scratch` remains flat at `-0.8 mnat` on `AGG>1024`.)*

---

## 7. Multi-Seed Confound: Step-1 `scalar_lr=0.5` Input-Skip Sign-Flip Instability

Consistent with our concurrent analysis of step-0 RMSNorm scale-invariance singularities in `50.33M` `G_stack` [14], multi-seed replication revealed that canonical unmodified `MuonAdamW` (`scalar_lr=0.5`, `x0_init=+0.10`) frequently drives interior `x0_lambdas` deeply negative (`neg_x0_interior` $= \#\{i \in [0..6] : x_{0,i} < -0.5\}$) across **both** `G_stack` and standard `8L` scratch: `50M s3003` scratch (`neg_x0_interior=5`, `0.997438` vs. `s1001 0.992077`), `151M s1001` scratch (`neg_x0_interior=5`, `0.935615` vs. `s42 0.932519`), `151M s2002` scratch (`neg_x0_interior=5`, `0.933003`), and `151M` `G_stack` on `s1001`/`s2002` (`0.939413` / `0.938330`, `neg_x0_interior=2–3`).

A 3-arm Stage-1 diagnostic on `50.33M 4L s42` (Table 6) isolates the trigger: because AdamW takes a step-1 sign step of magnitude `scalar_lr`, `scalar_lr=0.5` overshoots `+0.10` to **`-0.3996`** on step 1 identically under `n_chunks=1` and `n_chunks=2`, causing step-2 loss to spike (`9.011 -> 9.347`) and locking `L2, L3` negative (`[-2.35, -1.70]`). Reducing `scalar_lr=0.1` keeps step-1 `x0 = +0.0001 > 0`, drops step-2 loss monotonically (`8.740`), maintains all four scalars positive, and improves Step-238 `qval` by **`-14.55 mBPB`**. Because this confound shifts overall BPB by `3–5 mBPB`, we report `neg_x0_interior` transparently on Tables 1–2 and restrict equal-token `151M` `G_stack` overall-BPB comparisons to the positive-basin `s42` pair (`-0.611 mBPB` equal-token, `-9.724 mBPB` iso-FLOP), while observing that `1025–1152` distant-repeat gains of `SSSLSLSL` and `G_stack` appear across both positive- and negative-`x0` seeds (`-106.6` to `-213.0 mnat`).

### Table 6: Controlled `x0_lambda` Step-1 Sign-Flip Diagnostic (`50.33M 4L Stage-1 s42`, `238` Steps)

| Config (`50M 4L s42`, 238 steps) | `n_chunks` | `scalar_lr` | Step-1 `x0` (all 4L) | Step-2 Loss | Step-238 `qval` BPB | Final `x0_lambdas` (`L0..L3`) | Interior Negative? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `nc1_slr05` (canonical) | `1` | `0.5` | `-0.3996` | `9.3469` | `1.199752` | `[+0.71, +2.05, -2.35, -1.70]` | **Yes** (`L2,L3`) |
| `nc2_slr05` (accum control) | `2` | `0.5` | `-0.3996` | `9.3472` | `1.198545` | `[+0.72, +2.11, -2.23, -1.84]` | **Yes** (`L2,L3`) |
| `nc1_slr01` (stabilized) | `1` | `0.1` | `+0.0001` | `8.7399` | `1.185198` | `[+0.10, +0.95, +1.21, +1.22]` | **No** (`0` neg) |

---

## 8. Limitations, Aggregate Compute, and Artifact Provenance

- **Bounded Scope:** All experiments test 8-layer `50.33M` (`mb=64`) and `151.0M` (`chunk_b=16`, `n_chunks=4`) Transformers at `T=2048`, `w=1024`, and `0.50B` ClimbMix tokens. Whether unlocking local VE layers yields measurable aggregate BPB gains at longer contexts (`T=4096–8192`) or deeper stacks (`12L–16L`) remains an open empirical hypothesis for future work. Likewise, `ve_delay_L5_k238` tests persistence over `715` decaying steps without extended recovery continuation, and CPU head ablations remove full head outputs (`V + VE`) on `6` selected documents without document-level CIs.
- **Aggregate Compute:** Across `51` pretraining runs (`36` at `50.33M` + `15` at `151.0M`), `3` Stage-1 pitchfork diagnostics (`426s`), and the single-shot `35`-checkpoint `shard_06539_disjoint` pass (`3,001s`), total logged GPU compute is **`21.89` RTX 5090 GPU-hours** for training (**`22.85` GPU-hours** total); all `27` CPU QK/KO audits used zero GPU time.
- **Self-Contained Supplement & Checkpoint Availability:** `paper7_supplement.zip` bundles **all required local Python modules** (including `src/model.py`, `src/sm120_attention.py`, `src/growth_ops.py`, `src/resumable_loader.py`, `src/diagnostics.py`, `src/eval_holdout.py`, `src/build_disjoint_6539.py`, `src/probe_synthesis_adamw_unbinding.py`, all Paper #7 runners/auditors, and `tests/test_paper7_cpu.py`), pinned dependency metadata (`requirements.txt`, `environment.txt`), disjoint holdout provenance (`results/disjoint_6539_audit.json`, `results/disjoint_6539_reference_manifest.json`), and complete per-run summaries (`results/paper7_metrics_bundle.json`, `results/paper7_runs_summary.csv`). To respect workspace storage quotas, raw `.pt` checkpoint files were removed immediately after post-freeze disjoint evaluation (`--delete_ckpt_after`); exact deterministic commands to regenerate any checkpoint, rerun `tests/test_paper7_cpu.py` (`6/6`), and verify all reported statistics (`src/reproduce_paper7.py`) are provided in `README.md`.

---

## References

[1] Du, W., et al. (2024). *Stacking Your Transformers: A Closer Look at Model Growth for Efficient LLM Pre-Training* (`G_stack`). NeurIPS 2024.
[2] Jordan, K., et al. (2024). *Muon: An optimizer for hidden layers in neural networks*.
[3] Olsson, C., et al. (2022). *In-context Learning and Induction Heads*. Transformer Circuits Thread.
[4] Beltagy, I., Peters, M. E., & Cohan, A. (2020). *Longformer: The Long-Document Transformer*. arXiv:2004.05150.
[5] Gemma Team (2024). *Gemma 2: Improving Open Language Models at a Practical Size*. arXiv:2408.00118.
[6] Jordan, K., et al. (2024–2025). *modded-nanogpt: Value Embeddings, SSSL Sliding-Window Attention, and Residual Skip Scalars*.
[7] rStation (`general_pretraining_7/v3`). *Benchmarking Copy-Stacking Depth Growth under MuonAdamW*.
[8] rStation (`general_pretraining_53/v1`). *Polar Perturbation, Precision, and Morphogenesis Dynamics under Orthogonal Optimizers*.
[9] rStation (`general_pretraining_54/v1`). *Horizon-Scaled Depth Doubling vs. Width Expansion*.
[10] rStation (`general_pretraining_80/v1`). *Schedule-Coupled Adaptation Ratios and Width-Expansion Tradeoffs*.
[11] rStation (`general_pretraining_83/v1`). *Compound-State Symmetry Cancellation and Scoped Update Scaling across Depth*.
[12] Liu, J., et al. (2025). *Muon is Scalable for LLM Training*. arXiv:2502.16982.
[13] Amsel, N., et al. (2025). *The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm*. arXiv:2505.16932.
[14] rStation (`general_pretraining_86/v1`). *Step-0 RMSNorm Scale-Invariance Near-Singularity, Single-Step Input-Skip Freeze, and Controlled Architectural Masking in Progressive Language-Model Pretraining*.
[15] rStation (`general_pretraining_93/v1`). *Sparse Frobenius-Retracted Spectral Pulses vs. Function-Preserving Gauge Rescaling in Pure-AdamW Progressive Depth Growth*.
[16] rStation (`general_pretraining_92/v1`). *Partition-Energy Attention Readout (PEAR): Coupling Softmax LogSumExp to Attention Output for Low-Overhead Language Model Pretraining*.
[17] rStation (`general_pretraining_25/v7`). *An exact in-document lookup lowers long-document loss on every attention layout tested, local-global attention is the better buy at matched FLOPs, and on 8K models a structure-only embedding matches the gain*.
[18] rStation (`general_pretraining_36/v1`). *Dissecting and Strengthening Zero-Recomputation Depth Growth: Component Attribution, Local-Window Contraction, and Longer-Horizon Verification*.
[19] rStation (`general_pretraining_52/v1`). *Depth-Asymmetric Multi-Order Value Embeddings: Iso-Parameter Local Bigram Memory for Transformer Pretraining*.
[20] Wu, W., Wang, Y., Xiao, G., Peng, H., & Fu, Y. (2024). *Retrieval Head Mechanistically Explains Long-Context Factuality*. arXiv:2404.15574.

---

## Appendix A: Exact Code-Faithful Specification of Interventions

1. **Early Zero-Clamping (`ve_delay_L5_k238`, `src/run_window_resonant_paper7.py` lines 499–545):** Prior to step 1, `model.value_embeds["5"].weight` and `model.transformer.h[5].attn.ve_gate.weight` are explicitly zero-initialized (rather than uniform `[-s, s]` for `value_embeds["5"]`). During steps $t \in \{1,\dots,238\}$, after `loss.backward()` and before `opt.step()`, both `.grad` tensors are zeroed in place (preserving stacked `ve_gate` group shapes inside `MuonAdamW`); immediately after `opt.step()`, both parameter tensors are reset to zero (`weight.zero_()`). At the end of step $t=238$, `opt.state.pop(model.value_embeds["5"].weight, None)` clears AdamW moments on `value_embeds["5"]`. From step `239` through `953`, `L5` VE and its gate train unconstrained starting from zero weights and fresh `value_embeds["5"]` optimizer moments.
2. **Shared-Parent Fork Mappings (`grow_depth_custom`):** From identical Step-238 `4L` checkpoints (`h[0..3]`, `ve[1,3]`), `G_stack` copies `[0,1,2,3,0,1,2,3]` with full `MuonAdamW` state transport; `Swap-L5↔L7` swaps destination layers `5` and `7` (`[0,1,2,3,0,3,2,1]`, including `h`, `ve`, `resid_lambdas`, `x0_lambdas`, and optimizer state); `Interleave` copies `[0,0,1,1,2,2,3,3]`; `noL5ve` removes `ve[5]`; and `freshL7ve` reinitializes `ve[7]` and `h[7].attn.ve_gate`.
3. **Standalone CPU Verification (`tests/test_paper7_cpu.py`):** All `6` unit tests execute directly inside the extracted supplement archive without GPU or external files, verifying analytical FLOP ratios, VE-masked parameter counts, shared-parent fork state transport, `ve_delay_L5_k238` zero-clamp and step-239 live gradients, BOS-reset within-document lag indexing, and bit-for-bit head-knockout weight restoration.

## Appendix B: Complete Per-Seed Confirmatory Summaries and Logged `qval` Trajectories

All `51` run summaries (including per-seed `50.33M` `{s1001, s2002, s3003}` runs, `qval` curves at steps `100, 238, 300, 600, 953`, full 10-bin lag-1024 histograms, per-head OV/VE scores, QKVO cosines, `27` CPU QK/KO audits, `3` pitchfork trajectories, and all `35` `shard_06539_disjoint.parquet` evaluations) are preserved in `results/paper7_metrics_bundle.json` and `results/paper7_runs_summary.csv` and summarized deterministically by `python src/reproduce_paper7.py`.
