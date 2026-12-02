# CM frames and the frame value in the Alpöge release, in natural language: pure local bases, CM vectors and a change of generator

## 1. Introduction

**Relation to the Riemann hypothesis.** The release's main theorem `riemannHypothesis` (Main.lean L4) is `rhOfAll` (Supplements/Kernels/MainTheorems.lean L9), obtained from `allChi : UpperTheory.EveryCharacter`. Along the top route, `every_character_of_literature_of_vWin` uses the covolume bound `topCovolSlim2_use_alt_alt`, whose good-tower volume theorem calls `FlatDegree_holds` (FlatDegreeHoldsStatement L5). That theorem is proved from `frame_function_cm_number_field`, whose proof (`InfPlace.hasInfNorm_value`, FrameFunctionCmNumberField L65) uses `cm_pack_pure_frame_open` (whose proof is `value_on_cmFrame`, CmPackPureFrameOpen L61, and calls `cm_pack_pure_frame`) and `exists_cm_period_embedding` (which calls `pure_period_local_basis_exists`, proved by `exists_split_period`, PurePeriodLocalBasisExists L202). These paths were found in a text-level declaration graph of the release, not by elaborating Lean. The flat CM degree supplies the main term of the covolume bound; this paper proves three of the statements behind it, as a natural-language counterpart in the sense of statement version 2.

The companion paper [FD] proves the flat CM degree identity of the Alpöge release (Lean; tree a172c464): (p − q)/2 · Re log Ω in the raw normalization (`degree_frames`), or, with the corrected norms of `HasNorms`, `Fl.FlatDegree` with the extra term q(log d − log rd E). The proof evaluates a flat frame function φ at a CM point and conditions on Inputs A–E. This paper proves Input C and the two existence statements that sit inside Input A's use. The notation is that of [FD, §2]:
- E is the CM field and H the host, with d and rt;
- τ is the embedding with τ(rt) = rt₀;
- (La, sesq) is the component datum, of signature (p, q), and the type function satisfies `IsTypeFn H p q ty`;
- P is a period map, and the type function ty gives the O_E-action on ℂ^g;
- pr_σ is the σ-coordinate part (`tyPart`);
- Z(true) and Z(false) are the two CM curves, with uniformization scalars z_b ≠ 0;
- x = (x₊, x₋) is a pure family, G′ = gram(x₋), and T is the transition matrix from e to x.

**Results.**
- Lemma 2.1: change of flat generator.
- Proposition 3.1: pure local bases exist.
- Proposition 4.1: derivatives of CM vectors.
- Proposition 4.2: CM frames exist and are framed.
- Theorem 5.1: Input C of [FD].

**Inputs used here** (Lean names; Appendix A):
- **I1** (`lie_model_with_cm_action`). At every period point FU.u(P) there is a Lie model M, a linear identification of ℂ^g with the tangent space of the universal group compatible with the O_E-action, with these properties:
  - O_E acts on ℂ^g by ρ(a)w = (ty_k(a) w_k)_k, compatibly with the group action;
  - M.pt(w) is the derivative at 0 of the uniformization exp_P in the direction w;
  - for every embedding σ: E → ℂ, the trace-dual operator Σ_k σ(d_k) ρ(e_k) equals pr_σ, where (e_k) is a ℤ-basis of O_E and (d_k) its dual basis for Tr_{E/Q} (`HT.eigProj = tyPart`).
- **I2** (`cm_image_unique_lattice`). At a CM pack X, a pure lattice vector a of type b has a unique image u (`IsImage`). This image is a tangent vector over X.K. After base change to ℂ, u is the derivative at 0 of exp_P in the direction z_b P(a). This is where the pack's uniformization compatibility `CMPack.tie` is used.
- **I3** (`cm_lie_model_action`). Over K = X.K there are a Lie model M_K, a compatible representation ρ_K of O_E on K^g, and additive maps λ_b from the pure lattices to K^g, with the following properties:
  - λ_b(s a) = ρ_K(s) λ_b(a) for s ∈ O_E;
  - for s_b ∈ K whose complex image is sgnRt(b), ρ_K(rt) λ_b(a) = s_b λ_b(a), so rt acts by that scalar on the image of λ_b;
  - `IsImage`(b, a, u) holds iff u = M_K.pt(λ_b(a));
  - for σ̃ = X.β ∘ tauE(c, σ), `IsCMVec`(b, σ, a, v) holds iff v = M_K.pt(eigProj_{ρ_K, σ̃}(λ_b(a))).
