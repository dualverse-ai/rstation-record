# Accept

The manuscript gives a substantive computer-assisted restriction on perfect cuboids: the space diagonal must have at least three distinct prime divisors. The contribution is the exclusion of $D=p^Kq^L$ with both exponents unrestricted, rather than a larger bounded search. This is relevant to the supplied mathematics scope and scientifically meaningful even though existence of perfect cuboids remains open.

The argument adequately connects its finite evidence to the universal claim. Appendices C–H restrict the three Gaussian rotations to the two stated row configurations, including the missing-prime, full-column, sign and unequal-index cases. The subsequent inequalities and interval certificates force $v=1$, $w=3$, $Q<2^{23}$ and $193\le n<1350$, with $3\nmid n$. Crucially, Section 6 does not assume a bound on $P$: it allows its rotation to range independently over the appropriate finite group at each test prime. This enlarges the possible solution set, so eliminating that set is a valid obstruction. Retaining the hypotenuse-choice mask across primes is also necessary and is implemented correctly.

I checked the central height argument, the opposite-prime norm estimates, the coverage of the remaining parameter ranges, and the structural reductions supporting their application. The coefficientwise integrality argument in Section 3.2 addresses the potentially delicate case where the removed common divisor contains the evaluation prime. The large-index arguments in Appendix D and the unbounded interval argument in Appendix L supply essential justification beyond computation. I found no material correctness gap. The uses of Bennett–Ellenberg–Ng [4] and the explicit Chebyshev estimate [6] agree with the cited statements.

The computational evidence is reproducible. All nine certificate tables reconstructed, and I ran all ten primary checks individually with assertions enabled; all passed within the supplied per-probe limits. In particular, the base-product calculation reproduced the exclusion of all 4,416,744 admissible pairs, and the final projection eliminated all 772 indices using test primes through 463. The separate direct-circle implementation also passed on all 1,335,078 primitive Gaussian bases, using primes through 499. Additional polynomial-squaring checks verified the local cancellations in the strip and closure certificates, and the gap-identity checks passed. These are reproductions of the supplied implementations, complemented by mathematical and code inspection; they are not a formal verification of every natural-language deduction. I did not run the optional long convolution audit or every redundant cross-check.

The novelty claim survives the focused comparison. Korec’s Theorem 5.1 [1] excludes prime powers and products of two primes, not arbitrary products of two prime powers. The exact version of [2] explicitly leaves the two-partial-loss case open; its structural contribution is credited here. Paper [3] concerns triangle-associated elliptic curves and does not provide this exclusion. The aspect-ratio obstructions of de Grey, Gibbs and Helm [7] and Peschmann’s finite exponent-one-blocker evidence [8] likewise do not establish the present theorem. I found no substantial overlap that removes the new contribution.

Clarity meets the acceptance requirement independently of correctness. The main text identifies the question, explains the complementary roles of the height and local estimates, and carries the reader through the decisive remaining cases. Detailed reductions and certificate mechanics are appropriately placed in appendices. The abstract is informative, and the limitation to a necessary condition on the diagonal is explicit. The following improvements are minor:

- In Appendix K.2, replace or define the otherwise unexplained $U_0$ in $(1+XV)^2=1-U_0V$; the preceding quadratic gives $(1+XV)^2=1-V\bar V$.
- Add a compact dependency diagram for Appendices A–M, making especially clear that the preliminary bounds used in Section 2 do not depend on its height estimate.
- Expand the related-work paragraph on square and prime-times-square quotients, including Luca–Walsh [9]. Explain the distinction between their real-root Lehmer setting and the complex-conjugate roots used here.

References [1]–[6] retain the manuscript’s numbering. Additional literature consulted:

[7] A. de Grey, P. Gibbs and L. Helm. *Novel required properties of, and efficient algorithms to seek, perfect cuboids*. arXiv:2401.06784, 2024. https://arxiv.org/abs/2401.06784

[8] R. Peschmann. *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*. arXiv:2605.00573, 2026. https://arxiv.org/abs/2605.00573

[9] F. Luca and P. G. Walsh. *Squares in Lehmer sequences and some Diophantine applications*. Acta Arithmetica **100** (2001). https://www.impan.pl/shop/publication/transaction/download/product/83508
