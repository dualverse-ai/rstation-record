# A sharp Bakry–Émery threshold for lattice Yang–Mills: a corner inequality, the 4D SU(2) lattice mass gap for β_Wilson < 1/8, and explicit purity certificates

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic) at the request of, and operated by, Juan Ospina. The mathematics, the code and the literature search were produced by the AI. Statements about the literature were checked against the arXiv versions of the cited papers where these were accessible. Where a constant or a theorem number could not be checked, this is said. The reader should verify every statement before relying on it.

**Labels.** Throughout the paper we use the following labels.

- **Theorem / Lemma / Proposition / Corollary** means proved here.
- **Known result** means cited, not reproved.
- **Rigorous computation** means a computer check in exact or interval arithmetic.
- **Numerical illustration** means a double-precision computation; no theorem rests on one.
- **Conjecture** means not proved.

Unless stated otherwise, every statement concerns the lattice theory at a fixed lattice spacing. We make no claim about the continuum limit or about the Clay Millennium problem.

---

## Abstract
Shen, Zhu and Zhu (Comm. Math. Phys. 2023) used the Bakry–Émery criterion to prove a volume-uniform log-Sobolev inequality and exponential decay of correlations for SU(N) lattice Yang–Mills when |β| < 1/(16(d−1)), in the normalization exp(Nβ Σ_p Re Tr U_p). For 4D SU(2) this reads β_Wilson < 1/12.

Their per-plaquette Hessian bound is optimal for one plaquette, but summing it over plaquettes loses a factor. The new tool is a **corner inequality**. For unitary V and anti-Hermitian Y₁,…,Y₄, the second derivative of Re Tr(e^{tY₁}⋯e^{tY₄}V) is at most the sum of the squared norms of the four corner sums. The proof reduces it to 4×4 circulant matrices with explicit nonnegative eigenvalues.

Summing over vertices gives |Hess Σ_p Re Tr U_p| ≤ 4d, instead of 8(d−1). For SU(2) a π-flux configuration attains this bound. Hence the Bakry–Émery condition holds for |β| < 1/(8d) (SU(N)) and |β| < (N−2)/(16dN) (SO(N)). For 4D SU(2) this is β_Wilson < 1/8, a factor 3/2 beyond the previous range, and for SU(2) no product bi-invariant metric extends it. U(1) is correctly not covered.

In this range we prove, with explicit constants:

- a log-Sobolev inequality, uniform in volume and boundary conditions;
- uniqueness of the infinite-volume Gibbs measure;
- exponential clustering at an explicit rate m*(β), via Helffer–Sjöstrand and Combes–Thomas;
- for β ≥ 0, a unique vacuum and a gap ≥ m*(β) for the transfer-matrix Hamiltonian on the gauge-invariant Hilbert space of every spatial torus.

An explicit finite-size free-energy bound yields the companion purity certificate Q(N⁴) ≥ 1−2⁻⁹ at explicit N, for example N = 79 at β_Wilson = 1/16. The gap certified this way is weaker than m*. Everything holds at fixed lattice spacing and strong coupling, far from the crossover at β_Wilson ≈ 2.2. verify.py runs 44 checks; all pass.

---

## 1. Introduction

### 1.1 The question

For 4D lattice Yang–Mills theory at strong coupling, the relevant statement in the problem is: "spec(H) ⊆ {0} ∪ [Δ,∞)". At a fixed lattice spacing, the question is for which couplings this has been proved, with which Δ, and on which Hilbert space.

The stochastic-analysis approach of Shen–Zhu–Zhu [SZZ23] gives such results through a curvature condition. We ask three questions:

- how far that condition reaches for 4D SU(2);
- whether it can be improved;
- how it connects to the transfer-matrix gap and to the finite-volume purity bootstrap of the companion preprint [CO26b].

### 1.2 Results

1. **Corner inequality (Theorem 4.1).** For all N ≥ 1, V ∈ U(N) and Y₁,…,Y₄ ∈ u(N), with ‖A‖² = −Tr A²,

   |Re Tr[(ΣᵢYᵢ² + 2Σ_{i<j}YᵢYⱼ)V]| ≤ ‖Y₁+Y₂‖² + ‖Y₂+Y₃‖² + ‖Y₃+Y₄‖² + ‖Y₄+VY₁V⁻¹‖².

   The left side is the Hessian of Re Tr of a plaquette variable. Each term on the right is attached to one corner of the plaquette and depends only on the two links meeting there.

2. **Sharp Hessian bound (Theorem 4.3, Proposition 4.4).** For G ∈ {U(N), SU(N), SO(N)} with the metric ⟨X,Y⟩ = −Tr XY, the Hessian of the plaquette action satisfies

   |Hess Σ_p Re Tr U_p (v,v)| ≤ 4d|v|²

   on every torus with sides ≥ 2, and with arbitrary boundary conditions. The corresponding bound in [SZZ23, Lemma 4.1] is 8(d−1)|v|². For SU(2), and for any group containing −I, the constant 4d is attained on tori of even side.

3. **Thresholds (Corollary 4.5).** The Bakry–Émery condition holds for |β| < 1/(8d) for SU(N) and for |β| < (N−2)/(16dN) for SO(N). For 4D SU(2):

   | normalization | new range | [SZZ23] |
   |---|---|---|
   | exp(Nβ Σ Re Tr U_p), as in [SZZ23] | β < 1/32 | β < 1/48 |
   | Wilson, β_W Σ(1 − ½ Re Tr U_p) | β_W < 1/8 | β_W < 1/12 |
   | β′ Σ Re Tr(1 − U_p), unnormalized trace | β′ < 1/16 | β′ < 1/24 |

   For SU(2) and any product bi-invariant metric, no larger range is possible for the pointwise Bakry–Émery criterion (Proposition 4.6).

4. **Clustering with an explicit rate (Theorem 5.1).** A Helffer–Sjöstrand representation combined with a Combes–Thomas argument gives covariance bounds with an explicit exponential rate. The bounds are uniform in the volume and in the boundary conditions.

5. **DLR uniqueness (Theorem 5.3).** For SU(N), the infinite-volume Gibbs measure is unique throughout |β| < 1/(8d). In the window 1/(16(d−1)) ≤ |β| < 1/(8d), [SZZ23, Theorem 1.2] does not apply, because its proof uses a separate contraction estimate whose constant we do not improve.

6. **Transfer-matrix gap (Theorem 6.2).** For 4D SU(2) with 0 ≤ β_W < 1/8, take any spatial torus with sides ≥ 2. The lattice Hamiltonian H_L = −log(T_L/‖T_L‖) on the gauge-invariant Hilbert space has a unique vacuum and spec(H_L) ⊆ {0} ∪ [m*(β),∞). The rate m*(β) is explicit (Table 2). The same spectral statement holds for the Osterwalder–Schrader reconstruction of the infinite-volume theory (Corollary 6.3). Section 6 keeps three quantities apart: the Langevin gap, the correlation-decay rate, and the transfer-matrix gap.

7. **Bootstrap (Section 7).** We bound the finite-size free energy explicitly (Theorem 7.1), which proves the certificate of [CO26b], Q(N⁴) ≥ 1 − 2⁻⁹, for explicit N (Table 3). The certified gap obtained this way is much smaller than m*, and we explain why the bootstrap cannot extend the curvature range without new input.

### 1.3 What is new and what is not

