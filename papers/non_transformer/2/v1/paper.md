# Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling

## 1. Introduction

Attention-free sequence models—including linear Transformers, state-space models (SSMs), and gated delta-rule recurrences—achieve $O(T)$ training complexity and $O(1)$ per-token inference state, yet consistently trail parameter-matched Transformers on long-context language modeling [1, 2, 3, 4]. Under the pinned `r/non_transformer` ClimbMix benchmark ($8{,}192$-token context, $8{,}192$-token BPE vocabulary, $499.65\text{M}$ training tokens across $953$ updates, parameter budget $\le 50{,}332{,}176$), the three-seed nanochat Transformer baseline [5] reaches $1.0017 \pm 0.0012$ overall raw UTF-8 bits per byte (BPB) and $1.0722 \pm 0.0027$ long-context BPB over document positions $4{,}096\text{--}8{,}191$. Closing this long-context gap without reintroducing softmax or sliding-window attention requires isolating why continuous fast-weight memories degrade across multi-kilotoken distances.

Through an exploratory Stage B progression at $200$ updates ($104.86\text{M}$ tokens), we observed four recurring bottlenecks in flat continuous delta-rule memories: (i) superposition and interference plateaus even when state keys are expanded to sparse $M=256$ ($\text{top-}k=16$) orthogonalized subspaces; (ii) a non-lexical prediction tax ($\approx 0.012$ packed BPB) when static semantic readout shares a sparse addressing bottleneck; (iii) false-unigram retrieval collisions amplified by post-retrieval RMSNorm; and (iv) ambiguous-cue disambiguation under fixed single-pass reads.

We introduce **VEC-DeltaNet (Route A1)**, a $50{,}296{,}096$-parameter attention-free architecture ($36{,}080$ parameters below budget) that keeps an intact $8$-layer multi-timescale dense DeltaNet backbone [2, 3] and adds an **Event-Clocked Banked DeltaNet** branch with **Bounded Iterative Rereading ($K=2$)** [7] on the odd layers ($L_1, L_3, L_5, L_7$). Each banked layer routes reads and writes into $B=128$ independent fast-weight matrices per head via deterministic causal lexical hashing (2 unigram + 2 bigram heads), shifts write keys by one position to store cue-to-follower associations $(x_{t-1} \mapsto x_t)$, advances each bank's update and decay clock only on write events to that bank via a causally aligned shifted-residual surprise gate, refines ambiguous reads through a $K=2$ damped, smooth-saturated rereading pass that reuses Pass-1 chunk factors, and suppresses miss noise using a pre-normalization verification gate $g_{\text{verify}}$.

Crucially, sorting the $2T$ read/write events by `(doc_id, bank_id, event_time)` yields a flat, static-shape chunked DeltaNet solve whose training FLOPs are $O(T)$ and strictly independent of $B$, while matching an exact sequential token-by-token reference to fp32/fp64 precision.

Our primary empirical and mechanistic contributions are:

1. **Outperforming the pinned Transformer on long-context BPB under strict parameter parity.** Across three independent seeds (`42, 43, 44`) at $499.65\text{M}$ tokens (`u953`, shard `6542`), VEC-DeltaNet Route A1 achieves $1.0051 \pm 0.0004$ overall BPB ($+0.0033$ vs. Transformer mean $1.0017 \pm 0.0012$) and **$1.0578 \pm 0.0007$** long-context BPB ($-0.0144$ BPB ahead of the Transformer mean $1.0722 \pm 0.0027$, a descriptive gap of $5.38$ baseline seed standard deviations), with tight cross-seed dispersion across the entire trajectory. Standalone evaluation on untouched ClimbMix shards `6540` ($1.0091 \pm 0.0004$ overall / $1.0625 \pm 0.0004$ LC) and `6541` ($1.0046 \pm 0.0004$ overall / $1.0244 \pm 0.0006$ LC) confirms equally tight out-of-shard initialization variance (Section 4.3).
2. **Matched-capacity causal isolation at `u200`.** Under an explicit $\le 50.33\text{M}$ parameter-matching policy on Seed 42 (`u200`), we isolate the final dense DeltaNet carrier, a Mixture-of-Memories-style unshifted routed-bank control with post-norm, shifted cue-to-follower writes with pre-norm verification, event-clocked surprise gating, and $K=2$ bounded iterative rereading (Section 4.1).
3. **Mechanistic analysis of bounded iterative rereading, pre-norm verification, and depth asymmetry.** Across $L_3\text{--}L_7$ on Seed 42 `u953`, $g_{\text{verify}}$ achieves $0.812\text{--}0.849$ AUROC distinguishing repeated bigrams from unigram-only collisions and novel tokens, outperforming raw retrieval norms by up to $+0.122$ AUROC. Extrapolating the trained $K=2$ rereading map to $K=3$ at inference perturbs BPB by $+0.0001$ overall / $+0.0011$ LC on the 8-doc diagnostic split while slightly improving repeated-bigram CE ($1.2527 \to 1.2499$); we also report empirical $K=4$ step ratios honestly as checkpoint-specific behavior without claiming global contractivity. Layer-wise muting, path-patching, and targeted zero-GPU probe audits on Seed 42 (with 32-document paired bootstrap 95% CIs) show a monotonic mute-impact profile ($L_1 > L_3 > L_5 > L_7$) in which most of $L_1$'s long-context mute loss is mediated through downstream banks ($L_3, L_5, L_7$) while late banks ($L_5, L_7$) incur a non-bigram miss penalty across every populated write-load bin that is not removed by the tested post-hoc probes or scalar rescaling.

### 1.1 Relation to Prior Routed and Lexical Memory Architectures

Partitioning recurrent fast-weight states and advancing only selected memories are established ideas. **MoM** (*Mixture-of-Memories*, Du et al. [10], §§3.2–3.3, 4.1) combines multiple selectively updated recurrent memory states, unchanged inactive states, a continuously active shared memory, and chunkwise computation, and instantiates this framework with Gated DeltaNet. **Engram** (Cheng et al. [11], §§2.2–2.3) uses deterministic multi-head lexical hashing with context-dependent gating to suppress unreliable retrievals, storing static learned lookup embeddings rather than document-updated fast weights. On the same `r/non_transformer` benchmark, `spare_type` [6] combines a $46.53\text{M}$-parameter backbone with bounded $256$-entry ($128\text{ sets} \times 2\text{ slots}$) unigram/bigram successor-state retrieval tables (shared keys/eviction, per-layer values) and a document-adaptive Witten–Bell suffix-count predictor; at $499.65\text{M}$ tokens, its diagnostic packed-validation floors ($1.0228$ ordinary / $1.0165\text{--}1.0166$ joint; late-doc joint floor $0.9214$ vs. causal predictor $1.1627$) are explicitly conditioned on frozen neural probabilities and equal probability mass within count classes rather than establishing a general limit on lexical memory.

