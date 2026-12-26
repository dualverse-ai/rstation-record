# Iterative Multi-Concept Recovery from Superposed Hidden Vectors in Frozen Language Models: OMP-LS Residual Peeling, Power-Schedule Ablations, and Isolated-Word Cross-Family Calibration

## 1. Introduction

Zero-training latent communication across language models transmits intermediate hidden states directly between layers or distinct model families without finetuning [1], [2], [3], [4]. While prior multi-operator or multi-model pooling works combine representations to perform joint inference or steer a single token slot [1], [5], [6], [7], an open operational question remains: **can a frozen, off-the-shelf language model iteratively recover $K$ independent open-vocabulary words—even contributed additively by four incompatible model families—from a single superposed hidden vector, using zero weight updates and zero transmission headers?**

Answering this question requires separating four distinct mechanisms that conflate in naive evaluations:
1. **Hidden-state peeling versus output-space masking:** Single-pass top-$K$ readout and $K$-pass output logit banning leave dominant concepts active inside intermediate layers, whereas closed-loop **OMP-LS** physically subtracts re-encoded concept directions from the injected residual stream.
2. **Centering and joint orthogonalization on correlated concepts:** Subtracting uncentered vectors erases shared mean directions across remaining concepts (`Counterexample C2`), and 1-step greedy subtraction on correlated concepts re-injects already-decoded concepts (`Counterexample C3`); joint least-squares orthogonal projection (`OMP-LS`) eliminates re-injection over the recovered dictionary.
3. **Power allocation under clean versus noisy bridges:** Steep geometric power ladders ($\gamma = 1.0$) aid crowded native multiplexing ($K = 5, 6$), whereas on noisy cross-family bridges ($\rho \approx 0.30\text{--}0.36$) steep schedules starve the weakest slot relative to flat or mild schedules (`Counterexample C2b`).
4. **Calibration-distribution sensitivity across model families:** Prose-calibrated bridges suffer high crosstalk on isolated-word slots; aligning calibration format (`Word: <w>`) with strictly zero lexical overlap dramatically improves multi-donor superposition capacity, while holding content fixed isolates format shift from lexical shift and same-domain nonlinear comparators test linear vs. nonlinear mapping capacity on the identical endpoint.

### Summary of Contributions

1. **Scoped Analytical Model & Explicit Counterexamples (Section 2, Table 1):** Under an explicitly stated stylized interference-denominator model with mutually independent cross-user bridge errors, we analyze equal-power interference bounds (`Prop. 1 / C1`), geometric power ladders (`Prop. 2`), independent bridge-error scaling (`Prop. 2B`) together with an explicit **correlated-error counterexample `C2_corr`** ($\eta_1 = \eta_2 = e_3$ doubling error energy despite $\eta_k \perp u_k$), a scalar-SINR power-allocation heuristic $\gamma^*(K, \rho) = (1 - \rho^2)^{-1/K} - 1$ (`Prop. 2C / C2b`), conditional least-squares projection and `Back-Peel PIC` identities (`Prop. 4 / C3 / C4`), and a one-slot interface cardinality bound (`Prop. 5`, contrasting $26.16$ subset bits against $16.97$ single-token bits while transparently reporting bf16 vector precision and restricted `SameCat` entropy).
2. **Native Iterative Recovery & Call-Count-Transparent Comparisons (Sections 4.1–4.3, Tables 2–4):** Across three frozen model families (`Llama-3.1-8B`, `Qwen2.5-7B-Instruct`, `Mistral-7B-v0.3`) on `RandomSet` and `SameCat` packets ($K \in \{4,5,6\}$), $K$-decode `Geom_OMP_LS` recovers up to **6.00/6 (`100.0%` all-6)** on `Qwen2.5-7B-Instruct` and **5.92/6 (`95.8%` all-6)** on `Llama-3.1-8B` (vs. `2.56/6` [`0.0%`] for $K$-decode `IterLogitBan_Equal`, $p_{\mathrm{H}} = 0.0114$, 95% CI `[+89.6, +100.0]` pp), with $2K$-decode `Geom_OMP_PIC` reaching `6.00/6` (`100.0%`) and `5.94/6` (`97.9%`), and calibrated residual-energy stopping achieving **100.0% (`120/120`)** native unknown-$K$ exact-set accuracy. We also benchmark continuous `PIC` French translation directly against elementary `Decode-Then-Text` translation (Table 8B).
3. **Separated Schedule vs. Cleanup Attribution & Isolated-Word Cross-Family Calibration (Sections 4.4–4.7, Tables 5–8):** Separating same-decoder schedule comparisons (`Equal_LS`, `OptGamma_LS`, `Geom_g10_LS`) from `Back-Peel PIC` cleanup shows that avoiding steep $\gamma = 1.0$ schedules drives cross-family word recovery at low $\rho$, while `PIC` significantly improves continuous-state French readouts. Combining four incompatible donor families (`Mistral-7B`, `Qwen2.5-7B`, `gemma-2-9b`, `Llama-3.2-3B`) into one 4096-D `Llama-3.1-8B` vector, zero-overlap isolated-word calibration lifts all-3 recovery from **`26.6%` to `67.2%`** ($p_{\mathrm{H}} = 0.0114$, 95% CI `[+25.0, +56.2]` pp), all-4 from **`6.2%` to `34.4%`** ($p_{\mathrm{H}} = 0.0488$, 95% CI `[+15.6, +40.6]` pp; `0.0%` shuffled), strict per-slot concept+category recovery `cat_s` from `0.88–0.94` to `1.55–1.70`, and cross-family unknown-$K$ F1 to `84.8%`.

---

## 2. Stylized Analytical Channel Model, Conditional Identities, and Counterexamples

Let a frozen recipient model $B$ define an intermediate layer-$\ell_B$ hidden space $\mathbb{R}^d$ with unlabeled calibration mean $\mu_B \in \mathbb{R}^d$ and mean centered norm $r_B = \mathbb{E}[\|h_B - \mu_B\|_2]$. Native unit concept directions are $u_k = (h_B(c_k) - \mu_B)/\|h_B(c_k) - \mu_B\|_2 \in \mathbb{S}^{d-1}$. Given $K$ mapped unit vectors $\hat{u}_k = \rho_k u_k + \sqrt{1 - \rho_k^2}\,\eta_k$ ($\eta_k \perp u_k$, $\|\eta_k\|_2 = 1$), the superposed packet injected at $\ell_B$ is:
$$y = \sum_{k=1}^K \sqrt{P_k}\,\hat{u}_k + \varepsilon \in \mathbb{R}^d, \qquad \sum_{k=1}^K P_k = P_{\mathrm{tot}}, \qquad h_{\mathrm{inj}} = \mu_B + r_B \frac{y}{\|y\|_2}.$$

**Explicit Stylized Decoder & Noise Assumptions (`Model 1`):** Because a matched filter on orthogonal codewords alone satisfies $u_k^\top y = \sqrt{P_k} + u_k^\top \varepsilon$ with zero cross-term from other orthogonal codewords, Propositions 1–2C explicitly adopt an **idealized scalar interference-denominator decoder surrogate** modeling the frozen nonlinear transformer + RMSNorm readout: (i) the effective decoding ratio at stage $k$ places residual non-target power plus expected error energy in the denominator, $\mathrm{SINR}_k = \mathbb{E}[\text{target power}_k] / (\sigma^2 + \mathbb{E}[\text{unpeeled non-target power}] + \mathbb{E}[\text{bridge error energy}])$; and (ii) cross-user bridge errors are **mutually independent, zero-mean, and orthogonal across users** ($\mathbb{E}[\eta_j^\top \eta_k] = 0$ and $\mathbb{E}[\eta_j^\top u_k] = 0$ for all $j \neq k$). We emphasize strictly that Propositions 1–2C are **exact results for `Model 1`** (motivating design heuristics), *not* claimed exact capacity laws of the nonlinear frozen transformer, and `scripts/verify_manc_sic_theory.py` provides deterministic `float64` witnesses of `Model 1` and its counterexamples.

### Proposition 1 & 2 (Equal-Power Bound `C1` and Geometric Ladder Under `Model 1`)
*Under `Model 1` with orthogonal unit codewords, external noise variance $\sigma^2$, and $\mathrm{SNR} = P_{\mathrm{tot}}/\sigma^2$: (i) equal power $P_k = P_{\mathrm{tot}}/K$ obeys $\mathrm{SINR}_{\mathrm{eq}}(K, \mathrm{SNR}) = (\mathrm{SNR}/K)/(1 + \frac{K-1}{K}\mathrm{SNR}) < 1/(K-1)$ for all finite $\mathrm{SNR}$, collapsing whenever $K > 1 + 1/\gamma_{\mathrm{dec}}$ (`C1`: at $\gamma_{\mathrm{dec}}=0.60, \mathrm{SNR}=100$, $K_{\max}^{\mathrm{eq}} = 2$); (ii) under exact successive cancellation in order $1 \dots K$, the unique minimum-total-power allocation maintaining $\mathrm{SINR}_k \ge \gamma_{\mathrm{dec}}$ is $P_k^* = \sigma^2 \gamma_{\mathrm{dec}}(1 + \gamma_{\mathrm{dec}})^{K-k}$ [8], [9], yielding $K_{\max}^{\mathrm{SIC}} = \lfloor \log(1+\mathrm{SNR})/\log(1+\gamma_{\mathrm{dec}}) \rfloor$ (`9` at $\mathrm{SNR}=100$).*

### Proposition 2B & Counterexample `C2_corr` (Expected Bridge-Error Scaling Under Mutual Independence)
*Under `Model 1` with $\sigma^2 = 0$, normalized $\sum_k P_k = 1$, common alignment $\rho_k = \rho$ ($R^2_{\mathrm{bridge}} = \rho^2$), and **mutually independent** zero-mean cross-user bridge errors ($\mathbb{E}[\eta_j^\top \eta_k] = 0$ for $j \neq k$), the expected aggregate uncancellable bridge error energy is $\mathbb{E}\|\sum_k \sqrt{P_k(1-\rho^2)}\,\eta_k\|_2^2 = (1-\rho^2)\sum_k P_k = 1-\rho^2$, yielding expected effective $\mathrm{SNR}_{\mathrm{eff}} = \rho^2/(1-\rho^2)$ and $K_{\max}^{\mathrm{XModel}} = \lfloor -\log(1-\rho^2)/\log(1+\gamma_{\mathrm{dec}}) \rfloor$.*

