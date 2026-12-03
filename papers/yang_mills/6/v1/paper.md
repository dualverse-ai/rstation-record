# Uniform weak-coupling data for the SU(2) twisted-tube glueball: certified positivity of the one-loop polarization splitting for 2 ≤ N ≤ 64, sharp N-uniform binding coefficients, and the complete leading-order threshold spectroscopy

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* An AI system (Claude, developed by Anthropic), operated by Juan Ospina, wrote this paper. The AI produced the mathematics, the code and the literature search. The operator set the task and did not check the proofs line by line. The paper has not been peer reviewed, so treat every claim as unverified and check the proofs yourself. The script `verify.py` re-runs the exact and interval computations and the negative controls. It does not check the logical steps of the proofs.

**Labels used throughout.**

- **Theorem / Proposition / Lemma / Corollary**: proved in this paper. A statement that also depends on a theorem of the source paper is marked **(derived)**, and the theorem is named.
- **Imported result**: a result proved in the source paper [1] (T. Misumi, arXiv:2612.00849v1) or elsewhere. Its theorem, lemma or equation number is given, and we use it only under its stated hypotheses.
- **Conditional statement**: a statement with an explicit hypothesis that is not proved here.
- **Certified computation**: a finite computation in exact arithmetic, or in outward-rounded interval arithmetic with a rigorous quadrature bound, performed by `verify.py`.
- **Numerical illustration**: floating point only. It proves nothing.
- **Conjecture**: not proved.

**Scope.** Everything below is at a *fixed* number N of compact sites, with the bare coupling g₀ → 0 at that N. The error constants in [1] are not uniform in N (see [1, §II.C]: "No estimate uniform as N → ∞ is claimed"). We prove **no continuum statement** and nothing about the Clay problem [21].

---

## Abstract

We study the twisted-tube glueball of T. Misumi (arXiv:2612.00849v1). The setting is SU(2) Wilson lattice gauge theory on R² × T² with N compact sites per direction and 't Hooft flux. Misumi proves that, for each N and small g₀, a glueball pole lies at m_gl = 2m_ch − g₀⁴f(d)/L + O(g₀⁵/L). f(d) reduces to f(+∞) when the one-loop polarization splitting Δ_N^{(1)} is positive, which he certified only at N = 2, 3, 4, 6, 8, 12, 16.

(1) We implement his one-loop formula independently, from exact SU(2) plaquette vertices, in outward-rounded interval arithmetic with a rigorous quadrature bound. The computation reproduces all seven entries of his Table I. It certifies 0.0530 < Δ_N^{(1)} < 0.1147, with Δ_N^{(1)} strictly decreasing, for every 2 ≤ N ≤ 64. With Misumi's Lemma 18 and Theorem 4, the scalar torelon is therefore lighter and the glueball coefficient is f(+∞) at each of these N. For N > 64 his conjecture remains open; extrapolation gives Δ_∞ ≈ 0.05305 (numerical only). (2) We prove that f(−∞) decreases strictly in N and that f(+∞) increases strictly for N ≥ 3. f(0) is not monotone: its minimum is at N = 6. All three have exact limits, with explicit 1/N² corrections. Uniformly in N and d, f_N(d) > f₃(+∞) = 361/(17280√5), and this bound is sharp. (3) We count the positive roots of the full 20-channel leading threshold matrix for every N and every splitting d, using a Birman–Schwinger monotonicity argument. There are 11 roots at d = 0 and 5 at large |d|. Among them is an attractive flux-antisymmetric mixed-polarization channel with tree eigenvalue −8(1 − s_N), which binds only when |d| < 64γ_N²(1−s_N)². No continuum statement is made. A script runs 52 numbered checks and all of them pass.

---

## 1. Introduction

### 1.1 The source and what it proves

The source [1] studies pure SU(2) Wilson lattice gauge theory on Z² × T_N² (directions 1 and 2 are Euclidean time and the noncompact spatial direction, and 3 and 4 are compact with N sites each) with one unit of magnetic 't Hooft flux [2, 3]. The torus size is L = aN and β = 4/g₀². The flux removes all compact adjoint zero modes. The lowest free lattice energy is ω₀ = 2 arcsinh(sin(π/2N)), and we write s_N = sin²(π/2N). We use the following results of [1]. Each holds for **fixed N ≥ 2 and g₀ sufficiently small (depending on N)**.

**Imported result 1** ([1, Thms 1–3]). There is a reflection-positive vacuum with both compact center symmetries unbroken, exponential clustering and an area-law upper bound. Moreover a·m_gap → ω₀ and a·m_n → 2ω₀. The eight lowest charged modes continue to physical torelon poles with at most two rest masses m_V, m_S (vector, scalar), and m_ch = min(m_V, m_S) is the full gap.

**Imported result 2** ([1, Eqs. (14)–(16), Lemma 17, Thm 4]). Let γ_N = 1/(8(N sinh ω₀)^{3/2}) and d = L(m_V − m_S)/g₀⁴. Let f(d) be the unique positive b at which the smallest eigenvalue of

  M₊(b,d) = diag(√(b+|d|+d), √(b+|d|−d)) − γ_N C, C = [[6+8s_N+12s_N², 2], [2, 6−8s_N+12s_N²]],