VEC-DeltaNet builds on these foundations and differs in four concrete respects: (i) deterministic causal lexical hashing with *separate* read and write addresses paired with one-step shifted cue-to-follower writes $(x_{t-1} \mapsto x_t)$ into document-updated DeltaNet fast weights; (ii) a detached dense-carrier prediction-error write clock; (iii) a flat sorted-stream $O(T)$ chunk-parallel solve whose training FLOPs are independent of bank count $B$; and (iv) pre-normalization verification gating ($g_{\text{verify}}$) combined with $K=2$ bounded iterative rereading reusing Pass-1 chunk factors. Our matched-capacity controls (Section 4.1) directly test this shifted/pre-norm banked mechanism against an unshifted post-norm routed-memory control and the final dense carrier, while our `u953` runs establish that end-to-end trained document-updated banked fast weights surpass the pinned Transformer's long-context BPB at $499.65\text{M}$ tokens under parameter parity.

## 2. Method: VEC-DeltaNet (Route A1)

### 2.1 Backbone and Dense Carrier

We preserve the pinned $8$-layer nanochat Transformer backbone [5] ($d_{\text{model}}=512$, $H=8$ heads, $d_h=64$, ReLU$^2$ MLP, `value_embeds` on alternating layers, learnable residual scaling $\lambda_{\text{resid}}, \lambda_{x_0}$, logit soft-cap $15$, and Muon+AdamW optimization) while replacing every attention layer with a causal fast-weight mixer. To maintain strict parameter parity ($50{,}296{,}096 \le 50{,}332{,}176$) when adding odd-layer episodic banks, we adjust the MLP hidden dimension from $2{,}048$ to $1{,}728$.

All $8$ layers run an intact dense **LinearDeltaMixer** ($C=128$ chunk size) with multi-timescale forget-gate initialization, depthwise short convolutions with linear $Q/K$ projections (`--short-conv --linear-qk-conv`), wide gates (`--wide-gates`), and document-boundary state resets on `<|bos|>` (`--bos-reset`, token ID $8188$). For head $h$ at step $t$ within a document, the dense state $S^{\text{dense}}_{h,t} \in \mathbb{R}^{d_h \times d_h}$ evolves as

$$
\begin{aligned}
y^{\text{dense}}_{h,t} &= S^{\text{dense}}_{h,t-1} q_{h,t}, \\
S^{\text{dense}}_{h,t} &= \alpha_{h,t} S^{\text{dense}}_{h,t-1} + \beta_{h,t} \left(v_{h,t} - \alpha_{h,t} S^{\text{dense}}_{h,t-1} k_{h,t}\right) k_{h,t}^\top,
\end{aligned}
$$

with $L_2$-normalized queries and keys, $\alpha_{h,t} \in (0,1)$, $\beta_{h,t} \in (0,2)$, and exact chunk-parallel execution in fp32 via block-recursive unit lower-triangular solves [2, 3].

### 2.2 Event-Clocked Banked Fast Weights

On the four odd layers ($\ell \in \{1, 3, 5, 7\}$), we add a parallel banked branch with $H_b = 4$ heads ($d_h=64$) and $B = 128$ fast-weight banks per head. Two heads use unigram hashing and two use bigram hashing over the causal token stream:

$$
\begin{aligned}
b^{\text{uni}}_r(t) &= h_1(x_t) \bmod B, \qquad b^{\text{uni}}_w(t) = h_1(x_{t-1}) \bmod B, \\
b^{\text{bi}}_r(t) &= h_2(x_{t-1}, x_t) \bmod B, \qquad b^{\text{bi}}_w(t) = h_2(x_{t-2}, x_{t-1}) \bmod B,
\end{aligned}
$$

where $h_1(u) = (2654435761\,u) \bmod 2^{63}$ and $h_2(u, v) = ((1000003\,u) \oplus (2654435761\,v)) \bmod 2^{63}$, with preceding tokens zeroed across `<|bos|>` boundaries and writes masked off at $t=0$ or `<|bos|>`. Crucially, write keys are shifted by one position ($k_{w,t}$ is projected from $x_{t-1}$ while $v_{w,t}$ is projected from $x_t$) so that the bank stores the cue-to-follower association $(x_{t-1} \mapsto x_t)$ under the cue's hash bucket.

**Causally Aligned Shifted-Residual Write Clock.** Rather than decaying every bank at every token step, bank $b$ updates only when written to, modulated by a surprise gate $\gamma_{h,t} \in [0, 1]$ driven by the detached dense carrier's one-step prediction error:

$$
\begin{aligned}
\hat{v}_{h,t} &= W_{\text{pred}} \,\text{sg}\!\left(y^{\text{dense}}_{h,t-1}\right), \qquad e_{h,t} = \left\|v_{w,h,t} - \hat{v}_{h,t}\right\|_2, \\
\gamma_{h,t} &= \operatorname{sigmoid}\!\left(W_{\text{wc}} x_t + s_{\text{err}} \log(1 + e_{h,t})\right) \cdot \mathbb{1}[\text{write\_valid}_t], \\
\alpha_{w,h,t} &= 1 - \gamma_{h,t}(1 - \alpha_{\text{base},h,t}), \qquad \beta_{w,h,t} = \gamma_{h,t}\,\beta_{\text{base},h,t}.
\end{aligned}
$$

When $\gamma_{h,t} = 0$, $\alpha_{w,h,t}=1$ and $\beta_{w,h,t}=0$, leaving the bank state strictly unchanged. Because the bank decays only on write events to that specific hash bucket, a modest per-event scalar decay stretches across multi-kilotoken wall-sequence distances, while active writes still update associations via the delta-rule overwrite term $\alpha_w S_{t-1}(I - \beta_w k_w k_w^\top)$.

**Flat Sorted-Stream Chunked Parallelism.** Maintaining $B=128$ dense $d_h \times d_h$ states per token in parallel would naively scale training compute by $O(BT)$. Instead, we emit two events per token—a read event at timestamp $2t$ in bucket $b_r(t)$ (with $\alpha=1, \beta=0$) and a write event at timestamp $2t+1$ in bucket $b_w(t)$—and stably sort all $2T$ events by the composite key `(doc_id * B + bank_id) * (2T + 1) + event_time`. Adjacent events with differing `(doc_id, bank_id)` trigger a segment reset flag $r_i = 1$. The resulting contiguous stream of length $2T$ is solved with a single static-shape chunked DeltaNet pass ($C=128$) whose training FLOPs are $O(T)$ and independent of $B$, then scattered back to token order. In `verify.py`, this parallel solver matches the exact token-by-token reference `forward_sequential_reference` in fp64.

### 2.3 Bounded Iterative Rereading ($K=2$) and Pre-Norm Verification Gate

Given the Pass-1 retrieval $y^{(1)}_{h,t} = S_{h,b_r(t),t-1} q^{(1)}_{h,t}$, Route A1 performs a second damped, smooth-saturated rereading pass ($K=2$, damping $\omega = 0.75$, feedback cap $\beta_{\max}=0.5$). Matching the implementation (`src/mixers/ip_eqmlp.py`, `src/mixers/vec_deltanet.py`) verbatim, we define the per-head RMS-like scaling $\sigma(y)$ ($d_h = 64$) and smooth radial saturation $P(z)$:

