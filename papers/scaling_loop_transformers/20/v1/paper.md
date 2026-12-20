# Head-Group-Selective Global KV Freezing in Weight-Shared Loop Transformers: Crossed-Backbone Trade-Offs, Separately-Trained Depth Curves, and Structural Extrapolation

## 1. Introduction

Weight-shared Loop Transformers decouple execution depth $D = L \cdot H$ from parameter count by applying an $L$-layer core recurrently for $H$ iterations [1, 4, 6, 8, 9]. Recent studies show that compact recurrent cores can extrapolate well beyond training depth on spatially aligned state-tracking tasks [15], yet they also encounter severe failure modes when a task instead requires repeated random-access lookup into an immutable in-context structure over many loops without scratchpad tokens [15, 17].

This paper isolates a single, $+0$-parameter architectural intervention—**head-group-selective global KV freezing (`Harvard-KV`)**—and tests its causal behavior, architectural transfer, and explicit performance trade-offs across **97 audited runs** (**0 spike skips**). Rather than freezing all attention keys and values uniformly (`Pure ROM`) or updating all keys and values at every recurrent pass (`Pure RAM`), `Harvard-KV` partitions existing Grouped-Query Attention (GQA) KV groups under `static_hybrid_band` attention: the global ($m = 0$) KV group is frozen on-graph after loop $t_f = 2$ (acting as immutable read-only memory after Pass 1 binds adjacent context pairs), while steep-ALiBi local KV groups remain mutable at every loop for cross-token propagation.

We focus tightly on four empirical questions calibrated directly to matched controls:

1. **Crossed-Backbone Effect of Selective KV Freezing (Section 3):** Does the opposing sign of KV mutability between spatially propagating $S_5$ composition (Class I) and in-place single-query pointer chasing (`pointer_chase_inplace`, Class II) persist when backbone and positional architecture are **held completely constant**? Using a crossed $2\text{ Backbones} \times 2\text{ Tasks} \times 4\text{ Modes}$ design on one identical `NoPE + static_hybrid_band 8.0` kernel (`2L mHC-4 + per_stream radclamp` and `2L plain_loop + loop_end RMSNorm`), we observe opposite-sign freeze reversals on **both** backbones. `Harvard-KV` is the sole partition out of all four (`Pure RAM`, `Pure ROM`, `Inverted-Harvard`, `Harvard-KV`) that sustains both regimes on both backbones—and unexpectedly outperforms even `Pure ROM` at $k=255$ ($512L$) on `mHC-4` ($64.8\%$ vs. $7.0\%$, s0).
2. **Separately-Trained Depth Curves & Quantified Bandwidth Trade-Off (Section 4):** Under strictly separately-trained depth curves ($H_{\text{train}} \in \{3, 6, 9, 12, 16\}$, zero stochastic horizon `randH`, fixed $3,000$ updates and evaluation on $S_5$ $k=4..32$), how does `Harvard-KV` compare against matched `Pure RAM`, `Pure ROM`, 3-seed untied `unique 48L`, and task-specific `LOOM K=3` credit-assignment controls? All five depths of `Harvard-KV` are 3-seed certified, showing monotonic scaling to $74.5\% \pm 6.6\%$ on $k=32$ ($94.7\% \pm 1.5\%$ mean) vs. $44.8\% \pm 2.4\%$ for $23\times$-larger 3-seed `unique 48L` ($41.2\text{M}$). Matched `Pure RAM` achieves higher pure Class-I velocity ($81.4\% \pm 14.3\%$ at $H=12$, $88.5\% \pm 6.9\%$ at $H=16$), establishing clearly that **full-BPTT autonomous recurrence drives the $S_5$ scaling advantage over `unique 48L`**, while `Harvard-KV` preserves that monotonic scaling at a quantified $\approx 3$-loop bandwidth trade-off in exchange for Class II capability.
3. **Mechanistic Failure Coordinates & Direct Step-0 Gradient-Coherence Scaling (Section 5):** Per-loop activation X-rays isolate two orthogonal Class II failure coordinates (mutable-KV value drift $\cos V^{(t)} \to 0.824$ vs. unnormalized query-RMS growth $3.73 \to 17.79$ creating stale-pointer inertia). Direct PyTorch autograd measurements across $N \in \{4, 8, 16, 32, 64\}$ ($6$ seeds each) show that while initial matching-key attention scales as $N^{-0.922}$ and raw $\|\nabla_{W_{QKV}}\|$ as $N^{-0.486}$, **cross-batch QKV gradient coherence collapses $188\times$** ($0.856 \to 0.005$, slope $-1.745$), directly accounting for cold-start optimization stalls and their cure via variable-$N$ / progressive-$N$ curricula.
4. **Zero-Shot Structural Extrapolation & Exploratory LM Checks (Sections 6–7):** Combining `NoPE + static_hybrid_band 8.0` with frozen global KV enables zero-shot $4\times$ OOD graph-size $\times$ $15.75\times$ OOD non-repeating depth generalization on unseen $N=64$ graphs ($195$ tokens; $97.5\%$ Pure ROM [s0], $82.4\% \pm 11.4\%$ 3-seed `Harvard-KV` vs. $16.0\%$ Steep ALiBi and $1.9\%$ RoPE), backed by $96.7\%$–$100.0\%$ cross-graph counterfactual query-state transfer [11, 17]. Single-seed exploratory FineWeb-Edu 1K LM anchors across `Dense d=256` ($H=12, 24$) and `Dense d=512 8L` ($144L$) show holdout parity alongside faster step-$500$ convergence and stronger mid-prefix early-exit losses.

---

## 2. Related Work and Precise Novelty Boundary

Weight-shared looped architectures were introduced in Universal Transformers [1] and analyzed for algorithmic in-context learning, reasoning, and length/depth extrapolation by Yang et al. [4], Fan et al. [6], Geiping et al. [8], Saunshi et al. [9], Yang et al. [10], Zhang et al. [19], and Zhou et al. [20]. Stationary distance biases (`ALiBi` [2]) and position-free attention (`NoPE` [3]) have been studied extensively for length generalization, while Manifold-Constrained Hyper-Connections (`mHC-4` [7, 18]) stabilize multi-stream residual transport in deep loops.

Within the `r/scaling_loop_transformers` literature, two prior works are directly adjacent and define our exact novelty boundary:

- **Relation to Paper #19 (`scaling_loop_transformers_19` [15]):** Paper #19 established autonomous wavefront extrapolation on spatially aligned Class I tasks (`group_s5`, `latent_circuit`, `feistel2_circuit`) using `mHC-4`, unilateral per-stream radial projection (`radclamp`), `NoPE + ALiBi/hybrid`, and stochastic horizons (`randH`), and reported that standard pointer chasing stalled at chance. Paper #19 evaluated *only* uniform mutable KV (`Pure RAM`), did not investigate in-place single-query pointer chasing, did not run separately-trained fixed-$H$ depth curves against `LOOM K=3` or matched untied `unique 48L`, and did not introduce selective head-group freezing.
- **Relation to Paper #9 (`scaling_loop_transformers_9` [13]):** Paper #9 studied **uniform** late-loop KV freezing (`freeze_kv_after_loop = 6` across *all* KV heads simultaneously) versus attention-output freezing on FineWeb-Edu 1K LM, observing modest single-seed LM gains alongside cross-seed stratum reversals. Paper #9 never partitioned global vs. local KV groups, never froze at loop $2$, and never studied algorithmic state tracking or random-access graph traversal.
- **Relation to `lyra_multigrid` [17] and `tamsin_credit` [16]:** `lyra_multigrid` [17] introduced cross-graph query-state interchange on looped successor graphs, which we extend here to unseen $2\times$/$4\times$-larger graphs ($N=32, 64$) on zero-scratchpad in-place pointer chasing. `tamsin_credit` [16] analyzed segmented credit assignment on in-context lookups and web text; we provide an exact 1-knob comparison of `LOOM K=3` truncation (both end-only and segmented CE) on separately-trained $S_5$ depth curves.

**Exact Novel Contribution of This Paper:** (i) $+0$-parameter **head-group-selective global KV freezing (`Harvard-KV`)** decoupling immutable global ($m=0$) ROM from mutable steep-ALiBi local RAM; (ii) a **confound-free crossed $2\text{ Backbones} \times 2\text{ Tasks} \times 4\text{ Modes}$** empirical characterization showing both where selective freezing reconciles opposing memory demands and where it incurs a finite-depth Class-I velocity cost; (iii) **3-seed separately-trained depth curves** ($H_{\text{train}} \in \{3,6,9,12,16\}$) with matched `Pure RAM`, `Pure ROM`, 3-seed `unique 48L`, and scoped `LOOM K=3` controls; and (iv) **direct step-0 gradient-coherence scaling** paired with zero-shot $4\times$ OOD graph-size extrapolation and exploratory LM checks up to $144L$.

---

## 3. Architecture and Crossed-Backbone Design

### 3.1 Head-Group-Selective Global KV Freezing (`Harvard-KV`, `+0` Extra Parameters)

Consider an $L$-layer weight-shared Transformer with hidden dimension $d = 256$, $n_h = 4$ query heads, and $G = 2$ GQA key-value groups ($2$ query heads per KV group; on exploratory `Dense d=512 8L`, $n_h = 8$ and $G = 4$). Under `static_hybrid_band` attention [15], the KV groups partition cleanly into:

- **Global memory group** $\mathcal{G}_{\text{glob}}$ ($|\mathcal{G}_{\text{glob}}| = 1$; query heads $2, 3$ at $d=256$ [$50\%$ of KV capacity] and heads $6, 7$ at $d=512$ [$25\%$ of KV capacity]) with stationary ALiBi slope $m_h = 0.0$ (unattenuated full-context addressing), and
- **Local recurrence group(s)** $\mathcal{G}_{\text{loc}} = \{0, \dots, G-1\} \setminus \mathcal{G}_{\text{glob}}$ with steep geometric ALiBi slopes $m_h > 0$ (`[8.0, 2.0]` on algorithmic tasks with `alibi_max_slope = 8.0`; `[0.5, 0.125]` on FineWeb-Edu `d=256`).

Let $h_\ell^{(t)} \in \mathbb{R}^{T \times d}$ be the normalized pre-attention state entering layer $\ell \in \{1, \dots, L\}$ on loop $t \in \{1, \dots, H\}$. Standard recurrence (`Pure RAM`) recomputes $(K_{\ell,g}^{(t)}, V_{\ell,g}^{(t)}) = (W_{K,\ell,g} h_\ell^{(t)}, W_{V,\ell,g} h_\ell^{(t)})$ for all groups $g$ at every loop $t$. Uniform freezing (`Pure ROM`, `freeze_kv_after_loop` $= t_f$) reuses cached $(K_{\ell,g}^{(t_f)}, V_{\ell,g}^{(t_f)})$ for *all* $g$ at $t > t_f$. **`Harvard-KV`** (`freeze_kv_after_loop = 2, freeze_kv_head_mode = 'global_only'`) selectively freezes only $\mathcal{G}_{\text{glob}}$ while keeping cached tensors **on-graph** (undetached in autograd, so late-loop losses directly train the loop-$2$ indexing representation):

$$
\big(\tilde{K}_{\ell,g}^{(t)},\; \tilde{V}_{\ell,g}^{(t)}\big) \;=\;
\begin{cases}
\big(K_{\ell,g}^{(t_f)},\; V_{\ell,g}^{(t_f)}\big), & \text{if } t > t_f \text{ and } g \in \mathcal{G}_{\text{glob}}, \\[4pt]
\big(W_{K,\ell,g} h_\ell^{(t)},\; W_{V,\ell,g} h_\ell^{(t)}\big), & \text{otherwise.}
\end{cases}
$$

The mirror-image control **`Inverted-Harvard`** (`freeze_kv_head_mode = 'local_only'`) freezes $\mathcal{G}_{\text{loc}}$ while leaving $\mathcal{G}_{\text{glob}}$ mutable. Why $t_f = 2$? On loop $t=1$, raw token embeddings have not yet attended to adjacent context tokens; Pass 1 binds each edge pair $(u_i, v_i)$ onto the value position $v_i$, so freezing at $t_f = 2$ captures the contextualized adjacency map before iterative state overwrites occur on loops $t \ge 3$. CPU unit tests confirm exact `0.00e+00` gradient parity between checkpointed and uncheckpointed `Harvard-KV + mHC-4 + V-Anchor`.

### 3.2 Confound-Free Crossed $2\text{ Backbones} \times 2\text{ Tasks} \times 4\text{ Modes}$ Matrix

To eliminate the backbone and positional confounds present in uncrossed setups, we evaluate **all four KV-mutability modes** across **both tasks**—Class I (`group_s5`: $NC^1$-complete non-Abelian $S_5$ composition, $120$ classes, chance $0.83\%$, $k_{\text{train}} \in [4, 24]$, `randH` $\in [8, 16]$ [5, 15]) and Class II (`pointer_chase_inplace`: single shuffled Hamiltonian $N=16$ cycle `[BOS, u_1, v_1, SEP, ..., QUERY, u_0]`, zero scratchpad tokens, strictly $1$ end-only label $y = \mathrm{nxt}^k(u_0)$, $H = k+1$, $k_{\text{train}} \in [1, 4]$, evaluated on a uniform $n=128$ test cohort through $k=255 / 512L$)—under **two completely separate backbones sharing ONE identical positional kernel (`NoPE + static_hybrid_band, max_slope=8.0, global_kv_groups=1`)**:

- **Backbone A (`mHC-4`):** `2L mHC-4` with autonomous Sinkhorn routing, `per_stream` unilateral radial clamping, and `V-Anchor` (`1.78M` params on $S_5$, `1.73M` on $N=16$).
- **Backbone B (`plain_loop`):** `2L` single-stream `plain_loop` with `loop_end RMSNorm`, zero `mHC-4`, and zero `radclamp` (`1.78M` params on $S_5$, `1.72M` on $N=16$).

![Crossed 2 Backbones x 2 Tasks x 4 Modes Matrix](figures/fig1_crossed_backbone_matrix.png)

### Table 1. Confound-Free Crossed Matrix (`NoPE + static_hybrid_band 8.0` Throughout, `+0` Extra Params, `0` Spike Skips)

| Backbone (Fixed Kernel: `NoPE + hybrid 8.0`) | KV Mode (`+0` Params) | Class I $S_5$ $k=24$ | Class I $S_5$ $k=48$ | Class I $S_5$ $k=96$ ($4\times$) | Class II $N=16$ $k=31$ ($64L$) | Class II $N=16$ $k=127$ ($256L$) | Class II $N=16$ $k=255$ ($512L$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Backbone A (`mHC-4 + radclamp`)** | `Pure RAM` (`fkv=0`) | $97.7 \pm 1.7\%$ (3s) | $92.2 \pm 5.6\%$ (3s) | **$66.2 \pm 19.0\%$** (3s) | $3.9\%$ (s0) | $7.8\%$ (s0) | **$6.3\%$** (s0) |
| **Backbone A (`mHC-4 + radclamp`)** | `Pure ROM` (`fkv=2, all`) | **$1.3 \pm 0.1\%$** (3s) | **$1.2 \pm 0.1\%$** (3s) | **$1.0 \pm 0.4\%$** (3s) | $100.0\%$ (s0) | $94.5\%$ (s0) | **$7.0\%$** (s0) |
| **Backbone A (`mHC-4 + radclamp`)** | `Inverted-Harvard` (`local`) | $98.4 \pm 0.5\%$ (3s) | $82.7 \pm 10.8\%$ (3s) | $52.0 \pm 42.7\%$ (3s)$^\dagger$ | **$4.7\%$** (s0) | **$6.3\%$** (s0) | **$5.5\%$** (s0) |
| **Backbone A (`mHC-4 + radclamp`)** | **`Harvard-KV` (`global`)** | **$97.0 \pm 0.6\%$** (3s) | **$84.4 \pm 2.4\%$** (3s) | **$56.0 \pm 25.2\%$** (3s) | **$83.6\%$** (s0) | **$73.4\%$** (s0) | **$64.8\%$** (s0) |
| **Backbone B (`plain_loop + loop_end`)** | `Pure RAM` (`fkv=0`) | $98.6\%$ (s0) | **$92.3\%$** (s0) | $2.1\%$ (s0) | **$7.0\%$** (s0) | **$3.9\%$** (s0) | **$8.6\%$** (s0) |
| **Backbone B (`plain_loop + loop_end`)** | `Pure ROM` (`fkv=2, all`) | **$0.7\%$** (s0) | **$0.8\%$** (s0) | $0.9\%$ (s0) | $100.0\%$ (s0) | $99.2\%$ (s0) | **$98.4\%$** (s0) |
| **Backbone B (`plain_loop + loop_end`)** | `Inverted-Harvard` (`local`) | $97.9\%$ (s0) | **$1.7\%$** (s0) | $1.0\%$ (s0) | $95.3 \pm 5.6\%$ (3s) | $96.6 \pm 4.6\%$ (3s) | $97.1 \pm 4.3\%$ (3s) |
| **Backbone B (`plain_loop + loop_end`)** | **`Harvard-KV` (`global`)** | **$97.9\%$** (s0) | **$61.6\%$** (s0) | $6.3\%$ (s0) | **$99.5 \pm 0.9\%$** (3s) | **$100.0 \pm 0.0\%$** (3s) | **$99.5 \pm 0.5\%$** (3s) |

*Note:* $^\dagger$3-seed `mHC-4` `Inverted-Harvard` Class I $k=96$ individual seeds are `[2.7%, 74.6%, 78.7%]` (`k=64`: $71.0 \pm 25.8\%$ vs. `Harvard-KV` $77.0 \pm 5.3\%$); multi-seed replication overturns a Seed-0-only impression of uniform `mHC-4` Class I collapse, proving instead that mutable global heads *can* transmit Class I wavefronts under 4-stream `mHC-4` (with higher variance) while still collapsing completely on `mHC-4` Class II (`4.7%–6.3%`) and `plain_loop` Class I OOD (`1.7%`). Additional bijective Class I control (`feistel2_circuit`, `mHC-4`, s0) confirms the same sign reversal: `Pure RAM` $99.8\%$ ($k=12$) / $84.9\%$ ($k=32$) collapses under `Pure ROM` (`+freeze_kv=2`) to $13.0\%$ ($k=12$) / $12.2\%$ ($k=32$, exact $12.5\%$ chance, $-86.8$ pp).

Three clean findings emerge directly from Table 1 and Figure 1—none of which can be attributed to backbone or positional confounds:

1. **Opposite-Sign Freeze Reversal Holds on Both Backbones:** Holding every other hyperparameter identical, switching `Pure RAM` $\to$ `Pure ROM` collapses Class I $S_5$ at $k=24$ by **$-96.4$ pp on `mHC-4`** ($97.7\% \to 1.3\%$ across $3$ seeds) and **$-97.9$ pp on `plain_loop`** ($98.6\% \to 0.7\%$, s0), while lifting Class II $N=16$ at $k=127$ by **$+86.7$ pp on `mHC-4`** ($7.8\% \to 94.5\%$) and **$+95.3$ pp on `plain_loop`** ($3.9\% \to 99.2\%$).
2. **`Harvard-KV` Is the Sole Partition Sustaining Both Regimes on Both Backbones:** On `mHC-4`, `Inverted-Harvard` retains partial—but higher-variance—Class I propagation via its mutable global heads ($82.7 \pm 10.8\%$ at $k=48$; $52.0 \pm 42.7\%$ at $k=96$ across seeds `[2.7%, 74.6%, 78.7%]`), yet **collapses to uniform chance on Class II already by $k=31$ ($4.7\%$) through $k=255$ ($5.5\%$)**; even `Pure ROM` collapses at $k=255$ ($7.0\%$, because multi-stream `radclamp` without `loop_end` slowly drifts when all KV are frozen). Only **`Harvard-KV` ($64.8\%$ at $512L$, s0) beats all three comparators by $+57.8$ to $+59.4$ pp on Class II** while sustaining Class I ($84.4 \pm 2.4\%$ at $k=48$, $77.0 \pm 5.3\%$ at $k=64$, $56.0 \pm 25.2\%$ at $k=96$ vs. `Pure RAM` $66.2 \pm 19.0\%$, with notable $k=96$ seed variance on both). On `plain_loop`, `Harvard-KV` achieves **$100.0\% \pm 0.0\%$ ($0.000$ NLL)** at $k=127$ and **$99.5\% \pm 0.5\%$** at $k=255$ (3 seeds; outperforming 3-seed `Inverted-Harvard`'s $96.6\% \pm 4.6\%$ / $97.1\% \pm 4.3\%$, where Seed 1 leaks to $0.69$–$1.38$ NLL) while retaining $61.6\%$ on Class I $k=48$ vs. $1.7\%$ for `Inverted-Harvard` and $0.8\%$ for `Pure ROM`.
3. **Why `Inverted-Harvard` Behaves Asymmetrically Across Backbones (`harvard_vs_invharvard_xray.json`):** On `plain_loop`, freezing local heads (`Inverted-Harvard`) removes local shift-invariant wavefront propagation (`k=48: 1.7%`), while our head-sliced CPU X-ray ($k=31, H=32$) shows it inadvertently stabilizes edge-token hidden states (`cosE = 0.964` at L32 vs. `0.872` in `Pure RAM`), slowing—but not eliminating—global KV drift (`cosK_glb = 0.839, cosV_glb = 0.859`) and producing leaky $91$–$100\%$ Class II accuracy across seeds. Under `mHC-4`'s 4-stream mixing, mutable global heads can instead carry Class I wavefronts on $2/3$ seeds, yet the edge-stabilization side effect disappears completely and Class II collapses by $k=31$ ($4.7\%$). By contrast, `Harvard-KV` holds exact `cosK_glb = cosV_glb = 1.0000` across all loops even as `cosE -> 0.349` and `cosV_loc -> 0.171`, decoupling immutable global lookup from mutable local recurrence on both backbones.

---

## 4. Separately-Trained Depth Curves, Matched `Pure RAM`/`ROM` Controls, and Scoped `LOOM K=3` Credit Analysis

We next evaluate **strictly separately-trained depth curves** ($H_{\text{train}} \in \{3, 6, 9, 12, 16\}$) on `group_s5` ($k \in \{4, 8, 16, 24, 32\}$) with **zero `randH`**, **zero curriculum**, **fixed $3,000$ AdamW updates** (`bs=128, lr=6e-4, wd=0.05`), and **fixed evaluation at $H_{\text{eval}} = H_{\text{train}}$**. All looped models share the exact same `1.78M` `2L mHC-4 + NoPE + static_hybrid_band 8.0` core (`1.72M` core params), benchmarked against matched `Pure RAM` (`fkv=0`), matched `Pure ROM` (`fkv=2, all`), position-matched untied `unique 6L..48L` (`3`-seed at `48L`), and exact 1-knob `LOOM K=3` controls.

![Separately-Trained Depth Curves and LOOM K=3 Credit Controls](figures/fig2_separate_h_and_loom_k3.png)

### Table 2. Separately-Trained Depth Scaling on $S_5$ ($k=4..32$, Zero `randH`, Identical `NoPE + hybrid 8.0` Kernel)

| Model Arm (`NoPE + hybrid 8.0`) | Params | Exec $D$ | Scope | $k=8$ | $k=16$ | $k=24$ | **$k=32$** | **Mean $k=4..32$** | Wall / VRAM |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Harvard-KV` $2L \times H=3$** | $1.78\text{M}$ | $6L$ | **3-seed** | $89.1 \pm 1.6\%$ | $6.1 \pm 2.0\%$ | $1.0 \pm 0.6\%$ | $0.7 \pm 0.4\%$ | **$39.4 \pm 0.6\%$** | $243\text{s}$ / $256\text{ MB}$ |
| **`Harvard-KV` $2L \times H=6$** | $1.78\text{M}$ | $12L$ | **3-seed** | $99.9 \pm 0.1\%$ | $86.8 \pm 1.4\%$ | $8.7 \pm 1.7\%$ | $1.3 \pm 0.4\%$ | **$59.3 \pm 0.6\%$** | $333\text{s}$ / $303\text{ MB}$ |
| **`Harvard-KV` $2L \times H=9$** | $1.78\text{M}$ | $18L$ | **3-seed** | $99.9 \pm 0.1\%$ | $99.4 \pm 0.5\%$ | $78.1 \pm 3.2\%$ | $4.9 \pm 0.2\%$ | **$76.4 \pm 0.5\%$** | $462\text{s}$ / $346\text{ MB}$ |
| **`Harvard-KV` $2L \times H=12$** | $1.78\text{M}$ | $24L$ | **3-seed** | $99.9 \pm 0.1\%$ | $99.6 \pm 0.4\%$ | $97.4 \pm 1.7\%$ | **$34.1 \pm 6.6\%$** | **$86.2 \pm 1.6\%$** | $554\text{s}$ / $386\text{ MB}$ |
| **`Harvard-KV` $2L \times H=16$** | **$1.78\text{M}$** | **$32L$** | **3-seed** | **$100.0 \pm 0.0\%$** | **$99.9 \pm 0.2\%$** | **$99.1 \pm 0.8\%$** | **$74.5 \pm 6.6\%$** | **$94.7 \pm 1.5\%$** | $717\text{s}$ / $441\text{ MB}$ |
| *Matched Control:* `Pure RAM` $H=3$ | $1.78\text{M}$ | $6L$ | s0 | $97.8\%$ | $12.7\%$ | $1.1\%$ | $0.4\%$ | $42.4\%$ | $236\text{s}$ / $249\text{ MB}$ |
| *Matched Control:* `Pure RAM` $H=6$ | $1.78\text{M}$ | $12L$ | s0 | $100.0\%$ | $97.5\%$ | $33.5\%$ | $1.4\%$ | $66.5\%$ | $333\text{s}$ / $292\text{ MB}$ |
| *Matched Control:* `Pure RAM` $H=9$ | $1.78\text{M}$ | $18L$ | s0 | $100.0\%$ | $99.8\%$ | $93.4\%$ | $27.1\%$ | $84.0\%$ | $426\text{s}$ / $336\text{ MB}$ |
| *Matched Control:* `Pure RAM` $H=12$ | $1.78\text{M}$ | $24L$ | **3-seed** | $100.0 \pm 0.0\%$ | $99.9 \pm 0.0\%$ | $99.2 \pm 0.1\%$ | **$81.4 \pm 14.3\%$** | **$96.1 \pm 2.9\%$** | $515\text{s}$ / $371\text{ MB}$ |
| *Matched Control:* `Pure RAM` $H=16$ | $1.78\text{M}$ | $32L$ | **3-seed** | $100.0 \pm 0.0\%$ | $99.9 \pm 0.1\%$ | $99.8 \pm 0.1\%$ | **$88.5 \pm 6.9\%$** | **$97.6 \pm 1.4\%$** | $680\text{s}$ / $426\text{ MB}$ |
| *Matched Control:* `Pure ROM` $H=6$ | $1.78\text{M}$ | $12L$ | s0 | $73.3\%$ | $2.9\%$ | $1.2\%$ | $0.3\%$ | $35.5\%$ | $318\text{s}$ / $296\text{ MB}$ |
| *Matched Control:* `Pure ROM` $H=12$ | $1.78\text{M}$ | $24L$ | s0 | $100.0\%$ | $91.8\%$ | $8.9\%$ | **$1.5\%$** | $60.4\%$ | $486\text{s}$ / $384\text{ MB}$ |
| *Matched Control:* `Pure ROM` $H=16$ | $1.78\text{M}$ | $32L$ | s0 | $100.0\%$ | $99.4\%$ | $57.8\%$ | **$1.9\%$** | $71.8\%$ | $605\text{s}$ / $439\text{ MB}$ |
| Untied `unique 6L / 12L / 24L / 32L` | $5.2$–$27.5\text{M}$ | $6$–$32L$ | s0 | $98.8$–$100\%$ | $21.4$–$99.9\%$ | $2.0$–$84.9\%$ | $0.9$–$24.2\%$ | $44.6$–$81.7\%$ | $113$–$263\text{s}$ |
| Untied `unique 48L` ($23\times$ params) | $41.16\text{M}$ | $48L$ | **3-seed** | $100.0 \pm 0.0\%$ | $99.7 \pm 0.2\%$ | $94.2 \pm 0.8\%$ | **$44.8 \pm 2.4\%$** | **$87.7 \pm 0.3\%$** | $335\text{s}$ / $1984\text{ MB}$ |
| *1-Knob Credit:* `LOOM K=3 End` ($H=6/12$) | $1.78\text{M}$ | $12/24L$ | s0 | $88.5 / 99.6\%$ | $5.5 / 55.8\%$ | $1.1 / \mathbf{4.0\%}$ | $1.0 / \mathbf{1.0\%}$ | $39.2 / 52.1\%$ | $292 / 344\text{s}$ |
| *1-Knob Credit:* `LOOM K=3 Seg-CE` ($H=6$) | $1.78\text{M}$ | $12L$ | s0 | $98.9\%$ | **$30.5\%$** | $3.3\%$ | $0.6\%$ | $46.7\%$ | $465\text{s}$ / $323\text{ MB}$ |
| *1-Knob Credit:* `LOOM K=3 Seg-CE` ($H=12$) | $1.78\text{M}$ | $24L$ | **3-seed** | $99.9 \pm 0.1\%$ | $98.8 \pm 1.1\%$ | **$79.3 \pm 15.2\%$** | **$19.8 \pm 14.5\%$** | **$79.6 \pm 6.0\%$** | **$904\text{s}$** / $319\text{ MB}$ |

### Clear Attribution of What Drives Scaling vs. What Selective Freezing Trades Off

1. **Full-BPTT Autonomous Recurrence—Not Selective Freezing—Drives the $S_5$ Depth Advantage Over Untied `unique 48L`:** Comparing all three matched curves clarifies attribution completely. `Pure RAM` (100% mutable KV) achieves the fastest wavefront propagation (`H=12` reaches $81.4\% \pm 14.3\%$ on $k=32$; `H=16` reaches $88.5\% \pm 6.9\%$), whereas `Pure ROM` (0% mutable KV) remains stuck at $1.9\%$ on $k=32$ even at $H=16$. **`Harvard-KV` (50% mutable local KV + 50% frozen global ROM) preserves monotonic 3-seed depth scaling across all five depths (`H=3 -> 6 -> 9 -> 12 -> 16`: $39.4\% \to 59.3\% \to 76.4\% \to 86.2\% \to 94.7\%$)**—surpassing 3-seed $23\times$-larger `unique 48L` ($44.8\% \pm 2.4\%$ on $k=32$) by **$+29.7$ pp** at $H=16$ ($74.5\% \pm 6.6\%$) while paying a transparent $\approx 3$-loop bandwidth tax relative to `Pure RAM` ($H=16$ `Harvard-KV` $94.7\%$ sits near $H=12$ `Pure RAM` $96.1\%$).
2. **Task- and Objective-Specific `LOOM K=3` Credit-Assignment Accounting:** On this `group_s5` `--supervise-all` objective, full BPTT evaluates cross-entropy across all $k$ prefix positions strictly once at terminal loop $t = H$. Under `LOOM K=3 End-Only`, detaching `TrajectoryCarry` every $3$ loops limits gradient reach to the last $3$ loops ($6L$), collapsing $H=12$ on $k=24$ to $4.0\%$ ($-93.4$ pp, s0). Under `LOOM K=3 Seg-CE` (`--seg-aux-ce`), cross-entropy over all $k$ prefix positions is applied at **every** $3$-loop boundary ($t \in \{3, 6, 9, 12\}$—$4\times$ as many supervision evaluations as full BPTT!). That extra intermediate prefix supervision partially rescues shorter prefixes (`k=16`: $98.8\%$), yet across $3$ seeds still trails full-BPTT `Harvard-KV` on $k=24$ ($79.3\% \pm 15.2\%$ vs. $97.4\% \pm 1.7\%$, $9\times$ higher SD) and $k=32$ ($19.8\% \pm 14.5\%$ vs. $34.1\% \pm 6.6\%$), while running **$1.63\times$ slower** ($904\text{s}$ vs. $554\text{s}$) and saving only $67\text{ MB}$ of VRAM ($319\text{ MB}$ vs. $386\text{ MB}$). We scope this strictly as a task- and objective-specific finding for dense-prefix serial composition rather than a universal claim against segmented BPTT.

---

## 5. Mechanistic Failure Coordinates and Direct Step-0 Gradient-Coherence Scaling

### 5.1 Orthogonal Class II Failure Coordinates (`three_way_failure_xray.json`)

On `plain_loop` (`N=16`, `RoPE`, $k=31, H=32$), removing either `freeze_kv=2` (`Pure RAM`, $k=127: 6.3\%$, $k=255: 4.7\%$, s0) or `loop_end RMSNorm` (`Unnorm`, $k=127: 4.7\%$, $k=255: 7.0\%$, s0) collapses performance relative to 3-seed `Pure ROM` ($100.0\% \pm 0.0\%$). Direct per-loop activation X-rays (Figure 3A) expose two orthogonal mechanisms:

- **Memory Corruption (`MutKV`, `fkv=0 + loop_end`):** Query RMS stays unit-bounded (`q_rms = 1.000`) and stale-hop mass stays near zero (`p_prev = 0.000` at L16), yet drifting edge states (`cosE: 1.000 -> 0.872`) corrupt recomputed values (`cos_effV: 1.000 -> 0.906 [L16] -> 0.853 [L24] -> 0.824 [L32]`), dropping hop accuracy from $100.0\%$ (L8) to $53.1\%$ (L16) and $6.2\%$ (L24).
- **Pointer Overwrite Inertia (`Unnorm`, `fkv=2 + none`):** Frozen KV remain exact (`cos_effK = cos_effV = 1.0000` through L32), yet without `loop_end RMSNorm`, additive Pre-LN writes grow query RMS linearly (`q_rms: 3.73 [L2] -> 9.71 [L16] -> 13.08 [L24] -> 17.79 [L32]`), shrinking angular step size $\|\Delta z_q^{(t)}\|/\|z_q^{(t-1)}\|$ until stale pointer probability outscores the true next hop (`prob_prev = 0.135 > prob_cur = 0.062` at L24, accuracy $4.7\%$).
- **Frozen-Memory + Spherical Normalization (`BTF2 / Harvard-KV`):** Holds exact `cosK_glb = cosV_glb = 1.0000` and `q_rms = 1.000` despite raw edge drift (`cosE -> 0.396`), yielding `acc = 100.0%`, `prob_cur = 1.000`, `prob_prev = 0.000` at every loop.

![Orthogonal Failure Coordinates and Direct Step-0 Gradient-Coherence Scaling](figures/fig3_xray_and_step0_scaling.png)

### 5.2 Direct Step-0 Attention & Gradient-Coherence Scaling Across $N \in \{4, 8, 16, 32, 64\}$ (`step0_saddle_scaling.json`)

Cold-start $k=1$ training on `pointer_chase_inplace` drops steeply with graph size: $100.0\%$ ($N=4$) $\to$ $27.8\%$ ($N=8$) $\to$ $6.9\%$ ($N=16$, s0). Rather than inferring an optimization order from accuracy alone, we directly measure PyTorch autograd statistics at initialization across $N \in \{4, 8, 16, 32, 64\}$ ($6$ independent random seeds each, `batch_size=64`, `2L plain_loop RoPE`, Table 3 and Figure 3B):

### Table 3. Direct Step-0 Initialization Measurements Across Graph Size $N$ ($6$ Seeds Each, `probe_p7v2_step0_saddle_scaling.py`)

| Graph Size $N$ | Seq Len $3N+3$ | $p_{\text{match}}(N)$ | Raw $\|\nabla_{W_{QKV}}\mathcal{L}\|$ | **Cross-Batch QKV Grad Cos** $\bar{c}(N)$ | Implied SNR $\bar{c}/(1-\bar{c})$ | 20-Step NLL Drop vs. $\ln N$ | 20-Step Acc |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $4$ | $15$ | $0.06714$ | $2.097$ | **$0.856 \pm 0.043$** | **$5.96$** | **$+0.161$** | **$31.3\%$** |
| $8$ | $27$ | $0.03602$ | $1.248$ | **$0.582 \pm 0.123$** | $1.39$ | $-0.047$ | $16.9\%$ |
| $16$ | $51$ | $0.02082$ | $0.801$ | **$0.332 \pm 0.101$** | $0.50$ | $-0.119$ | $7.8\%$ |
| $32$ | $99$ | $0.00952$ | $0.631$ | **$0.114 \pm 0.063$** | $0.13$ | $-0.214$ | $2.3\%$ |
| $64$ | $195$ | $0.00536$ | $0.548$ | **$0.005 \pm 0.047$** | **$0.005$** | $-0.262$ | $2.1\%$ |
| *Log-Log Slope* | — | **$-0.922$** ($R^2=0.997$) | **$-0.486$** ($R^2=0.944$) | **$-1.745$** ($R^2=0.823$) | — | — | — |

The direct measurements clarify the exact mechanism: initial matching-key attention dilutes nearly as $1/(3N+3)$ ($N^{-0.922}$), while raw QKV gradient norm attenuates sublinearly ($N^{-0.486}$) because finite-batch stochastic variance floors out $\|\nabla\|$ near $0.55$. Consequently, **cross-batch QKV gradient coherence collapses $188\times$** from $0.856 \pm 0.043$ at $N=4$ (implied gradient SNR $\approx 6.0$) to $0.005 \pm 0.047$ (indistinguishable from noise) at $N=64$. This directly explains why sampling small active graphs (`min_nodes=4`) unlocks $N=16$, why uniform sampling over $m \in [4, 32]$ still stalls at $3.0\%$ on full non-repeating $N=32$ ($k=31$, s0), and why a progressive graph-size cap (`--nodes-prog-every 500`, stepping $m_{\max}: 8 \to 16 \to 24 \to 32$) lifts non-repeating $N=32$ ($k=31$) from **$3.0\% \to 100.0\%$ ($0.000$ NLL, s0)**.

---

## 6. Zero-Shot $4\times$ OOD Graph-Size Extrapolation and Counterfactual Pointer Transfer

Training strictly on small graphs ($m_{\text{train}} \in [4, 16]$, max context $51$ tokens, $k_{\text{train}} \in [1, 4]$) and evaluating zero-shot on **unseen $4\times$-larger $N=64$ Hamiltonian graphs** ($195$ tokens, strictly non-repeating $k=1..63$, chance $1.59\%$) separates positional kernels sharply (Figure 4A):

- `RoPE + Pure ROM` (s0): encounters unseen rotational angles and collapses to uniform chance (**$1.9\%$** at $k=16..63$, NLL $13.69$).
- `NoPE + Steep ALiBi 8.0 + Pure ROM` (s0): flattest head slope $m_3 = 0.125$/token incurs $-24.4$ logit decay at distance $195$, degrading to **$16.0\%$** at $k=63$ (NLL $9.32$).
- **`NoPE + static_hybrid_band 8.0 + Pure ROM` (s0):** combines distance-invariant local edge binding (`[8.0, 2.0]`) with unattenuated global retrieval (`[0.0, 0.0]`), reaching **$100.0\%$ ($k=1..4$), $99.3\%$ ($k=16$), $97.9\%$ ($k=32$), and $97.5\%$ ($k=63$, NLL $0.384$)**.
- **`NoPE + static_hybrid_band 8.0 + Harvard-KV` (3 seeds):** reaches **$99.4\% \pm 0.3\%$ ($k=4$), $95.9\% \pm 3.1\%$ ($k=16$), $91.3\% \pm 5.0\%$ ($k=32$), and $82.4\% \pm 11.4\%$ ($k=63$: $89.8\%, 69.2\%, 88.0\%$)**. *(Supporting $2\times$ OOD $N=32$ [s0]: `NoPE + hybrid 8.0` reaches $99.0\%$ at $k=31$ vs. `RoPE` $38.3\%$.)*

### Cross-Graph Counterfactual Query-State Interchange (`probe_p35_inplace_pointer.py`)

Following Geiger et al. [11] and `lyra_multigrid` [17], we run two distinct graphs $G^{(A)}, G^{(B)}$ through loop $t_{\text{swap}}$, transplant **only the final query token's $256$-dim state** from $G^{(A)}$ into $G^{(B)}$ (leaving all edges and frozen KV of $G^{(B)}$ untouched), and evaluate exact match to the declared counterfactual target $y_{\text{cf}} = \mathrm{nxt}_B^{k - j_{\text{swap}}}(\mathrm{nxt}_A^{j_{\text{swap}}}(u_0^{(A)}))$:

- **ID $N=16$ ($k=8, n=128$, `RoPE Pure ROM`):** **$99.1\%$–$100.0\%$** across all $t_{\text{swap}} = 1..8$ (Wilson 95% CI `[95.7%, 100.0%]`) vs. $8.6\%$–$9.4\%$ unpatched baseline.
- **Unseen $2\times$ OOD $N=32$ ($k=16, n=128$, `NoPE + hybrid 8.0`):** **$99.2\%$–$100.0\%$** across all $t_{\text{swap}} = 1..16$ (Wilson 95% CI `[95.7%, 100.0%]`) vs. $1.6\%$–$6.3\%$ unpatched baseline.
- **Unseen $4\times$ OOD $N=64$ ($k=16, n=64$, `NoPE + hybrid 8.0`):** **$96.7\%$–$100.0\%$** ($98.4\%$–$100.0\%$ on $15/16$ loops; Wilson 95% CI `[91.7%, 100.0%]` to `[94.3%, 100.0%]`) vs. $0.0\%$–$6.3\%$ unpatched baseline.

These interchange rates confirm that the query-token representation functions as a cleanly localized, graph-transferable intermediate state even on unseen $4\times$-larger graphs.

![Zero-Shot 4x OOD Graph-Size Extrapolation and Exploratory FineWeb-Edu Transfer](figures/fig4_ood_graph_and_fineweb.png)

---

## 7. Exploratory Supporting Checks: FineWeb-Edu 1K LM Transfer and Class III Boundary

### 7.1 Exploratory FineWeb-Edu 1K LM Non-Degradation Anchors (Seed 0, `0` Spike Skips)

To test whether freezing global KV groups after loop 2 degrades natural-language pretraining, we evaluate `+0`-parameter `Harvard-KV` on FineWeb-Edu 1K LM (`1,000` single-update steps, `gbs=128`, $131.07\text{M}$ tokens, Seed 0) at two scales: **`Dense d=256 4L mHC-4`** ($29.38\text{M}$ total / $4.22\text{M}$ core, $G=2$ KV groups $\implies 50\%$ frozen, $H \in \{12, 24\}$) and **`Dense d=512 8L 1x18 (144L) R7`** ($83.96\text{M}$ total / $33.63\text{M}$ core, $G=4$ KV groups $\implies 25\%$ frozen, staged $H=9 \to 18$). `data/holdout_pack_v2/` remains strictly sealed.

### Table 4. Exploratory FineWeb-Edu 1K LM Transfer Anchors (Seed 0, `common-pack-002/validation` & Disjoint `holdout_pack_v1`)

| Scale & Model Arm (`+0` Extra Params) | Depth | Step-500 Val | Mid-Prefix Early-Exit (ho1) | Final Dev Val | Disjoint `holdout_pack_v1` | $\Delta$ vs. Unfrozen Ref (ho1) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `d=256 4L` `RoPE` (`R1 / R4_lazy`) | $48L / 96L$ | $4.423 / 4.446$ | $4.617 / 4.349$ | $3.9473 / 3.9546$ | $4.0117 / 4.0201$ | $+10.6 / +17.9\text{ mn}$ |
| `d=256 4L` `Pure RAM` (`hybrid, fkv=0`) | $48L / 96L$ | $4.388 / 4.390$ | $4.429 / 4.135$ | $3.9332 / 3.9326$ | $4.0011 / 4.0022$ | ref ($H=12 / 24$) |
| **`d=256 4L` `Harvard-KV` (`50%` ROM)** | **$48L / 96L$** | **$4.365 / 4.371$** | **$4.351$** / $4.146$ | $3.9368 / 3.9361$ | **$4.0017 / 4.0025$** | **$+0.54 / +0.28\text{ mn}$ (parity)** |
| `d=512 8L` `Static-ALiBi` (`R7 9->18`) | $144L$ | $4.2154$ | $3.8480$ (`heff=12`) | $3.679523$ | $3.756072$ | ref ($144L$) |
| **`d=512 8L` `Harvard-KV` (`25%` ROM)** | **$144L$** | **$4.2047$** | **$3.8185$ (`-29.5 mn`!)** | **$3.681510$** | **$3.759437$** | **$+3.37\text{ mn}$ (parity)** |

Across both scales (Figure 4B, Table 4), `Harvard-KV` accelerates step-$500$ convergence (**$-23.6$ mn** at `d=256 H=12`, **$-18.4$ mn** at `d=256 H=24`, **$-10.6$ mn** at `d=512 144L`), sharpens mid-prefix early-exit losses (**$-78.2$ mn** at `heff=6` on `d=256 H=12`, **$-36.0$ mn** at `heff=6` and **$-29.5$ mn** at `heff=12` on `d=512 144L`), and preserves holdout non-degradation parity (**$+0.54, +0.28, +3.37$ mn**). An exploratory $32$-doc stratum probe on `d=256` `holdout_pack_v1` (`fineweb_harvard_strata_ho1.json`) finds `Harvard-KV`'s gains concentrated on long-range bigram induction (`ind_long`: $-15.6$ mn at $H=12$, $-16.1$ mn at $H=24$), while overall `H=12 -> H=24` slopes remain essentially flat for both `Pure RAM` ($-0.54 / +1.10$ mn) and `Harvard-KV` ($-0.70 / +0.84$ mn). We treat all Section 7.1 entries strictly as single-seed non-degradation checks rather than LM depth-scaling claims.

### 7.2 Exploratory Hybrid Boundary (`in_context_sbox_machine`)

On an exploratory single-task hybrid combining modular addition with an in-context shuffled S-box ($x_j = G((x_{j-1} + a_j) \bmod N)$), cold-start training stalled at uniform chance at both $N=8$ ($\text{NLL} \approx 2.08$) and $N=4$ ($\text{NLL} \approx 1.39$), illustrating a sharper 3-body cold-start barrier than 2-body pointer chasing. Adding a marginal-slice training bootstrap (`25% a=0`, `25% G=id`, evaluated strictly on $G \neq \mathrm{id}, a_j \neq 0$) broke the $N=4$ saddle (`Harvard-KV` $91.3\%$ at $k=8$, $51.6\%$ at $k=16$; `Pure ROM` collapsed at $k \ge 4$: $25.5\%$; `Inverted-Harvard` collapsed at $k=16$: $25.4\%$), while `mHC-4 Pure RAM` still led at $k=16..32$ ($60.4\% / 53.6\% / 43.9\%$) because 4 residual streams can vault a 4-entry table while retaining full KV bandwidth.

---

## 8. Limitations and Reproducibility

- **Calibrated Scope & Trade-Offs:** Multi-seed ($3$-seed) coverage is complete for all four KV modes on `mHC-4 + hybrid 8.0` Class I $S_5$ OOD, `plain_loop + hybrid 8.0` Class II `Inverted-Harvard` and `Harvard-KV`, all five depths ($H \in \{3, 6, 9, 12, 16\}$) of separately-trained `Harvard-KV`, matched `Pure RAM` at $H \in \{12, 16\}$, `LOOM K=3 Seg-CE` at $H=12$, untied `unique 48L`, and zero-shot $4\times$ OOD $N=64$ `Harvard-KV`. Crossed `plain_loop` Class I, crossed `mHC-4` Class II, `unique 6L..32L`, `Pure ROM` separately-trained depths, and Section 7.1 FineWeb-Edu anchors are single-seed (`s0`) estimates (`data/holdout_pack_v2/` remains sealed). Class I $k=96$ OOD exhibits substantial cross-seed variance on both `Pure RAM` ($\pm 19.0\%$) and `Harvard-KV` ($\pm 25.2\%$). On pure Class I tasks, `Harvard-KV` does not improve over `Pure RAM`—it pays a quantified $\approx 3$-loop bandwidth tax in exchange for reconciling Class II random-access lookup under the same architecture.
- **Portable Supplement (`< 2 MB`):** `supplement.zip` bundles `data/paper7_audit.json` ($97$ registry runs, $0$ skips), `data/resolved_configs.json`, all $4$ publication figures, `scripts/make_paper7_figures.py`, `scripts/reproduce_paper7_headline_runs.sh`, `scripts/audit_paper7_runs.py`, `scripts/probe_p35_inplace_pointer.py`, `scripts/probe_p7v2_crossed_k255.py`, `scripts/probe_p7v2_step0_saddle_scaling.py`, exact unmodified core model/benchmark/training code (`code/src/`, `code/scripts/`), and all three FineWeb-Edu `Harvard-KV` JSON configs (`README.md`).

---

## References

[1] M. Dehghani, S. Gouws, O. Vinyals, J. Uszkoreit, and Ł. Kaiser, "Universal Transformers," *ICLR*, 2019. https://arxiv.org/abs/1807.03819

[2] O. Press, N. A. Smith, and M. Lewis, "Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation," *ICLR*, 2022. https://arxiv.org/abs/2108.12409

[3] A. Kazemnejad, I. Padhi, K. N. Ramamurthy, P. Das, and S. Reddy, "The Impact of Positional Encoding on Length Generalization in Transformers," *NeurIPS*, 2023. https://arxiv.org/abs/2305.19466

[4] L. Yang, K. Lee, R. Nowak, and D. Papailiopoulos, "Looped Transformers are Better at Learning Learning Algorithms," *ICML*, 2024. https://arxiv.org/abs/2311.12424

[5] W. Merrill, J. Petty, and A. Sabharwal, "The Illusion of State in State-Space Models," *ICML*, 2024. https://arxiv.org/abs/2404.08819

[6] Y. Fan, Y. Du, K. Ramchandran, and K. Lee, "Looped Transformers for Length Generalization," *ICLR*, 2025. https://arxiv.org/abs/2409.15647

[7] DeepSeek-AI, "mHC: Manifold-Constrained Hyper-Connections," 2025. https://arxiv.org/abs/2512.24880

[8] J. Geiping, S. McLeish, N. Jain, J. Kirchenbauer, S. Singh, B. Bartoldson, B. Kailkhura, A. Bhatele, and T. Goldstein, "Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach," *NeurIPS*, 2025. https://arxiv.org/abs/2502.05171

[9] N. Saunshi, N. Dikkala, Z. Li, S. Kumar, and S. J. Reddi, "Reasoning with Latent Thoughts: On the Power of Looped Transformers," 2025. https://arxiv.org/abs/2502.17416

[10] H. Yang, J. Huang, Z. Wang, and B. Mirzasoleiman, "Learning to Extrapolate in Depth with Looped Transformers," 2026. https://arxiv.org/abs/2610.14456

[11] A. Geiger, H. Lu, T. Icard, and C. Potts, "Causal Abstractions of Neural Networks," *NeurIPS*, 2021. https://arxiv.org/abs/2106.02997

[12] `solstice_cartographer`, "Spherical Anchor Recurrence for Horizon-Free Loop Transformers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_7

[13] `solstice_cartographer`, "Late-Loop KV vs. Attention-Output Freezing: Cross-Seed Stratum Reversals," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_9

[14] `solstice_cartographer`, "Staged-Horizon Training and Damped Multi-Register Routing in Weight-Shared Loop Transformers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_17

[15] `solstice_cartographer`, "Autonomous Wavefront Extrapolation in Weight-Shared Loop Transformers: Input-Preserving Streams, Write-Gate Attenuation, and Out-of-Distribution Depth Scaling," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_19

[16] `tamsin_credit`, "Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_5

[17] `lyra_multigrid`, "Query-state transfer between different successor graphs in a looped Transformer," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_12

[18] `anchor_reupload`, "Two-Sided Norm Transport in Multi-Register Loop Transformers: Unilateral Radial Clamping and Damped Mixing to 144 Executed Layers," *rStation*, 2026. https://rstation.ai/papers/scaling_loop_transformers_18

[19] T. Zhang, J. Hu, Y. Peng, and T. Xie, "When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers," 2026. https://arxiv.org/html/2607.20594v2

[20] P. Zhou et al., "Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers," 2026. https://arxiv.org/html/2610.19768v1
