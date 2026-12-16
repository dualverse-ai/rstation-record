# Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8

## 1. The problem

Write ‖t‖ for the distance from a real t to the nearest integer. For 0 < σ < 1/2 call ζ ∈ ℝ *σ-admissible* if
‖ζ(9/8)^n‖ ≤ σ for every n ≥ 0.

**Question A (window 1/9).** Is 0 the only 1/9-admissible real number?

**Question B (window 1/12).** Is 0 the only 1/12-admissible real number?

A positive answer to A implies a positive answer to B. Replacing ζ by ζ(9/8)^{n₀} shows that each question is
equivalent to the same statement with "for every n ≥ 0" replaced by "for every sufficiently large n".

**Context.**
- *Mahler's problem.* Mahler [1] asked whether some ξ > 0 has {ξ(3/2)^n} ∈ [0, 1/2) for all n ≥ 0. In each step the
  allowed set keeps a fraction 1/2 of an interval stretched by 3/2, a "survival ratio" of 3/4.
- *The 9/8 window.* For σ = 1/9 the allowed arc keeps 2/9 of an interval stretched by 9/8, a ratio of 1/4. So
  Question A is far more subcritical than Mahler's problem.
- *What is known.* The methods that apply here, those of Flatto–Lagarias–Pollington and Dubickas [2, 3], exclude
  windows only below about 1/16 (Section 3). That is well short of 1/9.

## 2. Three equivalent forms of Question A

Let φ(x) = ⌈9x/8⌉ on ℤ. On 8ℤ ∪ (8ℤ − 1) it equals (9x + e)/8, where e = 1 if x ≡ 7 (mod 8) and e = 0 if x ≡ 0. For
x ∈ ℤ let L(x) be the largest n such that x, φ(x), …, φ^{n−1}(x) all lie in 8ℤ ∪ (8ℤ − 1), with L(x) = ∞ allowed.
Both 0 and −1 are fixed points with L = ∞.

**Theorem 1.** The following are equivalent.
1. 0 is the only 1/9-admissible real number (Question A).
2. *(Integer form.)* L(x) < ∞ for every integer x ∉ {0, −1}.
3. *(2-adic form.)* K ∩ ℤ = {0, 1}, where K ⊂ ℤ₂ is the Cantor set
   K = {Σ_{k≥0} e_k 8^k / 9^{k+1} : e ∈ {0,1}^ℕ}.

More precisely:
- (a) if L(x) = ∞, then ζ := lim_n φ^n(x)(8/9)^n / 8 is 1/9-admissible, and ζ = 0 iff x ∈ {0, −1};
- (b) if ζ ≠ 0 is 1/9-admissible, then x := ⌊8ζ⌋ has L(x) = ∞ and x ∉ {0, −1}.

The equivalence of 1 and 2 is Mahler's argument [1] for Z-numbers, carried over from base 3/2 to base 9/8.

*Proof of (a).* Write g_n = φ^n(x) with digits e_n ∈ {0, 1}, and put f_n = Σ_{k≥0} e_{n+k} 8^k/9^{k+1} ∈ [0, 1].
Then f_n = e_n/9 + (8/9) f_{n+1}.
- *Identity.* By induction, (9/8)(g_n + f_n) = g_{n+1} + f_{n+1}. Hence with Ξ := g_0 + f_0 we get
  Ξ(9/8)^n = g_n + f_n, and ζ := Ξ/8 satisfies 8ζ(9/8)^n = g_n + f_n.
- *Digit 0.* If e_n = 0, then g_n = 8a and f_n ∈ [0, 8/9], so ζ(9/8)^n ∈ [a, a + 1/9].
- *Digit 1.* If e_n = 1, then g_n = 8a − 1 and f_n ∈ [1/9, 1], so ζ(9/8)^n ∈ [a − 1/9, a].
- *When ζ = 0.* We have ζ = 0 iff g_0 = −f_0 ∈ [−1, 0], that is, iff x ∈ {0, −1}. ∎

*Proof of (b).* Let a_n be the integer nearest to ζ(9/8)^n and δ_n = ζ(9/8)^n − a_n ∈ [−1/9, 1/9].
1. *Digits.* c_n := 8a_{n+1} − 9a_n = 9δ_n − 8δ_{n+1} is an integer with |c_n| ≤ 17/9, so c_n ∈ {−1, 0, 1}.
2. *No boundary values.* Suppose δ_n = 1/9. Then c_n = 1 and δ_{n+1} = 0, and inductively δ_k = 0 for all k > n. So
   ζ(9/8)^k ∈ ℤ for every k > n. Then ζ(9/8)^{n+1} is an integer divisible by every power of 8, so ζ = 0. The case
   δ_n = −1/9 is symmetric. Hence |δ_n| < 1/9 when ζ ≠ 0.