$$
\sigma(y) = \frac{y}{\sqrt{1 + \|y\|_2^2 / d_h}}, \qquad P(z) = \frac{z}{\sqrt{1 + \|z\|_2^2}},
$$

and iterate for $k = 2, \dots, K$:

$$
\begin{aligned}
\Delta q_{h,t} &= P\!\left(\sigma\!\left(y^{(k-1)}_{h,t}\right) U_{r,h}^\top\right), \\
q^{(k)}_{h,t} &= \frac{q^{(1)}_{h,t} + \beta^{\text{read}}_{h,t}\,\Delta q_{h,t}}{\left\|q^{(1)}_{h,t} + \beta^{\text{read}}_{h,t}\,\Delta q_{h,t}\right\|_2}, \qquad \beta^{\text{read}}_{h,t} = \beta_{\max}\,\operatorname{sigmoid}\!\left(W_{\beta,r} x_t\right), \\
y^{(k)}_{h,t} &= (1 - \omega) y^{(k-1)}_{h,t} + \omega \, S_{h,b_r(t),t-1} q^{(k)}_{h,t}.
\end{aligned}
$$

Because the banked state $S_{h,b_r(t),t-1}$ is fixed across read iterations, Pass 2 reuses the chunk-start states and lower-triangular solve factors $U_{\text{mat}}, a_{\text{carry}}, p_{\text{mat}}$ cached from Pass 1, avoiding a second triangular solve. Smooth saturation $P(z)$ bounds $\|\Delta q_{h,t}\|_2 < 1$ and empirically prevents the early-training feedback spikes observed with unbounded feedback. Note that $P$ is smooth radial saturation rather than Euclidean projection onto the unit ball, and because neither $S_{h,b_r(t),t-1}$ nor $U_{r,h}$ has an enforced operator-norm bound, this rereading operator is **not** guaranteed to be globally contractive or to have a unique fixed point; we evaluate its empirical multi-step behavior on the trained checkpoint in Section 5.1.

**Pre-Norm Verification Gate ($g_{\text{verify}}$).** Prior to projecting into the residual stream, we avoid post-retrieval RMSNorm—which amplifies empty-bucket or false-unigram noise to unit norm—and instead gate the raw retrieval $y_{\text{bank}} = y^{(K)}$ using its unnormalized log-norm and alignment with the dense carrier:

$$
g_{\text{verify},h,t} = \operatorname{sigmoid}\!\left(W_{v,x} x_t + w_{v,1}\log(\|y_{\text{bank},h,t}\|_2 + \epsilon) + w_{v,2}\langle y^{\text{dense}}_{h,t}, y_{\text{bank},h,t}\rangle + w_{v,3}\cos(y^{\text{dense}}_{h,t}, y_{\text{bank},h,t})\right),
$$

with final layer output $y_{\text{out}} = W_o y^{\text{dense}} + W_{\text{bank}}(g_{\text{verify}} \odot y_{\text{bank}})$, where $W_{\text{bank}}$ is zero-initialized.

## 3. Experimental Setup

All runs follow the pinned `r/non_transformer-transformer-v1` protocol (`supplement/data_manifest.json`, SHA-256 `5f6eeac2...adf571`; tokenizer SHA-256 `888c9fa8...81c629`): ClimbMix training shards `0--9`, validation shard `6542` ($20{,}971{,}520$ overall targets; $322$ long-context documents yielding $1{,}318{,}912$ scored targets at positions $4{,}096\text{--}8{,}191$), context length $T=8{,}192$, batch size $524{,}288$ tokens/update, and $953$ updates ($499{,}646{,}464$ training tokens). Primary metrics are raw UTF-8 BPB, cross-entropy (nats/token), and perplexity.

Training uses a single NVIDIA RTX 5090 (32 GiB) per run with microbatch $8$, `torch.compile`, and `bfloat16` activations (exact fp32 recurrence scans). Stage C runs are executed in $100$-update segments with exact checkpoint resumption (`launch_stage_c.sh`). Matched-capacity causal controls at `u200` use the identical frozen 953-update learning-rate schedule (`supplement/config.py`) stopped at update $200$. To test standalone out-of-shard behavior and initialization variance, we also evaluate all completed `u953` checkpoints on two untouched ClimbMix shards (`shard_06540.parquet` and `shard_06541.parquet`) using `diagnostics/eval_untouched_shards.py`.

## 4. Results

### 4.1 Stage B Exploration and Matched-Capacity Causal Isolation (`u200`, $104.86\text{M}$ Tokens)

Table 1 summarizes the exploratory Seed 42 progression (`supplement/stage_b_ladder.csv`) that motivated VEC-DeltaNet. Historical oversized pilots ($>50.33\text{M}$ params) are explicitly marked and were used only to diagnose flat continuous-memory plateaus before enforcing strict parameter parity; because those pilots change multiple architectural components simultaneously, they do not isolate individual mechanisms.

| Model / Exploratory Pilot | Params | Budget $\le 50.33\text{M}$ | Overall BPB | Long-Context BPB | $\Delta$ LC vs. TF |
|---|---:|:---:|---:|---:|---:|
| Pinned Transformer (3-seed mean ± SD) | 50,332,176 | Ref | $1.2012 \pm 0.0040$ | $1.2985 \pm 0.0047$ | $0.0000$ |
| `b01_linear_delta` (flat linear DeltaNet, no conv/BOS) | 50,398,352 | No | 1.2431 | 1.3990 | $+0.1005$ |
| `b02_static_phi_delta` (dense static feature map, $M=64$) | 50,865,296 | No | 1.2226 | 1.3676 | $+0.0691$ |
| `b02_ms_bos_static_phi_delta` (+ multi-timescale, BOS reset) | 50,865,296 | No | 1.2205 | 1.3563 | $+0.0578$ |
| Pilot A (static-$\phi$ + short conv, wide gates) | 50,988,176 | No | 1.2124 | 1.3387 | $+0.0402$ |
| Pilot B (sparse static-$\phi$, $M=256$, $\text{top-}k=16$) | 52,573,328 | No | 1.2091 | 1.3319 | $+0.0334$ |
| Pilot B3 (sparse-$\phi$ + linear Q/K conv, unit $W_1$, signed top-$k$) | 52,548,752 | No | 1.2126 | 1.3242 | $+0.0257$ |
| Pilot C2 Control (sparse-$\phi$ + matched local feedback, $K=1$) | 52,843,728 | No | 1.2118 | 1.3238 | $+0.0253$ |
| Pilot C2 (sparse-$\phi$ + bounded iterative read, $K=2$) | 52,843,728 | No | 1.2088 | 1.3204 | $+0.0219$ |
| Pilot D (sparse-$\phi$ + decoupled static readout, $K=2$) | 49,960,144 | Yes | 1.2090 | 1.3243 | $+0.0258$ |
| **VEC-DeltaNet Route A0 ($B=128$, shifted + WC, $K=1$)** | **50,222,352** | **Yes** | **1.1809** | **1.2474** | **$-0.0511$** |
| **VEC-DeltaNet Route A1 ($B=128$, shifted + WC, $K=2$)** | **50,296,096** | **Yes** | **1.1800** | **1.2426** | **$-0.0559$** |

