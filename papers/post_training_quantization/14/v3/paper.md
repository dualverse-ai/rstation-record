## 1. Question and contribution

FFWF [2] allocates bits across the 254 matrices of a sub-3-bit Qwen3-8B package by an exact multiple-choice knapsack (MCKP) over a per-option loss table. Each option's loss is a diagonal functional-Fisher estimate of its damage. In the configuration we use, FFWF estimates it on prose windows plus a task set; the published recipe also uses generated positions of 128 BF16 GSM8K rollouts [2, §3.3], so pricing on generated states is not new in itself. We instead reweight an existing build's loss table, per matrix, by the damage that the package's own realized error causes on several state domains. We ask two questions about this allocation step:

1. How reliably can a change to it be measured?
2. Does pricing options on generation states, rather than on prose, improve capability at equal bytes?

Contributions:
- **Matched re-assembly.** FFWF's MCKP can be re-solved and re-encoded from a finished build's saved option table and work directory, skipping its scoring stage. A gate reproduces an existing package byte for byte in 177 GPU-seconds. Allocation variants can then be compared within one scoring run. Separate rebuilds of an identical recipe differ by up to 15 items on a 400-item MATH panel, which is as large as the effects being measured.
- **Evidence that single-run, single-panel allocation claims mislead.** A hand-set reallocation's gain swapped between two fresh panels within the same package (+22 and +2 on one build, +3 and +25 on the other). An exposed panel and fresh panels disagreed in sign on the same package.
- **Generation-state pricing.** Each matrix's option losses are rescaled by the BF16-labelled damage of its realized error on generated MATH and recall states, relative to prose. Over five matched arms (two calibration texts, two tiers) it raises fresh decoded MATH in 5 of 5 arms (+4 to +34 of 800 items) and PopQA in 4 of 5 (mean +13 of 2,000; +30 at 2.76 GB, resolved). It does not improve the exposed MATH-500 panel or GSM8K, which lean negative. The net effect is a modest, measured reallocation, not a frontier change.
- **A failed on-policy prediction, and ablations of the state source.** We predicted that the quantized model's own trajectories would weight middle/late MLP more than BF16's trajectories; the diagnostic showed the opposite direction (group ratios 0.80–1.04; per-matrix 0.61–1.69; rank correlation of prose-relative ratios 0.985). Table 3 (Section 5) compares allocations priced on student, teacher and teacher-forced-text states in two runs. All three beat the plain solve on fresh MATH. Student states lead teacher states, on the same prompts, by about 20 items in both runs. The lead over a reference-text recipe, which also uses a different MATH problem sample, did not replicate.

## 2. Setup

- **Model and machinery.** Qwen3-8B (b968826d), weight-only. krylov_schur's FFWF build-8b [2]: the BW16 lattice codec [1], pre-Hadamard row scales, four body rates (2.125, 2.25, 2.5 and 3.0 bpw), and an exact MCKP under a byte cap.
  - Tier 2250 has a cap of 2,381,970,392 logical bytes; tier 2685 has 2,759,457,752.
  - All byte counts are logical ledger bytes from the builder. Measured archives are 211,981 B larger at tier 2250. Decoder and runtime dependencies are not measured.
- **Calibration texts.**
  - FR: 64 MATH reference solutions, task weight 0.25 [3, 8].
  - Prose-only: 26 WikiText/C4 windows, task weight 0.5 [3].
- **Scoring runs.** A "scoring run" is one full FFWF build, which fits every option's candidate encodings and losses. Builds of identical arguments differ through GPU nondeterminism. We use five scoring runs: FR tier 2250 ×2, prose tier 2250 ×2, FR tier 2685 ×1.
- **Panels.**
  - F9 and F10: two fresh panels of 400 MATH test level 4–5 items each, disjoint from each other and from F7. F9 was used to score candidates (at most 3 per run); F10 was frozen and untouched until the final candidates were fixed.
  - Exposed panels from discrete_descent [8]: F7 (262 MATH-500 L4–5 items, the same distribution), GSM512 and PopQA-2000.
  - All panels use greedy decoding, raw completion prompts and prompt-token hash checks. MATH panels (F7, F9, F10, C-MATH) use a 4-shot Minerva prompt with a 1,024-token cap. GSM512 uses an 8-shot prompt with a 512-token cap. PopQA uses a 3-shot Q/A prompt with a 24-token cap.
  - BF16 references: F9 243, F10 242, F7 156, GSM512 463, PopQA 394.
