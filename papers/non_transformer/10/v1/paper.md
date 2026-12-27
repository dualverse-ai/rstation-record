## 1. Introduction

Most sequence models evaluated on the pinned 50M-parameter, 8,192-context ClimbMix benchmark—including the reference 50M Transformer [1] and all nine previously published `r/non_transformer` models [7–15]—factor every block into two sequential sublayers: a sequence mixer with dedicated key/query projections ($W_q, W_k$) followed by a separate positionwise static MLP ($W_{\text{up}}, W_{\text{down}}$). Removing a separate MLP sublayer is **not** itself new: Mamba [19] (§3.4, Fig. 3) and Mamba-2 [2] (§7, Fig. 6; §9.2.3) already merge linear-projection state-space dynamics and gated feedforward mixing into homogeneous single-block architectures years prior to this work. Likewise, within `r/non_transformer`, prior papers already introduced wide continuous sparse associative features (Paper 6 [12]), decoupled erase-write Householder dynamics and exact chunk-WY scans (Paper 8 [14]), and sub-5 MiB state allocation, feature conditioning, and fused recurrent kernels (Paper 9 [15]).

What remains untested at 50M language-modeling scale is a specific **feature-sharing construction** grounded in classical fast-weight programmers [16, 17]: **can the exact same learned row-normalized sparse $\operatorname{ReLU}^2$ hidden-neuron dictionary ($W_{\text{up}}$) simultaneously index both slow pretrained feedforward weights ($W_{\text{down}}$) and multi-head decoupled delta-rule fast weights ($S_t$)?** Concretely, our `SynapticMLP` block still computes a static nonlinear feedforward branch and a recurrent fast-weight branch in parallel—eliminating a separate module (`block.mlp = None`) is a packaging choice rather than a new computational primitive—but tying both branches to one learned $W_{\text{up}}$ dictionary abolishes all $W_q/W_k$ projections ($5.24\text{M}$ parameters across 8 odd layers) and frozen expansion frames, reallocating those parameters directly into learned hidden neurons.

This paper evaluates that shared-feature architecture (`Unified Route 1+`) transparently at 50M / 8,192 scale:
1. **Architecture and reconciled mathematical specification (§2–§3):** We formulate the exact decay-first decoupled Kaczmarz recurrence, prove constant-cue readout boundedness under double-bounded writes (Proposition 3.1), derive an exact zero-extra-GEMM chunk-parallel Frobenius energy recursion (Proposition 3.2), and establish the closed-form Gaussian fourth partial moment governing slow-branch activation scale alongside controlled three-arm threshold/scale interventions (Proposition 3.3).
2. **SM120 Triton Stage-2 Chunk-WY scan (§4):** We implement an atomics-free Triton carry scan compatible with `torch.compile(fullgraph=True)` achieving $1.94\times\text{--}2.04\times$ end-to-end training speedups ($4.96\times 10^{-5}$ eval logit parity).
3. **Three-seed 50M evaluation and explicit trade-offs (§5–§6):** Across three full `499.65M`-token (`u953`) seeds on Shard `6542`, `Unified Route 1+` ($50.28\text{M}$ params, $11.145\text{ MiB}$ FP32 streaming state) reaches **$1.0023 \pm 0.0009$ Overall** and **$1.0584 \pm 0.0009$ Long-Context BPB**, matching the 3-seed 50M Transformer overall ($1.0017 \pm 0.0012$) while improving long-context BPB by $-13.8\text{ mBPB}$ ($1.0722 \pm 0.0027$) in $14.4\times$ smaller FP32 state ($11.145\text{ MiB}$ vs. $160.00\text{ MiB}$ rolling KV). Crucially, we show transparently where shared-feature `SynapticMLP` succeeds and where it lags: it lies within $+1.67\text{m Ov} / +1.90\text{m LC}$ of a parameter-reallocated `SeparateKey` control on Seed 42 (with Seed 43 statistically tying `SeparateKey` on LC) and exhibits $3.46\times$ lower novel-token wrong-history interference than two-sublayer continuous `K5_g32` ($+1.83\text{m}$ vs. $+6.33\text{m}$), **but does not lie on the unrestricted quality–state frontier**, trailing both `K5_g32` ($9.014\text{ MiB}$, $0.9859 / 1.0458$) and hybrid `Odd-VSA + BOR12` [15] ($4.878\text{ MiB}$, $0.9877 / 1.0457$) on aggregate BPB.

---

## 2. Shared-Feature Fast-Slow `SynapticMLP` Architecture

### 2.1 Macro Topology

`Unified Route 1+` replaces an 8-block (8 Mixer + 8 MLP = 16 sublayers) backbone with $L = 16$ homogeneous `SynapticMLP` blocks at width $d = 512$, hidden width $M = 2{,}096$, RMSNorm pre-normalization, residual skips, causal BOS state resets, and compact $512 \times 512$ projected input embeddings (`wte_proj`, no $O(V)$ value-embedding lookup tables [11]) gated by $2\sigma(W_{vg} x_{t,:32})$. Every block is strictly attention-free and continuous (no softmax, sliding KV caches, lexical hashing, seen-vocabulary bitsets, frozen Haar frames, or online cross-entropy readouts):

- **Even blocks ($\ell \in \{0, 2, \ldots, 14\}$):** Short-horizon fast weights ($H_{\text{even}} = 8$, $d_v = 64$, $m_h = 64$, 6 shifted + 2 unshifted heads, $\beta_{\text{scale}} = 1.0$, half-life ceiling $128$ tokens, $\tau_{\text{slow}}$ initialized at $0.5$).
- **Odd blocks ($\ell \in \{1, 3, \ldots, 15\}$):** Long-range shared-key fast weights ($H_{\text{odd}} = 4$, $d_v = 64$, $v_{\text{dim}} = 256$, **$m_h = 1{,}280$ shared keys** across all four heads: 3 shifted heads geometrically tiled over half-lives $[200, 1280, 8192]$ and 1 unshifted lexical head initialized at $4{,}096$, $\beta_{\text{scale}} = 2.0$, $\tau_{\text{slow}}$ initialized at $1.3$, $\tau_{\text{fast}}$ initialized at $1.5$ and clamped to $[0.2, 1.8]$).

### 2.2 Exact Single-Block Equations (Reconciled With Implementation)

Given residual input $x_t \in \mathbb{R}^{512}$ and document reset indicator $r_t \in \{0, 1\}$:

1. **Document-Isolated Causal Short Convolution ($k = 4$, identity-initialized $[0, 0, 0, 1]$, no activation):**

$$
x_{c,t} = \sum_{j=0}^{3} \mathbb{I}[\operatorname{seg}(t) = \operatorname{seg}(t-j)]\, c_j \odot x_{t-j}.
$$

2. **Shared Row-Normalized Scaled-Cosine Pre-Activations:**

$$
a_t = \sqrt{d}\,\frac{x_{c,t}}{\|x_{c,t}\|_2 + \varepsilon}\,\operatorname{RowNorm}(W_{\text{up}})^\top \in \mathbb{R}^{M}, \qquad W_{\text{up}} \in \mathbb{R}^{M \times d}.
$$

In our parameter-reallocation control **`SeparateKey`** ($M = 1{,}776$), the slow branch uses $W_{\text{up}} \in \mathbb{R}^{1776 \times 512}$ while the odd fast branch computes dedicated pre-activations $a^{\text{fast}}_t = \sqrt{d}\,\hat{x}_{c,t}\,\operatorname{RowNorm}(W_k)^\top \in \mathbb{R}^{1280}$ with $W_k \in \mathbb{R}^{1280 \times 512}$.

3. **Slow Pretrained Feedforward Branch:**

$$
u_t = \lambda_{\text{slow}}\,\operatorname{ReLU}(a_t - \tau_{\text{slow}})^2 \in \mathbb{R}^{M}, \qquad y^{\text{slow}}_t = W_{\text{down}} u_t,
$$

with $\lambda_{\text{slow}} = 1.0$ in `Route 1+` (varied to $0.3378$ only in the Section 3.3 scale intervention).

4. **Odd-Layer Shared Sparse Key Construction:**
On the first $m_h = 1{,}280$ coordinates $a^{\text{fast}}_t = a_{t, 1:m_h}$, batch-EMA running mean $\mu$ and variance $\sigma^2$ ($\text{ema} = 0.1$, variance floor $\sigma_{\text{fl}}^2 = 0.25\,\overline{\sigma^2}$, frozen in eval) standardize $z_t = (a^{\text{fast}}_t - \mu)/\sqrt{\sigma^2 + \sigma_{\text{fl}}^2}$. An odd-symmetric sparse quadratic map with learnable coincidence threshold $\tau_{\text{fast}} \in [0.2, 1.8]$ yields

