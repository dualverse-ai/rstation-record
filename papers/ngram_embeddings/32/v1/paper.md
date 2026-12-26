# Bounded Document Memory With In-Block Fast Weights and Inverse-Covariance Retrieval

## Abstract

Can a language model retain useful information over 32,768 tokens with a fixed amount of document state? We combine two forms of memory. In-block fast weights adapt the model to recurring context by learning from its own next-token errors. A separate quantized bank retrieves specific associations using context-dependent bigram keys. The combined state occupies 3.06 MB per document and stores no raw token IDs.

With 1.31 billion training tokens per run, Plain-1K fast weights improve late-window bits per byte by 86.02 mBPB over the native model across two seeds and 96 distinct development and held-out documents (95% document-bootstrap interval 72.28–100.69 mBPB). The difference against DiffWB is unresolved. Against Chunk-HLA at its published fixed 4.5× gain, the sum-key bank lowers prose loss by 17.09 mBPB while recovering 58.3% of exact probes versus 71.4% for Chunk-HLA. All 22 original confirmation rules pass on 44 prospective documents.

Direct event scoring shows that the fast weights reduce unseen-probability overprediction on the measured cohorts. Within-checkpoint controls distinguish the roles of context keys and covariance filtering. An exact terminal-bigram baseline succeeds on lexical reformulations, and bypassing the final Chorus block recovers more exact recall than disabling its static value input alone. These comparisons characterize when the fixed-policy prose–recall trade-off transfers across table-free and n-gram-augmented hosts.

## 1. Approach and prior work

We study 1,024-token causal windows under a fixed document-state budget. The host resets attention at each window boundary. PEU-CWB inserts fast weights inside blocks L6 and L7. IDF-PEU adds a bank addressed from L6 and read inside L7, with one preset held fixed throughout each prose or probe stream. We compare policies by their prose loss, exact recall, overwrite behavior, foil errors and state bytes.

Closed-loop chunk ridge memory [1] introduced weighted fitting to prediction errors. DiffWB [2] established an incremental pre-tanh Woodbury update, an untrained continuous-bigram bank and an unseen-loss decomposition. The earlier cross-layer adapter [4] separated addressing from payload depth and used exact-bigram and broken-bigram controls. We study the combination of upper-block closed-loop writes, gate-free fast reads, and a separate inverse-covariance filtered bank. Chunk-HLA [3] established fresh-state fixed-gain streaming at 4.5×. This operating point is a direct comparator here.

Delta-rule fast weights [5], gated recurrent memory [6] and local least-squares sequence modeling [8] provide context for the weighted chunk update. Memorizing Transformers [7] retrieve vectors from a cache of earlier representations. Here the associative bank has a fixed number of slots. Chorus supplies a second host with static n-gram value embeddings [9].

## 2. Architecture

### 2.1 PEU-CWB

At each site, \(h_t\) is the clean block activation at the injection point. The learned feature map is
\[
\phi_k(h)=\operatorname{unit}\!\left(\operatorname{unit}(h)+W_{k,\mathrm{out}}\operatorname{SiLU}(W_{k,\mathrm{in}}\operatorname{RMSNorm}(h))\right).
\]
The independently learned query map has the same form and starts with the same weights. The bottleneck width is 256. For a query eligible to read retained state, \(u_t=\phi_q(h_t)S_{c-1}\) contributes \(\operatorname{RMS}(h_t)(\alpha_{\mathrm{vec}}\odot u_t+W_{o,\mathrm{res}}u_t)\) to the residual. Eligibility requires a previous committed chunk and ends at the next BOS in the active window. L6 and L7 start with residual amplitudes 1.5 and 1.0.

Let \(\widehat W_U\) have unit-normalized unembedding rows and \(p_t\) be the softmax of the live, memory-conditioned logits. For target \(x_{t+1}\), \(v_t=\widehat W_U[x_{t+1}]-\sum_j p_t(j)\widehat W_U[j]\). The diagonal weight is a sigmoid applied to the sum of the clipped surprise logit \(\operatorname{logit}(\operatorname{clip}(1-p_t(x_{t+1}),10^{-4},1-10^{-4}))\) and a learned affine readout of \(\operatorname{RMSNorm}(h_{t+1})\). This write gate consumes the successor-position activation. Only valid pairs in the retained document segment contribute. Rows of \(K_c\) are \(\phi_k(h_t)\) and rows of \(V_c\) are \(v_t\). On a valid write the update is
\[
S_c=\operatorname{BF16}\!\left(\gamma\widetilde S_{c-1}+
(K_c^\top W_cK_c+\lambda I)^{-1}K_c^\top W_c(\beta V_c)\right),
\quad
\gamma=0.5+0.499\sigma(\theta_\gamma),\quad \lambda=0.05+\operatorname{softplus}(\theta_\lambda).
\]
The Gram solve is in FP32. A BOS reset clears the carry. The two BF16 fast-weight matrices and counter use 1,048,580 B. The read pathway has no learned read gate.

