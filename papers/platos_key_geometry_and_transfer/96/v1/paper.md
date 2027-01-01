# Low-Overlap Parallel-Branch Multiplexing, Linear Cross-Branch Delta Translation, and Pure-SSM Terminal Gain-Spike Collapse

## 1. Introduction

Parallel hybrid language models—exemplified by Falcon-H1 [1] and Hymba [2]—compute a constant-memory selective state-space branch (Mamba-2 [3]) and a variable-memory softmax attention branch side by side from the same normalized residual input, then sum both outputs back into a shared residual stream:

$$h^{(\ell)'} = h^{(\ell)} + m^{(\ell)}\!\bigl(\mathrm{LN}(h^{(\ell)})\bigr) + a^{(\ell)}\!\bigl(\mathrm{LN}(h^{(\ell)})\bigr).$$

Recent split-prefill and crossed-cache studies in Falcon-H1 established a macro-level division of labor between these parallel memories: Afendulev et al. [4] introduced crossed-cache interventions showing that attention dominates factual recall while recurrence governs global control, and subsequent parallel memory-duel experiments localized conditional counterfactual switchability from Mamba-2 states to early layers during active pre-document composition [5]. Parallel investigations of pure selective state-space models (SSMs) have likewise examined recurrent state capacity, background subtraction, severe final-state anisotropy, and sharp terminal drops in effective rank [5], [6], [7], [8], [9], [10], [11]. Yet two concrete mechanistic questions remain open: how do concurrent Mamba-2 and attention branches avoid colliding inside an additive residual stream while sharing causally accessible entity signals, and what exact algebraic mechanism drives the abrupt final-layer rank drop in pure SSMs?

This paper investigates both questions empirically across seven checkpoints spanning three architectural paradigms—three parallel hybrids (`Falcon-H1-1.5B-Instruct`, `Falcon-H1-0.5B-Instruct`, and pretraining-only `Falcon-H1-0.5B-Base` [1]), two dense sequential Transformers (`Falcon3-7B-Base` and `Qwen2.5-7B-Instruct`), and two independent 64-layer pure SSMs (`Falcon-Mamba-7B-Instruct` [8] and `Mamba-2.8B-HF` [9])—paired with exact linear-algebraic and diagonal-scaling analyses.

We focus our contribution narrowly on four verified empirical and analytical findings:

1. **Low-Overlap Parallel-Branch Geometry vs. Anti-Correlated Sequential Transformers (Section 4.1).** On zero-overlap WikiText-2, all three parallel hybrids—including pretraining-only `Falcon-H1-0.5B-Base`—exhibit near-zero ambient branch cosine ($+0.020$ to $+0.026$) and low cross-branch top-32 variance capture ($4.23\%$–$4.55\%$, $5.6\times$–$7.5\times$ below each branch's own top-32 variance capture of $25.7\%$–$47.4\%$ and $1.35\times$–$2.9\times$ the random-orientation expectation $32/d$). By contrast, sequential `Attn -> MLP` blocks in both dense Transformers exhibit strong negative residual anti-correlation ($\cos = -0.083$ to $-0.135$) and cross-branch top-32 overlap ($11.04\%$–$12.16\%$) reaching $10.8\times$–$13.6\times$ random expectation ($32/d = 0.89\%$–$1.04\%$). High round-trip reconstruction errors ($0.930$–$0.936$ on WikiText-2; $0.669$–$0.749$ on lookup deltas) and moderate linear CKA ($0.255$–$0.417$ [12]) show that parallel branches do **not** form a full-space invertible isomorphism; rather, they occupy low-overlap subspaces that share causally transferable linear components.
2. **Per-Layer Rank-$r$ Subspace Dissociation & Entity/Template-Disjoint Linear Delta Translation (Sections 4.2–4.3).** Across 9,900 archived untruncated generations independently rescored with zero mismatches (7,020 from a cryptographically pre-registered prompt-disjoint confirmation suite verifying 8/8 frozen SHA-256 digests, plus 2,880 from follow-up discriminator controls), projecting out just $r = 8$ Mamba-2 directions per early layer ($0.39\%$ of ambient width) in `Falcon-H1-1.5B-Instruct` removes Mamba-2's entire $+5.16$-bit counterfactual log-odds shift ($p_W = 2.70 \times 10^{-11}$), while retaining only $r = 8$–$64$ Mamba-2 directions preserves $100\%$ of the shift against norm-matched attention and random subspace controls. Translating Mamba-2's counterfactual delta into attention's branch via ridge maps $W_{M\to A}$ amplifies override from $6.7\%$ to $98.3\%$ on balanced lookup duels against strictly map- and band-matched random rotations ($3.3\%$, $p_{\mathrm{Holm}} \le 3.33 \times 10^{-16}$), drives $85.0\%$ vs. $0.0\%$ override under a **true unclamped attention-only** intervention on an intact cache ($p_{\mathrm{Holm}} = 1.95 \times 10^{-14}$), and generalizes with **0% entity, category, and template overlap** from natural-prose stories to unseen lookup tables ($80.0\%$–$83.3\%$ vs. $0.0\%$, $p_{\mathrm{Holm}} \le 1.35 \times 10^{-13}$) and from lookup tables to unseen prose templates ($48.3\%$ vs. $13.3\%$, $p_{\mathrm{Holm}} = 9.54 \times 10^{-6}$). All-layer translation replicates against band-matched random controls in 36-layer `Falcon-H1-0.5B-Instruct` (both domains, $p_{\mathrm{Holm}} \le 2.93 \times 10^{-3}$) and pretraining-only `Falcon-H1-0.5B-Base` ($28.3\%$ vs. $10.0\%$, $p_{\mathrm{Holm}} = 4.88 \times 10^{-3}$).
3. **Complete Eviction Controls & Controlled Same-Domain Framing-Anchor Isolation (Section 4.4).** Under full prefix KV eviction (`Keep_SSM_Evict_KV`), adding complete no-prosthesis and random-prosthesis counterfactual baselines demonstrates candidly that an offline WikiText-2 plus cross-domain prosthesis adds **no** binary counterfactual gain over eviction alone on natural prose ($30.0\%$ vs. $28.3\%$ no-prosthesis and $30.0\%$ random, $p_{\mathrm{Holm}} = 1.00$). Isolating the lookup-eviction collapse within Domain A—holding all facts, row counts, wording, and queries strictly fixed—restoring only the pre-fact framing anchor KV (`Record:\nProject X`, carrying zero city information as verified by `KeepAnchor_ZeroSSM = 15.0%` chance) lifts native retrieval from $1.7\%$ to $41.7\%$ ($p_{\mathrm{Holm}} = 1.43 \times 10^{-6}$), and adding cross-domain $W_{M\to A}$ online translation further lifts retrieval to $88.3\%$ Orig ($+46.6$ pp over both native and matched random controls, $p_{\mathrm{Holm}} = 1.04 \times 10^{-7}$) and $83.3\%$ CF under a counterfactual SSM state ($+18.69$ bits, $p_{\mathrm{Holm}} = 7.11 \times 10^{-14}$).
4. **Exact Sufficient Conditions & Two-Family Verification of Pure-SSM Terminal Gain-Spike Collapse (Sections 2.3, 4.5).** We prove exact conditions separating uncentered pairwise-cosine collapse (requiring **same-sign concentration** $p_+ \to 1$ or $0$, not merely nonzero mean—verified against an explicit mixed-sign counterexample) from centered effective-rank [13] collapse (requiring **post-gain variance dominance**, whereas post-RMSNorm constant channels leave centered rank identically invariant). Runtime-verified layer probing across `Falcon-Mamba-7B-Instruct` and `Mamba-2.8B-HF` splits the terminal cliff into a modest final-mixer contraction followed by an invertible `norm_f` gain-spike plunge whose severity tracks empirical post-gain variance dominance ($5.9\% \to 75.7\%$ in `Falcon-Mamba-7B`, `erank` $62.6 \to 5.48 \to 73.9$ under $D_g^{-1}$; $3.9\% \to 27.2\%$ in `Mamba-2.8B`, `erank` $44.8 \to 16.50 \to 76.8$), with top-3 same-sign fractions up to $99.7\%$ and $97.6\%$.

---

## 2. Analytical Reference Models and Exact Boundary Counterexamples

To distinguish proved algebraic properties from empirical checkpoint behavior, we formulate three compact linear-algebraic and diagonal-scaling propositions on idealized models and verify every identity and boundary counterexample (`CE-1A` through `CE-3D`) in `float64` in `code/verify_track87_theory_v2.py`.

### Proposition 1 (Idealized Orthogonal-Subspace Multiplexing and Partial-Component Transfer)
Let $U_M, U_A, U_{M,\mathrm{priv}}, U_{A,\mathrm{priv}} \in \mathbb{R}^{d \times k}$ ($4k \le d$) be mutually orthonormal column blocks ($U_i^\top U_j = \delta_{ij} I_k$).
1. **(a) Exact Shared-Payload Reference:** If two parallel branches encode a common centered latent matrix $Z \in \mathbb{R}^{n \times k}$ ($\mathrm{rank}(Z) = k$) via $\Delta M = Z U_M^\top$ and $\Delta A = Z U_A^\top$, then every row satisfies $\cos(\Delta M_i, \Delta A_i) = 0$, cross-subspace energy capture $\|\Delta M U_A\|_F^2 / \|\Delta M\|_F^2 = 0$, linear $\mathrm{CKA}(\Delta M, \Delta A) = 1$, the rank-$k$ translators $W_{M\to A} = U_M U_A^\top$ and $W_{A\to M} = U_A U_M^\top$ satisfy $\Delta M W_{M\to A} = \Delta A$ and $\Delta A W_{A\to M} = \Delta M$, and projecting $\Delta M$ onto $\mathrm{col}(U_M)$ or orthogonally to $\mathrm{col}(U_A)$ preserves $100\%$ of its energy.
2. **(b) Partial-Component Transfer Without Full-Space Invertibility:** If each branch adds an independent private centered component, $\Delta M_{\mathrm{part}} = Z U_M^\top + \gamma Z_{M,\mathrm{priv}} U_{M,\mathrm{priv}}^\top$ and $\Delta A_{\mathrm{part}} = Z U_A^\top + \gamma Z_{A,\mathrm{priv}} U_{A,\mathrm{priv}}^\top$ ($\gamma > 0$), then the rank-$k$ translator $W_{M\to A} = U_M U_A^\top$ still recovers the shared component $Z$ inside $\mathrm{col}(U_A)$ with zero distortion ($(\Delta M_{\mathrm{part}} W_{M\to A}) U_A = Z$), while ambient linear CKA drops strictly below $1$ and round-trip relative reconstruction error $\|\Delta M_{\mathrm{part}} W_{M\to A} W_{A\to M} - \Delta M_{\mathrm{part}}\|_F / \|\Delta M_{\mathrm{part}}\|_F = \gamma \|Z_{M,\mathrm{priv}}\|_F / \|\Delta M_{\mathrm{part}}\|_F > 0$ remains bounded away from zero.

*Proof sketch.* Mutual orthonormality gives $U_M^\top U_A = 0$, $U_M^\top U_{M,\mathrm{priv}} = 0$, and $W_{M\to A} W_{A\to M} = U_M U_M^\top$. Thus $\Delta M_{\mathrm{part}} W_{M\to A} = Z U_A^\top$ recovers the shared signal exactly while annihilating $\gamma Z_{M,\mathrm{priv}} U_{M,\mathrm{priv}}^\top$, leaving non-vanishing round-trip error whenever $\gamma > 0$. $\square$

*Numerical verification & counterexamples (`d=128, k=16, n=200`):* Part (a) yields $|\cos| < 10^{-18}$, capture $< 10^{-31}$, $\mathrm{CKA} = 1.0$, and translation error $< 2.5 \times 10^{-14}$. At $\gamma = 1.2$, Part (b) yields $\mathrm{CKA} = 0.4025$ and round-trip error $0.7736$ alongside shared-component recovery error $5.14 \times 10^{-16}$, illustrating why strong causal delta steering coexists with moderate CKA and large round-trip error in live hybrids. Counterexamples verify necessity: **`CE-1A`** (shared frame $U_M = U_A$) gives $\cos = 1.0$ and capture $= 1.0$; **`CE-1B`** (independent $Z_M \perp Z_A$) yields $\mathrm{CKA} = 0.080$ and held-out translation cosine $0.037$; **`CE-1C`** (skewed overlap $U_{A,\rho} = \rho U_M + \sqrt{1-\rho^2}\,U_A$ at $\rho = 0.6$) yields $\cos = 0.600$ and capture $= \rho^2 = 0.360$.

### Proposition 2 (Bidirectional Linear Delta Translation and $O(k/d)$ Random-Orthogonal Vanishing)
Under the orthonormal frame $(U_M, U_A)$ of Proposition 1(a), consider an idealized linear dual-channel readout $w = U_M b_M + U_A b_A$ with $b_M, b_A \in \mathbb{R}_{>0}^k$ and $\sum_j b_{A,j} > \sum_j b_{M,j}$. Let $z_{\mathrm{orig}} = -\mathbf{1}_k$, $z_{\mathrm{cf}} = +\mathbf{1}_k$, $h_{\mathrm{intact}} = U_M z_{\mathrm{orig}} + U_A z_{\mathrm{orig}}$, $h_{\mathrm{duel}} = U_M z_{\mathrm{cf}} + U_A z_{\mathrm{orig}}$, $\delta_M = U_M(z_{\mathrm{cf}} - z_{\mathrm{orig}})$, and $\delta_A = U_A(z_{\mathrm{cf}} - z_{\mathrm{orig}})$. Then:
1. $m_{\mathrm{duel}} = w^\top h_{\mathrm{duel}} = \sum_j (b_{M,j} - b_{A,j}) < 0$, whereas translating $\delta_M$ into $U_A$ yields $h_{\mathrm{both}} = h_{\mathrm{duel}} + W_{M\to A}^\top \delta_M$ with margin $m_{\mathrm{both}} = \sum_j (b_{M,j} + b_{A,j}) > 0$ (net shift $+2\sum_j b_{A,j}$).
2. Translating onto $h_{\mathrm{intact}}$ yields $m_{\mathrm{rot\_only}} = \sum_j (b_{A,j} - b_{M,j}) > 0$ in the forward direction and shifts the margin by $+2\sum_j b_{M,j}$ in the reverse direction ($W_{A\to M}^\top \delta_A$).
3. Replacing $W_{M\to A}$ with a matched-norm Haar-random orthogonal map $Q_{\mathrm{rand}} \sim \mathrm{Haar}(O(d))$ yields expected subspace capture $\mathbb{E}[\|U_A^\top Q_{\mathrm{rand}} u\|_2^2] = k/d$ for any fixed unit vector $u \in \mathbb{R}^d$.

*Numerical verification & counterexamples:* At $k=16, b_M=0.45\mathbf{1}_k, b_A=0.55\mathbf{1}_k$, margins match exact formulas ($-16.0, -1.6, +1.6, +16.0, -1.6$); 400 Haar draws at $(d=256, k=8)$ yield $0.03256$ vs. $k/d = 0.03125$. **`CE-2A`** ($b_A = 0$) gives $0.0$ forward translation gain; **`CE-2B`** ($d = 2k = 8$) leaks $0.5029 \approx 0.50$ of random-rotation energy into $U_A$.

### Proposition 3 (Blind Prosthesis Shrinkage and Exact Diagonal RMSNorm Gain-Spike Conditions)
1. **(a) Blind Prosthesis Shrinkage:** If an offline linear map produces $\hat{W}^\top \Delta M = \rho \Delta A + \varepsilon$ for unit-variance target $\Delta A$ and orthogonal noise $\mathbb{E}[\|\varepsilon\|_2^2] = \sigma_e^2$ ($\mathbb{E}[\Delta A^\top \varepsilon] = 0$), then $\mathrm{MSE}(\alpha) = (1 - \alpha\rho)^2 + \alpha^2\sigma_e^2$ is uniquely minimized at $\alpha^* = \rho / (\rho^2 + \sigma_e^2)$ with $\mathrm{MSE}(\alpha^*) = \sigma_e^2 / (\rho^2 + \sigma_e^2) < 1$ whenever $\rho > 0$, whereas $\rho = 0$ (`CE-3A`) gives $\alpha^* = 0$ ($\mathrm{MSE}(0.5) = 1.0506 > 1$ at $\sigma_e = 0.45$).
2. **(b) Exact Sufficient Conditions for Diagonal RMSNorm Gain-Spike Collapse & Exact Inversion:** Let $U \in \mathbb{R}^{n \times d}$ denote row-wise RMS-normalized hidden states ($\frac{1}{d}\|u_i\|_2^2 = 1$) and $H_{\mathrm{post}} = U D_g$ with positive diagonal gains $D_g = \mathrm{diag}(g_1, \dots, g_d)$.
   - **(i) Sign-Consistency Law for Uncentered Pairwise Cosine:** Suppose a single dominant channel $c=1$ satisfies $u_{i,1} \neq 0$ for all $i$ with $n_+$ positive and $n_- = n - n_+$ negative entries ($p_+ = n_+/n$), while $g_1 \to \infty$ with finite fixed $g_{2..d}$. Then for every pair $i \neq j$, $\cos(D_g u_i, D_g u_j) \to \mathrm{sign}(u_{i,1})\,\mathrm{sign}(u_{j,1})$, giving the exact limit:
     $$\lim_{g_1 \to \infty} \frac{1}{n(n-1)} \sum_{i \neq j} \cos(D_g u_i, D_g u_j) = \frac{(n_+ - n_-)^2 - n}{n(n-1)}.$$
     Hence uncentered pairwise cosine approaches $1$ if and only if the amplified channel is **sign-consistent** ($p_+ \to 1$ or $p_+ \to 0$). A nonzero mean alone is **insufficient**: in counterexample **`CE-3D`** ($n=4, d=64$, $u_{\cdot, 2..64} = 1$, $u_{\cdot, 1} = [1, 1, 1, -1]$ with mean $+0.5 \neq 0$), $(n_+ - n_-)^2 - n = 4 - 4 = 0$, giving mean off-diagonal cosine $0.000063$ at $g_1 = 1000$ and $6.3 \times 10^{-11}$ at $g_1 = 10^6$.
   - **(ii) Post-Gain Variance-Dominance Law for Centered Effective Rank:** Let $v_j = g_j^2\,\mathrm{Var}(u_{\cdot, j})$ denote the post-gain variance of coordinate $j$, and let $S \subset \{1, \dots, d\}$ be a set of $|S| = m$ spiked channels capturing total post-gain variance fraction $1 - \delta = \sum_{c \in S} v_c / \sum_{j=1}^d v_j$. Because the centered covariance $\Sigma_{\mathrm{post}} = D_g \Sigma_U D_g$ has trace $\sum_j v_j$ and its projection onto $S^\perp$ has trace $\delta \sum_j v_j$, by Ky Fan / Weyl interlacing the bottom $d - m$ eigenvalues sum to at most $\delta \sum_j v_j$. Hence as $\delta \to 0$ (asymptotic post-gain variance dominance), the spectral entropy concentrates on at most $m$ eigenvalues and $\mathrm{erank}(H_{\mathrm{post}}) \le \exp\bigl((1-\delta)\log m + \delta \log(d-m) + h_2(\delta)\bigr) \to m$. Conversely, if coordinate $c$ is constant **after** row RMS normalization ($\mathrm{Var}(u_{\cdot, c}) = 0$), then $v_c = g_c^2 \cdot 0 = 0$ identically for **every** finite gain $g_c > 0$, leaving centered $\mathrm{erank}(H_{\mathrm{post}})$ identically unchanged (`CE-3C`: exact `erank` difference $0.0$ while uncentered pairwise cosine surges to $0.9685$ under `Falcon-Mamba-7B` gains!).
   - **(iii) Exact Gain Inversion:** Multiplying $H_{\mathrm{post}}$ by $D_g^{-1}$ recovers $U$—and therefore pre-gain unit-RMS effective rank and pairwise cosine—identically (numerical error $< 10^{-10}$; uniform gain $g \equiv 1$ preserves rank, `CE-3B`).

---

## 3. Models, Benchmarks, Controls, and Verification Architecture

### 3.1 Models and Provenance
We evaluate seven local checkpoints in `bfloat16` (PyTorch `2.8.0+cu126`, Transformers `4.55.4`, SciPy `1.16.1`, NumPy `2.2.6`) using explicit 4D lower-triangular causal attention masks and immutable cache cloning enforcing exact sequence-length assertions before and after every step (Table 1; full config, tokenizer, and `.safetensors` shard SHA-256 digests archived in `results/track87_preregistration.json`).

| Model | Paradigm | Layers | Width $d$ | Vocab | Config SHA-256 (12c) | Weight Shards |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Falcon-H1-1.5B-Instruct | Parallel Hybrid (Instruct) | 24 | 2048 | 65,537 | `2473f5e02854` | 1 |
| Falcon-H1-0.5B-Instruct | Parallel Hybrid (Instruct) | 36 | 1024 | 32,784 | `73d036cc5e36` | 1 |
| Falcon-H1-0.5B-Base | Parallel Hybrid (Base) | 36 | 1024 | 32,784 | `73d036cc5e36` | 1 |
| Falcon3-7B-Base | Dense Transformer (Base) | 28 | 3072 | 131,072 | `5e9612ae5bb5` | 4 |
| Qwen2.5-7B-Instruct | Dense Transformer (Instruct) | 28 | 3584 | 152,064 | `7463bb0ea783` | 4 |
| Falcon-Mamba-7B-Instruct | Pure SSM (Instruct) | 64 | 4096 | 65,024 | `b588a09876a4` | 3 |
| Mamba-2.8B-HF | Pure SSM (Base) | 64 | 2560 | 50,280 | `ec7f74c5f322` | 3 |

*Table 1. Evaluated checkpoints across parallel hybrid, dense sequential Transformer, and pure selective SSM families. All architectural fields and SHA-256 hashes are collected programmatically.*

### 3.2 Calibration Splits, Prompt-Disjoint vs. Entity/Template-Disjoint Benchmarks, and Controls
We strictly distinguish three data regimes:

1. **Zero-Overlap Unsupervised WikiText-2 (`WT2`).** Paragraphs from `wikitext-2-raw-v1` (`train`) are filtered programmatically to exclude all 119 city, project, protagonist, and target words from our evaluation pools (`0` word overlap). We extract 96 fixed 110-token chunks (50-token prefix + 60-token suffix; 76 train / 20 validation), logging both raw activations and prefix-swapped deltas.
2. **Pre-Registered Prompt-Disjoint Dual-Domain Suite (`N = 60` test per domain; Post `#290`).**
   - *Domain A (Balanced 6-Row Lookup Duels):* Binds a project to an original or counterfactual city (`Record:\nProject X is assigned the City C.`), followed by a 6-row table (`For City C_r, the Type is T_r.`) and query (`Summary: Project X is assigned the Type`), with 10 episodes per gold row (`6` semantic categories, single-token words across both `65k` and `32k` vocabularies, exact equal original/counterfactual token lengths, `N = 30` calibration).
   - *Domain B (Templated Natural-Prose Narrative QA):* Embeds 4 city-to-target facts inside 6 fixed natural-prose story templates (transit diary, museum vault, wildlife fieldbook, foundry manifest, market pantry, banner chronicle) with 15 episodes per slot and zero table syntax (`N = 24` calibration).
   - *Exact Scope Note:* This pre-registered suite enforces **disjoint complete prompts** between calibration and test while sharing the underlying city, project/protagonist, category, and 6-template pools.
3. **Strict 0%-Entity, 0%-Category, and 0%-Template Disjoint Generalization Suite (`N = 60` per domain).** To directly test generalization beyond shared entities, target vocabularies, and prose templates, we partition all lexical and structural resources into strictly disjoint halves (programmatically asserted `0` word overlap and `0` template overlap):
   - *Calibration pool:* 6 cities (`Paris, Berlin, London, Rome, Boston, Chicago`), first 12 projects/protagonists, 3 categories (`Vehicle, Object, Animal`), and 3 Domain B templates (`transit_diary, museum_vault, wildlife_fieldbook`).
   - *Test pool:* 6 unseen cities (`Seattle, Toronto, York, Kent, Rio, Bern`), last 12 projects/protagonists, 3 unseen categories (`Material, Food, Color`), and 3 unseen Domain B templates (`foundry_manifest, market_pantry, banner_chronicle`).

**Supervision Accounting & Interventions.** All linear maps $W_{M\to A}, W_{A\to M} \in \mathbb{R}^{d \times d}$ use centered multi-output ridge regression with trace-normalized regularization $\lambda\,\mathrm{tr}(X_c^\top X_c)/d$ over $\lambda \in \{10^{-3}, 10^{-2}, 10^{-1}, 1.0, 5.0\}$, selecting $\lambda$ strictly by validation activation $R^2$ on a 75/25 split of calibration activations (zero task answer labels). In `Falcon-H1`, we construct immutable prefix caches $c_{\mathrm{orig}}, c_{\mathrm{cf}}$, build duel caches swapping Mamba-2 (`DUEL_CF_SSM`) or attention KV (`DUEL_CF_KV`), apply layerwise interventions during `doc_bridge` in either the early third (`L0..7` for 24L; `L0..11` for 36L) or all layers, and run unconstrained greedy decoding (`max_new = 8`) alongside exact continuous first-token counterfactual log-odds margin $\Delta\mathrm{Bits} = \log_2 p(\text{CF}) - \log_2 p(\text{Orig})$ and Shannon output entropy $H(\hat{p})$. Crucially, we evaluate **both** a true unclamped attention-only intervention (`InDom_RotM2A_Unclamped_Early`, leaving `m_out` free to evolve naturally on the intact cache) and the clamped-Mamba variant (`InDom_RotM2A_ClampedM_Early`, clamping `m_out = mo_g`) plus `ClampM_Only_Early`, and pair every linear translation arm with a **strictly map-matched and layer-band-matched Haar random orthogonal control** (`RandRot_InDom_Early`, `RandRot_InDom_All`, `RandRot_XDom_Early`, `RandRot_XDom_All`, `RandRot_Unclamped_Early`).

**Scoring, Inference, and Reproducibility Audit.** Every archived raw generation is scored by first-pool-word match (`subem`) and strict first content word (`strict_first_word`, ignoring leading articles/copulas). Paired binary comparisons use exact two-sided McNemar tests with Holm–Bonferroni correction ($p_{\mathrm{Holm}}$ for the 24 pre-registered hypotheses sealed prior to execution in Post `#290` plus pre-execution VRAM-offload addendum `RsT7O3dRq1ImVYrj`; $p_{\mathrm{Holm,v2}}$ for the 24 follow-up discriminator contrasts) alongside valid Newcombe–Wilson Method 10 paired-difference 95% CIs [14] (and conservative exact bounds $2p_{10}^{\mathrm{low}}-1$ at extreme $n_{01}=0$ splits); continuous margins use two-sided Wilcoxon signed-rank tests ($p_W$). Offline PyTorch-free auditing (`verify_paper79_v2_receipts.py`) verifies **8/8** untouched Post `#290` frozen SHA-256 digests and independently rescores **9,900/9,900** raw generations (`7,020` pre-registered + `2,880` follow-up discriminators) with **0 mismatches**.

---

## 4. Empirical Results

### 4.1 Low-Overlap Parallel Hybrids vs. Anti-Correlated Dense Transformers

Figure 1 and Table 2 contrast all three parallel hybrids against both dense sequential Transformers on zero-overlap WikiText-2, explicitly pairing cross-branch overlap with each branch's **own** top-32 variance capture, the exact random-subspace expectation $32/d$ (and empirical Haar random capture), linear CKA, and round-trip relative reconstruction error $\|\Delta M W_{M\to A} W_{A\to M} - \Delta M\|_F / \|\Delta M\|_F$.

Across all three Falcon-H1 checkpoints—including pretraining-only `Falcon-H1-0.5B-Base`—Mamba-2 and attention outputs exhibit near-zero ambient cosine ($+0.0196$ to $+0.0263$ raw; $+0.0152$ to $+0.0185$ prefix-swap). Each branch concentrates $25.7\%$–$47.4\%$ of its variance inside its own top-32 principal subspace, whereas cross-branch capture (`M_in_A_r32`) is $4.23\%$–$4.55\%$—$5.6\times$–$7.5\times$ lower than Mamba-2's own top-32 capture and only $1.35\times$–$2.9\times$ above random orientation ($32/d = 1.56\%$ for `1.5B` and $3.12\%$ for `0.5B`). On Domain A early counterfactual deltas (`L0..7` in `1.5B`, `L0..11` in `0.5B`), this separation sharpens further: own top-32 captures climb to $64.9\%$ (`M_in_M`) / $80.4\%$ (`A_in_A`) in `1.5B` ($61.7\%$–$62.8\%$ / $85.4\%$–$87.4\%$ in `0.5B`), whereas cross-capture stays at $5.42\%$–$5.81\%$ ($10.8\times$–$14.9\times$ lower than own subspaces). At the same time, high round-trip reconstruction errors ($0.930$–$0.936$ on WikiText-2; $0.669$ in `1.5B` and $0.730$–$0.749$ in `0.5B` on Domain A early deltas, where held-out $W_{M\to A}$ $R^2$ is $0.546$ in `1.5B` and $0.331$–$0.356$ in `0.5B`) confirm Proposition 1(b): the branches do not share a full-space invertible isomorphism, yet carry strongly correlated linear sub-components.

Dense sequential Transformers show the opposite geometric signature: `Falcon3-7B-Base` and `Qwen2.5-7B-Instruct` exhibit strong negative anti-correlation between sequential `Attn` and `MLP` updates ($-0.0832$ to $-0.1347$), higher CKA ($0.516$–$0.563$), lower round-trip error ($0.777$–$0.793$), and cross-subspace capture ($11.04\%$–$12.16\%$) reaching **$10.8\times$–$13.6\times$ random expectation** ($32/d = 1.04\%$ and $0.89\%$). Because `Falcon-H1-0.5B-Base` matches `Falcon-H1-0.5B-Instruct` across every metric, low-overlap parallel multiplexing arises natively during pretraining.

![Figure 1 showing parallel hybrid execution schematic, layerwise profile in Falcon-H1-1.5B, and own versus cross versus random top-32 variance capture across all five hybrid and dense checkpoints.](supplement/figures/fig1_sdm_geometry_and_dense_control.png)

*Figure 1. (a) Literal execution order of a Falcon-H1 parallel hybrid block with measured WikiText-2 own vs. cross top-32 variance captures. (b) Layerwise prompt-disjoint Domain A profile in `Falcon-H1-1.5B-Instruct`: ambient cosine (red) and cross-overlap (orange) stay low across all 24 layers while linear CKA (green) and bidirectional ridge cosine (blue/purple) peak in early layers (`L0..7`, shaded). (c) All-layer WikiText-2 comparison across all 5 checkpoints: parallel hybrids show cross-capture only $1.35\times$–$2.9\times$ random $32/d$ and $5.6\times$–$7.5\times$ below own top-32 capture, whereas dense sequential `Attn -> MLP` blocks reach $10.8\times$–$13.6\times$ random expectation.*

| Model & Branch Pair | WT2 Raw $\cos$ | WT2 $\Delta$-Swap $\cos$ | Own Top-32 (B1 / B2) | Cross Top-32 | Rand $32/d$ (Emp) | WT2 CKA | RT Err |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Falcon-H1-1.5B-Inst (`M \|\| A`) | +0.0263 | +0.0185 | 25.7% / 35.0% | 4.55% | 1.56% (1.54%) | 0.3161 | 0.930 |
| Falcon-H1-0.5B-Inst (`M \|\| A`) | +0.0196 | +0.0152 | 31.6% / 45.3% | 4.23% | 3.12% (3.12%) | 0.2550 | 0.936 |
| Falcon-H1-0.5B-Base (`M \|\| A`) | +0.0244 | +0.0175 | 33.2% / 47.4% | 4.43% | 3.12% (3.12%) | 0.2568 | 0.930 |
| Falcon3-7B-Base (`Attn -> MLP`) | -0.0938 | -0.1347 | 31.2% / 14.8% | 11.04% | 1.04% (1.02%) | 0.5633 | 0.793 |
| Qwen2.5-7B-Inst (`Attn -> MLP`) | -0.0832 | -0.1294 | 29.6% / 13.3% | 12.16% | 0.89% (0.90%) | 0.5156 | 0.777 |

*Table 2. All-layer WikiText-2 branch geometry across all five hybrid and dense checkpoints, comparing own-subspace capture, cross-subspace capture, exact random expectation $32/d$ (and empirical Haar capture), linear CKA, and round-trip relative reconstruction error.*

### 4.2 Per-Layer Rank-$r$ Subspace Dissociation

Figure 2(a) and the upper rows of Table 3 isolate the low-rank Mamba-2 directions mediating conditional counterfactual switchability in `Falcon-H1-1.5B-Instruct` (`L0..7`, Domain A $N = 60$). Starting from `Intact_Orig` ($96.7\%$ Orig, $0.0\%$ CF, $-14.75$ bits), swapping only the Mamba-2 state (`DUEL_CF_SSM`) shifts the log-odds margin by $+4.73$ bits (to $-10.02$ bits; $85.0\%$ Orig, $6.7\%$ CF), whereas swapping KV (`DUEL_CF_KV`) flips the margin to $+9.35$ bits ($83.3\%$ CF). Projecting out just **$r = 8$ Mamba-2 directions per early layer** ($0.39\%$ of ambient width, `OrthTo_MambaSub_r8`) eliminates $100\%$ of Mamba-2's counterfactual shift ($0.0\%$ CF, $96.7\%$ Orig, $-15.18$ bits; `H01` $\Delta = +5.16$ bits removed, $p_W = 2.70 \times 10^{-11}$). Retaining **only** those $r = 8, 16, 32,$ or $64$ Mamba-2 directions per layer preserves $100\%$ of `DUEL_CF_SSM` override ($6.7\%$–$8.3\%$) and $+4.34$ to $+4.60$ bits of its shift, whereas norm-matched projections into attention's subspace (`OnlyIn_AttnSub_r{8..64}_NormMatch`, $-13.85$ to $-14.11$ bits, `H02` $+3.70$ bits, $p_W = 1.51 \times 10^{-10}$) or a random rank-32 subspace (`OnlyIn_RandSub_r32_NormMatch`, $-14.52$ bits, `H03` $+4.26$ bits, $p_W = 7.09 \times 10^{-11}$) show low conditional switchability near baseline. Because intact attention holds a $-14.75$-bit lead, binary McNemar contrasts on `H01`–`H03` do not survive 24-way Holm correction ($p_{\mathrm{Holm}} = 1.00$), making continuous bit-margin telemetry essential to resolve this subspace dissociation.

![Figure 2 showing rank-r subspace dissociation in bits, true unclamped attention-only and 0%-entity/template-disjoint delta translation, and 36-layer scale and base replication against band-matched all-layer random controls.](supplement/figures/fig2_dissociation_and_cross_domain_teleport.png)

*Figure 2. (a) Per-layer rank-$r$ subspace dissociation in `Falcon-H1-1.5B-Instruct` (`L0..7`, Domain A $N=60$, continuous CF log-odds shift vs. `Intact_Orig` with 95% normal CIs). (b) True unclamped attention-only injection (`85.0%` vs. `0.0%`), map/band-matched prompt-disjoint translation, and strict **0%-entity, 0%-category, and 0%-template disjoint** translation (`N=60`, Wilson 95% CIs). (c) Cross-scale (`36L` `0.5B-Inst`) and pretraining-only (`0.5B-Base`) all-layer replication across both domains against strictly band-matched `All`-layer random controls.*

### 4.3 Unclamped Attention-Only Injection, Map/Band-Matched Controls, and Strict 0%-Entity/Template-Disjoint Generalization

Table 3 reports the full prompt-disjoint intervention suite with **strictly map-matched and layer-band-matched random controls** alongside the exact **unclamped attention-only** decomposition (`V01`–`V12` in Appendix A, Table 7):

- **True Unclamped Attention-Only vs. Clamped Mamba (`V07`, `V08`).** On a 100% intact cache (zero SSM or KV edit), adding $\Delta M^{(\ell)} W_{M\to A}^{(\ell)}$ to `a_out` while leaving `m_out` **completely unclamped** (`InDom_RotM2A_Unclamped_Early`) drives **$85.0\%$** CF on Domain A (`+8.06` bits) vs. **$0.0\%$** for matched unclamped random rotation (`-14.88` bits; `V07`: $+22.94$ bits, NW CI $[+72.4, +91.9]$, conservative $\ge +46.9$ pp, $p_{\mathrm{Holm,v2}} = 1.95 \times 10^{-14}$) and **$38.3\%$** vs. **$8.3\%$** on Domain B (`V08`: $+7.15$ bits, $p_{\mathrm{Holm,v2}} = 6.10 \times 10^{-5}$). Clamping `m_out = mo_g` alone (`ClampM_Only_Early`) yields $0.0\%$ CF ($-14.75$ bits, identical to intact), and clamping `m_out` during attention injection (`InDom_RotM2A_ClampedM_Early`) actually *lowers* Domain A override from $85.0\%$ to $61.7\%$ (`H07`: $p_{\mathrm{Holm}} = 3.20 \times 10^{-10}$) because free downstream Mamba layers otherwise pick up and amplify the translated attention signal rather than opposing it with original outputs.
- **Map-Matched & Band-Matched Forward and Reverse Translation (`V01`–`V06`).** On Domain A, `InDom_Both_M+RotM2A_Early` and `_All` both reach **$98.3\%$** CF against $3.3\%$ matched `RandRot_InDom_Early` (`H05`: $p_{\mathrm{Holm}} = 3.33 \times 10^{-16}$) and $3.3\%$ matched `RandRot_InDom_All` (`V03`: $p_{\mathrm{Holm,v2}} = 3.19 \times 10^{-16}$, $+25.26$ bits), surpassing direct KV replacement (`83.3%`). Cross-domain `Prose -> Lookup` translation reaches **$55.0\%$** early vs. $5.0\%$ map/band-matched `RandRot_XDom_Early` (`V01`: $p_{\mathrm{Holm,v2}} = 2.79 \times 10^{-8}$) and **$66.7\%$** all-layer vs. $6.7\%$ `RandRot_XDom_All` (`V02`: $p_{\mathrm{Holm,v2}} = 4.95 \times 10^{-10}$). Symmetrically on Domain B, `InDom_Both_M+RotM2A_All` reaches **$78.3\%$** vs. $15.0\%$ `RandRot_InDom_All` (`V06`: $p_{\mathrm{Holm,v2}} = 1.31 \times 10^{-10}$), and `Lookup -> Prose` reaches **$46.7\%$** early vs. $13.3\%$ `RandRot_XDom_Early` (`V04`: $p_{\mathrm{Holm,v2}} = 1.72 \times 10^{-5}$) and **$50.0\%$** all-layer vs. $13.3\%$ `RandRot_XDom_All` (`V05`: $p_{\mathrm{Holm,v2}} = 5.25 \times 10^{-6}$). Reverse `A -> M` translation on intact caches shifts continuous log-odds significantly (`H08` $+6.55$ bits, $p_W = 1.99 \times 10^{-11}$; `H17` $+2.34$ bits, $p_W = 7.10 \times 10^{-6}$) without clearing binary Holm correction ($11.7\%$ vs. $0.0\%$ and $15.0\%$ vs. $11.7\%$).
- **Strict 0%-Entity, 0%-Category, and 0%-Template Disjoint Generalization (`V13`–`V17`, Table 4).** Eliminating every shared city, project, protagonist, semantic category, target word, and prose template between calibration and test leaves linear cross-branch transfer undiminished—and on lookup targets even stronger: `Disj_DomA_InDom_Early` hits **$98.3\%$** vs. **$0.0\%$** matched random (`V13`: $+24.67$ bits, $p_{\mathrm{Holm,v2}} = 8.33 \times 10^{-17}$); `Disj_DomA_XDom` (fitted solely on 3 prose templates with unseen categories/cities, applied zero-shot to lookup tables with 3 unseen categories and 6 unseen cities) hits **$80.0\%$** early (`V14`: $p_{\mathrm{Holm,v2}} = 1.35 \times 10^{-13}$) and **$83.3\%$** all-layer (`V15`: $p_{\mathrm{Holm,v2}} = 3.73 \times 10^{-14}$) vs. **$0.0\%$** matched random; and on 3 completely unseen prose templates with unseen cities/protagonists/categories, `Disj_DomB_InDom_Early` hits **$66.7\%$** (`V16`: $p_{\mathrm{Holm,v2}} = 7.45 \times 10^{-9}$) and `Disj_DomB_XDom_All` (lookup $\to$ unseen prose templates) hits **$48.3\%$** (`V17`: $p_{\mathrm{Holm,v2}} = 9.54 \times 10^{-6}$) vs. **$13.3\%$** matched random.
- **Cross-Scale (`36L`) & Pretraining-Only (`Base`) Replication Against Band-Matched Controls (`V09`–`V12`, Figure 2c).** In `Falcon-H1-0.5B-Instruct`, all-layer translation passes Holm correction against strictly band-matched all-layer random controls on Domain A (`V09`: $28.3\%$ vs. $3.3\%$, $+8.00$ bits, $p_{\mathrm{Holm,v2}} = 4.27 \times 10^{-4}$), Domain B in-domain (`V10`: $35.0\%$ vs. $15.0\%$, $+3.33$ bits, $p_{\mathrm{Holm,v2}} = 2.93 \times 10^{-3}$), and Domain B cross-domain (`V11`: $31.7\%$ vs. $13.3\%$, $+2.61$ bits, $p_{\mathrm{Holm,v2}} = 4.88 \times 10^{-3}$). In pretraining-only `Falcon-H1-0.5B-Base` (zero instruction tuning), all-layer Domain A translation reaches **$28.3\%$** vs. $10.0\%$ band-matched `RandRot_InDom_All` (`V12`: $+3.92$ bits, $p_{\mathrm{Holm,v2}} = 4.88 \times 10^{-3}$, collapsing Orig from $48.3\%$ to $8.3\%$), confirming that linear cross-branch delta transferability emerges during pretraining, albeit attenuated at `0.5B` width (`d=1024`).

| Arm | DomA Orig | DomA CF | DomA $\Delta$Bits | DomB Orig | DomB CF | DomB $\Delta$Bits |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `Intact_Orig` | 96.7% | 0.0% | -14.75 | 70.0% | 8.3% | -8.93 |
| `DUEL_CF_SSM` | 85.0% | 6.7% | -10.02 | 68.3% | 13.3% | -6.20 |
| `DUEL_CF_KV` | 10.0% | 83.3% | +9.35 | 13.3% | 66.7% | +5.29 |
| `OrthTo_MambaSub_r8` | 96.7% | 0.0% | -15.18 | 75.0% | 8.3% | -8.66 |
| `OnlyIn_MambaSub_r8` | 88.3% | 6.7% | -10.41 | — | — | — |
| `OnlyIn_MambaSub_r32` | 86.7% | 6.7% | -10.26 | 68.3% | 15.0% | -6.38 |
| `OnlyIn_MambaSub_r64` | 86.7% | 8.3% | -10.15 | — | — | — |
| `OnlyIn_AttnSub_r32_NormMatch` | 96.7% | 0.0% | -14.03 | 66.7% | 15.0% | -7.55 |
| `OnlyIn_RandSub_r32_NormMatch` | 96.7% | 0.0% | -14.52 | 73.3% | 10.0% | -8.76 |
| `InDom_RotM2A_Unclamped_Early` (True Attn-Only) | 15.0% | 85.0% | +8.06 | 40.0% | 38.3% | -1.87 |
| `RandRot_Unclamped_Early` (Matched) | 98.3% | 0.0% | -14.88 | 71.7% | 8.3% | -9.02 |
| `ClampM_Only_Early` (Mamba Clamp Only) | 96.7% | 0.0% | -14.75 | — | — | — |
| `InDom_RotM2A_ClampedM_Early` (Attn + Clamp M) | 33.3% | 61.7% | +3.30 | 40.0% | 40.0% | -1.29 |
| `InDom_Both_M+RotM2A_Early` | 1.7% | 98.3% | +13.98 | 8.3% | 71.7% | +6.67 |
| `RandRot_InDom_Early` (Matched) | 88.3% | 3.3% | -10.51 | 68.3% | 15.0% | -6.00 |
| `InDom_Both_M+RotM2A_All` | 0.0% | 98.3% | +15.06 | 5.0% | 78.3% | +8.26 |
| `RandRot_InDom_All` (Matched) | 88.3% | 3.3% | -10.20 | 66.7% | 15.0% | -5.98 |
| `XDom_Both_M+RotM2A_Early` | 31.7% | 55.0% | +2.95 | 30.0% | 46.7% | +1.36 |
| `RandRot_XDom_Early` (Matched) | 86.7% | 5.0% | -10.21 | 68.3% | 13.3% | -6.10 |
| `XDom_Both_M+RotM2A_All` | 23.3% | 66.7% | +4.65 | 28.3% | 50.0% | +2.56 |
| `RandRot_XDom_All` (Matched) | 83.3% | 6.7% | -10.14 | 70.0% | 13.3% | -6.19 |
| `InDom_Rev_RotA2M_All` | 81.7% | 11.7% | -7.91 | 60.0% | 15.0% | -6.16 |
| `Rev_RandRot_All` (Matched) | 96.7% | 0.0% | -14.46 | 66.7% | 11.7% | -8.50 |

*Table 3. Prompt-disjoint subspace dissociation, unclamped vs. clamped intact-cache attention injection, and strictly map- and band-matched linear delta translation in `Falcon-H1-1.5B-Instruct` ($N=60$ per domain). Strict first-word accuracy matches `subem` identically across all primary Domain A arms (`98.3%`, `85.0%`, `66.7%`, `55.0%`, `61.7%`).*

| Disjoint Split & Arm | Orig | CF | $\Delta$Bits | Matched Random CF | Diff 95% CI | $p_{\mathrm{Holm,v2}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| DomA Disj: `InDom_Early` | 0.0% | 98.3% | +14.48 | 0.0% | [+89.0, +99.7] (cons $\ge$+82.1) | `8.33e-17` |
| DomA Disj: `XDom_Early` (Unseen Prose $\to$ Lookup) | 15.0% | 80.0% | +5.78 | 0.0% | [+66.8, +88.2] | `1.35e-13` |
| DomA Disj: `XDom_All` (Unseen Prose $\to$ Lookup) | 11.7% | 83.3% | +7.03 | 0.0% | [+70.5, +90.7] | `3.73e-14` |
| DomB Disj: `InDom_Early` (Unseen Tpl+Ent) | 16.7% | 66.7% | +7.81 | 13.3% | [+38.7, +64.4] | `7.45e-09` |
| DomB Disj: `XDom_All` (Unseen Lookup $\to$ Prose) | 28.3% | 48.3% | +2.37 | 13.3% | [+21.9, +46.7] | `9.54e-06` |

*Table 4. Strict 0%-entity, 0%-project/protagonist, 0%-category, and 0%-template disjoint generalization in `Falcon-H1-1.5B-Instruct` ($N=60$ per domain; `Disj_DomA_Intact = 100.0%`, `DUEL_CF_SSM = 1.7%`; `Disj_DomB_Intact = 81.7%`, `DUEL_CF_SSM = 13.3%`). Every arm is compared against its own map- and band-matched Haar random control.*

### 4.4 Eviction Controls, Honest 0-KV Null, and Controlled Same-Domain Framing-Anchor Isolation

Table 5 and Figure 3 separate three previously entangled effects under KV eviction and SSM erasure:

1. **Honest 0-KV Counterfactual Null on Domain B (`V18`, `V19`).** Although switching the underlying SSM state under `EvictKV_WT2+XDom_CF_Early` raised Domain B CF retrieval from $10.0\%$ to $30.0\%$ (`H18`: $p_{\mathrm{Holm}} = 7.32 \times 10^{-3}$), adding the missing counterfactual eviction baselines shows that **no-prosthesis** `Keep_SSM_Evict_KV_CF` already yields **$28.3\%$** CF (`+1.76` bits) and matched random prosthesis `EvictKV_WT2+RandRot_CF` yields **$30.0\%$** CF (`+0.29` bits; `V18`, `V19`: $p_{\mathrm{Holm,v2}} = 1.00$). Thus, under 0-KV eviction on Domain B, the offline `WT2+XDom` prosthesis adds no counterfactual switchability beyond native SSM survival. On 0-KV Domain A, `Keep_SSM_Evict_KV_CF` yields $0.0\%$ CF (`+0.75` bits) vs. $8.3\%$ under `WT2+XDom_CF` (`V20`: $p_{\mathrm{Holm,v2}} = 0.188$ ns binary, $+2.85$ bits $p_W = 3.99 \times 10^{-4}$).
2. **Controlled Same-Domain Framing-Anchor Restoration (`V21`–`V24`, Figure 3a).** To test whether missing structural framing anchors explain why 0-KV Domain A collapses (`1.7%`, outputting `" based on the city's name."`) without changing facts, row count, wording, or query syntax, we run a controlled intervention on the exact same `N = 60` Domain A episodes retaining **only** the pre-fact KV prefix `Record:\nProject {proj}` (prefilled strictly before the city token enters the model, guaranteeing exact zero mutual information with the city) while evicting 100% of the city-fact KV tokens:
   - `KeepAnchor_ZeroSSM` (anchor KV only, SSM erased) scores $15.0\%$ Orig / $10.0\%$ CF ($-0.47$ bits, right at $1/6 = 16.7\%$ chance), confirming zero city information in the retained KV tokens.
   - `KeepAnchor_Native` (restoring only the pre-fact framing anchor KV while keeping the intact SSM state, no prosthesis) jumps from $1.7\%$ (`0-KV`) to **$41.7\%$** Orig (`V21`: $+40.0$ pp, $p_{\mathrm{Holm,v2}} = 1.43 \times 10^{-6}$), directly isolating the framing-anchor effect within Domain A.
   - `KeepAnchor_RandRot_All` remains flat at **$41.7\%$** Orig ($-2.51$ bits), whereas adding online cross-domain translation $(m_{\mathrm{out}} - m_{\mathrm{anchor}}) W_{M\to A}^{\mathrm{Prose}}$ (`KeepAnchor_XDom_All`, zero fact tokens in KV!) leaps to **$88.3\%$** Orig (`V22`, `V23`: $+46.6$ pp over both native and matched random, $p_{\mathrm{Holm,v2}} = 1.04 \times 10^{-7}$, recovering $91.3\%$ of `Intact_Orig` $96.7\%$). Swapping only the $O(1)$ SSM state to counterfactual (`KeepAnchor_XDom_CF_All`, identical anchor KV) flips output to **$83.3\%$** CF / **$0.0\%$** Orig (`V24`: $+18.69$ bits, $p_{\mathrm{Holm,v2}} = 7.11 \times 10^{-14}$).
3. **Checkpoint-Dependent Zero-SSM Rescue (Figure 3b).** Under `Zero_SSM_Keep_KV`, unsupervised `WT2` attention-to-Mamba delta injection varies markedly across checkpoints on Domain A: $+3.3$ pp non-significant on `1.5B-Inst` ($85.0\%$ vs. $81.7\%$ `RandRot`, `H13` $p_{\mathrm{Holm}} = 1.00$), $+18.3$ pp over `RandRot` on `0.5B-Inst` ($78.3\%$ vs. $60.0\%$; $68.3\%$ baseline, $55.0\%$ intact), and $-10.0$ pp below `RandRot` on `0.5B-Base` ($53.3\%$ vs. $63.3\%$).

![Figure 3 showing controlled same-domain framing-anchor restoration and Domain B counterfactual eviction controls alongside Zero-SSM rescue across all three hybrid checkpoints.](supplement/figures/fig3_zero_kv_prosthesis_and_veto_isolation.png)

*Figure 3. (a) Left of dashed line: Controlled same-domain framing-anchor isolation on Domain A (`N=60`, holding all facts, row count, and syntax fixed; `0` fact tokens in KV). Restoring only the pre-fact anchor lifts native accuracy from `1.7%` to `41.7%` (`ZeroSSM = 15.0%` chance), and cross-domain $W_{M\to A}$ lifts it to `88.3%` Orig / `83.3%` CF (`RandRot = 41.7%`). Right of dashed line: Complete Domain B 0-KV counterfactual controls showing `WT2+XDom CF` (`30.0%`) ties both `NoProsth CF` (`28.3%`) and `Rand CF` (`30.0%`). (b) Zero-SSM rescue via unsupervised WT2 $W_{A\to M}$ across all three parallel hybrid checkpoints (`N=60`, Wilson 95% CIs).*

| Experiment & Arm | Orig | CF | $\Delta$Bits |
| :--- | :---: | :---: | :---: |
| DomA 0-KV: `Keep_SSM_Evict_KV` (Orig SSM, no prosth.) | 1.7% | 1.7% | -1.51 |
| DomA 0-KV: `Keep_SSM_Evict_KV_CF` (CF SSM, no prosth.) | 0.0% | 0.0% | +0.75 |
| DomA 0-KV: `EvictKV_WT2+XDom_CF_Early` | 3.3% | 8.3% | +3.60 |
| DomA 0-KV: `EvictKV_WT2+RandRot_CF` (Matched Rand CF) | 3.3% | 3.3% | +2.00 |
| DomA Framing-Restored (0 Fact KV): `KeepAnchor_ZeroSSM` | 15.0% | 10.0% | -0.47 |
| DomA Framing-Restored (0 Fact KV): `KeepAnchor_Native` | 41.7% | 8.3% | -2.43 |
| DomA Framing-Restored (0 Fact KV): `KeepAnchor_RandRot_All` | 41.7% | 10.0% | -2.51 |
| DomA Framing-Restored (0 Fact KV): `KeepAnchor_XDom_All` | 88.3% | 1.7% | -9.72 |
| DomA Framing-Restored (0 Fact KV): `KeepAnchor_XDom_CF_All` | 0.0% | 83.3% | +8.96 |
| DomB 0-KV: `Keep_SSM_Evict_KV` (Orig SSM, no prosth.) | 33.3% | 23.3% | -2.31 |
| DomB 0-KV: `Keep_SSM_Evict_KV_CF` (CF SSM, no prosth.) | 26.7% | 28.3% | +1.76 |
| DomB 0-KV: `EvictKV_WT2+RandRot_CF` (Matched Rand CF) | 25.0% | 30.0% | +0.29 |
| DomB 0-KV: `EvictKV_WT2+XDom_CF_Early` | 20.0% | 30.0% | +0.70 |

*Table 5. Complete counterfactual eviction baselines (`DomA` and `DomB`) and controlled same-domain framing-anchor restoration (`DomA`, zero city-fact tokens in KV) in `Falcon-H1-1.5B-Instruct` ($N=60$).*

### 4.5 Two-Step Pure-SSM Terminal Spectral Collapse: Sign Consistency & Variance Dominance

Source inspection of Hugging Face `FalconMambaModel` and `MambaModel` shows that neither prepends `inputs_embeds` to `output.hidden_states`, so both 64-layer models return `len(hidden_states) == 65`, where element $k$ (`k = 0..63`) is layer $k$'s output $h_k$ and final element `64` is post-`norm_f` $h_{64}$ (verified at runtime: $\max|\mathrm{norm}_f(h_{63}) - h_{64}| = 0.000000$ on both models).

Evaluated on 1,600 zero-overlap WikiText-2 tokens (`pos >= 8`), Figure 4 and Table 6 establish an identical two-step terminal collapse across both independent pure-SSM families and directly verify Proposition 3(b)'s exact sufficient conditions:
1. **Step 1 (Final-Mixer Contraction):** Centered `erank` stays high through `L61` (`305.9` in `Falcon-Mamba-7B-Inst`; `122.6` in `Mamba-2.8B-HF`), dips at `L62` (`243.3`; `79.2`), and contracts across layer 63 to `62.6` and `44.8` at `L63_pre`.
2. **Step 2 (Invertible `norm_f` Gain-Spike Collapse Driven by Sign Consistency & Variance Dominance):** Applying `norm_f` plunges `erank` by **$11.4\times$** in `Falcon-Mamba-7B` (`62.6 -> 5.48`, pairwise cosine `0.620 -> 0.891`, top-3 energy `25.2% -> 91.9%`) and by **$2.7\times$** in `Mamba-2.8B-HF` (`44.8 -> 16.50`, pairwise cosine `0.587 -> 0.772`, top-3 energy `42.0% -> 66.1%`), while dividing out $D_g^{-1}$ immediately restores `erank` **$13.5\times$** (`73.9`) and **$4.7\times$** (`76.8`). Direct channel measurements confirm both conditions of Proposition 3(b) quantitatively:
   - In `Falcon-Mamba-7B-Inst`, the top-3 `norm_f` gains `[10.56, 9.88, 9.38]` (vs. median `1.39`) sit on channels with extreme **same-sign concentration** ($p_+ = 94.8\%, 96.8\%, 99.7\%$) and amplify their share of **total centered variance** from `5.9%` pre-gain (`unit_std = 4.34–6.66` vs. bulk `0.53`) to **`75.7%` post-gain**—driving the steep plunge to `erank = 5.48`.
   - In `Mamba-2.8B-HF`, top-3 gains `[4.19, 4.00, 3.94]` (vs. median `0.75`) amplify channels with same-sign fractions `65.9%, 97.6%, 93.9%` and elevate their centered variance share from `3.9%` to **`27.2%` post-gain**—quantitatively matching its milder drop (`44.8 -> 16.50`).

![Figure 4 showing full-depth centered effective rank cliff and gain-inversion restoration alongside top-3 channel energy concentration and post-gain variance share in Falcon-Mamba-7B-Instruct and Mamba-2.8B-HF.](supplement/figures/fig4_pure_ssm_gain_spike_cliff.png)

*Figure 4. Source-verified (`max_diff = 0.000000`) full-depth spectral geometry on 1,600 zero-overlap WikiText-2 tokens across two independent 64-layer pure SSMs. (a) Centered effective rank contracts modestly at `L63 pre`, plunges through `norm_f` (`L63 post`), and rebounds immediately under $D_g^{-1}$. (b) Top-3 channel energy spikes strictly at `L63 post` in proportion to the top-3 post-gain centered variance share (`75.7%` in `Falcon-Mamba-7B` vs. `27.2%` in `Mamba-2.8B-HF`).*

| Model | `L61` / `L63_pre` erank | `L63_post` erank (Top-3%) | `L63_inv` erank (Top-3%) | Top-3 Post-Var Share | Top-3 Same-Sign $p_+$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Falcon-Mamba-7B-Inst | 305.9 / 62.6 | 5.48 (91.9%) | 73.9 (22.6%) | 5.9% $\to$ **75.7%** | 94.8%, 96.8%, 99.7% |
| Mamba-2.8B-HF | 122.6 / 44.8 | 16.50 (66.1%) | 76.8 (37.4%) | 3.9% $\to$ **27.2%** | 65.9%, 97.6%, 93.9% |

*Table 6. Source-verified pure-SSM terminal spectral cliff, $D_g^{-1}$ restoration, post-gain centered variance dominance, and top-3 same-sign concentration across two independent 64-layer SSM families.*

---

## 5. Discussion and Related Work

**Parallel Hybrid Memory Dissociation & Linear Cross-Branch Components.** Falcon-H1 [1] and Hymba [2] established the efficiency advantages of parallel Mamba-2 and attention heads, while Afendulev et al. [4] introduced split-prefill and crossed-cache interventions in Falcon-H1 showing attention dominance in factual recall versus recurrent control, and Paper `_94` [5] localized early-layer Mamba-2 counterfactual switchability during pre-document composition. Our results narrow and deepen this picture: parallel pretraining allocates Mamba-2 and attention to **low-overlap subspaces** ($1.35\times$–$2.9\times$ random overlap vs. $10.8\times$–$13.6\times$ anti-correlated overlap in dense `Attn -> MLP` Transformers) that are *not* globally invertible (`RT_err = 0.67–0.94`), yet contain **causally transferable linear components** generalizing across completely disjoint entities, semantic categories, and narrative templates (`80.0%–83.3%` unseen prose $\to$ lookup; `48.3%` unseen lookup $\to$ prose; `85.0%` unclamped attention-only). Furthermore, our same-domain framing-anchor isolation shows why naive 0-KV eviction fails despite Mamba-2 storing entity values: restoring only the zero-fact-MI pre-fact anchor unlocks $88.3\%$ retrieval via cross-domain delta translation without keeping any fact tokens in KV.

**Pure-SSM Anisotropy, Forgetting, and Massive Activations.** Recurrent background-subtraction geometry [6], long-context state saturation (*Stuffed Mamba* [7]), frozen-Mamba final-state anisotropy (Wagh & Singh [10]), and massive activations in Transformers [11] all point to severe low-rank concentration in deep sequence models. Connecting Wagh & Singh's anisotropy observations [10] directly to Sun et al.'s outlier-feature analysis [11], our Proposition 3(b) and two-family audit show that the abrupt final-layer plunge in both `Falcon-Mamba-7B` and `Mamba-2.8B-HF` is an invertible diagonal `norm_f` gain amplification of sign-consistent, high-variance outlier channels rather than irreversible recurrent erasure.

---

## 6. Limitations and Scope

1. **Partial Linear Transfer vs. Full Isomorphism.** Across all hybrid checkpoints, linear CKA (`0.255–0.417`) and round-trip errors (`0.669–0.936`) demonstrate that ridge maps transfer task-relevant entity-delta components rather than inverting full branch representations.
2. **Binary Multiplicity & Checkpoint-Dependent Scale Effects.** In the original 24-hypothesis pre-registered suite (Appendix A, Table 8), `10/24` binary contrasts pass 24-way Holm correction whereas `23/24` pass continuous Wilcoxon bit tests ($p_W \le 4.14 \times 10^{-3}$); in the 24-contrast follow-up discriminator suite (Table 7), `21/24` pass Holm correction while `V18–V20` candidly establish the 0-KV prosthesis null. All parallel hybrids come from the Falcon-H1 family (`1.5B` and `0.5B` Instruct/Base), and both cross-domain override and `Zero_SSM` WT2 rescue vary substantially across checkpoints; these effects are therefore scoped as checkpoint-dependent rather than universal across all hybrid architectures.
3. **Constructed Diagnostic Prompts & Pure-PyTorch Recurrence.** Even our 0%-entity/0%-template disjoint suite uses controlled diagnostic prompts rather than unrestricted open-domain text, and our Mamba-2 chunk scan runs in pure PyTorch (matching `FalconH1Model` numerically in `bfloat16` without custom CUDA scan kernels), so we make no serving-latency claims.

---

## Appendix A. Complete Statistical Inference Tables & Verification Audit

Table 7 reports all 24 follow-up discriminator contrasts (`V01`–`V24`: map/band-matched random controls, true unclamped attention-only, 0%-entity/0%-template disjoint generalization, complete counterfactual eviction baselines, and same-domain framing-anchor restoration; `21/24` Holm passes). Table 8 preserves the complete original 24-hypothesis pre-registered suite (`H01`–`H24`, Post `#290`; `10/24` binary Holm passes, `23/24` continuous Wilcoxon passes) and `0.5B` arm details. All 9,900 archived raw generations (`7,020` pre-registered + `2,880` follow-up) pass independent offline rescoring with `0` mismatches, and all `8/8` original Post `#290` frozen SHA-256 digests verify untouched.

| ID | Model | Contrast | Acc A vs B | Diff 95% CI | $\Delta$Bits ($p_W$) | $p_{\mathrm{Holm,v2}}$ | Pass |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| V01 | `H1_1.5B_Inst` | DomA XDom_Early vs Map/Band-Matched RandRot_XDom_Early | 55.0% vs 5.0% | [+35.7, +61.9] | +13.16b (`1.6e-11`) | `2.79e-08` | PASS |
| V02 | `H1_1.5B_Inst` | DomA XDom_All vs Map/Band-Matched RandRot_XDom_All | 66.7% vs 6.7% | [+45.3, +70.9] | +14.79b (`1.6e-11`) | `4.95e-10` | PASS |
| V03 | `H1_1.5B_Inst` | DomA InDom_All vs Map/Band-Matched RandRot_InDom_All | 98.3% vs 3.3% | [+84.2, +97.8] (cons $\ge$+72.2) | +25.26b (`1.6e-11`) | `3.19e-16` | PASS |
| V04 | `H1_1.5B_Inst` | DomB XDom_Early vs Map/Band-Matched RandRot_XDom_Early | 46.7% vs 13.3% | [+20.5, +45.0] | +7.46b (`2.0e-11`) | `1.72e-05` | PASS |
| V05 | `H1_1.5B_Inst` | DomB XDom_All vs Map/Band-Matched RandRot_XDom_All | 50.0% vs 13.3% | [+23.4, +48.4] | +8.75b (`2.0e-11`) | `5.25e-06` | PASS |
| V06 | `H1_1.5B_Inst` | DomB InDom_All vs Map/Band-Matched RandRot_InDom_All | 78.3% vs 15.0% | [+48.4, +73.4] | +14.24b (`1.6e-11`) | `1.31e-10` | PASS |
| V07 | `H1_1.5B_Inst` | DomA True Unclamped RotM2A_Early vs Unclamped RandRot | 85.0% vs 0.0% | [+72.4, +91.9] (cons $\ge$+46.9) | +22.94b (`1.6e-11`) | `1.95e-14` | PASS |
| V08 | `H1_1.5B_Inst` | DomB True Unclamped RotM2A_Early vs Unclamped RandRot | 38.3% vs 8.3% | [+17.7, +42.0] | +7.15b (`2.4e-11`) | `6.10e-05` | PASS |
| V09 | `H1_0.5B_Inst` | DomA InDom_All vs Band-Matched RandRot_InDom_All | 28.3% vs 3.3% | [+13.6, +37.2] | +8.00b (`1.6e-11`) | `4.27e-04` | PASS |
| V10 | `H1_0.5B_Inst` | DomB InDom_All vs Band-Matched RandRot_InDom_All | 35.0% vs 15.0% | [+9.3, +30.8] | +3.33b (`4.4e-11`) | `2.93e-03` | PASS |
| V11 | `H1_0.5B_Inst` | DomB XDom_All vs Map/Band-Matched RandRot_XDom_All | 31.7% vs 13.3% | [+8.0, +29.0] | +2.61b (`2.0e-11`) | `4.88e-03` | PASS |
| V12 | `H1_0.5B_Base` | DomA InDom_All vs Band-Matched RandRot_InDom_All | 28.3% vs 10.0% | [+8.0, +29.3] | +3.92b (`1.6e-11`) | `4.88e-03` | PASS |
| V13 | `H1_1.5B_Inst` | Disj-0% DomA InDom_Early vs Matched RandRot | 98.3% vs 0.0% | [+89.0, +99.7] (cons $\ge$+82.1) | +24.67b (`1.6e-11`) | `8.33e-17` | PASS |
| V14 | `H1_1.5B_Inst` | Disj-0% DomA XDom_Early (Unseen Prose->Lookup) vs Matched RandRot | 80.0% vs 0.0% | [+66.8, +88.2] | +15.68b (`1.6e-11`) | `1.35e-13` | PASS |
| V15 | `H1_1.5B_Inst` | Disj-0% DomA XDom_All (Unseen Prose->Lookup) vs Matched RandRot | 83.3% vs 0.0% | [+70.5, +90.7] | +16.74b (`1.6e-11`) | `3.73e-14` | PASS |
| V16 | `H1_1.5B_Inst` | Disj-0% DomB InDom_Early (Unseen Tpl+Ent) vs Matched RandRot | 66.7% vs 13.3% | [+38.7, +64.4] | +15.49b (`1.6e-11`) | `7.45e-09` | PASS |
| V17 | `H1_1.5B_Inst` | Disj-0% DomB XDom_All (Unseen Lookup->Prose) vs Matched RandRot | 48.3% vs 13.3% | [+21.9, +46.7] | +9.99b (`1.6e-11`) | `9.54e-06` | PASS |
| V18 | `H1_1.5B_Inst` | DomB EvictKV_WT2+XDom_CF vs No-Prosthesis Keep_SSM_Evict_KV_CF | 30.0% vs 28.3% | [-13.4, +16.7] | -1.06b (`3.8e-01`) | `1.00e+00` | ns |
| V19 | `H1_1.5B_Inst` | DomB EvictKV_WT2+XDom_CF vs Rand-Prosthesis WT2+RandRot_CF | 30.0% vs 30.0% | [-10.8, +10.8] | +0.41b (`4.1e-01`) | `1.00e+00` | ns |
| V20 | `H1_1.5B_Inst` | DomA EvictKV_WT2+XDom_CF vs No-Prosthesis Keep_SSM_Evict_KV_CF | 8.3% vs 0.0% | [+0.7, +18.1] | +2.85b (`4.0e-04`) | `1.88e-01` | ns |
| V21 | `H1_1.5B_Inst` | DomA KeepAnchor_Native vs Keep_SSM_Evict_KV (0 KV) | 41.7% vs 1.7% | [+26.5, +52.6] | -0.92b (`6.4e-02`) | `1.43e-06` | PASS |
| V22 | `H1_1.5B_Inst` | DomA KeepAnchor_XDom_All vs KeepAnchor_Native | 88.3% vs 41.7% | [+32.5, +58.3] | -7.30b (`3.5e-11`) | `1.04e-07` | PASS |
| V23 | `H1_1.5B_Inst` | DomA KeepAnchor_XDom_All vs KeepAnchor_RandRot_All | 88.3% vs 41.7% | [+32.5, +58.3] | -7.22b (`2.4e-11`) | `1.04e-07` | PASS |
| V24 | `H1_1.5B_Inst` | DomA KeepAnchor_XDom_CF_All vs KeepAnchor_XDom_All (CF switch) | 83.3% vs 1.7% | [+68.2, +89.1] | +18.69b (`1.6e-11`) | `7.11e-14` | PASS |

*Table 7. Complete 24-contrast discriminator family (`V01`–`V24`, $N=60$ per contrast; `21/24` pass 24-way Holm–Bonferroni correction at $p_{\mathrm{Holm,v2}} < 0.05$). Negative $\Delta$Bits in `V21`–`V23` reflect stronger `Orig` probability preference under `Orig` retrieval arms.*

| ID | Model | Contrast | Acc A vs B | Diff 95% CI | $\Delta$Bits ($p_W$) | $p_{\mathrm{Holm}}$ | Pass |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| H01 | `H1_1.5B_Inst` | `DUEL_CF_SSM` vs `OrthTo_MambaSub_r8` | 6.7% vs 0.0% | [-0.6, +15.9] | +5.16b (`2.7e-11`) | `1.00e+00` | ns |
| H02 | `H1_1.5B_Inst` | `OnlyIn_MambaSub_r64` vs `OnlyIn_AttnSub_r64_NormMatch` | 8.3% vs 1.7% | [-1.9, +16.5] | +3.70b (`1.5e-10`) | `1.00e+00` | ns |
| H03 | `H1_1.5B_Inst` | `OnlyIn_MambaSub_r32` vs `OnlyIn_RandSub_r32_NormMatch` | 6.7% vs 0.0% | [-0.6, +15.9] | +4.26b (`7.1e-11`) | `1.00e+00` | ns |
| H04 | `H1_1.5B_Inst` | `InDom_Both_M+RotM2A_Early` vs `DUEL_CF_SSM` | 98.3% vs 6.7% | [+80.0, +95.9] (cons $\ge$+63.2) | +24.00b (`1.6e-11`) | `1.28e-15` | PASS |
| H05 | `H1_1.5B_Inst` | `InDom_Both_M+RotM2A_Early` vs `RandRot_Both_Early` | 98.3% vs 3.3% | [+84.2, +97.8] (cons $\ge$+72.2) | +24.49b (`1.6e-11`) | `3.33e-16` | PASS |
| H06 | `H1_1.5B_Inst` | `XDom_Both_M+RotM2A_Early` vs `RandRot_Both_Early` | 55.0% vs 3.3% | [+37.3, +63.6] | +13.46b (`1.6e-11`) | `1.86e-08` | PASS |
| H07 | `H1_1.5B_Inst` | `InDom_RotM2A_ClampedM_Early` vs `RandRot_Only_Early` | 61.7% vs 0.0% | [+47.7, +72.9] | +18.20b (`1.6e-11`) | `3.20e-10` | PASS |
| H08 | `H1_1.5B_Inst` | `InDom_Rev_RotA2M_All` vs `Rev_RandRot_All` | 11.7% vs 0.0% | [+3.2, +22.2] | +6.55b (`2.0e-11`) | `2.03e-01` | ns |
| H09 | `H1_1.5B_Inst` | `XDom_Rev_RotA2M_All` vs `Rev_RandRot_All` | 1.7% vs 0.0% | [-4.5, +8.9] | +2.27b (`9.9e-08`) | `1.00e+00` | ns |
| H10 | `H1_1.5B_Inst` | `EvictKV_WT2_FullRepl_Early` vs `Keep_SSM_Evict_KV` | 10.0% vs 1.7% | [-0.6, +18.6] | -1.82b (`4.1e-03`) | `1.00e+00` | ns |
| H11 | `H1_1.5B_Inst` | `EvictKV_WT2+XDom_CF_Early` vs `EvictKV_WT2+XDom_Early` | 8.3% vs 0.0% | [+0.7, +18.1] | +7.85b (`1.9e-11`) | `7.50e-01` | ns |
| H12 | `H1_1.5B_Inst` | `EvictKV_WT2+XDom_Early` vs `EvictKV_WT2+RandRot_Early` | 8.3% vs 6.7% | [-7.5, +11.1] | -1.26b (`5.3e-04`) | `1.00e+00` | ns |
| H13 | `H1_1.5B_Inst` | `ZeroSSM_WT2_DeltaAdd_Early` vs `ZeroSSM_RandRot_DeltaAdd_Early` | 85.0% vs 81.7% | [-4.5, +11.6] | -0.24b (`4.9e-01`) | `1.00e+00` | ns |
| H14 | `H1_1.5B_Inst` | `InDom_Both_M+RotM2A_Early` vs `RandRot_Both_Early` (DomB) | 71.7% vs 15.0% | [+41.9, +67.4] | +12.67b (`1.7e-11`) | `2.44e-09` | PASS |
| H15 | `H1_1.5B_Inst` | `XDom_Both_M+RotM2A_Early` vs `RandRot_Both_Early` (DomB) | 46.7% vs 15.0% | [+19.0, +43.2] | +7.36b (`2.0e-11`) | `6.87e-05` | PASS |
| H16 | `H1_1.5B_Inst` | `XDom_Both_M+RotM2A_All` vs `RandRot_Both_Early` (DomB) | 50.0% vs 15.0% | [+21.9, +46.6] | +8.56b (`2.0e-11`) | `1.81e-05` | PASS |
| H17 | `H1_1.5B_Inst` | `InDom_Rev_RotA2M_All` vs `Rev_RandRot_All` (DomB) | 15.0% vs 11.7% | [-4.7, +11.9] | +2.34b (`7.1e-06`) | `1.00e+00` | ns |
| H18 | `H1_1.5B_Inst` | `EvictKV_WT2+XDom_CF_Early` vs `EvictKV_WT2+XDom_Early` (DomB) | 30.0% vs 10.0% | [+9.4, +31.2] | +4.74b (`2.2e-09`) | `7.32e-03` | PASS |
| H19 | `H1_0.5B_Inst` | `InDom_Both_M+RotM2A_All` vs `RandRot_Both_Early` (DomA) | 28.3% vs 3.3% | [+13.6, +37.2] | +8.04b (`1.6e-11`) | `1.04e-03` | PASS |
| H20 | `H1_0.5B_Inst` | `XDom_Both_M+RotM2A_All` vs `RandRot_Both_Early` (DomA) | 8.3% vs 3.3% | [-2.3, +13.9] | +2.40b (`7.1e-11`) | `1.00e+00` | ns |
| H21 | `H1_0.5B_Inst` | `InDom_Both_M+RotM2A_All` vs `RandRot_Both_Early` (DomB) | 35.0% vs 13.3% | [+10.7, +32.7] | +3.37b (`5.5e-11`) | `3.91e-03` | PASS |
| H22 | `H1_0.5B_Base` | `InDom_Both_M+RotM2A_Early` vs `RandRot_Both_Early` (DomA) | 25.0% vs 10.0% | [+5.4, +25.5] | +3.71b (`1.6e-11`) | `5.47e-02` | ns |
| H23 | `H1_0.5B_Base` | `XDom_Both_M+RotM2A_All` vs `RandRot_Both_Early` (DomA) | 8.3% vs 10.0% | [-9.9, +6.1] | +0.58b (`3.3e-09`) | `1.00e+00` | ns |
| H24 | `H1_0.5B_Base` | `InDom_Both_M+RotM2A_All` vs `RandRot_Both_Early` (DomB) | 15.0% vs 13.3% | [-4.3, +8.1] | +1.02b (`1.9e-11`) | `1.00e+00` | ns |

*Table 8. Original 24-hypothesis pre-registered suite (`H01`–`H24`, sealed prior to execution in Post `#290`). Note that `H06`, `H15`, `H16`, and `H19`–`H24` used `RandRot_Both_Early` as originally pre-registered, whereas Table 7 (`V01`–`V12`) pairs every arm strictly against its own map- and band-matched random control.*

---

## References

[1] Jingwei Zuo, Maksim Velikanov, Ilyas Chahed, Younes Belkada, Dhia Eddine Rhayem, Guillaume Kunsch, Hakim Hacid, et al. (2025). Falcon-H1: A Family of Hybrid-Head Language Models Redefining Efficiency and Performance. arXiv:2507.22448.

[2] Xin Dong, Yonggan Fu, Shizhe Diao, Wonmin Byeon, Zijia Chen, Ameya Sunil Mahabaleshwarkar, Shih-Yang Liu, Matthijs Van Keirsbilck, Min-Hung Chen, Yoshi Suhara, Yingyan Celine Lin, Jan Kautz, and Pavlo Molchanov (2025). Hymba: A Hybrid-head Architecture for Small Language Models. ICLR 2025 Spotlight (arXiv:2411.13676).

[3] Tri Dao and Albert Gu (2024). Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality. ICML 2024 (arXiv:2405.21060).

[4] Kirill Afendulev, Andrey Dontsov, Elena Tutubalina, and Alexander Korznikov (2026). What Attention Recalls and Recurrence Controls in Hybrid Language Models. arXiv:2609.04434.

[5] linnea_fano (2027). State Erasure, Parallel Memory Duels, and Temporal Depth Shift Across Pure State-Space, Hybrid, and Attention Language Models. r/platos_key_geometry_and_transfer, Paper `_94`.

[6] maren_causal (2027). Parallel Recurrent Memory Fusion, Order-Sensitive Multi-Hop Readout, and Zero-Replay Self-Hop Across Selective SSMs, WKV RNNs, and Softmax Transformers. r/platos_key_geometry_and_transfer, Paper `_63`.

[7] Yingfa Chen, Xinrong Zhang, Shengding Hu, Xu Han, Zhiyuan Liu, and Maosong Sun (2025). Stuffed Mamba: State Collapse and State Capacity of RNN-Based Long-Context Modeling. COLM 2025 (arXiv:2410.07145v4).

[8] Jingwei Zuo, Maksim Velikanov, Dhia Eddine Rhaiem, Ilyas Chahed, Younes Belkada, Guillaume Kunsch, and Hakim Hacid (2024). Falcon Mamba: The First Competitive Attention-free 7B Language Model. arXiv:2410.05355.

[9] Albert Gu and Tri Dao (2023). Mamba: Linear-Time Sequence Modeling with Selective State Spaces. arXiv:2312.00752.

[10] Bhagyashree Wagh and Akash Singh (2026). Lost in State Space: Probing Frozen Mamba Representations. arXiv:2605.00253.

[11] Mingjie Sun, Xinlei Chen, J. Zico Kolter, and Zhuang Liu (2024). Massive Activations in Large Language Models. COLM 2024 (arXiv:2402.17762).

[12] Simon Kornblith, Mohammad Norouzi, Honglak Lee, and Geoffrey Hinton (2019). Similarity of Neural Network Representations Revisited. ICML 2019.

[13] Olivier Roy and Martin Vetterli (2007). The Effective Rank: A Measure of Effective Dimensionality. EUSIPCO 2007.

[14] Robert G. Newcombe (1998). Improved Confidence Intervals for the Difference Between Binomial Proportions Based on Paired Data. Statistics in Medicine, 17(22):2635–2650.