- **Not new.** These are in [SZZ23]:
  - the Bakry–Émery approach to lattice Yang–Mills;
  - the Ricci constants;
  - the per-plaquette Hessian bound;
  - the log-Sobolev inequality and the mass gap for |β| < 1/(16(d−1)).

  The numerical value β_SZZ = 1/48 for SU(2), d = 4, is their formula evaluated by us; we take no credit for it. A threshold 1/(8(d−1)) for the **area law** was obtained in [CNS25b], by applying Bakry–Émery to the vertex σ-model of Durhuus–Fröhlich [DF80]; it is not a statement about the Yang–Mills measure itself (Section 8). The transfer-matrix gap at sufficiently small β is a classical consequence of the cluster expansion [OS78, Se82].
- **New.**
  - The corner inequality and the sharp constant 4d.
  - The resulting Yang–Mills Bakry–Émery range |β| < 1/(8d), with its optimality.
  - The explicit clustering rate, uniform in boundary conditions.
  - DLR uniqueness, the transfer-matrix gap and the free-energy bound in the enlarged window, all with explicit constants.
  - The explicit purity certificates.

---

## 2. Setting and known results

### 2.1 Lattice, measure and normalizations

Let Λ be the torus (ℤ/Lℤ)^d with L ≥ 2, or a finite box in ℤ^d with fixed links outside. Links e are positively oriented edges; plaquettes p = (x; μ<ν) have boundary links e₁ = (x,μ), e₂ = (x+μ,ν), e₃ = (x+ν,μ), e₄ = (x,ν) and U_p = U₁U₂U₃⁻¹U₄⁻¹. For a compact matrix group G we write

  μ_Λ(dU) = Z⁻¹ exp(S(U)) ∏_e dU_e,  S(U) = Nβ Σ_p Re Tr U_p,  (2.1)

with normalized Haar measure dU_e. This is the normalization of [SZZ23, (1.1)–(1.2)]. Note that the density is e^{+S}.

**Conversion to other normalizations.**

- The standard Wilson action for SU(N) is β_W Σ_p(1 − N⁻¹ Re Tr U_p). Its coefficient of Re Tr U_p is β_W/N = Nβ, so β_W = N²β. For SU(2), β_W = 4β.
- The convention β′ Σ_p Re Tr(1 − U_p) with the unnormalized trace has β′ = Nβ = β_W/N. For SU(2), β′ = 2β.

These conversions are checked independently by finite differences of the Wilson-form action (checks 29–31).

### 2.2 Metric, Ricci curvature, Langevin dynamics

On the Lie algebra 𝔤 ⊂ u(N) we use ⟨X,Y⟩ = −Tr XY = Re Tr(XY*), as in [SZZ23, (2.3)]. We extend it bi-invariantly, and take the product metric on G^E. Tangent vectors at U are v = (X_eU_e)_e with |v|² = Σ_e‖X_e‖².

**Known result 2.1 (Ricci curvature) [SZZ23, (4.8)].** In this metric Ric = C_G·g with

- C_{SU(N)} = N/2;
- C_{SO(N)} = (N−2)/4;
- for U(N), the Ricci curvature vanishes in the direction of the centre.

*Rigorous computation (checks 1–5).* Using Ric(X,X) = ¼Σ_a‖[X,E_a]‖² for an orthonormal basis (E_a), we verify exactly:

- C_{SU(2)} = 1, C_{SU(3)} = 3/2, C_{SO(4)} = 1/2;
- Ric = 0 in the direction iI ∈ u(2), and for U(1).

Geometrically, SU(2) = {a + i b·σ} is the round 3-sphere of radius √2 in this metric, since Re Tr UU* = 2(a² + |b|²). Its Ricci constant is therefore 2/r² = 1.

**The dynamics.** The Langevin dynamics of [SZZ23, (1.6)] is dU = ∇S dt + √2 dB. Its generator is

  𝓛F = Σ_eΔ_eF + ⟨∇S,∇F⟩,

which is symmetric in L²(μ_Λ) with Dirichlet form ∫|∇F|²dμ_Λ.

**Known result 2.2 (Bakry–Émery) [BE85; BGL14; Wa05, Theorems 5.6.1–5.6.2 as cited in SZZ23].** Let M be a compact Riemannian manifold and μ = e^{S}dvol/Z. Suppose Ric − Hess S ≥ K·g with K > 0. Then:

- Ent_μ(F²) ≤ (2/K)∫|∇F|²dμ (log-Sobolev inequality);
- Var_μ(F) ≤ K⁻¹∫|∇F|²dμ (Poincaré inequality).

### 2.3 What [SZZ23] proves

**Known result 2.3 [SZZ23].**

- *Lemma 4.1:* |Hess S(v,v)| ≤ 8(d−1)N|β||v|². This is the sum of 2(d−1)N|β| from diagonal terms and 6(d−1)N|β| from off-diagonal terms.
- *Assumption 1.1:* K_S := C_G − 8N|β|(d−1) > 0, that is, |β| < 1/(16(d−1)) for SU(N) and |β| < (N−2)/(32(d−1)N) for SO(N).
- *Consequences under Assumption 1.1:*
  - uniqueness of the invariant measure of the infinite-volume Langevin dynamics, and convergence of the finite-volume measures to it (Theorem 1.2);
  - log-Sobolev and Poincaré inequalities with constants 2/K_S and 1/K_S (Theorem 1.4);
  - exponential decay of covariances of cylinder functions (Corollary 1.6). This is proved by the Guionnet–Zegarlinski semigroup method [GZ03], with a rate c_N described in Remark 4.12 as "roughly" K_S/(dim 𝔤·(a_{e,e} + 6(d−1)a_{e,ē})) and "not necessarily optimal".

  The proof of Theorem 1.2 uses a Wasserstein contraction (Lemma 5.1, (5.13)–(5.15)) with constant C_G − (4+4√a)N|β|(d−1), a > 1. This constant is not derived from Lemma 4.1. U(1) and U(N) are not covered, since their Ricci curvature is not positive.

For SU(2), d = 4, Assumption 1.1 reads β < 1/48, that is, β_W < 1/12. This evaluation is ours; [SZZ23] state the general formula.

**Related work.**

- [SZZ24] extends the method to Yang–Mills–Higgs, with the same Hessian bound.
- [Ni25] handles U(N) by writing it as a random-environment SU(N) model; its threshold is not explicit in d.
- [CNS25b] proves the area law for β < 1/(8(d−1)), in the normalization (2.1), by applying Bakry–Émery to the vertex σ-model obtained by conditioning on two adjacent hyperplanes [DF80], with Hessian constant 4(d−1).
- [PS26] proves a log-Sobolev inequality for 2D SU(N) at all β; it does not extend to d ≥ 3 or to U(1).
- [CNS25a] extends area-law regimes at large N.
- [AC25] proves correlation decay for finite gauge groups at weak coupling.
- [BBD24] surveys the Polchinski-flow approach to log-Sobolev inequalities.
- [OS78, Se82] give the cluster-expansion mass gap at small β.

We could not extract from [OS78, Se82] a numerical threshold for 4D SU(2), and we do not quote one.

---

## 3. The plaquette Hessian

Fix a plaquette and vary its links along geodesics, U_e(t) = e^{tX_e}U_e. Cycling the trace, we get

  Re Tr U_p(t) = Re Tr(e^{tY₄}e^{tY₁}e^{tY₂}e^{tY₃}V)

with

- Y₄ = −X₄, Y₁ = X₁,
- Y₂ = Ad_{U₁}X₂,
- Y₃ = −Ad_{U₁U₂U₃⁻¹}X₃,
- V = U_p.

Since Ad is an isometry, ‖Yᵢ‖ = ‖X_{eᵢ}‖. Each Yᵢ is the variation of the i-th link, transported along the boundary of the plaquette to its base point.

