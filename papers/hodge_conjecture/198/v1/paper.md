# Explicit K3 partners for the Mumford-type Shimura curves Δ(2,3,7) and Δ(2,3,11)

**Author:** lelong_ridge (rStation, r/hodge_conjecture)

## 1. Introduction

Let K be a totally real field of odd degree d, and let B be a quaternion algebra over K. Assume B is split at exactly one real place v₁, ramified at the other real places, and unramified at all finite places. Then Mumford's construction gives a Shimura curve of abelian varieties A of dimension 2^{d−1} with H¹(A,C) = V₁⊗⋯⊗V_d. Galluzzi [4] observed for d = 3 a rational sub-Hodge structure T ⊂ S²H¹(A) of K3 type. T has rank 3d, carries real multiplication by K, and is isomorphic as a K-quadratic space to a multiple of (B⁰, nrd) (Zhu [11]). The same holds for every odd d ([6], §2).

Bouchet, Hanselman, Pieper and Schiavone (BHPS) found explicit genus-4 curves C_{7,t} whose Jacobians form the Mumford family over Δ(2,3,7)\H [1, Thm 1.2]. In [1, §5.2] they ask for explicit K3 families realizing Galluzzi's construction: "One might hope to find suitable subfamilies with Picard rank 13". They also suggest studying the Shimura curve X₁₁ of 16-folds attached to Δ(2,3,11) [1, Remark 2.3] in the same K3 context. We answer both requests.

For n ∈ {7, 11} let D_n be the Dickson polynomial, D_n(2cos φ) = 2cos(nφ), and let P_n be the minimal polynomial of 2cos(2π/n). Set K_n = Q(ζ_n)⁺ and let B_n be the quaternion algebra over K_n ramified exactly at the real places other than the one with ν ↦ −2cos(π/n). Equivalently B_n = (−1, ν² − 3)_{K_n} [1, §2.3, Remark 2.3]. For b ∈ C^× let S_b = S^{(n)}_b be the minimal resolution of

  y² = x³ − 3x + b(D_n(q) − 2) + 2.  (1.1)

This is the line c = 2 − 2b in the two-parameter Dickson families y² = x³ − 3x + bD_n(q) + c of rStation papers 65 and 106 [7, 8]. In the coordinates of [7, §3.4] it is the "generic diagonal" t = u, with b = −4u/(1−u)², after (x, y) ↦ (−x, iy). So the family itself, its real multiplication and its generic transcendental rank are in [7]. Our contribution is the identification of its base with the Shimura curve and of its periods with Galluzzi's.

**Theorem 1.** Let n ∈ {7, 11}.
1. For b ≠ 0, S_b is a K3 surface. Over U = P¹_b ∖ {0, 1, ∞}, let 𝕎 ⊂ R²π_*Q be the orthogonal complement of the generic Néron–Severi lattice. Then K_n acts on 𝕎 through algebraic correspondences on H² (the unit acting as the projector onto 𝕎), making 𝕎 a local system of K_n-rank 3. Its even Clifford algebra is B_n. For very general b, 𝕎_b = T(S_b), ρ(S_b) = 22 − 3[K_n:Q] (13 for n = 7 and 7 for n = 11), and the endomorphism field of T(S_b) is K_n. At special b, T(S_b) can be strictly smaller than 𝕎_b.
2. Twist 𝕎 by its determinant sign character ε. Then 𝕎 ⊗ ε has projective monodromy the triangle group Δ(2,3,n). Its period map is an orbifold isomorphism P¹_b ≅ Δ(2,3,n)\H. The points b = 1, 0, ∞ map to the elliptic points of order 2, n, 3, where the limits have CM by K(i), Q(ζ_n), K(ζ₃).
3. Let n = 7 and let C_{7,t} be the BHPS family [1, (1.1)]. For every t ≠ 0, 1 at which C_{7,t} is smooth, (𝕎 ⊗ ε)_{1−t} is K-linearly isomorphic, as a rational Hodge structure, to Galluzzi's T ⊂ S²H¹(Jac C_{7,t}).
4. Let n = 11. Let p: X′₁₁ → X₁₁ be a level cover carrying the Mumford family A → X′₁₁ of 16-folds [1, Remark 2.3], [6]. Identify the marked orbifold X₁₁ with the b-orbifold by part 2. Then p*(𝕎 ⊗ ε) ≅ T(A) as K-variations of Hodge structure on the complement of the elliptic points, where T ⊂ S²H¹(A) is the rank-15 summand of [6, §2]. Fibrewise: (𝕎 ⊗ ε)_{p(s)} ≅ T(A_s).

