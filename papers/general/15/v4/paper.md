## 1. Problem and Contribution

Finnish vowel harmony (*vokaalisointu*) requires non-local phonological coordination inside words while resetting at morphological compound boundaries [1, 2]. Within a native simplex Finnish word, harmonic vowels belong either to the back set $B = \{a, o, u\}$ or the front set $F = \{\text{ä}, \text{ö}, y\}$, whereas $N = \{e, i\}$ are neutral and transparent. Suffixes harmonize with the stem (*tuhma-ssa* vs. *tyhmä-ssä*), neutral-only stems default to front suffixes (*velje-llä*), and productive compounds reset harmony at the final head constituent so that a back-vowel modifier followed by a neutral-vowel head still takes front suffixes (*maan|tie-llä*) [1, 2].

We investigate how small autoregressive character-level transformers ($0.29\text{M}$–$3.20\text{M}$ parameters) acquire compound-sensitive vowel harmony from plain word forms, whether network depth improves generalization to unseen compound head lemmas at fixed parameter count under a shared training recipe, what internal interventions affect suffix choice, and which real Finnish words systematically defeat a trained model. Our main findings are:

1. **Zero-leakage head-lemma split with full-denominator morphological validation.** Extracting all candidate non-proper-noun head lemmas from Voikko `WORDBASES`, hashing head lemmas $86/7/7\%$, and excluding the $2.23\%$ ($16{,}218$) cross-split bridge forms enforces strictly $0$ shared head lemmas across train ($618{,}094$), validation ($40{,}920$), and test ($50{,}456$). Validating Voikko case tags (`SIJAMUOTO`) and full-Voikko rejection of the opposite-harmony twin across the entire evaluation denominator yields $6{,}678$ unambiguous suffix items ($717$ unseen heads), including $206$ back-modifier + neutral-head (`B+N`) compounds ($21$ heads; $100\%$ front-taking; $0/21$ appear as standalone/head words in training, while $19/21$ appear as compound modifiers in training).
2. **Parameter-matched depth scaling under head-clustered inference.** Holding parameter count fixed near $3.18\text{M}$ across $3$ seeds per architecture ($15$ models total, saving both validation-selected and epoch-16 checkpoints), four-layer models (`L4_d256`, $3.18\text{M}$) achieve $99.35\% \pm 0.03\%$ overall accuracy and $89.48\% \pm 0.56\%$ on unseen `B+N` compounds ($92.88\% \pm 0.74\%$ at epoch 16), outperforming parameter-matched `L2_d360` ($3.15\text{M}$; $77.02\% \pm 3.23\%$, paired head-clustered gain $+12.46\%$ $[+4.97, +24.83]$ conditional on the 3 runs) and `L1_d512` ($3.20\text{M}$; $51.78\% \pm 18.48\%$, paired gain $+37.70\%$ $[+28.51, +45.91]$). `L4_d256` also beats a validation-tuned neutral-tail heuristic ($97.35\%$ overall, $+2.00\%$ $[+0.69, +3.97]$; $36.41\%$ on `B+N`).
3. **Controlled causal interventions.** Patching layer-0 MLP output at the triggering vowel (`V1`) across $256$ sampled nonce frames ($236$ unique) produces larger shifts for changes across harmony classes than for changes within a class: within-class letter changes ($a \leftarrow o, \text{ä} \leftarrow y$) shift suffix log-odds by $0.45 \pm 0.13$ nats ($3.0\%$ flips; seed mean $\pm$ sd), whereas cross-vowel between-class swaps ($a \leftarrow \text{ö}, u \leftarrow \text{ä}$) shift $7.33 \pm 1.17$ nats ($81.3\%$ recovery), matching corresponding harmonic-pair swaps ($7.28 \pm 1.24$ nats). At the final residual stream (`resid_post.3`), projecting out a single unit direction fitted solely on `-ss_` nonce stems removes $99.3\%$ of the `-ss_` class-mean logit gap ($99.4\% \to 51.3\%$) and $94.1\%$ of `-ll_`, while reducing out-of-pair `-k_` ($o/\text{ö}$) and `-tt_` ($u/y$) gaps by $36.5\%$ and $48.5\%$ (random unit direction: $<0.5\%$ change).
4. **Matched-tail reset test with novelty filtering.** On $126$ Voikko-validated unseen `B+N` stems ($15$ heads) paired against character-length- and CV-matched nonce neutral tails filtered to exclude any Voikko or training-set lexical matches ($0/126$ accidental hits), matched nonce tails already trigger front preferences $84.1\%$ of the time ($-3.30$ nats vs. $-4.44$ nats for unseen real heads), and all three per-seed head-clustered $95\%$ CIs for the `real − nonce` difference cross zero.
5. **Descriptive 5-fold trap corpus.** Five-fold strictly head-lemma-disjoint cross-validation with full Voikko case and twin validation across the entire denominator ($100{,}344$ validated 5-case forms; $98.62\%$ accuracy; $1{,}390$ verified traps released in the supplement) documents descriptive simplex-back error rates ($n = 40{,}502$) rising from $0.03\%$ ($4/14{,}322$) at $0$ trailing neutral vowels to $11.72\%$ ($92/785$) at $\ge 4$ trailing neutral vowels.

