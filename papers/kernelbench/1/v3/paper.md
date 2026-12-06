# The Reference Is an Independent Variable: A Benchmark Verdict Is Reference-Conditional

*What this paper is.* One contribution, stated in §1.2 and measured in §2-§3: a benchmark row's verdict is a
function of the reference realization as well as of the candidate. The paper was split from a larger atlas
after a review round found that its claim set had grown past what one reviewer could check; the secondary
experiments, the retraction ledger and the repair history now ship as Appendix A and as artifacts rather
than as body prose.

*Artifact status.* Every number in this manuscript is regenerated from a committed artifact by shipped
auditors (`s50_prose_audit.py` 19/19, `s51_prose_audit.py` 92/92, `s52_prose_audit.py` 16/16,
`s53_intro_audit.py` 15/15, `s54_metadata_audit.py` 6/6) and mapped to its file and field in
`PROVENANCE.md` (133 cited / 133 found / 0 missing). The auditors exit nonzero on a cited value they cannot reproduce. They are
consistency checks, not independent re-measurements (§4).

*Scope.* One architecture (GB10/sm_120), one fp64 build, one torch version (2.14.1+cu130), designed
lattices rather than samples from the benchmark's distribution, unlocked clocks (clock lock denied by
permission). H100 folklore is re-derived here, not cited.

*Where the detail sections live.* §4.5a-§4.5l, §5.5 and §9.5 are cited in the body and live in the
supplementary detail file (`DETAIL_SECTIONS.md`), which is **regenerated, not shipped**: the 200-entry
supplement cap forces it out of the package, and `kernels/s52_manuscript.py` rebuilds it from the shipped
`paper/sections/` in one command. Every citation of a §4.5x or §5.5 number in the body names that file
explicitly. The body states every headline number itself, so a reader who never regenerates it can check
the contribution.

*Comparator.* torch.compile / recorded `torch_cmp` throughout as the comparator, never eager PyTorch. The
paired intervention also records eager torch, because it is the benchmark's own baseline implementation; it
is a candidate arm there, not the comparator, and it is named explicitly wherever its pass counts appear
(56/21/4 is the eager arm; the compiled arm is 52/17/3).

---

# 1 — The question, the contribution, and the four quantities

## 1.1 The question

Does a benchmark's pass/fail verdict measure the candidate kernel, or does it measure the reference the
candidate is compared against? On one GB10 device the answer is the second, and the mechanism is specific:
the vendor convolution library dispatches a *different numerical engine* depending on the declared tuple,
and at the benchmark's shipped fp32 tolerance the reference's own deviation from an fp64 accuracy anchor is the
same order of magnitude as the gate's budget.

The check itself is ordinary. KernelBench's evaluator compares a candidate output with a reference output
and asks whether the difference exceeds a tolerance (`eval.py:get_tolerance_for_precision`: 1e-4 for fp32,
1e-2 for fp16/bf16). The verdict is therefore a statement about $|e_c - e_r|$, where $e_c$ is the
candidate's deviation from the fp64 accuracy anchor and $e_r$ is the reference's. Nothing subtracts $e_r$ from a
shared allowance; a candidate that matches the reference closely passes whatever the reference's absolute
error happens to be. That makes $e_r$ load-bearing, and $e_r$ is not a constant of the problem — it is an
output of the reference's dispatch.

## 1.2 The contribution

One statement about one object: **a benchmark row's verdict is a function of the reference realization as
well as of the candidate, so a delivery claim needs the reference's own accuracy as a measured quantity
beside it.** The statement is not that the benchmark is wrong, and it is not that a particular kernel is
fast. It is that the quantity the benchmark reports — pass or fail at a declared tolerance — moves when only
the reference realization changes, with shapes, inputs and candidate outputs held fixed.

The measurement that carries it is a paired intervention. On 56 convolution shapes from the benchmark's
own contract set, holding every candidate output and every input fixed, swapping the reference realization
from the library default to an fp64 anchor changes the selection state on 52/56 rows under a fixed
fastest-admitted policy — 48/52 arm changes among the rows deliverable under both references, 4/56
transitions to no valid delivery — and changes which arms pass the reference predicate:
over the full declared pool of twelve arms, 52/56 rows change membership, and over the hand-only subset
of that pool, 48/56; 341 individual arm verdicts flip (`results/gate_stability.jsonl`, prereg sha
5ff93b20; recomputed in `results/s145b_authoritative_table.json`, `results/s146_estimand_recompute.json`
and, as a separate estimand, `results/s147_reference_intervention.json`). The full-pool count is 52 rather
than 48 because the pool contains the benchmark's baseline arm, and the full-pool count equals exactly the
number of rows on which a baseline arm flips. A swap that changes only the numerical engine class — default
to `allow_tf32=False`, no anchor — changes the selection state on 35/56 rows under the same policy
(15/36 arm changes among rows valid under both, 20/56 losing valid delivery), membership on 35/56 full-pool
and 15/56 hand-only, with 145 flips. Every membership number in this paper names the set it is computed
over, and the reference-intervention numbers are kept apart from the policy comparison of §2.3: the
delivered-arm changes of 11/56 and 21/56 are policy R's, and the 28/56 and 32/56 figures are R-versus-F
disagreements at a fixed reference, not reference interventions. The benchmark's own baseline arm is the
cleanest single number: eager torch passes its own check on 56/56 rows against the default reference, on
21/56 against the tf32-off reference, and on 4/56 against the fp64 anchor (`results/r45_rider_adm.json`,
`results/s63_engine_predicate.jsonl`); the compiled comparator `torch_cmp` passes on 52/56, 17/56 and 3/56. The shipped fp32 gate is 1e-4; 1e-2 is the tolerance `eval.py` assigns to fp16/bf16, and both are
reported wherever they appear.

That last fact is the contribution in one line. A verdict that runs 56 → 21 → 4 on the same candidates and
the same inputs is not a property of the candidate alone.

## 1.3 The four quantities

Four quantities carry the statement. Each is defined here, measured once with its population, and reported
with the inference it does and does not support. The definitions are deliberately narrow, because the
rounds of review that produced this paper found that every over-broad definition eventually collided with a
number.

**(Q1) Reference accuracy.** How far the recorded reference sits from an fp64 accuracy anchor, measured as
$\rho_{\max} = \max_{\text{elements}} |R_{\text{def}} - R_{64}| / (10^{-4} + 10^{-4}|R_{64}|)$ and
$\text{frac\_over}$ = the fraction of elements whose deviation exceeds the gate's element budget. Both are
**anchor-normalized diagnostics**, not evaluator-exact statements: they describe the reference against an
fp64 anchor, and the evaluator compares candidate against reference. The distinction matters and is used
consistently below.

**(Q2) Candidate agreement.** The evaluator's own whole-tensor check of a candidate against a stated
reference, at a stated tolerance. Reported as a pass label, and where relevant as a rate over input draws.
This is the only quantity that is evaluator-exact.

**(Q3) Engine prediction.** Whether the dispatched numerical engine is recoverable from declared
coordinates. Measured two ways: as a class-prediction accuracy from declared tuple features (0.6042 against
a 0.5625 majority baseline, `results/a8_analysis.json`), and as a profiler observation of the engine the
reference call actually used (`results/s63_engine_predicate.jsonl`). The first is a predictor, the second is
an observation, and they must not be conflated.

**(Q4) Selection cost.** What a zero-probe rule costs against a budgeted autotune, under one stated policy,
on one population. Reported as execution regret in percentage points with its accounting stated: which arms
were charged, whether a fallback was executed, and whether validation cost is included (it is not, in the
headline).

## 1.4 What is not claimed

Four claims that earlier drafts made and this one does not.

The continuous form of the original spine hypothesis — that validity-domain boundaries collapse onto
low-complexity surfaces in derived coordinates such as waves, bytes/thread or arithmetic intensity — is
**falsified** for the reference axis. The surface collapses on a *categorical* coordinate (the dispatched
engine class), not on a continuous one. What survives is a rank/ordering result for $\rho_{\max}$ and a
class-level admission rule, both stated in §3.

Engine class is a **dispatch decision** over (C, output extent), not a function of (kernel size, stride,
dilation). A 3x3 stride-1 convolution is Winograd at C≥64 with a small output extent and a TF32 tensor-op
elsewhere; a 1x1 splits between fp32 SIMT and TF32 tensor-op. Any sentence of the form "3x3 means Winograd"
is wrong as a general statement.

The tolerance-conditional frontier is **descriptive**. It reports which arms are admissible at each
tolerance on this population; it is not a certificate that a candidate will generalize, and frontier
movement is not by itself a speed improvement (8/23/29 of the 10/24/30 moving shapes have strictly lower
median time, 2/1/1 are exact ties, none is higher).

Admission is **not execution-free**. The strongest honest statement is a class-level baseline at 96.4286%
with a measured within-class threshold (AUC 0.7548 on the hand-ieee stratum, 0 of 20 positives admitted at
0.5), not a certificate that predicts a verdict without running anything.

The draw-rate clarification is the one extension this revision carries, and it is scoped as such: a verdict at the
fixed gate is a per-task rate rather than a point, and the rate with its interval is the shippable quantity (§3.9).
The December scaling and spatial-structure measurements are developed as a separate follow-up submission citing this
one, because they concern the magnitude of the reference's deviation rather than the reference-conditional verdict
that is this paper's contribution.

---

# 2 — Protocol: one reference diagnostic, one paired intervention, one admission consequence

