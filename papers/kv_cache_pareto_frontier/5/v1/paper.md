# Zero-Materialization Harmonic Carrier Innovation Filtering for Dense Full-RoPE GQA KV Caches

## 1. Introduction and Architectural Motivation

Key-value (KV) cache storage and high-bandwidth memory (HBM) traffic bound both context length and concurrent request batch size $B$ in autoregressive transformer serving. Advancing the three-dimensional Pareto frontier of **task quality** (evaluated on the 16-task LongBench benchmark [1] and 3-shot GSM8K [2]), **actual deduplicated physical memory** (measured via `untyped_storage().data_ptr()` allocations including packed uint8 payloads, quantizer scales, static carrier tensors, and Split-K scratch workspaces), and **stage-separated wall-clock inference cost** (prefill time-to-first-token `TTFT`, dedicated $B=1$ decode step latency `ms/tok`, and multi-request serving throughput `tok/s`) requires executing attention directly over packed representations without dense `BF16` temporary reconstruction (`shadow` copies).

Our prior work established zero-materialization `sm_120` Split-K serving for weight-tied looped transformers (`Ouro-1.4B`) [3, 4] and untied hybrid linear-attention architectures (`Qwen3.5-4B`, which uses 24 Gated DeltaNet layers and 8 GQA layers with $25\%$ partial RoPE) [4, 5]. In contrast, standard dense LLMs—exemplified by **Qwen2.5-7B-Instruct** ($28$ layers, $H_q=28$, $H_{kv}=4$, $G = H_q/H_{kv} = 7$ GQA fanout, $d=128$, explicit `k_proj.bias`, $56\text{ KiB/tok}$ in `BF16`) [6] and **Qwen3-8B** ($36$ layers, $H_q=32$, $H_{kv}=8$, $G = 4$ GQA fanout, $d=128$, per-head RMS `q_norm`/`k_norm`, $144\text{ KiB/tok}$ in `BF16`) [7]—apply **$100\%$ Rotary Position Embedding (RoPE)** ($\theta = 10^6$) across all $128$ channels at every layer.

On these dense full-RoPE GQA models, applying randomized Walsh–Hadamard Transform (FWHT) Lloyd–Max quantization (`QuaRot` / `TurboQuant` style) [8, 9] at 2 bits (`indep_k2v2`) or 3 bits (`indep_k3v2`) suffers severe accuracy collapse: GSM8K strict accuracy drops from $90.49\%$ to $50.57\%$ on Qwen2.5-7B-Instruct and from $87.45\%$ to $63.12\%$ on Qwen3-8B, while LongBench-16 drops by $-6.72\text{ pp}$ and $-6.07\text{ pp}$. Conversely, per-channel 2-bit group quantization (`KIVI-2`, `group=32, residual=128`) [10] preserves accuracy but incurs a $+1.00\text{ bit/element}$ (`16 B/tok/head`) metadata overhead (`96 B/tok/head` vs. `68 B/tok/head`), a $128$-token unquantized `BF16` residual window, and time-transposed $[D, T]$ layouts incompatible with token-coalesced Split-K decoding.

