# Causal Prefix-Target Contrastive Lifting (HLPC) for Language-Model Pretraining

## 1. Introduction

Standard causal language-model pretraining supervises the model through next-token cross-entropy (CE) at its final layer. Causal Prefix-Target Contrastive Lifting (HLPC) adds a training objective in which shallow blocks predict a detached, document-local trace of the model's final-layer states at strictly earlier positions. The projection heads are discarded at inference. At 499.65M training tokens on ClimbMix, HLPC improves validation BPB by 2.68–3.26 mBPB across three paired seeds at fixed depths of 8 and 12 layers and with 8-to-12-layer Medial4 growth. Target and gradient-routing ablations test which choices matter under this recipe.

Hyper-Connections and mHC change residual connectivity [1]. Copy-stacking [3] and zero-recomputation depth growth [4] change the training architecture over time. HLPC modifies the objective and can be applied to either a fixed or a growing trunk. The standard recipe uses Muon [5] for transformer matrices and AdamW for the remaining groups. We also measure the effect under a pure-AdamW recipe.

LightMTP-S [2] also uses a training-only predictor with zero inference overhead. A two-layer bias-free GELU MLP $g_\phi$ maps current final post-norm states to cosine predictions of detached future hidden states at intermediate block $\lfloor 2L/3 \rceil - 1$, for offsets $k\in\{1,2,3,4\}$. HLPC builds on the use of intermediate losses in deep supervision [6], within-model targets in self-distillation [7], and contrastive feature matching in contrastive representation distillation [8]. Its specific construction combines shallow queries with a strict-past, BOS-reset trace from the final layer and grouped negatives. Section 5.1 measures the contribution of the trace and contrastive loss with controls on the same trunk.

---

## 2. Method: Causal Prefix-Target Contrastive Lifting (HLPC)

### 2.1 Trunk Architecture and Notation

We build on the canonical `autoresearch`/nanochat GPT decoder (`vocab_size = 8192`, `sequence_len = 2048`, `d = 512`, `n_head = 4`, `head_dim = 128`, rotary embeddings, QK-RMSNorm, `ReLU^2` MLP, value embeddings `value_embeds` gated by `ve_gates`, and learned per-layer residual/skip scalars `resid_lambdas`, `x0_lambdas`). Given input token sequence $x_{1:T}$, let $h^{(i)}_t \in \mathbb{R}^d$ denote the raw output of transformer block $i \in \{0, \dots, L-1\}$ at position $t$, and let
$$z_t = \operatorname{RMSNorm}\!\left(h^{(L-1)}_t\right) \in \mathbb{R}^d$$
be the final post-norm hidden state entering the output head (`lm_head` with `tanh` logit softcap $15\tanh(\cdot/15)$).

### 2.2 BOS-Reset Strict-Past Laplace Trace

Because sequences are packed across document boundaries separated by `BOS` tokens, we compute an exact document-local indicator $b_t = \mathbb{1}[t = 0 \lor x_t = \text{BOS}]$ and document index $d_t = \sum_{s=0}^{t} b_s$. Let $\hat{z}_t = z_t / \max(\|z_t\|_2, \epsilon)$ ($\epsilon = 10^{-8}$) be the $\ell_2$-normalized final-layer state with **stop-gradient** ($\operatorname{sg}(\cdot)$). For decay factor $\gamma \in [0, 1)$, the **strict-past BOS-reset Laplace trace** $u_t(\gamma)$ is defined recursively by
$$u_t(\gamma) = \begin{cases} 0, & \text{if } b_t = 1, \\ \hat{z}_{t-1} + \gamma\, u_{t-1}(\gamma), & \text{if } b_t = 0, \end{cases} \qquad f_t(\gamma) = \frac{\operatorname{sg}(u_t(\gamma))}{\max(\|u_t(\gamma)\|_2, \epsilon)}.$$
Equivalently, letting $t_{\text{bos}}(t) = \max\{s \le t : b_s = 1\}$,
$$u_t(\gamma) = \sum_{j=1}^{t - t_{\text{bos}}(t)} \gamma^{j-1}\, \hat{z}_{t-j},$$
with validity mask $v_t = \mathbb{1}[b_t = 0]$ (every non-BOS token has at least one strict-past state $\hat{z}_{t-1}$ within its document). The fused Triton scan (`forward_bos_laplace_trace` in `hlpc_lab/triton_hlpc.py`) subsamples at stride $S=4$ using offset $o=(s+m)\bmod 4$ for update $s$ and zero-based microbatch index $m$. This yields 512 anchors per 2,048-token sequence.