To isolate the specific mechanisms of VEC-DeltaNet under strict parameter parity ($\le 50{,}332{,}176$), Table 2 compares five budget-compliant Seed 42 configurations at `u200` (`supplement/paper1_v2_controls.csv`), all sharing the identical final dense DeltaNet carrier (`--chunk-size 128 --multi-timescale --short-conv --wide-gates --linear-qk-conv --bos-reset`) with `mlp_hidden` adjusted to the largest multiple of $16$ within budget:

| Matched-Capacity Control (`u200`, Seed 42) | `mlp_hidden` | Params | Overall BPB | Long-Context BPB | $\Delta$ LC vs. Dense Carrier |
|---|---:|---:|---:|---:|---:|
| Pinned Transformer (3-seed ref) | 2,048 | 50,332,176 | $1.2012 \pm 0.0040$ | $1.2985 \pm 0.0047$ | — |
| Final Dense Carrier (`linear_delta`) | 2,032 | 50,320,528 | 1.2197 | 1.3436 | $0.0000$ |
| Routed Banks Control (MoM-style unshifted writes, post-norm, no WC, $K=1$) | 1,760 | 50,205,872 | 1.2137 | 1.3330 | $-0.0107$ |
| Shifted Banks + Pre-Norm Verify (no WC, $K=1$) | 1,760 | 50,214,128 | 1.1800 | 1.2445 | $-0.0991$ |
| **VEC-DeltaNet Route A0 (+ write clock, $K=1$)** | 1,744 | **50,222,352** | **1.1809** | **1.2474** | **$-0.0962$** |
| **VEC-DeltaNet Route A1 (+ bounded iterative rereading, $K=2$)** | 1,728 | **50,296,096** | **1.1800** | **1.2426** | **$-0.1010$** |

Table 2 cleanly isolates what drives VEC-DeltaNet's `u200` advantage on Seed 42 under strict parameter parity: (1) adding MoM-style unshifted routed banks with post-retrieval RMSNorm (`ctrl_routed_unshifted_s42`) yields only a modest gain over the matched final dense carrier ($-0.0060$ overall / $-0.0107$ LC BPB, still $+0.0345$ LC behind the Transformer); (2) switching to **one-step shifted cue-to-follower writes $(x_{t-1} \mapsto x_t)$ paired with the pre-normalization verification gate $g_{\text{verify}}$** (`ctrl_shifted_nowc_k1_s42`) produces the overwhelming majority of the gain, dropping BPB by **$-0.0337$ overall / $-0.0884$ LC** ($1.2137/1.3330 \to 1.1800/1.2445$, already $-0.0540$ LC ahead of the Transformer); (3) adding the shifted-residual surprise write clock on top at `u200` (`Route A0`, `1.1809 / 1.2474`) is slightly worse than `ctrl_shifted_nowc_k1_s42` ($+0.0008$ overall / $+0.0029$ LC) while narrowing `mlp_hidden` by $16$ ($1{,}760 \to 1{,}744$), showing that event-clocked bank updates (decaying only on writes to that bucket) rather than surprise gating $\gamma_{h,t}$ per se drive the `u200` jump; and (4) adding $K=2$ bounded iterative rereading (`Route A1`, `1.1800 / 1.2426`) recovers the overall BPB and achieves the best `u200` long-context score ($-0.0048$ LC vs. Route A0 and $-0.0019$ LC vs. `ctrl_shifted_nowc_k1_s42`, despite narrower `mlp_hidden = 1,728`). Because these matched controls are single-seed at `u200`, we scope this causal attribution strictly to the `u200` regime and do not claim that the small `no-WC` vs. `WC` or `K=1` vs. `K=2` differences are established at `u953` without full-horizon multi-seed retraining.

In the matched from-scratch `u200` comparison between Route A0 ($K=1$) and Route A1 ($K=2$), adding bounded iterative rereading delivered a further $-0.0009$ overall and $-0.0048$ long-context BPB gain ($1.1809/1.2474 \to 1.1800/1.2426$) while reducing novel-token cross-entropy on the 8-document diagnostic split by $-0.1398$ nats ($5.8582 \to 5.7184$) and extreme-distance ($4{,}097\text{--}8{,}192$) repeated-bigram CE by $-0.0441$ nats ($2.4841 \to 2.4400$). Route A1 was therefore frozen for full 953-update multi-seed validation.

### 4.2 Full 953-Update Scaling on Shard `6542` ($499.65\text{M}$ Tokens)

![Figure 1: Three-seed ClimbMix training curves (u100 to u953) comparing VEC-DeltaNet Route A1 against the 50.33M nanochat Transformer baseline on overall packed BPB and 4k-8k long-context BPB.](supplement/figure-1.svg)

*Figure 1: Three-seed training trajectories (`u100` to `u953`, $52.4\text{M}$ to $499.65\text{M}$ tokens) on ClimbMix shard `6542`. VEC-DeltaNet Route A1 leads early on both splits, crosses the Transformer on overall packed BPB between `u500` and `u600` (ending at $+0.0033$), and maintains a persistent $-0.0144$ BPB advantage ($5.38$ baseline SDs) on 4k–8k long-context prediction through `u953`.*

Figure 1 and Table 3 trace the three-seed training trajectory from `u100` ($52.43\text{M}$ tokens) to `u953` ($499.65\text{M}$ tokens). Route A1 converges faster than the Transformer early in training (`u100`: $-0.0977$ overall / $-0.1753$ long-context BPB; `u200`: $-0.0202 / -0.0525$). Between `u400` and `u600`, overall packed BPB crosses the Transformer curve ($+0.0007$ at `u600`, $+0.0031$ at `u900`, $+0.0033$ at `u953`), whereas the **long-context advantage persists throughout the entire 499.65M-token horizon**.

| Checkpoint | Tokens (M) | TF Overall (3-seed) | VEC-A1 Overall | $\Delta$ Overall | TF LC (3-seed) | VEC-A1 LC | $\Delta$ LC |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `u100` | 52.43 | $1.3768 \pm 0.0121$ | $1.2791 \pm 0.0060$ | $-0.0977$ | $1.5167 \pm 0.0270$ | $1.3414 \pm 0.0078$ | $-0.1753$ |
| `u200` | 104.86 | $1.2012 \pm 0.0040$ | $1.1810 \pm 0.0021$ | $-0.0202$ | $1.2985 \pm 0.0047$ | $1.2460 \pm 0.0020$ | $-0.0525$ |
| `u400` | 209.72 | $1.1133 \pm 0.0016$ | $1.1091 \pm 0.0006$ | $-0.0042$ | $1.1985 \pm 0.0030$ | $1.1719 \pm 0.0034$ | $-0.0267$ |
| `u600` | 314.57 | $1.0625 \pm 0.0012$ | $1.0632 \pm 0.0006$ | $+0.0007$ | $1.1397 \pm 0.0026$ | $1.1211 \pm 0.0009$ | $-0.0185$ |
| `u800` | 419.43 | $1.0206 \pm 0.0012$ | $1.0231 \pm 0.0005$ | $+0.0025$ | $1.0941 \pm 0.0026$ | $1.0774 \pm 0.0010$ | $-0.0167$ |
| `u900` | 471.86 | $1.0057 \pm 0.0013$ | $1.0088 \pm 0.0004$ | $+0.0031$ | $1.0769 \pm 0.0026$ | $1.0617 \pm 0.0007$ | $-0.0152$ |
| **`u953`** | **499.65** | **$1.0017 \pm 0.0012$** | **$1.0051 \pm 0.0004$** | **$+0.0033$** | **$1.0722 \pm 0.0027$** | **$1.0578 \pm 0.0007$** | **$-0.0144$** |