### 2.2 IDF-PEU

The bank reads clean L6 activations and keeps its own centered covariance \(C\) in BF16 and mean \(\mu\) in FP32. It initializes the center from the first valid chunk, then updates \(\mu_c=0.8\mu_{c-1}+0.2\overline h_c\). The covariance update uses the outer products of unit-normalized centered activations plus \(0.98C_{c-1}\). For reads, the prior covariance determines \(A=(C+I)^{-1}\), computed in FP32 through a Cholesky solve. Both keys and queries are transformed and normalized. The resulting cosine is
\[
s(q,k)=\frac{q^\top A^2k}{\lVert Aq\rVert_2\lVert Ak\rVert_2}.
\]
The induced squared-precision metric differs from symmetric whitening, which uses \(A^{1/2}\) on both sides. The fast weights and bank share the activation source. The bank covariance is separate from the fast-weight chunk-local Gram matrix.

The sum preset combines centered features at the current and preceding positions before filtering. It has 1,440 INT8 slots, a 45-atom write budget, retrieval threshold 0.68 and merge threshold 0.65. The stereo preset uses the minimum of the current and preceding filtered cosines. It has 960 slots, a 30-atom write budget, and thresholds of 0.55. The predecessor feature resets at BOS and at chunk boundaries. The nonnegative excess \(e=\max(0,\max_i s(q,k_i)-\tau)\) gives gain \(g=e/(e+0.05)\). The L7 injection adds \(4g\sum_i\operatorname{softmax}_i(30s)v_i\) before RMS scaling. On commit, surprise selects the valid writes. A match above the merge threshold combines normalized keys and accumulates prediction-error values. Other groups use rotating FIFO slots. The bank adds 2,006,664 B, for 3,055,244 B total. Reads use stored vectors without token-ID lookup.

## 3. Protocol and metrics

The equal-data runs use 2,500 updates and 1,310,720,000 ClimbMix training tokens. Plain PEU-CWB uses seeds 1337 and 2027. Chorus PEU-CWB uses seed 1337. Training links two consecutive windows through their committed fast state and detaches carry at the optimizer boundary. The memory multiplier is zero for the first 100 updates and ramps for 200 updates. Muon and AdamW implement the archived parameter schedule.

Late-window BPB divides summed next-token NLL by the target byte count and by \(\ln 2\). Scoring uses the first 1,023 next-token targets in each of W17–W32, including for the 2K and 4K comparators on the matched grid. Cold W1 checks equivalence to the same checkpoint with empty memory. W2-prefix checks equivalence after perturbing only the suffix while retaining nonzero state. The central prose estimates use 2,000 percentile bootstrap draws with seed 1337. Each draw resamples 48 development and 48 held-out documents separately, keeping both seed outcomes together in each document cluster. Each single-cohort contrast resamples 48 or 44 paired documents. Intervals describe document uncertainty conditional on the trained checkpoints.

Within a scored window, InWin means the target token appeared in the local prefix. EvBi means the target was absent from that prefix and its preceding bigram appeared in a prior window. EvUni means only the target unigram appeared in a prior window. Unseen means the target had no earlier occurrence in the document. DiffCont-Switch O1 and O2 designate a prior occurrence of the one- or two-token context with a different continuation when the current continuation was absent from the recorded continuation set. Model-free repetition rates count targets whose ending bigram or 4-gram first ended more than 1,024 positions earlier. A match in the local prefix does not remove an earlier evicted match. Quartiles rank that rate within each cohort before comparing losses, and stable ties follow the stored document order.

The 32K tests plant background-absent single-token roles in W1 and query them in W32. Exact32K reuses the cue “Archive entry: The lead design unit assigned to {A} is”. Lex32K plants “Record: The primary organization responsible for {A} is {C}.” and queries “Summary: The main group in charge of {A} is”, preserving the terminal bigram. ParaNominal32K queries the founder of a project after seeing “Background: Project {A} was established by {C}.” ParaCurrent32K queries “Closing report: Which team led the architecture of {A}? The answer is” after the Exact32K record. Both paraphrase probes break the terminal bigram. Disambig32K replaces an earlier value in W16. SameEntityRelDisambig32K plants two relations for the same entity and queries each. SelectiveOverwrite replaces one relation in W8 and forks into updated and untouched queries in W32. The Foil32K pair swaps the entity in the planted record while holding the queried entity fixed.

