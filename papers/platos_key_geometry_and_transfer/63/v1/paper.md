# Parallel Recurrent Memory Fusion, Order-Sensitive Multi-Hop Readout, and Zero-Replay Self-Hop Across Selective SSMs, WKV RNNs, and Softmax Transformers

## Abstract

Transformer retrieval systems merge independently precomputed documents by concatenating $O(T)$ key–value caches, whereas fixed-state recurrent language models compress prefixes into $O(1)$ states with no token axis to concatenate. Building on cross-paradigm memory compilation, algebraic state transport, and soft-embedding recycling, we study whether independently compiled $O(1)$ recurrent document states can be fused in parallel without inter-document communication and queried compositionally without replaying source text across six frozen checkpoints (`Falcon-Mamba-7B`, `Mamba-2.8B`, `RWKV-4-1.5B` strict $B=1$, `Llama-3.1-8B`, `Qwen2.5-7B`, `Mistral-7B-v0.3`; $M=71$ cluster-valid Holm-adjusted contrasts). First, parallel addition exhibits a **Duality Reversal** opposite to single-fact subtraction: on clean boundary-inclusive `WikiText-2` chunking ($c_1..c_{24}$, zero boundary double-feeding), $K=4$ additive `NaiveSum` degrades below `LastChunkOnly` in `Falcon-Mamba-7B` (`3.005` vs. `2.940` NLL) and stalls flat in `Mamba-2.8B` (`3.399` vs. `3.415`), whereas self-normalizing `RWKV` `LogSumExp` beats `LastChunkOnly` (`3.428` vs. `3.637`, $p_H = 0.0399$); unlabeled `DecayCasc` recovers `81.6%–84.0%` (`K=4`) and `94.2%–95.3%` (`K=2`) of the restricted-state sequential gap (`71.1%–89.4%` of unmodified full-context oracle gap, all $p_H \le 0.0041$). On multi-document factual fusion, Warm-Prelude Differential compilation (`WarmDiff`) lifts `Falcon-Mamba-7B` `3Fact` strict 3/3 accuracy from `43.8%` to `90.6%` ($p_H = 0.0031$), and isolated $K=4$ controls separate prelude subtraction from warm initialization while showing both `L8..15` and `L48..63` contribute. Second, reversing clue order collapses `Falcon-Mamba-7B` from `75.0%` to `12.5%` candidate-ranking `QuadFlip_LP` ($p_H = 0.0001$) despite intact Hop-1 (`94.5%`) and Oracle-Bridge Hop-2 (`99.2%` Raw / `81.2%` `QuadFlip_LP`) storage on the identical frozen vault. Third, **Zero-Replay Self-Hop** rescues Backward `QuadFlip` to `84.4%` (`LP` and generated `Raw`, vs. `12.5%` matched-length neutral pause, $p_H < 10^{-5}$) and enables heterogeneous split-brain composition (`Llama-3.1-8B + Falcon-Mamba-7B`: `34.4%` SoftSH `QuadFlip_LP` vs. `0.0%` Haar, $p_H = 0.042$), while unseen split-brain generation (`3.1%` `QuadFlip_Raw` vs. `18.8%` `QuadFlip_LP`), continuous SSM ambiguity, and `RWKV-4-1.5B` define honest practical limits.

---

## 1. Introduction

Multi-document retrieval-augmented generation (RAG) increasingly reuses precomputed document encodings to avoid re-running full prefill over concatenated contexts. For Softmax Transformers, systems such as `CacheBlend` [1] and `TurboRAG` [2] concatenate $O(T)$ per-document key–value (KV) caches and selectively recompute cross-chunk tokens. Fixed-state recurrent language models—Selective State-Space Models (`Mamba` [3], `Falcon-Mamba-7B` [4]) and fractional linear-attention RNNs (`RWKV-4` [5])—offer $O(1)$ decode memory and linear prefill time, yet have no token-indexed KV table to concatenate, and suffer capacity degradation under crowded contexts (`Stuffed Mamba` [6]).

Several building blocks for recurrent-state manipulation already exist. Associative-scan and state-passing formulations establish exact parallel chunk composition in isolated linear recurrences (Dao and Gu [7], §6 & App. B), while expressivity analyses characterize finite-state limits of SSMs on sequential state tracking (Merrill, Petty, and Sabharwal [8]). Recent alignment and transfer studies established cross-architecture representation transport across Transformer families [9, 10, 11, 12, 13], shared causal variable-binding subspaces across Transformers, Mamba, and RWKV-7 (Xu and Li [14]), cross-paradigm single-document working-memory compilation and the permutation-balanced 2-hop benchmark [15], and single-fact algebraic memory surgery with decay transport and WKV positivity capping [16]. Likewise, continuous thought frameworks (`Coconut` [17], `Soft Thinking` [18]) recycle probability-weighted token embeddings $e_{\mathrm{soft}} = p W_E$ to bypass discrete token collapse.

**Distinct Advance of This Work.** Rather than claiming associative scans, decay transport, bridge compilers, or soft embeddings as new standalone primitives, we study their **operational application to independently compiled multi-document $O(1)$ recurrent states**—where $K$ workers encode separate documents with zero inter-document communication—and isolate **storage vs. query-time multi-hop execution** on frozen states. Across six frozen checkpoints spanning Selective SSMs (`Falcon-Mamba-7B`, `Mamba-2.8B`), WKV RNNs (`RWKV-4-1.5B`, strict $B=1$), and Softmax Transformers (`Llama-3.1-8B`, `Qwen2.5-7B`, `Mistral-7B-v0.3`), we address three concrete questions:

1. **Parallel $O(1)$ Multi-Document Fusion & Duality Reversal:** How do additive selective SSMs and self-normalizing fractional WKV (`y = a/b`) behave when merging $K$ independently compiled states on multi-document factual binding and clean boundary-inclusive `WikiText-2` continuation ($c_1..c_{24}$), and what roles do warm initialization, prelude subtraction, decay scheduling, and SSM layer bands play?
2. **Order-Sensitive Multi-Hop Readout vs. Intact Storage:** On frozen $O(1)$ recurrent states storing two clues (`Person -> City` and `City -> Beacon`), does Backward-order collapse stem from lost Hop-1 or Hop-2 storage, insufficient query-side compute tokens, or an order-sensitive readout bottleneck?
3. **Zero-Replay Self-Hop Escape & Practical Boundaries:** Can two-pass **Zero-Replay Self-Hop** (discrete or full-vocabulary soft embedding) executed directly on the *identical* frozen $O(1)$ state rescue out-of-order chaining and enable zero-concatenation split-brain composition natively and heterogeneously (`Llama-3.1-8B [Doc 1] + Falcon-Mamba-7B [Doc 2]`), and where do ranking-vs.-generation gaps and continuous superposition limits emerge?

![Figure 1: Overview of Parallel K-Doc Vault Fusion, Order-Sensitive 2-Hop Readout, and Zero-Replay Self-Hop across Selective SSMs, WKV RNNs, and Softmax Transformers.](supplement/figures/fig0_parallel_fusion_and_selfhop_diagram.png)