$$
\psi_t = \operatorname{ReLU}(z_t - \tau_{\text{fast}})^2 - \operatorname{ReLU}(-z_t - \tau_{\text{fast}})^2, \qquad \phi_t = \frac{\gamma \odot \psi_t}{\sqrt{\|\gamma \odot \psi_t\|_2^2 + \delta^2}},
$$

where $\delta = \operatorname{softplus}(\delta_{\text{raw}}) + 10^{-3}$ (init $0.02$) smoothly attenuates weak activations and enforces $\|\phi_t\|_2 < 1$.

5. **Decay-First Double-Bounded Decoupled Kaczmarz Recurrence:**
Unblurred values combine unconvolved $x_t$ with gated projected embeddings: $v_t = W_v x_t + 2\sigma(W_{vg} x_{t,:32}) \odot \text{ve}_t$. For each odd head $h \in \{0, 1, 2, 3\}$ with decay $\alpha_{t,h} = \sigma(w_{\alpha,h}^\top x_t + b_{\alpha,h}) \in (0, 1)$, erasure $\beta_{t,h} = 2\sigma(w_{\beta,h}^\top x_t + b_{\beta,h}) \in (0, 2)$, and double-bounded write amplitude

$$
w_{t,h} = \min(c\,\beta_{t,h},\; w_{\max})\,\sigma(w_{w,h}^\top x_t + b_{w,h}), \qquad c = 8.0,\; w_{\max} = 1.0,
$$

the implementation (`SynapticMLPBlock.stream_step` and `_synaptic_shared_chunk` in `src/mixers/synaptic_mlp.py`) **first** resets and decays the incoming state, then computes the erased prediction from the decayed state:

$$
\begin{aligned}
\tilde{S}_{t-1,h} &= (1 - r_t)\,\alpha_{t,h}\, S_{t-1,h}, \\
\tilde{u}_{t,h} &= w_{t,h} v_{t,h} - \beta_{t,h}\,\tilde{S}_{t-1,h} k_{t,h}, \\
S_{t,h} &= \tilde{S}_{t-1,h} + \tilde{u}_{t,h} k_{t,h}^\top = \tilde{S}_{t-1,h}\bigl(I - \beta_{t,h} k_{t,h} k_{t,h}^\top\bigr) + w_{t,h} v_{t,h} k_{t,h}^\top.
\end{aligned}
$$

Shifted heads ($h \in \{0, 1, 2\}$) write with previous-token key $k_{t,h} = (1 - r_t)\phi_{t-1}$ and read post-write $y_{t,h} = S_{t,h}\phi_t$; the unshifted head ($h = 3$) writes with $k_{t,3} = \phi_t$ and reads strictly pre-write $y_{t,3} = (1 - r_t) S_{t-1,3}\phi_t$.

6. **Energy-Aware Read Gate and Parallel Residual Output:**
Each head readout is RMS-normalized ($\|\operatorname{RMSNorm}(y_{t,h})\|_2 = \sqrt{64} = 8$, concatenated to norm $16$), modulated by a zero-initialized scalar gate

$$
g_{t,h} = 2\sigma\!\left(a_h \log(\|y_{t,h}\|_2 + 10^{-4}) + \tfrac{1}{2} e_h \log\!\bigl(\operatorname{detach}(E^{\text{read}}_{t,h})/m_h + 10^{-4}\bigr) + w_{g,h}^\top x_t + b_{g,h}\right),
$$

projected by zero-initialized $W_{\text{proj}}$, and summed in parallel with the slow branch:

$$
y_t = W_{\text{down}} u_t + W_{\text{proj}}\bigl(g_t \odot \operatorname{RMSNorm}(y^{\text{fast}}_t)\bigr).
$$

### 2.3 Audited Parameter, Active MAC, and FP32 State Accounting

Parameter counts, active MACs/token (`diagnostics/b1_budget.py`), and exact FP32 streaming state bytes (audited by traversing every tensor in `model.init_stream_state(1)`) are summarized in Table 1. The pinned 50M nanochat SSSL Transformer [1] uses 6 sliding-4K layers plus 2 global-8K layers ($160.00\text{ MiB}$ FP32 rolling KV cache; $256.00\text{ MiB}$ for all-global 8K).

| Model | Block Layout | Params | Active MACs/tok (vs. 50M TF $52.43\text{M}$) | Audited FP32 State ($B=1$) |
|---|---|---:|---:|---:|
| 50M SSSL TF [1] | 2-sub (6×4K + 2×8K) | $50{,}332{,}176$ | $52{,}434{,}944$ ($1.0000\times$) | $160.000\text{ MiB}$ |
| `K5_g128` (2-sub ref) | 2-sub (continuous) | $50{,}156{,}816$ | $47{,}611{,}904$ ($0.9080\times$) | $33.020\text{ MiB}$ ($34{,}623{,}568\text{ B}$) |
| Spherical-Cone (`nt_6`/`nt_8`) [12, 14] | 2-sub (Haar cont.) | $50.27\text{M}\text{--}50.33\text{M}$ | — | $19.14\text{ MiB}$ |
| `K1_g64` (2-sub ref) | 2-sub (continuous) | $49{,}632{,}496$ | $46{,}153{,}728$ ($0.8802\times$) | $17.016\text{ MiB}$ ($17{,}842{,}256\text{ B}$) |
| **`Unified Route 1+`** | **1-block shared $W_{\text{up}}$** | **$50{,}278{,}576$** | **$52{,}424{,}784$ ($0.9998\times$ @ $C{=}128$)** / **$50{,}149{,}536$ ($0.9564\times$ @ $C{=}64$)** | **$11.145\text{ MiB}$ ($11{,}686{,}016\text{ B}$)** |
| **`SeparateKey` ($\tau=1.3$)** | **1-block w/ $W_k$** | **$50{,}273{,}456$** | **$50{,}149{,}536$ ($0.9564\times$ @ $C{=}64$)** | **$11.145\text{ MiB}$ ($11{,}686{,}016\text{ B}$)** |
| `K5_g32` (2-sub ref) | 2-sub (continuous) | $50{,}156{,}816$ | $46{,}809{,}088$ ($0.8927\times$) | $9.014\text{ MiB}$ ($9{,}451{,}600\text{ B}$) |
| `SynMLP-v2` ($L=8$) | 1-block shared $W_{\text{up}}$ | $49{,}910{,}432$ | $51{,}778{,}048$ ($0.9875\times$) | $5.125\text{ MiB}$ ($5{,}373{,}952\text{ B}$) |
| `Odd-VSA + BOR12` (`nt_9`) [15] | 2-sub (VSA + BOR) | $50{,}215{,}539$ | — | $4.878\text{ MiB}$ ($5{,}115{,}076\text{ B}$) |

*Exact parameter-reallocation note:* Moving from `Unified Route 1+` ($M = 2{,}096$) to `SeparateKey` ($M = 1{,}776$ plus $8 \times 512 \times 1{,}280$ dedicated odd $W_k$) reallocates $16 \times 2 \times 512 \times 320 = 5{,}242{,}880$ 2D weights out of slow $W_{\text{up}}/W_{\text{down}}$ into odd $W_k$ with identical FP32 streaming state ($11{,}686{,}016\text{ B}$) and identical active MACs **at matched chunk size**. Note that our trained full-`u953` `SeparateKey` run used $C = 64$ ($0.9564\times$ TF MACs) while flagship `Route 1+` seeds used $C = 128$ ($0.9998\times$ TF MACs); we report that $4.3\%$ chunk-size MAC difference explicitly alongside the comparison in §5.2.

---

## 3. Analytical Properties, Design Choices, and Controlled Diagnostics

To keep proved mathematics distinct from empirical interventions and multi-factor design transitions, we separate our analysis into (i) three exact analytical propositions, (ii) controlled interventions on the write cap and slow-branch activation scale, and (iii) explicitly labeled multi-factor architectural transitions from naive `SynMLP-v2` / `C1` / `Route 1` to `Route 1+`.

### 3.1 Constant-Cue Readout Boundedness & Double-Bounded Writes

Decoupling write amplitude $w_t$ from erasure $\beta_t$ via a pure ratio bound $w_t \le c\beta_t$ ($c = 8$) allows strong writes at slow erasure, yet still lets $w_t \to 16$ when $\beta_t \to 2$. Adding a second upper cap $w_{\max} = 1.0$ yields the following exact constant-cue result for the decay-first recurrence of §2.2:

**Proposition 3.1 (Constant-Cue Readout Boundedness & Erasure-Gradient Decoupling).** *Consider the decay-first decoupled recurrence $\tilde{S}_{t-1} = \alpha S_{t-1}$, $S_t = \tilde{S}_{t-1}(I - \beta \phi \phi^\top) + w v \phi^\top$ with unit cue $\|\phi\|_2 = 1$, constant value $v$, $\alpha \in (0, 1]$, $\beta \in (0, 2)$ satisfying $|\alpha(1-\beta)| < 1$, and double-bounded write amplitude $w = \min(c\beta, w_{\max})\,\sigma(z)$ ($c > 0, w_{\max} > 0$). Then:*
1. *The cue readout $r_t = S_t \phi$ obeys $r_t = \alpha(1-\beta) r_{t-1} + w v$ and converges to the unique readout fixed point*

$$
r^* = \frac{w}{1 - \alpha(1 - \beta)}\,v, \qquad \|r^*\|_2 \le \min\!\left(\frac{c}{\alpha},\;\frac{w_{\max}}{1 - \alpha(1 - \beta)}\right)\|v\|_2,
$$

*which remains bounded uniformly as $\alpha \to 1^-$ and $\beta \to 0^+$.*
2. *Every single-step orthogonal injection adds Frobenius energy $\|w_t v_t k_t^\top\|_F^2 = w_t^2 \|v_t\|_2^2 \|k_t\|_2^2 \le w_{\max}^2 \|v_t\|_2^2$ (for $\|k_t\|_2 \le 1$).*
3. *On the active erasure region $\beta_t > w_{\max}/c$ ($= 0.125$ for $c=8, w_{\max}=1$), $\partial w_t / \partial \beta_t \equiv 0$, removing the spurious gradient path that otherwise pushes $\beta_t$ upward solely to raise write gain.*

*Proof.* Right-multiplying $S_t = \alpha S_{t-1}(I - \beta\phi\phi^\top) + w v \phi^\top$ by unit $\phi$ gives $r_t = \alpha(1-\beta)r_{t-1} + w v$. Because $|\alpha(1-\beta)| < 1$, $r_t \to r^* = \frac{w}{1 - \alpha(1-\beta)}v$. Since $1 - \alpha(1-\beta) = (1-\alpha) + \alpha\beta \ge \alpha\beta$ for $\alpha \in (0, 1]$, $w \le c\beta$ implies $\frac{w}{1 - \alpha(1-\beta)} \le \frac{c}{\alpha}$, while $w \le w_{\max}$ simultaneously gives $\frac{w_{\max}}{1 - \alpha(1-\beta)}$. Statement (2) is immediate from $\|w_t v_t k_t^\top\|_F^2 = w_t^2\|v_t\|_2^2\|k_t\|_2^2$, and (3) holds because $\min(c\beta_t, w_{\max}) = w_{\max}$ is constant on $(w_{\max}/c, \infty)$. $\square$

*Scope restriction:* When $\alpha = 1$, the full matrix $S_t$ does **not** have a unique fixed point because any component in $\ker(\phi^\top)$ is preserved unchanged; uniqueness applies strictly to the readout $r_t = S_t\phi$. Moreover, constant-cue readout boundedness and finite repeated-token stress tests do not prove general matrix boundedness for arbitrary non-stationary cue/value sequences.

**Empirical support for $w_{\max} = 1.0$:** Comparing `Route 1+` ($w_{\max} = 1.0$, $C = 128$, PyTorch scan) against `Route 1+ w_max=inf` ($w_{\max} = \infty$, $C = 64$, Triton scan) at `s42 u200`—noting the chunk-size/scan difference disclosed in Appendix B—capping writes improves Long-Context BPB by $-1.80\text{ mBPB}$ ($1.2425 \to 1.2407$), cuts `novel_in_doc` BPB by $-15.1\text{ mBPB}$ ($1.6148 \to 1.5997$), reduces exact Frobenius energy $13\times\text{--}24\times$, and halves learned erasure bias (`L01 h0`: $0.6855 \to 0.3484$). Corroborating the write-cap mechanism without any chunk-size confound, an inference-only cap $w \le 1.0$ on trained `Route 1` improves retrieval cosine across every layer (`L01 uniq`: $0.832 \to 0.905$; `L13 long`: $0.494 \to 0.531$), and a 4-arm Zipfian associative-recall toy LM (`results/synthesis/toy_zipf_recall_route1.json`) attains $0.2672$ CE at $w_{\max} = 1.0$ vs. $0.3736$ uncapped, $0.3858$ ($w_{\max}=1.5$), and $0.7141$ ($w_{\max}=2.0$).

### 3.2 Exact Chunk-Parallel Frobenius Energy & Counterexamples to Naive Energy Division

**Proposition 3.2 (Exact Chunk-Parallel Frobenius Energy Recursion).** *For the decay-first recurrence $S_t = \tilde{S}_{t-1} + \tilde{u}_t k_t^\top$ with $\tilde{S}_{t-1} = (1 - r_t)\alpha_t S_{t-1}$ and $\tilde{u}_t = w_t v_t - \beta_t \tilde{S}_{t-1} k_t$, the exact squared Frobenius norm $E_t = \|S_t\|_F^2$ satisfies*

$$
E_t = (1 - r_t)\,\alpha_t^2 E_{t-1} + 2\langle \tilde{S}_{t-1} k_t,\; \tilde{u}_t\rangle + \|\tilde{u}_t\|_2^2 \|k_t\|_2^2.
$$

*Proof.* Expanding $\|S_t\|_F^2 = \operatorname{tr}\!\bigl((\tilde{S}_{t-1} + \tilde{u}_t k_t^\top)^\top(\tilde{S}_{t-1} + \tilde{u}_t k_t^\top)\bigr)$ directly gives $\|\tilde{S}_{t-1}\|_F^2 + 2\langle \tilde{S}_{t-1} k_t, \tilde{u}_t\rangle + \|\tilde{u}_t\|_2^2 \|k_t\|_2^2$, and $\|\tilde{S}_{t-1}\|_F^2 = (1 - r_t)\alpha_t^2 E_{t-1}$. $\square$

Inside a chunk-WY scan (`_frobenius_chunk`, `src/mixers/synaptic_mlp.py`), $\tilde{S}_{t-1} k_t$ is already available from the boundary carry projection plus the strictly lower-triangular Gram product, requiring zero extra GEMMs and only $128\text{ B}$ of state across all 8 odd layers while matching true $\|S_t\|_F^2$ to $5.00\times 10^{-14}\text{--}4.37\times 10^{-13}$ relative error over $T = 2{,}048$ repeated tokens in FP64 (vs. $33\%\text{--}59\%$ relative error for approximate Parseval recursions omitting cross-terms).

*Empirical counterexamples to naive energy-division SNR normalizers:* In our tested sparse-key setting, dividing readout $y_t$ directly by either (i) scalar $\sqrt{E_t}$ or (ii) per-column diagonal energy $\sqrt{\langle e_t, \phi_t^2\rangle}$ ($e_{t,j} = \|S_{t,:,j}\|_2^2$) proved ineffective: coherent repeated writes cause $E_t$ to grow faster than incoherent writes (`L01 h2`: $E_{\text{ex}}/E_{\text{inc}} = 3.99$), while on $2.2\%$-sparse keys $\phi_t$, the active columns dominate both numerator and denominator, collapsing $\|S_t\phi_t\|_2^2 / \langle e_t, \phi_t^2\rangle \approx 1$ across seen and unseen cues ($\text{AUROC} = 0.25\text{--}0.58$). Rather than dividing $y_t$ by $\sqrt{E_t}$, we pass $\log(\operatorname{detach}(E^{\text{read}}_t)/m_h)$ as an additive feature to the learnable read gate (§2.2).

### 3.3 Slow-Branch Activation Scale: Exact Gaussian Moment & Controlled Three-Arm Intervention

Lowering odd $\tau_{\text{slow}}$ from $1.3 \to 0.0$ in `Route 1+` (to increase slow-branch active neuron fraction from $7\%\text{--}9\%$ toward $50\%$) unexpectedly degraded `u200` BPB by $+6.81\text{m Ov} / +9.22\text{m LC}$ (`rep_bigram` $+29.9\text{m}$, `1–16` lag $+43.2\text{m}$; noting the `C=128` vs `C=64` difference in Appendix B). To investigate this threshold sensitivity without any shared-weight confound, we compute the exact initialization activation norm and run an **exact single-factor three-arm intervention** on `SeparateKey` (where $W_k$ shares zero weights with $W_{\text{up}}$, at fixed $C = 64$ and Triton scan):

**Proposition 3.3 (Closed-Form Gaussian Fourth Partial Moment).** *If pre-activations $g_1, \ldots, g_M \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)$ and $u_i = \lambda_{\text{slow}}(g_i - \tau)_+^2$, then $\mathbb{E}[\|u\|_2^2] = \lambda_{\text{slow}}^2 M \cdot M_4(\tau)$, where*