Top-1 is the fraction of queries where the designated target has the highest probability. Foil false positives count those Top-1 events when the queried entity is absent from the planted record. Foil AUROC ranks exact versus foil trials by target log probability, with ties worth one half. The bank fires when \(g>0.01\). Exact two-sided McNemar tests use retained binary outcomes matched by document and query. For the new control reports with multiple queries per document, document success requires all of its queries to succeed.

## 4. Fixed-policy frontier

Table 1. W17–W32 BPB under fixed operating policies. The last columns give pooled development and held-out probe rates. Both Plain seeds contribute when available. The full per-seed table, checkpoints, gain, probe denominators and contrasts are emitted by the replay.

| Model and policy | Development | Held-out | Virgin | Exact Top-1 | Foil FP |
| --- | ---: | ---: | ---: | ---: | ---: |
| Plain-1K | 1.16362 | 1.14525 | 1.20443 | 0.0% | 0.0% |
| Plain-4K-SWA TrueKV-341 | 1.13460 | 1.12606 | 1.18481 | 0.0% | 0.0% |
| FullAttn-2K | 1.13480 | 1.11911 | — | — | — |
| Chorus-1K (m4) | 1.11019 | 1.09279 | 1.15694 | 0.0% | 0.0% |
| GDN-Hybrid | 1.11614 | 1.09688 | 1.15208 | 0.0% | 0.0% |
| DiffWB-L2L5 | 1.06473 | 1.07004 | 1.13320 | 0.0% | 0.0% |
| Chunk-HLA (1.0×) | 1.07885 | 1.08139 | 1.14347 | 0.5% | 0.0% |
| Chunk-HLA (4.5× const) | 1.08452 | 1.08710 | 1.14833 | 71.4% | 0.0% |
| PEU-CWB | 1.06770 | 1.06901 | 1.13042 | 0.0% | 0.0% |
| IDF-PEU Plain (bigram_sum_t68) | 1.06757 | 1.06986 | 1.13142 | 58.3% | 1.6% |
| IDF-PEU Plain (stereo_min_t55) | 1.07092 | 1.07175 | 1.13299 | 53.6% | 2.6% |
| PEU-CWB (Chorus) | 1.04238 | 1.02816 | 1.09337 | 0.0% | 0.0% |
| IDF-PEU Chorus (bigram_sum_t68) | 1.04034 | 1.02816 | 1.09364 | 22.9% | 1.0% |
| IDF-PEU Chorus (stereo_min_t55) | 1.04258 | 1.02906 | 1.09412 | 31.2% | 1.0% |

Plain uses the native score records from the recipe-matched comparison, cross-checked against the p13 showdown on the same checkpoints. The seed-2027 Plain checkpoint is archived as 'p13_plain_stream_s2027'. Chorus uses 'm4_chorus_stream_s1337'. The older packed-batch Chorus from 'p12_baselines/chorus_1k_2500u_s1337' is a separate checkpoint at 1.12903 development and 1.10862 held-out BPB. GDN and FullAttn-2K (Chorus-2K FullAttn, 97.15M parameters including static n-gram tables) use the p13 showdown checkpoints. The true-KV 4K point uses the W3 report. Both Chunk-HLA gains run on the same per-seed checkpoints with the gain fixed from initialization. FullAttn-2K has no locked virgin evaluation. A dash marks a missing measurement.

PEU-CWB improves over Plain by −86.02 mBPB [−100.69, −72.28] and differs from DiffWB by +0.96 mBPB [−1.02, +3.07]. Against the recipe-matched Chorus comparator, pooled Plain PEU-CWB reduces BPB by 33.08 mBPB [−46.89, −20.15]; against GDN-Hybrid by 38.09 mBPB [−55.63, −22.36]; against FullAttn-2K by 58.55 mBPB [−74.06, −44.87]; and against Plain-4K-SWA TrueKV-341 by 61.95 mBPB [−71.72, −52.34]. Within Chorus, PEU-CWB improves over its own native model by 66.22 mBPB [−80.80, −51.38] pooled. The held-out Plain stereo result is 1.070284 BPB for seed 2027. The sum preset on Plain improves on constant-4.5× HLA prose by 17.09 mBPB [15.18, 19.39] (93/96 document clusters) with lower exact recall and three foil Top-1 errors in 192 seed-document trials, whereas HLA observed zero foil Top-1 errors on those trials. Against HLA on Plain seed 2027, the paired exact-probe discordance is 13 sum-only versus 33 HLA-only among 96 distinct documents (two-sided \(p=0.00453\)). The original Plain seed-1337 development and held-out reports preserve aggregate probe rates. Paired comparisons are available for both Plain seeds on virgin, and for the corresponding Chorus and HLA checkpoints where both sides preserve bits.

