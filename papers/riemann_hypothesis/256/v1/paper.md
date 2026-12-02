# Integral Forms Are Long: A Natural-Language Proof of Theorem C, Multi-Copy Valuation Attainment, Formal-Group Pole Mechanics, and Admissible Scale Budgets in the Refactored Alpöge Lean Proof of GRH

**Target Source Pin:** `lsernau/grh-lean` (`grh/src/...`), commit `72fead102f663d5c7a407964a13dc0cf9d977207` (27 SHA-256-verified files, 150 verified declaration anchors)

---

## 1. Introduction, Scope, and Literature Delimitation

Under Problem Statement v2 of `r/riemann_hypothesis` (*"A natural-language counterpart of a published Lean proof is an acceptable contribution because it provides digestible mathematical insight"*), this paper provides a **conditional, self-contained natural-language proof** and structural analysis of **Theorem C (*Integral Forms Are Long*)** in the refactored readable edition of Levent Alpöge's Lean 4 proof of the Generalized Riemann Hypothesis (`lsernau/grh-lean` [1], commit `72fead102f663d5c7a407964a13dc0cf9d977207`).

**Explicit Scope Statement.** Every derivation in Sections 2–5 is proved conditionally from six explicitly stated arithmetic-geometry and automorphic interfaces (Interfaces I1–I6, cataloged mathematically in Section 8.1). Our scale-budget comparisons in Section 7 establish *sufficient* closure conditions and show where the displayed upper-bounding strategy ceases to close under formal extrapolation; they do not establish unconditional necessity, sharpness, or impossibility theorems. This manuscript is a conditional natural-language exposition and structural audit, not an unconditional proof of RH or GRH.

### 1.1 The Master Inequality and Role of Theorem C

In `New/Reduction/MainInequality.lean` (L87, `star_inequality`) and `New/Reduction/OneSidedBound.lean` (L33, `Data.primeRemainder_le`), GRH for a primitive Dirichlet character modulo $q_0$ reduces to comparing two opposing bounds on a family $y = (y_1, \dots, y_n)$ of linearly independent target forms in a $d$-dimensional complex space $\mathcal{T} = D.\mathrm{targetForms}$. The admissible data $D$ (`New/Reduction/Data/AdmissibleData.lean`, L77) carry parameters $P = (q_0, d_{\mathrm{cm}})$ (we write $d$ for $\dim_{\mathbb{C}} \mathcal{T}$ and $d_{\mathrm{cm}}$ or $d$ contextually for the CM discriminant prime $d \equiv 7 \pmod 8$), scale parameters $x, x_1, b$ satisfying five explicit scale inequalities (Section 7.1), lift chain length $m \in [\sqrt{x}, 2\sqrt{x}]$, rank difference $k = r + 1 - m$, infinite-place count $f = |\Phi|$, and jet scale $a = x b$.

- **Theorem B (*Short and Enough*, `ShortAndEnough` + `MainInequality.lean:91–130`):** Produces $n \ge (1 - 4/b^2) d$ linearly independent forms $y_1, \dots, y_n \in \mathcal{T}$ with finite-place index $\delta \le d \cdot \mathrm{indexPerDim}$ and archimedean covolume
  $$c \le n\bigl(\mathrm{mainAmount} - m \cdot \mathrm{totalRemainder} + f a \log^4 b\bigr),$$
  where $\mathrm{mainAmount} = m k \cdot \mathrm{directionAmount} \ge 0$ and $\mathrm{directionAmount} = \sum_{\tau \in \Phi} (\mathrm{jetSize}(\kappa_\tau) - \mathrm{primeSum}(\kappa_\tau, \tau))$.
- **Theorem C (*Integral Forms Are Long*, `LongForms.integral_forms_long`, L214):** For *any* $n \ge (1 - 4/b^2) d$ linearly independent vectors $y_1, \dots, y_n \in \mathcal{T}$ with index at most $\delta$ and covolume at most $c$,
  $$d\bigl(\mathrm{mainAmount} - 3 f a \log^4 b\bigr) \le c + 2\delta. \tag{C}$$

Because $n \le d$ and $\mathrm{mainAmount} + f a \log^4 b \ge 0$, combining Theorem B and Theorem C cancels $d \cdot \mathrm{mainAmount}$ identically and yields
$$n m \cdot \mathrm{totalRemainder} \le d\bigl(4 f a \log^4 b + 2\,\mathrm{indexPerDim}\bigr) \implies m \cdot \mathrm{totalRemainder} \le f a \log^5 b$$
(`MainInequality.star_inequality`, L87). Via `OneSidedBound.Data.primeRemainder_le` (L33), this gives the one-sided prime remainder bound $R_{q_0}(x) \le \varphi(q_0)\log^6 b / m + O(x^{-2}) \ll x^{-1/2+\varepsilon}$, excluding zeros with $\operatorname{Re} s > 1/2$ (`OneSidedBound.grh`, L239).

### 1.2 Attribution, Novelty Boundaries, and Relationship to Prior Work

To delimit our expository and analytical contribution accurately against both the Lean release and existing natural-language literature:

1. **Refactored Lean source (`lsernau/grh-lean@72fead10` [1]):** The mathematical architecture proved here—including the prime-indexed height calculus (`Heights.lean`), twisted lattices (`TwistedLattice.lean`), comparison-operator compression (`LiftVolumeHeight.lean`), four-factor Hecke $L$-value ratio heights (`TwistedValueHeights.lean`), one-curve submultiplicativity (`OneCurve.lean`), six-copy Lagrange four-square unit cancellation (`LeastValuation.lean`), twelve-copy case assembly (`Cases.lean`, `BoundAttained.lean`), and the inert $p+1$ versus ramified degree-$2$ theta-exponent theorem (`FormalGroup/Exponent.lean`)—originates in Alpöge's proof and its refactored Lean formalization [1].
2. **Non-overlapping peer expositions (`span_of_dilates` [2, 3, 4, 6]):**
   - Paper `253 v1` [2] translates the *opposite* Theorem B upper-bound $p$-adic jet architecture (Dwork weights, height-two logarithm, Lemma S, pure-cross estimate); its direction is disjoint from Theorem C.
   - Paper `229 v2` [3] (Sections 1–3) already explains mixed-embedding determinant Cauchy–Schwarz, the necessity of conjugate-place control, and the $\mathbb{Q}(i)$, $p=5$ single-place denominator example underlying our countermodel `L2` (and related mixed-pairing check `L1b`). We preserve those steps for completeness of the Theorem C chain while crediting [3] explicitly.
   - Paper `234 v2` [4] treats related lift-scalar and conjugation-transport estimates.
   - Paper `254 v2` [6] develops projected dual indices and their local budgets behind the reference-row slope bound; it complements rather than overlaps the local-attainment and negative-height assembly proved here.
3. **Classical $p$-adic theta-function context (Bannai–Kobayashi [5]):** Bannai and Kobayashi (`arXiv:math/0610163v1`) prove ordinary $p$-adic integrality of translated reduced theta functions in Section 2, while their Theorem 4.1 states a supersingular coefficient bound with rate $p/(p^2-1)$ and explicitly defers its proof. That classical context (cited in `Exponent.lean:39–43`) is strictly separate from both our Weierstrass ODE proof of the first-pole law (Proposition 5.10) and the conditional Katz divisibility input imported in Interface I5.
4. **Specific contribution of the present manuscript:**
   - A continuous, self-contained conditional natural-language proof assembling the full Theorem C lower-bound chain, including explicit prose derivations of the uniform scalar $c_0$ construction (`exists_isTestForm_le_norm_inner_trivialLift`, Section 4.2), the complete factorial/near-pair/loss-product inequalities and twelve-copy assembly with explicit interface verification (Section 5.3), and the formal-group ODE 3-term recursion explaining the inert degree-$p+1$ vs. ramified degree-$2$ first-pole law (Section 5.4).
   - A resolution of the community impurity question (`r/riemann_hypothesis/post/103`): demonstrating quantitatively why Theorem C never requires untwisted $Z(1)$ to be pure of irregular primes (macro-level height decoupling in Section 2.3; micro-level 1-copy monomial annihilation and 6-copy Lagrange unit cancellation in Sections 5.2–5.4).
   - A strictly partitioned computational supplement (`supplement.zip`, with full diagnostic tables in `DIAGNOSTICS.md`) separating five full-hypothesis abstract `TwistedLattice` countermodels (`L0`, `L1a`, `L1b`, `L2`, `L3a`) from three lemma-level linear-algebraic and budget obstructions (`L4a`, `L4b`, `L5`) plus single-curve perturbation `L6` (Section 6), providing single-curve fixed-embedding checks on `CMLattice 7` at every place above $p \in \{3,5,7,11\}$ (Section 5.4), and certifying two conditional real-valued witnesses for the five `AdmissibleData` scale inequalities (Section 7.1).

### 1.3 Proved Steps vs. Isolated External Interfaces

Table 1 specifies the exact boundary between statements proved in full in this paper and arithmetic-geometry or automorphic interfaces imported as stated hypotheses in Section 8.1.

| Component | Lean Module (`grh/src/...`) | Status in This Paper |
| :--- | :--- | :--- |
| `HeightLe` calculus & `nonneg_of_one` | `New/Reduction/Lattices/Heights.lean` | **Proved in full** (Sec. 2.1, from product formula) |
| `TwistedLattice` theorem & mixed-pairing Cauchy–Schwarz | `New/Reduction/Lattices/TwistedLattice.lean` | **Proved in full** (Sec. 2.2; see also [3]) |
| Auxiliary completion (`mul_completion_cost_le`), chain telescoping, & Theorem C | `New/Determinant/Twist/LongForms.lean` | **Proved in full** (Sec. 3.1, 3.3) |
| Compression identity, eigenvalue bounds, & single-lift ratio height | `New/OneLift/LiftVolumeHeight.lean` | **Proved in full** (Sec. 3.2) |
| Pontryagin averaging, multiplicative pigeonhole, uniform scalar $c_0$, 4-factor height, & Hecke product height | `New/OneLift/HeckeValues/TwistedValueHeights.lean` | **Proved in full** (Sec. 4.1–4.3) |
| One-curve submultiplicativity, Lagrange 4-square unit cancellation, 1-copy span annihilation, near-pair & factorial bounds, & 12-copy assembly | `New/Derivatives/Sharpness/{OneCurve,LeastValuation,NearPairs,Cases,BoundAttained}.lean` | **Proved in full** (Sec. 5.1–5.3) |
| Inert $p+1$ vs. ramified degree-2 first-pole mechanism via Weierstrass ODE recursion | `New/Derivatives/FormalGroup/{FrobeniusCongruence,Exponent}.lean`, `Lib/CM/Integrality/LogTheta.lean` | **Proved in full** (Sec. 5.4; illustrated on $E_7$) |
| Sufficient scale-budget comparisons & five-inequality admissible witnesses | `FitTwistsExist.lean`, `AdmissibleData.lean`, `Magnitudes.lean`, `MainInequality.lean` | **Proved & certified** (Sec. 7) |
| Regular twist family (`exists_isRegularFamily`) | `FitTwistsExist.lean:517` | **Isolated interface I1** (Sec. 8.1) |
| Rallis/seesaw identities, archimedean trivial-lift norm, & projection contractivity off false lifts | `ThreeExchanges`, `PeriodsOfFalseLifts`, `AlgebraicPartSize`, `CentralAction` | **Isolated interface I2** (Sec. 8.1) |
| Comparison-operator tight-frame construction | `GluingMaps`, `LiftVolumeHeight.lean:350,554` | **Isolated interface I3** (Sec. 8.1) |
| Chain-determinant factorization & spanning auxiliary forms | `NormOfChain`, `SpanningForms` | **Isolated interface I4** (Sec. 8.1) |
| Quadratic $\theta$-integrality, Katz divisibility limit, & multivariate Frobenius normal-form couplings | `ThetaProducts`, `Couplings`, `Vacuum.Scale` | **Isolated interface I5** (Sec. 8.1) |
| Theorem B (`ShortAndEnough`) & explicit-formula zero criterion | `ShortAndEnough`, `Criterion`, `Data.Existence` | **Isolated interface I6** (Sec. 8.1) |

---

## 2. The `HeightLe` Calculus and the `TwistedLattice` Main Theorem

### 2.1 Prime-Indexed Logarithmic Heights (`Heights.lean`)

Let $\mathcal{P}$ denote the collection of pairs $\iota = (\ell, \iota_\ell)$ (`PrimePadicIso`, L30) where $\ell$ is a rational prime and $\iota_\ell : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ is a field isomorphism, equipped with the normalized $\ell$-adic absolute value $|\cdot|_\ell$ satisfying $|\ell|_\ell = \ell^{-1}$.

**Definition 2.1 (`HeightLe`, `Heights.lean:41`).** Let $h \in \mathbb{R}$ and $f : \mathcal{P} \to \mathbb{C}$. We write $\mathrm{HeightLe}(h, f)$ if there exist a nonzero scalar $H \in \mathbb{C}^\times$, a real number $\alpha \in \mathbb{R}$, and a function $e : \mathbb{N} \to \mathbb{R}_{\ge 0}$ such that:
1. *(Archimedean conjugate bound)* For every ring automorphism $\sigma \in \operatorname{Aut}(\mathbb{C})$, $|\sigma(H)| \le e^\alpha$.
2. *(Finite-place bound)* For every $\iota = (\ell, \iota_\ell) \in \mathcal{P}$, $|\iota_\ell(H \cdot f(\iota))|_\ell \le e^{e(\ell)}$.
3. *(Finite-sum budget)* For every finite set $T$ of rational primes, $\alpha + \sum_{\ell \in T} e(\ell) \le h$.

Crucially, $h$ and $\alpha$ **may be negative**, because $H$ can satisfy $|\sigma(H)| \ll 1$ across all $\sigma \in \operatorname{Aut}(\mathbb{C})$.

**Lemma 2.2 (Algebra and Positivity of `HeightLe`, `Heights.lean:53–234`).**
1. *(Logarithmic product formula, L53)* If $z \in \mathbb{C}^\times$ satisfies $|\sigma(z)| \le e^\alpha$ for all $\sigma \in \operatorname{Aut}(\mathbb{C})$ and $|\iota_\ell(z)|_\ell \le e^{e(\ell)}$ for all $\iota = (\ell, \iota_\ell) \in \mathcal{P}$ with $e(\ell) \ge 0$ and $\sum_{\ell \in T} e(\ell) \le S$ for every finite prime set $T$, then $0 \le \alpha + S$.
2. *(Monotonicity & multiplication, L77, L141, L159, L169)* If $\mathrm{HeightLe}(h_1, f_1)$ and $\mathrm{HeightLe}(h_2, f_2)$, then $\mathrm{HeightLe}(h_1 + h_2, f_1 f_2)$ (witnessed by $H_1 H_2$, $\alpha_1 + \alpha_2$, $e_1 + e_2$). Finite products add heights and $k$-th powers multiply heights by $k$.
3. *(Fundamental lower bound, `nonneg_of_one`, L191)* If $\mathrm{HeightLe}(h, \mathbf{1})$ holds for the constant function $\mathbf{1}(\iota) = 1$, then $h \ge 0$.
4. *(Negative-height witness, `of_mul_le`, L107; `neg_le_of_norm_map_le`, L225)* If $H \in \mathbb{C}^\times$ satisfies $|\sigma(H)| \le e^\alpha$ for all $\sigma$, $|\iota_\ell(H f(\iota))|_\ell \le e^{e(\ell)}$ for all $\iota$, and $\sum_{\ell \in T} e(\ell) \le E$, then $\mathrm{HeightLe}(\alpha + E, f)$. In particular, if $x \in \mathbb{C}^\times$ satisfies $|\sigma(x)| \ge e^\beta$ for all $\sigma$, setting $H = x^{-1}$ yields $\alpha = -\beta$.

*Proof.* For (1), if $z \in \mathbb{C}^\times$ were transcendental over $\mathbb{Q}$, choosing an integer $n > e^\alpha$ and extending a bijection between transcendence bases of $\mathbb{C}/\mathbb{Q}$ taking $z \mapsto n\pi$ gives $\sigma \in \operatorname{Aut}(\mathbb{C})$ with $|\sigma(z)| = n\pi > e^\alpha$, contradiction. Hence $z \in \overline{\mathbb{Q}}^\times$ lies in a finite Galois extension $K/\mathbb{Q}$ of degree $N$. Let $q := N_{K/\mathbb{Q}}(z) = \prod_{\tau \in \operatorname{Gal}(K/\mathbb{Q})} \tau(z) \in \mathbb{Q}^\times$, and let $T$ be the finite set of primes dividing the numerator or denominator of $q$. Extending each $\tau$ to $\operatorname{Aut}(\mathbb{C})$ gives $|q| \le e^{N\alpha}$. At each $\ell \in T$, choosing $\iota_\ell : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$, every $\iota_\ell \circ \tau$ is again an isomorphism $\mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$, so $|q|_\ell = \prod_\tau |\iota_\ell(\tau(z))|_\ell \le e^{N e(\ell)}$ (while $|q|_\ell = 1$ for $\ell \notin T$). By the product formula in $\mathbb{Q}^\times$,
$$1 = |q| \prod_{\ell \in T} |q|_\ell \le \exp\!\left(N\Bigl(\alpha + \sum_{\ell \in T} e(\ell)\Bigr)\right) \le e^{N(\alpha + S)},$$
forcing $0 \le \alpha + S$. Parts (2)–(4) follow directly; for (3), setting $f \equiv 1$ applies (1) to $z = H$, giving $0 \le \alpha + \sum_{\ell \in T} e(\ell) \le h$. $\square$

### 2.2 Definite Hermitian Twisted Lattices (`TwistedLattice.lean`)

**Definition 2.3 (`TwistedLattice`, `TwistedLattice.lean:109–158`).** A *twisted lattice* $L$ of dimension $d = \dim_{\mathbb{C}} V$ consists of a finite-dimensional $\mathbb{C}$-vector space $V$, a set of twists $\mathcal{T}$ with trivial twist $1 \in \mathcal{T}$ and admissibility predicate $\mathrm{IsAllowed}(\ell, \vartheta)$, for each $\vartheta \in \mathcal{T}$ a complex inner-product space $W_\vartheta$, a $\mathbb{C}$-linear lift $\Theta_\vartheta : V \to W_\vartheta$, for each $\iota = (\ell, \iota_\ell) \in \mathcal{P}$ an $\mathcal{O}_\iota$-submodule $\mathcal{L}_\vartheta(\iota) \subset W_\vartheta$ of $\iota$-integral vectors (where $\mathcal{O}_\iota := \{z \in \mathbb{C} : |\iota_\ell(z)|_\ell \le 1\}$), a finite coordinate index set $C$ (`Coord`), a $\mathbb{C}$-linear coordinate map $\mathrm{coord} : W_1 \to \mathbb{C}^C$, and a **single fixed rational matrix** $Q \in M_C(\mathbb{Q})$ (`gramMatrix`) that is positive definite as a Hermitian matrix over $\mathbb{C}$ (`posDef_gramMatrix`, hence symmetric), satisfying:
- **(A1, Gram determinant proportionality / volume):** Once an inner product on $V$ is fixed, define $\mathrm{vol}(\vartheta) := \det(\Theta_\vartheta^* \Theta_\vartheta) > 0$ (for injective $\Theta_\vartheta$); equivalently, for every basis $v = (v_1, \dots, v_d)$ of $V$ and every $\vartheta \in \mathcal{T}$,
  $$\frac{\det\bigl(\langle \Theta_\vartheta v_i, \Theta_\vartheta v_j \rangle_{W_\vartheta}\bigr)}{\mathrm{vol}(\vartheta)} = \frac{\det\bigl(\langle \Theta_1 v_i, \Theta_1 v_j \rangle_{W_1}\bigr)}{\mathrm{vol}(1)}.$$