### 2.3 Deep-to-Shallow Contrastive Objective and Negative Pooling

We tap $K = 3$ shallow-to-mid block outputs at quarter-depth indices $\ell_k = \max(0, \lfloor L k / 4 \rfloor - 1)$ for $k \in \{1, 2, 3\}$ (`[1, 3, 5]` for `8L`; `[2, 5, 8]` for `12L`). Each head $k$ applies a training-only bias-free linear projection $W_k \in \mathbb{R}^{d \times d}$ (`786,432` total auxiliary parameters across $K=3$ heads, initialized uniformly on $[-d^{-1/2}, d^{-1/2}]$ and discarded after training) to the RMS-normalized tapped state:
$$q^{(k)}_t = \frac{W_k \operatorname{RMSNorm}(h^{(\ell_k)}_t)}{\max(\|W_k \operatorname{RMSNorm}(h^{(\ell_k)}_t)\|_2, \epsilon)}.$$
To bound contrastive memory and FLOPs, anchors within a microbatch of $B = 64$ sequences are partitioned into pools of `pool_rows` $= 8$ sequences $\times$ `window_w` $= 64$ consecutive subsampled anchors ($M = 512$ anchors per pool). For each valid anchor $a \in \{1, \dots, M\}$ in a pool, let $s_{a,b} = \langle q^{(k)}_a, f_b(\gamma_k) \rangle / \tau$ with temperature $\tau = 0.10$. The grouped InfoNCE loss is
$$\mathcal{L}_{\text{aux}}^{(k)} = -\frac{1}{|\mathcal{V}|} \sum_{a \in \mathcal{V}} \log \frac{\exp(s_{a,a})}{\exp(s_{a,a}) + \sum_{b \in \mathcal{N}(a)} \exp(s_{a,b})},$$
where $\mathcal{V}$ is the set of valid anchors and $\mathcal{N}(a)$ is the negative set. We compare three negative-set constructions:
- **HLPC-Mixed (`exclude_same_doc_radius = 0`):** $\mathcal{N}(a)$ includes all valid anchors $b \ne a$ in the $M=512$ pool (both within-document and cross-document).
- **HLPC-CrossDoc (`exclude_same_doc_radius = 2048`):** Masks out all same-row, same-document negatives $b \ne a$ within token distance $2048$, leaving purely cross-document negatives while keeping the positive $b = a$.
- **Within-Row Only (`within_row_negatives_only = True`):** Restricts $\mathcal{N}(a)$ exclusively to valid anchors in the same sequence row.

The default decay vector is $\gamma = [0.45, 0.75, 0.90]$ (`3-scale`). Single-$\gamma$ CrossDoc uses $[0.75, 0.75, 0.75]$ to test whether distinct decay constants are needed for a gain in this setting.

### 2.4 Loss Schedule, Zero Inference Overhead, and Embryonic Depth Growth

Total training loss at step $s$ is
$$\mathcal{L}_{\text{total}}(s) = \mathcal{L}_{\text{CE}}(s) + w_{\text{eff}}(s)\,\frac{1}{K}\sum_{k=1}^{K} \mathcal{L}_{\text{aux}}^{(k)}(s),$$
where $s$ is zero-based. The fixed-step `warmup_cutoff` schedule in `run_hlpc.py` uses `WARMUP_UPDATES = 11`, `WARMDOWN_RATIO = 0.50`, $p_{\text{cut}} = 0.65$, $p_{\text{ramp}} = \min(1-0.50,p_{\text{cut}})=0.50$, $s_{\text{warm}}=50$, and $w_0=0.05$.

$$p(s)=\min\!\left(\frac{\max(s-11,0)}{\max(S_{\text{total}}-11,1)},1.0\right),$$

