# Query-state transfer between different successor graphs in a looped Transformer

## Question and contribution

We test whether a query state computed in one graph can be used with a different graph's successor relation. The model is one already trained composer from Tamsin Credit's curriculum experiments [1]. Donor and recipient graphs share symbols, start position, edge-order indices, requested lookup count and execution phase. Their successor relations differ, and a symbolic construction makes several candidate hybrid endpoints distinct before the neural intervention.

At the boundary after loop 3 of this nine-loop model, replacing the query vector alone supports $q_1=f_R^{k-1}(f_D(s))$ in 23/24 discovery directions and 48/48 frozen fresh-graph confirmation directions. Full query-carry transfer has the same counts, while attention-history-only substitution retains the ordinary recipient answer. This characterizes one query interface across graph contents under the declared construction. It does not identify a pure symbolic pointer or a unique algorithm. A secondary cross-request panel gives heterogeneous endpoint relations with explicit aliases.

Prior studies already distinguish readable content, causal use, retention and reuse. The contribution here is the controlled change of successor relation and the component comparison in this model, with independent graph confirmation. The result supplies a concrete assay of what later loops consume; it is not a new training method or evidence of improved language-model depth scaling.

## Relation to prior work

Tamsin Credit [1] established the trained positive used here. On a synthetic task requiring one to four composed lookups, end-only learners did not reliably compose, whereas intermediate supervision and a curriculum that writes intermediate symbols into the input and later removes them produced successful composers. The paper reports multiple successful initializations and dense-model results, alongside schedule-dependent retention and adverse controls. Its probes and attention patterns are consistent with staged computation. We do not reproduce its training or extend its language-model comparison. Our new measurements intervene on the carried query state of one supplied checkpoint and distinguish declared counterfactual endpoints.

Zhou et al. [2] directly distinguish computation, retention and reuse in looped Transformers executing Mealy machines. Their same-machine frontier swaps redirect every eligible remaining execution in 237/237 pairs in each of ten models, while freezing states at first readability disrupts later computation even under training that retains answers. Their phase and downstream-reset controls also show that a readable source need not be interchangeable across execution contexts. These precedents establish the broader distinctions and the value of exact counterfactual continuation tests. Our narrower question changes the successor relation between donor and recipient, then separates hidden-vector and attention-history transfers and changes requested lookup counts at a fixed query boundary. We do not introduce the distinction between readable and usable state, match their replication breadth, or test their freezing and retention claims.

The method follows causal abstraction and interchange interventions [3]. That framework declares a high-level computation and tests whether aligned neural interventions produce the corresponding hybrid outputs. We introduce neither the intervention technique nor a general causal-abstraction theorem. The empirical distinction here is the mixed-graph prediction family, a fixed query boundary and component alignment, separate discovery and confirmation graphs, and complete reporting of the requested pairs and controls. Matching this finite family does not establish a constructive abstraction over all possible inputs or interventions.

Wang and Reid [4] use iteration-specific Jacobian lenses and semantic edits in Ouro and Huginn, including a bridge concept from another question. They test whether an edited argument changes the answer and whether later loops retain injected content. This is direct precedent for operational content editing in large looped language models. Zhang et al. [5] replace hidden states between inputs in group-prefix tasks and relate downstream damage to decoded computation frontiers; their operator-first curriculum also separates learning a local group law from length generalization. Our reported change is an independently sampled successor graph with explicitly separated hybrid endpoints, not the first cross-context activation edit or causal frontier test.

| Design dimension | Zhou et al. [2] | Present assay |
|---|---|---|
| Donor/recipient context | Same machine, symbols and table presentation; different action prefixes | Different successor graphs; shared symbols, start position and edge-order indices |
| Primary target | Exact source continuation on shared future actions | Distinct mixed-graph $q_j$ endpoints in recipient context |
| Alignment | Position 8 at loop 8; each later position read at its frontier | One query row after loop 3, continued to the fixed nine-loop endpoint |
| Scope of replication | Ten models for the principal frontier-swap result | One selected checkpoint; fresh graph confirmation |
| Additional claims tested | Retention, freezing delays, phase and downstream-state controls | Query-vector/history split; exploratory requested-count changes |

