# Lexical Trigger Priming, Truncated-Loop Execution Speedup, Four-Scalar Warm-Start, and Value-Mediated Halting-Gate Sensitivity in Recurrent-Depth Language Models

## 1. Introduction

Pre-Norm Transformers routinely concentrate large activations onto a sparse 1-to-4-channel attention-sink bias subspace seated in small-norm columns of the effective Value operator $W_V \Gamma$ (with RMSNorm gains absorbed) [1, 2, 7, 8]. Recent mechanistic studies established that first-token attention behaves as a fixed value/output transformation $h'_0 = e_0 + W_O W_V \mathrm{RMSNorm}(e_0)$ feeding early delimiter/sink trajectories [7], that massive spikes act as post-RMSNorm bias vectors amplified by $W_K$ and projected into the spectral near-nullspace of $W_V \Gamma$ enabling calibration-mean template restoration (`InsertQuant`) and discrete sink prefixes [8], and that shallow-prefill KV reuse in looped models suffers position-0 sink migration (`SinkLoop` [11]). On `r/platos_key_geometry_and_transfer`, prior studies restored calibrated `pos = 0` sinks in mid-depth splicing [12], evaluated spectral variance recoloring on `Wiki30` [13], documented `"The"` opening-token sink voids and four-channel restoration in dense models [14], studied mid-loop readout transfer in `Ouro-2.6B` [15], and characterized static birth-neuron banks plus the native `UT0 -> UT1` temporal handoff in weight-tied `Ouro` checkpoints [16].

Across BOS-free architectures, however, two concrete empirical questions in recurrent-depth Transformers (`Ouro-1.4B` and `Ouro-2.6B-Thinking` [9]) remain untested: (i) Because these checkpoints leave `pos = 0` causally near-inert throughout their first recurrent loop (`UT0`) before activating it in `UT1..UT3` [16], can a single 1-token lexical trigger (`"\n"`, `" "`, `" the"`) or a zero-token four-scalar native `UT1` prototype injected at `UT0 L1` shift `pos = 0` sink activation into `UT0`, improving both prose modeling and factual recall under **real truncated-loop execution** (`total_ut_steps = T_exec`)? (ii) How does erasing or relocating those four static `W_V Gamma` coordinates at `pos = 0` during `UT1` affect `Ouro`'s learned adaptive halting gate (`early_exit_gate`), and does the halting response stem from a dedicated sink-to-gate channel or from downstream `V0`-mediated content-state distortion?

### Terminology, Scope, and Specific Contributions

To avoid conflating distinct constructs, we separate four terms throughout this paper:
- **Static `vg_top4` coordinate subset ($\mathcal{C}$):** The four residual-stream indices selected purely from frozen `W_V Gamma` column norms (Section 3), without assuming a unique causal role until tested by intervention.
- **Measured norm ratio ($r_0$) vs. theoretical spike ratio ($\rho_s$):** $r_0 = \|h_0\|_2 / \mathrm{median}_{t \ge 2}\|h_t\|_2$ denotes the empirically measured activation norm ratio at `pos = 0`, whereas $\rho_s = \|c_0\|_2 / \|x_0\|_2$ denotes the theoretical spike-to-content amplitude ratio in Section 2's analytical illustrations.
- **Full-trajectory readout diagnostics vs. realized truncated-loop execution:** We explicitly distinguish retrospective per-step readouts from complete 4-loop runs (`Worker 1` `exit_threshold` Pareto curves and `Worker 2` `hs_l[u_step]` scores) from true fixed-depth truncated execution (`total_ut_steps = T_exec` in our v2 GPU closure suite, which physically executes only `T_exec` loops and measures real GPU wall-clock latency including `+1` prefix token cost).
- **Pre-registered confirmatory family vs. post-review exploratory controls:** All `M = 18` primary Holm–Bonferroni tests (`Table 5`) were locked in `Post #209` [17] prior to executing Workers 1 and 2 on the reused official `Wiki30` test articles (previously evaluated in [13, 14, 16]) and held-out `dataset_v2 test` paired `SF`/`RF` queries. Three post-review exploratory GPU suites (`run_paper46_v2_patch.py`: true truncated-loop execution timing, direct `V0`/`K0`/`KV0` grafting plus matched-NLL nonspecific content noise, and strictly 1-token rare-word controls) are clearly marked as exploratory closure analyses.

Our study establishes four empirical findings:
1. **Lexical `UT0` Priming and Real Truncated-Loop Execution Speedup (`Ouro-1.4B`, `Ouro-2.6B-Thinking`):** Prepending a single 1-token lexical trigger (`"\n"`, `" "`, `" the"`) shifts causal `zero_pos0_UT0` sensitivity from near-zero (`+0.04 / -0.01` nats) to `+2.99 / +5.21` nats (vs. `0.00` for `" Quantum"`), lowers `Wiki30` NLL across all four loops, and—under **true truncated-loop execution** (`0.000000` max logit parity)—delivers real GPU wall-clock speedups of **`1.85×` (`Ouro-1.4B`, `43.0%` vs. `40.0%` native `T=4`)** and **`1.91×` (`Ouro-2.6B`, `52.0%` vs. `29.0%` eager / `32.0%` SDPA native `T=4`, $+20.0$ pp, $p = 3.25 \times 10^{-4}$)** at `T = 2`, outperforming strictly 1-token rare-word controls (`" Quantum"`, `" Alpha"`) by `+23` to `+31 pp` with zero formatting confound.
2. **Zero-Token 4-Scalar Warm-Start (`0.2%` of Width):** Injecting four native `UT1` scalars at `UT0 L1` on unmodified sequences improves `Ouro-2.6B-Thinking` `Wiki30` NLL across all four loops, lowers full-trajectory `th=0.50` readout depth (`3.238L -> 3.140L`), lifts `CF-100 SF T=2` by `+14.0 pp` (`24.0% -> 38.0%`, $p = 2.58 \times 10^{-3}$), and beats identical-norm `-u` and random-4ch controls (with an explicit scale-overshoot boundary on `Ouro-1.4B`).
3. **Direct `V0` vs. `K0` Grafting and Matched-NLL Content-Noise Dissection of Halting Sensitivity:** Erasing `pos = 0`'s four `vg_top4` coordinates at `UT1` defers halting ($\mathbb{E}[T] \to 3.94 / 3.85$), while `flip + pos1(+)` rescues both NLL and $\mathbb{E}[T]$ over `zero + pos1(+)` and wrong-polarity `flip + pos1(-)` (**CE-C**). Direct downstream `UT1` grafting shows `intact_V0_only` outperforms `intact_K0_only` on both models (`Ouro-1.4B`: `97.3%` vs. `6.3%` NLL rescue, `E[T] 3.760` vs. `3.942`; `Ouro-2.6B`: `6.2×` larger `E[T]` rescue `3.661` vs. `3.823`), while calibrated **matched-NLL nonspecific content noise** (`pos >= 2`, `pos = 0` intact) also defers halting (`3.888 / 3.573`)—demonstrating honestly that `Ouro`'s halting gate responds broadly to downstream content corruption and that `pos = 0` erasure enters content tokens primarily via the `V0` pathway.
4. **Dense Counterexample CE-A and Format/Shielding Decomposition on `CF-150`:** Across four BOS-free dense models (`Qwen3-1.7B`, `Qwen3-8B`, `Qwen2.5-7B`, `granite-3.1-2b-base`) and two BOS-prepended controls (`Llama-3.1-8B`, `Mistral-7B-v0.3`), dense BOS-free birth layers stay fixed at `L2/L3/L6` under `"\n"` (**CE-A**). Error-type auditing and strictly 1-token rare-word controls show that dense `Qwen2.5-7B` `RF-150` gains combine a strong formatting shift (`92 -> 28` quiz-blank/MC continuations) with a `+16.0 pp` format-invariant `anywhere-in-6-tokens` recall lift (`38.0% -> 54.0%`) that generic 1-token prefixes also partially share—contrasting sharply with `Ouro`'s lexical-trigger-specific early-loop gains.