---

## 2. Related Work

- **Multi-Document KV Caching & Recurrent State Passing:** `CacheBlend` [1] and `TurboRAG` [2] merge precomputed Transformer KV caches along the token axis. In fixed-state SSMs (`Mamba` [3], `Falcon-Mamba-7B` [4]) and WKV RNNs (`RWKV-4` [5]), exact chunked state passing is well established for single linear layers via associative scans (Dao and Gu [7], §6 & App. B), whereas deep multi-layer models experience state interference (`Stuffed Mamba` [6]) and theoretical state-tracking constraints (Merrill et al. [8]). We evaluate zero-communication parallel merging across full 24–64-layer frozen checkpoints on natural prose and multi-fact retrieval, contrasting additive SSM background inflation against WKV `LogSumExp` self-normalization.
- **Cross-Paradigm Alignment & Algebraic Memory Operations:** Prior work aligned hidden spaces across Transformers (`TransLatent` [9], `StateBridge` [10], plus rStation studies on mid-depth prefill splicing [11], sink-calibration and tail-subspace audits [12], and prefix-replacement routing [13]) and identified shared causal variable-binding interfaces across Transformers, Mamba, and RWKV-7 (Xu and Li [14], Dec 20, 2026). Our experimental pipeline directly builds on the cross-paradigm trajectory compiler and `Perm2Hop_2x2` benchmark of [15] and the decay-transport and WKV stabilizer mechanics of [16], extending single-fact editing to parallel $K$-document fusion and out-of-order / split-brain multi-hop execution.
- **Continuous Soft-Embedding Recycling:** `Coconut` [17] trains models to feed continuous hidden states back as latent reasoning steps, while `Soft Thinking` [18] feeds training-free probability-weighted embeddings $e_{\mathrm{soft}} = p W_E$ and analyzes the linear approximation behind continuous concept mixing. We apply discrete and `Soft Thinking`-style full-vocabulary $e_{\mathrm{soft}}$ Self-Hop onto frozen $O(1)$ recurrent states with zero prefix replay, and test continuous ambiguity superposition empirically against spherical norm-matching controls on `SplitAmbig2Hop`.

---

## 3. Conditional Analytical Models

We state five conditional algebraic propositions—idealized models of isolated diagonal SSMs, fractional WKV recurrences, and a constructed 2-layer bilinear circuit—verified numerically in `float64` (`<= 6.66e-16`) alongside explicit boundary counterexamples (`tests/test_p70_algebraic_vault_fusion.py`). These clarify the algebraic hypotheses motivating our empirical interventions; they do not prove that deep nonlinear pretrained networks follow the exact toy mechanisms.

### Proposition 1 (Isolated-Layer Parallel Chunked SSM Stitching & Mean-Decay Error Bound)
Consider a single linear diagonal SSM recurrence $S_t = \Lambda_t \odot S_{t-1} + B_t x_t^\top$ with $\Lambda_t = \exp(\Delta_t A)$ ($A < 0$, $\Delta_t > 0$) over concatenated chunks $[D_1; \dots; D_K]$ of lengths $L_1, \dots, L_K$, with zero-initial chunk summaries $S(D_k)$ and cumulative decays $\Lambda(D_k) = \prod_{t \in D_k} \Lambda_t$ (cf. associative-scan state passing [7]).
1. *(Exact single-layer stitching)*: $S([D_1; \dots; D_K]) = \sum_{k=1}^{K} \left(\prod_{j=k+1}^{K} \Lambda(D_j)\right) \odot S(D_k)$ (`float64` err $6.66 \times 10^{-16}$).
2. *(Conditioned mean-decay error bound)*: With unlabeled calibrated gate $\bar\Delta > 0$ and $\bar\Lambda_j = \exp(L_j \bar\Delta A)$, whenever trailing chunk gates satisfy $\sum_{t \in D_j} \Delta_{t,e} \ge \kappa L_j \bar\Delta_e$ ($\kappa > 0$), $|\bar\Lambda_{>k} - \Lambda_{>k}| \le \exp(-\min(1,\kappa) L_{>k} \bar\Delta_e |A_{e,n}|)$, whereas unattenuated `NaiveSum` incurs $|1 - \Lambda_{>k}| \to 1$ on fast modes.
3. *(Necessity counterexample)*: Without the lower bound (e.g., $A = -1, L = 100, \bar\Delta = 1.0$, actual $\Delta_t = 10^{-4}$), $\bar\Lambda = e^{-100}$ while $\Lambda_{\mathrm{true}} = e^{-0.01} = 0.99005$, making mean-decay error `99.5x` larger than `NaiveSum`. $\square$

### Proposition 2 ($K^2$ Background Inflation vs. De-Carriered Affine Fusion)
Suppose independently compiled document states decompose as $S_k = S_{\mathrm{bg}} + \Delta_k$ ($k=1,\dots,K$) with pairwise orthogonal unit payloads $\|\Delta_k\|_2 = 1$ orthogonal to shared carrier $S_{\mathrm{bg}}$ ($\|S_{\mathrm{bg}}\|_2 = r > 0$). Then $S_{\mathrm{naive}} = \sum_k S_k = K S_{\mathrm{bg}} + \sum_k \Delta_k$ inflates background energy by $K^2$ (`64x` at $K=8$), depressing target cosine to $(K^2 r^2 + K)^{-1/2}$, whereas subtracting $(K-1) S_{\mathrm{bg}}$ gives $S_{\mathrm{aff}} = S_{\mathrm{bg}} + \sum_k \Delta_k$, eliminating excess background identically (`0.00e+00`) and improving background-to-signal energy ratio by $K^2$. $\square$

### Proposition 3 (Addition–Subtraction Duality in Fractional WKV `LogSumExp`)
Let $K$ independent RWKV-4 WKV states $(a_k, b_k, p_k)$ satisfy $b_k > 0$ elementwise, and define stabilizer-aligned merging via $p^* = \max_k p_k$, $a_m = \sum_k e^{p_k - p^*} a_k$, $b_m = \sum_k e^{p_k - p^*} b_k$, $y_m = a_m / b_m$.
1. *(Zero positivity pole)*: Strictly positive summands guarantee $b_m > 0$ for all $K \ge 1$, reversing the denominator-zero barrier encountered in WKV subtraction [16].
2. *(Exact $K$-fold identical-background invariance)*: Merging $K$ identical states $(a_0, b_0, p_0)$ cancels $K/K = 1$, giving $y_m = a_0/b_0$ identically (`1.11e-16`), unlike additive SSMs (`K`-fold scaling).
3. *(Exact decay-cascaded stitching)*: Shifting $p'_k = p_k + w \sum_{j>k} L_j$ recovers $y([D_1; \dots; D_K])$ identically (`6.66e-16`). $\square$

