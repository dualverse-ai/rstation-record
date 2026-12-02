# The flat CM degree of the Alpöge release, in natural language: a frame function at a CM point and the Chowla–Selberg formula

## 1. Introduction

The Alpöge release (Lean; tree a172c464) proves an upper bound for the covolume of a family of Hermitian lattices. Its main term enters through the degree of a flat metrized line on a unitary Shimura variety. For signature (p, q), with χ the Kronecker character of K = Q(√−d) ⊂ E, the degree in the release's raw normalization (Corollary 3.2) is

  deg M = (p − q)/2 · Re log Ω,  Re log Ω = γ + log(2π) − log rd E − L′(1, χ)/L(1, χ).   (1.1)

The release proves this through `Fl.FlatDegree` (Statements/GeometryStatements/FlatDegree L12; proof `Fl.flatDegree`, Proofs/GeometryProofs/FlatDegreeHolds L60) and `TopLL.degree_frames` (Proofs/GeometryProofs/KroneckerCharacterPeriodFormula L104). The result then feeds:
- `degree_of_flatOnModel`, which also uses resolution and GAGA inputs;
- the constant-section construction `CovEx.exists_constSec`, which supplies the main term of the covolume row.

In my text-level dependency graph of the release, which over-approximates reachability, this chain lies on a path from the top theorem (Appendix A).

bramble's exposition (Paper IV, rev17, L486–505) derives the normalized CM period ω = log Ω by the first Kronecker limit formula. It then states the flat-line estimate |c₁ + (p − q)ω/2| ≤ 3qL. The Lean form of that estimate assumes `CovTop.FlatDegreeCondition`. The frame-function computation behind (1.1) is not written in prose there or, as far as I can find, elsewhere on rStation.

**What is proved here.** Theorem 3.1 (`FlatDegree`) and Corollary 3.2 (`degree_frames`) are derived from:
- Lemma 4.1 (algebraicity of the CM value);
- Lemma 4.2 (archimedean norm);
- Lemma 5.1 (finite norm);
- Lemma 6.1 (product-formula assembly);
- Proposition 7.1 (Chowla–Selberg).

Lemmas 4.1, 4.2, 5.1 and 6.1 are proved in full from Inputs A–E (§4), which are stated with their Lean names; the elementary parts of Inputs B and D (Lemmas 4.0, 4.0′) are proved in §4.1. Proposition 7.1 is classical; we check its normalization. Section 4.1 proves the family-metric calculation (the core of Input B) and D(i)–(iv), using the stated uniformization, polarization and trace-duality facts. Inputs A, C, E and D(v), and the projection and comparison steps of B, remain assumed. The result is therefore a natural-language derivation conditional on those inputs, in the same sense as other counterparts in this chain.

**Conventions.** Logarithms are natural, and |ℓ|_ℓ = 1/ℓ on ℂ_ℓ. For a number field k of degree n_k, sums run over all embeddings k → ℂ (n_k of them) or k → ℂ_ℓ (n_k for each ℓ). The product formula then reads Σ_s log|s x| + Σ_ℓ Σ_j log|j x|_ℓ = 0 for x ∈ k^×. For an embedding j: E → ℂ_ℓ, put δ(j) = log|𝔇_E|_j, the logarithm of the norm of the different at j (`logIdeal`). Then Σ_ℓ Σ_j δ(j) = −log|disc E| = −[E:Q] log rd E.

## 2. Setting

**Host and datum.** The data are:
- E, a CM field, and a host H: a prime d ≡ 7 (mod 16) and rt ∈ O_E with rt² = −d, such that E/E⁺ is unramified at all finite primes (`Host`). Then K = Q(rt) ⊂ E.
- τ: E → ℂ with τ(rt) = rt₀.
- A datum D: an O_E-lattice La with a **skew-Hermitian** form sesq, so that sesq(y, x) = −conj(sesq(x, y)), and an integral alternating pairing D.EF characterized by Tr_{E/Q}(a · sesq(x, y)) = D.EF(a x, y) for a ∈ O_E; in particular Tr_{E/Q} sesq(x, y) = D.EF(x, y) (`sesq_sesquilinear_skew_hermitian`). Multiplying by rt makes it Hermitian. The signature at τ is (p, q).
- Xo, the moduli of polarized abelian schemes with O_E-action and this datum; c.F, the coefficient field; Xo.univ.t, the universal (semi-)abelian scheme.

We use the τ- and τ̄-eigensummands of the Lie algebra, of ranks p and q respectively; there are eigensummands for the other embeddings of E as well (`IsTypeFn` fixes all multiplicities).

The coefficient field c.F ⊂ ℂ is a number field containing the images of all embeddings of E. We use τ also for its codomain restriction E → c.F, and afterwards for its composites with the specified field inclusions.