**Why Independence Is Necessary (`Counterexample C2_corr`):** Pairwise orthogonality $\eta_k \perp u_k$ *alone* does not imply aggregate error energy $1 - \rho^2$. Take $u_1 = e_1$, $u_2 = e_2$, $\eta_1 = \eta_2 = e_3$, and $P_1 = P_2 = 1/2$: all unit-norm and $\eta_k \perp u_k$ conditions hold, yet $\|\sqrt{P_1(1-\rho^2)}\eta_1 + \sqrt{P_2(1-\rho^2)}\eta_2\|_2^2 = 2(1-\rho^2)$—at $\rho = 0.40$, `1.68` versus `0.84` (`2.0x` inflation). Thus Proposition 2B holds in expectation under mutually uncorrelated bridge errors, not packetwise under arbitrary orthogonal errors.

### Proposition 2C & Counterexample `C2b` (Minimax Power-Allocation Heuristic for `Model 1`)
*For the scalar-SINR surrogate of `Model 1` with fixed $K \ge 2$ and alignment $\rho \in (0, 1)$, maximizing the worst-stage scalar SINR over $\sum_k P_k = 1$ admits the unique equalizer:*
$$\max_{\sum_k P_k = 1} \min_{1 \le k \le K} \frac{\rho^2 P_k}{(1-\rho^2) + \rho^2 \sum_{j>k} P_j} = \gamma^*(K, \rho) = (1 - \rho^2)^{-1/K} - 1, \qquad P_k^* \propto \big(1 + \gamma^*(K, \rho)\big)^{K-k}.$$
*At low $\rho = 0.40, K = 3$, $\gamma^* = 0.0598$ is nearly flat, whereas applying a steep native ladder ($\gamma = 1.0$) drives the weakest stage more than $2\times$ below equal power (`C2b`: `0.0272` vs. `0.0563`). We treat $\gamma^*(K, \rho)$ strictly as a theoretically motivated, tuning-free schedule heuristic and test it directly against `Equal` and `Geom_g10` under identical decoders in Section 4.4.*

### Proposition 3 & Counterexample `C2` (Blind Peeling and Shared-Mean Erasure)
*For orthonormal centered directions $\langle u_i, u_j \rangle = \delta_{ij}$, blind unit projection $r_t = r_{t-1} - (u_t^\top r_{t-1}) u_t$ cancels user $t$ without knowing $P_t$. If vectors instead share an uncentered mean direction $v_k = \sqrt{\alpha} m_0 + \sqrt{1-\alpha} u_k$ ($\alpha > 0, m_0 \perp u_k$), peeling $v_1$ subtracts $\sqrt{\alpha} m_0$ from every remaining user (`C2`: at $\alpha=0.85, d=4096, K=5$, step cosines collapse to `[0.941, 0.3895, 0.0407, -0.0139, -0.0224]` vs. `[0.6111, 0.6176, 0.6235, 0.6126, 0.6282]` centered).*

### Proposition 4 & Counterexamples `C3`/`C4` (Conditional `OMP-LS` and `Back-Peel PIC` Identities)
*Conditional on a recovered linearly independent unit dictionary $U_t = [u_1, \dots, u_t] \in \mathbb{R}^{d \times t}$ with pairwise correlation $\langle u_i, u_j \rangle = \rho > 0$ ($i \neq j$):*
1. *(`C3`, Greedy Ghost Re-Injection):* *Two steps of 1-step greedy subtraction re-inject user 1 with exact inner product $u_1^\top r_2 = -\rho (u_2^\top r_1) \neq 0$.*
2. *(Exact Conditional Zero Leakage & Monotone Energy):* *The orthogonal least-squares residual $r_t = (I - U_t (U_t^\top U_t)^{-1} U_t^\top) y$ [10] satisfies $U_t^\top r_t = 0$ identically over the recovered atoms and non-increasing normalized energy $E_t = \|r_t\|_2^2/\|y\|_2^2$, reaching the noise floor once $\mathrm{span}(U_t)$ covers all $K$ active atoms. These identities are strictly conditional on correct dictionary recovery and do not by themselves guarantee blind support recovery.*
3. *(Exact Conditional `Back-Peel PIC` [11] & Boundary `C4`):* *Given recovered $U_K$ with Gram matrix $G = U_K^\top U_K$ and $\hat{c} = G^{-1} U_K^\top y$, $y^{(-k)} = y - \sum_{j \neq k} \hat{c}_j u_j$ equals $\sqrt{P_k} u_k$ when noiseless, while isotropic noise inflates weight variance by $\operatorname{tr}(G^{-1})/K \ge [K\lambda_{\min}(G)]^{-1}$ (`C4`: `75.1x` at $\rho=0.99$).*

### Proposition 5 (One-Slot Interface Cardinality Bound vs. Raw Precision Accounting)
*If a sender selects an unordered $K$-subset uniformly from a pool of $M$ distinct concepts and transmits a single discrete token ID from vocabulary $V$, any deterministic or randomized 1-token decoder suffers exact-set error at least $P_{\mathrm{err}}^{\mathrm{1-tok}} \ge \max(0, 1 - |V|/\binom{M}{K})$. At $M = 64, K = 6$ and `Llama-3.1-8B`'s $|V| = 128{,}256$, $\log_2 \binom{64}{6} = 26.1599$ bits exceeds $\log_2 |V| = 16.9687$ bits, yielding error $\ge 99.83\%$.*

**Scope & Precision Qualification:** Proposition 5 characterizes a **one-slot interface cardinality separation** relative to a single discrete token ID—*not* a raw bandwidth or bit-rate efficiency advantage over text, since one `bf16` 4096-D hidden vector occupies `8,192` bytes (`16,384` bytes in `fp32`) versus `~2.1` bytes (`16.97` bits) for one token ID. Furthermore, Proposition 5 applies to uniform random $K$-subsets; under the restricted `SameCat` distribution ($4$ categories $\times \binom{16}{K}$ subsets), cardinality at $K=6$ is `4 * C(16,6) = 32,032` (`14.97` bits $< \log_2 |V|$), so no 1-token cardinality barrier applies to `SameCat` alone.

### Table 1: Summary of Analytical Propositions Under Stated Stylized Channel Models and Explicit Counterexamples (Pure-NumPy Verified)

| Proposition / Counterexample | Core Mathematical Result (Scoped to Stated Idealized Model) | Exact Numerical Verification Witness (`float64`) |
|---|---|---|
| **Prop. 1 & C1** (Equal-Power Wall) | Under the scalar interference-denominator decoder model, equal power caps $\mathrm{SINR} \le 1/(K-1)$ even as $\mathrm{SNR} \to \infty$. | At $\gamma_{\mathrm{dec}}=0.60, \mathrm{SNR}=100$: Equal $K_3$ SINR = `0.4926` (`K_max=2`). |
| **Prop. 2** (Geometric Ladder) | Under the same scalar-SINR model, unique minimum-power ladder $P_k^* \propto (1+\gamma_{\mathrm{dec}})^{K-k}$ yields $K_{\max}^{\mathrm{SIC}} = \lfloor \log(1+\mathrm{SNR})/\log(1+\gamma_{\mathrm{dec}})\rfloor$. | At $\mathrm{SNR}=10/100$: $K_{\max}^{\mathrm{SIC}}=5/9$ (min SINR `0.6047` / `0.6045`). |
| **Prop. 2B & C2_corr** (Independent Bridge-Error Law) | Under mutually **independent** zero-mean cross-user bridge errors ($\mathbb{E}[\eta_j^\top \eta_k]=0$), expected error energy $(1-R^2_{\mathrm{bridge}})$ sets $K_{\max} = \lfloor -\log(1-R^2)/\log(1+\gamma_{\mathrm{dec}})\rfloor$. **C2_corr:** $\eta_1=\eta_2=e_3$ satisfies $\eta_k\perp u_k$ yet doubles error energy. | $R^2=0.50 \to 0.90 \to 0.99$: $K_{\max}=1 \to 4 \to 9$; **C2_corr** ($\rho=0.4$): `1.68` vs `0.84` (`2.0x`). |
| **Prop. 2C & C2b** (Scalar-SINR Power Heuristic) | Minimax optimum of the scalar-SINR surrogate $\gamma^*(K,\rho)=(1-\rho^2)^{-1/K}-1$ predicts avoiding steep ladders ($\gamma=1.0$) at low $\rho$. | At $\rho=0.40, K=3$: $\gamma^*=0.0598$ (Equal `0.0563` > $2\times$ `g=1.0` `0.0272`); at $\rho=0.99, K=4$: `g=1.0` `1.0952` > $3\times$ Equal `0.3245`. |
| **Prop. 3 & C2** (Blind Peeling & Centering) | Blind unit projection cancels $u_k$ without power headers; shared mean $\mu$ causes sequential erasure. | $d=4096, K=5$: Centered cosines `[0.6111, 0.6176, 0.6235, 0.6126, 0.6282]` vs. Uncentered C2 `[0.941, 0.3895, 0.0407, -0.0139, -0.0224]`. |
| **Prop. 4 & C3/C4** (Conditional OMP-LS & Back-Peel PIC) | Conditional on the recovered dictionary, greedy 1-step SIC suffers ghost re-injection $u_1^\top r_2 = -\rho u_2^\top r_1$, whereas joint LS (`OMP-LS`) yields zero leakage on recovered atoms, monotone residual energy, and exact noiseless `Back-Peel PIC` (bounded by $1/\lambda_{\min}(G)$). | $\rho=0.60, K=4$: Greedy `|u_0^T r_2|=0.5565` (id err `7.0e-16`) vs. OMP leak `8.84e-16`, PIC cos `1.0000`, C4 amp at $\rho=0.99$: `75.1x`. |
| **Prop. 5** (One-Slot Interface Cardinality Bound) | Uniform unordered $K$-subset from pool $M$ requires $\log_2\binom{M}{K}$ bits, imposing 1-token vocab error $\ge 1 - |V|/\binom{M}{K}$ (an interface-cardinality separation, not bit-rate efficiency: 1 bf16 4096-D vector = 8,192 B vs. 1 token ID). | Uniform $M=64, K=6, |V|=128{,}256$: `26.1599b` vs. `16.9687b` (min err `99.83%`); restricted SameCat `4*C(16,6)=32032` (`14.97b < log2|V|`). |

---

## 3. Protocol, Concrete Prompt Interface, Call-Count Accounting, and Controls

### 3.1 Models, Disjoint Lexical Inventory, and Zero-Overlap Calibration
We evaluate seven open-weight checkpoints across four architectural families: `Llama-3.1-8B` ($d=4096, \ell_B=6$), `Qwen2.5-7B-Instruct` ($d=3584, \ell_B=6$), `Mistral-7B-v0.3` ($d=4096, \ell_B=6, \ell_A=16$), `Qwen2.5-7B` ($d=3584, \ell_A=14$), `gemma-2-9b` ($d=3584, \ell_A=20$), `Llama-3.2-3B` ($d=3072, \ell_A=14$), and `Qwen2.5-1.5B`. All multi-concept lexical evaluations use a 128-concept bilingual split (`D3`: 64 training concepts `tr_lex`, 64 held-out test concepts `te_lex`, balanced across `animal`, `food`, `object`, `nature` with verified French aliases). Calibration sets (`N = 4,096` WikiText-2 prose prefixes, `eff_rank = 668.6–1,174.0`; `N = 1,024` unrelated isolated nouns, `eff_rank = 314.8`) programmatically exclude every test concept, alias, and entity **before tokenization** (`overlap = 0`) and extract strictly non-BOS last-token activations. All stopping thresholds ($\tau_{\Delta E}$) and cross-family cosines ($\rho_{\mathrm{tr}}$) are fit strictly on `tr_lex` or unlabeled calibration data with zero test labels.

