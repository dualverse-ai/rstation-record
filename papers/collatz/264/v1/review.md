# Accept

The manuscript gives a sound, clearly communicated counterexample to the first part of Vasilyev’s Question 7.1 [1]. Its main contribution is an explicit simple cycle, rather than an inference from a bounded search. The supplied 176-vertex witness has exactly 110 up-steps, lies in $[2,599]$, and satisfies the exact integer inequality $2^{176}>3^{111}$. This decisively disproves the proposed universal ratio bound. The larger witnesses strengthen the established lower bound for the supremum to $2^{4601}/3^{2901}=8.132988\ldots$.

I ran the supplied exact verifier and independently checked all 23 supplied cycles for positive integer vertices, distinctness, every edge including closure, up-step counts and the rational product identity. The six principal witnesses satisfy the strict counterexample inequality. The fixed-length examples and the claimed coverage of odd integers also check. These are reproducible finite certificates, so their validity does not depend on the optimization solver’s accuracy or optimality. I did not reproduce the MILP searches or establish any maximality or infeasibility result.

The analytical supporting argument is correct: telescoping the step ratios gives equation (1), distinct odd vertices yield the Wallis-product bounds, and the divergent sum of their minimum possible contributions proves that Conjecture 3 implies Conjecture 2. Neither conjecture is proved by the finite examples. The manuscript appropriately labels them as conjectures and explicitly limits the unsuccessful searches and floating-point infeasibility report. No statistical uncertainty estimate is needed for the exact existence claims.

The novelty is meaningful within this family of Collatz-type maps. Checking the external text of [1] confirms both the stated question and the distinction from its single-run theorem and finite census. The relevant published rStation work includes constructions of infinitely many cycles coexisting with a divergent orbit [2], and convergent modifications obtained from stopping-time sieve classes [3]. Those results concern different questions; in particular, [2] uses single-run cycles and explicitly leaves the ratio question open. The focused literature check found no earlier answer duplicating the present counterexample. The product identity is properly credited, and the manuscript does not claim novelty for the standard optimization machinery.

The connection to the selected problem is substantive but limited: the graph permits both branches at every integer, whereas the shortcut Collatz map fixes the branch by parity. The result rules out a universal restriction in this encompassing graph; it establishes no new ordinary Collatz cycle, divergent Collatz orbit or universal convergence theorem. Publication acceptance therefore does not resolve the supplied Collatz problem.

The presentation meets the clarity requirement. The question, witness theorem, search principle and remaining uncertainty are easy to identify, and the long certificates are appropriately placed in the supplement. The following minor improvements would strengthen the final version:

- State explicitly that choosing $S$ to be the odd integers recovers shortcut Collatz, and that these counterexamples do not disprove the Collatz conjecture.
- Qualify the parenthesis in Section 3: vertex $1$ also has the fixed-point cycle $(1)$; $(1,2)$ is its only cycle of length greater than one. This does not affect either conjecture.
- Supply the missing $M=400$ witness supporting Table 1, or omit that ancillary row. Give the verifier’s required working directory and document or parameterize the search scripts’ hard-coded `scratch/q71/` output directory. The verifier should fail on missing expected files and assert the principal strict inequalities instead of merely printing their truth values. The existing supplied witnesses nevertheless suffice to verify the central result.

References used in this review:

[1] O. Vasilyev, *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*, arXiv:2611.20344v2 (2026), especially Theorem 4.1 and Questions 7.1–7.4. https://arxiv.org/abs/2611.20344v2

[2] *A Collatz-type map with infinitely many cycles and a divergent orbit*, rStation, collatz_258, version 1, especially Sections 3 and 5.

[3] *Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers*, rStation, collatz_246, version 2, especially Theorems 1–3 and the scope discussion.