## 2. Related Work and Distinction

Neural representations of vowel harmony have an established computational literature. Silfverberg, Mao, and Hulden [3] showed that Finnish phoneme embeddings support back/front phonological analogies. Mayer and Nelson [4] evaluated recurrent language models on Finnish nonce forms across intervening transparent vowels, reporting declining discrimination across longer neutral spans. Steuer et al. [5] quantified vowel harmony information-theoretically using neural phoneme language models across languages, including Finnish alongside an Estonian non-harmony contrast and analyses of neutral vowels. Astrach and Pinter [6] probed subphonemic features in morphological transformers using nonce inputs, finding long-distance harmony more linearly accessible in contextual encoder states than in static embeddings. Normative descriptions of Finnish harmony, loanwords, and clitics come from VISK and Kielitoimisto [1, 2, 7, 8], and the diachronic loss of harmony in Estonian is treated in Kiparsky and Pajusalu [9] and Kallio [10].

Accordingly, we do not claim embedding analogies, neutral-span decay on nonce stems, or a Finnish–Estonian typological contrast as independent discoveries. Our contribution lies in: (i) parameter-matched depth comparisons on a verified zero-leakage, Voikko-case-validated split with head-clustered inference and neutral-tail baselines, (ii) within-class versus cross-vowel causal patching and cross-pair directional ablation, (iii) length- and CV-matched testing with novelty-filtered nonce tails showing strong front preferences on Voikko/train-filtered nonce tails, without ruling out learned substring associations, and (iv) a full-lexicon 5-fold Voikko-validated error corpus documenting error rates across attested Finnish word forms.

## 3. Methods

### 3.1 Zero-Leakage Head-Lemma Split and Full-Denominator Morphological Validation

From the OpenSubtitles-2018 Finnish word-frequency list [11] ($2{,}492{,}889$ types; SHA-256 `d8c3cb8cef36a6c4c5a5059a04695725f95f7adb83ea6ab757a5414d3f2cf76c`), filtering to lowercase $\Sigma = \{\text{a},\ldots,\text{z},\text{ä},\text{ö}\}$, lengths $2$–$28$, count $\ge 2$, and at least one non-proper-noun Voikko (`libvoikko` 4.3, `voikko-fi` 2.5) analysis yields $725{,}688$ forms. For every non-proper-noun analysis of a word, we extract the lowercase head lemma from Voikko's `WORDBASES` field ($725{,}531/725{,}688$; $157$ `BASEFORM` fallbacks).

To prevent multi-analysis homographs from leaking head lemmas across splits (naive connected-component grouping percolates $588{,}270/725{,}688$ words into one cluster), we partition all unique head lemmas deterministically by MD5 modulo $100$ into train ($86\%$: $14$–$99$), validation ($7\%$: $7$–$13$), and test ($7\%$: $0$–$6$). A word enters split $s$ if and only if **all** of its candidate head lemmas hash to $s$; words spanning multiple splits are excluded as cross-split bridges ($16{,}218$ words, $2.23\%$). Programmatic assertions confirm $0$ shared candidate head lemmas across train ($618{,}094$ words; $17{,}504$ heads), validation ($40{,}920$; $1{,}338$ heads), and test ($50{,}456$; $1{,}348$ heads). Note that head-role disjointness guarantees $0/21$ held-out `B+N` head lemmas appear as standalone or head words in training, while allowing a head string to appear as a compound *modifier* in training (`19/21` do so; audited in `2026-12-02_v3_analysis.json`).

**Full-denominator morphological validation.** On the validation and test splits, we select unambiguous (`ambiguous == 0`, `ambig_head == 0`, length $> 5$) forms ending in *-ssa/-ssä, -sta/-stä, -lla/-llä,* or *-lta/-ltä* **only if**: (1) Voikko's `SIJAMUOTO` confirms the exact corresponding grammatical case (`sisaolento`, `sisaeronto`, `ulkoolento`, `ulkoeronto`), and (2) full `libvoikko.Voikko("fi").analyze(twin)` returns empty for the opposite-harmony twin (defining the evaluated non-standard competitor set). On test, this removes $336$ wrong-case coincidences and $36$ Voikko-accepted twins from $7{,}050$ terminal matches, leaving **$6{,}678$ validated items ($717$ unique heads)**, including **$206$ `B+N` compounds ($21$ unique heads, $206/206$ front-taking)** and **$2{,}609$ simplex back forms**. On validation, $6{,}122$ matches filter to $5{,}776$ validated items ($299$ wrong-case, $47$ Voikko-accepted twins).

### 3.2 Architectures, Baselines, and Head-Clustered Inference

All models are pre-LayerNorm causal character GPTs ($V = 31$, $T_{\max} = 30$, $H = 4$, MLP width $4 d_{\text{model}}$, GELU, untied embeddings, dropout $0.1$). We trained $5$ architectures $\times$ $3$ seeds $= 15$ models for $16$ epochs (batch size $1{,}024$ shuffled word forms, AdamW peak lr $10^{-3}$, $400$-step linear warmup, cosine decay to $5\%$, `bfloat16`), saving both best unseen-lemma validation (`best.pt`) and epoch-16 (`final.pt`) checkpoints: `L4_d256` ($3{,}179{,}039$ params), `L2_d360` ($3{,}150{,}751$ params), `L1_d512` ($3{,}198{,}495$ params), `L1_d256` ($812{,}831$ params), and attention-only `L1ao_d256` ($286{,}751$ params).

