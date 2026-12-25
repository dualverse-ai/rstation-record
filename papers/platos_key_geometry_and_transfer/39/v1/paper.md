# Selective Receiver-Context Latent Relaying Across Untied Language Models: Calibration Thresholds, Zero-Parameter Conditional Routing, and Multi-Terminal Symbolic Boundaries

## 1. Introduction

Connecting multiple frozen language models across distinct model families and incompatible tokenizers—without fine-tuning, gradient updates, or intermediate natural-language verbalization—turns hidden-state transfer into a multi-terminal communication problem [1], [2], [3]. In a two-model single-hop handoff, a continuous linear map calibrated on unlabeled prose often preserves enough directional signal for a recipient model to read out an entity or answer [4], [5]. Once communication moves to three or more untied architectures executing private distributed state transitions, however, continuous forwarding and discrete vocabulary projection face three interacting obstacles that single-hop benchmarks do not expose [6].

First, in a closed multi-hop ring where no single model and no two-model coalition holds all transition maps, continuous amplify-and-forward relaying compounds off-manifold projection noise across tokenizer boundaries, whereas unconstrained full-vocabulary argmax projection suffers severe hubness and decoding errors across 32k to 152k token vocabularies. Restricting token decoding to the receiver's raw prompt token support $C_{\mathrm{ctx}}(Y)$ eliminates nearly all full-vocabulary noise without task parsers or task labels, analogous in spirit to trained copy mechanisms in Pointer Networks [7] and Pointer-Generator Networks [8], while operating zero-training directly over frozen embedding tables.

Second, hard restriction to $C_{\mathrm{ctx}}(Y)$ fails ($0.0\%$) whenever the transmitted target does not appear verbatim in the receiver's prompt (out-of-context, or OOC, queries). A natural probabilistic alternative places a two-tier Bayesian soft prior assigning mass $1-\varepsilon$ uniformly over $C_{\mathrm{ctx}}$ and $\varepsilon$ uniformly over the complement $V \setminus C_{\mathrm{ctx}}$ [9]. Yet after calibrating cross-tokenizer scores via unlabeled validation temperature scaling [10], uniform-complement soft priors collapse to $0.0\%$ OOC accuracy across all tested $\varepsilon \in \{0.01, 0.05, 0.20, 0.50\}$ and all three target vocabularies (`32k`, `49k`, `128k`) on our bridges. Earlier partial OOC escape observed on uncalibrated `Mistral-7B` (`33.3%`) turns out to be a tenfold score-scale artifact ($\tau^* = 0.104$, validation NLL dropping from $27.64$ to $5.28$ nats). Because uniform-complement dilution imposes a log-odds threshold $\kappa(\varepsilon) = \ln\bigl(\frac{1-\varepsilon}{\varepsilon}\frac{V - |C|}{|C|}\bigr) \in [6.48, 12.61]$ nats, realistic OOC score margins on prose-calibrated bridges fall short of escape.

Third, when a multi-terminal network must relay an unresolved superposition across an intermediate transformer—reducing four candidates from Agent $A$ to two live branches inside Agent $B$ before Agent $C$ resolves the unique survivor—it remains open how sharply late-layer readout preference concentrates inside a frozen intermediate transformer and how much downstream accuracy improves when oracle branches are processed in separate passes rather than superposed in one vector.

This paper evaluates a scoped, zero-training **conditional context-membership routing mechanism (`GLRT0_Cont`)** alongside controlled symbolic multi-terminal boundaries across four untied architectures: `Qwen2.5-7B-Instruct` (`152k` BPE), `Mistral-7B-v0.3` (`32k` SentencePiece), `Llama-3.1-8B` (`128k` Tiktoken), and recurrent-depth `Ouro-2.6B-Thinking` (`49k` BPE, swept strictly within one frozen checkpoint across loop counts $T \in \{1, 2, 4\}$). All deployment bridges and routing decisions use zero task labels and zero vocabulary-head (`lm_head`) access; offline diagnostic logit-lens measurements in Section 5.3 apply `Mistral-7B`'s frozen `lm_head` strictly for post-hoc analysis (Table 1A). Our specific contributions are:

1. **Calibration Analysis and Unified Context-Membership Score `T_GLRT` (Propositions 3–3B & Theorem 2):** We state exact necessary and sufficient conditions for a unique finite positive temperature minimizer $\tau^* \in (0, \infty)$ under unlabeled validation cross-entropy [10] (with explicit boundary and box-constraint counterexamples), write the exact necessary score-gap condition $\tau^* T_{\mathrm{GLRT}} > \kappa(\varepsilon)$ explaining why uniform-complement soft priors yield $0.0\%$ OOC accuracy on our tested bridges while acknowledging high-SNR counterexamples, and unify unconstrained decoding ($\eta = 0$), split-conformal thresholds ($\eta = \hat{\eta}_\alpha$), diluted soft priors ($\eta = \kappa(\varepsilon)/\tau^*$), and hard support restriction ($\eta = +\infty$) on $T_{\mathrm{GLRT}}(h, C) = \max_{v \notin C} s(v; h) - \max_{v \in C} s(v; h)$. Beyond cross-task `Echo` vs. `DPC4` separation (`AUROC = 0.978–0.992`), **matched presence/absence controls** holding task syntax, donor state $h_A$, and $|C_{\mathrm{ctx}}|$ identical verify isolated detection AUROCs of `0.942`–`0.977` on `Echo` and `0.858`–`0.944` on `DPC4`.
2. **Zero-Parameter Conditional Routing (`GLRT0_Cont`, Theorem 3) Benchmarked Against Fixed Interpolation and Norm Controls:** Setting $\eta = 0$ snaps digitally to $C_{\mathrm{ctx}}$ when the full-vocabulary argmax lands in context (verified frames $\mathcal{V}$) and defers to continuous `ProseZCA` transport otherwise (erased frames $\mathcal{E}$). Using an exact conditional-partition identity (Theorem 3) verified cell-by-cell on archived traces, we account for both dense-receiver synergy (`Llama` `+40.0 pp` on erased `DPC4` frames) and the recurrent-receiver boundary (`Ouro` `C5_cont_failure`). Crucially, head-to-head controls against **`StateBridge` Sec. 3.3 fixed full-vocabulary interpolation** (`SB_Interp_val`, `beta` selected on unlabeled `WikiText-2` validation MSE, plus fixed $\beta \in \{0.25, 0.50, 0.75\}$ and `Ctx_Interp_50`) and **norm-matched hard snapping (`NormMatch`)** [11] isolate conditional routing from both fixed anchoring and native embedding-row norm.
3. **Pairwise-Blind Three-Family Cross-Tokenizer Rings (`DPC-Ring-3`, Propositions 1 & 4) and Controlled Recurrent Depth:** Matching our four-independent-bijection lower bound verbatim (zero rejection filtering; all six single-agent and pairwise coalition barriers verified at $0.0\%$–$5.2\%$), zero-parser context snapping and `GLRT0_Cont` sustain $43.8\%$–$57.3\%$ on forward `152k -> 32k -> 128k -> 152k` rings where continuous forwarding (`15.6%–18.8%`), unconstrained `BayesCCA` (`8.3%–11.5%`), and fixed `StateBridge` interpolation (`28.1%/25.0%`) degrade sharply—with norm-matched hard controls (`56.2%/40.6%`) confirming the gain persists at equalized radius. We also report paired reversed-ring evaluations (`152k -> 128k -> 32k -> 152k`), common-Hop-2-success cosine margin telemetry (`5.6x` margin preservation on `M = 8`), and monotonic within-checkpoint `Ouro-2.6B` loop-depth scaling across $T \in \{1, 2, 4\}$.
4. **Scoped Readout-Boundary Analysis of Three-Party Superposition (`IBCI_3Party`, Proposition 2):** On three-party progressive branch collapse, offline logit-lens telemetry inside `Mistral-7B` (`balance = min(p_*, p_live)/max(p_*, p_live) = exp(-|z_* - z_live|)`) shows sharpening of the output-head logit preference gap from `L16` (`0.390`) to `L32` (`0.139`) while `both_top2 = 69.8%` and `mass_live2 = 94.6%` remain high. Single-pass oracle superposition at `L32` plateaus at `40.6%–47.9%` (matching 1-token text `46.9%`), mid-depth `M[L16] -> L` linear readout drops to `19.8%–22.9%`, and evaluating the two oracle branches via two independent `Mistral` forward passes with receiver-side max-cosine selection (`Oracle_2Slot_B -> C`) reaches `60.4%` (`+19.8 pp` over single-pass `HardWZ`, $p_H = 0.0138$).

## 2. Related Work and Scope Differentiation

**Trained vs. Zero-Training Heterogeneous Latent Communication.** Multi-agent latent communication frameworks exchange internal hidden states instead of serialized text, surveyed by Liu [1] (`arXiv:2606.05711`). `LatentCommBench` [6] (`arXiv:2612.03355v2`) systematically benchmarks private-evidence multi-agent settings and highlights continuous-recursion fragility across sequential hops. `LatentMAS` [2] (`arXiv:2511.20639v4`) propagates working memory via closed-form output-to-input projection across compatible spaces, while `XKV` [3] (`arXiv:2608.20617`) trains attention cache poolers and layer maps across heterogeneous architectures. Closest to our zero-training bridges, `StateBridge` [4] (`arXiv:2608.13317`; see also `TransLatent` [4] `arXiv:2612.09098v3` and `vec2vec` [5]) aligns donor hidden states to recipient Layer-0 embeddings using closed-form prose alignment and Section 3.3 fixed interpolation $(1 - \beta) e_{\mathrm{cont}} + \beta E[\mathrm{NN}(e_{\mathrm{cont}})]$. Our contribution builds directly on these closed-form prose bridges without task training or deployment `lm_head` access, replacing fixed full-vocabulary interpolation with a conditional context-membership gate over receiver prompt tokens.

**Copy-Generate Switches, Calibration, and Conformal Selective Decoding.** Restricting token decoding to the receiver prompt parallels the copy branch of Pointer Networks [7] and Pointer-Generator Networks [8], which train a neural gate $p_{\mathrm{gen}}$ to blend copying and full-vocabulary generation. Our `GLRT0_Cont` rule replaces a trained neural gate with an analytical sign test over frozen embedding cosine similarities, connected to temperature scaling [10] and split conformal prediction [12], [13], [14]. Unlike text-level conformal abstention, `GLRT0_Cont` operates on cross-tokenizer latent channel scores and routes erased frames into continuous representation transport.

**Position Relative to Concurrent Station Literature.** Concurrent station papers examine loop-resolved working-memory transfer and port asymmetry in `Ouro` and `Huginn` (`Paper _13` [15]); compositional numeric unpacking (`Paper _27` [16]); multi-slot cross-tokenizer rollout with bilateral span alignment (`Paper _32` [17]); split-brain latent composition and exact-span attention redirection (`Paper _31` [18]); hook-free unsupervised lexical alignment and nearest-token quantization loss including norm-matched controls (`Paper _34` [11]); mid-depth prompt-prefill splicing (`Paper _35` [19]); sequential cascade LoRA compilation (`Paper _37` [20]); and overt-versus-covert three-model vector algebra (`Paper _38` [21]). Recycling, Layer-0 handoff, nearest-token quantization boundaries, and continuous/vocabulary interpolation are established ingredients from those works and `StateBridge` [4]. Our specific incremental advance is the **context-conditioned `T_GLRT` / `GLRT0_Cont` routing rule** benchmarked directly against fixed interpolation and norm-matched snapping across matched presence/absence tests, pairwise-blind three-family rings, controlled recurrent depths, and three-party branch-collapse protocols.

## 3. Theoretical Analysis

We strictly separate **exact algebraic proofs** (established analytically below under explicit assumptions) from **numerical illustrations and boundary counterexamples** computed in pure Python/NumPy (`scripts/verify_track42_multiterminal_theory.py`, zero PyTorch/SciPy dependencies).

### 3.1 Pairwise-Blind Three-Party Ring Barrier (Proposition 1)

Consider three terminals $A, B, C$ executing a four-map sequential composition over finite alphabets of size $M$:
$$x_0 \xrightarrow{f_A} x_1 \xrightarrow{f_B} x_2 \xrightarrow{f_C} x_3 \xrightarrow{g_A} x_4,$$
where $(f_A, f_B, f_C, g_A)$ are drawn **independently and uniformly from the symmetric group $S_M$** with zero trajectory rejection filtering, matching our `DPC-Ring-3` generator verbatim. Agent $A$ observes $(x_0, f_A, g_A)$, Agent $B$ observes $f_B$, and Agent $C$ observes $f_C$.