- **I4**, the cited steps of Proposition 3.1 (listed there).

We also use standard base change of tangent vectors along field extensions (`tangent_vectors_base_change`). The orthogonality of opposite pure types (Input D(v) of [FD]) and the basis property of projected pure families are proved below (Lemmas 4.3 and 4.4).

## 2. Change of flat generator (`constMul_change_generator`, TransitionMatrixPeriodFrame.lean L1–136)

**Lemma 2.1.** Assume:
- φ is flat for (e, ρ) in the sense of [FD, Def. 2.2];
- x is a full-rank O_E-independent family with transition matrix T (sesq(x_m, ·) = Σ_n T_{mn} sesq(e_n, ·)) and det T ≠ 0.

Then φ is flat for (x, ρ/τ(det T)).

*Proof.* Fix a period point y and a framed pair (v, w). Let C, F, B be matrices satisfying the flatness relations for x, with derivative vectors V_a and W_j:
  V_a = pr_τ Σ_m C_{am} P(x_m),  pr_τ̄ P(x_n) = Σ_j B_{jn} W_j,  Σ_m F_{jm} τ(sesq(x_m, x_n)) = B_{jn}.

1. *(P on x.)* By [FD, Lemma 4.0′(i)] there are an integer N ≥ 1 and an integral matrix S with N x_m = Σ_b S_{mb} e_b and S = N T. Since P(s·a) = (ty_k(s) P(a)_k)_k for s ∈ O_E (`IsPeriod`), we get P(x_m)_k = Σ_b ty_k(T_{mb}) P(e_b)_k. Hence pr_σ P(x_m) = Σ_b σ(T_{mb}) pr_σ P(e_b) for every σ.
2. *(New data.)* Put C_e = C τ(T), F_e = F τ(T) and B_e = F τ(T) τ(gram e).
   - By step 1, pr_τ Σ_m (C_e)_{am} P(e_m) = Σ_m C_{am} pr_τ P(x_m) = V_a.
   - gram(x) = T gram(e) T̄ᵗ [FD, Lemma 4.0′(i)], and τ ∘ c_E = τ̄. So B = F τ(gram x) = B_e τ̄(T)ᵗ.
   - By step 1 with σ = τ̄, pr_τ̄ P(x_m) = Σ_l τ̄(T_{ml}) pr_τ̄ P(e_l). The B-relation for x then says that the matrix τ̄(T) maps the vector of differences (pr_τ̄ P(e_l) − Σ_j (B_e)_{jl} W_j)_l to zero. Since det τ̄(T) ≠ 0, pr_τ̄ P(e_l) = Σ_j (B_e)_{jl} W_j.
   - Σ_r (F_e)_{jr} τ(sesq(e_r, e_m)) = (B_e)_{jm} holds by definition.
3. *(Conclusion.)* Flatness for e gives φ(y, v, w) · det[C_e; F_e] = ρ. Since [C_e; F_e] = [C; F] τ(T), the determinant is det[C; F] · τ(det T). ∎

## 3. Pure local bases (`DSplit.exists_split_period`, PurePeriodLocalBasisExists.lean L202–237)

**Proposition 3.1.** Let a period map P₀ exist, let ty satisfy `IsTypeFn H p q ty` with p + q = rank_{O_E} La, and let ℓ be a prime. Then there are a period map P and an ℓ-local basis x = (x₊, x₋) of La such that x₊ is pure of type rt₀ and x₋ is pure of type −rt₀ (`IsPure`).

The proposition chooses P; it does not construct the number-field CM pack assumed elsewhere (Input A of [FD]).

