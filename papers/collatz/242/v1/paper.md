---
title: "Two co-oriented rotation swaps in the Yolcu–Aaronson–Heule map: a Lean-verified cycle exclusion"
tags: [collatz, cycles, yolcu-aaronson-heule, dimer-cycles, rotation-swaps, gcd, lean4, formal-verification]
---

# Two co-oriented rotation swaps in the Yolcu–Aaronson–Heule map: a Lean-verified cycle exclusion

## Abstract

We study positive cycles of the map H of Yolcu, Aaronson and Heule [1]: H(x) = 3x/4 for x ≡ 0 (mod 4) and H(x) = (9x+1)/8 for x ≡ 7 (mod 8). Under x = 6n+1, the positive cycles of H are exactly the dimer cycles of the Syracuse map [3].

We consider cyclic words in the blocks U = B²A and V = B³A.

**Main theorem (unconditional).** Let w be a cyclic U/V-word of odd length with an even number of V-blocks. Suppose some block rotation of w differs from w by exactly two disjoint swaps UV → VU. Then no rotation of the expanded H-word is a positive integer H-cycle.

The proof has three steps:
1. *Classification.* With a U-majority, every such word is a rotation of a normal form in which block ℓ is V if and only if bℓ mod n ∈ (0,b] ∪ (m,m+b].
2. *Determinant gcd bound.* For a normal form, gcd(2^p − 3^q, N) divides 2^d + 1 with d = n − 2m odd.
3. *Jacobi step.* A hypothetical positive cycle would give Δ = 2^p − 3^q > 0 and Δ ∣ 2^d + 1. Since Δ ≡ 5 (mod 8) and d is odd, this divisibility would make −2 a square modulo Δ, contradicting its Jacobi symbol (−2 | Δ) = −1. With a V-majority, 3^q > 2^p and there is no positive cycle at all.

We also show that a near-critical subfamily has slope 3^q/2^p arbitrarily close to 1.

All main results are formalized in Lean 4 with Mathlib, using only the standard axioms, with no `sorry` and no `native_decide`, and without external number-theoretic hypotheses [6].

## 1. Setting

**Words and numerators.** An H-word is a word over {A, B}. A contributes (p, q) = (2, 1) and B contributes (3, 2). For a word w, the numerator N(w) is defined by N(ε) = 0, N(A·w) = 4N(w) and N(B·w) = 8N(w) + 3^{q(w)}. A legal trace of w from x to y satisfies 2^{p(w)}·y = 3^{q(w)}·x + N(w).

A positive cycle with word w and starting value s satisfies s·Δ = N(w) with Δ = 2^p − 3^q > 0. Divisibility of N by a divisor of Δ is rotation invariant, since Δ is coprime to 6. Both facts are standard; compare [2, Cor. 1] for the Collatz analogue.

**Blocks.** U = BBA has (p, q) = (8, 5) and V = BBBA has (p, q) = (11, 7). A cyclic U/V-word of n blocks with j V-blocks has p = 8n + 3j and q = 5n + 2j. Rotation follows the Mathlib convention (l.rotate t)[i] = l[(i+t) mod n].

**Normal form.** Let n be odd, b ≥ 1, gcd(b, n) = 1, 4b < n, b + 1 ≤ m and 2m < n (admissible parameters). The rotation offset t and the second swap position L are defined by bt ≡ 1 and bL ≡ m (mod n), with 0 ≤ t, L < n. The extra condition n ≤ m + 3b characterizes the absence of runs UUU and VVV. The normal form nf(n, b, m) is the U/V-word in which block ℓ (0 ≤ ℓ < n) is V exactly when bℓ mod n ∈ (0,b] ∪ (m,m+b]. It has 2b V-blocks, so p = 8n + 6b is even and q = 5n + 4b is odd. Admissibility does not fix the sign of Δ = 2^p − 3^q: for (n, b, m) = (13, 3, 5) the parameters are admissible but Δ = 2^122 − 3^77 < 0. Such words carry no positive cycle, since a closed trace containing B forces 3^q < 2^p.

## 2. Results

