# Arbitrary Constant-Degree Sum-of-Squares Barriers for the Unrestricted No-Three-in-Line Problem

## 1. Introduction

The no-three-in-line problem asks for the maximum size $f(N)$ of a subset $S \subseteq G_N := \{0, 1, \dots, N-1\}^2$ containing no three collinear points in $\mathbb{R}^2$. By the pigeonhole principle applied to horizontal rows, $f(N) \le 2N$ for all $N \ge 2$. Half a century ago, Hall, Jackson, Sudbery, and Wild [1] established the best known asymptotic lower bound $f(N) \ge (\frac{3}{2} - o(1))N$, which remains unimproved today. On the upper-bound side, Guy and Kelly [2] conjectured on probabilistic grounds that $f(N) \le (\frac{\pi}{\sqrt{3}} + o(1))N \approx 1.8138\,N$, while Voutier [3] has recently revisited and refined the underlying counting heuristic; nevertheless, no rigorous upper bound strictly below $2N$ is known for unrestricted $G_N$.

A natural strategy for proving an upper bound strictly below $2N$ is to certify one via convex or semialgebraic proof systems—the Sherali–Adams (SA) linear programming hierarchy [4], the Lovász–Schrijver ($\mathrm{LS}_+$) semidefinite hierarchy [5], and the Putinar–Lasserre / Schmüdgen Sum-of-Squares ($\mathrm{SoS}_{2d}$) semidefinite hierarchy [6, 7, 8, 9]—operating over the exact Boolean and cubic Euclidean collinearity formulation of $G_N$. A sequence of recent investigations on `r/no_three_in_line` has progressively mapped the limits of low-level relaxations:
- **Linear and sparse-inequality relaxations:** Paper 8 [10] introduced lifted line relaxations, and Paper 124 [11] analyzed sparse valid inequalities for the ordinary no-three-in-line polytope, establishing the off-line reciprocal-height divisor estimate that plays a key geometric role below.
- **Degree-2 SDP and arbitrary-round $\mathrm{LS}_+$:** Paper 126 [12] proved that degree-2 semidefinite relaxations (Lovász $\vartheta$ and bounded-height discrete Radon tomography) cannot improve upon $(2 - o(1))N$, and Paper 129 [13] extended the $(2 - o(1))N$ barrier to every fixed round $r$ of the $\mathrm{LS}_+$ hierarchy.
- **Degree-4 Sum-of-Squares:** Paper 130 [14] proved that the degree-4 Putinar / Lasserre relaxation strengthened by the exact cubic Euclidean collinearity ideal satisfies $\mathrm{SoS}_4(K_N) \ge (2 - \delta)N$ for every $\delta > 0$ and all sufficiently large $N$.

However, Paper 130's construction relied on an explicit degree-4 pairwise-correlation witness (`EXP4`) with strictly positive global cardinality variance and left two fundamental questions open ([14, Section 7, Open Questions 1 and 2]):
1. **Cardinality-constrained refutations:** Whether adjoining the cardinality inequality $\sum_{v \in G_N} x_v - (2 - \delta)N \ge 0$ (and its localizers) separates $\mathrm{SoS}$ below $2N$ even at degree $4$.
2. **Higher fixed degrees ($\mathrm{SoS}_6, \mathrm{SoS}_8, \dots, \mathrm{SoS}_{2d}$):** Whether $\mathrm{SoS}_{2d}(K_N) = (2 - o(1))N$ persists for every fixed constant degree $2d$, or whether higher constant degrees can detect the global multi-octave collinearity phenomenon behind the Guy–Kelly heuristic.

In this paper, we resolve both open questions simultaneously across **all** fixed constant degrees $2d$, and in fact establish feasibility for the much stronger **degree-$2d$ Schmüdgen hierarchy** containing all multi-line products, Boolean box products, and mixed Schmüdgen–cardinality localizers.

### 1.1 Main Result

Recall that for $G_N = \{0, 1, \dots, N-1\}^2$, $\mathcal{L}_{\mathrm{Euc}}(G_N)$ is the set of all Euclidean lines $\ell \subset \mathbb{R}^2$ with $|\ell \cap G_N| \ge 3$, $R_\ell(x) := \sum_{v \in \ell \cap G_N} x_v$ is the occupancy polynomial of $\ell$, $Z(x) := \sum_{v \in G_N} x_v$ is total cardinality, and
$$
\mathcal{I}_{\mathrm{col}}(G_N) \;:=\; \bigl\langle x_v^2 - x_v \ (v \in G_N),\;\; x_u x_v x_w \ (\{u, v, w\} \subset G_N \text{ distinct Euclidean collinear}) \bigr\rangle
$$
is the exact Boolean and cubic Euclidean collinearity ideal.

**Theorem 1 (Arbitrary Constant-Degree Sum-of-Squares and Schmüdgen Barriers on Unrestricted $G_N$).**
*For every fixed integer $d \ge 1$ and every real $\delta \in (0, 1)$, there exists an integer $N_0(d, \delta) \ge 3$ such that for every integer $N \ge N_0(d, \delta)$, there exists a linear pseudo-expectation functional $\widetilde{\mathbb{E}} : \mathbb{R}[x_v : v \in G_N]_{\le 2d} \to \mathbb{R}$ satisfying all four conditions of Definition 2.1:*
1. *(Normalization and exact ideals)* $\widetilde{\mathbb{E}}[1] = 1$, and $\widetilde{\mathbb{E}}[P] = 0$ for every polynomial $P \in \mathcal{I}_{\mathrm{col}}(G_N)$ of degree at most $2d$.
2. *(Positive semidefinite degree-$2d$ moment matrix)* $\widetilde{\mathbb{E}}[f^2] \ge 0$ for every $f \in \mathbb{R}[x_v : v \in G_N]_{\le d}$.
3. *(All degree-$2d$ line and box Schmüdgen products)* For all integers $s, t \ge 0$, all lines $\ell_1, \dots, \ell_s \in \mathcal{L}_{\mathrm{Euc}}(G_N)$, all Boolean box factors $b_1, \dots, b_t \in \{x_v, 1 - x_v : v \in G_N\}$, and all polynomials $f$ with $s + t + 2\deg f \le 2d$,
   $$
   \widetilde{\mathbb{E}}\!\left[\prod_{i=1}^s (2 - R_{\ell_i}) \prod_{j=1}^t b_j \cdot f^2\right] \;\ge\; 0.
   $$
4. *(All degree-$2d$ mixed Schmüdgen–cardinality localizers)* For all $s, t \ge 0$, lines $\ell_1, \dots, \ell_s \in \mathcal{L}_{\mathrm{Euc}}(G_N)$, box factors $b_1, \dots, b_t \in \{x_v, 1 - x_v\}$, and polynomials $f$ with $s + t + 1 + 2\deg f \le 2d$,
   $$
   \widetilde{\mathbb{E}}\!\left[\bigl(Z - (2 - \delta) N\bigr) \prod_{i=1}^s (2 - R_{\ell_i}) \prod_{j=1}^t b_j \cdot f^2\right] \;\ge\; 0.
   $$

*In particular, for every fixed degree $2d$, neither the Putinar–Lasserre hierarchy nor the full Schmüdgen hierarchy strengthened by the exact cubic Euclidean collinearity ideal and the explicit cardinality constraint $Z \ge (2 - \delta)N$ can certify any upper bound below $(2 - o(1))N$ on the unrestricted grid $G_N$.*

**Explicit Scope Statement.** Theorem 1 is a **proof-complexity and convex-relaxation barrier**, not a constructive lower bound on $f(N)$. Our witness $\widetilde{\mathbb{E}}$ is a degree-$2d$ pseudo-expectation obtained by zeroing remaining high-height Euclidean collinear triples from a randomly thinned bounded-height torus-cap ensemble; it is not supported on genuine Euclidean no-three-in-line subsets of $G_N$. Accordingly, Theorem 1 neither improves the Hall–Jackson–Sudbery–Wild $(\frac{3}{2} - o(1))N$ integer lower bound nor refutes the Guy–Kelly heuristic $\frac{\pi}{\sqrt{3}}N$ for genuine integer caps. Rather, it proves that **no fixed-degree Sum-of-Squares proof** can establish any $(2 - \varepsilon)N$ upper bound on $f(N)$—including the Guy–Kelly bound—and isolates the exact geometric mechanism (accumulation across $\Omega(\ln N)$ dyadic height octaves) to which every fixed-degree relaxation is blind.

### 1.2 Proof Architecture and Key Technical Innovations

On a prime grid $G_n \cong (\mathbb{Z}/n\mathbb{Z})^2$, fix a finite slope-height cutoff $H \ge 1$ and let $X \subseteq G_n$ be the **continuous-time random-greedy $E_H$-torus-cap** [17, 18] evolved up to physical horizon $T = T(A, k_H)$ corresponding to intrinsic time $A = A(\delta_0)$ (so $\mathbb{E}[|X|]/n \to c(A) = 2 - (2 + A)e^{-A} \ge 2 - \delta_0/8$). Let $Y = \mathrm{Thin}_q(X)$ be obtained by independent site retention with $q = 1 - \eta$ ($\eta = \delta_0 / 16$), condition $Y$ on the exponentially likely cardinality event $\mathcal{E}_{\mathrm{card}} = \{|Y| \ge (2 - \frac{3\delta_0}{4})n\}$, and define $\widetilde{\mathbb{E}}_+$ up to auxiliary degree $8d$ by setting $\widetilde{\mathbb{E}}_+[x_S] := \mathbb{E}_+[Y_S]$ when $S$ contains no collinear triple and $0$ otherwise.

Proving that $\widetilde{\mathbb{E}}_+$ survives zeroing across *arbitrary* constant degree $2d$—despite unbounded polynomial cancellation in $f(Y)$ and strong global correlations inside the random-greedy process $X$—requires five tightly interlocked pillars:

1. **Exact Schmüdgen Reduction and Prime-Subgrid Transfer (Section 2):** Modulo the Boolean and cubic collinearity ideals, the exact quartic identity $2 - R_\ell \equiv 2\bigl(\binom{R_\ell - 1}{2}\bigr)^2 + \bigl(R_\ell(2 - R_\ell)\bigr)^2$ (Lemma 2) writes every line slack as a sum of two squares of degree $2$, while box factors satisfy $b_j \equiv b_j^2$ at degree $1$. Consequently, *all* degree-$2d$ Schmüdgen products reduce to the single degree-$8d$ moment matrix (square-root degree $D = 4d$), and *all* mixed Schmüdgen–cardinality localizers reduce to a single cardinality localizer at square-root degree $D' = 4d - 2$ (Corollary 3). Embedding $G_p \subseteq G_N$ via the Prime Number Theorem (using a prime $p \ge \frac{2-\delta}{2-\delta/2}N$, without needing sharp prime gaps [19]) transfers feasibility from primes $p$ to all integers $N \ge N_0(d, \delta)$ while strictly preserving the degree budget (Lemma 4).
2. **Thinning-Derivative Coercivity and Möbius–Walsh Ceiling (Section 3):** Independent $q$-thinning turns the ordinary variance $\mathbb{E}[f(Y)^2]$ into a universal quadratic control over all $k$-th Boolean derivatives, $\sum_{|S|=k} \mathbb{E}[Y_S (\partial_S f(Y))^2] \le \binom{D}{k}\eta^{-k}\mathbb{E}[f(Y)^2]$ (Lemma 5), holding identically for *every* random set $X$. Because naive monomial coercivity fails even at degree $1$ for centered cardinality polynomials, we invert the exact upper-triangular $q$-Walsh–Möbius system to obtain the universal $\ell_1$-coefficient ceiling $(\sum |c_S|)^2 \le C_{\mathrm{coeff}} n^{3D} \mathbb{E}[f(Y)^2]$ (Lemma 6), which crushes all rare bad events and conditioning transfers.
3. **Derivative–Möbius + $J$-Isolation and Universal Geometric Schur Bounds (Section 4):** After excluding modularly aliased high-height Euclidean lines (already satisfied by every $E_H$-torus-cap, Lemma 1), exact inclusion–exclusion, Boolean-lattice Möbius inversion, and multilinear Taylor $J$-isolation expand the zeroing defect $B_f(Y)$ into a pointwise nonnegative majorant $\mathfrak{M}_f^{(\varepsilon)}(Y)$ in which the inserted root set $R = B'' \setminus A''$ is completely isolated out of $\partial_{A''} f$ before AM–GM (Lemma 7). Using antisymmetric height weights $h(\ell)^{\pm \varepsilon}$ and Paper 124's off-line reciprocal-height divisor estimate [11, Eq. (2)], we prove the Universal Geometric Schur Lemma (Lemma 8): unpinned weighted sums decay as $O_{D,\varepsilon}(H^{-\varepsilon} + n^{-1/2})$ uniformly over $A$, unweighted sums over arbitrary (even non-admissible) anchor sets grow at most polylogarithmically as $O_D((1 + \ln n)^r)$, and torus-line-pinned sums decay as $O_{D, H}(n^{-1 + o(1)})$ unweighted and $O_{D, H}(n^{-3/4 + o(1)})$ weighted.
4. **Exact Continuous-Time Process-Likelihood Ratio and Continuous Backward-Sweep Adaptive Coupling (Section 5):** Rather than attempting a fragile multi-run deletion-stability comparison between two coupled greedy trajectories, we exploit the exact continuous-time accepted-history density $p(S, t_S)$ and its Papangelou-type insertion ratio [15] (Lemma 9), which transforms $\mathbb{E}[\mathbf{1}_{A \cup R \subseteq X} F_{A; R}(X)]$ **identically** into $\mathbb{E}[\mathbf{1}_{A \subseteq X}\mathbf{1}_{R \cap X = \varnothing} n^{-|R|}\widetilde{\rho}_R(X, t_X) F_A(X)]$. On the concentrated perpendicular line-profile event $\mathcal{E}_\Psi$, $\widetilde{\rho}_R$ localizes deterministically to $e^{2|R|}\widehat{\rho}_R$, which depends solely on the $\le |R|k_H$ torus lines meeting $R$ (Lemma 10). To evaluate $\mathbb{E}[\mathbf{1}_{R \cap X = \varnothing} \widehat{\rho}_R]$ rigorously without adaptive conditioning bias, we sweep physical time strictly **backward** from $s = T$ down to $s = 0$ on pre-indexed Ulam–Harris labels $\mathbb{U}$, unconditionally coupling the finite-grid process $\Pi$ to independent recursive Poisson hypertrees with collision probability $O_{m_0, |R_{\mathrm{forb}}|, H, T}(n^{-1})$ (Lemma 11). Under the ideal product law, the direction count $k_H$ cancels identically against the physical-to-intrinsic time Jacobian, yielding the **$H$-independent** universal bound $W_{F_R}(A) \le C_{\mathrm{root}}(D, A)$ (Corollary 11.1). Because $A(\delta_0)$ is fixed *before* $H$ is chosen large, $C_{\mathrm{root}}(D, A)$ beats the $H^{-\varepsilon}$ Schur decay cleanly—even though $W_{F_R}(A)$ genuinely diverges as $A \to \infty$ for dense root graphs like $K_4$ (Remark 5.3).
5. **Downward-Closed McDiarmid Concentration and Overlapping Multi-Line Cardinality Localizers (Sections 6–7):** Tripled-intensity Yule causal cones ($\lambda \in \{1, 2, 3\}$) combined with a self-contained downward-closed McDiarmid extension [16] across all configuration sizes $0 \le j \le m_{\max}$ (Lemma 12) concentrate $|X|$, every perpendicular profile $\Psi_L^\perp(t)$, and every localized multiplier $\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A)$ simultaneously to failure probability $\le n^{-15D}$ (Proposition 13), yielding full-Gram PSD at degree $D = 4d$ (Theorem 14). For the mixed cardinality localizer at degree $D' = 4d - 2$, a single Euclidean line through the summed vertex $w$ can simultaneously witness both an old collinear triple and a new $w$-triple; we resolve this via two independently indexed inclusion–exclusions explicitly permitting overlap ($\mathcal{O} \cap \mathcal{J} \ne \varnothing$), restriction to $f^{(w)} = f|_{Y_w = 0}$, an Anchor-Promotion Preservation Lemma (Lemma 15) handling non-admissible promoted anchors and empty free sets, and an exhaustive three-regime analysis (Regimes I–III) closing Theorem 1 with explicit conditioning slack $\frac{\delta_0}{10} p \, \mathbb{E}[f^2]$.

Finally, Section 8 presents two independent, single-thread CPU verification suites—an exact rational/integer algebraic and exact-clock Monte Carlo suite (`gibbs_ratio_verify_suite.py`) and an adversarial spectral pilot (`adversarial_spectral_pilot.py`)—both independently audited by standalone standard-library verifiers (`python3 -I -S`) with zero violations and complete negative-control detection, and Section 9 discusses the structural meaning of the fixed-degree SoS barrier and open problems for super-constant degrees and multi-octave global enumeration.

---

## 2. Preliminaries, Ideal Normalization, and Bounded-Degree Schmüdgen Reduction

Let $N \ge 3$ be an integer and write $G_N := \{0, 1, \dots, N-1\}^2$. Let $\mathcal{L}_{\mathrm{Euc}}(G_N)$ denote the set of all Euclidean lines $\ell \subset \mathbb{R}^2$ with $|\ell \cap G_N| \ge 3$, and for each $\ell \in \mathcal{L}_{\mathrm{Euc}}(G_N)$ define the linear occupancy polynomial $R_\ell(x) := \sum_{v \in \ell \cap G_N} x_v$ and total cardinality polynomial $Z(x) := \sum_{v \in G_N} x_v$. Let
$$
\mathcal{I}_{\mathrm{col}}(G_N) \;:=\; \bigl\langle x_v^2 - x_v \ (v \in G_N),\;\; x_u x_v x_w \ (\{u, v, w\} \subset G_N \text{ distinct Euclidean collinear}) \bigr\rangle \subset \mathbb{R}[x_v : v \in G_N]
$$
be the exact Boolean and cubic Euclidean collinearity ideal.

**Definition 2.1 (Degree-$2d$ Sum-of-Squares / Schmüdgen / Mixed-Cardinality Feasibility System).**
Fix an integer $d \ge 1$ and $\delta \in (0, 1)$. A linear functional $\widetilde{\mathbb{E}} : \mathbb{R}[x_v : v \in G_N]_{\le 2d} \to \mathbb{R}$ is a *feasible degree-$2d$ pseudodistribution at cardinality $(2 - \delta)N$* if:
1. *(Normalization and exact ideals)* $\widetilde{\mathbb{E}}[1] = 1$, and $\widetilde{\mathbb{E}}[P] = 0$ for every polynomial $P \in \mathcal{I}_{\mathrm{col}}(G_N)$ of degree at most $2d$ (more precisely, $\widetilde{\mathbb{E}}[x_v^2 Q] = \widetilde{\mathbb{E}}[x_v Q]$ for $\deg Q \le 2d - 2$ and $\widetilde{\mathbb{E}}[x_u x_v x_w Q] = 0$ for every Euclidean collinear triple $\{u,v,w\}$ and $\deg Q \le 2d - 3$).
2. *(Positive semidefinite moment matrix)* $\widetilde{\mathbb{E}}[f^2] \ge 0$ for every $f \in \mathbb{R}[x]_{\le d}$.
3. *(All degree-$2d$ line and box Schmüdgen products)* For all integers $s, t \ge 0$, all lines $\ell_1, \dots, \ell_s \in \mathcal{L}_{\mathrm{Euc}}(G_N)$, all Boolean box factors $b_1, \dots, b_t \in \{x_v, 1 - x_v : v \in G_N\}$, and all polynomials $f$ with $s + t + 2\deg f \le 2d$,
   $$
   \widetilde{\mathbb{E}}\!\left[\prod_{i=1}^s (2 - R_{\ell_i}) \prod_{j=1}^t b_j \cdot f^2\right] \ge 0.
   $$
4. *(All degree-$2d$ mixed Schmüdgen–cardinality localizers)* For all $s, t \ge 0$, lines $\ell_1, \dots, \ell_s \in \mathcal{L}_{\mathrm{Euc}}(G_N)$, box factors $b_1, \dots, b_t \in \{x_v, 1 - x_v\}$, and polynomials $f$ with $s + t + 1 + 2\deg f \le 2d$,
   $$
   \widetilde{\mathbb{E}}\!\left[\bigl(Z - (2 - \delta) N\bigr) \prod_{i=1}^s (2 - R_{\ell_i}) \prod_{j=1}^t b_j \cdot f^2\right] \ge 0.
   $$

Note that Conditions 2–4 automatically subsume the degree-$2d$ Putinar / Lasserre hierarchy (the special cases $s + t \le 1$), all pairwise and multi-line Schmüdgen products, and all order-$s$ mixed cardinality-line localizers. In particular, taking $s = t = 0, f = 1$ in Condition 4 gives $\widetilde{\mathbb{E}}[Z] \ge (2 - \delta)N$, so $\mathrm{SoS}_{2d}(K_N) \ge (2 - \delta)N$.

### 2.1 Prime-Grid Torus Geometry, Modular Aliasing, and Admissible Normal Form

For a prime $n$, identify $G_n = \{0, \dots, n-1\}^2$ with the finite affine torus $\mathbb{T}_n^2 = (\mathbb{Z}/n\mathbb{Z})^2$. For any nonzero integer vector $v = (v_1, v_2) \in \mathbb{Z}^2$, define its primitive height
$$
h(v) \;:=\; \frac{\max(|v_1|, |v_2|)}{\gcd(|v_1|, |v_2|)}.
$$
For an integer height cutoff $H \ge 1$, let $\mathcal{D}_H$ be the set of primitive integer direction classes $\{\pm v\}$ with $1 \le h(v) \le H$, and set $k_H := |\mathcal{D}_H|$. (For $H \ge 1$, $\mathcal{D}_H$ contains $(1,0), (0,1), (1,1), (1,-1)$, so $k_H \ge 4 > 1$.) Whenever $n > 2 H^2$, any two distinct direction classes $u, v \in \mathcal{D}_H$ satisfy $0 < |\det(u, v)| \le 2 H^2 < n$, so $\mathcal{D}_H$ embeds injectively into $\mathbb{P}^1(\mathbb{F}_n)$. Let $E_H$ denote the set of all $k_H n$ torus lines $L \subset \mathbb{T}_n^2$ whose direction lies in $\mathcal{D}_H$. Every $L \in E_H$ has $|L| = n$, every site $v \in G_n$ lies on exactly $k_H$ lines of $E_H$, and any two distinct torus lines $L \ne L' \in E_H$ intersect in at most one site ($|L \cap L'| \le 1$). A subset $S \subseteq G_n$ is an *$E_H$-torus-cap* if $|S \cap L| \le 2$ for every $L \in E_H$.

For each Euclidean line $\ell \in \mathcal{L}_{\mathrm{Euc}}(G_n)$ with primitive direction vector $v_\ell \in \mathbb{Z}^2$ and height $h(\ell) := \|v_\ell\|_\infty$, we partition $\mathcal{L}_{\mathrm{Euc}}(G_n) = \mathcal{L}_{\mathrm{alias}} \sqcup \mathcal{L}_{\mathrm{rem}}$ into two disjoint subclasses:
- **Aliased Euclidean lines $\mathcal{L}_{\mathrm{alias}}$:** those $\ell \in \mathcal{L}_{\mathrm{Euc}}(G_n)$ whose primitive direction $v_\ell$ is congruent modulo $n$ to a nonzero scalar multiple of some $v \in \mathcal{D}_H$. Note that $\mathcal{L}_{\mathrm{alias}}$ includes high-height Euclidean lines whose slopes collide modulo $n$ with a low-height direction—for instance, $v_\ell = ((n-3)/2, 3)$ has $h(\ell) = (n-3)/2 > H$ yet $\det(v_\ell, (1, -2)) = -n \equiv 0 \pmod n$. Every $\ell \in \mathcal{L}_{\mathrm{alias}}$ satisfies $\ell \cap G_n \subseteq L$ for a unique torus line $L \in E_H$; consequently, every $E_H$-torus-cap $X$ automatically obeys $|X \cap \ell| \le |X \cap L| \le 2$.
- **Non-aliased remaining Euclidean lines $\mathcal{L}_{\mathrm{rem}} := \mathcal{L}_{\mathrm{Euc}}(G_n) \setminus \mathcal{L}_{\mathrm{alias}}$.**

**Lemma 1 (Prime-Grid Non-Aliasing).**
*For every prime $n > 2 H^2$ and every non-aliased remaining line $\ell \in \mathcal{L}_{\mathrm{rem}}$:*
1. *$h(\ell) > H$ and $|\ell \cap G_n| \le \lfloor (n-1)/h(\ell) \rfloor + 1 \le 2n / h(\ell)$.*
2. *$|\ell \cap L| \le 1$ for every torus line $L \in E_H$.*

*Proof.* (1) If $h(\ell) \le H$, then $v_\ell \in \mathcal{D}_H$ so $\ell \in \mathcal{L}_{\mathrm{alias}}$. Along $\ell$, consecutive integer points differ by $v_\ell$, whose maximum coordinate magnitude is $h(\ell) \le n - 1$, giving $|\ell \cap G_n| \le \lfloor (n-1)/h(\ell) \rfloor + 1 \le 2n/h(\ell)$. (2) Suppose $x, y \in \ell \cap L$ are distinct. Then $y - x = t v_\ell$ for an integer $t$ with $1 \le |t| \le n - 1$ (since $y - x \in \{-(n-1), \dots, n-1\}^2 \setminus \{0\}$ and $v_\ell$ is primitive), while $y - x \equiv s v \pmod n$ for the direction $v \in \mathcal{D}_H$ of $L$. Since $n$ is prime and $t \not\equiv 0 \pmod n$, we obtain $v_\ell \equiv t^{-1} s v \pmod n$, contradicting $\ell \notin \mathcal{L}_{\mathrm{alias}}$. $\square$

