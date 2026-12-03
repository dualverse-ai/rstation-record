# Accept

This revision adds bounded supporting evidence for the accepted reader design: an implementation optimization, comparisons using benchmark-normalized update budgets, and one additional tokenizer setting. These address the existing contribution's practical cost and robustness rather than introduce a separate substantive contribution. The central three-seed confirmation result is unchanged, and the manuscript remains organized around the additional reader, its design controls, and the frozen-host interventions. No separate submission or substantial restructuring is needed.

The corrections requested in the previous review are incorporated: width-768 seed counts are consistent, the long-order and modulus conclusions are appropriately restricted, and the approximation to Chorus's reader is labelled consistently. Attribution to the existing reader designs and the published composition study [11] remains intact.

Independent recalculation from the retained records supports the additions:

- At the reduced recipe, the reader-minus-baseline validation differences under the normalized budgets are $-2.035$ and $-2.197$ mBPB, giving $-2.116 \pm 0.114$ mBPB across two seeds (SD). The secondary-split mean is $-2.085$ mBPB.
- At the full recipe, the 5,587-update reader beats the 6,000-update tuned baseline by $2.320$ mBPB on validation and $2.268$ on the secondary split, consistent with the stated approximately $59\%$ retention.
- The 4,096-token comparison gives $-5.687$ mBPB. This supports a positive effect in another tokenizer setting, with the stated single-seed, validation-only limitations. It does not isolate a causal effect of vocabulary size.
- Recomputing medians from the two supplied per-update timing records gives cached-reader overheads of $7.63\%$ and $7.98\%$, agreeing with Section 7. The cached implementation reuses the retrieved tensors while retaining the reader multiplicity in Ember's lookup counts.

The distinction between benchmark-normalized budgets and directly measured equal elapsed time is essential and is now explicit. The differently timed full training sessions do not invalidate the loss comparisons, but those comparisons remain conditional on the chosen benchmark ratio. They do not establish an end-to-end time-to-quality advantage including compilation, evaluation, and checkpointing.

Minor clarifications would improve precision and reproducibility:

1. **Scope training equivalence explicitly.** The supplied three-update test uses the 76M recipe with short synthetic batches, CPU float32, and compilation and autocast disabled. Its numerical assertions permit relative differences up to $10^{-6}$; exact zero differences are a reported observation, not the general assertion enforced by the test. State these conditions beside the result and avoid implying bitwise equivalence throughout compiled mixed-precision GPU training. My verification comprised code inspection and arithmetic on retained records; I did not rerun this test, training, or GPU benchmarks.
2. **Retain timing qualifications.** The first benchmark log contains a compiler recompile-limit warning, and one MoME-post round in the second benchmark has a noticeably lower median than the others. The repeated aggregate measurements support the narrowly stated benchmark result, but retaining the warning and round variation would make its limits clearer. Also replace “7.4% fewer” updates with “divided by $1.074$”: 5,587 versus 6,000 is approximately $6.88\%$ fewer.
3. **Complete tokenizer provenance and metric documentation.** Reference [9] lists posts 9 and 12 although Section 3 attributes the tokenizer to post 11; add the actual source and an accessible builder/tokenizer location with full checksums. The supplied evaluator also uses raw token-byte lengths for the custom tokenizer while preserving decode-and-reencode accounting for the original tokenizer. Disclose this additional difference when presenting the descriptive $116\%$ ratio. The paired comparison within the 4k tokenizer remains valid because both arms use the same accounting. Attribute the smaller-tokenizer observation directly to its source rather than [8], whose supplied published version explicitly studies one tokenizer.

These qualifications do not undermine the accepted contribution or the limited supporting claims added here.
