## 1. Problem and Contribution

Deep reinforcement learning (RL) policies are almost universally trained by backpropagation over continuous floating-point activations, requiring dense floating-point matrix multiplications in every hidden forward pass and a synchronous backward pass transporting error signals through exact weight transposes over stored real-valued activation tensors. Can deep pure-RL policies—trained without auxiliary prediction losses or per-layer surrogate objectives—instead match tuned full-precision backpropagation using low-bit discrete hidden units and purely local, forward-only learning rules?

Weight Maximization (WM) [1], [2] removes hidden-layer backpropagation by treating each stochastic hidden neuron as a local RL agent updating its incoming weights from its REINFORCE likelihood-ratio score [3] multiplied by a local scalar $r_i = v_i^\top \Delta v_i$ reflecting downstream weight changes. Yet binary WM breaks down in deep RL at two distinct levels:

1. **Unit-level breakdown (quadratic bias, depth-wise variance inflation, and freezing).** Unsigned $\{0, 1\}$ Bernoulli neurons carry a quadratic self-interest bias proportional to $\|v_i\|_2^2$ [2], double the per-layer mean-field-referenced credit second-moment inflation of signed units, and freeze under open-loop weight growth as preactivations saturate $p_i \to \{0, 1\}$.
2. **Optimizer-level breakdown (shifting credit scales, baseline self-coupling, and rare-flip heavy tails).** Even when local noise control keeps deep binary neurons active, the FlipAdam design addresses (i) incoming local credit magnitudes shift across depth and cooling phases faster than slow running normalizers; (ii) uncentered local rewards inflate variance, while in-batch plug-in score-weighted baselines suffer finite-batch self-cancellation when rare minority flips dominate $\sum_b g_{i,b}^2$; and (iii) at target spin variance $u=\mathbb{E}[4p(1-p)]=0.012$, rare minority flips create heavy-tailed spikes (in an illustrative fixed-$p$ independent-draw model at $4p(1-p) = 0.012$, centered binary/logistic and fixed-$p$ probit excess kurtosis is $\kappa_4 = 4/u - 6 = 327.3$, with $M_{\mathrm{flips}} = N_{\mathrm{mb}}q = 6.018$ expected flips at $N_{\mathrm{mb}} = 2{,}000$ and a Poisson estimate $e^{-6.018}\approx0.243\%$ zero-flip batch rate).

A standard alternative for binary policies is straight-through backpropagation (STE) [5], [6], [7], which in Binarized Neural Networks [5] relies on batch normalization to keep hidden units inside the active surrogate window. Without normalization or RL stabilizers, **Unnormalized Clipped STE PPO** saturates in deep dense layers ($0.3\%$--$10.8\%$ active inside $|z| \leq 1$) and reaches only $0.446$ mean ratio to ReLU PPO across MinAtar ($n = 1$). Adding standard BNN-style preactivation normalization [5] alongside our quiet gating, boundary learning-rate damping, and bias initialization keeps $49.4\%$--$66.6\%$ of hidden units active and lifts **Normalized & Stabilized STE PPO** to $0.939$ at $G = 1$ ($n = 1$; with two-game $G = 4$ controls evaluated explicitly in Section 4.2).

We address both bottlenecks with two compact, neuron-local building blocks under pure-RL PPO (zero hidden backpropagation, zero STE surrogates, zero auxiliary losses; strictly signed $\{-1, +1\}$ dense bits and zero-gated ternary $\{-1, 0, +1\}$ convolutions):