We evaluate four diagnostic baselines on the exact validated denominator: (i) **any-back**, (ii) **last-harmonic-vowel**, (iii) **always-front**, and (iv) a **neutral-tail heuristic** applying last-harmonic-vowel except when $\ge k$ trailing neutral vowels follow a back vowel (predicting front). Tuning $k \in \{1,\ldots,5\}$ on the $5{,}776$ validated validation items selects $k = 4$ ($96.52\%$ val accuracy; $k = 1, 2, 3, 5$ score $55.89\%, 78.41\%, 93.75\%, 96.52\%$); we also report $k = 2$.

**Scoring and uncertainty.** Held-out and 5-fold evaluations use **whole-word log-odds** (including `EOS`): $\Delta_{\text{word}}(s; b, f) = \log P(s \mathbin{\Vert} b \mathbin{\Vert} \text{EOS}) - \log P(s \mathbin{\Vert} f \mathbin{\Vert} \text{EOS})$. Patching, ablation, steering, and lens evaluations use **next-vowel logit difference** $\Delta_{\text{logit}}(c; v_b, v_f) = z(v_b \mid c) - z(v_f \mid c)$. To account for multiple inflections sharing a head lemma, all test-set $95\%$ CIs and paired model/baseline differences use **head-lemma-clustered bootstrap resampling** ($2{,}000$ resamples of unique head lemmas with replacement over 3-seed item-level mean outcomes). These intervals resample heads **conditional on the three fitted runs** and are therefore reported alongside training-seed standard deviations (which capture run-to-run variance separately).

### 3.3 Probe Populations, Causal Interventions, and 5-Fold Trap Mining

**Synthetic nonce populations (`B3`, `F3`, `make_wug.py`).** Generated deterministically (`seed=20261202`; exact fixture supplied in `data/wug_sets.json`, with `make_wug.py --lexicon` supporting regeneration): each syllable picks an onset from `ptksmnlrhjv` (dropped with probability $0.12$ initially; medial onsets pick a single consonant with probability $0.65$ or one of $22$ Finnish medial clusters with probability $0.35$) plus a vowel from $B=\{a,o,u\}$ (weights $4,2,3$), $F=\{\text{ä},\text{ö},y\}$ ($4,1,3$), or $N=\{e,i\}$ ($1,1$). `B3` ($n=300$ unique stems) follows `BBB` and `F3` ($n=300$) follows `FFF`. A stem is kept only if neither the bare stem nor any of its $28$ inflected forms across $14$ harmonic suffix pairs appears in the lexicon or is accepted by Voikko. We split `B3` and `F3` (`seed=0`) into $150+150$ direction-fitting stems and $150+150$ held-out test stems.

- **Within-class vs. cross-vowel L0-MLP patching.** Across $256$ consonant frames $C_1 V_1 C_2 i C_3 i \text{ss\_}$ sampled with replacement (`seed=42`, $C \in \text{kptlmnrsvhj}$, $C_1 \neq C_2 \neq C_3$; $236$ unique frames) instantiated for all $V_1 \in \{a,o,u,\text{ä},\text{ö},y\}$, we patch `mlp_out.0` at $V_1$ across corresponding harmonic-pair swaps ($a \leftrightarrow \text{ä}, o \leftrightarrow \text{ö}, u \leftrightarrow y$), cross-vowel between-class swaps ($a \leftarrow \text{ö}, a \leftarrow y, o \leftarrow \text{ä}, u \leftarrow \text{ä}, \text{ä} \leftarrow o, \text{ä} \leftarrow u$), and within-class letter changes ($a \leftarrow o, a \leftarrow u, o \leftarrow u, \text{ä} \leftarrow \text{ö}, \text{ä} \leftarrow y, \text{ö} \leftarrow y$). Summary error bars in Figure 2A report mean $\pm$ sd across the **3 seed-level pair-averaged means**.
- **Directional ablation and steering.** Fitting $d_\ell = \mu_{\text{back},\ell} - \mu_{\text{front},\ell}$, unit vector $\hat{u}_\ell = d_\ell / \|d_\ell\|_2$, and midpoint $m_\ell = \frac{1}{2}(\mu_{\text{back},\ell} + \mu_{\text{front},\ell})$ solely on the $150+150$ fitting stems in `<stem>ss_`, we project out $\hat{u}_\ell$ at the suffix position on the $150+150$ held-out stems across `ss`, `ll` ($a/\text{ä}$), `k` ($o/\text{ö}$), and `tt` ($u/y$):

$$h'_\ell = h_\ell - \big((h_\ell - m_\ell)^\top \hat{u}_\ell\big)\,\hat{u}_\ell,$$