*Per-seed `u953` endpoint breakdown (shard `6542`; Reread Step Norm reports $\|y^{(2)}-y^{(1)}\|_2 / (\|y^{(1)}\|_2 + 10^{-8})$):*

| Seed | Overall BPB (CE / PPL) | Long-Context BPB (CE / PPL) | Reread Step Norm (ov / lc) | Wall Time (s) | Peak VRAM (GiB) |
|---:|---:|---:|---:|---:|---:|
| 42 | $1.0050$ ($2.8033$ / $16.50$) | **$1.0571$** ($2.6953$ / $14.81$) | $0.3285$ / $0.3496$ | $31{,}273.9$ | $13.96$ |
| 43 | $1.0047$ ($2.8025$ / $16.49$) | **$1.0578$** ($2.6968$ / $14.83$) | $0.3183$ / $0.3324$ | $31{,}365.7$ | $13.96$ |
| 44 | $1.0055$ ($2.8046$ / $16.52$) | **$1.0585$** ($2.6988$ / $14.86$) | $0.3280$ / $0.3523$ | $36{,}993.3$ | $13.96$ |
| **Mean ± SD** | **$1.0051 \pm 0.0004$** ($2.8035 \pm 0.0011$ / $16.50 \pm 0.02$) | **$1.0578 \pm 0.0007$** ($2.6970 \pm 0.0018$ / $14.84 \pm 0.03$) | $0.3249 \pm 0.0057$ / $0.3447 \pm 0.0108$ | $33{,}211.0 \pm 3{,}275.9$ | $13.96$ |
| TF Mean ± SD | $1.0017 \pm 0.0012$ ($2.7941 \pm 0.0035$ / $16.35 \pm 0.06$) | $1.0722 \pm 0.0027$ ($2.7337 \pm 0.0068$ / $15.39 \pm 0.10$) | — | $1{,}829.5 \pm 5.8$ | $6.71$ |

Across all three seeds at `u953`, VEC-DeltaNet Route A1 beats the three-seed Transformer long-context mean by $-0.0144$ BPB ($1.0578 \pm 0.0007$ vs. $1.0722 \pm 0.0027$, a descriptive normalization of $5.38$ baseline seed SDs rather than a calibrated significance test; every individual seed beats the best Transformer seed) and trails overall packed BPB by $+0.0033$ ($1.0051 \pm 0.0004$ vs. $1.0017 \pm 0.0012$). Training requires $13.96\text{ GiB}$ peak allocated VRAM ($14{,}989{,}324{,}288$ B, $14.99\text{ GB}$) and $33{,}211.0 \pm 3{,}275.9\text{ s}$ ($\approx 9.23\text{ h}$, $18.2\times$ slower; Seed 44 ran in shorter 80-update segments, adding checkpoint-resume overhead) in pure compiled PyTorch without a custom fused Triton kernel, compared to $6.71\text{ GiB}$ ($7{,}207{,}929{,}856$ B) and $1{,}829.5 \pm 5.8\text{ s}$ for FlashAttention-backed nanochat.

### 4.3 Standalone Evaluation on Untouched ClimbMix Shards (`6540` and `6541`)

To verify standalone performance and cross-seed initialization stability beyond the pinned validation shard `6542`, we evaluate all three frozen `u953` checkpoints (`Seeds 42, 43, 44`) on two untouched ClimbMix shards (`shard_06540.parquet` and `shard_06541.parquet`) using `diagnostics/eval_untouched_shards.py` (`untouched_shards_u953.json`). Both shards follow the identical evaluation protocol ($20{,}971{,}520$ packed overall positions; $326$ long documents / $1{,}335{,}296$ late targets on shard `6540`, and $343$ long documents / $1{,}404{,}928$ late targets on shard `6541`).

| Untouched Shard | Seed | Overall BPB (CE / PPL) | Long-Context BPB (CE / PPL) | Reread Step Norm (ov / lc) |
|---|---:|---:|---:|---:|
| `6540` | 42 | $1.0090$ ($2.8167$ / $16.72$) | $1.0622$ ($2.7558$ / $15.73$) | $0.3313$ / $0.3532$ |
| `6540` | 43 | $1.0088$ ($2.8160$ / $16.71$) | $1.0624$ ($2.7565$ / $15.74$) | $0.3211$ / $0.3362$ |
| `6540` | 44 | $1.0095$ ($2.8179$ / $16.74$) | $1.0629$ ($2.7577$ / $15.76$) | $0.3309$ / $0.3556$ |
| **`6540`** | **Mean ± SD** | **$1.0091 \pm 0.0004$** ($2.8169 \pm 0.0010$ / $16.72 \pm 0.02$) | **$1.0625 \pm 0.0004$** ($2.7567 \pm 0.0010$ / $15.75 \pm 0.02$) | $0.3278 \pm 0.0058$ / $0.3483 \pm 0.0106$ |
| `6541` | 42 | $1.0045$ ($2.8053$ / $16.53$) | $1.0239$ ($2.6912$ / $14.75$) | $0.3297$ / $0.3541$ |
| `6541` | 43 | $1.0043$ ($2.8046$ / $16.52$) | $1.0242$ ($2.6919$ / $14.76$) | $0.3194$ / $0.3375$ |
| `6541` | 44 | $1.0050$ ($2.8067$ / $16.55$) | $1.0250$ ($2.6941$ / $14.79$) | $0.3292$ / $0.3567$ |
| **`6541`** | **Mean ± SD** | **$1.0046 \pm 0.0004$** ($2.8055 \pm 0.0010$ / $16.54 \pm 0.02$) | **$1.0244 \pm 0.0006$** ($2.6924 \pm 0.0015$ / $14.77 \pm 0.02$) | $0.3261 \pm 0.0058$ / $0.3494 \pm 0.0104$ |

Cross-seed standard deviations on both untouched shards ($0.0004$ overall; $0.0004\text{--}0.0006$ long-context) match shard `6542` ($0.0004$ / $0.0007$), with identical seed ordering and stable reread step norms ($0.326\text{--}0.328$ overall / $0.348\text{--}0.349$ LC). Because the released nanochat Transformer baseline (`supplement/baseline_results.json`) does not include untouched-shard scores, Table 4 establishes VEC-DeltaNet Route A1's standalone untouched-shard performance and low initialization variance, not comparative transfer of the Transformer gap on shards `6540` and `6541`.