- **(A2, Fixed rational-Gram coordinate inner product on $W_1$, `inner_eq`, L134):** For all $\varphi, \varphi' \in W_1$,
  $$\langle \varphi, \varphi' \rangle_{W_1} = \overline{\mathrm{coord}(\varphi)}^T Q\, \mathrm{coord}(\varphi') =: \bigl\langle \mathrm{coord}(\varphi),\, \mathrm{coord}(\varphi') \bigr\rangle_Q.$$
- **(A3, Conjugate-place $\ell$-adic integrality, `norm_inner_le_one`, L122):** Writing $\bar\iota := (\ell, \iota_\ell \circ \mathrm{conj}) \in \mathcal{P}$, whenever $\mathrm{IsAllowed}(\ell, \vartheta)$, $w' \in \mathcal{L}_\vartheta(\bar\iota)$, and $w \in \mathcal{L}_\vartheta(\iota)$, we have $|\iota_\ell(\langle w', w \rangle_{W_\vartheta})|_\ell \le 1$.
- **(A4, Twist-independent integral lattice, `integralVectors`, L146):** $V_{\mathrm{int}}(\iota) := \{v \in V : \forall \vartheta \in \mathcal{T},\; \mathrm{IsAllowed}(\ell, \vartheta) \implies \Theta_\vartheta(v) \in \mathcal{L}_\vartheta(\iota)\}$.

For any $\sigma \in \operatorname{Aut}(\mathbb{C})$ and $y \in V$, define the **coordinatewise $\sigma$-action** (`conjCoord`, L265) by
$$c_\sigma(y) := \sigma \circ \mathrm{coord}(\Theta_1 y) \in \mathbb{C}^C, \qquad \text{i.e. } c_\sigma(y)_a = \sigma\bigl(\mathrm{coord}(\Theta_1 y)_a\bigr) \quad (a \in C),$$
and the **$\sigma$-twisted squared norm** (`normSqAt`, L269) by $\|y\|_\sigma^2 := \langle c_\sigma(y), c_\sigma(y) \rangle_Q = \overline{c_\sigma(y)}^T Q\, c_\sigma(y) \ge 0$. Crucially, every $\sigma$-twisted inner product is evaluated in the **same fixed positive-definite rational Gram matrix $Q$** (relaxing $Q$ to a $\sigma$-dependent family breaks Lemma 2.4 and Theorem 2.7; see Countermodel `L0` in Section 6.1).

A tuple $y = (y_1, \dots, y_n)$ in $V$ has:
- **Index at most $\delta$** (`IndexLe y δ`, L159) if there exists $e : \mathbb{N} \to \mathbb{R}_{\ge 0}$ with $\sum_{\ell \in T} e(\ell) \log \ell \le \delta$ for every finite prime set $T$ such that for every $\iota = (\ell, \iota_\ell) \in \mathcal{P}$, some $\iota$-integral matrix $u \in M_n(\mathcal{O}_\iota)$ with $|\iota_\ell(\det u)|_\ell \ge \ell^{-e(\ell)}$ satisfies $\sum_j u_{ij} y_j \in V_{\mathrm{int}}(\iota)$ for every $i$.
- **Covolume at most $c$** (`CovolumeLe y c`, L275) if for every $\sigma \in \operatorname{Aut}(\mathbb{C})$, the $\sigma$-twisted Gram matrix $G_\sigma(y) := (\langle c_\sigma(y_i), c_\sigma(y_j) \rangle_Q)_{i,j}$ satisfies $|\det G_\sigma(y)| = \det G_\sigma(y) \le e^c$.

**Lemma 2.4 (Mixed Conjugate Pairing and Exterior Cauchy–Schwarz, `map_inner_lift_one` L283, `CovolumeLe.norm_map_det_gram_le` L294; see also [3]).** Writing $\overline{\sigma} := \mathrm{conj} \circ \sigma \circ \mathrm{conj} \in \operatorname{Aut}(\mathbb{C})$ (`conjAut σ`):
1. For all $u, w \in V$ and $\sigma \in \operatorname{Aut}(\mathbb{C})$,
   $$\sigma\bigl(\langle \Theta_1 u, \Theta_1 w \rangle_{W_1}\bigr) = \bigl\langle c_{\overline{\sigma}}(u),\, c_\sigma(w) \bigr\rangle_Q.$$
2. If $\mathrm{CovolumeLe}(y, c)$ holds for $y = (y_1, \dots, y_d)$, then $|\sigma(\det G(\Theta_1 y))| \le e^c$ for every $\sigma \in \operatorname{Aut}(\mathbb{C})$.

*Proof.* For (1), since $Q \in M_C(\mathbb{Q})$ has rational entries, $\sigma(Q_{ab}) = Q_{ab}$, and by definition $\sigma(\overline{z}) = \overline{\overline{\sigma}(z)}$ for all $z \in \mathbb{C}$. Applying $\sigma$ termwise to (A2) yields
$$\sigma\bigl(\langle \Theta_1 u, \Theta_1 w \rangle_{W_1}\bigr) = \sum_{a,b \in C} \sigma\bigl(\overline{\mathrm{coord}(\Theta_1 u)_a}\bigr)\, Q_{ab}\, \sigma\bigl(\mathrm{coord}(\Theta_1 w)_b\bigr) = \overline{c_{\overline{\sigma}}(u)}^T Q\, c_\sigma(w) = \bigl\langle c_{\overline{\sigma}}(u),\, c_\sigma(w) \bigr\rangle_Q.$$
For (2), applying (1) entrywise gives $\sigma(\det G(\Theta_1 y)) = \det(\langle c_{\overline{\sigma}}(y_i), c_\sigma(y_j) \rangle_Q) = \langle \omega_{\overline{\sigma}}, \omega_\sigma \rangle_{\bigwedge^d Q}$, where $\omega_\tau := c_\tau(y_1) \wedge \dots \wedge c_\tau(y_d) \in \bigwedge^d \mathbb{C}^C$ and $\langle \cdot, \cdot \rangle_{\bigwedge^d Q}$ is the **single** positive-definite Hermitian inner product on $\bigwedge^d \mathbb{C}^C$ induced by $Q$. By Cauchy–Schwarz in $(\bigwedge^d \mathbb{C}^C, \langle \cdot, \cdot \rangle_{\bigwedge^d Q})$,
$$\bigl|\sigma\bigl(\det G(\Theta_1 y)\bigr)\bigr|^2 \le \|\omega_{\overline{\sigma}}\|_{\bigwedge^d Q}^2 \cdot \|\omega_\sigma\|_{\bigwedge^d Q}^2 = \det G_{\overline{\sigma}}(y) \cdot \det G_\sigma(y) \le e^c \cdot e^c = e^{2c}.$$
Taking square roots completes the proof. $\square$

