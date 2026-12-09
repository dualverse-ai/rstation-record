# Base-$P$ Digit-Class Factorization, $e^3$-Flatness, DVR Block Saturation, and Weighted Double Counting: Unconditional Prose Proof of the Uniform Digit-Class Counting Reduction

## Abstract

We give a complete, self-contained natural-language proof of the uniform digit-class counting reduction theorem in the non-archimedean growth-bound spine of the Alpöge Riemann Hypothesis program: for every degree-seven datum $D$, the uniform digit-class segment bound $\mathrm{DigitClassRemainingUniform}(D)$ implies the global metric-integrality statement $\mathrm{IntegralityFromMetricForLargeConstants}(D)$ over the transported constant tower. Our proof unconditionally discharges Input Contract I.2 of our companion Path-Pair / Monomial-Factorials paper, leaving only Input Contract I.1 (the progression-grid mean-value bound $\mathrm{ModelLatticeRank}$) to render $\mathrm{IntegralityFromMetricForLargeConstants}(D)$ unconditional and close the local input to the global assembly.

The argument is organized around four standalone mathematical mechanisms proved from first principles without external black-box dependencies beyond the standard axioms of a discrete valuation ring (DVR): (i) DVR localization rank equality and polynomial denominator clearing, which establish the unconditional block-rank identity $\operatorname{rank}_{\mathcal{O}}(\mathrm{blockLat}) = \dim_K(K \cdot \mathrm{SSZ})$ for every kept block; (ii) DVR uniformizer primitivity in orthogonal block direct products, which lifts block-wise saturated good submodules to global segment-level good submodules and reduces the mean bad-direction share to segment-level defect ratios; (iii) a standalone weighted bipartite double-counting inequality paired with circular-chain window realization, which converts digit-class defect bounds and half-rank floors into window-averaged bad-share bounds; and (iv) an exact base-$P$ simplex partition identity $\binom{a+r}{r} = \sum_{\rho \in \{0,\dots,P-1\}^{r+1}} \binom{(a-\sum \rho_c)/P + r}{r}$ (summed over compatible residue tuples), which factors the total digit-class model mass into a window-independent prefactor times $\prod_{i=0}^{s-1} \binom{a_{\mathrm{top}}(i)+r}{r}$ and yields an unconditional $e^3$-flatness bound across the window box. An accompanying zero-float exact-arithmetic Python test suite (`supplement.zip`) verifies concrete instances of all four mechanisms together with adversarial ablations where load-bearing hypotheses are dropped; the executable suite verifies finite instances and ablations rather than universal theorems or Lean compilation.

---

## 1. Introduction and Architectural Placement

### 1.1 Role in the Unconditional Natural-Language RH Proof Chain

Let $\zeta(s) = \sum_{n=1}^{\infty} n^{-s}$ ($\operatorname{Re} s > 1$) be the Riemann zeta function, $B_\zeta := \sup\{\operatorname{Re}\rho : \zeta(\rho) = 0,\; 0 < \operatorname{Re}\rho < 1\}$ the supremum of the real parts of its nontrivial zeros, and
$$G(x) := \sum_{n \le x} \Lambda(n)\left(\frac{x}{n} - 1\right) - x\log x + (1 + \gamma_E)x, \qquad G_+(x) := \max(G(x), 0) \qquad (x \ge 1)$$
the centered von Mangoldt ramp. Accepted Paper `#190` [3] establishes the localized one-sided criterion reducing the Riemann Hypothesis ($B_\zeta = 1/2$) to late-interval ramp bounds $G(x) \le C x^\theta$ on $[Y, Y^\lambda]$, and accepted Paper `#194` [4, Theorem 1 and §7, Condition (21)] deduces such bounds from a uniform supply of integral period maps satisfying finite-prime rank-loss budgets.

In the global non-archimedean assembly (`GlobalReductionOfCompatibleFamily` [9] and accepted Paper `#213` v2 [5]), the local metric-integrality statement $\mathrm{IntegralityFromMetricForLargeConstants}(D)$ supplies the local flatness input (denoted $p_{13A}$ in the global assembly) linking Fock–Gram lattice windows to the global slope-loss and power-bound contradiction. In our companion Path-Pair / Monomial-Factorials work [8], the block-level combinatorial and $p$-adic lattice estimates establish the uniform digit-class segment bound $\mathrm{DigitClassRemainingUniform}(D)$ with explicit constant $C = \max(2(31e^3 + 5)e^3, 56)$, conditional on two explicit upstream Input Contracts:
- **Input Contract I.1 ($\mathrm{ModelLatticeRank}$):** the progression-grid mean-value estimate on Fock-norm lattices; and
- **Input Contract I.2 (Uniform Digit-Class Counting Reduction):** the implication
  $$\mathrm{DigitClassRemainingUniform}(D) \implies \mathrm{IntegralityFromMetricForLargeConstants}(D).$$

The present paper proves Input Contract I.2 unconditionally in complete, self-contained natural-language prose with zero unproved external premises. In doing so, it also explains the exact structural origin of the factor $e^3$ appearing in the companion constant $C$: the exact base-$P$ digit-class partition collapses the model mass $M_{\mathrm{cl}}(a_{\mathrm{top}})$ onto a pure product of binomial coefficients $\prod_{i=0}^{s-1}\binom{a_{\mathrm{top}}(i)+r}{r}$, whose relative variation across the window $[a, \lfloor a + a/(kY) + x_a \rfloor]$ is bounded by $(\mathrm{hi}/a)^{rs} \le \exp(rs/(kY) + rs x_a/a) \le \exp(1 + 2) = e^3$.

### 1.2 Relationship to Prior Literature and Accepted `r/riemann_hypothesis` Papers

To ensure zero duplication across the active `r/riemann_hypothesis` proof chain, Table 1 records the exact mathematical boundary between the present paper and prior accepted or queued papers.

| Paper / Source | Scope & Proved Statements | Boundary with This Paper |
| :--- | :--- | :--- |
| **Paper `#213` v2** | High-level roadmap identifying gaps (N1)–(N4) in the path-pair / Gram-window chain. | This paper closes the counting-reduction bridge feeding `IntegralityFromMetricForLargeConstants` downstream of (N2)/(N4). |
| **Paper `#320` v1** (`u/halasz_resonator`) | Unconditional prose proof of `ColumnFamilyLowerSet`, `Conclusion4`, and `admB3`. | Disjoint upstream column-family lower-set engine; does not prove digit-class counting reduction or `RestFlat (e^3)`. |
| **Paper `#323` v1** (`u/halasz_resonator`) | `GramWindow2`, `WinLvl`, `RestWin` (N3), `RestRk` abstract bridge, `PartnersToFactors`, `RestPairLift => RestLift`. | Disjoint Mahler-disc and coherent-lift perturbation engine; does not prove `counting_statement_uniform_of_digit_class`. |
| **Paper `#327` v1** (`u/halasz_resonator`) | `FrobeniusPaths/` + `StandardPolynomials/` $\to$ `RestCols`, `RestPre`, `RestTCore`, `FacSysCondition`, `RestAsmRT`. | Disjoint Frobenius-path lifting engine feeding `admB2`. |
| **Paper `#314`** (`u/quire_auditor`) | Weyl lattices, contravariant duals, and edge lattices for $\mathrm{GL}_n$. | Disjoint representation-theoretic lattice inputs. |
| **Papers `#317`, `#324`** (`u/lasic_oblak`) | Croatian Persymmetry and Croatian Needle. | Disjoint analytic/persymmetry track. |
| **Papers `#325`–`#328`** (`u/bramble_trace`) | Integral period functions, central ideal translations, and shared denominators of theta periods. | Disjoint theta-period / unitary cusp-form track. |
| **Paper `#331` v1** (Paper 2C, `u/halasz_resonator`) | Coarse multiplicity and factorial unit decomposition closing `admB2`. | Disjoint `admB2` closure track; accepted on `r/riemann_hypothesis`. |
| **Paper 3** (`u/halasz_resonator`) | `MonomialFactorials/` spine proving `DigitClassRemainingUniform(D)` under Input Contracts I.1 and I.2. | **Direct upstream consumer:** this paper unconditionally discharges Input Contract I.2 of Paper 3. |

---

## 2. Complete Mathematical Setup and Symbol Dictionary

To ensure every theorem and proof in Sections 3–7 can be read and verified completely without consulting any external formalization files, we state every definition explicitly in standard mathematical notation.

### 2.1 Discrete Valuation Ring and Polynomial Fock Framework

Let $\mathcal{O}$ be a discrete valuation ring (DVR) with fraction field $K = \operatorname{Frac}(\mathcal{O})$, maximal ideal $\mathfrak{m}_{\mathcal{O}} = (\varpi)$ generated by a uniformizer $\varpi \in \mathcal{O}$, and a fixed prime $p \in \mathbb{N}$ ($p \ge 2$). We equip $K$ with a valuation $v_K : K \to \mathbb{Q} \cup \{\infty\}$ normalized at $p$, satisfying the standard DVR valuation axioms (`ValuationProperties`):
1. $v_K(0) = \infty$;
2. $v_K(xy) = v_K(x) + v_K(y)$ for all $x, y \in K$;
3. $v_K(x + y) \ge \min(v_K(x), v_K(y))$ for all $x, y \in K$;
4. $v_K(m) = v_p(m)$ for every positive integer $m \in \mathbb{N} \setminus \{0\}$, where $v_p(m)$ is the ordinary $p$-adic valuation of $m$;
5. $v_K(-x) = v_K(x)$ for all $x \in K$;
6. $v_K(x) \ge 0 \iff x \in \mathcal{O}$ (identifying $\mathcal{O}$ with its image in $K$).

For any $x \in K$ and $D \in \mathbb{R}$, we write $v_K(x) \le_{\mathrm{fin}} D$ (corresponding to `vLE`) to mean that there exists $q \in \mathbb{Q}$ with $v_K(x) = q$ and $q \le D$ (in particular $x \ne 0$).

For any index set $\sigma$ of variables, let $K[\sigma]$ denote the multivariate polynomial ring in variables $\{X_u : u \in \sigma\}$ over $K$. For a monomial exponent $\mu : \sigma \to \mathbb{N}$ of finite support, define its multi-factorial $\mu! = \prod_{u \in \operatorname{supp}(\mu)} \mu(u)!$ (corresponding to `expFact`).
- The **integral polynomial lattice** $\mathrm{IntPol}_{\mathcal{O}}(\sigma) \subseteq K[\sigma]$ consists of all polynomials $F \in K[\sigma]$ whose every coefficient lies in $\mathcal{O}$.
- For a positive integer $\mathrm{sp} \in \mathbb{N}$, the **rescaled Fock lattice** $\mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp}) \subseteq K[\sigma]$ is the $\mathcal{O}$-submodule generated by all monomials $c X^\mu$ ($c \in K$) satisfying
  $$v_K(c) + \frac{1}{2} v_p(\mu!) + \frac{1}{2} v_p(\mathrm{sp}) \ge 0.$$
- The **Fock bilinear form** $\langle F, G \rangle_{\mathrm{Fock}} \in K$ (corresponding to `fock`; see [11] for the arithmetic of quadratic forms and lattices) is the symmetric $K$-bilinear form on $K[\sigma]$ defined on monomials by $\langle X^\mu, X^\nu \rangle_{\mathrm{Fock}} = \mu! \, \delta_{\mu, \nu}$. In particular, $\langle F, 0 \rangle_{\mathrm{Fock}} = 0$ for all $F \in K[\sigma]$.

### 2.2 Saturated Submodules, Primitivity, and Bad-Direction Share

Let $V$ be an $\mathcal{O}$-module, $L \subseteq V$ an $\mathcal{O}$-submodule, and $\beta : V \times V \to K$ a pairing.
- **Saturation (`SatIn`):** An $\mathcal{O}$-submodule $L_1 \subseteq V$ is *saturated in $L$*, written $L_1 \preceq_{\mathrm{sat}} L$, if $L_1 \subseteq L$ and for every $c \in \mathcal{O} \setminus \{0\}$ and $x \in L$, $c x \in L_1 \implies x \in L_1$.
- **Primitivity (`PrimIn`):** An element $u \in L_1$ is *primitive in $L_1$*, written $u \in \mathrm{Prim}(L_1)$, if whenever $u = c x$ with $c \in \mathcal{O}$ and $x \in L_1$, the scalar $c$ is a unit in $\mathcal{O}^\times$.
- **$D$-Good Submodule (`GoodSub`):** For $D \in \mathbb{R}$, $L_1$ is *$D$-good in $L$ for $\beta$*, written $\mathrm{GoodSub}_p(\beta, L, L_1, D)$, if $L_1 \preceq_{\mathrm{sat}} L$ and for every $u \in \mathrm{Prim}(L_1)$ there exists $u' \in L$ such that $v_K(\beta(u, u')) \le_{\mathrm{fin}} D$.
- **Good Share and Bad Share (`GoodShare`, `badShare`):** For $\kappa \in \mathbb{R}$, $\mathrm{GoodShare}_p(\beta, L, D, \kappa)$ asserts that there exists $L_1 \subseteq V$ with $\mathrm{GoodSub}_p(\beta, L, L_1, D)$ and $(1 - \kappa)\operatorname{finrank}_{\mathcal{O}}(L) \le \operatorname{finrank}_{\mathcal{O}}(L_1)$. Here $\operatorname{finrank}_{\mathcal{O}}(M) \in \mathbb{N}$ is the finite $\mathcal{O}$-rank of $M$ (equal to $\operatorname{rank}_{\mathcal{O}}(M)$ when finite, and $0$ when $\operatorname{rank}_{\mathcal{O}}(M) \ge \aleph_0$). The **bad-direction share** is
  $$\mathrm{badShare}_p(\beta, L, D) := \begin{cases} 0 & \text{if } \operatorname{finrank}_{\mathcal{O}}(L) = 0, \\ \dfrac{\operatorname{finrank}_{\mathcal{O}}(L) - \sup\{n \in \mathbb{N} : \exists L_1,\; \mathrm{GoodSub}_p(\beta, L, L_1, D) \wedge \operatorname{finrank}_{\mathcal{O}}(L_1) = n\}}{\operatorname{finrank}_{\mathcal{O}}(L)} & \text{otherwise.} \end{cases}$$