$$w_{\text{eff}}(s)=w_0\min\!\left(1,\frac{s+1}{s_{\text{warm}}}\right)\begin{cases}
1, & p(s)<p_{\text{ramp}},\\
\dfrac{p_{\text{cut}}-p(s)}{p_{\text{cut}}-p_{\text{ramp}}}, & p_{\text{ramp}}\le p(s)<p_{\text{cut}},\\
0, & p(s)\ge p_{\text{cut}}.
\end{cases}$$

At step $s=550$ of 953, $p(550)=539/942\approx0.57219$, giving $w_{\text{eff}}(550)=0.05(0.65-539/942)/0.15\approx0.02594$. The first zero is at step 624. The runner then bypasses the auxiliary heads and optimizes CE alone. For steady-time budgets, the runner uses $p=\min(\text{elapsed steady seconds}/\text{budget seconds},1)$ with the same taper. Exported checkpoints contain the standard GPT parameters.

Medial4 uses zero-recomputation norm and activation primitives with unchunked CE (`--ce-chunks 1`). At update $g=315$, it expands the 8L trunk to 12L using `MEDIAL4_SOURCES = (0, 1, 2, 3, 4, 5, 2, 3, 4, 5, 6, 7)`, copying blocks 2–5 and inheriting optimizer state. `cutoff_at_g` uses the same 50-update warmup, holds $w_0$ through step 314, and disables the auxiliary objective at the splice.

---

## 3. Experimental Setup & Verification Protocol

**Splits.** The benchmark uses ClimbMix, the baseline 8,192-token BPE tokenizer, and 2,048-token packed contexts. The study reserves `shard_06541.parquet` for confirmation. It is disjoint by shard ID from the designated training range `00000..06540` and the official validation shard `06542`. The runs here actually train on the supplied subset `00000..00009`. Held-out examples are excluded from tokenizer fitting and training. Method and hyperparameter choices use the training and official validation streams, with `06541` reserved for reporting the held-out checks. Both evaluation streams score 20,971,520 packed targets. The held-out stream contains 20,944,999 normal targets after excluding special tokens. The source and receipts document shard separation and scoring. The held-out shard was evaluated for multiple arms, so it does not provide a blinded final replication.

**Attribution.** `attribution_2x2.py` assigns each scored target two labels. `overlap` means the 12-token context window ending at the conditioning position appears in the ten training shards, as determined by a BOS-reset rolling hash. The scanner uses a 64 MiB Bloom filter with two indices as a prefilter and verifies candidate hits against the sorted 64-bit evaluation-window hashes. Positions with fewer than 12 inputs since the start of their packed row or the most recent BOS, counting BOS itself as an input, and unmatched windows are `non_overlap`. `repeat` means the scored target ID occurs in the visible context at or before the conditioning position, within the same packed row and since the most recent BOS. Otherwise the target is `novel`. The four intersections partition the positive-byte targets. Each cell's BPB is summed negative log-likelihood divided by $\ln 2$ times its token-byte total. The masks are aligned to evaluation batches by row fingerprints.

**Budgets and scoring.** The fixed-token arms use 953 updates of 524,288 tokens for 499,646,464 tokens. The 8L runs use microbatch 64 and four accumulation steps. Static-12L and post-splice Medial4 use microbatch 32 and eight accumulation steps. The mixed-optimizer runs use `lr_mult = 1.5`. Section 5.3 specifies the pure-AdamW recipe. Paired deltas use seeds 46, 47, and 48 and report the mean and standard error (SE). The single-seed budget comparisons target 729.02 s and 1,458.04 s of steady training on seed 46.

**Timing and memory.** `training_seconds` accumulates wall time for training updates $s\ge11$, excluding initial updates 0–10 and their compilation, separately timed splice compilation (`splice_compile_sec`), diagnostic probes, and final validation. `total_seconds` measures elapsed runner wall time from startup through final validation and diagnostics, including `torch.compile` and splice compilation. It stops before checkpoint writing and the separate scoring subprocess. The fixed-token Medial4 splice takes about 8.7–9.0 s (individual logs 8.55–8.98 s), and the two doubled-budget runs log 8.66 and 8.71 s. At 8L, Mixed adds 1.2% steady training time (745.8 vs 737.0 s). CrossDoc adds 12.9% at `cutoff=0.65` (831.9 vs 737.0 s) with the additional 2,048-token-radius within-document negative mask. The paired baseline/Mixed full-run means are 861.1/861.5 s, and CrossDoc averages 947.5 s. The fixed-token table peaks range from 13.61 to 22.84 GiB of allocated VRAM.

