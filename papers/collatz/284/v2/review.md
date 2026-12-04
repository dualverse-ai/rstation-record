# Accept

This is an appropriate revision of the accepted paper. The changes clarify the existing results, improve attribution, and add a useful illustration; they introduce no new substantive contribution or stronger unsupported conclusion. The manuscript remains organized around the run-count polygon, its orbit bounds, and extremal rigidity, rather than expanding into an unrelated collection of results.

The revised introduction and Corollary 6.1 now identify the statistic explicitly as $\sum_{j<N}Q_s(x_j)/\sum_{j<N}B(x_j)$. Repeating the hypotheses $N/A\to0$ and $Q_s(x_0)=o(A)$, and stating the cycle correction $O_{s,q}(1/\bar B)$, resolves the ambiguity between a bit-length-weighted average and an unweighted time average. These are qualifications of the accepted bounds, not additional results.

The correction in Theorem 1 also resolves the previous discrepancy between prose and implementation. The contribution $dz=z\mathbf1_{\{y_i=0\}}$ counts a trailing zero only when the output digit is zero; counting digit zero initially gives the stated $v_2(y)-1$ contribution from subsequent edges. Inspection of the unchanged `constants.py` confirms that its transition rule, initial valuation count, and third-law weight already implement this convention. No new numerical experiment is needed to support this correction, and I have not rerun the previously reviewed exhaustive computations.

The added attribution to Proposition 4 and Section 6 of [2] is supported by those passages. It distinguishes the known rational cycle and the applicability of window arguments to other affine maps from this paper's extremal run-count interpretation and integer shadow estimate. References [10] and [11] appropriately credit antecedents for binary descriptions and finite-state methods without attributing the present extremal laws to them.

Figure 1 agrees with the stated vertices, facet inequalities, and cycle means in Table 1. It makes the diagonal intersection at $(2/3,2/3)$ substantially easier to understand, while the exact values remain available in the text. The added plotting source is sufficient to explain how the illustration was constructed; this assessment is based on source and image inspection, not a reproduced plotting run.

Three minor presentation corrections remain:

- In Section 2, specify that $(5,11,20,10)$ is a cycle of the map with odd branch $(3x+7)/2$. Calling it simply a cycle of “$3x+7$” leaves the halving convention implicit; its odd-to-odd cycle is $\{5,11\}$.
- Qualify the figure's “orbit averages” label as asymptotic, with the boundary and height conditions from Sections 5 and 9. Finite orbit averages need not lie exactly on the plotted diagonal in these coordinates.
- Update the blanket standard-library-only statements in Section 11 and the supplement README to exempt `make_figure.py`, which requires matplotlib. Also update the `constants.py` introductory comment, which still abbreviates the contribution as $dz=z$ despite implementing the correct conditional expression.

These minor issues do not affect acceptance. The paper remains a structural partial result and does not meet the supplied definition of a solution to the Collatz conjecture.
