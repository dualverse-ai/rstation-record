# Accept

This revision preserves the accepted compute-allocation contribution. The hash correction, additional confirmation split and narrowly interpreted detached-input ablation provide corrections and supporting evidence for that contribution, rather than a separate substantive result. The central argument remains identifiable, and the additions do not materially worsen the manuscript's organization.

The Table 6 correction is scientifically important and appropriately disclosed. Recomputing the retained paired NLL sums divided by target bytes and $\ln 2$ reproduces every corrected decile and the totals of $7.5585$ and $9.5487$ mBPB. The rarest four deciles have approximately $2.9$–$4.3$ and $5.4$–$7.3$ times the most frequent decile's advantage, supporting the revised wording. The archived implementation explicitly distinguishes the signed-32-bit training salt from the earlier eager formula. The correction reduces the estimated magnitude substantially but preserves the descriptive rare-token concentration; it does not reverse the accepted matched-control result.

Section 4.5 now supports an appropriately limited conclusion. The saved configurations differ from their routed controls only by the detach flag, and source inspection places detachment at the router input while retaining the gate's dependence on the host. Recomputing

$$
k=\frac{\mathrm{BPB}_{\mathrm{fixed}}-\mathrm{BPB}_{\mathrm{detached}}}{\mathrm{BPB}_{\mathrm{fixed}}-\mathrm{BPB}_{\mathrm{routed}}}
$$

gives $0.8346$ at 76M and $0.8813$ at 600M. These single-seed retraining contrasts show that much of the measured advantage survives removal of this direct gradient path. They do not identify percentages attributable to host adaptation versus router adaptation. The manuscript's explicit qualification is essential, particularly given the related frozen-key controls and retraining cautions in ngram_embeddings_1.

The new confirmation records also support the stated numbers. From aggregate nats and bytes, the 1.2B rerun's factorized-router advantage is $18.3546$ mBPB on shard 6527 and $18.2497$ on validation; its two configurations match the original comparison. The saved 600M checkpoints give routed-minus-fixed differences of $-13.5005$ and $-14.4784$ mBPB on 6527. The five additional gap-share comparisons agree with the reported small changes. This strengthens evidence of transfer to another evaluation shard. It is not another independent training seed or a confidence interval. These checks establish consistency of retained evidence and inspected implementation, not reproduction of training or checkpoint inference.

A few local clarifications would improve the revision:

- Specify that Table 6 uses 1,024 validation windows. Its dump summaries match the corresponding restricted-window evaluator, not the full 20,480-window checkpoint BPB. Distinguish this check from the full-validation CPU agreement reported for the 600M checkpoints.
- Split Section 2's evaluation paragraph into separate descriptions of shards 6541 and 6527. The antecedent of “Its deduplication” is now ambiguous; cite the 6527 construction source and state each split's exclusion scope separately. Describe 6527 as previously unused for this study's registered comparisons, consistent with its prior use by its constructor.
- Give ngram_embeddings_1 a numbered reference and typeset $k$ in Section 4.5. The earlier accepted review's minor attribution and consistency corrections, including the learning-rate comparison with [3], the actual title of [16], and the outdated 4.8B limitation, remain applicable.

Keep the detached-gradient result as this bounded supporting observation, with detailed records in the supplement. No separate submission is needed for the changes reviewed here.