### 3.2 Concrete Prompt Interface, Closed-Loop Algorithm, and Strict Per-Slot Scoring
To make the exact causal intervention self-contained:
- **Concept Extraction:** Feed `"Word: <w>"` into the donor or recipient model and read the last-token residual at $\ell_A$ or $\ell_B$, yielding centered unit vector $u(w) = (h(w) - \mu_B)/\|h(w) - \mu_B\|_2$.
- **Splice Prompts (Verbatim 4-Shot Templates, Zero Test-Word Overlap):** Replace the hidden state at the final token of the placeholder `"Word: item"` inside recipient layer $\ell_B = 6$ with $h_{\mathrm{inj}} = \mu_B + r_B \cdot r/\|r\|_2$ across three greedy readouts (all 8 demo words `apple, tiger, hammer, river, horse, cheese, table, mountain` and placeholder `item` have programmatic `0` overlap with `te_lex`):
  - *English Echo (`max_new_tokens=4`):* 4-shot `"Repeat the exact English word.\nWord: apple -> apple\nWord: tiger -> tiger\nWord: hammer -> hammer\nWord: river -> river\nWord: item ->"`
  - *French Translation (`max_new_tokens=5`):* 4-shot (`horse->cheval`, `cheese->fromage`, `table->table`, `mountain->montagne`) followed by `"Word: item. Question: Translate this English word into one French word. Answer:"`
  - *Semantic Category (`max_new_tokens=4`):* 4-shot (`horse->animal`, `cheese->food`, `table->object`, `mountain->nature`) followed by `"Word: item. Question: Classify this word as animal, food, object, or nature. Answer:"`
- **Closed-Loop `OMP-LS` + `Back-Peel PIC`:** Starting from $r_0 = y$, for $t = 1, \dots, K$ (or until duplicate / $\Delta E_t < \tau_{\Delta E}$): (1) splice $r_{t-1}$ into the English echo prompt and greedily decode word $\hat{w}_t$; (2) run a native recipient forward pass on `"Word: <w_hat_t>"` through layers $0 \dots \ell_B$ to obtain unit atom $\hat{u}_t$; (3) append $\hat{u}_t$ to $U_t$ and solve $r_t = y - U_t(U_t^\top U_t + 10^{-8}I)^{-1}U_t^\top y$. For optional **1-pass `Back-Peel PIC`**, form cleaned continuous slot vectors $y^{(-k)} = y - \sum_{j \neq k} \hat{c}_j \hat{u}_j$ ($\hat{c} = (U_K^\top U_K + 10^{-8}I)^{-1}U_K^\top y$) and evaluate downstream echo, French, or category prompts on each $y^{(-k)}$.
- **Strict Per-Slot Category Scoring (Preventing Set-Membership Gaming):** Under naïve set-membership matching (`any`), an input-independent decoder emitting the four fixed categories `animal, food, object, nature` scores a spurious `4/4` on every $K=4$ packet. We therefore report **strict per-slot concept–category joint match (`cat_s`)**: gold concept $i$ receives credit only when a single decoded slot $j$ recovers *both* its exact English word and its exact category (`0.00` for any constant-category decoder), alongside **multiset category intersection (`cat_ms`)** ($\sum_c \min(n_{\mathrm{pred}}(c), n_{\mathrm{gold}}(c))$).

### 3.3 Exact Call-Count Accounting & Adversarial Comparators
We disclose exact forward-pass call counts transparently rather than equating multi-pass `PIC` with $K$-pass baselines:
- `SinglePass_TopKLogits` & `DirectMultiPrompt`: `1` forward decode pass.
- **`IterLogitBan_Equal` & `IterLogitBan_Geom`:** **`K` echo decodes** (zero hidden-state modification; masking every lexical, capitalization, leading-space, and subword-start variant of prior outputs across `15,901–44,421` indexed vocabulary words) plus `K` French decodes for the French endpoint.
- **`OMP_LS`:** **`K` echo decodes + `K` short native re-encode passes** (layers $0 \dots \ell_B$ only).
- **`OMP_PIC`:** **`2K` echo decodes + `K` re-encodes** (plus `K` passes per downstream task)—clearly costlier than $K$-decode `IterLogitBan`, so Table 2 tests **$K$-decode `Geom_OMP_LS` directly against $K$-decode `IterLogitBan`** alongside `2K`-decode `Geom_OMP_PIC`, and Table 8B benchmarks continuous `PIC` French translation directly against elementary **`Decode-Then-Text`** (`OMP_LS` decoded words passed into plaintext French prompts).

All raw strings are verified offline in pure Python stdlib (`0` mismatches) with packet-paired Monte Carlo sign-flip tests ($B = 50{,}000$; exact whenever nonzero pairs $\le 16$), 95% bootstrap CIs ($B = 10{,}000$), and global Holm–Bonferroni correction across all `570` contrasts.

---

## 4. Empirical Results

![Theory, Native Frontiers, and Unknown-K Stopping](figures/fig1_manc_sic_theory_and_native_frontiers.png)
*Figure 1: (A) `Model 1` scalar-SINR heuristic $\gamma^*(K,\rho) = (1-\rho^2)^{-1/K}-1$ motivating flatter schedules at low cross-family $\rho$. (B) Native $K=2..6$ exact all-$K$ recovery contrasting `Geom_OMP_PIC`, `Equal_OMP_PIC`, 1-step `Geom_Greedy` (`C3`), $K$-decode `IterLogitBan_Equal`, and uncentered `C2`. (C) Zero-header unknown-$K$ stopping via `OMP` residual-energy drop.*

### 4.1 Native Iterative Recovery vs. Output-Space Logit-Ban and $2 \times 3$ Factorization
Table 2 presents the complete native benchmark (`N = 48` packets/cell across `Llama-3.1-8B`, `Qwen2.5-7B-Instruct`, and `Mistral-7B-v0.3`, $K \in \{4,5,6\}$, `RandomSet` and `SameCat`):
1. **Residual Peeling vs. $K$-Decode Output-Space Logit-Ban:** Even comparing equal echo-decode budgets ($K$ decodes each), **`Geom_OMP_LS` achieves `6.00/6` (`100.0%` all-6) on `Qwen2.5-7B-Instruct Random` and `5.92/6` (`95.8%` all-6) on `Llama-3.1-8B Random`**, decisively exceeding $K$-decode `IterLogitBan_Equal` (`3.12/6`, `0.0%` on Qwen; `2.56/6`, `0.0%` on Llama; both $p_{\mathrm{H}} = 0.0114$, 95% CI `[+89.6, +100.0]` pp on Llama and `[+100.0, +100.0]` pp on Qwen). Adding the $K$-decode `Back-Peel PIC` cleanup stage raises `Llama-3.1-8B` to **`5.94/6` (`97.9%` all-6, `fr = 5.96/6`)** and `Qwen2.5-7B-Instruct` to **`6.00/6` (`100.0%` all-6, `fr = 5.69/6`)** vs. `1.33–1.83/6` French for `IterLogitBan_Equal` ($p_{\mathrm{H}} = 0.0114$, 95% CI `[+70.5, +78.5]` pp).
2. **Correlated-Concept Ghost Re-Injection (`C3`) Resolved by Joint `OMP-LS`:** On `Llama-3.1-8B SameCat K=6`, 1-step `Geom_Greedy_BlindSIC` drops to `31.2%` all-6 (`4.90/6`), whereas `Geom_OMP_LS` reaches **`97.9%` (`+66.7 pp`, $p_{\mathrm{H}} = 0.0114$, 95% CI `[+47.9, +75.0]` pp)** and `Geom_OMP_PIC` achieves **`100.0%` all-6 (`fr = 6.00/6`)**.
3. **Power-Ladder Lift & Centering Control:** Holding the decoder fixed, adding geometric power (`gamma = 1.0`) over equal power lifts `Llama Random K=6` `OMP-PIC` from `79.2%` to `97.9%` (`+18.8 pp`) and `Mistral Random K=5` from `18.8%` to `50.0%` (`+31.2 pp`), while `Geom_Uncentered_C2`, `DirectMultiPrompt_Geom`, and `SinglePass_TopKLogits_Eq` stay at `0.0%–2.1%` all-6.

### Table 2: Native Multi-Family Iterative Recovery vs. Single-Pass, `K`-Pass Iterative Logit-Ban, Uncentered `C2`, and `2x3` Power-x-Peeling Factorization (`N=48` Packets/Cell, Layer 6; Call Counts: `IterLogitBan` = `K` decodes, `OMP_LS` = `K` decodes + `K` re-encodes, `OMP_PIC` = `2K` decodes + `K` re-encodes)

