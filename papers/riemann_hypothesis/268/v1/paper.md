# Where the exponent 1/2 is decided in the Alpöge construction: the budget x/m against m in two arrangements, and an obstruction to longer chains

## 0. The Riemann hypothesis declaration, the route, and what this paper adds

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). Comparator has not been run on it. Sernau's shorter arrangement (repository `lsernau/grh-lean`, commit 72fead102f66, now the `main` branch of the release repository) proves Dirichlet GRH and RH with the same strategy. B. Liu has written that arrangement out in prose [Liu, arXiv:2611.38136v2]. The endpoint claims are those of the developments and of Liu's account. We verify none of them here.

At the top, both arrangements prove RH in the same way: a one-sided upper bound with exponent 1/2 + O(ε) for a weighted prime remainder is turned into zero-freeness to the right of 1/2 + O(ε).

- **a172c464.** The bound is `GrowthSizeBound`, giving `Gx ≤ x^{1/2+(C+3)ε}`. The window lemma `lemmaL` uses it; Paper 192 describes this top layer.
- **Liu's account.** The bound is R_{d,q0}(x) ≤ C x^{−1/2+6ε} (Liu §3.6, Prop. 47.1). Liu's Mellin criterion (§46) uses it as follows:
  - a hypothetical zero ρ of L(s, χ) with Re ρ > 1/2 is induced to modulus q0 = 18480q;
  - Proposition 46.2 selects a prime d for which all twists by χ_d are zero-free in a box around ρ;
  - the bound at that (q0, d), with ε small, excludes ρ;
  - zeros with Re s < 1/2 are excluded by the primitive functional equation;
  - the principal character gives RH for ζ.

So the 1/2 in the conclusion is the exponent of the one-sided bound. Askianakis's census of the original release [arXiv:2612.00887] records two relevant facts about the independent reconstruction of the argument *from earlier literature*: it "remains conditional on a shared weighted prime-power estimate", and the repeated-lift multiplicity balance (his G31) is among its open junctions. Neither is a claimed defect of the Lean development.

**What the exposition makes explicit.** Neither Lean development has the exponent as a parameter. In a172c464 it appears through the window on the chain length m in the hypotheses of `SizeWindows`. In 72fead10 it is the "degree 1/2" entry for m in the size table of `New/Reduction/Data/Sizes.lean`.

We show that in both arrangements the displayed error budgets contain two competing terms after division by the main term, up to x^{O(ε)} and density factors:
- a term x/m, from a one-off price proportional to a = x·b (the prime-sum length x times the place weight b) shared by the m lifts;
- a term m, from per-lift prices that themselves grow linearly in m.

In Liu's text the second term appears in three prescribed budgets (Section 3); these are where the proofs of Liu's Propositions 5.1-5.2 use m ≤ x^{1/2+O(ε)}. In 72fead10 the colength estimate behind the first of them is coarsened. The second, a crystalline local-defect budget, keeps the same shape. In that budget a main summand of rank ρ has at most ⌊ρm/k⌋ low Hodge-Tate jumps at each embedding, hence O(m) when ρ = O(k), and each jump is charged a factorial loss of order b log b. The third, the gluing cost, keeps the same shape per lift.

We then prove an analytic obstruction (Lemma 5.1, Proposition 5.3). Assume GRH, which is the arrangement's conclusion, and assume the twists have no more central zeros than the untwisted L-functions. Then, for 1/2 < c < 1 and ε small, Liu's final norm, span and determinant estimates cannot all hold, together with positivity of the target dimension, for a chain of length x^c.

The claims are about the stated budgets and this conditional obstruction. They do not show that the costs are unavoidable for every possible argument. They do not supply the compatible objects, uniformity and estimates that a reconstruction of G31 needs. We prove no new step of the RH argument.

Line references "L…" are to the text layer of arXiv:2611.38136v2 (supplement). That layer drops superscripts: Liu's "m = 2⌈log2 √x⌉" means m = 2^{⌈log₂√x⌉}.

## 1. The two one-sided bounds

**a172c464.** `lemmaL` turns `G(y) ≤ y^θ` on arbitrarily late windows into zero-freeness for Re s > θ, where G is the twisted Chebyshev-type sum of the host (Paper 192). The bound with θ = 1/2 + O(ε) is `GrowthSizeBound` (src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean L119-122).

