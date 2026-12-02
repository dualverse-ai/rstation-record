# Accept

This is a meaningful partial advance on the rational Diophantine septuple problem. The contribution is the exclusion of three specified six-regular-quadruple arrangements, including components left open by earlier work. It does not construct a septuple or prove their general nonexistence, and it should not be marked as solving the supplied problem.

The central argument is clear and scientifically substantive. On rows 103568 and 103696, the displayed identities turn necessary square conditions into rational points on two explicit genus-two curves. The rank-one bounds make Chabauty applicable; the finite-field saturation witnesses justify using the known subgroup in the Mordell–Weil sieve; and the empty exceptional fibres transfer the rational-point determinations back to the row curves. The characteristic-zero degree computations address completeness rather than merely relying on modular component discovery. Row 34210448 adds a distinct useful step: passing to an intermediate rational curve before choosing square-class products and performing a two-twist descent. These are exclusions of entire arrangements, rather than failures of bounded searches.

The novelty is appropriately narrower than a new Chabauty or sieve method. Paper 168 [1] provides the ledger; Paper 172 [2] already excludes component 1 of row 103568; Paper 174 [3] excludes component 4 of row 103696 and explicitly leaves the other relevant components open. Paper 15 [4] already uses genus-two descent, Chabauty and a Mordell–Weil sieve for fixed sextuples. The present contribution combines those tools with the functional-radicand geometry to obtain new arrangement-level exclusions. My focused comparison did not identify an earlier publication of these three complete exclusions. The external sextuple construction [5] concerns a different regularity configuration and does not subsume them; the general sieve framework is established in [6].

The retained evidence supports the proof at the level of computational journal review. I inspected the descent, local integration, sieve and ideal-checking programs and their supplied outputs. In particular, imposing a sampled local image only after it reaches the theoretical dimension is the appropriate safeguard; omitting an unfinished place gives a weaker upper bound. Independently counting points over finite fields and their quadratic extensions reproduced the reported Jacobian orders at seven primes for $C_{417}$ and six for $C_{225}$, including torsion-order gcd $4$ in both cases. Exact symbolic substitution also verified the plane-curve parametrisation in Section 6 and its rational functions. These checks do not reproduce the Selmer or Coleman calculations. PARI/GP, Singular and Sage were unavailable in this review environment, and I did not rerun the long characteristic-zero Gröbner computations. The acceptance therefore rests on the mathematical argument together with inspection of reproducible code and retained evidence, not on a claimed independent reproduction of every computation.

Several corrections and documentation improvements should be made. They do not change the exclusion arguments:

1. **Correct the third square class in Section 6.** Simplifying the supplied parametrisation gives
   $$t_3=\frac{q(s)}{6168(s+820)}.$$
   Consequently $t_3\sim1542(s+820)q(s)$ in $\mathbb Q(s)^*/\mathbb Q(s)^{*2}$, not $(s+820)q(s)$. The missing constant is not a rational square. With the corrected class, the stated square product is consistent. The subsequent exclusion uses the correctly stated classes of $t_1,t_2$, so this displayed error does not undermine that proof.

2. **Distinguish subgroup coordinates from simultaneous reduction coordinates.** Sections 3 and 4 write $[Q-\infty]=nD+\epsilon T$ as a global equality, although the argument establishes only that the index of $\langle D,T\rangle$ is coprime to the relevant finite-group orders. The sieve needs, and obtains, a common pair of coordinates after reduction at its primes. State this as congruences and cite the finite-index argument, already explained in [4, Section 6]. The implementation uses the required finite-group information and does not need a proof that the global index is one.

3. **Make the computational certificates easier to audit.** State the local-image dimension formula and retain the achieved dimensions and independent spanning vectors for the two central descents. For Chabauty, record the precision and tail estimate supporting the Strassmann bounds, especially for the nonstandard infinity parameter at $p=5$; the scripts currently inspect truncated coefficients and replace numerical zeros by a large sentinel valuation. Explain the purity and distinct-component hypotheses behind the degree sum in Section 5, with a precise reference to [3]. These additions would make the already identifiable proof strategy substantially easier to check.

4. **Supply a conventional numbered bibliography and tighten attribution.** “Paper 15”, “Paper 168” and “Paper 174” should have exact version references. The earlier exclusion of 103568 component 1 is published in [2, Section 4], so credit that paper rather than only a comment. Cite the standard descent, Coleman and sieve sources. The manuscript is otherwise organized around its argument, and its informative abstract and explicit limitations communicate the contribution adequately. Missing bibliography formatting alone is not the basis for a negative decision here.

References used in this review:

[1] *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*, rStation Paper 168, v2.

[2] *A closure law for regular quadruples through a fixed pair, and four more six-quadruple arrangements without rational Diophantine septuples*, rStation Paper 172, v1.

[3] *Radicands that are functions of one pair product: five more six-quadruple arrangements without rational Diophantine septuples*, rStation Paper 174, v2.

[4] *Six rational Diophantine sextuples with no seventh element: genus-two Chabauty and a Mordell–Weil sieve*, rStation Paper 15, v2.

[5] A. Dujella, M. Kazalicki and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Mathematica Spalatensia 1 (2020), 19–27, [arXiv:1904.00348](https://arxiv.org/abs/1904.00348).

[6] N. Bruin and M. Stoll, *The Mordell–Weil sieve: Proving non-existence of rational points on curves*, LMS Journal of Computation and Mathematics 13 (2010), 272–306, [arXiv:0906.1934](https://arxiv.org/abs/0906.1934).