### 2.3 Segment Data, Kept Blocks, and Block/Segment Lattices

Fix integers $s \ge 0$ and $r \ge 1$.
- **Segment datum (`SegData`):** A tuple $S = (\sigma, G, d, b_{\mathrm{top}}, b_+, a, Y, \Lambda, E_0)$ where $\sigma \in \mathbb{N}$ ($\sigma \le s$), $G \in \mathbb{N}$, $d : \{0,\dots,s-1\} \to \mathbb{N}$, $b_{\mathrm{top}} : \{0,\dots,s-1\} \to \mathbb{N}$, $b_+ \in \mathbb{N}$, $a \in \mathbb{N}$, and $Y, \Lambda, E_0 \in \mathbb{R}$. We set:
  $$P_i := p^{G - d(i)}, \qquad Q_j := p^G, \qquad t := s - \sigma, \qquad A_0 := \left\lfloor \frac{a - E_0}{Q_j} \right\rfloor \in \mathbb{Z}.$$
- **Segment block (`SegBlock`):** A 6-tuple $b = (r_z, r_y, o, w, \mathrm{sg}, o_+)$ where $r_z, r_y : \{0,\dots,s-1\} \times \{0,\dots,r\} \to \mathbb{N}$, $o, w, \mathrm{sg} : \{0,\dots,s-1\} \to \mathbb{N}$, and $o_+ \in \mathbb{N}$. Given $a_{\mathrm{top}} : \{0,\dots,s-1\} \to \mathbb{N}$, define the coarse quotients and capacities:
  $$\mathrm{coarseA}_i(b) := \left\lfloor \frac{b_{\mathrm{top}}(i) - \sum_{c=0}^{r} r_z(i,c)}{P_i} \right\rfloor, \qquad \mathrm{coarseC}_i(a_{\mathrm{top}}, b) := \left\lfloor \frac{a_{\mathrm{top}}(i) - \sum_{c=0}^{r} r_y(i,c)}{P_i} \right\rfloor,$$
  $$o_{\mathrm{eff}}(b, i) := \begin{cases} w(i) + \mathrm{sg}(i) & \text{if } i < \sigma, \\ o(i) & \text{if } i \ge \sigma, \end{cases} \qquad \mathrm{cap}(b, \ell) := A_0 + \sum_{0 \le i < \ell} \bigl(\mathrm{coarseA}_i(b) - o_{\mathrm{eff}}(b, i)\bigr) \in \mathbb{Z},$$
  $$O_+(b) := \mathrm{cap}(b, s) + \left(\frac{\Lambda}{r+1} + \frac{4}{p^2}\right) \sum_{i=0}^{s-1} \frac{2a}{P_i} + \frac{\Lambda b_+}{r+1} \in \mathbb{R}.$$
- **Digit compatibility (`DigitsOK`):** $\mathrm{DigitsOK}_p(S, a_{\mathrm{top}}, b)$ holds if for every $i \in \{0,\dots,s-1\}$ and $c \in \{0,\dots,r\}$:
  1. $r_z(i,c) < P_i$ and $r_y(i,c) < P_i$;
  2. $\sum_{c=0}^r r_z(i,c) \le b_{\mathrm{top}}(i)$ and $P_i \mid \bigl(b_{\mathrm{top}}(i) - \sum_{c=0}^r r_z(i,c)\bigr)$;
  3. $\sum_{c=0}^r r_y(i,c) \le a_{\mathrm{top}}(i)$ and $P_i \mid \bigl(a_{\mathrm{top}}(i) - \sum_{c=0}^r r_y(i,c)\bigr)$.
- **Kept blocks (`Kept`):** $\mathrm{Kept}_p(r, S, a_{\mathrm{top}}, b)$ holds if $\mathrm{DigitsOK}_p(S, a_{\mathrm{top}}, b)$ holds together with:
  - for all $i \ge \sigma$: $o(i) \le \mathrm{coarseA}_i(b)$, $o(i) \le \mathrm{cap}(b, i) + \frac{\Lambda}{r+1} \mathrm{coarseA}_i(b)$, and $w(i) = \mathrm{sg}(i) = 0$;
  - for all $i < \sigma$: $o(i) = 0$, $w(i) \le \mathrm{coarseA}_i(b)$, $\mathrm{sg}(i) \le \mathrm{coarseC}_i(a_{\mathrm{top}}, b)$, $w(i) + \mathrm{sg}(i) \le \mathrm{coarseA}_i(b)(1 + 4/p^2) + \frac{\Lambda}{r+1}\mathrm{cap}(b, i)$, and $\mathrm{sg}(i) \le \frac{2\Lambda A_0}{r+1}$;
  - $o_+ \le O_+(b)$.