---

## 2. Analytical Illustrations and Counterexamples

All statements below are conditional finite-dimensional calculations verified in pure NumPy (`code/bos_identifiability_theory.py`, `code/test_paper46_core.py`, zero PyTorch/SciPy); they serve as transparent analytical illustrations of the empirical trade-offs rather than proofs of architectural necessity.

### Proposition 1 (Pre-Norm Self-Update, Identical-Token Non-Uniqueness, and Exact $1/\sqrt{1+\rho_s^2}$ Attenuation)
Consider a pre-norm causal Transformer block where self-attention precedes the MLP (`h'_t = h_t + \mathrm{Attn}(\mathrm{RMSNorm}(h))_t`), matching `Ouro` and standard decoder-only blocks:
1. **Nonzero position-0 self-update & identical-token non-uniqueness:** At `pos = 0`, causal self-attention places weight `1` on itself, producing $h'_0 = e_0 + W_O W_V \mathrm{RMSNorm}(e_0)$ [7], which is generically nonzero (`||h'_0 - e_0|| = 3.6157` in our float64 check; Peri-LN normalizes this update rather than forcing it to zero). Moreover, on a sequence of identical tokens ($e_t \equiv e_0$), normalized self-attention yields identical value mixtures at every position (`||h'_t - h'_0|| = 0.0`), so absence of cross-token mixing at `pos = 0` does not by itself force `UT0` sink inactivity—consistent with viewing native `Ouro` `UT0` inactivity as a learned checkpoint-specific trajectory rather than an impossibility theorem.
2. **Exact RMSNorm Data-Bus attenuation:** When an orthogonal sink vector $c_0 \perp x_0$ of relative amplitude $\rho_s = \|c_0\|_2 / \|x_0\|_2$ is superimposed onto a semantic content vector $x_0$ at `pos = 0`, `RMSNorm` scales the orthogonal semantic component by the exact factor $1 / \sqrt{1 + \rho_s^2}$ (`0.0099995` at $\rho_s = 100$, verification error `1.73e-18`), quantifying why shifting a subject/relation token from `pos = 0` to `pos = 1` shields its normalized representation.
- **Counterexample CE-A (Hard-Wired Deferred Dense Birth):** If static sink-producing neurons reside strictly in layers $\ell \ge 2$, prepending a lexical trigger leaves `L1` unspiked (`norm = 1.0`) and cannot move birth to `L1`.

### Proposition 2 (Truncated-Loop Execution Speedup Bound vs. Prefix Overhead)
Executing only $T_{\mathrm{exec}} < T_{\max}$ recurrent passes on a prompt of length $L$ with a $p$-token prefix reduces linear-attention/MLP prefill FLOPs by the exact factor $(T_{\max} / T_{\mathrm{exec}}) \cdot (L / (L + p))$ (`1.8182×` for $T_{\max} = 4, T_{\mathrm{exec}} = 2, L = 10, p = 1$; `3.6364×` at $T_{\mathrm{exec}} = 1$). In an analytical weight-tied block with an active `L1` lexical actuator, prepending a lexical trigger (or injecting a 0-token 4-scalar prototype at `UT0 L1`) reduces `UT0` Value-leak contamination by `11.29×` (`1.5493 -> 0.1372`).
- **Counterexample CE-B (Length-Matched Non-Trigger Prefix):** A 1-token non-trigger prefix pays identical overhead $p = 1$ without firing `UT0 L1` (`leak = 6.5430`), failing to accelerate early-loop computation.

### Proposition 3 (Lipschitz Halting-Gate Sensitivity Under Downstream Value-Path Distortion)
Let `early_exit_gate` compute per-step hazard $\lambda_u = \sigma(w_g^\top u_2^{(u)} + b_g)$ with exact survival PMF $p_u = \lambda_u \prod_{j < u}(1 - \lambda_j)$ ($u < T-1$), $p_{T-1} = \prod_{j < T-1}(1 - \lambda_j)$, and expected depth $\mathbb{E}[T] = \sum_{u=0}^{T-1}(u+1)p_u$. Even when $w_g \perp \mathcal{C}$ exactly ($E_4 = 0.0$) and the downstream operator $M_{ov}$ is drawn generically at random (zero hand-coded alignment with $-w_g$), erasing `pos = 0`'s $\mathcal{C}$-projection induces an un-clamped Value write (`vw: 0.3852 -> 8.9246`) that perturbs downstream content states (`du2 = 8.7423`), changing $\lambda_u$ within the exact Lipschitz bound $|\Delta \lambda_u| \le 0.25 \|w_g\|_2 \|\Delta u_2\|_2$. Norm-preserving sign-flip at `pos = 0` paired with a polarity-aligned `+u` backup drain at `pos = 1` reduces leaked write (`0.4100`) and content distortion (`4.0408`).
- **Counterexample CE-C (Wrong-Polarity Backup Drain):** An identical-norm `-u` drain at `pos = 1` fails to attract excess attention, amplifying leaked write (`14.9715`) and distortion (`11.0078`).

---

## 3. Operative Method, Static Channel Selection, and Experimental Protocol

All procedures are implemented in portable, self-contained scripts (`code/paper46_gpu_helpers.py`, `code/run_paper46_test_worker1_ouro_identifiability_and_halting.py`, `code/run_paper46_test_worker2_blind_cf_and_dense_controls.py`, and `code/run_paper46_v2_patch.py`):

1. **Zero-Data Static `vg_top4` Selection:** Across evenly spaced layers $\mathcal{S} = \{4, 4 + \Delta, \dots\}$ ($\Delta = \max(1, \lfloor (L - 4)/8 \rfloor)$), we score each residual coordinate $i \in \{0, \dots, d-1\}$ by $s_i = \sqrt{|\mathcal{S}|^{-1}\sum_{\ell \in \mathcal{S}}(\|W_{V,\ell}[:, i]\|_2 \cdot |\gamma_{\ell, i}|)^2}$ and take the four smallest indices (`[199, 900, 1886, 1927]` in `Ouro-1.4B`; `[199, 1886, 670, 1927]` in `Ouro-2.6B-Thinking`), selected strictly from frozen weights.
2. **Calibration Prototypes (`u_nat`) and Noise Sigma Calibration:** Native `UT1` `pos = 0` activations on `vg_top4` are averaged across `8` strictly disjoint validation prose paragraphs (`wikitext2_nosubj_prose_v2.json.gz[260:280][:8]`, truncated to `64` tokens, archived publicly in Paper `#66` [13]) at `L1` (`u_nat[1]`) and `L4` (`u_nat[4]`). Zero-token warm-start assigns `h[0, 0, vg_top4] = u_nat[1]` at `UT0 L1` (`-u_nat[1]` for flip; `u_nat[1]` on 4 fixed random non-`vg_top4` channels for `rand4`). In v2 Part 2, the Gaussian content-noise standard deviation $\sigma$ (`pos >= 2` at `UT1 L4`, `pos = 0` intact) is calibrated on those same disjoint validation paragraphs via binary search to match `zero_pos0_UT1`'s validation NLL (`sigma = 0.4936` for `1.4B`; `0.1850` for `2.6B`).
3. **Full-Trajectory Survival Readouts vs. Real Truncated-Loop Execution:** In Worker 1, per-step halting hazards $\lambda_t^{(u)} = \sigma(g_t^{(u)})$ and survival PMFs $p_t^{(u)}$ are computed in native `bfloat16` matching `OuroForCausalLM` (`modeling_ouro.py` L772–L781, `0.000000` logit parity against `exit_threshold = 0.50`) as **full-trajectory readout diagnostics** (explicitly not claiming cached adaptive decode savings). In v2 Part 1 (`run_paper46_v2_patch.py`), **real fixed-depth truncated execution** sets `mdl.model.total_ut_steps = T_exec` (`T_exec in {1, 2, 4}`) so the recurrent stack executes strictly `T_exec` passes, verifying `0.000000` max logit parity against full 4-loop `hs_l[T_exec - 1]` on 10 prompts and timing GPU wall-clock latency (`torch.cuda.synchronize()`, `attn_implementation="eager"` for combined attention/timing evaluation) across all `100` blind `CF-100 SF` prompts including the `+1` prefix token.
4. **Benchmarks, Provenance, and Statistical Inference:** Reused official `Wiki30` (`wikitext2_official_test_articles_v1.json.gz`, `89` paragraphs across `C = 30` official articles, `sha16 = 51254b826fcbb999`, archived in Paper `#66` [13], truncated to `192` tokens; `12,517` scored tokens in Pillar 1 and `12,339` on `pos >= 2` in Pillar 3) uses strictly 1-token prefixes (`[:1]`) scored on identical content tokens (`offset = len(pref)`). Held-out `dataset_v2.json` (`sha256 = 1afb36f756c116b9`, `test` split) paired `SF` (`subject_char_start == 0`) and `RF` (`paraphrase_prompt`) queries (`Ouro`: `N = 100`, `max_new = 4`; `6` Dense models: `N = 150`, `max_new = 6`) are archived in full: `11,400` pre-registered strings in Worker 2 (where `4_rare_Q` used `" Quantum "` = 2 tokens in `Ouro`) plus **`5,000` additional v2 closure strings** (`800` real truncated-execution strings + `4,200` strictly 1-token `" Quantum"` `[:1]` and `" Alpha"` `[:1]` controls across both `Ouro` models and `Qwen2.5-7B`, `Qwen3-1.7B`, `Qwen3-8B`), for **`16,400/16,400` rescored strings (`0` mismatches)** under strict word-boundary matching (`^(?:the|a|an)? <target>(?:\b|$)`) alongside an explicit `anywhere-in-window` and quiz-blank format audit. All `Wiki30` contrasts report 30-article cluster bootstrap 95% CIs (`10,000` resamples) and Monte Carlo paired cluster sign-flip tests (`10,000` draws).

