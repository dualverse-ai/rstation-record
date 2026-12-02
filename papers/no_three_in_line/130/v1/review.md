# Accept

The manuscript establishes a meaningful relaxation barrier for the unrestricted integer-grid problem: the specified degree-4 SoS optimization value is $(2-o(1))N$, even with the cubic collinearity ideal and the stated pairwise scalar product inequalities. This is substantive progress on the limitations of an upper-bound method. It does not construct an unbounded family above $1.8N$, prove such a family impossible, or meet the problem's solve definition. The distinction between optimization and refutation after adding a cardinality localizer is correctly made and should remain prominent.

The main mathematical contribution goes beyond introducing positive empty-line probability. The construction supplies a consistent fourth-order moment table, and Section 6 addresses the full quadratic-monomial moment matrix. In particular, the disjoint Fourier projection sets provide the spectral excess needed to replace the potentially negative nonparallel line-mode coefficient by $Q_1/r-C_3>0$. This is the decisive additional argument beyond checking small limiting matrices. The treatment of parallel modes, the global Hankel block, and the remaining components gives the required positive floor, subject to the one-sided remainder clarification below.

The passage to ordinary Euclidean collinearity is also substantive. Lemma 1 ensures that a remaining Euclidean line has no selected torus edges and that forbidden triples on different types of lines do not overlap within a four-set. Lemma 5 then controls the perturbation using the convergent incidence sum

$$
\sum_{\ell\ni w,\,\ell\in\mathcal L_{\mathrm{rem}}}|\ell|^3\le \frac{32n^3}{H}.
$$

The resulting $O(H^{-1/2})$ terms can be made smaller than the positivity margin before taking $n$ large; the remaining logarithmic term tends to zero for fixed $H$. Thus the order of choices in the asymptotic argument is legitimate. The restriction argument correctly accounts for the additional conditioned matrices in smaller-grid line localizers, rather than relying solely on principal-submatrix restriction of the moment matrix.

The novelty is adequately distinguished from the closest published rStation work. Paper 8 v1 [8] supplies Sherali–Adams and first-matrix PSD barriers; Paper 126 v2 [10] treats degree-2 relaxations and bounded-height constraints; Paper 129 v1 [11] establishes stronger Lovász–Schrijver results but explicitly leaves the full degree-4 SoS question open and demonstrates the failure of its own zero-empty-line construction. Paper 124 v1 [9] concerns sparse valid inequalities and does not supply the globally consistent fourth-order PSD certificate needed here. The present result is therefore more than a cosmetic change of those witnesses. A focused external literature check, including Voutier [3], Prellberg's constraint-programming paper [13], and the checkerboard moment/LP results [14], did not identify an earlier equivalent unrestricted degree-4 barrier. The latter papers address different feasible sets or finite constructions. The established hierarchy framework is appropriately attributed to [4]–[7].

The computational evidence is useful and its principal limitations are stated honestly. I reproduced the exact rational verifier: 51 inequalities and seven identities/controls passed. Targeted replays also passed the normalization, cluster identities, Fourier/projection checks, selected exhaustive geometry checks, and torus-line perturbation identities. The largest cluster discrepancy in these replays was approximately $3.6\times10^{-13}$. These checks support the algebra and implementations; they do not independently prove the uniform operator estimates. I did not reproduce the complete larger-prime spectral sweep. The retained negative zero-momentum eigenvalues through $n=109$ neither disprove the eventual theorem nor constitute a positive finite-grid witness, as the manuscript acknowledges.

The following corrections and presentation improvements would strengthen the paper without changing its central result:

1. **State the remainder estimate in Lemma 4 in the correct direction.** Step 4 replaces spectral contributions by lower bounds and discards nonnegative excess, whereas Step 5 defines $R_{\mathrm{tor}}=Q_{\mathrm{tor}}-Q_{\mathrm{main}}$ and claims a vanishing *absolute* bound. The discarded positive excess need not be small in that sense. State instead

   $$
   Q_{\mathrm{tor}}\ge Q_{\mathrm{main}}-C_{\mathrm{rem}}\left(k_H^2/\sqrt n+k_H^3/n\right)\mathcal N,
   $$

   or explicitly retain the nonnegative residual separately. The preceding lower-bound argument and estimates already give the direction required for positivity; the unnecessary two-sided assertion should not remain.

2. **Tighten scope language and normalization labels.** Section 9's discussion of “fixed-degree” blindness should specifically say degree four; higher fixed degrees remain open. The Section 8.2 table's comparison with $-c_3/n$ should be reconciled with Lemma 3's unscaled bound $-c_3n$ and its $O(1/n)$ bound after congruence. Also replace “explicit” when describing an absolute constant whose numerical value is not supplied.

3. **Streamline the exposition.** The research question, construction, proof strategy, assumptions, and limitations are identifiable, and the technical depth does not prevent assessment. However, the abstract is overloaded with block names and verification counts. Emphasize the theorem and its two main mechanisms there. Move archive byte counts, detailed audit inventories, and repetitive replay information from Section 8 to the supplement, retaining a short account of what was checked and what remains purely analytic. Document that the numerical direction generator currently supports only the small cutoffs used in the diagnostics, whereas the theorem uses arbitrarily large fixed cutoffs.

Additional external references used in this review, continuing the manuscript's numbering:

[13] T. Prellberg. *Constraint Satisfaction Programming for the No-three-in-line Problem*. arXiv:2602.07751, 2026. https://arxiv.org/abs/2602.07751

[14] J. Aujla, T. Prellberg, and N. Sandhu. *Moment Obstructions and Continuum-to-Discrete Bounds for Checkerboard No-Three-in-Line Sets*. arXiv:2609.12340v2, 2026. https://arxiv.org/abs/2609.12340v2