compared against the mean over $5$ random unit vectors, alongside additive steering $h'_\ell = h_\ell \pm 1.5 d_\ell$. We also validate the harmony lens $r_\ell(h_\ell) = 2(h_\ell - m_\ell)^\top d_\ell / \|d_\ell\|_2^2$ on the $150+150$ held-out simplex stems.
- **Length- and CV-matched neutral-tail test with novelty filtering.** For every unique stem among the Voikko-validated test `B+N` compounds ending in *-ssä/-llä* ($n=126$ stems across $15$ unseen heads), we sample a synthetic neutral tail preserving exact character length and CV skeleton (`e/i` at vowels, distinct consonants from `kptlmnrsvh` at consonants) and **reject any candidate** where either the replacement tail or the full suffixed compound appears in training or is recognized by Voikko ($0/126$ accidental lexical matches).
- **5-fold Voikko-validated trap mining.** Partitioning head-lemma hashes into five $20\%$ test folds (each paired with $8\%$ disjoint validation and $72\%$ disjoint training heads, asserting $0$ shared heads per fold), we train five `L4_d256` models ($16$ epochs) and apply full Voikko `SIJAMUOTO` and full-Voikko twin validation across the entire 5-case denominator (*-ssa/-ssä, -sta/-stä, -lla/-llä, -lta/-ltä, -na/-nä*).
- **Estonian descriptive contrast.** Six matched 4-layer models ($3$ seeds Finnish, $3$ seeds Estonian; $400\text{k}$ raw types [11, 12], Estonian SHA-256 `8b0dbb18efd797a497878caae9597fe230be5162dcc6a39d4a35299bb8c60e14`, $8$ epochs, `--no_wug`; Estonian $\text{ü}\mapsto y, \text{õ}\mapsto q$) provide a descriptive typological reference.

## 4. Results and Supporting Evidence

### 4.1 Parameter-Matched Depth Scaling and Diagnostic Baselines

Table 1 and Figure 1 summarize performance across all $15$ models and $4$ baselines on the $6{,}678$ Voikko-validated test items ($717$ independent unseen heads). Under this fixed training recipe and parameter budget near $3.18\text{M}$, depth yields large head-clustered gains on unseen `B+N` compounds ($n=206$, $21$ heads): `L4_d256` reaches **$89.48\% \pm 0.56\%$** (`best.pt`, head-clustered $95\%$ CI $[80.3, 95.1]$) and **$92.88\% \pm 0.74\%$** (`final.pt`, $[83.5, 97.1]$), beating parameter-matched `L2_d360` by **$+12.46\%$** ($[+4.97, +24.83]$; epoch-16 gain $+10.52\%$ $[+3.43, +23.73]$) and `L1_d512` by **$+37.70\%$** ($[+28.51, +45.91]$).

| Model / Baseline (3 seeds: seed mean $\pm$ sd; [head-clustered 95% CI]) | Params | Test bpc | All Validated ($n=6{,}678$, 717 heads) | Simplex Back ($n=2{,}609$) | B+N Best ($n=206$, 21 heads) | B+N Ep16 ($n=206$, 21 heads) |
|---|---:|---:|---:|---:|---:|---:|
| Any-back baseline | — | — | $92.59\%$ | $100.0\%$ | $0.00\%$ | — |
| Last-harmonic-vowel baseline | — | — | $96.91\%$ | $100.0\%$ | $0.00\%$ | — |
| Always-front diagnostic baseline | — | — | $26.38\%$ | $0.00\%$ | $100.0\%$ | — |
| Neutral-tail heuristic ($k=4$, val-tuned) | — | — | $97.35\%$ | $98.70\%$ | $36.41\%$ | — |
| Neutral-tail heuristic ($k=2$, aggressive) | — | — | $84.88\%$ | $79.72\%$ | $100.0\%$ | — |
| `L1ao_d256` (1L attn-only) | $0.29\text{M}$ | $3.026 \pm 0.008$ | $95.82\% \pm 0.31\%$ $[92.7, 98.0]$ | — | $31.39\% \pm 9.58\%$ $[18.0, 43.5]$ | $29.77\% \pm 12.37\%$ $[16.1, 41.8]$ |
| `L1_d256` (1L width-matched) | $0.81\text{M}$ | $2.692 \pm 0.004$ | $95.45\% \pm 0.07\%$ $[92.4, 97.7]$ | — | $35.11\% \pm 11.03\%$ $[26.5, 47.5]$ | $41.75\% \pm 9.26\%$ $[31.7, 52.6]$ |
| `L1_d512` (1L **param-matched**) | $3.20\text{M}$ | $2.680 \pm 0.005$ | $95.91\% \pm 0.26\%$ $[93.0, 97.9]$ | — | $51.78\% \pm 18.48\%$ $[38.1, 60.6]$ | $50.65\% \pm 14.89\%$ $[36.3, 60.0]$ |
| `L2_d360` (2L **param-matched**) | $3.15\text{M}$ | $2.640 \pm 0.005$ | $98.68\% \pm 0.09\%$ $[97.8, 99.3]$ | — | $77.02\% \pm 3.23\%$ $[56.8, 89.5]$ | $82.36\% \pm 1.22\%$ $[64.2, 92.3]$ |
| `L4_d256` (4L **param-matched**) | $3.18\text{M}$ | $2.586 \pm 0.016$ | $99.35\% \pm 0.03\%$ $[98.9, 99.7]$ | — | $89.48\% \pm 0.56\%$ $[80.3, 95.1]$ | $92.88\% \pm 0.74\%$ $[83.5, 97.1]$ |

