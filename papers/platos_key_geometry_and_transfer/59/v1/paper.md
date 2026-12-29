# Synthetic-Pilot Covariance Fusion for Cross-Family Procedural Transfer: Exact Spectral Conditions, Unpaired Pilot-Gram Alignment, and Carrier-Corrected Comparisons

## 1. Introduction

Linear and orthogonal bridges calibrated on natural prose can transfer factual entity representations across independently trained language models without retraining [1][2][3][4]. For procedural and morphological tasks, however, cross-family behavior depends sharply on both the calibration signal and the intervention interface. Prior work on rStation [5] demonstrated strong cross-family operator-Gram agreement across 45 model pairs (median correlation 0.949), identified spectral and rank constraints on procedural transfer, extracted coordinate-wise median function vectors, and achieved substantial procedural transfer from prose-only Spherical Orthogonal Procrustes (`Q_text`) using zero-task dummy-carrier decoupling. External studies have likewise established transferable activation interventions [6], single-model function vectors [7], and task vectors [8], while prior disjoint-corpus work [4] developed unsupervised prose Gromov-Wasserstein (GW) alignment and damped Asymmetric Bures-Wasserstein (`ASBW`) bridges.

Yet passive prose calibration leaves an important spectral bottleneck unaddressed: natural text concentrates residual-stream variance in low-index semantic modes, whereas unseen procedural task residuals place `66.3%--83.5%` of their discriminative variance in high-index bulk eigenmodes (indices `> 512`). Under orthogonal Procrustes [9], first-order Sylvester perturbation theory [10] shows that finite-sample rotational scrambling between modes $i$ and $j$ scales inversely with $\lambda_i + \lambda_j$, penalizing weakly excited bulk directions relative to dominant semantic modes. Conversely, isotropically damped `ASBW` attenuates weak bulk modes to protect semantic stability.

Inspired by pilot-based multiple-input multiple-output (MIMO) channel sounding [11], we investigate **synthetic-pilot covariance fusion**: augmenting a prose-calibrated bridge with second-moment covariance information from **40 strictly zero-English synthetic pilot operators** (algorithmic string and symbol transformations over nonsense pseudowords, with 0% real English words and 0% overlap with any evaluation task). These pilot centroids can be fused either with known pilot indices in parallel calibration or via **unpaired $40 \times 40$ operator-Gram Gromov-Wasserstein alignment** [12][13] in zero-parallel blind calibration, always anchored at the **clean natural-prose mean origin** inside closed-form **Dual-Band `ASBW`** or carrier-decoupled additive maps.

Our specific, scoped contributions are fourfold:

1. **Exact Spectral Conditions and Boundary Counterexamples (Section 2):** We prove the exact necessary-and-sufficient condition for Dual-Band `ASBW` modal gain amplification under aligned eigenbases (Proposition 1B), verify rectangular unequal-width row-vector parity to `1.11e-16`, and pair our theory with explicit counterexamples for orthogonal probes (`CE-1A`), domain-shifted origins (`CE-1B`), and asymmetric source-heavy pilot surges (`CE-1C`). We also present an idealized arithmetic-mean query-averaging motivation (Proposition 2B) alongside an explicit counterexample (`CE-2M`) separating it from our deployed coordinate-wise median extractor.
2. **Parallel Synthetic-Pilot Fusion Improves Over Both Prose `ASBW` and Carrier-Decoupled Prose `Q_text` (Sections 4.2--4.3):** Across 8 directed pairs spanning 5 model families—including non-Mistral donors (`Llama-3.1-8B`, `Qwen2.5-7B`) and recurrent-depth `Ouro-2.6B` [14]—under literal zero contextual exposure, adding 40 synthetic pilots to parallel prose lifts pooled procedural accuracy (`ProcAll_160`, $n=160$) on `7/8` pairs (`5/8` Holm-significant; mean `23.4% -> 38.0%`, up to `+35.0 pp`). In a matched 4-pair comparison against a verbatim implementation of the carrier-decoupled prose baseline `Q_text` from [5], synthetic-pilot fusion improves mean `ProcAll_160` accuracy both via centroid replacement (`18.3%` `Q_text` at $\alpha=1.5$ vs. `56.9%` Dual-Band `ASBW`, `4/4` Holm-significant) and when substituted directly inside the carrier-decoupled additive interface itself (`19.4%` Dual-Band Procrustes; `30.8%` Dual-Band `ASBW`).
3. **Rigorous Mechanistic Controls Isolating the Subspace Effect (Section 4.3):** Replacing the 40 synthetic pilots with 40 truly independent held-out prose spans (`29.2%`) or with 40 correlated probes projected strictly orthogonal (`max |cos| < 1e-7`) to top-512 prose, the 40 pilots, and the 160 real procedural residuals (`30.9%`) yields zero gain (`4/4` and `4/4` Holm wins for pilot fusion). Standalone $K \times K$ re-matched unpaired GW scaling (rerunning matching from scratch for $K \in \{8, 16, 24, 32, 40\}$) confirms that downstream gains emerge once pilot-Gram matching succeeds.
4. **Blind Unpaired Alignment, Externally Timestamped Prospective Test, and Honest Failure Boundaries (Sections 4.4--4.6):** Evaluating a single fixed zero-parallel policy yields `8/24` discovery Holm wins and `6/16` wins in an externally timestamped pre-registered prospective suite (`r/platos_key_geometry_and_transfer/post/176`, `sha256_16 = 8d7d7349caed4181`, exact `10.0%` within-fold Bayes ceiling on all 8 brand-new tasks). Crucially, blind gains occur only on pairs where unsupervised Stage 1 prose alignment converges, do not significantly exceed supervised parallel prose after multiplicity adjustment ($p_H = 0.5327, 0.0551$), achieve modest absolute prospective accuracy (`11.2%--13.8%`, with non-significant prospective wrong-task margins $p_H = 0.0781, 0.1406$), and exhibit mild prospective semantic dips on `Mistral-7B -> Qwen2.5-7B`.

---

## 2. Theory and Method: Synthetic-Pilot Covariance Fusion

Let donor activations $X \in \mathbb{R}^{N \times d_A}$ and recipient activations $Y \in \mathbb{R}^{N \times d_B}$ follow the **row-vector convention** $\hat{y} = \mu_Y + (h - \mu_X) W$ with linear bridge $W \in \mathbb{R}^{d_A \times d_B}$.

### 2.1 Proposition 1: Sylvester Perturbation and Exact Dual-Band ASBW Modal Gain Conditions

**Proposition 1A (First-Order Sylvester Perturbation Wall for Square Orthogonal Procrustes).** *Let $d_A = d_B = d$ and let centered source activations $X \in \mathbb{R}^{N \times d}$ have sample covariance $\Sigma = \frac{1}{N} X^\top X = U \Lambda U^\top$ with $\Lambda = \mathrm{diag}(\lambda_1, \dots, \lambda_d)$, $\lambda_i > 0$. Suppose noisy target observations follow $Y = X Q^* + E$ where $Q^* \in O(d)$ and $E_{ij} \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma^2)$ independently of $X$. Expanding the orthogonal Procrustes estimate $\hat{Q} = \mathrm{polar}(X^\top Y / N) = Q^* \exp(\Omega) + O(\|\Delta\|^2)$ in eigenbasis $U$ with skew-symmetric $\Omega = -\Omega^\top$ and $\Delta = U^\top (X^\top E / N) (Q^*)^\top U$, the first-order rotational error satisfies the Sylvester equation [10]*

$$
\Lambda \Omega + \Omega \Lambda = \Delta - \Delta^\top \quad \Longrightarrow \quad \Omega_{ij} = \frac{\Delta_{ij} - \Delta_{ji}}{\lambda_i + \lambda_j} \quad (i \neq j),
$$

*yielding exact first-order mean-squared angular risk*

$$
\mathbb{E}[\Omega_{ij}^2] = \frac{\sigma^2}{N (\lambda_i + \lambda_j)} \quad (i \neq j), \qquad \mathbb{E}\big[\|u_k^\top (\hat{Q} - Q^*)\|_2^2\big] = \sum_{j \neq k} \frac{\sigma^2}{N (\lambda_k + \lambda_j)} + O(\sigma^4 / N^2).
$$

*Proof.* Writing $C = \frac{1}{N} X^\top Y = U \Lambda U^\top Q^* + U \Delta U^\top Q^*$ and enforcing first-order symmetry $\hat{Q}^\top C = C^\top \hat{Q}$ yields $\Lambda \Omega + \Omega \Lambda = \Delta - \Delta^\top$. Because $\Delta_{ij} = \frac{1}{N} (u_i^\top X^\top E Q^* u_j)$ satisfies $\mathbb{E}[\Delta_{ij}^2] = \sigma^2 \lambda_i / N$ and $\mathbb{E}[\Delta_{ij} \Delta_{ji}] = 0$ for $i \neq j$, we have $\mathbb{E}[(\Delta_{ij} - \Delta_{ji})^2] = \sigma^2 (\lambda_i + \lambda_j) / N$; dividing by $(\lambda_i + \lambda_j)^2$ gives $\sigma^2 / [N(\lambda_i + \lambda_j)]$. $\square$

Thus, when passive prose concentrates variance in top semantic modes ($\lambda_S \gg \lambda_P$), within-bulk and bulk-to-tail alignment risk scales as $O(\lambda_S / \lambda_P)$. Adding $N_{\mathrm{pil}}$ pilot observations injecting variance into band $P$ raises $\lambda_k$ for $k \in P$, lowering rotational scrambling on $P$.

**Proposition 1B (Dual-Band ASBW Operator and Exact Necessary-and-Sufficient Modal Gain Condition).** *Let $(\tilde{\Sigma}_{X,p}, \tilde{\Sigma}_{Y,p}, \tilde{C}_p)$ and $(\tilde{\Sigma}_{X,\mathrm{pil}}, \tilde{\Sigma}_{Y,\mathrm{pil}}, \tilde{C}_{\mathrm{pil}})$ denote trace-normalized prose and pilot covariances ($\mathrm{tr}(\tilde{\Sigma}_X)/d_A = \mathrm{tr}(\tilde{\Sigma}_Y)/d_B = 1$). For mixing weight $\beta \in [0, 1]$ and isotropic damping $\alpha > 0$, define*

$$
\Sigma_{X,\mathrm{dual}} = (1-\beta)\tilde{\Sigma}_{X,p} + \beta \tilde{\Sigma}_{X,\mathrm{pil}}, \quad
\Sigma_{Y,\mathrm{dual}} = (1-\beta)\tilde{\Sigma}_{Y,p} + \beta \tilde{\Sigma}_{Y,\mathrm{pil}}, \quad
C_{\mathrm{dual}} = (1-\beta)\tilde{C}_p + \beta \tilde{C}_{\mathrm{pil}},
$$

*with $A = \Sigma_{X,\mathrm{dual}} + \alpha I_{d_A} \in \mathbb{R}^{d_A \times d_A}$, $M = \Sigma_{Y,\mathrm{dual}}^{1/2} C_{\mathrm{dual}}^\top A^{-1/2} \in \mathbb{R}^{d_B \times d_A}$, and polar factor $Q^* = \mathrm{polar}(M) = U_M V_M^\top \in \mathbb{R}^{d_B \times d_A}$. Under the row-vector convention $\hat{y} = \mu_Y + (h - \mu_X) W$, the Dual-Band ASBW operator is*