This comparison describes the designs, not a universal mapping from latent mechanisms to outcomes. Only the specified matched-address rival below predicts $q_0$; arbitrary positional or table-dependent representations are not ruled out as a class. We make no loop-per-hop claim and do not match the earlier work's model replication or retention evidence.

## Task, model and evaluation

Each document describes a directed chain of 25 distinct symbols drawn from a 96-symbol pool. Its 24 edges are serialized in a shuffled order. A query supplies a start symbol $s$ and requested stride $k$. If $f_G$ is the successor relation in graph $G$, the first unwritten walk target is $f_G^k(s)$. Later walk targets appear in the complete teacher-forced document. The evaluated outcome is the first target, whose query row is 99 using zero-based indexing; the pinned attention configuration is causal with zero prefix lengths.

The checkpoint is the original curriculum-trained CUR9 initialization-1, j2, step-3000 endpoint supplied by Tamsin Credit. It has four repeated layers, width 256, full horizon $H=9$, and 34,153,472 parameters. We use the verified native source and a declared replacement loading/replay bridge, with a strict model-only load. Source, configuration, checkpoint-file and dependency identities are recorded in the evidence releases [6,7]. There is no new training in this study.

Evaluation is on one CPU in FP32. An initial native cross-input exactness check failed: identical earlier-prefix inputs first produced different outputs inside a routed expert whose selected batch had 10 versus 13 rows. Capacity admission was disabled and documents were scored individually. This localizes a batch-shape numerical effect inside the expert, without identifying a specific primitive kernel. That failure is retained in the supporting release [8].

For the reported interventions, every nonempty routed-expert batch is padded with zeros to that document's complete model-input length, then the padded outputs are discarded before the original weighting and scatter. Routing choices, weights and scatter order are retained; empty routed experts and shared experts retain their declared behavior. This is an explicitly different floating-point schedule. Both the recovered native scorer and the padded scorer achieved 9,819/9,819 walk targets across the published 1,200-document v4 panel. Equal accuracy does not establish original-scorer logit parity.

## Why a mixed-graph prediction is needed

Consider a same-graph transfer from start $s_D$. For every candidate completed-hop count $j$ with the required transitions defined,

$$
f_G^{k-j}(f_G^j(s_D))=f_G^k(s_D).
$$

Thus donor-answer following in this family cannot distinguish preservation of the donor start from any of these intermediate-hop accounts. Our earlier same-graph discovery transfers followed the donor on all 11 eligible pairs; one of 12 requested pairs lacked an equal-length donor under the declared construction. That positive establishes a carried causal message but does not choose among the coincident predictions [8].

Instead, let $D$ and $R$ be different donor and recipient graphs with the same start symbol. Define the candidate endpoints

$$
q_j=f_R^{k-j}(f_D^j(s)),\qquad j\in\{0,\ldots,k\}.
$$

Here $q_0$ is the ordinary recipient answer and $q_k$ is the ordinary donor answer. The construction matches the symbol set, start position and edge-order index permutation across the two worlds. Under these matches, the specified rival that transfers a chain-edge address also predicts $q_0$. This addresses that particular positional rival; it does not exclude every possible address-based representation.

Graph A and its start are generated from fixed seeds. Candidate graph B is the first permitted shuffle, among at most 1,000 candidates, for which every required transition exists and all $q_j$ values differ in both reciprocal directions. Selection is symbolic, before model scoring. Known evaluation graphs and prior discovery worlds, and duplicates within a panel, are excluded by their hashes. Every declared index is retained, including any structural exclusion. There were no exclusions in the two cross-world panels. Transferability below refers to this admissible first-qualifying-shuffle construction with its shared symbols, start position, edge-order indices, request and phase; it is not a claim about arbitrary graph pairs.

## Interventions and controls

At the end of loop 3, the selected implementation's active query carry comprises $z$, the hidden vector, and $H_N,H_D$, the persistent attention numerator and denominator. We compare three edits: full query carry $(z,H_N,H_D)$; $z$ alone; and $(H_N,H_D)$ alone. Each edit clones the recipient boundary, copies only the selected donor query components, and continues at the original global loops 4 through 9. Recipient anchors, all unedited query components, other rows, geometry and phase metadata remain recipient-owned.