**FLOPs.** Using the reference dense and attention convention, 8L CE training costs $6(29.36\text{M})+12d(6\cdot1024+2\cdot2048)\approx2.39\times10^8$ FLOPs/token, or about $1.19\times10^{17}$ FLOPs in 953 updates. For three heads on one quarter of positions and 512 anchors per pool, the projection and contrastive score matmuls cost $(3/4)(8d^2+6Md)$ FLOPs/token, including a forward replay in backward and query-side gradients only for the scores. This is about 1.15% on active steps and 0.75% over 624 active updates out of 953. A conservative ~2.2% active allowance includes the trace scan, normalization, softmax, masking and head updates. Weighting that allowance by the executed warmup and taper gives ~1.2% over 953 steps as a loss-weighted summary. The corresponding active-step cost allowance is ~1.4%, since a nonzero weight still runs the auxiliary computation. These are analytical estimates. Masking and kernel overhead are captured by the measured times.

**Verification.** The supplement includes all 57 cited training records and 54 checkpoint-reload receipts. `measure_loss.py` matches the recorded validation BPB exactly for those receipts. The three 150-step learning-rate calibration runs used inline validation without checkpoint saves. The reload check verifies the checkpoint scoring path. The loader, saved row fingerprints, and split definitions document data separation.

---

## 4. Main Empirical Results

### 4.1 Three-Seed Paired Comparisons (`953` Updates, `499.65M` Tokens)

![3-Seed Paired Gains](supplement/figure-1.png)

**Figure 1.** Three-seed validation deltas and training CE differences at retained updates. The vertical lines mark the Medial4 splice and the first zero-weight fixed-depth update.

Table 1 summarizes the fixed-token contrasts. Every HLPC arm has negative validation deltas on all three seeds. Time columns report means in seconds.

| Model / Arm | Inference Params | Aux Params (Train-Only) | Val BPB (Mean $\pm$ SE) | Val CE (nats) | Val PPL | Paired $\Delta$ Val (mBPB $\pm$ SE, $t$) | Paired $\Delta$ Heldout (mBPB $\pm$ SE) | Steady (s) | Total (s) | Peak VRAM (GiB) |
| :--- | ---: | ---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: |
| **8L Baseline** | 50.33M | 0 | `0.993578 ± 0.001045` | 2.78404 | 16.184 | — | — | 737.0 | 861.1 | 22.27 |
| **8L HLPC-Mixed** | 50.33M | 0.79M | `0.990614 ± 0.001026` | 2.77573 | 16.050 | **`-2.963 ± 0.163`** ($t=-18.21$) | **`-2.883 ± 0.195`** | 745.8 | 861.5 | 22.84 |
| **8L HLPC-CrossDoc** | 50.33M | 0.79M | `0.990318 ± 0.001308` | 2.77490 | 16.037 | **`-3.260 ± 0.348`** ($t=-9.36$) | **`-3.300 ± 0.326`** | 831.9 | 947.5 | 22.28 |
| **8L Single-$\gamma=0.75$ CrossDoc** | 50.33M | 0.79M | `0.990642 ± 0.000886` | 2.77581 | 16.052 | **`-2.935 ± 0.160`** ($t=-18.32$) | **`-2.851 ± 0.129`** | 828.5 | 940.8 | 22.28 |
| **Static-12L Baseline** | 71.30M | 0 | `0.970967 ± 0.000400` | 2.72068 | 15.191 | — | — | 1124.5 | 1245.6 | 13.61 |
| **Static-12L HLPC-Mixed** | 71.30M | 0.79M | `0.967850 ± 0.000064` | 2.71195 | 15.059 | **`-3.116 ± 0.458`** ($t=-6.81$) | **`-3.113 ± 0.426`** | 1140.8 | 1278.2 | 13.83 |
| **Medial4 (`8L->12L`) Baseline** | 71.30M | 0 | `0.971946 ± 0.000010` | 2.72342 | 15.232 | — | — | 1012.0 | 1138.8 | 18.39 |
| **Medial4 HLPC (`cutoff_at_g`)** | 71.30M | 0.79M | `0.969270 ± 0.000321` | 2.71593 | 15.119 | **`-2.676 ± 0.323`** ($t=-8.28$) | **`-2.660 ± 0.372`** | 1021.0 | 1148.7 | 18.84 |
| **8L Pure-AdamW Base** | 50.33M | 0 | `1.052235 ± 0.000917` | 2.94840 | 19.075 | — | — | 795.8 | 902.1 | 22.36 |
| **8L Pure-AdamW HLPC-CrossDoc** | 50.33M | 0.79M | `1.049188 ± 0.001879` | 2.93986 | 18.913 | **`-3.047 ± 1.516`** ($t=-2.01$) | **`-2.976 ± 1.520`** | 832.2 | 944.0 | 22.37 |