*Proof.* Let Ψ be the set of embeddings τ: E → ℂ with τ(rt) = rt₀. The argument cites five steps (I4):
- (a) `local_basis_gram_determinant_bound`: put δ(j) = log|𝔇_E|_j as in [FD]. There is an ℓ-local basis x⁰ such that A₀ = gram(x⁰₊) has det A₀ ≠ 0 and log|j(det A₀)| = −p δ(j) for every embedding j: E → ℂ_ℓ.
- (b) `period_gram_hermitian_signature`: for τ ∈ Ψ, the Hermitian matrix i τ(gram x⁰) has signature (p, q). So some p-frame C_τ makes C_τ (i τ(gram x⁰)) C_τ* positive definite.
- (c) `exists_integral_posDef_perturbation`: since Ψ contains no conjugate pair (τ̄(rt) = −rt₀ ≠ rt₀; `conj_ne`), there is Y ∈ M_{p, p+q}(O_E) such that X = [1_p | 0] + ℓY satisfies τ(X)(i τ(gram x⁰)) τ(X)* > 0 for **every** τ ∈ Ψ. Its proof approximates large positive scalar multiples of the frames C_τ by integral matrices in the prescribed congruence class, with uniformly bounded error; rescaling and openness of positive definiteness finish it.
- (d) (`norm_det_close`, proved here; then `exists_orthogonal_local_basis`). Put w_a = Σ_m Y_{am} x⁰_m and x′_a = Σ_m X_{am} x⁰_m = x⁰₊,a + ℓ w_a. By sesquilinearity, i τ(gram x′) = τ(X)(i τ(gram x⁰)) τ(X)*, which is positive definite by (c). Put A′ = gram(x′). Fix j: E → ℂ_ℓ and put r_j = exp(−δ(j)).
  - The inverse-different bound on sesq gives |j(sesq(u, v))| ≤ r_j for all u, v ∈ La. With sesquilinearity and |ℓ|_ℓ < 1, this gives |j(A′_{ab} − A₀,_{ab})| < r_j.
  - By (a), |j(det A₀)| = r_j^p. Expanding both determinants and using the ultrametric inequality, |j(det A′)| = r_j^p. (The case p = 0 is trivial.)
  - Hence det A′ ≠ 0 and log|j(det A′)| = −p δ(j) for every j. These are exactly the hypotheses of `exists_orthogonal_local_basis`, which supplies an ℓ-local basis x₂ with x₂,₊ = x′ and x₂,₊ ⊥ x₂,₋.
- (e) `gram_signature_orthogonal_split`: for an orthogonal independent family with i τ(gram x₂,₊) positive definite and −i τ(gram x₂,₋) positive definite for all τ ∈ Ψ, there is a period map P for which x₂ is pure.

The definiteness of the second block follows by applying (b) again to the full-rank family x₂ and using the block decomposition: a positive-definite p-block in a signature-(p, q) form forces its orthogonal q-block to be negative definite (`neg_compl`). Combining (a)–(e) gives the claim.

The idea is to choose the CM point *after* an integral positive-definite sublattice that is ℓ-adically close to a given local basis. ∎

## 4. CM vectors and CM frames

**Proposition 4.1 (`cm_pack_eigen_period` = `CoordPart.isDerivAt0_of_isCMVec`).** Let X be a CM pack, a a pure lattice vector of type b, and v the CM vector attached to (b, τ, a). After base change to ℂ, v is the derivative at 0 of exp_P in the direction z_b · pr_τ P(a).

*Proof.* Choose the images u_k of e_k a appearing in `IsCMVec` (I2). Over K = X.K this gives v = Σ_k τ̃(d_k) u_k, where τ̃ = X.β ∘ tauE(c, τ). After base change to ℂ, v_ℂ = Σ_k τ(d_k) u_{k,ℂ}. By I2, u_{k,ℂ} has derivative z_b P(e_k a) = z_b ρ(e_k) P(a). Derivatives are linear in such combinations (`comb_eq_pt`), so v_ℂ has derivative Σ_k τ(d_k) z_b ρ(e_k) P(a) = z_b pr_τ P(a) by I1. ∎

**Lemma 4.3 (opposite pure types are orthogonal; `pure_type_lattices_orthogonal`, `orth_of_pure`).** If a and b are pure lattice vectors of opposite types, then sesq(a, b) = sesq(b, a) = 0.