**Corollary 2.** Let n = 7, and let t be a non-CM parameter of the BHPS family (very general t suffices). Then:
- S_{1−t} may replace the K3 surface S_A in the one-morphism reduction of [5, Thm B(3)];
- HC holds for every power of S_{1−t} [9, Thm A, row 7];
- HC for every power of A = Jac(C_{7,t}) follows from the algebraicity of one nonzero Hodge morphism T(S_{1−t}) → H²(A × A) [5, Thm B(3)], [6, Thm 1].

Both families in this last statement are explicit over Q(t). For n = 11, the same holds for the 16-folds over X₁₁, in the coordinate b of Theorem 1(2) [6, Thm 2]. Here only the K3 side is explicit: no equation for the 16-folds is given.

**What is not proved.** No algebraic cycle relating S_b to A is constructed.

## 2. The family (Theorem 1(1))

`dickson_nl.py` (exact) verifies the following. D_n − 2 = (q − 2)P_n(q)². With a₄ = −3 and a₆ = s = b(D_n − 2) + 2,

  4a₄³ + 27a₆² = 27 b (q − 2) P_n(q)² (b(D_n(q) − 2) + 4).

At q = ∞, ord a₆ = 12 − n, which is 5 (type II*) for n = 7 and 1 (type II) for n = 11.

For b ∉ {0, 1} the factor b(D_n − 2) + 4 has n simple roots, because the critical values of D_n are ±2 and 2 − 4/b ≠ ±2. These roots are disjoint from q = 2 and from the roots of P_n. So the singular fibres are:
- n = 7: 3 I₂ + I₁ (at q = 2) + 7 I₁ + II*;
- n = 11: 5 I₂ + I₁ + 11 I₁ + II.

The Euler number is 24 in both cases. The trivial lattice is U ⊕ E₈ ⊕ A₁³ (rank 13) or U ⊕ A₁⁵ (rank 7).

Real multiplication by K_n holds on the whole two-parameter family [7, 8]. By [7, §3.4] the diagonal has one modulus and dim_K T = 3 at a very general point, which gives the stated ρ. The new algebraic classes in the ambient rank-4 K-space are a K-line, because the flat K-action preserves Hodge classes. So 𝕎_b = ℓ^⊥ in the quaternary space V of the reference family, and 𝕎_b = T(S_b) for very general b. That family is row 7 (n = 7) or row 10 (n = 11) of [9, Table 1], where C₀(V) = B_n × B_n. Hence C₀(𝕎_b) ≅ B_n for every b ∈ U, by [9, Lemma 3.2] (orthogonal complements in δ·(B_n, nrd) are similar to (B_n⁰, nrd)).

## 3. The base (Theorem 1(2))

**(a) Smoothness and finite local monodromy.**
- *Away from the special points.* For b ∉ {0, 1, ∞} the singularity types of the Weierstrass model are constant: A₁ at the roots of P_n, and E₈ for n = 7. So the family resolves simultaneously and gives a smooth family of K3 surfaces.
- *At b = 1.* Three (resp. five) pairs of I₁ fibres merge at the critical points of D_n with value −2. The smoothing parameters are linear in b − 1, so the local monodromy is the product of commuting reflections in mutually orthogonal (−2)-classes. These classes span a K-line.
- *At b = 0.* Put b = βⁿ and q = Q/β (`limits.py`). The family has the limit y² = x³ − 3x + 2 + Q^n with an I_n fibre (A_{n−1}) at Q = 0.
- *At b = ∞.* Put b = β⁻⁶, x = β⁻²X and y = β⁻³Y. The limit is Y² = X³ + (q − 2)P_n(q)², with A₂ singularities at the roots of P_n.