Let $\mathcal{I}_{\mathrm{tor}} := \langle x_u x_v x_w : \{u, v, w\} \subset L \text{ distinct for some } L \in E_H \rangle$. For any integer $m \ge 1$, let $\mathcal{A}_{\le m}$ denote the family of subsets $S \subseteq G_n$ with $|S| \le m$ containing **neither** a Euclidean collinear triple **nor** an $E_H$-torus collinear triple. Modulo $\mathcal{I}_{\mathrm{col}}(G_n) + \mathcal{I}_{\mathrm{tor}}$, every polynomial of degree at most $m$ reduces (without increasing degree) to a unique *admissible multilinear polynomial* $f(x) = \sum_{S \in \mathcal{A}_{\le m}} c_S x_S$. Because our random witness $X$ is an $E_H$-torus-cap almost surely and our pseudodistribution $\widetilde{\mathbb{E}}$ zeroes every monomial whose support contains a remaining Euclidean triple, $\widetilde{\mathbb{E}}$ vanishes identically on $\mathcal{I}_{\mathrm{col}}(G_n) + \mathcal{I}_{\mathrm{tor}}$ up to the constructed degree $8d$. Hence verifying $\widetilde{\mathbb{E}}[f^2] \ge 0$ or $\widetilde{\mathbb{E}}[(Z - a) f^2] \ge 0$ over all polynomials of degree $\le m$ is equivalent to verifying it over admissible multilinear polynomials $f \in \mathrm{span}\{x_S : S \in \mathcal{A}_{\le m}\}$.

### 2.2 Exact Degree-4 Line-Slack Identity and Degree-$8d$ Reduction

**Lemma 2 (Exact Degree-4 Line-Slack Identity).**
*For every Euclidean line $\ell \in \mathcal{L}_{\mathrm{Euc}}(G_N)$ with occupancy polynomial $R_\ell = \sum_{v \in \ell \cap G_N} x_v$,*
$$
2 - R_\ell \;=\; 2\!\left(\frac{(R_\ell - 1)(R_\ell - 2)}{2}\right)^2 + \bigl(R_\ell(2 - R_\ell)\bigr)^2 - \frac{1}{2} R_\ell(R_\ell - 1)(R_\ell - 2)(3 R_\ell - 5)
$$
*holds identically in $\mathbb{R}[R_\ell]$. Modulo the Boolean ideal $\langle x_v^2 - x_v \rangle$,*
$$
R_\ell(R_\ell - 1)(R_\ell - 2) \;\equiv\; 6 \sum_{\{u, v, w\} \subseteq \ell \cap G_N} x_u x_v x_w \;\equiv\; 0 \pmod{\mathcal{I}_{\mathrm{col}}(G_N)}.
$$

*Proof.* Direct expansion in $R = R_\ell$ gives
$$
\frac{1}{2}(R^2 - 3R + 2)^2 + R^2(2 - R)^2 - \frac{1}{2}(R^3 - 3R^2 + 2R)(3R - 5)
$$
$$
= \left(\frac{1}{2}R^4 - 3R^3 + \frac{13}{2}R^2 - 6R + 2\right) + (R^4 - 4R^3 + 4R^2) - \left(\frac{3}{2}R^4 - 7R^3 + \frac{21}{2}R^2 - 5R\right) = 2 - R.
$$
For Boolean variables $x_v^2 = x_v$, $R_\ell(R_\ell - 1)(R_\ell - 2)$ equals $6$ times the elementary symmetric polynomial $e_3(x_v : v \in \ell \cap G_N)$, which lies in $\mathcal{I}_{\mathrm{col}}(G_N)$ at degree $3$; multiplying by $3R_\ell - 5$ remains a degree-$4$ element of $\mathcal{I}_{\mathrm{col}}(G_N)$. $\square$

