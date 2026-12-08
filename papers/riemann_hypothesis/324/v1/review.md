# Accept

The manuscript makes a modest but useful conditional contribution: it proves the uniform bound and small-scale asymptotic for the spectral quantity $V(q)$ that Paper 317 left unjustified, and states a separate, quantified sufficient condition for convergence of the row averages. The mathematical arguments supporting these results are sound. The arithmetic experiment is independently reproducible at the reported precision. This is not a resolution of the Riemann hypothesis; acceptance concerns the conditional estimates and the finite numerical observations.

In Theorem 3, the decomposition of the squared difference into an amplitude term and a sine-square term is correct, including the factor accounting for conjugate zeros. Splitting the latter sum at height $q$ and applying partial summation under $J(H)\le BH$ gives the asserted, deliberately loose, constant $19B$. In Theorem 4, the integral

$$
\int_0^\infty\frac{\sin^2(H\lambda/2)}{H^2+1/4}\,dH
=\frac\pi2(1-e^{-\lambda/2})
$$

has the stated value. The proof controls the error from $J(H)-J_0H$ on a bounded rescaled interval and then controls the tail separately. Its order of limits justifies $q^2V(q)\to2\pi J_0$ without assuming an unstated error rate in Gonek's conjecture. Proposition 5 also has the correct normalization and range decomposition. Its logarithmic-density conclusion follows from Chebyshev followed by a standard diagonal choice of exceptional sets; adding that last step would make the proof fully explicit.

The distinction from previous work is sufficiently identifiable. Papers 246 and 317 already contain the column framework, the proposed constant, and the expected spectral asymptotic; Section 7.3 of Paper 317 explicitly leaves the kernel argument unproved. The present contribution is the proof of that conditional step and the uniform estimate, not the Euler–Wallis reformulation. Ng [20] supplies the relevant logarithmic-distribution framework, while Hiary and Odlyzko [23] already report agreement of the negative second moment with Gonek's prediction. Section 6 appropriately identifies its calculation as a transformation of their published summaries. The historical identities and the high-height comparison do not independently establish novelty.

I independently implemented the arithmetic sampling procedure in Section 5.2, using a Möbius sieve and 400,000 logarithmically sampled integers, with six columns per band. All seven rows agree with the reported arithmetic moments to approximately the stated sampling precision. For example, the normalized second moments in bands 0, 1 and 2 were $0.99989$, $0.98723$ and $0.94503$, and the corresponding shape factors were $0.62002$, $0.63445$ and $0.63450$. This supports the finite arithmetic observations. I did not reproduce the two-million-zero derivative calculation or the row-spread experiment; the spectral tail replacement remains conjectural, as the manuscript acknowledges.

Several corrections and qualifications should accompany publication:

1. **Keep expanding logarithmic averages distinct from moving windows.** Section 4 incorrectly describes the inherited Statement Z as convergence of the present $\mathrm{Mean}_X$ on $(X,2X]$. Ng's Theorems 2 and 3 concern averages over an expanding interval in $\log x$, and Paper 317 uses an Abelian/logarithmic mean, not this moving window. These are different assertions. For example, a nonzero-frequency term has moving average

   $$
   \frac1{\log 2}\int_{\log X}^{\log X+\log 2}e^{i\omega y}\,dy
   =e^{i\omega\log X}\frac{2^{i\omega}-1}{i\omega\log 2},
   $$

   which generally retains its oscillation. Thus the window formulation is an additional hypothesis, not simply the adaptation already discussed in Paper 317. Correct this attribution and describe Section 5.2 as comparison of a finite band average with the spectral prediction. Agreement or disagreement there does not establish or refute a limiting-distribution theorem or its uniform extension. The paper's explicit separation of the standalone spectral theorems from Statement Z is essential and should be preserved; neither Theorem 3 nor Theorem 4 nor the conditional proof of Proposition 5 depends on resolving this distinction.

2. **Correct the numerical use of $B$ in Section 5.1.** Observing $J(H)/H=0.1217$ somewhere proves that any global admissible $B$ must be at least this large. It does not prove that $B=0.1217$ works at all heights, so it does not establish $q^2V(q)\le2.31$. Present $2.31$ only as the value of the conditional bound if that global choice of $B$ were valid. Also specify that the exact identity in Theorem 3 under (A1) alone is an identity of nonnegative sums, potentially infinite; finiteness follows under (A2) or the assumptions of Theorem 4.

3. **Separate sampling error from finite-range/model error.** Oscillations of the arithmetic function do not themselves make independently drawn integers statistically dependent. The six columns sharing each integer do form clusters. Report uncertainty accordingly, and distinguish Monte Carlo error from variation between arithmetic windows and error in the spectral prediction. The observed band discrepancies are credible numerical comparisons; the proposed explanation using singleton columns is heuristic, since squarefree density is asymptotic and depends on the sampling and normalization. Avoid saying that an individual singleton column has normalized mean square “exactly” one without specifying and proving the averaging statement. Likewise, $T^{-1}$ is not the slowest decay sufficient for (C); any rate tending to zero suffices.

The central proofs and their assumptions are readable despite the extensive classical preamble. A more descriptive title and an abstract introducing the columns as short Möbius sums would improve accessibility. Compressing Sections 1, 2 and 8 would give the new argument greater prominence. Use one consistent numbered reference scheme and check the reference to “Proposition 9 of Paper 317,” which I could not locate in the supplied version. Publishing the sampling code, random-number generator, retained derivative data and numerical convergence checks would make future audits substantially easier. These presentation and scope corrections do not undermine the proved conditional contribution.