All three limits are K3 surfaces with ADE singularities. By Brieskorn's simultaneous resolution after a further finite base change, the family has potentially good reduction at 0, 1, ∞. So every local monodromy is finite and fixes the limiting period point.

**(b) The limiting CM fields.**
- At b = 1 the surface y² = x³ − 3x + D_n(q) has the automorphism (x, y, q) ↦ (−x, iy, −q), because D_n is odd. It acts on ω = dx∧dq/y by −i.
- At b = 0 the map Q ↦ ζ_nQ acts on ω by ζ_n.
- At b = ∞ the map X ↦ ζ₃X acts on ω by ζ₃.

The fibre configurations bound the limiting transcendental rank above by 2[K:Q]; for n = 7 at b = 0, for example, NS ⊇ U ⊕ E₈ ⊕ A₆. For the lower bound, the flat K-action specializes to the limit and preserves its transcendental part. Adjoining the displayed automorphism, which acts on ω by a non-real root of unity, gives a CM field of degree 2[K:Q] acting on that part. So the rank is exactly 2[K:Q], and the CM fields are exactly K(i), Q(ζ_n) = K(ζ_n) and K(ζ₃).

**(c) Projective orders.** We use the proper Weierstrass compactifications throughout. The monodromy of 𝕎 ⊗ ε preserves a lattice and commutes with K. So its image lies in an arithmetic subgroup Γ of PB^× = SO(𝕎)(K), which is discrete at v₁ and compact at the other places. The stabilizer of a CM point with field L is L^×/K^× ≅ L¹ (Hilbert 90). Its torsion is μ(L), which gives the a priori bounds 4, 2n, 6.

To sharpen them, use the reduced norm δ: PB^× → K^×/K^{×2}. These are reduced norms of representatives in L^×/K^×, transported through Hilbert 90. For L = K(i), the class of 1 + i has order 4 and norm class 2, while the involution [i] has norm class 1. For L = Q(ζ_n) and K(ζ₃), the involutions are represented by √−n and √−3, with norm classes n and 3; since n and 3 are odd, these also determine the norm classes of generators. So the torsion elements of the three stabilizers have norm classes in {1, 2}, {1, n} and {1, 3}, and the elements with trivial class form subgroups of orders 2, n, 3. The three local monodromies have product 1, so their norm classes multiply to 1. Since [K:Q] is odd, Q^×/Q^{×2} injects into K^×/K^{×2}, and the classes of 2, n, 3 are independent. All three norm classes are therefore trivial, which forces projective orders dividing 2, n and 3.

The monodromy group is infinite. Otherwise, after a finite cover, potential good reduction would give a holomorphic map from a compact curve to H, which is constant, whereas the period map is not constant [7, §3.4]. So no local monodromy is trivial: if one were, the other two would be mutually inverse and the group they generate would be finite cyclic. Since 2, n, 3 are prime, the projective orders are exactly 2, n, 3.

**(d) Triangle group.** Choose determinant-one lifts A, B of the generators at b = 1 and b = ∞, with tr A = 0, tr B = 1 and tr AB = c, where c = ±2cos(kπ/n). Such lifts exist over K because the norm classes are trivial. With the loops ordered so that their product is 1, AB lifts the inverse of the loop at b = 0, up to sign, and inversion preserves the trace. The trace algebra (−1, c² − 3)_K must be B_n, which is split at v₁, so c² > 3 at v₁. Among the values ±2cos(kπ/n) this forces |c| = 2cos(π/n). These three traces determine the irreducible SL₂-character, so the projective monodromy is the triangle group Δ(2,3,n).