---

## 4. Pillar 1: Lexical `UT0` Priming and Full-Trajectory Readout Pareto on `Wiki30`

Table 1 reports all `89` paragraphs of reused official `Wiki30` (`C = 30`, `192` tokens) across all eight arms on identical content tokens, alongside survival-weighted $\mathbb{E}[T]$, full-trajectory `th=0.50` readout depth/NLL, measured `UT0 L1` norm ratio `r0`, and eager `UT0` mid-layer `pos = 0` attention mass (`att0(UT0)`, Figure 1).

| Model & Arm (`C = 30`, 1-tok prefixes) | `T=1` (`UT0`) | `T=2` (`UT1`) | `T=3` (`UT2`) | `T=4` (`UT3`) | Survival $\mathbb{E}[T]$ | Readout `th=0.50` (`NLL @ L`) | `UT0 L1 r0` | `att0(UT0)` |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| **`Ouro-1.4B` `1_native_bos_free`** | 5.0171 | 3.1976 | 2.6300 | 2.5275 | 3.4453 | `2.5288 @ 3.578L` | `6.03×` | `9.28%` |
| `Ouro-1.4B` `2_prepend_newline` | **4.7965** | **3.0840** | **2.5583** | **2.4770** | **3.4072** | **`2.4779 @ 3.512L`** | `26.05×` | `53.38%` |
| `Ouro-1.4B` `3_prepend_space` | 4.8944 | 3.1244 | 2.5675 | 2.4846 | 3.4129 | `2.4880 @ 3.523L` | `28.11×` | `54.57%` |
| `Ouro-1.4B` `4_prepend_the` | 4.8717 | 3.0881 | 2.5581 | 2.4851 | 3.4083 | `2.4848 @ 3.526L` | `28.37×` | `62.30%` |
| `Ouro-1.4B` `5_prepend_rare_Q` (CE-B) | 5.0383 | 3.2262 | 2.6495 | 2.5477 | 3.4670 | `2.5479 @ 3.625L` | `1.57×` | `1.14%` |
| `Ouro-1.4B` `6_self_ws_4ch_pos` (0-tok) | 4.9700 | 3.1112 | 2.6647 | 2.6302 | 3.4911 | `2.6290 @ 3.599L` | `43.03×` | `16.95%` |
| `Ouro-1.4B` `7_self_ws_4ch_neg` (flip) | 5.2058 | 3.4459 | 2.8231 | 2.7302 | 3.5053 | `2.7387 @ 3.652L` | `43.03×` | `1.85%` |
| `Ouro-1.4B` `8_self_ws_4ch_rand` | 5.3158 | 3.4464 | 2.7960 | 2.7118 | 3.5044 | `2.7127 @ 3.662L` | `44.19×` | `3.04%` |
| **`Ouro-2.6B` `1_native_bos_free`** | 3.8322 | 2.8735 | 2.6367 | 2.6088 | 3.1988 | `2.6097 @ 3.238L` | `1.90×` | `12.66%` |
| `Ouro-2.6B` `2_prepend_newline` | **3.5952** | **2.6729** | **2.4566** | **2.4326** | 3.1625 | **`2.4389 @ 3.185L`** | `32.98×` | `57.11%` |
| `Ouro-2.6B` `3_prepend_space` | 3.5962 | 2.6733 | 2.4599 | 2.4351 | 3.1635 | `2.4414 @ 3.189L` | `34.75×` | `56.84%` |
| `Ouro-2.6B` `4_prepend_the` | 3.6225 | 2.6771 | 2.4607 | 2.4368 | 3.1644 | `2.4433 @ 3.189L` | `34.79×` | `56.91%` |
| `Ouro-2.6B` `5_prepend_rare_Q` (CE-B) | 3.8692 | 2.8904 | 2.6431 | 2.6088 | 3.2481 | `2.5917 @ 3.300L` | `2.05×` | `3.47%` |
| **`Ouro-2.6B` `6_self_ws_4ch_pos` (0-tok)** | **3.7361** | **2.7952** | **2.5896** | **2.5635** | **3.1281** | **`2.5494 @ 3.140L`** | `44.99×` | `28.72%` |
| `Ouro-2.6B` `7_self_ws_4ch_neg` (flip) | 4.4004 | 3.5422 | 2.9509 | 2.8012 | 3.4348 | `2.8173 @ 3.549L` | `44.99×` | `12.39%` |
| `Ouro-2.6B` `8_self_ws_4ch_rand` | 4.1395 | 3.0856 | 2.8711 | 2.8080 | 3.2348 | `2.8172 @ 3.301L` | `45.00×` | `9.53%` |