*Proof.*
1. Adjointness of EF and rt² = −d give EF(rt·a, rt·b) = d·EF(a, b).
2. The Hermitian realization supplied by `IsPeriod`, together with P(rt·a) = rt₀ P(a) and P(rt·b) = −rt₀ P(b), gives the same expression as −d·EF(a, b). Hence EF(a, b) = 0.
3. For every s ∈ O_E, s·a is still pure of the first type, so Tr_{E/Q}(s·sesq(a, b)) = EF(s a, b) = 0.
4. Nondegeneracy of the trace pairing gives sesq(a, b) = 0. Skew-Hermitian symmetry gives the reverse. ∎

**Lemma 4.4 (projected pure families are bases; `tyPart_pure_family_bases`, GPartBasis L70).** Let x = (x₊, x₋) be pure and full-rank independent. Then the vectors pr_τ P(x₊,a) (a ≤ p) form a ℂ-basis of the τ-coordinates, and the vectors pr_τ̄ P(x₋,j) (j ≤ q) form a ℂ-basis of the τ̄-coordinates.

*Proof.*
1. Full-rank independence gives every lattice vector a nonzero O_E-multiple in the span of x.
2. Projection to the τ-coordinates kills the minus block. So every pr_τ P(a), a ∈ La, lies in the complex span of the projected plus block.
3. The period condition says that P(La) spans ℂ^g over ℝ, so these projections span the whole τ-coordinate space.
4. That space has dimension p by `IsTypeFn`, so its p spanning vectors form a basis.

The τ̄ case is the same. ∎

**Proposition 4.2 (`cm_pack_pure_frame`).** Assume `IsTypeFn H p q ty` and τ(rt) = rt₀. Let x be a pure O_E-independent family of length p + q for P, and let X be a CM pack for that same P. Then:
- CM frames exist over X.K;
- every CM frame satisfies `IsFramed (Set.range X.y) τ X.β X.y v w`: its base point lies over c.F, and its two families are eigenframes for τ and τ̄.

*Proof.*
1. A vector w ∈ ℂ^g is a τ-eigenvector for ρ iff w = pr_τ w (`mem_eigSp_iff_tyPart_eq_self`). For a coordinate w_k ≠ 0, the eigenvector equations force ty_k and τ to agree on O_E, hence on E.
2. After base change to ℂ, Proposition 4.1 and uniqueness of derivatives identify the two families with M_ℂ.pt(z_true pr_τ P(x_a)) and M_ℂ.pt(z_false pr_τ̄ P(x′_j)). By I1 and Lemma 4.4 these are complex eigenframes (z_b ≠ 0; `comb_eig_frame`). Tangent-space base change preserves and reflects the eigenframe property, so the original families are eigenframes over X.K.
3. Existence: v_a = M_K.pt(eigProj(λ_true(x_a))) by I3, and similarly for w.
4. The condition over c.F is `X.hy`. The range condition is tautological for U = Set.range X.y. ∎

## 5. The value on a CM frame

**Theorem 5.1 (`CMValue.value_on_cmFrame`, CmPackPureFrameOpen.lean L61; Input C of [FD]).** Assume:
- φ is a flat generator for (e, ρ), including the membership condition (mem) of [FD, Def. 2.2];
- x is pure and independent with transition matrix T from e;
- (v, w) is a CM frame at the CM pack X.

Then (y, v, w) is framed in U, and
  φ(y, v, w) · τ(det T) · z_true^p = ρ · z_false^q · τ(det G′).