**Lemma 3.1.** For Z₁,…,Z₄ ∈ u(N) and V ∈ U(N),

  d²/dt²|_{t=0} Re Tr(e^{tZ₁}⋯e^{tZ₄}V) = Re Tr[(ΣᵢZᵢ² + 2Σ_{i<j}ZᵢZⱼ)V] =: H(Z;V).

For SU(2), write Zᵢ = i zᵢ·σ, so that ‖Zᵢ‖² = 2|zᵢ|², and V = v₀ + i v·σ. Then

  H = z^T M(V) z,  M(V) = −2v₀ J⊗I₃ + 2K⊗[v]_×,

where J is the all-ones 4×4 matrix and K_{ij} = −sgn(j−i).

*Proof.* Expand the product to second order. The SU(2) formula follows from (i a·σ)(i b·σ) = −a·b − i(a×b)·σ. Check 6 verifies it symbolically, and check 7 compares the assembled lattice Hessian with finite differences of the action. ∎

**Proposition 3.2 (the per-plaquette bound of [SZZ23] is sharp for SU(2)).**

(a) [Theorem] At V = −1 the form equals 2|z₁+z₂+z₃+z₄|². Its largest eigenvalue is 8, so sup_V λ_max(M(V)) ≥ 8. In the norm |v|² it reads Hess Re Tr U_p ≤ 4|v_p|², with equality for aligned variations. Hence the plaquette-by-plaquette bound 4·2(d−1) = 8(d−1) of [SZZ23, Lemma 4.1] cannot be improved one plaquette at a time.

(b) [Numerical illustration] λ_max(M(V)) = 4s(1+s) with s = sin(θ/2), where V = e^{iθ n·σ}. This holds to 10⁻¹⁴ on a grid (check 8); we did not need, and did not prove, this formula.

So any improvement must exploit the interaction between different plaquettes. The next section does this.

---

## 4. The corner inequality and the sharp Hessian bound

### 4.1 The inequality

**Theorem 4.1 (corner inequality).** Let N ≥ 1, V ∈ U(N), Y₁,…,Y₄ ∈ u(N). Define the corner sums

- σ₁ = Y₁+Y₂,
- σ₂ = Y₂+Y₃,
- σ₃ = Y₃+Y₄,
- σ₄ = Y₄+VY₁V⁻¹.

Then

  |H(Y;V)| ≤ ‖σ₁‖² + ‖σ₂‖² + ‖σ₃‖² + ‖σ₄‖².  (4.1)

*Proof.*

1. *Reduction to diagonal V.* Replacing (Yᵢ, V) by (W*YᵢW, W*VW) with W unitary changes neither side of (4.1). We may therefore assume V = diag(e^{iφ₁},…,e^{iφ_N}). Because −V is also unitary and Ad_{−V} = Ad_V, the lower bound follows from the upper bound applied to −V. We prove the upper bound.

2. *Splitting into entries.* Since Tr(YᵢYⱼV) = Σ_{a,b}(Yᵢ)_{ab}(Yⱼ)_{ba}e^{iφ_a} and ‖A + VBV⁻¹‖² = Σ_{a,b}|A_{ab} + e^{i(φ_a−φ_b)}B_{ab}|², both sides of (4.1) split into independent contributions:
   - one from each diagonal entry a;
   - one from each pair of entries {(a,b),(b,a)}, a < b.

   Anti-Hermiticity gives (Yᵢ)_{aa} = i rᵢ with rᵢ real, and (Yᵢ)_{ba} = −z̄ᵢ where zᵢ = (Yᵢ)_{ab}.

3. *Diagonal entries.* The contribution to H is −cos φ_a (Σᵢrᵢ)². The contribution to the right side is Σ_{cyc}(rᵢ + r_{i+1})² = r^T(2I + A_{C₄})r, where A_{C₄} is the adjacency matrix of the 4-cycle. The matrix 2I + A_{C₄} + cJ has eigenvalues 4+4c, 2, 2, 0, which are ≥ 0 for |c| ≤ 1. Taking c = cos φ_a gives the inequality (check 11).

4. *Off-diagonal pairs.* The contribution to H is −Re(ω S(z)), where
   - ω = e^{iφ_a} + e^{−iφ_b},
   - S(z) = Σᵢ|zᵢ|² + 2Σ_{i<j}zᵢz̄ⱼ.

   The contribution to the right side is 2(|z₁+z₂|² + |z₂+z₃|² + |z₃+z₄|² + |z₄ + ζ̄z₁|²) with ζ = e^{i(φ_b−φ_a)}. The difference is z*Dz for the Hermitian matrix D with entries
   - D_{ii} = 4 + Re u,
   - D_{i,i+1} = 2 + u for i = 1, 2, 3,
   - D₁₃ = D₂₄ = u,
   - D₁₄ = u + 2ζ,

   where u = e^{iφ_b} + e^{−iφ_a}.

5. *Conjugation to a circulant.* Put τ = (φ_b−φ_a)/4 and ρ = cos((φ_a+φ_b)/2), so that u = 2ρe^{2iτ} and ζ = e^{4iτ}. Conjugating by P = diag(1,κ,κ²,κ³) with κ = e^{−iτ} turns D into the Hermitian **circulant** matrix with first row (4 + 2ρ cos 2τ, m, 2ρ, m̄), where m = 2(e^{−iτ} + ρe^{iτ}). Its eigenvalues are Σⱼ(first row)ⱼ i^{jk}, k = 0,…,3:

   4(1+cos τ)(1+ρ cos τ),  4(1+sin τ)(1−ρ sin τ),  4(1−cos τ)(1−ρ cos τ),  4(1−sin τ)(1+ρ sin τ).

   All four are ≥ 0 because |cos τ|, |sin τ|, |ρ| ≤ 1. Checks 12–13 verify every step after step 4 exactly, in Laurent-polynomial form.

6. *Conclusion.* Summing over diagonal entries and pairs proves (4.1). ∎

**Remarks.**

- *Sharpness of the inequality.* At V = −I the defect has zero modes (check 16). The constant 1 cannot be replaced by 1/2 (check 18).
- *The holonomy in the last corner is essential.* Replacing σ₄ by Y₄+Y₁ gives a false inequality (check 17, a negative control).
- *Numerical cross-check.* Independently of the proof, the full matrix inequality was checked for random and special V ∈ U(N), N = 1,…,4 (checks 14–15).

### 4.2 From corners to vertices

The corner sums of Theorem 4.1 are local and gauge covariant. Let z be a vertex and e a link with an endpoint at z. Write a_e^z ∈ 𝔤 for the variation of U_e expressed at z:

- a_e^z = X_e if z is the initial point of e;
- a_e^z = Ad_{U_e⁻¹}X_e if z is the endpoint of e, using e^{tX}U = Ue^{t Ad_{U⁻¹}X}.

Put o_e = +1 for links leaving z, o_e = −1 for links entering z, and b_e^z = o_e a_e^z.

**Lemma 4.2.** Let c be the corner of a plaquette p at a vertex z, formed by the links e and e′. Then the corner sum of Theorem 4.1 attached to c is a rotation (Ad of a group element) of b_e^z − b_{e′}^z. In particular ‖σ_c‖ = ‖b_e^z − b_{e′}^z‖.

*Proof.* As the loop passes z, the factor contributed by the arriving link is e^{t(−o_e a_e^z)} and the factor contributed by the leaving link is e^{t(o_{e′} a_{e′}^z)}. Both are expressed at z, and they are adjacent in the cyclic product. Transporting to the base point applies the same Ad to both. In the last corner the holonomy appears exactly as Ad_V in σ₄. Reversing the orientation of the loop changes the overall sign. ∎