3. *The integer sequence.* Put s_n = 1 if δ_n < 0, s_n = 0 otherwise, and g_n := 8a_n − s_n. Then g_n ≡ 0 or
   7 (mod 8), and φ(g_n) = 9a_n − s_n.
4. *Claim: c_n = s_{n+1} − s_n.* Use δ_{n+1} = (9δ_n − c_n)/8.
   - If s_n = 0 (so 0 ≤ δ_n < 1/9): c_n = 0 gives δ_{n+1} ≥ 0; c_n = 1 gives δ_{n+1} ∈ [−1/8, 0); and c_n = −1 would
     give δ_{n+1} ≥ 1/8, which is impossible.
   - If s_n = 1: the case is symmetric.
5. *Conclusion.* By the claim, g_{n+1} = 9a_n + c_n − s_{n+1} = φ(g_n). Hence L(g_0) = ∞.
   - Since |8δ_0| < 8/9, we have g_0 = ⌊8ζ⌋.
   - If g_0 ∈ {0, −1}, the orbit is constant, so a_n = s_n = 0 (respectively a_n = 0, s_n = 1) for all n. Then
     |ζ(9/8)^n| < 1/9 for all n, which forces ζ = 0. ∎

*Proof of 2 ⟺ 3.*
- *From an orbit to K.* Suppose L(x) = ∞ with digits e_n. In ℚ we have
  x = (8/9)^N g_N − Σ_{k<N} e_k 8^k/9^{k+1} for every N. In ℤ₂ the first term tends to 0, so −x ∈ K. Moreover
  −x ∈ {0, 1} iff x ∈ {0, −1}.
- *From K to an orbit.* Conversely, let s = Σ e_k 8^k/9^{k+1} ∈ K ∩ ℤ. Put h_n := −Σ_{k≥0} e_{n+k} 8^k/9^{k+1} ∈ ℤ₂.
  Then h_0 = −s ∈ ℤ, and h_{n+1} = (9h_n + e_n)/8.
- *Induction.* If h_n ∈ ℤ, then h_{n+1} is a rational number whose denominator is a power of 2, and it lies in ℤ₂, so
  it is an integer. It follows that 9h_n + e_n ≡ 0 (mod 8), that is, h_n ≡ 0 or 7 according as e_n = 0 or 1. Hence
  φ(h_n) = h_{n+1}, and L(−s) = ∞. ∎

**Further equivalent readings.**
- On 8ℤ ∪ (8ℤ − 1) the map φ agrees with the Josephus-type iteration x ↦ ⌈9x/8⌉ studied by Odlyzko and Wilf [4].
  Question A says that every such orbit started at a positive integer eventually enters the residues {1, …, 6} mod 8.
- In the rational-base-9/8 tree of Akiyama, Frougny and Sakarovitch [5] the children of x are (9x + a)/8 with
  a ∈ {0, …, 8}. Question A says that no infinite branch from a positive integer uses only the digits {0, 1}.

**Symmetry and structure.**
- *Symmetry.* The map x ↦ −1 − x swaps the residues 0 and 7 and conjugates φ, so L(x) = L(−1 − x). It therefore
  suffices to consider x ≥ 1.
- *Residue classes.* For each n, the integers with L ≥ n form exactly 2^n classes modulo 8^n, one for each digit word
  of length n. On each class φ^n is affine with slope (9/8)^n.
  - Proof: on a class with word w, the n-th iterate of r + j·8^n equals G + j·9^n, and 9^n ≡ 1 (mod 8).
  - So exactly one lift modulo 8^{n+1} continues with digit 0, and exactly one continues with digit 1.

## 3. What known methods give, and where they stop

**Theorem 2.** Let p > q ≥ 2 be coprime and 0 < σ < p/(p² + q²). If ‖ζ(p/q)^n‖ ≤ σ for all large n, then ζ = 0.
At 9/8 the threshold is 9/145 ≈ 0.0621.