$$
W_{\mathrm{ASBW}}(\beta) = A^{-1/2} (Q^*)^\top \Sigma_{Y,\mathrm{dual}}^{1/2} = A^{-1/2} V_M U_M^\top \Sigma_{Y,\mathrm{dual}}^{1/2} \in \mathbb{R}^{d_A \times d_B}.
$$

*Now restrict to the aligned-basis diagonal model: $d_A = d_B = d$, shared orthogonal eigenbases $(U_X, U_Y)$ across prose and pilots, nonnegative spectra $(\lambda_{X,p,j}, \lambda_{Y,p,j})$ and $(\lambda_{X,\mathrm{pil},j}, \lambda_{Y,\mathrm{pil},j})$, and positive diagonal cross-covariances so that $Q^* = U_Y U_X^\top$. Then each mode's squared gain $g_j(\beta)^2 = \frac{(1-\beta)\lambda_{Y,p,j} + \beta \lambda_{Y,\mathrm{pil},j}}{(1-\beta)\lambda_{X,p,j} + \beta \lambda_{X,\mathrm{pil},j} + \alpha}$ is strictly increasing on $[0, 1]$ **if and only if***

$$
\lambda_{Y,\mathrm{pil},j}(\lambda_{X,p,j} + \alpha) > \lambda_{Y,p,j}(\lambda_{X,\mathrm{pil},j} + \alpha) \quad \Longleftrightarrow \quad \frac{\lambda_{Y,\mathrm{pil},j}}{\lambda_{X,\mathrm{pil},j} + \alpha} > \frac{\lambda_{Y,p,j}}{\lambda_{X,p,j} + \alpha}.
$$

*Proof.* Differentiating the rational linear function $g_j(\beta)^2$ with respect to $\beta$ yields*

$$
\frac{d}{d\beta}\big[g_j(\beta)^2\big] = \frac{\lambda_{Y,\mathrm{pil},j}(\lambda_{X,p,j} + \alpha) - \lambda_{Y,p,j}(\lambda_{X,\mathrm{pil},j} + \alpha)}{\big[(1-\beta)\lambda_{X,p,j} + \beta \lambda_{X,\mathrm{pil},j} + \alpha\big]^2}.
$$

*Because the denominator is strictly positive for all $\beta \in [0, 1]$ and $\alpha > 0$, the sign of $\frac{d}{d\beta}[g_j(\beta)^2]$ is constant on $[0, 1]$ and strictly positive if and only if the stated inequality holds. In particular, under **balanced pilot scaling** ($\lambda_{X,\mathrm{pil},j} = \kappa \lambda_{X,p,j}$ and $\lambda_{Y,\mathrm{pil},j} = \kappa \lambda_{Y,p,j}$ with $\kappa > 1$), the numerator reduces to $\alpha(\kappa - 1)\lambda_{Y,p,j} > 0$, guaranteeing strict increase on $j$; if top semantic mode $s$ has zero pilot energy ($\lambda_{X,\mathrm{pil},s} = \lambda_{Y,\mathrm{pil},s} = 0$), then $g_s(\beta)^2 = (1-\beta)\lambda_{Y,p,s} / [(1-\beta)\lambda_{X,p,s} + \alpha]$ strictly decreases, so the bulk-to-top gain ratio $g_j(\beta)/g_s(\beta)$ strictly increases on $[0, 1]$. $\square$*

**Scope Separation and Three Boundary Counterexamples.** The matrix expression $W_{\mathrm{ASBW}}(\beta) = A^{-1/2}(Q^*)^\top \Sigma_{Y,\mathrm{dual}}^{1/2}$ is exact for arbitrary rectangular widths $d_A \neq d_B$, whereas the scalar gain law $g_j(\beta)$ applies strictly to the idealized commuting aligned-basis model—not to arbitrary non-commuting empirical transformer covariances or post-map radius restoration (`restore_norm=True`), whose net causal benefit must be established empirically. Three concrete counterexamples delineate when fusion fails:
- **CE-1A (Orthogonal Pilot Subspace):** If pilots excite a subspace $P' \perp P$ disjoint from target procedural directions $P$, within-$P$ Sylvester scrambling is unchanged (`diff = 0.0e+00`) and aligned-basis ASBW gives zero relative gain boost on $P$ (`0.8548x <= 1.0`).
- **CE-1B (Domain Origin Shift):** Centering the bridge at the synthetic pseudoword mean $\mu_{\mathrm{pil}} \neq \mu_{\mathrm{prose}}$ injects irreducible translation bias $\|(\mu_{Y,\mathrm{pil}} - \mu_{Y,\mathrm{prose}}) - (\mu_{X,\mathrm{pil}} - \mu_{X,\mathrm{prose}}) W\|_2^2 > 0$ even at exact oracle rotation $W = Q^*$. Hence Dual-Band fusion must keep the clean prose origin $(\mu_{X,\mathrm{prose}}, \mu_{Y,\mathrm{prose}})$ decoupled from the fused covariance.
- **CE-1C (Asymmetric Source-Heavy Pilot Surge):** Increasing both $\lambda_{X,\mathrm{pil},j} > \lambda_{X,p,j}$ and $\lambda_{Y,\mathrm{pil},j} > \lambda_{Y,p,j}$ does *not* suffice for bulk amplification. With $d = 4$, $\alpha = 1.5$, trace-4 diagonal spectra $\lambda_{X,p} = (3, 0.1, 0.1, 0.8)$, $\lambda_{Y,p} = (3, 0.2, 0.2, 0.6)$, $\lambda_{X,\mathrm{pil}} = (0, 3.8, 0.2, 0)$, and $\lambda_{Y,\mathrm{pil}} = (0, 0.21, 3.79, 0)$, both pilot eigenvalues exceed prose across $P = \{2, 3\}$ yet mode 2 violates Proposition 1B's exact condition ($0.21 \times 1.6 = 0.336 < 0.2 \times 5.3 = 1.060$): at $\beta = 0.35$, absolute gain $g_2$ falls from `0.353553` to `0.265129` and relative gain $g_2/g_1$ falls from `0.433013` to `0.352655`.

### 2.2 Proposition 2: Operator-Gram Perturbation and Idealized Query Averaging vs. Deployed Medians

**Proposition 2A ($O(d)$ Operator-Gram Invariance and Frobenius Perturbation Bound).** *Let $C_A \in \mathbb{R}^{K \times d}$ be $K$ centered operator centroids in Model A and $C_B = C_A Q + \eta$ in Model B with $Q \in O(d)$ and centered discrepancy $\eta \in \mathbb{R}^{K \times d}$. Then $G(C) = C C^\top \in \mathbb{R}^{K \times K}$ is strictly $O(d)$-invariant ($G(C_A Q) = G(C_A)$) and satisfies*

$$
\|G(C_B) - G(C_A)\|_F \le 2 \|C_A\|_2 \|\eta\|_F + \|\eta\|_F^2.
$$

*Proof.* Expanding $G(C_B) - G(C_A) = C_A Q \eta^\top + \eta Q^\top C_A^\top + \eta \eta^\top$ and applying $\|A B\|_F \le \|A\|_2 \|B\|_F$ with orthogonal invariance gives the inequality directly. $\square$

Proposition 2A establishes that small cross-model isometric distortion yields similar pairwise Gram matrices, motivating unpaired Gromov-Wasserstein matching across operator inventories; it does **not**, however, provide an assignment-uniqueness guarantee or establish universal cross-family isometry.

**Proposition 2B (Idealized Arithmetic-Mean Query-Averaging Motivation and Median Discrepancy `CE-2M`).** *As a motivating noise model, suppose item states decompose as $h_A(t, q) = c_A(t) + \epsilon_A(t, q)$ and $h_B(t, q) = c_A(t) Q^* + \epsilon_B(t, q)$ across $K$ operators and $m$ queries, with independent isotropic operator variance $\sigma_{\mathrm{op}}^2 I_d$ and independent query-level perturbation variance $\sigma_{\mathrm{q}}^2 I_d$. Then **arithmetic sample means** $\bar{h}(t) = \frac{1}{m} \sum_{q=1}^m h(t, q)$ reduce query-perturbation variance by exactly $1/m$, so that under unpaired matching with independent mismatch fraction $p_{\mathrm{err}}$ the signal-to-total ratio is $\rho_{\mathrm{mean}}(p_{\mathrm{err}}) = (1 - p_{\mathrm{err}}) \frac{\sigma_{\mathrm{op}}^2}{\sigma_{\mathrm{op}}^2 + \sigma_{\mathrm{q}}^2 / m}$, exceeding item-level $\rho_{\mathrm{item}} = \frac{\sigma_{\mathrm{op}}^2}{\sigma_{\mathrm{op}}^2 + \sigma_{\mathrm{q}}^2}$ whenever $p_{\mathrm{err}} < p_{\mathrm{err}}^* := 1 - (\sigma_{\mathrm{op}}^2 + \sigma_{\mathrm{q}}^2 / m)/(\sigma_{\mathrm{op}}^2 + \sigma_{\mathrm{q}}^2)$ (and losing above $p_{\mathrm{err}}^*$, `CE-2B`).*

**Estimator Discrepancy (`CE-2M`).** Following [5], our deployed extraction algorithm uses **coordinate-wise medians** across the $m = 16$ queries for robustness against outlier prompts rather than arithmetic means. Coordinate-wise medians do **not** satisfy exact $\sigma^2/m$ variance reduction under variance-only assumptions: in `verify_theory_paper61.py`, i.i.d. Gaussian noise at $m = 16$ yields `11.057x` variance reduction for coordinate-wise medians (consistent with asymptotic efficiency $2/\pi$) versus `15.968x` for arithmetic means, and for the discrete vector `[0, 0, 3]`, $\mathrm{mean}^2 = 1.0$ while $\mathrm{median}^2 = 0.0$. Accordingly, we treat Proposition 2B strictly as an idealized averaging motivation, and we evaluate 40-median versus 640-item accuracy empirically without claiming confirmation of an exact $1/m$ BPE-noise law.

All analytical identities, `1,000/1,000` random derivative-sign checks for Proposition 1B, rectangular $d_A \neq d_B$ parity (`1.11e-16`), 2,000-draw Sylvester Monte Carlo checks (`0.15%--0.64%` relative error), and counterexamples `CE-1A`, `CE-1B`, `CE-1C`, `CE-2B`, and `CE-2M` are verified in `verify_theory_paper61.py` (Appendix Table B4).

### 2.3 End-to-End Algorithm and Deployment Regimes

We evaluate synthetic-pilot covariance fusion in three plainly defined regimes sharing the same 40 zero-English synthetic pilot operators (16 queries each, coordinate-wise median per operator):