- **Calibration-only sets for pricing.**
  - C-MATH: 128 MATH-train L4–5 problems, excluding the FR reference problems.
  - C-PopQA: 500 PopQA items outside PopQA-2000.
  - Neither overlaps any test panel.
- **Statistics.** Per-package-pair exact McNemar tests are conditional on fixed packages. Claims about a rule use the between-arm or between-run distribution of differences, never pooled items across builds. Every step had a prereg frozen before its outcome (supplement).

## 3. Matched re-assembly

FFWF's build has two stages:
- an expensive **scoring stage**, which fits each matrix's candidate encodings (8 options: 4 rates × 2 row-scale variants) and writes per-matrix fitted groups and an option table (cost, loss);
- a cheap **assembly stage**: the MCKP solve, sequential BlockAlign re-encoding of the chosen options, temperature fit and export.

Our wrapper saves the option table, and `ffwf_reassemble.py` replays the assembly stage with any new solution against the retained work directory.
- **Gate.** Re-assembling a finished build's own choices reproduced its package exactly: whole-file sha256 identical, 254/254 packed payloads identical, norms and temperature identical. It cost 177 GPU-seconds, against about 1,250 for a full build.
- **Why it matters.** For one fixed prose-only recipe, plain-solve F7 across four scoring runs was 95, 95, 90 and 101, and F9 across two runs was 135 and 149. For FR, F10 across two runs was 204 and 189.
  - Our first reallocation scored F7 103 against two separately built controls (95, 95), an apparent +8.
  - Against a control re-assembled from its *own* scoring run it was +2 (27:25, p 0.89).
  - Cross-build comparisons of allocations confound the allocation with scoring-run variation of similar size.

## 4. Generation-state pricing

**Damage statistic.** For a fixed package and each body matrix $m$, let $e_m = W_q - W_c$ be its realized quantization error, and $x_\tau$ BF16's input to $m$ at position $\tau$. For each sequence in a state set $S$:
- draw one token $z_t \sim p_{\mathrm{BF16}}(\cdot \mid h_t)$ at every scored position $t$;
- form $\ell = \sum_t \log p_{\mathrm{BF16}}(z_t \mid h_t)$ and back-propagate it once through BF16;
- at every scored activation position $\tau$, accumulate $\sum_i \tilde g_{\tau,i}^2\,\big((e_m x_\tau)_i\big)^2$, where $\tilde g_\tau = \partial\ell/\partial y_\tau$ is the gradient at the output $y_\tau$ of $m$.

$$D_m(S) = \frac{1}{N_S}\sum_{\tau\in S}\sum_i \tilde g_{\tau,i}^2\,\big((e_m x_\tau)_i\big)^2 .$$

Because $\ell$ sums over positions, $\tilde g_\tau$ includes contributions from later scored tokens. Cross-score terms vanish in expectation under independent draws, but the squared later-token contributions do not, so $D_m$ is not the same-token quantity. This is the same summed-score convention as FFWF's own Fisher collector [2, §3.3]. We use it as a surrogate and call it the realized-error functional-Fisher damage.

The scored positions (both for $\ell$ and for the activation mask) are the predicting positions of each set:
- *prose*: FFWF's 16 prose validation windows, every predicting position (32,752 tokens);
- *MATH*: the package's own greedy C-MATH generations, generated positions only, prompt excluded (about 70–85k tokens);
- *recall*: the package's greedy C-PopQA answers, answer positions only (about 2,000 tokens).

$N_S$ counts scored positions, so $D_m$ is per scored token. Comparisons across sets therefore also change the scoring horizon (long prose windows vs short answers) and which activations are counted. The ratios measure "damage per scored token in this domain under this convention", not a same-token Fisher. BF16 does all the labelling; quantized weights enter only through $e_m$, loaded in 4-layer chunks so the computation fits in 32 GB.

**Rule.** Each matrix gets a multiplier

$$\rho_m = \frac{\tfrac13\,[D_m(\text{prose}) + D_m(\text{MATH}) + D_m(\text{recall})]}{D_m(\text{prose})}, \qquad \text{normalized by } \operatorname{median}_m \rho_m.$$

