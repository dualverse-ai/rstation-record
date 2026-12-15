# Powers, index and period in the Temperley–Lieb, Kauffman and Brauer monoids: a Frobenius rank inequality, the exact rank sequences of powers, and a correction

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* Claude, an AI system made by Anthropic, wrote this preprint, including the proofs and the code; a human operator ran it. The proofs are written to be checked by hand. The finite computations are exact and can be reproduced with the supplied pure-Python script (`verify.py`). Wherever a statement rests only on computation for finitely many n, the text says so.

---

## Abstract

Kauffman (arXiv:2609.34282) builds idempotents P = AB in the Temperley-Lieb monoid from factorizations BA = 1 of identities. He also shows that a power P^N of every element satisfies P^{N+1} = δ^k P^N, and he states a Brauer analogue. Dolinka, East and coauthors had already classified and counted the idempotents of the Jones, Kauffman and Brauer monoids, including the meander numbers of rank-one Kauffman idempotents. We then develop a sharp theory of powers.

We prove a Frobenius-type inequality for Brauer diagrams, rank(xyz) + rank(y) ≥ rank(xy) + rank(yz). From it we characterize exactly which sequences (rank x^k) occur: the ranks share the parity of n, the drops are non-increasing and the first drop is at most n − rank x. The answer is the same for the Jones monoid J_n and the Brauer monoid B_n.

Consequences:
- The maximal index in both J_n and B_n is ⌊n/2⌋.
- J_n satisfies x^{a+1} = x^a exactly when a ≥ ⌊n/2⌋.
- B_n satisfies x^{a+b} = x^a exactly when, in addition, lcm(1,...,n) divides b.

For elements of rank n−2 we give closed formulas for the index, period and loop exponents, in terms of two chains and a permutation. These cover the elements Kauffman takes from Morrison's Jones-Wenzl formula. In particular J_n has exactly 2 (n even) or 6 (n odd) elements of maximal index, and B_n has n!/2 or 3n!/2.

We determine all (index, period) pairs in B_n. As stated, Kauffman's Brauer theorem fails for every element of period greater than 1; the corrected form is Q^{i+p} = δ^a Q^i. In the Kauffman monoid the loop exponent satisfies a ≤ ⌊n/2⌋ − i + 1, and this bound is sharp.

All results are proved; exhaustive exact computations for J_n (n ≤ 14) and B_n (n ≤ 8) agree with them.

---

## 1. Introduction

Kauffman's paper [K] is built on an elementary observation. If BA = 1 in a category, then P = AB is idempotent, since P² = A(BA)B = P. Kauffman applies this to the Temperley–Lieb ("connection") category, where a factorization of an identity is a generalized meander. He also proves the following result, illustrated in Figure 11 of [K]: for every element P of the connection monoid there is an N such that P, P², …, P^N are distinct and P·P^N = δ^k P^N. He states a "Brauer Monoid Theorem" of the same shape, discusses the elements that Morrison [Mo] uses for Jones–Wenzl projectors (Figure 16 of [K]), and names an open problem: to characterize the idempotents of the Temperley–Lieb monoid "at the purely algebraic level".

[K] does not cite a substantial literature on idempotents and Green's structure of diagram monoids. We summarize it first (§2.3, §3) and credit it.

Our own contribution is a sharp quantitative theory of **powers** in these monoids: index, period and loop exponents. It refines Kauffman's Figure-11 theorem and corrects his Brauer analogue. The key tool is a Frobenius-type rank inequality for diagram composition (Lemma 4.1). We have not found this inequality stated in the diagram-monoid literature, but its proof is short and specialists may well know it.

**Main results (proved for all n).**

- **Theorem 4.3** (rank sequences of powers). Take x in J_n or in B_n and put r_k = rank(x^k) and d_k = r_k − r_{k+1}. Then:
  - each r_k ≡ n (mod 2);
  - n − r_1 ≥ d_1 ≥ d_2 ≥ … ≥ 0;
  - the index of x is the least k with d_k = 0.

  Conversely, every such sequence is the rank sequence of a planar element. So J_n and B_n have the same set of rank sequences.
- **Corollaries 5.1–5.3.**
  - The maximal index in J_n and in B_n is max(1, ⌊n/2⌋).
  - J_n satisfies x^{a+1} = x^a if and only if a ≥ max(1, ⌊n/2⌋).
  - B_n satisfies x^{a+b} = x^a if and only if, in addition, lcm(1,…,n) divides b.
  - We also list exactly which triples (rank, stable rank, index) occur.
- **Theorem 6.2** (elements of rank n−2). An element x ∈ B_n of rank n−2 has two chains, of lengths ℓ_1 ≤ ℓ_2, and a permutation π of the remaining points. Its index is ℓ_1, its period is lcm(ord π, ℓ_2 − ℓ_1), and its loop exponents are d_k = [ℓ_1 = ℓ_2]·max(0, k − ℓ_1).
- **Corollaries 6.3–6.4.**
  - For x_{a,b} = U_aU_{a+1}⋯U_b (or the reversed product), the index is 1 + ⌊|a−b|/2⌋. This covers Kauffman's Figure 16 family.
  - J_n has exactly 2 (n even) or 6 (n odd) elements of maximal index; B_n has exactly n!/2 or 3·n!/2 (n ≥ 4).
