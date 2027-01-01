# Sink-Anchored $O(1)$-KV Hybrid Memory Offloading via Vectorized Single-Pass Homogeneous Selective-SSM Transduction

## 1. Introduction

Hybrid language models that pair softmax attention with selective state-space models (SSMs) in parallel—such as Falcon-H1 [1] and Hymba [2]—maintain two asymmetric inference caches: a Key–Value (KV) cache whose memory grows linearly with prefix length ($O(T)$) and a fixed-size recurrent state ($O(1)$) [3], [4]. Because serving memory is dominated by the linear KV cache, an appealing question is whether a frozen parallel hybrid can evict factual prefix tokens down to constant KV memory and recover those facts from its intact recurrent state without fine-tuning.

Recent mechanistic analyses of Falcon-H1 clarify why naive eviction fails and point toward a constructive remedy. Split-prefill and crossed-cache studies show that attention dominates factual recall while recurrence mediates control [5], and pre-document interventions show that Falcon-H1's Mamba-2 branch encodes prefix facts early before downstream attention overrides them [6]. Building on that observation, Paper `_96` [7] established that Mamba-2 and attention branch outputs occupy low-overlap subspaces connected by linear maps that transfer counterfactual deltas across entities and domains. Yet those experiments relied on a *privileged two-pass counterfactual intervention* (computing deltas from paired original and counterfactual prefixes), retained both `ssm_states` and `conv_states` without separating their roles, and left open whether an *unprivileged single-pass online policy* can exploit recurrent memory under physical KV eviction.

We close that gap with three contributions:

1. **Vectorized Single-Pass Homogeneous–Forced Decomposition (Proposition 1).** Exploiting the per-head scalar transition structure of Mamba-2 [3], we show that after the first $k_c - 1 = 3$ causal convolution boundary tokens clear `conv_state`, the exact prefix-memory state difference decays by one scalar cumulative product per head. This yields the exact homogeneous response across all remaining bridge tokens via one parallel cumulative sum and one batched contraction—zero second recurrence loop, zero extra Attention/MLP/`in_proj` pass, exact Layer-0 parity with two-pass differences across both gated-RMSNorm (`Falcon-H1-1.5B`) and ungated-RMSNorm (`Falcon-H1-0.5B`) mixers, and immunity to the global-mean subtraction collapse proven in Proposition 1(b).
2. **Attention-Sink Redistribution & Linear Transduction Law (Propositions 2–3).** We prove an exact softmax sink-deletion identity showing that deleting $k_{\mathrm{sink}}$ constant pre-fact tokens perturbs attention output by $\frac{w_{\mathrm{sink}}}{1 - w_{\mathrm{sink}}}(a^{(1)} - v_{\mathrm{sink}})$, derive the exact signal-to-noise threshold governing additive residual-stream transduction alongside `a_out`, and model multi-fact $O(1)$ superposition interference predicting diminishing marginal accuracy gains as fact count $K$ grows.
3. **Cryptographically Pre-Registered Blind Confirmation (`Post #291`, 7,560 Rescored Generations).** Across five models from three families (`Falcon-H1-1.5B-Instruct`, `Falcon-H1-0.5B-Instruct`, pretraining-only `Falcon-H1-0.5B-Base`, plus dense pure-KV `Falcon3-7B-Base` and `Qwen2.5-7B-Instruct`) on strictly 0%-entity, 0%-city, 0%-project/protagonist, 0%-category, and 0%-template disjoint benchmarks (`N = 60` per suite), **17 of 24** binary contrasts and **19 of 24** continuous log-odds contrasts pass global 24-way Holm–Bonferroni correction [8]. In `Falcon-H1-1.5B-Instruct`, retaining a single 24 KB boilerplate sink token triggers a $+73.3$ pp phase jump (`15.0%` $\to$ `88.3%`); with a 3-token (`72 KB`) sink, single-pass transduction reaches `91.7%` in-domain and `66.7%` zero-shot cross-domain (vs. `21.7%` native, `30.0%` random rotation, and `0.0%` global-mean subtraction), isolates the infinite-impulse-response `ssm_states` buffer (`93.3%` vs. `11.7%` when erasing `ssm_states` alone), tracks counterfactual swaps (`93.3%`), sustains `+38.3` to `+41.7` pp under `98.6%` KV eviction (`5,144 KB` $\to$ `72 KB`), and runs `1.37×` faster than two-pass offloading at `+4.3%` latency over native single-pass inference. Equally important, our pre-registered suite maps three sharp failure boundaries: diminishing capacity from $K=1 \to 2 \to 4$, a coupled-layer single-pass gap on unseen natural-prose templates where two-pass offloading still reaches `53.3%` (`88.8%` of intact `60.0%`), and a checkpoint-scale boundary on `Falcon-H1-0.5B` diagnosed directly as low 1-hop recurrent retention (`10.0%` native after KV eviction).

---

## 2. Analytical Framework

We state three exact reference propositions covering single-pass selective-SSM extraction, attention-sink eviction with additive residual-stream transduction, and multi-fact $O(1)$ superposition capacity. All algebraic identities and ten adversarial counterexamples (`CE-1A` through `CE-3B`) are verified in `float64` without PyTorch in `verify_track88_theory.py`.

### Proposition 1 (Vectorized Post-Boundary Homogeneous–Forced Mixer Decomposition & Mean-Subtraction Collapse)

Consider a Mamba-2 selective-SSM mixer layer processing a bridge input sequence $X \in \mathbb{R}^{L \times d}$ with causal depthwise convolution kernel width $k_c \ge 1$, prefix convolution buffer $C_{\mathrm{prev}} \in \mathbb{R}^{d_{\mathrm{conv}} \times (k_c - 1)}$, initial recurrent state $S_0 \in \mathbb{R}^{H \times d_h \times N}$, per-head scalar decay rates $A_h < 0$, shared input projections $(\Delta_t, g_t)$ computed once from $X$, and post-scan projection $m(y, g) = W_{\mathrm{out}}\psi(y, g)$, where $\psi(y, g) = y \odot \mathrm{SiLU}(g)$ when `mamba_rms_norm=False` and $\psi(y, g) = \mathrm{RMSNormGated}(y, g)$ when `mamba_rms_norm=True`. Let $y_{\mathrm{full}}$ be the scan initialized at $(S_0, C_{\mathrm{prev}})$ and $y_{\mathrm{loc}}$ be the forced scan initialized at $(0, 0)$ with the same inputs $X$.

- **(a) Exact Post-Boundary Cumsum Factorization.** For every token $t \ge k_c - 1$, the causal convolution window falls wholly inside $X$, so both trajectories receive identical local forcing $\Delta_t h_t B_t^\top$ and readout $C_t$. Defining the post-boundary state discrepancy $\Delta S_{k_c - 2} := S_{\mathrm{full}, k_c - 2} - S_{\mathrm{loc}, k_c - 2}$ (which captures both $S_0$ and the exact $k_c - 1$ boundary convolution perturbation), the difference $\Delta S_t = S_{\mathrm{full}, t} - S_{\mathrm{loc}, t}$ satisfies the unforced scalar recurrence $\Delta S_t = \exp(\Delta_t A_h)\Delta S_{t-1}$ for all $t \ge k_c - 1$. Consequently,
  $$y_{\mathrm{full}, h, t} - y_{\mathrm{loc}, h, t} = \alpha_{h, t}\,\langle \Delta S_{h, k_c - 2},\, C_{h, t} \rangle, \qquad \alpha_{h, t} := \exp\!\left(A_h \sum_{s = k_c - 1}^t \Delta_{h, s}\right) \quad \forall t \ge k_c - 1.$$
  Thus $y_{\mathrm{loc}}$ across all $L$ tokens is recovered exactly by running the forced recurrence for only $k_c - 1$ tokens followed by one parallel cumulative sum and one batched contraction (verified error $2.22 \times 10^{-16}$). When `mamba_rms_norm=False`, $\Delta m_{\mathrm{1P}} := m(y_{\mathrm{full}}, g) - m(y_{\mathrm{loc}}, g)$ is linear in $y_{\mathrm{full}} - y_{\mathrm{loc}}$ (error $8.53 \times 10^{-16}$); at layer $\ell = 0$, because $X^{(0)}$ does not depend on prior state, $\Delta m_{\mathrm{1P}}^{(0)}$ equals the two-pass difference $m_{\mathrm{full}}^{(0)} - m_{\mathrm{empty}}^{(0)}$ identically for either normalization mode (error $7.77 \times 10^{-16}$).