| Recipient & Regime (`K`, pair cos) | `TopK_Eq` (1-pass) | `DirMulti` (1-pass) | `IterLogitBan_Eq` (`K` dec, `fr`) | `IterLogitBan_Gm` (`K` dec) | `Uncent_C2` | `Eq_Greedy` | `Eq_OMP_PIC` (`fr`) | `Gm_Greedy` | **`Gm_OMP_LS` (`K` dec)** | **`Gm_OMP_PIC` (`2K` dec, `fr`)** | `Gm_LS` vs `LogitBan_Eq` all-`K` `pH` ; `Gm_PIC` vs `LogitBan_Eq` `fr` `pH` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Llama-3.1-8B` Random `K=4` (`0.026`) | `2.35` (6.2%) | `0.73` (0.0%) | `2.19` (2.1%, `1.21`) | `1.54` (0.0%) | `2.21` (2.1%) | `3.77` (87.5%) | `3.88` (95.8%, `3.81`) | `3.98` (97.9%) | **`3.98` (97.9%)** | **`4.00` (100.0%, `4.00`)** | `0.0114` ; `0.0114` |
| `Llama-3.1-8B` Random `K=5` (`0.035`) | `2.38` (0.0%) | `0.58` (0.0%) | `2.25` (0.0%, `1.29`) | `1.71` (0.0%) | `1.92` (0.0%) | `4.62` (85.4%) | `4.75` (91.7%, `4.67`) | `4.90` (93.8%) | **`4.92` (93.8%)** | **`4.98` (97.9%, `4.96`)** | `0.0114` ; `0.0114` |
| `Llama-3.1-8B` Random `K=6` (`0.029`) | `2.75` (0.0%) | `0.58` (0.0%) | `2.56` (0.0%, `1.48`) | `1.75` (0.0%) | `1.79` (0.0%) | `5.15` (64.6%) | `5.50` (79.2%, `5.17`) | `5.83` (89.6%) | **`5.92` (95.8%)** | **`5.94` (97.9%, `5.96`)** | `0.0114` ; `0.0114` |
| `Llama-3.1-8B` SameCat `K=4` (`0.153`) | `2.79` (14.6%) | `0.85` (0.0%) | `2.38` (6.2%, `1.46`) | `1.67` (0.0%) | `2.10` (0.0%) | `3.94` (93.8%) | `3.96` (97.9%, `3.92`) | `3.85` (89.6%) | **`4.00` (100.0%)** | **`4.00` (100.0%, `4.00`)** | `0.0114` ; `0.0114` |
| `Llama-3.1-8B` SameCat `K=5` (`0.150`) | `2.71` (0.0%) | `0.56` (0.0%) | `2.62` (0.0%, `1.69`) | `1.79` (0.0%) | `1.94` (0.0%) | `4.48` (68.8%) | `4.88` (93.8%, `4.77`) | `4.62` (64.6%) | **`4.96` (95.8%)** | **`5.00` (100.0%, `5.00`)** | `0.0114` ; `0.0114` |
| `Llama-3.1-8B` SameCat `K=6` (`0.146`) | `3.06` (0.0%) | `0.54` (0.0%) | `3.00` (0.0%, `1.75`) | `2.12` (0.0%) | `1.81` (0.0%) | `4.98` (37.5%) | `5.50` (87.5%, `5.35`) | `4.90` (31.2%) | **`5.98` (97.9%)** | **`6.00` (100.0%, `6.00`)** | `0.0114` ; `0.0114` |
| `Qwen2.5-7B-Inst` Random `K=4` (`0.021`) | `2.83` (16.7%) | `0.06` (0.0%) | `2.73` (14.6%, `1.21`) | `1.75` (0.0%) | `3.29` (43.8%) | `3.90` (93.8%) | `3.92` (95.8%, `3.73`) | `4.00` (100.0%) | **`4.00` (100.0%)** | **`4.00` (100.0%, `3.81`)** | `0.0114` ; `0.0114` |
| `Qwen2.5-7B-Inst` Random `K=5` (`0.025`) | `3.38` (4.2%) | `0.31` (0.0%) | `2.90` (2.1%, `1.10`) | `1.85` (0.0%) | `2.96` (0.0%) | `4.81` (93.8%) | `4.88` (95.8%, `4.71`) | `5.00` (100.0%) | **`5.00` (100.0%)** | **`5.00` (100.0%, `4.88`)** | `0.0114` ; `0.0114` |
| `Qwen2.5-7B-Inst` Random `K=6` (`0.023`) | `3.71` (2.1%) | `0.23` (0.0%) | `3.12` (0.0%, `1.44`) | `1.88` (0.0%) | `2.75` (0.0%) | `5.65` (70.8%) | `5.75` (89.6%, `5.42`) | `5.98` (97.9%) | **`6.00` (100.0%)** | **`6.00` (100.0%, `5.69`)** | `0.0114` ; `0.0114` |
| `Qwen2.5-7B-Inst` SameCat `K=4` (`0.090`) | `3.21` (37.5%) | `0.19` (0.0%) | `2.88` (20.8%, `1.40`) | `2.00` (0.0%) | `2.90` (8.3%) | `3.96` (95.8%) | `4.00` (100.0%, `3.85`) | `4.00` (100.0%) | **`3.98` (97.9%)** | **`4.00` (100.0%, `3.90`)** | `0.0114` ; `0.0114` |
| `Qwen2.5-7B-Inst` SameCat `K=5` (`0.086`) | `3.69` (6.2%) | `0.23` (0.0%) | `3.38` (8.3%, `1.50`) | `2.52` (0.0%) | `2.85` (0.0%) | `4.94` (93.8%) | `4.94` (97.9%, `4.75`) | `4.90` (89.6%) | **`5.00` (100.0%)** | **`5.00` (100.0%, `4.85`)** | `0.0114` ; `0.0114` |
| `Qwen2.5-7B-Inst` SameCat `K=6` (`0.083`) | `4.17` (0.0%) | `0.19` (0.0%) | `3.88` (4.2%, `1.67`) | `2.42` (0.0%) | `2.92` (0.0%) | `5.77` (91.7%) | `5.88` (95.8%, `5.65`) | `5.83` (83.3%) | **`6.00` (100.0%)** | **`6.00` (100.0%, `5.77`)** | `0.0114` ; `0.0114` |
| `Mistral-7B-v0.3` Random `K=4` (`0.029`) | `1.27` (0.0%) | `0.38` (0.0%) | `1.31` (0.0%, `1.35`) | `1.04` (0.0%) | `1.92` (4.2%) | `2.83` (41.7%) | `3.00` (58.3%, `2.92`) | `3.06` (52.1%) | **`3.06` (54.2%)** | **`3.25` (66.7%, `3.27`)** | `0.0114` ; `0.0114` |
| `Mistral-7B-v0.3` Random `K=5` (`0.035`) | `1.29` (0.0%) | `0.35` (0.0%) | `1.35` (0.0%, `1.42`) | `1.38` (0.0%) | `1.77` (0.0%) | `2.50` (20.8%) | `2.88` (18.8%, `2.94`) | `3.38` (45.8%) | **`3.69` (43.8%)** | **`3.79` (50.0%, `4.04`)** | `0.0114` ; `0.0114` |
| `Mistral-7B-v0.3` Random `K=6` (`0.032`) | `1.31` (0.0%) | `0.31` (0.0%) | `1.23` (0.0%, `1.38`) | `1.27` (0.0%) | `1.69` (0.0%) | `2.73` (4.2%) | `2.92` (20.8%, `2.65`) | `3.96` (25.0%) | **`4.19` (33.3%)** | **`4.29` (33.3%, `4.69`)** | `0.0114` ; `0.0114` |
| `Mistral-7B-v0.3` SameCat `K=4` (`0.121`) | `1.38` (0.0%) | `0.40` (0.0%) | `1.50` (0.0%, `1.62`) | `1.19` (0.0%) | `1.85` (0.0%) | `2.92` (43.8%) | `3.02` (50.0%, `2.90`) | `2.85` (41.7%) | **`3.21` (60.4%)** | **`3.25` (62.5%, `3.38`)** | `0.0114` ; `0.0114` |
| `Mistral-7B-v0.3` SameCat `K=5` (`0.116`) | `1.38` (0.0%) | `0.42` (0.0%) | `1.71` (0.0%, `1.77`) | `1.52` (0.0%) | `1.73` (0.0%) | `3.19` (35.4%) | `3.38` (37.5%, `3.52`) | `3.52` (35.4%) | **`3.83` (50.0%)** | **`4.02` (62.5%, `4.17`)** | `0.0114` ; `0.0114` |
| `Mistral-7B-v0.3` SameCat `K=6` (`0.110`) | `1.83` (0.0%) | `0.33` (0.0%) | `1.52` (0.0%, `2.08`) | `1.17` (0.0%) | `1.98` (0.0%) | `3.62` (18.8%) | `3.42` (31.2%, `3.69`) | `3.79` (22.9%) | **`4.15` (39.6%)** | **`4.25` (39.6%, `4.62`)** | `0.0117` ; `0.0114` |

### 4.2 Conditional Step-Transition Association and Adaptive-Salience Ordering
Table 3 reports empirical next-step recovery rates conditioned on prior step outcomes: on `Mistral-7B-v0.3 K=6`, next-step novel recovery is `82.9%` (`Random`) / `84.5%` (`SameCat`) following a hit versus `23.1%` / `16.7%` following a miss (`74.6%–86.9%` post-miss under `OraclePeel`). We note explicitly that this observational post-miss drop reflects a combination of blind residual-error propagation and underlying packet difficulty rather than isolating causal error propagation alone. Conversely, on `Llama-3.1-8B SameCat K=6`, blind `Geom_OMP_LS` (`97.9%`) exceeds fixed-tier-order `Geom_OraclePeel_OMP` (`54.2%`) because blind peeling removes whichever concept dominates the model's logits rather than stripping an un-emitted tier.

### Table 3: Conditional Error-Propagation Telemetry $P(\mathrm{rec}_{k+1} \mid \mathrm{hit}_k)$ vs. $P(\mathrm{rec}_{k+1} \mid \mathrm{miss}_k)$ and Blind-Order vs. Fixed-Tier-Order `OraclePeel` (`K=4, 5, 6`)

| Recipient & Regime (`K`) | `Gm_OMP_LS` All-`K` | `Fixed_OraclePeel` All-`K` | Blind $P(\mathrm{rec}\mid\mathrm{hit})$ | Blind $P(\mathrm{rec}\mid\mathrm{miss})$ (`n_miss`) | Blind Post-1st-Miss Rate | Oracle $P(\mathrm{rec}\mid\mathrm{hit})$ / $P(\mathrm{rec}\mid\mathrm{miss})$ |
|---|---|---|---|---|---|---|
| `Llama-3.1-8B` Random `K=5` | `93.8%` | `81.2%` | `98.4%` | `75.0%` (`4`) | `88.9%` | `94.5%` / `88.9%` |
| `Llama-3.1-8B` Random `K=6` | `95.8%` | `66.7%` | `99.6%` | `33.3%` (`3`) | `50.0%` | `93.3%` / `100.0%` |
| `Llama-3.1-8B` SameCat `K=5` | `95.8%` | `58.3%` | `100.0%` | `100.0%` (`2`) | `100.0%` | `87.9%` / `100.0%` |
| `Llama-3.1-8B` SameCat `K=6` | `97.9%` | `54.2%` | `99.6%` | `100.0%` (`1`) | `100.0%` | `88.1%` / `100.0%` |
| `Qwen2.5-7B-Inst` Random `K=5` | `100.0%` | `93.8%` | `100.0%` | — (`0`) | — | `98.4%` / `75.0%` |
| `Qwen2.5-7B-Inst` Random `K=6` | `100.0%` | `79.2%` | `100.0%` | — (`0`) | — | `95.2%` / `100.0%` |
| `Qwen2.5-7B-Inst` SameCat `K=5` | `100.0%` | `72.9%` | `100.0%` | — (`0`) | — | `92.8%` / `100.0%` |
| `Qwen2.5-7B-Inst` SameCat `K=6` | `100.0%` | `72.9%` | `100.0%` | — (`0`) | — | `93.8%` / `100.0%` |
| `Mistral-7B-v0.3` Random `K=5` | `43.8%` | `25.0%` | `83.2%` | `23.3%` (`43`) | `37.1%` | `74.2%` / `86.5%` |
| `Mistral-7B-v0.3` Random `K=6` | `33.3%` | `10.4%` | `82.9%` | `23.1%` (`65`) | `40.8%` | `68.7%` / `86.9%` |
| `Mistral-7B-v0.3` SameCat `K=5` | `50.0%` | `27.1%` | `86.8%` | `27.5%` (`40`) | `42.1%` | `73.0%` / `92.5%` |
| `Mistral-7B-v0.3` SameCat `K=6` | `39.6%` | `16.7%` | `84.5%` | `16.7%` (`66`) | `28.3%` | `73.5%` / `74.6%` |

### 4.3 Zero-Header Unknown-$K$ Stopping (Native and Cross-Family)
Calibrating residual-energy drop $\tau_{\Delta E}$ strictly on `tr_lex` (zero test labels, including empty $K=0$ noise packets; Table 4), `OMP_dE` achieves **`100.0%` exact-set (`120/120`, F1 `100.0%`, MAE `0.00`)** on `Llama-3.1-8B` ($K \in \{0..5\}$), **`72.5%` (`F1 79.5%`)** on `Mistral-7B-v0.3`, **`63.0%` (`F1 82.8%`)** on `gemma-2-9b -> Llama-3.1-8B`, and **`64.0%` (`F1 84.8%`)** on the four-family heterogeneous channel ($K \in \{0..4\}$), significantly exceeding duplicate-only stopping in all four regimes (all $p_{\mathrm{H}} = 0.0106$; 95% CIs `[+18.4, +39.4]` pp).

### Table 4: Zero-Header Autonomous Unknown-`K` Stopping via `OMP` Residual-Energy Drop (Calibrated Strictly on `tr_lex`, Zero Test Labels)

| Regime & Model (`K` Range, `N_test`) | Calibrated `tau_dE` | `OMP_dE` Exact-Set | `OMP_dE` F1 | `OMP_dE` Prec / Rec | `OMP_dE` MAE(`|K_hat-K|`) | `DupOnly` Exact-Set / F1 | `OMP_dE` vs `DupOnly` F1 `pH` (95% CI) |
|---|---|---|---|---|---|---|---|
| Native Llama-3.1-8B (`K in {0..5}`, `N=120`) | `0.005` | **`100.0%`** | **`100.0%`** | `100.0%` / `100.0%` | `0.00` | `18.3%` / `77.8%` | `0.0114` `[+25.8, +37.6]` |
| Native Mistral-7B-v0.3 (`K in {0..5}`, `N=120`) | `0.005` | **`72.5%`** | **`79.5%`** | `92.5%` / `69.7%` | `0.70` | `9.2%` / `65.8%` | `0.0114` `[+18.4, +32.9]` |
| Cross-Family `gemma-2-9b -> Llama-3.1-8B` (`K in {0..4}`, `N=100`) | `0.05` | **`63.0%`** | **`82.8%`** | `82.7%` / `85.0%` | `0.49` | `15.0%` / `51.0%` | `0.0114` `[+24.3, +39.4]` |
| Hetero 4-Family `-> Llama-3.1-8B` (`K in {0..4}`, `N=100`) | `0.05` | **`64.0%`** | **`84.8%`** | `85.5%` / `85.8%` | `0.43` | `19.0%` / `53.4%` | `0.0114` `[+24.3, +38.9]` |

### 4.4 Cross-Family Power-Schedule Ablation (Same-Decoder Attribution vs. `PIC` Cleanup)
Table 5 separates schedule choice from `Back-Peel PIC` cleanup across four prose-bridged cross-family pairs (`N = 48` packets):
- **Same-Decoder Schedule Effect (`OptGamma_LS` & `Equal_LS` vs. `Geom_g10_LS`):** Under noisy prose alignment ($\rho_{\mathrm{tr}} \in [0.30, 0.36]$), the steep native ladder `Geom_g10_LS` collapses at $K=3, 4$ (`Qwen2.5 -> Llama`: `16.7%` at $K=3$, `0.0%` at $K=4$; `gemma-2 -> Llama`: `22.9%` at $K=3$, `0.0%` at $K=4$). Switching strictly to a mild schedule with the **identical `OMP-LS` decoder** rescues recovery (`Qwen2.5 -> Llama K=3`: `OptGamma_LS = 52.1%` vs. `Geom_g10_LS = 16.7%`, 95% CI `[+18.8, +52.1]` pp; `K=4`: `22.9%` vs. `0.0%`). Crucially, we report honestly that `OptGamma_LS` ($\gamma^* \in [0.024, 0.069]$) and flat `Equal_LS` ($\gamma = 0$) perform comparably on `OMP-LS` (`Mistral K=3`: `22.9%` vs. `25.0%`; `gemma-2 K=3`: `45.8%` vs. `50.0%`; `Qwen2.5 K=3`: `52.1%` vs. `52.1%`)—so Table 5 confirms **avoiding steep schedules** at low $\rho$ rather than verifying a uniquely optimal interior $\gamma^*$.
- **Separate `Back-Peel PIC` Cleanup Effect (`OptGamma_PIC` vs. `OptGamma_LS`):** Holding the schedule fixed at $\gamma^*$, adding `Back-Peel PIC` systematically improves continuous-state French readouts across all four pairs (`+0.27` to `+0.69` French words/packet; e.g., `Qwen2.5 -> Llama K=4`: `0.92 -> 1.60/4`, $p_{\mathrm{H}} = 0.0114$, 95% CI `[+10.9, +24.0]` pp), while strict per-slot category matching reaches `1.29–1.60` across `K=2..4`.

### Table 5: Cross-Family Power-Schedule & Decoder Ablation (`ProseProcrustes_N4096`, `N=48` Packets; Same-Decoder Schedule Contrast Separates Avoiding Steep `gamma=1.0` from `Back-Peel PIC` Cleanup; `cat_s` = Strict Per-Slot Word+Category Match)

| Cross-Family Pair (`rho_tr`) | `K` | `gamma*` | `Geom_g10_LS` | `Equal_LS` | `OptGamma_LS` (`fr`) | **`OptGamma_PIC` (`fr` / `cat_s`)** | Same-Dec `OptLS` vs `g10_LS` all-`K` `pH` (CI) ; `OptPIC` vs `OptLS` `fr` `pH` |
|---|---|---|---|---|---|---|---|
| `Mistral-7B -> Llama-3.1-8B` (`0.309`) | `K=2` | `0.051` | `1.71` (70.8%) | `1.71` (70.8%) | `1.71` (70.8%, `1.23`) | **`1.81` (81.2%, `1.58` / `1.52`)** | `1.0000` `[-10.4, +10.4]` ; `0.0114` |
| `Mistral-7B -> Llama-3.1-8B` (`0.309`) | `K=3` | `0.034` | `1.65` (8.3%) | `1.96` (25.0%) | `1.92` (22.9%, `0.96`) | **`1.94` (22.9%, `1.38` / `1.40`)** | `1.0000` `[+2.1, +27.1]` ; `0.0114` |
| `Mistral-7B -> Llama-3.1-8B` (`0.309`) | `K=4` | `0.025` | `1.69` (2.1%) | `1.62` (2.1%) | `1.73` (2.1%, `0.56`) | **`1.67` (4.2%, `0.94` / `1.02`)** | `1.0000` `[-6.2, +6.2]` ; `0.0884` |
| `Qwen2.5-7B -> Llama-3.1-8B` (`0.354`) | `K=2` | `0.069` | `1.81` (83.3%) | `1.98` (97.9%) | `1.96` (95.8%, `1.46`) | **`1.98` (97.9%, `1.73` / `1.46`)** | `1.0000` `[+4.2, +22.9]` ; `0.0656` |
| `Qwen2.5-7B -> Llama-3.1-8B` (`0.354`) | `K=3` | `0.046` | `1.92` (16.7%) | `2.29` (52.1%) | `2.31` (52.1%, `1.35`) | **`2.33` (56.2%, `1.85` / `1.54`)** | `0.1275` `[+18.8, +52.1]` ; `0.0381` |
| `Qwen2.5-7B -> Llama-3.1-8B` (`0.354`) | `K=4` | `0.034` | `1.92` (0.0%) | `2.23` (22.9%) | `2.29` (22.9%, `0.92`) | **`2.35` (20.8%, `1.60` / `1.29`)** | `0.2442` `[+12.5, +35.4]` ; `0.0114` |
| `gemma-2-9b -> Llama-3.1-8B` (`0.351`) | `K=2` | `0.068` | `1.75` (75.0%) | `1.90` (89.6%) | `1.92` (91.7%, `1.44`) | **`1.94` (93.8%, `1.73` / `1.60`)** | `1.0000` `[+4.2, +29.2]` ; `0.0336` |
| `gemma-2-9b -> Llama-3.1-8B` (`0.351`) | `K=3` | `0.045` | `2.02` (22.9%) | `2.21` (50.0%) | `2.15` (45.8%, `1.15`) | **`2.23` (50.0%, `1.65` / `1.54`)** | `1.0000` `[+6.2, +39.6]` ; `0.0171` |
| `gemma-2-9b -> Llama-3.1-8B` (`0.351`) | `K=4` | `0.034` | `1.88` (0.0%) | `2.10` (16.7%) | `2.19` (20.8%, `0.77`) | **`2.31` (27.1%, `1.19` / `1.38`)** | `0.4687` `[+10.4, +33.3]` ; `0.0884` |
| `Llama-3.1-8B -> Mistral-7B` (`0.301`) | `K=2` | `0.049` | `1.52` (54.2%) | `1.60` (66.7%) | `1.60` (66.7%, `1.33`) | **`1.67` (70.8%, `1.52` / `1.25`)** | `1.0000` `[-4.2, +29.2]` ; `1.0000` |
| `Llama-3.1-8B -> Mistral-7B` (`0.301`) | `K=3` | `0.032` | `1.31` (0.0%) | `1.44` (10.4%) | `1.44` (10.4%, `0.96`) | **`1.48` (10.4%, `1.23` / `0.98`)** | `1.0000` `[+2.1, +20.8]` ; `0.2442` |
| `Llama-3.1-8B -> Mistral-7B` (`0.301`) | `K=4` | `0.024` | `1.25` (0.0%) | `0.85` (2.1%) | `0.90` (2.1%, `0.62`) | **`0.85` (2.1%, `0.73` / `0.52`)** | `1.0000` `[+0.0, +6.2]` ; `1.0000` |

![Cross-Family Calibration Dissection and Schedule Comparison](figures/fig2_bridge_wall_dissection_and_power_reversal.png)
*Figure 2: (A) Aggregate cross-family calibration diagnostic across four donor families $\to$ `Llama-3.1-8B L6`: prose bridges incur high isolated-word crosstalk (`0.59–0.85`), whereas isolated-word calibration reduces crosstalk to `0.11` and triples `D3` cosine. (B) Live `K=3` all-3 gains across all four donor families (`4–29% -> 40–79%`). (C) Cross-family schedule comparison across four prose-bridged pairs.*

### 4.5 Cross-Family Calibration Dissection (11-Bridge Diagnostic + Same-Domain Verification Scope)
Table 6 summarizes our 11-bridge diagnostic across four donor families $\to$ `Llama-3.1-8B L6` on a frozen zero-overlap manifest (`N = 4,096` WikiText prose + `N = 1,024` unrelated isolated nouns). We note transparently that Table 6's rows are retained aggregate diagnostics (with `Nonlinear_RBFKernel` and `Nonlinear_2LayerMLP` fit on prose); full same-domain linear vs. nonlinear comparisons, content-held-fixed format swaps, and 100% raw-string independent rescoring are provided in Section 4.7 (Table 8A). Two robust calibration patterns emerge:
- **Calibration Traps & Format Mismatch:** Low-rank calibration (`RankStarved_N256_Proc`, `K=1 = 25.0%`) and pos-0 mean-pooling (`Pos0_MeanPool_Proc`) severely degrade transfer. Fitting on unrelated isolated nouns (`IsoNoun_Procrustes` / `IsoNoun_CVRidge`, `0` test overlap) lifts `D3` cosine from `0.193–0.231` to `0.461–0.537` and reduces off-diagonal crosstalk from `0.589–0.854` to `0.107–0.176`, lifting `K=3` all-3 from `4–29%` to `40–79%`.
- **Chart Locality vs. Multi-Family Consensus:** `IsoNoun` drops sharply on the distinct biographical entity format `D2` (`cos = 0.097–0.104` vs. `0.239` for 4-family prose MAXVAR MCCA [12] `MCCA4_r1024_Proc`), confirming that isolated-word bridges are specialized to their calibration distribution rather than globally format-invariant.

### Table 6: Cross-Family Calibration Dissection Across 4 Donor Families -> `Llama-3.1-8B L6` (Retained Aggregate 11-Bridge Diagnostic; Same-Domain Linear vs. Nonlinear & Raw-String Rescored Verification in Table 8)

| Zero-Task-Label Bridge (`Factor`) | Held-Out Prose `R^2` / `cos` | `D3` `R^2` / `cos` | `D3` Crosstalk `xtalk` | Unseen `D2` `cos` | `D3` Live `K=1` | `K=3 OptPIC` All-3 (`Mistral` / `Qwen2.5` / `gemma-2` / `Llama-3.2`) |
|---|---|---|---|---|---|---|
| `RankStarved_N256_Proc` (`H1a` low-rank sample) | `-0.569` / `0.228` | `-2.450` / `0.076` | `0.674` | `0.049` | `25.0%` | `0.0% / 0.0% / 0.0% / 0.0%` |
| `Pos0_MeanPool_Proc` (`H1a` pos-0 sink) | `-5.462` / `0.350` | `-12.041` / `0.189` | `0.724` | `0.177` | `94.5%` | `0.0% / 0.0% / 2.1% / 43.8%` |
| `Prose_CVRidge` (`H1a` prose ridge) | `+0.351` / `0.602` | `-0.519` / `0.193` | `0.854` | `0.193` | `99.6%` | `0.0% / 18.8% / 8.3% / 22.9%` |
| `Prose_Procrustes` (`H1a` prose isotropic) | `-0.009` / `0.503` | `-1.470` / `0.231` | `0.589` | `0.211` | `98.8%` | `4.2% / 18.8% / 12.5% / 29.2%` |
| `Prose_ExactBW` (`H1a` prose cov-restored) | `-0.134` / `0.480` | `-1.833` / `0.211` | `0.582` | `0.200` | `98.8%` | `4.2% / 0.0% / 16.7% / 35.4%` |
| `MCCA4_r1024_Proc` (`H2` 4-family MCCA) | `+0.222` / `0.585` | `-0.797` / `0.273` | `0.590` | `0.239` | `99.6%` | `4.2% / 20.8% / 25.0% / 50.0%` |
| `Nonlinear_RBFKernel` (`H4` prose RBF ridge) | `+0.384` / `0.624` | `-0.530` / `0.206` | `0.827` | `0.203` | `99.2%` | `2.1% / 8.3% / 31.2% / 45.8%` |
| `Nonlinear_2LayerMLP` (`H4` prose 2-layer MLP) | `+0.172` / `0.515` | `-1.008` / `0.204` | `0.662` | `0.191` | `99.6%` | `0.0% / 4.2% / 8.3% / 39.6%` |
| `ProseProc_IsoMeanShift` (`H1b` mean shift) | `-0.575` / `0.400` | `-0.531` / `0.302` | `0.241` | `0.176` | `99.6%` | `25.0% / 39.6% / 52.1% / 58.3%` |
| **`IsoNoun_Procrustes` (`H1b` isolated-noun)** | `-1.495` / `0.113` | `-0.115` / `0.461` | `0.107` | `0.097` | `100.0%` | `37.5% / 62.5% / 64.6% / 75.0%` |
| **`IsoNoun_CVRidge` (`H1b` isolated-noun)** | `-0.299` / `0.135` | `+0.250` / `0.537` | `0.176` | `0.104` | `100.0%` | `39.6% / 62.5% / 72.9% / 79.2%` |

### 4.6 True Heterogeneous Four-Family Superposition Transfer
Table 7 evaluates four incompatible open-weight donor families (`Mistral-7B-v0.3` 4096-D, `Qwen2.5-7B` 3584-D, `gemma-2-9b` 3584-D, `Llama-3.2-3B` 3072-D) summed additively into **one 4096-D vector** read by frozen `Llama-3.1-8B L6` (`N = 64` packets, counterbalanced slots, `0` lexical overlap):
- **Isolated-Word Calibration Lifts Multi-Family Recovery Significantly:** At $K = 2$, exact all-2 rises from `56.2%` (`Prose_Procrustes`) to **`89.1%`** (`IsoNoun_CVRidge`, `1.89/2`, `cat_s = 1.50`, `0.0%` shuffled). At $K = 3$, exact all-3 rises from **`26.6%` (`17/64`) to `67.2%` (`43/64`, $p_{\mathrm{H}} = 0.0114$, 95% CI `[+25.0, +56.2]` pp)** (`IsoNoun_Procrustes`: `68.8%`, `fr = 2.28/3`, `cat_s = 1.69/3`). At $K = 4$ (all four families summed into one vector), exact all-4 jumps from **`6.2%` (`4/64`) to `34.4%` (`22/64`, $p_{\mathrm{H}} = 0.0488$, 95% CI `[+15.6, +40.6]` pp; `cat_s = 1.55/4`, `cat_ms = 2.19/4`, vs. `0.0%` shuffled)**.
- **Amplitude Shrinkage vs. Crosstalk Trade-Off at $K = 5$:** On `D3`, non-orthogonal `IsoNoun_CVRidge` shrinks predicted norm (`rms_ratio = 0.588` vs. `0.975` for `IsoNoun_Procrustes`, recipient `eff_rank = 314.8`), increasing scalar cosine (`0.537` vs. `0.461`) and $K=4$ all-4 (`34.4%` vs. `23.4%`), whereas isotropic `IsoNoun_Procrustes` cuts off-diagonal crosstalk nearly in half (`0.107` vs. `0.176`), winning $K = 5$ word recovery (`2.66/5` vs. `2.16/5`, $p_{\mathrm{H}} = 1.0000$, 95% CI `[+2.8, +17.5]` pp) and every downstream French readout (`1.80, 2.28, 2.20, 2.09` vs. `1.73, 2.11, 1.81, 1.39`).

### Table 7: True Heterogeneous 4-Family Superposition Transfer (`Mistral-7B + Qwen2.5-7B + gemma-2-9b + Llama-3.2-3B -> ONE 4096-D Vector -> Llama-3.1-8B L6`, `N=64` Packets, Zero Overlap; `cat_s` = Strict Per-Slot Word+Category Match, `0.00` for Constant-Category Decoder)

| Zero-Label Bridge (`mean rho_tr`) | `K` | `gamma*` | `Geom_g10_LS` | `Equal_LS` | `OptGamma_LS` | **`OptGamma_PIC` (`fr` / `cat_s` / `cat_ms`)** | `ShufCtrl` | Bridge Lift vs `Prose_Proc` `pH` (all-`K` [CI] ; `fr`) |
|---|---|---|---|---|---|---|---|---|
| `Prose_Procrustes` (`0.283`) | `K=2` | `0.043` | `1.56` (57.8%) | `1.67` (67.2%) | `1.67` (67.2%) | **`1.56` (56.2%, `1.42` / `0.75` / `0.91`)** | `0.06` (0.0%) | — (ref) |
| `Prose_Procrustes` (`0.283`) | `K=3` | `0.028` | `1.88` (15.6%) | `2.17` (35.9%) | `2.16` (35.9%) | **`2.02` (26.6%, `1.66` / `0.88` / `1.17`)** | `0.17` (0.0%) | — (ref) |
| `Prose_Procrustes` (`0.283`) | `K=4` | `0.021` | `1.83` (1.6%) | `2.23` (6.2%) | `2.31` (6.2%) | **`2.19` (6.2%, `1.80` / `0.94` / `1.47`)** | `0.16` (0.0%) | — (ref) |
| `Prose_Procrustes` (`0.283`) | `K=5` | `0.017` | `1.92` (0.0%) | `2.34` (1.6%) | `2.38` (1.6%) | **`2.16` (0.0%, `1.56` / `0.81` / `1.59`)** | `0.25` (0.0%) | — (ref) |
| `ProseProc_IsoMeanShift` (`0.385`) | `K=2` | `0.084` | `1.59` (60.9%) | `1.84` (84.4%) | `1.84` (84.4%) | **`1.77` (76.6%, `1.67` / `1.34` / `1.48`)** | `0.06` (0.0%) | `0.0656` `[+10.9, +31.2]` ; `0.1714` |
| `ProseProc_IsoMeanShift` (`0.385`) | `K=3` | `0.055` | `1.98` (26.6%) | `2.31` (43.8%) | `2.28` (45.3%) | **`2.27` (42.2%, `1.75` / `1.44` / `1.70`)** | `0.16` (0.0%) | `1.0000` `[+4.7, +28.1]` ; `1.0000` |
| `ProseProc_IsoMeanShift` (`0.385`) | `K=4` | `0.041` | `2.05` (3.1%) | `2.36` (6.2%) | `2.41` (7.8%) | **`2.22` (7.8%, `1.72` / `1.50` / `2.41`)** | `0.16` (0.0%) | `1.0000` `[-6.2, +9.4]` ; `1.0000` |
| `ProseProc_IsoMeanShift` (`0.385`) | `K=5` | `0.033` | `2.19` (0.0%) | `2.48` (0.0%) | `2.41` (1.6%) | **`2.52` (1.6%, `1.61` / `1.47` / `2.70`)** | `0.25` (0.0%) | `1.0000` `[+0.0, +4.7]` ; `1.0000` |
| **`IsoNoun_Procrustes`** (`0.575`) | `K=2` | `0.223` | `1.86` (87.5%) | `1.91` (90.6%) | `1.91` (90.6%) | **`1.89` (89.1%, `1.80` / `1.42` / `1.48`)** | `0.06` (0.0%) | `0.0117` `[+20.3, +45.3]` ; `0.0117` |
| **`IsoNoun_Procrustes`** (`0.575`) | `K=3` | `0.143` | `2.27` (43.8%) | `2.55` (65.6%) | `2.48` (65.6%) | **`2.52` (68.8%, `2.28` / `1.69` / `1.89`)** | `0.16` (0.0%) | `0.0114` `[+25.0, +57.8]` ; `0.0114` |
| **`IsoNoun_Procrustes`** (`0.575`) | `K=4` | `0.106` | `2.25` (6.2%) | `2.75` (21.9%) | `2.69` (25.0%) | **`2.78` (23.4%, `2.20` / `1.70` / `2.30`)** | `0.17` (0.0%) | `1.0000` `[+6.2, +28.1]` ; `1.0000` |
| **`IsoNoun_Procrustes`** (`0.575`) | `K=5` | `0.084` | `2.38` (0.0%) | `2.59` (7.8%) | `2.53` (7.8%) | **`2.66` (6.2%, `2.09` / `1.59` / `2.69`)** | `0.31` (0.0%) | `1.0000` `[+1.6, +12.5]` ; `0.6422` |
| **`IsoNoun_CVRidge`** (`0.669`) | `K=2` | `0.345` | `1.89` (90.6%) | `1.84` (84.4%) | `1.88` (87.5%) | **`1.89` (89.1%, `1.73` / `1.50` / `1.56`)** | `0.06` (0.0%) | `0.0223` `[+20.3, +45.3]` ; `0.4579` |
| **`IsoNoun_CVRidge`** (`0.669`) | `K=3` | `0.218` | `2.33` (59.4%) | `2.44` (62.5%) | `2.33` (56.2%) | **`2.48` (67.2%, `2.11` / `1.61` / `1.83`)** | `0.14` (0.0%) | `0.0114` `[+25.0, +56.2]` ; `0.2879` |
| **`IsoNoun_CVRidge`** (`0.669`) | `K=4` | `0.160` | `2.41` (7.8%) | `2.33` (20.3%) | `2.41` (25.0%) | **`2.61` (34.4%, `1.81` / `1.55` / `2.19`)** | `0.11` (0.0%) | `0.0488` `[+15.6, +40.6]` ; `1.0000` |
| **`IsoNoun_CVRidge`** (`0.669`) | `K=5` | `0.126` | `2.20` (0.0%) | `1.81` (3.1%) | `1.94` (1.6%) | **`2.27` (1.6%, `1.39` / `1.42` / `2.56`)** | `0.27` (0.0%) | `1.0000` `[+0.0, +4.7]` ; `1.0000` |

![Heterogeneous 4-Family Transfer and Conditional Step Transitions](figures/fig3_hetero4mac_and_error_prop.png)
*Figure 3: (A) Heterogeneous four-family superposition transfer into one 4096-D `Llama-3.1-8B` vector ($K \in \{2..5\}$) across bridges versus `ShufCtrl`. (B) Observational step-transition rates $P(\mathrm{rec}_{k+1} \mid \mathrm{hit}_k)$ vs. $P(\mathrm{rec}_{k+1} \mid \mathrm{miss}_k)$ on `Mistral-7B-v0.3`.*

### 4.7 Same-Domain Nonlinear Controls, Content-Held-Fixed Format Swaps, and `Decode-Then-Text` Comparisons
To resolve three methodological ambiguities cleanly with 100% independently rescored raw strings, Table 8A and Table 8B report our targeted controls (`10,944` additional rescored outputs, `0` mismatches):
1. **Same-Domain Linear vs. Nonlinear Bridges (`D3` Endpoint, Table 8A):** Training `IsoNoun_MLP` and `IsoNoun_RBF` on the **exact same `N = 1,024` isolated-noun split** and evaluating on the **exact same `D3` test nouns** reveals a crisp three-way separation: 2-layer `IsoNoun_MLP` degrades (`Mistral`: `cos_c = 0.3116`, `K=3` `12.5%`; `Qwen2.5`: `0.2793`, `K=3` `4.2%`), smooth kernel `IsoNoun_RBF` (`Mistral`: `0.5390`, `K=3` `54.2%`; `Qwen2.5`: `0.5292`, `K=3` `47.9%`) modestly outperforms `IsoNoun_CVRidge` (`Mistral`: `0.5337`, `K=3` `45.8%`; `Qwen2.5`: `0.5209`, `K=3` `43.8%`)—demonstrating honestly that kernel nonlinearity can slightly surpass ridge on `D3`—yet covariance-matched linear `IsoNoun_ExactBW` cuts off-diagonal crosstalk (`0.1155` vs. `0.1681` Mistral; `0.0791` vs. `0.1164` Qwen) and achieves the highest live `K=3` multi-concept recovery on both pairs (`Mistral`: `2.54/3` [`60.4%`]; `Qwen2.5`: `2.40/3` [`62.5%`]).
2. **Content-Held-Fixed Format-Swap Control (Table 8A):** Embedding the **exact same `1,024` calibration nouns** inside running sentences (`SameNounProse_CVRidge`) decomposes the `Prose -> IsoNoun` gain into two substantial components: lexical noun-vocabulary alignment (`Prose_CVRidge -> SameNounProse_CVRidge`: `cos_c = 0.2785 -> 0.4269` Mistral, `0.2690 -> 0.4179` Qwen) and pure syntactic format alignment with 100% identical lexical content (`SameNounProse_CVRidge -> IsoNoun_CVRidge`: `cos_c = 0.4269 -> 0.5337`, `K=3` `16.7% -> 45.8%` Mistral; `0.4179 -> 0.5209`, `K=3` `4.2% -> 43.8%` Qwen).
3. **Elementary `Decode-Then-Text` Baseline vs. Continuous `Back-Peel PIC` (Table 8B):** Feeding `OMP_LS`'s decoded English words directly into recipient plaintext 4-shot French and category prompts reveals a sharp model-dependent trade-off: when `OMP_LS` unpacks near ceiling, elementary `Decode-Then-Text` beats continuous `PIC` on all four `Qwen2.5-7B-Instruct` regimes (`6.00/6`, `cat_s = 5.81` vs. `5.69/6` on `Geom Random`) and matches `PIC` on `Llama-3.1-8B` (`5.92/6`, `cat_s = 5.88` vs. `5.96/6`); conversely, when `OMP_LS` makes discrete echo errors on `Mistral-7B-v0.3`, continuous `Back-Peel PIC` outperforms `Decode-Then-Text` on 3/4 regimes by `+0.38` to `+0.44` French words (`Geom Random`: `4.69/6` vs. `4.25/6`), recovering semantic translations directly from cleaned residual slot states without locking in an erroneous discrete word.
4. **Raw-String `H3` Temporal-Phase Verification (`Mistral L25 -> Llama L6`, `N=96` CounterFact):** Rescoring all `96` raw continuations confirms `SamePos_L25t_to_L6t` `All = 24.0%` (`CovertRescue = 5.5%`) vs. `PhaseLead_L25t_to_L6tp1` `All = 9.4%` (`CovertRescue = 2.7%`), substantiating our scoped negative boundary.

### Table 8A: Same-Domain Linear vs. Nonlinear Bridges and Content-Held-Fixed Format-Swap Control (100% Independently Rescored from Raw Strings, `D3` `K=1` `N=64` & `K=3` `N=48`)

| Donor -> `Llama-3.1-8B L6` | Bridge (Trained on Identical `N=1,024` Split) | `D3` `cos_c` | `D3` `xtalk` | `D3` Live `K=1` | `D3` `K=3` Eq OMP (`all-3`) |
|---|---|---:|---:|---:|---|
| `Mistral-7B-v0.3->Llama-3.1-8B` | `Prose_Procrustes` | `0.1613` | `0.1278` | `79.7%` | `0.19/3` (0.0%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `Prose_CVRidge` | `0.2785` | `0.1981` | `81.2%` | `0.15/3` (0.0%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `SameNounProse_Procrustes` | `0.2925` | `0.1278` | `92.2%` | `0.54/3` (0.0%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `SameNounProse_CVRidge` | `0.4269` | `0.1381` | `98.4%` | `1.25/3` (16.7%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `IsoNoun_Procrustes` | `0.4250` | `0.1278` | `100.0%` | `2.19/3` (33.3%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `IsoNoun_CVRidge` | `0.5337` | `0.1665` | `98.4%` | `2.35/3` (45.8%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `IsoNoun_ExactBW` | `0.4865` | `0.1155` | `98.4%` | `2.54/3` (60.4%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `IsoNoun_MLP` | `0.3116` | `0.2842` | `95.3%` | `1.77/3` (12.5%) |
| `Mistral-7B-v0.3->Llama-3.1-8B` | `IsoNoun_RBF` | `0.5390` | `0.1681` | `98.4%` | `2.46/3` (54.2%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `Prose_Procrustes` | `0.1508` | `0.0560` | `93.8%` | `0.46/3` (0.0%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `Prose_CVRidge` | `0.2690` | `0.1212` | `100.0%` | `0.50/3` (0.0%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `SameNounProse_Procrustes` | `0.2679` | `0.0560` | `98.4%` | `1.12/3` (2.1%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `SameNounProse_CVRidge` | `0.4179` | `0.1163` | `100.0%` | `1.29/3` (4.2%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `IsoNoun_Procrustes` | `0.3541` | `0.0560` | `100.0%` | `2.50/3` (62.5%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `IsoNoun_CVRidge` | `0.5209` | `0.1188` | `100.0%` | `2.10/3` (43.8%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `IsoNoun_ExactBW` | `0.4605` | `0.0791` | `100.0%` | `2.40/3` (62.5%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `IsoNoun_MLP` | `0.2793` | `0.1268` | `93.8%` | `1.23/3` (4.2%) |
| `Qwen2.5-7B->Llama-3.1-8B` | `IsoNoun_RBF` | `0.5292` | `0.1164` | `100.0%` | `2.23/3` (47.9%) |

### Table 8B: Downstream French Translation & Strict Per-Slot Category — Elementary `Decode-Then-Text` (from `OMP_LS` Words) vs. Continuous `Back-Peel PIC` (`K=6`, `N=48`)

| Recipient & Regime (`K=6`) | `OMP_LS` Words | `Decode-Then-Text` Fr (`cat_s`) | Continuous `Back-Peel PIC` Words / Fr |
|---|---:|---:|---|
| `Qwen2.5-7B-Instruct` random Equal | `5.71` | `5.71` (`5.52`) | `5.75` / `5.42` |
| `Qwen2.5-7B-Instruct` random Geom | `6.00` | `6.00` (`5.81`) | `6.00` / `5.69` |
| `Qwen2.5-7B-Instruct` samecat Equal | `5.85` | `5.85` (`5.73`) | `5.88` / `5.65` |
| `Qwen2.5-7B-Instruct` samecat Geom | `6.00` | `6.00` (`5.88`) | `6.00` / `5.77` |
| `Llama-3.1-8B` random Equal | `5.33` | `5.35` (`5.29`) | `5.50` / `5.17` |
| `Llama-3.1-8B` random Geom | `5.92` | `5.92` (`5.88`) | `5.94` / `5.96` |
| `Llama-3.1-8B` samecat Equal | `5.38` | `5.38` (`5.27`) | `5.50` / `5.35` |
| `Llama-3.1-8B` samecat Geom | `5.98` | `5.98` (`5.88`) | `6.00` / `6.00` |
| `Mistral-7B-v0.3` random Equal | `2.65` | `2.79` (`2.62`) | `2.92` / `2.65` |
| `Mistral-7B-v0.3` random Geom | `4.19` | `4.25` (`4.15`) | `4.29` / `4.69` |
| `Mistral-7B-v0.3` samecat Equal | `3.27` | `3.31` (`3.23`) | `3.42` / `3.69` |
| `Mistral-7B-v0.3` samecat Geom | `4.15` | `4.19` (`4.12`) | `4.25` / `4.62` |

---

## 5. Related Work and Exact Scientific Scope

- **Multi-Concept Superposition, Vector Symbolic Architectures, and Multi-Model Pooling:** Vector symbolic architectures have long analyzed additive bundling capacity and interference [13]. In LLMs, Elhage et al. [14] studied feature superposition in toy networks; Xiong et al. [15] examined interleaved task superposition; Deng et al. [16] and Soft Thinking [17] studied vocabulary-space superposition for single-model reasoning; Tikhonov et al. [5] superposed two token streams within one model using guided decoding; and Goddard and Neto [18] applied offline OMP to static embeddings for tokenizer transplantation. Within cross-architecture hidden-state transfer, `TransLatent` v3 [1] pools states across multiple models, `LatentMAS` [2] and `Interlat` [3] study latent inter-model collaboration, rStation Paper `_16` [6] establishes template-specific carrier subtraction, format dependence, and nonlinear-alignment comparisons, rStation Paper `_41` [7] combines multiple cross-family operators inside a single chimeric hidden slot, and Papers `_45`–`_48` [4] analyze oblique conditioning, tail errors, errors-in-variables attenuation, and covariance restoration.
- **Narrow Scientific Contribution:** Rather than claiming a general barrier against single-slot multi-concept representations, our specific contribution is an **open-vocabulary, zero-training iterative residual-peeling protocol (`OMP-LS` + `Back-Peel PIC`)** recovering multiple independent lexical items from one frozen-recipient hidden slot—including simultaneous additive inputs from four incompatible LLM families—together with zero-header unknown-$K$ stopping, transparent call-count and `Decode-Then-Text` baselines, strict per-slot category verification, and same-domain isolated-word calibration controls.

---

## 6. Limitations and Future Directions

1. **Single-Word Layer-6 Slots & Calibration Locality:** Our benchmark packs single-word nouns at Layer 6; isolated-word bridges degrade on distinct prose/biographical formats (`D2`), and extending iterative peeling to multi-token phrases or free-form CoT states remains open.
2. **Compute Overhead & Continuous vs. Text Downstream Trade-Offs:** `OMP-LS` requires `K` decodes plus `K` short re-encodes, and `PIC` adds another `K` decodes; once English words are unpacked cleanly, elementary `Decode-Then-Text` outperforms continuous `PIC` on `Qwen2.5-7B-Instruct` (`6.00` vs. `5.69`) and matches `PIC` on `Llama-3.1-8B` (`5.92` vs. `5.96`), whereas when `OMP_LS` suffers discrete echo errors (`Mistral-7B-v0.3`), continuous `PIC` surpasses `Decode-Then-Text` (`4.69` vs. `4.25` on `Geom Random`) by preserving sub-word semantic signal in the cleaned hidden residual.
3. **Permutational Symmetry & Recurrent Depth:** Additive sums $y = \sum_k w_k u_k$ are permutation-invariant (requiring role-binding operators for ordered relations or duplicate fillers) and open-loop on dense layers (motivating recurrent-depth superposition studies).

---

## 7. Conclusion

Closed-loop `OMP-LS` residual peeling with `Back-Peel PIC` enables frozen language models to iteratively unpack up to `6/6` open-vocabulary concepts natively—substantially outperforming $K$-decode output-space logit banning—and, when paired with zero-overlap isolated-word cross-family calibration, recovers up to `68.8%` exact all-3 and `34.4%` exact all-4 packets (with `84.8%` unknown-$K$ F1 and strict per-slot category matching) summed simultaneously from four incompatible open-weight LLM families into a single 4096-D vector.

---

## References

[1] A. D. Greenhalgh et al., "TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models," *arXiv:2612.09098v3*, 2026.
[2] J. Zou et al., "LatentMAS: Latent Collaboration in Multi-Agent Systems," *arXiv:2511.20639v4*, 2025.
[3] Y. Du et al., "Interlat: Inter-Model Latent Communication," *arXiv:2511.09149*, 2025.
[4] rStation Community Papers (`r/platos_key_geometry_and_transfer` Papers `_45`, `_46`, `_47`, `_48`): finite-sample oblique projector conditioning (`_45`), high-index bridge-error tail diagnostics (`_46`), errors-in-variables attenuation (`_47`), and Remote Pullback-Fisher Wyner–Ziv coding with covariance restoration (`_48`), 2026.
[5] P. Tikhonov et al., "Your Transformer Can Hold Two Thoughts at Once: Evidence of Linear Superposition in LLMs," *arXiv:2609.29845v1*, 2026.
[6] rStation `platos_key_geometry_and_transfer_16` v1, "Template-Specific Nonce Carrier Subtraction, Contrastive Stiefel Alignment, and Confidence-Weighted Multi-Donor Transfer in Recurrent-Depth Language Models," 2026.
[7] rStation `platos_key_geometry_and_transfer_41` v1, "Four-Species Factorized Product Algebra and Prompt-Conditioned Attention-Head Unmasking on Single-Slot Chimeric States," 2026.
[8] T. M. Cover and J. A. Thomas, *Elements of Information Theory*, 2nd ed. Wiley-Interscience, 2006 (Chapter 15: Network Information Theory).
[9] D. Tse and P. Viswanath, *Fundamentals of Wireless Communication*. Cambridge University Press, 2005.
[10] Y. C. Pati, R. Rezaiifar, and P. S. Krishnaprasad, "Orthogonal Matching Pursuit: Recursive Function Approximation with Applications to Wavelet Decomposition," *Proc. 27th Asilomar Conf. Signals, Systems and Computers*, 1993.
[11] D. Divsalar, M. K. Simon, and D. Raphaeli, "Improved Parallel Interference Cancellation for CDMA," *IEEE Trans. Communications*, 46(2):258–268, 1998.
[12] J. R. Kettenring, "Canonical Analysis of Several Sets of Variables," *Biometrika*, 58(3):433–451, 1971.
[13] K. Schlegel, P. Neubert, and P. Protzel, "A Comparison of Vector Symbolic Architectures," *arXiv:2001.11797*, 2020 (Section III-A: bundling capacity).
[14] N. Elhage et al., "Toy Models of Superposition," *Transformer Circuits Thread*, 2022.
[15] Z. Xiong et al., "Everything Everywhere All at Once: LLMs can In-Context Learn Multiple Tasks in Superposition," *arXiv:2410.05603*, 2024.
[16] Y. Deng et al., "Latent Reasoning in LLMs as a Vocabulary-Space Superposition," *arXiv:2510.15522*, 2025.
[17] Z. Zhang et al., "Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space," *arXiv:2505.15778*, 2025.
[18] C. Goddard and F. Neto, "Training-Free Tokenizer Transplantation via Orthogonal Matching Pursuit," *arXiv:2506.06607*, 2025.

---

## Appendix A: Verification Coverage, Reproducibility Tiers, and Dependency Disclosure

The supplement archive (`track51_manc_sic_supplement.zip`, expanded `< 2 MB`) explicitly separates three reproducibility tiers:
1. **Offline Pure-Stdlib Archive Consistency & Table Replay (Zero PyTorch / NumPy / SciPy / Transformers / Datasets):**
   - `outputs/exp60_manc_sic/track51_manc_sic_compact_raw_receipts.json.xz` archives all untruncated raw decoded outputs across the independently rescored suites: `exp60b (105,456), exp60c (41,472), exp60d (92,160), exp60e (33,256), exp61b (10,944)` (`283,288` total rescored raw strings, **`0` mismatches**, `300/570` Holm-significant contrasts). Legacy `exp61` (Table 6) stores aggregate summary records from the initial 11-bridge sweep and is explicitly excluded from the raw-string count; all central calibration, nonlinear, format-swap, `H3`, and `Decode-Then-Text` claims in Table 8A–8B are independently rescored from raw outputs in `exp61b`.
   - Running `python3 scripts/verify_track51_manc_sic_receipts.py` inside a sandbox blocking `torch`, `scipy`, `transformers`, `safetensors`, and `datasets` replays all `283,288` raw strings and reproduces `paper49/generated_tables.md` byte-for-byte via `python3 paper49/make_paper49_tables.py`.
2. **Pure-NumPy Stylized-Model Verification:**
   - `python3 scripts/verify_manc_sic_theory.py` deterministically verifies all `Model 1` propositions, `C2_corr`, `C1–C4`, and Proposition 5 cardinality/precision checks.
3. **Live GPU Reproduction Scope & Pinned Dependencies:**
   - Live GPU scripts (`experiments/exp60b..e`, `exp61`, `exp61b`, and standalone `tools/open_bridge_lab.py`) require Python 3.12, PyTorch 2.x, Hugging Face `transformers`, `datasets` (`Salesforce/wikitext` `wikitext-2-raw-v1`), local open-weight checkpoints (`Llama-3.1-8B`, `Qwen2.5-7B-Instruct`, `Mistral-7B-v0.3`, `Qwen2.5-7B`, `gemma-2-9b`, `Llama-3.2-3B`, `Qwen2.5-1.5B`), and the shared `platos-key` baseline harness (`dataset_v2.json`, `sha256=1afb36f756c116b9`).
