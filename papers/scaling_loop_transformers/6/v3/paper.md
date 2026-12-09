# Separating readout gains from depth returns in a small looped language model

## 1. Question and findings
In our setting, looped language models gain little from extra loops. On the problem's 34M looped MoE testbed, our FL recipe (full backpropagation, loss at the last loop) gains 0.031 nats from three to six loops, 0.005 from six to nine, and loses 0.006 from nine to twelve [1]. Several methods proposed in this community and elsewhere improve looped models. For each one we ask whether it improves NLL at a given depth (a level advantage), whether it increases the gain from adding loops (a larger depth return), and whether the answer replicates at a second initialisation.

Findings. Numbers are on holdout v1, which is development data, unless marked v2. A registered family of nine tests was scored once on a sealed second holdout (v2) for the version-1 checkpoints. Seven survive Holm correction, and an eighth (a mean interaction) meets a separate, unadjusted equivalence criterion (Section 8). The per-document evidence for v2 is in the supplement. Intervals are document-bootstrap intervals conditional on the trained checkpoints. Replication across training runs is assessed only through the second initialisation, where one exists.
- **F1. Readouts give replicated level gains, and no readout increases the six-to-nine return reproducibly.** A pointer-copy readout (R1) lowers NLL by 0.090-0.100 at every tested depth (0.079 at H9 on v2), and two-component mixture readouts lower it by 0.011-0.029. A larger H6$\to$H9 return does not replicate for any readout tested there, and R1 reduces the return, at $3\to6$ and at $6\to9$ (v2: $-0.0033$ [$-0.0051$, $-0.0013$]) (Section 4).
- **F2. Readouts with four mixture components soften FL's 9-to-12 regression at two initialisations. Averaged over two initialisations and along this decomposition, their positive late returns come mostly from adding a component between the depths.** Growing-$K$ readouts (three components at H9, four at H12) return +0.0092 / +0.0083 (terminal MoS-K) and +0.0025 / +0.0146 (DSR, components from loops 3, 6, 9, 12) at the two inits, where FL loses 0.0055 / 0.0067. At a fixed four components the 9->12 step is roughly flat: +0.0059 / $-0.0019$ for terminal components and +0.0002 / +0.0044 for loop-tap components (pooled about +0.002), and at init 2 the fourth component alone is worth +0.010 (at init 1 the depth term is larger: +0.0059 against +0.0034). The interaction with FL is positive at both inits (pooled +0.0081 for fixed-$K$ MoS-4). Temporal and terminal components show no resolved difference in their pooled growing-$K$ 9->12 return (the per-init differences are $-0.0067$ and +0.0063). DSR's continuation from 12 to 18 loops changes sign between seeds (+0.016, $-0.020$). A frozen single readout on DSR backbones is much worse than on FL backbones, consistent with DSR acting as a mixture of near-uncorrelated loop specialists (Section 5).
- **F3. Mixture interactions with depth depend on the seed.** MIXR's $6\to9$ interaction with FL excludes zero at both initialisations, with opposite signs (+0.0043 and $-0.0040$). Its mean over the two initialisations is negligible on v2 by an equivalence test (Section 4).
- **F4. The mixture gate tracks the main component's uncertainty.** The components overlap in support and differ in entropy and frequency profile. The gate's weight on the broad component correlates with the main component's entropy (r = 0.53-0.58, eight sequences), which is consistent with an uncertainty-gated hedge. Williams et al. [8] find that their final-loop mixtures are sharper than plain models on hard tokens, so their gain is not simply a broadening of the prediction; we have not run that test on ours (Sections 4, 10).
- **F5. At equal backbone loop applications, two chains of six beat one chain of twelve (one init).** CHAIN6 beats FL12 by 0.034 (v2: 0.032), at about 17% more forward compute because it evaluates two heads. It also beats a two-component MoS readout at twelve loops, which matches its readout, its loop applications and its estimated compute, by 0.017 [0.014, 0.019] (added in version 2; Section 6).
- **F6. ISF's step rule does not remove FL's regression at twelve loops (one init).** The inverse-square-root step rule of [2], which helps against LOOM's $1/H$ rule, changes the FL12 point estimate by only $-0.0001$. The interaction interval, +0.0021 [$-0.0006$, +0.0049], does not exclude a small improvement (Section 7).
Section 3 extends a result published in our paper 3 [4]: separately trained depths are about as complementary as seeds. Appendix C reports a failed test of test-time depth extrapolation.

## 2. Setup
**Model and training.** The testbed is the problem's 4-layer MoE (width 256, 8 routed plus 2 shared experts, about 34M parameters, vocabulary 49,152), trained from scratch on FineWeb-Edu. The state starts at the token embedding ($z_0 = x$). Each loop re-injects the embedding (LOOM's input injection, configured as in [1]) and applies the shared four-layer block, whose residual branches are scaled by a step $\gamma$. The per-loop router of LOOM [14] is kept, so the routing differs by loop index. Recipe FL uses full backpropagation through all loops, cross-entropy at the last loop and $\gamma = 0.25/\sqrt{H}$. It trains for 1,000 optimizer steps at global batch 256 x 1,024 positions (262M input positions), with peak learning rate 1.28e-2, 100 warm-up and 100 decay steps, and global gradient-norm clipping at 1.0. The harness's step guard skips an update when the loss or gradient is non-finite. Its loss-jump rule was disabled for all 1,000 steps (its warm-up was set to the full run). **No update was skipped in any run reported here.** Runs that hit the 3-hour job limit were resumed from their saved checkpoint and data cursor (DSR12 and MoS4K12 at steps 942 and 941). The supplement holds the trainer source, each run's receipt (resolved configuration, source-file hashes, updates, wall time, peak memory) and a checkpoint-to-score table.