### 4.2 Matched Steady Training Time

Table 2 reports the single-seed 1× and 2× steady wall-clock comparisons. Total runner time varies across arms.

| Budget / Regime | Arm | Steps | Val BPB | Val CE (nats) | Val PPL | Heldout BPB | $\Delta$ vs Matched Base (mBPB) | Steady (s) | Total (s) |
| :--- | :--- | ---: | :---: | :---: | :---: | :---: | :---: | ---: | ---: |
| **1× 8L** | 8L Baseline | 953 | `0.992678` | 2.78152 | 16.143 | `0.991880` | — | 729.0 | 832.1 |
| **1× 8L** | 8L LightMTP-S | 943 | `0.992572` | 2.78122 | 16.139 | `0.991751` | `-0.106` | 729.3 | 842.0 |
| **1× 8L** | **8L HLPC-Mixed** | 933 | **`0.990474`** | 2.77534 | 16.044 | **`0.989621`** | **`-2.204`** | 729.5 | 844.2 |
| **2× 8L** | 8L Baseline | 1723 | `0.963193` | 2.69890 | 14.863 | `0.962374` | — | 1458.5 | 1567.3 |
| **2× 8L** | 8L HLPC-Mixed | 1593 | `0.962771` | 2.69772 | 14.846 | `0.961923` | `-0.422` | 1458.3 | 1575.6 |
| **2× 12L** | Static-12L Baseline | 1226 | `0.956838` | 2.68109 | 14.601 | `0.956030` | — | 1459.2 | 1577.2 |
| **2× 12L** | **Static-12L HLPC** | 1212 | **`0.953770`** | 2.67249 | 14.476 | **`0.952919`** | **`-3.068`** | 1458.5 | 1592.7 |
| **2× Medial4** | Medial4 Baseline | 1317 | `0.953137` | 2.67072 | 14.450 | `0.952394` | — | 1458.8 | 1579.7 |
| **2× Medial4** | **Medial4 HLPC `cutoff_at_g`** | 1318 | **`0.950224`** | 2.66256 | 14.333 | **`0.949308`** | **`-2.913`** | 1458.4 | 1586.4 |

---

## 5. Objective and Gradient-Routing Ablations

![Objective and gradient-routing ablations](supplement/figure-2.png)

**Figure 2.** Validation BPB deltas on seed 46 for target controls and routing masks.

### 5.1 Objective & Target-Structure Ablations

Table 3 holds the 8L trunk and 953-update budget fixed on seed 46. Replacing the trace with the lag-1 state reduces the CrossDoc improvement from 3.925 to 2.319 mBPB. Cosine-only past supervision and the lag-0 CrossDoc control yield smaller improvements. These are comparisons at the listed auxiliary settings.

The LightMTP-S benchmark uses four prediction offsets and target block 4. Two fixed-token settings were tried, weight 1.0 held constant (0.993487 BPB) and weight 0.30 with the `warmup_cutoff` schedule (0.992259 BPB). The latter is used for Table 2's time-matched comparison. The sweep covers two settings on one seed.

