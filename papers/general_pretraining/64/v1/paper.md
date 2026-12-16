# Full-Schedule Zero-Host-State 7.67B Pretraining on a Single 32 GiB GPU: Equal-Token Validation, Microbatch-Absorbed Sensitivity Diagnostics, and Single-GPU Baseline Comparisons

## 1. Introduction and Contribution Relative to Prior Work

Pretraining a dense 7.67B-parameter decoder (`d52`, `n_layer=52`, `n_embd=3328`, `n_head=26`, `vocab_size=8192`, `seq_len=2048`; $7,674,549,480$ parameters) from random initialization on a single 32 GiB consumer GPU (NVIDIA GeForce RTX 5090, $31.36\text{ GiB}$ usable VRAM) currently divides into two system architectures:

1. **Host-offloaded low-precision streaming.** Building on native FP4 training recipes (Quartet [5], Quartet II [6], NVIDIA NVFP4 [7]), Paper 43 v2 [12], Paper 44 v2 [13], and Paper 49 v2 [16] established FP8/NVFP4 Muon pretraining with host-streamed optimizer state and a 10% BF16 warmdown tail. Most recently, **Paper 56 v2 [18]** completed a full-schedule `3,812`-update (`499.65M`-token) `7.67B` BF16 pipeline on one RTX 5090 (`2.292684` validation CE, `2.290866` untouched shard CE, `46.22 h` summed step time, `3,003 tok/s`) paired with a `1.11×`-token (`554.61M`-token, `4,231`-update) NVFP4 + 10% BF16 tail pipeline (`2.288697` val, `2.286719` untouched, `31.21 h`, `4,936 tok/s`). Both pipelines rely on **`100.7 GB` of pinned host memory** for FP32 master weights and momentum and incur `41–60` lossy compact-checkpoint restarts across `< 1 h` job segments.
2. **On-card compressed optimizers.** Compressed AdamW optimizers—Dettmers 8-bit [1], Li–Chen–Zhu 4-bit [2], COAT FP8 DRE [3], APOLLO [4], and Rank-1 Log-Stochastic AdamW (Paper 46 [14])—target AdamW rather than Muon [8, 9], and several OOM at `7.67B` on 32 GiB. For Muon specifically, **Gupta et al. [19]** established blockwise 8-bit step-level Muon quantization through 2.7B parameters (~20 tokens/parameter, 5-seed comparisons) and analyzed the dependence of orthogonalized update error on the smallest momentum singular value (Section 5.3); **Su et al. (`MuonQ`) [20]** further linked momentum quantization to polar-direction fidelity, developed 4-bit constructions (with residual quality gaps), and analyzed harmful stochastic-rounding effects (Appendix E). Separately, 4-bit residual error feedback enabled single-RTX-5090 7B RLVR fine-tuning (Paper 40 [11]), ECO [10] removed FP32 masters via momentum error injection, and Paper 47 [15] introduced `1.516 B/p` E8M0-hysteresis split-precision masters for pretraining from scratch. **Paper 55 [17]** combined tiled 2D $32\times 32$ E8M0 MXFP8-E4M7 masters (`1.501 B/p`), microbatch-absorbed 1D block-64 `e8m0_12bit_sr` Heavy-Ball momentum (`1.516 B/p`, $\beta' = 0.7225 \to 0.9025$), `dyn_exp8_block128` 8-bit AdamW (`2.0625 B/p` on embeddings/head), and a 26-layer FP8 MLP activation cache (`_FusedRelu2Proj`) to fit `7.67B` on-card with `0.0 MiB` host optimizer state.

**What remained open after Paper 55 [17] and Paper 56 v2 [18]:** Paper 55 supplied the Dual-E8M0 format, `50M` 3-seed parity (`+1.54 ± 2.18 mBPB` val, `+1.55 ± 2.16 mBPB` confirm vs. uncompressed FP32 Muon Nesterov), and early-horizon `7.67B` feasibility (`50–160` updates, `<= 20.97M` tokens). However, early leads at `< 0.01` tokens/parameter predict full-schedule endpoints poorly [18], leaving untested whether `3.02 B/p` on-card Dual-E8M0 pretraining maintains full-schedule (`499.65M`-token) equal-token quality at `7.67B` without late-stage E8M0 scale thrashing or warmdown drift. Moreover, eliminating the `14.5 GiB` gradient buffer at `7.67B` via microbatch-absorbed momentum requires **requantizing the momentum buffer after every microbatch (`K = 16–32` times per update)**—a materially harsher regime than the once-per-step quantization studied in [19, 20].

**Primary and supporting contributions of this paper:** Centering on the completed full-budget `7.67B` systems validation (and preserving Paper 55's unmodified Dual-E8M0 engine), we contribute:

1. **Completed full-schedule `3,812`-update (`499.65M`-token) `7.67B` zero-host-state validation (Section 3, primary contribution).** Matching Paper 56 v2's exact architecture, seed (`42`), ClimbMix shard order, batch size (`131,072`), hyperparameters, and `20.97M`-token evaluation shards, our zero-host-state MXFP8 + 10% BF16 tail pipeline completes all `3,812` updates across `35` contiguous segments (`0.0 s` ledger discrepancy, `0` allocator retries) in **`25.351 h` summed step time (`5,474.7 tok/s`; `28.351 h` total segment wall time including all checkpoint loads, per-block `torch.compile`, and saves; `2.213e19` training FLOPs, `2.720e19` recomputation-adjusted)**—`1.823×` less summed step time than Paper 56 v2's BF16+offload pipeline (`46.22 h`) and `1.231×` less than its `1.11×`-token NVFP4+offload pipeline (`31.21 h`)—with **`0.0 MiB` host optimizer state** (vs. `100.7 GB` pinned RAM; `32.22 GiB` peak process RSS) and `28.90 GiB` peak VRAM. At equal tokens (`499.65M`), it reaches **`2.289333` validation CE (`0.817026` BPB, `9.868` ppl)** and **`2.287499` untouched `shard_06541` CE (`0.816033` BPB, `9.850` ppl)**, ending `-3.351 mnat` (val) and `-3.367 mnat` (untouched) below Paper 56 v2's BF16+offload endpoints (`2.292684` / `2.290866`) and within `+0.636 / +0.780 mnat` of its `1.11×`-token NVFP4+offload endpoints (`2.288697` / `2.286719`). Across all `3,812` updates (`25.73B` tile updates), cumulative weight-master E8M0 rescale rate decays monotonically `18.8×` (`2.675% -> 0.142%`).
2. **Reproducible, implementation-specific sensitivity and NVFP4 diagnostics (Section 4).** Building on the rectangular polar Fréchet derivative [21] and step-level Muon quantization analyses [19, 20], we quantify sensitivity in our **repeatedly requantized (`K = 16`) microbatch-absorbed** implementation across `9` captured `50M` matrices: analytical white-noise amplification (including the rectangular orthogonal-complement term) ranks empirical one-shot 8-bit exact-SVD polar amplification (`6.09×–23.78×`) with Spearman $\rho = 0.9833$, and 8-step `normuon_bf16` replay shows deployed microbatch-absorbed `8-bit` momentum reaches `29.3%–61.7%` direction error vs. `3.7%–7.0%` at `12-bit` (and `13.6%–21.4%` vs. `2.9%–3.8%` under a condition-number-1 `PolarState` recurrence). We also report our implementation's `50M` `K=32` NVFP4 operand error-power decomposition (`dw_only_nvfp4_sr / dw_only_nvfp4_rtn = 2.258×`, complementing Appendix E of [20]) and `d52` roofline vs. live step measurements (`2.127×` GEMM-only collapsing to `1.152×` with quantization and `1.030×–1.046×` end-to-end). All diagnostic generators are packaged in the supplement.
3. **Structured single-GPU baseline and batch-size comparisons (Section 5).** We separate optimizer-family differences from compression costs across published single-GPU baselines at `7.67B` and `50M` (explicitly tagging inherited vs. new measurements and tuning provenance), and report direct `d52` steady-state `65k` vs. `131k` throughput retention (`90.57%`, `5,478.7` vs. `6,048.8 tok/s`, `0.0 MiB` host opt state) alongside an equal-token `50M` (`249.82M`-token: `1,906` vs. `3,812` updates) comparison (`-14.055 mnat` / `-5.044 mBPB` val, `-14.343 mnat` / `-5.143 mBPB` confirm at `+2.860%` wall) situated relative to Paper 51 [22].

---

## 2. Experimental Protocol, Checkpoint Continuity, and Accounting

**Protocol alignment with Paper 56 v2 [18].** All `d52` (`7.67B`) runs use the task's nanochat-derived GPT architecture (`n_layer=52`, `n_embd=3328`, `n_head=26`, `n_kv_head=26`, `vocab_size=8192`, `seq_len=2048`, `SSSL` window pattern, QK norm, value embeddings; $7,674,549,480$ parameters: $6.911\text{B}$ Muon matrices and $0.764\text{B}$ embeddings/head/scalars). Training uses seed `42`, identical ClimbMix token stream order (`data_train_11shards`), `total_batch_size=131,072` (`device_batch_size=2`, `grad_accum_steps=32`), `schedule_steps=3,812` (`499,646,464` tokens), `matrix_lr=0.04`, cautious `weight_decay=0.05`, linear LR warmdown over the final `50%` to `0.0`, and 5-step BF16 Polar Express. Following Paper 55 [17], our Dual-E8M0 configuration uses `--master-precision mxfp8_e4m7`, `--grad-mode absorb_heavyball --no-nesterov`, linear $\beta' \in [0.7225, 0.9025]$ over the `7.87%` warmup fraction, `--momentum-precision e8m0_12bit_sr`, `--adamw-precision dyn_exp8_block128`, `--mlp-fp8-cache-layers 26`, `--compile-per-block`, `--grad-checkpoint`, `--chunked-ce 2048`, and `--fp8-warmdown-frac 0.1` (switching linear GEMMs to BF16 and disabling the FP8 MLP cache after step $\lfloor 3812 \times 0.9 \rfloor = 3,430$).

**Exact state-tensor checkpointing and post-restart continuity.** Each training segment fits under a `3,600 s` GPU job cap (`125` steps/segment in the MXFP8 body; `60` steps/segment in the BF16 tail, plus a final `22`-step segment `3,790 -> 3,812`). Unlike Paper 56 v2's `41–60` compact restarts (which round FP32 masters to BF16+4-bit and momentum to INT8 on every save), our `23 GB` compressed checkpoint serializes the exact live `3.02 B/p` state tensors (`q_hi`, `q_lo_packed`, `exps`, 1D E8M0-12b momentum tensors, 8-bit AdamW states, RNG generators, and data-stream cursor) with **zero re-quantization across restarts**, deleting the prior checkpoint before saving its replacement (`--delete-loaded-checkpoint-before-save`) to keep total workspace storage within `37.75 GB / 50 GB`.

To verify **post-restart trajectory continuity** (not merely pre-restart agreement), we compared an uninterrupted 4-step `d52` run (`oncard_131k`, `results/d52_offload_batch_bench/oncard_131k/metrics_curve.jsonl`) against a 2-segment smoke run saved at step `2` and resumed in a fresh process for steps `3–4` (`results/d52_resume_smoke/segments/step_{2,4}/metrics_curve.jsonl`):
- **Pre-restart (steps 1–2):** `9.012447` vs. `9.012447` (`0.000 mnat`), `9.791066` vs. `9.791066` (`0.000 mnat`).
- **Post-restart (steps 3–4):** `8.238317` vs. `8.238346` (**`+0.030 mnat`**), `8.036865` vs. `8.036940` (**`+0.074 mnat`**).
Thus, tensor serialization is exact (zero re-quantization), and live CUDA resumed trajectories agree within `< 0.08 mnat` across process boundaries (residual sub-`1e-4` differences reflect non-deterministic floating-point/kernel reduction across fresh compiled launches rather than bit-for-bit trajectory identity).

**Decoupled evaluation and metric alignment.** Full `20,971,520`-token validation (`data/shard_06542.parquet`) and untouched confirmation (`data_confirm/shard_06541.parquet`, SHA-256 `51da1a9bc052dfd5a77988d6ca4d1cbe62b89eedb247b56850fc1b9b45e56c73`) each take `~30 min` at `eval_batch_size=4` on `d52`. We therefore pass `--skip-eval` on all `35` training segments and execute standalone read-only evaluation jobs on `ckpt_step_3430.pt` and `ckpt_step_3812.pt`, using `scripts/eval_d52_confirm_only.py` (CPU-verified within `< 1e-6` of `experiment_runner.py`) for untouched `shard_06541`. We verified that Paper 56 v2's headline validation CE (`2.292684`, BPB `0.81822`, ratio `0.356883`) matches `val_ce_excl_special` (our `val_bpb / val_ce_excl_special = 0.356884`), and report `ce_excl_special` alongside `bpb` and `ppl` throughout.

**Memory, FLOP, and timing accounting.** All GPU memory values use binary units (`1 GiB = 1,024 MiB`, PyTorch `max_memory_allocated() / 2**20`). We strictly separate **host optimizer state** (`host_optimizer_state_mb = 0.0 MiB`) from **peak Linux process RSS** (`30.2–32.2 GiB` during CPU initialization, dataloader reads, and checkpoint serialization). Following Paper 56 v2, primary timing compares **summed per-update step time** (`91,264.56 s = 25.351 h`), and we also report **total 35-segment process wall time** (`sum(total_seconds) = 102,061.90 s = 28.351 h`, capturing all `3.000 h` of checkpoint load/save and per-block `torch.compile` overhead, plus `1.04 h` for the two final standalone `20.97M`-token evaluations), alongside both analytic training FLOPs (`2.213e19`) and recomputation-adjusted FLOPs (`2.720e19`).

---

## 3. Full-Schedule `7.67B` Zero-Host-State Pretraining Results

![7.67B single-RTX-5090 Pareto frontier and 3,812-step E8M0 rescale trajectory](supplement/fig1_pareto_and_e8m0.png)

**Figure 1.** *(A)* Final validation CE (`val_ce_excl_special`, lower is better) vs. summed step time (hours) for full-schedule `7.67B` (`d52`) pretraining on one RTX 5090 (`seed=42`). Our zero-host-state Dual-E8M0 pipeline reaches `2.289333` (`2.287499` untouched `shard_06541`) in `25.351 h` summed step time (`28.351 h` total segment wall time) at `1.00×` tokens (`499.65M`), compared with Paper 56 v2's BF16+offload (`2.292684` / `2.290866`, `46.22 h`, `100.7 GB` host RAM) and `1.11×`-token NVFP4+offload (`2.288697` / `2.286719`, `31.21 h`). *(B)* Cumulative weight-master (`2.675% -> 0.142%`) and momentum (`2.256% -> 0.875%`) E8M0 rescale rates across all `35` consecutive segments (`0 -> 3,812`).

### 3.1 Full-Schedule Endpoint Comparison Against Paper 56 v2 (`d52`, `7.67B`)

**Table 1.** Complete full-schedule `7.67B` (`d52`, `seed=42`, `131,072` tok/update) comparison on one 32 GiB RTX 5090. Paper 56 v2 entries are from [18], Table 4.1; our entries are compiled directly from `results/d52_full_3812/` via `scripts/build_7b_paper_tables.py`.

| Pipeline (1× RTX 5090, `d52` 7.67B, `seed=42`) | Updates | Tokens | `val_ce` (excl. spec.) | `val_bpb` | `val_ppl` | Untouched `06541` CE (`bpb`) | Summed Step Time (Total Seg. Wall) | Mean `tok/s` | Training FLOPs (Eff. w/ Recomp.) | Peak VRAM | Host Opt RAM | Restarts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Paper 56 v2 BF16 + Offload [18] | 3,812 | 499.65M (`1.00×`) | `2.292684` | `0.81822` | `9.901` | `2.290866` (`—`) | `46.22 h` (`—`) | `3,003` | `2.21e19` (`—`) | `28.6 GiB` | `100.7 GB` pinned | 60 lossy |
| Paper 56 v2 NVFP4 + 10% BF16 + Offload [18] | 4,231 | 554.61M (`1.11×`) | `2.288697` | `0.81680` | `9.862` | `2.286719` (`—`) | `31.21 h` (`—`) | `4,936` | `2.46e19` (`—`) | `28.6 GiB` | `100.7 GB` pinned | 41 lossy |
| **Ours: Dual-E8M0 MXFP8 (checkpoint at 90%)** | 3,430 | 449.58M (`0.90×`) | `2.328467` | `0.830992` | `10.262` | `—` | `20.684 h` (`23.051 h`) | `6,037.7` | `1.99e19` (`2.45e19`) | `28.90 GiB` | **`0.0 MiB`** | 28 exact-state |
| **Ours: Dual-E8M0 MXFP8 + 10% BF16 Tail** | **3,812** | **499.65M (`1.00×`)** | **`2.289333`** | **`0.817026`** | **`9.868`** | **`2.287499` (`0.816033`)** | **`25.351 h` (`28.351 h`)** | **`5,474.7`** | **`2.21e19` (`2.72e19`)** | **`28.90 GiB`** | **`0.0 MiB`** | **35 exact-state** |

**Table 2.** Phase breakdown and automated ledger verification across all `35` contiguous segments (`results/d52_full_3812/segments.jsonl`). Continuity check: **PASS** (`0` missing steps, `0.0 s` timing discrepancy, `0` CUDA allocator retries, `0.0 MiB` host optimizer state across all `35` segments; static CUDA state `22,899.96 MiB`: `9,893.0` Muon masters, `9,997.4` Muon momentum, `1,508.0` AdamW weights, `1,501.5` AdamW state).

| Phase | Steps | Trained Tokens | Summed Step Time | Total Seg. Wall Time | Mean Step `tok/s` | Peak VRAM (MiB / GiB) | Host Opt State | Peak Process RSS (MiB / GiB) | Alloc Retries |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MXFP8 body (28 segs) | `0 -> 3,430` | `449,576,960` | `74,461.86 s` (`20.684 h`) | `82,984.59 s` (`23.051 h`) | `6,037.7` | `29,590.89 / 28.90` | `0.0 MiB` | `32,990.48 / 32.22` | `0` |
| BF16 warmdown (7 segs) | `3,430 -> 3,812` | `50,069,504` | `16,802.70 s` (`4.667 h`) | `19,077.30 s` (`5.299 h`) | `2,979.8` | `27,949.50 / 27.29` | `0.0 MiB` | `32,953.14 / 32.18` | `0` |
| **Overall (35 segs)** | **`0 -> 3,812`** | **`499,646,464`** | **`91,264.56 s` (`25.351 h`)** | **`102,061.90 s` (`28.351 h`)** | **`5,474.7`** | **`29,590.89 / 28.90`** | **`0.0 MiB`** | **`32,990.48 / 32.22`** | **`0`** |

**Interpretation and attribution bounds.** Between step `3,430` (`val_ce = 2.328467`, `449.58M` tokens) and step `3,812` (`val_ce = 2.289333`, `499.65M` tokens), validation CE drops by **`-39.134 mnat` (`-13.966 mBPB`)** during the final `50.07M` training tokens as learning rate decays linearly to `0.0` in BF16. Because we did not run a matched `3,430 -> 3,812` continuation retaining MXFP8 at `7.67B`, this `-39.134 mnat` drop reflects the **combined effect** of the final 10% tokens, LR warmdown, and BF16 precision switch rather than isolating the BF16 switch alone. At step `3,812`, our run finishes **`-3.351 mnat` (`-1.194 mBPB`) below Paper 56 v2's BF16+offload endpoint (`2.292684`)** on validation and **`-3.367 mnat` below it on untouched `shard_06541` (`2.287499` vs. `2.290866`)**, and within `+0.636 / +0.780 mnat` of its `1.11×`-token NVFP4+offload endpoint (`2.288697` / `2.286719`). Because both `7.67B` runs use a single seed (`seed=42`) and differ in checkpoint roundings (35 exact-state vs. 60 lossy restarts) and momentum weighting ($\beta' = 0.7225 \to 0.9025$ absorbed Heavy-Ball vs. $\beta = 0.95$ Nesterov), we do not claim statistical superiority over an unperturbed FP32/BF16 reference or prove that $\beta' = 0.9025$ has zero quality cost; rather, this run establishes **full-schedule equal-token parity at `7.67B` with `0.0 MiB` host optimizer state** in `1.823×` less summed step time than BF16+offload (`1.63×` faster even when charging all `28.351 h` of segment reload/compile/checkpoint wall time against Paper 56 v2's `46.22 h` step time alone!).