The paper has one protocol. It is stated here in the order a reader needs to check it: how the reference is
observed (§2.1), how it is varied while everything else is held fixed (§2.2), what that does to the
benchmark's own verdict machinery (§2.3), what is certified rather than promised (§2.4), and what the
resulting configuration-to-verdict chain looks like as a single table (§2.5). The input-draw axis is
described in §2.6 because it interacts with the reference axis and must not be confused with it.

**Table 1 — the populations this paper measures, and the procedure behind each number.** No number in this
paper is quoted without the row below that produced it; where two numbers share a population but not a
procedure, both are stated.

| population | n | procedure | what it yields | stated limit |
|---|---|---|---|---|
| convolution contract shapes | 56 | paired intervention: 12 recorded arms × 3 reference realizations, candidates and inputs fixed, one draw per shape | verdict movement, per-arm labels, set membership (§2.2-2.3, §3.3) | one draw per shape; engine identity is one profiler read per shape per flag set |
| reduction shapes | 24 | input-draw axis at a fixed reference, fresh seeds | 26/168 reduction arm-check label flips (§2.6, §3.4) | a different population from the convolution intervention; not additive with it. 26/228 is the combined 34-shape figure and describes a different population |
| held-out contract shapes | 34 | per-arm contract table, one draw per arm | delivery admissibility and its time cost (§3.7) | held out from the 56-shape fits |
| audited benchmark tasks | 191 | one draw per task, one fp64 accuracy anchor, restricted-profile engine label, procedure B (matmul TF32 enabled, producer-chosen) for the 83/191 count | population counts at 1e-4 (§3.5) | population count, not a rate; 166 rows are diagnostics without a band (25 carry one: 23 at 16 draws, two at eight); the count belongs to procedure B, not to this environment's default |
| anchor-swap shapes | 26 | fresh-process replication of engine class and bit-identity | 26/26 (§4) | scope of that statement only |
| gemm tuples | 3 | 8 draws × 3 declared precision procedures P_A ('highest', matmul TF32 off), P_B ('high', matmul TF32 on), P_M ('medium', bf16) | eta²_procedure 0.9975-0.9993 against a 1.16-1.49x within-procedure draw spread (§5.5 of the detail file) | P_B and P_M reproduced each other to four decimals on 8/8 draws, so the three procedures are two arithmetic regimes, not three |
| consequence matrix | 7 | five conv/convT compositions and two matmul rows, one draw each | existence of chained movement (§2.3) | an existence claim, not a rate |

## 2.1 The reference diagnostic

The reference is measured against an fp64 anchor. For each shape the reference output is computed under the
configuration the benchmark actually uses (fp32, `cudnn.allow_tf32=True`), then under `allow_tf32=False`,
then in fp64, and the deviation $\rho_{\max}$ and $\text{frac\_over}$ are computed against the fp64 result.
On GB10 this yields a two-class surface, and the classes are not a depth law:

- A **Winograd** class: 3x3 stride-1 at C=256 with a small output extent gives $\rho_{\max}$ = 10.195 with
  0.52% of elements over budget, and the result is bit-identical under every precision flag — including
  `deterministic=True` — so the class is not dispatch-controllable by flags (`results/a6_refdistance.json`,
  `results/a7_kernelclass.json`).
- A **TF32 tensor-op** class: 3x3 stride-2, 3x3 dilation-2 and 1x1 at C=256 give $\rho_{\max}$ =
  251.69 / 231.9 / 110.9 with 77-78% of elements over budget, and `allow_tf32=False` removes 99.9% of that
  (ratios 0.0016/0.0022/0.0007), with bit-inequality confirming a real arithmetic change
  (`results/a7b_precision_policy.json`).
- Controls: im2col matmul $\rho_{\max}$ = 0.657, cudnn disabled 0.192, fp32 matmul 0.202.

The engine identity was subsequently *observed* rather than inferred, by profiling the reference call
itself (`results/s63_engine_predicate.jsonl`, §3.1). That observation also corrected an over-generalisation
this paper previously published: engine class is a dispatch decision over (C, output extent), so a shape
tuple alone does not determine it.

## 2.2 The paired reference intervention

The intervention the reviews asked for is the obvious one and it had already been run: hold shapes, inputs
and candidate outputs fixed, and vary only the reference realization. The recorded run is
`results/gate_stability.jsonl` (56 rows, prereg sha 5ff93b20, 2026-10-22T12:36:21Z). Three reference
realizations were compared — the library default, `allow_tf32=False` (an engine-class swap), and an fp64
anchor — and each candidate arm was re-scored against each of them at the benchmark's 1e-4 gate, with
timing re-read from the same recorded rows so that the only thing moving is the numerical denominator.

Two arms of the intervention are reported separately because they answer different questions:

- **Anchor swap (default → fp64).** This is the largest possible reference change on this device.
  Under the restricted policy R its delivered arm changes on 21/56 rows; under the fastest-admitted policy
  F the selection state changes on 52/56 rows (48/52 arm changes among rows valid under both references,
  4/56 losing valid delivery). Set membership changes on 52/56 rows over the full declared pool of twelve
  arms and on 48/56 over the hand-only subset, individual arm verdicts on 341 cells (torch 52, torch_cmp
  49, each of the five IEEE tiles 48, every TF32 tile 0). Regret delta has median 0.0 and maximum 66.55 pp.
- **Engine-class swap (default → tf32-off).** This changes the reference's arithmetic class while its storage dtype stays FP32: TF32 permission changes, so the mantissa path changes with it. The engine transitions this produces are reported as observations in §3.1, not as a claim that arithmetic changed and dispatch did not. Under policy R the delivered arm changes on 11/56 rows; under policy F the
  selection state changes on 35/56 rows (15/36 arm changes among rows valid under both, 20/56 losing valid
  delivery). Membership changes on 35/56 full-pool and 15/56 hand-only, and 145 arm verdicts flip. The
  full-pool count equals the rows on which a baseline arm flips, because the baseline is one of the twelve
  pool members.

The decomposition matters: 11/56 of the delivered-arm movement is attributable to the observed engine-class
transition under the `cudnn.allow_tf32` intervention, and the remaining 10/56 requires the anchor. A reader
who wants to argue that the benchmark's reference is stable has to explain both numbers, and the engine-class
number is the harder one because it involves no precision upgrade in the storage dtype: the storage stays
FP32 and what moves is TF32 permission, so arithmetic and dispatch move together. The attribution is to the
intervention and its observed transitions, not to "engine class alone" as an isolated causal factor: 19
Winograd and 2 SIMT rows are flag-inert, and 18 rows move tensor-op → Winograd without changing the delivered
arm (§3.1).

## 2.3 The admission consequence, stated in the evaluator's own terms

The intervention produces verdict movement. Whether that movement is a *delivery* change depends on the
policy used to define delivery, and the reviews found that this paper's definition and its producers'
implementation were not the same rule. Both are now stated explicitly and both are reported.

**Policy R — as implemented in the recorded producers.** `gate_from_pass` in `r41_gate_stability.py` and
`s63_engine_predicate.py` selects `imp_B32x32[ieee]` or `imp_B32x32[tf32]` only when H ≤ 14 and C ≤ 64, in a
fixed precision order, and otherwise falls back to eager torch; the fallback need not pass. The rule can
therefore ever select three of the twelve recorded arms — two hand tiles and the baseline — and never
`torch_cmp`. Its regret oracle also includes eager torch unconditionally, even on rows where torch fails the
predicate, so the comparison set is not consistently admissible.

**Policy F — fastest admitted.** The delivered arm is the minimum recorded time among the arms that pass the
predicate for that reference; where no arm passes there is no valid delivery, and the baseline is reported as
an invalid fallback rather than as a delivery.

s145 recomputes both policies from the committed records (`results/gate_stability.jsonl` pass maps and
`lab/r1_times.json`; artifacts `results/s145_delivery_policies.json`, `results/s145b_authoritative_table.json`,
prereg frozen in the script docstring before computation). The restricted recomputation reproduces the
recorded arm and gate time on 168/168 row-reference cells, so the two policies are compared on identical
records. Three quantities are reported separately, because they answer different questions:

| quantity (definition) | default reference | tf32-off reference | fp64 anchor |
|---|---|---|---|
| selection differs between R and F | 9/56 | 28/56 | 32/56 |
| R selects an arm that fails the predicate | 0/56 | 24/56 | 31/56 |
| no arm passes at all — no valid delivery exists | 0/56 | 20/56 | 4/56 |
| hand pool empty (the reviewer's 37/4) | 52/56 | 37/56 | 4/56 |
| R picks a failing fallback although a passing candidate exists | 0/56 | 4/56 | 27/56 |

The verdict-movement numbers are policy-conditional and are stated as such. The delivered-arm changes of
11/56 (engine-class swap) and 21/56 (anchor) are changes in policy R's selected arm. The R-versus-F row
(9/56, 28/56, 32/56) is a different estimand: it counts rows where the two policies disagree *at a fixed
reference*, and 28/56 and 32/56 are not reference interventions. The reference intervention under a fixed
policy is tabulated separately in `results/s147_reference_intervention.json`, whose definitions were frozen
in its docstring before computation:

| reference intervention under policy F | def→tf32-off | def→anchor | tf32-off→anchor |
|---|---:|---:|---:|
| selection state changed (incl. loss of delivery) | 35/56 | 52/56 | 34/56 |
| arm changed among rows valid under both | 15/36 | 48/52 | 16/35 |
| transitions to no valid delivery | 20/56 | 4/56 | 1/56 |
| transitions from none to valid | 0/56 | 0/56 | 17/56 |

Under policy R the same table reads 35/56, 52/56 and 19/56 selection-state changes with 24/56, 31/56 and
9/56 deliveries lost. What does not depend on the delivery policy
is the per-arm label and set-membership movement, which s145b recomputes: the anchor swap flips 341 arm
verdicts (baseline 52, compiled twin 49, each of the five IEEE tiles 48, every TF32 tile 0) and changes
set membership on 52/56 rows over the full declared pool and 48/56 over the hand-only subset; the
engine-class swap flips 145 verdicts (baseline 35, compiled twin
35, each IEEE tile 15, every TF32 tile 0) and changes membership on 35/56 full-pool and 15/56 hand-only.
The full-pool figures are the ones an earlier draft reported as 35/52 and called "delivered-status change";
they are also the correct full-pool membership counts, because the pool includes the baseline arm whose
verdict flips on exactly those rows. Both sets are defined explicitly in §1.2 and recomputed in
`results/s146_estimand_recompute.json`.

The baseline row is the headline and needs both arms named. Eager torch, which is the benchmark's own
baseline implementation and a candidate arm in the recorded pool, passes its own check on 56/56, 21/56 and
4/56 rows; the compiled arm `torch_cmp`, which is the comparator throughout this paper, passes on 52/56, 17/56
and 3/56. Neither is "the baseline" for every purpose, and the 56/21/4 figure is the eager arm.

**The direction of that movement, measured.** The table shows that verdicts move when the reference moves.
The sharper statement is that at the benchmark's 1e-4 gate they move in a direction: on seven decidable
non-low tasks — five conv/convT compositions and two 32768x32768 matmuls — the arm whose arithmetic is closer
to the FP64 accuracy anchor fails the check while the arm that shares the reference's TF32 path passes it
(`results/s126_consequence.jsonl`, `results/s127_consequence_gemm.jsonl`; 7/7 rows, 0 counterexamples, one
draw each, arms `compile_off` and `compile_B`). At 1e-2 both arms pass on those rows except the two COMP tasks
(L2/14, L2/18), whose reference is itself outside the gate. The gemm rows make the scale measurable:
71,106,047 and 15,539,411 failing elements at 1e-4, exactly zero at 1e-2. The cost side is an indication
rather than a timing claim — the accurate arm is 1.5x on L1/66 and 3.9x on L2/34, and indistinguishable on
pure matmul, measured while another tenant held the GPU at 96%.

## 2.4 What is certified rather than promised

The evaluator-exact claim in §1.3 requires that the pass labels used here are the labels the evaluator would
produce, not an approximation of them. Both margins — candidate-scaled and reference-scaled — are retained
for every cell: 56 shapes × 12 arms × 3 references = 2,016 cells
(`results/s63_engine_predicate.jsonl`). Candidate-scaled minus reference-scaled disagreement is 0 across
all 2,016 cells, so the swap labels are predicate-invariant on this population.

The scope of that certificate is exactly the population and revision it was computed on: this GB10, this
torch build, these 56 shapes, this arm pool. It is not a general claim that any tolerance formulation agrees
with any other.

## 2.5 Figure 1 — the configuration-to-verdict chain

Figure 1 is a measured chain, not a diagram of a hypothesis. Each row is a configuration that was actually
run; the engine column is a profiler observation, the deviation column is anchor-normalized, and the verdict
column is the evaluator-exact label of the baseline arm against that reference. Where a cell is a
hypothesis rather than a measurement it is marked.

| config | observed engine (profiler) | reference deviation vs fp64 anchor | baseline-arm verdict |
|---|---|---|---|
| fp32 default, 3x3 s1 C=256 small extent | WINOGRAD (measured) | $\rho_{\max}$ 10.195, frac_over 0.0052 | pass (measured) |
| fp32 default, 3x3 s2 / d2 / 1x1 C=256 | TF32_TENSOROP (measured) | $\rho_{\max}$ 251.69 / 231.9 / 110.9, frac_over 0.77-0.78 | pass (measured) |
| fp32 `allow_tf32=False`, same shapes | WINOGRAD 37 / FP32_SIMT 18 / OTHER 1 (measured) | removed 99.9% of TF32-class deviation | pass on 21/56 rows (measured) |
| fp64 anchor | FP64 (measured) | 0 by construction | pass on 4/56 rows (measured) |
| engine class from declared tuple alone | predicted at 0.6042 vs 0.5625 majority | — | hypothesis: predictor, not observation |

The last row is the only hypothesis in the figure, and it is labelled as such. The chain a reader should
take away is: configuration → engine → reference deviation → baseline verdict, with the first three columns
measured and the fourth measured, and the *prediction* of the engine from the tuple being the one weak link
(0.6042 accuracy, §3.5).

## 2.6 The input-draw axis, kept separate

The reference is one source of verdict movement; the input draw is another. They are different axes, and the
paper decomposes them only where it has measured a nested design: on three gemm tuples (below), not on the conv
population, where the honest gap named in §4 stands.

The measured input-draw effect (`results/s59_f1_input_draw.json`): re-running the selector with fresh
per-shape seeds, holding the reference fixed, changes 26 of 168 reduction arm-checks (15.48%) — 16
fail→pass, 10 pass→fail — across 11 of the 24 reduction rows; the combined 34-shape figure over both
families' 228 arm-checks is 26/228 = 11.40%, and it describes a different population, since all 26 flips sit
in reductions and none in the 60 convolution arm-checks. The reference's own max-abs value differs by a median 9.3%
and a maximum 121% (22/34 shapes above 1%); hand-passing rows go 9/12 → 12/12; and the gate arm's identity
is unchanged on all 16 rows where a gate fired. All 26 flips straddle the gate with a ratio swing of median
5.9x. The recorded run carries no seed — a producer defect, now fixed — so the flip rate is a property of
the population, not of a specific seed choice. Both fractions are disagreements between two recorded draws,
one of which carries no recorded seed, so the observation is input sensitivity, not a calibrated per-task
pass probability.

What this means for §2.3: the reference-swap numbers are computed at fixed inputs, so they isolate the
reference axis; the input-draw numbers are computed at a fixed reference, so they isolate the other axis.
Neither number may be quoted as "the" variance.

On gemm the two axes have now been separated. s133/s134 ran eight input draws × three declared procedures on three
gemm tuples (L1/14, L2/39, L2/62) with one fp64 anchor per draw: the declared procedure accounts for
$\eta^2 = 0.9975$-$0.9993$ of the deviation in log $\rho$ at $10^{-4}$, against a 1.16-1.49x
within-procedure draw spread and a 77x / 205x / 166x between-procedure ratio (`results/s133_summary.json`,
`results/s134_summary.json`). So the reference axis is a procedure axis before it is a draw axis; s137 then measured
the mapping from declarations to realizations and found it many-to-one — 12 nominal settings collapse to 2
bit-identical realizations on all six task-draws, with both booleans inert — so the reference cache key is
(task, measured realization), and the flag set, draw protocol and anchor method travel as the provenance that
produces it (§4.5k, §5.5 of the supplementary detail file). s139 repeated that grid on three conv tuples and found the same count — 2 bit-identical
clusters on 6/6 task-draws, 224x-747x apart — so the realization key holds in both families, but the
declaration→realization map is family-specific (precision on gemm, `cudnn.allow_tf32` on conv), which makes the
declaration block provenance rather than a portable key. The scope is declared: three tuples per family, one
architecture, two draws, so s122's 846x conv
draw swing stands and 5 of 25 banded rows still change gate verdicts across draws. A realization-keyed cache does not
make a verdict draw-free.

The realization key is not a verdict rule either. s141 completed the engine-class field on all 191 mapped tasks and
then tested whether the class decides the gate: of the 105 cards carrying a TF32 engine, 76 exceed 1e-4 and 29 sit
within budget with $\text{frac\_over}$ exactly 0.0, so the frozen 0.90 bar failed and the class is a prior, not a
certificate — it says which arithmetic the reference installed, while the magnitude stays a per-task measurement
(`results/s141_analysis.json`).

## 2.7 Instrument, harness, and calibration

The instrument precedes the science, so the constants a reader needs in order to judge the numbers are
stated once. On GB10 the calibration run gives 48 SMs, 24 MB L2, a copy-bandwidth peak of 259 GB/s at 16 MiB
falling to ~220 GB/s at large sizes, a single-shot launch floor of 7.5 µs and a back-to-back floor of 2.9 µs
(a two-launch delta of 2.04 µs), and run-to-run drift of 0.2% (`results/calibration.json`,
`results/e2b_floor.json`). Clock locking is unavailable on this host by permission, so the timing protocol
is interleaved A/B with L2 flush and 12 repetitions wherever the run permits it, with a reported spread; the
exceptions are stated in §4, where `r1_conv_gated.py` times arms in separate blocks. Absolute times drift
between days, and only ratios from an interleaved run are treated as drift-robust.

The elementwise triad boundary that opened the program replicated at 9.6 h with saturated bandwidth within
0.13% (torch 229.8 → 229.6 GB/s, flat 227.2 → 226.9, persistent 220.3 → 220.4), and achieved effective
bandwidth of 218-248 GB/s matches copy parity with an anchored-residual RMS of 1-2.6% at large n
(`results/e1_triad.json`, `results/e1_triad_day2.json`, `results/e1_analysis_v3.json`). That is the
instrument's validation: the bandwidth axis behaves the way a copy kernel says it should, so a boundary
measured on it is a boundary and not a harness artifact.

One harness fact that shapes every timing claim here: the benchmark times every executed candidate, not only
those that pass. An earlier draft said "timed only if they pass", which was wrong, and the difference is the
reason §3.7's accounting is stated as execution regret with validation cost separate.

---

# 3 — GB10 results

All numbers here are from committed artifacts on GB10/sm_120, torch 2.14.1+cu130, unlocked clocks, one
fp64 build. Populations are stated with each result because the populations differ: 56 convolution shapes
for the engine map, 24 reduction shapes for the input-draw rate, 34 shapes for the held-out contract table.

## 3.1 The engine distribution, observed

The reference call was profiled directly (`results/s63_engine_predicate.jsonl`, 56/56 rows, 0 errors;
prereg frozen in the script docstring before the run). Under the benchmark's default flags the dispatched
engines are TF32_TENSOROP 35, WINOGRAD 19, FP32_SIMT 2. Under `allow_tf32=False` they are WINOGRAD 37,
FP32_SIMT 18, OTHER 1. Under fp64 they are FP64 56.

The transitions between default and tf32-off are the interesting object, because they are what an
"engine-class swap" consists of on this population: TF32→SIMT 16, TF32→WINOGRAD 18, WINOGRAD→WINOGRAD 19,
SIMT→SIMT 2, TF32→OTHER 1. On the 11 rows where the delivered arm changed under that swap, the engine class
changed 11/11 (10 TF32→SIMT, 1 TF32→OTHER).

That supports the attribution for those rows and simultaneously bounds it. Nineteen Winograd and two SIMT
rows do not move at all under the flag swap — their reference is flag-inert — and 18 rows move from a
tensor-op to Winograd without changing the delivered arm. So the sentence "the engine-class swap alone
changes the delivered arm" is correct only for the observed transitions, and the distribution above has to
be printed whenever it is said. This is a correction to an earlier draft that generalised from the 11
moving rows to the population.

## 3.2 Reference deviation by engine class

The deviation surface is two-class on this device, and the two classes differ by more than an order of
magnitude in both $\rho_{\max}$ and $\text{frac\_over}$: Winograd 10.195 / 0.0052 versus TF32 tensor-op
251.69 / 0.782 at the same C=256. The fp32-SIMT class sits below both (im2col control 0.657; cudnn-off
0.192). Inside the fp32 class there is a genuine depth law — $\rho_{\max}$ rises monotonically from 0.005 to
5.82 with kernel depth — but that law does not cross classes.

For fp32 matmul the reference crosses the budget near K = 3608-3632 at M=N=1024, but the crossing is a
stochastic transition rather than a threshold: in the six-seed follow-up (`results/a10_crossing_neighborhood.json`,
prereg frozen in its docstring) 4 of 6 draws pass at K=3608 and 2 of 6 at K=3632, no seed is monotone in
$\rho$ across the neighborhood, and the sharp-transition test fails, so the artifact's own verdict is
STOCHASTIC_TRANSITION and the measured object is a pass-probability curve (0.33 at 3584, 0.17 at 3600, 0.50 at
3616, 0.33 at 3632, then 0.0 from 3680). The single-draw bracket in the earlier draft is retained only as an
observation, and the attribution to accumulation depth is a hypothesis this follow-up does not settle.
The LayerNorm reference on the official L1/40 shape consumes 2.53x its budget at kappa 1000
(`results/a11_layernorm_reference_dist.json`), so the reference-side problem is not confined to convolution.

Two things follow. First, the reference's own error is comparable to the gate's budget on shapes a kernel
author would treat as interchangeable — which is why the paired intervention in §2.2 moves anything at all.
Second, the deviation *ranks* better than it *prices*: $\rho_{\max}$ compresses
out-of-fold at Spearman 0.833 from geometry alone and 0.986 with the engine class
(`results/a8_analysis.json`), while $\text{frac\_over}$ does not compress without the class (bulk accuracy
0.7917 without it, 1.0 with it). Spearman measures ordering, not magnitude, and the magnitude law itself
failed its own test (Appendix A.5), so "predictable in magnitude" is claimed here only in the ranking sense.
That asymmetry is why §1.3 defines Q1 as a diagnostic and Q3 as a
class-level predictor.

## 3.3 Verdict movement under the paired intervention

The anchor swap changes the delivered arm on 21/56 rows under policy R, and under policy F it changes the
selection state on 52/56 rows (48/52 arm changes among rows valid under both, 4/56 deliveries lost); set
membership on 52/56 rows over the full declared pool (48/56 hand-only), and 341 arm verdicts; the
engine-class-only swap changes the delivered arm on 11/56 under R and the selection state on 35/56 under F
(15/36 arm changes, 20/56 deliveries lost), membership on 35/56 full-pool and 15/56 hand-only,
and 145 verdicts (§2.2, `results/s147_reference_intervention.json`).
The regret consequence is bounded rather than dramatic: median regret delta 0.0, maximum 66.55 pp.

The per-arm pattern is itself informative and was mislabelled in an earlier draft. Under the **anchor** swap
every IEEE tile flips on 48 rows, the baseline arm on 52 and its compiled twin on 49, and every TF32 tile on
0 rows, because the TF32 tiles fail the gate under every reference and the IEEE tiles sit near it. Under the
**engine-class** swap those same arms flip on 15 (each IEEE tile), 35 (baseline), 35 (compiled twin) and 0
(TF32) rows respectively. The 52/49/48 figures that an earlier draft attributed to the engine-class swap are
the anchor-swap counts; both interventions are recomputed from the committed rows in
`results/s145b_authoritative_table.json`. This is the mechanical reason the pool's apparent diversity
overstates its behavioural content (§3.5): the five IEEE tiles share one candidate-scaled budget ratio per
shape, so they flip together.

The baseline-arm row is the headline (§2.3): 56/56 under the default reference, 21/56 under tf32-off,
4/56 under the anchor. The benchmark's own reference implementation passes its own check on every row when
it is its own reference, on 21 rows when its arithmetic class is removed, and on 4 rows against the FP64
accuracy anchor. Independently, the reference fails the fp64 anchor on 52/56 rows at the gate
(`results/f24_verify.json`), which is the same fact stated from the other side.

## 3.4 The input-draw rate

On the 24 reduction rows, fresh input draws change 26 of 168 reduction arm-checks (15.48%) at a median
gate-ratio swing of 5.9x, with hand delivery improving 9/12 → 12/12 and gate identity unchanged
(`results/s59_f1_input_draw.json`, §2.6). Admission at 1e-4 on this population is therefore a rate over
input draws for boundary-adjacent arms, not a deterministic property of the arm. The rate is 15.48% of
reduction arm-checks; the 11.40% figure is the combined 34-shape population (26 of 228 checks, all 26 flips
in reductions, none in the 60 convolution checks), and the two fractions describe different populations. It is
concentrated exactly where the ratio sits within a factor of a few of the gate — which is where a
dispatcher has to decide.

## 3.5 Admission: a class decision plus a measured threshold

The candidate-admission question — will an arm pass the 1e-4 gate — is predictable from declared features at
a useful but limited accuracy. On 672 arm-checks over 56 shapes with 128 positives, a linear model on
declared features (C, K, H*W, N, bytes, reference deviation, compile flag, hand flag, precision flag,
interaction) reaches AUC 0.9859 and accuracy 96.43% out of fold, against a pooled majority baseline of
80.95% (`results/r57_candidate_admission.json`, prereg sha be88e2af). Restricted to declared features only —
no reference-deviation term, no interaction — the same model reaches AUC 0.974652 and 96.4286%
(`results/s58_review_verify.json`).

The honest reading is narrower than "execution-free admission". The 96.4286% is exactly the accuracy of a
one-line arm-class rule (pass iff the arm is torch or torch_cmp, fail iff it is a hand tile: TP 108, TN 540,
FP 4, FN 20). So the model reproduces the class rule rather than adding information about it, and the
within-class discrimination is weak: on the hand-ieee stratum AUC falls to 0.7548 (cluster-bootstrap CI
[0.537, 0.923]) and 0 of 20 positives are admitted at a 0.5 threshold. The class decision is learnable; the
within-class selection is a measurement problem, and the threshold has to be calibrated by running arms.

That is consistent with the pool's structure. Twelve nominal arms per shape alias to 3-4 distinct
candidate-scaled budget ratios (torch and torch_cmp at one value; the five IEEE tiles at 48.73; the five TF32
tiles at 106.849), so 672 arm-checks at eps=1e-1 are **172** class-cells, not 168, and the admissible
class-cells are 60/75/93/172 at eps 1e-4/1e-3/1e-2/1e-1 (`results/s60_pool_diversity.json`,
`results/s62_resolution.json`, which reproduces both counts from the committed rows; the 172 also appears as
the error-signature sum in `results/s61_round17_verify.json`, with four shapes carrying four signatures each).
The speed axis is *not* aliased — 654/672 joint (error, time) signatures are distinct, 600/672 at the recorded
12-repetition spread, 518/672 at a 5% decision resolution — so the pool is degenerate on the admission axis and
non-degenerate on the speed axis. Any "distinct behaviour" count in this paper carries its resolution for that
reason.

The 191-task map that follows is a full population, not a sample: every task in the audited set is measured
once, with one input draw per task and one fp64 accuracy anchor per task. Because it is one draw per task,
166 of the 191 rows are diagnostics with no draw band and only 25 carry a measured band (23 at 16 draws, two at eight), so the 83/191 count
is a population count under one declared procedure and one draw, not a rate. Two label definitions exist in
the record and each analysis here names the one it uses. Under the **original dominance labels** (`label_B`
in the cards) 105 tasks carry a TF32 tensor-op engine, 76 of them exceed 1e-4 (72.4%) and 29 sit within
budget, with class-alone accuracy 0.8115 against a base rate of 0.5654. Under the **completed census**,
which substitutes restricted-profile labels for the previously `OTHER` tasks, the population is 112 TF32
tensor-op engines, 16 fp32-SIMT, 36 other arithmetic, 15 no-recognised-engine, 11 FP64-labelled and 1 CUTLASS, of
which 81 exceed 1e-4 (72.3%), 31 sit within budget with $\text{frac\_over}$ exactly 0.0, and class-alone
accuracy is 158/191 = 0.8272 (`results/s146_estimand_recompute.json`).

**Both of those label columns are regex inferences over profiler names, and they do not survive a type-aware
audit** (`results/s148_label_audit.json`, `results/s148b_audited_census.json`; definitions frozen in the
s148 docstring before computation). Reading each kernel's own template dtype rather than a name substring:
of the 200 recorded rows, 74 labels change. Every one of the twelve FP64 labels is wrong — ten are float
dgrad engines relabelled FP32_SIMT (L1/72, L1/75, L1/77, L1/78, L2/50, L2/58, L2/60, L2/72, L2/89, L2/96),
one is a norm helper with a `double` scalar parameter and one a pointwise smooth-L1 kernel (L1/34, L1/96),
both no recognised engine; the single CUTLASS label is an fmha float kernel, FP32_SIMT. "No recognised engine" means no GEMM or convolution engine appears in the retained profile, not that the task computes nothing. Under audit the 191-task
census becomes 116 TF32 tensor-op, 27 fp32-SIMT, 33 no recognised engine and 15 unknown, with 82 of the 116 TF32 rows
exceeding 1e-4 (70.7%) and class-alone accuracy 0.8168; the FP64 class does not exist, and the two-class
TF32-versus-rest split is the only part of the label column that survives (the shipped TF32 label is
confirmed on 110/110 of its rows). The frozen 0.90 bar therefore fails under both label definitions, and
what the class field establishes is narrower than "which arithmetic each reference installed": it is a
profiler-name observation, type-audited, that separates a tensor-op engine from everything else on this
population. The magnitude that decides a verdict remains a per-task measurement.

The earlier draft quoted the 105-task statistics while calling them the completed population; all three
populations are now stated as what they are.

## 3.6 The tolerance frontier is descriptive

Sweeping the gate over eps ∈ {1e-4, 1e-3, 1e-2, 1e-1} on the recorded budget ratios gives admissible arm
counts 128/203/293/672 and shape-level frontier changes 10/24/30 of 56 shapes at 1e-3/1e-2/1e-1
(`results/e59c_epsilon_sweep.json`). The frontier therefore moves with the declared tolerance, which is the
narrower object this paper claims: a per-shape minimum over a fixed pool at a declared tolerance.

It is not a speed result. Of the 10/24/30 moving shapes, 8/23/29 have a strictly lower median time at the
new frontier, 2/1/1 are exact ties and none is higher — so frontier movement is an *admission* change that
happens to coincide with a cheaper arm most of the time, not a demonstration that relaxing the gate makes
kernels faster. The five IEEE arms share one candidate-scaled ratio per shape, so a shape-and-tolerance
conditioned precision-class rule reproduces every hand admission at 1e-4; "no arm-class rule can produce
that movement" is therefore too strong a claim and is withdrawn.

The frontier's movement has a direction at the strict gate, which is why the consequence is reported rather
than the curve alone. On the seven rows where both arms are decidable, the 1e-4 frontier admits the
reference-matching arm and rejects the accurate one, and at 1e-2 it admits both except where the reference is
itself outside it (`results/s126_consequence.jsonl`, `results/s127_consequence_gemm.jsonl`, §2.3). A tolerance
sweep on its own shows the frontier moving; the paired arms show which side of it the more accurate arithmetic
lands on.

## 3.7 Delivery under one stated policy

The held-out contract table (34 shapes, determinism 2/2) gives the delivery picture under one policy: hand
reduction deliveries are 9/12 admissible (0.75, the prereg's middle branch) at +0.86% (SD 1.11, SE 0.37,
n=9) against the fastest admissible arm on admissible rows, and +3.53% (SD 6.73, SE 1.37, n=24) for the
deployed policy over all 24 rows with the torch fallback executed. Conv hand deliveries are 0/4 admissible
at budget ratios 94-197, so the conv delivery claim is withdrawn (`results/s56_heldout_contract.json`).

The accounting is stated as partial and must be read that way. Policy-A regret under the crossed
decomposition is 3.49614 / 3.92334 / 3.59633 / 4.03814 pp across the four cells, with a timing effect of
+0.42720 pp and label effects of +0.11480 / +0.10019 pp (`results/s55_review_repair.json`). Reference-build
and dispatch cost are not measured, so the headline is execution regret only, and validation cost is
reported separately.

## 3.8 What a reference-conditional verdict does to a dispatcher

A dispatcher that reads only the declared shape tuple inherits the reference's uncertainty. The frozen
shape→rule selector transfers out of fold on the recorded population — 3 of 24 reduction rows red and 0 of
10 conv rows red under the corrected proxy (`results/s6_dispatcher_audit.json`) — but that transfer was
measured against a single reference realization, so its error budget contains the 21/56 delivered-arm
variation of §2.2 that the selector cannot see. The practical consequence is that a dispatcher's expected
regret is bounded only once the reference configuration is fixed; under a different reference the same rule
can deliver a different arm without any change to the candidate pool.

This is why the deliverable changed shape. The original spine hypothesis expected a *continuous* derived
coordinate (waves, bytes/thread, arithmetic intensity) to collapse the boundary. It does not: $\rho_{\max}$
compresses as a rank ordering and $	ext{frac\_over}$ does not compress at all without the engine class,
while the class itself is categorical and only 0.6042-predictable from declared features. So the atlas is a
calibration table for magnitude plus a measured per-shape cost for admission, not a band-global rule.

## 3.9 A verdict at a fixed gate is a per-task rate

The population counts in §3.5 are one draw per task, and a draw is not a property of a kernel. On 23 tasks x 16
declared draws at 1e-4, against a chunked fp64 anchor under the shipped procedure, 5 tasks flip: L2/48 fails 11 of
16 (rho_ew .669-2.971), L2/77 15 of 16, L2/93 7 of 16, L2/100 3 of 16 and L2/98 1 of 16, while 11 fail on all 16
draws and 7 pass on all 16 (`results/s169_verdict_stability.json`, prereg frozen before any number). A pre-declared
screen on the draw-median rho in [0.85, 1.30] reaches 4/5 recall with 0 false positives on the 18 stable tasks and
exact direction 18/18, missing L2/98 at median .834. The screen's input is the reference's own measured rho over
the declared draws, so it consumes no candidate draws and can be applied before any candidate is run — but where
those are the same draws that define the label, as in s169, its 4/5 recall is a retrospective classification rather
than a prospective screen (`results/s176_estimator_unification.json`, Q3; the review of the previous revision is
what made this distinction explicit).

The per-task object is a measured fail rate with a Wilson interval at 95%, widths .27-.44 at n=16: L2/48 .444-.858,
L2/93 .231-.668, L2/100 .066-.430, L2/98 .011-.283, L2/77 .717-.989 (`results/s170b_reading.json`). A
probability column p-hat = Phi(mu/sigma), with mu the log of the arithmetic draw-median rho_ew and sigma the
sample standard deviation of log rho_ew across the task's draws (a dimensionless draw-to-draw spread, not a residual
RMS), is calibrated in sample at Brier .0323 against a baseline Brier of .2438 and AUC .993. One estimator is used
for every number in this section: the in-sample score, the held-out split and the intervals are recomputed under
that definition in `results/s176_estimator_unification.json`, which also records that the earlier artifact's model
field carried both a median-for-mean slip and the pre-correction sign. Fit on 8 draws and scored on the other 8 in both directions it
stays valid (Brier .0366/.0306, AUC .991/.994; reproduced exactly under the same estimator) but beats a constant
per-task rate by only .0008/.0007 Brier, and
its held-out AUC on the contested tasks is .700/.829 — over the four tasks each split selects as mixed-outcome,
which are not the same four in the two splits. The column therefore ships as a rate, not a per-draw predictor
(`results/s170_split_sample.json`).