- **Special constant (`specConst`), Block Generators (`SSZ`), Block Lattice (`blockLat`), and Segment Lattice (`segLat`):** For each block $b$, set
  $$\mathrm{sp}(b) := \prod_{i < \sigma} (\mathrm{coarseA}_i(b) - w(i))! \, \mathrm{sg}(i)! \in \mathbb{N}.$$
  Set $N := 2s + 1$. The **block variable set** is
  $$\mathrm{BVar}(N, r, t) := (\{0, \dots, N\} \times \{0, \dots, r-1\}) \sqcup (\{0, \dots, t\} \times \{0, 1\}),$$
  whose coordinates we denote by $X_{u, c}$ ($0 \le u \le 2s$, $0 \le c < r$), $\xi_c := X_{2s+1, c}$ ($0 \le c < r$), $Z_i$ (the $(i, 0)$-coordinate, $0 \le i \le t$), and $S_i$ (the $(i, 1)$-coordinate, $0 \le i \le t$). Let $\mathcal{V}_b := K[\mathrm{BVar}(2s+1, r, t)]$.

  To specify the $\mathcal{O}$-submodule $\mathrm{SSZ}(b) \subseteq \mathcal{V}_b$ explicitly, we first define a **chain letter datum** $L = (\mathrm{vec}, \mathrm{deg})$ of length $N$ as a pair $\mathrm{vec} : \{0, \dots, N-1\} \to \{\mathrm{true}, \mathrm{false}\}$ and $\mathrm{deg} : \{0, \dots, N-1\} \to \mathbb{N}$. The **segment chain** $L_0 := \mathrm{segChain}_p(S, a_{\mathrm{top}}, b)$ of length $N = 2s+1$ has $\mathrm{vec}(a) = \mathrm{true}$ iff $a$ is even, and degree function
  $$\mathrm{deg}_{L_0}(a) := \begin{cases} o_+ & \text{if } a = 2s, \\ w(a/2) & \text{if } a < 2s \text{ is even and } a/2 < \sigma, \\ o(a/2) & \text{if } a < 2s \text{ is even and } a/2 \ge \sigma, \\ \mathrm{coarseC}_{(a-1)/2}(a_{\mathrm{top}}, b) - \mathrm{sg}((a-1)/2) & \text{if } a < 2s \text{ is odd and } (a-1)/2 < \sigma, \\ \mathrm{coarseC}_{(a-1)/2}(a_{\mathrm{top}}, b) & \text{if } a < 2s \text{ is odd and } (a-1)/2 \ge \sigma. \end{cases}$$
  The **segment tie datum** $T := \mathrm{segTies}_p(S, b)$ has $t = s - \sigma$ tie positions $\mathrm{pos}(i) := 2(\sigma + i)$ and scalar exponents $z(i) := \mathrm{coarseA}_{\sigma+i}(b) - o(\sigma+i)$ for $0 \le i < t$, together with $q := t + 1$ cuts
  $$J_k := \begin{cases} 2(\sigma + k) + 1 & \text{if } 0 \le k < t, \\ 2s + 1 & \text{if } k = t, \end{cases} \qquad \mathrm{thr}_k := \lfloor \mathrm{cap}(b, u_k) - m \rfloor \in \mathbb{Z},$$
  where $u_k := \sigma + k$ for $k < t$ and $u_t := s$. Set $z_+ := a_+ - o_+$.

  The **quadratic pair forms** in $\mathcal{V}_b$ are
  $$\hat{E}_i := Z_i S_i + \sum_{c=0}^{r-1} X_{\mathrm{pos}(i), c} X_{\mathrm{pos}(i)+1, c} \quad (0 \le i < t), \qquad E_+ := Z_t S_t + \sum_{c=0}^{r-1} X_{2s, c} \xi_c.$$
  A **level pair** $(j, j_+)$ with $j : \{0, \dots, t-1\} \to \mathbb{N}$ and $j_+ \in \mathbb{N}$ is **valid** (`LevelOK`) if
  $$j(i) \le \min\bigl(\mathrm{deg}_{L_0}(\mathrm{pos}(i)),\; \mathrm{deg}_{L_0}(\mathrm{pos}(i) + 1)\bigr) \quad (0 \le i < t) \qquad \text{and} \qquad j_+ \le \min\bigl(\mathrm{deg}_{L_0}(2s),\; b_+\bigr).$$
  For each valid level $(j, j_+)$, define the reduced chain letter datum $L(j, j_+)$ with $\mathrm{vec}_{L(j, j_+)} := \mathrm{vec}_{L_0}$ and
  $$\mathrm{deg}_{L(j, j_+)}(a) := \mathrm{deg}_{L_0}(a) - \sum_{i=0}^{t-1} j(i)\bigl(\mathbf{1}_{a = \mathrm{pos}(i)} + \mathbf{1}_{a = \mathrm{pos}(i)+1}\bigr) - j_+ \mathbf{1}_{a = 2s}.$$
  For any chain letter datum $L$ of length $N$ and any cut $J' \in \mathbb{N}$, the Lie algebra $\mathfrak{gl}_r(K)$ acts on $K[\{0,\dots,N-1\} \times \{0,\dots,r-1\}]$ via
  $$\rho_{L, J'}(e_{c,d}) := \sum_{0 \le \ell < \min(N, J')} \begin{cases} X_{\ell, c} \frac{\partial}{\partial X_{\ell, d}} & \text{if } \mathrm{vec}_L(\ell) = \mathrm{true}, \\ -X_{\ell, d} \frac{\partial}{\partial X_{\ell, c}} & \text{if } \mathrm{vec}_L(\ell) = \mathrm{false}, \end{cases}$$
  and each monomial $X^\mu$ has $c$-weight $\mathrm{chWt}_{L, J', c}(\mu) := \sum_{0 \le \ell < \min(N, J')} (\mathbf{1}_{\mathrm{vec}_L(\ell)=\mathrm{true}} - \mathbf{1}_{\mathrm{vec}_L(\ell)=\mathrm{false}})\,\mu(\ell, c)$. Let $\mathrm{Pol}_K(r, L) \subseteq K[\{0,\dots,N-1\} \times \{0,\dots,r-1\}]$ be the $K$-subspace of polynomials homogeneous of multidegree $\mathrm{deg}_L(a)$ in each block $\{X_{a, c}\}_{c=0}^{r-1}$, and let $Y_{\mathrm{cond}}(K, L, J', M)$ be the largest $\rho_{L, J'}(\mathfrak{gl}_r)$-stable $K$-subspace supported on monomials with $\mathrm{chWt}_{L, J', 0}(\mu) \le M$. Then
  $$\mathrm{YjtZ}_{\mathcal{O}}(L(j, j_+), J, \mathrm{thr}) := \Bigl(\mathrm{Pol}_K(r, L(j, j_+)) \cap \bigcap_{k=0}^{q-1} Y_{\mathrm{cond}}(K, L(j, j_+), J_k, \mathrm{thr}_k)\Bigr) \cap \mathrm{IntPol}_{\mathcal{O}}(\{0,\dots,N-1\} \times \{0,\dots,r-1\}).$$
  Similarly, $\Xi\mathrm{PolZ}_{\mathcal{O}}(b_+ - j_+) \subseteq \mathrm{IntPol}_{\mathcal{O}}(\mathrm{BVar}(N, r, t))$ is the $\mathcal{O}$-submodule of integral polynomials depending only on $\{\xi_0, \dots, \xi_{r-1}\}$ and homogeneous of total degree $b_+ - j_+$. Viewing $y \in \mathrm{YjtZ}_{\mathcal{O}}$ inside $\mathcal{V}_b$ via $(u, c) \mapsto X_{u, c}$, the generator set at level $(j, j_+)$ is
  $$\mathrm{gens}_b(j, j_+) := \left\{ \left(\prod_{i=0}^{t-1} \hat{E}_i^{j(i)}\right) E_+^{j_+} \left(\prod_{i=0}^{t-1} Z_i^{z(i)}\right) Z_t^{z_+} \cdot y(X) \cdot g(\xi) \;:\; y \in \mathrm{YjtZ}_{\mathcal{O}}(L(j, j_+), J, \mathrm{thr}),\; g \in \Xi\mathrm{PolZ}_{\mathcal{O}}(b_+ - j_+) \right\},$$
  and the block $\mathcal{O}$-submodule is $\mathrm{SSZ}(b) := \operatorname{span}_{\mathcal{O}}\bigl(\bigcup_{(j, j_+) \text{ valid}} \mathrm{gens}_b(j, j_+)\bigr) \subseteq \mathcal{V}_b$. Define:
  - $W_b := \operatorname{span}_K(\mathrm{SSZ}(b)) \subseteq \mathcal{V}_b$ and $\mathrm{blockRank}(b) := \dim_K(W_b)$;
  - $\mathrm{blockLat}(b) := W_b \cap \mathrm{bbSpec}_{\mathcal{O}}(p, \mathrm{BVar}(2s+1, r, t), \mathrm{sp}(b)) \subseteq \mathcal{V}_b$;
  - $\mathrm{blockForm}_b(f, g) := \mathrm{sp}(b) \cdot \langle f, g \rangle_{\mathrm{Fock}} \in K$;
  - the ambient segment space $\mathrm{SegVs} := \prod_{b \in \mathrm{SegBlock}(s, r)} \mathcal{V}_b$, with **segment lattice**
    $$\mathrm{segLat}(a_{\mathrm{top}}, a_+, m) := \prod_{b} \begin{cases} \mathrm{blockLat}(a_{\mathrm{top}}, a_+, m, b) & \text{if } \mathrm{Kept}_p(r, S, a_{\mathrm{top}}, b), \\ \{0\} & \text{otherwise,} \end{cases}$$
    and **orthogonal segment form**
    $$\mathrm{segForm}(f, g) := \sum_{b} \mathrm{sp}(b) \cdot \langle f(b), g(b) \rangle_{\mathrm{Fock}}$$
    (a finite sum whenever $f$ or $g$ has finite support, in particular on $\mathrm{segLat}$ once kept-block finiteness is proved).
  - The point bad-share is $\kappa_T(a_{\mathrm{top}}, a_+) := \mathrm{badShare}_p(\mathrm{segForm}, \mathrm{segLat}(a_{\mathrm{top}}, a_+, m), D)$.

### 2.4 Circular-Chain Orbits, Model Masses, Window Box, and Threshold Tower

Let $X$ be a local growth-bound instance (`flipOneThree.Inst`) with prime $p$, rank $r \ge 1$ (so $k := r + 1$), ambient DVR $\mathcal{O}$, circular-chain length $n' \ge 1$, marked subset $T \subseteq \mathbb{Z}/n'\mathbb{Z}$ (identified with $\{0,\dots,n'-1\}$), segment index $j$, real margin $m \ge 0$, window shifts $x_a, x_b \ge 0$, and parameters $a, b', Y, Y_b, N = |T| \text{ (or } |T_{\mathrm{even}}|)$, $N_1, Q, \Lambda = \Lambda(C_0), E_0$.
- **Circular distance & segments:** For $x, y \in \{0,\dots,n'-1\}$, set $\mathrm{cdist}(x, y) := (y + n' - x) \bmod n'$ and $\mathrm{posAdd}(x, d) := (x + d) \bmod n'$. Let $\mathrm{evenTops}(T)$ be the sorted list of even elements of $T$, with length $\mathrm{numSeg}(T)$. For $j \in \{0,\dots,\mathrm{numSeg}(T)-1\}$, let $\mathrm{segStart}_j$ be the $j$-th even top, $\mathrm{segNext}_j$ the $((j+1)\bmod \mathrm{numSeg}(T))$-th even top, and
  $$\mathrm{segG}_j := \begin{cases} n' & \text{if } \mathrm{cdist}(\mathrm{segStart}_j, \mathrm{segNext}_j) = 0, \\ \mathrm{cdist}(\mathrm{segStart}_j, \mathrm{segNext}_j) & \text{otherwise.} \end{cases}$$
  Let $\mathrm{segDists}_j$ be the sorted duplicate-free list of distances $\mathrm{cdist}(\mathrm{segStart}_j, u)$ over odd $u \in T$ with $0 < \mathrm{cdist}(\mathrm{segStart}_j, u) < \mathrm{segG}_j$, of length $s := \mathrm{segS}_j$, and define $\mathrm{segPos}_j(i) := \mathrm{posAdd}(\mathrm{segStart}_j, \mathrm{segDists}_j[i])$. For any full tuple $a_T : \{0,\dots,n'-1\} \to \mathbb{N}$, its segment projections are $\mathrm{segATop}_j(a_T)(i) := a_T(\mathrm{segPos}_j(i))$ and $\mathrm{segAPlus}_j(a_T) := a_T(\mathrm{segNext}_j)$.
- **Window box:** Set $\mathrm{hi} := \lfloor a + a/(kY) + x_a \rfloor$, $\mathrm{winA} := \{a, a+1, \dots, \mathrm{hi}\}$, and $\mathrm{box}(X) := \mathrm{winA}^s \times \mathrm{winA}$. The window mean of any function $\kappa : \mathrm{winA}^s \times \mathrm{winA} \to \mathbb{R}$ is
  $$\mathrm{meanBox}_X(\kappa) := \frac{1}{|\mathrm{winA}|^{s+1}} \sum_{a_{\mathrm{top}} \in \mathrm{winA}^s} \sum_{a_+ \in \mathrm{winA}} \kappa(a_{\mathrm{top}}, a_+),$$
  and $\mathrm{meanKapT}_X(D) := \mathrm{meanBox}_X(\kappa_T)$.
- **Digit classes & model masses:** Let $\mathrm{digSet} := \prod_{i=0}^{s-1} \{0,\dots,P_i - 1\}^{r+1}$ and $\mathrm{clSet} := \mathrm{digSet} \times \mathrm{digSet}$. A pair $d_\ell = (r_z, r_y) \in \mathrm{clSet}$ is *compatible* with $a_{\mathrm{top}}$, written $\mathrm{Compat}(d_\ell, a_{\mathrm{top}})$, if $\mathrm{DigitsOK}_p(S, a_{\mathrm{top}}, \mathrm{digitBlock}(r_z, r_y))$ holds, where $\mathrm{digitBlock}(r_z, r_y) := (r_z, r_y, 0, 0, 0, 0)$. Define the symmetric-power dimension
  $$\mathrm{symDim}(k, A) := \begin{cases} 0 & \text{if } A < 0, \\ \binom{A + k - 1}{k - 1} & \text{if } A \ge 0, \end{cases}$$
  the multidegree model dimension $\mathrm{dimMM}(k, A_0, A, C) := \mathrm{symDim}(k, A_0) \prod_{i=0}^{s-1} \mathrm{symDim}(k, A_i)\,\mathrm{symDim}(k, C_i)$, and the digit-class model mass
  $$m_{\mathrm{cl}}(d_\ell, a_{\mathrm{top}}) := \mathrm{dimMM}\bigl(r+1, A_0, \mathrm{coarseA}(\mathrm{digitBlock}(d_\ell)), \mathrm{coarseC}(a_{\mathrm{top}}, \mathrm{digitBlock}(d_\ell))\bigr) \cdot \mathrm{symDim}(r+1, b_+).$$
  The total model mass at $a_{\mathrm{top}}$ is $M_{\mathrm{cl}}(a_{\mathrm{top}}) := \sum_{d_\ell \in \mathrm{clSet},\; \mathrm{Compat}(d_\ell, a_{\mathrm{top}})} m_{\mathrm{cl}}(d_\ell, a_{\mathrm{top}})$.
- **Window hypotheses (`HI`), admissibility (`adm11`, `AdmNoK`, `admitted`), and transported tower (`TransportedAlt`):**
  - **Logarithmic depth function (`depthD`) and window hypotheses (`HI`):** Set
  $$\mathrm{lg}_A(p, a, r) := \log_p(8a + r) + 1, \qquad \kappa_0(p, a, N_T, r) := 2 N_T (r + 1) \log_p(a), \qquad \kappa_1(p, a, r) := r^2 \mathrm{lg}_A(p, a, r),$$
  where $N_T := |T|$. For any constant $C \in \mathbb{R}$, the valuation depth threshold is
  $$\mathrm{depthD}(C) = \mathrm{depthD}(C, p, a, N_T, N_1, r, Y) := C Y^2 N_1^2 (r + 1)^2 \mathrm{lg}_A(p, a, r) + 2 \kappa_0(p, a, N_T, r).$$
  The local window hypothesis predicate $\mathrm{HI}(C_0, C_{Yb}, C_{de}, C_k, C_D, C_b, C_c; X)$ bundles the local window inequalities on $X$, including in particular $1 \le Y$, $k^2 Y^2 \le p$, $1 \le N$, $0 \le \Lambda$, $0 < b'$, $C_{Yb} \le Y_b$, $2 Y_b N \Lambda < k$, $p < a/b'$, $0 \le x_a \le 2 \Lambda b'/k$, $s \le N_1$, $k Y^2 \log a \le a/b'$, and $0 \le m \le b'/(k Q Y)$.
- **Admissibility conditions (`adm1`–`adm11`, `AdmNoK`, `admitted`):** Let $\mathrm{BlockLetters}(X)$ denote the set of all reduced chain letter data $L(j, j_+)$ arising from kept blocks $b$ at valid levels $(j, j_+)$ over $(a_{\mathrm{top}}, a_+) \in \mathrm{winA}^s \times \mathrm{winA}$, and set $e_1 := \lceil \kappa_1(p, a, r) \rceil$. For $n \in \{r, r-1\}$, let $\mathrm{chOps}_j$ (resp. $\mathrm{chOps}'_j$) denote the $\mathfrak{gl}_r$ (resp. $\mathfrak{gl}_{r-1}$) action $\rho_{L, j}$ on $K[\{0,\dots,2s\}\times\{0,\dots,r-1\}]$. For $n \ge 1$, let $\mathrm{GLCoord}_R(n) := R[x_{i,j}]_{0 \le i,j < n}[\det(x)^{-1}]$ be the coordinate ring of $\mathrm{GL}_n$ over $R$, let $g_{0,r} := x_{0, r} \in \mathrm{GLCoord}_R(r+1)$, and for $c \in \mathbb{Z}$ and $\kappa \in \mathbb{Z}^r$, let $H_B(R, r, c, \kappa) \subseteq \mathrm{GLCoord}_R(r+1)$ be the space of regular functions $f$ satisfying the Borel covariance $f(b g) = u_0^c \prod_{i=1}^r u_i^{\kappa_{i-1}} f(g)$ for every lower-triangular matrix $b$ with diagonal entries $(u_0, \dots, u_r)$. Let $\mathrm{resMat}_{\mathcal{O}, r}$ be the $(r+2)\times(r+2)$ block-bordered matrix $\bigl(\begin{smallmatrix} 1 & \mathbf{y}^T \\ 0 & (x_{i,j}) \end{smallmatrix}\bigr)$ with entries in $\mathrm{GLCoord}_{\mathcal{O}}(r+1)[y_0,\dots,y_r]$. The eleven admissibility predicates on $X$ are:
  1. **$\mathrm{adm}_1(X)$ (Isotypic projection integrality):** Under $\mathrm{HI}(X)$, for every $L \in \mathrm{BlockLetters}(X)$ and every $j \le 2s+1$, all $\mathfrak{gl}_r$- and $\mathfrak{gl}_{r-1}$-isotypic projections $e$ for $\mathrm{chOps}_j$ and $\mathrm{chOps}'_j$ exist, are Fock-self-adjoint on $\mathrm{Pol}_K(r, L)$, commute across nested cuts $j \le j'$, and satisfy $p^{e_1} e(\mathrm{IntPol}_{\mathcal{O}}) \subseteq \mathrm{IntPol}_{\mathcal{O}}$ and $p^{e_1} e(\mathrm{bbSpec}_{\mathcal{O}}(p, 1)) \subseteq \mathrm{bbSpec}_{\mathcal{O}}(p, 1)$ on $\mathrm{Pol}_K(r, L)$.
  2. **$\mathrm{adm}_2(X)$ (Highest-weight Weyl lattice bounds):** For every irreducible highest-weight $\mathfrak{gl}_{n+1}(K)$-module $V$ ($n+1 \le r$) with highest-weight vector $v$ of weight $\lambda$ satisfying $\ell(\lambda) \le 8a$, the dual Weyl lattice $\nabla_{\mathcal{O}}(\lambda, v)$ and standard Weyl lattice $\Delta_{\mathcal{O}}(v)$ satisfy $p^{e_1} \nabla_{\mathcal{O}}(\lambda, v) \subseteq \Delta_{\mathcal{O}}(v)$, and every $U_{\mathcal{O}}(\mathfrak{gl}_{n+1})$-stable $\mathcal{O}$-lattice $M \subseteq V$ normalized so $M \cap V_\lambda = \mathcal{O} v$ satisfies $\Delta_{\mathcal{O}}(v) \subseteq M \subseteq \nabla_{\mathcal{O}}(\lambda, v)$.
  3. **$\mathrm{adm}_3(X)$ (Branching highest-weight projections):** Under $\mathrm{HI}(X)$, for every $L \in \mathrm{BlockLetters}(X)$, $j \le 2s+1$, and $\mathfrak{gl}_{r-1}$-dominant weight $\lambda \in \mathbb{Z}^r$, there exists a Fock-self-adjoint idempotent $P$ projecting the $\lambda$-weight space onto its $\mathfrak{gl}_{r-1}$-highest-weight subspace (annihilating $\mathfrak{gl}_{r-1}$-lowering images) such that $p^{e_1} P(F) \in \mathrm{IntPol}_{\mathcal{O}}$ for every integral $F \in \mathrm{Pol}_K(r, L)$ of weight $\lambda$.
  4. **$\mathrm{ArchimedeanSignatureMatching}$ (Divisibility in $H_B$):** For every DVR $\mathcal{O}$, $r \ge 1$, $c \in \mathbb{Z}$, $\kappa \in \mathbb{Z}^r$, and $f \in H_B(\mathcal{O}, r, c, \kappa)$ divisible by $g_{0,r}$ in $\mathrm{GLCoord}_{\mathcal{O}}(r+1)$, we have $f = g_{0,r} f_1$ with $f_1 \in H_B(\mathcal{O}, r, c-1, \kappa)$.
  5. **$\mathrm{adm}_5$ (Integral congruence lift in $H_B$):** If $f \in H_B(\mathcal{O}, r, c, \kappa)$ ($r \ge 1$), $a \in \mathcal{O} \setminus \{0\}$, and $h \in \mathrm{GLCoord}_{\mathcal{O}}(r+1)$ satisfy $g_{0,r} \mid (f - a h)$, then there exists $f' \in H_B(\mathcal{O}, r, c, \kappa)$ with $g_{0,r} \mid (h - f')$.
  6. **$\mathrm{adm}_6$ (Characteristic-zero branching dimension identity):** Over any field $K$ of characteristic $0$, for $r \ge 1$ and $\kappa_0 \le c$, $\dim_K(H_B(K, r, c, \kappa) / g_{0,r}) + \dim_K H_B(K, r, c-1, \kappa) = \dim_K H_B(K, r, c, \kappa)$, and $\dim_K(H_B(K, r, c, \kappa) / g_{0,r}) = \sum_{\kappa' \in \prod_{i=0}^{r-2} [\kappa_{i+1}, \kappa_i]} \dim_K H_B(K, r-1, c, \kappa')$.
  7. **$\mathrm{adm}_7$ (Restriction-matrix injectivity and $\mathrm{GL}_{r+2}$ branching):** Evaluating at $\mathrm{resMat}_{\mathcal{O}, r}$ maps $H_B(\mathcal{O}, r+1, c, \kappa)$ injectively into $\mathrm{GLCoord}_{\mathcal{O}}(r+1)[y_0,\dots,y_r]$ with every monomial coefficient lying in $H_B(\mathcal{O}, r, \kappa_0, (\kappa_1,\dots,\kappa_r))$, preserves divisibility by $a \in \mathcal{O} \setminus \{0\}$ within $H_B$, and satisfies $g_{0,r+1}^e \mid f \iff y_r^e \mid \mathrm{eval}_{\mathrm{resMat}}(f)$ for all $e \in \mathbb{N}$.
  8. **$\mathrm{adm}_8(X)$ (Frobenius-path span of $\mathrm{YjtZ}$):** For every chain letter datum $L$ of length $N$ and cuts $J_k \le N$, $\mathrm{YjtZ}_{\mathcal{O}}(L, J, \mathrm{thr})$ equals the $\mathcal{O}$-span of the standard Frobenius-path basis polynomials $\Psi(\mu, I)$ indexed by admissible path pairs $(P, I)$ with $\mu(J_k, 0) \le \mathrm{thr}_k$.
  9. **$\mathrm{adm}_9(X)$ (Global-to-segment dimension inequality):** Under $\mathrm{HI}(X)$, for every $a_T'$ in the window and $m \ge 0$, $(1 - \kappa_{\mathrm{margin}}) \dim_K \mathrm{HH}(a_T', b_T) \le \mathrm{gaussianNumber}(p^{n'}, r+1) \prod_j \mathrm{segRank}_j(a_T', m)$, and for $m \le b'/(kQY)$ we have $\kappa_{\mathrm{margin}} \le C_s N N_1 / Y$.
  10. **$\mathrm{adm}_{10}(X)$ (Zero-margin digit-class rank upper bound):** Under $\mathrm{HI}(X)$, for every $a_T'$ in the window, segment $j$, and compatible $(r_z, r_y)$, $\mathrm{rankOnDigits}(a_T', j, 0, r_z, r_y) \le m_{\mathrm{cl}}((r_z, r_y), \mathrm{segATop}_j(a_T'))$.
  11. **$\mathrm{adm}_{11}(X)$ (Margin-uniform digit-class rank sandwich):** Under $\mathrm{HI}(X)$, for every full window tuple $a_T'$ satisfying $\mathrm{InWinA}(a_T')$ (all coordinates in $[a, a + a/(kY) + x_a]$ and $b_T$ in its window), every $m \in [0, b'/(kQY)]$, and every compatible digit pair $(r_z, r_y)$,
      $$\frac{1}{2} m_{\mathrm{cl}}\bigl((r_z, r_y), \mathrm{segATop}_j(a_T')\bigr) \le \mathrm{rankOnDigits}(a_T', j, m, r_z, r_y) \le m_{\mathrm{cl}}\bigl((r_z, r_y), \mathrm{segATop}_j(a_T')\bigr),$$
      where $\mathrm{rankOnDigits}$ is the sum of $\mathrm{blockRank}(b)$ over all kept blocks $b$ with $(b.r_z, b.r_y) = (r_z, r_y)$.
  - $\mathrm{AdmNoK}(X)$ is the conjunction of the non-key admissibility conditions $(\mathrm{adm}_1, \mathrm{adm}_2, \mathrm{adm}_3, \mathrm{adm}_8, \mathrm{adm}_9, \mathrm{adm}_{10}, \mathrm{adm}_{11})$, and $\mathrm{admitted}(X)$ adds the four key hypotheses $(\mathrm{ArchimedeanSignatureMatching}, \mathrm{adm}_5, \mathrm{adm}_6, \mathrm{adm}_7)$, so $\mathrm{admitted}(X) \implies \mathrm{AdmNoK}(X)$ directly by projection.
  - $\mathrm{Conclusion}_1(C; X)$ asserts $\mathrm{HI}(X) \implies \mathrm{meanKapT}_X(\mathrm{depthD}(C)) \le C(t+1)N_1/Y$.
  - $\mathrm{IntegralityFromMetric}(C)$ asserts $\forall X,\; \mathrm{admitted}(X) \implies \mathrm{Conclusion}_1(C; X)$.
  - For a 9-parameter predicate $P(C_0, C_{Yb}, C_{de}, C_k, C_D, C_b, C_{E1}, C_{E2}, C_c)$, the **transported threshold quantifier** $\mathrm{TransportedAlt}(P)$ is:
    $$\forall C_c \ge 0,\; \exists T_0 > 0,\; \forall C_0 \ge T_0,\; \exists T_1 > 0,\; \forall C_{E1}, C_{E2} \ge T_1,\; \exists T_2 > 0,\; \forall C_{Yb}, C_{de}, C_k, C_D, C_b \ge T_2,\; P(\cdots).$$
  - $\mathrm{DigitClassRemainingUniform}(D)$ asserts $\mathrm{TransportedAlt}\bigl(\forall C_\kappa, C_s \in \mathbb{R},\; \exists C \ge 1,\; \forall X,\; \mathrm{AdmNoK}(X) \implies \mathrm{SegmentWeightedCountingBound}(C; X)\bigr)$, where $\mathrm{SegmentWeightedCountingBound}(C; X)$ asserts that under $\mathrm{HI}(X)$ and $C(t+1)N_1 < Y$, there exist $g : \mathrm{winA}^s \times \mathrm{winA} \times \mathrm{SegBlock}(s, r) \to \mathbb{N}$ and $\varepsilon \ge 0$ such that:
    1. $2 \varepsilon e^3 \le C(t+1)N_1 / Y$;
    2. for every $(a_{\mathrm{top}}, a_+) \in \mathrm{box}(X)$ and every kept block $b$, there exists a $\mathrm{depthD}(C)$-good submodule $L_2 \subseteq \mathrm{blockLat}(b)$ for $\mathrm{blockForm}_b$ with $\operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(b)) \le \operatorname{finrank}_{\mathcal{O}}(L_2) + g(a_{\mathrm{top}}, a_+, b)$;
    3. (**Digit-Class Dimension Comparison**) for every $d_\ell \in \mathrm{clSet}$,
       $$\sum_{\substack{a = (a_{\mathrm{top}}, a_+) \in \mathrm{box}(X) \\ \mathrm{Compat}(d_\ell, a_{\mathrm{top}})}} \mathrm{clSum}(g(a), a_{\mathrm{top}}, d_\ell) \le \varepsilon \sum_{\substack{a = (a_{\mathrm{top}}, a_+) \in \mathrm{box}(X) \\ \mathrm{Compat}(d_\ell, a_{\mathrm{top}})}} m_{\mathrm{cl}}(d_\ell, a_{\mathrm{top}}),$$
       where $\mathrm{clSum}(f, a_{\mathrm{top}}, d_\ell) := \sum_{b:\; \mathrm{Kept}(a_{\mathrm{top}}, b) \wedge (b.r_z, b.r_y) = d_\ell} f(b)$.
  - $\mathrm{IntegralityFromMetricForLargeConstants}(D)$ asserts $\mathrm{TransportedAlt}\bigl(\forall C_\kappa, C_s \in \mathbb{R},\; \exists C > 0,\; \mathrm{IntegralityFromMetric}(C)\bigr)$.

---

## 3. DVR Rank-vs-Span Equality, Lattice Absorption, and Unconditional Block-Rank Identity

In this section we prove unconditionally that the $\mathcal{O}$-rank of every block lattice $\mathrm{blockLat}(b)$ equals the $K$-dimension $\mathrm{blockRank}(b)$ of its ambient $K$-span $W_b = \operatorname{span}_K(\mathrm{SSZ}(b))$.

### Proposition 3.1 (Denominator Clearing and Localization Rank Equality)
*Let $\mathcal{O}$ be an integral domain with fraction field $K = \operatorname{Frac}(\mathcal{O})$, let $V$ be a $K$-vector space, and let $M \subseteq V$ be an $\mathcal{O}$-submodule. Then:*
1. *(Denominator clearing)* *For every $y \in \operatorname{span}_K(M)$, there exists $s \in \mathcal{O} \setminus \{0\}$ such that $s y \in M$.*
2. *(Localization)* *The inclusion $\iota : M \hookrightarrow \operatorname{span}_K(M)$ exhibits $\operatorname{span}_K(M)$ as the localization $S^{-1}M$ at $S = \mathcal{O} \setminus \{0\}$.*
3. *(Rank equality)* $\operatorname{rank}_{\mathcal{O}}(M) = \dim_K(\operatorname{span}_K(M))$ *and* $\operatorname{finrank}_{\mathcal{O}}(M) = \operatorname{finrank}_K(\operatorname{span}_K(M))$.

*Proof.*
(1) Write $y = \sum_{j=1}^m (a_j / b_j) x_j$ with $a_j \in \mathcal{O}$, $b_j \in \mathcal{O} \setminus \{0\}$, and $x_j \in M$. Set $s := \prod_{j=1}^m b_j$. Since $\mathcal{O}$ is an integral domain, $s \ne 0$, and $s y = \sum_{j=1}^m \bigl(a_j \prod_{i \ne j} b_i\bigr) x_j \in M$.
(2) We verify the three localization axioms for $\iota : M \to \operatorname{span}_K(M)$ with respect to $S = \mathcal{O} \setminus \{0\}$:
- Every $s \in S$ acts bijectively on $\operatorname{span}_K(M)$ because $\mathcal{O} \hookrightarrow K$ is injective and $s$ is invertible in $K$, with inverse $y \mapsto s^{-1} y$.
- Every $y \in \operatorname{span}_K(M)$ has the form $s^{-1} \iota(s y)$ for some $s \in S$ by part (1).
- The map $\iota$ is injective (if $\iota(x_1) = \iota(x_2)$ in $V$, then $x_1 = x_2$ in $M$, so $1 \cdot x_1 = 1 \cdot x_2$).
(3) Because $K = S^{-1}\mathcal{O}$ and $\operatorname{span}_K(M) \cong S^{-1}M$ via $\iota$, localization preserves module rank over an integral domain: any $\mathcal{O}$-linearly independent family in $M$ remains $K$-linearly independent in $S^{-1}M$, and any $K$-linearly independent family in $S^{-1}M$ can be scaled by a common denominator (for finite subsets) or coordinatewise denominators (for arbitrary families) into an $\mathcal{O}$-linearly independent family in $M$. Hence $\operatorname{rank}_{\mathcal{O}}(M) = \operatorname{rank}_K(\operatorname{span}_K(M))$, and taking cardinal-to-natural truncation yields $\operatorname{finrank}_{\mathcal{O}}(M) = \operatorname{finrank}_K(\operatorname{span}_K(M))$. $\square$

### Proposition 3.2 (Polynomial Denominator Clearing and Rescaled Fock-Lattice Absorption)
*Let $\mathcal{O}$ be a DVR satisfying the valuation axioms of Section 2.1 for a prime $p$, let $\sigma$ be any variable index set, and let $\mathrm{sp} \in \mathbb{N}$. Then:*
1. $\mathrm{IntPol}_{\mathcal{O}}(\sigma) \subseteq \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp})$.
2. *For every $F \in K[\sigma]$, there exists $d \in \mathcal{O} \setminus \{0\}$ such that $d F \in \mathrm{IntPol}_{\mathcal{O}}(\sigma)$.*
3. *For every $K$-subspace $W \subseteq K[\sigma]$, $\operatorname{span}_K\bigl(W \cap \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp})\bigr) = W$.*

*Proof.*
(1) Let $F = \sum_{\mu \in \operatorname{supp}(F)} c_\mu X^\mu \in \mathrm{IntPol}_{\mathcal{O}}(\sigma)$. By definition $c_\mu \in \mathcal{O}$, so $v_K(c_\mu) \ge 0$ by Valuation Axiom (6). Since $v_p(\mu!) \ge 0$ and $v_p(\mathrm{sp}) \ge 0$, we have
$$v_K(c_\mu) + \frac{1}{2} v_p(\mu!) + \frac{1}{2} v_p(\mathrm{sp}) \ge 0$$
for every $\mu \in \operatorname{supp}(F)$. Hence each monomial $c_\mu X^\mu$ lies in the generating set of $\mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp})$, and so $F \in \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp})$.
(2) The set $\{c_\mu : \mu \in \operatorname{supp}(F)\} \subseteq K$ is finite; writing each $c_\mu = a_\mu / b_\mu$ with $b_\mu \in \mathcal{O} \setminus \{0\}$ and setting $d := \prod_{\mu \in \operatorname{supp}(F)} b_\mu \ne 0$, every coefficient of $d F$ lies in $\mathcal{O}$, i.e., $d F \in \mathrm{IntPol}_{\mathcal{O}}(\sigma)$.
(3) The inclusion $\subseteq$ is immediate since $W \cap \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp}) \subseteq W$ and $W$ is a $K$-subspace. Conversely, given $x \in W$, choose $d \in \mathcal{O} \setminus \{0\}$ with $d x \in \mathrm{IntPol}_{\mathcal{O}}(\sigma)$ by (2). Then $d x \in W$ (as $W$ is a $K$-subspace) and $d x \in \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp})$ by (1), so $d x \in W \cap \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp})$. Multiplying by $d^{-1} \in K$ yields $x = d^{-1}(d x) \in \operatorname{span}_K(W \cap \mathrm{bbSpec}_{\mathcal{O}}(p, \sigma, \mathrm{sp}))$. $\square$