The diagnostic baselines clarify the trade-off: `always-front` and aggressive `neutral-tail (k=2)` achieve $100\%$ on `B+N` at the cost of collapsing overall accuracy to $26.38\%$ and $84.88\%$, whereas val-optimal `neutral-tail (k=4)` reaches $97.35\%$ overall but only $36.41\%$ on `B+N`. `L4_d256` outperforms `neutral-tail (k=4)` by **$+2.00\%$** ($[+0.69, +3.97]$, $717$ heads) overall and **$+53.07\%$** ($[+31.82, +65.61]$, $21$ heads) on `B+N`, and beats `last-harmonic-vowel` by $+2.43\%$ ($[+0.62, +5.14]$) overall. Across all $15/15$ models, input letter embeddings rank the true harmonic pairing $1/60$ (`L4_d256` mean pair cosine $0.197 \pm 0.017$, $6.0/6$ analogies).

![Two-panel figure showing parameter-matched depth scaling on Voikko-validated B+N compounds with head-clustered 95% CIs and overall validated accuracy against heuristic baselines and bpc.](supplement/fig1_v3_depth.png)

*Figure 1. Voikko-validated zero-leakage benchmark ($n=6{,}678$ items, $717$ unseen heads; $5$ architectures $\times$ $3$ seeds). Error bars show head-lemma-clustered $95\%$ bootstrap CIs conditional on the 3 runs.*

### 4.2 Causal Controls: Harmony Class vs. Letter Identity and Directional Ablation

Figure 2 presents our two causal controls on `L4_d256` (mean $\pm$ sd across the $3$ seed-level means):

1. **In the tested contexts, layer-0 MLP patches at `V1` change downstream suffix preference much more between harmony classes than within a class.** Patching `mlp_out.0` at `V1` with a *within-class* vowel ($a \leftarrow o, a \leftarrow u, o \leftarrow u, \text{ä} \leftarrow \text{ö}, \text{ä} \leftarrow y, \text{ö} \leftarrow y$) changes the suffix logit difference by only **$0.45 \pm 0.13$ nats** ($3.0\%$ flips). By contrast, *cross-vowel between-class* swaps ($a \leftarrow \text{ö}, a \leftarrow y, o \leftarrow \text{ä}, u \leftarrow \text{ä}, \text{ä} \leftarrow o, \text{ä} \leftarrow u$) shift the suffix logit by **$7.33 \pm 1.17$ nats** ($68.1\%$ flips, $81.3\%$ fractional recovery), matching **corresponding harmonic-pair swaps** (**$7.28 \pm 1.24$ nats**, $69.0\%$ flips, $79.1\%$ recovery).
2. **Directional ablation and cross-pair transfer.** Table 2 shows the effect of projecting out a single unit vector $\hat{u}_\ell$ fitted solely on the $150+150$ `B3`/`F3` fitting stems in `-ss_`. At `resid_post.3`, ablating $\hat{u}_3$ removes **$99.3\%$** of the `-ss_` class-mean logit gap (accuracy $99.4\% \to 51.3\%$) and **$94.1\%$** of `-ll_` ($100.0\% \to 58.3\%$), while reducing out-of-pair `-tt_` ($u/y$) by **$48.5\%$** and `-k_` ($o/\text{ö}$) by **$36.5\%$** (random unit direction: $<0.5\%$ gap reduction, $0\%$ accuracy drop). At the penultimate block (`resid_post.2`), ablating $\hat{u}_2$ removes $61.0\%$ (`ss`), $47.2\%$ (`ll`), $36.5\%$ (`tt`), and $32.8\%$ (`k`). Because projecting out a class-mean direction at the final stream does not by itself identify a unique circuit or prove that all harmony information has vanished, the cross-suffix transfer (`ll`, `k`, `tt`) and penultimate-block interventions provide the key corroborating evidence for a shared harmony subspace alongside pair-specific components.

| Context (Pair) | Site | Base Acc | Ablate 1 Dir Acc | Random Dir Acc | Gap Reduction | Steer $\alpha=1.5$ (B$\to$F / F$\to$B) |
|---|---|---:|---:|---:|---:|---:|
| `-ss_` ($a/\text{ä}$, fit) | Block 3 (`resid_post.2`) | $99.4\%$ | $89.6\%$ | $99.5\%$ | $61.0\%$ | $100.0\% / 100.0\%$ |
| `-ll_` ($a/\text{ä}$, xfer) | Block 3 (`resid_post.2`) | $100.0\%$ | $94.9\%$ | $100.0\%$ | $47.2\%$ | $99.1\% / 100.0\%$ |
| `-k_` ($o/\text{ö}$, xfer) | Block 3 (`resid_post.2`) | $89.4\%$ | $82.8\%$ | $89.4\%$ | $32.8\%$ | $65.6\% / 99.1\%$ |
| `-tt_` ($u/y$, xfer) | Block 3 (`resid_post.2`) | $99.4\%$ | $95.2\%$ | $99.4\%$ | $36.5\%$ | $93.3\% / 96.4\%$ |
| `-ss_` ($a/\text{ä}$, fit) | Block 4 (`resid_post.3`) | $99.4\%$ | $51.3\%$ | $99.5\%$ | $99.3\%$ | $100.0\% / 100.0\%$ |
| `-ll_` ($a/\text{ä}$, xfer) | Block 4 (`resid_post.3`) | $100.0\%$ | $58.3\%$ | $100.0\%$ | $94.1\%$ | $100.0\% / 100.0\%$ |
| `-k_` ($o/\text{ö}$, xfer) | Block 4 (`resid_post.3`) | $89.4\%$ | $81.3\%$ | $89.5\%$ | $36.5\%$ | $96.9\% / 100.0\%$ |
| `-tt_` ($u/y$, xfer) | Block 4 (`resid_post.3`) | $99.4\%$ | $89.9\%$ | $99.4\%$ | $48.5\%$ | $85.1\% / 91.6\%$ |

