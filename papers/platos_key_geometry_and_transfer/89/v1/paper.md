# Architecture-Dependent Mid-to-Late KV Localization and Single-Slot Continuous Write-Back for Active Cross-Architecture Conditioning Across Prefix Eviction

## 1. Introduction

Zero-training cross-architecture key-value (KV) cache transfer has recently shown that independently pretrained Transformers can share passive document memories without shared weights, shared tokenizers, or task-labeled supervision [1], [2], [3]. Recent work has also begun exploring heterogeneous split-document latent composition [4] and inter-document context compilation across dense and looped models [5]. However, an important operational regime for memory-constrained multi-agent serving remains open: *when a frozen recipient Transformer actively prefills a new document $P_2$ conditioned on a foreign donor's relayed KV cache of $P_1$, can a single training-free Layer-$L \to$ Layer-$0$ write-back slot preserve the resolved cross-document state across forced physical eviction of $P_1$, and can that evicted cache be relayed onward to a third heterogeneous architecture?*

Two empirical bottlenecks govern this prefix-eviction regime. First, **passive independent caching fails under cross-document binding**. When prefix $P_1$ defines an entity-to-attribute map and $P_2$ introduces an anaphoric reference back to $P_1$, independently encoding $P_1$ and $P_2$ before concatenating caches—or combining single-document output logits through coordinate-free product-of-experts decoding—collapses near chance. Active causal prefill of $P_2$ conditioned on Model $A$'s relayed KV cache of $P_1$ overcomes this barrier without task labels.

Second, active cross-document prefill exhibits a sharp **readout-vs.-eviction drop**. During single-pass causal prefill of $P_2$ conditioned on $P_1$, the recipient resolves the bound entity at its output unembedding head ($W_U$). Yet if $P_1$ is subsequently evicted from KV memory—a standard constraint in long-horizon agent serving [6]—downstream question answering degrades sharply (`NoWB_P1Evict`), dropping to $0.0\%$ across all tested cross-architecture chains. Even though the bound entity is readable by $W_U$ at the trigger slot, downstream retrieval heads cannot reliably read it once $P_1$ is deleted.

We study **single-slot Layer-$L \to$ Layer-$0$ write-back** executed before physical $P_1$ eviction, comparing continuous temperature-controlled simplex projection (`SoftSimp`, $e_{\mathrm{fb}} = \mathrm{RMS}(\mathrm{softmax}(\ell / \tau)\, W_E)$ [7]), literal discrete 1-token write-back (`Hard1Tok`), a pre-registered scaled-ridge linear projection (`Ridge005_RMS`), and a follow-up source-pinned implementation of official `LatentMAS` linear realignment [8], [9]. Across `Mistral-7B-v0.3`, `Qwen2.5-7B-Instruct`, and `Llama-3.1-8B`, single-slot write-back restores post-eviction retrieval natively and across heterogeneous 2- and 3-model chains, strongly outperforming both linear ridge comparators. At the same time, **discrete `Hard1Tok` matches or slightly exceeds `SoftSimp` on all single-target binding and multi-model relay tasks**, while continuous write-back uniquely enables non-discrete $K \to 1$ folding on multi-candidate tasks (`Dual60`: $21.7\%$ vs. $0.0\%$ `BOTH`-solved on `Qwen2.5-7B-Instruct`). Finally, complete necessity (`Zero`) and sufficiency (`KeepOnly`) ablations across all three families show **architecture-dependent mid-to-late KV localization** rather than a universal late-only mechanism: `Qwen2.5-7B-Instruct` exhibits a sharp late-layer necessity and sufficiency dissociation (native and cross-model), whereas `Mistral-7B-v0.3` and `Llama-3.1-8B` draw substantially on both middle and late layers.

Our main contributions are fourfold:
1. **Active Cross-Architecture Conditioning Across Forced Prefix Eviction & 3-Model Handoffs:** Combining unlabeled `WikiText-2` transport (`IsoRelay-B2 + MD-Eq` [2], strictly affine at inference) with a single write-back step before deleting $P_1$ significantly outperforms passive concatenation (`IndepConcat`), coordinate-free logit product-of-experts (`CoordFree_LogitPoE`), `WrongP1`, and `NoWB_P1Evict` on untouched binding (`Fresh_Anaphora6_60`) and disjoint real Wikipedia counterfactual bundles (`Fresh_WikiLink4_CF_60`, $0.0\%$ stale), enabling zero-text 2-model (`Qwen[Evict] -> Llama`: $55.0\%$ vs. $0.0\%$) and 3-model (`Mistral -> Qwen[Evict] -> Llama`: $20.0\%$ vs. $0.0\%$ `Full_NoEvict` and $0.0\%$ `NoWB`) evicted-memory chains.
2. **Simplex & Hard-Token Write-Back vs. Linear Realignment (`Ridge005_RMS` & Official `LatentMAS`):** Both `SoftSimp` and `Hard1Tok` decisively outperform our pre-registered `Ridge005_RMS` baseline and a follow-up source-pinned Official `LatentMAS` ($\lambda = 10^{-5} I$, mean vocabulary-row norm [9]) across all three model families and cross-model relays (`+15.0` to `+81.7` pp over Official `LatentMAS` across all 7 evaluated arms), while transparently establishing `Hard1Tok` parity/slight edge on single-target tasks.
3. **Architecture-Dependent Mid-to-Late Causal Localization:** Complete `Zero` and `KeepOnly` layer-band ablations across all three model families, live `eager` attention telemetry on Qwen ($4.9\times$–$7.4\times$ late-layer surge), and KV value-cosine alignment ($0.057 \to 0.800$ vs. $0.103$ Official `LatentMAS`) isolate sharp late-layer dependence in `Qwen2.5-7B-Instruct` contrasted with distributed middle-plus-late contributions in `Mistral-7B-v0.3` and `Llama-3.1-8B`.
4. **Real-Wikipedia Retained-Cache Reduction & Empirical $K \to 1$ Continuous Folding:** On disjoint real Wikipedia counterfactual bundles with identical trigger suffixes across all arms, single-slot write-back under $P_1$ eviction reaches $46.7\%$ cross-model (`51.7%` native) counterfactual year accuracy while reducing literal retained `DynamicCache` size by $22.8\%$ (`18.78 -> 14.49 MB`, distinct from peak memory or end-to-end serving latency). On unresolved $K=2$ candidate tasks (`Fresh_DualSuperpos_60`), continuous 1-slot folding (`ContFold_1Slot`) outperforms the `Hard1Tok_1Slot` write-back procedure natively on `Qwen2.5-7B-Instruct` ($21.7\%$ vs. $0.0\%$ `BOTH`, $p_H = 1.22 \times 10^{-3}$), while we explicitly account for the retained $P_2$ cache, contextualized slot processing, $K$ probe passes, and the strictly stronger uniform-source and constant-query conditions needed for a universal codebook-agnostic 1-token Shannon cap (Proposition 3B).

---

## 2. Related Work

**Latent Feedback and Continuous Thought.** *Coconut* [10] feeds top-layer hidden states back into Layer $0$ as continuous thoughts via multi-stage supervised fine-tuning. *Soft Thinking* [7] introduces training-free probability-weighted mixtures of token embeddings (`softmax(logits / tau) @ W_E`) for single-model Chain-of-Thought reasoning, without studying forced prefix eviction, cross-architecture KV transport, or multi-model evicted-memory handoffs. *LatentMAS* [8], [9] projects top hidden states back into input embedding space via a closed-form linear matrix $W_a = (W_U^\top W_U + \lambda I)^{-1} W_U^\top W_E$ rescaled to mean input-embedding row norm ($\lambda = 10^{-5}$ in the official repository [9]) for same-architecture collaboration. We evaluate both our pre-registered `Ridge005_RMS` variant and the exact source-pinned official `LatentMAS` matrix [9] under forced prefix eviction and cross-model noise.

**KV-Cache Consolidation, Prefill Notes, and Prefix Eviction.** *Bottlenecked Transformers* [11] train a Cache Processor module to periodically rewrite KV caches. *Models Take Notes at Prefill* [12] (notably Section 3) demonstrates that single-model Transformers memoize field-conditioned conclusions onto downstream aggregator/delimiter positions in middle and late layers during prefill, which concentrated late-layer *read heads* then retrieve additively at decode time; our work complements this single-model analysis by forcing physical deletion of a foreign donor prefix, testing an added Layer-$L \to$ Layer-$0$ write-back slot across three architectures, and auditing cross-family mid-vs.-late differences under eviction. In agentic serving, *Penelope* [6] motivates workloads where early prefixes must be evicted while suffixes remain active.

**Cross-Architecture Latent Composition and KV Transport.** *Cache-to-Cache (C2C)* [13] trains neural projectors/gates to fuse KV caches across architectures, and *HeteroFold* [3] studies prefill-free cross-family KV sharing for passive transfer. Within this benchmark ecosystem, *Split-Brain Cross-Architecture Latent Composition* [4] established zero-label multi-donor latent synthesis across heterogeneous checkpoints with early-port sensitivity and attention redirection, *Inter-Document Context Compilation* [5] characterized multi-hop context compilation and cross-model portability across dense and looped Transformers (localizing compilation to early-mid depth in Qwen3/Llama), and prior KV-transport studies established multi-hop holonomy bounds [14], rectangular Procrustes risk laws [15], pre-RoPE multi-depth per-head Bures–Wasserstein equalization (`MD-Eq`) [1], and disjoint-block isometric transport (`IsoRelay-B2`) [2]. Holding `IsoRelay-B2 + MD-Eq` fixed as an unlabeled transport substrate, our distinct contribution combines active cross-architecture conditioning with **forced physical prefix eviction**, **added single-slot write-back interventions** (comparing `SoftSimp`, `Hard1Tok`, `Ridge005_RMS`, and official `LatentMAS`), **cross-family mid-to-late ablation profiling**, and **subsequent heterogeneous 2- and 3-model evicted-memory handoffs**.