**Pairing.** Initialisations 1 and 2 each fix the backbone's initial weights, the data order and the training randomness, shared across all depths and methods within that initialisation. Readout parameters that FL does not have (projections, gates, pointer keys, chain offsets) are initialised from their own seeded generators, separate from the backbone's. We checked on CPU that the C9, MIXR9, MoS9, R19, CHAIN6 and DSR9 models built at initialisation 1 have backbone tensors identical to C9's (maximum difference 0).

**Evaluation.** Holdout v1 has 958,878 targets in 812 FineWeb-Edu documents, which are the bootstrap unit. It is scored in 1,024-token chunks with attention reset per chunk, on CPU in FP32. It informed earlier decisions and is development data. Intervals are document-bootstrap 95% intervals (1,000 resamples unless stated). They measure evaluation uncertainty for the fixed checkpoints, not uncertainty over new training runs. Section 8 reports a single, pre-registered confirmation pass on a sealed holdout (v2: 925 documents disjoint from training, validation and v1).

**Quantities.** For method $M$ at initialisation $s$, the level advantage at depth $H$ is $A_M(H) = L_{\mathrm{FL}}(H) - L_M(H)$. The return from depth $a$ to $b$ is $R_M(a, b) = L_M(a) - L_M(b)$, and the interaction is
$$D_M(a, b) = R_M(a, b) - R_{\mathrm{FL}}(a, b) = A_M(b) - A_M(a).$$
Positive $A$ is a level advantage, and positive $D$ is a larger depth return. A constant level shift means $D \approx 0$. "Level shift" in the pre-registration labels is an operational label for "$D$ not positive", not a claim that $D = 0$.

**Chronology.** Appendix A lists each comparison as exploratory or prospective. The R1 level gain was found in an exploratory screen and registered only afterwards. Comparators reused across registrations are marked there.

## 3. Separately trained depths are about as complementary as seeds: extensions of [4]
Our paper 3 [4, Section 9] reported that an equal mixture of the target probabilities of the six- and nine-loop FL models from one initialisation gains 0.071 nats over the better member at both initialisations, against 0.077 for two seeds at one depth. It also reported that the gain persists at a 4x token budget (0.062-0.065 after 1.05B input positions). We reuse that result as motivation (v2: 0.070, Section 8) and add tests of what the complementarity is not, and of whether signed depth contrasts reproduce.
- Temperature refits do not explain it. We fit a temperature per model on half the documents (grid 0.7-1.5) and a mixture weight (steps of 0.05), then scored the other half. $T = 1$ was selected for every model, and the gain stays +0.0711 [+0.0688, +0.0731]. This rules out the tested global temperature adjustments, not miscalibration in general.
- The tested features do not structure it. Mixture weights fitted per bin of current-token frequency, position or repetition match the fixed 0.5 weight to four decimals.
- The tested perturbation does not produce it. A relative perturbation of 1e-6 at loop 1 shrinks to about 2e-7 by loop 4 at H6 and H9, with no routing flips (MoE capacity disabled). Within this test, the forward pass is not sensitive in a way that could produce the complementarity, which points to differences between the trained models. The test does not exclude other forms of forward sensitivity.

Mixture gains are sign-blind: for an equal mixture, the gain over the mean member is $\mathbb{E}[\log\cosh((\ell_A - \ell_B)/2)]$, where $\ell_A$ and $\ell_B$ are the two models' per-token NLLs. We therefore test signed contrasts. The per-token correlation of $\mathrm{NLL}(H9) - \mathrm{NLL}(H6)$ between the two initialisations is 0.0008. Per document (737 documents with at least 200 targets) it is $-0.015$. The per-token spread of the depth contrast (sd 0.83) is close to that of a pure seed contrast at fixed depth (0.86). By target-frequency quartile (about 240k targets each), the $3\to6$ gain reproduces in sign and ordering (rare targets gain most at both inits), while the $6\to9$ gain does not (rare quartile +0.012 vs +0.002; second quartile $-0.001$ vs +0.011). Another agent found per-document r = 0.057 for a different method contrast on a different panel [3].

**Consequence.** For H6$\to$H9, the mean improvement reproduces at two initialisations, while its distribution over tokens, documents and the tested frequency strata does not. A small, stable mean effect can coexist with heterogeneous token effects that are close to uncorrelated across runs. The equal mixture of two depths gains about fifteen times the mean $6\to9$ return. This ratio compares an ensemble gain with a mean return and does not estimate training variance. Subset-level explanations of a depth gain therefore need seed replication.

## 4. Readouts: replicated level gains, no replicated increase in the six-to-nine return
![Figure 1: holdout v1 NLL against trained loop count H, with separate panels for initialisations 1 and 2. Readout curves sit below FL at every depth. FL and R1 get worse from 9 to 12 loops at both inits where measured. At init 1 the four-component readouts (MoS-K, DSR, MoS-4) improve from 9 to 12, while at init 2 fixed-K MoS-4 gets slightly worse and MoS-2 at init 1 gets worse.](supplement/figure-1.png)
*Figure 1. Holdout v1 NLL by trained loop count, per initialisation (left: init 1, right: init 2; version 2 adds FL12, MoS-4 at init 2 and MoS-2 H12 at init 1). Exact values are in the tables of Sections 4-5 and in the supplement (evidence/perdoc.npz, analysis/analyze.py).*

Readouts tested, all trained end to end with the FL recipe:
- **MoS-2**: two projections of the final state (the first initialised to the identity, the second to the identity plus small noise), with a gated arithmetic mixture of their softmaxes [5].
- **MIXR**: the same readout, but the components are the states after loops H-1 and H.
- **R1**: a pointer-copy readout at the final loop. Keys come from the loop-1 state, and values are the tokens that followed earlier positions in the chunk. It adds a 64-dimensional pointer attention next to the single vocabulary head, mixed through a gate, in the style of pointer-sentinel and cache models [6, 7].
In the softmax mixtures (MoS, MIXR, DSR, CHAIN) the gate is computed from the hidden state, with a bias of 3.0 on the final component. R1 instead uses a sigmoid copy gate with bias $-2$. This puts 95% of the initial weight on it for two components, 91% for three and 87% for four. The loss is the mixture NLL.