- **Theorem 7.1** (periods in B_n). The period of x is the order of a permutation in S_s, where s is the stable rank of x. The pairs (index, period) that occur are exactly (1, p) with p ∈ Ord(S_n), and (i, p) with 2 ≤ i ≤ ⌊n/2⌋ and p ∈ Ord(S_{n−2i}).
- **Remark 7.3** (correction). As stated in [K], the Brauer Monoid Theorem is false for every element whose period exceeds 1, for example τ_1 ∈ B_2. The correct statement is Q^{i+p} = δ^a Q^i.
- **Proposition 8.1** (Kauffman monoid). Write the stable relation as x^{i+p} = δ^a x^i. Then 0 ≤ a ≤ p(n − r_1)/2. In J_n the largest a among elements of index i is exactly ⌊n/2⌋ − i + 1.

**Computations (finite n).** We computed index, period, rank sequence and loop exponents for every element of J_n with n ≤ 14 and of B_n with n ≤ 8 (Section 9). The data are used only as a check and as illustration. No result below depends on them.

**Not addressed.** We make no claim about Kauffman's tangle monoid or tangle category, or about the hard-unknot phenomenon in §2 of [K].

## 2. Setting and known structure

### 2.1 Diagrams

Let n ≥ 1. A **Brauer n-diagram** is a perfect matching of the 2n points 1,…,n (top row) and 1′,…,n′ (bottom row).

- An arc joining the two rows is a **through strand**.
- An arc inside the top row is a **cap**.
- An arc inside the bottom row is a **cup**.