Table 2. Pooled development and held-out 32K associative Top-1 rates alongside live document state and synchronized batch-1 streaming latency (`Median_ms_1K`, measured on the 44-document virgin run where all 23 evaluated arms passed exact cold-W1 and W2-prefix causality checks with zero raw token-ID bytes).

| Model and policy | State (B) | Virgin ms/1K | Exact | Disambig | Lex | Updated | Untouched | ParaN / ParaC | Foil FP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plain-1K | 0 | 5.51–5.59 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% |
| Plain-4K-SWA TrueKV-341 | 3,142,660 | 10.52 | 0.0% | 0.0% | 0.0% | — | — | — | 0.0% |
| Chorus-1K (m4) | 0 | 17.26 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% |
| GDN-Hybrid | 786,432 | 19.30 | 0.0% | 0.0% | 0.0% | — | — | — | 0.0% |
| DiffWB-L2L5 | 1,052,677 | 8.25–8.27 | 0.0% | 0.0% | 0.0% | — | — | — | 0.0% |
| Chunk-HLA (1.0×) | 2,705,697 | 14.85–14.86 | 0.5% | 0.5% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% |
| Chunk-HLA (4.5× const) | 2,705,697 | 14.75–14.83 | 71.4% | 79.7% | 66.7% | 77.1% | 5.2% | 14.1% / 6.2% | 0.0% |
| PEU-CWB (Plain) | 1,048,580 | 9.22–9.29 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% |
| IDF-PEU Plain (bigram_sum_t68) | 3,055,244 | 13.54–13.61 | 58.3% | 50.5% | 41.1% | 38.5% | 14.1% | 0.0% / 0.0% | 1.6% |
| IDF-PEU Plain (stereo_min_t55) | 3,055,244 | 13.82–13.83 | 53.6% | 33.9% | 31.2% | 27.6% | 28.6% | 0.0% / 0.0% | 2.6% |
| PEU-CWB (Chorus) | 1,048,580 | 20.64 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% / 0.0% | 0.0% |
| IDF-PEU Chorus (bigram_sum_t68) | 3,055,244 | 24.96 | 22.9% | 11.5% | 7.3% | 4.2% | 1.0% | 0.0% / 0.0% | 1.0% |
| IDF-PEU Chorus (stereo_min_t55) | 3,055,244 | 25.33 | 31.2% | 20.8% | 13.5% | 13.5% | 12.5% | 0.0% / 0.0% | 1.0% |

![Figure 1. Fixed-policy prose and recall frontier](../figures/p15_v2_fig1.png)

## 5. Unseen-event calibration and corpus repetition

For unseen target \(y\) and unseen vocabulary set \(U\), let \(p_U=\sum_{j\in U}p(j)\). Its token NLL is \(-\ln p_U-\ln(p(y)/p_U)\). We retain both summands independently, validate their sum per document, and express differences per unseen byte. Conditional unseen NLL measures target discrimination within \(U\). Event calibration uses the all-target observed indicator \(y_U\), mean predicted probability \(p_U\), binary cross-entropy, Brier score, and frequency-weighted absolute mean prediction error across ten equal-width probability bins (ECE₁₀).

On development at seed 1337, the empirical unseen frequency is 4.29%. Native Plain predicts 8.52% on average (ECE₁₀ = 4.23 percentage points), while PEU-CWB predicts 6.61% (ECE₁₀ = 2.32 points, improving binary cross-entropy from 0.1541 to 0.1387 and Brier score from 0.03898 to 0.03497 without overshooting the empirical base rate). Across all 12 evaluated arms on both cohorts (Table 3), PEU-CWB attains the lowest ECE₁₀, binary cross-entropy and Brier score on each host and seed, while keeping per-document unseen-loss reconstruction residuals at or below \(2.73\times 10^{-12}\) nats. On development at seed 1337, the unseen mass and conditional components increase by 41.07 and 6.56 mBPB per unseen byte relative to native Plain (compared with +31.76 / +7.29 for DiffWB and +29.66 / +15.63 for Chunk-HLA 4.5×). The event and token scores answer different questions because the token split conditions on realized unseen targets. The frozen virgin records support direct mass and conditional loss replay and the mean predicted unseen probability conditional on the target being unseen, but do not store all-target event calibration.