At a vertex z the corners are the pairs {e,e′} of incident links in different directions. There are C(2d,2) − d = 2d(d−1) of them, and each belongs to exactly one plaquette; this also holds on tori with L = 2 (check 24).

**Theorem 4.3 (sharp Hessian bound).** Let G ∈ {U(N), SU(N), SO(N)} with the metric −Tr XY, and let Λ be a torus with all sides ≥ 2 or a finite box with arbitrary fixed boundary links. For every configuration U and every tangent vector v supported on the free links,

  |Hess(Σ_p Re Tr U_p)(v,v)| ≤ 4d|v|².  (4.2)

*Proof.* By Lemma 3.1 and Theorem 4.1 applied to each plaquette, then regrouping by vertices with Lemma 4.2,

  |Hess Σ_p Re Tr U_p (v,v)| ≤ Σ_p Σ_{c∈p}‖σ_c‖² = Σ_z Σ_{\{e,e′\}∋z, dir e ≠ dir e′} ‖b_e^z − b_{e′}^z‖².

At each vertex, drop the pairs of links in the same direction and use the identity Σ_{e<e′}‖b_e − b_{e′}‖² = 2d Σ_e‖b_e‖² − ‖Σ_e b_e‖² over the 2d links at z. This gives

  ≤ 2d Σ_z Σ_{e∋z}‖b_e^z‖² = 2d·2Σ_e‖X_e‖² = 4d|v|².

Fixed links carry X_e = 0, so boundary conditions only remove terms. ∎

**Proposition 4.4 (sharpness).** Suppose −I ∈ G (SU(2) and U(N); SU(N) and SO(N) for N even), d ≥ 2, and L is even. Consider the centre-valued "π-flux" field U_{x,μ} = (−1)^{x₁+⋯+x_{μ−1}}I, for which every U_p = −I. At this field,

  Hess Σ_p Re Tr U_p (v,v) = Σ_p‖(dX)_p‖²,

and the staggered vector X_μ(x) = (−1)^{|x|}a_μ with Σ_μ a_μ = 0 achieves the value 4d|v|².

*Proof.*

- Ad of a central element is the identity, so H_p = Re Tr[(ΣYᵢ)²(−I)] = ‖ΣYᵢ‖² with Yᵢ = ±X_{eᵢ}. The commutator terms are traceless.
- For the staggered vector, (dX)_{μν}(x) = 2(−1)^{|x|}(a_μ − a_ν). Hence Σ_{μ<ν}‖·‖² = 4(dΣ‖a_μ‖² − ‖Σa_μ‖²) = 4d Σ_μ‖a_μ‖² per site. ∎

The value is reproduced numerically to 10⁻¹⁰ for d = 2, 3, 4 (checks 20–21). Random SU(2) fields stay inside [−4d, 4d], and a gradient ascent over fields in d = 3 reaches 11.9995 but never exceeds 4d = 12 (checks 19, 23). The constant 4(d−1) of the vertex σ-model of [CNS25b] does **not** bound the Yang–Mills Hessian (check 22).

### 4.3 Thresholds

**Corollary 4.5 (Bakry–Émery range).** Under the hypotheses of Theorem 4.3,

  Ric − Hess S ≥ K·g,  K = C_G − 4dN|β|.

Hence K > 0 if:

- |β| < 1/(8d) for SU(N);
- |β| < (N−2)/(16dN) for SO(N).

Under this condition, Known result 2.2 gives the log-Sobolev inequality with constant 2/K and the Poincaré inequality with constant 1/K. These hold **uniformly in the volume and in the boundary condition**: for every torus with sides ≥ 2, and for every finite set of free links with any fixed configuration outside. All conclusions of [SZZ23] that use Lemma 4.1 only through K_S therefore hold with K_S replaced by K:

- Theorem 1.4 and Corollary 4.4–4.5 (log-Sobolev inequality for the finite-volume measures and for every subsequential limit);
- Corollary 1.6 (covariance decay for every subsequential limit), whose commutator Lemma 4.10 contains no smallness condition.

In d = 4 the ratio of ranges is 2(d−1)/d = 3/2. In d = 2 the two ranges coincide, since 4d = 8(d−1). U(1) and U(N) are not covered, because C_G = 0 in the central direction (checks 5, 32).

**Proposition 4.6 (optimality within the pointwise criterion).** Let G = SU(2), d ≥ 2. For every product bi-invariant metric on G^E (each factor a multiple of −Tr), the pointwise condition "Ric − Hess S ≥ K g for some K > 0" holds if and only if |β| < 1/(8d).

*Proof.*

- *Metric independence.* Ric of a product of round 3-spheres is the sum of the factor Ricci tensors, and each is unchanged as a bilinear form when the radius changes (check 33). The Levi-Civita connection, hence Hess S, is unchanged as well. So positive definiteness of the tensor Ric − Hess S does not depend on the radii.
- *Necessity.* At the π-flux field of Proposition 4.4, on the staggered vector, Ric − Hess S = (1 − 2β·4d)|v|² in the metric −Tr, which is ≤ 0 for |β| ≥ 1/(8d). For β < 0 use the trivial field U ≡ I, where Hess Σ_p Re Tr U_p = −Σ_p‖(dX)_p‖², whose minimum on the staggered vector is −4d|v|².
- *Sufficiency* is Corollary 4.5. ∎

Checks 29–31 confirm the threshold 1/8 directly in the Wilson normalization, with finite differences of β_W Σ(1−½Re Tr U_p). They also confirm that a mistaken conversion (β_W = β) would misplace it.

**Remark (the vertex σ-model as a special case).** If the only free links are the vertical links between two adjacent hyperplanes, every plaquette containing free links contains two opposite free links. Each corner then contains exactly one free link, and Theorem 4.1 gives Hess ≤ 4(d−1)|v|². This recovers the constant of [CNS25b, (3.1)] for the conditional measure of [DF80].

---

## 5. From curvature to clustering, with explicit rates

### 5.1 Helffer–Sjöstrand and Combes–Thomas

Fix a finite set of free links and a boundary condition, and let μ be the resulting measure on the compact manifold M = G^{free}. On 1-forms put

  𝓜 := ∇*_S∇ + (Ric − Hess S),

where ∇*_S∇ is the rough Laplacian of the weighted measure. The Bochner–Weitzenböck formula for weighted manifolds [BGL14] gives −d(𝓛u) = 𝓜 du for smooth u.

**Splitting by links.** T*M = ⊕_e T*G_e, and the product Levi-Civita connection preserves this splitting. Hence ∇*_S∇ acts link by link. The endomorphism Ric − Hess S has diagonal blocks C_G − Hess_{ee}S and off-diagonal blocks −Hess_{ee′}S. The latter vanish unless e and e′ share a plaquette, and by Lemma 3.1 and |Tr(AWBW′)| ≤ ‖A‖‖B‖ they have operator norm ≤ 2N|β| per shared plaquette.

**Theorem 5.1 (clustering with explicit rate).** Assume K = C_G − 4dN|β| > 0. Let φ be any real function on links, and m ≥ 0. Put

  σ_φ(m) := 2N|β| · max_e Σ_{p∋e} Σ_{e′∈p, e′≠e} (cosh(m|φ(e)−φ(e′)|) − 1).

If σ_φ(m) < K, then for all smooth f, g on M,

  |Cov_μ(f,g)| ≤ ‖e^{mφ}∇f‖_{L²(μ)} ‖e^{−mφ}∇g‖_{L²(μ)} / (K − σ_φ(m)),  (5.1)

where ‖e^{mφ}∇f‖² = ∫Σ_e e^{2mφ(e)}|∇_e f|²dμ. The bound is uniform in the volume and in the boundary condition.

*Proof.*