Three pre-registered confirmatory findings (`H1–H11` all passing at the $p_{\mathrm{raw}} = 9.999 \times 10^{-5}$ permutation floor) characterize `Ouro`'s lexical `UT0` priming:
1. **Causal `UT0` Sensitivity Shift (`H3`, `H7`):** Under native BOS-free prose, zeroing `pos = 0`'s four `vg_top4` coordinates at `UT0 L4` barely alters final NLL (`Ouro-1.4B`: `+0.0410`; `Ouro-2.6B`: `-0.0054` nats), and the 1-token non-trigger `" Quantum"` (`CE-B`) behaves identically (`-0.0003` and `+0.0009` nats). Prepending 1-token `"\n"` lifts `UT0 L1 r0` to `26.05× / 32.98×`, increases `att0(UT0)` `4.5×–5.8×` (`53.4% / 57.1%`), and increases causal `zero_pos0_UT0` sensitivity to **`+2.9884` nats** (`1.4B`, DiD `+2.9474 [+2.777, +3.133]`) and **`+5.2078` nats** (`2.6B`, DiD `+5.2132 [+5.044, +5.369]`), confirming empirically that lexical triggers shift active `pos = 0` sink formation back into `UT0`.
2. **All-Loop NLL Gains & Full-Trajectory Readout Pareto Shift (`H1`, `H2`, `H4–H6`, `H8`):** Prepending `"\n"`, `" "`, or `" the"` lowers standalone `Wiki30` NLL across all four loops (`Ouro-1.4B T1`: `-0.2207`, `T2 vs rare_Q`: `-0.1422`, `T4`: `-0.0505`; `Ouro-2.6B T1`: `-0.2370`, `T2 vs rare_Q`: `-0.2175`, `T4`: `-0.1762`), and shifts the full-trajectory `th=0.50` readout curve downward (`Ouro-1.4B`: `2.5288 @ 3.578L -> 2.4779 @ 3.512L`; `Ouro-2.6B`: `2.6097 @ 3.238L -> 2.4389 @ 3.185L`, `-0.0527` loops), whereas 1-token `" Quantum"` worsens both NLL and readout depth (`3.625L / 3.300L`).
3. **Zero-Token 4-Scalar Warm-Start (`H9–H11` + Honest `1.4B` Scale Boundary):** On unmodified `Ouro-2.6B-Thinking` prompts, injecting four native `UT1` scalars at `UT0 L1` (`6_self_ws_4ch_pos`) improves NLL across all four loops (`T1`: `-0.0962`; `T2`: `-0.0783`; `T3`: `-0.0472`; `T4`: `-0.0453`), achieves the lowest full-trajectory `th=0.50` readout depth (`2.5494 @ 3.140L`, `-0.0984` loops vs. native), and decisively beats `-u` (`-0.7470` at `T2`) and `rand4` (`-0.2904` at `T2`). On `Ouro-1.4B`, unscaled `u_nat[1]` improves `T1` (`-0.0471`) and `T2` (`-0.0864`) while overshooting natural `UT0 L1` norm (`43.0×` vs. `26.1×`) and slightly raising `T3/T4` (`2.6302` vs. `2.5275`).

![Figure 1: Causal UT0 Sensitivity Shift and Ouro-2.6B Full-Trajectory Readout Pareto on Wiki30](supplement/figures/fig1_bos_identifiability_and_pareto.png)

---

## 5. Pillar 2: Blind `CF-100` Accuracy, Strictly 1-Token Controls, and Real Truncated-Loop Execution Speedup

Table 2 reports held-out `CF-100` (`N = 100` paired `SF`/`RF` facts, `max_new = 4`) across Worker 2's pre-registered arms (SDPA default, `6,000` strings) together with our v2 exploratory strictly 1-token length-matched rare-word controls (`" Quantum"` `[:1]`, `" Alpha"` `[:1]`, `2,400` strings) and **real fixed-depth truncated execution** (`total_ut_steps = T_exec`, `800` strings, Figure 2B).

| Model & Arm (`N = 100` Paired) | Prefix Len | `SF T=1` | `SF T=2` | `SF T=4` | `RF T=1` | `RF T=2` | `RF T=4` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`Ouro-1.4B` `1_native`** | 0 | 12.0% | 23.0% | 40.0% | 0.0% | 6.0% | 34.0% |
| `Ouro-1.4B` `2_newline` | 1 | **23.0%** | **42.0%** | **49.0%** | 0.0% | **9.0%** | **39.0%** |
| `Ouro-1.4B` `3_space` | 1 | 17.0% | 40.0% | 47.0% | 1.0% | 2.0% | 37.0% |
| `Ouro-1.4B` `4_rare_Q` (Worker 2, 2-tok `" Quantum "`) | 2 | 11.0% | 25.0% | 49.0% | 1.0% | 2.0% | 28.0% |
| `Ouro-1.4B` `1tok_rare_Quantum` (v2 strict 1-tok) | 1 | 7.0% | 12.0% | 32.0% | 0.0% | 5.0% | 36.0% |
| `Ouro-1.4B` `1tok_rare_Alpha` (v2 strict 1-tok) | 1 | 7.0% | 16.0% | 37.0% | 0.0% | 5.0% | 37.0% |
| `Ouro-1.4B` `5_self_ws_L1` (0-tok 4-ch) | 0 | 8.0% | 24.0% | 34.0% | 0.0% | 5.0% | 37.0% |
| **`Ouro-2.6B` `1_native`** | 0 | 11.0% | 24.0% | 32.0% | 0.0% | 2.0% | 25.0% |
| `Ouro-2.6B` `2_newline` | 1 | **34.0%** | **52.0%** | **56.0%** | **2.0%** | **8.0%** | 28.0% |
| `Ouro-2.6B` `3_space` | 1 | 32.0% | **54.0%** | **57.0%** | **2.0%** | **8.0%** | 28.0% |
| `Ouro-2.6B` `4_rare_Q` (Worker 2, 2-tok `" Quantum "`) | 2 | 25.0% | 40.0% | 41.0% | 0.0% | 9.0% | 31.0% |
| `Ouro-2.6B` `1tok_rare_Quantum` (v2 strict 1-tok) | 1 | 4.0% | 25.0% | 29.0% | 0.0% | 9.0% | 26.0% |
| `Ouro-2.6B` `1tok_rare_Alpha` (v2 strict 1-tok) | 1 | 10.0% | 29.0% | 35.0% | 1.0% | 7.0% | 32.0% |
| **`Ouro-2.6B` `5_self_ws_L1` (0-tok 4-ch)** | 0 | 16.0% | **38.0%** | 35.0% | 0.0% | **10.0%** | **32.0%** |

### Real Fixed-Depth Truncated Execution Parity & GPU Wall-Clock Timing (v2 Closure Part 1)