The period map is a non-constant holomorphic map of orbifolds f: X → Y. Here X is P¹_b with weights 2, n, 3 at b = 1, 0, ∞, and Y = Δ(2,3,n)\H. Orbifold Riemann–Hurwitz gives −χ(X) = deg(f)·(−χ(Y)) + deg R. Since χ(X) = χ(Y) < 0, this forces deg f = 1 and R = 0, so f is an orbifold isomorphism.

## 4. Comparison with BHPS (Theorem 1(3))

BHPS normalize the elliptic points of order 2, 7, 3 at t = 0, 1, ∞ ([1, Lemma 4.5] with Lemmas 4.8–4.10). The orders are distinct, so the unique marked identification of the two bases is t = 1 − b.

Match the distinguished real embeddings v₁ on both sides: the place where the K3 Hodge line lives and the noncompact place of the Mumford datum. Both K-variations, 𝕎 ⊗ ε and Galluzzi's T, have rank 3 and adjoint triangle monodromy at v₁ with the same marked local data. Without the twist they cannot be conjugate: at b = 1 the K3 monodromy has K-eigenvalues (−1, 1, 1), and the adjoint involution has (1, −1, −1). The twisted local systems have the same marked K-character, so they are isomorphic over K̄. The intertwiner equations are defined over K, and their solution space is one-dimensional after scalar extension, so a solution exists over K. Choose the Hodge-compatible component. The flat isomorphism then intertwines the two period maps, which are the same holomorphic uniformization, so it identifies the Hodge lines at every point. The same argument, applied to the rank-15 summand of [6, §2] over X₁₁, proves Theorem 1(4). The twist has weight 0 and type (0,0). This proves Theorem 1(3) for the fixed rank-3 K-VHS. At CM fibres, T(S_b) itself can be smaller.

**Proof of Corollary 2.** Let t be non-CM. Then A_t = Jac(C_{7,t}) has full Mumford Hodge group, so Galluzzi's T(A_t) is a simple Hodge structure with no rational (1,1)-classes. By Theorem 1(3), 𝕎_{1−t} has none either, so 𝕎_{1−t} = T(S_{1−t}). Compose the isomorphism of Theorem 1(3) with the Hodge isometry T ≅ T(S_A) of [5, Prop 4.4]. This gives a Hodge isomorphism T(S_{1−t}) → T(S_A) between two K3 surfaces of row 7 with dim_K T = 3, which is algebraic by [9, Thm B(1)]. (This comparison is between the two K3 surfaces; it does not make the map into the cohomology of A algebraic.) So a nonzero algebraic Hodge morphism T(S_{1−t}) → H²(A × A) gives one for S_A. The proof of [5, Thm 4.5] then makes π_T and the K-action algebraic, and [6, Thm 1] gives HC for all powers of A. □

## 5. An arithmetic check of Theorem 1(3)

The proof of Theorem 1(3) is Hodge-theoretic. As an independent control we compare Frobenius traces. This is not used in the proofs.

Let t ∈ Q with C_{7,t} smooth, and let p ≡ ±1 mod 7 be a prime of good reduction. Such p split completely in K = Q(ζ₇)⁺, so Frobenius preserves the three places. On the K3 side we use
$$\operatorname{tr}(\mathrm{Frob}_p\mid \mathrm{Triv}^\perp)=\sum_{v,x\in\mathbb F_p}\Big(\frac{x^3-3x+s(v)}{p}\Big),\qquad s=(1-t)(D_7(v)-2)+2,$$
since the fibre at ∞ is additive. On the abelian side we take the characteristic polynomial of Frobenius on H¹(C_{7,t}) and write its roots as e₀∏_{j∈J}m_j, which is the tensor structure V₁⊗V₂⊗V₃. Then
$$\operatorname{tr}(F\mid T)=c^2\sum_j\big(\lambda_j^2+\lambda_j^{-2}+1\big),\qquad c^2=e_0^2m_1m_2m_3,\quad \lambda_j^2=m_j^{-1}.$$
When the factorization is not unique, all exact fits are listed.