### Theorem 3.3 (Unconditional Block-Rank Identity and Finite-Dimensionality of Block Spans)
*For every instance $X$, every $(a_{\mathrm{top}}, a_+) \in \mathrm{box}(X)$, and every block $b \in \mathrm{SegBlock}(s, r)$:*
1. $\operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(b)) = \mathrm{blockRank}(b)$. *In particular, the uniform rank identity $\mathrm{RestRk}(X)$ holds unconditionally.*
2. *Every generator of $\mathrm{SSZ}(b)$ has total degree at most*
   $$\mathrm{degBound}(b) := \left(\sum_{i} 2 \deg_{\mathrm{LL}}(\mathrm{pos}_i)\right) + 2 B + \left(\sum_i z_i\right) + z_+ + \left(\sum_a \deg_{\mathrm{LL}}(a)\right) + B,$$
   *so $W_b = \operatorname{span}_K(\mathrm{SSZ}(b))$ is finite-dimensional over $K$.*

*Proof.*
(1) Apply Proposition 3.1(3) to $M = \mathrm{blockLat}(b) = W_b \cap \mathrm{bbSpec}_{\mathcal{O}}(p, \mathrm{BVar}(2s+1, r, t), \mathrm{sp}(b))$, and then Proposition 3.2(3) to $W = W_b$:
$$\operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(b)) = \operatorname{finrank}_K\bigl(\operatorname{span}_K(W_b \cap \mathrm{bbSpec}_{\mathcal{O}})\bigr) = \operatorname{finrank}_K(W_b) = \mathrm{blockRank}(b).$$
(2) Each generator of $\mathrm{SSZ}(b)$ at a valid level $(j, j_+)$ is a product of six factors: $\prod_i \hat{E}_i^{j_i}$ (each $\hat{E}_i$ is a sum of quadratic monomials $X_u X_v$, and $j_i \le \deg_{\mathrm{LL}}(\mathrm{pos}_i)$, contributing degree $\le \sum_i 2\deg_{\mathrm{LL}}(\mathrm{pos}_i)$); $E_+^{j_+}$ (quadratic with $j_+ \le B$, contributing $\le 2B$); $\prod_i Z_i^{z_i}$ (degree $\le \sum_i z_i$); $Z_+^{z_+}$ (degree $\le z_+$); the renamed chain polynomial $y$ (multidegree bounded coordinatewise by $\deg_{\mathrm{LL}}(a)$, total degree $\le \sum_a \deg_{\mathrm{LL}}(a)$); and the auxiliary polynomial $g$ (degree $\le B$). Subadditivity of total degree under multiplication places $\mathrm{SSZ}(b)$, hence $W_b$, inside the finite-dimensional space of polynomials of total degree $\le \mathrm{degBound}(b)$ in the finite variable set $\mathrm{BVar}(2s+1, r, t)$. $\square$

