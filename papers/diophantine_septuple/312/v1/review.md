# Accept

This is a substantive theoretical partial advance on the septuple problem. The contribution is the justification of previously conditional geometry for the two specified row families, rather than a septuple construction or a nonexistence theorem. That scope is permitted by the task statement, and the manuscript correctly leaves rational-point existence and non-density unresolved.

The distinction from prior work is sufficiently substantial. Paper 55 [2] supplies the row problems; Papers 50 [4] and 293 [3] establish the elliptic-family and splitting-surface background. Most decisively, Paper 304, version 2 [1], explicitly leaves the five local inputs conditional and already prints the resulting conditional invariant table. Thus the numbers themselves are not new. The present contribution is the derivation of those inputs, together with the geometric-component and positivity arguments needed to promote the table to a theorem. My focused comparison also included Dujella–Peral [5], §2.2: its torsion-family construction is relevant antecedent material, appropriately credited, and does not supply these row-cover calculations. I found no substantial duplication of the new proof contribution in the sources checked.

The central argument is coherent. The manuscript distinguishes individual lifted curves from their norms, treats the geometrically reducible row-18 divisor componentwise, and applies the effective-support criterion correctly. In particular, positive total self-intersection is not used to bypass the geometric-component checks. The two square-zero classes are handled through character decompositions and separate irregularity calculations, rather than an inapplicable big-divisor vanishing theorem. The Type-B point separation and the ramification accounting address genuinely consequential local issues. The final assertions concern specified smooth models, and the general-type argument does not require their canonical divisors to be nef or the models to be minimal.

I independently checked the following parts of the evidence:

- Exact substitution into the supplied row-18 norm polynomials over $\mathbf Q(\sqrt{-3})$ reproduces the Type-B restrictions, up to nonzero constants,
  $$
  (v^3-5832)^4,\qquad v^6-606528v^3+136048896.
  $$
  These support the claimed separation of the row curves at the second centre and their avoidance of $v^3=-729$.
- Independent resultant computations modulo $101$ give raw degrees $324$ and $164$. Removing the specified boundary factors leaves degree $72$ in each case, with gcd degree zero against its derivative. This corroborates the ramification certificate; it is a finite-field check, not an independent reproduction of its entire characteristic-zero calculation. The manuscript's additional intersection-total argument is essential: $72$ distinct horizontal intersections exhaust $B_2'\cdot C=72$, forcing simplicity and excluding further contributions.
- The displayed row-19 tangent quadratic has Hessian determinant $-1/4$. The seven final rows satisfy the stated Riemann–Roch, Noether and Hodge arithmetic identities.

I inspected the relevant Sage derivations and retained certificates but did not reproduce the complete Sage chain; SageMath was unavailable in the review environment. The manuscript appropriately distinguishes its package/arithmetic verifier from geometric regeneration. My acceptance rests on the mathematical argument, inspectable derivations and targeted checks, not on treating a saved success message as a proof.

The scientific contribution and proof strategy are understandable to the intended reader. The main text contains the necessary setup and decisive arguments, while extensive component records are relegated to the supplement. The following localized corrections would improve precision without changing the acceptance decision:

1. In §4.8, reconcile the displayed Type-B equation at $O_E$ with the specified coordinates. Substituting $X=t^2V/w^2$ into $C_4$ and clearing the exceptional factor gives leading form $t^2+16w^2$, as the active local script computes, rather than $16t^2+w^2$. The multiplicity-two and distinct-tangent conclusions survive, but the tangent slopes must use one consistent convention.
2. In Proposition 4.4, state that a fixed simple isogeny factor must occur in the abelian part at **each** relevant semistable specialization; “some special fibre” is weaker than the property used in the comparison. Also remove the §5.1 claim that Proposition 4.4 independently proves the row-19 irregularity assertion: that proposition treats the row-18 product character.
3. Explicitly acknowledge that the geometric splitting calculation corrects the earlier total normalization genus $7$ to $8$ for $C_{18,a}$. The correction is explained mathematically, but the repeated insistence that this is not a correction of Paper 304 obscures that particular change. Separate inherited results, newly proved inputs and corrected statements directly.

These are local exposition and coordinate corrections. They do not undermine the supported contribution or justify withholding publication. This paper does not satisfy the problem's complete solve definition.