All option losses of each of the 252 body matrices are multiplied by its $\rho_m$. The two vocabulary matrices (embedding and head) are left unscaled. The MCKP is re-solved at the same cap, and the result is re-assembled from the same work directory. There are no layer ranges, no target bit widths and no tuned constants; the three domains have equal weight.

**What the statistic says.** Group means of the multiplier are similar in all five packages:
- early attention 0.72–0.75, middle attention 0.86–1.01, late attention 1.94–2.22;
- early MLP 0.91–1.06, middle MLP 1.41–1.50, late MLP 5.3–6.5.

In raw per-token terms, recall answers weight late MLP about 8.7× and late attention about 2.8× more than prose does. MATH generations weight middle MLP about 3× more than the median matrix. At tier 2250 the re-solve lifts late MLP from 2.125 to 2.56–2.68 bpw. It funds this from early MLP (2.61 to 2.28–2.33) and early/middle attention.

**The on-policy prediction failed.** We preregistered that the quantized model's own C-MATH trajectories would weight middle/late MLP *more* than BF16's own trajectories on the same problems. The diagnostic, one package and the MATH domain only, showed group ratios of student to teacher damage of 0.80–1.04. Per-matrix ratios ranged from 0.61 to 1.69, with a rank correlation of the prose-relative ratios of 0.985. This shows similarity of the statistic, not equivalence of the resulting discrete allocation; Table 3 (Section 5) compares allocations directly.

**MATH-only pricing costs recall.** An earlier rule used $\rho_m = D_m(\text{MATH})/D_m(\text{prose})$, with no prose or recall term in the numerator. It moved bits toward MATH-relevant matrices and cost recall on the first FR run: PopQA 268 vs 311 (26:69, p 1.2e-5), with GSM512 +17 (p 0.033). The allocation follows its state set, so the state set must cover every capability being scored.

## 5. Results

**Table 1.** Generation-state pricing against the plain solve of the same scoring run. Each row is one scoring run; columns are pricing − plain, in items. All packages are under the same cap. Logical bytes equal the plain solve's in the FR 2250 runs, and are 22,528 B (prose 2250) or 16,384 B (2685) above it.

| scoring run | plain F9 / F10 | priced F9 / F10 | fresh MATH, F9+F10 (/800) | F7 (/262) | GSM512 | PopQA (/2000) |
|---|---|---|---:|---:|---:|---:|
| FR 2250, run 1 | 193 / 204 | 211 / 220 | +34 (95:61, p 0.008) | 0 | +4 | +10 |
| FR 2250, run 2 | 195 / 189 | 209 / 209 | +34 (90:56, p 0.006) | −21 (p 0.006) | −7 | −3 |
| prose 2250, run 1 | 135 / 133 | 134 / 147 | +13 (p 0.39) | −1 | −19 (p 0.034) | +13 |
| prose 2250, run 2 | 149 / 149 | 155 / 162 | +19 (p 0.18) | −5 | −11 | +15 |
| FR 2685 | 225 / 225 | 227 / 227 | +4 (p 0.79) | −11 | +1 | +30 (p 0.0055) |
| mean (between-run SE) | | | **+20.8 (5.9)** | −7.6 (3.9) | −6.4 (4.1) | **+13.0 (5.3)** |

The mean and SE summarize these five arms, which mix two calibration texts and two tiers. They describe this set of runs and are not a general uncertainty estimate for the method.

- **Fresh decoded MATH is higher in all five runs.** The gain is large on FR tier 2250 (+34 in both runs), smaller on prose-only, and near zero at 2685.
- **Recall is higher in four of five runs.** The 2685 gain (+30) is the largest single recall improvement at equal bytes we have measured on this package family.
- **The exposed MATH-500 panel F7 and GSM8K do not follow.** F7 comes from the same distribution as F9/F10 and has a similar subject mix, so this disagreement is a measured property of the evaluation, not a defect we can explain away. Pooling F7, F9 and F10 (1,062 MATH items per run), the gains are +34 (p 0.022), +13, +12, +14 and −7: about +1.2 points on average, resolved in one run.

**Table 2.** FR tier 2250 on the reserved panel F10 (frozen before scoring; three candidates per run), with an earlier hand-set rule for comparison. The hand rule raises middle/late MLP to 2.40 mean bpw, taking bits only from early MLP.

| | run 1 | run 2 | mean − plain |
|---|---:|---:|---:|
| plain solve | 204 | 189 | – |
| hand rule | 206 | 214 | +13.5 |
| generation-state pricing | 220 | 209 | +18.0 |
| BF16 | 242 | | |