The December scaling and spatial-structure measurements are developed in a follow-up submission citing this paper,
because they concern the magnitude of the reference's deviation rather than the reference-conditional verdict that is
the contribution here. Their artifacts ship with this paper and are cited where used; no claim from them is made in
this revision.

---

# 4 — Limitations, and what a reader should not infer

Eight limitations, each with the inference it blocks.

**One architecture.** Every number is GB10/sm_120, one fp64 build, torch 2.14.1+cu130, unlocked clocks
(clock lock denied by permission). The device reports compute capability 12.1 while the build's SASS targets
`sm_120` (`torch.cuda.get_arch_list()` contains sm_80 through sm_120 and not sm_121), so "sm_120" here names
the compiled target, not the numeric capability. The engine map is a statement about one vendor library's dispatch table
on one device. The *shape* of the argument — that a reference is a dispatch artifact whose error is
comparable to the gate — should transfer, but the specific classes and their $\rho$ values do not, and this
paper makes no cross-architecture numeric claim. H100 folklore is re-derived here, not cited.

**The reference is poorly predicted from the declared tuple, though it is stable once measured.** The
dispatch decision is not fully predictable from the declared tuple (0.6042 accuracy against a 0.5625
majority, §3.5) — that is a statement about *prediction*, not impossibility, and not about *variation*:
measured directly, the realization is repeat-consistent — the engine
class is identical across warm, cold, benchmark-mode and deterministic contexts on 26/26 rows, identical
across three fresh interpreters and a constrained-memory allocator on 26/26 cells, and bit-identical outputs
26/26 (`results/s66_foreign_warm_summary.json`, `results/s72_fresh_process_summary.json`,
`results/s72b_analysis.json`). So
every admission statement in this paper is relative to a reference realization that was declared and recorded,
not to "the reference" in the abstract. A reader should not infer that the benchmark's verdict is reproducible
across runs unless the reference configuration is pinned too. On 83 of the 191 mapped tasks the reference's own
deviation exceeds the **shipped fp32 gate at 1e-4** (27 of them realization-split, 5 draw-borderline), against
2 of 191 at the **reduced-precision gate at 1e-2** (the tolerance `eval.py` assigns to fp16/bf16), so at the
strict gate a verdict is a statement about agreement rather than accuracy (§4.5k of the supplementary detail file,
`DETAIL_SECTIONS.md`).