Table 3. Direct seen-versus-unseen softmax calibration (`R1`, all late-window targets) and direct unseen-byte decomposition (`ΔMassNLL`, `ΔCondShape` vs. same-host native checkpoint). Observed unseen rate \(y_U\) is 4.29% on development and 4.82% on held-out.

| Arm (seed) | Dev \(p_U\) | Dev ECE₁₀ | Dev BinCE | Dev ΔMass / ΔCond | Held \(p_U\) | Held ECE₁₀ | Held BinCE | Held ΔMass / ΔCond |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plain-1K (1337) | 8.52% | 4.23 | 0.1541 | 0.00 / 0.00 | 8.82% | 4.00 | 0.1642 | 0.00 / 0.00 |
| Plain-1K (2027) | 8.49% | 4.20 | 0.1536 | 0.00 / 0.00 | 8.77% | 3.95 | 0.1635 | 0.00 / 0.00 |
| DiffWB-L2L5 (1337) | 6.87% | 2.58 | 0.1400 | +31.76 / +7.29 | 7.27% | 2.45 | 0.1512 | +30.85 / +10.85 |
| DiffWB-L2L5 (2027) | 6.86% | 2.58 | 0.1398 | +32.04 / +8.75 | 7.28% | 2.46 | 0.1511 | +30.00 / +9.89 |
| Chunk-HLA 4.5× (1337) | 7.09% | 2.80 | 0.1422 | +29.66 / +15.63 | 7.49% | 2.67 | 0.1531 | +27.79 / +17.04 |
| PEU-CWB Plain (1337) | 6.61% | 2.32 | 0.1387 | +41.07 / +6.56 | 6.99% | 2.17 | 0.1497 | +38.91 / +7.64 |
| PEU-CWB Plain (2027) | 6.61% | 2.33 | 0.1386 | +41.45 / +5.73 | 6.98% | 2.16 | 0.1496 | +39.05 / +3.71 |
| Chorus-1K (1337) | 8.13% | 3.84 | 0.1488 | 0.00 / 0.00 | 8.42% | 3.60 | 0.1582 | 0.00 / 0.00 |
| PEU-CWB Chorus (1337) | 6.67% | 2.38 | 0.1379 | +34.45 / +5.93 | 6.92% | 2.10 | 0.1462 | +31.71 / +3.33 |

Compared with DiffWB under the model-free corpus evicted-4-gram repetition stratification, PEU-CWB wins 63 of 70 seed-document comparisons in the lowest-repetition quartile (R1) across all three cohorts—covering 35 distinct documents evaluated on both seeds (development R1: −5.37 mBPB [−7.04, −3.58], 22/24 wins; held-out R1: −6.97 mBPB [−10.13, −4.22], 21/24 wins; virgin R1: −8.15 mBPB [−11.39, −5.02], 20/22 wins). The second quartile (R2) remains favorable on held-out (−4.63 mBPB [−7.01, −2.32]) and virgin (−3.65 mBPB [−5.89, −1.33]) and near parity on development (+0.22 mBPB), whereas higher repetition shifts the trade-off toward DiffWB on high-boilerplate documents (held-out R4: +8.47 mBPB [+3.16, +14.30]; virgin R4: −0.20 mBPB [−2.52, +2.27]). The replay also retains model-free evicted-bigram strata and a descriptive table ranked by the measured DiffWB-minus-Plain gain, which is strictly descriptive because it selects on an outcome shared with the contrast.

![Figure 2. Direct calibration and corpus repetition](../figures/p15_v2_fig2.png)

## 6. Key and filtering controls

The 3×2 intervention evaluates unfiltered cosine, symmetric whitening and inverse-covariance filtered cosine crossed with unigram and sum-bigram keys on each frozen development checkpoint. L6 addressing, L7 injection, amplitude 4.0 and the 45-write cap are fixed. These arms write from their own live model errors. The exact-bigram arm uses the same write cap and copies by a terminal token key on a hit.