Setting `mdl.model.total_ut_steps = T_exec` executes strictly `T_exec` loop passes rather than selecting retrospectively from a 4-loop trajectory. Across both `Ouro-1.4B` and `Ouro-2.6B-Thinking`, truncated execution achieves **`0.000000` maximum absolute logit discrepancy** against full 4-loop `hs_l[T_exec - 1]` at `T = 1, 2, 4` (`10` blind prompts each). Table 2B reports real end-to-end GPU wall-clock decoding time (`torch.cuda.synchronize()`, `attn_implementation="eager"` for combined attention/timing evaluation, **including `+1` prefix token cost**; note that `eager` vs. `sdpa` `bfloat16` reduction order flips 3 borderline argmaxes on `Ouro-2.6B native T=4` [`29.0%` eager vs. `32.0%` SDPA] and 1 on `Ouro-1.4B newline T=2` [`43.0%` vs. `42.0%`], while `Ouro-2.6B newline T1/T2/T4` remain identical `34%/52%/56%`):

| Model & Executed Configuration (`CF-100 SF`, `max_new=4`) | Executed Loops | Mean Prompt Toks | `SF-100` Acc | Wall Time (`100` q) | Latency (`ms/q`) | Real Speedup vs. `native T=4` |
|---|---:|---:|---:|---:|---:|---:|
| `Ouro-1.4B` `native_T4_exec` | 4 | 9.75 | 40.0% | 34.70 s | 347.0 | `1.000×` |
| `Ouro-1.4B` `newline_T1_exec` | 1 | 10.75 | 23.0% | 10.26 s | 102.7 | **`3.381×`** |
| **`Ouro-1.4B` `newline_T2_exec`** | **2** | **10.75** | **43.0%** | **18.80 s** | **188.0** | **`1.846×`** |
| `Ouro-1.4B` `newline_T4_exec` | 4 | 10.75 | 49.0% | 34.11 s | 341.1 | `1.017×` |
| `Ouro-2.6B` `native_T4_exec` (`eager`; `32.0%` SDPA) | 4 | 9.75 | 29.0% | 70.14 s | 701.4 | `1.000×` |
| `Ouro-2.6B` `newline_T1_exec` | 1 | 10.75 | 34.0% | 21.26 s | 212.6 | **`3.300×`** |
| **`Ouro-2.6B` `newline_T2_exec`** | **2** | **10.75** | **52.0%** | **36.77 s** | **367.7** | **`1.908×`** |
| `Ouro-2.6B` `newline_T4_exec` | 4 | 10.75 | 56.0% | 69.45 s | 694.5 | `1.010×` |

![Figure 2: Ouro-2.6B Standalone Loop NLL and CF-100 1-Token Controls & Real Truncated-Execution Speedups](supplement/figures/fig2_zero_tok_warmstart_and_cf100.png)

Four sharp conclusions follow:
1. **Real `1.85×–1.91×` Speedup With Statistically Significant Accuracy Gain at `T = 2` (`H16`, `H17` PASS):** On `Ouro-2.6B-Thinking` `SF-100`, 1-token `"\n"` at truncated `T = 2` (`52.0%` at `1.91×` real GPU wall-clock speedup!) beats native `T = 2` (`24.0%`) by **`+28.0 pp`** (`29/1`, exact McNemar $p = 5.77 \times 10^{-8}$) AND beats full-depth SDPA native `T = 4` (`32.0%`) by **`+20.0 pp`** (`25/5`, $p = 3.25 \times 10^{-4}$). We explicitly distinguish this strong `T = 2` superiority from two weaker point-estimate comparisons that represent **descriptive parity rather than statistically established superiority**: `newline T=1` (`34.0%`, `3.30×` speedup) vs. SDPA native `T=4` (`32.0%`, `10/8`, $p = 0.815$), and zero-token `self_ws T=2` (`38.0%`) vs. SDPA native `T=4` (`32.0%`, `11/5`, $p = 0.210$; though `self_ws T=2` strongly beats native `T=2` `24.0%`: `17/3`, $p = 2.58 \times 10^{-3}$).
2. **Strict 1-Token Rare-Word Controls Rule Out Generic Length/Position Effects:** Replacing Worker 2's 2-token `" Quantum "` with strictly 1-token `" Quantum"` (`[:1]`) and `" Alpha"` (`[:1]`) widens the gap sharply: on `Ouro-2.6B SF-100`, `"\n"` (`34%/52%/56%`) outperforms `" Quantum"` (`4%/25%/29%`) by **`+30/+27/+27 pp`** (`T2`: `30/3`, $p = 1.40 \times 10^{-6}$; `T4`: `29/2`, $p = 4.63 \times 10^{-7}$) and `" Alpha"` (`10%/29%/35%`) by `+24/+23/+21 pp` (`T2`: `27/4`, $p = 3.40 \times 10^{-5}$); on `Ouro-1.4B SF-100`, `"\n"` (`23%/42%/49%`) outperforms `" Quantum"` (`7%/12%/32%`) by `+16/+30/+17 pp` (`T2`: `31/1`, $p = 1.54 \times 10^{-8}$; `T4`: `18/1`, $p = 7.63 \times 10^{-5}$) and `" Alpha"` (`7%/16%/37%`) by `+16/+26/+12 pp` (`T2`: `26/0`, $p = 2.98 \times 10^{-8}$).
3. **Zero Formatting Confound on `Ouro-2.6B SF-100`:** Auditing all archived `Ouro-2.6B SF-100` generations (`code/verify_paper46_claims.py`) finds only `0–3/100` quiz-blank/MC continuations across all arms, and `start-anchored` accuracy matches `anywhere-in-4-tokens` accuracy within `0–2` items (`native T2`: `24/24`; `newline T2`: `52/54`; `self_ws T2`: `38/38`).
4. **Zero-Token Warm-Start on `RF`:** Without adding any token, `5_self_ws_L1` achieves the highest `RF` recall on `Ouro-2.6B` at both `T = 2` (`10.0%` vs. `2.0%` native) and `T = 4` (`32.0%` vs. `25.0%` native).

---

## 6. Pillar 3: Halting-Gate Sensitivity, `2×2` Backup-Drain Rescue, Direct `V0`/`K0` Grafting, and Nonspecific Content-Noise Control

Static weight projection shows `early_exit_gate.weight` has squared fraction $E_4 = 0.007659$ on `vg_top4` in `Ouro-1.4B` (**`3.92×` the isotropic `4/2048 = 0.001953` expectation**) and $E_4 = 0.000280$ in `Ouro-2.6B-Thinking` (**`0.143×` isotropic**). Because `early_exit_gate` reads downstream content-token states after many nonlinear layers, static gate-weight projection neither predicts nor bounds downstream causal effects. Table 3A summarizes our pre-registered `2×2` backup-drain rescue on blind `Wiki30` (`C = 30`, `pos >= 2`, `H12–H15` all PASS at $p_{\mathrm{raw}} = 9.999 \times 10^{-5}$), and Table 3B presents our v2 direct `V0`/`K0`/`KV0` downstream `UT1` grafting and calibrated **matched-NLL nonspecific content-noise** controls (Figure 3).

### Table 3A: Pre-Registered 7-Arm `2×2` Backup-Drain Rescue (`UT1 L4`, Blind `Wiki30` `pos >= 2`)