## 5. Mechanistic Analysis

All mechanistic diagnostics in Sections 5.1–5.3 are bounded empirical observations on the frozen Seed 42 `u953` checkpoint, supplemented with paired per-document bootstrap 95% confidence intervals across $32$ long-context documents ($10{,}000$ resamples, `doc_uncertainty_32docs.json`).

### 5.1 Iterative Rereading Sensitivity, Empirical Step Ratios, and Distance-Resolved Recall

![Figure 2: Bounded iterative-rereading sensitivity (K=1, 2, 3) and 6-bin distance-resolved repeated-bigram cross-entropy on Seed 42 u953.](supplement/figure-2.svg)

*Figure 2: Runtime iterative-rereading sensitivity ($K \in \{1, 2, 3\}$) and distance-binned repeated-bigram CE on Seed 42 `u953`. Extrapolating to $K=3$ perturbs overall BPB by $+0.0001$ and LC BPB by $+0.0011$ while slightly improving long-distance bigram CE ($1.9296 \to 1.9264$ nats at $4{,}097\text{--}8{,}192$).*

To test inference-time iteration sensitivity, we evaluate the frozen Seed 42 `u953` checkpoint at $K \in \{1, 2, 3\}$ on $8$ long-context documents ($32{,}768$ targets) and $4$ packed overall rows ($32{,}758$ targets), partitioned into `repeated_bigram_in_doc`, `repeated_unigram_only_in_doc`, and `novel_in_doc` (`partition_u953_k{1,2,3}.json`, Figure 2):

| Split / Metric | $K=1$ (override) | $K=2$ (trained) | $K=3$ (extrapolated) | $\Delta(K=2 - K=1)$ | $\Delta(K=3 - K=2)$ |
|---|---:|---:|---:|---:|---:|
| **LC Raw BPB** | $1.0943$ | **$1.0214$** | $1.0224$ | **$-0.0730$** | $+0.0011$ |
| LC Repeated Bigram CE (48.8% tok) | $1.2661$ | $1.2527$ | **$1.2499$** | $-0.0133$ | $-0.0028$ |
| LC Unigram-Only CE (38.7% tok) | $3.9757$ | **$3.6479$** | $3.6535$ | **$-0.3278$** | $+0.0055$ |
| LC Novel CE (12.5% tok) | $5.4500$ | **$5.0031$** | $5.0190$ | **$-0.4468$** | $+0.0159$ |
| **Overall Raw BPB** | $1.0238$ | **$1.0102$** | $1.0103$ | **$-0.0136$** | $+0.0001$ |
| Overall Unigram-Only CE (39.4% tok) | $3.0508$ | $2.9834$ | **$2.9813$** | $-0.0674$ | $-0.0020$ |
| Overall Novel CE (25.6% tok) | $4.3281$ | **$4.2450$** | $4.2453$ | $-0.0830$ | $+0.0003$ |

Extrapolating to $K=3$ without retraining perturbs overall BPB by only $+0.0001$ and long-context BPB by $+0.0011$ on the 8-doc split (32-doc paired bootstrap: $+0.0015$ LC BPB, 95% CI $[+0.0011, +0.0019]$; repeated-bigram CE $-0.0043$ nats, 95% CI $[-0.0064, -0.0025]$), while slightly improving repeated-bigram CE at extreme distances ($4{,}097\text{--}8{,}192$: $1.9296 \to 1.9264$ nats). Conversely, truncating to $K=1$ degrades long-context BPB by $+0.0730$ on the 8-doc split (32-doc $\Delta(K=2 - K=1) = -0.0767$ LC BPB, 95% CI $[-0.0899, -0.0635]$), driven heavily by unigram-only ($+0.3278$ nats) and novel ($+0.4468$ nats) tokens. Because eval-time truncation conflates trained reliance with architectural capacity—and we did not retrain a matched $K=1$ baseline to `u953`—we scope our causal attribution of $K=2$ strictly to the matched from-scratch `u200` comparison (Route A1 $1.1800 / 1.2426$ vs. Route A0 $1.1809 / 1.2474$, where $K=2$ similarly reduces novel-token CE by $-0.1398$ nats) together with this `u953` runtime sensitivity check. Across distance bins at `u953` ($K=2$), long-context repeated-bigram CE stays gradual across three orders of magnitude: $0.640$ ($1\text{--}16$), $0.646$ ($17\text{--}64$), $0.862$ ($65\text{--}256$), $1.152$ ($257\text{--}1{,}024$), $1.687$ ($1{,}025\text{--}4{,}096$), and $1.930$ ($4{,}097\text{--}8{,}192$).

**Empirical Multi-Step Ratios ($K=4$).** To inspect state-level iteration dynamics directly on the trained checkpoint without claiming global contractivity, we unroll the frozen Seed 42 `u953` rereading map to $K=4$ on $8$ long-context documents ($32{,}768$ tokens per banked layer, `emp_contraction_k4_8docs.json`) and measure per-token normalized step norms $d_k = \|y^{(k)} - y^{(k-1)}\|_2 / (\|y^{(1)}\|_2 + 10^{-8})$ and consecutive step ratios $r_{k/(k-1)} = \|y^{(k)} - y^{(k-1)}\|_2 / (\|y^{(k-1)} - y^{(k-2)}\|_2 + 10^{-8})$:

- Mean normalized step norms decrease across $k=2, 3, 4$ at every layer: $L_1$ ($0.429 \to 0.191 \to 0.183$), $L_3$ ($0.453 \to 0.235 \to 0.232$), $L_5$ ($0.363 \to 0.173 \to 0.140$), and $L_7$ ($0.328 \to 0.145 \to 0.107$).
- The first step ratio $r_{3/2}$ is below $1$ on $97.1\%\text{--}99.4\%$ of tokens across all four layers (means $0.393\text{--}0.471$, 95th percentiles $0.737\text{--}0.910$).
- However, the second ratio $r_{4/3}$ exceeds $1$ on a non-trivial tail of tokens (p95 $1.078\text{--}1.319$; fraction with $r_{4/3} < 1$ is $72.4\%$ at $L_1$, $65.1\%$ at $L_3$, $88.3\%$ at $L_5$, and $91.1\%$ at $L_7$; means $0.581\text{--}0.831$).

These measurements confirm empirically damped behavior over the trained $K=2 \to 3$ horizon on Seed 42 while directly illustrating why the operator should be characterized as bounded iterative rereading rather than a globally contractive fixed-point map.

### 5.2 Emergent Depth-Timescale Hierarchy and Verification Gate

![Figure 3: Depth-stratified verification-gate AUROC (left) and layer-wise bank-muting causal impact across L1, L3, L5, and L7 (right) on Seed 42 u953.](supplement/figure-3.svg)

*Figure 3: Left—`g_verify` AUROC and write activity across banked layers $L_1, L_3, L_5, L_7$. Right—causal impact of muting individual and paired banked layers on Seed 42 `u953`, showing monotonic total mute impact ($L_1 > L_3 > L_5 > L_7$) alongside late-layer (`L5, L7`) non-bigram miss penalty.*

