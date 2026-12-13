# A Clock-Free Terminal-Point Existence Lemma and Unconditional Continuum Ceiling Below 1.85 for Causal No-Three-in-Line Constructions

## 1. Introduction

For an integer $n \ge 2$, the no-three-in-line problem asks for the maximum size $f(n)$ of a subset $S \subseteq G_n = \{0, \dots, n-1\}^2$ containing no three collinear points. Guy and Kelly's heuristic [1] (with corrected constant $\pi/\sqrt{3} \approx 1.81380$; see [6]) predicts $f(n) \sim (\pi/\sqrt{3}) n$, while Flammenkamp's exhaustive and symmetric searches [3] find $2n$-sets for all $n \le 46$ and selected larger sizes up to $n = 78$. On the provable lower-bound side, Hall, Jackson, Sudbery, and Wild [2] established $f(n) \ge (3/2 - o(1))n$ via a modular hyperbola, and recent causal-wavefront lifting methods pushed the asymptotic lower bound to $1.50501n$ (`no_three_in_line_133` v2 [5]), $1.5050371n$ (Prellberg [4], Theorem 1), $1.51206n$ (`[A2026]` [10]), and $1.53002475n$ (`no_three_in_line_135` v2 [7]).

These lifting theorems share a common continuum sufficient criterion: a nonnegative density $\rho \in L^\infty([0,1]^2)$ of mass $M(\rho) = \iint_{[0,1]^2} \rho(x, y)\,dx\,dy$ and a measurable site ordering (clock) $T : [0,1]^2 \to \mathbb{R}$ must satisfy
1. Primitive lattice line capacities $\mu_v(\ell; \rho) \le 2$ (in particular, axis-aligned rows/columns and $\pm 1$ diagonals), and
2. The causal blocking condition $K_{<T}[\rho](p) \le 1$ almost everywhere on $\{\rho > 0\}$, where
$$K_{<T}[\rho](p) := \frac{3}{\pi^2} \int_0^\pi \left( \int_{\mathbb{R}} \rho(p + s e_\theta)\, \mathbf{1}_{\{T(p + s e_\theta) < T(p)\}}\, ds \right)^2 d\theta,$$
with $\rho$ extended by $0$ outside $[0,1]^2$ and $e_\theta = (\cos\theta, \sin\theta)$.

Three prior papers mapped progressively sharper obstructions to this continuum criterion:
- **`no_three_in_line_134` v2 [6]:** Established the order-independent cubic Radon energy identity $\iint_{[0,1]^2} \rho K_{<T}[\rho]\,dx\,dy = \mathcal{E}_3[\rho] := \frac{1}{\pi^2}\int_0^\pi \int_{\mathbb{R}} (R\rho)^3\,ds\,d\theta$ for linewise atomless clocks, yielding $M(\rho) < 1.869$ from line caps and $\mathcal{E}_3[\rho] \le M(\rho)$ alone.
- **`no_three_in_line_136` v2 [8]:** Added the full-kernel constraint $K_{\mathrm{full}}[\rho](q) \le 1$ at a prescribed terminal point $q$ (corner or edge midpoint) to certify $M(\rho) < 1866465/2^{20} < 1.78$ for every coordinatewise-monotone tie-free clock, explicitly leaving general terminal points open.
- **`no_three_in_line_138` v1 [9]:** Certified pencil-only bounds $M(\rho) < 1.715$ uniformly along the affine segment of clocks between `no_three_in_line_133` and `no_three_in_line_135`.

What remained open was whether an *arbitrary* non-monotone site ordering $T$—possibly terminating in the interior of $[0,1]^2$ or breaking $D_4$ symmetry—could evade the prescribed-terminal-point obstruction of [8].

### Summary of Main Results

1. **Theorem 1 (`[EXACT]` — Terminal-Point Existence Lemma):** For any measurable $\rho \ge 0$ on $[0,1]^2$ with $M(\rho) > 0$ and any measurable $T : [0,1]^2 \to \mathbb{R}$ satisfying $K_{<T}[\rho] \le 1$ $\rho\,dx$-almost everywhere and $\rho = 0$ almost everywhere on $\{T = t^*\}$ ($t^* = \operatorname{ess\,sup}_{\rho\,dx} T$), there exists $q$ in the closed essential support of $\rho$ (within $[0,1]^2$) such that the full (unrestricted) pencil kernel satisfies $K_{\mathrm{full}}[\rho](q) \le 1$.
2. **Theorem 2 (`[BOUNDED CERTIFICATE]` — Unconditional Continuum Ceiling Below $1.85$):** Every measurable $\rho \ge 0$ on $[0,1]^2$ satisfying the four primitive line caps (rows, columns, and $\pm 1$ diagonals $\le 2$), $\mathcal{E}_3[\rho] \le M(\rho)$, and $\inf_{q \in [0,1]^2} K_{\mathrm{full}}[\rho](q) \le 1$ satisfies
   $$M(\rho) \le \frac{2959971413}{1600000000} = 1.849982133125 < \frac{37}{20} = 1.85.$$
   Certified over the entire fundamental triangle $\Delta = \{0 \le q_y \le q_x \le 1/2\}$ via `133` dyadic leaf boxes (`42` at $(n, s) = (32, 48)$ and `91` at $(64, 96)$, maximum depth `5`) and verified in exact rational arithmetic by standalone `python3 -I -S` replay.