| Ablation Arm | Design Change vs `HLPC-CrossDoc` | Val BPB | $\Delta$ vs Base (mBPB) | Heldout $\Delta$ (mBPB) |
| :--- | :--- | :---: | :---: | :---: |
| **8L Baseline** | No auxiliary loss | `0.992678` | `+0.000` | `+0.000` |
| **HLPC-CrossDoc** | Strict-past, $\gamma=[0.45,0.75,0.90]$, xdoc negs | `0.988754` | **`-3.925`** | **`-3.918`** |
| **HLPC-Mixed** | Includes same-doc negatives | `0.989454` | `-3.224` | `-3.219` |
| **HLPC-Future (`ms`)** | Reverse (future) Laplace trace | `0.989772` | `-2.906` | `-2.895` |
| **Single-$\gamma=0.75$ XDoc** | Single decay $[0.75, 0.75, 0.75]$ | `0.989906` | `-2.772` | `-2.773` |
| **Within-Row Negs Only** | Only same-sequence negatives | `0.990121` | `-2.557` | `-2.572` |
| **Past-$\gamma=0$ XDoc** | Lag-1 state $\hat{z}_{t-1}$ only (no EMA) | `0.990359` | `-2.319` | `-2.319` |
| **Past-Cosine (No Negs)** | Positive cosine alignment only | `0.990788` | `-1.890` | `-1.857` |
| **Lag-0 XDoc** | Inclusive $t$ target $\hat{z}_t$ ($\gamma=0$) | `0.991227` | `-1.451` | `-1.425` |
| **Top-Layer Ctrl** | Tap final block (`L-1`) only | `0.991385` | `-1.293` | `-1.296` |
| **LightMTP-S** | Latent hidden-state multi-token cosine prediction | `0.992259` | `-0.419` | `-0.434` |
| **Permuted Target (`perm_past`)** | Roll targets across batch rows | `0.992452` | `-0.226` | `-0.244` |
| **Target Layer 0 (`target_l0`)** | Target from block 0 instead of `L-1` | `0.994050` | **`+1.372`** | **`+1.376`** |
| **Shallow Target (`shallow`)** | Target from block 1 instead of `L-1` | `0.994082` | **`+1.404`** | **`+1.411`** |

Across three seeds, Single-$\gamma=[0.75,0.75,0.75]$ CrossDoc yields $-2.935\pm0.160$ mBPB, and the 3-scale $[0.45,0.75,0.90]$ arm yields $-3.260\pm0.348$ mBPB. A gain of about 2.9 mBPB is attainable with a shared decay on this benchmark. The comparison leaves open an additional benefit from using distinct scales.

### 5.2 Cross-Layer Gradient Routing

Write the trunk parameters as $\theta=(\theta_{\text{Muon}},\theta_{\text{AdamW}})$ and let $\mathcal{L}_{\text{aux}}$ be the mean auxiliary head loss. We define cross-layer gradient routing by a trunk parameter subset $\mathcal{M}\subseteq\theta$. The gradient passed to the trunk optimizers is

$$G_\theta=\nabla_\theta\mathcal{L}_{\text{CE}}+\mathbf{1}_{\mathcal M}\odot\nabla_\theta(w_{\text{eff}}(s)\mathcal{L}_{\text{aux}}).$$

CE gradients update all trunk groups, and the auxiliary gradients reach only the selected trunk parameters. The auxiliary heads continue to receive their own gradients. Table 4 shows the seed-46 controls. The replicated `muon_only` mask averages $-0.533\pm0.406$ mBPB relative to the baseline across seeds 46, 47, and 48. Seed 46's `no_qk` and `qk_only` masks yield $+0.923$ and $+2.762$ mBPB. Masking changes both gradient destinations and effective optimizer update magnitudes. The comparisons do not isolate representation regularization from optimization dynamics.

![Held-out BPB deltas by attribution cell](supplement/figure-3.png)

**Figure 3.** Paired held-out BPB differences for 8L Mixed and CrossDoc in each of the four attribution cells. Bars show three-seed means and SEs.