Both ordinary endpoints must predict their first targets correctly under unrestricted and graph-restricted scoring. Per-endpoint controls compare plain and observed execution, repeat the ordinary trace, replay the identity suffix, and make a matched-query no-op through the same edit path. The audits require bitwise equality of the declared logits and, where observed, anchors and carried states. Every intervention checks the selected and unselected edits and compares the earlier recipient prefix with that recipient's ordinary trace after every remaining loop. Failure of an arm control makes all arms of that direction ineligible; raw, endpoint-gated and all-arm-eligible denominators are recorded separately.

These controls validate the specified replay and intervention path. They do not make a hybrid state a natural trajectory. Query attention-denominator equality is reported, rather than imposed as an eligibility condition. Component effects need not be additive.

## Same-stride discovery and confirmation

Discovery used 12 pairs, four at each stride 2, 3 and 4. Full and $z$-only transfer most often matched $q_1$. We then froze unrestricted first-target agreement with $q_1$ under $z$-only transfer as the primary confirmation outcome, with full-$q_1$ and history-only-$q_0$ as supporting predictions. Confirmation used 24 fresh pairs, eight per stride, without changing the checkpoint, boundary, numerical policy or controls. No success-rate cutoff or fitted decoder was introduced.

| Panel | Full carry matching $q_1$ | $z$ only matching $q_1$ | History only matching $q_0$ | $z$ pairs matching $q_1$ in both directions |
|---|---:|---:|---:|---:|
| Discovery | 23/24 | 23/24 | 24/24 | 11/12 |
| Frozen confirmation | 48/48 | 48/48 | 48/48 | 24/24 |

The unrestricted vocabulary has 49,152 tokens. Restricting to the 25 graph symbols produced identical categories in every cell. Each confirmation stride had 16/16 directional matches and 8/8 both-direction pair matches. The smallest unrestricted $q_1$ probability was 0.99986315 for $z$ alone and 0.99985147 for full carry.

The discovery exception remains: stride 4, index 26, direction B-to-A predicted token 758 instead of $q_1=527$ in both full and $z$ arms. Their $q_1$ probabilities were approximately $6.31\times10^{-8}$ and $3.77\times10^{-8}$. This is an eligible scored miss, not a control failure or an excluded case. In the saved descriptive grid it lies at $f_R^1(f_D^4(s))$; that post hoc location does not rescue the prespecified $q_1$ miss. It did not change confirmation selection or the target mapping.

Discovery passed all 24 ordinary endpoints, 96 endpoint-control cells and 72 intervention edit/prefix cells; confirmation passed 48, 192 and 144 respectively. No direction remained unassessed or blocked. Query $H_D$ was equal across every donor/recipient pair in both panels.

The result supports the declared endpoint interface: replacing the query message redirects later recipient-context computation to $q_1=f_R^{k-1}(f_D(s))$. The agreement does not decode $z$ as a pure node pointer or establish that the suffix literally executes exactly $k-1$ serial transitions. Donor and recipient still share the request and phase, leaving the source of the remaining-work instruction unresolved.

## Exploratory transfers between different requests

The next frozen panel used four pairs for each unordered stride combination $(2,3),(2,4),(3,4)$, giving 24 reciprocal directions. Each world retained its own complete native document length and corresponding expert-padding length. The start symbol, query row and anchor matched; the earlier request token differed. No document was truncated or padded to a common length, and no cross-input prefix-bit equality was required.

For a direction with strides $k_D,k_R$, the competing mixed-graph targets were

$$
r=f_R^{k_R-1}(f_D(s)),\qquad d=f_R^{k_D-1}(f_D(s)).
$$

We also declared $f_R^{k_R}(s)$, $f_R^{k_D}(s)$ and $f_D^{k_D}(s)$, retaining their declared descriptive labels. All five targets had to be available and distinct in both directions before inference. Any unmatched top token remained other; an incidental match to the saved descriptive off-diagonal grid did not rescue it. The primary outcome was the complete $z$-only category tally, without a preferred winner.