---

## 3. Analytical Framework: Idealized Models and Channel-Scope Boundaries

We state three stylized analytical models motivating (i) readout-vs.-eviction misalignment, (ii) simplex denoising versus linear ridge projection $W_a$, and (iii) the distinction between an idealized uncontextualized linear-superposition reference (Proposition 3A) and a universal codebook-agnostic 1-token Shannon/Pigeonhole bound (Proposition 3B). All numerical checks and counterexamples (`CE-1A`, `CE-2A`, `CE-3A`–`CE-3D`) run in float64 in `verify_track84_theory.py` and `verify_track84_prop3b_appendix.py`; we strictly separate these stylized models from the live contextualized Transformer channels evaluated in Section 5.

### 3.1 Unlabeled Transport and Write-Back Operators
Donor Model $A$ encodes prefix $P_1$ into pre-RoPE body KV states $K_A^{\mathrm{pre}}(P_1), V_A(P_1)$ (using a recipient-native calibration-mean pos-0 sink anchor extracted under uniform `"Passage:\n{txt}\n\n"` framing [1]). Using strictly unlabeled `WikiText-2` prose passages character-end aligned across tokenizers, we fit `IsoRelay-B2` followed by `MD-Eq` (fitting `K` and `V` ridge regularizers separately with offline singular-value-clipped $\sigma_{\max}=2.5$ per-head Bures–Wasserstein recoloring folded into one float32 linear map per recipient layer [2]); because clipping occurs solely offline during fitting, the deployed transport $\mathcal{T}_{A \to B}$ is strictly **affine at inference**.

Recipient Model $B$ performs **active causal prefill** of $P_2$ conditioned on $\tilde{C}_B(P_1) = \mathcal{T}_{A \to B}(C_A(P_1))$, yielding pre-RoPE KV states $C_B(P_2 \mid \tilde{C}_B(P_1))$, final-position top hidden state $h_L \in \mathbb{R}^d$, and logits $\ell = W_U h_L \in \mathbb{R}^V$. Before physically deleting $\tilde{C}_B(P_1)$, we compute one write-back vector $e_{\mathrm{fb}} \in \mathbb{R}^d$ (with vocabulary coordinate RMS $r_E = \sqrt{\mathbb{E}[W_{E,ij}^2]}$ and mean vocabulary row L2 norm $\bar{r}_E = \mathbb{E}_v[\|W_E[v]\|_2]$):
- **`SoftSimp` ($\tau = 0.5$):** $e_{\mathrm{soft}} = \mathrm{RMS}_{r_E}(\mathrm{softmax}(\ell / \tau)\, W_E)$.
- **`Hard1Tok` (1-slot discrete):** $e_{\mathrm{hard}} = W_E[\arg\max_v \ell_v]$.
- **`Ridge005_RMS` (pre-registered ridge variant):** $W_a^{(0.05)} = (W_U^\top W_U + \lambda_0 I)^{-1} W_U^\top W_E$ with $\lambda_0 = 0.05\,\mathrm{tr}(W_U^\top W_U)/d$, $e_{\mathrm{r05}} = \mathrm{RMS}_{r_E}(h_L W_a^{(0.05)})$.
- **`Official_LatentMAS` (follow-up source-pinned comparator [9]):** $W_a^{(\mathrm{off})} = (W_U^\top W_U + 10^{-5} I)^{-1} W_U^\top W_E$, $e_{\mathrm{off}} = \bar{r}_E \frac{h_L W_a^{(\mathrm{off})}}{\|h_L W_a^{(\mathrm{off})}\|_2}$ (matching `_build_latent_realign_matrix` and `_apply_latent_realignment` in `Gen-Verse/LatentMAS/models.py`).

One forward pass feeds $e_{\mathrm{fb}}$ into Layer $0$ conditioned on $[\tilde{C}_B(P_1), C_B(P_2)]$, appending one contextualized multilayer KV slot $c_{\mathrm{wb}}$. Prefix $\tilde{C}_B(P_1)$ is then physically deleted, leaving $[C_B(P_2), c_{\mathrm{wb}}]$ for downstream answering.

### 3.2 Stylized Analytical Models and Counterexamples

**Proposition 1 (Idealized Predictive-vs.-Content Misalignment Model).** *In an idealized space $\mathbb{R}^d$ with orthogonal $M$-dimensional subspaces $U_{\mathrm{pred}}$ (read by $W_U = U_{\mathrm{pred}}$) and $U_{\mathrm{mem}}$ ($U_{\mathrm{pred}} U_{\mathrm{mem}}^\top = 0$), let a contextual encoder map $W_E[v] \mapsto U_{\mathrm{mem}}[v]$. For a trigger state $h_{\mathrm{trig}} = s\,u_{\mathrm{pred}, v^*} + \varepsilon\,u_{\mathrm{mem}, v^*}$ ($s \gg \varepsilon > 0$): (1) $W_U h_{\mathrm{trig}}$ recovers $v^*$ with $100\%$ accuracy while direct $U_{\mathrm{mem}}$ cosine is $\varepsilon / \sqrt{s^2+\varepsilon^2} \to 0$; (2) feeding $e_{\mathrm{soft}} = \mathrm{softmax}(W_U h_{\mathrm{trig}}/\tau)W_E$ into Layer $0$ lifts $U_{\mathrm{mem}}$ alignment to $1 - O(e^{-s/\tau})$ and drives a sharp attention surge; and (3) **Counterexample `CE-1A`:** non-negligible $\varepsilon = 0.35$ allows clean echo readout (`100%`) without write-back, which relay noise degrades (`58.0%`) while leaving write-back intact (`100.0%`).*

In our float64 check ($d=32, M=6, s=4, \varepsilon=0.15, \tau=0.5$), alignment jumps $0.0375 \to 1.0000$ and slot attention rises $13.3\times$ ($5.49\% \to 73.19\%$). Proposition 1 is strictly a stylized motivation: on live nonlinear Transformers (Section 5.2), layer-band ablations zero Keys and Values jointly and reveal architecture-dependent mid-vs.-late profiles rather than a single universal rotation layer.

**Proposition 2 (Nonlinear Simplex Denoising vs. Linear Projection $W_a$).** *Let $h_L = s\,u_{v^*} + z_{\mathrm{rel}}$ combine signal with cross-model relay noise $z_{\mathrm{rel}}$ staying below logit margin $\Delta$. Linear projection $h_L W_a$ propagates $z_{\mathrm{rel}} W_a$ linearly into Layer $0$, whereas `SoftSimp` ($\tau > 0$) suppresses off-target noise as $O(V e^{-\Delta/\tau})$ inside the embedding convex hull. **Counterexample `CE-2A` (Margin Flip):** When relay noise flips the argmax ($\Delta < 0$), sharp simplex write-back locks onto the wrong token (cosine $-0.0216$), so write-back amplifies positive margins without repairing sign-flipped errors.*

In our float64 check ($V=512, d=64$, $200$ trials), target cosine is $1.0000$ (`SoftSimp`) vs. $0.7744$ (`Ridge005_RMS`).

**Proposition 3A (Idealized Uncontextualized Superposition Reference & Live-Channel Scope).** *In an idealized uncontextualized single-vector model where $K \ge 2$ candidate tokens $S = \{v_1, \dots, v_K\}$ remain equiprobable, an uncoded RMS-matched mixture $e_{\mathrm{fold}} = \mathrm{RMS}(\frac{1}{K}\sum_{j=1}^K e_{v_j})$ over unit vectors with maximum coherence $\mu_E < 1/(K-1)$ satisfies*
$$\langle e_{\mathrm{fold}}, e_{v_j} \rangle \ge \frac{1 - (K-1)\mu_E}{\sqrt{K + K(K-1)\mu_E}} = \Theta\!\left(\frac{1}{\sqrt{K}}\right) \quad \forall j \in \{1,\dots,K\},$$
*retaining linear alignment to all $K$ branches (checked in float64 at $V=512, d=128$: minimum cosine $1.0000 \to 0.7028 \to 0.5391 \to 0.4353$ for $K=1..4$) with an inverted-U full-vocabulary temperature curve (`CE-3A`: $0\%$ at $\tau=0.05$, $100\%$ at $\tau=2.0$, $0\%$ at $\tau=8.0$) and exact fixed-support equivalence between RMS-matched power weighting $p_i^q$ and temperature-$(1/q)$ softmax (`CE-3B`, max diff $8.33 \times 10^{-17}$).*

*Explicit Live-Channel Accounting:* Unlike this uncontextualized single-vector reference, our live `Fresh_DualSuperpos_60` and `Fresh_TriSuperpos_50` benchmarks do **not** restrict the model to one isolated embedding: the recipient retains the entire conditioned $P_2$ cache, passes `Hard1Tok_1Slot` through all Transformer layers while attending to $[P_1, P_2]$ (producing a contextualized multilayer KV slot), and executes $K$ parallel probe passes before writing `ContFold_1Slot`. Consequently, the $0.0\%$ `BOTH` score of `Hard1Tok_1Slot` vs. $21.7\%$ for `ContFold_1Slot` in Section 5.4 is an **empirical comparison between those two write-back procedures on the retained-$P_2$ Transformer channel**, not an experimentally established uncontextualized 1-token capacity limit.

