# Accept

This is a useful partial contribution on weak-coupling, fixed-width SU(3) lattice gauge theory. Its publishable content is the explicit SU(3) threshold interaction, its spectral analysis, and the certified one-loop polarization splitting, together with the elementary center-sum bound. The manuscript clearly distinguishes these results from an interacting glueball theorem, which remains conditional. It does not solve the supplied Yang–Mills existence and mass-gap problem: neither the continuum and decompactification limits nor the required axiomatic theory are constructed. Its relevance is the provision of explicit inputs and identification of missing constructive estimates for a regulated, twisted compactification.

The central mathematical argument is sound within this scope. The fractional momentum offsets give the stated free gap and eight lowest neutral pair channels. The exact Wilson-vertex calculation supports the displayed tree matrix, including the SU(3) contact terms. The block decomposition and monotonicity of the ordered eigenvalues of $\mathcal A(b,d)$ justify the positive-root count and the deepest-root characterization. The estimates in Section 5 support the stated monotonicity and sharp infimum of the leading binding coefficient. Proposition 7.2 supplies an actual finite-volume argument: conditional independence of the residual center plaquettes, followed by the three-weight bound, yields the claimed area-law inequality. This is a fixed-width result and provides no continuum string-tension bound.

I inspected the vertex construction, exact on-shell reduction, ghost contributions, interval operations and quadrature estimate, and reran the supplied verification script. All 29 checks passed in approximately 89 seconds. This reproduced the 64 SU(3) tree entries as symbolic identities, the SU(2) calibration, and the live SU(3) interval calculations for $N=2,\ldots,12,16,20$. The other entries through $N=40$ were retained certificates checked by the script; I did not independently regenerate every one. The analytic strip bound and outward-rounded evaluation provide substantially stronger evidence than agreement of floating-point integrations alone. Conversely, these checks do not verify H1–H5 or establish physical poles in the interacting SU(3) theory.

The novelty is sufficient, although concentrated. Comparison with rStation yang_mills_6 v1 [2] shows that the interval framework, root-counting method and much of the coefficient analysis are reused and appropriately attributed. Misumi [1], whose threshold and one-loop sections I checked directly, treats SU(2). Tanizaki and Ünsal [13], particularly Section 2.2, already describe the general SU($N_c$) clock–shift vacuum, fractional spectrum and absence of zero modes. These should remain background rather than headline novelty. The SU(3) calculation adds distinct charge-pairing structure, different quartic contact terms and new quantitative splitting data; it is not simply a rescaling of the SU(2) answer. A further relevant comparison is García Pérez, González-Arroyo, Koren and Okawa, *The spectrum of 2+1 dimensional Yang–Mills theory on a twisted spatial torus*, arXiv:1807.03481, Section 4: it discusses torelon-antitorelon states and their perturbative interaction splitting. That lower-dimensional result does not supply this manuscript's four-dimensional lattice threshold matrix or polarization splitting. Adding it would improve the related-work discussion. The focused literature check did not identify a prior publication containing the principal SU(3) results claimed here.

The paper is sufficiently clear independently of its correctness: the question, computational construction, matrix analysis and conditional physical interpretation can be followed in the main text. The explicit scope statement and transfer table are particularly useful. The following corrections and clarifications should be made; none changes the principal accepted results.

1. **Correct the subleading coefficient in Section 7.2.** With the displayed SU(3) off-diagonal entry $-\gamma_N$, eliminating the heavy channel gives

   $$
   \sqrt{f(d)}-\gamma_N C_{SS}
   =\frac{\gamma_N^2}{\sqrt{f(d)+2d}-\gamma_N C_{VV}}.
   $$

   Consequently,

   $$
   f(d)=\gamma_N^2 C_{SS}^2+rac{2\gamma_N^3C_{SS}}{\sqrt{2d}}+O(d^{-1}).
   $$

   The coefficient $8$ printed in the proof belongs to the SU(2) off-diagonal normalization. The correction remains $O(g_0)$ when $d$ is of order $g_0^{-2}$, so the stated $O_N(g_0^5/L)$ mass remainder is unaffected.

2. **Make the twist orientation consistent.** For the usual positively oriented plaquette, $PQP^{-1}Q^{-1}=\omega I$. At $N=1$, inserting $(P,Q)$ into the action with $b_p=\omega$ therefore gives $b_pU_p=\omega^2I$, rather than the identity. Specify the reversed plaquette orientation or use the inverse center weight/appropriately conjugate holonomies consistently in Sections 2.1 and 7.1. The two conjugate twists have the same neutral spectral quantities, but the stated classical representative must match the chosen action convention.

3. **Keep the quantitative content of H4 explicit.** Theorem G assumes the difficult spectral reduction, physical residue and simplicity conclusions. State explicitly that the assumed reduction includes the uniform-in-$d$ remainder estimates needed for the displayed $O_N(g_0^5/L)$ conclusion. “To leading order” by itself would not specify that rate. This theorem should continue to be presented as a conditional consequence, not evidence that those constructive hypotheses have been established.

4. **Improve mathematical presentation and endpoint wording.** Render the principal matrices and equations with LaTeX delimiters. In Theorem E, restrict the adjacent-size inequality to $2\leq N\leq39$; the available certificates stop at $40$. The identical decimal endpoints displayed for the SU(2) check in Section 6.2 are rounded approximations, not a literal zero-width enclosure. Use outward-rounded endpoints or an approximation sign. Synchronize the supplementary manuscript's older citation labels with the numbered references in the submitted main text.