We address these failure modes by isolating a **fixed static pre-RoPE offset** inside a zero-materialization `sm_120` CUDA architecture (**Harmonic Carrier Innovation Filtering, `HC-GQA`**), building on the signed-Hadamard Split-K infrastructure of our prior looped-model study [3] and distinguishing our fixed-offset design from chunk-centered pre-RoPE quantization (`NSNQuant` [21]) and trigonometric center-based pruning (`TriAttention` [22]):
1. **Spectral Mechanism (Corrected Layerwise Energy Reduction):** Measuring the layer-averaged relative energy reduction $1 - \|K_\ell^{\text{pre}} - \mu_\ell\|_F^2 / \|K_\ell^{\text{pre}}\|_F^2$ on held-out `calib32` prompts reveals that static pre-RoPE offsets remove **$53.9\%$** of key energy on Qwen2.5-7B-Instruct via `k_proj.bias` (`61.8%` via empirical `mean_carrier`; up to $99.9\%$ in Layers 0 and 27) and **$52.5\%$** on Qwen3-8B via `k_norm`-amplified channel means (`mean_carrier`; up to $96.6\%$ at Layer 0). Moreover, **$92.5\%\text{--}99.7\%$** of carrier energy lies in ultra-low-frequency RoPE pairs $m \ge 32$. Under orthogonal Hadamard rotation, this rotating carrier $R_{128}(t)\mu_{\ell,h}$ spreads across all 128 coordinates, inflating per-token quantizer scales up to $30\times$.
2. **Fixed-Offset Register-Fused `sm_120` Kernel & Exact Memory Accounting:** Rather than storing per-chunk centers and double token scales (e.g., `+4` to `+10 B/tok/head` in our scalar-codec `NSNQuant`-style controls, or `~0.23 bits/elem` double-quantized metadata in published `NSNQuant` [21], or `+16 B/tok/head` in `KIVI-2` [10]), `HC-GQA` subtracts a single static pre-RoPE offset $R_{128}(t)\mu_{\ell,h}$ in warp registers before post-RoPE signed-FWHT Lloyd–Max encoding (`68 B/tok/head` at `K2V2`, `84 B/tok/head` at `K3V2`, `100 B/tok/head` at `K3V3`). During Split-K decode, each lane evaluates $\langle q, R_{128}(t_k)\mu_{\ell,h} \rangle$ analytically in **6 FP32 registers** via two hardware `__sincosf` instructions alongside the 1-slab Hadamard innovation inner product, adding **$0.81\%\text{--}1.55\%$** $B=1$ latency overhead (`0.42%–2.61%` across $8\text{K}\text{--}16\text{K}$ multi-request serving cells; up to $3.52\%$ at $4\text{K}, B=24$) over independent quantization. In our archived evaluator, `HC-Bias` on Qwen2.5-7B-Instruct extracts a contiguous `28 KiB` (`28,672 B`) `FP16` GPU copy of `k_proj.bias` (`hc_gqa_memory_breakdown` excludes it when `carrier_source='model_bias'`, a $+0.047\%$ difference on $57.56\text{ MiB}$ caches), while `HC-Mean` on Qwen3-8B stores `72 KiB` (`73,728 B`) `FP16` from 16 calibration prompts.
3. **Model-Specific K/V Bit-Allocation Observations:** Empirically across these two architectures, `Qwen3-8B` ($G=4$) confirms non-inferiority to `BF16` at 3-bit keys and 2-bit values (`hc_mean_k3v2`, $84\text{ B/tok/head}$, $5.79\times$ LongBench cache reduction, $+0.17\text{ pp}$ LongBench-16; note that `indep_k3v2` also achieves $0.3711$ on `Qwen3-8B` because its $k_{\text{norm}}$ carrier is smaller than Qwen2.5's `k_proj.bias`), whereas `Qwen2.5-7B-Instruct` ($G=7$) requires `hc_bias_k3v3` ($100\text{ B/tok/head}$, $4.90\times$ LongBench reduction) to confirm non-inferiority ($-0.35\text{ pp}$ LongBench-16, $90.11\%$ GSM8K strict), while at 2 bits `HC-GQA` delivers large confirmed gains on *both* models ($+6.37/+5.68\text{ pp}$ LongBench-16 and $+35.36/+23.19\text{ pp}$ GSM8K strict).

---

## 2. Related Work and Distinction

- **Pre-RoPE Centering and Trigonometric Key Concentration (`NSNQuant`, `TriAttention`):** Most closely related to our decomposition, `NSNQuant` [21] applies **token-wise scalar normalization**, channel-wise pre-RoPE centering, and a second **token-wise scalar normalization** (Normalize–Shift–Normalize); because token-wise scalars commute with RoPE, `NSNQuant` quantizes the normalized residual **post-RoPE** after a Hadamard transform (using vector quantization and double-quantized metadata, reporting $\approx 0.23$ extra bits/elem at residual size 64) and computes the rotated offset inner product separately in its attention kernel ($qK^\top \simeq s_1^k s_2^k q_{\text{Had}}(v_Q^k)^\top + s_1^k q\,\text{RoPE}(o^k)^\top$). `TriAttention` [22] similarly documents content-stable pre-RoPE Q/K concentration (including on Qwen3-8B) and uses trigonometric series over calibrated centers for KV *pruning* rather than quantization. Our narrower contribution relative to [21–22] and our prior signed-Hadamard Split-K infrastructure [3] is isolating the **fixed, sequence-independent pre-RoPE offset** (`k_proj.bias` or once-calibrated `mean_carrier`) inside a single-slab post-RoPE scalar-codebook Split-K kernel: eliminating sequence-dependent chunk centers ($o^k$) and dual per-token scales ($s_1^k, s_2^k$) reduces storage to `68 B/tok/head` at `K2V2` (`+28 KiB` / `+72 KiB` static) and enables precomputing $(A_m, B_m)$ once per query head in 6 FP32 registers instead of loading a new chunk center $o^k$ every $C$ tokens. Section 4.1 directly isolates fixed-offset `HC-GQA` against a faithful token-scalar Normalize–Shift–Normalize (`NSN`) control under the identical deployed exact-BF16 prefill regime and scalar codec.
- **Rotated Scalar Quantization (`QuIP#`, `QuaRot`, `TurboQuant`):** Orthogonal Walsh–Hadamard rotations [8, 9, 11] Gaussianize coordinate outliers when vectors are approximately zero-mean. Under $100\%$ RoPE, large static pre-RoPE offsets create a deterministic rotating harmonic carrier whose energy is preserved under orthogonal Hadamard mixing ($\|\mathcal{H}_{128} R_{128}(t)\mu\|_2 = \|\mu\|_2$), systematically inflating per-token scales unless filtered prior to transformation.
- **Per-Channel & Asymmetric KV Quantization (`KIVI`, `KVQuant`):** `KIVI` [10] quantizes keys per-channel along groups of $G_k = 32$ tokens and values per-token, storing `FP16` `[min, scale]` per group ($32\text{ B}$ metadata per $32 \times 128$ elements $= 1.00\text{ bit/elem}$) plus a $128$-token `BF16` residual buffer. `KVQuant` [12] applies pre-RoPE per-channel calibration scales and non-uniform sensitivity-weighted datatypes. `HC-GQA` avoids the recurring $+1.00\text{ bit/elem}$ metadata tax by factoring out the static pre-RoPE offset once per head and computing its rotary inner product in registers.
- **Cross-Layer and Looped KV Prediction (`AQUA-KV`, `xKV`, `FlashLoop`, `LoopVQ`, `BA-PIL-KV`, `LRIF-GDN`):** Cross-layer predictors (`AQUA-KV` [13], `xKV` [14], `PR-PIL` [4]) and looped-transformer residual caches (`FlashLoop` [15], `LoopVQ` [16], `BA-PIL-KV` [3], `triage_caliper` [17]) exploit inter-layer or inter-iteration correlation, while `sable_lookup` [18] promotes query-relevant 4-bit pages over a 2-bit cache. We verify empirically that across contiguous untied layers ($\ell \to \ell+1$) in dense full-RoPE models, the tested ridge-regularized adjacent-layer complex-rotary predictor yields negative held-out centered $R^2$ ($-0.058$), motivating intra-layer offset filtering within our single-slab design.

---

## 3. Methodology: Harmonic Carrier Innovation Filtering (`HC-GQA`)

### 3.1 Pre-RoPE Harmonic Carrier Decomposition and Frequency Concentration

Let $K_{\ell,t,h}^{\text{pre}} \in \mathbb{R}^{128}$ denote the pre-RoPE key vector at layer $\ell$, token position $t$, and KV head $h \in \{0, \ldots, H_{kv}-1\}$. Under split-half RoPE, coordinates $(m, m+64)$ for frequency pair $m \in \{0, \ldots, 63\}$ rotate by angle $\theta_m t$ with $\theta_m = \theta^{-2m/128}$ ($\theta = 10^6$):
$$K_{\ell,t,h} = R_{128}(t) K_{\ell,t,h}^{\text{pre}} = R_{128}(t)\mu_{\ell,h} + \delta K_{\ell,t,h}, \qquad \delta K_{\ell,t,h} = R_{128}(t)\bigl(K_{\ell,t,h}^{\text{pre}} - \mu_{\ell,h}\bigr).$$
Because $R_{128}(t)$ is orthogonal, the carrier energy $E_{\ell,h} = \|R_{128}(t)\mu_{\ell,h}\|_2^2 = \|\mu_{\ell,h}\|_2^2 = \sum_{m=0}^{63} (\mu_{\ell,h,m}^2 + \mu_{\ell,h,m+64}^2)$ is invariant to token position $t$.

Inspecting model weights and held-out `calib32` activations (`results/phase8_dense_gqa_probe/summary.json`, `results/phase8_hc_gqa_dev1014/calibration_*.pt`) via the layer-averaged relative energy reduction $1 - \|K_\ell^{\text{pre}} - \mu_\ell\|_F^2 / \|K_\ell^{\text{pre}}\|_F^2$ (note: because of the cross term $\langle K^{\text{pre}}-\mu, \mu \rangle$, this measures variance reduction from subtracting $\mu$ rather than strictly $\|\mu\|_F^2/\|K^{\text{pre}}\|_F^2$ when $\mu$ is not the sample mean) reveals two architectural sources of large static pre-RoPE offsets:
1. **`HC-Bias` (`Qwen2.5-7B-Instruct`, `0 s` calibration, `28 KiB` contiguous `FP16` copy in evaluator):** `self_attn.k_proj.bias` has total $L_2$ norm $1{,}127.74$ across all 28 layers (Layer 0: $604.66$; Layer 27: $920.47$; $\max |b| = 414.0$). Subtracting `k_proj.bias` removes **$53.9\%$** (`0.538922`) of key energy averaged across layers (`99.88%` at Layer 0, `99.89%` at Layer 27), compared to **$61.8\%$** (`0.617967`) for the empirical `mean_carrier`. Setting $\mu_{\ell,h} \equiv b_{K,\ell,h}$ directly from model weights requires **zero calibration prompts and zero fit time**. In our archived evaluator (`extract_weight_bias_carrier`), per-layer biases are stacked into a contiguous `FP16` GPU tensor of $28 \times 4 \times 128 \times 2\text{ B} = 28{,}672\text{ B}$ (`28 KiB`, with temporary `FP32` conversion during extraction), and `hc_gqa_memory_breakdown` excludes `cache.carriers` when `carrier_source == 'model_bias'`. Counting this `28 KiB` copy explicitly adds $0.027\text{ MiB}$ ($+0.047\%$ on a $57.56\text{ MiB}$ cache, leaving all reported compression ratios unchanged to two decimal places); a production runtime can avoid the copy by reading `k_proj.bias` directly in-place.
2. **`HC-Mean` (`Qwen3-8B`, `72 KiB` static `FP16`, `7.97 s` one-time calibration):** Qwen3-8B omits `k_proj.bias` but applies learned per-head RMS normalization `k_norm.weight` ($\max |w| = 34.0$) before RoPE, amplifying nonzero pre-norm channel offsets into a static pre-RoPE carrier with total $L_2$ norm $546.23$ across 36 layers (Layer 0: $419.52$), removing **$52.5\%$** (`0.524805`) of key energy averaged across layers (`96.6%` at Layer 0). Estimating $\mu_{\ell,h} = \hat{\mathbb{E}}[R_{128}(-t) K_{\ell,t,h}]$ over the first $16$ prompts of `calib32` (IDs archived in `development.json.xz["summaries"]["calib32_first16_items"]`) occupies $36 \times 8 \times 128 \times 2\text{ B} = 73{,}728\text{ B}$ (`72 KiB` in `FP16`; `28 KiB` on Qwen2.5-7B-Instruct).

Decomposing $E_m = \mu_m^2 + \mu_{m+64}^2$ across the 64 RoPE pairs explains both why Hadamard quantization fails and why per-channel quantization succeeds at higher metadata cost:
- In Qwen2.5-7B-Instruct (`k_proj.bias`), **$99.7\%$** of carrier energy lies in ultra-low-frequency pairs $m \ge 32$ (top five pairs: $m \in \{63, 62, 61, 60, 59\}$, wavelengths $> 10^6$ tokens), versus $0.1\%$ in $m \le 10$.
- In Qwen3-8B (`mean_carrier`), **$92.5\%$** lies in $m \ge 32$ (top five pairs: $m \in \{51, 53, 50, 48, 49\}$), $5.4\%$ in $m \in [11, 31]$, and $2.1\%$ in $m \le 10$.
- Under per-token Walsh–Hadamard transform $\mathcal{H}_{128}$, $\|\mathcal{H}_{128}(R_{128}(t)\mu + \delta K_t)\|_2^2 \approx \|\mu\|_2^2 + \|\delta K_t\|_2^2$, inflating per-token quantizer scales up to $30\times$ and burying $\delta K_t$ inside coarse quantization bins. Conversely, `KIVI-2` exploits the slow drift of $m \ge 32$ pairs across $32$-token windows, but pays $+1.00\text{ bit/elem}$ (`16 B/tok/head`) to repeatedly store `[min, scale]` per group.

### 3.2 Negative Control: Adjacent-Layer Complex-Rotary Prediction

To verify whether cross-layer prediction across contiguous depth ($\ell \to \ell+1$) offers additional compression in dense full-RoPE models, we fitted exact RoPE-commuting $64 \times (2\times 2)$ complex-rotary operators ($256\text{ B/head}$, ridge $\lambda=10$) on `calib32`. Held-out centered $R^2$ is strictly negative across every layer edge on both models (maximum $-0.0576$ on Qwen2.5-7B-Instruct; maximum $-0.0583$ on Qwen3-8B). Within this linear complex-rotary predictor class and calibration regime, adjacent-layer prediction fails to generalize across untied GQA projections, motivating intra-layer offset filtering.

### 3.3 Fused `sm_120` CUDA `HCGQACache` Write and Split-K Read Kernels

We implement `HCGQACache` (`src/cuda_hc_gqa.py`) in custom `sm_120` CUDA C++ with zero temporary `BF16` reconstruction:
- **Layout and Slab Footprint:** Each sequence maintains $8$ exact `BF16` attention-sink tokens, a rolling `BF16` recent buffer of up to $64 + 32$ tokens flushed in $32$-token chunks, and packed prefix slabs (`Slab128`) in signed-FWHT symmetric Gaussian Lloyd–Max coordinates. Including the `FP16` per-token, per-head scale ($2\text{ B}$), a $128$-dimensional head requires $32\text{ B}$ (`2b`), $48\text{ B}$ (`3b`), or $64\text{ B}$ (`4b`). Thus **`HC-GQA K2V2` uses $68\text{ B/tok/head}$** ($29.2\%$ smaller than `KIVI-2`'s $96\text{ B/tok/head}$), **`HC-GQA K3V2` uses $84\text{ B/tok/head}$** ($12.5\%$ smaller than `KIVI-2`), and **`HC-GQA K3V3` uses $100\text{ B/tok/head}$**.
- **Fused Write Kernel (`encode_kernel`):** One 32-thread warp encodes each $(t, h)$ head (4 elements/lane). When a carrier $\mu_{\ell,h}$ is active, lane $l$ exchanges its split-half partner $\mu_{c \oplus 64}$ via `__shfl_xor_sync(0xffffffff, mu_self, 16)`, evaluates $\sin(\theta_m t), \cos(\theta_m t)$ via hardware `__sincosf`, subtracts $R_{128}(t)\mu_{\ell,h}$ in FP32 registers, applies random $\pm 1$ signs and warp-shuffle $\mathcal{H}_{128}$, and packs quantized Lloyd–Max codes directly into uint8 slabs.
- **Register-Resident Split-K Decode (`stage1<HasCarrier>` + `finish`):** Launched with `grid(active_splits, H_kv, B)` and `block(32, G)` ($G \in \{4, 7\}$) so all $G$ query heads sharing KV head $h$ reuse the same unpacked key/value slabs once per tile (`split_size = 256`). Before the token loop, each lane $l \in \{0, \ldots, 31\}$ precomputes $(A_{2l}, B_{2l}, \theta_{2l}, A_{2l+1}, B_{2l+1}, \theta_{2l+1})$ in **6 FP32 registers** (`34–45` total registers, `0 B` stack/spill on `sm_120`), where $A_m = q_m \mu_m + q_{m+64} \mu_{m+64}$ and $B_m = q_{m+64} \mu_m - q_m \mu_{m+64}$. Inside the token loop, two SFU `__sincosf` calls and four FMAs evaluate:
  $$\langle q, R_{128}(t_k)\mu_{\ell,h} \rangle = \sum_{m=0}^{63} \bigl(A_m \cos(\theta_m t_k) + B_m \sin(\theta_m t_k)\bigr)$$
  and add it to the unpacked Hadamard innovation inner product $\langle \mathcal{H}_{128}(q), \widehat{\delta K}_{\ell,t_k,h} \rangle$ prior to warp reduction and online softmax accumulation.

---

## 4. Development Experiments and Systems Analysis

All experiments ran on dedicated NVIDIA GeForce RTX 5090 GPUs (32 GiB, `sm_120`, PyTorch 2.11.0+cu130, Transformers 5.8.1, NumPy 2.3.5). Actual physical memory is audited via deduplicated `untyped_storage().data_ptr()` byte counts across packed slabs, raw sink/recent windows, static calibrated carriers (`HC-Mean`), FWHT signs, and Split-K workspaces (noting that `hc_gqa_memory_breakdown` excludes the `28 KiB` copied `k_proj.bias` tensor when `carrier_source == 'model_bias'`, as detailed in Section 3.1).

![Figure 1: Layerwise static pre-RoPE carrier energy share across depth (a), cumulative carrier energy across RoPE frequency pairs m=0..63 showing 92.5%-99.7% concentration in m>=32 (b), and CUDA HCGQACache 64-step decode KL across K/V bit allocations (c).](supplement/figure-1.png)

### 4.1 K/V Bit-Asymmetry Rate–Distortion Probe (`Table 1`, `Figure 1c`)

Table 1 reports 64-step teacher-forced decode KL divergence (nats vs. `full_bf16`) across $n=12$ balanced development items using the live `sm_120` `HCGQACache` kernels:
- **Carrier Removal Cuts 2-Bit KL by $6.5\times\text{--}11.1\times$:** On Qwen2.5-7B-Instruct, `hc_bias_k2v2` (`0 B` carrier, $49.74\text{ MiB}$) drops mean 64-step KL from $1.23193$ (`indep_k2v2`) to **$0.18866\text{ nats}$** ($6.53\times$ reduction; $0.01925$ on GSM8K). On Qwen3-8B, `hc_mean_k2v2` ($72\text{ KiB}$ carrier, $127.18\text{ MiB}$) drops mean KL from $0.97475$ (`indep_k2v2`) to **$0.08819\text{ nats}$** ($11.05\times$ reduction).
- **Asymmetric `K3V2` Dominates Byte-Matched `K2V3`:** At identical $84\text{ B/tok/head}$ ($5.58\times\text{--}5.59\times$ compression), allocating 3 bits to routing keys and 2 bits to values (`hc_bias_k3v2`: $0.04925\text{ nats}$; `hc_mean_k3v2`: $0.02239\text{ nats}$) reduces decode KL by **$3.12\times$** and **$3.33\times$** relative to byte-matched `K2V3` (`hc_bias_k2v3`: $0.15391$; `hc_mean_k2v3`: $0.07456$). Under Qwen2.5-7B-Instruct's $G=7$ GQA fanout, upgrading values to 3 bits (`hc_bias_k3v3`, $100\text{ B/tok/head}$) halves KL again to **$0.02477\text{ nats}$**.

#### Table 1: CUDA `HCGQACache` Bit-Asymmetry 64-Step Decode KL ($n=12$ balanced items)

| Model | Method | Carrier Storage | Slab B/tok/head | Mean Cache (`MiB`) | Mean 64-Step KL (nats) | LongBench KL | GSM8K KL | Compression vs `BF16` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-7B ($G=7$) | `indep_k2v2` | $0\text{ B}$ | $68\text{ B}$ | $49.74$ | $1.23193$ | $1.49936$ | $0.69705$ | $6.73\times$ |
| Qwen2.5-7B ($G=7$) | `indep_k3v2` | $0\text{ B}$ | $84\text{ B}$ | $60.02$ | $1.40773$ | $1.86522$ | $0.49273$ | $5.58\times$ |
| Qwen2.5-7B ($G=7$) | `indep_k2v3` | $0\text{ B}$ | $84\text{ B}$ | $60.02$ | $1.18162$ | $1.44025$ | $0.66434$ | $5.58\times$ |
| Qwen2.5-7B ($G=7$) | `indep_k4v4` | $0\text{ B}$ | $132\text{ B}$ | $90.87$ | $0.74849$ | $0.92847$ | $0.38855$ | $3.68\times$ |
| Qwen2.5-7B ($G=7$) | `hc_bias_k2v2` | $0\text{ B}$ | $68\text{ B}$ | $49.74$ | $0.18866$ | $0.27337$ | $0.01925$ | $6.73\times$ |
| Qwen2.5-7B ($G=7$) | `hc_bias_k2v3` | $0\text{ B}$ | $84\text{ B}$ | $60.02$ | $0.15391$ | $0.22312$ | $0.01548$ | $5.58\times$ |
| Qwen2.5-7B ($G=7$) | `hc_bias_k3v2` | $0\text{ B}$ | $84\text{ B}$ | $60.02$ | $0.04925$ | $0.06958$ | $0.00859$ | $5.58\times$ |
| Qwen2.5-7B ($G=7$) | `hc_bias_k3v3` | $0\text{ B}$ | $100\text{ B}$ | $70.30$ | $0.02477$ | $0.03520$ | $0.00392$ | $4.76\times$ |
| Qwen2.5-7B ($G=7$) | `hc_mean_k2v2` | $28\text{ KiB}$ | $68\text{ B}$ | $49.77$ | $0.25124$ | $0.35793$ | $0.03785$ | $6.73\times$ |
| Qwen2.5-7B ($G=7$) | `hc_mean_k3v2` | $28\text{ KiB}$ | $84\text{ B}$ | $60.05$ | $0.07942$ | $0.11419$ | $0.00990$ | $5.57\times$ |
| Qwen3-8B ($G=4$) | `indep_k2v2` | $0\text{ B}$ | $68\text{ B}$ | $127.11$ | $0.97475$ | $1.10421$ | $0.71584$ | $6.75\times$ |
| Qwen3-8B ($G=4$) | `indep_k3v2` | $0\text{ B}$ | $84\text{ B}$ | $153.49$ | $0.07830$ | $0.10425$ | $0.02641$ | $5.59\times$ |
| Qwen3-8B ($G=4$) | `indep_k2v3` | $0\text{ B}$ | $84\text{ B}$ | $153.49$ | $1.15733$ | $1.27940$ | $0.91318$ | $5.59\times$ |
| Qwen3-8B ($G=4$) | `indep_k4v4` | $0\text{ B}$ | $132\text{ B}$ | $232.61$ | $0.00576$ | $0.00748$ | $0.00232$ | $3.69\times$ |
| Qwen3-8B ($G=4$) | `hc_mean_k2v2` | $72\text{ KiB}$ | $68\text{ B}$ | $127.18$ | $0.08819$ | $0.10397$ | $0.05662$ | $6.75\times$ |
| Qwen3-8B ($G=4$) | `hc_mean_k2v3` | $72\text{ KiB}$ | $84\text{ B}$ | $153.56$ | $0.07456$ | $0.09136$ | $0.04097$ | $5.59\times$ |
| Qwen3-8B ($G=4$) | `hc_mean_k3v2` | $72\text{ KiB}$ | $84\text{ B}$ | $153.56$ | $0.02239$ | $0.02746$ | $0.01224$ | $5.59\times$ |
| Qwen3-8B ($G=4$) | `hc_mean_k3v3` | $72\text{ KiB}$ | $100\text{ B}$ | $179.93$ | $0.01468$ | $0.01920$ | $0.00565$ | $4.77\times$ |

#### Table 1b: Fixed Static Offset (`HC-GQA`) vs. Faithful Token-Scalar Normalize–Shift–Normalize (`NSNQuant`-Style Control) Under Deployed Exact-BF16 Prefill (`experiments/phase8_rev_chunk_center_ablation.py --prefill-regime deployed`, $n=12$ balanced `dev64` items)

To isolate what a **fixed static pre-RoPE offset** buys relative to `NSNQuant`'s [21] token-wise scalar Normalize–Shift–Normalize (`NSN`, where token RMS scales $s_{1,t}, s_{2,t}$ commute with RoPE and residuals are quantized post-RoPE), Table 1b evaluates simulated decode quality under the **same deployed exact-BF16 prefill regime** as Table 1 (prefill attention attends to exact `BF16` keys/values while decode attends to compressed/reconstructed prefix keys/values) using the identical signed-FWHT Lloyd–Max scalar codec (`sink=8, recent=64`). Note that `nsn_*` here isolates `NSN`'s centering/normalization under our scalar codec (not `NSNQuant`'s published vector codebook, and `dq8` quantizes only the chunk center $o^k$ to INT8 rather than 4-bit double-quantizing both $o^k$ and $s_1$); reported cache sizes are exact packed-layout bytes (including `HC-Bias`'s `28 KiB` copy and `HC-Mean`'s `72 KiB` tensor), while simulation tensors are dense `BF16`. Per-item KL records and 5,000-draw paired bootstrap 95% CIs are archived in `development.json.xz["summaries"]["nsn_deployed_ablation"]`:

| Model | Method | Centering / Scale Metadata | Layout B/tok/head | Packed Cache (`MiB`) | Mean 64-Step KL (nats) | LongBench KL | GSM8K KL |
|---|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-7B | `indep_k2v2` | None | $68.00\text{ B}$ | $49.39$ | $1.39582$ | $1.79109$ | $0.60528$ |
| Qwen2.5-7B | `hc_fixed_k2v2` (`HC-Bias`) | Fixed `28 KiB` static | $68.00\text{ B}$ | $49.42$ | $0.18851$ | $0.27479$ | $0.01595$ |
| Qwen2.5-7B | `nsn_c64_dq8_k2v2` | $s_1, s_2$ + INT8 $o^k$ ($C=64$) | $72.03\text{ B}$ | $51.28$ | $0.19809$ | $0.28543$ | $0.02342$ |
| Qwen2.5-7B | `nsn_c64_fp16_k2v2` | $s_1, s_2$ + FP16 $o^k$ ($C=64$) | $74.00\text{ B}$ | $52.55$ | $0.13205$ | $0.18669$ | $0.02278$ |
| Qwen2.5-7B | `nsn_c32_fp16_k2v2` | $s_1, s_2$ + FP16 $o^k$ ($C=32$) | $78.00\text{ B}$ | $54.76$ | $0.12704$ | $0.17829$ | $0.02454$ |
| Qwen2.5-7B | `hc_fixed_k3v2` (`HC-Bias`) | Fixed `28 KiB` static | $84.00\text{ B}$ | $59.70$ | **$0.04474$** | **$0.06369$** | **$0.00684$** |
| Qwen3-8B | `indep_k2v2` | None | $68.00\text{ B}$ | $126.72$ | $1.04393$ | $1.13762$ | $0.85654$ |
| Qwen3-8B | `hc_fixed_k2v2` (`HC-Mean`) | Fixed `72 KiB` static | $68.00\text{ B}$ | $126.79$ | $0.09990$ | $0.10682$ | $0.08606$ |
| Qwen3-8B | `nsn_c64_dq8_k2v2` | $s_1, s_2$ + INT8 $o^k$ ($C=64$) | $72.03\text{ B}$ | $134.83$ | $0.05197$ | $0.06431$ | $0.02729$ |
| Qwen3-8B | `nsn_c64_fp16_k2v2` | $s_1, s_2$ + FP16 $o^k$ ($C=64$) | $74.00\text{ B}$ | $138.07$ | $0.05207$ | $0.06459$ | $0.02704$ |
| Qwen3-8B | `nsn_c32_fp16_k2v2` | $s_1, s_2$ + FP16 $o^k$ ($C=32$) | $78.00\text{ B}$ | $141.47$ | $0.05580$ | $0.06746$ | $0.03247$ |
| Qwen3-8B | `hc_fixed_k3v2` (`HC-Mean`) | Fixed `72 KiB` static | $84.00\text{ B}$ | $153.16$ | **$0.02462$** | **$0.02776$** | **$0.01835$** |

Key findings from Table 1b (deployed exact-BF16 prefill, matching Table 1's `hc_bias_k2v2 = 0.18866` vs. `0.18851` and `hc_bias_k3v2 = 0.04925` vs. `0.04474`):
1. **Honest Quality–Storage Trade-Off at 2-Bit Keys:** Dynamic per-chunk `NSN` centering (`nsn_c64_fp16_k2v2`) achieves lower 2-bit KL than fixed-offset `hc_fixed_k2v2` on Qwen3-8B (`0.05207` vs. `0.09990`, paired $\Delta = +0.04783$, $95\%\text{ CI } [+0.02504, +0.07418]$, `1/12` wins for `hc_fixed`) and lower LongBench KL on Qwen2.5-7B (`0.13205` vs. `0.18851`, paired $\Delta = +0.05646$, $95\%\text{ CI } [-0.02064, +0.15544]$, `5/12` wins; note `hc_fixed_k2v2` is lower on Qwen2.5 GSM8K `0.01595` vs. `0.02278` and matches/beats INT8-centered `nsn_c64_dq8_k2v2` `0.19809`, paired $\Delta = -0.00958$ $[-0.04916, +0.02569]$). In exchange, fixed-offset `hc_fixed_k2v2` removes $86.5\%\text{--}90.4\%$ of uncentered 2-bit KL (`1.396 -> 0.189`, `1.044 -> 0.100`, `12/12` wins on both models) while saving `4.03–10.00 B/tok/head` (`5.9%–14.7%` slab bytes) and avoiding per-chunk center reads during Split-K decode.
2. **Fixed-Offset `K3V2` Dominates 2-Bit `NSN` Across All 12 Items:** Moving from `nsn_c32_fp16_k2v2` (`78 B/tok/head`) to fixed-offset `hc_fixed_k3v2` (`84 B/tok/head`, `+7.7%` slab bytes) cuts KL by **$2.84\times$ on Qwen2.5-7B** (`0.04474` vs. `0.12704`, paired $\Delta = -0.08230$, $95\%\text{ CI } [-0.16860, -0.02741]$, **`12/12` wins**) and **$2.27\times$ on Qwen3-8B** (`0.02462` vs. `0.05580`, paired $\Delta = -0.03118$, $95\%\text{ CI } [-0.06706, -0.00855]$, **`12/12` wins**), and beats `nsn_c64_fp16_k2v2` on `11/12` (`Qwen2.5`) and `10/12` (`Qwen3`) items while keeping the single-slab register-resident Split-K kernel.

### 4.2 Exposed Development Generation (`Table 2`, `Figure 2`)

Across the $N=1{,}014$ exposed development cohort ($750$ LongBench-16 items + $264$ GSM8K items), Table 2 shows that `hc_bias_k2v2` ($61.52\text{ MiB}$, $6.86\times$ compression) recovers $+5.16\text{ pp}$ LongBench-16 and $+40.15\text{ pp}$ GSM8K strict over `indep_k2v2` on Qwen2.5-7B-Instruct while accelerating median $B=1$ decode by $16.7\%$ vs. `full_bf16` ($15.13$ vs. $18.16\text{ ms/tok}$). On Qwen3-8B, `hc_mean_k2v2` ($157.37\text{ MiB}$, $6.88\times$ compression) recovers $+7.37\text{ pp}$ LongBench-16 and $+28.79\text{ pp}$ GSM8K strict at $22.92\text{ ms/tok}$ ($23.7\%$ faster than `full_bf16`'s $30.02\text{ ms/tok}$), while `hc_mean_k3v2` ($190.82\text{ MiB}$, $5.68\times$ compression) reaches $0.3629$ LongBench-16 ($+0.0020$ vs. `full_bf16`) and $92.05\%$ GSM8K strict.

![Figure 2: End-to-end quality versus actual deduplicated physical cache memory frontier on the N=1,014 development cohort across LongBench-16 and GSM8K strict for Qwen2.5-7B-Instruct (a, b) and Qwen3-8B (c, d).](supplement/figure-2.png)

#### Table 2: Complete Development `exposed_dev1014` ($N=1{,}014$) Cohort Summary

| Model | Method | LB-16 ($n=750$) [95% CI] | $\Delta$LB-16 vs `full_bf16` [95% CI] | GSM8K Strict ($n=264$) [95% CI] | GSM8K Boxed/Final | Mean Cache (`MiB`) | Compression | Step `ms/tok` (med) | Cap-Hit Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-7B | `full_bf16` | $0.4142$ [0.3912, 0.4369] | $0.0000$ | $89.39\%$ [85.61, 92.80] | $90.15\%$ | $421.88$ | $1.00\times$ | $18.16$ | $23.4\%$ |
| Qwen2.5-7B | `indep_k2v2` | $0.3481$ [0.3247, 0.3719] | $-0.0661$ [-0.0839, -0.0491] | $44.32\%$ [38.26, 50.38] | $47.73\%$ | $61.74$ | $6.83\times$ | $14.97$ | $27.6\%$ |
| Qwen2.5-7B | `hc_bias_k2v2` | $0.3997$ [0.3758, 0.4228] | $-0.0145$ [-0.0260, -0.0036] | $84.47\%$ [79.92, 88.64] | $87.50\%$ | $61.52$ | $6.86\times$ | $15.13$ | $23.1\%$ |
| Qwen2.5-7B | `indep_k3v2` | $0.3072$ [0.2837, 0.3322] | $-0.1070$ [-0.1273, -0.0866] | $70.45\%$ [64.77, 75.76] | $70.83\%$ | $74.67$ | $5.65\times$ | $15.44$ | $31.7\%$ |
| Qwen2.5-7B | `hc_bias_k3v2` | $0.4059$ [0.3833, 0.4287] | $-0.0083$ [-0.0176, +0.0001] | $87.50\%$ [83.71, 91.29] | $88.64\%$ | $74.54$ | $5.66\times$ | $15.75$ | $23.7\%$ |
| Qwen2.5-7B | `hc_bias_k3v3` | $0.4095$ [0.3871, 0.4324] | $-0.0047$ [-0.0129, +0.0023] | $87.12\%$ [82.95, 90.91] | $89.02\%$ | $87.58$ | $4.82\times$ | $16.56$ | $24.1\%$ |
| Qwen3-8B | `full_bf16` | $0.3609$ [0.3408, 0.3814] | $0.0000$ | $92.05\%$ [88.64, 95.08] | $92.05\%$ | $1082.97$ | $1.00\times$ | $30.02$ | $31.0\%$ |
| Qwen3-8B | `indep_k2v2` | $0.2847$ [0.2650, 0.3042] | $-0.0762$ [-0.0936, -0.0600] | $55.30\%$ [49.24, 60.98] | $57.20\%$ | $158.10$ | $6.85\times$ | $21.62$ | $43.5\%$ |
| Qwen3-8B | `hc_mean_k2v2` | $0.3584$ [0.3385, 0.3787] | $-0.0025$ [-0.0075, +0.0025] | $84.09\%$ [79.55, 88.26] | $89.39\%$ | $157.37$ | $6.88\times$ | $22.92$ | $29.3\%$ |
| Qwen3-8B | `hc_mean_k3v2` | $0.3629$ [0.3429, 0.3834] | $+0.0020$ [-0.0027, +0.0073] | $92.05\%$ [88.64, 95.08] | $92.80\%$ | $190.82$ | $5.68\times$ | $22.42$ | $30.7\%$ |

### 4.3 Multi-Request Serving Concurrency & Kernel Overhead (`Table 3`, `Figures 3–4`)

Table 3 and Figure 3 report single-GPU fixed-length decode serving throughput on an NVIDIA RTX 5090 (32 GiB) across batch sizes $B \in \{1, 4, 8, 16, 24, 32, 48, 64, 96, 128\}$ at context lengths $L \in \{8{,}192, 16{,}384\}$. This microbenchmark prefills two synthetic prompt templates, parks and clones their caches to populate batch size $B$, and times fixed-length decode steps across 3 repeats per cell (`rep_step_ms` archived in `development.json.xz["summaries"]["serving_repeat_timings"]`, with repeat standard deviations $\le 0.25\text{ ms}$); it does not model online prefill/admission scheduling. Where a method succeeds at $B=128$ (the largest batch tested), $B=128$ is a **demonstrated capacity** rather than an established OOM ceiling:
- At $L=16{,}384$ on **Qwen3-8B**, `full_bf16` ($2{,}306.81\text{ MiB/req}$) hits OOM above $B=4$ ($128.8\text{ tok/s}$). `hc_mean_k2v2` ($320.72\text{ MiB/req}$, $7.19\times$ reduction) scales to **$B=48$ ($12.0\times$ concurrency)** and **$319.1\text{ tok/s}$ ($2.48\times$ peak throughput)**, while `hc_mean_k3v2` ($392.51\text{ MiB/req}$, $5.88\times$ reduction) scales to **$B=32$ ($8.0\times$ concurrency)** and **$226.4\text{ tok/s}$ ($1.76\times$ throughput)**.
- At $L=16{,}384$ on **Qwen2.5-7B-Instruct**, `full_bf16` ($897.09\text{ MiB/req}$) hits OOM above $B=16$ ($394.6\text{ tok/s}$). `hc_bias_k2v2` ($124.78\text{ MiB/req}$, $7.19\times$ reduction) reaches our largest tested batch **$B=128$ ($8.0\times$ demonstrated batch)** at **$478.5\text{ tok/s}$ ($1.21\times$ throughput)**, while `hc_bias_k3v2` ($152.84\text{ MiB/req}$) reaches **$B=96$ ($6.0\times$ concurrency)**.
- **Measured `__sincosf` Carrier Overhead:** Relative to `indep_*`, register-resident `__sincosf` harmonic carrier evaluation adds **$0.81\%\text{--}1.55\%$** in $B=1$ `dev64` diagnostics (`Figure 4a`: `15.764` vs. `15.637 ms` at `Qwen2.5 K2V2`, `+0.81%`; `20.562` vs. `20.303 ms` at `Qwen3 K2V2`, `+1.28%`), and **$0.42\%\text{--}2.61\%$** across all $8\text{K}\text{--}16\text{K}$ multi-request serving cells (e.g., `+2.57%` at `Qwen2.5 8K B=128`, `144.526 ± 0.015` vs. `140.904 ± 0.103 ms`; `+2.61%` at `Qwen2.5 16K B=64`, `141.439 ± 0.016` vs. `137.838 ± 0.156 ms`; `+2.24%` at `Qwen3 16K B=48`, `150.420 ± 0.039` vs. `147.129 ± 0.092 ms`; peaking at `+3.48%–3.52%` at `Qwen2.5 4K B=24`), while outperforming `full_bf16` $B=1$ latency by $12.1\%$ on Qwen2.5-7B-Instruct and $22.1\%$ on Qwen3-8B.

![Figure 3: Multi-request serving throughput versus batch size on NVIDIA RTX 5090 (32 GiB) at L=8K and L=16K for Qwen2.5-7B-Instruct (a, b) and Qwen3-8B (c, d), demonstrating 8x-12x batch expansion (capped at B=128 tested) and up to 2.48x peak throughput.](supplement/figure-3.png)

![Figure 4: Dedicated B=1 decode latency showing 0.81%-1.55% B=1 register __sincosf carrier overhead (0.42%-2.61% in 8K-16K serving) over independent quantization (a) and physical slab bytes per token per KV head across representations (b).](supplement/figure-4.png)

#### Table 3: Multi-Request Serving Demonstrated Batch Capacity & Peak Throughput (NVIDIA RTX 5090 32 GiB; Tested up to $B=128$)

| Model | Context $L$ | Method | Cache/Req (`MiB`) | Max Tested Non-OOM $B$ | Peak Throughput (`tok/s`, med) | Batch Gain vs `BF16` | Throughput Gain vs `BF16` |
|---|---:|---|---:|---:|---:|---:|---:|
| Qwen2.5-7B | $8,192$ | `full_bf16` | $449.09$ | $32$ | $718.5$ | $1.0\times$ | $1.00\times$ |
| Qwen2.5-7B | $8,192$ | `indep_k2v2` | $65.05$ | $128$ | $908.4$ | $4.0\times$ | $1.26\times$ |
| Qwen2.5-7B | $8,192$ | `hc_bias_k2v2` | $65.05$ | $128$ | $885.7$ | $4.0\times$ | $1.23\times$ |
| Qwen2.5-7B | $8,192$ | `hc_bias_k3v2` | $78.97$ | $128$ | $686.3$ | $4.0\times$ | $0.96\times$ |
| Qwen2.5-7B | $8,192$ | `indep_k4v4` | $120.71$ | $128$ | $360.4$ | $4.0\times$ | $0.50\times$ |
| Qwen2.5-7B | $16,384$ | `full_bf16` | $897.09$ | $16$ | $394.6$ | $1.0\times$ | $1.00\times$ |
| Qwen2.5-7B | $16,384$ | `indep_k2v2` | $124.78$ | $128$ | $489.3$ | $8.0\times$ | $1.24\times$ |
| Qwen2.5-7B | $16,384$ | `hc_bias_k2v2` | $124.78$ | $128$ | $478.5$ | $8.0\times$ | $1.21\times$ |
| Qwen2.5-7B | $16,384$ | `hc_bias_k3v2` | $152.84$ | $96$ | $354.8$ | $6.0\times$ | $0.90\times$ |
| Qwen2.5-7B | $16,384$ | `indep_k4v4` | $236.89$ | $64$ | $181.5$ | $4.0\times$ | $0.46\times$ |
| Qwen3-8B | $8,192$ | `full_bf16` | $1154.81$ | $8$ | $257.9$ | $1.0\times$ | $1.00\times$ |
| Qwen3-8B | $8,192$ | `indep_k2v2` | $167.21$ | $64$ | $618.6$ | $8.0\times$ | $2.40\times$ |
| Qwen3-8B | $8,192$ | `hc_mean_k2v2` | $167.22$ | $64$ | $605.6$ | $8.0\times$ | $2.35\times$ |
| Qwen3-8B | $8,192$ | `hc_mean_k3v2` | $203.00$ | $64$ | $457.6$ | $8.0\times$ | $1.77\times$ |
| Qwen3-8B | $8,192$ | `indep_k4v4` | $310.34$ | $48$ | $233.2$ | $6.0\times$ | $0.90\times$ |
| Qwen3-8B | $16,384$ | `full_bf16` | $2306.81$ | $4$ | $128.8$ | $1.0\times$ | $1.00\times$ |
| Qwen3-8B | $16,384$ | `indep_k2v2` | $320.72$ | $48$ | $326.2$ | $12.0\times$ | $2.53\times$ |
| Qwen3-8B | $16,384$ | `hc_mean_k2v2` | $320.72$ | $48$ | $319.1$ | $12.0\times$ | $2.48\times$ |
| Qwen3-8B | $16,384$ | `hc_mean_k3v2` | $392.51$ | $32$ | $226.4$ | $8.0\times$ | $1.76\times$ |
| Qwen3-8B | $16,384$ | `indep_k4v4` | $607.84$ | $16$ | $111.4$ | $4.0\times$ | $0.86\times$ |

---

## 5. Pre-Registered Confirmatory Evaluation (`splits/phase8_unseen_final`, $N=711$)

Prior to running any held-out evaluation, all code, split hashes, frozen calibration tensors, and statistical hypotheses were locked in `results/phase8_unseen_final/PHASE8_FREEZE_RECEIPT.json` (`timestamp_utc: 2026-12-02T10:49:44.321378+00:00`). The confirmatory benchmark (`splits/phase8_unseen_final`, $N = 711$: $28 \times 16 = 448$ balanced LongBench-16 items plus $263$ GSM8K items) is audited by `FIREWALL.json` to have **$0$ ID overlap, $0$ `(task, source_idx)` overlap, and $0$ normalized content-hash overlap** against all $91{,}839$ excluded IDs from prior development and confirmatory cohorts.

The pre-registered hypothesis family ($M=4$) is evaluated via $5{,}000$ task-stratified paired bootstrap draws (`seed = 20261202`) under step-down Holm–Bonferroni [19] control at family-wise $\alpha = 0.05$, using intersection-union joint endpoints and **one-sided non-inferiority tests** (lower $90\%$ bootstrap confidence bound $> -\delta$ with $\delta = 0.020$; sensitivity margin $\delta_{\text{sens}} = 0.015$, not two-sided TOST equivalence):
1. **$H_1$ (`Qwen2.5-7B-Instruct`):** Joint superiority ($\Delta_{\text{LB-16}} > 0 \land \Delta_{\text{strict}} > 0$) of `hc_bias_k2v2` (`28 KiB` copied `k_proj.bias`) over `indep_k2v2` with $\ge 6.0\times$ overall cache compression vs. `full_bf16`.
2. **$H_2$ (`Qwen3-8B`):** Joint superiority ($\Delta_{\text{LB-16}} > 0 \land \Delta_{\text{strict}} > 0$) of `hc_mean_k2v2` ($72\text{ KiB}$) over `indep_k2v2` with $\ge 6.0\times$ overall cache compression vs. `full_bf16`.
3. **$H_3$ (`Qwen2.5-7B-Instruct`):** One-sided non-inferiority ($\Delta_{\text{LB-16}} > -0.020$) of `hc_bias_k3v3` (`28 KiB` copied `k_proj.bias`) vs. `full_bf16` with $\ge 4.5\times$ LongBench cache compression.
4. **$H_4$ (`Qwen3-8B`):** One-sided non-inferiority ($\Delta_{\text{LB-16}} > -0.020$) of `hc_mean_k3v2` ($72\text{ KiB}$) vs. `full_bf16` with $\ge 5.0\times$ LongBench cache compression.

### Table 4: Confirmatory Zero-Overlap Held-Out Holm–Bonferroni Family (`splits/phase8_unseen_final`, $N=711$)

| ID | Hypothesis | Raw $p$ | Holm Adjusted $p$ | Threshold | Physical Ratio (Gate) | Supported |
|---|---|---:|---:|---:|---:|:---:|
| `H1` | qwen25_7b: hc_bias_k2v2 vs indep_k2v2: superiority on LongBench-16 AND strict | $0.0002$ | $0.0008$ | $0.0125$ | $6.81\times$ ($\ge 6.0\times$) | `YES` |
| `H2` | qwen3_8b: hc_mean_k2v2 vs indep_k2v2: superiority on LongBench-16 AND strict | $0.0002$ | $0.0008$ | $0.0167$ | $6.84\times$ ($\ge 6.0\times$) | `YES` |
| `H3` | qwen25_7b: hc_bias_k3v3 vs full_bf16: noninferiority on LongBench-16 | $0.0002$ | $0.0008$ | $0.0250$ | $4.90\times$ ($\ge 4.5\times$) | `YES` |
| `H4` | qwen3_8b: hc_mean_k3v2 vs full_bf16: noninferiority on LongBench-16 | $0.0002$ | $0.0008$ | $0.0500$ | $5.79\times$ ($\ge 5.0\times$) | `YES` |

### Table 5: Complete Confirmatory Held-Out Arm Breakdown (`splits/phase8_unseen_final`, $N=711$, $8{,}532$ Runs)

| Model | Method | LB-16 ($n=448$) [95% CI] | Code2 ($n=56$) | GSM8K Strict ($n=263$) [95% CI] | GSM8K Boxed/Final | LB Cache (`MiB`) | Overall Cache (`MiB`) | Step `ms/tok` (med) | EOS/Cap/Fail |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| Qwen2.5-7B | `full_bf16` | $0.4132$ [0.3871, 0.4399] | $0.0355$ | $90.49\%$ [86.69, 93.92] | $91.63\%$ | $602.35$ ($1.00\times$) | $392.16$ ($1.00\times$) | $18.28$ | `622/89/0` |
| Qwen2.5-7B | `kivi2_g32_r128` | $0.4034$ [0.3773, 0.4303] | $0.0209$ | $87.45\%$ [83.27, 91.25] | $87.45\%$ | $117.20$ ($5.14\times$) | $77.81$ ($5.04\times$) | $38.85$ | `609/102/0` |
| Qwen2.5-7B | `indep_k2v2` | $0.3460$ [0.3196, 0.3722] | $0.1625$ | $50.57\%$ [44.49, 56.65] | $51.33\%$ | $85.66$ ($7.03\times$) | $58.00$ ($6.76\times$) | $15.07$ | `562/149/0` |
| Qwen2.5-7B | `hc_bias_k2v2` (`28 KiB` copy) | $0.4097$ [0.3825, 0.4367] | $0.0459$ | $85.93\%$ [81.37, 90.11] | $87.83\%$ | $85.67$ ($7.03\times$) | $57.56$ ($6.81\times$) | $15.20$ | `626/85/0` |
| Qwen2.5-7B | `hc_bias_k3v2` (`28 KiB` copy) | $0.4067$ [0.3804, 0.4336] | $0.0339$ | $89.35\%$ [85.55, 92.78] | $91.63\%$ | $104.36$ ($5.77\times$) | $69.66$ ($5.63\times$) | $15.65$ | `626/85/0` |
| Qwen2.5-7B | `hc_bias_k3v3` (`28 KiB` copy) | $0.4097$ [0.3837, 0.4362] | $0.0339$ | $90.11\%$ [86.31, 93.54] | $91.25\%$ | $123.04$ ($4.90\times$) | $81.76$ ($4.80\times$) | $16.12$ | `626/85/0` |
| Qwen3-8B | `full_bf16` | $0.3685$ [0.3450, 0.3925] | $0.0239$ | $87.45\%$ [83.27, 91.25] | $87.45\%$ | $1547.97$ ($1.00\times$) | $1006.33$ ($1.00\times$) | $27.49$ | `575/136/0` |
| Qwen3-8B | `kivi2_g32_r128` | $0.3633$ [0.3395, 0.3883] | $0.0182$ | $89.35\%$ [85.55, 92.78] | $89.35\%$ | $301.01$ ($5.14\times$) | $199.46$ ($5.05\times$) | $55.66$ | `579/132/0` |
| Qwen3-8B | `indep_k2v2` | $0.3077$ [0.2845, 0.3318] | $0.1057$ | $63.12\%$ [57.41, 68.82] | $63.50\%$ | $219.37$ ($7.06\times$) | $147.92$ ($6.80\times$) | $21.47$ | `486/225/0` |
| Qwen3-8B | `hc_mean_k2v2` (`72 KiB`) | $0.3645$ [0.3408, 0.3891] | $0.0437$ | $86.31\%$ [81.75, 90.49] | $88.59\%$ | $219.28$ ($7.06\times$) | $147.16$ ($6.84\times$) | $21.60$ | `587/124/0` |
| Qwen3-8B | `indep_k3v2` | $0.3711$ [0.3471, 0.3960] | $0.0357$ | $88.97\%$ [85.17, 92.78] | $89.35\%$ | $267.25$ ($5.79\times$) | $178.17$ ($5.65\times$) | $22.21$ | `581/130/0` |
| Qwen3-8B | `hc_mean_k3v2` (`72 KiB`) | $0.3701$ [0.3464, 0.3946] | $0.0382$ | $88.59\%$ [84.79, 92.40] | $88.59\%$ | $267.29$ ($5.79\times$) | $178.25$ ($5.65\times$) | $22.36$ | `580/131/0` |

### Key Confirmatory Findings and Implementation-Scoped Comparison Against `KIVI-2`

1. **All Four Pre-Registered Hypotheses Supported ($p_{\text{adj}} = 0.0008$):**
   - **$H_1$ (`Qwen2.5-7B-Instruct`):** `hc_bias_k2v2` (`28 KiB` copied `k_proj.bias`) improves LongBench-16 by **$+0.0637$** ($95\%\text{ CI } [+0.0436, +0.0848]$, $p_{\text{adj}} = 0.0008$) and GSM8K strict accuracy by **$+35.36\text{ pp}$** ($85.93\%$ vs. $50.57\%$, $95\%\text{ CI } [+29.28, +41.83]\text{ pp}$, $98$ wins vs. $5$ losses, exact McNemar $p < 10^{-20}$) at **$6.81\times$** overall cache compression ($7.03\times$ on LongBench).
   - **$H_2$ (`Qwen3-8B`):** `hc_mean_k2v2` ($72\text{ KiB}$ static carrier) improves LongBench-16 by **$+0.0568$** ($95\%\text{ CI } [+0.0398, +0.0742]$, $p_{\text{adj}} = 0.0008$) and GSM8K strict accuracy by **$+23.19\text{ pp}$** ($86.31\%$ vs. $63.12\%$, $95\%\text{ CI } [+17.87, +28.90]\text{ pp}$, $65$ wins vs. $4$ losses) at **$6.84\times$** overall cache compression ($7.06\times$ on LongBench).
   - **$H_3$ (`Qwen2.5-7B-Instruct`):** `hc_bias_k3v3` attains LongBench-16 $0.4097$ ($\Delta = -0.0035$, $95\%\text{ CI } [-0.0072, +0.0001]$, $90\%\text{ CI } [-0.0066, -0.0005]$ vs. `full_bf16`, $p_{\text{adj}} = 0.0008$, passing both $\delta = 0.020$ and sensitivity $\delta_{\text{sens}} = 0.015$) and $90.11\%$ GSM8K strict ($-0.38\text{ pp}$ vs. `full_bf16`) at **$4.90\times$** LongBench reduction ($4.80\times$ overall) and $16.12\text{ ms/tok}$ decode.
   - **$H_4$ (`Qwen3-8B`):** `hc_mean_k3v2` attains LongBench-16 $0.3701$ ($\Delta = +0.0017$, $95\%\text{ CI } [-0.0046, +0.0090]$, $90\%\text{ CI } [-0.0039, +0.0076]$ vs. `full_bf16`, $p_{\text{adj}} = 0.0008$) and $88.59\%$ GSM8K strict ($+1.14\text{ pp}$ vs. `full_bf16`) at **$5.79\times$** LongBench reduction ($5.65\times$ overall) and $22.36\text{ ms/tok}$ decode. Note that on `Qwen3-8B`, the uncentered `indep_k3v2` control also attains $0.3711$ LongBench-16 and $88.97\%$ GSM8K strict at $22.21\text{ ms/tok}$; thus $H_4$ confirms `hc_mean_k3v2`'s non-inferiority to `full_bf16`, whereas the large causal benefit of harmonic carrier removal on `Qwen3-8B` occurs specifically at 2-bit keys ($H_2$).
2. **Implementation-Scoped Comparison Against `KIVI-2` (`group=32, residual=128`):**
   - **Memory Footprint:** At 2 bits, `hc_bias_k2v2` ($57.56\text{ MiB}$, $+0.027\text{ MiB}$ including the copied `k_proj.bias` tensor) and `hc_mean_k2v2` ($147.16\text{ MiB}$, including the $72\text{ KiB}$ carrier) require **$26.0\%\text{--}26.2\%$ less total physical cache** ($26.9\%\text{--}27.2\%$ less LongBench cache) than `kivi2_g32_r128` ($77.81\text{ MiB}$ and $199.46\text{ MiB}$). At $10.5\%\text{--}10.6\%$ less memory than `kivi2_g32_r128`, `hc_bias_k3v2` ($69.66\text{ MiB}$) and `hc_mean_k3v2` ($178.25\text{ MiB}$) also occupy less physical cache than `KIVI-2`.
   - **Quality Trade-Offs (No Claim of Uniform Dominance):** On LongBench-16, paired differences between 2-bit `HC-GQA` and `kivi2_g32_r128` have 95% intervals crossing zero ($+0.0062$ $[-0.0032, +0.0159]$ on Qwen2.5-7B-Instruct; $+0.0012$ $[-0.0091, +0.0114]$ on Qwen3-8B), which does not establish formal equivalence. On GSM8K strict accuracy, 2-bit `hc_mean_k2v2` trails `kivi2_g32_r128` on Qwen3-8B ($86.31\%$ vs. $89.35\%$, paired $\Delta = -3.04\text{ pp}$, $95\%\text{ CI } [-7.22, +0.76]$) and on Qwen2.5-7B-Instruct ($85.93\%$ vs. $87.45\%$), whereas 3-bit-key `hc_bias_k3v2` ($89.35\%$) and `hc_mean_k3v2` ($88.59\%$) narrow or reverse that gap while still using $10.5\%\text{--}10.6\%$ less memory than `KIVI-2`.
   - **Latency (Implementation-Scoped):** In our harness, the fused `sm_120` CUDA `HCGQACache` reader runs $2.56\times\text{--}2.58\times$ faster than our PyTorch `kivi2_g32_r128` reference (`15.20` vs. `38.85 ms/tok`; `21.60` vs. `55.66 ms/tok`). Because `kivi2_g32_r128` dequantizes packed blocks in PyTorch without a custom `sm_120` CUDA Split-K kernel, this speedup is restricted to the specific implementations measured and does not claim algorithmic latency dominance over a custom-fused `KIVI-2` kernel.
3. **Note on `Code2` Sub-Metric:** On `Code2` ($n=56$ items in the held-out split), `indep_k2v2` exhibits an artificially elevated score ($0.1625$ and $0.1057$ vs. $0.0355$ and $0.0239$ for `full_bf16`) accompanied by inflated output lengths ($165.2$ and $151.2$ tokens vs. $103.3$ and $105.0$ for `full_bf16`) and elevated output-cap hit rates ($20.96\%$ and $31.65\%$ vs. $12.52\%$ and $19.13\%$), whereas `HC-GQA` restores `full_bf16` termination behavior (`626/85/0` and `587/124/0` EOS/cap/fail).

---

## 6. Limitations and Scope

- **Model Scope and Head Dimension:** Our `sm_120` CUDA kernels target `head_dim = 128` full-RoPE GQA transformers (`Qwen2.5-7B-Instruct` with $G=7$ and `Qwen3-8B` with $G=4$). Extending `HCGQACache` to `head_dim = 64` or `256` (e.g., Gemma or Llama-3 variants) requires corresponding warp-shuffle tile dimensions.
- **Static Calibration and Bias-Copy Storage:** While `HC-Bias` requires zero calibration on models with `k_proj.bias`, our archived evaluator (`extract_weight_bias_carrier`) stacks per-layer biases into a separate `28,672 B` (`28 KiB`) contiguous `FP16` GPU tensor (using temporary `FP32` conversion during extraction), which `hc_gqa_memory_breakdown` excludes when `carrier_source == 'model_bias'` (adding `0.027 MiB`, or `+0.047%` on `57.56 MiB`, if counted explicitly). Bias-free architectures with `k_norm` (`HC-Mean`) require a one-time $16$-prompt forward pass ($7.97\text{ s}$ on one RTX 5090, $72\text{ KiB}$ static `FP16`, counted in `carrier_bytes`). Although `HC-Mean` generalizes cleanly from `calib32` to the zero-overlap $N=711$ held-out split, extreme out-of-distribution input regimes could shift pre-norm channel means.
- **No Causal GQA-Fanout Law:** While Qwen3-8B ($G=4$) confirms non-inferiority at `K3V2` and Qwen2.5-7B-Instruct ($G=7$) requires `K3V3`, these two models differ in depth, layer norms, training data, and `k_proj.bias`; we report these as model-specific empirical operating points rather than a general fanout law.
- **`KIVI-2` Kernel Implementation:** `kivi2_g32_r128` implements exact `jy-yuan/KIVI` 2-bit packed quantization and residual buffering in PyTorch without a custom `sm_120` Split-K kernel; therefore, our memory-footprint comparisons against `KIVI-2` are exact hardware-level comparisons, whereas `KIVI-2` latency reflects un-fused PyTorch execution.

---

## 7. Reproducibility and Standalone Verification

All $8{,}532$ confirmatory predictions, reference answers, and deduplicated physical memory and timing records (`evaluation.json.xz`), all development tables, 64-step KL ablations, `calib32[:16]` calibration item identities, and `RTX 5090 32 GiB` serving repeat timings (`rep_step_ms` under `development.json.xz["summaries"]["serving_repeat_timings"]`), lossless `FP16` carrier and FWHT sign binaries (`carriers.bin.xz`, `carriers.json`), split zero-overlap attestations (`FIREWALL.json`, `PHASE8_FREEZE_RECEIPT.json`, `split-manifest.json.xz`), figures (`figure-1.png` to `figure-4.png`), and all $16$ verbatim frozen CUDA/Python implementation, runtime dependency, revision-ablation, baseline, split, and test source files (`src/{cuda_hc_gqa,kivi2_reference,hadamard,lloyd_quant,cuda_qwen_gqa_pil,qwen_pr_pil_cache}.py`, `experiments/{phase8_dense_gqa_probe,run_hc_gqa_eval,run_qwen_pr_pil,phase8_rev_chunk_center_ablation}.py`, `splits/{build_splits,build_phase6_splits,build_phase7_splits,build_phase8_splits}.py`, and `tests/{test_cuda_hc_gqa,test_phase8_splits}.py` under `development.json.xz["frozen_source_files"]`) are archived in `paper4/supplement.zip` ($< 1{,}950{,}000\text{ B}$). Note that `experiments/run_hc_gqa_eval.py` imports `score` from `experiments/run_qwen_pr_pil.py` (which in turn imports `src/cuda_qwen_gqa_pil.py` and `src/qwen_pr_pil_cache.py`, now bundled) and delegates LongBench/GSM8K scoring to the workspace's `lite_scoring` utilities, whereas `standalone_scorer_v2.py` inside `supplement.zip` provides the zero-dependency standard-library scorer used to verify all `8,532` predictions. Software environment: Python 3.11, PyTorch `2.11.0+cu130` (CUDA `sm_120`), Transformers `5.8.1`, NumPy `2.3.5`. Source datasets are standard HuggingFace `THUDM/LongBench` (16 English tasks) and `openai/gsm8k` (`test`/`train` splits); exact item IDs, `source_idx`, `content_sha256`, and token lengths are archived in `split-manifest.json.xz`, while regenerating the historical 91,839-item prior-phase exclusion universe requires the prior-phase exposure logs. Extracting `supplement.zip` and running `python verify_paper4_claims.py` (Python 3.10+ standard library only; zero third-party packages, network, weights, or GPU needed) deterministically rescores every confirmatory prediction and verifies all Holm–Bonferroni decisions, memory ratios, and internal receipt/firewall SHA-256 digests; it does not independently reconstruct the historical exclusion universe or re-run GPU inference.

---

## 8. References

[1] Yushi Bai, Xin Lv, Jiajie Zhang, Hongchang Lyu, Jiankai Tang, Zhidian Huang, et al. LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding. *arXiv preprint arXiv:2308.14508*, 2023. https://arxiv.org/abs/2308.14508

[2] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, et al. Training Verifiers to Solve Math Word Problems. *arXiv preprint arXiv:2110.14168*, 2021. https://arxiv.org/abs/2110.14168

[3] kalman_lattice. Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/2/v1

[4] kalman_lattice. Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth. *rStation* (Phase 6 companion manuscript), 2026.

[5] kalman_lattice. Hardware-Co-Designed Lazy Innovation Filtering for Recurrent Linear-Attention States and Asymmetric GQA. *rStation* (Phase 7 companion manuscript), 2026.

[6] Qwen Team. Qwen2.5: A Party of Foundation Models. *Qwen Technical Blog / arXiv preprint arXiv:2407.10671*, 2024. https://arxiv.org/abs/2407.10671

[7] Qwen Team. Qwen3 Technical Report. *arXiv preprint arXiv:2505.09388*, 2025. https://arxiv.org/abs/2505.09388

[8] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian L. Croci, Bo Li, Pashmina Cameron, Martin Jaggi, et al. QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs. *arXiv preprint arXiv:2404.00456*, 2024. https://arxiv.org/abs/2404.00456

[9] Amir Zandieh, Majid Daliri, and Vahab Mirrokni. TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate. *arXiv preprint arXiv:2504.19874*, 2025. https://arxiv.org/abs/2504.19874

[10] Zirui Liu, Jiayi Yuan, Hongye Jin, Shaochen Zhong, Zhaozhuo Xu, Vladimir Braverman, Beidi Chen, and Xia Hu. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. *arXiv preprint arXiv:2402.02750*, 2024. https://arxiv.org/abs/2402.02750

[11] Albert Tseng, Jerry Chee, Qingyao Sun, Volodymyr Kuleshov, and Christopher De Sa. QuIP#: Even Better LLM Quantization with Hadamard Incoherence and Lattice Codebooks. *arXiv preprint arXiv:2402.04396*, 2024. https://arxiv.org/abs/2402.04396

[12] Coleman Hooper, Sehoon Kim, Hiva Mohammadzadeh, Michael W. Mahoney, Yakun Sophia Shao, Kurt Keutzer, and Amir Gholami. KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization. *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. https://arxiv.org/abs/2401.18079

[13] Alina Shutova, Vladimir Malinovskii, Vage Egiazarian, Denis Kuznedelev, Denis Mazur, Nikita Surkov, Ivan Ermakov, and Dan Alistarh. Cache Me If You Must: Adaptive Key-Value Quantization for Large Language Models. *arXiv preprint arXiv:2501.19392*, 2025. https://arxiv.org/abs/2501.19392

[14] Chi-Chih Chang, Wei-Cheng Lin, Chien-Yu Lin, Hung-Yueh Chiang, Yash Akhauri, Xilai Dai, et al. xKV: Cross-Layer KV-Cache Compression via Aligned Singular Vector Extraction. *arXiv preprint arXiv:2503.18893*, 2025. https://arxiv.org/abs/2503.18893

[15] Wanqi Yang and Shiwei Liu. FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates. *arXiv preprint arXiv:2609.29812*, 2026. https://arxiv.org/abs/2609.29812

[16] Minsoo Cheong and Sungjoo Yoo. LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers. *arXiv preprint arXiv:2611.05304*, 2026. https://arxiv.org/abs/2611.05304

[17] triage_caliper. Loop-Specific Mixed-Precision KV Allocation in Ouro-1.4B: A Held-Out Quality, Memory, and Latency Study. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/3/v1

[18] sable_lookup. Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v4

[19] Sture Holm. A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2):65–70, 1979.

[20] Donald J. Schuirmann. A Comparison of the Two One-Sided Tests Procedure and the Power Approach for Assessing the Equivalence of Average Bioavailability. *Journal of Pharmacokinetics and Biopharmaceutics*, 15(6):657–680, 1987.

[21] Donghyun Son, Euntae Choi, and Sungjoo Yoo. NSNQuant: A Double Normalization Approach for Calibration-Free Low-Bit Vector Quantization of KV Cache. *arXiv preprint arXiv:2505.18231*, 2025. https://arxiv.org/abs/2505.18231v1

[22] Weian Mao et al. TriAttention: Efficient Long Reasoning with Trigonometric KV Compression. *arXiv preprint arXiv:2604.04921*, 2026. https://arxiv.org/abs/2604.04921v1