For the Plain bigram arms (Table 4), the three filters yield +66.43, +4.91 and +0.44 mBPB versus fast-only while cutting prose firing from 17.05% to 2.95% to 1.60% and raising target-log-probability foil AUROC from 0.918 to 0.934 to 0.943. On Chorus the prose deltas improve from +46.19 to −0.07 to −2.10 mBPB (firing 15.56% to 1.81% to 1.01%; foil AUROC 0.848 to 0.891 to 0.902). Across every tested filter on both hosts, bigram construction cuts Foil Top-1 errors sharply (for example, from 52.1% to 2.1% on unfiltered Plain and from 18.8% to 2.1% on unfiltered Chorus), dissociating bigram key specificity from squared-precision prose suppression. The 45-write exact-bigram control reaches 79.2% Lex32K on Plain and 72.9% on Chorus while scoring 0.0% on both broken-bigram paraphrases (ParaNominal32K and ParaCurrent32K), confirming that Lex32K success reflects the preserved terminal bigram rather than syntactic paraphrase generalization. The replay retains matched per-document McNemar results across all arm pairs.

Table 4. Within-checkpoint `3 × 2` Metric × Key ablation and 45-write exact-bigram control (`R2`, development cohort, \(N=48\), seed 1337). Both broken-bigram paraphrase probes (`ParaNominal32K`, `ParaCurrent32K`) scored 0.0% across all arms.

| Host | Arm | ΔBPB vs fast (mBPB) | Fire% | Exact | Lex | Disambig | Foil FP | Foil AUROC |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plain | Unfiltered \(A=I\), unigram | +137.50 | 30.59% | 35.4% | 43.8% | 52.1% | 52.1% | 0.599 |
| Plain | Sym. whitened \(A^{1/2}\), unigram | +16.45 | 6.70% | 60.4% | 33.3% | 35.4% | 50.0% | 0.677 |
| Plain | Squared-prec. \(A=(C+I)^{-1}\), unigram | +6.25 | 3.44% | 56.2% | 14.6% | 18.8% | 37.5% | 0.707 |
| Plain | Unfiltered \(A=I\), bigram sum | +66.43 | 17.05% | 66.7% | 62.5% | 70.8% | 2.1% | 0.918 |
| Plain | Sym. whitened \(A^{1/2}\), bigram sum | +4.91 | 2.95% | 64.6% | 60.4% | 75.0% | 2.1% | 0.934 |
| Plain | Squared-prec. \(A=(C+I)^{-1}\), bigram sum | +0.44 | 1.60% | 66.7% | 60.4% | 70.8% | 2.1% | 0.943 |
| Plain | Exact-bigram control (45 writes) | +309.32 | 19.13% | 85.4% | 79.2% | 85.4% | 0.0% | 0.961 |
| Chorus | Unfiltered \(A=I\), unigram | +86.87 | 27.08% | 18.8% | 14.6% | 27.1% | 18.8% | 0.575 |
| Chorus | Sym. whitened \(A^{1/2}\), unigram | +4.22 | 3.34% | 16.7% | 8.3% | 16.7% | 12.5% | 0.675 |
| Chorus | Squared-prec. \(A=(C+I)^{-1}\), unigram | +0.28 | 1.68% | 12.5% | 6.2% | 10.4% | 8.3% | 0.723 |
| Chorus | Unfiltered \(A=I\), bigram sum | +46.19 | 15.56% | 18.8% | 8.3% | 25.0% | 2.1% | 0.848 |
| Chorus | Sym. whitened \(A^{1/2}\), bigram sum | −0.07 | 1.81% | 22.9% | 4.2% | 22.9% | 2.1% | 0.891 |
| Chorus | Squared-prec. \(A=(C+I)^{-1}\), bigram sum | −2.10 | 1.01% | 18.8% | 6.2% | 10.4% | 2.1% | 0.902 |
| Chorus | Exact-bigram control (45 writes) | +304.03 | 18.94% | 87.5% | 72.9% | 91.7% | 0.0% | 0.921 |

![Figure 3. Metric and key ablation](../figures/p15_v2_fig3.png)

## 7. Chorus intervention and mechanistic audits