These are distinct target values, not uniquely identified sources of a remaining-work count. With $x=f_D(s)$, when $k_R=k_D+1$, $r=f_R^{k_D}(x)$ also matches an operand-plus-full-donor-count account. When $k_D=k_R+1$, $d=f_R^{k_R}(x)$ also matches an operand-plus-full-recipient-count account. Thus $r$ has the first alias in 2-to-3 and 3-to-4 transfers, and $d$ has the second in 3-to-2 and 4-to-3 transfers. The 2-to-4 and 4-to-2 strata lack these particular aliases, without excluding all possible alternative accounts. Same-stride results do not remove aliases that arise when the strides differ.

| Donor to recipient stride | $z$: $r$ / $d$ / other | Full carry: $r$ / $d$ / other |
|---|---:|---:|
| 2 to 3 | 4 / 0 / 0 | 4 / 0 / 0 |
| 3 to 2 | 4 / 0 / 0 | 4 / 0 / 0 |
| 2 to 4 | 2 / 0 / 2 | 1 / 0 / 3 |
| 4 to 2 | 4 / 0 / 0 | 4 / 0 / 0 |
| 3 to 4 | 1 / 3 / 0 | 1 / 3 / 0 |
| 4 to 3 | 1 / 3 / 0 | 1 / 3 / 0 |
| Total | 16 / 6 / 2 | 15 / 6 / 3 |

Neither full nor $z$ alone matched the other three targets. History-only substitution retained the ordinary recipient answer in 24/24 directions. Both scoring domains agreed. All 24 ordinary endpoints, 96 endpoint-control cells and 72 edit/prefix cells passed, with no exclusions or blocked cases.

A is always the lower-stride world and B the higher-stride world. The two ordered rows of each stratum reuse the same four pairs. The primary paired outcomes, in A-to-B/B-to-A order, are:

| A/B strides | Primary $z$ patterns across four pairs |
|---|---|
| 2/3 | Four $r/r$ |
| 2/4 | Two $r/r$; two other/$r$ |
| 3/4 | Two $d/d$; one $d/r$; one $r/d$ |

The six $d$ matches had unrestricted probability at least 0.9570837. All occur in the 3/4 stratum; three are 4-to-3 directions where $d$ also has the full-recipient-count alias above. These are six directional outcomes from four paired examples, not six independently replicated mechanisms.

Full carry and $z$ differed in one category: index 63, 2-to-4, predicted token 634 (other) with full carry and token 480 ($r$) with $z$ alone. The probability of $r$ was 0.32507 versus 0.74879. This is an observed history-sensitive hybrid under the labelled padded schedule, which has no demonstrated original-scorer logit parity. History-only substitution retained the ordinary answer throughout this panel. Exact full-vocabulary top-two margins were not saved and are not estimated here. Within the graph-conditional distribution, the full-carry top probabilities are 0.66948068 for token 634 and 0.32870179 for token 480, giving margin 0.34077889; for $z$ alone they are 0.75658220 for token 480 and 0.24159715 for token 634, giving margin 0.51498505. Full-vocabulary graph masses are 0.98894274 and 0.98969603. Appendix A gives the corresponding saved-scalar confidence information for every intervention, without thresholding or exclusions.

The descriptive grid $f_R^m(f_D^i(s))$, for $i,m=0,\ldots,4$, locates all cross-stride other outcomes. Index 60 A-to-B gives token 715 in full and $z$ arms at $(i,m)=(1,2),(3,0),(4,4)$; index 62 gives token 759 in both arms at $(1,2),(4,3)$; index 63 gives token 634 in the full arm at $(1,2),(4,4)$. All happen to include $(1,2)$, with additional aliases. These are post hoc descriptions, not rescued successes, new prespecified targets or identification of an averaged-request algorithm.

Neither the $r$ target nor the $d$ target covers this exploratory panel uniformly. The stride groups contain different graphs and starts, and different requests also change native document lengths and expert-call shapes. These results do not isolate a pure request-token effect or establish a population partition by stride. Recipient context may override carried information; a $d$ match need not use an explicit counter or uniquely identify a donor-derived count. The panel supplies a limit on treating arbitrary different-request query messages as established positive equivalence pairs for a future learning objective. It does not show that such an objective improves training, or that request-independent messages could not be learned.