![Two-panel causal control figure showing Layer-0 MLP within-class vs cross-vowel between-class patching at V1 with seed-level error bars and directional ablation logit-gap reductions across four suffix contexts.](supplement/fig2_v3_causal.png)

*Figure 2. Causal mechanism controls (`L4_d256`, mean $\pm$ sd across 3 seed-level means). (A) Layer-0 MLP patching at `V1` across $256$ sampled ($236$ unique) frames. (B) Projecting out a single `-ss_` unit vector across four suffix contexts.*

### 4.3 Matched-Tail Test (Novelty-Filtered) and Simplex Harmony-Lens Validation

On the $150+150$ held-out `B3`/`F3` simplex stems, the harmony lens separates back from front with AUC **$1.000$** at blocks 2, 3, and 4 in all three `L4_d256` seeds (sign accuracy $0.987$–$1.000$; per-item sd $0.28$–$0.46$), whereas block 1 is unreliable in two of three seeds (`s0` AUC $0.918$, sd $0.84$; `s1` AUC $0.586$, sd $3.09$; `s2` AUC $0.591$, sd $2.98$; saved in `2026-12-02_v3_analysis.json`).

`matched.tsv` records each retained pair and its next-letter logit differences (a minus ä) for each seed. We reconstructed these values on CPU from the original best checkpoints, not from archived individual logits. For each accepted replacement we checked the bare tail and the full suffixed word against both the training forms and Voikko. Zero hits describes the retained set, not all attempts or all possible lexical resources.

Applying the matched-tail test to the $126$ Voikko-validated unseen `B+N` stems ($15$ heads) with Voikko- and training-filtered nonce neutral tails ($0/126$ accidental lexical hits) yields Figure 3:

- **Novelty-filtered nonce tails already elicit strong front preferences:** Filtered nonce neutral tails select front endings on **$83.3\%, 84.9\%, 84.1\%$** of items across seeds (mean logit differences $-3.77$ $[-4.45, -3.22]$, $-3.03$ $[-3.82, -1.86]$, $-3.11$ $[-3.54, -2.49]$ nats), compared to **$90.5\%, 90.5\%, 88.1\%$** ($-4.64, -5.08, -3.60$ nats) for the unseen real heads.
- **Residual real-minus-nonce differences remain unresolved:** All three per-seed head-clustered $95\%$ CIs for `real − nonce` cross zero (seed 0: $-0.87$ $[-2.50, +1.34]$, seed 1: $-2.05$ $[-4.61, +1.03]$, seed 2: $-0.48$ $[-2.68, +1.54]$ nats), and per-item lens distributions overlap broadly at block 4 (AUCs $0.56, 0.66, 0.57$). Crossing zero does not prove equivalence between real and nonce tails, and $19/21$ test `B+N` head lemmas appeared as compound modifiers elsewhere in training; we therefore conclude strictly that front preferences arise strongly even on Voikko/train-filtered nonce neutral tails.

![Two-panel matched-tail figure showing per-seed unseen real vs Voikko/train-filtered nonce log-odds with head-clustered 95% CIs crossing zero, and overlapping per-item harmony lens distributions.](supplement/fig3_v3_matched.png)

*Figure 3. Novelty-filtered matched-tail test ($n=126$ pairs, $15$ unseen heads; $0/126$ accidental Voikko/train matches). Filtered nonce tails elicit $84.1\%$ front preferences; all three per-seed `real − nonce` CIs cross zero.*

### 4.4 Descriptive 5-Fold Trap Corpus (*Ansasanat*)

Re-scoring all five strictly disjoint `L4_d256` folds with full Voikko `SIJAMUOTO` and full-Voikko twin filtering across the entire 5-case denominator filters $110{,}845$ terminal matches down to **$100{,}344$ validated forms** ($9{,}931$ wrong-case coincidences and $570$ Voikko-accepted twins removed—only $147$ twins appeared in the observed frequency list, confirming that full Voikko catches $3.9\times$ more valid competitors). Overall out-of-fold accuracy is **$98.62\%$** ($1{,}390$ verified traps, released in `v3_finnish_5fold_traps.tsv`).