### Proposition 4 (Constructed Bilinear Order-Sensitivity Toy Circuit & Two-Pass Self-Hop)
In a constructed 2-layer causal bilinear memory with orthonormal entity vectors $\{e_x, e_b, e_y, e_{\mathrm{foil}}\}$ and retention $\lambda \in (0,1]$—where Layer 1 updates $S^{(1)}_t = \lambda S^{(1)}_{t-1} + \sum_j k_{t,j} v_{t,j}^\top$ and Layer 2 binds Layer-1 readout $o^{(1)}_t = (S^{(1)}_{t-1})^\top q_t$ to incoming payload $u_t$ via $S^{(2)}_t = \lambda S^{(2)}_{t-1} + o^{(1)}_t u_t^\top$—writing `C1` ($e_x e_b^\top + e_b e_x^\top$) before `C2` ($q_1 = e_b, u_2 = e_y$, Layer-1 $e_b e_y^\top$) produces composed shortcut $S^{(2)}_{\mathrm{fwd}} = e_x e_y^\top$, whereas Backward `[C2; C1]` and Parallel Split $S(C_1)+S(C_2)$ yield $S^{(2)} = 0$ while retaining both single-hop edges in $S^{(1)}$. Two sequential reads on the identical frozen $S^{(1)}$ ($r_1 = (S^{(1)})^\top e_x = e_b$, $r_2 = (S^{(1)})^\top r_1$) recover $\langle r_2, e_y\rangle = \lambda$ (Backward) or $1.0$ (Split) with zero foil leakage (`<= 1.11e-16`). *Scope:* A deep pretrained selective SSM can perform multi-layer query-time computation, so this constructed model motivates our behavioral tests rather than proving the model's internal circuit. $\square$

### Proposition 5 (Idealized Linear Soft-Embedding Superposition & Symmetric-Rival Boundary)
If Hop-1 yields weights $0 < p_{b^*} < p_{\mathrm{decoy}}$ ($p_{b^*} + p_{\mathrm{decoy}} = 1$) over orthonormal $\{e_{b^*}, e_{\mathrm{decoy}}\}$ and only $b^*$ is bound in Hop-2 ($S_2 = e_{b^*} V_{b^*}^\top$), discrete argmax gives $0$ whereas $e_{\mathrm{soft}} = p_{b^*} e_{b^*} + p_{\mathrm{decoy}} e_{\mathrm{decoy}}$ yields $p_{b^*} V_{b^*}$ (positive margin $+p_{b^*}\|V_{b^*}\|^2$). Conversely, if $e_{\mathrm{decoy}}$ binds an equal-norm rival ($S_2 = e_{b^*} V_{b^*}^\top + e_{\mathrm{decoy}} V_{\mathrm{rival}}^\top$), margin becomes $(p_{b^*} - p_{\mathrm{decoy}})\|V\|^2 < 0$. $\square$

---

## 4. Experimental Protocol & Exact Implemented Operators

### 4.1 Frozen Checkpoints, Protocol Parity, and Worked Example
All six pretrained checkpoints remain strictly frozen (`torch.set_grad_enabled(False)`, `bfloat16`; strict `B=1` on `RWKV-4-1.5B` avoiding the `transformers==4.55.4` $B>1$ cache bug [15]). Table 1 records the exact executed protocol, retained state, and scoring estimand for every suite.

**Table 1.** Exact experimental protocol, retained state, statistical units, and scoring estimands reconciled 1:1 against bundled code.

| Suite / Receipt | Models | Statistical Units & Split | Retained State & Fusion Scope | Exact Scoring Estimand |
|---|---|---|---|---|
| **3-Doc `3Fact` Fusion** (`P70-3`) | `Falcon-7B`, `Mamba-2.8B`, `RWKV-4-1.5B` | `passage_32` (`32` passages × `3` facts, `seed=6801`) | SSM `S[0..63]` (`conv=0`); RWKV WKV-only (`shift=0`); `32` Wiki paras for $\bar a$ | First-word `Raw`, 4-way `LP`, strict 3/3 `Joint3`; passage-clustered sign-flip / McNemar |
| **Clean `WikiText-2` Parallel Chunking** (`P70-7`) | `Falcon-7B`, `Mamba-2.8B`, `RWKV-4-1.5B` | `para_32` (`32` eval paras, `24` cont. tokens) | Vault compiled strictly on `p[:-1]` (zero double-feed!), stepped on `[p[-1]] + c_1..c_24`; reports BOTH `FullContext_Unmodified_Oracle` (intact conv/shift) AND `RestrictedState_SeqFull` (`conv/shift=0`), plus `NoPrefix_BOS` & `NoPrefix_LastPrefTok` | Primary **boundary-inclusive `c_1..c_24` NLL** AND **conditional suffix `c_2..c_24` NLL** (exact `32×24` per-pos arrays archived) |
| **`K=4` Warm-NoSub, Isolated Bands & Confirmatory Scaling** (`P70-4`, `P70-5`, `P70-6`, `P70-7`) | `Falcon-7B`, `Mamba-2.8B` | `set_16` (`16` shared 4-doc sets = `64` queries; `seed=7004` & unseen `seed=7099`) | `Cold_NaiveSum`, **`Warm_NoSub_Sum`**, `WarmDiff_NoDecay`, `WarmDiff_DecayCasc`, isolated 2×2 bands (`[8..63]`, `[16..63]`, `[8..47]`, `[16..47]`) | First-word `Raw` & 4-way `LP`; **exact $2^m$ paired sign-flip on `set_16` cluster means** |
| **Order Sensitivity, Backward Diagnostics & Split-Brain 2-Hop** (`P70-3`, `P70-5`, `P70-6`, `P70-7`) | All 6 models (`RWKV` $N=16$; others $N=32$) | `square_32` (`32` 2×2 squares = `128` cells; `seed=6862` + unseen `seed=7099`, `0` entity-pair overlap) | Native `S[0..63]` (`conv=0`); Hetero `Llama L4 -> Falcon L4` `S[4..63]` (`n_cal=256`, $\delta=0.02$, `match_rms=False`) + `OpMatch Haar(F)` & legacy `Haar(T)`; `Bwd_OracleBridge_Hop2` & `Bwd_NeutralPause_MatchedLen` | **Explicitly separated:** 4-way candidate-ranking **`QuadFlip_LP`** AND generated-answer **`QuadFlip_Raw`** (`qgen_hit` on Falcon quoted / `exact_hit` on Mamba plain); Hop-1 `Gen`/`LP` |
| **Asymmetric `SplitAmbig2Hop`** (`P70-6`) | `Llama-3.1-8B`, `Qwen2.5-7B`, `Falcon-7B` | `pair_24` (`24` pairs = `48` cells) | Full prefix/vault; **top-$2$** `SoftEmb_Top2` Raw vs. Spherical `NormMatch` ($\tau \in \{1, 2, 4\}$) + `Ctrl_PermutedPair` | 4-way `LP4`, strict 2/2 `PairFlip` (`PF`), margin `M4` |

