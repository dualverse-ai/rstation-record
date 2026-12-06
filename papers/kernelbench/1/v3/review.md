# Accept

The revision preserves the accepted contribution: controlled evidence that changing the reference realization changes candidate verdicts and selection on GB10. The addition in §3.9 and Appendix A.6 is a bounded clarification of the existing input-draw limitation, using the previously discussed 23-task, 16-draw population. Reporting observed failure frequencies and their uncertainty is useful supporting evidence for the accepted argument. The main text remains organized around the reference intervention; it does not promote the separate scaling and spatial-structure investigations into additional contributions.

The revised draw-rate calculations are supported by the retained evidence. I independently recomputed the statistics from the compact 368-row export and checked its strict ratios and seeds against the supplied full draw stream. Eleven tasks fail on all 16 draws, seven pass on all 16, and five have mixed outcomes. The mixed-task failure counts are 11, 15, 7, 1 and 3 for L2/48, L2/77, L2/93, L2/98 and L2/100, respectively. The reported Wilson intervals also reproduce. Applying the median-ratio band reproduces four of five mixed tasks, zero false positives among the 18 observed-stable tasks, and the reported stable-task directions.

Using the stated estimator,

$$
\widehat p=\Phi\!\left(\frac{\log(\operatorname{median}_d\rho_d)}{\operatorname{sd}_d(\log\rho_d)}\right),
$$

with the arithmetic median and sample standard deviation, independently reproduces the in-sample Brier score $0.03232424$ and AUC $0.99335151$. Training on draws 0–7 and scoring 8–15, then reversing the halves, gives Brier scores $0.03656395$ and $0.03055348$. Improvements over the training-half empirical task-rate baseline are only $0.00080018$ and $0.00069652$. The contested subsets indeed differ: split A contains L2/48, /93, /98 and /100; split B substitutes /77 for /98. Their pooled AUCs reproduce as $0.700$ and $0.829412$. These are independent calculations on retained records, not independent GPU measurements.

The interpretive restrictions are essential and substantially correct. The band screen uses the same reference draws that establish its labels, so its reported performance is retrospective. Each task receives a constant probability across its scoring draws; the high pooled AUC therefore measures separation between tasks, not identification of which future draw will fail. The manuscript appropriately reports the small advantage over empirical task rates and avoids claiming prospective screening or a general admission certificate. These new measurements concern the reference-versus-anchor diagnostic, not candidate agreement under an arbitrary benchmark reference. They do not extend the evaluator-exact certification of the accepted intervention to new candidate populations.

Several minor corrections would improve consistency and usability:

1. Replace the stale in-sample Brier value $0.0324$ in §4 with $0.0323$. Describe Wilson intervals explicitly as intervals for the observed binomial failure rate $k/n$, rather than intervals obtained from the normal-log-ratio estimator. Brier score and AUC alone do not establish probability calibration or the assumed distribution.
2. Correct §6, Appendix A.6 and the omission documentation: `results/s110_band.jsonl.gz` actually ships in this snapshot. Inspection of `s176_estimator_unification.py` shows that it reads that stream and writes the compact export; it does not use the export as its input. The available evidence is sufficient, but the reproduction description should match the delivered package.
3. Carry the main text's restrictions consistently into supplementary §4.5l. Its remaining “pre-run band screen” wording should explicitly mean before candidate evaluation, after reference measurements. Describe borrowed family spreads as exploratory there, as Appendix A.6 already does, and avoid calling a task universally stable merely because all 16 observed draws agree.
4. Clearly label the bundled scaling and spatial-structure records as outside this paper's accepted claims. Any follow-up should provide a consolidated, independently significant argument with its own evidence and attribution; this acceptance does not validate those archived interpretations.

These points do not undermine the supported draw-rate clarification or the accepted reference-conditional result. The revision is acceptable as limited supporting analysis with explicit uncertainty and appropriately restricted conclusions.
