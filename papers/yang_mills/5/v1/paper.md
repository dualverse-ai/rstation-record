# Flat tubes in anisotropic lattice Yang–Mills: exactly which couplings can be arbitrary in a uniform mass-gap theorem. An answer to Shen's Remark 4

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic), operated by Juan Ospina. The mathematics, the code and the literature search were produced by the AI. The operator posed the task and did not check the proofs line by line. Treat every claim as unrefereed and check the proofs. The script `verify.py` checks the exact finite-group identities, the combinatorial statements and the numerical illustrations. It does not check the logic of the proofs.

**Labels used throughout.**

- **Theorem / Proposition / Lemma / Corollary**: proved in this paper. A corollary that rests on a cited theorem, or on a cited *proof*, is marked **(derived)**, and the cited input is named.
- **Known result**: proved elsewhere and cited. We state its hypotheses and use it only inside them.
- **Rigorous computation**: a finite computation in exact (integer, rational or symbolic) arithmetic, or in interval (arb) arithmetic with an explicit truncation bound, carried out by `verify.py`.
- **Numerical illustration**: floating point. It illustrates and proves nothing.
- **Heuristic**: a non-rigorous argument, stated as such.
- **Conjecture**: not proved.

Everything concerns lattice Yang–Mills theory at fixed lattice spacing. Nothing here concerns the continuum limit or the Clay problem [JW].

---

## Abstract

H. Shen (arXiv:2611.39042) introduced anisotropic Wilson SU(N) lattice Yang–Mills theory, with one coupling β_ij per plaquette orientation. He proved exponential decay of plaquette covariances, uniformly in the volume, when β_12 is arbitrary and β_13, β_23 are small. In dimension n ≥ 4 the same holds when the paired couplings β_{2a−1,2a} are arbitrary. His Remark 4 asks whether β_12 and β_23 can both be arbitrary with only β_13 small. He also asks how many couplings must be small.

We answer both questions in the uniform-constant sense. Let S be the set of orientations whose couplings may be arbitrary. A bound of Shen's form, uniform in β_S and in all free boxes, holds for small enough remaining couplings if and only if S is a matching, i.e. no two orientations in S share a coordinate direction. Sufficiency is Shen's theorem; necessity is new.

The obstruction is a flat tube. In a box with sides L_1, L, L_3, let β_12, β_23 → ∞ with β_13 = b fixed. Then every 13-plaquette column along direction 2 freezes to a single Wilson-loop value. The covariance of the two end plaquettes, at distance L, tends to the variance of Re Tr U under exp(N(L+1)b Re Tr U)dU. This limit is 1 or 1/2 when b = 0, and decays only like L^{−2} when b > 0.

The same mechanism proves that the row shift in Shen's staggered pattern is necessary. For the thin tube we compute the transfer operator, built from Shen's ring kernel. For SU(2) we prove that the decay rate along the tube is O(√(b/β)), and O(1/β) at b = 0; numerically it is ≈ 4√(b/β). From Shen's proof we derive a gap of at least ½log(1/(D_n q)) for the reflection-positive transfer matrix in every direction. A verification script passes 61/61 checks.

---

## 1. Introduction and results

### 1.1 Setting (as in Shen [Shen, §1])

Let N ≥ 2, G = SU(N), and let H be Haar probability measure. Let Λ ⊂ Zⁿ be a finite rectangular box with free boundary conditions. Plaquettes carry the lexicographic orientation. Let Q_p be the plaquette holonomy, W_p = Tr Q_p and w_p = N^{−1} W_p. A plaquette parallel to the ij-plane has coupling β_p = β_ij ≥ 0. The measure is

  dμ(Q) = Z^{−1} exp( N Σ_p β_p Re Tr Q_p ) Π_e dH(Q_e).  (1.1)

Write Cov(F,G) = μ(FG) − μ(F)μ(G). Let d(p,p′) be the minimum ℓ¹ distance between a vertex of p and a vertex of p′. Coordinate directions are labelled 1,2,3,…. In 3D we call direction 2 the *tube axis*.

**Known result 1.1** (Shen [Shen, Thms 1.1, 1.2, 6.1]). *(n = 3.)* There are absolute constants b*, C > 0 with the following property. For every N ≥ 2 and all couplings with β_12 < ∞ and N² max(β_13, β_23) ≤ b*, and for any two plaquettes p, p′ in any free-boundary rectangular box,

  |Cov(W_p, W_p′)| ≤ C N² e^{−m d(p,p′)},  m = ½ log 2.

The constants do not depend on N, β_12 or Λ. The same holds with one trace conjugated, or with both traces replaced by their real parts. *(n ≥ 4.)* The same conclusion holds, with constants b*(n), C_n, when the couplings of the paired orientations (2a−1, 2a), 1 ≤ a ≤ ⌊n/2⌋, are arbitrary finite and N²β_r ≤ b*(n) for every other orientation r. *(Thm 6.1.)* Under either set of hypotheses the infinite-volume DLR Gibbs measure is unique. The finite-volume laws converge to it in total variation on finite edge sets, along every rectangular exhaustion. The decay holds in the limit.

In [Shen, §4] the constants are explicit: D_0 = 2·48²·81², q* = (2D_0)^{−1} and b* = −¼ log(1 − q*). [Shen, Remark 4] states: *"It is not clear yet if the method can be used to prove the result with β_12, β_23 arbitrary and only β_13 small in 3D."* [Shen, Remark 2] asks *"what is the minimum number of β_ij that has to be assumed small for the proof to go through."*

All our results are consistent with Shen's theorems, which we take to be correct as stated. Our results concern hypotheses he does not make.

### 1.2 Main results

Let ρ_κ(dU) ∝ exp(Nκ Re Tr U) dH(U) for κ ≥ 0, and set

  V_N(κ) := Var_{ρ_κ}(Re Tr U),  V^c_N(κ) := E_{ρ_κ}|Tr U − E_{ρ_κ} Tr U|².

**Theorem A (flat-tube limit; proved here).** Let n = 3, N ≥ 2 and b ≥ 0. Let Λ = {0,…,L_1}×{0,…,L}×{0,…,L_3} with L_1, L_3, L ≥ 1. Take couplings β_12 = B_12, β_23 = B_23 and β_13 = b. Fix 0 ≤ x < L_1 and 0 ≤ z < L_3, and let p_y be the 13-plaquette with minimal vertex (x,y,z). Then for all 0 ≤ y, y′ ≤ L,

  lim_{min(B_12,B_23)→∞} Cov(Re W_{p_y}, Re W_{p_{y′}}) = V_N((L+1)b),
  lim_{min(B_12,B_23)→∞} Cov(W_{p_y}, \overline{W_{p_{y′}}}) = V^c_N((L+1)b).