**Proposition 3B (Uniform-Source & Constant-Query Requirements for a Universal 1-Token Cap; `CE-3C`, `CE-3D`).** *Any universal codebook-agnostic 1-token discrete cap allowing arbitrary encoders $\phi$ and query-conditioned decoders $\psi(z, q)$ requires three strict conditions verified in `verify_track84_prop3b_appendix.py`:*
1. ***Constant Instance-Independent Queries (`CE-3C`):** Under elimination queries revealing $v_1$ to ask for $v_2$, transmitting $z = (v_1 + v_2) \bmod M$ uses only $\log_2 M$ bits and achieves $100\%$ joint recovery even when $\binom{M}{2} > |\mathcal{V}|$ (verified at $M=1000$ vs. $|\mathcal{V}|=152{,}064$); on $M=6$, a 15-codeword tuple table also yields $100\%$ joint recovery.*
2. ***Uniform Product Source Exceeding $|\mathcal{V}|$ (`CE-3D`):** When $(W_1,\dots,W_K)$ is drawn from a **uniform product distribution** over $\mathcal{U}_1 \times \dots \times \mathcal{U}_K$ with $\prod_{r=1}^K M_r > |\mathcal{V}|$ and constant queries $q_1,\dots,q_K$, every deterministic or randomized 1-token channel obeys $\mathbb{P}[\forall r,\, \hat{W}_r = W_r] \le |\mathcal{V}| / \prod_{r=1}^K M_r$ (verified on $|\mathcal{V}|=8, M_1=M_2=4 \implies \text{cap}=0.5000$). Crucially, entropy $H(W) > \log_2 |\mathcal{V}|$ alone does **not** imply this bound without uniformity: in `CE-3D` ($16$ tuples with probabilities $(0.4, 0.04, \dots, 0.04)$), $H = 3.315 > \log_2 8 = 3.0$ bits, yet $8$ codewords cover probability $0.68 > 8/16 = 0.50$.*

Because our $M = 6$ benchmarks (`Dual60`: $3.91$ bits; `Tri50`: $4.32$ bits $\ll \log_2 |\mathcal{V}|$) use elimination queries and a retained-$P_2$ contextualized channel, Section 5.4 demonstrates a **procedure-specific empirical gain** of `ContFold_1Slot` over `Hard1Tok_1Slot`, not a universal Shannon-cap violation.

---

## 4. Experimental Protocol & Prospective Pre-Registration

### 4.1 Frozen Checkpoints and Unlabeled Calibration
We evaluate three heterogeneous open-weight decoder families: `Mistral-7B-v0.3` ($32$L, $8$ KV heads, $\theta=10^6$), `Qwen2.5-7B-Instruct` ($28$L, $4$ KV heads, $\theta=10^6$), and `Llama-3.1-8B` ($32$L, $8$ KV heads, $\theta=5\times 10^5$); programmatic `config.json` fields and digests appear in Appendix Table A1. All cross-architecture transport maps (`IsoRelay-B2` with $G=14$ blocks into Qwen and $G=16$ blocks into Llama, plus `MD-Eq` with auxiliary PCA cap $1024$) are fitted strictly on `300` train and `40` validation unlabeled `WikiText-2` paragraphs (`31,973` / `4,229` aligned tokens for `(Mistral, Qwen)` and `31,092` / `4,084` for `(Mistral, Qwen, Llama)`, zero task labels). All active prefills execute under default `sdpa` attention; live `eager` attention telemetry (`Suite 1B`, $N=30$) is evaluated on saved SDPA caches with item-level `eager == sdpa` agreement checks.

### 4.2 Untouched Stage-2 Benchmarks (`0% dataset_v2`)
All primary results come from four strictly untouched, zero-duplicate benchmarks generated deterministically by `build_track84_stage2_manifest.py` (`manifest_sha256 = a8898e1750d8a5bd0fa15737b807a82ab80e565fd3c162739d4059559e13d983`):
1. **`Fresh_Anaphora6_60` ($N=60$, seed `9101`):** Prefix $P_1$ maps $6$ observatories (`Northern`..`Coastal`) to $6$ distinct cities; $P_2$ launches a fresh codename (`Operation Aldebaran`..`Operation Norma`, disjoint from all pilots) at one observatory without naming its city. The eviction trigger appends `"(City where {mission} was launched:"` (`0` tokens emitted). We also evaluate **Coordinate-Free Logit Product-of-Experts (`CoordFree_LogitPoE_6Choice`)**, summing $\log p_{\mathrm{Mistral}}(c \mid P_1, Q) + \log p_{\mathrm{Qwen}}(c \mid P_2, Q)$ over the $6$ cities with zero hidden-state transfer.
2. **`Fresh_WikiLink4_CF_60` ($N=60$, seed `9102`, Real Wikipedia):** Real HotpotQA validation bridge pairs (`SF1 -> SF2`) where $P_1$ is `SF1` and $P_2$ bundles $4$ distinct Wikipedia `SF2` entries (`[1]..[4]`) whose unique historical years are shifted to counterfactual 4-digit years (`0%` stale). Verified to have `0` HotpotQA ID overlap and `0` bridge-title overlap with all prior draws plus `0` exact passage overlap with `WikiText-2`. Every arm shares the identical $P_2$ trigger suffix `"(Document 2 entry number matching Document 1: ["` before answering 4-way `LinkAcc` ($25\%$ chance) and counterfactual 4-digit `YearCF` queries.
3. **`Fresh_DualSuperpos_60` ($N=60$, seed `9103`) & `Fresh_TriSuperpos_50` ($N=50$, seed `9104`):** $P_2$ assigns $K=2$ or $K=3$ joint candidate observatories. Autonomous $K \to 1$ folding runs $K$ parallel probe passes conditioned on $[P_1, P_2]$, computes $e_{\mathrm{fold}} = \mathrm{RMS}(\frac{1}{K}\sum_{j=1}^K \mathrm{softmax}(\ell_j/0.5) W_E)$, appends one contextualized KV slot, and physically deletes $P_1$ while retaining $P_2$. Downstream elimination queries eliminate $K-1$ cities and ask for the remaining candidate; we score exact `BOTH`-solved ($K=2$) and `>= 2/3` ($K=3$) against `Hard1Tok_1Slot` and $2\times$–$3\times$-slot `Hard2Tok_2Slot`/`Hard3Tok_3Slot`.