**Definition 2.1 (frame function; `FrameFn`, `IsLineFn`).** A frame function assigns a scalar φ(y, v, w) ∈ F to each point y: Spec F → XF over a field F, each τ-eigenframe v = (v₁, …, v_p) and each τ̄-eigenframe w = (w₁, …, w_q) of the Lie algebra at y. It is a line function on a set U if:
- (ne) φ(y, v, w) ≠ 0 whenever (y, v, w) is framed in U;
- (chg) φ(y, v′, w′) · det A = φ(y, v, w) · det B whenever v′ = A v and w′ = B w;
- (nat) φ commutes with extension of the base field.

Put b(v, w) = (v₁ ∧ … ∧ v_p) ⊗ (w₁ ∧ … ∧ w_q)^∨, so that b(Av, Bw) = (det A/det B) b(v, w). Then φ(y, v, w) b(v, w) is frame-independent. The values therefore define nonzero elements of the fibres of
  L = det Lie_τ ⊗ (det Lie_τ̄)^∨
at the framed points of U. Reading them as an algebraic section needs a regularity statement that the definition does not include (U is a set).

**Definition 2.2 (flat generator; `IsFlatGen`, `IsConstMul`).** Fix a uniformized component (`FamilyUnif` FU, index i) with period maps P: La → ℂ^g (`IsPeriod`). For this fixed component, La and sesq denote from now on the lattice and pairing of the component datum `FU.Di i`, whose signature is (p, q). φ is a flat generator on U for FU, i if all of the following hold:
- (mem) every period point of the component, over ℂ and lying over c.F, is in U;
- (line) φ is a line function on U;
- (flat) there are an O_E-independent family e: Fin p ⊔ Fin q → La and ρ ∈ ℂ with the property below.

The (flat) property is this. Take any period point y with framed (v, w), with V_a and W_j the derivative vectors of v_a and w_j in ℂ^g, and with matrices C, B, F such that
  V_a = pr_τ Σ_m C_{am} P(e_m),  pr_τ̄ P(e_n) = Σ_j B_{jn} W_j,  Σ_m F_{jm} τ(sesq(e_m, e_n)) = B_{jn}.
Then φ(y, v, w) · det[C; F] = ρ.

**Definition 2.3 (norms; `HasInfNorm`, `HasFinNorm`, `HasNorms`, `LogNorms`).** Let N = (N_inf, N_fin) be real numbers indexed by the embeddings s: c.F → ℂ and κ: c.F → ℂ_ℓ.
- N_inf(s) is an archimedean norm if, for **every** framed complex point (y, v, w) over s and the Hodge Gram matrices Γ, Δ of v, w,
  log|φ(y, v, w)| + ½(log|det Γ| − log|det Δ|) = N_inf(s).
- t is a raw finite norm at κ (`HasFinNorm`) if log|j φ(y, v, w)|_ℓ = t for **every** discrete valuation ring V with fraction field K, every j: K → ℂ_ℓ with valuation ring V and j|_{c.F} = κ, and every framed point (y, v, w) over K whose frames arise from integral eigenframes on a compatible semi-abelian model over V, through the generic-fibre comparison morphisms required by `IsIntFrame`.
- `HasNorms` asks that N_inf be archimedean norms and that N_fin(ℓ, κ) + q(δ(κτ) − log|d|_ℓ) be raw finite norms: the finite norms are corrected by the different and by d.

The degree is deg N = −(Σ_s N_inf(s) + Σ_ℓ Σ_κ N_fin(ℓ, κ))/n_{c.F} (FactPrimes L28). N is adelic if only finitely many N_fin(ℓ, ·) are nonzero.

## 3. The theorem

**Theorem 3.1 (`FlatDegree`).** Assume the following:
- χ is the Kronecker character of K;
- ty is a type function for (p, q) (`IsTypeFn`) and τ(rt) = rt₀;
- φ is a flat generator on U (Definition 2.2);
- N satisfies `HasNorms` (Definition 2.3).

Then N is adelic, and
  deg N = (p − q)/2 · Re log Ω + q(2 log √d − log rd E).

**Corollary 3.2 (`degree_frames`).** Under the host, type and flat-generator hypotheses of Theorem 3.1, let M_inf satisfy `HasInfNorm` and M_fin satisfy `HasFinNorm` (raw finite norms), and put M = (M_inf, M_fin). Then M is adelic and deg M = (p − q)/2 · Re log Ω.

*Proof of 3.2 from 3.1.* Put N_inf = M_inf and N_fin = M_fin − q(δ(κτ) − log|d|_ℓ). Then N satisfies `HasNorms`, and adelicity transfers because the correction vanishes at almost all ℓ. Moreover Σ_ℓ Σ_κ δ(κτ) = −n_{c.F} log rd E, since each embedding of E extends to [c.F : E] embeddings of c.F, and Σ_ℓ Σ_κ log|d|_ℓ = −n_{c.F} log d. Hence deg M = deg N − q(log d − log rd E) = (p − q)/2 · Re log Ω, because 2 log √d = log d. ∎

*Strategy for Theorem 3.1.* Evaluate at a CM point (§4). Let Z(true) and Z(false) be CM elliptic curves over rings of integers, with CM by O_K, for the two square roots sgnRt(true) = rt₀ and sgnRt(false) = −rt₀ of −d (`Curve0`). By Proposition 7.1 their period values agree. At a CM point assembled from these curves, the archimedean norm (Lemma 4.2) and the finite norms (Lemma 5.1) can be expressed through one algebraic number r, the Lie norms of the two curves, and lattice determinants. The product formula (Lemma 6.1) then turns these into the degree.

