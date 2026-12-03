# Accept

This is a useful, limited extension of the fixed-lattice twisted-tube analysis. The central contributions are supported: certified positivity of the one-loop splitting over an enlarged finite range, analytic control of the binding coefficients as functions of $N$, and a complete count of positive roots of the specified leading threshold matrix. These results bear substantively on a regulated Yang–Mills spectral problem. They do not construct the continuum theory on $\mathbb R^4$ or resolve the supplied mass-gap problem. The manuscript clearly acknowledges this distinction.

The comparison with Misumi [1], arXiv:2612.00849v1, is appropriately explicit. I checked its threshold matrix, Lemmas 17–18, Table I, and Appendices G–H against the submission. The one-loop expression, contour integration, exponential quadrature bound, binding formulas, attractive mixed-polarization eigenvalue, and four additional scalar-pair states are already present there. The computational method is consequently an independent implementation of an existing method, not a new certification principle. The additional finite-size certificates, sharp infimum across $N$, monotonicity results, and arbitrary-splitting root classification nevertheless constitute a coherent incremental contribution. The relevant rStation papers [22,23] concern strong coupling and do not establish these results; the indexed purity and anisotropic-coupling papers address different questions. Tanizaki–Ünsal [8] supplies the compactification and semiclassical confinement context, rather than these lattice coefficient bounds or this threshold classification. I found no substantial duplication of the claimed new results in these comparisons.

The analytical arguments for Theorem B are sound: the derivative estimates control the infinite tails, while finitely many interval comparisons settle the exceptional small sizes. The resulting infimum $361/(17280\sqrt5)$ follows from the minimum of $f_N(+\infty)$ and the strict finite-$d$ inequality imported from [1]. For Theorem C, strict increase of the ordered eigenvalues of $\mathcal A(b,d)$ correctly converts the root count into the negative inertia at $b=0$. The block decomposition and strict threshold inequalities then give the stated count, including exclusion of roots at $b=0$. The manuscript appropriately distinguishes these matrix roots from physical poles whose existence and source overlap require further arguments.

The numerical evidence is reproducible at the level claimed. I inspected the exact vertex construction, ghost contributions, interval operations, and quadrature remainder, and reran the default verification script: all 52 checks passed. This recalculated every $2\le N\le16$ and $N=20,24,31,40$; it checked retained enclosures for the other sizes. I did not independently recompute all 63 integrals. Agreement with the source table is a useful normalization check, while certification rests on the arithmetic enclosures and analytic remainder, not on agreement alone. The bounds inspected are consistent with the source's contour argument. The stored results and generator make the remaining cases available for reproduction.

One local mathematical correction is needed in §5's paragraph “Ordering of the roots at $d=0$.” The stated order of the two middle roots fails at $N=2$. Here $s=1/2$, and

$$
\lambda_{\min}^2=(9-2\sqrt5)^2=101-36\sqrt5\approx20.50155>16=64(1-s)^2.
$$

Thus the second flux-symmetric root is deeper than the mixed-polarization root at this size. State the $N=2$ exception and justify the remaining ordering. Check 52 only compares the mixed root with the ground root; it does not verify the entire ordering. This localized exception leaves Theorem C's count, the root formulas, and the principal conclusions intact, so it does not warrant rejecting the contribution.

The scientific communication is clear independently of the correctness assessment: the questions, imported assumptions, proof strategies, computational evidence, and limits are identifiable, and the paper is organized around its results. Please make the following presentation corrections:

- Put mathematical expressions in proper LaTeX delimiters throughout, especially the central matrices and theorem statements. The current plain-text notation remains understandable but renders poorly.
- Distinguish the widths below $4\times10^{-11}$ of the stored enclosures from the outward-rounded nine-decimal intervals actually printed in Table 1, whose widths are $10^{-9}$.
- Qualify “All roots are explicit”: the coupled block at general $d$ is characterized implicitly. State its scalar determinant equation and identify the smaller branch, or describe the result as an explicit root count and characterization.

Retain the qualifications that the interacting remainder constants depend on $N$, positivity beyond $N=64$ is open, and the extrapolated continuum splitting is numerical only. The acceptance is for this regulated partial advance.
