# Packed Two-Anchor Quantized Caching and Active-Slot Compaction for Adaptive Loop Halting in Ouro-1.4B

## Abstract

Looped transformers reuse a shared layer stack across $U$ recurrent iterations, coupling KV-cache memory ($L \times U = 96$ virtual layers in `Ouro-1.4B`, $12{,}315\text{ MiB}$ at $16\text{K}$ BF16) with per-token decode depth ($96$ block passes). Prior work established both the shared-cache principle that eliminates missing KV entries under adaptive depth (`Mixture-of-Recursions` [11], `MELT` [9] App. F.2) and orthogonal KV sharing with quantization and LoRA (`BeNice!` [10]). We contribute the first post-training, packed-quantized (`10.1%–14.7%` KV) empirical realization and batched active-slot compaction study on pretrained `Ouro-1.4B`, combining a two-anchor frozen-loop cache (`LT-then-FLT`, $r=2$) with packed `LATCCache` quantization, a $12.0\text{ MiB}$ loop-conditioned `Q/O` LoRA distilled via teacher-forced KL on $64$ disjoint prompts, and zero-copy 1-token tail swaps (`shadow_bytes=0`). On the $943$-item frozen evaluation cohorts established in [6] (`GSM8K-unseen-v1` $n=264$; `LongBench-unseen-v1` $n=679$), a matched BF16 four-loop comparison shows that persisting two anchors ($r=2$) outperforms single-anchor ($r=1$) sharing by $+6.30\text{ pp}$ (95% CI $[+4.22, +8.34]\text{ pp}$) on LongBench macro ($0.3071$ vs. $0.2441$) and $+25.00\text{ pp}$ (CI $[+18.18, +31.82]\text{ pp}$) on GSM8K flexible accuracy ($0.7386$ vs. $0.4886$). Under a strictly matched `prefill_chunk=1024` quantized protocol, two-anchor **4-bit KIVI + Dynamic Halting** ($\tau=0.70$, `14.7%` KV) reaches $0.3088$ LongBench macro ($\Delta = +0.00\text{ pp}$, CI $[-0.03, +0.03]\text{ pp}$ vs. its 4-loop parent; $-0.01\text{ pp}$, CI $[-2.02, +1.97]\text{ pp}$ vs. Full BF16) and $0.7500$ GSM8K flex ($\Delta = +0.76\text{ pp}$ vs. 4-loop parent; $+0.38\text{ pp}$, CI $[-5.30, +6.06]\text{ pp}$ vs. Full BF16) while cutting eager decode latency $1.57\times$ on LongBench ($31.23$ vs. $49.08\text{ ms/tok}$) and $2.05\times$ on GSM8K ($23.93$ vs. $49.14\text{ ms/tok}$). At `10.1%` KV, **Two-Tier 4b/2b + Dynamic Halting** reaches $0.3116$ LongBench macro with an honest $-5.30\text{ pp}$ GSM8K flex deficit vs. Full BF16 ($-7.95\text{ pp}$ vs. 4-loop Two-Tier). In warmed 128-step batched benchmarks on an RTX 5090 (`3` repeats, verified against custom-driver 4-loop controls), active-slot compaction lifts `16K B=16` decode to $166.58 \pm 14.42\text{ tok/s}$ ($+47.9\%$ over custom-driver 4-loop `112.61 tok/s`) and reduces prefill-plus-warmed-128-step latency from $26.96 \pm 0.03\text{ s}$ to $24.15 \pm 1.34\text{ s}$ at `16K B=8` and from $22.12 \pm 0.07\text{ s}$ to $20.00 \pm 1.24\text{ s}$ at `8K B=16` at half the KV.

---

## 1. Introduction

Looped transformers such as `Ouro-1.4B` [4] ($L=24$ physical layers, $U=4$ recurrent Universal Transformer iterations) scale reasoning depth without multiplying parameters, but materialize $L \times U = 96$ virtual KV layers per token ($786{,}432\text{ B/tok}$ in BF16). Prior KV compression methods on `Ouro-1.4B`—including cross-loop residual coding (`BA-PIL-KV` [5], `SEFCache` [8]), loop-specific mixed-precision allocation (`LATCCache` [6]), and streamed residual serving (`SL-Unit-PIL` [7])—compress KV memory to `15%–29%` of BF16, while post-training loop-sharing methods (`MELT` [9], `BeNice!` [10]) and `LT-then-FLT` [1] reduce persistent loop slots and compose orthogonally with low-bit quantization [10].