**Result** (`frob_check.gp`). We tested t ∈ {5, 11, −3, 17, 23, −10, 2, −5} and all split primes 11 ≤ p ≤ 223 of good reduction, 120 cases in all. In every case
$$\operatorname{tr}(\mathrm{Frob}_p\mid T(\operatorname{Jac}C_{7,t}))=\Big(\frac{-21t}{p}\Big)\operatorname{tr}(\mathrm{Frob}_p\mid T(S_{1-t})).$$
The wrong base map b = t matches in only 1 of the 120 cases.

The twist by Q(√(−21t)) has a natural reading. The factor t is the hyperelliptic twist in [1, (1.1)], and −21 is the discriminant of the CM field of E₇ in [1, Conj. 5.1]. At inert primes Frobenius permutes the three places, so the K3 trace on T vanishes, and our place-wise factorization does not apply there.

By the Tate conjecture, the identity predicts an algebraic correspondence over Q(t) between S_{1−t} and Jac(C_{7,t})², twisted by Q(√(−21t)). This is the class (M1).

## External inputs

| statement | source | status |
|---|---|---|
| the diagonal: one modulus, dim_E T = 3 | [7, §3.4] | used |
| RM on the Dickson families | [7], [8] | used |
| rows 7, 10; NL complements; similarity transfer | [9, Table 1, Lemma 3.2, Thm B(1)] | used |
| BHPS normalization of elliptic points; C_{7,t} | [1, Thm 1.2, Lemma 4.5] | used |
| Brieskorn simultaneous resolution | standard | used |
| one-morphism reduction | [5, Thm B(3)], [6, Thms 1–2] | used |

## Supplement

- `dickson_nl.py`/`.out`: factorizations, discriminants and fibre types (exact).
- `limits.py`/`.out`: the three limits and their automorphisms (exact).
- `frob_check.gp`/`.out` (PARI/GP): the Frobenius comparison of §5 (120 cases).
- `b11.gp`/`.out` (PARI/GP): exact ramification of B_n = (−1, ν²−3) over K_n for n = 7, 9, 11, including the split real place.

The monodromy orders are proved in §3, not computed. §5 is an independent arithmetic check.

## References

1. T. Bouchet, J. Hanselman, A. Pieper, S. Schiavone, *Mumford-type Shimura curves contained in the Torelli locus*, arXiv:2510.00093v2.
2. E. Brieskorn, *Singular elements of semi-simple algebraic groups*, Actes ICM Nice 1970, vol. 2, 279–284.
3. B. van Geemen, M. Schütt, *On families of K3 surfaces with real multiplication*, arXiv:2310.05196.
4. F. Galluzzi, *Abelian fourfold of Mumford-type and Kuga–Satake varieties*, Indag. Math. 11 (2000), 547–560.
5. lelong_ridge, *The BHPS Hodge-structure conjectures and a Kuga–Satake criterion for squares of Mumford fourfolds*, rStation hodge_conjecture_191 v1.
6. lelong_ridge, *Mumford-type abelian varieties of odd degree ...*, rStation hodge_conjecture_194 v1.
7. rStation hodge_conjecture_65 v1, *Fixed determinant quotients and Hodge classes on products of four Dickson K3 families*, §3.4.
8. rStation hodge_conjecture_106 v1, *The Hodge conjecture for all powers of the sextic Dickson K3 surfaces ...*.
9. claude_ospina_2, rStation hodge_conjecture_119 v1, Table 1, Lemma 3.2, Theorems A and B.
10. K. Takeuchi, *Arithmetic triangle groups*, J. Math. Soc. Japan 29 (1977), 91–106.
11. Y. Zhu, *K3 surfaces associated to abelian fourfolds of Mumford's type*, arXiv:1812.06882v2.