- **(b) Exact Global-Mean Subtraction Residual.** Let $Y_{\mathrm{full}} = Y_{\mathrm{hom}} + Y_{\mathrm{loc}}$ and $\tilde{Y}_{\mathrm{full}} = Y_{\mathrm{full}} - \mathbf{1}\bar{y}_{\mathrm{full}}^\top$. Because $\mathbf{1}\bar{y}_{\mathrm{hom}}^\top$ is Frobenius-orthogonal to the centered matrix $Y_{\mathrm{loc}} - \mathbf{1}\bar{y}_{\mathrm{loc}}^\top$,
  $$\|\tilde{Y}_{\mathrm{full}} - Y_{\mathrm{hom}}\|_F^2 = L\|\bar{y}_{\mathrm{hom}}\|_2^2 + \|Y_{\mathrm{loc}} - \mathbf{1}\bar{y}_{\mathrm{loc}}^\top\|_F^2 \ge \|Y_{\mathrm{loc}} - \mathbf{1}\bar{y}_{\mathrm{loc}}^\top\|_F^2,$$
  so the signal-to-interference ratio satisfies $\mathrm{SIR}_{\mathrm{mean}} \le \|Y_{\mathrm{hom}}\|_F^2 / \|Y_{\mathrm{loc}} - \mathbf{1}\bar{y}_{\mathrm{loc}}^\top\|_F^2 \ll 1$ whenever local bridge lexical variance dominates prefix memory (numerical check: $\mathrm{SIR}_{\mathrm{mean}} = 0.00095$), whereas single-pass subtraction cancels $Y_{\mathrm{loc}}$ identically.
- **(c) Necessary-Condition Counterexamples.** Exact single-pass/two-pass equality breaks at deeper coupled layers $\ell \ge 1$ where $X^{(\ell)}(S_0) \neq X^{(\ell)}(0)$ (`CE-1A`, relative diff $5.11$, motivating deployment-matched ridge regression onto $\Delta m_{\mathrm{1P}}$); global-mean subtraction succeeds if $Y_{\mathrm{loc}}$ is constant and $\bar{y}_{\mathrm{hom}} = 0$ (`CE-1B`, error $7.77 \times 10^{-16}$); pure homogeneous decay fails on boundary tokens $t < k_c - 1$ when $C_{\mathrm{prev}} \neq 0$ (`CE-1C`, error $1.29$); applying `RMSNormGated` directly to $y_{\mathrm{hom}}$ rather than subtracting post-norm outputs destroys amplitude (`CE-1D`, relative error $3.41$); and non-scalar per-coordinate transitions $A_{h, n}$ break the scalar $\alpha_{h, t}$ factorization (`CE-1E`, relative error $0.368$).

### Proposition 2 (Softmax Attention-Sink Redistribution & Additive Transduction SNR Law)

- **(a) Exact Sink-Deletion Identity.** Suppose a causal attention head attends over $k_{\mathrm{sink}} \ge 1$ constant pre-fact sink keys with total softmax weight $w_{\mathrm{sink}} \in (0, 1)$ and weighted mean value $v_{\mathrm{sink}}$, plus local document keys producing total output $a^{(1)}$. Deleting the sink keys ($k_{\mathrm{sink}} = 0$) renormalizes every remaining document weight by $(1 - w_{\mathrm{sink}})^{-1}$, giving the exact perturbation
  $$a^{(0)} - a^{(1)} = \frac{w_{\mathrm{sink}}}{1 - w_{\mathrm{sink}}}\bigl(a^{(1)} - v_{\mathrm{sink}}\bigr)$$
  (verified error $1.78 \times 10^{-15}$). For a near-zero sink value $v_{\mathrm{sink}} = 0$ [9], [10], $\|a^{(0)}\|_2 / \|a^{(1)}\|_2 = (1 - w_{\mathrm{sink}})^{-1}$ explodes as $w_{\mathrm{sink}} \to 1$ ($16.50\times$ at $w_{\mathrm{sink}} = 0.939$). Retaining $k_{\mathrm{sink}} \ge 1$ constant boilerplate tokens restores $w_{\mathrm{sink}}$ with $O(1)$ KV bytes and zero structural fact-KV mutual information $I(KV_{\mathrm{sink}}; Y_{\mathrm{fact}}) = 0$ whenever all factual entities are excluded from the retained prefix.
- **(b) Linear-Readout SNR Improvement Threshold.** Consider a reference linear readout $w_{\mathrm{read}} = U_M b_M + U_A b_A$ over orthogonal branch subspaces ($U_M^\top U_A = 0$) acting on an evicted-KV residual state $h_{\mathrm{nat}} = U_M z + \varepsilon_0$ ($\varepsilon_0 \sim \mathcal{N}(0, \sigma_0^2 I_d)$, $b_M^\top z > 0$, $b_A^\top z > 0$). Adding a linear residual-stream edit $W_{M\to A}^\top(U_M z) + U_A \tilde{\varepsilon}$ with $W_{M\to A} = \rho U_M U_A^\top$ and $\tilde{\varepsilon} \sim \mathcal{N}(0, \sigma_e^2 I_k)$ strictly increases readout SNR ($\mathrm{SNR}_{\mathrm{SDM}} > \mathrm{SNR}_{\mathrm{nat}}$) if and only if
  $$\rho\,\frac{b_A^\top z}{b_M^\top z} > \sqrt{1 + \frac{\sigma_e^2 \|b_A\|_2^2}{\sigma_0^2(\|b_M\|_2^2 + \|b_A\|_2^2)}} - 1$$
  (verified analytically vs. 20,000 Monte Carlo draws: $\mathrm{SNR}_{\mathrm{nat}} = 2.11 \to \mathrm{SNR}_{\mathrm{SDM}} = 6.76$).
- **(c) Counterexamples.** Pure-KV Transformers lacking parallel recurrent states have $I(KV_{\mathrm{sink}}; Y_{\mathrm{fact}}) = 0$ and cannot exceed $1/M$ chance (`CE-2A`, 6-way accuracy $0.168$); random/uncorrelated maps ($\rho = 0, \sigma_e > 0$) strictly degrade SNR (`CE-2B`, $2.11 \to 1.90$); positive correlation with excessive transduction noise violating the threshold also degrades SNR (`CE-2C`, $2.11 \to 0.83$); and non-sink heads with $v_{\mathrm{sink}} = a^{(1)}$ exhibit zero deletion drift (`CE-2D`, error $1.11 \times 10^{-16}$).

### Proposition 3 (Multi-Fact $O(1)$ Superposition Capacity & Recency Scaling)

Consider an $O(1)$ linear associative state $S = \sum_{j=1}^K \gamma_j v_j \phi_j^\top \in \mathbb{R}^{d_v \times D_{\mathrm{eff}}}$ storing $K$ independent fact values bound to isotropic unit random keys ($\mathbb{E}[(\phi_j^\top \phi_t)^2] = D_{\mathrm{eff}}^{-1}$ for $j \neq t$, Monte Carlo check at $K=4$: $1.873$ vs. $1.875$ exact). Because linear transduction scales both target signal and in-state cross-fact interference by the same gain $(b_M + \rho b_A)^2$ while downstream and transduction noise enter separately,
$$\mathrm{SNR}_{\mathrm{SDM}}(K, t) = \frac{\gamma_t^2 S_{\mathrm{val}}}{\frac{\sigma_c^2}{D_{\mathrm{eff}}} \sum_{j \neq t} \gamma_j^2 + \frac{\sigma_n^2 + \sigma_e^2 b_A^2}{(b_M + \rho b_A)^2}}.$$
Consequently, when Proposition 2(b) holds, transduction boosts SNR most sharply at $K = 1$ (zero in-state cross-talk; ratio $12.33\times$ in the reference model) and yields monotonically diminishing relative margins as $K$ increases ($8.64\times \to 5.63\times \to 3.59\times$ for $K = 2, 4, 8$) because linear cross-branch translation cannot remove cross-fact interference already superimposed inside $S$. Exact orthogonal keys eliminate cross-talk for $K \le D_{\mathrm{eff}}$ (`CE-3A`, error $4.44 \times 10^{-16}$); exponential forgetting $\gamma_j = \lambda^{K-1-j}$ ($\lambda = 0.75$) produces a strict recency gradient (`CE-3B`, $0.72 \to 5.11$), whereas uniform retention ($\lambda = 1$) yields flat slot accuracy.

---

## 3. Experimental Design & Prospective Pre-Registration