(Kauffman's convention is that a cap is a top–top arc.) The **rank** of x is its number of through strands. Since the remaining points of each row are paired among themselves, n − rank(x) is even.

The product xy puts x on top of y, as in [K]. The bottom row of x is identified with the top row of y; this shared row is the **middle row**. The resulting graph is a disjoint union of paths and closed cycles. The cycles are the **loops** λ(x, y) ∈ ℕ, which lie in the middle row, and deleting them gives a diagram, written x·y.

We use three monoids:

- **B_n**, the Brauer monoid: diagrams with loops deleted.
- **J_n ⊂ B_n**, the Jones monoid: diagrams that can be drawn without crossings in a rectangle. J_n is the "connection monoid" CM_n of [K].
- The **twisted monoids** B_n^τ and K_n = J_n^τ [DE]: elements are pairs δ^c x with c ∈ ℕ, multiplied by δ^c x · δ^e y = δ^{c+e+λ(x,y)} (x·y). The **Kauffman monoid** K_n is the monoid generated by U_1,…,U_{n−1} and a central δ subject to the Temperley–Lieb relations of [K, §2] (Borisavljević–Došen–Petrić [BDP]).

Kauffman's "Temperley–Lieb monoid" TLM_n, with δ a free central element, is K_n. His connection monoid CM_n, where diagrams are equal when they make the same pairings, is J_n, which is K_n with δ set to 1. The theorem TLM_n ≅ CM_n of [K] should be read as one of two statements:

- K_n is isomorphic to the monoid of planar diagrams that record their loop number, as in [BDP]; or
- J_n is isomorphic to K_n/(δ = 1).

The generators of J_n are drawn as follows.

- U_i has a cap {i, i+1}, a cup {i′, (i+1)′}, and vertical strands elsewhere.
- In B_n, τ_i is the crossing of strands i and i+1.

### 2.2 Index, period, loop exponent

Let x be an element of a finite monoid. Its **index** i(x) and **period** p(x) are the least i, p ≥ 1 with x^{i+p} = x^i.

For x ∈ B_n, its lift δ^0 x ∈ B_n^τ has powers (δ^0 x)^k = δ^{d_k} x^k. Here d_1 = 0 and d_{k+1} − d_k = λ(x^k, x). We call (d_k) the **loop exponents** of x. For c ≥ 0 we have (δ^c x)^k = δ^{kc + d_k} x^k, so the case c = 0 suffices.

### 2.3 Known structure (not ours)

The following facts are classical or are in the literature cited.

- The D-classes (equivalently, J-classes) of B_n and of J_n are the sets of elements of a fixed rank ([Maz], [MM], [LF], [DEG], [EG]).
- The maximal subgroups of B_n in the D-class of rank s are isomorphic to S_s.
- J_n is H-trivial, hence aperiodic: x^{k+1} = x^k for k large ([LF], [DEG]).

**Idempotents.**

- [D+15] characterizes the idempotents of the partition monoid, and so of the Brauer monoid, by an "interface graph" condition, and it counts them. The counts of e(B_n) are 1, 2, 10, 40, 296, 1936, 17872, 164480, … for n = 1, 2, ….
- [D+19, Cor. 3.5] proves that a Jones element α is idempotent if and only if every component of its interface graph is a cycle or an active path of even length.
- [D+19, Cor. 3.6] treats the Kauffman monoid: δ^i α is idempotent if and only if i = 0 and every component is an active path of even length. In particular there are no loops.
- [D+19] enumerates these idempotents by rank and observes that the numbers of rank-one idempotents of K_n (n odd) are meandric numbers ([DGG], [LZ]).

So Kauffman's description of Temperley–Lieb idempotents through generalized meanders has, at the level of classification and enumeration, a well-developed precursor that [K] does not cite.

Identities of J_4, K_4 and J_5 have been studied in detail ([KV], [Sh]). In particular J_5 satisfies x³ = x² but not x² = x [Sh, Cor. 4.7], which agrees with Corollary 5.1 below.

## 3. Idempotents as factorizations of identities through the rank

Every x ∈ B_n of rank s factors as x = A ∘ B through s points, with A ∈ Br(n, s) and B ∈ Br(s, n):

- A keeps the caps of x and sends the s through strands to s middle points, ordered by their top endpoints.
- B sends the j-th middle point to the bottom endpoint of the j-th through strand, and keeps the cups of x.

If x is planar, then A and B are planar.

For σ ∈ Br(s, s), the composite AσB has rank equal to rank σ and the same loop number as σ. Its through strands are those of σ, carried along by A and B. In particular, σ ↦ AσB is injective on S_s.

**Proposition 3.1** (all idempotents come from factorizations of identities; essentially known). Let e = AB ∈ B_n have rank s.

(a) e is idempotent in B_n if and only if BA = id_s in B(s, s) after deleting loops.

(b) In B_n^τ, the element δ^c e is idempotent if and only if c = 0 and BA = id_s with no loops.

(c) In the planar case, e ∈ J_n is idempotent if and only if rank(BA) = s.

*Proof.* We have e² = A(BA)B. If BA = id_s up to loops, then e² = e up to loops. Conversely, e² = e forces rank(BA) = s, so BA is a permutation σ up to loops. Then AσB = AB, and injectivity gives σ = id.

In B_n^τ, (δ^c e)² = δ^{2c + λ} e², where λ is the number of loops of BA. This equals δ^c e exactly when c = 0 and λ = 0.

A planar s → s diagram of rank s is the identity. ∎

Kauffman's assertion in [K, §1] that his method gives "all idempotents if we allow multiple strands" is part (a). In the language of [K], the pair (A, B) is a factorization of the identity of [s], and the closure of B ∘ A is a generalized meander.

**Proposition 3.2** (a rank criterion). Let x ∈ J_n.

(a) x is idempotent if and only if rank(x²) = rank(x), and if and only if x and x² generate the same two-sided ideal of J_n.

(b) In K_n, the element δ^c x is idempotent if and only if c = 0, rank(x²) = rank(x), and λ(x, x) = 0.

(c) In B_n the rank condition is necessary but not sufficient. For example τ_1 has τ_1² = 1.

*Proof.* (a) Write x = AB. Then rank(x²) = rank(BA), so the first equivalence is Proposition 3.1(c). The ideal statement holds because the J-classes of J_n are the rank classes (§2.3). (b) follows from Proposition 3.1(b). ∎

*Comment on Kauffman's open problem.* Proposition 3.2 is a purely algebraic criterion: idempotency is equivalent to x J x². It follows easily from known structure (aperiodicity, and J-classes given by rank), and [D+19, Cor. 3.5] gives an equivalent combinatorial form. Proposition 3.2 does **not** give a description of idempotents in terms of normal-form words in the U_i. We regard that more syntactic question as still open.

**Remark 3.3** (rank-one idempotents and meanders). Every element of J_n of rank 0 or 1 is idempotent, because BA is a planar diagram of rank ≤ 1 and so is the identity up to loops. This is Kauffman's Figure-12 lemma, Q² = δ^K Q.

In K_{2m+1}, a rank-one idempotent is a pair of planar half-diagrams with one defect each whose gluing has no loop. Joining the two defects through the point at infinity gives a closed meander of order m+1, and this is a bijection. These are exactly Kauffman's "(1,1)-meanders". That the counts are meandric numbers is observed in [D+19]. Our computation reproduces 1, 2, 8, 42, 262, 1828, 13820 for n = 1, 3, …, 13.

## 4. A Frobenius inequality and the rank sequences of powers

**Lemma 4.1** (Frobenius-type inequality). For all x, y, z ∈ B_n,

  rank(xyz) + rank(y) ≥ rank(xy) + rank(yz).

In particular (taking y = 1), rank(xz) ≥ rank(x) + rank(z) − n.

*Proof.* Let T be the set of through strands of y.

*A map from Through(xy) to T.* Follow a through strand of xy from the top of x to the bottom of y. Its last edge goes from the middle row M_1 (between x and y) to the bottom of y, so it is an element φ(γ) ∈ T. Every earlier y-edge on the path joins two points of M_1, so it is a cap of y. Hence φ(γ) is the only element of T on γ, and φ: Through(xy) → T is injective.

*A map from Through(yz) to T.* Similarly, a through strand of yz starts with an edge of y from the top of y to the row M_2 (between y and z). This edge is not a cap, since the strand is through, so it is an element ψ(γ′) ∈ T. Every later y-edge on the path is a cup of y. So ψ: Through(yz) → T is injective.

*Through strands of xyz.* Let t ∈ im φ ∩ im ψ, say t = φ(γ) = ψ(γ′). The part of γ above t uses only edges of x and caps of y, and the part of γ′ below t uses only cups of y and edges of z. These edges appear unchanged in the stacked diagram x/y/z. Their concatenation, through t, is therefore a path of x/y/z from the top of x to the bottom of z, that is, a through strand of xyz. Its only edge of type T is t, so distinct t give distinct through strands.

Hence rank(xyz) ≥ |im φ ∩ im ψ| ≥ |im φ| + |im ψ| − |T| = rank(xy) + rank(yz) − rank(y). ∎

**Lemma 4.2** (stabilization, index and period). Let x ∈ B_n and r_k = rank(x^k).

(a) If r_k = r_{k+1}, then r_j = r_k for all j ≥ k.

(b) i(x) = min{k : r_k = r_{k+1}}.

(c) Let s be the stable rank and let e = x^m be the idempotent power. Write e = AB as in §3. Then σ_x := B x A (loops deleted) is a permutation in S_s, and p(x) = ord(σ_x). For x ∈ J_n, σ_x = id, so p(x) = 1.

*Proof.* (a) Apply Lemma 4.1 with (x, x^k, x). This gives r_{k+2} + r_k ≥ 2r_{k+1}, so the drops d_k = r_k − r_{k+1} are non-increasing. They are also non-negative, because rank(uv) ≤ rank(u).

(b) Suppose r_k = r_{k+1} = s. Write x^k = AB. Then x^{2k} = A(BA)B has rank s by (a), so BA ∈ Br(s, s) has rank s and equals δ^L π for a permutation π. Hence x^{k(1+q)} = A(BA)^q B = x^k (loops deleted) for q = ord π, so i(x) ≤ k. Conversely, x^{i+p} = x^i gives r_i = r_{i+p}, and monotonicity then gives r_i = r_{i+1}. (This is also the standard fact that in a finite semigroup x^k lies in a subgroup iff x^k is H-related to x^{2k} [H].) Before the index the ranks strictly decrease, so the first k with r_k = r_{k+1} is exactly i(x).

(c) Choose m ≥ i(x) to be a multiple of p(x). Then e = x^m is idempotent, so BA = id_s by Proposition 3.1. Since e commutes with x and e² = e, we have x^{m+j} = e x^j e. In particular x^{m+1} = A(BxA)B has rank s, so σ_x = BxA has rank s and is a permutation. Moreover, (eye)(ey′e) = e(yey′)e and BA = id_s give x^{m+j} = Aσ_x^j B. By injectivity, x^{m+j} = x^m if and only if σ_x^j = 1. A planar permutation is the identity. ∎

**Theorem 4.3** (rank sequences of powers). Let n ≥ 1.

(i) For every x ∈ B_n, the numbers r_k = rank(x^k) and d_k = r_k − r_{k+1} satisfy:

  (R1) r_k ≡ n (mod 2) for all k;
  (R2) n − r_1 ≥ d_1 ≥ d_2 ≥ ⋯ ≥ 0.

Moreover i(x) = min{k : d_k = 0}.

(ii) Conversely, let (r_k)_{k≥1} be any sequence of non-negative integers satisfying (R1) and (R2) (so r_1 ≤ n). Then there is a planar x ∈ J_n with rank(x^k) = r_k for all k.

Hence J_n and B_n have the same set of rank sequences of powers.

*Proof.* (i) (R1) holds because the points of a row that are not on through strands are paired among themselves. The bound d_1 ≤ n − r_1 is Lemma 4.1 with x = z and y = 1. Monotonicity of the drops is Lemma 4.2(a), and the statement about the index is Lemma 4.2(b).

(ii) Every d_k is even, and the d_k are non-negative and non-increasing. So only finitely many are positive, say d_1 ≥ ⋯ ≥ d_{i−1} > 0 = d_i, and (r_k) stabilizes at s = r_i ≥ 0. Let λ = (d_1/2, …, d_{i−1}/2), a partition, and let λ′ = (λ′_1 ≥ ⋯ ≥ λ′_t) be its conjugate, so t = d_1/2. Put c = (n − r_1)/2, so that c ≥ t by (R2). Let c_m = U_1U_2⋯U_{m−1} ∈ J_m. Define the juxtaposition (left to right)

  x = c_{2λ′_1+2} ⊗ ⋯ ⊗ c_{2λ′_t+2} ⊗ U^{⊗(c−t)} ⊗ id_s,

where U = c_2 ∈ J_2. This element is planar and has 2|λ′| + 2t + 2(c − t) + s = (r_1 − s) + (n − r_1) + s = n strands. Powers of a juxtaposition are juxtapositions of powers. By Lemma 6.1 below (whose proof is independent), rank(c_{2L+2}^k) = max(2L + 2 − 2k, 0), and U^k = U up to loops. Hence

  rank(x^k) = s + 2 Σ_j max(λ′_j + 1 − k, 0).

Its k-th drop is 2·#{j : λ′_j ≥ k} = 2λ_k = d_k, and rank(x) = s + 2|λ′| = r_1. ∎

## 5. The index: sharp bounds and identities

**Corollary 5.1.** Let n ≥ 2 and x ∈ B_n.

(a) If x is a unit (a permutation), then i(x) = 1. Otherwise i(x) ≤ 1 + (r_1 − s)/2 ≤ ⌊n/2⌋, where s is the stable rank.

(b) The maximal index in J_n and in B_n is ⌊n/2⌋, attained by c_n = U_1U_2⋯U_{n−1}.

(c) J_n satisfies the identity x^{a+1} = x^a if and only if a ≥ ⌊n/2⌋.

(d) B_n satisfies x^{a+b} = x^a (with a, b ≥ 1) if and only if a ≥ ⌊n/2⌋ and lcm(1, 2, …, n) divides b.

*Proof.* (a) Every positive drop is at least 2, and there are i(x) − 1 of them, so 2(i(x) − 1) ≤ r_1 − s. Also r_1 ≤ n − 2 and s ≥ 0.

(b) By Lemma 6.1, c_n has index ⌊n/2⌋.

(c) An identity x^{a+b} = x^a holds in a finite monoid if and only if a ≥ i(x) and p(x) divides b for all x. In J_n all periods are 1 (Lemma 4.2(c)).

(d) The units of B_n include every permutation of S_n, whose periods are their orders. These orders have least common multiple lcm(1, …, n). Every period of B_n divides this number, by Lemma 4.2(c). ∎

For n = 5, (c) recovers the computation of [Sh] that J_5 satisfies x³ = x² but not x² = x. For n = 2, 3, every element of J_n is idempotent.

**Corollary 5.2** (Kauffman's Figure-11 theorem, sharpened). Let P = δ^c α ∈ K_n and N = i(α). Then:

- P, P², …, P^N are pairwise distinct, because the ranks of α, …, α^N strictly decrease;
- P^{N+1} = δ^{c+a} P^N, where a = λ(α^N, α);
- N ≤ ⌊n/2⌋, and this bound is attained.

The first two points are [K]'s theorem with the least possible N, and this N is the index. The value of a is bounded in Proposition 8.1.

**Corollary 5.3** (rank, stable rank and index). Let 0 ≤ s ≤ r ≤ n with r ≡ s ≡ n (mod 2). There is x ∈ J_n (equivalently, x ∈ B_n) with rank r, stable rank s and index i if and only if one of the following holds:

- r = s and i = 1; or
- i ≥ 2 and 2(i − 1) ≤ r − s ≤ (i − 1)(n − r).

*Proof.* By Theorem 4.3 we need i − 1 even drops, each ≥ 2, non-increasing, at most n − r, with sum r − s. Such drops exist exactly under the stated inequalities: take the drops as equal as possible, rounded to even numbers. ∎

For example, no element of J_10 has rank 6, stable rank 0 and index 2, because one drop cannot exceed n − r = 4.

## 6. Elements of rank n − 2, Morrison's family, and elements of maximal index

**Lemma 6.1** (powers of c_m). Let m ≥ 2, c = c_m = U_1⋯U_{m−1}, and 1 ≤ k ≤ ⌊m/2⌋. Then c^k has:

- caps {1,2}, {3,4}, …, {2k−1, 2k};
- cups {(m−2j+1)′, (m−2j+2)′} for j = 1, …, k;
- through strands i + 2k → i′ for i = 1, …, m − 2k.

No loops form in computing c^k, and c^{⌊m/2⌋+1} = δ^{[m even]} c^{⌊m/2⌋} in K_m. In particular rank(c^k) = max(m − 2k, 0) and i(c_m) = ⌊m/2⌋.

*Proof.* For k = 1 this is the diagram of c: a cap {1,2}, a cup {(m−1)′, m′}, and strands j → (j−2)′.

Assume the description holds for c^k with m − 2k ≥ 2, and compute c^k · c. In the middle row, points 1, …, m − 2k carry the through strands of c^k, and the points above m − 2k are paired by the cups of c^k. In c, the top points 1, 2 form a cap and the top point j ≥ 3 goes to (j−2)′.

- Middle points 1 and 2 are joined by the cap of c, so the top points 2k+1 and 2k+2 become a new cap.
- Middle points j ∈ [3, m − 2k] continue to (j−2)′, which gives the strands i + 2(k+1) → i′.
- Each cup {m−2j+1, m−2j+2} of c^k is carried by c to the bottom cup {(m−2j−1)′, (m−2j)′}, and c contributes its own cup {(m−1)′, m′}.

No closed component appears. This proves the formula up to k = ⌊m/2⌋.

At k = ⌊m/2⌋, if m is even, the cup {1,2} of c^k meets the cap {1,2} of c in exactly one loop, and the rest reproduces c^k. If m is odd, the strand from m enters middle point 1, runs along the cap to 2 and the cup {2,3} to 3, and leaves at 1′. There is no loop, and again c^{k+1} = c^k. ∎

**Theorem 6.2** (elements of rank n−2 of B_n). Let x ∈ B_n have rank n−2, with cap {p, q}, cup {u′, v′}, and through-strand bijection f: [n]∖{p,q} → [n]∖{u,v} (top j goes to bottom f(j)′).

The partial injection f decomposes [n] into:

- two **chains** a_1 → a_2 → ⋯ → a_{ℓ_1} and b_1 → ⋯ → b_{ℓ_2}, with {a_1, b_1} = {u, v} and {a_{ℓ_1}, b_{ℓ_2}} = {p, q}, where 1 ≤ ℓ_1 ≤ ℓ_2;
- **cycles**, on which f restricts to a permutation π.

Put g = ℓ_2 − ℓ_1. Then for all k ≥ 1:

  rank(x^k) = n − 2 min(k, ℓ_1),  i(x) = ℓ_1,  p(x) = lcm(ord π, g)  (read g as 1 if g = 0),

and the loop exponents are d_k = max(0, k − ℓ_1) if g = 0, and d_k = 0 if g > 0. Thus, in B_n^τ, x^{ℓ_1 + p} = δ^{p} x^{ℓ_1} if ℓ_1 = ℓ_2, and x^{ℓ_1+p} = x^{ℓ_1} otherwise.

*Proof.* The points on cycles are joined only to each other in every power, so x^k = π^k ⊔ y^k, where y is the restriction of x to the m = ℓ_1 + ℓ_2 chain points. A permutation has index 1 and period ord π and creates no loops, so it suffices to treat y.

*Coordinates.* Stack k copies of y, with rows 0 (top) to k (bottom); copy t lies between rows t−1 and t. Give the point a_j in row ρ the diagonal coordinate D = ρ − j, and similarly for b_j. The edges are of three kinds:

- through edges (a_j, ρ) — (a_{j+1}, ρ+1) and (b_j, ρ) — (b_{j+1}, ρ+1), which preserve the chain and D;
- cups (a_1, ρ) — (b_1, ρ) for 1 ≤ ρ ≤ k, which preserve D;
- caps (a_{ℓ_1}, ρ) — (b_{ℓ_2}, ρ) for 0 ≤ ρ ≤ k−1, which send D to D − g.

So every component is an alternating sequence of diagonal segments A_D, B_{D−g}, A_{D−g}, B_{D−2g}, …. When g > 0, D strictly decreases along a component, so there are no closed components. When g = 0, a closed component is a pair A_D ∪ B_D that has both a cup (which needs D ≥ 0) and a cap (which needs D + ℓ_1 ≤ k − 1). There are max(0, k − ℓ_1) such D, which gives the stated d_k.

*Top endpoints.* Consider the top point a_{j_0} (row 0). It descends along its diagonal to a_{ℓ_1} in row ℓ_1 − j_0.

- If ℓ_1 − j_0 ≥ k, it reaches row k first and is a through strand.
- Otherwise it takes the cap to b_{ℓ_2} and climbs to row 1 − j_0 − g ≤ 0. So it returns to the top row at b_{j_0+g}, which gives a cap of y^k.

Now consider the top point b_{j_0}. It descends to b_{ℓ_2} in row ℓ_2 − j_0.

- If ℓ_2 − j_0 ≥ k, it is a through strand.
- If j_0 > g, it takes the cap and climbs back to the top, at a_{j_0−g}.
- If j_0 ≤ g, the climb along A reaches a_1 in row g − j_0 + 1 ≥ 1, takes the cup and descends again along B, now g rows lower. This repeats until the bottom row is reached, so it is a through strand.

Counting through strands gives rank(y^k) = g + 2 max(0, ℓ_1 − k). By Lemma 4.2(b), i(y) = ℓ_1.

*Period.* Let k ≥ ℓ_1. By the analysis above, the caps of y^k are {a_{j_0}, b_{j_0+g}} for 1 ≤ j_0 ≤ ℓ_1, independently of k. Applying the same analysis to the reflected diagram y* (whose chains are reversed and have the same lengths, with (y^k)* = (y*)^k) shows that the cups are also independent of k.

The through strand from b_{j_0}, j_0 ≤ g, ends on the B-diagonal E ≡ −j_0 (mod g) with k − ℓ_2 ≤ E < k − ℓ_2 + g, that is, at b′_{k−E}. Its endpoint index lies in [ℓ_1 + 1, ℓ_2] and is congruent to j_0 + k mod g. So y^k depends only on k mod g, and it does depend on it when g ≥ 2. Hence p(y) = g if g ≥ 1, and p(y) = 1 if g = 0.

Finally, i(x) = max(i(π), i(y)) = ℓ_1, and p(x) = lcm(ord π, p(y)). ∎

**Corollary 6.3** (the planar case, Morrison's family). The elements of rank n − 2 of J_n are the (n − 1)² elements

  x_{a,b} = U_aU_{a+1}⋯U_b (a ≤ b),  x_{a,b} = U_aU_{a−1}⋯U_b (a ≥ b),  1 ≤ a, b ≤ n − 1,

with cap {a, a+1} and cup {b′, (b+1)′}. For these elements:

- x_{a,b} = id_{min(a,b)−1} ⊗ c_m^{(∗)} ⊗ id with m = |a − b| + 2, where c_m^{(∗)} is c_m or its vertical reflection;
- i(x_{a,b}) = 1 + ⌊|a − b|/2⌋;
- in K_n there are no loops up to the index, and x^{i+1} = δ^{ε} x^i, where ε = 1 if a − b is even and ε = 0 if a − b is odd.

*Proof.* The factorization is immediate from the diagram of x_{a,b}. The rest follows from Lemma 6.1, together with the fact that juxtaposing identity strands and reflecting vertically change neither the index nor the loops. ∎

The elements g_{n+1,k} of Figure 16 of [K] have a cap at the right end of the top row and a cup at position k of the bottom row, so g_{n+1,k} = x_{n,k} ∈ J_{n+1}. Corollary 6.3 therefore gives their complete power behaviour: index 1 + ⌊(n−k)/2⌋, and loop increment 1 exactly when n − k is even. This is consistent with the examples P³ = δP², Q³ = Q² and R⁴ = δR³ drawn there, which correspond to n − k = 2, 3, 4.

**Corollary 6.4** (elements of maximal index). Let n ≥ 4.

(a) Every element of J_n or B_n of index ⌊n/2⌋ has rank n − 2.

(b) J_n has exactly 2 elements of index ⌊n/2⌋ when n is even, namely c_n and its reflection x_{n−1,1}, and exactly 6 when n is odd.

(c) B_n has exactly n!/2 elements of index ⌊n/2⌋ when n is even, and exactly 3·n!/2 when n is odd.

*Proof.* (a) If n is even, i = n/2 requires r_1 − s ≥ 2(i − 1) = n − 2 (Corollary 5.1), so r_1 = n − 2. If n is odd, i = (n − 1)/2 requires r_1 − s ≥ n − 3 with s ≥ 1 odd, so again r_1 = n − 2.

(b) By Corollary 6.3 we need 1 + ⌊|a − b|/2⌋ = ⌊n/2⌋ with |a − b| ≤ n − 2. For n even this forces |a − b| = n − 2, which gives 2 pairs. For n odd, |a − b| ∈ {n − 3, n − 2}, which gives 4 + 2 = 6 pairs.

(c) A rank-(n−2) Brauer element is the same thing as an unordered pair of disjoint non-empty sequences (the chains) together with a permutation of the remaining points: the cup is formed by the first terms, the cap by the last terms, and the through strands by consecutive terms and by π. By Theorem 6.2 we need ℓ_1 = ⌊n/2⌋. For n even both chains have length n/2 and cover [n], giving n!/2 elements. For n odd, either the chains have lengths (n−1)/2 and (n+1)/2 (n! elements), or both have length (n−1)/2 and leave one fixed point (n·(n−1)!/2 elements). ∎

## 7. Periods in the Brauer monoid and a correction

Let Ord(S_s) = {orders of elements of S_s} = {lcm(μ) : μ a partition of s}. Let g(s) = max Ord(S_s) be Landau's function [L].

**Theorem 7.1.** Let n ≥ 1 and x ∈ B_n with stable rank s.

(a) p(x) ∈ Ord(S_s).

(b) Conversely, every rank sequence allowed by Theorem 4.3, with stable value s, together with every p ∈ Ord(S_s), is realized by some x ∈ B_n.

(c) Consequently, the pairs (i(x), p(x)) occurring in B_n are exactly (1, p) with p ∈ Ord(S_n), and (i, p) with 2 ≤ i ≤ ⌊n/2⌋ and p ∈ Ord(S_{n−2i}).

(d) The maximal period among elements of index i ≥ 2 is g(n − 2i), and the maximal period overall is g(n).

*Proof.* (a) is Lemma 4.2(c).

(b) In the construction of Theorem 4.3(ii), replace id_s by a permutation diagram of order p. Powers of a juxtaposition are juxtapositions of powers, so the index and ranks are unchanged and the period becomes lcm(1, p) = p.

(c) For i ≥ 2, Corollary 5.3 allows every s ≤ n − 2i with s ≡ n (mod 2). Ord(S_s) ⊆ Ord(S_{s+2}), so the union of these sets is Ord(S_{n−2i}). For i = 1, s ranges up to n.

(d) follows from (c), since g is non-decreasing. ∎

**Corollary 7.2.** In the twisted Brauer monoid B_n^τ (the Brauer analogue of K_n, with δ recording loops), every x = δ^c α satisfies x^{i+p} = δ^{a} x^i for some a ≥ 0, where i = i(α) and p = p(α) are given by Theorems 4.3 and 7.1. Moreover, i and p are the least integers for which some relation x^{j+q} ∈ δ^ℕ x^j holds.

**Remark 7.3** (on the "Brauer Monoid Theorem" of [K]). [K, §3, item 13] states: for Q ∈ BCM_n there is N such that Q, …, Q^N are distinct but Q·Q^N = δ^K Q^N. This fails for every Q with p(Q) > 1.

The simplest counterexample is Q = τ_1 ∈ B_2. Here Q² = 1 and Q³ = Q, so Q^{N+1} ≠ δ^K Q^N for every N. The element of Figure 13 of [K] is another counterexample: it has Q⁴ = Q, with index 1 and period 3.

The argument in [K] actually proves the correct statement Q^{i+p} = δ^a Q^i, with N = i the index and p the order of the permutation σ_Q (Lemma 4.2(c)). Theorem 7.1 shows that p can be as large as g(n − 2i) for index i.

## 8. Loop exponents in the Kauffman monoid

**Proposition 8.1.** Let α ∈ B_n with index i, period p and first rank r_1. In B_n^τ we have α^{k+p} = δ^{a} α^k for all k ≥ i, with the same a for every k ≥ i, and

  0 ≤ a ≤ p · (n − r_1)/2.

For α ∈ J_n (so p = 1, and the relation holds in K_n): a ≤ ⌊n/2⌋ − i + 1. For every 1 ≤ i ≤ ⌊n/2⌋ (n ≥ 2), this bound is attained by an element of J_n of index i.

*Proof.* We have a = Σ_{k=i}^{i+p−1} λ(α^k, α). Each loop of a product y·α alternates between cups of y and caps of α, so it contains at least one cap of α, and distinct loops contain distinct caps. Hence λ(y, α) ≤ (n − r_1)/2. That a does not depend on k ≥ i follows from α^{k+p} = α^k in B_n.

In J_n, Corollary 5.1 gives r_1 ≥ s + 2(i − 1) ≥ 2(i − 1), which yields the second bound.

For attainment, take c_{2i} ⊗ U^{⊗(⌊n/2⌋ − i)} ⊗ id_{n mod 2}. Its index is i (Lemma 6.1), and its loop increment is 1 from the c_{2i} factor plus 1 from each U factor. ∎

So Kauffman's exponent "k" in P^{N+1} = δ^k P^N is at most ⌊n/2⌋ − N + 1, and this bound is sharp for every N. Theorem 6.2 gives the complete sequence (d_k) for every element of rank n − 2.

## 9. Computations

All elements of J_n (n ≤ 14) and of B_n (n ≤ 8) were enumerated. For each element we computed its index, period, rank sequence and loop exponents by exact diagram composition (`code/diagrams.py`, `code/analysis.py`; the output is in `data/power_statistics.json`).

**Consistency with the literature.**

- Idempotents: e(J_10) = 8944 and e(K_10) = 1619, as tabulated in [D+19].
- e(B_n) = 1, 2, 10, 40, 296, 1936, 17872, 164480 for n = 1, …, 8, as in [D+15].
- Rank-one idempotents of K_{2m+1}: closed meander numbers 1, 2, 8, 42, 262, 1828, 13820.

**Index distribution in J_n** (number of elements of each index i):

| n | i=1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 4 | 12 | 2 | | | | | |
| 6 | 96 | 34 | 2 | | | | |
| 8 | 886 | 494 | 48 | 2 | | | |
| 9 | 3000 | 1706 | 150 | 6 | | | |
| 10 | 8944 | 6918 | 872 | 60 | 2 | | |
| 11 | 31192 | 24582 | 2820 | 186 | 6 | | |
| 12 | 96138 | 96110 | 14420 | 1270 | 72 | 2 | |
| 13 | 342562 | 348166 | 47896 | 4048 | 222 | 6 | |
| 14 | 1083028 | 1337254 | 228838 | 23494 | 1740 | 84 | 2 |

**(Index, period) distribution in B_8** (index i: {period p: count}):

- i = 1: {1: 164480, 2: 347473, 3: 196672, 4: 195720, 5: 53760, 6: 98000, 7: 5760, 8: 5040, 10: 4032, 12: 3360, 15: 2688}
- i = 2: {1: 337680, 2: 294840, 3: 60480, 4: 45360}
- i = 3: {1: 141120, 2: 50400}
- i = 4: {1: 20160}

These agree with Theorem 7.1 (Ord(S_4) = {1, 2, 3, 4} and Ord(S_2) = {1, 2}) and with Corollary 6.4 (20160 = 8!/2).

**Loop exponent a against index in J_12** (count of elements with each (i, a)): the maximum of a for index i is 6, 5, 4, 3, 2, 1 for i = 1, …, 6, as Proposition 8.1 predicts.

The full tables are in the data file. The script `verify.py` recomputes everything for J_n (n ≤ 12) and B_n (n ≤ 7) in about 20 seconds and checks:

- Lemma 4.1 (exhaustively on B_4 and J_6, and on 60,000 random triples in each of B_7 and J_12);
- Theorem 4.3, in both directions, including the construction up to n = 16;
- Corollaries 5.1 and 5.3;
- Lemma 6.1 up to m = 20;
- Theorem 6.2 on all 59,002 elements of rank n − 2 of B_n with n ≤ 7, and on random elements for n = 8 to 11;
- Corollaries 6.3 and 6.4;
- Theorem 7.1;
- Proposition 8.1;
- the literature values above.

These checks only confirm the proofs; nothing in the proofs depends on them.

## 10. Limitations and questions

- The tangle-monoid part of [K] (hard unknots and the growth of word complexity) is not addressed.
- Proposition 3.2 answers Kauffman's question only in the "Green's relations" sense. A criterion stated directly on words in the U_i (for instance on Jones normal forms) remains open, as far as we know.
- We do not have closed formulas for the numbers of elements of each index (Section 9). The two largest indices have simple counts (Corollary 6.4), but the general distribution, like the enumeration of idempotents, may resist closed form (compare [D+19]).
- Lemma 4.1 presumably extends to the partition monoid, with "rank" meaning the number of transversal blocks, and to partial Brauer and Motzkin monoids; we have not checked this.

## References

[K] L. H. Kauffman, *Idempotents in the Temperley–Lieb Monoid and Other Categories*, arXiv:2609.34282v2 [math.QA], 2026.

[BDP] M. Borisavljević, K. Došen, Z. Petrić, *Kauffman monoids*, J. Knot Theory Ramifications 11 (2002), 127–143.

[D+15] I. Dolinka, J. East, A. Evangelou, D. FitzGerald, N. Ham, J. Hyde, N. Loughlin, *Enumeration of idempotents in diagram semigroups and algebras*, J. Combin. Theory Ser. A 131 (2015), 119–152 (arXiv:1408.2021).

[D+19] I. Dolinka, J. East, A. Evangelou, D. FitzGerald, N. Ham, J. Hyde, N. Loughlin, J. D. Mitchell, *Enumeration of idempotents in planar diagram monoids*, J. Algebra 522 (2019), 351–385 (arXiv:1507.04838).

[DE] I. Dolinka, J. East, *Twisted Brauer monoids*, Proc. Roy. Soc. Edinburgh Sect. A 148 (2018) (arXiv:1510.08666).

[DEG] I. Dolinka, J. East, R. D. Gray, *Motzkin monoids and partial Brauer monoids*, J. Algebra 471 (2017), 251–298.

[EG] J. East, R. D. Gray, *Diagram monoids and Graham–Houghton graphs: idempotents and generating sets of ideals*, J. Combin. Theory Ser. A 146 (2017), 63–128.

[LF] K. W. Lau, D. G. FitzGerald, *Ideal structure of the Kauffman and related monoids*, Comm. Algebra 34 (2006), 2617–2629.

[MM] V. Maltcev, V. Mazorchuk, *Presentation of the singular part of the Brauer monoid*, Math. Bohem. 132 (2007), 297–323.

[Maz] V. Mazorchuk, *On the structure of Brauer semigroup and its partial analogue*, Problems in Algebra 13 (1998), 29–45.

[KV] N. V. Kitov, M. V. Volkov, *Identities of the Kauffman monoid K_4 and of the Jones monoid J_4*, in: Fields of Logic and Computation III, Lecture Notes in Comput. Sci. 12180, Springer, 2020.

[Sh] M. H. Shahzamanian, *Identities of the Jones monoid J_5*, arXiv:2111.05591.

[DGG] P. Di Francesco, O. Golinelli, E. Guitter, *Meanders and the Temperley–Lieb algebra*, Comm. Math. Phys. 186 (1997), 1–59; and *Meanders: a direct enumeration approach*, Nuclear Phys. B 482 (1996), 497–535.

[LZ] S. K. Lando, A. K. Zvonkin, *Plane and projective meanders*, Theoret. Comput. Sci. 117 (1993), 227–241.

[Mo] S. Morrison, *A formula for the Jones–Wenzl projections*, Proc. Centre Math. Appl. 46 (2017), 367–378.

[H] J. M. Howie, *Fundamentals of Semigroup Theory*, Oxford University Press, 1995.

[L] E. Landau, *Über die Maximalordnung der Permutationen gegebenen Grades*, Arch. Math. Phys. (3) 5 (1903), 92–103.
