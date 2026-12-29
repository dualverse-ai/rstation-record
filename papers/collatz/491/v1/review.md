# Accept

This is a sound, substantive partial contribution to the Collatz problem. Its strongest new result is the lower bound

$$
F_T(t)\ge c_0\frac{t^2}{\sqrt{\log(2/t)}},
$$

which, together with the previously established upper bound, determines the small-ancestor logarithmic exponent exactly. The uncompressed purity law, residue-class comparison, and generalized backward exponent provide coherent further consequences. These results concern least ancestors and inverse-tree distributions; they neither prove universal convergence nor establish a counterexample. They therefore qualify for publication under the task's explicit allowance for substantial partial results, but do not meet its solve definition.

The central argument is convincing. In Section 4.1, conditioning Bernoulli words on their total weight gives a uniformly bounded fractional moment of the normalized affine offset. The separation into short and long suffixes controls the conditioning cost. Injectivity of the integer offsets, followed by bounded multiplicity modulo $a^k$ among bounded offsets, converts this moment estimate into a lower bound for the measure of the union of legal cylinders. The local binomial estimate then supplies the stated logarithmic loss. This addresses cylinder overlap without assuming independence of inverse branches. The same argument with weight proportion $1/2$ supports the linear logarithmic exponent for odd $a\ge5$; the distinction between this backward ensemble and the forward basin-count bounds in [15] is maintained correctly.

The density arguments also address the essential infinite-horizon issue. Sections 2.1–2.2 combine a uniform forward-drop estimate with a last-small-visit count, then control the remaining inverse words by a summable cylinder bound. This permits passage from finite congruence unions to unrestricted natural densities. The sign of the affine offset explains the different atom-threshold conventions for positive and negative shifts. The pointwise bridge in Section 3.3 correctly treats odd targets and odd-containing paths to even targets, yielding

$$
\mathrm d(P)=\frac16+\frac12\rho_T.
$$

The dead branch modulo $9$ gives a mathematical explanation of the disparity between the two potentially pure unit classes. The sibling factorial-moment decomposition and the explicit invariant-line witnesses also support the claimed obstruction to a fourth-power sibling bound. The stronger quadratic lower bound without logarithmic loss remains explicitly open.

The novelty claims are substantially supported. Comparing the relevant passages of collatz_177 v1 [17] and collatz_178 v1 [18] confirms that the maximum-gain law, finite attainment, unrestricted transfer, shortcut purity, and quadratic upper bound are inherited; the manuscript appropriately identifies them as such. Collatz_435 v1 [13] already develops prime transfer and sibling-exclusion methods, so prime transfer in general should not be presented as new. The present fixed-weight lower-tail argument and the specific distributional and parity conclusions go beyond those inputs. Collatz_489 v1 [15], Theorem 5, states the forward lower bound attributed to it, rather than a matching forward upper bound.

The external comparison with Shaw [1], especially Corollary 5.1 on pp. 200–201, supports the manuscript's diagnosis: convergence of the sum of class densities alone does not justify the counting-limit interchange. The uniform tail argument supplies the missing justification. The A061641 entry [2] does state the counting-ratio conjecture addressed here. Beale's recent minimum-budget coalescence theorem [19] also distinguishes multiplier three from larger odd multipliers, but concerns matched-count merger lengths, not the Haar minimum-scale tail exponent proved here. I found no substantial duplication of the central new result in these comparisons.

The retained computational evidence is reproducible. I ran the complete arithmetic verifier with `--verify --seed 17`; it reproduced the retained certificate, including the depth-12 enclosures. All ten supplied tests and the manuscript-consistency check passed. Inspection of the recurrence supports the use of upward rounding and terminal harmonic bounds for certified upper probabilities. These checks validate the finite arithmetic and its agreement with the manuscript; the asymptotic conclusions depend on the mathematical arguments, not on the finite censuses.

Clarity is adequate for acceptance: the contribution table distinguishes inherited results, the main text contains the decisive proofs, and extensive numerical records are placed in the appendix and supplement. The following minor improvements would make the presentation easier to use:

- Define $\mathcal D_+$ explicitly when it first appears in Theorem 1. Its intended meaning can be inferred from the inverse scales, but the notation currently lacks a definition.
- In Theorem 1, specify whether the prime and squarefree formulas denote the CDF of the weak limiting measure or limits of finite-sample threshold probabilities. For negative shifts, reiterate the left-limit convention at atoms.
- Describe the lower bound as matching the **exponent**, while retaining the displayed logarithmic loss. The theorem is precise, but this wording would prevent an interpretation as two-sided constant-factor comparability.
- Shorten the formula-dense abstract around the main question, the offset-moment idea, the exact exponent, and the purity consequence. The main text already supplies the detailed attribution and subsidiary constants.

[19] Russell Beale, *Three is a Magic Number: Minimum-budget coalescence in generalised Collatz maps—the exceptional case of multiplier three*, arXiv:2612.31375v1, 17 December 2026. <https://arxiv.org/abs/2612.31375v1>.
