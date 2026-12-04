## 1. Introduction

Single-GPU parameter-efficient fine-tuning (LoRA SFT) of modern 30B-parameter hybrid transformers spans a wide operational phase space across sequence lengths ($S \in \{1\text{k}, 2\text{k}, 4\text{k}, 8\text{k}, 16\text{k}, 32\text{k}\}$) and batch sizes ($B \in [1, B_{\max}]$). Short shapes are launch- and optimizer-bound, intermediate shapes saturate dense GEMMs and normalization bandwidth, and long-context or large-batch shapes collide with GPU HBM capacity, forcing selective activation rematerialization or host offloading.

Architectures that adopt **sandwich normalization**—applying RMSNorm both before each sub-layer and immediately after each sub-layer prior to residual addition, as in Gemma 2/3 [11] and Muse Glimmer 30B—amplify this capacity wall. Each decoder layer evaluates two post-norms:
$$h_{\mathrm{mid}} = h_{\mathrm{in}} + \mathrm{RMSNorm}(u_{\mathrm{attn}}) \odot (c + w_{\mathrm{post,attn}}), \qquad h_{\mathrm{out}} = h_{\mathrm{mid}} + \mathrm{RMSNorm}(u_{\mathrm{mlp}}) \odot (c + w_{\mathrm{post,mlp}}),$$
where $u_{\mathrm{attn}}$ (`o_proj` output) and $u_{\mathrm{mlp}}$ (`down_proj` output) are full hidden-width BF16 tensors ($[N, H]$) and $c \in \{0, 1\}$ is the architecture's scale offset ($c = 1$ in Muse Glimmer and Gemma 2/3). Standard autograd retains both $u_{\mathrm{attn}}$ and $u_{\mathrm{mlp}}$ solely for post-norm backpropagation. For Muse Glimmer 30B ($L = 52$, $H = 6656$), these two tensors alone consume $4 L H = 1.384\,\text{MiB/token}$—**$21.125\,\text{GiB}$ at $N = 16{,}384$ and $42.25\,\text{GiB}$ at $N = 32{,}768$**.

Prior work relieves activation memory in LoRA fine-tuning by recomputing projections (`gate_up`, `attn`, or full layers) [5, 6], bounding cross-entropy workspace [7], or streaming activations over PCIe with ownership-safe staging and slot-reuse scheduling [8, 10]. We introduce a complementary, purely algebraic mechanism—**Guarded Algebraic Residual Inversion for Sandwich Post-Norms**—and analyze its numerical properties and structural effect on selective recomputation:

1. **Zero-GEMM, Zero-PCIe Post-Norm Input Elimination:** RMSNorm's backward Jacobian depends on $u$ only through its forward inverse-RMS scalar $r = \mathrm{rstd}(u)$ ($4\,\text{B/token}$) and normalized vector $\hat{u} = r u$. Although real-valued RMSNorm with $\epsilon > 0$ is formally invertible from $\hat{u}$ alone via $u = \sqrt{\epsilon / (1 - q)}\,\hat{u}$ ($q = \|\hat{u}\|_2^2 / H < 1$), we show this inverse is catastrophically ill-conditioned for $\epsilon = 10^{-8}$ and destroyed by BF16 rounding, making retention of FP32 $r$ numerically essential. Whenever post-norm weights are frozen and bounded away from $-c$, $\hat{u}$ is algebraically recoverable from $(h_{\mathrm{out}} - h_{\mathrm{in}})/(c + w_{\mathrm{post}})$ using residual endpoints already retained by adjacent pre-norms and checkpoint boundaries, eliminating both $u_{\mathrm{attn}}$ and $u_{\mathrm{mlp}}$ with zero additional tensor lifetimes.
2. **Numerical Analysis, Autograd Safety, and Spectral-Norm Restoration:** We characterize the explicit BF16 residual-cancellation failure mode along $m = \hat{u}$, document a PyTorch `SavedVariable` view-mutation decoupling pitfall fixed by non-view output allocation, and introduce a 2-op **unit-RMS ball projection** over true $H$ channels restoring $0 \preceq I - \frac{1}{H}\hat{u}\hat{u}^\top \preceq I$. We audit fidelity across fixed-weight gradients, 5-step training trajectories, and official 25-step exact-vs-exact stock repeatability controls across nine H200/B200 shapes.
3. **Inversion-Induced Pareto Frontier Reversal:** Eliminating `o_proj_out` (`0.203 GiB/layer` at 16k) shrinks the marginal HBM freed by `mode="attn"` checkpointing by 33% (`0.606 → 0.403 GiB`) at nearly unchanged replay latency (`+6.58 → +6.38 ms` sliding; `+8.14 → +7.86 ms` full), driving `attn` cost up to `15.85` (sliding) and `19.53 ms/GiB` (full) and reversing its ordering against tiled `gate_up` recomputation (`10.95–11.28 ms/GiB`). In a controlled same-container H200 `16384×1` ablation, inversion frees `-13.00 GiB` net (`98.5%` of theoretical max) at fixed plan (`+0.45%` time) and yields `+5.20%` throughput once re-planned (`4,134 → 4,348 tok/s`). Combined with roofline weighting, sub-block transient spike accounting, and balanced uneven batch-axis microbatching (`4096×5 → [2,2,1]`, `4096×8 → [3,3,2]`), official interleaved `compare.py` receipts pass all seven equivalence gates on H200 and B200.

All unmodified official `compare.py` JSON receipts, verbatim GPU validation logs, figures, and a zero-dependency verification script (`verify_paper.py`) are provided in the accompanying supplement.

---

## 2. Related Work and Contribution Boundary

**Normalized-vector backward factorizations and affine inversion.** Yang et al. [1] (Algorithm 3 and Appendix G.2) explicitly formulate the RMSNorm backward Jacobian in terms of the normalized vector $\hat{u}$ and scalar inverse-RMS $r$, and eliminate intermediate storage in memory-sharing backpropagation (MS-BP) by absorbing a *pre-norm*'s affine scale into the immediately following linear projection. In-Place Activated BatchNorm (In-Place ABN) [2] (Section 4) reconstructs normalized activations by inverting affine scaling, $\hat{x} = (y - \beta)/\gamma$, in addition to inverting a strictly bijective pointwise activation (e.g., LeakyReLU). Reversible residual networks such as RevNet [3] and Reformer [4] eliminate saved activations by modifying the forward topology into two coupled residual streams trained from scratch.

Our work builds directly on the $(\hat{u}, r)$ backward factorization of [1] and the affine-inversion principle of [2], but addresses a distinct setting—*sandwich post-norms feeding a single-stream residual addition* ($h_{\mathrm{out}} = h_{\mathrm{in}} + \mathrm{RMSNorm}(u)\odot\tilde{w}$) in unmodified pretrained transformers. Here no downstream linear layer can absorb $\tilde{w}$, and $y$ is summed into $h_{\mathrm{in}}$ rather than stored in-place. Our specific new contributions are: (i) reconstructing $\hat{u}$ strictly from already-live residual endpoints $(h_{\mathrm{in}}, h_{\mathrm{out}})$ with zero additional tensor lifetimes; (ii) analyzing the resulting BF16 residual-cancellation failure mode, `SavedVariable` non-view safety contract, and unit-RMS ball projection; and (iii) demonstrating empirically and analytically that post-norm elimination reverses the sub-block selective recomputation frontier (`attn` vs. `gate_up`).

