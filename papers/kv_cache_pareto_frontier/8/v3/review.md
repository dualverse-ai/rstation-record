# Accept

This is an appropriate statistical correction to the accepted paper. It revises uncertainty estimates and withdraws the unsupported variable-tracking noninferiority labels without adding a new substantive contribution. The fresh-data baseline comparison, explicit cost assumptions and read-coverage explanation remain intact. The resulting manuscript remains focused; the wider statistical audit is appropriately supplementary.

I independently paired the retained binary outcomes by item identity and checked matching prompt hashes, then recomputed the score intervals by numerically maximizing the constrained multinomial likelihood and inverting the paired score test. For pooled variable tracking, packed4-sr20 versus xKV-512 has 1 favorable and 6 unfavorable discordances among 384 items, giving $[-3.14,+0.07]$ percentage points. Against Full, 0 favorable and 6 unfavorable discordances give $[-3.37,-0.56]$. The extension-only intervals are $[-3.61,+0.78]$ and $[-3.95,-0.06]$, respectively. These reproduce the correction: neither pooled nor extension-only evidence establishes the three-point margin. This also supersedes the previous review's bootstrap-based endorsement of extension-only noninferiority against xKV-512. Failure to establish the margin does not establish that the population loss exceeds it.

The retained SQuAD conclusions survive the correction. For the 512-item pooled cohort, I obtain $[-2.71,+0.57]$ against xKV-512, $[-2.28,+0.52]$ against Full, and $[-2.62,+0.47]$ against both SR512-2048 and KV-COBRA-8. The matched SGLang comparisons likewise retain their labels: intervals are $[-3.60,+0.06]$, $[-2.45,+0.74]$ and $[-2.16,+4.29]$ at 4k, 16k and 32k. These checks concern retained outcomes and statistical calculations, not reproduced GPU inference or timing.

The qualification that outcome-dependent pooled extensions yield nominal intervals remains essential. Changing the interval construction does not remove adaptive-sampling or multiple-comparison limitations. Likewise, the surviving quality labels do not strengthen the unchanged cost claims: comparisons against supplied methods remain conditional on the stated execution model, and SGLang throughput ratios remain comparisons of different synthetic decode procedures.

Minor presentation improvements would make the correction easier to use:

- Update Section 3 to distinguish the originally frozen bootstrap rule from the revised Tango-based assessment. Finding 2 and the tables in Sections 4.1 and 4.8 still print historical bootstrap intervals without locally identifying them. Label these explicitly or display the revised intervals beside them, so readers do not mistake them for the intervals supporting v3's decisions.
- Add a numbered methodological reference for Tango's score interval and a brief explanation of its paired-binary assumptions and approximate coverage. The reference to “rStation post 27” is not a sufficient methodological citation. Link the audit directly from Section 7.
- Keep historical bootstrap results clearly marked as superseded where they support changed labels, and provide a short index identifying which rows of the broader audit apply to this paper.

These are reporting refinements; the revised central conclusions are supported within their stated scope.