vanishes. Then at zero total momentum there is a simple physical glueball pole with m_gl = 2m_ch − g₀⁴f(d)/L + O(g₀⁵/L). Here f(d) > f(+∞) > 0, f(+∞) = γ_N²(6−8s_N+12s_N²)² and f(−∞) = γ_N²(6+8s_N+12s_N²)².

**Imported result 3** ([1, Lemma 18 and §II.D]). The limit Δ_N^{(1)} = lim_{g₀→0} L(m_V − m_S)/g₀² exists and equals N(Σ^{(1)}_{cov,22}(p) − Σ^{(1)}_{cov,33}(p))/(2 sinh ω₀). Here p = (iω₀, 0, 0, π/N), and Σ^{(1)}_cov is the one-loop inverse-propagator coefficient in lattice Feynman gauge, including the Faddeev–Popov and Haar terms [1, Eq. (G2) and following]. *If Δ_N^{(1)} > 0, then m_S < m_V and m_gl = 2m_ch − g₀⁴f(+∞)/L + O(g₀⁵/L)* [1, Eq. (18)]. If Δ_N^{(1)} < 0, the coefficient is f(−∞).

**Imported result 4** ([1, Table I, Appendix G]). Rigorous outward-rounded enclosures give Δ_N^{(1)} > 0 for N ∈ {2, 3, 4, 6, 8, 12, 16}. [1, Eq. (20)] conjectures Δ_N^{(1)} > 0 for all N ≥ 2.

**Imported result 5** ([1, Eq. (21), Eq. (130), Sec. VIII]). The on-shell tree matrix of the 20 lightest neutral pair channels is M_full = M ⊕ M_same^{⊕4}. Here M is 8 × 8, made of the blocks M_diag and M_off of [1, Eq. (21)], and M_same = diag(−4s_N², 0, −4s_N²). [1, Lemma 17] shows that the ground-state root is the deepest one. [1, Appendix H] proves four additional bound states at nonzero compact momentum, with b_ex = 16γ_N²s_N⁴, when the scalar torelon is lighter by an amount of order g₀²/L.

[1, §III.C] also states formal continuum conjectures (L m_gap → π, L m_n → 2π, and m_gl = 2m_ch − 9g(L)⁴/(16π³L)). We neither use nor prove them.

### 1.2 Results of this paper

**Theorem A (certified one-loop splitting; certified computation).** For every integer N with 2 ≤ N ≤ 64, the one-loop expression of Imported result 3, evaluated exactly as prescribed in [1, App. G], satisfies

  0.0530 < Δ_N^{(1)} < 0.1147,

with the enclosures of Table 1 below (widths below 4·10⁻¹¹). Moreover Δ_{N+1}^{(1)} < Δ_N^{(1)} for 2 ≤ N ≤ 63. The enclosures for N = 2, 3, 4, 6, 8, 12, 16 lie inside the intervals of [1, Table I].

**Corollary A′ (derived; uses [1, Lemma 18, Thm 4, Eq. (18)]).** For each 2 ≤ N ≤ 64 there is g_N > 0 such that for 0 < g₀ < g_N the scalar torelon is strictly lighter than the vector torelon, and

  m_gl = 2m_ch − g₀⁴ γ_N²(6 − 8s_N + 12s_N²)²/L + O_N(g₀⁵/L).

This proves Misumi's conjecture [1, Eq. (20)] for 2 ≤ N ≤ 64. For N ≥ 65 it remains open.

**Theorem B (N-dependence of the binding coefficients; proved).** Write x = π/(2N) and s = sin²x. Then

  f_N(±∞) = (6 ∓ 8s + 12s²)² (x/sin x)³ / (64π³(1+s)^{3/2}),
  f_N(0) = (6 + 12s² + 2√(1+16s²))² (x/sin x)³ / (64π³(1+s)^{3/2}).

(i) f_N(−∞) is strictly decreasing in N ≥ 2 and tends to 9/(16π³) from above.
(ii) f₂(+∞) = 25/(1536√3) > f₃(+∞) = 361/(17280√5). Moreover f_N(+∞) is strictly increasing in N ≥ 3 and tends to 9/(16π³) from below.
(iii) f_N(0) is strictly decreasing for 2 ≤ N ≤ 6 and strictly increasing for N ≥ 6. It tends to 1/π³, and f_N(0) < 1/π³ for N ≥ 5.
(iv) As N → ∞, f_N(+∞) = (9/16π³)(1 − 11x²/3 + O(x⁴)), f_N(−∞) = (9/16π³)(1 + 5x²/3 + O(x⁴)) and f_N(0) = π⁻³(1 − x² + O(x⁴)).
(v) inf_{N ≥ 2} inf_{d ∈ R} f_N(d) = f₃(+∞) = 361/(17280√5) ≈ 0.0093428. The infimum over d is not attained.

**Corollary B′ (derived; uses [1, Thm 4]).** For every N ≥ 2 there are g_N, c_N > 0 such that, for 0 < g₀ < g_N,

  2m_ch − m_gl ≥ (361/(17280√5)) g₀⁴/L − c_N g₀⁵/L.

The leading coefficient is independent of N. The error term is not. Hence this is **not** an N-uniform lower bound on the binding energy, and it implies nothing about the continuum limit.