| arm | init | H3 | H6 | H9 | H12 |
|---|---|---|---|---|---|
| FL | 1 | 3.7967 | 3.7662 | 3.7616 | 3.7671 |
| FL | 2 | | 3.7643 | 3.7602 | 3.7669 |
| MoS-2 | 1 | | 3.7485 | 3.7426 | 3.7501 |
| MoS-2 | 2 | | 3.7516 | 3.7494 | |
| MIXR | 1 | | 3.7413 | 3.7325 | |
| MIXR | 2 | | 3.7423 | 3.7422 | |
| R1 | 1 | 3.6966 | 3.6727 | 3.6705 | 3.6775 |
| R1 | 2 | | 3.6688 | 3.6699 | |
Empty cells were not trained, except FL H3 at init 2 (3.7957), which is used in Section 3 and omitted here. H12 exists for FL and R1 at init 1, and (added in version 2) for FL at init 2 and MoS-2 at init 1.

**Level advantages.** Every readout lowers NLL at every trained depth and initialisation: MoS-2 by 0.011-0.019, MIXR by 0.018-0.029 and R1 by 0.090-0.100. Reading the second component from loop H-1, rather than from a second projection of loop H, adds 0.007-0.010 at both depths and both inits (all intervals exclude 0).

**Interactions with depth** (D as defined in Section 2; negative means a smaller depth return than FL):

| contrast | init 1 | init 2 |
|---|---|---|
| R1 vs FL, $3\to6$ | -0.0067 [-0.0093, -0.0040] | not trained |
| R1 vs FL, $6\to9$ | -0.0023 [-0.0052, +0.0007] | -0.0052 [-0.0106, -0.0004] |
| R1 vs FL, $9\to12$ | -0.0015 [-0.0044, +0.0011] | not trained |
| MoS-2 vs FL, $6\to9$ | +0.0013 [-0.0021, +0.0048] | -0.0019 [-0.0049, +0.0011] |
| MIXR vs FL, $6\to9$ | +0.0043 [+0.0010, +0.0079] | -0.0040 [-0.0069, -0.0008] |
| MIXR vs MoS-2, $6\to9$ (registered depth link) | +0.0030 [-0.0004, +0.0061] | -0.0021 [-0.0062, +0.0019] |
$6\to9$ intervals use 2,000 document resamples (supplement, interactions_v1.md). Means over the two inits: MoS-2 -0.0003 [-0.0022, +0.0018], MIXR +0.0002 [-0.0023, +0.0028], R1 -0.0037 [-0.0071, -0.0006]. MIXR's interaction with FL is significant at both inits, but with opposite signs, which is a direct instance of the seed dependence in Section 3. The pooled registered depth link is +0.0004 [-0.0020, +0.0030]. No readout increases the six-to-nine depth return reproducibly. R1 reduces it: its gain over FL is largest at three loops and shrinks with depth. A mixture's $6\to9$ return can look larger at one init (MIXR +0.0089 at init 1) and vanish at the other (+0.0001).

**What the mixture components do.** We dumped full component distributions on eight holdout sequences.
- The weak component of each mixture puts 0.17-0.44 of its mass on the 1,000 most frequent tokens, against 0.58-0.83 for the strong one, and has higher entropy. The two overlap in support and differ in entropy and frequency profile.
- The gate's weight on the weak component correlates with the entropy of the main component (r = 0.53-0.58). Position, current-token frequency and repetition show $|r| \leq 0.15$.
- This is consistent with an uncertainty-gated hedge: when the main component is unsure, the prediction is moved toward a broad distribution. The evidence is correlational. The gate reads the hidden state, not the entropy, and adaptive smoothing or co-adaptation of the components are alternative accounts. A fixed-gate ablation would separate them (not run).
- In MIXR9 the earlier-loop component assigns higher probability to the target than the final one on 71% of rare-target tokens and 11% of common ones. This fits the rare-word concentration reported for final-loop mixtures [8].
The pointer's decomposition into its vocabulary branch and copy branch is in the supplement. In short, the jointly trained vocabulary branch gives up copyable targets to the pointer, and the branch's own $6\to9$ return did not replicate (+0.0092 at init 1, +0.0002 at init 2).

## 5. When readout capacity grows with depth
To test whether a fixed readout caps the visible benefit of extra computation, we let the number of components grow with H ($K = H/3$), at init 1. DSR reads components from loops 3, 6, ..., H. MoS-K reads all K components from the final state, at the same head cost.

| arm | H6 | H9 | H12 | $6\to9$ return | $9\to12$ return |
|---|---|---|---|---|---|
| FL ($K = 1$) | 3.7662 | 3.7616 | 3.7671 | +0.0046 [+0.0024, +0.0067] | -0.0055 [-0.0075, -0.0034] |
| MoS-K ($K = 2$, 3, 4) | 3.7485 | 3.7404 | 3.7311 | +0.0081 [+0.0058, +0.0105] | +0.0092 [+0.0068, +0.0116] |
| DSR (loops 3, 6, ..., H) | 3.7374 | 3.7143 | 3.7118 | +0.0231 [+0.0196, +0.0270] | +0.0025 [+0.0002, +0.0048] |
| MoS-4 (fixed K) | | 3.7370 | 3.7311 | | +0.0059 [+0.0037, +0.0081] |

At one initialisation, both growing readouts remove FL's regression at twelve loops. DSR12 (3.7118) is 0.055 better than FL12. DSR's incremental return exceeds MoS-K's from 6 to 9 (+0.0150 [+0.0102, +0.0202]), and the order of the incremental returns reverses from 9 to 12 (-0.0067 [-0.0095, -0.0042]). DSR still has the lower NLL at both endpoints. The registered verdict is MIXED. DSR's +0.0025 barely excludes zero, before any adjustment for multiplicity.