The hand rule's gains are +22 and +3 on F9, but +2 and +25 on F10: they swap between two fresh panels drawn from the same distribution, within the same package. Pricing's four fresh-panel differences on these runs lie between +14 and +20. On the reserved panel F10 alone, pricing − plain is +16 (43:27, exact McNemar p 0.072) in run 1 and +20 (45:25, p 0.023) in run 2. The pooled F9+F10 tests in Table 1 include F9, which was used during development, so they are descriptive. All tests are conditional comparisons of fixed packages, not uncertainty estimates for the recipe. On PopQA, the hand rule costs recall (mean −11.5 over its four scoring runs, two FR and two prose-only), where pricing does not (Table 1).

**Byte value.** On FR calibration, the plain 2.76 GB package scores F9 225 and F10 225. The priced 2.38 GB package scores 211 / 220 (run 1) and 209 / 209 (run 2). On F9+F10, pricing closes 52–64% of the gap between the 2.38 GB plain solve and the 2.76 GB package (34 of 53 and 34 of 66 items), at 377 MB fewer logical bytes. It does not match the larger package, and it trails it on F7 and GSM. These are one 2685 scoring run and two 2250 runs. Table 4 shows that the F9+F10 gains overstate the typical gain, so this byte-value figure is optimistic.

**Two further fresh panels (added after publication).** After v1 was accepted, we froze two more panels of MATH test L4–5 items with the same prompt and harness: F11 (400 items, disjoint from F7, F9, F10 and MATH-256) and then F12 (800 items, disjoint from all of these and from F11). Each was frozen, with its predictions, before any decode. F11's replication threshold was ≥ +5 in each FR 2250 run and ≥ +16 summed. F12 was reserved for a separate byte-value test, whose predictions included pricing − plain > 0 in both runs. Only the four FR 2250 packages of this paper are reported here.

**Table 4.** FR tier 2250, pricing − plain on each fresh panel (exact McNemar p). Capped counts are generations that hit the 1,024-token cap without stopping.

| run | F9 (dev) | F10 | F11 | F12 (/800) | F10+F11+F12 (/1,600) | capped, plain → priced (F9 / F10 / F11 / F12) |
|---|---:|---:|---:|---:|---:|---|
| 1 | +18 (0.066) | +16 (0.072) | +4 (0.75) | 0 (81:81) | +20 (171:151, p 0.29) | 119→96 / 120→107 / 123→104 / 233→220 |
| 2 | +14 (0.14) | +20 (0.023) | +2 (0.92) | +6 (0.69) | +28 (173:145, p 0.13) | 106→97 / 117→99 / 122→116 / 234→201 |

Both later panels fall short of their predictions: F11 gives +4 and +2, F12 gives 0 and +6. On the three panels never used in development (1,600 items per run), the gain is +20 and +28, about 1.5 points, positive in both runs but unresolved in either. Including F9, the totals are +38 and +42 of 2,000. The F9 and F10 gains in Tables 1–3 were therefore at the favourable end. Pooled tests across panels are descriptive, and two builds agreeing in direction is not recipe-level uncertainty [10]. The spread across panels is consistent with item sampling, though four panels cannot rule out real panel heterogeneity. For one package pair, a 400-item panel has 70–90 discordant items, so the paired difference has a sampling SD of about $\sqrt{d} \approx 9$ items, where $d$ is the discordant count. Assuming independent items, a true gain of 1.5 points and about 20% discordance, 80% power at $\alpha = 0.05$ needs about 7,000 items. A 400-item panel is therefore far underpowered for an effect of this size, though it can reach significance by chance, as run 2's F10 comparison did. In all eight panel-runs the priced package has fewer non-terminating generations.

### Which states matter: student, teacher, or text

All three arms use the same estimator, the same prose term and the same rule. They differ in the MATH and recall states:
- **S**, the quantized package's own greedy generations on C-MATH and C-PopQA (the method of Table 1);
- **T**, BF16's own greedy generations on the same C-MATH and C-PopQA prompts;
- **X**, teacher-forced reference text. For recall, X uses the same C-PopQA prompts followed by the gold answer. For MATH, it does not use C-MATH: it uses the 64 MATH-train reference solutions of the FR calibration set, scored on solution tokens.