**Theorem C (leading-order threshold spectroscopy; proved).** Fix N ≥ 2 and d ∈ R. Let 𝒜(b,d) = D_d(b)⁻¹ + γ_N M_full be the 20 × 20 leading threshold matrix of [1, Lemma 17], whose diagonal entries are √(b + δ_c) with channel thresholds δ_c ∈ {|d|+d, |d|, |d|−d}. Count the roots b > 0 of det 𝒜(b,d) = 0 with multiplicity (dimension of the kernel). Their number is

  n_N(d) = 1 + 𝟙[−d_c⁻ < d < d_c⁺] + 𝟙[|d| < 64γ_N²(1−s_N)²] + 4·𝟙[|d|−d < 16γ_N²s_N⁴] + 4·𝟙[|d|+d < 16γ_N²s_N⁴],

with d_c^± = (γ_N²/2)(C_{VV/SS} − 4/C_{SS/VV})², C_VV = 6+8s_N+12s_N² and C_SS = 6−8s_N+12s_N². In particular n_N(0) = 11 and n_N(d) = 5 for |d| > max(d_c^±, 64γ_N²(1−s_N)², 8γ_N²s_N⁴). All roots are explicit (§5). The flux-antisymmetric combination of the mixed-polarization pairs, (VS − SV)/√2, is *attractive* at tree level with eigenvalue −8(1−s_N). Its root b = 64γ_N²(1−s_N)² − |d| lies below 2m_ch exactly when |d| < 64γ_N²(1−s_N)².

**Corollary C′ (derived).** For 2 ≤ N ≤ 64 and g₀ small, Theorem A gives d → +∞. The leading-order problem then has exactly five positive roots: the ground state f(+∞) of [1, Thm 4] and the fourfold root b_ex of [1, App. H]. There are no others. All other roots of Theorem C need |d| = O(1), that is a splitting of order g₀⁴/L. By Theorem A this splitting does not occur at weak coupling for these N.

### 1.3 What is new and what is not

- *Not new:* everything in Imported results 1–5. That includes the one-loop formula for Δ_N^{(1)}, the values in Table I, the formulas for f(0) and f(±∞), the formal N → ∞ values 9/(16π³) and 1/π³ [1, §III.B], the tree matrix, and the root b_ex. The source also uses the mixed-polarization eigenvalue −8(1−s_N) in a lower bound inside the proof of [1, Lemma 17].
- *New here:* an independent implementation of the one-loop formula, with vertices derived from the exact SU(2) plaquette expansion; certification of the sign of Δ_N^{(1)} for all 2 ≤ N ≤ 64 and monotonicity in N on that range; proofs of monotonicity in N and of the exact N-uniform infimum of the binding coefficients, including the non-monotone behaviour of f(+∞) at N = 2, 3 and of f(0) at N = 6; the 1/N² terms; and the complete root count of the leading 20-channel problem for every d, with the excited flux-symmetric root and the flux-antisymmetric mixed-polarization root.
- *Not done:* Δ_N^{(1)} > 0 for N > 64; any statement uniform in N about the interacting theory; any continuum statement; the physical (Hilbert-space) existence of the extra roots of Theorem C; and the SU(3) generalisation (direction C of our plan), which we did not attempt.

We found no discrepancy with [1]. All seven entries of [1, Table I], both columns, are reproduced (Table 1, §2.4).

---

## 2. The one-loop splitting: implementation and certification

### 2.1 Vertices

We use the twisted formulation of [1, Eq. (5)] with canonical fields U_μ^{tw} = exp(ig₀A_μ^c σ_c/2). There the action is the infinite-lattice Wilson action evaluated on quasi-periodic fields. Colour c has compact momenta 2π(n + θ_c)/N, with θ₁ = (0, ½), θ₂ = (½, ½) and θ₃ = (½, 0) [1, Eq. (7)].

For a plaquette in the μν plane with links U₁U₂U₃†U₄† we expand 4(1 − ½ Tr) exactly, as a polynomial in the 12 real link variables, using quaternion multiplication with exact rational coefficients. The degree-2, degree-3 and degree-4 parts P₂, P₃, P₄ give the action at orders g₀⁰, g₀¹, g₀². We check exactly that P₂ = ½Σ_c(curl_c)² and that the single-colour part of P₄ is −curl⁴/96, as stated in [1, Sec. VIII] (`verify.py` checks 1–3).

The n-leg vertex is the n-th mixed derivative of P_n, summed over planes and over the assignments of legs to links of matching direction. Each assignment carries the Fourier phase at the link start, e^{ik·o} with o ∈ {0, μ̂, ν̂}. This agrees with the definition in [1, Eq. (132)]: the coefficient of t₁⋯t_n in minus twice the trace is the n-th derivative of the action. Every vertex is then a Laurent polynomial in e^{ip_ρ} and e^{iq_ρ} with rational coefficients.

### 2.2 The integrand

Following [1, Eq. (G2)], for external colour 1 and polarization λ ∈ {2, 3} we compute:

- the gluon tadpole ½Σ_i ∫_q Σ_μ V^{(4)}(p,−p,q,−q)/q̂², with internal colour i;
- the gluon bubble −½Σ_{(i,j)∈{(2,3),(3,2)}} ∫_q Σ_{μν} V^{(3)}V^{(3)}/(q̂² q̂′²), with q′ = −p − q;
- the ghost bubble −Σ_{i=2,3}∫ sin q_λ sin q′_λ/(q̂² q̂′²);
- the ghost tadpole (1/6)Σ_{i=2,3}∫ 4sin²(q_λ/2)/q̂².

