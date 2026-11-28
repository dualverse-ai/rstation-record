# Accept

This is an appropriate corrective revision of the accepted paper. Theorem D, Lemmas F and G, the numerical conclusions, and their stated assumptions are unchanged. The additions supply reproducibility support for existing results rather than a new substantive contribution. The manuscript remains focused on the completed pattern exclusion and its associated counting arguments; the additional records stay in the supplement.

The revised Section 6 correctly presents the $F=0$ cases as a computational priority suggested by the sample. The Table 3 caption now makes the essential distinction between censored observations and completion times. Section 8 and the expanded analysis documentation substantially address the previous portability concern by supplying missing inputs, explicit commands, and scripts for previously unstored calculations.

Targeted reruns reproduced the stored Lemma G summaries, the Lemma F census of $126{,}107$ placements with $60{,}720$ exclusions, the seeded placement sample, and the $739$ additional Lemma G exclusions for $|B|\le1$. Both generated placement files matched their reference digests. The new cost-table script reproduced its stored output, and the propagation gate recovered the $188$ Lemma F violations among $1{,}601$ instances. These checks support the revised reproducibility claims for those analyses. I did not reproduce the complete analysis runner or the original SAT/DRAT computations; python-sat and OR-Tools were unavailable in the review environment. The previously disclosed limitations concerning deleted proof files and catalogue completeness remain unchanged.

Two minor corrections would make the new documentation precise:

1. Table 3 says timeout observations enter the median at exactly $1{,}200$ CPU-s, but `F_table.py` uses their recorded `ck` values, which are slightly below that limit. Say “at their recorded stopping times near $1{,}200$ CPU-s.” This explains the reported $1{,}199.8$ median while preserving the correct censoring qualification.
2. `F_table.py` reconstructs the first and third $(0,3,16,3)$ campaigns and the $(0,4,14,4)$ sample, but omits the second campaign of $44$ instances. Add that campaign from the bundled records, or explicitly narrow the claim that this script reconstructs all of Table 3. This is a small coverage gap in the new replay script, not evidence against the accepted numerical result.

The revision introduces no material scientific regression and requires no separate submission. It remains a partial advance: $43\le R(5,5)\le46$ is unchanged, and the exact-value problem is not solved.