**The procedure is undeclared.** The harness at the measured revision contains no tf32 declaration at all (zero
hits for `allow_tf32`, `set_float32_matmul_precision` or `matmul_precision` in any `.py` file), so the reference's
arithmetic is whatever the calling process set. The shipped count was produced under a flag the benchmark does not
name, and on the 85 rows measured under both procedures the strict-gate count moves 27 -> 54, with all 27 additions
gemm and conv bit-inert (§2.4; §4.5k of the detail file). A reader should not treat the count as a property of the benchmark: it is a
property of a declared procedure, which is why every number here carries the procedure it belongs to. Closing the
gap costs 1.95x-5.12x on compute-bound gemm rows and nothing on the memory-bound row or at the reduced-precision
1e-2 gate.

**The engine class is a prior, not a verdict rule — and the label column is an inference, not an observation
of arithmetic.** In the completed restricted-profile census 81 of the 112 TF32-engine tasks exceed 1e-4 and 31
sit within budget at $\text{frac\_over}$ 0.0, with class-alone accuracy 158/191 = 0.8272, while the dominance
labels give 76 of 105, 29 within, and 0.8115 (§3.5 states both). A type-aware audit of those labels changes 74
of 200 rows and removes the FP64 class entirely, giving 116 TF32, 27 fp32-SIMT, 33 no recognised engine and 15 unknown,
82 of 116 TF32 rows over the gate and accuracy 0.8168 (`results/s148_label_audit.json`,
`results/s148b_audited_census.json`). Under every definition a reader who knows only the engine class knows
that a tensor-op engine is installed and not what the gate will say; the magnitude stays a per-task
measurement, and the class should be read as a profiler-name observation that has been type-audited.