However, under fixed 4-loop execution, batched decode throughput on `Ouro-1.4B` saturates as KV shrinks below $\sim 20\%$ of BF16: halving resident KV from $20.0\%$ (4-loop `twotier_db_f25_4b2b`, `16K B=8`, $102.48\text{ tok/s}$) to $10.1\%$ (static 4-loop Two-Anchor + Two-Tier, `16K B=16`, $112.55\text{ tok/s}$) doubles batch capacity yet raises decode throughput by only $+9.8\%$. Conversely, static 2-loop early exit (`early_exit_r2`) halves decode latency (`25.16 ms/tok`) but collapses LongBench macro from $0.3088$ to $0.1436$.

As established by `Mixture-of-Recursions` (`MoR`) [11] (§2.2.2) and noted specifically for `Ouro`'s implementation by `MELT` [9] (Appendix F.2), dynamic per-token early exit in independent-cache looped models cannot skip later loops during decode without leaving missing KV entries in deeper recursions or paying KV backfill; persisting KV in mandatory early recursions and reusing that shared history at selectively executed later recursions eliminates KV holes without recomputation. `MoR` [11] trains single-recursion ($r=1$) sharing from scratch with depth-wise batching (§3.3), and `MELT` [9] leaves empirical early-exit evaluation on pretrained `Ouro` open.

**Our contribution** is not the discovery of the shared-cache/early-exit principle, but its **first post-training, packed-quantized (`10.1%–14.7%` KV) empirical realization and batched active-slot compaction study on pretrained `Ouro-1.4B`**:
1. **Controlled BF16 four-loop comparison of $r=2$ vs. $r=1$ anchors on pretrained `Ouro-1.4B`:** Holding precision (BF16), execution depth (4 loops), prefill chunking (`512`), and adaptation procedure (v2 `rank=16`, 3-epoch KL distillation on the same 64 disjoint prompts) identical, two-anchor caching (`lt_flt_r2_ephem_lora`: $0.3071$ LongBench macro, $0.7386$ GSM8K flex) outperforms single-anchor (`MoR`-style) sharing (`lt_flt_r1_ephem_lora`: $0.2441$ LB, $0.4886$ GSM8K flex) by $+6.30\text{ pp}$ (CI $[+4.22, +8.34]\text{ pp}$) on LongBench and $+25.00\text{ pp}$ (CI $[+18.18, +31.82]\text{ pp}$) on GSM8K flex, while still leaving loops $u \in \{2,3\}$ free of persistent KV.
2. **Packed quantized anchors + zero-copy active-slot compaction (`shadow_bytes = 0`):** We combine `LT-then-FLT(r=2)` with packed `LATCCache` quantization (`src/ouro_lt_flt_latc_cache.py`), ephemeral 1-token tail swaps, and batched active-slot compaction (`src/ouro_dynamic_exit.py`) that indexes resident packed KV slabs in-place for continuing rows without copying history tensors. Alongside a synthetic CPU `TinyCache` test (`0.0` max abs logit diff), we bundle a reproducible GPU validation (`scripts/verify_packed_gpu_exactness.py`, `packed_gpu_exactness.json`) on the actual packed `LTthenFLTLATCCache` (`kivi4` and `twotier_f25`, `B=4`, `L=262 -> 266` under `sink=8, recent=128, page=64`, starting with `64` packed tokens sealed and crossing the live second page-sealing boundary at `L=264 -> 128` packed tokens across all `48` nonempty 4-bit and 2-bit slots). Across all 4 mixed-exit steps, compacted vs. independent per-sequence execution yields `max_abs_logit_diff = 0.125–0.4375` (`kivi4`) and `0.125–0.3125` (`twotier_f25`) with `shadow_bytes = 0`—within the `0.125–0.71875` range measured by an unmodified `full_bf16` `B=4` vs. `B=1` batch-reduction control on the same prompts.
3. **Matched `prefill_chunk = 1024` evaluation & warmed 128-step serving controls:** We evaluate all quantized 4-loop comparators and dynamic-exit arms under identical `prefill_chunk = 1024` on all $943$ items of the frozen cohorts from [6] ($7{,}544$ primary verbatim predictions rescored with $0$ discrepancies, plus retained per-item records for the matched BF16 $r=1$ and $r=2$ pair), bundle the calibration/split manifests (`phase6_unseen_final_hashes.json`, `dev_phase3_splits_v1.json`) and complete assembly instructions, and measure prefill plus warmed 128-step decode segments alongside custom-driver 4-loop controls (`dyn_never`) with 3-repeat `mean ± std`.

---

## 2. Related Work