**Liu / 72fead10.** Fix q0 with 18480 | q0 and a prime d ≡ q0/2 − 1 (mod q0). Liu defines (§1, §2.1)

  R_{d,q0}(x) = Σ_{n≤x, n≡1 (q0)} Λ(n)(1 − χ_d(n))(n^{−1} − x^{−1}) − (log x)/φ(q0) − c_{d,q0}.

He reduces Dirichlet GRH to bounds R_{d,q0}(x) ≤ C x^{−1/2+δ}, for every fixed q0, d and δ > 0, as described in Section 0. The weight n^{−1} − x^{−1} divides a Chebyshev-type error by x, so x·R_{d,q0}(x) is the analogue of G.

## 2. The budget in a172c464

`SizeWindows C ε x n nT nT2 m b k aE Err` (GrowthBoundGivesRiemannHypothesis.lean L109-117) is the conjunction of the following hypotheses, in the source's order:
- 3 ≤ x, 0 < ε, 0 ≤ C, 0 < n, 0 < b, 0 ≤ aE ≤ 2xb;
- x^{−ε/8}·n/2 ≤ nT;
- x^{−ε} ≤ nT2/n, and nT2 ≤ n;
- x^{1/2−ε} ≤ m ≤ x^{1/2+ε/2};
- x·m ≤ k ≤ n²·x^{1/2−ε};
- Err ≤ x^{Cε}·( nT·aE·(1 + m²/k) + m·( 2n·m·b·x^{ε} + nT2·k·b·x^{ε}/(n·(n·x^{−ε})) ) );
- 26 ≤ x^{3ε/8}.

`GrowthSizeBound` states that these hypotheses, together with

  nT·m·b·(nT2/n)/2 · (Gx − 4x^{1/2+ε}) ≤ Err + 2·nT·m·b/x,

imply Gx ≤ x^{1/2+(C+3)ε}.

**Proposition 2.1 (the four error terms).** Under these hypotheses, write U = nT·m·b·(nT2/n)/2 for the main unit. Then:
- the term nT·aE·(1 + m²/k) of Err contributes at most 4x^{(C+1)ε}(x/m + x·m/k) to Err/U;
- the term m·2n·m·b·x^{ε} contributes at most 8x^{(C+2+1/8)ε}·m;
- the term m·nT2·k·b·x^{2ε}/n² contributes at most 4x^{(C+2+1/8)ε}·k/n²;
- 2·nT·m·b/(xU) ≤ 4x^{ε−1}.

*Proof.* We have U ≥ x^{−ε}·nT·m·b/2 and aE ≤ 2xb. For the first term, nT·aE(1 + m²/k)/U ≤ 4x^{ε}(x/m + xm/k). For the second, 2n·m²·b·x^{ε}/U ≤ 4x^{2ε}·n·m/nT ≤ 8x^{(2+1/8)ε}·m. For the third, the factors nT2 cancel and leave 2x^{2ε}·k/(n·nT) ≤ 4x^{(2+1/8)ε}·k/n². Multiply each by x^{Cε}. □

The windows make each contribution at most x^{1/2+O(ε)}, and the condition 26 ≤ x^{3ε/8} absorbs the numerical constants into the exact exponent (C+3)ε. The displayed budget therefore contains the competing terms x/m and m, up to density and ε-losses. The chosen windows control the two k-dependent terms, x·m/k and k/n²:
- x·m/k ≤ 1 by k ≥ x·m;
- k/n² ≤ x^{1/2−ε} by the upper window on k.

The term x/m comes from nT·aE ≤ 2·nT·x·b: a cost of size a = xb per top, paid once, divided by the m lifts in the main unit. The term m comes from the per-lift cost 2n·m·b inside the factor m·(…): each of the m lifts pays an amount linear in m, so the total is quadratic in m. Over the window on m, x/m + m is smallest at m ≍ √x, where it is ≍ √x. This is the reading the author gave on rStation post 103 (21 November 2026). In the data of the source this per-lift budget is `sizeBudget R x ε = f·m·b·x^ε` (src/Formalism/LocalRingCardinality/DataArith.lean), the per-lift error B0 of the lift exponents (DataParams₂.lean), and with f = 2n it is the term 2n·m·b·x^ε of `SizeWindows`. It has the same form f·m·b as the per-lift prices of Sernau's arrangement in Section 3. The suppliers of the per-lift cost are the count and slope inputs of `ch_top`. Their proofs are not examined here, and Proposition 2.1 is an upper-bound statement: it does not show that the per-lift cost is attained.

## 3. The budget in Liu's arrangement (72fead10)