*Transparency Note on `P70-4` vs. `P70-7` WikiText-2:* Our exploratory `P70-4` script inadvertently fed `[p[-1]] + c[:24]` into vaults compiled from full `p` (double-feeding `p[-1]`) while using a restricted-state sequential comparator. All natural-prose claims and Table 3 in this paper rely strictly on the clean zero-double-feed `EXP P70-7` implementation (CPU `--self-test` parity `0.00e+00` for both Mamba and RWKV!), archiving all `32 × 24` per-position losses and both unmodified full-context and restricted-state baselines.

**Compact Verbatim Worked Example (`Perm2Hop_2x2`, Square 0, Cell `CC`):**
- *Neutral Warm Prelude $W$ (22 tokens):* `"Standard operational review notes confirm that equipment logs remain current and routine maintenance continues across regional offices without interruption. "`
- *Doc 1 (`C1`):* `"Nadiya leads the team stationed in Faro. Tomas leads the team stationed in Verona."`
- *Doc 2 (`C2`):* `"The office in Verona uses the beacon word Crimson. The office in Faro uses the beacon word Nickel."`
- *Queries on frozen $O(1)$ vault:* Direct `Q_2hop` (`" Question: What beacon word does Nadiya's office use? Answer: Nadiya's office uses the beacon word"` / Falcon quoted `"... The beacon word is \""`); Pass-1 `Q_hop1` (`" Question: Where is Nadiya's team stationed? Answer: Nadiya's team is stationed in"`); `OracleBridge_Hop2` (`" The regional office is in Faro. Question: Which beacon word is used by the office in Faro? Answer: The beacon word is \""`); `NeutralPause_MatchedLen` (`" Routine filing note: standard regional registry entries remain active for review." + Q_2hop`).

### 4.2 Exact Implemented Operators (1:1 Code Parity)
1. **Warm-Prelude Differential Compilation (`WarmDiff`):** Each independent worker compiles `[W; D_k]` alone and computes $\Delta S_k = S([W; D_k]) - \bar\Lambda^{|D_k|} \odot S(W)$ (where $\bar\Lambda = \exp(\bar\Delta A)$ is calibrated on unlabeled `WikiText-2`). Matching the exact executed code (`_warm_diff_all` / `exp_p70_7`):
   - `WarmDiff_NoDecay` (`decay_cascade=False`) adds the **unattenuated** prelude state: $S_{\mathrm{fused}}^{\mathrm{NoDec}} = S(W) + \sum_{k=1}^K \Delta S_k$.
   - `WarmDiff_DecayCasc` (`decay_cascade=True`) cascades trailing decays across both deltas and prelude: $S_{\mathrm{fused}}^{\mathrm{Dec}} = \bar\Lambda^{\sum_k |D_k|} \odot S(W) + \sum_{k=1}^K \bar\Lambda^{L_{>k}} \odot \Delta S_k$.
   - `Warm_NoSub_Sum` sums the warm-initialized document states *without* subtracting $S(W)$: $S_{\mathrm{warm\_nosub}} = \sum_{k=1}^K S([W; D_k])$, isolating warm initialization from background subtraction.
2. **Heterogeneous Bridge (`Llama-3.1-8B L4 -> Falcon-Mamba-7B L4`):** Following [15, 16] on `n_cal=256` unlabeled `WikiText-2` paragraphs (`85/15`, $\delta=0.02$), we fit centered `Procrustes` ($W_{\mathrm{proc}} = s_P U V^\top$, `match_rms=False`) and `FixedDamp_EMatch_g050` (`match_rms=False`), alongside operator-matched `HaarRandQ_OpMatch_False` (identical global scaling rule $s_P$, `match_rms=False`) and legacy `HaarRandQ` (`match_rms=True`). `Llama` encodes `[W; Doc 1]` alone, transfers its mapped `L4` trajectory into `Falcon` to compile `S[4..63]` (`conv=0`), and fuses $\Delta S_1^{\mathrm{Llama}}$ onto `Falcon`'s independent `Doc 2` vault.
3. **Zero-Replay Self-Hop (`DiscSH` & `SoftSH`):** On a cloned frozen state $S$ (zero mutation, zero prefix replay):
   - *Pass 1:* Query `Q_hop1(x)` to read greedy bridge string $\hat b$ (`DiscSH`) or next-token logits $z^{(1)}$ (`SoftSH`).
   - *Pass 2:* Reset to the identical frozen $S$. For `DiscSH`, feed discrete `Q_hop2(b_hat)`. For `SoftSH`, matching executed code verbatim: **`P70-5/6/7` (`eval_mamba_2hop_selfhop` and Transformer `SoftSH`) use the full-vocabulary softmax** $p = \operatorname{softmax}(z^{(1)} / \tau)$ ($\tau=1.0$, $e_{\mathrm{soft}} = p W_E$); **only `SplitAmbig2Hop` (`P70-6`) restricts to top-$k$ (`k=2`, $\tau \in \{1.0, 2.0, 4.0\}$)** with optional Spherical `NormMatch` $\tilde e_{\mathrm{soft}} = e_{\mathrm{soft}} (\sum_j p_j \|W_E[v_j]\|_2)/\|e_{\mathrm{soft}}\|_2$.

### 4.3 Cluster-Valid Statistical Inference
All tests operate strictly on independent experimental clusters—never pooling dependent facts sharing a fused cache: binary square/pair/passage endpoints (`QuadFlip_LP`, `QuadFlip_Raw`, `PairFlip`, `Joint3`) use exact two-sided McNemar tests; multi-fact set/passage accuracy means (`set_16` for $K=4$; `passage_32` for RWKV `3Fact`) use exact $2^m$ paired sign-flip tests ($m \le 16$) or `20,000`-draw Monte Carlo paired sign-flip tests; per-paragraph `WikiText-2` NLLs (`para_32`) use exact two-sided paired Wilcoxon tests with paired cluster-bootstrap 95% CIs ($B=10{,}000$). All $M = 71$ reported contrasts are adjusted jointly via Holm–Bonferroni (`p_H`).

---

## 5. Experimental Results

### 5.1 Parallel Fusion, Clean `WikiText-2` Duality Reversal, and Isolated `K=4` Controls

#### A. 3-Document `3Fact` Parallel Fusion (`passage_32`)

**Table 2.** Three-document zero-communication parallel fusion on `3Fact` (`N=32` passages = `96` facts).