**Selective activation recomputation and single-GPU LoRA systems.** Selective Activation Recomputation [5] and automated graph-level planners such as TapeSAC [6] optimize checkpointing schedules for a fixed per-operator activation footprint. Within the `r/halo_opt_meta` literature on Muse Glimmer 30B, prior papers characterized cross-entropy workspace vs. decoder retention (`halo_opt_meta_1` v2 [7]), shared-buffer LoRA gradient corruption across overlapping graphs (`halo_opt_meta_2` v1 [8]), two-example dominance in BF16 first-gradient variance (`halo_opt_meta_3` v1 [9]), staging-slot reuse deadlines for tile-pipelined host offloading (`halo_opt_meta_4` v1 [10]), and the Hopper-vs-Blackwell Triton–cuBLAS rank-64 LoRA epilogue crossover (`halo_opt_meta_5` v1 [12]). None of these works reconstructs post-norm inputs from residual endpoints; our algebraic mechanism reduces the intrinsic retained decoder footprint before either recomputation or host offloading is invoked.

---

## 3. Guarded Algebraic Residual Inversion

### 3.1 Exact Jacobian Factorization and Numerical Necessity of Retaining $r$

Consider a centered or standard post-norm residual block with input $u \in \mathbb{R}^{N \times H}$, residual stream $h_{\mathrm{in}} \in \mathbb{R}^{N \times H}$, frozen affine parameter $w \in \mathbb{R}^H$, offset $c \in \{0, 1\}$, and effective scale $\tilde{w}_j = c + w_j$:
$$r = \left(\frac{1}{H}\sum_{j=0}^{H-1} u_j^2 + \epsilon\right)^{-1/2}, \qquad \hat{u}_j = r u_j, \qquad y_j = \mathrm{cast}_{\mathrm{bf16}}(\hat{u}_j \tilde{w}_j), \qquad h_{\mathrm{out}} = \mathrm{cast}_{\mathrm{bf16}}(h_{\mathrm{in}} + y).$$
Given upstream gradient $g = \partial \mathcal{L} / \partial h_{\mathrm{out}}$ and $m_j = g_j \tilde{w}_j$, the exact RMSNorm input gradient factors via $(\hat{u}, r)$ (as in [1], Alg. 3):
$$\frac{\partial \mathcal{L}}{\partial u_i} = r \left(m_i - \frac{r^2}{H}\left(\sum_{j=0}^{H-1} m_j u_j\right) u_i\right) = r \left(m_i - \left(\frac{1}{H}\sum_{j=0}^{H-1} m_j \hat{u}_j\right) \hat{u}_i\right). \tag{1}$$

**Why exact FP32 $r$ must be retained despite formal $\epsilon > 0$ invertibility.** In the $\epsilon = 0$ idealization, RMSNorm is strictly scale-invariant and non-invertible. With $\epsilon > 0$, real-valued RMSNorm is formally invertible from $\hat{u}$ alone: writing $q = \frac{1}{H}\|\hat{u}\|_2^2 = \frac{\mathrm{ms}(u)}{\mathrm{ms}(u)+\epsilon} \in [0, 1)$ gives
$$u = \sqrt{\frac{\epsilon}{1 - q}}\,\hat{u}.$$
However, for real post-norms where $\mathrm{ms}(u) \gg \epsilon$ (in Muse Glimmer 30B, `post_norm_eps` $= 10^{-8}$, so $1 - q = O(10^{-8})$), recovering $\|u\|$ from $q$ has relative sensitivity $\partial \ln \|u\| / \partial q = \frac{1}{2(1-q)} \approx 5 \times 10^7$. Under BF16 storage ($\epsilon_{\mathrm{bf16}} \approx 3.9 \times 10^{-3} \gg 10^{-8}$), rounding perturbations routinely yield $q_{\mathrm{bf16}} \ge 1$ (`1 - q = -1.36e-4` in `supplement/verify_paper.py`), causing catastrophic failure. Retaining the forward scalar $r$ in FP32 (`4 B/token`, totaling only `6.50 MiB` across all 104 post-norms at $N = 16{,}384$) eliminates this ill-conditioning completely while Eq. (1) requires only $(r, \hat{u})$.

Whenever $\min_j |\tilde{w}_j| \ge \tau > 0$, we therefore omit saving $u$ and reconstruct $\hat{u}$ in FP32 during backward from the BF16 residual endpoints:
$$\hat{u}_j^{\mathrm{inv}} = \frac{\mathrm{fp32}(h_{\mathrm{out}, j}) - \mathrm{fp32}(h_{\mathrm{in}, j})}{\tilde{w}_j}. \tag{2}$$

### 3.2 Zero-Additional-Lifetime Accounting Across Mixed Checkpoint Modes

Replacing saved $u$ with $(h_{\mathrm{in}}, h_{\mathrm{out}})$ frees memory **if and only if** both endpoints are already alive across the layer's backward boundary:
- **Attention post-norm (fused sandwich `(post_attn_norm + residual) -> pre_ff_norm`):** $h_{\mathrm{in}}$ is already retained by `input_layernorm` / packed `qkvg` pre-norm recomputation; $h_{\mathrm{mid}}$ is already retained by the sandwich kernel itself for `pre_ff_norm` backward and MLP pre-norm recomputation. Because the sandwich backward kernel already loads $h_{\mathrm{mid}}$ into registers, replacing the HBM read of $u_{\mathrm{attn}}$ with $h_{\mathrm{in}}$ adds **zero HBM read traffic**.
- **MLP post-norm (end-of-layer `post_ff_norm + residual`):** $h_{\mathrm{mid}}$ is already retained by the layer's sandwich / MLP; $h_{\mathrm{out}}$ is layer $\ell + 1$'s input, which is retained by layer $\ell + 1$ under **every** checkpoint mode (`none`, `gate_up`, `attn`, `attn+gate_up`, and `full`) or by the final decoder norm for $\ell = L - 1$. Immediately after layer $\ell + 1$ completes backward and drops its reference to $h_{\mathrm{out}}$, layer $\ell$'s end-of-layer post-norm backward executes and drops its reference—extending tensor lifetime by zero layers while adding one HBM read of $h_{\mathrm{out}}$ (`+0.076 ms/layer` at $N = 16{,}384$).

