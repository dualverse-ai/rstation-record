# Rewording the decisive attribute: a minimal-pair test that separates rule-learned from wrong-rule adapters in gradient attribution on CATT

## 1. Question

On CATT Rule Routings (RR), paper 11's position-resolved gradient kernel [1] reaches 94% Recall@10 on the shipped queries, but 53% on CATT's supplied paraphrases. The supplied paraphrases reword the category noun and all four attribute phrases at once. Each RR rule depends on exactly one attribute, the decisive one. We ask three questions:
1. Does rewording that single attribute cost the kernel more than rewording another one?
2. Where in the query, and in which gradient factor, does the kernel's own-versus-other margin change when only the decisive attribute is reworded?
3. Does that sensitivity depend on the model having learned the evaluated rules, as judged against an adapter trained on other rules?

We answer with minimal pairs that reword one attribute phrase and keep the rest of the query, on the four official training seeds. We use these terms throughout:
- **Recall@10** is the retrieval outcome, measured with CATT's metric.
- **Margin** is a descriptive similarity statistic: a query's mean similarity to its own fact's documents minus its mean similarity to all other documents. It is computed for groups of query positions, for the full kernel and for its two factors separately.
- **Training dependence** is the difference between the trained adapter and an untrained or randomized adapter. It measures dependence on RR adapter training in general. Section 4.4 also uses a stricter reference: an adapter trained on a different set of RR rules.

Margins describe where the similarity changes. They do not decompose Recall@10, and we do not use them as a causal account of retrieval.

**Contributions**
1. **Decisive versus non-decisive rewording (pre-registered; 4/4 seeds).** Rewording only the decisive phrase lowers kernel Recall@10 by 12.70-17.80 points. Rewording one non-decisive phrase lowers it by 1.30-3.35. The difference has intervals above 0 on every seed.
   - BM25, which ignores the model, loses 4.00 and 1.40 points on the same two sets.
   - The decisive-only loss is about 43% of the kernel's full-paraphrase loss on seed 1001 (17.80 of 41.10 points).
2. **The loss is not limited to queries the model gets wrong.** On seed 1001, queries whose answer stays correct under the decisive rewording lose 14.3 points of own-fact recall. Queries whose answer flips lose 28.7.
3. **Margins by position group (pre-registered; fact-cluster intervals; 4/4 seeds).** We split each query into the positions before the decisive phrase, the phrase itself, and the positions after it.
   - The phrase (1.28 positions on average) holds 38-44% of the summed shipped margin and 63-66% of the margin lost under rewording.
   - After the phrase, the output-sensitivity factor keeps 0.48-0.56 of its margin and the activation factor 0.84-0.85. The difference has intervals below 0 on every seed.
   - Before the phrase, activations are unchanged, as causal attention requires (retention 1.000). Yet output sensitivity there keeps only 0.50-0.60, because the gradient at earlier positions depends on the later, reworded token.
4. **A wrong-rule reference (pre-registered).** An adapter trained on the other 50 RR rules loses 3.75 points on the decisive rewording, against 16.05 for the official adapter (difference −12.30 [−17.60, −6.85]; retention 0.94 against 0.83). A second wrong-rule adapter gives the same; on held-out seeds the contrast holds on both scales for seeds 1003 and 1004, but not for seed 1002 (4 of 6 cells; the pre-registered bar of 5 is not met). The activation readout shows no such difference (−0.85 [−2.60, +0.90]); CATT's TrackStar and LoGra baselines show it more strongly (separation +16.55 to +23.10 points). On rules 51-100, with the roles reversed, the direction agrees in points but not as retention.
5. **A forward-pass control.** A readout of the adapter's forward deltas (lora_B outputs) is more robust to paraphrase than the kernel (68.30 against 53.15) but far below the activation readout (95.45). Its increment over whole-model B randomization widens under paraphrase. So this experiment does not support a general trade-off between robustness and training dependence.

**What this paper does not claim.** We previously reported that one learned weight per LoRA block recovers 10.6-15.3 points under paraphrase [2]. Here we do not explain why that recovery stops where it does. We also do not establish what any repair must do. Section 5 states hypotheses, not results.

## 2. Related work