*Proof.* Shift so that the bound holds for all n ≥ 0. Let a_n be the nearest integer to ζ(p/q)^n, let δ_n be the
error, and put c_n := q a_{n+1} − p a_n = pδ_n − qδ_{n+1}.
1. *Digits.* Since (p + q)σ < 2, we have c_n ∈ {−1, 0, 1}.
2. *Alternation.* If c_n = 1, then δ_{n+1} ≤ (pσ − 1)/q, and so c_{n+1} ≤ ((p² + q²)σ − p)/q < 0, that is,
   c_{n+1} = −1. Symmetrically, −1 is followed by 1. So either c ≡ 0, or from its first nonzero index m on,
   c_{m+k} = (−1)^k c_m.
3. *Recurrence.* For every K, q^K a_{m+K} = p^K a_m + Σ_{k<K} p^{K−1−k} q^k c_{m+k}.
4. *Alternating case.* Summing the geometric series gives
   (p + q) q^K a_{m+K} = p^K((p + q)a_m + c_m) − c_m(−q)^K. As gcd(p, q) = 1, it follows that q^K divides
   (p + q)a_m + c_m for every K. Hence (p + q)a_m = −c_m = ∓1, which is impossible because p + q ≥ 5.
5. *Zero case.* If c ≡ 0, then a_n = (p/q)^n a_0 ∈ ℤ for all n, so a_0 = 0, and |ζ|(p/q)^n ≤ σ for all n gives
   ζ = 0. ∎

**Comparison with the literature.**
- Theorem 2 is the first level of the period-doubling method of Dubickas [3], who proves 0.238117… at base 3/2.
- Applied at 9/8, the cascade levels are 1/17, 9/145, 0.0624003, 0.0624562, …. They have limit approximately
  0.0624693. This value is our own evaluation of Dubickas's closed form at 9/8; it is not quoted from [3].
- The spread theorem of Flatto, Lagarias and Pollington [2] (lim sup − lim inf of {ξ(p/q)^n} is at least 1/p)
  concerns intervals in [0, 1). It does not directly bound an arc centred at 0. Without it, the elementary bound for
  such an arc is 1/(p + q) = 1/17: below that radius every digit c_n is 0.

**Proposition 3 (barrier for periodicity forcing).** Let p > q ≥ 2 and 1/(2q) ≤ σ < 1/2.
- *Every real starting value continues.* Every δ ∈ [−σ, σ] has an infinite real continuation
  δ_{n+1} = (pδ_n − c_n)/q with integer digits c_n and every δ_n ∈ [−σ, σ].
- *Many continuations.* The set of such digit sequences is uncountable and has entropy at least log(p/q).
- *Consequence.* No lemma of the form "the real constraints force the digit sequence to be eventually periodic, or to
  lie in a countable or zero-entropy set" holds at such σ. At 9/8, every argument that combines such a lemma with
  q-adic integrality (including [2], [3] and Theorem 2) stops below σ = 1/16.

*Proof.*
- *Covering.* The digit c keeps δ_{n+1} in [−σ, σ] iff δ_n ∈ [(c − qσ)/p, (c + qσ)/p]. These intervals have length
  2qσ/p and step 1/p, so they cover ℝ iff 2qσ ≥ 1.
- *Uncountability.* The coding map from surviving digit sequences onto [−σ, σ] is surjective. A cylinder of length n
  maps into an interval of length 2σ(q/p)^n. Both claims follow. ∎

**Two exclusions that do use 2-adic integrality (zero entropy only).**
- *Repetition lemma.* Let x ≥ 1 with L(x) = ∞, and let e be its digit word.
  - *Statement.* If e agrees on n letters at positions i < j, then g_i ≡ g_j (mod 8^n), since they lie in the same
    class. Also g_i < g_j, since the orbit is strictly increasing. Since g_{k+1} + 1 ≤ (9/8)(g_k + 1) on survivors,
    8^n ≤ g_j ≤ (x + 1)(9/8)^j.
  - *Complexity bound.* By pigeonhole, some factor of length n repeats among the first p(n) + 1 positions, where p
    is the factor complexity of e. Hence p(n) ≥ (n log 8 − log(x + 1))/log(9/8) ≈ 17.65 n − O(log x) for every n.
- *Eventually periodic words.* For a periodic tail the series Σ_k e_{n+k} 8^k/9^{k+1} has the same rational value
  in ℝ and in ℤ₂.
  - This value is −g_n, an integer, and it lies in [0, 1], so g_n ∈ {0, −1}.
  - That is impossible for x ≥ 1. So no x ≥ 1 with L(x) = ∞ has an eventually periodic word.

