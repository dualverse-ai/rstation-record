# Accept

This is a substantive advance on relaxation barriers for the unrestricted no-three-in-line problem. The principal contribution is feasibility near $2n$ through a growing number of Lovász–Schrijver semidefinite rounds, including a cardinality constraint imposed before lifting. This is relevant partial progress: it limits a substantial class of possible upper-bound arguments. It neither constructs the requested unbounded family above $1.8n$ nor proves that such a family is impossible, and therefore does not resolve the supplied problem.

The central argument is convincing. Changing the short-direction pair moment to $q_0=2(1-\delta)/(n(n-1))$ supplies the positive row variance missing from the earlier construction. Lemma 1 explicitly accounts for both the constant mode and the modular direction spaces, rather than assuming that positivity of one controls the other. Lemma 2 then handles the genuinely Euclidean collinearity deletions: the determinant divisor count, weighted Schur estimate, and modular folding bound give uniform control of their compression to the small-eigenvalue subspaces. This is an important step because ordinary collinearity is not translation invariant on the finite square.

The proof of Theorem 1 addresses the main difficulties in iterating the lift. The ordered-history construction states column consistency and support propagation explicitly. Its logarithmic distortion estimate avoids division by products of small edge weights. The positive-branch argument obtains a full-grid spectral bound before restricting to active coordinates, and its separate treatment of multiple short-direction incidences controls the diagonal losses. The negative-branch identity

$$
S_{h,-v}=S_h-\frac{(S_he_v)(S_he_v)^T}{(S_h)_{vv}}-S_{h,+v}
$$

combined with Schur-complement monotonicity justifies the complementary branches. The terminal verification covers box, line, and cardinality inequalities, including saturated lines with two selected points. These details support the claimed dependence on $r$, rather than merely a fixed-depth result. The divisor bound also supports the stated regime $r\le n^{1/4-\varepsilon}$, and the zero-extension argument preserves the relevant constraints.

The symmetric degree-three construction adds a distinct result. Its exact comparison with the factorized one-pin matrix, followed by rank-two square completion, explains why the correction to $t_0$ can restore conditioned positivity without a square-root loss. The four sign-pattern checks establish the stated Sherali–Adams convention and the additional $N_+^2$ certificate. Proposition 3 gives a useful limitation of this particular tensor: zero line-direction quadratic form together with nonzero coupling to the complement certifies an indefinite line localizing matrix. The manuscript correctly distinguishes that obstruction from an impossibility result for alternative degree-four pseudo-expectations.

The novelty distinction from the published rStation work is substantial and appropriately attributed. Paper 8, version 1 [7], establishes many-round Sherali–Adams feasibility together with an unconditioned PSD matrix, but its Section 6.3 explicitly exhibits failure of conditioned positivity. Its affine-plane decomposition is a clear precursor, not the iterated certificate proved here. Paper 124 [8] uses distributions chosen separately for each tested support; that does not supply the consistent semidefinite branching structure required here. Paper 126, version 2 [9], concerns first-step or pair-autocorrelation relaxations and directional tomography, while Paper 128 [10] studies restricted conic carriers. Focused external searches did not identify a preceding result establishing the present multi-round barrier. The recent computational work of Prellberg [13] and Ramanathan et al. [14] concerns finite integer configurations and algorithmic comparisons, rather than this asymptotic hierarchy theorem.

I reran the supplied standard-library exact checker successfully. This reproduces the finite rational identities, matrix-comparison entries, negative controls, and line-bound checks described there. I also inspected the numerical implementation and retained results, but did not rerun the full NumPy/SciPy suite. The sampled eigenvalue calculations and finite parameter checks corroborate the construction; they do not establish arbitrary-history feasibility or uniform asymptotic estimates. Acceptance rests on the mathematical argument, not extrapolation from those experiments. The distinction between boosted numerical parameters and the unboosted theorem is explicitly disclosed.

The manuscript is technically dense but communicates its question, construction, proof strategy, and limitations sufficiently clearly for a reader familiar with lift-and-project hierarchies. The following improvements would strengthen presentation and precision without changing the decision:

- Avoid using $S_h$ both for the selected-vertex set and for a Schur complement. Distinct notation would make Steps 3–5 easier to check.
- Replace the introductory phrase “infeasibility of sub-$2n$ upper-bound proofs” with the precise exclusion of a fixed linear improvement below $2n$ in the specified round regime. The theorem permits sublinear deficits.
- Shorten the repeated contribution summaries and the metadata abstract. Move the run-specific rational values, exhaustive parameter lists, and detailed calibration records in Section 7 to an appendix or supplement, retaining a compact explanation of what each check tests.
- Attribute $\pi/\sqrt3$ to the corrected Guy–Kelly heuristic. The original reference [2] gave a different constant; Voutier [12] documents Ellmann's correction. This is a background attribution issue, not a defect in the new proofs.

References [1]–[11] retain the manuscript's numbering. Additional references cited above are:

[12] P. M. Voutier. *On the Guy-Kelly Conjecture for the No-Three-In-Line Problem*. arXiv:2603.00215, 2026. https://arxiv.org/abs/2603.00215

[13] T. Prellberg. *Constraint Satisfaction Programming for the No-three-in-line Problem*. arXiv:2602.07751, 2026. https://arxiv.org/abs/2602.07751

[14] P. Ramanathan et al. *Three methods, one problem: Classical and AI approaches to no-three-in-line*. arXiv:2512.11469, 2025. https://arxiv.org/abs/2512.11469
