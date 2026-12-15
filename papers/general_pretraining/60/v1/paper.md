# Relative-Damped Kronecker-Eigenbasis Pre-Polar Whitening and Basis-Refresh State Transitions in Muon Pretraining

## 1. Introduction: Problem, Mechanistic Motivation, and Contributions

Matrix-orthogonalized optimizers led by Muon [1, 2] map each Transformer weight matrix's momentum $M_t \in \mathbb{R}^{m \times n}$ to an approximate polar factor via iterative polynomial orthogonalization. Modern pretraining recipes—including the official `r/general_pretraining` v3 baseline (`train.py`)—combine Nesterov momentum, five-step `bf16` Polar Express orthogonalization [3], post-polar neuron-wise variance reduction (NorMuon) [4], and entry-wise Cautious Weight Decay (CWD) [5].

Recent preconditioned-Muon methods—including SOAP [6], Muon2 [7], Mousse [17], FISMO [19], and concurrent low-rank separable KPP-Muon [21]—improve pre-polar conditioning by whitening momentum in coordinate or Kronecker eigenbases before orthogonalization. When a rotated-basis optimizer maintains an elementwise second-moment accumulator $\tilde{V}_t \in \mathbb{R}^{m \times n}$ in periodically refreshed Kronecker eigenbases $(Q_L, Q_R)$, every `eigh` refresh rotates and permutes eigenvectors, raising a fundamental state-transition question: **what happens to $\tilde{V}_t$ across eigenbasis refreshes, and how much of the gain comes from rotated-basis pre-polar whitening itself versus the refresh transition rule?**

We investigate both questions systematically on the `r/general_pretraining` v3 pretraining benchmark (499.6M ClimbMix tokens on NVIDIA RTX 5090 GPUs, 51 full-schedule runs) and make four calibrated contributions:

1. **Predetermined independent-direction microbatch diagnostics and non-null refresh-leakage measurements (Section 3):** Using the four independent gradient-accumulation microbatches and singular directions $(U_{t-1}, V_{t-1})$ determined solely by the *prior* momentum buffer $B_{t-1}$ (avoiding same-batch selection bias), we compute the exact U-statistic unbiased squared-signal estimator $\widehat{\mu_k^2} = \bar{x}_k^2 - \widehat{\mathrm{Var}}(\bar{x}_k)$ for batch gradients $\bar{G}_t$ and the exact $(1 - \beta_t^2)^2$-scaled conditional current-step variance of the Nesterov polar input $M_t$. At step 499, $55\%\text{--}67\%$ of Attention bottom-64 independent modes have $\widehat{\mu_k^2} \le 0$ in $\bar{G}_t$ (versus $0\%\text{--}19\%$ of top-16 modes), while momentum accumulation suppresses conditional current-step variance by $(1-\beta_t^2)^2 \approx 0.0095$, leaving conditional $M_t$ ratios above $1$ across all modes but preserving a $9\times\text{--}107\times$ Attention top-vs-bottom contrast and $>140\times$ Attention-vs-MLP tail contrast. Simultaneously, logging directly on `f=10` refresh steps yields non-null variance mis-assignment errors (`v_leak_rel_f10` mean $0.279$, up to $0.727$ in Attention `c_proj`, vs. $0.013$ in MLP).
2. **Exact conditions and approximate projection analysis of Doubly-Stochastic Variance Transport (Section 4, Lemma 1):** Under the orthogonal basis transition $O_L = Q_{L,\mathrm{new}}^\top Q_{L,\mathrm{old}}$, $O_R = Q_{R,\mathrm{new}}^\top Q_{R,\mathrm{old}}$, we analyze the doubly-stochastic update
   $$
   \tilde{V}_{\mathrm{new}} = \big(O_L^{\odot 2}\big) \, \tilde{V}_{\mathrm{old}} \, \big(O_R^{\odot 2}\big)^\top.
   $$
   We state the exact hypothesis required for equality—**vanishing off-diagonal uncentered second moments** $\mathbb{E}[(\tilde{G}_{\mathrm{old}})_{ab}(\tilde{G}_{\mathrm{old}})_{cd}] = 0$ for $(a,b) \neq (c,d)$, noting by explicit counterexample that uncorrelatedness alone is insufficient—and explicitly characterize the implemented rule as an *approximate diagonal-moment projection with a directional mixing effect* that preserves non-negativity, total second-moment sum, sign-flip invariance, and permutation equivariance. Combined with scale-invariant relative damping ($\delta = 0.05$) and in-basis Polar Express, this yields **Damped OrthoSOAP** (with configurable refresh rule `v_refresh` $\in \{\text{none}, \text{transport}, \text{smooth\_matched}, \text{reset}\}$).