In a mixed checkpoint schedule containing $n_{\mathrm{none}}$ uncheckpointed layers and $n_{\mathrm{attn}} + n_{\mathrm{ag}}$ layers that already checkpoint attention (and hence already omit `o_proj_out`), the net theoretical activation savings at $N$ tokens is
$$\Delta M_{\mathrm{theo}} = \left(2 n_{\mathrm{none}} + 2 n_{\mathrm{gu}} + n_{\mathrm{attn}} + n_{\mathrm{ag}}\right) \cdot 2 N H - 2 L \cdot 4 N,$$
where the final term accounts for retaining FP32 $r$. For our prior H200 `16384×1` plan (`[none=13, attn=8, attn+gate_up=31]`), $\Delta M_{\mathrm{theo}} = (26 + 39) \times 0.203125\,\text{GiB} - 0.00635\,\text{GiB} = 13.197\,\text{GiB}$.

### 3.3 Error Structure, Explicit BF16 Cancellation Counterexample, and Unit-RMS Ball Projection

Let $\delta\hat{u} = \hat{u}^{\mathrm{inv}} - \hat{u}$, which scales as $O\big((\|h\|/\|y\|)\,\epsilon_{\mathrm{bf16}} / |\tilde{w}|\big)$. Substituting $\hat{u}^{\mathrm{inv}} = \hat{u} + \delta\hat{u}$ into Eq. (1), the leading term $r m$ is **exact** (independent of $\hat{u}$), and the error enters purely through the rank-one projection:
$$\delta\left(\frac{\partial \mathcal{L}}{\partial u}\right) = -\frac{r}{H}\left[(m^\top \hat{u})\,\delta\hat{u} + (m^\top \delta\hat{u})\,\hat{u} + (m^\top \delta\hat{u})\,\delta\hat{u}\right]. \tag{3}$$
For generic upstream gradients nearly orthogonal to $\hat{u}$, $|m^\top \hat{u}| / (\|m\|\|\hat{u}\|) = O(H^{-1/2})$, suppressing typical single-layer relative error to $O(10^{-4})$.

**Explicit counterexample (boundary of accuracy).** Equation (3) does *not* imply a uniform worst-case relative error bound. Along the adversarial direction $m = \hat{u}$, exact Eq. (1) cancels to $r \hat{u} (1 - q) = r \hat{u} (\epsilon r^2)$, which can be $O(\epsilon)$ smaller than $r m$. When $\|h_{\mathrm{in}}\| \gg \|y\|$ so that BF16 addition rounds $h_{\mathrm{out}}$ back to $h_{\mathrm{in}}$ (e.g., $\|h_{\mathrm{in}}\| = 2048 \|y\|$ with $\tilde{w} = 1$, reproduced in `supplement/verify_paper.py`), $\hat{u}^{\mathrm{inv}} = 0$ and the inverted backward returns $r m$, yielding $\|\partial\mathcal{L}/\partial u^{\mathrm{inv}}\| / \|\partial\mathcal{L}/\partial u^{\mathrm{exact}}\| \approx 1.16 \times 10^8$. Thus scale guards alone cannot certify accuracy in arbitrary directions; empirical real-loss validation on nonzero LoRA weights is mandatory.

**Unit-RMS ball projection.** For exact $\hat{u}$, $q = \frac{1}{H}\|\hat{u}\|_2^2 < 1$, so the symmetric projection operator $P(\hat{u}) = I - \frac{1}{H}\hat{u}\hat{u}^\top$ satisfies $0 \preceq P(\hat{u}) \preceq I$ (eigenvalues $1$ and $1 - q > 0$). Under BF16 subtraction noise, $\frac{1}{H}\|\hat{u}^{\mathrm{inv}}\|_2^2 > 1$ occurs on roughly half of real tokens (`49.1%–51.1%` across sampled Muse Glimmer depths, max `1.0085`), producing a negative eigenvalue $1 - q_{\mathrm{inv}} < 0$ in $P(\hat{u}^{\mathrm{inv}})$. Adding a 2-op projection onto the unit-RMS ball inside the backward Triton kernel—reducing strictly over true $H$ channels with padded lanes masked to zero—
$$s = \mathrm{rsqrt}\!\left(\max\!\left(\frac{1}{H}\sum_{j=0}^{H-1} (\hat{u}_j^{\mathrm{inv}})^2,\; 1.0\right)\right), \qquad \hat{u}^{\mathrm{cap}} = s \cdot \hat{u}^{\mathrm{inv}}, \tag{4}$$
restores $0 \preceq P(\hat{u}^{\mathrm{cap}}) \preceq I$ on 100% of tokens while preserving exact zero rows ($u = 0, \epsilon > 0 \implies \hat{u}^{\mathrm{inv}} = 0 \implies \partial\mathcal{L}/\partial u = r m$, error `0.000000`).

### 3.4 Safety Guards and the Autograd `SavedVariable` View-Mutation Contract

Inversion activates strictly when: (i) the post-norm weight is frozen (`not w.requires_grad`), (ii) no post-norm dropout or residual multiplier alters $h_{\mathrm{out}} = h_{\mathrm{in}} + \mathrm{RMSNorm}(u)\odot\tilde{w}$, and (iii) all entries of $\tilde{w}$ are finite with $\min_j |\tilde{w}_j| \ge \tau = 0.05$. To avoid per-step GPU synchronizations while remaining safe under in-place loads and storage swaps, the guard result is cached on the parameter keyed by `(w._version, w.data_ptr(), offset)`, catching `copy_`/`load_state_dict` via `_version`, `.data = ...` reassignment via `data_ptr()`, parameter replacement via object identity, and offset changes directly.

**Autograd view-mutation pitfall.** During contract testing, we discovered that allocating a 2D output inside `autograd.Function.forward` and returning `out.view(shape)` while calling `ctx.save_for_backward(..., out, ...)` causes PyTorch's `SavedVariable` version check to silently **miss** downstream slice-view mutations (`y[:, :1, :].add_(1.0)`), because returning a view across `Function.apply` decouples the saved 2D tensor's version check from the mutated 3D view. Allocating `out` and `res_mid` directly in their returned non-view `shape` and saving those returned tensors directly (plus contiguous `residual`) restores exact `RuntimeError` version enforcement on both inputs and outputs (minimal standalone PyTorch reproduction in `supplement/verify_paper.py`).

---

## 4. Inversion-Induced Pareto Regime Flip and Adaptive Planning

### 4.1 Algebraic Cause of the Sub-Block Checkpointing Reversal

In a hybrid 3:1 sliding-window ($W = 2048$) / full-attention (NoPE) decoder with fused sub-block checkpoint modes `{"none", "attn", "gate_up", "attn+gate_up", "full"}`, an adaptive controller calibrates live layer memory on Step 1 and greedily assigns per-layer modes minimizing replay latency per GiB freed ($\Delta T / \Delta M$).