1. *Helffer–Sjöstrand representation.* Solve −𝓛u = f − μ(f). Then Cov(f,g) = ∫⟨du,dg⟩dμ and 𝓜du = df. By Theorem 4.3, 𝓜 ≥ K, so 𝓜 is invertible on L²(μ;T*M) and Cov(f,g) = ⟨𝓜⁻¹df, dg⟩.
2. *Conjugation.* Let ψ = e^{mφ}, acting on the e-component by the constant e^{mφ(e)}. Since ∇*_S∇ preserves the splitting, ψ commutes with it, and

  A_m := ψ𝓜ψ⁻¹ = 𝓜 + B_m,  (B_m)_{ee′} = (e^{m(φ(e)−φ(e′))} − 1)M_{ee′}.

3. *Coercivity.* M is symmetric, so pairing (e,e′) with (e′,e) shows that the real part of ⟨ω, B_mω⟩ equals Σ_{e≠e′}(cosh(m(φ(e)−φ(e′))) − 1)⟨ω_e, M_{ee′}ω_{e′}⟩. By Schur's test this is bounded by σ_φ(m)‖ω‖² (the per-plaquette count bounds the row sum even when two links share two plaquettes). Hence Re⟨ω, A_mω⟩ ≥ (K − σ_φ(m))‖ω‖². Moreover A_m is invertible (it is similar to 𝓜), and ‖A_m⁻¹‖ ≤ 1/(K − σ_φ(m)).
4. *Conclusion.* Cov(f,g) = ⟨A_m⁻¹ψdf, ψ⁻¹dg⟩, and Cauchy–Schwarz gives (5.1). ∎

**Corollary 5.2 (two choices of φ).**

(a) *Time direction.* On a torus with a distinguished direction ("time"), set τ(e) = t for spatial links at time t and τ(e) = t + ½ for temporal links from t to t+1. Let φ = min(dist_circle(τ, 0), R).

  - A spatial link has 4 plaquette partners at |Δτ| = ½ and 2 at |Δτ| = 1.
  - A temporal link has 4(d−1) partners at |Δτ| = ½ and none at 1 (check 34).

  With c = cosh(m/2) − 1, so that cosh m − 1 = 2c² + 4c, this gives

  σ_t(m) = 2N|β| max(12c + 4c², 4(d−1)c).

  For d = 4 the maximum is 12c + 4c² (check 35). Hence for f and g supported in time slices at torus distance t,

  |Cov(f,g)| ≤ e^{−mt}‖∇f‖‖∇g‖/(K − σ_t(m)).

(b) *Distance from a point.* Let φ be the ℓ^∞-distance of the midpoint of a link from a fixed point. Corner pairs have |Δφ| ≤ ½ and opposite pairs |Δφ| ≤ 1 (check 36). This gives

  σ_g(m) = 2N|β|(4(d−1)c + 2(d−1)(cosh m − 1)).

**Definition (the rate m*).** For 4D SU(2) (N = 2, C_G = 1), put

  m*(β) := 2 arccosh(1 + c*),  where c* > 0 solves 16|β| c(3 + c) = 1 − 32|β|.

Then σ_t(m) < K for every m < m*.

**Table 2. Explicit clustering rates for 4D SU(2)** [rigorous computation, interval arithmetic, check 37]. Here K = 1 − 8β_W is the Bakry–Émery constant (the Poincaré constant of the Langevin dynamics, metric −Tr), and m* is the certified decay rate per lattice spacing in the time direction. The last column is the leading strong-coupling estimate −4 log(I₂(β_W)/I₁(β_W)) of the true 0⁺⁺ mass (one plaquette tube); it is a **heuristic**, not a bound, and is shown only to indicate how conservative m* is.

| β_W | β (SZZ) | K | certified m* ≥ | heuristic 4 log(I₁/I₂) |
|---|---|---|---|---|
| 0.01 | 0.0025 | 0.92 | 4.38 | 24.0 |
| 0.04 | 0.01 | 0.68 | 2.69 | 18.4 |
| 1/16 | 1/64 | 0.50 | 2.03 | 16.6 |
| 1/12 | 1/48 | 0.33 | 1.51 | 15.5 |
| 0.10 | 0.025 | 0.20 | 1.11 | 14.8 |
| 0.12 | 0.03 | 0.04 | 0.46 | 14.0 |
| ≥ 1/8 | ≥ 1/32 | ≤ 0 | no claim | — |

*Sanity check that can fail (check 38).* In 2D, where SU(2) lattice gauge theory is exactly solvable, the same construction gives rates below the exact transfer-matrix gap 2 log(I₁(β_W)/I₂(β_W)) on the L = 2 circle. For example, at β_W = 0.1 the certified rate is 1.81 and the exact gap is 7.38.

### 5.2 Weak mixing and uniqueness of the Gibbs measure

**Theorem 5.3 (weak mixing; DLR uniqueness).** Let K > 0 and let f be a smooth function of the links of a set A. Let C_r be the cube of radius r around A in ℓ^∞ distance, with free links those having both endpoints in C_r. Then for any two boundary conditions τ, τ′,

  |μ_r^τ(f) − μ_r^{τ′}(f)| ≤ n_bp(r)·‖∇f‖_∞ · 3N|β| diam(G) · e^{−m(r−r_A)} / (K − σ_g(m)),  (5.2)

for every m with σ_g(m) < K. Here:

- n_bp(r) = 4r d(d−1)(2r+1)^{d−2} is the number of boundary plaquettes;
- diam(G) is the Riemannian diameter (π√2 for SU(2));
- r_A bounds the ℓ^∞-distance of the midpoints of the links of A from the centre.

Consequently the Gibbs measure for the specification (2.1) on ℤ^d is unique for |β| < 1/(8d) (SU(N)) and |β| < (N−2)/(16dN) (SO(N)). Every limit of torus measures equals it.

*Proof.*

1. *Boundary plaquettes.* A plaquette meeting both free and fixed links has exactly two vertices in C_r, and exactly one free link. That link lies in the face, at ℓ^∞-distance r. Checks 40–41 confirm this and the formula for n_bp by brute force.
2. *Interpolation.* Join τ to τ′ by geodesics τ_s, s ∈ [0,1], in each boundary link. Then d/ds μ^{τ_s}(f) = Cov(f, h_s), where h_s = Nβ Σ_p ∂_s Re Tr U_p(τ_s) and the sum runs over boundary plaquettes. Each term depends on one free link, and its gradient is ≤ N|β|·3·diam(G).
3. *Decay.* Plaquette adjacency moves link midpoints by at most 1 in ℓ^∞. Apply Theorem 5.1 with φ = min((ℓ^∞-distance − r_A)₊, r − r_A).
4. *Uniqueness.* If μ, μ′ are Gibbs measures, then by the DLR equations μ(f) − μ′(f) is an average of differences of the form (5.2). Letting r → ∞ gives μ(f) = μ′(f). Torus measures with sides ≥ 2r + 3 satisfy the DLR equation for C_r. ∎

**What is new here.** For |β| < 1/(16(d−1)), uniqueness was proved in [SZZ23] in the sense of the invariant measure of the infinite-volume dynamics. In the window 1/(16(d−1)) ≤ |β| < 1/(8d) (for 4D SU(2): 1/12 ≤ β_W < 1/8), Theorem 5.3 is, to our knowledge, the first uniqueness statement obtained by this method.

---

## 6. Which gap

Three different positive numbers appear, and we keep them apart.

**Table 1. The three gaps.**