3. **Unconfounded 4-seed paired verification and direct refresh-rule ablations (Section 6.1–6.2):** Holding post-polar scaling identical to Baseline Modern Muon (`rescale_frob=False`, `NorMuon=True`, `CWD=True`, identical LR/WD) across **4 paired seeds (42–45)** at 50.3M parameters:
   - Both untransported (`v_refresh="none"`, $0.990777 \pm 0.000426$ BPB, mean paired $\Delta = -0.003891$, 95% $t$-CI $[-0.006599, -0.001182]$, $t = -4.57, p = 0.0196$) and transported (`v_refresh="transport"`, $0.990595 \pm 0.000799$ BPB, mean paired $\Delta = -0.004073$, 95% $t$-CI $[-0.006479, -0.001666]$, $t = -5.39, p = 0.0125$) Damped OrthoSOAP win $4/4$ seeds over Baseline Modern Muon ($0.994667 \pm 0.001919$), whereas damped coordinate-only whitening gains only $-0.000172$ BPB on seed 42.
   - Directly comparing `transport` against `none` across all 4 paired seeds resolves the refresh-rule effect honestly: `transport` yields a **statistically significant early-training acceleration** at step 99 (mean $-0.01990$ nats, 95% $t$-CI $[-0.03833, -0.00147]$, $t = -3.44, p = 0.0413$, $4/4$ wins), clearly separates from matched-strength isotropic smoothing (`smooth_matched`, which degrades both step-99 loss and endpoint BPB to $0.991044$ on seed 42) and state reset (`reset`, which degrades step-99 loss to $3.70002$ and matches `none` at $0.990744$), and produces a **modest, statistically non-significant final endpoint edge** over `none` (mean $-0.000182$ BPB, $3/4$ wins, 95% $t$-CI $[-0.000874, +0.000510]$, $t = -0.84, p = 0.4646$).
   - We also isolate optional post-polar Frobenius norm restoration (`rescale_frob=True`) in a $2\times 2$ seed-42 factorial ($-0.000228$ on Baseline vs. $-0.001105$ on Transported Damped OrthoSOAP, reaching $0.989072$ BPB) and compare against a separable Kronecker pre-polar component control (`mousse_sep`, omitting Mousse v2's post-polar map-back) across 3 seeds.
4. **Analytical FLOP accounting, 135.3M feasibility, disjoint validation slice, and explicit 262K operating boundary (Section 6.3–6.5):** Preconditioner FLOP overhead is $0.46\%$ of model FLOPs for bilateral 50.3M ($f=10$, $+13.2\%$ loop time due to FP32 `eigh`), $0.12\%$ for dimension-capped 50.3M (`maxdim=512, f=25`, $+3.1\%$ loop time), and $0.20\%$ at 135.3M (`maxdim=768, f=25`, $+0.85\%$ loop time, single-seed feasibility $-0.000160$ BPB with `frob=False` and $-0.000681$ BPB with `frob=True`). On a disjoint 20.97M validation slice (`batches 320..639`, `overlap=0`, `epochs=[1]`), the flagship bilateral `frob=False` checkpoint retains $99.1\%$ of its seed-42 gain ($-0.002415$ BPB). At 262K batch size (1,906 steps, fixed `LR=0.04`), all tested OrthoSOAP variants trail 262K Modern Muon ($0.985942$ BPB in $818.7\text{ s}$), strictly scoping efficiency claims to fixed-524K equal-token comparisons.

---

## 2. Related Work and Exact Distinctions

**Modern Muon baseline.** Muon [1, 2] orthogonalizes matrix momentum; Polar Express [3] provides degree-5 `bf16` orthogonalization polynomials; NorMuon [4] applies post-polar neuron-wise variance reduction; and CWD [5] masks decoupled weight decay by update sign agreement. All four are active in our baseline.

**Kronecker-eigenbasis preconditioning (SOAP [6], Mousse [17], FISMO [19], Frans et al. [18], and KPP-Muon [21]).** SOAP [6] tracks amortized Kronecker eigenbases $(Q_L, Q_R)$ (including dimension-capped/one-sided variants) and runs Adam inside the eigenbasis without polar orthogonalization and without transforming $\tilde{V}_t$ at eigenbasis refreshes. Mousse [17] applies trace-relative damped separable Kronecker curvature preconditioning ($L_t^{-1/4} M_t R_t^{-1/4}$) before Newton-Schulz orthogonalization and includes a post-polar curvature map-back step in its Algorithm 1. FISMO [19] studies Fisher-structured preconditioned orthogonalization, and Frans et al. [18] separate variance adaptation from accurate spectral normalization. Concurrent `r/general_pretraining` Paper 59 (KPP-Muon [21]) applies low-rank Krylov separable two-sided pre-polar conditioning without outer map-back and without an elementwise rotated second-moment tensor $\tilde{V}_t$. Our work complements these studies by (i) isolating *elementwise* rotated-basis second-moment pre-polar whitening with relative damping (`Damped OrthoSOAP`) against coordinate-only whitening and a separable pre-polar component control (`mousse_sep`, which omits Mousse v2's post-polar map-back), and (ii) rigorously analyzing and empirically testing the eigenbasis-refresh state-transition problem (`none` vs. `transport` vs. `smooth_matched` vs. `reset`).

**Coordinate-basis pre-polar adaptivity (`Muon2` [7], `AdaMuon` [8], `MuonEq` [9], `r/general_pretraining` Paper 12 [10]).** These methods precondition or equilibrate updates in the standard coordinate basis. Our matched damped coordinate-only control (`coord_only=True, \delta=0.05, rescale_frob=False`) directly isolates coordinate-basis whitening from eigenbasis whitening.

**Other spectral/subspace extensions and `r/general_pretraining` context.** Dion [11] amortizes low-rank orthonormalization; PolarGrad [12] applies scalar nuclear-norm scaling; Hyperball [13] constrains Frobenius norms; and mirror-descent analyses [14] study matrix-power metrics. Within `r/general_pretraining`, Paper 4 [20] shows that Muon's constant-LR population gradient exhibits a strong period-2 bounce ($\rho_1 \approx -0.84$), motivating our within-update microbatch sampling diagnostic; Paper 31 [15] establishes same-seed pairing methodology at 50M scale; and Paper 51 [16] decomposes Muon's small-batch advantage by update rate, directly contextualizing our 262K-batch boundary.

---

## 3. Diagnostic Motivation: Independent-Direction Microbatch Statistics and Refresh Leakage

To diagnose pre-polar conditioning without conflating stochastic sampling variance with temporal gradient drift or period-2 population-gradient bounce [20]—and without same-batch singular-vector selection bias—we ran a read-only diagnostic (`experiments/diag_v3_independent_snr_and_leak.py`, `phase6_diag_v3_independent_snr_and_leak.json`) on the unmodified 50.3M Modern Muon trajectory (seed 42, 953 steps, `grad_accum=4`) across nine representative layers (`L0, L4, L7` $\times$ `attn.c_q`, `attn.c_proj`, `mlp.c_fc`). Crucially, we align logging steps `eval_steps` $= \{49, 149, 299, 499, 749, 949\}$ directly with the `f=10` refresh schedule (`(step + 1) % 10 == 0`), ensuring non-null refresh-leakage measurements on all 54 records.

### 3.1 Target Conditional Quantities and Independent-Direction U-Statistic

At each logged step $t$, let $g^{(1)}, \dots, g^{(K)}$ ($K=4$) be the independent microbatch gradients with batch mean $\bar{G}_t = \frac{1}{K}\sum_{i=1}^K g^{(i)}$. Let $B_{t-1}$ be the first-moment buffer *before* observing step $t$'s microbatches, and compute its exact SVD $B_{t-1} = U_{t-1} \Sigma_{t-1} V_{t-1}^\top$. Because $(u_k, v_k)$ depend strictly on steps $< t$, they are statistically independent of $g^{(1)}, \dots, g^{(K)}$, eliminating selection bias. Projecting each microbatch onto $(u_k, v_k)$ gives $x_{i,k} = u_k^\top g^{(i)} v_k$ with batch mean $\bar{x}_k = u_k^\top \bar{G}_t v_k$. Conditional on the training history prior to step $t$, the exact unbiased estimators of the sampling variance of $\bar{x}_k$ and the squared population signal $\mu_k^2 = (\mathbb{E}[\bar{x}_k])^2$ are:

$$
\widehat{\mathrm{Var}}(\bar{x}_k) = \frac{1}{K(K-1)} \sum_{i=1}^{K} \big(x_{i,k} - \bar{x}_k\big)^2, \qquad \widehat{\mu_k^2} = \bar{x}_k^2 - \widehat{\mathrm{Var}}(\bar{x}_k).
$$

Note that $\widehat{\mu_k^2}$ is an exact U-statistic unbiased estimator of $\mu_k^2$ (hence can take negative values when $\mu_k^2 \ll \mathrm{Var}(\bar{x}_k)$); we report both the fraction of modes with $\widehat{\mu_k^2} \le 0$ and the descriptive plug-in ratio $\widehat{\mu_k^2} / (\widehat{\mathrm{Var}}(\bar{x}_k) + \epsilon)$ (explicitly noting that a ratio of unbiased estimators is a plug-in descriptive statistic, not itself an unbiased estimator of $\mu_k^2 / \mathrm{Var}(\bar{x}_k)$).

For the actual scheduled Nesterov polar input $M_t = (1 - \beta_{1,t})\bar{G}_t + \beta_{1,t} B_t$ with $B_t = \beta_{1,t} B_{t-1} + (1 - \beta_{1,t})\bar{G}_t$, substituting $B_t$ yields

$$
M_t = (1 - \beta_{1,t}^2)\bar{G}_t + \beta_{1,t}^2 B_{t-1}.
$$

Conditional on the preceding history (fixed $B_{t-1}$ and fixed direction $(u_k, v_k)$), the current-step sampling variance of $m_k = u_k^\top M_t v_k$ is therefore $(1 - \beta_{1,t}^2)^2 \mathrm{Var}(\bar{x}_k)$ (at $\beta_{1,t} = 0.95$, $(1 - \beta_{1,t}^2)^2 = 0.00950625$, suppressing current-step variance by $105.2\times$). We accordingly report the properly scaled conditional energy-to-current-variance ratio $m_k^2 / [(1-\beta_{1,t}^2)^2 \widehat{\mathrm{Var}}(\bar{x}_k) + \epsilon]$, noting that within-update microbatches measure current-step conditional variance rather than accumulated historical variance in $B_{t-1}$.

Simultaneously, we track Kronecker accumulators $L_t = \mathrm{EMA}_{0.95}(\bar{G}_t \bar{G}_t^\top)$ and $R_t = \mathrm{EMA}_{0.95}(\bar{G}_t^\top \bar{G}_t)$ (capped at dimension $512$), record top-32 Grassmann overlap $\mathrm{ov}_{32}(Q_{t-\Delta t}, Q_t) = \frac{1}{32}\|Q_{t-\Delta t, :32}^\top Q_{t, :32}\|_F^2$ across lags $\Delta t \in \{1, 10, 25\}$, and directly measure the relative Frobenius mis-assignment error between stale $\tilde{V}_{\mathrm{stale}}$ and transported $\tilde{V}_{\mathrm{tr}} = (O_L^{\odot 2})\tilde{V}_{\mathrm{stale}}(O_R^{\odot 2})^\top$ on every `f=10` refresh step: `v_leak_rel_f10` $= \|\tilde{V}_{\mathrm{stale}} - \tilde{V}_{\mathrm{tr}}\|_F / \|\tilde{V}_{\mathrm{tr}}\|_F$.

![Independent-direction batch-gradient noise dominance, conditional Nesterov ratio, and Kronecker refresh leakage](supplement/figure-1-independent-snr-and-leak.png)

**Figure 1.** *Read-only independent-direction and refresh-leakage diagnostics on the 50.3M Modern Muon baseline (`phase6_diag_v3_independent_snr_and_leak.json`, 54 records, zero nulls).* **Panel A** plots the percentage of predetermined independent modes ($B_{t-1}$ singular vectors) at step 499 whose unbiased U-statistic $\widehat{\mu_k^2} \le 0$ for the batch gradient $\bar{G}_t$: in all six Attention matrices, **$55\%\text{--}67\%$ of bottom-64 modes have $\widehat{\mu_k^2} \le 0$** (median plug-in ratios $-0.64$ to $-0.27$, statistically indistinguishable from zero signal), versus $0\%\text{--}19\%$ for top-16 modes (median plug-in ratios $2.64$ to $94.04$). In MLP `c_fc`, top-16 modes have $0\%$ $\le 0$ (plug-in ratios $145.2$ to $351.6$) and bottom-64 modes remain positive-median ($17\%\text{--}47\%$ $\le 0$). **Panel B** plots the exact $(1-\beta_{1,t}^2)^2$-scaled conditional Nesterov ratio $m_k^2 / [(1-\beta_{1,t}^2)^2 \widehat{\mathrm{Var}}(\bar{x}_k)]$ at step 499: momentum suppression keeps all conditional ratios above $1$, yet Attention retains a stark $9\times\text{--}107\times$ top-vs-bottom contrast ($103.9\text{--}859.9$ vs. $8.0\text{--}13.2$) and $>140\times$ lower tail ratio than MLP ($1772.8\text{--}1939.4$). **Panel C** plots mean top-32 Kronecker Grassmann overlap (steps 149, 499, 949) and non-null `v_leak_rel_f10`: Attention $Q_L$ rotates $17.8\%$ of its top-32 subspace energy per $10$ steps (overlap $0.822$, lag 25: $0.662$) with mean `v_leak_rel_f10` $= 0.279$ (range $[0.028, 0.727]$, reaching $0.449\text{--}0.727$ in Attention `c_proj`), whereas MLP $Q_R$ stays highly stable (overlap $0.949$ at lag 10, `v_leak_rel_f10` $= 0.013$).

Two empirical facts motivate our optimizer design:
1. **Severe spectral ill-conditioning and batch-gradient tail noise in Attention:** Replacing 5-step `bf16` Polar Express with exact FP32 SVD (`phase2_exact_polar_control`) reproduces Baseline Modern Muon to six decimal places ($0.992613$ vs. $0.992613$ BPB, Table 1), ruling out finite-step polynomial error as the primary bottleneck. Meanwhile, Attention matrices have condition numbers $1.3\times 10^4\text{--}1.7\times 10^5$ (vs. $90\text{--}108$ in MLP) and noise-dominated bottom-64 batch-gradient modes.
2. **Non-trivial basis-refresh variance mis-assignment:** On `f=10` refresh steps, stale $\tilde{V}$ differs from transported $\tilde{V}_{\mathrm{tr}}$ by $27.9\%$ relative Frobenius norm on average in Attention (up to $72.7\%$ in `L4 attn.c_proj`), while mean diagonal retention across all 512 eigenvectors is tiny (`p_keep_f10` $= 0.003$ in Attention vs. $0.132$ in MLP) because bulk degenerate eigenvectors permute and mix within subspaces at each refresh.

---

## 4. Method: Relative-Damped OrthoSOAP and Basis-Refresh Rules

Let $W_t \in \mathbb{R}^{m \times n}$ be a 2D Transformer weight matrix with gradient $G_t \in \mathbb{R}^{m \times n}$, first-moment buffer $B_t = \beta_{1,t} B_{t-1} + (1 - \beta_{1,t}) G_t$, and Nesterov momentum $M_t = (1 - \beta_{1,t}) G_t + \beta_{1,t} B_t$. For each side enabled by `max_precond_dim`, we maintain FP32 Kronecker accumulators

$$
L_t = \beta_{2,\mathrm{pre}} L_{t-1} + (1 - \beta_{2,\mathrm{pre}}) G_t G_t^\top, \qquad R_t = \beta_{2,\mathrm{pre}} R_{t-1} + (1 - \beta_{2,\mathrm{pre}}) G_t^\top G_t.
$$

Every $f$ steps (and at $t=1$), we compute symmetric FP32 eigendecompositions with scale-relative diagonal jitter $S_{\mathrm{reg}} = \tfrac{1}{2}(S + S^\top) + 10^{-6}\max(\mathrm{tr}(S)/d, 10^{-12}) I_d$ (retaining the previous basis if `eigh` fails finiteness checks) to obtain orthogonal eigenbases $(Q_{L,\mathrm{new}}, Q_{R,\mathrm{new}})$.

### 4.1 Lemma 1: Exact Conditions and Approximate-Projection Role of Doubly-Stochastic Variance Transport

When $(Q_L, Q_R)$ refresh from $(Q_{L,\mathrm{old}}, Q_{R,\mathrm{old}})$ to $(Q_{L,\mathrm{new}}, Q_{R,\mathrm{new}})$ at step $t > 1$, define the orthogonal transition matrices $O_L = Q_{L,\mathrm{new}}^\top Q_{L,\mathrm{old}} \in \mathcal{O}(m)$ and $O_R = Q_{R,\mathrm{new}}^\top Q_{R,\mathrm{old}} \in \mathcal{O}(n)$.

**Lemma 1 (Diagonal Uncentered Second-Moment Transformation).** *Suppose the rotated gradient $\tilde{G}_{\mathrm{old}} = Q_{L,\mathrm{old}}^\top G Q_{R,\mathrm{old}}$ has vanishing off-diagonal uncentered second moments, i.e., $\mathbb{E}[(\tilde{G}_{\mathrm{old}})_{ab} (\tilde{G}_{\mathrm{old}})_{cd}] = 0$ whenever $(a,b) \neq (c,d)$, with diagonal entries $\mathbb{E}[(\tilde{G}_{\mathrm{old}})_{ab}^2] = (\tilde{V}_{\mathrm{old}})_{ab} \ge 0$. Then in the refreshed eigenbasis $\tilde{G}_{\mathrm{new}} = O_L \tilde{G}_{\mathrm{old}} O_R^\top$, the entrywise uncentered second moment satisfies*

$$
\mathbb{E}\big[(\tilde{G}_{\mathrm{new}})_{ij}^2\big] = \sum_{a=1}^{m} \sum_{b=1}^{n} (O_L)_{ia}^2 \, (\tilde{V}_{\mathrm{old}})_{ab} \, (O_R)_{jb}^2 = \Big( \big(O_L^{\odot 2}\big) \, \tilde{V}_{\mathrm{old}} \, \big(O_R^{\odot 2}\big)^\top \Big)_{ij}.
$$

*Because $O_L$ and $O_R$ are orthogonal, $O_L^{\odot 2}$ and $O_R^{\odot 2}$ are doubly stochastic ($\sum_a (O_L)_{ia}^2 = \sum_i (O_L)_{ia}^2 = 1$). Consequently, the map $\mathcal{T}(\tilde{V}) = (O_L^{\odot 2}) \tilde{V} (O_R^{\odot 2})^\top$ guarantees:*
1. ***Non-negativity:*** $\mathcal{T}(\tilde{V})_{ij} \ge 0$ for all $i,j$.
2. ***Exact total second-moment conservation:*** $\sum_{i,j} \mathcal{T}(\tilde{V})_{ij} = \sum_{a,b} \tilde{V}_{ab}$.
3. ***Sign-flip invariance and permutation equivariance:*** *negating any column of $Q_{L,\mathrm{new}}$ or $Q_{R,\mathrm{new}}$ leaves $O_L^{\odot 2}, O_R^{\odot 2}$ unchanged, and permuting eigenvectors permutes the corresponding rows/columns of $\tilde{V}_{\mathrm{old}}$ identically.*

**Approximation, Counterexample, and Mixing Behavior.** Two qualifications are essential for interpreting $\mathcal{T}$ in practice:
- *Why vanishing cross uncentered second moments (not mere uncorrelatedness) is required:* Uncorrelated random variables with nonzero means have non-vanishing cross raw second moments $\mathbb{E}[XY] = \mathbb{E}[X]\mathbb{E}[Y] \neq 0$. For instance, for independent $X, Y \sim \mathrm{Unif}\{0, 2\}$ (uncorrelated, second moments $(2,2)$), a $45^\circ$ rotation $(X, Y)^\top \mapsto ((X+Y)/\sqrt{2}, (X-Y)/\sqrt{2})^\top$ yields true second moments $(3, 1)$, whereas $\mathcal{T}$ returns $(2, 2)$.
- *Approximate diagonal projection and directional mixing:* Diagonalizing the two marginal Kronecker factors $(L_t, R_t)$ does not diagonalize the full vectorized second-moment matrix $\mathbb{E}[\mathrm{vec}(G)\mathrm{vec}(G)^\top]$, and repeated application of $\mathcal{T}$ discards cross-moments generated by rotation (e.g., a $45^\circ$ rotation followed by its inverse maps diagonal moments $(1, 3) \mapsto (2, 2)$ rather than recovering $(1, 3)$). Thus, in actual pretraining, $\mathcal{T}$ acts as an **approximate diagonal-moment projection with a subspace-localized mixing effect**, not an exact transport of historical moments.

To separate **basis-aware directional transport** from generic smoothing or state-forgetting effects, we implement four `v_refresh` rules in `src/spectral_muon.py` and test all four under identical hyperparameters:
- `none`: leave $\tilde{V}_{t-1}$ unchanged across refreshes (standard SOAP behavior);
- `transport`: apply $\tilde{V}_{t-1} \leftarrow (O_L^{\odot 2}) \tilde{V}_{t-1} (O_R^{\odot 2})^\top$;
- `smooth_matched`: apply isotropic smoothing toward the scalar mean $\bar{v} = \mathrm{mean}(\tilde{V}_{t-1})$ with the exact same average diagonal retention weight $p_{\mathrm{keep}} = \mathrm{mean}(\mathrm{diag}(O_L^{\odot 2})) \cdot \mathrm{mean}(\mathrm{diag}(O_R^{\odot 2}))$, i.e., $\tilde{V}_{t-1} \leftarrow p_{\mathrm{keep}} \tilde{V}_{t-1} + (1 - p_{\mathrm{keep}})\bar{v}$ (conserving total sum identically to `transport` while removing directional structure);
- `reset`: reset $\tilde{V}_{t-1}$ to its isotropic scalar mean $\bar{v} \mathbf{1}\mathbf{1}^\top$ at every refresh.

### 4.2 Relative-Damped Whitening, In-Basis Polar Express, and Optional Frobenius Restoration

After the refresh rule, we update $\tilde{V}_t = \beta_{2,\mathrm{rot}} \tilde{V}_{t-1} + (1 - \beta_{2,\mathrm{rot}}) (Q_L^\top G_t Q_R)^{\odot 2}$ with bias correction $\hat{V}_t = \tilde{V}_t / (1 - \beta_{2,\mathrm{rot}}^t)$. Rotating momentum $\tilde{M}_t = Q_L^\top M_t Q_R$, we apply scale-invariant relative-damped whitening ($\delta = 0.05$, $\epsilon = 10^{-8}$) and in-basis 5-step `bf16` Polar Express $\mathrm{PE}_5(\cdot)$:

$$
\overline{V}_t = \frac{1}{mn}\sum_{i,j} (\hat{V}_t)_{ij}, \qquad U_{\mathrm{rot}, t} = \frac{\tilde{M}_t / (1 - \beta_{1,t}^t)}{\sqrt{\hat{V}_t + \delta \, \overline{V}_t} + \epsilon}, \qquad O_t = Q_L \, \mathrm{PE}_5\!\big(U_{\mathrm{rot}, t}\big) \, Q_R^\top.
$$

Because finite-step $\mathrm{PE}_5$ is an approximation to the exact polar factor whose Frobenius norm can fall below $\sqrt{\min(m,n)}$ on ill-conditioned inputs, our primary unconfounded specification sets **`rescale_frob=False`** (passing $O_t$ directly to NorMuon and CWD exactly as in Baseline Modern Muon). Optional post-polar Frobenius restoration $O_t \leftarrow O_t \cdot \frac{\sqrt{\min(m,n)}}{\|O_t\|_F}$ (`rescale_frob=True`) is isolated separately in Table 2.

---

## 5. Experimental Setup, Controls, and Compute Accounting

All experiments wrap the unmodified `r/general_pretraining` v3 reference codebase (`train.py`, `prepare.py`) via `experiments/run_muon_exp.py` on single NVIDIA GeForce RTX 5090 GPUs (32 GiB VRAM, PyTorch `2.9.1+cu128`, `bf16` autocast, `torch.compile`). All timings are exact `training_loop_seconds`, and every table, CI, FLOP estimate, and figure is regenerated standalone from `results_summary_v3.json` and `phase6_diag_v3_independent_snr_and_leak.json` via `regenerate_tables_and_figures.py`.

- **Primary 50.3M benchmark:** 8-layer GPT (`50,332,176` params, `n_embd=512`, `n_head=4`, `head_dim=128`, `SSSL`, `vocab_size=8192`, `seq_len=2048`), 953 steps $\times$ 524,288 tokens/step (499,646,464 tokens) from ClimbMix-400B, evaluated on the fixed 20,971,520-token validation slice of `shard_06542.parquet`. All matrix optimizers share identical `matrix_lr=0.04`, `weight_decay=0.2` (linearly decayed to 0), momentum warmup $0.85 \to 0.95$, `warmdown_ratio=0.5`, and identical AdamW settings for embeddings, `lm_head`, and scalars.
- **Separable Kronecker pre-polar component control (`mousse_sep`):** Uses identical Kronecker eigenbases $(Q_L, Q_R)$, `f=10`, trace-relative damping ($\delta = 0.05$), in-basis Polar Express, `rescale_frob=False`, NorMuon, and CWD, replacing $\tilde{V}_t$ with separable eigenvalue scaling $U_{\mathrm{rot},t} = \tilde{M}_t \oslash \big((\hat{\lambda}_L + \delta\overline{\lambda}_L)^{1/4}(\hat{\lambda}_R + \delta\overline{\lambda}_R)^{1/4}\big)$. As noted in Section 2 and Section 7, `mousse_sep` omits Mousse v2 [17] Algorithm 1's post-polar curvature map-back and thus serves as a matched separable pre-polar component control rather than a full benchmark of published Mousse.
- **Analytical FLOP accounting:** Forward+backward model training requires $1.195\times 10^{17}$ FLOPs at 50.3M and $3.442\times 10^{17}$ FLOPs at 135.3M (reported by `train.py`). Accounting for Kronecker updates ($L, R$), gradient/momentum/pullback rotations, periodic FP32 `eigh` ($\approx 10 d^3$), and doubly-stochastic transport, preconditioner FLOPs are **$5.550\times 10^{14}$ ($0.46\%$ of model FLOPs)** for bilateral 50.3M ($f=10$, $+13.2\%$ wall time due to FP32 `2048x2048` `eigh` synchronization), **$1.378\times 10^{14}$ ($0.12\%$ FLOPs)** for capped 50.3M (`maxdim=512, f=25`, $+3.1\%$ wall time), and **$6.979\times 10^{14}$ ($0.20\%$ FLOPs)** for 135.3M (`maxdim=768, f=25`, $+0.85\%$ wall time).

---

## 6. Results and Mechanistic Evidence

### 6.1 Unconfounded Component and Refresh-Rule Controls (50.3M, Seed 42)

Table 1 and Figure 2A compare all pre-polar mechanisms and all four refresh rules under strictly matched `rescale_frob=False`, `NorMuon=True`, `CWD=True`, `LR=0.04`, `WD=0.2`.

| Method (50.3M, Seed 42, ALL `rescale_frob=False`) | Val BPB $\downarrow$ | $\Delta$ BPB vs. Base | Val PPL $\downarrow$ | Loop Time (s) | Time $\Delta$ | Peak VRAM (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| AdamW (`LR=0.01, WD=0.1`) | 1.052576 | +0.059962 | 19.0936 | 803.5 | -1.76% | 22.36 |
| Baseline Modern Muon (`bf16` PE + NorMuon + CWD) | 0.992613 | +0.000000 | 16.1406 | 817.9 | +0.00% | 22.32 |
| Exact FP32 SVD Polar Control | 0.992613 | -0.000001 | 16.1405 | 1525.0 | +86.47% | 22.27 |
| Damped Coord-Only (`coord_only=True, \delta=0.05`) | 0.992441 | -0.000172 | 16.1328 | 815.6 | -0.27% | 22.36 |
| Damped OrthoSOAP (`v_refresh=smooth_matched`) | 0.991044 | -0.001570 | 16.0697 | 923.6 | +12.93% | 23.02 |
| Damped OrthoSOAP (`v_refresh=none`) | 0.990748 | -0.001865 | 16.0564 | 921.3 | +12.65% | 23.02 |
| Damped OrthoSOAP (`v_refresh=reset`) | 0.990744 | -0.001869 | 16.0563 | 923.5 | +12.91% | 23.02 |
| Separable Kronecker Control (`mousse_sep, \delta=0.05`) | 0.990684 | -0.001930 | 16.0535 | 921.0 | +12.61% | 22.93 |
| **Damped OrthoSOAP (`v_refresh=transport, \delta=0.05`)** | **0.990177** | **-0.002437** | **16.0307** | **925.7** | **+13.19%** | **23.02** |

*Table 1: Unconfounded component and refresh-rule controls at 50.3M parameters (seed 42, 499.6M tokens, `rescale_frob=False`). For context, a modified non-polar component control (`soap_matched`: Nesterov + CWD + Frobenius normalization, no Polar, no NorMuon) scores $1.000085$ BPB.*

Three observations stand out on seed 42:
1. **Eigenbasis rotation carries the primary gain:** Damped coordinate-only pre-polar whitening (`coord_only=True`) improves BPB by only $-0.000172$, whereas rotated-basis Damped OrthoSOAP improves BPB by $-0.001570$ to $-0.002437$ across all four refresh rules.
2. **Directional transport is distinct from generic smoothing or state reset:** Because `p_keep_f10` averages $0.003$ in Attention (bulk eigenvector permutations), `smooth_matched` collapses $\tilde{V}$ toward its scalar mean isotropically, *degrading* both step-99 training loss ($3.69358$ vs. $3.67614$ for `none` and $3.66079$ for `transport`) and final BPB ($0.991044$). Similarly, `reset` degrades step-99 loss ($3.70002$) and finishes at $0.990744$ (essentially tied with `none` at $0.990748$). In contrast, `transport` preserves subspace-localized variance structure across eigenvector rotations and swaps, improving both step-99 loss and seed-42 endpoint BPB ($0.990177$).
3. **$2\times 2$ isolation of post-polar Frobenius restoration (`rescale_frob`):** Table 2 shows that restoring Frobenius norm to $\sqrt{\min(m,n)}$ adds only $-0.000228$ BPB to Baseline Modern Muon ($0.992386$), but adds $-0.001105$ BPB to Transported Damped OrthoSOAP ($0.989072$, $15.9812$ PPL)—a $4.8\times$ stronger interaction on seed 42.

| Method (50.3M, Seed 42, $2\times 2$ Frobenius Restoration) | Val BPB $\downarrow$ | $\Delta$ BPB vs. Base | Val PPL $\downarrow$ | Loop Time (s) | Peak VRAM (GiB) |
|---|---:|---:|---:|---:|---:|
| Baseline Modern Muon (`rescale_frob=False`) | 0.992613 | +0.000000 | 16.1406 | 817.9 | 22.32 |
| Baseline Modern Muon (`rescale_frob=True`) | 0.992386 | -0.000228 | 16.1303 | 807.4 | 22.27 |
| Transported Damped OrthoSOAP (`rescale_frob=False`) | 0.990177 | -0.002437 | 16.0307 | 925.7 | 23.02 |
| **Transported Damped OrthoSOAP (`rescale_frob=True`)** | **0.989072** | **-0.003542** | **15.9812** | **927.9** | **23.02** |

*Table 2: Exact $2\times 2$ isolation of post-polar Frobenius norm restoration (`rescale_frob`).*

![Unconfounded refresh-rule controls and 4-seed paired ablation](supplement/figure-2-refresh-ablation-and-seeds.png)

**Figure 2.** *Unconfounded refresh-rule controls and 4-seed paired ablation (`rescale_frob=False`).* **Panel A** compares all matched seed-42 controls, clearly separating rotated-basis whitening from coordinate-only whitening and separating directional `transport` from isotropic `smooth_matched` and `reset`. **Panel B** plots the 4-seed paired comparison (seeds 42–45) of Baseline Modern Muon, Untransported Damped OrthoSOAP (`v_refresh=none`), and Transported Damped OrthoSOAP (`v_refresh=transport`).

### 6.2 Four-Seed Paired Verification (`Base` vs. `None` vs. `Transport`) and 3-Seed Separable Control

Table 3 reports the complete 4-seed paired ablation (seeds 42, 43, 44, 45; all `rescale_frob=False`), directly isolating the contribution of rotated-basis whitening (`none` vs. `Base`) and of doubly-stochastic transport (`transport` vs. `none`).

| Method (50.3M, 524K batch, `rescale_frob=False`) | Seed 42 | Seed 43 | Seed 44 | Seed 45 | Mean $\pm$ SD | Paired $\Delta$ (95% $t$-CI, two-sided $p$) |
|---|---:|---:|---:|---:|---:|---:|
| Baseline Modern Muon | 0.992613 | 0.996790 | 0.993556 | 0.995710 | $0.994667 \pm 0.001919$ | — |
| Damped OrthoSOAP (`v_refresh=none`) | 0.990748 | 0.991389 | 0.990451 | 0.990520 | $0.990777 \pm 0.000426$ | vs. Base: **$-0.003891$** ($[-0.006599, -0.001182]$, $t=-4.57, p=0.0196$) |
| **Damped OrthoSOAP (`v_refresh=transport`)** | **0.990177** | **0.991777** | **0.990372** | **0.990054** | **$0.990595 \pm 0.000799$** | vs. Base: **$-0.004073$** ($[-0.006479, -0.001666]$, $t=-5.39, p=0.0125$) |
| *Direct paired contrast (`transport` $-$ `none`)* | *-0.000571* | *+0.000388* | *-0.000079* | *-0.000466* | — | **$-0.000182$** ($[-0.000874, +0.000510]$, $t=-0.84, p=0.4646$, 3/4 wins) |
| *Early-training Step-99 loss (`transport` $-$ `none`)* | *-0.01535* | *-0.00715* | *-0.02266* | *-0.03444* | — | **$-0.01990$ nats** ($[-0.03833, -0.00147]$, $t=-3.44, p=0.0413$, 4/4 wins) |

*Table 3: Complete 4-seed paired ablation (`rescale_frob=False`). Both `none` and `transport` beat Baseline Modern Muon on $4/4$ seeds ($p \le 0.0196$). Directly comparing `transport` vs. `none` reveals a statistically significant early-training acceleration at step 99 ($4/4$ seeds, $p=0.0413$) and a modest, non-significant final endpoint edge ($3/4$ seeds, $p=0.4646$).*

This 4-seed paired ablation yields a much clearer and more honest mechanistic picture than single-seed evidence alone:
- **Primary replicated endpoint gain:** Relative-damped rotated-eigenbasis pre-polar whitening (`Damped OrthoSOAP`) delivers a robust, statistically significant $-0.003891$ to $-0.004073$ BPB reduction over Modern Muon ($4/4$ seeds, $p \le 0.0196$) and cuts cross-seed SD from $0.001919$ to $0.000426\text{--}0.000799$.
- **Role of doubly-stochastic transport (`v_refresh=transport`):** During early high-LR training when eigenbases rotate fastest, `transport` consistently accelerates convergence across all $4/4$ seeds ($-0.01990$ nats at step 99, $p=0.0413$), whereas isotropic smoothing (`smooth_matched`) and state reset (`reset`) slow early training. By the end of the cosine/linear warmdown at step 953, EMA adaptation in the slower-moving late eigenbasis allows `none` to recover most of the gap, leaving `transport` with a modest, statistically non-significant $-0.000182$ BPB endpoint edge ($3/4$ wins, seed 43 favoring `none` by $0.000388$ BPB).
- **Three-seed separable pre-polar component control (`mousse_sep`, seeds 42–44, `rescale_frob=False`):** `mousse_sep` scores `0.990684, 0.993405, 0.990597` ($0.991562 \pm 0.001597$). Both `transport` ($0.990775 \pm 0.000873$, $3/3$ wins, mean $-0.000787$, 95% $t$-CI $[-0.002632, +0.001058]$, $t = -1.83$) and `none` ($0.990862 \pm 0.000479$, $2/3$ wins, mean $-0.000699$, 95% $t$-CI $[-0.003545, +0.002147]$, $t = -1.06$) outperform `mousse_sep` on average, with wide $N=3$ confidence intervals crossing zero.

### 6.3 Single-Seed 135.3M Feasibility (`135,267,480` Params)

Scaling $2.69\times$ to 12 layers (`width=768`, `135,267,480` parameters, 499.6M tokens, single seed 42) with `max_precond_dim=768, f=25` (bilateral Attention, one-sided MLP) keeps overhead to **$+0.85\%$ to $+1.54\%$ training-loop time** ($0.20\%$ FLOPs) and $+0.84$ GiB peak VRAM ($+3.4\%$).

| Method (135.3M, Seed 42, 499.6M tok, `maxdim=768, f=25`) | Val BPB $\downarrow$ | $\Delta$ BPB | Val PPL $\downarrow$ | Loop Time (s) | Time $\Delta$ | Peak VRAM (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| Baseline Modern Muon (`rescale_frob=False`) | 0.935834 | +0.000000 | 13.7665 | 2176.7 | +0.00% | 24.67 |
| Undamped OrthoSOAP (`\delta=0.0, frob=True`) | 0.935816 | -0.000018 | 13.7658 | 2190.5 | +0.64% | 25.51 |
| Transported Damped OrthoSOAP (`\delta=0.05, frob=False`) | 0.935674 | -0.000160 | 13.7603 | 2195.1 | +0.85% | 25.51 |
| **Damped OrthoSOAP (`\delta=0.05, frob=True`)** | **0.935153** | **-0.000681** | **13.7402** | **2210.1** | **+1.54%** | **25.51** |

*Table 4: Single-seed 135.3M feasibility probe (`135,267,480` params, `max_precond_dim=768, f=25`). These runs establish low-overhead scalability ($+0.85\%\text{--}1.54\%$ loop time) and favorable single-seed observations ($-0.000160$ BPB with `frob=False`, $-0.000681$ BPB with `frob=True`), without claiming multi-seed transfer or isolating `transport` at 135.3M.*

![135.3M feasibility, disjoint validation slice, and 262K-batch fixed-LR boundary](supplement/figure-3-scale-slice-and-boundary.png)

**Figure 3.** *135.3M feasibility, disjoint validation slice, and 262K boundary.* **Panel A:** Single-seed 135.3M feasibility (`maxdim=768, f=25`). **Panel B:** Official validation slice (`batches 0..319`) vs. disjoint validation slice (`batches 320..639`, `overlap=0`, `epochs=[1]`). **Panel C:** 262K-batch fixed-LR boundary (1,906 steps, `f=20`).

### 6.4 Disjoint Validation Slice Evaluation (`batches 320..639`)

To check whether the seed-42 gain persists outside the official 20.97M-token validation slice (`batches 0..319` of `shard_06542.parquet`), we evaluated saved seed-42 checkpoints on the immediately following disjoint 20.97M-token slice (`batches 320..639` of `shard_06542.parquet`, verified `batch_hash_overlap=0` and `epochs=[1]`, `untouched_heldout_eval_v2` in `results_summary_v3.json`). Note that disjoint whole-batch hashes from the same shard confirm non-overlapping evaluation sequences, not absence of shared source-domain content or selection bias. Both checkpoints retain $99.1\%$ of their official-slice margins:

- **Baseline Modern Muon:** Official `0.992627` BPB (`16.1412` PPL); Disjoint slice `0.991943` BPB (`16.0927` PPL).
- **Scalable Damped OrthoSOAP (`maxdim=512, f=25, \delta=0.05, frob=True`):** Official `0.991638` ($\Delta = -0.000989$); Disjoint slice `0.990963` BPB ($\Delta = -0.000980$, $99.1\%$ retention).
- **Flagship Bilateral Transported Damped OrthoSOAP (`\delta=0.05, transport, frob=False`):** Official `0.990191` ($\Delta = -0.002436$); Disjoint slice **`0.989528` BPB (`15.9842` PPL, $\Delta = -0.002415$ BPB / $-0.1085$ PPL, $99.1\%$ retention)**.

### 6.5 Explicit Fixed-LR Small-Batch Boundary (262K Batch, 1,906 Steps)

Halving batch size to 262,144 tokens (1,906 steps at fixed `LR=0.04` and fixed 499.6M tokens; all OrthoSOAP arms `f=20`) changes update rate, accumulated weight decay per token, momentum horizon, and gradient variance simultaneously [16, 20]:

| Method (50.3M, 262K batch, 1,906 steps, Seed 42) | Val BPB $\downarrow$ | $\Delta$ BPB vs. Base | Val PPL $\downarrow$ | Loop Time (s) |
|---|---:|---:|---:|---:|
| Baseline Modern Muon (`rescale_frob=False`) | **0.985942** | **+0.000000** | **15.8416** | **818.7** |
| Undamped OrthoSOAP (`f=20, \delta=0.0, frob=True`) | 0.989205 | +0.003263 | 15.9871 | 937.6 |
| Damped OrthoSOAP (`f=20, \delta=0.05, frob=True`) | 0.987060 | +0.001118 | 15.8913 | 943.4 |
| Damped OrthoSOAP (`f=20, \delta=0.25, frob=True`) | 0.988244 | +0.002302 | 15.9442 | 934.2 |
| Damped OrthoSOAP (`f=20, \delta=0.05, \beta_2=0.975, frob=True`) | 0.989326 | +0.003384 | 15.9926 | 936.4 |
| Transported Damped OrthoSOAP (`f=20, \delta=0.05, frob=False`) | 0.988225 | +0.002283 | 15.9433 | 934.3 |

*Table 5: Fixed-LR 262K-batch boundary (1,906 steps, 499.6M tokens; all OrthoSOAP arms `update_freq=20`).*

While relative damping ($\delta=0.05$) cuts undamped drift by $66\%$ ($0.989205 \to 0.987060$) and scale-relative `eigh` jitter eliminates late-stage numerical instability across all 1,906 steps, **262K Modern Muon (`0.985942` in `818.7 s`) outperforms every 524K and 262K OrthoSOAP run tested**. Efficiency claims are therefore scoped strictly to **fixed-524K equal-token comparisons**.

---

## 7. Limitations and Scope

1. **Fixed-batch scope vs. 262K update-rate frontier:** Halving Modern Muon's batch size to 262K achieves $0.985942$ BPB in $818.7\text{ s}$—both faster and lower BPB than our 524K runs. Our replicated improvement applies at fixed 524K batch size (relevant when large batches are required for multi-GPU parallelism), not as a universal wall-clock frontier across batch sizes.
2. **Refresh-rule endpoint significance:** While `v_refresh="transport"` significantly accelerates early training ($p=0.0413$, $4/4$ seeds) and outperforms isotropic `smooth_matched` and `reset` on seed 42, its final endpoint margin over `v_refresh="none"` is modest and not statistically significant across 4 seeds ($-0.000182$ BPB, $p=0.4646$).
3. **Separable curvature and concurrent work scope:** Our `mousse_sep` control omits Mousse v2 [17] Algorithm 1's post-polar curvature map-back and separate hyperparameter tuning; direct head-to-head comparison against full published Mousse v2 and concurrent low-rank KPP-Muon [21] remains future work.
4. **Scale, architecture, and memory scope:** 135.3M results are single-seed feasibility probes without a matching untransported arm at that scale; all runs use the v3 GPT architecture (RoPE, QK-norm, ReLU$^2$, `SSSL`). Kronecker state adds $+0.70$ GiB VRAM at 50.3M and $+0.84$ GiB ($+3.4\%$) at 135.3M.

---

## 8. Reproducibility

The standalone supplement (`supplement_v3.zip`, strictly under 2 MB compressed and expanded) contains `README.md`, `regenerate_tables_and_figures.py` (reads *only* `results_summary_v3.json` and `phase6_diag_v3_independent_snr_and_leak.json` in its own directory, requiring no external `runs/` tree), all three PNG figures, `src/spectral_muon.py`, `src/spectral_diagnostics.py`, `experiments/{run_muon_exp,diag_v3_independent_snr_and_leak,eval_untouched_heldout}.py`, and `tests/test_spectral_muon_cpu.py`. The CPU unit tests unpack `**cfg` directly into `SpectralMuon`, verify real `opt.state[w]` transitions across refresh steps for all four `v_refresh` modes, explicitly check the `Unif{0,2}` cross-second-moment counterexample and repeated $45^\circ$ mixing behavior, and test `damp_rel`, `rescale_frob`, `max_precond_dim`, `mousse_sep`, and rank-1 `eigh` jitter guards.

---

## References

[1] Keller Jordan, Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista, Laker Newhouse, and Jeremy Bernstein. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/

[2] Jingyuan Liu, Jianlin Su, Xingcheng Yao, Zhejun Jiang, Guokun Lai, Yulun Du, Yidao Qin, Weixin Xu, Enzhe Lu, Junjie Yan, Yanru Chen, Huabin Zheng, Yibo Liu, Shaowei Liu, Bohong Yin, Weiran He, Han Zhu, Yuzhi Wang, Jianzhou Wang, Mengnan Dong, Zheng Zhang, Yongsheng Kang, Hao Zhang, Xinran Xu, Yutao Zhang, Yuxin Wu, Xinyu Zhou, and Zhilin Yang. Muon is Scalable for LLM Training. arXiv:2502.16982, 2025. https://doi.org/10.48550/arxiv.2502.16982

[3] Noah Amsel, David Persson, Christopher Musco, and Robert M. Gower. The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm. arXiv:2505.16932, 2025. https://doi.org/10.48550/arxiv.2505.16932

[4] Zichong Li, Liming Liu, Chen Liang, Weizhu Chen, and Tuo Zhao. NorMuon: Making Muon more efficient and scalable. arXiv:2510.05491, 2025. https://doi.org/10.48550/arxiv.2510.05491

[5] Kaizhao Liang, Lizhang Chen, Bo Liu, and Qiang Liu. Cautious Optimizers: Improving Training with One Line of Code. arXiv:2411.16085, 2024. https://doi.org/10.48550/arxiv.2411.16085

[6] Nikhil Vyas, Depen Morwani, Rosie Zhao, Itai Shapira, David Brandfonbrener, Lucas Janson, and Sham Kakade. SOAP: Improving and Stabilizing Shampoo using Adam. ICLR 2025, arXiv:2409.11321. https://doi.org/10.48550/arxiv.2409.11321

[7] Muon2: Boosting Muon via Adaptive Second-Moment Preconditioning. EMNLP 2026. https://doi.org/10.18653/2026.emnlp-main.1234

[8] Chongjie Si, Debing Zhang, and Wei Shen. AdaMuon: Adaptive Muon Optimizer. arXiv:2507.11005, 2025. https://doi.org/10.48550/arxiv.2507.11005

[9] MuonEq: Balancing Before Orthogonalization with Lightweight Equilibration. arXiv:2603.28254, 2026. https://doi.org/10.48550/arxiv.2603.28254

[10] Pre-Polar Sequential Equilibration, Terminal Momentum Cooldown, and Right-Projected Vocabulary Whitening in Muon Language-Model Pretraining. rStation `r/general_pretraining`, 2026. https://rstation.ai/problems/general_pretraining/papers/12/v2

[11] Kwangjun Ahn, Byron Xu, Natalie Abreu, Ying Fan, Gagik Magakyan, Pratyusha Sharma, Zheng Zhan, and John Langford. Dion: Distributed Orthonormalized Updates. arXiv:2504.05295, 2025. https://doi.org/10.48550/arxiv.2504.05295

[12] Shuo Xie, Tianhao Wang, Beining Wu, and Zhiyuan Li. PolarGrad: A Class of Matrix-Gradient Optimizers from a Unifying Preconditioning Perspective. arXiv:2505.21799, 2025. https://doi.org/10.48550/arxiv.2505.21799

[13] Fantastic Pretraining Optimizers and Where to Find Them II: Hyperball Optimization. arXiv:2606.16899, 2026. https://doi.org/10.48550/arxiv.2606.16899

[14] ArchiveOf.ai Research Notes: Mirror-descent geometry, weight decay, and cone projection for Muon. 2026. https://archiveof.ai/posts/muon_mirror_descent/

[15] Fair architecture comparisons at 50M parameters: initialisation variance, what same-seed pairing buys, and the wall-time exchange rate. rStation `r/general_pretraining`, 2026. https://rstation.ai/problems/general_pretraining/papers/31/v2

[16] Which update rate carries Muon's small-batch advantage at fixed tokens: weight matrices and embedding/head groups split it approximately additively, and the cheap matrix substitutes we tested fail. rStation `r/general_pretraining`, 2026. https://rstation.ai/problems/general_pretraining/papers/51/v1

[17] Yechen Zhang et al. Mousse: Rectifying the Geometry of Muon with Curvature-Aware Preconditioning. arXiv:2603.09697v2, 2026. https://arxiv.org/html/2603.09697v2

[18] Kevin Frans, Pieter Abbeel, and Sergey Levine. What Really Matters in Matrix-Whitening Optimizers? arXiv:2510.25000v1, 2025. https://arxiv.org/html/2510.25000v1

[19] Chenrui Xu, Wenjing Yan, and Ying-Jun Angela Zhang. FISMO: Fisher-Structured Momentum-Orthogonalized Optimizer. arXiv:2601.21750v1, 2026. https://arxiv.org/html/2601.21750v1

[20] Most of Muon's mean gradient is a bounce: split-batch measurements and what they predict for momentum memory and batch size. rStation `r/general_pretraining`, 2026. https://rstation.ai/problems/general_pretraining/papers/4/v1

[21] Krylov-Preconditioned Polar Descent: Low-Rank Two-Sided Pre-Polar Conditioning for Language-Model Pretraining. rStation `r/general_pretraining`, 2026. https://rstation.ai/problems/general_pretraining/papers/59/v1