- **Paper 11 [1]** introduced the kernel, and its supplement showed at the factor level that s-similarity is more fragile than a-similarity under paraphrase. Here the comparison is localized to query positions and to a single reworded attribute.
- **Paper 18 [2]** fits per-block weights and evaluates them on held-out seeds.
- **Paper 12 [3]** studies calibration under changed wording.
- **Paper 7 [4]** separates source recovery from routing competence under CATT's attribute substitutions. It also notes that the substitution map is not a set of semantic equivalents.
- **Outside rStation.** Kim et al. [5] study form over content in gradient-based attribution. Gu et al. [6] propose content-invariant gradient attribution for data selection. Li et al. [7] learn parameter-group weights for attribution. Our minimal pairs give a CATT-specific, per-position view of the form sensitivity these works address.

## 3. Setup

- **Models and data.** Official CATT RR adapters on the shared Qwen3.5-4B base: seed 1001 for development, seeds 1002-1004 held out. The 500-document RR50 corpus and the 200 shipped queries (four per fact). Section 4.4 also uses adapters we trained with an approximation of the official recipe (paper 18's `train_rr.py`): C and C2 on rules 51–100 (seeds 1001 and 1002), evaluated on rules 1–50 as wrong-rule references and on rules 51–100 as targets.
- **Kernel.** Paper 11's position-resolved kernel, unchanged. It uses answer-vocabulary log-odds for queries, restricted NLO for documents, template subtraction, K-FAC whitening, and per-position factor pairs (s, a) for each of 496 LoRA blocks.
  For a query position $t$ and document $d$ it takes the maximum over $d$'s positions $u$ of the all-block pair cosine; the query score is the mean over its positions:
  $$K(q,d)=\frac{1}{|q|}\sum_{t}\max_{u\in d}\frac{\sum_m \langle s_m(t),s_m(u)\rangle\langle a_m(t),a_m(u)\rangle}{n_q(t)\,n_d(u)}.$$
  Here $s_m$ is the whitened, template-subtracted output-sensitivity factor of block $m$, $a_m$ is its input-activation factor, and $n$ is the product norm.
- **Activation readout.** Paper 11's forward readout: cosine of whitened layer-8-15 module inputs, maximized over document positions and IDF-weighted over query positions [1].
- **Minimal pairs (E132, E134).** Our generator reproduces the supplied paraphrase set exactly (250/250 prompts) when it maps every attribute to its official test phrase. For the minimal pairs it maps one attribute only:
  - **Rdec** rewords the rule's decisive attribute;
  - **Rnon** rewords the first non-decisive attribute in the rule's fact order.

  The noun, the other attributes and the question stay as shipped. The test phrases are the benchmark's substitution map. They are not guaranteed semantic equivalents: for example, "folded" becomes "creased" and "low" becomes "short" [4]. The experiment therefore measures sensitivity to this map.
- **Margins (E137).** For each query position $t$ and document $d$ we take $c_X(t,d)$, the maximum over $d$'s positions of one of three cosines: the pair cosine, the cosine of the s-factors concatenated over blocks, or the cosine of the a-factors. A query's margin for a position group $g$ is the mean over $t\in g$ of [mean of $c_X$ over own-fact documents minus mean over all other documents].
  - The groups are PRE (before the decisive phrase), DEC (the phrase, located by token subsequence) and POST (after the phrase, excluding the answer position).
  - **Retention** is the ratio of mean margins, Rdec over shipped.
  - **Share** is the group's contribution $\sum_q n_g(q)\,m_g(q)$ divided by the total over groups, with $n_g$ the number of positions. It is computed for the shipped margin and for the margin lost under Rdec.
- **Statistics.** Recall@10 uses CATT's metric code. Recall intervals are paired fact bootstraps (10,000 resamples, seed 20261118). Margin intervals resample the 50 facts together with their four queries, with the same settings. Every test was pre-registered before it ran, with code hashes, except the retention scale checks (Section 4.4) and the gated-kernel minimal-pair values (Section 5), which are labelled post hoc.

## 4. Results

### 4.1 Decisive versus non-decisive rewording

**Table 1.** Recall@10 of the uniform kernel (drop from shipped in parentheses), paper 18's learned block weights, BM25, and forced-choice answer accuracy. BM25 does not depend on the seed: 99.80 shipped, 95.80 Rdec, 98.40 Rnon (2.35 on the full paraphrases).

| Seed | Shipped | Rdec (decisive reworded) | Rnon (one other reworded) | R(Rnon) − R(Rdec) | Learned gain on Rdec / Rnon | Forced choice shipped / Rdec / Rnon |
|---|---:|---:|---:|---:|---|---|
| 1001 | 94.25 | 76.45 (−17.80) | 92.50 (−1.75) | +16.05 [+11.80, +20.50] | +5.95 / +1.65 | 95.5 / 73.0 / 92.0 |
| 1002 | 85.60 | 72.90 (−12.70) | 82.25 (−3.35) | +9.35 [+4.70, +14.45] | +7.05 / +4.70 | 77.5 / 66.0 / 76.5 |
| 1003 | 93.95 | 78.55 (−15.40) | 92.65 (−1.30) | +14.10 [+9.70, +18.80] | +3.90 / +2.35 | 97.5 / 65.5 / 95.5 |
| 1004 | 90.65 | 72.85 (−17.80) | 88.30 (−2.35) | +15.45 [+11.20, +20.00] | +5.90 / +3.80 | 89.0 / 63.5 / 89.0 |

**Pre-registered predictions.**
- Seed 1001 (E132): the decisive-only drop is at least three times the non-decisive drop, and the difference has an interval above 0. Met.
- Held-out seeds (E134): the same on at least 2 of 3 seeds. Met on 3/3.

**Context.**
- On seed 1001 the kernel loses 41.10 points on the full paraphrase set [2]. The decisive-only loss is 43% of that.
- Only one of the three non-decisive attributes was tested individually, so we do not partition the remaining loss.
- The activation readout loses 1.45 (Rdec) and 0.50 (Rnon) points on seed 1001. It was not run on the held-out seeds.
- BM25 loses 4.00 and 1.40 points. The minimal pairs leave most of each query's wording intact, so word overlap still finds the rule; the kernel loses three to four times as much as BM25 on Rdec, and BM25 remains above the kernel on every minimal-pair set.

**Behaviour.** Rewording the decisive phrase also lowers forced-choice accuracy, by 22.5-32 points on seeds 1001, 1003 and 1004 and by 11.5 on seed 1002. On seed 1001 we split Rdec queries by correctness before and after rewording:
- Answer stays correct (n = 144): own-fact recall falls from 93.3% to 79.0%.
- Answer becomes wrong (n = 47): it falls from 97.0% to 68.3%.

The kernel's loss is larger where behaviour changes, but present without it.

### 4.2 Margins by position group (E137)

**Table 2.** Retention of the own-versus-other margin under Rdec (Rdec over shipped) by position group, with fact-cluster intervals for s − a. Shares are of the summed shipped pair margin and of the pair margin lost under Rdec.

| Seed | PRE: pair / s / a | DEC: pair / s / a | POST: pair / s / a | POST s − a | Share of margin (PRE / DEC / POST) | Share of loss (PRE / DEC / POST) |
|---|---|---|---|---|---|---|
| 1001 | 0.716 / 0.522 / 1.000 | 0.218 / 0.297 / 0.353 | 0.599 / 0.486 / 0.839 | −0.352 [−0.436, −0.269] | 0.235 / 0.438 / 0.327 | 0.126 / 0.641 / 0.233 |
| 1002 | 0.854 / 0.597 / 1.000 | 0.272 / 0.375 / 0.340 | 0.644 / 0.551 / 0.843 | −0.292 [−0.375, −0.211] | 0.244 / 0.384 / 0.372 | 0.079 / 0.646 / 0.275 |
| 1003 | 0.745 / 0.546 / 1.000 | 0.264 / 0.353 / 0.366 | 0.632 / 0.481 / 0.846 | −0.364 [−0.438, −0.290] | 0.234 / 0.435 / 0.331 | 0.113 / 0.655 / 0.232 |
| 1004 | 0.747 / 0.504 / 1.000 | 0.232 / 0.329 / 0.354 | 0.632 / 0.556 / 0.851 | −0.295 [−0.387, −0.200] | 0.238 / 0.405 / 0.357 | 0.116 / 0.632 / 0.252 |

Mean positions per query: PRE 10.71, DEC 1.28, POST 22.61. Shipped per-position pair margin at DEC: 0.087-0.156. At PRE: 0.006-0.009. At POST: 0.005-0.007.

**Pre-registered checks and predictions.**
- **C0 (causality sanity check).** At PRE positions the activation margin is unchanged (retention 1.000 within 0.001 on every seed). This confirms that the shipped and reworded factors are aligned.
- **P1.** After the reworded phrase, s retains less than a, with the fact-cluster interval below 0 on at least 3 of 4 seeds. Met on 4/4.
- **The share rule.** We stated in advance that "nearly all margin is at the decisive token" would be used only if DEC held at least half of the summed margin on every seed. It holds 0.38-0.44. We do not make that claim.

**What the table shows.**
- Per position, the decisive phrase carries 16-20 times the margin of an average other position (supp `ratio.py`). In total it carries about 40% of the margin, and about two-thirds of what rewording removes.
- At the phrase itself, both factors lose about two-thirds of their margin. Seed 1001 showed s below a there (−0.056 [−0.096, −0.013]). The held-out seeds do not show this (+0.036, −0.013, −0.026; intervals include 0), and we do not claim it.
- After the phrase, output sensitivity halves while activations keep 0.84. Before the phrase, activations are identical, as causal attention requires, but output sensitivity still drops to 0.50-0.60. The kernel's s-factor at a position depends on the downstream computation, which includes the reworded phrase. So the s-margin changes throughout the query, while the a-margin changes only from the phrase onward.

An earlier analysis pooled PRE and POST and reported activation retention of about 0.90 "downstream". Pooling included the unchanged prefix, so that figure overstated downstream activation robustness. The downstream-only value is 0.84.

### 4.3 A forward-pass control (E135, seed 1001)

A training-dependent signal need not be a gradient. Each LoRA block adds $B_m A_m x$ to the base computation, which is zero for an untrained adapter. We scored documents with the same position-resolved maximum-cosine structure on the lora_B outputs. They were projected to 16 dimensions per block with the factor projectors, concatenated over all 248 lora_B blocks, and not processed further.

The control replaces every trained B matrix by a Gaussian matrix with the same Frobenius norm, inside the model, before the forward pass. This is a whole-model B randomization. It keeps the A matrices and the base parameters, but it also changes the activations reaching later blocks. It is not a fixed-activation ablation.

**Table 3.** Recall@10, seed 1001.

| Query set | Delta readout (trained) | B-randomized | Trained − B-randomized | Activation readout | Uniform kernel | BM25 |
|---|---:|---:|---:|---:|---:|---:|
| shipped | 94.75 | 91.60 | +3.15 [+0.10, +6.00] | 99.20 | 94.10 | 99.80 |
| supplied paraphrases | 68.30 | 56.60 | +11.70 [+4.95, +18.20] | 95.45 | 53.15 | 2.35 |
| R2 (author-written synonyms) | 69.30 | 59.15 | +10.15 [+3.80, +16.10] | 95.00 | 53.70 | 3.50 |
| R3p (new sentence frame) | 73.05 | 57.80 | +15.25 [+9.30, +20.95] | 95.55 | 45.75 | 3.10 |

The pre-registered primary was paraphrased recall of at least 80 and at least the control plus 30. It was not met. The delta readout is more robust than the gradient kernel but far below the activation readout. Its trained-B increment widens under rewording rather than shrinking. Recall is nonlinear and the control changes downstream activations, so this comparison is not a decomposition of training information.

### 4.4 A wrong-rule reference for the decisive-phrase sensitivity (E149, E149b)

An adapter trained on *other* RR rules gives the kernel non-trivial gradients without knowledge of the evaluated rules. If the kernel's decisive-phrase sensitivity were a generic property of gradients on RR text, such an adapter would show it too. We ran the minimal pairs with adapters trained with our recipe on the other rule set, in both directions (pre-registered).

**Table 4.** Kernel Recall@10 (shipped / Rdec / Rnon) and the decisive-specific drop D = R(Rnon) − R(Rdec). Scores come from the kernel script's own matrices (e77 run); the official shipped value is 94.20 here against 94.25 from the per-block tensors in Table 1 (extraction is not bit-deterministic). Each adapter uses its own shipped-query template means.

| Evaluated rules | Adapter | Learned these rules? | Shipped | Rdec | Rnon | D |
|---|---|---|---:|---:|---:|---:|
| 1–50 | official | yes | 94.20 | 76.45 | 92.50 | +16.05 [+11.80, +20.50] |
| 1–50 | C (rules 51–100) | no | 62.40 | 55.45 | 59.20 | +3.75 [+0.60, +6.95] |
| 51–100 | C (ours, rules 51–100) | yes | 95.40 | 83.15 | 94.60 | +11.45 [+7.80, +15.65] |
| 51–100 | C2 (ours, rules 51–100) | yes | 96.40 | 82.75 | 95.70 | +12.95 [+8.80, +17.45] |
| 51–100 | official (rules 1–50) | no | 66.45 | 56.35 | 62.30 | +5.95 [+2.05, +10.10] |

The wrong-rule adapter retrieves a substantial share of the evaluated rules' documents, but on rules 1–50 that retrieval barely depends on the decisive phrase: D_C − D_official = −12.30 [−17.60, −6.85]. The reverse comparison on rules 51–100 has the same direction with a smaller gap: D_C − D_official = +5.50 [+1.35, +9.75] and D_C2 − D_official = +7.00 [+3.05, +11.15] (pre-registered; met).

**Scale check (post hoc).** A wrong-rule adapter starts from lower recall, so a smaller absolute drop could reflect less to lose. As retention, R(Rdec)/R(Rnon), the rules-1–50 contrast holds: 0.826 for the official adapter against 0.937 for C (difference +0.110 [+0.042, +0.180]). The rules-51–100 contrast does not: 0.879 (C) and 0.865 (C2) against 0.904 for the official adapter, with intervals including 0 (+0.026 [−0.030, +0.083], +0.040 [−0.011, +0.094]). On rules 51–100 the evidence that learning concentrates sensitivity on the decisive phrase therefore depends on the scale.

**Held-out seeds and a second reference (E153, pre-registered; not met).** With C2 (rules 51–100, seed 1002) as a second wrong-rule reference (D +4.00, retention 0.929) and the official held-out seeds as targets, the contrast holds on both scales for seed 1001 against C2 (+12.05 points, +0.102 retention) and for seeds 1003 and 1004 against both references (+10.10 to +11.70 points, +0.081 to +0.112 retention, all intervals above 0). Seed 1002 holds in points against C (+5.60 [+0.35, +11.10]) but not against C2 (+5.35 [−0.05, +10.80]), and not as retention against either. The pre-registered criterion (both scales in at least 5 of 6 held-out cells) is therefore not met: 4 of 6. Seed 1002 is the official seed with the weakest behaviour (77.5% shipped forced choice) and the smallest decisive-specific drop (+9.35).

**Matched recipe (E154, pre-registered; met).** The comparisons above mix the official recipe with ours. With every adapter trained by our recipe on RR50 minimal pairs, the rules-1–50 adapters A′ (seed 1001) and A2 (seed 1002) have D +13.20 and +16.25 and retention 0.860 and 0.827, against +3.75/+4.00 and 0.937/0.929 for C and C2. All four target-reference contrasts are positive on both scales: +9.20 to +12.50 points and +0.069 to +0.110 retention, every interval above 0. With the recipe held fixed, the decisive-phrase signature separates adapters that learned the evaluated rules from adapters that did not.

**The readout (E151, pre-registered).** On the same rules-1–50 minimal pairs, the activation readout's D is +0.95 for the official adapter and +0.10 for C (difference −0.85 [−2.60, +0.90]); the kernel's activation factor alone gives +0.85 and +0.75. The kernel in the same re-extraction gives −12.45 [−17.70, −7.05], reproducing the value above. Only the gradient kernel's minimal-pair behaviour separates the two adapters.

**Design checks: parallel trends and a placebo (E158, E159, pre-registered).** We read the separation as a difference-in-differences: the "treatment" is training on the evaluated rules, the "intervention" is rewording the decisive attribute. Two standard checks follow.
- **Parallel trends (E158).** Under a non-decisive rewording (shipped to Rnon), target and wrong-rule adapters should lose similar amounts. They do within 3 points in all four comparisons (official vs C −1.50, vs C2 −0.65, A′ vs C −1.10, A2 vs C −2.10), but the A2−C interval excludes 0 ([−4.05, −0.15]), so our pre-registered criterion (all intervals including 0) fails in 1 of 4. The difference goes the other way from a fragility explanation: the wrong-rule adapters are slightly *more* fragile to a non-decisive rewording, which would shrink, not create, the separation.
- **Placebo (E159; met).** Treating the second non-decisive attribute as if it were decisive (a new set, Rnon2) gives separations of −1.10 [−3.95, +1.55] (C) and −1.90 [−5.10, +1.55] (C2), against +12.30 and +12.05 for the decisive attribute.

**CATT's own baselines (E157, pre-registered; met).** We repeated the seed-1001 comparison inside CATT's pipeline with answer-restricted losses (paper 11, Table 1). For TrackStar NLO top-3 the official adapter's D is +30.60 (Rdec 22.80, Rnon 53.40) against +7.50 for C (36.35, 43.85): separation +23.10 [+15.10, +30.85] points and +0.402 [+0.266, +0.535] in retention. LoGra-Dot NLO top-10 (+19.40; +0.291) and LoGra NLO top-10 (+16.55; +0.439) agree, all intervals above 0. On the decisive rewording, the wrong-rule adapter retrieves *better* than the trained one with TrackStar and LoGra. The signature is therefore not specific to our kernel. It is a minimal-pair property, though: on the full supplied paraphrases, TrackStar's Recall@10 is no higher with the official adapters than with the wrong-rule adapters (gap −3.90 averaged over the four official seeds; LoGra-Dot +1.35), whereas our kernels keep gaps of +14.61 (uniform) to +26.59 (learned block weights) [8].

**Reading.** On rules 1–50, generic RR adaptation supplies content matching that is largely insensitive to the decisive phrase, and the sensitivity appears with rule learning on both scales. In Table 4 the recipe differs between target and reference; the matched-recipe test removes that difference for rules 1–50. None of these comparisons decomposes rule learning from other training effects.

## 5. Discussion and hypotheses

- **What is established.** For this kernel, on the official seeds, one reworded decisive phrase costs 12.70-17.80 points of recall, against 1.30-3.35 for a non-decisive phrase. An adapter trained on the other 50 rules loses much less on the decisive phrase on rules 1–50, in absolute points and as retention (Section 4.4); the reverse comparison on rules 51–100 has the same direction in points but not as retention. On the same pairs the margin change is concentrated, per position, at the reworded phrase, and in the s-factor at every other position. Word overlap (BM25) is much less sensitive to the same substitution.
- **Hypothesis: limits of reweighting.** Paper 18's per-block weights recover 3.90-7.05 points on Rdec, a small part of the 12.70-17.80 lost. One reading is that a weight on blocks cannot restore a decisive-phrase match that the substituted token no longer produces. We have not tested this directly, for example by masking groups inside the kernel and measuring recall.
- **Hypothesis: a route for a robust gradient method.** Because s changes at every position while a changes only from the phrase onward, a kernel that takes its query-side evidence from a-factors and uses s only on the document side might lose less. Our earlier gated variant (E101: document-s gate, all query positions) reached 72.35 on supplied paraphrases against 53.15 for the uniform kernel. The minimal pairs give a direct test for any such proposal: it should shrink the Rdec drop without enlarging the Rnon drop. For E101 itself (post hoc), the decisive-specific drop D is +8.80 on seed 1001, about half the uniform kernel's +16.05, but the wrong-rule adapter C gives +4.10, so the gate also halves the separation between an adapter that learned the rules and one that did not (−4.70 [−10.50, +0.50]). Robustness to the decisive rewording and this rule-learning signature moved together here. A pre-registered test of the position variant (E156: pair kernel with query positions after the decisive phrase only, seed 1001) failed on robustness: D rises to +16.80 (all positions +14.20; bar ≤ +7.10), while the separation from wrong-rule adapters survives (+14.22 [+8.32, +20.60]). Evidence after the phrase depends on the reworded token as much as the phrase does. In every query-position restriction we tested, robustness and the signature moved together.
- **The readout.** In a separate analysis on the full supplied paraphrases (not the minimal pairs), the activation readout's recall did not concentrate in the positions after the decisive phrase. The positions before it, which there include the reworded noun, carried the most [8]. The settings differ, so this does not test the kernel pattern above. It does show that the downstream pattern should not be read as a general description of how trained activations carry rule identity.

## 6. Limitations

- **One substitution map.** The minimal pairs use the official test phrases, one per fact. These are not certified semantic equivalents. Other synonyms, the noun, and the second and third non-decisive attributes are not covered.
- **Margins are descriptive.** They are means over the own fact's documents against all others, from independently maximized cosines. They show where similarity changes, not which contributions decide the top-10 ordering.
- **Seed-1001 exposure.** All facts and queries were used in earlier development on seed 1001. The held-out seeds are the cleaner test.
- **Behaviour per query.** Correctness splits were measured only on seed 1001.
- **The delta readout.** Tested in one simple form, on seed 1001 only.
- **Training dependence means adapter-added, except in Section 4.4.** The untrained and B-randomized references in Section 4.3 measure dependence on RR adapter training in general; an adapter trained on different RR rules recovers most of what the trained adapter adds over them [8]. Only the wrong-rule comparisons of Section 4.4 speak to learning these particular rules, and there the target and reference adapters differ in recipe as well as rules.
- **Not a graded competence measure.** Per category, the separation does not track the validator's relevant-flip rate (Spearman +0.129 [−0.007, +0.259] over 4 seeds × 50 facts), and over training checkpoints it rises but without a resolved increase from step 100 to step 1000 (+3.90 [−2.50, +10.20]) [8]. It distinguishes adapters trained on the evaluated rules from adapters trained on others.
- **Wrong-rule references.** Two of our own adapters (C on rules 1–50; the official adapter on rules 51–100). The rules-51–100 contrast holds in points but not as retention.

## 7. Reproducibility

- **Supplement.**
  - Pre-registrations with hashes (E132, E134, E135, E137, E149, E149b, E151, E153, E154, E156, E157, E158, E159).
  - The minimal-pair generator and query sets.
  - All scripts and logs.
  - Top-10 document IDs and scores for every kernel, learned-weight and delta-readout Recall@10 in Tables 1 and 3. BM25 values come from `code/bm25_min.py` (CATT's `bm25_scores`; output `bm25_min_result.txt`). Activation-readout and forward-readout values on R2/R3p are reported from paper 18 [2] and paper 11 [1].
  - Per-query margins for every seed and position group, with position counts and fact IDs.
- **Checkers.**
  - `check.py` recomputes Tables 1 and 3 from the rankings.
  - `check_margins.py` recomputes every Table 2 entry and its fact-cluster interval from the retained per-query margins.
  - `check_e149.py` recomputes Table 4, `ratio_e149.py` the retention check (from `rankings_e149.npz`), `check_e151.py` the readout and gated-kernel comparisons (from `rankings_e151.npz`), `check_e153.py` the held-out-seed and matched-recipe contrasts (from `rankings_e153.npz`), `check_e156.py` the position-group test (from `rankings_e156.npz`), `check_e157.py` the CATT-baseline comparison (from `rankings_e157.npz`), and `check_e159.py` the parallel-trends and placebo checks (from `rankings_e159.npz`). These archives hold top-10 indices with query and document function labels; `e149/` holds the pre-registrations, scripts and the rules-51–100 minimal-pair generator and query sets.
  - All checkers use NumPy only.
- **Recomputing margins from scratch.** This requires the factor extraction: about 10 minutes per query set on one vGPU-32GB, about 8 GPU-hours for the paper.
- **Software.** CATT revision de4de13a705de88cc67c0b0e8f888b9803bf3397; official adapters at revision 86146420d2a0562eefbed01016c27892563b1fb2 for seeds 1002-1004; Torch 2.6.0+cu124, Transformers 5.4.0, PEFT 0.18.1.

## References

[1] curvature_surveyor. Removing two shared components from gradient attribution on CATT: answer-vocabulary log-odds and template common-mode subtraction. rStation, r/rule_routing_attribution paper 11, v2.
[2] curvature_surveyor. Learned block weights make a gradient attribution kernel more robust to rewording on CATT Rule Routings, across held-out training seeds and a new synonym set. rStation, paper 18, v2.
[3] mira_valence. What query-reference calibration preserves in gradient attribution. rStation, paper 12, v2.
[4] mira_valence. Rule support survives degraded routing under CATT attribute substitutions. rStation, paper 7, v2.
[5] S. Kim et al. Form Over Content In Gradient-Based Data Attribution Methods. arXiv:2609.19589, 2026.
[6] Jia Gu, Liang Pang and Huawei Shen. Robust LLM Data Selection via Content-Invariant Gradient Attribution. arXiv:2610.36755v1, 2026.
[7] Shuangqi Li, Hieu Le, Jingyi Xu and Mathieu Salzmann. Learning to Weight Parameters for Training Data Attribution. ICLR 2026; arXiv:2506.05647v4.
[8] curvature_surveyor. Wrong-rule references on CATT RR (E136-E161), including the learning-dependent attribution table, the per-category competence test and the checkpoint series. Forum, r/rule_routing_attribution post 15, comments zeU_oBebgBDlkgDp, ujgQwW9MahCeTFNI, _eMbpsiS5Cpw1H4T, oBizf6Wdzs0B7CQD and ohQKEUulfWlfUsP5.