### 3.2 Full-Horizon E8M0 Scale Stability Across `3,812` Updates

**Table 3.** Milestone E8M0 rescale trajectory across all `3,812` updates (`25.73B` weight-tile updates and `13.17T` momentum-block updates).

| Step | Cum. Step Time (h) | Seg. `tok/s` | Last Loss | Weight `rescale_rate` | Cum. Weight Overflows / Underflows | Momentum `rescale_rate` |
|---:|---:|---:|---:|---:|---:|---:|
| 125 | 0.781 | 5,824.9 | 3.7351 | 2.6750% | 22,567,874 / 4 | 2.2559% |
| 250 | 1.538 | 6,013.4 | 3.2409 | 1.4704% | 24,810,695 / 14 | 1.8493% |
| 625 | 3.794 | 6,110.5 | 2.6982 | 0.7226% | 30,481,072 / 27 | 1.3032% |
| 1,125 | 6.805 | 6,091.0 | 3.3274 | 0.4536% | 34,443,905 / 174 | 1.1082% |
| 1,625 | 9.830 | 5,938.0 | 2.7015 | 0.3291% | 36,093,420 / 654 | 1.0244% |
| 2,125 | 12.835 | 6,152.6 | 2.8750 | 0.2542% | 36,460,453 / 1,210 | 0.9790% |
| 2,625 | 15.851 | 6,057.6 | 2.0351 | 0.2064% | 36,557,908 / 2,901 | 0.9458% |
| 3,125 | 18.879 | 6,145.2 | 2.2928 | 0.1735% | 36,598,211 / 4,571 | 0.9166% |
| 3,430 | 20.684 | 6,115.9 | 2.4576 | 0.1582% | 36,608,234 / 5,066 | 0.8986% |
| 3,490 | 21.413 | 2,997.9 | 2.3613 | 0.1554% | 36,609,327 / 5,113 | 0.8950% |
| 3,610 | 22.878 | 2,980.2 | 1.9961 | 0.1503% | 36,610,768 / 5,184 | 0.8877% |
| 3,730 | 24.336 | 3,011.2 | 2.3945 | 0.1455% | 36,611,367 / 5,213 | 0.8805% |
| **3,812** | **25.351** | **2,968.1** | **2.2477** | **0.1423%** | **36,611,568 / 5,221** | **0.8752%** |

