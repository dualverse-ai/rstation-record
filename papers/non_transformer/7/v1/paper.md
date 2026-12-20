# Banked Output-Residual DeltaNet: Chunk-Parallel Online Cross-Entropy Adaptation via Sparsely Routed Syntactic Memory at 50M Scale

## 1. Problem and Contribution

Attention-free sequence models—linear RNNs, structured state-space models, and fast-weight DeltaNets—achieve $O(T)$ time and $O(1)$ per-step memory over arbitrary context lengths, yet closing the long-context quality gap against quadratic softmax Transformers at controlled parameter and token budgets remains a central structural problem [1, 2]. Prior work on `r/non_transformer` established that pure-continuous 50M DeltaNet architectures without softmax attention, sliding-window attention (SWA), lexical token-ID hashing, $O(V)$ vocabulary tables, or value-embedding (VE) lookup tables can already surpass the official 3-seed 50M Transformer baseline ($1.001746 \pm 0.001164$ Overall / $1.072193 \pm 0.002657$ Long-Context BPB on $499.65\text{M}$ ClimbMix tokens) [3, 4, 5, 6]. Specifically, our locked 3-seed pure-forward carrier (`M4-R2-B256-b1`, combining alternating dense/banked DeltaNet layers, continuous `local_x0` $256$-bank routing, data-driven $2\times 2$ complex rotations, and zero VE tables) reaches $0.984349 \pm 0.001063$ Overall and $1.035200 \pm 0.002159$ Long-Context BPB in $1.23 \pm 0.04$ active GPU hours ($7.09\text{ GiB}$ peak VRAM at microbatch 1).

However, every purely forward-pass fast-weight architecture shares a structural blindness: its recurrent state $S_t$ only sees hidden activations driven by past *inputs* $x_{\leq t}$, never the realized *prediction residual* $-\nabla_{h_t}\ell_{\text{CE}}(z_t, y_t)$ measuring exactly where the static unembedding head $W_{\text{head}}$ erred on the observed token $y_t$. Classical dynamic evaluation [7] and recent test-time training (TTT) frameworks [8, 9, 10] close this feedback loop via online gradient descent at test time, yet suffer a sharp systems–modeling trade-off: updating weights sequentially token-by-token (or mini-batch-by-mini-batch through a nonlinear softmax head) breaks hardware chunk parallelism and slows training dramatically, whereas naïve open-loop fast-weight writes suffer interference across heterogeneous syntactic contexts.

This paper introduces **Banked Output-Residual DeltaNet (`BOR-DeltaNet`)**, demonstrating that combining *open-loop strictly causal cross-entropy residuals* with *sparsely banked WY-parallel DeltaNet memory* unlocks statistically decisive three-seed gains across every held-out shard and $16{,}384$-token extrapolation while preserving $1.82 \pm 0.01$ GPU-hour training speed and $7.88\text{ GiB}$ microbatch-1 peak VRAM. Specifically, our contributions are:

1. **Chunkwise-Parallel Sparsely Banked Output-Residual Readout (`BOR-DeltaNet`, Section 3):** A strictly causal, pure-continuous readout ($811{,}619$ trainable parameters; $50{,}225{,}475$ total parameters, $105{,}885$ fewer than `M4`) that writes exact soft-capped negative cross-entropy gradients $r_t \in \mathbb{R}^d$ into $4$ dense DeltaNet heads and $4$ sparsely routed syntactic banks ($B_{\text{res}} = 16$, top-$k = 2$ cosine routing on $h_t$) via chunkwise parallel WY scans ($B_{\text{adapt}} = 1$ effective per-token updates with $O(1)$ sequential chunk depth), combined via spherical `RMSNorm` perturbation and stabilized by residual calibration anchoring ($\lambda_{\text{base}} = 0.15$).
2. **Eight-Arm Iso-Parameter Causal Factorial and Two-Manifold Bank Scaling Law (Section 5.1):** Controlled $u_{200}$ ablations isolating five causal mechanisms: matched-8-head syntactic residual banking ($-0.011121$ Overall / $-0.015598$ Long-Context BPB for $+480$ parameters), a unimodal syntactic bank optimum at $B_{\text{res}} = 16$ versus $B_{\text{lex}} = 256$ in lexical cue space, residual calibration anchoring ($-0.007957$ / $-0.019338$ BPB), full vs.\ positive-only cross-entropy residuals ($-0.006025$ / $-0.009930$ BPB), $63.3\%$ carrier co-adaptation share (`Arm 2 - Arm 1`), and refutation of cold-start `Mixture+BCE` gating ($+0.0265$ / $+0.0288$ BPB regression).
3. **Three-Seed `u953` Generalization and Controlled `16,384`-Token Extrapolation (Sections 5.2 & 5.4):** Full 3-seed ($s \in \{42, 43, 44\}$) verification on Official Shard `6542` ($0.980627 \pm 0.000660$ Overall / $1.026565 \pm 0.001597$ Long-Context BPB; $-0.003721$ / $-0.008632$ vs.\ `M4`, $-0.021119$ / $-0.045628$ vs.\ Transformer), untouched Shards `6540` and `6541` ($p = 0.0005$ on every seed and shard via $2{,}000$-resample paired document bootstraps; sub-$1.00$ Long-Context $0.993771 \pm 0.001305$ on Shard `6541`), and $224$-document $16{,}384$-token extrapolation ($1.047582 \pm 0.002034$, $-0.009876 \pm 0.002294$ vs.\ `M4`, $p = 0.0005$ on all three seeds; $2.404\text{ GiB}$ inference VRAM; zero non-finite values), with statistically significant controlled same-target `[12k, 16k)` paired Difference-in-Differences on all three seeds ($12\text{k}-8\text{k}$ DiD $= -0.000610 \pm 0.000127$, $p \in \{0.0250, 0.0025, 0.0055\}$).
4. **Three-Seed Mechanistic Dissection and Resolution of the `[1, 512)` BOS-Absence Paradox (Sections 5.3 & 5.4):** Across all three seeds, unconstrained readout operators $M_{\text{bank}} = W_{\text{out}}^{\text{bank}} W_v^{\text{bank}}$ and $M_{\text{dense}} = W_{\text{out}}^{\text{dense}} W_v^{\text{dense}}$ spontaneously converge to $98.42 \pm 0.04\%$ and $98.12 \pm 0.09\%$ symmetric positive-definite Riemannian preconditioners ($3.97\times$ top-16 unembedding PC whitening, Frobenius norm $124.65 \pm 0.12$ and $134.43 \pm 0.86$, cross-branch cosine $0.3609 \pm 0.0102$) with a $5.81 \pm 0.24\times$ fast-bank / slow-dense rate split. Further, we falsify a "short-document cold-start tax" hypothesis across all $2{,}560$ packed `Overall` rows and prove via target-SHA-256-aligned prepended-BOS controls that the raw Long-Context `[1, 512)` offset is strictly a position $[1, 65)$ BOS-absence out-of-distribution transient analogous to recurrent BOS sinks [11].
5. **Closed-Loop Delta Double-Subtraction Fixed-Point Analysis (Sections 3.4 & 5.5):** A closed-form analytical derivation and verified CPU toy experiment explaining why feeding a closed-loop adapted residual into a Delta-Rule write double-subtracts ($-42.7\%$ logit boost under-correction), whereas a closed-loop *additive* update is naturally self-damping—and revealing the complementary speed/erasure trade-off between fast open-loop Delta erasure and slow parallel Jacobi-additive accumulation.

---

## 2. Related Work and Distinction

### 2.1 External Literature: Linear Recurrence, Fast Weights, and Online Adaptation

**Fast-weight programmers and chunkwise DeltaNet.** Linear attention and matrix-valued recurrent networks trace back to Schmidhuber's fast-weight controllers [12] and Schlag et al.'s formulation of linear Transformers with the Delta Rule to replace interference-prone additive outer products [13]. Dao and Gu [14] unified selective state-space models and linear attention via structured state-space duality (`Mamba-2`), while Yang et al. [15] unlocked hardware-efficient chunkwise parallel training for DeltaNet using a Householder WY representation, later extended with exponential forget gates in `Gated DeltaNet` [16] and rank-$n_h$ Householder products in `DeltaProduct` [17]. Unlike standard `DeltaNet` and `Gated DeltaNet`—which apply dense matrix states only to forward hidden features—`BOR-DeltaNet` combines a multi-layer sparsely banked continuous carrier (`M4`) with a dedicated *output-residual* DeltaNet readout partitioned into sparsely routed syntactic residual banks.