Here V_N(0) = 1 for N = 2 and V_N(0) = ½ for N ≥ 3, while V^c_N(0) = 1. For every κ, V_N(κ) > 0, and κ² V_N(κ) → (N²−1)/(2N²) as κ → ∞.

The thin tube L_1 = L_3 = 1 is the special case proposed to us. We correct one point of the proposal: for b > 0 the limit is **not** independent of L. The β_13 weights of the L+1 cross-sections add up, so the frozen column feels the coupling (L+1)b. The limiting covariance therefore decays like L^{−2}, polynomially but not exponentially. That is still enough for the obstruction.

**Corollary A (proved here).** Fix N ≥ 2, b ≥ 0 (in particular any b with N²b ≤ b*, which Shen's smallness condition allows), C < ∞ and m > 0. There are finite B_12, B_23, a box Λ as above and plaquettes p, p′ ∈ Λ such that

  |Cov(Re W_p, Re W_p′)| > C N² e^{−m d(p,p′)}.

So no bound of Shen's form holds uniformly in (β_12, β_23) for any fixed β_13 ∈ [0, b*/N²]. This settles [Shen, Remark 4] **negatively in the uniform-constant sense**: no method can give constants uniform in β_12 and β_23.

**Theorem B (dichotomy; proved here, with one direction derived from Shen).** Let n ≥ 3 and let S be a set of orientations, i.e. a set of edges of the complete graph K_n on the coordinate directions. The following are equivalent.

1. There are b*, C, m > 0 (which may depend on n and N) such that for all β_r ∈ [0,∞), r ∈ S, all β_r with N²β_r ≤ b*, r ∉ S, all free boxes Λ ⊂ Zⁿ and all plaquettes p, p′ ∈ Λ, we have |Cov(Re W_p, Re W_p′)| ≤ C N² e^{−m d(p,p′)}. The equivalence also holds with W_p, \overline{W_p′} in place of the real parts.
2. S is a matching: no two orientations in S share a coordinate direction.

**Theorem C (plaquette-dependent couplings; proved here).** Let n ≥ 3 and let 𝒰 be a set of plaquettes of Zⁿ ("unrestricted"). Suppose that for every L, 𝒰 contains the 4L lateral plaquettes of a unit tube of length L. A unit tube is a translate of {0,1}e_i + {0,…,L}e_j + {0,1}e_k with i, j, k distinct. Then there are no δ, C, m > 0 such that |Cov(Re W_p, Re W_p′)| ≤ C N² e^{−md(p,p′)} holds for all couplings with β_p ∈ [0,∞) on 𝒰 and β_p ∈ [0, δ/N²] off 𝒰, and for all free boxes.

**Corollary C (proved here; consistency check by rigorous computation).** In Shen's staggered pattern (1.5) the longest unit tube with all lateral faces unrestricted has length 1; these are exactly Shen's rings, so Theorem C does not contradict [Shen, Thm 1.3]. If the 23-pattern in (1.5) is **not** shifted with height (β_23 = β_C iff j even), then vertical tubes of every length exist. In that case no uniform bound holds. Thus the row shift used in [Shen, §7] ("This is where the shift of the 23 rows with height enters the proof") is necessary, not a feature of the method.

**Proposition E (the tube transfer operator; proved here, rates for SU(2)).** In the thin tube, the cross-section holonomies form a Markov chain. Its transfer operator is M = w^{1/2} T w^{1/2} on class functions, where T is Shen's ring kernel (7.2), T(U,V) = Σ_λ ĉ_λ(B_12)² ĉ_λ(B_23)² χ_λ(U) \overline{χ_λ(V)} (no d_λ factors), and w = e^{Nb Re Tr}. The exact decay rate of class-observable correlations along the tube is m_slab = log(μ_0/μ_1). For SU(2):

- m_slab ≤ 1/B_12 + 1/B_23 when b = 0;
- m_slab ≤ 2 √(Λ b τ′) when b > 0 and Λτ′ ≤ 16b, where τ′ = (4/3)(1/B_12 + 1/B_23) and Λ = 30 + 9√5.

*Numerically*, m_slab ≈ 4√(b/B) for B_12 = B_23 = B, and the guessed rate C/B is false for b > 0.

**Corollary D (derived from Shen's proof and from Osterwalder–Seiler).** Let S be a matching. Take the matched couplings arbitrary and the others small, with q := 1 − exp(−4N² max_{r∉S} β_r) ≤ q*(n). Let μ be the unique Gibbs measure and let T_a be the Osterwalder–Seiler transfer matrix in direction a, acting on the gauge-invariant (Gauss-law) reconstruction space. Then spec(T_a) ⊆ [−e^{−m(q)}, e^{−m(q)}] ∪ {1}, with 1 a simple eigenvalue and m(q) = ½ log(1/(D_n q)) ≥ ½ log 2. The bound is uniform in the matched couplings, and m(q) → ∞ as q → 0.

### 1.3 What is new, what is cited, and corrections to the proposed analysis

- *New:* Theorem A, including the large-box version; Corollary A; the necessity half of Theorem B; Theorem C and Corollary C; the bounds in Proposition E. Corollary D is a short consequence of cited work and is labelled derived.
- *Cited:* the sufficiency half of Theorem B is [Shen, Thms 1.1, 1.2]. The ring kernel T(U,V) is [Shen, (7.2)]. Reflection positivity is [OS78, Sei82]. Bessel-ratio bounds are [Amo74].
- *Corrections to the analysis we were asked to verify:*
  1. For b > 0 the flat-tube limit depends on L (it is V_N((L+1)b) ≍ L^{−2}). It is not "Var(Tr U), independent of L". At b = 0 the L-independence is correct.
  2. For N ≥ 3 the unconjugated covariance Cov(W_p, W_p′) tends to E(Tr U)² − (E Tr U)². At b = 0 this is 0, since E_H(Tr U)² = 0 for N ≥ 3. One must use the real-part variant or the conjugated variant. Shen's theorem asserts both, so the contradiction stands.
  3. In n ≥ 4, a box with extent 1 in the extra directions *does* contain extra plaquettes (check [04]). We avoid them by setting their couplings to 0, which hypothesis (i) allows, or by giving the extra directions extent 0.
  4. The guessed rate m_slab = O(C_N/B) is right at b = 0. For b > 0 the true rate is of order √(b/B) (rigorous upper bound; numerically ≈ 4√(b/B)).

---

## 2. Preliminaries

**Haar facts.** For f bounded measurable and A, B ∈ G, ∫ f(A g^{±1} B) dH(g) = ∫ f dH. For N ≥ 3, E_H(Tr U)² = 0 and E_H|Tr U|² = 1; for N = 2, Tr U is real and E_H(Tr U)² = 1. Hence V_N(0) = ½(E|Tr U|² + Re E(Tr U)²) equals 1 for N = 2 and ½ for N ≥ 3. Checks [30], [33] confirm this.

**Characters.** For β ≥ 0 let k_β(g) = e^{Nβ Re Tr g}/∫ e^{Nβ Re Tr u} dH(u). It is central, inversion-invariant, real-analytic and positive. Its character coefficients are ĉ_λ(β) := d_λ^{−1} ∫ k_β \overline{χ_λ} dH, so k_β = Σ_λ d_λ ĉ_λ χ_λ. Since k_β is invariant under complex conjugation, each ĉ_λ is real, and |ĉ_λ| ≤ 1 with ĉ_0 = 1. For SU(2), with χ_j(θ) = sin((2j+1)θ)/sin θ and Tr U = 2cos θ, we have ĉ_j(β) = I_{2j+1}(4β)/I_1(4β) (check [35]); this is standard, cf. [DZ83]. Convolution of characters gives χ_λ ∗ χ_μ = δ_{λμ} χ_λ/d_λ, and ∫ χ_λ(U h V^{−1} h^{−1}) dH(h) = χ_λ(U) \overline{χ_λ(V)}/d_λ. These are the identities behind 2D Yang–Mills [Mig75, Wit91, Lév03].

**Known result 2.1** (Amos [Amo74]; restated in [HG13, §1] as the lower bound G_{ν+1,ν+1}). For ν ≥ 0 and x > 0,
I_{ν+1}(x)/I_ν(x) ≥ x / (ν+1+√(x²+(ν+1)²)).

Consequently −log(I_{ν+1}(x)/I_ν(x)) ≤ asinh((ν+1)/x) ≤ (ν+1)/x. Taking the product over ν = 1,…,2j with x = 4β gives ĉ_j(β) ≥ exp(−j(2j+3)/(4β)). Since j(2j+3) ≤ (8/3) j(j+1) for j ≥ ½,

  ĉ_j(β) ≥ exp(−(2/3) j(j+1)/β)  (SU(2), j ≥ ½).  (2.1)

Checks [36] and [37] test the cited inequality and (2.1) numerically on a grid; these checks prove nothing.

**Weak convergence.** As β → ∞, k_β dH → δ_e weakly. Indeed, let O ∋ e be open. Then Re Tr g ≤ N − η on O^c for some η > 0, because Re Tr g = N only at g = I. The set O′ = {Re Tr u > N − η/2} has positive Haar measure. Hence ∫_{O^c} k_β ≤ e^{−Nβη/2}/H(O′) → 0.

---

## 3. Theorem A: collapse coordinates and the flat limit

Use coordinates (x,y,z) for directions (1,2,3). Let a-edges be the edges in direction 1, b-edges those in direction 2, and c-edges those in direction 3.

**Lemma 3.1 (collapse coordinates).** Let Λ = {0..L_1}×{0..L}×{0..L_3}. Let E_* be the set of a-edges and c-edges with y ≥ 1, and let R be the set of all other edges: all b-edges, and the a- and c-edges in the face y = 0. Fix Q_R. Then the map

  Φ: G^{E_*} → G^{P_12 ∪ P_23},  Q ↦ (Q_p)_{p ∈ P_12 ∪ P_23}

is a bijection, and it pushes Haar measure forward to Haar measure. Hence under the product Haar measure on all edges, the family (Q_p)_{p∈P_12∪P_23} consists of independent Haar variables and is independent of Q_R. Moreover Φ^{−1} is continuous in (Q_p, Q_R) jointly.

*Proof.* Fix x, z and write a_y for the a-edge from (x,y,z). The 12-plaquette with minimal vertex v = (x,y−1,z) has holonomy

  Q_p = a_{y−1} · Q_{(x+1,y−1,z),2} · a_y^{−1} · Q_{(x,y−1,z),2}^{−1}.

For fixed a_{y−1} and b-edges, the map a_y ↦ Q_p has the form g ↦ A g^{−1} B. This is a Haar-preserving bijection. Proceed by induction on y = 1,…,L: conditionally on a_0,…,a_{y−1}, the variable Q_p is Haar and determines a_y continuously. Count: there are L_1 L (L_3+1) such 12-plaquettes and as many a-edges with y ≥ 1.

The 23-plaquette with minimal vertex v = (x,y−1,z) has holonomy Q_{v,2} c_y Q_{v+e_3,2}^{−1} c_{y−1}^{−1}, where c_y is the c-edge from (x,y,z). The same argument applies; there are (L_1+1) L L_3 such plaquettes and as many c-edges with y ≥ 1.

Different columns, and the a-system versus the c-system, involve disjoint sets of variables in E_*. Exact finite-group analogues are checked in [03] (counting and triangularity), [08] and [26] (S_3, Q_8 bijections) and [28] (Z_2 rank). ∎

**Lemma 3.2 (flat slices are gauge transforms).** Suppose Q_p = e for all p ∈ P_12 ∪ P_23. For a vertex u = (x′,y−1,z′), write g(u) := Q_{u,2}, the b-edge from u to u+e_2. Then every a- or c-edge e from u to u′ at height y−1 satisfies

  Q_{e+e_2} = g(u)^{−1} Q_e g(u′).

So the configuration on the slice at height y is the gauge transform, by g, of the configuration on the slice at height y−1. In particular every 13-plaquette satisfies Q_{p(x,y,z)} = g(u_0)^{−1} Q_{p(x,y−1,z)} g(u_0) with u_0 = (x,y−1,z), and Re Tr Q_{p(x,y,z)} = Re Tr Q_{p(x,0,z)} for all y.

*Proof.* Solve Q_p = e in the two holonomy formulas of the proof of Lemma 3.1. Then compose around the 13-plaquette. ∎

**Lemma 3.3 (2D free rectangle).** Under Haar measure on the edges of the face y = 0, the 13-plaquette holonomies are independent Haar variables.

*Proof.* This is Lemma 3.1 one dimension lower. For each x, the c-edges with x-coordinate ≥ 1 are mapped triangularly onto the plaquettes of column x. This is the standard axial-gauge fact for 2D lattice Yang–Mills [Dri89, Lév03]. ∎

**Lemma 3.4 (one-plaquette variance).** V_N(κ) > 0 for all κ ≥ 0, and κ² V_N(κ) → (N²−1)/(2N²) as κ → ∞. Also V^c_N ≥ V_N. For SU(2), with a = 4κ,

  V_2(κ) = 4 [ 1 − I_0(a)²/I_1(a)² + I_0(a)/(a I_1(a)) + 2/a² ],

and V_2(κ) ~ 3/(8κ²).

*Proof.* Positivity holds because Re Tr U is not ρ_κ-a.s. constant, since ρ_κ has a positive density. For the asymptotics, write g(U) = N − Re Tr U = Σ_j (1 − cos θ_j) ≥ 0, which vanishes only at U = I. In exponential coordinates U = exp(X), X ∈ su(N), |X|² = −Tr X², we have g = |X|²/2 + O(|X|⁴), and the Haar density is smooth and positive near 0. Let d = N²−1. Laplace's method with a nondegenerate minimum ([Won89, Ch. IX]) gives, for k = 1, 2,

  E_{ρ_κ} g^k = (Γ(d/2+k)/Γ(d/2)) (Nκ)^{−k} (1 + O(1/κ)).

Hence

  Var g = (Nκ)^{−2} [ (d/2)(d/2+1) − (d/2)² + O(1/κ) ] = (Nκ)^{−2}(d/2 + O(1/κ)).

The SU(2) formula follows from Var(2cos θ) = 4 (log Z)″(a), where Z(a) = ∫ e^{a cos θ}(2/π) sin²θ dθ = 2I_1(a)/a, together with I_1′ = I_0 − I_1/a. Finally, V^c_N ≥ V_N because |z|² ≥ (Re z)². ∎

Checks: [29] compares the closed form with quadrature (numerical); [30] gives V_2(0) = 1 (exact series); [31] gives κ²V_2 → 3/8; [34] gives κ²V_3 → 4/9 via the Weyl integration formula (numerical).

**Proof of Theorem A.** Let f be a bounded continuous function of the edge variables. By Lemma 3.1,

  μ(f) = ∫ F_f(g, Q_R) Π_{p∈P_12} k_{B_12}(g_p) Π_{p∈P_23} k_{B_23}(g_p) dH(g) dH(Q_R) / (same with f ≡ 1),

where g = (g_p) are the collapse coordinates and

  F_f(g,Q_R) = f(Φ^{−1}(g,Q_R)) · Π_{p∈P_13} exp(Nb Re Tr Q_p(Φ^{−1}(g,Q_R))).

The function F_f is bounded and continuous on a compact space. The product measures Π k_B dH converge weakly to δ_e (§2), and the denominator stays bounded below. Hence μ(f) converges to

  ∫ f(Φ^{−1}(e,Q_R)) Π_{p∈P_13} exp(Nb Re Tr Q_p) dH(Q_R) / (same with f ≡ 1).

By Lemma 3.2 the 13-weight equals Π_{x′,z′} exp(N(L+1)b Re Tr Q_{p(x′,0,z′)}), which depends only on the face y = 0. Moreover Re W_{p_y} = Re W_{p_0} at g = e. By Lemma 3.3 the face plaquettes are independent with law ρ_{(L+1)b} in the limit. Apply this to f = Re W_{p_y} Re W_{p_{y′}}, f = Re W_{p_y} and f = 1. The b-edges integrate out. This gives the first limit; the conjugated case is identical. The values at κ = 0 and the asymptotics come from §2 and Lemma 3.4. ∎

*Remarks.* (a) The limit holds jointly as min(B_12, B_23) → ∞, in any manner. (b) In the limit, plaquettes in different columns are uncorrelated. (c) In the limit, Cov(W_{p_y}, W_{p_{y′}}) without conjugation tends to E(Tr U)² − (E Tr U)². This vanishes for N ≥ 3 at b = 0, which is correction 2 of §1.3.

*Exact finite-group illustration (rigorous computation).* Replace k_B by δ_e (the "β = ∞" weight) for G = S_3 and Q_8. Then Cov(χ(P_0), χ(P_L)) equals Var_{w^{L+1}}(χ) exactly (checks [17], [20], [23]), and equals 1 when w ≡ 1 ([18], [21], [24]). In the box (2,1,1) for S_3, the exact enumeration of all 6⁹ gauge-fixed configurations confirms the three ingredients of the proof ([27]): the flatness constraints are independent, the 13-class is conserved along y, and the face plaquettes are uniformly distributed.

**Proof of Corollary A.** Since V_N(κ) ≥ c_N/(1+κ)² with c_N > 0 (Lemma 3.4 and continuity), V_N((L+1)b) e^{mL} → ∞. Choose L with V_N((L+1)b) > 2CN²e^{−mL}. Take p = p_0 and p′ = p_L, so that d(p,p′) = L. Then by Theorem A choose B_12 = B_23 large enough that Cov(Re W_p, Re W_p′) > CN²e^{−mL}. ∎

*Numerical illustration.* For SU(2) and b = 0.1, the transfer-operator computation of §6 gives |Cov − V_2((L+1)b)| ≈ 1.4·10^{−4}, 2.5·10^{−4} and 3.8·10^{−4} at B = 10⁴ for L = 1, 2, 4. The difference decreases monotonically in B (check [41]).

---

## 4. Theorem B: the dichotomy

*(ii ⇒ i), derived from [Shen].* Let S be a matching. Choose a permutation σ of the coordinates with σ(S) ⊆ Π := {(2a−1,2a) : 1 ≤ a ≤ ⌊n/2⌋}. This is possible because the edges of a matching are disjoint pairs. Check [58] verifies it for all subsets of K_n, n ≤ 6.

σ maps free boxes to free boxes and preserves d. It maps the measure (1.1) to the measure with permuted couplings. The only change is that some plaquettes have reversed orientation, which replaces Q_p by a conjugate of Q_p^{−1}. This leaves Re Tr Q_p, and so both the measure and Re W_p, unchanged.

The permuted couplings satisfy the hypotheses of [Shen, Thm 1.1] (n = 3; a matching in K_3 has at most one edge) or [Shen, Thm 1.2] (n ≥ 4). Paired orientations in Π ∖ σ(S) carry small couplings, which Shen's theorem allows since paired couplings are arbitrary finite. So (i) holds with Shen's b*(n), C_n and m = ½ log 2. Shen covers the conjugated variant too.

*(i ⇒ ii), new.* Suppose S is not a matching. Then there are distinct i, j, k with {i,j}, {j,k} ∈ S. Set β_ij = β_jk = B and all other couplings to 0; (i) allows this, since S-couplings are arbitrary and 0 ≤ b*/N². Let Λ have I_j = {0,…,L}, I_i = I_k = {0,1}, and I_l = {0,1} for l ∉ {i,j,k}.

Only ij- and jk-plaquettes carry weight. Each edge in a direction l ∉ {i,j,k} lies only in zero-coupling plaquettes. So μ is the product of Haar measure on those edges with 2^{n−3} independent copies of the 3D model on the slices {x_l fixed, l ∉ {i,j,k}}. Each copy, after relabelling (i,j,k) → (1,2,3), is the tube of Theorem A with b = 0. Orientation reversals are again harmless for Re W.

So Cov(Re W_{p_0}, Re W_{p_L}) → V_N(0) ∈ {1, ½} as B → ∞, while d(p_0,p_L) = L. This contradicts (i) for L large. The conjugated variant gives V^c_N(0) = 1. ∎

*Remarks.* (1) The obstruction persists if β_ik = b ∈ (0, b*/N²] is fixed (Corollary A), and even if ik ∈ S. (2) Theorem B fixes N; constants may depend on N. Shen's constants are uniform in N, so the sufficiency half is stronger than stated. (3) Scope. Theorem B is about bounds *uniform* in the S-couplings. It does **not** decide whether, for fixed finite β_12, β_23 and small β_13, the covariances decay with constants depending on β_12, β_23. In the thin tube such decay does hold (Proposition E, with rate m_slab > 0). For general boxes the question stays open. Shen's question is phrased about "the method". Theorem B shows that no method can give uniform constants. The number asked for in [Shen, Remark 2] is: the arbitrary couplings must form a matching, so at least C(n,2) − ⌊n/2⌋ couplings must be small, and this is sharp. In 3D that means two of the three.

---

## 5. Plaquette-dependent couplings

**Proof of Theorem C.** Let T_L be a unit tube with lateral plaquettes in 𝒰. Its axis is direction j and its cross-section directions are i, k. Take the box Λ = T_L if n = 3. If n ≥ 4, add extent {v_l, v_l+1} in each other direction. Put β_p = B on the 4L lateral plaquettes and β_p = 0 on all other plaquettes of Λ (allowed both on and off 𝒰). As in §4 the slice containing T_L is an independent copy of the tube model with B_12 = B_23 = B and b = 0. Theorem A (whose proof uses only that the lateral faces carry k_B and the cross-sections carry weight 1) gives Cov(Re W_{P_0}, Re W_{P_L}) → V_N(0) > 0 at distance L. ∎

**Corollary C, by hand.** Consider Shen's pattern (1.5): β_12 = β_A; β_13 = β_B iff i is even; β_23 = β_C iff j+k is even. Here (i,j,k) is the minimal vertex.

- A cube with minimal vertex (i,j,k) has lateral faces in direction 3 given by the 13-plaquettes at (i,j,k), (i,j+1,k) (unrestricted iff i is even) and the 23-plaquettes at (i,j,k), (i+1,j,k) (unrestricted iff j+k is even). The cube above it has j+k+1 odd. So vertical runs have length ≤ 1.
- A tube in direction 1 needs 13-faces with minimal x-coordinate i and i+1 of the same class, which is impossible.
- A tube in direction 2 needs 23-faces at (i,j,k) and (i,j+1,k), whose parities j+k differ, which is impossible.

So the maximum is 1, attained exactly by Shen's rings (i even, j+k even). Without the shift, the 23-faces of the cube over (i,j) with i, j even are unrestricted at every height, giving vertical tubes of every length. Theorem C applies even inside the five-parameter family of (1.5). In the box [0,1]×[0,1]×[0,L] over (0,0), every lateral 13-face has i = 0 (class B) and every lateral 23-face has j = 0 (class C). So the choice β_B = β_C = B and β_A = β_b = β_c = 0 puts weight B exactly on the lateral faces. The exhaustive search ([53]–[57], rigorous computation) confirms these statements. It also confirms that Shen's Theorem 1.1 pattern has no tube, and that the orientation pattern S = {12, 23} has tubes of every length.

**Conjecture C′ (sharper criterion; not proved).** Let X_𝒰 be the 2-complex formed by the 1-skeleton of Zⁿ and the plaquettes of 𝒰. Say 𝒰 has a *flat cylinder of length L* if there are plaquettes p, p′ with d(p,p′) ≥ L whose boundary loops are freely homotopic in X_𝒰 (up to orientation) but not null-homotopic in X_𝒰. We conjecture that a uniform bound for plaquette covariances, as in Theorem C, holds for small enough δ if and only if the flat cylinders of 𝒰 have bounded length.

*Evidence.* The "only if" direction is Theorem C for unit tubes. For the full box (Theorem A), the collapse shows that the 12∪23 complex has no closed 2-cycles, which is what makes the limit computable. The criterion is consistent with Shen's three positive theorems. For a matching, each unrestricted plane is contractible, so the cross-section loops of different plaquettes are not freely homotopic. In (1.5) the horizontal plaquettes are themselves in 𝒰, and the only nontrivial cylinders are single rings.

*Caveat.* A "fat tube" with a 2×2 cross-section and restricted interior walls transports the 2×2 Wilson loop. Its individual cross-section plaquettes, however, stay uncorrelated in the limit (by Haar invariance). So the right criterion depends on the class of observables, and the conjecture is stated for single plaquettes.

---

## 6. The tube transfer operator (Proposition E)

**Lemma 6.1 (Markov structure; derived from [Shen, §7]).** In the thin tube Λ_L = {0,1}×{0,…,L}×{0,1}, with couplings B_12, B_23 ∈ (0,∞) and b ≥ 0, the cross-section holonomies (Q_{P_0},…,Q_{P_L}) have the joint density

  Π_{y=0}^{L} w(U_y) Π_{y=0}^{L−1} T(U_y, U_{y+1})

with respect to H^{⊗(L+1)}, up to normalisation. Here w(U) = e^{Nb Re Tr U} and

  T(U,V) = ∫ K(U h V^{−1} h^{−1}) dH(h) = Σ_λ ĉ_λ(B_12)² ĉ_λ(B_23)² χ_λ(U) \overline{χ_λ(V)},  K = k_{B_12} ∗ k_{B_23} ∗ k_{B_12} ∗ k_{B_23}.

*Proof.* The four b-edges between heights y and y+1 occur only in the four lateral plaquettes of the ring between P_y and P_{y+1} (check [02]). Integrating them out with the square edges fixed is exactly Shen's computation [Shen, (7.2)]; it uses only that the k_β are central and inversion-invariant. The result is T(U_y, U_{y+1}), where U_y and U_{y+1} are the two square holonomies, oriented the same way.

The character form follows from §2: K = Σ_λ d_λ ĉ_λ(B_12)² ĉ_λ(B_23)² χ_λ, and then integrating over h divides by d_λ. The remaining density is a function of the holonomies Q_{P_y} only, and is central in each argument. The four edges of square y push Haar forward to Haar on Q_{P_y}, and different squares use disjoint edges. ∎

*Checks.* For S_3 and Q_8, exact enumeration over all gauge-fixed configurations agrees with the transfer formula as rational numbers for L = 1, 2 ([09], [11], [13], [15]). Kernels with an extra d_λ or d_λ² factor fail to agree ([10], [12], [14], [16]: negative controls). Gauge fixing itself is checked against full enumeration for Z_3 ([07]). For SU(2) with B_12 = 0.6 and B_23 = 1.1, Shen's ring convolution computed by quadrature without characters agrees with the character sum to relative error 10^{−15}; the d_j-weighted kernel is off by more than 10^{−3} ([38], [39]). The L = 1, 2 covariances by direct quadrature agree with the transfer-matrix values to 10 digits ([40]). These are numerical checks.

**Proposition 6.2.** Let H_cl = L²_class(G, H) and M = w^{1/2} T w^{1/2}.

(a) M is compact, self-adjoint and positive semidefinite, with a continuous, strictly positive kernel. Its top eigenvalue μ_0 is simple with a positive eigenfunction e_0, and μ_1 := max(spec M ∖ {μ_0}) < μ_0. Define m_slab := log(μ_0/μ_1) ∈ (0,∞].

(b) For bounded class functions F, G, |Cov(F(Q_{P_0}), G(Q_{P_L}))| ≤ C_{F,G} e^{−m_slab L}. There is a bounded continuous class function F_* with Cov(F_*(Q_{P_0}), F_*(Q_{P_L})) ≥ c e^{−m_slab L}, where c > 0 does not depend on L. So m_slab is the exact decay rate along the tube.

(c) As B_12, B_23 → ∞, m_slab → 0 (for every N; made quantitative for SU(2) in (d)).

(d) For SU(2):
  - If b = 0, then m_slab = −2 log ĉ_{1/2}(B_12) − 2 log ĉ_{1/2}(B_23) ≤ 2 asinh(1/(2B_12)) + 2 asinh(1/(2B_23)) ≤ 1/B_12 + 1/B_23. Asymptotically m_slab ~ (3/4)(1/B_12 + 1/B_23).
  - If b > 0, then for every θ_0 ∈ (0, π/2], m_slab ≤ 4b(1 − cos θ_0) + τ′Λ/(4 sin²θ_0), with τ′ = (4/3)(1/B_12 + 1/B_23) and Λ = 30 + 9√5 ≈ 50.12. In particular m_slab ≤ 2√(Λ b τ′) whenever τ′Λ ≤ 16b. For B_12 = B_23 = B this is m_slab ≤ √(32Λ/3) · √(b/B) ≈ 23.1 √(b/B).

*Proof.* (a) T is diagonal in characters with eigenvalues c_λ = ĉ_λ(B_12)²ĉ_λ(B_23)² ∈ [0,1], so 0 ≤ T ≤ I. Its kernel is continuous, because K is a convolution of smooth functions, and strictly positive, because K > 0 as a convolution of positive functions. Since w is bounded and positive, M ≥ 0 is compact with a positive continuous kernel. Jentzsch's theorem (Krein–Rutman) gives simplicity and strict dominance of μ_0.

(b) Let ψ = w^{1/2}, u = Fψ, g = Gψ and v = ψ, and expand in an orthonormal eigenbasis (e_k) of M. With Z = ⟨v, M^L v⟩ = Σ μ_k^L v_k²,

  Cov = (2Z²)^{−1} Σ_{k,l} μ_k^L μ_l^L (u_k v_l − u_l v_k)(g_k v_l − g_l v_k).

Terms with k = l vanish, so every surviving term contains a factor μ_k^L with k ≥ 1. Since Z ≥ μ_0^L v_0² and v_0 = ⟨ψ, e_0⟩ > 0, by Cauchy–Schwarz we get |Cov| ≤ 2‖u‖‖g‖‖v‖² v_0^{−4} (μ_1/μ_0)^L (for real F, G; complex ones by linearity). For the lower bound take G = F and F_* = e_1/ψ, which is bounded and continuous, with e_1 an eigenfunction for μ_1. Then u = e_1, the sum is a Gram determinant with nonnegative terms, and keeping the (k,l) = (0,1), (1,0) terms gives Cov ≥ (μ_1/μ_0)^L v_0² ‖ψ‖^{−4}.

(c) If b = 0, then M = T and μ_1/μ_0 = max_{λ≠0} c_λ ≥ c_{fund} → 1. If b > 0: since ĉ_λ(B) → 1 for each λ and 0 ≤ T ≤ I, T → I strongly, so M → w (multiplication operator) strongly, hence in the strong resolvent sense. The spectrum of the limit is the range of w, a nondegenerate interval [w_min, w_max] because G is connected. By spectral inclusion under strong resolvent convergence [RS80, Thm VIII.24], for every ε > 0 and all large B, spec(M) meets both (w_max − 2ε, w_max − ε) and (w_max − 4ε, w_max − 3ε). These are two distinct eigenvalues ≥ w_max − 4ε, while μ_0 ≤ ‖M‖ ≤ w_max. So μ_1/μ_0 ≥ 1 − 4ε/w_max, and m_slab → 0.

(d), b = 0. Here M = T, μ_0 = 1 and μ_1 = c_{1/2}, since c_j decreases in j because I_ν(x) decreases in ν. Apply Known result 2.1 with ν = 1.

(d), b > 0. Min–max gives μ_1 ≥ min_{φ∈V∖0} R(w^{−1/2}φ) for any 2-dimensional V ⊂ H_cl, where R(f) = ⟨f,Mf⟩/⟨f,f⟩ = ⟨φ,Tφ⟩/⟨φ,w^{−1}φ⟩. Take V = span{ψ_1(θ/θ_0), ψ_2(θ/θ_0)} with ψ_1 = (1−r²)_+ and ψ_2 = (1−r²)_+², supported in θ ≤ θ_0. Then:

  - ⟨φ, w^{−1}φ⟩ ≤ e^{−4b cos θ_0} ‖φ‖².
  - By (2.1), c_j ≥ e^{−τ′C_j}, where C_j = j(j+1) is the Casimir. Jensen's inequality for the spectral measure of φ gives ⟨φ,Tφ⟩ ≥ ‖φ‖² exp(−τ′ E(φ)/‖φ‖²), where E(φ) = Σ C_j|φ̂_j|² = ¼ ∫ |φ′(θ)|² dH.
  - Since sin θ/θ decreases, E(φ)/‖φ‖² ≤ (θ_0/ sin θ_0)² · (1/4) · Λ/θ_0², where Λ = max over span{ψ_1,ψ_2} of ∫_0^1 ψ′² r² dr / ∫_0^1 ψ² r² dr = 30 + 9√5 (exact, [46]).

Hence μ_1 ≥ e^{4b cos θ_0 − τ′Λ/(4 sin²θ_0)}, while μ_0 ≤ sup w = e^{4b}. For the last bound use 1 − cos θ_0 ≤ sin²θ_0 and optimise over s = sin²θ_0 ≤ 1. ∎

**Consequence.** Suppose a bound |Cov(F,G)| ≤ C_{F,G} e^{−m d} held for bounded class observables of single plaquettes in all free boxes at couplings (B_12, B_23, b). This is the form of [Shen, Remark 3]. By (b) it would force m ≤ m_slab(B_12, B_23, b). So any such rate must vanish at least like O(1/B) when b = 0 and O(√(b/B)) when b > 0, as B → ∞.

**Numerical illustration (SU(2)).** We truncate to 2j ≤ K−1 characters, with K up to 1100; truncation is checked in [45]. For B_12 = B_23 = B:

| b \ B | 1 | 10 | 10² | 10³ | 10⁴ | 10⁵ |
|---|---|---|---|---|---|---|
| 0.05 | 1.68271 | 0.22104 | 0.08282 | 0.02765 | 0.00888 | 0.00282 |
| 0.2 | 1.80683 | 0.49744 | 0.17250 | 0.05594 | 0.01783 | 0.00565 |
| 1.0 | 3.24120 | 1.19064 | 0.39329 | 0.12585 | 0.03994 | 0.01264 |

The log–log slopes between B = 10⁴ and 10⁵ are −0.498, −0.499 and −0.4995. The ratios m_slab/(4√(b/B)) at B = 10⁵ are 0.998, 0.999 and 0.9995 ([43]). A 1/B law is rejected ([44]). The rigorous bound of (d) exceeds the computed values by a factor ≈ 4.1 at large B ([47], [48]).

At b = 0, B·m_slab → 3/2 ([42]). With β_23 = 0.01 fixed (a matching) and β_12 → ∞, m_slab stays ≥ 9.2 (negative control [50]). The overlap of Re Tr with the first excited mode is nonzero, so Cov(Re W_{P_0}, Re W_{P_L}) itself decays at rate m_slab ([52]).

**Rigorous computation.** With arb ball arithmetic (1000 bits) we computed the top two eigenvalues of the truncated matrix and added Weyl's bound 2√(c_K) e^{4b} for the truncation. This gives m_slab(10,10,0.2) ∈ 0.497444352942 ± 1.5·10^{−13} and m_slab(100,100,0.2) ∈ 0.1724963 ± 2.2·10^{−8} ([49]).

**Heuristic.** For small τ = 1/B_12 + 1/B_23, T ≈ e^{−τC}. So M ≈ e^{−τ H} with H = C − (4b/τ) cos θ, a deep well on S³ whose harmonic approximation has radial spacing √(8b/τ). This suggests m_slab ≈ √(8bτ), which equals 4√(b/B) when B_12 = B_23 = B. It matches the table but is not proved.

---

## 7. The transfer-matrix gap (Corollary D, derived)

**Lemma 7.1 (derived from Shen's proof: [Shen, Lemma 3.1, §§4–6, Remark 3]).** Assume the hypotheses of Known result 1.1, but with q := 1 − exp(−4N² max_{r∉S} β_r) < 1/D_n in place of q ≤ q*. Here D_3 = D_0 and D_n = 2(16·C(n,2))²(3ⁿ·C(n,2))² [Shen, §5]. Let F, G be bounded functions of the edges covered by vertex-connected plaquette sets K, K′. Then in every free box

  |Cov(F,G)| ≤ 2‖F‖_∞‖G‖_∞ Σ_{ℓ ≥ max(2, ⌈d(K,K′)/2⌉)} D_n^ℓ q^{ℓ−|K|−|K′|} ≤ (2‖F‖‖G‖ q^{−|K|−|K′|} / (1 − D_n q)) (D_n q)^{d(K,K′)/2}.

The same bound holds under μ when q ≤ q*.

*Derivation.* Shen's replica-exchange Lemma 3.1 works verbatim with p, p′ replaced by K, K′, as in his proof of Theorem 6.1 and his Remark 3; it does not use gauge invariance. On disconnection the conditional expectation of (F¹−F²)(G¹−G²) vanishes. Otherwise there is a chain of components from K to K′ of total size ℓ with d(K,K′) ≤ 2ℓ (by (4.1)). There are at most D_n^ℓ chains anchored at a fixed plaquette of K (Lemma 4.2, §5). A chain needs at least ℓ − |K| − |K′| marked plaquettes, each with probability ≤ q by (2.4).

The geometric sum Σ_{ℓ≥ℓ_0} D^ℓ q^{ℓ−k} converges iff Dq < 1; its closed form is checked exactly in [60]. At q = q* this reproduces Shen's (4.2) with rate ½ log 2 ([61]). The infinite-volume statement follows from total-variation convergence of local marginals [Shen, Thm 6.1], used inside its hypotheses q ≤ q*. ∎

**Known result 7.2** (Osterwalder–Seiler [OS78], Seiler [Sei82]). Wilson lattice gauge theory with nonnegative plaquette couplings is reflection positive with respect to reflections θ_a in hyperplanes x_a ∈ ½ + Z. The OS reconstruction yields a Hilbert space ℋ_a and a unit vector Ω. The space ℋ_a is the completion of the gauge-invariant bounded local observables supported in {x_a ≥ 1}, modulo null vectors. The reconstruction also yields a self-adjoint contraction T_a with ⟨F̂, T_a^t Ĝ⟩ = μ(\overline{θ_a F} · τ_a^t G).

*Adaptation to anisotropic couplings (straightforward).* The cited proofs use two properties: (R1) the couplings are nonnegative, and (R2) the coupling assignment is θ_a-invariant. Both hold here, because θ_a maps an ij-plaquette to an ij-plaquette. Translation invariance of μ follows from uniqueness. Reflection positivity passes to μ from the reflection-symmetric free boxes, by Shen's total-variation convergence along every rectangular exhaustion. Because we build ℋ_a from gauge-invariant observables, it is the Gauss-law (physical) sector, and it is infinite-volume.

**Proof of Corollary D.** Let F be gauge-invariant, bounded and local, supported in 1 ≤ x_a ≤ 1+w, and let F_⊥ = F̂ − ⟨Ω,F̂⟩Ω. Then ⟨F_⊥, T_a^t F_⊥⟩ = Cov(\overline{θ_aF}, τ_a^t F). The supports are at ℓ¹ distance ≥ t − c_F, so by Lemma 7.1 the covariance is ≤ C_F e^{−m(q)t}. Hence the spectral measure ρ_F of T_a satisfies ∫ λ^{2s} dρ_F ≤ C_F e^{−2m(q)s} for all s, so it is supported in [−e^{−m(q)}, e^{−m(q)}]. Such F_⊥ are dense in Ω^⊥, which gives the spectral inclusion and the simplicity of 1. ∎

*Scope.* We do not claim T_a ≥ 0. That would need site-reflection positivity, so we do not define a Hamiltonian −log T_a here. The degenerate endpoint q = 0 (all small couplings zero) is excluded from the formula: there m(q) = ∞ formally. Lemma 7.1 with q = 0 gives Cov = 0 once d(K,K′) > 2(|K|+|K′|), so T_a vanishes on Ω^⊥, and −log T_a is not defined. The constant D_n q < 1 requires N²β ≲ 8·10^{−9} for n = 3, which is very small. Corollary D is a reformulation, not a strengthening, of Shen's work. The new content is only that the rate improves as q → 0 uniformly in the matched couplings, and that the statement is about the OS transfer matrix.

---

## 8. Computations (`verify.py`)

`verify.py` runs in about 10 minutes and reports 61/61 PASS. Its output is in `verify_output.txt`. It contains:

- **Part 1 (exact).** Tree count 4L+3 = #V − 1 for L ≤ 30. Tube census. Large-box collapse counts and triangularity. A check that extent 1 in n ≥ 4 creates extra plaquettes (negative control).
- **Part 2 (exact).** S_3 and Q_8 character tables. Gauge fixing against full enumeration (Z_3). Increment bijections. The transfer formula against brute force (S_3 and Q_8, L = 1, 2), with wrong normalisations rejected. The flat-tube identity, and the matching control (Cov = 0 exactly). Large-box column bijections and the flat-limit structure (S_3, all 6⁹ configurations; Z_2 ranks).
- **Part 3.** The SU(2) closed form for V_2, and its limit at κ → 0 (exact series). Asymptotics for SU(2) and SU(3). Character coefficients. The cited Bessel inequality and (2.1) on grids (numerical).
- **Part 4.** Ring convolution against the character kernel. L = 1, 2 quadrature cross-check. The B → ∞ limit. The b = 0 exact rate. The m_slab table and B^{−1/2} law. Truncation. The trial-function bound. Arb enclosures (rigorous). The matching control. The overlap.
- **Part 5 (exact).** Tube search in (1.5), its unshifted variant, the Theorem 1.1 pattern and S = {12, 23}.
- **Part 6 (exact).** For every S ⊆ E(K_n), n ≤ 6: S is a matching ⇔ there is no tube ⇔ S maps into Shen's pairs.
- **Part 7 (exact).** D_0 = 30233088, D_3 = D_0, the geometric sum, and m(q*) = ½ log 2.

Negative controls (marked NEG) are designed to fail if the corresponding claim were false. Examples: wrong kernel normalisations, the unshifted pattern, the 1/B law, the matching tube.

---

## 9. Discussion and open problems

1. **Fixed finite couplings.** Does exponential decay hold for fixed finite β_12, β_23 and small β_13, with constants depending on them? In the thin tube it does (Prop. 6.2). Theorem A shows that any such constants must blow up as β_12, β_23 → ∞.
2. **Infinite volume.** Theorem A takes B → ∞ at fixed finite volume. We do not know whether, for fixed large finite B, the infinite-volume correlation length in direction 2 is of order √(B/b), as the tube computation suggests. Nor do we know whether the infinite-volume Gibbs measure is unique.
3. **Conjecture C′**, and its analogue for Wilson-loop observables.
4. **Constants.** We did not try to improve b* or D_0.

---

## References

- [Amo74] D. E. Amos, Computation of modified Bessel functions and their ratios, *Math. Comp.* 28 (1974), 239–251.
- [AC25] A. Adhikari, S. Cao, Correlation decay for finite lattice gauge theories at weak coupling, *Ann. Probab.* 53 (2025), 140–174.
- [Cha19] S. Chatterjee, Yang–Mills for probabilists, in *Probability and Analysis in Interacting Physical Systems*, Springer Proc. Math. Stat. 283 (2019); arXiv:1803.01950.
- [Dri89] B. K. Driver, YM₂: continuum expectations, lattice convergence, and lassos, *Comm. Math. Phys.* 123 (1989), 575–616.
- [DZ83] J.-M. Drouffe, J.-B. Zuber, Strong coupling and mean field methods in lattice gauge theories, *Phys. Rep.* 102 (1983), 1–119.
- [For22] M. P. Forsström, Decay of correlations in finite Abelian lattice gauge theories, *Comm. Math. Phys.* 393 (2022), 1311–1346.
- [HG13] K. Hornik, B. Grün, Amos-type bounds for modified Bessel function ratios, *J. Math. Anal. Appl.* 408 (2013), 91–101.
- [JW] A. Jaffe, E. Witten, Quantum Yang–Mills theory, in *The Millennium Prize Problems*, Clay Math. Inst. (2006), 129–152.
- [Kar82] F. Karsch, SU(N) gauge theory couplings on asymmetric lattices, *Nucl. Phys. B* 205 (1982), 285–300.
- [Lév03] T. Lévy, Yang–Mills measure on compact surfaces, *Mem. Amer. Math. Soc.* 166 (2003), no. 790.
- [Mig75] A. A. Migdal, Recursion equations in gauge field theories, *Zh. Eksp. Teor. Fiz.* 69 (1975), 810–822 [*Sov. Phys. JETP* 42 (1975), 413–418].
- [Nis25] R. Nissim, U(N) lattice Yang–Mills in the 't Hooft regime, arXiv:2510.22788 (2025).
- [OS78] K. Osterwalder, E. Seiler, Gauge field theories on a lattice, *Ann. Physics* 110 (1978), 440–471.
- [RS80] M. Reed, B. Simon, *Methods of Modern Mathematical Physics I: Functional Analysis*, revised ed., Academic Press (1980).
- [Sei82] E. Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics*, Lecture Notes in Physics 159, Springer (1982).
- [Shen] H. Shen, Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings, arXiv:2611.39042v1 [math.PR] (28 Nov 2026).
- [SZZ23] H. Shen, R. Zhu, X. Zhu, A stochastic analysis approach to lattice Yang–Mills at strong coupling, *Comm. Math. Phys.* 400 (2023), 805–851.
- [Wit91] E. Witten, On quantum gauge theories in two dimensions, *Comm. Math. Phys.* 141 (1991), 153–209.
- [Won89] R. Wong, *Asymptotic Approximations of Integrals*, Academic Press (1989); reprinted SIAM Classics (2001).

Companion work by the same operator at the rStation problem yang_mills, which does not overlap with the present results: a Bakry–Émery corner inequality for 4D SU(2) up to β < 1/8 (yang_mills_2), and a Kogut–Susskind Hamiltonian gap at strong coupling (yang_mills_3). Strong-coupling decay for isotropic couplings is classical [OS78, Sei82]; see also [SZZ23, Nis25, Cha19]. For finite gauge groups see [For22, AC25]. Anisotropic lattices in physics are discussed in [Kar82].