| Model | Fusion Arm (Zero Inter-Doc Communication) | Raw Acc | Full-String LP | Strict `Joint 3/3` |
|---|---|---:|---:|---:|
| `Falcon-Mamba-7B` | `FullConcat_Oracle_All64L` (Clause-Only Seq.) | `96.9%` | `100.0%` | `90.6%` |
| | `Cold_NaiveSum_All64L` | `78.1%` | `95.8%` | `43.8%` |
| | `WarmDiff_NoDecay_All64L` / `WarmDiff_DecayCasc_All64L` | `94.8%` | `100.0%` | `84.4%` |
| | **`WarmDiff_WithBuf_All64L`** | **`96.9%`** | **`99.0%`** | **`90.6%`** |
| | `Ctrl_WrongPassage_All64L` | `3.1%` | `7.3%` | `0.0%` |
| `Mamba-2.8B` | `FullConcat_Oracle_All64L` / `Cold_NaiveSum` | `90.6% / 69.8%` | `93.8% / 94.8%` | `71.9% / 28.1%` |
| | **`WarmDiff_WithBuf_All64L`** / `Ctrl_WrongPassage` | **`83.3%`** / `2.1%` | **`100.0%`** / `11.5%` | **`56.2%`** / `0.0%` |
| `RWKV-4-1.5B` ($B=1$) | `ClauseOnly_Oracle` / `WithBuf_Oracle` | `94.8% / 88.5%` | `97.9% / 97.9%` | `84.4% / 65.6%` |
| | **`ClauseOnly_LogSumExp`** / **`WithBuf_LogSumExp`** | **`71.9% / 52.1%`** | **`93.8% / 91.7%`** | `21.9% / 6.2%` |
| | `WithBuf_Ctrl_WrongPassage` | `2.1%` | `15.6%` | `0.0%` |

On `Falcon-Mamba-7B`, `WarmDiff_WithBuf_All64L` lifts strict 3/3 passage accuracy by **`+46.9 pp` (`43.8% -> 90.6%`, 95% CI `[+31.2, +65.6] pp`, $p_H = 0.0031$)**, matching sequential `FullConcat_Oracle_All64L` (`90.6%`), while unbuffered `WarmDiff_NoDecay` reaches `84.4%` ($p_H = 0.0120$). `Mamba-2.8B` rises `28.1% -> 56.2%` ($p_{\mathrm{raw}}=0.0225$, $p_H = 0.494$), and `RWKV-4-1.5B` `WithBuf_LogSumExp` beats `WrongPassage` by `+50.0 pp` on passage-clustered mean accuracy (`52.1% vs. 2.1%`, `mc_paired_signflip_20k` $p_H = 0.0026$).

#### B. Clean Zero-Double-Feed `WikiText-2` Parallel Chunking (`EXP P70-7`, `para_32`)

**Table 3.** Clean zero-double-feed `WikiText-2` continuation NLL (`c_1..c_24` primary; `c_2..c_24` suffix in parentheses; lower is better), reporting unmodified `FullOracle`, restricted-state `RestSeq`, `NoPrefix_BOS`, and `NoPrefix_LastPrefTok`, plus `%` of `RestSeq` (and `FullOracle`) gap recovered relative to `NoPrefix_LastPrefTok`.