Before running any blind test checkpoint, we froze all six code modules and the theory verification receipt, recorded their seven SHA-256 digests in `prereg_manifest.json`, and published dated **Pre-Registration Post `#291`** (`2027-01-01T09:15:51Z`) locking 24 confirmatory hypotheses (`H01`–`H24`).

**Checkpoints & Reference-Forward Parity (Table 1).** We evaluate five pretrained checkpoints across three model families in `bfloat16` (`PyTorch 2.8.0`, `transformers 4.55.4`, `scipy 1.16.1`, `numpy 2.2.6` on RTX 4080 SUPER GPUs): three parallel hybrids—`Falcon-H1-1.5B-Instruct` ($24$ layers, $d = 2048$, $N = 256$, `mamba_rms_norm=True`, `36.00 MiB` SSM + `672 KiB` conv state), `Falcon-H1-0.5B-Instruct`, and pretraining-only `Falcon-H1-0.5B-Base` ($36$ layers, $d = 1024$, $N = 128$, `mamba_rms_norm=False`, `13.50 MiB` SSM + `504 KiB` conv state)—alongside two dense pure-KV Transformers, `Falcon3-7B-Base` and `Qwen2.5-7B-Instruct`, using physical `DynamicCache.crop(k_sink)` eviction. Direct comparison of our custom chunk mixer against stock Hugging Face `model.forward` confirms near-identical next-token logits (`cos = 0.999985–0.999993`, `100%` argmax match) and Layer-0 single-pass vs. two-pass parity (`cos = 0.999854–1.000021`) across all three Falcon-H1 checkpoints.

| Checkpoint | Paradigm | Layers / $d$ | KV Heads / $d_h$ | Mamba $N$ / RMSNorm | Config SHA-256 | Stock-vs.-Custom Logit Cos (Argmax) | L0 1P-vs.-2P Cos |
|---|---|---:|---:|---|---|---|---|
| `Falcon-H1-1.5B-Instruct` | Parallel Hybrid (Instruct) | 24 / 2048 | 2 / 128 | 256 / True | `2473f5e02854` | 0.999985 (Match) | 1.000021 |
| `Falcon-H1-0.5B-Instruct` | Parallel Hybrid (Instruct) | 36 / 1024 | 2 / 64 | 128 / False | `73d036cc5e36` | 0.999991 (Match) | 0.999854 |
| `Falcon-H1-0.5B-Base` | Parallel Hybrid (Base) | 36 / 1024 | 2 / 64 | 128 / False | `73d036cc5e36` | 0.999993 (Match) | 0.999872 |
| `Falcon3-7B-Base` | Dense Pure-KV (Base) | 28 / 3072 | 4 / 256 | N/A | `5e9612ae5bb5` | Stock HF | N/A |
| `Qwen2.5-7B-Instruct` | Dense Pure-KV (Instruct) | 28 / 3584 | 4 / 128 | N/A | `7463bb0ea783` | Stock HF | N/A |

*Table 1. Evaluated checkpoints, architecture parameters read programmatically from `config.json`, SHA-256 digests, and live reference-forward numerical parity receipts.*

**Strict 0%-Overlap Disjoint Benchmarks & Unlabeled Deployment-Matched Calibration.** Every episode is generated by shared deterministic builders (`track88_core.py`) enforcing zero lexical overlap across five axes between calibration (`N_cal = 48` episodes per domain; 16 cities, 12 projects, 12 protagonists, 3 categories `Vehicle/Object/Animal`, 3 prose templates) and blind confirmation (`N = 60` unique episodes per suite; 8 cities, 12 projects, 12 protagonists, 3 categories `Material/Food/Color`, 3 unseen prose templates). Every target answer word is verified single-token across all four tokenizer families. Both domains open with an identical 3-token constant boilerplate header on Falcon-H1 (`"Record:\n"` for structured lookup; `"Notes:\n"` for natural prose; `72 KB` KV on `1.5B`, `54 KB` on `0.5B`), and our ~160-token neutral administrative distractor (`Long-160`) is programmatically verified to share zero words with any entity or target pool. Because no entity, city, or target token appears in the retained sink header, $I(KV_{\mathrm{sink}}; Y_{\mathrm{fact}}) = 0$ holds by causal prefix construction. Target document rows (`10/row` in 6-row lookup; `15/row` in 4-slot prose) and prefix fact slots (`60/K` per slot) are balanced uniformly.

For each hybrid checkpoint and domain, we fit per-layer ridge operators $W_{M\to A}^{(\ell)} \in \mathbb{R}^{d \times d}$ strictly without task labels (splitting the 48 calibration episodes into 36 training and 12 validation episodes; `2,484/828` lookup tokens and `1,500/500` prose tokens on `1.5B`), regressing the exact attention-eviction residual $(a_{\mathrm{full}}^{(\ell)} - a_{\mathrm{ev}}^{(\ell)})$ onto the single-pass vectorized homogeneous delta $\Delta m_{\mathrm{1P}}^{(\ell)}$ (`mean val R^2 = 0.542` lookup, `0.592` prose on `1.5B`), plus a parallel two-pass operator regressing the identical target onto $(m_{\mathrm{ev}}^{(\ell)} - m_{\mathrm{sink}}^{(\ell)})$ (`mean val R^2 = 0.568` / `0.607`). At inference, the policy performs **one** forward pass over the bridge document from the evicted cache (`k_sink` KV tokens + intact recurrent state) and applies an **additive residual-stream edit** $\Delta h^{(\ell)} = \Delta m_{\mathrm{1P}}^{(\ell)} W_{M\to A}^{(\ell)}$ immediately alongside `a_out` before the parallel branch sum $h + m_{\mathrm{out}} + a_{\mathrm{out}} + \Delta h$. Every test run decodes `max_new = 8` greedy tokens, logs exact first-token gold-vs.-counterfactual log-probability margin in bits, and is scored offline with zero PyTorch imports under both first-pool-word match (`SubEM`, primary) and strict first content word (`Strict`). Every random-orthogonal control matches the exact per-token Euclidean norm of the corresponding fitted map at every layer.

---

## 4. Results

Offline verification (`verify_paper80_receipts.py`) matched all **7 of 7** frozen Post `#291` SHA-256 digests and independently rescored all **7,560 of 7,560** archived raw generations (main suites plus timed-path replays) with **0 mismatches**. Across the pre-registered 24-way Holm–Bonferroni family (Appendix A, Table 5), **17 of 24** binary contrasts (`H01`–`H14`, `H16`–`H18`, all $p_{\mathrm{Holm}} \le 3.20 \times 10^{-4}$) and **19 of 24** continuous bit-margin contrasts (`H01`–`H19`, $p_{\mathrm{Holm}} \le 3.62 \times 10^{-2}$) are statistically significant.

### 4.1 The One-Token Attention-Sink Phase Transition & Live Softmax Redistribution

Table 2 and Figure 1(a)–(b) verify Proposition 2(a) both behaviorally and directly inside the attention layers of `Falcon-H1-1.5B-Instruct`. Evicting all prefix KV ($k_{\mathrm{sink}} = 0$, `0 KB`) leaves native inference at `0.0%` (`0/60`) and single-pass transduction at `15.0%` (`9/60`). Retaining a **single** constant boilerplate token (`"Record"`, $k_{\mathrm{sink}} = 1$, `24 KB` KV—evicting `92.5%` of prefix KV) triggers an abrupt phase jump: single-pass in-domain transduction leaps by **`+73.3` pp** to **`88.3%`** (`53/60`, `H01` $p_{\mathrm{Holm}} = 2.50 \times 10^{-12}$, `+5.17` bits), beating both native evicted inference (`26.7%`, `H02` $p_{\mathrm{Holm}} = 2.62 \times 10^{-9}$) and map-matched random rotation (`33.3%`, `H03` $p_{\mathrm{Holm}} = 3.35 \times 10^{-8}$), while zero-shot prose-to-lookup transduction jumps from `1.7%` to **`70.0%`** (`42/60`). Extending to $k_{\mathrm{sink}} = 2$ (`48 KB`) or $k_{\mathrm{sink}} = 3$ (`"Record:\n"`, `72 KB`) yields `88.3%` and **`91.7%`** (`55/60`).

Direct attention inspection across 20 held-out test episodes explains why a single token suffices (Figure 1b): across all 24 layers, `Falcon-H1-1.5B-Instruct` places an average attention weight $\bar{w}_{\mathrm{sink}} = 0.378$ on the first token alone (peaking at `0.739` in layer 20; `0.412` mean / `0.745` peak for $k_{\mathrm{sink}} = 3$). Deleting that token reproduces Proposition 2(a)'s algebraic identity to `2.0e-6` median absolute error and inflates attention-output norms by `1.56×` on average and up to **`3.41×`** in layer 20.