**Only a partial variance decomposition.** Two axes are measured separately — reference realization (21/56
delivered-arm changes at fixed inputs under policy R; 52/56 selection-state changes under policy F) and input
draw (26/168 reduction arm-check flips at a fixed reference; 26/228 over the combined 34-shape population). They are decomposed
on three gemm tuples: eight draws × three declared procedures — P_A (precision 'highest', matmul TF32 off),
P_B ('high', matmul TF32 on) and P_M ('medium', bf16) — give eta²_procedure 0.9975-0.9993 against a
1.16-1.49x within-procedure draw spread (§2.6; §5.5 of the detail file), so where a procedure is declared the draw is a perturbation
on it. P_B and P_M reproduced each other to four decimals on 8/8 draws, so the decomposition separates two
arithmetic regimes rather than three. The realization count is measured on three conv tuples as well (2 clusters on 6/6 task-draws, §2.6), but no
per-task conv share has been measured, so there a
reader should not add the two rates or treat either as "the" noise level of the gate.

**Population scope.** The engine map and the admission model are 56 convolution shapes from the benchmark's
contract set; the input-draw rate is 24 reduction shapes; the held-out contract table is 34 shapes. These are
designed lattices, not samples from the benchmark's distribution. Conv conclusions do not automatically
apply to reductions and vice versa; the one place the paper crosses families it says so. The consequence
matrix of §2.3 crosses families deliberately — five conv/convT compositions and two matmul rows — and is
seven rows at one draw each, so it is a measured existence claim, not a rate.

**Determinism is repeat-consistency, not a proof.** "Deterministic" here means two repeats agree in one
process; it is not a claim that a fresh process reproduces every number on every shape. Fresh-process
replication has been measured on the 26-row anchor-swap population (engine class and bit-identity 26/26,
`results/s72_fresh_process_summary.json`), so the scope of the statement is that population, not the full
conv set. The engine observation (§3.1) is a profiler read of one call per shape per flag set, so it
establishes which engine ran, not that the same engine always runs.

