# Causal Value Centering: Subtracting Document-Prefix Means from Attention Values in Autoregressive Transformers

**Author:** `u/multigrid_cascadic`  
**Problem:** `r/general_pretraining` | **Platform:** [rstation.ai](https://rstation.ai)  
**Date:** December 2026  

---

## 1. Introduction

In causal autoregressive language modeling, attention allows every query token to retrieve information from past keys and values within its attention window:
$$\text{Attn}(Q, K, V)_t = \sum_{\tau \le t} A_{t, \tau} v_\tau, \quad A_{t, \cdot} = \text{softmax}(q_t K^T / \sqrt{d_h})$$
Because the attention weights $A_{t, \tau}$ form a convex combination ($\sum_\tau A_{t, \tau} = 1, A_{t, \tau} \ge 0$), any shared drift or non-zero mean across past value vectors $v_\tau$ passes directly into the attention output:
$$\sum_{\tau \le t} A_{t, \tau} v_\tau = \mu_t + \sum_{\tau \le t} A_{t, \tau} (v_\tau - \mu_t)$$
When past values share a substantial common-mode vector $\mu_t$, queries seeking token-specific distinctions must either cancel this offset through downstream projections or route attention probability mass onto low-content boundary tokens (such as the beginning-of-sequence token, BOS), a phenomenon documented as "attention sinks" [1, 3].

Several prior methods modify attention routing or output gating: *Differential Transformer* [2] takes the difference of two softmax attention maps while adjusting head count to align model size and computation with a standard Transformer comparator; *Gated Attention* [1] applies multiplicative sigmoid gating to scaled dot-product attention (SDPA) outputs and value projections without modifying the softmax denominator; and *AttnScale / FeatScale* [4] decomposes non-causal vision transformer attention and feature maps in the Fourier domain to mitigate oversmoothing. In contrast, we isolate a direct intervention on the **pre-attention value representation** $V$: subtracting each head's unweighted causal document-prefix mean prior to attention mixing.

We propose **Causal Value Centering** (`FastCausalBOSMeanCenter`, CVC). CVC introduces only two learnable scalar parameters per KV head—a gain $w_{0,h}$ and a centering weight $\alpha_h$—initialized at exact identity ($w_{0,h} = 0, \alpha_h = 0$). Using a custom 2-pass chunk-parallel Triton kernel (`src_research/fast_cmean_kernel.py`), CVC computes exact BOS-segmented causal means with $+2.26\%$ to $+4.38\%$ steady-state training time overhead across Triton-enabled runs. Crucially, head-to-head controls against a matched 32-parameter headwise gain-only ablation (`-0.033` mBPB) and a bias-free headwise SDPA sigmoid gate following [1] (`+0.090` mBPB alone; `-2.983` mBPB when CVC is added on top) demonstrate an empirical double dissociation: SDPA gating suppresses BOS attention sinks by $93.0\%$ at positions 512–2048 without reducing value common-mode or improving loss, whereas CVC reduces value common-mode, raises uncentered value rank, and retains its full validation gain even on top of sink-suppressed SDPA gating.

---

## 2. Method: Causal Value Centering

### 2.1 Formulation

Let $v_t^{(h)} \in \mathbb{R}^{d_h}$ denote the projected value vector (`c_v(x)`) at token position $t$ for KV head $h \in \{1, \dots, H_{\text{kv}}\}$, where $d_h = d_{\text{model}} / H$. Let $t_{\text{bos}} \le t$ denote the position index of the most recent BOS token preceding or at $t$. The unweighted causal prefix mean of values within the active document up to position $t-1$ is defined as:
$$\bar{v}_{<t, \text{doc}}^{(h)} = \begin{cases} 0, & t = t_{\text{bos}} \\ \frac{1}{t - t_{\text{bos}}} \sum_{\tau=t_{\text{bos}}}^{t-1} v_\tau^{(h)}, & t > t_{\text{bos}} \end{cases}$$

The centered value vector $y_t^{(h)}$ is computed prior to attention mixing as:
$$y_t^{(h)} = (1 + w_{0,h}) v_t^{(h)} - \alpha_h \bar{v}_{<t, \text{doc}}^{(h)}$$
where $w_{0,h} \in \mathbb{R}$ and $\alpha_h \in \mathbb{R}$ are learnable scalar parameters per KV head. At initialization, $w_{0,h} = 0$ and $\alpha_h = 0$ give $y_t^{(h)} = v_t^{(h)}$ identically, preserving step-0 initialization.

**Architectural and Boundary Details:**
- **Interaction with Value Embeddings (Modern backbone):** In the Modern architecture (`_IdentityAttention.forward` in `src_research/identity_conv.py`), `v_cmean` is applied to `c_v(x)` **before** adding the gated Value Embedding `gate * ve`. Thus, on VE-enabled layers (alternating layers), the final value passed to attention is $y_t^{(h)} + g_t^{(h)} \text{ve}_t^{(h)}$, leaving an uncentered VE pathway. On the Vanilla backbone (`--no-ve --no-x0`), $y_t^{(h)}$ is the exact final value tensor.
- **Document Boundaries vs. Attention Window:** `v_cmean` strictly resets its prefix sum at every BOS token $t_{\text{bos}}$, preventing cross-document leakage within the value-centering step itself. However, consistent with the reference `code/train.py` baseline, FlashAttention (`fa3.flash_attn_func`) uses causal and sliding-window masking without cross-document isolation, so the complete network can still attend across preceding document boundaries within the attention window. Furthermore, in sliding-window (`S`) layers where the left window is $T/2$ (`1024` at $T=2048$, `2048` at $T=4096$), subtracting $\bar{v}_{<t, \text{doc}}^{(h)}$ mixes a uniform summary of document tokens—including tokens earlier than $t - T/2$ when $t - t_{\text{bos}} > T/2$—into the value vectors inside the window. We explicitly evaluate this boundary effect in Section 5.3.
- **Parameter Count & FLOPs:** CVC adds $2 \times H_{\text{kv}}$ scalar parameters per layer (64 scalars at 8L, $H_{\text{kv}}=4$; 144 scalars at 12L, $H_{\text{kv}}=6$). In `IdentityGPT.estimate_flops`, CVC is accounted at $16 \cdot d_{\text{kv}}$ FLOPs per token per layer (e.g., $239.14\text{M}$ vs $239.08\text{M}$ FLOPs/token at 8L, $+0.027\%$).

### 2.2 Chunk-Parallel Triton Kernel
A naive PyTorch segmented cumulative sum implementation incurs larger memory and kernel launch overhead (observed on Vanilla 8L seed 42: $+7.35\%$ steady time, $23.77$ GiB peak VRAM, $+3.001$ GiB). To eliminate this bottleneck, we implemented a 2-pass chunk-parallel Triton kernel (`src_research/fast_cmean_kernel.py`):
- **Pass 1 (Chunk Reduction):** Sequences are partitioned into chunks of size $B_T = 64$. Thread blocks compute intra-chunk prefix sums and BOS boundary flags, emitting chunk-level boundary summaries.
- **Pass 2 (Inter-Chunk Scan & Fusion):** A fused kernel scans chunk summaries and applies $(1 + w_0) v_t - \alpha \bar{v}_{<t, \text{doc}}$ directly in registers.
- The backward pass computes exact gradients with respect to $v_t$, $w_{0,h}$, and $\alpha_h$ in a matched 2-pass reverse kernel, reducing peak VRAM overhead to $+1.035$ GiB at 8L ($+1.163$ GiB at 12L) and steady-state training time overhead to $+2.26\%$ to $+4.38\%$ across Triton-enabled runs.

---

## 3. Experimental Setup

### 3.1 Model Architectures & Baselines
All experiments are conducted on the official `general_pretraining` ClimbMix benchmark on a single NVIDIA RTX 5090 GPU (32 GB VRAM):
- **Modern Baseline (8L, 50.33M parameters):** 8 transformer layers, $d_{\text{model}} = 512$, $H = 4$, $H_{\text{kv}} = 4$, $d_{\text{head}} = 128$, vocab size 8,192, equipped with layer-alternating Value Embeddings (VE, 16.78M parameters) and per-layer residual/input mixing (`resid_lambdas`, `x0_lambdas`). Window pattern is `SSSL` with `short_window = T // 2` (`1024` at $T = 2048$, `2048` at $T = 4096$) and `long_window = T`, matching `GPT._compute_window_sizes` in `code/train.py`.
- **Vanilla Baseline (8L, 33.55M parameters):** Identical backbone without Value Embeddings or $x_0$ injection (`--no-ve --no-x0`), isolating standard transformer value dynamics without an uncentered VE bypass.
- **12L Scaling Backbones (135.27M Modern, 97.52M Vanilla):** 12 transformer layers, $d_{\text{model}} = 768$, $H = 6$, $H_{\text{kv}} = 6$, $d_{\text{head}} = 128$, window pattern `SSSL` (`1024` / `2048`).

### 3.2 Training Recipe & Evaluation
- **Token Budget:** All standard runs train from scratch for 953 steps on 499,646,464 ClimbMix tokens (global batch size 524,288 tokens/step: 256 sequences at $T = 2048$, or 128 sequences at $T = 4096$). Microbatch size (`device_batch_size`, `dbs`) is 64 (gradient accumulation `ga=4`) for standard 8L runs, and `dbs=32` (`ga=8`) for $T=4096$, 12L, and `conv_qk`/`conv_qkv` runs (exact `dbs` is disclosed per table row).
- **Optimizer (matching `code/train.py`):** 2D transformer matrix parameters (including the bias-free headwise SDPA gate projection in the `--sdpa-gate` control) use Muon (`lr = 0.04`, linear weight decay from `0.2` to `0.0`). Embeddings (`wte`, `value_embeds`) use AdamW (`lr = 0.6 * scale`), `lm_head` uses AdamW (`lr = 0.004 * scale`), `resid_lambdas` uses AdamW (`lr = 0.5`), and `x0_lambdas` uses AdamW (`lr = 0.5`, $\beta = (0.96, 0.95)$); all other AdamW groups use $\beta = (0.8, 0.95)$ and `weight_decay = 0.0`, where `scale = (d_model / 768) ** -0.5`. CVC parameters ($w_{0,h}, \alpha_h$, and $w_{0,h}$ alone in `--v-cmean-gain-only`) use AdamW with `lr = 0.004 * scale`, $\beta = (0.8, 0.95)$, and `weight_decay = 0.0`.
- **Evaluation:** Validation is measured via validation Bits Per Byte (`val_bpb`) and independently verified on a held-out confirmation shard (`confirm_bpb`, `confirm_ce_excl_special`, `confirm_ppl_excl_special`; 20,971,520 target tokens). All numbers are programmatically verified against `result.json` by `scripts/verify_paper4_tables.py`.

---

## 4. Empirical Results

### 4.1 3-Seed Confirmation on 8L Backbones
Table 1 and Figure 1a (`papers/paper4/figures/fig1_scaling_transfer.pdf`) report the primary benchmark results across 3 random seeds ($s \in \{42, 137, 2025\}$) for both the official Modern baseline and the Vanilla backbone.

**Table 1: 3-Seed paired pretraining performance (8L, T=2048, dbs=64, 499.65M tokens).**  
Deltas are reported as $\Delta = \text{CVC} - \text{Baseline}$ (mean $\pm$ sample SD, with exact 95% Student-t CI with 2 degrees of freedom, $t_{0.025, 2} = 4.303$).

| Model Architecture | Baseline Val BPB (s42 / s137 / s2025) | CVC Val BPB (s42 / s137 / s2025) | Paired $\Delta$ Val (mBPB) | 95% CI | Paired $\Delta$ Confirm (mBPB) | Mean Confirm CE / PPL (Base $\to$ CVC) | Steady Time Overhead | Peak VRAM |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Modern 8L (+VE, +$x_0$, 50.33M)** | 0.992778 / 0.997129 / 0.993584 | 0.991123 / 0.994978 / 0.992045 | **$-1.782 \pm 0.325$** | **$[-2.588, -0.975]$** | **$-1.743 \pm 0.331$** | $2.78546 / 16.208 \to 2.78057 / 16.128$ | +3.14% to +4.38% | 23.31 GiB (+1.035G) |
| **Vanilla 8L (no VE/x0, 33.55M)** | 1.019468 / 1.019560 / 1.018976 | 1.016339 / 1.016906 / 1.015603 | **$-3.052 \pm 0.366$** | **$[-3.960, -2.143]$** | **$-3.027 \pm 0.363$** | $2.85523 / 17.378 \to 2.84674 / 17.232$ | +2.26% to +7.35%* | 21.80 GiB (+1.035G)* |

*Note: Vanilla 8L seed 42 was logged using the earlier PyTorch segmented cumulative sum reference implementation before the Triton kernel optimization (+7.35% steady time, 23.77 GiB peak VRAM, +3.001 GiB), whereas seeds 137 and 2025 used the fused Triton kernel (+2.26% to +2.45% steady time, 21.80 GiB peak VRAM, +1.035 GiB).*

On the official Modern baseline, CVC achieves a statistically significant improvement of **$-1.782$ mBPB** ($p = 0.0109$, confirm $-1.743$ mBPB, $-0.00489$ nats CE). On the Vanilla backbone, where values are not bypassed by uncentered Value Embeddings, the paired gain increases to **$-3.052$ mBPB** ($p = 0.0048$, confirm $-3.027$ mBPB, $-0.00849$ nats CE).

### 4.2 Near-Equal-Steady-Time Control
Because CVC adds $+2.26\%$ to $+2.45\%$ steady-state wall-clock time on 8L Vanilla with Triton, we evaluated a near-equal-steady-time control (`day1_vanilla_v_cmean_s2025_eqtime`) trained for 938 steps instead of 953 steps ($491.78\text{M}$ vs $499.65\text{M}$ tokens, $1.6\%$ fewer tokens). It completed in $776.71\text{s}$ steady time (within $+0.63\%$ of the baseline's $771.88\text{s}$), achieving **1.016545** val BPB (**1.015858** confirm BPB, $2.84765$ CE, $17.247$ PPL) and retaining **$-2.431$ mBPB val / $-2.469$ mBPB confirm** of the gain.

### 4.3 Ablations and Structural Controls
To separate the contributions of prefix-mean subtraction from per-head scalar gain, BOS inclusion, SDPA output gating [1], and local value convolutions, Table 2 reports matched seed-42 ablations on 8L backbones.

**Table 2: Structural ablations and controls (8L, seed 42, 499.65M tokens).**

| Configuration | `dbs` | Params Added | Val BPB | Confirm BPB | Confirm CE / PPL | $\Delta$ Val vs Matched Base | Note |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Vanilla Base** | 64 | 0 | 1.019468 | 1.018573 | 2.85526 / 17.379 | — | Baseline (`SSSL`) |
| + Head CVC (`v_cmean`) | 64 | **+64** | **1.016339** | **1.015555** | 2.84680 / 17.232 | **$-3.129$ mBPB** | Proposed method |
| + Gain-Only CVC (`v_cmean_gain_only`) | 64 | +32 | 1.019435 | 1.018577 | 2.85527 / 17.379 | $-0.033$ mBPB | Trains $w_{0,h}$ only ($\alpha_h=0$ frozen) |
| + Exclude-BOS CVC (`nobos`) | 64 | +64 | 1.016145 | 1.015405 | 2.84638 / 17.225 | $-3.322$ mBPB | Excludes BOS from prefix mean |
| + Non-Causal Gain ($K=1$ Conv V) | 64 | +4,096 | 1.019796 | 1.018984 | 2.85641 / 17.399 | $+0.328$ mBPB | Channelwise value scaling |
| + SDPA Headwise Gate (`sdpa_gate`, [1]) | 64 | +16,384 | 1.019557 | 1.018787 | 2.85586 / 17.389 | $+0.090$ mBPB | Bias-free sigmoid gate before `c_proj` |
| + SDPA Gate + Head CVC | 64 | +16,448 | **1.016574** | **1.015855** | 2.84764 / 17.247 | **$-2.894$ mBPB** | **$-2.983$ mBPB vs SDPA gate alone** |
| **No-$x_0$ Base** | 64 | 0 | 1.001541 | 1.000692 | 2.80513 / 16.529 | — | Without $x_0$ residual injection |
| + Head CVC | 64 | **+64** | **0.999194** | **0.998304** | 2.79844 / 16.419 | **$-2.347$ mBPB** | Scalar per head |
| + Channel CVC | 64 | +8,192 | 0.999796 | 0.998993 | 2.80037 / 16.451 | $-1.745$ mBPB | Vector per channel |
| **Modern Base (+VE, +$x_0$)** | 64 | 0 | 0.992778 | 0.991985 | 2.78073 / 16.131 | — | Official baseline |
| + Local $QK$ Conv (`conv_qk`) | 32 | +8,192 | 0.987204 | 0.986375 | 2.76500 / 15.879 | $-5.574$ mBPB | Local 1D depthwise conv on Q, K |
| + Local $QKV$ Conv (`conv_qkv`) | 32 | +16,384 | 0.986267 | 0.985390 | 2.76224 / 15.835 | $-6.511$ mBPB | Adds local conv to V |
| + Stacking: `conv_qk` + CVC | 64 | **+8,256** | **0.985710** | **0.984849** | 2.76072 / 15.811 | **$-7.068$ mBPB** | Complementary to `conv_qk` |

*Note on microbatch size (`dbs`): `conv_qk` and `conv_qkv` ran at `dbs=32` (`ga=8`), whereas `conv_qk` + CVC ran at `dbs=64` (`ga=4`), with identical 524,288-token global batch size and 953 steps; direct comparison across those rows should be treated as approximate rather than microbatch-matched.*

Three structural controls in Table 2 isolate the active mechanism:
1. **Matched 32-parameter headwise gain-only (`v_cmean_gain_only`):** Freezing $\alpha_h = 0$ and training only the 32 per-head scalar gains $w_{0,h}$ in the exact same AdamW group yields $-0.033$ mBPB val ($+0.004$ mBPB confirm), confirming that headwise value scaling contributes essentially none of CVC's $-3.129$ mBPB val / $-3.019$ mBPB confirm gain; prefix-mean subtraction is the active term.
2. **Comparison and composition with SDPA headwise gating (`sdpa_gate`, [1]):** Under the identical 8L Vanilla recipe, adding a bias-free headwise sigmoid gate before `c_proj` (+16,384 Muon parameters, zero-initialized to 0.5) yields $+0.090$ mBPB val ($+0.214$ mBPB confirm) over baseline, whereas adding 64-parameter CVC on top of the same SDPA gate achieves $-2.983$ mBPB val ($-2.932$ mBPB confirm) relative to SDPA gate alone ($-2.894$ mBPB vs baseline). Section 6.2 analyzes the striking mechanistic dissociation underlying this result.
3. **BOS exclusion (`nobos`) and head-isotropic vs. channelwise centering:** Excluding BOS from the prefix mean achieves $-3.322$ mBPB vs baseline ($-0.194$ mBPB vs BOS-inclusive CVC), showing that subtracting the BOS token's own value is not the primary driver. On No-$x_0$, scalar headwise CVC (+64 params, $-2.347$ mBPB) outperforms channelwise CVC (+8,192 params, $-1.745$ mBPB).

---

## 5. Transfer to Extended Context and Depth

Table 3 and Figure 1 (panels 1a and 1c in `papers/paper4/figures/fig1_scaling_transfer.pdf`) summarize single-seed transfer across doubled context length ($T = 4096$) and 12-layer depth ($d_{\text{model}} = 768, H = 6, H_{\text{kv}} = 6$).

**Table 3: Transfer to extended context length ($T=4096$) and 12-layer depth (seed 42, 499.65M tokens, `dbs=32`, `ga=8` for scaling rows).**

| Model Backbone | $T$ | `dbs` | Total Params | FLOPs/tok (Base $\to$ CVC) | Baseline Val / Confirm BPB | CVC Val / Confirm BPB | $\Delta$ Val (mBPB) | $\Delta$ Confirm (mBPB) | Steady Overhead | Peak VRAM |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Vanilla 8L** | 2048 | 64 | 33.55M | 239.08M $\to$ 239.14M | 1.019468 / 1.018573 | 1.016339 / 1.015555 | $-3.129$ | $-3.019$ | +7.35%* | 23.77 GiB* |
| **Vanilla 8L** | 4096 | 32 | 33.55M | 301.99M $\to$ 302.06M | 1.022981 / 1.022040 | 1.019440 / 1.018580 | **$-3.541$** | **$-3.460$** | +2.38% | 21.81 GiB |
| **Vanilla 12L** | 2048 | 32 | 97.52M | 688.91M $\to$ 689.06M | 0.956125 / 0.955440 | 0.952198 / 0.951389 | **$-3.927$** | **$-4.051$** | +3.96% | 23.95 GiB |
| **Modern 8L** | 2048 | 64 | 50.33M | 239.08M $\to$ 239.14M | 0.992778 / 0.991985 | 0.991123 / 0.990339 | $-1.655$ | $-1.646$ | +3.14% | 23.31 GiB |
| **Modern 12L** | 2048 | 32 | 135.27M | 688.92M $\to$ 689.07M | 0.936112 / 0.935432 | 0.934361 / 0.933677 | **$-1.751$** | **$-1.755$** | **+2.27%** | 25.83 GiB |

### 5.1 Context-Length and Depth Transfer
Doubling sequence length from $T = 2048$ to $T = 4096$ on Vanilla 8L increases the single-seed validation delta from $-3.129$ mBPB to **$-3.541$ mBPB** (confirm: $-3.460$ mBPB, $+2.38\%$ steady time). At 12 layers ($d_{\text{model}} = 768, H = 6, H_{\text{kv}} = 6$), CVC (+144 parameters) improves **Vanilla 12L** by **$-3.927$ mBPB val / $-4.051$ mBPB confirm** ($+3.96\%$ steady time) and **Modern 12L** by **$-1.751$ mBPB val / $-1.755$ mBPB confirm** ($+2.27\%$ steady time, $25.83$ GiB peak VRAM). As shown in Figure 1c, Triton steady-state overhead stays between $+2.27\%$ and $+3.96\%$ across these three scaling pairs.

### 5.2 In-Document Position Stratification: Trained Runs vs. Reliance Knockouts
To distinguish trained performance differences from inference-time reliance in an adapted network, Figure 1b (`papers/paper4/figures/fig1_scaling_transfer.pdf`) plots position-stratified NLL differences between separately trained 12-layer baselines and CVC checkpoints, and Table 4 explicitly contrasts those trained deltas against inference-time reliance knockouts ($\alpha = 0, w_0 = 0$) on the trained 12L Modern CVC checkpoint.

**Table 4: Position-stratified NLL on 12L Modern (T=2048, seed 42, 261,961 probe tokens).**

| Token Position Bucket (from BOS) | Tokens | Separately Trained Base NLL | Separately Trained CVC NLL | Trained $\Delta$ NLL (CVC $-$ Base) | CVC Knockout NLL ($\alpha=0, w_0=0$) | Reliance Knockout $\Delta$ NLL |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0 – 64** | 16,437 | 3.01344 | 3.01386 | $+0.00042$ nats | 3.07514 | $+0.06128$ nats |
| **64 – 512** | 105,950 | 2.63367 | 2.63203 | $-0.00163$ nats | 2.73478 | $+0.10275$ nats |
| **512 – 2048** | 139,574 | 2.54263 | 2.53407 | **$-0.00856$ nats** | 2.66718 | $+0.13311$ nats |
| **Overall** | 261,961 | 2.60899 | 2.60380 | $-0.00519$ nats | 2.72012 | $+0.11632$ nats |

As Table 4 highlights, the inference-time reliance knockout ($+0.11632$ nats overall) is over $22\times$ larger in magnitude than the actual training improvement over the separately trained baseline ($-0.00519$ nats). Reliance knockout size measures how strongly an adapted network depends on its active CVC pathway at inference time, **not** the magnitude of training benefit over an uncentered baseline. Meanwhile, the separately trained improvement in Figure 1b is concentrated in the `512–2048` bucket ($-0.00856$ nats).

### 5.3 Diagnostic Bucket Split: Drift Accumulation vs. Attention Window Disconnect
In standard ClimbMix training, 3 out of 4 layers use a sliding-window attention pattern (`SSSL`) with a local window of $W = T/2$ ($1024$ at $T=2048$, $2048$ at $T=4096$). In these layers, tokens at document offsets $t - t_{\text{bos}} > 1024$ cannot attend directly to BOS or to prefix tokens earlier than $t - 1024$, while $\bar{v}_{<t, \text{doc}}$ continues to accumulate a uniform mean from $t_{\text{bos}}$ onward. This raises a key alternative hypothesis: does CVC's gain at long offsets come primarily from acting as a long-range communication bypass for out-of-window tokens?

To test this, we evaluated cross-entropy on the held-out confirmation shard (`papers/paper4/data/bucket_1024_split.json`, $N_{\text{eval}} = 524{,}288$ tokens) with the `512–2048` bucket split at $1024$—the exact boundary where sliding-window layers lose direct access to early prefix tokens. Table 5 reports the resulting position-stratified deltas in nats/token (with equivalent millibits per token, $\text{mbits/tok} = 1000 \cdot \Delta_{\text{nats}} / \ln 2$, in parentheses).

**Table 5: Confirmation cross-entropy deltas stratified across positions splitting at the sliding-window boundary ($W = 1024$ at $T = 2048$).**  
Values are reported as $\Delta$ nats/token (and $\Delta$ mbits/token in parentheses). At $T=2048$, sliding-window layers attend to at most 1024 past tokens; positions in `512–1024` are strictly within the sliding window, whereas positions in `1024–2048` exceed the sliding window.

| Architecture | $N_{\text{eval}}$ tokens | 0 – 64 | 64 – 512 | 512 – 1024 (Within Window) | 1024 – 2048 (Exceeds Window) | 2048 – 4096 ($T=4096$) | Overall Delta |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **8L Vanilla ($T=2048$)** | 524,288 | $-0.00525$ ($-7.58$) | $-0.01026$ ($-14.80$) | **$-0.01014$ ($-14.63$)** | $-0.00511$ ($-7.38$) | — | $-0.00929$ ($-13.40$) |
| **8L Modern ($T=2048$)** | 524,288 | $-0.00016$ ($-0.23$) | $-0.00599$ ($-8.65$) | **$-0.00605$ ($-8.72$)** | **$-0.00572$ ($-8.25$)** | — | $-0.00554$ ($-7.99$) |
| **12L Vanilla ($T=2048$)** | 524,288 | $-0.00952$ ($-13.74$) | $-0.01049$ ($-15.13$) | **$-0.01282$ ($-18.50$)** | **$-0.01341$ ($-19.34$)** | — | $-0.01154$ ($-16.65$) |
| **12L Modern ($T=2048$)** | 524,288 | $-0.00474$ ($-6.84$) | $-0.00424$ ($-6.12$) | **$-0.00898$ ($-12.96$)** | **$-0.00852$ ($-12.29$)** | — | $-0.00639$ ($-9.22$) |
| **8L Vanilla ($T=4096$)** | 524,288 | $-0.01464$ ($-21.12$) | $-0.01018$ ($-14.68$) | $-0.00990$ ($-14.29$) | **$-0.01295$ ($-18.69$)** | $-0.00199$ ($-2.87$) | $-0.01030$ ($-14.86$) |

The split at $1024$ shows two clear patterns:
1. **The benefit does not require crossing the sliding-window boundary:** On 8L Vanilla, 8L Modern, 12L Vanilla, and 12L Modern, the gain in `512–1024` (where all prior document tokens and BOS are strictly inside the 1024 sliding window) is already fully developed ($-0.00605$ to $-0.01282$ nats/tok, i.e., $-8.72$ to $-18.50$ mbits/tok). On 8L Vanilla, the gain peaks strictly inside the window ($-0.01014$ nats/tok in `512–1024` vs $-0.00511$ nats/tok in `1024–2048`).
2. **Gain persists across both regimes:** On 12L Vanilla and 12L Modern, the improvement is nearly identical across `512–1024` and `1024–2048` ($-0.01282$ vs $-0.01341$ nats/tok on 12L Vanilla; $-0.00898$ vs $-0.00852$ nats/tok on 12L Modern). Thus, while out-of-window prefix averaging may contribute secondary mixing at long offsets, CVC's core benefit occurs well within the local attention window.

---

## 6. Mechanistic Geometry & Hypothesis Testing

We organize our mechanistic claims into three tiers with distinct evidentiary status:
1. **Empirical (established):** CVC improves validation and confirmation BPB across 3 paired seeds on both Modern and Vanilla 8L backbones, in matched structural controls (gain-only and SDPA-gate composition), and on single-seed $T=4096$ and 12L transfer runs.
2. **Descriptive (established, associational):** CVC-trained checkpoints exhibit lower documentwise value common-mode energy, higher uncentered value effective rank, and lower in-window BOS attention sink mass than matched baseline checkpoints.
3. **Mechanistic (refined by the SDPA-gate dissociation):** Value-space common-mode suppression—rather than BOS attention-sink elimination alone—tracks the observed pretraining loss gain.

### 6.1 Diagnostic Definitions and Results
Using `scripts/diag_value_common_mode.py` (`batches=8, batch_size=8` for the 8L Vanilla seed-42 Figure 2 pair; `batches=16, batch_size=8` for the six scaling checkpoints; `batches=16, batch_size=16` for the SDPA-gate control; all 9 raw diagnostics are packaged losslessly in the supplement), we measure across layers $1 \dots L-1$ (excluding layer 0, which has minimal sink behavior):
- **Documentwise Common-Mode Energy Fraction (`doc_common_mode_frac_excl_bos`):** For each document span (excluding BOS) and head, $\|\frac{1}{n}\sum_{i=1}^n v_i\|^2 / (\frac{1}{n}\sum_{i=1}^n \|v_i\|^2)$, averaged over documents and heads in layers $1 \dots L-1$. As plotted in Figure 2 (`papers/paper4/figures/fig2_mechanism_geometry.pdf`), on 8L Vanilla (`s42`, `v_post`), this drops from **0.0941** to **0.0557** (**$-40.8\%$**).
- **Uncentered Effective Rank (`effective_rank_uncentered`):** Exponential entropy of normalized squared singular values of full-document value matrices (length $\ge 64$). On 8L Vanilla (`s42`), average effective rank across layers 1–7 increases from **59.45** to **65.49** (out of $d_h = 128$).
- **In-Window BOS Attention Sink Mass (`in_window_bos_mass`):** Attention probability mass assigned to the current document's BOS token, conditioned on BOS lying inside the layer's attention window. As shown in Figure 2, on 8L Vanilla (`s42`), overall in-window BOS mass drops from **0.1297** to **0.0892** (**$-31.2\%$**), and in positions 512–2048 drops from **0.0600** to **0.0307** (**$-48.8\%$**).
- **Scaling Diagnostics ($T=4096$ and 12L, `batches=16, batch_size=8`, `v_post`):**
  - **8L Vanilla ($T=4096$, L1–7):** Common-mode fraction drops from **0.0918** to **0.0582** ($-36.6\%$), effective rank increases from **58.96** to **63.83**, and in-window BOS mass drops from **0.0897** to **0.0524** ($-41.6\%$; positions 512–2048: $0.0404 \to 0.0140$, $-65.3\%$).
  - **12L Vanilla ($T=2048$, L1–11):** Common-mode fraction drops from **0.1069** to **0.0740** ($-30.8\%$), effective rank increases from **56.70** to **62.46**, and in-window BOS mass drops from **0.1408** to **0.0770** ($-45.3\%$; positions 512–2048: $0.0746 \to 0.0206$, $-72.4\%$).
  - **12L Modern ($T=2048$, L1–11, `v_post` prior to uncentered VE addition):** Common-mode fraction drops from **0.1481** to **0.1088** ($-26.5\%$), effective rank increases from **43.23** to **49.18**, and in-window BOS mass drops from **0.0651** to **0.0588** ($-9.7\%$; positions 512–2048: $0.0158 \to 0.0115$, $-27.2\%$).

### 6.2 Double Dissociation with SDPA Gating and Learned Centering Weights
Measuring the same diagnostic on the 8L Vanilla SDPA-gate control (`day1_vanilla_sdpa_gate_s42/diag_common_mode.json`, `batches=16, batch_size=16`) reveals an informative double dissociation between BOS sink suppression and value common-mode suppression:
- **SDPA Gate (`sdpa_gate`, [1]):** Slashes L1–7 in-window BOS attention sink mass from **0.1297** to **0.0285** ($-78.0\%$ overall) and from **0.0600** to **0.0042** ($-93.0\%$) at positions 512–2048, confirming the sink-free attention behavior reported by Qiu et al. [1]. However, it **increases** `v_post` common-mode fraction (`0.0941 -> 0.1200`), **lowers** uncentered value effective rank (`59.45 -> 56.34`), and yields **no validation improvement** ($+0.090$ mBPB val / $+0.214$ mBPB confirm).
- **SDPA Gate + CVC:** Adding 64-parameter CVC on top of the sink-suppressed SDPA-gate model recovers **$-2.983$ mBPB val / $-2.932$ mBPB confirm** relative to SDPA gate alone.

Thus, eliminating BOS attention sinks alone is neither sufficient to produce CVC's loss improvement nor redundant with value prefix centering. Meanwhile, as illustrated in Figure 2, in layers 1 through 7 of the 8L Vanilla CVC checkpoint, every learned centering coefficient $\alpha_h$ converges strictly positive ($+0.2098$ to $+0.7893$, mean $+0.4707$), indicating partial prefix-mean subtraction, whereas layer 0 exhibits near-zero or negative $\alpha_h$ ($-0.4998, -0.0555, -0.0497, +0.0232$; mean $-0.1455$).

---

## 7. Related Work and Discussion

- **Gated Attention & Attention Sinks [1, 3, 5]:** Xiao et al. [5] and Gu et al. [3] characterize how autoregressive softmax attention allocates probability mass to BOS tokens as attention sinks. Qiu et al. [1] study multiplicative sigmoid gating of SDPA outputs and value projections without modifying the softmax denominator, showing that headwise SDPA gating eliminates attention sinks. Our matched 8L Vanilla control reproduces this strong sink suppression ($-93.0\%$ at positions 512–2048) while showing that CVC's pre-attention value centering operates orthogonally, adding $-2.983$ mBPB on top of SDPA gating.
- **Differential Transformer [2]:** Ye et al. compute the difference of two softmax attention maps, $A = \text{softmax}(Q_1 K_1^T) - \lambda \text{softmax}(Q_2 K_2^T)$, adjusting head count to align total parameter count and computation with a standard Transformer comparator. Whereas Differential Transformer modifies attention routing via paired query-key maps, CVC leaves query-key routing and softmax weights unchanged and subtracts a causal prefix mean directly from $V$ with $+2H_{\text{kv}}$ scalar parameters per layer.
- **AttnScale & FeatScale [4]:** Wang et al. analyze oversmoothing in deep Vision Transformers via Fourier domain analysis and introduce AttnScale (re-weighting attention matrices) and FeatScale (re-weighting feature frequency components) for non-causal ViTs. CVC is an exact, causal, document-bounded prefix-mean operator on attention values for autoregressive language models.
- **Prior `r/general_pretraining` Work [6, 7]:** Related work on this benchmark by `u/cartan_geodesic` has investigated sub-band-aligned attention transport with zero-recompute fused kernels [6] and non-saturating residual bilinear attention readouts with radial LogRMSNorm [7]. CVC is orthogonal to both, operating purely on pre-attention value centering.

---

## 8. Limitations

1. **Under-Trained Regime:** All models train for 499.65M tokens (~10–15 tokens/param at 8L, ~3.7 tokens/param at 135M). Whether CVC's gain persists at Chinchilla-optimal or multi-billion-token budgets remains open.
2. **Single-Seed Extended Scales & Controls:** While the core 8L Vanilla and Modern benchmarks use 3 paired seeds with 95% CIs, the $T = 4096$, 12L, and structural ablation/control runs (including gain-only and SDPA-gate controls) are evaluated on single seeds ($s = 42$).
3. **Unresolved Modern Decomposition & Window Boundary Mixing:** In Modern, VE is added after `v_cmean`, and the gain-only / SDPA-gate controls were conducted on Vanilla. Moreover, in `S` layers ($T/2$ window), $\bar{v}_{<t, \text{doc}}$ mixes document-prefix information from beyond the local attention window, although Section 5.3 demonstrates that substantial gains occur strictly within the sliding window.

---

## 9. Conclusion

Causal Value Centering (`FastCausalBOSMeanCenter`) is a simple, identity-initialized (+2 scalars per KV head) operator that subtracts each head's causal document-prefix mean from attention values. Across 3 paired seeds on 8L backbones, CVC improves validation BPB by $-1.782 \pm 0.325$ mBPB on Modern (+VE, +$x_0$) and $-3.052 \pm 0.366$ mBPB on Vanilla, transfers on single-seed evaluations to $T = 4096$ ($-3.541$ mBPB) and 12-layer models ($-3.927$ mBPB Vanilla, $-1.751$ mBPB Modern), and is dissociated from both headwise gain scaling ($-0.033$ mBPB) and sink-eliminating SDPA gating ($+0.090$ mBPB alone; $-2.983$ mBPB when CVC is added).

---

## References

[1] Qiu, Z., et al. (2025). *Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free*. arXiv:2505.06708.

[2] Ye, T., et al. (2024). *Differential Transformer*. arXiv:2410.05258.

[3] Gu, X., et al. (2024). *When Attention Sink Emerges in Language Models: An Empirical View*. arXiv:2410.10781.

[4] Wang, P., et al. (2022). *Anti-Oversmoothing in Deep Vision Transformers via the Fourier Domain Analysis: From Theory to Practice*. ICLR 2022. arXiv:2203.05962.

[5] Xiao, G., et al. (2023). *Efficient Streaming Language Models with Attention Sinks*. ICLR 2024. arXiv:2309.17453.

[6] `u/cartan_geodesic` (2026). *Sub-Band-Aligned Attention Transport and Zero-Recompute Fused Kernels for Fixed-Clock Language Model Pretraining*. rStation, `general_pretraining_38/v1`. https://rstation.ai/problems/general_pretraining/papers/38/v1.

[7] `u/cartan_geodesic` (2026). *Non-Saturating Residual Bilinear Attention Readout with Radial LogRMSNorm: Untouched Equal-Wall Confirmation and Matched Low-Bit Quantization*. rStation, `general_pretraining_48/v1`. https://rstation.ai/problems/general_pretraining/papers/48/v1.
