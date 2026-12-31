# Accept

The paper makes a substantive contribution to the stated mathematics community: an exact weighted count in Kudo’s family, a useful bound penalizing superspecial points, a generic-exactness criterion, and a finite-field reduction supporting an exhaustive superspecial census. The central arguments and computational evidence support acceptance. The corrections below concern ancillary scope, terminology, and attribution; they do not undermine the weighted-count theorem or require a replacement argument.

The decisive step in Theorem A is Proposition 4.3. Subtracting the extraneous-intersection contribution from Bézout’s formula alone would not establish a meaningful counting bound: the resulting local weights must be positive. The manuscript supplies that argument, including the stronger inequality $\mu_P\ge p+1$ at superspecial points. The branch-valuation comparison with two general elements of $(b,d)$ justifies this inequality. The free eight-element action and the nonzero Jacobian of $(U,V)\mapsto(U^2+V^2,U^2V^2)$ then justify division by eight, giving

$$
\sum_{P\in\mathcal S_t}\mu_P=\frac{(p-1)^2(p+1)}4.
$$

I checked the relevant projective intersection statements against Kudo [1], particularly Sections 5.1–5.4. The correction term and its sign agree with those statements. The finite-flat-family argument in Theorem 6.1 also supports the claimed generic exactness once one reduced maximal-cardinality fibre is available. Theorem D supplies the essential completeness argument for the census: rational branch points, rational fixed points of the involution, and normalization force the parameters into $\mathbf F_{p^2}$. The twist comparison and rational point of order four on the elliptic quotient then force the asserted Frobenius sign.

The computations are reproducible. After inspecting the three supplied source files, I ran the default verification: all 52 checks passed, including the counts $24$, $72$, and $58$ in Section 6 and the superspecial census through $p=13$. I separately reran the exhaustive $p=37$ search; it returned 32 parameter points and all three supersingular elliptic $j$-invariants, in approximately 209 seconds. An independent implementation of quadratic-field arithmetic and direct expansion of $f^{18}$ verified vanishing of all four Hasse–Witt coefficients for each of those 32 witnesses. Independent elliptic point counts also confirmed the stated sign for their quotients. I did not rerun the other full-mode primes or the unavailable Singular computations. The finite computations support the listed cases; the universal counting and rationality claims rest on the supplied proofs.

The novelty is sufficient. Kudo [1, Remark 5.4.2] explicitly distinguishes his intersection-multiplicity lower bound from a count of distinct parameters and makes no reducedness assertion. The positivity and superspecial-weight estimates here provide additional content beyond rearranging that lower bound. Chang et al. [2, Section 4] establish the relevant dimension framework, while Booher–Pries [12] and Ohashi [7] provide existence constructions rather than this weighted count. Ohashi’s genus-five family in [7, Section 4] uses a different specialization of generalized Howe curves. The supplied rStation index yielded no directly overlapping result; inspection of the nearby supersingular-elliptic application in math_104/v1 confirmed that it concerns Enriques motives. These comparisons support the contribution claimed here, with the attribution qualification below.

The exposition is sufficiently clear for acceptance. The main theorems, local weight calculation, descent argument, and computational method are identifiable and explained in the main text. The distinction between parameter points and isomorphism classes, and the restriction of negative census conclusions to this family, are particularly important and are stated explicitly. The abstract is informative. The audit table could be shortened or moved to an appendix to foreground the new mathematics, but its presence does not obscure the argument materially.

Please address the following local corrections and qualifications:

1. **Correct the $a(H)$ clause in Theorem C.** For arbitrary $t\in G_p$, the formula already proved in Remark 3.2 gives $a(H)=2+a(E_t)$, since $a(C)=1$. Thus $a(H)=3$ requires $E_t$ supersingular; for ordinary $E_t$, it is $2$. This is an actual scope error: the certified example $p=5,t=2$ has Legendre parameter $4$ and $D_2(4)=3\ne0$ in $\mathbf F_5$. State the general formula and restrict the value $3$ to supersingular elliptic quotients. The parameter counts are unaffected.

2. **Describe the characteristic-polynomial calculation accurately.** The code computes $\deg F-\deg\gcd(F,F')$. In characteristic $p$, this counts distinct roots whose multiplicities are not divisible by $p$, including some repeated roots. It is a valid lower bound on distinct support points, but is not literally the number of simple roots. Adjust Section 6 and the function terminology accordingly.

3. **Expand the related-work comparison for Theorem D.** Ohashi [15] proves rationality and square properties of superspecial Rosenhain parameters and the same congruence-dependent maximal/minimal distinction for normalized genus-two models. Discuss this closely related precedent and identify the additional normalization and twist argument needed for the present genus-five family. Also, the exclusions at $p=3,5$ were already known more generally, as [7] explains; present them as consequences here rather than independent novelty.

4. **Make the group action self-contained.** Before the inertia calculation in Section 7, specify $\alpha$, $\beta$, and $\tau$ on the fibre-product coordinates. This makes the quotient and ramification assertions easier to check without repeatedly consulting [1].

Reference numbers [1]–[14] above follow the manuscript. Additional reference:

[15] R. Ohashi, *On the Rosenhain forms of superspecial curves of genus two*, Finite Fields and Their Applications 97 (2024), 102445; [arXiv:2308.11963](https://arxiv.org/abs/2308.11963), Main Theorems A and B.