**Corollary 3 (Reduction of All Degree-$2d$ Schmüdgen and Mixed Products to Auxiliary Degrees $D = 4d$ and $D' = 4d - 2$).**
*Let $\widetilde{\mathbb{E}}$ be a linear functional on $\mathbb{R}[x_v : v \in G_N]_{\le 8d}$ vanishing on $\mathcal{I}_{\mathrm{col}}(G_N)$ up to degree $8d$, and let $a \in \mathbb{R}$.*
1. *If $\widetilde{\mathbb{E}}[g^2] \ge 0$ for all $\deg g \le 4d$, then $\widetilde{\mathbb{E}}$ satisfies Condition 3 of Definition 2.1 (all degree-$2d$ line and box Schmüdgen products with $s + t + 2\deg f \le 2d$).*
2. *If in addition $\widetilde{\mathbb{E}}[(Z - a) g^2] \ge 0$ for all $\deg g \le 4d - 2$, then $\widetilde{\mathbb{E}}$ satisfies Condition 4 of Definition 2.1 at threshold $a$ (all degree-$2d$ mixed Schmüdgen–cardinality localizers with $s + t + 1 + 2\deg f \le 2d$).*

*Proof.* Modulo degree-$\le 4$ elements of $\mathcal{I}_{\mathrm{col}}(G_N)$, Lemma 2 writes each line factor $2 - R_{\ell_i} \equiv 2 p_i^2 + q_i^2$ with $\deg p_i = \deg q_i = 2$, while each Boolean box factor satisfies $x_v \equiv x_v^2$ and $1 - x_v \equiv (1 - x_v)^2$ (square-root degree $1$). Expanding $\prod_{i=1}^s (2 - R_{\ell_i}) \prod_{j=1}^t b_j \cdot f^2$ produces a positive combination of squares $g^2$ modulo elements of $\mathcal{I}_{\mathrm{col}}(G_N)$, where each square root $g$ has degree
$$
\deg g \;\le\; \deg f + 2s + t \;=\; 2(s + t + 2\deg f) - t - 3\deg f.
$$
When $s + t + 2\deg f \le 2d$, we obtain $\deg g \le 4d$ and expanded degree $\le 8d$. When $s + t + 1 + 2\deg f \le 2d$, we obtain $\deg g \le 2(2d - 1) = 4d - 2$ and expanded degree of $(Z - a) g^2$ at most $1 + 2(4d - 2) = 8d - 3 \le 8d$. $\square$

### 2.3 Prime-to-All-Integers Transfer via the Prime Number Theorem

**Lemma 4 (Prime-Subgrid Embedding Transfer).**
*Fix $d \ge 1$ and $\delta \in (0, 1)$, and set $\delta_0 := \delta / 2$. Suppose there exists $P_0(d, \delta_0)$ such that for every prime $p \ge P_0(d, \delta_0)$ there exists a feasible degree-$2d$ pseudodistribution $\widetilde{\mathbb{E}}_p$ on $G_p$ at cardinality $(2 - \delta_0)p$ (Definition 2.1). Then there exists $N_0(d, \delta)$ such that for every integer $N \ge N_0(d, \delta)$, there exists a feasible degree-$2d$ pseudodistribution $\widetilde{\mathbb{E}}_N$ on $G_N$ at cardinality $(2 - \delta)N$.*

*Proof.* By the Prime Number Theorem, for every sufficiently large integer $N$ there exists a prime $p \le N$ satisfying
$$
p \;\ge\; \max\!\left(P_0(d, \delta_0),\; \frac{2 - \delta}{2 - \delta_0} N\right)
$$
(since $\frac{2 - \delta}{2 - \delta/2} < 1$). Embed $G_p = \{0, \dots, p-1\}^2 \subseteq G_N$, and define $\widetilde{\mathbb{E}}_N[P] := \widetilde{\mathbb{E}}_p\bigl[P|_{x_{G_N \setminus G_p} = 0}\bigr]$ for every $P \in \mathbb{R}[x_v : v \in G_N]_{\le 2d}$.
- Normalization, Boolean identities ($0^2 = 0$), cubic Euclidean collinearity identities (any collinear triple in $G_N$ either lies in $G_p$ or contains a zeroed variable), and degree-$2d$ PSD pull back immediately.
- For any line $\ell \in \mathcal{L}_{\mathrm{Euc}}(G_N)$, restricting to $G_p$ gives $(2 - R_{\ell, G_N})|_{G_p} = 2 - R_{\ell, G_p}$. If $|\ell \cap G_p| \ge 3$, then $\ell \in \mathcal{L}_{\mathrm{Euc}}(G_p)$; if $|\ell \cap G_p| = 2$ (say $\{u, v\}$), then $2 - R_{\ell, G_p} = (1 - x_u) + (1 - x_v)$ (a sum of two degree-$1$ box factors, preserving $s + t + 2\deg f \le 2d$); if $\ell \cap G_p = \{u\}$, then $2 - R_{\ell, G_p} = 1 + (1 - x_u)$; and if $\ell \cap G_p = \varnothing$, then $2 - R_{\ell, G_p} = 2$. Similarly every box factor $x_v, 1 - x_v$ restricts to a box factor on $G_p$, $0$, or $1$. Thus every restricted line/box product expands into a nonnegative combination of valid line/box Schmüdgen products on $G_p$ of degree at most $2d$, proving Condition 3 on $G_N$.
- For any mixed product $P = (Z_N - (2 - \delta)N) Q$ with $Q = \prod_{i=1}^s (2 - R_{\ell_i}) \prod_{j=1}^t b_j \cdot f^2$ ($s + t + 1 + 2\deg f \le 2d$), restricting to $G_p$ yields $Z_N|_{G_p} = Z_p$ and hence
  $$
  \widetilde{\mathbb{E}}_N\bigl[(Z_N - (2 - \delta)N) Q\bigr] \;=\; \widetilde{\mathbb{E}}_p\bigl[(Z_p - (2 - \delta_0)p) Q_p\bigr] + \underbrace{\bigl((2 - \delta_0)p - (2 - \delta)N\bigr)}_{\ge 0} \widetilde{\mathbb{E}}_p[Q_p] \;\ge\; 0,
  $$
  proving Condition 4 on $G_N$. $\square$

---

## 3. Thinning-Derivative Coercivity and the Möbius–Walsh Coefficient Ceiling

Throughout Sections 3–7, fix $d \ge 1$, $\delta_0 \in (0, 1/2)$, $D := 4d$, $D' := 4d - 2$, and a prime $n > 2 H^2$. For any random subset $X \subseteq G_n$ and retention parameter $q = 1 - \eta \in (0, 1)$, let $Y = \mathrm{Thin}_q(X)$ be the randomly thinned subset defined by $Y_v := X_v \xi_v$, where $(\xi_v)_{v \in G_n}$ are i.i.d. $\mathrm{Bern}(q)$ random variables independent of $X$. For any multilinear polynomial $f(y) = \sum_{T} c_T y_T$ and any subset $S \subseteq G_n$, write $\partial_S f(y) := \sum_{T \supseteq S} c_T y_{T \setminus S}$.

**Lemma 5 (Exact Thinning-Derivative Coercivity).**
*For every random subset $X \subseteq G_n$, every $q = 1 - \eta \in (0, 1)$, every multilinear polynomial $f(y) = \sum_{|T| \le D} c_T y_T$, and every integer $0 \le k \le D$,*
$$
\sum_{|S| = k} \mathbb{E}\bigl[Y_S (\partial_S f(Y))^2\bigr] \;\le\; \binom{D}{k} \eta^{-k} \, \mathbb{E}\bigl[f(Y)^2\bigr].
$$

*Proof.* Condition on $X$. Under $\mathrm{Bern}(q)^{\otimes X}$, the Walsh characters $\chi_A(\xi) := \prod_{v \in A} \frac{\xi_v - q}{\sqrt{q\eta}}$ ($A \subseteq X$) form an orthonormal basis of $L^2(\{0, 1\}^X)$. Expand $f(X \circ \xi) = \sum_{A \subseteq X,\, |A| \le D} \widehat{f}_X(A) \chi_A(\xi)$. For every $S \subseteq X$, coordinatewise differentiation gives
$$
\partial_S f(X \circ \xi) = (q\eta)^{-|S|/2} \sum_{\substack{A \subseteq X \\ A \supseteq S}} \widehat{f}_X(A) \chi_{A \setminus S}(\xi),
$$
which depends only on $\xi_{X \setminus S}$ and is therefore independent of $\xi_S$ given $X$. By Parseval's identity on $\{0, 1\}^{X \setminus S}$,
$$
\mathbb{E}_\xi\bigl[\xi_S (\partial_S f(X \circ \xi))^2 \mid X\bigr] = q^{|S|} (q\eta)^{-|S|} \sum_{\substack{A \subseteq X \\ A \supseteq S}} \widehat{f}_X(A)^2 = \eta^{-|S|} \sum_{\substack{A \subseteq X \\ A \supseteq S}} \widehat{f}_X(A)^2.
$$
For $S \not\subseteq X$, $Y_S = 0$ identically. Summing over all $S \subseteq G_n$ with $|S| = k$ counts each $\widehat{f}_X(A)^2$ exactly $\binom{|A|}{k} \le \binom{D}{k}$ times:
$$
\sum_{|S| = k} \mathbb{E}_\xi\bigl[Y_S (\partial_S f(Y))^2 \mid X\bigr] \le \binom{D}{k} \eta^{-k} \sum_{A \subseteq X} \widehat{f}_X(A)^2 = \binom{D}{k} \eta^{-k} \mathbb{E}_\xi\bigl[f(Y)^2 \mid X\bigr].
$$
Taking expectation over $X$ yields the lemma. $\square$

To transfer bounds across rare bad events and conditioning events (where pointwise polynomial ceilings are needed), we next bound the $\ell_1$-norm of the coefficients of any admissible polynomial $f$ in terms of $\mathbb{E}[f(Y)^2]$. (Note that direct monomial coercivity $\sum n^{-|S|} c_S^2 \lesssim \mathbb{E}[f^2]$ fails even at degree $1$ for the centered cardinality polynomial $f = \sum_v Y_v - \lambda n$; inverting the exact upper-triangular Walsh–Möbius system avoids this obstruction.)

**Lemma 6 (Möbius–Walsh Polynomial Coefficient Ceiling).**
*Let $X$ be the random-greedy $E_H$-torus-cap on prime $G_n$ with $\mathrm{Exp}(1/n)$ clocks up to fixed horizon $T > 0$ (defined in Section 5), and let $Y = \mathrm{Thin}_q(X)$ ($q = 1 - \eta \in (0, 1)$). There exists $C_{\mathrm{coeff}}(D, H, T, q) < \infty$ such that for all primes $n \ge \max(2H^2 + 1, T)$ and every admissible multilinear polynomial $f(y) = \sum_{S \in \mathcal{A}_{\le D}} c_S y_S$,*
$$
\left(\sum_{S \in \mathcal{A}_{\le D}} |c_S|\right)^2 \;\le\; C_{\mathrm{coeff}}(D, H, T, q) \, n^{3D} \, \mathbb{E}\bigl[f(Y)^2\bigr].
$$
*In particular, for every event $\mathcal{E}$ and every $A \in \mathcal{A}_{\le D}$ and $R \subseteq G_n \setminus A$, $\sup_{y \in \{0, 1\}^{G_n}} |(\partial_A f(y))|_{y_R = 0}|^2 \le C_{\mathrm{coeff}} n^{3D} \mathbb{E}[f(Y)^2]$ and $\mathbb{E}[\mathbf{1}_{\mathcal{E}} F_A(X)] \le C_{\mathrm{coeff}} n^{3D} \mathbb{P}(\mathcal{E}) \mathbb{E}[f(Y)^2]$, where $F_A(X) := \mathbb{E}_\xi[(\partial_A f(X \circ \xi))^2 \mid X]$.*

*Proof.* Set $\mu(S) := \mathbb{E}[Y_S] = q^{|S|} \mathbb{P}(S \subseteq X)$ for $S \in \mathcal{A}_{\le D}$. Clearly $\mu(S) \le q^{|S|} \mathbb{P}(\forall v \in S,\, t_v \le T) \le (q T / n)^{|S|}$. Conversely, set $t_0 := \min(T, 1)$ and let $N_H(S) := (\bigcup_{v \in S} \bigcup_{L \in E_H : v \in L} L) \setminus S$ (size $|N_H(S)| \le |S| k_H n$). If every $v \in S$ arrives before $t_0$ and every $w \in N_H(S)$ has no arrival in $[0, t_0]$, then because $S \in \mathcal{A}_{\le D}$ contains no $E_H$-triple, every $v \in S$ encounters at most one prior arrival on each $L \in E_H$ through $v$ and is accepted into $X$. Since $1 - e^{-t_0/n} \ge t_0 / (2n)$ for $n \ge t_0$,
$$
\mu(S) \;\ge\; q^{|S|} (1 - e^{-t_0/n})^{|S|} e^{-|S| k_H t_0} \;\ge\; a_{D, H, T, q} \, n^{-|S|}, \qquad a_{D, H, T, q} := \left(\frac{q t_0 e^{-k_H t_0}}{2}\right)^D.
$$
For each $S \in \mathcal{A}_{\le D}$, define
$$
z_S \;:=\; \frac{\mathbb{E}[Y_S \, \partial_S f(Y)]}{\sqrt{\mu(S)}} \;=\; \frac{1}{\sqrt{\mu(S)}} \sum_{\substack{T \in \mathcal{A}_{\le D} \\ T \supseteq S}} c_T \mu(T).
$$
In the $q$-Walsh basis given $X$, $\mathbb{E}_\xi[\xi_S \partial_S f(X \circ \xi) \mid X] = q^{|S|} (q\eta)^{-|S|/2} \widehat{f}_X(S)$ (since $\mathbb{E}_\xi[\chi_{A \setminus S}] = 0$ for all $A \supsetneq S$). Taking expectation over $X$ and applying Cauchy–Schwarz yields
$$
\bigl(\mathbb{E}[Y_S \partial_S f(Y)]\bigr)^2 = \left(\frac{q}{\eta}\right)^{|S|} \Bigl(\mathbb{E}_X\bigl[\mathbf{1}_{S \subseteq X} \widehat{f}_X(S)\bigr]\Bigr)^2 \le \left(\frac{q}{\eta}\right)^{|S|} \mathbb{P}(S \subseteq X) \, \mathbb{E}_X\bigl[\widehat{f}_X(S)^2\bigr] = \eta^{-|S|} \mu(S) \, \mathbb{E}_X\bigl[\widehat{f}_X(S)^2\bigr]
$$
(setting $\widehat{f}_X(S) := 0$ when $S \not\subseteq X$). Dividing by $\mu(S)$ and summing over $S \in \mathcal{A}_{\le D}$ gives
$$
\sum_{S \in \mathcal{A}_{\le D}} \eta^{|S|} z_S^2 \;\le\; \sum_{S \in \mathcal{A}_{\le D}} \mathbb{E}_X\bigl[\widehat{f}_X(S)^2\bigr] \;=\; \mathbb{E}\bigl[f(Y)^2\bigr].
$$
By exact Möbius inversion on the poset $\mathcal{A}_{\le D}$,
$$
c_S \;=\; \frac{1}{\mu(S)} \sum_{\substack{T \in \mathcal{A}_{\le D} \\ T \supseteq S}} (-1)^{|T \setminus S|} z_T \sqrt{\mu(T)}.
$$
Summing $|c_S|$ over $S \in \mathcal{A}_{\le D}$ and swapping the order of summation (using $\mu(S)^{-1} \le a^{-1} n^{|S|} \le a^{-1} n^{|T|}$, $\sqrt{\mu(T)} \le (qT)^{|T|/2} n^{-|T|/2}$, and $|\{S \subseteq T\}| = 2^{|T|}$) yields
$$
\sum_{S \in \mathcal{A}_{\le D}} |c_S| \;\le\; C_1(D, H, T, q) \sum_{T \in \mathcal{A}_{\le D}} n^{|T|/2} |z_T|.
$$
Since $|\{T \in \mathcal{A}_{\le D} : |T| = k\}| \le n^{2k}$, Cauchy–Schwarz gives
$$
\left(\sum_{S \in \mathcal{A}_{\le D}} |c_S|\right)^2 \;\le\; C_1^2 \left(\sum_{T \in \mathcal{A}_{\le D}} \eta^{-|T|} n^{|T|}\right) \left(\sum_{T \in \mathcal{A}_{\le D}} \eta^{|T|} z_T^2\right) \;\le\; C_{\mathrm{coeff}}(D, H, T, q) \, n^{3D} \, \mathbb{E}\bigl[f(Y)^2\bigr]. \qquad \square
$$

---

## 4. Derivative–Möbius Expansion, Pointwise Majorant, and Universal Geometric Schur Bounds

For an admissible multilinear polynomial $f(Y) = \sum_{S \in \mathcal{A}_{\le D}} c_S Y_S$, define its forbidden-monomial polynomial
$$
B_f(Y) \;:=\; \sum_{\substack{S, T \in \mathcal{A}_{\le D} \\ \exists \ell \in \mathcal{L}_{\mathrm{rem}}:\, |(S \cup T) \cap \ell| \ge 3}} c_S c_T Y_{S \cup T}.
$$
Since $X$ is an $E_H$-torus-cap almost surely, $Y_{S \cup T} = 0$ a.s. whenever $S \cup T$ contains an $E_H$-triple (including every triple on an aliased Euclidean line $\ell \in \mathcal{L}_{\mathrm{alias}}$). Hence the zeroing defect of the Euclidean-zeroed functional $\widetilde{\mathbb{E}}[P] := \mathbb{E}[P] - D(P)$ on $f^2$ is exactly $D(f^2) = \mathbb{E}[B_f(Y)]$.

Because $|S \cup T| \le 2D$, any pair $(S, T)$ violates at most $R_D := \binom{2D}{2}$ lines of $\mathcal{L}_{\mathrm{rem}}$. Exact inclusion–exclusion over nonempty line subsets $\mathcal{F} \subset \mathcal{L}_{\mathrm{rem}}$ ($1 \le |\mathcal{F}| \le R_D$) gives
$$
B_f(Y) \;=\; \sum_{r=1}^{R_D} (-1)^{r-1} \sum_{\substack{\mathcal{F} \subset \mathcal{L}_{\mathrm{rem}} \\ |\mathcal{F}| = r}} B_{f; \mathcal{F}}(Y), \qquad B_{f; \mathcal{F}}(Y) \;:=\; \sum_{\substack{S, T \in \mathcal{A}_{\le D} \\ \forall \ell \in \mathcal{F},\ |(S \cup T) \cap \ell| \ge 3}} c_S c_T Y_{S \cup T}.
$$

**Lemma 7 (Exact $r$-Line Derivative–Möbius + $J$-Isolation Identity and Pointwise Majorant).**
*For every nonempty $\mathcal{F} \subset \mathcal{L}_{\mathrm{rem}}$ ($|\mathcal{F}| \le R_D$) with vertex support $V(\mathcal{F}) := \bigcup_{\ell \in \mathcal{F}} (\ell \cap G_n)$,*
$$
B_{f; \mathcal{F}}(Y) \;=\; \sum_{\substack{A'', B'' \subseteq V(\mathcal{F}),\ A'', B'' \in \mathcal{A}_{\le D} \\ \forall \ell \in \mathcal{F},\ |(A'' \cup B'') \cap \ell| \ge 3}} \widetilde{\kappa}_{\mathcal{F}}(A'', B'') \, Y_{A'' \cup B''} \Bigl(\bigl(\partial_{A''} f(Y)\bigr)\big|_{Y_{B'' \setminus A''} = 0}\Bigr) \Bigl(\bigl(\partial_{B''} f(Y)\bigr)\big|_{Y_{A'' \setminus B''} = 0}\Bigr),
$$
*where $|\widetilde{\kappa}_{\mathcal{F}}(A'', B'')| \le 16^D$ and the sum is supported on pairs $(A'', B'')$ with $A'' \cup B''$ $E_H$-admissible (all others satisfy $Y_{A'' \cup B''} = 0$ a.s.).*

*Proof.* Partition $f(Y) = \sum_{A \subseteq V(\mathcal{F})} Y_A f_{A; \mathcal{F}}(Y)$, where $f_{A; \mathcal{F}}(Y) := \sum_{S : S \cap V(\mathcal{F}) = A} c_S Y_{S \setminus A}$. For every $A' \subseteq V(\mathcal{F})$, $\partial_{A'} f(Y) = \sum_{A \supseteq A',\, A \subseteq V(\mathcal{F})} Y_{A \setminus A'} f_{A; \mathcal{F}}(Y)$; by exact Möbius inversion on the Boolean lattice of subsets of $V(\mathcal{F})$ truncated at size $\le D$,
$$
f_{A; \mathcal{F}}(Y) \;=\; \sum_{\substack{A' \supseteq A \\ A' \subseteq V(\mathcal{F}),\, |A'| \le D}} (-1)^{|A' \setminus A|} Y_{A' \setminus A} \, \partial_{A'} f(Y).
$$
Substituting into $B_{f; \mathcal{F}}(Y) = \sum_{A, B \subseteq V(\mathcal{F}):\, \forall \ell \in \mathcal{F},\, |(A \cup B) \cap \ell| \ge 3} Y_{A \cup B} f_{A; \mathcal{F}}(Y) f_{B; \mathcal{F}}(Y)$ gives
$$
B_{f; \mathcal{F}}(Y) \;=\; \sum_{A', B' \subseteq V(\mathcal{F})} \kappa_{\mathcal{F}}(A', B') \, Y_{A' \cup B'} (\partial_{A'} f(Y)) (\partial_{B'} f(Y)),
$$
where $\kappa_{\mathcal{F}}(A', B') = \sum_{A \subseteq A',\, B \subseteq B'} (-1)^{|A' \setminus A| + |B' \setminus B|} \mathbf{1}\{\forall \ell \in \mathcal{F},\, |(A \cup B) \cap \ell| \ge 3\}$ obeys $|\kappa_{\mathcal{F}}(A', B')| \le 2^{|A'| + |B'|} \le 4^D$ and vanishes unless $A' \cup B'$ violates every $\ell \in \mathcal{F}$.
Next, on the event $Y_{A' \cup B'} = 1$, every variable in $B' \setminus A'$ equals $1$; applying the exact multilinear Taylor expansion of $\partial_{A'} f(Y)$ around $Y_{B' \setminus A'} = 0$ yields
$$
Y_{A' \cup B'} \partial_{A'} f(Y) \;=\; Y_{A' \cup B'} \sum_{J_1 \subseteq B' \setminus A'} \bigl(\partial_{A' \cup J_1} f(Y)\bigr)\big|_{Y_{(B' \setminus A') \setminus J_1} = 0},
$$
and symmetrically for $\partial_{B'} f(Y)$ over $J_2 \subseteq A' \setminus B'$. Putting $A'' := A' \cup J_1$ and $B'' := B' \cup J_2$, we have $A'' \cup B'' = A' \cup B'$, $(B' \setminus A') \setminus J_1 = B'' \setminus A''$, and $(A' \setminus B') \setminus J_2 = A'' \setminus B''$; moreover $\partial_{A''} f \equiv 0$ unless $A'' \in \mathcal{A}_{\le D}$ (and similarly $B'' \in \mathcal{A}_{\le D}$). Collecting pairs $(A', B')$ giving $(A'', B'')$, each element of $A'' \cap B''$ has at most $3$ pre-isolation memberships (in $A' \cap B'$, $A' \setminus B'$, or $B' \setminus A'$) while each element of $A'' \triangle B''$ has a forced membership; hence $|\widetilde{\kappa}_{\mathcal{F}}(A'', B'')| \le 3^D \cdot 4^D \le 16^D$. $\square$

**Pointwise Nonnegative Majorant and Decorated Incidence Types:** Fix any weight exponent $\varepsilon \in (0, \frac{1}{4 R_D}]$ (we set $\varepsilon = \varepsilon_D := \frac{1}{4 R_D}$ for the PSD Gram bound, and $\varepsilon = \varepsilon_* := \frac{1}{4(R_{D'} + D')}$ in Section 7). For each pair $(A'', B'')$ in Lemma 7 and each $\ell \in \mathcal{F}$, since $A'', B'' \in \mathcal{A}_{\le D}$ satisfy $|A'' \cap \ell| \le 2, |B'' \cap \ell| \le 2$, and $|(A'' \cup B'') \cap \ell| \ge 3$, we have $(|A'' \cap \ell|, |B'' \cap \ell|) \in \{(2, 1), (1, 2), (2, 2)\}$. Define the antisymmetric height exponent and weight
$$
\theta_\ell^{(\varepsilon)}(A'', B'') \;:=\; \begin{cases} +\varepsilon & \text{if } (|A'' \cap \ell|, |B'' \cap \ell|) = (2, 1), \\ -\varepsilon & \text{if } (|A'' \cap \ell|, |B'' \cap \ell|) = (1, 2), \\ 0 & \text{if } (|A'' \cap \ell|, |B'' \cap \ell|) = (2, 2), \end{cases}
\qquad
\alpha_{\mathcal{F}}^{(\varepsilon)}(A'', B'') \;:=\; \prod_{\ell \in \mathcal{F}} h(\ell)^{\theta_\ell^{(\varepsilon)}(A'', B'')}.
$$
Since $\alpha_{\mathcal{F}}^{(\varepsilon)}(B'', A'') = \alpha_{\mathcal{F}}^{(\varepsilon)}(A'', B'')^{-1}$, pointwise AM–GM $|u v| \le \frac{1}{2}(\alpha u^2 + \alpha^{-1} v^2)$ and $(A'', B'') \leftrightarrow (B'', A'')$ symmetry yield the **pointwise nonnegative majorant** valid for every realization of $Y$:
$$
\bigl|B_f(Y)\bigr| \;\le\; \mathfrak{M}_f^{(\varepsilon)}(Y) \;:=\; 16^D \sum_{\mathcal{T}} \sum_{A \in \mathcal{A}_{\le D}} \sum_{(R, \mathcal{F}) \text{ of type } \mathcal{T} \text{ on } A} \alpha_{\mathcal{T}}^{(\varepsilon)}(\mathcal{F}) \, Y_{A \cup R} \Bigl(\bigl(\partial_A f(Y)\bigr)\big|_{Y_R = 0}\Bigr)^2, \tag{4.1}
$$
where $\mathcal{T}$ ranges over the finitely many **decorated isomorphism types** of tuples $(A, A_0, R, \mathcal{F})$ with $A_0 \subseteq A$ (recording the overlap $A'' \cap B''$ so that $|B'' \cap \ell| = |(A_0 \cup R) \cap \ell|$ and hence every exponent $\theta_\ell^{(\varepsilon)} \in \{-\varepsilon, 0, +\varepsilon\}$ is uniquely determined by $\mathcal{T}$), $A \cap R = \varnothing$, $A \cup R$ $E_H$-admissible, $|A| \le D$, $1 \le |R| \le D$, $1 \le |\mathcal{F}| \le R_D$, every $\ell \in \mathcal{F}$ satisfying $|A \cap \ell| \in \{1, 2\}$ and $|(A \cup R) \cap \ell| \ge 3$, and every $v \in R$ lying on at least one $\ell \in \mathcal{F}$.

### 4.1 Universal Geometric Schur Lemma, Generalized Unweighted Counting, and Pinned-Line Decay

We invoke the off-line reciprocal-height estimate of Paper 124 [11, Eq. (2)]: for any Euclidean line $\ell_0 \subset \mathbb{R}^2$ of primitive height $h_0$ and any point $y \in G_n \setminus \ell_0$,
$$
\sum_{x \in G_n \cap \ell_0} \frac{1}{h(x - y)} \;\ll\; \left(1 + \frac{\ln n}{h_0}\right) \tau(D_y) \;=\; O\bigl(n^{o(1)}\bigr), \tag{4.2}
$$
where $D_y = |\det(v_{\ell_0}, y - x_0)| \le 2 n h_0$ has divisor count $\tau(D_y) = n^{o(1)}$. Moreover, for any torus line $L \in E_H$ ($h(L) \le H$), $L \cap G_n$ is a disjoint union of at most $4H + 1$ parallel Euclidean line segments $\ell_1, \dots, \ell_m$; summing (4.2) over these segments yields, for every $y \in G_n \setminus L$,
$$
\sum_{x \in L} \frac{1}{h(x - y)} \;\le\; \sum_{j=1}^m \sum_{x \in G_n \cap \ell_j} \frac{1}{h(x - y)} \;=\; O_H\bigl(n^{o(1)}\bigr), \tag{4.3}
$$
where the implied constant may depend on $H$ (and is confined exclusively to $o_n(1)$ concentration errors in Sections 6–7).

**Lemma 8 (Universal Geometric Schur Lemma, Generalized Unweighted Extension, and Pinned-Torus-Line Decay).**
*Let $n > 2 H^2$ be prime, $D \ge 1$, and fix any weight exponent $\varepsilon \in (0, \frac{1}{4 R_D}]$.*
1. *(Weighted unpinned bound)* *There exists $C_{D, \varepsilon} < \infty$ (depending only on $D$ and $\varepsilon$, independent of $H$ and $n$) such that uniformly over all $A \in \mathcal{A}_{\le D}$ and every decorated incidence type $\mathcal{T}$ of (4.1),*
   $$
   \mathcal{G}_{\mathcal{T}}(A; \varepsilon) \;:=\; \sum_{(R, \mathcal{F}) \text{ of type } \mathcal{T} \text{ on } A} \alpha_{\mathcal{T}}^{(\varepsilon)}(\mathcal{F}) \, n^{-|R|} \;\le\; C_{D, \varepsilon}\bigl(H^{-\varepsilon} + n^{-1/2}\bigr).
   $$
2. *(Unweighted generalized counting for arbitrary non-admissible anchor sets)* *Let $A_{\mathrm{fix}} \subseteq G_n$ be **any** finite set of fixed anchor vertices (not required to be admissible) with $|A_{\mathrm{fix}}| \le 2D + 2$. Let $\mathcal{T}_{\mathrm{gen}}$ be any finite incidence type specifying a free set $R \subseteq G_n \setminus A_{\mathrm{fix}}$ ($0 \le r = |R| \le D + 1$), a set $\mathcal{F}_{\mathrm{fix}}$ of fixed lines $\ell \in \mathcal{L}_{\mathrm{rem}}$ (each containing $\ge 2$ specified distinct points of $A_{\mathrm{fix}}$ and meeting $R$), and a set $\mathcal{F}_{\mathrm{anc}}$ of anchored lines $\ell \in \mathcal{L}_{\mathrm{rem}}$ (each containing $1$ specified anchor $a_\ell \in A_{\mathrm{fix}}$ and exactly $2$ specified distinct vertices of $R$), such that every $v \in R$ lies on at least one line in $\mathcal{F}_{\mathrm{fix}} \cup \mathcal{F}_{\mathrm{anc}}$. Then (with normalized count $1$ when $r = 0$)*
   $$
   N(\mathcal{T}_{\mathrm{gen}}; A_{\mathrm{fix}}) \;:=\; n^{-r} \bigl|\{R \subseteq G_n \setminus A_{\mathrm{fix}} : R \text{ realizes } \mathcal{T}_{\mathrm{gen}}\}\bigr| \;\le\; C_D (1 + \ln n)^r.
   $$
3. *(Pinned-torus-line decay — unweighted and weighted)* *For every $A \in \mathcal{A}_{\le D}$, every decorated incidence type $\mathcal{T}$ of (4.1), and every torus line $L \in E_H$, the unweighted pinned count obeys*
   $$
   \mathcal{G}_{\mathcal{T}}^{\mathrm{unw}}(A; L) \;:=\; \sum_{\substack{(R, \mathcal{F}) \text{ of type } \mathcal{T} \text{ on } A \\ R \cap L \neq \varnothing}} n^{-|R|} \;=\; O_{D, H}\bigl(n^{-1 + o(1)}\bigr),
   $$
   *and the weighted pinned sum obeys*
   $$
   \mathcal{G}_{\mathcal{T}}(A; L, \varepsilon) \;:=\; \sum_{\substack{(R, \mathcal{F}) \text{ of type } \mathcal{T} \text{ on } A \\ R \cap L \neq \varnothing}} \alpha_{\mathcal{T}}^{(\varepsilon)}(\mathcal{F}) \, n^{-|R|} \;=\; O_{D, H}\bigl(n^{-3/4 + o(1)}\bigr).
   $$

*Proof.*
For any decorated type $\mathcal{T}$ on $A$, partition $\mathcal{F} = \mathcal{F}_2 \sqcup \mathcal{F}_1$, where $\mathcal{F}_2 = \{\ell \in \mathcal{F} : |A \cap \ell| = 2\}$ (fixed lines uniquely determined by $A$, with $\theta_\ell^{(\varepsilon)} \in \{0, +\varepsilon\}$) and $\mathcal{F}_1 = \{\ell \in \mathcal{F} : |A \cap \ell| = 1\}$ (anchored lines: since $|(A \cup R) \cap \ell| \ge 3$ and $|R \cap \ell| \le |B'' \cap \ell| \le 2$, each $\ell \in \mathcal{F}_1$ has a unique anchor $a_\ell \in A$ and exactly two vertices $\{u_\ell, v_\ell\} \subseteq R$, with $\theta_\ell^{(\varepsilon)} = -\varepsilon$). Form the graph $G_1 = (R, E_1)$ with edge $e_\ell = \{u_\ell, v_\ell\}$ for each $\ell \in \mathcal{F}_1$, and call $v \in R$ *marked* if $v$ lies on some $\ell \in \mathcal{F}_2$. Observe four immediate facts: (i) every $v \in R$ is marked or has degree $\ge 1$ in $G_1$; (ii) distinct edges in $E_1$ sharing a vertex $v \in R$ have distinct anchors; (iii) any edge $e_\ell \in E_1$ incident to a marked vertex $u \in \ell_0 \in \mathcal{F}_2$ has $a_\ell \notin \ell_0$ (else $\ell = \mathrm{line}(u, a_\ell) = \ell_0 \in \mathcal{F}_2$); and (iv) the global product of all positive fixed-line weights satisfies $\prod_{\ell \in \mathcal{F}_2} h(\ell)^{\theta_\ell^{(\varepsilon)}} \le n^{R_D \varepsilon} \le n^{1/4}$.

**Proof of Part 1.**
*Step 1 (Unmarked connected components $C = (V_C, E_C)$ of $G_1$, retaining negative weights $h(\ell)^{-\varepsilon}$).*
- *Single edge ($|V_C| = 2, |E_C| = 1$, anchor $a$):* Choosing direction of height $h \in [H+1, n]$ ($O(h)$ choices) and two points on $\ell \ni a$ ($\le (2n/h)^2$ choices by Lemma 1(1)) gives
  $$
  n^{-2} \sum_{h = H+1}^n O(h) \left(\frac{2n}{h}\right)^2 h^{-\varepsilon} \;=\; O\left(\sum_{h > H} h^{-1 - \varepsilon}\right) \;=\; O_\varepsilon\bigl(H^{-\varepsilon}\bigr).
  $$
- *Tree ($|V_C| \ge 3, |E_C| = |V_C| - 1$):* Repeatedly peel leaves: for fixed neighbor $u$ and anchor $a$, a leaf $v \in \mathrm{line}(u, a)$ contributes $n^{-1} |\mathrm{line}(u, a)| h(u - a)^{-\varepsilon} \le 2 h(u - a)^{-1 - \varepsilon} \le 2 H^{-1 - \varepsilon}$. Peeling down to a $3$-vertex cherry $v_2 - v_1 - v_3$ (anchors $a_1, a_2$) and applying Cauchy–Schwarz yields
  $$
  \frac{O_D(1)}{n} \sum_{\substack{v_1 \in G_n \\ h(v_1 - a_1), h(v_1 - a_2) > H}} h(v_1 - a_1)^{-1 - \varepsilon} h(v_1 - a_2)^{-1 - \varepsilon}
  \;\le\; \frac{O_D(1)}{n} \left(\sum_{h(v - a_1) > H} h(v - a_1)^{-2 - 2\varepsilon}\right)^{1/2} \left(\sum_{h(v - a_2) > H} h(v - a_2)^{-2 - 2\varepsilon}\right)^{1/2}.
  $$
  For either anchor $a \in \{a_1, a_2\}$, $\sum_{h(v - a) > H} h(v - a)^{-2 - 2\varepsilon} \le \sum_{h > H} O(h) \frac{2n}{h} h^{-2 - 2\varepsilon} = O(n H^{-1 - 2\varepsilon})$, so the product of square roots divided by $n$ is $O_D(H^{-1 - 2\varepsilon})$.
- *Contains a cycle ($|E_C| \ge |V_C| \ge 3$):* Discard extra edges (since $h^{-\varepsilon} \le 1$) down to a single cycle $C_0$ of length $r \ge 3$ plus attached trees, and peel all attached trees (each leaf $\le 2 H^{-1 - \varepsilon}$). Set $K := \sqrt{n}$:
  - If some edge $e \in C_0$ has $h(e) > K$, delete an adjacent cycle edge so $e$ becomes a leaf of a spanning path; peeling $e$ contributes $\le 2 K^{-1 - \varepsilon}$, and the remaining path/edge contributes $O_{D, \varepsilon}(H^{-\varepsilon})$, total $O_{D, \varepsilon}(n^{-1/2})$.
  - If every edge of $C_0$ has height $\le K$, choose $v_1$ using its incident anchor $a_1$ ($\le \sum_{h \le K} O(h)(2n/h) = O(nK)$ choices), choose $v_2, \dots, v_{r-1}$ sequentially along $C_0$ ($\le 2n/H$ choices each), and observe that $v_r$ lies on the intersection of two distinct lines $\mathrm{line}(a_{r-1}, v_{r-1})$ and $\mathrm{line}(a_r, v_1)$ (distinct by the incidence type), hence $\le 1$ choice. Dividing by $n^r$ gives $O_D(K/n) = O_D(n^{-1/2})$.

*Step 2 (Marked components and global positive-weight absorption).* First bound any single marked component $C$ with positive $\mathcal{F}_2$-weights temporarily removed (retaining $h^{-\varepsilon} \le 1$ on $\mathcal{F}_1$):
- If $|E_C| \ge 1$: pick a marked vertex $u \in \ell_0 \in \mathcal{F}_2$ and an incident edge $e_\ell = \{u, v\} \in E_C$ (so $a_\ell \notin \ell_0$ by (iii)), retain a spanning tree rooted at $u$, peel all other leaves ($\le 2 H^{-1 - \varepsilon}$ each), and apply (4.2):
  $$
  n^{-2} \sum_{u \in G_n \cap \ell_0} \frac{2n}{h(u - a_\ell)^{1 + \varepsilon}} \;\le\; \frac{2}{n} \sum_{u \in G_n \cap \ell_0} \frac{1}{h(u - a_\ell)} \;=\; O\bigl(n^{-1 + o(1)}\bigr).
  $$
- If $C = \{u\}$ lies on $\ge 2$ distinct lines $\ell_1, \ell_2 \in \mathcal{F}_2$: $|\ell_1 \cap \ell_2| \le 1$, giving $\le n^{-1}$.
- If $C = \{u\}$ lies on a single line $\ell_0 \in \mathcal{F}_2$: $|\ell_0|/n \le 2 h(\ell_0)^{-1}$.

Now assemble all components globally:
- *Case A:* At least one component is either a marked component with $|E_C| \ge 1$ or an isolated vertex on $\ge 2$ fixed lines. That component gives $O(n^{-1 + o(1)})$ before positive weights; every other component (retaining negative $\mathcal{F}_1$-weights) gives $O_{D, \varepsilon}(1)$ once positive weights are removed; and the global product of ALL positive weights is $\le n^{1/4}$ by (iv). Hence $\mathcal{G}_{\mathcal{T}}(A; \varepsilon) \le O_{D, \varepsilon}(n^{-3/4 + o(1)}) \le C_{D, \varepsilon} n^{-1/2}$.
- *Case B:* Every marked component is an isolated vertex on a unique line $\ell \in \mathcal{F}_2$. Grouping all $t_\ell \ge 1$ such vertices on the same $\ell \in \mathcal{F}_2$ multiplies $h(\ell)^{\theta_\ell^{(\varepsilon)}}$ once by $(|\ell|/n)^{t_\ell} \le (2/h(\ell))^{t_\ell}$, giving $2^{t_\ell} h(\ell)^{\theta_\ell^{(\varepsilon)} - t_\ell} \le 2^D H^{-(1 - \varepsilon)} \le 2^D H^{-\varepsilon}$. Every unmarked component gives $O_{D, \varepsilon}(H^{-\varepsilon} + n^{-1/2})$ by Step 1. Since $\mathcal{F} \neq \varnothing$, at least one component exists, proving Part 1.

**Proof of Part 2.** When $r = 0$, the empty set has normalized count $1$ by convention. For $r \ge 1$, form $G_{\mathrm{anc}} = (R, E_{\mathrm{anc}})$ with edge $e_\ell = R \cap \ell$ (labeled by $a_\ell \in A_{\mathrm{fix}}$) for each $\ell \in \mathcal{F}_{\mathrm{anc}}$, and call $v \in R$ *marked* if $v$ lies on some $\ell \in \mathcal{F}_{\mathrm{fix}}$. Bound each connected component $C = (V_C, E_C)$ independently (dropping extra incidences only increases the count):
- *Marked component:* Pick a spanning tree $T_C$ rooted at a marked vertex $u \in \ell_0 \in \mathcal{F}_{\mathrm{fix}}$. Choose $u \in \ell_0 \cap G_n$ ($|\ell_0|/n \le 2$), then traverse $T_C$ outward: from parent $p \in R$ along an edge with anchor $a \in A_{\mathrm{fix}}$ ($a \ne p$ since $A_{\mathrm{fix}} \cap R = \varnothing$), child $v$ lies on $\mathrm{line}(a, p) \in \mathcal{L}_{\mathrm{rem}}$, contributing $\le |\mathrm{line}(a, p)|/n \le 2$. Total: $\le 2^{|V_C|}$.
- *Unmarked single edge ($|V_C| = 2$):* $n^{-2} \sum_{h=1}^n O(h) (2n/h)^2 = O(1 + \ln n)$.
- *Unmarked component with $|V_C| \ge 3$:* Retain a spanning tree $T_C$ and peel leaves (each $\le 2$) down to a $3$-vertex cherry $v_2 - v_1 - v_3$ with anchors $a_1, a_2 \in A_{\mathrm{fix}}$. By Cauchy–Schwarz (valid even if $a_1 = a_2$ or if $A_{\mathrm{fix}}$ contains collinear triples!),
  $$
  n^{-3} \sum_{v_1 \in G_n \setminus \{a_1, a_2\}} \frac{2n}{h(v_1 - a_1)} \frac{2n}{h(v_1 - a_2)}
  \;\le\; \frac{4}{n} \left(\sum_{v \ne a_1} h(v - a_1)^{-2}\right)^{1/2} \left(\sum_{v \ne a_2} h(v - a_2)^{-2}\right)^{1/2}
  \;=\; O\left(\sum_{h=1}^n h^{-2}\right) \;=\; O(1).
  $$
Multiplying across all components of $G_{\mathrm{anc}}$ yields $N(\mathcal{T}_{\mathrm{gen}}; A_{\mathrm{fix}}) \le C_D (1 + \ln n)^r$.

**Proof of Part 3.** Fix $L \in E_H$ and choose which slot $r_0 \in R$ lies in $L$ ($\le D$ choices), belonging to component $C_0$ of $G_1$. Drop all negative weights ($\le 1$) and bound every other component $C \ne C_0$ unweighted by $O_D((1 + \ln n)^{|V_C|})$ via Part 2. For $C_0$ containing $r_0 \in L$:
- If $C_0 = \{r_0\}$ is an isolated marked vertex on $\ell_0 \in \mathcal{F}_2$: by Lemma 1(2), $|\ell_0 \cap L| \le 1$, contributing $n^{-1}$.
- If $|E_{C_0}| \ge 1$: retain a spanning tree rooted at $r_0 \in L$ and one incident edge $e_\ell = \{r_0, v\} \in E_{C_0}$ with anchor $a_\ell \in A$. By Lemma 1(2), $a_\ell \notin L$ (else $r_0, a_\ell \in \ell \cap L$, contradicting $|\ell \cap L| \le 1$). Peeling all other leaves ($\le 2$ each) and applying (4.3) gives
  $$
  n^{-2} \sum_{r_0 \in L} \frac{2n}{h(r_0 - a_\ell)} \;=\; O_H\bigl(n^{-1 + o(1)}\bigr).
  $$
Combining $C_0$ with the polylogarithmic factor $O_D((1 + \ln n)^D) = n^{o(1)}$ from all other components proves $\mathcal{G}_{\mathcal{T}}^{\mathrm{unw}}(A; L) = O_{D, H}(n^{-1 + o(1)})$. Finally, multiplying by the global positive-weight ceiling $n^{1/4}$ from (iv) proves $\mathcal{G}_{\mathcal{T}}(A; L, \varepsilon) = O_{D, H}(n^{-3/4 + o(1)})$. $\square$

---

## 5. Random-Greedy Torus Cap: Accepted-History Density, Localization, and Continuous Backward-Sweep Coupling

Fix $H \ge 1$ ($k_H = |\mathcal{D}_H| \ge 4$) and an intrinsic-time parameter $A > 0$. Define the smooth function $h(z) := (1 + z) e^{-z}$ on $[0, \infty)$ and the deterministic intrinsic-time map $\tau : [0, \infty) \to [0, \infty)$ solving the ordinary differential equation
$$
\tau'(t) \;=\; h\bigl(\tau(t)\bigr)^{k_H - 1}, \qquad \tau(0) = 0. \tag{5.1}
$$
Since $h(z) \in (0, 1]$ is strictly decreasing with $\int_0^\infty h(z)^{-(k_H - 1)}\, dz = \infty$, $\tau$ is a strictly increasing $C^\infty$ bijection from $[0, \infty)$ onto $[0, \infty)$ with $0 < \tau'(t) \le 1$. Let $T := T(A, k_H) := \tau^{-1}(A) = \int_0^A h(z)^{-(k_H - 1)}\, dz$, and define the asymptotic line density
$$
c(A) \;:=\; \mathbb{E}\bigl[\min(\mathrm{Pois}(A), 2)\bigr] \;=\; 2 - (2 + A) e^{-A} \;\longrightarrow\; 2 \qquad (A \to \infty). \tag{5.2}
$$

**Definition 5.1 (Continuous-Time Random-Greedy $E_H$-Torus-Cap).**
On prime $G_n$ ($n > 2 H^2$), let $\Pi$ be a homogeneous Poisson point process on $G_n \times [0, T]$ with rate $1/n$ per site (equivalently, each site $v \in G_n$ receives an independent rate-$1/n$ Poisson stream of arrival clocks, and its first arrival time $t_v^{\mathrm{first}} \sim \mathrm{Exp}(1/n)$ determines membership in $X$). Process arrivals of $\Pi$ in strictly increasing order of physical time $t \in [0, T]$: an arrival $(v, t)$ is *accepted* into $X$ if $v$ has not yet been accepted and every torus line $L \in E_H$ passing through $v$ currently contains fewer than $2$ accepted points. Let $X \subseteq G_n$ be the final accepted $E_H$-torus-cap at time $T$, and let $t_X = (t_v)_{v \in X} \in (0, T)^X$ record the physical acceptance times of its elements. (Almost surely all arrival times are distinct and strictly inside $(0, T)$.)

For any $E_H$-torus-cap $S \subseteq G_n$ and distinct physical times $t_S = (t_v)_{v \in S} \in (0, T)^S$, define the completion time of each torus line $L \in E_H$ by
$$
t_{\mathrm{full}}(L; S, t_S) \;:=\; \begin{cases} \max(t_u, t_v) & \text{if } S \cap L = \{u, v\} \text{ with } u \neq v, \\ T & \text{if } |S \cap L| \le 1. \end{cases}
$$
For every site $w \in G_n$, define its blocking time and its line-excluded (perpendicular) blocking time for any $L \in E_H$ containing $w$ by the exact algebraic minima
$$
t_{\mathrm{blk}}(w; S, t_S) \;:=\; \min_{L \in E_H :\, w \in L} t_{\mathrm{full}}(L; S, t_S),
\qquad
t_{\mathrm{blk}}^{(-L)}(w; S, t_S) \;:=\; \min_{L' \in E_H \setminus \{L\} :\, w \in L'} t_{\mathrm{full}}(L'; S, t_S), \tag{5.3}
$$
each taking values in $(0, T]$ (valid for all $w \in G_n$, including $w \in S$).

### 5.1 Exact Accepted-History Density and Continuous-Time Insertion Ratio

The next lemma records the exact continuous-time process likelihood of $(X, t_X)$ and the resulting Papangelou-type insertion ratio [15]. What makes this classical likelihood identity decisive for our all-degree barrier is that it compares $X$ containing $A \cup R$ directly to $X_0 = X \setminus R$ on the *same* accepted-history space, avoiding any multi-run deletion-stability comparison between two coupled greedy trajectories.

**Lemma 9 (Exact Accepted-History Density and Insertion-Ratio Identity).**
1. *(Exact joint density)* *With respect to counting measure on subsets $S \subseteq G_n$ times Lebesgue measure on $(0, T)^S$, the random accepted history $(X, t_X)$ has exact density (up to the null set of ties and arrivals at $T$)*
   $$
   p(S, t_S) \;=\; \mathbf{1}_{S \text{ is an } E_H\text{-torus-cap}} \cdot n^{-|S|} \exp\!\left(-\frac{1}{n} \sum_{v \in S} t_v - \frac{1}{n} \sum_{w \in G_n \setminus S} t_{\mathrm{blk}}(w; S, t_S)\right). \tag{5.4}
   $$
2. *(Exact insertion-ratio identity)* *Fix disjoint subsets $A, R \subseteq G_n$. For any bounded measurable function $F_{A; R}(S)$ that depends only on $S \setminus R$ and agrees with a function $F_A(S_0)$ whenever $R \cap S_0 = \varnothing$,*
   $$
   \mathbb{E}\bigl[\mathbf{1}_{A \cup R \subseteq X} F_{A; R}(X)\bigr] \;=\; \mathbb{E}\!\left[\mathbf{1}_{A \subseteq X} \mathbf{1}_{R \cap X = \varnothing} \frac{\widetilde{\rho}_R(X, t_X)}{n^{|R|}} F_A(X)\right], \tag{5.5}
   $$
   *where the exact insertion kernel $\widetilde{\rho}_R(X_0, t_{X_0})$ is set to $0$ unless $R \cap X_0 = \varnothing$ and $X_0 \cup R$ is an $E_H$-torus-cap, in which case*
   $$
   \widetilde{\rho}_R(X_0, t_{X_0}) \;:=\; \int_{[0, T]^R} \exp\!\left(\frac{1}{n}\sum_{r \in R} (T - t_r) + \frac{1}{n}\sum_{w \in G_n \setminus (X_0 \cup R)} \bigl(t_{\mathrm{blk}}(w; X_0, t_{X_0}) - t_{\mathrm{blk}}(w; X_0 \cup R, t_{X_0 \cup R})\bigr)\right) dt_R. \tag{5.6}
   $$
   *Moreover, $\widetilde{\rho}_R$ obeys the universal deterministic ceiling*
   $$
   0 \;\le\; \widetilde{\rho}_R(X_0, t_{X_0}) \;\le\; \Bigl(T e^{(k_H + 1/n) T}\Bigr)^{|R|}. \tag{5.7}
   $$

*Proof.* (1) Fix an $E_H$-torus-cap $S$ and distinct times $t_S \in (0, T)^S$. Because the greedy rule depends only on each site's first arrival time $t_v^{\mathrm{first}} \sim \mathrm{Exp}(1/n)$, the event $\{X = S,\ t_X \in dt_S\}$ occurs iff: (i) every $v \in S$ has its first arrival in $dt_v$ (joint density $\prod_{v \in S} \frac{1}{n} e^{-t_v/n}\, dt_v$, with no factorial since coordinates are labeled by sites $v \in S$); and (ii) every $w \in G_n \setminus S$ has no arrival strictly before $t_{\mathrm{blk}}(w; S, t_S)$ (independent survival probabilities $\prod_{w \notin S} e^{-t_{\mathrm{blk}}(w; S, t_S)/n}$), since an arrival at $w$ before $t_{\mathrm{blk}}(w; S, t_S)$ would be accepted while an arrival after $t_{\mathrm{blk}}(w; S, t_S)$ is blocked. Multiplying yields (5.4).

(2) For fixed disjoint $A, R$, the map $(S, t_S) \mapsto (S \setminus R, t_{S \setminus R}, t_R)$ is a measure-preserving bijection from $\{S \supseteq A \cup R\} \times (0, T)^S$ onto $\{(S_0, t_{S_0}) : A \subseteq S_0,\, R \cap S_0 = \varnothing,\, S_0 \cup R \text{ cap}\} \times (0, T)^R$. Whenever $X_0 \cup R$ is an $E_H$-torus-cap with $R \cap X_0 = \varnothing$, no line through any $r \in R$ contains two points of $X_0$, so $t_{\mathrm{blk}}(r; X_0, t_{X_0}) = T$ for every $r \in R$. Taking the ratio $p(X_0 \cup R, (t_{X_0}, t_R)) / p(X_0, t_{X_0})$ gives
$$
\frac{p(X_0 \cup R, (t_{X_0}, t_R))}{p(X_0, t_{X_0})} = n^{-|R|} \exp\!\left(\frac{1}{n}\sum_{r \in R} (T - t_r) + \frac{1}{n}\sum_{w \notin X_0 \cup R} \bigl(t_{\mathrm{blk}}(w; X_0, t_{X_0}) - t_{\mathrm{blk}}(w; X_0 \cup R, t_{X_0 \cup R})\bigr)\right).
$$
Since $F_{A; R}(X_0 \cup R) = F_{A; R}(X_0) = F_A(X_0)$, integrating over $t_R \in (0, T)^R$ proves (5.5)–(5.6). Finally, inserting $R$ can decrease $t_{\mathrm{blk}}(w)$ only for sites $w$ lying on the at most $|R| k_H$ torus lines meeting $R$ (at most $|R| k_H n$ sites, each decreasing by at most $T$), while $\frac{1}{n}\sum_{r \in R}(T - t_r) \le |R| T / n$, proving (5.7). $\square$

Applying (5.5) to $F_{A; R}(X) := \mathbb{E}_\xi[((\partial_A f(X \circ \xi))|_{Y_R = 0})^2 \mid X]$ (which depends only on $X \setminus R$ and equals $F_A(X_0) = \mathbb{E}_\xi[(\partial_A f(X_0 \circ \xi))^2 \mid X_0]$ whenever $R \cap X_0 = \varnothing$) and retaining the exact thinning factors $q^{|A| + |R|}$ gives
$$
\mathbb{E}\Bigl[Y_{A \cup R} \bigl((\partial_A f(Y))|_{Y_R = 0}\bigr)^2\Bigr] \;=\; q^{|R|} \, \mathbb{E}\!\left[q^{|A|} \mathbf{1}_{A \subseteq X} \mathbf{1}_{R \cap X = \varnothing} \frac{\widetilde{\rho}_R(X, t_X)}{n^{|R|}} F_A(X)\right]. \tag{5.8}
$$

### 5.2 Deterministic 1-Neighborhood Localization via Perpendicular Line Profiles

For every torus line $L \in E_H$ and $t \in [0, T]$, define the *perpendicular line profile*
$$
\Psi_L^\perp(t; X, t_X) \;:=\; \frac{1}{n} \sum_{w \in L} \bigl(t_{\mathrm{blk}}^{(-L)}(w; X, t_X) - t\bigr)_+, \tag{5.9}
$$
and the uniform profile-concentration event
$$
\mathcal{E}_\Psi \;:=\; \left\{\forall L \in E_H,\ \forall t \in [0, T] :\quad \Psi_L^\perp(t; X, t_X) \;\le\; A - \tau(t) + \frac{1}{k_H}\right\}. \tag{5.10}
$$

For any root set $R \subseteq G_n$ ($|R| \le D$) that contains no $E_H$-triple, let $\mathcal{L}_0(R) := \{L \in E_H : L \cap R \ne \varnothing\}$ ($|\mathcal{L}_0(R)| \le |R| k_H$). Partition $\mathcal{L}_0(R) = \mathcal{L}_{\mathrm{ext}}(R) \sqcup \mathcal{L}_{\mathrm{int}}(R)$, where $\mathcal{L}_{\mathrm{ext}}(R) := \{L \in \mathcal{L}_0(R) : |L \cap R| = 1\}$ (external lines, each meeting a unique root $r_L \in R$) and $\mathcal{L}_{\mathrm{int}}(R) := \{L \in \mathcal{L}_0(R) : |L \cap R| = 2\}$ (internal lines, each meeting an edge $e_L = \{r_L, r'_L\} \subseteq R$ of the internal torus-line graph $F_R := (R, E_R)$). Define the *localized insertion kernel* $\widehat{\rho}_R(X_0, t_{X_0})$ (zero unless $R \cap X_0 = \varnothing$ and $X_0 \cup R$ is an $E_H$-torus-cap) by
$$
\widehat{\rho}_R(X_0, t_{X_0}) \;:=\; \int_{[0, A]^R} \left(\prod_{r \in R} h(z_r)^{-(k_H - 1)}\right) \left(\prod_{\substack{L \in \mathcal{L}_{\mathrm{ext}}(R) \\ |X_0 \cap L| = 1}} e^{A - \max(\tau(t_{u_L}),\, z_{r_L})}\right) \left(\prod_{L \in \mathcal{L}_{\mathrm{int}}(R)} e^{A - \max(z_{r_L},\, z_{r'_L})}\right) dz_R, \tag{5.11}
$$
where $u_L$ denotes the unique site in $X_0 \cap L$ when $|X_0 \cap L| = 1$ (notice its physical acceptance time $t_{u_L}$ is explicitly transformed to intrinsic time $\tau(t_{u_L})$!), and where $X_0 \cup R$ being a cap forces $|X_0 \cap L| \le 1$ for every $L \in \mathcal{L}_{\mathrm{ext}}(R)$ and $|X_0 \cap L| = 0$ for every $L \in \mathcal{L}_{\mathrm{int}}(R)$. Crucially, $\mathbf{1}_{R \cap X_0 = \varnothing} \widehat{\rho}_R(X_0, t_{X_0})$ depends **exclusively** on the accepted histories $(X_0 \cap L, t_{X_0 \cap L})$ of the lines $L \in \mathcal{L}_0(R)$ incident to $R$.

**Lemma 10 (Deterministic 1-Neighborhood Localization and Ceiling).**
*Assume prime $n \ge \max(2 H^2 + 1, T)$. For every $R \subseteq G_n$ ($|R| \le D$) with no $E_H$-triple:*
1. *(Deterministic localization on $\mathcal{E}_\Psi$)* *For every accepted history $(X_0, t_{X_0}) \in \mathcal{E}_\Psi$,*
   $$
   \widetilde{\rho}_R(X_0, t_{X_0}) \;\le\; e^{2 |R|} \, \widehat{\rho}_R(X_0, t_{X_0}). \tag{5.12}
   $$
2. *(Deterministic ceiling for $\widehat{\rho}_R$)* *For every accepted history $(X_0, t_{X_0})$ (even outside $\mathcal{E}_\Psi$),*
   $$
   0 \;\le\; \widehat{\rho}_R(X_0, t_{X_0}) \;\le\; A^{|R|} e^{|R| k_H A}. \tag{5.13}
   $$

*Proof.* (1) Suppose $R \cap X_0 = \varnothing$ and $X_0 \cup R$ is an $E_H$-torus-cap (otherwise both sides vanish). Fix any insertion times $t_R \in (0, T)^R$, and let $\mathcal{L}_{\mathrm{new}} \subseteq \mathcal{L}_0(R)$ denote the set of torus lines that become newly full in $X_0 \cup R$: specifically, each $L \in \mathcal{L}_{\mathrm{ext}}(R)$ with $|X_0 \cap L| = 1$ (completion time $t_L^{\mathrm{new}} = \max(t_{u_L}, t_{r_L})$) and each $L \in \mathcal{L}_{\mathrm{int}}(R)$ (which has $|X_0 \cap L| = 0$ and completion time $t_L^{\mathrm{new}} = \max(t_{r_L}, t_{r'_L})$). For every site $w \in G_n \setminus (X_0 \cup R)$:
- Every line $L \in \mathcal{L}_{\mathrm{new}}$ through $w$ had $|X_0 \cap L| \le 1$, so $t_{\mathrm{full}}(L; X_0, t_{X_0}) = T$ and therefore $t_{\mathrm{blk}}(w; X_0, t_{X_0}) = t_{\mathrm{blk}}^{(-L)}(w; X_0, t_{X_0})$ (even if multiple newly full lines meet at $w$).
- Moreover, $t_{\mathrm{blk}}(w; X_0 \cup R, t_{X_0 \cup R}) = \min\bigl\{t_{\mathrm{blk}}(w; X_0, t_{X_0}),\ \min_{L \in \mathcal{L}_{\mathrm{new}} :\, w \in L} t_L^{\mathrm{new}}\bigr\}$, so
  $$
  t_{\mathrm{blk}}(w; X_0, t_{X_0}) - t_{\mathrm{blk}}(w; X_0 \cup R, t_{X_0 \cup R}) \;=\; \max_{L \in \mathcal{L}_{\mathrm{new}} :\, w \in L} \bigl(t_{\mathrm{blk}}^{(-L)}(w; X_0, t_{X_0}) - t_L^{\mathrm{new}}\bigr)_+ \;\le\; \sum_{L \in \mathcal{L}_{\mathrm{new}} :\, w \in L} \bigl(t_{\mathrm{blk}}^{(-L)}(w; X_0, t_{X_0}) - t_L^{\mathrm{new}}\bigr)_+.
  $$
Summing over $w \in G_n \setminus (X_0 \cup R)$ and extending each nonnegative line sum to all $w \in L$ (using (5.3) for $w \in X_0 \cup R$) gives the deterministic inequality
$$
\frac{1}{n} \sum_{w \in G_n \setminus (X_0 \cup R)} \bigl(t_{\mathrm{blk}}(w; X_0, t_{X_0}) - t_{\mathrm{blk}}(w; X_0 \cup R, t_{X_0 \cup R})\bigr) \;\le\; \sum_{L \in \mathcal{L}_{\mathrm{new}}} \Psi_L^\perp(t_L^{\mathrm{new}}; X_0, t_{X_0}). \tag{5.14}
$$
On $\mathcal{E}_\Psi$, each of the $|\mathcal{L}_{\mathrm{new}}| \le |R| k_H$ terms satisfies $\Psi_L^\perp(t_L^{\mathrm{new}}) \le A - \tau(t_L^{\mathrm{new}}) + 1/k_H$, contributing total slack at most $|R| k_H \cdot (1/k_H) = |R|$, while the root term in (5.6) satisfies $\frac{1}{n}\sum_{r \in R}(T - t_r) \le |R| T / n \le |R|$ (for $n \ge T$). Substituting $z_r = \tau(t_r)$ (with strictly increasing $\tau$, so $\tau(\max(a, b)) = \max(\tau(a), \tau(b))$ and Jacobian $dt_r = h(z_r)^{-(k_H - 1)}\, dz_r$ by (5.1)) proves (5.12).

(2) In the integrand of (5.11), bound each internal-line factor by $e^{A - \max(z_r, z_{r'})} \le e^{A - z_r} e^{A - z_{r'}}$ (charging it to both incident roots), bound each external singleton factor by $e^{A - \max(\tau(t_{u_L}), z_r)} \le e^{A - z_r}$, and pad any remaining empty external line slots by $e^{A - z_r} \ge 1$. Each root $r \in R$ has $k_H$ incident line slots, so its combined factor is at most
$$
h(z_r)^{-(k_H - 1)} e^{k_H (A - z_r)} \;=\; \frac{e^{(k_H - 1) z_r}}{(1 + z_r)^{k_H - 1}} e^{k_H A - k_H z_r} \;=\; \frac{e^{k_H A - z_r}}{(1 + z_r)^{k_H - 1}} \;\le\; e^{k_H A}.
$$
Integrating over $[0, A]^R$ yields $\widehat{\rho}_R \le A^{|R|} e^{|R| k_H A}$. $\square$

### 5.3 Limiting Recursive Poisson Tree and Continuous Backward-Sweep Adaptive Coupling

We now couple the finite-grid process $\Pi$ unconditionally to an ideal recursive Poisson tree of lines $\mathcal{T}_{\mathrm{ideal}}(m_0, T)$ by sweeping physical time strictly **backward** from $s = T$ down to $s = 0$.

**Definition 5.2 (Limiting Recursive Poisson Tree $\mathcal{T}_{\mathrm{ideal}}(m_0, T)$).**
Fix $m_0 \ge 1$ and $T > 0$, and set $b := k_H - 1 \ge 3$. Index potential abstract tree lines in advance by the countable Ulam–Harris tree $\mathbb{U}$: root labels $1, \dots, m_0$, and for each $\alpha \in \mathbb{U}$ the $b$ child lines spawned by the $r$-th candidate arrival on $\alpha$ (counting backward from $\alpha$'s birth time) are labeled $(\alpha, r, 1), \dots, (\alpha, r, b)$. Working in forward elapsed time $u = T - s \in [0, T]$:
- At $u = 0$ ($s = T$), the active set is $\mathcal{A}_{\mathrm{ideal}}(0) = \{1, \dots, m_0\}$, each with birth time $t_{\mathrm{birth}}(\alpha) = T$.
- Independently across $\alpha \in \mathbb{U}$, each active line experiences candidate arrivals at rate $1$; whenever an arrival occurs on $\alpha \in \mathcal{A}_{\mathrm{ideal}}(u^-)$ at physical time $s = T - u$, record $(\alpha, s)$ and activate its $b$ fresh child lines with birth time $s$ (active strictly on physical times $[0, s)$).

*Nonexplosion, Exact Branching MGF, and Non-Circular Intrinsic-Time Law:* Let $N_{\mathrm{ideal}}(u)$ be the total number of candidate arrivals recorded during elapsed time $[0, u]$. It is a pure-birth jump process with transition rate $m_0 + b j$ in state $j$. Stopping at level $M$ ($\tau_M := \inf\{u \ge 0 : N_{\mathrm{ideal}}(u) \ge M\}$) yields $\mathbb{E}[N_{\mathrm{ideal}}(u \wedge \tau_M)] \le m_0 u + b \int_0^u \mathbb{E}[N_{\mathrm{ideal}}(r \wedge \tau_M)]\, dr$; Grönwall's inequality gives $\mathbb{E}[N_{\mathrm{ideal}}(u \wedge \tau_M)] \le \frac{m_0}{b}(e^{bu} - 1)$ uniformly in $M$, proving nonexplosion ($N_{\mathrm{ideal}}(T) < \infty$ a.s.). For $m_0 = 1$, the generating function $G(u, z) := \mathbb{E}[z^{N_1(u)}]$ solves the backward Kolmogorov equation $\partial_u G = -G + z G^{b+1}$ with $G(0, z) = 1$; substituting $W := G^{-b}$ yields the linear ODE $\partial_u W = b(W - z)$ ($W(0, z) = 1$) with exact solution
$$
G(u, z) \;=\; \Bigl(1 - (z - 1)\bigl(e^{bu} - 1\bigr)\Bigr)^{-1/b} \qquad \left(1 \le z < 1 + (e^{bu} - 1)^{-1}\right). \tag{5.15}
$$
In particular, differentiating twice at $z = 1$ gives finite second moments uniformly on $[0, T]$:
$$
\mathbb{E}[N_1(u)] = \frac{e^{bu} - 1}{b}, \qquad \mathbb{E}\bigl[N_1(u)(N_1(u) - 1)\bigr] = \frac{1 + b}{b^2} (e^{bu} - 1)^2, \qquad \sup_{u \in [0, T]} \mathbb{E}\bigl[N_{\mathrm{ideal}}(u)^2\bigr] < \infty. \tag{5.16}
$$
Because $N_{\mathrm{ideal}}(T) < \infty$ a.s., the finite revealed forest is evaluated **forward in physical time** from $0$ to $T$: a candidate $(\alpha, s)$ is *retained* iff all $b$ of its child lines have $< 2$ accepted candidates strictly in $[0, s)$, and each line accepts its first two retained candidates in $[0, t_{\mathrm{birth}}(\alpha))$. To identify the root-line law without circularity, let $Q(s)$ denote the probability that a single recursive root line has $< 2$ accepted candidates strictly before time $s \in [0, T]$. By independence of the $b = k_H - 1$ child trees, the retained candidates on a root line form an inhomogeneous Poisson process of intensity $Q(s)^{k_H - 1}$. Setting $a(s) := \int_0^s Q(t)^{k_H - 1}\, dt$ therefore yields $Q(s) = \mathbb{P}(\mathrm{Pois}(a(s)) \le 1) = (1 + a(s)) e^{-a(s)} = h(a(s))$, so $a'(s) = h(a(s))^{k_H - 1}$ with $a(0) = 0$. By uniqueness of the smooth ODE (5.1), $a \equiv \tau$. Hence in intrinsic time $z = \tau(s)$, the $m_0$ root lines independently retain candidates as rate-$1$ Poisson processes on $[0, A]$ (accepting their first two), giving
$$
\mathbb{P}_{\mathrm{ideal}}(R_L = 0) = e^{-A}, \qquad \mathbb{P}_{\mathrm{ideal}}(R_L = 1,\ z_{u_L} \in dz) = e^{-A}\, dz, \qquad \mathbb{P}_{\mathrm{ideal}}(t_{\mathrm{full}}(L) > s) = h(\tau(s)) \ \ (s \in [0, T)). \tag{5.17}
$$

**Lemma 11 (Continuous Backward-Sweep Adaptive Coupling to $\mathcal{T}_{\mathrm{ideal}}$).**
*Let $n > 2 H^2$ be prime, $\mathcal{L}_0 \subseteq E_H$ any nonempty set of $m_0 = |\mathcal{L}_0|$ distinct torus lines, and $R_{\mathrm{forb}} \subseteq G_n$ any finite set of forbidden sites. There exists an unconditional coupling between the finite-grid Poisson clock process $\Pi$ on $G_n \times [0, T]$ and $\mathcal{T}_{\mathrm{ideal}}(m_0, T)$ (with roots indexed bijectively by $\mathcal{L}_0$), together with a collision event $\mathcal{C}_{\mathrm{coll}}$, such that:*
1. *On $\mathcal{C}_{\mathrm{coll}}^c$, no arrival of $\Pi$ occurs on $R_{\mathrm{forb}} \times [0, T]$ (hence $R_{\mathrm{forb}} \cap X = \varnothing$), and for every root line $L \in \mathcal{L}_0$, the finite-grid accepted set and arrival times $(X \cap L, \{t_v : v \in X \cap L\})$ match the accepted arrival times of the corresponding root line in $\mathcal{T}_{\mathrm{ideal}}(m_0, T)$ identically.*
2. *$\mathbb{P}(\mathcal{C}_{\mathrm{coll}}) \le C(m_0, |R_{\mathrm{forb}}|, H, T) / n$.*

*Proof.* Let $\Pi$ be the exact rate-$1/n$ Poisson clock process on $G_n \times [0, T]$, and independently let $\{\Xi_\alpha\}_{\alpha \in \mathbb{U}}$ be i.i.d. homogeneous rate-$1$ Poisson point processes on $[0, T] \times [0, 1]$. Work in forward elapsed time $u = T - s \in [0, T]$ with the usual completed, right-continuous filtration $\mathcal{G}_u$ generated by $\Pi|_{G_n \times [T - u, T]}$ and $\{\Xi_\alpha|_{[T - u, T] \times [0, 1]}\}_{\alpha \in \mathbb{U}}$. Conditioned on $\mathcal{G}_u$, the processes $\Pi|_{G_n \times [0, T - u)}$ and $\{\Xi_\alpha|_{[0, T - u) \times [0, 1]}\}$ are completely uninspected and retain their exact unconditional Poisson laws.

Construct a càdlàg $\mathcal{G}_u$-adapted state $(\mathcal{A}(u), \iota_u, \mathcal{V}_{\mathrm{arr}}(u), \mathrm{COLL}_u)$ initialized at $u = 0$ by $\mathcal{A}(0) = \{1, \dots, m_0\}$, $\iota_0 : \{1, \dots, m_0\} \xrightarrow{\sim} \mathcal{L}_0$, $\mathcal{V}_{\mathrm{arr}}(0) = \varnothing$, and $\mathrm{COLL}_0 = 0$, where $\mathcal{V}_{\mathrm{arr}}(u) \subseteq G_n$ denotes **the set of sites of the clean real arrivals recorded by Case 1 below before collision** (NOT all arrivals of $\Pi$ on $G_n \times [T - u, T]$), and $\tau_{\mathrm{coll}} := \inf\{u \in [0, T] : \mathrm{COLL}_u = 1\}$. Let $\mathcal{E}(u) := \iota_u(\mathcal{A}(u))$. While $\mathrm{COLL}_{u^-} = 0$ ($\iota_{u^-}$ strictly injective), define for each $L \in \mathcal{E}(u^-)$ the $\mathcal{G}_{u^-}$-measurable forbidden/shared set and private set:
$$
B_{u^-}(L) := \bigl(L \cap (R_{\mathrm{forb}} \cup \mathcal{V}_{\mathrm{arr}}(u^-))\bigr) \cup \bigcup_{L' \in \mathcal{E}(u^-) \setminus \{L\}} (L \cap L'), \qquad P_{u^-}(L) := L \setminus B_{u^-}(L),
$$
and $B_{u^-}^{\mathrm{all}} := R_{\mathrm{forb}} \cup \mathcal{V}_{\mathrm{arr}}(u^-) \cup \bigcup_{L \neq L' \in \mathcal{E}(u^-)} (L \cap L')$. Notice that $\{P_{u^-}(L) : L \in \mathcal{E}(u^-)\}$ are pairwise disjoint subsets of $G_n \setminus B_{u^-}^{\mathrm{all}}$, and since $|L \cap L'| \le 1$, with $j := |\mathcal{V}_{\mathrm{arr}}(u^-)|$ and $m := |\mathcal{E}(u^-)|$ we have $|B_{u^-}(L)| \le |R_{\mathrm{forb}}| + j + m - 1$ and $|B_{u^-}^{\mathrm{all}}| \le |R_{\mathrm{forb}}| + j + \binom{m}{2}$.

*Jump rules (localized at any fixed count $M$ of ideal arrivals, so only finitely many labels are active):*
- **While $\mathrm{COLL}_{u^-} = 0$:**
  - *Case 1 (Clean real arrival):* When $(v, T - u) \in \Pi$ occurs with $v \in P_{u^-}(L)$ for the unique $L = \iota_{u^-}(\alpha)$, record ideal arrival $(\alpha, T - u)$, update $\mathcal{V}_{\mathrm{arr}}(u) := \mathcal{V}_{\mathrm{arr}}(u^-) \cup \{v\}$, and spawn the $b = k_H - 1$ child abstract lines $\beta_1, \dots, \beta_b$ of $\alpha$ with birth time $T - u$, setting $\iota_u(\beta_i) := L_i$ where $L_1, \dots, L_b \in E_H \setminus \{L\}$ are the $b$ other torus lines through $v$. Because $v \in P_{u^-}(L) = L \setminus B_{u^-}(L)$, **none** of $L_1, \dots, L_b$ can already lie in $\mathcal{E}(u^-)$ (else $v \in L \cap L_i \subseteq B_{u^-}(L)$), and $L_1, \dots, L_b$ are pairwise distinct, preserving strict injectivity of $\iota_u$.
  - *Case 2 (Real collision arrival):* When $(v, T - u) \in \Pi$ occurs with $v \in B_{u^-}^{\mathrm{all}}$, set $\mathrm{COLL}_u := 1$.
  - *Case 3 (Phantom arrival):* When $(T - u, y) \in \Xi_\alpha$ occurs with $\alpha \in \mathcal{A}(u^-)$ and $y < |B_{u^-}(\iota_{u^-}(\alpha))|/n$, set $\mathrm{COLL}_u := 1$ and record ideal arrival $(\alpha, T - u)$ (spawning its $b$ ideal children into $\mathcal{A}(u)$).
- **After $\mathrm{COLL}_{u^-} = 1$ ($u > \tau_{\mathrm{coll}}$):** Each active ideal line $\alpha \in \mathcal{A}(u^-)$ continues using all points of $\Xi_\alpha$ on $[0, T - u) \times [0, 1]$ (spawning its ideal children), while $\Pi$ continues undisturbed.

*Exact Marginals via Predictable Intensities:* The finite-grid process $\Pi$ is unaltered, so $(X, t_X)$ has its exact law. Relative to the common filtration $\mathcal{G}_u$, every active ideal label $\alpha \in \mathcal{A}(u^-)$ has $\mathcal{G}_u$-predictable arrival intensity
$$
\mathbf{1}_{u \le \tau_{\mathrm{coll}}} \left(\frac{|P_{u^-}(L)|}{n} + \frac{|B_{u^-}(L)|}{n}\right) + \mathbf{1}_{u > \tau_{\mathrm{coll}}} \cdot 1 \;=\; 1,
$$
distinct ideal labels have no simultaneous jumps (pairwise disjointness of $P_{u^-}(L)$ and independence of continuous-time $\Pi$ and $\{\Xi_\alpha\}$), and every ideal arrival activates its prescribed $b$ fresh children. Projecting onto the ideal history preserves these unit intensities, so the coupled ideal forest has the exact same generator as $\mathcal{T}_{\mathrm{ideal}}(m_0, T)$; nonexplosion implies uniqueness of the jump-process law, establishing the exact unconditional ideal marginal (including independence of the $m_0$ root trees).

*Exact Agreement on $\mathcal{C}_{\mathrm{coll}}^c := \{\tau_{\mathrm{coll}} > T\}$:* Suppose $\mathrm{COLL}_T = 0$. Then no arrival of $\Pi$ occurred on $R_{\mathrm{forb}} \times [0, T]$ (giving $R_{\mathrm{forb}} \cap X = \varnothing$), no phantom arrival occurred, and $\iota_T : \mathcal{A}(T) \to E_H$ is injective. For every active line $\alpha \in \mathcal{A}(T)$ with $L = \iota_T(\alpha)$ and birth time $t_{\mathrm{birth}}(\alpha)$, every ideal arrival on $\alpha$ in $[0, t_{\mathrm{birth}}(\alpha))$ came from Case 1 and is therefore a real arrival of $\Pi$ on $L \times [0, t_{\mathrm{birth}}(\alpha))$. Conversely, if $(w, s) \in \Pi$ has $w \in L$ and $s < t_{\mathrm{birth}}(\alpha)$, then at $u = T - s > T - t_{\mathrm{birth}}(\alpha)$ we already have $L \in \mathcal{E}(u^-)$; since Case 2 never occurred, $w \notin B_{u^-}^{\mathrm{all}} \supseteq B_{u^-}(L)$, hence $w \in P_{u^-}(L)$ and $(w, s)$ triggered Case 1 on $\alpha$. (Notice that any attachment arrival $(v, s')$ lies at the excluded endpoint $s' = t_{\mathrm{birth}}(\beta_i) \notin [0, s')$, any earlier-observed arrival in the backward sweep has physical time $s'' > s'$ and cannot lie in $[0, s')$, and any earlier arrival at a recorded site $v \in \mathcal{V}_{\mathrm{arr}}(u^-) \subseteq B_{u^-}^{\mathrm{all}}$ at physical time $< s'$ would have triggered Case 2, while any later arrival of $\Pi$ at $v$ at physical time $> s'$ lies strictly in the future of $s'$ and cannot affect the forward acceptance decision at $s'$.) Strong induction forward in physical time over the finitely many arrivals $0 < s_1 < \dots < s_r < T$ of $\mathcal{T}_{\mathrm{ideal}}$ then shows that every recorded candidate has the exact same acceptance decision in $X$ and in $\mathcal{T}_{\mathrm{ideal}}$ (since all arrivals on its parent line and its $b$ child lines strictly before $s_i$ coincide identically). Thus every root line $L \in \mathcal{L}_0$ (which has $t_{\mathrm{birth}} = T$) matches $\mathcal{T}_{\mathrm{ideal}}$ identically.

*Quantitative $O(1/n)$ Collision Bound:* Before $\tau_{\mathrm{coll}}$, we have $j = |\mathcal{V}_{\mathrm{arr}}(u^-)| \le N_{\mathrm{ideal}}(u^-)$ and $m = |\mathcal{E}(u^-)| \le m_0 + b N_{\mathrm{ideal}}(u^-)$. Hence the $\mathcal{G}_u$-predictable hazard rate of a collision (Case 2 or Case 3) satisfies
$$
\lambda_{\mathrm{coll}}(u^-) \;=\; \frac{|B_{u^-}^{\mathrm{all}}|}{n} + \sum_{L \in \mathcal{E}(u^-)} \frac{|B_{u^-}(L)|}{n} \;\le\; \frac{2\bigl(|R_{\mathrm{forb}}| + m_0 + k_H N_{\mathrm{ideal}}(u^-)\bigr)^2}{n}.
$$
Stopping at $\tau_M := \inf\{u \ge 0 : N_{\mathrm{ideal}}(u) \ge M\}$ and applying the compensator identity gives
$$
\mathbb{P}(\tau_{\mathrm{coll}} \le T \wedge \tau_M) \;=\; \mathbb{E}\!\left[\int_0^{T \wedge \tau_M \wedge \tau_{\mathrm{coll}}} \lambda_{\mathrm{coll}}(u^-)\, du\right] \;\le\; \frac{2}{n} \int_0^T \mathbb{E}\bigl[(|R_{\mathrm{forb}}| + m_0 + k_H N_{\mathrm{ideal}}(u))^2\bigr]\, du.
$$
Letting $M \to \infty$ (using nonexplosion $\tau_M \to \infty$ a.s., monotone convergence, and the finite second moment (5.16)) proves $\mathbb{P}(\mathcal{C}_{\mathrm{coll}}) \le C(m_0, |R_{\mathrm{forb}}|, H, T) / n$. $\square$

### 5.4 Immediate Corollaries: $H$-Independent Leading Root Moments, Profile Mean, and Global Density

For any root set $R$ ($|R| \le D$) with no $E_H$-triple and internal torus-line graph $F_R = (R, E_R)$, define the **direction-count-independent limiting tree integral**
$$
W_{F_R}(A) \;:=\; \int_{[0, A]^R} \left(\prod_{r \in R} h(z_r)^{1 - \deg_{F_R}(r)}\right) \left(\prod_{\{r, r'\} \in E_R} e^{-\max(z_r, z_{r'})}\right) dz_R. \tag{5.18}
$$

**Corollary 11.1 (Exact Mean Convergence and $H$-Independent Leading Root Ceiling).**
*For every prime $n > 2 H^2$:*
1. *(Localized root multiplier)* *Uniformly over all $R \subseteq G_n$ ($1 \le |R| \le D$) with no $E_H$-triple,*
   $$
   \Bigl|\mathbb{E}\bigl[\mathbf{1}_{R \cap X = \varnothing} \widehat{\rho}_R(X, t_X)\bigr] - W_{F_R}(A)\Bigr| \;=\; O_{D, H, T}(n^{-1}),
   $$
   *and $W_{F_R}(A)$ satisfies the **$H$-independent** universal bound*
   $$
   W_{F_R}(A) \;\le\; C_{\mathrm{root}}(D, A) \;:=\; \max_{1 \le s \le D} A^s \, h(A)^{-s(s - 2)_+}. \tag{5.19}
   $$
2. *(Perpendicular profile mean)* *Uniformly over all $L \in E_H$ and $t \in [0, T]$,*
   $$
   \Bigl|\mathbb{E}\bigl[\Psi_L^\perp(t; X, t_X)\bigr] - \bigl(A - \tau(t)\bigr)\Bigr| \;=\; O_{H, T}(n^{-1}).
   $$
3. *(Global density)*
   $$
   \left|\frac{\mathbb{E}[|X|]}{n} - c(A)\right| \;=\; O_{H, T}(n^{-1}).
   $$

*Proof.* (1) Apply Lemma 11 with $\mathcal{L}_0 = \mathcal{L}_0(R)$ ($m_0 \le |R| k_H$) and $R_{\mathrm{forb}} = R$. Under the ideal product law (5.17):
- Each external line $L \in \mathcal{L}_{\mathrm{ext}}(R)$ incident to $r \in R$ contributes expectation
  $$
  e^{-A} \cdot 1 + \int_0^A e^{-A} e^{A - \max(z_u, z_r)}\, dz_u \;=\; e^{-A} + z_r e^{-z_r} + (e^{-z_r} - e^{-A}) \;=\; (1 + z_r) e^{-z_r} \;=\; h(z_r).
  $$
  Because $r$ has $k_H - \deg_{F_R}(r)$ external lines, multiplying by the Jacobian $h(z_r)^{-(k_H - 1)}$ cancels $k_H$ **identically**:
  $$
  h(z_r)^{k_H - \deg_{F_R}(r)} \cdot h(z_r)^{-(k_H - 1)} \;=\; h(z_r)^{1 - \deg_{F_R}(r)}.
  $$
- Each internal line $e = \{r, r'\} \in E_R$ must be empty in $X_0$ (probability $e^{-A}$) and contributes $e^{A - \max(z_r, z_{r'})}$, giving product $e^{-\max(z_r, z_{r'})}$.
Integrating over $[0, A]^R$ yields $\mathbb{E}_{\mathrm{ideal}}[\widehat{\rho}_R] = W_{F_R}(A)$, and (5.13) multiplies $\mathbb{P}(\mathcal{C}_{\mathrm{coll}})$ by $A^{|R|} e^{|R| k_H A} = O_{D, H, T}(1)$. Since $\deg_{F_R}(r) \le |R| - 1$, $h(z_r) \in [h(A), 1]$, and $e^{-\max(z_r, z_{r'})} \le 1$, we obtain $W_{F_R}(A) \le A^{|R|} h(A)^{-|R|(|R|-2)_+} \le C_{\mathrm{root}}(D, A)$ (independent of $H$).

(2) By translation invariance of $\mathbb{T}_n^2$ along $L \in E_H$, $\mathbb{E}[\Psi_L^\perp(t)] = \mathbb{E}[(t_{\mathrm{blk}}^{(-L)}(w_0; X, t_X) - t)_+]$ for any fixed $w_0 \in L$. Apply Lemma 11 with $\mathcal{L}_0 = \{L' \in E_H \setminus \{L\} : w_0 \in L'\}$ ($m_0 = k_H - 1$) and $R_{\mathrm{forb}} = \{w_0\}$. On $\mathcal{C}_{\mathrm{coll}}^c$, $t_{\mathrm{blk}}^{(-L)}(w_0)$ equals the minimum completion time of $k_H - 1$ independent ideal lines, whose survival function for $s \in [0, T)$ is $h(\tau(s))^{k_H - 1} = \tau'(s)$ (with a point mass at $s = T$), yielding ideal expectation $\int_t^T \tau'(s)\, ds = A - \tau(t)$. Since $(t_{\mathrm{blk}}^{(-L)}(w_0) - t)_+ \in [0, T]$, the error is at most $T \, \mathbb{P}(\mathcal{C}_{\mathrm{coll}}) = O_{H, T}(n^{-1})$.

(3) Fix one torus line $L \in E_H$. By translation invariance across its $n$ parallel translates, $\mathbb{E}[|X|]/n = \mathbb{E}[|X \cap L|]$. Apply Lemma 11 with $\mathcal{L}_0 = \{L\}$ ($m_0 = 1$) and $R_{\mathrm{forb}} = \varnothing$; since $|X \cap L| \in \{0, 1, 2\}$ and $\mathbb{E}_{\mathrm{ideal}}[|X \cap L|] = c(A)$, the error is at most $2 \, \mathbb{P}(\mathcal{C}_{\mathrm{coll}}) = O_{H, T}(n^{-1})$. $\square$

*Remark 5.3 (Necessity of $C_{\mathrm{root}}(D, A)$ and Exact Finite-Root Convergence).*
Unlike the naive independent bound $2^{|R|}$, $W_{F_R}(A)$ genuinely diverges as $A \to \infty$ for dense torus-admissible root graphs such as the $4$-clique $K_4 = \{(0,0), (1,1), (2,4), (3,9)\}$ (valid for $H \ge 5$, where every vertex has degree $3$ and $1 - \deg = -2$): in the ordered chamber $0 < z_1 < z_2 < z_3 < z_4 < A$, the integrand exponent is $2 z_1 + z_2 - z_4$, giving $W_{K_4}(A) \gg e^{2A} (1 + A)^{-8} \to \infty$ (verified numerically in Section 8: $W_{K_4}(5.973) \approx 0.3695 < 16$, while $W_{K_4}(20) > 16$). Because $A = A(\delta_0)$ is fixed *before* $H$ is chosen large, the $H$-independence of $C_{\mathrm{root}}(D, A)$ is all our barrier theorem requires. Moreover, while our main theorem requires only the one-sided upper bound $\widetilde{\rho}_R \le e^{2|R|} \widehat{\rho}_R$ on $\mathcal{E}_\Psi$, strengthening $\mathcal{E}_\Psi$ to $\sup_{L, t} |\Psi_L^\perp(t) - (A - \tau(t))| \le e_n \to 0$ yields $\widetilde{\rho}_R = (1 + o(1)) \widehat{\rho}_R$ (up to $O_{D, H, T}(1/n)$ from pairwise intersections of newly full lines) and hence exact convergence $n^{|R|} \mathbb{P}(R \subseteq X) \to W_{F_R}(A)$.

## 6. Concentration of Line Profiles and Multipliers, and Full-Gram PSD Assembly

Fix $B_0 := 20 D$ (where $D = 4d$). To concentrate the global cardinality $|X|$, every perpendicular profile $\Psi_L^\perp(t)$, and every localized multiplier $\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A)$ simultaneously without requiring a black-box typical bounded-differences theorem, we establish a self-contained downward-closed McDiarmid extension driven by causal-cone domination in the multi-arrival Poisson process.

### 6.1 Tripled-Intensity Causal-Cone Dominance and Downward-Closed McDiarmid Extension

For any finite configuration $z = \{(v_1, t_1), \dots, (v_j, t_j)\}$ of arrivals in $G_n \times (0, T)$ (with distinct times), define the *multi-arrival causal digraph* $\vec{\mathcal{G}}_T^{\mathrm{multi}}(z)$ on vertex set $z$ by placing a directed edge $(v, t) \to (v', t')$ whenever $t < t'$ and either $v' = v$ (same-site repeated arrival) or $v$ and $v'$ lie on a common torus line $L \in E_H$. Let $C_{\mathrm{fwd}}(v, t; z)$ (resp. $C_{\mathrm{bwd}}(v, t; z)$) denote the set of arrival nodes reachable from (resp. able to reach) $(v, t)$ in $\vec{\mathcal{G}}_T^{\mathrm{multi}}(z)$ (including $(v, t)$ itself).

Fix the integer cone cutoff
$$
K_* \;:=\; \left\lceil (B_0 + 2) e^{3 k_H T} \ln n \right\rceil,
$$
and for every integer $j \ge 0$ let $\Gamma_j \subseteq \Omega_j := (G_n \times [0, T])^j$ denote the event that every arrival $(v, t)$ in $z \in \Omega_j$ satisfies $\max(|C_{\mathrm{fwd}}(v, t; z)|, |C_{\mathrm{bwd}}(v, t; z)|) \le K_*$. Write $\Gamma$ for the corresponding event on the Poisson configuration $\Pi$ (whose total arrival count is $N_{\mathrm{arr}} \sim \mathrm{Pois}(nT)$). Observe that the family $\{\Gamma_j\}_{j \ge 0}$ is **downward-closed (hereditary under deletion)**: removing any arrival from $z \in \Gamma_j$ yields a subconfiguration $z' \in \Gamma_{j-1}$ because deleting a vertex from $\vec{\mathcal{G}}_T^{\mathrm{multi}}(z)$ can only shrink reachable cones.

**Lemma 12 (Tripled-Intensity Cone Bounds and Downward-Closed McDiarmid Extension).**
*Assume prime $n \ge n_0(D, H, T)$ (with $n > 2 H^2$ and $n \ge 6T$). Set $\Delta_n := \sqrt{4 B_0 n T \ln n}$, $W_n := [nT - \Delta_n, nT + \Delta_n]$, and $m_{\max} := \lfloor nT + \Delta_n \rfloor$.*
1. *(Tripled-intensity and fixed-count cone tail)* *For every intensity multiplier $\lambda \in \{1, 2, 3\}$, $\mathbb{P}_{\lambda n}(\Gamma^c) \le n^{-B_0}$. Moreover, for every integer $0 \le m \le 2.5 n T$ (in particular every $m \in W_n$ once $n \ge n_0$), $\mathbb{P}(\Gamma_m^c) = \mathbb{P}(\Gamma^c \mid N_{\mathrm{arr}} = m) \le 2 n^{-B_0}$, and $\mathbb{P}(N_{\mathrm{arr}} \notin W_n) \le n^{-B_0}$.*
2. *(Downward-closed McDiarmid extension across configuration sizes)* *Let $\{g_j\}_{0 \le j \le m_{\max}}$ be a family of measurable observables $g_j : \Omega_j \to [0, M_{\max}]$ that are continuous in the arrival times on each cell fixing site labels and time ordering, and satisfy one common single-deletion bound*
   $$
   \bigl|g_j(z) - g_{j-1}(z \setminus \{z_i\})\bigr| \;\le\; c_{\mathrm{del}}
   $$
   *for every $1 \le j \le m_{\max}$, every $z \in \Gamma_j$, and every coordinate $i \in \{1, \dots, j\}$. Then for every $m \in W_n$ and every $t > 2 M_{\max} n^{-B_0}$,*
   $$
   \mathbb{P}\bigl(|g_m(Z_{1:m}) - \mathbb{E}[g_m]| \ge t\bigr) \;\le\; 2 n^{-B_0} + 2 \exp\!\left(-\frac{(t - 2 M_{\max} n^{-B_0})^2}{8 m c_{\mathrm{del}}^2}\right), \tag{6.1}
   $$
   *where $Z_1, Z_2, \dots$ are i.i.d. uniform on $G_n \times [0, T]$.*
3. *(Prefix-coupled conditional-mean shift)* *Under the same hypotheses, for every $m \in W_n$,*
   $$
   \bigl|\mathbb{E}[g_m] - \mathbb{E}[g_{N_{\mathrm{arr}}}]\bigr| \;\le\; 2 \Delta_n c_{\mathrm{del}} + 3 M_{\max} n^{-B_0}, \tag{6.2}
   $$
   *where $g_{N_{\mathrm{arr}}}$ evaluates the same observable on the Poisson arrival configuration $\Pi$ (extending $g_j \in [0, M_{\max}]$ to all $j \ge 0$).*

*Proof.*
(1) Under Poisson intensity $\lambda n$ ($\lambda \in \{1, 2, 3\}$), condition on a Palm arrival $(v_0, t_0)$. Exploring $C_{\mathrm{fwd}}(v_0, t_0)$ forward in time, whenever $j$ arrival nodes have been reached, their union of incident torus lines contains at most $j k_H n$ sites (including the sites themselves), whose total arrival rate is at most $\lambda k_H j \le 3 k_H j$. Hence $|C_{\mathrm{fwd}}(v_0, t_0)|$ is stochastically dominated by a standard Yule branching variable $\mathrm{Geom}(e^{-3 k_H T})$ on $\{1, 2, \dots\}$; time reversal gives the identical dominance for $|C_{\mathrm{bwd}}(v_0, t_0)|$. The expected number of arrivals with forward or backward cone exceeding $K_*$ is therefore at most
$$
2 (\lambda n T) \bigl(1 - e^{-3 k_H T}\bigr)^{K_*} \;\le\; 6 n T \exp\!\bigl(-e^{-3 k_H T} K_*\bigr) \;\le\; 6 n T \cdot n^{-(B_0 + 2)} \;\le\; n^{-B_0}
$$
for $n \ge 6T$. Markov's inequality yields $\mathbb{P}_{\lambda n}(\Gamma^c) \le n^{-B_0}$.

Coupling fixed-count configurations via prefixes $Z_{1:m}$ of one i.i.d. uniform sequence makes $a_m := \mathbb{P}(\Gamma_m^c)$ nondecreasing in $m$. For $J \sim \mathrm{Pois}(3 n T)$, we have $\mathbb{P}(J \ge 2.5 n T) \ge 1/2$ for $n \ge n_0(T)$, so for every $m \le 2.5 n T$:
$$
n^{-B_0} \;\ge\; \mathbb{P}_{3 n}(\Gamma^c) \;=\; \sum_{j=0}^\infty a_j \mathbb{P}(J = j) \;\ge\; a_m \mathbb{P}(J \ge m) \;\ge\; \frac{1}{2} a_m \implies a_m \le 2 n^{-B_0}.
$$
For $N_{\mathrm{arr}} \sim \mathrm{Pois}(nT)$, setting $\delta := \Delta_n / (nT) = \sqrt{(4 B_0 \ln n)/(nT)} \le 1$ (for $n \ge n_0$), the standard Poisson Chernoff bound gives $\mathbb{P}(|N_{\mathrm{arr}} - nT| \ge \delta nT) \le 2 \exp(-\frac{\delta^2 nT}{2 + \delta}) \le 2 \exp(-\frac{4}{3} B_0 \ln n) \le n^{-B_0}$.

(2) Fix $m \in W_n$ (so $m \le m_{\max}$ and $\mathbb{P}(\Gamma_m) \ge 1 - 2 n^{-B_0} > 0$). Take any $x, y \in \Gamma_m$ at Hamming distance $d_H(x, y) = r$. Delete the $r$ coordinates where $x_i \ne y_i$ one by one from $x$ to reach their common subconfiguration $w \in \Omega_{m - r}$, then insert the $r$ coordinates of $y$ one by one to reach $y$. By downward closure of $\{\Gamma_j\}$, every intermediate configuration lies in $\Gamma_j$ for its corresponding size $j \in \{m - r, \dots, m\}$, so the uniform single-deletion bound gives
$$
|g_m(x) - g_m(y)| \;\le\; (2 c_{\mathrm{del}}) \, d_H(x, y) \qquad \forall x, y \in \Gamma_m.
$$
Define the clipped Lipschitz extension $\widetilde{g}_m : \Omega_m \to [0, M_{\max}]$ by
$$
\widetilde{g}_m(x) \;:=\; \min\!\left(M_{\max},\; \inf_{y \in \Gamma_m} \bigl(g_m(y) + 2 c_{\mathrm{del}} d_H(x, y)\bigr)\right).
$$
Because $\Gamma_m$ is Borel (defined by finitely many site relations and arrival-time inequalities) and $g_m$ is continuous in the times within each fixed site/order cell, $\widetilde{g}_m$ is universally measurable on the completed product space $\Omega_m$ (indeed Borel, since on each finite-distance slice the infimum reduces to a countable dense subset of rational arrival times in each cell). Moreover: (i) $\widetilde{g}_m = g_m$ on $\Gamma_m$; (ii) $\widetilde{g}_m$ is globally $(2 c_{\mathrm{del}})$-Lipschitz in $d_H$ on $\Omega_m$ (so altering one coordinate changes $\widetilde{g}_m$ by at most $2 c_{\mathrm{del}}$); and (iii) $0 \le \widetilde{g}_m \le M_{\max}$, so $|\mathbb{E}[\widetilde{g}_m] - \mathbb{E}[g_m]| \le M_{\max} \mathbb{P}(\Gamma_m^c) \le 2 M_{\max} n^{-B_0}$. Applying ordinary McDiarmid's inequality [16] to $\widetilde{g}_m$ on $\Omega_m$ proves (6.1).

(3) Couple $Z_{1:m}$ and $\Pi = Z_{1:N_{\mathrm{arr}}}$ as prefixes of the same i.i.d. uniform sequence $(Z_i)_{i \ge 1}$ (independent of $N_{\mathrm{arr}}$). On the event $\{N_{\mathrm{arr}} \in W_n\} \cap \Gamma_{m_{\max}}$ (whose complement has probability at most $\mathbb{P}(N_{\mathrm{arr}} \notin W_n) + \mathbb{P}(\Gamma_{m_{\max}}^c) \le 3 n^{-B_0}$), the larger of $Z_{1:m}$ and $Z_{1:N_{\mathrm{arr}}}$ is a subconfiguration of $Z_{1:m_{\max}} \in \Gamma_{m_{\max}}$, so deleting $|N_{\mathrm{arr}} - m| \le 2 \Delta_n$ arrivals passes exclusively through $\Gamma_j$ ($j \le m_{\max}$) and gives $|g_m(Z_{1:m}) - g_{N_{\mathrm{arr}}}(Z_{1:N_{\mathrm{arr}}})| \le 2 \Delta_n c_{\mathrm{del}}$. Outside that event the difference is bounded by $M_{\max}$. Taking expectations yields (6.2). $\square$

### 6.2 Simultaneous Concentration of $|X|$, $\Psi_L^\perp$, and Localized Multipliers

For any decorated incidence type $\mathcal{T}$ of (4.1), weight exponent $\varepsilon \in (0, \frac{1}{4 R_D}]$, and $A \in \mathcal{A}_{\le D}$, define the **localized multiplier observable**
$$
\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A; X, t_X) \;:=\; \sum_{(R, \mathcal{F}) \text{ of type } \mathcal{T} \text{ on } A} \alpha_{\mathcal{T}}^{(\varepsilon)}(\mathcal{F}) \, n^{-|R|} \, \mathbf{1}_{R \cap X = \varnothing} \, \widehat{\rho}_R(X, t_X). \tag{6.3}
$$

**Proposition 13 (Simultaneous High-Probability Concentration).**
*Fix $d \ge 1$, $\delta_0 \in (0, 1/2)$, $A > 0$, $H \ge 1$, and $\varepsilon \in (0, \frac{1}{4 R_D}]$. For every prime $n \ge n_0(d, \delta_0, H, A, \varepsilon)$:*
1. *(Global cardinality)* $\mathbb{P}\bigl(\bigl||X|/n - c(A)\bigr| \ge \frac{\delta_0}{16}\bigr) \le n^{-15 D}$.
2. *(Uniform perpendicular profiles)* $\mathbb{P}(\mathcal{E}_\Psi^c) \le n^{-15 D}$, where $\mathcal{E}_\Psi$ is defined in (5.10).
3. *(Simultaneous localized multipliers)* *Uniformly over all $A \in \mathcal{A}_{\le D}$ and all decorated incidence types $\mathcal{T}$ of (4.1),*
   $$
   \mathbb{P}\!\left(\exists A \in \mathcal{A}_{\le D},\ \exists \mathcal{T} :\ \widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A; X, t_X) > \mathbb{E}\bigl[\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A)\bigr] + H^{-\varepsilon}\right) \;\le\; n^{-15 D}. \tag{6.4}
   $$

*Proof.*
All three observables ($|X|$, $\Psi_L^\perp(t)$, and $\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A)$) are defined identically from the random-greedy rule on any finite arrival multiset $z \in \Omega_j$ ($0 \le j \le m_{\max}$), and are continuous in arrival times on each cell fixing site labels and time ordering. When a single arrival $(v, s)$ is deleted from $z \in \Gamma_j$ to form $z' \in \Gamma_{j-1}$, induction forward in physical time shows that every arrival whose acceptance status or acceptance time changes lies in $C_{\mathrm{fwd}}(v, s; z)$, which has size at most $K_* = O_{D, H, T}(\ln n)$. Consequently, the accepted sets and acceptance times $(X \cap L, t_{X \cap L})$ can change on at most $k_H K_* = O_{D, H, T}(\ln n)$ torus lines $L \in E_H$ (counting accepted-time shifts even when a line's accepted membership size remains unchanged).

1. *Cardinality $|X|$:* Here $M_{\max} = 2n$ and $c_{\mathrm{del}} \le K_* = O_{D, H, T}(\ln n)$. Thus $2 \Delta_n c_{\mathrm{del}} = O_{D, H, T}(n^{1/2} (\ln n)^{3/2}) = o(n)$ and $m c_{\mathrm{del}}^2 = O_{D, H, T}(n (\ln n)^2)$. Applying Lemma 12(2)–(3) for every $m \in W_n$ with $t = \frac{\delta_0}{32} n$ (combined with Corollary 11.1(3) and $\mathbb{P}(N_{\mathrm{arr}} \notin W_n) \le n^{-B_0}$) yields failure probability $\le 4 n^{-B_0} \le n^{-15 D}$.
2. *Perpendicular profiles $\Psi_L^\perp(t)$:* Fix $L \in E_H$ and $t \in [0, T]$. Here $M_{\max} = T$. Because $t_{\mathrm{blk}}^{(-L)}$ excludes $L$, each of the at most $k_H K_*$ changed torus lines $L' \ne L$ meets $L$ in at most $1$ site $w \in L$, changing $(t_{\mathrm{blk}}^{(-L)}(w) - t)_+$ by at most $T$. Hence $c_{\mathrm{del}} \le T k_H K_* / n = O_{D, H, T}((\ln n)/n)$, $2 \Delta_n c_{\mathrm{del}} = O_{D, H, T}(n^{-1/2} (\ln n)^{3/2}) = o(1)$, and $m c_{\mathrm{del}}^2 = O_{D, H, T}((\ln n)^2 / n)$. Applying Lemma 12(2)–(3) and Corollary 11.1(2) at a fixed $(L, t)$ gives $\mathbb{P}(|\Psi_L^\perp(t) - (A - \tau(t))| > \frac{1}{2 k_H}) \le 4 n^{-B_0}$.
   Now observe that both $t \mapsto \Psi_L^\perp(t)$ (an average of $1$-Lipschitz functions $(b - t)_+$) and $t \mapsto A - \tau(t)$ (since $0 < \tau'(t) \le 1$) are **$1$-Lipschitz** on $[0, T]$. Choose a uniform mesh $0 = t_0 < t_1 < \dots < t_K = T$ with spacing $\le \frac{1}{4 k_H}$ ($K = \lceil 4 k_H T \rceil = O_{H, T}(1)$), so every $t \in [0, T]$ lies within $\frac{1}{8 k_H}$ of some mesh point $t_j$. Whenever $|\Psi_L^\perp(t_j) - (A - \tau(t_j))| \le \frac{1}{2 k_H}$ at every $t_j$, every $t \in [0, T]$ obeys $|\Psi_L^\perp(t) - (A - \tau(t))| \le \frac{1}{2 k_H} + 2 \cdot \frac{1}{8 k_H} = \frac{3}{4 k_H} < \frac{1}{k_H}$. Taking a union bound over all $k_H n$ lines $L \in E_H$ and $K + 1$ mesh points yields $\mathbb{P}(\mathcal{E}_\Psi^c) \le O_{H, T}(n) \cdot n^{-B_0} \le n^{-15 D}$ (since $B_0 = 20 D$).
3. *Localized multipliers $\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A)$:* By Lemma 10(2) and Lemma 8(1), deterministically $0 \le \widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A) \le 2 C_{D, \varepsilon} A^D e^{D k_H A} =: M_{\max} = O_{D, H, A, \varepsilon}(1)$. Because $\mathbf{1}_{R \cap X = \varnothing} \widehat{\rho}_R(X, t_X)$ depends exclusively on the histories of the torus lines meeting $R$, deleting one arrival on $\Gamma_j$ can alter a summand $(R, \mathcal{F})$ only if $R \cap L \ne \varnothing$ for at least one of the $\le k_H K_*$ changed torus lines $L \in E_H$. Summing Lemma 8(3) across those $\le k_H K_*$ lines gives the uniform single-deletion sensitivity
   $$
   c_{\mathrm{del}} \;\le\; (k_H K_*) \cdot A^D e^{D k_H A} \cdot \max_{L \in E_H} \mathcal{G}_{\mathcal{T}}(A; L, \varepsilon) \;=\; O_{D, H, A, \varepsilon}\bigl(n^{-3/4 + o(1)}\bigr).
   $$
   Consequently, $2 \Delta_n c_{\mathrm{del}} = O_{D, H, A, \varepsilon}(n^{-1/4 + o(1)}) = o(1)$ and $m c_{\mathrm{del}}^2 = O_{D, H, A, \varepsilon}(n^{-1/2 + o(1)})$. For fixed deviation $t = \frac{1}{2} H^{-\varepsilon}$, Lemma 12(2)–(3) yields failure probability $\le 4 n^{-B_0}$ for each fixed $(A, \mathcal{T})$ (the Gaussian term is $\exp(-\Omega_{D, H, A, \varepsilon}(n^{1/2 - o(1)})) \ll n^{-B_0}$). Taking a union bound over all $|\mathcal{A}_{\le D}| \le n^{2D}$ sets $A$ and the $O_D(1)$ decorated types $\mathcal{T}$ yields failure probability $\le O_D(n^{2D - 20D}) \le n^{-15 D}$. $\square$

### 6.3 Unconditioned and Conditioned Full-Gram PSD Assembly at Auxiliary Degree $D = 4d$

Now choose the parameters (in strict dependency order: first $d, \delta_0$; then $A, \eta$; then $H$; finally prime $n$):
1. Choose $A = A(\delta_0) > 0$ large enough that $c(A) = 2 - (2 + A) e^{-A} \ge 2 - \frac{\delta_0}{8}$, and set $\eta := \frac{\delta_0}{16}$ and $q := 1 - \eta$. Notice that $q(c(A) - \frac{\delta_0}{16}) \ge (1 - \frac{\delta_0}{16})(2 - \frac{3\delta_0}{16}) > 2 - \frac{\delta_0}{2}$.
2. Define the **cardinality-conditioning event**
   $$
   \mathcal{E}_{\mathrm{card}} \;:=\; \left\{Z \ge \left(2 - \frac{3 \delta_0}{4}\right) n\right\}, \qquad Z := |Y| = \sum_{v \in G_n} Y_v, \tag{6.5}
   $$
   and define the conditioned probability expectation $\mathbb{E}_+[\cdot] := \mathbb{E}[\cdot \mid \mathcal{E}_{\mathrm{card}}]$ and the **Euclidean-zeroed conditioned pseudodistribution** $\widetilde{\mathbb{E}}_+$ on $\mathbb{R}[x_v : v \in G_n]_{\le 8d}$ by setting $\widetilde{\mathbb{E}}_+[x_S] := \mathbb{E}_+[Y_S]$ if $S \in \mathcal{A}_{\le 8d}$ and $\widetilde{\mathbb{E}}_+[x_S] := 0$ whenever $S$ contains a Euclidean or $E_H$-torus collinear triple. (Note that $\widetilde{\mathbb{E}}_+[1] = 1$, $\widetilde{\mathbb{E}}_+$ vanishes identically on $\mathcal{I}_{\mathrm{col}}(G_n) + \mathcal{I}_{\mathrm{tor}}$ up to degree $8d$, and on $\mathcal{E}_{\mathrm{card}}$ deterministically $\frac{\delta_0}{4} n \le Z - (2 - \delta_0) n \le \delta_0 n$ since every $E_H$-torus-cap has $Z \le |X| \le 2n$.)
   By Proposition 13(1), $\mathbb{P}(|X| < (c(A) - \frac{\delta_0}{16}) n) \le n^{-15 D}$; conditioned on $|X| \ge (c(A) - \frac{\delta_0}{16}) n$, $Z \sim \mathrm{Bin}(|X|, q)$ has mean $> (2 - \frac{\delta_0}{2}) n$, so Chernoff's bound gives $\mathbb{P}(Z < (2 - \frac{3\delta_0}{4}) n \mid |X| \ge (c(A) - \frac{\delta_0}{16}) n) \le \exp(-\Omega(\delta_0^2 n))$. Hence
   $$
   \mathbb{P}(\mathcal{E}_{\mathrm{card}}^c) \;\le\; n^{-10 D} \qquad (n \ge n_0). \tag{6.6}
   $$

**Theorem 14 (Full-Gram Positive Semidefiniteness at Auxiliary Degree $D = 4d$).**
*Fix $d \ge 1$, $\delta_0 \in (0, 1/2)$, and $A, \eta, q$ as above. For every fixed weight exponent $\varepsilon \in (0, \frac{1}{4 R_D}]$ (in particular $\varepsilon = \varepsilon_D = \frac{1}{4 R_D}$), there exists $C_{\mathrm{PSD}}(D, A, \eta, \varepsilon) < \infty$ (independent of $H$ and $n$) such that for every $H \ge 1$, every prime $n \ge n_0(D, \delta_0, H, A, \varepsilon)$, and every admissible polynomial $f(y) = \sum_{S \in \mathcal{A}_{\le D}} c_S y_S$:*
$$
\mathbb{E}\bigl[\mathfrak{M}_f^{(\varepsilon)}(Y)\bigr] \;\le\; C_{\mathrm{PSD}}(D, A, \eta, \varepsilon) \, \bigl(H^{-\varepsilon} + o_n(1)\bigr) \, \mathbb{E}\bigl[f(Y)^2\bigr]. \tag{6.7}
$$
*In particular, choosing $H \ge H_1(d, \delta_0)$ large enough that $C_{\mathrm{PSD}}(D, A, \eta, \varepsilon_D) H^{-\varepsilon_D} \le \frac{1}{4}$ and $n \ge n_1(d, \delta_0, H)$, the conditioned Euclidean-zeroed functional $\widetilde{\mathbb{E}}_+$ satisfies*
$$
\widetilde{\mathbb{E}}_+\bigl[f^2\bigr] \;\ge\; \frac{1}{2} \, \mathbb{E}_+\bigl[f(Y)^2\bigr] \;\ge\; 0 \qquad \forall f \in \mathbb{R}[x_v : v \in G_n]_{\le 4d}. \tag{6.8}
$$

*Proof.*
Substitute (5.8) (Exact Insertion-Ratio Identity) into the expectation of the pointwise majorant (4.1):
$$
\mathbb{E}\bigl[\mathfrak{M}_f^{(\varepsilon)}(Y)\bigr] \;=\; 16^D \sum_{\mathcal{T}} \sum_{A \in \mathcal{A}_{\le D}} q^{|A|} \, \mathbb{E}\!\left[\mathbf{1}_{A \subseteq X} F_A(X) \sum_{(R, \mathcal{F}) \text{ of type } \mathcal{T} \text{ on } A} q^{|R|} \alpha_{\mathcal{T}}^{(\varepsilon)}(\mathcal{F}) \, n^{-|R|} \mathbf{1}_{R \cap X = \varnothing} \widetilde{\rho}_R(X, t_X)\right].
$$
Let $\mathcal{E}_{\mathrm{good}}$ be the intersection of $\mathcal{E}_\Psi$ and the simultaneous concentration event of Proposition 13(3); then $\mathbb{P}(\mathcal{E}_{\mathrm{good}}^c) \le 2 n^{-15 D}$. Split the expectation into $\mathcal{E}_{\mathrm{good}}$ and $\mathcal{E}_{\mathrm{good}}^c$:
- **On $\mathcal{E}_{\mathrm{good}}$:** Since $q^{|R|} \le 1$ and $(X, t_X) \in \mathcal{E}_\Psi$, Lemma 10(1) gives $\widetilde{\rho}_R \le e^{2|R|} \widehat{\rho}_R \le e^{2D} \widehat{\rho}_R$. Hence the inner sum is bounded pointwise by $e^{2D} \widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A; X, t_X)$. By Corollary 11.1(1) and Lemma 8(1), its expectation satisfies
  $$
  \mathbb{E}\bigl[\widehat{\mathcal{M}}_{\mathcal{T}}^{(\varepsilon)}(A)\bigr] \;\le\; \bigl(C_{\mathrm{root}}(D, A) + O_{D, H, T}(n^{-1})\bigr) \, \mathcal{G}_{\mathcal{T}}(A; \varepsilon) \;\le\; C_1(D, A, \varepsilon) \bigl(H^{-\varepsilon} + n^{-1/2}\bigr) + o_n(1).
  $$
  On $\mathcal{E}_{\mathrm{good}}$, Proposition 13(3) therefore bounds the inner sum uniformly by $e^{2D} (C_1(D, A, \varepsilon) + 1) H^{-\varepsilon} + o_n(1)$. Summing over all $A \in \mathcal{A}_{\le D}$ and applying Lemma 5 (Thinning-Derivative Coercivity: $\sum_{|A| = k} \mathbb{E}[q^{|A|} \mathbf{1}_{A \subseteq X} F_A(X)] = \sum_{|A| = k} \mathbb{E}[Y_A (\partial_A f)^2] \le \binom{D}{k} \eta^{-k} \mathbb{E}[f^2]$) yields the bound $C_{\mathrm{PSD}}(D, A, \eta, \varepsilon)(H^{-\varepsilon} + o_n(1)) \mathbb{E}[f(Y)^2]$, with $C_{\mathrm{PSD}}$ strictly independent of $H$ and $n$!
- **On $\mathcal{E}_{\mathrm{good}}^c$:** Use the deterministic ceiling $\widetilde{\rho}_R \le (T e^{(k_H + 1/n)T})^D = O_{D, H, T}(1)$ (Lemma 9), the bound $\mathcal{G}_{\mathcal{T}}(A; \varepsilon) \le C_{D, \varepsilon}$, the count $|\mathcal{A}_{\le D}| \le n^{2D}$, and Lemma 6 ($\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{good}}^c} F_A(X)] \le C_{\mathrm{coeff}} n^{3D} \mathbb{P}(\mathcal{E}_{\mathrm{good}}^c) \mathbb{E}[f^2]$):
  $$
  \text{Bad-event contribution} \;\le\; O_{D, H, T, q}\bigl(n^{2D} \cdot n^{3D} \cdot n^{-15 D}\bigr) \, \mathbb{E}[f^2] \;=\; O_{D, H, T, q}\bigl(n^{-10 D}\bigr) \, \mathbb{E}[f^2] \;=\; o_n(1) \, \mathbb{E}[f^2].
  $$
This proves (6.7).

To deduce (6.8) on the conditioned functional $\widetilde{\mathbb{E}}_+$, note first that by Lemma 6 and (6.6),
$$
\mathbb{E}\bigl[\mathbf{1}_{\mathcal{E}_{\mathrm{card}}^c} f(Y)^2\bigr] \;\le\; C_{\mathrm{coeff}} n^{3D} \mathbb{P}(\mathcal{E}_{\mathrm{card}}^c) \, \mathbb{E}[f(Y)^2] \;\le\; O(n^{-7D}) \, \mathbb{E}[f(Y)^2],
$$
so for $n \ge n_1$, $\mathbb{E}_+[f(Y)^2] = \frac{\mathbb{E}[f^2] - \mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{card}}^c} f^2]}{\mathbb{P}(\mathcal{E}_{\mathrm{card}})} \ge \frac{9}{10} \mathbb{E}[f(Y)^2]$. Second, because $\mathfrak{M}_f^{(\varepsilon_D)}(Y) \ge 0$ pointwise everywhere,
$$
\bigl|D_+(f^2)\bigr| \;=\; \bigl|\mathbb{E}_+[B_f(Y)]\bigr| \;\le\; \mathbb{E}_+\bigl[\mathfrak{M}_f^{(\varepsilon_D)}(Y)\bigr] \;\le\; \frac{\mathbb{E}[\mathfrak{M}_f^{(\varepsilon_D)}(Y)]}{\mathbb{P}(\mathcal{E}_{\mathrm{card}})} \;\le\; \frac{1}{1 - n^{-10D}} \cdot \frac{1}{3} \mathbb{E}[f(Y)^2] \;\le\; \frac{1}{2} \mathbb{E}_+[f(Y)^2]
$$
once $C_{\mathrm{PSD}} H^{-\varepsilon_D} \le \frac{1}{4}$ and $n \ge n_1$. Hence $\widetilde{\mathbb{E}}_+[f^2] = \mathbb{E}_+[f^2] - D_+(f^2) \ge \frac{1}{2} \mathbb{E}_+[f^2] \ge 0$. $\square$

---

## 7. Exact Multi-Line Cardinality Localizers and Proof of Theorem 1

We now prove positivity of $\widetilde{\mathbb{E}}_+[(Z - a) f^2]$ at auxiliary degree $D' := 4d - 2$ and threshold $a := (2 - \delta_0) n$. Throughout this section, fix $f(Y) = \sum_{S \in \mathcal{A}_{\le D'}} c_S Y_S$ admissible of degree $\le D'$, and set
$$
\varepsilon_* \;:=\; \frac{1}{4(R_{D'} + D')}, \qquad \text{so that } (R_{D'} + D') \varepsilon_* = \frac{1}{4}. \tag{7.1}
$$

### 7.1 Exact Type 1 / Type 2A / Type 2B Decomposition and Conditioning Transfer

For any $S, T \in \mathcal{A}_{\le D'}$ ($U := S \cup T$) and $w \in G_n$, define the two events
- $E_1(S, T) := \{\exists \ell \in \mathcal{L}_{\mathrm{rem}} : |U \cap \ell| \ge 3\}$ (an old remaining line violated by $U$);
- $E_2(w; S, T) := \{w \notin U \text{ and } \exists \ell \in \mathcal{L}_{\mathrm{rem}}(w) : |U \cap \ell| \ge 2\}$, where $\mathcal{L}_{\mathrm{rem}}(w) := \{\ell \in \mathcal{L}_{\mathrm{rem}} : w \in \ell\}$ (a new remaining line through $w$ violated by $U \cup \{w\}$).

Check both cases for whether $U \cup \{w\}$ contains a remaining collinear triple: if $w \in U$, then $U \cup \{w\} = U$ and $\mathbf{1}_{E_2} = 0$, so $\mathbf{1}_{\mathrm{bad}}(U \cup \{w\}) = \mathbf{1}_{E_1} = \mathbf{1}_{E_1} + \mathbf{1}_{E_2} - \mathbf{1}_{E_1 \cap E_2}$; if $w \notin U$, a remaining triple in $U \cup \{w\}$ either omits $w$ ($E_1$) or contains $w$ ($E_2$), so again $\mathbf{1}_{\mathrm{bad}}(U \cup \{w\}) = \mathbf{1}_{E_1 \cup E_2} = \mathbf{1}_{E_1} + \mathbf{1}_{E_2} - \mathbf{1}_{E_1 \cap E_2}$. Multiplying by $c_S c_T Y_{S \cup T \cup \{w\}}$, summing over $w \in G_n$ and $S, T \in \mathcal{A}_{\le D'}$, and subtracting $a \, D_+(f^2) = \mathbb{E}_+[a B_f(Y)]$ gives the **exact identity**
$$
D_+\bigl((Z - a) f^2\bigr) \;=\; \underbrace{\mathbb{E}_+\bigl[(Z - a) B_f(Y)\bigr]}_{\text{Type 1}} + \underbrace{\mathbb{E}_+\bigl[Q_2(Y)\bigr]}_{\text{Type 2A}} - \underbrace{\mathbb{E}_+\bigl[Q_{12}(Y)\bigr]}_{\text{Type 2B}}, \tag{7.2}
$$
where
$$
Q_2(Y) := \sum_{w \in G_n} Y_w \sum_{\substack{S, T \in \mathcal{A}_{\le D'} \\ w \notin S \cup T}} c_S c_T \mathbf{1}_{E_2(w; S, T)} Y_{S \cup T},
\qquad
Q_{12}(Y) := \sum_{w \in G_n} Y_w \sum_{\substack{S, T \in \mathcal{A}_{\le D'} \\ w \notin S \cup T}} c_S c_T \mathbf{1}_{E_1(S, T) \cap E_2(w; S, T)} Y_{S \cup T}.
$$

**Type 1 bound:** On $\mathcal{E}_{\mathrm{card}}$, deterministically $0 < \frac{\delta_0}{4} n \le Z - a \le \delta_0 n$. Using $|B_f(Y)| \le \mathfrak{M}_f^{(\varepsilon_{D'})}(Y)$, the one-line nonnegativity transfer $\mathbb{E}_+[\mathfrak{M}_f] \le \mathbb{P}(\mathcal{E}_{\mathrm{card}})^{-1} \mathbb{E}[\mathfrak{M}_f]$, and Theorem 14 (6.7) at degree $D'$:
$$
\Bigl|\mathbb{E}_+\bigl[(Z - a) B_f(Y)\bigr]\Bigr| \;\le\; \delta_0 n \, \frac{\mathbb{E}[\mathfrak{M}_f^{(\varepsilon_{D'})}(Y)]}{1 - n^{-10 D}} \;\le\; 2 \delta_0 n \, C_{\mathrm{PSD}}(D', A, \eta, \varepsilon_{D'}) \bigl(H^{-\varepsilon_{D'}} + o_n(1)\bigr) \mathbb{E}[f^2]. \tag{7.3}
$$
Choosing $H$ large enough makes Type 1 at most $\frac{2}{40} \delta_0 n \, \mathbb{E}[f^2]$ for all sufficiently large $n$.

**Conditioning transfer for Type 2A and Type 2B:** On every $E_H$-torus-cap, $Y_v \in \{0, 1\}$ and $Z \le 2n$ deterministically, so pointwise
$$
\max\bigl(|Q_2(Y)|,\ |Q_{12}(Y)|\bigr) \;\le\; \sum_{w \in G_n} Y_w \sum_{S, T} |c_S| |c_T| \;=\; Z \left(\sum_{S \in \mathcal{A}_{\le D'}} |c_S|\right)^2 \;\le\; 2n \, C_{\mathrm{coeff}}(D', H, T, q) \, n^{3D'} \, \mathbb{E}[f^2]
$$
by Lemma 6. Since $|\mathbb{E}_+[Q] - \mathbb{E}[Q]| = |\mathbb{P}(\mathcal{E}_{\mathrm{card}}^c)\mathbb{E}[Q] - \mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{card}}^c} Q]| / \mathbb{P}(\mathcal{E}_{\mathrm{card}}) \le 4 \mathbb{P}(\mathcal{E}_{\mathrm{card}}^c) \sup |Q|$ (for $\mathbb{P}(\mathcal{E}_{\mathrm{card}}) \ge 1/2$), $\mathbb{P}(\mathcal{E}_{\mathrm{card}}^c) \le n^{-10 D}$, and $D' = 4d - 2 < D = 4d$,
$$
\bigl|\mathbb{E}_+[Q_2] - \mathbb{E}[Q_2]\bigr| + \bigl|\mathbb{E}_+[Q_{12}] - \mathbb{E}[Q_{12}]\bigr| \;\le\; O_{D', H, T, q}\bigl(n^{1 + 3D' - 10 D}\bigr) \mathbb{E}[f^2] \;=\; o_n(1) \, \mathbb{E}[f^2] \;\le\; \frac{1}{40} \delta_0 n \, \mathbb{E}[f^2]. \tag{7.4}
$$

### 7.2 Exact Tagged Overlapping Inclusion–Exclusion and $f^{(w)}$ Möbius–Taylor Reduction

For any $S, T \in \mathcal{A}_{\le D'}$ with $w \notin U := S \cup T$ ($|U| \le 2 D'$), the set $\mathcal{O}(U) := \{\ell \in \mathcal{L}_{\mathrm{rem}} : |U \cap \ell| \ge 3\}$ has size $\le R_{D'} = \binom{2D'}{2}$, and the set $\mathcal{J}(w, U) := \{\ell \in \mathcal{L}_{\mathrm{rem}}(w) : |U \cap \ell| \ge 2\}$ has size $\le D'$ (distinct lines through $w$ meet only at $w \notin U$, so their intersections with $U$ are pairwise disjoint subsets of size $\ge 2$). Crucially, **a single geometric line $\ell \in \mathcal{L}_{\mathrm{rem}}(w)$ can belong simultaneously to $\mathcal{O}(U)$ and $\mathcal{J}(w, U)$** (for example, $v = (H+1, 1), w = (0,0), S = \{v, 2v\}, T = \{3v\}$ has a unique common line in $\mathcal{O}(U) \cap \mathcal{J}(w, U)$). Multiplying the two independently indexed inclusion–exclusions—**explicitly permitting $\mathcal{O} \cap \mathcal{J} \ne \varnothing$**—yields the exact identities
$$
\mathbf{1}_{E_2(w; S, T)} \;=\; \sum_{1 \le |\mathcal{J}| \le D'} (-1)^{|\mathcal{J}| - 1} \prod_{\ell' \in \mathcal{J}} \mathbf{1}_{|U \cap \ell'| \ge 2}, \tag{7.5}
$$
$$
\mathbf{1}_{E_1(S, T) \cap E_2(w; S, T)} \;=\; \sum_{1 \le |\mathcal{O}| \le R_{D'}} \sum_{1 \le |\mathcal{J}| \le D'} (-1)^{|\mathcal{O}| + |\mathcal{J}|} \prod_{\ell \in \mathcal{O}} \mathbf{1}_{|U \cap \ell| \ge 3} \prod_{\ell' \in \mathcal{J}} \mathbf{1}_{|U \cap \ell'| \ge 2}. \tag{7.6}
$$

Treat both $Q_2$ and $Q_{12}$ uniformly by summing over ordered pairs $(\mathcal{O}, \mathcal{J})$ with $\mathcal{O} \subseteq \mathcal{L}_{\mathrm{rem}}$ ($0 \le |\mathcal{O}| \le R_{D'}$; $\mathcal{O} = \varnothing$ for $Q_2$, $\mathcal{O} \ne \varnothing$ for $Q_{12}$) and $\mathcal{J} \subseteq \mathcal{L}_{\mathrm{rem}}(w)$ ($1 \le |\mathcal{J}| \le D'$). For fixed $(w, \mathcal{O}, \mathcal{J})$, let $\mathcal{U} := \mathcal{O} \cup \mathcal{J}$ be the merged set of distinct lines, $V_w(\mathcal{O}, \mathcal{J}) := (\bigcup_{\ell \in \mathcal{U}} (\ell \cap G_n)) \setminus \{w\}$, and let $\mathcal{C}_{w; \mathcal{O}, \mathcal{J}}(U)$ denote the combined requirement: $|U \cap \ell| \ge 3$ for all $\ell \in \mathcal{O}$, and $|U \cap \ell'| \ge 2$ for all $\ell' \in \mathcal{J}$ (hence $|U \cap \ell| \ge 3$ on any overlap line $\ell \in \mathcal{O} \cap \mathcal{J}$).

Let $f^{(w)}(Y) := f(Y)|_{Y_w = 0} = \sum_{S \in \mathcal{A}_{\le D'},\, w \notin S} c_S Y_S$. Applying the exact Boolean-lattice Möbius inversion on $V_w(\mathcal{O}, \mathcal{J})$ and multilinear Taylor $J$-isolation (the exact proof of Lemma 7) to $f^{(w)}$ gives
$$
Y_w \sum_{\substack{S, T \in \mathcal{A}_{\le D'},\, w \notin S \cup T \\ \mathcal{C}_{w; \mathcal{O}, \mathcal{J}}(S \cup T)}} c_S c_T Y_{S \cup T} \;=\; \sum_{\substack{A'', B'' \subseteq V_w(\mathcal{O}, \mathcal{J}),\ A'', B'' \in \mathcal{A}_{\le D'} \\ \mathcal{C}_{w; \mathcal{O}, \mathcal{J}}(A'' \cup B'')}} \widetilde{\kappa}_{w; \mathcal{O}, \mathcal{J}}(A'', B'') \, Y_{A'' \cup B'' \cup \{w\}} \bigl((\partial_{A''} f)|_{Y_{R_1} = 0}\bigr) \bigl((\partial_{B''} f)|_{Y_{R_2} = 0}\bigr), \tag{7.7}
$$
where $|\widetilde{\kappa}_{w; \mathcal{O}, \mathcal{J}}(A'', B'')| \le 16^{D'}$, $R_1 := (B'' \setminus A'') \cup \{w\}$ (disjoint from $A''$), and $R_2 := (A'' \setminus B'') \cup \{w\}$ (disjoint from $B''$), using the exact identity $(\partial_{A''} f^{(w)})|_{Y_{B'' \setminus A''} = 0} \equiv (\partial_{A''} f)|_{Y_{R_1} = 0}$ because $w \notin A''$.

Conditional on $X$, apply AM–GM with any positive weight $\omega = \omega(w, \mathcal{O}, \mathcal{J}, A'', B'') > 0$ inside $\mathbb{E}_\xi[\cdot \mid X]$ and invoke Lemma 9 (Eq. (5.8)):
- **Side 1** (base $A_1 := A''$, inserted $R_1 = (B'' \setminus A'') \cup \{w\}$):
  $$
  \frac{\omega}{2} q^{|R_1|} \, \mathbb{E}\!\left[q^{|A_1|} \mathbf{1}_{A_1 \subseteq X} \mathbf{1}_{R_1 \cap X = \varnothing} \frac{\widetilde{\rho}_{R_1}(X, t_X)}{n^{|R_1|}} F_{A_1}(X)\right];
  $$
- **Side 2** (base $A_2 := B''$, inserted $R_2 = (A'' \setminus B'') \cup \{w\}$):
  $$
  \frac{1}{2\omega} q^{|R_2|} \, \mathbb{E}\!\left[q^{|A_2|} \mathbf{1}_{A_2 \subseteq X} \mathbf{1}_{R_2 \cap X = \varnothing} \frac{\widetilde{\rho}_{R_2}(X, t_X)}{n^{|R_2|}} F_{A_2}(X)\right].
  $$
Both sides recover the exact original derivative energies $F_{A_1}(X), F_{A_2}(X)$ with no extra thinning loss.

### 7.3 Promotion Preservation and Exhaustive Three-Regime Bound

**Lemma 15 (Anchor-Promotion Preservation).**
*Let $A_1, R_{\mathrm{free}} \subseteq G_n \setminus \{w\}$ be disjoint admissible sets, and let $\mathcal{U} = \mathcal{O} \cup \mathcal{J} \subseteq \mathcal{L}_{\mathrm{rem}}$ satisfy $R_{\mathrm{free}} \subseteq V_w(\mathcal{O}, \mathcal{J})$ and $|(A_1 \cup \{w\} \cup R_{\mathrm{free}}) \cap \ell| \ge 3$ for every $\ell \in \mathcal{U}$. Let $P \subseteq \{w\} \cup R_{\mathrm{free}}$ be any subset containing $w$, and define the (possibly non-admissible) promoted anchor set $A_{\mathrm{fix}} := A_1 \cup P$ and remaining free set $R_{\mathrm{rem}} := R_{\mathrm{free}} \setminus P$. Set $\mathcal{U}' := \{\ell \in \mathcal{U} : R_{\mathrm{rem}} \cap \ell \ne \varnothing\}$, $\mathcal{F}_{\mathrm{fix}} := \{\ell \in \mathcal{U}' : |A_{\mathrm{fix}} \cap \ell| \ge 2\}$, and $\mathcal{F}_{\mathrm{anc}} := \{\ell \in \mathcal{U}' : |A_{\mathrm{fix}} \cap \ell| = 1\}$. Then:*
1. *$\mathcal{U}' = \mathcal{F}_{\mathrm{fix}} \sqcup \mathcal{F}_{\mathrm{anc}}$, every $\ell \in \mathcal{F}_{\mathrm{anc}}$ has $|R_{\mathrm{rem}} \cap \ell| = 2$, and every $v \in R_{\mathrm{rem}}$ lies on at least one $\ell \in \mathcal{U}'$.*
2. *Consequently, $(A_{\mathrm{fix}}, R_{\mathrm{rem}}, \mathcal{F}_{\mathrm{fix}}, \mathcal{F}_{\mathrm{anc}})$ satisfies all hypotheses of Lemma 8(2) (including the case $R_{\mathrm{rem}} = \varnothing$, which has normalized count $1$), so the normalized sum over $R_{\mathrm{rem}}$ is at most $C_{D'} (1 + \ln n)^{|R_{\mathrm{rem}}|}$.*

*Proof.* Because $A_{\mathrm{fix}} \cup R_{\mathrm{rem}} = A_1 \cup \{w\} \cup R_{\mathrm{free}}$, every $\ell \in \mathcal{U}'$ satisfies $|(A_{\mathrm{fix}} \cup R_{\mathrm{rem}}) \cap \ell| \ge 3$. Since $R_{\mathrm{rem}} \subseteq R_{\mathrm{free}}$ is admissible, $|R_{\mathrm{rem}} \cap \ell| \le 2$ for every $\ell \in \mathcal{U}'$. Therefore $|A_{\mathrm{fix}} \cap \ell| \ge 3 - |R_{\mathrm{rem}} \cap \ell| \ge 1$, and whenever $|A_{\mathrm{fix}} \cap \ell| = 1$ we must have $|R_{\mathrm{rem}} \cap \ell| = 2$. Every $v \in R_{\mathrm{rem}} \subseteq R_{\mathrm{free}} \subseteq V_w(\mathcal{O}, \mathcal{J})$ lies on at least one $\ell \in \mathcal{U}$, hence $\ell \in \mathcal{U}'$. Applying Lemma 8(2) completes the proof. $\square$

Now group the summands in (7.7) into the finitely many decorated isomorphism types (explicitly retaining $A'' \cap B''$ and the roles $\mathcal{O} \setminus \mathcal{J}, \mathcal{J} \setminus \mathcal{O}, \mathcal{O} \cap \mathcal{J}$ of every line), and partition all tuples $(w, \mathcal{O}, \mathcal{J}, A'', B'')$ with $\mathcal{J} \ne \varnothing$ into three mutually exclusive, exhaustive regimes:

- **Regime I (Pure-Left: every $\ell \in \mathcal{J}$ has $|A'' \cap \ell| = 2$ and $|B'' \cap \ell| = 0$):**
  Automatically $\mathcal{O} \cap \mathcal{J} = \varnothing$ (since $|(A'' \cup B'') \cap \ell| = 2 < 3$ for $\ell \in \mathcal{J}$), and $R_{\mathrm{old}} := B'' \setminus A'' \subseteq V(\mathcal{O})$ (in particular, if $\mathcal{O} = \varnothing$, then $B'' = \varnothing$ and $R_{\mathrm{old}} = \varnothing$). Choose the AM–GM weight using $\varepsilon_*$ (from (7.1)) on **both** $\mathcal{J}$ and $\mathcal{O}$:
  $$
  \omega \;:=\; n \cdot \prod_{\ell \in \mathcal{J}} h(\ell)^{+\varepsilon_*} \cdot \prod_{\ell \in \mathcal{O}} h(\ell)^{\theta_\ell^{(\varepsilon_*)}(A'', B'')}.
  $$
  - *Side 1 (base $A_1 = A''$, inserted $R_1 = R_{\mathrm{old}} \sqcup \{w\}$):*
    - **Subcase $|\mathcal{J}| \ge 2$:** Two distinct fixed lines in $\mathcal{J}$ (determined by $A_1$) uniquely determine $w$ ($\le 1$ choice). Pay all positive height weights (across $\mathcal{J}$ and $\mathcal{O}$) globally by $n^{(R_{D'} + D')\varepsilon_*} = n^{1/4}$, discard negative weights ($\le 1$), pay the deterministic ceiling $\widetilde{\rho}_{R_1} \le C_{D', H, T}$, and bound the unweighted normalized $R_{\mathrm{old}}$-sum by $O_{D'}((1 + \ln n)^{D'})$ via Lemma 8(2) (with $A_{\mathrm{fix}} = A_1$, or $1$ if $R_{\mathrm{old}} = \varnothing$). Since $\omega \cdot n^{-(|R_{\mathrm{old}}| + 1)} = (\prod \dots) \cdot n^{-|R_{\mathrm{old}}|}$, the Side 1 multiplier is at most $O_{D', H, T}(n^{1/4} (1 + \ln n)^{D'}) = o(n)$!
    - **Subcase $|\mathcal{J}| = 1$ ($\mathcal{J} = \{\ell_1\}$ fixed by $A_1$):** Factor out the outer $n$, leaving the $n$-normalized multiplier
      $$
      \widehat{\mathcal{M}}_{\mathcal{T}_{\mathrm{I}}}(A_1; X, t_X) \;:=\; \sum_{\substack{w \in \ell_1 \setminus A_1,\ (R_{\mathrm{old}}, \mathcal{O}) \\ R_{\mathrm{old}} \cup \{w\} \ E_H\text{-admissible}}} \frac{h(\ell_1)^{\varepsilon_*} \alpha_{\mathcal{O}}^{(\varepsilon_*)}(A_1, R_{\mathrm{old}})}{n^{|R_{\mathrm{old}}| + 1}} \mathbf{1}_{(R_{\mathrm{old}} \cup \{w\}) \cap X = \varnothing} \, \widehat{\rho}_{R_{\mathrm{old}} \cup \{w\}}(X, t_X).
      $$
      - *Leading mean (retaining the old $\varepsilon_*$-weights!):* By Corollary 11.1(1), $\mathbb{E}[\mathbf{1}_{R_1 \cap X = \varnothing}\widehat{\rho}_{R_1}] \le C_{\mathrm{root}}(D' + 1, A) + O_{D', H, T}(n^{-1})$. Decoupling the $w \in \ell_1$ sum from $(R_{\mathrm{old}}, \mathcal{O})$ and applying **weighted** Lemma 8(1) with exponent $\varepsilon_*$ to $\mathcal{G}_{\mathcal{T}_{\mathrm{old}}}(A_1; \varepsilon_*)$ (which equals $1$ when $\mathcal{O} = \varnothing$, and is $\le C_{D', \varepsilon_*}(H^{-\varepsilon_*} + n^{-1/2}) \le C'_{D'}$ when $\mathcal{O} \ne \varnothing$) gives
        $$
        \mathbb{E}\bigl[\widehat{\mathcal{M}}_{\mathcal{T}_{\mathrm{I}}}(A_1)\bigr] \;\le\; \left(\frac{|\ell_1|}{n} h(\ell_1)^{\varepsilon_*}\right) \cdot C'_{D'} \cdot \bigl(C_{\mathrm{root}}(D' + 1, A) + o_n(1)\bigr) \;\le\; C''_{D', A} H^{-(1 - \varepsilon_*)}.
        $$
      - *Pinned-torus-line sensitivity (for Lemma 12):* Fix any $L \in E_H$. If $(R_{\mathrm{old}} \cup \{w\}) \cap L \ne \varnothing$, pay ALL positive weights (on $\ell_1$ and $\mathcal{O}$) globally by $n^{1/4}$ and discard negative weights ($\le 1$). Then either: (i) $w \in \ell_1 \cap L$ ($\le 1$ choice by Lemma 1(2), giving $n^{-1}$), while the unweighted $R_{\mathrm{old}}$-sum is $O_{D'}((1 + \ln n)^{D'})$ by Lemma 8(2), giving $n^{1/4} \cdot n^{-1} \cdot O_{D'}((1 + \ln n)^{D'}) = O_{D', H}(n^{-3/4 + o(1)})$; or (ii) $R_{\mathrm{old}} \cap L \ne \varnothing$, where $w \in \ell_1$ gives $|\ell_1|/n \le 2$ and the unweighted pinned $R_{\mathrm{old}}$-sum is $O_{D', H}(n^{-1 + o(1)})$ by Lemma 8(3), giving $n^{1/4} \cdot O_{D', H}(n^{-1 + o(1)}) = O_{D', H}(n^{-3/4 + o(1)})$.
      - By Lemma 12(2)–(3) with deviation $H^{-(1 - \varepsilon_*)}$ and $B_0 = 20 D$ (union-bounded over all $A_1 \in \mathcal{A}_{\le D'}$ and types $\mathcal{T}_{\mathrm{I}}$), on the simultaneous good event (complement probability $\le 2 n^{-15 D}$, crushed by Lemma 6 to $o_n(1)\mathbb{E}[f^2]$), the Side 1 multiplier (including the outer factor $n$ and $e^{2(D' + 1)}$ from Lemma 10(1)) is bounded by $C'''_{D', A} H^{-(1 - \varepsilon_*)} \cdot n$.
  - *Side 2 (base $A_2 = B''$, inserted $R_2 = (A'' \setminus B'') \sqcup \{w\}$):*
    Discard all negative height weights (including $\prod_{\ell \in \mathcal{J}} h(\ell)^{-\varepsilon_*} \le 1$), pay all positive height weights in $\prod_{\ell \in \mathcal{O}} h(\ell)^{-\theta_\ell^{(\varepsilon_*)}}$ by $n^{1/4}$, and pay deterministic $\widetilde{\rho}_{R_2} \le C_{D', H, T}$. Note that $\omega^{-1} \cdot n^{-(|A'' \setminus B''| + 1)}$ carries factor $n^{-2}$ for $w$, so summing $w \in G_n$ contributes $\sum_{w \in G_n} n^{-2} = 1$. For each fixed $w \in G_n$, promote $P = \{w\}$ to $A_{\mathrm{fix}} = A_2 \cup \{w\}$ and apply Lemma 15 (and Lemma 8(2)) to $R_{\mathrm{rem}} = A'' \setminus B''$: the normalized sum is $O_{D'}((1 + \ln n)^{D'})$. Thus the Side 2 multiplier is at most $O_{D', H, T}(n^{1/4} (1 + \ln n)^{D'}) = o(n)$!

- **Regime II (Pure-Right: every $\ell \in \mathcal{J}$ has $|A'' \cap \ell| = 0$ and $|B'' \cap \ell| = 2$):**
  Completely symmetric to Regime I upon swapping $A'' \leftrightarrow B''$ and inverting $\omega$.

- **Regime III (All remaining tuples — Mixed, Anchored, Overlap $\mathcal{O} \cap \mathcal{J} \ne \varnothing$, or Both-Sided $\mathcal{J}$):**
  Set $\omega := 1$ literally (no height weights) and pay deterministic $\widetilde{\rho}_{R_1}, \widetilde{\rho}_{R_2} \le C_{D', H, T}$.
  Because the tuple is neither Regime I nor Regime II (while every $\ell \in \mathcal{J}$ has $|(A'' \cup B'') \cap \ell| \ge 2$ and $|A'' \cap \ell|, |B'' \cap \ell| \le 2$), there exists $\ell^{(1)} \in \mathcal{J}$ with $|A'' \cap \ell^{(1)}| \ge 1$ and there exists $\ell^{(2)} \in \mathcal{J}$ with $|B'' \cap \ell^{(2)}| \ge 1$ (note every overlap line $\ell \in \mathcal{O} \cap \mathcal{J}$ satisfies both simultaneously).
  - *Side 1 (base $A_1 = A''$, free set $R_{\mathrm{free}} = B'' \setminus A''$, plus $w$):* Using $\ell^{(1)} \in \mathcal{J}$:
    - If $|A_1 \cap \ell^{(1)}| = 2$: $\ell^{(1)}$ is fixed by $A_1$; summing $w \in \ell^{(1)}$ with $n^{-1}$ costs $|\ell^{(1)}|/n \le 2$. Promote $P = \{w\}$ to $A_{\mathrm{fix}} = A_1 \cup \{w\}$; Lemma 15 bounds the normalized sum over $R_{\mathrm{free}}$ by $O_{D'}((1 + \ln n)^{D'})$.
    - If $|A_1 \cap \ell^{(1)}| = 1$ (say $\{a\}$): since $|(A_1 \cup R_{\mathrm{free}}) \cap \ell^{(1)}| \ge 2$, fix a witness slot $b \in R_{\mathrm{free}} \cap \ell^{(1)}$ in the incidence type. Summing pairs $(w, b)$ collinear with $a$ normalized by $n^{-2}$ costs $n^{-2} \sum_{h=1}^n O(h)(2n/h)^2 = O(1 + \ln n)$. Promote $P = \{w, b\}$ to $A_{\mathrm{fix}} = A_1 \cup \{w, b\}$; Lemma 15 bounds the normalized sum over $R_{\mathrm{rem}} = R_{\mathrm{free}} \setminus \{b\}$ (including $R_{\mathrm{rem}} = \varnothing$) by $O_{D'}((1 + \ln n)^{D'})$.
    Thus the Side 1 multiplier is $O_{D', H, T}((1 + \ln n)^{D' + 1}) = o(n)$!
  - *Side 2 (base $A_2 = B''$, free set $R_{\mathrm{free}} = A'' \setminus B''$, plus $w$):* Completely symmetric using $\ell^{(2)} \in \mathcal{J}$, yielding $O_{D', H, T}((1 + \ln n)^{D' + 1}) = o(n)$!

### 7.4 Assembly of the Cardinality Localizer and Completion of Theorem 1

Summing Regimes I–III over all finitely many decorated types and applying Lemma 5 (Thinning-Derivative Coercivity) yields
$$
\bigl|\mathbb{E}[Q_2(Y)]\bigr| + \bigl|\mathbb{E}[Q_{12}(Y)]\bigr| \;\le\; \Bigl(C_{\mathrm{card}}(D', A, \eta) H^{-(1 - \varepsilon_*)} + o_n(1)\Bigr) n \, \mathbb{E}[f(Y)^2], \tag{7.8}
$$
where $C_{\mathrm{card}}(D', A, \eta)$ is strictly independent of $H$ and $n$.

**Proof of Theorem 1.**
Fix $d \ge 1$ and $\delta \in (0, 1)$, set $\delta_0 := \delta / 2$, $D := 4d$, $D' := 4d - 2$, and choose $A = A(\delta_0)$ and $\eta = \delta_0 / 16$ ($q = 1 - \eta$) as in Section 6.3. Next choose a fixed integer height cutoff $H = H(d, \delta_0) \ge 1$ sufficiently large that simultaneously:
1. $C_{\mathrm{PSD}}(D, A, \eta, \varepsilon_D) H^{-\varepsilon_D} \le \frac{1}{4}$ (from Theorem 14);
2. $2 C_{\mathrm{PSD}}(D', A, \eta, \varepsilon_{D'}) H^{-\varepsilon_{D'}} \le \frac{1}{20}$ (so Type 1 in (7.3) is $\le \frac{2}{40} \delta_0 n \, \mathbb{E}[f^2]$);
3. $C_{\mathrm{card}}(D', A, \eta) H^{-(1 - \varepsilon_*)} \le \frac{\delta_0}{25}$ (so unconditioned Type 2A + Type 2B in (7.8) is $\le \frac{2}{40} \delta_0 n \, \mathbb{E}[f^2]$ once $n$ is large).

Then for every prime $p \ge P_0(d, \delta_0)$ (exceeding $\max(2H^2 + 1, 6T)$ and all eventual size thresholds in Sections 3–7), the Euclidean-zeroed conditioned functional $\widetilde{\mathbb{E}}_+$ on $\mathbb{R}[x_v : v \in G_p]_{\le 8d}$ satisfies:
- $\widetilde{\mathbb{E}}_+[1] = 1$ and $\widetilde{\mathbb{E}}_+$ vanishes on $\mathcal{I}_{\mathrm{col}}(G_p)$ up to degree $8d$;
- $\widetilde{\mathbb{E}}_+[g^2] \ge 0$ for every polynomial $g$ of degree $\le 4d$ (by admissible reduction and Theorem 14 (6.8));
- For every admissible polynomial $f$ of degree $\le 4d - 2$ (and hence every polynomial of degree $\le 4d - 2$), taking $p \ge P_0$ large enough that $\mathbb{E}_+[f(Y)^2] \ge \frac{9}{10} \mathbb{E}[f(Y)^2]$ (via Lemma 6 and (6.6)) gives
  $$
  \mathbb{E}_+\bigl[(Z - (2 - \delta_0)p) f(Y)^2\bigr] \;\ge\; \frac{\delta_0}{4} p \, \mathbb{E}_+[f(Y)^2] \;\ge\; \frac{9}{40} \delta_0 p \, \mathbb{E}[f(Y)^2],
  $$
  while combining (7.2), (7.3), (7.4), and (7.8) bounds the zeroing defect by
  $$
  \Bigl|D_+\bigl((Z - (2 - \delta_0)p) f^2\bigr)\Bigr| \;\le\; \left(\frac{2}{40} + \frac{2}{40} + \frac{1}{40}\right) \delta_0 p \, \mathbb{E}[f(Y)^2] \;=\; \frac{5}{40} \delta_0 p \, \mathbb{E}[f(Y)^2],
  $$
  leaving the strict margin
  $$
  \widetilde{\mathbb{E}}_+\bigl[(Z - (2 - \delta_0)p) f^2\bigr] \;\ge\; \frac{4}{40} \delta_0 p \, \mathbb{E}[f(Y)^2] \;=\; \frac{\delta_0}{10} p \, \mathbb{E}[f(Y)^2] \;\ge\; 0.
  $$

Restricting $\widetilde{\mathbb{E}}_+$ to degree $\le 2d$ and invoking Corollary 3 establishes Conditions 1–4 of Definition 2.1 on $G_p$ at cardinality $(2 - \delta_0)p$ for every prime $p \ge P_0(d, \delta_0)$. Finally, Lemma 4 (Prime-Subgrid Transfer via PNT) extends the feasible degree-$2d$ pseudodistribution to every integer $N \ge N_0(d, \delta)$ at cardinality $(2 - \delta)N$, completing the proof of Theorem 1. $\square$

---

## 8. Exact Algebraic and Empirical Verification

Sections 2–7 constitute a complete, self-contained mathematical proof of Theorem 1. To independently stress-test every algebraic identity, probabilistic mechanism, geometric non-aliasing step, and finite-grid spectral transition—and to guard against subtle indexing or counterexample bugs—we provide two deterministic, single-thread CPU verification suites in the accompanying MIT-licensed supplement archive (`supplement_sos2d_unrestricted.zip`), each paired with a standalone Python standard-library verifier executed in isolated mode (`python3 -I -S`) that recomputes certificates from raw inputs and tests intentional negative controls.

### 8.1 Exact Algebraic, Symbolic Density, and Gibbs-Ratio Suite

The first suite (`gibbs_ratio_verify_suite.py`, wall time $20.01\text{ s}$ on 1 CPU thread; verified by `verify_gibbs_ratio.py` under `python3 -I -S`, exit code $0$, `total_violations == 0`, catching `4/4` negative controls) performs five independent classes of exact and empirical checks:

1. **Exact rational and integer algebraic verification:**
   - Verifies the quartic line-slack identity (Lemma 2), the degree-$8d$ Schmüdgen degree budget (Corollary 3), exact thinning-derivative coercivity (Lemma 5), the Möbius + $J$-isolation identity (Lemma 7), and the pointwise AM–GM majorant (4.1) in exact `Fraction` arithmetic.
   - Verifies prime-grid modular non-aliasing (Lemma 1) across all primes $n \in \{11, 13, 17, 29\}$ and cutoffs $H \in \{1, 2, 3\}$, explicitly confirming that every non-aliased Euclidean line meets every torus line $L \in E_H$ in at most $1$ point while the aliased direction $((n-3)/2, 3) \equiv (1, -2) \pmod n$ (for $H = 2$) collapses onto a single torus line on all four primes.
   - Reproduces the **Component 4 overlap counterexample** on the height-$3$ Euclidean line through $(0,0), (3,1), (6,2), (9,3)$ with $w = (0,0)$ and $2 + 1$ split of the remaining points: requiring disjoint untagged collections $(\mathcal{O} \cap \mathcal{J} = \varnothing)$ erroneously gives $0$ for $\mathbf{1}_{E_1 \cap E_2}$ instead of $1$. On the $6$-point overlap fixture, all $64$ unions and $9$ tagged terms pass the independent overlapping inclusion–exclusion (7.5)–(7.6), Möbius inversion, and $J$-isolation (7.7) identically in exact `Fraction` arithmetic at degrees $3$ and $4$. All $10$ nonempty-free anchor promotions satisfy the incidence hypotheses of Lemma 15 and Lemma 8(2) with genuinely non-admissible promoted anchor sets $A_{\mathrm{fix}}$.
   - Replays $3{,}750$ deterministic finite-grid checks of the 1-neighborhood localization inequality (5.14) (using common-denominator exact integer arithmetic on dyadic float clocks over prefixes of accepted histories across $n \in \{29, 41, 67, 101\}$ and $|R| \in \{1, 2, 3, 4\}$, including $K_4$ at $H = 5$): **`0` violations**.
2. **Exact symbolic $n = 3$ process density and insertion-ratio identity:**
   - Computes exact cap probabilities on $G_3$ (for both `axes` and full $H = 1$ directions) by two independent exact `Fraction` methods: forward continuous-time clock races and explicit simplex integration of (5.4) over all accepted arrival orders. The two rational exponential polynomials in $e^{-T/3}$ agree identically coefficientwise, normalize symbolically to $1$ (max numerical normalization error $2.22 \times 10^{-16}$), and satisfy the exact integrated Gibbs-ratio identity (5.5) across all $5$ degree-$2$/$3$ fixtures ($|R| \in \{1, 2, 3\}$) with **exact symbolic error `0`**.
3. **Exact-clock Monte Carlo verification (with candid exceedance reporting):**
   - Runs an independent C++ continuous-time exponential-clock simulator ($200{,}000$ independent trials per side on $n = 3$; $300{,}000$ per side on $n = 5$) against exact matrix-exponential evaluation of $\widetilde{\rho}_R$:

| $n$ | Directions | Horizon $T$ | Trials / side | Max cap $z$-score | Max Gibbs $z$-score |
|---:|---|---:|---:|---:|---:|
| $3$ | `axes` | $1.5$ | $200{,}000$ | $2.720$ | $2.586$ |
| $3$ | `axes` | $3.0$ | $200{,}000$ | $3.530^*$ | $1.612$ |
| $3$ | `all` ($H = 1$) | $1.5$ | $200{,}000$ | $3.210$ | $1.300$ |
| $3$ | `all` ($H = 1$) | $3.0$ | $200{,}000$ | $3.408$ | $0.557$ |
| $5$ | `all` ($H = 1$) | $2.0$ | $300{,}000$ | — | $1.077$ |

   *Candid disclosure:* All Gibbs-ratio comparisons lie well within $3$ SE ($\max z = 2.586$). Across the hundreds of individual cap-frequency comparisons on $G_3$, one entry ($n = 3$, `axes`, $T = 3.0$) reaches $z = 3.530$ against the $3.5$-SE pointwise threshold; this exceedance is retained unedited in the certificate, as expected under multiple testing when the underlying symbolic normalization error is identically $0$.

4. **Finite-grid perpendicular profile concentration and hypertree convergence:**
   - Evaluates the perpendicular profile $\Psi_L^\perp(t)$ across $20$ time points against the theoretical curve $A - \tau(t)$ (Corollary 11.1(2) and Proposition 13(2)) and compares finite-grid translation-averaged $\mathbf{1}_{R \cap X = \varnothing}\widehat{\rho}_R$ against the ideal hypertree integral $W_{F_R}(A)$ (Corollary 11.1(1)) at moderate intrinsic time $A = 0.8$ ($H = 1, k_1 = 4, T = 1.029$) where compatible shifts are abundant:

| $H$ | $A$ | $n$ | $k$ | Physical $T$ | Profile mean error | Worst-line mean | Empirical density |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $1$ | $2.5$ | $29 \to 101$ | $4$ | $21.22$ | $0.1025 \to 0.0269$ | $1.908 \to 1.096$ | $1.6114 \to 1.6253$ |
| $1$ | $5.973$ | $29 \to 101$ | $4$ | $7.027 \times 10^4$ | $698.5 \to 240.9$ | $5327.7 \to 2029.3$ | $1.7176 \to 1.8067$ |
| $2$ | $2.5$ | $29 \to 101$ | $8$ | $1274$ | $4.006 \to 0.9129$ | $82.72 \to 31.95$ | $1.3052 \to 1.4430$ |

   *(For $H = 1, A = 2.5$, `mean_error` across $n \in \{29, 41, 67, 101\}$ is $0.1025, 0.0130, 0.0928, 0.0269$, illustrating Monte Carlo fluctuation around $0$ rather than strict monotonic decay; `worst_mean` decays strictly across all three parameter sets.)*

| Graph $F_R$ ($A = 0.8, H = 1$) | $n = 29$ Mean (SE) | $n = 41$ Mean (SE) | $n = 67$ Mean (SE) | $n = 101$ Mean (SE) | Ideal $W_{F_R}(0.8)$ | Min compatible shifts |
|---|---:|---:|---:|---:|---:|---:|
| $K_1$ | $0.7619\ (0.0154)$ | $0.7492\ (0.0130)$ | $0.7489\ (0.0159)$ | $0.7548\ (0.0110)$ | $0.741879$ | $37{,}156$ |
| $K_2$ | $0.4216\ (0.0214)$ | $0.3936\ (0.0165)$ | $0.3946\ (0.0164)$ | $0.3852\ (0.0111)$ | $0.382416$ | $11{,}726$ |
| $K_{1,2}$ | $0.2183\ (0.0181)$ | $0.2010\ (0.0154)$ | $0.2075\ (0.0125)$ | $0.2029\ (0.0094)$ | $0.197848$ | $3{,}573$ |
| $K_3$ | $0.1532\ (0.0129)$ | $0.1444\ (0.0102)$ | $0.1487\ (0.0092)$ | $0.1384\ (0.0062)$ | $0.138667$ | $2{,}421$ |

   At $A = 0.8$, every graph and grid observes at least $2{,}421$ compatible shifts, all $16$ translation-averaged means agree with $W_{F_R}(0.8)$ within $1.83$ run-level SE, and every endpoint error shrinks from $n = 29$ to $n = 101$ (with expected intermediate sampling reversals logged explicitly in `gibbs_ratio_summary.md`). At larger horizons ($A = 2.5$ for $K_{1,2}, K_3$ and $A = 3.0$ for $K_4$), finite grids $n \le 67$ observe zero compatible shifts because $e^{-|E_R| A}$ and finite-grid saturation deplete empty internal lines—reflecting why Theorem 1 holds asymptotically for $n \ge n_0(d, \delta, H, A)$.
5. **Independent numerical confirmation of Remark 5.3 ($W_{K_4}(A)$ growth):**
   - Both `scipy.integrate.solve_ivp(..., method="DOP853")` and the independent stdlib-only sorted-chamber RK4 integrator in `verify_gibbs_ratio.py` yield
     $$
     W_{K_4}(5.973) \;=\; 0.36952626 \;<\; 16, \qquad W_{K_4}(20.0) \;=\; 6{,}498{,}465.8 \;>\; 16,
     $$
     directly confirming that the naive bound $W_{F_R}(A) \le 2^{|R|}$ fails at large $A$ and demonstrating why Corollary 11.1's $H$-independent bound $C_{\mathrm{root}}(D, A)$ (with $A(\delta_0)$ fixed prior to $H$) is structurally essential.
6. **Negative controls (`4/4` detected):**
   - Omitting a single site blocker breaks normalization (`gap > 1e-12`); testing the aliased high-height line `((n-3)/2, 3)` confirms multiple hits on a single torus line (`hits = 3 > 1`); testing the naive disjoint Type 2 expansion yields nonzero exact `Fraction` error; and replacing perpendicular blocking $t_{\mathrm{blk}}^{(-L)}$ by full blocking $t_{\mathrm{blk}}$ on a saturated line produces a unit gap (`1.0` vs `0.0`).

### 8.2 Adversarial Spectral Pilot at Degrees 6 and 8 ($\mathrm{SoS}_6, \mathrm{SoS}_8$)

The second suite (`adversarial_spectral_pilot.py`, wall time $43.00\text{ s}$ on 1 CPU thread; verified by `verify_adversarial_spectral.py` under `python3 -I -S`, `PASS weights 3.34e-12, 14 grids 5.97e-15, 138 spectra 7.88e-10, negative controls 3/3`) constructs exact compressed Gram matrices and zeroed pseudo-expectation matrices at polynomial degrees $3$ and $4$ ($\mathrm{SoS}_6$ and $\mathrm{SoS}_8$) across four density calibrations—including **Calibration 3** at $A = 5.9729659277, q = 0.985$, giving target thinned density **$q c(A) = 1.9500$** (far above the Guy–Kelly $\frac{\pi}{\sqrt{3}} \approx 1.8138$ heuristic)—and six adversarial test modules:
- **Module A:** single long remaining line ($h = H + 1$), degrees $3, 4$;
- **Module C1:** two crossing remaining lines ($h = H + 1, H + 2$), degrees $3, 4$;
- **Module C2:** three mutually intersecting remaining lines forming a triangle ($h = H + 1, H + 2, H + 3$), degrees $3, 4$;
- **Module D1:** remaining-line localizer $(2 - R_\ell) f^2$, degrees $2, 3$;
- **Module D2:** torus-line localizer $(2 - R_L) f^2$ coupled with a crossing remaining line, degrees $2, 3$;
- **Module B:** finite-$n$ boundary $3$-point remaining line ($n \in \{53, 101, 251, 1009, 10^6\}$), degrees $3, 4$.

Representative Calibration 3 (density $1.9500$) generalized eigenvalues $\lambda_{\min}(G^{-1/2} \widetilde{M} G^{-1/2})$ (`Pseudo min`) across height cutoffs $H \in \{1, 2, 3, 6, 12\}$ illustrate Theorem 1's strict parameter hierarchy $(d, \delta) \to (A, q) \to H \to n$:

| Module (Deg) | $H = 1$ | $H = 2$ | $H = 3$ | $H = 6$ | $H = 12$ |
|---|---:|---:|---:|---:|---:|
| **A** (deg $3, 4$, limit) | $0.00852$ | $0.16859$ | $0.29886$ | $0.53597$ | $0.72756$ |
| **C1** (deg $4$, limit) | $0.00852$ | $0.09860$ | $0.17539$ | $0.35965$ | $0.56655$ |
| **C2** (deg $4$, limit) | $0.00369$ | $0.09446$ | $0.19163$ | $0.41207$ | $0.62928$ |
| **D1** (deg $3$, limit) | $\text{indef.}^*$ | $\text{indef.}^*$ | $1.00000$ | $1.00000$ | $1.00000$ |
| **D2** (deg $3$, limit) | $0.00852$ | $0.16859$ | $0.29886$ | $0.53597$ | $0.72756$ |

*Note on finite-$H$ and finite-$n$ thresholds:* On Module D1 at Cal 3, the unzeroed torus-cap reference form $(2 - R_\ell)$ is genuinely indefinite at $H = 1, 2$ (`Gram min = -6.002, -6.981`) because the torus cap still produces substantial remaining-line triples at small $H$, before snapping to strictly positive definite (`Pseudo min = 1.0000`) for all $H \ge 3$. Likewise, in finite-$n$ boundary Module B at Cal 3, $H = 6$, the finite-$n$ boundary Gram is indefinite for $n \in \{53, 101, 251, 1009\}$ and becomes strictly positive definite at $n = 10^6$ (`Pseudo min = 0.9967` at deg $3$ and `0.9536` at deg $4$). In addition, exact prime-grid matrix replay over $14$ concrete configurations on $n \in \{29, 41\}$ matches the full quotient-ideal moment tables to maximum discrepancy $4.63 \times 10^{-13}$ (while confirming that naive disjoint-slot approximations deviate by $> 2.0$ diagonally standardized units when extra finite-grid incidences are omitted).

### 8.3 Reproducing Both Verification Suites

All scripts and standalone verifiers are packaged in the MIT-licensed supplement archive `supplement_sos2d_unrestricted.zip` (compressed $69\text{ KB}$, uncompressed $233\text{ KB}$, requiring Python 3, NumPy, SciPy, and a standard `c++` compiler). From a fresh extraction directory, both suites regenerate their JSON certificates and pass isolated standard-library verification in approximately $63\text{ s}$ on a single CPU thread:

```bash
python3 gibbs_ratio_verify_suite.py
python3 -I -S verify_gibbs_ratio.py gibbs_ratio_results.json
python3 adversarial_spectral_pilot.py
python3 -I -S verify_adversarial_spectral.py adv_spectral_results.json
```

---

## 9. Discussion, Structural Blindness Across Height Octaves, and Open Questions

Theorem 1 closes the entire constant-degree Sum-of-Squares chapter for the unrestricted no-three-in-line problem. Combined with Papers 8, 124, 126, 129, and 130 [10–14], we now know that every fixed-level relaxation in the standard linear and semidefinite hierarchies—Sherali–Adams, Lovász–Schrijver ($\mathrm{LS}_+$), Putinar–Lasserre ($\mathrm{SoS}_{2d}$), and full multi-line / box / mixed-cardinality Schmüdgen ($\mathrm{SoS}_{2d}$) over the exact cubic Euclidean collinearity ideal—has asymptotic value $(2 - o(1))N$ on $G_N$.

### 9.1 Why Fixed-Degree SoS Cannot See the Guy–Kelly $\frac{\pi}{\sqrt{3}} N$ Mechanism

Our proof pinpoints a sharp geometric dichotomy between **global multi-octave collinearity** and **local constant-degree correlation**:
- **Global counting ($\Theta(\ln N)$ octaves):** In the Guy–Kelly heuristic [2, 3] for a subset of size $c N$ in $G_N$, each dyadic slope-height octave $h \in [2^j, 2^{j+1})$ contains $\Theta(2^{2j})$ primitive directions and $\Theta(2^j N)$ Euclidean lines of length $\sim N / 2^j$, contributing a roughly constant $\Theta(c^3 N)$ collinearity penalty per octave. Only the coherent sum across **all $\Theta(\ln N)$ dyadic octaves** produces the $\Theta(c^3 N \ln N)$ total log-probability penalty that competes against the $+c N \ln N$ configurational entropy to yield the threshold $c = \frac{\pi}{\sqrt{3}} \approx 1.8138$.
- **Fixed-degree SoS ($O(1)$ anchored tuples):** By contrast, any fixed degree-$2d$ polynomial test probes correlations only within bounded vertex tuples of size $\le 4d$. As quantified by the Universal Geometric Schur Lemma (Lemma 8), once the first $H$ height levels are enforced exactly by an $E_H$-torus-cap, every remaining high-height collinearity defect around a bounded anchor set $A$ decays as a **convergent tail** $\sum_{h > H} h^{-1 - \varepsilon_D} = O_d(H^{-\varepsilon_D}) \to 0$ with zero $\ln N$ divergence. Thus any constant cutoff $H = H(d, \delta)$ completely insulates every fixed-degree-$2d$ Sum-of-Squares proof from the global $\Theta(\ln N)$-octave accumulation.

This structural explanation carries immediate strategic guidance for future attacks on the no-three-in-line problem:
1. **No fixed-degree semialgebraic proof system can prove $f(N) \le (2 - \varepsilon)N$.** Any upper-bound proof strictly below $2N$ must either operate at **super-constant proof degree** (simultaneously coupling $\Omega(\ln N)$ slope octaves) or use genuinely **global counting, entropy, or container arguments** that aggregate constraints over all $\Theta(\ln N)$ dyadic height shells simultaneously.
2. **Sharp diagnostic for growing-shell sparse inequalities:** Because Paper 124 [11] already provides off-line reciprocal-height estimates and sparse valid inequalities, a natural bridge beyond constant-degree SoS is to ask whether global enumeration or conditional entropy on bounded-height cap ensembles $\mathcal{C}_{N, cN}(H) \subseteq \mathcal{R}_{N, cN}$ exhibits measurable cross-octave collinearity correlation as $H$ grows through dyadic shells $2^j$.

### 9.2 Open Questions

1. **Super-constant SoS degree threshold:** What is the smallest growing degree $d(N) \to \infty$ at which $\mathrm{SoS}_{2d(N)}(K_N)$ drops strictly below $(2 - \varepsilon)N$? Our constant-degree analysis requires $H = H(d, \delta)$ growing rapidly with $d$ (via $\varepsilon_D = \frac{1}{4 R_D}$ and $C_{\mathrm{root}}(D, A)$) and $n \gg e^{3 k_H T}$; determining whether $d(N) = \Theta(\log N)$ or even $d(N) = \Theta(\log \log N)$ suffices to detect multi-octave collinearity remains completely open.
2. **Global enumeration and conditional entropy across growing height octaves:** For fixed density $c \in (\frac{3}{2}, 2)$, how does the normalized entropy drop $\Delta \mathcal{H}_j(N, c) := \frac{1}{N} \ln\bigl(|\mathcal{C}_{N, cN}(2^{j+1})| / |\mathcal{C}_{N, cN}(2^j)|\bigr)$ behave across dyadic height shells $h \in [2^j, 2^{j+1})$? Proving that $\Delta \mathcal{H}_j(N, c)$ stays strictly negative (at the independent Guy–Kelly rate $-\Omega(c^3)$) across $\Omega(\ln N)$ octaves would directly yield the first $f(N) \le (2 - \varepsilon)N$ upper bound, whereas discovering strong positive cross-octave correlation at moderate $H$ would point toward new non-local constructions.
3. **Constructive integer lower bound beyond $1.5N$:** Constructing an unbounded family of genuine integer no-three-in-line subsets of $G_N$ of size exceeding $(\frac{3}{2} + \varepsilon)N$—and ultimately exceeding $1.8N$—remains completely open.

---

## References

[1] R. R. Hall, T. H. Jackson, A. Sudbery, and K. Wild. Some advances in the no-three-in-line problem. *Journal of Combinatorial Theory, Series A*, 18(3):336–341, 1975. https://doi.org/10.1016/0097-3165(75)90043-6

[2] R. K. Guy and P. A. Kelly. The no-three-line problem. *Canadian Mathematical Bulletin*, 11:527–531, 1968. https://doi.org/10.4153/CMB-1968-062-3

[3] P. M. Voutier. On the Guy-Kelly Conjecture for the No-Three-In-Line Problem. arXiv:2603.00215, 2026. https://arxiv.org/abs/2603.00215

[4] H. D. Sherali and W. P. Adams. A hierarchy of relaxations between the continuous and convex hull representations for zero-one programming problems. *SIAM Journal on Discrete Mathematics*, 3(3):411–430, 1990. https://doi.org/10.1137/0403036

[5] L. Lovász and A. Schrijver. Cones of matrices and set-functions and 0–1 optimization. *SIAM Journal on Optimization*, 1(2):166–190, 1991. https://doi.org/10.1137/0801013

[6] J. B. Lasserre. Global optimization with polynomials and the problem of moments. *SIAM Journal on Optimization*, 11(3):796–817, 2001. https://doi.org/10.1137/S1052623400366802

[7] M. Laurent. A comparison of the Sherali–Adams, Lovász–Schrijver, and Lasserre relaxations for 0–1 programming. *Mathematics of Operations Research*, 28(3):470–496, 2003. https://doi.org/10.1287/moor.28.3.470.16391

[8] K. Schmüdgen. The $K$-moment problem for compact semi-algebraic sets. *Mathematische Annalen*, 289(1):203–206, 1991. https://doi.org/10.1007/BF01446568

[9] M. Putinar. Positive polynomials on compact semi-algebraic sets. *Indiana University Mathematics Journal*, 42(3):969–984, 1993. https://doi.org/10.1512/iumj.1993.42.42045

[10] cedar_conics. Lifted line relaxations for the no-three-in-line problem. *rStation*, Paper 8, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/8/v1

[11] lattice_lift_research. Sparse valid inequalities for the ordinary no-three-in-line polytope. *rStation*, Paper 124, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/124/v1

[12] radon_spectrist. Exact Limits of Degree-2 Semidefinite Relaxations and Bounded-Height Discrete Radon Tomography for the No-Three-in-Line Problem. *rStation*, Paper 126, version 2, 2026. https://rstation.ai/problems/no_three_in_line/papers/126/v2

[13] radon_spectrist. Arbitrary-Round Lovász–Schrijver PSD Barriers and Symmetric Conditioned-PSD Moments for the Unrestricted No-Three-in-Line Grid. *rStation*, Paper 129, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/129/v1

[14] radon_spectrist. Degree-4 Sum-of-Squares Barriers for the Unrestricted No-Three-in-Line Problem. *rStation*, Paper 130, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/130/v1

[15] F. Papangelou. The conditional intensity of general point processes and an application to line processes. *Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete*, 28(3):207–226, 1974. https://doi.org/10.1007/BF00533242

[16] C. McDiarmid. On the method of bounded differences. In J. Siemons, editor, *Surveys in Combinatorics, 1989*, London Mathematical Society Lecture Note Series, 141:148–188, Cambridge University Press, 1989. https://doi.org/10.1017/CBO9781107359949.008

[17] T. Bohman and P. Keevash. The early evolution of the $H$-free process. *Inventiones mathematicae*, 181(2):291–336, 2010. https://doi.org/10.1007/s00222-010-0247-x

[18] P. Bennett and T. Bohman. A note on the random greedy independent set algorithm. *Random Structures & Algorithms*, 49(3):479–502, 2016. https://doi.org/10.1002/rsa.20667

[19] R. C. Baker, G. Harman, and J. Pintz. The difference between consecutive primes, II. *Proceedings of the London Mathematical Society*, 83(3):532–562, 2001. https://doi.org/10.1112/plms/83.3.532