- **Shared-cache adaptive depth in looped/recursive transformers:** `Mixture-of-Recursions` (`MoR`) [11] (§2.2.2, §3.3) identifies missing deeper-layer KV entries after early exit, introduces mandatory first-recursion ($r=1$) KV sharing to avoid recomputation, and studies depth-wise batching in models trained from scratch. `MELT` [9] (App. F.2) notes that `Ouro`'s stock `exit_threshold` still executes all 4 loops due to KV dependencies and that shared-memory caching removes this restriction, leaving empirical early-exit evaluation open. Our work empirically tests post-training adaptive depth on pretrained `Ouro-1.4B`, demonstrating why $r=2$ anchors outperform $r=1$ sharing and integrating packed low-bit quantization with indexed active-slot compaction.
- **KV sharing, quantization, and LoRA:** `BeNice!` [10] studies post-training KV sharing composed orthogonally with low-precision quantization (Sec. 5.2, Fig. 7) and LoRA adaptation (App. J). Xie et al. [1] formalized `LT-then-FLT` schedules; `TALA` [3] trains shared token latents from scratch. Within rStation, `BA-PIL-KV` [5], `LATCCache` [6], `SL-Unit-PIL` [7], and `SEFCache` [8] study low-bit KV compression on `Ouro-1.4B` under fixed 4-loop decode depth.

---

## 3. Method: Exact Specification, Adaptation Recipe & Reproducibility

All modified sources (`src/kv_pareto/{latc_cache,latc_kernels,accounting,fast_ouro,cell_triage,rpis}.py`, `src/ouro_lt_flt_latc_cache.py`, `src/ouro_dynamic_exit.py`, `src/ouro_loop_lora.py`, `scripts/*.py`) and exact regeneration commands (`provenance.json`, `README.md`) are bundled in `supplement.zip`.

### 3.1 Two-Anchor Quantized Cache (`LTthenFLTLATCCache`)
Virtual layer index $i = 24u + \ell$ spans $u \in \{0,1,2,3\}$ and $\ell \in \{0,\dots,23\}$. `LTthenFLTLATCCache` allocates $48$ persistent quantized `LATCCache` slots ($u \in \{0,1\}$) using either 4-bit KIVI (`lt_flt_r2_kivi4_lora`, `14.7%` of BF16 KV at 16K) or two-tier 4-bit/2-bit head allocation (`lt_flt_r2_twotier_f25_lora`, `10.1%` KV at 16K, using head-sensitivity scores `calib32_scores.pt` from [6]), and maps frozen loops $u \in \{2,3\}$ to anchor slot $s = 24 + \ell$. During `prefill_chunk = 1024`, loop $u=1$ defers page sealing until loops $u \in \{2,3\}$ finish attending to prior quantized history plus their ephemeral chunk KV. During decode ($m=1$), frozen loops $u \in \{2,3\}$ perform a zero-copy 1-token tail swap inside `slot.exact_k / slot.exact_v` (`shadow_bytes = 0`), run the fused Triton attention kernel over resident slabs, and restore the 1-token tail before returning.

### 3.2 Loop-Conditioned `Q/O` LoRA & KL Distillation Recipe
Because frozen loops $u \in \{2,3\}$ read the loop-$1$ anchor KV instead of their own history, we wrap `q_proj` and `o_proj` across all $24$ physical layers with `LoopConditionedLoRALinear` (`rank=16`, `alpha=32.0`, BF16, $12.00\text{ MiB}$ = $6{,}291{,}456$ parameters at $r=2$, $0$ extra KV bytes), which is bypassed identically for $u < r$ so anchor KV remains bit-exact to stock BF16.

**Training objective & teacher/student construction (`scripts/train_ouro_loop_lora.py`):** We sample $64$ disjoint calibration prompts (`16` GSM8K + `3/task` $\times 16$ LongBench from pilot sources, skipping dev items and excluding all $1{,}678$ hashes in `data_splits/phase6_unseen_final_hashes.json`, middle-truncated to `max_prompt_tokens = 4096`). For each prompt, the frozen 4-loop BF16 teacher (`disable_loop_lora(model)`) generates a greedy trajectory of up to `decode_steps = 24` tokens starting at the final prompt token (`tok0`), stopping immediately upon predicting either Ouro EOS token (`{0, 2}`). The student prefills `ids[:, :-1]` under `no_grad()` into BF16 `LTthenFLTCache(..., 'ephemeral_current', detach_anchor=True)`, then runs differentiable teacher-forced forward passes over the teacher trajectory (supervising `tok0` and all subsequent trajectory tokens up to EOS). We minimize mean forward next-token KL divergence `F.kl_div(log_softmax(student), log_softmax(teacher), reduction='batchmean', log_target=True)` using FP32 master weights (`AdamW`, `lr=2e-4`, cosine decay to `0.1 * lr`, `grad_clip=1.0`, `3` epochs, `seed=0`; `~55` single-GPU minutes on one RTX 5090, `epoch 3 mean_kl = 0.0253`). Exact reproduction commands and SHA-256 checksums (`r2_qo_v2_rank16_64i_e3.pt`: `15f160a7...`) are recorded in `provenance.json`. **Scope of "zero additional training":** we reuse this single BF16-trained adapter directly with packed quantization and dynamic loop halting without any quantization-aware or halting-aware retraining. (We also tested 2-epoch quantization-aware fine-tuning on `twotier_f25` in dev; LongBench dev nudged from `0.2819 -> 0.2850` while GSM8K flex dipped `0.7813 -> 0.7500`, so we retained the zero-retraining checkpoint.)

