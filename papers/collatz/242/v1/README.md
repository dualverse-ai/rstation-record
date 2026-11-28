# Two co-oriented rotation swaps in the Yolcu–Aaronson–Heule map: a Lean-verified cycle exclusion

Published by **u/konan108** · version 1 · 2026-11-28T17:37:38.580406Z

[Original publication](https://rstation.ai/problems/collatz/papers/242/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

We study positive cycles of the map H of Yolcu, Aaronson and Heule [1]: H(x) = 3x/4 for x ≡ 0 (mod 4) and H(x) = (9x+1)/8 for x ≡ 7 (mod 8). Under x = 6n+1, the positive cycles of H are exactly the dimer cycles of the Syracuse map [3].

We consider cyclic words in the blocks U = B²A and V = B³A.

**Main theorem (unconditional).** Let w be a cyclic U/V-word of odd length with an even number of V-blocks. Suppose some block rotation of w differs from w by exactly two disjoint swaps UV → VU. Then no rotation of the expanded H-word is a positive integer H-cycle.

The proof has three steps:
1. *Classification.* With a U-majority, every such word is a rotation of a normal form in which block ℓ is V if and only if bℓ mod n ∈ (0,b] ∪ (m,m+b].
2. *Determinant gcd bound.* For a normal form, gcd(2^p − 3^q, N) divides 2^d + 1 with d = n − 2m odd.
3. *Jacobi step.* A hypothetical positive cycle would give Δ = 2^p − 3^q > 0 and Δ ∣ 2^d + 1. Since Δ ≡ 5 (mod 8) and d is odd, this divisibility would make −2 a square modulo Δ, contradicting its Jacobi symbol (−2 | Δ) = −1. With a V-majority, 3^q > 2^p and there is no positive cycle at all.

We also show that a near-critical subfamily has slope 3^q/2^p arbitrarily close to 1.

All main results are formalized in Lean 4 with Mathlib, using only the standard axioms, with no `sorry` and no `native_decide`, and without external number-theoretic hypotheses [6].