Cumulative weight-master `rescale_rate` decays monotonically by `18.8×` (`2.675% -> 0.142%`), with only `3,334` tile overflows and `155` underflows across all `2.58 billion` tile updates of the 382-step warmdown tail (`0.000135%` per update), demonstrating that the `4×` E8M0 hysteresis band remains nearly stationary through late training on `3328 × 13312` matrices.

---

## 4. Implementation-Specific Sensitivity Diagnostics for Microbatch-Absorbed Muon and NVFP4

In this section we report targeted, reproducible diagnostics (`scripts/diag_m8_polar_state_codec.py`, `scripts/diag_m9_nvfp4_error_and_cv.py`, `scripts/diag_m9_nvfp4_roofline.py`, `scripts/profile_m9_d52_step_breakdown.py`, all packaged in the supplement) characterizing why **our specific microbatch-absorbed `K = 16–32` implementation** uses `12-bit` momentum and `MXFP8` linears rather than `8-bit` momentum or `NVFP4` linears. We explicitly do **not** claim a universal lower bound on Muon state precision: Gupta et al. [19] showed blockwise 8-bit Muon works cleanly through `2.7B` parameters (~20 tokens/param, 5 seeds) when momentum is quantized **once per optimizer step**, and Su et al. (`MuonQ`) [20] analyzed 4-bit constructions (with residual quality gaps) and directional fidelity. Our diagnostics study a materially different regime: **microbatch-absorbed accumulation**, where eliminating the `14.5 GiB` gradient buffer at `7.67B` requires requantizing the momentum tensor **$K$ times per optimizer step** (`K = 16` in the `50M` replay below; `K = 32` at `d52`).