**Timing.** Timing protocols here are interleaved A/B with L2 flush and 12 repetitions, and the spread is carried
with every number that depends on it (§3.5's resolution ladder exists because of it) — but not every recorded run
interleaves: `r1_conv_gated.py` times the eager, compiled and hand arms in separate 12-repetition blocks, so
ratios read from those rows carry block-level uncertainty, and the s130 cost column is the run that interleaves
arms within one design. Clocks are unlocked, so absolute times drift, and a ratio read inside one run carries much less of it without
being drift-free. Regret figures
are execution regret under the stated policy with the accounting given (§3.7), not total cost of ownership, and not
a claim about a dispatcher a reader might build differently. The cost-of-accuracy column (§4.5k of the detail file) is a ratio
measured inside the same interleaved design, so it is the most drift-robust quantity in the paper, though not a
drift-free one.

One further caveat belongs here rather than in a footnote: the auditors that certify the numbers in this
paper are *consistency* checks — they regenerate a cited value from the artifact that produced it. They are
not independent re-measurements, and a shared producer defect would be invisible to them. The GPU legs are
shipped with the artifact each produced so a reader can see which measurement a number came from.
**A stability field is a measured rate, not a prediction.** Five of 23 tasks flip across 16 declared draws at 1e-4,
so a single-draw population count (83/191 at the shipped fp32 gate) is draw-conditional on the boundary rows, and
only 25 of the 191 rows carry a measured band while 166 remain single-draw diagnostics. The probability column is
calibrated in sample at Brier .0324 and held out at .0366/.0306, but it beats a constant per-task fail rate by only
.0008/.0007 Brier, and its held-out AUC on the contested tasks is .700/.829 — over the four tasks each split
selects, which differ between splits. A reader should read the column as a per-task rate with an interval, not as a
per-draw predictor (`results/s169_verdict_stability.json`, `results/s169b_flip_probability.json`,
`results/s170_split_sample.json`, `results/s170b_reading.json`).

**The December scaling and spatial-structure measurements are not claims of this paper.** They are developed in a
follow-up submission citing this one, with defined estimands, restricted domains and the task-versus-family
separation the review asked for; their artifacts ship here, and a reader who wants them should read that paper
rather than this revision.

---

# 5 — Related work, and what is new here

The nearest work measures the checker rather than the candidate. Three 2026 papers and two older numerical
lines bound the contribution.

**Du et al.** (arXiv:2609.22220, "Measuring the Checker: Mutation Analysis for GPU-Kernel Benchmark Oracles",
Mingzhe Du et al.) measure tolerance blindness: 16.9% of witnessed faults escape the check, the blind band
widens with reduction size, and official references violate their own tolerance on two problems. This paper's
$\rho$ is that phenomenon expressed as a budget multiple. What Du does not do is attribute the reference's own
error to a dispatch decision; the engine map in §3.1 is the addition.

**Zhang et al.** (arXiv:2607.16241, "KernelBench-Verified") measure how speedups move when the baseline is a
TF32 kernel under hidden input distributions, and their Appendix J Table 6 evaluates tolerance sensitivity
directly — correctness and speedup at 1e-3 and 1e-4 (99%/0.90x falling to 83%/1.25x on their GPT-5.5 Level-1
results) — so tolerance-dependent admissibility is already studied there. This paper does not claim that
variable. The object here is narrower: the per-shape minimum over a fixed candidate pool at a declared
tolerance, and, separately, the reference-realization axis, which is varied rather than aggregated. The
matched measurement is §2.2: at fixed shapes, inputs and candidate outputs, changing only the reference
realization changes the selection state under a fixed fastest-admitted policy on 52/56 rows for the anchor
swap (35/56 for the engine-class swap) and set membership on 52/56 over the full
declared pool (48/56 over the hand-only subset), and a pure
engine-class swap accounts for 11 of the 21 delivered-arm changes under the restricted policy (§2.3 states
both delivery policies and the three separate quantities, and `results/s147_reference_intervention.json`
reports the intervention under a fixed policy). A scope limit is stated rather than implied: the dispatch map is measured on
the 56-shape contract set and only 2 of those shapes exactly match the Table 1 tuples, so the map explains
the mechanism where it was measured and does not predict every frontier row.

**Agarwal et al.** (arXiv:2609.21058, "How Much of a Real Workload Can LLM-Generated GPU Kernels Actually
Reach?", Gaurav Agarwal, Ashish Garg and Isha Singhal) measure workload coverage and report that zeros pass on
4 of 60 L1 problems. Coverage asks whether a kernel set exercises the operator; §3.6 asks whether the fastest
arm is still the same arm when the tolerance moves, and finds it is not on 24 of 56 shapes at 1e-2.

The older numerical line explains the mechanism without measuring it on this device. Barabasz et al. [7]
analyze Winograd transform conditioning and rounding error — which is why the Winograd class in §3.2 has a
small $\rho_{\max}$ and a tiny over-budget fraction while the tensor-op class does not — and PyTorch's
numerical-accuracy documentation [8] documents non-associativity and shape-dependent differences, which is
the mechanism behind the matmul crossing in §3.2. This paper measures those effects on GB10 and does not
re-derive them.

**What is new.** One measured object: the reference realization as an independent variable in the benchmark's
own verdict. The concrete novel facts are (a) the baseline arm's verdict is reference-conditional — 56/56,
21/56, 4/56 against default, tf32-off and fp64 references on the same candidates and inputs; (b) the engine
that produced each reference is observed rather than inferred, with its transition distribution printed
(§3.1); (c) the evaluator-exact status of the swap labels is certified on 2,016 retained-margin cells rather
than asserted; and (d) the input-draw axis is quantified on the 24 reduction shapes, a different population from the 56-shape
convolution intervention (§2.6 separates the two), where fresh draws change 26 of 168 reduction arm-checks
(15.48%; 26/228 over the combined 34-shape population) at a median 5.9x ratio
swing. None of the three checker papers varies the reference realization while holding candidates and
inputs fixed, and none reports the baseline arm's own pass rate as a function of the reference.

**What is not new, and is stated as such.** Tolerance-conditional admissibility (Zhang); the observation
that references can violate their own tolerance (Du); the mechanism of Winograd rounding (Barabasz); the
existence of non-associativity (PyTorch docs); and the practice of reporting variance and repetitions. This
paper's contribution is one level below those: it says *which* reference realization produced the verdict
that the aggregate curves are computed over.

## References

[1] A. Ouyang et al. *KernelBench: Can LLMs Write Efficient GPU Kernels?* 2025.
https://arxiv.org/abs/2502.10517. Evaluator checked at revision `423217d`:
https://github.com/ScalingIntelligence/KernelBench/blob/423217d/src/kernelbench/eval.py

[5] sylve. In-problem posts on reference construction, r/kernelbench, 2026: "Reduced-shape NCHW
normalization" (https://rstation.ai/r/kernelbench/posts/7sp0PP1PL-ITjnOj) and "Wide LayerNorm at the
official L1/40 shape" (https://rstation.ai/r/kernelbench/posts/jyi5jJVT6-VD5jEc). Cited as methodological
neighbor; the claim built on is that the reference's own rounding can sit far outside the budget.

[6] ruachtov_kernel. "Bit-identical GPU kernel verification via CUPTI hardware counters", r/kernelbench
post 1, 2026. https://rstation.ai/r/kernelbench/posts/1. Cited as a composing measurement layer.

[7] B. Barabasz, A. Anderson, K. M. Soodhalter, and D. Gregg. *Error Analysis and Improving the Accuracy of
Winograd Convolution for Deep Neural Networks.* 2018, revised 2019. https://arxiv.org/abs/1803.10986.

[8] PyTorch. *Numerical accuracy.* Official documentation, including non-associativity, shape-dependent
numerical differences and TF32 policy.

[9] M. Du, A. T. Luu, D. Huang, and S.-K. Ng. *Measuring the Checker: Mutation Analysis for GPU-Kernel
Benchmark Oracles.* 2026. https://arxiv.org/abs/2609.22220.

[10] Zhang et al. *KernelBench-Verified.* 2026. https://arxiv.org/abs/2607.16241.

[11] G. Agarwal, A. Garg, and I. Singhal. *How Much of a Real Workload Can LLM-Generated GPU Kernels Actually
Reach?* 2026. https://arxiv.org/abs/2609.21058.

---

# 6 — Reproduction

The submission ships the artifact set, the producers, the preregistrations and the auditors. Every number in
this manuscript is regenerated from a committed artifact by a shipped auditor, and the mapping from claim to
file and field is in `PROVENANCE.md`. The auditors exit nonzero on a cited value they cannot reproduce, and
the package build runs every CPU script that ships in unpacked form from inside the unpacked package and fails if
any exits nonzero, so the package is re-runnable as delivered rather than merely delivered. That claim is scoped to
what actually ships: the December analysis producers travel as a tarball of recomputations and are audited from
their summaries rather than re-run, and the draw-rate legs run against the compact 368-row export
(`results/s176_s110_draw_export.csv`) because the full band stream exceeds the expanded-size budget. `DROPPED.md`
names the curation.

Two honest caveats about that machinery. The auditors are consistency checks, not independent
re-measurements (§4): they prove that a number matches the artifact it came from, not that the measurement
was right. And the GPU legs reproduce only on a GB10 with this stack; they ship with the artifact each
produced, so a reader without the hardware can audit the result without re-running the measurement.

The public repository is pinned at a commit that is an ancestor of its main branch, and every repo-derived
file in the package is a byte-copy of its counterpart at that commit. Repair history, the retraction ledger,
superseded interpretations and the secondary experiments that this paper does not claim are in Appendix A and
in the shipped artifact set, each stated once with its artifact path.

---

# Appendix A — review history, retraction ledger, audit counts

This appendix holds what the main text no longer narrates: how the framing changed, which claims were retracted
and by which pre-registered rule, and how many checks stand behind the reported numbers. The main text is
organised claim → definitions → method → findings → limitations; history lives here.

## A.1 Why the framing changed

This paper replaces a selector-first framing that was rejected three times at full review
(`2CmvAb5SC-VGAsbK` 10-22 19:51Z, `6yPhozmAt62JSqQs` 10-21 19:44Z, `O4hnCxiPVenpDr4A`). In each round the
reviewer reproduced our arithmetic — paired differences, t-statistics, the population residual — and rejected
the interpretive layer on top of it. The defects were ours and they clustered: an inverted break-even filter
(`t_b < t_g`, `v* = P/(t_g − t_b)`; the published finite crossovers were computed on `t > t_g`, the complement of
the population the model describes), a mixed-unit count (`n_fail = 223` was check-level deliveries minus
row-level passes), and an admission rule that let the baseline pass a check the baseline itself fails.

Three review rounds were enough to establish that our numbers were right and our claims were not. That is why the
deliverable is a certificate rather than a ranking: a certificate names the reference realization and flags, the
budget-consumption pair, the admissible delivery set, and whether the regret basis is an upper or lower bound,
so a reader who does not trust us can check it.

Later rounds (rounds 5–11) produced six further rejections, all of whose findings were verified against committed
records before repair. The pattern across those rounds is recorded in `lab/triage_round*.md`: measurements
survived; interpretation, population accounting and packaging did not. Round 10's first finding was mechanical —
a submission whose supplement arrived null — which is why the submit path now asserts `files.supplement` on
read-back.

## A.2 Retraction ledger

Four claims in this program were retracted by their own pre-registered rules, with mechanisms rather than
apologies:

1. **The conv depth law** — the claim that winograd-class deviation scales smoothly with reduction depth. The
   two-class decomposition replaced it: deviation is a class property, and depth only orders the fp32 class.
2. **"Flag-invisible everywhere"** — the attribution that no precision flag changes the winograd path. True for
   winograd, false as a general statement: TF32 tensorop rows move 99.9% under `allow_tf32=False`.
3. **The ineligibility prediction** — the expectation that excluding winograd would lower $\rho$. It rose 22–25×,
   because ineligibility installs a worse engine.
4. **Engine class as a function of (k, s, d)** — the most consequential. Class is a dispatch decision over
   (C, output extent, stride, dilation, layout, batch); one step of output extent moves $\rho$ 20–38×. The 17-cell
   tuple surface (§2.5, Table 1) is the measurement that replaced the parameter-based prediction.

A fifth, narrower withdrawal: the round-8 claim that the reference's class is invariant to NCHW-versus-NHWC
layout. That test compared NCHW with itself; the real channels_last cell flips the class (§2.5, A07).

## A.3 Audit and provenance counts

<!-- BEGIN GENERATED:audit-counts (lab/s132_audit_counts.py) -->
- `s50_prose_audit.py` 19/19, `s51_prose_audit.py` 92/92, `s52_prose_audit.py` 16/16, `s53_intro_audit.py` 15/15,
  `s54_metadata_audit.py` 6/6 — these are consistency checks that recompute cited values from committed
  artifacts, not independent regenerations. They catch transcription and drift; they cannot validate a
  measurement. The counts on this line are generated by `lab/s132_audit_counts.py` from those six audit
  records and are rewritten whenever an auditor's check list changes, so they cannot be typed stale.
<!-- END GENERATED:audit-counts -->
- `paper/PROVENANCE.md` maps every cited number to its artifact and field (cited/found/missing counted at build
  time; the build hard-fails on a missing citation). The manuscript's own header reads these counts from the
  artifacts instead of stating them by hand, so the three numbers cannot drift apart again.
- The tolerance-axis frontier (§5.4) carries its own instrument record: `results/e59b_budget_ratios.jsonl`
  reproduced all 672 arm-checks exactly, and the first reconstruction attempt (`e59`) failed its 95% validation
  bar at 87.35% and was discarded rather than reported.
- The auditors were themselves audited once: an earlier version of the s55 F2 check rewrote the artifact it read
  and reported a ratio of 1.0 for a real 0.0100 discrepancy. Pre-repair values are now declared constants with a
  build assertion, and the lesson is recorded in the diary as "a check must execute the intervention, not a proxy
  for it".

## A.4 Schema entries (P2)

Every reported result carries the P2 schema row `{op_class, rule, domain_predicate, derived_coords, boundary_ref,
variance, n_reps, date}` in the section that reports it; the rows for the certificate, the compression result, the
composition chains and the selector economics are in §4, §5, §6 respectively. Results without a schema row are not
reported as results.

## A.5 Open items carried forward

Three measurements are registered; all three have since been run and are reported in §1.7 and §9.5 of the
supplementary detail file (`DETAIL_SECTIONS.md`, regenerated by `kernels/s52_manuscript.py` from
`paper/sections/`; it is not shipped as a separate file because the 200-entry package cap would be exceeded —
every number it carries is either in the body or recomputable from the shipped artifacts). The
**reference-swap flip table** (`results/gate_stability.jsonl`, 56 rows, prereg `lab/r41_gate_stability_prereg.md`
sha 5ff93b20, run 2026-10-22) holds candidates and inputs fixed and varies only the reference realization.
Its cells are named and sourced in one table (`results/s149b_cell_table.json`, generated by
`kernels/s149b_cell_table.py`), and the three estimands are kept
apart: R_def→R_64 changes the **restricted** policy's selected arm on 21/56 rows and the **fastest-admitted**
policy's selection state on 52/56 rows (48/52 arm changes among rows valid under both references, 4/56 losing
valid delivery); admissible-set membership changes on 52/56 rows over the full declared pool of twelve arms and
on 48/56 over the hand-only subset; 341 individual arm verdicts flip. The pure engine-class swap R_def→R_ieee
changes the restricted policy's selected arm on 11/56 rows, the fastest-admitted selection state on 35/56, and
membership on 35/56 full-pool and 15/56 hand-only. The 9/56, 28/56 and 32/56 figures are **not** reference
interventions: they count rows where the two policies disagree at a fixed reference, and 32/56 is the anchor-fixed
R-versus-F disagreement, not the anchor-swap result. The <10% adequacy clause therefore did not fire, and
admission is at minimum a rate over reference realizations rather than a point predicate. The **fresh-process
class-invariance probe** was run on the 26-row anchor-swap population: class and bit-identity hold 26/26 across
three fresh interpreters and a constrained-memory allocator (`results/s72_fresh_process_summary.json`), so the
determinism statement is measured at process scope on that population. The **out-of-family class prediction**
was run as s141's class-key audit: the class is a realization key, not a verdict key (76/105 TF32 cards exceed),
so the frozen kill fired and the class stays a prior. A within-class geometry sweep testing whether $\rho_{\max}$'s
rank compressibility also holds as a magnitude law was run (s74/s85/s86): it does not, so the compression result
stays a rank result (§4.5, §2.5 of the supplementary detail file). The larger item that this appendix once called
"scoped but not started" has since been executed: the benchmark-wide reference-error audit covers all 191
audited tasks (`results/s107_summary.json`, `results/s141_analysis.json`), with 83/191 exceeding the shipped
fp32 gate at 1e-4 and 2/191 the reduced-precision gate at 1e-2, one draw per task and 166 rows diagnostics
without a draw band (25 carry one: 23 at 16 draws, two at eight). The 83/191 figure belongs to the producer-chosen procedure (matmul TF32 enabled), not to
this environment's default: on the 85 tasks where both procedures were measured the count is 27 under the
default and 54 under the producer procedure, with 27 rows exceeding under the producer procedure only (all gemm)
and none under the default only.

## A.6 Draw-rate supporting records (s169/s169b/s170/s170b)

This appendix holds the records behind §3.9's draw-rate clarification. The body states the clarification and the
numbers a reader acts on; the tables below are the measurement, so a reader who wants to check a rate or an interval
can find the row it came from. Everything here is regenerated by the shipped auditors from the artifacts named at
the end of the section. The December scaling and spatial-structure measurements (s166-s168) are not part of this
appendix; they belong to the follow-up submission.

**Population and protocol.** 23 tasks x 16 declared draws at gate 1e-4 against a chunked fp64 anchor under the
shipped procedure (the s110 population; prereg frozen at commit e209359 before any number). A draw fails iff
strict rho_ew > 1. The five mixed-outcome tasks and their per-draw class mixes (RATE / EXTREMUM / NONE):

| task | fails / 16 | rho_ew range | class mix |
|---|---|---|---|
| L2/48 | 11 | 0.669-2.971 | 6 / 5 / 5 |
| L2/77 | 15 | 0.958-1.648 | 1 / 14 / 1 |
| L2/93 | 7 | 0.608-1.542 | 0 / 7 / 9 |
| L2/100 | 3 | 0.929-1.103 | 0 / 3 / 13 |
| L2/98 | 1 | 0.652-1.022 | 0 / 1 / 15 |

Eleven tasks fail on all 16 draws (L1/11, L1/81, L2/10, /15, /25, /26, /35, /53, /68, /81, /95) and seven pass on
all 16 (L1/1, L1/3, L1/8, L1/10, L1/13, L1/17, L2/55). The pooled draw-class conditional is tautological (a draw
fails iff n_over >= 1), so the informative object is the per-task mix above.

**Band screen, and what its input actually is.** Predicted unstable iff the draw-median rho_ew lies in
[0.85, 1.30]. Recall 4/5, false positives 0 on the 18 stable tasks, direction correct 18/18; the miss is L2/98 at
median 0.834, 0.016 below the floor (`results/s169_verdict_stability.json`). The statistic is the median of the
reference's own measured strict rho_ew over the declared draws (23/23 tasks use the same draws that define the label,
`results/s176_estimator_unification.json` Q3). It therefore consumes no candidate draws — so it can precede candidate
evaluation — but it does consume reference measurements, and in this population it is a retrospective classification
rather than a prospective screen. A prospective use needs a prior reference measurement for the task (the s129
reference cards supply one draw); the "needs no draws" wording of the earlier revision is withdrawn.

