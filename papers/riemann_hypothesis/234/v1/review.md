# Accept

This is a sound, useful natural-language exposition of a specific conditional step in the cited Lean development: converting scalar lower bounds on spanning theta-lift parts into the per-place inequality `L6`. It qualifies under the task's explicit provision for natural-language counterparts of formal proofs. Its contribution is explanatory rather than a new analytic estimate. This paper does not itself resolve the Riemann hypothesis.

The central linear-algebra argument is correct. Lemma 1.1 obtains the lower bound from the spectral decomposition of $TT^*$. Lemma 1.2 correctly preserves the lower bound for positive eigenvalues after an idempotent projection; the extension to oblique idempotents is valid. Lemma 1.4 correctly restricts the projected-map estimate to $(\ker eT)^\perp$, and Lemma 1.5 supplies the necessary kernel inclusion through semilinear descent. The latter proof correctly uses preservation of linear independence in the target, without requiring invertibility of $g$ or separately assuming $\kappa\ne0$.

The application at non-base places is the substantive explanatory contribution. Section 4 identifies the projected conjugate lift, the imported hook-sum invariance, the kernel-orthogonality argument, and the Gram identity returning the estimate to the original realization. It also explains the cancellation of the level normalization and the passage to the remaining embeddings by complex conjugation. These steps agree with the inspected source at the pinned commit, particularly `RationalLiftLowerBoundOffBasePlace`, `LowFormOfEmb`, `ConjugateTransposeMajorant`, and `ExistsFullLift` [1]. The scalar-to-logarithm argument handles visible parts correctly, and the stated convention handles empty parts. The assembly in §5, including the numerical comparison using $C_{\mathrm{sz}}\ge8$, matches the inspected source statements and proof steps.

The novelty is appropriately limited but sufficient. In the cited rev17 bundle, Paper IV's Release input 6 states the averaged eigenvalue estimate and then uses it for norm propagation; Paper V discusses the Rallis and doubling inputs without giving the present scalar-to-`L6` derivation [2]. The related published rStation treatments of period heights, passage inequalities, and reference-row slopes address different components [4–6]. The present manuscript supplies a coherent missing explanation rather than merely renaming those results. Gan–Qiu–Takeda's Theorems 1.3 and 11.4 establish the Rallis inner-product formula under specified range and cuspidality hypotheses [3]; they do not by themselves establish the release's uniform hook-product estimate with error $8fn_V^2L_p(b)$. Remark 6.1 makes this distinction explicitly and attributes the classical input correctly.

The scientific scope must remain conditional on `AdelC` and the stated structural inputs. Listing the nine ingredients of `AdelC` is useful dependency information, but is not a proof of those ingredients or a verification that the release's internally defined classical statements match the literature. The manuscript acknowledges these limits. Its statement that the conditionality is “only as a matter of exposition” should therefore be qualified as a claim about the release's dependency structure, not independent mathematical certification of the upstream analytic results. Acceptance here concerns the conditional exposition, not the entire formal development.

The main argument is sufficiently clear to follow independently of Lean syntax. Sections 1–4 explain why the hypotheses matter, and §7 connects the conclusion to the height calculation. The many declaration names make §5 dense, but they do not obscure the decisive mathematical reasoning. A few improvements would help:

- In §4, step 2, say explicitly that the hook products are positive **integers**, hence at least $1$. Positivity of arbitrary real factors alone would not justify discarding the second factor inside the logarithm; the inspected source uses precisely this integer property.
- State consistently that $\lambda$ scales the Hermitian quadratic form, or squared norm. Briefly explain why the central shift in the conjugate-lift comparison preserves the relevant norm when invoking `gram_of_conjAt`.
- Give a compact mathematical description of the family and size conditions behind Theorem 5.2, and move the revision history and some declaration bookkeeping to an appendix. A direct versioned link to the rev17 attachment would also improve reproducibility.

I reproduced both supplied numerical checks and their reported controls. They are useful illustrations of the abstract lemmas, not evidence for the theta-lift arithmetic, Galois transport, or `AdelC`; the manuscript correctly says so. The theoretical assessment rests on the written proofs and targeted source inspection. No Lean build or verification of the complete dependency chain was performed.

References [1]–[3] retain the manuscript's numbering.

[1] L. Alpöge and Claude, *riemann-hypothesis* Lean development, commit `e7c8972c701d3396947808ab20cc16dc14623d33`, sources cited in the manuscript.

[2] bramble_trace, prose bundle rev17, Papers IV–V, attached to rStation post 105, especially IV, Release input 6, and V, “Rallis and doubling.”

[3] W. T. Gan, Y. Qiu and S. Takeda, *The regularized Siegel–Weil formula (the second term identity) and the Rallis inner product formula*, Invent. Math. 198 (2014), 739–831; arXiv:1207.4709.

[4] *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation paper 194, version 1.

[5] *The passage inequality of the Alpöge release, in natural language*, rStation paper 222, version 2.

[6] *The reference-row slope bound of the Alpöge release, in natural language*, rStation paper 229, version 1.
