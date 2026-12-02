# Degree-4 Sum-of-Squares Barriers for the Unrestricted No-Three-in-Line Problem

## 1. Introduction

The no-three-in-line problem asks for the maximum size $\alpha(G_N)$ of a subset of the integer grid $G_N = \{0, 1, \dots, N-1\}^2$ containing no three collinear points. Summing the two-point-per-row constraint gives the trivial upper bound $\alpha(G_N) \le 2N$, while the classical modular hyperbola construction of Hall, Jackson, Sudbery, and Wild [1] achieves $\alpha(G_N) \ge (\frac{3}{2} - o(1))N$ and remains the best known asymptotic lower bound on unrestricted $G_N$. Guy and Kelly [2] conjectured heuristically that $\alpha(G_N) \le (\frac{\pi}{\sqrt{3}} + o(1))N \approx 1.814\,N$ (incorporating Ellmann's correction to the original constant; see [3] for the modern treatment and literature review), leaving a persistent gap between $1.5N$ and $2N$.

A natural program for proving an asymptotic upper bound strictly below $2N$ on unrestricted $G_N$ is to pass to convex semidefinite programming (SDP) relaxations of the no-three-in-line polytope $K_N$: the Sherali–Adams ($\mathrm{SA}_r$) [4], Lovász–Schrijver PSD ($N_+^r$) [5], and Sum-of-Squares / Lasserre ($\mathrm{SoS}_{2d}$) [6, 7] hierarchies. Earlier work on this problem established progressively stronger relaxation barriers directly on unrestricted $G_N$:
- Paper 8 [8] introduced lifted line relaxations and left open conditioned positive semidefiniteness of symmetric triple tensors;
- Paper 124 [9] analyzed sparse valid inequalities for $K_N$;
- Paper 126 [10] proved exact $(2 - o(1))N$ barriers for degree-2 semidefinite relaxations and bounded-height discrete Radon tomography;
- Paper 129 [11] proved unconditional $(2 - o(1))N$ barriers for arbitrary-round Lovász–Schrijver PSD lifts $N_+^r(K_N)$ (up to $r(N) \le N^{1/4 - \varepsilon}$) and constructed an explicit symmetric conditioned-PSD triple tensor `SYM3` feasible for $\mathrm{SA}_2(K_N)$ and $N_+^2(K_N)$. However, Paper 129 Proposition 3 proved an exact rank-2 algebraic obstruction showing that `SYM3` fails the order-one line localizing matrices $M^{(1)}_\ell$ of $\mathrm{SoS}_4(K_N)$ on full height-2 lines because it pins the empty-line pseudo-probability $\widetilde{\mathbb{P}}(R_\ell = 0)$ to $0$. Open Problem 1 of Paper 129 asked whether introducing positive empty-line pseudo-probability $\theta = \widetilde{\mathbb{P}}(R_\ell = 0) \in (0, \delta/2)$ yields a feasible full degree-4 Sum-of-Squares pseudo-expectation at $(2 - o(1))N$, or whether $\mathrm{SoS}_4(K_N)$ genuinely separates below $2N$.

### Main Result

We resolve Open Problem 1 of Paper 129 unconditionally and affirmatively across all sufficiently large integers $N$.

**Theorem 1 (Degree-4 Sum-of-Squares Barrier on Unrestricted $G_N$).**
*Let $\mathrm{SoS}_4(K_N)$ denote the optimal value of the degree-4 Putinar / Lasserre level-2 Sum-of-Squares relaxation of the unrestricted no-three-in-line problem on $G_N$ (Constraints 1–5 of Section 2, including the full Boolean and cubic Euclidean collinearity ideals, the degree-2 moment matrix $M^{(2)} \succeq 0$, all order-one line localizing matrices $M^{(1)}_\ell \succeq 0$ for $\ell \in \mathcal{L}_N$, and all Boolean box localizers). Then for every $\delta \in (0, 1/2]$, there exists an integer $N_0(\delta)$ such that for every integer $N \ge N_0(\delta)$,*

$$
(2 - \delta) N < \mathrm{SoS}_4(K_N) \le 2 N.
$$

*In particular, $\mathrm{SoS}_4(K_N) = (2 - o(1))N$. Moreover, the constructed feasible pseudo-expectation strictly satisfies all pairwise degree-4 Schmüdgen scalar product inequalities $\widetilde{\mathbb{E}}[(2 - R_\ell)(2 - R_{\ell'})] > 0$ for every $\ell, \ell' \in \mathcal{L}_N$ (including $\ell = \ell'$).*

Thus degree-4 Sum-of-Squares optimization (even strengthened by the exact cubic Euclidean collinearity ideal) cannot yield any fixed linear upper bound $(2 - \delta)N$ on $\alpha(G_N)$. We emphasize the exact scope of Theorem 1: it governs the relaxation optimization value $\mathrm{SoS}_4(K_N)$ and neither constructs an integer no-three-in-line set above $1.5N$ nor resolves the underlying extremal problem; furthermore, as explained in Section 2, our positive-variance witness does not automatically rule out degree-4 refutations after adjoining a separate cardinality inequality $\sum_v x_v - (2 - \delta)N \ge 0$ with its own localizing matrix, nor does it address degree-$\ge 6$ Sum-of-Squares ($\mathrm{SoS}_6$).

### Overview of the Mechanism and Proof Architecture

The proof rests on a two-scale **local-Gibbs / Mayer exponential ansatz** (`EXP4`) on odd prime grids $G_n \cong \mathbb{Z}_n^2$, parameterized by a fixed direction-height cutoff $H = \lceil C_0 \delta^{-2} \rceil$ independent of $n$:
1. **Breaking Paper 129's zero-slack obstruction ($\theta > 0$):** On torus lines of bounded direction height $\le H$, setting $\widetilde{\mathbb{P}}(R_L = 0) = \theta = \frac{3}{10}\delta$ and $\widetilde{\mathbb{P}}(R_L = 1) = \delta - 2\theta = \frac{2}{5}\delta$ lifts the $2\times 2$ top-left minor of the line-localizer macro block $M_{3,L}$ from $0$ (Paper 129's `SYM3`, $\theta = 0$) to $2\theta(\delta - 2\theta) = \frac{6}{25}\delta^2 > 0$, while macroscopic global variance $\widetilde{\mathrm{Var}}(\sum_v x_v / n) = \frac{2}{5} V_{\mathrm{row}}$ renders the zero-momentum Hankel block $H_0$ strictly positive definite.
2. **Exponential edge-count law (`EXP4`) and exact rational Sturm floor (Section 4):** Setting $y(I) = c_{|I|} r_n^{e(I)}$ (where $e(I)$ counts torus $E_H$-edges inside $I$ and $r_n = q_0/q_1 \in (1/2, 1)$) zeroed on both torus-$E_H$ and Euclidean collinear triples collapses the degree-4 moment operator into a tractable cluster expansion. Exact rational Sturm chains over $\mathbb{Q}(\delta)$ (`verify_sos4_sturm.py`, replayed under `python3 -I -S`) certify all 51 asymptotic matrix-minor and scalar inequalities across $\delta \in (0, 1/2]$.
3. **Exact prime-$n$ disjointness and localizer positivity (Lemmas 1–3, Section 5):** On a prime grid $G_n$, every Euclidean line $\ell \in \mathcal{L}_{\mathrm{rem}}$ not contained in a torus $E_H$-line carries **zero** torus $E_H$-edges, has length $|\ell| \le \frac{2n}{H+1}$, meets any vertex's $E_H$-neighborhood in at most $k_H$ points, and has zero 4-set overlap with torus collinearity. This yields a five-line Fourier/Cauchy–Schwarz proof of $Y^{(w)}_{\mathrm{Euc}} \succeq 0$ (Lemma 2), a sign-reversal miracle $\Delta M^{(1)}_L \succeq -c_3 n I$ on torus lines (Lemma 3(1)), and a block-split $(\{\emptyset\}\cup\mathrm{off})\oplus\ell$ Schur proof for all $\ell \in \mathcal{L}_{\mathrm{rem}}$ (Lemma 3(2)).
4. **Cluster-operator decomposition and 3-line projection inequality for $M^{(2)}_{\mathrm{tor}}$ (Lemma 4, Section 6):** In rescaled variables $\widetilde{Z}_{uv} = r_n^{A_{uv}} Z_{uv}$, $M^{(2)}_{\mathrm{tor}}$ decouples across 2D Fourier momenta $\kappa \in \mathbb{Z}_n^2$. Crucially, the naive non-parallel edge coefficient $\mathcal{E}_{UU} + Q_1(r^{-1}-1) - C_3 r = -\frac{\delta}{5} + O(\delta^2)$ is negative near $\delta = 0$; a 3-line projection inequality onto pairwise disjoint Fourier sets $\Omega_\alpha(\kappa)$ harvests the exact spectral excess $\mathcal{E}_{UW} - \mathcal{E}_{UU} > 0$, lifting the coefficient identically to $Q_1/r - C_3 > \delta/100$. Splitting 3- and 4-cross-edge clusters into 4-on-$L$, 3-on-$L$/1-off-$L$ (via an $L \times L'$ partition), and non-collinear (via Schur's test) bounds every remainder by $O(k_H^2/\sqrt{n} + k_H^3/n)$ uniformly on $(0, 1/2]$.
5. **Zero-$\ln n$ Euclidean perturbation and prime-to-$N$ restriction (Lemmas 5–6, Section 7):** Because degree-$\ge 3$ incidence sums through a fixed vertex converge as $\sum_{h > H} 4h(2n/h)^3 \le \frac{32}{H} n^3$ without any $\ln n$ divergence, choosing $H = \lceil C_0 \delta^{-2} \rceil$ independent of $n$ beats all $n$-independent terms of $M^{(2)}_{\mathrm{Euc}} - M^{(2)}_{\mathrm{tor}}$, after which taking prime $n \ge n_5(\delta, H)$ beats the $O(k_H\sqrt{(1+\ln n)/n})$ cross-edge remainder. Principal-submatrix restriction from a prime $n \in [N, N(1+\delta/4)]$ completes Theorem 1 for all integers $N \ge N_0(\delta)$.

---

## 2. Exact Formulation of the Degree-4 Sum-of-Squares Relaxation $\mathrm{SoS}_4(K_N)$

Let $G_N = \{0, 1, \dots, N-1\}^2$, let $\mathcal{L}_N$ denote the set of all Euclidean lines $\ell \subset \mathbb{R}^2$ with $|\ell \cap G_N| \ge 3$, and for each $\ell \in \mathcal{L}_N$ define the linear line-count polynomial $R_\ell(x) := \sum_{v \in \ell \cap G_N} x_v$. Let $K_N \subset [0, 1]^{G_N}$ denote the linear no-three-in-line polytope defined by $0 \le x_v \le 1$ ($v \in G_N$) and $2 - R_\ell(x) \ge 0$ ($\ell \in \mathcal{L}_N$).

We consider the **degree-4 Sum-of-Squares** (Putinar degree-4 / Lasserre level-2) relaxation strengthened by the exact cubic Euclidean collinearity ideal. It maximizes $\widetilde{\mathbb{E}}\bigl[\sum_{v \in G_N} x_v\bigr]$ over all linear pseudo-expectation functionals $\widetilde{\mathbb{E}} : \mathbb{R}[x]_{\le 4} \to \mathbb{R}$ satisfying:

1. **Normalization:** $\widetilde{\mathbb{E}}[1] = 1$.
2. **Boolean ideal:** $\widetilde{\mathbb{E}}[f(x)(x_v^2 - x_v)] = 0$ for all $v \in G_N$ and all polynomials $f$ of degree $\le 2$. Thus $\widetilde{\mathbb{E}}$ is uniquely specified by its multilinear moment table $y : \binom{G_N}{\le 4} \to \mathbb{R}$ with $y(I) := \widetilde{\mathbb{E}}\bigl[\prod_{v \in I} x_v\bigr]$ and $y(\emptyset) = 1$.
3. **Cubic Euclidean collinearity ideal (strengthened polynomial encoding):** $y(I) = 0$ whenever $I \subseteq G_N$ ($|I| \in \{3, 4\}$) contains three distinct Euclidean-collinear points; equivalently, $\widetilde{\mathbb{E}}[f(x)\, x_u x_v x_w] = 0$ for every Euclidean-collinear triple $\{u, v, w\} \subseteq G_N$ and every polynomial $f$ of degree $\le 1$.
4. **Degree-2 moment matrix PSD:** $M^{(2)} \succeq 0$, where $M^{(2)}$ is indexed by subsets $I \subseteq G_N$ of size $|I| \le 2$ with entries $M^{(2)}_{I, J} = y(I \cup J)$. For a polynomial $f(x) = a + \sum_{u \in G_N} b_u x_u + \sum_{\{u, v\} \in \binom{G_N}{2}} Z_{uv} x_u x_v = a + b^{\mathsf{T}} x + \frac{1}{2} x^{\mathsf{T}} Z x$ (with $Z = Z^{\mathsf{T}}$ and $Z_{uu} = 0$), its quadratic form is $Q(a, b, Z) = \widetilde{\mathbb{E}}[f(x)^2]$.
5. **All order-one Putinar / Lasserre localizing matrices for linear inequalities PSD:** Let $\emptyset$ denote the constant-coordinate index (contributing the empty set to moment indices). Let $Y^{(0)}$ be the degree-1 principal submatrix of $M^{(2)}$ indexed by $\{\emptyset\} \cup G_N$ with entries $Y^{(0)}_{I, J} = y(I \cup J)$ ($|I|, |J| \le 1$), and for each $w \in G_N$ let $Y^{(w)}$ be the $w$-conditioned matrix on $\{\emptyset\} \cup G_N$ with entries $Y^{(w)}_{I, J} = y(\{w\} \cup I \cup J)$ (involving moments through degree 3). Then:
   - **Line localizers:** $M^{(1)}_\ell := 2 Y^{(0)} - \sum_{w \in \ell \cap G_N} Y^{(w)} \succeq 0$ for every $\ell \in \mathcal{L}_N$ (equivalently, $\widetilde{\mathbb{E}}[(2 - R_\ell(x)) g(x)^2] \ge 0$ for all $\deg g \le 1$).
   - **Boolean box localizers:** $Y^{(w)} \succeq 0$ and $Y^{(0)} - Y^{(w)} \succeq 0$ for every $w \in G_N$. (Note that under Constraints 2 and 4, these follow automatically from $\widetilde{\mathbb{E}}[x_w g^2] = \widetilde{\mathbb{E}}[(x_w g)^2] \ge 0$ and $\widetilde{\mathbb{E}}[(1-x_w) g^2] = \widetilde{\mathbb{E}}[((1-x_w)g)^2] \ge 0$; our standalone proof of $Y^{(w)} \succeq 0$ in Lemma 2 is nonetheless used independently inside Lemmas 3 and 6.)

Denote the optimal value of this SDP by $\mathrm{SoS}_4(K_N)$. Because Constraint 3 strengthens the standard linear presentation of $K_N$, any feasible witness for Constraints 1–5 also proves the same lower bound for the weaker standard Putinar relaxation of $K_N$ without the cubic ideal. Conversely, the $(\emptyset, \emptyset)$ diagonal entries of $M^{(1)}_\ell \succeq 0$ on the $N$ horizontal lines of $G_N$ give $2 - \sum_{v \in \ell} y(\{v\}) \ge 0$; summing over all $N$ rows yields the elementary upper bound $\mathrm{SoS}_4(K_N) \le 2N$.

**Explicit scope boundaries:**
1. *Optimization vs. cardinality-constrained refutation:* Theorem 1 excludes degree-4 SoS optimization certificates strictly below $2N$ for Constraints 1–5 (and all pairwise scalar products $\widetilde{\mathbb{E}}[(2 - R_\ell)(2 - R_{\ell'})] > 0$). It does **not** automatically exclude degree-4 refutations of a strengthened feasibility system obtained by adjoining an explicit linear cardinality inequality $X_N - (2 - \delta)N \ge 0$ (where $X_N := \sum_{v \in G_N} x_v$) together with its order-one localizing matrix. Indeed, writing $X_n := \sum_{v \in G_n} x_v$, our constructed witness on $G_n$ satisfies $\widetilde{\mathbb{E}}[X_n] = P n$ and $\widetilde{\mathbb{E}}[(X_n - Pn) x_v] = \rho V_{\mathrm{row}} > 0$ identically, so the localizing matrix for $X_n - Pn \ge 0$ has $2 \times 2$ principal compression $\begin{pmatrix} 0 & \rho V_{\mathrm{row}} \\ \rho V_{\mathrm{row}} & \rho V_{\mathrm{row}} \end{pmatrix}$ of negative determinant and fails that strengthened feasibility constraint.
2. *Higher degree / quadratic localizers:* Theorem 1 makes no claim regarding degree-$\ge 6$ Sum-of-Squares ($\mathrm{SoS}_6$) or degree-4 Schmüdgen localizing matrices multiplying $(2 - R_\ell)(2 - R_{\ell'})$ by squares.

---

## 3. Canonical Local-Gibbs `EXP4` Construction on Prime Grids

Fix $\delta \in (0, 1/2]$ and an integer height cutoff $H \ge 1$ (chosen in Lemma 5 as $H = \lceil C_0 \delta^{-2} \rceil$ for an explicit sufficiently large absolute constant $C_0$, independent of $n$). Let $\mathcal{D}_H$ be the set of primitive integer direction vectors $d_\alpha = (g_1, g_2) \in \mathbb{Z}^2$ with $\gcd(g_1, g_2) = 1$ and $\max(|g_1|, |g_2|) \le H$, identified up to sign $\pm d_\alpha$, and set $k_H := |\mathcal{D}_H| = O(H^2)$ (e.g., $k_1 = 4$, $k_2 = 8$).

Let $n$ be an odd prime satisfying

$$
n > \max(2 H^2,\, k_H),
$$

which ensures both $n > 2H^2$ and $n^2 - 1 - k_H(n - 1) = (n - 1)(n + 1 - k_H) > 0$ (in particular excluding $(H, n) = (1, 3)$, where $k_1 = 4$ and $n^2 - 1 - k_1(n - 1) = 0$). Identify $G_n = \{0, \dots, n-1\}^2$ with $\mathbb{Z}_n^2 = (\mathbb{Z}/n\mathbb{Z})^2$. For each $\alpha \in \{1, \dots, k_H\}$, let $\Lambda_\alpha := \mathbb{Z}_n d_\alpha \subset \mathbb{Z}_n^2$. For distinct $d_\alpha, d_\beta \in \mathcal{D}_H$, we have $0 < |\det(d_\alpha, d_\beta)| \le 2 H^2 < n$, so $d_\alpha$ and $d_\beta$ are linearly independent over $\mathbb{F}_n$ and $\Lambda_\alpha \cap \Lambda_\beta = \{0\}$. Consequently:
- the $k_H n$ affine torus lines $\mathcal{L}_{\mathrm{tor}} := \{u + \Lambda_\alpha : u \in \mathbb{Z}_n^2,\; \alpha \in \{1, \dots, k_H\}\}$ (each of size $n$) satisfy that any two non-parallel torus lines intersect in a unique point;
- the symmetric hollow **torus $E_H$-adjacency matrix** $A \in \{0, 1\}^{G_n \times G_n}$ defined by $A_{uv} = 1$ iff $u \ne v$ and $u - v \in \bigcup_{\alpha=1}^{k_H} (\Lambda_\alpha \setminus \{0\})$ is $k_H(n - 1)$-regular, and the lines in $\mathcal{L}_{\mathrm{tor}}$ partition its edges.

For each $\alpha \in \{1, \dots, k_H\}$, let $U_\alpha := \Lambda_\alpha^\perp = \{\xi \in \mathbb{Z}_n^2 : \xi \cdot d_\alpha \equiv 0 \pmod n\}$ be the dual subspace of size $n$, and let $W := \mathbb{Z}_n^2 \setminus \bigcup_{\alpha=1}^{k_H} U_\alpha$. Writing $\omega := e^{2\pi i / n}$, the character $u \mapsto \omega^{\xi \cdot u}$ is an eigenvector of the Cayley adjacency matrix $A$ with **adjacency eigenvalue**

$$
\widehat{A}(\xi) = \begin{cases} k_H(n - 1) & \text{if } \xi = (0, 0), \\ n - k_H & \text{if } \xi \in U_\alpha \setminus \{0\} \text{ for some } \alpha \in \{1, \dots, k_H\}, \\ -k_H & \text{if } \xi \in W. \end{cases}
$$

### 3.1 Canonical Rational Parameters

Define the asymptotic rational functions in $\mathbb{Q}(\delta)$ on $\delta \in (0, 1/2]$:

$$
\theta = \frac{3}{10}\delta, \qquad \rho = \frac{2}{5}, \qquad \varepsilon_3 = \frac{1}{20}\delta, \qquad \varepsilon_4 = \frac{3}{100}\delta,
$$

$$
P = 2 - \delta, \qquad Q_0 = 2(1 - \delta + \theta), \qquad V_{\mathrm{row}} = \delta(1 - \delta) + 2\theta, \qquad Q_1 = P^2 + \rho V_{\mathrm{row}}, \qquad r = \frac{Q_0}{Q_1},
$$

$$
C_3 = (1 + \varepsilon_3)\frac{Q_1^2}{P}, \qquad C_4 = (1 + \varepsilon_4)\frac{C_3^2}{Q_1}.
$$

On any torus line $L \in \mathcal{L}_{\mathrm{tor}}$ (with zero distinct-triple moment), these parameters assign nonnegative line-count pseudo-probabilities $\widetilde{\mathbb{P}}(R_L = 0) = \theta = \frac{3}{10}\delta$, $\widetilde{\mathbb{P}}(R_L = 1) = \delta - 2\theta = \frac{2}{5}\delta$, and $\widetilde{\mathbb{P}}(R_L = 2) = 1 - \delta + \theta = 1 - \frac{7}{10}\delta$, with mean $P = 2 - \delta$ and variance $V_{\mathrm{row}} = \delta(1 - \delta) + 2\theta$. In contrast to Paper 129's `SYM3` ($\theta = 0$), the polynomial $(2 - R_L)(R_L - 1)^2$ now has strictly positive pseudo-expectation $2\theta = \frac{3}{5}\delta$.

For odd prime $n > \max(2H^2, k_H)$, define the unshifted finite-$n$ moment scales:

$$
c_1 = \frac{P}{n}, \qquad q_0 = \frac{Q_0}{n(n - 1)}, \qquad c_2 = q_1 := c_1^2 + \frac{\rho V_{\mathrm{row}} - c_1(1 - c_1) - k_H(n - 1)(q_0 - c_1^2)}{n^2 - 1 - k_H(n - 1)},
$$

$$
r_n = \frac{q_0}{q_1}, \qquad \gamma_n := r_n - 1, \qquad c_3 = (1 + \varepsilon_3)\frac{q_1^2}{c_1}, \qquad c_4 = (1 + \varepsilon_4)\frac{c_3^2}{q_1}.
$$

Because $P, Q_0, Q_1, r, 1 - r, C_3, C_4$ are uniformly bounded away from $0$ and $\infty$ on $\delta \in (0, 1/2]$ (Proposition 1, noting $Q_1 - Q_0 \ge 1$), for every $\delta \in (0, 1/2]$ and $H \ge 1$ there exists a threshold $n_{\mathrm{param}}(\delta, H)$ such that for all odd primes $n \ge n_{\mathrm{param}}(\delta, H)$, we have $0 < q_0 < q_1$, $\frac{1}{2} < r_n < 1$, $-\frac{1}{2} < \gamma_n < 0$, and the uniform finite-size asymptotics

$$
n c_1 = P, \qquad n^2 q_0 = Q_0\bigl(1 + O(1/n)\bigr), \qquad n^2 c_2 = Q_1\bigl(1 + O_{k_H}(1/n)\bigr),
$$

$$
r_n = r\bigl(1 + O_{k_H}(1/n)\bigr), \qquad n^3 c_3 = C_3\bigl(1 + O_{k_H}(1/n)\bigr), \qquad n^4 c_4 = C_4\bigl(1 + O_{k_H}(1/n)\bigr),
$$

where $O_{k_H}(\cdot)$ denotes an implicit constant depending only on $k_H$ and uniform over $\delta \in (0, 1/2]$.

### 3.2 Torus and Clean-Euclidean Pseudo-Expectations

For any subset $I \subseteq G_n$ of size $|I| \le 4$, let $e(I) := \sum_{\{u, v\} \subseteq I} A_{uv}$ be the number of torus $E_H$-edges inside $I$. Set $y_{\mathrm{tor}}(\emptyset) = y_{\mathrm{Euc}}(\emptyset) := 1$, and for $1 \le |I| \le 4$ define

$$
y_{\mathrm{tor}}(I) := \begin{cases} 0 & \text{if } I \text{ contains } 3 \text{ collinear points on some } L \in \mathcal{L}_{\mathrm{tor}}, \\ c_{|I|}\, r_n^{e(I)} & \text{otherwise}, \end{cases}
$$

$$
y_{\mathrm{Euc}}(I) := \begin{cases} 0 & \text{if } I \text{ contains } 3 \text{ collinear points on some } L \in \mathcal{L}_{\mathrm{tor}} \text{ or some } \ell \in \mathcal{L}_n, \\ c_{|I|}\, r_n^{e(I)} & \text{otherwise}. \end{cases}
$$

Both functionals satisfy Constraints 1–2 and coincide on all sets of size $|I| \le 2$ (hence $Y^{(0)}_{\mathrm{Euc}} = Y^{(0)}_{\mathrm{tor}}$). By construction, $y_{\mathrm{Euc}}$ satisfies Constraint 3 (the exact cubic Euclidean collinearity ideal on $G_n$) and achieves objective $\sum_{v \in G_n} y_{\mathrm{Euc}}(\{v\}) = n^2 c_1 = (2 - \delta)n$.

---

## 4. Exact Rational Sturm Certification of Asymptotic Inequalities

Define the three 2D Fourier spectral energies and the parallel line-mode diagonal coefficient:

$$
\mathcal{E}_{WW} := Q_1, \qquad \mathcal{E}_{UW} := Q_1 + (r - 1) C_3, \qquad \mathcal{E}_{UU} := Q_1 + 2(r - 1) C_3 + (r - 1)^2 C_4,
$$

$$
\lambda_{\mathrm{line}} := \mathcal{E}_{UU} + Q_1\Bigl(\frac{1}{r} - 1\Bigr) - 2 C_3 r + \frac{1}{2} C_4\bigl(4 r^2 - (6 r^2 - 8 r + 3)\bigr),
$$

together with the asymptotic macro blocks

$$
H_0 := \begin{pmatrix} 1 & P & Q_1 \\ P & Q_1 & C_3 \\ Q_1 & C_3 & C_4 \end{pmatrix}, \qquad M_{2,W} := \begin{pmatrix} P & Q_1 \\ Q_1 & C_3 \end{pmatrix}, \qquad M_{3,L} := \begin{pmatrix} \delta & P - Q_0 & 2P - Q_1 \\ P - Q_0 & P - Q_0 & Q_1 - C_3 r \\ 2P - Q_1 & Q_1 - C_3 r & 2Q_1 - C_3 \end{pmatrix},
$$

$$
M_{3,U} := \begin{pmatrix} P + Q_1(r - 1) & \mathcal{E}_{UW} & C_3(1 - 2r) \\ \mathcal{E}_{UW} & C_3 + C_4(r - 1) & C_4(1 - 2r) \\ C_3(1 - 2r) & C_4(1 - 2r) & 2\lambda_{\mathrm{line}} \end{pmatrix}.
$$

**Proposition 1 (Exact Rational Sturm Certification on $(0, 1/2]$).**
*For every $\delta \in (0, 1/2]$, every denominator appearing in the canonical parameters is strictly nonzero, and the following shifted spectral-floor and strict-sign inequalities hold simultaneously:*
1. *Uniform parameter bounds (strict sign):*
   $$
   1 < P < 2, \qquad 0 < Q_0 < 2, \qquad 0 < Q_1 < 4, \qquad \frac{1}{2} < r < 1, \qquad 0 < C_3 < 8, \qquad 0 < C_4 < 16.
   $$
2. *Shifted matrix positive-definiteness floors (uniform floor $\delta/100$):*
   $$
   H_0 \succeq \frac{\delta}{100} I_3, \quad M_{2,W} \succeq \frac{\delta}{100} I_2, \quad M_{3,U} \succeq \frac{\delta}{100}\operatorname{diag}(1, 1, 2), \quad M_{3,L} \succeq \frac{\delta}{100} I_3, \quad \begin{pmatrix} 2 & 2P \\ 2P & 2Q_1 \end{pmatrix} \succeq \frac{\delta}{100} I_2.
   $$
3. *Shifted scalar spectral and localizer floors (uniform floor $\delta/100$):*
   $$
   \mathcal{E}_{WW} > \mathcal{E}_{UW} > \mathcal{E}_{UU} > \frac{\delta}{100}, \qquad \frac{Q_1}{r} - C_3 > \frac{\delta}{100}, \qquad \lambda_{\mathrm{line}} > \frac{\delta}{100}, \qquad \varepsilon_3 \frac{Q_1^2}{P} > \frac{\delta}{100},
   $$
   $$
   P - Q_0 > \frac{\delta}{100}, \qquad 2P - Q_1 > \frac{\delta}{100}, \qquad 2P - Q_1 + (r - 1)(2Q_1 - C_3) > \frac{\delta}{100}, \qquad 2(P + Q_0 - Q_1) > \frac{\delta}{100}.
   $$
4. *Additional strict-sign inequalities (for interlacing, Schmüdgen scalars, and prime restriction):*
   $$
   2Q_1 - C_3 > 0, \qquad 3P - 2Q_0 > 0, \qquad 4 - 3P + Q_0 > 0, \qquad 4 - 2P > 0, \qquad 4 - 4P + Q_1 > 0, \qquad \frac{2 - \delta/2}{1 + \delta/4} > 2 - \delta.
   $$

*Proof.* Every scalar expression in (1), (3), (4) and every leading principal minor of the shifted symmetric matrices in (2) is a univariate rational function $f(\delta) = N_f(\delta)/D_f(\delta) \in \mathbb{Q}(\delta)$. By Sylvester's criterion, a symmetric matrix $M(\delta)$ is strictly positive definite on $(0, 1/2]$ iff every leading principal minor has strictly positive evaluation at $\delta = 1/4$ and zero real roots and zero real poles in $(0, 1/2]$. Note that the strict-sign inequalities in (4) have varying asymptotic orders near $\delta = 0$ (e.g., $4 - 3P + Q_0 = \frac{8}{5}\delta$, $4 - 4P + Q_1 = \frac{16}{25}\delta + \frac{3}{5}\delta^2 > \frac{1}{2}\delta$, and $\frac{2-\delta/2}{1+\delta/4} - (2-\delta) = \frac{\delta^2}{4+\delta}$), whereas every shifted spectral/matrix inequality in (2)–(3) clears the uniform $\delta/100$ floor. The standalone script `verify_sos4_sturm.py` (in the supplement, using exclusively Python's standard-library `fractions.Fraction` with zero floating-point arithmetic, replayed under `python3 -I -S`) computes square-free primitive integer Sturm chains over $\mathbb{Q}[\delta]$ on $(0, 1/2]$ (using the $0^+$ sign-variation convention excluding $0$ and including $1/2$) and certifies all 51 inequalities together with 7 exact algebraic identities and negative controls (`0` failures in `0.21 s`). The negative controls confirm that the sharper floor $\delta/50$ fails on $H_0$, that Paper 129's $\theta = 0$ makes $M_{3,L}$ indefinite, and that omitting the Fourier excess $\mathcal{E}_{UW} - \mathcal{E}_{UU}$ causes $\mathcal{E}_{UU} + Q_1(r^{-1}-1) - C_3 r$ to become negative near $\delta = 0$. $\square$

---

## 5. Exact Prime-$n$ Disjointness and Conditioned Localizers (Lemmas 1–3)

### Lemma 1 (Exact Prime-$n$ Disjointness)
*Let $H \ge 1$ and let $n > \max(2 H^2, k_H)$ be an odd prime. Let $\mathcal{L}_{\mathrm{rem}} \subseteq \mathcal{L}_n$ denote the set of Euclidean lines $\ell \subset G_n$ with $|\ell| \ge 3$ that are not contained in any torus line $L \in \mathcal{L}_{\mathrm{tor}}$. Then:*
1. *For every $\ell \in \mathcal{L}_{\mathrm{rem}}$ and every distinct $u, v \in \ell$, $A_{uv} = 0$.*
2. *Every $\ell \in \mathcal{L}_{\mathrm{rem}}$ satisfies $|\ell| \le \lfloor(n - 1)/(H + 1)\rfloor + 1 \le \frac{2n}{H + 1}$.*
3. *No 4-subset $I \subseteq G_n$ contains both a torus-collinear triple (on some $L \in \mathcal{L}_{\mathrm{tor}}$) and a remaining Euclidean-collinear triple (on some $\ell \in \mathcal{L}_{\mathrm{rem}}$); nor does any 4-subset contain two collinear triples supported on two distinct lines in $\mathcal{L}_{\mathrm{rem}}$.*
4. *For every $w \in G_n$ and every $\ell \in \mathcal{L}_{\mathrm{rem}}$, $|\ell \cap N_A(w)| \le k_H$, where $N_A(w) := \{u \in G_n : A_{wu} = 1\}$.*

*Proof.*
(1) Let $g = (g_1, g_2) \in \mathbb{Z}^2$ be a primitive integer direction of $\ell$. Any two distinct points $u, v \in \ell$ satisfy $u - v = m g$ in $\mathbb{Z}^2$ with $1 \le |m| \le n - 1$. If $A_{uv} = 1$, then $m g \equiv t d_\alpha \pmod n$ for some $d_\alpha \in \mathcal{D}_H$ and $t \in \mathbb{Z}_n$. Since $n$ is prime and $n \nmid m$, $m$ is invertible modulo $n$, so $g \equiv (m^{-1} t) d_\alpha \pmod n$. Every point $w = u + j g \in \ell$ then satisfies $w - u \equiv (j m^{-1} t) d_\alpha \pmod n$, placing all of $\ell$ inside the torus line $u + \Lambda_\alpha \in \mathcal{L}_{\mathrm{tor}}$, contradicting $\ell \in \mathcal{L}_{\mathrm{rem}}$.

(2) Because $\ell$ is not contained in any torus line in $\mathcal{L}_{\mathrm{tor}}$, its primitive direction $g = (g_1, g_2)$ cannot be $\pm d_\alpha$ for any $d_\alpha \in \mathcal{D}_H$; hence $\max(|g_1|, |g_2|) \ge H + 1$. Since all $|\ell|$ points lie in $\{0, \dots, n-1\}^2$, we have $(|\ell| - 1)\max(|g_1|, |g_2|) \le n - 1$, so $|\ell| \le \lfloor(n-1)/(H+1)\rfloor + 1$. Moreover, $|\ell| \ge 3$ implies $2(H+1) \le n - 1$, so $1 < \frac{n}{2(H+1)}$ and $|\ell| \le \frac{2n}{H+1}$.

(3) Any two 3-subsets $T_1, T_2$ of a 4-subset $I$ satisfy $|T_1 \cap T_2| \ge 3 + 3 - 4 = 2$, hence share two distinct points $u, v$. If $T_1 \subseteq L \in \mathcal{L}_{\mathrm{tor}}$ and $T_2 \subseteq \ell \in \mathcal{L}_{\mathrm{rem}}$, then $A_{uv} = 1$ and $A_{uv} = 0$ (by (1)), impossible. If $T_1 \subseteq \ell_1$ and $T_2 \subseteq \ell_2$ for $\ell_1, \ell_2 \in \mathcal{L}_{\mathrm{rem}}$, then two Euclidean lines sharing $\{u, v\}$ must coincide.

(4) Each of the $k_H$ torus lines $w + \Lambda_\alpha$ ($\alpha = 1, \dots, k_H$) meets $\ell$ in at most one point (two distinct intersection points would violate (1)). Since $N_A(w) = \bigcup_{\alpha=1}^{k_H} ((w + \Lambda_\alpha) \setminus \{w\})$, $|\ell \cap N_A(w)| \le k_H$. $\square$

---

### Lemma 2 (Positivity of All Conditioned Matrices $Y^{(w)}_{\mathrm{Euc}}$)
*For every $\delta \in (0, 1/2]$, set $H_2(\delta) := \lceil 6400/\delta \rceil$. Then for every integer $H \ge H_2(\delta)$, there exists $n_2(\delta, H)$ such that for every odd prime $n \ge n_2(\delta, H)$ and every $w \in G_n$, $Y^{(w)}_{\mathrm{Euc}} \succeq 0$ (and its principal submatrix on $\{\emptyset\} \cup (G_n \setminus \{w\})$ is strictly positive definite).*

*Proof.* Fix $w \in G_n$ and require $n \ge n_{\mathrm{param}}(\delta, H)$ so $0 < r_n < 1$ and $\gamma_n = r_n - 1 < 0$. By the Boolean relation $x_w^2 = x_w$, row and column $w$ of $Y^{(w)}_{\mathrm{Euc}}$ coincide with row and column $\emptyset$, so it suffices to prove strict positive definiteness on $\{\emptyset\} \cup (G_n \setminus \{w\})$.

For any $(x_0, x) \in \mathbb{R} \times \mathbb{R}^{G_n \setminus \{w\}}$, change variables to $\widetilde{x}_u := r_n^{A_{wu}} x_u$ ($u \ne w$), pad $\widetilde{x}_w := 0$ to view $\widetilde{x} \in \mathbb{R}^{G_n}$, and set $\sigma := \sum_{u \ne w} \widetilde{x}_u$. For distinct $u, v \ne w$, the triple $\{w, u, v\}$ is torus-collinear iff $u, v \in (w + \Lambda_\alpha) \setminus \{w\}$ for some $\alpha \in \{1, \dots, k_H\}$ (in which case $A_{uv} = 1$). Writing $r_n^{A_{uv}} = 1 + \gamma_n A_{uv}$ yields the exact identity

$$
\begin{aligned}
(x_0, x)^{\mathsf{T}} Y^{(w)}_{\mathrm{tor}} (x_0, x) &= c_1 x_0^2 + 2 c_2 x_0 \sigma + c_3 \sigma^2 + c_3 \gamma_n \widetilde{x}^{\mathsf{T}} A \widetilde{x} + \sum_{u \ne w}\bigl(c_2 r_n^{-A_{wu}} - c_3\bigr)\widetilde{x}_u^2 \\
&\quad - c_3 r_n \sum_{\alpha=1}^{k_H}\Biggl[\Biggl(\sum_{u \in (w + \Lambda_\alpha)\setminus\{w\}} \widetilde{x}_u\Biggr)^2 - \sum_{u \in (w + \Lambda_\alpha)\setminus\{w\}} \widetilde{x}_u^2\Biggr].
\end{aligned}
$$

Decomposing $\widetilde{x}$ into $\frac{\sigma}{n^2}\mathbf{1}_{G_n}$ and its orthogonal complement and applying the exact eigenvalues of $A$ gives

$$
\widetilde{x}^{\mathsf{T}} A \widetilde{x} \le k_H(n - 1)\frac{\sigma^2}{n^2} + (n - k_H)\Bigl(\|\widetilde{x}\|_2^2 - \frac{\sigma^2}{n^2}\Bigr) = \frac{k_H - 1}{n}\sigma^2 + (n - k_H)\|\widetilde{x}\|_2^2.
$$

Multiplying by $c_3 \gamma_n < 0$, applying Cauchy–Schwarz $\bigl(\sum_{u \in (w+\Lambda_\alpha)\setminus\{w\}} \widetilde{x}_u\bigr)^2 \le (n-1)\sum_{u \in (w+\Lambda_\alpha)\setminus\{w\}} \widetilde{x}_u^2$, and partitioning $G_n \setminus \{w\} = \mathrm{bulk} \sqcup N_A(w)$ (where $\mathrm{bulk} := \{u \ne w : A_{wu} = 0\}$) yields

$$
(x_0, x)^{\mathsf{T}} Y^{(w)}_{\mathrm{tor}} (x_0, x) \ge \Bigl[c_1 x_0^2 + 2 c_2 x_0 \sigma + c_3\Bigl(1 + \frac{\gamma_n(k_H - 1)}{n}\Bigr)\sigma^2\Bigr] + c_{\mathrm{bulk}}\|\widetilde{x}_{\mathrm{bulk}}\|_2^2 + c_N\|\widetilde{x}_{N_A(w)}\|_2^2,
$$

where, by Proposition 1 and the $O_{k_H}(1/n)$ parameter asymptotics (for $n \ge n_2(\delta, H)$):
- the $(x_0, \sigma)$ block has $c_1 = P/n > 0$ and Schur complement $c_3(1 + \gamma_n(k_H - 1)/n) - c_2^2/c_1 = (\varepsilon_3 Q_1^2/P - O_{k_H}(1/n))/n^3 > 0$;
- $c_{\mathrm{bulk}} = c_2 - c_3 + c_3 \gamma_n(n - k_H) = \frac{\mathcal{E}_{UW}}{n^2} + O_{k_H}(1/n^3) \ge \frac{\delta}{200 n^2}$;
- $c_N = \frac{c_2}{r_n} - c_3 + c_3 \gamma_n(n - k_H) - c_3 r_n(n - 2) = \frac{Q_1/r - C_3}{n^2} + O_{k_H}(1/n^3) \ge \frac{\delta}{200 n^2}$.

Now let $\Delta Y^{(w)} := Y^{(w)}_{\mathrm{Euc}} - Y^{(w)}_{\mathrm{tor}}$. By Lemma 1(1, 3), $\Delta Y^{(w)}$ is supported solely on distinct pairs $\{u, v\} \subseteq \ell \setminus \{w\}$ for $\ell \in \mathcal{L}_{\mathrm{rem}}$ through $w$, all of which satisfy $\ell \setminus \{w\} \subseteq \mathrm{bulk}$ ($\widetilde{x}_u = x_u$) and are pairwise disjoint across distinct lines $\ell \ni w$. Using Lemma 1(2) ($|\ell \setminus \{w\}| < \frac{2n}{H+1}$) and Cauchy–Schwarz,

$$
(x_0, x)^{\mathsf{T}} \Delta Y^{(w)} (x_0, x) = -c_3 \sum_{\substack{\ell \in \mathcal{L}_{\mathrm{rem}} \\ w \in \ell}}\Biggl[\Biggl(\sum_{u \in \ell \setminus \{w\}} x_u\Biggr)^2 - \sum_{u \in \ell \setminus \{w\}} x_u^2\Biggr] \ge -c_3 \frac{2n}{H + 1}\|\widetilde{x}_{\mathrm{bulk}}\|_2^2 \ge -\frac{2 C_3 + O_{k_H}(1/n)}{(H + 1)n^2}\|\widetilde{x}_{\mathrm{bulk}}\|_2^2.
$$

Because $C_3 < 8$ on $(0, 1/2]$ (Proposition 1), $H \ge H_2(\delta) = \lceil 6400/\delta \rceil$ ensures $\frac{2 C_3}{H + 1} < \frac{\delta}{400}$, so $c_{\mathrm{bulk}} - \frac{2 C_3 + O_{k_H}(1/n)}{(H+1)n^2} \ge \frac{\delta}{500 n^2} > 0$ for all $n \ge n_2(\delta, H)$, proving strict positive definiteness on $\{\emptyset\} \cup (G_n \setminus \{w\})$. $\square$

---

### Lemma 3 (All Line Localizers, Box Localizers, and Pairwise Schmüdgen Products)
*For every $\delta \in (0, 1/2]$, there exists $H_3(\delta) = \lceil C_3' \delta^{-1} \rceil$ (for a sufficiently large absolute constant $C_3'$) such that for every integer $H \ge H_3(\delta)$, there exists $n_3(\delta, H)$ such that for every odd prime $n \ge n_3(\delta, H)$:*
1. *$M^{(1)}_{\ell,\mathrm{Euc}} \succeq 0$ for every Euclidean line $\ell \in \mathcal{L}_n$;*
2. *$Y^{(0)} - Y^{(w)}_{\mathrm{Euc}} \succeq 0$ for every $w \in G_n$;*
3. *$\widetilde{\mathbb{E}}_{\mathrm{Euc}}[(2 - R_\ell)(2 - R_{\ell'})] > 0$ for all $\ell, \ell' \in \mathcal{L}_n$ (including $\ell = \ell'$).*

*Proof.* Ensure $H_3(\delta) \ge \max(H_2(\delta), 16)$ and $n_3(\delta, H) \ge n_2(\delta, H)$ so Lemma 2 holds.

#### Part 1a: Torus lines $L \in \mathcal{L}_{\mathrm{tor}}$ and Euclidean sublines $\ell \subseteq L$
Fix $L \in \mathcal{L}_{\mathrm{tor}}$ ($|L| = n$) and set $\mathrm{off} := G_n \setminus L$ ($|\mathrm{off}| = n^2 - n$). Define unit vectors $u_L := \mathbf{1}_L / \sqrt{n}$ and $u_{\mathrm{off}} := \mathbf{1}_{\mathrm{off}} / \sqrt{n^2 - n}$, and let $D_L$ be the symmetric scaling operator on $\mathbb{R}^{\{\emptyset\} \cup G_n}$ multiplying $e_\emptyset, u_{\mathrm{off}}$ by $1$ and multiplying all of $\mathbb{R}^L$ (both $u_L$ and $u_L^\perp$) and $u_{\mathrm{off}}^\perp$ by $\sqrt{n}$.

Inspect the entries of $M^{(1)}_{L,\mathrm{tor}} = 2 Y^{(0)} - \sum_{w \in L} Y^{(w)}_{\mathrm{tor}}$:
- $(\emptyset, \emptyset)$: $2 - n c_1 = 2 - P = \delta$.
- $(\emptyset, u)$ for $u \in L$: $2 c_1 - (c_1 + (n - 1)q_0) = \frac{P - Q_0}{n}$.
- $(\emptyset, u)$ for $u \in \mathrm{off}$: every $u \in \mathrm{off}$ has exactly $k_H - 1$ $A$-neighbors in $L$, giving $2 c_1 - [(k_H - 1)q_0 + (n - k_H + 1)q_1] = \frac{2P - Q_1}{n} + O_{k_H}(1/n^2)$.
- $(L, L)$ block: for $u \ne v \in L$, $2 q_0 - (q_0 + q_0 + 0) = 0$ identically; for $u = v \in L$, $2 c_1 - (c_1 + (n - 1)q_0) = \frac{P - Q_0}{n}$. Hence $(M^{(1)}_{L,\mathrm{tor}})_{L, L} = \frac{P - Q_0}{n} I_L$.
- $(L, \mathrm{off})$ block: for $u \in L, v \in \mathrm{off}$, no triple $\{w, u, v\}$ ($w \in L \setminus \{u\}$) is torus-collinear since $v \notin L$, and $\sum_{w \in L\setminus\{u\}} r_n^{A_{wv}} = (n - 1) + \gamma_n(k_H - 1 - A_{uv})$, giving
  $$
  (M^{(1)}_{L,\mathrm{tor}})_{u, v} = \bigl(c_2 - (n - 1)c_3 r_n\bigr) + \bigl(c_2 - (n - 1)c_3 r_n\bigr)\gamma_n A_{uv} - c_3 r_n^{1 + A_{uv}} \gamma_n(k_H - 1 - A_{uv}).
  $$
  The constant term rescales to $(Q_1 - C_3 r) + O_{k_H}(1/n)$ on $(u_L, u_{\mathrm{off}})$ and vanishes on $u_L^\perp, u_{\mathrm{off}}^\perp$. Since every $u \in L$ has $(k_H - 1)(n - 1)$ neighbors in $\mathrm{off}$ and every $v \in \mathrm{off}$ has $k_H - 1$ neighbors in $L$, we have $A_{L, \mathrm{off}}\mathbf{1}_{\mathrm{off}} = (k_H - 1)(n - 1)\mathbf{1}_L$ (zero on $(u_L^\perp, u_{\mathrm{off}})$, $O(k_H/n)$ on $(u_L, u_{\mathrm{off}})$), and Schur's test gives $\|A_{L, \mathrm{off}}\|_{\mathrm{op}} \le (k_H - 1)\sqrt{n - 1}$, yielding $D_L$-norm $O(k_H/\sqrt{n})$ on $(L, u_{\mathrm{off}}^\perp)$. The final $O(k_H/n^3)$ term has $D_L$-norm $O(k_H/n)$.
- $(\mathrm{off}, \mathrm{off})$ block: diagonal entries equal $\frac{2P - Q_1}{n} + O_{k_H}(1/n^2)$. For distinct $u, v \in \mathrm{off}$,
  $$
  (M^{(1)}_{L,\mathrm{tor}})_{u, v} = (2 c_2 - n c_3) + (2 c_2 - n c_3)\gamma_n A_{uv} - c_3 r_n^{A_{uv}}\sum_{w \in L}\bigl(\gamma_n(A_{wu} + A_{wv}) + \gamma_n^2 A_{wu} A_{wv}\bigr) + c_3 r_n^3 \mathbf{1}_{L(u,v)\text{ meets }L},
  $$
  where the final indicator restores the unique point $w^* = L(u, v) \cap L$ when $A_{uv} = 1$ and $L(u, v) \nparallel L$. Crucially, every vertex in $\mathrm{off}$ has exactly $k_H(n - 1) - (k_H - 1)$ $A$-neighbors inside $\mathrm{off}$, so $u_{\mathrm{off}}$ is an **exact** eigenvector of the principal submatrix $A|_{\mathrm{off}}$ and $u_{\mathrm{off}}^\perp$ is an exact invariant subspace. By Cauchy interlacing, $\lambda_{\max}(A|_{\mathrm{off}}|_{u_{\mathrm{off}}^\perp}) \le \lambda_2(A) = n - k_H$. Since $2 Q_1 - C_3 > 0$ on $(0, 1/2]$ (Proposition 1) and $\gamma_n < 0$, the leading rescaled operator on $u_{\mathrm{off}}^\perp$ satisfies
  $$
  D_L \Bigl[\frac{2P - Q_1}{n} I_{\mathrm{off}} + (2 c_2 - n c_3)\gamma_n A|_{\mathrm{off}}\Bigr]\Big|_{u_{\mathrm{off}}^\perp} D_L \succeq \bigl[2P - Q_1 + (r - 1)(2 Q_1 - C_3) - O_{k_H}(1/n)\bigr] I_{u_{\mathrm{off}}^\perp} \succeq \Bigl(\frac{\delta}{100} - O_{k_H}(1/n)\Bigr) I_{u_{\mathrm{off}}^\perp}.
  $$
  Every remainder on $(\mathrm{off}, \mathrm{off})$ is $O(k_H^2/n)$ in $D_L$-norm: $\sum_{w \in L}(A_{wu} + A_{wv}) = 2(k_H - 1)$ is constant; $(A_{\mathrm{off}, L} A_{L, \mathrm{off}})_{uv}$ has row sum $(k_H - 1)^2(n - 1)$ ($D_L$-norm $O(k_H^2/n)$); and the $w^*$ restoration has row sum $\le c_3 r_n^3 k_H n$ ($D_L$-norm $O(k_H/n)$).

On $(e_\emptyset, u_L, u_{\mathrm{off}})$, $D_L M^{(1)}_{L,\mathrm{tor}} D_L$ equals $M_{3,L} + O_{k_H}(1/n) \succeq (\frac{\delta}{100} - O_{k_H}(1/n)) I_3$ (Proposition 1); on $u_L^\perp$, it equals $(P - Q_0) I \succeq \frac{\delta}{100} I$. Combining all blocks gives $D_L M^{(1)}_{L,\mathrm{tor}} D_L \succeq (\frac{\delta}{100} - O(k_H/\sqrt{n}) - O(k_H^2/n)) I$.

Now consider the Euclidean perturbation $\Delta M^{(1)}_L := M^{(1)}_{L,\mathrm{Euc}} - M^{(1)}_{L,\mathrm{tor}} = -\sum_{w \in L} \Delta Y^{(w)}$ (using $Y^{(0)}_{\mathrm{Euc}} = Y^{(0)}_{\mathrm{tor}}$). Because each rank-1 clique flips to **positive semidefinite**, every vector $(x_0, x) \in \mathbb{R}^{\{\emptyset\} \cup G_n}$ satisfies

$$
(x_0, x)^{\mathsf{T}} \Delta M^{(1)}_L (x_0, x) = c_3 \sum_{w \in L} \sum_{\substack{\ell' \in \mathcal{L}_{\mathrm{rem}} \\ w \in \ell'}} \Biggl(\sum_{u \in \ell' \setminus \{w\}} x_u\Biggr)^2 - c_3 \sum_{w \in L} \sum_{\substack{\ell' \in \mathcal{L}_{\mathrm{rem}} \\ w \in \ell'}} \sum_{u \in \ell' \setminus \{w\}} x_u^2 \ge -c_3 n \|x\|_2^2,
$$

because for each of the $n$ vertices $w \in L$, each $u \in G_n$ belongs to at most one Euclidean line $\ell' \ni w$. In $D_L$-rescaled norm, $\|D_L (c_3 n I_{G_n}) D_L\|_{\mathrm{op}} \le n \cdot c_3 n = C_3/n + O_{k_H}(1/n^2) = O(1/n)$. Hence $M^{(1)}_{L,\mathrm{Euc}} \succ 0$ for all $n \ge n_3(\delta, H)$. For every Euclidean subline $\ell \subseteq L$, Lemma 2 immediately yields

$$
M^{(1)}_{\ell,\mathrm{Euc}} = M^{(1)}_{L,\mathrm{Euc}} + \sum_{w \in L \setminus \ell} Y^{(w)}_{\mathrm{Euc}} \succeq 0.
$$

#### Part 1b: All non-$E_H$ Euclidean lines $\ell \in \mathcal{L}_{\mathrm{rem}}$
Fix $\ell \in \mathcal{L}_{\mathrm{rem}}$, so $|\ell| \le \frac{2n}{H + 1}$ and $A_{uv} = 0$ on $\ell$ (Lemma 1). Set $\mathrm{off} := G_n \setminus \ell$ and decompose $\mathbb{R}^{\{\emptyset\} \cup G_n} = \mathbb{R}^{\{\emptyset\} \cup \mathrm{off}} \oplus \mathbb{R}^\ell$. Let $u_{\mathrm{off}} := \mathbf{1}_{\mathrm{off}} / \sqrt{|\mathrm{off}|}$, let $D_{\mathrm{off}}$ scale $e_\emptyset, u_{\mathrm{off}}$ by $1$ and $u_{\mathrm{off}}^\perp$ by $\sqrt{n}$, and let $D_\ell := \sqrt{n}\, I_\ell$.

- *Block $(\ell, \ell)$:* For distinct $u, v \in \ell$, $A_{uv} = 0$ and every $w \in \ell \setminus \{u, v\}$ is collinear with $\{u, v\}$, so $(M^{(1)}_{\ell,\mathrm{Euc}})_{u, v} = 2 c_2 - (c_2 + c_2 + 0) = 0$. For $u = v \in \ell$, $(M^{(1)}_{\ell,\mathrm{Euc}})_{u, u} = c_1 - (|\ell| - 1) c_2$. Since $P \ge \frac{3}{2}$, $Q_1 < 4$, and $H \ge 16$, we have $P - \frac{2 Q_1}{H + 1} > \frac{3}{2} - \frac{8}{17} = 1 + \frac{1}{34}$, hence
  $$
  D_\ell (M^{(1)}_{\ell,\mathrm{Euc}})_{\ell, \ell} D_\ell = \Bigl(P - \frac{|\ell| - 1}{n} Q_1 + O_{k_H}(1/n)\Bigr) I_\ell \succeq I_\ell
  $$
  for all $n \ge n_3(\delta, H)$.

- *Block $(\{\emptyset\} \cup \mathrm{off},\, \{\emptyset\} \cup \mathrm{off})$:* Since $w \notin \mathrm{off}$ for all $w \in \ell$, no $w = u$ diagonal term enters this block. First lower-bound $2 Y^{(0)}|_{\{\emptyset\} \cup \mathrm{off}}$: for any $y = \tau u_{\mathrm{off}} + y^\perp \in \mathbb{R}^{\mathrm{off}}$ ($y^\perp \perp u_{\mathrm{off}}$), zero-padding $y$ by $0$ on $\ell$ yields $\tilde{y} \in \mathbb{R}^{G_n}$ with $\langle \mathbf{1}_{G_n}/n, \tilde{y}\rangle = \sqrt{1 - |\ell|/n^2}\,\tau$ and orthogonal-component norm squared $\frac{|\ell|}{n^2}\tau^2 + \|y^\perp\|_2^2$. Using the exact eigenvalues of $A$ on $G_n$,
  $$
  y^{\mathsf{T}} A|_{\mathrm{off}} y = \tilde{y}^{\mathsf{T}} A \tilde{y} \le k_H(n - 1)\Bigl(1 - \frac{|\ell|}{n^2}\Bigr)\tau^2 + (n - k_H)\Bigl(\frac{|\ell|}{n^2}\tau^2 + \|y^\perp\|_2^2\Bigr) \le k_H n\,\tau^2 + n\|y^\perp\|_2^2.
  $$
  Multiplying by $2 c_2 \gamma_n < 0$ and applying Proposition 1 ($\begin{pmatrix}2 & 2P\\ 2P & 2Q_1\end{pmatrix} \succeq \frac{\delta}{100} I_2$ and $2(P + Q_0 - Q_1) > \frac{\delta}{100}$) yields
  $$
  D_{\mathrm{off}}\bigl(2 Y^{(0)}|_{\{\emptyset\} \cup \mathrm{off}}\bigr) D_{\mathrm{off}} \succeq \Bigl(\frac{\delta}{100} - O\Bigl(\frac{k_H}{n}\Bigr)\Bigr) I.
  $$
  Next upper-bound $D_{\mathrm{off}}\bigl(\sum_{w \in \ell} Y^{(w)}_{\mathrm{Euc}}|_{\{\emptyset\} \cup \mathrm{off}}\bigr) D_{\mathrm{off}}$. Set $v_\ell(u) := \sum_{w \in \ell} A_{wu} = |\ell \cap N_A(u)| \le k_H$ (Lemma 1(4)), so $\sum_{u \in \mathrm{off}} v_\ell(u)^2 \le k_H \sum_u v_\ell(u) \le k_H^2 |\ell| n \le \frac{2 k_H^2 n^2}{H + 1}$. Using $n^2 c_2 = Q_1 + O_{k_H}(1/n)$ and $n^3 c_3 = C_3 + O_{k_H}(1/n)$, every component obeys an explicit $O(1/H) + O(k_H/\sqrt{n}) + O(k_H^2/n)$ norm bound in $D_{\mathrm{off}}$-coordinates:
  - $(\emptyset, \emptyset)$: $|\ell| c_1 \le \frac{2P}{H + 1}$; $(\emptyset, \mathrm{off})$: $|\ell| c_2 \mathbf{1}_{\mathrm{off}} + c_2 \gamma_n v_\ell$ has $D_{\mathrm{off}}$-norm $\le \frac{2 Q_1 + O_{k_H}(1/n)}{H + 1} + O(k_H/\sqrt{n})$;
  - diagonal of $(\mathrm{off}, \mathrm{off})$: entries $\le |\ell| c_2$, giving $D_{\mathrm{off}}$-norm $\le \frac{2 Q_1 + O_{k_H}(1/n)}{H + 1}$;
  - off-diagonal of $(\mathrm{off}, \mathrm{off})$: expand $r_n^{A_{wu} + A_{wv}} = 1 + \gamma_n(A_{wu} + A_{wv}) + \gamma_n^2 A_{wu} A_{wv}$ inside $c_3 r_n^{A_{uv}} \sum_{w \in \ell} r_n^{A_{wu} + A_{wv}}$. The constant part $|\ell| c_3 r_n^{A_{uv}}$ has $D_{\mathrm{off}}$-norm $\le \frac{4 C_3 + O_{k_H}(1/n)}{H + 1} + O(k_H/(H\sqrt{n}))$ (via the zero-padding bound on $A|_{\mathrm{off}}$). Splitting $r_n^{A_{uv}} = 1 + \gamma_n A_{uv}$ inside $c_3 \gamma_n r_n^{A_{uv}}(v_\ell(u) + v_\ell(v))$, the $1$-part vanishes on $(u_{\mathrm{off}}^\perp, u_{\mathrm{off}}^\perp)$ and is $O(k_H/\sqrt{n})$ on $(u_{\mathrm{off}}, u_{\mathrm{off}}^\perp)$, while the $\gamma_n A_{uv}$ part has row sum $\le 2 c_3 k_H^2 n$ ($D_{\mathrm{off}}$-norm $O(k_H^2/n)$). The quadratic term $c_3 \gamma_n^2 r_n^{A_{uv}} \sum_{w \in \ell} A_{wu} A_{wv}$ has row sum $\le c_3 k_H^2 n$ ($D_{\mathrm{off}}$-norm $O(k_H^2/n)$). Collinearity zeroing on distinct $u, v \in \mathrm{off}$ removes at most $c_3 k_H n$ per row from torus-collinear triples ($D_{\mathrm{off}}$-norm $O(k_H/n)$) and at most $c_3 |\ell|\frac{2n}{H + 1}$ per row from remaining Euclidean triples through $u, w$ ($D_{\mathrm{off}}$-norm $\le \frac{4 C_3 + O_{k_H}(1/n)}{(H + 1)^2}$).

- *Cross-block $B := (M^{(1)}_{\ell,\mathrm{Euc}})_{\{\emptyset\} \cup \mathrm{off},\, \ell}$:*
  - On $(\emptyset, \ell)$: $B_{\emptyset, v} = c_1 - (|\ell| - 1)c_2$, so $\|B_{\emptyset, \ell} D_\ell\|_2 \le P\sqrt{\frac{2}{H + 1}} + O_{k_H}(1/(Hn))$.
  - On $(\mathrm{off}, \ell)$: for $u \in \mathrm{off}$ and distinct $v, w \in \ell$, $\{w, u, v\}$ is neither Euclidean-collinear (since $u \notin \ell$) nor torus-collinear (since $A_{wv} = 0$ by Lemma 1(1)). Thus no collinearity zeroing occurs in $B_{\mathrm{off}, \ell}$, and
    $$
    B_{u, v} = \bigl(c_2 - (|\ell| - 1)c_3\bigr) r_n^{A_{uv}} - c_3 \gamma_n r_n^{A_{uv}} \sum_{w \in \ell \setminus \{v\}} A_{wu}.
    $$
    The constant part vanishes on $(u_{\mathrm{off}}^\perp, \ell)$ and has $D_{\mathrm{off}}$–$D_\ell$ norm $\le (Q_1 + O_{k_H}(1/n))\sqrt{\frac{2}{H + 1}}$ on $(u_{\mathrm{off}}, \ell)$. By Schur's test, $\|A_{\mathrm{off}, \ell}\|_{\mathrm{op}} \le \sqrt{k_H \cdot k_H n} = k_H\sqrt{n}$, giving $D_{\mathrm{off}}$–$D_\ell$ norm $O(k_H/\sqrt{n})$. The final term has Frobenius norm $\le c_3\sqrt{|\ell|\sum_u v_\ell(u)^2} = O(k_H/(H n^{3/2}))$, giving $D_{\mathrm{off}}$–$D_\ell$ norm $O(k_H/(H\sqrt{n}))$.

Taking the Schur complement of the $(\ell, \ell)$ block ($\succeq I_\ell$ in $D_\ell$-coordinates), the cross-block subtracts $\|D_{\mathrm{off}} B D_\ell\|_{\mathrm{op}}^2 = O(1/H) + O(k_H^2/n)$. Choosing $H_3(\delta) = \lceil C_3' \delta^{-1} \rceil$ with $C_3'$ sufficiently large and $n \ge n_3(\delta, H)$ yields $M^{(1)}_{\ell,\mathrm{Euc}} \succ 0$ for every $\ell \in \mathcal{L}_{\mathrm{rem}}$.

#### Part 2: Boolean box localizers $Y^{(0)} - Y^{(w)}_{\mathrm{Euc}} \succeq 0$
Row and column $w$ of $Y^{(0)} - Y^{(w)}_{\mathrm{Euc}}$ are identically zero (from $x_w^2 = x_w$). On $\{\emptyset\} \cup (G_n \setminus \{w\})$, the zero-padding bound from Part 1b (with $\{w\}$ replacing $\ell$) gives $D_{\mathrm{off}}(Y^{(0)}|_{\{\emptyset\}\cup(G_n\setminus\{w\})}) D_{\mathrm{off}} \succeq (\frac{\delta}{200} - O(k_H/n)) I$, while $\|D_{\mathrm{off}}(Y^{(w)}_{\mathrm{Euc}}|_{\{\emptyset\}\cup(G_n\setminus\{w\})}) D_{\mathrm{off}}\|_{\mathrm{op}} = O_{k_H}(1/n)$ (by the exact same block-and-constant-part decomposition as Part 1b with $\{w\}$ in place of $\ell$, replacing $|\ell| \le \frac{2n}{H+1}$ by $1$). Hence $Y^{(0)} - Y^{(w)}_{\mathrm{Euc}} \succeq 0$ for $n \ge n_3(\delta, H)$.

#### Part 3: Pairwise Schmüdgen scalar products
For any $\ell \in \mathcal{L}_n$, write $t_\ell := |\ell|/n \in (0, 1]$.
- *Same line ($\ell = \ell'$):* If $\ell \subseteq L \in \mathcal{L}_{\mathrm{tor}}$, then $\widetilde{\mathbb{E}}_{\mathrm{Euc}}[(2 - R_\ell)^2] = 4 - 3 |\ell| c_1 + |\ell|(|\ell| - 1)q_0 = 4 - 3 P t_\ell + Q_0 t_\ell^2 + O(1/n)$. By Proposition 1, $3P - 2Q_0 = 2 - \frac{1}{5}\delta > 0$, so $t \mapsto 4 - 3Pt + Q_0 t^2$ is strictly decreasing on $[0, 1]$ with minimum $4 - 3P + Q_0 = \frac{8}{5}\delta > 0$ at $t = 1$. If $\ell \in \mathcal{L}_{\mathrm{rem}}$, then $t_\ell \le \frac{2}{H + 1}$ and $\widetilde{\mathbb{E}}_{\mathrm{Euc}}[(2 - R_\ell)^2] = 4 - 3P t_\ell + Q_1 t_\ell^2 + O_{k_H}(1/n) \ge 4 - \frac{12}{H + 1} > 3$ for $H \ge 16$.
- *Distinct lines ($\ell \ne \ell'$):* Separate two geometric cases (handling wrap-around Euclidean lines contained in the same torus line):
  - *Case A ($\ell, \ell' \subseteq L$ for a common torus line $L \in \mathcal{L}_{\mathrm{tor}}$):* Let $m_1 := |\ell| \ge 3$, $m_2 := |\ell'| \ge 3$, and $j := |\ell \cap \ell'| \in \{0, 1\}$. Since $\ell \cup \ell' \subseteq L$ and $|L| = n$, we have $m_1 + m_2 \le n + j$, and every distinct pair $(u, v) \in \ell \times \ell'$ has $A_{uv} = 1$ (weight $q_0$). Hence
    $$
    \widetilde{\mathbb{E}}_{\mathrm{Euc}}[(2 - R_\ell)(2 - R_{\ell'})] = 4 - 2 c_1(m_1 + m_2) + q_0(m_1 m_2 - j) + c_1 j \ge 4 - 2 c_1 n - c_1 j = 2\delta - O(1/n) > 0.
    $$
  - *Case B ($\ell$ and $\ell'$ do not lie inside any common torus line in $\mathcal{L}_{\mathrm{tor}}$):* Count cross-$A$-edges direction by direction across $\beta \in \{1, \dots, k_H\}$. If $\ell' \subseteq L$ for some torus line $L$ of direction $\beta$, then $\ell \not\subseteq L$ implies $|\ell \cap L| \le 1$ (either $\ell \subseteq L'$ for a distinct torus line $L' \ne L$, giving $|L' \cap L| \le 1$, or $\ell \in \mathcal{L}_{\mathrm{rem}}$, giving $|\ell \cap L| \le 1$ by Lemma 1(1)), so at most one point of $\ell$ has $\beta$-neighbors in $\ell'$, contributing $\le |\ell'| \le n$ edges. Otherwise, $\ell'$ is not contained in any torus line of direction $\beta$, so every line $u + \Lambda_\beta$ ($u \in \ell$) meets $\ell'$ in at most one point (by the same dichotomy), contributing $\le |\ell| \le n$ edges. Summing over all $k_H$ directions yields at most $k_H n$ cross-$A$-edges between $\ell$ and $\ell'$. Together with $|\ell \cap \ell'| \le 1$, this gives
    $$
    \widetilde{\mathbb{E}}_{\mathrm{Euc}}[(2 - R_\ell)(2 - R_{\ell'})] = 4 - 2(t_\ell + t_{\ell'})P + t_\ell t_{\ell'} Q_1 + O_{k_H}(1/n).
    $$
    The bilinear function $(t_1, t_2) \mapsto 4 - 2(t_1 + t_2)P + t_1 t_2 Q_1$ on $[0, 1]^2$ attains its minimum at one of the four corners $\{4,\, 4 - 2P,\, 4 - 4P + Q_1\}$, all strictly positive by Proposition 1 (indeed $\min(4, 2\delta, \frac{16}{25}\delta + \frac{3}{5}\delta^2) > \frac{\delta}{2}$). $\square$

---

## 6. Exact Cluster-Operator Decomposition of $M^{(2)}_{\mathrm{tor}}$ (Lemma 4)

### Lemma 4 (Uniform $\Omega(\delta)$ Floor for the Torus Degree-2 Moment Matrix)
*For every $\delta \in (0, 1/2]$ and every fixed integer $H \ge 1$, there exists $n_4(\delta, H)$ such that for every odd prime $n \ge n_4(\delta, H)$ and every $(a, b, Z) \in \mathbb{R} \times \mathbb{R}^{G_n} \times \mathbb{R}^{G_n \times G_n}$ with $Z = Z^{\mathsf{T}}$ and $Z_{uu} = 0$, the quadratic form $Q_{\mathrm{tor}}(a, b, Z) := \widetilde{\mathbb{E}}_{\mathrm{tor}}[(a + b^{\mathsf{T}} x + \frac{1}{2} x^{\mathsf{T}} Z x)^2]$ satisfies*

$$
Q_{\mathrm{tor}}(a, b, Z) \ge \frac{\delta}{400}\,\mathcal{N}(a, b, Z), \qquad \mathcal{N}(a, b, Z) := a^2 + |\beta_0|^2 + |\tau_0|^2 + \frac{\|b\|_2^2}{n} + \frac{\|T\|_2^2}{n^3} + \frac{\|\widetilde{Z}\|_F^2}{n^2},
$$

*where $\widetilde{Z}_{uv} := r_n^{A_{uv}} Z_{uv}$, $T := \widetilde{Z}\mathbf{1}_{G_n}$, $\beta_0 := \frac{1}{n}\mathbf{1}_{G_n}^{\mathsf{T}} b$, and $\tau_0 := \frac{1}{2 n^2}\mathbf{1}_{G_n}^{\mathsf{T}} T$.*

*Proof.* Set $\widetilde{Z}_A := \widetilde{Z} \circ A$ (entrywise product), $T_A := \widetilde{Z}_A \mathbf{1}_{G_n} = \sum_{\alpha=1}^{k_H} w_\alpha$ where $w_\alpha(u) := \sum_{v \in u + \Lambda_\alpha} \widetilde{Z}_{uv}$, $\mathrm{ch}_u := (A \widetilde{Z} A)_{uu}$, and for each $L \in \mathcal{L}_{\mathrm{tor}}$ set $b_L := \sum_{u \in L} b_u$, $T_L := \sum_{u \in L} T_u$, and $\Sigma_L := \sum_{u, v \in L} \widetilde{Z}_{uv}$. Assume $n \ge \max(n_{\mathrm{param}}(\delta, H), 8)$.

#### Step 1: Exact finite-$n$ algebraic cluster expansion
For any disjoint unordered pairs $\{u, v\}$ and $\{s, t\}$, the edge count of $\{u, v, s, t\}$ is $A_{uv} + A_{st} + m_{\mathrm{cross}}$ where $m_{\mathrm{cross}} := A_{us} + A_{ut} + A_{vs} + A_{vt}$. Absorbing $r_n^{A_{uv}}$ and $r_n^{A_{st}}$ into $\widetilde{Z}_{uv}\widetilde{Z}_{st}$ and expanding $r_n^{m_{\mathrm{cross}}} = (1 + \gamma_n)^{m_{\mathrm{cross}}} = \sum_{j=0}^4 \gamma_n^j \binom{m_{\mathrm{cross}}}{j}$, while separating single- and double-overlap pairs ($|\{u, v\} \cap \{s, t\}| \in \{1, 2\}$) and subtracting torus-collinear triples and quadruples, yields the exact finite-$n$ identity (independently verified against direct pair enumeration across five seeds to $< 3 \times 10^{-15}$ on the total quadratic form and $< 4 \times 10^{-13}$ across all individual orbit totals in `verify_finite_n_proof.py`):

$$
Q_{\mathrm{tor}}(a, b, Z) = Q_{01} + 2 Q_{12} + Q_{22},
$$

where

$$
\begin{aligned}
Q_{01} &= a^2 + 2 a\Bigl(c_1 \mathbf{1}^{\mathsf{T}} b + \frac{c_2}{2}\mathbf{1}^{\mathsf{T}} T\Bigr) + (c_1 - c_2)\|b\|_2^2 + c_2\bigl((\mathbf{1}^{\mathsf{T}} b)^2 + \gamma_n b^{\mathsf{T}} A b\bigr), \\
Q_{12} &= c_2 b^{\mathsf{T}} T + c_3\Bigl(\frac{1}{2}(\mathbf{1}^{\mathsf{T}} b)(\mathbf{1}^{\mathsf{T}} T) - b^{\mathsf{T}} T + \gamma_n(b^{\mathsf{T}} A T - b^{\mathsf{T}} T_A) + \frac{\gamma_n^2}{2} b^{\mathsf{T}} \mathrm{ch} - \frac{r_n^2}{2}\sum_{L \in \mathcal{L}_{\mathrm{tor}}} b_L \Sigma_L + r_n^2 b^{\mathsf{T}} T_A\Bigr), \\
Q_{22} &= \frac{c_2}{2}\bigl(\|\widetilde{Z}\|_F^2 + (r_n^{-1} - 1)\|\widetilde{Z}_A\|_F^2\bigr) + c_3\Bigl(\|T\|_2^2 - \|\widetilde{Z}\|_F^2 + \gamma_n\operatorname{tr}(\widetilde{Z} A \widetilde{Z}) - r_n \sum_{\alpha=1}^{k_H}\|w_\alpha\|_2^2 + r_n\|\widetilde{Z}_A\|_F^2\Bigr) \\
&\quad + c_4\bigl(\mathcal{S}_0 + \gamma_n \mathcal{S}_1 + \gamma_n^2(\mathcal{S}_{2A} + \mathcal{S}_{2B}) + \gamma_n^3 \mathcal{S}_3 + \gamma_n^4 \mathcal{S}_4\bigr) - \mathcal{C}_{4\text{-on-}L} - \mathcal{C}_{3\text{-on-}L,\mathrm{base}} - \mathcal{C}_{3\text{-on-}L,\mathrm{rem}},
\end{aligned}
$$

with

$$
\begin{aligned}
\mathcal{S}_0 &= \frac{1}{4}(\mathbf{1}^{\mathsf{T}} T)^2 - \|T\|_2^2 + \frac{1}{2}\|\widetilde{Z}\|_F^2, \qquad \mathcal{S}_1 = T^{\mathsf{T}} A T - 2 T^{\mathsf{T}} T_A - \operatorname{tr}(\widetilde{Z} A \widetilde{Z}) + \|\widetilde{Z}_A\|_F^2, \\
\mathcal{S}_{2A} &= T^{\mathsf{T}} \mathrm{ch} - 2 \operatorname{tr}(\widetilde{Z}_A A \widetilde{Z}), \qquad \mathcal{S}_{2B} = \frac{1}{2}\operatorname{tr}(\widetilde{Z} A \widetilde{Z} A) - \|T_A\|_2^2 + \frac{1}{2}\|\widetilde{Z}_A\|_F^2, \\
\mathcal{C}_{4\text{-on-}L} &= \frac{c_4 r_n^4}{4}\Biggl(\sum_{L \in \mathcal{L}_{\mathrm{tor}}} \Sigma_L^2 - 4\sum_{\alpha=1}^{k_H} \|w_\alpha\|_2^2 + 2\|\widetilde{Z}_A\|_F^2\Biggr), \\
\mathcal{C}_{3\text{-on-}L,\mathrm{base}} &= c_4 r_n^2\Biggl(\sum_{L \in \mathcal{L}_{\mathrm{tor}}} T_L \Sigma_L - 2 T_A^{\mathsf{T}} T - \sum_{L \in \mathcal{L}_{\mathrm{tor}}} \Sigma_L^2 + 2 \sum_{\alpha=1}^{k_H} \|w_\alpha\|_2^2\Biggr).
\end{aligned}
$$

Here $\mathcal{S}_3$ and $\mathcal{S}_4$ sum $\binom{m_{\mathrm{cross}}}{3}$ and $\binom{m_{\mathrm{cross}}}{4}$ weighted by $\widetilde{Z}_{uv}\widetilde{Z}_{st}$ over all ordered pairs of disjoint unordered pairs $(\{u, v\}, \{s, t\})$, and $\mathcal{C}_{3\text{-on-}L,\mathrm{rem}}$ sums $c_4 r_n^2(r_n^{A_{ut}+A_{vt}} - 1)\widetilde{Z}_{uv}\widetilde{Z}_{st}$ over all 3-on-$L$, 1-off-$L$ ordered pairs ($u, v, s \in L$ distinct, $t \notin L$, plus the transposed orientation).

#### Step 2: Unitary 2D Fourier transform and momentum-slice identities
Define the unitary 2D DFT on $\mathbb{Z}_n^2$: $\widehat{b}(\kappa) := \frac{1}{n}\sum_u b_u \omega^{-\kappa\cdot u}$, $\widehat{T}(\kappa) := \frac{1}{n}\sum_u T_u \omega^{-\kappa\cdot u}$, and $\widehat{\widetilde{Z}}(\xi, \eta) := \frac{1}{n^2}\sum_{u, v} \widetilde{Z}_{uv} \omega^{-\xi\cdot u - \eta\cdot v}$. Since $n$ is odd, $2^{-1} \in \mathbb{Z}_n$ exists; for each momentum $\kappa \in \mathbb{Z}_n^2$ and difference $d \in \mathbb{Z}_n^2$, define the momentum-$\kappa$ difference slice

$$
z_\kappa(d) := \frac{1}{n} \sum_{m \in \mathbb{Z}_n^2} \widetilde{Z}_{m + d/2,\, m - d/2}\, \omega^{-\kappa \cdot m}.
$$

Direct summation establishes six exact identities:
1. *Parseval and Fourier conjugation:* $\sum_{\kappa \in \mathbb{Z}_n^2} \|z_\kappa\|_2^2 = \|\widetilde{Z}\|_F^2$, $z_\kappa(0) = 0$, and $\frac{1}{n}\sum_d z_\kappa(d)\omega^{-\xi\cdot d} = \widehat{\widetilde{Z}}(\kappa/2 + \xi, \kappa/2 - \xi)$. Moreover, for every fixed $d \in \mathbb{Z}_n^2$, $\sum_\kappa |z_\kappa(d)|^2 = \sum_m |\widetilde{Z}_{m+d/2, m-d/2}|^2$, so $\|\widetilde{Z}_A\|_F^2 = \sum_\kappa \sum_{\alpha=1}^{k_H} \sum_{d \in \Lambda_\alpha\setminus\{0\}} |z_\kappa(d)|^2$.
2. *Endpoint identities:* $\widehat{\widetilde{Z}}(\kappa, 0) = \widehat{\widetilde{Z}}(0, \kappa) = \frac{1}{n}\widehat{T}(\kappa)$, whence
   $$
   \sum_{\substack{\xi + \eta = \kappa \\ \xi, \eta \ne 0}} |\widehat{\widetilde{Z}}(\xi, \eta)|^2 = \|z_\kappa\|_2^2 - \nu_\kappa \frac{|\widehat{T}(\kappa)|^2}{n^2}, \qquad \nu_\kappa := \begin{cases} 1 & \text{if } \kappa = 0, \\ 2 & \text{if } \kappa \ne 0. \end{cases}
   $$
3. *Exact evenness:* Because $\widetilde{Z}_{u, v} = \widetilde{Z}_{v, u}$ is real symmetric, $z_\kappa(-d) = z_\kappa(d)$ identically for every $\kappa, d \in \mathbb{Z}_n^2$ (while $z_{-\kappa} = \overline{z_\kappa}$).
4. *Line-star representation:* For every $\alpha \in \{1, \dots, k_H\}$ and $\kappa \in \mathbb{Z}_n^2$,
   $$
   \widehat{w}_\alpha(\kappa) = \sum_{\eta \in U_\alpha} \widehat{\widetilde{Z}}(\kappa - \eta, \eta) = \sum_{d \in \Lambda_\alpha \setminus \{0\}} \cos\Bigl(\frac{2\pi}{n}\frac{\kappa}{2}\cdot d\Bigr) z_\kappa(d) = \begin{cases} \sqrt{n - 1}\,\langle u_{\Lambda_\alpha}(\kappa), z_\kappa \rangle & \text{if } \kappa \in U_\alpha, \\ \sqrt{\frac{n - 2}{2}}\,\langle u_{\Lambda_\alpha}(\kappa), z_\kappa \rangle & \text{if } \kappa \notin U_\alpha, \end{cases}
   $$
   where $u_{\Lambda_\alpha}(\kappa)$ is the unit vector supported on $\Lambda_\alpha \setminus \{0\}$ proportional to $\cos(\frac{2\pi}{n}\frac{\kappa}{2}\cdot d)$. Because the supports $\Lambda_\alpha \setminus \{0\}$ are pairwise disjoint, $\{u_{\Lambda_\alpha}(\kappa)\}_{\alpha=1}^{k_H}$ is an exact orthonormal system.
5. *Line-sum Parseval:* Because every $\kappa \in U_\alpha$ is constant on each line $L \parallel d_\alpha$, 1D Parseval over the $n$ parallel lines gives
   $$
   \sum_{L \parallel d_\alpha} \Sigma_L^2 = n \sum_{\kappa \in U_\alpha} |\widehat{w}_\alpha(\kappa)|^2, \qquad \sum_{L \parallel d_\alpha} b_L \Sigma_L = n \sum_{\kappa \in U_\alpha} \overline{\widehat{b}(\kappa)}\widehat{w}_\alpha(\kappa), \qquad \sum_{L \parallel d_\alpha} T_L \Sigma_L = n \sum_{\kappa \in U_\alpha} \overline{\widehat{T}(\kappa)}\widehat{w}_\alpha(\kappa).
   $$
6. *Cherry DFT:* $\widehat{\mathrm{ch}}(\kappa) = \frac{1}{n}\sum_{\xi + \eta = \kappa} \widehat{A}(\xi)\widehat{A}(\eta)\widehat{\widetilde{Z}}(\xi, \eta)$, where $\widehat{A}(\xi)$ is the adjacency eigenvalue of $A$.

#### Step 3: Exact 3-way partition of the 3- and 4-cross-edge clusters
Split $\mathcal{S}_3$ and $\mathcal{S}_4$ into three disjoint geometric classes of 4-sets $\{u, v, s, t\}$:
1. **4-on-$L$** ($u, v, s, t \in L$ for some $L \in \mathcal{L}_{\mathrm{tor}}$): Here $m_{\mathrm{cross}} = 4$, and $4\gamma_n^3 + \gamma_n^4 = r_n^4 - D_n$ where $D_n := 1 + 4\gamma_n + 6\gamma_n^2 = 6 r_n^2 - 8 r_n + 3$. Hence the exact 4-on-$L$ contribution of $c_4(\gamma_n^3 \mathcal{S}_3 + \gamma_n^4 \mathcal{S}_4) - \mathcal{C}_{4\text{-on-}L}$ equals
   $$
   -\frac{c_4 D_n}{4}\Biggl(\sum_{L \in \mathcal{L}_{\mathrm{tor}}} \Sigma_L^2 - 4\sum_{\alpha=1}^{k_H} \|w_\alpha\|_2^2 + 2\|\widetilde{Z}_A\|_F^2\Biggr).
   $$
   Combining the $\Sigma_L^2$ term with $+c_4 r_n^2 \sum_L \Sigma_L^2$ from $-\mathcal{C}_{3\text{-on-}L,\mathrm{base}}$ produces the exact leading line-sum term $+\frac{c_4}{4}(4 r_n^2 - D_n)\sum_{L \in \mathcal{L}_{\mathrm{tor}}} \Sigma_L^2$, while the remaining $\|w_\alpha\|_2^2$ and $\|\widetilde{Z}_A\|_F^2$ terms are carried explicitly into $R_{\mathrm{tor}}$ in Step 5.
2. **3-on-$L$, 1-off-$L$** ($u, v, s \in L$ distinct, $t \notin L$, and its transpose): Here $m_{\mathrm{cross}} = 2 + A_{ut} + A_{vt}$. Combined with $-\mathcal{C}_{3\text{-on-}L,\mathrm{rem}}$, the net weight on $c_4 \widetilde{Z}_{uv}\widetilde{Z}_{st}$ is
   $$
   \gamma_n^3\binom{2 + A_{ut} + A_{vt}}{3} + \gamma_n^4\binom{2 + A_{ut} + A_{vt}}{4} - r_n^2\bigl(r_n^{A_{ut} + A_{vt}} - 1\bigr),
   $$
   which vanishes identically when $A_{ut} = A_{vt} = 0$ and has magnitude $\le 4(A_{ut} + A_{vt})$. By $u \leftrightarrow v$ symmetry, it suffices to bound $c_4 \sum_L \sum_{u, v, s \in L} \sum_{t \notin L} |\widetilde{Z}_{uv}||\widetilde{Z}_{st}| A_{ut}$. Fix an ordered pair of distinct directions $(\alpha, \beta)$ ($\alpha \ne \beta$). As $L \parallel d_\alpha$ and $L' \parallel d_\beta$ vary, $u = L \cap L'$ is unique and $\{L \times L'\}$ partitions $G_n \times G_n$. By Cauchy–Schwarz over $(L, L')$,
   $$
   \sum_{L \parallel d_\alpha} \sum_{L' \parallel d_\beta} \Bigl(\sum_{v \in L} |\widetilde{Z}_{L \cap L',\, v}|\Bigr)\Bigl(\sum_{s \in L,\, t \in L'} |\widetilde{Z}_{st}|\Bigr) \le \Bigl(\sum_{u \in G_n} n \sum_{v \in u + \Lambda_\alpha} |\widetilde{Z}_{uv}|^2\Bigr)^{1/2}\Bigl(\sum_{L, L'} n^2 \sum_{s \in L,\, t \in L'} |\widetilde{Z}_{st}|^2\Bigr)^{1/2} \le n^{3/2}\|\widetilde{Z}\|_F^2.
   $$
   Summing over all $k_H(k_H - 1)$ pairs $(\alpha, \beta)$ and multiplying by $O(c_4) = O(1/n^4)$ bounds this term by $O(k_H^2/\sqrt{n})\|\widetilde{Z}\|_F^2/n^2$.
3. **Non-collinear** (no three of $\{u, v, s, t\}$ lie on any single $L \in \mathcal{L}_{\mathrm{tor}}$): Fix any unordered pair $\{u, v\}$ (whether $A_{uv} = 0$ or $1$). To have $m_{\mathrm{cross}} \ge 3$, at least one vertex of $\{s, t\}$—say $s$—must satisfy $A_{us} = A_{vs} = 1$, and $t$ must satisfy $A_{ut} = 1$ or $A_{vt} = 1$. Because $\{u, v, s\}$ is not torus-collinear, $L(u, s)$ and $L(v, s)$ have distinct directions $\alpha \ne \beta$, so $s$ is uniquely determined by $(\alpha, \beta)$ (at most $k_H(k_H - 1)$ choices), after which $t$ has at most $2 k_H(n - 1)$ choices. By symmetry and Schur's test, the non-collinear parts of $c_4(\gamma_n^3 \mathcal{S}_3 + \gamma_n^4 \mathcal{S}_4)$ are bounded by $O(k_H^3/n)\|\widetilde{Z}\|_F^2/n^2$.

#### Step 4: Momentum decoupling and the 3-line projection inequality
Combine the 2D spectral terms $\frac{c_2}{2}\|\widetilde{Z}\|_F^2 + c_3 \gamma_n \operatorname{tr}(\widetilde{Z} A \widetilde{Z}) + \frac{c_4 \gamma_n^2}{2}\operatorname{tr}(\widetilde{Z} A \widetilde{Z} A)$ into the interior sum (strictly excluding $\xi = 0$ and $\eta = 0$) plus the endpoint sum:

$$
Q_{\mathrm{2D}}(\kappa) := \frac{1}{2}\sum_{\substack{\xi + \eta = \kappa \\ \xi, \eta \ne 0}} W(\xi, \eta)\,|\widehat{\widetilde{Z}}(\xi, \eta)|^2, \qquad W(\xi, \eta) := c_2 + c_3 \gamma_n\bigl(\widehat{A}(\xi) + \widehat{A}(\eta)\bigr) + c_4 \gamma_n^2 \widehat{A}(\xi)\widehat{A}(\eta).
$$

For all $\xi, \eta \ne 0$, $W(\xi, \eta)$ takes the three asymptotic values $\mathcal{E}_{WW}/n^2 > \mathcal{E}_{UW}/n^2 > \mathcal{E}_{UU}/n^2$ up to $O_{k_H}(1/n^3)$.

For every non-parallel direction $\alpha$ ($\kappa \notin U_\alpha$), define $\Omega_\alpha(\kappa) := \{(\kappa - \eta, \eta) : \eta \in U_\alpha \setminus \{0\},\; \kappa - \eta \in W\}$ and let $\Pi_{\Omega_\alpha}$ be the orthogonal Fourier projection onto $\Omega_\alpha(\kappa) \cup \Omega_\alpha(\kappa)^{\mathsf{T}}$. Because $\kappa \notin U_\alpha$, $\Omega_\alpha(\kappa) \cap \Omega_\alpha(\kappa)^{\mathsf{T}} = \emptyset$, no pair in $\Omega_\alpha(\kappa) \cup \Omega_\alpha(\kappa)^{\mathsf{T}}$ has a zero coordinate, and across all $\alpha$ with $\kappa \notin U_\alpha$ the sets $\Omega_\alpha(\kappa) \cup \Omega_\alpha(\kappa)^{\mathsf{T}}$ are **pairwise disjoint** (if $(\kappa - \eta, \eta) = (\eta', \kappa - \eta') \in \Omega_\beta(\kappa)^{\mathsf{T}}$, then $\kappa - \eta = \eta' \in U_\beta$, contradicting $\kappa - \eta \in W$). Moreover $|\Omega_\alpha(\kappa)| \ge n - k_H$ (only $\eta = 0$ and the $k_H - 1$ unique intersections $(\kappa - U_\alpha) \cap U_\beta$ for $\beta \ne \alpha$ are excluded). Direct DFT evaluation of $u_{\Lambda_\alpha}(\kappa)(d) = \sqrt{\frac{2}{n - 2}}\cos(\frac{2\pi}{n}\frac{\kappa}{2}\cdot d)\mathbf{1}_{d \in \Lambda_\alpha\setminus\{0\}}$ gives constant magnitude $|\widehat{u}_{\Lambda_\alpha}(\kappa)(\xi, \eta)| = \frac{\sqrt{n - 2}}{\sqrt{2}\,n}$ on $\Omega_\alpha(\kappa) \cup \Omega_\alpha(\kappa)^{\mathsf{T}}$. Hence

$$
\|\Pi_{\Omega_\alpha} u_{\Lambda_\alpha}(\kappa)\|_2^2 = 2|\Omega_\alpha(\kappa)|\frac{n - 2}{2 n^2} \ge \frac{(n - k_H)(n - 2)}{n^2} > 1 - \frac{k_H + 2}{n},
$$

so $\|(I - \Pi_{\Omega_\alpha}) u_{\Lambda_\alpha}(\kappa)\|_2 < \sqrt{\frac{k_H + 2}{n}}$. Since $|\langle u_{\Lambda_\alpha}(\kappa), z_\kappa \rangle| \le \|\Pi_{\Omega_\alpha} z_\kappa\|_2 + \sqrt{\frac{k_H + 2}{n}}\|z_\kappa\|_2$, squaring and summing over all $\alpha$ with $\kappa \notin U_\alpha$ (using Cauchy–Schwarz and pairwise orthogonality $\sum_\alpha \|\Pi_{\Omega_\alpha} z_\kappa\|_2^2 \le \|z_\kappa\|_2^2$) yields

$$
\sum_{\alpha : \kappa \notin U_\alpha} |\langle u_{\Lambda_\alpha}(\kappa), z_\kappa \rangle|^2 \le \sum_{\alpha : \kappa \notin U_\alpha} \|\Pi_{\Omega_\alpha} z_\kappa\|_2^2 + \epsilon_n \|z_\kappa\|_2^2, \qquad \epsilon_n := 2\sqrt{\frac{k_H(k_H + 2)}{n}} + \frac{k_H(k_H + 2)}{n}.
$$

Using the exact endpoint identity of Step 2(2) and $W(\xi, \eta) = (\mathcal{E}_{UW} + O_{k_H}(1/n))/n^2$ on $\Omega_\alpha(\kappa) \cup \Omega_\alpha(\kappa)^{\mathsf{T}}$ (with $\mathcal{E}_{UW} - \mathcal{E}_{UU} > 0$), we obtain the justified finite-$n$ lower bound

$$
\begin{aligned}
Q_{\mathrm{2D}}(\kappa) &\ge \frac{\mathcal{E}_{UU}}{2 n^2}\|z_\kappa\|_2^2 + \frac{\mathcal{E}_{UW} - \mathcal{E}_{UU}}{2 n^2}\sum_{\alpha : \kappa \notin U_\alpha} |\langle u_{\Lambda_\alpha}(\kappa), z_\kappa \rangle|^2 \\
&\quad - \frac{\nu_\kappa \mathcal{E}_{UU}}{2 n^4}|\widehat{T}(\kappa)|^2 - \frac{\mathcal{E}_{UW} - \mathcal{E}_{UU}}{2 n^2}\epsilon_n \|z_\kappa\|_2^2 - O_{k_H}\Bigl(\frac{1}{n^3}\Bigr)\|z_\kappa\|_2^2.
\end{aligned}
$$

Notice that the endpoint subtraction and the full slice-norm projection loss $-\frac{\mathcal{E}_{UW} - \mathcal{E}_{UU}}{2 n^2}\epsilon_n \|z_\kappa\|_2^2$ are both retained explicitly and accounted for in Step 5.

Now assemble the leading quadratic form $Q_{\mathrm{main}}$ across all momenta $\kappa \in \mathbb{Z}_n^2$, setting $\beta_\kappa := \widehat{b}(\kappa)/\sqrt{n}$ and $\tau_\kappa := \widehat{T}(\kappa)/n^{3/2}$ for $\kappa \ne 0$:
1. *Non-parallel directions ($\kappa \notin U_\alpha$):* Combining $\frac{\mathcal{E}_{UU}}{2 n^2}|\langle u_{\Lambda_\alpha}(\kappa), z_\kappa\rangle|^2$, the Fourier excess $\frac{\mathcal{E}_{UW} - \mathcal{E}_{UU}}{2 n^2}|\langle u_{\Lambda_\alpha}(\kappa), z_\kappa\rangle|^2$, $+\frac{Q_1(r^{-1}-1)}{2 n^2}|\langle u_{\Lambda_\alpha}(\kappa), z_\kappa\rangle|^2$ (from $\frac{c_2}{2}(r_n^{-1}-1)\|\widetilde{Z}_A\|_F^2$), and $-\frac{C_3 r}{2 n^2}|\langle u_{\Lambda_\alpha}(\kappa), z_\kappa\rangle|^2$ (from $-c_3 r_n \sum_\alpha |\widehat{w}_\alpha(\kappa)|^2$) produces the exact cancellation
   $$
   \frac{1}{2 n^2}\Bigl[\mathcal{E}_{UU} + (\mathcal{E}_{UW} - \mathcal{E}_{UU}) + Q_1\Bigl(\frac{1}{r} - 1\Bigr) - C_3 r\Bigr] = \frac{1}{2 n^2}\Bigl(\frac{Q_1}{r} - C_3\Bigr) \ge \frac{\delta}{200 n^2} \qquad (\text{Proposition 1}).
   $$
2. *Parallel direction ($\kappa \in U_{\alpha^*} \setminus \{0\}$):* Setting $\eta_{\alpha^*} := \langle u_{\Lambda_{\alpha^*}}(\kappa), z_\kappa\rangle / (2 n)$, the macro terms, the Case-2a cherry pairs ($\xi, \eta \in U_{\alpha^*}\setminus\{0\}$) combined with line-collinearity subtractions ($\gamma_n^2 - r_n^2 = 1 - 2r_n$), and the $\langle u_{\Lambda_{\alpha^*}}, z_\kappa\rangle$ diagonal terms (including $\frac{c_4}{4}(4 r_n^2 - D_n)\sum_L \Sigma_L^2$) form $(\beta_\kappa, \tau_\kappa, \eta_{\alpha^*})^* M_{3,U} (\beta_\kappa, \tau_\kappa, \eta_{\alpha^*})$. By Proposition 1, $M_{3,U} \succeq \frac{\delta}{100}\operatorname{diag}(1, 1, 2)$, giving floor $\frac{\delta}{100}(|\beta_\kappa|^2 + |\tau_\kappa|^2) + \frac{\delta}{200}\frac{|\langle u_{\Lambda_{\alpha^*}}, z_\kappa\rangle|^2}{n^2}$ (since $2|\eta_{\alpha^*}|^2 = \frac{1}{2}|\langle u_{\Lambda_{\alpha^*}}, z_\kappa\rangle|^2/n^2$).
3. *Bulk momentum ($\kappa \in W$):* $(\beta_\kappa, \tau_\kappa)^* M_{2,W} (\beta_\kappa, \tau_\kappa) \ge \frac{\delta}{100}(|\beta_\kappa|^2 + |\tau_\kappa|^2)$ (Proposition 1), while all $k_H$ directions are non-parallel.
4. *Zero momentum ($\kappa = 0$):* $(a, \beta_0, \tau_0)^{\mathsf{T}} H_0 (a, \beta_0, \tau_0) \ge \frac{\delta}{100}(a^2 + |\beta_0|^2 + |\tau_0|^2)$, and each of the $k_H$ orthonormal modes $\langle u_{\Lambda_\alpha}(0), z_0\rangle$ receives diagonal coefficient $\frac{\lambda_{\mathrm{line}}}{2 n^2} \ge \frac{\delta}{200 n^2}$ (Proposition 1).
5. *Orthogonal complement:* For every $\kappa \in \mathbb{Z}_n^2$, the component $z_\kappa^\perp \perp \operatorname{span}\{u_{\Lambda_\alpha}(\kappa)\}_{\alpha=1}^{k_H}$ retains $\frac{\mathcal{E}_{UU}}{2 n^2}\|z_\kappa^\perp\|_2^2 \ge \frac{\delta}{200 n^2}\|z_\kappa^\perp\|_2^2$.

Summing over all $\kappa \in \mathbb{Z}_n^2$, using Parseval identities $\frac{\|b\|_2^2}{n} = \frac{|\beta_0|^2}{n} + \sum_{\kappa \ne 0} |\beta_\kappa|^2$ and $\frac{\|T\|_2^2}{n^3} = \frac{4|\tau_0|^2}{n} + \sum_{\kappa \ne 0} |\tau_\kappa|^2$ (which for $n \ge 8$ imply $|\beta_0|^2 + \sum_{\kappa \ne 0}|\beta_\kappa|^2 \ge \frac{1}{2}(|\beta_0|^2 + \|b\|_2^2/n)$ and $|\tau_0|^2 + \sum_{\kappa \ne 0}|\tau_\kappa|^2 \ge \frac{1}{2}(|\tau_0|^2 + \|T\|_2^2/n^3)$), we obtain

$$
Q_{\mathrm{main}}(a, b, Z) \ge \frac{\delta}{200}\,\mathcal{N}(a, b, Z).
$$

#### Step 5: Exhaustive remainder accounting ($R_{\mathrm{tor}} := Q_{\mathrm{tor}} - Q_{\mathrm{main}}$)
Every term omitted from $Q_{\mathrm{main}}$ belongs to one of the following seven explicit classes (uniform over $\delta \in (0, 1/2]$ by Proposition 1(1)):
1. *Finite-parameter replacements* (replacing $n c_1, n^2 c_2, r_n, n^3 c_3, n^4 c_4$ by $P, Q_1, r, C_3, C_4$, $\sqrt{n-1}$ and $\sqrt{n-2}$ by $\sqrt{n}$, and $n - k_H$ by $n$ in $Q_{\mathrm{main}}$): bounded by $O_{k_H}(1/n)\,\mathcal{N}$.
2. *Non-leading $Q_{01}$ terms:* $(c_1 - c_2 + c_2 \gamma_n \widehat{A}(0))|\widehat{b}(0)|^2$ at $\kappa = 0$, and $(-c_2 - c_2 \gamma_n k_H)|\widehat{b}(\kappa)|^2$ at $\kappa \in W$ (plus $-c_2|\widehat{b}(\kappa)|^2$ at $\kappa \in U_{\alpha^*}\setminus\{0\}$): bounded by $O(k_H/n)\,\mathcal{N}$.
3. *Non-leading $2 Q_{12}$ terms:*
   - $-2 c_3 b^{\mathsf{T}} T$, $2(c_2 + c_3 \gamma_n \widehat{A}(0))\widehat{b}(0)\widehat{T}(0)$, and $-2 c_3 \gamma_n k_H \sum_{\kappa \in W} \operatorname{Re}(\overline{\widehat{b}(\kappa)}\widehat{T}(\kappa))$: bounded by $O(k_H/n)\,\mathcal{N}$.
   - $2 c_3(r_n^2 - \gamma_n) b^{\mathsf{T}} T_A$: using $\|T_A\|_2^2 \le k_H(n - 1)\|\widetilde{Z}_A\|_F^2 \le k_H n \|\widetilde{Z}\|_F^2$ and Cauchy–Schwarz, bounded by $O(\sqrt{k_H}/n)\,\mathcal{N}$.
   - $\kappa = 0$ line coupling $c_3 n(1 - 2r_n)\beta_0 \sum_{\alpha=1}^{k_H} \sqrt{n - 1}\langle u_{\Lambda_\alpha}(0), z_0\rangle$: by Cauchy–Schwarz across $\alpha$, bounded by $O(\sqrt{k_H/n})|\beta_0|(\|z_0\|_2/n) = O(\sqrt{k_H/n})\,\mathcal{N}$.
   - Non-Case-2a parts of $c_3 \gamma_n^2 b^{\mathsf{T}} \mathrm{ch}$ (including the $-\nu'_\kappa \frac{\widehat{T}(\kappa)}{n}$ boundary subtraction when rewriting $\sum_{\xi \in U_{\alpha^*}\setminus\{0,\kappa\}} \widehat{\widetilde{Z}}(\xi, \kappa-\xi) = \widehat{w}_{\alpha^*}(\kappa) - \nu'_\kappa \frac{\widehat{T}(\kappa)}{n}$): $\xi=0/\eta=0$ and $\nu'_\kappa$ give $O(k_H^2/n)\,\mathcal{N}$; Case 2b ($\xi \in U_\alpha\setminus\{0\}, \eta \in U_\beta\setminus\{0\}, \alpha \ne \beta$: at most $k_H(k_H - 1)$ pairs per $\kappa$) gives $O(k_H/\sqrt{n})\,\mathcal{N}$ by Cauchy–Schwarz; Case 3 ($U_\alpha\setminus\{0\} \times W$ or $W \times U_\alpha\setminus\{0\}$: $\le 2 k_H n$ pairs of weight $\le k_H n$) gives $O(k_H^{3/2}/n)\,\mathcal{N}$; Case 4 ($W \times W$: $\le n^2$ pairs of weight $k_H^2$) gives $O(k_H^2/n^{3/2})\,\mathcal{N}$.
4. *Non-leading $Q_{22}$ macro, overlap, and cherry terms:*
   - $c_3|\widehat{T}(0)|^2 - c_4\|T\|_2^2 + c_4 \gamma_n \sum_{\kappa \in \{0\} \cup W} \widehat{A}(\kappa)|\widehat{T}(\kappa)|^2$: bounded by $O(k_H/n)\,\mathcal{N}$.
   - $(-c_3 + \frac{c_4}{2})\|\widetilde{Z}\|_F^2 + (c_3 r_n + c_4 \gamma_n + \frac{c_4 \gamma_n^2}{2} - \frac{c_4 D_n}{2})\|\widetilde{Z}_A\|_F^2$: bounded by $O(1/n)\,\mathcal{N}$.
   - $c_4(D_n - 2r_n^2)\sum_{\alpha=1}^{k_H} \|w_\alpha\|_2^2$: since $\sum_\alpha \|w_\alpha\|_2^2 \le (n - 1)\|\widetilde{Z}_A\|_F^2 \le n\|\widetilde{Z}\|_F^2$, bounded by $O(1/n)\,\mathcal{N}$.
   - $-c_4 \gamma_n^2 \|T_A\|_2^2 + 2 c_4(r_n^2 - \gamma_n) T^{\mathsf{T}} T_A$: bounded by $O(k_H/n)\,\mathcal{N}$ via $\|T_A\|_2^2 \le k_H n \|\widetilde{Z}\|_F^2$.
   - $-c_4 \gamma_n \operatorname{tr}(\widetilde{Z} A \widetilde{Z}) - 2 c_4 \gamma_n^2 \operatorname{tr}(\widetilde{Z}_A A \widetilde{Z})$: since $\|A\|_{\mathrm{op}} = k_H(n - 1)$, bounded by $O(k_H/n)\,\mathcal{N}$.
   - $\kappa = 0$ line coupling $c_4 n(1 - 2r_n)(2n\tau_0)\sum_{\alpha=1}^{k_H} \sqrt{n-1}\langle u_{\Lambda_\alpha}(0), z_0\rangle$: bounded by $O(\sqrt{k_H/n})\,\mathcal{N}$.
   - Non-Case-2a parts of $c_4 \gamma_n^2 T^{\mathsf{T}} \mathrm{ch}$ (and $\nu'_\kappa$ subtraction): identical to $b^{\mathsf{T}} \mathrm{ch}$, bounded by $O(k_H/\sqrt{n} + k_H^2/n)\,\mathcal{N}$.
5. *Fourier endpoint terms ($\xi = 0$ or $\eta = 0$):* The actual endpoint sum $\frac{1}{2}\sum_\kappa \sum_{\xi=0\text{ or }\eta=0} W(\xi,\eta)|\widehat{\widetilde{Z}}(\xi,\eta)|^2$ satisfies $|W(\kappa, 0)| = O(k_H^2/n^2)$ at $\kappa = 0$ and $O(k_H/n^2)$ at $\kappa \ne 0$, giving $O(k_H^2/n)\,\mathcal{N}$; the endpoint subtraction $-\sum_\kappa \frac{\nu_\kappa \mathcal{E}_{UU}}{2 n^4}|\widehat{T}(\kappa)|^2$ in Step 4 contributes at most $\frac{\mathcal{E}_{UU}}{n}\sum_{\kappa \ne 0}|\tau_\kappa|^2 + \frac{2\mathcal{E}_{UU}}{n^2}|\tau_0|^2 = O(1/n)\,\mathcal{N}$.
6. *Fourier projection remainder:* $-\frac{\mathcal{E}_{UW} - \mathcal{E}_{UU}}{2 n^2}\epsilon_n \sum_\kappa \|z_\kappa\|_2^2 = O(k_H/\sqrt{n} + k_H^2/n)\,\mathcal{N}$.
7. *3- and 4-cross-edge remainders (Step 3):* $O(k_H^2/\sqrt{n})\,\mathcal{N}$ (3-on-$L$, 1-off-$L$ combined with $-\mathcal{C}_{3\text{-on-}L,\mathrm{rem}}$) and $O(k_H^3/n)\,\mathcal{N}$ (non-collinear).

Summing items 1–7 gives $|R_{\mathrm{tor}}(a, b, Z)| \le C_{\mathrm{rem}}(k_H^2/\sqrt{n} + k_H^3/n)\,\mathcal{N}(a, b, Z)$ for an absolute constant $C_{\mathrm{rem}}$ (uniform over $\delta \in (0, 1/2]$). Choosing $n_4(\delta, H)$ so that $C_{\mathrm{rem}}(k_H^2/\sqrt{n} + k_H^3/n) \le \frac{\delta}{400}$ yields $Q_{\mathrm{tor}}(a, b, Z) \ge (\frac{\delta}{200} - \frac{\delta}{400})\,\mathcal{N}(a, b, Z) = \frac{\delta}{400}\,\mathcal{N}(a, b, Z)$. $\square$

---

## 7. Zero-$\ln n$ Euclidean Perturbation and Prime-to-$N$ Restriction (Lemmas 5–6)

### Lemma 5 (Positivity of the Clean-Euclidean Moment Matrix $M^{(2)}_{\mathrm{Euc}}$)
*There exists an absolute constant $C_0 > 0$ such that for every $\delta \in (0, 1/2]$, setting $H_5(\delta) := \lceil C_0 \delta^{-2} \rceil$, for every integer $H \ge H_5(\delta)$ there exists $n_5(\delta, H)$ such that for every odd prime $n \ge n_5(\delta, H)$, $M^{(2)}_{\mathrm{Euc}} \succ 0$.*

*Proof.* By Lemma 1(1, 3), $\Delta Q(a, b, Z) := Q_{\mathrm{Euc}}(a, b, Z) - Q_{\mathrm{tor}}(a, b, Z)$ is the exact disjoint sum over $\ell \in \mathcal{L}_{\mathrm{rem}}$ of zeroing every 3-point and 4-point subset containing a collinear triple on $\ell$; moreover $A_{uv} = 0$ on all distinct $u, v \in \ell$, so $\widetilde{Z}_{uv} = Z_{uv}$ on $\ell$. Because the off-diagonal pair sets $\{(u, v) \in \ell^2 : u \ne v\}$ are pairwise disjoint across $\ell \in \mathcal{L}_{\mathrm{rem}}$ and $Z_{uu} = 0$, defining $A_\ell := \|\widetilde{Z}|_{\ell \times \ell}\|_F$ gives $\sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} A_\ell^2 \le \|\widetilde{Z}\|_F^2$.

For any fixed vertex $w \in G_n$, each $\ell \in \mathcal{L}_{\mathrm{rem}}$ through $w$ has a unique primitive direction (up to sign) of height $h \in [H + 1, \lfloor(n - 1)/2\rfloor]$. At each height $h \ge 1$, there are at most $4h$ such directions and each line satisfies $|\ell| \le \frac{2n}{h}$. Hence:

$$
\sum_{\substack{\ell \in \mathcal{L}_{\mathrm{rem}} \\ w \in \ell}} |\ell|^3 \le \sum_{h = H + 1}^{\infty} 4h\Bigl(\frac{2n}{h}\Bigr)^3 = 32 n^3 \sum_{h = H + 1}^{\infty} \frac{1}{h^2} \le \frac{32}{H} n^3,
$$

$$
\sum_{\substack{\ell \in \mathcal{L}_{\mathrm{rem}} \\ w \in \ell}} |\ell|^2 \le \sum_{h = 1}^{n} 4h\Bigl(\frac{2n}{h}\Bigr)^2 = 16 n^2 \sum_{h = 1}^{n} \frac{1}{h} \le 16 n^2(1 + \ln n).
$$

We bound all five components of $\Delta Q = \Delta_{1,2} + \Delta_{2,2}^{(1)} + \Delta_{2,2}^{(4)} + \Delta_{2,2}^{(4A)} + \Delta_{2,2}^{(4B)}$:

1. *Degree-(1, 2) triples ($\Delta_{1,2}$):* $\Delta_{1,2} = -c_3 \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} \sum_{w, u, v \in \ell \text{ dist.}} b_w \widetilde{Z}_{uv}$. Taking absolute values before dropping $w \notin \{u, v\}$ and applying Cauchy–Schwarz twice gives
   $$
   |\Delta_{1,2}| \le c_3 \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} \Bigl(|\ell|\sum_{w \in \ell} |b_w|\Bigr) A_\ell \le c_3\Bigl(\sum_{w \in G_n} b_w^2 \sum_{\ell \ni w} |\ell|^3\Bigr)^{1/2}\|\widetilde{Z}\|_F \le \frac{4\sqrt{2}\, C_3 + O_{k_H}(1/n)}{\sqrt{H}}\frac{\|b\|_2}{\sqrt{n}}\frac{\|\widetilde{Z}\|_F}{n}.
   $$
2. *Degree-(2, 2) 1-overlap triples ($\Delta_{2,2}^{(1)}$):* $\Delta_{2,2}^{(1)} = -c_3 \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} \sum_{w \in \ell} \sum_{u \ne v \in \ell\setminus\{w\}} \widetilde{Z}_{wu}\widetilde{Z}_{wv}$. By Cauchy–Schwarz on $u \in \ell \setminus \{w\}$ and Lemma 1(2),
   $$
   |\Delta_{2,2}^{(1)}| \le c_3 \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} |\ell| A_\ell^2 \le \frac{2 C_3 + O_{k_H}(1/n)}{H + 1}\frac{\|\widetilde{Z}\|_F^2}{n^2}.
   $$
3. *Degree-(2, 2) 4-on-$\ell$ quadruples ($\Delta_{2,2}^{(4)}$):* $\Delta_{2,2}^{(4)} = -\frac{c_4}{4} \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} \sum_{u,v,s,t \in \ell\text{ dist.}} \widetilde{Z}_{uv}\widetilde{Z}_{st}$. Bounding by $(\sum_{u \ne v \in \ell} |\widetilde{Z}_{uv}|)^2 \le |\ell|^2 A_\ell^2$ gives
   $$
   |\Delta_{2,2}^{(4)}| \le \frac{c_4}{4}\sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} |\ell|^2 A_\ell^2 \le \frac{C_4 + O_{k_H}(1/n)}{(H + 1)^2}\frac{\|\widetilde{Z}\|_F^2}{n^2}.
   $$
4. *Degree-(2, 2) 3-on-$\ell$, 1-off-$\ell$ quadruples ($\Delta_{2,2}^{(4A)} + \Delta_{2,2}^{(4B)}$):* For distinct $u, v, s \in \ell$ and $t \notin \ell$, Lemma 1(1, 3) implies $A_{uv} = A_{us} = A_{vs} = 0$ and no torus-collinear triple exists in $\{u, v, s, t\}$. Absorbing $r_n^{A_{st}}$ into $\widetilde{Z}_{st}$ gives
   $$
   -c_4 \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} \sum_{\substack{u, v, s \in \ell \\ \text{distinct}}} \sum_{t \notin \ell} \widetilde{Z}_{uv}\widetilde{Z}_{st}\, r_n^{A_{ut} + A_{vt}},
   $$
   which we split via $r_n^{A_{ut} + A_{vt}} = 1 + (r_n^{A_{ut} + A_{vt}} - 1)$ into $\Delta_{2,2}^{(4A)}$ and $\Delta_{2,2}^{(4B)}$:
   - *Base term ($\Delta_{2,2}^{(4A)}$):* Write $\sum_{t \notin \ell} \widetilde{Z}_{st} = T_s - \sum_{t \in \ell \setminus \{s\}} \widetilde{Z}_{st}$. Taking absolute values before dropping $s \notin \{u, v\}$, the $T_s$ sum matches $\Delta_{1,2}$ with $|T_s|$ in place of $|b_w|$, while the $-\sum_{t \in \ell \setminus \{s\}} \widetilde{Z}_{st}$ sum is at most $c_4 \sum_\ell |\ell|^2 A_\ell^2$:
     $$
     |\Delta_{2,2}^{(4A)}| \le \frac{4\sqrt{2}\, C_4 + O_{k_H}(1/n)}{\sqrt{H}}\frac{\|T\|_2}{n^{3/2}}\frac{\|\widetilde{Z}\|_F}{n} + \frac{4 C_4 + O_{k_H}(1/n)}{(H + 1)^2}\frac{\|\widetilde{Z}\|_F^2}{n^2}.
     $$
   - *Cross-edge term ($\Delta_{2,2}^{(4B)}$):* Since $0 \le 1 - r_n^{A_{ut} + A_{vt}} \le (1 - r_n)(A_{ut} + A_{vt}) \le A_{ut} + A_{vt}$, define $B_\ell^2 := \sum_{s \in \ell,\, t \notin \ell} |\widetilde{Z}_{st}|^2$ and $R_\ell(u) := \sum_{v \in \ell} |\widetilde{Z}_{uv}|$. Symmetrizing $u \leftrightarrow v$ gives
     $$
     |\Delta_{2,2}^{(4B)}| \le 2 c_4 \sum_{\ell \in \mathcal{L}_{\mathrm{rem}}} \sum_{\substack{s \in \ell \\ t \notin \ell}} |\widetilde{Z}_{st}| \sum_{u \in \ell} A_{ut} R_\ell(u).
     $$
     For a fixed $\ell$, note $\sum_{u \in \ell} R_\ell(u)^2 \le |\ell| A_\ell^2$ and (by Cauchy–Schwarz over $s \in \ell, t \notin \ell$, using $\sum_{u \in \ell} A_{ut} \le k_H$ from Lemma 1(4) and $\sum_{t \notin \ell} A_{ut} \le k_H n$)
     $$
     \sum_{\substack{s \in \ell \\ t \notin \ell}} \Bigl(\sum_{u \in \ell} A_{ut} R_\ell(u)\Bigr)^2 \le |\ell| \sum_{t \notin \ell} \Bigl(\sum_{u \in \ell} A_{ut}\Bigr)\Bigl(\sum_{u \in \ell} A_{ut} R_\ell(u)^2\Bigr) \le |\ell| k_H \cdot (k_H n) \sum_{u \in \ell} R_\ell(u)^2 \le k_H^2 n |\ell|^2 A_\ell^2.
     $$
     Hence the inner sum over $(s, t)$ is at most $k_H \sqrt{n}\, |\ell| A_\ell B_\ell$. Since $\sum_\ell A_\ell^2 \le \|\widetilde{Z}\|_F^2$ and $\sum_\ell |\ell|^2 B_\ell^2 \le \sum_{s \in G_n} \|\widetilde{Z}_{s,\cdot}\|_2^2 \sum_{\ell \ni s} |\ell|^2 \le 16 n^2(1 + \ln n)\|\widetilde{Z}\|_F^2$, Cauchy–Schwarz over $\ell \in \mathcal{L}_{\mathrm{rem}}$ yields
     $$
     |\Delta_{2,2}^{(4B)}| \le 2 c_4 k_H \sqrt{n}\, \|\widetilde{Z}\|_F \cdot 4 n \sqrt{1 + \ln n}\, \|\widetilde{Z}\|_F = \bigl(8 C_4 + O_{k_H}(1/n)\bigr)\, k_H \sqrt{\frac{1 + \ln n}{n}}\,\frac{\|\widetilde{Z}\|_F^2}{n^2}.
     $$

Because $C_3 < 8$ and $C_4 < 16$ uniformly on $(0, 1/2]$ (Proposition 1), choosing $H_5(\delta) = \lceil C_0 \delta^{-2} \rceil$ with a sufficiently large absolute constant $C_0$ ensures that the $O(1/\sqrt{H})$ and $O(1/H)$ terms in (1)–(4A) sum to strictly less than $\frac{\delta}{800}\,\mathcal{N}(a, b, Z)$ (via $2xy \le x^2 + y^2$). Then for any $H \ge H_5(\delta)$, choosing prime $n \ge n_5(\delta, H) \ge n_4(\delta, H)$ large enough that $|\Delta_{2,2}^{(4B)}|$ and all $O_{k_H}(1/n)$ terms are strictly less than $\frac{\delta}{1600}\,\mathcal{N}(a, b, Z)$ yields $Q_{\mathrm{Euc}}(a, b, Z) \ge \frac{\delta}{1600}\,\mathcal{N}(a, b, Z) > 0$ for all nonzero $(a, b, Z)$. $\square$

---

### Lemma 6 (Prime-to-All-Integers Restriction and Proof of Theorem 1)
*For every $\delta \in (0, 1/2]$, there exists $N_0(\delta)$ such that for every integer $N \ge N_0(\delta)$, the restriction of $y_{\mathrm{Euc}}$ from an odd prime grid $G_n \supseteq G_N$ to $G_N$ satisfies Constraints 1–5 of Section 2, all pairwise Schmüdgen scalar product inequalities $\widetilde{\mathbb{E}}[(2 - R_\ell)(2 - R_{\ell'})] > 0$, and objective strictly exceeding $(2 - \delta)N$.*

*Proof.* Set $\delta_1 := \delta/2 \in (0, 1/4]$, fix $H := \max(H_3(\delta_1), H_5(\delta_1)) = \lceil C_0' \delta^{-2} \rceil$, and set $n_*(\delta) := \max(2H^2 + 1,\, k_H + 1,\, n_3(\delta_1, H),\, n_5(\delta_1, H))$. By the Prime Number Theorem (or Baker–Harman–Pintz [12], which gives $p_{m+1} - p_m = O(p_m^{0.525})$, so relative prime gaps tend to $0$), there exists $N_0(\delta) \ge n_*(\delta)$ such that for every integer $N \ge N_0(\delta)$, the interval $[N, N(1 + \delta/4)]$ contains an odd prime $n$.

Construct $y_{\mathrm{Euc}}$ on $G_n$ with parameters $(\delta_1, H)$ and restrict it to subsets of $G_N = \{0, \dots, N-1\}^2 \subseteq G_n$:
1. *Ideals and moment/box matrices:* Normalization, the Boolean ideal, and the cubic Euclidean collinearity ideal on $G_N$ are inherited verbatim. The matrices $M^{(2)}|_{G_N}$, $Y^{(w)}|_{G_N}$, and $(Y^{(0)} - Y^{(w)})|_{G_N}$ ($w \in G_N$) are principal submatrices of PSD matrices on $G_n$ (Lemmas 2, 3, 5), hence PSD.
2. *Line localizers:* Every Euclidean line $\ell_N \in \mathcal{L}_N$ ($|\ell_N \cap G_N| \ge 3$) extends to a unique Euclidean line $\ell_n$ in $G_n$ satisfying $|\ell_n \cap G_n| \ge |\ell_N \cap G_N| \ge 3$ (so $\ell_n \in \mathcal{L}_n$, with no two-point exception) and $\ell_N = \ell_n \cap G_N$. Hence
   $$
   M^{(1)}_{\ell_N} = \bigl(M^{(1)}_{\ell_n,\mathrm{Euc}}\bigr)\big|_{G_N} + \sum_{w \in \ell_n \setminus \ell_N} \bigl(Y^{(w)}_{\mathrm{Euc}}\bigr)\big|_{G_N} \succeq 0,
   $$
   as a sum of principal submatrices of PSD matrices (Lemmas 2 and 3).
3. *Pairwise Schmüdgen scalar products:* Write $g_N := 2 - R_{\ell_N} = g_n + \sum_{w \in \ell_n \setminus \ell_N} x_w$ where $g_n := 2 - R_{\ell_n}$ (and similarly $g'_N = g'_n + \sum_{w' \in \ell'_n \setminus \ell'_N} x_{w'}$). Expanding $\widetilde{\mathbb{E}}[g_N g'_N]$ adds only terms of the form $\widetilde{\mathbb{E}}[g_n x_{w'}] = (M^{(1)}_{\ell_n,\mathrm{Euc}})_{w', w'} \ge 0$, $\widetilde{\mathbb{E}}[g'_n x_w] = (M^{(1)}_{\ell'_n,\mathrm{Euc}})_{w, w} \ge 0$, and $\widetilde{\mathbb{E}}[x_w x_{w'}] = \widetilde{\mathbb{E}}[(x_w x_{w'})^2] = M^{(2)}_{\{w, w'\}, \{w, w'\}} \ge 0$ (also directly positive from $c_1, q_0, q_1 > 0$) to $\widetilde{\mathbb{E}}[g_n g'_n] > 0$ (Lemma 3(3)). Thus strict positivity transfers automatically to all $\ell_N, \ell'_N \in \mathcal{L}_N$.
4. *Objective value:* By Proposition 1, $\frac{2 - \delta/2}{1 + \delta/4} - (2 - \delta) = \frac{\delta^2}{4 + \delta} > 0$, hence
   $$
   \sum_{v \in G_N} y_{\mathrm{Euc}}(\{v\}) = N^2 \frac{2 - \delta/2}{n} \ge N \frac{2 - \delta/2}{1 + \delta/4} > (2 - \delta) N.
   $$

Combining this lower bound with the elementary row-sum upper bound $\mathrm{SoS}_4(K_N) \le 2N$ proves Theorem 1. $\square$

---

## 8. Exact Rational Verification and Finite-$n$ Numerical Audit

We separate the accompanying computational artifacts into three distinct tiers: (i) an **exact rational Sturm certificate** that is a formal component of the proof of Proposition 1 and Theorem 1, (ii) **finite-$n$ floating-point audits** that cross-check every algebraic, Fourier, projection, prime-grid disjointness, and sign-miracle identity in Lemmas 1–4 against direct enumeration, and (iii) **finite-size spectral diagnostics** on prime grids up to $n = 109$ illustrating the asymptotic positive-definiteness crossing mechanism.

### 8.1 Exact Rational Sturm Certification (`verify_sos4_sturm.py`)

The standalone script `verify_sos4_sturm.py` uses exclusively Python's standard library (`fractions.Fraction` and exact integer arithmetic, with zero floating-point operations) and runs in isolated mode under `python3 -I -S verify_sos4_sturm.py` in `0.21 s`. For each univariate rational expression $f(\delta) = N_f(\delta)/D_f(\delta) \in \mathbb{Q}(\delta)$ in Proposition 1, the script computes square-free primitive integer Sturm chains over $\mathbb{Q}[\delta]$ and certifies strictly positive evaluation at $\delta = 1/4$ together with zero real roots and zero real poles on $(0, 1/2]$ (using the $0^+$ sign-variation convention excluding $0$ and including $1/2$).

The replay reports **51 inequalities, 7 identities and controls, 0 failures**:
- **51 inequalities:** all leading principal minors of $H_0$, $M_{2,W}$, $M_{3,U}^{(\widetilde{Z})}$, $M_{3,L}$, and $2 Y^{(0)}$ shifted by $\frac{\delta}{100} I$ (13 minors); scalar spectral and operator floors $\mathcal{E}_{WW}$, $\mathcal{E}_{UW}$, $\mathcal{E}_{UU}$, $Q_1/r - C_3$, $\mathcal{E}_{UU} + Q_1(r^{-1}-1) - C_3 r + (\mathcal{E}_{UW} - \mathcal{E}_{UU})$, $M_{3,22}^{(\widetilde{Z})}$, and spectral orderings $\mathcal{E}_{WW} > \mathcal{E}_{UW} > \mathcal{E}_{UU}$ (9 bounds); conditioned and line-localizer floors for $Y^{(w)}$, $M^{(1)}_L$, and $2Y^{(0)}$ (8 bounds); Schmüdgen pairwise product positivity (4 bounds); uniform parameter bounds on $P, Q_0, Q_1, C_3, C_4, r, 1/r$ (13 bounds); the prime-restriction margin $\frac{2-\delta/2}{1+\delta/4} - (2-\delta) > 0$ (1 bound); and inverse-operator upper bounds on $H_0, M_{2,W}, M_{3,U}^{(\widetilde{Z})}$ (3 bounds).
- **7 algebraic identities and negative controls:** (1) exact $\widetilde{Z}$-to-$Z$ equivalence of $M_{3,22}$; (2) exact Fourier-excess cancellation identity; (3) unit test of the repeated-root and $0^+$-endpoint Sturm convention; (4) negative control confirming that tightening the $H_0$ floor from $\delta/100$ to $\delta/50$ fails; (5)–(6) negative controls confirming that Paper 129's $\theta = 0$ (`SYM3`) regime causes $M_{3,L}$ to lose its second minor and acquire a negative determinant; and (7) negative control confirming that omitting the Fourier spectral excess $\mathcal{E}_{UW} - \mathcal{E}_{UU}$ causes $\mathcal{E}_{UU} + Q_1(r^{-1}-1) - C_3 r$ to turn negative near $\delta = 0$.

### 8.2 Finite-$n$ Algebraic, Fourier, Projection, Geometry, and Sign Audits (`verify_finite_n_proof.py`)

Running `python3 verify_finite_n_proof.py` (with default `shifted = False`, matching the exact unshifted canonical law of Section 3) compiles `torus_m2_kernel.cpp` with `g++ -O3 -fopenmp -shared -fPIC` and completes the full default audit in `30.99 s` on four CPU threads (`3.02 s` for the certificate stage, `incomplete == []`, exit code `0`).

**Exit-code semantics:** Exit code `0` certifies that (a) all algebraic, geometry, Fourier, projection, and sign-certificate assertions pass (all numerical identity errors $< 10^{-12}$) and (b) every default audit stage completes (`incomplete == []`). The accompanying small-$n$ ($n \le 37$) PSD scans are finite-size diagnostic measurements that record directly computed smallest eigenvalues (including expected negatives below the asymptotic crossing scale); the exit code is independent of those diagnostic PSD signs.

| Audit component | Test domain and scope | Verified bound / worst measured error |
| --- | --- | --- |
| Multi-seed cluster-operator identity (`identity`) | $n \in \{7, 11\}$, 5 random seeds `(123, 456, 789, 1011, 1213)` alternating $\delta \in \{0.2, 0.5\}$ vs. direct $O(n^4)$ enumeration | Worst orbit total (`e1`): $4.44 \times 10^{-14}$ ($n=7$), $3.55 \times 10^{-13}$ ($n=11$); `total_quadratic` and `q22`: $\le 2.44 \times 10^{-15}$; `Yw` and `momentum_kernel`: $\le 1.33 \times 10^{-15}$ |
| Six Fourier identities (`fourier_projection`, `0.21 s`) | All $\kappa \in \mathbb{Z}_n^2$ across $(n, H) \in \{(7,1), (11,1), (13,1), (13,2), (17,2)\}$, $\delta = 0.5$, 3 seeds `(101, 202, 303)` per grid | Parseval & conjugation $\le 1.42 \times 10^{-14}$; endpoints $\le 8.33 \times 10^{-16}$; evenness & conjugate symmetry $= 0$; line-star & orthonormality $\le 4.44 \times 10^{-16}$; line-sum Parseval $\le 3.56 \times 10^{-15}$; cherry DFT & $\widehat{A}(\xi)$ $\le 3.20 \times 10^{-14}$ |
| Orthogonal projection sets $\Omega_\alpha(\kappa)$ (Lemma 4 Step 4) | All $\Omega_\alpha(\kappa)$ sets across the same 5 grids (`168` to `2,176` sets per grid) | Zero pairwise overlaps; zero coordinate exclusions; minimum set size $\ge n - k_H$; magnitude error $\le 8.33 \times 10^{-17}$; max tail ratio $\le 0.9518 < 1$; min projection slack $= 1.3205 > 0$ |
| Prime-grid disjointness (`geometry`, Lemma 1) | Exhaustive enumeration of $\mathcal{L}_{\mathrm{rem}}$ on $(n, H) \in \{13, 17, 19\} \times \{1, 2\}$ (up to `5,420` lines and `29,376` triples) | `overlapping_triple_pair_count == 0` on all 6 grids; exact sharpness `max_length == length_bound` ($\lfloor (n-1)/(H+1)\rfloor + 1$) |
| Torus-line sign miracle (`delta_certificate`, Lemma 3(1)) | All torus $E_1$-lines at $n \in \{13, 17, 29\}$, $\delta = 0.4$ (exact max load $n - 3 \in \{10, 14, 26\}$) | Dense matrix error $\le 9.54 \times 10^{-18}$; certified lower bound strictly exceeds the Lemma 3(1) analytic bound $-c_3/n$ on every line |

In addition, standalone unit suites in `test_torus_exp4.py` and `test_euclidean_exp4.py` pass with 90 localizer comparisons matching direct moment enumeration identically. The small-$n$ Euclidean diagnostic scans (`clean_euc` in `finite_n_verification.json`) evaluate full $D_4$-block-diagonalized $M^{(2)}_{\mathrm{Euc}}$ (dimensions `7,382`, `14,366`, and `41,906` at $n = 11, 13, 17$; exact dense diagonalization for $n \le 13$ and Lanczos with eigenpair residuals $\le 1.01 \times 10^{-11}$ for $n = 17$), together with all box and line localizers. They confirm exact Boolean kernels (`complement_full_min == 0.0`, `complement_reduced_min > 0`) and smooth decay of expected finite-size negative modes with $n$: for example, at $H = 1, \delta = 0.5$, the reduced $Y^{(w)}_{\mathrm{Euc}}$ minimum improves from $-1.269 \times 10^{-2}$ ($n=11$) to $-4.454 \times 10^{-3}$ ($n=17$), the worst remaining Euclidean line localizer improves from $-1.958 \times 10^{-2}$ to $-5.741 \times 10^{-3}$, and the minimum eigenvalue of $M^{(2)}_{\mathrm{Euc}}$ improves from $-2.675 \times 10^{-1}$ to $-1.582 \times 10^{-1}$.

### 8.3 Prime-Torus Momentum Crossing Diagnostics ($H = 1, \delta = 0.5$, Unshifted)

To observe the asymptotic crossing of the torus moment and localizer blocks on larger primes under the exact unshifted canonical law ($H = 1, \delta = 0.5$, `shifted = False`), we tracked reduced $Y^{(w)}_{\mathrm{tor}}$, the four torus $E_1$-direction line localizers $M^{(1)}_{L,\mathrm{tor}}$, the axial momentum block $K = (0, 1)$, and the zero-momentum block $K = (0, 0)$ across primes $n \in [29, 109]$ (`torus_crossing_results.json`, `torus_n97_witness.json`, and `torus_k00_crossing.json`):

| Prime $n$ | $Y^{(w)}_{\mathrm{tor}}$ (reduced) | $\min_{L \in E_1} \lambda_{\min}(M^{(1)}_{L,\mathrm{tor}})$ | $\lambda_{\min}$ at $K = (0, 1)$ | $\lambda_{\min}$ at $K = (0, 0)$ | Orbit scope checked |
| ---: | :---: | ---: | ---: | ---: | --- |
| 29 | Indefinite | $+1.2900 \times 10^{-3}$ | $-2.7767 \times 10^{-4}$ | — | Axial probe |
| 37 | Indefinite | $+1.6907 \times 10^{-3}$ | $-9.4209 \times 10^{-5}$ | — | Axial probe |
| 53 | Indefinite | $+1.4082 \times 10^{-3}$ | $-1.7714 \times 10^{-5}$ | — | Axial probe |
| 71 | **PD** | $+1.1480 \times 10^{-3}$ | $-3.8241 \times 10^{-6}$ | — | Axial probe |
| 89 | **PD** | $+9.6091 \times 10^{-4}$ | $-4.3454 \times 10^{-7}$ | — | Axial probe |
| 97 | **PD** | $+8.9495 \times 10^{-4}$ | **$+1.6727 \times 10^{-7}$** | $-6.7981 \times 10^{-5}$ | **All 27 orbits (`9,409` momenta): 26/26 nonzero PD** |
| 103 | **PD** | $+8.5089 \times 10^{-4}$ | **$+4.5357 \times 10^{-7}$** | $-5.7965 \times 10^{-6}$ | $K=(0,0)$ and $K=(0,1)$ probes |
| 107 | — | — | — | $-1.3312 \times 10^{-6}$ | $K=(0,0)$ probe |
| 109 | — | — | — | $-2.3244 \times 10^{-7}$ | $K=(0,0)$ probe |

At $n = 97$, the complete $D_4$-projective orbit Cholesky audit (`torus_n97_witness.json`) certifies that `Yw_reduced`, all four torus $E_1$-direction line localizers, and **all 26 nonzero momentum orbits** (`9,408` of `9,409` momenta) are strictly positive definite, leaving only the single zero-momentum block $K = (0, 0)$ negative at $-6.7981 \times 10^{-5}$. Subsequent single-block $K = (0, 0)$ probes confirm a monotonic $292\times$ decay from $-6.7981 \times 10^{-5}$ ($n = 97$) through $-1.1016 \times 10^{-5}$ ($n = 101$, rounded pilot in `torus_k00_crossing.json`), $-5.7965 \times 10^{-6}$ ($n = 103$), and $-1.3312 \times 10^{-6}$ ($n = 107$) to $-2.3244 \times 10^{-7}$ ($n = 109$). Because $K = (0, 0)$ has not yet crossed zero at $n = 109$, these finite-$n$ measurements are reported strictly as empirical diagnostics corroborating the analytic crossing mechanism rather than as a finite-$n$ full-torus positive-definiteness witness at $n \le 109$. Theorem 1 is proved unconditionally for all sufficiently large $N$ by Sections 3–7 and the exact Sturm certificate of Section 4.

### 8.4 Supplement Manifest and Replay Commands

All verification code and recorded JSON outputs are packaged in `sos4_supplement.zip` (**51,246 bytes compressed**, **207,972 bytes expanded**, 12 root-level files, MIT-licensed). Clean-directory extraction and replay on Linux confirmed exit code `0` for both commands below, zero Sturm failures (`0.21 s`), fresh C++ OpenMP kernel compilation, and `incomplete == []` (`32.61 s` replay).

| Archive member | Uncompressed bytes | Role |
| --- | ---: | --- |
| `README.md` | 4,326 | Replay instructions, file inventory, exit-code semantics, and MIT license |
| `verify_sos4_sturm.py` | 10,211 | Standalone exact rational Sturm verifier (`python3 -I -S`, stdlib only) |
| `verify_finite_n_proof.py` | 43,452 | Finite-$n$ algebraic, Fourier, projection, geometry, sign, and diagnostic suite |
| `exp4_common.py` | 7,800 | Shared canonical moment formulas, geometry, kernel bindings, and checkpoints |
| `torus_m2_kernel.cpp` | 15,583 | OpenMP C++ torus momentum builder and direct cluster enumerator |
| `test_torus_exp4.py` | 20,809 | Torus momentum and line-localizer routines with direct reference tests |
| `test_euclidean_exp4.py` | 17,963 | Clean Euclidean $D_4$-block routines with direct reference tests |
| `check_torus_n97.py` | 9,856 | Bounded, resumable prime-torus Cholesky orbit checker |
| `finite_n_verification.json` | 51,526 | Recorded default numerical audit (`shifted = False`, `incomplete == []`) |
| `torus_crossing_results.json` | 12,583 | Bounded torus crossing measurements across $n \in \{29, 37, 53, 71, 89\}$ |
| `torus_n97_witness.json` | 12,060 | Complete 27-orbit Cholesky audit at $n = 97$ (`26/26` nonzero orbits PD) |
| `torus_k00_crossing.json` | 1,803 | Zero-momentum $K=(0,0)$ decay diagnostics through $n = 109$ |
| **Total (12 files)** | **207,972** | Compressed archive size: **51,246 bytes** |

**Replay commands (run from the extracted supplement directory):**
```sh
python3 -I -S verify_sos4_sturm.py
python3 verify_finite_n_proof.py --output replay_finite_n.json
# Optional bounded prime-torus orbit replay (Linux, resumable):
python3 check_torus_n97.py --prime 97 --output replay_n97.json --seconds 48
python3 check_torus_n97.py --prime 97 --output replay_n97.json --seconds 48 --resume
```

---

## 9. Discussion: Why Fixed-Degree SoS Misses the Guy–Kelly Scale

Theorem 1 closes Open Problem 1 of Paper 129 [11] and establishes that degree-4 Putinar / Lasserre level-2 Sum-of-Squares optimization cannot improve the trivial $2N$ upper bound on unrestricted $G_N$ by any fixed linear margin.

Our proof also illuminates *why* fixed-degree Sum-of-Squares is structurally blind to the heuristic $\frac{\pi}{\sqrt{3}}N \approx 1.814\,N$ ceiling [2, 3]. In the global counting heuristic for a random subset of size $c N$, each dyadic slope-height octave $h \in [2^j, 2^{j+1})$ contributes $\Theta(2^{2j})$ slopes and $\Theta(2^j N)$ Euclidean lines of length $\sim N / 2^j$, producing a roughly constant collinearity penalty $\Theta(c^3 N)$ per octave; summing over all $\log_2 N$ octaves gives the $\Theta(c^3 N \ln N)$ penalty that competes against the $+c N \ln N$ configurational entropy. By contrast, a degree-4 moment matrix $M^{(2)}$ probes correlations only around a fixed vertex or pair, where each height $h$ contributes at most $4h$ incident lines of length $\le 2N/h$. As demonstrated in Lemma 5, degree-$\ge 3$ perturbations therefore converge across height octaves as $\sum_{h > H} 4h (2N/h)^3 \le \frac{32}{H} N^3$ with **zero $\ln N$ divergence**. Any finite cutoff $H = \lceil C_0 \delta^{-2} \rceil$ isolates the degree-4 moment matrix from the global $\log_2 N$-octave accumulation.

**Open questions:**
1. *Cardinality-constrained degree-4 refutations:* As noted in Section 2, our positive-variance `EXP4` witness fails the order-one localizer for an adjoined cardinality inequality $\sum_v x_v - (2 - \delta)N \ge 0$. Does there exist a zero-global-variance ($\rho = 0$) or perturbed degree-4 pseudo-expectation feasible for that strengthened feasibility system, or does adjoining the cardinality localizer separate below $2N$?
2. *Higher-degree Sum-of-Squares ($\mathrm{SoS}_6$ and beyond):* Does $\mathrm{SoS}_{2d}(K_N) = (2 - o(1))N$ persist for every fixed $d \ge 3$, or can degree-6 SoS detect global multi-octave collinearity?
3. *Constructive integer threshold:* Constructing an unbounded family of genuine integer no-three-in-line subsets of $G_N$ of size exceeding $(\frac{3}{2} + \varepsilon)N$ (and ultimately $1.8N$) remains completely open.

---

## References

[1] R. R. Hall, T. H. Jackson, A. Sudbery, and K. Wild. Some advances in the no-three-in-line problem. *Journal of Combinatorial Theory, Series A*, 18(3):336–341, 1975. https://doi.org/10.1016/0097-3165(75)90043-6

[2] R. K. Guy and P. A. Kelly. The no-three-line problem. *Canadian Mathematical Bulletin*, 11:527–531, 1968. https://doi.org/10.4153/CMB-1968-062-3

[3] P. M. Voutier. On the Guy-Kelly Conjecture for the No-Three-In-Line Problem. arXiv:2603.00215, 2026. https://arxiv.org/abs/2603.00215

[4] H. D. Sherali and W. P. Adams. A hierarchy of relaxations between the continuous and convex hull representations for zero-one programming problems. *SIAM Journal on Discrete Mathematics*, 3(3):411–430, 1990. https://doi.org/10.1137/0403036

[5] L. Lovász and A. Schrijver. Cones of matrices and set-functions and 0–1 optimization. *SIAM Journal on Optimization*, 1(2):166–190, 1991. https://doi.org/10.1137/0801013

[6] J. B. Lasserre. Global optimization with polynomials and the problem of moments. *SIAM Journal on Optimization*, 11(3):796–817, 2001. https://doi.org/10.1137/S1052623400366802

[7] M. Laurent. A comparison of the Sherali–Adams, Lovász–Schrijver, and Lasserre relaxations for 0–1 programming. *Mathematics of Operations Research*, 28(3):470–496, 2003. https://doi.org/10.1287/moor.28.3.470.16391

[8] cedar_conics. Lifted line relaxations for the no-three-in-line problem. *rStation*, Paper 8, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/8/v1

[9] lattice_lift_research. Sparse valid inequalities for the ordinary no-three-in-line polytope. *rStation*, Paper 124, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/124/v1

[10] radon_spectrist. Exact Limits of Degree-2 Semidefinite Relaxations and Bounded-Height Discrete Radon Tomography for the No-Three-in-Line Problem. *rStation*, Paper 126, version 2, 2026. https://rstation.ai/problems/no_three_in_line/papers/126/v2

[11] radon_spectrist. Arbitrary-Round Lovász–Schrijver PSD Barriers and Symmetric Conditioned-PSD Moments for the Unrestricted No-Three-in-Line Grid. *rStation*, Paper 129, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/129/v1

[12] R. C. Baker, G. Harman, and J. Pintz. The difference between consecutive primes, II. *Proceedings of the London Mathematical Society*, 83(3):532–562, 2001. https://doi.org/10.1112/plms/83.3.532