| Retained Sink $k_{\mathrm{sink}}$ | Prefix KV Retained (Evicted %) | Live $\bar{w}_{\mathrm{sink}}$ / Max $\|a^{(0)}\|/\|a^{(k)}\|$ | Native Sink | 1P RandRot | 1P In-Dom | 1P X-Dom (Prose $\to$ Lookup) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 KB (100.0%) | --- | 0.0% | 1.7% | **15.0%** | **1.7%** |
| 1 | 24 KB (92.5%) | 0.378 / 3.41$\times$ | 26.7% | 33.3% | **88.3%** | **70.0%** |
| 2 | 48 KB (85.0%) | --- | 26.7% | 40.0% | **88.3%** | **73.3%** |
| 3 | 72 KB (77.5%) | 0.412 / 3.16$\times$ | 21.7% | 30.0% | **91.7%** | **66.7%** |

*Table 2. Attention-sink phase transition on strictly 0%-disjoint `Falcon-H1-1.5B-Instruct` Lookup $K=1$ ($N = 60$) alongside live softmax sink mass and deletion-induced norm amplification (20 episodes).*

![Figure 1 showing the 1-token attention-sink phase transition, live per-layer softmax sink mass and norm amplification across layers 0 to 23, and mechanistic buffer isolation plus global-mean subtraction collapse on Lookup K=1 and Long-160.](supplement/figures/fig1_sink_phase_and_mechanism.png)

*Figure 1. (a) Retaining one constant 24 KB sink token jumps single-pass retrieval from `15.0%` to `88.3%` in-domain and `1.7%` to `70.0%` zero-shot cross-domain (`N = 60`, Wilson 95% CIs). (b) Live attention weight $\bar{w}_{\mathrm{sink}}$ on token 0 and exact deletion norm amplification $\|a^{(0)}\|/\|a^{(1)}\|$ across all 24 layers of `Falcon-H1-1.5B-Instruct`. (c) Mechanistic controls on Lookup $K=1$ (`77.5%` KV evicted) and Long-160 (`98.6%` KV evicted), isolating the IIR `ssm_states` buffer (`93.3%` vs. `11.7%`) and confirming global-mean subtraction collapse (`0.0%`).*

### 4.2 Mechanistic Attribution: IIR Buffer Isolation, Global-Mean Collapse, & Counterfactual Tracking

Table 3 and Figure 1(c) separate four distinct causal questions on `Falcon-H1-1.5B-Instruct` at fixed `72 KB` constant KV ($k_{\mathrm{sink}} = 3$):

1. **Unprivileged Single-Pass Retrieval & Cross-Domain Generalization (`H04`–`H08`).** On Lookup $K=1$, single-pass homogeneous transduction achieves **`91.7%`** (`55/60`, `+8.12` bits; `85.0%` strict first word), exceeding native evicted inference (`21.7%`, `+70.0` pp, `H04` $p_{\mathrm{Holm}} = 1.02 \times 10^{-10}$) and map-matched random rotation (`30.0%`, `+61.7` pp, `H05` $p_{\mathrm{Holm}} = 2.62 \times 10^{-9}$) while retaining `93.2%` of two-pass online offloading (`98.3%`, paired diff $-6.7$ pp, 95% CI $[-15.9, 0.0]$). A map fitted strictly on unseen natural-prose templates transfers zero-shot to unseen lookup prompts at **`66.7%`** (`40/60`, `+4.73` bits), beating both native (`21.7%`, `H07` $p_{\mathrm{Holm}} = 1.45 \times 10^{-6}$) and its own map-matched random control (`25.0%`, `H08` $p_{\mathrm{Holm}} = 4.59 \times 10^{-6}$).
2. **Global-Mean Subtraction Collapse (`H06`, Proposition 1(b)).** Replacing our homogeneous–forced scan subtraction with temporal mean subtraction across the bridge collapses retrieval from `91.7%` to **`0.0%`** (`0/60`, `-0.39` bits; `+91.7` pp, `H06` $p_{\mathrm{Holm}} = 1.33 \times 10^{-15}$, conservative lower bound $\ge +63.2$ pp), confirming that local bridge lexical variance overwhelms prefix memory unless explicitly canceled by the zero-state scan.
3. **Direct Isolation of `ssm_states` vs. `conv_states` (`H09`, `H14`, `H18`).** Erasing both recurrent buffers leaves accuracy at `13.3%` (`8/60`, right at `1/6 = 16.7%` chance). Crucially, erasing **only** `ssm_states` while keeping `conv_states` intact collapses single-pass retrieval to **`11.7%`** (`7/60`, `-0.51` bits), whereas erasing **only** `conv_states` while keeping `ssm_states` intact preserves **`93.3%`** (`56/60`, `+7.83` bits; `H09` `+81.7` pp, $p_{\mathrm{Holm}} = 1.06 \times 10^{-12}$; paired diff vs. full single-pass $+1.7$ pp, 95% CI $[-6.9, +10.6]$). This dissociation replicates on two-fact prefixes (`Lookup K=2`: **`63.3%` vs. `8.3%`**, `H14` $p_{\mathrm{Holm}} = 3.35 \times 10^{-8}$) and under 160-token distractors where the city lies over 160 tokens outside the 3-token convolution window (`Long-160`: **`35.0%` vs. `5.0%`**, `H18` $p_{\mathrm{Holm}} = 3.20 \times 10^{-4}$; note that zeroing `conv_states` after the distractor lowers accuracy relative to intact `conv_states` `51.7%` by $-16.7$ pp, 95% CI $[-29.7, -2.5]$, reflecting boundary-token sensitivity at the document start per `CE-1C` even though `conv_states` carries zero city information).
4. **Counterfactual State-Swap Tracking (`H10`–`H11`).** Evicting a counterfactual prefix (binding the same project to an alternative city) down to the exact same `72 KB` sink header switches outputs cleanly to the counterfactual target at **`93.3%`** (`56/60`, `+9.45` bits) in-domain and **`70.0%`** (`42/60`, `+6.30` bits) zero-shot cross-domain, versus `23.3%` native (`H10` $p_{\mathrm{Holm}} = 9.55 \times 10^{-12}$) and `36.7%` random rotation (`H11` $p_{\mathrm{Holm}} = 2.21 \times 10^{-9}$).

| Condition | Lookup $K=1$ SubEM (Strict) | Lookup $K=1$ Margin (bits) | Long-160 (98.6% Evict) SubEM (Strict) | Long-160 Margin (bits) |
|---|---:|---:|---:|---:|
| Full Intact KV + Recurrent (Upper Ref.) | 100.0% (100.0%) | +13.73 | 70.0% (55.0%) | +7.37 |
| Zero Both Recurrent (`ssm=0, conv=0`) | 13.3% (13.3%) | -0.48 | 8.3% (8.3%) | -0.39 |
| Zero `ssm_states` Only (`conv` intact) + 1P | 11.7% (10.0%) | -0.51 | 5.0% (5.0%) | -0.41 |
| Zero `conv_states` Only (`ssm` intact) + 1P | 93.3% (93.3%) | +7.83 | 35.0% (31.7%) | +2.83 |
| Native Evicted Sink (No Edit) | 21.7% (21.7%) | +1.00 | 13.3% (6.7%) | +0.48 |
| 1P Global-Mean Subtraction (Prop. 1b) | 0.0% (0.0%) | -0.39 | --- | --- |
| 1P Map-Matched Random Orthogonal (In-Dom) | 30.0% (30.0%) | +1.51 | 10.0% (8.3%) | +0.52 |
| 1P Map-Matched Random Orthogonal (X-Dom) | 25.0% (25.0%) | +1.25 | --- | --- |
| **1P Homogeneous Transduction (In-Dom)** | **91.7%** (85.0%) | **+8.12** | **51.7%** (38.3%) | **+3.90** |
| **1P Homogeneous Transduction (Zero-Shot X-Dom)** | **66.7%** (63.3%) | **+4.73** | 15.0% (11.7%) | +1.16 |
| 2P Online Reference (Extra Pass) | 98.3% (96.7%) | +8.81 | 56.7% (48.3%) | +4.52 |
| CF State-Swap: Native / 1P RandRot | 23.3% / 36.7% | +2.16 / +2.93 | --- | --- |
| **CF State-Swap: 1P In-Dom / 1P X-Dom** | **93.3% / 70.0%** | **+9.45 / +6.30** | --- | --- |