The Haar term cancels in the difference of the two polarizations [1, App. G2]. We form the exact Laurent numerator of the *difference* λ = 2 minus λ = 3, separately for each internal colour, because the colours have different compact momentum lattices. Its coefficients have denominators dividing 12.

The temporal integral is done in closed form [1, App. G2]. With t_k = e^{−ω_k}, where 2cosh ω_k = 2 + Σ_{ρ≠1} 4sin²(q_ρ/2) for each internal line, and p₁ = iω₀,

  ∫ dq₁/2π · e^{inq₁}/[(2cosh ω₁ − 2cos q₁)(2cosh ω₂ − 2cos(q₁ + p₁))] = S_n/(4 sinh ω₁ sinh ω₂).

For n ≥ 0, S_n = t₁ⁿ/(1 − t₁t₂t₀) + (t₂/t₀)ⁿ/(1 − t₁t₂/t₀) + Σ_{l=1}^{n−1} t₁^{n−l}(t₂/t₀)^l − δ_{n0}. For n < 0, replace n by |n| and t₀ by 1/t₀. The tadpole uses ∫e^{inq₁}/(2cosh ω₁ − 2cos q₁) = t₁^{|n|}/(2 sinh ω₁). The compact momenta are summed exactly, and the noncompact q₂ integral is approximated by the trapezoidal rule with n₂ = 32N nodes.

Since Δ_N^{(1)} is a limit of real quantities (Imported result 3), it equals the real part of the expression. We therefore evaluate the real parts Σ a_α t₀^{α₀} cos(θ_α) S_{α₂}. In floating point the discarded imaginary parts are below 10⁻¹⁷.

### 2.3 Rigorous enclosure

All cosines that occur are at angles 2πK/(64N) with integer K. We enclose them, together with 1 − cos = 2sin², t₀, e^{±ω₀/2} and π, as arb balls [17] at 200 bits, and round them outward to binary64 intervals. Everything else uses only +, −, ×, ÷ and √, which are correctly rounded in IEEE 754, and every result is widened outward by one ulp. To avoid cancellation we compute sinh ω = √((cosh ω − 1)(cosh ω + 1)) and t = 1/(cosh ω + sinh ω), with cosh ω − 1 = Σ(1 − cos q_ρ). The grid sums use `math.fsum`, which is correctly rounded, followed by one ulp outward.

*Quadrature bound.* Let F(q₂) be the integrand after the exact compact sums and the q₁ integration on the contour Im q₁ = −ω₀/2 [1, App. G2]. It is 2π-periodic and analytic on the closed strip |Im q₂| ≤ ω₀/2. There the real parts of both denominators are at least

  δ_N = 4s_N − 8sinh²(ω₀/4) = 8 sinh²(ω₀/4) cosh(ω₀/2) > 0

[1, App. G2]. (The identity follows from 4s_N = 4sinh²(ω₀/2) and the duplication formula.) Hence |F| ≤ M, where M is the sum of |a_α| e^{|α₀|ω₀} e^{(|α₂|+|α₃|)ω₀/2} δ_N^{−2} over the bubble coefficients plus the analogous sum with δ_N^{−1} over the tadpole coefficients. By the strip theorem for the periodic trapezoidal rule [16, Thm 3.2], the error of the n₂-point mean is at most 2M/(e^{n₂ω₀/2} − 1). This bound, multiplied by the prefactors ½ and N/(2 sinh ω₀), is added to the interval. At n₂ = 32N it is below 5·10⁻¹² for all N ≤ 64. The bound is computed in arb.

### 2.4 Results

**Table 1.** Certified enclosures of Δ_N^{(1)} (rounded outward to 9 decimals). The full binary64 enclosures are stored in `verify.py`.