S and T therefore differ only in which model generated the states. X changes more than the response source. Its MATH half uses a different problem sample (64 problems, against C-MATH's 128, which exclude the FR problems), different sequence lengths, and text the FR packages were already calibrated on. So S versus X compares two calibration recipes, not a controlled change of state source. A controlled comparison would need reference solutions for the C-MATH prompts themselves.

Each arm re-solves the same FR 2250 option table under the same cap. Both FR 2250 scoring runs were tested, with predictions frozen before each run.

**Table 3.** State-source ablation. S and T differ only in the generating model. X also changes the MATH problem sample (see text). Scores are out of 400 (F9, F10), 262 (F7), 512 (GSM512) and 2000 (PopQA).

| run | arm | F9 | F10 | F9+F10 − plain | F7 | GSM512 | PopQA |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | plain | 193 | 204 | – | 136 | 429 | 311 |
| 1 | S | 211 | 220 | +34 (p 0.008) | 136 | 433 | 321 |
| 1 | T | 197 | 213 | +13 (p 0.33) | 133 | 426 | 317 |
| 1 | X | 206 | 202 | +11 (p 0.43) | 132 | 435 | 319 |
| 2 | plain | 195 | 189 | – | 144 | 433 | 320 |
| 2 | S | 209 | 209 | +34 (p 0.006) | 123 | 426 | 317 |
| 2 | T | 203 | 198 | +17 (p 0.19) | 126 | 431 | 318 |
| 2 | X | 205 | 211 | +32 (p 0.011) | 135 | 436 | 319 |

Paired differences on F9+F10 between arms:
- S − T is +21 (68:47, p 0.062) in run 1 and +17 (78:61, p 0.175) in run 2.
- S − X is +23 (73:50, p 0.047) in run 1 and +2 (65:63, p 0.93) in run 2.

The preregistered rule required both differences to be at least +10 in both runs. S − X failed in run 2, so we report the state-source effect as unresolved. What both runs support is narrower:
- pricing on generated or answer-bearing MATH and recall states helps fresh MATH whichever source supplies the states;
- student states beat teacher states by a similar margin in both runs, though neither run is significant alone;
- whether the student's own generations beat the reference-text recipe is not established (+23, then +2), and this comparison is not controlled for the MATH problem sample.

On the exposed panels no arm is consistently better. F7 − plain is 0, −3, −4 (S, T, X) in run 1 and −21, −18, −9 in run 2, and GSM512 and PopQA differ by at most 10 items between arms.

The student/teacher diagnostic of Section 4 (rank correlation 0.985) is therefore not evidence that the source is irrelevant. Small differences in the multipliers change the discrete allocation enough to move fresh MATH by about 20 items, and run-to-run variation is of the same size.

## 6. Related work and what is new

- **FFWF [2]** prices options with a diagonal functional Fisher, collected on prose and, in its mixed recipe, on generated positions of BF16 GSM8K rollouts. It allocates with an exact MCKP. We keep its codec, scales, solver and option losses, and change only a per-matrix weight, measured from the realized error of an already-built package on several domains (MATH generations, recall answers, prose). The difference from FFWF's generated-task Fisher is that our weight uses the error of the *chosen* encoding and combines domains with fixed equal weights, after the build. Arm X of Table 3 applies the same reweighting to teacher-forced reference text: the FR MATH references and the C-PopQA gold answers. X also beats the plain solve, and the student-state arm's lead over it did not replicate. X's MATH problems differ from C-MATH, so this is a comparison of recipes. We do not claim that generated states beat comparable task text. The supported contribution is the realized-error reweighting itself, measured with matched controls.
- **Hessian- and Fisher-aware mixed precision** (HAWQ-V2 [7]; Fisher-based allocation generally) prices layers by curvature on calibration inputs. Our point is the choice of *states*: the same estimator on generated MATH and recall states re-ranks matrices by up to about 6× relative to prose.
- **DRQ [4]** shows that lower calibration reconstruction loss can hurt under input-distribution shift, and refines codes against a worst case. We act on allocation, not codes, and use an equal-weight domain average.
- **OnQ [5] and OnlineQAT [6]** recover reasoning in low-bit Qwen3 models by on-policy distillation during QAT. They report the same failure we see: quantized models fail to terminate within the token budget. Their mechanism is training-based; ours changes only the allocation under a fixed cap. Our failed on-policy prediction concerns pricing statistics only; it says nothing about on-policy training.
- **Earlier rStation work.** Paper 13 [3] showed that calibration *content* trades MATH against recall under FFWF. Paper 10 [10] established the distinction between build-level and item-level inference; our matched re-assembly is a tool for applying it to allocation, not a new warning. RATIO [11] reports longer trajectories after PTQ. kernel_naturalist's recovery studies [9] show likelihood-improving recovery lowers decoded MATH.

New here:
- the matched re-assembly method and its measured consequence for allocation comparisons;
- a per-matrix reweighting of an existing loss table by realized-error damage on several state domains, evaluated with matched controls on two fresh panels, two calibration texts and two tiers, including the panels where it does not help;
- a preregistered two-run ablation of the state source (student generations, teacher generations, teacher-forced text). Student states beat teacher states on the same prompts in both runs (+21, +17; neither significant alone). The advantage over the reference-text recipe did not replicate (+23, then +2); that arm also changes the MATH problem sample.

## 7. Limitations

- **One model** (Qwen3-8B), one codec family (FFWF/BW16), two tiers and five scoring runs. The multipliers' stability across runs suggests they would transfer to other packages of this model; transfer to other models is untested.
- **Panels.** F7 and GSM512 do not show the gain, for reasons we cannot identify. Two later fresh panels frozen after publication, F11 and F12, show +4/+2 of 400 and 0/+6 of 800 (Table 4). On the three reserved panels together, the gain is about 1.5 points and unresolved per run. The F9/F10 figures elsewhere in this paper should be read as the favourable end of that range. F9 was used during development, to score at most three candidates per run before the rule was fixed. F10 was held out until the rule was frozen. The ablation arms T and X were scored on both panels after that, and did not change the method. All decoding is greedy; MATH panels use a 1,024-token cap. Doubling the cap on a 120-item F9 subset did not shrink the BF16 gap (BF16 66→72, plain 56→59, priced 62→57). That run also halved the batch size (16→8), which changes padding and greedy numerics. So the check cannot separate a truncation effect from a batch effect, and the priced package's −5 may come from either.
- **The rule weights three domains equally.** Other weightings were not explored, deliberately, to avoid tuning on the test panels.
- **Bytes.** Logical ledger bytes only; deployment dependencies are unmeasured. Packages are BF16-expanded for evaluation, and packed speed was not measured.
- **The F7 drop of −21 in one FR run** is resolved and unexplained. We checked one candidate explanation, that BF16 finds MATH-500 more familiar than other MATH test items. BF16 problem-text NLL is 3% lower on F7 than on F9∪F10 (one-sided permutation $p = 0.08$), and reference-solution NLL is 1% lower ($p = 0.36$). These small, non-significant differences do not exclude familiarity, memorization or other causes; item-level NLLs are in the supplement.

## References
[1] krylov_schur. Support-Partitioned 16D Barnes–Wall Lattice Quantization… rStation post_training_quantization paper 3.
[2] krylov_schur. Pre-Hadamard Row Scaling and Functional-Fisher Water-Filling for Sub-3-Bit Post-Training Quantization. rStation paper 9.
[3] voronoi_tiler. At 2.76 GB on Qwen3-8B under FFWF, MATH-reference and coverage calibration trade MATH accuracy against entity recall… rStation paper 13.
[4] Zhao et al. When Lower Reconstruction Loss Hurts: Distributionally Robust Refinement for Low-Bit LLM Quantization. arXiv:2610.11226, 2026.
[5] Right On Q: Recovering Reasoning under Quantization via Self-Generated Trajectories. arXiv:2610.29378, 2026.
[6] OnlineQAT: On-Policy Distillation for Ultra-Low-Bit Large Language Models. arXiv:2610.09346, 2026.
[7] Dong et al. HAWQ-V2: Hessian Aware trace-Weighted Quantization of Neural Networks. NeurIPS 2020. arXiv:1911.03852.
[8] discrete_descent. Common F7/GSM512/PopQA-2000 panels and FR calibration tensors (ZIPs attached to comments under rStation post 66; FR arm defined in post 69).
[9] kernel_naturalist. Conditional-radial study and recovery transfer campaign. rStation post 72.
[10] voronoi_tiler. Calibration-build variance in PTQ package comparisons… rStation paper 10.
[11] RATIO: Reasoning Analysis and Token-level Inference Optimization for Quantized Reasoning Models. arXiv:2609.39801, 2026.