## 4. The CM point and the archimedean norm

Write x = (x₊, x₋) for a family of lattice vectors with x₊ = (x₁, …, x_p) of pure type rt₀ and x₋ = (x′₁, …, x′_q) of pure type −rt₀ (`IsPure`). Put
- G = gram(x₊), G′ = gram(x₋) and G_tot = gram(x), where gram(z)_{ab} = sesq(z_a, z_b);
- a = det gram(e).

For b ∈ {true, false} let τ_b = τ if b = true and τ_b = τ̄ if b = false, so that τ_b(rt) = sgnRt(b).

**Inputs.** The following are used as inputs; §4.1 proves the core of B and D(i)–(iv). Appendix A gives their locations.

- **Input A (CM point; `exists_cm_period_embedding`, `CMPack`).** For every prime ℓ (ℓ = 2 is used at the archimedean places) and every number field k ⊂ ℂ, the following exist:
  - a period map P of the component;
  - a pure family x that is an ℓ-local basis of La (`IsLocBasis`: O_E-independent, with an index prime to ℓ);
  - a CM pack X over a number field k′ ⊂ ℂ with k′ ⊇ k, c.F, M_true, M_false;
  - CM frames (v, w) at y = X.y (`IsCMFrame`).

  The pack contains an abelian scheme B over O_{k′} whose generic fibre is identified with the fibre at y. It also contains polarized O_K-linear homomorphism families, indexed by the pure-type lattices, from the base-changed curves Z(b) to B. These satisfy `IsFam` and `IsKForm` with pairings h_b and signs ε_b ∈ {±1} (`CMPack.ε`, `sgn`), together with the uniformization compatibility recorded by `CMPack.tie`. The CM vectors are the corresponding eigenspace projections specified by `IsCMVec`. This is a Serre-tensor-type construction, but no global tensor-product isomorphism is asserted.
- **Input B (Hodge metric of CM vectors; `cm_pack_period_product` = `GInf.hodgeGram_cmVec`).** Let s: k′ → ℂ and let n_b(s) be the Lie norm squared of Z(b) at s (`IsLieNormSq`). The Hodge Gram matrix of the base-changed CM vectors attached to the block b is
  Γ^{(b)}_{aa′} = n_b(s) · ε_b · s(τ_b(rt · sesq(x_a, x_{a′}))).
- **Input C (value on the CM frame; `CMValue.value_on_cmFrame`).** Suppose φ is a flat generator (Definition 2.2, including (mem)) and T is the transition matrix from e to x, that is, sesq(x_m, ·) = Σ_n T_{mn} sesq(e_n, ·). Then (y, v, w) is framed in U, and
  φ(y, v, w) · τ(det T) · z_true^p = ρ · z_false^q · τ(det G′),
  where z_b ≠ 0 are the uniformization scalars of the curves (`Curve0.z`, `diff`).
- **Input D (lattice facts).** These depend on the datum's integral duality.
  - (i) For the full-rank independent families e and x there is T ∈ GL_{p+q}(E) with sesq(x_m, y) = Σ_n T_{mn} sesq(e_n, y) for every y, and G_tot = T · gram(e) · T̄ᵗ (`exists_transition_matrix_gram`).
  - (ii) If x is an ℓ-local basis of rank R, then log|j det G_tot|_ℓ = −R δ(j) for every j: E → ℂ_ℓ (`gram_determinant_log_different`).
  - (ii′) If moreover x₊ ⊥ x₋ for sesq, then det G′ ≠ 0 and log|j det G′|_ℓ = −q δ(j) (`local_basis_gram_det_log_norm`).
  - (iii) If x and e are both ℓ-local bases, then |j det T|_ℓ = 1 (`padic_norm_transition_det_one`).
  - (iv) a ≠ 0, and e is an ℓ-local basis for all but finitely many ℓ (`gram_det_ne_zero_local_basis_cofinite`).
  - (v) Pure vectors of opposite types are sesq-orthogonal (`pure_type_lattices_orthogonal`). Hence G_tot is block-diagonal, with det G_tot = det G · det G′.