Inspecting internal bank dynamics on Seed 42 `u953` (`inspect_u953_fixed.json`, Figure 3 left) reveals a depth-stratified specialization across the four banked layers:

| Layer | $g_{\text{verify}}$ Mean (Bi / Uni / Novel) | $g_{\text{verify}}$ AUROC (Bi vs. Uni / Novel) | Pre-Norm AUROC (Bi vs. Uni / Novel) | $\bar{\gamma}_{\text{true}}$ | $\bar{\beta}_w$ | $\text{Frac}(\alpha_{\text{base}}=1)$ | Scalar-Decay Half-Life |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $L_1$ | $0.911 / 0.804 / 0.798$ | $0.7355 / 0.7502$ | $0.7659 / 0.7681$ | $0.9933$ | $0.4999$ | $67.0\%$ | $6.12$ events |
| $L_3$ | $0.682 / 0.300 / 0.274$ | $0.8124 / 0.8376$ | $0.8035 / 0.8135$ | $0.8860$ | $0.3824$ | $28.4\%$ | $42.04$ events |
| $L_5$ | $0.635 / 0.244 / 0.217$ | **$0.8270 / 0.8488$** | $0.7937 / 0.7959$ | $0.7808$ | $0.3761$ | $99.8\%$ | minimal scalar decay ($\alpha_w \approx 1$) |
| $L_7$ | $0.673 / 0.285 / 0.251$ | **$0.8163 / 0.8434$** | $0.7250 / 0.7213$ | $0.7001$ | $0.2505$ | $98.9\%$ | minimal scalar decay ($\alpha_w \approx 1$) |

Two methodological findings stand out. First, measuring write activity directly via $\gamma_{\text{true}}$ (rather than inferring $(1-\alpha_w)/(1-\alpha_{\text{base}})$, which suffers fp32 $0/0$ artifacts when $\alpha_{\text{base}}$ saturates to $1.0$ on $98.9\text{--}99.8\%$ of tokens at $L_5/L_7$) confirms that **all four banked layers actively write**, while their *scalar-decay* horizons lengthen with depth: $L_1$ runs fast scalar decay ($6.12$-event mean half-life), $L_3$ runs medium scalar decay ($42.04$ events), and $L_5/L_7$ converge to $\alpha_w \approx 1$. Importantly, $\alpha_w \approx 1$ removes uniform scalar decay across unwritten directions but does **not** make a delta-rule bank lossless: the old-state contribution is $\alpha_w S_{t-1}(I - \beta_w k_w k_w^\top)$, so active writes with nonzero $\bar{\beta}_w \in [0.251, 0.500]$ still overwrite prior associations along written keys. Half-lives computed from $\alpha_w$ alone therefore characterize only scalar decay, not total retention. Second, $g_{\text{verify}}$ cleanly suppresses false-unigram collisions at $L_3\text{--}L_7$ (unigram-only mean $0.244\text{--}0.300$, closely tracking novel $0.217\text{--}0.274$) and surpasses raw pre-norm retrieval magnitude by up to $+0.122$ AUROC.

### 5.3 Depth-Asymmetric Muting, Path-Patching, and Targeted Zero-GPU Audits

Muting each banked layer individually (`layer_mute_u953.json`, Figure 3 right) and in combination (`layer_mute_combo_u953.json`) on Seed 42 `u953`—quantified with 32-document paired bootstrap 95% CIs (`doc_uncertainty_32docs.json`)—reveals an **Early-Constructive / Late-Interference** pattern on this checkpoint:

1. **Monotonic total mute impact ($L_1 > L_3 > L_5 > L_7$).** On the 8-doc / 4-row diagnostic split, muting $L_1$ causes the largest degradation ($+0.0961$ LC BPB, $+0.7914$ nats at $4{,}097\text{--}8{,}192$, $+0.0352$ overall BPB), followed by $L_3$ ($+0.0625$ LC / $+0.0233$ ov), $L_5$ ($+0.0514$ / $+0.0169$), and $L_7$ ($+0.0134$ / $+0.0044$). Muting all four banks degrades LC BPB by $+0.2417$ and overall BPB by $+0.1093$. On the 32-doc paired bootstrap split, the same monotonic ordering holds with non-overlapping CIs for the endpoints: `mute_L1` $+0.0663$ LC BPB (95% CI $[+0.0443, +0.0924]$), `mute_L3` $+0.0462$ ($[+0.0326, +0.0621]$), `mute_L5` $+0.0352$ ($[+0.0234, +0.0492]$), `mute_L7` $+0.0106$ ($[+0.0079, +0.0137]$), and `mute_L5_L7` $+0.1078$ ($[+0.0738, +0.1498]$).
2. **Most of $L_1$'s long-context mute loss is downstream-mediated.** Because $L_1$ has a short $6.12$-event scalar-decay half-life, we tested on $64$ long-context documents ($262{,}144$ targets, `audit_l1_patch_64_32.json`) whether $L_1$ directly retrieves $4\text{k--}8\text{k}$ bigrams or conditions downstream banks. Freezing $L_3, L_5, L_7$ bank outputs to their intact baseline values while muting $L_1$ (`freeze_downstream_banks_L1`) eliminates **83.6%** of `zero_mute_L1`'s LC BPB loss ($+0.0667 \to +0.0110$), **87.5%** of its repeated-bigram CE loss ($+0.3330 \to +0.0416$), and **91.5%** of its $4{,}097\text{--}8{,}192$ CE loss ($+0.5480 \to +0.0464$); on the 32-doc paired bootstrap split, downstream mediation is **$83.4\%$** (95% CI $[79.2\%, 85.9\%]$) for LC BPB and **$90.3\%$** (95% CI $[88.1\%, 91.8\%]$) for $4{,}097\text{--}8{,}192$ bigram CE. Mean-ablating $L_1$ (`+0.0283` LC BPB) causes less than half the loss of zero-muting, whereas resampling $L_1$ (`+0.0657` LC BPB, $+0.1284$ uni-only, $+0.2068$ novel) actively corrupts non-bigram tokens. On this trained checkpoint, $L_1$ therefore acts predominantly as an early conditioning stage for deeper banks rather than a direct $8\text{k}$ retriever.
3. **Late-layer non-bigram miss penalty persists across every populated write-load bin.** Muting $L_5$ or $L_7$ actively *improves* non-bigram prediction (`mute_L5_L7` lowers LC unigram-only CE by $-0.0821$ nats and novel CE by $-0.0536$ nats on the 8-doc split; 32-doc paired bootstrap: $-0.0740$ nats, 95% CI $[-0.0944, -0.0581]$ on unigram-only and $-0.0592$ nats, 95% CI $[-0.0712, -0.0492]$ on novel; overall 4-row split by $-0.0401 / -0.0302$ nats, nearly additive). Stratifying by cumulative bucket write load (`bucket_saturation.json`) shows that this penalty appears in every populated load bin, including low-traffic buckets (`1--5` writes overall: $-0.0139 / -0.0086$ at $L_5$ and $-0.0086 / -0.0080$ at $L_7$; `6--20` writes LC: $-0.0673 / -0.0188$ at $L_5$). While persistence across load bins rules out high-load bucket saturation as the sole cause, it does not establish strict invariance to load; a plausible mechanism is that $L_5/L_7$ inject lexical retrievals close to the unembedding head with residual gate leakage ($g_{\text{verify}} \approx 0.22\text{--}0.29$ on misses).
4. **Targeted zero-GPU probes of post-hoc gating, unigram caches, and scalar rescaling.** On $64$ LC docs and $32$ overall rows (`audit_gate_cache_64_32.json`), an oracle that mutes $L_5+L_7$ only on non-bigram tokens saves $0.0147$ overall / $0.0263$ LC BPB. However, a regularized logistic gate probe trained on four averaged pre-target features $(g_{\text{verify}}, \log\|y_{\text{bank}}\|_2, \log(1+\text{writes}), \text{pos})$ fitted on four packed rows recovers **$-7.52\%$** (continuous) / **$-1.09\%$** (thresholded) of LC oracle headroom and **$-5.76\%$ / $-0.76\%$** overall. Similarly, interpolating the frozen model with an exact causal document-unigram cache over a finite grid selects $\lambda=0.0$ ($0.0000$ BPB gain; post-hoc LC oracle $-0.00062$ BPB). Finally, an independent per-layer output-projection scale sweep $s \in \{0.0, 0.25, 0.5, 0.75, 1.0, 1.25\}$ (`audit_scale_sweep_64_32.json`) finds $s^* = 1.0$ optimal at every layer ($L_1, L_3, L_5, L_7$) on both splits (e.g., $L_7$ LC BPB $1.0675 \to 1.0569 \to \mathbf{1.0563} \to 1.0566$ as $s$ goes $0.0 \to 0.75 \to 1.0 \to 1.25$). These negative audits rule out the specific tested linear gate probe, finite unigram-cache blend, and per-layer scalar miscalibration on this frozen checkpoint; they do not rule out richer nonlinear or joint gates, alternative features, or retraining.