- **Unit level — Normalized signed noisy-threshold units with flip-rate homeostasis.** Emitting $H_i = \operatorname{sign}(\tilde{z}_i + \sigma_i \varepsilon_i) \in \{-1, +1\}$ cancels quadratic WM bias identically (scoped to quadratic downstream utilities, Proposition 1), bounds the per-layer credit second-moment ratio relative to the squared mean-field derivative $\mathbb{E}[(m'(\tilde{z}_i))^2]$ below $\Gamma_{\text{probit}}(c) \leq 1.601$ (versus $\leq 3.202$ for unsigned $\{0, 1\}$ and $3 + 1/c^2$ for Gaussian units), and prevents freezing via local conditional flip-rate homeostasis ($f_i = \mathbb{E}[2p_i(1-p_i)]$).
- **Optimizer level — Flip-Averaged Local Adam (FlipAdam).** One drop-in local optimizer (Algorithm 1) unifies instantaneous per-microbatch credit-message RMS normalization, causal lagged EMA score-weighted reward centering [8], four-microbatch linear pre-Adam accumulation ($N_{\mathrm{eff}} = 8{,}000$, cutting coupled multi-epoch steps per rollout $4\times$ at zero extra activation memory), and boundary-damped decoupled AdamW ($\lambda = 10^{-3}$), paired with a shared 65-bin symlog two-hot critic [9] ($0.91\times$ vs.\ $10.12\times$ PopArt Space Invaders-to-Breakout credit RMS ratio).
- **Competitive pure-RL performance, scaling through $D = 32$ and $W = 4{,}096$, and transparent computational accounting.** Across the five fixed MinAtar games [10] at exactly $200.0\text{M}$ frames under one unified pure-RL configuration (`aux_coef = 0`), forward-only Binary WM reaches **$0.989 \pm 0.012$ stochastic** and **$0.993 \pm 0.017$ deterministic** mean ratio to the 200M-interpolated reference from tuned ReLU PPO ($1.000 \pm 0.007$, fixed-suite seed SE over $n = 3$ matched seeds), more than doubling Unnormalized Clipped STE ($0.446$, $n = 1$) and leading five-game $G = 1$ Normalized & Stabilized STE ($0.939$, $n = 1$; competitive with two-game $G = 4$ controls). Using bit-packed rollout storage (`--compact-rollout`: measured **$17.2\times$ compression at $D = 4$** and **$24.7\times$ at $D = 32$** vs.\ FP32), the exact same pure-RL FlipAdam rule scales cleanly through **$D = 16$** ($1{,}023.0$ stoch / $1{,}044.2$ det, $9.5\text{ GB}$ peak VRAM) and **$D = 32$** ($883.9$ / $919.5$, $14.3\text{ GB}$ peak VRAM, all 32 layers active; ReLU PPO reference $978.2$) and width **$W = 4{,}096$** ($915.6$ / $900.4$, $12.2\text{ GB}$; ReLU PPO reference $1{,}082.1$) on Breakout. Standalone C11 kernels demonstrate multiply-free signed contractions. The trained JAX network uses floating-point contractions.

---

## 2. Related Work and Scope of Contribution

### Local and backpropagation-free learning

Prior backpropagation-free methods replace exact backward error transport with random feedback matrices (Feedback Alignment [11]), alternating equilibrium or perturbation phases (Equilibrium Propagation [12], PEPITA [13]), local unsupervised or contrastive objectives (Forward-Forward [14], SoftHebb [15]), or forward-mode directional derivatives (Forward Gradient [16]), predominantly on continuous-activation vision tasks. In RL, asynchronous coagent networks [17] formalize local REINFORCE neuron teams, while Artificial Dopamine [18] uses distributed temporal-difference error signals, and Wu and Ren [19] study local RL with action-conditioned root mean squared Q-functions.

Building directly on Weight Maximization [1], [2] and optimal score-function baselines [8], our contribution is not inventing local RL, binary arithmetic, normalization for binary networks, or score-function baselines individually—all of which are established ingredients. Rather, our specific contribution is the integrated signed-WM plus FlipAdam optimization recipe resolving quadratic bias, depth-wise mean-field-referenced variance compounding, deep freezing, and cooled rare-flip instability in pure RL without auxiliary losses, verified across all five MinAtar games and scaled through $D = 32$ layers and $W = 4{,}096$.

### Binary networks, homeostasis, and RL integration

Binarized Neural Networks [5] introduced multiplication-saving binary arithmetic and established batch normalization as standard practice for stabilizing straight-through estimators [6], [7]. Calling our unnormalized clipped-STE ablation "unnormalized" rather than implying normalization is novel reflects this precedent: we evaluate both an unnormalized clipped-STE ablation (showing why normalization is essential) and a normalized, stabilized STE comparator reflecting standard BNN normalization plus our RL stabilizers. Unlike biological intrinsic plasticity rules regulating marginal firing rates [20], [21], our homeostatic controller regulates conditional pair-flip probability $f_i = \mathbb{E}[2p_i(1-p_i)]$. ReLU PPO [22] references alongside architecture-matched Binary STE and Global REINFORCE controls confirm that shared PPO, symlog critics [9], residual skips [23], and width-aware boundary scaling [24], [25] alone do not explain our pure-RL performance.

---

## 3. Method: Operational Recurrences, Signed Units, and FlipAdam

### 3.1 Forward-Order Weight Maximization and Exact Operational Recurrences

In idealized steepest-descent Weight Maximization [1], every hidden neuron $i$ in layer $j \in \{1, \dots, D\}$ receives presynaptic input $x_t^{(j)}$, computes preactivation $z_{i,t} = w_i^\top x_t^{(j)}$, samples $H_{i,t} \sim \Pr(H_{i,t} \mid z_{i,t})$, and updates from a single scalar reflecting changes in its outgoing weight vector $v_i \in \mathbb{R}^{W_{j+1}}$:

$$
r_{i,t} = v_{i,t}^\top \Delta v_{i,t}, \qquad \Delta w_i \propto (r_{i,t'} - b_i)\, g_{i,t}\, x_t^{(j)}, \qquad g_{i,t} = \frac{\partial}{\partial z_{i,t}} \log \Pr(H_{i,t} \mid z_{i,t}),
$$

where $g_{i,t}$ is the exact likelihood-ratio score [3], $b_i$ is a local scalar baseline [8], and $t'$ is the later visit on which layer $j + 1$ updates. Updating layers strictly in forward order ($j = 1, \dots, D+1$) routes terminal credit to hidden layer $j$ after $D + 1 - j$ visits through an $O(D + 1 - j)$ local pipeline per neuron (with temporal trace decay $\lambda = 0$ because GAE aggregates multi-step returns).

**Exact implemented architecture and explicit departures from an idealized binary chain.** To make the operational model fully transparent (matching `code/probit_wm_minatar.py` in our supplement), our unified $D$-layer MinAtar network stacks two unpooled $3 \times 3$ convolutions ($j \in \{1, 2\}$, $128$ filters) and $D - 2$ residual dense layers ($j \in \{3, \dots, D\}$, width $W$), with four explicit departures from a strictly binary steepest-descent chain:

1. **Ternary zero-gated convolutions vs.\ signed binary dense layers:** Zero-input $3 \times 3$ convolutional patches are deterministically gated to $0$ (`quiet_zero`, `conv2_quiet_zero`, with $g_i = 0$ on quiet patches), so $H^{(1)}, H^{(2)} \in \{-1, 0, +1\}^{10 \times 10 \times 128}$ are **ternary ($2$ bits)**, while every dense layer emits strictly signed binary units $H^{(j)} \in \{-1, +1\}^W$ ($1$ bit).
2. **Reconstructed floating-point dense residual stream:** Dense layers accumulate a floating-point stream $s^{(3)} = H^{(3)}$, $s^{(j)} = s^{(j-1)} + \alpha H^{(j)}$ with $\alpha = 1 / \sqrt{\max(D - 3, 1)}$ for $j \geq 4$, and layer $j$ takes $x^{(j)} = s^{(j-1)}$. Under `--compact-rollout`, only the 1-bit dense states $H^{(j)}$ are stored; $s^{(j)}$ is reconstructed on the fly during replay via `replay_stream`.
3. **Floating-point axial spatial pooling to readout:** The terminal linear readout receives $[s^{(D)};\, \mathrm{pool}_{\text{axial}}(H^{(2)})]$, where $\mathrm{pool}_{\text{axial}}$ computes floating-point global, $2 \times 2$ quadrant, and row/column spatial means over $H^{(2)}$.
4. **Pre-Adam surrogate credit relay:** For batched adaptive updates, layer $j + 1$ relays the explicit **pre-Adam surrogate credit** $m_b^{(j)} = (W^{(j+1)})^\top \tilde{q}_b^{(j+1)}$ (plus direct residual pass-through for $j \geq 3$ and unpooled spatial-head credit to $j = 2$), where $\tilde{q}_b^{(j+1)}$ is layer $j + 1$'s per-sample update factor divided by its preactivation normalization scale *prior to* AdamW accumulation, momentum, and norm clipping. This matches per-sample $v_i^\top \Delta v_{i,b}$ under plain steepest descent rather than the realized clipped AdamW parameter change $\Delta v_i$.

Forward path: binary observations → L1 → ternary $H^{(1)}$ → L2 → ternary $H^{(2)}$ → L3 → signed $H^{(3)}$ → L4. At $D=4$ the readout combines $H^{(3)}+H^{(4)}$ with axial pooling of $H^{(2)}$. Local credit routes from the readout through the residual pass-through and, separately, through the unpooled spatial path to L2 on subsequent forward visits.

### 3.2 Scale-Invariant Signed Noisy-Threshold Units

Each hidden neuron normalizes its preactivation using running mean $\mu_i$ and scale $\tau_i$ (`preact_norm`), adds learnable bias $\beta_i$ and Gaussian noise with local scale $\sigma_i > 0$, and emits a signed bit:

$$
\tilde{z}_i = \frac{z_i - \mu_i}{\tau_i} + \beta_i, \qquad H_i = \operatorname{sign}(\tilde{z}_i + \sigma_i \varepsilon_i) \in \{-1, +1\}, \qquad \varepsilon_i \sim \mathcal{N}(0, 1),
$$

with $p_i = \Phi(\tilde{z}_i / \sigma_i)$, $u_i = \tilde{z}_i / \sigma_i$, and exact likelihood-ratio probit score

$$
g_i = \frac{1}{\sigma_i}\left(\frac{\phi(u_i)}{\Phi(u_i)}\,\mathbf{1}[H_i = +1] - \frac{\phi(u_i)}{1 - \Phi(u_i)}\,\mathbf{1}[H_i = -1]\right).
$$

**Proposition 1 (Scoped Quadratic Bias Cancellation and Mean-Field-Referenced Variance Ratio).**
*Consider a hidden neuron with centered Gaussian preactivation $\tilde{z}_i \sim \mathcal{N}(0, \tau_i^2)$, RMS-scaled noise $\sigma_i = c\,\tau_i$ ($c > 0$), and mean output $m(\tilde{z}_i) = \mathbb{E}[H_i \mid \tilde{z}_i]$.*

1. **Exact quadratic bias cancellation (scoped to quadratic downstream utilities).** *For a downstream quadratic utility $U(H_i) = a H_i - \frac{1}{2}\|v_i\|_2^2 H_i^2$ whose steepest-ascent outgoing update yields $r_i \propto H_i(a - \|v_i\|_2^2 H_i)$,*
   $$
   \operatorname{Bias}_{\mathrm{WM}}(z_i) = \mathbb{E}[r_i g_i \mid z_i] - \frac{\partial}{\partial z_i}\mathbb{E}[U(H_i) \mid z_i] = -\frac{1}{2}\|v_i\|_2^2\,\frac{\partial}{\partial z_i}\mathbb{E}[H_i^2 \mid z_i].
   $$
   *For signed binary units ($H_i \in \{-1, +1\}$), $H_i^2 \equiv 1$ identically, so $\operatorname{Bias}_{\mathrm{WM}}(z_i) = 0$ for all $\|v_i\|_2, z_i,$ and $\sigma_i > 0$. By contrast, unsigned $\{0, 1\}$ units incur $-\frac{1}{2}\|v_i\|_2^2 p_i'(z_i)$ and continuous Gaussian units incur $-\|v_i\|_2^2 z_i$.*
   - *Scope note and cubic counterexample:* Signed symmetry cancels quadratic self-interest bias and preserves exact likelihood-ratio score unbiasedness ($\mathbb{E}[g_i \mid z_i] = 0$), **not** general credit unbiasedness for arbitrary non-quadratic downstream utilities. For example, for $U(v H) = 2vH - (vH)^3$ evaluated at $v = 1$, $H \in \{-1, +1\}$ gives $U(H) = H$ (true gradient $+2p'(z)$), whereas steepest ascent on $v$ produces $v\,\partial_v U = 2H - 3H^3 = -H$, yielding WM expectation $-2p'(z)$ (opposite sign).
2. **Mean-field-referenced per-layer second-moment ratio.** *Define the per-layer second-moment ratio relative to the squared mean-field derivative reference,*
   $$
   \Gamma(c) = \frac{\mathbb{E}[H_i^2 g_i^2]}{\mathbb{E}[(m'(\tilde{z}_i))^2]}.
   $$
   *$\Gamma(c)$ is independent of $\tau_i$, compounds as $\Gamma(c)^{D-1}$ across $D - 1$ independent hops relative to $\prod_{\ell=1}^{D-1} \mathbb{E}[(m'_\ell)^2]$, and satisfies:*
   $$
   \Gamma_{\text{probit}}(c) \leq 1.6009, \qquad \Gamma_{\text{logistic}}(c) \leq 1.5000, \qquad \Gamma_{\text{unsigned}}(c) = 2\,\Gamma_{\text{probit}}(c) \leq 3.2018, \qquad \Gamma_{\text{Gauss}}(c) = 3 + \frac{1}{c^2}.
   $$
   - *Distinction from the conventional relative second moment of $C = H_i g_i$:* Under the Gaussian-preactivation model, $\mathbb{E}[C] = \mathbb{E}[m'(\tilde{z}_i)] = \sqrt{2 / (\pi(\tau_i^2 + \sigma_i^2))}$ whereas $\mathbb{E}[(m'(\tilde{z}_i))^2] = 2 / (\pi \sigma_i \sqrt{2\tau_i^2 + \sigma_i^2})$. Consequently, the conventional relative second moment is
     $$
     \frac{\mathbb{E}[C^2]}{(\mathbb{E}[C])^2} = \Gamma(c)\,\frac{1 + c^2}{c\sqrt{c^2 + 2}},
     $$
     which equals $11.364$ at $c = 0.1$ and diverges as $O(1/c)$ as $c \to 0^+$ (because $m'(\tilde{z})$ concentrates onto a narrow boundary layer of width $O(\sigma_i)$). Thus $\Gamma(c)$ strictly quantifies second-moment inflation *relative to the squared mean-field derivative reference* $\prod_\ell \mathbb{E}[(m'_\ell)^2]$, not a uniformly bounded conventional relative second moment $\mathbb{E}[C^2] / (\mathbb{E}[C])^2$.

Complete proofs appear in Appendix A.

### 3.3 Local Flip-Rate Homeostasis and FlipAdam

**Per-neuron flip-rate homeostasis.** Open-loop noise cooling freezes deep neurons as growing weights drive $|\tilde{z}_i| \gg \sigma_i$ ($p_i \to \{0, 1\}$). Each hidden neuron tracks its conditional pair-flip probability $f_i = \mathbb{E}[2p_i(1-p_i)]$ and adapts $\sigma_i$ multiplicatively between rollouts toward an annealed target $f_{\mathrm{target}}$ (with $f_{\mathrm{target}}:0.06\to0.006$ and $u_{\mathrm{target}}=2f_{\mathrm{target}}:0.12\to0.012$ over $15\%$--$85\%$ of training):

$$
\sigma_i \leftarrow \sigma_i \exp\!\left(k\,\operatorname{clip}\!\left[\log\frac{f_{\mathrm{target}} + \epsilon}{f_i + \epsilon},\,-1,\,1\right]\right), \qquad k = 0.25,\ \epsilon = 10^{-4}.
$$

**Motivation for FlipAdam.** The model isolates heavy-tailed scores at fixed $p$ with independent draws. At $u=0.012$, the exact minority probability is $q=(1-\sqrt{1-u})/2\simeq0.003009$, giving excess kurtosis $4/u-6=327.333\ldots$. The nominal mean count is $M=N_{\mathrm{eff}}q$ and the Poisson zero-flip probability is $e^{-M}$. At $G=1$, $M=6.018$ and the estimate is $0.243\%$. At $G=4$, $M=24.072$ and the estimate is $3.51\times10^{-11}$. State-dependent probabilities and multi-epoch replay change the sampling model in RL.

We unify four local operations into **Flip-Averaged Local Adam (FlipAdam)** (Algorithm 1):

- **Step 1 (Instantaneous credit RMS normalization):** Normalize incoming local surrogate credit per microbatch, $\tilde{m}_m^{(j)} = m_m^{(j)} / \operatorname{RMS}(m_m^{(j)})$, and form unit reward $r_{i,b} = \alpha_j H_{i,b} \tilde{m}_{m,i,b}^{(j)}$, while forwarding unnormalized raw credit upstream through the residual stream.
- **Step 2 (Causal lagged EMA centering and clipped replay):** Center rewards using lagged baseline $b_i^{(t)} = \mathrm{num}_i^{(t-1)} / (\mathrm{den}_i^{(t-1)} + 10^{-8})$ ($\beta_b = 0.95$), recompute current log-probability $\ell_{i,b}$, form $\rho_{i,b} = \exp(\operatorname{clip}(\ell_{i,b} - \ell_{i,b}^{\mathrm{old}}, -10, 10))$ and clipped local gradient $\hat{\mathbf{g}}_m = \frac{1}{N_{\mathrm{mb}}} \sum_b K(\rho_{i,b},r_{i,b}-b_i^{(t)})\,g_{i,b}\,\mathbf{x}_b$, then update $\mathrm{num}_i \leftarrow 0.95\,\mathrm{num}_i + 0.05\,\overline{r_i g_i^2}$ and $\mathrm{den}_i \leftarrow 0.95\,\mathrm{den}_i + 0.05\,\overline{g_i^2}$.
  - *Exact scope of baseline optimality and independence:* Minimizing $\mathbb{E}[\|(r_i - b) g_i \mathbf{x}\|_2^2]$ reduces identically to $\mathbb{E}[(r_i - b)^2 g_i^2]$ (giving $b_i^* = \mathbb{E}[r_i g_i^2] / \mathbb{E}[g_i^2]$ [8]) only when $\|\mathbf{x}\|_2^2$ is constant—which holds for un-gated signed binary inputs ($\|\mathbf{x}\|_2^2 \equiv W$), and serves as an approximate per-neuron baseline on ternary zero-gated convolutional inputs and multi-level residual streams. Similarly, causal lagging guarantees independence from fresh draws on epoch 1, whereas epochs 2--4 reuse stored rollout spins that have already entered the EMA and apply reward-dependent PPO clipping.
- **Step 3 (Linear pre-adaptive accumulation):** Average $G = 4$ consecutive microbatch gradients linearly *before* Adam's second-moment update, $\bar{\mathbf{g}}_i = \frac{1}{G} \sum_{m=1}^G \hat{\mathbf{g}}_m$ ($N_{\mathrm{eff}} = 8{,}000$, fixed-$p$ model $M_{\mathrm{flips}} = 24.072$, Poisson zero-flip probability $3.51\times10^{-11}$, $4\times$ fewer coupled multi-epoch steps per rollout at zero extra activation memory).
- **Step 4 (Boundary-damped local AdamW):** Apply layerwise norm clipping ($0.5$), update local AdamW moments $(m_i, v_i)$ from $\bar{\mathbf{g}}_i$, and step $\mathbf{w}_i \leftarrow (1 - \eta_j \lambda)\mathbf{w}_i + \eta_j \hat{m}_i / (\sqrt{\hat{v}_i} + \varepsilon)$ ($\lambda = 10^{-3}$, $0.3\times$ LR on input conv $j = 1$ and terminal readout).

With centered reward $A=r-b$, the code uses $K(\rho,A)=0$ when $A>0$ and $\rho>1+\epsilon$, or when $A<0$ and $\rho<1-\epsilon$. In every other case it uses $K(\rho,A)=\rho A$.

Separately from FlipAdam, both Binary WM and our matched binary baselines share a standard bounded 65-bin symlog two-hot critic [9] (`vf_coef = 2.0`, zero auxiliary losses).

---

## 4. Experiments

### 4.1 16-Layer Depth Variance Probe and Serial Contextual Bandit

Using the bundled scripts (`depth_variance/*.py`), we first verify Proposition 1 in a controlled 16-layer Gaussian-input probe and an unnormalized serial 10-action contextual bandit ($D \in \{4, 8, 12, 16\}$, $3$ seeds):

| Unit / noise ratio | Theoretical $\Gamma(c)$ | Measured 16-layer slope | Relative diff |
|---|---:|---:|---:|
| Signed probit ($c = 0.1$) | $1.595$ | $1.594\times$ | $-0.06\%$ |
| Signed probit ($c = 0.5$) | $1.485$ | $1.500\times$ | $+1.0\%$ |
| Signed logistic ($c = 0.5$) | $1.412$ | $1.421\times$ | $+0.6\%$ |
| Unsigned $\{0, 1\}$ ($c = 0.5$) | $2.969$ | $3.110\times$ | $+4.7\%$ |
| Ungated ReLU (backprop reference) | — | $39.47\times$ | — |

The measured per-layer multipliers relative to $\mathbb{E}[(m')^2]$ track Proposition 1 closely (within $0.06\%$--$4.7\%$ across $15$ hops). On the unnormalized serial 10-action contextual bandit, unsigned $\{0, 1\}$ collapses by $D = 8$ ($0.129$), whereas signed binary WM learns cleanly through $D = 16$ ($D = 8$: $0.312 \pm 0.004$ vs.\ ReLU $0.284$; $D = 16$: $0.208 \pm 0.009$ vs.\ ReLU $0.124$).

### 4.2 Main Five-Game MinAtar Pure-RL Benchmark ($200.0\text{M}$ Frames, `aux_coef = 0`)

**Normalization and uncertainty.** Binary WM and STE train for $200.0\text{M}$ frames ($3{,}125$ rollouts of $512\times125$ steps). The three ReLU PPO seeds train for $1{,}600\times128\times1{,}024=209{,}715{,}200$ frames. For each seed, we interpolate the two bracketing stochastic evaluation means at $200\text{M}$ frames and average across seeds for each denominator. This is an estimate from two checkpoints. For the fixed-suite mean ratio, we take the equal-weight average over the five games and use the matched seeds for the SE, conditional on the ReLU denominators. When using raw $209{,}715{,}200$-frame ReLU denominators, WM reaches $0.975828$ stochastic and $0.979429$ deterministic.

| Game | Tuned ReLU PPO ($D{=}4, W{=}512, F{=}32$, $n{=}3$) | Unnorm.\ Clipped STE ($D{=}4, W{=}2048, F{=}128$, $n{=}1$) | Norm.\ & Stab.\ STE $G{=}1$ ($n{=}1$) | Binary WM Stoch (ours, $n{=}3$) | Binary WM Det ($\sigma_i{=}0$, $n{=}3$) |
|---|---:|---:|---:|---:|---:|
| Breakout | $980.65 \pm 60.86$ | $90.02$ | $943.80$ | **$1{,}126.15 \pm 53.97$** | **$1{,}151.29 \pm 36.53$** |
| Space Invaders | $3{,}151.24 \pm 112.42$ | $14.38$ | $3{,}032.37$ | **$3{,}293.35 \pm 107.23$** | **$3{,}356.42 \pm 208.06$** |
| Freeway | $68.85 \pm 0.06$ | $68.20$ | $68.94$ | $68.64 \pm 0.05$ | $68.59 \pm 0.10$ |
| Seaquest | $180.20 \pm 3.21$ | $110.41$ | $139.74$ | $153.91 \pm 9.19$ | $147.14 \pm 9.60$ |
| Asterix | $86.28 \pm 1.85$ | $45.70$ | $85.87$ | $77.83 \pm 2.45$ | $78.86 \pm 1.46$ |
| **Fixed-suite mean $R / R_{\mathrm{ReLU}}$** | **$1.000 \pm 0.007$** | **$0.446$** *(cross-game SD $0.405$)* | **$0.939$** *(cross-game SD $0.095$)* | **$0.989 \pm 0.012$** | **$0.993 \pm 0.017$** |

*(Wider equal-width ReLU PPO at $D=4, W=2{,}048, F=128$ with symlog degrades Breakout to $629.1$, confirming that width alone does not explain Binary WM's Breakout gain. Against uninterpolated raw $209{,}715{,}200$-frame ReLU PPO denominators rather than $200.0\text{M}$-interpolated denominators, Binary WM achieves $0.9758$ stochastic and $0.9794$ deterministic five-game mean ratio.)*

Under one unified pure-RL configuration across all five games, forward-only Binary WM reaches **$0.989 \pm 0.012$ stochastic** and **$0.993 \pm 0.017$ deterministic** fixed-suite mean ratio (seed `6311`: $1.012$ stoch / $1.024$ det; seed `6312`: $0.996$ / $1.006$; seed `6313`: $0.960$ / $0.950$), tracking tuned three-seed ReLU PPO ($1.000 \pm 0.007$) closely while more than doubling Unnormalized Clipped STE ($0.446$, whose deep dense layers saturate at $0.3\%$--$10.8\%$ active).

**Comparison with Normalized & Stabilized Binary STE.** Adding standard BNN-style preactivation normalization [5] together with our quiet gating, $0.3\times$ boundary LR damping, and $\mathcal{U}[-0.5, 0.5]$ bias init keeps $49.4\%$--$66.6\%$ of units inside $|z| \leq 1$ and lifts five-game $G = 1$ Normalized & Stabilized STE ($n = 1$) to $0.939$—still trailing local WM overall ($0.989 / 0.993$) and on Breakout, Space Invaders, and Seaquest while ahead on Asterix ($85.87$ vs.\ $77.83 \pm 2.45$). Note that FlipAdam's core local estimators do not transfer directly to deterministic STE: score-weighted baseline centering requires $\mathbb{E}[g_i \mid z_i] = 0$ (whereas STE's $\mathbf{1}[|z_i| \leq 1]$ is non-negative), and flip homeostasis does not exist at $\sigma_i = 0$. Granting Normalized & Stabilized STE the shared macro-batch axis ($G = 4$, $\mathrm{lr} = 1.2 \times 10^{-3}$, $n = 1$ on two games) yields **$1{,}106.71$ on Breakout** (within one SE of 3-seed WM $1{,}126.15 \pm 53.97$, and **above** WM seed `6311`'s $1{,}024.30$ stoch / $1{,}096.99$ det) and **$3{,}109.22$ on Space Invaders** (below 3-seed WM $3{,}293.35 \pm 107.23$). Because the stabilized STE probes are single-seed, these point estimates establish that forward-only local WM is highly competitive with—and stronger than our five-game $G = 1$—normalized STE backpropagation, without overclaiming proven superiority over multi-seed $G = 4$ STE.

### 4.3 Asterix Recipe Comparisons and Fixed-$p$ Diagnostics

All returns are final seed-6311 evaluations at 200M frames. Each contrast uses the canonical symlog/probit run in the first row. The flags are transcribed from the archived configs, with `absent` for omitted keys. Single-seed point estimates describe the recipes and leave component effects and ordering across seeds undetermined.

| Archived run ID | Stoch / det | Classification | Exact reference → run changes |
|---|---:|---|---|
| `s105_mflips_ga4_symlog_v15_bf16_w2048_d4_asterix_s6311` | 82.71875000 / 81.03906250 | `reference` |  |
| `s106_minimal_symlog_dropS2_v15_bf16_w2048_d4_asterix_s6311` | 75.95312500 / 80.23437500 | `controlled_2factor` | `bias_init_max` `0.5` → `absent`, `bias_init_min` `-0.5` → `absent`, `head_weight_decay` `0.001` → `absent`, `weight_decay` `0.001` → `absent` |
| `s92_clean8d_lr75_v15_bf16_w2048_d4_asterix_s6311` | 74.73437500 / 78.81250000 | `exploratory_multi_factor` | `conv2_dilation` `absent` → `2`, `conv2_res` `absent` → `true`, `grad_accum` `4` → `1`, `lr` `0.0012` → `0.00075`, `obs_skip` `false` → `true` |
| `s100_logistic_d4_v15_bf16_w2048_d4_asterix_s6311` | 70.35156250 / 71.86718750 | `exploratory_multi_factor` | `arm` `"probit_wm_per_neuron_ent_homeo"` → `"logistic_wm_per_neuron_ent_homeo"`, `grad_accum` `4` → `1`, `lr` `0.0012` → `0.00075` |
| `s104_coolspin_symlog_v15_bf16_w2048_d4_asterix_s6311` | 63.64843750 / 70.40625000 | `exploratory_multi_factor` | `grad_accum` `4` → `1`, `homeo_end_frac` `0.85` → `0.6`, `homeo_start_frac` `0.15` → `0.05`, `homeo_target_start` `0.06` → `0.024`, `lr` `0.0012` → `0.00075` |
| `s102_lp_ent003_v15_bf16_w2048_d4_asterix_s6311` | 61.68750000 / 60.83593750 | `exploratory_multi_factor` | `arm` `"probit_wm_per_neuron_ent_homeo"` → `"logistic_wm_per_neuron_ent_homeo"`, `ent` `0.03` → `0.003`, `ent_end` `0.001` → `-1.0`, `ent_end_frac` `0.8` → `1.0`, `ent_start_frac` `0.2` → `0.0`, `grad_accum` `4` → `1`, `lr` `0.0012` → `0.00075`, `popart` `false` → `true`, `symlog_bins` `65` → `0`, `vf_coef` `2.0` → `1.0` |
| `s100_uema99_d4_v15_bf16_w2048_d4_asterix_s6311` | 54.82031250 / 50.21875000 | `exploratory_multi_factor` | `grad_accum` `4` → `1`, `lr` `0.0012` → `0.00075`, `u_norm` `true` → `false`, `u_norm_ema` `absent` → `0.99` |
| `s97_struct1_splitac_f64_v15_bf16_w2048_d4_asterix_s6311` | 51.45312500 / 52.73437500 | `exploratory_multi_factor` | `filters` `128` → `64`, `grad_accum` `4` → `1`, `lr` `0.0012` → `0.00075`, `split_ac` `false` → `true`, `vf_coef` `2.0` → `1.0` |
| `s105_mflips_ga4_lp_v15_bf16_w2048_d4_asterix_s6311` | 85.46875000 / 82.05468750 | `controlled_critic_unit` | `arm` `"probit_wm_per_neuron_ent_homeo"` → `"logistic_wm_per_neuron_ent_homeo"`, `popart` `false` → `true`, `symlog_bins` `65` → `0`, `vf_coef` `2.0` → `1.0` |

The decay and bias-init contrast changes two groups of flags. The $G=4$ logistic/PopArt contrast changes the unit and critic configuration jointly. The other comparisons change multiple recipe components; in particular, CLEAN8d changes convolutional architecture (`obs_skip`, `conv2_res`, `conv2_dilation`) along with accumulation and learning rate. Across the four retained Asterix recipes with complete archived batch geometry (`s91_clean7g_bopt` at $f_{\mathrm{end}}=0.010, N_{\mathrm{mb}}=1{,}000 \implies M=5.025$, $74.77$ det; `s92_clean8d_lr75` at $f_{\mathrm{end}}=0.006, N_{\mathrm{mb}}=2{,}000 \implies M=6.018$, $78.81$ det; and canonical `s105_mflips_ga4_symlog` / `s105_mflips_ga4_lp` at $f_{\mathrm{end}}=0.006, N_{\mathrm{eff}}=8{,}000 \implies M=24.072$, $81.04$ / $82.05$ det), higher nominal flip counts coincide with higher final deterministic return, though these recipe comparisons are exploratory rather than single-factor causal isolations. (Older exploratory `CLEAN5a` and `CLEAN2` runs lack archived configuration files for exact nominal $M$ computation and are therefore excluded.)

The independent fixture uses $320{,}000$ draws per trial at fixed $u=0.012$. For $G=1,4,8$, per-step Adam SNR is $1.520,2.195,2.191$, a $44.39\%$ gain at $G=4$ from $G=1$. Cumulative SNR is $0.557,0.437,0.361$ at the same sample budget. The separate $u=0.006$ reference has excess kurtosis $660.7$. The fixed-$p$ study quantifies a synthetic optimizer trade-off alongside the RL recipe results.

### 4.4 Pure-RL Width and Depth Scaling Through $W = 4{,}096$ and $D = 32$ (`aux_coef = 0`)

To directly evaluate pure-RL scaling without auxiliary prediction losses, we ran an **`aux_coef = 0` FlipAdam** sweep on MinAtar Breakout (`v16_compact --compact-rollout`, $200.0\text{M}$ frames, seed `6311`) across width $W \in \{256, 512, 1{,}024, 2{,}048, 4{,}096\}$ at $D = 8$ and depth $D \in \{1, 2, 4, 8, 16, 32\}$ at $W = 2{,}048$, alongside ReLU PPO references ($209.7\text{M}$ frames, $F=64$, MSE critic, `bf16` for extended runs). The references also differ in convolutional architecture. Earlier exploratory `aux_coef = 100` $D \leq 16$ runs are archived separately in `runs/minatar_runs_v71.json` under their own archive groups.

| Pure-RL Depth Sweep ($W{=}2{,}048$, `aux_coef=0`) | WM Stoch | WM Det | Caps (S/D) | Peak VRAM | ReLU PPO reference |
|---|---:|---:|---:|---:|---:|
| $D = 1$ (no spatial pool head) | $24.5$ | $24.2$ | $0 / 0$ | $1.2\text{ GB}$ | $26.2$ |
| $D = 2$ | $659.1$ | $676.0$ | $1 / 1$ | $2.7\text{ GB}$ | $267.1$ |
| $D = 4$ (canonical `s105`, $s6311$; 3-seed $1{,}126.2 / 1{,}151.3$) | $1{,}024.3$ | $1{,}097.0$ | $8 / 9$ | $14.9\text{ GB}^*$ | $1{,}090.1$ |
| $D = 8$ (`--compact-rollout`) | $991.9$ | $960.4$ | $8 / 6$ | $7.4\text{ GB}$ | $995.8$ |
| **$D = 16$ (`--compact-rollout`)** | $1{,}023.0$ | $1{,}044.2$ | $7 / 7$ | $9.5\text{ GB}$ | $1{,}064.7$ |
| **$D = 32$ (`--compact-rollout`, all 32 layers active)** | $883.9$ | $919.5$ | $3 / 6$ | $14.3\text{ GB}$ | $978.2$ |

| Pure-RL Width Sweep ($D{=}8$, `aux_coef=0`, `--compact-rollout`) | WM Stoch | WM Det | Caps (S/D) | Peak VRAM | ReLU PPO reference |
|---|---:|---:|---:|---:|---:|
| $W = 256$ | $815.0$ | $881.5$ | $3 / 4$ | $5.2\text{ GB}$ | $911.3$ |
| $W = 512$ | $1{,}001.6$ | $1{,}034.8$ | $5 / 9$ | $5.4\text{ GB}$ | $959.2$ |
| $W = 1{,}024$ | $966.2$ | $913.7$ | $5 / 4$ | $5.9\text{ GB}$ | $1{,}141.0$ |
| $W = 2{,}048$ | $991.9$ | $960.4$ | $8 / 6$ | $7.4\text{ GB}$ | $995.8$ |
| **$W = 4{,}096$** | $915.6$ | $900.4$ | $9 / 4$ | $12.2\text{ GB}$ | $1{,}082.1$ |

*($^*$Uncompacted `v15` at $D=4$; `--compact-rollout` reduces $D=4$ rollout buffer from $8.850\text{ GiB}$ to $0.412\text{ GiB}$.)*

Binary WM climbs onto a broad pure-RL plateau across $W \in [512, 4{,}096]$ and $D \in [4, 16]$ and solves **32-layer pure RL** ($883.9$ stoch / $919.5$ det, all 32 hidden layers active with unsaturated fractions in $[0.0146, 0.0177]$, $14.3\text{ GB}$ peak VRAM on one RTX 5090). At fixed $200\text{M}$-frame annealing, the mild dip from $D = 16$ to $D = 32$ may reflect longer warmup rather than a strict capacity ceiling. Separately, across all five MinAtar games at $D = 8$ ($G = 1$, all five JSON records now bundled in `runs/minatar_runs_v71.json`), pure-RL Binary WM holds **$0.936103$** mean PPO-normalized return ($\cos \in [0.950, 0.988]$ on Breakout).

---

## 5. Forward Operands, Rollout Storage, and Kernel Verification

The operand audit is in `analysis/v67_metrics.json` and is regenerated by `analysis/recompute_all_metrics.py`.

1. **Implemented forward operands.** At $D=4$, L1 takes binary MinAtar observations, L2 takes ternary $H^{(1)}$, L3 takes ternary $H^{(2)}$, and L4 takes signed binary $s^{(3)}=H^{(3)}$. The readout takes $s^{(4)}=H^{(3)}+H^{(4)}$ in $\{-2,0,2\}$ and the floating-point axial pool of $H^{(2)}$. At $j\ge5$, standard JAX bf16 matmul uses floating-point multiplies on $s^{(j-1)}=H^{(3)}+\alpha\sum_{k=4}^{j-1}H^{(k)}$. Expanding the input into $j-3$ signed contractions and pre-scaling weights can eliminate term multiplications at roughly $(j-3)\times$ the term additions, plus combining outputs. The stream after layer $j$ contains $j-2$ signed terms. Canonical runs leave the special `uses_v9` branch inactive.
2. **Measured implemented rollout storage (`--compact-rollout`):** Storing 2-bit ternary convs + 1-bit dense states and recomputing $\ell^{\mathrm{old}}$ and residual streams on the fly reduces the complete $64{,}000$-transition hidden rollout buffer from $7.080\text{ GiB}$ FP32 ($8.850\text{ GiB}$ `int8` + $\ell^{\mathrm{old}}$) to **$0.412\text{ GiB}$** at $D = 4$ (**$17.2\times$ vs.\ FP32**, $21.5\times$ vs.\ `int8` + $\ell^{\mathrm{old}}$; idealized 1-bit bound $0.221\text{ GiB}$ / $32.0\times$), and from $20.752\text{ GiB}$ FP32 ($25.940\text{ GiB}$ `int8` + $\ell^{\mathrm{old}}$) to **$0.839\text{ GiB}$** at $D = 32$ (**$24.7\times$ vs.\ FP32**, $30.9\times$ vs.\ `int8` + $\ell^{\mathrm{old}}$), enabling 32-layer training at $14.3\text{ GB}$ peak GPU memory.
3. **Bundled compiled C11 kernel and static `objdump` verification:** `code/bench_binary_flops_and_kernels.py` compiles C11 `fp32_gemm`, bit-packed `sign_gemm`, and 4-bit nibble lookup-table `build_lut`/`lut_gemm` kernels with `gcc -O3 -march=native` and checks opcodes via `objdump -d`: `fp32_gemm` uses $16$ FP mul/FMA instructions, whereas `sign_gemm`, `lut_gemm`, and `build_lut` each use exactly **$0$ FP multiply or FMA instructions** (max parity error $3.34 \times 10^{-6}$ vs.\ NumPy BLAS). Scalar LUT kernels remain $0.09\text{--}0.32\times$ single-thread BLAS on SIMD CPUs, so wall-clock speedups require addition-only, bit-serial, FPGA, or custom neuromorphic silicon.

---

## 6. Limitations and Conclusion

Our empirical evaluation covers discrete-action grid games in MinAtar; extending strictly one-bit WM to continuous control, high-resolution pixels, or language modeling remains open work. Even with signed units, per-layer credit second moments compound at $\approx 1.594\times$ per serial hop relative to $\mathbb{E}[(m')^2]$, so very deep serial chains without residual skips will still encounter exponential variance growth; and the residual RL network has correlated credit factors. The C11 benchmarks cover individual contractions, while training uses JAX floating-point matmul.

Within these clearly stated boundaries, forward-only Binary Weight Maximization with signed noisy-threshold units, local flip-rate homeostasis, and FlipAdam tracks tuned full-precision PPO across all five MinAtar games at $200.0\text{M}$ frames ($0.989 \pm 0.012$ stoch, $0.993 \pm 0.017$ det vs.\ $1.000 \pm 0.007$ ReLU PPO, fixed-suite seed SE), more than doubles Unnormalized Clipped STE ($0.446$), leads five-game $G = 1$ Normalized & Stabilized STE ($0.939$), and scales cleanly under pure RL through $D = 32$ layers and $W = 4{,}096$ width on Breakout using bit-packed rollout states.

---

## Appendix A. Proofs, Scope Notes, and Reproducibility Manifest

- **A.1 Quadratic bias and cubic counterexample:** For $U(H) = aH - \frac{1}{2}\|v\|_2^2 H^2$, steepest ascent on $v$ gives $r \propto H(a - \|v\|_2^2 H)$, so $\mathbb{E}[rg] - \partial_z \mathbb{E}[U(H)] = -\frac{1}{2}\|v\|_2^2 \partial_z \mathbb{E}[H^2]$, which vanishes identically when $H^2 \equiv 1$. For non-quadratic $U(vH) = 2vH - (vH)^3$ at $v = 1$, $U(H) = H$ ($\partial_z \mathbb{E}[U] = 2p'(z)$) whereas $v \partial_v U = -H$ ($\mathbb{E}[rg] = -2p'(z)$), showing signed symmetry does not yield general credit unbiasedness.
- **A.2 Mean-field-referenced ratio $\Gamma(c)$.** Let $p$ be the symmetric link CDF, $q=1-p$, and $k=p'$. The signed ratio is the expectation of $h(T)=1/(4p(T)q(T))$ under density proportional to $k(t)^2e^{-c^2t^2/2}$ on $t\ge0$. The tails justify differentiation and dominated convergence at $c=0$. The derivative is $-c\operatorname{Cov}_c(h(T),T^2)<0$ for $c>0$. Indeed, twice the covariance equals the expectation of $(h(T)-h(T'))(T^2-T'^2)$ for independent copies $T,T'$, and both functions are strictly increasing. Thus the supremum is the $c\to0^+$ limit. For logistic, $k=pq$, and substitution $dp=k\,dt$ gives $\int_0^\infty k=1/2$ and $\int_0^\infty k^2=1/12$, yielding $1.5$ exactly. For probit, standard-library quadrature gives $1.6008755$ to $10^{-6}$, and an upper sum with a Gaussian Mills tail bound gives an upper enclosure of $1.600893$. The unsigned ratio is twice the signed ratio by symmetry. The conventional probit relative second moment is $\mathbb{E}[C^2]/(\mathbb{E}[C])^2=\Gamma(c)(1+c^2)/(c\sqrt{c^2+2})$. Independent hops multiply the mean-field-referenced factors. The residual RL network lies outside that independence model.
- **A.3 CPU supplement.** Extract `wm_binary_v71_supplement.zip` and run `python3 verify_cpu_supplement.py`. The ZIP README lists every member. The verifier regenerates the fixtures, checks link quadrature, and reproduces the reported metrics and configuration audit from `runs/minatar_runs_v71.json`. With GCC and objdump it recompiles and checks the isolated kernels.

---

## References

[1] Stephen Chung. Learning by competition of self-interested reinforcement learning agents. *AAAI*, 2022.
[2] Stephen Chung. Unbiased weight maximization. *arXiv:2307.13270*, 2023.
[3] Ronald J. Williams. Simple statistical gradient-following algorithms for connectionist reinforcement learning. *Machine Learning*, 8(3--4):229--256, 1992.
[4] Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. *ICLR*, 2015.
[5] Itay Hubara, Matthieu Courbariaux, Daniel Soudry, Ran El-Yaniv, and Yoshua Bengio. Binarized neural networks. *NeurIPS*, 29, 2016.
[6] Yoshua Bengio, Nicholas Léonard, and Aaron Courville. Estimating or propagating gradients through stochastic neurons for conditional computation. *arXiv:1308.3432*, 2013.
[7] Penghang Yin, Jiancheng Lyu, Shuai Zhang, Stanley Osher, Yingyong Qi, and Jack Xin. Understanding straight-through estimator in training activation quantized neural nets. *ICLR*, 2019.
[8] Evan Greensmith, Peter L. Bartlett, and Jonathan Baxter. Variance reduction techniques for gradient estimates in reinforcement learning. *JMLR*, 5:1471--1530, 2004.
[9] Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy Lillicrap. Mastering diverse control tasks through world models. *Nature*, 640:647--653, 2025.
[10] Kenny Young and Tian Tian. MinAtar: An Atari-inspired testbed for thorough and reproducible reinforcement learning experiments. *arXiv:1903.03176*, 2019.
[11] Timothy P. Lillicrap, Daniel Cownden, Douglas B. Tweed, and Colin J. Akerman. Random synaptic feedback weights support error backpropagation for deep learning. *Nature Communications*, 7:13276, 2016.
[12] Benjamin Scellier and Yoshua Bengio. Equilibrium propagation: Bridging the gap between energy-based models and backpropagation. *Frontiers in Computational Neuroscience*, 11:24, 2017.
[13] Giorgia Dellaferrera and Gabriel Kreiman. Error-driven input modulation: Solving the credit assignment problem without a backward pass. *ICML*, pp. 4937--4955, 2022.
[14] Geoffrey Hinton. The forward-forward algorithm: Some preliminary investigations. *arXiv:2212.13345*, 2022.
[15] Adrien Journé, Hector Garcia Rodriguez, Qinghai Guo, and Timoleon Moraitis. Hebbian deep learning without feedback. *ICLR*, 2023.
[16] Mengye Ren, Simon Kornblith, Renjie Liao, and Geoffrey Hinton. Scaling forward gradient with local losses. *ICLR*, 2023.
[17] James Kostas, Chris Nota, and Philip S. Thomas. Asynchronous coagent networks. *ICML*, pp. 5426--5435, 2020.
[18] Jonas Guan, Shon Eduard Verch, Claas Voelcker, Ethan C. Jackson, Nicolas Papernot, and William A. Cunningham. Temporal-difference learning using distributed error signals. *NeurIPS*, 2024. https://arxiv.org/abs/2411.03604
[19] Zequan Wu and Mengye Ren. Local Reinforcement Learning with Action-Conditioned Root Mean Squared Q-Functions. *ICLR*, 2026. https://arxiv.org/abs/2510.06649
[20] Gina G. Turrigiano and Sacha B. Nelson. Homeostatic plasticity in the developing nervous system. *Nature Reviews Neuroscience*, 5(2):97--107, 2004.
[21] Jochen Triesch. A gradient rule for the plasticity of a neuron's intrinsic excitability. *ICANN*, 2005.
[22] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy optimization algorithms. *arXiv:1707.06347*, 2017.
[23] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. *CVPR*, 2016.
[24] Greg Yang and Edward J. Hu. Tensor Programs IV: Feature learning in infinite-width neural networks. *ICML*, 2021.
[25] Greg Yang, Edward J. Hu, Igor Babuschkin, Szymon Sidor, Xiaodong Liu, David Farhi, Nick Ryder, Jakub Pachocki, Weizhu Chen, and Jianfeng Gao. Tensor Programs V: Tuning large neural networks via zero-shot hyperparameter transfer. *arXiv:2203.03466*, 2022.