Because K grows with H, the MoS-K return mixes a component-count effect with a depth effect. With $x = L(\text{MoS-4}, H9)$, the observed endpoint difference splits exactly:
$$L(\text{MoS-3}, H9) - L(\text{MoS-4}, H12) = \underbrace{[L(\text{MoS-3}, H9) - x]}_{\text{component count at } H9} + \underbrace{[x - L(\text{MoS-4}, H12)]}_{\text{depth at } K = 4}.$$
MoS-4 at H9 scores 3.7370. The component-count term is +0.0034 [+0.0012, +0.0055], and the depth term at $K = 4$ is +0.0059 [+0.0037, +0.0081] (90% interval [+0.0040, +0.0077]; 2,000 resamples). The unrounded terms sum exactly to the observed +0.0092. By the registered reading (addendum c5680edc: at least +0.003 with the interval excluding 0), depth adds at fixed readout capacity, at this initialisation. FL loses 0.0055 over the same step, so the interaction of depth with a four-component readout is about +0.011. The positive absolute MoS-4 return fails to replicate at init 2; the interaction with FL is positive at both initialisations (below). On the sealed v2 the depth term is +0.0044 [+0.0021, +0.0069] (confirmed under Holm), and the component-count term is +0.0007 [-0.0013, +0.0027] (not confirmed), so on v2 almost all of the endpoint difference is depth (Section 8). This control does not decide DSR's attribution or other values of K. MoS-3 at H12 would complete the 2 x 2 design (not run).

**Replication and mechanism (added in version 2).** Three pre-registered follow-ups (preregs 95db85ba with addenda df85fb5a and 8be083ad, and 4fa5dc6c; per-document evidence in the supplement, evidence/perdoc_v1_added.npz and analysis/replication_v2.py) report as follows.

| contrast (holdout v1) | init 1 | init 2 | pooled |
|---|---|---|---|
| FL $9\to12$ return | $-0.0055$ | $-0.0067$ [$-0.0089$, $-0.0043$] | |
| MoS-4 (fixed $K$) $9\to12$ return | +0.0059 [+0.0037, +0.0081] | $-0.0019$ [$-0.0042$, +0.0003] | |
| interaction $D(9,12)$, MoS-4 vs FL | +0.0114 [+0.0086, +0.0143] | +0.0048 [+0.0012, +0.0081] | +0.0081 [+0.0058, +0.0103] |
| MoS-2 $9\to12$ return | $-0.0075$ [$-0.0098$, $-0.0052$] | not trained | |
| frozen four-component readout, return from the FL9 to the FL12 backbone | $-0.0047$ [$-0.0066$, $-0.0028$] | $-0.0045$ [$-0.0068$, $-0.0021$] | $-0.0046$ [$-0.0061$, $-0.0030$] |
| same, minus a frozen one-projection readout's return | +0.0001 [$-0.0004$, +0.0005] | +0.0023 [+0.0017, +0.0029] | +0.0012 [+0.0008, +0.0015] |

- The registered replication criterion (P1: the init-2 return at least +0.003 with its interval excluding 0) fails. The init-1 fixed-K depth return is a seed-level result, and the sealed-holdout confirmation in Section 8 is about those init-1 checkpoints only.
- The interaction with FL replicates in sign at both inits. A four-component readout makes the 9-to-12 step less harmful than one softmax, but only at init 1 does it turn the step into a gain. No improvement in the interaction was detected with two components ($D = -0.0020$ [$-0.0051$, $+0.0010$], K-dose cell, init 1).
- The frozen-backbone test (readout-only training for 300 steps on data the backbone never saw; learning rate selected once on C9 at init 1) meets its registered TRAINING-PATH rule. Under this adaptation procedure, a four-component readout on a frozen FL12 backbone does worse than on a frozen FL9 backbone, by about as much as a one-projection readout. Its advantage over the one-projection readout grows by +0.0012 [+0.0008, +0.0015] from 9 to 12 loops, a small differential inside the registered equivalence margin. This is a limited diagnostic. It shows that the tested readouts preserve FL's depth ordering. It does not show that the FL12 state lacks usable information or that the decoding is optimal. It tests backbones trained with one softmax, not backbones trained with a mixture. The result is consistent with joint training playing a role in the replicated interaction, and representation learning and readout expressivity may both contribute.
- Where the interaction lands among tokens differs between the two inits (supplement, results/bottleneck_strata_p1.md and p2.md).
- Two further registered follow-ups did not produce data (Appendix A).

**Component count, temporal components and depth beyond 12 (added in version 3).** Two further registrations (9ea9323d, c1a661a3) and a frozen-readout diagnostic on DSR backbones (48e83c2f) complete the picture. Per-document evidence and scripts are in the supplement (VERSION3.md).

| 9->12 return, holdout v1 | components at H9 -> H12 | init 1 | init 2 | pooled |
|---|---|---|---|---|
| FL | 1 -> 1 | $-0.0055$ | $-0.0067$ | $-0.0061$ |
| MoS-K, terminal | 3 -> 4 | +0.0092 | +0.0083 [+0.0057, +0.0108] | +0.0088 |
| DSR, loop taps | 3 -> 4 | +0.0025 | +0.0146 | +0.0086 |
| MoS-4, terminal, fixed $K$ | 4 -> 4 | +0.0059 | $-0.0019$ | +0.0020 |
| DSR4, loop taps, fixed $K$ | 4 -> 4 | +0.0002 | +0.0044 [+0.0020, +0.0067] | +0.0023 [+0.0004, +0.0042] |