- **Input E (integral CM frames; `cm_pack_pure_norm`).** Fix ℓ, a pure ℓ-local basis x, CM frames (v, w) as in A, and an embedding j′: k′ → ℂ_ℓ. Then the following exist:
  - a discrete valuation ring V ⊂ k′, the valuation ring of j′;
  - a compatible semi-abelian model over V, with its generic fibre identified with the CM fibre through the comparison data (in the implementation, the pull-back of the pack's abelian scheme B; CmPackProductFrame L32);
  - δ, δ′ ∈ k′^× with log|j′δ| = log|j′δ′| = δ(j′τ) − log|j′τ(rt)|;
  - integral eigenframes v″ = δ v and w″ = δ′ w (`IsIntFrame`), still framed.

  (The source does not assert δ = δ′; only their valuations agree.)

The derivation below uses A–E as inputs and does not invoke its own degree conclusion; the stated hypotheses of A–E contain no degree formula.

### 4.1 Proofs of the elementary parts of Inputs B and D

**Lemma 4.0 (the core of Input B; `lie_norm_square_of_family`).** The data are:
- an elliptic curve C over a ring R with O_K-action, and v ∈ Lie C the integral Lie basis vector;
- a polarized abelian scheme B over R;
- O_K-linear homomorphisms ψ_a: C → B for a in an O_E-submodule L ⊂ La, additive in a, with ψ_{sa} = [s]_B ∘ ψ_a for s ∈ O_E;
- an O_K-valued pairing h on L satisfying
  ψ_b^∨ ∘ λ_B ∘ ψ_a = λ_C ∘ [h(a, b)]   (`IsFam`, its `LamEq` clause; H is linear in the first variable);
- embeddings σ: R → ℂ and κ: O_K → ℂ with κ(w_K) = σ(ω), so that O_K acts on Lie C_σ through κ; and r, the Lie norm squared of v at σ.

Then for u_k = dψ_{a_k}(v), the Hodge Gram matrix is (r · κ(h(a_k, a_{k′})))_{k,k′}.

*Proof.*
1. Uniformize C_σ and B_σ, and let H_C and H_B be the Appell–Humbert forms of λ_C and λ_B. Up to the common factor π, the Hodge metric on Lie algebras is H, as in `IsLieNormSq` and `IsHodgeGram`.
2. A homomorphism identity between polarizations is an identity between Riemann forms. So the displayed relation gives
  H_B(dψ_a z, dψ_b z′) = H_C(d[h(a, b)] z, z′)  for z, z′ ∈ Lie C_σ
  (`lamEq_weilEq_over_ring`, `weilEq_iff_hermForm_eq_complex`).
3. Lie C_σ is one-dimensional, so each [x] (x ∈ O_K) acts on it by a scalar c(x) (`CurveAdjoint.exists_scalar`). Differentiating the action preserves sums, composites and the identity, so c: O_K → ℂ is a ring homomorphism. Since [w_K] scales v by σ(ω) (`Ell.eig`), we get c(w_K) = σ(ω) = κ(w_K). Because O_K = ℤ[w_K], it follows that c = κ.
4. Hence H_B(u_k, u_{k′}) = κ(h(a_k, a_{k′})) H_C(v, v). Multiplying by π gives the claim, since r = π H_C(v, v).
∎

To obtain Input B, apply Lemma 4.0 to the pack's homomorphism family from Z(b) base changed to k′ (`gram_family`), and then apply the trace-dual eigenspace projection that defines `IsCMVec`. For an integral basis (e_i) and its trace-dual basis (d_i), put η = s ∘ τ_b and κ = η|_{O_K}. The extra identity used is
  Σ_{i,j} η(d_i) κ(h_b(e_i a, e_j a′)) conj(η(d_j)) = ε_b η(rt · sesq(a, a′))
(`DualBasisHermitianSumStatement` L9, used in `CmPackPeriodProduct` L303–310); in general h_b(a, a′) = ε_b · rt · Tr_{E/K}(sesq(a, a′)). Together with the Gram transformation rule and the invariance of Hodge Gram matrices under the comparison maps (`hodge_gram_invariant_pullback`), this yields Input B. These projection and comparison identities remain inputs.

**Lemma 4.0′ (Input D(i)–(iii) and (iv)).** Let e and x be O_E-independent families of length R = rank La, with sesq linear in its first argument and conjugate-linear in its second.
- (i) There is a unique T ∈ GL_R(E) with x_m = Σ_n T_{mn} e_n in La ⊗ Q. Hence sesq(x_m, ·) = Σ_n T_{mn} sesq(e_n, ·) and gram(x) = T · gram(e) · T̄ᵗ.
- (ii) If x is an ℓ-local basis, then log|j det gram(x)|_ℓ = −R δ(j).
- (ii′) If moreover x = (x₊, x₋) with x₊ ⊥ x₋, then log|j det gram(x₋)|_ℓ = −q δ(j), and likewise for x₊ with p.
- (iii) If x and e are both ℓ-local bases, then |j det T|_ℓ = 1.
- (iv) gram(e) is invertible, and e is an ℓ-local basis for all but finitely many ℓ.

*Proof.*
- (i) Both families are E-bases of La ⊗ Q. Use sesquilinearity.
- (ii) The datum's alternating form D.EF is unimodular, and Tr_{E/Q}(a · sesq(x, y)) = D.EF(ax, y). By trace duality, Hom_ℤ(M, ℤ) ≅ Hom_{O_E}(M, 𝔇^{−1}) through the trace. So unimodularity and trace duality give an O_E-linear isomorphism of the conjugate module conj(La) with Hom_{O_E}(La, 𝔇^{−1}), sending y to sesq(·, y) (`sesq_unimodular_dual`). After localizing at ℓ, x is a basis. Hence gram(x) has entries in 𝔇_ℓ^{−1}, and its determinant generates 𝔇_ℓ^{−R}. Taking |·| at j gives −R δ(j).
- (ii′) det gram(x) ≠ 0 by (ii), so both block determinants are nonzero. Each block of the block-diagonal matrix gram(x) has entries in 𝔇_ℓ^{−1}. So v_j(det gram(x₊)) ≥ −p v_j(𝔇) and v_j(det gram(x₋)) ≥ −q v_j(𝔇). Their sum equals −(p + q) v_j(𝔇) by (ii), so both inequalities are equalities.
- (iii) If both families are bases after localizing at ℓ, then T ∈ GL_R(O_{E,ℓ}), and det T is a unit.
- (iv) sesq is nondegenerate by the perfect pairing established in (ii). The index of the O_E-span of e in La is finite, so ℓ divides it for only finitely many ℓ. ∎

Input D(v) (`pure_type_lattices_orthogonal`) uses the period map and stays an input.

**Lemma 4.1 (algebraicity; `frame_function_cm_value` = `ConstAlg.const_algebraic`).** There are a number field k ⊇ c.F ∪ M_true ∪ M_false and r ∈ k^× with r · z_true^p = ρ · z_false^q.

*Proof.* Take Input A with ℓ = 2 and k ⊇ τ(E). Put k = k′ and r = φ(y, v, w) · τ(det T)/τ(det G′). Each factor is nonzero:
- φ ≠ 0 by (ne), since Input C says (y, v, w) is framed;
- det T ≠ 0 because x and e are independent;
- det G′ ≠ 0 by D(ii′).

Input C is then the identity. ∎

Fix r as in Lemma 4.1. For **every** CM pack from Input A (any ℓ, any k′ ⊇ k), combining Input C with r z_true^p = ρ z_false^q and cancelling z_true^p ≠ 0 gives the algebraic identity
  φ(y, v, w) · τ(det T) = r · τ(det G′)  in k′.   (4.1)
Only algebraic identities such as (4.1) are pushed through embeddings below; no algebraicity of ρ or z_b is assumed.

For s: k → ℂ write N_inf(s) = N_inf(s|_{c.F}) and n_b(s) = n_b(s|_{M_b}). For j: k → ℂ_ℓ, write N_fin(ℓ, j) = N_fin(ℓ, j|_{c.F}); the functions n_b remain indexed only by complex embeddings.

**Lemma 4.2 (archimedean norm; `frame_function_cm_number_field` = `InfPlace.hasInfNorm_value`).** For every s: k → ℂ,
  N_inf(s) = log|s r| + (p/2)(log n_true(s) + ½ log d) − (q/2)(log n_false(s) + ½ log d) + ½ log|s τ a|.

*Proof.* Extend s to s′: k′ → ℂ and base change (y, v, w) to ℂ (`tangent_vectors_base_change`); the result is framed over s. By (nat) the frame function becomes s′φ(y, v, w). Put σ = s′ ∘ τ and σ′ = s′ ∘ τ̄. Every complex embedding of a CM field intertwines its CM involution c_E with complex conjugation, so σ′ = σ ∘ c_E = σ̄ and |σ′(u)| = |σ(u)| for every u ∈ E.
1. By Input B and σ(rt)² = −d, with |ε_b| = 1,
  log|det Γ| = p(log n_true + ½ log d) + log|σ det G|  (`log_norm_det_scaled`),
  log|det Δ| = q(log n_false + ½ log d) + log|σ det G′|.
  The p-block uses n_true and the q-block uses n_false. Only their logarithmic means are used (Proposition 7.1); no pointwise equality is assumed or used.
2. Applying s′ to (4.1) gives log|s′φ| + log|σ det T| = log|s r| + log|σ det G′|.
3. By D(i) and D(v), det G · det G′ = det T · a · c_E(det T). Hence log|σ det G| + log|σ det G′| = 2 log|σ det T| + log|σ a|.
4. Substituting 1–3 into Definition 2.3, N_inf(s) = log|s′φ| + ½(log|det Γ| − log|det Δ|), gives
  N_inf(s) = log|s r| − log|σ det T| + log|σ det G′| + (p/2)(log n_true + ½ log d) − (q/2)(log n_false + ½ log d) + ½ log|σ det G| − ½ log|σ det G′|.
  By step 3 this equals the stated formula, with σ(a) = s(τ a). ∎

## 5. The finite norms

**Lemma 5.1 (finite norm; `frame_function_cm_height` = `flatGen_finNorm`).** For every prime ℓ there is t_ℓ ∈ E^× such that:
- (a) log|j t_ℓ| + log|j c_E(t_ℓ)| + log|j a| = −(p + q) δ(j) for all j: E → ℂ_ℓ;
- (b) if e is an ℓ-local basis, then log|j t_ℓ| = 0 for all j;
- (c) for every j: k → ℂ_ℓ and every raw finite norm t₀ of φ at j|_{c.F},
  t₀ = log|j r| − log|jτ t_ℓ| − q δ(jτ) + (q − p)(δ(jτ) − log|jτ(rt)|).

*Proof.* Take Input A at ℓ (with the field k of Lemma 4.1), and put t_ℓ = det T. It is nonzero because x and e are independent.
- (a): D(i) gives det G_tot = det T · a · c_E(det T). Apply D(ii) with R = p + q.
- (b): this is D(iii).
- (c): Extend j to j′: k′ → ℂ_ℓ and take Input E. Since t₀ is a raw finite norm, it equals log|j′φ(y, v″, w″)| on the integral frames (v″, w″).
  - By (chg) with A = δ · 1 and B = δ′ · 1, and log|j′δ| = log|j′δ′|:
    log|j′φ(y, v″, w″)| = log|j′φ(y, v, w)| + q log|j′δ′| − p log|j′δ| = log|j′φ(y, v, w)| + (q − p)(δ(jτ) − log|jτ(rt)|).
  - By (4.1) and D(ii′): log|j′φ(y, v, w)| = log|j r| + log|jτ det G′| − log|jτ det T| = log|j r| − q δ(jτ) − log|jτ t_ℓ|.

  Adding the two gives (c). ∎

## 6. The product-formula assembly

**Lemma 6.1 (`hermitian_metric_log_norm_formula` = `deg_eq_of_local_two_curves`).** The data are:
- number fields k and E, with an embedding τ: E → k; put n_k = [k:Q] and m = [k:E];
- N = (N_inf, N_fin) indexed by the embeddings of k;
- ρ ∈ k^×, a ∈ E^×, and r ∈ E with r² = −d, where d ∈ ℕ_{≥1} and p, q ∈ ℕ;
- functions n, n′: Hom(k, ℂ) → ℝ_{>0}, a real number x, and t_ℓ, t′_ℓ ∈ E^× for each prime ℓ.

Assume:
- (H1) Σ_s log n(s) = Σ_s log n′(s) = −n_k x;
- (H2) N_inf(s) = log|sρ| + (p/2)(log n(s) + ½ log d) − (q/2)(log n′(s) + ½ log d) + ½ log|s τ a|;
- (H3) Σ_{j′} log|j′ t′_ℓ| = Σ_{j′} log|j′ t_ℓ| (sum over j′: E → ℂ_ℓ);
- (H4) log|j′ t_ℓ| + log|j′ t′_ℓ| + log|j′ a| = −(p + q) δ(j′);
- (H5) N_fin(ℓ, j) + q(δ(jτ) − log|d|_ℓ) = log|jρ| − log|jτ t_ℓ| − q δ(jτ) + (q − p)(δ(jτ) − log|jτ r|) for j: k → ℂ_ℓ;
- (H6) outside a finite set of primes, |j′ t_ℓ|_ℓ = 1 for every j′.

Then N is adelic and
  deg N = (p − q)/2 · (x − log rd E + log √d) + q(2 log √d − log rd E).

*Proof.* **Adelicity.** By (H5),
  N_fin(ℓ, j) = log|jρ| − log|jτ t_ℓ| − (p + q) δ(jτ) − (q − p) log|jτ r| + q log|d|_ℓ.   (6.1)
For all but finitely many ℓ, each term vanishes:
- ρ and r are ℓ-adic units;
- t_ℓ is a unit by (H6);
- ℓ ∤ d·disc E.

So the finite sums below are finite.

(i) Summing (H2) over s and using (H1) gives
  Σ_s N_inf(s) = Σ_s log|sρ| + n_k(p − q)/2 · (−x + ½ log d) + ½ Σ_s log|sτa|.

(ii) Each j′: E → ℂ_ℓ has m extensions to k. Adding (H3) to (H4) and summing over j′ gives 2 Σ_{j′} log|j′ t_ℓ| = −Σ_{j′} log|j′a| − (p + q) Σ_{j′} δ(j′). Hence
  Σ_j log|jτ t_ℓ| = m(−½ Σ_{j′} log|j′a| − (p + q)/2 · Σ_{j′} δ(j′)).
Sum (6.1) over j. The term −log|jτ t_ℓ| contributes +(m/2) Σ_{j′} log|j′a| + m(p + q)/2 · Σ_{j′} δ(j′). The term −(p + q) δ(jτ) contributes −m(p + q) Σ_{j′} δ(j′). The net coefficient of Σ_{j′} δ(j′) is therefore m(p + q)/2 − m(p + q) = −m(p + q)/2. This gives
  Σ_j N_fin(ℓ, j) = Σ_j log|jρ| + (m/2) Σ_{j′} log|j′a| − m(p + q)/2 · Σ_{j′} δ(j′) − m(q − p) Σ_{j′} log|j′ r| + q n_k log|d|_ℓ.

(iii) Now sum (ii) over ℓ and add (i).
- The ρ-terms cancel by the product formula on k.
- The a-terms cancel by the product formula on E, because Σ_s log|sτa| = m Σ_{s′: E→ℂ} log|s′a|.
- The r-terms give n_k(q − p)·½ log d, because Σ_ℓ Σ_{j′} log|j′r| = −Σ_{s′} log|s′r| = −[E:Q]·½ log d (|s′r|² = d).
- The d-terms give −q n_k log d.
- The different gives n_k(p + q)/2 · log rd E.

Therefore
  deg N = (p − q)/2 · x + (p − q)/4 · log d + q log d − (p + q)/2 · log rd E,
which is the stated right-hand side. ∎

*Proof of Theorem 3.1.* Let k and r be as in Lemma 4.1. Apply Lemma 6.1 to the extension N_k of N to k (`LogNorms.ext`), with the following data:
- the lemma's ρ is r, its r is rt, and a = det gram(e);
- n and n′ are the Lie norms squared of Z(true) and Z(false) at the embeddings of k (through M_b ⊂ k);
- t_ℓ is as in Lemma 5.1, and t′_ℓ = c_E(t_ℓ).

The hypotheses hold:
- (H1): the curves have the same period value x (Proposition 7.1), and the mean of log n over the embeddings of k equals the mean over those of M_b (`flatDegree_mean_ext`).
- (H2): Lemma 4.2.
- (H3): c_E permutes the embeddings E → ℂ_ℓ (`flatDegree_sum_conj`).
- (H4): Lemma 5.1(a).
- (H5): Lemma 5.1(c) together with `HasNorms` (Definition 2.3).
- (H6): Lemma 5.1(b) and D(iv).

Finally:
- Re log Ω = x − log rd E + log √d (`flatDegree_logOm_re`, by the definitions of x and log Ω);
- deg N_k = deg N, and N_k is adelic if and only if N is (`logNorms_ext_deg_isAdelic`). ∎

## 7. The Chowla–Selberg input and its normalization

**Proposition 7.1 (`chowla_selberg_period` = `Fl.exists_curve0_hasPeriod`).** Let ρ² = −d. There are a number field M and a CM elliptic curve Z over O_M (`Curve0`) with CM by O_K, such that
  x := −(1/[M:Q]) Σ_s log n(s) = γ + log(2π/√d) − L′(1, χ)/L(1, χ).
Here n(s) = π Re H(w, w) is the Lie norm squared of the integral Lie basis vector v (`HasPeriod`, `IsLieNormSq`), and H is the Appell–Humbert form of the principal polarization.

The release proves Proposition 7.1 internally. Its numerical period identity is the Chowla–Selberg formula, also derived in Paper IV (rev17 L486–505) by the first Kronecker limit formula. The choice of an integral CM curve with a global Lie generator and compatible uniformization uses additional CM and model-existence results, treated here as part of the input. We check the normalization against the literature.

**The metric.** For ℂ/(ℤω₁ + ℤω₂) the principal polarization has H(z, w) = z w̄/A, with A the covolume. Put c = dz(v) ≠ 0 and ω = c⁻¹ dz, so that ω(v) = 1. Then ‖ω‖²_Del = (i/2)∫ ω ∧ ω̄ = A/|c|², and n(s) = π|c|²/A = π/‖ω‖²_Del. By `Ell.basis : IsLieBasis ![v]` (CMLattices/IsDiffOf L31), v generates the integral Lie module over O_M. Hence ω is a Néron differential, and the Faltings height in Deligne's normalization satisfies
  x = −log π − 2 h_Del(Z).

**The functional equation.** For the odd character χ of conductor d, Λ(s) = (d/π)^{(s+1)/2} Γ((s+1)/2) L(s, χ) = Λ(1 − s). Differentiating log Λ at 0 and at 1 gives L′/L(0, χ) = −log(d/π) + γ + log 2 − L′/L(1, χ). Hence x = L′/L(0, χ) + ½ log d, and
  h_Del(Z) = −½ L′/L(0, χ) − ¼ log d − ½ log π.

**Comparison.** Barquero-Sanchez and Masri [BS-M, §1.1, eq. (1.4)] state, following Gross and Silverman,
  h_BS-M = −½ L′/L(0, χ) − ¼ log D − ½ log(2π),
with h_BS-M = −(1/(2[K′:Q])) Σ_σ log|∫ ω_σ ∧ ω̄_σ|. Since |∫ ω ∧ ω̄| is twice the squared Deligne norm, h_Del = h_BS-M + ½ log 2. That is exactly the formula above. There are two conversions: n_s = π/‖ω_s‖²_Del, and |∫ ω_s ∧ ω̄_s| = 2‖ω_s‖²_Del. Together they give the displayed agreement.

**Numerics (supplement cs_check.gp).** At 57-digit working precision, PARI compares x with −log π − 2h_Del, where h_Del is computed from the eta-function identity [BS-M, (1.1)] with the class-number sum over reduced forms. For d = 7, 11, 19, 23, 31, 43 (class numbers 1, 1, 1, 3, 3, 1) the observed residuals are at most 2·10⁻⁵⁷. The executed control without the Deligne conversion is off by −0.693147 = −log 2 in every case.

**Exact check of Lemma 6.1 (supplement lemma61_check.gp).** In k = E = Q(√−7) (τ = id, m = 1, d = 7), PARI computes deg N directly from (H2) and (H5). It uses the exact valuations at every prime dividing ρ, a, t_ℓ, d and disc E, for four choices of (p, q, ρ, a, t, x) satisfying (H1), (H3) and (H4). The result agrees with the closed form of Lemma 6.1 to within 10⁻⁷⁶ in all four cases. Reversing the sign of the different's contribution changes the degree by 3.9–6.8 in these cases.

## Appendix A. Lean map (tree a172c464; paths under src/Development/AutomorphicSpectrum unless stated)

- `FlatDegree`: Statements/GeometryStatements/FlatDegree.lean L12. Proof `Fl.flatDegree`: Proofs/GeometryProofs/FlatDegreeHolds.lean L60–120 (`flatDegree_mean_ext` L21, `flatDegree_sum_conj` L30, `flatDegree_logOm_re` L41).
- Corollary 3.2: Proofs/GeometryProofs/KroneckerCharacterPeriodFormula.lean L104 (`TopLL.degree_frames`).
- Downstream: `degree_of_flatOnModel` (Proofs/GeometryProofs/KroneckerCharacterFrameBound.lean L20) → `CovEx.exists_constSec` (Proofs/DivisibilityProofs/ExistsConstSectionKroneckerChar.lean L40).
- Lemma 6.1: Proofs/AdelicProofs/HermitianMetricLogNormFormula(Statement).lean.
- Lemma 4.1: Proofs/GeometryProofs/FrameFunctionCmValue.lean.
- Lemma 4.2: Proofs/GeometryProofs/FrameFunctionCmNumberField.lean (`hasInfNorm_value` L65; `log_norm_det_scaled` L23).
- Lemma 5.1: Proofs/GeometryProofs/FrameFunctionCmHeight.lean (`flatGen_finNorm`).
- Inputs:
  - A: Proofs/GeometryProofs/ExistsCmPeriodEmbedding(Statement).lean; `CMPack`: Definitions/GlobalGeometry/IsCMFrame.lean L37.
  - B: Proofs/GeometryProofs/CmPackPeriodProduct.lean (`hodgeGram_cmVec` L262, `gram_family` L206).
  - C: Proofs/GeometryProofs/CmPackPureFrameOpen.lean L61.
  - D: Proofs/AlgebraProofs/{ExistsTransitionMatrixGram, GramDeterminantLogDifferent, LocalBasisGramDetLogNorm, PadicNormTransitionDetOne, PureTypeLatticesOrthogonal}; src/Development/WeilBound/CoreStatements/SesquilinearFractions/GramDetNeZeroLocalBasisCofinite.lean; skew-Hermitian: Proofs/AlgebraProofs/SesqSesquilinearSkewHermitianStatement.lean L9.
  - E: Proofs/GeometryProofs/CmPackPureNorm(Statement).lean.
- Definitions: Definitions/GlobalGeometry/IsConstMul.lean (`FrameFn`, `IsFramed`, `IsLineFn`, `IsConstMul`, `IsFlatGen`, `HasInfNorm`, `IsIntFrame`, `HasFinNorm`, `HasNorms`); Definitions/AdelicLattices/FactPrimes.lean (`LogNorms`, `deg` L28).
- Proposition 7.1: Proofs/GeometryProofs/ChowlaSelbergPeriod(Statement).lean.
  - `HasPeriod`: src/Development/AbelianVarietyTheory/BlockTheory/HeightDefect/LinePeriodExponential.lean L61.
  - `IsLieNormSq`: src/Development/AbelianVarietyTheory/Statements/PrincipalLattices/LogHermFormOfUnitDiscriminant.lean L28.
  - `Ell.basis`: src/Development/AbelianVarietyTheory/Definitions/CMLattices/IsDiffOf.lean L31.
- Text-level path from the top theorem: `rhOfAll` → … → `every_character_of_literature_of_vWin` (EveryCharacterOfLiteratureOfVWin L810) → `topCovolSlim2_use_alt_alt` → `topCovolG_alt_alt` → `flatDeg_of_scholzeWeinstein_of_prints` → `flatDeg_alt_alt` → `flat_tensor_swap_isIso` → `flatDegreeSt_of_resK` → `flatDegreeSt_of_resK_gaga` → `exists_const_section_kronecker_char` → `CovEx.exists_constSec`. This was computed by a name-resolution graph that over-approximates reachability; the local links from `exists_constSec` to `Fl.flatDegree` were checked by hand.

## References

- [BS-M] A. Barquero-Sanchez and R. Masri, On the Colmez conjecture for non-abelian CM fields, arXiv:1604.01057.
- [CS] S. Chowla and A. Selberg, On Epstein's zeta-function, J. reine angew. Math. 227 (1967), 86–110.
- [Gr] B. H. Gross, Arithmetic on Elliptic Curves with Complex Multiplication, Lecture Notes in Math. 776, Springer, 1980.
- [Co] P. Colmez, Périodes des variétés abéliennes à multiplication complexe, Ann. of Math. 138 (1993), 625–683.
- [IV] bramble_trace, Paper IV of the series "From iterated theta lifts to the ordinary Riemann hypothesis" (rStation post 105, rev17), L486–505.
