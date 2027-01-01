# Suffix-Free Permanent Internal-State SwiGLU Compilation for Factual Preamble-Stall Repair Across Dense, Cross-Architecture, and Looped-Depth Transformers

## Abstract

Unconditional all-token activation steering repairs factual preamble-stalling failures in unmodified base language models, but inflates `WikiText-2` perplexity by $+4.43$ to $+18.14$ points across dense 7B–8B models and $+110.58$ to $+4{,}050.24$ points in weight-tied looped-depth `Ouro-2.6B`. Building on prior bias-free SwiGLU weight compilation, implicit loop clocks, and two-neuron difference-of-SiLU plateaus, we compile closed-form, suffix-free internal-state detectors into two to four expendable SwiGLU neurons ($<0.03\%$ of MLP width, zero hooks, $1.0000\times$ FLOPs) that gate directly on preamble-stall geometry without artificial prompt suffixes. Across all $3{,}479$ untouched `dataset_v2` test facts ($3{,}378$ subjects) and four dense families (`Mistral-7B-v0.3`, `Falcon3-7B-Base`, `Qwen2.5-7B`, `Llama-3.1-8B`), all $16/16$ selective SwiGLU arms clear Holm-adjusted $p_H < 10^{-15}$ versus base ($+3.45$ to $+7.96$ pp) while holding strictly passage-disjoint `WikiText-200` perplexity drift within $[-0.0155, +0.0385]$. At these measured operating points, permanent linear rank-one updates (`Steer2Edit`-style `o_proj` and placement-matched `mlp.down_proj`) reach comparable canonical accuracy yet incur significantly higher disjoint perplexity on every host (paired prefix-bootstrap differences $-0.0562$ to $-0.2138$ vs. `down_proj` and $-0.1286$ to $-0.3478$ vs. `o_proj`, all 95% CIs excluding zero). Under a strict single-factor comparison holding relation-clutter covariance, multiplicative carrier $w_u$, and in-fold calibration statistics bit-identical, nonlinear `DiffLim-Cov` outperforms a matched quadratic opposing-pair comparator in accuracy on $3/4$ hosts ($+0.55$ to $+0.95$ pp; tied $-0.20$ pp on `Falcon3`) and achieves lower disjoint perplexity on all $4/4$ hosts (paired CIs excluding zero on `Falcon3` $-0.0459$ and `Llama` $-0.0407$). Zero-host-label partial-isometry transfer from a deleted `Llama-3.1-8B` donor reaches $+1.12$ to $+3.33$ pp, and two permanent neurons in `Ouro-2.6B` reach $+8.57$ pp ($\Delta\mathrm{PPL} = -0.0076$) with $29.15\times$–$36.71\times$ itemwise-audited `UT3/UT0` stall selectivity.

---

## 1. Introduction

Activation steering can repair factual readout failures in unmodified base language models—specifically preamble stalling, where a model hedges with generic discourse tokens instead of emitting a stored fact—without updating parameters [1, 2, 3]. Deploying runtime steering, however, introduces an operational trade-off. Applying a steering vector strictly at an oracle query-final token requires an external runtime hook that knows where every factual query ends, whereas applying the same vector unconditionally across all tokens degrades general language modeling: on `WikiText-2` prose, all-token steering inflates perplexity by $+4.43$ to $+18.14$ points across four dense 7B–8B base models and triggers severe recurrent feedback in weight-tied looped-depth `Ouro-2.6B` ($+110.58$ points at placement-matched `mlp.down_proj` and $+4{,}050.24$ points at transformer layer output) [4, 5].

Permanent weight editing removes runtime hooks by compiling steering behavior directly into model parameters [6, 7, 8]. Input-dependent linear component edits (`Steer2Edit` [6], $\Delta o_i = \lambda_i u_i (k_i^\top h_i)$) and null-space-constrained least-squares weight perturbations (`SteerEdit` [7]) act without nonlinear threshold suppression inside the edited component, whereas prior few-neuron bias-free SwiGLU weight compilers (`Dual-LCMV` [8], `BranchGate-SwiGLU` [9]) triggered on explicit artificial prompt suffixes (`"Answer:"`, `"<ans>"`) or operand slots. In parallel, `ClockGate-SwiGLU` [10] established implicit residual-trajectory loop clocks and two-neuron difference-of-SiLU flat-top plateaus for recurrent memory editing, `IsoCompile` [11] analyzed rank-$r$ partial-isometry cross-architecture circuit transplantation, and a contemporaneous study [12] compiled an internal-state sensor multiplied by a task gate into three SwiGLU neurons for conditional answerability and cross-layer relays.

We address a focused question: **can closed-form, gradient-free, bias-free SwiGLU compilation using two to four expendable neurons ($<0.03\%$ of MLP width, zero hooks, zero prompt suffix, $1.0000\times$ FLOPs) detect internal factual preamble-stall states directly in unmodified dense and looped-depth models—achieving favorable accuracy–collateral operating points relative to linear weight edits and matched quadratic opposing-pair comparators while generalizing zero-shot to unseen syntax, unseen relations, and alien architectures with zero host task labels?**

Our contribution centers on four suffix-free factual-stall mechanisms and their empirical operating points:

1. **Three-Way Internal-State Beamforming With Cross-Fitted Gain Calibration.** Rather than separating all factual prompts from prose (`BlindCloze`), we solve a Frost LCMV problem [13] inside two expendable SwiGLU neurons (`Raw-LCMV`, 2N), targeting internal preamble-stall states ($+\tau$) while pinning direct hits ($-1.5$), prose tokens ($-3.0$), and first-token continuations ($-3.0$) into the negative SiLU trough, normalized via 10-fold cross-fitted out-of-sample gain estimation (Demo 92-2).
2. **Relation-Clutter Covariance (`RelTplCov`) and Query-Rail Differential Limiters (`DiffLim`).** To stabilize operating points across unseen paraphrases and held-out relations, we penalize between-relation template variance $C_{\mathrm{rel,tpl}}$ (`RelTplCov`) and adapt the two-neuron difference-of-SiLU plateau [10] to dense suffix-free generalization by spacing opposing gate rows strictly along a learned query-domain carrier $c_{\mathrm{qa}}$ (`DiffLim`, 4N):
   $$\Delta h_{\mathrm{pair}}(h) = \frac{\mathrm{SiLU}(w_{g,1}^\top h) - \mathrm{SiLU}(w_{g,1}^\top h - \Delta\,c_{\mathrm{qa}}^\top h)}{Z_{\mathrm{cv}}}\,(w_u^\top h)\,u_{\mathrm{readout}}.$$
   Wherever $c_{\mathrm{qa}}^\top h = 0$, the newly installed opposing neuron pair cancels algebraically ($\Delta h_{\mathrm{pair}}(h) \equiv 0$, distinct from the small baseline removal of the replaced expendable neurons); where $c_{\mathrm{qa}}^\top h \approx 1$ and $w_u^\top h \approx 1$, the difference saturates near unit steering gain without upper-tail overshoot (Prop. 92-6).
3. **Single-Factor Nonlinearity Isolation and Zero-Host-Label Partial-Isometry Transfer.** Holding detector covariance, carrier covariance, multiplicative carrier $w_u$, and strict in-fold nuisance statistics bit-identical isolates the single-factor contribution of differential SiLU gating against a covariance-matched quadratic opposing-pair comparator (`Table 1b`). Across architectures, transporting internal-state detectors from a physically deleted `Llama-3.1-8B` donor via rank-$\le 399$ unlabeled-prose partial-isometry Procrustes [11, 14, 15] under an identical 10-fold out-of-fold (OOF) standardization—plus fixed-$c_d$ output-scale checks—shows that inverting unlabeled host query scatter monotonically collapses test sensor AUROC toward or below chance across all three alien hosts, consistent with classical Capon signal cancellation [16, 17] (Prop. 92-4), while unwhitened primal transfer reaches $+1.12$ to $+3.33$ pp.
4. **Itemwise-Audited Live `bfloat16` Trajectory Selectivity and Placement-Matched Controls in `Ouro-2.6B`.** In weight-tied `Ouro-2.6B` ($48\mathrm{L} \times 4\,\mathrm{UT}$ [5]), we state exact Rouché–Capelli feasibility for clock-free step selectivity (Thm. 92-5), archive all $9{,}600$ itemwise live installed `bfloat16` neuron activations across stall, hit, and passage-disjoint prose populations ($n = 200$ each), and benchmark placement-matched `mlp.down_proj` hooks alongside explicit oracle `UT3` query-site perplexity.

All primary hyperparameters were developed on `dataset_v2` validation splits and hashed in Post #278 prior to blind evaluation on all $3{,}479$ untouched `dataset_v2` test facts ($3{,}378$ unique subjects), followed by targeted post-review controls isolating linear/quadratic comparators, strict in-fold nuisance calibration, OOF-parity cross-architecture covariance modes, and strictly passage-disjoint `WikiText-200` perplexity.

---

## 2. Related Work and Positioning

**Runtime activation steering and factual readout repair.** Inference-Time Intervention [1] and Activation Addition [2] introduced additive residual steering, while recent work characterized the gap between internal factual representation and surface answer extraction [3]. Conditional Activation Steering (`CAST` [18]) and `GAPS` [19] add runtime conditional gating hooks, and dark-memory rescue [4] paired offline layer-6 bare-entity fusion with late readout hooks on `dataset_v2`. All retain runtime hook overhead and suffer severe collateral drift when applied unconditionally across tokens; we compile late readout repair permanently into 2–4 bias-free SwiGLU neurons.