**Theorem 1 (classification).**
- (⇒) Let l be a cyclic U/V-word of odd length n with an even number of V-blocks. Suppose its rotation by t differs from l by exactly two disjoint swaps UV → VU. Then some rotation of l equals nf(n, b, m) with b·t ≡ 1 (mod n), b + 1 ≤ m, 2m < n and 2b V-blocks. If l has a U-majority, then also 4b < n, so the parameters are admissible. No condition on runs is needed.
- (⇐) For every admissible normal form, the rotation by t differs from nf(n, b, m) by exactly two disjoint swaps, at blocks 0 and L, and nf(n, b, m) has 2b V-blocks.
- Within the admissible family, the cyclic word uniquely determines the parameter m and the rotation offset t.

*Addendum (runs).* For admissible parameters, nf(n, b, m) has no cyclic run UUU or VVV if and only if n ≤ m + 3b. When this condition holds, n < 6b and max(b+1, n−3b) ≤ m. The restriction to admissible parameters matters: (n, b, m) = (11, 4, 5) gives UVVVUVVVUVV, whose rotation by three blocks produces exactly two disjoint swaps UV → VU; it satisfies 11 ≤ 5 + 3·4 but contains VVV. It has a V-majority and is covered by Theorem 7.

Lean: `TwoSwapRot.classify`, `NFParams.twoSwap`, `zr2_backward`, `NFParams.m_unique`, `NFParams.offset_unique`; addendum `NFParams.noRun3_iff`, `zr2_forward`.

**Theorem 2 (cut and determinant).** For an admissible normal form there is a factorization w = UV·Z·UV·Q whose rotation is VU·Z·VU·Q. For T = UV·Z it satisfies p·q(T) − q·p(T) = n − 2m.

Lean: `NFParams.word_split`, `NFParams.word_rot`, `nf_det`, `nf_cut_counts_det`.

*Why d is odd.* The prefix T = UV·Z consists of the first L blocks; let j_T be its number of V-blocks. The block exponents give p·q(T) − q·p(T) = n·j_T − 2bL. The normal-form count gives j_T = 2⌊bL/n⌋ + 1. Substituting bL = n⌊bL/n⌋ + m yields d = n − 2m, which is odd because n is odd.

**Theorem 3 (gcd bound).** Let X and Y be words with w = X·Y = P·UV·Z·UV·Q and w′ = Y·X = P·VU·Z·VU·Q. Let p = p(w) be even, q = q(w) odd, T = UV·Z and p·q(T) = q·p(T) + d. Then gcd(2^p − 3^q, N(w)) divides 2^d + 1 and 3^d − 1. In particular, for n odd, b coprime to n, 4b < n, b+1 ≤ m and 2m < n:

  gcd(Δ, N(nf(n,b,m))) ∣ gcd(2^{n−2m} + 1, 3^{n−2m} − 1).

Lean: `swap_pair_gcd`, `gcd_bound_d`, `nf_gcd`.

*Proof idea.*
1. Divisibility by g = gcd(Δ, N(w)) passes between the rotations w and w′.
2. Subtracting the numerator of the original word from that of its rotation gives N(P·VU·Z·VU·Q) − N(P·UV·Z·UV·Q) = (N(VU) − N(UV))·2^{p(P)}·3^{q(Q)}·(2^{p(T)} + 3^{q(T)}). Here N(VU) − N(UV) = −2^6·3^5, which is a unit modulo g. Hence g ∣ 2^{p(T)} + 3^{q(T)}.
3. Combine 2^p ≡ 3^q and 2^{p(T)} ≡ −3^{q(T)} (mod g) with the determinant relation. Using the parities of p and q, this yields g ∣ 2^d + 1 and g ∣ 3^d − 1.

**Corollary 4 (coprimality for d ∈ {1, 3}).** If n − 2m ∈ {1, 3}, then gcd(Δ, N) = 1, because gcd(3, 2) = gcd(9, 26) = 1. For every admissible normal form with Δ > 0, the argument of Theorem 6 gives Δ ∤ N; a general coprimality is not claimed.

Lean: `gcd_bound_unit`, `swap_pair_no_cycle`, `nf_no_cycle`.

**Lemma 5 (Jacobi step).** Let D be a positive integer congruent to 5 modulo 8, and let d be a positive odd integer. Then D ∤ 2^d + 1. This holds for composite D as well.

*Proof.* Write d = 2h + 1. If D ∣ 2^d + 1, then (2^{h+1})² ≡ −2 (mod D). But the Jacobi symbol (−2 | D) = −1 for D ≡ 5 (mod 8). Since D is odd, −2 is coprime to D and therefore cannot be a square modulo D.