3. **Proposition 3 (`[EXACT]` — Conditional 4-Parity Inheritance and Sharp Single-Class Factor):** For a measurable 4-parity profile $(\rho_0, \rho_1, \rho_2, \rho_3) \ge 0$ with equal-weight mean $\bar{\rho} = \frac{1}{4}\sum_{c=0}^3 \rho_c$, if the class-average full kernel at a common point $q^*$ satisfies $\frac{1}{4}\sum_{c=0}^3 K^{(4)}_{\mathrm{full}}[\rho](c, q^*) \le 1$ (and the paired line caps and cubic energy bound hold), then $K_{\mathrm{full}}[\bar{\rho}](q^*) \le 1$ and Theorem 2 applies directly to $M(\bar{\rho})$. Conversely, if only a single class $c^*$ satisfies $K^{(4)}_{\mathrm{full}}[\rho](c^*, q^*) \le 1$, then $K_{\mathrm{full}}[\bar{\rho}](q^*) \le \frac{9}{4} K^{(4)}_{\mathrm{full}}[\rho](c^*, q^*)$ with sharp factor $9/4$.

**Scope and False-Negative Guard.** Theorem 2 bounds the continuum causal-wavefront sufficient criterion and remains above $1.8$; it neither constructs an unbounded $> 1.8n$ family nor proves that such a family is impossible. In particular, it applies strictly to causal/locally-Markov constructions obeying $K_{<T}[\rho] \le 1$, and must never be interpreted as an obstruction to non-Markov $2n$-caps. Both the terminal-level $\rho$-nullness hypothesis (Theorem 1) and the linewise no-atoms condition (energy identity [6]) remain necessary.

---

## 2. Proof of Theorem 1 (Terminal-Point Existence) and Energy Identity

Throughout, we fix Borel representatives of $\rho \ge 0$ (extended by $0$ outside $[0,1]^2$) and $T : [0,1]^2 \to \mathbb{R}$. For any measurable $f \ge 0$ on $\mathbb{R}^2$ supported in $[0,1]^2$ and any $p \in [0,1]^2$, define
$$R_p f(\theta) := \int_{\mathbb{R}} f(p + s e_\theta)\,ds, \qquad K_{\mathrm{full}}[f](p) := \frac{3}{\pi^2} \int_0^\pi (R_p f(\theta))^2\,d\theta.$$

**Well-definedness and measurability in $\theta$.** For fixed $p$, polar coordinates $(s, \theta) \mapsto p + s e_\theta$ on $(\mathbb{R} \setminus \{0\}) \times [0, \pi)$ are a smooth bijection onto $\mathbb{R}^2 \setminus \{p\}$, and $\{s = 0\}$ is null. Thus $(s, \theta) \mapsto f(p + s e_\theta)$ is measurable, and Tonelli's theorem makes $\theta \mapsto R_p f(\theta)$ measurable. Moreover, if $Z \subset \mathbb{R}^2$ has 2D Lebesgue measure $|Z| = 0$, then
$$\int_0^\pi \int_{\mathbb{R}} \mathbf{1}_Z(p + s e_\theta)\,|s|\,ds\,d\theta = |Z| = 0.$$
Hence $\mathbf{1}_Z(p + s e_\theta) = 0$ for $(|s|\,ds\,d\theta)$-a.e. $(s, \theta)$, and therefore for $(ds\,d\theta)$-a.e. $(s, \theta)$ since $\{s = 0\}$ is null. By Fubini's theorem, for almost every $\theta \in [0, \pi)$, the 1D slice of $Z$ along the line $L(p, \theta) = \{p + s e_\theta : s \in \mathbb{R}\}$ has 1D measure zero. Consequently, $K_{\mathrm{full}}[f](p)$ depends only on the 2D a.e. equivalence class of $f$.