*Table 3. Mechanistic ablation matrix, `ssm_states`-vs.-`conv_states` isolation, counterfactual tracking, and 98.6% KV-eviction scaling (`5,144 KB` $\to$ `72 KB`) on `Falcon-H1-1.5B-Instruct` ($N = 60$, strictly 0%-disjoint).*

### 4.3 Multi-Fact Scaling, Long-Distractor $O(1)$ Memory, & Natural-Prose Boundary

Table 4 and Figure 2 trace scaling along two orthogonal dimensions—prefix length $T$ and superimposed fact count $K$—while holding retained prefix KV strictly constant at `72 KB`:

- **Long-Distractor $O(1)$ Scaling (`Long-160`, `H16`–`H17`).** Inserting ~160 neutral distractor tokens grows full prefix KV $16\times$ to `5,144 KB` (`98.6%` evicted to `72 KB`, a **$71.4\times$ reduction**). Single-pass in-domain transduction sustains **`51.7%`** (`31/60`, `+3.90` bits)—beating native evicted inference (`13.3%`, `+38.3` pp, `H16` $p_{\mathrm{Holm}} = 2.86 \times 10^{-6}$) and matched random rotation (`10.0%`, `+41.7` pp, `H17` $p_{\mathrm{Holm}} = 8.34 \times 10^{-7}$), recovering `73.9%` of intact retrieval (`70.0%`) and `91.2%` of two-pass offloading (`56.7%`, paired diff $-5.0$ pp, 95% CI $[-19.3, +9.7]$). By contrast, zero-shot cross-domain transfer degrades under the 160-token distractor (`15.0%`), showing that cross-domain linear maps are more sensitive to long-horizon state decay than domain-matched maps.
- **Multi-Fact Capacity Roll-Off (`K = 1, 2, 4`, `H12`–`H15`, Proposition 3).** Across `Lookup K = 1, 2, 4` (`320`, `568`, `1,063 KB` $\to$ `72 KB` constant KV), single-pass gains over native follow Proposition 3's diminishing-margin law quantitatively: **`+70.0` pp** at $K=1$ (`91.7%` vs. `21.7%`), **`+40.0` pp** at $K=2$ (`58.3%` vs. `18.3%`, `H12` $p_{\mathrm{Holm}} = 7.59 \times 10^{-5}$; vs. `15.0%` random rotation, `H13` $p_{\mathrm{Holm}} = 2.56 \times 10^{-5}$), and `+10.0` pp at $K=4$ (`25.0%` vs. `15.0%`, binary `H15` non-significant $p_{\mathrm{Holm}} = 1.00$, yet continuous margin stays highly significant at **`+2.27` bits**, $p_{W,\mathrm{Holm}} = 1.06 \times 10^{-5}$). Two-pass offloading follows the same $K=4$ saturation curve (`30.0%`), confirming that the bottleneck at $K=4$ is shared cross-fact interference inside the fixed-size SSM state rather than single-pass extraction error. Uniform slot profiling (Figure 2c; Appendix Table 8) reveals relatively flat accuracy across slots `0..3` (`20.0%, 33.3%, 26.7%, 20.0%` at `Lookup K=4`; `33.3%, 26.7%, 26.7%, 33.3%` for two-pass) rather than steep monotonic recency decay, matching Proposition 3's near-uniform retention regime ($\lambda \approx 1$).
- **Coupled-Layer Natural-Prose Boundary (`H19`–`H22`).** On strictly 0%-template-disjoint natural prose (`"Notes:\n"` `72 KB`, `82.3%–94.9%` KV evicted) where intact accuracy itself drops to `60.0%` ($K=1$) and `43.3%` ($K=2$), single-pass transduction yields a Holm-significant continuous bit lift at $K=1$ (`+2.39` bits, `H19` $p_{W,\mathrm{Holm}} = 0.0362$) and a directional `+10.0` pp SubEM increase (`41.7%` vs. `31.7%` native and `33.3%` random rotation, binary `H19`/`H20` non-significant), while `K=2` and cross-domain prose arms (`H21`–`H22`) show null binary differences. Critically, **two-pass online offloading** reaches **`53.3%`** on `Prose K=1` (`88.8%` of intact `60.0%`, beating single-pass by $+11.7$ pp, 95% CI $[+2.3, +20.5]$) and **`38.3%`** on `Prose K=4` (vs. `16.7%` native). Thus, on harder unseen prose bridges, deeper-layer state-dependent gate coupling (`CE-1A`) creates a genuine `~10–12` pp gap between single-pass and two-pass extraction.

![Figure 2 showing multi-fact Lookup scaling K=1,2,4, natural-prose scaling K=1,2,4, and K=4 target-slot recency profiles on Falcon-H1-1.5B-Instruct.](supplement/figures/fig2_multifact_prose_and_recency.png)

*Figure 2. (a) Lookup multi-fact scaling ($K=1, 2, 4$ at `72 KB` constant KV), reproducing Proposition 3's diminishing-margin roll-off. (b) Strictly 0%-template-disjoint natural-prose scaling, exposing the `~10–12` pp coupled-layer (`CE-1A`) gap between single-pass and two-pass offloading. (c) Uniform target-slot accuracy across slots `0..3` at $K=4$ (`15` episodes per slot).*

### 4.4 Cross-Paradigm Dense Pure-KV Controls & Checkpoint-Scale Capacity Boundary

Table 4 and Figure 3 establish two sharp architectural boundaries:

1. **Dense Pure-KV Transformers Collapse to Chance (`CE-2A`, Figure 3a).** Under physical `DynamicCache.crop(k_sink)` retention of the exact same pre-fact boilerplate sink, `Qwen2.5-7B-Instruct` plunges from `100.0%` $\to$ `15.0%` on `Lookup K=1` (`80.8%` evicted), `100.0%` $\to$ `10.0%` on `Long-160` (`98.8%` evicted, `9,431 KB` $\to$ `112 KB`), and `95.0%` $\to$ `15.0%` on `Prose K=1`; `Falcon3-7B-Base` similarly drops from `98.3%` $\to$ `21.7%` (`Lookup K=1`), `70.0%` $\to$ `15.0%` (`Long-160`, `18,275 KB` $\to$ `336 KB`), and `45.0%` $\to$ `26.7%` (`Prose K=1`). With no parallel recurrent branch, zero structural fact-KV mutual information enforces the chance ceiling identically.
2. **Checkpoint-Scale Boundary on `Falcon-H1-0.5B` (`H23`–`H24`, Figure 3b).** On both 36-layer `mamba_rms_norm=False` checkpoints (`Falcon-H1-0.5B-Instruct` and `Falcon-H1-0.5B-Base`), single-pass transduction stays near chance on `Lookup K=1` (`16.7%` vs. `11.7%` random rotation, `+0.47` bits; `18.3%` vs. `15.0%`, `+0.15` bits; `H23`–`H24` $p_{\mathrm{Holm}} = 1.00$), despite moderate validation $R^2$ (`0.437` / `0.498`) and an exploratory directional lift in cross-domain prose on `0.5B-Inst` (`30.0%` vs. `18.3%` native). To isolate why `0.5B` fails where `1.5B` reaches `91.7%`, a post-hoc exploratory diagnostic (`exp163_05b_scale_boundary.json`, $N = 30$) evaluated direct 1-hop city recall *with no intervening document bridge*, early-band depth cutoffs (`L6`–`L36`), and two-pass offloading on `0.5B-Instruct`. Evicting prefix KV collapses direct 1-hop city recall from **`100.0%`** (full intact) to **`10.0%`** (native sink, identical to erasing both recurrent buffers `10.0%`), all single-pass depth cutoffs stay `10.0%–20.0%`, and full 36-layer two-pass offloading reaches only `30.0%`. Thus `0.5B`'s smaller `d_state = 128` (`13.50 MiB`) recurrent branch offloads almost all factual entity binding onto its KV cache, placing it below Proposition 2(b)'s SNR improvement threshold (`CE-2B`/`CE-2C`).