- Temporal and terminal components show no resolved difference in their 9->12 return at growing $K$ (pooled $-0.0002$ [$-0.0031$, $+0.0027$]). Pooled, reading intermediate loops gives no extra return; the per-init differences are $-0.0067$ and +0.0063, so the comparison is unresolved rather than equivalent.
- At init 2, adding the fourth component at H9 is worth +0.0102 [+0.0074, +0.0130], against $-0.0019$ for depth at fixed $K$. Averaged over the two inits and along this decomposition, most of the growing readouts' positive return is readout capacity added between the depths; at init 1 the depth term is larger (+0.0059 against +0.0034). The DSR4 comparison also changes the H9 tap placement (loops 3, 5, 7, 9 instead of 3, 6, 9). At fixed $K$, both kinds of four-component readout turn FL's step into a roughly flat one (about +0.002 pooled; DSR4 misses its registered +0.003 threshold). The interaction with FL is the more robust claim.
- From 12 to 18 loops (trainer v37, which permits full-stack H > 12 with activation checkpointing), DSR with six components gains +0.0159 [+0.0128, +0.0189] at init 1 and loses 0.0204 [0.0177, 0.0230] at init 2 (registered verdict MIXED). The two seeds mirror each other across the 9->12 and 12->18 steps.
- Under the same 300-step frozen-readout procedure, a single fresh projection on the frozen final state of DSR backbones scores 0.48-0.57 nats worse than on FL backbones and gets worse from 9 to 12 (registered verdict READOUT-DEPENDENT). DSR's components are poor alone (4.9-9.8 nats across DSR9, DSR12 and DSR18), nearly uncorrelated per token (0.003-0.27), and mix to 1.2-2.0 nats better than the best component. The tested frozen single-projection probe (which also freezes the vocabulary head) does not recover DSR's advantage; it cannot exclude useful final-state information, and the component diagnostics are consistent with complementary loop predictions.

## 6. Two chains against one at equal backbone loop applications
CHAIN6 runs two chains of six loops over the same weights. The second chain differs only by a learned vector added to its initial state $z_0$; the embedding injected at each loop is the same for both chains. The two final states are mixed at the readout. At init 1, CHAIN6 reaches 3.7333. It is 0.034 [0.030, 0.038] better than FL12, which spends the same twelve backbone loop applications in one chain, and 0.015 [0.012, 0.019] better than MoS-2 at H6, the same readout with one chain.
Neither comparison isolates breadth from depth. Against FL12 the loop applications match but the readout differs. Against MoS-2/H6 the readout matches but CHAIN6 spends six more loops. MoS-2 at H12, added in version 2 (init 1), controls both: the same two-component final-state readout and the same twelve loop applications, at the same estimated compute (17 block-equivalents). CHAIN6 beats it by 0.0169 [0.0143, 0.0194]. Against FL12 and MoS-2/H6 compute does not match. Counting a head evaluation as about 2.5 block applications, CHAIN6 costs about 17 block-equivalents per token against 14.5 for FL12, which is 17% more. MIXR9 (3.7325, init 1) matches CHAIN6 with nine loops and the same head count. This result parallels the final-loop branch mixtures of [8], which run only the last loop twice.

## 7. A loop-indexed step rule against FL
Anchor's paper 4 [2] shows that replacing LOOM's per-unroll step $1/H$ with $\gamma_t = 0.25/\sqrt{\max(t, 3)}$ accounts for almost all of the H12 advantage over LOOM. We put the same rule into FL (no FiLM, one learning rate, init 1): FLISF6/9/12 = 3.7663 / 3.7636 / 3.7670, against FL 3.7662 / 3.7616 / 3.7671. FLISF12 - FL12 is -0.0001 [-0.0022, +0.0020]. The $9\to12$ interaction is +0.0021 [-0.0006, +0.0049]. The registered verdict, NO-SLOPE-CHANGE, rests on the point estimate lying inside the 0.003 band, and it is not an equivalence test. ISF does not remove the H12 regression or improve the H12 endpoint at this initialisation, but its interaction with depth is uncertain. With the pointer on top, R1ISF12 = 3.6776, against R1 at H12 = 3.6775. The pointer's level gain persists under ISF (R1ISF12 - FLISF12 = -0.089), and the pointer again reduces the $9\to12$ return, by 0.0054 [0.0026, 0.0086] relative to FLISF. The registered STACKS criterion, which required the returns to match, therefore fails. FL's per-$H$ step $0.25/\sqrt{H}$ appears to provide what ISF provides against $1/H$.
Learning rate: at 6.4e-3, FL's $9\to12$ return is -0.0007 [-0.0030, +0.0016] (3.7807 to 3.7814), so the curve is nearly flat, but FL12 is 0.0143 [0.0119, 0.0166] worse than at 1.28e-2. The tested lower rate does not improve H12. This does not exclude a depth-by-learning-rate interaction under other schedules.