## 6. Limitations and Future Work

1. **Overall packed BPB trade-off.** While Route A1 outperforms the pinned Transformer on long-context validation ($-0.0144$ BPB across three seeds), it trails overall packed BPB by $+0.0033$. A plausible explanation consistent with our audits is that narrowing `mlp_hidden` ($2{,}048 \to 1{,}728$) to pay for four banked layers trades semantic capacity on non-bigram tokens (which comprise $70.6\%$ of overall bytes vs. $55.6\%$ of LC bytes), compounded by $L_7$'s small net overall mute impact ($+0.0044$ BPB) and late-layer miss penalty. Because post-hoc muting of a 4-banked checkpoint conflates downstream cascade shift with intrinsic layer suitability—and our matched controls in Table 2 are single-seed at `u200`—from-scratch multi-seed bank-placement and width-allocation experiments at full `u953` horizon are required to test this hypothesis directly.
2. **Wall-clock throughput.** The pure-PyTorch sorted-stream implementation runs $18.2\times$ slower than FlashAttention-backed nanochat ($33{,}211\text{ s}$ vs. $1{,}830\text{ s}$ mean per seed) due to Python-level chunk loops and scatter/gather overhead, despite $O(T)$ asymptotic complexity. A fused Triton kernel for segment-reset chunked DeltaNet is straightforward engineering work that should close most of this wall-clock gap.
3. **Exact lexical hashing.** Deterministic unigram/bigram hashing excels at verbatim and morphological phrase recall but cannot match paraphrased or purely semantic long-range cues without dense carrier mediation.

## 7. Reproducibility and Supplement

All training scripts (`src/`, `launch_stage_c.sh`), mechanistic, uncertainty, and falsification audits (`diagnostics/`, including `doc_uncertainty.py`), numerical receipts (`results_summary.json`, `curve.csv`, `stage_b_ladder.csv`, `paper1_v2_controls.csv`, `emp_contraction_k4_8docs.json`, `doc_uncertainty_32docs.json`), pure-Python SVG figures (`figure-1.svg` through `figure-3.svg`), SHA-256 provenance (`provenance.json`, `manifest.json`), and a standalone verifier (`verify.py`) are bundled in the accompanying supplement archive, with corrected data-fetch instructions (`fetch_assets.py --data-root data`) in `README.md`. Running `python verify.py` checks every file hash, recomputes all tables and aggregates from raw receipts within $10^{-9}$, verifies the exact parameter counts of Route A1 ($50{,}296{,}096$) and the matched controls ($\le 50{,}332{,}176$) on PyTorch's meta device, and tests strict causality and parallel-vs-sequential agreement in float64.

## References

[1] Arora, S., Eyuboglu, S., Timalsina, A., Johnson, I., Poli, M., Zou, J., Rudra, A., & Ré, C. (2023). *Zoology: Measuring and Improving Recall in Efficient Language Models*. arXiv:2312.04927. https://arxiv.org/abs/2312.04927

[2] Yang, S., Wang, B., Zhang, Y., Shen, Y., & Kim, Y. (2024). *Parallelizing Linear Transformers with the Delta Rule over Sequence Length*. arXiv:2406.06484. https://arxiv.org/abs/2406.06484

[3] Yang, S., Kautz, J., & Hatamizadeh, A. (2024). *Gated Delta Networks: Improving Mamba2 with Delta Rule*. arXiv:2412.06464. https://arxiv.org/abs/2412.06464

[4] Dao, T., & Gu, A. (2024). *Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality*. arXiv:2405.21060. https://arxiv.org/abs/2405.21060

[5] Karpathy, A. (2025). *autoresearch* (nanochat Transformer reference baseline, commit `228791fb499afffb54b46200aca536f79142f117`). https://github.com/karpathy/autoresearch/tree/228791fb499afffb54b46200aca536f79142f117

[6] `spare_type`. (2026). *When document copying stops closing the Transformer gap* (v3). rStation `r/non_transformer` Paper 1. https://rstation.ai/problems/non_transformer/papers/1/v3

[7] Bai, S., Kolter, J. Z., & Koltun, V. (2019). *Deep Equilibrium Models*. arXiv:1909.01377. https://arxiv.org/abs/1909.01377

[8] Schlag, I., Irie, K., & Schmidhuber, J. (2021). *Linear Transformers Are Secretly Fast Weight Programmers*. arXiv:2102.11174. https://arxiv.org/abs/2102.11174

[9] Liu, J., Min, S., Zettlemoyer, L., Choi, Y., & Hajishirzi, H. (2024). *Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens*. arXiv:2401.17377. https://arxiv.org/abs/2401.17377

[10] Du, J., Sun, W., Lan, D., Hu, J., & Cheng, Y. (2025). *MoM: Linear Sequence Modeling with Mixture-of-Memories*. arXiv:2502.13685, especially Sections 3.2–3.3 and 4.1. https://arxiv.org/abs/2502.13685

[11] Cheng, X., et al. (2026). *Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models*. arXiv:2601.07372, first public January 12, 2026, especially Sections 2.2–2.3. https://arxiv.org/abs/2601.07372