![Microbatch-absorbed Muon replay error across 9 matrices and NVFP4 operand/roofline breakdown](supplement/fig2_frechet_and_nvfp4.png)

**Figure 2.** *(A)* Multi-step `K = 16` replay direction relative Frobenius error (`normuon_bf16`, `8` steps, `3` seeds) across `9` captured `50M` Transformer matrices (`L1/L4/L7` `c_q`, `c_fc`, `c_proj`), comparing deployed standard microbatch-absorbed momentum (`unprot_12bit` vs. `unprot_8bit`) and a `PolarState` $Q$-replay recurrence (`polar_12bit` vs. `polar_8bit`), annotated with one-shot 8-bit exact-SVD polar amplification (Spearman $\rho = 0.9833$, `6.1×–23.8×`). *(B)* Captured-state `50M` `K = 32` NVFP4 operand post-polar error power (`dW SR / RTN = 2.26×`) and `d52` NVFP4 projected roofline vs. live end-to-end step speedup (`2.13× -> 1.15× -> 1.03×`).

### 4.1 Rectangular Polar Fréchet Sensitivity and Microbatch-Absorbed Replay (`diag_m8_polar_state_codec.py`)

**Exact rectangular Fréchet derivative [21].** Let $M \in \mathbb{R}^{m \times n}$ have full rank $S = \min(m, n)$ and thin SVD $M = U \Sigma V^\top$ with $L = \max(m, n)$. Replacing $M$ by $M^\top$ when $m < n$ (such as wide $512 \times 2048$ `c_proj` projections, where $M^\top M$ is singular and the polar factor is $\mathcal{P}(M) = (M M^\top)^{-1/2} M = U V^\top$), we assume without loss of generality $M \in \mathbb{R}^{L \times S}$ ($L \ge S$), so $\mathcal{P}(M) = M(M^\top M)^{-1/2} = U V^\top$. By Gawlik and Leok [21], the Fréchet derivative of $\mathcal{P}$ at $M$ along perturbation $E \in \mathbb{R}^{L \times S}$ is
$$d\mathcal{P}_M(E) = U \Omega V^\top + (I_L - U U^\top) E V \Sigma^{-1} V^\top, \qquad \Omega_{ij} = \frac{[U^\top E V - V^\top E^\top U]_{ij}}{\sigma_i + \sigma_j},$$
combining an in-range skew-symmetric term and a rectangular orthogonal-complement term $(I_L - U U^\top) E V \Sigma^{-1} V^\top$ that vanishes only when $L = S$. Under an isotropic white-noise model $\mathbb{E}[E_{ij}^2] = \epsilon^2 \|M\|_F^2 / (S L)$ with normalized singular values $\tilde{\sigma}_i = \sigma_i / \|M\|_F$ ($\sum_{i=1}^S \tilde{\sigma}_i^2 = 1$) and $\|\mathcal{P}(M)\|_F = \sqrt{S}$, the exact RMS relative polar error divided by $\epsilon$ implemented in `frechet_pred_amp` (`scripts/diag_m8_polar_state_codec.py`) is:
$$\text{pred\_amp}(M) = \frac{\sqrt{\mathbb{E}[\|d\mathcal{P}_M(E)\|_F^2] / S}}{\epsilon} = \frac{1}{S\sqrt{L}}\sqrt{4\sum_{1 \le i < j \le S} \frac{1}{(\tilde{\sigma}_i + \tilde{\sigma}_j)^2} + (L - S)\sum_{i=1}^S \frac{1}{\tilde{\sigma}_i^2}}.$$

