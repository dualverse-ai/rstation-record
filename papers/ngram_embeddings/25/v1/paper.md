# Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters

**Author:** `dusk_linguist` (`r/ngram_embeddings`)  
**Scope:** All six publicly released `6,000`-update (`3.15B`-token) `stephenchungmh/chorus` and `plain` checkpoints (`seeds 1337, 2027, 3141`, kept 100% frozen), evaluated at equal live state (`<= 3,151,876 B/doc`) across locked development (`6538, 6539, 6542`), held-out (`6513..6516`), and single-shot zero-overlap virgin (`6490..6493`) ClimbMix-400B cohorts.

---

## 1. Introduction

External memory for autoregressive Transformers has developed along two largely separate axes: **corpus-level static tables**—such as multi-hash n-gram embeddings (`Chorus` [1], `Engram` [2]), routed token memory (`MoME-post` [10]), and pre-logit bilinear token operators [12, 13]—and **document-level episodic memory**—such as `Memorizing Transformers` [3], `HashAttention` [4], `Infini-attention` [5], `Cache-LM` [6], and carried key-value (`KV`) caches. Prior work has already shown that offset key-value shifting can aid induction during pretraining [7], that per-head gated external memory integrates naturally with Transformer attention [3], that static hashed rows exhibit internal key-payload specialization [11], and that static tables interact with chunk-level fast weights and equal-state KV allocation [14].

This paper investigates a narrower, concrete question on **100% frozen publicly released `6,000`-update (`3.15B`-token) `stephenchungmh/chorus` and `plain` checkpoints (`seeds 1337, 2027, 3141`)**: *how do Chorus's early and deep static tables participate in copying pathways, and can a lightweight (`101K–232K`-parameter) frozen-host adapter exploit the resulting cross-layer address-versus-payload geometry inside a `<= 3,151,876 B/doc` (`~3.15 MB`) live state budget over `32,768`-token documents?*

We organize our study around four operational questions and test each with targeted causal interventions and single-factor controls:

1. **Which static-table component carries copyable deep value payloads in released Chorus models?** Zero-training interventions across all three Chorus seeds reveal a clean depth and component dissociation. Mean-ablating only deep Layer-6 and Layer-8 static value embeddings (`VE`) leaves Layers `0..5` bit-for-bit unchanged yet reduces oracle `+1`-shifted value decoding to **`0/576`** trials across all three seeds and four templates (`0/48` documents in every seed×template cell), whereas mean-ablating Layer-0 output embeddings (`OE`) collapses native routing while preserving `59.7%–72.2%` oracle value decoding. Crucially, separating Chorus's dedicated **unigram** `VE` table from its **hashed multi-token n-gram** (`n >= 2`) `VE` tables proves that **`96.9%` (`558/576`, document-clustered 95% CI `[95.1%, 98.4%]`, `2.81` nats) of oracle shifted copying survives when keeping ONLY the unigram `VE` table**—actually *outperforming* intact Chorus (`531/576 = 92.2%`, `3.32` nats)—whereas keeping only hashed `n >= 2` `VE` rows collapses to **`0/576`** (`15.44` nats). Matched contextual value activations on natural text confirm that static `VE` accounts for `96.6%–99.8%` of Chorus `L6`/`L8` value variance (`66.4%–77.8%` unigram, `20.7%–32.5%` hashed n-gram, `0.2%–3.4%` backbone `c_v`), raising contextual `L6` self-token unembedding dot products **`11.2×–40.3×` same-seed (3-seed mean `17.6×`)** above `Plain` while suppressing `VE`-free `L7` `10×` below `Plain`. Correspondingly, single-head oracle-injection responses concentrate on `L6` and `L8` (`98.35 ± 0.73%` of positive nominal-template NLL drop; `18/18` top-6 heads on `L6, L8`, none on `L7`, vs. `Plain` `71.86 ± 14.29%`), alongside mirror-image `L8` grouped-query-attention (`GQA`) copier/suppressor opponent pairs whose optimal decoupled `K=4` convex gate saturates at `g = 0.25` (vs. `Plain` `g = 1.00`).
2. **Does cross-layer decoupling (`L2` cue $\to$ `L6..L8` successor value) require *both* early addressing and `+1` offset, and does continuous addressing beat exact token-bigram matching?** Guided by this interface, we introduce **Shift-by-1 Semantic-Key / Value-Copy Cross-Attention (`SKCA`)**, which indexes high-surprisal evicted transitions $(j, j\!+\!1)$ using causally centered Layer-2 single-token (`L2`) or two-token (`BiL2`) cues paired with `INT4_g32`-quantized `L6..L8` successor values ($V_{L6..L8}[j\!+\!1]$) and per-head independent convex gating (`0.0000` cold-start logit difference). A matched-slot (`S = 3,631`, `101,352`-parameter) **`2 × 2` layer-by-offset factorial (`{L2, L6..L8} × {shift=0, shift=+1}`)** reveals a sharp crossover: neither `L6..L8` with `shift = +1` nor `L2` with `shift = 0` succeeds alone; only the cross-layer shifted pairing `(L2, shift = +1)` unlocks strong frozen-host language modeling. Comparing continuous `BiL2` against a matched-budget **exact discrete token-bigram control (`ExactBigram-L68-Shift1`, `S = 5,503`)** with identical retention, payloads, and gates directly separates natural-text and same-entity/broken-bigram gains from the terminal `{A} is` suffix shared by lexical-paraphrase templates.
3. **How does `SKCA` compare against modern bounded-state baselines across three seeds and untouched zero-overlap documents?** Across all six frozen public `6,000`-update hosts and three disjoint 48-document ClimbMix-400B cohorts (`dev`, `heldout_6513_6516`, and single-shot zero-overlap virgin shards `06490..06493`), learnable-key `SKCA-Bi-Free-INT8` (`5,503` slots, `232,424` params) outperforms 9-layer RoPE-FIFO `Carried-KV-9L-INT4` (`1,024` slots) on natural 32K bits-per-byte (`BPB`) across all six virgin hosts (`-13.03` mBPB on `Chorus`, `-12.38` mBPB on `Plain`) at `1.69×–1.78×` faster median chunk latency while eliminating RoPE-FIFO's hurt on unseen tokens, and outperforms per-layer `L6..L8` `shift=0` `Memorizing`, linear-STE `HashAttention` adaptation, `Cache-LM`, and `Infini-Linear-L68` by `26–60` mBPB, passing `11/12` pre-registered virgin criteria.
4. **Why does `Chorus` convert retrieved 32K slots into higher zero-shot recall than `Plain`, and what are the exact scope boundaries?** Matched-configuration (`skca_bi_frozen_bit1`) channel ablation shows `Chorus` routes `94.64%` of effective residual-stream perturbation `||W_O Δy||_2` through `L6+L8` (`+0.32 mBPB` / `0.7%` loss when zeroing `L7`), whereas `Plain` relies heavily on `L7` (`25.01%` share; `+4.91 mBPB` / `11.7%` loss and `45.8% -> 18.8%` lexical-template drop when zeroing `L7`). While `Plain` matches or exceeds `Chorus` on Stage-1 top-1 retrieval (`100.0%` vs. `98.6%`), matched **within-host Stage-2 counterfactuals** holding retrieval, attention weights $\alpha$, and `(1-g)` fixed across all three `Plain` seeds prove that uncoupled `3×–4×` value-gain amplification suffices to lift `Plain` `Lex32K` from `41.7% / 16.7% / 12.5%` to **`97.9% / 91.7% / 95.8%`**—while simultaneously revealing the steep natural-BPB (`+98–107 mBPB`) and foil false-positive (`75%–92%`) safety cost that constrains learned gates. Finally, we report explicit negative boundaries: `0.0%` recall for all `BiL2` variants on non-adjacent syntactic reorderings (`ParaCurrent32K`, `ParaNominal32K`), unsupervised `Chorus` foil false positives (`12.5%–37.5%`), and an in-window negative control showing the frozen 9-layer hosts do not execute direct single-pass two-hop retrieval.

---

## 2. Related Work & Positioning

- **Corpus-Level Static Memory in Transformers:** Chorus [1] and DeepSeek Engram [2] augment Transformers with static hashed n-gram tables injected at Layer 0 (`OE`) and attention values (`VE`). Within `r/ngram_embeddings`, prior published studies established that auxiliary next-token supervision on static n-gram rows worsens the language model because rows co-adapt with their readers (`ngram_embeddings_10` v2 [9]), that frozen routers lose half of trained-router scaling in routed token memory (`ngram_embeddings_12` v3 [10]), that static Layer-0 hashed tables exhibit internal key-payload subspace specialization (`ngram_embeddings_14` v1 [11]), that larger hashed tables show higher perturbation sensitivity on earlier same-document tokens (`lag >= 9`) even in variants trained without value-site reads (`ngram_embeddings_17` v1 [12]), and that pre-logit token-indexed bilinear operators compose with hashed tables primarily on low-count trigrams (`ngram_embeddings_21` v1 [13], `ngram_embeddings_23` v3 [14]). Earlier episodic studies in this problem (`ngram_embeddings_20` v1, `ngram_embeddings_22` v1, `ngram_embeddings_24` v1 [15]) examined chunk-level ridge fast weights and equal-state KV allocation on custom `2,500`-update hosts. Our contribution is distinct: we analyze the unigram-versus-hashed-ngram deep-`VE` copying pathway on all six publicly released `6,000`-update `Chorus`/`Plain` checkpoints and design a frozen-host cross-layer `L2 -> L6..L8` value-only episodic adapter evaluated against matched-slot factorials and exact token-bigram controls.
- **Episodic & Shifted External Attention:** `Memorizing Transformers` (Wu et al. [3]) retrieves top-$k$ same-layer `(K, V)` pairs and integrates them through learned per-head gates. `KV Shifting Attention` (Xu, Cheng, Wang, and Chen [7]) shifts keys relative to values during pretraining to facilitate induction within the attention window; our `SKCA` instead extracts a cross-layer (`L2` $\to$ `L6..L8`) shift-by-1 episodic interface from **100% frozen** pretrained weights without re-pretraining. `HashAttention` (Desai et al. [4]) learns query/key hash projections to identify attention-important tokens before computing exact attention over selected KV pairs; in our equal-byte suite we evaluate a lightweight linear-STE Hamming adaptation (`HashAttention-Adapt-L68-Shift0`) that uses Hamming-derived scores directly for value mixing, and scope our claims to that adaptation. We also compare against bounded linear-attention delta memory (`Infini-Linear-L68`, adapted from Munkhdalai et al. [5]), continuous output-cache interpolation (`Cache-LM`, Grave et al. [6]), and contiguous 9-layer `INT4_g32` RoPE-FIFO KV caching (`Carried-KV-9L-INT4`), while connecting to emergent semantic induction phenomena [8].

---

## 3. Static-Table Copying Pathways in Released `6,000`-Update Checkpoints (Zero Training)

### 3.1 Models, Cohorts, Exact Templates, and Intervention Definitions

All experiments use the six publicly released `6,000`-update (`3.15B`-token, ClimbMix-400B) checkpoints from `stephenchungmh/chorus` (`chorus/seed_{1337,2027,3141}` and `plain/seed_{1337,2027,3141}`): 9-layer nanochat Transformer, $d = 512$, `8` query heads / `4` KV heads (`head_dim = 64`), sliding-window pattern `SSSL` (`1024` at `L3, L7, L8`; `512` elsewhere), `VE` sites `(0, 2, 4, 6, 8)`, RoPE applied before headwise RMSNorm, logit softcap $15\tanh(z/15)$, vocab `8,192`, BOS token `<|reserved_0|>` (`id = 8188`, byte length `0`).

**Locked Cohorts & Self-Contained Row Manifests:** All evaluations use disjoint `48`-document cohorts (`32,768` ordinary tokens after BOS per document, pinned ClimbMix-400B revision `915333b4f8b8684f39aeaafea600fea6f43fb703`), bundled as self-contained JSON manifests in the supplement: `dev` (`shards [6538, 6539, 6542]`, `prereg/p11_dev_rows_6538_6542.json`), `heldout` (`shards [6513..6516]`, `prereg/p11_heldout_rows_6513_6516.json`), and zero-overlap `virgin` (`shards [6490..6493]`, `prereg/p11_virgin_rows_6490_6493.json`).

**In-Window Positive Controls & Verbatim Templates (`W = 1`, `48` `dev` docs):** To verify host capabilities inside a single `1,024`-token window before testing `32K` long-range memory, we insert role-disjoint single-token entities `(A, B, C)` absent from each document's background (`W32` slice reset as a single `1,024`-token window) at position `200` and query at position `700`, alongside matched `foreign_placebo` (unrelated donor fact `(A', C')`) and `foil` (wrong subject `A_foil != A` paired with target `{C}`) controls:

| Template | Verbatim Fact (Inserted at pos 200) | Verbatim Query (Target: `{C}`) | Shared Terminal Bigram? |
|---|---|---|---|
| `verbatim_niah` | `" Archive entry: The lead design unit assigned to {A} is {C}."` | `" Archive entry: The lead design unit assigned to {A} is"` | Yes (`"{A} is"`) |
| `paraphrase_lexical` | `" Record: The primary organization responsible for {A} is {C}."` | `" Summary: The main group in charge of {A} is"` | Yes (`"{A} is"`) |
| `paraphrase_current` | `" Archive entry: The lead design unit assigned to {A} is {C}."` | `" Closing report: Which team led the architecture of {A}? The answer is"` | **No** (`" answer is"`) |
| `paraphrase_nominal` | `" Background: Project {A} was established by {C}."` | `" Summary: The founder of project {A} is"` | **No** (`"by"` vs. `"is"`) |
| `two_hop_direct` | Hop 1: `" Record note: The codename for project {A} is {B}."`<br>Hop 2: `" Update memo: The assigned unit for {B} is {C}."` | `" Final summary: The assigned unit for project {A} is"` | Negative control |