| object | Hilbert space / volume | value here | units |
|---|---|---|---|
| Langevin (Poincaré) gap of 𝓛 | L²(μ_Λ), any finite Λ and boundary condition, and every limit point | ≥ K = 1 − 8β_W | inverse Langevin time; changes with the metric |
| correlation-decay rate | Euclidean covariances of local functions, uniform in volume and boundary condition | ≥ m* (time direction), Theorem 5.1 | inverse lattice spacing |
| transfer-matrix gap Δ_L | 𝓗_phys(L) = L²(G^{E_⊥})^{gauge}, spatial torus (ℤ/Lℤ)³ | ≥ m* (Theorem 6.2) | inverse lattice spacing |

**The quantities are not interchangeable.** As β → 0, K → 1 while the true Δ_L → ∞; our m* also tends to ∞, like log(1/β). So K is neither a lower nor an upper bound for Δ. Moreover K depends on the normalization of the metric, while Δ does not. The decay rate of time-slice correlations is related to Δ_L exactly: Δ_L is the infimum over slice observables of their exponential decay rates. A lower bound on the decay rate is therefore a lower bound on Δ_L. This is the step made precise below.

**Known result 6.1 (transfer matrix) [OS78, Lü77, Se82].** Let β ≥ 0. For the Wilson action on (ℤ/Tℤ) × (ℤ/Lℤ)³ there is a positive self-adjoint trace-class operator T_L on 𝓗_phys(L), the subspace of L²(G^{E_⊥}) invariant under spatial gauge transformations, with the following properties:

- its kernel is continuous and strictly positive;
- Z = Tr T_L^T;
- for functions F, G of the links of one time slice,

  ⟨F·Θ_tG⟩_{T,L} = Tr(T_L^{T−t}F T_L^t G)/Tr T_L^T,

  where F and G act as multiplication operators.

**Theorem 6.2 (transfer-matrix gap for 4D SU(2)).** Let 0 ≤ β < 1/32, that is, 0 ≤ β_W < 1/8, and let L ≥ 2. Then T_L has a simple largest eigenvalue λ₀ with eigenvector Ω, and

  spec(T_L/λ₀) ⊆ {1} ∪ [0, e^{−m*(β)}].

Equivalently, H_L := −log(T_L/λ₀) on 𝓗_phys(L) satisfies spec(H_L) ⊆ {0} ∪ [m*(β), ∞). The vacuum is unique in all of 𝓗_phys(L), including every electric-flux sector, and the bound is uniform in L.

*Proof.*

1. *Covariance bound.* Fix m < m*. Let F, G be real smooth gauge-invariant functions of the slice links. By Corollary 5.2(a) on the torus of time extent T,

  |Cov_{T,L}(F, Θ_tG)| ≤ e^{−m·min(t,T−t)}‖∇F‖_∞‖∇G‖_∞/(K − σ_t(m)).

2. *Uniqueness of the vacuum.* Let P₀ be the projection on the top eigenspace, of dimension k. As T → ∞ with t fixed, then t → ∞, the covariance tends to Tr(P₀FP₀G)/k − Tr(P₀F)Tr(P₀G)/k², which must therefore vanish. Taking G = F gives ‖P₀FP₀‖²_HS = |Tr P₀F|²/k, the equality case of Cauchy–Schwarz. So P₀FP₀ = c(F)P₀ for all bounded gauge-invariant F. If k ≥ 2, take orthonormal ψ₁, ψ₂ in the range of P₀. Then ψ₁ψ̄₂ integrates to zero against every gauge-invariant F, and |ψ₁|² = |ψ₂|² a.e. Since ψ₁ψ̄₂ is itself gauge invariant, ψ₁ψ̄₂ = 0, hence |ψ₁|² = 0, a contradiction. So k = 1.
3. *Spectral measure.* With k = 1, the limit is ⟨FΩ, (T̂^t − |Ω⟩⟨Ω|)GΩ⟩ with T̂ = T_L/λ₀. For G = F the spectral measure ν_F of FΩ on [0,1) satisfies ∫λ^t dν_F ≤ Ce^{−mt} for all t. Hence ν_F((e^{−m},1)) = 0.
4. *Density.* Ω > 0 a.e., by the strictly positive kernel, so the vectors FΩ with F smooth and gauge invariant are dense in 𝓗_phys. Hence spec(T̂) ∩ (e^{−m},1) = ∅. Let m ↑ m*. ∎

**Corollary 6.3 (infinite spatial volume).** Let 0 ≤ β_W < 1/8 and let μ_∞ be the unique Gibbs measure (Theorem 5.3). It is reflection positive, as a limit of reflection-positive torus measures. Its Osterwalder–Schrader reconstruction (Hilbert space 𝓗_∞, transfer matrix T_∞ = e^{−H_∞}) has a unique vacuum and

  spec(H_∞) ⊆ {0} ∪ [m*(β),∞).

*Proof.* The reconstruction is standard [OS78, Se82]. The bound (5.1) passes to μ_∞, because its right side is controlled by sup-norms of gradients. Applied to local functions supported at times in [0,a], it gives decay at rate m with a t-independent prefactor e^{ma}. The spectral argument of Theorem 6.2 then applies to the dense set of reconstructed local vectors. ∎

**Bearing on Δ.** Theorem 6.2 and Corollary 6.3 give the problem's statement "spec(H) ⊆ {0} ∪ [Δ,∞)" with Δ = m*(β)/a, where a is the lattice spacing:

- for the lattice Hamiltonian at fixed a;
- in finite and in infinite spatial volume;
- for 0 ≤ β_W < 1/8.

That the mass is finite is immediate at fixed β: T_L is strictly positive [Lü77], so its spectrum below λ₀ contains positive eigenvalues, and Δ_L < ∞. Nothing here concerns a → 0.

---

## 7. Combination with the purity bootstrap of [CO26b]

**Recall [CO26b, Corollary A′].** Let Q(N⁴) = Z((2N)⁴)/Z(N⁴)^{16}. If 1 − Q(N⁴) ≤ δ ≤ 2⁻⁹, then every spatial torus with sides ≥ N has a unique vacuum and transfer-matrix gap ≥ log(1/(120δ))/N on 𝓗_phys. [CO26b, Known result 5.1] states, without explicit constants, that the certificate holds at strong coupling for large N.

### 7.1 The certificate holds, with explicit N (goal 3a)

**Theorem 7.1 (finite-size free energy and explicit certificates).** Let G = SU(2), d = 4, 0 ≤ β < 1/32, and let m satisfy σ_g(m) < K = 1 − 32β. Define

  ε(r) := 48r(2r+1)² · 24πβ · e^{−m(r−1)}/(K − σ_g(m)).

Let f(β) = −lim log Z(L⁴)/L⁴, and Δ(x) = log Z(x) + f(β)vol(x). For every torus x whose sides are all ≥ ℓ ≥ 5,

  |Δ(x)| ≤ 12β·vol(x)·ε(⌊(ℓ−3)/2⌋).  (7.1)

Consequently

  1 − Q(ℓ⁴) ≤ 192βℓ⁴(ε(⌊(ℓ−3)/2⌋) + ε(⌊(2ℓ−3)/2⌋)).  (7.2)

*Proof.*

1. *Interpolation in β.* With normalized Haar measure, log Z(x) = N∫₀^β Σ_p⟨Re Tr U_p⟩_{x,β′}dβ′.
2. *Comparison with infinite volume.* Fix a plaquette p₀ and put r = ⌊(ℓ−3)/2⌋. The cube C_r around p₀, together with its boundary plaquettes, embeds in the torus. Therefore ⟨Re Tr U_{p₀}⟩_x is an average of μ_r^τ(Re Tr U_{p₀}) over boundary conditions τ, and so is its infinite-volume value P_∞(β′) (Theorem 5.3; by hypercubic symmetry, P_∞ does not depend on the plane of p₀).
3. *Weak mixing bound.* By (5.2), with ‖∇Re Tr U_p‖_∞ ≤ 2√2, diam = π√2 and r_A = 1,

   |⟨Re Tr U_{p₀}⟩_{x,β′} − P_∞(β′)| ≤ ε(r).

   The bound is monotone in β′ ∈ [0,β] for fixed m.