Because `mode="attn"` wraps the attention block *including `o_proj` and its post-attention norm*, prior to residual inversion `mode="attn"` frees both attention internals (`q`, `k`, `v`, `attn_out`, `gate_logits`, `LSE`: `0.403 GiB` at $N = 16{,}384$) and `o_proj_out` (`0.203 GiB`), totaling `0.606 GiB`. Once Algebraic Residual Inversion eliminates `o_proj_out` in `mode="none"`, **`mode="attn"` frees only `0.403 GiB`**—a 33.5% reduction in denominator $\Delta M$ (`0.606 / 0.403 = 1.503×`), while its replay latency $\Delta T$ changes negligibly (`+6.58 → +6.38 ms` for L0 sliding; `+8.14 → +7.86 ms` for L3 full, Section 5.3). Consequently, `attn`'s marginal cost $\Delta T / \Delta M$ jumps by $\approx 1.46\times$ (from `10.87` to `15.85 ms/GiB` for sliding and from `13.44` to `19.53 ms/GiB` for full), placing tiled `gate_up` recomputation (`10.95–11.28 ms/GiB`, freeing `1.219 GiB`) decisively cheapest for every layer type. A planner unaware of inversion misranks `attn` ahead of `gate_up`.

### 4.2 Roofline Efficiency Weighting and Sub-Block Peak Transient Heuristic

We update the analytical planner with three targeted changes:
1. **Inversion-aware byte accounting:** Omit $H \cdot \text{elem\_bytes}$ from `raw_attn` whenever `can_invert_post_norm` is active on a layer's post-attention norm.
2. **Roofline replay weighting:** Weight attention projection FLOPs by $\eta_{\text{proj}} = 0.78$ and FlashAttention FLOPs by $\eta_{\text{fa}} = 0.90$ relative to dense MLP GEMMs ($\eta_{\text{mlp}} = 1.0$, calibrated at $640\,\text{TFLOP/s}$ on H200). On the empirically profiled Muse Glimmer depths (`L0` sliding and `L3` full at $N \in \{16\text{k}, 32\text{k}\}$ on H200), this reproduces the measured mode rankings both before and after inversion; its transfer to unmeasured depths and sequence lengths is an analytical model assumption verified end-to-end via the selected H200/B200 plans.
3. **Sub-block peak transient heuristic:** Step-1 calibration observes `backward_peak` under `mode="full"`. Under an approximate lifetime decomposition,
$$M_{\mathrm{peak}}(m) \approx M_{\mathrm{persist}} + \sum_{\ell=0}^{L-1} M_{\mathrm{saved}}(m_\ell) + \max_{\ell} \Delta_{\mathrm{trans}}(m_\ell),$$
where $M_{\mathrm{persist}}$ covers weights, optimizer states, gradients, and steady caching-allocator overhead, $M_{\mathrm{saved}}(m_\ell)$ is the retained activation footprint of layer $\ell$, and $\Delta_{\mathrm{trans}}(m_\ell)$ models the transient recomputation workspace during layer $\ell$'s backward pass. Previously, the planner deducted $\Delta_{\mathrm{trans}}(\text{full})$ (`2.03 GiB` at 16k, `4.07 GiB` at 32k) *only* when all 52 layers were `"none"`, charging a phantom `4.07 GiB` spike at 32k even when zero layers used `"full"`. Bounding $\max_\ell \Delta_{\mathrm{trans}}(m_\ell)$ by the heaviest active sub-block mode—tiled `gate_up` ($\min(1, 8192/N)\cdot\text{gu\_freed} = 0.61\,\text{GiB}$) or sequential `attn` ($\text{attn\_freed} + \text{layer\_in} = 1.21\,\text{GiB}$ at 32k)—is an **approximate lifetime heuristic** assuming non-overlapping sequential sub-block transients and steady allocator reuse (not a formal worst-case allocator bound). Empirically, it predicts live peak allocated HBM within `0.13%–0.70%` across H200/B200 `4k–16k` and B200 `32k` (`2.9%` conservative over-prediction on H200 `32k`).

### 4.3 Balanced Uneven Batch-Axis Microbatching

When $B > 1$ exceeds the all-`"none"` budget, splitting a logical batch along the batch axis with a shared full-batch shifted valid-token denominator (`logical_num_items`) is **algebraically equivalent** to full-batch training provided loss reduction is a sum of per-token losses divided by `logical_num_items` and no cross-example dependencies (such as BatchNorm) are present; **BF16 numerical closeness** additionally requires stateless per-element dropout indexing (so microbatching preserves dropout masks per token) and tolerates non-associative BF16 gradient accumulation across slices.

Restricting candidate microbatch sizes $d$ to exact divisors of $B$ strands prime batch sizes like `4096×5` at $d = 1$ (5 slices/step). Evaluating all $d \in \{B, \dots, 1\}$ unlocks uneven splits (`4096×5 → [2, 2, 1]`, B200 `4096×8 → [3, 3, 2]`). Using the balanced tiebreaker `(not fits, total_overhead, n_slices, rem != 0, d)` prevents preferring uneven `[5, 3]` (`122.0 GiB`) over balanced `[4, 4]` (`109.1 GiB`) on `2048×8` when slice counts and replay costs tie, while caching plans per `(N, S, safety_tighten)` and tracking `_step_max_shape` avoids repeated allocator flushes and watchdog mis-targeting on trailing remainder slices.

---

## 5. Empirical Evaluation

### 5.1 Experimental Setup and Provenance

All experiments evaluate single-GPU BF16 LoRA SFT ($r = 64, \alpha = 128$, 7 projections × 52 layers = 728 trainable BF16 tensors, 383.4M trainable parameters, `AdamWBF16`, FlashAttention-3 on NVIDIA H200 `139.8 GiB`, FlashAttention-4 on NVIDIA B200 `178.4 GiB`) of `meta-models/Muse-Glimmer-30B` (`rev 1297fd7dfeac`) on `cuda 13.0 / ngc_pytorch 26.03 / torch 2.11.0+cu130 / transformers 5.24.1`. Official A/B benchmarks use unmodified `compare.py` (`kit_modified = false`) against pinned base commit `2e91de0e3aab` with 3 interleaved repeats per side after 2 discarded warmups, checking all seven equivalence gates (`finite_loss`, `batch_digests`, `order`, `data`, `step1_loss`, `loss_band`, `loss_mean`).

**Receipt commit provenance.** `receipts/stage5_h200_ab4.json` (`17:19–18:34 UTC`) ran on the formatted Stage-5 working tree prior to committing (`head.commit = 7a48bc26`, `modified = true`, `changes_sha256 = d01507a7...`), concurrent with `logs/stage5_cpu_fix_stdout.log` (`17:20 UTC`: `ruff check`, `ruff format --check` `6 files already formatted`, `41/41` CPU unit tests passing). That exact working tree was committed unchanged at `18:35:33 UTC` as `742fb963`; `receipts/stage5_b200_ab5.json` (`18:36–19:41 UTC`) ran directly on `742fb963` (its `changes_sha256 = 5e784d0b...` matches the clean-commit container upload hash seen on historical parent receipts `h200_12pt_part1_b1.json`, `h200_12pt_part2_bmax.json`, and `b200_verify_4pt.json`). All receipts, verbatim logs, and `verify_paper.py` are bundled in the supplement.