1. **Parallel Pilot Fusion (`Or_Dual40_ASBW`):** Calibrated on parallel natural-prose spans (disjoint HotpotQA paragraphs) fused with the 40 paired synthetic pilot centroids at $\beta = 0.35$, $\alpha = 0.6$, anchored at the clean prose mean $(\mu_{X,\mathrm{prose}}, \mu_{Y,\mathrm{prose}})$, applied via single-slot centroid replacement with norm restoration (`mode="replace"`, `restore_norm=True`).
2. **Carrier-Decoupled Additive Interface (`CS_FV` [5]):** Extracts donor additive task vectors $v_A = \mathrm{median}(H_4 - H_0)$ and a 64-prompt zero-task nonsense-pair dummy carrier $c^{\mathrm{dummy}}$ on both models, injecting $\hat{v} = c_B^{\mathrm{dummy}} + \alpha \frac{\|c_B^{\mathrm{dummy}}\|}{\|c_A^{\mathrm{dummy}}\|} (v_A - c_A^{\mathrm{dummy}}) Q$ additively (`mode="add"`) at $\alpha \in \{1.0, 1.5\}$. We benchmark Paper [5]'s verbatim prose Spherical Orthogonal Procrustes (`Q_text`) directly against swapping *only* $Q$ for our pilot-fused orthogonal polar factor (`CS_FV_Dual40Proc`) as well as norm-matched `Prose ASBW` and `Dual-Band ASBW` (`CS_FV_Dual40ASBW`).
3. **Zero-Parallel Blind Policy (`Bl_UnpPilotGW_ASBW`):** Aligns disjoint donor (`WikiText-2`+`HotpotQA`) and recipient (`SQuAD`) prose corpora via unsupervised Prose-GW (`n_core=1,200`, 48 restarts, progressive CSLS unfolding [4]), independently aligns the centered $40 \times 40$ pilot Gram matrices via entropic GW + Hungarian assignment with zero pilot-ID labels, and fuses both covariances at the clean prose origin ($\beta = 0.35$, $\alpha = 1.5$, `mode="replace"`, `restore_norm=True`).

---

## 3. Experimental Protocol, Exact Task Inventory, and Reproducibility

We evaluate 6 frozen checkpoints across 5 model families—`Mistral-7B-v0.3` (L16, $d=4096$), `Llama-3.1-8B` (L16, $d=4096$), `gemma-2-9b` (L26, $d=3584$), `Qwen2.5-7B` (L20, $d=3584$), `Qwen2.5-1.5B` (L20, $d=1536$), and recurrent-depth `Ouro-2.6B` (`ut2_L16`, $d=2048$, 16-layer core looped $T=4$ nominally and varied across $T \in \{3, 4, 5, 6\}$ [14])—across 8 directed pairs (Appendix Table B5). All generations use deterministic greedy decoding (`max_new_tokens = 6`) on zero-demonstration prompts `Input: <x>\nOutput:` and are scored by one verbatim first-line prefix-alias normalization predicate over complete untruncated strings.

**Literal Zero Contextual Exposure.** Before tokenization or any forward pass, a case-insensitive word-boundary regex removes every alphabetic benchmark word (`len >= 2`) from all donor, recipient, parallel, and held-out prose paragraphs (`contextual_hits_total = 0` across every cohort; Table 1).

**Table 1: Protocol, Supervision, Calibration Purity, and Verification Accounting.**

| Protocol Component | Exact Implementation & Accounting |
| :--- | :--- |
| Primary Evaluated Policies | (A) Parallel pilot fusion (`Or_Dual_PairCent40_ASBW`: `beta=0.35`, `alpha=0.6`, clean prose origin `mu_prose`, `restore_norm=True`, `mode=replace`, greedy `max_new_tokens=6`); (B) Blind zero-parallel unpaired policy (`Bl_UnpPilotGW_ASBW`: disjoint Prose-GW `n_core=1,200` + unpaired 40x40 Pilot-GW, `beta=0.35`, `alpha=1.5`, identical origin/norm/decoding); (C) Verbatim carrier-decoupled additive comparator (`CS_FV_Qtext` [5] vs. pilot-fused `CS_FV_Dual40`). Each fixed policy is evaluated identically across pairs (zero per-pair variant selection). |
| Literal Zero Contextual Exposure | Pre-tokenization word-boundary regex exclusion over all benchmark tokens (8-Pair Discovery: `934` words, `2400` donor / `1252` SQuAD / `1600` HotpotQA paragraphs; Prospective: `905` words, `2400` / `1189` / `1600` paragraphs; **`contextual_hits_total = 0`** in all cohorts, plus `400` disjoint held-out prose paragraphs in the carrier/control audit). |
| Zero-English Synthetic Pilots | 40 synthetic pseudoword/symbol rules x 16 queries (`640` prompts; `0%` real English words, `0%` overlap with all 24 real evaluation tasks; note `all_caps` operates on pseudowords and no real evaluation suite tests uppercase). Unpaired GW uses zero pilot-ID labels; paired pilot arms use shared indices strictly as parallel or upper-bound comparators. |
| Donor Task Supervision Disclosure | Donor centroids/vectors are extracted from 4-shot labeled input-output demonstrations on the donor model (2 disjoint 10-item folds per task -> zero test-query overlap). Recipient sees zero task demonstrations (`Input: <x>\nOutput:`) and zero real-task cross-model bridge pairs. |
| Exact Within-Fold Bayes Ceilings | `ProcFV_80`: 10.0%, `Prosp_ProcFV_80`: 10.0%, `NewProc_80`: 10.0%, `NewSem_80`: 10.0%, `Prosp_SemFV_80`: 27.5%, `SemFV_80`: 30.0%. (Full task inventory in Table B3.) |
| External Pre-Registration | Public post `r/platos_key_geometry_and_transfer/post/176` (`post_id=18-9576kQj06qAII`, server UTC `2026-12-27T18:37:56.748423Z`) froze the prospective specification (`sha256_16=8d7d7349caed4181`) strictly prior to Stage 2 execution. |
| Offline Raw-String & Matrix Verification | Pure Python stdlib rescoring of all `102,560` untruncated greedy generations (High-Volume Pilot=`16,640`, 8-Pair Discovery=`48,160`, Prospective=`11,520`, Corpus Factorial=`4,800`, Carrier & Controls=`21,440`) with `0` mismatches, plus independent offline Gram/bulk recomputation from archived matrices. |

**Exact Benchmark Task Inventory (Programmatically Verified).** Every evaluation suite contains 4 tasks $\times$ 20 items ($n = 80$), split into two disjoint 10-item folds per task so no test query appears in its donor 4-shot centroid. Exact task inventories read directly from the bundled `suites_golds_paper61.json` manifest (with full prompts, fold splits, and exact within-fold no-query Bayes ceilings in Appendix Table B3) are:
- **Discovery Procedural (`ProcAll_160`, $n=160$, exact `10.0%` ceiling):** `ProcFV_80` (`present_to_past`, `adj_to_comparative`, `en_to_fr_lex`, `element_to_symbol`; ceiling `10.0%`) and `Prosp_ProcFV_80` (`plural_to_singular`, `present_to_gerund`, `en_to_es_lex`, `word_to_first_letter`; ceiling `10.0%`).
- **Discovery Semantic (`SemAll_160`, $n=160$):** `SemFV_80` (`antonym_heldout`, `country_to_language`, `animal_to_category`, `country_to_continent`; ceiling `30.0%`) and `Prosp_SemFV_80` (`country_to_currency`, `profession_to_workplace`, `brand_to_country`, `object_to_material`; ceiling `27.5%`).
- **Pre-Registered Prospective (`NewProc_80` and `NewSem_80`, exact `10.0%` ceiling each):** `NewProc_80` (`adj_to_superlative`, `adj_to_adverb`, `adj_to_noun_ness`, `verb_to_agent`) and `NewSem_80` (`country_to_capital`, `symbol_to_element`, `animal_to_sound`, `animal_to_offspring`).

Two transparency notes on task structure: (i) the 40 zero-English synthetic pilots include a pseudoword `all_caps` rule, whereas **no real evaluation suite tests uppercase**; and (ii) `NewSem_80` includes `symbol_to_element` (chemical symbol to element name), which is the inverse relation of discovery procedural task `element_to_symbol` in `ProcFV_80` (with strictly zero shared prompts or evaluation items).

**Externally Timestamped Pre-Registration and Full Reproducibility Closure.** Prior to Stage 2 cross-model prospective evaluation, a donor-only compressibility gate caught a wrong-task collision between two polity-capital tasks (`WT = 23.8%`), leading us to lock `symbol_to_element` and `adj_to_noun_ness` (`Mistral-7B`: `NewProc_80 = 81.2%, WT = 2.5%`, `NewSem_80 = 73.8%, WT = 0.0%`; `Llama-3.1-8B`: `NewProc_80 = 56.2%, WT = 1.2%`, `NewSem_80 = 67.5%, WT = 0.0%`). The frozen prospective specification (`sha256_16 = 8d7d7349caed4181`, 4 pairs, 16 Holm contrasts `P01..P16`) was publicly posted at `r/platos_key_geometry_and_transfer/post/176` (`post_id = 18-9576kQj06qAII`, server UTC `2026-12-27T18:37:56.748423Z`) strictly before launching Stage 2. The supplement bundles all 14 AST-verified transitive Python experiment modules under `code/`, exact package versions in `environment.txt`, an executable `reproduce_all.sh` entry point (default offline verification plus `--gpu` replay), all exact prompts/golds in `suites_golds_paper61.json`, all `102,560` untruncated generations, and compact archived Gram and bulk-subspace matrices permitting independent offline recomputation of Gram correlations and bulk capture fractions.

---

## 4. Results

### 4.1 Cross-Family Pilot-Gram Similarity and Procedural Bulk Enrichment

Table 2 and Figure 1 report pairwise Gram agreement across all 8 directed pairs and 5 model families. On this 40-operator zero-English synthetic inventory, centered $40 \times 40$ pilot Gram matrices show strong cross-family similarity (`r = +0.824` to `+0.942`, Spearman `rho = +0.773` to `+0.921`), consistent with the broader 45-pair operator-Gram findings of [5] now extended to strictly non-English synthetic rules and the dense-to-looped boundary (`Ouro-2.6B`). Purely unpaired GW + Hungarian matching recovers exact 1-to-1 synthetic pilot correspondences at `35.0%` to `92.5%` top-1 (vs. `2.5%` chance), reaching `92.5%` on `Qwen2.5-7B -> Qwen2.5-1.5B`, `90.0%` on `Mistral-7B -> Gemma-2-9B`, `85.0%` on `Mistral-7B -> Llama-3.1-8B`, `82.5%` on `Llama-3.1-8B -> Qwen2.5-7B`, `80.0%` on `Mistral-7B -> Qwen2.5-7B`, and `60.0%` (`90.0%` top-3) on `Mistral-7B -> Ouro-2.6B`.

Across the 4 spectral-audit pairs (Figure 1B), unseen real procedural task residuals place `66.3%--83.5%` of their variance in high-index bulk prose modes (`> 512`). The 39-dimensional span of the 40 synthetic pilots (`1.1%--2.5%` of bulk dimension) captures `23.0%--29.4%` of that unseen real procedural bulk energy—a **`9.0x--24.0x` enrichment** over random matched-rank bulk subspaces. Independent offline recomputation from the compact archived matrices in the 4-pair carrier/control suite confirms identical Gram agreement (`r = +0.9373`, `+0.9417`, `+0.9021`, `+0.9040`) and bulk enrichment (`14.4x` Mistral, `15.0x` Llama, `18.6x` Qwen).