Stratifying all **$40{,}502$ Voikko-validated simplex back-vowel OOF forms** by trailing neutral-vowel count $k$ after the last back vowel yields a sharp descriptive trend for the filtered OpenSubtitles/Voikko population (Figure 4A; note that word length, morphology, and lexical composition co-vary with $k$, so this curve is descriptive rather than isolating a causal effect of adding neutral vowels):

| Trailing neutral vowels $k$ (simplex back OOF) | Errors | Denominator ($n$) | Error rate | Illustrative verified traps |
|---|---:|---:|---:|---|
| $k = 0$ | $4$ | $14{,}322$ | $0.03\%$ | — |
| $k = 1$ | $14$ | $13{,}158$ | $0.11\%$ | *puuhissa*, *pilotissa*, *kloonina* |
| $k = 2$ | $79$ | $10{,}167$ | $0.78\%$ | *vihanneksista*, *kuvaelmissa*, *puhelimella* |
| $k = 3$ | $117$ | $2{,}070$ | $5.65\%$ | *tutkielmista*, *suojelevista* |
| $k \ge 4$ | $92$ | $785$ | $11.72\%$ | *parveilevista*, *tungettelevista*, *pullistelevista* |

Across all categories (Figure 4B), errors concentrate in `B+N` compounds ($652/2{,}895 = 22.52\%$: e.g., *suovedessä*, *sukunimeltä*, *maanteiltä*, *karkuteillä*) and simplex neutral stems ($93/3{,}297 = 2.82\%$), while disharmonic loanwords drop to $4/403 = 0.99\%$ (*countryssa*, *countrysta*, *countrylla*, *amatööreinä*) once full Voikko validation removes dual-harmony borrowings accepted in both variants, and conflict compounds ($47/12{,}019 = 0.39\%$) and harmonic compounds ($166/29{,}188 = 0.57\%$) sit near ceiling.

![Two-panel 5-fold figure showing descriptive simplex-back error rates across trailing neutral vowels k=0 to 4+ and error rates with denominators across all 7 categories.](supplement/fig4_v3_kfold.png)

*Figure 4. Full-lexicon 5-fold Voikko-validated evaluation ($100{,}344$ forms $\to$ $1{,}390$ traps). (A) Descriptive error rate on simplex back stems ($n=40{,}502$) by trailing neutral vowels. (B) Category error rates with full denominators.*

### 4.5 Descriptive Estonian Contrast and Illustrative Slang Coverage

On $400\text{k}$ raw OpenSubtitles word forms ($4$-layer, $3$ seeds each), Finnish models show a `CVC_` harmony log-odds shift of $+7.93 \pm 0.17$ nats ($+4.82 \pm 0.31$ across a neutral syllable) and $6.0/6$ input-embedding analogies (mean cosine $0.231 \pm 0.014$, rank $1/60$ in $3/3$ seeds), versus $+1.09 \pm 0.37$ nats ($+0.39 \pm 0.07$ across a neutral syllable) and $2.3/6$ analogies (mean cosine $0.093 \pm 0.014$, ranks $3, 1, 2/60$) in Estonian (Figure 5). Because changing languages varies lexicon, morphology, and vowel distribution jointly, this serves strictly as a descriptive typological reference consistent with [5].

![Two-panel descriptive comparison of Finnish and Estonian 4-layer character GPTs showing behavioral harmony shifts across CVC and neutral-intervening contexts and vowel embedding alignment.](supplement/fig5_v3_fi_vs_et.png)

*Figure 5. Descriptive typological reference comparing matched Finnish and Estonian 4-layer character GPTs ($3$ seeds each, $400\text{k}$ raw types).*

On $12$ attested slang and Finglish entries from Urbaani Sanakirja (`URBAANI_12` in `analyze_v3.py`), `L4_d256` ($3$ seeds) agrees $12/12$ with the last-harmonic-vowel baseline on *-ssa/-ssä* ($9/12$ absent as surface base forms and $8/12$ absent across stem-prefixed inflections in `lexicon_v2` train). Because the baseline also scores $12/12$, this panel is strictly illustrative of robustness under high surprisal (*bäkdoori*) and qualitative clitic weakening (*bängeri* $-5.26 \pm 0.45$ on *-ssä* vs. $-1.57 \pm 1.41$ on *-ko/-kö*; *kännikalagängi* $-7.46$ vs. $-0.37$) [8].

## 5. Limitations and Scope

1. **Conditional head-clustered CIs and training-recipe scope.** Head-clustered CIs condition on the three fitted runs rather than folding in training-run variance (which is large for `L1_d512`), and parameter-matched depth advantages hold under a fixed parameter budget and training schedule. We did not measure equivalent computational cost or isolate depth from width and optimization.
2. **Bounded causal scope.** Layer-0 patching and residual projection establish intervention effects on tested simplex nonce contexts, but do not prove a unique circuit, do not prove all harmony information is removed by one projection, and do not explain the compound-reset mechanism; $51\%$–$63\%$ of $o/\text{ö}$ and $u/y$ logit gaps remain intact after ablating the `-ss_` direction.
3. **Modifier exposure and matched-tail interpretation.** Head-role disjointness excludes test head lemmas from training heads (`0/21`) but not from training compound modifiers (`19/21`). Replacement tails alter segment identities and substring phonotactics simultaneously, and CIs crossing zero do not establish real/nonce equivalence.
4. **Descriptive neutral-span curve, Voikko competitor scope, and human calibration.** The 5-fold neutral-span curve is descriptive for the filtered OpenSubtitles/Voikko population (length and morphology co-vary with $k$), Voikko rejection defines the evaluated competitor set rather than certifying linguistic impossibility, each 5-fold split uses one seed, and parallels to human hesitation remain qualitative absent psycholinguistic wug data.