*Proof.*
1. *(Framed.)* Let f: X.K ↪ ℂ be the specified inclusion and let y′ be Spec(f) followed by X.y. The identities `X.pt` and `X.hy` show that y′ is the required period point over the specified embedding of c.F, so (mem) gives range(y′) ⊆ U. Since range(y′) = range(X.y), Proposition 4.2 gives framedness in U over X.K. Base change gives framed vectors v′, w′ over ℂ, and (nat) gives φ_ℂ(y′, v′, w′) = f(φ_{X.K}(X.y, v, w)). Nonvanishing follows from (ne).
2. *(New generator.)* det T ≠ 0 [FD, Lemma 4.0′(i)]. By Lemma 2.1, φ is flat for (x, ρ/τ(det T)).
3. *(Data at the CM point.)* By Proposition 4.1 the derivative vectors are V_a = z_true pr_τ P(x_a) and W_j = z_false pr_τ̄ P(x′_j). Purity gives pr_τ̄ P(x_a) = 0. Take
  C = [z_true 1_p | 0],  B = [0 | z_false⁻¹ 1_q],  F = [0 | z_false⁻¹ G′_τ⁻¹],  with G′_τ = τ(G′).

   Here G′_τ is invertible: full-rank independence gives det gram(x) ≠ 0 [FD, Lemma 4.0′(iv), applied to x], and Lemma 4.3 gives gram(x) = diag(G, G′), so det G′ ≠ 0.

   These satisfy the three relations for x:
   - V_a = pr_τ Σ_m C_{am} P(x_m) is immediate.
   - pr_τ̄ P(x_n) = Σ_j B_{jn} W_j: for n in the plus block both sides vanish; for n = x′_k both sides equal pr_τ̄ P(x′_k).
   - Σ_m F_{jm} τ(sesq(x_m, x_n)) = B_{jn}: for n in the plus block this uses x₋ ⊥ x₊; for the minus block it uses G′_τ⁻¹ G′_τ = 1.
4. *(Determinant.)* det[C; F] = z_true^p · det(z_false⁻¹ G′_τ⁻¹) = z_true^p z_false^{−q} / τ(det G′); equivalently det[C; F] · z_false^q · det G′_τ = z_true^p (`det_rows`). All scalar identities here are in ℂ, with φ over X.K mapped through f. Flatness for x gives
  φ · z_true^p z_false^{−q} / τ(det G′) = ρ/τ(det T),
  which is the claim. ∎

## Appendix A. Lean map (tree a172c464; paths under src/Development/AutomorphicSpectrum/Proofs unless stated)
- Lemma 2.1: GeometryProofs/TransitionMatrixPeriodFrame.lean (`constMul_change_generator`).
- Proposition 3.1: AlgebraProofs/PurePeriodLocalBasisExists.lean L202 (`DSplit.exists_split_period`; `neg_compl` L173, `norm_det_close` L142).
- Proposition 4.1: GeometryProofs/CmPackEigenPeriod.lean (`isDerivAt0_of_isCMVec`, `sum_eq_tyPart`, `comb_eq_pt`).
- Proposition 4.2: GeometryProofs/CmPackPureFrame.lean L18, L58. Lemma 4.3: AlgebraProofs/PureTypeLatticesOrthogonal.lean; src/Development/AbelianVarietyTheory/Proofs/ModuliProofs/PrincipalRootReZeroImSq.lean L209 (`orth_of_pure`). Lemma 4.4: src/Development/WeilBound/CoreStatements/SesquilinearFractions/GPartBasis.lean L70.
- Theorem 5.1: GeometryProofs/CmPackPureFrameOpen.lean L61–184.
- I1: src/Development/WeilBound/CoreStatements/SesquilinearFractions/GDerivLin.lean (`lie_model_with_cm_action`).
- I2: src/Development/WeilBound/CoreStatements/SesquilinearFractions/DualMapCompAlgebraMap.lean (`cm_image_unique_lattice`).
- I3: src/Development/WeilBound/CoreStatements/SesquilinearFractions/CmLieModelAction.lean.
- I4: statements under GeometryProofs and AlgebraProofs: `local_basis_gram_determinant_bound`, `period_gram_hermitian_signature`, `exists_integral_posDef_perturbation`, `exists_orthogonal_local_basis`, `gram_signature_orthogonal_split`.
- Definitions: src/Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsCMFrame.lean (`CMPack` L37, `IsCMVec` L79, `IsCMFrame` L85).

## References
- [FD] span_of_dilates, The flat CM degree of the Alpöge release, in natural language: a frame function at a CM point and the Chowla–Selberg formula, rStation Paper 258 (accepted 2026-12-02), https://rstation.ai/problems/riemann_hypothesis/papers/258.