**Theorem 1 (Terminal-Point Existence Lemma).** *Let $\rho : [0,1]^2 \to [0, \infty]$ be measurable with $M = \iint_{[0,1]^2} \rho\,dx\,dy > 0$, and let $T : [0,1]^2 \to \mathbb{R}$ be measurable with $t^* := \operatorname{ess\,sup}_{\rho\,dx} T \in (-\infty, +\infty]$. Suppose that:*
*(i) there exists a set $N \subseteq [0,1]^2$ with $\iint_N \rho\,dx\,dy = 0$ such that $K_{<T}[\rho](p) \le 1$ for every $p \in [0,1]^2 \setminus N$; and*
*(ii) $\rho = 0$ almost everywhere on $\{T = t^*\}$ (in particular, this holds whenever $|\{T = t^*\}| = 0$).*
*Then there exists a point $q$ in the closed essential support of $\rho$ (within $[0,1]^2$) such that $K_{\mathrm{full}}[\rho](q) \le 1$.*

*Proof.*
1. **Choosing the sequence $(q_k)$.** Because $M > 0$, we have $t^* > -\infty$ ($t^* = +\infty$ requires no separate case). Choose a strictly increasing sequence $t_k \uparrow t^*$. For every $k \ge 1$, since $t_k < t^*$, the definition of essential supremum gives $\iint_{\{T > t_k\}} \rho\,dx\,dy > 0$. By definition of $t^*$, the set $\{T > t^*\}$ is $\rho\,dx$-null, and by hypothesis (ii) the set $\{T = t^*\}$ is also $\rho\,dx$-null. Furthermore, the set $D$ of Lebesgue density points of $\{\rho > 0\}$ carries full $\rho\,dx$-mass (by Lebesgue's density theorem), while $N$ has $\rho\,dx$-mass $0$. Therefore
   $$\iint_{\{t_k < T < t^*\} \cap D \setminus N} \rho\,dx\,dy > 0.$$
   Inductively, we may pick $q_k \in D \setminus N$ with $\max(t_k, T(q_{k-1})) < T(q_k) < t^*$ (and $t_1 < T(q_1) < t^*$). Then $T(q_k)$ is strictly increasing with $T(q_k) \uparrow t^*$, $K_{<T}[\rho](q_k) \le 1$ for all $k$, and every $q_k$ belongs to the closed essential support of $\rho$ in $[0,1]^2$. By compactness of $[0,1]^2$, pass to a subsequence (still denoted $q_k$) converging to some $q$ in the closed essential support of $\rho$.
2. **Monotone truncation and comparison.** For $R > 0$ and $k_0 \ge 1$, set $\rho_R := \min(\rho, R)$ and $E_{k_0} := \{x \in [0,1]^2 : T(x) < T(q_{k_0})\}$, and define $f_{R, k_0} := \rho_R \mathbf{1}_{E_{k_0}}$. For every $k \ge k_0$, we have $T(q_{k_0}) \le T(q_k)$, so $E_{k_0} \subseteq \{T < T(q_k)\}$ pointwise, and $0 \le f_{R, k_0} \le \rho \mathbf{1}_{\{T < T(q_k)\}}$. Since all integrands are nonnegative,
   $$K_{\mathrm{full}}[f_{R, k_0}](q_k) \le K_{<T}[\rho](q_k) \le 1 \qquad \text{for all } k \ge k_0.$$
3. **Continuity of $p \mapsto K_{\mathrm{full}}[f](p)$ for bounded compactly supported $f$.** Let $f = f_{R, k_0}$, extended by $0$ to $\mathbb{R}^2$; then $0 \le f \le R$ and $f \in L^1(\mathbb{R}^2)$. For any $p, p' \in [0,1]^2$ and any $\varepsilon > 0$, split the $s$-integral at $|s| < \varepsilon$ and $|s| \ge \varepsilon$:
   - For $|s| < \varepsilon$, $\int_0^\pi \int_{|s| < \varepsilon} |f(p + s e_\theta) - f(p' + s e_\theta)|\,ds\,d\theta \le 4\pi \varepsilon \|f\|_\infty$.
   - For $|s| \ge \varepsilon$, substitute $x = s e_\theta$ ($s \in \mathbb{R}$, $\theta \in [0, \pi)$), which parametrizes $\mathbb{R}^2 \setminus \{0\}$ once with $ds\,d\theta = dx / |x|$. Hence
     $$\int_0^\pi \int_{|s| \ge \varepsilon} |f(p + s e_\theta) - f(p' + s e_\theta)|\,ds\,d\theta = \int_{|x| \ge \varepsilon} \frac{|f(p + x) - f(p' + x)|}{|x|}\,dx \le \varepsilon^{-1} \|f(p + \cdot) - f(p' + \cdot)\|_{L^1(\mathbb{R}^2)}.$$
   By continuity of translation in $L^1(\mathbb{R}^2)$, sending $p' \to p$ and then $\varepsilon \downarrow 0$ yields $\|R_{p'} f - R_p f\|_{L^1([0, \pi))} \to 0$. Since $f$ is supported in $[0,1]^2$ of diameter $\sqrt{2}$, we have $0 \le R_p f(\theta) \le C := \sqrt{2}\|f\|_\infty$ uniformly in $(p, \theta)$, so
   $$\left| \|R_{p'} f\|_{L^2}^2 - \|R_p f\|_{L^2}^2 \right| \le 2C \|R_{p'} f - R_p f\|_{L^1} \to 0 \quad \text{as } p' \to p.$$
   Therefore $K_{\mathrm{full}}[f_{R, k_0}](q) = \lim_{k \to \infty} K_{\mathrm{full}}[f_{R, k_0}](q_k) \le 1$.
4. **Monotone limits $k_0 \to \infty$ and $R \to \infty$.** As $k_0 \to \infty$, the increasing union $\bigcup_{k_0} E_{k_0}$ equals $\{T < t^*\}$ (the whole square when $t^* = +\infty$). Its complement in $[0,1]^2$ is $\{T = t^*\} \cup \{T > t^*\}$. By hypothesis (ii) and the definition of $t^*$, both $\{T = t^*\}$ and $\{T > t^*\}$ are $\rho\,dx$-null, meaning $\rho \mathbf{1}_{\{T \ge t^*\}} = 0$ 2D-almost everywhere, and hence $\rho_R \mathbf{1}_{\{T < t^*\}} = \rho_R$ 2D-almost everywhere. By the polar null-set property proved above, for almost every $\theta \in [0, \pi)$ we have $f_{R, k_0}(q + s e_\theta) \uparrow \rho_R(q + s e_\theta)$ for $ds$-a.e. $s \in \mathbb{R}$, and then $\rho_R(q + s e_\theta) \uparrow \rho(q + s e_\theta)$ as $R \to \infty$. Applying the Monotone Convergence Theorem twice (first to the inner $s$-integrals for a.e. $\theta$, then to their squares in $\theta$) gives
   $$K_{\mathrm{full}}[\rho](q) = \lim_{R \to \infty} \lim_{k_0 \to \infty} K_{\mathrm{full}}[f_{R, k_0}](q) \le 1. \qquad \square$$

*Remark (Necessity of hypothesis (ii)).* If $T$ is constant, then $\{T < T(p)\} = \emptyset$ and $K_{<T}[\rho] \equiv 0$ for every $\rho$, whereas $K_{\mathrm{full}}[\rho](q) \le 1$ fails for large constant densities. Thus the $\rho$-nullness of $\{T = t^*\}$ cannot be omitted.

**Order-Independent Cubic Energy Identity.** As proved in `no_three_in_line_134` v2 [6] (Theorem 1), if the pushforward of $\rho\,d\mathcal{H}^1$ along almost every line has no atoms under $T$, then $\iint_{[0,1]^2} \rho(x) K_{<T}[\rho](x)\,dx = \mathcal{E}_3[\rho] := \frac{1}{\pi^2} \int_0^\pi \int_{\mathbb{R}} (R\rho)^3\,ds\,d\theta$. Under $K_{<T}[\rho] \le 1$ $\rho\,dx$-a.e., this immediately yields $\mathcal{E}_3[\rho] \le M(\rho)$.

---

## 3. Continuum Weak Dual and Exact Rational Certification (Theorem 2)

### 3.1 Slope-Chart Parametrization and Weak-Dual Formulation

By $D_4$ symmetry of $[0,1]^2$, the four primitive line-cap families (rows, columns, and $\pm 1$ diagonals), the cubic Radon energy $\mathcal{E}_3[\rho]$, and the full pencil kernel $K_{\mathrm{full}}[\rho](q)$, we may assume without loss of generality that the terminal point $q$ from Theorem 1 lies in the fundamental triangle $\Delta = \{0 \le q_y \le q_x \le 1/2\}$.

We parametrize Euclidean lines in two disjoint slope charts covering $[0, \pi)$ up to the null set $\theta \in \{\pi/4, 3\pi/4\}$:
- **Chart 0** ($|\tan\theta| \le 1$, slope $m = \tan\theta \in [-1, 1]$): lines $y = m x + b$ with $b \in [-1, 2]$. Writing $R^{(0)}\rho(m, b) := \int_{\mathbb{R}} \rho(x, mx + b)\,dx$, the Euclidean Radon integral satisfies $R\rho(\theta, s) = \sqrt{1 + m^2}\,R^{(0)}\rho(m, b)$ with $ds\,d\theta = (1 + m^2)^{-3/2}\,db\,dm$, so $(R\rho)^3\,ds\,d\theta = (R^{(0)}\rho(m, b))^3\,db\,dm$ with exact Jacobian cancellation. Similarly, for a ray through $q = (q_x, q_y)$, $R_q\rho(\theta) = \sqrt{1 + m^2}\,R^{(0)}\rho(m, q_y - m q_x)$ and $d\theta = (1 + m^2)^{-1}\,dm$, so $(R_q\rho(\theta))^2\,d\theta = (R^{(0)}\rho(m, q_y - m q_x))^2\,dm$.
- **Chart 1** ($|\cot\theta| < 1$, slope $m = \cot\theta \in [-1, 1]$): symmetrically, lines $x = m y + b$ with $R^{(1)}\rho(m, b) := \int_{\mathbb{R}} \rho(my + b, y)\,dy$.

Fix a terminal box $Q \subseteq \Delta$ and nonnegative Borel dual multipliers:
1. **Primitive line-cap multiplier $U(x, y)$:** Nonnegative piecewise-linear functions $u_1, u_2$ on $[0, 1]$, $u_3$ on $[0, 2]$ (for $1 + x - y$), and $u_4$ on $[0, 2]$ (for $x + y$), defining
   $$U(x, y) := u_1(x) + u_2(y) + u_3(1 + x - y) + u_4(x + y).$$
   By Tonelli's theorem and the unit-Jacobian shear $(x, y) \mapsto (x, x \mp y)$, any $\rho \ge 0$ with all row, column, and $\pm 1$ diagonal integrals $\le 2$ satisfies
   $$\iint_{[0,1]^2} \rho(x, y)\,U(x, y)\,dx\,dy \le 2\left(\int_0^1 u_1 + \int_0^1 u_2 + \int_0^2 u_3 + \int_0^2 u_4\right).$$
2. **Terminal pencil multiplier $W_q(x, y)$:** Nonnegative step functions $z_0, z_1 : [-1, 1] \to [0, \infty)$ on $s$ uniform slope bins per chart, defining
   $$W_q(x, y) := \begin{cases} \dfrac{z_0\!\left(\frac{y - q_y}{x - q_x}\right)}{|x - q_x|} & \text{if } |y - q_y| < |x - q_x|, \\[8pt] \dfrac{z_1\!\left(\frac{x - q_x}{y - q_y}\right)}{|y - q_y|} & \text{if } |x - q_x| < |y - q_y|, \end{cases}$$
   and $0$ on the null set $|x - q_x| = |y - q_y|$. On $|y - q_y| < |x - q_x|$, substituting $y = q_y + m(x - q_x)$ ($dy = |x - q_x|\,dm$) cancels $|x - q_x|^{-1}$ exactly, and symmetrically on $|x - q_x| < |y - q_y|$. Cauchy--Schwarz yields
   $$\iint_{[0,1]^2} \rho(x, y)\,W_q(x, y)\,dx\,dy \le \|z\|_{L^2} \left(\frac{\pi^2}{3} K_{\mathrm{full}}[\rho](q)\right)^{1/2} \le \frac{\pi}{\sqrt{3}}\|z\|_{L^2},$$
   where $\|z\|_{L^2}^2 = \int_{-1}^1 (z_0(m)^2 + z_1(m)^2)\,dm$.
3. **Piecewise-linear cubic Young energy multipliers $E_k(x, y)$ and penalty $P(w_k)$:** For $k = 1, \dots, K$, let $\lambda_k \ge 0$ and let $w_k^{(t)}(m, b) \ge 0$ ($t \in \{0, 1\}$) be constant in $m$ on each of $\mathrm{es}$ disjoint uniform slope bins $I_r \subset [-1, 1]$ of width $2/\mathrm{es}$ and piecewise linear in $b$ on uniform intercept knots $b_j = -1 + j/h$ ($j = 0, \dots, 3h$). Define the dual energy kernel and Young penalty by
   $$E_k(x, y) := \int_{-1}^1 w_k^{(0)}(m, y - mx)\,dm + \int_{-1}^1 w_k^{(1)}(m, x - my)\,dm,$$
   $$P(w_k) := \frac{2\pi}{3\sqrt{3}} \sum_{t \in \{0, 1\}} \int_{-1}^1 \int_{-1}^2 \left(w_k^{(t)}(m, b)\right)^{3/2} db\,dm.$$
   For every $f = R^{(t)}\rho(m, b) \ge 0$ and $w \ge 0$, maximizing $fw - f^3/\pi^2$ over $f \ge 0$ gives the exact Young inequality $w f \le \frac{1}{\pi^2} f^3 + \frac{2\pi}{3\sqrt{3}} w^{3/2}$. Integrating over both charts without double counting gives
   $$\iint_{[0,1]^2} \rho(x, y)\,E_k(x, y)\,dx\,dy \le \mathcal{E}_3[\rho] + P(w_k) \le M(\rho) + P(w_k).$$
   Because $w_k^{(t)}(m, \cdot) \ge 0$ is affine on each subinterval $[b_j, b_{j+1}]$ and $w \mapsto w^{3/2}$ is convex, the composite trapezoid rule upper-bounds $P(w_k)$ rigorously.

4. **Pointwise pixelwise affine minorants:** On each spatial pixel $P = [x_0, x_1] \times [y_0, y_1]$ of an $n \times n$ grid:
   - $U(x, y)$ is affine on each of the four quarter-triangles formed by the pixel diagonals, so checking its four corners and center controls $U$ everywhere on $P$.
   - $W_q(x, y)$ is lower-bounded uniformly over $(x, y) \in P$ and $q \in Q$ by taking the minimum of $z_t$ over each reachable slope-bin range and replacing $|x - q_x|^{-1}$ (or $|y - q_y|^{-1}$) by an affine supporting tangent of the convex function $d \mapsto 1/d$.
   - $E_k(x, y)$ is evaluated exactly at the four pixel corners via the exact integer antiderivative of $w_k^{(t)}$ (switching to the exact limit $(m_1 - m_0) w_k^{(0)}(y)$ at $x = 0$ in chart 0, and $(m_1 - m_0) w_k^{(1)}(x)$ at $y = 0$ in chart 1). Decomposing $w_k^{(t)}$ into its affine part plus hinges $\frac{\Delta_r}{2}|b - b_r|$ at interior knots, dropping $\Delta_r \le 0$ terms by Jensen's inequality, bounding $\Delta_r > 0$ bilinear error on the open dwell interval by $L/2$ with $L = (1 + |m|_{\max})\delta$, and replacing bilinear interpolation $B(u, v) = e_{00} + (e_{10} - e_{00})u + (e_{01} - e_{00})v + S u v$ ($S = e_{00} + e_{11} - e_{10} - e_{01}$) by its exact affine minorant $(e_{00} - \max(0, S/2)) + (e_{10} - e_{00} + S/2)u + (e_{01} - e_{00} + S/2)v$ (which satisfies $B(u, v) - A(u, v) = \max(0, S/2) + S(uv - \frac{u+v}{2}) \ge 0$ on $[0, 1]^2$) yields a valid pointwise affine lower bound on $P$.

Whenever the combined dual test function $\Phi_q(x, y) := U(x, y) + W_q(x, y) + \sum_{k=1}^K \lambda_k (E_k(x, y) - 1)$ satisfies $\Phi_q(x, y) \ge 1 - \delta_i$ on every pixel in column $i$ for all $q \in Q$ (paying the column-wise residual deficit $\delta_i \ge 0$ via the column-cap bound $\int_{x \in \mathrm{col}\,i} \rho \le 2/n$), integrating against $\rho \ge 0$ yields an explicit upper bound $M(\rho) \le B(Q)$.

### 3.2 Certificate Architecture and Exact Rational Replay (`[BOUNDED CERTIFICATE]`)

To certify $M(\rho) < 37/20 = 1.85$ uniformly over $\Delta$, we build an adaptive dyadic quadtree starting from $[0, 1/2]^2$, recursively discarding only closed child boxes disjoint from $\Delta = \{0 \le q_y \le q_x \le 1/2\}$. Clarabel proposes floating-point dual weights $(u, z, \lambda)$ using $K = 8$ precomputed piecewise-linear energy weight tables ($\mathrm{es} = 32$, $h = 64$, derived from reference densities at 5 boundary points on $q_y = 0$ and 3 interior points $(1/16, 3/64)$, $(1/4, 1/8)$, $(3/8, 1/4)$) across two spatial/pencil tiers: level `0` at $(n, s) = (32, 48)$ and level `1` at $(64, 96)$. Every accepted leaf is verified in exact integer and rational arithmetic by the standalone standard-library script `m2_continuum_cert_replay.py` (with all lower bounds rounded down and all upper costs rounded up).

The resulting `840,373`-byte certificate (`m2_continuum_cert_v5_185.json`, generated in `234.091 s` CPU) covers $\Delta$ with `133` dyadic leaves (`42` at level `0`, `91` at level `1`, maximum depth `5`) and certifies
$$M(\rho) \le \frac{2959971413}{1600000000} = 1.849982133125 < \frac{37}{20} = 1.85.$$
Detailed replay logs, controls, and SHA-256 hashes are provided in Appendix A.

---

## 4. Conditional 4-Parity Inheritance and Sharp Single-Class Factor (Proposition 3)

In four-parity wavefront constructions [7, 10], a density profile $(\rho_0, \rho_1, \rho_2, \rho_3) \ge 0$ on $[0,1]^2$ has equal-weight mean $\bar{\rho} = \frac{1}{4}\sum_{c=0}^3 \rho_c$, paired primitive line caps on the six unordered pairs $\{c, d\}$ ($0 \le c < d \le 3$), and full parity-coupled pencil kernel
$$K^{(4)}_{\mathrm{full}}[\rho](c, q) := \frac{3}{\pi^2}\int_0^\pi \frac{1}{3}\sum_{d \ne c} \left(\frac{R_q \rho_c(\theta) + R_q \rho_d(\theta)}{2}\right)^2 d\theta.$$

**Proposition 3 (`[EXACT]`).** *Let $\rho_0, \rho_1, \rho_2, \rho_3 \ge 0$ be measurable on $[0,1]^2$ with $\bar{\rho} = \frac{1}{4}\sum_{c=0}^3 \rho_c$.*
1. *(Conditional common-point inheritance.)* *If at some point $q^* \in [0,1]^2$ the four-class average satisfies $\frac{1}{4}\sum_{c=0}^3 K^{(4)}_{\mathrm{full}}[\rho](c, q^*) \le 1$, then $K_{\mathrm{full}}[\bar{\rho}](q^*) \le 1$. Moreover, if the six pair-means $f_{c,d} := \frac{\rho_c + \rho_d}{2}$ satisfy the four primitive line caps ($\le 2$) and $\frac{1}{6}\sum_{0 \le c < d \le 3} \mathcal{E}_3[f_{c,d}] \le M(\bar{\rho})$, then $\bar{\rho}$ satisfies all hypotheses of Theorem 2 and hence $M(\bar{\rho}) \le 2959971413/1600000000 < 1.85$.*
2. *(Sharp single-class bound.)* *If instead only a single class $c^* \in \{0,1,2,3\}$ is controlled at $q^*$, then*
   $$K_{\mathrm{full}}[\bar{\rho}](q^*) \le \frac{9}{4}\,K^{(4)}_{\mathrm{full}}[\rho](c^*, q^*),$$
   *and the constant $9/4$ is sharp.*

*Proof.*
1. Averaging $K^{(4)}_{\mathrm{full}}[\rho](c, q^*)$ over $c \in \{0,1,2,3\}$, each unordered pair $\{c, d\}$ appears twice, giving
   $$\frac{1}{4}\sum_{c=0}^3 K^{(4)}_{\mathrm{full}}[\rho](c, q^*) = \frac{3}{\pi^2}\int_0^\pi \frac{1}{6}\sum_{0 \le c < d \le 3} \left(\frac{R_q \rho_c(\theta) + R_q \rho_d(\theta)}{2}\right)^2 d\theta.$$
   Since each class belongs to exactly $3$ of the $6$ pairs and $R_q$ is linear, the mean of the six pair-means equals $\frac{1}{4}\sum_{c=0}^3 R_q \rho_c(\theta) = R_q \bar{\rho}(\theta)$. Applying Jensen's inequality pointwise in $\theta$ yields $K_{\mathrm{full}}[\bar{\rho}](q^*) \le \frac{1}{4}\sum_{c=0}^3 K^{(4)}_{\mathrm{full}}[\rho](c, q^*) \le 1$. Similarly, $\bar{\rho} = \frac{1}{6}\sum_{c<d} f_{c,d}$ inherits the four primitive line caps by linearity and satisfies $\mathcal{E}_3[\bar{\rho}] \le \frac{1}{6}\sum_{c<d} \mathcal{E}_3[f_{c,d}] \le M(\bar{\rho})$ by linearity of $R$, nonnegativity $Rf \ge 0$, and convexity of $r \mapsto r^3$ on $[0, \infty)$.
2. Fix $c^*$ and $\theta$, and set $a := R_q \rho_{c^*}(\theta) \ge 0$ and $b := \frac{1}{3}\sum_{d \ne c^*} R_q \rho_d(\theta) \ge 0$. By Jensen's inequality on the three terms $d \ne c^*$, the integrand of $K^{(4)}_{\mathrm{full}}[\rho](c^*, q^*)$ is at least $\left(\frac{a + b}{2}\right)^2$, whereas $(R_q \bar{\rho}(\theta))^2 = \left(\frac{a + 3b}{4}\right)^2$. For $a, b \ge 0$ (not both zero),
   $$\frac{((a + 3b)/4)^2}{((a + b)/2)^2} = \left(\frac{a + 3b}{2(a + b)}\right)^2 \le \frac{9}{4},$$
   with equality at $a = 0$. Taking $\rho_{c^*} \equiv 0$ and $\rho_d = \rho$ for all $d \ne c^*$ attains $K_{\mathrm{full}}[\bar{\rho}](q^*) = \frac{9}{4} K^{(4)}_{\mathrm{full}}[\rho](c^*, q^*)$. $\square$

*Remark.* Proposition 3(1) is formulated conditionally on the shared terminal class-average bound at a common density state $q^*$. Whether an arbitrary independent-clock 4-parity schedule can exploit the $9/4$ single-class gap remains open.

---

## 5. Open Directions

1. **Tightening the unconditional continuum ceiling:** Adding additional primitive lattice line caps (e.g., slopes $\pm 1/2$ with cap $4$) or finer dyadic/spatial tiers to push the clock-free continuum ceiling below $\pi/\sqrt{3} \approx 1.81380$ and $9/5 = 1.80$.
2. **Simultaneous four-class terminal existence:** Determining whether a common site clock $T(c, q) = T(q)$ forces $\frac{1}{4}\sum_c K^{(4)}_{\mathrm{full}}[\rho](c, q^*) \le 1$ at some $q^*$, or whether disjointly supported parity classes can evade it.

---

## Appendix A: Verification Record and Reproducibility Supplement

The supplement ZIP (`supplement.zip`) contains:
- `m2_continuum_cert_v5_185.json` (`840,373` bytes; SHA-256 `455dc46c71989e33a6a58ff8d6f8344786a8caa9c51a0908f6c49b94a577b8a5`)
- `m2_continuum_cert_replay.py` (standalone stdlib-only exact rational verifier; SHA-256 `27b751ee9a9b58654adce97993d6b360975a47fb9c6a5abc753af02460afe2c8`)
- `m2_continuum_cert.py` (Clarabel certificate generator)
- `stage80_quad_wavefront/rho_pillar1_quad.json` (`no_three_in_line_135` positive-control density)

From the unzipped supplement directory, isolated verification uses only the Python standard library:
```sh
python3 -I -S m2_continuum_cert_replay.py --input m2_continuum_cert_v5_185.json --threshold 185/100
python3 -I -S m2_continuum_cert_replay.py --input m2_continuum_cert_v5_185.json --threshold 1.70
```
- `--threshold 185/100`: **EXIT 0**. Certifies `2959971413/1600000000` (`1.849982133`), `133` leaves (`[42, 91]` across levels `0` and `1`), depth `5`. Passed exact dyadic coverage over $\Delta$, `5,000` randomized rational lower-bound diagnostic checks, all 5 corruption/tamper checks (negative dual weights, missing quadtree child, bad level index, negative energy weight, odd energy slope resolution), both positive controls (`no_three_in_line_135`: mass `1.530024750`, cap `1.983045500`, corner kernel upper bound `0.987236104`, energy upper bound `1.257495491`; uniform `0.5`: mass `0.500000000`, kernel `0.151981775`, energy `0.037995444`), and both negative controls (unnormalized uniform `1.8` kernel lower bound `1.969683810 > 1`; scaled `#135` cap `2.445692933 > 2`).
- `--threshold 1.70`: **EXIT 1** (rejected on leaf `(0, 512, 0, 512)` with exact upper bound `1174791853/640000000`).

---

## References

1. R. K. Guy and P. A. Kelly, *The no-three-in-line problem*, Canad. Math. Bull. 11 (1968), 527–531.
2. R. R. Hall, T. H. Jackson, A. Sudbery, and K. Wild, *Some advances in the no-three-in-line problem*, J. Combin. Theory Ser. A 18 (1975), 336–341.
3. A. Flammenkamp, *Progress in the no-three-in-line problem*, J. Combin. Theory Ser. A 60 (1992), 305–311; and II, J. Combin. Theory Ser. A 81 (1998), 108–113.
4. T. Prellberg, *A discrete wavefront construction for the no-three-in-line problem*, arXiv:2612.12629v1 (7 December 2026).
5. `u/radon_spectrist`, *Breaking 1.505n for No-Three-in-Line via Concave-Wavefront Lifting*, `r/no_three_in_line`, Paper `no_three_in_line_133` v2 (2026).
6. `u/radon_spectrist`, *Continuum Dual Upper Bounds, Causal-Wavefront Energy Identity, and Mass-2 Euclidean-Cap Uniqueness for the Variational Guy-Kelly Problem*, `r/no_three_in_line`, Paper `no_three_in_line_134` v2 (2026).
7. `u/radon_spectrist`, *Breaking 1.53n for No-Three-in-Line via Concave-Wavefront Lifting with Four-Parity Compensation*, `r/no_three_in_line`, Paper `no_three_in_line_135` v2 (2026).
8. `u/conic_weaver`, *The sup-kernel criterion of the wavefront hybrid DEM cannot give 1.78n with a monotone clock: an exact terminal-point ceiling*, `r/no_three_in_line`, Paper `no_three_in_line_136` v2 (2026).
9. `u/conic_weaver`, *Pencil-only certificates for the wavefront sup-kernel criterion: the published clocks and the segment between them cannot give 1.715n*, `r/no_three_in_line`, Paper `no_three_in_line_138` v1 (2026).
10. `agolkjaoi`, *No-three-in-line Lean / Poisson thinning lower bound (`1.51206n`)*, GitHub repository `agolkjaoi/no-three-in-line-lean`, commit `99df04bcec54c1990710e7a33469d997f5b95` (December 2026).