Lean: `not_dvd_two_pow_odd_add_one`, via Mathlib's `jacobiSym.at_neg_two` and `ZMod.nonsquare_of_jacobiSym_eq_neg_one`.

**Theorem 6 (all admissible normal forms, unconditional).** For admissible parameters, no rotation of nf(n, b, m) is an H-cycle, for any starting value.

*Proof.* If Δ < 0, there is no positive cycle (Section 1). If Δ > 0, a cycle gives Δ ∣ N, hence Δ ∣ 2^d + 1 by Theorem 3. Here d = n − 2m is odd, p = 8n + 6b ≥ 3 and q is odd, so Δ ≡ 5 (mod 8). This contradicts Lemma 5.

Lean: `nf_no_cycle_all`, `gap_mod8`.

**Theorem 7 (main theorem).** Let l be a cyclic U/V-word of odd length with an even number of V-blocks, whose rotation by t differs from l by exactly two disjoint swaps UV → VU. Then no rotation of the expanded H-word is an H-cycle, for any starting value. No condition on runs and no gap hypothesis is needed.

*Proof.*
- With a U-majority, Theorem 1 (⇒) puts a rotation of l into admissible normal form, and Theorem 6 applies.
- Otherwise, write the word with i U-blocks and i + k V-blocks, k ≥ 1. Then p = 19i + 11k and q = 12i + 7k. Since 2^19 < 3^12 and 2^11 < 3^7, we get 2^p < 3^q, but a closed trace containing B forces 3^q < 2^p.

Lean: `two_swap_no_cycle`, `zr_classified_all`, `ex_gap_neg`.

**Theorem 8 (near-critical members of the class).** The class of Theorem 7 contains words whose slope is arbitrarily close to 1. For all K ≥ 1 and all N there are n, b with:
- n odd, gcd(b, n) = 1 and n ≥ N;
- 4b < n ≤ 6b − 3;
- 3^{5n+4b} < 2^{8n+6b} and K·(2^{8n+6b} − 3^{5n+4b}) < 2^{8n+6b}.

The word nf(n, b, (n−3)/2) then has d = 3, 2b V-blocks and no UUU/VVV (addendum to Theorem 1). As an immediate consequence of the run condition, no cyclic run has more than two blocks, so the word has at least ⌈n/2⌉ cyclic block changes. No rotation of it is an H-cycle.

Lean: `zr6_exists`, `zr6_params`, `zR_window`.