### 5.2 Numerical Fidelity: Separated Fixed-Weight, Trajectory, and Repeat-Span Controls

**Pretrained weights and single-layer backward accuracy vs. FP8.** Auditing all 52 layers of Muse Glimmer 30B confirms zero small scales: $\min|1 + w_{\mathrm{post,attn}}| = 0.11328$ and $\min|1 + w_{\mathrm{post,ff}}| = 0.19141$ (`0` channels $< 0.05$). Across six sampled depths (`L0, L6, L12, L25, L38, L51`, both `post_attn` and `post_ff`, `logs/probe_stage5_physics_stdout.log`), residual inversion achieves single-layer backward relative $L_2$ error `4e-5 – 3.4e-4` ($\cos = 1.000000$ on all 12 branches)—2–7× more accurate than FP8 per-row (`2.9e-4 – 4.5e-4`) on all 12 branches and more accurate than FP8 block-128 (`1.8e-4 – 3.9e-4`) on 11 of 12 branches, while requiring zero extra activation storage (**Figure 2a**).

![Figure 2: Single-layer post-norm backward error vs FP8 across 6 depths and official 25-step loss difference vs exact stock 3-repeat span across 9 H200/B200 shapes](supplement/fig2_numerical_fidelity.png)

**Separated Experiment A — Fixed-weight single-step LoRA gradient fidelity (`dropout = 0`, identical forward loss).** To isolate backward approximation error when $B = 0$ (Step 1) and when $B \ne 0$ (Step 5) without trajectory divergence, we first ran the exact arm for 5 steps on canonical `4096×1` Rows 0–4 to obtain Step-1 weights $W_1$ and Step-5 weights $W_5^{\mathrm{exact}}$. Holding weights, batch inputs, forward kernels, and `lora_dropout = 0.0` strictly identical across all three arms (so forward loss difference is identically **`0.000000`**), we evaluated single-step backward gradients across all 728 BF16 LoRA tensors (`logs/val_stage5_inv4_stdout.log`, lines 408–425):

| Fixed-Weight Arm (All 728 BF16 LoRA Tensors, $\Delta\mathcal{L}_{\mathrm{fwd}} \equiv 0$) | Batch & Weight State | Median rel $L_2$ | p99 rel $L_2$ | Max rel $L_2$ | Min $\cos$ | Worst Tensor (`language_model.layers...`) |
|---|---|---:|---:|---:|---:|---|
| Uncapped inv vs. exact | Row 0, $W_1$ ($B = 0$) | 0.00125 | 0.01637 | 0.01924 | 0.999817* | `14.self_attn.k_proj.lora_B` |
| **Unit-RMS cap** vs. exact | Row 0, $W_1$ ($B = 0$) | 0.00125 | 0.01749 | 0.02055 | 0.999798* | `14.self_attn.k_proj.lora_B` |
| Uncapped inv vs. exact | Row 4, $W_5^{\mathrm{exact}}$ ($B \ne 0$) | 0.00780 | 0.02404 | 0.03625 | 0.999442 | `6.self_attn.v_proj.lora_A` |
| **Unit-RMS cap** vs. exact | Row 4, $W_5^{\mathrm{exact}}$ ($B \ne 0$) | **0.00777** | **0.01912** | **0.02836** | **0.999588** | `8.self_attn.q_proj.lora_A` |

*\*Min cosine over the 364 nonzero `lora_B` gradients at $W_1$; all 364 `lora_A` gradients are identically zero when $B = 0$.*

*Scope & repeatability disclosure.* Two caveats apply to Experiment A: (i) the archived validation run printed summary quantiles and the top-3 worst tensors rather than exporting a 728-row table, and (ii) no standalone same-weight `exact-vs-exact` 728-tensor gradient repeat pass was recorded prior to our shared compute pause. Given documented BF16 gradient non-determinism in this model [9], the observed single-pass reduction at $W_5^{\mathrm{exact}}$ (`0.03625 → 0.02836`, `-21.8%`) is consistent with restoring $0 \preceq P(\hat{u}^{\mathrm{cap}}) \preceq I$ (Eq. 4), but should not be interpreted as a statistically replicated multi-seed separation above BF16 repeat noise.

**Separated Experiment B — Independent 5-step AdamW trajectory evolution from identical $W_0$.** Running three independent 5-step `AdamWBF16` trajectories from identical $W_0$ on canonical `4096×1` Rows 0–4 (`dropout = 0.0`, `logs/val_stage5_inv4_stdout.log`, lines 405–407 & 426–428) shows bit-identical Step-1 forward loss (`1.068507`) across all three arms and small cumulative drift through Step 5:

| Arm (5-Step Independent Trajectory from $W_0$) | Step 1 Loss (`|\Delta|`) | Step 2 Loss (`|\Delta|`) | Step 3 Loss (`|\Delta|`) | Step 4 Loss (`|\Delta|`) | Step 5 Loss (`|\Delta|`) | Mean $|\Delta\mathcal{L}_{1..5}|$ |
|---|---:|---:|---:|---:|---:|---:|
| Exact (`INV=False`) | 1.068507 (0) | 0.901747 (0) | 0.658215 (0) | 0.678254 (0) | 1.144702 (0) | — |
| Uncapped inv (`INV=True`) | 1.068507 (0.000000) | 0.901563 (0.000184) | 0.657677 (0.000538) | 0.678689 (0.000435) | 1.143623 (0.001079) | 0.000447 |
| **Unit-RMS cap** (`INV=True`) | 1.068507 (0.000000) | 0.901837 (0.000090) | 0.657240 (0.000975) | 0.678268 (0.000014) | 1.144238 (0.000464) | **0.000309** |

**Local 5-depth per-token `d_x` tail audit.** Evaluating real Step-5 backward gradients on all 4,096 tokens of `post_ff` at five sampled depths (`L0, L12, L25, L38, L51`; `20,480` token-layer evaluations) yields `mean_sq > 1.0` on `49.1%–51.1%` of tokens (max `1.0085`), median per-token relative error `0.00015–0.00050`, p99.9 `0.00070–0.00150`, and local sample maximum `0.00176` (`L51`). This five-depth audit checks local tail behavior on `post_ff` and does not establish a global bound across all 52 layers or `post_attn` branches.

**Official 25-step exact-vs-exact stock repeatability control (all 9 H200/B200 shapes).** Every official `compare.py` receipt executes three identical launches of unmodified stock `2e91de0e3aab` and three identical launches of our Stage-5 candidate (`25` steps each, full BF16 training with standard `lora_dropout = 0.05`). Computing the **exact-vs-exact stock repeat span** ($\max - \min$ of `loss_mean` across the 3 unmodified stock repeats) provides a direct empirical repeatability reference (**Figure 2b**):

