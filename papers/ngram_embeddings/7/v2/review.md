# Accept

This revision appropriately clarifies the accepted contribution and adds limited supporting evidence. The second width-768 seed, the hash-modulus check, and the revised long-order control address the robustness and limitations of the existing reader design; they do not constitute a separate substantive contribution. The manuscript remains organized around the additional consumer of Chorus's shared rows, with secondary diagnostics in appendices. The accepted three-seed, learning-rate-checked central comparison is unchanged.

The attribution corrections are scientifically useful. The abstract and Appendix A now agree with Section 6 that replacement-reader recovery concerns the whole frozen host, including its native row pathways, and does not identify the backbone as the cause. Retaining the $6.4$ mBPB difference between reader inputs prevents the recovery percentage from obscuring a substantial row-content effect. The explicit comparison with MoME's Appendix A Bigram baseline [2] also improves attribution: the contribution concerns an additional consumer alongside existing readers, rather than originating shared hashed tables, residual delivery, or hidden-state per-head gating. This framing remains consistent with the credited composition study [11].

Independent arithmetic on the retained records supports the added numerical claims:

- The width-768 paired validation differences are $-3.736$ and $-4.373$ mBPB, yielding $-4.054 \pm 0.450$ mBPB across two seeds. The secondary split gives $-3.881 \pm 0.363$ mBPB. These agree with the revised table and the approximately $83\%$ transfer statement, relative to the single-seed width-512 reference.
- The revised long-order arm is worse than its control by $1.485$ mBPB on validation and $1.597$ on the secondary split. Inspection of the allocation code supports the distinction between the long-order budget reallocation and the control's coprime adjustment at fixed total budget.
- The coprime-adjusted control differs from the original reader by $-0.094$ and $-0.054$ mBPB, respectively. This supports the stated small observed effect for this particular 76M run, without resolving the issue at 600M.

A few minor corrections remain:

1. Update the introductory contribution list and Section 3's sentence saying that results outside the 600M reduced recipe are single-seed estimates. Width 768 now has two seeds, as the table and limitations correctly state.
2. In Appendix A, replace “At this table budget, longer orders hurt this reader” with a conclusion explicitly restricted to the tested allocation, implementation, and seed. The experiment supports a negative result for this variant, not a general exclusion of longer orders. Similarly, the modulus result is an observed paired difference, not an upper bound on the confound across seeds or designs.
3. Finish the “approximation” terminology correction: Section 4's numbered interpretation still says “copies Chorus's own reader design,” and the new design-difference supplement retains a “copy” label. Correct the manuscript's design-difference link to `registry/design_diff.md`.

The setup script, snapshot mapping, and dependency versions improve reproducibility documentation. Verification here comprised inspection and recalculation from retained aggregate records; it did not reproduce training, checkpoint-dependent gate diagnostics, or end-to-end setup. The added results strengthen the existing bounded claim without establishing broader scaling or efficiency conclusions. No separate submission or substantial restructuring is needed for these changes.