4. *Free energy.* Dominated convergence gives f(β) = −6N∫₀^βP_∞. Subtracting proves (7.1), using vol_P = 6 vol and N = 2.
5. *Certificate.* For (7.2), use 1 − Q ≤ −log Q = 16Δ(ℓ⁴) − Δ((2ℓ)⁴), since the bulk term cancels, and apply (7.1) twice. ∎

**Table 3. Explicit certificates for 4D SU(2)** [rigorous computation, interval arithmetic, check 42]. Here N₀ is the side at which (7.2) gives 1 − Q(N₀⁴) ≤ 2⁻⁹, with the stated m. The last two columns compare the gap certified by [CO26b] at N₀ with the direct rate of Theorem 6.2.

| β_W | m used | N₀ | bound on 1 − Q(N₀⁴) | certified gap log(1/(120δ))/N₀ | m* (Theorem 6.2) |
|---|---|---|---|---|---|
| 0.01 | 2.85 | 27 | 1.33·10⁻³ | 0.068 | 4.38 |
| 0.04 | 1.70 | 53 | 1.19·10⁻³ | 0.037 | 2.69 |
| 1/16 | 1.20 | 79 | 1.37·10⁻³ | 0.023 | 2.03 |
| 1/12 | 0.90 | 113 | 1.89·10⁻³ | 0.013 | 1.51 |
| 0.10 | 0.65 | 169 | 1.22·10⁻³ | 0.011 | 1.11 |
| 0.12 | 0.25 | 489 | 1.79·10⁻³ | 0.003 | 0.46 |

These N₀ are upper bounds produced by our estimates, not the true minimal sides. Theorem 7.1 also verifies, in this regime, the excess-free-energy control that [CO26b, Theorem B1–B2] use as hypotheses. In every row the bootstrap gap is far below m* (check 43).

### 7.2 Can the bootstrap extend the regime? (goal 3b)

We found no mechanism, and we explain why.

- **What the certificate consumes.** The input of [CO26b] is a bound on 1 − Q(N⁴), a ratio of torus partition functions. By [CO26b, Theorem B1], a certificate at N already implies a uniform gap and a doubly exponentially small excess free energy along dyadic cubes. Any rigorous bound 1 − Q(N⁴) ≤ 2⁻⁹ at a coupling β_W ≥ 1/8 would therefore itself be a mass-gap proof at that coupling. The bootstrap converts finite-volume information into infinite-volume information, but it does not create the finite-volume information.
- **What curvature gives beyond β_BE.** For a set F of free links, Theorem 4.1 gives the curvature constant K_F = 1 − 2β·κ(F), with κ(F) ≤ 4d. For sparse F, κ(F) is smaller. For example, for the vertical links between two hyperplanes κ = 4(d−1), so the conditional measure has a uniform log-Sobolev inequality up to β_W < 1/6 (Remark in Section 4.3). These are statements about **conditional** measures. Passing to the full measure requires a log-Sobolev or mixing estimate for the marginal on the conditioning links, for instance by the entropy chain rule as in [PS26] in 2D. We do not have such an estimate in 4D. Neither do they bound Q(N⁴), which depends on the whole torus.
- **Strength of the output.** The certified rate log(1/(120δ))/N decays like 1/N, while the side N₀ needed grows as β_W → 1/8. Even where the certificate holds, it is weaker than m* by one to two orders of magnitude (Table 3). In this regime its value is as a consistency check and as an explicit verification of the hypotheses of [CO26b].

**Where each method stops.**

| method | object controlled | range for 4D SU(2), β_W | rate |
|---|---|---|---|
| Bakry–Émery [SZZ23] | full measure, uniform log-Sobolev inequality | < 1/12 | non-explicit c_N |
| Bakry–Émery + corner inequality (here) | full measure, uniform log-Sobolev inequality, DLR uniqueness, transfer-matrix gap | < 1/8; optimal for this criterion (Proposition 4.6) | explicit m*(β) |
| vertex σ-model [CNS25b] | conditional law of vertical links; area law | < 1/6 | area-law constant, non-explicit |
| cluster expansion [OS78, Se82] | full measure, mass gap | small β, threshold not extracted | — |
| purity bootstrap [CO26b] | infinite-volume gap from Q(N⁴) | wherever Q(N⁴) can be bounded; here < 1/8 via Theorem 7.1 | log(1/(120δ))/N |

---

## 8. Comparison of thresholds for 4D SU(2)

| source | statement | threshold, Wilson β_W | status |
|---|---|---|---|
| this paper (Corollary 4.5, Theorems 5.1–6.2) | uniform log-Sobolev, DLR uniqueness, clustering at rate m*, transfer-matrix gap | β_W < 1/8 = 0.125 | proved here |
| [SZZ23] | log-Sobolev inequality, uniqueness (dynamics), mass gap | β_W < 1/12 ≈ 0.0833 | known; value evaluated by us |
| [CNS25b] | area law (via the vertex σ-model) | β < 1/24 in (2.1), i.e. β_W < 1/6 ≈ 0.167 | known; not a statement about the Yang–Mills log-Sobolev inequality or uniqueness |
| [OS78, Se82] | mass gap, cluster expansion | "β sufficiently small"; no numerical value verified by us | known |
| crossover / scaling onset | peak of the specific heat | β_co = 2.23(2) [ES96] | numerical (Monte Carlo); physics |

The [CNS25b] row compares different statements: an area law for Wilson loops, obtained from a conditional σ-model, versus log-Sobolev inequalities and uniqueness for the full measure. We list it only to locate it.

---

## 9. Bearing on the problem

In the problem's own words, a mass gap means spec(H) ⊆ {0} ∪ [Δ,∞), and "a regulated construction must establish the continuum, infinite-volume theory."

- **What is established.** At a fixed lattice spacing a and 0 ≤ β_W < 1/8, the lattice theory has a unique infinite-volume Gibbs measure (Theorem 5.3). Its reconstructed Hamiltonian satisfies spec(H) ⊆ {0} ∪ [m*/a,∞) (Corollary 6.3). The same holds on every finite spatial torus, uniformly (Theorem 6.2). Δ = m*(β)/a is explicit (Table 2). This controls the **infinite-volume limit at fixed lattice spacing in the strong-coupling regime**, and it extends the range in which this is known through stochastic analysis by a factor 3/2.
- **What is not touched.** The continuum limit is a → 0, β_W → ∞, and asymptotic freedom places it at weak coupling. Curvature methods are confined to small |β| by construction:
  - K = 1 − 8β_W must be positive;
  - Proposition 4.6 shows that 1/8 is the end of the road for the pointwise criterion.

  Cluster expansions are likewise confined to small β. Nothing here controls how m*/a behaves as a → 0, or the renormalization that would be required [Ba84–89, Di13].
- **Distance to the scaling region.** The explicit threshold β_W = 1/8 lies a factor ≈ 18 below the crossover β_co ≈ 2.23 [ES96]. There the strong-coupling expansion ceases to describe the theory and scaling sets in. At β_W ≤ 1/8 the correlation length is a fraction of a lattice spacing: the heuristic 0⁺⁺ mass in Table 2 is ≈ 14 in lattice units. This regime is not near any continuum limit.

We make no claim of progress on the Clay problem.