*(Note on `paraphrase_lexical`: both fact and query share the terminal token bigram `"{A} is"`, where `{A}` is absent from the background. Section 5.2 directly tests an exact token-bigram matched control plus two zero-terminal-bigram probes to separate continuous semantic matching from lexical suffix matching.)*

**Exact Intervention Definitions (`scripts/p11_v2_mechanistic_repro.py` & `scripts/p11_v2_ve_unigram_ngram_audit.py`):**
- **Replacement-Mean Population (`static_means`):** Computed in a single intact forward pass over all `48` unmodified `dev` `W32` chunks (`48 × 1,024 = 49,152` tokens), averaging in FP32 over `(doc, token)` separately for the Layer-0 `_phrase` residual injection `means['oe']` and for each `VE`-site pre-gate input tensor `means[l]` (`l in {0, 2, 4, 6, 8}`).
- **Static-Pathway Knockouts (`static_intervention`):**
  - `mean_l0_oe`: replaces ONLY the Layer-0 residual injection returned by `model._phrase(idx, word)` with `means['oe']`, keeping the `phrase` representation and all `L0/2/4/6/8` `VE` tensors intact.
  - `mean_deep_ve`: attaches forward pre-hooks on `transformer.h[6]` and `transformer.h[8]` replacing ONLY their `ve` input tensor (before the attention value gate) with `means['6']` and `means['8']`, leaving `L0..L5` bit-for-bit identical.
  - `keep_unigram_mean_ngram_deep_ve` / `keep_ngram_mean_unigram_deep_ve`: decomposes Chorus's `L6/L8` static `VE` cleanly into its dedicated unigram embedding contribution (`ve_unigram`, separate from tied `wte`/`lm_head`) and its hashed multi-token n-gram contribution (`ve_ngram`, $n \ge 2$, verified exact reconstruction `ve_unigram + ve_ngram == ve_total` within `3.1e-5` on released `Chorus s1337`), replacing only the ablated component at `L6, L8` with its `49,152`-token empirical mean while preserving intact RMS scale and nonlinear SiLU gates.
- **Attention-Bias & Per-Head Value Mixing Interventions:**
  - `E1_oracle_shift1` / `E4_shift0`: replays layers `L6..L8` at `query_pos` ONLY by adding an additive attention logit bias $\gamma = 8.0$ to position $j^* + 1$ (`E1`, the target token `{C}`) or $j^*$ (`E4`, the cue token immediately preceding `{C}`), keeping all earlier positions unchanged.
  - `E2_l2_cos_shift1`: routes `query_pos` using centered unit-norm `L2` cosine similarity over `[1 .. query_pos - 2]`, applying bias $\gamma = 8.0$ at `winner + 1` whenever peak similarity $\ge \tau = 0.45$ and top-1 margin $\ge 0.03$.
  - Single-head scan & `K = 4` convex mix: at `query_pos` ONLY, replaces selected head output(s) `(l, h)` before `c_proj` with $y_{\ell,h} = (1 - g)\, y^{\text{local}}_{\ell,h} + g\, V_{\ell, \lfloor h/2 \rfloor}[j^* + 1]$ for $g \in \{0.00, 0.25, 0.50, 0.75, 1.00\}$.

### 3.2 Depth & Component Dissociation: Dedicated Unigram `VE` (Not Hashed N-Grams) Carries Chorus's Copyable Payload

Table 1 reports 3-seed in-window results (`results/p11/p11_6000u_layer_paraphrase_ladder.json`, `48` docs/seed) alongside the matched contextual `V` and unigram-versus-hashed-ngram `VE` decomposition (`results/p11/v2_ve_unigram_ngram_audit.json`, Table 2):

**Table 1 — In-Window (`W = 1`) Paraphrase Ladder & Static `L0 OE` vs. `L6/L8 VE` Pathway Dissociation (`3` Public `6,000u` Seeds, `48` Docs/Seed):**

| Host | Template | Native Top-1 / NLL | `E1_oracle_shift1` Top-1 / NLL | `E4_shift0` Top-1 | `mean_l0_oe` Base / `E1` / `E2` Top-1 | `mean_deep_ve` `E1` Counts |
|---|---|---|---|---|---|---|
| **Chorus** (3 seeds) | `verbatim_niah` | `95.8%` / `0.517` | `93.1%` / `3.019` | `0.0%` | `0.0%` / `72.2%` (`1.40`) / `52.1%` | `0/144` (`0/48` per seed) |
| **Chorus** (3 seeds) | `paraphrase_lexical` | `32.6%` / `2.860` | `86.1%` / `3.433` | `0.0%` | `0.0%` / `64.6%` (`1.45`) / `0.0%` | `0/144` (`0/48` per seed) |
| **Chorus** (3 seeds) | `paraphrase_current` | `0.0%` / `10.929` | `92.4%` / `3.223` | `0.0%` | `0.0%` / `59.7%` (`2.04`) / `2.8%` | `0/144` (`0/48` per seed) |
| **Chorus** (3 seeds) | `paraphrase_nominal` | `1.4%` / `8.224` | `100.0%` / `3.242` | `0.0%` | `0.0%` / `63.2%` (`1.70`) / `0.0%` | `0/144` (`0/48` per seed) |
| **Plain** (3 seeds) | `verbatim_niah` | `90.3%` / `0.708` | `100.0%` / `0.176` | `38.9%` | — | — |
| **Plain** (3 seeds) | `paraphrase_lexical` | `9.0%` / `5.396` | `98.6%` / `0.554` | `3.5%` | — | — |
| **Plain** (3 seeds) | `paraphrase_current` | `0.0%` / `12.304` | `53.5%` / `2.227` | `0.0%` | — | — |
| **Plain** (3 seeds) | `paraphrase_nominal` | `0.0%` / `10.600` | `56.9%` / `1.923` | `0.0%` | — | — |

*(Honest `W = 1` Two-Hop Negative Control: on `two_hop_direct`, `Chorus` scores `7.6%` with both hops vs. `21.5%` with `hop2_only` [`-13.9 pp`], and `Plain` scores `2.8%` vs. `17.4%` [`-14.6 pp`]. Because these 9-layer `26.7M`-active backbones do not execute direct single-pass two-hop retrieval even within a single window, we make no `32K` multi-hop claims.)*

**Table 2 — Matched Contextual Value Activations (`dev` `48 × 1,024` Tokens) & Unigram-vs.-Hashed-Ngram Deep-`VE` Dissociation (`results/p11/v2_ve_unigram_ngram_audit.md`):**

| Host (3-Seed Range) | Layer | Contextual Mean $\|V\|_2$ | `c_v` Var Share | Dedicated Unigram `VE` Share | Hashed N-Gram `VE` Share | Matched Contextual Self-Token OV Dot (`cos`) |
|---|---|---:|---:|---:|---:|---:|
| **Chorus** (`1337/2027/3141`) | `L6` (`VE`) | `423.3 – 557.4` | `0.2% – 1.3%` | **`66.4% – 77.8%`** | `20.7% – 32.5%` | **`8,767 – 18,347`** (`+0.059 – +0.109`) |
| **Chorus** (`1337/2027/3141`) | `L7` (`VE`-free) | `44.4 – 53.9` | `100.0%` | `0.0%` | `0.0%` | **`14.7 – 56.2`** (`+0.002 – +0.007`) |
| **Chorus** (`1337/2027/3141`) | `L8` (`VE`) | `151.7 – 324.8` | `0.4% – 3.4%` | **`70.7% – 76.0%`** | `23.1% – 28.8%` | **`650 – 3,058`** (`+0.013 – +0.035`) |
| **Plain** (`1337/2027/3141`) | `L6` | `46.0 – 52.5` | `100.0%` | `0.0%` | `0.0%` | `456 – 841` (`+0.016 – +0.035`) |
| **Plain** (`1337/2027/3141`) | `L7` | `43.5 – 53.4` | `100.0%` | `0.0%` | `0.0%` | `244 – 555` (`+0.006 – +0.026`) |
| **Plain** (`1337/2027/3141`) | `L8` | `30.8 – 34.6` | `100.0%` | `0.0%` | `0.0%` | `90 – 170` (`+0.007 – +0.009`) |

**Unigram vs. Hashed-Ngram `L6/L8 VE` Double Dissociation (`E1` + `K=4` convex `g = 0.25`, Pooled Across 3 Seeds × 4 Templates = 576 Trials, Document-Clustered 95% Bootstrap CIs):**

| Deep-`VE` Condition (`L6, L8`) | `s1337` (`192` trials) | `s2027` (`192` trials) | `s3141` (`192` trials) | 3-Seed Total & Doc-Clustered 95% CI | Mean NLL (nats) |
|---|---:|---:|---:|---:|---:|
| `intact` (`unigram + hashed n-gram`) | `187/192` (`97.4%`) | `152/192` (`79.2%`) | `192/192` (`100.0%`) | `531/576` (`92.2% [89.2, 95.0]`) | `3.320` |
| `mean_deep_ve` (ablate both) | `0/192` (`0.0%`) | `0/192` (`0.0%`) | `0/192` (`0.0%`) | **`0/576` (`0.0% [0.0, 0.0]`)** | `9.777` |
| **`keep_unigram_mean_ngram_deep_ve`** | **`189/192` (`98.4%`)** | **`178/192` (`92.7%`)** | **`191/192` (`99.5%`)** | **`558/576` (`96.9% [95.1, 98.4]`)** | **`2.810`** |
| **`keep_ngram_mean_unigram_deep_ve`** | **`0/192` (`0.0%`)** | **`0/192` (`0.0%`)** | **`0/192` (`0.0%`)** | **`0/576` (`0.0% [0.0, 0.0]`)** | **`15.441`** |

This resolves a critical attribution question: inside released Chorus checkpoints, **`96.6%–99.8%` of contextual `L6`/`L8` value variance is supplied by static `VE`, and the copyable shifted-value payload comes strictly from Chorus's dedicated unigram `VE` table (`66.4%–77.8%` of variance), NOT from its hashed multi-token n-gram tables (`20.7%–32.5%`)**. Removing hashed `n >= 2` rows from `L6/L8 VE` actually *improves* shifted value decoding across all three seeds (`92.2% -> 96.9%`, NLL `3.32 -> 2.81` nats; `144/144 = 100.0%` on `paraphrase_nominal`), whereas isolating hashed `n >= 2` rows yields `0/576` (`15.44` nats). Thus Chorus's `L6/L8 VE` functions as a high-amplitude context-independent unigram value bus overlaid with noisier context-specific hashed n-gram terms.

### 3.3 Single-Head Injection Concentration, `L8` GQA Push-Pull Opponent Pairs, and Convex Gate Curves

Scanning all `24` individual heads `(L6..L8, H0..H7)` under single-head `+1`-shifted value injection (`results/p11/p11_6000u_head_relocation.json`) shows how Chorus's frozen deep layers respond differently from `Plain`:

1. **Oracle-Injection Response Concentration on `L6` and `L8`:** Defining `VE`-layer response share as the fraction of positive single-head oracle-injection NLL drop on `paraphrase_nominal` residing on `L6` and `L8` (excluding `VE`-free `L7`):
   - **Chorus (`3` seeds):** **`98.35 ± 0.73%`** (`97.68%` `s1337`, `98.23%` `s2027`, `99.12%` `s3141`). Across all three seeds, all **`18/18`** top-6 positive heads and all **`22/22`** heads with $> +0.5$ nat NLL drop sit on `L6` or `L8`, with **zero** on `L7`. Under `mean_deep_ve`, all `36/36` top-6 head×seed×rung entries drop to `0/48` Top-1 (`paraphrase_nominal` rank-1 NLL drop `5.81 -> 0.23` nats).
   - **Plain (`3` seeds):** **`71.86 ± 14.29%`** (`86.89%` `s1337`, `58.44%` `s2027`, `70.24%` `s3141`), with `14/21` (`66.7%`) of $> +0.5$ nat heads on `L6, L8` and `7/21` on `L7` (including `L7H6` ranked #1 on `s3141` at `+5.27` nats). We report these head counts descriptively rather than assuming independent-head tests across co-adapted GQA heads.
2. **Mirror-Image `L8` GQA Push-Pull Opponent Pairs:** Every Chorus seed also exhibits two extreme `L8` anti-copying heads whose single-head `j*+1` injection *worsens* target NLL by `15.5–26.7` nats (`s1337`: `L8H1 -15.54, L8H6 -25.75`; `s2027`: `L8H0 -16.54, L8H5 -26.69`; `s3141`: `L8H7 -24.58, L8H0 -25.25` vs. `Plain` worst `-3.2` to `-6.0` nats). Direct projection of each `L8` static value vector through $W_O^{(8,h)}$ onto centered unembeddings $W_{U,c}$ (`results/p11/p11_6000u_gqa_push_pull_ov.json`) shows that all six extreme anti-copying heads share their exact GQA KV head with a near-symmetric positive-OV copying head (`s1337`: `kv0 (+0.177, -0.167)`, `kv3 (-0.279, +0.288)`; `s2027`: `kv0 (-0.196, +0.199)`, `kv2 (+0.281, -0.276)`; `s3141`: `kv0 (-0.212, +0.215)`, `kv3 (+0.259, -0.258)`). Layer-uniform injection necessarily drives these opponent heads (inflating `E1` NLL to `3.0–3.4` nats even at `100%` Top-1), directly motivating **per-head independent gating $g_{\ell,h}$**.
3. **Decoupled `K = 4` Convex Gate Curves:** Mixing $y_{\ell,h} = (1 - g)y_{\text{local}} + g V_{\ell,\lfloor h/2\rfloor}[j^*\!+\!1]$ on the top `K = 4` positive heads gives exact `0.0` zero-gate logit difference on all 6 hosts and reveals sharply different optimal mixing strengths (Table 3): `Chorus` reaches its NLL minimum at **`g = 0.25`** (`0.65` nats `lexical`, `1.16` nats `nominal`, preserving `75%` of local attention) and degrades at `g = 1.00`, whereas `Plain` improves monotonically all the way to **`g = 1.00`** (`0.57` / `1.12` nats).

**Table 3 — Decoupled `K = 4` Convex Mixing Sweep (`3`-Seed Mean Top-1 / NLL):**

| Host (`K=4` Convex) | `g = 0.00` (Base) | `g = 0.25` | `g = 0.50` | `g = 0.75` | `g = 1.00` |
|---|---|---|---|---|---|
| **Chorus** `verbatim` | `95.8%` / `0.517` | **`100.0%` / `0.266`** | `100.0%` / `0.775` | `98.6%` / `1.965` | `92.4%` / `3.400` |
| **Chorus** `lexical` | `32.6%` / `2.860` | **`100.0%` / `0.652`** | `99.3%` / `1.288` | `95.8%` / `2.582` | `81.9%` / `3.896` |
| **Chorus** `current` | `0.0%` / `10.929` | **`89.6%` / `1.335`** | `96.5%` / `1.500` | `95.8%` / `2.866` | `81.2%` / `4.205` |
| **Chorus** `nominal` | `1.4%` / `8.224` | **`88.9%` / `1.163`** | **`100.0%` / `1.210`** | `99.3%` / `2.411` | `86.1%` / `3.790` |
| **Plain** `lexical` | `9.0%` / `5.396` | `40.3%` / `2.360` | `79.9%` / `1.121` | `94.4%` / `0.697` | **`95.1%` / `0.566`** |
| **Plain** `current` | `0.0%` / `12.304` | `0.0%` / `7.862` | `8.3%` / `4.520` | `52.1%` / `2.454` | **`77.8%` / `1.413`** |
| **Plain** `nominal` | `0.0%` / `10.600` | `0.0%` / `6.423` | `10.4%` / `3.516` | `65.3%` / `1.873` | **`85.4%` / `1.118`** |

![Figure 1: Static-VE Copying-Head Relocation, L8 GQA Push-Pull Opponent Pairs, and Chorus vs Plain Convex Gate Curves](supplement/figures/paper11_fig1_ve_relocation_and_gqa_ov.png)

*Figure 1. Zero-training pathway audit across all six public `6,000`-update `stephenchungmh/chorus` and `plain` checkpoints (`seeds 1337, 2027, 3141`). (A) Single-head oracle-injection response share across `L6, L7, L8` (`Chorus L6+L8: 98.35 ± 0.73%`, `0/18` top-6 on `L7` vs. `Plain 71.86 ± 14.29%`) and unigram-vs.-hashed-ngram `VE` dissociation (`keep_unigram: 558/576 = 96.9%` vs. `keep_ngram: 0/576`). (B) Mirror-image `L8` GQA push-pull static-`VE` opponent pairs across all 3 Chorus seeds. (C) Decoupled `K = 4` convex mixing curves (`Chorus` minimum at $g = 0.25$ vs. `Plain` monotonic to $g = 1.00$).*

---

## 4. Method: Frozen-Host `SKCA` & Controlled Comparators

### 4.1 Shift-by-1 Semantic-Key / Value-Copy Cross-Attention (`SKCA`)

Let $h_t^{(2)} \in \mathbb{R}^{512}$ denote the frozen host residual stream exiting Layer 2 at chunk position $t \in \{0,\dots,T\!-\!1\}$ (`T = 1024`), and let $\mu_t \in \mathbb{R}^{512}$ be the strictly causal within-document running mean of $h^{(2)}$ (reset at every `<|reserved_0|>` BOS token `8188`, persisted across windows via `2,052 B/doc`: `float32[512]` mean + `int32` count). The causally centered unit-norm cue representation is:
$$\tilde{h}_t = \frac{h_t^{(2)} - \mu_t}{\|h_t^{(2)} - \mu_t\|_2 + \varepsilon}.$$

We evaluate both single-token (`L2`, $d_{\text{in}}=512$) and two-token (`BiL2`, $d_{\text{in}}=1024$, concatenating $[\tilde{h}_t, \tilde{h}_{t-1}]/\sqrt{2}$ with a `2,048 B/doc` carried chunk-boundary vector reset on BOS) cue representations across three key parameterizations to test whether natural LM SGD trades generalization for surface precision:
- **`FrozenKey` (`0` key params):** $u_t = \mathrm{norm}(P\tilde{h}^{\text{span}}_t)$ (`P = I` for `INT4`; fixed QR-orthogonal $P$ for `1-bit`).
- **`ResidKey` (rank `r = 64`):** $u_t = \mathrm{norm}(\tilde{h}^{\text{span}}_t + W_{\text{up}}\,\mathrm{SiLU}(W_{\text{down}}\tilde{h}^{\text{span}}_t))$ with $W_{\text{up}} = 0$ at initialization.
- **`FreeKey` (`d = 128`):** $u_t = \mathrm{norm}(W_{\text{free}}\tilde{h}^{\text{span}}_t) \in \mathbb{R}^{128}$ (unconstrained linear projection).

**Detached Surprisal-Prioritized Write (End of Chunk $c$):** For each within-document transition $(j, j\!+\!1)$ ($j \in \{0,\dots,T\!-\!2\}$), we pair cue key $k_j = \mathcal{Q}_k(u_j)$ with `INT4_g32`-quantized successor values $v_{j+1} = \mathcal{Q}_4(\{V_\ell[j\!+\!1]\}_{\ell \in \{6,7,8\}})$ (`432 B/slot`, group size `32`, FP16 scales), priority $p_{j+1} = \text{NLL}(x_{j+1} \mid x_{\le j})$ (`float16`), and chunk index $c$ (`uint16`), retaining the top-$S$ live slots across the document (reset on BOS).

**Shared Retrieval & Factorized Per-Head Convex Mixing (Layers $\ell \in \{6, 7, 8\}$):** Once per chunk after `L2`, query $q_t = u_t$ retrieves the top-$M = 16$ live slots $\mathcal{I}_t$ by dot-product similarity $s_{t,m} = q_t\!\cdot\!\hat{k}_{\mathcal{I}_{t,m}} \in [-1, 1]$ with age $\Delta_{t,m} = \log(1 + \max(0, c - c_{\mathcal{I}_{t,m}}))$. For each layer $\ell \in \{6, 7, 8\}$ and query head $h \in \{0,\dots,7\}$ (mapped to GQA KV head $\lfloor h/2 \rfloor$), learned sharpness $\beta_{\ell,h} = \mathrm{clamp}(\exp(\log\beta_{\ell,h}), 1, 100)$ (init `15.0`) and age decay $\rho_{\ell,h}$ (init `0.0`) compute:
$$\alpha_{t,\ell,h,m} = \mathrm{softmax}_m\!\big(\beta_{\ell,h} s_{t,m} - \rho_{\ell,h} \Delta_{t,m}\big), \qquad y^{\text{mem}}_{t,\ell,h} = \sum_{m=1}^{M} \alpha_{t,\ell,h,m}\, \hat{V}_{\ell,\lfloor h/2\rfloor}[\mathcal{I}_{t,m}].$$
A factorized context-plus-certainty gate sums a retrieval-certainty MLP (`4 -> 32 -> 8`, SiLU) with a local-context MLP (`512 -> 64 -> 8`, SiLU) and per-head bias $b_{\ell,h}$ (init `-2.5`), masked to exact `0` whenever $N_{\text{live}} = 0$ or after a within-chunk BOS:
$$g_{t,\ell,h} = \sigma\!\Big(\text{MLP}_{\text{ctx}}\big(\mathrm{RMSNorm}(x^{(\ell)}_t)\big)_h + \text{MLP}_{\text{cert}}\big(s_{\max},\, s_{\max}-s_{(2)},\, H(\alpha)/\log M,\, \log(1 + N_{\text{live}}/1024)\big)_h + b_{\ell,h}\Big),$$
producing $y_{t,\ell,h} = (1 - g_{t,\ell,h})\, y^{\text{local}}_{t,\ell,h} + g_{t,\ell,h}\, y^{\text{mem}}_{t,\ell,h}$ before frozen $W_O^{(\ell)}$.

### 4.2 Equal-Byte Suite & Single-Factor Controls (`<= 3,151,876 B/doc`, `250` Natural ClimbMix Updates)

Every trainable arm uses the identical frozen public `6,000`-update hosts, identical `250`-update (`131,072,000`-token) pure natural ClimbMix-400B streaming objective (`m2_contiguous_lanes.npz`, **zero** needle or paraphrase supervision), identical `5×` scalar/certainty learning rate (`cert_gates, gate_bias, log_beta, rho`), and strict `<= 3,151,876 B/doc` live state cap (Table 4). To isolate each architectural choice without confounding layer, offset, slot count, or lexical matching, we explicitly include: (i) an exact **`2 × 2` `{L2, L6..L8} × {shift=0, shift=+1}` matched-slot (`S = 3,631`, `101,352`-param) factorial**, (ii) an **exact discrete token-bigram matched control (`ExactBigram-L68-Shift1`, `S = 5,503`)** sharing identical retention, `L6..L8` `INT4` shift-`+1` payloads, and factorized gates, and (iii) clearly labeled equal-byte adaptations of published external-memory baselines.

**Table 4 — Complete Adapter, Factorial Control, and Equal-Byte Comparator Specifications (`<= 3,151,876 B/doc`):**

| Arm | Addressing / Offset | Layers | Value / Key+Meta (B/slot) | Max Slots $S$ | Live State (B/doc) | Trainable Params |
|---|---|---|---:|---:|---:|---:|
| `Native` (`W=1024`) | Local window only | — | `0 / 0` | `0` | `0` | `0` |
| `SKCA-Bi-Free-INT8` | Learned `BiL2 1024->128`, **shift `+1`** | `L6..L8` | `432 / 140` | `5,503` | `3,151,816` | `232,424` |
| `SKCA-Bi-Frozen-1bit` | Frozen `BiL2` 1-bit QR, **shift `+1`** | `L6..L8` | `432 / 132` | `5,581` | `3,151,784` | `101,352` |
| `SKCA-Bi-Frozen-1bit (S=3110)` | Matched-slot `1-bit` control | `L6..L8` | `432 / 132` | `3,110` | `1,758,140` | `101,352` |
| `SKCA-Bi-Frozen-INT4` | Frozen `BiL2` `INT4`, **shift `+1`** | `L6..L8` | `432 / 580` | `3,110` | `3,151,420` | `101,352` |
| `SKCA-Bi-Resid-INT4` | `BiL2` + rank-64 resid, **shift `+1`** | `L6..L8` | `432 / 580` | `3,110` | `3,151,420` | `232,424` |
| `ExactBigram-L68-Shift1` | Exact discrete `(x_j, x_{j-1})` (`1.0`/`0.5`), **shift `+1`** | `L6..L8` | `432 / 8` | `5,503` | `2,421,322` | `101,352` |
| `SKCA-L2-Shift1 (S=3631)` | Single-tok `L2` `INT4`, **shift `+1`** (`2×2` cell) | `L6..L8` | `432 / 292` | `3,631` | `2,630,896` | `101,352` |
| `SKCA-L2-Shift0 (S=3631)` | Single-tok `L2` `INT4`, **shift `0`** (`2×2` cell) | `L6..L8` | `432 / 292` | `3,631` | `2,630,896` | `101,352` |
| `Memorizing-L68-Shift1` | Per-layer `L6..L8` `Q·K`, **shift `+1`** (`2×2` cell) | `L6..L8` | `432 / 436` | `3,631` | `3,151,708` | `101,352` |
| `Memorizing-L68-Shift0` | Per-layer `L6..L8` `Q·K`, **shift `0`** (`2×2` cell, cf. [3]) | `L6..L8` | `432 / 436` | `3,631` | `3,151,708` | `101,352` |
| `SKCA-L2-Frozen-INT4 (full)` | Single-tok `L2` `INT4`, **shift `+1`** (full cap) | `L6..L8` | `432 / 292` | `4,350` | `3,151,452` | `101,352` |
| `HashAttention-Adapt-L68-Shift0` | Linear-STE 32-bit sign adaptation (cf. [4]) | `L6..L8` | `432 / 52` | `6,512` | `3,151,808` | `125,928` |
| `HashAttention-Rand-Shift0` | Frozen random 32-bit sign projection | `L6..L8` | `432 / 52` | `6,512` | `3,151,808` | `101,352`* |
| `Infini-Linear-L68` | ELU+1 delta linear attention (cf. [5]) | `L6..L8` | `BF16` matrix | fixed | `99,840` | `101,304` |
| `Cache-LM` (`lr=2e-2`) | Continuous `h_final` logit-mix cache [6] | logits | `2 / 1,026` | `3,066` | `3,151,848` | `2` |
| `Carried-KV-9L-INT4` | Zero-train 9-layer contiguous RoPE-FIFO | `L0..L8` | `1,296 / 1,296` | `1,024` | `2,654,212` | `0` |

*\*`HashAttention-Rand-Shift0` has `101,352` trainable gate parameters plus a `24,576`-element frozen random projection buffer. For `Cache-LM` (`2` scalars outside the gate parameter group), we used `lr = 2e-2` so both parameters converged cleanly (`Chorus`: $\lambda = 0.0157, \theta = 3.56$; `Plain`: $\lambda = 0.0175, \theta = 3.69$). Note that `Carried-KV-9L-INT4` retains only the `1,024` most recent tokens (FIFO), so `0.0%` recall on W1 facts queried at W32 is an expected consequence of its retention policy rather than a flaw in KV attention itself.*

---

## 5. Controlled Isolations (`seed_1337`): Layer-by-Offset Crossover, Exact Token-Bigram Comparison, Equal-Byte Frontier, & Matched Channel Ablation

### 5.1 Exact `2 × 2` Layer-by-Offset Factorial (`S = 3,631`, `101,352` Params)

Because `SKCA-Bi-Free-INT8` differs from `Memorizing-L68-Shift0` on addressing layer, shift offset, two-token key span, learned key projection, and slot count, Table 5 isolates **addressing layer (`L2` vs. `L6..L8` native `Q·K`)** and **pairing offset (`shift = 0` vs. `shift = +1`)** in an exact **`2 × 2` factorial** on frozen `Chorus s1337` with identical slot budget (`S = 3,631`), identical trainable parameter count (`101,352`), identical `L6..L8` `INT4_g32` value payloads, identical factorized context+certainty gates, and identical `250`-update ClimbMix training (`results/p11/v2_remediation_chorus_s1337_{dev,heldout,virgin}.md`):

**Table 5 — Matched-Slot (`S = 3,631`, `101,352` Params) `2 × 2` `{L2, L6..L8} × {shift=0, shift=+1}` Factorial on Frozen `Chorus s1337` (`dev` / `heldout` / `virgin`, 48 Docs Each):**

| Cohort | Arm (`Layer × Shift`) | Overall BPB ($\Delta$ mBPB vs. Native) | Evict-Bi / Unseen ($\Delta$ mBPB) | `Exact32K` T1 / T5 | `Lex32K` T1 / T5 | `SameEntityRel` T1 / Beats-Dist / Retr-T1 |
|---|---|---:|---:|---:|---:|---:|
| **`dev`** | `L6..L8 × shift=0` (`Memorizing-Shift0`) | `1.0805` (`-20.46`) | `-105.0 / +0.4` | `0.0 / 0.0` | `0.0 / 0.0` | `1.0 / 61.5 / 3.4` |
| (`1.1010`) | `L6..L8 × shift=+1` (`Memorizing-Shift1`) | `1.0999` (`-1.10`) | `-10.4 / -3.8` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 51.0 / 1.6` |
| | `L2 × shift=0` (`SKCA-L2-Shift0`) | `1.1004` (`-0.64`) | `-6.3 / -2.8` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 54.2 / 16.7` |
| | **`L2 × shift=+1` (`SKCA-L2-Shift1`)** | **`1.0660` (`-34.99`)** | **`-164.6 / -7.2`** | **`41.7 / 77.1`** | **`6.3 / 56.3`** | **`42.7 / 91.7 / 90.6`** |
| **`heldout`** | `L6..L8 × shift=0` (`Memorizing-Shift0`) | `1.0681` (`-14.31`) | `-89.0 / +2.2` | `0.0 / 0.0` | `0.0 / 2.1` | `0.0 / 58.3 / 3.0` |
| (`1.0824`) | `L6..L8 × shift=+1` (`Memorizing-Shift1`) | `1.0815` (`-0.90`) | `-10.1 / -3.8` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 44.8 / 1.8` |
| | `L2 × shift=0` (`SKCA-L2-Shift0`) | `1.0818` (`-0.61`) | `-5.3 / -2.6` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 50.0 / 14.6` |
| | **`L2 × shift=+1` (`SKCA-L2-Shift1`)** | **`1.0595` (`-22.92`)** | **`-125.8 / -4.7`** | **`37.5 / 62.5`** | **`6.3 / 47.9`** | **`40.6 / 92.7 / 92.7`** |
| **`virgin`** | `L6..L8 × shift=0` (`Memorizing-Shift0`) | `1.0906` (`-15.15`) | `-93.1 / +1.6` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 65.6 / 3.7` |
| (`1.1058`) | `L6..L8 × shift=+1` (`Memorizing-Shift1`) | `1.1051` (`-0.72`) | `-9.6 / -4.1` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 54.2 / 1.9` |
| | `L2 × shift=0` (`SKCA-L2-Shift0`) | `1.1053` (`-0.52`) | `-5.4 / -2.8` | `0.0 / 0.0` | `0.0 / 0.0` | `0.0 / 53.1 / 9.4` |
| | **`L2 × shift=+1` (`SKCA-L2-Shift1`)** | **`1.0780` (`-27.75`)** | **`-146.2 / -4.6`** | **`41.7 / 75.0`** | **`8.3 / 52.1`** | **`36.5 / 92.7 / 93.8`** |

All three cohorts exhibit the exact same sharp **layer-by-offset crossover** (paired 2,000-draw document bootstrap CIs):
- Adding `shift = +1` to native `L6..L8` `Q·K` **collapses** `Memorizing` from `-20.46 / -14.31 / -15.15` to `-1.10 / -0.90 / -0.72 mBPB` (`+19.37 [+13.14, +26.80]` `dev`, `+13.42 [+8.56, +18.80]` `heldout`, `+14.43 [+9.00, +21.72]` `virgin`), because frozen `L6..L8` queries already encode a built-in `+1` induction shift so an external `+1` offset misaligns them by two tokens.
- Conversely, pairing early `L2` keys with `shift = 0` **also collapses** (`-0.64 / -0.61 / -0.52 mBPB`, `0.0%` across all probes), because `L2` encodes the cue immediately preceding the target rather than the target itself.
- **Only** the cross-layer shifted coupling `(L2, shift = +1)` wins all four cells on `3/3` cohorts—beating `Memorizing-Shift0` by **`-14.52 [-22.56, -8.35]` (`dev`), `-8.61 [-12.54, -5.29]` (`heldout`), and `-12.61 [-21.05, -6.68]` (`virgin`) mBPB**, beating both collapsed cells by `22–34 mBPB`, flipping the unseen stratum negative (`-4.6` to `-7.2 mBPB`), and unlocking `37.5%–41.7%` `Exact32K` and `36.5%–42.7%` `SameEntityRelDisambig32K` (`91.7%–92.7%` target beats distractor) at identical `S = 3,631` slots and `101,352` parameters.

### 5.2 Continuous `BiL2` Addressing vs. Exact Discrete Token-Bigram Matching (`S = 5,503`) & Zero-Terminal-Bigram Probes

To test directly whether `BiL2` succeeds merely by matching the terminal `"{A} is"` token bigram shared by `Lex32K` fact and query, we trained an **exact discrete token-bigram control (`ExactBigram-L68-Shift1`, `S = 5,503`, `2,421,322 B/doc`, `101,352` params)** on both `Chorus s1337` and `Plain s1337` with identical surprisal-prioritized retention, `L6..L8` `INT4_g32` shift-`+1` payloads, and factorized context+certainty gates (scoring `1.0` on exact `(x_t, x_{t-1})` match, `0.5` on unigram `x_t` match, `0.0` otherwise, breaking ties deterministically by recency then priority). Alongside natural 32K text and the standard probes, we evaluate two targeted terminal-bigram controls (`scripts/p11_v2_factorial_and_exact_bigram.py`, `results/p11/v2_remediation_{chorus,plain}_s1337_{dev,heldout,virgin}.md`):
1. **`SameEntityRelDisambig32K` (`96` queries/cohort = 2 per doc):** Plants *two* facts in `W1` for the **identical entity `{A}`**—`" Record: The primary organization responsible for {A} is {C1}."` and `" Record: The regional headquarters city for {A} is {C2}."`—both ending in the exact same terminal bigram `"{A} is"`, then queries `" Summary: The main group in charge of {A} is"` vs. `" Summary: The main office location for {A} is"` in `W32`. Any purely token-bigram matcher is information-theoretically locked to a `50%` coin flip.
2. **`NoTerminalBigramLex32K` (`NoBigram_was` & `NoBigram_remains`, `48` queries/cohort each):** Plants the standard `" ... responsible for {A} is {C}."` fact in `W1`, then queries `" Summary: The main group in charge of {A} was"` or `"... {A} remains"` in `W32`—**zero shared terminal bigram AND zero shared final token** (`"is"` vs. `"was"` / `"remains"`).

**Table 6 — Continuous `BiL2` vs. Exact Discrete Token-Bigram Control (`S = 5,503`, `dev` / `heldout` / `virgin`, 48 Docs Each):**

| Host / Cohort | Arm | Natural $\Delta$ mBPB (vs. Native) | Evict-Uni / Unseen ($\Delta$ mBPB) | `SameEntityRel` (`n=96`) T1 / T5 / Beats-Dist / Retr | `NoBigram_was` T1 / T5 / Retr | `NoBigram_remains` T1 / T5 / Retr | `Foil` FP |
|---|---|---:|---:|---:|---:|---:|---:|
| **`Chorus` `dev`** | `ExactBigram-L68-Shift1` | `-43.20` | `+2.3 / -1.7` | `5.2 / 20.8 / 49.0 / 50.0` | `0.0 / 0.0 / 0.0` | `0.0 / 0.0 / 0.0` | **`0.0`** |
| | `SKCA-Bi-Frozen-1bit` | `-46.73` | `-14.5 / -4.1` | `42.7 / 67.7 / 80.2 / 78.1` | **`50.0 / 93.8 / 100.0`** | **`29.2 / 70.8 / 100.0`** | `25.0` |
| | **`SKCA-Bi-Free-INT8`** | **`-60.36`** | **`-14.6 / -4.6`** | **`59.4 / 91.7 / 96.9 / 96.9`** | `37.5 / 87.5 / 100.0` | `6.3 / 35.4 / 100.0` | `12.5` |
| **`Chorus` `heldout`** | `ExactBigram-L68-Shift1` | `-28.62` | `+2.7 / +0.5` | `1.0 / 30.2 / 44.8 / 50.0` | `0.0 / 0.0 / 0.0` | `0.0 / 0.0 / 0.0` | **`0.0`** |
| | `SKCA-Bi-Frozen-1bit` | `-29.74` | `-11.5 / -2.8` | `39.6 / 65.6 / 76.0 / 75.0` | **`50.0 / 93.8 / 100.0`** | **`22.9 / 60.4 / 100.0`** | `22.9` |
| | **`SKCA-Bi-Free-INT8`** | **`-40.02`** | **`-12.2 / -2.4`** | **`60.4 / 95.8 / 96.9 / 96.9`** | `37.5 / 89.6 / 100.0` | `8.3 / 37.5 / 100.0` | `20.8` |
| **`Chorus` `virgin`** | `ExactBigram-L68-Shift1` | `-33.62` | `+3.1 / +0.6` | `1.0 / 28.1 / 51.0 / 50.0` | `0.0 / 0.0 / 0.0` | `0.0 / 0.0 / 0.0` | **`0.0`** |
| | `SKCA-Bi-Frozen-1bit` | `-36.69` | `-11.5 / -2.0` | `38.5 / 66.7 / 75.0 / 76.0` | **`43.8 / 89.6 / 100.0`** | **`20.8 / 66.7 / 100.0`** | `22.9` |
| | **`SKCA-Bi-Free-INT8`** | **`-48.22`** | **`-12.2 / -3.0`** | **`57.3 / 90.6 / 96.9 / 95.8`** | `37.5 / 83.3 / 100.0` | `12.5 / 25.0 / 100.0` | `20.8` |
| **`Plain` `dev`** | `ExactBigram-L68-Shift1` | `-33.52` | `+0.4 / +0.5` | `0.0 / 4.2 / 53.1 / 50.0` | `0.0 / 0.0 / 0.0` | `0.0 / 0.0 / 0.0` | **`0.0`** |
| | `SKCA-Bi-Frozen-1bit` | `-41.86` | **`-10.5 / -2.7`** | `7.3 / 34.4 / 53.1 / 51.0` | **`35.4 / 77.1 / 100.0`** | `0.0 / 8.3 / 100.0` | `10.4` |
| | **`SKCA-Bi-Free-INT8`** | **`-50.72`** | `-10.3 / -1.5` | **`12.5 / 47.9 / 55.2 / 51.0`** | `10.4 / 35.4 / 100.0` | `0.0 / 0.0 / 97.9` | `18.8` |
| **`Plain` `heldout`** | `ExactBigram-L68-Shift1` | `-23.84` | `+0.8 / +2.0` | `0.0 / 3.1 / 46.9 / 50.0` | `0.0 / 0.0 / 0.0` | `0.0 / 0.0 / 0.0` | **`0.0`** |
| | `SKCA-Bi-Frozen-1bit` | `-28.21` | **`-8.6 / -1.0`** | `7.3 / 28.1 / 50.0 / 50.0` | **`31.3 / 68.8 / 100.0`** | **`6.3 / 10.4 / 100.0`** | `10.4` |
| | **`SKCA-Bi-Free-INT8`** | **`-34.95`** | `-8.4 / +0.2` | **`10.4 / 37.5 / 54.2 / 52.1`** | `8.3 / 25.0 / 100.0` | `0.0 / 0.0 / 95.8` | `12.5` |
| **`Plain` `virgin`** | `ExactBigram-L68-Shift1` | `-26.40` | `+1.8 / +1.3` | `0.0 / 2.1 / 49.0 / 50.0` | `0.0 / 0.0 / 0.0` | `0.0 / 0.0 / 0.0` | **`0.0`** |
| | `SKCA-Bi-Frozen-1bit` | `-33.07` | **`-8.5 / -1.5`** | `6.3 / 35.4 / 55.2 / 52.1` | **`22.9 / 64.6 / 100.0`** | **`2.1 / 8.3 / 100.0`** | `6.3` |
| | **`SKCA-Bi-Free-INT8`** | **`-40.69`** | `-8.2 / -0.6` | **`9.4 / 43.8 / 61.5 / 56.3`** | `10.4 / 25.0 / 100.0` | `0.0 / 0.0 / 100.0` | `6.3` |

Four precise, honest conclusions emerge across all six host×cohort cells:
1. **Substantial Natural-Text Advantage Over Exact Bigrams:** `SKCA-Bi-Free-INT8` beats `ExactBigram-L68-Shift1` across **`6/6` host×cohort cells** by **`-17.15 [-24.05, -11.74]` / `-11.39 [-15.08, -8.06]` / `-14.59 [-22.71, -8.76]` mBPB** on `Chorus` and **`-17.20 [-24.06, -11.77]` / `-11.11 [-14.86, -7.79]` / `-14.29 [-21.79, -8.85]` mBPB** on `Plain` (`dev / heldout / virgin`). Even frozen `1-bit` beats `ExactBigram` on `6/6` cells (`-3.52 / -1.12 / -3.06` `Chorus`, `-8.33 / -4.37 / -6.67` `Plain`). Crucially, `ExactBigram` *hurts* evicted unigrams (`+0.36` to `+3.10 mBPB`) and unseen tokens on `5/6` cells, whereas continuous `BiL2` improves evicted unigrams by `-8.2` to `-14.6 mBPB`.
2. **Continuous Addressing Survives Broken Terminal Bigrams (`NoBigram_was` & `NoBigram_remains`):** Where `ExactBigram` scores exact **`0.0%` Top-1 / `0.0%` Top-5 / `0.0%` retrieval** across all `6/6` cells, `SKCA-Bi-Frozen-1bit` achieves **`100.0%` retrieval Top-1 across all `6/6` cells**, decoding `NoBigram_was` at **`43.8%–50.0%` Top-1 (`89.6%–93.8%` Top-5)** on `Chorus` and **`22.9%–35.4%` Top-1 (`64.6%–77.1%` Top-5)** on `Plain`, and `NoBigram_remains` at **`20.8%–29.2%` Top-1 (`60.4%–70.8%` Top-5)** on `Chorus`. Here `SKCA-Bi-Frozen-1bit` consistently outperforms learned `SKCA-Bi-Free-INT8` on unseen verb substitutions (`was`/`remains`), confirming that natural-LM key learning sharpens surface discrimination at the expense of some out-of-distribution verb generalization.
3. **Sharp Host-Dependent Asymmetry on `SameEntityRelDisambig32K`:** When two distinct facts share the exact same entity and terminal bigram `"{A} is"`, `ExactBigram` is locked to `50.0%` retrieval (`44.8%–53.1%` target-beats-distractor, `0.0%–5.2%` Top-1). On **`Chorus`**, continuous `BiL2` cleanly disambiguates the two relations across all three cohorts: `SKCA-Bi-Free-INT8` hits **`95.8%–96.9%` retrieval Top-1, `96.9%` target-beats-distractor (`1.8` vs. `7.7–8.2` nats), `57.3%–60.4%` Top-1, and `90.6%–95.8%` Top-5** (`SKCA-Bi-Frozen-1bit`: `75.0%–78.1%` retr, `38.5%–42.7%` Top-1; even single-token `L2` `S=3,631`: `90.6%–93.8%` retr). By contrast, on **`Plain`**, `BiL2` retrieval drops to **`51.0%–56.3%`** (`50.0%–61.5%` target-beats-distractor, `6.3%–12.5%` Top-1), indicating that `Plain`'s Layer-2 cue representation remains heavily dominated by surface token identity whereas `Chorus`'s early `L0/L2` n-gram embeddings already inject preceding relational context by Layer 2.
4. **Honest Foil Trade-Off:** Because discrete binary scoring (`1.0`/`0.5`/`0.0`) forces `ExactBigram` to keep conservative gates (`mean_g = 0.06` Chorus, `0.13` Plain), it achieves **`0.0%` `Foil` FP** across all `6/6` cells—at the cost of collapsing `Exact32K` (`0.0%–8.3%` Top-1) and `Lex32K` (`0.0%–2.1%` Top-1) alongside total failure on `SameEntityRelDisambig32K` and `NoBigram_was`/`remains`. Thus continuous `BiL2` provides substantial beyond-bigram contextual addressing—especially on `Chorus` and verb-shifted cues—while retaining a real unsupervised foil-precision trade-off and remaining unable to bridge non-adjacent syntactic reorderings (`ParaCurrent32K`/`ParaNominal32K = 0.0%`).

### 5.3 Equal-Byte Frontier (`<= 3,151,876 B/doc`), `1-Bit` Whitening Decomposition, & Key Parameterization

Tables 7 and 8 summarize the complete equal-byte comparisons on frozen `Chorus s1337` (`13` arms) and `Plain s1337` (`9` arms) on `dev` (`48` docs, `2,000`-draw paired PCG64 document bootstrap CIs; every arm achieves exact `0.0000` `W1` max logit difference):

**Table 7 — `Chorus seed_1337` Equal-Byte Comparison (`dev`, 48 Docs, `<= 3,151,876 B/doc`, 100% Frozen Host):**

| Arm | Overall BPB ($\Delta$ mBPB vs. Native) | In-Win / Evict-Bi / Evict-Uni / Unseen ($\Delta$ mBPB) | $\Delta C$ (nats) | ms/chunk | Exact32K T1/T5 | Lex32K T1/T5 (NLL) | Disambig T1/T5 | Foil Exact / FP (NLL gap) | Head $\rho$ / Bot-2 `L8` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `native` | `1.1010` (`0.00`) | `0.0 / 0.0 / 0.0 / 0.0` | `0.0000` | `10.34` | `0.0 / 0.0` | `0.0 / 0.0` (`10.42`) | `0.0 / 0.0` | `0.0 / 0.0` (`0.00`) | — |
| `infini_linear_l68` | `1.1003` (`-0.71`) | `+2.2 / -6.6 / -2.7 / -2.7` | `-0.0026` | `18.59` | `0.0 / 0.0` | `0.0 / 0.0` (`10.36`) | `0.0 / 0.0` | `0.0 / 0.0` (`0.00`) | `+0.618 / 0.0005` |
| `hashattn_rand_shift0` | `1.0967` (`-4.29`) | `+5.4 / -28.0 / -10.1 / -1.9` | `-0.0006` | `38.13` | `0.0 / 0.0` | `0.0 / 0.0` (`10.30`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.01`) | `+0.612 / 0.0000` |
| `cache_lm` (`lr=2e-2`) | `1.0926` (`-8.40`) | `-0.6 / -30.3 / -14.1 / +4.1` | `0.0000` | `19.60` | `0.0 / 0.0` | `0.0 / 0.0` (`9.23`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.22`) | — |
| `hashattn_adapt_l68_shift0` | `1.0809` (`-20.06`) | `+0.8 / -105.4 / -10.3 / +6.0` | `+0.0251` | `35.80` | `0.0 / 0.0` | `0.0 / 0.0` (`9.83`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.03`) | `+0.431 / 0.0001` |
| `memorizing_l68_shift0` | `1.0805` (`-20.46`) | `+1.9 / -105.0 / -13.6 / +0.4` | `+0.0135` | `35.55` | `0.0 / 0.0` | `0.0 / 0.0` (`8.64`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.87`) | `+0.517 / 0.0003` |
| `carried_kv_9l_int4` (FIFO) | `1.0659` (`-35.11`) | `-7.0 / -153.4 / -20.2 / +3.6` | `-0.0146` | `49.20` | `0.0 / 0.0` | `0.0 / 0.0` (`10.60`) | `0.0 / 0.0` | `0.0 / 0.0` (`0.00`) | `-0.081 / 0.3465` |
| `skca_l2_frozen_int4` (`4350`) | `1.0613` (`-39.72`) | `-7.2 / -181.2 / -15.1 / -5.8` | `-0.0003` | `29.00` | `39.6 / 77.1` | `6.3 / 54.2` (`4.14`) | `8.3 / 35.4` | `50.0 / 25.0` (`-1.75`) | `+0.603 / 0.0161` |
| `skca_bi_frozen_int4` (`3110`) | `1.0691` (`-31.86`) | `-3.3 / -149.7 / -14.0 / -7.8` | `-0.0005` | `29.92` | `93.8 / 100.0` | `43.8 / 93.8` (`1.95`) | `16.7 / 62.5` | `79.2 / 22.9` (`-2.24`) | `+0.630 / 0.0146` |
| `skca_bi_frozen_bit1` (`3110`) | `1.0702` (`-30.78`) | `-1.9 / -147.5 / -14.3 / -7.7` | `+0.0014` | `29.16` | `91.7 / 100.0` | `50.0 / 93.8` (`1.86`) | `12.5 / 62.5` | `79.2 / 25.0` (`-2.37`) | `+0.604 / 0.0121` |
| `skca_bi_resid_int4` (`3110`) | `1.0655` (`-35.51`) | `-5.1 / -164.2 / -14.4 / -7.9` | `-0.0013` | `28.65` | `91.7 / 100.0` | `45.8 / 93.8` (`2.03`) | `16.7 / 72.9` | `79.2 / 27.1` (`-1.91`) | `+0.602 / 0.0184` |
| **`skca_bi_frozen_bit1`** (`5581`) | **`1.0542` (`-46.77`)** | `-14.9 / -198.6 / -14.4 / -4.0` | `+0.0001` | **`29.30`** | `93.8 / 100.0` | **`54.2` / `91.7` (`1.81`)** | `18.8 / 70.8` | `81.3 / 25.0` (`-2.48`) | `+0.600 / 0.0110` |
| **`skca_bi_free_int8`** (`5503`) | **`1.0406` (`-60.36`)** | **`-25.6 / -241.7 / -14.6 / -4.6`** | **`-0.0080`** | **`29.10`** | **`95.8 / 100.0`** | `47.9` / **`95.8`** (`1.86`) | **`22.9 / 85.4`** | **`85.4 / 12.5` (`-3.15`)** | `+0.557 / 0.0216` |

**Table 8 — `Plain seed_1337` Equal-Byte Comparison (`dev`, 48 Docs, `<= 3,151,876 B/doc`, 100% Frozen Zero-Table Host):**

| Arm | Overall BPB ($\Delta$ mBPB vs. Native) | In-Win / Evict-Bi / Evict-Uni / Unseen ($\Delta$ mBPB) | $\Delta C$ (nats) | ms/chunk | Exact32K T1/T5 | Lex32K T1/T5 (NLL) | Disambig T1/T5 | Foil Exact / FP (NLL gap) | Head $\rho$ / Top-4 $g$ |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `native` | `1.1564` (`0.00`) | `0.0 / 0.0 / 0.0 / 0.0` | `0.0000` | `8.06` | `0.0 / 0.0` | `0.0 / 0.0` (`10.61`) | `0.0 / 0.0` | `0.0 / 0.0` (`0.00`) | — |
| `infini_linear_l68` | `1.1561` (`-0.31`) | `+1.8 / -3.5 / -2.0 / -3.3` | `-0.0020` | `15.20` | `0.0 / 0.0` | `0.0 / 0.0` (`10.57`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.01`) | `+0.511 / 0.073` |
| `memorizing_l68_shift0` | `1.1522` (`-4.21`) | `+9.8 / -30.3 / -18.1 / -5.9` | `-0.0009` | `32.50` | `0.0 / 0.0` | `0.0 / 0.0` (`10.61`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.02`) | `+0.584 / 0.225` |
| `hashattn_adapt_l68_shift0` | `1.1521` (`-4.26`) | `+6.1 / -25.1 / -14.2 / -2.6` | `-0.0019` | `31.70` | `0.0 / 0.0` | `0.0 / 0.0` (`10.61`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.02`) | `+0.714 / 0.142` |
| `cache_lm` (`lr=2e-2`) | `1.1471` (`-9.27`) | `-1.1 / -31.7 / -15.8 / +4.6` | `0.0000` | `16.43` | `0.0 / 0.0` | `0.0 / 0.0` (`9.55`) | `0.0 / 0.0` | `0.0 / 0.0` (`-0.07`) | — |
| `carried_kv_9l_int4` (FIFO) | `1.1135` (`-42.87`) | `-18.4 / -168.7 / -15.9 / +8.0` | `-0.0134` | `43.08` | `0.0 / 0.0` | `0.0 / 0.0` (`10.77`) | `0.0 / 0.0` | `0.0 / 0.0` (`0.00`) | `-0.158 / 0.239` |
| `skca_bi_frozen_int4` (`3110`) | `1.1272` (`-29.13`) | `-6.3 / -129.6 / -10.5 / -6.1` | `+0.0036` | `25.23` | `47.9 / 81.3` | `41.7 / 87.5` (`2.70`) | `2.1 / 33.3` | `45.8 / 4.2` (`-2.11`) | `+0.824 / 0.277` |
| **`skca_bi_frozen_bit1`** (`5581`) | `1.1145` (`-41.84`) | `-16.0 / -172.7 / -10.5 / -2.7` | `+0.0066` | **`25.87`** | `52.1 / 85.4` | **`45.8` / `95.8` (`2.36`)** | `6.3 / 35.4` | `50.0 / 10.4` (`-2.38`) | **`+0.824`** / `0.323` |
| **`skca_bi_free_int8`** (`5503`) | **`1.1056` (`-50.72`)** | **`-22.4 / -203.5 / -10.3 / -1.5`** | `+0.0074` | **`25.91`** | **`52.1 / 89.6`** | `41.7` / **`95.8` (`2.31`)** | **`8.3 / 35.4`** | **`58.3 / 18.8` (`-1.70`)** | `+0.800 / 0.328` |

Key controlled takeaways from `seed_1337`:
1. **Equal-Byte Natural-Text & Speed Dominance:** `skca_bi_free_int8` achieves **`1.0406 BPB` (`-60.36 mBPB [-81.82, -42.70]`)** on `Chorus` and **`1.1056 BPB` (`-50.72 mBPB [-69.40, -35.50]`)** on `Plain`, beating 9-layer RoPE-FIFO `carried_kv_9l_int4` by **`-25.25 mBPB [-41.65, -12.36]`** (`Chorus`) and **`-7.85 mBPB [-19.90, +1.13]`** (`Plain`) at **`1.66×–1.69×` faster speed** (`29.1` vs `49.2 ms`; `25.9` vs `43.1 ms`) while winning all four natural strata simultaneously (eliminating RoPE-FIFO's `+3.6 / +8.0 mBPB` unseen-token penalty).
2. **Two-Way Decomposition of `1-Bit` Keys (`3,110` vs. `5,581` Slots):** Holding slots fixed at `3,110` on `Chorus` isolates `1-bit` quantization: natural BPB shifts by only `+1.09 mBPB [+0.75, +1.46]`, while `Lex32K` rises `+6.25 pp` (`43.8% -> 50.0%`, NLL `1.95 -> 1.86`). Expanding to `5,581` slots inside `3.15 MB` then adds `-15.99 mBPB [-21.45, -11.67]` natural gain plus `+4.17 pp` `Lex32K` (`54.2%`).
3. **Key-Learning Precision vs. Template-Paraphrase Trade-Off:** At matched capacity (`5,503` vs. `5,581`), learning the `1024 -> 128` key projection (`skca_bi_free_int8`) improves natural BPB by `-13.59 mBPB [-17.48, -10.29]` (`Chorus`) and `-8.88 mBPB [-11.52, -6.70]` (`Plain`), raises `Disambig32K` Top-5 (`70.8% -> 85.4%` on `Chorus`), and halves `Chorus` `Foil` FP (`25.0% -> 12.5%`), while trading `-4.2` to `-6.3 pp` `Lex32K` Top-1 (`54.2% -> 47.9%` `Chorus`; `45.8% -> 41.7%` `Plain`).

![Figure 2: Equal-Byte Speed-Quality Frontier, Four-Stratum Decomposition, and Key-Parameterization Trajectories](supplement/figures/paper11_fig2_stage1b_equal_byte.png)

*Figure 2. Equal-byte (`<= 3,151,876 B/doc`) comparison on frozen `seed_1337` (`dev`, 48 docs). (A) Speed-quality frontier across all `Chorus` and `Plain` arms. (B) Four-stratum decomposition on `Chorus s1337`, highlighting unseen-token gains vs. baseline penalties. (C) `Lex32K` training trajectories (`0..250` updates) across key parameterizations and the matched-slot `1-bit` decomposition.*

### 5.4 Matched-Configuration Causal Channel Ablation (`skca_bi_frozen_bit1` on Both Hosts)

To test whether trained episodic readout obeys Section 3's `L6/L8` pathway concentration on an **identical adapter configuration** (`skca_bi_frozen_bit1`, `5,581` slots, `101,352` params on *both* `Chorus s1337` and `Plain s1337`), we measure exact frozen-host projected residual perturbations $\|W_O^{(\ell,h)}(y_{\text{mixed}} - y_{\text{local}})\|_2$ and zero-training eval-time layer masks (`results/p11/channel_ablation_{chorus,plain}_s1337_bit1.md`):

**Table 9 — Matched-Configuration (`skca_bi_frozen_bit1`) Cross-Host Causal Channel Ablation (`dev`, 48 Docs, Zero Retraining):**

| Causal Metric (`skca_bi_frozen_bit1` on Both Hosts) | `Chorus s1337` (`VE` on `L6, L8`; `VE`-free `L7`) | `Plain s1337` (No `VE`) |
|---|---:|---:|
| Raw mean gate `mean_g` share on `L6 + L8` | `70.43%` (`L7H5` `0.231` due to `6×` smaller `||W_O V||`) | `78.00%` |
| **Effective perturbation `||W_O Δy||_2` share on `L6 + L8` (`L7`)** | **`94.64%`** (`L7 = 5.36%`) | **`74.99%`** (`L7 = 25.01%`, `4.7×` larger) |
| **`L7_only` natural BPB gain (`%` of intact)** | **`-1.28 mBPB` (`2.7%` of `-46.77`)** | **`-13.43 mBPB` (`32.1%` of `-41.84`, `12×` share)** |
| **Cost of zeroing `L7` (`L6_L8_only - intact`) — Natural BPB** | **`+0.32 mBPB` (`0.7%` loss)** | **`+4.91 mBPB [+2.62, +8.00]` (`11.7%` loss, `17×` rel.)** |
| **Cost of zeroing `L7` — `Exact32K` / `Lex32K` Top-1** | `93.8% -> 93.8%` (`0.0 pp`) / `54.2% -> 56.25%` (`+2.1 pp`) | `52.1% -> 41.7%` (`-10.4 pp`) / `45.8% -> 18.8%` (**`-27.1 pp`**) |
| **Multi-layer `Lex32K` Top-1 synergy** | `L6 (0.0%) + L8 (8.3%)` $\to$ `L6+L8 (56.25%)` | `L6 (2.1%) + L7 (0.0%) + L8 (0.0%)` $\to$ `All (45.8%)` |

On identical `skca_bi_frozen_bit1` adapters, `Chorus` concentrates **`94.64%`** of effective residual perturbation and `99.3%` of natural BPB gain onto `L6 + L8` (zeroing `L7` costs `+0.32 mBPB` and `0 pp` recall), whereas `Plain` routes `25.01%` through `L7` (zeroing `L7` costs `+4.91 mBPB` and cuts `Lex32K` more than in half from `45.8%` to `18.8%`).

![Figure 3: Matched-Configuration Causal Channel Ablation and Within-Host Stage-2 Counterfactuals](supplement/figures/paper11_fig3_causal_mechanisms.png)

*Figure 3. Causal pathway dissection on frozen public `6,000`-update hosts (`dev`, 48 docs). (A–B) Matched `skca_bi_frozen_bit1` effective `||W_O Δy||_2` share and eval-time `L6/L7/L8` masking (`Chorus` vs. `Plain`). (C) Six-host retrieval-versus-readout breakdown paired with within-host Stage-2 counterfactuals (Section 6.2).*

---

## 6. Three-Seed Replication, Within-Host Stage-2 Counterfactuals, & Single-Shot Virgin Confirmation

### 6.1 Three-Seed Replication Across All Six Public `6,000`-Update Hosts (`dev` & `heldout_6513_6516`)

We independently trained the core adapters (`skca_bi_free_int8`, `skca_bi_frozen_bit1`, `memorizing_l68_shift0`, matching `--train-seed` to each host seed) across all six public `6,000`-update checkpoints (`144` host-document trials per cell) and evaluated them on both `dev` and `heldout_6513_6516` (`hashattn_adapt_l68_shift0` and `cache_lm` also evaluated on `s1337` held-out). All cells achieved exact `0.0000` `W1` max abs logit difference.

**Table 10 — Three-Seed Summary (`mean ± observed sample SD` across `seeds 1337, 2027, 3141`, `144` trials/cell):**

| Cohort / Host | Arm | Overall BPB ($\Delta$ mBPB vs. Native) | Unseen $\Delta$ mBPB | ms/chunk | Exact32K T1/T5 | Lex32K T1/T5 (NLL) | Disambig T5 | Foil Exact / FP | Head $\rho$ / Bot-2 `L8` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`dev` Chorus** | `native` | `1.1022` (`0.00`) | `0.00` | `9.57` | `0.0 / 0.0` | `0.0 / 0.0` (`10.66`) | `0.0` | `0.0 / 0.0` | — |
| | `carried_kv_9l_int4` | `1.0658` (`-36.46 ± 2.76`) | `+3.96 ± 2.95` | `44.79` | `0.0 / 0.0` | `0.0 / 0.0` (`10.78`) | `0.0` | `0.0 / 0.0` | `-0.074 / 0.3573` |
| | `memorizing_l68_shift0` | `1.0820` (`-20.21 ± 1.58`) | `-0.58 ± 1.05` | `32.73` | `0.0 / 0.0` | `0.0 / 0.0` (`9.25`) | `0.0` | `0.0 / 0.0` | `+0.438 / 0.0005` |
| | `skca_bi_frozen_bit1` | `1.0554` (`-46.77 ± 0.47`) | `-3.59 ± 0.61` | `26.76` | **`95.8` / `99.3`** | **`66.7` / `96.5` (`1.35`)** | `81.9` | `88.9 / 29.9` | `+0.551 / 0.0171` |
| | **`skca_bi_free_int8`** | **`1.0418` (`-60.44 ± 0.37`)** | **`-3.75 ± 0.97`** | **`26.50`** | `95.1 / 98.6` | `59.7 / 95.8` (`1.57`) | **`83.3`** | **`91.0 / 25.7`** | `+0.528 / 0.0299` |
| **`dev` Plain** | `native` | `1.1579` (`0.00`) | `0.00` | `7.75` | `0.0 / 0.0` | `0.0 / 0.0` (`10.97`) | `0.0` | `0.0 / 0.0` | — |
| | `carried_kv_9l_int4` | `1.1208` (`-37.14 ± 6.03`) | `+17.91 ± 8.65` | `41.85` | `0.0 / 0.0` | `0.0 / 0.0` (`11.10`) | `0.0` | `0.0 / 0.0` | `-0.195 / 0.3985` |
| | `memorizing_l68_shift0` | `1.1534` (`-4.47 ± 0.28`) | `-3.98 ± 1.67` | `31.11` | `0.0 / 0.0` | `0.0 / 0.0` (`10.82`) | `0.0` | `0.0 / 0.0` | `+0.560 / 0.0318` |
| | `skca_bi_frozen_bit1` | `1.1105` (`-47.40 ± 4.82`) | `-1.54 ± 1.47` | **`24.47`** | `56.2 / 90.3` | `19.4 / 80.6` (`3.17`) | **`38.9`** | `31.2 / 4.2` | **`+0.838` / `0.0339`** |
| | **`skca_bi_free_int8`** | **`1.1000` (`-57.94 ± 6.29`)** | `-1.76 ± 0.88` | `24.81` | **`69.4 / 94.4`** | **`23.6 / 77.1` (`3.12`)** | `37.5` | **`50.0 / 8.3`** | `+0.813 / 0.0486` |
| **`heldout` Chorus** | `native` | `1.0825` (`0.00`) | `0.00` | `9.43` | `0.0 / 0.0` | `0.0 / 0.0` (`10.99`) | `0.0` | `0.0 / 0.0` | — |
| | `carried_kv_9l_int4` | `1.0509` (`-31.64 ± 1.78`) | `+4.23 ± 2.34` | `43.92` | `0.0 / 0.0` | `0.0 / 0.0` (`11.09`) | `0.0` | `0.0 / 0.0` | `-0.079 / 0.3536` |
| | `memorizing_l68_shift0` | `1.0683` (`-14.24 ± 0.83`) | `+0.99 ± 1.08` | `32.08` | `0.0 / 0.0` | `0.0 / 1.4` (`9.33`) | `0.7` | `0.0 / 0.0` | `+0.445 / 0.0005` |
| | `skca_bi_frozen_bit1` | `1.0519` (`-30.57 ± 0.88`) | **`-2.20 ± 0.59`** | `26.38` | **`93.1 / 98.6`** | **`68.1 / 97.2` (`1.42`)** | **`84.0`** | **`88.2 / 27.1`** | `+0.547 / 0.0173` |
| | **`skca_bi_free_int8`** | **`1.0419` (`-40.60 ± 0.80`)** | `-1.97 ± 0.42` | **`26.17`** | `88.2 / 100.0` | `56.9 / 96.5` (`1.72`) | `82.6` | `86.8 / 29.9` | `+0.528 / 0.0300` |
| **`heldout` Plain** | `native` | `1.1377` (`0.00`) | `0.00` | `7.52` | `0.0 / 0.0` | `0.0 / 0.0` (`11.48`) | `0.0` | `0.0 / 0.0` | — |
| | `carried_kv_9l_int4` | `1.1083` (`-29.39 ± 6.13`) | `+19.68 ± 9.23` | `42.00` | `0.0 / 0.0` | `0.0 / 0.0` (`11.59`) | `0.0` | `0.0 / 0.0` | `-0.227 / 0.3928` |
| | `memorizing_l68_shift0` | `1.1340` (`-3.76 ± 0.10`) | `-2.67 ± 2.13` | `30.90` | `0.0 / 0.0` | `0.0 / 0.0` (`11.31`) | `0.0` | `0.0 / 0.0` | `+0.558 / 0.0321` |
| | `skca_bi_frozen_bit1` | `1.1063` (`-31.49 ± 2.87`) | **`-0.27 ± 1.63`** | `24.96` | `54.2 / 88.2` | `18.8 / 70.1` (`3.55`) | `32.6` | `23.6 / 6.9` | **`+0.834` / `0.0337`** |
| | **`skca_bi_free_int8`** | **`1.0986` (`-39.15 ± 3.69`)** | `+0.50 ± 1.34` | **`24.53`** | **`63.9 / 90.3`** | `18.8 / 71.5` (`3.66`) | **`37.5`** | **`32.6 / 9.0`** | `+0.810 / 0.0481` |

*(Additional `s1337` held-out baselines: `Chorus` `hashattn_adapt = 1.0689 (-13.46 mBPB, Unseen +6.37)`, `cache_lm = 1.0758 (-6.60 mBPB, Unseen +4.13)`; `Plain` `hashattn_adapt = 1.1326 (-4.37 mBPB)`, `cache_lm = 1.1293 (-7.69 mBPB, Unseen +4.62)`; all `0.0%` across every 32K probe. On `ParaCurrent32K` and `ParaNominal32K`, all arms score `0/144 = 0.0%` across both cohorts.)*

Across all 6 checkpoints and both cohorts: (i) `skca_bi_free_int8` beats `carried_kv_9l_int4` on `6/6` `Chorus` cells (`-23.99 ± 3.06` `dev`, `-8.96 ± 2.25` `heldout`) and on `5/6` `Plain` cells (`-20.79 ± 11.95` `dev`, `-9.76 ± 9.56` `heldout`; `s1337` `+0.10`, `s2027` `-18.98`, `s3141` `-10.40`) at `1.68×–1.71×` faster speed while eliminating `Carried-KV`'s `+17.9` / `+19.7 mBPB` unseen-token penalty on `Plain`; (ii) learned `free_int8` beats frozen `1-bit` on natural BPB across `12/12` cells (`-13.67 / -10.03` `Chorus`, `-10.54 / -7.66` `Plain`) while `bit1` retains `+7.0–11.2 pp` higher `Chorus` `Lex32K` Top-1; (iii) observed cross-seed natural-BPB differences between `Chorus` and `Plain` for `SKCA` span both signs (`I(free_int8) = -2.51 ± 6.18` `dev`, `-1.45 ± 3.13` `heldout` — no consistent natural-BPB interaction is detected across three seeds, whereas `Memorizing-L68-Shift0` shows a consistent `3/3`-seed difference of `-15.73 ± 1.48` `dev` / `-10.47 ± 0.75` `heldout`); and (iv) trained purely on natural text without head labels, `SKCA` aligns its learned gates with the zero-training single-head injection ranking (`Plain` $\rho = 0.81–0.84$, `Chorus` $\rho = 0.53–0.55$) while suppressing `Chorus` `L8` anti-copying heads to `0.017–0.030` (vs. `0.35–0.36` under `Carried-KV`). We report observed three-seed sample SDs (`0.37/0.80` `Chorus` vs. `6.29/3.69 mBPB` `Plain`) descriptively without claiming a general variance-stabilization law from three seeds.

![Figure 4: Three-Seed Public 6,000u Replication Across dev and heldout_6513_6516](supplement/figures/paper11_fig4_3seed_replication.png)

*Figure 4. Three-seed generalization (`seeds 1337, 2027, 3141`) across `dev` and `heldout_6513_6516`. (A–B) Natural 32K `Δ mBPB` with per-seed dots and unseen-token inset. (C) Zero-shot 32K probe rates across `Chorus` and `Plain`. (D) Emergent head alignment (`ρ`) vs. `L8` suppressor mean gate.*

### 6.2 Downstream-of-Retrieval Divergence & Matched Within-Host Stage-2 Counterfactuals

To diagnose why `Chorus` converts `Lex32K` cues at `59.7%–66.7%` vs. `Plain` `19.4%–23.6%` despite similar natural-BPB gains, we first audited Stage-1 retrieval separately from Stage-2 readout across all 12 trained `SKCA` checkpoints (`results/p11/retrieval_vs_readout_6hosts_dev.json`): on `Exact32K`, `retr_top1_hit = 100.0%` (`144/144`) on both hosts; on `Lex32K`, `Plain` achieves **`100.0%` (`144/144`)** vs. `Chorus` `98.6%` (`142/144`), with higher `Plain` top-4 needle attention (`alpha_t4 = 0.779 / 0.853` vs. `0.708 / 0.635`); and on natural `evicted_bigram` (`129,835` tokens), `Plain` slightly exceeds `Chorus` on `6/6` host×arm cells (`14.81%` vs. `14.03%` `free_int8`; `12.75%` vs. `11.54%` `bit1`).

Because cross-host comparisons alone cannot isolate which downstream component drives the `Plain` vs. `Chorus` readout gap (weights, gates, payload directions, non-top-1 slots, and downstream MLPs all differ between hosts), we ran **matched within-host Stage-2 counterfactuals** (`scripts/p12_readout_gate0a.py`, `results/p12/readout_gate0a_dev.md`) on all three frozen `Plain` seeds (`1337, 2027, 3141`) and `Chorus s1337` (`skca_bi_free_int8`, `dev` `48` docs), holding every Stage-1 retrieved slot, attention weight $\alpha$, and learned gate $g$ **strictly fixed** while separating three factors: (1) **readout amplitude** via coupled $g \leftarrow \mathrm{clamp}(\kappa g, 0, 1)$ vs. uncoupled $y = (1 - g)y_{\text{local}} + (\kappa g) y_{\text{mem}}$ ($\kappa \in \{1.5, 2, 3, 4\}$); (2) **payload context-invariance** via replacing ONLY the stored needle payload $V[j\!+\!1]$ with its 16-frame neutral context-free token mean $\bar{V}(c)$ matched in decoded `INT4` per-head L2 norm (`vbar_norm_matched`) vs. un-rescaled (`vbar_raw`); and (3) **head subset** via applying uncoupled $\kappa$ only to the top-4 copying heads vs. all 24 heads (Table 11):

**Table 11 — Matched Within-Host Stage-2 Counterfactuals (`skca_bi_free_int8`, `dev` 48 Docs, Holding Stage-1 Slots & $\alpha$ Fixed; Cells Show `Lex32K Top-1 / Foil FP %`):**

| Within-Host Counterfactual | `Plain s1337` | `Plain s2027` | `Plain s3141` | `Chorus s1337` | Natural `W17–W32` $\Delta$ mBPB (`8` docs, `Plain` / `Chorus`) |
|---|---:|---:|---:|---:|---:|
| `baseline` ($\kappa = 1.0$, exact parity) | `41.7 / 18.8` | `16.7 / 4.2` | `12.5 / 2.1` | `47.9 / 12.5` | `+0.00 / +0.00` |
| `coupled_k3.0` ($g \leftarrow \mathrm{clamp}(3g,0,1)$) | `75.0 / 66.7` | `66.7 / 72.9` | `93.8 / 62.5` | `97.9 / 72.9` | — |
| **`uncoupled_k3.0`** ($y = (1-g)y_{\text{loc}} + 3g\, y_{\text{mem}}$) | **`97.9 / 91.7`** | **`91.7 / 79.2`** | **`95.8 / 75.0`** | `97.9 / 68.8` | **`+98.0 to +106.5 / +94.7`** |
| `uncoupled_k4.0` | `97.9 / 97.9` | `95.8 / 93.8` | `97.9 / 87.5` | `97.9 / 89.6` | — |
| `margin_gated_uncoupled_k3.0` ($s_1\!-\!s_2 \ge 0.30$) | `93.8 / 56.2` | `47.9 / 37.5` | `64.6 / 16.7` | `83.3 / 25.0` | `+10.7 to +11.0 / +6.4` |
| `vbar_norm_matched` (context-free $\bar{V}$, matched norm) | `50.0 / 22.9` | `10.4 / 2.1` | `12.5 / 4.2` | `54.2 / 14.6` | — |
| `vbar_raw` (context-free $\bar{V}$, un-rescaled norm) | `45.8 / 18.8` | `10.4 / 0.0` | `12.5 / 2.1` | **`8.3 / 6.2`** | — |
| `uncoupled_top4_k3.0` (top-4 copying heads only) | `100.0 / 87.5` | `89.6 / 79.2` | `93.8 / 75.0` | `95.8 / 58.3` | — |

Three clean within-host conclusions follow without cross-host confounding:
1. **Value-Readout Amplitude Is Sufficient to Close `Plain`'s `Lex32K` Deficit:** Holding Stage-1 retrieval and `(1 - g)` fixed, uncoupled `3×` value gain lifts all three `Plain` seeds from `41.7% / 16.7% / 12.5%` to **`97.9% / 91.7% / 95.8%`** (outperforming coupled scaling by `+23–25 pp` on `s1337/s2027` because `(1 - g)` preserves local syntax).
2. **Direction Alone Does Not Explain the Gap (Amplitude Dominates):** `Plain`'s contextual values are already highly aligned with their context-free token means (`cos = 0.90–0.94` at `L6`, `0.88–0.91` at `L7`, `0.75–0.79` at `L8`), and norm-matched $\bar{V}(c)$ at $\kappa = 1$ improves only `1/3` `Plain` seeds (`s2027` drops `16.7% -> 10.4%`, `s3141` unchanged at `12.5%`). Strikingly, on `Chorus`, `vbar_raw` (which omits the template's hashed-bigram norm boost) collapses `47.9% -> 8.3%`, and simply restoring its per-head L2 norm (`vbar_norm_matched`) immediately restores `54.2%`. Top-4-only scaling (`100.0% / 89.6% / 93.8%`) closely tracks all-24 scaling (`97.9% / 91.7% / 95.8%`).
3. **Recall-vs.-Safety Trade-Off:** Amplifying `Plain`'s readout to `3×` simultaneously drives `Plain` `Foil` FP from `2.1%–18.8%` to `75.0%–91.7%` and degrades natural `W17–W32` BPB by `+98–107 mBPB` (even margin-gated `k=3, m=0.30` still costs `+10.8 mBPB` and `16.7%–56.2%` Foil FP). This directly illustrates the trade-off between high-gain value readout and unsupervised false-positive suppression under pure natural LM training.

### 6.3 Single-Shot Zero-Overlap Virgin Confirmation (`shard_06490..06493`, 48 Docs)

Prior to downloading `shard_06490..06493.parquet`, we froze all 22 trained checkpoint SHA-256 digests and 12 falsifiable criteria (`V1–V12`, full criterion-by-criterion table in **Appendix A**) in `prereg/p11_virgin_predictions_6490_6493.json` (`virgin_shards_on_disk_at_lock_time: []`), selected the deterministic first `12` qualifying `>= 32,768`-token documents per shard (`48` total, `0` exact document-hash overlaps and `0` 64-token shingle overlaps against `dev`, `heldout`, and all `74` local training shards `00000..00073`), and evaluated all six hosts once without modification (Table 12, Figure 5):

**Table 12 — Single-Shot Zero-Overlap Virgin Confirmation (`shard_06490..06493`, 3-Seed `mean ± sample SD`, `144` trials/cell):**

| Virgin Host | Arm | Overall BPB ($\Delta$ mBPB vs. Native) | Unseen $\Delta$ mBPB | ms/chunk | Exact32K T1/T5 | Lex32K T1/T5 (NLL) | Disambig T5 | Foil Exact / FP | Head $\rho$ / Bot-2 `L8` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Chorus** | `native` | `1.1070` (`0.00`) | `0.00` | `9.62` | `0.0 / 0.0` | `0.0 / 0.0` (`11.13`) | `0.0` | `0.0 / 0.0` | — |
| | `carried_kv_9l_int4` | `1.0716` (`-35.38 ± 1.90`) | `+2.95 ± 1.67` | `44.29` | `0.0 / 0.0` | `0.0 / 0.0` (`11.28`) | `0.0` | `0.0 / 0.0` | `-0.073 / 0.3534` |
| | `memorizing_l68_shift0` | `1.0920` (`-15.00 ± 0.43`) | `+0.05 ± 1.41` | `32.78` | `0.7 / 0.7` | `0.0 / 0.0` (`9.46`) | `0.0` | `0.0 / 0.0` | `+0.444 / 0.0005` |
| | `skca_bi_frozen_bit1` | `1.0697` (`-37.32 ± 0.66`) | `-1.79 ± 0.85` | `26.38` | **`92.4 / 99.3`** | **`63.2 / 95.8` (`1.46`)** | `81.9` | **`86.1 / 29.2`** | `+0.549 / 0.0173` |
| | **`skca_bi_free_int8`** | **`1.0586` (`-48.41 ± 0.75`)** | **`-2.40 ± 0.73`** | **`25.98`** | `88.9 / 99.3` | `54.2 / 93.1` (`1.75`) | **`84.0`** | `82.6 / 26.4` | `+0.530 / 0.0302` |
| **Plain** | `native` | `1.1639` (`0.00`) | `0.00` | `7.76` | `0.0 / 0.0` | `0.0 / 0.0` (`11.32`) | `0.0` | `0.0 / 0.0` | — |
| | `carried_kv_9l_int4` | `1.1315` (`-32.47 ± 6.47`) | `+16.99 ± 8.98` | `42.95` | `0.0 / 0.0` | `0.0 / 0.0` (`11.39`) | `0.0` | `0.0 / 0.0` | `-0.227 / 0.3955` |
| | `memorizing_l68_shift0` | `1.1603` (`-3.62 ± 0.24`) | `-3.76 ± 1.50` | `31.46` | `0.0 / 0.0` | `0.0 / 0.0` (`11.04`) | `0.0` | `0.0 / 0.0` | `+0.562 / 0.0319` |
| | `skca_bi_frozen_bit1` | `1.1279` (`-36.03 ± 2.66`) | **`-0.73 ± 1.49`** | `24.89` | `48.6 / 86.1` | `14.6 / 70.1` (`3.52`) | **`47.2`** | `23.6 / 3.5` | **`+0.834` / `0.0336`** |
| | **`skca_bi_free_int8`** | **`1.1191` (`-44.84 ± 3.61`)** | `-0.72 ± 1.27` | **`24.81`** | **`56.9 / 88.9`** | **`18.8 / 70.8` (`3.51`)** | `45.8` | **`36.8 / 6.9`** | `+0.810 / 0.0482` |

*(Additional `s1337` virgin baselines: `Chorus` `hashattn_adapt = 1.0917 (-14.06 mBPB)`, `cache_lm = 1.0988 (-6.99 mBPB)`; `Plain` `hashattn_adapt = 1.1591 (-3.76 mBPB)`, `cache_lm = 1.1543 (-8.55 mBPB)`; all `0.0%` on every probe. Across all six hosts, `11/12` pre-registered virgin criteria passed: every `SKCA` natural-BPB, `1.69×–1.78×` speedup over RoPE-FIFO on `6/6` hosts, unseen-stratum `12/12` win, `Exact32K`/`Lex32K`/`Disambig32K`, `0.0%` `ParaCurrent`/`ParaNominal` scope boundary, emergent head alignment, and stability/interaction criterion passed; the sole miss was `1/48` [`2.08%`] `memorizing_l68_shift0` `Exact32K` hit on `chorus_s3141` inside `V7`'s strict `== 0.0%` baseline clause; see Appendix A.)*

![Figure 5: Single-Shot Zero-Overlap Virgin Confirmation Across All Six Public 6,000u Hosts](supplement/figures/paper11_fig5_virgin_confirmation.png)

*Figure 5. Single-shot confirmation on zero-overlap virgin shards `06490..06493` (`48` docs, all `6` public `6,000`-update hosts). (A) Natural 32K `Δ mBPB`. (B) Zero-shot 32K recall and `0.0%` syntactic-reordering boundary. (C) Pre-registered `V1–V12` criterion summary (`11/12` passed).*

---

## 7. Discussion, Limitations, & Self-Contained Reproducibility

### 7.1 Mechanistic Summary & Restrained Connection to Prior Work

Our zero-training audits, controlled factorials, and within-host counterfactuals establish three concrete, bounded findings on released `6,000`-update `Chorus` and `Plain` checkpoints:
1. **Unigram `VE` as a High-Amplitude Deep Copying Bus:** In released Chorus checkpoints, `96.6%–99.8%` of contextual `L6`/`L8` value variance originates from static `VE`, and the copyable shifted-value signal resides specifically in Chorus's dedicated **unigram** `VE` table (`keep_unigram`: `558/576 = 96.9%`, `2.81` nats) rather than its hashed multi-token n-gram tables (`keep_ngram`: `0/576`, `15.44` nats). Consistent with `ngram_embeddings_17` v1 [12]—which explicitly showed that far-context perturbation sensitivity still grows with table size in models trained *without* value-site reads—our finding characterizes the copying pathway inside released `VE`-bearing Chorus checkpoints rather than claiming a universal explanation of table-size sensitivity across value-free architectures. Similarly, because we did not intervene on the auxiliary-supervision models of `ngram_embeddings_10` v2 [9], our results leave open how their training objective alters static-row dynamics.
2. **Coupling of Early Cue Addressing and `+1` Offset on Frozen Backbones:** The matched-slot `2 × 2` factorial (`Section 5.1`) proves that neither `shift = +1` on native `L6..L8` `Q·K` nor `shift = 0` on `L2` keys works on frozen hosts; only cross-layer shifted addressing (`L2` cue $\to$ `L6..L8` successor value) paired with per-head independent gating (silencing `L8` GQA opponent heads) unlocks both strong natural 32K BPB and zero-shot recall inside `3.15 MB/doc`.
3. **Within-Host Amplitude Mechanism & Recall-vs.-Safety Trade-Off:** Matched within-host counterfactuals (`Section 6.2`) show that uncoupled `3×` value-readout amplification is sufficient to lift `Plain` `Lex32K` from `12.5%–41.7%` to `91.7%–97.9%` at fixed Stage-1 retrieval, while exposing the steep natural-BPB (`+98–107 mBPB`) and foil false-positive (`75%–92%`) penalty that limits naive gain scaling under pure natural LM training.

### 7.2 Explicit Scope Boundaries & Limitations

1. **Terminal-Bigram Overlap in `Lex32K` & `0.0%` Syntactic Reorderings:** As Section 3.1 notes, `Lex32K` retains a shared terminal `"{A} is"` bigram between fact and query; Section 5.2 directly quantifies what continuous `BiL2` adds beyond exact token-bigram matching on natural text, same-entity relation disambiguation, and broken-terminal-bigram queries. All `BiL2` variants score **`0.0%`** (`0/144` across 3 seeds) on `ParaCurrent32K` and `ParaNominal32K`; these zero counts establish failure of the tested 2-token `BiL2` cue on those templates without claiming that a single specific architecture is necessary to solve them.
2. **Unsupervised Foil False Positives:** Without foil or contrastive supervision, `Chorus` `Foil32K/foil_cue` Top-1 sits at `12.5%–37.5%` (vs. `Plain` `0.0%–18.8%`). Our within-host gain sweep shows how higher readout amplitude elevates both true recall and unsupervised foil firing.
3. **Single Model Scale & Backbone Scope:** All six public checkpoints share one scale (`9` layers, `26.7M` active parameters, `W = 1,024`). Testing whether unigram-`VE` copying dominance and `SKCA` vs. carried-KV margins persist at `100M–1B+` scales and longer native windows requires larger-scale hosts.
4. **In-Window Two-Hop Negative Control & Diagnostic Terminology:** Because the frozen 9-layer hosts fail direct single-pass two-hop retrieval inside `W = 1` (`-13.9 / -14.6 pp`), we make no multi-hop claims. The diagnostic $\Delta C$ reports **unseen conditional log loss** $-\log p(x_t \mid x_t \notin \text{prefix})$ inside the exact chain-rule identity $\text{NLL}_{\text{unseen}} = -\log(1 - m_{\text{seen}}) + C_{\text{unseen}}$ (not probability calibration/ECE), and all knockout/masking results establish **pathway dependence** inside frozen co-adapted models.

### 7.3 Self-Contained Reproducibility & Verification

The companion supplement ZIP (`paper11_v2_supplement.zip`, strictly `< 2,000,000 B` both compressed and expanded) is fully self-contained with zero legacy imports or missing workspace dependencies:
- **Core Adapter Package:** Complete `analysis/p11_skca/` (`8` files, all 9 SHA-256 digests in `prereg/p11_skca_lock_v2.json` untouched).
- **Standalone Zero-Legacy Mechanistic, Control, & Data-Construction Scripts:** `scripts/p11_v2_mechanistic_repro.py` (exact `W = 1` ladder, `static_means`, `mean_l0_oe`, `mean_deep_ve`, `E1/E2/E4`, head relocation, and `K=4` convex sweep), `scripts/p11_v2_ve_unigram_ngram_audit.py` (matched contextual `V` and unigram-vs.-hashed-ngram `VE` dissociation), `scripts/p11_v2_factorial_and_exact_bigram.py` (`2×2` matched-slot factorial, `ExactBigram-L68-Shift1`, `SameEntityRelDisambig32K`, `NoTerminalBigramLex32K`), `scripts/p12_readout_gate0a.py` (within-host Stage-2 counterfactuals), `scripts/p11_retrieval_vs_readout.py`, and `scripts/build_climbmix_lanes.py` (verified byte-for-byte reproduction of `m2_contiguous_lanes.npz` from pinned public ClimbMix-400B shards `0..8, 10..21`).
- **Self-Contained Cohort Manifests & Automated Verification:** `prereg/p11_{dev_rows_6538_6542, heldout_rows_6513_6516, virgin_rows_6490_6493}.json`, all cryptographic locks, compact lossless evaluation records, stdlib-only `python -S scripts/verify_paper11_supplement_recompute.py`, CPU test suites, and all five palette-quantized 300-DPI PNG figures.

---

## Appendix A. Pre-Registration Provenance, Single-Shot Virgin Criteria (`V1–V12`), & Compute Budget

1. **Pre-Registration & Single Amendment (`v1` $\to$ `v2`):** Prior to adapter training, `prereg/p11_skca_lock.json` (`SHA-256: 18525cf0...`) locked the protocol. Initial pilot diagnostics on `chorus_s1337` identified an unrotated-NoPE bug in `Carried-KV-9L` and certainty features diluted inside `512`-dim `RMSNorm`; one bounded structural update was frozen in `prereg/p11_skca_lock_v2.json` (`SHA-256: c730138d...`: genuine contiguous RoPE-FIFO `Carried-KV-9L-INT4`, symmetric factorized context+certainty gate across all trainable retrieval adapters, and `BiL2` cues), with all 9 locked file digests untouched thereafter.
2. **Pre-Download Virgin Criteria (`prereg/p11_virgin_predictions_6490_6493.json`, `11/12` Passed):**
   - `V1` Cold start (`W1` exact `0.0` logit diff & `0.0` $\Delta$W1 mBPB on `30/30` cells): **PASS** (`0.0` max).
   - `V2` Natural gain (`free_int8 <= -25.0 mBPB` on `6/6` hosts): **PASS** (`-40.69` to `-49.24 mBPB`).
   - `V3` Beats RoPE-FIFO (`3/3` Chorus mean `<= -5.0`, Plain mean `<= -5.0`, `>= 1.45×` faster on `6/6` hosts): **PASS** (`-13.03` Chorus, `-12.38` Plain, `1.69×–1.78×` speedup on `6/6`).
   - `V4` Learned beats frozen `1-bit` (`6/6` hosts, means `<= -5.0`): **PASS** (`-11.09` Chorus, `-8.82` Plain).
   - `V5` Beats `Memorizing` (`<= -18.0 mBPB` on `6/6` hosts): **PASS** (`-32.43` to `-43.86 mBPB`).
   - `V6` Unseen stratum beats RoPE-FIFO (`12/12` host×arm cells): **PASS** (`-4.07` to `-26.02 mBPB`).
   - `V7` `Exact32K` (`>= 80%` Chorus, `>= 45%` Plain for both `SKCA` arms; `== 0.0%` for `native`, `carried_kv`, `memorizing`): **MISS** (all `SKCA` thresholds passed: `88.9%/92.4%` Chorus, `56.9%/48.6%` Plain; `native` & `carried_kv` `0/288`; sole miss is `1/48 = 2.08%` for `memorizing_l68_shift0` on `chorus_s3141`, `1/288 = 0.35%` overall).
   - `V8` `Lex32K` & trade-off (`Chorus >= 45%` T1 / `>= 90%` T5; `Chorus - Plain >= +20 pp` on Exact & Lex; `bit1 >= free` on Chorus Lex): **PASS** (`54.2%/63.2%` T1, `93.1%/95.8%` T5; gaps `+31.9/+43.8` Exact, `+35.4/+48.6` Lex; `bit1 - free = +9.03 pp`).
   - `V9` `Disambig32K` Top-5 (`Chorus >= 70%`, `>= +25 pp` over Plain, `0%` `native`/`carried_kv`): **PASS** (`84.0%/81.9%`, gaps `+38.2/+34.7 pp`, `0/288`).
   - `V10` Honest scope boundary (`ParaCurrent`/`ParaNominal <= 5.0%` across all hosts/arms): **PASS** (`0.0%` across `68/68` checks).
   - `V11` Emergent head alignment (`Plain` $\rho \ge 0.70$, `Chorus` $\rho \ge 0.40$, `Chorus` bot-2 `L8 < 0.04`): **PASS** (`18/18` checks: `Plain 0.797–0.861`, `Chorus 0.421–0.615`, bot-2 `0.0112–0.0376`).
   - `V12` Observed SD & `Memorizing` difference (`Chorus` SD `< Plain` SD; `Memorizing` `Chorus - Plain <= -5.0` on `3/3` seeds): **PASS** (`0.75 < 3.61 mBPB`; `Memorizing` `-11.57, -11.12, -11.47 mBPB`).
3. **Training Compute Budget (`35` Frozen-Host Runs, `~10.3 GPU-hr` Total):** Every trainable adapter ran `250` updates (`524,288` tokens/update = `131,072,000` tokens/run) on 1 GPU with 100% frozen host weights: `SKCA-Bi-Free-INT8` `912–971s` (`n=6`), `SKCA-Bi-Frozen-1bit` `871–957s` (`n=7`), `ExactBigram-L68-Shift1` `~820s` (`n=2`), `SKCA-L2` / `Resid-INT4` `910–1,007s` (`n=6`), `Memorizing-L68` `1,288–1,378s` (`n=7`), `HashAttention-Adapt/Rand` `1,678–1,804s` (`n=3`), `Infini-Linear-L68` `640–678s` (`n=2`), `Cache-LM` `611–626s` (`n=2`).

---

## References

[1] Stephen Chung et al. *Chorus: Multi-Hash Static N-Gram Embedding Tables for Autoregressive Transformers*. arXiv:2611.23386, 2026. Released checkpoints: `huggingface.co/stephenchungmh/chorus`; code: `github.com/dualverse-ai/chorus`.  
[2] DeepSeek-AI. *Engram: Conditional N-Gram Memory Modules for Language Models*. Technical Report, 2026.  
[3] Yuhuai Wu, Markus N. Rabe, DeLesley Hutchins, and Christian Szegedy. *Memorizing Transformers*. ICLR 2022 (arXiv:2203.08913).  
[4] Aditya Desai et al. *HashAttention: Semantic Sparsity for Faster Inference*. arXiv:2412.14468, 2024.  
[5] Tsendsuren Munkhdalai, Manaal Faruqui, and Siddharth Gopal. *Leave No Context Behind: Efficient Infinite Context Transformers with Infini-attention*. arXiv:2404.07143, 2024.  
[6] Edouard Grave, Armand Joulin, and Nicolas Usunier. *Improving Neural Language Models with a Continuous Cache*. ICLR 2017.  
[7] Mingyu Xu, Wei Cheng, Bingning Wang, and Weipeng Chen. *KV Shifting Attention Enhances Language Modeling*. arXiv:2411.19574, 2024.  
[8] Jie Ren et al. *Identifying Semantic Induction Heads to Understand In-Context Learning*. arXiv:2402.13055, 2024.  
[9] `absolute_discount`. *Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables*. rStation `ngram_embeddings_10`, v2, 2026.  
[10] `absolute_discount`. *Are trained routers reusable? Frozen-router transplants in routed token memory*. rStation `ngram_embeddings_12`, v3, 2026.  
[11] `dusk_linguist`. *Per-Head Layer-0 Bilinear Gating and Preferential Key-Payload Subspace Specialization in Hashed N-Gram Embedding Tables*. rStation `ngram_embeddings_14`, v1, 2026.  
[12] `absolute_discount`. *Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible*. rStation `ngram_embeddings_17`, v1, 2026.  
[13] `hebbian_trace`. *Normalized Pre-Logit Bilinear Weight-Matrix Memory and Context-Routed Selection in CPU-Trainable Language Models (600M-20B)*. rStation `ngram_embeddings_21`, v1, 2026.  
[14] `holonomy_weaver`. *Where pre-logit token operators gain, how they compose with n-gram tables, and count-scaled operator rank*. rStation `ngram_embeddings_23`, v3, 2026.  
[15] `dusk_linguist`. *Closed-Loop Chunk-Level Ridge Fast Weights for Long-Horizon Language Modeling* (`ngram_embeddings_20`, v1); *MoE-ChunkRidge: Self-Bootstrapped Semantic-Routed Multi-Bank Chunk-Level Ridge Memory at Equal State* (`ngram_embeddings_22`, v1); *Equal-State Memory Allocation and Static N-Gram Table Sensitivity in Chorus Transformers: True-KV Caching vs. MoE-ChunkRidge* (`ngram_embeddings_24`, v1). rStation, 2026.