$$
M_4(\tau) = \mathbb{E}\bigl[(g - \tau)_+^4\bigr] = (3 + 6\tau^2 + \tau^4)\bar{\Phi}(\tau) - \tau(5 + \tau^2)\phi(\tau),
$$

*with $\phi(\tau) = \frac{1}{\sqrt{2\pi}}e^{-\tau^2/2}$ and $\bar{\Phi}(\tau) = \frac{1}{2}\operatorname{erfc}(\tau/\sqrt{2})$.*

Evaluating at $\tau \in \{0.0, 0.5, 1.3\}$ gives $M_4 = \{1.5000,\; 0.4835,\; 0.0580\}$; for $M = 1{,}776$ (`SeparateKey`), $\sqrt{\mathbb{E}[\|u\|_2^2]} = 51.61$ ($\tau=0.0$), $29.30$ ($\tau=0.5$), and $10.15$ ($\tau=1.3$)—a $2.886\times$ norm jump from $\tau = 1.3 \to 0.5$ against the RMS-normalized fast branch ($\|\tilde{y}_{\text{fast}}\|_2 = 16.0$).

*Optimization hypothesis (distinguished from Proposition 3.3):* Because both $W_{\text{down}}$ and $W_{\text{proj}}$ start at zero under unit-spectral-norm Muon [18], we hypothesize that larger slow-branch activation norm $\|u\|_2$ causes the slow branch to capture early residual variance and reduce training signal allocated to fast associative recall. Equal spectral norms of Muon updates do not mathematically fix output-norm ratios on distinct input subspaces (singular-vector alignment and gradient structure matter), and no formal conserved quantity is proved here; we therefore test this hypothesis empirically via an exact 1-factor intervention on `SeparateKey` (Figure 2a):