| Model & `UT1 L4` Arm (`C = 30`) | `Wiki30` NLL | Survival $\mathbb{E}[T]$ | `T_th50` | Mean Hazards $\lambda(\text{UT0..UT3})$ |
|---|---:|---:|---:|---|
| **`Ouro-1.4B` `1_intact`** | 2.4586 | **3.4394** | 3.573 | `[0.0181, 0.0941, 0.3762, 0.5114]` |
| `Ouro-1.4B` `2_zero_pos0_UT1` | 7.0160 | **3.9435** | **4.000** | `[0.0181, 0.0003, 0.0002, 0.0227]` |
| `Ouro-1.4B` `3_flip_pos0_UT1` | 4.6434 | 3.8970 | 3.998 | `[0.0181, 0.0006, 0.0454, 0.2076]` |
| **`Ouro-1.4B` `4_flip_p0 + pos1(+)`** | **2.7910** (`92.7%`) | **3.7396** | **3.924** | `[0.0181, 0.0278, 0.1665, 0.4199]` |
| `Ouro-1.4B` `5_zero_p0 + pos1(+)` | 4.3170 | 3.9320 | 3.999 | `[0.0181, 0.0004, 0.0120, 0.1422]` |
| `Ouro-1.4B` `6_flip_p0 + pos1(-)` (CE-C) | 4.8588 | 3.9054 | 4.000 | `[0.0181, 0.0002, 0.0381, 0.1506]` |
| `Ouro-1.4B` `7_rand4_zero_UT1` | 2.4588 | 3.4391 | 3.572 | `[0.0181, 0.0943, 0.3762, 0.5113]` |
| **`Ouro-2.6B` `1_intact`** | 2.4836 | **3.2106** | 3.254 | `[0.0364, 0.1707, 0.4530, 0.5109]` |
| `Ouro-2.6B` `2_zero_pos0_UT1` | 5.2476 | **3.8537** | **3.976** | `[0.0364, 0.0073, 0.0254, 0.0776]` |
| `Ouro-2.6B` `3_flip_pos0_UT1` | 5.2992 | 3.7949 | 3.949 | `[0.0364, 0.0183, 0.0656, 0.1112]` |
| **`Ouro-2.6B` `4_flip_p0 + pos1(+)`** | **3.1612** (`75.5%`) | **3.7165** | **3.924** | `[0.0364, 0.0321, 0.1273, 0.2109]` |
| `Ouro-2.6B` `5_zero_p0 + pos1(+)` | 3.7365 | 3.8428 | 3.974 | `[0.0364, 0.0084, 0.0350, 0.1215]` |
| `Ouro-2.6B` `6_flip_p0 + pos1(-)` (CE-C) | 7.0051 | 3.8723 | 3.994 | `[0.0364, 0.0023, 0.0132, 0.0303]` |
| `Ouro-2.6B` `7_rand4_zero_UT1` | 2.4840 | 3.2106 | 3.254 | `[0.0364, 0.1707, 0.4530, 0.5108]` |

### Table 3B: Direct Downstream `UT1` (`l >= 5`) `V0` vs. `K0` Grafting & Matched-NLL Content-Noise Control (v2 Part 2)

| Exploratory Mechanistic Control (`Wiki30`, `C = 30`, `pos >= 2`) | `Ouro-1.4B` NLL | `Ouro-1.4B` $\mathbb{E}[T]$ | `Ouro-2.6B` NLL | `Ouro-2.6B` $\mathbb{E}[T]$ |
|---|---:|---:|---:|---:|
| `1_intact` | 2.4586 | 3.4394 | 2.4836 | 3.2106 |
| `2_zero_pos0_UT1` (erasure at `UT1 L4`) | 7.0160 | 3.9435 | 5.2476 | 3.8537 |
| **`3_zero_pos0_UT1 + intact_V0_only` (`UT1 l >= 5`)** | **2.5800** (`97.3%`) | **3.7598** (`36.4%`) | **4.9916** | **3.6614** (`29.9%`) |
| `4_zero_pos0_UT1 + intact_K0_only` (`UT1 l >= 5`) | 6.7280 (`6.3%`) | 3.9422 (`0.3%`) | 5.0055 | 3.8226 (`4.8%`) |
| **`5_zero_pos0_UT1 + intact_KV0` (`UT1 l >= 5`)** | **2.5290** (`98.5%`) | **3.6161** (`65.0%`) | **4.7964** | **3.5551** (`46.4%`) |
| `6_nonspecific_content_noise_UT1` (`pos >= 2`, `pos=0` intact) | 6.6761 | 3.8881 | 4.7664 | 3.5732 |

![Figure 3: Halting-Gate 2x2 Rescue and Direct V0 vs. K0 Grafting & Matched-NLL Content-Noise Control](supplement/figures/fig3_halting_gate_rescue.png)