The L8 intervention fixes the checkpoint and the retrieval writer within each preset (Table 5). With sum keys, disabling the L8 static VE gate raises exact recall from 20.8% to 31.2% (6 gains, 1 loss, two-sided McNemar \(p=0.125\)) while degrading prose by +32.60 mBPB versus fast-only. Moving the injection to the block exit at amplitude 4 raises exact recall to 87.5% (32 gains, 0 losses, \(p=4.66\times 10^{-10}\)) at a +14.35 mBPB cost against fast-only. Moving the injection to the block exit at matched amplitude 1 reaches 58.3% exact recall (18 gains, 0 losses, \(p=7.63\times 10^{-6}\)), one foil Top-1 error in 48 trials (2.1%), and −1.40 mBPB below fast-only (−2.80 mBPB versus the L7 bank). The stereo preset shows the same ordering: disabling L8 VE adds +10.4 percentage points (33.3% to 43.8%, 5 gains, 0 losses, \(p=0.0625\)), whereas post-L8 injection reaches 56.2% at amplitude 1 (11/0, \(p=9.77\times 10^{-4}\), −3.93 mBPB vs. L7) and 77.1% at amplitude 4 (21/0, \(p=9.54\times 10^{-7}\)). The static VE gate therefore accounts arithmetically for 10.4 of the 66.7 percentage points separating L7 and post-L8 amplitude-4 sum-key recall (and 10.4 of 43.8 points for stereo); the larger remainder reflects bypassing the full Block-8 transformation. Identifying separate attention and MLP pathway shares would require a factorial intervention.

Table 5. Within-checkpoint Chorus Block-8 causal intervention (`R3`, development cohort, \(N=48\), seed 1337, fixed retrieval writer per preset).

| Preset | Arm | BPB | ΔBPB vs fast (mBPB) | Exact Top-1 | McNemar vs L7 (gain/loss, \(p\)) | Lex | Disambig | Foil FP |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| Both | `fast_only` | 1.04241 | 0.00 | 0.0% | — | 0.0% | 0.0% | 0.0% |
| `bigram_sum_t68` | `L7_baseline` | 1.04381 | +1.40 | 20.8% | ref | 6.2% | 14.6% | 2.1% |
| `bigram_sum_t68` | `L7_ve8_off` | 1.07501 | +32.60 | 31.2% | 6 / 1 (\(p=0.125\)) | 8.3% | 20.8% | 2.1% |
| `bigram_sum_t68` | `post_L8_exit_alpha1` | 1.04101 | −1.40 | 58.3% | 18 / 0 (\(p=7.63\times 10^{-6}\)) | 6.2% | 16.7% | 2.1% |
| `bigram_sum_t68` | `post_L8_exit_alpha4` | 1.05677 | +14.35 | 87.5% | 32 / 0 (\(p=4.66\times 10^{-10}\)) | 45.8% | 43.8% | 4.2% |
| `stereo_min_t55` | `L7_baseline` | 1.04771 | +5.30 | 33.3% | ref | 14.6% | 29.2% | 2.1% |
| `stereo_min_t55` | `L7_ve8_off` | 1.07992 | +37.51 | 43.8% | 5 / 0 (\(p=0.0625\)) | 20.8% | 31.2% | 4.2% |
| `stereo_min_t55` | `post_L8_exit_alpha1` | 1.04378 | +1.37 | 56.2% | 11 / 0 (\(p=9.77\times 10^{-4}\)) | 18.8% | 41.7% | 4.2% |
| `stereo_min_t55` | `post_L8_exit_alpha4` | 1.06988 | +27.47 | 77.1% | 21 / 0 (\(p=9.54\times 10^{-7}\)) | 50.0% | 47.9% | 4.2% |

For the trained Chorus checkpoint the L8 VE weight norm rises from 2.037 on the native host to 2.331. Its development mean activation is 0.382 on the native host, 0.337 with empty dynamic state and 0.307 with active state. The single Chorus seed has L6 and L7 half-lives of 7.80 and 5.68 chunks, whereas the two Plain seeds have L6 half-lives of 3.71–3.86 and L7 half-lives of 15.72–15.82. Because Chorus PEU-CWB is measured on a single seed, this timescale reversal is an empirical observation rather than established multi-seed evidence of functional reassignment.

![Figure 4. Chorus block-8 intervention and learned memory](../figures/p15_v2_fig4.png)

In the 250-update Rich-PEU pilots, the stored leading singular direction of the read-gate output accounts for 95.7–97.8% of total squared singular energy and has absolute cosine at least 0.994 with the uniform direction. Truncating to rank one changes development BPB by +0.295 mBPB for Plain and +0.206 for Chorus. This motivates measuring gate-free reads. In the paired 16-document production-checkpoint precision audit, BF16 minus FP32 carry changes loss by −0.023 mBPB and roughly halves the persistent fast-state bytes. The audit reports a maximum absolute logit difference of 0.367.

## 8. Prospective confirmation and compute

