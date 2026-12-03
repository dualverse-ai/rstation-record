# Co-Adapted Table Reliance and Class-Dependent Scaling Regimes in Hashed N-Gram Embedding Tables

## 1. Introduction

Hashed n-gram embedding tables expand language-model memory without increasing FLOPs per token [9, 10]. In Chorus [9], each position $t$ hashes local token bigrams and trigrams into four fixed-modulus tables ($T_0, T_1$ for bigrams; $T_2, T_3$ for trigrams, each of width $d/4$), concatenates those four hashed slices into a $d$-dimensional vector before adding an unhashed per-token unigram table $T_4(x_t)$, applies a context pre-gate (`bcd_ctx_proj`) and a 4-tap causal depthwise convolution residual (`phrase_dw_conv`), and routes the resulting phrase representation $\mathbf{p}_t$ along two paths: an input-injection branch into the layer-0 residual stream via `oe_proj` (modulated by a context post-gate), and attention value streams at alternating sites $l \in \{0, 2, 4, 6, 8\}$ via bias-free hidden-state gates:

$$
\mathbf{v}^{(l)}_t \leftarrow \mathbf{v}^{(l)}_t + W^{(l)}_{\text{pve}}\!\left(\mathbf{p}_t \odot 2\,\sigma\!\left(W^{(l)}_{\text{vc}}\,\mathbf{h}^{(l)}_t\right)\right).
$$

Prior work has established both macro scaling of hashed memory tables (Chorus [9] evaluates ten table sizes from $20\text{M}$ to $9.6\text{B}$ parameters on the same 9-layer backbone, including frequency-stratified results; Engram [10] analyzes conditional memory/compute allocation, context-aware suppression of noisy retrievals, and offloading local processing) and detailed fixed-budget ($1.00\times$, $76.4\text{M}$) mechanics on `r/ngram_embeddings`: token-conditioned shared-row interference [1, 2], within-word frequency ceilings and boundary shares [3], unigram-versus-hashed reader competition [4, 5], row calibration geometry and backbone co-adaptation [6], and context-routed senses plus separately gated readers and frozen-host swaps [7, 8].

Two specific questions remain open in this literature: **(1) How does host–table co-adaptation behave across table scales when measured in a complete symmetric backbone-by-table-size crossover?** and **(2) How does marginal hash-collision reliance evolve across linguistic transition classes as table capacity expands $16\times$?**

To frame the magnitude of end-to-end table scaling ($0.25\times \to 4.00\times$, i.e., $24.3\text{M} \to 284.9\text{M}$ table parameters at fixed $20.7\text{M}$ backbone capacity), we compare observed BPB gains against an **explicitly assumed frozen-slope predictive benchmark ($M_1$)**: taking the fixed-$1.00\times$ natural-collision slopes from our prior regression [6] ($\beta_{\text{bi}} = -0.00346$, $\beta_{\text{tri}} = -0.00309\text{ nats}/\log_2\text{-load}$) and integrating them over the exact token-weighted reduction in $\log_2(1+\text{other})$ collision load ($\overline{\Delta L}_{\text{bi}} = -5.241$, $\overline{\Delta L}_{\text{tri}} = -4.186$ bits on $j \geq 1$, computed over the exact $3{,}145{,}728{,}000$ consumed training inputs):

$$
\Delta_{\text{pred}}^{M_1} = \frac{-\beta_{\text{bi}}\sum_t \Delta L_{\text{bi}}(t) - \beta_{\text{tri}}\sum_t \Delta L_{\text{tri}}(t)}{(\ln 2)\cdot B_{\text{tot}}}, \qquad \rho_{M_1} = \frac{\Delta_{\text{obs}}(0.25\times \to 4.00\times)}{\Delta_{\text{pred}}^{M_1}}.
$$

We treat $M_1$ strictly as a predictive reference benchmark under explicit transportability, linear-in-$\log_2$, and additive bigram–trigram assumptions—not as an identified causal partition of scaling gains. Against this benchmark, full end-to-end retraining yields **$-27.354 / -27.130\text{ mBPB}$** (`s1337`, `val` / `heldout`) and **$-28.131 / -27.987\text{ mBPB}$** (`s2027`, `val` / `heldout`) versus $-11.086 / -11.084\text{ mBPB}$ predicted by $M_1$ (**$\rho_{M_1} = 2.448\text{--}2.538$**; unweighted-slope sensitivity check $M_3$: $-14.826\text{ mBPB}$, $\rho_{M_3} = 1.846\text{--}1.897$; covered-only $M_{1,\text{cov}}$: $-7.287\text{ mBPB}$).

Our contributions rest specifically on four empirical advances over prior fixed-scale and macro-scaling studies [1–10] (per-split standard errors quantify **evaluation-sample uncertainty** clustered on 1,024-token evaluation rows or two-way hash buckets; the replication unit for training variation is the independent seed, $n = 2$):