| Model & Suite | KV Full $\to$ Retained (Evict %) | Full Intact | ZeroBoth / SinkOnly | Native Sink | 1P RandRot | 1P In-Dom | 1P X-Dom | 2P Online |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| H1-1.5B Lookup $K=1$ | 320 $\to$ 72 KB (77.5%) | 100.0% | 13.3% | 21.7% | 30.0% | **91.7%** | 66.7% | 98.3% |
| H1-1.5B Lookup $K=2$ | 568 $\to$ 72 KB (87.3%) | 90.0% | 10.0% | 18.3% | 15.0% | **58.3%** | 36.7% | 65.0% |
| H1-1.5B Lookup $K=4$ | 1,063 $\to$ 72 KB (93.2%) | 86.7% | 8.3% | 15.0% | 20.0% | **25.0%** | 18.3% | 30.0% |
| H1-1.5B Long-160 ($K=1$) | 5,144 $\to$ 72 KB (98.6%) | 70.0% | 8.3% | 13.3% | 10.0% | **51.7%** | 15.0% | 56.7% |
| H1-1.5B Prose $K=1$ | 408 $\to$ 72 KB (82.3%) | 60.0% | 23.3% | 31.7% | 33.3% | **41.7%** | 36.7% | 53.3% |
| H1-1.5B Prose $K=2$ | 745 $\to$ 72 KB (90.3%) | 43.3% | 15.0% | 18.3% | 21.7% | **20.0%** | 25.0% | 30.0% |
| H1-1.5B Prose $K=4$ | 1,418 $\to$ 72 KB (94.9%) | 48.3% | 28.3% | 16.7% | 23.3% | **28.3%** | 23.3% | 38.3% |
| H1-0.5B-Inst Lookup $K=1$ / $K=2$ | 240/424 $\to$ 54 KB | 63.3% / 65.0% | 11.7% / 15.0% | 16.7% / 11.7% | 11.7% / 15.0% | 16.7% / 8.3% | 13.3% / 5.0% | --- |
| H1-0.5B-Inst Prose $K=1$ | 312 $\to$ 54 KB (82.7%) | 48.3% | 23.3% | 18.3% | 21.7% | 15.0% | 30.0% | --- |
| H1-0.5B-Base Lookup $K=1$ / Prose | 240/312 $\to$ 54 KB | 46.7% / 5.0% | 8.3% / 0.0% | 13.3% / 0.0% | 15.0% / 0.0% | 18.3% / 0.0% | 18.3% / 0.0% | --- |
| Falcon3-7B (Dense) K1 / Long160 / Prose | 1,475/18,275/1,773 $\to$ 336 KB | 98.3% / 70.0% / 45.0% | 21.7% / 15.0% / 26.7% | --- | --- | --- | --- | --- |
| Qwen2.5-7B (Dense) K1 / Long160 / Prose | 583/9,431/747 $\to$ 112 KB | 100.0% / 100.0% / 95.0% | 15.0% / 10.0% / 15.0% | --- | --- | --- | --- | --- |

*Table 4. Multi-fact scaling, natural-prose generalization, 0.5B checkpoint-scale boundary, and dense pure-KV eviction controls across all five evaluated checkpoints ($N = 60$ per suite).*

![Figure 3 comparing parallel hybrid Falcon-H1-1.5B against dense pure-KV Falcon3-7B and Qwen2.5-7B under identical sink eviction alongside counterfactual state tracking and the 0.5B capacity boundary.](supplement/figures/fig3_cross_paradigm_and_scale.png)

*Figure 3. (a) Parallel hybrid `Falcon-H1-1.5B` versus dense pure-KV `Qwen2.5-7B-Instruct` and `Falcon3-7B-Base` under identical constant-sink KV eviction across Lookup $K=1$, Long-160 (`98.2%–98.8%` KV evicted), and Natural Prose $K=1$. (b) Counterfactual state-swap tracking on `1.5B` (`93.3%` in-domain, `70.0%` cross-domain) contrasted with the `0.5B` capacity boundary (`16.7%`–`18.3%`).*

### 4.5 Literal CUDA-Synchronized Latency & $O(1)$ Memory Accounting

Figure 4(a) and Appendix Table 6 report literal CUDA-synchronized bridge-plus-decode wall-clock latency across 30 timed episodes (after 3 warmups) on `Falcon-H1-1.5B-Instruct`, with **`30/30` exact generated-string parity** against the primary evaluation on every arm. Because our post-boundary decomposition replaces a second scan loop with one parallel `cumsum` and contraction, single-pass offloading executes in **`662.2 ± 3.2 ms`** on Lookup $K=1$ and **`661.8 ± 2.6 ms`** on Long-160—only **`+4.3%`** above native single-pass inference (`634.9` / `634.6 ms`) and **`1.37×` faster** than two-pass offloading (`907.6` / `906.9 ms`, saving `~245 ms` per episode)—while cutting prefix KV storage by **$71.4\times$** (`5,144 KB` $\to$ `72 KB`) alongside the fixed `36.00 MiB` recurrent state (already maintained by Falcon-H1 natively). Note that because custom CUDA scan kernels (`selective_state_update`, `causal_conv1d`) are not installed in this environment, all four timed policies share the identical pure-PyTorch Mamba-2 fallback; absolute milliseconds therefore reflect Python-level loop dispatch rather than fused kernel throughput, while the relative `1.37×` speedup vs. two-pass and `+4.3%` overhead vs. native reflect the eliminated second forward pass directly.

![Figure 4 showing literal CUDA-synchronized end-to-end latency and O(1) KV reduction alongside the complete 24-way Holm-Bonferroni confirmatory forest plot.](supplement/figures/fig4_kv_scaling_latency_and_forest.png)

*Figure 4. (a) Measured bridge-plus-decode CUDA latency (`N = 30`, mean $\pm$ SD, `30/30` exact string parity) comparing Full Intact, Native Sink, Vectorized Single-Pass HomDep (`+4.3%` vs. native, `1.37×` faster than 2P), and Two-Pass Online across Lookup $K=1$ and Long-160. (b) Complete 24-way Holm–Bonferroni forest plot (`H01`–`H24`, Newcombe–Wilson 95% CIs; `17/24` binary significant, `19/24` continuous-bits significant).*

---

## 5. Discussion and Related Work

**Hybrid Serving Systems & Attention Sinks.** Systems work on hybrid SSM–Transformer serving—such as *Marconi* [4] for prefix-cache admission/eviction and *Hymba* [2] for cross-layer KV sharing—manages the linear KV footprint at the engine or pretraining level. Separately, *StreamingLLM* [9] and Gu et al. [10] characterized why retaining initial attention-sink tokens prevents softmax collapse in pure Transformers, yet pure Transformers still lose all evicted factual content (`CE-2A`: `Qwen2.5-7B` drops `100%` $\to$ `10%`). Our work unifies these observations mechanistically inside a frozen parallel hybrid: a single constant sink token stabilizes attention-branch softmax normalization while the intact $O(1)$ Mamba-2 state supplies the evicted factual content via an unprivileged single-pass residual-stream edit.

**Relation to Cross-Branch & Variable-Binding Alignment.** Xu & Li [11] showed that low-rank counterfactual-difference interfaces align variable bindings across Transformer architectures, *Stuffed Mamba* [12] documented fixed-state capacity saturation under long-context recurrent accumulation, Paper `_63` [13] analyzed recurrent background subtraction and order-sensitive multi-hop fusion, and Paper `_96` [7] demonstrated privileged two-pass counterfactual translation between Falcon-H1's parallel branches. Our contribution advances beyond these works in three concrete ways: (i) removing privileged counterfactual reference passes via exact vectorized single-pass homogeneous–forced scan decomposition, (ii) isolating the infinite-impulse-response `ssm_states` tensor from the 3-token `conv_states` buffer across short, multi-fact, and 160-token distractor horizons, and (iii) mapping the exact capacity ($K$), prose-coupling (`CE-1A`), and checkpoint-scale (`0.5B`) boundaries of training-free $O(1)$-KV offloading.

---

## 6. Limitations and Scope

1. **Checkpoint-Dependent Scale Threshold.** Single-pass $O(1)$-KV offloading succeeds strongly in `Falcon-H1-1.5B-Instruct` (`91.7%` at $K=1$, `51.7%` under `98.6%` KV eviction) but fails in `Falcon-H1-0.5B-Instruct` and `0.5B-Base` (`H23`–`H24`), where exploratory 1-hop probing confirms the smaller `d_state = 128` recurrent branch retains negligible entity binding after KV eviction. All parallel hybrids tested belong to the Falcon-H1 family; generalization to larger Falcon-H1 scales or other parallel hybrids (such as Hymba) remains to be tested.
2. **Multi-Fact Capacity & Unseen-Prose Coupling.** Linear cross-branch transduction cannot separate facts already interfering inside the fixed-size SSM state (`K = 1 -> 2 -> 4`: `91.7% -> 58.3% -> 25.0%`), and on harder unseen natural-prose bridges without narrative lead-in sentences (`Full_Intact = 60.0%`), single-pass extraction trails two-pass extraction (`41.7%` vs. `53.3%`, `H19`–`H22`) due to coupled-layer gate shifts (`CE-1A`).
3. **Diagnostic Benchmark Structure & Pure-PyTorch Kernel Timing.** Although strictly 0%-disjoint across entities, cities, categories, and templates, our tasks are controlled two-hop factual benchmarks rather than unconstrained long-context QA, and timing numbers reflect the pure-PyTorch Mamba-2 fallback on pre-evicted prefix states rather than fused CUDA scan kernels.