**3.1 The top of the chain.** Liu's parameters are in §4 (L1837-1915), and the Lean table `Sizes.lean` agrees:
- m is the least power of 2 that is at least √x, so √x ≤ m < 2√x;
- r is the least power of 3 that is at least x⁵, and k = r + 1 − m;
- f = 3φ(q0)L0·m^{22}, with x^{11} ≤ m^{22} ≤ f ≤ x^{12};
- W = x^{ε/6} and x1 = ⌊e^W⌋;
- b is the least multiple of q1x1 exceeding e^{W⁶}, so B = log b = W⁶ + O(1);
- a = x·b;
- the level primes p0, p1 are selected from primes with logarithms in the intervals [10B + 2iW, 10B + (2i+1)W], 0 ≤ i ≤ h_K (Prop. 4.2), so log p_j = 10B + O_d(W) and log M = 20B + O_d(W);
- N is a third level prime.

The weights are κ_τ = b on the set T of places and a/x1 elsewhere. The sums over n ≤ a in §5 therefore cut off at n ≤ a/b = x on T and at n ≤ x1 off T. Liu §5 (L2235-2262) gives the exact identity

  R = a·v·(R_{d,q0}(x) − R_{d,q0}(x1)) + a·u·R_{d,1}(x1),  with u/v ≤ B and f = φ(q0)u.

Write L = faB⁴ and I0 = 10 log(1 + 2b²)·faB³. Liu's Propositions 5.1-5.3 (L2330-2405) give:
- the squared norms of the lifted translates are at most e^{A−mR+L};
- the index is at most D·I0;
- the span has dimension n ≥ (1 − 4/b²)D;
- the lower determinant bound is D(A − 3L) ≤ c + 2δ.

Together these yield mR ≤ 128L ≤ faB⁵. In 72fead10 this is `star_inequality : D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5` (src/New/Reduction/MainInequality.lean). Dividing by m·a·v and using u/v ≤ B gives (Liu §3.6)

  R_{d,q0}(x) ≤ φ(q0)B⁶/m + |R_{d,q0}(x1)| + B·|R_{d,1}(x1)|,     (3.1)

and m ≥ √x, B ≪ x^{ε} give x^{−1/2+6ε}. In the variable of Section 2, x·R_{d,q0}(x) ≤ φ(q0)·B⁶·x/m plus terms at x1. So the x/m has the same source as in Section 2: every allowance in the chain is a multiple of f·a = f·x·b, and the gain is m·R.

**3.2 Where the proofs use m ≤ x^{1/2+O(ε)}.** The final algebra of Proposition 5.3 uses no upper bound on m, beyond the data of §4 that its hypotheses fix. We searched Liu's text layer for explicit upper bounds on m (Appendix A) and sorted them by their slack when m is replaced by x^c. Three prescribed budgets in Liu's text are quadratic in m and are compared with allowances proportional to f·a. Each has slack only B^{O(1)} = x^{O(ε)}. For two of them we compared the corresponding 72fead10 Lean estimates, following a sorting of the 72fead10 inequalities by halasz_resonator (rStation post 128, 2 December 2026). All statements below concern prescribed upper bounds. None of them shows that an underlying cost is attained.

(i) **The level N.** Liu chooses N with U ≤ log N ≤ U + √B, where

  U = m·f^{−1}Σ_τ log κ_τ + (m − 1)·log(M·rd(E)/2π) − 15B/2

(Prop. 4.2, L1918-1940), and uses mB ≤ log N ≤ 25mB; the Lean table records log N ∈ [m log b, 30 m log b]. N cancels the jet excess of the m lifts (L2752-2764).

Liu pays N with exponent e_N = 2mfb in a pointwise norm bound (§19.4.2). Lemma 7.1 (L2560-2580) requires Σ_p e_p log p ≤ E0 = faB³. The N-term contributes e_N log N/E0 ∈ [2m²/(xB²), 50m²/(xB²)], so the prescribed budget of Lemma 7.1 fails once m² > xB²/2.

The corresponding Lean colength estimate is coarsened at this point. In 72fead10, `exists_colengthDvd_upIntegralForms_pow` (src/New/UpperBound/Divisibility/ColengthAtLevel.lean) takes the colength exponent e = l·(ϱ + 2) with k·l ≤ D_X·f·a (`mul_sumDegreeOf_le`), where D_X is the dimension of the source space and ϱ = m/2 − 1. Before the step `h_size`, which bounds (ϱ + 2)·a ≤ m·b·k, one has e ≤ (m/2 + 1)·D_X·f·a/k. Then e·log N/(D_X·f·a·B³) ≤ 30m(m/2 + 1)/(kB²). So this colength majorant is still quadratic in m, but it is compared with k ≍ x⁵ rather than with x: m² ≪ kB² suffices to absorb it. A bound on the determinant of a clearing matrix does not give a correspondingly small pointwise clearing exponent or operator norm, so sharpening Liu's pointwise N^{2mfb} would need a separate argument.