**Lemma 2.5 (Block Gram Splitting, `CovolumeLe.sumElim`, L330).** If $\mathrm{CovolumeLe}(y, c)$ holds for $y = (y_1, \dots, y_n)$ and $z = (z_1, \dots, z_{n'})$ satisfies $\|z_j\|_\sigma^2 \le e^{b_{\mathrm{short}}}$ for all $j$ and $\sigma \in \operatorname{Aut}(\mathbb{C})$, then $\mathrm{CovolumeLe}((y, z), c + n' b_{\mathrm{short}})$.

*Proof.* Apply Fischer's inequality $\det \begin{pmatrix} A & B \\ B^* & C \end{pmatrix} \le (\det A)(\det C)$ and Hadamard's inequality $\det C \le \prod_{j=1}^{n'} C_{jj}$ to the positive-semidefinite Gram matrix $G_\sigma(y, z)$. $\square$

**Lemma 2.6 (Conjugate-Place $\ell$-adic Carrying Bound, `norm_det_mul_det_gram_le_one`, L375; `norm_pow_mul_det_gram_le`, L412).** Let $v = (y, z)$ be a basis of $V$ ($n + n' = d$), $\iota = (\ell, \iota_\ell) \in \mathcal{P}$, and $\vartheta \in \mathcal{T}$ with $\mathrm{IsAllowed}(\ell, \vartheta)$. Suppose $u \in M_n(\mathbb{C})$ carries $y$ into $V_{\mathrm{int}}(\iota)$, $u' \in M_n(\mathbb{C})$ carries $y$ into $V_{\mathrm{int}}(\bar\iota)$, and $\gamma(\vartheta) \in \mathbb{C}^\times$ satisfies $\gamma(\vartheta)\Theta_\vartheta(z_j) \in \mathcal{L}_\vartheta(\iota) \cap \mathcal{L}_\vartheta(\bar\iota)$ for all $j$. Then
$$\bigl|\iota_\ell\bigl(\det(u) \cdot \overline{\det(u')} \cdot |\gamma(\vartheta)|^{2n'} \cdot \det G(\Theta_\vartheta v)\bigr)\bigr|_\ell \le 1.$$

*Proof.* Set $U = \operatorname{diag}(u, \gamma(\vartheta) I_{n'})$ and $U' = \operatorname{diag}(u', \gamma(\vartheta) I_{n'})$. Every $w_k := \sum_r U_{kr} \Theta_\vartheta(v_r)$ lies in $\mathcal{L}_\vartheta(\iota)$ and every $w'_j := \sum_r U'_{jr} \Theta_\vartheta(v_r)$ lies in $\mathcal{L}_\vartheta(\bar\iota)$. By sesquilinearity, $(\langle w'_j, w_k \rangle)_{j,k} = \overline{U'}\, G(\Theta_\vartheta v)\, U^T$. By Axiom (A3), every matrix entry has $\iota_\ell$-norm at most $1$; taking determinants via the ultrametric triangle inequality gives $|\iota_\ell(\overline{\det U'}\,\det G(\Theta_\vartheta v)\,\det U)|_\ell \le 1$. Substituting $\det U = \det(u)\gamma(\vartheta)^{n'}$ and $\overline{\det U'} = \overline{\det(u')}\,\overline{\gamma(\vartheta)}^{n'}$ yields the claim. $\square$

**Theorem 2.7 (`TwistedLattice.covolume_add_index_nonneg`, `TwistedLattice.lean:477`).** Assume $\Theta_1$ is injective, $v = (y, z)$ is a basis of $V$ ($n + n' = d$), $\theta : \mathcal{P} \to \mathcal{T}$ satisfies $\mathrm{IsAllowed}(\ell, \theta(\iota))$ for all $\iota = (\ell, \iota_\ell)$, $\mathrm{CovolumeLe}(y, c)$ and $\mathrm{IndexLe}(y, \delta)$ hold, and there exist $\gamma : \mathcal{T} \to \mathbb{C}^\times$ and $b_{\mathrm{short}}, b_{\mathrm{denom}}, b_{\mathrm{vol}} \in \mathbb{R}$ such that:
1. $\gamma(\vartheta)\Theta_\vartheta(z_j) \in \mathcal{L}_\vartheta(\iota)$ for all $j$, all $\iota = (\ell, \iota_\ell) \in \mathcal{P}$, and all $\vartheta$ with $\mathrm{IsAllowed}(\ell, \vartheta)$;
2. $\|z_j\|_\sigma^2 \le e^{b_{\mathrm{short}}}$ for all $j$ and $\sigma \in \operatorname{Aut}(\mathbb{C})$;
3. $\mathrm{HeightLe}(b_{\mathrm{denom}},\, \iota \mapsto |\gamma(\theta(\iota))|^{-2})$;
4. $\mathrm{HeightLe}(b_{\mathrm{vol}},\, \iota \mapsto \mathrm{vol}(1)/\mathrm{vol}(\theta(\iota)))$.

Then
$$0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}.$$

*Proof.* Put $H := \det G(\Theta_1 v) > 0$ (nonzero since $\Theta_1$ is injective and $v$ is a basis). By Lemmas 2.4–2.5, $|\sigma(H)| \le e^{c + n' b_{\mathrm{short}}}$ for every $\sigma \in \operatorname{Aut}(\mathbb{C})$. At every $\iota = (\ell, \iota_\ell) \in \mathcal{P}$, Axiom (A1) gives $H \cdot \mathrm{vol}(\theta(\iota))/\mathrm{vol}(1) = \det G(\Theta_{\theta(\iota)} v)$. Applying $\mathrm{IndexLe}(y, \delta)$ at both $\iota$ and $\bar\iota$ (both lie above $\ell$, so $|\iota_\ell(\det u)|_\ell \ge \ell^{-e(\ell)}$ and $|\iota_\ell(\overline{\det u'})|_\ell = |\bar\iota_\ell(\det u')|_\ell \ge \ell^{-e(\ell)}$), Lemma 2.6 yields
$$\bigl|\iota_\ell\bigl(|\gamma(\theta(\iota))|^{2n'} \cdot H \cdot \mathrm{vol}(\theta(\iota)) / \mathrm{vol}(1)\bigr)\bigr|_\ell \le \ell^{2 e(\ell)} = e^{2 e(\ell)\log \ell}.$$
Since $\sum_{\ell \in T} 2 e(\ell)\log \ell \le 2\delta$, Lemma 2.2(4) gives (`heightLe_pow_mul_det_gram`, L450)
$$\mathrm{HeightLe}\!\left(c + 2\delta + n' b_{\mathrm{short}},\; \iota \mapsto |\gamma(\theta(\iota))|^{2n'} \cdot \frac{\mathrm{vol}(\theta(\iota))}{\mathrm{vol}(1)}\right).$$
Multiplying by hypothesis (3) raised to the $n'$-th power and by hypothesis (4) cancels both $|\gamma(\theta(\iota))|^{2n'}$ and $\mathrm{vol}(\theta(\iota))/\mathrm{vol}(1)$, producing $\mathrm{HeightLe}(c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}, \mathbf{1})$. Applying `HeightLe.nonneg_of_one` (Lemma 2.2(3)) concludes the proof. $\square$

### 2.3 Macro-Level Impurity Separation (Experiment 1)

Theorem 2.7 explains at the macro level why the Post 103 irregular-prime impurity of untwisted Taylor coefficients does not obstruct Theorem C. Even when $Z(1) = \mathrm{vol}(1) = M_{\mathrm{reg}}^2 P_{\mathrm{irreg}}^2$ carries almost all of its logarithmic mass in irregular primes $P_{\mathrm{irreg}}$, any naive untwisted bound loses $2\log P_{\mathrm{irreg}}$; by contrast, a prime-adapted twist family $\xi_\iota$ with $Z(\xi_\iota) = 1$ witnesses $\mathrm{HeightLe}(-\log Z(1), \iota \mapsto Z(1)/Z(\xi_\iota))$ (via $H = Z(1)^{-1}$), recovering $c + 2\delta = \log Z(1)$ with zero slack. In `experiments/main_theorem_c/twisted_lattice_impurity.py` (80-dps `mpmath.iv`; full table in `DIAGNOSTICS.md` §2), four explicit definite Hermitian twisted lattices over $\mathbb{Q}(i)$ with irregular-prime shares ranging from $51.66\%$ ($\dim 2$) to $99.02\%$ ($\dim 4$, 17 irregular primes, $\log Z(1) = 395.3720$, regular-only deficit $391.4802$) all cancel identically to exact rational `1` with certified interval slack widths $\le 3.24 \times 10^{-78}$.

---

## 3. Proof of Theorem C (`LongForms`) and Single-Lift Volume Height (`LiftVolumeHeight`)

### 3.1 Target Lattice and Sufficient Near-Full-Rank Auxiliary Completion

In `New/Reduction/IntegralTargetForms.lean` (L64–118), `D.targetLattice` instantiates `TwistedLattice` on $\mathcal{T} = D.\mathrm{targetForms}$ ($d = \dim_{\mathbb{C}} \mathcal{T}$), with twist set $D.\mathrm{MFoldTwist}$, admissibility $\gcd(\ell, N(Q(\vartheta))) = 1$, injective $m$-fold composite theta lift $\Theta_\vartheta : \mathcal{T} \to \mathcal{F}(\vartheta)$ (`injective_lift_targetLattice`, L113), and volume $\mathrm{vol}(\vartheta) = D.\mathrm{chainDeterminant}(\vartheta)$ (`volume_targetLattice`, L108). Crucially, it realizes Axiom (A2) with a **single fixed positive-definite rational Gram matrix** (`IntegralTargetForms.lean:79–83, 102–105`): the finite coordinate set `Coord` (`ValueIndex`) pairs double-coset representatives $g_c$ ($c \in \Gamma \backslash G_f / K$, where $K$ is the trivial-twist level `lastResidueLevel 1`) with standard basis indices of the Weyl module; `coord` (`valueCoord`) evaluates $\varphi = \Theta_1 y$ at each $g_c$ in that basis; and `gramMatrix` (`valueMetric`, `posDef_valueMetric`) is the fixed positive-definite rational Weyl-module Gram matrix, identical across all cosets and automorphisms $\sigma$ because `classAut_lastResidueLevel_eq_bot` (L50) forces every stabilizer $\Gamma \cap g_c K g_c^{-1}$ to be trivial (`# = 1`). Thus `inner_eq_valueCoord` gives (A2), and `normSqAt_targetLattice` (L102) identifies $D.\mathrm{targetLattice}.\mathrm{normSqAt}(y, \sigma) = \|\Theta_1 y\|_\sigma^2$.

Given linearly independent $y_1, \dots, y_n \in \mathcal{T}$ with $n \ge (1 - b^{-3/2}) d$, Interface I4 (`LongForms.exists_span_isAuxiliaryForm_eq_top`, L59) supplies a spanning set of auxiliary forms $z_i$ and a scalar $\gamma : D.\mathrm{MFoldTwist} \to \mathbb{C}^\times$ such that $\|z_i\|_\sigma^2 \le e^{2 x_1^2 b^2}$ (`b_short = 2 x₁² b²`), $\gamma(\vartheta)\Theta_\vartheta(z_i)$ is $\iota$-integral whenever $\gcd(\ell, N(Q(\vartheta))) = 1$, and $|\gamma(\xi_\iota)|^{-2}$ factors as a power of $N(Q(\xi_\iota))$ times $2 m^2 t$ inverse ratios of ramified Hecke $L$-values (`HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio`, L108), giving height $b_{\mathrm{denom}} \le 2 m^2 t x_1 \le b$. Completing $y$ to a basis $(y, z)$ uses $n' = d - n$ auxiliary forms.

**Lemma 3.1 (Sufficient Auxiliary Completion Budget, `LongForms.mul_completion_cost_le`, L120).** Suppose $n + n' = d$, $n \ge (1 - 4/b^2) d$, and the scale hierarchy satisfies $4(2 x_1^2 + b^{-1}) \le b$ (implied by $x_1^{10^6} \le b$). Then
$$n'(2 x_1^2 b^2 + b) \le d \cdot b.$$

*Proof.* From $n' = d - n \le \frac{4}{b^2} d$, multiplying by $2 x_1^2 b^2 + b$ yields
$$n'(2 x_1^2 b^2 + b) \le \frac{4}{b^2} d(2 x_1^2 b^2 + b) = d \cdot 4(2 x_1^2 + b^{-1}) \le d \cdot b. \quad \square$$

**Remark 3.2 (Sufficiency of codimension allowance).** The codimension allowance $n'/d$ is strictly sufficient. Under the admissible inequality $x_1^{10^6} \le b$, the allowance $n'/d \le b^{-3/2}$ satisfies the completion budget $n'(2 x_1^2 b^2 + b) \le d \cdot b$ (verified to 80 dps in Experiment 4 and `L5`).

### 3.2 Compression Determinant Identity and Single-Lift Volume Height (`LiftVolumeHeight.lean`)

The chain determinant ratio telescopes into a product of $m$ single-lift Gram determinant ratios $Z_j(1)/Z_j(\xi_\iota^j)$ ($1 \le j \le m$), where $Z_j(\vartheta) := \det(\Theta_{\vartheta, j}^* \Theta_{\vartheta, j})$ for the $j$-th single theta lift $\Theta_{\vartheta, j} : \mathcal{G}_j \to \mathcal{F}_j(\vartheta)$ on the $d$-dimensional space of good forms $\mathcal{G}_j$.

**Lemma 3.3 (Compression Determinant Identity, `LiftVolumeHeight.normDet_sq_mul_det_compression`, L51).** Let $u : U \to V$ be an injective linear map between finite-dimensional complex inner-product spaces, $P : V \to \operatorname{im} u$ the orthogonal projection onto $\operatorname{im} u$, and $T \in \operatorname{End}_{\mathbb{C}}(V)$. Then
$$\det(u^* u) \cdot \det\bigl(P T|_{\operatorname{im} u}\bigr) = \det(u^* T u).$$

*Proof.* Let $e : U \xrightarrow{\sim} \operatorname{im} u$ be the isomorphism induced by $u$, and $S := P T|_{\operatorname{im} u}$. For all $x, y \in U$, since $u(x) \in \operatorname{im} u$ and $P$ is orthogonal projection onto $\operatorname{im} u$,
$$\langle x, (u^* T u)(y) \rangle = \langle u(x), T u(y) \rangle = \langle u(x), P T u(y) \rangle = \langle u(x), u(e^{-1} S e(y)) \rangle = \langle x, (u^* u)(e^{-1} S e)(y) \rangle.$$
Hence $u^* T u = (u^* u) \circ (e^{-1} S e)$; taking determinants gives $\det(u^* T u) = \det(u^* u)\det(S)$. $\square$

**Lemma 3.4 (Eigenvalue Determinant Bound & Maximal $\iota$-Integral Scaling, `LiftVolumeHeight.lean:73, 124`).**
1. *(L73, `norm_map_det_le_pow`)* Let $f : \mathbb{C} \to K$ be a ring homomorphism into a normed field and $T \in \operatorname{End}_{\mathbb{C}}(L)$ with $\dim_{\mathbb{C}} L = d$. If every eigenvalue $\alpha$ of $T$ satisfies $|f(\alpha)|_K \le B$, then $|f(\det T)|_K \le B^d$.
2. *(L124, `exists_smul_mem_integralForms_maximal`)* For every nonzero algebraic automorphic form $\varphi \in \mathcal{F}_j(\vartheta)$ and every $\iota = (\ell, \iota_\ell) \in \mathcal{P}$, there exists $c \in \mathbb{C}^\times$ such that $c \varphi$ is $\iota$-integral and any $\mu \in \mathbb{C}$ with $\mu (c \varphi)$ $\iota$-integral satisfies $|\iota_\ell(\mu)|_\ell \le 1$.

*Proof.* (1) Over $\mathbb{C}$, the characteristic polynomial splits into $d$ eigenvalues $\alpha_1, \dots, \alpha_d$ (with multiplicity); multiplicativity of $|\cdot|_K \circ f$ gives $|f(\det T)|_K = \prod_{i=1}^d |f(\alpha_i)|_K \le B^d$. (2) On a finite set of representatives $\{s_q\}$ of the double-coset space `StdClasses K` integral above $\ell$, the finite set $\{|\iota_\ell(\varphi(s_q)_i)|_\ell\}$ achieves a positive maximum at some $(q_0, i_0)$; setting $c := \varphi(s_{q_0})_{i_0}^{-1}$ normalizes the maximal coordinate norm to $1$, and the finite-order level character has $\ell$-adic norm $1$. $\square$

A **comparison operator** (`IsComparisonOperator j U`, L172, constructed in Interface I3) is a family $U_\vartheta \in \operatorname{End}_{\mathbb{C}}(\mathcal{F}_j(\vartheta))$ satisfying:
- **(C1)** $\rho_\vartheta := \mathrm{heckeValueProd}_j(\vartheta)/\mathrm{heckeValueProd}_j(1) \ne 0$;
- **(C2)** There exists a positive-definite operator $U_0 \in \operatorname{End}(\mathcal{G}_j)$, independent of $\vartheta$, such that $\langle \Theta_{\vartheta, j} y', U_\vartheta \Theta_{\vartheta, j} y \rangle = \rho_\vartheta \langle y', U_0 y \rangle$;
- **(C3, False-lift orthogonality)** For every $z \in \operatorname{im} \Theta_{\vartheta, j}$, $U_\vartheta z$ is orthogonal to all false lifts (`IsOrthogonalToFalseLifts`);
- **(C4)** If $\gcd(\ell, N(Q(\vartheta))) = 1$, then $U_\vartheta$ preserves $\iota$-integral forms;
- **(C5)** For all $\varphi \in \mathcal{F}_j(1)$ and $\sigma \in \operatorname{Aut}(\mathbb{C})$, $\|U_1 \varphi\|_\sigma^2 \le e^{6A} \|\varphi\|_\sigma^2$, where $A := f m b \log^2 b$.

Set $\Delta(\vartheta) := \det(P_\vartheta U_\vartheta|_{\operatorname{im} \Theta_{\vartheta, j}})$ (`(liftCompression U ϑ).det`, L610).

**Theorem 3.5 (Single-Lift Volume Height, `LiftVolumeHeight.lean:625–780`).** Let $U$ be a comparison operator for lift $j$, and let $\theta : \mathcal{P} \to D.\mathrm{MFoldTwist}$ be a regular family (`IsRegularFamily`, `FitTwists.lean:229`, Interface I1: coprimality $\gcd(\ell, N(Q(\theta(\iota)))) = 1$, ramified-pair height $\le x_1$, and projection-clearing denominator bound $\beta : \mathbb{N} \to \mathbb{R}_{\ge 0}$ with $\sum_{\ell \in T} \beta(\ell) \le \mathrm{denominatorBudget} = \frac{f a \log^3 b}{m k}$). Then:
1. *(Constant cancellation, L625)* With $C = \det(U_0) \ne 0$ independent of $\vartheta$, $Z_j(\vartheta) \Delta(\vartheta) = C \rho_\vartheta^d$ for all $\vartheta$, so $Z_j(1)/Z_j(\vartheta) = (\Delta(\vartheta)/\Delta(1)) \cdot \rho_\vartheta^{-d}$.
2. *(Archimedean compression bound, L695)* For all $\sigma \in \operatorname{Aut}(\mathbb{C})$, $|\sigma(\Delta(1))| \le e^{3 d A}$.
3. *($\ell$-adic compression bound, L652)* For all $\iota = (\ell, \iota_\ell) \in \mathcal{P}$ with $\vartheta = \theta(\iota)^j$, $|\iota_\ell(\Delta(\vartheta))|_\ell \le e^{d r \beta(\ell)}$.
4. *(Single-lift height, `heightLe_liftDeterminant_ratio`, L729)* Assuming Corollary 4.5 ($\mathrm{HeightLe}(10 m x_1 + k(6\,\mathrm{denomBudget} - \mathrm{directionAmount}), \iota \mapsto \rho_{\theta(\iota)^j}^{-1})$), we have
   $$\mathrm{HeightLe}\!\left(d k\bigl(\log b \cdot \mathrm{denominatorBudget} - \mathrm{directionAmount}\bigr),\; \iota \mapsto \frac{Z_j(1)}{Z_j(\theta(\iota)^j)}\right).$$

*Proof.*
- **(1)** By (C2), $\Theta_{\vartheta, j}^* U_\vartheta \Theta_{\vartheta, j} = \rho_\vartheta U_0$ with $C := \det(U_0) > 0$. Lemma 3.3 applied to $u = \Theta_{\vartheta, j}$ and $T = U_\vartheta$ gives $Z_j(\vartheta)\Delta(\vartheta) = C \rho_\vartheta^d$; dividing the $\vartheta = 1$ identity ($\rho_1 = 1$) by the general $\vartheta$ identity cancels $C$.
- **(2)** Let $\alpha \in \mathbb{C}$ be an eigenvalue of $P_1 U_1|_{\operatorname{im} \Theta_{1,j}}$ with eigenvector $z \ne 0$. Because $U_1 z$ is orthogonal to all false lifts by (C3), `normSqAt_starProjection_range_goodLift_le` (L599, Interface I2) gives $\|P_1(U_1 z)\|_\sigma^2 \le \|U_1 z\|_\sigma^2$ at every $\sigma \in \operatorname{Aut}(\mathbb{C})$ (compare obstruction `L4a` in Section 6.2). Combined with (C5), $|\sigma(\alpha)|^2 \|z\|_\sigma^2 = \|P_1(U_1 z)\|_\sigma^2 \le e^{6A} \|z\|_\sigma^2$, so $|\sigma(\alpha)| \le e^{3A}$, and Lemma 3.4(1) yields $|\sigma(\Delta(1))| \le e^{3 d A}$.
- **(3)** By `ClearsProjection` (`FitTwists.lean:164`), there exists $\Lambda \in \operatorname{End}(\operatorname{im} \Theta_{\vartheta, j})$ with $|\iota_\ell(\det \Lambda)|_\ell \ge e^{-d r \beta(\ell)}$ sending $P_\vartheta y$ to an $\iota$-integral form whenever $y$ is $\iota$-integral and orthogonal to false lifts. For any eigenvalue $\alpha$ of $\Lambda P_\vartheta U_\vartheta|_{\operatorname{im} \Theta_{\vartheta, j}}$ with eigenvector $z \ne 0$, pick $c \in \mathbb{C}^\times$ via Lemma 3.4(2) so $c z$ is maximal $\iota$-integral. By (C4) and (C3), $U_\vartheta(c z)$ is $\iota$-integral and orthogonal to false lifts, so $\alpha(c z) = \Lambda P_\vartheta U_\vartheta(c z)$ is $\iota$-integral; maximality forces $|\iota_\ell(\alpha)|_\ell \le 1$. By Lemma 3.4(1), $|\iota_\ell(\det(\Lambda)\Delta(\vartheta))|_\ell \le 1$, so $|\iota_\ell(\Delta(\vartheta))|_\ell \le e^{d r \beta(\ell)}$ (compare obstruction `L4b` in Section 6.2).
- **(4)** Witnessing $H = \Delta(1) \ne 0$, parts (2)–(3) and Lemma 2.2(4) yield $\mathrm{HeightLe}(d(3A + r\,\mathrm{denomBudget}), \iota \mapsto \Delta(\theta(\iota)^j)/\Delta(1))$. Multiplying by the $d$-th power of Corollary 4.5 gives total height
  $$d\Bigl(3A + (r + 6k)\,\mathrm{denomBudget} + 10 m x_1 - k \cdot \mathrm{directionAmount}\Bigr).$$
  Under the five admissible scale inequalities ($r \le 2k$, $A = f m b \log^2 b$, $\mathrm{denomBudget} = f a \log^3 b/(m k)$, $m \le 2\sqrt{x}$), each of $3A$, $(r + 6k)\,\mathrm{denomBudget}$, and $10 m x_1$ is strictly smaller than $\frac{1}{3} k \log b \cdot \mathrm{denomBudget}$ (verified at both certified admissible witnesses in Section 7.1, with log-ratios $\le -10^{13}$). Thus the height is at most $d k(\log b \cdot \mathrm{denomBudget} - \mathrm{directionAmount})$. $\square$

### 3.3 Chain Telescoping and Proof of Theorem C (`LongForms.lean:162–248`)

**Theorem 3.6 (Theorem C — *Integral Forms Are Long*, `LongForms.integral_forms_long`, L214).** Assume the regular family $\theta$ (Interface I1) and the chain-determinant factorization (Interface I4, `NormOfChain`):
$$\frac{Z(1)}{Z(\vartheta)} = \left(N(Q(\vartheta))^{e/2} \prod_{1 \le i < j \le m} \mathrm{quotientRatio}_{i,j}(\vartheta)\right)^{-d} \prod_{j=1}^m \frac{Z_j(1)}{Z_j(\vartheta)},$$
where each $\mathrm{quotientRatio}_{i,j}$ is a product of $t$ ramified Hecke $L$-value ratios. Then for every linearly independent family $y_1, \dots, y_n \in \mathcal{T}$ with $n \ge (1 - 4/b^2) d$, $\mathrm{IndexLe}(y, \delta)$, and $\mathrm{CovolumeLe}(y, c)$,
$$d\bigl(\mathrm{mainAmount} - 3 f a \log^4 b\bigr) \le c + 2\delta.$$

*Proof.* Since $k \log b \cdot \mathrm{denominatorBudget} = f a \log^4 b / m$, taking the product of Theorem 3.5(4) over $j = 1, \dots, m$ via Lemma 2.2(2) and using $\mathrm{mainAmount} = m k \cdot \mathrm{directionAmount}$ gives height $d(f a \log^4 b - \mathrm{mainAmount})$ for $\prod_{j=1}^m Z_j(1)/Z_j(\theta(\iota)^j)$. By `HasSmallRatios`, the inverse of the chain scalar has height at most $m^2 t x_1 \le b$, so its $d$-th power has height at most $d b$. Multiplying produces (`heightLe_chainDeterminant_one_div`, L180)
$$\mathrm{HeightLe}\!\left(d\bigl(b + f a \log^4 b - \mathrm{mainAmount}\bigr),\; \iota \mapsto \frac{Z(1)}{Z(\theta(\iota))}\right).$$
Completing $y$ by $n' = d - n$ auxiliary forms with $b_{\mathrm{short}} = 2 x_1^2 b^2$ and $b_{\mathrm{denom}} = b$, Theorem 2.7 yields
$$0 \le c + 2\delta + n'(2 x_1^2 b^2 + b) + d\bigl(b + f a \log^4 b - \mathrm{mainAmount}\bigr).$$
Applying Lemma 3.1 ($n'(2 x_1^2 b^2 + b) \le d b$) and $b \le f a \log^4 b$ yields $0 \le c + 2\delta + d(3 f a \log^4 b - \mathrm{mainAmount})$. $\square$

---

## 4. Four-Factor Rank-One Hecke $L$-Value Ratio Heights (`TwistedValueHeights`)

We now prove the two elementary algebraic lemmas of `TwistedValueHeights.lean`, construct the uniform scalar $c_0$ and pairing bound (4.1) explicitly from the stated interfaces, and assemble the four-factor height bound feeding Theorem 3.5(4).

### 4.1 Pontryagin Averaging and Multiplicative Pigeonhole

**Lemma 4.1 (Ultrametric Pontryagin Character Averaging, `TwistedValueHeights.lean:101`).** Let $G = G_f(E, 1) / (\Gamma \cdot K)$ be a finite abelian class group (with trivial stabilizers), $s : G_f(E, 1) \to \mathbb{C}$ any function, and $\iota_\ell : \mathbb{C} \to \mathbb{C}_\ell$ a ring homomorphism into an ultrametric normed field. Writing $z := \mathrm{rep}(1_G)^{-1}$, there exists a character $\chi \in \widehat{G}$ such that
$$\bigl|\iota_\ell(s(1))\bigr|_\ell \le \left|\iota_\ell\!\left(\frac{1}{|G|} \sum_{g \in G} \chi(g)\, s(\mathrm{rep}(g) z)\right)\right|_\ell.$$

*Proof.* By character orthogonality on $G$, $\sum_{\chi \in \widehat{G}} \chi(g) = |G|\,\mathbf{1}_{g = 1_G}$. Putting $T(\chi) := \frac{1}{|G|} \sum_{g \in G} \chi(g) s(\mathrm{rep}(g) z)$, we get $\sum_{\chi \in \widehat{G}} T(\chi) = s(\mathrm{rep}(1_G) z) = s(1)$. Applying the ultrametric triangle inequality in $\mathbb{C}_\ell$ yields $|\iota_\ell(s(1))|_\ell \le \max_{\chi \in \widehat{G}} |\iota_\ell(T(\chi))|_\ell$. $\square$

*Remark (Normalization necessity when $\ell \mid |G|$).* Dividing by $|G|$ is strictly necessary when $\ell \mid |G|$: in `cm_curve_multicopy_attainment.py` over $G = \mathbb{Z}/4\mathbb{Z}$ at $p = 2 \mid 4$, $s = (\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, \frac{1}{2})$ has $v_2(s(0)) = -1$, while unnormalized sums give $v_2 \ge +1 > -1$, whereas the normalized average restores $v_2(T(1)) = v_2(2/4) = -1$.

**Lemma 4.2 (Multiplicative Pigeonhole, `TwistedValueHeights.lean:160`).** Let $G$ be a finite group, $F$ a normed field, $\iota : \mathbb{C} \to F$ a ring homomorphism, and $a, b : G \to \mathbb{C}$, $V \in \mathbb{C}$ satisfy $V^{|G|} = \prod_{\chi \in G} a(\chi) b(\chi)$. Then for every $\psi \in G$, there exist $\varphi, \chi \in G$ with $\varphi \chi = \psi$ such that
$$|\iota(V)|_F \le |\iota(a(\varphi) b(\chi))|_F.$$

*Proof.* Since $\chi \mapsto \psi \chi^{-1}$ permutes $G$,
$$|\iota(V)|_F^{|G|} = \prod_{\chi \in G} |\iota(a(\psi \chi^{-1}) b(\chi))|_F \le \left(\max_{\chi \in G} |\iota(a(\psi \chi^{-1}) b(\chi))|_F\right)^{|G|}.$$
Taking $|G|$-th roots and putting $\varphi := \psi \chi_*^{-1}$ for a maximizer $\chi_* \in G$ gives the result. $\square$

### 4.2 Explicit Construction of the Uniform Scalar $c_0$ (`exists_isTestForm_le_norm_inner_trivialLift`, L700)

Let $p = (\nu, z)$ be a main pair for lift $j$ (`IsMainPair`, `FitTwists.lean:124`), so its rank-one theta lift $\varphi_\vartheta := \mathrm{trivialLift}_p(\vartheta)$ lives on $U(2z)$ with $2z > 20$. Let $q_2$ be an auxiliary critical pair with empty row on `Fin 4` (`HasEmptyRow (Fin 4)`), and let $G := \mathrm{tameChars}$ be the finite abelian group of tame characters at the chosen level places.

**Proposition 4.3 (Uniform Scalar $c_0$ and $\ell$-Adic Pairing Lower Bound, `TwistedValueHeights.lean:665–845`).** Assume Theorem 5.9 (12-copy valuation attainment `exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`), the empty-row existence and algebraic-part archimedean bound $|\sigma(q.\mathrm{iap}(1))| \le e^{x^{34}}$ (`exists_hasEmptyRow`, `norm_map_integralAlgebraicPart_le`), and the 4-block seesaw test-form pairing identity (`exists_isTestForm_inner_kernelForm_eq`, L571, Interface I2). Then there exists a single nonzero scalar $c_0 \in \mathbb{C}^\times$, **independent of $(\ell, \iota_\ell, \vartheta)$**, such that:
1. For every $\sigma \in \operatorname{Aut}(\mathbb{C})$, $|\sigma(c_0)| \le \exp(f(m/k) b + 3 x^{34}) \le \exp(\mathrm{denominatorBudget})$.
2. For every prime $\ell$, every embedding $\iota_\ell : \mathbb{C} \hookrightarrow \mathbb{C}_\ell$, and every twist $\vartheta$ with $\gcd(\ell, N(Q(\vartheta))) = 1$, there exists an $\iota_\ell$-integral test form $\Xi$ on $U(2z)$ satisfying
   $$\bigl|\iota_\ell\bigl(c_0 \cdot q_2.\mathrm{ratio}(\vartheta)\bigr)\bigr|_\ell \cdot \ell^{-S_\ell} \le \bigl|\iota_\ell\bigl(\langle \Xi, \varphi_\vartheta \rangle\bigr)\bigr|_\ell, \tag{4.1}$$
   where $S_\ell := D.\mathrm{localPrimeSumTotal}(\ell)$.

*Proof.* Split the $2z$ indices of $U(2z)$ into four blocks of sizes $12$, $4$, $4$, and $2z - 20$ (the $12$-copy derivative block, the twist-absorbing block $q_2$, and two character-factoring blocks).

**Step 1 (Constructing $c_0$ and bounding $|\sigma(c_0)|$).** For every $\chi \in G = \mathrm{tameChars}$, `exists_hasEmptyRow` provides empty-row critical pairs $q_1(\chi)$ on `Fin (2z - 20)` and $q_3(\chi)$ on `Fin 4` matching $\chi$, whose untwisted integral algebraic parts $a_1(\chi) := q_1(\chi).\mathrm{iap}(1)$ and $a_3(\chi) := q_3(\chi).\mathrm{iap}(1)$ are nonzero and satisfy $|\sigma(a_i(\chi))| \le e^{x^{34}}$ for all $\sigma \in \operatorname{Aut}(\mathbb{C})$.
- Set $L_{\mathrm{twist}} := q_2.\mathrm{iap}(1) \in \mathbb{C}^\times$, so $|\sigma(L_{\mathrm{twist}})| \le e^{x^{34}}$.
- Choose a $|G|$-th root $L \in \mathbb{C}^\times$ of $\prod_{\chi \in G} a_3(\chi) a_1(\chi)$ (`exists_root_prod_integralAlgebraicPart`, L665). Applying Lemma 4.2 to $\iota = \sigma \in \operatorname{Aut}(\mathbb{C})$ and $\psi = 1$ selects $\varphi, \chi \in G$ with $|\sigma(L)| \le |\sigma(a_3(\varphi) a_1(\chi))| \le e^{2 x^{34}}$.
- Since the jet degrees $l_\tau := p.\mathrm{negWeight}(\tau) - p.z$ satisfy $\kappa_\tau \le l_\tau \le \kappa_\tau + x^{42}$, Theorem 5.9 (`BoundAttained.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`) provides $t \in \mathbb{C}^\times$ satisfying $|\sigma(t)| \le \exp(f(m/k) b)$ for all $\sigma \in \operatorname{Aut}(\mathbb{C})$.

Define $c_0 := t \cdot L_{\mathrm{twist}} \cdot L \ne 0$. Multiplying the three archimedean bounds gives $|\sigma(c_0)| \le \exp(f(m/k) b + 3 x^{34}) \le \exp(\mathrm{denominatorBudget})$ (the last inequality follows from the admissible scale hierarchy, `TwistedValueHeights.lean:880`).

**Step 2 (Selecting $\Xi$ and proving the $\ell$-adic pairing identity).** Fix $(\ell, \iota_\ell)$ and $\vartheta$ with $\gcd(\ell, N(Q(\vartheta))) = 1$, and let $N := |\mathrm{StdClasses}(\mathrm{chosenLevel})| \in \mathbb{Z}_{\ge 1}$. On the first block ($12$ copies), Theorem 5.9 gives a multi-index $\alpha$ of per-place totals $\sum_{b=1}^{12} \alpha_{\tau, b} = l_\tau$ and a point $x_0$ such that the kernel function $s(g) := \mathrm{modKernel}(\cdots, x_0, \alpha; g)$ satisfies
$$\ell^{-S_\ell} \le |\iota_\ell(c)|_\ell \cdot |\iota_\ell(s(1))|_\ell, \qquad c := \frac{V^{12}}{t} \cdot T \cdot J,$$
where $V := P.\mathrm{vacuumScale}(s)$, $J := (\overline{\pi_M}\cdot P.\mathrm{jetScale}(s))^{|l|}$, and $T := \bigl(\prod_\tau l_\tau!\bigr) / \bigl(\prod_{\tau,b} \alpha_{\tau,b}!\bigr)$ (`TwistedValueHeights.lean:781–786`).
- By Lemma 4.1 (Pontryagin averaging), there exist a translate $z$ and a tame character $\psi \in G$ whose normalized class sum $A := \frac{1}{N} \sum_g \psi(\det(g z)) s(g z)$ satisfies $|\iota_\ell(s(1))|_\ell \le |\iota_\ell(A)|_\ell$.
- By Lemma 4.2 (multiplicative pigeonhole at $\iota_\ell$), there exist $\psi_3, \psi_1 \in G$ with $\psi_3 \psi_1 = \psi$ such that, writing $W := a_3(\psi_3) a_1(\psi_1)$, we have $|\iota_\ell(L)|_\ell \le |\iota_\ell(W)|_\ell$.
- Invoking the 4-block seesaw test-form constructor `exists_isTestForm_inner_kernelForm_eq` (L571, Interface I2) on $(q_1(\psi_1), q_2, q_3(\psi_3))$ with character $\chi_0 / \psi$ yields an $\iota_\ell$-integral test form $\Xi$ on $U(2z)$ such that for every $g \in G_f(E, 1)$,
  $$\langle \Xi, \mathrm{kernelForm}(g) \rangle \cdot N^3 V^{2z - 12} = T \cdot W \cdot q_2.\mathrm{iap}(\vartheta) \cdot \psi(\det g)\, s(g).$$
Summing over the $N$ classes (using adjointness of `trivialLift` as the class sum of `kernelForm(g z)`) gives $I \cdot N^3 V^{2z-12} = T \cdot W \cdot q_2.\mathrm{iap}(\vartheta) \cdot (A \cdot N)$ for $I := \langle \Xi, \mathrm{lValueData.trivialLift} \rangle$. Since $\langle \Xi, \varphi_\vartheta \rangle = V^{2z} J I = V^{12} V^{2z-12} J I$, $c = (V^{12}/t) T J$, and $q_2.\mathrm{ratio}(\vartheta) = q_2.\mathrm{iap}(\vartheta)/L_{\mathrm{twist}}$, substituting cancels $V^{2z-12}$ and $t$ to yield the exact identity (`TwistedValueHeights.lean:797–839`):
$$t \cdot L_{\mathrm{twist}} \cdot W \cdot (c \cdot A) = N^2 \cdot \frac{\langle \Xi, \varphi_\vartheta \rangle}{q_2.\mathrm{ratio}(\vartheta)}.$$
Finally, chaining the three $\ell$-adic inequalities and using $|N^2|_\ell \le 1$ (since $N \in \mathbb{Z}_{\ge 1}$) gives
$$|\iota_\ell(c_0)|_\ell \cdot \ell^{-S_\ell} = |\iota_\ell(t L_{\mathrm{twist}})|_\ell \, |\iota_\ell(L)|_\ell \cdot \ell^{-S_\ell} \le |\iota_\ell(t L_{\mathrm{twist}})|_\ell \, |\iota_\ell(W)|_\ell \, |\iota_\ell(c)|_\ell \, |\iota_\ell(A)|_\ell = \left|\iota_\ell\!\left(N^2 \frac{\langle \Xi, \varphi_\vartheta \rangle}{q_2.\mathrm{ratio}(\vartheta)}\right)\right|_\ell \le \left|\iota_\ell\!\left(\frac{\langle \Xi, \varphi_\vartheta \rangle}{q_2.\mathrm{ratio}(\vartheta)}\right)\right|_\ell.$$
Multiplying through by $|\iota_\ell(q_2.\mathrm{ratio}(\vartheta))|_\ell$ proves (4.1). $\square$

### 4.3 Exact Four-Factor Factorization (`heightLe_inv_ratio`, L860)

Let $q_2$ be chosen over $D.\chi_M$ so that $q_2$ is ramified (`h_ram`, L876), and set $\rho(\iota) := q_2.\mathrm{ratio}(\theta(\iota)^j) \in \mathbb{R}^\times$.

**Theorem 4.4 (Main-Pair Inverse Ratio Height, `TwistedValueHeights.heightLe_inv_ratio`, L860).** Under a regular family $\theta$, for every main pair $p = (\nu, z)$ of lift $j$,
$$\mathrm{HeightLe}\!\left(6 \cdot \mathrm{denominatorBudget} - \mathrm{directionAmount},\; \iota \mapsto \bigl(p.\mathrm{ratio}(\theta(\iota)^j)\bigr)^{-1}\right).$$

*Proof.* By the rank-one Rallis inner-product formula (`ratio_eq_algPart_div`, Interface I2), writing $\varphi_\iota := \varphi_{\theta(\iota)^j}$,
$$\bigl(p.\mathrm{ratio}(\theta(\iota)^j)\bigr)^{-1} = N(Q)^{2z-1} \cdot \frac{\|\varphi_1\|^2}{\|\varphi_\iota\|^2}.$$
Applying Proposition 4.3 at both $\iota = (\ell, \iota_\ell)$ and its conjugate $\bar\iota = (\ell, \iota_\ell \circ \mathrm{conj})$ (and using $\overline{\rho(\iota)} = \rho(\iota)$) produces $\iota$-integral test forms $\Xi_\iota, \Xi'_\iota$ satisfying
$$\bigl|\iota_\ell(c_0 \bar{c}_0 \rho(\iota)^2)\bigr|_\ell \cdot \ell^{-2 S_\ell} \le \bigl|\iota_\ell\bigl(\langle \Xi_\iota, \varphi_\iota \rangle \langle \varphi_\iota, \Xi'_\iota \rangle\bigr)\bigr|_\ell. \tag{4.2}$$
Let $\mathrm{pr}$ be orthogonal projection onto $\mathbb{C} \cdot \varphi_\iota$; since $\mathrm{pr}(w) = \frac{\langle \varphi_\iota, w \rangle}{\|\varphi_\iota\|^2} \varphi_\iota$, we have $\langle \mathrm{pr}\,\Xi_\iota, \mathrm{pr}\,\Xi'_\iota \rangle = \langle \Xi_\iota, \varphi_\iota \rangle \langle \varphi_\iota, \Xi'_\iota \rangle / \|\varphi_\iota\|^2$. Since the numerator is nonzero by (4.2), we obtain the exact four-factor identity:
$$\bigl(p.\mathrm{ratio}(\theta(\iota)^j)\bigr)^{-1} = N(Q)^{2z-1} \cdot \underbrace{\|\varphi_1\|^2}_{\text{Factor 1}} \cdot \underbrace{\langle \mathrm{pr}\,\Xi_\iota, \mathrm{pr}\,\Xi'_\iota \rangle}_{\text{Factor 2}} \cdot \underbrace{\rho(\iota)^{-2}}_{\text{Factor 3}} \cdot \underbrace{\frac{\rho(\iota)^2}{\langle \Xi_\iota, \varphi_\iota \rangle \langle \varphi_\iota, \Xi'_\iota \rangle}}_{\text{Factor 4}}.$$
Because $N(Q)^{2z-1} \in \mathbb{Z}_{\ge 1}$ has $\ell$-adic norm $\le 1$, it contributes $0$ to the height. Bounding each factor:
- **Factor 1 (`heightLe_norm_trivialLift_sq`, Interface I2):** Purely archimedean conjugates of $\|\varphi_1\|^2$ (witness $H = \|\varphi_1\|^{-2}$) give height $\le 1 \cdot \mathrm{denomBudget} - \sum_{\tau \in \Phi} \mathrm{jetSize}(\kappa_\tau)$. *(This is the sole source of the negative height, independent of any $\ell$-adic purity of $\varphi_1$.)*
- **Factor 2 (Projection denominator):** By `HasDenominatorsLe` (`FitTwists.lean:180`, from `IsRegularFamily`), $|\iota_\ell(\langle \mathrm{pr}\,\Xi_\iota, \mathrm{pr}\,\Xi'_\iota \rangle)|_\ell \le e^{\gamma(\ell)}$ with $\sum_\ell \gamma(\ell) \le \mathrm{denomBudget}$, giving height $\le 1 \cdot \mathrm{denomBudget}$ ($H = 1$).
- **Factor 3 (Auxiliary ramified ratio):** Since $q_2$ is ramified, `IsRegularFamily` gives height $\le x_1 \le \mathrm{denomBudget}$ for $\rho(\iota)^{-1}$, hence $\le 2 \cdot \mathrm{denomBudget}$ for $\rho(\iota)^{-2}$.
- **Factor 4 (Pairing denominator):** Witnessing $H = c_0 \bar{c}_0$, Proposition 4.3(1) gives $|\sigma(H)| \le e^{2\,\mathrm{denomBudget}}$ for all $\sigma \in \operatorname{Aut}(\mathbb{C})$, while (4.2) gives $|\iota_\ell(H \cdot \text{Factor 4})|_\ell \le \ell^{2 S_\ell}$. Summing over primes via `sum_localPrimeSumTotal_mul_log_le` ($\sum_{\ell \in T} 2 S_\ell \log \ell \le \sum_{\tau \in \Phi} \mathrm{primeSum}(\kappa_\tau, \tau)$) gives height $\le 2 \cdot \mathrm{denomBudget} + \sum_{\tau \in \Phi} \mathrm{primeSum}(\kappa_\tau, \tau)$.

Adding the four heights via Lemma 2.2(2) yields $(1 + 1 + 2 + 2)\,\mathrm{denomBudget} - \sum_\tau (\mathrm{jetSize}(\kappa_\tau) - \mathrm{primeSum}(\kappa_\tau, \tau)) = 6\,\mathrm{denomBudget} - \mathrm{directionAmount}$. $\square$

**Corollary 4.5 (`TwistedValueHeights.heightLe_inv_heckeValueProd_div`, L1066).** For every lift index $1 \le j \le m$,
$$\mathrm{HeightLe}\!\left(10 m x_1 + k\bigl(6\,\mathrm{denominatorBudget} - \mathrm{directionAmount}\bigr),\; \iota \mapsto \left(\frac{\mathrm{heckeValueProd}_j(\theta(\iota)^j)}{\mathrm{heckeValueProd}_j(1)}\right)^{-1}\right).$$

*Proof.* By `exists_heckeValueProd_eq_mul_prod_ratio` (L1025), $\mathrm{heckeValueProd}_j(\vartheta)/\mathrm{heckeValueProd}_j(1)$ equals $N(Q)^e$ times the square of a product of $|A| = k/2$ main-pair ratios and $|B| = 5m$ ramified-pair ratios. Multiplying heights from Theorem 4.4 and `IsRegularFamily`, squaring via Lemma 2.2(2), and absorbing $N(Q)^{-e}$ (unit at coprime $\ell$) gives $2(\frac{k}{2}(6\,\mathrm{denomBudget} - \mathrm{directionAmount}) + 5 m x_1)$. $\square$

---

## 5. Multi-Copy Local Valuation Attainment ($12 = 6 + 6$ Copies) and Formal-Group Pole Mechanics

We now give complete prose proofs of the local valuation attainment input used in Proposition 4.3 (`OneCurve`, `LeastValuation`, `NearPairs`, `Cases`, `BoundAttained`), followed by the exact formal-group ODE proof of the non-split first-pole law and finite single-curve checks on `CMLattice 7`.

### 5.1 One-Curve Submultiplicativity and Katz–Hurwitz Attainment (`OneCurve.lean`)

**Lemma 5.1 (`OneCurve.lean:45, 83, 133, 165, 258`).** Let $\mathcal{O}_{\mathbb{C}_p}[[y(z)]] \subset \mathbb{C}_p[[z]]$ be the ring of $p$-integral power series in the formal-group parameter $y(z) = z + O(z^2)$ of a CM elliptic curve over $\mathcal{O}_{\mathbb{C}_p}$, and put
$$c(n) := \sup_{g \in \mathcal{O}_{\mathbb{C}_p}[[y]]} \bigl|n!\,[z^n] g(z)\bigr|_p \in [0, 1] \qquad (n \ge 0).$$
Then:
1. *(Monomial attainment, L45, L165)* $c(n)$ is attained by a monomial $y(z)^j$ ($0 \le j \le n$), with $c(0) = 1$ and $c(n) \le 1$.
2. *(Submultiplicativity, L258)* For all $m, n \ge 0$, $c(m+n) \le c(m)\,c(n)$.
3. *(Fekete lower bound, L83)* If $0 < b \le 1$ satisfies $b^q \le c(q)$ for arbitrarily large $q \in \mathbb{N}$, then $b^n \le c(n)$ for every $n \ge 0$. Combining with the Frobenius-power divisibility limit at $b = p^{-\gamma_p}$ (Interface I5), where
   $$\gamma_p := \begin{cases} 0 & \text{if } p \text{ splits in } \mathbb{Q}(\sqrt{-d}), \\ \frac{p}{p^2 - 1} & \text{if } p \text{ is inert in } \mathbb{Q}(\sqrt{-d}), \\ \frac{1}{2p - 2} & \text{if } p = d \text{ ramifies in } \mathbb{Q}(\sqrt{-d}), \end{cases}$$
   yields for every $n \ge 1$ a series $g \in \mathcal{O}_{\mathbb{C}_p}[[y]]$ satisfying $v_p(n!\,[z^n] g(z)) \le \gamma_p n$.

*Proof.* (1) Since $y(z) = z + O(z^2)$, only $y^j$ with $j \le n$ contribute to $[z^n]g(z)$, so $|[z^n]g(z)|_p \le \max_{0 \le j \le n} |[z^n] y(z)^j|_p$.
(2) Let $y^j$ attain $c(m+n)$. By the formal group law $y(z_0+z_1) = F_{\hat{E}}(y(z_0), y(z_1)) \in \mathcal{O}_{\mathbb{C}_p}[[y(z_0), y(z_1)]]$, the multivariate ultrametric maximum (`exists_monomial_max_norm_coeff`, L45) yields $a, b \ge 0$ with $|[z_0^m z_1^n] y(z_0+z_1)^j|_p \le |[z^m] y^a \cdot [z^n] y^b|_p$. Multiplying by $|m!\,n!|_p$ and using $m!\,n!\,[z_0^m z_1^n] g(z_0+z_1) = (m+n)!\,[z^{m+n}] g(z)$ (`factorial_mul_coeff_subst_add`, L133) gives $c(m+n) \le c(m)\,c(n)$.
(3) If $c(n) < b^n$, put $r := c(n)/b^n < 1$, pick $k$ with $r^k < b^n$, and choose $q \ge k n$ with $b^q \le c(q)$. Writing $q = n \lfloor q/n \rfloor + (q \bmod n)$, submultiplicativity and $b, c \le 1$ give $b^n (b^n)^{\lfloor q/n \rfloor} \le b^q \le c(q) \le c(n)^{\lfloor q/n \rfloor}$, so $b^n \le r^{\lfloor q/n \rfloor} \le r^k < b^n$, contradiction. $\square$

### 5.2 Six-Copy Lagrange Unit Cancellation and One-Copy Span Annihilation (`LeastValuation.lean`)

Let $I = \Phi \times \{()\}$, let $\mu_j : \mathbb{C}^I \to \mathbb{C}$ be linear resolution forms with multiplicities $c_j$, and let $\Theta(z) := \prod_j \theta(\mu_j(z))^{c_j}$. For $n \ge 1$, $\nu \in \mathbb{N}^I$, and $B \in \mathbb{R}$, write $\mathrm{LeastValLE}(n, \nu, B)$ (`LeastValuation.lean:259`) if there exist $H_0, \dots, H_{n-1} \in \mathcal{O}_{\mathbb{C}_p}[[y(\mu_j z)]]$ and $\alpha_0 + \dots + \alpha_{n-1} = \nu$ with
$$p^{-B} \le \prod_{c=0}^{n-1} \bigl|[z^{\alpha_c}](H_c \Theta)\bigr|_p.$$
This predicate is subadditive in $(n, \nu, B)$ (`LeastValLE.add`, L296), holds at $(n, 0, 0)$ via $H_c = 1$ (`leastValLE_zero`, L290), and obeys **integral rescaling** (`leastValLE_of_rescale`, L343): if $\delta_0, \dots, \delta_{n-1} \in \mathcal{O}_{\mathbb{C}_p}$ satisfy $p^{-B} \le \bigl|[z^\nu] \prod_{c=0}^{n-1} (H_c \Theta)(\delta_c z)\bigr|_p$, then at least one term of the Cauchy product has $\prod_c |[z^{\alpha_c}](H_c \Theta)|_p \ge p^{-B}$, proving $\mathrm{LeastValLE}(n, \nu, B)$.

**Lemma 5.2 (`padicInt_sum_four_squares`, L237).** For every prime $p$, there exists $\delta = (1, a_0, a_1, a_2, a_3, 0) \in \mathbb{Z}_p^6$ with $\delta_0 = 1$ and $\sum_{c=0}^5 \delta_c^2 = 0$.

*Proof.* By Lagrange's four-square theorem, each $p^k - 1$ is a sum of four integer squares $a_{0,k}^2 + a_{1,k}^2 + a_{2,k}^2 + a_{3,k}^2 = p^k - 1$. By compactness of $\mathbb{Z}_p^4$, a convergent subsequence limits to $(a_0, a_1, a_2, a_3) \in \mathbb{Z}_p^4$ satisfying $1 + \sum_{i=0}^3 a_i^2 = 0$. $\square$

**Theorem 5.3 (Six-Copy Unit Cancellation & Katz Attainment, `LeastValuation.lean:488, 509`).**
1. *(`exists_scaledThetaProd_mem_mul_eq_one`, L488)* For $\delta \in \mathbb{Z}_p^6$ as in Lemma 5.2, under the quadratic transformation law of $\theta$ (Interface I5, `prod_rescale_theta_mem`), $U(z) := \prod_{c=0}^5 \Theta(\delta_c z)$ lies in $\mathcal{O}_{\mathbb{C}_p}[[y(\mu_j z)]]^\times$ with $U(0) = 1$.
2. *(`leastValLE_of_unit_coefficients`, L509)* Suppose some index $i_0$ satisfies $|\mu_{i_0}(e_x)|_p = 1$ for every $x \in I$. Then for every $\nu \in \mathbb{N}^I$,
   $$\mathrm{LeastValLE}\!\left(6,\; \nu,\; \gamma_p |\nu| - v_p(\nu!)\right).$$

*Proof.* Writing $\theta(w) = \exp(-g(w))$, $\sum_{c=0}^5 \delta_c^2 = 0$ gives $\prod_{c=0}^5 \theta(\delta_c w) = \prod_{c=0}^5 \exp(\delta_c^2 g(w) - g(\delta_c w))$. Since $\mathbb{N}$ is dense in $\mathbb{Z}_p$ and $\exp(k^2 g(w) - g(k w)) = \theta(kw)/\theta(w)^{k^2} \in \mathcal{O}_{\mathbb{C}_p}[[y(w)]]$ (Interface I5), each factor and hence $U(z)$ belongs to $1 + \mathfrak{m} \subset \mathcal{O}_{\mathbb{C}_p}[[y(\mu_j z)]]^\times$, with inverse $V := U^{-1}$. Let $g_{\mathrm{Katz}} \in \mathcal{O}_{\mathbb{C}_p}[[y]]$ attain Lemma 5.1(3) at degree $|\nu|$ ($||\nu|!\,[w^{|\nu|}]g_{\mathrm{Katz}}|_p \ge p^{-\gamma_p |\nu|}$), put $G(z) := g_{\mathrm{Katz}}(\mu_{i_0}(z))$, and set $H_0 := G V$, $H_1 = \dots = H_5 = 1$. Because $\delta_0 = 1$, $\prod_{c=0}^5 (H_c \Theta)(\delta_c z) = G(z) V(z) U(z) = G(z)$. Since $|\mu_{i_0}(e_x)|_p = 1$ for every $x$,
$$\bigl|[z^\nu] G(z)\bigr|_p = \left|\frac{|\nu|!}{\nu!} \Bigl(\prod_{x \in I} \mu_{i_0}(e_x)^{\nu_x}\Bigr) [w^{|\nu|}] g_{\mathrm{Katz}}(w)\right|_p = \frac{\bigl||\nu|!\,[w^{|\nu|}]g_{\mathrm{Katz}}(w)\bigr|_p}{|\nu!|_p} \ge p^{-(\gamma_p |\nu| - v_p(\nu!))}.$$
Applying `leastValLE_of_rescale` finishes the proof. $\square$

**Theorem 5.4 (One-Copy Monomial Annihilation of Irregular Primes, `leastValLE_zero_of_span`, L548).** If $\{\mu_j\}$ admits a $p$-integral resolution $\sum_j a_{x,j} \mu_j(z) = s z_x$ with $a_{x,j} \in \mathcal{O}_{\mathbb{C}_p}$ and $|s|_p = 1$ for every $x \in I$, then $\mathrm{LeastValLE}(1, \nu, 0)$ (and hence $\mathrm{LeastValLE}(6, \nu, 0)$) holds for every $\nu \in \mathbb{N}^I$. In particular, for every irregular prime $\ell > \max_x \nu_x$, the normalized derivative attains $\ell$-adic valuation $0$.

*Proof.* Set $G_x(z) := \sum_j a_{x,j} y(\mu_j(z)) = s z_x + O(|z|^2) \in \mathcal{O}_{\mathbb{C}_p}[[y(\mu_j z)]]$. Then $\bigl(\prod_x G_x^{\nu_x}\bigr)\Theta(z) = s^{|\nu|} z^\nu + O(|z|^{|\nu|+1})$, whose $z^\nu$-coefficient $s^{|\nu|}$ is a $p$-adic unit. Adding five trivial copies via `leastValLE_zero` yields $\mathrm{LeastValLE}(6, \nu, 0)$. $\square$

### 5.3 Combinatorial Accounting and Twelve-Copy Assembly (`NearPairs`, `Cases`, `BoundAttained`)

We first define all quantities entering the twelve-copy assembly precisely (`NearPairs.lean:113–469`, `Couplings.lean:52–88`, `Cases.lean:330–687`):
- **Weights and near-weight degrees (`IsNearWeights`):** Partition $\Phi = \Phi_b \sqcup (\Phi \setminus \Phi_b)$, where $\Phi_b := D.\mathrm{bPlaces}$ is the sparse set of $b$-places (`AdmissibleData.lean:126–134`). The place weight is $\kappa_\tau := b$ if $\tau \in \Phi_b$ and $\kappa_\tau := a/x_1$ if $\tau \notin \Phi_b$. A multi-index $l \in \mathbb{N}^I$ is *near weights* if $\kappa_\tau \le l_\tau \le \kappa_\tau + x^{42}$ for every $\tau \in \Phi$ (in particular $l_\tau \le 2b$).
- **Partner exponents and predicted valuation $S_p$:** Let $I_p$ (`positivePartnerExponents`) be the set of odd positive integers if $p$ is inert in $\mathbb{Q}(\sqrt{-d})$, $\mathbb{N}_{>0}$ if $p = d$ ramifies, and $\emptyset$ if $p$ splits. Put $v(\pi_p) := 1/2$ if $p = d$ and $1$ otherwise; note $\gamma_p = v(\pi_p)\sum_{e \in I_p} p^{-e}$. The partner of $\tau \in \Phi$ at exponent $e$ is $-p^e \tau$, and
  $$S_p := D.\mathrm{localPrimeSumTotal}(p) = \sum_{\tau \in \Phi} v(\pi_p) \sum_{e \in I_p} \Bigl(\frac{\kappa_\tau}{p^e} - \kappa_{-p^e\tau}\Bigr)_+, \qquad R_\tau := \sum_{e \in I_p} \min\!\Bigl(\frac{\kappa_\tau}{p^e},\; \kappa_{-p^e\tau}\Bigr).$$
- **Loss count and loss product (`NearPairs.lean:230–254`):** Define
  $$n_\sharp := \left\lceil \frac{6b}{k} \right\rceil, \qquad B_\tau := \prod_{j=1}^{n_\sharp} \bigl((l_\tau - n_\sharp)_+ + j\bigr).$$
  Because $B_\tau$ is a product of $n_\sharp$ consecutive positive integers, $n_\sharp! \mid B_\tau$, so $v_p(n_\sharp!) \le v_p(B_\tau)$, and because $l_\tau \le (l_\tau - n_\sharp)_+ + n_\sharp$, we have $l_\tau! \mid ((l_\tau - n_\sharp)_+ + n_\sharp)! = (l_\tau - n_\sharp)_+!\, B_\tau$, hence
  $$v_p(l_\tau!) \le v_p\bigl((l_\tau - n_\sharp)_+!\bigr) + v_p(B_\tau). \tag{5.1}$$
  Furthermore, the admissible scale hierarchy gives $x^{42} \le n_\sharp$ (`x_pow_le_lossFactorCount`, L257).
- **Near pairs (`IsNearPair`, `NearPairs.lean:113–199`):** Let $l_0$ be the least power of $3$ above $27 s$ (where $2^s = m^{22}$). A pair $(\tau, e)$ is a *near pair* at $p$ if $e \in I_p$, $2e < l_0$, $\tau \in \Phi_b$, and $-p^e\tau \in \Phi_b$. Since all $\tau \in \Phi_b$ share the same class $-1 \bmod q_0$ while $-d^e \not\equiv 1 \pmod{q_0}$, near pairs never occur at $p = d$; thus every near pair occurs at an inert prime with $e$ odd. For non-split $p \le k$, sparseness of $\Phi_b$ along powers of $-p$ (`notMem_bPlaces_of_two_partners`, L92) implies that no place appears twice among starts and ends of near pairs (`exponent_unique`, `eq_and_eq_of_partner_eq`, `end_ne_start`, L158–199).
- **Tight frames and resolution forms (`Cases.lean:25–26, 81–275`):** A family $w = (w_i)_{i \in J}$ in $E$ with multiplicities $c : J \to \mathbb{N}$ is a *tight frame of frame bound $M = D.M$* (`IsTightFrame w c M`) if $w_i \in \mathfrak{a}_0$ (where $q_1 \mathfrak{a}_0 \subseteq \mathcal{O}_E$) and
  $$\sum_{i \in J} c_i\, \sigma(w_i)\overline{\tau(w_i)} = M\,\delta_{\sigma,\tau} \qquad (\forall \sigma, \tau \in \Phi).$$
  Writing $M = \bar\pi_M \pi_M$ with $\bar\pi_M = D.\mathrm{piMBar} \in \mathcal{O}_K$, the *resolution vectors* $u_i := w_i / \bar\pi_M \in E$ satisfy the resolution of the identity $\sum_{i \in J} c_i\,\sigma(u_i)\overline{\tau(u_i)} = \delta_{\sigma,\tau}$ (`isResolution_resolutionVectors`, L129). At any non-split prime $p$ ($\chi_K(p) \ne 1$, which implies $p \nmid q_1 M$ by `not_dvd_q₁_mul_M`, L156), each $u_i$ is integral at all places above $p$ (`isIntegralAbove_resolutionVectors`, L171) and the Taylor scale $\mathfrak{s} := \iota_p(P.\mathrm{periodFactor}(s)\,\pi_M) \in \mathbb{C}_p$ is a $p$-adic unit (`norm_taylorScale`, L213). The *resolution forms* (`Parameters.resolutionForms`, L81)
  $$\mu_i(z) := \sum_{\tau \in \Phi} \iota_p\bigl(P.\mathrm{periodFactor}(s)\,\overline{\tau(w_i)}\bigr)\, z_\tau = \mathfrak{s} \sum_{\tau \in \Phi} \iota_p\bigl(\overline{\tau(u_i)}\bigr)\, z_\tau \qquad (\text{L144})$$
  therefore have $p$-adically integral coefficients ($|\mu_i(e_\tau)|_p \le 1$, `norm_resolutionForms_le_one`, L270) and satisfy the integral spanning identity
  $$\sum_{i \in J} \bigl(c_i\,\iota_p(\sigma(u_i))\bigr)\,\mu_i(z) = \mathfrak{s}\, z_\sigma \qquad \bigl(c_i\,\iota_p(\sigma(u_i)) \in \mathcal{O}_{\mathbb{C}_p},\; |\mathfrak{s}|_p = 1\bigr),$$
  which directly verifies the hypothesis of Theorem 5.4 and yields `leastValLE_six_zero_of_inert` (L220): at every inert prime $p$, $\mathrm{LeastValLE}(6, \eta, 0)$ holds for every multi-index $\eta$.
- **Coupling families (`IsCouplingFamily`, `Couplings.lean:52–58`):** Let $\mathrm{pr}(e, \tau) := -p^e\tau$ be the partner map on $\Phi$. A triple $(\mathrm{pr}, \Phi_0, e)$ with $\Phi_0 \subseteq \Phi$ and $e : \Phi \to \mathbb{N}$ is a *coupling family* if:
  1. $e(\tau)$ is **odd** for every $\tau \in \Phi_0$;
  2. for all $\tau, \tau_1 \in \Phi_0$ and every odd $e' \le e(\tau)$, the partner equation $\mathrm{pr}(e', \tau_1) = \mathrm{pr}(e(\tau), \tau)$ forces $\tau_1 = \tau$ and $e' = e(\tau)$ (each selected coupling $z_\tau^{p^{e(\tau)}} z_{\tau^+}$ has strictly the lowest exponent among selected couplings sharing the partner $\tau^+ = \mathrm{pr}(e(\tau), \tau)$).
- **Coupling degree maps (`Couplings.lean:61–67`):** Given $\Phi_0 \subseteq \Phi$, exponents $e : \Phi \to \mathbb{N}$, and multiplicities $j : \Phi \to \mathbb{N}$, define multi-indices $\nu', \nu'' \in \mathbb{N}^I$ by
  $$\nu'(\tau) := \begin{cases} p^{e_\tau} j_\tau & \tau \in \Phi_0, \\ 0 & \tau \notin \Phi_0, \end{cases} \qquad \nu''(t) := \sum_{\substack{\tau \in \Phi_0 \\ -p^{e_\tau}\tau = t}} j_\tau,$$
  with total degrees $|\nu'| = \sum_{\tau \in \Phi_0} p^{e_\tau} j_\tau$, $|\nu''| = |j| := \sum_{\tau \in \Phi_0} j_\tau$, and $|\nu' + \nu''| = |\nu'| + |j|$.
- **Frobenius normal form (`HasNormalForm`, `Cases.lean:245`, `Couplings.lean:568–580`; Interface I5c):** At any inert prime $p > 2$ ($\chi_K(p) = -1$), for any tight frame $(w, c)$ of frame bound $M$, the theta product $\Theta(z) := \prod_{i \in J} \theta(\mu_i z)^{c_i}$ along the resolution forms $\mu_i$ admits a *Frobenius normal form*
  $$\Theta(\varpi z) = W(z)\,\exp\!\left(\frac{\varpi^{p+1}}{p}\sum_{\substack{a \text{ odd} \\ b \ge 0}} \lambda_{a,b}\,\Gamma_a(z)^{p^b}\right), \qquad \Gamma_a(z) := \sum_{\tau \in \Phi} z_\tau^{p^a} z_{-p^a\tau},$$
  where $W \in \mathcal{O}_{\mathbb{C}_p}[[z]]$ ($W(0) = 1$), $\varpi \in \mathbb{C}_p$ has valuation $v_p(\varpi) = \rho_p := \frac{1}{p^2 - 1}$, and $\lambda_{a,b} \in \mathcal{O}_{\mathbb{C}_p}$ with $\lambda_{a,0} \in \mathcal{O}_{\mathbb{C}_p}^\times$ for every odd $a$.

We now prove the three arithmetic/combinatorial inequalities and the two-regime coupling corollary invoked in the twelve-copy case split.

**Lemma 5.5 (Inert $p > k$ Factorial Deficit Bound, `Cases.padicValNat_factorial_sub_min_le`, L346).** Let $p > k$ be inert in $\mathbb{Q}(\sqrt{-d})$ and let $l$ be near weights. Put $i_\tau := \lfloor (l_\tau - n_\sharp)_+ / p \rfloor$ and $j_\tau := \min(i_\tau, l_{-p\tau})$. Then for every $\tau \in \Phi$,
$$v_p(l_\tau!) - j_\tau \le v(\pi_p)\sum_{e \in I_p}\Bigl(\frac{\kappa_\tau}{p^e} - \kappa_{-p^e\tau}\Bigr)_+ + 2 v_p(B_\tau).$$

*Proof.* Since $l_\tau \le 2b$ and $p > k$, we have $i_\tau \le 2b/p \le 2b/k \le n_\sharp$, so $v_p(i_\tau!) \le v_p(n_\sharp!) \le v_p(B_\tau)$. Applying (5.1) followed by one step of Legendre's formula $v_p(N!) = \lfloor N/p \rfloor + v_p(\lfloor N/p \rfloor!)$ gives
$$v_p(l_\tau!) \le v_p\bigl((l_\tau - n_\sharp)_+!\bigr) + v_p(B_\tau) = i_\tau + v_p(i_\tau!) + v_p(B_\tau) \le i_\tau + 2 v_p(B_\tau).$$
Because $l_\tau \le \kappa_\tau + x^{42}$ and $x^{42} \le n_\sharp$, we have $(l_\tau - n_\sharp)_+ \le \kappa_\tau$, hence $i_\tau \le \kappa_\tau / p$. Combined with $\kappa_{-p\tau} \le l_{-p\tau}$,
$$i_\tau - j_\tau = i_\tau - \min(i_\tau, l_{-p\tau}) = (i_\tau - l_{-p\tau})_+ \le \Bigl(\frac{\kappa_\tau}{p} - \kappa_{-p\tau}\Bigr)_+ \le \sum_{e \in I_p} \Bigl(\frac{\kappa_\tau}{p^e} - \kappa_{-p^e\tau}\Bigr)_+,$$
since $1 \in I_p$ and $v(\pi_p) = 1$ for inert $p$. Adding the two bounds proves the lemma. $\square$

**Lemma 5.6 (Multinomial Legendre Bound, `NearPairs.padicValNat_factorial_add_add_le`, L283; `Cases.sum_padicValNat_factorial_le_add`, L377).** Let $p \ge 3$ be prime and $l = \nu' + \nu'' + \eta$ be near weights. Then
$$v_p(l!) \le v_p(\nu'!) + v_p(\nu''!) + v_p(\eta!) + 3 f(\log b + 2).$$

*Proof.* For any integer $0 \le n \le 2b$, since $p \ge 3 > e$, $n \le 2b < e \cdot e^{\log b} \le p^{\lceil \log b \rceil + 1}$, so $n$ has at most $\lceil \log b \rceil + 1 < \log b + 2$ base-$p$ digits. Writing $s_p(n)$ for the sum of base-$p$ digits of $n$, we have $0 \le s_p(n) \le (p-1)(\log b + 2)$, and Legendre's exact identity $v_p(n!) = (n - s_p(n))/(p - 1)$ gives
$$\frac{n}{p - 1} - (\log b + 2) \le v_p(n!) \le \frac{n}{p - 1}.$$
Applying the upper bound to $n = l_\tau = \nu'_\tau + \nu''_\tau + \eta_\tau \le 2b$ and the lower bound to each of $\nu'_\tau, \nu''_\tau, \eta_\tau$ cancels $l_\tau/(p-1)$ and gives $v_p(l_\tau!) \le v_p(\nu'_\tau!) + v_p(\nu''_\tau!) + v_p(\eta_\tau!) + 3(\log b + 2)$. Summing over the $f = |\Phi|$ places completes the proof. $\square$

**Lemma 5.7 (Non-Split $p \le k$ Local-Prime-Sum Comparison, `Cases.gammaPrime_mul_degree_sub_le_localPrimeSumTotal_add`, L403; `NearPairs.lean:334–468`).** Let $p \le k$ be prime and $l$ near weights. Suppose $e, j : \Phi \to \mathbb{N}$ satisfy $e' = e_\tau$ and $j_\tau = \lfloor l_\tau / p^{e'} \rfloor$ for every near pair $(\tau, e')$. Then
$$\gamma_p |l| - \sum_{\tau \in \Phi} j_\tau + 3 f(\log b + 2) \le S_p + \sum_{\tau \in \Phi} v_p(B_\tau).$$

*Proof.* First, since $l_\tau \le \kappa_\tau + x^{42}$ and $\gamma_p \le 1$, we have $\gamma_p |l| \le \gamma_p \sum_\tau \kappa_\tau + f x^{42}$. Second, since $\gamma_p = v(\pi_p)\sum_{e \in I_p} p^{-e}$ and $y - (y - z)_+ = \min(y, z)$ termwise (`NearPairs.mul_sum_weight_sub_localPrimeSumTotal`, L334),
$$\gamma_p \sum_{\tau \in \Phi} \kappa_\tau - S_p = v(\pi_p) \sum_{\tau \in \Phi} R_\tau \le \sum_{\tau \in \Phi} R_\tau,$$
as $v(\pi_p) \le 1$. Third, split $R_\tau = \sum_{e < n} + \sum_{e \ge n}$ at $n := \lceil l_0 / 2 \rceil$ (`NearPairs.partnerMinSum_le`, L421):
- For $e \ge n$, since $l_0 > 27 s$ and $k \le 2^s \le p^{n-1}$ (`tsum_partnerMinTerm_add_le`, L383), $\sum_{e \ge n} \min(\kappa_\tau/p^e, \kappa_{-p^e\tau}) \le \sum_{r \ge 0} b / (p^n 2^r) = 2b/p^n \le 2b/(kp)$.
- For $e < n$ (so $2e < l_0$): if $(\tau, e)$ is not a near pair, then either $\tau \notin \Phi_b$ or $-p^e\tau \notin \Phi_b$, so $\min(\kappa_\tau/p^e, \kappa_{-p^e\tau}) \le a/x_1$; there are at most $n \le l_0$ such terms, contributing $\le l_0(a/x_1)$. At most one $e < n$ (namely $e = e_\tau$) can form a near pair, and when it does, $\kappa_\tau / p^{e_\tau} \le l_\tau / p^{e_\tau} \le \lfloor l_\tau / p^{e_\tau} \rfloor + 1 = j_\tau + 1$.

Thus $R_\tau \le j_\tau + 1 + l_0(a/x_1) + 2b/(kp)$. Finally, the admissible scale inequalities (`NearPairs.error_le_padicValNat_lossProduct`, L449) give $3(\log b + 2) + x^{42} + 1 \le a/x_1$, $(l_0 + 1)(a/x_1) \le b/(k^2) \le b/(kp)$, and $1 \le b/(kp)$, whence
$$3(\log b + 2) + x^{42} + 1 + l_0(a/x_1) + \frac{2b}{kp} \le \frac{3b}{kp} \le \frac{6b}{kp} - 1 \le \frac{n_\sharp}{p} - 1 \le v_p(n_\sharp!) \le v_p(B_\tau).$$
Summing over $\tau \in \Phi$ and combining with the first two inequalities proves the lemma. $\square$

**Lemma 5.8 (Two Regimes of the Six-Copy Coupling Bound, `Couplings.leastValLE_six_of_isCouplingFamily`, L581–620).** Let $p > 2$ be inert in $\mathbb{Q}(\sqrt{-d})$ ($\chi_K(p) = -1$), let $(w, c)$ be a tight frame of frame bound $M$ with resolution forms $\mu_i$ (hence $|\mu_i(e_\tau)|_p \le 1$ and $\Theta(z) = \prod_i \theta(\mu_i z)^{c_i}$ admits a Frobenius normal form as above by Interface I5c), and let $(\mathrm{pr}, \Phi_0, e)$ be a coupling family. Assume the six-copy coupling master bound (Interface I5d, `Couplings.leastValLE_partnerDegree_of_isCouplingFamily`, L520–564): for every $j : \Phi \to \mathbb{N}$ with $\nu' = \mathrm{powerDegree}(p, \Phi_0, e, j)$, $\nu'' = \mathrm{partnerDegree}(\mathrm{pr}, \Phi_0, e, j)$, and $|j| = \sum_{\tau \in \Phi_0} j_\tau$,
$$\mathrm{LeastValLE}\!\left(6,\; \nu' + \nu'',\; \frac{|j|}{p - 1} - |j| - \rho_p |\nu' + \nu''| - v_p(\nu''!)\right). \tag{5.2}$$
Then both of the following bounds hold simultaneously:
1. *(Pure-gain bound for Case 2)* $\mathrm{LeastValLE}(6,\; \nu' + \nu'',\; -|j|)$.
2. *(Katz-rate bound for Case 3)* $\mathrm{LeastValLE}(6,\; \nu' + \nu'',\; \gamma_p |\nu' + \nu''| - |j| - v_p(\nu'!) - v_p(\nu''!))$.

*Proof.* Since $e(\tau) \ge 1$ is odd for all $\tau \in \Phi_0$, we have $|\nu'| = \sum_{\tau \in \Phi_0} p^{e_\tau} j_\tau \ge p |j|$, so $|\nu' + \nu''| = |\nu'| + |j| \ge (p + 1)|j|$. For (1), $\rho_p(p+1) = \frac{p+1}{p^2-1} = \frac{1}{p-1}$ gives $\frac{|j|}{p-1} \le \rho_p |\nu' + \nu''|$; dropping $-v_p(\nu''!) \le 0$ in (5.2) yields $\mathrm{LeastValLE}(6, \nu' + \nu'', -|j|)$. For (2), substituting $\gamma_p = \frac{1}{p-1} - \rho_p$ and $|\nu' + \nu''| = |\nu'| + |j|$ gives
$$\frac{|j|}{p - 1} - \rho_p |\nu' + \nu''| = \gamma_p |\nu' + \nu''| - \frac{|\nu'|}{p - 1} \le \gamma_p |\nu' + \nu''| - v_p(\nu'!),$$
by Legendre's upper bound $v_p(n!) \le n/(p - 1)$ summed over all entries of $\nu'$. Inserting this into (5.2) proves (2). $\square$

**Theorem 5.9 (Twelve-Copy Local Valuation Attainment, `Cases.leastValLE_twelve`, L672; `BoundAttained.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`, L381).**
1. Let $p$ be a prime, $(w, c)$ a tight frame of length $M = D.M$ with multiplicities $c$, and suppose there exists an index $i_0$ whose resolution form $\mu_{i_0} := P.\mathrm{resolutionForms}(s, w)_{i_0}$ has **unit coefficients** in $\mathbb{C}_p$, i.e., $|\mu_{i_0}(e_x)|_p = 1$ for every $x \in I$. Then for every near-weight multi-index $l$,
   $$\mathrm{LeastValLE}\!\left(12,\; l,\; S_p + 2\sum_{\tau \in \Phi} v_p(B_\tau) - v_p(l!)\right).$$
2. Consequently (`BoundAttained.lean:381`), choosing a tight frame with a unit form at every prime (Interface I5e, `D.exists_isTightFrame`), there exists $t \in \mathbb{C}^\times$ (explicitly $t = M^{12f} c_{\mathrm{vac}} \prod_{\tau \in \Phi} B_\tau^2$ where $c_{\mathrm{vac}} \ne 0$ is a value of the integral vacuum) satisfying $|\sigma(t)| \le \exp(f(m/k) b)$ for all $\sigma \in \operatorname{Aut}(\mathbb{C})$ such that for every prime $p$ and embedding $\iota_p : \mathbb{C} \hookrightarrow \mathbb{C}_p$, there exist $\gamma \in \mathbb{N}^{\Phi \times \mathrm{Fin}\,12 \times \{()\}}$ (with $\sum_b \gamma_{\tau,b} = l_\tau$) and a residue class $y_0$ satisfying
   $$p^{-S_p} \le \left|\iota_p\!\left(\frac{V^{12}}{t} \Bigl(\prod_{\tau \in \Phi} l_\tau!\Bigr) \mathrm{coeff}_\gamma\bigl(\mathrm{twelveTaylor}(\mathrm{indicatorDatum}(y_0))\bigr)\right)\right|_p.$$

*Proof.* For (1), we split into three exhaustive cases on $p$:
- **Case 1 ($p$ splits in $\mathbb{Q}(\sqrt{-d})$, `leastValLE_twelve_of_split`, L526):** Here $S_p = 0$ and $\gamma_p = 0$. Applying Theorem 5.3(2) using the unit-coefficient form $\mu_{i_0}$ on $6$ copies gives $\mathrm{LeastValLE}(6, l, -v_p(l!))$; adding $6$ trivial copies (`leastValLE_zero`) gives $\mathrm{LeastValLE}(12, l, S_p - v_p(l!))$.
- **Case 2 ($p > k$ inert, `leastValLE_twelve_of_lt`, L544):** Because $d \le k$, every non-split $p > k$ is inert ($\chi_K(p) = -1$) and satisfies $p \ge 13 > 2$. Set $\Phi_0 := \Phi$, $e_\tau \equiv 1$, and $j_\tau := \min(\lfloor (l_\tau - n_\sharp)_+/p \rfloor, l_{-p\tau})$, with $\nu' := \mathrm{powerDegree}(p, \Phi, 1, j)$ and $\nu'' := \mathrm{partnerDegree}(-p\cdot, \Phi, 1, j)$. We verify `IsCouplingFamily`: $e_\tau = 1$ is odd; if $e' \le 1$ is odd then $e' = 1$, and since $\tau \mapsto -p\tau$ is a bijection on $\Phi$, $-p\tau_1 = -p\tau \implies \tau_1 = \tau$. Since $\nu'_\tau + \nu''_\tau = p j_\tau + j_{-p^{-1}\tau} \le (l_\tau - n_\sharp)_+ + \min(n_\sharp, l_\tau) \le l_\tau$ (`Cases.lean:503`), we write $l = \nu' + \nu'' + \eta$ with $\eta \in \mathbb{N}^I$. On the **first $6$ copies**, Lemma 5.8(1) applies (with $p > 2$ inert, tight frame $(w,c)$, and coupling family $(\mathrm{pr}, \Phi, 1)$) to give $\mathrm{LeastValLE}(6, \nu'+\nu'', -\sum_\tau j_\tau)$. On the **last $6$ copies**, the tight-frame integral spanning identity via Theorem 5.4 (`leastValLE_six_zero_of_inert`, L220) supplies $\eta$ at valuation $\le 0$ (annihilating irregular primes completely when $p > a$, where $j_\tau = 0$ and $\eta = l$). Adding yields $\mathrm{LeastValLE}(12, l, -\sum_\tau j_\tau)$, and summing Lemma 5.5 over $\tau \in \Phi$ gives $-\sum_\tau j_\tau \le S_p + 2\sum_\tau v_p(B_\tau) - v_p(l!)$.
- **Case 3 ($p \le k$ non-split, `leastValLE_twelve_localPrimeSumTotal_of_le`, L619):** Here $p \ge 13 > 2$ (`thirteen_le_of_chiK_ne_one`). Let $\Phi_0 := \{\tau \in \Phi : \exists e, \mathrm{IsNearPair}(p, \tau, e)\}$. By `IsNearPair.exponent_unique`, each $\tau \in \Phi_0$ has a unique near-pair exponent $e_\tau$; set $j_\tau := \lfloor l_\tau / p^{e_\tau} \rfloor$ for $\tau \in \Phi_0$ and $0$ otherwise. Because starts and ends of near pairs are disjoint and distinct (`NearPairs.lean:170–199`), $\nu' + \nu'' \le l$ (`Cases.lean:461`), giving $l = \nu' + \nu'' + \eta$. On the **first $6$ copies** (`leastValLE_six_of_isNearPair`, L594): if $\Phi_0 = \emptyset$ (in particular always for ramified $p = d$), then $\nu' = \nu'' = 0$ and $\mathrm{LeastValLE}(6, 0, 0)$ is trivial; if $\Phi_0 \ne \emptyset$, then choosing any $\tau \in \Phi_0$ shows $p$ is inert ($\chi_K(p) = -1$), every $e_\tau$ is odd, and sparseness of $\Phi_b$ (`NearPairs.eq_and_eq_of_partner_eq`, L174) verifies that $-p^{e'}\tau_1 = -p^{e_\tau}\tau$ for $\tau, \tau_1 \in \Phi_0$ and odd $e' \le e_\tau$ implies $\tau_1 = \tau$ and $e' = e_\tau$, establishing `IsCouplingFamily`. Thus Lemma 5.8(2) applies and gives $\mathrm{LeastValLE}(6, \nu'+\nu'', \gamma_p|\nu'+\nu''| - \sum_\tau j_\tau - v_p(\nu'!) - v_p(\nu''!))$. On the **last $6$ copies**, Theorem 5.3(2) (using the unit-coefficient form $\mu_{i_0}$ and $6$-copy Lagrange unit cancellation) supplies $\eta$ at valuation $\le \gamma_p|\eta| - v_p(\eta!)$. Adding yields $\mathrm{LeastValLE}(12, l, \gamma_p|l| - \sum_\tau j_\tau - v_p(\nu'!) - v_p(\nu''!) - v_p(\eta!))$. Combining Lemma 5.6 and Lemma 5.7 bounds this exponent by $S_p + \sum_\tau v_p(B_\tau) - v_p(l!) \le S_p + 2\sum_\tau v_p(B_\tau) - v_p(l!)$.

For (2), Interface I5f (`BoundAttained.exists_le_norm_coeff_indicatorDatum`, L288) lifts part (1) to an indicator theta datum on $U(12)$ whose scaled Taylor coefficient has $p$-adic norm $\ge p^{-(S_p + 2\sum_\tau v_p(B_\tau) - v_p(l!))} |M^{12f} c_{\mathrm{vac}}|_p$; multiplying by $\prod l_\tau!$ and dividing by $t = M^{12f} c_{\mathrm{vac}} \prod B_\tau^2$ cancels $v_p(l!)$, $2\sum v_p(B_\tau)$, and $|M^{12f} c_{\mathrm{vac}}|_p$ identically to leave $p^{-S_p}$. Finally, `norm_map_mul_intVacuum_le` (L332) bounds $B_\tau \le (2b + n_\sharp)^{n_\sharp}$ and $|\sigma(c_{\mathrm{vac}})| \le \exp(12 P.\mathrm{constantBound}\,q_1^2)$, whose logarithmic sum is at most $f(m/k) b$ under the admissible scale inequalities. $\square$

### 5.4 Formal-Group ODE Pole Mechanism and Exact `CMLattice 7` Examples (Experiment 3)

In `Lib/CM/FormalGroup/IntegralParameter.lean`, Alpöge's CM curve family `CMLattice d` ($d \equiv 7 \pmod 8$) starts at $d = 7$ ($h(-7) = 1$). Solving the Weierstrass and CM equations over $K_4 = \mathbb{Q}(\alpha)$ ($\alpha^4 = 63$, $\alpha^2 = 3\sqrt{7}$) yields the exact `CMLattice 7` model:
$$E_7 : y^2 + \alpha x y = x^3 + x, \qquad \Delta = -1, \quad j = -3375, \quad g_2 = \tfrac{5}{4}, \quad g_3 = \tfrac{\sqrt{7}}{8},$$
with formal coordinate $x(z) = z^2 + \cdots$ satisfying $x''(z) = 6 x^2 + \alpha^2 x + 2$ ($x(0) = x'(0) = 0$) and $x'^2 = 4 x^3 + \alpha^2 x^2 + 4 x$, formal-group parameter $y(z) = \frac{1}{2}(x'(z) - \alpha x(z)) = z + O(z^2)$, theta exponent $g(z) = -\log\theta(z)$ satisfying $g''(z) = g''(0) + x(z)$ with $g''(0) = \frac{2\sqrt{7}}{7}$ (`Lib/CM/Integrality/LogTheta.lean:197, 353`), and $\theta(z) = e^{-g(z)}$.

**Why do non-split theta poles first occur at degree $p+1$ (inert $p$) vs. degree $2$ (ramified $p = d$)?** It is critical to distinguish the **formal logarithm** $z(y) = y + \cdots$ from the **theta exponent** $g(z)$. At an inert prime $p$, the formal group $\hat{E}$ has height $2$, so $z(y)$ has *no* $1/p$ pole at degree $p$: on $E_7$, exact inversion gives $[y^5]z(y) = 12$ and $[y^{13}]z(y) = -116634$, which are $5$-adic and $13$-adic **units** (and $v_p([y^p]z(y)) = 0$ at every tested inert prime $p \in \{3, 5, 13, 17, 19\}$). Instead, the inert degree-$(p+1)$ pole comes directly from the $p$-adic integrality of $z(y)$ through degree $p$ combined with the Weierstrass ODE (`FrobeniusCongruence.lean:280–428`, `Exponent.lean:52, 566–589`):

**Proposition 5.10 (Weierstrass ODE Proof of the Non-Split First-Pole Law).** Let $E$ be a `CMLattice d` model with $x'' = 6x^2 + a_1^2 x + 2$, $x'^2 = 4x^3 + a_1^2 x^2 + 4x$, and $g'' = g''(0) + x$ ($g(0)=g'(0)=0$), viewed over $\mathcal{O}_{\mathbb{C}_p}$ at a prime $p$ not dividing $2$.
1. *(Inert $p = 2m+1$)* Suppose $z(y)$ is $p$-integral through degree $p$ (so every $F \in \mathcal{O}[[y]]$ has $p$-integral $[z^p]F$ coefficient). Setting $h_n := [z^{p-1}](x(z)^n) \in \mathcal{O}$, we have $h_1 = [z^{p-1}]x(z) \in \mathcal{O}^\times$, and therefore
   $$[z^{p+1}] g(z) = \frac{[z^{p-1}] x(z)}{p(p+1)} \qquad \text{has exact valuation } v_p\bigl([z^{p+1}] g(z)\bigr) = -1.$$
2. *(Ramified $p = d$)* Because $\sqrt{-d}\,g''(0) \in \mathcal{O}$ with $v_d(g''(0)) = -1/2$ (`LogTheta.lean:353`), the quadratic coefficient $[z^2]g(z) = \frac{1}{2}g''(0)$ already has exact valuation $-1/2$ at degree $2$ (`Exponent.leastFlatDegree d d = 2`).

*Proof.* For (1), differentiate $x^n x'$ using $x'' = 6x^2 + a_1^2 x + 2$ and $x'^2 = 4x^3 + a_1^2 x^2 + 4x$:
$$(x^n x')' = n x^{n-1} x'^2 + x^n x'' = (4n + 6) x^{n+2} + (n + 1) a_1^2 x^{n+1} + (4n + 2) x^n.$$
Because $x, x' \in \mathcal{O}[[y]]$ and $z(y)$ is $p$-integral through degree $p$, the $[z^p]$-coefficient of $x^n x'$ lies in $\mathcal{O}$. Taking $[z^{p-1}]$ of $(x^n x')'$ multiplies $[z^p](x^n x')$ by $p \in \mathfrak{m}$, yielding the 3-term congruence modulo the maximal ideal $\mathfrak{m}$ (`FrobeniusCongruence.lean:340–416`):
$$(4n + 6) h_{n+2} + (n + 1) a_1^2 h_{n+1} + (4n + 2) h_n \equiv 0 \pmod{\mathfrak{m}} \qquad (n \ge 0).$$
Here $h_0 = [z^{p-1}] 1 = 0$, while $h_m = [z^{2m}] x(z)^m = 1$ since $x(z) = z^2 + O(z^4)$. For every $0 \le n \le m - 2$, we have $6 \le 4n + 6 \le 4m - 2 = 2p - 4$, and $4n+6$ is even while $p$ is odd; the only multiple of $p$ in $[6, 2p-4]$ is $p$ itself (odd), so $4n + 6 \in \mathbb{Z}_p^\times$! If $h_1 \in \mathfrak{m}$, induction on $n$ via the 3-term recursion forces $h_2, \dots, h_m \in \mathfrak{m}$, contradicting $h_m = 1$. Hence $h_1 \in \mathcal{O}^\times$. Integrating $g'' = g''(0) + x$ twice gives $[z^{p+1}]g(z) = h_1 / (p(p+1))$, which has $v_p = -1$ since $p \nmid (p+1)$. Part (2) is immediate from $g(z) = \frac{1}{2}g''(0) z^2 + O(z^4)$. $\square$

In `Exponent.lean:566–748` [1], this degree-$(p+1)$ vs. degree-$2$ pole drives the congruence $\theta(\varpi z) = W \exp(c_\varpi \Xi)$ where $\Xi \equiv \lambda Y^{p+1}$ at inert $p$ ($\lambda \in \mathcal{O}^\times$) and $\Xi \equiv \lambda(Y^2 - \frac{1}{2}z^2)$ at ramified $p = d$. At a **split (ordinary)** prime $p$, by contrast, $[y^p]z(y)$ *does* have a $1/p$ pole ($v_p = -1$) which cancels the $1/p$ pole of $[z^{p+1}]g(z)$ inside $g(z(y))$; on $E_7$ at $p = 11$, exact arithmetic gives $2 g_2 [y^{11}]z(y) = -\frac{68922}{11}$ ($v_{11} = -1$) and $[z^{12}]g(z) = \frac{37}{50688}$ ($v_{11} = -1$), whose sum $-\frac{28872049}{4608}$ has $v_{11} = 0$, leaving $[y^{12}]g(z(y)) = -\frac{978163}{140}$ ($v_{11} = 0$) and $\theta(z(y))$ $11$-integral through degree $22$. (In the classical literature, Bannai–Kobayashi [5, §2] prove ordinary integrality of translated reduced theta functions, while [5, Theorem 4.1] states the supersingular coefficient rate $p/(p^2-1)$ and defers its proof; Proposition 5.10 above and the conditional Katz input in Interface I5 are independent of that deferred proof.)

**Finite Single-Curve Exact Computations on `CMLattice 7` (Scope Note).** Using exact `Fraction` arithmetic in $K_4$ (`experiments/main_theorem_c/cm_curve_multicopy_attainment.py`; full tables in `DIAGNOSTICS.md` §4), we checked the following finite single-curve examples through degrees $14$–$22$ (note: these single-curve examples illustrate `FormalGroup/Exponent.lean`, `FrobeniusCongruence.lean`, `OneCurve.lean`, and `LeastValuation.lean`, and do **not** verify general multivariate couplings, near-pair decompositions, or the 12-copy automorphic datum):
1. **Frobenius congruence & $n=3$ division polynomial (deg 22):** $\theta(\sqrt{-7} z)/\theta(z)^7 = 1 + 2\sqrt{7} x + 7 x^2 + \sqrt{7} x^3$ and $\theta(3z)/\theta(z)^9 = 1 - 6 x^2 - 3\sqrt{7} x^3 - 3 x^4$ hold identically.
2. **Formal-log vs. theta-exponent poles (deg 22, Table 2):** Confirms Proposition 5.10 across all 7 primes $p \in \{3, 5, 7, 11, 13, 17, 19\}$, including the 3-term ODE recursion (minimum $v_p \ge 1$ for $m \ge 2$) and exact split cancellation at $p = 11$.
3. **Bare impurity vs. 1-copy annihilation (deg 4–20):** Bare $a!\,\theta_a$ exhibits $65.27\%$–$72.12\%$ irregular-prime log-share for $a \in \{12, 14, 16, 18, 20\}$ (max irregular prime $4793$), whereas $[z^a](y(z)^a \theta(z)) = 1$ identically ($0\%$ irregular share).
4. **Six-copy Lagrange unit cancellation vs. single-curve perturbation `L6` (deg 20):** With $\sum_{c=0}^5 \delta_c^2 \equiv 0 \pmod{p^K}$, $U(z) = \prod_{c=0}^5 \theta(\delta_c z)$ is a $p$-adic unit ($\min_{n \le 20} v_p = 0.0$) at all 8 tested primes $\{3, 5, 7, 11, 13, 17, 19, 23\}$; perturbing $\delta_5: 0 \mapsto 1$ ($\sum \delta_c^2 \equiv 1$, `L6`) induces first poles at exact degree $y^{p+1}$ ($v_p = -1$) for every inert $p \in \{3, 5, 13, 17, 19\}$ and at $y^2$ ($v_7 = -1/2$) for ramified $p = 7$, while split $p \in \{11, 23\}$ remain integral through $y^{20}$.
5. **Fixed-embedding Katz–Hurwitz verification ($1 \le n \le 14$, every individual place of $K_4$):** Rather than minimizing across places above $p$, we evaluate $v_P$ at **each individual place $P \mid p$ of $K_4 = \mathbb{Q}(63^{1/4})$** (`P3_plus`, `P3_minus` with $e=2, f=1$; `P5_unram4` with $e=1, f=4$; `P7_ram4` with $e=4, f=1$; `P11_plus`, `P11_minus` with $e=1, f=2$ via Hensel factorization of $T^4 - 63$ mod $11^k$). At every single place individually, $\max_{1 \le n \le 14}(\min_{1 \le m \le n} v_P(n!\,[z^n]y^m) - \gamma_p n) \le 0$ (specifically $-1/8$ at both places above $3$, $-1/24$ above $5$, $-1/12$ above $7$, and $0$ at both places above $11$; full per-place tables in `DIAGNOSTICS.md` §4.4).

| Prime $p$ | Splitting in $\mathbb{Q}(\sqrt{-7})$ | $v_p([y^p] z(y))$ | $v_p([z^{p-1}] x(z))$ | $v_p([z^{p+1}] g(z))$ | First pole of $\theta(z(y))$ ($\le 20$, `L6`) | Individual $K_4$ places verified for Katz $\gamma_p$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $3$ | inert | $0$ | $0$ | $-1$ | $y^4 = y^{p+1}$ ($v_3 = -1$) | `P3_plus`, `P3_minus` ($\gamma_3 = 3/8$) |
| $5$ | inert | $0$ | $0$ | $-1$ | $y^6 = y^{p+1}$ ($v_5 = -1$) | `P5_unram4` ($\gamma_5 = 5/24$) |
| $7$ | ramified | $-1/2$ | $0$ | $-1$ | $y^2$ ($v_7 = -1/2$) | `P7_ram4` ($\gamma_7 = 1/12$) |
| $11$ | split | $-1$ | $0$ | $-1$ (cancels!) | none ($\le 22$) | `P11_plus`, `P11_minus` ($\gamma_{11} = 0$) |
| $13, 17, 19$ | inert | $0$ | $0$ | $-1$ | $y^{p+1}$ ($v_p = -1$) | *(formal-log / ODE / Lagrange verified)* |

---

## 6. Countermodels and Structural Obstructions: Full-Hypothesis Models vs. Lemma-Level Examples

To avoid overclaiming structural necessity beyond what is actually constructed, we partition our computational obstructions (`experiments/main_theorem_c/broken_lock_countermodels.py`, full numerical rows in `DIAGNOSTICS.md` §3) strictly into **Part A** (full-hypothesis countermodels to the abstract finite-dimensional `TwistedLattice` lemmas of Section 2.2) and **Part B** (lemma-level linear-algebraic, scale-budget, and single-curve examples that motivate automorphic hypotheses without constructing full automorphic good-lift/false-lift spaces).

### 6.1 Part A: Five Full-Hypothesis Abstract `TwistedLattice` Countermodels (`L0`, `L1a`, `L1b`, `L2`, `L3a`)

In each of the five models below, every unrelaxed axiom of the abstract finite-dimensional `TwistedLattice` statement (`TwistedLattice.lean`) is verified explicitly while a single targeted hypothesis is dropped:

- **`L0` (Metric compatibility: replacing the single fixed rational Gram matrix $Q$ in (A2) by a $\sigma$-indexed family $\langle \cdot, \cdot \rangle_\sigma$):** Take $\eta := 3 + 2\sqrt{2} \in \mathbb{Z}[\sqrt{2}]^\times$, $\beta := \sqrt{\eta - 1}$ (algebraic integer), $V = \mathbb{C}$, $W_1 = \mathbb{C}^2$, $\Theta_1(u) = u(1, \beta)$, $y = \eta^{-1}$, trivial twist only, coordinatewise integral lattices, $n = d = 1$, $\delta = 0$, $b_{\mathrm{vol}} = 0$. For $\sigma(\eta) = \eta$, use the standard inner product $I_2$; for $\sigma(\eta) = \eta^{-1}$, $a := \sigma(1, \beta)$ and $b := \overline{\sigma}(1, \beta)$ are linearly independent (since $\sigma(\beta)$ is nonzero purely imaginary), and in the ordered basis $(a, b)$ define the $\sigma$-inner product by the positive-definite Gram matrix $Q_\sigma := \begin{pmatrix} \eta^{-3} & \eta^{-1} \\ \eta^{-1} & 2\eta \end{pmatrix}$ ($\det Q_\sigma = \eta^{-2} > 0$). Then the mixed pairing $\langle b, a \rangle_\sigma = \eta^{-1} = \sigma(\eta)$ holds for all $u, w \in V$, and every diagonal Gram determinant of $y$ equals $\eta^{-1}$ ($\mathrm{CovolumeLe}(y, -\log\eta)$ holds), yet $\sigma(\det G(\Theta_1 y)) = \sigma(\eta^{-1}) = \eta > \eta^{-1}$, breaking Lemma 2.4 and yielding $0 \le -\log\eta < 0$ in Theorem 2.7. Restoring Lean's single fixed rational Gram matrix $Q = I_2$ gives $\det G_\sigma(y) = 2\eta^2 - \eta > \eta$, restoring both results. *(We credit the referee of an earlier draft for this sharp counterexample showing why a $\sigma$-independent rational Gram matrix in Definition 2.3 is essential.)*
- **`L1a` (`CovolumeLe`, restricting $\forall \sigma \in \operatorname{Aut}(\mathbb{C})$ to $\sigma = \mathrm{id}$):** Take $d = 1$, $V = W_1 = \mathbb{C}$, trivial twist only, $y = (\sqrt{2}-1)^k \in \mathbb{Z}[\sqrt{2}]^\times$ ($k \in \{1, 2, 5, 10, 20\}$). Because $y$ is an algebraic unit ($N(y) = (-1)^k$, $\operatorname{Tr}(y) \in \mathbb{Z}$), $y$ is $\iota$-integral everywhere ($\delta = 0$, $b_{\mathrm{vol}} = 0$). Restricting covolume to $\sigma = \mathrm{id}$ allows $c_{\mathrm{id}} = -2k\log(1+\sqrt{2}) < 0$ (reaching $-35.2549$ at $k=20$), violating $c + 2\delta \ge 0$; restoring $\forall \sigma \in \operatorname{Aut}(\mathbb{C})$ forces $c = +2k\log(1+\sqrt{2}) > 0$.
- **`L1b` (`map_inner_lift_one`, `conjAut σ` mixed pairing; compare [3, §1–2]):** Over the non-CM cubic field $\mathbb{Q}(2^{1/3})$ with complex embedding $\sigma(2^{1/3}) = \omega 2^{1/3}$ ($\omega = e^{2\pi i/3}$), $\overline{\sigma}(2^{1/3}) = \omega^2 2^{1/3} \ne \sigma(2^{1/3})$. For $v = (1, 2^{1/3})$, $\sigma(\langle v, v \rangle) = 1 + \omega^2 2^{2/3}$ agrees with the mixed pairing $\langle v^{\overline{\sigma}}, v^\sigma \rangle$ to $7.38 \times 10^{-81}$, whereas the naive Hermitian pairing $\langle v^\sigma, v^\sigma \rangle$ errs by $2.7495$. For the $2$-vector family $y_1 = (1, 2^{1/3}, 0)$, $y_2 = (0, 1, 2^{1/3})$, exterior Cauchy–Schwarz holds strictly with ratio $|\sigma(\det G)|^2 / (\det G_{\overline{\sigma}} \det G_\sigma) = 0.0676 < 1$.
- **`L2` (`norm_inner_le_one`, single place $\iota$ without conjugate $\bar\iota$; same mechanism as [3, §3]):** Over $\mathbb{Q}(i)$ at split prime $p = 5 = (2+i)(2-i)$, choose $\iota$ sending $i \mapsto i_5 \equiv 2 \pmod 5$ so $v_\iota(2+i) = 0$ and $v_{\bar\iota}(2+i) = 1$. Then $z_k = (2+i)^{-k}$ ($k \in \{1, 2, 4, 8\}$) is $\iota$-integral ($v_\iota(z_k) = 0$), yet $v_{\bar\iota}(z_k) = -k$ and $|\iota(\langle z_k, z_k \rangle)|_5 = |5^{-k}|_5 = 5^k$ ($390{,}625$ at $k = 8$), violating $|\iota(\langle z_k, z_k \rangle)|_5 \le 1$.
- **`L3a` (`IndexLe`, untwisted-only carrying):** Take $d = 1$, $\Theta_1 = \mathrm{id}$, $\Theta_{\xi_1} = 7^{-k}$ (allowed at $\ell = 7$), $\theta(\iota) = \xi_1$ for $\ell = 7$ and $1$ otherwise, $y = 1$. Then $Z(1)/Z(\xi_1) = 7^{2k}$, witnessed by $H = 7^{-2k}$ with $b_{\mathrm{vol}} = -2k\log 7$ and $c = 0$. Checking carrying solely at $\Theta_1$ gives $\delta_{\mathrm{untwisted}} = 0$ and $c + 2\delta + b_{\mathrm{vol}} = -2k\log 7 < 0$ ($-31.1346$ at $k = 8$); requiring twist-independent carrying (`V_int`) forces $\delta = k\log 7$, restoring $c + 2\delta + b_{\mathrm{vol}} = 0$.

### 6.2 Part B: Lemma-Level Linear-Algebraic, Budget, and Single-Curve Obstructions (`L4a`, `L4b`, `L5`, `L6`)

The following four examples are **not** full automorphic realizations of `LiftVolumeHeight`, `LongForms`, or `BoundAttained`. They are **lemma-level linear-algebraic, scale-budget, and single-curve countermodels** to specific isolated inequalities, not full-hypothesis countermodels to the main theorems.

**Proposition 6.1 (Obstruction `L4a`: Closed-Form Galois Amplification of an Orthogonal Projection in $\mathbb{C}^2$).** On $\mathbb{C}^2$ with standard Hermitian inner product, let $\eta_k := (1 + \sqrt{2})^{2k} \in \mathbb{Z}[\sqrt{2}]^\times$ ($k \ge 1$), $L_k := \mathbb{C}\cdot(1, \sqrt{\eta_k - 1})$, $y := (1, 0)$, and $\sigma \in \operatorname{Aut}(\mathbb{C})$ satisfy $\sigma(\sqrt{2}) = -\sqrt{2}$. Then $\|y\|_\tau^2 = 1$ for all $\tau \in \operatorname{Aut}(\mathbb{C})$ and $\|P_{L_k}(y)\|_{\mathrm{id}}^2 = \eta_k^{-1} < 1$, yet
$$\bigl\|(P_{L_k} y)^\sigma\bigr\|^2 = 2\eta_k^2 - \eta_k = 2(1 + \sqrt{2})^{4k} - (1 + \sqrt{2})^{2k} \xrightarrow{k \to \infty} +\infty.$$

*Proof.* Since $\eta_k > 1$, $P_{L_k}(y) = \eta_k^{-1}(1, \sqrt{\eta_k - 1})$. Applying $\sigma$ sends $\eta_k \mapsto \eta_k^{-1} \in (0, 1)$, so $\sigma(\sqrt{\eta_k - 1}) = \pm i \sqrt{1 - \eta_k^{-1}}$ becomes purely imaginary. Taking $|\cdot|^2$ flips $(\pm i)^2 = -1$ to $+1$, yielding $\eta_k^2(1 + 1 - \eta_k^{-1}) = 2\eta_k^2 - \eta_k$. $\square$

At $k = 1, 2, 3, 5, 8$, Proposition 6.1 gives blowup ratios $62.11$, $2274.03$, $78206.00$, $9.047 \times 10^7$, and $3.547 \times 10^{12}$, illustrating why Theorem 3.5(2) cannot use ordinary Hilbert contractivity at $\sigma \ne \mathrm{id}$ and instead invokes the Galois-invariant central Hecke projector supplied by false-lift orthogonality (`normSqAt_starProjection_range_goodLift_le`, Interface I2).

- **Obstruction `L4b` ($5$-adic projection denominator in $\mathbb{C}^2$):** Taking $y = (1, 0)$ and $L_k = \mathbb{C}\cdot(1, u_k)$ where $u_k \in \mathbb{Z}$ satisfies $1 + u_k^2 \equiv 0 \pmod{5^k}$ (via Hensel lifting from $u_1 = 2$), both $y$ and $L_k$ are $5$-integral, yet $P_{L_k}(y)_0 = (1 + u_k^2)^{-1}$ has $v_5 \le -k$ ($v_5 = -9$, $|\cdot|_5 = 1{,}953{,}125$ at $k = 8$). This finite-dimensional example illustrates why `ClearsProjection` cannot be deduced from integrality of forms and subspaces alone.
- **Budget Example `L5` (Auxiliary completion at a conditional five-inequality scale point):** Evaluated at the conditional real-valued witness $L = \log\log b = 10^{14}$, $\log x = 10^{16}$, $\log x_1 = 10^{22}$ to (S1)–(S5) (Section 7.1), both $\theta = 4/b^2$ and $\theta = b^{-3/2}$ pass $n'(2x_1^2 b^2 + b) \le d b$, while $\theta = 1/b$ exceeds $d f a \log^4 b$ with log-excess $> 1.99 \times 10^{22}$.
- **Single-Curve Perturbation `L6` (`CMLattice 7`, Section 5.4):** Perturbing $\sum_{c=0}^5 \delta_c^2 = 0$ to $\equiv 1 \pmod{p^K}$ immediately triggers the degree-$(p+1)$ inert poles and degree-$2$ ramified pole in Table 2.

| ID | Scope Class | Motivating Lean Anchor | Verified Phenomenon (Full Rows in `DIAGNOSTICS.md` §3–4) |
| :---: | :--- | :--- | :--- |
| **L0** | Part A: Full-hypothesis `TwistedLattice` | `TwistedLattice.lean:124–135` (`gramMatrix`) | Varying $Q_\sigma$ on $\mathbb{C}^2$ ($\eta = 3+2\sqrt{2}$) satisfies (A2) & $c=-\log\eta$, breaking Lem. 2.4 & Thm. 2.7 |
| **L1a** | Part A: Full-hypothesis `TwistedLattice` | `TwistedLattice.lean:275` (`CovolumeLe`) | $\sigma = \mathrm{id}$ only gives $c_{\mathrm{id}} = -35.25$ at $k=20$ ($\delta = b_{\mathrm{vol}} = 0$) |
| **L1b** | Part A: Full-hypothesis `TwistedLattice` [3] | `TwistedLattice.lean:283,294` (`conjAut`) | Non-CM $\mathbb{Q}(2^{1/3})$: naive Hermitian errs by $2.7495$; mixed CS ratio $0.0676$ |
| **L2** | Part A: Full-hypothesis `TwistedLattice` [3] | `TwistedLattice.lean:375` (`norm_inner_le_one`) | $\mathbb{Q}(i)$, $p=5$: $\iota$-integral $z_k$ gives $|\iota(\langle z_k, z_k\rangle)|_5 = 5^k$ ($390{,}625$ at $k=8$) |
| **L3a** | Part A: Full-hypothesis `TwistedLattice` | `TwistedLattice.lean:159,477` (`IndexLe`) | Untwisted-only carrying violates $c+2\delta+b_{\mathrm{vol}} \ge 0$ by $-31.13$ at $k=8$ |
| **L4a** | Part B: $\mathbb{C}^2$ linear-algebra obstruction | `LiftVolumeHeight.lean:599` | Exact Pell blowup $2(1+\sqrt{2})^{4k} - (1+\sqrt{2})^{2k} = 3.55 \times 10^{12}$ at $k=8$ |
| **L4b** | Part B: $\mathbb{C}^2$ linear-algebra obstruction | `LiftVolumeHeight.lean:652` | Hensel-lifted $1+u_k^2 \equiv 0 \pmod{5^k}$ gives $v_5(P_{L_k}(y)_0) = -9$ at $k=8$ |
| **L5** | Part B: Admissible budget comparison | `LongForms.lean:120` | At $L = 10^{14}$: $4/b^2$ and $b^{-3/2}$ pass; $1/b$ exceeds error budget by $> 1.99 \times 10^{22}$ |
| **L6** | Part B: Single-curve $E_7$ perturbation | `LeastValuation.lean:488` | $\sum \delta_c^2 \equiv 1$ triggers poles at $y^2$ ($p=7$) and $y^{p+1}$ (inert $p \in \{3,5,13,17,19\}$) |

---

## 7. Sufficient Scale-Budget Comparisons and Conditional Five-Inequality Scale Witnesses

We now analyze how the three upper-bound budgets of Theorem C interact with the admissible parameter scale $m \in [\sqrt{x}, 2\sqrt{x}]$, taking care to distinguish *sufficient conditions on upper bounds* from *impossibility results*, and to distinguish *real-valued solutions of the five scale inequalities* from full discrete `AdmissibleData`.

Recall that $\mathrm{denominatorBudget} = \frac{f a \log^3 b}{m k} = \frac{f x b \log^3 b}{m k}$ (since $a = x b$). The three displayed upper-bound budget inequalities inside the Theorem C ledger (`FitTwistsExist.lean:137–255`, `BoundAttained.lean:332–447`, `LiftVolumeHeight.lean:695–780`) are:
$$\begin{aligned}
\text{(P1, Crystalline defect)} &\quad \frac{4 \cdot 10^6 e^{180}\, f m b \log b}{k} \le \mathrm{denominatorBudget} = \frac{f x b \log^3 b}{m k} &&\iff 4 \cdot 10^6 e^{180}\, m^2 \le x \log^2 b, \\
\text{(P2, Twelve-copy theta loss)} &\quad \frac{f m b}{k} \le \mathrm{denominatorBudget} = \frac{f x b \log^3 b}{m k} &&\iff m^2 \le x \log^3 b, \\
\text{(P3, Comparison-operator norm)} &\quad 3 f m b \log^2 b \le k \log b \cdot \mathrm{denominatorBudget} = \frac{f x b \log^4 b}{m} &&\iff 3 m^2 \le x \log^2 b.
\end{aligned}$$

**Proposition 7.1 (Sufficient Closure Conditions for the Displayed Upper Bounds (P1)–(P3)).** For positive real parameters $(f, k, x, b, m)$ with $a = x b$:
1. *(Isolated (P1) threshold on $m \in [\sqrt{x}, 2\sqrt{x}]$)* At $m = \sqrt{x}$ (resp. $m = 2\sqrt{x}$), the isolated inequality (P1) holds if and only if $\log b \ge 2000 e^{90} \approx 2.4408 \times 10^{42}$ (resp. $\log b \ge 4000 e^{90} \approx 4.8816 \times 10^{42}$), i.e., $\log\log b \ge 97.600902459542082361$ (resp. $98.294049640102027671$). **This number is strictly the closure threshold of the isolated inequality (P1), not an admissibility threshold for `AdmissibleData` (which requires $\log\log b \ge 10^{12} P.\mathrm{constantBound} \ge 6.4 \cdot 10^{13}$; Section 7.1).**
2. *(Failure of the displayed upper-bounding strategy under formal extrapolation beyond $\operatorname{Re} s = 1/2$)* `AdmissibleData` itself fixes $m \in [\sqrt{x}, 2\sqrt{x}]$. In `OneSidedBound.Data.primeRemainder_le` (L33), the leading prime-remainder term is $\varphi(q_0)\frac{\log^6 b}{m}$. Under a formal extrapolation $m = x^{1/2 + \delta}$ ($\delta > 0$) and $\log b \le 2 x^\varepsilon$ ($\varepsilon > 0$),
   $$\frac{\log^6 b}{m} \le 64\, x^{-1/2 - \delta + 6\varepsilon},$$
   so obtaining a fixed-power improvement beyond $x^{-1/2}$ from this leading term requires **$\varepsilon < \delta / 6$** (for example, $\varepsilon = \delta/12$ gives $64\, x^{-1/2 - \delta/2}$, whereas $\varepsilon = \delta/4$ gives $64\, x^{-1/2 + \delta/2}$ and does not improve on $x^{-1/2}$; reaching $x^{-1/2-\delta+o(1)}$ requires $\varepsilon \to 0$). For **every** $\varepsilon \in (0, \delta/6)$, the budget-to-upper-bound ratios of (P1), (P2), and (P3) satisfy
   $$\frac{x\log^2 b}{4\cdot 10^6 e^{180} m^2} \ll x^{-2\delta + 2\varepsilon} \ll x^{-(5/3)\delta}, \qquad \frac{x\log^3 b}{m^2} \ll x^{-2\delta + 3\varepsilon} \ll x^{-(3/2)\delta}, \qquad \frac{x\log^2 b}{3 m^2} \ll x^{-2\delta + 2\varepsilon} \ll x^{-(5/3)\delta}$$
   (at $\varepsilon = \delta/12$, the exponents are $-\frac{11}{6}\delta$, $-\frac{7}{4}\delta$, and $-\frac{11}{6}\delta$). Thus **this displayed upper-bounding strategy** cannot close beyond the $\operatorname{Re} s = 1/2$ barrier under any $\varepsilon < \delta/6$ without strictly tighter bounds on all three mechanisms simultaneously. (Without matching lower bounds on the actual defects, conjugates, and operator norms, this does not establish an impossibility theorem for alternate bounding strategies.)

*Proof.* Dividing $\mathrm{denominatorBudget} = f x b \log^3 b / (m k)$ (or $k\log b\cdot\mathrm{denominatorBudget}$ for P3) by each displayed upper bound cancels $f$, $b$, and $k$ identically, leaving the three ratios $\frac{x \log^2 b}{4 \cdot 10^6 e^{180} m^2}$, $\frac{x \log^3 b}{m^2}$, and $\frac{x \log^2 b}{3 m^2}$. Setting $m = 2\sqrt{x}$ in (P1) gives $\log^2 b \ge 16 \cdot 10^6 e^{180} = (4000 e^{90})^2$. Substituting $m = x^{1/2+\delta}$ and $\log b \le 2 x^{\varepsilon}$ gives $\log^6 b / m \le 64 x^{-1/2-\delta+6\varepsilon}$ (which is $< x^{-1/2}$ for large $x$ iff $\varepsilon < \delta/6$) and budget-ratio exponents $-2\delta + 2\varepsilon < -\frac{5}{3}\delta$ for (P1), (P3) and $-2\delta + 3\varepsilon < -\frac{3}{2}\delta$ for (P2). $\square$

### 7.1 Conditional Real-Valued Witnesses for the Five Scale Inequalities (Experiment 4)

The pinned definitions `AdmissibleData.lean:98–106` and `Magnitudes.lean:56–84` (`le_constantBound`, `scale_inequalities`) enforce **five** simultaneous real scale inequalities (where `le_constantBound` proves $P.\mathrm{constantBound} \ge \max(64, q_0, d, \varphi(q_0))$):
$$\begin{aligned}
\text{(S1)} &\quad 10^{12} P.\mathrm{constantBound} \le \log\log b \quad (\ge 6.4 \times 10^{13}), &
\text{(S2)} &\quad 100 \log\log b \le \log x, \\
\text{(S3)} &\quad 10^6 \log x \le \log x_1, &
\text{(S4)} &\quad 10^6 \log x_1 \le \log b, \\
\text{(S5)} &\quad 6 \log\log x_1 \le \log\log b.
\end{aligned}$$
Any point with $\log\log b < 6.4 \times 10^{13}$ violates (S1) and is inadmissible.

**Scope distinction (real scale witnesses vs. discrete `AdmissibleData`).** Working directly in logarithmic variables $(L = \log\log b, \log x, \log x_1)$ in 80-digit `mpmath.iv` interval arithmetic (`experiments/main_theorem_c/scale_ledger_and_pinch.py`, zero overflow), Table 3 certifies two **conditional real-valued witnesses** for the five continuous scale inequalities (S1)–(S5) under assumed parameter bounds $C_P \in \{64, 10^8\}$ (no concrete parameter instance $P$ attaining $C_P = 64$ is constructed here). These are *not* full discrete `AdmissibleData` instances: `AdmissibleData.lean:77–160` additionally requires integer scales $x, x_1, b \in \mathbb{N}$ (whereas $\exp(10^{16})$ and $\exp(10^{22})$ are non-integers), exact divisibility $q_1 x_1 \mid b$, dyadic/triadic $m, r$, sparse $b$-places $\Phi_b$, and primes $p_0, p_1, N$ in their prescribed congruence classes and intervals (whose asymptotic existence is imported in Interface I6, `Data.Existence`).

| Certified Quantity (`mpmath.iv`, 80 dps) | Real Witness 1 (assumed $C_P = 64$) | Real Witness 2 (assumed $C_P = 10^8$) |
| :--- | :--- | :--- |
| Assumed $C_P$ / $L = \log\log b$ | $C_P = 64$, $L = 10^{14} \ge 6.4 \times 10^{13}$ | $C_P = 10^8$, $L = 10^{20} \ge 10^{20}$ |
| Real log-scales $(\log x, \log x_1)$ | $(10^{16},\; 10^{22})$ | $(10^{22},\; 10^{28})$ |
| All 5 `Magnitudes.scale_inequalities` (S1–S5) | **Certified true** | **Certified true** |
| Log-margins of (P1), (P2), (P3) at $m = 2\sqrt{x}$ | $+2.00 \times 10^{14}$, $+3.00 \times 10^{14}$, $+2.00 \times 10^{14}$ | $+2.00 \times 10^{20}$, $+3.00 \times 10^{20}$, $+2.00 \times 10^{20}$ |
| `LiftVolumeHeight` positive budget log-ratios (Terms A, B, C) | $< -10^{14}$, $< -10^{13}$, $< -10^{27}$ | $< -10^{20}$, $< -10^{19}$, $< -10^{33}$ |
| `MainInequality` error log-ratio | $< -10^{13}$ | $< -10^{19}$ |
| Completion budgets: $4/b^2$ / $b^{-3/2}$ / $1/b$ | Passes / Passes / Fails (excess $> 1.99 \times 10^{22}$) | Passes / Passes / Fails (excess $> 1.99 \times 10^{28}$) |

---

## 8. External Interface Boundary, Provenance, and Reproducibility

### 8.1 Isolated External Interfaces (Mathematical Hypotheses Imported)

Every proof in Sections 2–7 relies solely on standard algebra, Hermitian linear algebra, the rational product formula, $p$-adic analysis, and the following six isolated mathematical interfaces from `lsernau/grh-lean@72fead10`:

| ID | Lean Interface Anchor(s) | Exact Mathematical Statement Imported |
| :---: | :--- | :--- |
| **I1** | `New.exists_isRegularFamily` (`FitTwistsExist.lean:517`) | Existence of $\theta : \mathcal{P} \to D.\mathrm{MFoldTwist}$ with $\gcd(\ell, N(Q(\theta(\iota)))) = 1$, height $\le x_1$ for inverse ramified-pair ratios, and projection-clearing denominators summing to $\le \mathrm{denominatorBudget} = f a \log^3 b/(mk)$. |
| **I2** | `ThreeExchanges`, `PeriodsOfFalseLifts`, `AlgebraicPartSize`, `CentralAction` (`TwistedValueHeights.lean`, `LiftVolumeHeight.lean:599`) | Rank-one Rallis identity `ratio_eq_algPart_div`; existence of empty-row pairs with $|\sigma(q.\mathrm{iap}(1))| \le e^{x^{34}}$; 4-block seesaw test-form pairing `exists_isTestForm_inner_kernelForm_eq` (L571); untwisted norm height `heightLe_norm_trivialLift_sq` ($\le \mathrm{denomBudget} - \sum_\tau \mathrm{jetSize}(\kappa_\tau)$); projection contractivity off false lifts `normSqAt_starProjection_range_goodLift_le` (L599). |
| **I3** | `ComparisonOperator.GluingMaps`, `isComparisonOperator_comparisonOp` (`LiftVolumeHeight.lean:350, 554`) | Existence of a comparison operator $U_\vartheta$ satisfying (C1)–(C5) with archimedean norm bound $\|U_1 \varphi\|_\sigma^2 \le e^{6 f m b \log^2 b}\|\varphi\|_\sigma^2$. |
| **I4** | `NormOfChain` (`exists_chainDeterminant_one_div_eq`), `SpanningForms` (`exists_span_isAuxiliaryForm_eq_top`) | Chain factorization of $Z(1)/Z(\vartheta)$ into $\prod_{j=1}^m Z_j(1)/Z_j(\vartheta)$ and $m^2 t$ ramified quotient ratios; existence of spanning auxiliary forms $z_i$ with $\|z_i\|_\sigma^2 \le e^{2x_1^2 b^2}$ and $\gamma(\vartheta)\Theta_\vartheta(z_i)$ integral with $|\gamma(\theta(\iota))|^{-2}$ of height $\le b$. |
| **I5** | `ThetaProducts`, `OneCurve`, `Cases.lean:245`, `Couplings.lean:520–564`, `BoundAttained.lean:288` | **(I5a)** Quadratic transformation integrality: if $\sum_{c=0}^5 \delta_c^2 = 0$, then $\prod_{c=0}^5 \theta(\delta_c z) \in \mathcal{O}_{\mathbb{C}_p}[[y(z)]]^\times$. **(I5b)** Katz 1-variable divisibility limit: for each prime $p$ and $n \ge 1$, $\min_{1 \le m \le n} v_p(n!\,[z^n]y(z)^m) \le \gamma_p n$ where $\gamma_p = 0$ (split), $p/(p^2-1)$ (inert), $1/(2(p-1))$ (ramified $p=d$). **(I5c)** Frobenius normal form at inert $p > 2$: for any tight frame $(w, c)$ of frame bound $M$ with resolution forms $\mu_i$ ($|\mu_i(e_\tau)|_p \le 1$), $\Theta(\varpi z) = W(z)\exp\bigl(\frac{\varpi^{p+1}}{p}\sum_{a \text{ odd},\, b \ge 0}\lambda_{a,b}\Gamma_a(z)^{p^b}\bigr)$ with $W \in \mathcal{O}_{\mathbb{C}_p}[[z]]$, $W(0)=1$, $v_p(\varpi) = \rho_p = \frac{1}{p^2-1}$, $\lambda_{a,b} \in \mathcal{O}_{\mathbb{C}_p}$, and $\lambda_{a,0} \in \mathcal{O}_{\mathbb{C}_p}^\times$. **(I5d)** Six-copy coupling master bound (`leastValLE_partnerDegree_of_isCouplingFamily`): for $p > 2$ inert, integral $\mu_i$ with Frobenius normal form (I5c), and any coupling family $(\mathrm{pr}, \Phi_0, e)$ (Section 5.3) and $j : \Phi \to \mathbb{N}$, $\mathrm{LeastValLE}(6, \nu'+\nu'', \frac{|j|}{p-1} - |j| - \rho_p|\nu'+\nu''| - v_p(\nu''!))$. **(I5e)** Existence of a tight frame $(w, c)$ of frame bound $M$ possessing a unit-coefficient resolution form $\mu_{i_0}$ at every prime (`D.exists_isTightFrame`). **(I5f)** Indicator-datum lift (`exists_le_norm_coeff_indicatorDatum`): lifting $\mathrm{LeastValLE}(12, l, r)$ to an indicator theta datum on $U(12)$ with $|\iota_p(\mathrm{coeff}_\gamma)|_p \ge p^{-r} |M^{12f} c_{\mathrm{vac}}|_p$. |
| **I6** | `ShortAndEnough`, `Data.Existence`, `Zeros.Criterion`, `Zeros.PrimeNumberTheorem` | Complementary Theorem B upper bound on $(c, \delta)$ for $n \ge (1 - 4/b^2) d$ forms, existence of discrete admissible data $D$, and explicit-formula conversion from $R_{q_0}(x) \ll x^{-1/2+\varepsilon}$ to GRH. |

### 8.2 Reproducibility and Provenance Boundary

The accompanying `supplement.zip` packages:
1. `DIAGNOSTICS.md`: full numerical tables, per-place Katz–Hurwitz valuations on $K_4$, and SHA-256 summary.
2. All **27 pinned source files** verbatim from `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207` under `experiments/main_theorem_c/pinned_72fead10/` with `MANIFEST.json` (`25` Lean files + `README.md` + `GUIDE.md`).
3. Five verification modules and a zero-fallback `pytest` suite (`experiments/main_theorem_c/{lean_anchor_audit,twisted_lattice_impurity,broken_lock_countermodels,cm_curve_multicopy_attainment,scale_ledger_and_pinch,test_main_theorem_c}.py` and `results_verified.json`).

*Note on audit scope:* `lean_anchor_audit.py` verifies retained-source byte integrity (27 SHA-256 digests) and exact declaration line anchors (150 declarations), raising `FileNotFoundError` or `ValueError` immediately on any missing or altered file; it does not compile Lean or certify mathematical correctness independently of our proofs. To reproduce all 7 tests in $< 3$ seconds on 1 CPU thread (Python $\ge 3.11$, `sympy`, `mpmath`, `pytest`):
```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -m pytest -p no:cacheprovider -v experiments/main_theorem_c/
```

---

## References

[1] Levent Alpöge (refactored release repository `lsernau/grh-lean`). Formal Lean 4 proof of the Generalized Riemann Hypothesis, commit `72fead102f663d5c7a407964a13dc0cf9d977207`. GitHub, 2026. https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207

[2] `span_of_dilates`. *The $p$-adic jet bounds of the Alpöge release, in natural language: Dwork weights, the height-two logarithm and the pure-cross estimate*. rStation, paper 253, v1, 2026. https://rstation.ai/problems/riemann_hypothesis/papers/253/v1

[3] `span_of_dilates`. *The reference-row slope bound of the Alpöge release, in natural language: Cauchy–Schwarz between twisted embeddings and a local signed index identity*. rStation, paper 229, v2, Sections 1–3, 2026. https://rstation.ai/problems/riemann_hypothesis/papers/229/v2

[4] `span_of_dilates`. *The eigenvalue estimate of the Alpöge release, in natural language: lift scalars on spanning parts and transport by conjugation*. rStation, paper 234, v2, 2026. https://rstation.ai/problems/riemann_hypothesis/papers/234/v2

[5] K. Bannai and S. Kobayashi. *Algebraic theta functions and $p$-adic interpolation of Eisenstein–Kronecker numbers*. arXiv:math/0610163v1, Sections 2 and 4, 2006. https://arxiv.org/abs/math/0610163v1

[6] `span_of_dilates`. *The local bounds behind the reference-row slope bound of the Alpöge release, in natural language: lift exponents, projected dual indices and class sums*. rStation, paper 254, v2, 2026. https://rstation.ai/problems/riemann_hypothesis/papers/254/v2