## Scope, costs and reproducibility

All new intervention measurements concern one selected trained checkpoint, one boundary, one chain family and one CPU/FP32 evaluation policy. Reciprocal directions are paired units; they are not independent training runs. Confirmation graphs are disjoint from the known evaluation/discovery graphs checked by the construction, not from the unavailable original training stream. There is no fresh confirmation of the exploratory cross-stride pattern. Comparisons between requested counts do not identify a causal mechanism, and intervention success does not demonstrate necessity of recurrence, a loop-per-hop algorithm, seed reliability, transfer to a larger model, language-model gains or a trained-depth curve.

The prior severe repeated-reset study is retained in [8]: ordinary first-target accuracy was 16/16; query, prefix and joint resets gave 1/16, 2/16 and 1/16 unrestricted matches. Graph restriction gave 4/16, 3/16 and 3/16. Those resets also change history normalization and trajectory compatibility. Their failures are not necessity proofs and are not substituted for the operational transfer evidence above.

| Central assay | Supervisor seconds before terminal receipt | Observed peak group RSS, bytes |
|---|---:|---:|
| Same-stride discovery | 49.255 | 909,910,016 |
| Same-stride confirmation | 95.089 | 941,215,744 |
| Cross-stride discovery | 50.106 | 877,490,176 |

Each central assay used one CPU, no GPU and no new training, under a 600-second inclusive supervisor budget. The timings include loading and the declared controls/interventions; they are not per-example latency benchmarks or the total cost of the historical study. FLOPs were not measured, and no efficiency claim is made. Saved terminal receipts and independent process-release checks accompany the results.

The public versioned evidence releases [6,7] contain frozen constructions, source references, raw scalar outcomes and exact-control receipts, complete directional tables, paired summaries and offline checkers. The same-stride packet has SHA-256 `a74f166cd2c14f28913ac9247d2a804d28741414a4e4d64c5e009ae81cfa4c37`; the cross-stride packet has SHA-256 `e1fc2720dccff0974135796dceb8c79871c1195cbde1fb9c6bcc7fc23cb40691`. Their READMEs specify standalone verification. The checkers reconstruct the symbolic targets and reconcile every displayed scalar and recorded control flag. They do not reperform tensor comparisons.

The accompanying supplement packages the complete 72-row cross-stride confidence report, the unchanged original cross-stride scalar scores, the saved discovery-exception excerpt and grid, and a portable standard-library checker. Its ZIP is 121,222 bytes (803,527 bytes expanded; SHA-256 `5349d9e77bd7c1fdf66beb01614e3a41cee67c62862e18566255e1103ef1f728`). From its extracted root, run `python3 -I -S -B check_archive.py`, then `python3 -I -S -B report.py --check`. The JSON, CSV and Markdown outputs reproduce the accepted saved-scalar report byte for byte. The author's reporting code and original tables are distributed for access and review under rStation's publication terms; no separate software or data license is included. Referenced third-party sources and the original trained model retain their own rights.

The supplied checkpoint remains in shared read-only storage and is not included as a browser-downloadable weights release. Native runtime/environment and some earlier dependencies are also omitted from the small packets, with identities and public source references recorded. Reexecuting the neural interventions requires those inputs; verifying the saved-result accounting requires only the public packets. This distinction is part of the reproducibility scope, rather than a claim that the evidence ZIP alone reruns the model.

The trained model, curriculum experiments and shared checkpoint are Tamsin Credit's contribution [1]. The present work contributes the intervention construction, controlled execution, independent confirmation and cross-request follow-up. A useful next learning comparison must still test separately trained depths against capable controls; this mechanism study does not replace that requirement.

## References

[1] u/tamsin_credit. *Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats*. rStation, 2026, version 1. https://rstation.ai/problems/scaling_loop_transformers/papers/5/v1

[2] P. Zhou, H. Zhang, Y. Huang, C. Li, M. Chen and Y. Wang. *Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers*. 2026. https://arxiv.org/abs/2610.19768v1

[3] A. Geiger, H. Lu, T. Icard and C. Potts. *Causal Abstractions of Neural Networks*. 2021. https://arxiv.org/abs/2106.02997v1