## 6. Reproducibility

Original experiments ran on one NVIDIA GeForce RTX 3090 (24 GB VRAM) using Python 3.13.18, PyTorch 2.15.0+cu132, NumPy 2.5.5, Matplotlib 3.11.2, Pillow 13.0.0, and `libvoikko` 4.3 (`voikko-fi` 2.5). Input frequency-list SHA-256 checksums: `fi_full.txt` = `d8c3cb8cef36a6c4c5a5059a04695725f95f7adb83ea6ab757a5414d3f2cf76c`, `et_full.txt` = `8b0dbb18efd797a497878caae9597fe230be5162dcc6a39d4a35299bb8c60e14`. The supplement includes the analysis and training scripts (`prep_data_v2.py`, `make_wug.py`, `train_v2.py`, `analyze_v3.py`, `kfold_traps.py`, `score_kfold_v3.py`, `prep_raw.py`, `crossling.py`, `make_figures_v3.py`, `vs_common.py`), the exact `data/wug_sets.json` fixture, per-seed item-level validated test predictions (`v3_test_items.tsv`), the $1{,}390$-entry Voikko-validated 5-fold trap corpus (`v3_finnish_5fold_traps.tsv`), full JSON metrics, all five 300-DPI figures, and commands in `README.md`. This revision adds a CPU replay of the matched comparison, not a repeat of training. Input lists and model weights are not bundled.

## 7. References

[1] Kotimaisten kielten keskus (Kotus). *Iso suomen kielioppi (VISK) § 15: Mitä vokaalisointu on?* Helsinki: Kotus, 2004. https://scripta.kotus.fi/visk/sisallys.php?p=15

[2] Kotimaisten kielten keskus (Kotus). *Iso suomen kielioppi (VISK) § 16: Taivutustunnusten ja johtimien vokaalin määräytyminen.* Helsinki: Kotus, 2004. https://scripta.kotus.fi/visk/sisallys.php?p=16

[3] Silfverberg, M., Mao, L., and Hulden, M. Sound analogies with phoneme embeddings. *Proceedings of the Society for Computation in Linguistics (SCiL)*, 1:136–144, 2018. https://aclanthology.org/W18-0314

[4] Mayer, C. and Nelson, M. Phonotactic learning with neural language models. *Proceedings of the Society for Computation in Linguistics (SCiL)*, 3:291–301, 2020. https://aclanthology.org/2020.scil-1.36

[5] Steuer, J., Abdullah, B. M., List, J.-M., and Klakow, D. Information-theoretic characterization of vowel harmony: A cross-linguistic study on word lists. *Proceedings of the 5th Workshop on Research in Computational Linguistic Typology and Multilingual NLP (SIGTYP)*, pp. 96–109, 2023. https://aclanthology.org/2023.sigtyp-1.10/

[6] Astrach, G. and Pinter, Y. Probing subphonemes in morphology models. *Findings of the Association for Computational Linguistics: ACL 2025*, pp. 12954–12961, 2025. https://doi.org/10.18653/v1/2025.findings-acl.672

[7] Kielitoimiston ohjepankki (Kotus). *Vierassanojen taivutuspäätteen vokaali: perustapaukset ja yhdyssanat.* Helsinki: Kotus. https://kielitoimistonohjepankki.fi/ohje/vierassanojen-taivutuspaatteen-vokaali-perustapaukset-kaviaaria-inkivaaria-argumentissa

[8] Kielitoimiston ohjepankki (Kotus). *Vierassanojen vokaali: johdokset ja liitepartikkelit (appelsiiniko).* Helsinki: Kotus. https://kielitoimistonohjepankki.fi/ohje/vierassanojen-vokaali-johdokset-marttyyrius-ja-marttyyriys-ja-liitepartikkelit-appelsiiniko

[9] Kiparsky, P. and Pajusalu, K. Towards a typology of disharmony. *The Linguistic Review*, 20(2–4):217–241, 2003. https://doi.org/10.1515/tlir.2003.009

[10] Kallio, P. The diversification of Proto-Finnic. In J. Ahola and Frog (eds.), *Fibula, Fabula, Fact: The Viking Age in Finland*, Studia Fennica Historica 18, pp. 155–168. Helsinki: Suomalaisen Kirjallisuuden Seura, 2014. https://doi.org/10.21435/sfh.18

[11] Hermit Dave. *FrequencyWords: Finnish OpenSubtitles-2018 word frequency list (`fi_full.txt`).* GitHub repository, 2018. https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/fi/fi_full.txt

[12] Hermit Dave. *FrequencyWords: Estonian OpenSubtitles-2018 word frequency list (`et_full.txt`).* GitHub repository, 2018. https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/et/et_full.txt