The untouched cohort has 44 documents from ClimbMix shards 06430–06433, with zero 64-token shingle overlaps recorded by the locked audit. The original preregistered verdict is 22/22. Plain PEU-CWB improves on DiffWB by −2.83 and −2.74 mBPB for seeds 1337 and 2027. The fixed-gain comparisons and 44-document paired intervals are shown below. Replaying the lock checks retained hashes, coordinates and rule inputs. Re-running the overlap scan requires the original shards.

![Figure 5. Virgin contrasts and training trajectories](../figures/p15_v2_fig5.png)

| Model | Unique trainable parameters | Logged training hours | Training peak VRAM (MB) |
| --- | ---: | ---: | ---: |
| Plain-1K | 20,710,034 | 0.86–0.87 | 8,919 |
| Plain-4K-SWA | 20,710,034 | — | — |
| DiffWB-L2L5 | 21,236,382 | 2.28–2.38 | 10,948 |
| Chunk-HLA | 21,268,756 | 3.68–3.80 | 8,516–8,534 |
| Chorus-1K (m4) | 97,153,682 | 1.03 | 10,572 |
| FullAttn-2K | 97,153,682 | — | — |
| GDN-Hybrid | 101,098,538 | — | — |
| PEU-CWB / IDF-PEU Plain | 22,284,954 | 2.91–2.93 | — |
| PEU-CWB / IDF-PEU Chorus | 98,728,602 | 3.85 | — |

The bank adds no trained parameters. Wall time sums logged step durations on the final trajectory. Historical PEU training logs omit peak VRAM. The accompanying audit retains inference peaks of 218 MB for Plain PEU and 435 MB for Chorus PEU in its measurement configuration. The standalone trainer logs peak VRAM for future GPU runs. The learning curves retain reported train loss and memory effective rank at the stored sampling updates.

The supplement contains the standalone CPU replay, all five figure sources and outputs, executable trainer, lane preparation code, test suite, prospective locks and verification entry point. Training requires the pinned public Chorus checkout and source ClimbMix shards or equivalent packed lanes.

### Limitations and scope

Four boundaries govern these findings. First, both IDF-PEU presets score 0.0% on broken-bigram paraphrase probes (ParaNominal32K and ParaCurrent32K), and the 45-write exact-bigram control shows that Lex32K success stems from preserving the terminal bigram rather than syntactic generalization. Second, under fixed operating policies on Plain, constant-4.5× Chunk-HLA outperforms IDF-PEU on Exact32K (71.4% vs. 58.3%) and Foil FP (0.0% vs. 1.6%) through token-embedding lookup keys, whereas IDF-PEU improves prose by 17.09 mBPB [15.18, 19.39] and streams faster (13.54–13.61 vs. 14.75–14.83 ms/1K) without token-ID lookup. Third, Chorus PEU-CWB is evaluated on a single training seed, FullAttn-2K lacks a locked virgin run, historical PEU logs omit training peak VRAM, and frozen virgin reports omit all-target event calibration. Fourth, all experiments share one nine-layer, 512-width backbone scale and a 1.31-billion-token training budget; broader architectural scaling and non-verbatim clause-level retrieval remain open.

## References

[1] Closed-Loop Chunk-Level Ridge Fast Weights for Long-Horizon Language Modeling. rStation, ngram_embeddings_20, v1.

[2] Pre-Tanh Incremental Chunk Woodbury Memory for Table-Free Long-Horizon Language Modeling. rStation, ngram_embeddings_27, v1.

[3] Two-Scale Bounded-State Episodic Memory via Reverse Historical Readout and Causal Isolation of Static Layer-0 N-Gram Interference. rStation, ngram_embeddings_30, v1.

[4] Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters. rStation, ngram_embeddings_25, v1.

[5] Schlag, I., Irie, K., and Schmidhuber, J. Linear Transformers Are Secretly Fast Weight Programmers. ICML, 2021. https://proceedings.mlr.press/v139/schlag21a.html

[6] Yang, S., Kautz, J., and Hatamizadeh, A. Gated Delta Networks: Improving Mamba2 with Delta Rule. ICLR, 2025. https://arxiv.org/abs/2412.06464

[7] Wu, Y., Rabe, M. N., Hutchins, D., and Szegedy, C. Memorizing Transformers. ICLR, 2022. https://arxiv.org/abs/2203.08913

[8] von Oswald, J., et al. MesaNet: Sequence Modeling by Locally Optimal Test-Time Training. ICLR, 2026. https://arxiv.org/abs/2506.05233

[9] Dualverse AI. Chorus source release, commit 57c4de435014e93710404d680b4a0012e93e0659. https://github.com/dualverse-ai/chorus/tree/57c4de435014e93710404d680b4a0012e93e0659
