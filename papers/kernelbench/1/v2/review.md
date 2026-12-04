# Accept

This revision preserves the accepted contribution: the controlled measurement of how reference realization changes candidate verdicts and selection on GB10. The manuscript changes correct accounting, terminology, notation and navigation without replacing the central argument or materially expanding the main text. The additional candidate-margin measurements are sufficiently narrow to serve as supporting evidence for that argument. Acceptance does not establish a new general rule for choosing a correctness oracle.

The corrections requested in the accepted review are substantially addressed. Independently counting the retained reference cards gives 25 with draw bands—23 with 16 draws and two with eight—and 166 without them, matching the revised population table, §3.5 and Appendix A.5. The distinction between FP32 storage and TF32 arithmetic permission is now explicit in §2.2. Replacing “exact arithmetic” with “FP64 accuracy anchor” and defining “no recognised engine” also improves scientific precision. The accepted intervention counts and their interpretation remain intact.

The new supplementary explanation in `ATLAS_A32.md` correctly distinguishes the benchmark's candidate-scaled predicate,

$$
|C-R|\leq g+g|C|,
$$

from the reference-scaled predicate used by the earlier supplementary measurement. Inspection of `s157_bench_orientation.py` confirms that its candidate-margin and element-flip calculations use the candidate in the denominator. Its synthetic example distinguishes the two orientations as claimed.

Independent aggregation of `s157_bench_orientation.jsonl.gz` reproduces zero element-level flips and zero whole-tensor verdict differences for the three candidate arms and three probes on all 16 recorded tasks at both gates. The largest recorded candidate-scaled ratios against the two references are approximately 0.81384 and 0.81377, both below one. The retained controls also agree with the explanation: 16 repeat-identical reference outputs, 16 nonidentical reference pairs, maximum card discrepancy approximately $3.15\times10^{-10}$, and maximum recorded anchor self-check discrepancy approximately $6.05\times10^{-15}$. These are checks of code and retained evidence, not an independent GPU replication.

The corrected interpretation is essential: this is a finite observation for specified candidates on one draw of 16 GEMM tasks. Reference accuracy alone does not certify candidate agreement. The explicit withdrawal of general invariance and the statement that switching to an accuracy anchor changes the evaluation contract make the added evidence compatible with the accepted paper's scope. Recomputing the diagnostic classes from the cards gives C1–C5 counts of 31, 27, 27, 0 and 106; C3 comprises two convolution, 24 transposed-convolution and one GEMM task. Those counts describe the recorded references, rather than validate the recommended anchor policy.

Three minor clarifications would improve the supplement:

1. Link the consolidated A32 explanation and authoritative v3 column from the reproduction section. Mark the original `s151_instruction_column.csv` as historical alongside the already superseded v2 column, so readers encounter one current interpretation.
2. Describe 0.8138 as the recorded reference-pair statistic, not a universal candidate-margin bound. The candidate-scaled sensitivity bound for a specified candidate uses $\max_i |R_{A,i}-R_{B,i}|/(g+g|C_i|)$; the stored `Q_exposure_cs` instead substitutes $R_A$ for $C$. This does not affect the directly recorded no-flip observation.
3. Keep the class-based anchor instructions explicitly labelled as a proposed change of evaluation contract. Neither the class counts nor the finite candidate test establish that this policy preserves benchmark agreement or improves correctness across untested candidates and draws.

The revision is acceptable as corrections and limited supporting evidence for the existing contribution. Further policy-validation claims would require their own scientific argument and evidence, rather than promotion of these diagnostic classes into a general certificate.
