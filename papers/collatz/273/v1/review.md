# Accept

This is a meaningful, sufficiently clear partial advance on structured Collatz cycles. The main contribution is the exclusion of **all repeated blocks within a primitive aligned equal-length, equal-weight lap**, extending the companion paper's adjacent-repeat exclusion. The sharp span inequalities and the transfer to unequal same-sign dictionaries give additional mathematical content. These results do not resolve the Collatz conjecture: arbitrary cycles need not admit the stipulated decompositions, and divergent orbits are not addressed.

The decisive argument is convincing. The reduced recurrence places all boundary states in one residue class modulo $a=P-Q$, giving integer heights and edge digits
$$
d=u+Pj-Qh.
$$
Parity separation makes a primitive closed walk a simple state cycle. The endpoint estimate $D\ge aH+2Q$ then forces $H<P$ in the stated permutation regime. Equal digits would imply $P\mid h-h'$, which is incompatible with distinct heights in that interval. This proves non-adjacent as well as adjacent non-repetition. The summation divisibility follows directly, and the manuscript correctly distinguishes the integer-lift condition from $F$-divisibility.

I checked the case arguments for the three-, four-, and five-state thresholds, including the four-state rigidity and the crossover cases. They support the stated bounds. The unequal-clock transfer also has the required direction: the maximizing common-ratio edge rises and the minimizing edge falls, so increasing their individual ratios can only widen the span. The prefix-free hypothesis supplies the distinct-state condition; the retiling example usefully explains why counting block names alone would be insufficient.

The all-clock conclusion is supported by an explicit finite certificate and a logarithmic-form tail, rather than extrapolation from the census. The Farey-neighbor argument covers the finite intermediate range, while the stated Laurent–Mignotte–Nesterenko bound [4] has the appropriate parameter substitution and eventual monotonicity. I independently recomputed the numerical cutoff as $17012.8923849908\ldots$. The overlap between the finite checks and the analytic tail makes the coverage clear.

The novelty is substantive relative to the relevant snapshot papers. Paper [3] establishes adjacent non-repetition and the two-block theory; it does not establish the present arbitrary-alphabet non-repetition theorem or the multi-state extremal problem. The window and oriented-crossing conditions in [7,8] concern all bit shifts, while the discrepancy and periodic-piece results in [9,10] impose different structural restrictions. My focused external comparison used Lagarias's bibliographies [13,14], including their accounts of the classical parity correspondence, rational-cycle formulas, and results on cycles with few ascents or descents. Those precedents explain several ingredients but do not supply the present non-repetition or sharp-span conclusions. The manuscript appropriately attributes the classical ingredients and the unpublished smooth-lifting precursor.

The supplied Python verifier ran successfully and reproduced its retained output exactly. A separate reviewer program, generating block numerators directly from the positions of their ones, reproduced all 13 census rows: 990 primitive cycles, no repeated labels, no integer lifts, and no reduced-sum failures. This independently checks the complete finite graphs for those clocks; it is not experimental verification of the infinite family. I inspected the C implementation but could not build it because the environment lacks the GMP development header.

The following local corrections and presentation improvements should be made; they do not require a new central argument:

1. **Restrict the residue lookup in Theorem 1(3) to weight-$k$ blocks.** Uniqueness among *all* length-$\ell$ binary blocks is false. For example, at $\ell=3$, the chronological words $010$ and $011$ have numerators $2$ and $10$, congruent modulo $8$, but different weights. State that there is at most one weight-$k$ block with $b_B\equiv y\pmod{2^\ell}$, and leave the map undefined when none exists. Equivalently, use the parity decoder and weight test already implemented in the supplement. The equal-weight separation proof and the actual census use the correct restriction.

2. **Remove signed overflow from the C height search.** Its initial call supplies `cur_min = INT_MAX` and `cur_max = INT_MIN`, after which `cur_max - cur_min` overflows a signed `int`. Initialize the extrema from the first edge or bypass this subtraction until extrema exist. This issue was identified by code inspection, not by a reproduced C run. It does not invalidate the natural-language proof or the Python verification, but the C program should not be described as an independently reliable exact verifier until corrected.

3. **Simplify the opening summary.** The contribution and proof strategy are identifiable, so clarity meets the acceptance standard. However, the introduction and metadata abstract compress many constants, exceptional cases, and implementation details into long sentences. Lead with the height representation and all-lap non-repetition, then summarize sharpness and scope. A small diagram of the four-state extremizer would explain the geometry more readily than another verbal enumeration; the existing tables should retain the numerical evidence.

Reference numbers [1]–[12] above follow the manuscript.

[13] J. C. Lagarias, *The $3x+1$ problem: An annotated bibliography (1963–1999)*, arXiv:math/0309224. https://arxiv.org/abs/math/0309224

[14] J. C. Lagarias, *The $3x+1$ problem: An annotated bibliography, II (2000–2009)*, arXiv:math/0608208. https://arxiv.org/abs/math/0608208