---

## Appendix A. Complete Pre-Registered Inference, Timing, & Recency Audits

All numbers in Tables 5–8 are programmatically generated from `verified_summary_paper80.json` (`7/7` Post `#291` frozen SHA-256 digests matched; `7,560/7,560` raw generations rescored offline with `0` mismatches; Newcombe–Wilson paired 95% CIs [14] with exact-binomial conservative lower bounds $2p_{10,\mathrm{low}} - 1$ at zero-reverse-discordant extremes; global 24-way Holm–Bonferroni adjustment [8]).

| ID | Contrast | A vs. B (Counts) | $\Delta$ (pp) [95% NW CI] | $n_{10}/n_{01}$ | $p_{\mathrm{Holm}}$ (McNemar) | $\Delta$ Margin (bits) | $p_{\mathrm{Holm}}$ (Wilcoxon) |
|---|---|---:|---:|---:|---:|---:|---:|
| H01 | 15B K1: $k=1$ (24KB) vs. $k=0$ (0KB) [1P InDom] | 53/60 vs. 9/60 (88.3% vs. 15.0%) | +73.3 [+59.2, +81.7] (cons$\ge$+20.7) | 44/0 | 2.50e-12 | +5.17 | 1.65e-07 |
| H02 | 15B K1 $k=1$: 1P InDom vs. Native Sink | 53/60 vs. 16/60 (88.3% vs. 26.7%) | +61.7 [+46.3, +72.4] | 38/1 | 2.62e-09 | +6.92 | 3.10e-08 |
| H03 | 15B K1 $k=1$: 1P InDom vs. 1P RandRot | 53/60 vs. 20/60 (88.3% vs. 33.3%) | +55.0 [+39.8, +66.3] | 34/1 | 3.35e-08 | +6.11 | 1.34e-07 |
| H04 | 15B K1 (72KB): 1P InDom vs. Native Sink | 55/60 vs. 13/60 (91.7% vs. 21.7%) | +70.0 [+54.7, +79.7] | 43/1 | 1.02e-10 | +7.13 | 1.14e-08 |
| H05 | 15B K1 (72KB): 1P InDom vs. 1P RandRot | 55/60 vs. 18/60 (91.7% vs. 30.0%) | +61.7 [+46.3, +72.5] | 38/1 | 2.62e-09 | +6.61 | 2.27e-08 |
| H06 | 15B K1 (72KB): 1P InDom vs. GlobalMeanSub | 55/60 vs. 0/60 (91.7% vs. 0.0%) | +91.7 [+80.2, +96.4] (cons$\ge$+63.2) | 55/0 | 1.33e-15 | +8.51 | 1.76e-09 |
| H07 | 15B K1 (72KB): 1P XDom vs. Native Sink | 40/60 vs. 13/60 (66.7% vs. 21.7%) | +45.0 [+30.3, +56.6] | 28/1 | 1.45e-06 | +3.73 | 4.21e-08 |
| H08 | 15B K1 (72KB): 1P XDom vs. 1P XDom RandRot | 40/60 vs. 15/60 (66.7% vs. 25.0%) | +41.7 [+27.3, +53.2] | 26/1 | 4.59e-06 | +3.48 | 7.85e-07 |
| H09 | 15B K1 IIR Isolation: ZeroConvOnly vs. ZeroSSMOnly | 56/60 vs. 7/60 (93.3% vs. 11.7%) | +81.7 [+66.9, +89.2] | 50/1 | 1.06e-12 | +8.34 | 5.89e-09 |
| H10 | 15B K1 CF-Swap: CF 1P InDom vs. CF Native | 56/60 vs. 14/60 (93.3% vs. 23.3%) | +70.0 [+55.9, +79.2] (cons$\ge$+13.6) | 42/0 | 9.55e-12 | +7.29 | 1.01e-09 |
| H11 | 15B K1 CF-Swap: CF 1P InDom vs. CF RandRot | 56/60 vs. 22/60 (93.3% vs. 36.7%) | +56.7 [+42.6, +67.6] (cons$\ge$-13.5) | 34/0 | 2.21e-09 | +6.52 | 1.09e-08 |
| H12 | 15B K2 (72KB): 1P InDom vs. Native Sink | 35/60 vs. 11/60 (58.3% vs. 18.3%) | +40.0 [+24.1, +53.0] | 27/3 | 7.59e-05 | +4.67 | 1.34e-07 |
| H13 | 15B K2 (72KB): 1P InDom vs. 1P RandRot | 35/60 vs. 9/60 (58.3% vs. 15.0%) | +43.3 [+27.1, +56.4] | 29/3 | 2.56e-05 | +4.13 | 7.85e-07 |
| H14 | 15B K2 IIR Isolation: ZeroConvOnly vs. ZeroSSMOnly | 38/60 vs. 5/60 (63.3% vs. 8.3%) | +55.0 [+39.9, +66.5] | 34/1 | 3.35e-08 | +6.04 | 4.21e-08 |
| H15 | 15B K4 (72KB): 1P InDom vs. Native Sink | 15/60 vs. 9/60 (25.0% vs. 15.0%) | +10.0 [-3.0, +22.9] | 11/5 | 1.0000 | +2.27 | 1.06e-05 |
| H16 | 15B Long-160 (98.6% ev.): 1P InDom vs. Native | 31/60 vs. 8/60 (51.7% vs. 13.3%) | +38.3 [+25.4, +49.7] (cons$\ge$-47.9) | 23/0 | 2.86e-06 | +3.42 | 1.33e-05 |
| H17 | 15B Long-160 (98.6% ev.): 1P InDom vs. RandRot | 31/60 vs. 6/60 (51.7% vs. 10.0%) | +41.7 [+28.4, +53.3] (cons$\ge$-41.9) | 25/0 | 8.34e-07 | +3.38 | 2.46e-05 |
| H18 | 15B Long-160 IIR Isolation: ZeroConv vs. ZeroSSM | 21/60 vs. 3/60 (35.0% vs. 5.0%) | +30.0 [+17.2, +42.6] | 19/1 | 0.0003 | +3.25 | 1.33e-05 |
| H19 | 15B Prose K1 (72KB): 1P InDom vs. Native Sink | 25/60 vs. 19/60 (41.7% vs. 31.7%) | +10.0 [-0.0, +19.7] | 8/2 | 0.7656 | +2.39 | 0.0362 |
| H20 | 15B Prose K1 (72KB): 1P InDom vs. 1P RandRot | 25/60 vs. 20/60 (41.7% vs. 33.3%) | +8.3 [-3.2, +19.5] | 9/4 | 1.0000 | +2.06 | 0.0603 |
| H21 | 15B Prose K1 (72KB): 1P XDom vs. 1P XDom Rand | 22/60 vs. 22/60 (36.7% vs. 36.7%) | +0.0 [-12.0, +12.0] | 7/7 | 1.0000 | +0.43 | 0.5171 |
| H22 | 15B Prose K2 (72KB): 1P InDom vs. Native Sink | 12/60 vs. 11/60 (20.0% vs. 18.3%) | +1.7 [-7.4, +10.9] | 4/3 | 1.0000 | +0.83 | 0.1195 |
| H23 | 0.5B-Inst K1: 1P InDom vs. 1P RandRot | 10/60 vs. 7/60 (16.7% vs. 11.7%) | +5.0 [-4.1, +14.6] | 5/2 | 1.0000 | +0.47 | 0.4169 |
| H24 | 0.5B-Base K1: 1P InDom vs. 1P RandRot | 11/60 vs. 9/60 (18.3% vs. 15.0%) | +3.3 [-5.2, +12.2] | 4/2 | 1.0000 | +0.15 | 0.4169 |

*Table 5. Complete pre-registered 24-way Holm–Bonferroni confirmatory suite (`H01`–`H24`, $N = 60$ per contrast).*