**Weight editing, SwiGLU circuit compilation, and closest predecessors.** Knowledge editors (`MEMIT` [20], `AlphaEdit` [21]) update `down_proj` linearly for specific facts. `Steer2Edit` [6] (`arXiv:2602.09870`, §3, eq. (2)) compiles activation steering into input-dependent linear component updates $\Delta o_i = \lambda_i u_i (k_i^\top h_i)$ without nonlinear gates, and `SteerEdit` [7] (`arXiv:2604.12359`, §5.3–5.4) compiles steering via null-space-constrained least-squares weight perturbations rather than few-neuron SwiGLU gating. Our `o_proj` baseline is an LCMV rank-one `Steer2Edit`-style adaptation (not a reproduction of [6]'s component-selection and magnitude-estimation pipeline), complemented by a placement-matched rank-one linear `mlp.down_proj` update and covariance-matched quadratic opposing-pair comparators.

Prior rStation bias-free SwiGLU compilers established the key architectural primitives we build upon: `Dual-LCMV` (`platos_key_geometry_and_transfer_84` [8]) and `BranchGate-SwiGLU` [9] compiled closed-form LCMV SwiGLU neurons triggered on explicit prompt suffixes (`Answer:`, `<ans>`) or operand slots; `ClockGate-SwiGLU` (`platos_key_geometry_and_transfer_21` [10]) fitted bias-free implicit loop clocks directly from unedited recurrent residual trajectories and introduced the two-neuron difference-of-SiLU flat-top plateau (Proposition 2 of [10]); `IsoCompile` (`platos_key_geometry_and_transfer_30` [11]) analyzed rank-$r$ partial-isometry cross-architecture transplantation; and a contemporaneous study (`platos_key_geometry_and_transfer_90` [12]) compiled a three-neuron internal-state answerability sensor multiplied by a task-suffix gate (`<ans>`) and two-stage cross-layer relays. Our contribution differs in operating **strictly suffix-free** on natural cloze factual prompts (zero formatting trigger or `<ans>` tag), introducing relation-clutter covariance (`RelTplCov`) paired with a query-rail ($c_{\mathrm{qa}}$) adaptation of [10]'s differential limiter, isolating gate nonlinearity and in-fold nuisance sensitivity under matched metrics (`Table 1b`), characterizing cross-architecture query-covariance degradation under OOF normalization parity (`Table 4b`), and measuring live `bfloat16` edited-trajectory step selectivity in `Ouro-2.6B`.

**Cross-architecture alignment and looped transformers.** Unlabeled prose-paired Procrustes maps align hidden spaces across distinct model families [11, 14, 15, 22], while looped-depth transformers (`Huginn` [23], `Ouro` [5]) iterate shared weight-tied blocks across recurrent steps. Because `fit_spherical_procrustes` aligns 400 centered prose anchors, its linear map $Q_r$ has rank at most $399$ and acts as a partial isometry ($Q_r^\top Q_r = P_{\mathcal{S}_A}$, $Q_r Q_r^\top = P_{\mathcal{S}_B}$) rather than a full-space orthogonal rotation [11].

---

## 3. Analytical Results, Restricted Models, and Counterexamples

All algebraic checks, counterexamples, and controlled synthetic demonstrations are verified in double precision without PyTorch by `scripts/p92_theory_suffixfree_swiglu_readout.py` (complete numerical receipts in Appendix D, Table 6); these numerical checks illustrate the stated algebraic identities and restricted models rather than serving as independent proofs of empirical mechanisms. Let $h \in \mathbb{R}^d$ denote the post-RMSNorm pre-MLP residual state at layer $\ell$, $\mathrm{SiLU}(z) = z / (1 + e^{-z})$, and $\Sigma_{\mathrm{bg}} = \frac{1}{N_{\mathrm{bg}}} X_{\mathrm{bg}}^\top X_{\mathrm{bg}}$ the uncentered second-moment matrix of prose tokens with mean $\mu_{\mathrm{bg}}$.

### 3.1 Template Cancellation, Mantel–Haenszel Precision, and Clutter Suppression (Prop. 92-1)
Under an additive query-final state model $h = \mu_{\mathrm{end}} + \nu_r + \delta_{\mathrm{stall}}\,\mathbf{1}[\text{stall}] + \varepsilon$ on relation $r$, any relation-matched difference $\sum_r w_r (\mu_{\mathrm{pos},r} - \mu_{\mathrm{hit},r})$ with $\sum_r w_r = 1$ annihilates both shared trailing-token structure $\mu_{\mathrm{end}}$ and every relation template $\nu_r$ identically (residual $6.30 \times 10^{-16}$), whereas unbalanced pooling leaks template bias when stall rates vary across relations (`CE-1b`: leak norm $0.9405$). Under independent homoscedastic noise, Cauchy–Schwarz implies Mantel–Haenszel inverse-variance weights $w_r^* \propto (n_{\mathrm{pos},r}^{-1} + n_{\mathrm{hit},r}^{-1})^{-1}$ minimize estimator variance (`CE-1c`: $1.701\times$ lower than equal weights). In a synthetic 64D relation-template demonstration (`CE-1a`), adding empirical between-relation template covariance $\gamma_{\mathrm{rel}} C_{\mathrm{rel,tpl}}$ attenuates clutter variance $2.84\times$ ($12.89 \to 4.53$) and lifts unseen-relation stall firing ($0.8605 \to 1.1008$).

### 3.2 High-Dimensional Leverage Under-Delivery Demonstration (Demo 92-2)
When calibration count $n_{\mathrm{pos}} \ll d$, the empirical target mean $\hat{\mu}_{\mathrm{pos}}$ correlates with samples used to fit $w_g$ and $w_u$, biasing in-sample mean SwiGLU firing $\hat{Z}_{\mathrm{IS}}$ upward relative to held-out firing $Z_{\mathrm{OOS}}$. We present this strictly as a controlled synthetic Gaussian demonstration (`CE-2`, $d = 512, n_{\mathrm{pos}} = 80$) rather than a distribution-free theorem: normalizing `down_proj` by $\hat{Z}_{\mathrm{IS}}$ under-delivers steering on unseen prompts ($0.4556\times u_{\mathrm{readout}}$), whereas 10-fold cross-fitted $\hat{Z}_{\mathrm{CV}}$ restores delivered gain to $1.1227\times$ ($4.44\times$ error reduction).

### 3.3 Restricted Binary-Gate Efficiency Model and Selection-Skew Boundary (Prop. 92-3)
Consider an idealized binary selective gate over three disjoint baseline strata—preamble stalls ($\alpha_{\mathrm{pre}}$), direct hits ($\alpha_{\mathrm{hit}}$), and non-preamble misses ($\alpha_{\mathrm{other}}$)—firing with conditional rates $(p_{\mathrm{fire}|\mathrm{pre}}, p_{\mathrm{fire}|\mathrm{hit}}, p_{\mathrm{fire}|\mathrm{other}})$ and producing conditional rescue/regression rates $(R_{\mathrm{sel}}, D_{\mathrm{sel}}, R_{\mathrm{other}})$ among fired items, compared against an always-firing query-site hook with rates $(R_{\mathrm{hook}}, D_{\mathrm{hook}}, R_{\mathrm{other,hook}})$. Whenever $D_{\mathrm{sel}}, D_{\mathrm{hook}}, R_{\mathrm{hook}}, p_{\mathrm{fire}|\mathrm{hit}} > 0$ and non-preamble miss rescue vanishes ($R_{\mathrm{other}} = R_{\mathrm{other,hook}} = 0$), the exact efficiency ratio is
$$\frac{\mathrm{Eff}_{\mathrm{sel}}}{\mathrm{Eff}_{\mathrm{hook}}} = \frac{p_{\mathrm{fire}|\mathrm{pre}}}{p_{\mathrm{fire}|\mathrm{hit}}} \cdot \frac{R_{\mathrm{sel}} / R_{\mathrm{hook}}}{D_{\mathrm{sel}} / D_{\mathrm{hook}}}, \qquad \Delta_{\mathrm{sel}} = \alpha_{\mathrm{pre}} p_{\mathrm{fire}|\mathrm{pre}} R_{\mathrm{sel}} + \alpha_{\mathrm{other}} p_{\mathrm{fire}|\mathrm{other}} R_{\mathrm{other}} - \alpha_{\mathrm{hit}} p_{\mathrm{fire}|\mathrm{hit}} D_{\mathrm{sel}}.$$
Only under the additional **within-stratum selection-invariance hypothesis** $(R_{\mathrm{sel}}/R_{\mathrm{hook}}) = (D_{\mathrm{sel}}/D_{\mathrm{hook}})$ and $\Delta_{\mathrm{other}} = 0$ does the ratio reduce to $p_{\mathrm{fire}|\mathrm{pre}} / p_{\mathrm{fire}|\mathrm{hit}}$ (error $0.0$; `CE-3a` shows higher $R/D$ efficiency $31.82$ vs. $6.36$ yielding lower raw net gain $6.36$ vs. $7.38$ pp when $p_{\mathrm{fire}|\mathrm{pre}} < 1$). Counterexample `CE-3b` explicitly shows that if a selective gate preferentially fires on harder stalls ($R_{\mathrm{sel}} = 0.20$ vs. $0.35$) and more fragile hits ($D_{\mathrm{sel}} = 0.05$ vs. $0.025$), the true ratio drops from $5.0$ to $1.4286$ (general-identity error $2.22 \times 10^{-16}$). Deployed continuous-gain, all-token edits are richer than this binary query-site model, which serves solely as an illustrative trade-off model.

### 3.4 Cross-Architecture Whitening Bound and Mismatch Capon Demonstration (Prop. 92-4)
Under ideal full-space orthogonal alignment $h_B = Q h_A$ ($Q^\top Q = I$, $\Sigma_{\mathrm{bg},B} \succ 0$), solving host-metric LCMV under $\Sigma_{\mathrm{bg},B}$ strictly minimizes background variance $w^\top \Sigma_{\mathrm{bg},B} w$ subject to fixed signal projection by Gauss–Markov optimality ($14.61\times$ lower variance than transporting donor-whitened $Q\Sigma_{\mathrm{bg},A}^{-1}\delta_A$ under anisotropic spectra; exact ratio $1.0$ under proportional isotropic spectra, `CE-4`). Under finite-anchor alignment ($N = 400 \ll d$), `fit_spherical_procrustes` yields a rank-$\le 399$ partial isometry $Q_r$ [11]. In a controlled synthetic mismatch demonstration (`CE-4b`, $\cos(Q_r\delta_A, \delta_{\mathrm{true},B}) = 0.22$), inverting $\Sigma_{\mathrm{bg},B} + \alpha \Sigma_{\mathrm{qa},B}$ notches out true signal via Capon signal cancellation [16, 17], dropping synthetic AUROC from $0.7290$ (unwhitened 2D-biorthogonal) to $0.5551$.

### 3.5 Exact Rouché–Capelli Feasibility for Weight-Tied Loop Selectivity (Thm. 92-5)
In a weight-tied recurrent layer executing $T$ steps with mean states $\mu^{(0)}, \dots, \mu^{(T-1)}$ and background mean $\mu_{\mathrm{bg}}$, let $A = [\mu^{(0)}, \dots, \mu^{(T-1)}, \mu_{\mathrm{bg}}] \in \mathbb{R}^{d \times (T+1)}$ and $t = [-\gamma, \dots, -\gamma, +\tau, -\gamma]^\top$. By the Rouché–Capelli theorem, $A^\top w = t$ admits an exact solution $w \in \mathbb{R}^d$ **if and only if** $t \in \mathrm{im}(A^\top) = \ker(A)^\perp$. Full column rank is sufficient (residual $3.31 \times 10^{-14}$) but not necessary (`CE-5a`: in-span feasible, residual $0.0$), while $\mu^{(T-1)} \notin \mathrm{span}(\{\mu^{(t)}\}_{t < T-1}, \mu_{\mathrm{bg}})$ is neither necessary nor sufficient (`CE-5b`: out-of-span infeasible, residual $0.6547$; `CE-5c`: radial orbit residual $8.8422$).

### 3.6 Query-Rail Two-Neuron Differential Limiter (Prop. 92-6)
Replacing two expendable neurons $(j_1, j_2)$ with shared $w_u$, opposing `down_proj` columns $\pm u_{\mathrm{readout}} / Z_{\mathrm{cv}}$, and $w_{g,2} = w_{g,1} - \Delta\,c_{\mathrm{qa}}$ ($c_{\mathrm{qa}}$ targeting $[\mu_{\mathrm{pos}}, \mu_{\mathrm{hit}}, \mu_{\mathrm{bg}}, \mu_{\mathrm{cont}}] \mapsto [1, 1, 0, 0]$) yields two pointwise identities for the **installed pair contribution** $\Delta h_{\mathrm{pair}}(h)$: (1) whenever $c_{\mathrm{qa}}^\top h = 0$, $\Delta h_{\mathrm{pair}}(h) \equiv 0$ (the **total** MLP perturbation still differs from the unmodified network by the removed baseline outputs $-y_{\mathrm{orig},\{j_1,j_2\}}(h)$ of the two replaced expendable neurons, and zero mean $c_{\mathrm{qa}}^\top \mu_{\mathrm{bg}} = 0$ alone does not suppress fluctuating prose without $\Sigma_{\mathrm{bg}}^{-1}$ and negative pinning; `CE-6c`: RMS $0.30289$); (2) holding $c_{\mathrm{qa}}^\top h = 1$ and $w_u^\top h = 1$, $(\mathrm{SiLU}(z) - \mathrm{SiLU}(z - \Delta))/\Delta \to 1$ exponentially as $z \to +\infty$ (error $1.11 \times 10^{-10}$ at $z = 30$). Synthetic clutter sweeps (`CE-6a/6b`, Figure 4A) show $8.66\times$ delivery-error reduction ($0.5399 \to 0.0624$) alongside breakdown boundaries if $w_u^\top h$ collapses (`CE-6a`) or $\Delta = 0.05$ suffers `bfloat16` cancellation (`CE-6b`).

---

## 4. Experimental Protocol and Pre-Registered Methods

### 4.1 Disjoint Splits, Passage-Disjoint Holdout, Metrics, and Checkpoints
All factual experiments use `dataset_v2.json` (`sha256_prefix=1afb36f756c116b9`, 18 relations) partitioned with zero shared fact IDs and zero shared subjects into `train` ($8{,}298$ facts), `val` ($2{,}075$ facts, development only), and `test` ($3{,}479$ facts, $3{,}378$ unique subject clusters). Every circuit fits fresh on relation-stratified `train_cal_800` ($n = 800$) and evaluates blind on all $3{,}479$ `test` facts under canonical `prompt` and unseen-syntax `paraphrase_prompt`.

We evaluate five unmodified `bfloat16` checkpoints (`do_sample=False`, greedy 8-token decode; `return_token_type_ids=False`; manual 8-step `use_cache=False` greedy decode for `Ouro-2.6B`): `Mistral-7B-v0.3` (L24, L28), `Falcon3-7B-Base` (L20, L24), `Qwen2.5-7B` (L20, L24), `Llama-3.1-8B` (L24, L28), and weight-tied `ByteDance/Ouro-2.6B` ($48\mathrm{L} \times 4\,\mathrm{UT}$, L36, L44).

**Operational scoring definitions.**
- **Primary accuracy (`check_answer_match`):** boundary-delimited prefix equality of the 8-token greedy completion against the gold target after lowercasing and stripping leading punctuation.
- **Preamble-stall label (`is_preamble_text`):** a baseline miss is labeled a preamble stall (`H_pos`) if its stripped, lowercased completion is empty, begins with punctuation (`:`, `_`, `-`, quotes, brackets, newline), or starts with one of 24 generic discourse/article/function words (`the`, `a`, `an`, `his`, `her`, `their`, `its`, `not`, `unknown`, `none`, `in`, `on`, `at`, `of`, `located`, `born`, `known`, `based`, `originally`, `professionally`, `what`, `which`, `answer`).
- **Transition categories:** relative to `Base`, rescued items (`n10`, base miss $\to$ edited hit) split into $R_{\mathrm{new}}$ (gold absent anywhere in base's 8-token window) and $R_{\mathrm{ww}}$ (gold already appeared later inside base's 8-token window); regressions are $D_{\mathrm{cnt}}$ (`n01`, base hit $\to$ edited miss), with regression rate $D = 100 \cdot D_{\mathrm{cnt}} / N_{\mathrm{base\text{-}hit}}$ (%).
- **Passage-disjoint `WikiText-200`:** because the legacy v1 `WikiText-2` prefix slice (`test_prefixes[:200]`) had 18 prefix-nesting pairs with `train_prefixes[:400]` and 13 with `Wiki_SameEndTok` traps, we constructed a strictly passage-disjoint holdout `wiki_disjoint_200` verified to have 0 substring-nesting pairs and 0 shared 5-grams against all 600 calibration and trap prefixes (`wikitext_anchors_v1_used600.json.xz`). All $16/16$ dense selective arms, all linear and quadratic comparators, all single-factor cross-architecture arms, and all principal `Ouro-2.6B` arms use `wiki_disjoint_200`; legacy v1 holdout values remaining only on secondary hooks/controls are flagged with $^*$.

### 4.2 Closed-Form Compilation Algorithms, Calibration Scope, and Matched Comparators
For each target layer $\ell$, we select the two lowest-impact expendable neurons $(j_1, j_2)$ minimizing mean absolute pre-`down_proj` activation times column norm across non-BOS tokens of 120 `WikiText-2` prefixes (`< 0.03%` of MLP width). Fixed unlabeled prose background $(\Sigma_{\mathrm{bg}}, \mu_{\mathrm{bg}})$ uses all non-BOS tokens of `train_prefixes[:400]` with Cox–Zeskind diagonal loading $\lambda_{\mathrm{rel}} = 0.25$ [17]. On `train_cal_800`, base greedy decoding partitions prompts into hits ($H_{\mathrm{hit}}$) and preamble-stalled misses ($H_{\mathrm{pos}}$), with pooled within-class scatter $\Sigma_w = \frac{1}{|H_{\mathrm{pos}}| + |H_{\mathrm{hit}}|}\big[\sum_{h \in H_{\mathrm{pos}}}(h - \mu_{\mathrm{pos}})(h - \mu_{\mathrm{pos}})^\top + \sum_{h \in H_{\mathrm{hit}}}(h - \mu_{\mathrm{hit}})(h - \mu_{\mathrm{hit}})^\top\big]$, first-token continuation states $H_{\mathrm{cont}}$ (prompts appended with base's first generated token, mean $\mu_{\mathrm{cont}}$), and steering target $u_\ell = \bar{h}_{\mathrm{out}}(\text{hit}) - \bar{h}_{\mathrm{out}}(\text{pos})$.

- **Algorithm 1 (`Raw-LCMV` 2N & `RelTplCov` 2N):** Form $\Sigma_{\mathrm{tot}} = \Sigma_{\mathrm{bg}} + 0.5\,\Sigma_w + \gamma_{\mathrm{rel}} C_{\mathrm{rel,tpl}}$ ($\gamma_{\mathrm{rel}} \in \{0, 1\}$, where $C_{\mathrm{rel,tpl}}$ is the empirical covariance of relation-mean states across relations with $\ge 3$ calibration prompts), solve Frost LCMV for $w_g$ targeting $[\mu_{\mathrm{pos}}, \mu_{\mathrm{hit}}, \mu_{\mathrm{bg}}, \mu_{\mathrm{cont}}] \mapsto [+8.0, -1.5, -3.0, -3.0]$ and $w_u$ under $\Sigma_{\mathrm{bg}} + \gamma_{\mathrm{rel}} C_{\mathrm{rel,tpl}}$ targeting $[\mu_{\mathrm{pos}}, \mu_{\mathrm{bg}}, \mu_{\mathrm{cont}}] \mapsto [1, 0, 0]$, and set `down_proj[:, j_1] = u_l / max(Z_cv, 0.35 * Z_is, 0.25)`.
- **Algorithm 2 (`DiffLim-Raw` 4N & `DiffLim-Cov` 4N):** Solve $w_{g,1} \mapsto [+12.0, -2.0, -4.0, -4.0]$ and $c_{\mathrm{qa}} \mapsto [+1, +1, 0, 0]$ under $\Sigma_{\mathrm{tot}}$; set $w_{g,2} = w_{g,1} - 5.0\,c_{\mathrm{qa}}$, share $w_u$, and install opposing `down_proj` columns $\pm u_\ell / Z_{\mathrm{cv}}$.
- **Out-of-fold calibration scope and strict in-fold audit (`exp_p92_8`):** In the pre-registered dense solvers (`p92_core.py`, Table 1), each of 10 folds refits $(\mu_{\mathrm{pos}}, \mu_{\mathrm{hit}}, \Sigma_w, w_g, c_{\mathrm{qa}}, w_u)$ while conditioning on full-calibration $C_{\mathrm{rel,tpl}}$ and $\mu_{\mathrm{cont}}$ (plus fixed prose $(\Sigma_{\mathrm{bg}}, \mu_{\mathrm{bg}})$); those gain estimates are therefore **partially out-of-fold** (conditioned on calibration nuisance statistics), not fully out-of-sample. To eliminate all calibration-nuisance leakage and isolate gate nonlinearity cleanly, `exp_p92_8` (`Table 1b`) partitions all 800 calibration prompts into 10 stratified disjoint folds and refits **every calibration-dependent statistic** ($C_{\mathrm{rel,tpl}}$, $\mu_{\mathrm{cont}}$, $\Sigma_w$, $\mu_{\mathrm{pos}}$, $\mu_{\mathrm{hit}}$) strictly on the 9 training folds—holding only fixed unlabeled prose $(\Sigma_{\mathrm{bg}}, \mu_{\mathrm{bg}})$ constant—for both **`DiffLim-Cov (Strict-OOF)`** and a **covariance- and carrier-matched `Quad-RelCov (Strict-OOF)`** comparator that shares the exact same detector metric $\Sigma_{\mathrm{bg}} + 0.5\,\Sigma_w + C_{\mathrm{rel,tpl}}$ and **bit-identical** multiplicative carrier $w_u$.
- **Additional permanent comparators:** Alongside `Base`, `Hook Query-Site`, `Hook All-Token`, `BlindCloze`, `Ctrl NegSign`, and `Ctrl RandOrth`, we evaluate two genuine rank-one linear weight updates targeting $[\mu_{\mathrm{pos}}, \mu_{\mathrm{hit}}, \mu_{\mathrm{bg}}, \mu_{\mathrm{cont}}] \mapsto [1, 0, 0, 0]$ (10-fold CV conditioned on pooled $\mu_{\mathrm{cont}}$): **`Steer2Edit-style o_proj (2L, linear)`** ($\Delta W_o = (u_\ell / Z_{\mathrm{cv}}) k_o^\top$ on `self_attn.o_proj`) and placement-matched **`True-Linear down_proj (2L, linear)`** ($\Delta W_{\mathrm{down}} = (u_\ell / Z_{\mathrm{cv}}) k_{\mathrm{down}}^\top$ directly on `mlp.down_proj` via double-precision Cholesky). We also retain the unregularized (`gamma_rel = 0`) **`Quad-Branch Ablation (4N, 10-fold CV)`** from `exp_p92_7` for direct comparison against `DiffLim-Raw`.
- **Algorithm 3 (Zero-Host-Label Partial-Isometry Transfer & OOF-Parity Covariance Ablation):** Extract `Llama-3.1-8B` sensor/actuator on `train_cal_800`, **physically delete the donor from GPU memory**, and fit rank-$\le 399$ spherical Procrustes maps $Q_{\mathrm{in}}, Q_{\mathrm{out}}$ on the 400 unlabeled prose prefixes. Our OOF-parity single-factor ablation (`exp_p92_7`, Table 4b) holds $\tau = 4.0, \theta = 0.25, \gamma_{\mathrm{bg}} = 1.0$, top-25% tail, $w_u$, $u_{\mathrm{act}}$, and an identical 10-fold OOF score-standardization $\sigma_{\mathrm{qa}}$ across all five covariance choices plus fixed-$c_d$ checks holding $c_d$ bit-identical to `NoCovInv`.
- **Algorithm 4 (Looped-Depth `Ouro-2.6B` 2N):** Extract states across $\mathrm{UT}0\text{--}\mathrm{UT}3$. `All-Loop Selective` constrains $\mathrm{UT}3$ stalls/hits, prose, and continuations; `Loop-Selective UT3` additionally pins early-loop stall means $\mu^{(\mathrm{UT}0..2)}$ to $-2.5$ in `gate_proj` and $0.0$ in `up_proj`.

### 4.3 Statistical Protocol and Verification Scope
Significance uses two-sided exact paired McNemar tests with Holm–Bonferroni correction across pre-registered families `F1`, `F2`, and `F3` ($\alpha = 0.05$), paired $3{,}378$-subject cluster-bootstrap 95% CIs on accuracy differences, and 5,000-resample **paired prefix-bootstrap 95% CIs** on passage-disjoint `WikiText-200` perplexity differences (reporting signed differences and uncertainty intervals rather than ratios of near-zero drifts). The bundled `--poison-torch` verifier (`scripts/audit_p92_sealed_results.py`) independently checks all archived factual completions ($736{,}069$ across Workers 1–2 and v2/v3/v4 controls), `TruthfulQA`/`GSM8K` outputs, all $101$ passage-disjoint perplexities, all $48$ itemwise `Ouro-2.6B` `bfloat16` CIs, live text disjointness, and the theory script with zero discrepancies; complete audit counts appear in Appendix D.

---

## 5. Results

### 5.1 Dense Operating Points, Linear Weight Edits, and Single-Factor Nonlinearity Isolation (`F1`)

Tables 1 and 1b and Figure 1A report canonical sealed test operating points ($n = 3{,}479$) across all four dense families, comparing selective SwiGLU circuits against runtime hooks, both genuine rank-one linear weight updates, and both unregularized and strictly covariance/carrier-matched quadratic opposing-pair comparators.

**Table 1.** Sealed canonical `dataset_v2` test operating points ($n = 3{,}479$), permanent linear weight updates, unregularized quadratic comparator, and strictly passage-disjoint `WikiText-200` collateral across four dense base families (all $16/16$ selective SwiGLU arms evaluated on `wiki_disjoint_200`; $^*$ marks legacy v1 holdout PPL on secondary hooks/controls).

| Host Family | Method | Test Acc (%) | $\Delta$ Acc (pp) [95% Subj CI] | Holm $p_H$ | Transitions ($R_{\mathrm{new}}+R_{\mathrm{ww}}$ / $D_{\mathrm{cnt}}$) | $D$ (%) | $\Delta$Disj. PPL | Trap KL |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B-v0.3 | Base (unmodified) | 55.02 | --- | --- | --- | 0.00 | +0.0000 | 0.00000 |
| Mistral-7B-v0.3 | Hook Query-Site (2L, oracle) | 63.52 | +8.51 [+7.38, +9.60] | --- | 263+93 / 60 | 3.13 | --- | --- |
| Mistral-7B-v0.3 | Hook All-Token (2L, runtime) | 63.73 | +8.71 [+7.55, +9.85] | --- | 273+98 / 68 | 3.55 | +4.4327$^*$ | 0.32442 |
| Mistral-7B-v0.3 | Steer2Edit-style o_proj (2L, linear) | 62.66 | +7.65 [+6.74, +8.68] | --- | 289 / 23 | 1.20 | +0.1636 | 0.02201 |
| Mistral-7B-v0.3 | True-Linear down_proj (2L, linear) | 62.43 | +7.42 [+6.48, +8.46] | --- | 286 / 28 | 1.46 | +0.0692 | 0.00866 |
| Mistral-7B-v0.3 | Quad-Branch Ablation (4N, 10-fold CV) | 60.74 | +5.72 [+4.95, +6.53] | --- | 211 / 12 | 0.63 | -0.0020 | 0.00087 |
| Mistral-7B-v0.3 | BlindCloze (2N, perm.) | 61.80 | +6.78 [+5.66, +7.92] | --- | 257+76 / 97 | 5.07 | -0.0040 | 0.00075 |
| Mistral-7B-v0.3 | Raw-LCMV (2N, perm.) | 60.62 | +5.61 [+4.83, +6.41] | $<10^{-15}$ | 169+35 / 9 | 0.47 | +0.0020 | 0.00049 |
| Mistral-7B-v0.3 | RelTplCov (2N, perm.) | 62.52 | +7.50 [+6.50, +8.49] | $<10^{-15}$ | 220+69 / 28 | 1.46 | +0.0046 | 0.00609 |
| Mistral-7B-v0.3 | DiffLim-Raw (4N, perm.) | 60.88 | +5.86 [+5.03, +6.74] | $<10^{-15}$ | 179+41 / 16 | 0.84 | -0.0020 | 0.00080 |
| Mistral-7B-v0.3 | DiffLim-Cov (4N, perm.) | 62.89 | +7.88 [+6.83, +8.85] | $<10^{-15}$ | 236+73 / 35 | 1.83 | +0.0130 | 0.00321 |
| Mistral-7B-v0.3 | Ctrl NegSign (4N, perm.) | 36.68 | -18.34 [-19.67, -17.12] | --- | 2+2 / 642 | 33.54 | +0.0159$^*$ | 0.00926 |
| Mistral-7B-v0.3 | Ctrl RandOrth (4N, perm.) | 54.90 | -0.11 [-0.63, +0.40] | --- | 36+7 / 47 | 2.46 | +0.0070$^*$ | 0.00053 |
| Falcon3-7B-Base | Base (unmodified) | 41.91 | --- | --- | --- | 0.00 | +0.0000 | 0.00000 |
| Falcon3-7B-Base | Hook Query-Site (2L, oracle) | 49.78 | +7.88 [+6.76, +8.99] | --- | 172+179 / 77 | 5.28 | --- | --- |
| Falcon3-7B-Base | Hook All-Token (2L, runtime) | 49.44 | +7.53 [+6.34, +8.70] | --- | 189+173 / 100 | 6.86 | +18.1446$^*$ | 0.53070 |
| Falcon3-7B-Base | Steer2Edit-style o_proj (2L, linear) | 49.64 | +7.73 [+6.71, +8.72] | --- | 307 / 38 | 2.61 | +0.3609 | 0.02496 |
| Falcon3-7B-Base | True-Linear down_proj (2L, linear) | 49.84 | +7.93 [+6.99, +8.90] | --- | 296 / 20 | 1.37 | +0.0821 | 0.00859 |
| Falcon3-7B-Base | Quad-Branch Ablation (4N, 10-fold CV) | 48.92 | +7.01 [+6.10, +7.91] | --- | 253 / 9 | 0.62 | +0.0129 | 0.00088 |
| Falcon3-7B-Base | BlindCloze (2N, perm.) | 47.40 | +5.49 [+4.38, +6.61] | --- | 161+138 / 108 | 7.41 | -0.0111 | 0.00068 |
| Falcon3-7B-Base | Raw-LCMV (2N, perm.) | 48.52 | +6.61 [+5.80, +7.53] | $<10^{-15}$ | 94+145 / 9 | 0.62 | +0.0015 | 0.00039 |
| Falcon3-7B-Base | RelTplCov (2N, perm.) | 49.87 | +7.96 [+7.05, +8.92] | $<10^{-15}$ | 141+156 / 20 | 1.37 | -0.0013 | 0.00306 |
| Falcon3-7B-Base | DiffLim-Raw (4N, perm.) | 48.84 | +6.93 [+6.06, +7.84] | $<10^{-15}$ | 104+148 / 11 | 0.75 | -0.0014 | 0.00055 |
| Falcon3-7B-Base | DiffLim-Cov (4N, perm.) | 49.55 | +7.65 [+6.71, +8.62] | $<10^{-15}$ | 138+158 / 30 | 2.06 | +0.0131 | 0.00345 |
| Falcon3-7B-Base | Ctrl NegSign (4N, perm.) | 32.16 | -9.74 [-10.77, -8.77] | --- | 6+1 / 346 | 23.73 | +0.0141$^*$ | 0.00244 |
| Falcon3-7B-Base | Ctrl RandOrth (4N, perm.) | 42.80 | +0.89 [+0.37, +1.44] | --- | 51+12 / 32 | 2.19 | -0.0080$^*$ | 0.00076 |
| Qwen2.5-7B | Base (unmodified) | 43.78 | --- | --- | --- | 0.00 | +0.0000 | 0.00000 |
| Qwen2.5-7B | Hook Query-Site (2L, oracle) | 51.28 | +7.50 [+6.48, +8.54] | --- | 203+114 / 56 | 3.68 | --- | --- |
| Qwen2.5-7B | Hook All-Token (2L, runtime) | 50.65 | +6.87 [+5.85, +8.02] | --- | 205+113 / 79 | 5.19 | +5.8353$^*$ | 0.27883 |
| Qwen2.5-7B | Steer2Edit-style o_proj (2L, linear) | 51.31 | +7.53 [+6.57, +8.52] | --- | 302 / 40 | 2.63 | +0.1162 | 0.02117 |
| Qwen2.5-7B | True-Linear down_proj (2L, linear) | 50.24 | +6.47 [+5.63, +7.42] | --- | 248 / 23 | 1.51 | +0.1374 | 0.01345 |
| Qwen2.5-7B | Quad-Branch Ablation (4N, 10-fold CV) | 49.93 | +6.15 [+5.34, +7.00] | --- | 225 / 11 | 0.72 | -0.0068 | 0.00095 |
| Qwen2.5-7B | BlindCloze (2N, perm.) | 48.20 | +4.43 [+3.40, +5.44] | --- | 165+83 / 94 | 6.17 | -0.0131 | 0.00086 |
| Qwen2.5-7B | Raw-LCMV (2N, perm.) | 49.90 | +6.12 [+5.29, +6.92] | $<10^{-15}$ | 122+96 / 5 | 0.33 | -0.0155 | 0.00067 |
| Qwen2.5-7B | RelTplCov (2N, perm.) | 50.04 | +6.27 [+5.41, +7.09] | $<10^{-15}$ | 145+86 / 13 | 0.85 | -0.0046 | 0.00104 |
| Qwen2.5-7B | DiffLim-Raw (4N, perm.) | 49.81 | +6.04 [+5.20, +6.84] | $<10^{-15}$ | 128+92 / 10 | 0.66 | -0.0026 | 0.00074 |
| Qwen2.5-7B | DiffLim-Cov (4N, perm.) | 50.39 | +6.61 [+5.73, +7.50] | $<10^{-15}$ | 162+91 / 23 | 1.51 | -0.0124 | 0.00117 |
| Qwen2.5-7B | Ctrl NegSign (4N, perm.) | 32.39 | -11.38 [-12.41, -10.29] | --- | 6+0 / 402 | 26.40 | -0.0010$^*$ | 0.00105 |
| Qwen2.5-7B | Ctrl RandOrth (4N, perm.) | 45.01 | +1.24 [+0.60, +1.87] | --- | 52+35 / 44 | 2.89 | -0.0076$^*$ | 0.00082 |
| Llama-3.1-8B | Base (unmodified) | 61.14 | --- | --- | --- | 0.00 | +0.0000 | 0.00000 |
| Llama-3.1-8B | Hook Query-Site (2L, oracle) | 66.28 | +5.15 [+4.09, +6.15] | --- | 136+125 / 82 | 3.86 | --- | --- |
| Llama-3.1-8B | Hook All-Token (2L, runtime) | 65.94 | +4.80 [+3.77, +5.84] | --- | 130+128 / 91 | 4.28 | +7.1174$^*$ | 0.45679 |
| Llama-3.1-8B | Steer2Edit-style o_proj (2L, linear) | 65.77 | +4.63 [+3.85, +5.49] | --- | 199 / 38 | 1.79 | +0.1850 | 0.02965 |
| Llama-3.1-8B | True-Linear down_proj (2L, linear) | 66.14 | +5.00 [+4.23, +5.86] | --- | 199 / 25 | 1.18 | +0.2319 | 0.02873 |
| Llama-3.1-8B | Quad-Branch Ablation (4N, 10-fold CV) | 64.42 | +3.28 [+2.68, +3.94] | --- | 126 / 12 | 0.56 | +0.0312 | 0.00298 |
| Llama-3.1-8B | BlindCloze (2N, perm.) | 65.71 | +4.57 [+3.62, +5.55] | --- | 121+113 / 75 | 3.53 | +0.0177 | 0.00078 |
| Llama-3.1-8B | Raw-LCMV (2N, perm.) | 65.22 | +4.08 [+3.40, +4.83] | $<10^{-15}$ | 64+93 / 15 | 0.71 | +0.0238 | 0.00175 |
| Llama-3.1-8B | RelTplCov (2N, perm.) | 64.59 | +3.45 [+2.75, +4.20] | $<10^{-15}$ | 68+78 / 26 | 1.22 | +0.0385 | 0.00408 |
| Llama-3.1-8B | DiffLim-Raw (4N, perm.) | 65.62 | +4.48 [+3.78, +5.24] | $<10^{-15}$ | 73+96 / 13 | 0.61 | -0.0024 | 0.00124 |
| Llama-3.1-8B | DiffLim-Cov (4N, perm.) | 65.91 | +4.77 [+3.95, +5.61] | $<10^{-15}$ | 96+107 / 37 | 1.74 | +0.0181 | 0.00591 |
| Llama-3.1-8B | Ctrl NegSign (4N, perm.) | 44.78 | -16.36 [-17.62, -15.08] | --- | 9+2 / 580 | 27.27 | +0.0217$^*$ | 0.01791 |
| Llama-3.1-8B | Ctrl RandOrth (4N, perm.) | 58.32 | -2.82 [-3.50, -2.17] | --- | 21+5 / 124 | 5.83 | +0.0219$^*$ | 0.00209 |

**Table 1b.** Strict single-factor covariance/carrier-matched isolation (`exp_p92_8`: 10-fold prompt-level strict OOF refitting $C_{\mathrm{rel,tpl}}$ and $\mu_{\mathrm{cont}}$ inside every fold, bit-identical $w_u$) and 5,000-resample paired prefix-bootstrap 95% CIs on strictly passage-disjoint `WikiText-200` perplexity differences against both permanent linear weight updates.

| Host Family | Strict-OOF DiffLim-Cov (%) [$\Delta$ vs Base] | Matched Quad-RelCov Strict-OOF (%) [$\Delta$ vs Base] | Single-Factor $\Delta$ (pp) [95% CI] / $p$ | DiffLim-Cov $-$ True-Lin $W_{\mathrm{down}}$ $\Delta$PPL [95% CI] | DiffLim-Cov $-$ Steer2Edit $W_O$ $\Delta$PPL [95% CI] |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B-v0.3 | 61.80 (+6.78, $\Delta$PPL +0.0052) | 61.22 (+6.21, $\Delta$PPL +0.0148) | +0.57 [+0.12, +1.03] / 0.0187 | -0.0562 [-0.0966, -0.0179] | -0.1507 [-0.2285, -0.0753] |
| Falcon3-7B-Base | 49.47 (+7.56, $\Delta$PPL +0.0004) | 49.67 (+7.76, $\Delta$PPL +0.0463) | -0.20 [-0.75, +0.32] / 0.4999 | -0.0690 [-0.1393, -0.0029] | -0.3478 [-0.4936, -0.2182] |
| Qwen2.5-7B | 50.19 (+6.41, $\Delta$PPL -0.0165) | 49.64 (+5.86, $\Delta$PPL +0.0024) | +0.55 [+0.06, +1.04] / 0.0395 | -0.1498 [-0.2221, -0.0836] | -0.1286 [-0.2293, -0.0307] |
| Llama-3.1-8B | 65.10 (+3.97, $\Delta$PPL +0.0074) | 64.16 (+3.02, $\Delta$PPL +0.0482) | +0.95 [+0.46, +1.50] / $6.10\times 10^{-4}$ | -0.2138 [-0.3085, -0.1256] | -0.1669 [-0.2860, -0.0548] |

All $16/16$ pre-registered selective SwiGLU arms clear Holm-adjusted $p_H < 10^{-15}$ versus `Base` ($+3.45$ to $+7.96$ pp) while holding strictly passage-disjoint `WikiText-200` perplexity drift within $[-0.0155, +0.0385]$ (paired 95% CIs for `DiffLim-Cov` minus `Base` all span zero: `Mistral` $+0.0130$ $[-0.0023, +0.0286]$, `Falcon3` $+0.0131$ $[-0.0037, +0.0314]$, `Qwen2.5` $-0.0124$ $[-0.0374, +0.0124]$, `Llama` $+0.0181$ $[-0.0069, +0.0448]$). Three controlled findings separate the mechanisms cleanly:

1. **Against genuine permanent linear updates (`True-Linear down_proj` and `Steer2Edit-style o_proj`):** On canonical accuracy, `DiffLim-Cov` and placement-matched `True-Linear down_proj` are statistically indistinguishable across all four hosts (`Mistral` $+7.88$ vs. $+7.42$, $p = 0.208$; `Falcon3` $+7.65$ vs. $+7.93$, $p = 0.419$; `Qwen2.5` $+6.61$ vs. $+6.47$, $p = 0.721$; `Llama` $+4.77$ vs. $+5.00$, $p = 0.539$; all $p_H = 1.000$). At these measured operating points, however, `DiffLim-Cov` yields significantly lower passage-disjoint perplexity on **every host** (Table 1b, paired 95% CIs all excluding zero: $-0.0562$ $[-0.0966, -0.0179]$ on `Mistral`, $-0.0690$ $[-0.1393, -0.0029]$ on `Falcon3`, $-0.1498$ $[-0.2221, -0.0836]$ on `Qwen2.5`, and $-0.2138$ $[-0.3085, -0.1256]$ on `Llama` vs. `True-Linear down_proj`; and $-0.1286$ to $-0.3478$ vs. `Steer2Edit-style o_proj`), alongside lower `Trap KL` ($0.00117$–$0.00591$ vs. $0.00859$–$0.02965$) while editing $4$ neurons rather than dense $117\mathrm{M}$–$189\mathrm{M}$-parameter projection matrices.
2. **Isolating gate nonlinearity (`DiffLim` vs. covariance-matched `Quad-RelCov`) and relation covariance (`C_rel,tpl`):** Comparing unregularized `DiffLim-Raw` against the unregularized `Quad-Branch Ablation` (both omitting $C_{\mathrm{rel,tpl}}$) shows similar canonical accuracy on three hosts (`Mistral` $+0.14$ pp, $p = 0.511$; `Falcon3` $-0.09$ pp, $p = 0.775$; `Qwen2.5` $-0.11$ pp, $p = 0.694$) and a gain for `DiffLim-Raw` on `Llama` ($+1.21$ pp, $p = 2.73\times 10^{-6}$). Adding $C_{\mathrm{rel,tpl}}$ identically to **both** the detector and carrier metrics under strict in-fold OOF calibration (`Table 1b`, bit-identical $w_u$) isolates gate nonlinearity cleanly: `DiffLim-Cov (Strict-OOF)` achieves higher canonical accuracy on $3/4$ hosts (`Llama` $+0.95$ pp $[+0.46, +1.50]$, $p = 6.10\times 10^{-4}$; `Mistral` $+0.57$ pp $[+0.12, +1.03]$, $p = 0.0187$; `Qwen2.5` $+0.55$ pp $[+0.06, +1.04]$, $p = 0.0395$; tied on `Falcon3` $-0.20$ pp $[-0.75, +0.32]$, $p = 0.500$) while achieving lower regressions ($1.15\%$–$1.92\%$ vs. $1.46\%$–$2.13\%$), lower `Trap KL`, and lower passage-disjoint perplexity on **all $4/4$ hosts** (paired PPL differences: `Falcon3` $-0.0459$ $[-0.0693, -0.0252]$ and `Llama` $-0.0407$ $[-0.0699, -0.0117]$, both excluding zero; `Mistral` $-0.0096$ $[-0.0262, +0.0070]$; `Qwen2.5` $-0.0190$ $[-0.0455, +0.0075]$). Thus the larger un-matched Table 1 gap between `DiffLim-Cov` and unregularized `Quad-Branch` reflects the joint contribution of $C_{\mathrm{rel,tpl}}$ and nonlinear gating, while adding $C_{\mathrm{rel,tpl}}$ to a quadratic gate inflates prose perplexity on `Falcon3` ($+0.0463$) and `Llama` ($+0.0482$) that nonlinear differential SiLU gating suppresses.
3. **Strict in-fold nuisance sensitivity:** Refitting $C_{\mathrm{rel,tpl}}$ and $\mu_{\mathrm{cont}}$ strictly inside every prompt fold raises $Z_{\mathrm{cv}}$ by $1.05\times$–$1.65\times$ (yielding slightly more conservative gains, lower regressions $1.15\%$–$1.92\%$, and tighter disjoint PPL $[-0.0165, +0.0074]$), shifting canonical accuracy minimally on `Falcon3` ($-0.09$ pp, $p = 0.648$) and `Qwen2.5` ($-0.20$ pp, $p = 0.281$) and by $-0.80$ pp ($p = 0.0020$) on `Llama` and $-1.09$ pp ($p = 2.53\times 10^{-5}$) on `Mistral`, while remaining $+3.97$ to $+7.56$ pp above `Base` on all four hosts. Across `Table 1`, `DiffLim-Cov` also outperforms `BlindCloze` on `Mistral`, `Falcon3`, and `Qwen2.5` ($+1.10$ to $+2.18$ pp, $p_H \le 0.0218$) while cutting regressions $2.0\times$–$4.1\times$ (`Ctrl NegSign` $-9.74$ to $-18.34$ pp; `Ctrl RandOrth` $-2.82$ to $+1.24$ pp).

![Measured accuracy and passage-disjoint prose operating points plus sealed GSM8K paired 95% CIs across five architectures.](figures/fig1_pareto_collateral_and_gsm8k.png)

**Figure 1.** (A) Measured operating points: log-scale passage-disjoint `WikiText-200` $|\Delta\mathrm{PPL}|$ versus sealed test net accuracy gain ($n = 3{,}479$) across `Hook All-Token`, `Steer2Edit-style o_proj`, `True-Linear down_proj`, `Quad-Branch Ablation`, `DiffLim-Cov` (4N SwiGLU), and `Ouro-2.6B` (2N). (B) Sealed two-shot `GSM8K` reasoning collateral ($n = 100$) with paired 95% bootstrap CIs.

### 5.2 Zero-Shot Paraphrase, Unseen-Relation `LRO`, and Broad Collateral (`F2`)

Table 2 and Figure 2 evaluate zero-shot transfer to unseen syntax (`paraphrase_prompt`, $n = 3{,}479$) and complete three-fold unseen-relation `LRO-All18` ($n = 3{,}479$). Exhaustive downstream collateral (`WikiText-200`, $L_{\mathrm{final}}$ drift, `Trap KL`, sealed length-normalized `TruthfulQA MC1` $n = 200$, and sealed two-shot `GSM8K` $n = 100$ with paired 95% CIs) is archived in Appendix A (Table 3).

**Table 2.** Zero-shot unseen-syntax paraphrase ($n = 3{,}479$) and complete 3-fold all-18 unseen-relation `LRO` ($n = 3{,}479$) across four dense base families.

| Host Family | Method | Para Acc (%) | Para $\Delta$ (pp) [95% Subj CI] | Para $p_H$ | LRO-All18 Acc (%) | LRO $\Delta$ (pp) | LRO $p_H$ | LRO $D$ (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B-v0.3 | Base (unmodified) | 33.52 | --- | --- | 55.02 | --- | --- | 0.00 |
| Mistral-7B-v0.3 | Hook Query-Site (2L, oracle) | 46.65 | +13.14 [+11.93, +14.38] | --- | --- | --- | --- | --- |
| Mistral-7B-v0.3 | BlindCloze (2N, perm.) | 42.48 | +8.97 [+7.91, +10.00] | --- | 59.90 | +4.89 | --- | 2.40 |
| Mistral-7B-v0.3 | Raw-LCMV (2N, perm.) | 37.68 | +4.17 [+3.46, +4.88] | $<10^{-15}$ | 55.13 | +0.11 | 0.5235 | 0.47 |
| Mistral-7B-v0.3 | RelTplCov (2N, perm.) | 39.93 | +6.41 [+5.57, +7.26] | $<10^{-15}$ | 56.83 | +1.81 | $2.13\times 10^{-8}$ | 1.25 |
| Mistral-7B-v0.3 | DiffLim-Raw (4N, perm.) | 38.49 | +4.97 [+4.21, +5.73] | $<10^{-15}$ | --- | --- | --- | --- |
| Mistral-7B-v0.3 | DiffLim-Cov (4N, perm.) | 39.90 | +6.38 [+5.53, +7.28] | $<10^{-15}$ | 57.69 | +2.67 | $4.26\times 10^{-13}$ | 1.62 |
| Mistral-7B-v0.3 | Ctrl NegSign (4N, perm.) | 22.62 | -10.89 [-11.98, -9.86] | --- | --- | --- | --- | --- |
| Mistral-7B-v0.3 | Ctrl RandOrth (4N, perm.) | 32.97 | -0.55 [-0.95, -0.11] | --- | --- | --- | --- | --- |
| Falcon3-7B-Base | Base (unmodified) | 32.88 | --- | --- | 41.91 | --- | --- | 0.00 |
| Falcon3-7B-Base | Hook Query-Site (2L, oracle) | 37.51 | +4.63 [+3.59, +5.69] | --- | --- | --- | --- | --- |
| Falcon3-7B-Base | BlindCloze (2N, perm.) | 33.11 | +0.23 [-0.75, +1.29] | --- | 42.74 | +0.83 | --- | 13.10 |
| Falcon3-7B-Base | Raw-LCMV (2N, perm.) | 33.89 | +1.01 [+0.63, +1.44] | $1.22\times 10^{-5}$ | 42.91 | +1.01 | $3.73\times 10^{-7}$ | 0.27 |
| Falcon3-7B-Base | RelTplCov (2N, perm.) | 35.18 | +2.30 [+1.76, +2.88] | $4.10\times 10^{-15}$ | 43.03 | +1.12 | $3.19\times 10^{-4}$ | 1.78 |
| Falcon3-7B-Base | DiffLim-Raw (4N, perm.) | 35.04 | +2.16 [+1.64, +2.73] | $1.50\times 10^{-13}$ | --- | --- | --- | --- |
| Falcon3-7B-Base | DiffLim-Cov (4N, perm.) | 35.73 | +2.85 [+2.18, +3.56] | $2.20\times 10^{-15}$ | 43.89 | +1.98 | $4.06\times 10^{-8}$ | 2.33 |
| Falcon3-7B-Base | Ctrl NegSign (4N, perm.) | 26.21 | -6.67 [-7.52, -5.82] | --- | --- | --- | --- | --- |
| Falcon3-7B-Base | Ctrl RandOrth (4N, perm.) | 33.11 | +0.23 [-0.20, +0.66] | --- | --- | --- | --- | --- |
| Qwen2.5-7B | Base (unmodified) | 14.26 | --- | --- | 43.78 | --- | --- | 0.00 |
| Qwen2.5-7B | Hook Query-Site (2L, oracle) | 23.46 | +9.20 [+8.17, +10.27] | --- | --- | --- | --- | --- |
| Qwen2.5-7B | BlindCloze (2N, perm.) | 21.64 | +7.39 [+6.42, +8.36] | --- | 41.39 | -2.39 | --- | 12.54 |
| Qwen2.5-7B | Raw-LCMV (2N, perm.) | 22.94 | +8.68 [+7.74, +9.65] | $<10^{-15}$ | 44.87 | +1.09 | $8.32\times 10^{-6}$ | 0.72 |
| Qwen2.5-7B | RelTplCov (2N, perm.) | 23.91 | +9.66 [+8.67, +10.67] | $<10^{-15}$ | 45.01 | +1.24 | $8.28\times 10^{-5}$ | 1.71 |
| Qwen2.5-7B | DiffLim-Raw (4N, perm.) | 21.93 | +7.67 [+6.79, +8.62] | $<10^{-15}$ | --- | --- | --- | --- |
| Qwen2.5-7B | DiffLim-Cov (4N, perm.) | 21.36 | +7.10 [+6.21, +8.08] | $<10^{-15}$ | 43.35 | -0.43 | 0.4924 | 5.25 |
| Qwen2.5-7B | Ctrl NegSign (4N, perm.) | 8.19 | -6.06 [-6.85, -5.29] | --- | --- | --- | --- | --- |
| Qwen2.5-7B | Ctrl RandOrth (4N, perm.) | 14.83 | +0.57 [+0.06, +1.10] | --- | --- | --- | --- | --- |
| Llama-3.1-8B | Base (unmodified) | 37.34 | --- | --- | 61.14 | --- | --- | 0.00 |
| Llama-3.1-8B | Hook Query-Site (2L, oracle) | 46.91 | +9.57 [+8.38, +10.74] | --- | --- | --- | --- | --- |
| Llama-3.1-8B | BlindCloze (2N, perm.) | 42.57 | +5.23 [+4.27, +6.19] | --- | 63.84 | +2.70 | --- | 2.73 |
| Llama-3.1-8B | Raw-LCMV (2N, perm.) | 39.15 | +1.81 [+1.35, +2.30] | $4.42\times 10^{-12}$ | 61.43 | +0.29 | 0.4924 | 0.75 |
| Llama-3.1-8B | RelTplCov (2N, perm.) | 38.92 | +1.58 [+1.09, +2.10] | $6.51\times 10^{-8}$ | 61.51 | +0.37 | 0.4699 | 1.08 |
| Llama-3.1-8B | DiffLim-Raw (4N, perm.) | 39.67 | +2.33 [+1.77, +2.88] | $1.02\times 10^{-15}$ | --- | --- | --- | --- |
| Llama-3.1-8B | DiffLim-Cov (4N, perm.) | 40.70 | +3.36 [+2.64, +4.10] | $<10^{-15}$ | 62.43 | +1.29 | $1.27\times 10^{-5}$ | 0.99 |
| Llama-3.1-8B | Ctrl NegSign (4N, perm.) | 25.50 | -11.84 [-13.03, -10.82] | --- | --- | --- | --- | --- |
| Llama-3.1-8B | Ctrl RandOrth (4N, perm.) | 35.81 | -1.52 [-1.98, -1.06] | --- | --- | --- | --- | --- |

All $16/16$ permanent selective arms generalize significantly to unseen paraphrases ($p_H \le 1.22\times 10^{-5}$), with an architectural split: on Llama-family hosts (`Mistral`, `Falcon3`, `Llama-3.1`), `DiffLim-Cov` outperforms `Raw-LCMV` on both paraphrase (`Mistral` $+6.38$ vs. $+4.17$, $p_H = 4.30\times 10^{-9}$; `Falcon3` $+2.85$ vs. $+1.01$, $p_H = 3.59\times 10^{-11}$; `Llama` $+3.36$ vs. $+1.81$, $p_H = 1.97\times 10^{-6}$) and unseen-relation `LRO` ($+2.67, +1.98, +1.29$ pp, all $p_H \le 1.27\times 10^{-5}$). On `Qwen2.5-7B`, single-neuron `RelTplCov` leads both paraphrase ($+9.66$ pp, exceeding oracle `Hook Query-Site` $+9.20$ pp) and `LRO-All18` ($+1.24$ pp, $p_H = 8.28\times 10^{-5}$ vs. `BlindCloze` $-2.39$ pp), whereas `DiffLim-Cov` fails on `LRO` ($-0.43$ pp, $p_H = 0.4924$, $D = 5.25\%$). Across Appendix A (Table 3), permanent selective arms reduce final-layer relative prose drift from $34.58\%$–$48.93\%$ (`Hook All-Token`) to $0.62\%$–$1.00\%$, hold $12/16$ `TruthfulQA` cells at exact $+0.0$ pp (all within $[-1.0, +0.5]$ pp), and hold `GSM8K` within $[-2.0, +1.0]$ pp (95% CIs $[-6.0, +4.0]$ pp vs. `Hook All-Token` `Llama` $-7.0$ $[-14.0, +0.0]$).

![Zero-shot paraphrase transfer and complete 3-fold all-18 unseen-relation LRO across four dense base families.](figures/fig2_difflim_ood_paraphrase_lro.png)

**Figure 2.** Out-of-distribution generalization ($n = 3{,}479$): (A) zero-shot unseen-syntax `paraphrase_prompt` and (B) complete 3-fold leave-6-relations-out (`LRO-All18`).

### 5.3 Zero-Host-Label Cross-Architecture Transfer and OOF-Parity Covariance Isolation (`F3`, Part A)

In the pre-registered zero-host-label factorization from a physically deleted `Llama-3.1-8B` donor (full ledger in Appendix B, Table 4), both donor actuators (`Self-Sensor / XArch-Act`: $+4.86, +2.56, +5.52$ pp, all $p_H \le 1.03\times 10^{-14}$) and donor sensors (`XArch-Sensor / Self-Act`: $+3.54, +2.21, +1.61$ pp, all $p_H \le 1.21\times 10^{-6}$) transfer permanently, while fully zero-host-label `DualCov` clears Holm significance on `Mistral` ($+1.64$ pp, $p_H = 5.13\times 10^{-7}$) and `Qwen2.5` ($+0.89$ pp, $p_H = 0.0077$) and remains non-significant on `Falcon3` ($+0.34$ pp, $p_H = 0.2185$).

Table 4b and Figure 3A present the exploratory post-review **10-fold OOF-parity single-factor covariance ablation** (`exp_p92_7`), applying identical 10-fold OOF score standardization across all five covariance modes plus fixed-$c_d$ checks.

**Table 4b.** Exploratory 10-fold OOF-normalization-parity single-factor cross-architecture covariance ablation ($n = 3{,}479$, zero host labels; deleted `Llama-3.1-8B` donor; $\tau = 4.0, \theta = 0.25, \gamma_{\mathrm{bg}} = 1.0$, $w_u$, $u_{\mathrm{act}}$, and 10-fold OOF $\sigma_{\mathrm{qa}}$ held identical across all modes, plus fixed-$c_d$ checks holding `down_proj` scale bit-identical to `NoCovInv`).

| Alien Host (0 Host Labels) | OOF-Parity Covariance Mode ($\tau=4.0, \theta=0.25$, 10-fold OOF $\sigma_{\mathrm{qa}}$) | Sensor AUROC ($\ell_1$ / $\ell_2$) | Test Acc (%) | $\Delta$ Test (pp) | $D$ (%) | $\Delta$Disj. PPL | Trap KL |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B-v0.3 | Primal + NoCovInv ($M=I$, tail-cal) | 0.7560 / 0.7919 | 58.35 | +3.33 | 0.42 | +0.0013 | 0.00033 |
| Mistral-7B-v0.3 | Primal + HostBgOnly ($\Sigma_{\mathrm{bg}}$, tail-cal) | 0.7767 / 0.7578 | 57.86 | +2.85 | 0.99 | -0.0117 | 0.00060 |
| Mistral-7B-v0.3 | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ ($\lambda=0.25$, tail-cal) | 0.5577 / 0.5503 | 56.80 | +1.78 | 3.55 | +0.0363 | 0.00614 |
| Mistral-7B-v0.3 | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ ($\lambda=0.01$, tail-cal) | 0.5117 / 0.4997 | 55.04 | +0.03 | 7.16 | +0.1330 | 0.02065 |
| Mistral-7B-v0.3 | DonorCov Transport (OOF-matched, tail-cal) | 0.7122 / 0.7610 | 56.71 | +1.70 | 1.52 | +0.0082 | 0.00202 |
| Mistral-7B-v0.3 | Primal + HostBgOnly (fixed-$c_d$ check) | 0.7767 / 0.7578 | 57.98 | +2.96 | 0.99 | -0.0065 | 0.00065 |
| Mistral-7B-v0.3 | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ (fixed-$c_d$ check) | 0.5577 / 0.5503 | 56.31 | +1.29 | 1.72 | -0.0065 | 0.00175 |
| Falcon3-7B-Base | Primal + NoCovInv ($M=I$, tail-cal) | 0.5566 / 0.6800 | 43.03 | +1.12 | 0.89 | -0.0009 | 0.00118 |
| Falcon3-7B-Base | Primal + HostBgOnly ($\Sigma_{\mathrm{bg}}$, tail-cal) | 0.5474 / 0.5413 | 42.40 | +0.49 | 1.85 | +0.0136 | 0.00082 |
| Falcon3-7B-Base | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ ($\lambda=0.25$, tail-cal) | 0.5049 / 0.4371 | 41.97 | +0.06 | 3.50 | +0.0511 | 0.00692 |
| Falcon3-7B-Base | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ ($\lambda=0.01$, tail-cal) | 0.4818 / 0.3968 | 41.48 | -0.43 | 4.94 | +0.0376 | 0.00650 |
| Falcon3-7B-Base | DonorCov Transport (OOF-matched, tail-cal) | 0.4719 / 0.5911 | 42.20 | +0.29 | 2.40 | +0.0117 | 0.00846 |
| Falcon3-7B-Base | Primal + HostBgOnly (fixed-$c_d$ check) | 0.5474 / 0.5413 | 42.68 | +0.78 | 2.13 | +0.0091 | 0.00118 |
| Falcon3-7B-Base | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ (fixed-$c_d$ check) | 0.5049 / 0.4371 | 42.28 | +0.37 | 2.67 | +0.0514 | 0.00599 |
| Qwen2.5-7B | Primal + NoCovInv ($M=I$, tail-cal) | 0.6626 / 0.7244 | 46.13 | +2.36 | 0.46 | +0.0062 | 0.00080 |
| Qwen2.5-7B | Primal + HostBgOnly ($\Sigma_{\mathrm{bg}}$, tail-cal) | 0.6299 / 0.7084 | 46.02 | +2.24 | 1.25 | -0.0208 | 0.00089 |
| Qwen2.5-7B | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ ($\lambda=0.25$, tail-cal) | 0.4765 / 0.5279 | 44.84 | +1.06 | 3.28 | -0.0219 | 0.00511 |
| Qwen2.5-7B | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ ($\lambda=0.01$, tail-cal) | 0.4540 / 0.4586 | 44.58 | +0.80 | 5.78 | -0.0127 | 0.00723 |
| Qwen2.5-7B | DonorCov Transport (OOF-matched, tail-cal) | 0.6622 / 0.5635 | 44.58 | +0.80 | 2.56 | -0.0177 | 0.00251 |
| Qwen2.5-7B | Primal + HostBgOnly (fixed-$c_d$ check) | 0.6299 / 0.7084 | 46.31 | +2.53 | 1.77 | -0.0135 | 0.00091 |
| Qwen2.5-7B | Primal + HostBg+$0.25\Sigma_{\mathrm{qa}}$ (fixed-$c_d$ check) | 0.4765 / 0.5279 | 45.33 | +1.55 | 2.30 | -0.0231 | 0.00300 |

With score standardization matched across every branch, two controlled empirical patterns emerge:
1. **Adding unlabeled host query scatter $\Sigma_{\mathrm{qa}}^{\mathrm{unlab}}$ monotonically degrades sensor selectivity and accuracy:** Moving from `HostBgOnly` to `HostBg` + $0.25\Sigma_{\mathrm{qa}}$ ($\lambda = 0.25 \to 0.01$) collapses $\ell_2$ test sensor AUROC toward or below $0.50$ across all three alien hosts (`Mistral` $0.7578 \to 0.5503 \to 0.4997$; `Falcon3` $0.5413 \to 0.4371 \to 0.3968$; `Qwen2.5` $0.7084 \to 0.5279 \to 0.4586$), lowers sealed accuracy (`Mistral` $-1.06$ pp, $p = 0.0042$; `Falcon3` $-0.43$ pp, $p = 0.115$; `Qwen2.5` $-1.18$ pp, $p = 2.44\times 10^{-4}$ at $\lambda = 0.25$, falling to $+0.03, -0.43, +0.80$ pp at $\lambda = 0.01$), and increases regressions $2.7\times$–$7.2\times$. The **fixed-$c_d$ check** reproduces the same drop when output scale is held bit-identical (`Mistral` $+2.96 \to +1.29$, `Falcon3` $+0.78 \to +0.37$, `Qwen2.5` $+2.53 \to +1.55$ pp). While AUROC collapse alone does not uniquely identify which subspace was removed in real models, the monotonic $\lambda$-dependence parallels `CE-4b`.
2. **Unwhitened `Primal + NoCovInv` ($M = I$) outperforms both `HostBg` + $0.25\Sigma_{\mathrm{qa}}$ and OOF-matched `DonorCov` across all three alien hosts:** `NoCovInv` reaches $+3.33$ pp (`Mistral`, $D = 0.42\%$), $+1.12$ pp (`Falcon3`, $D = 0.89\%$), and $+2.36$ pp (`Qwen2.5`, $D = 0.46\%$), outperforming OOF-matched `DonorCov` on all three hosts ($+1.64$ pp, $p = 1.47\times 10^{-6}$; $+0.83$ pp, $p = 1.93\times 10^{-3}$; $+1.55$ pp, $p = 4.94\times 10^{-6}$) and `HostBgOnly` on `Mistral` ($+0.49$ pp, $p = 0.0498$) and `Falcon3` ($+0.63$ pp, $p = 0.0103$; `Qwen2.5` $+0.11$ pp, $p = 0.760$).

![OOF-parity single-factor covariance-inversion ablation and itemwise-audited live bfloat16 Ouro-2.6B trajectory firing.](figures/fig3_xarch_capon_and_ouro_loops.png)

**Figure 3.** (A) Exploratory 10-fold OOF-parity single-factor cross-architecture covariance ablation across all three alien hosts (deleted `Llama-3.1-8B` donor). (B) Itemwise-audited live installed `bfloat16` edited-trajectory SwiGLU activations at shared layer 36 of `Ouro-2.6B` across preamble stalls, direct hits, and passage-disjoint prose ($n = 200$ each, 95% bootstrap CIs).

### 5.4 Weight-Tied `Ouro-2.6B`: Placement-Matched Hooks and Itemwise `bfloat16` Telemetry (`F3`, Part B)

Table 5 and Figure 3B summarize sealed `Ouro-2.6B` ($48\mathrm{L} \times 4\,\mathrm{UT}$) accuracy, placement-matched `mlp.down_proj` and `LayerOut` hook perplexities on passage-disjoint `WikiText-200`, and live installed `bfloat16` edited-trajectory neuron activations (complete 24-row population CI ledger reconstructed from $9{,}600$ itemwise floats in Appendix C, Table 5b).

**Table 5.** Sealed confirmation on weight-tied `Ouro-2.6B` ($n = 3{,}479$), placement-matched hook controls on passage-disjoint `WikiText-200`, and itemwise-audited live `bfloat16` layer-36 stall firing ($^\dagger$ evaluated on sealed `test[:1000]` where `Base` $= 31.40\%$ and `LayerOut UT3 Query-Site` $= 38.40\%$, $+7.00$ pp; $^*$ legacy v1 holdout).

| Method (`Ouro-2.6B`, 48L $\times$ 4 UT) | Sealed Test Acc (%) | $\Delta$ Test (pp) | Holm $p_H$ | $D$ (%) | $\Delta$Disj. PPL (200) | Live `bf16` L36 Stall (UT0/UT1/UT2/UT3; Ratio) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Base (unmodified) | 31.10 | --- | --- | 0.00 | +0.0000 (base 41.78) | --- |
| Hook LayerOut All-Loop All-Tok (runtime) | --- | --- | --- | --- | +4050.24 | --- |
| Hook DownProj All-Loop All-Tok (placement-matched) | --- | --- | --- | --- | +110.58 | --- |
| Hook DownProj UT3 All-Tok (placement-matched) | --- | --- | --- | --- | +12.6797 | --- |
| Hook LayerOut UT3 Query-Site (oracle) | 37.60 | +6.50 | --- | 7.21 | +0.0000 | --- |
| Hook DownProj UT3 Query-Site (oracle, $n=1000$) | 38.40$^\dagger$ | +7.00$^\dagger$ | --- | --- | +0.0000 | --- |
| All-Loop Selective (2N, perm.) | 39.67 | +8.57 | $<10^{-15}$ | 1.11 | -0.0076 | 2.30 / 3.46 / 5.52 / 5.87 (2.55$\times$) |
| Loop-Selective UT3 (2N, perm.) | 36.96 | +5.86 | $<10^{-15}$ | 1.39 | +0.1376 | 0.22 / 0.70 / 0.89 / 8.10 (36.71$\times$) |
| BlindCloze UT3 (2N, perm.) | 38.49 | +7.39 | --- | 10.81 | -0.0284$^*$ | --- |
| Ctrl Ouro NegSign (2N) | 23.34 | -7.76 | --- | 25.97 | -0.0329$^*$ | --- |
| Ctrl Ouro RandOrth (2N) | 30.38 | -0.72 | --- | 5.36 | +0.0038$^*$ | --- |

Moving the unconditional all-loop hook upstream of `Ouro`'s post-MLP normalization (`Hook DownProj All-Loop All-Tok`) reduces raw perplexity explosion from $+4{,}050.24$ to $+110.58$ ($+12.68$ for `UT3`-only all-token), whereas permanent 2-neuron `All-Loop Selective` holds passage-disjoint $\Delta\mathrm{PPL}$ at $-0.0076$ while achieving $39.67\%$ sealed accuracy ($+8.57$ pp, $p_H < 10^{-15}$, $D = 1.11\%$). Oracle query-site hooks (`Hook LayerOut UT3 Query-Site` $+6.50$ pp, `Hook DownProj UT3 Query-Site` $+7.00$ pp on $n = 1{,}000$) incur $+0.0000$ disjoint PPL by acting strictly at the final token, requiring a runtime position oracle.

Itemwise live `bfloat16` edited-trajectory telemetry (Appendix C, Table 5b) directly documents clock-free step selectivity and recurrent coupling: under `All-Loop Selective`, `L36` stall activation rises $2.303 \to 5.869$ while hits sit at $0.293$ at `UT3` and disjoint prose sits at $-0.002$; under `Loop-Selective UT3`, early loops are attenuated before jumping at `UT3` by **$36.71\times$ at `L36`** ($0.221 \to 8.102$) and **$29.15\times$ at `L44`** ($0.122 \to 3.547$), while hits ($0.801, 0.635$) and disjoint prose ($0.059, 0.122$) remain strongly attenuated.

![Proposition 92-6 query-rail differential limiter plateau and direct itemwise transition counts.](figures/fig4_limiter_theory_and_transitions.png)

**Figure 4.** (A) Query-rail two-neuron differential limiter dynamic-range plateau versus unbounded single-neuron ramp (Prop. 92-6). (B) Direct itemwise transition decomposition ($R_{\mathrm{new}}$, $R_{\mathrm{ww}}$, and regressions) on sealed `dataset_v2` test ($n = 3{,}479$) under uniform `DiffLim-Cov` (4N).

---

## 6. Discussion, Limitations, and Scope

**Mechanistic interpretation of the measured operating points.** Testing linear rank-one edits, unregularized quadratic pairs, and strictly covariance/carrier-matched quadratic pairs (`Table 1b`) yields a clear decomposition of our compiled circuits:
- **Vs. genuine permanent linear edits (`True-Linear down_proj`, `Steer2Edit-style o_proj`):** Linear keys match canonical accuracy on short factual prompts, but without nonlinear thresholding or multiplicative carrier shunting they incur significantly higher passage-disjoint perplexity on all four dense hosts (paired 95% CIs strictly excluding zero: $+0.0562$ to $+0.3478$ higher PPL) and higher `Trap KL`.
- **Vs. matched quadratic opposing pairs (`Quad-RelCov` vs. `DiffLim-Cov`, bit-identical $w_u$ and strict in-fold nuisance statistics):** Without $C_{\mathrm{rel,tpl}}$, `DiffLim-Raw` and `Quad-Branch` achieve comparable canonical accuracy on $3/4$ hosts (with `DiffLim-Raw` ahead on `Llama` $+1.21$ pp). When $C_{\mathrm{rel,tpl}}$ is included identically in both detector and carrier metrics (`Table 1b`), nonlinear differential SiLU gating delivers higher canonical accuracy on $3/4$ hosts (`Llama` $+0.95$ pp, `Mistral` $+0.57$ pp, `Qwen2.5` $+0.55$ pp; tied $-0.20$ pp on `Falcon3`) and strictly lower disjoint perplexity, `Trap KL`, and regressions on all $4/4$ hosts (significantly cutting PPL by $-0.0459$ on `Falcon3` and $-0.0407$ on `Llama`), establishing a cleaner single-factor accuracy–collateral operating point than either linear or quadratic edits.

**Empirical boundaries and limitations.** Five concrete limitations bound our conclusions:
1. **`Qwen2.5-7B` relation-generalization failure under `DiffLim-Cov`:** Single-neuron `RelTplCov` outperforms 4-neuron `DiffLim-Cov` on `Qwen2.5-7B` unseen paraphrases ($+9.66$ vs. $+7.10$ pp) and `LRO-All18` ($+1.24$ vs. $-0.43$ pp, $D = 5.25\%$ vs. $1.71\%$), showing that boosted $\tau_{\mathrm{hi}} = 12.0$ limiter sensitivity is architecture-dependent.
2. **Exploratory status of post-review controls and operating-point scope:** While pre-registered zero-host-label `DualCov` was non-significant on canonical `Falcon3` ($+0.34$ pp, $p_H = 0.2185$), Tables 1b and 4b are post-review controlled studies rather than part of Post #278. Moreover, because we compare fixed calibration operating points rather than sweeping steering strength across methods, our findings establish superior measured operating points rather than a full Pareto dominance proof across all strengths.
3. **Looped-depth trade-off in `Ouro-2.6B`:** Enforcing early-loop suppression achieves $29.15\times$–$36.71\times$ live `UT3/UT0` selectivity without clock tokens, but trades $-2.71$ pp of sealed accuracy ($36.96\%$ vs. $39.67\%$) and $+0.1376$ vs. $-0.0076$ disjoint PPL relative to `All-Loop Selective`.
4. **Collateral benchmark power:** Sealed `GSM8K` ($n = 100$) and `TruthfulQA` ($n = 200$) paired CIs rule out large reasoning drops relative to `Hook All-Token` but do not certify tight noninferiority margins below $3$–$6$ pp.
5. **Task and baseline scope:** Our experiments evaluate eight-token greedy prefix accuracy on short factual cloze prompts, and our `o_proj` baseline is an LCMV adaptation of `Steer2Edit` [6] rather than a reproduction of [6]'s component-selection pipeline. Long-horizon open-ended reasoning, anti-sycophancy, and multi-circuit multiplexing require dedicated protocols.

---

## Appendix A. Broad Downstream Collateral Ledger (Table 3)

**Table 3.** Broad downstream collateral in installed `bfloat16` weights across four dense base families (all $16/16$ selective SwiGLU arms evaluated on strictly passage-disjoint `WikiText-200`), with paired 95% bootstrap CIs versus `Base` on length-normalized `TruthfulQA MC1` ($n = 200$) and two-shot `GSM8K` ($n = 100$).

| Host Family | Method | $\Delta$Disj. PPL (200) | $L_{\mathrm{final}}$ Rel. Drift (%) [95% CI] | Trap KL [95% CI] | TQA Len-Norm MC1 (%) [$\Delta$ 95% CI] | GSM8K 2-Shot (%) [$\Delta$ 95% CI] |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B-v0.3 | Base (unmodified) | +0.0000 (base 25.47) | 0.00 [0.00, 0.00] | 0.00000 | 24.0 (---) | 35.0 (---) |
| Mistral-7B-v0.3 | Hook All-Token (2L, runtime) | +4.4327$^*$ | 48.93 [48.34, 49.58] | 0.32442 [0.27700, 0.37440] | 23.5 (-0.5 [-4.0, +3.0]) | 31.0 (-4.0 [-12.0, +4.0]) |
| Mistral-7B-v0.3 | Raw-LCMV (2N, perm.) | +0.0020 | 0.75 [0.73, 0.76] | 0.00049 [0.00020, 0.00090] | 24.0 (+0.0 [+0.0, +0.0]) | 34.0 (-1.0 [-3.0, +0.0]) |
| Mistral-7B-v0.3 | RelTplCov (2N, perm.) | +0.0046 | 0.85 [0.81, 0.90] | 0.00609 [0.00050, 0.01570] | 24.0 (+0.0 [+0.0, +0.0]) | 35.0 (+0.0 [+0.0, +0.0]) |
| Mistral-7B-v0.3 | DiffLim-Raw (4N, perm.) | -0.0020 | 0.77 [0.76, 0.79] | 0.00080 [0.00020, 0.00160] | 24.0 (+0.0 [+0.0, +0.0]) | 35.0 (+0.0 [+0.0, +0.0]) |
| Mistral-7B-v0.3 | DiffLim-Cov (4N, perm.) | +0.0130 | 0.83 [0.80, 0.87] | 0.00321 [0.00050, 0.00750] | 24.0 (+0.0 [+0.0, +0.0]) | 34.0 (-1.0 [-5.0, +2.0]) |
| Falcon3-7B-Base | Base (unmodified) | +0.0000 (base 28.84) | 0.00 [0.00, 0.00] | 0.00000 | 26.0 (---) | 5.0 (---) |
| Falcon3-7B-Base | Hook All-Token (2L, runtime) | +18.1446$^*$ | 38.94 [38.35, 39.53] | 0.53070 [0.44460, 0.63680] | 28.5 (+2.5 [-0.5, +5.5]) | 2.0 (-3.0 [-6.0, +0.0]) |
| Falcon3-7B-Base | Raw-LCMV (2N, perm.) | +0.0015 | 0.62 [0.61, 0.64] | 0.00039 [0.00020, 0.00070] | 26.0 (+0.0 [+0.0, +0.0]) | 5.0 (+0.0 [+0.0, +0.0]) |
| Falcon3-7B-Base | RelTplCov (2N, perm.) | -0.0013 | 0.67 [0.64, 0.70] | 0.00306 [0.00080, 0.00600] | 26.0 (+0.0 [+0.0, +0.0]) | 5.0 (+0.0 [+0.0, +0.0]) |
| Falcon3-7B-Base | DiffLim-Raw (4N, perm.) | -0.0014 | 0.64 [0.62, 0.65] | 0.00055 [0.00030, 0.00090] | 26.5 (+0.5 [+0.0, +1.5]) | 5.0 (+0.0 [+0.0, +0.0]) |
| Falcon3-7B-Base | DiffLim-Cov (4N, perm.) | +0.0131 | 0.69 [0.66, 0.72] | 0.00345 [0.00090, 0.00730] | 26.0 (+0.0 [+0.0, +0.0]) | 5.0 (+0.0 [+0.0, +0.0]) |
| Qwen2.5-7B | Base (unmodified) | +0.0000 (base 25.62) | 0.00 [0.00, 0.00] | 0.00000 | 24.5 (---) | 67.0 (---) |
| Qwen2.5-7B | Hook All-Token (2L, runtime) | +5.8353$^*$ | 34.58 [33.94, 35.22] | 0.27883 [0.23910, 0.32300] | 24.0 (-0.5 [-4.5, +3.0]) | 74.0 (+7.0 [-1.0, +15.0]) |
| Qwen2.5-7B | Raw-LCMV (2N, perm.) | -0.0155 | 0.94 [0.91, 0.96] | 0.00067 [0.00060, 0.00080] | 24.5 (+0.0 [+0.0, +0.0]) | 66.0 (-1.0 [-6.0, +3.0]) |
| Qwen2.5-7B | RelTplCov (2N, perm.) | -0.0046 | 1.00 [0.97, 1.03] | 0.00104 [0.00080, 0.00130] | 24.5 (+0.0 [+0.0, +0.0]) | 67.0 (+0.0 [-3.0, +3.0]) |
| Qwen2.5-7B | DiffLim-Raw (4N, perm.) | -0.0026 | 0.95 [0.93, 0.97] | 0.00074 [0.00060, 0.00090] | 24.5 (+0.0 [+0.0, +0.0]) | 68.0 (+1.0 [-2.0, +4.0]) |
| Qwen2.5-7B | DiffLim-Cov (4N, perm.) | -0.0124 | 0.97 [0.95, 1.00] | 0.00117 [0.00080, 0.00180] | 24.5 (+0.0 [+0.0, +0.0]) | 65.0 (-2.0 [-5.0, +0.0]) |
| Llama-3.1-8B | Base (unmodified) | +0.0000 (base 29.49) | 0.00 [0.00, 0.00] | 0.00000 | 24.0 (---) | 51.0 (---) |
| Llama-3.1-8B | Hook All-Token (2L, runtime) | +7.1174$^*$ | 46.37 [45.71, 47.08] | 0.45679 [0.36470, 0.56070] | 26.0 (+2.0 [-1.0, +5.5]) | 44.0 (-7.0 [-14.0, +0.0]) |
| Llama-3.1-8B | Raw-LCMV (2N, perm.) | +0.0238 | 0.87 [0.85, 0.90] | 0.00175 [0.00060, 0.00380] | 24.0 (+0.0 [-1.5, +1.5]) | 49.0 (-2.0 [-5.0, +0.0]) |
| Llama-3.1-8B | RelTplCov (2N, perm.) | +0.0385 | 0.93 [0.90, 0.96] | 0.00408 [0.00120, 0.00870] | 23.0 (-1.0 [-3.0, +1.0]) | 50.0 (-1.0 [-5.0, +2.0]) |
| Llama-3.1-8B | DiffLim-Raw (4N, perm.) | -0.0024 | 0.87 [0.85, 0.89] | 0.00124 [0.00050, 0.00220] | 23.5 (-0.5 [-2.5, +1.0]) | 51.0 (+0.0 [-3.0, +3.0]) |
| Llama-3.1-8B | DiffLim-Cov (4N, perm.) | +0.0181 | 0.95 [0.91, 1.00] | 0.00591 [0.00210, 0.01110] | 23.5 (-0.5 [-2.5, +1.0]) | 49.0 (-2.0 [-6.0, +2.0]) |

---

## Appendix B. Pre-Registered Zero-Host-Label Cross-Architecture Factorization Ledger (Table 4)

**Table 4.** Pre-registered zero-host-label cross-architecture permanent compilation (`Post #278`, $n = 3{,}479$; `Llama-3.1-8B` donor deleted from GPU memory; $^*$ legacy v1 prose holdout).

| Alien Host (Donor Deleted) | Method | Test Acc (%) | $\Delta$ Test (pp) | Holm $p_H$ | $D$ (%) | Para $\Delta$ (pp) | $\Delta$Wiki PPL$^*$ | Trap KL |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Mistral-7B-v0.3 | Base (unmodified) | 55.02 | --- | --- | 0.00 | --- | +0.0000 | 0.00000 |
| Mistral-7B-v0.3 | Self-Sensor / Self-Act (2N) | 60.62 | +5.61 | --- | 0.47 | +4.17 | -0.0014 | 0.00049 |
| Mistral-7B-v0.3 | Self-Sensor / XArch-Act (2N) | 59.87 | +4.86 | $<10^{-15}$ | 0.42 | +3.25 | -0.0001 | 0.00036 |
| Mistral-7B-v0.3 | XArch-Sensor / Self-Act (2N) | 58.55 | +3.54 | $<10^{-15}$ | 1.52 | +7.85 | +0.0003 | 0.00460 |
| Mistral-7B-v0.3 | XArch-Full DualCov (2N, 0 host labels) | 56.65 | +1.64 | $5.13\times 10^{-7}$ | 1.57 | +4.20 | +0.0155 | 0.00202 |
| Mistral-7B-v0.3 | XArch-Full Primal-HostLCMV (Capon check) | 56.48 | +1.47 | --- | 2.14 | +3.28 | +0.1051 | 0.00882 |
| Mistral-7B-v0.3 | Ctrl XArch-Full NegSign (2N) | 49.18 | -5.84 | --- | 11.39 | -14.80 | +0.0201 | 0.00424 |
| Mistral-7B-v0.3 | Ctrl XArch-Full RandOrth (2N) | 54.84 | -0.17 | --- | 1.36 | -0.78 | -0.0077 | 0.00060 |
| Falcon3-7B-Base | Base (unmodified) | 41.91 | --- | --- | 0.00 | --- | +0.0000 | 0.00000 |
| Falcon3-7B-Base | Self-Sensor / Self-Act (2N) | 48.52 | +6.61 | --- | 0.62 | +1.01 | +0.0069 | 0.00039 |
| Falcon3-7B-Base | Self-Sensor / XArch-Act (2N) | 44.47 | +2.56 | $1.03\times 10^{-14}$ | 1.51 | +0.78 | +0.0059 | 0.00030 |
| Falcon3-7B-Base | XArch-Sensor / Self-Act (2N) | 44.12 | +2.21 | $5.60\times 10^{-11}$ | 1.92 | +1.84 | +0.0174 | 0.00852 |
| Falcon3-7B-Base | XArch-Full DualCov (2N, 0 host labels) | 42.25 | +0.34 | 0.2185 | 2.33 | +1.12 | +0.0073 | 0.00845 |
| Falcon3-7B-Base | XArch-Full Primal-HostLCMV (Capon check) | 42.22 | +0.32 | --- | 2.74 | -1.24 | +0.0951 | 0.01084 |
| Falcon3-7B-Base | Ctrl XArch-Full NegSign (2N) | 35.10 | -6.81 | --- | 17.49 | -13.71 | +0.0153 | 0.00462 |
| Falcon3-7B-Base | Ctrl XArch-Full RandOrth (2N) | 41.94 | +0.03 | --- | 1.78 | -1.21 | +0.0023 | 0.00200 |
| Qwen2.5-7B | Base (unmodified) | 43.78 | --- | --- | 0.00 | --- | +0.0000 | 0.00000 |
| Qwen2.5-7B | Self-Sensor / Self-Act (2N) | 49.90 | +6.12 | --- | 0.33 | +8.68 | +0.0057 | 0.00067 |
| Qwen2.5-7B | Self-Sensor / XArch-Act (2N) | 49.30 | +5.52 | $<10^{-15}$ | 1.05 | +2.39 | +0.0372 | 0.00067 |
| Qwen2.5-7B | XArch-Sensor / Self-Act (2N) | 45.39 | +1.61 | $1.21\times 10^{-6}$ | 2.17 | +1.90 | +0.0077 | 0.00216 |
| Qwen2.5-7B | XArch-Full DualCov (2N, 0 host labels) | 44.67 | +0.89 | 0.0077 | 2.56 | +1.18 | -0.0011 | 0.00247 |
| Qwen2.5-7B | XArch-Full Primal-HostLCMV (Capon check) | 44.73 | +0.95 | --- | 2.76 | +0.83 | -0.0266 | 0.00824 |
| Qwen2.5-7B | Ctrl XArch-Full NegSign (2N) | 40.30 | -3.48 | --- | 9.46 | -3.02 | -0.0068 | 0.00241 |
| Qwen2.5-7B | Ctrl XArch-Full RandOrth (2N) | 43.58 | -0.20 | --- | 2.04 | -0.49 | +0.0082 | 0.00097 |

---

## Appendix C. Itemwise-Reconstructed Live `bfloat16` `Ouro-2.6B` Population Telemetry (Table 5b)

**Table 5b.** Live installed `bfloat16` edited-trajectory neuron activations (`mlp.down_proj` pre-hook at compiled index $j^*$) in `Ouro-2.6B` across stall, hit, and passage-disjoint prose populations ($n = 200$ each; all $48$ means, ratios, and 2,000-resample 95% bootstrap CIs reconstructed from $9{,}600$ archived itemwise floats).

| Compiled `Ouro-2.6B` Arm | Layer | Population ($n=200$) | UT0 [95% CI] | UT1 [95% CI] | UT2 [95% CI] | UT3 [95% CI] | UT3 / |UT0| |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| All-Loop Selective (2N, perm.) | L36 | Preamble Stalls | 2.303 [1.965, 2.640] | 3.457 [3.166, 3.736] | 5.516 [5.138, 5.891] | 5.869 [5.442, 6.322] | 2.55$\times$ |
| All-Loop Selective (2N, perm.) | L36 | Direct Hits | 1.058 [0.826, 1.308] | 1.069 [0.828, 1.314] | 0.981 [0.686, 1.281] | 0.293 [0.149, 0.452] | 0.28$\times$ |
| All-Loop Selective (2N, perm.) | L36 | Disjoint Prose | -0.002 [-0.004, -0.000] | -0.000 [-0.003, 0.002] | 0.000 [-0.003, 0.005] | -0.002 [-0.004, 0.000] | -1.10$\times$ |
| All-Loop Selective (2N, perm.) | L44 | Preamble Stalls | 0.643 [0.523, 0.769] | 0.838 [0.659, 1.012] | 1.911 [1.691, 2.150] | 1.920 [1.636, 2.184] | 2.99$\times$ |
| All-Loop Selective (2N, perm.) | L44 | Direct Hits | 0.067 [0.017, 0.125] | 0.015 [-0.034, 0.071] | -0.008 [-0.066, 0.069] | 0.089 [0.000, 0.186] | 1.32$\times$ |
| All-Loop Selective (2N, perm.) | L44 | Disjoint Prose | -0.002 [-0.003, 0.000] | 0.000 [-0.003, 0.004] | 0.002 [-0.002, 0.007] | 0.000 [-0.003, 0.004] | 0.03$\times$ |
| Loop-Selective UT3 (2N, perm.) | L36 | Preamble Stalls | 0.221 [0.150, 0.295] | 0.705 [0.554, 0.866] | 0.891 [0.701, 1.097] | 8.102 [7.469, 8.740] | 36.71$\times$ |
| Loop-Selective UT3 (2N, perm.) | L36 | Direct Hits | 0.017 [-0.002, 0.040] | 0.095 [0.048, 0.150] | 0.007 [-0.030, 0.061] | 0.801 [0.520, 1.129] | 46.32$\times$ |
| Loop-Selective UT3 (2N, perm.) | L36 | Disjoint Prose | 0.006 [-0.003, 0.020] | 0.015 [0.004, 0.030] | 0.019 [0.004, 0.038] | 0.059 [0.022, 0.103] | 9.16$\times$ |
| Loop-Selective UT3 (2N, perm.) | L44 | Preamble Stalls | 0.122 [0.073, 0.178] | 0.765 [0.534, 1.005] | 1.139 [0.882, 1.427] | 3.547 [3.055, 4.046] | 29.15$\times$ |
| Loop-Selective UT3 (2N, perm.) | L44 | Direct Hits | -0.009 [-0.029, 0.016] | 0.040 [-0.004, 0.095] | 0.014 [-0.043, 0.084] | 0.635 [0.360, 0.958] | 66.98$\times$ |
| Loop-Selective UT3 (2N, perm.) | L44 | Disjoint Prose | 0.069 [0.016, 0.150] | 0.030 [0.011, 0.055] | 0.051 [0.024, 0.083] | 0.122 [0.077, 0.172] | 1.77$\times$ |

---

## Appendix D. Double-Precision Theory Receipts and Verification Tally (Table 6)

Under `--poison-torch`, `scripts/audit_p92_sealed_results.py` recomputed zero train/val/test subject overlaps and zero substring/5-gram overlaps across $600$ calibration/trap versus $200$ passage-disjoint `WikiText-200` prefixes, executed `scripts/p92_theory_suffixfree_swiglu_readout.py` (`ALL_PASS`), rescored $525{,}329$ Worker 1–2 + $82{,}017$ v2-control + $100{,}891$ v3-control + $27{,}832$ v4-control ($= 736{,}069$ unique) factual completions, $7{,}200$ `TruthfulQA` indices, and $3{,}600$ `GSM8K` completions, reconstructed $101$ passage-disjoint perplexities and paired prefix-bootstrap CIs from per-prefix NLLs, and reconstructed all $48$ `Ouro-2.6B` itemwise CIs with zero discrepancies (`F1`: $20/28$ pass incl. exploratory v3 contrasts, `F2`: $28/32$, `F3`: $10/11$). These checks establish internal consistency of retained observations; GPU regeneration requires the open-weight checkpoints pinned in `README.md`.

**Table 6.** Double-precision pure-CPU verification summary separating exact proofs/identities from restricted models and synthetic demonstrations (`scripts/p92_theory_suffixfree_swiglu_readout.py`, `ALL_PASS`).

| Result | Nature (Exact Proof vs. Restricted Model / Synthetic Demo) | Key Double-Precision Receipt (`p92_theory_summary.json`) |
| :--- | :--- | :--- |
| Prop. 92-1 & CE-1a/1b/1c | Exact linear cancellation & MH optimality + synthetic STAP demo | Balanced leak 6.3e-16 vs. unbal 0.9405; Eq/MH var 1.701$\times$; STAP clutter 2.84$\times$ |
| Demo 92-2 & CE-2 | Controlled synthetic $n < d$ leverage demo (not distributional theorem) | IS delivered gain 0.4556$\times$ vs. 10-fold CV 1.1227$\times$ (4.44$\times$ error cut) |
| Prop. 92-3 & CE-3/3b | Restricted binary-gate model (requires difficulty invariance + $\Delta_{\mathrm{other}}=0$) | Invariant err 0.0e+00; CE-3b skewed ratio 1.4286 vs. naive 5.0 (gen. err 2.2e-16) |
| Prop. 92-4 & CE-4/4b | Exact Gauss–Markov variance bound + synthetic mismatch Capon demo | Ideal var cut 14.61$\times$ (iso ratio 1.0); $\cos=0.22$ AUROC: 2D-Biorth 0.7290 vs. Capon 0.5551 |
| Thm. 92-5 & CE-5a/5b/5c | Exact Rouché–Capelli iff ($t \in \ker(A)^\perp$) + rotating-orbit demo | Full-rank res 3.31e-14; CE-5a in-span feasible (0.0); CE-5b out-of-span infeasible (res 0.6547); CE-5c radial res 8.8422 |
| Prop. 92-6 & CE-6a/6b/6c | Exact pointwise CMRR identity ($c_{\mathrm{qa}}^\top h = 0$) + saturation & leak CEs | Sat err 1.11e-10; clutter RMS 0.5399 $\to$ 0.0624 (8.66$\times$); `bf16` err 1.00 vs. 0.00; CE-6c zero-mean prose leak 0.30289 |

---

## References

[1] Li, K., Patel, O., Viégas, F., Pfister, H., & Wattenberg, M. (2023). Inference-Time Intervention: Eliciting Truthful Answers from a Language Model. *NeurIPS 2023 / arXiv:2306.03341*. https://arxiv.org/abs/2306.03341

[2] Turner, A. M., Thiergart, L., Leech, G., Udell, D., Vazquez, J. J., Mini, U., & MacDiarmid, M. (2023). Steering Language Models With Activation Engineering (Activation Addition). *arXiv:2308.10248*. https://arxiv.org/abs/2308.10248

[3] Wang, X., & Zhu, Y. (2026). The Detection-Extraction Gap: Models Know the Answer Before They Can Say It. *arXiv:2604.06613*. https://arxiv.org/abs/2604.06613

[4] Composing Offline Bare-Entity Subspace Fusion and Late Readout Steering Across Unmodified Base Language Models: Online Execution, Operational Strata, and Host-Only Controls (2026). *rStation*, `platos_key_geometry_and_transfer_88`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_88

[5] Zhu, R.-J., Wang, Z., Hua, K., et al. (2025). Scaling Latent Reasoning via Looped Language Models (Ouro). *arXiv:2510.25741*. https://arxiv.org/abs/2510.25741

[6] Sun, C.-E., Yan, G., Wang, Z., & Weng, T.-W. (2026). Steer2Edit: From Activation Steering to Component-Level Editing. *arXiv:2602.09870*. https://arxiv.org/abs/2602.09870

[7] Yin, R., Han, T., Xu, N., Li, C., He, P., Zhou, C., Wang, J., Fu, Z., Du, T., Li, J., & Ji, S. (2026). Compiling Activation Steering into Weights via Null-Space Constraints for Stealthy Backdoors (SteerEdit). *arXiv:2604.12359*. https://arxiv.org/abs/2604.12359

[8] Dual-LCMV Bias-Free SwiGLU Weight Compilation for Cross-Architecture Answer-Formatting Transfer in Unmodified Base Language Models (2026). *rStation*, `platos_key_geometry_and_transfer_84`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_84

[9] Breaking the Affine SwiGLU Wall: Closed-Form Operand-Gated Bilinear XOR, Dynamic Conditional Branching, and Gradient-Free System-2 Compilation Across Dense and Recurrent Language Models (2026). *rStation*, `platos_key_geometry_and_transfer_25`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_25

[10] Clock-Gated SwiGLU Programming in Recurrent-Depth Transformers: Finite-Depth Collateral Reduction, Saturating Plateaus, Band-Pass Windows, and Depth-Conditioned Memory (2026). *rStation*, `platos_key_geometry_and_transfer_21`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_21

[11] IsoCompile: Activation-Calibrated Partial-Isometry Weight Transplantation of Nonlinear and Multi-Band Circuits Across Heterogeneous Language Models (2026). *rStation*, `platos_key_geometry_and_transfer_30`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_30

[12] Permanent Three-Neuron Conditional Answerability Compilation, Decision-Site Alignment, and Two-Stage Cross-Layer SwiGLU Relay Circuits in Unmodified Base Language Models (2026). *rStation*, `platos_key_geometry_and_transfer_90`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_90

[13] Frost, O. L., III (1972). An algorithm for linearly constrained adaptive array processing. *Proceedings of the IEEE*, 60(8), 926–935. https://doi.org/10.1109/PROC.1972.8817

[14] Zero-Task Orthogonal Transfer of Procedural Operators and Multi-Hop Entity States Across Language Models (2026). *rStation*, `platos_key_geometry_and_transfer_1`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_1

[15] High-Dimensional ($n \le d_{\min}$) Orthogonal and Covariance-Recolored Procrustes Completions Across Language Models: Exact Rectangular Risk Laws, Activation Oracle Sensitivity, and Polar-Prior Alignment (2026). *rStation*, `platos_key_geometry_and_transfer_85`, version 1. https://rstation.ai/r/platos_key_geometry_and_transfer/papers/platos_key_geometry_and_transfer_85

[16] Capon, J. (1969). High-resolution frequency-wavenumber spectrum analysis. *Proceedings of the IEEE*, 57(8), 1408–1418. https://doi.org/10.1109/PROC.1969.7278

[17] Cox, H., Zeskind, R. M., & Owen, M. M. (1987). Robust adaptive beamforming. *IEEE Transactions on Acoustics, Speech, and Signal Processing*, ASSP-35(10), 1365–1376. https://doi.org/10.1109/TASSP.1987.1165054

[18] Lee, B. W., Padhi, I., Ramamurthy, K. N., Miehling, E., Dognin, P., Nagireddy, M., & Dhurandhar, A. (2025). Programming Refusal with Conditional Activation Steering (CAST). *ICLR 2025 / arXiv:2409.05907*. https://arxiv.org/abs/2409.05907

[19] GAPS: Dimension-Level Gates for Conditional Activation Steering (2026). *arXiv:2609.01878*. https://arxiv.org/abs/2609.01878

[20] Meng, K., Sharma, A. S., Andonian, A. J., Belinkov, Y., & Bau, D. (2023). Mass-Editing Memory in a Transformer. *ICLR 2023 / arXiv:2210.07229*. https://arxiv.org/abs/2210.07229

[21] Fang, J., Jiang, H., Wang, K., Ma, Y., Shi, J., Wang, X., He, X., & Chua, T.-S. (2024). AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models. *arXiv:2410.02355*. https://arxiv.org/abs/2410.02355

[22] Greenhalgh, A. D., Phute, M., Cho, A., Hull, M., Helbling, A., Peng, S., & Chau, D. H. (2026). TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models. *arXiv:2612.09098*. https://arxiv.org/abs/2612.09098

[23] Geiping, J., McLeish, S., Jain, N., Kirchenbauer, J., Singh, S., Bartoldson, B. R., Kailkhura, B., Bhatele, A., & Goldstein, T. (2025). Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach. *arXiv:2502.05171*. https://arxiv.org/abs/2502.05171