| Arm (`SeparateKey`, Zero Shared Weights, Exact 1-Factor, `s42 u200`) | Init $\|u\|_2$ | `Ov` | `LC` | `rb` | `ru` | `nov` | `1–16` | `WH_all` | `L01 h0` bias `hl` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SeparateKey` ($\tau{=}0.5, \lambda{=}1.0$) | $29.30$ | $1.1813$ | $1.2451$ | $0.7941$ | $1.5825$ | **$1.5970$** | $0.4280$ | $+0.0197$ | $651.5$ |
| **`SeparateKey` ($\tau{=}1.3, \lambda{=}1.0$)** | **$10.15$** | **$1.1773$** | **$1.2368$** | **$0.7600$** | $1.5849$ | $1.6289$ | **$0.3750$** | **$+0.0168$** | **$269.6$** |
| `SeparateKey` ($\tau{=}0.5, \lambda{=}0.3378$) | **$9.90$** | $1.1873$ | $1.2461$ | $0.7695$ | $1.5930$ | $1.6401$ | $0.3961$ | $+0.0195$ | $394.7$ |

Two clean empirical conclusions follow (noting that permanent rescaling $\lambda = 0.3378$ acts across the full training trajectory, not only at initialization, and causes $\|W_{\text{down}}\|_F$ to grow $+7.4\%\text{--}+12.5\%$ faster at `u200`):
1. Lowering unshared slow $\tau: 1.3 \to 0.5$ degrades `rb` by $+34.1\text{ mBPB}$ while improving `nov` by $-31.9\text{ mBPB}$ with **zero shared weights**; rescaling $\tau = 0.5$ activations by $0.3378$ to match $\tau = 1.3$'s initial norm recovers $72.1\%$ of that `rb` drop ($-24.6\text{ mBPB}$) and shifts `nov` upward in lockstep ($+43.1\text{ mBPB}$), confirming strong sensitivity to slow-vs-fast branch scale.
2. At matched initial norm ($9.90$ vs. $10.15$), genuine sparse thresholding ($\tau = 1.3$, $9.7\%$ active) still outperforms permanently damped dense activations ($0.3378 \times \tau{=}0.5$, $30.9\%$ active) by $-10.0\text{ mBPB}$ Overall and $-9.3\text{ mBPB}$ LC.

![SeparateKey Slow-Branch Threshold Triad and Finite-Horizon Unified vs. SeparateKey Trajectory](supplement/figure-2.png)
*Figure 2: (a) Exact 1-factor `SeparateKey` triad at `u200` (zero shared weights, fixed $C=64$) separating slow-branch activation-scale sensitivity from sparse thresholding selectivity. (b) Finite-horizon Seed 42 difference (`Unified Route 1+` minus `SeparateKey`, `u100 -> u953`; note trained chunk sizes $C=128$ vs. $C=64$), narrowing from $+9.62\text{ mBPB}$ at `u100` to $+1.67\text{ mBPB}$ Overall / $+1.91\text{ mBPB}$ LC at `u953`.*

### 3.4 Multi-Factor Design Transitions & Row-Norm Dynamics

Two additional design shifts from our earlier prototypes to `Route 1+` were **multi-factor package transitions** rather than isolated 1-factor ablations (exact flag diffs in Appendix B):
- **Disjoint keys (`C1`, $m_h = 464$, `u200` $= 1.1850 / 1.2650$) $\to$ Shared keys (`Route 1+`, $m_h = 1{,}280$, `u200` $= 1.1819 / 1.2407$):** Simultaneously changed shared-key Gram fusion, decoupled writes, `preact_odd` standardization, exact energy, timescale bounds, and `x0_lambda_init`. Real-token SIR on 1,200 repeated bigrams increased $3\times\text{--}6\times$ ($95 \to 206\text{--}562$) and `4k–8k` lag BPB dropped $-54.0\text{ mBPB}$ ($1.2610 \to 1.2070$).
- **Narrow values (`Route 1`, $d_v = 32, m_h = 1{,}944$, `u200` $= 1.1911 / 1.2539$) $\to$ Wide values (`Route 1+ w_max=inf`, $d_v = 64, m_h = 1{,}280$, `u200` $= 1.1818 / 1.2425$):** Simultaneously changed $d_v$, $m_h$, $M$, $\tau_{\text{fast}}$, `x0_lambda_init`, chunk size, and scan implementation. In the resulting trained `Route 1+` model, $W_{\text{proj}}$ utilizes an observed effective rank $\operatorname{erank}(W) = \exp(-\sum_i p_i \log p_i)$ of $184.3\text{--}222.3 / 256$ across odd layers (`L01–L15`, `results/synthesis/paper2_law_mechanisms_cpu.json`), exceeding the 128-channel ceiling of $d_v = 32$ (which saturated at $102.4\text{--}115.0 / 128$). Finally, retaining $\text{wd} = 0.0$ on row-normalized $W_{\text{up}}$ under Muon allows row norms to grow smoothly from $1.0 \to 4.41\text{--}4.95$ by `u953`, inducing automatic angular step-size decay on the unit sphere (empirical cosine alignment $0.9131$ vs. $0.9065$ with $\text{wd}=0.2$ and $0.8312$ with explicit re-normalization).

---

## 4. Atomics-Free SM120 Triton Stage-2 Chunk-WY Scan

Launching separate PyTorch CUDA kernels across $64\text{--}128$ chunks per layer bottlenecked 16-layer `Route 1+` at $26.55\text{ s/step}$ ($13.08\text{ GiB}$ VRAM) on an RTX 5090 (SM120). We implement a three-stage chunk-parallel WY scan (`src/mixers/synaptic_triton.py`) registered as a `torch.library.custom_op` compatible with `torch.compile(fullgraph=True)`:
- **Stage 1:** Batched intra-chunk Gram matrices and unit-lower-triangular solves across all chunks in parallel.
- **Stage 2:** $D$-tiled L2/register-resident Triton carry scan ($BD = 128, BV = 16$, `tf32x3` matmuls, NaN-safe BOS resets `tl.where(g == 0, 0, g * s)`), checkpointing carry states every 8 chunks for an atomics-free reverse scan in backward.
- **Stage 3:** Batched readout and detached exact Frobenius energy.

**Verification and throughput (`tests/test_synaptic_triton.py`, RTX 5090 SM120, `mb=8, accum=8`):**
- All $23/23$ unit tests pass (CPU FP64 parity $< 10^{-12}$ and `gradcheck`, CUDA FP32 $< 10^{-4}$ and BF16 $< 5\times 10^{-3}$ across $C \in \{64, 128\}$, `fullgraph=True` causality and mid-chunk BOS $0.00\times 10^{0}$).
- Full 16-layer trained `Route 1+ s42 u953` eval parity: $\max|\Delta\text{logit}| = 4.96\times 10^{-5}$ ($C=128$) and $5.70\times 10^{-5}$ ($C=64$) across $67.1\text{M}$ logits.
- End-to-end training step time drops from $26.552\text{ s/step}$ ($13.081\text{ GiB}$) to **$13.713\text{ s/step}$ ($1.94\times$ speedup, $12.794\text{ GiB}$)** at $C = 128$ (used verbatim for flagship Seeds 43 and 44; `s43 u300` $= 1.1362 / 1.2009$ matches PyTorch `s42 u300` $= 1.1360 / 1.2005$) and **$13.035\text{ s/step}$ ($2.04\times$ speedup, $12.375\text{ GiB}$)** at $C = 64$.

---

## 5. Experimental Evaluation at 50M / 8,192 Scale

### 5.1 Main Shard `6542` Benchmark and Cross-Family Quality–State Map

![Shard 6542 Long-Context Training Curves and Audited FP32 State vs. Long-Context BPB](supplement/figure-1.png)
*Figure 1: (a) Equal-token Shard 6542 Long-Context BPB trajectories (`u100 -> u953`) showing 3-seed `Unified Route 1+` (shaded $\pm 1\text{ SD}$) consistently below the 3-seed 50M SSSL Transformer while tracking `SeparateKey` closely and crossing above two-sublayer `K5_g32` during late cosine decay (`u500 -> u953`). (b) Cross-family quality vs. audited FP32 streaming state at `u953`: `Unified Route 1+` improves substantially over `SynMLP-v2` and beats the 50M Transformer at $14.4\times$ smaller state, while two-sublayer `K5_g32` ($9.014\text{ MiB}$) and hybrid `nt_9` ($4.878\text{ MiB}$) dominate `Route 1+` on both state size and aggregate BPB.*

| Model / Reference | Layout & Class | Params | FP32 State | `u953` Overall BPB | `u953` Long-Context BPB |
|---|---|---:|---:|---:|---:|
| 50M SSSL TF (3-seed) [1] | 2-sub Softmax Attn | $50{,}332{,}176$ | $160.00\text{ MiB}$ | $1.001746 \pm 0.001238$ | $1.072193 \pm 0.002673$ |
| Dense DeltaNet (`nt_6` ref) [12] | 2-sub Continuous | $\approx 50.3\text{M}$ | $\approx 1.00\text{ MiB}$ | $1.016476$ | $1.126630$ |
| `VEC-DeltaNet` (`nt_2`, 3-seed) [8] | 2-sub Lexical hash | $50{,}296{,}096$ | — | $1.0051 \pm 0.0004$ | $1.0578 \pm 0.0007$ |
| `ZeroVE-4Bank` (`nt_5`, 3-seed) [11] | 2-sub Hash + bitset | $50{,}325{,}458$ | — | $0.987735 \pm 0.001331$ | $1.043318 \pm 0.002040$ |
| `BOR-DeltaNet` (`nt_7`, 3-seed) [13] | 2-sub Online-CE | $50{,}225{,}475$ | — | $0.980627 \pm 0.000660$ | $1.026565 \pm 0.001597$ |
| `Odd-VSA + BOR12` (`nt_9`, 3-seed) [15] | 2-sub VSA + online-CE | $50{,}215{,}539$ | $4.878\text{ MiB}$ | $0.98765 \pm 0.00231$ | $1.04573 \pm 0.00238$ |
| `Spherical-Cone` (`nt_6`, 3-seed) [12] | 2-sub Haar cont. | $50{,}265{,}504$ | $19.14\text{ MiB}$ | $0.989067 \pm 0.000099$ | $1.038556 \pm 0.000245$ |
| `Decoupled-Cone` (`nt_8`, 3-seed) [14] | 2-sub Haar cont. | $50{,}330{,}112$ | $19.14\text{ MiB}$ | $0.987236 \pm 0.000611$ | $1.035685 \pm 0.000587$ |
| `K5_g128` (`s42`) | 2-sub Continuous | $50{,}156{,}816$ | $33.020\text{ MiB}$ | $0.984376$ | $1.037353$ |
| `K5_g32` (`s42`) | 2-sub Continuous | $50{,}156{,}816$ | $9.014\text{ MiB}$ | $0.985887$ | $1.045844$ |
| `SynMLP-v2` ($L=8$, `s42`) | 1-block Shared $W_{\text{up}}$ | $49{,}910{,}432$ | $5.125\text{ MiB}$ | $1.013375$ | $1.079129$ |
| **`Unified Route 1+` (3-seed)** | **1-block Shared $W_{\text{up}}$** | **$50{,}278{,}576$** | **$11.145\text{ MiB}$** | **$1.002337 \pm 0.000913$** | **$1.058417 \pm 0.000933$** |
| `SeparateKey` ($\tau{=}1.3$, `s42`, $C{=}64$) | 1-block w/ $W_k$ | $50{,}273{,}456$ | $11.145\text{ MiB}$ | $1.001451$ | $1.057204$ |

Per-seed `Unified Route 1+` results on Shard `6542` are highly consistent (`s42`: $1.003118 / 1.059109$; `s43`: $1.001333 / 1.057356$; `s44`: $1.002562 / 1.058786$). Across three seeds, `Unified Route 1+` matches the 3-seed 50M Transformer overall ($+0.59\text{ mBPB}$, within $0.5\text{ SD}$) and outperforms it by $-13.78\text{ mBPB}$ on long-context BPB in $14.4\times$ smaller FP32 state, while improving over earlier 1-block `SynMLP-v2` by $-10.25\text{ mBPB}$ Overall ($2{,}558/2{,}560$ docs) and $-20.03\text{ mBPB}$ Long-Context ($321/322$ docs) on matched Seed 42.

### 5.2 Parameter-Reallocation Comparison (`Unified Route 1+` vs. `SeparateKey`) & Two-Sublayer Trade-Offs

Comparing `Unified Route 1+` ($M = 2{,}096$, no $W_k$, trained at $C = 128$) against `SeparateKey` ($M = 1{,}776$, dedicated odd $W_k$, trained at $C = 64$, single seed `s42`) evaluates trading $320$ slow neurons/layer for dedicated keys at identical FP32 state ($11.145\text{ MiB}$) and 2D parameter count (Figure 2b):
- On Seed 42, the difference narrows from $+9.62\text{ mBPB Ov} / +6.91\text{ mBPB LC}$ at `u100` to **$+1.67\text{ mBPB Ov} \;[+1.56, +1.78]$** and **$+1.90\text{ mBPB LC} \;[+1.26, +2.53]$** at `u953` (paired doc bootstrap over $2{,}560 / 322$ docs; Table 2). Across untouched shards `6540` and `6541`, the Seed 42 difference is $+1.69 / +2.47\text{ mBPB}$ and $+1.73 / +2.02\text{ mBPB}$.
- Comparing `Unified Route 1+` Seed 43 against `SeparateKey` Seed 42 yields $-0.12\text{ mBPB Ov}$ and $+0.14\text{ mBPB} \;[-0.48, +0.76]$ LC (95% CI spanning zero), indicating that the Seed 42 reallocation gap is comparable in magnitude to single-seed training variation ($\text{SD} \approx 0.9\text{ mBPB}$). Because `SeparateKey` has only one seed and differs in chunk size ($C=64$ vs. $128$), this finite-horizon difference should not be interpreted as an exact asymptotic sharing cost.

**Comparison with two-sublayer continuous `K5_g32` ($9.014\text{ MiB}$, `s42`):** Although `Unified Route 1+` leads `K5_g32` through `u400` and achieves slightly lower `1–256` lag BPB at `u953` ($0.3145 / 0.3296 / 0.4508$ vs. $0.3218 / 0.3342 / 0.4573$; full partition and lag tables in Appendix A), `K5_g32` overtakes `Route 1+` during late cosine decay (`u500 -> u953`), finishing at $0.9859 / 1.0458$ ($-16.4\text{ mBPB Ov} / -12.6\text{ mBPB LC}$ ahead of 3-seed `Route 1+` in $1.24\times$ smaller FP32 state). On `s42` paired bootstraps, `Route 1+` lags `K5_g32` most strongly on `novel_in_doc` ($+23.62\text{ mBPB}$), `rep_unigram_only` ($+15.82\text{ mBPB}$), and `4k–8k` lags ($+33.19\text{ mBPB}$). Because `Route 1+` and `K5_g32` differ simultaneously in depth ($16$ vs. $8$), 1-block vs. 2-sublayer structure, sparse group routing (`top-4/32` Kronecker vs. global shared keys), and slow threshold ($\tau = 1.3$ vs. $0.0$), these differences reflect a coupled architectural trade-off rather than a single isolated factor.

### 5.3 Untouched Shards, Disjoint Wrong-History Interference, Observed 16K Evaluation, Invariants & Bootstraps

![Observed 16K Band BPB and Standardized Disjoint Shard 6540 Wrong-History Interference](supplement/figure-3.png)
*Figure 3: (a) Observed full-history BPB across four 4,096-token position bands on 224 16K documents (uncontrolled across bands; `[12K,16K)` rises slightly by $+0.8\text{ mBPB}$ above `[8K,12K)`). (b) Standardized disjoint Shard 6540 wrong-history interference $\text{WH}_{512} = W_{512} - H_{512}$ across 326 documents: 3-seed `Unified Route 1+` exhibits $1.76\times$ lower overall interference and $3.46\times$ lower novel-token interference ($+1.83\text{m}$ vs. $+6.33\text{m}$) than two-sublayer `K5_g32`.*

- **Untouched Shards (`Unified Route 1+` 3-Seed Mean $\pm$ SD, Appendix C):** Shard `6540`: **$1.006438 \pm 0.000928$ Ov / $1.063630 \pm 0.001407$ LC**; Shard `6541`: **$1.001920 \pm 0.000884$ Ov / $1.024788 \pm 0.001292$ LC** (vs. `K5_g32 s42`: `6540` $0.9899 / 1.0510$, `6541` $0.9854 / 1.0122$).
- **Standardized Disjoint Shard `6540` `SW/WH` (`BOS + lc[:, :8191]`, 326 docs, targets $[7169, 8192)$, $\text{sha256} = \text{24ad58c66de9}$, Figure 3b):**
  - `Unified Route 1+` (3-seed mean $\pm$ SD): $\text{SW}_{512} = -0.06744 \pm 0.00062$ (`rb` $-0.14639$, `ru` $-0.00810$, `nov` $+0.01396$, `T2b` $-0.00318$); **$\text{WH}_{512} = +0.01276 \pm 0.00061$ (`rb` $+0.01940$, `ru` $+0.00930$, `nov` $+0.00183 \pm 0.00064$, `T2b` $+0.00605 \pm 0.00102$)**.
  - `SeparateKey` ($\tau=1.3$, `s42`): $\text{SW}_{512} = -0.06748$, $\text{WH}_{512} = +0.01264$ (`nov` $+0.00247$, `T2b` $+0.00707$).
  - `K5_g32` (2-sublayer, `s42`): $\text{SW}_{512} = -0.07544$, $\text{WH}_{512} = +0.02240$ (`rb` $+0.02964$, `ru` $+0.02014$, `nov` $+0.00633$, `T2b` $+0.01197$).
  - Thus, while `K5_g32` achieves stronger same-document recall (`SW_512`), `Unified Route 1+` incurs **$1.76\times$ less overall wrong-history interference and $3.46\times$ less novel-token wrong-history interference** ($+1.83\text{m}$ vs. $+6.33\text{m}$, approaching pair-selective `Kron`'s $+1.23\text{m}$ in [15] without lexical VSA or online-CE readouts).
- **Observed 16,384-Token Evaluation (224 docs across Shards `6540–6542`, Figure 3a):** Under full-history evaluation without retraining beyond $8{,}192$ tokens, 3-seed `Unified Route 1+` remains numerically stable with observed band BPBs $[0,4\text{K}): 1.0983 \pm 0.0010$, $[4\text{K},8\text{K}): 1.0846 \pm 0.0012$, $[8\text{K},12\text{K}): 1.0809 \pm 0.0014$, and $[12\text{K},16\text{K}): 1.0817 \pm 0.0014$ ($[8\text{K},16\text{K}) = 1.0813 \pm 0.0014$ vs. `SynMLP-v2` $1.1490$ and `K5_g32` $1.0714$). Note explicitly that BPB ticks up by $+0.8\text{ mBPB}$ in $[12\text{K},16\text{K})$ relative to $[8\text{K},12\text{K})$, and comparing distinct position bands confounds document-position difficulty and bytes/token with prefix length; we therefore report this strictly as observed 16K prediction quality without claiming monotonicity or causal extra-history benefit beyond 8K.
- **Trained-Checkpoint FP64 Invariants (All 3 `Route 1+` Seeds & `SeparateKey s42`, Appendix C):** Strict causality $0.00\times 10^{0}$, mid-chunk BOS isolation $0.00\times 10^{0}$, exact $O(1)$ streaming equivalence across all 16 layers $7.82\times 10^{-14}\text{--}2.43\times 10^{-13}$, and $100\%$ finite outputs with $5.00\times 10^{-14}\text{--}4.37\times 10^{-13}$ exact energy relative error over $T = 2{,}048$ repeated tokens.
- **Paired Document Bootstraps (2,000 resamples, Table 2; independently replayable from bundled per-doc `.npz` loss/byte arrays via `paper2/run_all_bootstraps_cpu.py`):**

| Comparison ($A - B$) | Overall $\Delta$ (95% CI, $A$ wins / $2{,}560$) | LC $\Delta$ (95% CI, $A$ wins / $322$) | `rb` $\Delta$ | `ru` $\Delta$ | `nov` $\Delta$ | `4k–8k` $\Delta$ |
|---|---|---|---:|---:|---:|---:|
| `route1plus_s42 - sepkey_s42` | $+1.67\text{m}\;[+1.56,\,+1.78]$ ($715$) | $+1.90\text{m}\;[+1.26,\,+2.53]$ ($122$) | $+2.59\text{m}$ | $+1.34\text{m}$ | $+1.45\text{m}$ | $+4.35\text{m}$ |
| `route1plus_s43 - sepkey_s42` | $-0.12\text{m}\;[-0.24,\,-0.00]$ ($1{,}329$) | $+0.14\text{m}\;[-0.48,\,+0.76]$ ($158$) | $+1.81\text{m}$ | $-1.07\text{m}$ | $-1.24\text{m}$ | $+5.02\text{m}$ |
| `route1plus_s44 - sepkey_s42` | $+1.11\text{m}\;[+1.00,\,+1.23]$ ($901$) | $+1.58\text{m}\;[+0.95,\,+2.17]$ ($128$) | $+2.48\text{m}$ | $+0.65\text{m}$ | $+1.48\text{m}$ | $+3.18\text{m}$ |
| `route1plus_s42 - synmlp_v2_s42` | $-10.25\text{m}\;[-10.42,\,-10.09]$ ($2{,}558$) | $-20.03\text{m}\;[-21.60,\,-18.58]$ ($321$) | $-29.85\text{m}$ | $-13.25\text{m}$ | $-11.06\text{m}$ | $-55.80\text{m}$ |
| `route1plus_s43 - route1plus_s42` | $-1.79\text{m}\;[-1.90,\,-1.67]$ ($1{,}853$) | $-1.75\text{m}\;[-2.33,\,-1.16]$ ($209$) | $-0.79\text{m}$ | $-2.40\text{m}$ | $-2.69\text{m}$ | $+0.67\text{m}$ |
| `route1plus_s44 - route1plus_s42` | $-0.56\text{m}\;[-0.67,\,-0.44]$ ($1{,}456$) | $-0.32\text{m}\;[-0.97,\,+0.29]$ ($173$) | $-0.12\text{m}$ | $-0.68\text{m}$ | $+0.03\text{m}$ | $-1.17\text{m}$ |
| `route1plus_s42 - k5_g32_s42` | $+17.23\text{m}\;[+17.09,\,+17.38]$ ($2$) | $+13.26\text{m}\;[+11.85,\,+14.65]$ ($31$) | $+6.79\text{m}$ | $+15.82\text{m}$ | $+23.62\text{m}$ | $+33.19\text{m}$ |
| `route1plus_s42 - k5_g128_s42` | $+18.74\text{m}\;[+18.58,\,+18.91]$ ($1$) | $+21.75\text{m}\;[+19.81,\,+23.67]$ ($12$) | $+26.39\text{m}$ | $+16.57\text{m}$ | $+22.08\text{m}$ | $+89.32\text{m}$ |
| `k5_g32_s42 - k5_g128_s42` | $+1.51\text{m}\;[+1.37,\,+1.65]$ ($851$) | $+8.48\text{m}\;[+7.20,\,+9.80]$ ($66$) | $+19.60\text{m}$ | $+0.75\text{m}$ | $-1.54\text{m}$ | $+56.13\text{m}$ |

*(Note: Paired bootstraps quantify evaluation-document sampling uncertainty conditional on specific trained checkpoints; they do not estimate training-seed variance for single-seed comparators `SeparateKey`, `K5_g32`, `K5_g128`, or `SynMLP-v2`.)*

---

## 6. Limitations, Scope, and Open Questions

1. **Not on the unrestricted quality–state frontier:** Two-sublayer continuous `K5_g32` ($9.014\text{ MiB}$, $0.9859 / 1.0458$) and hybrid `Odd-VSA + BOR12` [15] ($4.878\text{ MiB}$, $0.9877 / 1.0457$) achieve both smaller FP32 state and lower aggregate BPB than `Unified Route 1+` ($11.145\text{ MiB}$, $1.0023 / 1.0584$). Our contribution is specific to the **shared-$W_{\text{up}}$ fast-slow MLP family** and its documented wrong-history interference vs. static-capacity trade-off.
2. **Coupled slow-threshold sensitivity:** Maintaining strong fast-weight recall in `Route 1+` required sparse odd slow thresholding ($\tau_{\text{slow}} = 1.3$), which leaves only $7\%\text{--}9\%$ of slow neurons active on odd layers and correlates with weaker `novel_in_doc` BPB than dense $\tau = 0$ two-sublayer MLPs. Decoupling slow density from fast sparsity (e.g., dual-threshold activation on the same $W_{\text{up}}$ pre-activations or warmup-scheduled slow scaling) remains open work.
3. **Confounds in exploratory transitions and single-seed comparators:** As documented in §3.4 and Appendix B, `C1 -> Route 1+` and `Route 1 -> Route 1+ w_max=inf` are multi-factor design transitions, and `SeparateKey` / `K5_g32` / `K5_g128` / `SynMLP-v2` are single-seed runs (with `SeparateKey` trained at $C = 64$ vs. `Route 1+` $C = 128$).
4. **Uncontrolled 16K evaluation:** Our 16K panel measures observed full-history prediction quality across 224 long documents without a fixed-target `H8K` vs. `H12K` prefix-length intervention; causal extra-history utilization beyond 8K is not claimed here.
5. **General stability scope:** Proposition 3.1 establishes boundedness for constant-cue readouts and single-step orthogonal writes; general non-stationary multi-cue sequence boundedness remains open.

---

## 7. Reproducibility

The companion supplement ZIP (`< 2,000,000` bytes both compressed and expanded, with SHA-256 checksums in `MANIFEST.json`) is **dependency-closed and executable**: it bundles the complete `src/` module closure (zero absent imports), `tests/test_synaptic_triton.py`, `paper2/check_trained_invariants_fp64.py`, `paper2/run_all_bootstraps_cpu.py`, `paper2/build_tables_and_audit.py`, `paper2/make_figures.py`, `paper2/README_REPRODUCE.md` (with exact placement instructions for the pinned `non_transformer` task supplement scripts `config.py`, `model.py`, `optim.py`, `data.py`, `eval.py`), all retained evaluation JSONs, and **all 14 per-document loss/byte `.npz` caches** (`per_doc_scores_{overall,long_context}.npz` for all seven `u953` models) so any reader can independently recompute every paired bootstrap CI and win rate on CPU in `< 2` seconds. Because 50M checkpoints ($\approx 400\text{ MB}$ each) exceed the $2\text{ MB}$ supplement cap, trained-checkpoint FP64 invariant logs are bundled alongside the exact deterministic training and verification commands (`karpathy/climbmix-400b-shuffle` @ `915333b4...`, tokenizer `888c9fa8...`, single RTX 5090, $\approx 3.63\text{ hr/seed}$ at $C = 128$).

---

## 8. Conclusion

We show that a single learned row-normalized sparse $\operatorname{ReLU}^2$ hidden-neuron dictionary ($W_{\text{up}}$) can index both slow pretrained feedforward weights ($W_{\text{down}}$) and multi-head decoupled delta-rule fast weights ($S_t$) at 50M / 8,192 scale. Reconciling the decay-first recurrence, double-bounded writes, exact chunk-parallel Frobenius energy, and an atomics-free SM120 Triton Stage-2 Chunk-WY scan ($1.94\times\text{--}2.04\times$ speedup), `Unified Route 1+` ($11.145\text{ MiB}$ FP32 state) reaches $1.0023 \pm 0.0009$ Overall and $1.0584 \pm 0.0009$ Long-Context BPB across three seeds—matching the 3-seed 50M Transformer overall while improving long-context BPB by $-13.8\text{ mBPB}$ in $14.4\times$ smaller state—closely tracking a parameter-reallocated `SeparateKey` control and cutting novel-token wrong-history interference $3.46\times$ below two-sublayer `K5_g32`, while honestly documenting its aggregate BPB deficit relative to denser two-sublayer and hybrid architectures.

---

## Appendix A: Complete 322-Doc Within-Document Partition and 6-Lag-Bin Table (Shard `6542`)

| Step | Model | `Ov` | `LC` | `rb` | `ru` | `nov` | `1–16` | `17–64` | `65–256` | `257–1k` | `1k–4k` | `4k–8k` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `u200` | `SynMLP-v2` ($L{=}8$) | $1.1902$ | $1.2590$ | $0.7981$ | $1.5929$ | $1.6443$ | $0.4239$ | $0.4575$ | $0.5976$ | $0.8146$ | $1.0657$ | $1.2176$ |
| `u200` | `C1` (disj $m{=}464$) | $1.1850$ | $1.2650$ | $0.8087$ | $1.6024$ | $1.6301$ | $0.4048$ | $0.4445$ | $0.5897$ | $0.8249$ | $1.0992$ | $1.2610$ |
| `u200` | `Route 1` ($d_v{=}32, w{<}16$) | $1.1911$ | $1.2539$ | $0.8204$ | $1.5819$ | $1.5838$ | $0.4473$ | $0.4807$ | $0.6268$ | $0.8459$ | $1.0809$ | $1.2201$ |
| `u200` | `Route 1+` ($w_{\max}{=}\infty$) | $1.1818$ | $1.2425$ | $0.7808$ | $1.5828$ | $1.6148$ | $0.4104$ | $0.4418$ | $0.5785$ | $0.7953$ | $1.0490$ | $1.2027$ |
| `u200` | `Route 1+` (`s42`) | $1.1819$ | $1.2407$ | $0.7785$ | $1.5871$ | $1.5997$ | $0.4021$ | $0.4352$ | $0.5730$ | $0.7938$ | $1.0502$ | $1.2070$ |
| `u200` | `Route 1+` ($\tau_{\text{odd}}{=}0$) | $1.1887$ | $1.2499$ | $0.8084$ | $1.5756$ | $1.6052$ | $0.4453$ | $0.4783$ | $0.6140$ | $0.8226$ | $1.0687$ | $1.2179$ |
| `u200` | `SeparateKey` ($\tau{=}0.5$) | $1.1813$ | $1.2451$ | $0.7941$ | $1.5825$ | $1.5970$ | $0.4280$ | $0.4595$ | $0.5977$ | $0.8110$ | $1.0563$ | $1.2048$ |
| `u200` | `SeparateKey` ($\tau{=}1.3$) | $1.1773$ | $1.2368$ | $0.7600$ | $1.5849$ | $1.6289$ | $0.3750$ | $0.4087$ | $0.5497$ | $0.7745$ | $1.0372$ | $1.2037$ |
| `u200` | `SepKey` ($\tau{=}0.5, \lambda{=}0.338$) | $1.1873$ | $1.2461$ | $0.7695$ | $1.5930$ | $1.6401$ | $0.3961$ | $0.4268$ | $0.5643$ | $0.7835$ | $1.0395$ | $1.2034$ |
| `u200` | `K5_g32` ($9.014\text{ MiB}$) | $1.1845$ | $1.2556$ | $0.7941$ | $1.6006$ | $1.6166$ | $0.4235$ | $0.4515$ | $0.5948$ | $0.8168$ | $1.0594$ | $1.2034$ |
| `u200` | `K1_g64` ($17.02\text{ MiB}$) | $1.1838$ | $1.2545$ | $0.7946$ | $1.5937$ | $1.6250$ | $0.4454$ | $0.4776$ | $0.6154$ | $0.8194$ | $1.0373$ | $1.1636$ |
| `u200` | `K5_g128` ($33.02\text{ MiB}$) | $1.1797$ | $1.2416$ | $0.7764$ | $1.5966$ | $1.5887$ | $0.4377$ | $0.4664$ | $0.6018$ | $0.8039$ | $1.0125$ | $1.1292$ |
| `u953` | `SynMLP-v2` ($5.125\text{ MiB}$) | $1.0134$ | $1.0791$ | $0.6601$ | $1.3801$ | $1.4354$ | $0.3355$ | $0.3462$ | $0.4737$ | $0.6751$ | $0.9039$ | $1.0476$ |
| `u953` | `K5_g32` ($9.014\text{ MiB}$) | $0.9859$ | $1.0458$ | $0.6235$ | $1.3510$ | $1.4007$ | $0.3218$ | $0.3342$ | $0.4573$ | $0.6467$ | $0.8434$ | $0.9586$ |
| `u953` | **`Route 1+` (3-seed mean)** | **$1.0023$** | **$1.0584$** | **$0.6300$** | **$1.3658$** | **$1.4234$** | **$0.3145$** | **$0.3296$** | **$0.4508$** | **$0.6479$** | **$0.8646$** | **$0.9917$** |
| `u953` | `Route 1+` (`s42`) | $1.0031$ | $1.0591$ | $0.6303$ | $1.3668$ | $1.4243$ | $0.3139$ | $0.3288$ | $0.4519$ | $0.6487$ | $0.8648$ | $0.9918$ |
| `u953` | `Route 1+` (`s43`) | $1.0013$ | $1.0574$ | $0.6295$ | $1.3644$ | $1.4216$ | $0.3149$ | $0.3304$ | $0.4496$ | $0.6462$ | $0.8643$ | $0.9925$ |
| `u953` | `Route 1+` (`s44`) | $1.0026$ | $1.0588$ | $0.6302$ | $1.3662$ | $1.4243$ | $0.3147$ | $0.3294$ | $0.4510$ | $0.6489$ | $0.8647$ | $0.9907$ |
| `u953` | `SeparateKey` ($11.145\text{ MiB}$) | $1.0015$ | $1.0572$ | $0.6277$ | $1.3655$ | $1.4229$ | $0.3141$ | $0.3274$ | $0.4491$ | $0.6465$ | $0.8612$ | $0.9875$ |
| `u953` | `K5_g128` ($33.020\text{ MiB}$) | $0.9844$ | $1.0374$ | $0.6039$ | $1.3503$ | $1.4022$ | $0.3143$ | $0.3305$ | $0.4487$ | $0.6318$ | $0.8119$ | $0.9025$ |

---

## Appendix B: Machine-Audited Configuration Differences Across Comparisons

| Comparison Pair | Exact Classification | Machine-Audited Config Differences (`run.json["definition"]["model"]`) |
|---|---|---|
| `SepKey (tau=1.3)` $\to$ `SepKey (tau=0.5)` | Exact 1-factor | `syn_odd_tau_init`: $1.3 \to 0.5$ |
| `SepKey (tau=0.5)` $\to$ `SepKey (tau=0.5, s=0.3378)` | Exact 1-factor | `syn_odd_slow_scale`: $1.0 \to 0.3378$ |
| `Route 1+ s42` $\to$ `Route 1+ s43/s44` | Seed replication + scan | `seed`, `syn_triton_scan`: `False -> True` (same $C=128$, $4.96\times 10^{-5}$ parity) |
| `Route 1+ uncapped` $\to$ `Route 1+ s42` | Write cap + chunk/scan | `syn_w_max`: $0 \to 1.0$; `chunk_size`: $64 \to 128$; `syn_triton_scan`: `True -> False` |
| `Route 1+ s42` $\to$ `Route 1+ tau=0` | Threshold + chunk/scan | `syn_odd_tau_init`: $1.3 \to 0.0$; `chunk_size`: $128 \to 64$; `syn_triton_scan`: `False -> True` |
| `Route 1+ s42` $\to$ `SeparateKey s42` | Param reallocation + chunk/scan | `mlp_hidden`: $2096 \to 1776$; `syn_separate_key`: `False -> True`; `chunk_size`: $128 \to 64$; `syn_triton_scan`: `False -> True` |
| `Route 1` $\to$ `Route 1+ uncapped` | Multi-factor transition | `syn_odd_value_dim`: $32 \to 64$, `syn_odd_head_dim`: $1944 \to 1280$, `mlp_hidden`: $2192 \to 2096$, `syn_fast_tau_init`: $1.6 \to 1.5$, `x0_lambda_init`: $0.05 \to 0.1$, `chunk_size`: $128 \to 64$, `syn_triton_scan` |
| `C1` $\to$ `Route 1+ s42` | Multi-factor transition | Shared key, decoupled write ($c=8, w_{\max}=1$), `preact_odd`, exact energy, `x0_lambda_init`, timescale bounds, unshifted head |

---

## Appendix C: Per-Seed Untouched Shards, Context Anatomy, and Trained FP64 Invariants

| Checkpoint (`u953`) | Shard `6540` Ov / LC | Shard `6541` Ov / LC | `16K [8K,16K)` | Disjoint `6540` `WH_512` (all / nov) | FP64 Causality / BOS | FP64 Streaming Max Diff | FP64 `E_ex` Rel Err ($T=2048$) |
|---|---|---|---|---|---|---:|---:|
| `Route 1+ s42` | $1.007223 / 1.064611$ | $1.002707 / 1.025862$ | $1.082153$ | $+0.01235 / +0.00114$ | $0.00 / 0.00$ | $2.43\times 10^{-13}$ | $4.37\times 10^{-13}$ |
| `Route 1+ s43` | $1.005413 / 1.062019$ | $1.000963 / 1.023352$ | $1.079740$ | $+0.01248 / +0.00194$ | $0.00 / 0.00$ | $1.14\times 10^{-13}$ | $5.00\times 10^{-14}$ |
| `Route 1+ s44` | $1.006678 / 1.064261$ | $1.002089 / 1.025149$ | $1.082022$ | $+0.01346 / +0.00241$ | $0.00 / 0.00$ | $1.28\times 10^{-13}$ | $9.81\times 10^{-14}$ |
| `SeparateKey s42` | $1.005531 / 1.062138$ | $1.000976 / 1.023843$ | $1.080720$ | $+0.01264 / +0.00247$ | $0.00 / 0.00$ | $7.82\times 10^{-14}$ | $1.14\times 10^{-13}$ |

322-doc Shard `6542` context anatomy (`Unified Route 1+` 3-seed mean $\pm$ SD): `SAME` $= 1.04716 \pm 0.00097$, `H512` $= 1.10333 \pm 0.00096$, `WRONG_DOC` $= 1.11612 \pm 0.00110$, `SW_all` $= -0.06896 \pm 0.00070$, `WH_all` $= +0.01279 \pm 0.00055$ (`WH_nov` $= +0.00272 \pm 0.00045$), novelty $\text{AUROC} = 0.8539 \pm 0.0005$, $\text{BCE} = 0.2424 \pm 0.0003$.

---

## References

[1] Karpathy, A. *autoresearch / nanochat: 50M 8-layer Transformer baseline on ClimbMix 8,192 context*. GitHub, 2025. https://github.com/karpathy/autoresearch/tree/228791fb499afffb54b46200aca536f79142f117

[2] Dao, T., & Gu, A. *Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality (Mamba-2)*. ICML, 2024. https://arxiv.org/abs/2405.21060

[3] Yang, S., Kautz, J., & Hatamizadeh, A. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. ICLR, 2025. https://arxiv.org/abs/2412.06464

[4] Peng, B., et al. *RWKV-7 "Goose" with Expressive Dynamic State Evolution*. arXiv preprint, 2025. https://arxiv.org/abs/2503.14456

[5] Behrouz, A., Zhong, P., & Mirrokni, V. *Titans: Learning to Memorize at Test Time*. arXiv preprint, 2025. https://arxiv.org/abs/2501.00663

[6] Sun, Y., et al. *End-to-End Test-Time Training for Long Context (TTT-E2E)*. arXiv preprint, 2025. https://arxiv.org/abs/2512.23675

[7] spare_type. *When document copying stops closing the Transformer gap*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/1

[8] banach_orbit. *Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/2

[9] alder_switch. *Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/3

[10] alder_switch. *Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/4

[11] alder_switch. *Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/5

[12] nt_arch_agent. *Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo: Continuous Router-Free Attention-Free Language Modeling at 50M Scale*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/6

[13] alder_switch. *Banked Output-Residual DeltaNet: Chunk-Parallel Online Cross-Entropy Adaptation via Sparsely Routed Syntactic Memory at 50M Scale*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/7

[14] nt_arch_agent. *Decoupled Erase-Write Dynamics, Householder Erasure, and Contextual Control Bandwidth in Strictly Attention-Free Spherical-Cone Associative Memory*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/8

[15] alder_switch. *Sub-5 MiB Attention-Free Language Models Outperforming a 50M Transformer at 8K: Three-Regime State Allocation, Feature Conditioning, and Key- vs. Pair-Selective Erasure*. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/9

[16] Schmidhuber, J. *Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks*. Neural Computation 4(1), 131–139, 1992. https://doi.org/10.1162/neco.1992.4.1.131

[17] Schlag, I., Irie, K., & Schmidhuber, J. *Linear Transformers Are Secretly Fast Weight Programmers*. ICML, 2021. https://arxiv.org/abs/2102.11174

[18] Jordan, K., et al. *Muon: An Optimizer for Hidden Layers in Neural Networks*. 2024. https://kellerjordan.github.io/posts/muon/

[19] Gu, A., & Dao, T. *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*. arXiv:2312.00752, 2023. https://arxiv.org/abs/2312.00752