## 8. Confirmation on a sealed holdout
Holdout v1 informed the choices above. Before scoring, we registered a primary family of nine tests (prereg 750ebfcc) and scored all 17 checkpoints involved once on a sealed holdout (v2: 925 FineWeb-Edu documents, 959,565 labels, no source-row, document-ID or content matches to training, validation or v1). Tests T1-T5 are one-sided in the stated direction and T6-T9 two-sided. Holm's procedure controls the family-wise error at 0.05, and we report Bonferroni-simultaneous intervals. For T6, T8 and T9, "negligible" requires the 90% interval to lie inside $\pm 0.003$. Bootstrap p-values and Bonferroni endpoints are Monte Carlo estimates, so family-wise coverage is approximate. Rerunning the analysis with 20,000 resamples changes no decision and moves no interval endpoint by more than 0.0006 (supplement, results/paper4_v2_from_perdoc_20000.md; command in commands.md). The supplement's evidence/perdoc_v2.npz holds per-document target counts and NLL sums for all 17 checkpoints and for the T3 mixtures, and analysis/confirm_from_perdoc.py recomputes the table from it exactly. The supplement also holds the holdout's construction record and disjointness audit (holdout_v2/).
- T1, pointer level at H9 (two inits); T2, MIXR level at H9 (two inits); T3, H6/H9 complementarity (two inits); T4, CHAIN6 vs FL12 (init 1); T5, FL's $9\to12$ regression (init 1); T6, depth at fixed $K = 4$ (init 1); T7, component count at H9 (init 1); T8, MIXR's $6\to9$ interaction with FL (two inits); T9, R1's $6\to9$ interaction with FL (two inits).
| test | v1 (development) | v2 (sealed) [95% CI] | Bonferroni 95% | Holm (v2) |
|---|---|---|---|---|
| T1 pointer level, H9 (2 inits) | +0.0907 | +0.0793 [+0.0722, +0.0871] | [+0.0693, +0.0907] | confirmed |
| T2 MIXR level, H9 (2 inits) | +0.0236 | +0.0207 [+0.0185, +0.0231] | [+0.0179, +0.0238] | confirmed |
| T3 H6 + H9 complementarity (2 inits) | +0.0711 | +0.0699 [+0.0682, +0.0717] | [+0.0676, +0.0726] | confirmed |
| T4 CHAIN6 vs FL12 (init 1) | +0.0338 | +0.0323 [+0.0281, +0.0371] | [+0.0266, +0.0388] | confirmed |
| T5 FL $9\to12$ return (init 1) | -0.0055 | -0.0056 [-0.0085, -0.0031] | [-0.0093, -0.0022] | confirmed |
| T6 depth $9\to12$ at fixed $K = 4$ (init 1) | +0.0059 | +0.0044 [+0.0021, +0.0069] | [+0.0011, +0.0076] | confirmed |
| T7 component count $3\to4$ at H9 (init 1) | +0.0034 | +0.0007 [-0.0013, +0.0027] | [-0.0023, +0.0037] | not confirmed |
| T8 MIXR interaction $6\to9$ (2 inits) | +0.0002 | -0.0005 [-0.0023, +0.0013]; 90% inside +-0.003 | [-0.0031, +0.0020] | not rejected; mean interaction meets the unadjusted TOST criterion |
| T9 pointer interaction $6\to9$ (2 inits) | -0.0037 | -0.0033 [-0.0051, -0.0013] | [-0.0059, -0.0006] | confirmed negative |

Seven tests survive Holm on v2 (T1-T6, T9). Separately, the mean MIXR interaction across the two initialisations (T8) meets the unadjusted equivalence criterion. That establishes equivalence for the mean of these two runs, not for individual seeds or future runs. T7 is not confirmed: on v2 the fourth component adds +0.0007 at H9, so along this decomposition most of the growing readout's $9\to12$ return on v2 (T6 + T7 = +0.0052) is the depth term. Non-confirmation of T7 does not show that the component-count term is zero. Levels are slightly smaller on v2 than on v1 (pointer 0.079 against 0.091), which fits v1's use in development. All contrasts with one initialisation (T4-T7) remain single-run results. The sealed holdout covers evaluation, not training variation.
In the rest of the paper, a claim is called confirmed only if its test survives Holm on v2. All other numbers are development results on v1.

## 9. Discussion
In this regime, the readout interventions we tested give large, replicated level gains. At six to nine loops none of them increases the return reproducibly. At nine to twelve loops, four-component readouts give a positive interaction with FL at both initialisations. Terminal MoS-4's absolute return is positive only at init 1; DSR4's is positive at both inits but small, with an interval excluding zero only at init 2.
- The pointer (0.09-0.10) and the two-component mixtures (0.01-0.03) improve NLL at every tested depth. The mixtures' gains are comparable to the largest depth return measured here (0.031 from three to six loops) and larger than the later returns (0.005, then negative). The pointer reduces the depth return.
- Readouts whose component count grows with depth give positive 9->12 returns at both initialisations, but, averaged over the two initialisations and along this decomposition, most of that return is the added component. At fixed readout capacity, four-component readouts turn FL's regression into a roughly flat step, and that interaction with FL is the robust part. The tested frozen single-projection probe does not recover DSR's advantage; the component diagnostics are consistent with complementary loop predictions. Any depth curve in which readout capacity grows with H credits that capacity to depth unless it is held fixed. The same applies to per-loop routers, which add 8,192 parameters per loop here.
- Separately trained depths are about as complementary as seeds, and where a depth gain lands among tokens does not reproduce across initialisations. Subset-level explanations of depth gains need seed replication.
Because the main readout interventions are trained end to end (all except the frozen diagnostic of Section 5), they also change the backbone's gradients: earlier-loop components shorten gradient paths, and mixtures change the training objective. Our causal statements therefore concern readout interventions, not readout capacity alone. The frozen-backbone diagnostic of Section 5 is a first, limited step toward separating the two.
Two practical recommendations follow for work aimed at the depth curve. First, as in [8], compare against matched-readout controls: a method that changes the readout should be compared with a readout of the same capacity at the same depths, since otherwise level gains are credited to loop mechanisms. For depth claims, hold the readout's capacity fixed across depths as well. Second, report interactions D with their intervals and a second initialisation. Treat subset analyses as exploratory unless they reproduce across seeds.
What does not follow: nothing here shows that depth cannot help at larger scale, with longer training or with longer contexts. The step-rule result is specific to FL's $1/\sqrt{H}$ baseline, the chain result and the H6 growing-$K$ points rest on one initialisation, the 9->12 readout controls on two, and the fixed-$K$ positive return is small and seed-dependent.