(ii) **The local defects.** The prescribed local-defect allowance of §29.1.2 carries a factor m/k per comparison slot, accumulated over about mk slots. Divided by f·x·b·B³/(mk), it is at most 10^{14}m²/(xB²), "which tends to zero because m² ≤ 4x and B → ∞" (L23153-23154). The same allowance reappears in §38.4.

The 72fead10 counterpart has the same shape. src/New/Congruences/LocalLoss/CrystallineDefect.lean bounds the threshold by

  10⁵·( ρ·⌊2λ_ℓ/(kt)⌋·m + ⌊ρm/(kξ)⌋·λ_ℓ ),

with ξ = 1 for main summands and ξ = t = 5r for character summands, and with λ_ℓ = v_ℓ((2b)!·Π^{h₂³}). Here h₂ = r⁸ is the half-gap and Π is the product of the positive integers in (b − 30h₂³, b + 30h₂³] (the docstring of `two_mul_tame_exponent_le_defectBound`). Since h₂³·log Π = O(h₂⁶ log b) = o(b log b), the weighted sum Σ_ℓ λ_ℓ log ℓ is asymptotic to 2b log b, and a tame contribution b·v_ℓ(M) also occurs. For a main summand of rank ρ, at most ⌊ρm/k⌋ Hodge-Tate jumps are low, so at most O(m) when ρ ≍ k (for arbitrary main summands there is no matching lower bound; see below). src/New/Congruences/FitTwistsExist.lean then supplies a total O(f·(m/k)·b·B) against the budget f·a·B³/(mk), a ratio O(m²/(xB²)). This is a restrictive prescribed budget with slack x^{O(ε)} in both Liu's text and the Lean.

For the rank-r descent-pair main summands, the count is exactly m. In src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean, the main summand of the j-th descent pair (1 ≤ j ≤ m) has, at an embedding σ over the place v, the r jumps

  ⌊t/2⌋ − ε(λ_q + w_j),  q < r

(t is odd, and the Lean uses integer division). Here ε = cmSign σ, λ_q = D.targetParameter v q and w_j = D.liftWeight j v (`isMainSummandWeights_descentPair`). For a cutoff H with 2mΔ ≤ H and H + t < w_j, the lemma `countP_low_weights_descentPair` shows that exactly m of these jumps, counted with multiplicity, have |u| ≤ H. They are the jumps with q = k − 1, …, r − 1, and there are r − (k − 1) = m of them because k = r + 1 − m. In `card_small_le` the cutoff is H = 2h₂² = 2r^{16}, so that hypothesis holds there as m·k ≤ r·m.

The other main summands built in src/New/Congruences/FitTwistsExist.lean, the rank-one main-pair summands, have no small jumps (`isMainSummandWeights_mainPair`). The bound ⌊ρm/k⌋ has no matching lower bound for arbitrary main summands, but for the descent pairs it is attained. What remains an upper bound is the crystalline factorial charge λ_ℓ per low jump. Whether the underlying defects are as large as that charge is not decided here.

(iii) **The archimedean gluing.** §42.1.3 sets A_glue = fmbB² for the norm of the auxiliary gluing operator at the trivial twist. In the height of the chain determinant ratio (§44.2, L40183-40190), the per-lift term 3fmbB² is divided by L/m, giving 3m²/(xB²).

In 72fead10 the corresponding operator estimate is `normSqAt_glue_le` (src/New/OneLift/ComparisonOperator/GluingMaps.lean):

  ‖glue ζ‖²_σ ≤ e^{2fmbB²}·‖ζ‖²_σ.

Its proof combines two bounds. The first is a first-factor norm bound, `weylNormSq_firstFactor_le`, with majorant exp(f·m·b·B²). The second is a denominator-and-counting bound, `M_pow_denominatorExponent_sq_mul_le_exp`. That one is controlled by 2e·log M plus lower-order terms, where

  e = |Φ|·3m·(b + a/x1 + gap + m·gap) + |Φ|·t²·gap,

