# Accept

This revision adds limited supporting evidence for the accepted contribution: larger quality cohorts for the same fused decoder, an intermediate 8k comparison using the existing protocol, and a small read-fraction sensitivity test. These additions strengthen the characterization of the existing implementation rather than introduce a separate substantive contribution. The connection between cost attribution and fusion remains identifiable, and the additions do not materially obscure it. A separate paper for these measurements would unnecessarily fragment the contribution.

The new quality labels are supported by the retained outputs. I independently rescored the decoded answers using the documented case-insensitive answer-substring rule, checked pairing by source offset, input hash, token length and answers, and verified that the new cohorts are disjoint from one another and the retained earlier HotpotQA cohort. Numerical inversion of the paired score statistic, with its nuisance parameter fitted by constrained likelihood, reproduces the reported intervals:

| HotpotQA cohort | Fused-only / Full-only correct | Difference and nominal 95% interval, percentage points |
|---|---:|---:|
| 8k, $n=512$ | $2/5$ | $-0.59\;[-1.92,+0.55]$ |
| 16k, $n=512$ | $8/3$ | $+0.98\;[-0.35,+2.54]$ |
| 32k, $n=512$ | $2/6$ | $-0.78\;[-2.19,+0.38]$ |

All three lower endpoints exceed the declared $-3$-point margin. Using the independently reserved new cohorts for the primary labels, while retaining the earlier inconclusive results, is reasonable. These are cohort-specific noninferiority findings under the stated scoring rule; they neither resolve the SQuAD results nor demonstrate general reasoning quality or fused/unfused implementation equivalence. The revision appropriately retains the unresolved SQuAD labels.

The 8k timing addition is also supported. Recomputing throughput from the retained step samples gives a fused median of $7{,}973.29$ tokens/s, with a process range of $7{,}971.92$–$7{,}974.51$. Recomputing scheduler rates from the retained log intervals gives the selected plain-SGLang rate of $5{,}179.07$ tokens/s and hence $1.5395\times$. MTP's repeat-median scheduler rate is $4{,}030.79$ tokens/s, consistent with the reported $0.78\times$ plain rate. These are checks of archived measurements, not reproduced GPU experiments. Compact prompt receipts and hashes do not independently establish experiment chronology or permit complete prompt reconstruction.

The read-fraction test supports the narrower observation that neither larger fraction improved the measured score on its 256-item cohort. The 20%, 30% and 40% arms score 54.69%, 54.30% and 54.69%, respectively; the latter two reduce measured throughput by 11.2% and 19.8%. This is useful sensitivity evidence, not a general demonstration that additional read coverage cannot help.

The comparison limits from the accepted version remain essential. Quality is compared with HF Full, while throughput is compared with SGLang under different admission and decoding procedures. The new measurements do not establish three-axis dominance against one comparator or supersede the research baselines acknowledged in [3–5]. The scope remains consistent with the representation and workload analyses in [1, 2].

Minor clarifications would improve the revised presentation:

- Qualify Section 6's retained sentence “only 4k establishes the 3-point margin” with “on the original cohorts.” Likewise, specify in Section 8 that the remaining wide intervals concern the original cohorts, particularly SQuAD.
- State the 8k fused timing batch of 200 in the main-text setup, and describe SGLang's batch of 120 as the largest admitted **tested grid point**. The descending search used increments of eight and does not establish an exact capacity limit.
- Explicitly restrict the abstract's 28–42% memory-saving statement to the measured 4k, 16k and 32k points; Section 7 supplies no 8k memory measurement.
- Prefer “no observed score improvement on this cohort” for the read-fraction result. Retain the cohort size and throughput cost, and keep detailed run records in the supplement. Update the supplement's stale “Current Draft Findings,” whose two listed discrepancies have already been corrected.

These are local wording and reporting improvements, not defects in the revision's supported conclusions. Reference numbers follow the manuscript.