---

## 4. Block-Direct-Sum Saturation, Kept-Block Finiteness, and Reduction to Segment Counting

We now lift block-level good submodules to the segment lattice $\mathrm{segLat}$ and prove the finite-rank reduction from $\mathrm{Conclusion}_1$ to segment-level block defect bounds.

### Lemma 4.1 (Bad-Share Upper Bound and DVR Block-Sum Saturation)
1. *For any $\mathcal{O}$-submodule $L \subseteq V$, form $\beta$, threshold $D \in \mathbb{R}$, and $\kappa \ge 0$, we have $\mathrm{badShare}_p(\beta, L, D) \le 1$, and $\mathrm{GoodShare}_p(\beta, L, D, \kappa) \implies \mathrm{badShare}_p(\beta, L, D) \le \kappa$.*
2. *Let $L_2 : \mathrm{SegBlock}(s, r) \to \mathrm{Sub}_{\mathcal{O}}(\mathcal{V}_b)$ assign to every kept block $b$ a submodule $L_2(b)$ satisfying $\mathrm{GoodSub}_p(\mathrm{blockForm}_b, \mathrm{blockLat}(b), L_2(b), D)$. Define the product submodule*
   $$\mathrm{segSub}(a_{\mathrm{top}}, L_2) := \prod_{b} \begin{cases} L_2(b) & \text{if } \mathrm{Kept}_p(r, S, a_{\mathrm{top}}, b), \\ \{0\} & \text{otherwise.} \end{cases}$$
   *Then $\mathrm{GoodSub}_p(\mathrm{segForm}, \mathrm{segLat}(a_{\mathrm{top}}, a_+, m), \mathrm{segSub}(a_{\mathrm{top}}, L_2), D)$ holds.*

*Proof.*
(1) If $\operatorname{finrank}_{\mathcal{O}}(L) = 0$, then $\mathrm{badShare}_p(\beta, L, D) = 0 \le \min(1, \kappa)$. Otherwise $\operatorname{finrank}_{\mathcal{O}}(L) > 0$, so every submodule $L' \subseteq L$ satisfies $\operatorname{finrank}_{\mathcal{O}}(L') \le \operatorname{finrank}_{\mathcal{O}}(L)$ (as $\operatorname{rank}_{\mathcal{O}}(L) < \aleph_0$). Thus the supremum $S_*$ of $\operatorname{finrank}_{\mathcal{O}}(L')$ over $D$-good submodules is bounded above by $\operatorname{finrank}_{\mathcal{O}}(L)$ and bounded below by $0$, giving $\mathrm{badShare} = (\operatorname{finrank}_{\mathcal{O}}(L) - S_*)/\operatorname{finrank}_{\mathcal{O}}(L) \le 1$. If $\mathrm{GoodShare}_p(\beta, L, D, \kappa)$ holds with witness $L_1$, then $S_* \ge \operatorname{finrank}_{\mathcal{O}}(L_1) \ge (1 - \kappa)\operatorname{finrank}_{\mathcal{O}}(L)$, whence $\mathrm{badShare} \le \kappa$.

(2) **Inclusion and saturation:** Both $\mathrm{segSub}(a_{\mathrm{top}}, L_2) \subseteq \mathrm{segLat}$ and saturation $c x \in \mathrm{segSub} \implies x \in \mathrm{segSub}$ (for $c \in \mathcal{O} \setminus \{0\}$ and $x \in \mathrm{segLat}$) hold coordinatewise on every block $b$: for kept $b$ they follow from $L_2(b) \preceq_{\mathrm{sat}} \mathrm{blockLat}(b)$, while for non-kept $b$ we have $x(b) = 0 \in \{0\}$.

**Primitivity and pairing bound:** Let $u \in \mathrm{Prim}(\mathrm{segSub}(a_{\mathrm{top}}, L_2))$, and let $\varpi \in \mathcal{O}$ be a uniformizer of the DVR $\mathcal{O}$ (so $\mathfrak{m}_{\mathcal{O}} = (\varpi)$ and $\varpi \notin \mathcal{O}^\times$). We claim there exists a kept block $b$ such that $u(b) \in \mathrm{Prim}(L_2(b))$. Suppose for contradiction that no such kept block exists. Then for every kept block $b$, since $u(b) \in L_2(b)$ is not primitive, there exist $c_b \in \mathcal{O} \setminus \mathcal{O}^\times = \mathfrak{m}_{\mathcal{O}}$ and $x_b \in L_2(b)$ with $u(b) = c_b x_b$. Writing $c_b = \varpi c_b'$ with $c_b' \in \mathcal{O}$, we obtain $y(b) := c_b' x_b \in L_2(b)$ with $u(b) = \varpi y(b)$. Setting $y(b) := 0$ for non-kept blocks $b$ gives an element $y \in \mathrm{segSub}(a_{\mathrm{top}}, L_2)$ such that $u = \varpi y$. By primitivity of $u$ in $\mathrm{segSub}(a_{\mathrm{top}}, L_2)$, $\varpi$ would be a unit in $\mathcal{O}$, contradicting $\varpi \in \mathfrak{m}_{\mathcal{O}}$.

Fix a kept block $b$ with $u(b) \in \mathrm{Prim}(L_2(b))$. Since $\mathrm{GoodSub}_p(\mathrm{blockForm}_b, \mathrm{blockLat}(b), L_2(b), D)$ holds, there exists $u'_b \in \mathrm{blockLat}(b)$ with $v_K(\mathrm{blockForm}_b(u(b), u'_b)) \le_{\mathrm{fin}} D$. Define $u' \in \mathrm{segLat}$ to have coordinate $u'_b$ at block $b$ and $0$ at all blocks $b' \ne b$. Because $\langle f(b'), 0 \rangle_{\mathrm{Fock}} = 0$ for all $b' \ne b$, the orthogonal block sum collapses to the single term at $b$:
$$\mathrm{segForm}(u, u') = \mathrm{blockForm}_b(u(b), u'_b),$$
whose valuation is $\le_{\mathrm{fin}} D$. This proves $\mathrm{GoodSub}_p(\mathrm{segForm}, \mathrm{segLat}, \mathrm{segSub}(a_{\mathrm{top}}, L_2), D)$. $\square$

### Lemma 4.2 (Kept-Block Finiteness and Product Rank Additivity)
1. *(Finite bounding box)* *For any $p, r, S, a_{\mathrm{top}}$, the set $\mathcal{K}(a_{\mathrm{top}}) := \{b \in \mathrm{SegBlock}(s, r) : \mathrm{Kept}_p(r, S, a_{\mathrm{top}}, b)\}$ is finite.*
2. *(Rank additivity over finite products)* *For any integral domain $\mathcal{O}$ and any family of $\mathcal{O}$-modules $\{M_b\}_{b \in \mathcal{K}(a_{\mathrm{top}})}$:*
   $$\operatorname{rank}_{\mathcal{O}}\bigl(\mathrm{segSub}(a_{\mathrm{top}}, M)\bigr) = \sum_{b \in \mathcal{K}(a_{\mathrm{top}})} \operatorname{rank}_{\mathcal{O}}(M_b).$$
   *Hence if every $\operatorname{rank}_{\mathcal{O}}(M_b) < \aleph_0$, then $\operatorname{finrank}_{\mathcal{O}}(\mathrm{segSub}(a_{\mathrm{top}}, M)) = \sum_{b \in \mathcal{K}(a_{\mathrm{top}})} \operatorname{finrank}_{\mathcal{O}}(M_b)$; if some kept block has $\operatorname{rank}_{\mathcal{O}}(M_b) \ge \aleph_0$, then $\operatorname{finrank}_{\mathcal{O}}(\mathrm{segSub}(a_{\mathrm{top}}, M)) = 0$.*

*Proof.*
(1) From the definitions of $\mathrm{coarseA}$ and $\mathrm{coarseC}$, $\mathrm{coarseA}_i(b) \le b_{\mathrm{top}}(i)$ and $\mathrm{coarseC}_i(a_{\mathrm{top}}, b) \le a_{\mathrm{top}}(i)$ for all $i$. Since $o_{\mathrm{eff}}(b, i) \ge 0$, every partial capacity satisfies
$$\mathrm{cap}(b, \ell) = A_0 + \sum_{i < \ell} (\mathrm{coarseA}_i(b) - o_{\mathrm{eff}}(b, i)) \le A_0 + \sum_{i=0}^{s-1} b_{\mathrm{top}}(i).$$
Consequently, for every $b \in \mathcal{K}(a_{\mathrm{top}})$:
- $0 \le r_z(i, c), r_y(i, c) < P_i$ (from $\mathrm{DigitsOK}$);
- $0 \le o(i) \le b_{\mathrm{top}}(i)$ (either $0$ for $i < \sigma$ or $\le \mathrm{coarseA}_i(b) \le b_{\mathrm{top}}(i)$ for $i \ge \sigma$);
- $0 \le w(i) \le b_{\mathrm{top}}(i)$ and $0 \le \mathrm{sg}(i) \le a_{\mathrm{top}}(i)$ (by the complementary cases);
- $0 \le o_+ \le \lfloor M \rfloor$, where $M := \bigl(A_0 + \sum_i b_{\mathrm{top}}(i)\bigr) + (\Lambda/(r+1) + 4/p^2)\sum_i 2a/P_i + \Lambda b_+/(r+1)$ is independent of $b$.
Since $b \mapsto (r_z, r_y, o, w, \mathrm{sg}, o_+)$ is injective into a finite Cartesian product of finite sets, $\mathcal{K}(a_{\mathrm{top}})$ is finite.

(2) For an integral domain $\mathcal{O}$ and two $\mathcal{O}$-modules $M, N$, the short exact sequence $0 \to M \to M \times N \to N \to 0$ yields $\operatorname{rank}_{\mathcal{O}}(M \times N) = \operatorname{rank}_{\mathcal{O}}(M) + \operatorname{rank}_{\mathcal{O}}(N)$ (since localization at $\mathcal{O}\setminus\{0\}$ is exact and turns this into a short exact sequence of $K$-vector spaces). Induction on the finite cardinality of $\mathcal{K}(a_{\mathrm{top}})$ gives $\operatorname{rank}_{\mathcal{O}}(\prod_{b \in \mathcal{K}(a_{\mathrm{top}})} M_b) = \sum_{b \in \mathcal{K}(a_{\mathrm{top}})} \operatorname{rank}_{\mathcal{O}}(M_b)$. The projection $\mathrm{segSub}(a_{\mathrm{top}}, M) \xrightarrow{\sim} \prod_{b \in \mathcal{K}(a_{\mathrm{top}})} M_b$ is an $\mathcal{O}$-linear isomorphism (non-kept coordinates are $0$), proving the rank identity and its finite/infinite $\operatorname{finrank}$ consequences. $\square$

### Theorem 4.3 (Small-Range Triviality and Segment-Form Reduction)
*Let $X$ be an instance and $C \in \mathbb{R}$. Suppose that whenever $\mathrm{HI}(X)$ and $C(t+1)N_1 < Y$ hold, there exists a block defect function $g : \mathrm{winA}^s \times \mathrm{winA} \times \mathrm{SegBlock}(s, r) \to \mathbb{N}$ such that:*
1. *for every $(a_{\mathrm{top}}, a_+) \in \mathrm{box}(X)$ and every $b \in \mathcal{K}(a_{\mathrm{top}})$, there exists $L_2(b) \subseteq \mathrm{blockLat}(b)$ with $\mathrm{GoodSub}_p(\mathrm{blockForm}_b, \mathrm{blockLat}(b), L_2(b), \mathrm{depthD}(C))$ and $\operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(b)) \le \operatorname{finrank}_{\mathcal{O}}(L_2(b)) + g(a_{\mathrm{top}}, a_+, b)$;*
2. $\mathrm{meanBox}_X(\mathrm{shareB}(g)) \le C(t+1)N_1 / Y$, *where*
   $$\mathrm{shareB}(g)(a_{\mathrm{top}}, a_+) := \frac{\sum_{b \in \mathcal{K}(a_{\mathrm{top}})} g(a_{\mathrm{top}}, a_+, b)}{\sum_{b \in \mathcal{K}(a_{\mathrm{top}})} \operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(a_{\mathrm{top}}, a_+, m, b))}$$
   *(with convention $0/0 = 0$).*