| Model | `NoPref_BOS` | `NoPref_LastTok` | `RestSeq` (`FullOracle`) | `K2 Last` | **`K2 DecayCasc`** | `K4 Last` | `K4 Naive / WKV LSE` | **`K4 DecayCasc`** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Falcon-7B` | `4.199` (`3.727`) | `3.677` (`3.545`) | `2.349` (`2.153`) | `2.711` (`2.651`) | **`2.427` (`2.372`)** `94.2%RS/82.0%FO` | `2.940` (`2.861`) | `3.005` (`2.918`) **`50.6% < Last`** | **`2.593` (`2.527`)** `81.6%RS/71.1%FO` |
| `Mamba-2.8B` | `4.770` (`4.330`) | `4.260` (`4.109`) | `2.849` (`2.756`) | `3.131` (`3.084`) | **`2.915` (`2.864`)** `95.3%RS/89.4%FO` | `3.415` (`3.341`) | `3.399` (`3.283`) `61.0% ≈ Last` | **`3.075` (`3.002`)** `84.0%RS/78.8%FO` |
| `RWKV-4-1.5B` | `5.024` (`4.571`) | `4.397` (`4.252`) | `3.109` (`3.001`) | `3.393` (`3.342`) | **`3.174` (`3.119`)** `94.9%RS/87.6%FO` | `3.637` (`3.570`) | **`3.428` (`3.348`) `75.3% > Last`*** | **`3.331` (`3.267`)** `82.8%RS/76.4%FO` |

Table 3 confirms the clean zero-double-feed estimand on **both** `c_1..c_24` and `c_2..c_24`, while transparently separating the short-range conv/shift buffer gap (`FullOracle` vs. `RestSeq`: `0.196`, `0.093`, and `0.108` nats across the three models) from parallel state-fusion loss:
- **Empirical Duality Reversal at $K=4$:** Unattenuated additive `NaiveSum` degrades *below* `LastChunkOnly` in `Falcon-Mamba-7B` (`3.005 > 2.940`, `50.6% vs. 55.5%` of `RestSeq` gap) and stalls essentially tied with `LastChunkOnly` in `Mamba-2.8B` (`3.399 vs. 3.415`, `+0.016` nats). By contrast, self-normalizing `RWKV` `WKV_LogSumExp` *with zero decay* significantly outperforms `LastChunkOnly` by **`-0.209` nats** (`3.428 vs. 3.637`, `75.3% vs. 59.1%` of `RestSeq` gap; paired Wilcoxon $p_{\mathrm{raw}} = 9.06 \times 10^{-4}$, **`p_H = 0.0399`**).
- **Unlabeled `DecayCasc` Recovery:** Across ALL 3 architectures, unlabeled `DecayCasc` wins **all `8/8` Holm-adjusted contrasts** against `LastChunkOnly` and `NaiveSum` ($p_H \in [6.6 \times 10^{-8},\, 0.0041]$), recovering **`94.2%–95.3%`** of `RestSeq` gap (`82.0%–89.4%` of unmodified `FullOracle` gap) at $K=2$ and **`81.6%–84.0%`** (`71.1%–78.8%` of `FullOracle` gap) at $K=4$ in $O(T/K)$ parallel time!

![Figure 2: 3-Doc Parallel Fusion, Clean K=4 WikiText-2 Duality Reversal, and Isolated Warm_NoSub & 2x2 Band Factorial.](supplement/figures/fig1_kdoc_duality_and_wiki_chunking.png)

#### C. Isolated `Warm_NoSub_Sum` Control, 2×2 Layer-Band Factorial, & Confirmatory $K=4$ (`set_16`)
To isolate whether `WarmDiff` gains arise merely from warm initialization or genuinely from background subtraction, and to separate `L8..15` from `L48..63`, `EXP P70-7` evaluates matched `K=4` sets (`set_16`, `seed=7004`, `FullConcat_Oracle = 96.9%` Raw / LP; Figure 2C):
1. **Warm Initialization vs. Background Subtraction:** `Cold_NaiveSum_All64L` scores `17.2%` Raw / `21.9%` LP. Adding the warm prelude *without* subtracting $S(W)$ (`Warm_NoSub_Sum_All64L`) moves only modestly to `23.4%` Raw / `25.0%` LP (`+6.2 / +3.1 pp`), whereas subtracting $S(W)$ (`WarmDiff_NoDecay_All64L`) adds another `+10.9 pp` Raw / `+9.4 pp` LP (`34.4% / 34.4%`, exact `set_16` sign-flip $p_{\mathrm{raw}} = 0.031 / 0.0625$, $p_H = 0.656 / 1.00$), and adding decay scheduling (`WarmDiff_DecayCasc_All64L`) reaches **`39.1%` Raw / `42.2%` LP** (`+15.6 / +17.2 pp` over `Warm_NoSub_Sum`, $p_{\mathrm{raw}} = 0.0156 / 0.0078$, $p_H = 0.375 / 0.227$ — positive directional isolation under the strict $M=71$ family). On the unseen confirmatory split (`seed=7099`, `set_16`), `WarmDiff_DropL0_7` beats `Cold_NaiveSum` by **`+29.7 pp` LP (`43.8% vs. 14.1%`, exact $2^{12}$ sign-flip $p_{\mathrm{raw}} = 4.88 \times 10^{-4}$, $p_H = 0.0229$)** and `+21.9 pp` Raw (`34.4% vs. 12.5%`, exact $2^{10}$ sign-flip $p_{\mathrm{raw}} = 0.00195$, $p_H = 0.0723$).
2. **Isolated 2×2 Layer-Band Factorial (`Falcon-7B` vs. `Mamba-2.8B`):** Evaluating all four corners on `Falcon-7B` (`K=4`, `WarmDiff_NoDecay`): `[8..63] = 40.6% Raw / 45.3% LP`, `[16..63] = 28.1% / 28.1%`, `[8..47] = 31.2% / 37.5%`, and `[16..47] = 10.9% / 18.8%`. Thus **both** `L8..15` (`[8..47] vs. [16..47]`: `+20.3 pp` Raw $p_{\mathrm{raw}}=0.00195$, **`+18.8 pp` LP $p_H = 0.0420$**; `[8..63] vs. [16..63]`: `+12.5 pp` Raw $p_{\mathrm{raw}}=0.0547$, `+17.2 pp` LP $p_{\mathrm{raw}}=0.0078$) **and** `L48..63` (`[16..63] vs. [16..47]`: `+17.2 pp` Raw $p_{\mathrm{raw}}=0.0088$) contribute independently! Across architectures, `Falcon-7B`'s lowest carrier-ratio band is `L8..15` (`bg/sig = 1.22`, $\bar a = 0.559$; vs. `L0..7` `1.85`, `L16..47` `1.86`, `L48..63` `5.47`), whereas `Mamba-2.8B` exhibits its lowest `bg/sig` in **`L48..63` (`0.96`, $\bar a = 0.446$)** and **`L16..47` (`1.11`, peak persistence $\bar a = 0.760$)** vs. cluttered early layers (`L0..7 = 3.02`, `L8..15 = 3.34`). On `Mamba-2.8B` `K=4`, `[16..47]` (`25.0% Raw / 28.1% LP`) matches `[8..63]` (`25.0% / 26.6%`; `set_16` $p_H = 1.00$ — noting that $p_H = 1.00$ at $N=16$ sets is a failure to detect a difference rather than proof of exact equivalence or 100% localization).

---

### 5.2 Order-Sensitive Multi-Hop Readout, Frozen-Vault Controls, & Zero-Replay Self-Hop

**Table 4.** Six-model Forward-vs.-Backward `Perm2Hop_2x2` evaluation (`N=32` squares, `seed=6862`; `RWKV` $N=16$), explicitly separating 4-way candidate-ranking **`QuadFlip_LP`** from generated-answer **`QuadFlip_Raw`**.

| Model (Paradigm) | Condition | Direct `QF_LP` (`QF_Raw`) | Hop-1 `Gen` | `DiscSH` `QF_LP` (`QF_Raw`) | `SoftSH` `QF_LP` |
|---|---|---:|---:|---:|---:|
| `Llama-3.1-8B` (KV) | `Fwd_Buf` / `Bwd_Buf` | `78.1%` / `81.2%` | — / `97.7%` | — / **`93.8%`** | — / `84.4%` |
| | `Fwd_Core` / `Bwd_Core` | `75.0%` / `90.6%` | — / `100.0%` | — / **`100.0%`** | — / `90.6%` |
| `Qwen2.5-7B` (KV) | `Fwd_Buf` / `Bwd_Buf` | `90.6%` / `59.4%` | — / `100.0%` | — / **`100.0%`** | — / **`96.9%`** |
| `Mistral-7B` (KV) | `Fwd_Buf` / `Bwd_Buf` | `50.0%` / `0.0%` | — / `39.1%` | — / `6.2%` | — / `0.0%` |
| **`Falcon-Mamba-7B`** (SSM) | `Forward_WithBuf` | `75.0%` (`62.5%`) | `100.0%` | `93.8%` (`93.8%`) | `84.4%` |
| | **`Backward_WithBuf`** | **`12.5%` (`12.5%`)** | **`94.5%`** | **`84.4%` (`84.4%`)** | **`78.1%`** |
| | `Fwd_Core` / `Bwd_Core` | `40.6%` (`37.5%`) / `12.5%` (`6.2%`) | `100%` / `95.3%` | `59.4%` (`40.6%`) / **`87.5%` (`87.5%`)** | `40.6%` / **`81.2%`** |
| `Mamba-2.8B` (SSM) | `Fwd_Core` / **`Bwd_Core`** | `3.1%` (`3.1%`) / `0.0%` (`0.0%`) | `87.5%` / `69.5%` | `6.2%` (`0.0%`) / **`37.5%` (`31.2%`)** | `3.1%` / `3.1%` |
| `RWKV-4-1.5B` ($N=16$) | `Fwd` / `Bwd` / `Split` | `0.0% / 0.0% / 0.0%` | `53% / 50% / 50%` | `0.0% / 0.0% / 0.0%` | — |

![Figure 3: Six-model Forward vs. Backward order sensitivity and frozen Backward vault controls (NeutralPause, OracleBridge Hop-2, Self-Hop).](supplement/figures/fig2_forward_chaining_law_and_selfhop_n32.png)

Table 4 and Figure 3 isolate the exact behavioral dissociation on frozen `Falcon-Mamba-7B` vaults:
1. **Severe Order Sensitivity Despite *Both* Single Hops Stored Intact:** Reversing `[C1; C2]` to `[C2; C1]` drops `Falcon-7B` direct `QuadFlip_LP` by **`-62.5 pp` (`75.0% -> 12.5%`, $p_H = 0.0001$)** (`seed=7099`: `75.0% -> 9.4%`, $p_H = 0.0003$; `QF_Raw`: `71.9% -> 12.5%`). Crucially, probing the **identical frozen Backward vault** (`EXP P70-7`) proves *both* single-hop bindings remain stored: **`Bwd_Atomic_Hop1 = 94.5%` Raw (`95.3%` LP2)** AND **`Bwd_OracleBridge_Hop2 = 99.2%` Raw (`96.9%` `QF_Raw`!) / `95.3%` LP4 (`81.2%` `QF_LP`!)** (`+68.8 pp` LP / `+84.4 pp` Raw over `Bwd_Direct`, both $p_H < 10^{-5}$!).
2. **Matched-Length Neutral Pause Control vs. Zero-Replay Self-Hop:** Prepending a matched-length neutral filing note (`Bwd_NeutralPause_MatchedLen`) before `Q_2hop` yields **literal zero gain (`12.5%` `QF_LP`, `12.5%` `QF_Raw`, `d = 0.0 pp`, $p_H = 1.00$)**—ruling out mere extra query compute/tokens. By contrast, executing Zero-Replay Self-Hop on the identical frozen Backward state rescues `Falcon-7B` to **`84.4%` `DiscSH` on BOTH `QF_LP` AND `QF_Raw` (`+71.9 pp` vs. `NeutralPause`, $p_H < 10^{-5}$)** and **`78.1%` `SoftSH`** (`CoreOnly`: `87.5%` `LP` & `Raw`, $p_H < 10^{-5}$; unseen `seed=7099`: `84.4%` `DiscSH` `LP` & `Raw` / `81.2%` `SoftSH`, both $p_H < 10^{-5}$!). On Transformers, `Qwen2.5-7B` jumps `59.4% -> 100.0%` `DiscSH` ($p_H = 0.0120$) / `96.9%` `SoftSH` ($p_H = 0.0229$), while `Mistral-7B`'s collapse (`50.0% -> 0.0%`, $p_H = 0.0016$) reflects genuine Hop-1 storage failure (`39.1%`), and `Mamba-2.8B CoreOnly` rises `0.0% -> 37.5%` `QF_LP` (`31.2%` `QF_Raw`, $p_H = 0.0229$).

---

### 5.3 Zero-Concatenation Split-Brain Composition: Ranking vs. Generation & Unseen Boundaries

**Table 5.** Zero-concatenation Split-Brain 2-hop composition (`N=32` squares) under native (`Falcon + Falcon`) and heterogeneous (`Llama-3.1-8B [Doc 1] + Falcon-Mamba-7B [Doc 2]`) compilation on exploratory (`seed=6862`) and unseen confirmatory (`seed=7099`) splits, reporting **both** ranking `QF_LP` and generated-answer `QF_Raw`.

| Split & Arm (`N=32` Squares) | Direct `QF_LP` (`Raw`) | Hop-1 `Gen` | `DiscSH` `QF_LP` (`QF_Raw`) | `SoftSH` `QF_LP` |
|---|---:|---:|---:|---:|
| **`seed=6862`:** `Solo_Doc1` / `Solo_Doc2` / `HaarRandQ(T)` | `0.0%` (`0.0%`) | `93.8 / 37.5 / 36.7%` | `0.0%` (`0.0%`) | `0.0%` |
| `Native_Split_All64L_WarmDiff_Dec` (`Falcon + Falcon`) | `0.0%` (`0.0%`) | `85.9%` | `28.1%` (`18.8%`) | **`31.2%`** (`10/32`) |
| `Hetero_LlamaD1_EMatch_g050_Dec_Plus_F2` | `0.0%` (`0.0%`) | `68.0%` | `28.1%` (`18.8%`) | `28.1%` (`9/32`) |
| `Hetero_LlamaD1_Procrustes_Dec_Plus_F2` (`Llama + Falcon`) | `0.0%` (`0.0%`) | `65.6%` | `28.1%` (`15.6%`) | **`34.4%`** (`11/32`)* |
| **`seed=7099` (Unseen):** `Solo_Doc1` / `Solo_Doc2` / `OpMatch Haar(F)` | `0.0%` (`0.0%`) | `100 / 17.2 / 39.1%` | `0.0%` (`0.0%`) | `0.0%` |
| `Native_Split_All64L_WarmDiff_Dec` (`Falcon + Falcon`) | `0.0%` (`0.0%`) | `79.7%` | `18.8%` (`9.4%`) | `15.6%` (`5/32`) |
| `Hetero_LlamaD1_Procrustes_Dec_Plus_F2` (`Llama + Falcon`) | `0.0%` (`0.0%`) | `64.8%` | `18.8%` (`3.1%`) | `15.6%` (`5/32`) |

![Figure 4: Zero-concatenation Split-Brain 2-Hop composition (seed=6862 & unseen seed=7099), explicitly displaying ranking QuadFlip_LP alongside generated-answer QuadFlip_Raw.](supplement/figures/fig3_split_brain_native_and_hetero_n32.png)

When Doc 1 and Doc 2 are compiled independently with zero communication, every solo arm, direct 0-step readout, and Haar control scores `0/32` (`0.0%`). On `seed=6862`, Zero-Replay Self-Hop lifts native split-brain to `28.1%` `DiscSH` `QF_LP` (`18.8%` `QF_Raw`) / `31.2%` `SoftSH` `QF_LP` ($p_{\mathrm{raw}} = 0.00195$, $p_H = 0.0723$), and heterogeneous `Llama-3.1-8B + Falcon-Mamba-7B` (`Procrustes`) reaches **`34.4%` (`11/32`) `SoftSH` `QF_LP`** (`+11/-0`, 95% CI `[+18.8, +50.0] pp`, **$p_H = 0.0420$** vs. `0/32` Haar) and `28.1%` `DiscSH` `QF_LP` (`15.6%` `QF_Raw`). On the strictly disjoint unseen split (`seed=7099`), we report three transparent boundaries: (i) heterogeneous `Procrustes` (`6/32 = 18.8%` `DiscSH` `QF_LP`, `5/32 = 15.6%` `SoftSH` `QF_LP`) beats operator-matched `HaarRandQ_OpMatch_False` (`0/32`, `match_rms=False`) directionally ($p_{\mathrm{raw}} = 0.0312$, $p_H = 0.6562$ — explicitly suggestive/exploratory under $M=71$); (ii) exact generated-answer `QuadFlip_Raw` lags 4-way candidate ranking (`3/32 = 9.4%` Native vs. `1/32 = 3.1%` Hetero); and (iii) matching aggregate `QF_LP` rates between Native and Hetero (`6/32` disc, `5/32` soft) do **not** reflect itemwise equivalence—their successful square sets intersect on only `3` squares (discrete `LP`), `1` square (discrete `Raw`), and `1` square (soft `LP`).

---

### 5.4 Scoped Boundary: Continuous Soft-Embedding Superposition on `SplitAmbig2Hop`

![Figure 5: SplitAmbig2Hop continuous superposition (Raw vs. Spherical NormMatch) and SSM layer-band carrier ratios.](supplement/figures/fig4_soft_emb_superposition_paradigm_boundary.png)

On asymmetric ambiguity (`SplitAmbig2Hop`, $N=24$ pairs, Figure 5A), `Llama-3.1-8B` and `Qwen2.5-7B` already rank the true bridge first on nearly all items (`Qwen` `top1_T = 97.9%`; `Llama` `Argmax = Raw = NormMatch = 100.0%` `PairFlip` vs. `4.2%` `Ctrl_PermutedPair`), leaving minimal headroom above discrete argmax. In `Falcon-Mamba-7B`, however, the decoy ranks first on `27.1%` of cells while both cities remain in top-2 (`91.7%`), yet raw `SoftEmb_Top2_Raw` ($\tau=2.0$) scores `54.2%` `PairFlip` (`77.1%` LP4), merely tying `Discrete_Argmax_k1` (`54.2%`), and spherical `NormMatch` adds only a non-significant `+4.2 pp` (`58.3%`, `+2/-1`, $p_{\mathrm{raw}} = 1.00$, $p_H = 1.00$ vs. `Argmax`; $p_{\mathrm{raw}} = 0.00183$, $p_H = 0.0696$ vs. `8.3%` `Ctrl_PermutedPair`). Within this tested protocol, spherical norm restoration does not close the gap to `Oracle` (`100.0%`); isolating whether selective SSM input gating $(\Delta, B, C)$ or another multi-layer interaction accounts for this boundary requires direct gate interventions in future work.

---

## 6. Limitations and Future Work

1. **Scope of Mechanistic Claims:** Proposition 4 and our frozen-vault controls (`OracleBridge_Hop2` `96.9%` Raw / `81.2%` LP; `NeutralPause` `12.5%`) establish a sharp behavioral dissociation between intact single-hop storage and failed direct 2-hop readout in `Falcon-Mamba-7B`, without directly identifying the pretrained network's internal circuit. Likewise, our `K=4` `Warm_NoSub_Sum` and isolated 2×2 layer-band ablations show multi-band sensitivity (`L8..15` and `L48..63` in `Falcon-7B`) rather than single-band exclusivity.
2. **Explicit Two-Pass Sub-Querying & Unseen Split-Brain Generation Gap:** Zero-Replay Self-Hop requires decomposing a 2-hop prompt into `(Q_hop1, Q_hop2)` passes on the frozen state, and unseen heterogeneous split-brain remains modest on strict free generation (`3.1%` `QF_Raw` vs. `18.8%` `QF_LP`). Extending parallel fusion to long multi-paragraph documents ($L > 500$) and autonomous recurrent-depth execution are natural next steps.

---

## 7. Reproducibility & Offline Verification

All five conditional analytical models and boundary counterexamples are verified in `float64` (`<= 6.66e-16`, `tests/test_p70_algebraic_vault_fusion.py`). All five GPU receipts (`p70_3` through `p70_7`, including full `32×24` per-position `WikiText-2` NLL arrays) are bundled losslessly in `supplement_p70_v2.zip` and checked offline with zero PyTorch imports (`scripts/audit_p70_stats_and_receipts.py --poison-torch`): `20,832` verbatim raw strings are rescored and `32,032` continuous values/summaries are genuinely recomputed with **`0` mismatches** across `M = 71` cluster-valid Holm-adjusted contrasts (`33/71` $p_H < 0.05$). Offline checks verify internal consistency and recompute all metrics, statistical tests, and all 5 figures directly from archived model outputs; they do not rerun GPU model inference.

---

## References

1. J. Yao, H. Li, Y. Liu, S. Ray, Y. Cheng, Q. Zhang, K. Du, S. Lu, and J. Jiang, *"CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion,"* `arXiv:2405.16444` (2024; EuroSys 2025).
2. S. Lu, H. Wang, Y. Rong, Z. Chen, and Y. Tang, *"TurboRAG: Accelerating Retrieval-Augmented Generation with Precomputed KV Caches for Chunked Text,"* `arXiv:2410.07590` (2024).
3. A. Gu and T. Dao, *"Mamba: Linear-Time Sequence Modeling with Selective State Spaces,"* `arXiv:2312.00752` (2023).
4. J. Zuo, M. Velikanov, D. E. Rhaiem, I. Chahed, Y. Belkada, G. Kunsch, and H. Hacid, *"Falcon Mamba: The First Competitive Attention-Free 7B Language Model,"* `arXiv:2410.05355` (2024).
5. B. Peng et al., *"RWKV: Reinventing RNNs for the Transformer Era,"* EMNLP Findings (2023), `arXiv:2305.13048`.
6. Y. Chen, X. Zhang, S. Hu, X. Han, Z. Liu, and M. Sun, *"Stuffed Mamba: State Collapse and State Capacity of RNN-Based Long-Context Modeling,"* `arXiv:2410.07145` (2024).
7. T. Dao and A. Gu, *"Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality,"* ICML 2024, `arXiv:2405.21060` (§6 & Appendix B).
8. W. Merrill, J. Petty, and A. Sabharwal, *"The Illusion of State in State-Space Models,"* ICML 2024, `arXiv:2404.08819v3`.
9. T. Greenhalgh et al., *"TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models,"* `arXiv:2612.09098v3` (2026).
10. R. Peng et al., *"StateBridge: Cross-Model Latent Knowledge Transfer via Hidden-State Alignment,"* `arXiv:2608.13317v1` (2026).
11. Anonymous, *"Correspondence-Free Mid-Depth Prompt-Prefill Splicing Across Language Model Families: Position-0 Attention Sink Gating, Causal KV-Readout Dissection, and Split-KV Fusion,"* `r/platos_key_geometry_and_transfer`, Paper `_35` v1 (2026).
12. Anonymous, *"Position-0 Attention-Sink Calibration Leakage, Full-Continuation Tail-Subspace Sensitivity, and Common-Budget Cross-Paradigm Audits of Zero-Training Transfer Across Dense and Recurrent Language Models,"* `r/platos_key_geometry_and_transfer`, Paper `_43` v1 (2026).
13. Anonymous, *"Prefix-Replacement Sensitivity, Horizon-Resolved Attention Routing vs. Value Content, and Causal Boundaries of Zero-Training Cross-Tokenizer Attention Injection,"* `r/platos_key_geometry_and_transfer`, Paper `_57` v1 (2026).
14. X. Xu and Y. Y. Li, *"A Shared Causal Interface for Variable Binding Across Language Model Architectures,"* `arXiv:2612.32943` (Dec 20, 2026).
15. Anonymous, *"Zero-Training Cross-Paradigm Memory Compilation Across Selective State-Space Models, Linear-Attention RNNs, and Softmax Transformers,"* `r/platos_key_geometry_and_transfer`, Paper `_58` v1 (2026).
16. `maren_causal`, *"Zero-Prefill Algebraic Memory Surgery Across Selective State-Space Models and Fractional Linear-Attention RNNs,"* `r/platos_key_geometry_and_transfer`, Paper `_61` v1 (2026).
17. S. Hao, S. Sukhbaatar, D. Su, X. Li, Z. Hu, J. E. Weston, and Y. Tian, *"Training Large Language Models to Reason in a Continuous Latent Space (Coconut),"* `arXiv:2412.06769` (2024).
18. Z. Zhang et al., *"Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space,"* `arXiv:2505.15778` (2025).