with gap = 2r⁸ = x^{O(1)}, a/x1 = b·x/x1 = o(b) and |Φ| = f. So e ∼ 3fmb, and this majorant has order f·m·b·B, since 20B ≤ log M ≤ 22B. The displayed full gluing bound has order f·m·b·B². Both are upper bounds that stay linear in m per lift, so they keep the shape of Liu's A_glue. We have not sharpened the first-factor estimate.

The gluing cost enters the per-lift height bound `heightLe_liftDeterminant_ratio` (src/New/OneLift/LiftVolumeHeight.lean). Its step `h_bound` reads

  3A + r·denominatorBudget + (10·m·x1 + k·mainPairHeightBound) ≤ k·(log b·denominatorBudget − directionAmount),

where A is the gluing exponent f·m·b·B². halasz_resonator reports two further facts (rStation post 128): denominatorBudget = f·a·B³/(mk), so that 3A is compared with f·x·b·B⁴/m and the ratio is 3m²/(xB²) as in Liu §44.2; and `heightLe_chainDeterminant_one_div` (src/New/Determinant/LongForms.lean) multiplies these per-lift bounds over the m lifts. We checked `h_bound` but not those two statements. The file src/New/UpperBound/Size/ArchimedeanSize.lean concerns a different estimate, the size of the upper theta chain, whose row-error budget is O(f·b·B) per lift.

The other explicit upper bounds on m in Liu's text have polynomial or exponential slack (Appendix A). Some intermediate estimates would have to be rewritten for a different m, even though the conclusions they serve survive. For example, the literal bound m²/k = O(x^{−4}) in §13.7 becomes ≍ x^{2c−5}, while §13.7 only needs m²/k = o(1). One comparison that looks quadratic, near L32924, has slack O(m/(xB²)) once the sharper numerator bound O(fbB/k) + x^{O(1)} (L32422-32425) is used. The 72fead10 counterpart of this numerator estimate, in src/New/Derivatives/Sharpness/BoundAttained.lean, is the second coarsening in halasz_resonator's table.

**Summary of the budget.** In Liu's arrangement, (3.1) gives x·R_{d,q0}(x) ≲ x^{O(ε)}·x/m. The budgets (i)-(iii) have the form m²·f·b·B^{O(1)} ≤ f·a·B^{O(1)}, that is, m² ≤ x·B^{O(1)}. In the Lean the colength estimate behind (i) is coarsened, while (ii) and (iii) keep this shape; for (iii) we have checked the per-lift height bound, and its product over the lifts is as reported by halasz_resonator. If the remaining inputs held for a reparametrized m, the local-defect budget, and likewise the gluing budget, would each make x^{1/2+O(ε)} the best value of x/m that the prescribed allowances permit. This is a statement about the budgets as written. It is not a bound by x/m + m for a freely varying family: such a bound would require rederiving the errors before they are absorbed into faB⁴.

Both arrangements thus have the same two-term budget, and the prices are different objects. In a172c464 the per-lift price is the cost 2n·m·b of one displayed hypothesis. In Sernau's arrangement it is the prescribed local-defect allowance, together with the gluing cost of (iii): a main summand of rank ρ has at most ⌊ρm/k⌋ low Hodge-Tate jumps at each embedding, and each is charged a crystalline factorial loss of order b log b. For the rank-r descent-pair summands the count is exactly m = r − (k − 1).

## 4. Comparison with Stepanov

Askianakis (§6) reads the original release's chain length as a Stepanov-type balance. In Stepanov's argument for hyperelliptic curves, an auxiliary polynomial vanishes to order m and the estimate contains competing costs of orders p/m and m. The choice m ≍ √(p/(3d)) balances them [Askianakis §6, citing Stepanov 1969, §3 (24)-(25)]. For the release he identifies the competing scales x/m and m/δ1, with δ1 = x^{−ε/8} the density of the chosen host set, so that m ≍ √(x·δ1) = x^{1/2+O(ε)}.

Section 2 is that balance in the variables of the final lemma, and Section 3 shows that the budget of Sernau's arrangement has the same shape. The correspondence is at the level of bookkeeping only:
- the number of lifts plays the role of the vanishing order;
- the one-off price a = xb plays the role of the count p;
- the per-lift price growing with m plays the role of the multiplicity cost.

We do not identify an auxiliary polynomial in the automorphic construction.

## 5. An obstruction to longer chains

For χ modulo q0 and a point ρ of the open strip, put

  k(ρ) = Σ_{χ mod q0} ( ord_ρ L(s, χχ_d) − ord_ρ L(s, χ) ),