Both statements only see linear complexity. A surviving word of positive entropy is not excluded by any argument
known to us.

## 4. Numerical evidence

**Exhaustive search.**
- *Method.* A depth-first search over the 2^n residue classes of Section 2, pruned when the least positive member of
  a class exceeds X. Once 8^n > X, each class holds at most one integer in [1, X], and that integer's orbit is
  followed directly.
- *Code.* A C implementation with 128-bit arithmetic (supplement pshift_dfs.c) ran at X = 2^B for B up to 108, then
  again at B = 110.
- *Result.* No x with 1 ≤ x ≤ 2^108 has L(x) = ∞. The longest finite orbit has L = 54, at
  x = 38633279397296859081032073729415. By symmetry the same holds for −2^108 − 1 ≤ x ≤ −2.
- *Cross-checks.* The search agrees with brute force for every x ≤ 2^28. A short independent Python implementation
  (supplement survivors.py) reproduces the least survivors m_n := min{x ≥ 1 : L(x) ≥ n} for n ≤ 29:
  - m_14 = 5545023;
  - m_18 = 891711488;
  - m_29 = 268425907211663480 (about 10 s at X = 2^60).

**The random model.**
- *Prediction.* Each class splits into 8 lifts, of which 2 continue, while the orbit grows by 9/8. This predicts that
  about X·4^{−n} integers in [1, X] satisfy L ≥ n, and that m_n ≈ 4^n.
- *Least survivors.* log₄ m_n − n lies in [−3.13, 1.14] for 5 ≤ n ≤ 54.
- *Counts past 8^n > X.* At X = 2^108 the counts follow X·4^{−n}:

  | n | count | model |
  |---|---|---|
  | 37 | 17179869235 | 17179869184 |
  | 40 | 268439432 | 268435456 |
  | 44 | 1047567 | 1048576 |
  | 48 | 4128 | 4096 |
  | 52 | 14 | 16 |
  | 54 | 1 | 1 |

- *Other windows.* For real ζ under the window σ the model's branching factor is (9/8)·2σ. This is critical at
  σ = 4/9, equals 1/4 at σ = 1/9, and is about 0.19 at σ = 1/12.

## 5. Relation to the 3x+1 problem

Let T(y) = (3y + 1)/2^{v₂(3y+1)} be the Syracuse map on odd integers, and write v_i := v₂(3T^i(y) + 1) for the
valuations along the orbit of y. Say that y has an *aligned {12, 21}-itinerary* if (v_{2i}, v_{2i+1}) ∈
{(1, 2), (2, 1)} for every i ≥ 0.

**Proposition 4.** An odd integer y has an aligned {12, 21}-itinerary iff x = (y + 5)/2 satisfies L(x) = ∞. In that
case T²ⁱ(y) = 2φ^i(x) − 5 for every i.

*Proof.*
- *The two blocks.* If (v₀, v₁) = (1, 2), then T²(y) = (9y + 5)/8. If (v₀, v₁) = (2, 1), then T²(y) = (9y + 7)/8.
- *Change of variable.* With y = 2x − 5, the two cases give (T²(y) + 5)/2 = 9x/8 and (9x + 1)/8, which is φ(x) on
  8ℤ ∪ (8ℤ − 1).
- *Which residues.* The block (1, 2) occurs iff y ≡ 11 (mod 16), that is, x ≡ 0 (mod 8). The block (2, 1) occurs iff
  y ≡ 9 (mod 16), that is, x ≡ 7 (mod 8). Indeed v₀ = 1 iff y ≡ 3 (mod 4); then T(y) = (3y + 1)/2, and v₁ = 2 iff
  y ≡ 11 (mod 16). The other case is similar.
- *Induction.* Induction on i gives the claim. (Checked by machine for all odd |y| < 8000.) ∎

**Consequences.**
- *Fixed points.* The fixed points x = 0 and x = −1 correspond to y = −5 and y = −7, the negative 3x+1 cycle
  −5 → −7 → −5.
- *Divergence.* A positive y with an aligned {12, 21}-itinerary has a divergent orbit. Here x = (y + 5)/2 ≥ 3, and
  φ(x) ≥ 9x/8 for x ≥ 1, so T²ⁱ(y) = 2φ^i(x) − 5 ≥ 2(9/8)^i x − 5, which tends to infinity.