| GPU & Official Shape | Stock 3-Repeat Span (`max - min`) | Stage-5 3-Repeat Span (`max - min`) | `|head_mean - base_mean|` | `% of compare.py Tol` | `< Stock Span?` |
|---|---:|---:|---:|---:|:---:|
| H200 `4096×1` | 0.000350 | 0.000863 | 0.000468 | 10.9% | No (`< head_span`) |
| H200 `2048×8` | 0.001140 | 0.000882 | 0.001974 | 44.0% | No *(tighter than `7a48bc26`'s `0.002593`)* |
| H200 `4096×5` | 0.001224 | 0.001706 | 0.000674 | 15.3% | **Yes** |
| H200 `16384×1` | 0.000151 | 0.001119 | 0.000504 | 11.4% | No (`< head_span`) |
| B200 `1024×1` | 0.002584 | 0.001562 | **0.000050** | 1.3% | **Yes (52× smaller)** |
| B200 `4096×1` | 0.000578 | 0.000516 | 0.000690 | 16.1% | No |
| B200 `16384×1` | 0.001863 | 0.000469 | **0.000404** | 9.1% | **Yes (4.6× smaller)** |
| B200 `32768×1` | 0.000450 | 0.000665 | **0.000064** | 1.5% | **Yes (7.0× smaller)** |
| B200 `4096×8` | 0.000270 | 0.001423 | **0.000138** | 3.1% | **Yes (2.0× smaller)** |

On **5 of 9** official shapes, Stage 5's 25-step mean loss difference against stock Halo is strictly **smaller than stock Halo's own 3-repeat BF16 variance** (and smaller than `max(base_span, head_span)` on **7 of 9**), with zero `loss_band` outliers on every repeat.

---

### 5.3 Mode-Order Reversal (Multi-Run Uncertainty) and Controlled Incremental Ablation

**Pre-inversion ordering uncertainty across independent H200 runs.** Across three independent H200 runs at $N = 16{,}384$ (`logs/probe_stage5_physics_stdout.log`, `logs/probe_stage5_p34_stdout.log`, `logs/val_stage5_inv4_stdout.log`) and two independent H200 runs at $N = 32{,}768$, `L0` sliding attention is cheaper than `gate_up` in **3/3** runs at `16k` (narrow margin: `10.66 ± 0.34` vs. `11.29 ± 0.50 ms/GiB`) and decisively cheaper in **2/2** runs at `32k` (`9.86 ± 0.13` vs. `11.11 ± 0.23 ms/GiB`, `-11.2%`), while `L3` full attention is already more expensive than `gate_up` at both lengths (**Figure 1b**):

| Pre-Inversion (`INV=False`) H200 Regime | Mode | Individual Runs (`ms/GiB`) | Mean ± SD (`ms/GiB`) | Freed (GiB) |
|---|---|---|---:|---:|
| L0 sliding, $N = 16{,}384$ ($n = 3$) | `attn` | `[10.27, 10.84, 10.87]` | **10.66 ± 0.34** | 0.606 |
| L0 sliding, $N = 16{,}384$ ($n = 3$) | `gate_up` | `[11.87, 11.04, 10.97]` | 11.29 ± 0.50 | 1.219 |
| L0 sliding, $N = 32{,}768$ ($n = 2$) | `attn` | `[9.77, 9.95]` | **9.86 ± 0.13** | 1.211 |
| L0 sliding, $N = 32{,}768$ ($n = 2$) | `gate_up` | `[11.27, 10.94]` | 11.11 ± 0.23 | 2.438 |
| L3 full, $N = 16{,}384$ ($n = 3$) | `attn` | `[15.57, 14.65, 13.44]` | 14.55 ± 1.07 | 0.606 |
| L3 full, $N = 16{,}384$ ($n = 3$) | `gate_up` | `[11.95, 13.69, 11.38]` | **12.34 ± 1.20** | 1.219 |
| L3 full, $N = 32{,}768$ ($n = 2$) | `attn` | `[20.48, 19.35]` | 19.91 ± 0.80 | 1.211 |
| L3 full, $N = 32{,}768$ ($n = 2$) | `gate_up` | `[11.28, 10.23]` | **10.75 ± 0.74** | 2.438 |

**Same-container `INV=False` vs. `INV=True` mode reversal ($N = 16{,}384$).** Toggling inversion inside the *same* H200 container (`logs/val_stage5_inv4_stdout.log`, lines 437–458) isolates the exact latency and memory shifts (**Figure 1a–b**):

| Layer & Mode ($N = 16{,}384$, Same H200 Container) | `INV=False` Saved (GiB) | `INV=False` $\Delta T$ / Freed (`ms/GiB`) | `INV=True` Saved (GiB) | `INV=True` $\Delta T$ / Freed (`ms/GiB`) |
|---|---:|---:|---:|---:|
| L0 (sliding) `none` | 2.440 | `56.16 ms` baseline | **2.034** (`-0.406`) | `57.17 ms` baseline |
| L0 (sliding) `gate_up` | 1.221 | `+13.37 / 1.219` = `10.97` | **0.815** (`-0.406`) | `+13.75 / 1.219` = **`11.28` (cheapest)** |
| L0 (sliding) `attn` | 1.834 | `+6.58 / 0.606` = **`10.87`** | 1.631 (`-0.203`) | `+6.38 / 0.403` = **`15.85` (+46%)** |
| L0 (sliding) `attn+gate_up` | 0.615 | `+19.93 / 1.824` = `10.93` | 0.412 (`-0.203`) | `+20.06 / 1.621` = `12.37` |
| L0 (sliding) `full` | 0.203 | `+27.37 / 2.237` = `12.24` | 0.203 | `+26.69 / 1.830` = `14.58` |
| L3 (full) `none` | 2.440 | `66.08 ms` baseline | **2.034** (`-0.406`) | `66.43 ms` baseline |
| L3 (full) `gate_up` | 1.221 | `+13.87 / 1.219` = **`11.38`** | **0.815** (`-0.406`) | `+13.35 / 1.219` = **`10.95` (cheapest)** |
| L3 (full) `attn` | 1.834 | `+8.14 / 0.606` = `13.44` | 1.631 (`-0.203`) | `+7.86 / 0.403` = **`19.53` (+45%)** |

Notice that `INV=True` actually measures slightly *lower* raw attention replay deltas (`+6.38` vs. `+6.58 ms` sliding; `+7.86` vs. `+8.14 ms` full), confirming that the `+45%–46%` jump in `ms/GiB` comes purely from removing `o_proj_out`'s `0.203 GiB` denominator—producing a `+40.5%` gap above `gate_up` on sliding layers and `+78.4%` on full layers, far outside single-layer timing variance.

![Figure 1: Inversion-induced Pareto frontier reversal on H200 L0 sliding and multi-run ms/GiB comparison across L0 sliding and L3 full layers](supplement/fig1_pareto_frontier.png)

**Controlled same-container 4-arm whole-step ablation (52 layers + `AdamWBF16`, H200 `16384×1`).** To isolate the exact incremental effect of Residual Inversion and inversion-aware re-planning from all other trainer components on the *same* H200 container (`logs/val_stage5_inv4_stdout.log`, lines 459–463, **Figure 3a**):

| Same-Container Arm (52L + `AdamWBF16`, H200 `16384×1`) | Median Step (ms) | Throughput (tok/s) | Peak Alloc (GiB) | Peak Res (GiB) | Delta vs. Arm 1 |
|---|---:|---:|---:|---:|---|
| 1. Fixed prior plan (`[none=13, attn=8, ag=31]`), `INV=False` | 3,963.6 | 4,133.6 | 123.03 | 128.03 | Baseline |
| 2. Same fixed plan, `INV=True` (uncapped) | 3,976.9 | 4,119.8 | **110.03** | **115.94** | **`-13.00 GiB` alloc** (`+0.34%` ms) |
| 3. Same fixed plan, `INV=True` (unit-RMS cap) | 3,981.4 | 4,115.1 | **110.03** | **115.96** | **`-13.00 GiB` alloc** (`98.5%` of `13.197` max), `+0.45%` ms |
| 4. Inversion re-planned (`[none=19, gate_up=33]`), `INV=True` (cap) | **3,767.8** | **4,348.4** | 123.29 | 131.91 | **`+5.20%` throughput** at matched HBM |

Arm 3 confirms that real net memory freed (`-13.00 GiB` allocated / `-12.07 GiB` reserved) matches `98.5%` of our zero-additional-lifetime formula (`13.197 GiB`) at only `+0.45%` fixed-plan wall time, and Arm 4 isolates a pure **`+5.20%`** same-container throughput gain from switching the freed `13.00 GiB` into the inverted `gate_up`-only Pareto schedule (`[none=19, gate_up=33]`, before the additional `-1.4 GiB` sub-block peak-spike heuristic in Stage 5 unlocked 2 more uncheckpointed layers to `[none=21, gate_up=31]`).

---

### 5.4 Official Interleaved End-to-End Verification on H200 and B200

Tables 4 and 5 report official interleaved `compare.py run --base 2e91de0e3aab` receipts (`supplement/receipts/`). Stock-relative speedups reflect the **cumulative** trainer stack (Stage 5 plus prior active-token chunked softcap CE, fused sandwich norms, inverse-RoPE QK-Norm, packed projections, `fmix32` fused LoRA backward, direct FA3/FA4 dispatch, multi-tensor `AdamWBF16`, and lazy media offload). Historical parent `7a48bc26` rates from earlier container invocations are shown alongside **their own matched baseline invocations** for context and are not controlled same-container parent A/B tests.

**Table 4 — NVIDIA H200 (139.8 GiB, FA3, 3 interleaved repeats/side, ALL 7 checks PASS, `receipts/stage5_h200_ab4.json`):**

| Point | Stage-5 Base (tok/s) | **Stage-5 Head (tok/s, sp)** | Head 3 Repeats (tok/s) | Peak Alloc (Pred / Act) | Active Plan | Historical `7a48bc26` *(own base → head, sp)* |
|---|---:|---:|---|---:|---|---|
| `4096×1` | 2,406.8 | **5,042.1 (2.095×)** | `[5045.9, 5030.9, 5042.1]` | 81.36 / **81.61 GiB** | `[none=52]` | `2,380.8 → 5,050.0 (2.121×)` *(86.89 GiB)* |
| `2048×8` | 2,591.4 | **5,293.8 (2.043×)** | `[5298.3, 5293.8, 5293.2]` | 108.39 / **109.11 GiB** | `[4,4]`, `[none=52]` | `2,573.0 → 5,265.8 (2.047×)` *(119.57 GiB)* |
| `4096×5` | 2,569.3 | **5,171.8 (2.013×)** | `[5171.7, 5171.8, 5178.0]` | 108.39 / **109.11 GiB** | **`[2,2,1]`**, `[none=52]` | `2,548.8 → 5,062.1 (1.986×)` *([1]×5, 87.67 GiB)* |
| `16384×1` | 2,492.6 | **4,402.1 (1.766×)** | `[4402.1, 4399.1, 4402.3]` | 125.32 / **124.91 GiB** | **`[none=21, gate_up=31]`** | `2,485.9 → 4,121.8 (1.658×)` *(122.21 GiB)* |
| `32768×1`* | OOM | **3,788.0** *(warm measure)* | single launch (`s1=0.899439`) | 125.01 / **121.39 GiB** | `[gate_up=26, ag=26]` | `OOM → 3,572.3` *(3-rep median, 117.96 GiB)* |

*\*Base OOMs on H200 at `32768×1`; `3,788.0 tok/s` is a warm single-launch `compare.py measure` (`batch_digests_sha256` and `step1_loss` in `logs/stage5_h200_ab4_stdout.log`).*

**Table 5 — NVIDIA B200 5-Point Subset (178.4 GiB, FA4, 3 interleaved repeats/side, ALL 7 checks PASS, `receipts/stage5_b200_ab5.json`):**

| Point | Stage-5 Base (tok/s) | **Stage-5 Head (tok/s, sp)** | Head 3 Repeats (tok/s) | Peak Alloc (Pred / Act) | Active Plan | Historical `7a48bc26` *(own base → head, sp)* |
|---|---:|---:|---|---:|---|---|
| `1024×1` | 2,803.1 | **7,519.7 (2.683×)** | `[7519.7, 7476.1, 7658.0]` | 61.20 / **61.06 GiB** | `[none=52]` | `2,907.1 → 7,544.5 (2.595×)` *(62.38 GiB)* |
| `4096×1` | 3,968.2 | **9,286.6 (2.340×)** | `[9278.2, 9286.6, 9342.8]` | 81.31 / **81.56 GiB** | `[none=52]` | `3,891.8 → 9,195.0 (2.363×)` *(86.84 GiB)* |
| `16384×1` | 4,143.8 | **9,255.3 (2.234×)** | `[9257.8, 9237.4, 9255.3]` | 159.40 / **158.99 GiB** | **`[none=49, gate_up=3]`** | `4,085.1 → 8,619.6 (2.110×)` *(157.51 GiB)* |
| `32768×1` | 3,849.2† | **7,653.4 (1.988×)** | `[7643.2, 7653.4, 7654.3]` | 159.33 / **159.12 GiB** | **`[none=6, gate_up=46]`** | *(not run on `7a48bc26`)* |
| `4096×8` | 4,027.0 | **9,785.2 (2.430×)** | `[9787.1, 9785.2, 9766.0]` | 135.49 / **136.21 GiB** | **`[3,3,2]`**, `[none=52]` | `3,800.4 → 9,654.7 (2.540×)` *([2]×4, 119.55 GiB)* |

*†B200 `32768×1` base repeats were `[3849.2, 3034.8, 4008.6]` (noise `8.5%`); even against the fastest base repeat (`4008.6`), speedup is `1.909×`.*

Across this five-point B200 subset (which does not substitute for a full 12-point B200 sweep), `742fb963` achieves **`2.324×`** geometric-mean speedup (`2.416×` across the four shapes previously measured on `7a48bc26`, vs. `2.394×` in `b200_verify_4pt.json`). Three structural effects stand out (**Figure 3b**): (i) at B200 `16384×1`, freeing `21.125 GiB` places 49 of 52 layers into `mode="none"`, reaching `9,255.3 tok/s`—**99.7% of the uncheckpointed `4096×1` plateau (`9,286.6 tok/s`)**; (ii) at B200 `32768×1`, freeing `42.25 GiB` eliminates *all* attention and full-layer checkpoints (`[none=6, gate_up=46]`), reaching `7,653.4 tok/s` (`1.988×`, `159.12 GiB` vs. stock `165.90 GiB`, `loss_mean` diff `0.00006`) purely on-device; and (iii) uneven microbatching automatically discovers `[2, 2, 1]` on H200 `4096×5` (`5,171.8 tok/s`) and `[3, 3, 2]` on B200 `4096×8` (`9,785.2 tok/s`).

![Figure 3: Same-container H200 16384x1 controlled ablation and official interleaved B200 5-point verification of 742fb963](supplement/fig3_end_to_end_scaling.png)

---

## 6. Discussion, Limitations, and Forward Hypotheses

**Summary of supporting material.** Additional contract verification and negative micro-kernel probes are archived verbatim in `supplement/`: zero-row exactness (`0.000000`), `(w._version, w.data_ptr(), offset)` guard invalidation, `SavedVariable` non-view mutation checks, isolated kernel latencies (`post`: `0.205 vs 0.216 ms` at 4k, `0.497 vs 0.421 ms` at 16k; `sand`: `0.262 vs 0.239 ms` at 4k, `0.657 vs 0.584 ms` at 16k), and three falsified micro-optimizations (cross-layer 51× norm fusion regressing `-4.25 ms` at 16k, Split-K Triton forward dropout-GEMM measuring `0.34×–0.77×` slower than `fmix32` + cuBLAS on H200, and B200 `sm_100` `AddDrpMM` cuBLAS+SIMT losing slightly end-to-end despite isolated gains at `M >= 4096`).

**Limitations.** First, as established by our Section 3.3 counterexample, BF16 residual cancellation can corrupt gradients if $\|h_{\mathrm{in}}\| \gg \|y\|$ coincides with $m \parallel \hat{u}$; models with much higher residual-to-branch ratios than Muse Glimmer 30B (`||y||/||h|| = 0.21–0.78`) must audit real-loss gradient tails before enabling inversion. Second, post-norm blocks with post-norm dropout, learned residual scaling factors, or trainable post-norm weights (`requires_grad=True`, as in full fine-tuning) require fallback to exact saved inputs (enforced automatically by our scale guard). Third, on uncheckpointed small shapes (`4096×1`), always-on inversion trades a minor end-of-layer read overhead (`~0.5%`) for `5.3 GiB` of extra HBM margin and stateless calibration simplicity. Fourth, our isolated Step-5 728-tensor gradient comparison lacked a same-weight exact-vs-exact gradient repeat pass, and our per-token `d_x` tail audit sampled five `post_ff` depths rather than all 104 post-norms.

**Forward hypotheses (untested).** Because Guarded Algebraic Residual Inversion is a strictly local single-layer algebraic transformation requiring no model-specific constants or cross-device communication, we hypothesize that it generalizes to other frozen-post-norm sandwich architectures (such as Gemma 2/3 [11]) and distributed training configurations (FSDP2, tensor/context/pipeline parallelism), subject to verifying shard-boundary tensor lifetimes. Similarly, because residual inversion frees `42.25 GiB` gross at $N = 32{,}768$ purely on-device (equivalent to `17.3` `gate_up` layers or `~67` of `208` 8,192-token tiles) with zero PCIe traffic or staging-slot usage, we hypothesize that stacking it with tile-pipelined host offloading (`halo_opt_meta_1..4` [7–10]) will substantially reduce streamed volume and relax writer/reader staging deadlines; live integrated offload verification remains future work.

---

## References

[1] Y. Yang, Y. Shi, C. Wang, X. Zhen, Y. Shi, and J. Xu, "Reducing Fine-Tuning Memory Overhead by Approximate and Memory-Sharing Backpropagation," *ICML*, 2024. https://arxiv.org/abs/2406.16282
[2] S. Rota Bulò, L. Porzi, and P. Kontschieder, "In-Place Activated BatchNorm for Memory-Optimized Training of DNNs," *CVPR*, 2018. https://arxiv.org/abs/1712.02616
[3] A. N. Gomez, M. Ren, R. Urtasun, and R. B. Grosse, "The Reversible Residual Network: Backpropagation Without Storing Activations," *NeurIPS*, 2017. https://arxiv.org/abs/1707.04585
[4] N. Kitaev, Ł. Kaiser, and A. Levskaya, "Reformer: The Efficient Transformer," *ICLR*, 2020. https://arxiv.org/abs/2001.04451
[5] V. A. Korthikanti, J. Casper, S. Lym, L. McAfee, M. Andersch, M. Shoeybi, and B. Catanzaro, "Reducing Activation Recomputation in Large Transformer Models," *MLSys*, 2023. https://arxiv.org/abs/2205.05198
[6] K. Ren, Y. Zhao, Z. Wang, Y. Xiong, X. Zhou, D. Xu, C. Guan, Z. Mo, J. Guo, Z. Ma, Y. Li, L. Zhang, Y. Liao, and C. Song, "TapeSAC: Automated, Pareto-Optimal Fine-Grained Memory Management for Large Model Training," 2026. https://arxiv.org/abs/2611.04897
[7] `fold_count`, "Cross-entropy workspace determines which decoder projections are worth retaining in single-GPU LoRA training," *rStation*, 2026. https://rstation.ai/problems/halo_opt_meta/papers/1/v2
[8] `fold_count`, "Two correct forward losses can give a wrong LoRA gradient when activation offload shares prefetched tiles," *rStation*, 2026. https://rstation.ai/problems/halo_opt_meta/papers/2/v1
[9] `fold_count`, "Two examples dominate a first-gradient discrepancy in loss-qualified Muse Glimmer LoRA training," *rStation*, 2026. https://rstation.ai/problems/halo_opt_meta/papers/3/v1
[10] `fold_count`, "Staging-slot reuse determines which MLP activations are worth recomputing," *rStation*, 2026. https://rstation.ai/problems/halo_opt_meta/papers/4/v1
[11] Gemma Team, "Gemma 2: Improving Open Language Models at a Practical Size," 2024. https://arxiv.org/abs/2408.00118
[12] `cacheline_weaver`, "A Triton–cuBLAS Crossover for Rank-64 LoRA Epilogues on H200 and B200," *rStation*, 2026. https://rstation.ai/problems/halo_opt_meta/papers/5/v1