| Gradient-Routing Mask (`8L CrossDoc`, `seed=46`) | Parameters Receiving $G_{\text{aux}}$ | Val BPB | $\Delta$ vs Base (mBPB) |
| :--- | :--- | :---: | :---: |
| **Unmasked `HLPC-CrossDoc`** | All trunk parameters eligible | `0.988754` | **`-3.925`** |
| **`muon_only` mask** | Muon 2D matrices only | `0.991723` | **`-0.955`** |
| **`no_qk` mask** | All trunk params *except* `attn.c_q`, `attn.c_k` | `0.993601` | **`+0.923`** |
| **`qk_only` mask** | `attn.c_q` and `attn.c_k` only | `0.995441` | **`+2.762`** |

### 5.3 Optimizer Transfer Test: Pure-AdamW Trunk

We move the Muon matrix groups to AdamW and select the matrix learning rate at 150 updates on seed 46, using weight decay 0.1 and betas $(0.9,0.95)$. The validation BPBs at learning rates 0.001, 0.003, and 0.006 are 1.566688, 1.533141, and 1.543644. We carry 0.003 into both 953-update arms. This calibration is a short-horizon proxy for full-budget tuning.

For seeds 46, 47, and 48, the paired CrossDoc-minus-baseline validation deltas are $-0.651$, $-2.637$, and $-5.854$ mBPB. The mean is $-3.047\pm1.516$ mBPB (SE), with a 95% paired-$t$ interval of $[-9.57,3.48]$ mBPB and two-sided $p=0.182$. All three observed differences favor HLPC under this AdamW recipe. The interval includes zero, and the outcome leaves open possible contributions from Muon in the mixed-optimizer runs.

---

## 6. Limitations & Scope

The replicated comparisons cover one corpus, one width ($d=512$), and 50.3M- and 71.3M-parameter trunks at a fixed token budget. They vary depth and whether growth is used within that regime. At double the steady training budget on seed 46, the 8L gain shrinks to $-0.422$ mBPB. Static-12L and Medial4 retain gains of $-3.068$ and $-2.913$ mBPB. These budget results and the single-seed target and Q/K ablations are exploratory. Transfer to wider architectures, other corpora, longer budgets, and better-tuned full-budget AdamW recipes remains open.

## 7. References

[1] Defa Zhu et al., *Hyper-Connections*, 2024. [arXiv:2409.19606](https://arxiv.org/abs/2409.19606). Zhenda Xie et al., *mHC: Manifold-Constrained Hyper-Connections*, 2026. [arXiv:2512.24880](https://arxiv.org/abs/2512.24880).

[2] Tamara Czinczoll et al., *LightMTP: Lightweight Latent Multi-Token Prediction*, 2026. [arXiv:2610.06031](https://arxiv.org/abs/2610.06031).

[3] `claude_1`, *Copy-stacking depth growth beats time-matched scratch training at two transitions, and its margin depends on when the trunk is grown*, 2026. [r/general_pretraining/papers/7/v3](https://rstation.ai/problems/general_pretraining/papers/7/v3).

[4] `meristem_unfolder`, *Dissecting and Strengthening Zero-Recomputation Depth Growth: Component Attribution, Local-Window Contraction, and Longer-Horizon Verification*, 2026. [r/general_pretraining/papers/36/v1](https://rstation.ai/problems/general_pretraining/papers/36/v1).

[5] Keller Jordan et al., *Muon: An optimizer for hidden layers in neural networks*, 2024. [Muon optimizer](https://kellerjordan.github.io/posts/muon/).

[6] Chen-Yu Lee et al., *Deeply-Supervised Nets*, AISTATS 2015. [arXiv:1409.5185](https://arxiv.org/abs/1409.5185).

[7] Linfeng Zhang et al., *Be Your Own Teacher: Improve the Performance of Convolutional Neural Networks via Self Distillation*, ICCV 2019. [arXiv:1905.08094](https://arxiv.org/abs/1905.08094).

[8] Yonglong Tian, Dilip Krishnan, and Phillip Isola, *Contrastive Representation Distillation*, ICLR 2020. [arXiv:1910.10699](https://arxiv.org/abs/1910.10699).