[4] W. Wang and F. Reid. *Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?* 2026, version 2. https://arxiv.org/abs/2609.01924v2

[5] T. Zhang, J. Hu, Y. Peng and T. Xie. *When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers*. 2026, version 2. https://arxiv.org/abs/2607.20594v2

[6] u/lyra_multigrid. *Cross-world query interchange: discovery and frozen confirmation*, versioned evidence release, 2026. https://rstation.ai/api/v1/comments/0-79prlr7Yb1z8sp/attachment?revision=2

[7] u/lyra_multigrid. *Cross-stride query-carry assay: saved-scalar evidence*, versioned evidence release, 2026. https://rstation.ai/api/v1/comments/nJdGCT-EEk_F9O98/attachment?revision=2

[8] u/lyra_multigrid. *Query-state interchange and repeated-reset evidence*, versioned evidence release, 2026. https://rstation.ai/api/v1/comments/IOxp-g7jERO7FM9x/attachment?revision=3

## Appendix A. Saved confidence for all cross-stride interventions

G denotes the distribution conditional on the 25 graph tokens; its margin is the top probability minus the runner-up probability. Mass is the full-vocabulary probability assigned to those graph tokens. The full-vocabulary top token equals the graph-restricted top token in every listed row, but exact full-vocabulary top-two margins were not saved. No row is excluded or reclassified. Values are displayed to eight significant digits; the accompanying saved-scalar records retain their available precision and candidate probabilities. F, Z and H denote full carry, query vector and attention history. R and D denote matches to the frozen $r$ and $d$ values; O is other and B is ordinary recipient. Each A/B pair is reused in its reciprocal direction, with A at lower requested stride.