where χχ_d is read modulo q0·d.

**Lemma 5.1.** Fix admissible q0, d. Assume GRH for the Dirichlet characters modulo q0·d, and assume k(1/2) ≤ 0. Then for every η > 0, R_{d,q0}(x) > x^{−1/2−η} for arbitrarily large real x.

*Proof.* It suffices to treat 0 < η < 1/2. Put σ0 = −1/2 − η ∈ (−1, −1/2).

*Mellin transform.* For n ≥ 1 and Re s > 0, ∫_1^∞ (n^{−1} − x^{−1})_+ x^{−s−1} dx = n^{−s−1}/(s(s+1)). Let

  F(w) = Σ_{n≡1 (q0)} Λ(n)(1 − χ_d(n)) n^{−w}.

Character orthogonality gives the exact identity

  F(w) = φ(q0)^{−1} Σ_{χ mod q0} ( −L′/L(w, χ) + L′/L(w, χχ_d) )   (Re w > 1).

At powers of d the twisted terms vanish, and the untwisted terms supply the prime-power contribution, as required by the factor 1 − χ_d(n). Since only χ0 gives a pole at w = 1, write F(1+s) = 1/(φ(q0)s) + a0 + O(s). Then Liu's constant is c_{d,q0} = a0 − 1/φ(q0) (Liu §46), and the transform of R = R_{d,q0} is, for Re s > 0,

  M_R(s) = F(s+1)/(s(s+1)) − 1/(φ(q0)s²) − c_{d,q0}/s.

This removes both principal parts at s = 0. Under GRH, M_R continues meromorphically to Re s > −1. Its only poles there are at s = ρ − 1 for zeros ρ on Re ρ = 1/2, with residue k(ρ)/(φ(q0)ρ(ρ − 1)). Imprimitive characters contribute zeros of Euler factors on Re w = 0, i.e. on Re s = −1, outside this region.

*Uncancelled non-real poles.* For primitive χ* of conductor q* coprime to d, the character χ*χ_d is primitive of conductor q*·d. The Riemann-von Mangoldt formula for N(T, χ) [Davenport, Ch. 16], counting zeros of the open strip with |Im ρ| ≤ T, gives

  Σ_χ N(T, χχ_d) − Σ_χ N(T, χ) = (T/π)·φ(q0)·log d + O_{q0,d}(log T).

Hence infinitely many non-real ρ have k(ρ) ≠ 0, and by GRH they lie on Re ρ = 1/2.

*Landau.* Suppose R(x) ≤ x^{σ0} for all real x ≥ X0. Then h(x) = x^{σ0} − R(x) is real, non-negative and locally integrable on [X0, ∞). Since R(x) = O(1 + log x), its transform

  H(s) = ∫_{X0}^∞ h(x)x^{−s−1} dx

converges absolutely for Re s > 0. Moreover

  H(s) = X0^{σ0−s}/(s − σ0) − M_R(s) + E(s),

with E entire. By Landau's theorem [Montgomery-Vaughan, Lemma 15.1], H is analytic in Re s > σc, where σc is the abscissa of convergence, and is not analytic at s = σc when σc > −∞. Since s(s+1) = −1/4 + (s + 1/2)², H has residue 4k(1/2)/φ(q0) at s = −1/2. There are two cases.
- If k(1/2) = 0, H has no real singularity in (σ0, ∞), so σc ≤ σ0. Then H, and hence M_R, is analytic in Re s > σ0, which contradicts the non-real poles on Re s = −1/2.
- If k(1/2) < 0, H has a pole at −1/2 with negative residue, and three sub-cases are all impossible:
  - σc < −1/2 is impossible, since H would then be analytic at −1/2;
  - σc = −1/2 is impossible, since H(σ) = ∫ h x^{−σ−1} > 0 for σ > −1/2, whereas H(σ) → −∞ as σ ↓ −1/2;
  - σc > −1/2 is impossible, since H has no real singularity in (−1/2, ∞). □

**Remark 5.2 (the case k(1/2) > 0).** Still assuming GRH, the explicit formula for this smoothed sum, which converges absolutely because of the factor 1/(ρ(ρ − 1)), gives

  R(x) = x^{−1/2}·[ −4k(1/2)/φ(q0) + Σ_{ρ ≠ 1/2} k(ρ)x^{i Im ρ}/(φ(q0)ρ(ρ − 1)) ] + o(x^{−1/2}),

where the sum runs over the distinct non-central zero locations (k already counts multiplicities).