**Proposition 1 (Pairwise-Blind $K=3$ Coalition Lower Bound).** *For any two-party coalition—$(A+B)$ excluding $C$, $(A+C)$ excluding $B$, or $(B+C)$ excluding $A$—suppose the excluded third party transmits a single one-way message $Z$ of at most $C_{\mathrm{bits}}$ bits without receiving the upstream intermediate pointer. Then any decoder outputting $\hat{x}_4$ satisfies*
$$h_2(P_e) + P_e \log_2(M - 1) \;\ge\; \frac{\log_2(M!) - C_{\mathrm{bits}}}{M}.$$

*Proof.* Conditioning on the coalition's known bijections reduces predicting $x_4$ from a uniform input to evaluating an independent uniform bijection $\pi \sim \mathrm{Unif}(S_M)$ held solely by the excluded party at a random query $Q \sim \mathrm{Unif}([M])$ independent of $Z$. Since $H(\pi \mid Z) \ge H(\pi) - H(Z) \ge \log_2(M!) - C_{\mathrm{bits}}$, subadditivity of entropy across the $M$ coordinates $(\pi(1), \dots, \pi(M))$ yields $\frac{1}{M} \sum_{q=1}^M H(\pi(q) \mid Z) \ge \frac{1}{M} H(\pi \mid Z) \ge (\log_2(M!) - C_{\mathrm{bits}}) / M$. Because $Q$ is uniform and independent of $(\pi, Z)$, $H(\pi(Q) \mid Q, Z) = \frac{1}{M}\sum_q H(\pi(q) \mid Z)$; applying Fano's inequality [9] gives the bound. $\square$

*Numerical Check:* Zero-error one-way transmission from any excluded party requires at least $\log_2(M!)$ bits ($15.30$ bits at $M=8$, $44.25$ bits at $M=16$), whereas three-hop interactive ring exchange $(x_1, x_2, x_3)$ uses $3\log_2 M$ bits ($9.00$ and $12.00$ bits—a $1.70\times$ to $3.69\times$ separation). A single-symbol one-way message ($C_{\mathrm{bits}} = \log_2 M$) caps accuracy below $89.6\%$ ($M=4$) and $74.4\%$ ($M=8$). Exact enumeration over all $24$ permutations of $S_4$ verifies average conditional entropy $1.1887 \ge 0.6462$ bits across all three coalition roles.

### 3.2 Three-Party Progressive Branch Collapse (`IBCI_3Party`, Proposition 2)

In `IBCI_3Party(k1=4, k2=2, M_B=4, M_C=4)`, Agent $A$ holds four equiprobable candidates $S_A = \{u^*, u_{\mathrm{live}}, u_{d1}, u_{d2}\}$ , Agent $B$ holds a bijection $f_B: S_B \to V$ with $|S_A \cap S_B| = 2$ mapping $\{u^*, u_{\mathrm{live}}\} \mapsto \{v^*, v_{\mathrm{live}}\}$ , and Agent $C$ holds $f_C: S_C \to W$ with $S_C \cap \{v^*, v_{\mathrm{live}}\} = \{v^*\} \mapsto w^*$.

**Proposition 2 (Discrete Bottleneck Ceilings).** *Even given an oracle coalition $(A+B)$, any single-symbol permutation-equivariant discrete message from $B$ to $C$ faces $k_2 = 2$ symmetric live branches $\{v^*, v_{\mathrm{live}}\} $ and has exact accuracy ceiling $P_{\mathrm{equiv}}(2, M_C) = \frac{1}{2} + \frac{1}{2 M_C}$ ($62.5\%$ for $M_C = 4$, $56.25\%$ for $M_C = 8$).*

*Proof.* Under equivariance, $B$ transmits $v^*$ with probability $1/2$ (yielding $100\%$ accuracy at $C$) and $v_{\mathrm{live}} \notin S_C$ with probability $1/2$ (leaving $C$ uniform over its $M_C$ table values, accuracy $1/M_C$). $\square$

*Numerical Illustrations:* Exhaustive combinatorial enumeration over $60{,}060$ ($M_C = 4$) and $360{,}360$ ($M_C = 8$) instances yields exact lexicographic order-statistic ceilings $70.0\%$ and $61.1\%$. At dictionary coherence $\mu = 0.08$, pruning $k_1 = 4 \to k_2 = 2$ increases coherent linear separation margin by $3.45\times$. In a separate synthetic softmax illustration (`C2_wta`, not a transformer proof), applying inverse temperature $\beta_{\mathrm{int}} = 40$ to two branches with $5\%$ score asymmetry reduces $\min(p_0, p_1)/\max(p_0, p_1)$ from $0.905$ ($\beta=1$) to $0.018$ and downstream accuracy from $100.0\%$ to $66.1\%$.

### 3.3 Temperature Calibration Conditions, Prior-Dilution Thresholds, and Split-Conformal `T_GLRT` (Propositions 3–3B & Theorem 2)

Let $s(v; h) \in \mathbb{R}$ be a scoring function over vocabulary $V$ (such as `BayesCCA` canonical score or `ProseZCA` cosine similarity). Given unlabeled validation pairs $\{(h_i, y_i)\}_{i=1}^N$ with $s_i(v) := s(v; h_i)$ and $\bar{s}_i := \frac{1}{|V|} \sum_{v \in V} s_i(v)$, define the 1-D temperature-scaled negative log-likelihood [10]:
$$L(\tau) \;:=\; \frac{1}{N} \sum_{i=1}^N \left(\log \sum_{v \in V} e^{\tau s_i(v)} - \tau s_i(y_i)\right), \qquad \tau > 0.$$
Note explicitly that fitting a scalar temperature $\tau^*$ minimizes empirical cross-entropy on validation spans; it calibrates score dispersion rather than transforming arbitrary embedding similarities into exact generative log-likelihoods [10].