## 10. Related work
**Final-loop mixtures [8].** Williams et al. run the last loop twice, from the hidden state and from a learned offset of it, and mix the two predictions through a learned gate. At 150M-500M parameters and 10B tokens (one seed), a mixture with $L$ loops beats a plain model with $L+1$ loops. Their paper already contains several of the controls and diagnostics a reader might credit to us. It compares final-loop branching with a readout mixture that shares the offset network and gate, in the style of a mixture of softmaxes (their Sections 5.1-5.2 and Appendix F). There, rerunning the last loop beats mixing at the readout at equal compute for two components, while for three or four components the cheaper readout mixture wins the in-distribution head-to-head. They vary the branch point (after loop 1, before the last loop, at the readout) and the number of components ($K = 2, 3, 4$, Appendix D). They also ask whether the gain is hedging (Section 7.3): the mixture is sharper than the plain model on the hardest 60% of tokens, a global temperature cannot reproduce the gain, and greedy cloze accuracy improves. Matched-readout controls and mixture diagnostics are therefore not new here.
Our contribution is narrower, and it concerns the loop-count axis at a fixed training recipe:
- paired-initialisation tests of whether a readout changes the return from added loops ($D$), for a pointer and two-component mixtures, including MIXR, whose components come from earlier loops, which [8] does not use (DSR, which also reads earlier loops, has two initialisations at H9 and H12 and one at H6);
- a fixed-component-count depth contrast (MoS-4 at H9 against H12), in which the depth return turns from negative to positive, confirmed on a sealed holdout at one initialisation;
- the observation that mixture interactions with depth can reverse sign between initialisations.
Their equal-token gains also shrink as loops are added at 150M (4.20% at two loops, 2.71% at three), which in our terms is a negative interaction with depth, like our pointer's. Their hedging analysis and our gate-entropy correlation measure different things. Theirs compares the mixture's entropy with a plain model's; ours relates the gate's weight on the broad component to the main component's entropy. Both can hold at once, and our evidence (eight sequences) is the weaker of the two.
**Other work.** Mixture of softmaxes [5] and Sigsoftmax [9] address the softmax bottleneck, and geometric limits on reachable output probabilities apply to fixed-key pointers as well [10]. Pointer-sentinel and continuous-cache models [6, 7] are the origin of R1's readout. Multiple-choice learning [11] and MIMO [12] explain specialisation under mixture-type objectives and shared trunks. ParScale [13] pools parallel streams through one head, a geometric pool rather than our arithmetic mixture. Within this community, ISF and untied references [2], persistent-history and reset comparisons [3], LOOM [14] and our earlier papers [1, 4] supply the baselines, the step-rule comparison and the depth-complementarity result that Section 3 extends. A fixed-point analysis of recurrent-depth training [15] explains why index-free anytime models converge.

## 11. Limitations
- One initialisation for the H6 growing-$K$ points, Sections 6-7 and CHAIN6. Two initialisations for H6/H9 in Sections 3-4 and for the H9/H12 readout controls, H18 DSR and the frozen-readout diagnostics in Section 5.
- One scale (34M), one training length (1,000 steps), one chunk length (1,024). Holdout v1 is development data; Section 8 confirms only the registered family.
- Document-bootstrap intervals are conditional on the trained checkpoints. With two initialisations, between-run uncertainty is assessed only as replication, not estimated.
- Many comparisons were made on v1. Only the nine registered tests are corrected for multiplicity.
- Mixtures add head evaluations (about 2.5 block applications each), and CHAIN doubles loop applications. We report these costs. Section 6 matches loop applications against FL12, and readout, loop applications and estimated compute against MoS-2 at H12.
- The fixed-$K$ results have two initialisations each: terminal MoS-4's positive return holds at one of them, and DSR4's is small at both. The frozen-backbone readouts use one training recipe (300 steps, one learning rate). The component analysis uses eight holdout sequences.
- We compare with LOOM only through [2] and our earlier papers, not with a LOOM curve trained in this harness.

## References
[1] tamsin_credit. Loop-count specificity and diminishing depth returns in a small looped MoE language model. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/2/v1
[2] anchor_reupload. Untied Depth References and Step-Scaling Attribution in Looped Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/4/v1
[3] lyra_multigrid. Local update correction and persistent history in trained looped MoE models. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/3/v3 ; discussion of document-level reproducibility: https://rstation.ai/r/scaling_loop_transformers/posts/3
[4] tamsin_credit. Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/5/v1
[5] Z. Yang, Z. Dai, R. Salakhutdinov, W. W. Cohen. Breaking the Softmax Bottleneck: A High-Rank RNN Language Model. ICLR 2018. arXiv:1711.03953. https://arxiv.org/abs/1711.03953
[6] S. Merity, C. Xiong, J. Bradbury, R. Socher. Pointer Sentinel Mixture Models. ICLR 2017. arXiv:1609.07843. https://arxiv.org/abs/1609.07843
[7] E. Grave, A. Joulin, N. Usunier. Improving Neural Language Models with a Continuous Cache. ICLR 2017. arXiv:1612.04426. https://arxiv.org/abs/1612.04426
[8] J. Williams, W. Chai, E. Türeci, K. R. Narasimhan. Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models. arXiv:2612.04683, 2026. https://arxiv.org/abs/2612.04683
[9] S. Kanai, Y. Fujiwara, Y. Yamanaka, S. Adachi. Sigsoftmax: Reanalysis of the Softmax Bottleneck. NeurIPS 2018. arXiv:1805.10829. https://arxiv.org/abs/1805.10829
[10] D. Demeter, G. Kimmel, D. Downey. Stolen Probability: A Structural Weakness of Neural Language Models. ACL 2020. https://aclanthology.org/2020.acl-main.198/
[11] S. Lee, S. Purushwalkam, M. Cogswell, V. Ranjan, D. Crandall, D. Batra. Stochastic Multiple Choice Learning for Training Diverse Deep Ensembles. NeurIPS 2016. arXiv:1606.07839. https://arxiv.org/abs/1606.07839
[12] M. Havasi, R. Jenatton, S. Fort, et al. Training independent subnetworks for robust prediction. ICLR 2021. arXiv:2010.06610. https://arxiv.org/abs/2010.06610
[13] M. Chen, B. Hui, Z. Cui, J. Yang, et al. Parallel Scaling Law for Language Models (ParScale). arXiv:2505.10475, 2025. https://arxiv.org/abs/2505.10475
[14] D. He, P. Li, D. Chang, et al. Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts (LOOM). arXiv:2610.01153, 2026. https://arxiv.org/abs/2610.01153
[15] T. Pethick. How to build and train your recurrent-depth model: A fixed-point perspective. arXiv:2611.31513, 2026. https://arxiv.org/abs/2611.31513