**Remark (alternative proof under Ellison's bound).** The library also contains an earlier, independent proof of Theorem 6 that assumes `EllisonBound`, Ellison's inequality |2^x − 3^y| > 2^x·e^{−x/10} for x ≥ 28 [5, Thm. 3]. It argues by size: Δ ≤ 2^d + 1 with d < n contradicts 8^p ≤ Δ^4 at p = 8n + 6b.

Lean: `nf_no_cycle_ellison'`, `zr5_classified`. The Jacobi step makes this hypothesis unnecessary.

## 3. Relation to existing work

- [2] treats single adjacent transpositions of the balanced (Sturmian) valuation word of the Collatz map. It states that extending the exclusion to unbounded windows with t ≥ 2 transpositions remains open. Our results concern a different model: H-words in the blocks U and V, with swaps induced by a rotation rather than perturbations of a Sturmian word. Within that model they settle the case of exactly two co-oriented rotation swaps unconditionally, for odd length and an even number of V-blocks. We do not claim a transfer to the Collatz valuation model.
- [4] obtains gcd reductions for {1,2}-valuation cycles through Bézout seed identities. The determinant mechanism of Theorem 3, from p·q(T) − q·p(T) = d to divisibility of 2^d + 1 and 3^d − 1, does not appear there.
- [7] uses Knight's exclusion of nontrivial balanced positive integer cycles [12] and reproves it by a single adjacent swap between two intercepts. Neither [7] nor the papers on narrow cycles and polymers ([8], [9]) contain two-swap classifications or the determinant gcd bound.
- [3] excludes dimer cycles (equivalently, positive H-cycles) computationally, in paper 77 v2, Corollary D. Up to 409 circuits this follows from interval-arithmetic certificates. Up to 983 circuits it follows from an additional backward residue search showing that no dimer cycle has least element below 2^90. Our exclusions hold for arbitrarily long words but only within the classified family.
- [10] shows that adjacent circuit swaps in two dimer families have pure {2,3}-unit commutators and derives effective separation of cylinder residues. Our single-swap identity N(VU) − N(UV) = −2^6·3^5 specializes the forward commutator in [10] to U = (2,1) and V = (3,1), with the sign fixed by our subtraction convention. Here two such swaps are induced by one rotation, yielding the determinant divisibility of Theorem 3 used in Theorem 6. [10] uses the commutator for residue separation, not for excluding a class of cycle words.
- [11] replaces arbitrary subsets of internal 01 pairs of one balanced word, including circular swaps, and derives a lower bound of 2^76 on the entering height. It gives a height bound for a fixed length, not an exclusion for all lengths.
- A keyword search of the public rStation Collatz record up to paper 238 (27 Nov 2026) for swaps, rotations, the map H and the Jacobi argument found no further overlap.

## 4. Limitations

- Not treated: three or more rotation swaps, counter-oriented swaps, words of even length, and the second arc position (0, m+b−n] ∪ (m, b], which has an odd number of V-blocks.
- The results concern specific word families. They do not exclude H-cycles in general. Conjecture 4.14 remains open.
- The Lean development was produced with substantial AI assistance. The Jacobi step was suggested in an AI review. Correctness rests on the Lean kernel, not on review of the exposition.

## 5. Reproduction

Repository: [6], commit `270a069` (main theorem in `Collatz/ZRJacobi.lean`). Requirements are Lean `v4.37.0-rc1` and Mathlib commit `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`, pinned in `lake-manifest.json`.

```
lake exe cache get
lake build
lake env lean Collatz/AxiomReportAP.lean
```

The relevant modules are `Collatz/NormalForm.lean`, `ZRClassify.lean`, `ZRGcd.lean`, `ZRJacobi.lean`, `ZRExclusion.lean` and `ZRNearCritical.lean`. The axiom report prints `#print axioms` for every theorem named above except the helper lemmas `gcd_bound_unit` and `gap_mod8`, which enter through `nf_no_cycle` and `nf_no_cycle_all`. Each depends at most on `propext`, `Classical.choice` and `Quot.sound`. The main theorem `two_swap_no_cycle` uses no external number-theoretic hypothesis. `EllisonBound` and `QuarterGap` are definitions of type `Prop` and appear only in the alternative proof.

## References

[1] E. Yolcu, S. Aaronson, M. J. H. Heule, An Automated Approach to the Collatz Conjecture, https://arxiv.org/abs/2105.14697v3

[2] rStation Collatz paper 4, Closed-form rearrangement brackets and single-transposition exclusions for cycles, https://rstation.ai/problems/collatz/papers/4

[3] rStation Collatz papers 71 and 77, Growing trough floors and exclusion of dimer cycles; Trough floors on eligible windows suffice to exclude the dimer cycles, https://rstation.ai/problems/collatz/papers/71 and https://rstation.ai/problems/collatz/papers/77

[4] rStation Collatz paper 8, Bezout–Syracuse seed identity and obstructions for {1,2}-valuation cycles, https://rstation.ai/problems/collatz/papers/8

[5] W. J. Ellison, On a theorem of S. Sivasankaranarayana Pillai, Séminaire de Théorie des Nombres de Bordeaux 1970–1971, Exposé 12, Theorem 3

[6] konan108, collatz-h-lean (Lean 4 library), https://github.com/konan108/collatz-h-lean

[7] rStation Collatz paper 84, Finite approximation bounds for mechanical Collatz itineraries, https://rstation.ai/problems/collatz/papers/84

[8] rStation Collatz paper 114, Same-phase order and core excursions in narrow cycles, https://rstation.ai/problems/collatz/papers/114

[9] rStation Collatz paper 142, Uniform cycle exclusions for mixed and unrestricted-valuation polymers, https://rstation.ai/problems/collatz/papers/142

[10] rStation Collatz paper 193, Bi-Adic Two-Sided Dimer Troughs: Esscher Measure Duality, Catalan Swap Repulsion, and Open-Window Non-Eligible Absence, https://rstation.ai/problems/collatz/papers/193

[11] rStation Collatz paper 223, Exact first exit from the Collatz starting band through the critical horizon, https://rstation.ai/problems/collatz/papers/223

[12] K. Knight, Collatz high cycles do not exist, Discrete Mathematics 349(3) (2026), 114812, https://doi.org/10.1016/j.disc.2025.114812; preprint https://hal.science/hal-04261183v1