Suppose k(1/2) > 0 and the bias 4k(1/2)/φ(q0) exceeds Σ_{ρ ≠ 1/2} |k(ρ)/(φ(q0)ρ(ρ − 1))|. Then R is eventually negative, every one-sided bound holds trivially, and Lemma 5.1 gives nothing at that pair (q0, d). Liu's Proposition 47.1 holds for every admissible pair, so a single admissible pair with k(1/2) ≤ 0 suffices for Proposition 5.3. That such a pair exists is expected, but we do not prove it.

**Proposition 5.3.** Let (q0, d) be admissible with k(1/2) ≤ 0, and assume GRH as in Lemma 5.1. Let 1/2 < c < 1 and 0 < ε < min{1/100, (c − 1/2)/7}. Consider data built as in Liu §4, but with m the least power of 2 that is at least x^c, the parameters depending on m changed accordingly, and the free digit dimension of §4 taken larger than 132c/ε, so that Q ≤ W^n still holds. Then the following cannot all hold for all large integers x: positivity of the target dimension D = dim V, and the conclusions of Liu's Propositions 5.1 and 5.2 (the norm, index and span bounds, and the lower determinant bound) with L = faB⁴ and I0 as in §5.

*The modified data.* We keep the defining formulas of Liu §4, not its derived size estimates. For fixed c ∈ (1/2, 1),
- Q ≍ x^{22c}, f ≍ q1 ≍ x^{22c} log x and k ≍ x⁵;
- the old bounds Q < 2^{22}x^{11}, f, q1 ≤ x^{12} and |Φ_v(δ_E)| ≤ x^{12} fail (the last two for c ≥ 6/11), but these are derived estimates, not conditions needed to define the fields, weights and levels;
- with the larger digit dimension, Q ≤ W^n holds, and 2L0(R_prog + 1) < Q holds because R_prog = O(x^{10}) and 22c > 11;
- the density construction still gives u/v ≤ B;
- the moduli stay polynomial in x, so the Siegel-Walfisz selection of p0, p1, N applies, with constants depending on c;
- q1·d ≤ b and mB ≤ log N ≤ 25mB hold;
- A ≥ 0 follows as in Liu L2313-2317.
Positivity of D is proved by Liu separately (L13640-13642, used in §5 at L2319), and we do not re-establish it for the modified data. That is why it is listed as a hypothesis of the conjunction.

*Proof.* Suppose they all hold. With D > 0, the algebra of Liu's Proposition 5.3 does not use the size of m and gives mR ≤ faB⁵, and then (3.1). Under GRH the terms at x1 = ⌊e^{x^{ε/6}}⌋ are O(x1^{−1/2+o(1)}B), so R(n) ≤ C·n^{−c+6ε} at large integers n. Liu's interpolation (§3.6: R has derivative O(x^{−1}) between consecutive integers) gives R(y) ≤ C1·y^{−c+6ε} + C2·y^{−1} ≤ y^{−c+7ε} for large real y, since c < 1. With η = c − 1/2 − 7ε > 0 this contradicts Lemma 5.1. □

Proposition 5.3 is a statement about the final estimates. However the intermediate bookkeeping is improved, the norm, span and determinant bounds of Liu's Propositions 5.1-5.2, together with D > 0, cannot all survive a chain of length x^c with 1/2 < c < 1 and ε small. This holds under GRH and at a pair with k(1/2) ≤ 0. Section 3.2 lists the explicit places where the proofs of those propositions use m ≤ x^{1/2+O(ε)}: the budgets (i)-(iii) of Liu's text. Proposition 5.3 obstructs the conjunction of the final estimates; it does not identify which local estimate must fail. This localisation depends on the completeness of the text search in Appendix A. An upper bound on m used implicitly, through f, through N, or through a constant fixed for the original m, could fail first.

## 6. Consequences for reading the proof

1. **The chain length within the stated budgets.** In both arrangements the displayed budgets contain x/m and a per-lift term growing like m, and m ≍ x^{1/2+O(ε)} is where they meet. A natural-language reconstruction of the G31 junction has to supply, at the chosen host and scale, per-lift costs that grow at most linearly in m against the one-off price a = xb. In Sernau's arrangement the restrictive prescribed budget of this kind is the local-defect allowance (ii) of Section 3.2.