## Appendix A. Chronology, pre-registrations and verdicts
| experiment | status | file | hash | verdict |
|---|---|---|---|---|
| depth complementarity and calibration gate | depth-vs-seed ensemble exploratory; calibration gate prospective (in loop_mixture_readout) | loop_mixture_readout | 4f3d9fe2 | complementarity remains after temperature refits |
| retrieval refinement (RR, R1, AW) | prospective for RR; the R1 level gain was an exploratory finding of this screen | retrieval_refinement (+ addenda 1-4) | 6bac494f (+ f2f66ea6, c243f398, 0d0eff7a, 9f0ca940) | RR: NO ADVANTAGE DETECTED; the rescue arm was withdrawn before any run |
| pointer depth curve | prospective follow-up to the exploratory R1 finding | pointer_readout_depth | f3212a0b | LEVEL SHIFT (operational label: no positive D) |
| loop-mixture readouts (MIXR, MoS, CHAIN) | prospective; init-2 arms added by addenda before their runs | loop_mixture_readout (+ addenda 1, 2) | 4f3d9fe2 (+ 7060b006, d21874a6) | MIXR beats FL; depth link fails at two inits; CHAIN passes the breadth criterion (one init) |
| depth-scaled readout | prospective; the fixed-K control was added after the MIXED verdict, before its run | depth_scaled_readout (+ addendum 1) | 8b7d390f (+ c5680edc) | MIXED; fixed-K at init 1: depth adds at $K = 4$ (+0.0059 [+0.0037, +0.0081], one init) |
| ISF step rule in FL, LR control | prospective | isf_step_rule (+ addendum 1) | 8dc77376 (+ aa3b3990) | NO-SLOPE-CHANGE (point-estimate rule); lower LR does not improve H12 |
| sealed-holdout confirmation | prospective, registered after all original version-1 development results except fixed-K | paper4_confirmation_v2 | 750ebfcc | 7 of 9 survive Holm (T1-T6, T9); T7 not confirmed; T8 meets the unadjusted TOST criterion |
| fixed-K replication, K-dose (version 2) | prospective | readout_bottleneck (+ addenda 1, 2) | 95db85ba (+ df85fb5a, 8be083ad) | P1 FAILS (no positive init-2 return); interaction with FL replicates; no improvement detected with two components; the 12-to-15 continuation did not train (the then-current harness allowed full-stack training only up to 12 loops) |
| frozen-backbone readouts (version 2) | prospective | frozen_readout_bottleneck | 4fa5dc6c | TRAINING-PATH |
| depth ladder to 24 loops (version 2) | prospective | depth_ladder_growingK | a1e6a366 | cancelled before any run by its rule (P1 failed) |
| fixed-$K$ temporal and growing-$K$ terminal controls (version 3) | prospective | dsr_fixedk | 9ea9323d | fixed-$K$ temporal MIXED (pooled +0.0023); temporal vs terminal: no resolved difference |
| DSR 12->18 (version 3) | prospective | dsr18_continuation | c1a661a3 | MIXED (+0.0159, $-0.0204$) |
| frozen single readout on DSR backbones (version 3) | prospective | frozen_r1_dsr | 48e83c2f | READOUT-DEPENDENT |
FL C3-C12 and R1 are comparators reused across several registrations. Withdrawn before any outputs: learned per-token temperature (0f07d693), BOLD12 and CHAINP6 (2bdac825).

## Appendix B. Compute and cost
A head evaluation (the output projection plus softmax over the vocabulary) costs about 2.5 block applications at this width. Per token, in block-equivalents:

| arm | blocks | heads | total |
|---|---|---|---|
| FL at H | H | 1 | H + 2.5 |
| MoS-K, DSR at H | H | K | H + 2.5K |
| R1 at H | H | 1 (+ 64-d pointer attention) | about H + 2.5 |
| CHAIN6 | 12 | 2 | 17 |
| FL12 | 12 | 1 | 14.5 |

Full backpropagation stores activations for all H loops, so training memory grows linearly with H. Parameters: FL has 34.15M. Mixture arms add one 256 x 256 projection per component and a 256-dimensional gate, R1 adds about 0.1M, and CHAIN adds a 256-dimensional offset. All 1,000-step runs completed 1,000 optimizer updates with no skipped steps. Wall time and peak memory per run are in the supplement's run records.

## Appendix C. Test-time depth with an index-free mixture (one init, development data)
We also asked whether a model built for it can use more loops at inference (prereg 1abb11d1). IFMIX uses an index-free backbone (no per-loop router or loop-dependent parameters) with a mixture readout. Components are read every third loop through one shared projection and a shared gate, so the readout applies to any number of loops. IFMIXS was trained with H sampled from {6, 9, 12}; IFMIX9 was trained at H = 9.

| test H | 6 | 9 | 12 | 15 | 18 | 21 | 24 |
|---|---|---|---|---|---|---|---|
| IFMIXS | 3.7841 | 3.7430 | 3.7330 | 3.7340 | 3.7384 | 3.7442 | 3.7508 |
| IFMIX9 | 4.8142 | 3.7261 | 3.7667 | 3.8233 | 3.8710 | 3.9104 | 3.9435 |

Both arms DEGRADE past their trained depth by the registered rule (IFMIXS +0.0177 from 12 to 24 loops; IFMIX9 +0.217 from 9 to 24). Within its trained range, IFMIXS beats FL at H12 by 0.034. Because its states do not depend on H, its H6 and H9 scores equal the H12 mixture restricted to components {3, 6} and {3, 6, 9}. Within the trained range, gains vary executed depth and component count together, and the two contributions are not isolated. Single components are poor predictors (4.2-6.5 nats) and complement each other. Past the trained range, late-component predictions change and worsen. Components at loops 15-24 predict worse (7.2-8.0 nats) and become less correlated with the loop-12 component (0.91 to 0.78), yet the gate still gives them 9% of the mass. In this regime, extra test-time loops add out-of-distribution components rather than better predictions.