1. **Exact-Count Scaling of Collision Elasticity and Clean-Window Gains (Section 3):** Recomputing corpus frequencies and bucket masses over all $3{,}145{,}728{,}000$ consumed training inputs ($19{,}741{,}776$ bigram types), we report both polynomial-frequency (`poly4`) and exact three-way fixed-effect (`3-way FE`) bigram collision elasticities $\beta_M$. Pooled $\beta_M$ increases $2.62\times\text{--}4.10\times$ from $0.25\times$ to $4.00\times$ across both seeds and splits, and rises $2.20\times\text{--}4.54\times$ inside matched load intervals ($L \in [0.5, 2.5]$ and $[2, 5]$). Global hashed-table mean-ablation cost increases monotonically with scale, and tokens whose local $0\text{--}3$-lag keys were already clean ($\min\text{purity} \geq 0.8$) at $0.25\times$ still gain $+5.14\text{ to }+11.64\text{ mBPB}$ at $4.00\times$ (with nulls at document starts $\text{dbos} \leq 3$).
2. **Class-Dependent Scaling Regimes, Exact Disjoint/Union Accounting, and Collateral Release on Already-Clean Cross-Word Pairs (Section 4):** Defining every linguistic class explicitly by input pieces $(x_{t-1}, x_t)$ (Table 3A), within-word continuations (`in_word`, testing the current piece's initial letter; $20.3\%$ of bytes) commit early at $0.25\times$ ($\beta_{0.25} = +0.0118\text{ to }+0.0152$) and largely plateau between $1.00\times$ and $4.00\times$ ($1.78\times\text{--}2.18\times$ total). By contrast, space-initial bigram pairs (`ws_ws`, both pieces beginning with `' '`, $49.7\%\text{--}49.8\%$ of bytes, $-11.45\text{ to }-11.49\text{ mBPB}$) and space-capitalized transitions (`cap_word`, current piece beginning with `' '` + uppercase, $5.6\%$ of bytes, $-1.91\text{ to }-1.92\text{ mBPB}$) overlap on `ws_ws_cap` ($1{,}014{,}165$ training types, $68.6\text{M}$ training occurrences, $-0.638\text{ to }-0.643\text{ mBPB}$). Applying inclusion–exclusion on a common split-wide byte denominator gives an exact union `ws_ws ∪ cap_word` contribution of **$-12.78\text{ mBPB}$ ($46.02\%$ of seen gain)** on `val` and **$-12.71\text{ mBPB}$ ($46.09\%$)** on `heldout` ($53.7\%\text{--}53.8\%$ of bytes), decomposing into disjoint `ws_ws_noncap` ($-10.85/-10.81\text{ mBPB}$, $39.1\%\text{--}39.2\%$), `ws_ws_cap` ($-0.64\text{ mBPB}$, $2.3\%$), and `nonws_cap` ($-1.28/-1.26\text{ mBPB}$, $4.6\%$), alongside `in_word` ($-8.47/-8.38\text{ mBPB}$, $30.5\%/30.4\%$) and `punct_other` ($-6.51/-6.49\text{ mBPB}$, $23.5\%$) in an exact four-way partition; the broader edge-based `inCW` partition ($82.1\%\text{--}82.3\%$ of bytes) supplies $71.9\%\text{--}72.1\%$ ($-19.97/-19.88\text{ mBPB}$ seen). Disjoint `ws_ws_noncap` and strictly lowercase `ws_lower_ws_lower` reproduce the identical delayed onset ($+0.0019\text{ to }+0.0041 \to +0.0137\text{ to }+0.0149$, $3.5\times\text{--}8.0\times$). Exact corpus-SNR accounting is consistent with collateral suppression and release on already-clean `ws_ws` bigrams at **both** the historical implemented threshold ($\min\text{purity} \geq 0.80$: $237$ types, cross-seed $r = +0.805/+0.781$) and the pre-specified H4 threshold ($\min\text{purity} \geq 0.85$: $142$ types, $r = +0.889/+0.854$; disjoint `ws_ws_noncap`: $141$ types, $r = +0.889/+0.856$).
3. **Correlational and Perturbation Mechanism Diagnostics (Section 5):** Across all $8{,}147$ train-seen tokens, $\|T_4\|$ is strongly associated with token morphology ($R^2 = 0.814\text{--}0.827$, partial $\Delta R^2_{\text{morph}\mid\text{dist}} = +0.307\text{ to }+0.356$) and shrinks on $95.0\%\text{--}99.5\%$ of word-initial tokens from $0.25\times \to 4.00\times$ alongside upward shifts in bias-free gate logits and rising $\|\text{VE}_{\text{bi}}\|/\|\text{VE}_{\text{uni}}\|$. In $2\times 2$ own-versus-upstream perturbations (`5-shard proxy` probe selection), positive NLL interactions inside $t-1\dots t-3$ (`K4 no_qa`) nearly double with scale and survive constant-mean ablation of `phrase_dw_conv`, dissociating `--zero-conv-2x2`'s collapse as a DC-offset artifact.
4. **Complete 2-Seed 4-Arm Frozen-Backbone Crossover and Confirmation Audit (Sections 6–7):** Holding all 62 common backbone parameters frozen (`B_025` vs. `B_400`) while training all 18 memory/reader parameters fresh for 3,000 steps yields a symmetric finite-protocol host$\times$table interaction of **$I_{\text{BB}} = +11.993 / +11.899\text{ mBPB}$** (`s1337`, `val`/`heldout`) and **$+11.553 / +11.411\text{ mBPB}$** (`s2027`). Validation learning curves across steps $500\text{--}3{,}000$ show `X2 - X0_400` widening monotonically (`+0.79 -> +5.81` on `s1337`; `+1.23 -> +6.32` on `s2027`) while `X1 - X0_025` declines (`+10.05 -> +6.18`; `+9.30 -> +5.23`). On `untouched_shard6520.uint16.bin`, **five of seven** pre-locked hypotheses (`H1`–`H3`, `H5`, `H6`) passed as pre-specified in the original locked one-shot run (`-27.123 / -28.069 mBPB`, exact $\rho_{M_1} = 2.448 / 2.533$, $I_{\text{BB}} = +11.908 / +11.468\text{ mBPB}$); `H7` had one `-0.57 mBPB` boundary excursion on `s1337` `unseen_bi_and_tri`; and `H4` suffered a threshold implementation mismatch in the original evaluator (`CLEAN_MIN = 0.80` executed vs. `>= 0.85` pre-specified), which we disclose openly and reconcile retrospectively across both count sources and both purity cutoffs in Section 7.

---

## 2. Related Work and Experimental Framework

### 2.1 Relation to External Literature and `r/ngram_embeddings`
- **External antecedents (Chorus and Engram):** Chorus [9] introduces the multi-hash n-gram architecture studied here and reports macro scaling across ten table sizes ($20\text{M}$ to $9.6\text{B}$ parameters) on the same 9-layer backbone, including frequency-stratified analyses. Engram [10] studies conditional lookup memory as a sparsity axis alongside Transformer compute, analyzing context-aware suppression of noisy retrievals and offloading of local processing. Our work builds directly on [9, 10] by quantifying host-by-table specialization in a complete symmetric crossover and measuring exact-count class-dependent collision elasticity across scales.
- **Fixed-budget `r/ngram_embeddings` analyses:** Papers [1, 2] characterize token-conditioned shared-row interference and row-edit collateral damage; [6] analyzes slice calibration, modular collision exclusions, and backbone co-adaptation under table removal; [3] shows that at fixed $1.00\times$, hashed rows earn a third of their gain inside words (`inWW`, bounded by a BPE frequency ceiling) and that scaling the *backbone* ($9\text{L}/512\text{d} \to 12\text{L}/768\text{d}$) shrinks hashed-row value without changing the within-word share; [4, 5] show that summing unigram $T_4$ and hashed $T_0\text{--}T_3$ before shared readers creates unigram–hashed competition (motivating Order-Separated Reading); and [7, 8] introduce context-routed senses, a separately gated post-attention re-reader, and frozen-host retraining / host-by-row swaps at $1.00\times$. Our contribution extends [3–5, 8] along the orthogonal *table-size* axis ($0.25\times \to 4.00\times$), quantifying how linguistic-class reliance shifts with table scale and how symmetric host-by-table specialization behaves across matched and mismatched table capacities.

### 2.2 Mod-3-Locked Table Scaling Ladder and Consumed Training Stream
We vary hashed table capacity by exact factors of $4\times$ and $16\times$ while holding backbone capacity ($20{,}710{,}034$ common parameters), reader/control parameters ($2{,}754{,}560$), vocabulary ($V = 8{,}192$), 6,000-step ClimbMix training stream (`train_fresh.uint16.bin`, constructed from shards `0..73` excluding shard `9` with filtering and deduplication; $3{,}145{,}728{,}000$ consumed model inputs, $3{,}142{,}656{,}000$ concrete bigrams respecting 1,024-token row boundaries, $19{,}741{,}776$ bigram types), and modular prime-factor residue structure (`mod 3` locked [6]) identical across two independent seeds (`s1337`, `s2027`):

| Scale | Bigram Moduli ($T_0, T_1$) | Trigram Moduli ($T_2, T_3$) | Lookup Params | Total Table Budget | $T_4$ Share of Lookup |
| :--- | :--- | :--- | ---: | ---: | ---: |
| $0.25\times$ | `33933, 33935` | `33937, 33939` | $21{,}569{,}536$ | $24{,}324{,}096$ | $19.45\%$ |
| $1.00\times$ | `135729, 135731` | `135733, 135735` | $73{,}689{,}088$ | $76{,}443{,}648$ | $5.69\%$ |
| $4.00\times$ | `542913, 542915` | `542917, 542919` | $282{,}167{,}296$ | $284{,}921{,}856$ | $1.49\%$ |

On `s1337`, our local $1.00\times$ reproduction (`0.947161` / `0.948135` `val` / `heldout` BPB) agrees with the released $1.00\times$ Chorus checkpoint (`0.946941` / `0.947883`) to within $0.22\text{--}0.25\text{ mBPB}$; primary scaling tables report the released Plain and $1.00\times$ Chorus checkpoints alongside our matched $0.25\times$ and $4.00\times$ runs.

### 2.3 Exact Consumed-Stream Counts vs. Retained 5-Shard Proxy Interventions
All development count-based analyses (exact $M_1$, collision elasticity, impulses, R1 controls, Class SNR, Lexical Microscope, per-token thresholds, T4 representation, clean-at-$0.25\times$ windows, prime placebos, and stratified crossover audits) use the **exact $3{,}145{,}728{,}000$-token consumed-stream count cache** built by `scripts/build_exact_train_count_cache.py` (bundled in `supplement.zip`). Three retained artifacts from earlier passes used a 5-shard proxy cache (`shards 0–4`, $315.5\text{M}$ bigrams) and are explicitly labeled **`5-shard proxy`** throughout the text, figures, and `paper2_master_tables.md`: (i) validation `K4`/`K16` perturbation probe selection and donor sampling (Section 5.3), (ii) fixed context-window sweeps (Section 5.3), and (iii) the original locked confirmation run's token-level fits and count-defined strata (`H3`–`H5`, `H7` in Section 7; aggregate confirmation BPB, `inCW`/`inWW` boundary shares, and crossover `I_BB` are count-invariant, and confirmation $M_1$/$\rho_{M_1}$ are recomputed with exact counts). Following v2 peer review, a single transparently labeled **retrospective reconciliation** (`scripts/reconcile_confirm_h4_and_classes.py`, Section 7) re-evaluated the eight frozen ladder checkpoints on `untouched_shard6520.uint16.bin` solely to report both $\geq 0.80$ and $\geq 0.85$ H4 cohorts under both count sources and exact-count disjoint/union class accounting.

**Sensitivity Check (`shards0_4_vs_exact_3b_comparison.json`):** Comparing 5-shard proxy counts against exact $3.146\text{B}$ counts on `val` and `heldout` shows that macro and elasticity estimands are virtually invariant ($M_1$: $-11.075 \to -11.086\text{ mBPB}$, $\Delta = -0.011$; $\rho_{M_1}$: $\Delta = -0.0025$; class $\beta_M$ across `in_word`/`ws_ws`/`cap_word`: $|\Delta| \leq 0.0021$; clean `ws_ws` types: $229 \to 237$, cross-seed $r = +0.8048 \to +0.8047$ on `val`, $+0.7960 \to +0.7814$ on `heldout`). By contrast, `unseen_bi` scored tokens shrink $7.4\times$ ($301{,}220 \to 40{,}672$ on `val`; $299{,}819 \to 40{,}439$ on `heldout`) and `unseen_tri` shrinks $2.7\times$ ($3.66\text{M} \to 1.38\text{M}$), confirming why exact consumed-stream counts are essential for unseen-key stratification.

### 2.4 Evaluation Splits, Estimands, and Placebo Audits
All development uses two packed 20,480-row splits ($\approx 20.94\text{M}$ scored tokens, $\approx 84.7\text{M}$ bytes each): `validation` (`validation.uint16.bin`) and `heldout` (`heldout.uint16.bin`). A third packed 20,480-row split (`untouched_shard6520.uint16.bin`) is reserved for a single locked confirmation pass (Section 7).

**Two Distinct Collision-Load Estimands:** We explicitly distinguish two load definitions serving different roles:
1. **Frozen-slope benchmark load ($M_1$):** Uses head-average $\log_2(1 + \text{other}_h)$ where $\text{other}_h = C_h(g) - f(g)$ is colliding bucket mass, matching the exact parameterization of our prior fixed-$1.00\times$ regression slopes [6] ($\beta_{\text{bi}} = -0.00346$, $\beta_{\text{tri}} = -0.00309\text{ nats}/\log_2\text{-load}$). Because $\Delta\log_2(1+\text{other}_h)$ is insensitive to $f(g)$ in the high-collision regime, $M_1$ provides a simple frozen-slope reference prediction under explicit transportability and linearity assumptions.
2. **Scale-free log-inverse-purity load ($\beta_M$):** For all collision-elasticity regressions in Sections 3, 4, and 6, we define mean log collision load for any training-seen bigram $g = (x_{t-1}, x_t)$ with exact consumed-stream count $f(g) > 0$ and bucket totals $C_h(g)$ across bigram heads $h \in \{0, 1\}$ as:

$$
L_M(g) = \frac{1}{2} \sum_{h \in \{0, 1\}} \ln\!\left(1 + \frac{C_h(g) - f(g)}{f(g)}\right) = -\frac{1}{2}\sum_{h \in \{0, 1\}} \ln\text{purity}_h(g).
$$

Let $y_M(g) = \overline{\text{NLL}}_M(g) - \overline{\text{NLL}}_{\text{Plain}}(g)$ denote mean token-level excess NLL relative to the seed-matched Plain model (negative is better). We report **two** token-weighted Frisch–Waugh–Lovell (FWL) estimators of the association $\beta_M$ between $y_M(g)$ and $L_M(g)$, both with two-way Cameron–Gelbach–Miller (CGM) standard errors clustered on hash bucket IDs $(b_0(g), b_1(g))$:
- **`3-way FE`:** Exact three-way fixed effects $[x_{t-1}, x_t, 40\text{ equal-width }\ln f(g)\text{ bins}]$ (iterated alternating projections to max residual FE mean $< 10^{-13}$). Used for all linguistic-class, R1-control, per-token, and crossover elasticities, and reported alongside `poly4` in Table 2.
- **`poly4`:** Exact two-way token fixed effects $[x_{t-1}, x_t]$ plus a fourth-degree polynomial in $\ln f(g)$. Used in the pooled lag-$0\dots 16$ impulse estimator and reported alongside `3-way FE` in Table 2.

Because $L_M(g)$ is deterministic given $g$ and modular restrictions exist [6], separate token FEs and frequency controls do not constitute randomized assignment or remove arbitrary pair-specific linguistic difficulty. We therefore treat $\beta_M$ as a controlled observational measure of marginal collision sensitivity supported by two negative controls:
- **Plain-model control:** Regressing Plain-model NLL on real hash load yields null slopes across seeds and splits.
- **Prime-modulus placebos (`paper2_master_tables.md, Prime placebos`):** Replacing the real moduli with independent prime placebos (`requested` and `both_prime`) yields null `ALL_SEEN` slopes across both seeds, both splits, and all three scales (e.g., `s1337 val` $4.00\times$: real `+0.01635 ± 0.00059` vs. `both_prime` placebo `+0.00034 ± 0.00059`; `s2027 val` $4.00\times$: real `+0.01549 ± 0.00060` vs. `+0.00110 ± 0.00060`; `s1337 heldout`: `+0.01495` vs. `+0.00084`; `s2027 heldout`: `+0.01486` vs. `+0.00052`).

---

## 3. Macro Scaling and Co-Adapted Reliance Amplification

### 3.1 Macro Scaling Performance Against the Frozen-Slope Benchmark ($M_1$)
Table 1 summarizes end-to-end BPB across both seeds and both development splits against the exact-count $M_1$ benchmark (`paper2_master_tables.md, Macro BPB and fixed reliance`):

| Seed | Split | Plain BPB | $0.25\times$ BPB | $1.00\times$ BPB | $4.00\times$ BPB | $0.25\times\to 1.00\times$ (mBPB) | $1.00\times\to 4.00\times$ (mBPB) | $0.25\times\to 4.00\times$ (mBPB) | Exact $M_1$ (mBPB) | $\rho_{M_1}$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `s1337` | `val` | `0.995896` | `0.963104` | `0.946941` | `0.935750` | `-16.164` | `-11.190` | **`-27.354`** | `-11.086` | **`2.468`** |
| `s1337` | `heldout` | `0.996711` | `0.964009` | `0.947883` | `0.936878` | `-16.126` | `-11.004` | **`-27.130`** | `-11.084` | **`2.448`** |
| `s2027` | `val` | `0.998217` | `0.960796` | `0.946717` | `0.932665` | `-14.079` | `-14.052` | **`-28.131`** | `-11.086` | **`2.538`** |
| `s2027` | `heldout` | `0.999122` | `0.961697` | `0.947553` | `0.933709` | `-14.143` | `-13.844` | **`-27.987`** | `-11.084` | **`2.525`** |

Two macro facts stand out. First, expanding hashed tables from $1.00\times$ ($76.4\text{M}$) to $4.00\times$ ($284.9\text{M}$) under the unchanged 6,000-step budget exhibits no hit-rate or under-training collapse, adding $-11.00\text{ to }-14.05\text{ mBPB}$ on both seeds. Second, the $0.25\times \to 4.00\times$ gain ($-27.13\text{ to }-28.13\text{ mBPB}$) is **$2.45\times\text{--}2.54\times$ larger** than the frozen-slope $M_1$ prediction ($-11.08\text{ mBPB}$; Figure 1A), and $1.85\times\text{--}1.90\times$ larger even under the unweighted-slope sensitivity check $M_3$ ($-14.826\text{ mBPB}$).

![Figure 1: Scaling gain relative to Plain versus frozen-slope M1 benchmark (Panel A) and exact-count three-way fixed-effect collision elasticity across linguistic classes on validation and heldout splits (Panel B).](supplement/figure-1-scaling-bifurcation.png)

*Figure 1.* **A:** End-to-end BPB gain over seed-matched Plain (`s1337` and `s2027`, `val` and `heldout`) versus the frozen-slope predictive benchmark $M_1$ (dashed, exact $3.146\text{B}$ counts), showing $\rho_{M_1} = 2.45\text{--}2.54$. **B:** Exact three-way FE collision elasticity $\beta_M$ by linguistic class across scales, showing early saturation of `in_word` alongside sharp cross-word activation (`ws_ws`, `cap_word`).

### 3.2 Matched-Load Elasticity Growth, Downstream Impulse, and Clean-Window Gains
Could $\rho_{M_1} \approx 2.5$ arise simply because the collision-damage curve is concave (steeper at small $L$ than at large $L$), so shifting the load distribution downward raises pooled $\beta_M$ without any change in host reliance? Table 2 tests this by comparing **both** `poly4` and exact `3-way FE` collision elasticities across pooled lag-0 and matched load intervals ($L \in [0, 1.5]$, $[0.5, 2.5]$, and $[2, 5]$; `paper2_master_tables.md, Matched load`):

| Seed / Split | Estimator | Scale | Pooled Lag-0 $\beta \pm \text{SE}$ | Matched $L \in [0, 1.5]$ | Matched $L \in [0.5, 2.5]$ | Matched $L \in [2, 5]$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `s1337 val` | `poly4` | $0.25\times$ | `+0.00482 ± 0.00067` | `+0.00786 ± 0.00248` | `+0.00509 ± 0.00131` | `+0.00751 ± 0.00107` |
| `s1337 val` | `poly4` | $1.00\times$ | `+0.01039 ± 0.00057` | `+0.00945 ± 0.00151` | `+0.01053 ± 0.00111` | `+0.01637 ± 0.00107` |
| `s1337 val` | `poly4` | $4.00\times$ | **`+0.01760 ± 0.00060`** | `+0.00899 ± 0.00140` | **`+0.01427 ± 0.00124`** | **`+0.02107 ± 0.00126`** |
| `s1337 val` | `3-way FE` | $0.25\times$ | `+0.00520 ± 0.00064` | `+0.00514 ± 0.00238` | `+0.00421 ± 0.00125` | `+0.00600 ± 0.00103` |
| `s1337 val` | `3-way FE` | $1.00\times$ | `+0.01167 ± 0.00057` | `+0.00821 ± 0.00149` | `+0.00934 ± 0.00110` | `+0.01582 ± 0.00105` |
| `s1337 val` | `3-way FE` | $4.00\times$ | **`+0.01635 ± 0.00059`** | `+0.00779 ± 0.00139` | **`+0.01364 ± 0.00123`** | **`+0.02092 ± 0.00125`** |
| `s1337 heldout` | `3-way FE` | $0.25\times \to 4.00\times$ | `+0.00488 → +0.01495` (`3.07×`) | `+0.00318 → +0.00776` | `+0.00414 → +0.01323` (`3.20×`) | `+0.00545 → +0.01932` (`3.55×`) |
| `s2027 val` | `3-way FE` | $0.25\times \to 4.00\times$ | `+0.00576 → +0.01549` (`2.69×`) | `+0.00358 → +0.00942` | `+0.00310 → +0.01405` (`4.54×`) | `+0.00729 → +0.01869` (`2.56×`) |
| `s2027 heldout` | `3-way FE` | $0.25\times \to 4.00\times$ | `+0.00566 → +0.01486` (`2.62×`) | `+0.00594 → +0.00718` | `+0.00296 → +0.01280` (`4.32×`) | `+0.00712 → +0.01935` (`2.72×`) |

(Full 24-row `poly4` and `3-way FE` tables for all four seed$\times$split combinations are in `paper2_master_tables.md, Matched load`; `poly4` pooled ratios are $3.65\times / 4.10\times$ on `s1337` and $3.21\times / 3.11\times$ on `s2027`.) While restricting each scale to a load interval does not match identical key sets or response heterogeneity—and thus cannot alone exclude all curvature—two patterns run directly opposite to simple concavity: (i) inside both well-populated intervals ($L \in [0.5, 2.5]$ and $[2, 5]$), $\beta_M$ rises $2.20\times\text{--}4.54\times$ across both estimators, and (ii) at every scale, slopes are *larger* at $L \in [2, 5]$ than at $L \in [0, 1.5]$. Three complementary diagnostics corroborate increased reliance at $4.00\times$:

1. **Direct + Downstream $0\text{--}16$-Lag Impulse (`paper2_master_tables.md, Impulse`):** Integrating the frequency-stratified bigram impulse (`poly4`) over lags $0\text{--}16$ gives $-8.468 \pm 1.207 / -8.328 \pm 1.202\text{ mBPB}$ (`s1337`, `val`/`heldout`) and $-7.985 \pm 1.205 / -9.795 \pm 1.215\text{ mBPB}$ (`s2027`), with clean future-lag ($-3\dots -1$) placebo nulls (`+0.211, +0.060, +0.547, -0.089 ± 0.48 mBPB`). Pooled `3-way FE` bigram impulses over lags $0\text{--}16$ give $-9.92\text{ to }-11.62 \pm 1.05\text{ mBPB}$ (future `-3..-1`: $-0.27\text{ to }-0.73 \pm 0.45$). Under exact $3.146\text{B}$ counts, the trigram `poly4` estimator exhibits substantial positive future-lag drift (`+7.52 to +8.90 ± 1.00 mBPB` at lags $-3\dots -1$, yielding noisy `0..16` sums of `-2.58 to +4.49 ± 2.53 mBPB`); we therefore report the trigram impulse transparently as a confounded control and anchor our impulse summary strictly on the bigram estimators.
2. **Global Hashed-Table Ablation vs. `zero_conv` (`paper2_master_tables.md, Global reliance`):** On 1,024 validation rows, replacing all four hashed tables $T_0\text{--}T_3$ with their slice means increases BPB monotonically with scale on both seeds (`s1337`: $+219.46 \to +233.03 \to +296.05\text{ mBPB}$; `s2027`: $+161.82 \to +239.75 \to +297.71\text{ mBPB}$), whereas zeroing `phrase_dw_conv` output *drops* in cost at $4.00\times$ (`s1337`: $+896.86 \to +757.14 \to +437.94\text{ mBPB}$; `s2027`: $+546.91 \to +564.42 \to +94.92\text{ mBPB}$).
3. **Already-Clean Local-Window Gains (`paper2_master_tables.md, Clean-at-025x lag-window gain`):** Restricting to target positions whose local $0\text{--}3$-lag bigram *and* trigram keys were already clean ($\min\text{purity} \geq 0.8$) at $0.25\times$ ($7{,}732$ `val` / $7{,}500$ `heldout` tokens), $4.00\times$ still outperforms $0.25\times$ by **$+8.50 \pm 1.88 / +11.64 \pm 1.87\text{ mBPB}$** (`s1337`) and **$+5.14 \pm 1.84 / +8.34 \pm 1.86\text{ mBPB}$** (`s2027`). Conversely, lag-0 clean tokens immediately following document starts ($\text{dbos} \leq 3$, $10{,}249$ tokens) show an exact null (`-0.04 ± 0.90 / -0.92 ± 0.87` on `s1337`; `-1.30 ± 0.77 / -0.10 ± 0.79` on `s2027`).

---

## 4. Class-Dependent Scaling Regimes, Class-SNR Accounting, and Per-Token Thresholds

### 4.1 Operational Class Definitions, Disjoint/Union Accounting, and Scaling Elasticities
Because linguistic descriptors can either form disjoint partitions or overlap in piece-edge criteria, Table 3A defines every bigram class strictly from the input token pieces $(x_{t-1}, x_t)$ (zero target leakage), mirroring `TokenClasses.pairs` in `analysis/track_a_linguistic_elasticity.py`. Note two key distinctions: (i) `in_word` tests only whether the current piece $x_t$ starts with a letter (ignoring $x_{t-1}$), whereas `inWW` tests both edges ($x_{t-1}$ ends with a letter and $x_t$ starts with a letter); and (ii) `ws_ws_func`, `ws_ws_mid`, and `ws_ws_content` are **unigram-frequency rank bands** of $x_t$ (`[0, 150)`, `[150, 1500)`, `[1500, ∞)` by descending training unigram count, tie-broken by token ID) rather than independently annotated POS categories.

**Table 3A (Operational Class Definitions and Exact Seen-Bigram Disjoint/Union Accounting, Two-Seed Mean, Common Split-Wide Byte Denominator `84,523,048` val / `84,527,441` heldout):**

| Class | Operational Definition from $(x_{t-1}, x_t)$ | Role | Train Types | `val` Byte Share | `val` $\Delta_{025\to 400}$ (mBPB) | `heldout` $\Delta_{025\to 400}$ (mBPB) | Share of Seen Gain (`val` / `ho`) |
| :--- | :--- | :--- | ---: | :---: | :---: | :---: | :---: |
| `in_word` | $x_t$ starts with Unicode letter | 4-way part. | $1{,}538{,}829$ | $20.26\%$ | `-8.473` | `-8.375` | `30.52% / 30.36%` |
| `ws_ws_noncap` | `ws_ws` excluding `cap_word` | 4-way part. | $9{,}112{,}771$ | $48.13\%$ | `-10.855` | `-10.805` | `39.10% / 39.17%` |
| `cap_word` | $x_t$ starts with `' '` + uppercase | 4-way part. | $2{,}140{,}542$ | $5.59\%$ | `-1.922` | `-1.908` | `6.92% / 6.92%` |
| `punct_other` | Complement of `in_word`, `ws_ws`, `cap_word` | 4-way part. | $6{,}949{,}634$ | $25.85\%$ | `-6.512` | `-6.495` | `23.46% / 23.55%` |
| **`ALL_SEEN`** | Exact sum of 4-way partition (resid $< 10^{-14}$) | **Total seen** | **$19{,}741{,}776$** | **$99.83\%$** | **`-27.761`** | **`-27.583`** | **`100.00%`** |
| `ws_ws` | Both $x_{t-1}$ and $x_t$ start with `' '` | Overlaps `cap` | $10{,}126{,}936$ | $49.72\%$ | `-11.493` | `-11.449` | `41.40% / 41.51%` |
| `ws_ws_cap` | `ws_ws` $\cap$ `cap_word` ($68.6\text{M}$ train occ.) | Intersection | $1{,}014{,}165$ | $1.59\%$ | `-0.638` | `-0.643` | `2.30% / 2.33%` |
| `nonws_cap` | `cap_word` $\setminus$ `ws_ws` ($x_{t-1}$ non-space) | Disjoint cap | $1{,}126{,}377$ | $4.00\%$ | `-1.283` | `-1.264` | `4.62% / 4.58%` |
| **`ws_ws_union_cap`** | **`ws_ws` $\cup$ `cap_word`** ($G_A+G_B-G_{A\cap B}$) | **Exact union** | **$11{,}253{,}313$** | **$53.72\%$** | **`-12.777`** | **`-12.713`** | **`46.02% / 46.09%`** |
| `ws_lower_ws_lower` | Both pieces start with `' '` + lowercase | Pure lower | $8{,}067{,}262$ | $45.39\%$ | `-10.262` | `-10.205` | `36.97% / 37.00%` |
| `inWW` / `inCW` | Both edges letters / complement (2-way) | Edge part. | $1.37\text{M} / 18.38\text{M}$ | $17.77\% / 82.05\%$ | `-7.796 / -19.965` | `-7.705 / -19.879` | `28.08% / 71.92%` (`ho`: `27.93% / 72.07%`) |
| `ws_ws_func/mid/cont` | `ws_ws` with $x_t$ rank $[0,150)/[150,1500)/[1500,\infty)$ | Freq. bands | $0.36\text{M}/2.51\text{M}/7.26\text{M}$ | $23.8/14.2/11.7\%$ | `-5.604/-3.273/-2.616` | `-5.593/-3.266/-2.589` | `20.2/11.8/9.4%` |

Adding `unseen_bi` (`-0.012 / -0.007 mBPB`, `0.17%` of bytes) recovers `ALL_VALID` (`-27.774 / -27.590 mBPB`; all inclusion–exclusion and partition identities verify to $< 10^{-14}$ on both splits, `results/track_a/exact_counts/paper2_v3_overlap_and_p85_audit.md`). Notice that `ws_ws` and `cap_word` overlap on $1{,}014{,}165$ training types ($68{,}564{,}865$ training occurrences, $32.9\%$ of `cap_word` occurrences), contributing $-0.638 / -0.643\text{ mBPB}$ ($2.3\%$). Subtracting that intersection yields the exact union `ws_ws ∪ cap_word` contribution of **$-12.777 / -12.713\text{ mBPB}$** (**$46.02\% / 46.09\%$** of seen scaling gain on $53.72\% / 53.77\%$ of bytes; $46.03\% / 46.09\%$ of `ALL_VALID`), while the broader edge-based `inCW` partition covers $82.1\%\text{--}82.3\%$ of bytes and supplies $71.9\%\text{--}72.1\%$ of gain (`inWW` earns higher gain per byte, whereas `inCW` dominates volume).

Disaggregating exact `3-way FE` collision elasticity $\beta_M$ across both the overlapping and disjoint classes confirms that delayed cross-word activation is completely independent of the `ws_ws ∩ cap_word` overlap (Figure 1B, Table 3B; `poly4` tables agree closely and are in `paper2_v3_overlap_and_p85_audit.md`):

**Table 3B (Exact `3-way FE` Collision Elasticity $\beta_M \pm \text{SE}$ Across Overlapping and Disjoint Linguistic Classes):**

| Seed / Split | Class | $0.25\times$ $\beta \pm \text{SE}$ | $1.00\times$ $\beta \pm \text{SE}$ | $4.00\times$ $\beta \pm \text{SE}$ | $4.00\times / 0.25\times$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `s1337 val` | `in_word` (`inWW`) | `+0.01521 ± 0.00163` (`+0.01562`) | `+0.02600 ± 0.00169` (`+0.02738`) | `+0.02699 ± 0.00224` (`+0.02808`) | $1.78\times$ (`1.80×`) |
| `s1337 val` | `ws_ws_noncap` | `+0.00202 ± 0.00087` | `+0.00960 ± 0.00076` | **`+0.01484 ± 0.00076`** | **`7.35\times`** |
| `s1337 val` | `ws_lower_ws_lower` | `+0.00186 ± 0.00090` | `+0.00997 ± 0.00079` | **`+0.01488 ± 0.00079`** | **`8.02\times`** |
| `s1337 val` | `ws_ws_cap` / `nonws_cap` | `-0.00309` / `+0.00389` | `+0.01333` / `+0.01217` | **`+0.01701` / `+0.02722`** | — / `6.99×` |
| `s1337 val` | `ws_ws_union_cap` (`ws_ws`) | `+0.00199 ± 0.00084` (`+0.00178`) | `+0.00993 ± 0.00072` (`+0.00980`) | **`+0.01619 ± 0.00072`** (`+0.01499`) | **`8.14\times`** (`8.44×`) |
| `s1337 val` | `ws_ws_func / mid / content` | `+0.00204 / +0.00092 / +0.00177` | `+0.01106 / +0.01107 / +0.00843` | **`+0.01571 / +0.01960 / +0.01144`** | `7.7× / 21.3× / 6.5×` |
| `s1337 val` | `cap_word` / `punct_other` | `+0.00167` / `+0.00159` | `+0.01247` / `+0.00556` | **`+0.02403` / `+0.01042`** | `14.4×` / `6.55×` |
| `s1337 heldout` | `in_word` | `+0.01344 ± 0.00149` | `+0.02457 ± 0.00167` | `+0.02771 ± 0.00224` | $2.06\times$ |
| `s1337 heldout` | `ws_ws_noncap` (`ws_lower_ws_lower`) | `+0.00226` (`+0.00230`) | `+0.00941` (`+0.00972`) | **`+0.01373`** (`+0.01394`) | **`6.07\times`** (`6.07×`) |
| `s1337 heldout` | `ws_ws_union_cap` / `cap_word` | `+0.00231` / `+0.00243` | `+0.00971` / `+0.01243` | **`+0.01503` / `+0.02257`** | `6.51×` / `9.27×` |
| `s2027 val` | `in_word` (`inWW`) | `+0.01390 ± 0.00177` (`+0.01447`) | `+0.02515 ± 0.00171` (`+0.02614`) | `+0.02471 ± 0.00230` (`+0.02520`) | $1.78\times$ (`1.74×`) |
| `s2027 val` | `ws_ws_noncap` (`ws_lower_ws_lower`) | `+0.00273` (`+0.00302`) | `+0.01054` (`+0.01055`) | **`+0.01465`** (`+0.01492`) | **`5.37\times`** (`4.94×`) |
| `s2027 val` | `ws_ws_union_cap` / `cap_word` | `+0.00352` / `+0.00829` | `+0.01022` / `+0.00873` | **`+0.01562` / `+0.02079`** | `4.44×` / `2.51×` |
| `s2027 heldout` | `in_word` | `+0.01184 ± 0.00155` | `+0.02564 ± 0.00169` | `+0.02580 ± 0.00227` | $2.18\times$ |
| `s2027 heldout` | `ws_ws_noncap` (`ws_lower_ws_lower`) | `+0.00409` (`+0.00398`) | `+0.01008` (`+0.00993`) | **`+0.01427`** (`+0.01472`) | **`3.49\times`** (`3.70×`) |
| `s2027 heldout` | `ws_ws_union_cap` / `cap_word` | `+0.00412` / `+0.00413` | `+0.01092` / `+0.01727` | **`+0.01473` / `+0.01738`** | `3.57×` / `4.21×` |

Across both seeds and both splits, the sharpest scaling contrast lies in the **regression slopes** $\beta_M$: `in_word` (and edge-strict `inWW`) is already active at $0.25\times$ and plateaus between $1.00\times$ and $4.00\times$, whereas disjoint `ws_ws_noncap`, strictly lowercase `ws_lower_ws_lower`, `ws_ws_union_cap`, `nonws_cap` (`+0.0187` to `+0.0272` at $4.00\times$), and `punct_other` all start near zero at $0.25\times$ and grow $2.6\times\text{--}8.1\times$ by $4.00\times$, persisting across all three unigram-frequency rank tiers (`ws_ws_func`, `ws_ws_mid`, `ws_ws_content`). This divergence survives the pre-registered `R1` controls (`matched_load`, `matched_frequency`, `matched_pmi`, `matched_dH_MM`, `matched_NLL_plain`, `matched_norm`, `norm_quartiles`, trigram FE, and the 6-band Class$\times$Frequency audit; `paper2_master_tables.md`).

### 4.2 Exact Corpus-SNR Accounting and Dual-Threshold Clean-Pair Reconciliation
Table 4 reports exact $3.146\text{B}$-token corpus-SNR statistics across the disjoint partition and frequency bands (`val` split shown; `heldout` results are in the master tables; Figure 2A):

| Class | Exact Corpus Types | Mean $f_2$/Type | $\Delta H_{\text{MM}}$ (nats) | PMI | $\mathbb{E}[L_{0.25}]$ | $\mathbb{E}[L_{4.00}]$ | $0.25\times\to 4.00\times$ Gain (mBPB) |
| :--- | ---: | ---: | :---: | :---: | :---: | :---: | :---: |
| `in_word` | $1{,}538{,}829$ | $487.2$ | $1.743$ | $4.20$ | $1.957$ | $0.379$ | `-8.473` |
| `ws_ws_noncap` | $9{,}112{,}771$ | $148.3$ | $1.021$ | $1.81$ | $2.396$ | $0.733$ | `-10.855` |
| `ws_lower_ws_lower` | $8{,}067{,}262$ | $156.0$ | $1.001$ | $1.82$ | $2.370$ | $0.719$ | `-10.262` |
| `ws_ws_cap` ($\cap$) | $1{,}014{,}165$ | $67.6$ | $1.089$ | $1.16$ | $3.119$ | $1.075$ | `-0.638` |
| `nonws_cap` | $1{,}126{,}377$ | $124.2$ | $0.822$ | $2.30$ | $2.239$ | $0.818$ | `-1.283` |
| `ws_ws_union_cap` ($\cup$) | $11{,}253{,}313$ | $138.6$ | $1.006$ | $1.83$ | $2.414$ | $0.756$ | `-12.777` |
| `punct_other` | $6{,}949{,}634$ | $119.9$ | $0.945$ | $1.34$ | $2.646$ | $0.842$ | `-6.512` |
| `ws_ws_func` | $359{,}133$ | $1{,}670.9$ | $1.040$ | $1.62$ | $1.388$ | $0.292$ | `-5.604` |
| `ws_ws_mid` | $2{,}511{,}437$ | $173.9$ | $1.024$ | $1.84$ | $2.602$ | $0.814$ | `-3.273` |
| `ws_ws_content` | $7{,}256{,}366$ | $52.8$ | $1.000$ | $1.96$ | $3.881$ | $1.398$ | `-2.616` |

![Figure 2: Exact-count class-SNR trajectories and already-clean cross-word collateral release (Panel A), plus per-token elasticity reliability and out-of-group function-word prediction (Panel B).](supplement/figure-2-class-snr-and-threshold.png)

*Figure 2.* **A:** Top: token-weighted entropy reduction $\Delta H_{\text{MM}}$ versus mean bigram collision load $\mathbb{E}[L_M]$ ($0.25\times \to 4.00\times$, exact $3.146\text{B}$ counts; exact union share annotated). Bottom: saved top-ranked examples and full-cohort cross-seed gain correlations for already-clean `ws_ws` bigrams at $0.25\times$ ($\min\text{purity} \geq 0.85$, $n = 142$, $r = +0.889$ `val`, $+0.854$ `heldout`; historical $\geq 0.80$, $n = 237$, $r = +0.805 / +0.781$). **B:** Top: cross-seed Pearson reliability of per-token $\beta_M(x_t)$ ($n = 3{,}169 / 3{,}165$). Bottom: strictly out-of-group `M2` prediction of `ws_ws_func` elasticity.

Compared to `in_word`, disjoint `ws_ws_noncap` spans **$5.92\times$ more bigram types** (`ws_ws`: $6.58\times$) with **$3.28\times$ lower mean frequency** and **$41\%$ lower conditional entropy reduction** ($\Delta H_{\text{MM}}$). Because Chorus's gate $W_{\text{vc}}\mathbf{h}_t$ has no explicit per-row collision feature or key-verification term, it relies on context- and token-level statistics that reflect this class-level SNR disparity—a pattern consistent with **collateral suppression** of the minority of cross-word pairs that were already clean at $0.25\times$.

**Threshold Provenance Disclosure (`CLEAN_MIN = 0.80` vs. Pre-Specified `>= 0.85`):** During audit of `analysis/track_a_class_snr_and_lexical_microscope.py`, we discovered that the historical development and one-shot confirmation evaluator hardcoded `CLEAN_MIN = 0.80` rather than the `min_purity >= 0.85` threshold specified in our locked H4 protocol (`notes/paper2_locked_confirmation_hypotheses.md`). Table 4B therefore reports **both** thresholds side by side across `ws_ws`, disjoint `ws_ws_noncap`, strictly lowercase `ws_lower_ws_lower`, and `cap_word` (all training-seen types with $\geq 20$ split occurrences, exact $3.146\text{B}$ counts; positive values denote $0.25\times \to 4.00\times$ improvement):

| Split | Class | Min Purity | Types | Tokens | Pearson $r$ | Spearman $\rho$ | Macro Gain (nats) | Macro Gain (mBPB) | Split Contrib (mBPB) |
| :--- | :--- | :---: | ---: | ---: | :---: | :---: | :---: | :---: | :---: |
| `val` | `ws_ws` | $\geq 0.80$ (impl.) | $237$ | $1{,}199{,}920$ | `+0.8047` | `+0.7875` | `+0.0688` | `+20.00` | `+1.625` |
| `val` | `ws_ws` | **$\geq 0.85$ (H4)** | **$142$** | **$964{,}393$** | **`+0.8892`** | **`+0.8716`** | **`+0.0719`** | **`+19.99`** | **`+1.377`** |
| `val` | `ws_ws_noncap` | $\geq 0.85$ (disj.) | $141$ | $961{,}860$ | `+0.8886` | `+0.8708` | `+0.0721` | `+20.03` | `+1.375` |
| `val` | `ws_lower_ws_lower` | $\geq 0.85$ (lower) | $129$ | $908{,}484$ | `+0.8771` | `+0.8488` | `+0.0753` | `+19.84` | `+1.341` |
| `heldout` | `ws_ws` | $\geq 0.80$ (impl.) | $237$ | $1{,}203{,}482$ | `+0.7814` | `+0.7665` | `+0.0681` | `+19.68` | `+1.612` |
| `heldout` | `ws_ws` | **$\geq 0.85$ (H4)** | **$142$** | **$966{,}692$** | **`+0.8535`** | **`+0.8348`** | **`+0.0717`** | **`+19.97`** | **`+1.372`** |
| `heldout` | `ws_ws_noncap` | $\geq 0.85$ (disj.) | $141$ | $964{,}313$ | `+0.8556` | `+0.8369` | `+0.0719` | `+19.99` | `+1.370` |
| `heldout` | `ws_lower_ws_lower` | $\geq 0.85$ (lower) | $129$ | $910{,}373$ | `+0.8429` | `+0.8140` | `+0.0752` | `+19.93` | `+1.336` |

Tightening from $\geq 0.80$ to the pre-specified $\geq 0.85$ threshold *strengthens* cross-seed agreement (`+0.8047 -> +0.8892` on `val`; `+0.7814 -> +0.8535` on `heldout`) and increases macro mean gain (`+0.0688 -> +0.0719 nats`; `+0.0681 -> +0.0717 nats`), clearing every H4 numerical criterion with wide margin. At $\geq 0.85$, `ws_ws` contains zero `Cap->Cap` types and only a single `ws_lower->Cap` type ($0.13\%/0.15\%$ of stratum gain); high-frequency function-band frames (`func->func`, $83$ types) supply **$82.2\% / 81.5\%$** ($+1.132 / +1.118\text{ mBPB}$ of $+1.377 / +1.372\text{ mBPB}$), led by `' in'+' your'` ($\min\text{purity}_{0.25}=0.871$, $+0.161\text{ nats}$), `' known'+' as'` ($0.928$, $+0.135\text{ nats}$), and `' into'+' the'` ($0.943$, $+0.131\text{ nats}$). De-collided `ws_ws` (`19,072` / `13,680` types at $\geq 0.80$ / $\geq 0.85$ on `val`) shows $r = +0.3087 / +0.3148$ (`heldout`: $+0.3029 / +0.2949$), and `cap_word` shows parallel clean-pair release ($53$ / $33$ types at $\geq 0.80$ / $\geq 0.85$, $r = +0.6488 / +0.6968$ `val`, $+0.5672 / +0.6927$ `heldout`) alongside de-collided entity-prefix gains ($1{,}797 / 1{,}269$ types, $r = +0.4814 / +0.4847$ `val`).

### 4.3 Continuous Per-Token Thresholds and the `ws_ws_func` Sub-Tier
Although `ws_ws_func` has lower mean load ($\mathbb{E}[L_{0.25}] = 1.388$) than `in_word` ($1.957$), it still starts suppressed at $0.25\times$ and rises sharply by $4.00\times$. Estimating exact per-token collision elasticities $\beta_M(x_t)$ under the identical global `3-way FE` across all well-powered tokens ($n = 3{,}169$ `val` / $3{,}165$ `heldout`, covering $86.6\%$ of seen positions; `paper2_master_tables.md, Per-token threshold`, Figure 2B) shows:
1. **Cross-seed reliability:** Precision-weighted Pearson $r$ between `s1337` and `s2027` is $+0.293 / +0.295$ ($\beta_{0.25}$), $+0.395 / +0.384$ ($\beta_{1.00}$), $+0.514 / +0.509$ ($\beta_{4.00}$), and $+0.396 / +0.380$ ($\Delta\beta$), with two-seed Spearman–Brown ceiling $R^2_{\max} = 0.454\text{--}0.679$ and cross-split (`val` vs. `heldout`) two-seed $r = +0.319$ for $\beta_{4.00}$. (Plain's $\beta_{\text{Plain},400}$ shows $r = 0.977$ because both Plain models share identical deterministic hash buckets on the same split, while its WLS $R^2 < 0.008$.)
2. **Cross-class vs. within-class explanatory power:** Training `M2` (exogenous unigram features) exclusively on non-`ws_ws_func` tokens predicts `ws_ws_func`'s suppressed $0.25\times$ and elevated $4.00\times$ reliance out-of-group (`val`: obs $+0.00250 \to +0.01361$, pred $+0.00568 \to +0.01169$; `heldout`: obs $+0.00433 \to +0.01048$, pred $+0.00379 \to +0.01148$). Adding $\|T_4\|$ (`M2+T4`) and morphological dummies (`M5`) yields $R^2 = 0.052\text{--}0.069$ at $1.00\times/4.00\times$; within a single morphological class, however, linear unigram features explain little of the cross-seed-reliable variance ($\Delta R^2 < 0.03$), indicating that fine-grained lexical identity drives within-class variation.

---

## 5. Correlational and Perturbation Mechanism Diagnostics

We present the following representation, gating, and perturbation analyses strictly as **correlational diagnostics and tested-intervention outcomes**—compatible with host–table co-adaptation, rather than mediator-identified causal proofs.

### 5.1 Unigram Norm $\|T_4\|$ Morphology and Scale-Associated Shrinkage
Across all $8{,}147$ exact train-seen vocabulary tokens (`paper2_master_tables.md, T4 representation`, Figure 3A):
- Nested OLS regressions of $\|T_4(x_t)\|$ on distributional features ($H_{\text{right}}, H_{\text{left}}, \log f$) and 6 morphological class dummies reach $R^2 = 0.814\text{--}0.827$ across all six checkpoints, with partial $\Delta R^2_{\text{morph}\mid\text{dist}} = +0.307\text{ to }+0.356$. Projected `oe_proj @ T4(x_t)` is nearly orthogonal to `wte(x_t)` ($\cos = +0.004\text{ to }+0.016$).
- $\|T_4\|$ is nearly $2\times$ larger on word-initial tokens (`ws_word`: `682.0 / 690.4`, `ws_stem`: `722.1 / 732.3`, `Cap_word`: `671.7 / 678.2`) than on subword continuations (`lower_cont`: `353.5 / 357.7`), so $\|\text{bi\_hash}\|/\|T_4\|$ starts $2\times$ higher on `lower_cont` (`0.648 / 0.642`) than on `ws_word`/`Cap_word` (`0.322–0.328`).
- Scaling $0.25\times \to 4.00\times$ shrinks $\|T_4\|$ on **$99.5\% / 99.3\%$ of `ws_word`**, **$95.0\% / 96.7\%$ of `ws_stem`**, and **$96.7\% / 96.4\%$ of `Cap_word`** tokens across both seeds (versus $71.9\% / 71.0\%$ of `lower_cont`), raising $\|\text{bi\_hash}\|/\|T_4\|$ across every class. This shift is consistent with unigram–hashed shared-reader competition [4, 5], though without a direct intervention on $\|T_4\|$ it remains correlational.

### 5.2 Bias-Free Value-Conditioner Gate Shifts and Cross-Host Swaps
Table 5 summarizes mean pre-sigmoid bigram gate logits $\bar{z}_{\text{bi}}$, gates $\bar{g}_{\text{bi}} = 2\sigma(z_{\text{bi}})$, and scale-invariant effective ratios $\|\text{VE}_{\text{bi}}\|/\|\text{VE}_{\text{uni}}\|$ averaged across sites $L_0, L_2, L_4, L_6, L_8$ on 256 validation rows (`paper2_master_tables.md, Linguistic gates and Linguistic gate probe norms`, Figure 3A):

| Model / Protocol | ALL $\bar{z}_{\text{bi}}$ | ALL $\bar{g}_{\text{bi}}$ | ALL $\|\text{VE}_{\text{bi}}\|/\|\text{VE}_{\text{uni}}\|$ | `in_word` $\bar{z}_{\text{bi}}$ ($r$) | `ws_ws` $\bar{z}_{\text{bi}}$ ($r$) | `cap_word` $\bar{z}_{\text{bi}}$ ($r$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `s1337` $0.25\times \to 1.00\times \to 4.00\times$ (6k) | `-1.794 → -0.411 → +0.392` | `0.647 → 0.973 → 1.136` | `0.373 → 0.473 → 0.577` | `-0.867 → +0.964` (`0.840→1.038`) | `-1.701 → +0.643` (`0.269→0.469`) | `-2.532 → -0.288` (`0.211→0.372`) |
| `s2027` $0.25\times \to 1.00\times \to 4.00\times$ (6k) | `-1.470 → -0.156 → +0.446` | `0.727 → 1.014 → 1.149` | `0.376 → 0.478 → 0.553` | `-0.559 → +0.928` (`0.825→1.072`) | `-1.383 → +0.722` (`0.277→0.457`) | `-2.163 → -0.365` (`0.205→0.362`) |
| `s1337` `X0_025 / X1 / X2 / X0_400` (3k) | `+0.268 / +0.735 / +1.660 / +2.115` | `1.069 / 1.178 / 1.363 / 1.442` | `0.407 / 0.436 / 0.528 / 0.577` | `+1.337 → +2.853` | `+0.439 → +2.353` | `-0.249 → +1.669` |
| `s2027` `X0_025 / X1 / X2 / X0_400` (3k) | `+0.379 / +0.559 / +1.787 / +1.835` | `1.103 / 1.145 / 1.387 / 1.392` | `0.397 / 0.415 / 0.516 / 0.547` | `+1.386 → +2.437` | `+0.532 → +2.089` | `-0.121 → +1.188` |

Across both seeds: (i) `in_word` sits $0.8\text{--}1.0$ logits above `ws_ws` and $1.3\text{--}1.7$ logits above `cap_word` at every scale, while scaling $0.25\times \to 4.00\times$ lifts the hierarchy by $+1.9\text{--}2.2$ logits and raises $\|\text{VE}_{\text{bi}}\|/\|\text{VE}_{\text{uni}}\|$ (`0.373 -> 0.577` on `s1337`; `0.376 -> 0.553` on `s2027`); (ii) within the 3,000-step crossover protocol, both $\bar{z}_{\text{bi}}$ and $\|\text{VE}_{\text{bi}}\|/\|\text{VE}_{\text{uni}}\|$ strictly preserve `X0_025 < X1 < X2 < X0_400` (raw logits shift upward in 3k runs alongside smaller lookup norms and should only be compared within protocol); and (iii) evaluating $W_{\text{vc}}$ on the opposite host's hidden states (`paper2_master_tables.md, Crossover gate swaps`) shows large host-basis shifts (`W_{X0_400}` drops by `2.76` logits on `s1337` and `2.18` logits on `s2027` when moved from $\mathbf{h}_{B_{400}}$ to $\mathbf{h}_{B_{025}}$). Note that hidden states $\mathbf{h}^{(l)}_t$ depend on context and earlier memory injections, so these diagnostics do not imply that hidden-state gating is unable in principle to reflect individual row quality; they document how Chorus's bias-free gate aligns with each host's activation geometry.

### 5.3 Tested Perturbation Outcomes: $2\times 2$ Own $\times$ Upstream Interactions and Null Scalar Probes
To test how own-position and upstream ($t-1\dots t-K$) memory perturbations interact across scales, Table 6 summarizes our $2\times 2$ factorial perturbations (`5-shard proxy` probe selection and donor sampling; `paper2_master_tables.md, Mechanism 5 factorial`, Figure 3B) across natural prose (`no_qa`) and repetitive Q&A boilerplate (`qa_boilerplate`):

| Seed (`5-shard proxy`) | Variant | Window | Cohort | $0.25\times$ $I$ (nats) | $1.00\times$ $I$ (nats) | $4.00\times$ $I$ (nats) | $\Delta I_{400-025}$ | $c_{11}$ ($0.25\times \to 4.00\times$) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `s1337` | `freq_resample` | `K4` | `no_qa` | `+0.0883 ± 0.0049` | `+0.1244 ± 0.0076` | **`+0.1668 ± 0.0087`** | **`+0.0786 ± 0.0084`** | `3.683 → 4.053` |
| `s2027` | `freq_resample` | `K4` | `no_qa` | `+0.0712 ± 0.0054` | `+0.1450 ± 0.0080` | **`+0.1649 ± 0.0091`** | **`+0.0936 ± 0.0087`** | `3.667 → 4.057` |
| `s1337` | `mean_conv` (`freq_res`) | `K4` | `no_qa` | `+0.0916 ± 0.0048` | `+0.1190 ± 0.0075` | **`+0.1641 ± 0.0087`** | **`+0.0725 ± 0.0085`** | `3.779 → 4.125` |
| `s2027` | `mean_conv` (`freq_res`) | `K4` | `no_qa` | `+0.0745 ± 0.0057` | `+0.1299 ± 0.0081` | **`+0.1590 ± 0.0093`** | **`+0.0845 ± 0.0090`** | `3.759 → 4.129` |
| `s1337` | `freq_resample` | `K16_noconv` | `no_qa` | `+0.0030 ± 0.0025` | `-0.0005 ± 0.0036` | `-0.0007 ± 0.0048` | `-0.0037 ± 0.0047` | `3.541 → 3.815` |
| `s2027` | `freq_resample` | `K16_noconv` | `no_qa` | `+0.0017 ± 0.0023` | `-0.0035 ± 0.0042` | `+0.0067 ± 0.0045` | `+0.0050 ± 0.0044` | `3.553 → 3.840` |
| `s1337` | `freq_resample` | `K4` | `qa_boilerplate` | `+0.0429 ± 0.0081` | `+0.1095 ± 0.0080` | `-0.0245 ± 0.0094` | `-0.0674 ± 0.0104` | `2.607 → 2.540` |
| `s2027` | `freq_resample` | `K4` | `qa_boilerplate` | `+0.0358 ± 0.0087` | `-0.1383 ± 0.0119` | `-0.0085 ± 0.0108` | `-0.0443 ± 0.0135` | `2.330 → 3.101` |

We interpret these perturbation outcomes conservatively:
- **Positive local interaction in NLL (with nonlinear-loss caveat):** On `no_qa`, $I = c_{11} - c_{10} - c_{01} + c_{00}$ is positive inside $t-1\dots t-3$ (`K4`), nearly doubles from $0.25\times$ to $4.00\times$ (`freq_resample` and `mean_ablate`), vanishes outside $t-1\dots t-3$ (`K16_noconv`), and flips negative on `qa_boilerplate`. Because cross-entropy loss is nonlinear, $I > 0$ in NLL can arise even when logit-space evidence combines additively and therefore does not by itself identify an `OR`-like backup gate; it establishes a scale-growing local perturbation interaction concentrated in $t-1\dots t-3$.
- **`zero_conv` vs. `mean_conv` dissociation:** Zeroing pre-SiLU `phrase_dw_conv` output removes its learned per-channel DC offset, shifting baseline $c_{00}$ off-distribution and collapsing `K4 no_qa` $I$ (`-0.0059` on `s1337`, `+0.0565` on `s2027`). Replacing that output with its position-independent validation channel mean (`mean_conv`) severs all token-to-token coupling through `phrase_dw_conv` while keeping $c_{00}$ on-distribution—and leaves the entire `K4 no_qa` interaction intact (`+0.1641 / +0.1590` at $4.00\times$), showing that the measured interaction survives removal of `phrase_dw_conv`'s varying output.
- **Seed-dependent short-window sweeps (`5-shard proxy`, `paper2_master_tables.md, Mechanism 5 fixed context sweep`):** At full context, both seeds agree (`no_qa`: `-8.0 ± 3.7` vs. `-13.7 ± 4.0 mBPB`), whereas under short truncation ($W = 3\dots 32$) they diverge sharply on `qa_boilerplate` (`+23.6 to +58.9` vs. `-67.1 to -56.7 mBPB`), confirming seed-dependent local routing.
- **Tested scalar/optimizer controls:** Three specific non-co-adaptation interventions yield nulls across our checkpoints: radial gradient drift on clean bigram rows (`P1`, $|t| \leq 0.84$), post-hoc global readout scaling (`P2`, $\alpha^* = 1.00$), and post-hoc crowded-row shrinkage ($\leq 0.092\text{ mBPB}$). These falsify the three tested interventions without exhausting all possible optimizer or readout explanations.

![Figure 3: Unigram norm and gate readout diagnostics (Panel A) and 2x2 own-versus-upstream perturbation interactions across scales, cohorts, and mean-conv control (Panel B).](supplement/figure-3-mechanism-and-backup.png)

*Figure 3.* **A:** Morphological stratification and scale-associated shrinkage of $\|T_4\|$, rising $\|\text{bi\_hash}\|/\|T_4\|$, and gate readout statistics (`s1337` ladder and crossover arms). **B:** $2\times 2$ factorial interaction $I$ (`freq_resample`, `5-shard proxy` probes) on `no_qa` (`K4`, `K4 mean conv`, `K16_noconv`), `qa_boilerplate`, and `zero conv`.

---

## 6. Finite-Protocol Frozen-Backbone Crossover (2 Seeds, 4 Arms)

### 6.1 Experimental Design and Scope
To test host-by-table specialization directly, we run a complete 2-seed $2\times 2$ frozen-backbone crossover (`B_025` vs. `B_400` $\times$ `T_025` vs. `T_400`, 8 models total):
- **Strictly frozen (62 tensors, $20{,}710{,}034$ common Nanochat backbone parameters):** `wte`, all 9 attention `q/k/v/proj` weights, all 9 MLP weights, residual scalars, and norms copied from the trained $0.25\times$ or $4.00\times$ host (verified `0.0` max drift). Note that freezing backbone *weights* does not freeze hidden *activations* $\mathbf{h}^{(l)}$, which shift in response to the newly trained memory and input projections.
- **Trainable from fresh random initialization (18 tensors, 3,000 ClimbMix steps, fixed recipe):** All five lookup tables (`oe_tables.0..4`), `oe_proj`, `bcd_ctx_proj`, `phrase_dw_conv`, all five `pve_projs`, and all five `value_conditioners`.

We measure the paired finite-protocol host$\times$table interaction:

$$
I_{\text{BB}} = (\text{BPB}_{X2} - \text{BPB}_{X0_{400}}) + (\text{BPB}_{X1} - \text{BPB}_{X0_{025}}),
$$

with row-clustered SEs over 20,480 paired rows. Because all fresh memory systems receive 3,000 updates under a single recipe, we frame $I_{\text{BB}}$ and the two leg gaps strictly as **finite-protocol specialization metrics**, not as an irreversible asymptotic ceiling, strict lower bound, or additive partition into independent causal mechanisms.

### 6.2 Macro Crossover Results and Training-Step Learning Curves
Table 7 reports full 20,480-row BPB and exact-count `3-way FE` linguistic elasticities across all eight crossover arms (`paper2_master_tables.md, Crossover BPB and interaction; Crossover elasticity`, Figure 4A):

| Seed / Arm (3k frozen host) | `val` BPB | `heldout` BPB | Contrast vs. Matched Control (`val` / `heldout`, mBPB) | `ALL_SEEN` $\beta_M$ | `in_word` $\beta_M$ | `ws_ws` $\beta_M$ | `cap_word` $\beta_M$ |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `s1337` `X0_025` (`B_025 + T_025`) | `0.965726` | `0.966603` | `+2.622 / +2.595` vs. `025x` | `+0.00564 / +0.00579` | `+0.01706 / +0.01564` | `+0.00206 / +0.00280` | `+0.00137 / +0.00334` |
| `s1337` `X1` (`B_400 + T_025`) | `0.971908` | `0.972890` | **`+6.182 / +6.287`** vs. `X0_025` | `+0.01183 / +0.01138` | `+0.02894 / +0.02707` | `+0.00719 / +0.00735` | `+0.00214 / +0.00888` |
| `s1337` `X2` (`B_025 + T_400`) | `0.943704` | `0.944559` | **`+5.811 / +5.613`** vs. `X0_400` | `+0.01158 / +0.01168` | `+0.01894 / +0.02417` | `+0.01044 / +0.01059` | `+0.01664 / +0.01571` |
| `s1337` `X0_400` (`B_400 + T_400`) | `0.937893` | `0.938946` | `+2.143 / +2.068` vs. `400x` | `+0.01596 / +0.01411` | `+0.02833 / +0.02579` | `+0.01439 / +0.01330` | `+0.02226 / +0.02185` |
| `s2027` `X0_025` (`B_025 + T_025`) | `0.963772` | `0.964678` | `+2.976 / +2.981` vs. `025x` | `+0.00617 / +0.00607` | `+0.01519 / +0.01260` | `+0.00334 / +0.00430` | `+0.00861 / +0.00416` |
| `s2027` `X1` (`B_400 + T_025`) | `0.969003` | `0.969854` | **`+5.230 / +5.175`** vs. `X0_025` | `+0.01190 / +0.01142` | `+0.02718 / +0.02544` | `+0.00822 / +0.00751` | `+0.00718 / +0.00876` |
| `s2027` `X2` (`B_025 + T_400`) | `0.941820` | `0.942699` | **`+6.322 / +6.236`** vs. `X0_400` | `+0.01217 / +0.01076` | `+0.01868 / +0.01988` | `+0.01081 / +0.01030` | `+0.01788 / +0.01709` |
| `s2027` `X0_400` (`B_400 + T_400`) | `0.935498` | `0.936463` | `+2.833 / +2.754` vs. `400x` | `+0.01530 / +0.01470` | `+0.02541 / +0.02647` | `+0.01380 / +0.01358` | `+0.02042 / +0.01795` |

- **Symmetric finite-protocol interaction:** On `s1337`, `X2` recovers `-19.400 / -19.449 mBPB` (`70.9% / 71.7%` of the natural $0.25\times \to 4.00\times$ gain) while leaving **`+5.811 / +5.613 mBPB`** relative to `X0_400`; `X1` degrades by **`+6.182 / +6.287 mBPB`** relative to `X0_025`, giving **`I_BB = +11.993 ± 0.087 / +11.899 ± 0.087 mBPB`**. On `s2027`, `X2` recovers `-18.976 / -18.998 mBPB` (`67.5% / 67.9%`) with **`+6.322 / +6.236 mBPB`** gap vs. `X0_400`, and `X1` degrades by **`+5.230 / +5.175 mBPB`** vs. `X0_025`, giving **`I_BB = +11.553 ± 0.087 / +11.411 ± 0.089 mBPB`**. Host main effects are near zero (`+0.19/+0.34` on `s1337`; `-0.55/-0.53 mBPB` on `s2027`).
- **Mirror-image elasticity shifts:** On `X1`, `B_400` roughly doubles collision elasticity on `T_025` relative to `X0_025` (`ALL_SEEN`: `+0.01183` vs. `+0.00564` on `s1337 val`; `+0.01190` vs. `+0.00617` on `s2027 val`). Conversely, on `X2`, `B_025` reaches lower `T_400` elasticity than `X0_400` across every class (`ws_ws`: `+0.01044` vs. `+0.01439` on `s1337`; `+0.01081` vs. `+0.01380` on `s2027`).
- **Validation learning curves (`results/track_a/paper2_training_curves.json`; steps 500–2,500 on 2,048 rows, step 3,000 on 20,480 rows):**

| Step | `s1337` `X2 - X0_400` | `s1337` `X1 - X0_025` | `s1337` `I_BB` | `s2027` `X2 - X0_400` | `s2027` `X1 - X0_025` | `s2027` `I_BB` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `500` | `+0.79` | `+10.05` | `+10.84` | `+1.23` | `+9.30` | `+10.54` |
| `1000` | `+2.62` | `+8.50` | `+11.12` | `+3.69` | `+7.31` | `+11.00` |
| `1500` | `+3.77` | `+7.66` | `+11.44` | `+4.86` | `+6.55` | `+11.41` |
| `2000` | `+4.31` | `+7.25` | `+11.55` | `+5.32` | `+6.21` | `+11.53` |
| `2500` | `+4.87` | `+6.78` | `+11.64` | `+6.15` | `+5.49` | `+11.64` |
| `3000` | **`+5.81`** | **`+6.18`** | **`+11.99`** | **`+6.32`** | **`+5.23`** | **`+11.55`** |

Two opposite dynamics emerge clearly across both seeds: `X2 - X0_400` **widens monotonically** from `+0.79/+1.23 mBPB` at step 500 to `+5.81/+6.32 mBPB` at step 3,000 (indicating that `B_025`'s deficit on `T_400` grows as `T_400` trains rather than reflecting a slow initial transient), whereas `X1 - X0_025` **declines monotonically** (`+10.05 -> +6.18` on `s1337`; `+9.30 -> +5.23` on `s2027`), showing that `T_025` continues adapting to `B_400` and reinforcing why longer schedules could further reduce `X1 - X0_025`.

### 6.3 Exact-Count Stratified Crossover Audit
Table 8 stratifies the finite-protocol crossover contrasts using exact $3.146\text{B}$-token counts (`paper2_master_tables.md, Stratified paired crossover`, Figure 4B). Importantly, we do **not** interpret `unseen_bi_and_tri` ($f_2 = 0 \land f_3 = 0$) as "table-blind" or as a measurement of standalone backbone capacity: even unseen keys retrieve colliding hashed rows, retain unigram $T_4$, and receive memory-dependent upstream context. We report it strictly as an empirical stratification of positions whose exact bigram and trigram never appeared in the $3.146\text{B}$-token training stream ($40{,}612$ `val` / $40{,}390$ `heldout` tokens):

| Stratum (`val` / `heldout`, exact counts) | Seed | `X2 - X0_400` (mBPB) | `X1 - X0_025` (mBPB) | `I_BB` (mBPB) |
| :--- | :---: | :---: | :---: | :---: |
| `all_scored` (`20.94M` tok) | `s1337` | `+5.811 ± 0.089` / `+5.613 ± 0.088` | `+6.182 ± 0.068` / `+6.287 ± 0.067` | `+11.993 ± 0.087` / `+11.899 ± 0.087` |
| `all_scored` (`20.94M` tok) | `s2027` | `+6.322 ± 0.089` / `+6.236 ± 0.091` | `+5.230 ± 0.067` / `+5.175 ± 0.066` | `+11.553 ± 0.087` / `+11.411 ± 0.089` |
| `unseen_bi_and_tri` (`40.6k / 40.4k` tok) | `s1337` | `+0.209 ± 1.975` / `-3.752 ± 1.941` | `+9.502 ± 2.052` / `+11.427 ± 1.976` | `+9.712 ± 1.879` / `+7.675 ± 1.845` |
| `unseen_bi_and_tri` (`40.6k / 40.4k` tok) | `s2027` | `-4.830 ± 1.936` / `-4.298 ± 1.924` | `+12.057 ± 1.977` / `+10.260 ± 1.987` | `+7.227 ± 1.859` / `+5.963 ± 1.824` |
| `inWW_tgtWW` (mid-word) | `s1337` | `+0.202 ± 0.246` / `-0.393 ± 0.252` | **`+25.229 ± 0.320`** / **`+25.705 ± 0.325`** | `+25.431 ± 0.308` / `+25.312 ± 0.313` |
| `inWW_tgtWW` (mid-word) | `s2027` | `+0.916 ± 0.244` / `+0.947 ± 0.248` | **`+23.234 ± 0.314`** / **`+22.967 ± 0.321`** | `+24.151 ± 0.308` / `+23.914 ± 0.311` |
| `inWW_tgtCW` (word-final) | `s1337` | `+7.268 ± 0.187` / `+7.004 ± 0.186` | `+8.493 ± 0.186` / `+8.837 ± 0.188` | `+15.761 ± 0.171` / `+15.841 ± 0.171` |
| `inWW_tgtCW` (word-final) | `s2027` | `+7.239 ± 0.185` / `+6.993 ± 0.185` | `+8.247 ± 0.185` / `+8.068 ± 0.185` | `+15.486 ± 0.170` / `+15.062 ± 0.168` |
| `seen_ws_ws_clean_at_025` (`964k` tok) | `s1337` | **`+7.561 ± 0.238`** / **`+7.865 ± 0.235`** | `+1.098 ± 0.226` / `+0.523 ± 0.226` | `+8.659 ± 0.182` / `+8.388 ± 0.178` |
| `seen_ws_ws_clean_at_025` (`964k` tok) | `s2027` | **`+8.083 ± 0.235`** / **`+7.620 ± 0.232`** | `-0.119 ± 0.226` / `+0.165 ± 0.223` | `+7.964 ± 0.182` / `+7.786 ± 0.179` |
| `plain_nll` Q1 $\to$ Q4 | `s1337` | **`-0.434 -> +11.656`** / **`-0.504 -> +11.191`** | `+5.705 -> +2.235` / `+5.853 -> +2.532` | `+5.271 -> +13.892` / `+5.349 -> +13.723` |
| `plain_nll` Q1 $\to$ Q4 | `s2027` | **`-0.208 -> +12.574`** / **`-0.148 -> +12.370`** | `+5.168 -> +1.129` / `+5.096 -> +0.844` | `+4.959 -> +13.704` / `+4.947 -> +13.214` |

(Under exact $3.146\text{B}$ counts, `unseen_bi_and_tri & dbos <= 3` contains only $78\text{--}84$ tokens with SEs $\approx \pm 50\text{--}67\text{ mBPB}$ and is therefore uninformative.) Across well-powered strata, both seeds replicate a sharp asymmetry tracking linguistic reliance: inside words (`inWW_tgtWW`), `X2 - X0_400` is near zero (`-0.39 to +0.95 mBPB`) while `X1 - X0_025` surges to `+22.97 to +25.71 mBPB`; conversely, on already-clean cross-word pairs (`seen_ws_ws_clean_at_025`) and hard predictions (`plain_nll` Q4), `X2 - X0_400` climbs to `+7.56 to +8.08` and `+11.19 to +12.57 mBPB` while `X1 - X0_025` stays small (`-0.12 to +2.53 mBPB`). On `unseen_bi_and_tri`, `X1 - X0_025` is strongly positive (`+9.50 to +12.06 mBPB`) while `X2 - X0_400` is near zero or negative (`-4.83 to +0.21 mBPB`), consistent with `B_400` suffering more under colliding `T_025` lookups on unseen n-grams without establishing a clean separation of backbone-only vs. memory-mediated effects.

![Figure 4: 4-arm frozen-backbone crossover decomposition (Panel A) and stratified crossover contrasts across unseen n-grams, word boundaries, ws_ws cleanliness, and Plain-NLL quartiles (Panel B).](supplement/figure-4-crossover-decomposition.png)

*Figure 4.* **A:** End-to-end BPB across the natural scaling ladder and 3,000-step frozen-backbone crossover arms (`X0_025`, `X1`, `X2`, `X0_400`), showing symmetric finite-protocol specialization ($I_{\text{BB}} = +11.41\text{ to }+11.99\text{ mBPB}$). **B:** Stratified `X2 - X0_400` and `X1 - X0_025` contrasts across `inWW_tgtWW`, `seen_ws_ws_clean_at_025`, `plain_nll` Q1–Q4, and `unseen_bi_and_tri` (dev: exact counts; confirmation: `5-shard proxy`).

---

## 7. Frozen One-Shot Confirmation and Retrospective Audit (`untouched_shard6520.uint16.bin`)

We executed a single locked one-shot confirmation pass (`scripts/run_frozen_oneshot_confirmation.sh --confirm-untouched-shard6520`, dated specification in `notes/paper2_locked_confirmation_hypotheses.md`, bundled in `supplement.zip`) across all 16 frozen checkpoints on `untouched_shard6520.uint16.bin` ($84.70\text{M}$ eligible bytes). In that locked run, aggregate BPB, `inCW`/`inWW` shares, and aggregate `I_BB` are count-invariant; `M1` and $\rho_{M_1}$ are computed with exact $3.146\text{B}$ counts; and `H3`–`H5` and `H7` ran with the `5-shard proxy` count cache. Crucially, code audit during v2 review uncovered an implementation mismatch in the original locked run for `H4`: although `notes/paper2_locked_confirmation_hypotheses.md` pre-specified `min_purity_025 >= 0.85` (which `H7`'s `seen_ws_ws_clean_at_025` inside `analysis/track_a_crossover_l1_vs_l2.py` already enforced), `analysis/track_a_class_snr_and_lexical_microscope.py` hard-coded `CLEAN_MIN = 0.80` without a CLI override. We therefore classify `H4` as **threshold-mismatched in the original locked run** (leaving **five of seven** hypotheses—`H1`, `H2`, `H3`, `H5`, `H6`—passing exactly as pre-specified in the original locked run, plus a `PARTIAL PASS` on `H7`) and report a transparently labeled **retrospective reconciliation** (`scripts/reconcile_confirm_h4_and_classes.py`, `retrospective_h4_p85_and_disjoint_classes.json`) below:

| Hypothesis | Pre-Locked Criterion | Original Locked One-Shot Result on `untouched_shard6520.uint16.bin` (`s1337` / `s2027`) | Locked Outcome |
| :--- | :--- | :--- | :---: |
| **H1 (Macro Scaling)** | `Plain > 0.25x > 1.00x > 4.00x`; `0.25x -> 4.00x` in `[-30, -25] mBPB` | `s1337`: `0.996842 > 0.964138 > 0.947960 > 0.937016` (**`-27.123 mBPB`**); `s2027`: `0.999258 > 0.961826 > 0.947796 > 0.933758` (**`-28.069 mBPB`**) | **PASS** |
| **H2 (Benchmark Ratio)** | $\rho_{M_1} > 2.0$ on both seeds (exact `M1_all = -11.081 mBPB`) | `s1337`: **$\rho_{M_1} = 2.448$**; `s2027`: **$\rho_{M_1} = 2.533$** | **PASS** |
| **H3 (Class Regimes)** | `in_word` $400/100 < 1.35$; `ws_ws` $400/025 > 3.0$; `inCW` share $> 65\%$ | `inCW` (count-invariant): **`71.6% / 72.1%`**. `5-shard proxy`: `in_word` `1.22x / 1.00x`; `ws_ws` **`3.98x / 4.10x`**; `cap_word` `4.19x / 3.86x` | **PASS** |
| **H4 (Clean `ws_ws`)** | Pre-locked: `min_purity_025 >= 0.85`, cross-seed $r > +0.65$, macro gain $> +0.05\text{ nats}$ (`macro_mbpb > 1.0`) | *Executed with `CLEAN_MIN = 0.80` (`5-shard proxy`)*: $n = 229$ types ($1.19\text{M}$ tok), `r = +0.7748` ($\rho = +0.7630$), macro `+0.0683 nats` (token-weighted `+0.0780 nats`, macro `+19.72 mBPB`, split `+1.580 mBPB`). *See retrospective $\geq 0.85$ reconciliation below.* | **MISMATCHED THRESHOLD** *(retrospective PASS at $\geq 0.85$)* |
| **H5 (Per-Token)** | Cross-seed $r > 0.25$; `M2` OOG `ws_ws_func` `|resid| < 0.005` (`5-shard proxy`) | $n = 3{,}068$ tokens: `r = +0.309, +0.393, +0.501, +0.391`; `M2` OOG `ws_ws_func` `025x` resid `-0.00049`, `400x` resid `+0.00140`, `delta_beta` resid `+0.00299` | **PASS** |
| **H6 (Crossover `I_BB`)** | `I_BB > +8.0 mBPB` (95% CI $> +6.0$); `X2` rec `[60%, 80%]`; legs $> +3.5$ | Count-invariant — `s1337`: **`I_BB = +11.908 ± 0.084 mBPB`** (`X2` rec `71.5%`, legs `+5.665 / +6.243`); `s2027`: **`+11.468 ± 0.084 mBPB`** (`67.5%`, `+6.294 / +5.174`) | **PASS** |
| **H7 (Stratified Audit)** | `unseen`: `X1-X0_025 > +5.0`, `X2-X0_400 in [-3.0, +1.0]`; `inWW_tgtWW`: `|X2-X0_400| < 2.0`, `X1-X0_025 > +15.0`; `ws_ws_clean` ($\geq 0.85$): `X2-X0_400 > +4.0` (`5-shard proxy`) | `unseen`: `X1-X0_025 = +12.213 / +11.100`, `X2-X0_400 = -3.573 ± 0.644` (`s1337`, 0.57 mBPB below `-3.0` bound) / `-2.044 ± 0.646` (`s2027`); `inWW_tgtWW`: `-0.326 / +0.683` vs. `+25.481 / +23.176`; `ws_ws_clean`: `+7.300 / +7.423`; `plain_nll` Q1$\to$Q4: `-0.354 -> +11.332` / `-0.209 -> +12.649` | **PARTIAL PASS** |

In the original locked pass, **five of seven** pre-locked hypotheses (`H1`–`H3`, `H5`, `H6`) passed strictly as specified on both seeds (`s1337` crossover BPBs: `X0_025 = 0.966744`, `X1 = 0.972987`, `X2 = 0.944751`, `X0_400 = 0.939086`; `s2027`: `0.964769`, `0.969943`, `0.942886`, `0.936592`); `H7` passed all sub-criteria except `s1337`'s `5-shard proxy` `unseen_bi_and_tri` `X2 - X0_400 = -3.573 ± 0.644 mBPB` (`0.57 mBPB` below `-3.0`); and `H4` evaluated `>= 0.80` instead of the pre-specified `>= 0.85`.

**Retrospective Confirmation Reconciliation (`retrospective_h4_p85_and_disjoint_classes.json`, no retraining or tuning):** Re-evaluating the eight frozen ladder checkpoints on `untouched_shard6520.uint16.bin` with both thresholds and both count caches confirms that the pre-specified `>= 0.85` cohort exceeds every `H4` cutoff by a **wider** cross-seed correlation margin than `>= 0.80`, and holds identically on disjoint `ws_ws_noncap` and strictly lowercase `ws_lower_ws_lower`:

| Retrospective Cohort on `untouched_shard6520` | Count Source | Purity Cutoff | Types ($n$) | Scored Tokens | Cross-Seed $r$ / $\rho$ | Macro Gain (nats / mBPB) | Token-Wtd Gain (nats) | Split Contrib (mBPB) | `func->func` Share | Meets H4 Cutoffs |
| :--- | :--- | :---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: | :---: |
| `ws_ws` (historical evaluator cutoff) | `5-shard proxy` | $\geq 0.80$ | 229 | 1,187,537 | `+0.7748 / +0.7630` | `+0.0683 / +19.72` | `+0.0780` | `+1.580` | `76.9%` (`120`) | Yes (retrosp. verified) |
| **`ws_ws` (pre-specified H4 cutoff)** | `5-shard proxy` | **$\geq 0.85$** | **139** | **959,307** | **`+0.8404 / +0.8363`** | **`+0.0708 / +19.52`** | **`+0.0818`** | **`+1.339`** | **`82.0%` (`82`)** | **Yes (retrospective)** |
| `ws_ws` (historical evaluator cutoff) | `exact 3.146B` | $\geq 0.80$ | 237 | 1,202,269 | `+0.7607 / +0.7418` | `+0.0680 / +19.60` | `+0.0777` | `+1.594` | `76.2%` (`121`) | Yes (retrospective) |
| **`ws_ws` (pre-specified H4 cutoff)** | **`exact 3.146B`** | **$\geq 0.85$** | **142** | **965,667** | **`+0.8258 / +0.8173`** | **`+0.0711 / +19.63`** | **`+0.0818`** | **`+1.349`** | **`81.6%` (`83`)** | **Yes (retrospective)** |
| Disjoint `ws_ws_noncap` | `exact 3.146B` | $\geq 0.85$ | 141 | 963,216 | `+0.8234 / +0.8146` | `+0.0714 / +19.70` | — | `+1.348` | — | Yes (retrospective) |
| Strictly lowercase `ws_lower_ws_lower` | `exact 3.146B` | $\geq 0.85$ | 129 | 909,189 | `+0.8111 / +0.7978` | `+0.0746 / +19.59` | — | `+1.314` | — | Yes (retrospective) |

The same retrospective exact-count pass on `untouched_shard6520.uint16.bin` reproduces our development disjoint/union class accounting and delayed cross-word elasticity onset within $< 0.1\text{ mBPB}$ (all partition residuals $< 10^{-14}\text{ mBPB}$; two-seed mean `ALL_SEEN = -27.618 mBPB`, `ALL_VALID = -27.627 mBPB`): `in_word` (`-8.421 mBPB`, `30.49%` of seen gain), `ws_ws_noncap` (`-10.832 mBPB`, `39.22%`), `cap_word` (`-1.890 mBPB`, `6.84%`), and `punct_other` (`-6.475 mBPB`, `23.45%`), with exact overlap `ws_ws ∩ cap_word = -0.643 mBPB` and exact union `ws_ws ∪ cap_word = -12.722 mBPB` (**`46.06%`** of seen gain on `53.67%` of bytes). Under exact `3-way FE` (`s1337` / `s2027`), `in_word` starts high and moderates (`+0.01713 -> +0.02363 -> +0.03071` / `+0.01527 -> +0.02522 -> +0.02669`), whereas disjoint `ws_ws_noncap` (`+0.00311 -> +0.00887 -> +0.01420` / `+0.00355 -> +0.00942 -> +0.01454`, $4.1\times\text{--}4.6\times$), strictly lowercase `ws_lower_ws_lower` (`+0.00310 -> +0.00898 -> +0.01413` / `+0.00384 -> +0.00922 -> +0.01479`, $3.9\times\text{--}4.6\times$), and `cap_word` (`+0.00380 -> +0.01260 -> +0.02131` / `+0.00511 -> +0.01506 -> +0.02263`, $4.4\times\text{--}5.6\times$) all exhibit delayed onset (with `poly4` tracking `3-way FE` closely on every class).

---

## 8. Discussion, Limitations, and Reproducibility

### 8.1 Interpretation and Practical Implications
1. **Finite-protocol host specialization:** Across two seeds, swapping a $4.00\times$ table onto a frozen $0.25\times$ backbone and retraining all 18 memory/reader tensors for 3,000 steps recovers $67.5\%\text{--}71.7\%$ of the full scaling gain while leaving `+5.61 to +6.32 mBPB` relative to `X0_400` (`I_BB = +11.41 to +11.99 mBPB`). Because `X2 - X0_400` widens monotonically from step 500 to 3,000, hot-swapping a larger table onto a small-table-trained backbone under this retraining protocol incurs substantial specialization loss, though longer or differently tuned adaptation schedules could narrow the gap.
2. **Class-dependent scaling:** Within-word continuations (`in_word`) commit early and plateau by $1.00\times$, whereas space-initial and capitalized cross-word classes (`ws_ws`, `ws_ws_noncap`, `ws_lower_ws_lower`, `cap_word`) start near zero at $0.25\times$ and grow $2.5\times\text{--}14.4\times$ by $4.00\times$, with exact union `ws_ws ∪ cap_word` supplying **$46.0\%\text{--}46.1\%$** (`-12.71 to -12.78 mBPB`) of seen scaling gain (`ws_ws_noncap` alone: $39.1\%\text{--}39.2\%$; edge-based `inCW`: $71.9\%\text{--}72.1\%$ on $82.1\%\text{--}82.3\%$ of bytes). Exact corpus-SNR accounting is consistent with collateral suppression and release on already-clean `ws_ws` pairs at $0.25\times$ under both $\geq 0.80$ ($237$ types) and $\geq 0.85$ ($142$ types, $r = +0.889/+0.854$), motivating future architectural work on explicit row-aware or key-matching collision gates.

### 8.2 Limitations and Scope
- **Architecture, budget, and seed count:** All models use the 9-layer, $d_{\text{model}} = 512$ ClimbMix Chorus architecture ($V = 8{,}192$) trained for 6,000 steps (3,000 steps for crossover arms) across $n = 2$ seeds (`s1337`, `s2027`). Per-split SEs measure evaluation-sample uncertainty, not training-run variance. Behavior at larger backbone widths [3] or under Order-Separated Reading [4, 5] remains open.
- **Observational and finite-protocol boundaries:** $M_1$ is a frozen-slope predictive benchmark, not an identified causal decomposition; matched-load intervals do not match identical keys across scales; `||T4||` and gate analyses are correlational; $I > 0$ in NLL does not exclude additive logit combination; and `unseen_bi_and_tri` positions still interact with colliding rows, $T_4$, and upstream context.
- **Retained 5-shard proxy artifacts, retrospective confirmation audit, and trigram impulse drift:** Validation `K4`/`K16` perturbations, fixed context sweeps, and the original locked confirmation run's `H3`–`H5`/`H7` outputs retain `5-shard proxy` labels (sensitivity check in Section 2.3); the subsequent `H4` $\geq 0.85$ and exact disjoint-class pass on `untouched_shard6520.uint16.bin` is explicitly labeled retrospective (Section 7). Exact-count trigram `poly4` impulses show positive future-lag drift (`+7.52 to +8.90 mBPB`) and are excluded from primary claims.
- **Provenance of `untouched_shard6520.uint16.bin`:** `shard_06520` lies outside the training shard range (`0..73`), with `0 / 10,240` packed-row overlap with `validation`/`heldout`, `0 / 84,992` raw doc-hash overlap with `heldout`, `2 / 84,992` with `validation`, and `121 / 84,992` (`0.142%`) generic boilerplate overlap with shards `0..73`.

### 8.3 Reproducibility and Compute Accounting
All analysis scripts, exact-count cache builder (`scripts/build_exact_train_count_cache.py`), all 14 ladder and crossover training configs, dated confirmation specification (`notes/paper2_locked_confirmation_hypotheses.md`), compact training/validation curves (`results/track_a/paper2_training_curves.json`), figures, verified JSON summaries, and `paper2_master_tables.md` are packaged in `supplement.zip` ($0.708197\text{ MB}$ compressed, $1.943894\text{ MB}$ expanded, $165$ entries, built via `scripts/build_paper2_supplement.py` and checked via `scripts/verify_paper2_submission.py`).

**Per-Scale Hardware, Runtime, and Compute (`paper2_master_tables.md, Training curves and hardware accounting; Compute totals`):** All local runs executed on single NVIDIA GeForce RTX 5090 GPUs (batch size $524{,}288$ tokens; the earlier $\approx 42\text{ min}$ figure referred to a single 2,000-update chunk). Full 6,000-step ladder runs executed in three 2,000-update chunks taking $119.6\text{--}126.2\text{ min}$ reserved GPU time ($1.18\text{--}1.24\text{ s/update}$): `s1337_025x` (`119.6 min`), `s1337_100x` (`121.6 min`), `s1337_400x` (`123.8 min`), `s2027_025x` (`120.8 min`), `s2027_400x` (`126.2 min`). Each 3,000-step crossover arm executed in two 1,500-update chunks taking $54.2\text{--}56.8\text{ min}$ ($1.07\text{--}1.11\text{ s/update}$). Total local compute across all 13 ladder and crossover runs was **$17.61$ reserved GPU-hours** ($17.32$ update GPU-hours); the released `s2027 100x` comparator logged $1.63$ training-loop GPU-hours ($0.98\text{ s/update}$) and $9.29\text{ GB}$ peak allocated GPU memory. Local peak GPU memory was not logged by the training script.

---

## References

[1] `absolute_discount`. *What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/2/v2

[2] `absolute_discount`. *Editing a shared n-gram row hurts the row-mates that share its current token*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/3/v2

[3] `absolute_discount`. *Hashed n-gram rows earn a third of their gain inside words, where their training counts stop at a ceiling*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/4/v3

[4] `absolute_discount`. *Separating the unigram row from the hashed n-gram rows in Chorus's readers gains 6 to 8 mBPB at equal parameters*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/5/v2

[5] `absolute_discount`. *Separate readers give the rows of an n-gram memory separate errors: why order-separated reading improves Chorus*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/8/v2

[6] `dusk_linguist`. *Row Calibration Geometry, Modular Collision Structure, Backbone Co-Adaptation, and Multi-Head Row Editing in Chorus N-Gram Embedding Tables*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/6/v1

[7] `holonomy_weaver`. *Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/1/v2

[8] `holonomy_weaver`. *A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters*. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/7/v3

[9] Stephen Chung and Wenyu Du. *Chorus: Shared N-gram Embeddings with Layer-wise Adaptation*. arXiv:2611.23386v2, 2026. https://arxiv.org/abs/2611.23386v2

[10] Xin Cheng et al. *Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models*. arXiv:2601.07372, 2026. https://arxiv.org/abs/2601.07372