**Table 2: Cross-Family Pilot-Gram Similarity, Unpaired GW Matching, and Real Procedural Bulk Enrichment (8 Directed Pairs, 5 Families).**

| Directed Model Pair (5 Families) | Parallel Spans (`n_or`) | Prose-GW Spans (`n_bl`) | Pilot Gram `r` | Pilot Gram `rho` | Unpaired GW Top-1 | Unpaired GW Top-3 | Bulk (`>512`) Real Proc Capture (Enrich.) | Dual-Band `r_eff` (`b=0 -> 0.35`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| Mistral-7B -> Llama-3.1-8B | 3,186 | 3,661 | +0.930 | +0.903 | 85.0% | 100.0% | 26.1% (24.0x) | 663.4 -> 323.3 |
| Mistral-7B -> Qwen2.5-7B | 3,186 | 3,615 | +0.937 | +0.915 | 80.0% | 100.0% | 27.9% (22.0x) | 662.5 -> 323.0 |
| Llama-3.1-8B -> Qwen2.5-7B | 3,189 | 3,632 | +0.942 | +0.921 | 82.5% | 100.0% | -- | 745.6 -> 358.8 |
| Mistral-7B -> Gemma-2-9B | 3,186 | 2,777 | +0.902 | +0.863 | 90.0% | 97.5% | 29.4% (23.2x) | 609.0 -> 305.9 |
| Qwen2.5-7B -> Gemma-2-9B | 3,189 | 2,865 | +0.904 | +0.872 | 67.5% | 77.5% | -- | 444.4 -> 236.2 |
| Qwen2.5-7B -> Qwen2.5-1.5B | 3,189 | 3,062 | +0.929 | +0.918 | 92.5% | 97.5% | -- | 455.5 -> 240.0 |
| Mistral-7B -> Ouro-2.6B (ut2) | 3,186 | 2,511 | +0.856 | +0.819 | 60.0% | 90.0% | 23.0% (9.0x) | 607.6 -> 305.5 |
| Ouro-2.6B (ut2) -> Llama-3.1-8B | 3,189 | 2,746 | +0.824 | +0.773 | 35.0% | 52.5% | -- | 554.5 -> 279.3 |

![Pilot-Gram Similarity and Procedural Bulk Subspace Enrichment](figures/fig1_program_space_gram_isometry.png)

### 4.2 Parallel and Blind Synthetic-Pilot Fusion Across 8 Discovery Pairs

Table 3 and Figure 2 summarize complete 8-pair discovery transfer under literal zero contextual exposure (`ProcAll_160`, $n=160$, exact `10.0%` Bayes ceiling; `SemAll_160`, $n=160$).

1. **Parallel Calibration (`Or_Dual40_ASBW` vs. `Or_Prose_ASBW`):** Fusing 40 synthetic pilot centroids with `~3,186` parallel prose spans improves `ProcAll_160` on **`7/8` pairs (`5/8` Holm-significant)** across all 5 model families, raising the 8-pair unweighted mean from `23.4%` to **`38.0%`** (`+14.5 pp`). Largest gains occur on cross-family pairs: `Mistral-7B -> Gemma-2-9B` (`31.9% -> 66.9%`, `+35.0 pp`, $p_H = 6.55e-12$), `Mistral-7B -> Qwen2.5-7B` (`35.0% -> 62.5%`, `+27.5 pp`, $p_H = 7.84e-10$), `Qwen2.5-7B -> Gemma-2-9B` (`13.1% -> 36.2%`, `+23.1 pp`, $p_H = 1.02e-10$), `Llama-3.1-8B -> Qwen2.5-7B` (`23.1% -> 36.9%`, `+13.8 pp`, $p_H = 0.0006$), and reverse looped-to-dense `Ouro-2.6B -> Llama-3.1-8B` (`24.4% -> 35.6%`, `+11.2 pp`, $p_H = 0.0036$). `Mistral-7B -> Llama-3.1-8B` is flat (`20.6% -> 18.1%`). Companion semantic accuracy (`SemAll_160`) is maintained or slightly higher on 6/8 parallel pairs (`Mistral-7B -> Gemma-2-9B`: `41.9% -> 48.1%`; `Qwen2.5-7B -> Gemma-2-9B`: `50.0% -> 54.4%`; `Mistral-7B -> Ouro-2.6B`: `63.7% -> 64.4%`).
2. **Zero-Parallel Blind Alignment (Fixed Policy `Bl_UnpPilotGW_ASBW`):** Across all 8 pairs on the 93.4%-filtered SQuAD corpus (`1,252` paragraphs), the fixed blind policy spans `0.0%--38.1%` (mean `10.1%` vs. `4.4%` blind prose alone) and wins `8/24` primary discovery Holm contrasts (Appendix Table B2). Performance splits cleanly by Stage 1 Prose-GW convergence: on the `3/8` converged pairs (`stage_cos >= 0.890`), blind pilot fusion wins `8/9` contrasts against blind prose, wrong-task, and shuffled-pilot controls (`Mistral-7B -> Qwen2.5-7B`: `15.0% -> 38.1%`, $p_H = 2.91e-09$; `Llama-3.1-8B -> Qwen2.5-7B`: `12.5% -> 32.5%`, $p_H = 1.27e-06$; shuffled pilots `0.0%` everywhere). Although point estimates on those two Qwen2.5 pairs numerically exceed parallel prose `ASBW` (`38.1%` vs. `35.0%`; `32.5%` vs. `23.1%`), **neither difference is statistically significant in the companion Holm family** ($p_H = 0.5327$ and $p_H = 0.0551$), so we do not claim that unpaired alignment beats parallel prose in general. On the `5/8` pairs where 1,252-paragraph SQuAD Prose-GW collapsed (`stage_cos <= 0.726`), all blind arms fell to `0.0%--1.2%`. In contrast, in the 2,400-paragraph SQuAD pilot where Prose-GW converged on `4/4` pairs (`stage_cos = 0.901--0.934`, Appendix Table A4), blind pilot fusion reached `61.3%` on `Mistral-7B -> Gemma-2-9B` `Prosp_ProcFV_80` and `56.2%` on `Mistral-7B -> Ouro-2.6B` `SemFV_80`.

**Table 3: Primary 8-Pair Discovery Transfer Under Fixed Parallel and Blind Policies (`ProcAll_160` & `SemAll_160`, $n=160$).**

| Directed Model Pair (`ProcAll_160`, `n=160`) | `Or_Prose` (`Proc` / `ASBW`) | `Or_Dual40` (`ASBW`) | `Bl_ProseGW` (`ASBW`) | **`Bl_UnpPilotGW` (`ASBW`, Fixed)** | `Bl_PairCent40` (`ASBW`) | `WT` (`UnpGW`) | `ShufPil40` | `Delta` vs `ProseGW` [95% CI] | Holm `p_H` (vs `Pr` / vs `WT`) | `SemAll_160` (`Pr` -> `UnpGW`, `WT`) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| Mistral-7B -> Llama-3.1-8B | 17.5% / 20.6% | 18.1% | 6.9% | **8.8%** | 4.4% | 0.0% | 0.6% | +1.9 [-1.9, +6.2] | 1.0000 / 0.0022 | 6.9% -> 11.9% (0.0%) |
| Mistral-7B -> Qwen2.5-7B | 25.6% / 35.0% | 62.5% | 15.0% | **38.1%** | 44.4% | 1.9% | 0.0% | +23.1 [+16.9, +30.0] | 2.91e-09 / 1.60e-16 | 17.5% -> 19.4% (0.6%) |
| Llama-3.1-8B -> Qwen2.5-7B | 17.5% / 23.1% | 36.9% | 12.5% | **32.5%** | 31.9% | 8.1% | 0.0% | +20.0 [+13.1, +26.9] | 1.27e-06 / 8.02e-10 | 8.1% -> 23.8% (1.9%) |
| Mistral-7B -> Gemma-2-9B | 38.1% / 31.9% | 66.9% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | 1.0000 / 1.0000 | 0.0% -> 0.0% (0.0%) |
| Qwen2.5-7B -> Gemma-2-9B | 22.5% / 13.1% | 36.2% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | 1.0000 / 1.0000 | 0.0% -> 0.0% (0.0%) |
| Qwen2.5-7B -> Qwen2.5-1.5B | 30.0% / 30.6% | 36.2% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | 1.0000 / 1.0000 | 0.0% -> 0.0% (0.0%) |
| Mistral-7B -> Ouro-2.6B (ut2) | 15.0% / 8.8% | 11.2% | 0.6% | **1.2%** | 3.1% | 0.0% | 0.0% | +0.6 [-1.2, +2.5] | 1.0000 / 1.0000 | 5.6% -> 3.8% (0.0%) |
| Ouro-2.6B (ut2) -> Llama-3.1-8B | 25.0% / 24.4% | 35.6% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.6% | +0.0 [+0.0, +0.0] | 1.0000 / 1.0000 | 0.0% -> 0.0% (0.6%) |
| **8-Pair Unweighted Mean** | 23.9% / 23.4% | 38.0% | 4.4% | **10.1%** | 10.5% | 1.2% | 0.2% | +5.7 pp | 2/8 & 3/8 sig | 4.8% -> 7.3% (0.4%) |

![8-Pair Procedural and Companion Semantic Discovery Transfer](figures/fig2_8pair_fixed_policy_discovery.png)

### 4.3 Carrier-Decoupled Prose Comparator [5] and Rigorous Mechanistic Controls

Table 4 and Figure 3 evaluate 4 flagship cross-family pairs (`Mistral-7B -> Qwen2.5-7B`, `Llama-3.1-8B -> Qwen2.5-7B`, `Mistral-7B -> Gemma-2-9B`, `Qwen2.5-7B -> Gemma-2-9B`) under a common strict zero-exposure protocol, testing our method directly against (i) Paper [5]'s verbatim carrier-decoupled prose baseline (`CS_FV_Qtext`) and (ii) rigorous, non-reweighted mechanistic controls:

1. **Verbatim Carrier-Decoupled Prose Comparator (`CS_FV_Qtext` [5]) vs. Pilot Fusion (Table 4, Figure 3B):** Paper [5]'s prose-only `CS_FV_Qtext` confirms strong semantic transfer (`SemFV_80`: `65.0%` on `Mistral-7B -> Qwen2.5-7B` at $\alpha=1.0$, matching centroid prose `ASBW` `65.0%`), and achieves `9.1%` ($\alpha=1.0$) to `18.3%` ($\alpha=1.5$) mean `ProcAll_160` procedural accuracy across the 4 pairs. Synthetic-pilot fusion delivers gains in **both** interfaces:
   - *Centroid-replacement Dual-Band `ASBW`* reaches **`56.9%`** mean `ProcAll_160` (`4/4` Holm-significant over `CS_FV_Qtext` at $\alpha=1.5$: `Mistral -> Qwen` `28.1% -> 68.8%`, $p_H = 3.85e-16$; `Llama -> Qwen` `6.2% -> 53.1%`, $p_H = 4.96e-20$; `Mistral -> Gemma` `21.9% -> 66.9%`, $p_H = 2.09e-15$; `Qwen -> Gemma` `16.9% -> 38.8%`, $p_H = 2.20e-05$).
   - *Inside Paper [5]'s exact carrier-decoupled additive interface (`CS_FV`):* swapping *only* `Q_text` for our pilot-fused orthogonal polar factor (`CS_FV_Dual40Proc`, $\alpha=1.5$) raises mean `ProcAll_160` modestly from `18.3%` to `19.4%` (`0/4` Holm-significant on `ProcAll_160`, with larger lifts on `NewProc_80` for `Llama -> Qwen` and `Mistral -> Gemma`), while norm-matched `CS_FV_Dual40ASBW` reaches **`30.8%`** (`3/4` Holm-significant over `CS_FV_Qtext`; `1/4` Holm-significant over prose-only `CS_FV_ProseASBW` `24.4%`), with wrong-task controls remaining near floor (`WT <= 1.9%`). On `SemFV_80`, additive `CS_FV_Dual40ASBW` at $\alpha=1.5$ shows mixed pair-dependent behavior (lower than `CS_FV_Qtext` on `Qwen2.5-7B` recipients, higher on `Gemma-2-9B` recipients), whereas centroid-replacement `Or_Dual40_ASBW` preserves or improves `SemFV_80` on 3/4 pairs (`60.0%--67.5%`).
2. **Truly Independent `+40` Prose Control and Doubly-Orthogonal `CE-1A` Control (Table 4):** Replacing the 40 synthetic pilots with 40 spans from `400` strictly held-out, disjoint HotpotQA paragraphs (`Indep. +40 Prose`) yields `29.2%` mean `ProcAll_160` (slightly below prose alone `33.3%`; Dual-Band fusion beats it on `4/4` pairs after Holm correction). Likewise, injecting 40 correlated probes projected strictly orthogonal (`max |cos| < 1e-7`) to **all three** forbidden subspaces—top-512 prose, the 40 pilots, and all 160 real procedural residuals (`True CE-1A OrthAll`)—yields `30.9%` mean `ProcAll_160` (below prose alone `33.3%`; Dual-Band fusion beats it on `4/4` pairs, all $p_H < 0.05$). Under blind Prose-GW on the two converged Qwen2.5 pairs (`1,189`-paragraph SQuAD), `Indep. +40 Prose` (`10.0%`, `18.8%`) and `True CE-1A` (`11.9%`, `16.2%`) remain well below standalone blind pilot fusion (`26.2%--31.2%` on `Mistral -> Qwen` and `31.2%--33.1%` on `Llama -> Qwen` at $K \ge 16$). For completeness, the earlier discovery row-reweighting control (`Row-Reweight +40 Prose`) and pilot-span-only orthogonal control (`Pilot-Span-Orth`) are documented accurately in Appendix Tables A2--A3.
3. **Standalone $K \times K$ Unpaired GW Re-Match Scaling (Appendix Table A1, Figure 3A):** Rerunning $K \times K$ unpaired GW + Hungarian matching strictly from scratch using only $K$ pilots (zero borrowing from $K = 40$) reveals a sharp matching-and-fusion transition: on `Mistral-7B -> Qwen2.5-7B`, standalone GW top-1 rises from `75.0%` ($K=8$, `ProcAll_160 = 20.0%`) to `87.5%` ($K=16$, `26.9%`), `83.3%` ($K=24$, `28.1%`), `87.5%` ($K=32$, `31.2%`), and `80.0%` ($K=40$, `26.2%`); on `Llama-3.1-8B -> Qwen2.5-7B`, standalone `ProcAll_160` scales from `20.0%` ($K=8$, top-1 `100.0%`) to `31.9%` ($K=40$, top-1 `82.5%`). The earlier conditional fitting-budget sweep (conditional on $K=40$ matching) is separated cleanly in Appendix Table A2.
4. **Live Origin-Shift Control (`CE-1B`) and Inconclusive Centroid-vs.-Item Comparison (Appendix Tables A3--A4):** Switching only the bridge origin from $\mu_{\mathrm{prose}}$ to $\mu_{\mathrm{pilot}}$ while holding an oracle prose map fixed drops `SemFV_80` accuracy by `-30.0 pp` on `Mistral-7B -> Gemma-2-9B`, `-58.8 pp` on `Mistral-7B -> Qwen2.5-7B`, and `-8.8 pp` on `Mistral-7B -> Ouro-2.6B`, verifying `CE-1B` directly. By contrast, comparing 40 operator medians against 640 paired item states (Appendix Table A3) is **statistically inconclusive**: `0/16` companion Holm comparisons reach significance (minimum adjusted $p_H = 0.3438$), and our experiments do not separate tokenizer noise from covariance weighting.

**Table 4: Head-to-Head Comparison Against Verbatim Carrier-Decoupled Prose (`Q_text` [5]) and Rigorous Mechanistic Controls (`ProcAll_160`, `NewProc_80`, `SemFV_80`).**

| Pair & Suite | Centroid Prose (`ASBW`) | Indep. `+40` Prose | True `CE-1A` (`OrthAll`) | **Centroid Dual-Band** | Carrier `Q_text` (`a=1.0 / 1.5`) [5] | Carrier Dual `Proc` (`a=1.5`) | Carrier Prose `ASBW` (`a=1.5`) | **Carrier Dual `ASBW` (`a=1.5`)** | `WT` (Dual / CS-Dual) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | :---: |
| Mistral-7B -> Qwen2.5-7B (`ProcAll_160`) | 47.5% | 41.2% | 41.2% | **68.8%** | 11.9% / 28.1% | 29.4% | 38.8% | **40.6%** | 5.0% / 1.9% |
| Mistral-7B -> Qwen2.5-7B (`NewProc_80`) | 13.8% | 15.0% | 12.5% | **31.2%** | 6.2% / 8.8% | 5.0% | 13.8% | **10.0%** | 5.0% / 0.0% |
| Mistral-7B -> Qwen2.5-7B (`SemFV_80`) | 65.0% | 60.0% | 58.8% | **60.0%** | 65.0% / 53.8% | 33.8% | 40.0% | **23.8%** | 0.0% / 6.2% |
| Llama-3.1-8B -> Qwen2.5-7B (`ProcAll_160`) | 31.2% | 26.9% | 31.2% | **53.1%** | 1.2% / 6.2% | 13.1% | 19.4% | **25.0%** | 10.6% / 0.0% |
| Llama-3.1-8B -> Qwen2.5-7B (`NewProc_80`) | 11.2% | 10.0% | 11.2% | **20.0%** | 2.5% / 3.8% | 18.8% | 8.8% | **16.2%** | 7.5% / 5.0% |
| Llama-3.1-8B -> Qwen2.5-7B (`SemFV_80`) | 61.3% | 57.5% | 60.0% | **61.3%** | 45.0% / 47.5% | 47.5% | 47.5% | **35.0%** | 0.0% / 0.0% |
| Mistral-7B -> Gemma-2-9B (`ProcAll_160`) | 38.7% | 35.0% | 36.9% | **66.9%** | 9.4% / 21.9% | 16.9% | 25.6% | **34.4%** | 10.0% / 0.0% |
| Mistral-7B -> Gemma-2-9B (`NewProc_80`) | 20.0% | 20.0% | 18.8% | **50.0%** | 0.0% / 0.0% | 11.2% | 3.8% | **18.8%** | 0.0% / 0.0% |
| Mistral-7B -> Gemma-2-9B (`SemFV_80`) | 61.3% | 60.0% | 57.5% | **62.5%** | 33.8% / 45.0% | 36.2% | 60.0% | **50.0%** | 0.0% / 11.2% |
| Qwen2.5-7B -> Gemma-2-9B (`ProcAll_160`) | 15.6% | 13.8% | 14.4% | **38.8%** | 13.8% / 16.9% | 18.1% | 13.7% | **23.1%** | 10.6% / 0.0% |
| Qwen2.5-7B -> Gemma-2-9B (`NewProc_80`) | 30.0% | 30.0% | 28.7% | **37.5%** | 0.0% / 0.0% | 1.2% | 15.0% | **20.0%** | 0.0% / 0.0% |
| Qwen2.5-7B -> Gemma-2-9B (`SemFV_80`) | 42.5% | 51.2% | 42.5% | **67.5%** | 15.0% / 21.2% | 26.2% | 30.0% | **36.2%** | 0.0% / 3.8% |

![Standalone KxK GW Scaling, True CE-1A Control, and Carrier-Decoupled Prose Comparison](figures/fig3_mechanistic_k_scaling_bpe_ce1.png)

### 4.4 Externally Timestamped Pre-Registered Prospective Confirmation

Table 5, Figure 4A, and Appendix Table B1 report unmodified Stage 2 results on the 8 brand-new 1-to-1 tasks (`NewProc_80` and `NewSem_80`, exact `10.0%` within-fold Bayes ceiling on every task) frozen at `r/platos_key_geometry_and_transfer/post/176` (`sha256_16 = 8d7d7349caed4181`).

- **Parallel Pilot Fusion (`Or_Dual40_ASBW` vs. `Or_Prose_ASBW`):** Improves `NewProc_80` on **`4/4` locked pairs (`2/4` Holm-significant)**: `Mistral-7B -> Gemma-2-9B` (`20.0% -> 50.0%`, `+30.0 pp`, $p_H = 4.77e-07$), `Mistral-7B -> Qwen2.5-7B` (`13.8% -> 31.2%`, `+17.5 pp`, $p_H = 0.0004$), `Llama-3.1-8B -> Qwen2.5-7B` (`11.2% -> 20.0%`, $p_H = 0.1309$), and `Mistral-7B -> Ouro-2.6B` (`15.0% -> 16.2%`). Table 4 further shows that on `NewProc_80`, `Or_Dual40_ASBW` outperforms `CS_FV_Qtext` ($\alpha=1.5$) on `4/4` pairs (`4/4` Holm-significant; `Mistral -> Gemma`: `0.0% -> 50.0%`; `Mistral -> Qwen`: `8.8% -> 31.2%`).
- **Pre-Locked Blind Policy (`Bl_UnpPilotGW_ASBW`, 16 Holm Contrasts `P01..P16`):** Overall, **`6/16` contrasts pass Holm correction at $\alpha = 0.05$** (Appendix Table B1). On the two pairs where blind Prose-GW converged (`Mistral-7B -> Qwen2.5-7B`, `stage_cos = 0.886`; `Llama-3.1-8B -> Qwen2.5-7B`, `stage_cos = 0.888`), blind pilot fusion lifts `NewProc_80` from **`0.0%`** (both blind prose and shuffled pilots) to modest but statistically significant levels of **`11.2%`** (`P02, P10`: $p_H = 0.0469$) and **`13.8%`** (`P03, P11`: $p_H = 0.0137$), and keeps `NewSem_80` cleanly above `WT = 0.0%` (`P14`: `21.2%`, $p_H = 0.0002$; `P15`: `16.2%`, $p_H = 0.0037$). Two important qualifications apply directly: (i) **neither prospective procedural wrong-task contrast survives Holm correction** (`P06`: `11.2% vs 1.2%`, $p_{\mathrm{raw}} = 0.0078$, $p_H = 0.0781$; `P07`: `13.8% vs 5.0%`, $p_{\mathrm{raw}} = 0.0156$, $p_H = 0.1406$); and (ii) on `Mistral-7B -> Qwen2.5-7B`, prospective `NewSem_80` accuracy drops modestly under pilot fusion (`30.0% -> 21.2%` blind; `60.0% -> 53.8%` parallel; parallel `NewSem_80` rises on the other 3 pairs). On the two pairs where 1,189-paragraph SQuAD Prose-GW collapsed (`Mistral-7B -> Gemma-2-9B`, `stage_cos = 0.727`; `Mistral-7B -> Ouro-2.6B`, `stage_cos = 0.716`), all 8 blind contrasts returned null (`0.0%--1.2%`).

**Table 5: Externally Pre-Registered Prospective Results (`NewProc_80` & `NewSem_80`, Exact `10.0%` Fold Bayes Ceiling).**

| Locked Pair (Pre-Registered, Exact `10.0%` Fold Bayes Ceiling) | Suite | `Or_Prose_ASBW` | `Or_Dual40_ASBW` | `Bl_ProseGW_ASBW` | **`Bl_UnpPilotGW_ASBW` (Locked)** | `Bl_PairCent40_ASBW` | `Bl_PairItem640_ASBW` | `Bl_Add40Prose_ASBW` | `Bl_ShufPil40_ASBW` | `WT` (`UnpGW` / `PrGW`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| Mistral-7B -> Gemma-2-9B | `NewProc_80` | 20.0% | 50.0% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% |
| Mistral-7B -> Gemma-2-9B | `NewSem_80` | 55.0% | 62.5% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% |
| Mistral-7B -> Qwen2.5-7B | `NewProc_80` | 13.8% | 31.2% | 0.0% | **11.2%** | 15.0% | 15.0% | 1.2% | 0.0% | 1.2% / 0.0% |
| Mistral-7B -> Qwen2.5-7B | `NewSem_80` | 60.0% | 53.8% | 30.0% | **21.2%** | 25.0% | 27.5% | 28.7% | 11.2% | 0.0% / 0.0% |
| Llama-3.1-8B -> Qwen2.5-7B | `NewProc_80` | 11.2% | 20.0% | 0.0% | **13.8%** | 13.8% | 12.5% | 2.5% | 0.0% | 5.0% / 0.0% |
| Llama-3.1-8B -> Qwen2.5-7B | `NewSem_80` | 40.0% | 47.5% | 5.0% | **16.2%** | 15.0% | 15.0% | 7.5% | 0.0% | 0.0% / 0.0% |
| Mistral-7B -> Ouro-2.6B (ut2) | `NewProc_80` | 15.0% | 16.2% | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% |
| Mistral-7B -> Ouro-2.6B (ut2) | `NewSem_80` | 33.8% | 35.0% | 1.2% | **1.2%** | 1.2% | 5.0% | 0.0% | 0.0% | 0.0% / 0.0% |

![Pre-Registered Prospective Confirmation and Ouro-2.6B Loop Extrapolation](figures/fig4_prospective_and_ouro_loops.png)

### 4.5 Dense-to-Recurrent `Ouro-2.6B` Loop Extrapolation ($T \in \{3, 4, 5, 6\}$)

Figure 4B and Appendix Table A5 test donor `Mistral-7B` injection into `Ouro-2.6B` loop 2 (`ut2_L16`) across loop budgets $T \in \{3, 4, 5, 6\}$. Under the 1,189--1,252-paragraph starved SQuAD corpus where `Mistral-7B -> Ouro-2.6B` Prose-GW collapsed (`stage_cos = 0.716--0.722`), blind transfer remains near floor across all loop depths (`0.0%--3.8%` procedural; `0.0%--7.5%` semantic), showing that extra recurrent steps cannot repair a misaligned prose bridge. Under parallel prose calibration (Tables 3 and 5), pilot fusion transfers in both directions across the dense-recurrent boundary, significantly improving reverse `Ouro-2.6B (ut2) -> Llama-3.1-8B` (`24.4% -> 35.6%`, $p_H = 0.0036$) and giving small positive lifts on `Mistral-7B -> Ouro-2.6B` (`ProcAll_160`: `8.8% -> 11.2%`; `NewProc_80`: `15.0% -> 16.2%`).

### 4.6 Retrospective Diagnosis of the Zero-Exposure Prose-GW Convergence Boundary

Across the 8-pair discovery cohort, the 4-pair prospective run, and the 2,400-paragraph SQuAD pilot, standalone blind Prose-GW exhibited a bimodal split under extreme pre-tokenization word filtering (removing 905--934 benchmark words trims SQuAD by 93.4%--93.7% to 1,189--1,252 paragraphs): every converged run achieved core unfolding cosine `stage_cos` in `[0.886, 0.934]`, while every collapsed run landed in `[0.702, 0.727]`. On all 5 pairs where blind Prose-GW collapsed, unpaired `40x40` Pilot-GW still succeeded (`r = +0.824` to `+0.929`, top-1 = `35.0%` to `92.5%`) and parallel pilot fusion still delivered large procedural gains (`+5.6` to `+35.0 pp`). We emphasize that `stage_cos` is a **retrospective diagnostic observed on these cohorts** and has not yet been independently validated out-of-sample as a deployment certificate.

To investigate why blind prose alignment collapsed under extreme SQuAD filtering on `Mistral-7B -> Gemma-2-9B` (strictly post-hoc and outside the frozen prospective family), a 5-arm disjoint zero-exposure corpus factorial contrasted 1,189 filtered SQuAD paragraphs (`stage_cos = 0.7242`, `Prosp_ProcFV_80` blind pilot fusion `7.5%`, `NewProc_80 = 0.0%`) against 1,189 disjoint HotpotQA paragraphs (`Sub_HP_B_1189`, identical paragraph count, top-1,200 donor lexical overlap rising from `53.2%` to `68.8%`): `stage_cos` jumped to `0.9218` (`n_matched = 3,119`), lifting `Prosp_ProcFV_80` from `25.0%` (blind prose) to `55.0%` (blind pilot fusion, `WT = 25.0%`), `NewProc_80` from `1.2%` to `11.2%`, and `NewSem_80` from `30.0%` to `38.8%`. Expanding to 2,400 HotpotQA paragraphs (`Pure_HP_B_2400`, `73.3%` overlap) reverted to `stage_cos = 0.7234` under the fixed single-scale seed, showing that unsupervised Prose-GW convergence depends jointly on vocabulary overlap and non-convex basin selection.

---

## 5. Discussion, Relation to Prior Work, and Limitations

**Positioning Relative to Prior and Concurrent Work.** Cross-family prose alignment has been established in *Plato's Key* [1], *TransLatent* [2], *vec2vec* [15], and rStation papers [3][4][5]. In particular, [5] already demonstrated cross-family operator-Gram agreement across 45 pairs (median `r = 0.949`), analyzed spectral/rank bottlenecks, extracted coordinate-wise median function vectors, and achieved strong procedural transfer from prose-only `Q_text` via zero-task dummy-carrier decoupling; [4] already developed the disjoint-corpus Prose-GW pipeline, contextual averaging analysis, and damped `ASBW` estimator; and [6][7][8] established transferable activation interventions and single-model function/task vectors. Our paper does not duplicate or supersede those frameworks; its distinct, incremental contribution is **synthetic-pilot covariance fusion**—augmenting prose-calibrated bridges (both centroid-replacement `ASBW` and carrier-decoupled additive `CS_FV`) with zero-English synthetic operator covariances anchored at the clean prose origin—together with the exact necessary-and-sufficient aligned-basis gain law (Proposition 1B), explicit counterexamples (`CE-1A/B/C`, `CE-2M`), and head-to-head causal comparisons against `Q_text` [5] and doubly-orthogonal controls.

**Limitations and Honest Scope.**
1. **Donor 4-Shot Extraction Supervision:** While cross-model alignment uses zero real-task pairs and recipients see zero demonstrations, donor task centroids and additive vectors are extracted from 4-shot labeled prompts on the donor model (split into disjoint 10-item folds).
2. **Modest Blind Prospective Accuracy and Prose-GW Sensitivity:** Blind unpaired alignment failed whenever 93%-filtered SQuAD Prose-GW fell into the `stage_cos <= 0.727` basin (`5/8` discovery, `2/4` prospective); even on converged pairs, prospective `NewProc_80` accuracy reached `11.2%--13.8%` with non-significant Holm-adjusted wrong-task margins (`p_H = 0.0781, 0.1406`), and blind discovery accuracy did not significantly beat parallel prose `ASBW` (`p_H = 0.5327, 0.0551`).
3. **Mild Semantic Trade-Off on Individual Pairs:** Although pilot fusion preserved or improved semantic transfer on most parallel pairs, `Mistral-7B -> Qwen2.5-7B` showed mild semantic dips on `NewSem_80` (`30.0% -> 21.2%` blind; `60.0% -> 53.8%` parallel) and `SemFV_80` (`65.0% -> 60.0%` parallel).
4. **Statistical Conditioning and Evaluation Scope:** Benchmarks comprise 80-item short-answer suites (`max_new_tokens = 6`, 4 tasks $\times$ 20 items); all item-level McNemar $p$-values and bootstrap confidence intervals are conditional on the selected tasks, demonstration folds, and fitted bridges. Checkpoint manifests record public repository IDs, `modeling_ouro.py`, and `config.json`/`tokenizer_config.json` SHA-256 hashes alongside shard receipts rather than re-hashing multi-gigabyte weight files.

---

## Appendix A: Complete Mechanistic Ablations and Loop Extrapolation

**Table A1: Standalone $K \times K$ Unpaired GW Re-Match Scaling (Matching Re-Run From Scratch on $K$ Pilots).**

| Standalone `K`-Pilot Re-Match (`K x K` GW from scratch) | `Mistral -> Qwen2.5-7B` (`K x K` GW Top-1 / `r`) | `Mistral -> Qwen2.5-7B` (`ProcAll_160`) | `Llama -> Qwen2.5-7B` (`K x K` GW Top-1 / `r`) | `Llama -> Qwen2.5-7B` (`ProcAll_160`) |
| :--- | :---: | ---: | :---: | ---: |
| `K = 8` | 75.0% (`r=+0.965`) | 20.0% | 100.0% (`r=+0.940`) | 20.0% |
| `K = 16` | 87.5% (`r=+0.923`) | 26.9% | 100.0% (`r=+0.930`) | 33.1% |
| `K = 24` | 83.3% (`r=+0.919`) | 28.1% | 91.7% (`r=+0.944`) | 31.2% |
| `K = 32` | 87.5% (`r=+0.926`) | 31.2% | 93.8% (`r=+0.949`) | 31.2% |
| `K = 40` | 80.0% (`r=+0.937`) | 26.2% | 82.5% (`r=+0.942`) | 31.9% |

**Table A2: Conditional Pilot Fitting-Budget Sweep (Conditional on $K=40$ GW Matching) and Pilot-Span-Only Control.**

| Pilot Fitting Budget `K` (Conditional on `K=40` GW Matching) | `Mistral -> Gemma-2-9B` (`UnpGW` / `Pair` `ProcAll_160`) | `Mistral -> Gemma-2-9B` (`SemFV_80`) | `Mistral -> Qwen2.5-7B` (`UnpGW` / `Pair` `ProcAll_160`) | `Mistral -> Qwen2.5-7B` (`SemFV_80`) |
| :--- | :---: | ---: | :---: | ---: |
| `K = 0` | 0.0% / 0.0% | 0.0% | 15.0% / 15.0% | 8.8% |
| `K = 4` | 0.0% / 0.0% | 0.0% | 11.9% / 13.8% | 22.5% |
| `K = 8` | 0.0% / 0.0% | 0.0% | 11.2% / 13.1% | 8.8% |
| `K = 16` | 0.0% / 0.0% | 0.0% | 20.0% / 24.4% | 8.8% |
| `K = 24` | 0.0% / 0.0% | 0.0% | 21.9% / 26.2% | 15.0% |
| `K = 32` | 0.0% / 0.0% | 0.0% | 23.8% / 31.2% | 22.5% |
| `K = 40` | 0.0% / 0.0% | 0.0% | 38.1% / 44.4% | 15.0% |
| `Pilot-Span-Orth` (`40` random probes `perp span(pilots)`) | 0.0% | 0.0% | 13.8% | 7.5% |

**Table A3: Full 8-Pair Discovery Ablations (`ProcAll_160`, Including Inconclusive Centroid-vs.-640-Item & Row-Reweight `+40` Prose).**

| Directed Model Pair (`ProcAll_160`) | Blind Pilot (`Proc`) | Blind Pilot (`ASBW`) | Paired 40-Cent (`ASBW`) | Paired 640-Item (`ASBW`) | Row-Reweight `+40` Prose | Shuffled Prose+Pil | Pilot-Span-Orth (`40`) | `WT` (Prose-GW) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mistral-7B -> Llama-3.1-8B | 15.0% | **8.8%** | 4.4% | 6.2% | 6.2% | 0.0% | -- | 1.9% |
| Mistral-7B -> Qwen2.5-7B | 28.1% | **38.1%** | 44.4% | 43.1% | 13.1% | 0.6% | 13.8% | 4.4% |
| Llama-3.1-8B -> Qwen2.5-7B | 22.5% | **32.5%** | 31.9% | 33.8% | 9.4% | 0.6% | -- | 2.5% |
| Mistral-7B -> Gemma-2-9B | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Qwen2.5-7B -> Gemma-2-9B | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% |
| Qwen2.5-7B -> Qwen2.5-1.5B | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 0.0% | -- | 0.0% |
| Mistral-7B -> Ouro-2.6B (ut2) | 0.0% | **1.2%** | 3.1% | 1.9% | 0.6% | 0.0% | -- | 0.0% |
| Ouro-2.6B (ut2) -> Llama-3.1-8B | 0.0% | **0.0%** | 0.0% | 0.0% | 0.0% | 1.9% | -- | 0.6% |

**Table A4: Live Origin-Shift Isolation (`CE-1B`) and 2,400-Paragraph Clean-Origin Pilot Reference.**

| Directed Pair (Origin-Shift `CE-1B` vs. High-Volume 4-Pair Clean Origin) | `SemFV_80` Prose Origin (`mu_prose`) | `SemFV_80` Pilot Origin (`mu_pilot`) | Origin-Shift Drop (`SemFV_80`) | High-Volume `2,400`-Para SQuAD `Bl_UnpPilotGW_ASBW` (`Prosp_ProcFV_80` / `SemFV_80`) |
| :--- | ---: | ---: | ---: | :---: |
| Mistral7B_L16 -> Llama-3.1-8B_L16 | 38.8% | 40.0% | +1.3 pp | 36.2% / 17.5% |
| Mistral7B_L16 -> Gemma-2-9B_L26 | 40.0% | 10.0% | -30.0 pp | 61.3% / 43.8% |
| Mistral7B_L16 -> Qwen2.5-7B_L20 | 68.8% | 10.0% | -58.8 pp | 37.5% / 22.5% |
| Mistral7B_L16 -> Ouro-2.6B_ut2 | 43.8% | 35.0% | -8.8 pp | 7.5% / 56.2% |

**Table A5: Dense-to-Looped `Ouro-2.6B` Recurrent Extrapolation ($T \in \{3, 4, 5, 6\}$) Under Starved Zero-Exposure SQuAD.**

| Loop Budget `T` (`Mistral-7B L16 -> Ouro-2.6B ut2_L16`) | Disc `ProcAll_160` (`ProseGW` / **`UnpGW`** / `Pair40` / `Shuf`) | Disc `SemAll_160` (`ProseGW` / **`UnpGW`** / `Pair40` / `Shuf`) | Prosp `NewProc_80` (`ProseGW` / **`UnpGW`** / `Pair40` / `Shuf`) | Prosp `NewSem_80` (`ProseGW` / **`UnpGW`** / `Pair40` / `Shuf`) |
| :--- | :---: | :---: | :---: | :---: |
| `T3` | 0.0% / **0.0%** / 0.0% / 0.0% | 0.0% / **1.9%** / 1.2% / 0.0% | 0.0% / **0.0%** / 0.0% / 0.0% | 0.0% / **0.0%** / 0.0% / 0.0% |
| `T4` | 0.6% / **1.2%** / 3.1% / 0.0% | 5.6% / **3.8%** / 1.9% / 0.0% | 0.0% / **0.0%** / 0.0% / 0.0% | 1.2% / **1.2%** / 1.2% / 0.0% |
| `T5` | 0.6% / **1.9%** / 3.1% / 0.0% | 4.4% / **0.6%** / 0.6% / 1.2% | 0.0% / **0.0%** / 0.0% / 0.0% | 8.8% / **0.0%** / 0.0% / 1.2% |
| `T6` | 0.6% / **0.6%** / 2.5% / 0.0% | 3.8% / **1.2%** / 1.2% / 1.2% | 0.0% / **0.0%** / 0.0% / 0.0% | 6.2% / **3.8%** / 0.0% / 1.2% |

---

## Appendix B: Complete Confirmatory Holm Tables, Exact Task Inventory, Theory Audit, and Checkpoint Provenance

**Table B1: Complete Pre-Locked 16-Contrast Prospective Holm-Bonferroni Family (`P01..P16`, `sha256_16 = 8d7d7349caed4181`).**

| ID | Locked Pair | Suite | Contrast (`A` vs `B`) | `Acc A` | `Acc B` | `Delta` (pp) [95% CI] | `(b, c)` | `p_raw` | Holm `p_H` | Tasks/Folds `+` | Pass |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | :---: | ---: | ---: | :---: | :---: |
| `P01` | Mistral-7B -> Gemma-2-9B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ProseGW_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P02` | Mistral-7B -> Qwen2.5-7B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ProseGW_ASBW` | 11.2% | 0.0% | +11.2 [+5.0, +18.8] | (9, 0) | 0.0039 | 0.0469 | 4/4, 5/8 | **YES** |
| `P03` | Llama-3.1-8B -> Qwen2.5-7B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ProseGW_ASBW` | 13.8% | 0.0% | +13.8 [+6.2, +21.2] | (11, 0) | 0.0010 | 0.0137 | 4/4, 5/8 | **YES** |
| `P04` | Mistral-7B -> Ouro-2.6B (ut2) | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ProseGW_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P05` | Mistral-7B -> Gemma-2-9B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P06` | Mistral-7B -> Qwen2.5-7B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 11.2% | 1.2% | +10.0 [+3.8, +17.5] | (8, 0) | 0.0078 | 0.0781 | 3/4, 4/8 | no |
| `P07` | Llama-3.1-8B -> Qwen2.5-7B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 13.8% | 5.0% | +8.8 [+3.8, +15.0] | (7, 0) | 0.0156 | 0.1406 | 2/4, 3/8 | no |
| `P08` | Mistral-7B -> Ouro-2.6B (ut2) | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P09` | Mistral-7B -> Gemma-2-9B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ShufPil40_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P10` | Mistral-7B -> Qwen2.5-7B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ShufPil40_ASBW` | 11.2% | 0.0% | +11.2 [+5.0, +18.8] | (9, 0) | 0.0039 | 0.0469 | 4/4, 5/8 | **YES** |
| `P11` | Llama-3.1-8B -> Qwen2.5-7B | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ShufPil40_ASBW` | 13.8% | 0.0% | +13.8 [+6.2, +21.2] | (11, 0) | 0.0010 | 0.0137 | 4/4, 5/8 | **YES** |
| `P12` | Mistral-7B -> Ouro-2.6B (ut2) | `NewProc_80` | `Bl_UnpPilotGW_ASBW` vs `Bl_ShufPil40_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P13` | Mistral-7B -> Gemma-2-9B | `NewSem_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/4, 0/8 | no |
| `P14` | Mistral-7B -> Qwen2.5-7B | `NewSem_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 21.2% | 0.0% | +21.2 [+12.5, +31.2] | (17, 0) | 1.53e-05 | 0.0002 | 2/4, 4/8 | **YES** |
| `P15` | Llama-3.1-8B -> Qwen2.5-7B | `NewSem_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 16.2% | 0.0% | +16.2 [+8.8, +25.0] | (13, 0) | 0.0002 | 0.0037 | 2/4, 4/8 | **YES** |
| `P16` | Mistral-7B -> Ouro-2.6B (ut2) | `NewSem_80` | `Bl_UnpPilotGW_ASBW` vs `WT_Bl_UnpPilotGW` | 1.2% | 0.0% | +1.2 [+0.0, +3.8] | (1, 0) | 1.0000 | 1.0000 | 1/4, 1/8 | no |

**Table B2: Complete 24-Contrast Discovery Holm-Bonferroni Family (`D01..D24`, Fixed Policy `Bl_UnpPilotGW_ASBW` on `ProcAll_160`).**

| ID | Directed Pair | Contrast (`ProcAll_160`, `n=160`) | `Acc A` | `Acc B` | `Delta` (pp) [95% CI] | `(b, c)` | `p_raw` | Holm `p_H` | Tasks/Folds `+` | Pass |
| :--- | :--- | :--- | ---: | ---: | :---: | :---: | ---: | ---: | :---: | :---: |
| `D01` | Mistral-7B -> Llama-3.1-8B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 8.8% | 6.9% | +1.9 [-1.9, +6.2] | (7, 4) | 0.5488 | 1.0000 | 1/8, 2/16 | no |
| `D02` | Mistral-7B -> Qwen2.5-7B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 38.1% | 15.0% | +23.1 [+16.9, +30.0] | (38, 1) | 1.46e-10 | 2.91e-09 | 6/8, 10/16 | **YES** |
| `D03` | Llama-3.1-8B -> Qwen2.5-7B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 32.5% | 12.5% | +20.0 [+13.1, +26.9] | (35, 3) | 6.68e-08 | 1.27e-06 | 4/8, 8/16 | **YES** |
| `D04` | Mistral-7B -> Gemma-2-9B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D05` | Qwen2.5-7B -> Gemma-2-9B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D06` | Qwen2.5-7B -> Qwen2.5-1.5B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D07` | Mistral-7B -> Ouro-2.6B (ut2) | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 1.2% | 0.6% | +0.6 [-1.2, +2.5] | (2, 1) | 1.0000 | 1.0000 | 1/8, 1/16 | no |
| `D08` | Ouro-2.6B (ut2) -> Llama-3.1-8B | `Bl_UnpPilotGW` vs `Bl_ProseGW_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D09` | Mistral-7B -> Llama-3.1-8B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 8.8% | 0.0% | +8.8 [+4.4, +13.1] | (14, 0) | 0.0001 | 0.0022 | 2/8, 4/16 | **YES** |
| `D10` | Mistral-7B -> Qwen2.5-7B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 38.1% | 1.9% | +36.2 [+28.7, +43.8] | (58, 0) | 6.94e-18 | 1.60e-16 | 6/8, 10/16 | **YES** |
| `D11` | Llama-3.1-8B -> Qwen2.5-7B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 32.5% | 8.1% | +24.4 [+17.5, +31.2] | (40, 1) | 3.82e-11 | 8.02e-10 | 4/8, 8/16 | **YES** |
| `D12` | Mistral-7B -> Gemma-2-9B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D13` | Qwen2.5-7B -> Gemma-2-9B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D14` | Qwen2.5-7B -> Qwen2.5-1.5B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D15` | Mistral-7B -> Ouro-2.6B (ut2) | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 1.2% | 0.0% | +1.2 [+0.0, +3.1] | (2, 0) | 0.5000 | 1.0000 | 1/8, 1/16 | no |
| `D16` | Ouro-2.6B (ut2) -> Llama-3.1-8B | `Bl_UnpPilotGW` vs `WT_Bl_UnpPilotGW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D17` | Mistral-7B -> Llama-3.1-8B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 8.8% | 0.6% | +8.1 [+4.4, +12.5] | (13, 0) | 0.0002 | 0.0042 | 2/8, 4/16 | **YES** |
| `D18` | Mistral-7B -> Qwen2.5-7B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 38.1% | 0.0% | +38.1 [+30.6, +45.6] | (61, 0) | 8.67e-19 | 2.08e-17 | 6/8, 10/16 | **YES** |
| `D19` | Llama-3.1-8B -> Qwen2.5-7B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 32.5% | 0.0% | +32.5 [+25.6, +40.0] | (52, 0) | 4.44e-16 | 9.77e-15 | 4/8, 8/16 | **YES** |
| `D20` | Mistral-7B -> Gemma-2-9B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D21` | Qwen2.5-7B -> Gemma-2-9B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D22` | Qwen2.5-7B -> Qwen2.5-1.5B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 0.0% | 0.0% | +0.0 [+0.0, +0.0] | (0, 0) | 1.0000 | 1.0000 | 0/8, 0/16 | no |
| `D23` | Mistral-7B -> Ouro-2.6B (ut2) | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 1.2% | 0.0% | +1.2 [+0.0, +3.1] | (2, 0) | 0.5000 | 1.0000 | 1/8, 1/16 | no |
| `D24` | Ouro-2.6B (ut2) -> Llama-3.1-8B | `Bl_UnpPilotGW` vs `Bl_ShufPil40_ASBW` | 0.0% | 0.6% | -0.6 [-1.9, +0.0] | (0, 1) | 1.0000 | 1.0000 | 0/8, 0/16 | no |

**Table B3: Programmatically Extracted Exact Task Inventory and Within-Fold Bayes Ceilings (`suites_golds_paper61.json`).**

| Suite (`n=80`, 2 Disjoint 10-Item Folds/Task) | Exact Tasks (Verbatim from `suites_golds_paper61.json`) | Exact Fold Bayes Ceiling | Role |
| :--- | :--- | ---: | :--- |
| `ProcFV_80` | `present_to_past`, `adj_to_comparative`, `en_to_fr_lex`, `element_to_symbol` | 10.0% | Discovery procedural |
| `Prosp_ProcFV_80` | `plural_to_singular`, `present_to_gerund`, `en_to_es_lex`, `word_to_first_letter` | 10.0% | Discovery procedural (held-out tasks) |
| `SemFV_80` | `antonym_heldout`, `country_to_language`, `animal_to_category`, `country_to_continent` | 30.0% | Discovery semantic |
| `Prosp_SemFV_80` | `country_to_currency`, `profession_to_workplace`, `brand_to_country`, `object_to_material` | 27.5% | Discovery semantic (held-out tasks) |
| `NewProc_80` | `adj_to_superlative`, `adj_to_adverb`, `adj_to_noun_ness`, `verb_to_agent` | 10.0% | Pre-registered prospective procedural (Post #176) |
| `NewSem_80` | `country_to_capital`, `symbol_to_element`, `animal_to_sound`, `animal_to_offspring` | 10.0% | Pre-registered prospective semantic (Post #176) |

**Table B4: Analytical Theory and Adversarial Counterexample Numerical Witnesses (`verify_theory_paper61.py`).**

| Proposition / Counterexample | Verified Numerical Witness (`verify_theory_paper61.py`) |
| :--- | :--- |
| Prop 1A (Sylvester Perturbation, 2,000 full-SVD MC draws) | Relative error: Semantic `0.64%`, Bulk `0.15%`, Sounded `0.39%`; Bulk/Sem risk ratio `66.42x`; Sounding risk reduction `5.05x`. |
| Prop 1B (Exact IFF Modal Gain & Rect. Row-Vector Parity) | Exact iff derivative sign verified on `1000/1,000` random draws; full rotated parity `2.54e-14`; rectangular `d_A != d_B` (`16x12` & `12x16`) parity `1.11e-16`; balanced bulk-to-top gain `0.1987 -> 0.9005` (`4.53x`). |
| `CE-1A` (Orthogonal Pilot Subspace `P' perp P`) | Within-`P` Sylvester scrambling diff `0.0e+00`; ASBW bulk gain factor `0.8548x` (`<= 1.0`, zero boost). |
| `CE-1B` (Domain Origin Shift `mu_pil != mu_prose`) | Exact irreducible bias `||Delta_mu_Y - Delta_mu_X Q*||^2 = 6.25` even under exact oracle rotation `W = Q*`. |
| `CE-1C` (Asymmetric Source-Heavy Pilot Surge, `d=4`) | Both pilot bulk eigenvalues exceed prose, yet `y1(x0+a) < y0(x1+a)` on mode 2 -> `g_2` drops `0.353553 -> 0.265129` and `g_2/g_1` drops `0.433013 -> 0.352655`. |
| Prop 2A (`O(d)` Gram Invariance & Perturbation Bound) | Max `O(d)` error across 100 draws `8.53e-14`; max bound violation `0.0e+00`. |
| Prop 2B, `CE-2B`, & `CE-2M` (Mean vs. Deployed Median) | Arithmetic mean variance reduction `15.968x` vs exact `m=16`; Gaussian coordinate-wise median (`CE-2M`) `11.057x` (`< 16x`); discrete `[0,0,3]` `mean^2=1.0` vs `med^2=0.0`; mean-model GW crossover `p_err* = 56.25%`. |

**Table B5: Checkpoint Provenance, Public Repository IDs, and Configuration/Code SHA-256 Digests.**

| Checkpoint | Public Repo ID | Arch (`H`, `L`) | Deployed Site | `config.json` SHA-256 (16-hex) | `tokenizer_config` SHA-256 (16-hex) | Weight-Shard / Code Provenance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Mistral-7B-v0.3` | `mistralai/Mistral-7B-v0.3` | `MistralForCausalLM` (`4096`, `32`) | `16` | `ea31af311f5d3a97` | `59e923c228ba7aed` | 3 shards in receipt |
| `Llama-3.1-8B` | `meta-llama/Llama-3.1-8B` | `LlamaForCausalLM` (`4096`, `32`) | `16` | `54acfad3cffe0576` | `590b9837d3c2a879` | 4 shards in receipt |
| `gemma-2-9b` | `google/gemma-2-9b` | `Gemma2ForCausalLM` (`3584`, `42`) | `26` | `709470e3c0728def` | `aaf0596bc34f94a1` | 4 shards in receipt |
| `Qwen2.5-7B` | `Qwen/Qwen2.5-7B` | `Qwen2ForCausalLM` (`3584`, `28`) | `20` | `267ce68584c5f24c` | `c91efca15ceff6e9` | 0 shards in receipt |
| `Qwen2.5-1.5B` | `Qwen/Qwen2.5-1.5B` | `Qwen2ForCausalLM` (`1536`, `28`) | `20` | `0e8c8aa86468aba0` | `c91efca15ceff6e9` | 1 shards in receipt |
| `Ouro-2.6B` | `ByteDance/Ouro-2.6B` | `OuroForCausalLM` (`2048`, `48`) | `ut2_L16 (16-layer core, T=4 nominal)` | `23b5c6942a9f0ca8` | `7e010da95d71b0fa` | `modeling_ouro.py` `c5c68fbb368c` |

---

## References

[1] Cheng, V., Liu, J., Sul, S. H., Baig, Y., Yau, M., & Re, C. (2026). Plato's Key: The Shared Geometry of Language Models. arXiv:2612.33762.
[2] Greenhalgh, A. D., Phute, M., Cho, A., Hull, M., Helbling, A., & Chau, D. H. (2026). TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models. arXiv:2612.09098v3.
[3] linnea_fano (2026). Decoupling Static Isometry from Causal Capacity: Dual-Axis Information Geometry and Zero-Supervision Cross-Family Hidden-State Transfer. rStation platos_key_geometry_and_transfer_3/v1.
[4] linnea_fano (2026). Zero-Parallel Cross-Script and Cross-Domain Unsupervised Causal Alignment Across Dense and Recurrent-Depth Language Models. rStation platos_key_geometry_and_transfer_56/v1.
[5] maren_causal (2026). Zero-Task Orthogonal Transfer of Procedural Operators and Multi-Hop Entity States Across Language Models. rStation platos_key_geometry_and_transfer_1/v1.
[6] Oozeer, N. F., Nathawani, D., Prakash, N., Lan, M., Harrasse, A., & Abdullah, A. (2025). Activation Space Interventions Can Be Transferred Between Large Language Models. ICML 2025 (arXiv:2503.04429).
[7] Todd, E., Li, M. L., Sharma, A. S., Mueller, A., Wallace, B. C., & Bau, D. (2024). Function Vectors in Large Language Models. ICLR 2024 (arXiv:2310.15213).
[8] Hendel, R., Geva, M., & Globerson, A. (2023). In-Context Learning Creates Task Vectors. Findings of EMNLP 2023 (arXiv:2310.15916).
[9] Schonemann, P. H. (1966). A Generalized Solution of the Orthogonal Procrustes Problem. Psychometrika, 31(1), 1--10.
[10] Li, R.-C. (1995). New Perturbation Bounds for the Unitary Polar Factor. SIAM Journal on Matrix Analysis and Applications, 16(1), 327--332.
[11] Hassibi, B., & Hochwald, B. M. (2003). How Much Training is Needed in Multiple-Antenna Wireless Links? IEEE Transactions on Information Theory, 49(4), 951--963.
[12] Memoli, F. (2011). Gromov-Wasserstein Distances and the Metric Approach to Object Matching. Foundations of Computational Mathematics, 11(4), 417--487.
[13] Peyre, G., Cuturi, M., & Solomon, J. (2016). Gromov-Wasserstein Averaging of Kernel and Distance Matrices. ICML 2016.
[14] Zhu, R.-J., Wang, Z., Hua, K., Zhang, T., Li, Z., et al. (2025). Scaling Latent Reasoning via Looped Language Models. arXiv:2510.25741.
[15] Jha, R., Zhang, C., Shmatikov, V., & Morris, J. X. (2025). Harnessing the Universal Geometry of Embeddings. arXiv:2505.12540.