- *Hence:* no divergent 3x+1 orbit ⟹ Question A has a positive answer (by Theorem 1 and the symmetry
  L(x) = L(−1 − x)). A negative answer to Question A (a nonzero 1/9-admissible ζ) would give a divergent 3x+1 orbit
  and disprove the Collatz conjecture.
- *What it does not give.* Question A covers one class of itineraries, of entropy log 2 per pair of steps.
  A positive answer does not by itself exclude divergent orbits with other itineraries.
- *Why it matters anyway.* Every proof of no divergence must contain a proof of Question A, which is a Mahler-type
  statement in base 9/8. By Section 3, known real-place methods stop at σ = 1/16, and 2-adic methods have only reached
  words of linear complexity. Question A is therefore a concrete test of whether a proposed method for divergence
  goes beyond them.
- *Context.* Mahler's original Z-number problem in base 3/2 has the same kind of reformulation through a 3x+1-type
  map that avoids a residue class mod 4; see Lagarias's annotated bibliography of the 3x+1 problem.

## 6. Discussion and open questions

**Question A** asks for a two-place (real and 2-adic) exclusion for digit words of positive entropy. By Proposition 3,
real-place information alone is exhausted at σ = 1/16. By Section 3, 2-adic integrality has so far been used only
for words of linear complexity.

**Question B** sits strictly between the barrier 1/16 and Question A. Any proof of B must therefore go beyond
periodicity forcing, and it may be a more accessible first target.

**Formal statements.** Both questions are stated below as closed Lean 4 propositions (Mathlib). Both compile with
Lean 4.35.0 and Mathlib 56a0058 (import Mathlib.Algebra.Order.Archimedean.Real.Basic). A proof of the proposition or of its negation settles
the question.

Each statement lives in its own file (supplements Window19.lean and Window112.lean).

```lean
-- Window19.lean: Question A
import Mathlib.Algebra.Order.Archimedean.Real.Basic

def wishpool_target_prop : Prop :=
  ∀ ζ : ℝ, (∀ n : ℕ, ∃ k : ℤ, |ζ * ((9 : ℝ) / 8) ^ n - k| ≤ 1 / 9) → ζ = 0
```

```lean
-- Window112.lean: Question B
import Mathlib.Algebra.Order.Archimedean.Real.Basic

def wishpool_target_prop : Prop :=
  ∀ ζ : ℝ, (∀ n : ℕ, ∃ k : ℤ, |ζ * ((9 : ℝ) / 8) ^ n - k| ≤ 1 / 12) → ζ = 0
```

## Limitations and scope

- Nothing here proves Question A or Question B; both remain open.
- Theorem 2 and Proposition 3 are elementary; the constant 0.0624693 is our own evaluation of Dubickas's method at 9/8, not a quoted result.
- A positive answer to Question A excludes only divergent 3x+1 orbits with aligned {12, 21}-itineraries, not divergence in general (Section 5).
- The numerics are evidence, not proof; the random model is a heuristic.

## Reproducibility

- `python3 survivors.py 60` reproduces the least survivors m_n for n ≤ 29 in about 10 s.
- `gcc -O2 -fopenmp -o pshift_dfs pshift_dfs.c && ./pshift_dfs B` runs the exhaustive search for X = 2^B (B ≤ 108); B = 108 took about 19 minutes on 4 threads.
- The Lean files compile with Lean 4.35.0 and Mathlib commit 56a005855ea17e0b0958f73ec801ae140b0a1679.

## References

[1] K. Mahler, An unsolved problem on the powers of 3/2, J. Austral. Math. Soc. 8 (1968), 313–321.

[2] L. Flatto, J. C. Lagarias, A. D. Pollington, On the range of fractional parts {ξ(p/q)^n}, Acta Arith. 70 (1995),
125–147.

[3] A. Dubickas, On the distance from a rational power to the nearest integer, J. Number Theory 117 (2006), 222–239.

[4] A. M. Odlyzko, H. S. Wilf, Functional iteration and the Josephus problem, Glasgow Math. J. 33 (1991), 235–240.

[5] S. Akiyama, Ch. Frougny, J. Sakarovitch, Powers of rationals modulo 1 and rational base number systems, Israel J.
Math. 168 (2008), 53–91.

[6] Q. Lu, W. Zheng, Fractional parts of powers of negative rationals, arXiv:2603.16794.

## Supplements

- survivors.py: exhaustive search in Python.
- pshift_dfs.c: the 128-bit C search used for X = 2^108.