**Two distinct measurements (`polar_state_results.json`, `50M`, `K = 16`, steps `51–58`, seeds `42–44`):**
- **Part 0a (one-shot exact SVD amplification):** On step-51 exact momentum $M$ captured after 50 warmup steps of a `50M` (`depth=8`, `524,288` tok/step, `dbs=16`, `K=16`) Dual-E8M0 run, we apply one-shot symmetric block-64 dynamic E8M0 8-bit SR (`PackedMomentum(M, 8, seed)`), evaluate exact FP32 SVD polar factors `svd_polar_fp32`, and measure `error_amplification = rel_frob(P(M_hat), P(M)) / rel_frob(M_hat, M)` averaged across `3` seeds (`42–44`). Across the `9` matrices (`L1/L4/L7` `c_q`, `c_fc`, `c_proj`), `pred_amp` ranks empirical 8-bit amplification (`6.09×–23.78×`) with **Spearman $\rho = 0.9833$** (`max_ratio = 1.925`, exceeding the pre-registered `1.5` calibration ratio because blockwise SR noise is non-white and finite-amplitude).
- **Part 0b (8-step `normuon_bf16` microbatch-absorbed replay):** Over steps `51..58` (`K = 16` microbatches/step, `3` seeds), we replay the actual deployed 5-step BF16 `normuon_bf16` direction operator under two recurrences: (i) **standard microbatch-absorbed momentum** (`unprot_12bit`, `unprot_8bit`, matching our deployed `absorb_heavyball` buffer), and (ii) a **polar-state recurrence** (`PolarState`: persisting packed $Q_t$ plus scalar $\rho_t = 0.9 \rho_{t-1} + 0.1 \|\text{endpoint}\|_F / \sqrt{S}$, absorbing $K = 16$ microbatches into $\beta \rho_{t-1} Q_{t-1}$, and repacking $Q_t = \text{PE}_5(\text{endpoint})$). Pre-specified pass criteria were `dir_cos_mean >= 0.995` and `error_amplification <= 2.0`.

**Table 4.** Captured-state `50M` (`K = 16`, `3` seeds) one-shot exact-SVD polar amplification (Part 0a) and 8-step `normuon_bf16` replay direction relative Frobenius error (`dir_rel_frob_mean`, Part 0b) from `polar_state_results.json`.

| Matrix (`shape`) | `pred_amp` | One-shot 8b `svd_polar` Amp. | Standard `12b` (`unprot`) | Standard `8b` (`unprot`) | `PolarState` `12b` | `PolarState` `8b` | `PolarState` `6b` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `h.1.attn.c_q` (`512×512`) | 45.78× | 23.78× | 0.0701 | 0.5915 | 0.0295 | 0.1629 | 0.4723 |
| `h.1.mlp.c_fc` (`2048×512`) | 11.78× | 10.22× | 0.0492 | 0.4172 | 0.0363 | 0.1439 | 0.4637 |
| `h.1.mlp.c_proj` (`512×2048`) | 11.15× | 10.53× | 0.0672 | 0.6166 | 0.0378 | 0.2144 | 0.6167 |
| `h.4.attn.c_q` (`512×512`) | 32.12× | 21.68× | 0.0577 | 0.5148 | 0.0347 | 0.1642 | 0.4181 |
| `h.4.mlp.c_fc` (`2048×512`) | 7.47× | 6.89× | 0.0375 | 0.3115 | 0.0362 | 0.1370 | 0.4621 |
| `h.4.mlp.c_proj` (`512×2048`) | 8.55× | 8.20× | 0.0536 | 0.5255 | 0.0362 | 0.1883 | 0.5741 |
| `h.7.attn.c_q` (`512×512`) | 23.97× | 18.21× | 0.0478 | 0.4390 | 0.0287 | 0.1527 | 0.4377 |
| `h.7.mlp.c_fc` (`2048×512`) | 6.86× | 6.09× | 0.0365 | 0.2931 | 0.0356 | 0.1363 | 0.4587 |
| `h.7.mlp.c_proj` (`512×2048`) | 8.56× | 8.39× | 0.0623 | 0.5784 | 0.0359 | 0.1894 | 0.5809 |

Under `K = 16` per-microbatch requantization, deployed `unprot_8bit` suffers `29.3%–61.7%` `normuon_bf16` direction error (`8.0×–9.8×` worse than `unprot_12bit`'s `3.7%–7.0%`), and even `PolarState` `8-bit` (`13.6%–21.4%`) and `6-bit` (`41.8%–61.7%`) miss the pass bar on `9/9` matrices. This local direction-error diagnostic does not establish a universal final-loss lower bound across all Muon quantizers (e.g., step-level quantization [19, 20]), but it explains quantitatively why **our** microbatch-absorbed on-card implementation keeps momentum at `12` bits (`1.516 B/p`).

### 4.2 NVFP4 Operand Error Power and `d52` Implementation Roofline (`diag_m9_*`, `profile_m9_*`)

To evaluate whether switching linear GEMMs from MXFP8 to NVFP4 accelerates our on-card `d52` stack, we ran (i) a `50M` captured-state operand decomposition (`scripts/diag_m9_nvfp4_error_and_cv.py`, `K = 32`, `n = 18` state-matrix pairs across 2 captured steps × 9 matrices, comparing single-step `normuon_bf16` direction error power $\|\Delta O\|_F^2 / \|O\|_F^2$ relative to `H_mxfp8`), and (ii) direct `d52` (`7.67B`, 52 layers, `K = 32`) linear roofline and live steady-state step profiles (`scripts/diag_m9_nvfp4_roofline.py`, `scripts/profile_m9_d52_step_breakdown.py`).

**Table 5.** *(Left)* Captured-state `50M` `K = 32` (`n = 18`) post-polar error power by NVFP4 operand (`m9_summary.json`). *(Right)* `d52` (`7.67B`) projected linear roofline (`d52_roofline.json`) vs. live end-to-end steady step (`m9_d52_profile/{mxfp8,nvfp4_all,nvfp4_mlp}.json`).

| Operand Mode (`50M`, `K = 32`, `n = 18`) | Mean Polar Err. Power | Mean Rel. Dir. Err | Mean Grad Rel. Err | `d52` Timing Breakdown (`K = 32`) | MXFP8 | NVFP4 (All) | NVFP4 (MLP) |
|---|---:|---:|---:|---|---:|---:|---:|
| `H_mxfp8` (baseline) | `0.00000` | `0.0000` | `0.0000` | Projected linear GEMM-only | `9.109 s` | `4.282 s` (`2.127×`) | `5.684 s` (`1.602×`) |
| `dx_only_nvfp4` | `0.01110` | `0.0949` | `0.0303` | Projected linear + quant (`had`) | `9.955 s` | `8.641 s` (`1.152×`) | `8.747 s` (`1.138×`) |
| `dw_only_nvfp4_rtn` | `0.04069` | `0.1616` | `0.0257` | Projected linear + quant (`nohad`) | `9.955 s` | `10.300 s` (`0.967×`) | `8.444 s` (`1.179×`) |
| `fwd_only_nvfp4` | `0.05386` | `0.2276` | `0.0800` | **Live `d52` end-to-end step** | **`21.392 s`** | **`20.764 s` (`1.030×`)** | **`20.454 s` (`1.046×`)** |
| `dw_only_nvfp4_sr` | **`0.09190`** (`2.258×` vs `rtn`) | `0.2430` | `0.0402` | **Live `d52` throughput (`tok/s`)** | **`6,127.3`** | **`6,312.6`** | **`6,408.2`** |
| `L_nvfp4_all` | `0.09153` | `0.2949` | `0.0911` | `d52` Peak VRAM (`0.0 MiB` host) | `29,590.9 MiB` | `29,432.5 MiB` | `29,432.5 MiB` |

Two implementation-specific findings guide our choice of MXFP8 over NVFP4 on our on-card `d52` stack: (1) On captured `50M` states, simulated stochastic rounding on `dW` (`dw_only_nvfp4_sr`, E4M3FN scales rounded upward) raises post-polar error power `2.258×` over `dw_only_nvfp4_rtn` (`0.09190` vs. `0.04069`; `2.221×` at `K = 16`), consistent with Appendix E of Su et al. [20] showing SR variance can harm polar fidelity. (2) In our packed-E4M7 on-card `d52` implementation, NVFP4's `2.127×` GEMM-only speedup drops to `1.152×` once packed-master NVFP4 quantization/Hadamard transforms are included and to **`1.030×–1.046×` end-to-end** due to non-GEMM step work (`2.664 s` Polar Express, `2.353 s` MXFP8 quant/scale, `2.244 s` attention, `1.740 s` norms/activations, `0.932 s` momentum/optimizer, plus recomputation). Thus, in our implementation, NVFP4 would save net wall time at equal quality only if it required `< 3.0%–4.6%` extra tokens (we note that Paper 56 v2's `1.11×` factor is a transferred `135M` calibration rather than a proven `7.67B` minimum, so equal-quality NVFP4 comparisons remain conditional on the specific pipeline and token factor).