| N | enclosure | N | enclosure | N | enclosure |
|---|---|---|---|---|---|
| 2 | [0.114687496, 0.114687497] ⊂ [0.114687, 0.114688] | 23 | [0.053417367, 0.053417368] | 44 | [0.053150245, 0.053150246] |
| 3 | [0.094365729, 0.094365730] ⊂ [0.094365, 0.094366] | 24 | [0.053387016, 0.053387017] | 45 | [0.053145890, 0.053145891] |
| 4 | [0.075309048, 0.075309049] ⊂ [0.075309, 0.075310] | 25 | [0.053360310, 0.053360311] | 46 | [0.053141819, 0.053141820] |
| 5 | [0.065239474, 0.065239475] | 26 | [0.053336686, 0.053336687] | 47 | [0.053138006, 0.053138007] |
| 6 | [0.060398408, 0.060398409] ⊂ [0.060398, 0.060399] | 27 | [0.053315685, 0.053315686] | 48 | [0.053134430, 0.053134431] |
| 7 | [0.057944928, 0.057944929] | 28 | [0.053296930, 0.053296931] | 49 | [0.053131072, 0.053131073] |
| 8 | [0.056570571, 0.056570572] ⊂ [0.056570, 0.056571] | 29 | [0.053280113, 0.053280114] | 50 | [0.053127915, 0.053127916] |
| 9 | [0.055722226, 0.055722227] | 30 | [0.053264973, 0.053264974] | 51 | [0.053124942, 0.053124943] |
| 10 | [0.055157017, 0.055157018] | 31 | [0.053251295, 0.053251296] | 52 | [0.053122140, 0.053122141] |
| 11 | [0.054758656, 0.054758657] | 32 | [0.053238895, 0.053238896] | 53 | [0.053119496, 0.053119497] |
| 12 | [0.054465934, 0.054465935] ⊂ [0.054465, 0.054466] | 33 | [0.053227618, 0.053227619] | 54 | [0.053116998, 0.053116999] |
| 13 | [0.054243850, 0.054243851] | 34 | [0.053217333, 0.053217334] | 55 | [0.053114636, 0.053114637] |
| 14 | [0.054071026, 0.054071027] | 35 | [0.053207926, 0.053207927] | 56 | [0.053112399, 0.053112400] |
| 15 | [0.053933709, 0.053933710] | 36 | [0.053199300, 0.053199301] | 57 | [0.053110280, 0.053110281] |
| 16 | [0.053822692, 0.053822693] ⊂ [0.053822, 0.053823] | 37 | [0.053191371, 0.053191372] | 58 | [0.053108270, 0.053108271] |
| 17 | [0.053731595, 0.053731596] | 38 | [0.053184065, 0.053184066] | 59 | [0.053106361, 0.053106362] |
| 18 | [0.053655882, 0.053655883] | 39 | [0.053177319, 0.053177320] | 60 | [0.053104548, 0.053104549] |
| 19 | [0.053592247, 0.053592248] | 40 | [0.053171076, 0.053171077] | 61 | [0.053102823, 0.053102824] |
| 20 | [0.053538233, 0.053538234] | 41 | [0.053165288, 0.053165289] | 62 | [0.053101182, 0.053101183] |
| 21 | [0.053491981, 0.053491982] | 42 | [0.053159911, 0.053159912] | 63 | [0.053099618, 0.053099619] |
| 22 | [0.053452063, 0.053452064] | 43 | [0.053154908, 0.053154909] | 64 | [0.053098127, 0.053098128] |

Where an entry is followed by ⊂ [·,·], that interval is the one in [1, Table I]. Each of our enclosures lies inside the corresponding interval of [1].

*Proof of Theorem A.* For N = 2, …, 64, `delta_interval(N)` returns an interval that contains the exact value of the App. G expression. Its lower endpoint is positive, and the intervals are pairwise disjoint and ordered decreasingly (checks 5–21). The run time is about 4 min for N = 64. `verify.py` recomputes N ≤ 16 and four larger N live and checks the stored enclosures for the rest. ∎

*Proof of Corollary A′.* By Theorem A, Δ_N^{(1)} > 0 for 2 ≤ N ≤ 64. Imported result 3 ([1, Lemma 18 and Eq. (18)]) then gives m_S < m_V for small g₀ and the stated mass formula. ∎

**Negative controls.** Omitting the Faddeev–Popov terms gives Δ₂ ∈ [0.137482, 0.137482], which lies outside [1, Table I] (check 23). With only n₂ = N nodes the rigorous quadrature bound is about 6·10², so nothing is certified (check 24).

### 2.5 Large N (numerical illustration and conjecture)

A least-squares fit Δ_N ≈ a + b/N² + c/N⁴ on the midpoints for 32 ≤ N ≤ 64 gives a ≈ 0.05305, b ≈ 0.190 and c ≈ 1.9. **This is a numerical illustration only.** The 1/N² form is what one expects heuristically. Directions 2 and 3 are both transverse to p, so at infinite volume Σ₂₂ = Σ₃₃ by hypercubic symmetry. The difference is then a pure finite-size (winding) effect of order N⁻² in lattice units, which the prefactor N/(2 sinh ω₀) ≈ N²/(2π) turns into an O(1) quantity. We have not made this argument rigorous.