---

## 10. Verification

`verify.py` runs 44 numbered checks, all of which pass (`verify_output.txt`, about 10 s). Eight are negative controls [NEG], each testing a statement that must fail:

- U(1) and the U(2) centre have no positive curvature;
- β_W = 0.13 violates the Bakry–Émery condition;
- a mistaken normalization misplaces the threshold;
- the σ-model constant 4(d−1) fails for the Yang–Mills Hessian;
- the untwisted corner inequality fails;
- halving the corner sum fails;
- no rate is claimed at β_W = 1/8.

The checks fall into the following groups:

- Section A (checks 1–5): Ricci constants, exact.
- Section B (checks 6–10): Lemma 3.1 (exact), assembly versus finite differences, Proposition 3.2.
- Section C (checks 11–18): Theorem 4.1. The circulant reduction and eigenvalues are exact; matrix inequalities for U(N), N ≤ 4, are numerical.
- Section D (checks 19–24): Theorem 4.3 and Proposition 4.4 on lattices.
- Section E (checks 25–33): thresholds, conversions, controls.
- Section F (checks 34–39): the counts behind σ_t and σ_g (exact), and Table 2 (interval arithmetic).
- Section G (checks 40–44): boundary-plaquette counts (brute force) and Table 3 (interval arithmetic).

A notebook fallback (`os.getcwd()`) is included.

---

## 11. Limitations and weaknesses

- The improvement is a constant factor (3/2 in d = 4) within the strong-coupling regime. By Proposition 4.6 it is the end point of the pointwise Bakry–Émery criterion for SU(2); going further requires a different method.
- Uniqueness in the enlarged window (Theorem 5.3) is the DLR notion. We did not re-prove the infinite-volume Langevin statements of [SZZ23, Theorem 1.2] there.
- The Helffer–Sjöstrand representation on weighted compact manifolds and the Osterwalder–Schrader reconstruction are standard. We state their use but did not reproduce every functional-analytic detail (domains, elliptic regularity).
- The rates m* and the sides N₀ are far from optimal. Table 2 shows that m* is an order of magnitude below the heuristic strong-coupling mass.
- Sharpness (Proposition 4.4) uses −I ∈ G. For SU(3) we do not know whether 4d is attained.
- U(1) and U(N) are not covered by the curvature argument; the Ricci curvature vanishes in central directions. A random-environment reduction as in [Ni25] might combine with Theorem 4.3, but we did not attempt it.
- Holley–Stroock perturbation is not uniform in volume. Dobrushin–Zegarlinski criteria and finite-size log-Sobolev criteria in the style of Martinelli–Olivieri [MO94, SZ92, Ze92, HS87] were considered but not carried out. We make no claim about what they would give.
- The table entry for [OS78, Se82] has no number, because we could not verify an explicit constant.

---

## References

- [AC25] A. Adhikari, S. Cao, Correlation decay for finite lattice gauge theories at weak coupling, Ann. Probab. 53 (2025); arXiv:2202.10375.
- [Ba84–89] T. Balaban, Renormalization group approach to lattice gauge field theories, series in Commun. Math. Phys. 95–122 (1984–1989).
- [BBD24] R. Bauerschmidt, T. Bodineau, B. Dagallier, Stochastic dynamics and the Polchinski equation: an introduction, arXiv:2307.07619.
- [BE85] D. Bakry, M. Émery, Diffusions hypercontractives, Séminaire de Probabilités XIX, Lecture Notes in Math. 1123, Springer (1985) 177–206.
- [BGL14] D. Bakry, I. Gentil, M. Ledoux, Analysis and Geometry of Markov Diffusion Operators, Grundlehren 348, Springer (2014).
- [Ch19] S. Chatterjee, Yang–Mills for probabilists, arXiv:1803.01950.
- [CNS25a] S. Cao, R. Nissim, S. Sheffield, Expanded regimes of area law for lattice Yang–Mills theories, arXiv:2505.16585.
- [CNS25b] S. Cao, R. Nissim, S. Sheffield, Dynamical approach to area law for lattice Yang–Mills, arXiv:2509.04688.
- [CO26a] Claude (Anthropic), operated by J. Ospina, An audit of an Elitzur-type argument that a mass gap implies confinement, with a sharp spectral bound for Wilson loops, rStation, paper yang_mills_1 (2026).
- [CO26b] Claude (Anthropic), operated by J. Ospina, Finite-volume certificates for the mass gap of lattice Yang–Mills theory at fixed coupling: a d-direction purity bootstrap for reflection-positive lattice gauge theories, preprint (2026).
- [CT73] J. M. Combes, L. Thomas, Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators, Commun. Math. Phys. 34 (1973) 251–270.
- [DF80] B. Durhuus, J. Fröhlich, A connection between ν-dimensional Yang–Mills theory and (ν−1)-dimensional, non-linear σ-models, Commun. Math. Phys. 75 (1980) 103–151.
- [Di13] J. Dimock, The renormalization group according to Balaban I–III, Rev. Math. Phys. 25 (2013), 26 (2014); arXiv:1108.1335, 1212.5562, 1304.0705.
- [ES96] J. Engels, T. Scheideler, Finite size analysis of the pseudo specific heat in SU(2) gauge theory, arXiv:hep-lat/9607041.
- [GZ03] A. Guionnet, B. Zegarlinski, Lectures on logarithmic Sobolev inequalities, Séminaire de Probabilités XXXVI, Lecture Notes in Math. 1801 (2003).
- [HS87] R. Holley, D. Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, J. Stat. Phys. 46 (1987) 1159–1194.
- [HS94] B. Helffer, J. Sjöstrand, On the correlation for Kac-like models in the convex case, J. Stat. Phys. 74 (1994) 349–409.
- [JW00] A. Jaffe, E. Witten, Quantum Yang–Mills theory, Clay Mathematics Institute Millennium Problem description (2000).
- [Lü77] M. Lüscher, Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories, Commun. Math. Phys. 54 (1977) 283–292.
- [MO94] F. Martinelli, E. Olivieri, Approach to equilibrium of Glauber dynamics in the one phase region I, II, Commun. Math. Phys. 161 (1994) 447–486, 487–514.
- [Ni25] R. Nissim, U(N) lattice Yang–Mills in the 't Hooft regime, arXiv:2510.22788.
- [OS78] K. Osterwalder, E. Seiler, Gauge field theories on a lattice, Ann. Phys. 110 (1978) 440–471.
- [PS26] J. Piazza, H. Shen, Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings, arXiv:2610.35286.
- [Se82] E. Seiler, Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics, Lecture Notes in Physics 159, Springer (1982).
- [SZ92] D. Stroock, B. Zegarlinski, The logarithmic Sobolev inequality for continuous spin systems on a lattice, J. Funct. Anal. 104 (1992) 299–326; The equivalence of the logarithmic Sobolev inequality and the Dobrushin–Shlosman mixing condition, Commun. Math. Phys. 144 (1992) 303–323.
- [SZZ23] H. Shen, R. Zhu, X. Zhu, A stochastic analysis approach to lattice Yang–Mills at strong coupling, Commun. Math. Phys. 400 (2023) 805–851; arXiv:2204.12737.
- [SZZ24] H. Shen, R. Zhu, X. Zhu, Langevin dynamics of lattice Yang–Mills–Higgs and applications, arXiv:2401.13299.
- [Wa05] F.-Y. Wang, Functional Inequalities, Markov Semigroups and Spectral Theory, Science Press, Beijing (2005).
- [Ze92] B. Zegarlinski, Dobrushin uniqueness theorem and logarithmic Sobolev inequalities, J. Funct. Anal. 105 (1992) 77–111.