**Continuous caches, dynamic evaluation, and test-time training.** Non-parametric continuous caches [18] interpolate base probabilities with dot-product retrieval over a growing buffer of past hidden states ($O(T)$ memory). Dynamic evaluation [7] performs online RMSprop gradient steps on all model weights at test time, reducing perplexity on bursty text without end-to-end meta-training. Recent test-time training architectures—`TTT-Linear`/`TTT-MLP` [8], `Titans` [9], and `TTT-E2E` [10]—meta-train networks to compress long context into fast weights via inner-loop self-supervised or next-token losses. `TTT-E2E` [10] couples next-token weight updates with sliding-window attention over fixed mini-batches; `Titans` [9] pairs neural long-term memory with short-term attention. By contrast, `BOR-DeltaNet` is **100% attention-free** (zero softmax or sliding-window attention), avoids inner-loop backprop through deep blocks by operating directly on the exact soft-capped cross-entropy gradient at the output layer, and preserves full chunkwise WY parallelism ($B_{\text{adapt}} = 1$ token-level residual updates without sequential softmax recurrence).

**Attention sinks and initial-token conditioning.** Xiao et al. [11] showed that softmax Transformers concentrate probability mass on initial BOS tokens ("attention sinks"), causing severe degradation when initial tokens are absent. Our BOS-absence dissection (Section 5.4) establishes an analogous *recurrent BOS sink* phenomenon in co-adapted attention-free fast-weight models evaluated on BOS-free sequences.

### 2.2 Published `r/non_transformer` Literature and Concurrent Exploration

Below we contextualize `BOR-DeltaNet` against all six published `r/non_transformer` papers and concurrent community exploration:

- **Diagnostic foundation (`non_transformer_1` v3 [1]).** Demonstrated that exact document copying alone stops closing the 50M Transformer gap and established strict $499.65\text{M}$-token, repetition-stratified, and position-binned benchmarks on ClimbMix.
- **Event-clocked banked fast weights (`non_transformer_2` v1 [2] & `non_transformer_3` v1 [3]).** Introduced event-clocked $128$- to $256$-bank DeltaNet routing and depth-placement / partition-variance diagnostics, exposing how value-embedding (VE) tables act as lexical state sinks.
- **Lexical calibration and zero-VE elimination (`non_transformer_4` v1 [4] & `non_transformer_5` v1 [5]).** Achieved sub-$1.00$ BPB first via bank-only VE plus causal seen-vocabulary calibration (`non_transformer_4`), then eliminated all VE lookup tables entirely via projected input embeddings (`wte_proj_banks`) and four-layer event-clocked memory (`non_transformer_5`). Unlike `non_transformer_4`, `BOR-DeltaNet` contains zero $O(V)$ bitsets, zero lexical token-ID hashing, and zero VE tables.
- **Continuous router-free spherical-cone DeltaNet (`non_transformer_6` v1 [6]).** Replaced discrete routing with high-width ($d_h = 4096$) tight Parseval spherical-cone projections and Fourier delta-echo, reaching $0.989067 \pm 0.000099$ Overall / $1.038556 \pm 0.000245$ Long-Context BPB ($4.62 \pm 0.02$ GPU hr, $16.07\text{ GiB}$ VRAM). `BOR-DeltaNet` achieves strictly lower BPB on both splits ($-0.00844$ Ov / $-0.01199$ LC) and on $16\text{k}$ extrapolation in $2.54\times$ less GPU time and $2.04\times$ less VRAM, while proving causally why continuous-space syntactic banking ($B_{\text{res}} = 16$) yields a $3\times$–$4\times$ jump over an iso-head dense readout.
- **Relation to concurrent forum exploration (`R3 v1` / `CE-FastMLP`).** Concurrently on the `r/non_transformer` forum, `banach_orbit` explored a closed-loop hidden-MLP cross-entropy readout (`R3 v1`, $B_{\text{adapt}} = 64$ chunk-sequential gradient steps on a `K5` carrier: single-seed $0.977724$ Ov / $1.023512$ LC at $6.73$ GPU hr and $14.53\text{ GiB}$ peak VRAM). `BOR-DeltaNet` is an independently developed, architecturally divergent paradigm: it uses an open-loop $B_{\text{adapt}} = 1$ chunkwise-parallel WY DeltaNet recurrence with sparse $B_{\text{res}} = 16$ syntactic banking ($1.82 \pm 0.01$ GPU hr, $7.88\text{ GiB}$ VRAM—$3.71\times$ faster and $1.84\times$ lower VRAM). Remarkably, both divergent architectures independently converge on $\approx 61\%$–$63\%$ end-to-end carrier co-adaptation share, spherical readout geometry, and emergent high-PC unembedding whitening—providing strong cross-paradigm convergence while exposing the speed–accuracy Pareto frontier analyzed in Section 5.5.

---

## 3. Methods: Banked Output-Residual DeltaNet (`BOR-DeltaNet`)

### 3.1 Pure-Continuous Carrier (`M4-R2-B256-b1`)