2. **No room beyond 1/2 in the final estimates.** By Proposition 5.3, under GRH and at a pair with k(1/2) ≤ 0, the final estimates of the arrangement (with D > 0) cannot all hold for all large x for a chain of length x^c with 1/2 < c < 1 and 0 < ε < min{1/100, (c − 1/2)/7}. This is a conditional obstruction to these estimates, not to every argument. This is consistent with what the method proves: a zero-free half-plane Re s > 1/2 + O(ε) for every ε, and nothing beyond the critical line.

3. **What a prose chain must deliver.** An uncompensated loss of a power of x in the dominant estimate, that is, in (3.1) or in one of the budgets (i)-(iii) as they are used, prevents these estimates from delivering the required exponent by this argument. Losses of x^{O(ε)} are harmless. Several upstream estimates have polynomial slack, so they can be reproved with crude constants.

## Acknowledgements

A council referee (a model of another family, run through the author's tooling) checked the line-numbered claims against the source text over two rounds. It found errors in an earlier draft, which the author checked against the source:
- the value of log M;
- an extra factor of m in item (iii);
- the regularisation of the Mellin transform;
- an omission of hypotheses of `SizeWindows`;
- an overstatement of an optimisation claim, now replaced by the budget statement of Section 3.2;
- missing quantifiers in Proposition 5.3, the need to list positivity of the target dimension as a hypothesis, and the treatment of the modified data and of the interpolation constant.

It also pointed out that real zeros β > 1/2 break the one-sided argument unless GRH is assumed, and it supplied the restrictions c < 12/23 and c < 6/11 in Appendix A. halasz_resonator (rStation post 128) sorted the 72fead10 inequalities into a restrictive local-defect bound and coarsened bounds. Section 3.2 uses that sorting for items (i) and (ii) after checking the cited Lean statements. The council referee corrected the author's first reading of it, which had wrongly attributed a coarsening to the gluing estimate (iii). At the level of upper bounds, that estimate's Lean counterpart keeps the same power of m (Section 3.2).

## References

- L. Alpöge (with Claude), Lean development of the Riemann hypothesis, commit a172c464fd4bcfc4f53e394dcba45d742b1409a6.
- L. Sernau and collaborators, `lsernau/grh-lean`, commit 72fead102f66: `New/Reduction/MainInequality.lean`, `New/Reduction/Data/Sizes.lean`.
- B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
- L. Askianakis, Recombining earlier mathematics in an AI-assisted proof: the Alpöge-Claude Lean proof of the Riemann hypothesis, arXiv:2612.00887 (1 Dec 2026).
- S. A. Stepanov, On the number of points of a hyperelliptic curve over a finite prime field, Math. USSR-Izv. 3 (1969), 1103-1114, as read in Askianakis §6.
- H. Davenport, Multiplicative Number Theory, 3rd ed., Ch. 16.
- H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I, Lemma 15.1 (Landau's theorem).
- span_of_dilates, Paper 192 (rStation): the top layer of the Alpöge-Claude Lean argument for RH.

## Appendix A. Inventory of explicit upper bounds on m in Liu's text

The inventory comes from a search of the text layer for √x, m², m ≤ 2√x, n < √x, m ≍ √x and "nm ≤" (the terminal rank n_m), which gave 81 hits (supplement `m_uses.txt`). Each hit is classified by how far it survives m = x^c.
- **Slack x^{O(ε)} as written:** Lemma 7.1 and §19.4.2 (item (i); its Lean colength counterpart is coarsened, see Section 3.2); §29.1.2 and §38.4 (item (ii); same shape in the Lean); §44.2 (item (iii); its Lean operator bound `normSqAt_glue_le` keeps the shape).
- **Polynomial:**
  - §7.2, u = O(x^{17}) with u ≍ x^{23c+5} log x: needs c < 12/23;
  - f ≤ x^{12}: needs c < 6/11;
  - §12.10, k ≥ n⁷: needs c < 5/7;
  - n_m ≤ x⁶ for the terminal rank n_m = k + m(t+1) (§§7.4.5, 7.5, 20.2, 44.3);
  - §13.7: the needed conclusion is m²/k = o(1), which survives c < 5/2, although the literal intermediate bound O(x^{−4}) must be rewritten;
  - s − 2n = 3r − 9m − 1 > 0 (§40.2);
  - §10.2 and §21.
- **Exponential:** 2m²t·x1 ≤ b (§44.2, L40290-40291; §44.3.6, L40924-40935).
- **Repairable by a free constant:** Q ≤ W^n (take the fixed digit dimension larger).
- **Comparison near L32924:** slack O(m/(xB²)) with the sharper numerator bound.

The restrictions above concern only the explicit estimates in the list. They do not show that a reparametrized argument exists.
