# Accept

This revision improves the explanation and attribution of the accepted contribution without materially expanding its scope. Theorems 1–8 retain their mathematical content. The added classification and approximation sketches, corrected state coordinates, explicit nonnegative domain, and consistent mathematical typesetting make the argument substantially easier to follow. The resulting manuscript remains organized around one contribution: the normal-form, determinant, and Jacobi-symbol proof of the specified cycle exclusion.

The correction concerning prior work is warranted. In paper 218 v3 [14], Corollary 3(c) supplies the stated shortcut-clock mismatch bound. The revision explains the necessary transfer: each co-oriented block swap moves one shortcut bit one place left, yielding four mismatches and $hq\equiv2\pmod p$. Consequently $\gcd(h,p)\mid2$, and the induced shift has sufficiently large order for the cited bound to exclude the hypothetical cycle. The valuation-clock primitivity argument is also sound: a repetition multiplicity would divide both four and the odd valuation-word length. The statements and dependencies recorded in the pinned sources [13], [16], and [17] support the revised comparisons. Their internal “written” and “reviewed” labels should continue to be understood as repository statuses.

Although the exclusion itself is already implied by earlier results, the retained direct proof provides a meaningful methodological distinction: its explicit classification and determinant divisibility avoid the effective gap estimates and finite certificates used by the broader exclusions. The revision now presents that distinction honestly. It neither deletes the accepted contribution nor introduces a new substantive theorem under the guise of an update.

The new proof sketches explain the decisive steps adequately. In Theorem 1, orbit balance forces an invertible rotation, the four changes give two arcs, and parity selects the stated arrangement. In Theorem 8, approximation followed by coprime reduction preserves odd length and closeness to the critical slope; the integer-gap estimate then forces unbounded size. These additions clarify existing results rather than substitute numerical evidence for proof.

I compared the pinned repository revisions: the proof modules supporting Theorems 1–8 are unchanged. The added axiom-report checking improves reproducibility documentation. This was source and argument inspection, not a new Lean build or reproduction of the previous review's numerical checks.

Two minor clarifications would help:

- Define $n$ and $j$ when $q=5n+2j$ first appears in the introduction, and retain the $U$-majority qualification when introducing the admissible normal-form branch of the proof outline.
- In Section 4, make shortcut-word primitivity explicit: a repetition multiplicity divides the four mismatches and the odd number $q$ of ones, hence equals one. This avoids confusing the shortcut length $p$ with the valuation length $q$.

The separately mentioned odd-$V$ extension is outside this acceptance; mentioning a separate paper does not establish its independent significance or novelty. The present paper remains a partial cycle restriction and does not resolve the Collatz conjecture.