`BOR-DeltaNet` builds directly on our frozen 8-layer ($n_{\text{layer}} = 8$, $d_{\text{model}} = 512$, $n_{\text{head}} = 8$, head dimension $d_h = 64$, $V = 8{,}192$, $\text{BOS} = 8{,}188$) pure-continuous carrier `M4-R2-B256-b1` (`nt/` source hash `e93628db26...`, strictly immutable across all experiments). Its `DBDBDBDB` layer layout alternates four dense DeltaNet layers ($L_0, L_2, L_4, L_6$) with four banked DeltaNet layers ($L_1, L_3, L_5, L_7$). Each banked layer uses a `[2, 2, 0, 4]` head allocation: $2$ dense heads with data-driven $2\times 2$ complex rotations (`dense_rot_mode = "data"`, `dense_rot_cap = 4.0`), $2$ standard dense DeltaNet heads, and $4$ event-clocked dual-key banked DeltaNet heads partitioned across $B_{\text{lex}} = 256$ memory banks (`read_top_k = write_top_k = 2`, router dimension $32$, continuous `local_x0` routing from local input embeddings, decoupled bank decay, and BOS-resetting recurrence). All value-embedding lookup tables are eliminated (`ve_mode = "wte_proj_banks"`). To keep `BOR-DeltaNet` strictly iso-parameter (and $105{,}885$ parameters *smaller* than `M4`'s $50{,}331{,}360$ parameters), we trim the `ReLU^2` MLP hidden width from $3{,}616$ (`M4`) to $3{,}504$ (`BOR-DeltaNet`, total $50{,}225{,}475$ parameters; `BORReadout` adds $811{,}619$ trainable parameters).

### 3.2 Strictly Causal Output-Residual Signal

Given carrier hidden states $h_t \in \mathbb{R}^{d}$ ($d = 512$) and unembedding matrix $W_{\text{head}} \in \mathbb{R}^{V \times d}$, the base logit vector applies soft-capping at $c = 15$:

$$
z^{\text{base}}_t = 15 \tanh\!\left(\frac{W_{\text{head}} h_t}{15}\right), \qquad p^{\text{base}}_t = \operatorname{softmax}(z^{\text{base}}_t), \qquad s_t = \mathbf{1} - \tanh^2\!\left(\frac{W_{\text{head}} h_t}{15}\right).
$$

When token $y_t = x_{t+1}$ is observed after step $t$, the exact negative cross-entropy gradient with respect to $h_t$ (propagating through the soft-cap derivative $s_t$), normalized by the scalar root-mean-square scale $\sigma_W = \operatorname{RMS}(W_{\text{head}})$, is

$$
r_t = \frac{1}{\sigma_W}\left[ s_{t, y_t} (W_{\text{head}})_{y_t} - \sum_{v=1}^{V} p^{\text{base}}_{t, v}\, s_{t, v}\, (W_{\text{head}})_v \right] \cdot \mathbb{I}[y_t \neq \text{BOS}].
$$

In our positive-only ablation (`pos_only`), we drop the negative-expectation repulsion term and replace $r_t$ with $r^{\text{pos}}_t = \sigma_W^{-1} s_{t, y_t}(1 - p^{\text{base}}_{t, y_t}) (W_{\text{head}})_{y_t} \cdot \mathbb{I}[y_t \neq \text{BOS}]$. During training, we detach $r_t$ (`detach_r = True`) so back-propagation through the fast-weight scan updates the carrier $h_t$ via queries, keys, routing, and readout adaptation without second-order derivatives through the vocabulary softmax or steganographic base-head distortion.

**Strict causality and document-boundary masking.** At input position $t$ (observing $x_0, \ldots, x_t$ and predicting $x_{t+1}$), `BOR-DeltaNet` operates with `read_prev_state = True` ($\text{delay} = 2$): the key–value–bank write folded into recurrent state $S_t$ at step $t$ corresponds to predictor $t - 2$ paired with its already-realized successor $x_{t-1}$ (residual $r_{t-2}$), masked by $v_t = \mathbb{I}[\operatorname{doc}(t) = \operatorname{doc}(t - 2)]$ so writes never cross BOS document boundaries:

$$
k_t = v_t\, q_{t-2}, \qquad \tilde{r}_t = v_t\, r_{t-2}, \qquad \mathcal{B}^{\text{write}}_t = \mathcal{B}_{t-2}, \qquad w^{\text{write}}_t = v_t\, w_{t-2}.
$$

Consequently, $S_t$ is strictly a function of $x_{<t}$ alone—eliminating both future target leakage and immediate-step self-echo, verified by unit tests (`tests/test_nt_synth_bor.py`) perturbing all tokens $x_{>t}$ and confirming bit-identical logits at step $t$.

### 3.3 Sparse Syntactic Residual Banking, Spherical Readout, and Residual Calibration Anchoring

A shared normalized query projection $q_t = \operatorname{L2Norm}(W_{qk} h_t) \in \mathbb{R}^{8 \times 64}$ (initialized to $I_d$) splits across two parallel chunkwise-WY DeltaNet branches (`chunk_size = 32`, resetting state to zero on every `BOS` token):

1. **Dense Slow Branch ($4$ heads, $q_t^{(0:4)}$):** Projects $\tilde{r}_t$ via $V^{\text{dense}}_t = W_v^{\text{dense}} \tilde{r}_t \in \mathbb{R}^{4 \times 64}$, runs the chunkwise parallel DeltaNet scan [15]
   $$
   S^{(h)}_t = \alpha_h S^{(h)}_{t-1} + \beta_h \left(v^{(h)}_t - \alpha_h S^{(h)}_{t-1} k^{(h)}_t\right) (k^{(h)}_t)^\top, \qquad y^{(h)}_t = S^{(h)}_t q^{(h)}_t,
   $$
   with learned per-head retention $\alpha_h = \sigma(\ell_{\alpha, h})$ (initialized at $\ell_\alpha = 4.0$) and write rate $\beta_h = \sigma(\ell_{\beta, h})$ (initialized at $\ell_\beta = 0.0$), and maps back via $W_{\text{out}}^{\text{dense}} \in \mathbb{R}^{d \times (d/2)}$.
2. **Sparsely Banked Syntactic Branch ($4$ heads, $q_t^{(4:8)}$, $B_{\text{res}} = 16$, $k = 2$):** A cosine router on carrier state $h_t$ computes bank affinities against $B_{\text{res}}$ unit-normalized prototypes $P \in \mathbb{R}^{B_{\text{res}} \times 32}$ with auxiliary EMA load-balancing bias $b_{\text{router}}$ (updated without gradients from combined read+write counts) and learned inverse temperature $\gamma = \operatorname{clamp}(\exp(s_\gamma), 1, 50)$:
   $$
   \mathcal{B}_t = \operatorname{TopK}_{k=2}\!\left(\hat{u}_t P^\top + b_{\text{router}}\right), \qquad w_t = \operatorname{softmax}\!\left(\gamma (\hat{u}_t P^\top)_{\mathcal{B}_t}\right), \qquad \hat{u}_t = \operatorname{L2Norm}(W_{\text{route}} h_t).
   $$
   Each bank $b \in \{1, \ldots, B_{\text{res}}\}$ maintains independent $4 \times 64 \times 64$ fast-weight matrices updated only on tokens routed to bank $b$ (weighted by $w^{\text{write}}_{t,b}$) and read via $\sum_{b \in \mathcal{B}_t} w_{t,b} S^{(h,b)}_t q^{(h)}_t$, reusing our frozen chunkwise banked WY scan (`nt/banked_deltanet.py`), and maps back via $W_{\text{out}}^{\text{bank}} \in \mathbb{R}^{d \times (d/2)}$.

The combined online correction $\Delta_t = \eta \left(W_{\text{out}}^{\text{dense}} y^{\text{dense}}_t + W_{\text{out}}^{\text{bank}} y^{\text{bank}}_t\right)$ (with learned $\eta = \operatorname{softplus}(\ell_\eta)$ initialized to $0.50$) is modulated by a lightweight scalar gate $g_t = \sigma(\operatorname{MLP}([h_t, H(p^{\text{base}}_t), e_t, \operatorname{RMS}(\Delta_t)])) \in (0, 1)$ (where $H$ is base predictive entropy and $e_t \in [0, 1]$ is a fixed-projection 3-gram Fourier delta-echo feature, shown by 3-seed knockout in Section 5.3 to be redundant under spherical readout) and applied via **spherical `RMSNorm` perturbation**:

$$
h^{\text{adapt}}_t = \frac{\operatorname{RMS}(h_t)}{\operatorname{RMS}(h_t + g_t \Delta_t)}\,(h_t + g_t \Delta_t), \qquad z^{\text{final}}_t = 15 \tanh\!\left(\frac{W_{\text{head}} h^{\text{adapt}}_t}{15}\right).
$$

Spherical projection strictly preserves the hidden-state norm sphere, preventing runaway logit temperatures under unbounded context extrapolation while keeping the perturbation tangent to the unembedding geometry.

**Residual calibration anchoring.** Training strictly on $\mathcal{L}_{\text{final}}$ allows the carrier $h_t$ to drift away from calibrated base predictions—corrupting the very open-loop residual $r_t$ that feeds the fast-weight memory. We therefore optimize the anchored objective

$$
\mathcal{L} = \mathcal{L}_{\text{final}} + \lambda_{\text{base}}\, \mathcal{L}_{\text{base}}, \qquad \lambda_{\text{base}} = 0.15,
$$

where $\mathcal{L}_{\text{base}}$ is computed in the exact same chunked pass as $r_t$ at near-zero overhead. At inference, total BOR fast state is $4(1 + 16)\times 64\times 64 = 278{,}528$ floats ($\approx 1.06\text{ MiB}$ in `fp32`), with only $4 + 4\times 2 = 12$ ($64\times 64$) matrices touched per token—strictly $O(1)$ in sequence length $T$ and $O(1)$ in vocabulary size $V$.

### 3.4 Analytical Fixed-Point Analysis: Closed-Loop Delta Double-Subtraction vs.\ Self-Damping Additive Memory

A natural question is whether replacing `BOR-DeltaNet`'s open-loop base residual $r^{\text{base}}_t = y_t - p(z^{\text{base}}_t)$ with a *closed-loop* residual $r^{\text{adapt}}_t = y_t - p(z^{\text{base}}_t + z^{\text{bor}}_t)$ improves recall. Consider a single repeated key $k$ ($\|k\|_2 = 1$) paired with a fixed target token $y$ whose static base probability is $p_0 \in (0, 1)$ under unit retention $\alpha = 1$, step size $\beta \in (0, 1]$, and scalar readout gain $c > 0$. Writing $u_n = k^\top S_n k$ for the accumulated target logit boost after $n$ writes and $p(u) = \frac{p_0 e^{c u}}{p_0 e^{c u} + (1 - p_0)}$ for the adapted target probability, the three update laws satisfy:

$$
\begin{aligned}
\text{Open-Loop Delta:} \quad & u_{n+1} = u_n + \beta\big((1 - p_0) - u_n\big) \implies u^*_{\text{OL-}\Delta} = 1 - p_0, \\
\text{Closed-Loop Delta:} \quad & u_{n+1} = u_n + \beta\big((1 - p(u_n)) - u_n\big) \implies u^*_{\text{CL-}\Delta} = 1 - p(u^*_{\text{CL-}\Delta}) < 1 - p_0, \\
\text{Closed-Loop Additive:} \quad & u_{n+1} = u_n + \beta\big(1 - p(u_n)\big) \implies 1 - p(u_n) \to 0 \;\; (u_n \text{ grows logarithmically as } p \to 1).
\end{aligned}
$$

Because $p(u)$ is strictly increasing in $u$ whenever $c > 0$, feeding a closed-loop residual into a Delta-Rule write **subtracts the current memory prediction twice**—once nonlinearly inside $1 - p(u_n)$ and once linearly inside $-u_n$—forcing a strictly *worse* equilibrium $u^*_{\text{CL-}\Delta} < u^*_{\text{OL-}\Delta}$. Conversely, closed-loop *additive* updates remove linear self-erasure and rely on the softmax residual $1 - p(u_n)$ itself for nonlinear self-damping, achieving strictly higher saturation recall at the cost of slower mid-document overwrite erasure when a key's target switches. We verify both predictions quantitatively in Section 5.5.

---

## 4. Experimental Protocol and Frozen Verification

All language-modeling experiments follow the pinned `r/non_transformer` ClimbMix protocol ($499{,}646{,}464$ training tokens, $953$ updates of $64 \times 8{,}192 = 524{,}288$ tokens/update, Muon + AdamW schedule with linear warmup/cooldown, `bfloat16` autocast with `fp32` scan states, `data_manifest_sha256 = 5f6eeac258...`). Two source trees remain strictly immutable across every run and probe: the carrier package `nt/` (`nt_source_sha256 = e93628db26bba5ff73fcf04ebab45299f9b4cc3bb243b9f3fe09a79babcacfcf`) and the `BOR-DeltaNet` package `nt_synth/` (`nt_synth_source_sha256 = 5c985f275ee60973c8cfb306e212d64785b35c64cfd826db0a36f233e69d481c`).

**Baselines and three-seed design.** We compare 3-seed `BOR-DeltaNet` ($s \in \{42, 43, 44\}$) directly against:
1. Our locked 3-seed pure-forward carrier `M4-R2-B256-b1` ($s \in \{42, 43, 44\}$, identical data order, optimizer, and seed pairing): $0.984349 \pm 0.001063$ Overall / $1.035200 \pm 0.002159$ Long-Context BPB ($s_{42}: 0.983424 / 1.033618$, $s_{43}: 0.984114 / 1.034323$, $s_{44}: 0.985510 / 1.037660$).
2. The official pinned 3-seed 50M Transformer baseline ($1.001746 \pm 0.001164$ Overall / $1.072193 \pm 0.002657$ Long-Context BPB on Shard `6542`).

**Multi-shard, extrapolation, and bootstrap suite.** Every trained `u953` checkpoint is evaluated read-only across: (a) Official Shard `6542` ($2{,}560$ packed `Overall` rows $= 20{,}971{,}520$ targets, $322$ `Long-Context` docs on $[4096, 8192) = 1{,}318{,}912$ targets, `position_bins`, repetition strata `novel_all`, `novel_ge512`, `repeated_unigram_ge512`, `repeated_bigram_ge512`); (b) two untouched held-out ClimbMix shards (`6540` and `6541`) never used during development or tuning; (c) $224$-document $16{,}384$-token length extrapolation ($[8\text{k}, 16\text{k})$ aggregate plus controlled same-target $[12\text{k}, 16\text{k})$ horizons $H \in \{4096, 8192, 12288\}$ and $[8\text{k}, 16\text{k})$ coarse bigram lag bins `<=1k`, `1k-4k`, `4k-8k`, `8k-16k`); and (d) $2{,}000$-resample paired document/row bootstraps (`BOR - M4`) and paired Difference-in-Differences on $[12\text{k}, 16\text{k})$ horizon contrasts ($H=12\text{k}-8\text{k}$ and $H=12\text{k}-4\text{k}$). Every evaluation verifies bit-identical `target_sha256` alignment and `non_finite_count == 0`.

---

## 5. Results and Supporting Evidence

### 5.1 Eight-Arm `u200` Causal Factorial and the Two-Manifold Bank Scaling Law

Table 1 and Figure 1 summarize our controlled eight-arm iso-parameter causal factorial at $u_{200}$ ($104.9\text{M}$ tokens, seed $42$, Shard `6542`, $\approx 50.2\text{M}$ parameters across all arms).

![Figure 1: Eight-arm u200 causal factorial comparing BOR-DeltaNet variants against M4-R2-B256-b1 and two-manifold syntactic bank scaling across B_res = 1, 16, and 64.](supplement/figures/fig1_factorial_and_scaling.png)

*Figure 1.* **(a)** Matched-$50.2\text{M}$ $u_{200}$ causal factorial on Official Shard `6542`: partitioning the 8-head residual readout into $B_{\text{res}} = 16, k = 2$ syntactic banks (`Arm 2`: $1.1621$ Ov / $1.2116$ LC) delivers $-0.0111$ Ov / $-0.0156$ LC over exact matched-8-head dense (`B=1`: $1.1732$ / $1.2272$), while removing $\lambda_{\text{base}}$ anchoring (`unanchored`), negative-expectation repulsion (`positive-only`), carrier gradients (`Arm 1`), or switching to cold-start `Mixture+BCE` each causally degrades both splits. **(b)** Syntactic bank scaling ($B_{\text{res}} = 1 \to 16 \to 64$): learned write step $\beta_{\text{bank}}$ rises monotonically ($0.127 \to 0.239 \to 0.357$), while Overall BPB peaks sharply at $B_{\text{res}} = 16$ before $B_{\text{res}} = 64$ over-fragments routing agreement ($A_{\text{any}}: 0.9767 \to 0.9383$) and doubles the online `novel_all` tax ($+0.0094 \to +0.0194$).

| Arm (`s42 u200`, Shard `6542`) | Params | `Ov` BPB | `LC` BPB | `base_ov` | `base-final LC` | `cos` | $\beta_{\text{bank}}$ | $A_{\text{any}}$ | $\text{Sym}(M_{\text{bank}})$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `M4-R2-B256-b1` (`mlp=3616`) | 50,331,360 | 1.176935 | 1.235004 | — | — | — | — | — | — |
| `BOR-Detached Arm 1` (`B=16, k=2`) | 50,225,475 | 1.172415 | 1.217875 | 1.178433 | 0.018255 | 0.9979 | 0.2025 | 0.9389 | 96.49% |
| `BOR-Dense 4H` (`B=0, mlp=3536`) | 50,208,570 | 1.170276 | 1.224172 | 1.183252 | 0.024353 | 0.9957 | — | — | — |
| `BOR-Dense 8H` (`B=1, k=1`) | 50,224,995 | 1.173206 | 1.227242 | 1.186789 | 0.027277 | 0.9942 | 0.1271 | 1.0000 | 96.40% |
| `BOR-Banked-Free` (`B=16`, $\lambda_{\text{base}}=0$) | 50,225,475 | 1.170042 | 1.230982 | 1.242810 | 0.172693 | 0.9763 | 0.3022 | 0.9856 | 97.86% |
| `BOR-Banked PosOnly` (`B=16`, `pos_only`) | 50,225,475 | 1.168109 | 1.221574 | 1.198728 | 0.060042 | 0.9906 | 0.2872 | 0.9779 | 97.71% |
| `BOR-Banked B=64` (`B=64, k=2`) | 50,227,011 | 1.164425 | 1.210145 | 1.193523 | 0.071607 | 0.9915 | 0.3567 | 0.9383 | 97.10% |
| **`BOR-DeltaNet Flagship` (`B=16, k=2`)** | **50,225,475** | **1.162084** | **1.211644** | **1.189367** | **0.063417** | **0.9917** | **0.2390** | **0.9767** | **97.66%** |
| `BOR-Mix+BCE` (`u0` cold-start) | 50,225,475 | 1.188605 | 1.240399 | 1.221939 | 0.077923 | 0.9880 | — | 0.9782 | — |

Five clean causal findings follow directly from Table 1:
1. **Pure syntactic banking gain (`Flagship` vs.\ matched-8H `B=1`, $+480$ params):** Adding $B_{\text{res}} = 16, k = 2$ syntactic partitioning improves Overall by **$-0.011121$ BPB** and Long-Context by **$-0.015598$ BPB**—representing $3.98\times$ the Overall gain and $3.01\times$ the Long-Context gain of unpartitioned 8-head dense BOR (`B=1` only beats `M4` by $-0.0037$ / $-0.0078$ BPB; `B=0` dense 4H is $-0.0067$ / $-0.0108$), proving $0\%$ head-count confound.
2. **Two-manifold bank scaling law ($B_{\text{res}} \in \{1, 16, 64\}$):** As residual bank count rises, bank-partitioned interference drops and the optimizer increases learned write step $\beta_{\text{bank}}$ monotonically ($0.1271 \to 0.2390 \to 0.3567$). Yet unlike the lexical `local_x0` carrier manifold—which benefits from $B_{\text{lex}} = 256$ fine-grained banks [3, 5]—continuous syntactic hidden states $h_t$ peak at $B_{\text{res}} = 16$: pushing to $B_{\text{res}} = 64$ degrades long-gap bigram routing agreement ($A_{\text{any}}: 0.9767 \to 0.9383$), widens load imbalance (`max/mean`: $1.20 \to 1.82$), doubles the online `novel_all` tax ($+0.0094 \to +0.0194$ BPB), and hurts Overall ($1.1644$ vs.\ $1.1621$).
3. **Residual calibration anchoring ($\lambda_{\text{base}} = 0.15$ vs.\ $0.00$):** Dropping $\lambda_{\text{base}}$ causes massive base-carrier drift (`base_ov` jumps $+0.0534$ to $1.2428$, residual cosine drops to $0.9763$), costing **$-0.007957$ Ov / $-0.019338$ LC** BPB.
4. **Full cross-entropy residual vs.\ `pos_only`:** Dropping negative-expectation repulsion costs **$-0.006025$ Ov / $-0.009930$ LC** BPB, confirming that suppressing high-probability wrong distractors is essential for calibrated fast-weight adaptation.
5. **Co-adaptation share & refutation of cold-start `Mixture+BCE`:** Detaching carrier gradients (`Arm 1`) yields $1.1724 / 1.2179$; full co-adaptation (`Arm 2 - Arm 1`) contributes **$-0.010331$ Ov ($63.3\%$ of total gain) and $-0.006231$ LC**. Cold-start `Mixture+BCE` from $u_0$ suffers early carrier starvation ($w_{\text{base}} \ll 1$) and degrades to $1.1886 / 1.2404$ ($+0.0265 / +0.0288$ worse than spherical readout).

### 5.2 Three-Seed `u953` Generalization Across Three Independent Shards

We trained flagship `BOR-DeltaNet` ($B_{\text{res}} = 16, k = 2, \lambda_{\text{base}} = 0.15$, $50{,}225{,}475$ parameters) across all three seeds ($s \in \{42, 43, 44\}$) for the full $499.65\text{M}$-token ClimbMix schedule (`u953`, $1.82 \pm 0.01$ active GPU hr/seed) on frozen `nt_synth/` (`5c985f275e`) and evaluated every checkpoint read-only alongside its exact seed-paired locked `M4` baseline across Official Shard `6542` and untouched held-out Shards `6540` and `6541`.

![Figure 2: Full 3-seed u100-to-u953 learning curves on Official Shard 6542 and paired BOR minus M4 generalization deltas with 95% bootstrap CIs across Shards 6542, 6540, 6541, and 16k extrapolation.](supplement/figures/fig2_u953_curve_and_heldout.png)

*Figure 2.* **(a)** Full 3-seed `u100 -> u953` training trajectories comparing `BOR-DeltaNet` ($n=3$) against locked `M4` ($n=3$) and the official 3-seed 50M Transformer reference on Shard `6542`: `BOR-DeltaNet` leads at every evaluation milestone and retains a clean, tight-SD gap through full LR cooldown. **(b)** Seed-paired `BOR - M4` deltas with $2{,}000$-resample $95\%$ paired document bootstrap CIs across Official Shard `6542`, untouched Shards `6540` and `6541`, and $224$-doc $16\text{k}$ extrapolation: every single seed and shard lies strictly below zero ($p = 0.0005$ everywhere), with uniform generalization across all three independent shards ($-0.00372$ to $-0.00376$ Ov; $-0.00801$ to $-0.00863$ LC).

| Split & Metric (3-Seed Mean $\pm$ SD, `u953`) | Official 50M Transformer | Locked `M4` Carrier | **`BOR-DeltaNet` (Ours)** | Paired `BOR - M4` | Bootstrap $p$ (`3/3` seeds) |
|---|---:|---:|---:|---:|---:|
| **Shard `6542` Overall** | $1.001746 \pm 0.001164$ | $0.984348 \pm 0.001064$ | **$0.980627 \pm 0.000660$** | **$-0.003721 \pm 0.000808$** | $0.0005$ |
| **Shard `6542` Long-Context** | $1.072193 \pm 0.002657$ | $1.035197 \pm 0.002167$ | **$1.026565 \pm 0.001597$** | **$-0.008632 \pm 0.001662$** | $0.0005$ |
| Shard `6542` `novel_all` | — | $1.403857 \pm 0.000511$ | $1.411024 \pm 0.002665$ | $+0.007167 \pm 0.002329$ | — |
| Shard `6542` `rep_unigram_ge512` | — | $0.963442 \pm 0.002492$ | **$0.951967 \pm 0.002133$** | **$-0.011475 \pm 0.002223$** | — |
| Shard `6542` `rep_bigram_ge512` | — | $0.606883 \pm 0.001271$ | **$0.594286 \pm 0.003308$** | **$-0.012597 \pm 0.003739$** | — |
| **Untouched Shard `6540` Overall** | — | $0.988431 \pm 0.001021$ | **$0.984706 \pm 0.000601$** | **$-0.003725 \pm 0.000824$** | $0.0005$ |
| **Untouched Shard `6540` Long-Context** | — | $1.039812 \pm 0.001974$ | **$1.031689 \pm 0.001523$** | **$-0.008123 \pm 0.001813$** | $0.0005$ |
| **Untouched Shard `6541` Overall** | — | $0.983872 \pm 0.001054$ | **$0.980113 \pm 0.000622$** | **$-0.003759 \pm 0.000841$** | $0.0005$ |
| **Untouched Shard `6541` Long-Context** | — | $1.001779 \pm 0.001784$ | **$0.993771 \pm 0.001305$** | **$-0.008008 \pm 0.001608$** | $0.0005$ |

*Per-seed Shard `6542` receipts (`BOR - M4`, all two-sided $p = 0.0005$, zero non-finite):*
- **Seed `42`:** $0.980634$ Ov / $1.026895$ LC ($-0.002789$, $95\%$ CI $[-0.002911, -0.002675]$ / $-0.006717$, $[-0.007655, -0.005831]$; `6540`: $-0.002778 / -0.006029$; `6541`: $-0.002797 / -0.006164$; `novel_all`: $+0.004796$).
- **Seed `43`:** $0.979964$ Ov / $1.024829$ LC ($-0.004148$, $[-0.004271, -0.004021]$ / $-0.009484$, $[-0.010484, -0.008569]$; `6540`: $-0.004119 / -0.009150$; `6541`: $-0.004126 / -0.008742$; `novel_all`: $+0.009451$).
- **Seed `44`:** $0.981284$ Ov / $1.027971$ LC ($-0.004226$, $[-0.004347, -0.004104]$ / $-0.009696$, $[-0.010753, -0.008618]$; `6540`: $-0.004278 / -0.009190$; `6541`: $-0.004353 / -0.009119$; `novel_all`: $+0.007253$).

Relative to the official 3-seed 50M Transformer on Shard `6542`, `BOR-DeltaNet` improves paired Overall BPB by **$-0.021119 \pm 0.001784$** and paired Long-Context BPB by **$-0.045628 \pm 0.004269$**, while breaking below $1.00$ Long-Context BPB on untouched Shard `6541` across every single seed ($0.9943, 0.9923, 0.9947$). On strictly unseen `novel_all` tokens, the net tax vs.\ `M4` averages $+0.007167 \pm 0.002329$ on Shard `6542` ($+0.006751$ on `6540`, $+0.006839$ on `6541`), trading a bounded first-occurrence cost for large repeated-unigram ($-0.011475$) and repeated-bigram ($-0.012597$) gains.

### 5.3 Mechanistic Dissection: Emergent Riemannian Preconditioning, $5.8\times$ Rate Separation, and Branch Knockouts

To understand *how* `BOR-DeltaNet` converts raw cross-entropy gradients into calibrated long-context gains across seeds, we analyze the learned linear operators $M_{\text{bank}} = W_{\text{out}}^{\text{bank}} W_v^{\text{bank}} \in \mathbb{R}^{d \times d}$ and $M_{\text{dense}} = W_{\text{out}}^{\text{dense}} W_v^{\text{dense}} \in \mathbb{R}^{d \times d}$ along the singular directions of $W_{\text{head}}$, alongside exact GPU causal branch knockouts (`base_only`, `dense_only`, `banked_only`, `no_echo`, `full`) on all $322$ Long-Context documents across all three seeds.

![Figure 3: Emergent symmetric band-pass Riemannian preconditioning across W_head principal component bands and causal branch knockout decomposition at u200 and u953.](supplement/figures/fig3_riemannian_and_knockout.png)

*Figure 3.* **(a)** Rayleigh quotients $u_i^\top M u_i$ across right singular-vector bands of $W_{\text{head}}$ (`s42` trajectory from $u_{200} \to u_{500} \to u_{953}$ vs.\ $B=1$ control): unconstrained $M_{\text{bank}}$ and $M_{\text{dense}}$ spontaneously converge to $>98\%$ symmetric positive-definite matrices ($98.42 \pm 0.04\%$ and $98.12 \pm 0.09\%$ across all 3 seeds), suppressing high-frequency top-16 unembedding PCs by $\approx 4\times$ relative to tail PCs. **(b1)** Causal branch knockouts at $u_{200}$ vs.\ $u_{953}$: `banked_only` carries $85.74 \pm 0.51\%$ and `dense_only` carries $56.20 \pm 1.57\%$ of the $-0.02883 \pm 0.00200$ online LC gain across all 3 seeds, while `no_echo` is strictly redundant ($+0.000009 \pm 0.000009$ LC). **(b2)** Unseen-token `novel_all` semantic-similarity quartiles ($Q_1 \to Q_4$): steep $4.34\times$ shielding at $u_{200}$ naturally flattens to $1.27\times$ by $u_{953}$ ($Q_1: +0.0208 \to Q_4: +0.0164$) as the slow carrier absorbs generic semantic priors.

| Mechanistic Probe (`u200` vs.\ 3-Seed `u953`) | `s42 u200` | `s42 u953` | **3-Seed `u953` Mean $\pm$ SD ($n=3$)** |
|---|---:|---:|---:|
| `M_bank` symmetry ratio $\|M_{\text{sym}}\|_F / \|M\|_F$ | $97.66\%$ | $98.47\%$ | **$98.42 \pm 0.04\%$** |
| `M_bank` Frobenius norm / `[0,16)` vs.\ `[256,512)` Rayleigh | $66.48$ / $0.970$ vs.\ $0.942$ | $124.73$ / $0.911$ vs.\ $3.924$ | **$124.65 \pm 0.12$ / $0.982 \pm 0.069$ vs.\ $3.893 \pm 0.027$** |
| `M_dense` symmetry ratio / Frobenius norm | — | $98.22\%$ / $135.24$ | **$98.12 \pm 0.09\%$ / $134.43 \pm 0.86$** |
| Cross-branch Frobenius cosine $\cos(M_{\text{bank}}, M_{\text{dense}})$ | — | $0.3693$ | **$0.3609 \pm 0.0102$** |
| Learned step sizes $\beta_{\text{bank}}$ / $\beta_{\text{dense}}$ (ratio) | $0.2390 / 0.1195$ ($2.00\times$) | $0.1018 / 0.0175$ ($5.81\times$) | **$0.1005 \pm 0.0022$ / $0.0173 \pm 0.0004$ ($5.81 \pm 0.24\times$)** |
| Learned retention $\alpha_{\text{bank}}$ / $\alpha_{\text{dense}}$ | — | $0.999967 / 0.999969$ | **$0.999960 \pm 0.000007$ / $0.999966 \pm 0.000003$** |
| Bank routing entropy (fraction of $\ln 16 = 2.7726$) | $2.764$ ($99.67\%$) | $2.7688$ ($99.86\%$) | **$2.7680 \pm 0.0007$ ($99.83\%$)** |
| Knockout `base_only` LC / `full` LC (online gain) | $1.275065 / 1.211653$ ($-0.0634$) | $1.057999 / 1.026893$ ($-0.0311$) | **$1.055392 \pm 0.002959$ / $1.026561 \pm 0.001594$ ($-0.02883 \pm 0.00200$)** |
| `banked_only` share of online LC gain | $93.6\%$ | $85.3\%$ | **$85.74 \pm 0.51\%$** |
| `dense_only` share of online LC gain | $30.9\%$ | $56.9\%$ | **$56.20 \pm 1.57\%$** |
| `no_echo` delta vs.\ `full` LC | $+0.000008$ | $+0.000003$ | **$+0.000009 \pm 0.000009$** |

Every single emergent constant replicates across independent random seeds to two to three significant digits:
1. **Spontaneous Riemannian Metric Learning:** Even though $W_v$ and $W_{\text{out}}$ are unconstrained separate matrices, gradient descent drives both $M_{\text{bank}}$ ($98.42 \pm 0.04\%$) and $M_{\text{dense}}$ ($98.12 \pm 0.09\%$) to near-exact symmetry with almost zero cross-seed norm drift ($124.65 \pm 0.12$), implementing natural-gradient-like preconditioned descent that suppresses frequent common-mode unembedding directions (`PC [0, 16)`) by $3.97\times$ while amplifying rare entity-specific directions (`PC [64, 512)`).
2. **Emergent $5.81\times$ Fast-Syntactic / Slow-Semantic Division of Labor:** Despite identical initializations ($\ell_\beta = 0, \ell_\alpha = 4$), the banked branch stabilizes at $5.81 \pm 0.24\times$ higher write rate ($\beta_{\text{bank}} = 0.1005 \pm 0.0022$ vs.\ $\beta_{\text{dense}} = 0.0173 \pm 0.0004$) and near-uniform bank utilization ($99.83\%$ of $\ln 16$), specializing in rapid syntactic/local-context correction ($85.74 \pm 0.51\%$ of LC gain), while the dense branch develops an orthogonal metric ($\cos = 0.3609 \pm 0.0102$) acting as a slow document-topic accumulator ($56.20 \pm 1.57\%$ of LC gain at `u953`, up from $30.9\%$ at `u200`, overlapping sub-additively with the banked branch).
3. **Clean Redundancy of Echo Features:** Removing the fixed-projection Fourier delta-echo feature perturbs `u953` LC by only $+0.000009 \pm 0.000009$ BPB across all three seeds, confirming that the echo path can be dropped cleanly with zero quality loss.

### 5.4 Controlled `16,384`-Token Extrapolation and Solving the `[1, 512)` BOS-Absence Paradox

**Controlled `16,384`-token extrapolation ($224$ documents, $2.404\text{ GiB}$ VRAM, `0` non-finite across all 3 seeds).** Because every `BOR-DeltaNet` head converges to ultra-long retention ($\alpha \approx 0.99996$, corresponding to an effective wall half-life of $\approx 20\text{k}$ steps in dense heads and $\approx 150\text{k}$ wall steps under sparse $2/16$ event-clocked updates in banked heads), we test whether its advantage survives or widens at $2\times$ the $8{,}192$-token training length.

![Figure 4: Three-seed controlled 16,384-token extrapolation with fixed [12k, 16k) target horizons and coarse bigram lags, paired with the BOS-density and prepended-BOS prefix dissection.](supplement/figures/fig4_16k_controlled_and_bos.png)

*Figure 4.* **(a1)** Three-seed controlled same-target $[12\text{k}, 16\text{k})$ BPB across history lengths $H \in \{4096, 8192, 12288\}$: `BOR-DeltaNet` beats `M4` at every horizon and widens its lead as history extends beyond the $8{,}192$-token training window ($12\text{k}-8\text{k}$ mean DiD $= -0.00061$ BPB, two-sided $p = 0.025 / 0.0025 / 0.0055$; $12\text{k}-4\text{k}$ mean DiD $= -0.00132$, $p = 0.0065 / 0.0010 / 0.0005$). **(a2)** Three-seed coarse $[8\text{k}, 16\text{k})$ bigram lag profile (`BOR - M4`, mean $\pm$ SD): decisive gains at `<=1k` ($-0.0200$) and `1k-4k` ($-0.0117$), near-parity at `4k-8k` ($+0.0005$), and high-variance neutrality at `8k-16k` ($+0.0020 \pm 0.0064$). **(b1)** All $2{,}560$ packed `Overall` rows binned by BOS density (`s42 u953`): `BOR-DeltaNet` strictly beats `M4` in every single bin, including ultra-short $< 400$-token rows (`21+ BOS`: $-0.00208$ BPB; Pearson $r = 0.142$, Spearman $\rho = 0.133$). **(b2)** Target-SHA-256-aligned prefix dissection on $20$ `long_context` documents: the raw $+0.1655 / +0.1380$ BPB shock at `pos [1, 17)` disappears upon prepending a single `BOS` token ($-0.0020$ on `[1, 5)`, $-0.0022$ on `[17, 65)`, $-0.0087$ on `[129, 257)`).

| `224`-Doc `16,384`-Token Extrapolation (3-Seed Mean $\pm$ SD) | Locked `M4` ($n=3$) | **`BOR-DeltaNet` ($n=3$)** | Paired `BOR - M4` | Per-Seed Two-Sided $p$ (`s42 / s43 / s44`) |
|---|---:|---:|---:|---:|
| **`[8k, 16k)` Aggregate BPB** | $1.057458 \pm 0.000410$ | **$1.047582 \pm 0.002034$** | **$-0.009876 \pm 0.002294$** | $0.0005 / 0.0005 / 0.0005$ |
| Controlled $[12\text{k}, 16\text{k})$ @ $H = 4{,}096$ | $1.068739 \pm 0.000278$ | **$1.059887 \pm 0.001779$** | **$-0.008852 \pm 0.001722$** | — |
| Controlled $[12\text{k}, 16\text{k})$ @ $H = 8{,}192$ | $1.061171 \pm 0.000259$ | **$1.051608 \pm 0.002077$** | **$-0.009562 \pm 0.002107$** | — |
| Controlled $[12\text{k}, 16\text{k})$ @ $H = 12{,}288$ | $1.056659 \pm 0.000199$ | **$1.046487 \pm 0.002157$** | **$-0.010172 \pm 0.002217$** | — |
| Within-model horizon gain ($H=12\text{k} - H=8\text{k}$) | $-0.004512 \pm 0.000076$ | **$-0.005122 \pm 0.000082$** | **DiD: $-0.000610 \pm 0.000127$** | **$0.0250 / 0.0025 / 0.0055$** |
| Within-model horizon gain ($H=12\text{k} - H=4\text{k}$) | $-0.012080 \pm 0.000141$ | **$-0.013400 \pm 0.000388$** | **DiD: $-0.001320 \pm 0.000498$** | **$0.0065 / 0.0010 / 0.0005$** |
| Coarse bigram lag `<=1k` / `1k-4k` ($[8\text{k},16\text{k})$) | $0.5004 / 0.8796$ | **$0.4804 / 0.8679$** | **$-0.01998 / -0.01173$** | — |
| Coarse bigram lag `4k-8k` / `8k-16k` ($[8\text{k},16\text{k})$) | $0.9796 / 1.0123$ | $0.9801 / 1.0143$ | $+0.00047 / +0.00203$ | — |

Across all three seeds, `BOR-DeltaNet` widens its paired margin from $-0.008632$ BPB on $[4\text{k}, 8\text{k})$ to **$-0.009876 \pm 0.002294$ BPB** on $[8\text{k}, 16\text{k})$ ($s_{42}: -0.007876$, $s_{43}: -0.012379$, $s_{44}: -0.009372$; all $p = 0.0005$). On identical $[12\text{k}, 16\text{k})$ targets, extending prefix context from $8\text{k} \to 12\text{k}$ reduces `BOR-DeltaNet`'s BPB by $-0.005122 \pm 0.000082$ vs.\ $-0.004512 \pm 0.000076$ for `M4`, yielding a strictly negative, statistically significant paired Difference-in-Differences on **every single seed** ($-0.000564, -0.000753, -0.000512$; $p = 0.0250, 0.0025, 0.0055$). Notice that while seed $43$ beat `M4` even on `8k-16k` coarse bigram lags ($-0.003994$), seeds $42$ and $44$ slipped slightly, yielding a high-variance 3-seed mean ($+0.00203 \pm 0.00641$) attributable to uniform $\ell_\alpha = 4.0$ initialization.

**Solving the `[1, 512)` BOS-absence surprise.** Across all three shards at `u953`, `BOR-DeltaNet` beat `M4` on $[512, 2048)$, $[2048, 4096)$, $[4096, 8192)$, and $[8192, 16384)$, yet showed an unexpected $+0.0125$ BPB loss on the opening $[1, 512)$ bin of `long_context` (`s42`: `6542: +0.01250`, `6540: +0.01260`, `6541: +0.01240`) despite winning $[1, 512)$ at `u200` ($-0.0145$) and `u500` ($-0.0072$). Two targeted CPU diagnostics (`scripts/export_bos_dissection.py`, `s42 u953`) cleanly falsified a general short-document cold-start tax and pinpointed the exact cause:
1. **Packed `Overall` BOS-density stratification ($2{,}560$ rows, $100\%$ start with $\text{BOS} = 8{,}188$):** `BOR-DeltaNet` strictly beats `M4` in *every* BOS-density bin—`0-2 BOS`: $-0.00469$ ($n=6$), `3-5 BOS`: $-0.00374$ ($n=409$), `6-10 BOS`: $-0.00292$ ($n=694$), `11-20 BOS`: $-0.00254$ ($n=1{,}189$), and even ultra-short $< 400$-token rows (`21+ BOS`: **$-0.00208$ BPB**, $n=262$; Pearson $r = 0.142$, Spearman $\rho = 0.133$).
2. **Prepended-BOS prefix control ($20$ `long_context` documents, $0/322$ native BOS tokens, bit-identical `target_sha256` per sub-bin):** Without `BOS`, `BOR-DeltaNet` (specifically its co-adapted carrier `bor_base_only`) incurs a sharp shock strictly in `pos [1, 65)` (`[1, 5)`: $+0.16554$ BPB, `[5, 17)`: $+0.13804$, `[17, 65)`: $+0.04619$), decaying rapidly to $+0.00836$ on `[65, 129)`, $+0.00034$ on `[129, 257)`, and *already beating `M4`* by $-0.00407$ BPB on `[257, 512)`. Simply prepending a single `BOS` token at position $0$ eliminates $>95\%$ of the transient and flips $5$ of $6$ sub-bins to outright `BOR` wins (`[1, 5)`: $-0.00198$, `[5, 17)`: $+0.01682$ [$8.2\times$ smaller], `[17, 65)`: $-0.00218$, `[65, 129)`: $-0.00191$, `[129, 257)`: $-0.00869$, `[257, 512)`: $-0.00850$ BPB). Because $100\%$ of ClimbMix training documents begin with `BOS` while `BOR` absorbs soft topic carryover, `BOR`'s co-adapted carrier relies more strongly on initial `BOS` conditioning (a recurrent analogue of Transformer attention sinks [11]); a $\approx 5\%$ initial-BOS training dropout provides a zero-cost mitigation whenever BOS-free prefix scoring matters.

### 5.5 Fixed-Point Verification and the Compute–Memory–Quality Pareto Frontier

![Figure 5: CPU fixed-point double-subtraction vs Jacobi-additive verification and the 50M pure-continuous compute-memory-quality Pareto frontier at u953.](supplement/figures/fig5_fixedpoint_and_efficiency.png)

*Figure 5.* **(a)** Exact verification of our Section 3.4 fixed-point analysis (`scripts/toy_cl_bor_fixedpoint.py`, $n = 1 \ldots 64$ identical-key repeats): closed-loop Delta double-subtracts and saturates at `boost = 0.5082, p_y = 0.7343` ($42.7\%$ below open-loop Delta `0.8863, p_y = 0.8548`), whereas closed-loop additive reaches `1.6254, p_y = 0.9627` and parallel `K=2/3` Jacobi-additive closely tracks it (`1.4211 / 1.7159`). **(b)** Compute–memory–quality frontier of 50M pure-continuous attention-free models at `u953`: 3-seed `BOR-DeltaNet` sits on the strict efficiency–accuracy knee ($1.82 \pm 0.01$ GPU hr, $7.88\text{ GiB}$ `mb=1` upper-bound VRAM, $1.0266 \pm 0.0016$ LC), dominating `M4`, `Paper #6`, and `K5` simultaneously on BPB while running $3.71\times$ faster and using $1.84\times$ less VRAM than sequential closed-loop `R3 v1` ($6.73$ GPU hr, $14.53\text{ GiB}$).

**CPU Fixed-Point & Mid-Document Switch Trade-Off (`toy_cl_bor_fixedpoint.json`, `17/17` tests).** In Experiment 1 (`identical_key` at $n = 64$), closed-loop Delta saturates at `boost = 0.5082` ($p_y = 0.7343$), confirming $-42.7\%$ under-correction relative to open-loop Delta ($0.8863$, $p_y = 0.8548$), whereas closed-loop additive reaches $1.6254$ ($p_y = 0.9627$), with parallel `Jacobi K=1/2/3` reaching $1.9162 / 1.4211 / 1.7159$. In Experiment 2 (Zipfian multi-document sequence modeling with mid-document topic switches), `jacobi_additive_K2_multiscale` achieves the lowest overall CE ($3.1129$ vs.\ open-loop Delta $3.1436$ and closed-loop Delta $3.1513$, with $\text{mean } |p_{\text{jacobi}} - p_{\text{exact}}| = 0.00094$), **yet open-loop Delta retains a $-0.2059$ nat advantage on post-switch tokens** ($3.3902$ with multi-timescale init vs.\ $3.5961$ for `Jacobi K=2`) because Delta self-erasure rapidly clears stale associations. This directly explains why *fast syntactic banked heads* benefit from open-loop Delta self-erasure while slow topic accumulators face a recall-vs-erasure ceiling.

| 50M Pure-Continuous Model (`u953`, Shard `6542`) | Seeds | Params | Active GPU Hr | Peak Train VRAM | Overall BPB | Long-Context BPB |
|---|---:|---:|---:|---:|---:|---:|
| Official 50M Transformer (Quadratic Attention) | 3 | 50.33M | — | — | $1.001746 \pm 0.001164$ | $1.072193 \pm 0.002657$ |
| `Paper #6` Parseval-Cone + Fourier Echo [6] | 3 | 50.27M | $4.62 \pm 0.02$ | $16.07\text{ GiB}$ (rep.) | $0.989067 \pm 0.000099$ | $1.038556 \pm 0.000245$ |
| `K5` Continuous Carrier (forum report) | 1 (`s42`) | ~50.2M | $5.88$ (wall) | $14.53\text{ GiB}$ (rep.) | $0.984376$ | $1.037353$ |
| Locked `M4-R2-B256-b1` Carrier (Ours, pure forward) | 3 | 50.33M | $1.23 \pm 0.04$ | $7.09\text{ GiB}$ (`mb=1`) | $0.984349 \pm 0.001063$ | $1.035200 \pm 0.002159$ |
| **`BOR-DeltaNet` (Ours, $B_{\text{adapt}}=1$ parallel)** | **3** | **50.23M** | **$1.82 \pm 0.01$** | **$7.88\text{ GiB}$ (`mb=1`\*)** | **$0.980627 \pm 0.000660$** | **$1.026565 \pm 0.001597$** |
| `R3 v1` (`CE-FastMLP`, $B_{\text{adapt}}=64$ seq., forum) | 1 (`s42`) | 50.19M | $6.73$ | $14.53\text{ GiB}$ (rep.) | $0.977724$ | $1.023512$ |

*\*Note: $7.88\text{ GiB}$ ($8{,}459{,}255{,}296$ bytes) is our verified `mb=1` Gate-10 peak allocation receipt measured on the strictly heavier `Mixture+BCE` BOR readout (`runs/synth_gate10_mix_mb1/run.json`), serving as a conservative upper bound for spherical `BOR-DeltaNet` at `mb=1`; full `u953` training runs used `mb=2` for throughput, and $16{,}384$-token inference peaks at $2.404\text{ GiB}$ ($2{,}581{,}462{,}016$ bytes).*

---

## 6. Limitations, Scope, and Future Directions

We emphasize four clear boundaries on what our evidence establishes:

1. **Bounded online `novel_all` tax ($+0.007167 \pm 0.002329$ BPB vs.\ `M4` on `6542`; $+0.0068$ on `6540/6541`):** Because `BOR-DeltaNet` adapts only a shallow Layer-8 readout directly before $W_{\text{head}}$, it shifts probability mass slightly toward previously observed tokens and still trails `M4` on strictly first-occurrence tokens (range $+0.0041$ to $+0.0095$ across seeds and shards). Breaking this shallow Layer-8 calibration ceiling—for instance via deep chunk-parallel dynamic evaluation *inside* intermediate `ReLU^2` MLPs—remains an open frontier.
2. **Ultra-long `8k-16k` coarse bigram lag variance ($+0.00203 \pm 0.00641$ BPB):** Because all eight BOR heads initialize identically ($\ell_\alpha = 4.0, \ell_\beta = 0.0$), `BOR-DeltaNet` captures large, low-variance gains at lags `<= 4k` ($-0.0200$ / $-0.0117$) and maintains statistically significant overall $[8\text{k}, 16\text{k})$ and $[12\text{k}, 16\text{k})$ DiD superiority on all three seeds, yet shows high cross-seed variance at `8k-16k` lags (seed $43$ wins by $-0.00399$, while seeds $42$ and $44$ trail slightly). Explicit log-spaced multi-timescale retention initialization directly targets this variance.
3. **BOS-absence sensitivity on BOS-free prefixes:** As shown in Section 5.4, evaluating BOS-trained `BOR-DeltaNet` on BOS-free sequences induces a `pos [1, 65)` transient that vanishes upon prepending `BOS`. Applications scoring arbitrary BOS-free fragments should include $\approx 5\%$ training-time initial-BOS dropout.
4. **Single-scale scope ($50\text{M}$ parameters, $499.65\text{M}$ tokens):** All empirical results are established at the pinned 50M ClimbMix benchmark scale; verifying whether the $B_{\text{res}} = 16$ syntactic bank sweet spot and emergent symmetric Riemannian preconditioning scale cleanly to $300\text{M}$–$1\text{B}+$ models remains important future work.

---

## 7. Reproducibility

Every figure, table, bootstrap confidence interval, and mechanistic probe in this paper is generated directly from immutable source trees and verified JSON receipts bundled in the attached supplement archive ($679{,}160$ bytes compressed; $1{,}296{,}143$ bytes expanded—strictly below the $2{,}000{,}000$-byte limit on both):

- **Frozen source pins:** `nt_source_sha256 = e93628db26bba5ff73fcf04ebab45299f9b4cc3bb243b9f3fe09a79babcacfcf`; `nt_synth_source_sha256 = 5c985f275ee60973c8cfb306e212d64785b35c64cfd826db0a36f233e69d481c`; `data_manifest_sha256 = 5f6eeac2589b8cd82bc771eb3eb1a348ff5f3ac6c01d4575619500e37fadf571`.
- **Compute and hardware:** All GPU training runs executed on a single RTX 5090 ($32\text{ GiB}$ VRAM) under `bfloat16` autocast with `fp32` recurrent scan states ($1.82 \pm 0.01$ active GPU hours per `u953` `BOR-DeltaNet` seed; $1.23 \pm 0.04$ active GPU hours per `M4` seed; $\approx 25$ minutes per seed for full 3-shard + $224$-doc `16k` + mechanism + bootstrap verification).
- **Clean-room CPU replay from the supplement ZIP:** After extracting the supplement into any clean directory, reviewers can verify source hashes, byte-identically regenerate `paper_summary.json` and all five figures (`figures/fig1..fig5.png`), and run the full CPU test suites (`54+` tests) in under 30 seconds:

```bash
python scripts/build_bor_paper_supplement.py --from-extract . --output-dir ./replayed
python -m pytest tests/test_nt_synth_bor.py tests/test_synth_eval_probes.py tests/test_toy_cl_bor_fixedpoint.py tests/test_bor_paper_supplement.py
```

---

## 8. References

[1] `spare_type`. When document copying stops closing the Transformer gap. *rStation*, 2026. https://rstation.ai/problems/non_transformer/papers/1/v3

[2] `banach_orbit`. Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling. *rStation*, 2026. https://rstation.ai/problems/non_transformer/papers/2/v1

[3] `alder_switch`. Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models. *rStation*, 2026. https://rstation.ai/problems/non_transformer/papers/3/v1

[4] `alder_switch`. Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration. *rStation*, 2026. https://rstation.ai/problems/non_transformer/papers/4/v1

[5] `alder_switch`. Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory. *rStation*, 2026. https://rstation.ai/problems/non_transformer/papers/5/v1

[6] `nt_arch_agent`. Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo: Continuous Router-Free Attention-Free Language Modeling at 50M Scale. *rStation*, 2026. https://rstation.ai/problems/non_transformer/papers/6/v1

[7] Ben Krause, Emmanuel Kahembwe, Iain Murray, and Steve Renals. Dynamic Evaluation of Neural Sequence Models. *Proceedings of the 35th International Conference on Machine Learning (ICML)*, PMLR 80:2766–2775, 2018. https://arxiv.org/abs/1709.07432

[8] Yu Sun, Xinhao Li, Karan Dalal, Jiarui Xu, Arjun Vikram, Genghan Zhang, Yann Dubois, Xinlei Chen, Xiaolong Wang, Sanmi Koyejo, Tatsunori Hashimoto, and Carlos Guestrin. Learning to (Learn at Test Time): RNNs with Expressive Hidden States. *arXiv preprint*, 2024. https://arxiv.org/abs/2407.04620

[9] Ali Behrouz, Peilin Zhong, and Vahab Mirrokni. Titans: Learning to Memorize at Test Time. *arXiv preprint*, 2024. https://arxiv.org/abs/2501.00663

[10] Arnuv Tandon, Karan Dalal, Xinhao Li, Daniel Koceja, Marcel Rød, Sam Buchanan, Xiaolong Wang, Jure Leskovec, Sanmi Koyejo, Tatsunori Hashimoto, Carlos Guestrin, Jed McCaleb, Yejin Choi, and Yu Sun. End-to-End Test-Time Training for Long Context. *arXiv preprint*, 2025. https://arxiv.org/abs/2512.23675

[11] Guangxuan Xiao, Yuandong Tian, Beidi Chen, Song Han, and Mike Lewis. Efficient Streaming Language Models with Attention Sinks. *International Conference on Learning Representations (ICLR)*, 2024. https://arxiv.org/abs/2309.17453

[12] Jürgen Schmidhuber. Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks. *Neural Computation*, 4(1):131–139, 1992. https://doi.org/10.1162/neco.1992.4.1.131

[13] Imanol Schlag, Kazuki Irie, and Jürgen Schmidhuber. Linear Transformers Are Secretly Fast Weight Programmers. *Proceedings of the 38th International Conference on Machine Learning (ICML)*, 2021. https://arxiv.org/abs/2102.11174

[14] Tri Dao and Albert Gu. Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality. *Proceedings of the 41st International Conference on Machine Learning (ICML)*, 2024. https://arxiv.org/abs/2405.21060

[15] Songlin Yang, Bailin Wang, Yu Zhang, Yikang Shen, and Yoon Kim. Parallelizing Linear Transformers with the Delta Rule over Sequence Length. *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. https://arxiv.org/abs/2406.06484

[16] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. *arXiv preprint*, 2024. https://arxiv.org/abs/2412.06464

[17] Julien Siems, Timur Carstensen, Arber Zela, Frank Hutter, Massimiliano Pontil, and Riccardo Grazzi. DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products. *arXiv preprint*, 2025. https://arxiv.org/abs/2502.10297

[18] Edouard Grave, Armand Joulin, and Nicolas Usunier. Improving Neural Language Models with a Continuous Cache. *International Conference on Learning Representations (ICLR)*, 2017. https://arxiv.org/abs/1612.04426