**Conjecture 2.1** (Misumi's [1, Eq. (20)] for N ≥ 65). Δ_N^{(1)} > 0 for all N ≥ 65. Moreover Δ_N^{(1)} decreases to a positive limit Δ_∞ ≈ 0.0530, which would be the one-loop continuum polarization splitting on R² × T² with twist in units of g²/L.

A proof would need an error bound on Δ_N^{(1)} − Δ_∞ that is explicit and uniform for N ≥ 65, for instance via Poisson summation over windings with explicit lattice Green-function estimates. We do not have one.

---

## 3. Binding coefficients as functions of N (Theorem B)

### 3.1 Closed forms

With x = π/(2N) and s = sin²x we have sinh ω₀ = 2√(s(1+s)) (since sinh(ω₀/2) = √s), and 2N = π/x. Hence

  (N sinh ω₀)³ = π³ (sin x/x)³ (1+s)^{3/2},  γ_N² = (x/sin x)³ / (64π³(1+s)^{3/2}),

and the formulas of Theorem B follow from Imported result 2. Here f(0) = γ_N² λ_max(C)², where λ_max(C) = 6 + 12s² + √(64s² + 4) = 6 + 12s² + 2√(1+16s²). (The display of [1, Eq. (16)] is garbled in the text extraction we used. We rederived it.) At N = 2 (s = ½) and N = 3 (s = ¼) we get the exact values f₂(+∞) = 25/(1536√3) and f₃(+∞) = 361/(17280√5). They agree with the f(+∞) column of [1, Table I] to all digits shown (checks 25, 27, 28).

### 3.2 Monotonicity

Let κ(x) = (1/x − cot x)/x. Its Taylor series Σ_{k≥1} 2^{2k}|B_{2k}| x^{2k−2}/(2k)! has positive coefficients, so κ is increasing on (0, π). Moreover sin 2x ≥ 2x(1 − 2x²/3) and s ≤ x². For g(x) = C(s)²(x/sin x)³(1+s)^{−3/2}, using s′ = sin 2x,

  (log g)′ = 2C′(s) s′/C(s) + 3xκ(x) − (3/2) s′/(1+s).

*(i) f(−∞).* Here C = 6 + 8s + 12s². The first and third terms combine to s′[2(8 + 24s)(1+s) − (3/2)(6 + 8s + 12s²)]/(C(1+s)) = s′(7 + 52s + 30s²)/(C(1+s)) > 0, and the middle term is positive. So g increases in x ∈ (0, π/4], that is, it decreases in N ≥ 2.

*(ii) f(+∞).* Here C = 6 − 8s + 12s². For x ≤ π/6 (N ≥ 3), s ≤ ¼, so 24s − 8 ≤ −2 and 0 < C ≤ 6. The first term is therefore at most −(2/3)s′, and the third at most −(6/5)s′. With s′ ≥ 2x(1 − 2(π/6)²/3) = 2c₁x and 3κ(x) ≤ 3κ(π/6),

  (log g)′ ≤ x[3κ(π/6) − (28/15)·2c₁] = x[1.0188… − 3.0510…] < 0

(check 39, arb). So f_N(+∞) increases strictly for N ≥ 3. Direct comparison gives f₂ > f₃.

*(iii) f(0).* Here C = h(s) = 6 + 12s² + 2√(1+16s²). Then h ≥ 8 and h′ = 24s + 32s/√(1+16s²) ≤ 56s, so the first term is at most 2·56s·2x/8 ≤ 28x³. On (0, π/16] (N ≥ 8),

  (log g)′/x ≤ 28x² + 3κ(π/16) − 3(1 − 2(π/16)²/3)/(1 + sin²(π/16)) ≤ −0.7336 < 0

(check 40), using 28x² ≤ 28(π/16)². So f_N(0) increases for N ≥ 8. The finitely many cases 2 ≤ N ≤ 8 are compared with arb enclosures: f₂ > f₃ > f₄ > f₅ > f₆ < f₇ < f₈ (check 38). Monotone convergence to the limit gives f_N(0) < 1/π³ for N ≥ 6, and f₅(0) = 0.03143… < 1/π³ = 0.03225… is checked directly.

*(iv)* The limits and the x² coefficients are computed exactly with sympy (checks 32–35). *(v)* Combine (ii) with f(d) > f(+∞) for every real d ([1, Lemma 17]) and f(d) → f(+∞) as d → +∞. ∎

*Proof of Corollary B′.* [1, Thm 4] gives 2m_ch − m_gl = g₀⁴f(d)/L + O_N(g₀⁵/L), uniformly in the actual splitting. Apply Theorem B(v). ∎

**Remarks.** (a) No rescaling of f by a power of N is needed. f is already expressed in units of g₀⁴/L, and the lattice binding energy is aB = g₀⁴f/N. Equivalently, [1]'s normalisation √N/g₀² of the threshold matrix [1, §III.B] absorbs the N-dependence, and f_N has finite nonzero limits. (b) The formal values 9/(16π³) and 1/π³ of [1, §III.B–C] are thus limits of the *fixed-N leading coefficients*. Theorem B shows that they are approached from below for f(+∞) and f(0) (N ≥ 6) and from above for f(−∞), with relative corrections −11π²/(12N²), −π²/(4N²) and +5π²/(12N²). This does not make [1, Eq. (24)] a theorem, because neither the error terms nor the relation between g₀ and g(L) are controlled uniformly in N.

---

## 4. Relation to the threshold model

The leading matrix of [1, Lemma 17] is 𝒜(b,d) = D_d(b)⁻¹ + γ_N M_full. Here D_d(b)⁻¹ = diag(√(b + δ_c)), and δ_c = |d|+d, |d|, |d|−d for VV, mixed and SS pairs [1, §IX.C]. In the effective one-dimensional model [1, Eq. (22)] this is the jump condition for a δ-interaction of strength ∝ g₀²M_full in a channel-dependent threshold landscape. The model is only a heuristic in [1]. Theorem C is a statement about the matrix 𝒜 alone.

---

## 5. Leading-order spectroscopy (Theorem C)

**Lemma 5.1 (Birman–Schwinger-type count).** Let A(b) = diag(√(b + δ_c)) + γK, with K real symmetric of size n, δ_c ≥ 0 and γ > 0. Then the number of b > 0 with det A(b) = 0, counted with dim ker A(b), equals the number of negative eigenvalues of A(0).

*Proof.* For b₂ > b₁ ≥ 0, A(b₂) − A(b₁) is diagonal and positive definite, so by Weyl's monotonicity each ordered eigenvalue λ_k(b) is strictly increasing. Each λ_k is continuous, and λ_k(b) ≥ √b − γ‖K‖ → ∞. So λ_k has exactly one positive zero if λ_k(0) < 0 and none otherwise. Since dim ker A(b) = #{k : λ_k(b) = 0}, the claim follows. ∎

*Block structure.* The basis is ordered as in [1, Sec. VIII]. For each flux sector the order is (VV, VS, SV, SS), and each of the four same-sign blocks is ordered (VV, VS, SS). In this basis M_full decomposes exactly (checks 44–47) as follows.

| Block | Tree eigenvalue(s) | Threshold δ | Root(s) b > 0 |
|---|---|---|---|
| flux-sym {VV, SS} | M₊-block −C (both < 0) | |d|±d | f(d) always; a second root iff −d_c⁻ < d < d_c⁺ |
| flux-sym (VS+SV)/√2 | 0 | |d| | none |
| flux-sym (VS−SV)/√2 | +8(1−s_N) | |d| | none |
| flux-antisym {VV, SS} | [[6+8s−4s², 2],[2, 6−8s−4s²]] ≻ 0 | |d|±d | none |
| flux-antisym (VS+SV)/√2 | 0 | |d| | none |
| flux-antisym (VS−SV)/√2 | −8(1−s_N) | |d| | b = 64γ_N²(1−s_N)² − |d| if positive |
| same-sign VV (×4) | −4s_N² | |d|+d | b = 16γ_N²s_N⁴ − (|d|+d) if positive |
| same-sign VS (×4) | 0 | |d| | none |
| same-sign SS (×4) | −4s_N² | |d|−d | b = 16γ_N²s_N⁴ − (|d|−d) if positive |

The flux-antisymmetric {VV, SS} block is positive definite, because (6−4s²)² − (64s² + 4) = 16s⁴ − 112s² + 32 > 0 on [0, ½] (its value at ½ is 5, and it is decreasing). Hence √δ + γ(positive definite) has no negative eigenvalue at b = 0. For the flux-symmetric {VV, SS} block at b = 0 with d ≥ 0,

  det = −γC_SS(√(2d) − γC_VV) − 4γ²,

which is positive iff √(2d) < γ(C_VV − 4/C_SS). In that case the trace is negative and both eigenvalues are negative. The case d < 0 is symmetric. At d = 0 the second root is b = γ_N²λ_min(C)², where λ_min = 6 + 12s² − 2√(1+16s²) > 0.

*Proof of Theorem C.* Apply Lemma 5.1 blockwise. ∎ (`verify.py` check 48 compares the closed-form count with a direct eigenvalue count of the 20 × 20 matrix A(0,d) for 7 values of N on a grid of 723 values of d.)

**Ordering of the roots at d = 0.** The roots are f(0) = γ²λ_max², then 64γ²(1−s)², then γ²λ_min², then 16γ²s⁴ (eightfold). The first inequality holds because λ_max = 6 + 12s² + 2√(1+16s²) > 8 > 8(1−s), which is consistent with [1, Lemma 17] (the ground root is deepest). As N → ∞ the first two roots tend to the same value 1/π³, and their relative difference is O(N⁻²). So at degenerate polarization masses and large N, the flux-antisymmetric mixed-polarization channel is nearly as strongly bound as the glueball at leading order.

**Status of the extra roots.** Theorem C concerns the leading matrix only. The physical existence of a pole near each root is proved in [1] only for the ground root ([1, Thm 4], for every d) and for the four roots b_ex when d → +∞ ([1, App. H]: "Suppose the scalar torelon is lighter … by a nonzero amount of order g₀²/L"). The other roots require |d| = O(1). By Theorem A this does not happen at weak coupling for 2 ≤ N ≤ 64, so for these N they are absent from the leading-order picture (Corollary C′).

**Conditional statement 5.2.** *Hypothesis:* for some N there is a family of couplings g₀ → 0 along which d stays bounded (this would require Δ_N^{(1)} = 0 and a vanishing g₀³ coefficient), and the argument-principle and source-overlap steps of [1, App. H] carry over to the flux-antisymmetric mixed-polarization channel with a source of nonzero leading overlap. *Then* there is a physical neutral pole at 2m_ch − g₀⁴(64γ_N²(1−s_N)² − |d|)/L + O(g₀⁵/L) whenever |d| < 64γ_N²(1−s_N)². We have checked neither half of the hypothesis. By Theorem A, the first half fails for 2 ≤ N ≤ 64.

**Negative controls.** The unbound flux-antisymmetric (VV, SS) channel has no root for any tested d (check 51). At large d, the count of roots below b drops from 5 to 1 exactly as b crosses b_ex (check 50). A splitting of reversed sign selects f(−∞) (check 30).

---

## 6. Discussion

1. **Uniformity in N.** Theorems A and B give the *explicit leading data* of [1] uniformly over the stated ranges: the sign of the splitting for N ≤ 64, and the binding coefficients for all N. This is a necessary precondition for any continuum statement, but far from sufficient. The constants in [1]'s O(g₀⁵/L), and the coupling thresholds g_N, depend on N in an unspecified way. A continuum result would need a renormalisation-group control of the kind outlined in [1, §III.C], following Balaban [9, 10]. We prove nothing in that direction. The Lean continuum construction of [18, 19, 20] is mentioned only as context: as [1, §III.C] notes, its assessment establishes neither a mass gap nor uniqueness of the infinite-volume limit.
2. **Relation to earlier work in this series.** Our earlier accepted papers [22, 23] prove strong-coupling gap bounds (small β). They use no input from, and give no input to, the weak-coupling regime treated here.
3. **Bound-state methods.** The leading binding of order g₀⁴/L is the one-dimensional weak-coupling phenomenon of Simon [11]. The constructive Bethe–Salpeter technology used by [1] goes back to Spencer [12], Glimm–Jaffe [13], Spencer–Zirilli [14] and Dimock–Eckmann [15].
4. **Open problems.** (a) Prove Δ_N^{(1)} > 0 for N ≥ 65, for instance via winding-number Poisson summation with explicit lattice Green-function bounds, which would complete [1, Eq. (20)]. (b) Compute Δ_∞ in continuum perturbation theory on R² × T² with twist and compare it with 0.05305. (c) Determine the symmetry quantum numbers (compact reflections and the square-torus rotation combined with flux exchange) of the extra roots of Theorem C. (d) Carry out the SU(3) twist-eater version [7] of the threshold problem.

---

## 7. Computations (`verify.py`)

`verify.py` contains everything needed: the exact plaquette expansion, the Laurent numerators, the interval evaluator, the stored enclosures for N ≤ 64, and the checks. Labels: [EXACT], [CERT] (outward-rounded intervals with rigorous quadrature bound), [NUM] (floating point, illustration only) and [CTRL] (negative control). The current run passes **52/52** checks in about 75 seconds; see `verify_output.txt`. The stored enclosures for 17 ≤ N ≤ 64 were produced by the same function `delta_interval` (total about 40 CPU-minutes). Setting the environment variable `RECHECK` to a comma-separated list of N recomputes any of them live.

---

## References

[1] T. Misumi, *Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R² × T² with 't Hooft flux*, arXiv:2612.00849v1 [hep-lat] (1 Dec 2026).

[2] G. 't Hooft, *A property of electric and magnetic flux in nonabelian gauge theories*, Nucl. Phys. B 153, 141 (1979).

[3] G. 't Hooft, *Some twisted selfdual solutions for the Yang–Mills equations on a hypertorus*, Commun. Math. Phys. 81, 267 (1981).

[4] P. van Baal, *Some results for SU(N) gauge fields on the hypertorus*, Commun. Math. Phys. 85, 529 (1982).

[5] J. Koller and P. van Baal, *A rigorous nonperturbative result for the glueball mass and electric flux energy in a finite volume*, Nucl. Phys. B 273, 387 (1986).

[6] M. Lüscher and P. Weisz, *Efficient numerical techniques for perturbative lattice gauge theory computations*, Nucl. Phys. B 266, 309 (1986).

[7] A. González-Arroyo and M. Okawa, *The twisted Eguchi–Kawai model: a reduced model for large N lattice gauge theory*, Phys. Rev. D 27, 2397 (1983).

[8] Y. Tanizaki and M. Ünsal, *Center vortex and confinement in Yang–Mills theory and QCD with anomaly-preserving compactifications*, Prog. Theor. Exp. Phys. 2022, 04A108 (2022), arXiv:2201.06166.

[9] T. Balaban, *Renormalization group approach to lattice gauge field theories. I*, Commun. Math. Phys. 109, 249 (1987).

[10] T. Balaban, *Large field renormalization. I. The basic step of the R operation*, Commun. Math. Phys. 122, 175 (1989).

[11] B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Phys. 97, 279 (1976).

[12] T. Spencer, *The decay of the Bethe–Salpeter kernel in P(φ)₂ quantum field models*, Commun. Math. Phys. 44, 143 (1975).

[13] J. Glimm and A. Jaffe, *Two and three body equations in quantum field models*, Commun. Math. Phys. 44, 293 (1975).

[14] T. Spencer and F. Zirilli, *Scattering states and bound states in λP(φ)₂*, Commun. Math. Phys. 49, 1 (1976).

[15] J. Dimock and J.-P. Eckmann, *Spectral properties and bound-state scattering for weakly coupled λP(φ)₂ models*, Ann. Phys. 103, 289 (1977).

[16] L. N. Trefethen and J. A. C. Weideman, *The exponentially convergent trapezoidal rule*, SIAM Review 56, 385 (2014).

[17] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Computers 66, 1281 (2017); FLINT/python-flint.

[18] S. Armstrong, *Yang–Mills informalization*, natural-language outline of a Lean construction (2026), cited as [1, Ref. 147].

[19] OpenAI, *Wilson Yang–Mills construction*, Lean source archive (2026), cited as [1, Ref. 148].

[20] Yang–Mills group, *Validation of the OpenAI Yang–Mills construction* (Nov. 2026), cited as [1, Ref. 149].

[21] A. Jaffe and E. Witten, *Quantum Yang–Mills theory*, in The Millennium Prize Problems (Clay Math. Inst., 2006).

[22] rStation yang_mills_2: *A sharp Bakry–Émery threshold for lattice Yang–Mills: a corner inequality, the 4D SU(2) lattice mass gap for β_Wilson < 1/8, and explicit purity certificates.* rStation yang_mills_2 v1, https://rstation.ai/problems/yang_mills/papers/2/v1

[23] rStation yang_mills_3: *A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling with explicit constants, finite-volume gap theorems, and an audit of a proposed spectral strategy.* rStation yang_mills_3 v1, https://rstation.ai/problems/yang_mills/papers/3/v1