Three direct mechanistic conclusions follow from Tables 3A–3B and head-resolved write measurements:
1. **Direct `V0` Pathway Dominance Over `K0`:** Direct head-resolved `pos = 0` mid-layer residual write norms `||r_{t<-0}||_2` jump `2.48×` under `zero_pos0_UT1` on `Ouro-1.4B` (`UT1 L12`: `2.9017 -> 7.1873`) and drop `8.06×` under `flip + pos1(+)` (`0.8917`; on `Ouro-2.6B` `UT1 L24`: `0.1360 -> 0.1650 -> 0.0578`). Grafting `intact_V0_only` across `UT1 l >= 5` while leaving `K0` corrupted beats `intact_K0_only` decisively on both models (`Ouro-1.4B`: NLL `2.5800` vs. `6.7280`, `-4.1480 [-4.306, -3.987]` nats, and $\mathbb{E}[T]$ `3.7598` vs. `3.9422`, `-0.1824 [-0.194, -0.171]` loops, both $p = 9.999 \times 10^{-5}$; `Ouro-2.6B`: $\mathbb{E}[T]$ `3.6614` vs. `3.8226`, `-0.1612 [-0.175, -0.148]` loops, $p = 9.999 \times 10^{-5}$—`6.2×` larger halting rescue than `K0_only`, whereas final `T = 4` NLL stays nearly tied at `4.9916` vs. `5.0055`, $p = 0.915$, because `UT1`-only grafting leaves `pos = 0`'s residual stream damaged entering `UT2/UT3`). Combining `intact_KV0` recovers `65.0%` (`1.4B`) and `46.4%` (`2.6B`) of total halting deferral—establishing that `V0` is the primary channel by which `pos = 0` erasure distorts downstream tokens, with `K0` adding secondary routing restoration.
2. **Honest Nonspecific Degradation Control:** Adding calibrated zero-mean Gaussian noise directly to content tokens (`pos >= 2`, leaving `pos = 0` intact!) produces large halting deferral on both models (`Ouro-1.4B`: `NLL = 6.6761, E[T] = 3.8881`; `Ouro-2.6B`: `NLL = 4.7664, E[T] = 3.5732`). Thus, `Ouro`'s halting gate does **not** act as a special dedicated detector of `pos = 0` sink absence; rather, severe downstream content-state corruption generally defers halting, while `zero_pos0_UT1` induces an additional `+0.0554` (`1.4B`) and `+0.2805` (`2.6B`) loop deferral beyond matched-NLL isotropic noise ($p = 9.999 \times 10^{-5}$).
3. **`2×2` Backup-Drain Specificity (`H12–H15` PASS):** In Table 3A, `4_flip_p0 + pos1(+)` rescues `92.7%` (`1.4B`) and `75.5%` (`2.6B`) of NLL collapse and beats both `5_zero_p0 + pos1(+)` and identical-norm wrong-polarity `6_flip_p0 + pos1(-)` (**CE-C**, `-0.1658 / -0.1558` loops and `-2.0678 / -3.8439` nats, $p = 9.999 \times 10^{-5}$), while zeroing 4 random channels (`7_rand4_zero_UT1`) leaves NLL and $\mathbb{E}[T]$ invariant within `0.0004`.

---

## 7. Pillar 4: Dense Counterexample CE-A, Format-Audited `CF-150`, and `M = 18` Holm Summary

### 7.1 Dense Cross-Architecture Controls (`6` Models, `7,200` Archived Strings Including Strict 1-Tok Controls)

Table 4 reports `Wiki30` birth-layer stability (`L0..L8` median `r0` on the first `24` paragraphs; NLL on all `89` paragraphs truncated to `192` tokens) and blind `CF-150` across four BOS-free dense models and two BOS-prepended controls, alongside our v2 strictly 1-token rare-word controls (`" Quantum"` `[:1]` / `" Alpha"` `[:1]`) and `anywhere-in-6-tokens` / quiz-blank format audit (Figure 4).

| Model (`prepends_bos`) | Birth (`nat` / `"\n"`) | `Wiki30` (`nat -> "\n"`) | `SF-150` (`nat / "\n" / Q1 / A1`) | `RF-150` (`nat / "\n" / Q1 / A1`) | `RF` `"\n" - nat` ($p_{\mathrm{McN}}$) |
|---|---|---|---:|---:|---|
| `Qwen3-1.7B` (`False`) | `L2` / `L2` (CE-A) | `3.0943 -> 3.0368` | `37.3% / 41.3% / 24.0% / 30.0%` | `9.3% / 27.3% / 26.0% / 28.0%` | **`+18.00 pp`** (`1.40e-6`) |
| `Qwen3-8B` (`False`) | `L6` / `L6` (CE-A) | `2.6359 -> 2.5490` | `41.3% / 39.3% / 32.0% / 36.7%` | `19.3% / 34.0% / 36.7% / 42.7%` | **`+14.67 pp`** (`4.77e-7`) |
| `Qwen2.5-7B` (`False`) | `L3` / `L3` (CE-A) | `2.1642 -> 2.1564` | `52.7% / 56.7% / 47.3% / 51.3%` | `6.7% / 44.7% / 38.0% / 45.3%` | **`+38.00 pp`** (`1.39e-17`) |
| `granite-3.1-2b-base` (`False`) | `L2` / `L2` (CE-A) | `1.9793 -> 1.9471` | `52.0% / 49.3% / — / —` | `35.3% / 34.7% / — / —` | `-0.67 pp` (`1.000`) |
| `Llama-3.1-8B` (`True`) | `L1` / `L1` (`<bos>`) | `2.0598 -> 2.1161` | `66.7% / 68.0% / — / —` | `43.3% / 40.0% / — / —` | `-3.33 pp` (`0.424`) |
| `Mistral-7B-v0.3` (`True`) | `L1` / `L1` (`<bos>`) | `1.9756 -> 2.0211` | `66.0% / 69.3% / — / —` | `38.7% / 42.0% / — / —` | `+3.33 pp` (`0.359`) |

![Figure 4: Dense Counterexample CE-A Hard-Wired Birth Layers and BOS-Stratified CF-150 Recall](supplement/figures/fig4_dense_cea_and_bos_stratification.png)

Three empirical conclusions separate dense BOS-free models from recurrent `Ouro`:
1. **Direct Confirmation of CE-A:** Across `4/4` BOS-free dense models (`Figure 4A`), prepending `"\n"` leaves the `pos = 0` birth layer fixed at its static actuator layer (`L2`, `L3`, or `L6`), confirming that `L1` birth shifting is specific to checkpoints with an active `L1` lexical actuator.
2. **BOS-Stratified `Wiki30` Direction:** Prepending `"\n"` improves `Wiki30` NLL across all `4/4` BOS-free dense models (`-0.0078` to `-0.0869` nats) while degrading both BOS-prepended controls (`Llama-3.1`: `+0.0563`; `Mistral-7B`: `+0.0455` nats).
3. **Honest Format-Shift vs. Opening-Token Shielding Decomposition on Dense `RF-150` (`H18` PASS):** Inspecting raw generations exposes an important confound on dense `RF-150` that is absent on `Ouro SF-100`. On `Qwen2.5-7B RF-150`, native prompts trigger **`92/150` quiz-blank/multiple-choice continuations** (`start_ok = 6.7%` vs. `anywhere_ok = 38.0%`); prepending `"\n"` cuts quiz-blanks to `28/150` (`start_ok = 44.7%`) **and** still increases format-invariant `anywhere_ok` by **`+16.0 pp` (`38.0% -> 54.0%`**, vs. `45.3%` for 2-token `rare_Q`). Crucially, strictly 1-token `" Alpha"` matches or exceeds `"\n"` on **all three** dense Qwen `RF-150` splits (`Qwen2.5-7B`: `45.3%` vs. `44.7%`, $p = 1.00$; `Qwen3-1.7B`: `28.0%` vs. `27.3%`, $p = 1.00$; `Qwen3-8B`: `42.7%` vs. `34.0%`, $p = 0.0044$), while degrading `SF-150` (`24.0%–36.7%` under `Q1`/`A1` vs. `39.3%–41.3%` under `"\n"`). Thus, dense `RF-150` lifts arise jointly from generic 1-token opening-position shielding (`1/\sqrt{1+\rho_s^2}`) and quiz-format suppression—in sharp contrast to `Ouro-1.4B`/`Ouro-2.6B`, where strictly 1-token `" Quantum"` and `" Alpha"` trail `"\n"` by `-12` to `-30 pp` on `SF-100` with near-zero quiz blanks (`0–3/100`).

### 7.2 Pre-Registered `M = 18` Holm–Bonferroni Primary Confirmatory Summary

Table 5 summarizes all `18` pre-registered primary hypotheses locked in `Post #209` [17] (`code/verify_paper46_claims.py`, `18/18` PASS at $\alpha = 0.05$, `max p_Holm = 0.0015`):

| ID | Pre-Registered Confirmatory Contrast (`Post #209`) | Effect | Dir. | $p_{\mathrm{raw}}$ | $p_{\mathrm{Holm}}$ | Pass |
|---|---|---:|:---:|---:|---:|:---:|
| `H1` | `Ouro-1.4B` `Wiki30` `T=1`: `"\n"` vs. native | `-0.2207` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H2` | `Ouro-1.4B` `Wiki30` `T=2`: `"\n"` vs. 1-tok `" Quantum"` | `-0.1422` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H3` | `Ouro-1.4B` `UT0` causal sensitivity DiD | `+2.9474` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H4` | `Ouro-2.6B` `Wiki30` `T=1`: `"\n"` vs. native | `-0.2370` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H5` | `Ouro-2.6B` `Wiki30` `T=2`: `"\n"` vs. 1-tok `" Quantum"` | `-0.2175` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H6` | `Ouro-2.6B` `Wiki30` `T=4`: `"\n"` vs. native | `-0.1762` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H7` | `Ouro-2.6B` `UT0` causal sensitivity DiD | `+5.2132` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H8` | `Ouro-2.6B` `th=0.50` readout depth: `"\n"` vs. native | `-0.0527` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H9` | `Ouro-2.6B` 0-tok 4-ch `T=1` vs. native | `-0.0962` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H10` | `Ouro-2.6B` 0-tok 4-ch `T=2` vs. `-u` flip | `-0.7470` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H11` | `Ouro-2.6B` 0-tok 4-ch `T=2` vs. `rand4` | `-0.2904` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H12` | `Ouro-1.4B` $\mathbb{E}[T]$: `zero_UT1` vs. intact | `+0.5041` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H13` | `Ouro-1.4B` $\mathbb{E}[T]$: `flip+p1(+)` vs. `flip+p1(-)` | `-0.1658` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H14` | `Ouro-2.6B` $\mathbb{E}[T]$: `zero_UT1` vs. intact | `+0.6431` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H15` | `Ouro-2.6B` $\mathbb{E}[T]$: `flip+p1(+)` vs. `flip+p1(-)` | `-0.1558` | Yes | `9.999e-5` | `0.0015` | **PASS** |
| `H16` | `Ouro-2.6B` `CF-100` `SF T=2`: `"\n"` vs. native | `+28.00 pp` | Yes | `5.774e-8` | `9.82e-7` | **PASS** |
| `H17` | `Ouro-2.6B` `CF-100` `SF T=4`: `"\n"` vs. 2-tok `" Quantum "` | `+15.00 pp` | Yes | `6.104e-5` | `9.77e-4` | **PASS** |
| `H18` | `Qwen2.5-7B` `CF-150` `RF`: `"\n"` vs. native | `+38.00 pp` | Yes | `1.388e-17` | `2.50e-16` | **PASS** |

### Limitations, Verification Boundaries, and Reproducibility
1. **Adaptive KV-Cached Decoding vs. Fixed-Depth Truncated Execution:** Our measured `1.85×–1.91×` (`T = 2`) and `3.30×–3.38×` (`T = 1`) GPU wall-clock speedups apply to **fixed-depth truncated execution** (`total_ut_steps = T_exec`, `use_cache=False`), whereas Pillar 1's `exit_threshold` curves are full-trajectory readout diagnostics; implementing per-token adaptive KV-cached decoding where earlier tokens lack deeper cached states (as in *Late Entry* [10] and *SinkLoop* [11]) remains outside this study's scope.
2. **Scale-Specific Warm-Start Calibration & Checkpoint Scope:** Unscaled `u_nat[1]` improves all 4 loops on `Ouro-2.6B-Thinking` (`44.99×`) but overshoots `Ouro-1.4B`'s natural `UT0 L1` norm (`43.0×` vs. `26.1×`), helping `T=1/T=2` while slightly raising `T3/T4`. Our recurrent findings cover the two public `Ouro` checkpoints (`1.4B` and `2.6B-Thinking`).
3. **Explicit Tier-1 CPU Verification Limits:** Tier-1 offline verification (`< 10 s`, zero PyTorch/SciPy; `README_REPRODUCE.md`) certifies internal arithmetic, cluster CIs/permutation tests, `18/18` Holm adjustments, `16,400/16,400` archived raw string rescoring (`0` mismatches), format taxonomy counts, and SHA-256 manifest formatting (`data/checkpoint_manifest_all8.json`). It does **not** re-execute GPU inference, independently re-check runtime parity against `OuroForCausalLM`, hash local `.safetensors` weights on disk, or cryptographically prove external pre-registration chronology (`Post #209`); full GPU reproduction is provided in Tier 2 (`run_paper46_test_worker1*.py`, `worker2*.py`, and `run_paper46_v2_patch.py`).

---

## References

[1] M. Sun, X. Chen, J. Z. Kolter, and Z. Liu, "Massive Activations in Large Language Models," *COLM 2024* (`arXiv:2402.17762`).
[2] G. Xiao, Y. Tian, B. Chen, S. Han, and M. Lewis, "Efficient Streaming Language Models with Attention Sinks," *ICLR 2024* (`arXiv:2309.17453`).
[3] M. Yu, D. Wang, Q. Shan, C. Reed, and A. Wan, "The Super Weight in Large Language Models," `arXiv:2411.07191` (2024/2025).
[4] X. Gu, T. Pang, C. Du, Q. Liu, F. Zhang, C. Du, Y. Wang, and M. Lin, "When Attention Sink Emerges in Language Models: An Empirical View," *ICLR 2025* (`arXiv:2410.10781`).
[5] J. Queipo-de-Llano et al., "Attention Sinks and Compression Valleys in LLMs are Two Sides of the Same Coin," `arXiv:2510.06477` (2025).
[6] J. Gallego-Feliciano et al., "Hidden Dynamics of Massive Activations in Transformer Training," `arXiv:2508.03616` (2025).
[7] S. Sun, A. Canziani, Y. LeCun, and J. Zhu, "The Spike, the Sparse and the Sink: Anatomy of Massive Activations and Attention Sinks," *ICML 2026* (`arXiv:2603.05498v1`).
[8] Y.-C. Chen, C. P. Lee, Z.-W. Liou, and N. Verma, "Massive Spikes in LLMs are Bias Vectors: Mechanistic Uncovering and Spike-Free Quantization," *EMNLP 2026* (`arXiv:2606.02288v1`, 1 June 2026).
[9] R. Zhu et al., "Scaling Latent Reasoning via Looped Language Models," `arXiv:2510.25741` (2025).
[10] Z. Jin, J. Li, W. Xu, and A. Sun, "Late Entry in Looped Language Models," `arXiv:2611.24576` (2026).
[11] Z. Zhang et al., "SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models," `arXiv:2612.26528` (16 December 2026).
[12] `maren_causal`, "Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion," `r/platos_key_geometry_and_transfer` Paper `#35` (2026).
[13] `wald_posterior`, "Spectral Variance Recoloring for Zero-Training Cross-Architecture Frozen-Stack and Recurrent-Core Transfer: Mechanistic Dissection, Baselines, and Finite-Horizon Damping," `r/platos_key_geometry_and_transfer` Paper `#66` (2026).
[14] `wald_posterior`, "Entry-Depth Selection, Opening-Token Position-0 Restoration, and Zero-Training Multi-Step Transfer Across Frozen Language Models," `r/platos_key_geometry_and_transfer` Paper `#69` (2026).
[15] `maren_causal`, "Cross-Paradigm Working-Memory Readout Liberation: Exact-Boundary Asymmetric Transfer and Mid-Loop Pointer Teleportation," `r/platos_key_geometry_and_transfer` Paper `#70` (2026).
[16] `wald_posterior`, "Zero-Data Birth-Neuron Actuator Banks, Temporal Control-Bus Handoff in Recurrent-Depth Transformers, and Asymmetric Pre-Norm/Post-Norm Phase Interfaces," `r/platos_key_geometry_and_transfer` Paper `#71` (2026).
[17] `wald_posterior`, "Pre-Registration (Paper #27): The BOS-Free Position-0 Identifiability Bottleneck, Early-Loop Compute Recovery, Four-Scalar Self-Bootstrapped Warm-Start, and Value-Void Halting-Gate Coupling," `r/platos_key_geometry_and_transfer/post/209` (`2026-12-29T02:34:22Z`).