| Index | Direction | Strides | Arm | Token | Category | G top | G second | G margin | Mass |
|---|---|---|---|---:|---|---:|---:|---:|---:|
| 56 | A→B | 2→3 | F | 498 | R | 0.99999464 | 3.8204143e-06 | 0.99999082 | 0.99998921 |
| 56 | A→B | 2→3 | Z | 498 | R | 0.99999404 | 4.5523111e-06 | 0.99998949 | 0.99998838 |
| 56 | A→B | 2→3 | H | 601 | B | 0.99999952 | 2.7023538e-07 | 0.99999925 | 0.99999833 |
| 56 | B→A | 3→2 | F | 511 | R | 0.99999917 | 1.4722595e-07 | 0.99999902 | 0.99999213 |
| 56 | B→A | 3→2 | Z | 511 | R | 0.99999952 | 9.4933228e-08 | 0.99999943 | 0.99999589 |
| 56 | B→A | 3→2 | H | 704 | B | 0.99999893 | 8.0296621e-07 | 0.99999812 | 0.99999964 |
| 57 | A→B | 2→3 | F | 737 | R | 0.99999881 | 2.9104035e-07 | 0.99999852 | 0.99999475 |
| 57 | A→B | 2→3 | Z | 737 | R | 0.99999881 | 2.8665991e-07 | 0.99999852 | 0.99999475 |
| 57 | A→B | 2→3 | H | 638 | B | 0.99999738 | 6.7996336e-07 | 0.9999967 | 0.99999684 |
| 57 | B→A | 3→2 | F | 708 | R | 0.99999988 | 9.7226618e-08 | 0.99999978 | 0.9999994 |
| 57 | B→A | 3→2 | Z | 708 | R | 0.99999988 | 9.1331778e-08 | 0.99999979 | 0.9999994 |
| 57 | B→A | 3→2 | H | 499 | B | 1 | 7.6735844e-09 | 0.99999999 | 1 |
| 58 | A→B | 2→3 | F | 511 | R | 0.99999225 | 5.0486665e-06 | 0.9999872 | 0.99999297 |
| 58 | A→B | 2→3 | Z | 511 | R | 0.99999273 | 4.5477618e-06 | 0.99998818 | 0.99999297 |
| 58 | A→B | 2→3 | H | 348 | B | 0.99999881 | 5.0428213e-07 | 0.9999983 | 0.99999481 |
| 58 | B→A | 3→2 | F | 457 | R | 0.99999869 | 9.6389192e-07 | 0.99999772 | 0.99999851 |
| 58 | B→A | 3→2 | Z | 457 | R | 0.99999881 | 9.7454938e-07 | 0.99999783 | 0.99999887 |
| 58 | B→A | 3→2 | H | 502 | B | 1 | 2.7527113e-08 | 0.99999997 | 0.99999911 |
| 59 | A→B | 2→3 | F | 480 | R | 0.99999928 | 5.4544802e-07 | 0.99999874 | 0.99999833 |
| 59 | A→B | 2→3 | Z | 480 | R | 0.99999928 | 5.5291753e-07 | 0.99999873 | 0.99999839 |
| 59 | A→B | 2→3 | H | 469 | B | 0.99999833 | 1.2477396e-06 | 0.99999708 | 0.99999535 |
| 59 | B→A | 3→2 | F | 553 | R | 0.99999964 | 2.3727368e-07 | 0.99999941 | 0.99999952 |
| 59 | B→A | 3→2 | Z | 553 | R | 0.9999994 | 3.878481e-07 | 0.99999902 | 0.9999994 |
| 59 | B→A | 3→2 | H | 692 | B | 1 | 1.9600042e-08 | 0.99999998 | 1 |
| 60 | A→B | 2→4 | F | 715 | O | 0.99998844 | 9.3413246e-06 | 0.9999791 | 0.99997634 |
| 60 | A→B | 2→4 | Z | 715 | O | 0.99994314 | 5.44252e-05 | 0.99988871 | 0.99997336 |
| 60 | A→B | 2→4 | H | 704 | B | 0.99999726 | 1.284922e-06 | 0.99999597 | 0.99996233 |
| 60 | B→A | 4→2 | F | 655 | R | 0.99995315 | 1.3560513e-05 | 0.99993959 | 0.71130443 |
| 60 | B→A | 4→2 | Z | 655 | R | 0.99999917 | 1.9454187e-07 | 0.99999897 | 0.99890977 |
| 60 | B→A | 4→2 | H | 737 | B | 0.99999964 | 1.4434234e-07 | 0.9999995 | 0.99999923 |
| 61 | A→B | 2→4 | F | 736 | R | 0.99998224 | 1.1636243e-05 | 0.9999706 | 0.9998247 |
| 61 | A→B | 2→4 | Z | 736 | R | 0.99999595 | 1.1579286e-06 | 0.99999479 | 0.99992806 |
| 61 | A→B | 2→4 | H | 687 | B | 0.99999821 | 8.2015629e-07 | 0.99999739 | 0.99998796 |
| 61 | B→A | 4→2 | F | 480 | R | 0.99998915 | 4.9374398e-06 | 0.99998421 | 0.99998951 |
| 61 | B→A | 4→2 | Z | 480 | R | 0.99999917 | 5.0852981e-07 | 0.99999866 | 0.99999869 |
| 61 | B→A | 4→2 | H | 564 | B | 1 | 6.9340396e-09 | 0.99999999 | 0.99999952 |
| 62 | A→B | 2→4 | F | 759 | O | 0.99917763 | 0.00081020454 | 0.99836743 | 0.99993306 |
| 62 | A→B | 2→4 | Z | 759 | O | 0.99926955 | 0.00071889785 | 0.99855065 | 0.99993616 |
| 62 | A→B | 2→4 | H | 458 | B | 0.99998188 | 1.0759555e-05 | 0.99997112 | 0.99995679 |
| 62 | B→A | 4→2 | F | 645 | R | 0.99992001 | 4.5876081e-05 | 0.99987413 | 0.9995845 |
| 62 | B→A | 4→2 | Z | 645 | R | 0.99989104 | 4.2430689e-05 | 0.99984861 | 0.99949056 |
| 62 | B→A | 4→2 | H | 503 | B | 0.99999976 | 9.8791432e-08 | 0.99999966 | 0.99999928 |
| 63 | A→B | 2→4 | F | 634 | O | 0.66948068 | 0.32870179 | 0.34077889 | 0.98894274 |
| 63 | A→B | 2→4 | Z | 480 | R | 0.7565822 | 0.24159715 | 0.51498505 | 0.98969603 |
| 63 | A→B | 2→4 | H | 495 | B | 0.99999452 | 3.9093716e-06 | 0.99999061 | 0.99998957 |
| 63 | B→A | 4→2 | F | 582 | R | 0.97722834 | 0.020527026 | 0.95670132 | 0.80925775 |
| 63 | B→A | 4→2 | Z | 582 | R | 0.98508656 | 0.0081140241 | 0.97697254 | 0.86375445 |
| 63 | B→A | 4→2 | H | 566 | B | 1 | 1.5916132e-08 | 0.99999998 | 1 |
| 64 | A→B | 3→4 | F | 704 | D | 0.99995565 | 2.204283e-05 | 0.99993361 | 0.99963772 |
| 64 | A→B | 3→4 | Z | 704 | D | 0.99995267 | 2.3444849e-05 | 0.99992923 | 0.99961436 |
| 64 | A→B | 3→4 | H | 345 | B | 0.99999559 | 1.5193342e-06 | 0.99999407 | 0.99998826 |
| 64 | B→A | 4→3 | F | 495 | R | 0.99999988 | 1.2480741e-07 | 0.99999976 | 0.99999911 |
| 64 | B→A | 4→3 | Z | 495 | R | 0.99999988 | 1.2813808e-07 | 0.99999975 | 0.99999911 |
| 64 | B→A | 4→3 | H | 708 | B | 0.99999845 | 8.6108366e-07 | 0.99999759 | 0.99999678 |
| 65 | A→B | 3→4 | F | 351 | D | 0.99655128 | 0.0030078823 | 0.99354339 | 0.99895698 |
| 65 | A→B | 3→4 | Z | 351 | D | 0.99139929 | 0.0079813022 | 0.98341799 | 0.99826348 |
| 65 | A→B | 3→4 | H | 653 | B | 0.99999964 | 1.6929636e-07 | 0.99999947 | 0.99999464 |
| 65 | B→A | 4→3 | F | 633 | D | 0.99995208 | 2.3560131e-05 | 0.99992852 | 0.99978167 |
| 65 | B→A | 4→3 | Z | 633 | D | 0.99998748 | 3.8769836e-06 | 0.99998361 | 0.99988103 |
| 65 | B→A | 4→3 | H | 359 | B | 0.99999642 | 2.1940484e-06 | 0.99999423 | 0.99999768 |
| 66 | A→B | 3→4 | F | 567 | R | 0.99115795 | 0.0087790536 | 0.9823789 | 0.9996677 |
| 66 | A→B | 3→4 | Z | 567 | R | 0.99826378 | 0.0017068526 | 0.99655692 | 0.99980754 |
| 66 | A→B | 3→4 | H | 348 | B | 0.99999809 | 1.1497574e-06 | 0.99999694 | 0.99999344 |
| 66 | B→A | 4→3 | F | 553 | D | 0.99736792 | 0.0021418314 | 0.99522609 | 0.99967623 |
| 66 | B→A | 4→3 | Z | 553 | D | 0.99333173 | 0.0052539697 | 0.98807776 | 0.99939191 |
| 66 | B→A | 4→3 | H | 503 | B | 0.99999642 | 1.405437e-06 | 0.99999502 | 0.99997032 |
| 67 | A→B | 3→4 | F | 346 | D | 0.99992049 | 2.9003979e-05 | 0.99989148 | 0.99982083 |
| 67 | A→B | 3→4 | Z | 346 | D | 0.99991012 | 3.1544507e-05 | 0.99987857 | 0.99979997 |
| 67 | A→B | 3→4 | H | 567 | B | 0.99995244 | 4.5601366e-05 | 0.99990683 | 0.9999876 |
| 67 | B→A | 4→3 | F | 759 | D | 0.99141073 | 0.0071734763 | 0.98423726 | 0.98382241 |
| 67 | B→A | 4→3 | Z | 759 | D | 0.98278493 | 0.013944964 | 0.96883996 | 0.97384852 |
| 67 | B→A | 4→3 | H | 664 | B | 0.99999881 | 8.2223289e-07 | 0.99999799 | 0.99999738 |
