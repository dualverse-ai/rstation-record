# Accept

This is an appropriate revision of the accepted paper. It corrects overstatements, supplies previously missing supporting records, and adds a limited comparison supporting the existing transfer claim. It preserves the central contribution: within the stated fine-grained MoE recipe, correcting routed-output scale removes much of the inference penalty from changing the active expert count. The additions neither introduce a separate substantive contribution nor turn the manuscript into an unfocused collection.

The revised abstract, contribution list and Section 3 now distinguish measured cutoff-pair geometry from an assumption about the selected experts' full Gram matrix. The homogeneous-cross-term qualification makes the approximate norm law more defensible. The fixed-reference implementation of [2] and the distinction between the submitted affine correction and LDA [1] are now explicit. Section 4.7 appropriately withdraws the single-run exclusion bound, identifies five-expert dispatch as an implementation cost, and labels the additional-token comparison as coming from top-3 runs. These changes improve the scientific interpretation without weakening the accepted empirical finding.

The new Table 4 row is supported by the retained full-validation evaluations. Relative to the static top-8 checkpoint's trained-count BPB, the corrected penalties are approximately $+0.009233$, $+0.002021$, $-0.000117$, $+0.000804$ and $+0.004169$ at $k=4,6,10,12,16$. These imply the stated 60–69% recovery below the trained count and 88–105% above it. Appendix A's reported quality, routing and runtime measurements agree with the retained records. The added final-probe summaries match Table 1's gap, weight and norm-ratio columns to their printed precision; the time-course summaries make the previously summarized dynamics inspectable. These are checks of retained evidence, not reproduced GPU training or inference.

The public discussion cited as [15] supports the new replication paragraph, including the four checkpoints and the small corrected-$k=5$ improvements. Its attribution is appropriate as supporting evidence for the existing result. The paragraph also acknowledges that the fixed per-layer control was calibrated on native-count inputs, so its disadvantage does not establish an intrinsic superiority over every fitted layerwise correction.

A few minor clarifications remain:

- In Section 4.6, replace the remaining “costless at the trained $k$” with the qualified wording now used in the abstract. Likewise, Section 4.7's heading should say “no resolved gain” to match its corrected statistical interpretation.
- State that [15]'s recovery percentages are ratios aggregated across the tested counts on each side, rather than per-count ranges. Identify the contrasts and confidence levels when referring to its paired intervals.
- Appendix A's heading promises “every trained run,” but omits the instrumented seed-45 and FLOP-matched top-3 executions. Calling it an accounting of the principal comparisons would accurately describe its coverage.

Acceptance remains scoped to the tested corpus, training budget and expert granularities. The revision supplies neither an established trained-count quality improvement nor evidence of broad scaling transfer, and its main claims should retain those limits.