### 4.3 Public Cryptographic Pre-Registration, Follow-Up Audit, & Verification
Prior to GPU inference on the untouched splits, we publicly pre-registered the manifest SHA-256, all seven standalone AST-closed script SHA-256 digests, and a single global confirmatory family of $M = 20$ paired hypotheses (`H01..H20`, Holm–Bonferroni $\alpha = 0.05$, exact two-sided McNemar for binary endpoints, two-sided paired Wilcoxon for continuous attention, 10,000-resample paired bootstrap 95% CIs, seed `2026`) on `r/platos_key_geometry_and_transfer` (Post #277, `post_id=vfpgtVbAuGoWv6p_`, `2026-12-31T15:50:23Z`; plus zero-math host-RAM management comment `EQloW8KKKkmC59R7` at `16:17:49Z`, archived verbatim in `supplement/data/preregistration_record.json`). PyTorch-free `verify_track84_stage2.py` independently rescores all **9,670** archived pre-registered raw greedy generations with **0 mismatches** and confirms **19/20** global Holm–Bonferroni passes (Appendix Table A2). To evaluate the exact released `LatentMAS` matrix ($\lambda = 10^{-5} I$, mean vocabulary-row norm [9]) alongside our pre-registered `Ridge005_RMS` arm without altering any pre-registered script, we additionally ran `exp141c_official_latentmas_comparator.py` on the identical frozen manifest (`5/5` exact raw-string parity with `exp141a` on `Native_SoftSimp`, **660** additional raw strings independently rescored with **0 mismatches** by `verify_track84_exp141c.py`, reported explicitly outside the $M=20$ confirmatory family in Appendix Table A3b).

---

## 5. Results

### 5.1 Active Cross-Architecture Conditioning & Single-Slot Write-Back (`Fresh_Anaphora6_60`)

Table 1 and Figure 1 summarize active composition and prefix-eviction write-back on `Fresh_Anaphora6_60` ($N=60$):
- **Active Causal Composition vs. Passive Concatenation & Coordinate-Free Logit-PoE:** Natively, `Native_Full` reaches $100.0\%$ SubEM versus $16.7\%$ for `Native_IndepConcat` ($+83.3$ pp, $p_H = 3.55 \times 10^{-14}$). Cross-model (`Mistral -> Qwen`), `Cross_Causal_Full` reaches $33.3\%$ SubEM ($31.9\%$ F1), decisively outperforming `Cross_IndepConcat` ($8.3\%$, $+25.0$ pp, $p_H = 3.66 \times 10^{-4}$), `CoordFree_LogitPoE_6Choice` ($11.7\%$, $+21.7$ pp, $p_H = 2.93 \times 10^{-2}$), `Cross_WrongP1_Full` ($0.0\%$, $+33.3$ pp, $p_H = 2.29 \times 10^{-5}$), `A_Only_RelayedP1` ($6.7\%$), and `B_Only_P2` ($0.0\%$).
- **Eviction Drop, Linear Realignment Baselines, & Practical `Hard1Tok` Comparison:** Although trigger prefill resolves the target at `lm_head` at $100.0\%$ natively and $36.7\%$ cross-model, deleting $P_1$ collapses downstream QA to $38.3\%$ natively and $0.0\%$ cross-model (`NoWB_P1Evict`). Appending one `SoftSimp` slot ($\tau=0.5$) restores accuracy to **$98.3\%$ natively** ($+60.0$ pp over `NoWB`, $p_H = 4.95 \times 10^{-10}$) and **$31.7\%$ cross-model** ($+31.7$ pp over `NoWB = 0.0%` and `WrongP1_SoftSimp = 0.0%`, $p_H = 3.43 \times 10^{-5}$). Both linear ridge comparators fail sharply: pre-registered `Ridge005_RMS` achieves only $43.3\%$ native ($+55.0$ pp gap, $p_H = 3.49 \times 10^{-9}$) and $0.0\%$ cross-model ($p_H = 3.43 \times 10^{-5}$), and the follow-up source-pinned **`Official_LatentMAS` ($\lambda=10^{-5} I$, mean row-norm [9])** performs even slightly lower at **$40.0\%$ native** ($+58.3$ pp gap, follow-up exact McNemar $p = 5.82 \times 10^{-11}$, `35` vs. `0`) and **$0.0\%$ cross-model** ($p = 3.81 \times 10^{-6}$). A Qwen Native $2 \times 2$ (`regularization` $\times$ `norm`) decomposition confirms insensitivity across linear choices (`1e-5 + MeanNorm`: $40.0\%$, `1e-5 + RMS`: $40.0\%$, `0.05tr/d + MeanNorm`: $45.0\%$, `0.05tr/d + RMS`: $43.3\%$). Importantly, on this single-target task, **discrete 1-token `Hard1Tok` matches `SoftSimp` natively ($98.3\%$ vs. $98.3\%$) and slightly edges it cross-model ($36.7\%$ vs. $31.7\%$)**—showing that for single-target eviction, hard-token write-back is already a strong practical baseline while `SoftSimp` provides a continuous temperature frontier ($36.7\%$ at $\tau=0.1$ down to $0.0\%$ at $\tau=5.0$, Figure 1B) and enables multi-branch folding (Section 5.4).

| Regime | Condition | Prefix $P_1$ Retained? | EM | F1 | SubEM |
|---|---|---|---:|---:|---:|
| Active Composition (Untriggered) | `Native_Full` / `Native_IndepConcat` | Yes / Passive Concat | 100.0% / 16.7% | 100.0% / 16.7% | 100.0% / 16.7% |
| Active Composition (Untriggered) | `Cross_Causal_Full` / `Cross_IndepConcat` | Relayed M→Q / Passive | 31.7% / 8.3% | 31.9% / 8.3% | 33.3% / 8.3% |
| Active Composition (Untriggered) | `Cross_WrongP1_Full` | Yes (Wrong $P_1$) | 0.0% | 0.0% | 0.0% |
| Single-Doc / Opposing School | `CoordFree_LogitPoE_6Choice` | Split ($P_1$ M, $P_2$ Q) | 11.7% | 11.7% | 11.7% |
| Single-Doc / Opposing School | `A_Only_RelayedP1` / `B_Only_P2` | Single doc only | 3.3% / 0.0% | 3.6% / 0.0% | 6.7% / 0.0% |
| Prefix Evicted (Native Qwen) | `Native_NoWB_P1Evict` | No (Evicted) | 38.3% | 38.3% | 38.3% |
| Prefix Evicted (Native Qwen) | `Native_Ridge005_RMS` / `Official_LatentMAS`* | No (+1 linear $W_a$) | 43.3% / 40.0% | 43.3% / 40.0% | 43.3% / 40.0% |
| Prefix Evicted (Native Qwen) | `Native_Hard1Tok_P1Evict` | No (+1 Hard tok) | **98.3%** | **98.3%** | **98.3%** |
| Prefix Evicted (Native Qwen) | `Native_SoftSimp_P1Evict` | No (+1 SoftSimp) | **98.3%** | **98.3%** | **98.3%** |
| Prefix Evicted (Cross M→Q) | `Cross_NoWB_P1Evict` | No (Evicted) | 0.0% | 0.0% | 0.0% |
| Prefix Evicted (Cross M→Q) | `Cross_Ridge005_RMS` / `Official_LatentMAS`* | No (+1 linear $W_a$) | 0.0% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% |
| Prefix Evicted (Cross M→Q) | `Cross_Hard1Tok_P1Evict` | No (+1 Hard tok) | **36.7%** | **36.7%** | **36.7%** |
| Prefix Evicted (Cross M→Q) | `Cross_SoftSimp_P1Evict` | No (+1 SoftSimp) | 31.7% | 31.7% | 31.7% |
| Prefix Evicted (Cross M→Q) | `Cross_WrongP1_SoftSimp_P1Evict` | No (Wrong $P_1$) | 0.0% | 0.0% | 0.0% |

*Table 1: Active composition and single-slot prefix-eviction write-back on untouched `Fresh_Anaphora6_60` ($N=60$). Trigger `lm_head` top-1 city accuracy is $100.0\%$ natively and $36.7\%$ cross-model. \*Follow-up source-pinned Official `LatentMAS` ($\lambda=10^{-5} I$, mean row-norm, `exp141c`) evaluated outside the $M=20$ pre-registered Holm family.*

![Active causal composition and prefix-eviction write-back accuracy with cross-model simplex temperature curve on Fresh_Anaphora6_60](supplement/figures/fig1_active_writeback_and_temp.png)
*Figure 1: (A) Active composition and 1-slot write-back across physical $P_1$ eviction on `Fresh_Anaphora6_60` ($N=60$, exact asymmetric Wilson score 95% confidence intervals). Both `Hard1Tok` and `SoftSimp` sharply outperform `NoWB`, `Ridge005_RMS`, and source-pinned Official `LatentMAS` (`LatMAS*`). (B) Cross-model (`Mistral -> Qwen`) `SoftSimp` accuracy decays monotonically with write-back temperature $\tau$.*

---

### 5.2 Architecture-Dependent Mid-to-Late Causal Localization

Complete `Zero-Band` (necessity) and `KeepOnly-Band` (sufficiency) ablations across all three model families—combined with live `eager` attention telemetry and KV Value cosines on Qwen—reveal **architecture-dependent contributions across middle and late layers** rather than a single universal late-only mechanism (Table 2, Figure 2):
1. **Sharp Late-Layer Dissociation on `Qwen2.5-7B-Instruct` (Native & Cross M→Q, $N=60$):** On Qwen Native (`Intact SoftSimp = 98.3%`, `NoWB = 38.3%`), zeroing `Early L0–8` ($96.7\%$) or `Mid L9–18` ($91.7\%$) leaves accuracy nearly intact, whereas zeroing `Late L19–27` collapses accuracy to $35.0\%$ ($-63.3$ pp, $p_H = 1.38 \times 10^{-10}$, matching `NoWB`). Conversely, `KeepOnly_Late` preserves **$96.7\%$** versus `KeepOnly_Early = 36.7%` ($+60.0$ pp, $p_H = 4.95 \times 10^{-10}$) and `KeepOnly_Mid = 40.0%`. Cross-model (`Mistral -> Qwen`), the Qwen dissociation is binary: `KeepOnly_Early = 0.0%`, `KeepOnly_Mid = 0.0%`, and `Zero_Late = 0.0%`, whereas `Zero_Early = 33.3%`, `Zero_Mid = 31.7%`, and **`KeepOnly_Late = 31.7%`**.
2. **Distributed Middle-Plus-Late Contributions on `Mistral-7B-v0.3` and `Llama-3.1-8B` ($N=60$):** Reporting the full `Zero-Band` and `KeepOnly` profiles directly falsifies late-only necessity outside Qwen. On `Mistral-7B-v0.3` (`Intact = 83.3%`, `NoWB = 48.3%`), *both* `KeepOnly_Mid` ($85.0\%$, $+36.7$ pp over `NoWB`, exploratory exact McNemar $p = 4.77 \times 10^{-7}$) and `KeepOnly_Late` ($93.3\%$, $+51.7$ pp over `KeepOnly_Early = 41.7%`, $p = 9.31 \times 10^{-10}$) preserve or exceed intact accuracy, while `Zero_Late` stays at $61.7\%$ (and `Zero_Early = 96.7%` even improves over intact). On `Llama-3.1-8B` (`Intact = 90.0%`, `NoWB = 15.0%`), `Zero_Late` remains at **$56.7\%$**, retaining $25$ successes lost by `NoWB` with $0$ reverse discordances (exploratory exact $p = 5.96 \times 10^{-8}$), `KeepOnly_Mid` already reaches $48.3\%$, and `KeepOnly_Late` ($78.3\%$) loses $7$ intact successes with $0$ compensating gains (unadjusted $p = 0.0156$). Thus, while early layers (`KeepOnly_Early`) consistently contribute least across all three architectures, middle layers carry substantial causal signal in Mistral and Llama whereas Qwen concentrates utility sharply in late layers.
3. **Qwen Live `eager` Attention Shifts ($N=30$) & Value Alignment ($N=60$):** On Qwen, live `eager` attention (`30/30` item parity on `Native_SoftSimp`, `Cross_NoWB`, `Cross_SoftSimp`; `27/30` on `Native_NoWB`) surges $7.4\times$ natively ($1.223\% \to 9.011\%$, $p_H = 2.25 \times 10^{-5}$) and $4.9\times$ cross-model ($1.681\% \to 8.302\%$, $p_H = 3.18 \times 10^{-5}$) in `Late L19–27`, while dropping in `Early L0–8` ($1.072\% \to 0.236\%$ native; $1.110\% \to 0.433\%$ cross; Figure 2B). Character-offset-verified KV Value cosine between the write-back slot and the native $P_1$ city token in `Late L19–27` rises from `0.057` (`Trig_NoWB`), `0.154` (`Ridge005_RMS`), and **`0.103` (`Official_LatentMAS`*, `exp141c`)** to **`0.800` (`SoftSimp_WB`, $p = 1.63 \times 10^{-11}$, Figure 2C)**. Crucially, we distinguish localizing the added slot's usefulness from isolating content storage versus attention routing: because our layer-band ablations zero Keys and Values *jointly*, and high Value cosine also occurs in `Early L0–8` (`0.837`) where `KeepOnly_Early` fails, these measurements localize *where* the added slot drives retrieval without isolating routing from value storage.

| Recipient / Regime | Intact WB | NoWB | Zero Early | Zero Mid | Zero Late | KeepOnly Early | KeepOnly Mid | KeepOnly Late |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-7B Native | 98.3% | 38.3% | 96.7% | 91.7% | **35.0%** | 36.7% | 40.0% | **96.7%** |
| Cross M→Q (Qwen) | 31.7% | 0.0% | 33.3% | 31.7% | **0.0%** | 0.0% | 0.0% | **31.7%** |
| Mistral-7B Native | 83.3% | 48.3% | 96.7% | 88.3% | 61.7% | 41.7% | **85.0%** | **93.3%** |
| Llama-3.1-8B Native | 90.0% | 15.0% | 95.0% | 81.7% | **56.7%** | 16.7% | 48.3% | **78.3%** |

*Table 2: Complete joint K+V layer-band necessity (`Zero`) and sufficiency (`KeepOnly`) ablations across all three model families and Cross M→Q on `Fresh_Anaphora6_60` ($N=60$, SubEM). Qwen exhibits sharp late-only dissociation, whereas Mistral and Llama exhibit distributed middle-plus-late contributions. Qwen live `eager` attention ($N=30$) on last slot (`Early/Mid/Late`): Native NoWB `1.07/0.70/1.22%` → SoftSimp `0.24/1.72/9.01%`; Cross NoWB `1.11/0.98/1.68%` → SoftSimp `0.43/2.07/8.30%`. Qwen Value cosine (`Early/Mid/Late`, $N=60$): NoWB `0.015/0.073/0.057`, Ridge005 `0.119/0.121/0.154`, Official LatentMAS* `0.103/0.106/0.103`, SoftSimp `0.837/0.451/0.800`.*

![Three-panel architecture-dependent localization showing complete KeepOnly and Zero-Late profiles across three families, Qwen live eager attention surge, and Value alignment](supplement/figures/fig2_late_layer_mechanism.png)
*Figure 2: Architecture-dependent localization and alignment: (A) `KeepOnly Early/Mid/Late` alongside `Zero Late (K+V)` across all three model families and Cross M→Q, showing sharp late-only dependence on Qwen versus distributed mid-plus-late contributions on Mistral and Llama; (B) Qwen live `eager` query attention ($N=30$); (C) Qwen Value-vector cosine to the native $P_1$ city token (`SoftSimp` $0.800$ vs. `Official LatMAS*` $0.103$ and `Ridge005_RMS` $0.154$ in `Late L19–27`, $N=60$).*

---

### 5.3 Real-Wikipedia Counterfactual Consolidation & Retained-Cache Compression

On strictly disjoint real Wikipedia multi-hop bundles (`Fresh_WikiLink4_CF_60`, $N=60$, $0.0\%$ stale parametric leakage across all arms, identical $P_2$ suffix throughout; Table 3, Figure 3):
- **Active Cross-Model Document Linking (`LinkAcc`, $25\%$ chance):** `Cross_Causal_Full` achieves **$88.3\%$** versus $26.7\%$ for `Cross_IndepConcat` ($+61.7$ pp, $p_H = 2.62 \times 10^{-10}$), $33.3\%$ for `Cross_WrongP1_Full`, $26.7\%$ for `A_Only`, and $23.3\%$ for `B_Only` (native: `Native_Full = 98.3%`, `Native_SoftSimp_P1Evict = 100.0%`).
- **Counterfactual Year Consolidation Under Physical $P_1$ Eviction (`YearCF`):** Physically evicting $P_1$ with one `SoftSimp` slot achieves **$46.7\%$ cross-model** (`86.7% LinkAcc`; `Hard1Tok = 45.0%`) and **$51.7\%$ natively** (`100.0% LinkAcc`; `Hard1Tok = 51.7%`), decisively beating `Cross_IndepConcat` ($13.3\%$, $+33.3$ pp, $p_H = 2.29 \times 10^{-5}$), `Cross_WrongP1_SoftSimp_Evict` ($23.3\%$, $+23.3$ pp, $p_H = 1.56 \times 10^{-3}$), `Cross_Ridge005_RMS` ($31.7\%$), follow-up **`Cross_Official_LatentMAS`*** ($31.7\%$, exact paired $p = 0.0117$; native $36.7\%$, $p = 0.0039$), `Cross_NoWB_P1Evict` ($35.0\%$, secondary $p = 0.0391$), `B_Only` ($26.7\%$), and `A_Only` ($0.0\%$).
- **Error-Taxonomy Decomposition of the Eviction Surplus Over `Full`:** Because `SoftSimp_P1Evict` also exceeds full-context retention (`Cross_Causal_Full = 21.7%`, secondary $p = 6.10 \times 10^{-5}$; `Native_Full = 21.7%`) by $+25.0$ to $+30.0$ pp, an item-level audit of all $60$ raw `year_raw` outputs separates two causes: (i) $50/60$ real Wikipedia `SF1` prefixes contain competing historical 4-digit years, inducing $15$ literal `P1`-year copy errors natively ($13$ cross-model) under `Full` (`18.0%` on those $50$ items vs. $40.0\%$ on the $10$ year-free prefixes), which drop to **$0$** upon evicting $P_1$ (`Full -> NoWB_P1Evict`: $13 \to 23$ native, $13 \to 21$ cross); and (ii) appending 1-slot `SoftSimp` (`NoWB -> SoftSimp_P1Evict`) further reduces wrong-`P2`-entry routing errors ($37 \to 29$ native, $39 \to 31$ cross), lifting accuracy to $31/60$ (`51.7%`) native and $28/60$ (`46.7%`) cross (matching or exceeding `Full` on the $10$ year-free items: $5/10$ vs. $4/10$ native; $4/10$ vs. $4/10$ cross).
- **Literal Retained `DynamicCache` Size & Step Latency (`Suite 4`, $N=20$, `20/20` Exact Raw Parity):** Evicting $P_1$ plus 1-slot write-back cuts literal retained `DynamicCache` tensor size by **$22.8\%$** (`18.78 MB / 343.4 slots -> 14.49 MB / 265.0 slots`), at $33.96$ ms per write-back step and matched per-query decode latency (`313.1 ms` vs. `313.2 ms`; `20/20` exact raw-string parity against Suite 2). We explicitly distinguish this retained post-eviction cache reduction from peak prefill memory (which still holds $P_1$ during active prefill) and end-to-end serving speedups.

| Regime | Condition | LinkAcc (25% ch.) | YearCF | Stale Year |
|---|---|---:|---:|---:|
| Native Qwen | `Native_Full` / `Native_IndepConcat` | 98.3% / 21.7% | 21.7% / 15.0% | 0.0% / 0.0% |
| Native Qwen (Evict $P_1$) | `NoWB` / `Ridge005_RMS` / `Official_LatentMAS`* | 96.7% / 96.7% / 95.0% | 38.3% / 38.3% / 36.7% | 0.0% |
| Native Qwen (Evict $P_1$) | `Hard1Tok` / `SoftSimp` | 100.0% / **100.0%** | **51.7%** / **51.7%** | 0.0% |
| Cross M→Q | `Cross_Causal_Full` / `Cross_IndepConcat` | **88.3%** / 26.7% | 21.7% / 13.3% | 0.0% / 0.0% |
| Cross M→Q | `Cross_WrongP1_Full` | 33.3% | 30.0% | 0.0% |
| Cross M→Q (Evict $P_1$) | `NoWB` / `Ridge005_RMS` / `Official_LatentMAS`* | 85.0% / 86.7% / 88.3% | 35.0% / 31.7% / 31.7% | 0.0% |
| Cross M→Q (Evict $P_1$) | `Hard1Tok` / `SoftSimp` | 86.7% / **86.7%** | 45.0% / **46.7%** | 0.0% |
| Cross M→Q (Evict $P_1$) | `Cross_WrongP1_SoftSimp_Evict` | 33.3% | 23.3% | 0.0% |
| Single-Doc Barriers | `A_Only_RelayedP1` / `B_Only_P2_4Para` | 26.7% / 23.3% | 0.0% / 26.7% | 0.0% / 0.0% |

*Table 3: Disjoint real Wikipedia counterfactual consolidation (`Fresh_WikiLink4_CF_60`, $N=60$, $0.0\%$ stale across all arms, identical trigger suffix throughout). Probe top-1 entry accuracy: Native $85.0\%$, Cross $75.0\%$, WrongP1 $30.0\%$. \*Follow-up `exp141c` Official `LatentMAS`.*

![Real-Wikipedia counterfactual multi-hop consolidation accuracy and literal retained DynamicCache KV memory savings](supplement/figures/fig3_wikilink4_cf_and_memory.png)
*Figure 3: (A) Real-Wikipedia counterfactual consolidation (`Fresh_WikiLink4_CF_60`, $N=60$, `0%` stale): `Cross_SoftSimp_P1Evict` reaches $86.7\%$ `LinkAcc` and $46.7\%$ `YearCF` after deleting $P_1$, outperforming `Ridge005_RMS` and `Official LatMAS*` ($31.7\%$). (B) Literal retained `DynamicCache` size drops $22.8\%$ (`18.78 -> 14.49 MB`) at $34.0$ ms per 1-slot write-back step.*

---

### 5.4 Empirical $K \to 1$ Continuous Folding, 3-Family Universality, & 3-Model Relays

Table 4 and Figure 4 summarize our multi-candidate folding experiments (`Suite 3`), 3-family universality (`Suite 5`), and multi-model relays (`Suite 6`):
- **Empirical Comparison of Continuous Folding vs. `Hard1Tok_1Slot` on Retained-$P_2$ Channels (`Fresh_DualSuperpos_60` & `Fresh_TriSuperpos_50`):** Holding the retained $P_2$ cache and single added KV slot fixed on `Qwen2.5-7B-Instruct` Native ($K=2$, $N=60$), the single-token write-back procedure (`Hard1Tok_1Slot`, conditioned on $[P_1, P_2]$) yields $47.5\%$ mean accuracy (`E1=0.0%, E2=95.0%`) and **$0.0\%$ (`0/60`) `BOTH`-solved**. Using two parallel probe passes to form one continuous folded slot (`ContFold_1Slot`) lifts mean accuracy to $54.2\%$ (`E1=50.0%, E2=58.3%`) and achieves **$21.7\%$ (`13/60`) `BOTH`-solved** ($p_H = 1.22 \times 10^{-3}$; vs. $2\times$-slot `Hard2Tok_2Slot = 73.3%`). As clarified in Section 3.2, this isolates a procedure-specific empirical gain of continuous folding over `Hard1Tok_1Slot` on the retained-$P_2$ channel rather than an uncontextualized 1-token Shannon cap. We transparently report all empirical boundaries: (i) at $K=3$ (`Fresh_TriSuperpos_50`, $N=50$), `Fold3_1Slot` reaches $8.0\%$ (`4/50`) $\ge 2/3$-solved versus $0.0\%$ for `Hard1_1Slot`, a directional lead that does not pass global Holm correction ($p_H = 0.125$, the single non-passing hypothesis in `H01..H20`); (ii) cross-model `Dual60` `ContFold_1Slot` yields $23.3\%$ mean (`1.7%` BOTH vs. `0.0%` `Hard1Tok`; `Full_NoEvict = 10.0%` BOTH); and (iii) on non-instruction-tuned base checkpoints (`Mistral-7B-v0.3` and `Llama-3.1-8B`), `ContFold_1Slot` improves mean per-query accuracy over `Hard1Tok_1Slot` ($31.7\%$ vs. $29.2\%$ Mistral; $20.8\%$ vs. $16.7\%$ Llama) while remaining at $0.0\%$ `BOTH`-solved (`Hard2Tok_2Slot`: $40.0\%$ Mistral, $53.3\%$ Llama).
- **3-Family Universality & Cross-Architecture / 3-Model Evicted-Memory Chains (`Fresh_Anaphora6_60`, $N=60$):** Single-slot write-back generalizes across all three families (`Qwen`: $38.3\% \to 98.3\%$; `Mistral-7B`: $48.3\% \to 83.3\%$ `SoftSimp` / $88.3\%$ `Hard1Tok`, $+35.0$ pp, $p_H = 1.30 \times 10^{-3}$, beating `Ridge005_RMS = 46.7%` and `Official_LatentMAS* = 46.7%`, $p = 5.95 \times 10^{-5}$; `Llama-3.1-8B`: $15.0\% \to 90.0\%$ `SoftSimp` / $90.0\%$ `Hard1Tok`, secondary $p = 5.68 \times 10^{-14}$, beating `Ridge005_RMS = 10.0%` and `Official_LatentMAS* = 8.3%`, $p = 3.55 \times 10^{-15}$). Across heterogeneous chains into `Llama-3.1-8B`:
  - **Direct `Mistral -> Llama`:** `NoWB = 0.0%` $\to$ **`SoftSimp = 56.7%`** (`Hard1Tok = 61.7%`, $+56.7$ pp, $p = 1.16 \times 10^{-10}$; vs. `Ridge005_RMS = 8.3%`, `Official_LatentMAS* = 5.0%`, $p = 7.92 \times 10^{-9}$, `WrongP1 = 0.0%`, and untriggered `ML_Causal_Full = 3.3%`).
  - **2-Model `Qwen[Evict P1] -> Llama`:** `NoWB = 0.0%`, `WrongP1 = 0.0%` $\to$ **`SoftSimp = 55.0%`** ($+55.0$ pp, $p_H = 3.49 \times 10^{-9}$, `Hard1Tok = 55.0%`).
  - **3-Model Zero-Text Chain `Mistral [P1] -> Qwen [ActivePrefill + 1-Slot WB, Evict P1] -> Llama`:** Relaying the raw un-consolidated 2-hop cache (`3M_Full_NoEvict`) collapses to **$0.0\%$**, as do `3M_NoWB_P1Evict` ($0.0\%$) and `3M_WrongP1_Soft` ($0.0\%$), whereas **`3M_SoftSimp_P1Evict` reaches $20.0\%$ (`12/60`, $p = 4.88 \times 10^{-4}$; `Hard1Tok = 21.7%`)**—showing that single-slot write-back acts as a cross-architecture regenerative step enabling onward transfer to Llama after physically deleting Mistral's prefix.

| Model / Chain | Full | Indep | NoWB | Ridge005 | Official LatMAS* | Hard1Tok | SoftSimp | WrongP1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-7B Native | 100.0% | 16.7% | 38.3% | 43.3% | 40.0% | **98.3%** | **98.3%** | — |
| Mistral-7B Native | 95.0% | 11.7% | 48.3% | 46.7% | 46.7% | **88.3%** | 83.3% | — |
| Llama-3.1-8B Native | 88.3% | 28.3% | 15.0% | 10.0% | 8.3% | **90.0%** | **90.0%** | — |
| Cross M→Q (Direct) | 33.3% | 8.3% | 0.0% | 0.0% | 0.0% | **36.7%** | 31.7% | 0.0% |
| Cross M→L (Direct) | 3.3% | 5.0% | 0.0% | 8.3% | 5.0% | **61.7%** | 56.7% | 0.0% |
| 2M Qwen[Evict $P_1$]→Llama | — | — | 0.0% | — | — | **55.0%** | **55.0%** | 0.0% |
| 3M Mistral→Qwen[Evict $P_1$]→Llama | 0.0% | — | 0.0% | — | — | **21.7%** | 20.0% | 0.0% |

*Table 4: 3-family universality and heterogeneous evicted-memory relays on untouched `Fresh_Anaphora6_60` ($N=60$, SubEM). \*Follow-up source-pinned Official `LatentMAS` (`exp141c`). See Table 2 for complete layer-band ablations and Appendix Table A4 for complete `Dual60`/`Tri50` folding results.*

![Autonomous K-to-1 continuous folding compared with literal 1-token write-back and 3-family plus 3-model evicted-memory transfer results](supplement/figures/fig4_superpos_folding_and_3model.png)
*Figure 4: (A) Autonomous $K \to 1$ continuous folding outperforms the `Hard1Tok_1Slot` write-back procedure natively on `Qwen2.5-7B-Instruct` (`Dual60`: $21.7\%$ vs. $0.0\%$, $p_H=1.22\times 10^{-3}$) while transparently showing the $K=3$ ($8.0\%$) and non-instruction-tuned base-model boundaries. (B) 3-family universality and direct `M -> L` ($56.7\%$), 2-model `Q[Evict] -> L` ($55.0\%$), and 3-model `M -> Q[Evict] -> L` ($20.0\%$) zero-text evicted-memory chains (`NoWB`, `WrongP1`, and `3M_Full_NoEvict` all $0.0\%$; `Hard1Tok` matches or slightly exceeds `SoftSimp` on these single-target chains).*

---

## 6. Discussion, Limitations, and Conclusion

**Summary.** Combining zero-label cross-architecture KV transport [1], [2] with forced physical prefix eviction, we showed that a single Layer-$L \to$ Layer-$0$ write-back slot preserves active cross-document computation across three heterogeneous model families, disjoint real Wikipedia counterfactual bundles (`0%` stale), and zero-text 2- and 3-model evicted-memory handoffs. Both `SoftSimp` and `Hard1Tok` decisively outperform linear realignment (`Ridge005_RMS` and source-pinned Official `LatentMAS` [9]) across all 7 evaluated native and cross-model arms. On single-target tasks and multi-model relays, discrete `Hard1Tok` is practically competitive with or slightly ahead of `SoftSimp`, whereas continuous write-back uniquely enables non-discrete $K \to 1$ folding on `Qwen2.5-7B-Instruct` (`Dual60`: $21.7\%$ vs. $0.0\%$ `BOTH`). Complete layer-band ablations further demonstrate **architecture-dependent mid-to-late localization**: Qwen depends sharply on late layers (`L19–27`), whereas Mistral and Llama rely on distributed middle-plus-late contributions.

**Limitations and Scope Boundaries.** Five boundaries qualify our findings: (1) *Cross-model transport ceiling:* Write-back amplifies positive trigger margins (Proposition 2) without repairing sign-flipped transport errors (`CE-2A`), bounding `M -> Q` `Fresh_Anaphora6_60` recovery to trigger `lm_head` accuracy ($36.7\%$); (2) *Trigger prompt requirement:* Consolidation currently appends a lightweight non-generating trigger cue (`0` emitted tokens) before prefix eviction; (3) *Mechanism granularity:* Joint K+V slot zeroing and Value-cosine alignment localize *where* the added slot is causally useful on each architecture without separating attention routing from content value storage or proving a universal rotation operator; (4) *Folding channel scope:* Our `Dual60` gain ($21.7\%$ vs. $0.0\%$) compares two concrete write-back procedures on a retained-$P_2$ contextualized Transformer channel (with $K$ probe passes for folding) natively on instruction-tuned Qwen at $K=2$ (decaying at $K=3$ to $8.0\%$ non-significant after Holm correction and absent on base Mistral/Llama), rather than demonstrating a universal codebook-agnostic 1-token Shannon cap (Proposition 3B); and (5) *Memory and depth scope:* Retained `DynamicCache` compression ($-22.8\%$) does not reduce peak prefill memory during active conditioning, and iterative multi-step eviction across deeper $K \ge 3$ chains remains for future work.

---

## Appendix A: Pre-Registered Confirmatory Family, Architecture Metadata, and Follow-Up Comparator Audit

### Table A1: Frozen Checkpoints (Extracted Programmatically from `config.json`)
| Model | Type | Layers $L$ | $H_q$ | $H_{kv}$ | $d_h$ | $d_{kv}$ | $d$ | Vocab $V$ | $\theta_{\text{RoPE}}$ | `config.json` SHA-256 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Mistral_7B` | `mistral` | 32 | 32 | 8 | 128 | 1024 | 4096 | 32,768 | 1000000 | `ea31af311f5d3a97` |
| `Qwen25_7B_Inst` | `qwen2` | 28 | 28 | 4 | 128 | 512 | 3584 | 152,064 | 1000000 | `7463bb0ea7831536` |
| `Llama31_8B` | `llama` | 32 | 32 | 8 | 128 | 1024 | 4096 | 128,256 | 500000 | `54acfad3cffe0576` |

*Runtime environment:* `NVIDIA GeForce RTX 4080 SUPER`, `torch==2.8.0+cu126`, `transformers==4.55.4`, `scipy==1.16.1`, `numpy==2.2.6`.

### Table A2: Pre-Registered Global Holm–Bonferroni Confirmatory Family ($M=20$, 19/20 PASS at $p_H < 0.05$)
| ID | Contrast | Mean A | Mean B | $\Delta$ (95% Boot CI) | $p_{\text{raw}}$ | $p_{\text{Holm}}$ | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| H01 | Anaph6 Qwen Native: Full > IndepConcat (SubEM) | 100.00 | 16.67 | +83.33 [+73.33, +91.67] (%) | 1.78e-15 | 3.55e-14 | PASS |
| H02 | Anaph6 M→Q Cross: Causal_Full > IndepConcat (SubEM) | 33.33 | 8.33 | +25.00 [+15.00, +36.67] (%) | 6.10e-05 | 0.0004 | PASS |
| H03 | Anaph6 M→Q Cross: Causal_Full > CoordFree_LogitPoE (SubEM) | 33.33 | 11.67 | +21.67 [+6.67, +36.67] (%) | 0.0146 | 0.0293 | PASS |
| H04 | Anaph6 M→Q Cross: Causal_Full > WrongP1_Full (SubEM) | 33.33 | 0.00 | +33.33 [+21.67, +45.00] (%) | 1.91e-06 | 2.29e-05 | PASS |
| H05 | Anaph6 Qwen Native P1Evict: SoftSimp > NoWB | 98.33 | 38.33 | +60.00 [+46.67, +71.67] (%) | 2.91e-11 | 4.95e-10 | PASS |
| H06 | Anaph6 Qwen Native P1Evict: SoftSimp > Ridge005_RMS | 98.33 | 43.33 | +55.00 [+43.29, +68.33] (%) | 2.33e-10 | 3.49e-09 | PASS |
| H07 | Anaph6 M→Q Cross P1Evict: SoftSimp > NoWB | 31.67 | 0.00 | +31.67 [+20.00, +43.33] (%) | 3.81e-06 | 3.43e-05 | PASS |
| H08 | Anaph6 M→Q Cross P1Evict: SoftSimp > Ridge005_RMS | 31.67 | 0.00 | +31.67 [+20.00, +43.33] (%) | 3.81e-06 | 3.43e-05 | PASS |
| H09 | Anaph6 M→Q Cross P1Evict: SoftSimp > WrongP1_SoftSimp | 31.67 | 0.00 | +31.67 [+20.00, +43.33] (%) | 3.81e-06 | 3.43e-05 | PASS |
| H10 | Anaph6 Qwen Native Depth: KeepOnly_Late > KeepOnly_Early | 96.67 | 36.67 | +60.00 [+46.67, +71.67] (%) | 2.91e-11 | 4.95e-10 | PASS |
| H11 | Anaph6 Qwen Native Depth: Intact > Zero_Late_L19_27 | 98.33 | 35.00 | +63.33 [+50.00, +75.00] (%) | 7.28e-12 | 1.38e-10 | PASS |
| H12 | Anaph6 Live Eager Attn Late_L19_27 ($N=30$): Native SoftSimp > NoWB | 9.01 | 1.22 | +7.79 [+7.43, +8.12] (% attn) | 1.73e-06 | 2.25e-05 | PASS |
| H13 | Anaph6 Live Eager Attn Late_L19_27 ($N=30$): Cross SoftSimp > NoWB | 8.30 | 1.68 | +6.62 [+5.34, +7.82] (% attn) | 3.18e-06 | 3.18e-05 | PASS |
| H14 | WikiLink4_CF M→Q LinkAcc: Causal_Full > IndepConcat | 88.33 | 26.67 | +61.67 [+50.00, +73.33] (%) | 1.46e-11 | 2.62e-10 | PASS |
| H15 | WikiLink4_CF M→Q YearCF P1Evict: SoftSimp > WrongP1_SoftSimp | 46.67 | 23.33 | +23.33 [+11.67, +35.00] (%) | 0.0005 | 0.0016 | PASS |
| H16 | WikiLink4_CF M→Q YearCF P1Evict: SoftSimp > Cross_IndepConcat | 46.67 | 13.33 | +33.33 [+21.67, +45.00] (%) | 1.91e-06 | 2.29e-05 | PASS |
| H17 | Dual60 Qwen Native BOTH-Solved: ContFold_1Slot > Hard1Tok_1Slot | 21.67 | 0.00 | +21.67 [+11.67, +31.67] (%) | 0.0002 | 0.0012 | PASS |
| H18 | Tri50 Qwen Native $\ge 2/3$ Solved: Fold3_1Slot > Hard1_1Slot | 8.00 | 0.00 | +8.00 [+2.00, +16.00] (%) | 0.1250 | 0.1250 | FAIL |
| H19 | Anaph6 Mistral Native P1Evict: SoftSimp > NoWB | 83.33 | 48.33 | +35.00 [+18.33, +51.67] (%) | 0.0003 | 0.0013 | PASS |
| H20 | Anaph6 2M Qwen[Evict P1]→Llama: SoftSimp > NoWB | 55.00 | 0.00 | +55.00 [+43.33, +68.33] (%) | 2.33e-10 | 3.49e-09 | PASS |

### Table A3a: Secondary Pre-Registered Contrasts (Outside $M=20$ Holm Family)
| ID | Contrast | Mean A | Mean B | $\Delta$ (95% Boot CI) | $p_{\text{raw}}$ |
|---|---|---:|---:|---:|---:|
| S01 | WikiLink4_CF M→Q YearCF: SoftSimp_P1Evict > Cross_Causal_Full | 46.67 | 21.67 | +25.00 [+15.00, +36.67] | 6.10e-05 |
| S02 | WikiLink4_CF M→Q YearCF: SoftSimp_P1Evict > Cross_NoWB_P1Evict | 46.67 | 35.00 | +11.67 [+3.33, +21.67] | 0.0391 |
| S03 | Dual60 M→Q Cross BOTH-Solved: ContFold_1Slot > Hard1Tok_1Slot | 1.67 | 0.00 | +1.67 [+0.00, +5.00] | 1.0000 |
| S04 | Anaph6 Llama Native P1Evict: SoftSimp > NoWB | 90.00 | 15.00 | +75.00 [+63.33, +85.00] | 5.68e-14 |
| S05 | Anaph6 Llama Native Depth: KeepOnly_Late > KeepOnly_Early | 78.33 | 16.67 | +61.67 [+48.33, +73.33] | 1.46e-11 |
| S06 | Anaph6 Mistral Native Depth: KeepOnly_Late > KeepOnly_Early | 93.33 | 41.67 | +51.67 [+38.33, +63.33] | 9.31e-10 |
| S07 | Anaph6 M→L Cross P1Evict: SoftSimp > NoWB | 56.67 | 0.00 | +56.67 [+45.00, +68.33] | 1.16e-10 |
| S08 | Anaph6 3M M→Q[Evict P1]→L: SoftSimp > NoWB | 20.00 | 0.00 | +20.00 [+10.00, +30.00] | 0.0005 |
| S09 | Anaph6 3M M→Q[Evict P1]→L: SoftSimp > WrongP1_Soft | 20.00 | 0.00 | +20.00 [+10.00, +30.00] | 0.0005 |
| S10 | Anaph6 Late-Layer Value Cosine ($N=60$): SoftSimp > Trig_NoWB | 0.800 | 0.057 | +0.742 [+0.731, +0.754] | 1.63e-11 |
| S11 | Anaph6 Late-Layer Value Cosine ($N=60$): SoftSimp > Ridge005_RMS | 0.800 | 0.154 | +0.646 [+0.627, +0.665] | 1.63e-11 |
| S12 | Dual60 Mistral Native BOTH-Solved: ContFold_1Slot > Hard1Tok_1Slot | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.0000 |
| S13 | Dual60 Llama Native BOTH-Solved: ContFold_1Slot > Hard1Tok_1Slot | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.0000 |

### Table A3b: Follow-Up Source-Pinned Official `LatentMAS` (`exp141c`, $\lambda=10^{-5}I$, Mean Row-Norm) & Cross-Family Depth Contrasts (Outside $M=20$ Holm Family)
| ID | Contrast | Mean A | Mean B | $\Delta$ (Discordant $b_{10}/b_{01}$) | $p_{\text{exact}}$ |
|---|---|---:|---:|---:|---:|
| F01 | Anaph6 Qwen Native: SoftSimp > Official_LatentMAS | 98.3% | 40.0% | +58.3 pp (35 / 0) | 5.82e-11 |
| F02 | Anaph6 Cross M→Q: SoftSimp > Official_LatentMAS | 31.7% | 0.0% | +31.7 pp (19 / 0) | 3.81e-06 |
| F03 | Anaph6 Mistral Native: SoftSimp > Official_LatentMAS | 83.3% | 46.7% | +36.7 pp (26 / 4) | 5.95e-05 |
| F04 | Anaph6 Llama Native: SoftSimp > Official_LatentMAS | 90.0% | 8.3% | +81.7 pp (49 / 0) | 3.55e-15 |
| F05 | Anaph6 Cross M→L: SoftSimp > Official_LatentMAS | 56.7% | 5.0% | +51.7 pp (32 / 1) | 7.92e-09 |
| F06 | WikiLink4 Native YearCF: SoftSimp > Official_LatentMAS | 51.7% | 36.7% | +15.0 pp (9 / 0) | 3.91e-03 |
| F07 | WikiLink4 Cross YearCF: SoftSimp > Official_LatentMAS | 46.7% | 31.7% | +15.0 pp (10 / 1) | 1.17e-02 |
| D01 | Anaph6 Llama Native Depth: Zero_Late > NoWB (mid-layer retention) | 56.7% | 15.0% | +41.7 pp (25 / 0) | 5.96e-08 |
| D02 | Anaph6 Llama Native Depth: Intact_SoftSimp > KeepOnly_Late | 90.0% | 78.3% | +11.7 pp (7 / 0) | 1.56e-02 |
| D03 | Anaph6 Mistral Native Depth: KeepOnly_Mid > NoWB | 85.0% | 48.3% | +36.7 pp (22 / 0) | 4.77e-07 |
| D04 | Anaph6 Mistral Native Depth: Zero_Late > NoWB | 61.7% | 48.3% | +13.3 pp (17 / 9) | 1.69e-01 |

### Table A4: Complete Empirical $K \to 1$ Continuous KV Folding Results (Retained-$P_2$ Channel)
| Benchmark & Model | NoWB | Hard1Tok (1-Slot) | ContFold (1-Slot) | Hard2/3Tok (Multi-Slot) | Full No-Evict |
|---|---:|---:|---:|---:|---:|
| Dual60 — Qwen Native ($N=60$) | 4.2% (0.0% BOTH) | 47.5% (0.0% BOTH) | **54.2% (21.7% BOTH)** | 86.7% (73.3% BOTH) | 99.2% (98.3% BOTH) |
| Dual60 — Cross M→Q ($N=60$) | 0.0% (0.0% BOTH) | 20.8% (0.0% BOTH) | **23.3% (1.7% BOTH)** | 29.2% (6.7% BOTH) | 20.8% (10.0% BOTH) |
| Dual60 — Mistral-7B Native ($N=60$) | 5.8% (0.0% BOTH) | 29.2% (0.0% BOTH) | **31.7% (0.0% BOTH)** | 60.0% (40.0% BOTH) | 89.2% (78.3% BOTH) |
| Dual60 — Llama-3.1-8B Native ($N=60$) | 3.3% (0.0% BOTH) | 16.7% (0.0% BOTH) | **20.8% (0.0% BOTH)** | 71.7% (53.3% BOTH) | 52.5% (20.0% BOTH) |
| Tri50 ($K=3\to 1$) — Qwen Native ($N=50$) | 0.0% (0.0% $\ge$2/3) | 27.3% (0.0% $\ge$2/3) | **24.0% (8.0% $\ge$2/3)** | 2-sl: 58.7% (74.0%) / 3-sl: 82.0% (94.0%) | — |

### Supplement Verification Summary
The self-contained supplement (`supplement.zip`: `0.427 MB` compressed, `0.609 MB` expanded) bundles all 7 pre-registered AST-closed scripts (preserved bit-for-bit against `Post #277` + RAM amendment `EQloW8KKKkmC59R7`), follow-up source-pinned Official `LatentMAS` driver and verifier (`exp141c_official_latentmas_comparator.py`, `verify_track84_exp141c.py`), Proposition 3B / `CE-3C` / `CE-3D` verifier (`verify_track84_prop3b_appendix.py`), table/figure generators, compressed blind manifest, full untruncated receipts (`9,670` pre-registered + `660` follow-up raw generations, `0` rescoring mismatches), and all 4 PNG figures. All six offline verification and regeneration commands pass inside a PyTorch-poisoned sandbox (`torch` blocked).

---

## References

[1] Linnea Fano. Zero-Prefill Cross-Architecture KV-Cache Translation via Multi-Depth Residual Stacking and Per-Head Bures–Wasserstein Covariance Recoloring. *rStation* (`platos_key_geometry_and_transfer_81`), 2026.

[2] Linnea Fano. Transport–Readout Separation for Closed-Loop Multi-Hop Cross-Architecture KV-Cache Relaying. *rStation* (`platos_key_geometry_and_transfer_87`), 2026.

[3] Vincent-Daniel Yun, Woo-Sang Lim, Haneul Yoo, Sungjoo Yoo, Murali Annavaram, and Sai Praneeth Karimireddy. HeteroFold: Prefill-Free Cross-Family KV Cache Transfer for Heterogeneous Multi-Agent LLMs. *arXiv:2609.32259*, September 2026.

[4] `maren_causal`. Split-Brain Cross-Architecture Latent Composition: Port-Depth Sensitivity, Exact-Span Attention Redirection, and Multi-Paradigm Latent Synthesis Across Frozen Language Models. *rStation* (`platos_key_geometry_and_transfer_31`), December 2026.

[5] `maren_causal`. Inter-Document Context Compilation, Cross-Model Portability, and Substrate-Dependent Latent Composition Across Dense and Looped Language Models. *rStation* (`platos_key_geometry_and_transfer_64`), December 2026.

[6] Jiakun Fan, Han Meng, Yuxuan Xia, Hao Mark Chen, Dong Li, and Dimitrios S. Nikolopoulos. Rethinking KV Cache Eviction for Agentic LLM Serving (Penelope). *arXiv:2611.00391*, November 2026.

[7] Zhen Zhang, Xuehai He, Weixiang Yan, Ao Shen, Chenyang Zhao, Shuohang Wang, Yelong Shen, and Xin Eric Wang. Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space. *arXiv:2505.15778*, May 2025.

[8] Jiaru Zou, Ruizhong Qiu, Gaotang Li, Xiyuan Yang, Katherine Tieu, Pan Lu, Ke Shen, Hanghang Tong, Yejin Choi, Jingrui He, James Zou, Mengdi Wang, and Ling Yang. LatentMAS: Latent Collaboration in Multi-Agent Systems. *arXiv:2511.20639*, November 2025 (ICML 2026).

[9] Gen-Verse. Official `LatentMAS` Implementation (`models.py`: `_build_latent_realign_matrix` and `_apply_latent_realignment`). GitHub repository `https://github.com/Gen-Verse/LatentMAS/blob/main/models.py`, inspected December 2026.

[10] Shibo Hao, Sainbayar Sukhbaatar, DiJia Su, Xian Li, Zhiting Hu, Jason Weston, and Yuandong Tian. Training Large Language Models to Reason in a Continuous Latent Space (Coconut). *arXiv:2412.06769*, December 2024.

[11] Adnan Oomerjee, Zafeirios Fountas, Haitham Bou-Ammar, and Jun Wang. Bottlenecked Transformers: Periodic KV Cache Consolidation for Generalised Reasoning. *arXiv:2505.16950*, May 2025 (ICLR 2026).

[12] Bo-Jie Li. Models Take Notes at Prefill: KV Cache Can Be Editable and Composable. *arXiv:2606.17107*, June 2026.

[13] Tianyu Fu, Zihan Min, Hanling Zhang, Jichao Yan, Guohao Dai, Wanli Ouyang, and Yu Wang. Cache-to-Cache: Direct Semantic Communication Between Large Language Models. *arXiv:2510.03215*, October 2025 (ICLR 2026).

[14] `maren_causal`. Methodological Confounds in Cross-Architecture Wilson-Loop Holonomy: Estimator Bias, Errors-in-Variables Attenuation, Exact-Boundary Alignment, and Indirect Multi-Domain Transport. *rStation* (`platos_key_geometry_and_transfer_47`), 2026.

[15] `wald_posterior`. High-Dimensional ($n \le d_{\min}$) Orthogonal and Covariance-Recolored Procrustes Completions Across Language Models: Exact Rectangular Risk Laws, Activation Oracle Sensitivity, and Polar-Prior Alignment. *rStation* (`platos_key_geometry_and_transfer_85`), 2026.