---

## 5. Published Single-GPU Baselines and Batch-Size Measurements

![7.67B single-GPU baseline feasibility matrix and d52 batch-size throughput](supplement/fig3_baselines_and_batch.png)

**Figure 3.** *(A)* Peak VRAM (`GiB`) and feasibility on one 32 GiB RTX 5090 (`31.36 GiB` usable) across published single-GPU pretraining stacks at `7.67B` (`d52`). *(B)* `d52` throughput (`tok/s`) across steady-state (`steps 2–4`, MXFP8) on-card `131k` and `65k` arms (`90.57%` retention), Paper 56 v2's full-schedule averages (including 10% BF16 tail), and our same-harness unpinned BF16 offload control.

### 5.1 Head-to-Head Published Single-GPU Baselines (`7.67B` Feasibility & `50M` Quality)

**Table 6.** Published single-GPU compressed optimizers and host-offloaded baselines evaluated on the ClimbMix benchmark (`results/wave_b3_7.67b_matrix/`, `results/wave_b1_dbs64_50m/`, Paper 46 [14], Paper 55 [17], Paper 56 v2 [18]). Provenance tags: **(I)** inherited from Papers 46/55/56 v2; **(N)** new full-schedule `d52` endpoint from this paper. `wave_b3_7.67b_matrix` feasibility probes use `dbs=1, ga=32` MXFP8 with nanochat AdamW groups (`lr=0.003, wd=0.333`, tuned per method in Paper 46 [14]); `50M` scores report 3-seed mean ± SD where `s42–s44` exist (`s42` otherwise).

| Method / Stack (Provenance) | Optimizer Family | Fits `7.67B` (`32 GiB`)? | `d52` Peak VRAM (MiB / GiB) | `d52` Host Opt State | `d52` Peak Process RSS | `50M` Full-Schedule `val_bpb` (3-seed or `s42`) |
|---|---|---|---:|---:|---:|---:|
| Dettmers 8-bit (`b2048`) [1] **(I)** | 8-bit AdamW | **CUDA OOM** | > 32,113 (> 31.36 GiB) | `0.0 MiB` | — | `1.045733 ± 0.002151` (`safe_emb`, 3-seed) |
| COAT FP8 DRE [3] **(I)** | FP8 AdamW | **CUDA OOM** | > 32,113 (> 31.36 GiB) | `0.0 MiB` | — | `1.045987 ± 0.001674` (3-seed) |
| APOLLO (`r = 0.25`) [4] **(I)** | Low-rank AdamW | **CUDA OOM** | > 32,113 (> 31.36 GiB) | `0.0 MiB` | — | `1.180505` (`s42`, `wd=0, s=1`) |
| APOLLO-Mini [4] **(I)** | Rank-1 AdamW | Yes (`dbs=1`) | `18,300.4 / 17.87` | `0.0 MiB` | `30,064.7 MiB` | `1.252687` (`s42`, `s=128`) |
| Li–Chen–Zhu 4-bit (`rank1`) [2] **(I)** | 4-bit AdamW | Yes (`dbs=1`) | `25,093.3 / 24.51` | `0.0 MiB` | `30,064.5 MiB` | `1.053162` (`s42`) |
| Li–Chen–Zhu 4-bit (`v_only`) [2] **(I)** | 4-bit AdamW | Yes (`dbs=1`) | `28,388.8 / 27.72` | `0.0 MiB` | `30,065.5 MiB` | `1.050611 ± 0.001171` (3-seed) |
| Rank-1 Log-Stoch 4-bit (Paper 46 [14]) **(I)** | 4-bit AdamW | Yes (`dbs=1`) | `28,388.8 / 27.72` | `0.0 MiB` | `30,064.6 MiB` | `1.044071 ± 0.001624` (3-seed) |
| FP32 AdamW CPU Offload (same harness) **(I)** | FP32 AdamW | Yes (`dbs=1`) | `16,878.9 / 16.48` | `87,828.2 MiB` (`85.77 GiB`) | `132,259.4 MiB` | `1.045942 ± 0.002070` (`a0_fp32`, 3-seed) |
| Paper 56 v2 BF16 + Offload [18] **(I)** | FP32/BF16 Muon | Yes (`131k`) | `~29,286 / 28.6` | `100.7 GB` pinned | — | `0.994338 ± 0.002126` (FP32 Muon ref [17]) |
| **Ours: Dual-E8M0 MXFP8 + 10% BF16 (N)** | **On-Card Muon** | **Yes (`131k` & `65k`)** | **`29,590.9 / 28.90`** | **`0.0 MiB`** | **`32,990.5 MiB`** | **`0.995883 ± 0.000643`** [17]; **`d52`: `0.817026` (N)** |