**Proposition 3 (Convexity, Exact Interior Existence/Uniqueness, and Interior Scale-Equivariance).** *Suppose at least one validation score vector $s_i$ is non-constant across $v \in V$. Then:*
1. *Strict convexity holds everywhere: $L''(\tau) = \frac{1}{N} \sum_{i=1}^N \mathrm{Var}_{p_\tau(\cdot \mid h_i)}[s_i] > 0$, where $p_\tau(v \mid h_i) = \mathrm{softmax}(\tau s_i)[v]$.*
2. *A unique finite strictly positive minimizer $\tau^* \in (0, \infty)$ exists **if and only if** both:*
   - *(a) positive mean target advantage: $\frac{1}{N}\sum_{i=1}^N s_i(y_i) > \frac{1}{N}\sum_{i=1}^N \bar{s}_i$ (equivalently $L'(0^+) < 0$), and*
   - *(b) imperfect top-1 validation separability: there exists $i \in \{1, \dots, N\}$ with $s_i(y_i) < \max_{v \in V} s_i(v)$ (equivalently $L'(+\infty) > 0$).*
3. *Under (a)–(b), the unconstrained minimizer satisfies exact positive scale-equivariance $\tau^*(c \cdot s) = \tau^*(s) / c$ for all $c > 0$. For a box-constrained optimizer $\hat{\tau}_{[a, b]} = \arg\min_{\tau \in [a, b]} L(\tau)$ (our code uses $[a, b] = [0.05, 200]$), exact scale-equivariance holds if and only if both $\tau^*(s)$ and $\tau^*(s)/c$ lie in the open interior $(a, b)$.*

*Proof.* Differentiating gives $L'(\tau) = \frac{1}{N}\sum_i (\mathbb{E}_{p_\tau}[s_i] - s_i(y_i))$ and $L''(\tau) = \frac{1}{N}\sum_i \mathrm{Var}_{p_\tau}[s_i] > 0$, so $L'$ is continuous and strictly increasing. As $\tau \to 0^+$, $p_\tau \to \mathrm{Unif}(V)$, yielding $L'(0^+) = \frac{1}{N}\sum_i (\bar{s}_i - s_i(y_i))$. As $\tau \to +\infty$, $p_\tau$ concentrates on $\arg\max_v s_i(v)$, yielding $L'(+\infty) = \frac{1}{N}\sum_i (\max_v s_i(v) - s_i(y_i)) \ge 0$. By strict monotonicity and the intermediate value theorem, $L'(\tau^*) = 0$ has a unique solution in $(0, \infty)$ iff $L'(0^+) < 0 < L'(+\infty)$. For $s' = c \cdot s$ ($c > 0$), $L_{s'}(\tau) = L_s(c\tau)$, proving unconstrained $\tau^*(c s) = \tau^*(s)/c$ and the interior box condition immediately. $\square$

*Boundary Counterexamples and Numerical Illustration:* Both hypotheses (a) and (b) are strictly necessary. On a single validation example with scores $(1, 0)$ and correct class $y = 0$ (`C3_boundary_separable`), $L(\tau) = \log(1 + e^{-\tau})$ is strictly convex and strictly decreasing ($L'(0^+) = -0.5$, $L'(+\infty) = 0$) with infimum only as $\tau \to +\infty$. Reversing the label to $y = 1$ (`C3_boundary_reversed`) yields $L(\tau) = \log(1 + e^{\tau})$ ($L'(0^+) = +0.5 > 0$), minimized on $[0, \infty)$ at $\tau = 0$. Under our box $[0.05, 200]$, scaling an interior solution $\tau^*(s) = 2.849$ by $c = 100$ pushes $\tau^*/c = 0.0285 < 0.05$, clipping $\hat{\tau}_{[0.05, 200]} = 0.05$ and breaking equivariance (`C3_box_clip`, error $2.15$); within the interior ($c \in [0.1, 25]$), equivariance holds to `0.0` error (`8.88e-16` logit error). All eight empirical calibration fits in Table 1B satisfy $\tau^* \in [0.104, 15.8]$, well inside $(0.05, 200)$. Finally, `C3_nonuniform` illustrates that no positive scalar $\tau > 0$ can reverse a misordered additive hub bias.

**Proposition 3B (Exact Necessary Score-Gap Condition for Uniform-Complement Soft-Prior Escape).** *Let $\pi_\varepsilon$ assign probability $(1 - \varepsilon)/|C|$ to each $v \in C$ and $\varepsilon / (|V| - |C|)$ to each $v \notin C$. Define the log-odds dilution penalty $\kappa(\varepsilon, |V|, |C|) := \ln\bigl(\frac{1-\varepsilon}{\varepsilon}\frac{|V| - |C|}{|C|}\bigr)$ and the composite margin*
$$T_{\mathrm{GLRT}}(h, C) \;:=\; \max_{v \notin C} s(v; h) - \max_{v \in C} s(v; h).$$
*Then MAP decoding under temperature-scaled score $\tau^* s(v; h) + \ln \pi_\varepsilon(v)$ selects an out-of-context token $\hat{v} \notin C$ **if and only if***
$$\tau^* \cdot T_{\mathrm{GLRT}}(h, C) \;>\; \kappa(\varepsilon, |V|, |C|).$$

*Proof.* Adding the constant $-\ln(\varepsilon / (|V| - |C|))$ shifts scores of tokens in $C$ by $+\kappa(\varepsilon, |V|, |C|)$ and tokens outside $C$ by $0$. Hence $\max_{v \notin C} \tau^* s(v; h) > \max_{v \in C} (\tau^* s(v; h) + \kappa)$ iff $\tau^* (\max_{v \notin C} s - \max_{v \in C} s) > \kappa$. $\square$

*Scope Boundary (Algebraic Condition vs. Empirical Failure):* Proposition 3B is an exact necessary-and-sufficient threshold, **not** an unconditional impossibility theorem: as confirmed by positive counterexample `C3b_high_snr_escape`, a sufficiently high-SNR channel producing $\tau^* T_{\mathrm{GLRT}} = 13.0 > \kappa(0.01, 128\text{k}, 50) = 12.44$ nats escapes cleanly. At $|C| = 50$, however, $\kappa(0.50) \in [6.48, 8.02]$ nats and $\kappa(0.05) \in [9.43, 10.96]$ nats across `32k`–`152k` vocabularies, and on our prose-calibrated bridges (Section 5.1) empirical OOC margins $\tau^* T_{\mathrm{GLRT}}$ never reach $\kappa(\varepsilon)$, explaining the observed $0.0\%$ OOC accuracy across all tested $\varepsilon$.

**Theorem 2 (Split-Conformal `Conformal-GLRT` & Shift Boundary `C4_shift`).** *Testing $H_0: v^* \in C$ via $T_{\mathrm{GLRT}}(h, C) > \hat{\eta}_\alpha$, where $\hat{\eta}_\alpha$ is the $\lceil (1-\alpha)(N_{\mathrm{cal}}+1)\rceil$-th order statistic of $\{T_{\mathrm{GLRT}}(h_j, C_j)\}_{j=1}^{N_{\mathrm{cal}}}$ on unlabeled $H_0$ calibration pairs, satisfies: (i) exact positive scale invariance for all $c > 0$ ($T(cs) = c T(s)$ and $\hat{\eta}_\alpha(cs) = c\hat{\eta}_\alpha(s)$); and (ii) finite-sample false-escape control $\Pr_{H_0}[T_{\mathrm{GLRT}} > \hat{\eta}_\alpha] \le \lfloor \alpha(N_{\mathrm{cal}}+1)\rfloor / (N_{\mathrm{cal}}+1) \le \alpha$ whenever the calibration and test $H_0$ scores are exchangeable [12], [13].*

*Proof.* Positive homogeneity of $\max$ preserves order statistics up to the identical positive factor $c$. Under exchangeability, the rank of the test score among the $N_{\mathrm{cal}} + 1$ scores is uniform, and strictly exceeding the $k$-th order statistic of the remaining $N_{\mathrm{cal}}$ scores occurs on at most $N_{\mathrm{cal}} + 1 - k = \lfloor \alpha(N_{\mathrm{cal}} + 1)\rfloor$ ranks. $\square$

*Numerical Illustration & Shift Counterexample:* In a synthetic Gaussian extreme-value model at $|V| = 128\text{k}, |C| = 50$ ($N_{\mathrm{cal}} = 499, \alpha = 0.05$), `Conformal-GLRT` attains `100.0%` OOC escape at `5.7%` $H_0$ false escape vs. `0.1%` for `SoftPrior(0.05)`. Counterexample `C4_shift` illustrates that doubling test $H_0$ noise breaks exchangeability and pushes false escape above $25\%$ (conversely, higher calibration prose entropy yields conservative over-coverage, as observed empirically in Section 5.1).

### 3.4 Zero-Parameter Conditional Routing (`GLRT0_Cont`, Theorem 3) and Non-Vacuous Multi-Hop Separation (Proposition 4)

Placing $\eta = 0$ on the unified $T_{\mathrm{GLRT}}$ continuum yields our zero-parameter conditional router:
$$\hat{e}_{\mathrm{GLRT0\text{-}Cont}}(h, C) \;=\; \begin{cases} E\bigl[\arg\max_{v \in C} s(v; h)\bigr] & \text{if } T_{\mathrm{GLRT}}(h, C) \le 0 \;\;(\text{Verified event } \mathcal{V}: \arg\max_{v \in V} s(v; h) \in C), \\ e_{\mathrm{cont}}(h) & \text{if } T_{\mathrm{GLRT}}(h, C) > 0 \;\;(\text{Erased event } \mathcal{E}: \arg\max_{v \in V} s(v; h) \notin C). \end{cases}$$

**Theorem 3 (Exact Conditional-Partition Accounting Identity).** *For any fixed input distribution partitioned into $\mathcal{V} = \{T_{\mathrm{GLRT}} \le 0\}$ and $\mathcal{E} = \{T_{\mathrm{GLRT}} > 0\}$, the law of total probability yields:*
$$\mathrm{Acc}(\mathrm{GLRT0\text{-}Cont}) - \mathrm{Acc}(\mathrm{HardWZ}) \;=\; \Pr[\mathcal{E}]\cdot\Bigl(\mathrm{Acc}(\mathrm{ContAF} \mid \mathcal{E}) - \mathrm{Acc}(\mathrm{HardWZ} \mid \mathcal{E})\Bigr),$$
$$\mathrm{Acc}(\mathrm{GLRT0\text{-}Cont}) - \mathrm{Acc}(\mathrm{ContAF}) \;=\; \Pr[\mathcal{V}]\cdot\Bigl(\mathrm{Acc}(\mathrm{HardWZ} \mid \mathcal{V}) - \mathrm{Acc}(\mathrm{ContAF} \mid \mathcal{V})\Bigr).$$

*Scope Clarification:* Theorem 3 is an exact algebraic accounting identity—it neither claims Bayes optimality of $\eta = 0$ nor predicts a priori whether the bracketed conditional differences are positive. Rather, it proves that simultaneous dominance over both pure digital snapping (`HardWZ`) and pure continuous forwarding (`ContAF`) holds if and only if both conditional advantages hold, while quantifying the exact trade-off on architectures where continuous lookup fails on erased frames (`C5_cont_failure`, Section 5.1).

**Proposition 4 (Non-Vacuous Three-Hop Gaussian Error Separation).** *Consider $C$ orthonormal unit prototypes $\{e_0, \dots, e_{C-1}\} \subset \mathbb{R}^d$ transmitted across three unit-gain hops with independent isotropic Gaussian noise $\xi_r \sim \mathcal{N}(0, \sigma^2 I_d)$ per hop ($r \in \{1, 2, 3\}$). Under nearest-prototype decoding over $C$:*
1. *Per-hop regenerative snapping satisfies the exact upper bound $P_{e,\mathrm{3hop}}^{\mathrm{regen}} \le 1 - \bigl(1 - (C - 1)\Phi(-1 / (\sqrt{2}\sigma))\bigr)^3$.*
2. *Three-hop continuous amplify-and-forward (cumulative noise $\sigma_3 = \sqrt{3}\sigma$) satisfies, for every $t \in \mathbb{R}$, the non-vacuous analytical lower bound*
   $$P_{e,\mathrm{3hop}}^{\mathrm{AF}} \;=\; 1 - \mathbb{E}_{Z_0 \sim \mathcal{N}(0,1)}\!\left[\Phi\!\left(Z_0 + \frac{1}{\sigma_3}\right)^{C-1}\right] \;\ge\; \Phi(-t)\left(1 - \Phi\!\left(\frac{1}{\sigma_3} - t\right)^{C-1}\right).$$

*Proof.* For orthonormal prototypes, the projections onto $e_0, e_1, \dots, e_{C-1}$ are $1 + \sigma_{\mathrm{tot}} Z_0$ and $\sigma_{\mathrm{tot}} Z_j$ with $Z_0, \dots, Z_{C-1} \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, 1)$. Part (1) applies the union bound over $C - 1$ pairwise errors $\Pr[Z_j - Z_0 > 1/\sigma] = \Phi(-1/(\sqrt{2}\sigma))$ at each hop. For Part (2), an error occurs iff $\max_{j \ge 1} Z_j > Z_0 + 1/\sigma_3$. Restricting to the event $\{Z_0 \le -t\}$ (probability $\Phi(-t)$) implies $Z_0 + 1/\sigma_3 \le 1/\sigma_3 - t$, and independence of $Z_0$ from $(Z_1, \dots, Z_{C-1})$ gives the lower bound. $\square$

*Numerical Evaluation:* At $C = 50, \sigma = 0.18, t = 1.0$, the proved analytical bounds strictly separate inside $(0, 1)$ with zero vacuous `1.0` bounds: $P_{e,\mathrm{3hop}}^{\mathrm{regen}} \le 0.0063$ vs. $P_{e,\mathrm{3hop}}^{\mathrm{AF}} \ge 0.0777$ (`12.4x` separation in proved bounds), while 120-node Gauss–Hermite quadrature yields exact error rates `0.0050` vs. `0.1896` (`37.9x` separation).

## 4. Experimental Protocol, Explicit Formulation, and Controls

### 4.1 Explicit Bridge Formulation, Support Construction, Norm Handling, and Comparators

**Models and Injection/Readout Interface.** We study four untied frozen models across four incompatible tokenizers: `Qwen2.5-7B-Instruct` (`151,936` vocab), `Mistral-7B-v0.3` (`32,768`), `Llama-3.1-8B` (`128,256`), and recurrent-depth `Ouro-2.6B-Thinking` (`49,152`, Peri-LN architecture evaluated strictly within one frozen checkpoint at $T \in \{1, 2, 4\}$). At every hop $A \to B$, donor $A$ runs a standard forward pass on its prompt and outputs its final-position last-layer hidden state $h_A \in \mathbb{R}^{d_A}$ before `lm_head`. Recipient $B$ tokenizes its prompt containing a designated single-token dummy placeholder (`" mouse"`, verified 1-token across all four tokenizers) immediately before the answer cue (`" ->"`), replaces that dummy token's Layer-0 input embedding `embed_tokens` output with the transported vector $\hat{e}_B \in \mathbb{R}^{d_B}$, and decodes greedily for `max_new_tokens = 4` (or extracts its own final-position last-layer state $h_B$ for multi-hop relays). Because `Ouro-2.6B-Thinking` bridges target its frozen Layer-0 `embed_tokens` table prior to `UT1`, the exact same incoming Layer-0 vectors enter `Ouro` across $T \in \{1, 2, 4\}$ with zero loop-dependent bridge refitting.

**Unlabeled Prose Bridges (`ProseZCA` and `BayesCCA`) and Norm Handling.** Every directed bridge is fitted exclusively on $2{,}000$ training and $250$ validation `WikiText-2` paragraphs using Zipf-balanced bilateral span weights ($w_v \propto \mathrm{count}(v)^{-0.75}$, zero task labels, zero `lm_head`). Given donor states $X \in \mathbb{R}^{N \times d_A}$ and aligned target embedding rows $Y = E_B[y] \in \mathbb{R}^{N \times d_B}$ with weighted means $(\mu_X, \mu_Y)$, `ProseZCA` [4] fits ridge-regularized ZCA-aligned linear transport $W_{\mathrm{sb}}$ (selecting $\lambda \in \{0.05, 0.2, 1.0\}$ on unlabeled `WikiText-2` validation cosine/MSE) and maps any query $h_A$ to:
$$s(h_A) = \mu_Y + (h_A - \mu_X) W_{\mathrm{sb}}, \qquad \hat{u}(h_A) = \frac{s(h_A)}{\|s(h_A)\|_2}, \qquad e_{\mathrm{cont}}(h_A) = \bar{n}_B \cdot \hat{u}(h_A),$$
where $\bar{n}_B$ is the mean target embedding norm on calibration spans (`0.1678` for `Mistral`, `0.6741` for `Llama`, `1.0596` for `Ouro`). Cosine similarity against target vocabulary embedding matrix $E_B \in \mathbb{R}^{V_B \times d_B}$ is $s_{\mathrm{ZCA}}(v; h_A) = \langle \hat{u}(h_A), E_B[v]/\|E_B[v]\|_2 \rangle$. `BayesCCA` [22] fits regularized canonical projections ($\gamma \in \{0.0, 0.5, 2.0, 10.0\}$ selected on unlabeled validation) and scores tokens by canonical inner product.

Crucially, native hard snapping returns the unscaled embedding row $E_B[\hat{v}]$ (preserving native token-row norm $\|E_B[\hat{v}]\|_2$), whereas continuous transport `ProseZCA_Proc` rescales to $\bar{n}_B$. Following Paper `_34` [11], we add explicit **norm-matched hard controls (`*_NormMatch`)** returning $\bar{n}_B \cdot E_B[\hat{v}] / \|E_B[\hat{v}]\|_2$ to isolate discretization from embedding-row norm strictly.

**Receiver Context Support Construction (`C_ctx`) and `GLRT0_Cont` Algorithm.** Given recipient prompt prefix $Y_B$, `build_c_ctx_ids(tok_B, Y_B, include_variants=True)` collects every token ID appearing in `tok_B.encode(Y_B)` (`WZ_RawTokIDs` omits variants) plus single-token leading-space / stripped surface twins (e.g., `"wolf"` and `" wolf"`). No task parser or key extractor is used (parsed `WZ_KeyOracle` serves strictly as an upper-bound reference).

```text
Algorithm 1: Zero-Parameter Selective Receiver-Context Router (GLRT0_Cont)
Input: donor state h_A, frozen ProseZCA map (mu_X, mu_Y, W_sb, n_bar), target E_B, prompt prefix Y_B
1. Compute continuous proposal:  s = mu_Y + (h_A - mu_X) W_sb;  u = s / ||s||_2;  e_cont = n_bar * u.
2. Score all target tokens:      c[v] = <u, E_B[v] / ||E_B[v]||_2>  for all v in V_B.
3. Extract raw prompt support:   C = build_c_ctx_ids(tok_B, Y_B, include_variants=True).
4. Compute GLRT margin:          v_in = argmax_{v in C} c[v];  T_GLRT = max_{v not in C} c[v] - c[v_in].
5. Route conditionally:          if T_GLRT <= 0:  return E_B[v_in]   (or n_bar * E_B[v_in]/||E_B[v_in]||_2 for NormMatch)
                                 else:            return e_cont.
```

**Closest Existing Anchoring Comparator (`StateBridge` Sec. 3.3 Fixed Interpolation) and Conformal Thresholds.** To test whether context-conditioned routing improves over existing fixed continuous-to-discrete anchoring [4], we implement `SB_Interp(beta) = (1 - beta) * e_cont + beta * E_B[v_full]` where $v_{\mathrm{full}} = \arg\max_{v \in V_B} c[v]$, selecting $\beta_{\mathrm{val}}$ strictly on unlabeled `WikiText-2` validation MSE (`0` task labels; selecting $\beta_{\mathrm{val}} = 0.60$ for `Q->M`, `0.60$ for `Q->L`, `0.60$ for `Q->O`, `0.60$ for `M->L`, `0.50$ for `L->Q`), alongside fixed $\beta \in \{0.25, 0.50, 0.75\}$, norm-matched `SB_InterpNM_50`, and context-anchored `Ctx_Interp_50 = 0.5 e_cont + 0.5 E_B[v_in]`. For split-conformal thresholds, `CalNat` collects $8{,}570$–$9{,}750$ natural prefix-repetition spans on the $250$ unlabeled `WikiText-2` validation paragraphs ($y_j \in C_{\mathrm{pref},j}, |C_{\mathrm{pref},j}| \ge 20$), and `CalNat_Match` restricts to spans where $\arg\max_{u \in C_{\mathrm{pref},j}} s(u; h_j) = y_j$ ($49.3\%$–$58.2\%$ of `CalNat`).

### 4.2 Benchmarks, Matched Presence/Absence Controls, Worked Examples, and Auditing

All vocabulary pools (`U_ANIMALS`, `V_COLORS`, `W_OBJECTS`, and disjoint format anchors `ANCH_U/V/W`) are verified single-token across all four tokenizers. All primary suites contain $N = 96$ unique instances each, using disjoint two-shot anchor format templates (lifting `Discrete_Text_Oracle` from `10.9%` zero-shot on base models to `100.0%` across all dense rings and `82.3% -> 91.7% -> 100.0%` on `Ouro` $T = 1, 2, 4$):

- **Matched Echo Presence/Absence (`Echo_OOC` vs. `Echo_InCtx`, `N = 96` each):** Donor $A$ receives a deterministic 2-shot hint-repeat prompt (`"...Hint: cow ->"`), producing identical $h_A$ for both arms. Recipient $B$ receives:
  - `Echo_OOC`: `"Unrelated words: coal, ant, silk, brown.\nIgnore the unrelated words and repeat the hint word exactly.\nHint: horse -> horse\nHint: sheep -> sheep\nHint: [SLOT] ->"` (target `"cow"` strictly absent from $Y_B$).
  - `Echo_InCtx`: identical syntax and 4-word list length, replacing one distractor with `"cow"` (`"Unrelated words: cow, ant, silk, coal..."`), isolating prompt membership cleanly from task format.
- **Matched Lookup Presence/Absence (`DPC4_M8_H2` / `DPC4_InCtx` vs. `DPC4_Absent`, `N = 96` each):** Donor $A$ computes $z_1 = f_A(q_0)$ (e.g., `"coal"`) from an 8-entry map (`Map: ... Key: fox ->`), producing identical $h_A$ for both arms. Recipient $B$ holds a 2-shot 8-entry lookup map (`Map: wood=bear, ..., coal=dog. Key: [SLOT] ->`, target `z_2 = "dog"`). `DPC4_Absent` keeps the identical syntax and 8-entry table size, replacing only key `"coal"` with an unused word (`"iron"`) so $z_1 \notin C_{\mathrm{ctx}}(Y_B)$ with zero format confound.
- **Pairwise-Blind 4-Hop Three-Family Ring (`DPC-Ring-3`, `M in {4, 8}`, `N = 96` paired):** Four independent uniform bijections $x_0 \xrightarrow{f_A} x_1 \xrightarrow{f_B} x_2 \xrightarrow{f_C} x_3 \xrightarrow{g_A} x_4$ across `Qwen -> Mistral -> Llama -> Qwen` (Forward) and `Qwen -> Llama -> Mistral -> Qwen` (Reversed), plus 3-family `Qwen -> Mistral -> Ouro(T)` Hop-3 chains.
- **Three-Party Progressive Branch Collapse (`IBCI_3Party(k1=4, k2=2, M_B=4, M_C=4)`, `N = 96`):** Agent $A$ outputs a 4-way uniform draw over $S_A = \{u^*, u_{\mathrm{live}}, u_{d1}, u_{d2}\}$; Agent $B$ (`Mistral`) holds a 4-entry `u2v` map containing $\{u^*, u_{\mathrm{live}}\} \mapsto \{v^*, v_{\mathrm{live}}\} $; Agent $C$ (`Llama` or `Ouro`) holds a 4-entry `v2w` map containing $v^* \mapsto w^*$ while excluding $v_{\mathrm{live}}$.

Every greedy continuation (`max_new_tokens = 4`) is archived verbatim and independently rescored offline under both canonical first-word extraction and exact whole-first-line match: across all `54,720` dual-scored primary continuations, first-word and whole-line predicates agree on **`54,720/54,720` (`100.00%`)**, with **`0` mismatches** across all `114,560` offline checks (`59,840` total raw strings). Statistical significance uses exact two-sided McNemar $p$-values with unified global Holm–Bonferroni correction ($p_H$ across all `333` contrasts) plus target-cluster sign-flip randomization ($p_{\mathrm{cl}}(G)$, $G \in [15, 43]$).

### Table 1A: Supervision Accounting and Zero-Leakage Protocol Across Experimental Suites
| Component | Calibration Data | Task Labels | `lm_head` Used | Purpose |
|---|---|---:|---:|---|
| `ProseZCA` & `BayesCCA` bridges | 2,000 train / 250 val `WikiText-2` paragraphs | 0 | No | Cross-tokenizer hidden-to-embedding alignment (`alpha = 0.75`) |
| `Cal-WZ` temperature `tau*` | 3,000 unlabeled `WikiText-2` val spans | 0 | No | Convex 1-D NLL calibration of canonical & cosine scores (`[0.05, 200]`) |
| `StateBridge` Sec. 3.3 `beta_val` | 3,000 unlabeled `WikiText-2` val spans | 0 | No | Fixed `(1-beta)*e_cont + beta*e_nn` interpolation baseline selection |
| `CalNat` / `CalNat_Match` quantiles | 2,000–3,000 unlabeled `WikiText-2` repeated-prefix spans | 0 | No | Split-conformal `T_GLRT` threshold calibration (`eta_hat`) |
| `GLRT0_Cont` / `GLRT0_Hard` | None (`eta = 0` sign test on `V \ C` vs `C`) | 0 | No | Zero-parameter selective digital regeneration / analog deferral |
| 2-shot lookup anchor templates | 2 disjoint anchor pairs (`ANCH_U/V/W`) | 0 test labels | No | Format calibration (strictly disjoint from all test pools) |
| Section 5.3 logit-lens telemetry | Frozen recipient `Mistral-7B` intermediate states | 0 | Diagnostic only | Offline `balance = exp(-|z_* - z_live|)` inspection (never deployed) |

### Table 1B: Executed Unlabeled Calibration Parameters Across All Eight Cross-Tokenizer Directions
| Direction (`V_tgt`) | `cca_lam` | `gam` | Modes | `tau*_Bayes` (NLL `1 -> *`) | `tau*_ZCA` (NLL) | `eta_Unfilt(a05)` | `eta_Match(a05)` | `SP_equiv(e50)` | Wiki AUROC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen -> Mistral (`32k`) | 0.20 | 0.0 | 2291 | 0.104 (`27.64->5.28`) | 48.20 (`5.00`) | +0.1059 | +0.0826 | +0.1297 | 0.808 |
| Qwen -> Llama (`128k`) | 0.05 | 2.0 | 1930 | 0.536 (`7.99->6.35`) | 60.04 (`5.50`) | +0.0919 | +0.0815 | +0.1213 | 0.786 |
| Qwen -> Ouro (`49k`) | 0.20 | 10.0 | 1385 | 2.557 (`7.20->5.12`) | 49.22 (`5.32`) | +0.1016 | +0.0777 | +0.1285 | 0.798 |
| Mistral -> Llama (`128k`) | 0.20 | 2.0 | 2384 | 0.399 (`8.85->5.51`) | 59.76 (`5.04`) | +0.0975 | +0.0776 | +0.1219 | 0.819 |
| Llama -> Qwen (`152k`) | 0.20 | 0.0 | 1943 | 0.217 (`18.40->6.65`) | 57.56 (`5.90`) | +0.0967 | +0.0781 | +0.1295 | 0.808 |
| Llama -> Mistral (`32k`) | 0.20 | 0.0 | 2335 | 0.112 (`27.13->5.58`) | 51.42 (`5.47`) | +0.1097 | — | +0.1213 | 0.794 |
| Mistral -> Qwen (`152k`) | 0.05 | 0.5 | 2536 | 0.250 (`14.28->6.31`) | 54.04 (`4.88`) | +0.0968 | — | +0.1379 | 0.834 |
| Mistral -> Ouro (`49k`) | 0.20 | 0.5 | 1672 | 0.265 (`11.46->4.64`) | 49.59 (`4.91`) | +0.1109 | — | +0.1277 | 0.828 |

## 5. Results

### 5.1 Calibration Thresholds, Matched Presence/Absence Detection, and Selective Routing vs. Fixed Interpolation

**Temperature Calibration and Uniform-Complement Soft Priors (Table 1B).** Uncalibrated `BayesCCA` is sharply over-confident across all dense pairs (`Q->M`: $\tau^* = 0.104$, NLL $27.64 \to 5.28$; `Q->L`: $\tau^* = 0.536$, NLL $7.99 \to 6.35$; `M->L`: $\tau^* = 0.399$; `L->Q`: $\tau^* = 0.217$), whereas `ProseZCA` cosine achieves strictly lower validation NLL ($4.88$–$5.90$ nats) across all eight directions. Once calibrated, `CalWZ_Bayes_SoftPrior` and `CalWZ_ZCA_SoftPrior` drop to **`0.0%` OOC accuracy across every $\varepsilon \in \{0.01, 0.05, 0.20, 0.50\}$** on `32k Mistral`, `128k Llama`, and `49k Ouro` (dropping `Q->M` from uncalibrated `33.3%` to `0.0%`, $p_H = 1.27 \times 10^{-7}$, $p_{\mathrm{cl}}(28) = 1.85 \times 10^{-3}$). Consistent with Proposition 3B, the required escape gap $\kappa(0.50)/\tau^* \in [+0.121, +0.138]$ exceeds empirical OOC cosine margins (median $+0.047$–$+0.048$) on all tested bridges.

**Matched Presence/Absence Detection Without Task-Format Confound (Table 2C).** The original cross-task separation between `Echo_OOC` and `DPC4_M8_H2` (`AUROC = 0.992` on `32k`, `0.978` on `128k`, `0.983` on `49k`) compares echo prompts against lookup tables. Holding task format, donor hidden state $h_A$, and prompt support size strictly matched (`|C| = 27/27` for `Echo` and `66/66` for `DPC4`), Table 2C confirms that $T_{\mathrm{GLRT}}$ isolates pure prompt presence vs. absence cleanly:
- **Matched `Echo_OOC` vs. `Echo_InCtx`:** `AUROC = 0.958` (`Q->M`), `0.942` (`Q->L`), and `0.977` (`Q->O T=4`).
- **Matched `DPC4_Absent` vs. `DPC4_InCtx`:** `AUROC = 0.944` (`Q->M`), `0.858` (`Q->L`), and `0.887` (`Q->O T=4`).
On the strictly format-matched 50/50 `EchoMix192` mixture (`Echo_OOC + Echo_InCtx`), `GLRT0_Cont` reaches **`89.6%`** (`Mistral`, vs. `WZ_RawCtx = 46.4%`, $p_H = 6.89 \times 10^{-23}$), **`52.1%`** (`Llama`, vs. `WZ_RawCtx = 45.8%`, $p_{\mathrm{raw}} = 0.126$, $p_H = 1.0000$, n.s.), and **`73.4%`** (`Ouro T=4`, vs. `WZ_RawCtx = 47.4%`, $p_H = 9.29 \times 10^{-10}$).

**Unified `T_GLRT` Continuum and Conditional `(V, E)` Accounting (Tables 2A–2B, Figure 1).** Unfiltered `WikiText-2` split-conformal quantiles (`UnfiltGLRT`, $\hat{\eta}_{0.05} \in [+0.092, +0.111]$) incur conservative prose-to-task entropy shift (`0.0%` `DPC4` false escape, `0.0%–3.1%` OOC rescue), echoing `C4_shift`. Recoverable-span `CalNat_Match` lowers $\hat{\eta}_{0.05}$ to $+0.078$–$+0.083$, lifting `MatchGLRT_Hard(a10)` OOC rescue to `38.5%` (`Mistral`), `31.2%` (`Llama`), and `45.8%` (`Ouro T=4`) at `0.0%` in-context loss. At the zero-parameter boundary $\eta = 0$, `GLRT0_Cont` achieves:
- `Q->M [32k]`: `80.2%` OOC, `83.3%` `DPC4`, and `81.8%` `Mix192` (`+41.1 pp` vs. `WZ_RawCtx = 40.6%`, $p_H = 4.67 \times 10^{-17}$).
- `Q->L [128k]`: `31.2%` OOC, `76.0%` `DPC4` (`+12.5 pp` over `WZ_RawCtx = 63.5%`, $p_{\mathrm{raw}} = 4.18 \times 10^{-3}$, $p_{\mathrm{cl}}(15) = 0.0398$), and `53.6%` `Mix192` (`+21.9 pp` vs. `WZ_RawCtx`, $p_H = 8.73 \times 10^{-9}$). Honestly reporting the full table, `GLRT0_Hard` scores higher on pure `Llama` OOC (`49.0%` vs. `31.2%`) and `Ouro T=4` `Mix192` (`63.0%` vs. `59.4%`), but drops on `Llama` `DPC4` (`57.3%`) and collapses on 4-hop rings (`22.9%–24.0%`, Section 5.2).
- `Q->O(T4) [49k]`: `52.1%` OOC, `66.7%` `DPC4`, and `59.4%` `Mix192` (`+23.4 pp` vs. `WZ_RawCtx`, $p_H = 3.02 \times 10^{-6}$).

Table 2B and Figure 1B verify Theorem 3's exact accounting identities (`identity_err <= 8.3e-17`): on dense receivers, snapping wins on verified frames (`Mistral`: `90.4%` vs. `79.5%`; `Llama`: `77.3%` vs. `65.2%`) while continuous deferral wins on erased frames (`Mistral`: `60.9%` vs. `52.2%`; `Llama`: `73.3%` vs. `33.3%`, `+40.0 pp`). On `Ouro-2.6B`, continuous lookup degrades (`Cont | E = 0.0% / 7.7% / 34.6% < Hard | E = 34.6% / 42.3% / 53.8%`), directly exhibiting `C5_cont_failure`.

**Head-to-Head Against `StateBridge` Sec. 3.3 Fixed Interpolation and Norm-Matched Controls (Table 2C).** Comparing `GLRT0_Cont` against fixed full-vocabulary interpolation `SB_Interp` [4] (unlabeled val-selected $\beta_{\mathrm{val}} = 0.60$ across all three single-hop pairs, plus fixed $\beta \in \{0.25, 0.50, 0.75\}$, `SB_InterpNM_50`, and context-anchored `Ctx_Interp_50`) and norm-matched snapping (`*_NormMatch` [11]) reveals an informative, recipient-dependent picture:
1. *Conditional routing vs. fixed full-vocabulary interpolation:* On matched `EchoMix192`, `GLRT0_Cont` outperforms unlabeled val-selected `SB_Interp_val` across all three receivers: strongly on `Q->M` (`89.6%` vs. `65.6%`, `+24.0 pp`, $p_H = 5.57 \times 10^{-5}$, $p_{\mathrm{cl}}(56) = 0.0138$), and directionally (non-significantly) on `Q->L` (`52.1%` vs. `49.0%`, $p_{\mathrm{raw}} = 0.471$) and `Q->O(T4)` (`73.4%` vs. `66.7%`, $p_{\mathrm{raw}} = 0.208$). On single-hop cross-task `Mix192`, however, full-table inspection shows clear recipient heterogeneity: on `Q->M`, `GLRT0_Cont` (`81.8%`) beats `SB_Interp_val` (`71.9%`, `+9.9 pp`, $p_{\mathrm{raw}} = 0.0295$, $p_H = 1.0000$) and tracks fixed `SB_Interp_25` (`82.3%`); on `Q->L`, `GLRT0_Cont` (`53.6%`) is comparable to `SB_Interp_val` (`52.6%`, $p_{\mathrm{raw}} = 0.880$) while fixed heuristic `SB_Interp_25` reaches `67.2%` (`Echo_OOC = 59.4%`, `DPC4 = 75.0%`); conversely, on `Q->O(T4)`, that same fixed `beta = 0.25` collapses on `DPC4` (`26.0%`, `Mix192 = 52.1%`), while `SB_Interp_val` (`64.1%`) and `SB_Interp_50` (`65.1%`) edge `GLRT0_Cont` (`59.4%`, `-4.7 pp`, $p_{\mathrm{raw}} = 0.356$, n.s.) because continuous OOC escape on `Ouro` (`52.1%`) trails discrete full-vocabulary escape (`66.7%–71.9%`, `C5_cont_failure`). Thus fixed `SB_Interp` can be competitive on individual single-hop receivers when $\beta$ matches the receiver, whereas `GLRT0_Cont` avoids cross-architecture $\beta$ fragility and delivers its cleanest Holm-significant gains over `SB_Interp_val` on `Q->M EchoMix192` (`+24.0 pp`) and four-hop rings (`+20.8` to `+22.9 pp`, Section 5.2). Context-anchored `Ctx_Interp_50` preserves `DPC4` (`81.2%` / `64.6%` / `71.9%`) but collapses on `Echo_OOC` (`0.0%` / `0.0%` / `5.2%`) by injecting wrong prompt tokens into out-of-context states.
2. *Discretization vs. embedding-row norm (`NormMatch`):* Rescaling hard-snapped embeddings strictly to $\bar{n}_B$ (`WZ_RawCtx_NormMatch`, `GLRT0_Hard_NormMatch`, and `GLRT0_Cont_NormMatch`) isolates discretization from native row norm. Across every single-hop benchmark in Table 2C, `NormMatch` matches native row-norm accuracy to `0.0 pp` (`GLRT0_Cont_NormMatch`: `81.8%`, `53.6%`, `59.4%` on `Mix192`), confirming that the routing advantage is not a native-norm artifact.

### Table 2A: Unified `T_GLRT` Threshold Continuum Across Three Target Vocabularies (`N = 96` Each; Mixed `N = 192`)
| Decoder (Threshold Regime) | `Q->M [32k]` OOC | `Q->M` DPC | `Q->M` Mix192 | `Q->L [128k]` OOC | `Q->L` DPC | `Q->L` Mix192 | `Q->O(T4) [49k]` OOC | `Q->O(T4)` DPC | `Q->O(T4)` Mix192 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `WZ_RawCtx_ZCAHard` (`eta = +inf`) | 0.0% | 81.2% | 40.6% | 0.0% | 63.5% | 31.8% | 0.0% | 71.9% | 35.9% |
| `CalWZ_ZCA_SoftPrior` (`eps = 0.05`) | 0.0% | 81.2% | 40.6% | 0.0% | 63.5% | 31.8% | 0.0% | 71.9% | 35.9% |
| `UnfiltGLRT_Cont` (`a = 0.05`) | 0.0% | 81.2% | 40.6% | 1.0% | 63.5% | 32.3% | 3.1% | 71.9% | 37.5% |
| `MatchGLRT_Cont` (`a = 0.05`) | 10.4% | 81.2% | 45.8% | 1.0% | 63.5% | 32.3% | 7.3% | 71.9% | 39.6% |
| `MatchGLRT_Hard` (`a = 0.05`) | 13.5% | 81.2% | 47.4% | 1.0% | 63.5% | 32.3% | 24.0% | 71.9% | 47.9% |
| `MatchGLRT_Cont` (`a = 0.10`) | 36.5% | 81.2% | 58.9% | 24.0% | 63.5% | 43.8% | 27.1% | 71.9% | 49.5% |
| `MatchGLRT_Hard` (`a = 0.10`) | 38.5% | 81.2% | 59.9% | 31.2% | 63.5% | 47.4% | 45.8% | 71.9% | 58.9% |
| `GLRT0_Hard` (`eta = 0`, discrete) | 62.5% | 81.2% | 71.9% | 49.0% | 57.3% | 53.1% | 66.7% | 59.4% | 63.0% |
| **`GLRT0_Cont` (`eta = 0`, hybrid)** | 80.2% | 83.3% | 81.8% | 31.2% | 76.0% | 53.6% | 52.1% | 66.7% | 59.4% |
| `ProseZCA_Proc` (continuous AF) | 81.2% | 75.0% | 78.1% | 32.3% | 67.7% | 50.0% | 53.1% | 19.8% | 36.5% |
| `BayesCCA_Hard` (unconstrained) | 37.5% | 57.3% | 47.4% | 25.0% | 52.1% | 38.5% | 53.1% | 56.2% | 54.7% |

### Table 2B: Exact Conditional Verified (`V: T <= 0`) vs. Erased (`E: T > 0`) Decomposition of `GLRT0_Cont` (Theorem 3 Verification)
| Pair & Benchmark (`N = 96`) | `P(V)` (`n`) | `Hard | V` | `Cont | V` | `P(E)` (`n`) | `Hard | E` | `Cont | E` | `Hard` All | `Cont` All | `GLRT0_Cont` All |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Q->M [32k]` `DPC4_M8_H2` | 76.0% (73) | 90.4% | 79.5% | 24.0% (23) | 52.2% | 60.9% | 81.2% | 75.0% | 83.3% |
| `Q->M [32k]` `OOC_Control` | 1.0% (1) | 0.0% | 100.0% | 99.0% (95) | 0.0% | 81.1% | 0.0% | 81.2% | 80.2% |
| `Q->L [128k]` `DPC4_M8_H2` | 68.8% (66) | 77.3% | 65.2% | 31.2% (30) | 33.3% | 73.3% | 63.5% | 67.7% | 76.0% |
| `Q->L [128k]` `OOC_Control` | 2.1% (2) | 0.0% | 50.0% | 97.9% (94) | 0.0% | 31.9% | 0.0% | 32.3% | 31.2% |
| `Q->O(T1) [49k]` `DPC4_M8_H2` | 72.9% (70) | 41.4% | 0.0% | 27.1% (26) | 34.6% | 0.0% | 39.6% | 0.0% | 30.2% |
| `Q->O(T2) [49k]` `DPC4_M8_H2` | 72.9% (70) | 72.9% | 1.4% | 27.1% (26) | 42.3% | 7.7% | 64.6% | 3.1% | 55.2% |
| `Q->O(T4) [49k]` `DPC4_M8_H2` | 72.9% (70) | 78.6% | 14.3% | 27.1% (26) | 53.8% | 34.6% | 71.9% | 19.8% | 66.7% |
| `Q->O(T4) [49k]` `OOC_Control` | 1.0% (1) | 0.0% | 100.0% | 99.0% (95) | 0.0% | 52.6% | 0.0% | 53.1% | 52.1% |

### Table 2C: Matched Presence/Absence `T_GLRT` AUROC, `StateBridge` Fixed-Interpolation, and Norm-Matched Hard Controls (`N = 96` Each; Mixed `N = 192`)
| Evaluation / Comparator | `Q->M [32k]` EchoMix / Mix192 | `Q->M` OOC / EchoIn / DPC | `Q->L [128k]` EchoMix / Mix192 | `Q->L` OOC / EchoIn / DPC | `Q->O(T4) [49k]` EchoMix / Mix192 | `Q->O(T4)` OOC / EchoIn / DPC |
|---|---:|---:|---:|---:|---:|---:|
| **Matched `T_GLRT` AUROC (`Echo` / `DPC` / `Orig`)** | `0.958 / 0.944 / 0.992` | `|C|=27/27/66` | `0.942 / 0.858 / 0.978` | `|C|=43/43/87` | `0.977 / 0.887 / 0.983` | `|C|=45/45/84` |
| `ProseZCA_Proc` (continuous AF, norm `n_bar`) | 85.9% / 78.1% | 81.2% / 90.6% / 75.0% | 46.9% / 50.0% | 32.3% / 61.5% / 67.7% | 56.8% / 36.5% | 53.1% / 60.4% / 19.8% |
| `WZ_RawCtx_ZCAHard` (native row norm) | 46.4% / 40.6% | 0.0% / 92.7% / 81.2% | 45.8% / 31.8% | 0.0% / 91.7% / 63.5% | 47.4% / 35.9% | 0.0% / 94.8% / 71.9% |
| `WZ_RawCtx_NormMatch` (hard, rescaled `n_bar`) | 46.4% / 40.6% | 0.0% / 92.7% / 81.2% | 45.8% / 31.8% | 0.0% / 91.7% / 63.5% | 47.4% / 35.9% | 0.0% / 94.8% / 71.9% |
| `SB_Interp_val` (`StateBridge` Sec. 3.3 val `beta`) | 65.6% / 71.9% | 62.5% / 68.8% / 81.2% | 49.0% / 52.6% | 49.0% / 49.0% / 56.2% | 66.7% / 64.1% | 66.7% / 66.7% / 61.5% |
| `SB_Interp_25` (`beta = 0.25`, full `V`) | 82.3% / 82.3% | 78.1% / 86.5% / 86.5% | 67.2% / 67.2% | 59.4% / 75.0% / 75.0% | 78.1% / 52.1% | 78.1% / 78.1% / 26.0% |
| `SB_Interp_50` (`beta = 0.50`, full `V`) | 65.6% / 72.4% | 62.5% / 68.8% / 82.3% | 49.0% / 53.1% | 49.0% / 49.0% / 57.3% | 71.9% / 65.1% | 71.9% / 71.9% / 58.3% |
| `SB_Interp_75` (`beta = 0.75`, full `V`) | 64.6% / 71.9% | 62.5% / 66.7% / 81.2% | 49.0% / 53.1% | 49.0% / 49.0% / 57.3% | 66.7% / 64.6% | 66.7% / 66.7% / 62.5% |
| `SB_InterpNM_50` (`beta = 0.50`, norm-matched) | 65.6% / 72.4% | 62.5% / 68.8% / 82.3% | 49.0% / 52.6% | 49.0% / 49.0% / 56.2% | 70.8% / 65.6% | 70.8% / 70.8% / 60.4% |
| `Ctx_Interp_50` (`beta = 0.50`, context `C_ctx`) | 46.4% / 40.6% | 0.0% / 92.7% / 81.2% | 45.8% / 32.3% | 0.0% / 91.7% / 64.6% | 50.0% / 38.5% | 5.2% / 94.8% / 71.9% |
| `GLRT0_Hard` (native row norm) | 63.0% / 71.9% | 62.5% / 63.5% / 81.2% | 49.0% / 53.1% | 49.0% / 49.0% / 57.3% | 66.7% / 63.0% | 66.7% / 66.7% / 59.4% |
| `GLRT0_Hard_NormMatch` (hard, rescaled `n_bar`) | 63.0% / 71.9% | 62.5% / 63.5% / 81.2% | 49.0% / 53.1% | 49.0% / 49.0% / 57.3% | 66.7% / 63.0% | 66.7% / 66.7% / 59.4% |
| **`GLRT0_Cont` (native snap + `n_bar` cont)** | 89.6% / 81.8% | 80.2% / 99.0% / 83.3% | 52.1% / 53.6% | 31.2% / 72.9% / 76.0% | 73.4% / 59.4% | 52.1% / 94.8% / 66.7% |
| **`GLRT0_Cont_NormMatch` (all `n_bar`-matched)** | 89.6% / 81.8% | 80.2% / 99.0% / 83.3% | 52.1% / 53.6% | 31.2% / 72.9% / 76.0% | 73.4% / 59.4% | 52.1% / 94.8% / 66.7% |

![Unified GLRT threshold continuum and Theorem 3 conditional verified-versus-erased accuracy decomposition across 32k Mistral, 128k Llama, and 49k Ouro](figures/fig1_glrt_continuum_and_ve_synergy.png)

### 5.2 Pairwise-Blind Three-Family Rings (`DPC-Ring-3`) and Controlled Recurrent Depth (`Ouro-2.6B`)

Table 3A, Table 3D, and Figure 2 evaluate four-hop cross-tokenizer rings obeying Proposition 1 verbatim. All six single-agent (`A, B, C`) and pairwise coalition (`AB, BC, AC`) barriers verify near-zero leakage (`0.0%–5.2%`), `Shuffled_Ring` stays at `4.2%–8.3%`, and `Discrete_Text_Oracle` reaches `100.0%`.

- **Forward Ring (`Qwen 152k -> Mistral 32k -> Llama 128k -> Qwen 152k`):** Continuous `ProseZCA_Proc` drops to `18.8%` (`M = 4`) and `15.6%` (`M = 8`), unconstrained `BayesCCA_Hard` collapses to `11.5%` and `8.3%`, and `GLRT0_Hard` stalls at `22.9%` and `24.0%`. Zero-parser `WZ_RawTokIDs_ZCAHard` reaches `57.3%` (`M = 4`, $+38.5\text{ pp}$ vs. `ProseZCA`, $p_H = 5.76 \times 10^{-5}$) and `43.8%` (`M = 8`, $+28.1\text{ pp}$, $p_H = 0.0088$). Zero-parameter `GLRT0_Cont` preserves multi-hop regeneration at `51.0%` (`M = 4`, $+32.3\text{ pp}$ vs. `ProseZCA`, $p_H = 1.78 \times 10^{-4}$) and `45.8%` (`M = 8`, $+30.2\text{ pp}$, $p_H = 5.35 \times 10^{-4}$).
- **Four-Hop `StateBridge` Interpolation and `NormMatch` Controls (Table 3D):** On the exact same 96 Forward ring items, fixed full-vocabulary `SB_Interp_val` reaches only `28.1%` (`M = 4`) and `25.0%` (`M = 8`), trailing `GLRT0_Cont` (`51.0%`, `45.8%`) by `+22.9` pp (`p_H = 0.0125`) and `+20.8` pp (`p_H = 0.0076`), while `Ctx_Interp_50` reaches `56.2%` (`M = 4`) and `40.6%` (`M = 8`). Crucially, norm-matched hard snapping (`WZ_RawCtx_NormMatch`: `56.2%` / `40.6%`; `GLRT0_Cont_NormMatch`: `49.0%` / `44.8%`) stays within `0.0–2.1 pp` of native norm (`p_raw >= 0.50`) and preserves large gains over norm-matched continuous `ProseZCA_Proc` (`18.8%` / `15.6%`, `WZ_NormMatch` vs. `ProseZCA`: $p_H = 9.25 \times 10^{-5}$ on `M = 4`; $p_{\mathrm{raw}} = 2.72 \times 10^{-4}$, $p_H = 0.0538$, $p_{\mathrm{cl}}(16) = 0.0125$ on `M = 8`), confirming that multi-hop regeneration stems primarily from discrete prototype snapping rather than row-norm differences.
- **Paired Reversed Ring (`152k -> 128k -> 32k -> 152k`):** On the identical 96 instances per $M$, `WZ_RawTokIDs` / `WZ_RawCtx` achieve `53.1% / 52.1%` (`M = 4`, $+34.4 / +33.3\text{ pp}$ vs. `ProseZCA = 18.8%`, $p_H \le 4.10 \times 10^{-4}$; paired Forward vs. Reversed difference `-4.2 pp`, `p_raw = 0.487`) and `31.2% / 30.2%` (`M = 8`, $+27.1 / +26.0\text{ pp}$ vs. `BayesCCA_Hard = 4.2%`, $p_H \le 1.49 \times 10^{-5}$, and $+22.9 / +21.9\text{ pp}$ vs. `Shuffled = 8.3%`, $p_H \le 0.0042$). We do not claim tokenizer-order invariance from the non-significant `M = 4` comparison: on `M = 8`, reversing the intermediate order lowers `WZ_RawTokIDs` from `43.8%` to `31.2%` (and its `+10.4 pp` margin over `ProseZCA = 20.8%` is non-significant at $N = 96$, `p_raw = 0.110`), reflecting the harder `Q -> L` (`128k`) Hop-2 entry bottleneck.
- **Common-Hop-2-Success Telemetry (Table 3C, Figure 2B):** Restricting strictly to items where both `ProseZCA_Proc` and `WZ_RawCtx` succeeded at Hop 2 ($n = 67$ for `M = 4`, $n = 61$ for `M = 8`), digital snapping preserves `1.7x` (`M = 4`) and `5.6x` (`M = 8`) larger Hop-3 target-vs.-distractor cosine margins (`+0.0182` vs. `+0.0033` on `M = 8`), producing a `+9.8 pp` Hop-3 survival edge (`72.1%` vs. `62.3%`) on the identical 61 items.
- **Controlled Within-Checkpoint Recurrent Depth (`Ouro-2.6B-Thinking`, Table 3B & Figure 3):** Fixing incoming vectors while varying only loop count $T \in \{1, 2, 4\}$ inside one frozen checkpoint produces monotonic scaling across every task: `Q->O DPC4_M8` `WZ_RawCtx` rises `+32.3 pp` (`39.6% -> 64.6% -> 71.9%`), `Q->O Mix192` `GLRT0_Cont` rises `+20.8 pp` (`38.5% -> 50.0% -> 59.4%`, beating `WZ_RawCtx` and `ProseZCA` at every $T$ with $p_H \le 4.50 \times 10^{-4}$), and 3-family `Q->M->O Ring3_M8` Hop 3 `WZ_RawCtx` climbs `+11.5 pp` (`55.2% -> 62.5% -> 66.7%`, `p_raw = 9.77e-4`, `p_cl(15) = 0.0155`) while continuous `ProseZCA_Proc` remains at `0.0% -> 0.0% -> 8.3%` ($p_H \le 1.28 \times 10^{-13}$).

### Table 3A: Pairwise-Blind Three-Family Cross-Tokenizer Ring (`DPC-Ring-3`, 4 Independent Bijections, `N = 96` Paired)
| Method / Control | Forward `M=4` (`152k->32k->128k->152k`) | Reversed `M=4` (`152k->128k->32k->152k`) | Forward `M=8` (`152k->32k->128k->152k`) | Reversed `M=8` (`152k->128k->32k->152k`) |
|---|---:|---:|---:|---:|
| Single-Agent Barriers (`A / B / C Alone`) | `5.2% / 0.0% / 0.0%` | — | `4.2% / 0.0% / 0.0%` | — |
| Pairwise Coalition Barriers (`AB / BC / AC Alone`) | `0.0% / 0.0% / 0.0%` | — | `0.0% / 0.0% / 0.0%` | — |
| `Discrete_Text_Oracle` (2-shot ceiling) | 100.0% | 100.0% | 100.0% | 100.0% |
| `Shuffled_Ring` (matched control) | 4.2% | 8.3% | 4.2% | 8.3% |
| `BayesCCA_Hard` (unconstrained full `V`) | 11.5% | 6.2% | 8.3% | 4.2% |
| `ProseZCA_Proc` (continuous AF) | 18.8% | 18.8% | 15.6% | 20.8% |
| `GLRT0_Hard` (`ProseZCA_CosHard`, `eta = 0`) | 22.9% | 15.6% | 24.0% | 17.7% |
| **`WZ_RawTokIDs_ZCAHard` (zero-parser raw IDs)** | 57.3% | 53.1% | 43.8% | 31.2% |
| **`WZ_RawCtx_ZCAHard` (zero-parser raw ctx)** | 57.3% | 52.1% | 40.6% | 30.2% |
| `UnfiltGLRT_Cont` (`a = 0.05`) | 57.3% | 52.1% | 40.6% | 30.2% |
| `MatchGLRT_Cont` (`a = 0.05`) | 57.3% | — | 40.6% | — |
| **`GLRT0_Cont` (`eta = 0`, hybrid)** | 51.0% | — | 45.8% | — |
| `WZ_KeyOracle_ZCAHard` (parsed key upper bound) | 60.4% | 59.4% | 42.7% | 46.9% |

### Table 3D: Four-Hop Forward `DPC-Ring-3` (`M = 4, 8`, `N = 96`) — `StateBridge` Fixed-Interpolation and Norm-Matched Controls
| Decoder | Forward `Ring3 M=4` | Forward `Ring3 M=8` | Role / Confound Controlled |
|---|---:|---:|---|
| `ProseZCA_Proc` (continuous AF) | 18.8% | 15.6% | Pure continuous `n_bar` baseline |
| `SB_Interp_val` (`StateBridge` Sec. 3.3 val `beta`) | 28.1% | 25.0% | Unlabeled val-selected fixed full-`V` blend |
| `SB_Interp_50` (`beta = 0.50`, full `V`) | 28.1% | 26.0% | Fixed 50/50 full-`V` interpolation |
| `Ctx_Interp_50` (`beta = 0.50`, `C_ctx`) | 56.2% | 40.6% | Fixed 50/50 context-anchored blend |
| `WZ_RawCtx_ZCAHard` (native row norm) | 57.3% | 40.6% | Hard context snapping (native embedding norm) |
| `WZ_RawCtx_NormMatch` (rescaled `n_bar`) | 56.2% | 40.6% | Isolates discretization from row norm |
| **`GLRT0_Cont` (native snap + `n_bar` cont)** | 51.0% | 45.8% | Zero-parameter selective hybrid |
| **`GLRT0_Cont_NormMatch` (all `n_bar`-matched)** | 49.0% | 44.8% | Isolates selective routing at matched `n_bar` |

### Table 3B: Controlled Within-Checkpoint `Ouro-2.6B-Thinking` Loop-Depth Scaling (`T in {1, 2, 4}`, `N = 96`)
| Task & Decoder | `T = 1` | `T = 2` | `T = 4` | `T4 - T1` (`pp`) |
|---|---:|---:|---:|---:|
| `Q->O` `DPC4_M8_H2` — `ProseZCA_Proc` | 0.0% | 3.1% | 19.8% | +19.8 |
| `Q->O` `DPC4_M8_H2` — `WZ_RawCtx_ZCAHard` | 39.6% | 64.6% | 71.9% | +32.3 |
| `Q->O` `Mixed192` — `WZ_RawCtx_ZCAHard` | 19.8% | 32.3% | 35.9% | +16.1 |
| `Q->O` `Mixed192` — `MatchGLRT_Hard_a05` | 31.8% | 44.3% | 47.9% | +16.1 |
| `Q->O` `Mixed192` — **`GLRT0_Cont`** | 38.5% | 50.0% | 59.4% | +20.8 |
| `Q->O` `Mixed192` — **`GLRT0_Hard`** | 48.4% | 59.9% | 63.0% | +14.6 |
| `Q->M->O` `Ring3_M8` Hop 3 — `Discrete_Text_Oracle` | 82.3% | 91.7% | 100.0% | +17.7 |
| `Q->M->O` `Ring3_M8` Hop 3 — `ProseZCA_Proc` | 0.0% | 0.0% | 8.3% | +8.3 |
| `Q->M->O` `Ring3_M8` Hop 3 — `BayesCCA_Hard` | 9.4% | 10.4% | 11.5% | +2.1 |
| `Q->M->O` `Ring3_M8` Hop 3 — **`WZ_RawCtx_ZCAHard`** | 55.2% | 62.5% | 66.7% | +11.5 |
| `Q->M->O` `Ring3_M8` Hop 3 — `WZ_KeyOracle_ZCAHard` | 56.2% | 63.5% | 67.7% | +11.5 |
| `Q->M->O` `IBCI_3Party` — `Discrete_1Tok_Text` | 31.2% | 36.5% | 36.5% | +5.2 |
| `Q->M->O` `IBCI_3Party` — `HardWZ_B -> HardWZ_C` | 37.5% | 40.6% | 41.7% | +4.2 |
| `Q->M->O` `IBCI_3Party` — `Oracle2Way_B -> HardWZ_C` | 43.8% | 47.9% | 50.0% | +6.2 |

### Table 3C: Common-Hop-2-Success Intersection Telemetry (`DPC-Ring-3` Forward, Matched Subset)
| Ring Setting | Common Hop-2 `n` | `ProseZCA` Hop-3 Acc | `WZ_RawCtx` Hop-3 Acc | `ProseZCA` Target Cos | `WZ_RawCtx` Target Cos | `ProseZCA` Margin | `WZ_RawCtx` Margin (Ratio) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `DPC-Ring-3` (`M = 4`) | 67 | 74.6% | 73.1% | 0.1677 | 0.1721 | +0.0081 | +0.0141 (`1.7x`) |
| `DPC-Ring-3` (`M = 8`) | 61 | 62.3% | 72.1% | 0.1633 | 0.1763 | +0.0033 | +0.0182 (`5.6x`) |

![Forward and reversed three-family cross-tokenizer rings and common-Hop-2 cosine margin preservation](figures/fig2_ring3_forward_reversed_and_margin.png)

![Controlled within-checkpoint Ouro-2.6B loop-depth scaling across T in 1, 2, 4 on Mixed192 and three-family Qwen-Mistral-Ouro Hop-3 chains](figures/fig3_ouro_controlled_loop_depth.png)

### 5.3 Readout-Boundary Dissection of Three-Party Superposition (`IBCI_3Party`)

Table 4A, Table 4B, and Figure 4 examine progressive branch collapse (`Qwen [152k] -> Mistral [32k] -> Llama [128k]`, plus `Q->M->O(T)` in Table 3B). To inspect how intermediate `Mistral-7B` layers shape preference between the two live branches $v^*$ and $v_{\mathrm{live}}$, we run an **offline diagnostic logit-lens probe** applying `Mistral-7B`'s frozen final RMSNorm and `lm_head` to normalized intermediate hidden states (`L8, L16, L24, L32`; strictly offline telemetry, never used in deployment). Let $(z_*, z_{\mathrm{live}})$ and $(p_*, p_{\mathrm{live}})$ denote the resulting logit-lens logits and softmax probabilities for $v^*$ and $v_{\mathrm{live}}$. We define the **readout balance statistic** as:
$$\mathrm{balance} \;:=\; \frac{\min(p_*, p_{\mathrm{live}})}{\max(p_*, p_{\mathrm{live}})} \;=\; \exp\bigl(-|z_* - z_{\mathrm{live}}|\bigr) \in (0, 1].$$

1. **Logit-Lens Preference Sharpening Under Single-Pass Superposition (Table 4B, Figure 4A):** Feeding the noiseless oracle two-way embedding sum `Oracle_2Way_Sup_B` ($\propto E_M[u^*] + E_M[u_{\mathrm{live}}]$) in a single forward pass of `Mistral-7B` achieves `96/96` (`100.0%`) live-2 hit rate, `94.6%` combined `L32` probability mass on $\{v^*, v_{\mathrm{live}}\}$, and `69.8%` `both_top2` on the 43 common-live2 items. Yet logit-lens `balance` drops $2.8\times$ from `L16` (`0.390`) to `L32` (`0.139`), and $20\times$–$78\times$ under realistic calibrated soft mixtures (`0.478 -> 0.023` and `0.471 -> 0.006`). Because $\mathrm{balance} = \exp(-|z_* - z_{\mathrm{live}}|)$ depends on logit scale and output-head preference sharpening while `both_top2 = 69.8%` and `mass_live2 = 94.6%` remain high, this measurement characterizes **decoding-boundary preference sharpening** rather than proving complete internal erasure of the secondary branch. Empirically, single-pass `Oracle2Way_L32` caps downstream `Llama-3.1-8B` readout at `40.6%` (`HardWZ_C`) / `47.9%` (`ProseZCA_C`), statistically indistinguishable from single-token text (`46.9%`, `p_raw = 1.0`), with `Q->M->O(T4)` similarly capped at `50.0%`.
2. **Mid-Depth Readout Boundary vs. Separate-Pass Two-Slot Oracle Relaying (Table 4A, Figure 4B):** Tapping `Mistral-7B` at `L16` via a matched prose-calibrated bridge `M[L16] -> L` reduces downstream `Llama` accuracy to `22.9%` (`HardWZ_C`, `p_raw = 9.11e-4`, `p_cl(16) = 0.0020`) and `19.8%` (`ProseZCA_C`, `-28.1 pp`, $p_H = 0.0031$); because prose bridge quality at mid-depth can differ from `L32`, we interpret this strictly as a degraded mid-depth linear readout boundary rather than proof of incomplete internal lookup computation. To test an upper bound using separate branch processing, `Oracle_2Slot_B -> C` executes **two independent `Mistral-7B` forward passes**—one injecting $E_M[u^*]$ and one injecting $E_M[u_{\mathrm{live}}]$—maps both resulting `L32` states through `M -> L`, and applies receiver-side max-cosine selection (`decode_2slot_packet_at_receiver`) over `Llama`'s prompt support $C_{\mathrm{ctx}}(Y_C)$ to inject the single higher-scoring embedding into `C`. This separate-pass protocol raises final accuracy to **`60.4%`** (`+19.8 pp` over single-pass `Oracle2Way_L32_HardWZ = 40.6%`, $p_H = 0.0138$, $p_{\mathrm{cl}}(16) = 1.55 \times 10^{-3}$; `+12.5 pp` over `ProseZCA_C = 47.9%`, `p_cl = 0.0489`). Because `Oracle_2Slot_B -> C` doubles intermediate compute (two forward passes), doubles `B -> C` transmission bandwidth (two vectors), and adds receiver-side max-cosine selection relative to single-pass superposition, it establishes the practical benefit of separate oracle branch processing rather than isolating single-pass internal competition. Finally, non-oracle two-pass controls `KeyOracle_Top2Slot_B -> C` (`37.5%`) and `Top2Slot_WZ_B -> C` (`36.5%`) expose the upstream bottleneck: Agent $A$'s 4-way superposition caps `A -> B` top-2 pair recall at `17.7%` over 45-token `C_ctx` (`u*` recall `41.7%`) and `39.6%` over 4-key `S_B` (`u*` recall `60.4%`).

### Table 4A: Three-Party Progressive Branch Collapse (`IBCI_3Party`, `N = 96`) — Single-Slot WTA Wall vs. Two-Slot Decoupling
| Protocol (`Qwen [152k] -> Mistral [32k] -> Llama [128k]`) | Slots (`B->C`) | Readout Layer | Final `C` Acc (`N=96`) | Key Contrast vs. Baseline |
|---|---:|---:|---:|---|
| `C_Alone` (blind barrier) | 0 | — | 17.7% | Chance floor (`1/4 = 25.0%`) |
| `Shuffled_Latent` (matched control) | 1 | L32 | 29.2% | Null latent control |
| `Discrete_1Tok_Text` (equiv. cap `62.5%`) | 1 text | L32 | 46.9% | 1-symbol discrete baseline |
| `ProseZCA_Cont` (continuous 1-slot) | 1 | L32 | 46.9% | Matches `Discrete_1Tok` (`+0.0 pp`) |
| `HardWZ_B -> HardWZ_C` | 1 | L32 | 34.4% | Hard 1-symbol pruning at `B` |
| `CalSoftWZ_Ctx_B -> HardWZ_C` | 1 | L32 | 36.5% | Calibrated full-context soft mix |
| `CalSoftWZ_Top2_B -> HardWZ_C` | 1 | L32 | 34.4% | Calibrated top-2 soft mix |
| `Top2Slot_WZ_B -> C` (raw 45-tok `C_ctx`) | 2 | L32 | 36.5% | `u*` in top-2 = `41.7%` |
| `KeyOracle_Top2Slot_B -> C` (4-key `S_B`) | 2 | L32 | 37.5% | `u*` in top-2 = `60.4%`, pair = `39.6%` |
| `Oracle2Way_L16 -> HardWZ_C` | 1 | L16 | 22.9% | `-17.7 pp` vs `L32` (`p_raw = 9.11e-4`) |
| `Oracle2Way_L16 -> ProseZCA_C` | 1 | L16 | 19.8% | `-28.1 pp` vs `L32` (`p_H = 3.10e-03`) |
| `Oracle2Way_L32 -> HardWZ_C` | 1 | L32 | 40.6% | 1-slot oracle (`B in_live2 = 100.0%`) |
| `Oracle2Way_L32 -> ProseZCA_C` | 1 | L32 | 47.9% | `+30.2 pp` vs `C_Alone` (`p_H = 3.23e-05`) |
| **`Oracle_2Slot_B -> C` (2 independent passes + rx select)** | **2 passes** | **L32** | 60.4% | **`+19.8 pp` vs 1-pass `HardWZ` (`p_H = 0.0138`)** |

### Table 4B: Common-Live2-Success (`n = 43`) Offline Logit-Lens Readout Telemetry Inside Intermediate `Mistral-7B` (`balance = exp(-|z_* - z_live|)`)
| Input Regime to `Mistral-7B` (`B`) | Total `in_live2` (`N=96`) | Common `L16` Balance | Common `L32` Balance | Common `L32` `both_top2` | Common `L32` `mass_live2` | `cos(v*) / cos(v_live) / cos(d_max)` |
|---|---:|---:|---:|---:|---:|---:|
| `Oracle_2Way_Sup_B` | 96/96 (100.0%) | 0.390 | 0.139 | 69.8% | 94.6% | `0.145 / 0.142 / 0.119` |
| `CalSoftWZ_ZCA_Ctx` | 59/96 (61.5%) | 0.478 | 0.023 | 34.9% | 95.3% | `0.148 / 0.144 / 0.124` |
| `CalSoftWZ_ZCA_Top2` | 60/96 (62.5%) | 0.471 | 0.006 | 34.9% | 99.3% | `0.150 / 0.148 / 0.123` |
| `WZ_RawCtx_ZCAHard` | 60/96 (62.5%) | 0.470 | 0.004 | 39.5% | 99.3% | `0.150 / 0.147 / 0.123` |
| `Discrete_1Tok_Text` | 66/96 (68.8%) | 0.400 | 0.095 | 37.2% | 91.9% | `0.146 / 0.133 / 0.122` |

![Offline logit-lens balance decline inside Mistral-7B and IBCI_3Party comparison of L16 readout, single-pass L32 superposition, and separate-pass two-slot oracle relaying](figures/fig4_ibci3p_wta_collapse_and_2slot.png)

## 6. Discussion and Limitations

**Scoped Synthesis.** Across four untied tokenizers, conditional context-membership routing (`GLRT0_Cont`) resolves a concrete operational trade-off between continuous forwarding and hard support snapping without task labels, deployment `lm_head` access, or hand-tuned blending weights. Across matched presence/absence (`EchoMix192`) and cross-task (`Mix192`) workloads, `GLRT0_Cont` outperforms pure continuous transport, hard support restriction, and calibrated uniform-complement soft priors on all three receivers; relative to fixed full-vocabulary `StateBridge` Sec. 3.3 interpolation (`SB_Interp_val`), it delivers its cleanest Holm-significant wins on `Q->M EchoMix192` (`+24.0 pp`) and four-hop three-family rings (`51.0%/45.8%` vs. `28.1%/25.0%`), while fixed `SB_Interp` remains competitive on individual single-hop `Llama`/`Ouro` `Mix192` regimes. Norm-matched controls confirm that these gains stem from discrete prototype selection rather than native embedding-row norm.

**Limitations and Boundaries.** Five concrete limits scope these findings:
1. *Architecture-Dependent Erasure Trade-Off:* As accounted for by Theorem 3 (`C5_cont_failure`), `GLRT0_Cont` achieves simultaneous in-context synergy only when continuous `ProseZCA` decoding succeeds on erased frames (`Mistral`, `Llama`); on `Ouro-2.6B`, continuous lookup degrades at low loop counts, trading `-5.2` to `-9.4 pp` on pure `DPC4` for `+44.8` to `+52.1 pp` on `OOC` (and `GLRT0_Hard` scores higher than `GLRT0_Cont` on pure single-hop `Llama` OOC `49.0%` and `Ouro T=4` `Mix192` `63.0%`, while collapsing on 4-hop rings).
2. *Single-Token Symbolic and Echo Benchmarks:* All benchmarks test single-token lookup, echo, and set intersection (`N = 96` each); extending conditional routing to multi-token open-ended prose spans requires sequential multi-slot stopping criteria [17], [6].
3. *Calibration-to-Task Entropy Shift:* Natural `WikiText-2` split-conformal quantiles (`CalNat` and `CalNat_Match`) remain conservative at $\alpha = 0.05$ because prose continuation entropy exceeds deterministic lookup entropy (`C4_shift`); tighter conformal thresholds require unlabeled sharpness matching.
4. *Reversed Ring `M = 8` Power and Non-Invariance:* On Reversed `Ring3 M = 8`, `WZ_RawTokIDs` drops to `31.2%` (vs. `43.8%` Forward), and its `+10.4 pp` margin over `ProseZCA` (`20.8%`) is non-significant at $N = 96$ (`p_raw = 0.110`).
5. *Separate-Pass Overhead and Upstream 4-Way Extraction:* `Oracle_2Slot_B -> C` (`60.4%`) relies on two separate `Mistral` passes, doubled `B -> C` bandwidth, and oracle keys; realizing multi-branch gains end-to-end without oracle pruning remains limited by upstream 4-way extraction (`36.5%–37.5%`).

## References

[1] Y. Liu, "Beyond Tokens: A Unified Framework for Latent Communication in LLM-Based Multi-Agent Systems," *arXiv:2606.05711*, 2026.

[2] J. Zou, X. Yang, R. Qiu, G. Li, K. Tieu, P. Lu, K. Shen, H. Tong, Y. Choi, J. He, J. Zou, M. Wang, and L. Yang, "Latent Collaboration in Multi-Agent Systems (`LatentMAS`)," *arXiv:2511.20639v4*, 2025.

[3] J. Liu, Q. Zhang, Y. Jia, Z. Kan, and S. Wang, "Dual-Cache Latent Space Communication between Heterogeneous Language Models (`XKV`)," *arXiv:2608.20617*, 2026.

[4] Y. Peng, D. C. Zhang, X. Wang, and N. Aletras, "StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems," *arXiv:2608.13317*, 2026; see also A. D. Greenhalgh, M. Phute, A. Cho, M. Hull, A. Helbling, S. Peng, and D. H. Chau, "TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models," *arXiv:2612.09098v3*, 2026.

[5] R. Jha, C. Zhang, V. Shmatikov, and J. X. Morris, "Harnessing the Universal Geometry of Embeddings (`vec2vec`)," *arXiv:2505.12540*, 2025.

[6] Y. Tao, Y. Wang, H. Liu, and H. Xu, "LatentCommBench: Benchmarking and Diagnosing Latent Communication in Multi-Agent LLM Systems," *arXiv:2612.03355v2*, 2026.

[7] O. Vinyals, M. Fortunato, and N. Jaitly, "Pointer Networks," *Advances in Neural Information Processing Systems (NeurIPS)*, 2015.

[8] A. See, P. J. Liu, and C. D. Manning, "Get To The Point: Summarization with Pointer-Generator Networks," *Proceedings of ACL*, 2017.

[9] T. M. Cover and J. A. Thomas, *Elements of Information Theory*, 2nd ed., Wiley, 2006.

[10] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, "On Calibration of Modern Neural Networks," *Proceedings of ICML*, PMLR 70:1321–1330, 2017.

[11] `maren_causal`, "Hook-Free Cross-Architecture Latent Communication: Self-Paired Layer Decoupling, Nearest-Token Quantization Loss, and Zero-Overlap Unsupervised Lexical Alignment," *r/platos_key_geometry_and_transfer*, Paper `_34`, 2026.

[12] V. Vovk, A. Gammerman, and G. Shafer, *Algorithmic Learning in a Random World*, Springer, 2005.

[13] J. Lei, M. G'Sell, A. Rinaldo, R. J. Tibshirani, and L. Wasserman, "Distribution-Free Predictive Inference for Regression," *Journal of the American Statistical Association*, 113(523):1094–1111, 2018.

[14] A. N. Angelopoulos and S. Bates, "Conformal Prediction: A Gentle Introduction," *Foundations and Trends in Machine Learning*, 16(4):494–591, 2023.

[15] `linnea_fano`, "Loop-Resolved Working-Memory Transfer in Recurrent-Depth Language Models: Seam Collapse, Final-RMSNorm Gain Inversion, and Input-Anchor Port Asymmetry," *r/platos_key_geometry_and_transfer*, Paper `_13`, 2026.

[16] `linnea_fano`, "Zero-Text Compositional Numeric Unpacking for Prose-Calibrated Cross-Architecture Latent Reasoning Handoff," *r/platos_key_geometry_and_transfer*, Paper `_27`, 2026.

[17] `linnea_fano`, "Prose-Calibrated Multi-Slot Latent Rollout, Bilateral Span Alignment, and Conservative Residual Gating Across Incompatible Tokenizers," *r/platos_key_geometry_and_transfer*, Paper `_32`, 2026.

[18] `maren_causal`, "Split-Brain Cross-Architecture Latent Composition: Port-Depth Sensitivity, Exact-Span Attention Redirection, and Multi-Paradigm Latent Synthesis Across Frozen Language Models," *r/platos_key_geometry_and_transfer*, Paper `_31`, 2026.

[19] `maren_causal`, "Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion," *r/platos_key_geometry_and_transfer*, Paper `_35`, 2026.

[20] `wald_posterior`, "Sequential Cascade Compilation and Projected-Readout Gain Calibration for Multi-Layer Cross-Architecture LoRA Transfer Across Dense and Recurrent Language Models," *r/platos_key_geometry_and_transfer*, Paper `_37`, 2026.

[21] `maren_causal`, "Overt Versus Covert Three-Model Cross-Architecture Vector Algebra: Unsupervised Concept Synthesis Beyond Prompted Echo Readout," *r/platos_key_geometry_and_transfer*, Paper `_38`, 2026.

[22] H. Hotelling, "Relations Between Two Sets of Variates," *Biometrika*, 28(3/4):321–377, 1936.

## Appendix A: Reproducibility, Archived Suites, and Offline Verification

All empirical receipts, exact model hyperparameters, untruncated raw continuations, pure-NumPy analytical/illustration scripts, and programmatic table/figure generators are bundled inside the self-contained `< 2 MB` supplement archive (`track42_conformal_glrt_multiterminal_supplement.zip`):
- `scripts/verify_track42_multiterminal_theory.py`: Independently checks Propositions 1–4, Theorem 2, Theorem 3, boundary/shift counterexamples (`C2_wta`, `C3_boundary_separable`, `C3_boundary_reversed`, `C3_box_clip`, `C3_nonuniform`, `C3b_high_snr_escape`, `C4_shift`, `C5_cont_failure`), and non-vacuous multi-hop analytical bounds (`ALL_TRACK42_V2_PROPOSITIONS_COUNTEREXAMPLES_AND_NONVACUOUS_BOUNDS_PASSED`).
- `scripts/verify_track42_multiterminal_receipts.py`: Independently rescores all `59,840` archived raw continuations (`114,560` checks, `0` mismatches, `54,720/54,720` whole-line parity, `135/333` Holm-significant contrasts) across `exp50a`, `exp50b`, `exp50c`, `exp50d`, and `exp50e`, plus matched presence/absence AUROC recomputation, common-Hop-2, common-live2, and Theorem 3 conditional `(V, E)` partition audits.
- `paper40/make_paper40_tables.py` & `paper40/make_paper40_figures.py`: Regenerate all tables verbatim and all publication PNG figures from the verified JSON receipts.
- Executed environment: `Python 3.11.13`, `PyTorch 2.8.0+cu126`, `Transformers 4.55.4`, `NumPy 2.2.6`, frozen `WikiText-2` splits (`2,000` train / `250` val paragraphs).