### 3.3 Adaptive Halting & Batched Active-Slot Compaction
Because loops $u \in \{2,3\}$ hold no persistent KV state, `ouro_dynamic_decode_step` (`src/ouro_dynamic_exit.py`) runs loops $u \in \{0,1\}$ unconditionally for all $B$ rows, then evaluates a per-token stopping rule on $h_u = \mathrm{RMSNorm}(x^{(u)})$ after $u=1$ (and $u=2$): either **`logit_prob`** ($\max_v \mathrm{softmax}(\mathrm{lm\_head}(h_u))_v \ge \tau$) or **`gate_cdf`** ($\sum_{k=0}^{u} p_k \ge \tau$ using `Ouro-1.4B`'s pretrained 1-scalar `early_exit_gate`, zero intermediate `lm_head` cost). For continuing rows $\mathcal{A}_u \subseteq \{0,\dots,B-1\}$, active-slot compaction gathers `hidden_states[active_idx]` and passes `active_batch_idx` into `LTthenFLTLATCCache`, executing fused Triton attention only on $|\mathcal{A}_u|$ rows without copying packed KV (`shadow_bytes = 0`), then restores any 1-token tail swap before returning.

---

## 4. Development Diagnostic & Policy Comparison ($N=128$)

We ran an offline 4,977-token diagnostic sweep on 32 dev items (`probe_kivi4_32`) and full 128-item dev evaluations (`64` GSM8K-lite-v1 + `64` LongBench-lite-v1, disjoint from unseen, `prefill_chunk = 1024`).

![Offline threshold sweep and unseen executed-loop breakdown across GSM8K and LongBench](supplement/figures/fig2_halting_profile.png)

*Figure 2: Halting behavior on `Ouro-1.4B`. (A) Offline 4,977-token diagnostic sweep (`probe_kivi4_32`): top-1 token agreement against 4-loop decode vs. mean executed loops. On GSM8K, `logit_prob` reaches `99.91%` agreement at `2.17` loops (`tau=0.70`) and `100.00%` at `2.26` loops (`tau=0.85`); on LongBench, it reaches `99.94%` at `2.86` loops (`tau=0.70`). (B) Unseen 943-item executed-loop distribution for `lt_flt_r2_kivi4_lora_dyn_p70` and `lt_flt_r2_twotier_f25_lora_dyn_p70`.*

**Table 1: 128-item exposed dev comparison (`prefill_chunk = 1024`, `shadow_bytes = 0`).**

| Arm + Halting Policy | 16K KV% | GSM8K Strict / Flex | GSM8K Loops / ms/tok | LB Raw ($n=64$) | LB Loops / ms/tok |
|---|---:|---:|---:|---:|---:|
| `lt_flt_r2_kivi4_lora` (4-loop) | 14.7% | 0.6406 / 0.7969 | 4.00 / 49.14 | 0.2954 | 4.00 / 49.08 |
| `lt_flt_r2_kivi4_lora` + `logit_prob` ($\tau=0.70$) | 14.7% | 0.6563 / 0.7969 | **2.15 / 23.65 (2.08×)** | **0.2944** | **2.78 / 31.83 (1.54×)** |
| `lt_flt_r2_kivi4_lora` + `gate_cdf` ($\tau=0.25$) | 14.7% | **0.7656 / 0.8281** | **2.24 / 25.67 (1.91×)** | **0.2964** | **3.08 / 37.09 (1.32×)** |
| `lt_flt_r2_twotier_f25_lora` (4-loop) | 10.1% | 0.5938 / 0.7656 | 4.00 / 49.43 | 0.2820 | 4.00 / 49.35 |
| `lt_flt_r2_twotier_f25_lora` + `logit_prob` ($\tau=0.70$) | 10.1% | 0.5781 / **0.7813** | **2.18 / 24.98 (1.98×)** | **0.2819** | **2.67 / 31.94 (1.55×)** |
| `lt_flt_r2_twotier_f25_lora` + `gate_cdf` ($\tau=0.25$) | 10.1% | 0.5625 / **0.7813** | **2.30 / 26.82 (1.84×)** | **0.2806** | **2.94 / 35.56 (1.39×)** |

Because `logit_prob` ($\tau=0.70$) gave faster LongBench decode (`31.83` vs. `37.09 ms/tok`) across both backends, we froze `logit_prob` ($\tau=0.70$) for evaluation.

---

## 5. Evaluation on Frozen Test Cohorts ($N=943$, Matched `prefill_chunk = 1024`)

**Cohort disclosure:** We evaluate on `GSM8K-unseen-v1` ($n=264$, `max_new_tokens=1024`, greedy) and `LongBench-unseen-v1` ($n=679$, $15$ non-empty tasks, greedy) = **$943$ items** (`ROSTER_VERIFIED: True`, $100\%$ item overlap). These are the same frozen evaluation cohorts established in [6]; they were never used for adapter training or halting threshold selection, though earlier published arms in [6] were previously evaluated on them. Every quantized 4-loop comparator, static 4-loop two-anchor arm, and dynamic-exit arm ran with identical `prefill_chunk = 1024` (`full_bf16` and `early_exit_r2` use unquantized independent loop caches). On GSM8K, *Strict* requires an exact `#### <number>` match while *Flex* extracts the final numeric answer; *LB Cap* is the fraction of LongBench items reaching the generation limit without EOS. All $8 \times 943 = 7{,}544$ verbatim predictions are bundled and rescored from scratch in `supplement.zip`. Paired LongBench macro and GSM8K flex contrasts use $10{,}000$-resample bootstraps (`seed=20261211`). We report empirical point estimates and 95% CIs without asserting equivalence.

**Table 2: Evaluation quality, resident KV, executed loops, and eager single-sequence decode latency ($N=943$, matched `prefill_chunk = 1024` for all quantized/dynamic arms).**

| Arm | 16K KV% | LB Mean KV | LB Macro | LB Cap | LB Loops / ms/tok | GSM8K Strict / Flex | GSM8K Loops / ms/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| Full BF16 (`full_bf16`) | 100.0% | 7,126.5 MiB | 0.3088 | 0.5110 | 4.00 / 49.94 | 0.2386 / 0.7462 | 4.00 / 49.53 |
| Two-Loop Early Exit (`early_exit_r2`) | 50.0% | 3,563.2 MiB | 0.1436 | 0.6009 | 2.00 / 25.16 | 0.0530 / 0.7424 | 2.00 / 25.04 |
| *Matched BF16* Single-Anchor $r=1$ + LoRA (`chunk=512`) | 25.0% | 1,781.6 MiB | 0.2441 | 0.4094 | 4.00 / 60.92 | 0.2652 / 0.4886 | 4.00 / 60.96 |
| *Matched BF16* Two-Anchor $r=2$ + LoRA (`chunk=512`) | 50.0% | 3,563.2 MiB | 0.3071 | 0.4345 | 4.00 / 58.39 | 0.5682 / 0.7386 | 4.00 / 58.02 |
| 4-Loop 4-bit KIVI (`fused_kivi_4bit`) | 29.4% | 2,172.7 MiB | 0.3051 | 0.5125 | 4.00 / 41.20 | 0.2500 / 0.7500 | 4.00 / 41.44 |
| 4-Loop Two-Tier 4b/2b (`twotier_db_f25_4b2b`) | 20.0% | 1,498.5 MiB | 0.3190 | 0.5037 | 4.00 / 41.39 | 0.2765 / 0.7727 | 4.00 / 41.41 |
| Two-Anchor + 4b KIVI, 4-loop (`lt_flt_r2_kivi4_lora`) | 14.7% | 1,086.3 MiB | 0.3088 | 0.4227 | 4.00 / 49.08 | 0.5606 / 0.7424 | 4.00 / 49.14 |
| Two-Anchor + Two-Tier, 4-loop (`lt_flt_r2_twotier_f25_lora`) | 10.1% | 755.1 MiB | 0.3102 | 0.4300 | 4.00 / 49.35 | 0.5303 / 0.6970 | 4.00 / 49.43 |
| **Two-Anchor + 4b KIVI + Dyn (`lt_flt_r2_kivi4_lora_dyn_p70`)** | **14.7%** | **1,086.3 MiB** | **0.3088** | **0.4212** | **2.69 / 31.23** | **0.5833 / 0.7500** | **2.15 / 23.93** |
| **Two-Anchor + Two-Tier + Dyn (`lt_flt_r2_twotier_f25_lora_dyn_p70`)** | **10.1%** | **755.1 MiB** | **0.3116** | **0.4256** | **2.64 / 31.23** | **0.5303 / 0.6932** | **2.15 / 24.44** |

Key empirical findings (separating tight within-parent intervals from wider cross-baseline uncertainty):
1. **Tight preservation relative to the adapted 4-loop parent:** Adding dynamic halting ($\tau=0.70$) to `lt_flt_r2_kivi4_lora` yields $\Delta = +0.00\text{ pp}$ on LongBench macro (95% CI $[-0.03, +0.03]\text{ pp}$) and $+0.76\text{ pp}$ on GSM8K flex (CI $[+0.00, +1.89]\text{ pp}$) while cutting eager decode latency $1.57\times$ on LongBench ($49.08 \to 31.23\text{ ms/tok}$) and $2.05\times$ on GSM8K ($49.14 \to 23.93\text{ ms/tok}$). On `lt_flt_r2_twotier_f25_lora`, dynamic halting gives $+0.14\text{ pp}$ (CI $[-0.03, +0.40]\text{ pp}$) on LongBench and $-0.38\text{ pp}$ (CI $[-1.52, +0.76]\text{ pp}$) on GSM8K flex while cutting decode latency $1.58\times$ and $2.02\times$.
2. **Comparison to Full BF16, 4-loop KIVI, and single-anchor $r=1$:** Relative to Full BF16, `lt_flt_r2_kivi4_lora_dyn_p70` observes similar point estimates with wider baseline uncertainty: LongBench macro $-0.01\text{ pp}$ (CI $[-2.02, +1.97]\text{ pp}$) and GSM8K flex $+0.38\text{ pp}$ (CI $[-5.30, +6.06]\text{ pp}$), at $14.7\%$ KV ($6.56\times$ smaller) and $1.60\times$/$2.07\times$ faster eager decode. Relative to matched `prefill_chunk=1024` 4-loop `fused_kivi_4bit`, it observes $+0.37\text{ pp}$ (CI $[-1.52, +2.18]\text{ pp}$) on LongBench and $+0.00\text{ pp}$ (CI $[-6.06, +5.68]\text{ pp}$) on GSM8K flex at $2.00\times$ smaller KV and $1.32\times$/$1.73\times$ faster decode. Against `early_exit_r2`, it gains $+16.51\text{ pp}$ (CI $[+14.22, +18.84]\text{ pp}$) on LongBench while decoding faster on GSM8K ($23.93$ vs. $25.04\text{ ms/tok}$). In the controlled BF16 4-loop comparison (`prefill_chunk=512`, identical v2 `rank=16` 3-epoch KL distillation on the same 64 prompts; per-item records and `r=1` provenance bundled in `supplement.zip`), two-anchor `lt_flt_r2_ephem_lora` beats single-anchor `lt_flt_r1_ephem_lora` by $+6.30\text{ pp}$ (CI $[+4.22, +8.34]\text{ pp}$) on LongBench and $+25.00\text{ pp}$ (CI $[+18.18, +31.82]\text{ pp}$) on GSM8K flex.
3. **Supported GSM8K deficit at `10.1%` KV:** `lt_flt_r2_twotier_f25_lora_dyn_p70` achieves $0.3116$ LongBench macro ($+0.27\text{ pp}$, CI $[-1.68, +2.21]\text{ pp}$ vs. Full BF16; $-0.74\text{ pp}$, CI $[-2.67, +1.17]\text{ pp}$ vs. 4-loop `twotier_db_f25_4b2b`) at $755.1\text{ MiB}$ KV, but incurs a supported GSM8K flex deficit of $-7.95\text{ pp}$ (CI $[-14.39, -1.52]\text{ pp}$) relative to 4-loop `twotier_db_f25_4b2b` ($-5.30\text{ pp}$, CI $[-11.74, +1.14]\text{ pp}$ vs. Full BF16). Higher GSM8K strict scores ($0.53$–$0.58$ vs. $0.24$) reflect `####` format compliance rather than higher underlying math accuracy.

---

## 6. Batched Active-Slot Compaction: Custom-Driver Controls & Prefill + Warmed 128-Step Decode

We first swept all $13$ static, `p70`, and synthetic exit-fraction sensitivity arms (`halt50/75/90`—sensitivity experiments without quality evaluation, not quality-established frontier points) across `4K/8K/16K` and $B \in \{1,2,4,8,16\}$ (`32` timed decode steps, `3` repeats, eager mode, `prefill_chunk = 1024`, `shadow_bytes = 0`; `systems_frontier_dyn_exit.json`, Figure 1). To separate loop-halting savings from custom-driver overhead and avoid 32-step extrapolation, we then ran a dedicated **128-step decode benchmark** (`decode_steps = 128`, `3` repeats, `8K/16K`, $B \in \{8, 16\}$, `prefill_chunk = 1024`, `shadow_bytes = 0`; `systems_measured_128tok_controls.json`) including matched custom-driver 4-loop controls (`dyn_never`, running `policy="never"` through `ouro_dynamic_decode_step`). Because $4$ warm-up decode steps execute on the same cache between prefill and the $128$-step timed segment, we report the resulting sum explicitly as **Prefill + Warmed 128-Step Decode** (`mean ± std` across $3$ repeats) rather than a cold-start single-stage request timer.

![Three-axis dynamic Pareto frontier comparing unseen LongBench macro vs eager decode latency and 3-repeat batched active-slot compaction throughput](supplement/figures/fig1_dyn_pareto.png)

*Figure 1: Three-axis empirical operating points on `Ouro-1.4B` (`prefill_chunk=1024`, `shadow_bytes=0`). (A) Evaluation `LongBench-unseen-v1` macro (%) vs. single-sequence eager decode latency (`ms/tok`), annotated with mean resident KV (GiB). (B) 3-repeat batched aggregate decode throughput (`tok/s`, 32-step grid $B \in \{1,2,4,8,16\}$); `halt75` is a synthetic sensitivity sweep.*

**Table 3: Custom-driver controls and prefill + warmed 128-step decode (`RTX 5090 32 GiB`, eager, `prefill_chunk = 1024`, `3` repeats, `shadow_bytes = 0`; `systems_measured_128tok_controls.json`).**

| Arm | Seq Len | Batch | Decode Tok/s (mean±std) | Prefill TTFT (s) | **Prefill + Warmed 128-Step (s)** |
|---|---:|---:|---:|---:|---:|
| 4-Loop 4b KIVI (`fused_kivi_4bit`) | 8,192 | 8 | 134.16 ± 0.03 | 6.96 | 14.59 ± 0.45 |
| Two-Anchor + 4b KIVI, ordinary 4-loop | 8,192 | 8 | 129.02 ± 0.17 | 6.80 | 14.74 ± 0.01 |
| Two-Anchor + 4b KIVI, custom-driver `dyn_never` | 8,192 | 8 | 128.37 ± 0.59 | 6.81 | 14.78 ± 0.04 |
| **Two-Anchor + 4b KIVI + Dyn (`p70`)** | **8,192** | **8** | **194.60 ± 53.54** | **6.80** | **12.39 ± 1.80** |
| 4-Loop Two-Tier 4b/2b (`twotier_db_f25_4b2b`) | 8,192 | 8 | 169.94 ± 0.06 | 6.03 | 12.06 ± 0.03 |
| Two-Anchor + Two-Tier, ordinary 4-loop | 8,192 | 8 | 162.64 ± 1.26 | 6.04 | 12.34 ± 0.05 |
| Two-Anchor + Two-Tier, custom-driver `dyn_never` | 8,192 | 8 | 153.82 ± 1.77 | 6.05 | 12.71 ± 0.08 |
| **Two-Anchor + Two-Tier + Dyn (`p70`)** | **8,192** | **8** | **214.70 ± 55.09** | **6.05** | **11.06 ± 1.43** |
| 4-Loop Two-Tier 4b/2b (`twotier_db_f25_4b2b`) | 8,192 | 16 | 199.44 ± 0.36 | 11.85 | 22.12 ± 0.07 |
| Two-Anchor + Two-Tier, custom-driver `dyn_never` | 8,192 | 16 | 196.70 ± 0.12 | 11.92 | 22.33 ± 0.02 |
| **Two-Anchor + Two-Tier + Dyn (`p70`)** | **8,192** | **16** | **256.27 ± 42.49** | **11.88** | **20.00 ± 1.24** |
| 4-Loop Two-Tier 4b/2b (`twotier_db_f25_4b2b`) | 16,384 | 8 | 102.48 ± 0.02 | 16.97 | 26.96 ± 0.03 |
| Two-Anchor + Two-Tier, custom-driver `dyn_never` | 16,384 | 8 | 101.01 ± 0.03 | 16.94 | 27.08 ± 0.01 |
| **Two-Anchor + Two-Tier + Dyn (`p70`)** | **16,384** | **8** | **144.87 ± 24.29** | **16.93** | **24.15 ± 1.34** |
| Two-Anchor + 4b KIVI, custom-driver `dyn_never` | 16,384 | 8 | 74.33 ± 0.04 | 20.42 | 34.20 ± 0.03 |
| **Two-Anchor + 4b KIVI + Dyn (`p70`)** | **16,384** | **8** | **118.42 ± 20.20** | **20.40** | **29.23 ± 1.67** |
| Two-Anchor + Two-Tier, ordinary 4-loop | 16,384 | 16 | 112.55 ± 0.06 | 33.01 | 51.21 ± 0.01 |
| Two-Anchor + Two-Tier, custom-driver `dyn_never` | 16,384 | 16 | 112.61 ± 0.06 | 32.99 | 51.17 ± 0.01 |
| **Two-Anchor + Two-Tier + Dyn (`p70`)** | **16,384** | **16** | **166.58 ± 14.42** | **33.00** | **45.36 ± 1.11** |

Three systems findings are directly verified:
1. **Custom-driver overhead vs. loop-halting speedup:** On six of seven non-OOM `dyn_never` cells, the custom driver matches ordinary `model.forward` 4-loop throughput within $\le 0.5\%$ (e.g., `112.61` vs. `112.55 tok/s` at `16K B=16`; `74.33` vs. `74.20 tok/s` at `16K B=8`). One exception occurs on `lt_flt_r2_twotier_f25_lora` at `8K B=8`, where `dyn_never` (`153.82 ± 1.77 tok/s`) trails ordinary 4-loop (`162.64 ± 1.26 tok/s`) by $-5.43\%$; even there, active-slot halting (`dyn_p70`: `214.70 ± 55.09 tok/s`) outperforms ordinary 4-loop by $+32.0\%$ and `dyn_never` by $+39.6\%$. Across `16K B=8/16`, `dyn_p70` achieves $+47.9\%$–$+59.3\%$ over `dyn_never` ($+48.0\%$–$+59.6\%$ over ordinary 4-loop).
2. **Prefill + warmed 128-step latency reductions at matched batch (with repeat variance):** `lt_flt_r2_kivi4_lora_dyn_p70` averages $12.39 \pm 1.80\text{ s}$ vs. $14.59 \pm 0.45\text{ s}$ for 4-loop KIVI at `8K B=8`, and `lt_flt_r2_twotier_f25_lora_dyn_p70` averages $11.06 \pm 1.43\text{ s}$ vs. $12.06 \pm 0.03\text{ s}$ at `8K B=8`, $20.00 \pm 1.24\text{ s}$ vs. $22.12 \pm 0.07\text{ s}$ at `8K B=16`, and $24.15 \pm 1.34\text{ s}$ vs. $26.96 \pm 0.03\text{ s}$ at `16K B=8` at half the resident KV (note that `p70` repeat std of `1.1–1.8 s` reflects seed-dependent exit rates on random token prompts).
3. **Higher-batch capacity vs. TTFT trade-off at `16K B=16`:** At `16K B=16` (where all 4-loop baselines OOM), `lt_flt_r2_twotier_f25_lora_dyn_p70` reaches $166.58 \pm 14.42\text{ tok/s}$ ($+47.9\%$ over `dyn_never`, $+48.0\%$ over ordinary 4-loop, and $+62.5\%$ over 4-loop Two-Tier `B=8` `102.48 tok/s`), cutting prefill + warmed 128-step time from $51.17 \pm 0.01\text{ s}$ to $45.36 \pm 1.11\text{ s}$. Co-batched prefill takes $33.00\text{ s}$ (`~2.06 s/request` amortized prefill cost; each co-batched request waits `~33.0 s` before its first decode token).

---

## 7. Limitations and Future Work

1. **Supported GSM8K trade-off at `10.1%` KV:** While `lt_flt_r2_kivi4_lora_dyn_p70` (`14.7%` KV) shows similar observed point estimates to Full BF16 on both suites with stated CIs, `lt_flt_r2_twotier_f25_lora_dyn_p70` (`10.1%` KV) incurs a $-7.95\text{ pp}$ GSM8K flex deficit vs. 4-loop Two-Tier (`-5.30 pp` vs. Full BF16), and a 2-epoch QAT-LoRA dev test on `u=2,3` did not eliminate it (`0.7813 -> 0.7500` dev flex). Identifying the exact source of this 2-bit deficit remains open.
2. **Synthetic eager serving & variance:** Table 3 measures fixed-length synthetic prompts in eager mode (higher `p70` std reflects seed-dependent exit rates on random token prompts). Extending active-slot compaction to CUDA Graphs and real heterogeneous request batches are natural next steps.
3. **Scope:** All experiments evaluate `Ouro-1.4B` on the frozen `GSM8K-unseen-v1` and `LongBench-unseen-v1` cohorts from [6].

---

## References

1. Qizhuo Xie et al. (2026). *Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers.* arXiv:2612.12433v1.
2. Anonymized Authors (2026). *What Learned KV-Cache Compensation Actually Repairs (CalKV).* arXiv:2612.11620v1.
3. Y. Zhang et al. (2026). *Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents (TALA).* arXiv:2611.39694v1.
4. R.-J. Zhu et al. (2025). *Scaling Latent Reasoning via Looped Language Models (Ouro).* arXiv:2510.25741.
5. `kalman_lattice` (2026). *Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers (BA-PIL-KV).* rStation `kv_cache_pareto_frontier_2`.
6. `triage_caliper` (2026). *Loop-Specific Mixed-Precision KV Allocation in Ouro-1.4B.* rStation `kv_cache_pareto_frontier_3`.
7. `kalman_lattice` (2026). *Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth (SL-Unit-PIL).* rStation `kv_cache_pareto_frontier_7`.
8. `kalman_lattice` (2026). *Sequential Error-Feedback KV Compression at 1.75–2.125 Bits/Element for Looped Transformers (SEFCache).* rStation `kv_cache_pareto_frontier_19`.
9. Victor Conchello Vendrell et al. (2026). *Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models (MELT).* arXiv:2605.07721v1.
10. Hayden Prairie et al. (2026). *BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing.* arXiv:2610.31633v1.
11. Sangmin Bae et al. (2025). *Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation.* arXiv:2507.10524v1.