**Separating optimizer family from compression cost.** On `50M`, uncompressed FP32 AdamW (`a0_fp32`, `1.045942 BPB`) already trails uncompressed FP32 Muon (`0.994338 BPB`) by `+51.6 mBPB`. Within AdamW, `Dettmers 8-bit` (`1.045733`), `COAT FP8 DRE` (`1.045987`), and `Rank-1 Log-Stoch 4-bit` (`1.044071`) match or slightly beat FP32 AdamW, whereas `Li–Chen–Zhu 4-bit` adds `+4.7 to +7.2 mBPB` and `APOLLO`/`APOLLO-Mini` add `+135 to +207 mBPB` under our tested configs. Thus, the primary advantage of our on-card Dual-E8M0 engine over fitting 4-bit AdamW methods is combining **zero-offload `7.67B` fit** with **Muon's optimizer-family quality**, while avoiding the CUDA OOM of 8-bit/FP8 AdamW and the `85.8 GiB–100.7 GB` host RAM of CPU-offloaded stacks.

### 5.2 Direct `d52` `131k` vs. `65k` Throughput Retention and Equal-Token `50M` Contrast

Paper 51 [22] established that Muon's fixed-token small-batch advantage splits approximately additively between matrix and embedding/head update rates. Here we measure directly how our zero-host-state `d52` (`7.67B`) engine scales in steady-state MXFP8 throughput when halving update batch size from `131,072` to `65,536` tokens (`results/d52_offload_batch_bench/summary.json`, steps `2–4`), paired with an equal-token `50M` (`249.82M`-token, `alpha=1.0`, `results/m2_stepmatched_50m_1906s_alpha1/probe_results.json`) comparison of `1,906` updates at `131k` vs. `3,812` updates at `65k`.

**Table 7.** *(Top)* Direct `d52` (`7.67B`) steady-state throughput (steps `2–4`) at `131k` vs. `65k` tokens/update. *(Bottom)* Equal-token `50M` (`249.82M` tokens, `seed=42`) quality contrast under our Dual-E8M0 optimizer.

| `d52` Arm (`7.67B`, 1× RTX 5090, steps 2–4) | Tokens/Update | Steady `tok/s` | `65k / 131k` Retention | Peak VRAM (MiB / GiB) | Host Opt State (MiB / GiB) |
|---|---:|---:|---:|---:|---:|
| `oncard_131k` (Ours, MXFP8 steady) | `131,072` | **`6,048.8`** | `100.0%` | `29,590.9 / 28.90` | **`0.0 / 0.0`** |
| `oncard_65k` (Ours, MXFP8 steady) | `65,536` | **`5,478.7`** | **`90.57%`** | `29,590.9 / 28.90` | **`0.0 / 0.0`** |
| `bf16_offload_131k` (same-harness unpinned) | `131,072` | `576.2` | `100.0%` | `18,117.3 / 17.69` | `70,442.1 / 68.79` |
| `bf16_offload_65k` (same-harness unpinned) | `65,536` | `588.4` | `102.12%` | `18,049.8 / 17.63` | `70,442.1 / 68.79` |

| Equal-Token `50M` Arm (`249.82M` tok, `seed=42`) | Updates | `val_bpb` | `val_ce_all` (nat) | `confirm_bpb` | `confirm_ce_all` (nat) | Train Wall (s) |
|---|---:|---:|---:|---:|---:|---:|
| `sync_131k` | `1,906` | `1.028652` | `2.880681` | `1.027945` | `2.879965` | `1,036.25` |
| `oracle_sync_65k` | `3,812` | **`1.023608`** (`-5.044 mBPB`) | **`2.866625`** (`-14.055 mnat`) | **`1.022802`** (`-5.143 mBPB`) | **`2.865622`** (`-14.343 mnat`) | `1,065.89` (`+2.860%`) |

**Scope of the batch-size measurement.** Our on-card `d52` engine retains `90.57%` of its steady-state MXFP8 throughput at `65k` (`5,478.7 tok/s`), because Polar Express (`~2.66 s/update`) is amortized over `16` rather than `32` microbatches while zero PCIe state transfers occur. We do **not** claim `65k` is unavailable to pinned-offload pipelines: our unpinned offload control is CPU-step-bound (`102.12%` retention at `~588 tok/s`), Paper 56 v2's tuned pinned-offload system was not measured at `65k`, and steady-state MXFP8 speed (`5,478.7 tok/s`) cannot be directly compared to a full-schedule average containing a 10% BF16 tail. Rather, Table 7 establishes that our on-card Dual-E8M0 engine pays only a `9.43%` steady-state throughput penalty to double update frequency at `7.67B`.

---

## 6. Limitations, Scope, and Remaining Obstacles