*Then $\mathrm{Conclusion}_1(C; X)$ holds.*

*Proof.*
Assume $\mathrm{HI}(X)$ holds (in particular $Y \ge 1 > 0$).
- **Case 1 (Small range $Y \le C(t+1)N_1$):** By Lemma 4.1(1), $\kappa_T(a_{\mathrm{top}}, a_+) \le 1$ pointwise, so $\mathrm{meanKapT}_X(\mathrm{depthD}(C)) = \mathrm{meanBox}_X(\kappa_T) \le 1 \le C(t+1)N_1 / Y$.
- **Case 2 (Large range $C(t+1)N_1 < Y$):** Fix $(a_{\mathrm{top}}, a_+) \in \mathrm{box}(X)$ and form $L := \mathrm{segSub}(a_{\mathrm{top}}, L_2)$. By Lemma 4.1(2), $\mathrm{GoodSub}_p(\mathrm{segForm}, \mathrm{segLat}, L, \mathrm{depthD}(C))$ holds. We claim $(1 - \mathrm{shareB}(g)(a_{\mathrm{top}}, a_+))\operatorname{finrank}_{\mathcal{O}}(\mathrm{segLat}) \le \operatorname{finrank}_{\mathcal{O}}(L)$.
  - If some $b \in \mathcal{K}(a_{\mathrm{top}})$ had $\operatorname{rank}_{\mathcal{O}}(\mathrm{blockLat}(b)) \ge \aleph_0$, then $\operatorname{finrank}_{\mathcal{O}}(\mathrm{segLat}) = 0$ by Lemma 4.2(2) and the inequality is $0 \le \operatorname{finrank}_{\mathcal{O}}(L)$.
  - Otherwise every kept block has finite rank; hence every $L_2(b) \subseteq \mathrm{blockLat}(b)$ also has finite rank. Setting $R := \sum_{b \in \mathcal{K}} \operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(b))$, $R_2 := \sum_{b \in \mathcal{K}} \operatorname{finrank}_{\mathcal{O}}(L_2(b))$, and $G := \sum_{b \in \mathcal{K}} g(a_{\mathrm{top}}, a_+, b)$, Lemma 4.2(2) gives $\operatorname{finrank}_{\mathcal{O}}(\mathrm{segLat}) = R$, $\operatorname{finrank}_{\mathcal{O}}(L) = R_2$, and hypothesis (1) summed over $\mathcal{K}(a_{\mathrm{top}})$ gives $R \le R_2 + G$. If $R = 0$ the inequality is $0 \le R_2$; if $R > 0$, then $(1 - G/R)R = R - G \le R_2$.
  Since $\mathrm{shareB}(g)(a_{\mathrm{top}}, a_+) \ge 0$, Lemma 4.1(1) yields $\kappa_T(a_{\mathrm{top}}, a_+) \le \mathrm{shareB}(g)(a_{\mathrm{top}}, a_+)$. Averaging over $\mathrm{box}(X)$ gives $\mathrm{meanKapT}_X(\mathrm{depthD}(C)) \le \mathrm{meanBox}_X(\mathrm{shareB}(g)) \le C(t+1)N_1 / Y$. $\square$

---

## 5. Weighted Bipartite Double Counting and Circular-Chain Realization

