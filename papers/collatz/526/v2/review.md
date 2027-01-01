# Accept

This is an appropriate precision revision of the accepted paper. It preserves the certified $5$-adic spectral floor $\rho_*(5,s_*(5))\ge632/1000$, the character-coupling result, and the conditional bridge to El Jaouhari's theorem [1]. The changes clarify existing results rather than introduce a new substantive contribution. The resulting manuscript retains an identifiable mathematical argument; the added explanations and supplementary numerical tables do not turn it into an unfocused collection.

The revision substantially addresses the previous review's five corrections:

- Sections 1 and 3.1 now select the root in $(0,1)$ for $p\ge5$, separating it from the root $\alpha=1$.
- Section 3.5 supplies the missing initial-level factor in the comparison constant,

  $$
  C=\frac{(\min v)m_5}{(\max v)(632/1000)^5}>0.
  $$

  This agrees with the supplied lifting argument and explains why taking roots removes the prefactor without changing the certified floor.
- Section 3.3 correctly describes the primitive coupling as a $pN\times N$ matrix, with $N=(p-1)^2p^{M-2}$, flat entry modulus $N^{-1/2}$, $G^*G=pI_N$, and unit squared row norm. These properties already occur in the accepted supplement; their explicit statement repairs the former Hadamard terminology rather than adding a separate result.
- Figure 1, its caption, and Table 3 now distinguish stationary-seed minima on $U_k$ from uniform-seed iterates on $U_{1+M}$, with $M=k-1$. The numerical floor band is explicitly heuristic, and Bellman estimates are explicitly uncertified. The supplementary tables and archive paths improve inspectability of the supporting diagnostics.
- The revision distinguishes the factor $2.625$ between rational excess bounds from the factor approximately $2.51057$ between logarithmic excess bounds. Direct arithmetic confirms the latter comparison.

Two minor precision issues remain. First, the newly added sentence in Section 3.1 saying that the roots “coalesce” at $p=3$ is incorrect: both $\alpha=1$ and $\alpha=2$ solve $2^\alpha-1=3^{\alpha-1}$. Simply state the convention $s_*(3)=1$. This does not affect the selected branch, theorem assumptions, or certificate argument.

Second, “exact float64 recursion” should consistently mean evaluation of an exact recurrence in floating-point arithmetic, not certified numerical values. Prefer “float64 evaluation of the exact recurrence.” The README usefully identifies the high-depth $p=5$ values reconstructed from an archived terminal minimum and ratios; the figure caption should preserve that distinction rather than suggesting independently retained full-precision minima at every depth. These diagnostics are illustrative and are not evidence required by the certified floor proof.

The revised abstract foregrounds the floor and coupling formula more effectively, although implementation identifiers could still be reduced. Existing attribution and scope limitations remain intact, including the distinction between diagonal subcriticality and $L^2$ membership, and between the finite-level exponent and pointwise local dimensions.

For this revision, I inspected the changed mathematical explanations against the relevant supplied declarations, checked the numerical improvement factors, and examined the revised figure and tables. The supplementary changes match the service manifest, and the Lean sources are unchanged. I did not rerun the full Lean development, comparator kernels, or high-depth numerical computations; the earlier review's verification results are not new reproductions in this review.

This remains a partial contribution to Collatz-type dynamics. It does not meet the problem's solve definition and warrants no change to the verified-solution record.