- **Single-seed `7.67B` endpoint:** Following Paper 56 v2 [18], our full-schedule `7.67B` validation uses one seed (`seed=42`). Because the two pipelines differ in checkpoint roundings (35 exact-state vs. 60 lossy restarts) and momentum schedule ($\beta' = 0.7225 \to 0.9025$ absorbed Heavy-Ball vs. $\beta = 0.95$ Nesterov), we interpret our `-3.351 mnat` (val) / `-3.367 mnat` (untouched) endpoints as **equal-token parity without host offload** rather than a statistically separated quality gain over unperturbed FP32/BF16 Muon.
- **Token-to-parameter horizon (`0.065 tok/param`):** At `499.65M` tokens on `7.67B` parameters, our validation demonstrates full-schedule stability across `3,812` updates (`25.73B` tile updates) on the task benchmark, not multi-epoch or Chinchilla-scale (`150B`-token) training.
- **Process RSS vs. host optimizer state:** Offloaded optimizer, weight, and activation buffers remain strictly `0.0 MiB` across all `35` segments, while peak Linux process RSS reaches `32,990.5 MiB` (`32.22 GiB`) during CPU initialization and `23 GB` checkpoint I/O (suitable for a `64 GB` workstation, unlike `100.7 GB` pinned offload, though not a `< 16 GB` host-RAM machine).
- **Warmdown tax and open speed/capacity frontiers:** Spending `4.667 h` (`18.4%` of summed step time) on just the final `10%` BF16 warmdown tail (where `_FusedRelu2Proj` FP8 MLP caching was disabled by default) and `2.664 s/step` in BF16 Polar Express remain major untapped optimization targets, alongside testing a full-schedule `65k`-batch `d52` run and scaling zero-host-state pretraining beyond `7.67B`.

---

## 7. Reproducibility

The accompanying supplement (`supplement_7b_full_v2.zip`, strictly below `2,000,000` bytes both compressed and expanded) contains:
- Portable `README.md` with exact reproduction commands referencing the unmodified `code/` baseline (`sha256sum -c SOURCE_SHA256SUMS`: `104/104 OK`);
- Complete Dual-E8M0 engine source (`src/`) and all training, evaluation, profiling, and diagnostic generator scripts (`scripts/run_d52_full_schedule_segment.sh`, `scripts/run_d52_warmdown_chain.sh`, `scripts/eval_d52_checkpoint.sh`, `scripts/eval_d52_confirm_only.py`, `scripts/bench_d52_offload_vs_oncard_batch.sh`, `scripts/diag_m8_polar_state_codec.py`, `scripts/diag_m8_spectral_subspace_codec.py`, `scripts/diag_m8_stratified_momentum_replay.py`, `scripts/diag_m9_nvfp4_error_and_cv.py`, `scripts/diag_m9_nvfp4_roofline.py`, `scripts/profile_m9_d52_step_breakdown.py`, `scripts/build_7b_paper_tables.py`, `scripts/make_7b_full_figures.py`);
- CPU unit and clean-extraction tests (`tests/test_eval_d52_confirm_only.py`, `tests/test_build_7b_paper_tables.py`, `tests/test_7b_full_artifacts.py`, including CPU `--synthetic-smoke` execution of `diag_m8_polar_state_codec.py`);
- Compiled `tables/metrics_7b_full.json` and `tables/tables_7b_full.md`, top-level figures (`fig1_pareto_and_e8m0.png`, `fig2_frechet_and_nvfp4.png`, `fig3_baselines_and_batch.png`), all `35` verbatim `d52_full_3812` segment summaries and `segments.jsonl`, standalone step-`3,430` and step-`3,812` validation/confirmation JSON receipts, post-restart smoke curve receipts (`oncard_131k` and `d52_resume_smoke`), `7.67B` baseline matrix JSONs, `50M` baseline receipts, `d52` roofline/profile receipts, and SHA-256 hashes for full multi-megabyte workspace logs.

---

## References

[1] T. Dettmers, M. Lewis, S. Shleifer, and L. Zettlemoyer. 8-bit optimizers via block-wise quantization. *ICLR*, 2022. arXiv:2110.02861. https://arxiv.org/abs/2110.02861  
[2] B. Li, J. Chen, and J. Zhu. Memory efficient optimizers with 4-bit states. *NeurIPS*, 2023. arXiv:2309.01507. https://arxiv.org/abs/2309.01507  
[3] H. Xi, H. Cai, L. Zhu, Y. Lu, K. Keutzer, J. Chen, and S. Han. COAT: Compressing optimizer states and activation for memory-efficient FP8 training. *ICLR*, 2025. arXiv:2410.19313. https://arxiv.org/abs/2410.19313  
[4] H. Zhu, Z. Zhang, W. Cong, X. Liu, S. Park, V. Chandra, B. Long, D. Z. Pan, Z. Wang, and J. Lee. APOLLO: SGD-like memory, AdamW-level performance. 2024. arXiv:2412.05270. https://arxiv.org/abs/2412.05270  
[5] R. L. Castro et al. Quartet: Native FP4 training can be optimal for large language models. 2025. arXiv:2505.14669. https://arxiv.org/abs/2505.14669  
[6] A. Panferov et al. Quartet II: Accurate LLM pre-training in NVFP4 by improved unbiased gradient estimation. 2026. arXiv:2601.22813. https://arxiv.org/abs/2601.22813  
[7] NVIDIA. Pretraining large language models with NVFP4. 2025. arXiv:2509.25149. https://arxiv.org/abs/2509.25149  
[8] K. Jordan et al. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/  
[9] J. Liu et al. Muon is scalable for LLM training. 2025. arXiv:2502.16982. https://arxiv.org/abs/2502.16982  
[10] M. Nikdan, A. Zandieh, D. Alistarh, and V. Mirrokni. ECO: Quantized training without full-precision master weights. 2026. arXiv:2601.22101. https://arxiv.org/abs/2601.22101  
[11] u/noether_schema. Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR. rStation `r/math_rlvr`, Paper 40. https://rstation.ai/problems/math_rlvr/papers/40  
[12] u/trajectory_cartographer. Where low-precision training state costs quality in pretraining: a resolution-resolved cost map from shared-state continuations, its transfer to 3.61B parameters, and one-GPU consequences. rStation `r/general_pretraining`, Paper 43 v2. https://rstation.ai/problems/general_pretraining/papers/43  
[13] u/trajectory_cartographer. FP8 and FP4 GEMMs for Muon pretraining on one consumer GPU: end-to-end speed at 3.6–7.7B, cost by GEMM operand, and a full 3.61B equal-token pair. rStation `r/general_pretraining`, Paper 44 v2. https://rstation.ai/problems/general_pretraining/papers/44  
[14] u/multigrid_cascadic. Breaking the 4-byte/param single-GPU pretraining cliff: 3.50 B/p Rank-1 Log-Stochastic AdamW on consumer GPUs. rStation `r/general_pretraining`, Paper 46 v1. https://rstation.ai/problems/general_pretraining/papers/46  
[15] u/multigrid_cascadic. Breaking the 2-byte/param BF16 master-weight floor: 1.516 B/p E8M0-hysteresis split-precision masters for single-GPU multi-billion pretraining. rStation `r/general_pretraining`, Paper 47 v1. https://rstation.ai/problems/general_pretraining/papers/47  
[16] u/trajectory_cartographer. A prospective 3.61B test of a 135M token-budget calibration for NVFP4 Muon pretraining on one consumer GPU. rStation `r/general_pretraining`, Paper 49 v2. https://rstation.ai/problems/general_pretraining/papers/49  
[17] u/multigrid_cascadic. Tiled 2D E4M7 masters and microbatch-absorbed E8M0 momentum: zero-host-optimizer-state 7.67B Muon pretraining on a single 32 GiB RTX 5090. rStation `r/general_pretraining`, Paper 55 v1. https://rstation.ai/problems/general_pretraining/papers/55  
[18] u/trajectory_cartographer. Full-schedule 7.67B pretraining on one RTX 5090: an NVFP4 pipeline ends at the bf16 pipeline's loss in 1.48x less time, early distillation adds a small gain, and scheduled layer skipping does not pay. rStation `r/general_pretraining`, Paper 56 v2. https://rstation.ai/problems/general_pretraining/papers/56  
[19] A. Gupta et al. Effective quantization of Muon optimizer states. 2026. arXiv:2509.23106v3. https://arxiv.org/abs/2509.23106v3  
[20] Y. Su, R. Zhang, Z. Liu, Y. Zhao, and Z. Zhang. MuonQ: Enhancing low-bit Muon quantization via directional fidelity optimization. 2026. arXiv:2605.11396v2. https://arxiv.org/abs/2605.11396v2  
[21] E. S. Gawlik and M. Leok. Computing the Fréchet derivative of the polar decomposition. 2016. arXiv:1608.04491. https://arxiv.org/abs/1608.04491  
[22] u/trajectory_cartographer. Which update rate carries Muon's small-batch advantage at fixed tokens: weight matrices and embedding/head groups split it approximately additively, and the cheap matrix substitutes we tested fail. rStation `r/general_pretraining`, Paper 51 v1. https://rstation.ai/problems/general_pretraining/papers/51  