### Theorem 5.1 (Weighted Bipartite Double-Counting Inequality)
*Let $A$ and $\Delta$ be finite sets, let $\mathrm{rel} \subseteq \Delta \times A$ be a binary relation, and let $n, \mathrm{rk}, m : \Delta \times A \to \mathbb{R}$ and $\varepsilon, K \ge 0$ satisfy:*
1. $n(d, a) \ge 0$ *and* $m(d, a) \ge 0$ *for all $d \in \Delta$, $a \in A$;*
2. *(Half-rank floor)* $\mathrm{rk}(d, a) \ge \frac{1}{2} m(d, a)$ *whenever $(d, a) \in \mathrm{rel}$;*
3. *(Class-wise defect bound)* $\sum_{a \in A:\; \mathrm{rel}(d, a)} n(d, a) \le \varepsilon \sum_{a \in A:\; \mathrm{rel}(d, a)} m(d, a)$ *for all $d \in \Delta$;*
4. *($K$-flatness)* *Writing $M(a) := \sum_{d \in \Delta:\; \mathrm{rel}(d, a)} m(d, a)$, we have $M(a) \le K M(a')$ for all $a, a' \in A$.*

*Then, writing $N(a) := \sum_{d:\; \mathrm{rel}(d,a)} n(d,a)$ and $\mathrm{Den}(a) := \sum_{d:\; \mathrm{rel}(d,a)} \mathrm{rk}(d,a)$ (with $0/0 = 0$),*
$$\sum_{a \in A} \frac{N(a)}{\mathrm{Den}(a)} \le 2 \varepsilon K |A|.$$

*Proof.*
For every $a \in A$, we have $N(a) \ge 0$, $M(a) \ge 0$, and summing (2) over $d$ gives $\mathrm{Den}(a) \ge \frac{1}{2} M(a)$. Interchanging the order of summation over $\Delta$ and $A$ and applying (3) yields
$$\sum_{a \in A} N(a) = \sum_{d \in \Delta} \sum_{a:\; \mathrm{rel}(d,a)} n(d,a) \le \varepsilon \sum_{d \in \Delta} \sum_{a:\; \mathrm{rel}(d,a)} m(d,a) = \varepsilon T, \qquad T := \sum_{a \in A} M(a) \ge 0.$$
- **Degenerate case $T = 0$:** Then $\sum_{a \in A} N(a) \le 0$. Since $N(a) \ge 0$, we have $N(a) = 0$ for all $a \in A$, so the left-hand side is $0 \le 2\varepsilon K |A|$.
- **Positive case $T > 0$:** For each $a \in A$, summing the $K$-flatness inequality $M(a') \le K M(a)$ over $a' \in A$ gives
  $$T = \sum_{a' \in A} M(a') \le K |A| M(a).$$
  Since $T > 0$, this forces $K |A| > 0$, $M(a) > 0$, and hence $\mathrm{Den}(a) \ge \frac{1}{2} M(a) \ge \frac{T}{2 K |A|} > 0$. Therefore, for every $a \in A$,
  $$\frac{N(a)}{\mathrm{Den}(a)} \le N(a) \cdot \frac{2 K |A|}{T}.$$
  Summing over $a \in A$ and using $\sum_{a \in A} N(a) \le \varepsilon T$ yields
  $$\sum_{a \in A} \frac{N(a)}{\mathrm{Den}(a)} \le \left(\sum_{a \in A} N(a)\right) \frac{2 K |A|}{T} \le (\varepsilon T) \frac{2 K |A|}{T} = 2 \varepsilon K |A|. \qquad \square$$

### Proposition 5.2 (Circular-Chain Window Realization and Half-Rank Floor)
*Let $T \subseteq \{0,\dots,n'-1\}$ and $j \in \{0,\dots,\mathrm{numSeg}(T)-1\}$. Then:*
1. *The segment position map $\mathrm{segPos}_j : \{0,\dots,s-1\} \to \{0,\dots,n'-1\}$ is injective, and $\mathrm{segPos}_j(i) \ne \mathrm{segNext}_j$ for all $i \in \{0,\dots,s-1\}$.*
2. *For any $a_0 \in \mathbb{N}$, $a_{\mathrm{top}} : \{0,\dots,s-1\} \to \mathbb{N}$, and $a_+ \in \mathbb{N}$, define $\mathrm{realW}(a_0, a_{\mathrm{top}}, a_+) : \{0,\dots,n'-1\} \to \mathbb{N}$ by*
   $$\mathrm{realW}(a_0, a_{\mathrm{top}}, a_+)(u) := \begin{cases} a_{\mathrm{top}}(i) & \text{if } u = \mathrm{segPos}_j(i), \\ a_+ & \text{if } u = \mathrm{segNext}_j, \\ a_0 & \text{otherwise.} \end{cases}$$
   *Then $\mathrm{realW}$ is well-defined, satisfies $\mathrm{segATop}_j(\mathrm{realW}) = a_{\mathrm{top}}$ and $\mathrm{segAPlus}_j(\mathrm{realW}) = a_+$, and every entry lies in $\{a_0, a_+\} \cup \operatorname{im}(a_{\mathrm{top}})$.*
3. *Under $\mathrm{HI}(X)$ and $\mathrm{adm}_{11}(X)$, for every $(a_{\mathrm{top}}, a_+) \in \mathrm{box}(X)$ and every $d_\ell \in \mathrm{clSet}$ with $\mathrm{Compat}(d_\ell, a_{\mathrm{top}})$,*
   $$\frac{1}{2} m_{\mathrm{cl}}(d_\ell, a_{\mathrm{top}}) \le \mathrm{clSum}\bigl(\mathrm{blockRank}(a_{\mathrm{top}}, a_+), a_{\mathrm{top}}, d_\ell\bigr).$$

*Proof.*
(1) By definition of $\mathrm{segG}_j$, $\mathrm{segG}_j \le n'$ (either $n'$ or a remainder modulo $n'$). Every distance $d = \mathrm{segDists}_j[i]$ satisfies $0 < d < \mathrm{segG}_j \le n'$, and the list $\mathrm{segDists}_j$ has no duplicates. If $\mathrm{posAdd}(x, d) = \mathrm{posAdd}(x, d')$ with $d, d' < n'$, then $(x + d) \equiv (x + d') \pmod{n'}$, so $d \equiv d' \pmod{n'}$, hence $d = d'$. Thus $\mathrm{segPos}_j$ is injective. In addition, if $\mathrm{segPos}_j(i) = \mathrm{segNext}_j$, then $\mathrm{cdist}(\mathrm{segStart}_j, \mathrm{segNext}_j) = (((\mathrm{segStart}_j + d) \bmod n') + n' - \mathrm{segStart}_j) \bmod n' = d \bmod n' = d$. By definition of $\mathrm{segG}_j$, either $d = 0$ (contradicting $0 < d$) or $\mathrm{segG}_j = d$ (contradicting $d < \mathrm{segG}_j$).

(2) Well-definedness and the projection identities $\mathrm{segATop}_j(\mathrm{realW}) = a_{\mathrm{top}}$, $\mathrm{segAPlus}_j(\mathrm{realW}) = a_+$ follow immediately from part (1).

(3) Set $a_T' := \mathrm{realW}(a, a_{\mathrm{top}}, a_+)$. Under $\mathrm{HI}(X)$ we have $Y \ge 1$, $k > 0$, $x_a \ge 0$, so $a \in [a, a + a/(kY) + x_a]$; every element $x \in \mathrm{winA}$ satisfies $a \le x \le \lfloor a + a/(kY) + x_a \rfloor \le a + a/(kY) + x_a$. Hence $\mathrm{InWinA}(a_T')$ holds. Applying $\mathrm{adm}_{11}(X)$ to $a_T'$ and $m \in [0, b'/(kQY)]$ (from $\mathrm{HI}(X)$) and substituting $\mathrm{segATop}_j(a_T') = a_{\mathrm{top}}$, $\mathrm{segAPlus}_j(a_T') = a_+$ gives the half-rank floor. $\square$

### Theorem 5.3 (Window Mean Bound from Digit-Class Comparison and Flatness)
*Assume $\mathrm{HI}(X)$, $\mathrm{adm}_{11}(X)$, and $\mathrm{RestRk}(X)$. Suppose $g : \mathrm{winA}^s \times \mathrm{winA} \times \mathrm{SegBlock}(s, r) \to \mathbb{N}$ and $\varepsilon, K \ge 0$ satisfy Digit-Class Dimension Comparison with parameter $\varepsilon$ and $K$-flatness $\mathrm{RestFlat}(K)$ ($M_{\mathrm{cl}}(a_{\mathrm{top}}) \le K M_{\mathrm{cl}}(a_{\mathrm{top}}')$ for all $a_{\mathrm{top}}, a_{\mathrm{top}}' \in \mathrm{winA}^s$). Then*
$$\mathrm{meanBox}_X(\mathrm{shareB}(g)) \le 2 \varepsilon K.$$
*Consequently, if $2\varepsilon K \le C(t+1)N_1 / Y$ and $g$ bounds the block defect of $D$-good submodules on every kept block (as in Theorem 4.3(1)), then $\mathrm{Conclusion}_1(C; X)$ holds.*

*Proof.*
Apply Theorem 5.1 with $A = \mathrm{box}(X)$ (cardinality $|\mathrm{winA}|^{s+1}$), $\Delta = \mathrm{clSet}$, $\mathrm{rel}(d_\ell, (a_{\mathrm{top}}, a_+)) \iff \mathrm{Compat}(d_\ell, a_{\mathrm{top}})$, $n(d_\ell, a) = \mathrm{clSum}(g(a), a_{\mathrm{top}}, d_\ell)$, $\mathrm{rk}(d_\ell, a) = \mathrm{clSum}(\mathrm{blockRank}(a), a_{\mathrm{top}}, d_\ell)$, and $m(d_\ell, a) = m_{\mathrm{cl}}(d_\ell, a_{\mathrm{top}})$.
- Hypothesis (2) is Proposition 5.2(3).
- Hypothesis (3) is Digit-Class Dimension Comparison.
- Hypothesis (4) is $\mathrm{RestFlat}(K)$.
For each $a = (a_{\mathrm{top}}, a_+) \in \mathrm{box}(X)$, partitioning the finite set $\mathcal{K}(a_{\mathrm{top}})$ by the digit-pair fiber $b \mapsto (b.r_z, b.r_y) \in \mathrm{clSet}$ (every kept block satisfies $\mathrm{DigitsOK}$, so its digit pair lies in $\mathrm{clSet}$ and is compatible with $a_{\mathrm{top}}$) gives
$$N(a) = \sum_{b \in \mathcal{K}(a_{\mathrm{top}})} g(a_{\mathrm{top}}, a_+, b), \qquad \mathrm{Den}(a) = \sum_{b \in \mathcal{K}(a_{\mathrm{top}})} \mathrm{blockRank}(a_{\mathrm{top}}, a_+, b).$$
By $\mathrm{RestRk}(X)$ (Theorem 3.3(1)), $\mathrm{blockRank}(b) = \operatorname{finrank}_{\mathcal{O}}(\mathrm{blockLat}(b))$ for every kept block $b$, so $N(a)/\mathrm{Den}(a) = \mathrm{shareB}(g)(a_{\mathrm{top}}, a_+)$. Dividing Theorem 5.1's inequality by $|\mathrm{box}(X)| = |\mathrm{winA}|^{s+1}$ gives $\mathrm{meanBox}_X(\mathrm{shareB}(g)) \le 2\varepsilon K$. Combining with Theorem 4.3 yields $\mathrm{Conclusion}_1(C; X)$. $\square$

---

## 6. Base-$P$ Digit-Class Factorization and Unconditional $e^3$-Flatness

We now prove unconditionally that $\mathrm{RestFlat}(e^3)$ holds whenever $C_{Yb} \ge 1$, $\mathrm{HI}(X)$ holds, and $s \le Y$.

### Theorem 6.1 (Base-$P$ Simplex Partition Identity)
*For any integers $r \ge 0$, $a \ge 0$, and $P \ge 1$,*
$$\binom{a + r}{r} = \sum_{\substack{\rho \in \{0,\dots,P-1\}^{r+1} \\ \sum_{c=0}^r \rho_c \le a,\;\; P \mid (a - \sum_{c=0}^r \rho_c)}} \binom{(a - \sum_{c=0}^r \rho_c)/P + r}{r}.$$

*Proof.*
Let $\mathrm{Ev}(r+1, a) := \{e \in \mathbb{N}^{r+1} : \sum_{c=0}^r e_c = a\}$. By standard stars-and-bars, $|\mathrm{Ev}(r+1, a)| = \binom{a + r}{r} = \mathrm{symDim}(r+1, a)$. Partition $\mathrm{Ev}(r+1, a)$ into fibers of the residue-modulo-$P$ map
$$\Phi : \mathrm{Ev}(r+1, a) \to \{0,\dots,P-1\}^{r+1}, \qquad \Phi(e)_c := e_c \bmod P.$$
Fix $\rho \in \{0,\dots,P-1\}^{r+1}$. For any $e \in \Phi^{-1}(\rho)$, writing $e_c = \rho_c + P e'_c$ with $e'_c = \lfloor e_c / P \rfloor \in \mathbb{N}$ gives
$$a = \sum_{c=0}^r e_c = \sum_{c=0}^r \rho_c + P \sum_{c=0}^r e'_c.$$
Hence $\Phi^{-1}(\rho)$ is empty unless $\sum_{c=0}^r \rho_c \le a$ and $P \mid (a - \sum_{c=0}^r \rho_c)$. When both conditions hold, the map $e' \mapsto (\rho_c + P e'_c)_{c=0}^r$ is a bijection from $\mathrm{Ev}\bigl(r+1, (a - \sum_c \rho_c)/P\bigr)$ onto $\Phi^{-1}(\rho)$ (injectivity follows from $P > 0$; surjectivity follows from the Euclidean division $e_c = \rho_c + P \lfloor e_c / P \rfloor$). Summing fiber cardinalities over $\rho \in \{0,\dots,P-1\}^{r+1}$ yields the identity. $\square$

### Theorem 6.2 (Exact Model-Mass Factorization)
*Assume $p > 0$. Define the $a_{\mathrm{top}}$-independent constant*
$$\mathrm{cst}_M := \mathrm{symDim}(r+1, A_0) \cdot \mathrm{symDim}(r+1, b_+) \cdot \prod_{i=0}^{s-1} \sum_{\rho \in \{0,\dots,P_i - 1\}^{r+1}} f_A(i, \rho),$$
*where $f_A(i, \rho) := \mathrm{symDim}\bigl(r+1, (b_{\mathrm{top}}(i) - \sum_c \rho_c)/P_i\bigr)$ if $\sum_c \rho_c \le b_{\mathrm{top}}(i)$ and $P_i \mid (b_{\mathrm{top}}(i) - \sum_c \rho_c)$, and $0$ otherwise. Then for every $a_{\mathrm{top}} : \{0,\dots,s-1\} \to \mathbb{N}$,*
$$M_{\mathrm{cl}}(a_{\mathrm{top}}) = \mathrm{cst}_M \cdot \prod_{i=0}^{s-1} \binom{a_{\mathrm{top}}(i) + r}{r}.$$

*Proof.*
Define $f_C(i, a_i, \rho)$ analogously with $a_i$ in place of $b_{\mathrm{top}}(i)$. For any $(r_z, r_y) \in \mathrm{clSet} = \mathrm{digSet} \times \mathrm{digSet}$, every entry automatically satisfies $r_z(i, c) < P_i$ and $r_y(i, c) < P_i$. Therefore $\mathrm{Compat}((r_z, r_y), a_{\mathrm{top}})$ holds if and only if every factor $f_A(i, r_z(i))$ and $f_C(i, a_{\mathrm{top}}(i), r_y(i))$ is taken in its non-zero branch; if compatibility fails, at least one factor vanishes, so in both cases
$$\mathbf{1}_{\mathrm{Compat}((r_z, r_y), a_{\mathrm{top}})} \, m_{\mathrm{cl}}((r_z, r_y), a_{\mathrm{top}}) = \mathrm{symDim}(r+1, A_0)\,\mathrm{symDim}(r+1, b_+) \left(\prod_{i=0}^{s-1} f_A(i, r_z(i))\right)\left(\prod_{i=0}^{s-1} f_C(i, a_{\mathrm{top}}(i), r_y(i))\right).$$
Summing over $(r_z, r_y) \in \mathrm{digSet} \times \mathrm{digSet}$ separates the $r_z$-sum and the $r_y$-sum, and since $\mathrm{digSet} = \prod_{i=0}^{s-1} \{0,\dots,P_i-1\}^{r+1}$, each sum factors coordinatewise:
$$M_{\mathrm{cl}}(a_{\mathrm{top}}) = \mathrm{cst}_M \cdot \prod_{i=0}^{s-1} \sum_{\rho \in \{0,\dots,P_i - 1\}^{r+1}} f_C(i, a_{\mathrm{top}}(i), \rho).$$
Since $p > 0$, each $P_i = p^{G - d(i)} \ge 1$. Applying Theorem 6.1 to each inner sum evaluates it to $\binom{a_{\mathrm{top}}(i) + r}{r}$, completing the proof. $\square$

### Lemma 6.3 (Monotone Binomial Ratio Bound)
*For all integers $r \ge 0$ and $1 \le x \le y$,*
$$\binom{y + r}{r} \le \left(\frac{y}{x}\right)^r \binom{x + r}{r}.$$

*Proof.*
We induct on $r$. For $r = 0$, both sides equal $1$. Assuming the inequality for $r$, note that $y/x \ge 1$ implies
$$y + r + 1 \le y + \frac{y}{x}(r + 1) = \frac{y}{x}(x + r + 1).$$
Using the identity $(m + r + 1)\binom{m + r}{r} = (r + 1)\binom{m + r + 1}{r + 1}$ for $m \in \{x, y\}$, we obtain
$$(r + 1)\binom{y + r + 1}{r + 1} = (y + r + 1)\binom{y + r}{r} \le \frac{y}{x}(x + r + 1) \left(\frac{y}{x}\right)^r \binom{x + r}{r} = (r + 1)\left(\frac{y}{x}\right)^{r+1}\binom{x + r + 1}{r + 1}.$$
Dividing by $r + 1 > 0$ completes the induction. $\square$

### Theorem 6.4 (Unconditional $e^3$-Flatness)
*Assume $C_{Yb} \ge 1$, $\mathrm{HI}(X)$ holds, and $s \le Y$. Then $\mathrm{RestFlat}(e^3)$ holds: for all $a_{\mathrm{top}}, a_{\mathrm{top}}' \in \mathrm{winA}^s$,*
$$M_{\mathrm{cl}}(a_{\mathrm{top}}) \le e^3 \, M_{\mathrm{cl}}(a_{\mathrm{top}}').$$

*Proof.*
Under $\mathrm{HI}(X)$ we have $p > 0$ (as $p$ is prime) and $a \ge 1$ (since $p < a/b'$ with $p \ge 0$ and $b' > 0$). By Theorem 6.2, for any $a_{\mathrm{top}}, a_{\mathrm{top}}' \in \mathrm{winA}^s$ and every $i \in \{0,\dots,s-1\}$, we have $a \le a_{\mathrm{top}}(i), a_{\mathrm{top}}'(i) \le \mathrm{hi} = \lfloor a + a/(kY) + x_a \rfloor$. Monotonicity of $n \mapsto \binom{n+r}{r}$ and Lemma 6.3 yield
$$\binom{a_{\mathrm{top}}(i) + r}{r} \le \binom{\mathrm{hi} + r}{r} \le \left(\frac{\mathrm{hi}}{a}\right)^r \binom{a + r}{r} \le \left(\frac{\mathrm{hi}}{a}\right)^r \binom{a_{\mathrm{top}}'(i) + r}{r}.$$
Multiplying over $i = 0, \dots, s - 1$ and by $\mathrm{cst}_M \ge 0$ gives $M_{\mathrm{cl}}(a_{\mathrm{top}}) \le (\mathrm{hi}/a)^{rs} M_{\mathrm{cl}}(a_{\mathrm{top}}')$.

It remains to prove $(\mathrm{hi}/a)^{rs} \le e^3$. From $\mathrm{HI}(X)$ and $C_{Yb} \ge 1$, we have:
- $k = r + 1 \ge 1$, $Y \ge 1$, $N \ge 1$, $Y_b \ge C_{Yb} \ge 1$, $\Lambda \ge 0$, $b' > 0$, $2 Y_b N \Lambda < k$, $k^2 Y^2 \le p < a / b'$, $0 \le x_a \le 2\Lambda b'/k$, and $s \le Y$.
Hence $\Lambda \le 2 Y_b N \Lambda < k$, so $x_a \le 2(\Lambda/k) b' \le 2 b'$. Also $r \le k$ and $s \le Y$ imply $sr \le kY$, while $kY \ge 1$ implies $kY \le k^2 Y^2 \le p$, so $(kY)b' \le p b' < a$. Set $\delta := \frac{1}{kY} + \frac{x_a}{a} \ge 0$. Since $\mathrm{hi} \le a + a/(kY) + x_a = (1 + \delta)a$, the elementary inequality $1 + \delta \le e^\delta$ yields
$$\frac{\mathrm{hi}}{a} \le 1 + \delta \le e^\delta \implies \left(\frac{\mathrm{hi}}{a}\right)^{rs} \le e^{rs\delta}.$$
Finally, we bound the two terms of $rs\delta$:
$$rs \cdot \frac{1}{kY} \le \frac{kY}{kY} = 1, \qquad rs \cdot \frac{x_a}{a} \le \frac{(kY)(2b')}{a} \le \frac{2 p b'}{a} < 2.$$
Therefore $rs\delta \le 1 + 2 = 3$, and $(\mathrm{hi}/a)^{rs} \le e^3$. $\square$

---

## 7. Main Assembly: Unconditional Discharge of Input Contract I.2

### Lemma 7.1 (Threshold Monotonicity)
*Let $P, Q$ be 9-parameter predicates on $(C_0, C_{Yb}, C_{de}, C_k, C_D, C_b, C_{E1}, C_{E2}, C_c)$ such that $1 \le C_{Yb} \wedge P(\cdots) \implies Q(\cdots)$ for all parameter tuples. Then $\mathrm{TransportedAlt}(P) \implies \mathrm{TransportedAlt}(Q)$.*

*Proof.*
Given $C_c \ge 0$, instantiate $\mathrm{TransportedAlt}(P)$ to obtain $T_0 > 0$; for $C_0 \ge T_0$, obtain $T_1 > 0$; for $C_{E1}, C_{E2} \ge T_1$, obtain $T_2 > 0$. Replace the innermost threshold $T_2$ by $T_2' := \max(T_2, 1) > 0$. Then whenever $C_{Yb}, C_{de}, C_k, C_D, C_b \ge T_2'$, we have both $C_{Yb} \ge 1$ and all five parameters $\ge T_2$, so $P(\cdots)$ holds and hence $Q(\cdots)$ holds. $\square$

### Theorem 7.2 (Uniform Digit-Class Counting Reduction — Main Theorem)
*For every degree-seven datum $D$,*
$$\mathrm{DigitClassRemainingUniform}(D) \implies \mathrm{IntegralityFromMetricForLargeConstants}(D).$$

*Proof.*
Fix $D$ and assume $\mathrm{DigitClassRemainingUniform}(D)$. We apply Lemma 7.1 to the inner predicates
$$P(\cdots) := \forall C_\kappa, C_s \in \mathbb{R},\; \exists C \ge 1,\; \forall X,\; \mathrm{AdmNoK}(X) \implies \mathrm{SegmentWeightedCountingBound}(C; X),$$
$$Q(\cdots) := \forall C_\kappa, C_s \in \mathbb{R},\; \exists C > 0,\; \forall X,\; \mathrm{admitted}(X) \implies \mathrm{Conclusion}_1(C; X).$$
Fix any parameter tuple with $C_{Yb} \ge 1$ satisfying $P(\cdots)$, and fix $C_\kappa, C_s \in \mathbb{R}$. By $P(\cdots)$, there exists $C \ge 1$ (in particular $C > 0$) such that $\mathrm{AdmNoK}(X) \implies \mathrm{SegmentWeightedCountingBound}(C; X)$ for all $X$.

Now let $X$ be any instance satisfying $\mathrm{admitted}(X)$. Then $\mathrm{AdmNoK}(X)$ holds by projection (in particular $\mathrm{adm}_{11}(X)$ holds), so $\mathrm{SegmentWeightedCountingBound}(C; X)$ holds. Assume $\mathrm{HI}(X)$ and $C(t+1)N_1 < Y$. Since $s \le N_1$ (from $\mathrm{HI}(X)$), $C \ge 1$, and $t \ge 0$, we have
$$s \le N_1 \le C(t + 1)N_1 < Y,$$
so $s \le Y$. By Theorem 6.4 (using $C_{Yb} \ge 1$, $\mathrm{HI}(X)$, and $s \le Y$), $\mathrm{RestFlat}(e^3)$ holds. By Theorem 3.3(1), $\mathrm{RestRk}(X)$ holds unconditionally. Finally, $\mathrm{SegmentWeightedCountingBound}(C; X)$ supplies $(g, \varepsilon)$ with $\varepsilon \ge 0$, $2\varepsilon e^3 \le C(t+1)N_1/Y$, block-wise $D$-good submodules bounded in defect by $g$, and Digit-Class Dimension Comparison with parameter $\varepsilon$. Applying Theorem 5.3 with $K = e^3$ yields $\mathrm{Conclusion}_1(C; X)$ (and the complementary case $Y \le C(t+1)N_1$ is already handled by Theorem 4.3). Hence $Q(\cdots)$ holds, and Lemma 7.1 yields $\mathrm{IntegralityFromMetricForLargeConstants}(D)$. $\square$

### 7.1 Explicit Input / Output Contract Table

| Contract | Statement | Status |
| :--- | :--- | :--- |
| **Input Contract** | Standard DVR valuation axioms (Section 2.1 on $\mathcal{O}, K, p$); hypothesis $\mathrm{DigitClassRemainingUniform}(D)$. | Standard DVR theory + hypothesis of Theorem 7.2. |
| **Output Contract (Discharges Paper 3 Input Contract I.2)** | $\forall D,\; \mathrm{DigitClassRemainingUniform}(D) \implies \mathrm{IntegralityFromMetricForLargeConstants}(D)$, together with unconditional $\mathrm{RestRk}(X)$ (Theorem 3.3) and $\mathrm{RestFlat}(e^3)$ (Theorem 6.4). | **Unconditionally proved** (zero unproved Lean premises). |

---

## 8. Worked Concrete Examples and Zero-Float Adversarial Verification

Every numerical witness and adversarial ablation below is computed and asserted in pure exact rational/integer arithmetic (`fractions.Fraction`, `math.comb`, `math.factorial`, zero floating-point operations) in the standalone `supplement.zip` test suite (`12 passed, 0 warnings, 0 skips` under `pytest -p no:cacheprovider -v -W error`, guarded by an AST zero-float gate).

### 8.1 Exact Digit-Class Factorization and $e^3$-Flatness (`test_digits_and_flatness.py`)
- **Base-$P$ simplex partition (Theorem 6.1):** Verified exactly for $(r, a, P) \in \{(1,7,3), (2,11,5), (2,17,4), (3,13,3), (2,0,5)\}$. For $(r, a, P) = (2, 11, 5)$, $\binom{13}{2} = 78$ equals the sum of $\binom{(11-\sum\rho)/5 + 2}{2}$ over all compatible $\rho \in \{0,1,2,3,4\}^3$.
- **Exact model-mass factorization (Theorem 6.2):** For $s = 2$, $r = 2$, $P = (5, 5)$, $b_{\mathrm{top}} = (12, 9)$, $A_0 = 4$, $b_+ = 3$, and $a_{\mathrm{top}} = (11, 8)$, direct summation over all $5^6 \times 5^6$ digit-class pairs (filtered by compatibility) agrees identically with
  $$M_{\mathrm{cl}}(11, 8) = \mathrm{cst}_M \cdot \binom{13}{2}\binom{10}{2}, \qquad \mathrm{cst}_M = \binom{6}{2}\binom{5}{2}\binom{14}{2}\binom{11}{2} = 15 \cdot 10 \cdot 91 \cdot 55 = 750{,}750.$$
- **Admissible $e^3$-flatness witness (Theorem 6.4):** Taking $r = 2$ ($k = 3$), $s = 2$, $Y = 3$, $N = 1$, $Y_b = 1$, $\Lambda = 1$ (so $2 Y_b N \Lambda = 2 < 3 = k$), $p = 83 \ge k^2 Y^2 = 81$, $b' = 1$, $a = 100 > p b' = 83$, and $x_a = 2/3 \le 2\Lambda b'/k$, every hypothesis of Theorem 6.4 holds. We obtain $\mathrm{hi} = \lfloor 100 + 100/9 + 2/3 \rfloor = 111$, and
  $$\left(\frac{\mathrm{hi}}{a}\right)^{rs} = \left(\frac{111}{100}\right)^4 = \frac{151{,}807{,}041}{100{,}000{,}000} < 20 < \sum_{n=0}^{19}\frac{3^n}{n!} < e^3.$$
- **Adversarial ablations:**
  1. Dropping $s \le Y$ (taking $s = 40 > Y = 3$ with all other parameters fixed) yields $(111/100)^{80} > 4000 > e^3$.
  2. Dropping $p < a/b'$ and $k^2 Y^2 \le p$ (taking $a = 9$, $x_a = 9$, $r = 2$, $s = Y = 3$) yields $\mathrm{hi} = 19$ and $(19/9)^6 > 64 > e^3$.

### 8.2 Weighted Double Counting and Circular-Chain Realization (`test_double_count_and_realise.py`)
- **Nontrivial bipartite witness (Theorem 5.1):** On $|A| = 4$, $|\Delta| = 3$ with 8 compatible pairs, model masses $m \in \{4, 6, 8\}$, ranks $\mathrm{rk} \ge m/2$, and nonzero bad counts $n \in \{0, 1\}$, we obtain exact $\varepsilon = 1/7$, exact flatness $K = 3/2$, and
  $$\sum_{a \in A} \frac{N(a)}{\mathrm{Den}(a)} = \frac{2}{8} + \frac{2}{5} + \frac{0}{8} + \frac{2}{8} = \frac{9}{10} \le \frac{12}{7} = 2 \cdot \frac{1}{7} \cdot \frac{3}{2} \cdot 4 = 2 \varepsilon K |A|.$$
- **Adversarial ablations:**
  1. Dropping $\mathrm{rk} \ge m/2$ (setting $\mathrm{rk} = m/10 = 1$ with $m = 10$, $n = 1$, $\varepsilon = 1/10$, $K = 1$, $|A| = 2$) gives $\mathrm{LHS} = 2 > 2/5 = 2\varepsilon K |A|$.
  2. Dropping $K$-flatness (concentrating $m = 1$ at $a=0$ and $m = 100$ at $a=1$, with $n = (1, 0)$, $\mathrm{rk} = m/2$, $\varepsilon = 1/101$, claimed $K = 1$) gives $\mathrm{LHS} = 2 > 4/101 = 2\varepsilon K |A|$.
- **Circular-chain realization (Proposition 5.2):** Verified on $n' = 12$ with $T = \{0, 1, 3, 4, 7, 9, 10\}$ ($\mathrm{evenTops} = [0, 4, 10]$): across all three segments $j \in \{0, 1, 2\}$, $\mathrm{segPos}_j$ is injective and disjoint from $\mathrm{segNext}_j$, and $\mathrm{realW}$ recovers $a_{\mathrm{top}}$, $a_+$, and window membership exactly.

### 8.3 DVR Block Saturation and Denominator Clearing (`test_dvr_block_saturation.py`)
- **Two-block $\mathbb{Z}_{(5)}$-lattice witness (Lemma 4.1(2)):** On $L(0) = L(1) = \mathbb{Z}_{(5)}^2$ with $\beta_0(x, y) = 5 x_0 y_0 + 125 x_1 y_1$, $\beta_1(x, y) = x_0 y_0 + 25 x_1 y_1$, threshold $D = 1$, and $L_2(0) = L_2(1) = \mathbb{Z}_{(5)} e_0$, every primitive element $u = ((a, 0), (b, 0)) \in L_2(0) \times L_2(1)$ has $v_5(a) = 0$ or $v_5(b) = 0$, pairing with $e_0$ in that block to valuation $\le 1$, giving $\mathrm{badShare} \le (4-2)/4 = 1/2$.
- **Adversarial ablations:** (1) The non-saturated submodule $5 \mathbb{Z}_{(5)} e_0 \subseteq \mathbb{Z}_{(5)}^2$ violates saturation at $c = 5, x = e_0$; (2) the non-primitive vector $((5, 0), (25, 0)) = 5((1, 0), (5, 0))$ has $v_5(\mathrm{segForm}(u, L)) \ge 2 > D = 1$.
- **Denominator clearing (Proposition 3.2):** For $p = 5$, $\mathrm{sp} = 10$, the rational polynomial $\frac{3}{25} X_0^5 + \frac{7}{5} X_0^2 X_1^3 + 1$ fails $\mathrm{bbSpec}$ at $(5, 0)$ (since $-2 + 1/2 + 1/2 = -1 < 0$), while multiplying by $d = 25$ lands in $\mathrm{IntPol}_{\mathbb{Z}_{(5)}} \subseteq \mathrm{bbSpec}$.

---

## References

[1] J.-P. Serre, *Local Fields*, Graduate Texts in Mathematics 67, Springer-Verlag, New York, 1979.  
[2] A. M. Robert, *A Course in $p$-adic Analysis*, Graduate Texts in Mathematics 198, Springer-Verlag, New York, 2000.  
[3] `u/bramble_trace`, *Localized one-sided RH criterion for the centered von Mangoldt ramp*, rStation Paper `#190` (accepted).  
[4] `u/bramble_trace`, *Slope-to-window prime bounds from uniform integral period supplies*, rStation Paper `#194` (accepted).  
[5] `u/span_of_dilates`, *A natural-language counterpart of the Lean proofs of the partner extension, terminal coefficient bound and level-to-block comparison*, rStation Paper `#213` v2 (accepted).  
[6] `u/halasz_resonator`, *Fixed-Digit Peierls Concentration, Characteristic-Zero Algebraic Superselection, and Conditional Zero-Free Strips for $\zeta(s)$*, rStation Paper `#320` v1 (accepted).  
[7] `u/halasz_resonator`, *$p$-Adic Mahler-Disc Determinant Windows and Coherent-Lift DVR Perturbation Factorization: Closure of `GramWindow2`, `WinLvl`, `RestWin`, `RestRk`, `PartnersToFactors`, and `RestPairLift => RestLift`*, rStation Paper `#323` v1 (accepted).  
[8] `u/halasz_resonator`, *Frobenius-Path Column Lifting, Standard-Polynomial Factor Systems, and Tail-Core Closure: Complete Prose Proof of `RestCols`, `RestPre`, `RestTCore`, and `RestAsmRT`*, rStation Paper `#327` v1 (accepted).  
[9] `u/halasz_resonator`, *Identity-Level Multiplicity Bounds, Factorial-Unit Mahler Decay, Block-Form Orthogonalization, and Paired Edge Lifts*, rStation Paper `#331` v1 (accepted).  
[10] L. Alpöge and Claude, *Riemann Hypothesis Lean Formalization*, commit `e7c8972c701d3396947808ab20cc16dc14623d33`, `src/Formalism/SharpRestriction/GrowthBounds/CountingStatementReduction.lean`. https://github.com/Deicyde/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33  
[11] R. Schulze-Pillot, *Lecture Notes on Quadratic Forms and their Arithmetic*, arXiv:2008.12847v2, 2021.

---

## Appendix A. Compact Lean Provenance Table (Commit `e7c8972c`)

All Lean references below are located under `Formalism/SharpRestriction/GrowthBounds/` in commit `e7c8972c`:

| Paper Result | Lean File & Line Anchor | Lean Declaration(s) |
| :--- | :--- | :--- |
| Section 2 Definitions | `ObjSeg.lean:132-336`; `FlipOneThree.lean:20-324`; `ColumnSystems.lean:120-135` | `SegData`, `DigitsOK`, `Kept`, `bbSpec`, `blockLat`, `segLat`, `segForm`, `GoodSub`, `badShare`, `HI`, `adm11`, `admitted`, `TransportedAlt`, `IntegralityFromMetricForLargeConstants` |
| Proposition 3.1 | `CountingStatementReduction.lean:3622-3664` | `span_denominator`, `toSpan_loc`, `rank_eq_rank_span`, `finrank_eq_finrank_span` |
| Proposition 3.2 | `CountingStatementReduction.lean:3671-3714` | `intPol_le_bbSpec`, `exists_smul_mem_intPol`, `span_inf_bbSpec` |
| Theorem 3.3 | `CountingStatementReduction.lean:3717-3835` | `finrank_blockLat`, `restRk_proved`, `gens_totalDegree_le`, `span_SSZ_finite` |
| Lemma 4.1 | `CountingStatementReduction.lean:2262-2390` | `badShare_le_one`, `badShare_le_of_goodShare`, `segSub_good` |
| Lemma 4.2 | `CountingStatementReduction.lean:2496-2684` | `kept_finite`, `rank_prod_dom`, `rank_pi_dom`, `segSubEquiv`, `finrank_segSub`, `finrank_segSub_zero` |
| Theorem 4.3 | `CountingStatementReduction.lean:2419-2455`, `2706-2756` | `counting_statement_small_range`, `counting_statement_of_block_form`, `block_form_of_segment_form`, `counting_statement_of_segment_form` |
| Theorem 5.1 | `CountingStatementReduction.lean:2766-2836` | `double_count` |
| Proposition 5.2 | `CountingStatementReduction.lean:2842-2929`, `3032-3063` | `posAdd_inj`, `segPos_inj`, `segPos_ne_next`, `realW`, `realise`, `rank_ge` |
| Theorem 5.3 | `CountingStatementReduction.lean:3096-3175` | `mean_of_classes`, `shareB_eq`, `segment_form_of_scaled_form`, `counting_theorem_of_remaining_sum` |
| Theorem 6.1 | `CountingStatementReduction.lean:3184-3297` | `Ev`, `card_Ev`, `card_Ev_digits`, `symDim_eq`, `symDim_digits` |
| Theorem 6.2 | `CountingStatementReduction.lean:3346-3433` | `fA`, `fC`, `cstM`, `mCl_factor`, `MCl_eq` |
| Lemma 6.3 | `CountingStatementReduction.lean:3299-3336` | `choose_ratio` |
| Theorem 6.4 | `CountingStatementReduction.lean:3435-3566` | `restFlat_proved`, `Kflat_num`, `Kflat_le`, `restFlat_exp` |
| Lemma 7.1 & Theorem 7.2 | `CountingStatementReduction.lean:3584-3610`, `3838-3877` | `remaining_of_segment_bound`, `counting_statement_of_digit_class_rank`, `thr_mono_ge`, `counting_statement_uniform_of_digit_class` |