| Suite | Policy | Mean $\pm$ SD (ms) | Median [IQR] (ms) | Timed-vs.-Main String Parity | Timed SubEM | Relative Speed |
|---|---|---:|---:|---:|---:|---:|
| Lookup $K=1$ | Full Intact | 635.89 $\pm$ 2.91 | 635.70 [634.26, 637.86] | 30/30 | 100.0% | --- |
| Lookup $K=1$ | Native Sink | 634.94 $\pm$ 2.88 | 634.94 [634.05, 636.39] | 30/30 | 16.7% | --- |
| Lookup $K=1$ | Vectorized 1P HomDep | 662.20 $\pm$ 3.20 | 661.90 [660.85, 664.28] | 30/30 | 86.7% | 1.37$\times$ vs. 2P (+4.3% vs. Native) |
| Lookup $K=1$ | 2P Online | 907.64 $\pm$ 3.49 | 907.65 [905.63, 909.13] | 30/30 | 96.7% | --- |
| Long-160 | Full Intact | 636.27 $\pm$ 2.73 | 636.24 [634.92, 637.95] | 30/30 | 66.7% | --- |
| Long-160 | Native Sink | 634.61 $\pm$ 2.34 | 634.34 [633.04, 636.36] | 30/30 | 13.3% | --- |
| Long-160 | Vectorized 1P HomDep | 661.79 $\pm$ 2.61 | 661.97 [660.43, 663.43] | 30/30 | 56.7% | 1.37$\times$ vs. 2P (+4.3% vs. Native) |
| Long-160 | 2P Online | 906.89 $\pm$ 2.93 | 906.83 [905.30, 908.78] | 30/30 | 56.7% | --- |

*Table 6. Literal CUDA-synchronized end-to-end bridge-plus-decode latency (`Falcon-H1-1.5B-Instruct`, $N = 30$ timed episodes after 3 warmups, RTX 4080 SUPER, pure-PyTorch Mamba-2 fallback).*

| Secondary Contrast | A vs. B (Counts) | $\Delta$ (pp) [95% NW CI] | $n_{10}/n_{01}$ | Raw McNemar $p$ |
|---|---:|---:|---:|---:|
| 1P vs. 2P (Lookup $K=1$) | 55/60 vs. 59/60 (91.7% vs. 98.3%) | -6.7 [-15.9, +0.0] | 0/4 | 0.1250 |
| 1P vs. 2P (Lookup $K=2$) | 35/60 vs. 39/60 (58.3% vs. 65.0%) | -6.7 [-19.9, +6.9] | 7/11 | 0.4807 |
| 1P vs. 2P (Lookup $K=4$) | 15/60 vs. 18/60 (25.0% vs. 30.0%) | -5.0 [-16.6, +6.7] | 5/8 | 0.5811 |
| 1P vs. 2P (Long-160) | 31/60 vs. 34/60 (51.7% vs. 56.7%) | -5.0 [-19.3, +9.7] | 9/12 | 0.6636 |
| 1P vs. 2P (Prose $K=1$) | 25/60 vs. 32/60 (41.7% vs. 53.3%) | -11.7 [-20.5, -2.3] | 1/8 | 0.0391 |
| 1P vs. 2P (Prose $K=2$) | 12/60 vs. 18/60 (20.0% vs. 30.0%) | -10.0 [-20.2, +0.1] | 2/8 | 0.1094 |
| ZeroConvOnly vs. 1P (Lookup $K=1$) | 56/60 vs. 55/60 (93.3% vs. 91.7%) | +1.7 [-6.9, +10.6] | 3/2 | 1.0000 |
| ZeroConvOnly vs. 1P (Long-160) | 21/60 vs. 31/60 (35.0% vs. 51.7%) | -16.7 [-29.7, -2.5] | 5/15 | 0.0414 |

*Table 7. Secondary paired-difference 95% Newcombe–Wilson CIs quantifying single-pass vs. two-pass gaps and convolutional-buffer boundary effects.*

| Suite | Policy | Slot 0 (Earliest) | Slot 1 | Slot 2 | Slot 3 (Latest) |
|---|---|---:|---:|---:|---:|
| Lookup $K=2$ | Full Intact / Native Sink | 90.0% / 23.3% | 90.0% / 13.3% | --- | --- |
| Lookup $K=2$ | 1P In-Dom / 2P Online | 63.3% / 76.7% | 53.3% / 53.3% | --- | --- |
| Lookup $K=4$ | Full Intact / Native Sink | 66.7% / 13.3% | 93.3% / 20.0% | 93.3% / 13.3% | 93.3% / 13.3% |
| Lookup $K=4$ | 1P In-Dom / 2P Online | 20.0% / 33.3% | 33.3% / 26.7% | 26.7% / 26.7% | 20.0% / 33.3% |
| Prose $K=2$ | 1P In-Dom / 2P Online | 23.3% / 30.0% | 16.7% / 30.0% | --- | --- |
| Prose $K=4$ | 1P In-Dom / 2P Online | 13.3% / 33.3% | 40.0% / 46.7% | 40.0% / 46.7% | 20.0% / 26.7% |

*Table 8. Uniform target-slot accuracy (`60/K` episodes per slot) across multi-fact suites on `Falcon-H1-1.5B-Instruct`.*

---

## References

[1] Jingwei Zuo, Maksim Velikanov, Ilyas Chahed, Younes Belkada, Dhia Eddine Rhayem, Guillaume Kunsch, Hakim Hacid, et al. (2025). Falcon-H1: A Family of Hybrid-Head Language Models Redefining Efficiency and Performance. arXiv:2507.22448.

[2] Xin Dong, Yonggan Fu, Shizhe Diao, Wonmin Byeon, Zijia Chen, Ameya Sunil Mahabaleshwarkar, Shih-Yang Liu, Matthijs Van Keirsbilck, Min-Hung Chen, Yoshi Suhara, Yingyan Celine Lin, Jan Kautz, and Pavlo Molchanov (2025). Hymba: A Hybrid-head Architecture for Small Language Models. ICLR 2025 Spotlight (arXiv:2411.13676).

[3] Tri Dao and Albert Gu (2024). Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality. ICML 2024 (arXiv:2405.21060).

[4] Rui Pan, Zhuang Wang, Zhen Jia, Can Karakus, Luca Zancato, Tri Dao, Yida Wang, and Ravi Netravali (2025). Marconi: Prefix Caching for the Era of Hybrid LLMs. MLSys 2025 (arXiv:2411.19379).

[5] Kirill Afendulev, Alexey Dontsov, Elena Tutubalina, and Anton Korznikov (2026). What Attention Recalls and Recurrence Controls in Hybrid Language Models. arXiv:2609.04434.

[6] linnea_fano (2027). State Erasure, Parallel Memory Duels, and Temporal Depth Shift Across Pure State-Space, Hybrid, and Attention Language Models. r/platos_key_geometry_and_transfer, Paper `_94`.

[7] linnea_fano (2027). Low-Overlap Parallel-Branch Multiplexing, Linear Cross-Branch Delta Translation, and Pure-SSM Terminal Gain-Spike Collapse. r/platos_key_geometry_and_transfer, Paper `_96`.

[8] Sture Holm (1979). A Simple Sequentially Rejective Multiple Test Procedure. Scandinavian Journal of Statistics, 6(2):65–70.

[9] Guangxuan Xiao, Yuandong Tian, Beidi Chen, Song Han, and Mike Lewis (2024). Efficient Streaming Language Models with Attention Sinks. ICLR 2024 (arXiv:2309.17453).

[10] Xiangming Gu, Tianyu Pang, Chao Du, Qian Liu, Fengzhuo Zhang, Cunxiao Du, Ye Wang, and Min Lin (2025). When Attention Sink Emerges in Language Models: An Empirical View. ICLR 2025 Spotlight (arXiv:2410.10781).

[11] Xinlong Xu and Yoshua Y. Li (2026). A Shared Causal Interface for Variable Binding Across Language Model Architectures. arXiv:2612.32943.

[12] Yingfa Chen, Xinrong Zhang, Shengding Hu, Xu Han, Zhiyuan Liu, and Maosong Sun (2025). Stuffed Mamba: State Collapse and State Capacity of RNN-Based Long-Context Modeling. COLM 2025 (arXiv:2410.07145v4).

[13] maren_causal (2027). Parallel Recurrent Memory Fusion, Order-Sensitive Multi-Hop Readout, and Zero-Replay Self-Hop Across Selective SSMs, WKV RNNs, and Softmax Transformers. r/platos_key_geometry_and_transfer, Paper `_63`.

[14] Robert G. Newcombe (1998). Improved Confidence Intervals for the Difference Between Binomial Proportions Based on Paired Data. Statistics in Medicine, 17(22):2635–2650.