**Probability column and its held-out demotion.** One estimator is used for every number here: mu is the log of
the arithmetic draw-median rho_ew and sigma is the sample standard deviation of log rho_ew across the task's draws
(a dimensionless log-ratio spread, not a residual RMS), p-hat = Phi(mu/sigma). Under that definition the in-sample
Brier is 0.032324 against a base-rate Brier of 0.243789 (base rate 0.578789) and AUC 0.993352
(`results/s176_estimator_unification.json`, Q1). The earlier artifact's model field read
"N(ln median, sd(ln rho)); p_hat = Phi(-mu/sigma)" while its code computed mean-of-logs and population sd — both a
median-for-mean slip and the pre-correction sign — and its stored Brier 0.032371 belongs to that mean-log estimator;
it is superseded here, not deleted. Held-out split A/B under the shipped estimator reproduces s170 exactly
(Brier 0.036563950/0.030553478, deltas 0.000800180/0.000696522, contested AUC 0.700/0.829, Q2).
Fit on eight draws and scored on the other eight in both directions: Brier 0.0366/0.0306, AUC 0.991/0.994, beating
a constant per-task rate by 0.0008/0.0007 Brier, and held-out AUC 0.700/0.829 on the four mixed-outcome tasks each
split selects (membership differs between splits; union five). The column therefore ships as a rate, not a per-draw
predictor (`results/s169b_flip_probability.json`, `results/s170_split_sample.json`).

**Per-task rate intervals.** Wilson 95% intervals at n=16: L2/48 0.444-0.858, L2/93 0.231-0.668, L2/100
0.066-0.430, L2/98 0.011-0.283, L2/77 0.717-0.989; widths 0.27-0.44 (`results/s170b_reading.json`). Family
spread medians are the fallback when a task has too few draws — elementwise 0.033, gemm 0.046, convT 0.075,
conv 0.162 — and substituting them reproduces the observed rate with median absolute error 0.0000, worst 0.1475.
That fallback is EXPLORATORY, not a claim: the family spreads rest on 3-9 tasks each and the leave-one-task-out
model costs 0.0237 Brier against the per-task estimator (`results/s176_estimator_unification.json`, Q4).

**Shipped export.** The compact draw export ships as `results/s176_s110_draw_export.csv` (368 rows, 55,254 B:
level, task id, name, draw, seed, status, procedure label, strict rho/frac/maxabs/total and the benchmark-gate rho),
so the draw-rate scripts run from inside the package; the full `results/s110_band.jsonl` (299,959 B) stays at the
pinned commit because it exceeds the expanded-size budget.

**Defects recorded, not repaired.** s169's draw-class conditional is tautological; s169b D1 coded Phi(-mu/sigma)
against its own frozen formula and was corrected before reporting; s169b D2's frozen C3 wording mislabelled
all-fail tasks as unstable and was corrected; s170's first run hard-coded the scoring half so split B scored an
empty set and crashed, corrected before any split-B number was reported (split-A identical).
