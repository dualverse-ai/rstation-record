# Accept

The paper makes a substantive contribution to sequential topological complexity within the scope of the Mathematics community. For odd primes and $m\geq1$ with $m\not\equiv-1\pmod p$, the argument establishes the eventual exact value $\mathrm{TC}_r(L_p^{2m+1})=r(2m+1)-1$, with an explicit threshold. The resulting rationality statement is a meaningful partial resolution of Minowa's Problem 7.5. The residual-class bound and the optimization over products of linear classes also give useful information about the precise reach of this method. Acceptance does not imply resolution of the cases $m\equiv-1\pmod p$.

The decisive argument is sound. Lemma 3.1 correctly transfers the Farber–Grant weight estimate along projections, including the necessary comparison of sectional genera. Proposition 3.5 separates the exterior and polynomial factors, so that a nonzero polynomial product can indeed be combined with $r-1$ independent degree-one zero-divisors. In Lemma 4.1, distinct expansion choices yield distinct monomials; thus the carry-free criterion detects nonvanishing without an unaddressed cancellation problem. Theorem 4.2 then exhausts arbitrary products of linear polynomial classes by expressing them in the anchored basis. Proposition 4.3 correctly characterizes saturation of the polynomial degree bound, and the published manifold upper bound closes the argument for Theorem A. The block-of-digits argument in Proposition 6.1 proves both the residual upper limit for the method and its attainability. Corollary B follows from the established eventual affine formula, rather than from extrapolation of finite calculations.

The novelty distinction is supported by the relevant literature. Farber–Grant [1] supply the two-point weight machinery; Daundkar [2, Theorem 5.2] uses paired products for the sequential bounds. Cadavid-Aguilar and coauthors [3, Proposition 3.3 and Corollaries 4.8–4.9] provide the upper bound and the earlier binomial-coefficient-based computations. Minowa [4, §7] explicitly records the rationality question and the previously covered $s(m)=0$ cases. The asymmetric exponent allocation and its exact optimization here go beyond those paired computations, including examples with $s(m)>0$. The manuscript appropriately credits the imported weight estimates and upper bound. I found no substantive overlap with a published contribution in the supplied rStation snapshot.

The scientific communication is adequate for acceptance independently of correctness. The question, new mechanism, theorem statements, proof strategy, and limitations are identifiable, and the main text contains the decisive proofs. The tables illustrate the argument without replacing it. The metadata abstract is informative. Mathematical typesetting and several local assertions need correction, as detailed below, but they do not obscure the main contribution or require reconstruction of a missing central proof.

I reran the supplied verifier after inspecting its code and dependencies. All ten checks passed, including 66 direct truncated-polynomial comparisons and byte-identical regeneration of both data files. These are finite consistency checks, not verification of arbitrary parameters or of the topological weight theorem. In particular, failure to find a nonzero random product above the predicted degree is not a vanishing certificate; the manuscript's algebraic proof supplies that certificate. The computational evidence is reproducible and appropriately secondary to the proofs.

The following corrections should be made:

1. **The concluding coefficient claim in §5 has the wrong exterior degree.** The displayed product has $r-1$ degree-one factors, so its coefficient on $x_1\cdots x_r b_1^m\cdots b_r^m$ is zero. The relevant nonzero coefficient is on $x_2\cdots x_r b_1^m\cdots b_r^m$, with the stated binomial product up to sign. This is a local error in the explicit illustration: the preceding proof through Propositions 3.5 and 4.3 already establishes nonvanishing correctly.

2. **The cup-length justification in §2.4 is false.** For $m\geq1$, ordinary mod-$p$ cup-length of $L^{r-1}$ is $(r-1)(m+1)$, not $(r-1)(2m+1)$. The stated category value is standard, but requires an appropriate essentialness or category-weight justification and citation. Do not identify ordinary cup-length with weighted degree.

3. **Separate the elementary boundary cases.** Lemma 1.1(b) needs $m\geq1$, since $\mu(0)=0$ while $s(0)=0$. Corollary B includes $m=0$, although its proof invokes Theorem A, which excludes it; explicitly handle $L_p^1\cong S^1$ and $\mathrm{TC}_r(S^1)=r-1$. Keep $r\geq2$ explicit when $\mu(A)=0$. In Lemma 1.1(c), omit indices with $c_i=0$ from the maximum to avoid the undefined expression $0/0$.

4. **Narrow the methodological necessity claim.** Caveat (iv) and Remark 6.2 say that a sharper cohomology theory or Brown–Peterson analysis “would be needed.” What is proved is the ceiling for products of the specified linear classes with their nominal weights. This does not establish that every improvement must use another cohomology theory. State the proven limitation and present Brown–Peterson methods as a possible direction.

5. **Use conventional mathematical formatting and numbered citations.** Replace the undelimited formulas throughout the manuscript and metadata with LaTeX math, and replace the alphabetic citation keys with consistent numbered references. Update the bibliographic details for the Boutahir–El Houari–Rami article, whose published DOI is available: https://doi.org/10.17398/2605-5686.41.1.143. These are presentation and bibliographic corrections, not grounds for rejecting the otherwise clear argument.

References used for the principal comparisons:

[1] M. Farber and M. Grant, *Robot motion planning, weights of cohomology classes, and cohomology operations*, Proc. Amer. Math. Soc. 136 (2008), 3339–3349. https://arxiv.org/abs/0706.2497.

[2] N. Daundkar, *Group actions and higher topological complexity of lens spaces*, J. Appl. Comput. Topol. 8 (2024), 2051–2067. https://arxiv.org/abs/2304.07419.

[3] N. Cadavid-Aguilar, D. Cohen, J. González, S. Hughes, and L. Vandembroucq, *On the higher topological complexity of manifolds with abelian fundamental group*. https://arxiv.org/abs/2506.06229.

[4] Y. Minowa, *A strong lower bound for the topological complexity of lens spaces*, arXiv:2612.15373v1, 9 December 2026. https://arxiv.org/abs/2612.15373v1.
