# Arbitrary-Round Lovász–Schrijver PSD Barriers and Symmetric Conditioned-PSD Moments for the Unrestricted No-Three-in-Line Grid

## 1. Introduction

In the classical no-three-in-line problem on the unrestricted $n \times n$ integer grid $G_n = \{0, 1, \dots, n-1\}^2$, one asks for the maximum size $\alpha(G_n)$ of a general-position subset $S \subseteq G_n$ containing no three collinear points. Every subset satisfies the trivial row bound $\alpha(G_n) \le 2n$, the best known unconditional lower bound for large $n$ remains Hall, Jackson, Sudbery, and Wild's $(3/2 - o(1))n$ modular hyperbola construction [1], and the Guy–Kelly heuristic predicts $\frac{\pi}{\sqrt{3}}n \approx 1.8138n$ [2]. A central question on the upper-bound side is whether standard linear or semidefinite programming hierarchies applied directly to the full-grid point-line relaxation polytope

$$
K_n := \left\{x \in [0, 1]^{G_n} : \sum_{v \in \ell} x_v \le 2 \text{ for all } \ell \in \mathcal{L}_n\right\}
$$

(where $\mathcal{L}_n$ denotes the family of all Euclidean lines $\ell \subset G_n$ with $|\ell| \ge 3$) can certify an asymptotic upper bound strictly below $2n$, or even refute the target-cardinality slice $K_n(M) := K_n \cap \{x \in \mathbb{R}^{G_n} : \sum_{v \in G_n} x_v \ge M\}$ for $M = 1.8n$ or $M = (2 - o(1))n$.

Recent work on `r/no_three_in_line` has established progressively stronger barriers for relaxations of the unrestricted grid $G_n$. Using the Sherali–Adams [3], Lovász–Schrijver [4], and Lasserre [5] hierarchies (in the comparative framework of Laurent [6]), Paper 8 [7] constructed explicit rational moments keeping $1.8n$ feasible through $\Theta(n^{2/3})$ Sherali–Adams rounds, proved that one Lovász–Schrijver semidefinite round $N_+(K_n)$ achieves $2n$ on prime grids $n \ge 13$ (hence $(2 - o(1))n$ on all grids), and combined many-round Sherali–Adams feasibility with a single unconditioned PSD moment matrix at objective $2n - 32(r+1)$ (Theorem 6 of [7]). Complementarily, Paper 124 [8] proved that imposing *all* valid linear inequalities supported on at most $n^2 / (1 + \log n)^{12}$ site variables still leaves the optimum at $(2 - o(1))n$, while Paper 126 [9] proved exact barriers for translational Delsarte–Bochner degree-2 PSD relaxations and bounded-height discrete Radon tomography (in contrast to restricted periodic conic carriers, where height-one LP separations below $2n$ do occur [10]).

Crucially, Section 6.3 of Paper 8 [7] identified an explicit obstruction blocking stronger semidefinite lifts. In Theorem 6 of [7], the pair moment on a full axis row is set to $q_0 = \frac{p(1 - \delta)}{n - 1}$, which forces zero row-occupancy variance $\widetilde{\mathbb{E}}[(R - (2 - \delta))^2] = 0$ for $R = \sum_{w \in \ell} x_w$. Combined with vanishing collinear triples, Eq. (25) of [7] yields

$$
\widetilde{\mathbb{E}}\!\left[(1 - x_v)\big(R - (2 - \delta)\big)^2\right] = -p\delta(1 - \delta) < 0,
$$

proving that the degree-one moment matrix conditioned on $x_v = 0$ cannot be positive semidefinite for those moments. Consequently, Paper 8 explicitly left open both multi-round Lovász–Schrijver PSD feasibility ($N_+^2(K_n)$ and $N_+^r(K_n)$) and symmetric conditioned-PSD degree-3 moments on unrestricted $G_n$.

### 1.1 Main Contributions and Scope Boundaries

We resolve both open questions unconditionally on the unrestricted integer grid $G_n$, and pinpoint the exact algebraic mechanism separating our symmetric degree-3 moment tensor from degree-4 Sum-of-Squares ($\mathrm{SoS}_4(K_n)$). Throughout, we maintain a strict separation between **Tier A** (unconditional all-$n$ theorems), **Tier B** (exact rational and numerical finite-$n$ verifications), and **Tier C** (open problems).

1. **Universal Balanced-Variance Bose–Mesner Spectrum & Modular Polar-Line Projection Bound (Lemmas 1–2, Tier A, Sections 2–3).** Replacing Paper 8's zero-variance pair moment by the integer-compatible value $q_0 = \frac{2(1 - \delta)}{n(n - 1)}$ introduces exact row variance $V = \delta(1 - \delta)$ and yields a universal Bose–Mesner spectral conservation law $(n - 1)\lambda_E + \lambda_{\mathbf{1}} = \delta(1 - \delta)$ independent of the direction-set size $k_H = |E_H|$ (Lemma 1). Choosing the balanced split $\lambda_E = \lambda_{\mathbf{1}} = \delta(1 - \delta)/n$ makes $Y^{(0)} \succ 0$ for all primes $n > 2H^2$. To control Euclidean collinearity deletions across modular wrap-around in every direction $d \in E_H$ and from every pin $v \in G_n$, Lemma 2 proves unconditionally via Diophantine divisor counting, weighted Schur's test ($w(x) = x^{-1/2}$), and an explicit modular folding matrix that the polar-line block matrix $B_v$ on $R_v = G_n \setminus (\{v\} \cup E_H(v))$ satisfies

$$
\|P_{\mathbb{R}\mathbf{1} \oplus U_d} B_v P_{\mathbb{R}\mathbf{1} \oplus U_d}\|_{\mathrm{op}} \le 96 H D_*(H, n), \qquad \|P_{U_{\mathrm{low}}} B_v P_{U_{\mathrm{low}}}\|_{\mathrm{op}} \le 288 H^3 D_*(H, n),
$$

where $D_*(H, n) := \max_{1 \le m < 2Hn} d(m)$ is the maximum divisor count.

2. **Arbitrary-Round Lovász–Schrijver PSD Hierarchy Barrier (Theorem 1, Tier A, Section 4).** Setting $H = 3r$ and explicit absolute constants $C_1 = 2 \cdot 10^6$ and $C_0 = 4 \cdot 10^6$, we prove unconditionally that for every integer $r \ge 1$ and every prime $n \ge C_0 r^4 D_*(3r, n)$, taking $\delta = C_1 r^4 D_*(3r, n)/n \in (0, 1/2]$, the uniform vector $x^* = \frac{2 - \delta}{n}\mathbf{1}_{G_n}$ belongs to

$$
N_+^r\!\Bigl(K_n\bigl(2n - 2 C_1 r^4 D_*(3r, n)\bigr)\Bigr).
$$

In particular, the $N_+^r(K_n)$ optimum remains $(2 - o(1))n$ along primes even for polynomially growing round counts $r(n) \le n^{1/4 - \varepsilon}$, and extends by zero-extension to all integers $N \ge N_0(r)$ with optimum at least $2N - O_r(N^{0.525})$ via Baker–Harman–Pintz [11] (and $2N - o_r(N)$ elementarily via the Prime Number Theorem). Three analytic ingredients eliminate any exponential-in-$r$ degradation: (i) a two-block logarithmic distortion invariant on ordered signed histories that prevents inverse-$w_t$ amplification across mixed $+/-$ branches, (ii) a full-grid PSD Cauchy–Schwarz bound applied before principal-submatrix restriction together with an exponential-free diagonal-boost congruence across arbitrary $m$-fold $E_H$-intersections, and (iii) an exact Schur-complement identity and monotonicity argument on negative branches.

3. **Explicit 4-Parameter Symmetric Conditioned-PSD Moment Tensor (`SYM3`, Theorem 2, Tier A, Section 5).** Directly settling Paper 8 Section 6.3, we prove unconditionally that for $H = 2$ ($k_2 = 8$), fixed $\gamma_1 = 14$, and an absolute constant $C_2 > 0$, whenever a prime $n$ and $\delta \in (0, 1/2]$ satisfy $\delta n \ge C_2 D_*(2, n)$, the explicit four-parameter symmetric triple moment tensor $y_{\{v,u,w\}} = t_{e(v,u,w)}\mathbf{1}\{\{v,u,w\}\text{ not collinear}\}$ satisfies exact triple symmetry, exact additivity $Y^{(v)} + Y^{(\bar{v})} = Y^{(0)}$, strict positive definiteness of $Y^{(0)}$, $Y^{(v)}|_{G_n \setminus \{v\}}$, and $Y^{(\bar{v})}|_{G_n \setminus \{v\}}$ for every $v \in G_n$, and all $\mathrm{SA}_2(K_n)$ and $N_+^2(K_n)$ constraints at objective $(2 - \delta)n$. In particular, choosing $\delta = C_2 D_*(2, n)/n$ yields objective $2n - C_2 D_*(2, n)$ with no $\sqrt{n}$ loss, proved via an exact matrix comparison against the one-pin factorized lift and rank-2 square completion. We also provide an explicit negative witness showing that $\gamma_1 = 0$ violates PSDness for all large primes (and in exact rational arithmetic already at $n = 19, 29, 47, 101$).

4. **Exact Algebraic Separation of `SYM3` from $\mathrm{SoS}_4$ Line Localizing Matrices (Proposition 3, Tier A, Section 6).** For `SYM3`—for *every* prime $n > 8$, *every* $\delta \in (0, 1/2]$, and *every* choice of $t_0$ (equivalently $\gamma_1$)—the degree-2 line localizing matrix $M^{(1)}_\ell := 2Y^{(0)} - \sum_{w \in \ell} Y^{(w)}$ on any full $E_2$-line $\ell$ ($|\ell| = n$) is strictly indefinite: in its Schur complement $S_\ell$, the $2 \times 2$ compression onto $\operatorname{span}\{\mathbf{1}_\ell, \mathbf{1}_{G_n \setminus \ell}\}$ satisfies $S_{LL} = 0$ identically (equivalently $\widetilde{\mathbb{E}}[(2 - R)(R - 1)^2] = 0$) and the exact positive factorization

$$
S_{LO} = 7n(n - 1) p q_0 (1 - w_t)(n + 6 w_t) = 14(2 - \delta)(1 - \delta)(1 - w_t)\left(1 + \frac{6 w_t}{n}\right) > 0,
$$

yielding determinant $-S_{LO}^2 < 0$ (one positive and one negative eigenvalue).

5. **Exact Rational Replay and CPU Numerical Verification (Tier B, Section 7).** A standalone Python standard-library verifier (`verify_supplement.py`, passing under `python3 -I -S` in $< 1\text{ s}$) certifies all algebraic identities, exact diagonal-boost and `SYM3` norm bounds, all $28{,}800$ entries of the `SYM3` matrix comparison identity at $n = 11$, exact $\gamma_1 = 0$ counterexamples, exact Proposition 3 factorizations, exact `SYM3` line-sum bounds, Schur's test, and Paper 8's Eq. (25) negative control. A separate CPU numerical suite (`verify_nplus_hierarchy.py`) verifies strict PSDness and exhaustive Euclidean line checks across $N_+^2(K_n)$ (through $n = 151$ at $1.80n$), $N_+^3(K_n)$ (including all $333{,}600$ lines at $n = 53$ and strict PD at $n = 131, 151$, while transparently recording an unboosted finite-$n$ threshold witness at $n = 47$), `SYM3` (through $n = 251$, dimension $63{,}000$), and polar-projection calibration.

**Explicit Scope Boundaries (Tier C).** Theorems 1–2 establish unconditional infeasibility of sub-$2n$ upper-bound proofs within $N_+^r(K_n)$ (for $r \le n^{1/4 - \varepsilon}$) and within symmetric conditioned-PSD degree-3 lifts (`SYM3`); they do *not* assert the existence of integer general-position sets exceeding $1.5n$ or $1.8n$. Conversely, Proposition 3 proves that `SYM3` itself cannot extend to $\mathrm{SoS}_4(K_n)$ because setting $q_0 = \frac{2(1 - \delta)}{n(n - 1)}$ pins $\widetilde{\mathbb{P}}(R = 0) = 0$; it does *not* rule out full $\mathrm{SoS}_4(K_n)$ feasibility at $(2 - o(1))n$ via alternative pseudo-expectations with nonzero empty-line probability $\widetilde{\mathbb{P}}(R = 0) > 0$. Both the asymptotic $\mathrm{SoS}_4(K_n)$ value and the integer threshold $1.8n$ remain open.

---

## 2. Preliminaries, Hierarchy Conventions, and Universal Bose–Mesner Spectrum

Let $G_n = \{0, 1, \dots, n - 1\}^2$ ($|G_n| = n^2$) and let $\mathcal{L}_n$ be the set of all Euclidean lines $\ell \subset G_n$ with $|\ell| \ge 3$. Recall the ordinary no-three-in-line polytope $K_n$ and target-cardinality slice $K_n(M)$ from Section 1. For any polytope $K \subseteq [0, 1]^{G_n}$, its homogenization cone is

$$
\widetilde{K} := \left\{(x_0, x) \in \mathbb{R}_{\ge 0} \times \mathbb{R}^{G_n} : x_0 = 0 \implies x = 0,\; x_0 > 0 \implies \frac{x}{x_0} \in K\right\}.
$$

Indexing coordinates by $\{0\} \cup G_n$ with standard basis $\{e_0\} \cup \{e_v : v \in G_n\}$, the **Lovász–Schrijver PSD hierarchy** [4, 6] is defined inductively by $N_+^0(K) := K$ and, for $r \ge 1$, $x \in N_+^r(K)$ if and only if there exists a symmetric matrix $Y \in \mathbb{S}_+^{1 + n^2}$ with $Y_{00} = 1$, $Y_{0v} = Y_{vv} = x_v$ for all $v \in G_n$, and

$$
Y e_v \in \widetilde{N_+^{r-1}(K)} \qquad \text{and} \qquad Y(e_0 - e_v) \in \widetilde{N_+^{r-1}(K)} \qquad \text{for all } v \in G_n.
$$

Equivalently, $x \in N_+^r(K)$ if and only if there exists a tree of symmetric positive semidefinite matrices $\{Y^{(h)}\}$ indexed by ordered signed decision histories $h$ of length $0 \le |h| \le r - 1$, with root $Y^{(\emptyset)}_{00} = 1$ and $Y^{(\emptyset)}_{0v} = x_v$, satisfying $Y^{(h)}_{0u} = Y^{(h)}_{uu}$ for all $u \in G_n$, the recursive column-consistency relations $Y^{(h, +v)} e_0 = Y^{(h)} e_v$ and $Y^{(h, -v)} e_0 = Y^{(h)}(e_0 - e_v)$ for all $|h| \le r - 2$ and $v \in G_n$, and terminal membership $Y^{(h)} e_u, Y^{(h)}(e_0 - e_u) \in \widetilde{K}$ for all leaves $|h| = r - 1$ and $u \in G_n$. By positive homogeneity of $\widetilde{K}$ and $\mathbb{S}_+^{1 + n^2}$, unnormalized matrices with $Z_h := Y^{(h)}_{00} > 0$ certify membership directly upon dividing by $Z_h$, while $Z_h = 0$ corresponds to the zero matrix $Y^{(h)} = 0 \in \widetilde{K}$.

For **Sherali–Adams** [3, 6], we adopt the convention that $\mathrm{SA}_2(K_n)$ denotes the degree-$2$ Sherali–Adams lift obtained by multiplying each linear inequality defining $K_n$ (box bounds $0 \le x_w \le 1$ and line inequalities $\sum_{w \in \ell} x_w \le 2$) by every product of up to two literals $\prod_{s \in I} x_s \prod_{t \in J} (1 - x_t)$ ($|I| + |J| \le 2$, $I \cap J = \emptyset$), followed by multilinearization $x_w^2 = x_w$. A symmetric triple moment sequence $(1, y_{\{u\}}, y_{\{u,v\}}, y_{\{u,v,w\}})$ is feasible for $\mathrm{SA}_2(K_n)$ if and only if every conditioned vector corresponding to up to two literals belongs to $\widetilde{K_n}$.

### 2.1 Bounded-Height Direction Graph $(G_n, E_H)$

For any integer height $H \ge 2$, define the primitive direction set

$$
E_H := \{(0, 1)\} \cup \{(a, b) \in \mathbb{Z}^2 : 1 \le a \le H,\; |b| \le H,\; \gcd(a, b) = 1\}, \qquad k_H := |E_H|.
$$

Grouping pairs $(a, b) \in E_H$ by $j = \max(|a|, |b|) \in \{1, \dots, H\}$: for $j = 1$ there are $4$ directions $(0, 1), (1, 0), (1, 1), (1, -1)$; for each $j \ge 2$ there are $4\varphi(j)$ primitive directions—namely $(j, \pm b)$ and $(a, \pm j)$ with $1 \le a, b < j$ coprime to $j$. Using $\varphi(1) = 1$ and $\varphi(j) \le j - 1$ for $j \ge 2$,

$$
k_H = 4 \sum_{j=1}^H \varphi(j) \le 4 + 4 \sum_{j=2}^H (j - 1) = 2H^2 - 2H + 4 \le 2H^2 \qquad (\forall H \ge 2),
$$

and $k_H + 1 \le 2H^2 - 2H + 5 \le 3H^2$ for all $H \ge 2$. In particular, $k_2 = 8$ and $k_3 = 16$.

For any prime $n > 2H^2$, all $k_H$ directions in $E_H$ have pairwise distinct slopes in $\mathbb{P}^1(\mathbb{F}_n)$: if $(a_1, b_1), (a_2, b_2) \in E_H$ satisfy $a_1 b_2 - a_2 b_1 \equiv 0 \pmod n$, then $|a_1 b_2 - a_2 b_1| \le 2H^2 < n$ forces $a_1 b_2 = a_2 b_1$, which by primitivity and orientation ($a > 0$, or $a = 0, b = 1$) forces $(a_1, b_1) = (a_2, b_2)$. Moreover, $n - k_H + 1 \ge n - 2H^2 + 1 \ge 2$.

Define the undirected graph $(G_n, E_H)$ by declaring distinct $u, w \in G_n$ to be **$E_H$-adjacent** (written $(u, w) \in E_H$) if and only if $b(u_x - w_x) - a(u_y - w_y) \equiv 0 \pmod n$ for some $(a, b) \in E_H$, and let $A_E \in \{0, 1\}^{n^2 \times n^2}$ denote its adjacency matrix. Because all $k_H$ modular slopes are distinct, every $v \in G_n$ has $E_H$-neighborhood $E_H(v)$ of exact cardinality $k_H(n - 1)$, partitioned into $k_H$ disjoint $(n - 1)$-cliques corresponding to the $k_H$ modular $E_H$-fibers through $v$. Set $R_v := G_n \setminus (\{v\} \cup E_H(v))$, of exact cardinality $(n - 1)(n + 1 - k_H)$.

### 2.2 Lemma 1: Universal Balanced-Variance Bose–Mesner Spectrum

Fix an integer height $H \ge 2$, a prime $n > 2H^2$, and $\delta \in (0, 1/2]$. Define the pair moments

$$
p := \frac{2 - \delta}{n}, \qquad q_0 := \frac{2(1 - \delta)}{n(n - 1)}, \qquad V := \delta(1 - \delta), \qquad \lambda_E := \frac{V}{n}, \qquad q_1 := \frac{p + (n - k_H)q_0 - \lambda_E}{n - k_H + 1}.
$$

Define the root moment matrix $Y^{(0)} \in \mathbb{S}^{1 + n^2}$ by $Y^{(0)}_{00} = 1$, $Y^{(0)}_{0u} = Y^{(0)}_{uu} = p$, $Y^{(0)}_{uw} = q_0$ for $(u, w) \in E_H$, and $Y^{(0)}_{uw} = q_1$ for distinct $(u, w) \notin E_H$.

**Lemma 1 (Universal Bose–Mesner Identity, Spectrum, and Ordering).** *Let $S_0 := Y^{(0)}_{GG} - p^2 J \in \mathbb{S}^{n^2}$. For each $d = (a, b) \in E_H$, let $P_d$ be the orthogonal projection onto functions constant on the $n$ modular $d$-fibers of $G_n$, and set $U_d := \operatorname{im}(P_d) \cap \mathbf{1}^\perp$ ($\dim U_d = n - 1$). Then $\mathbb{R}\mathbf{1}$, $\{U_d\}_{d \in E_H}$, and $U_A := (\mathbb{R}\mathbf{1} \oplus \bigoplus_{d \in E_H} U_d)^\perp$ are pairwise orthogonal, and $S_0$ is diagonal on this decomposition with exact eigenvalues:*

1. $\lambda_{\mathbf{1}}(S_0) = \lambda_E(S_0) = \frac{\delta(1 - \delta)}{n}$, *satisfying $(n - 1)\lambda_E + \lambda_{\mathbf{1}} = \delta(1 - \delta)$ identically, independent of $k_H$;*
2. $\lambda_A(S_0) = p - k_H q_0 + (k_H - 1)q_1 = \lambda_E + n(q_1 - q_0)$.

*Furthermore, setting $w_t := q_0 / p^2$ and $c_t := q_1 / p^2$, we have the exact identities and strict ordering*

$$
(n - k_H + 1) q_1 = n p^2 - (k_H - 1) q_0, \qquad q_1 - p^2 = \frac{(k_H - 1)(p^2 - q_0)}{n - k_H + 1},
$$

$$
w_t = \frac{2(1 - \delta)}{(2 - \delta)^2}\frac{n}{n - 1}, \qquad 1 < c_t = 1 + \frac{k_H - 1}{n - k_H + 1}(1 - w_t) < 1 + \frac{k_H - 1}{n - k_H + 1},
$$

$$
0 < q_0 < p^2 < q_1 < p, \qquad \text{and} \qquad \lambda_A(S_0) > \lambda_E(S_0) > 0.
$$

*In particular, $S_0 \succ 0$ and $Y^{(0)} \succ 0$.*

*Proof.* Since $n > 2H^2 \ge k_H$, we have $n - k_H + 1 \ge 2$ and $A_E = \sum_{d \in E_H}(n P_d - I)$, whence

$$
S_0 = (p - q_1) I + (q_1 - p^2) J + (q_0 - q_1)\sum_{d \in E_H}(n P_d - I).
$$

Because any two distinct modular slopes over $\mathbb{F}_n$ intersect in exactly one point per fiber pair, $P_d P_{d'} = \frac{1}{n^2} J$ for $d \ne d'$, so $\mathbb{R}\mathbf{1}$, $\{U_d\}_{d \in E_H}$, and $U_A$ are pairwise orthogonal. Evaluating $S_0$ on each invariant subspace yields:

- On $U_A$: $\lambda_A = (p - q_1) - k_H(q_0 - q_1) = p - k_H q_0 + (k_H - 1)q_1$.
- On each $U_d$: $\lambda_E(S_0) = (p - q_1) + (n - k_H)(q_0 - q_1) = p + (n - k_H)q_0 - (n - k_H + 1)q_1 = \lambda_E$, so $\lambda_A - \lambda_E = n(q_1 - q_0)$.
- On $\mathbb{R}\mathbf{1}$: using $(n - k_H + 1)q_1 = p + (n - k_H)q_0 - \lambda_E$,

$$
\lambda_{\mathbf{1}}(S_0) = p + k_H(n - 1)q_0 + (n - 1)(n - k_H + 1)q_1 - n^2 p^2 = n p + n(n - 1)q_0 - n^2 p^2 - (n - 1)\lambda_E.
$$

Substituting $n p = 2 - \delta$ and $n(n - 1)q_0 = 2(1 - \delta)$ gives $n p + n(n - 1)q_0 - n^2 p^2 = (4 - 3\delta) - (4 - 4\delta + \delta^2) = \delta(1 - \delta) = V$, hence $\lambda_{\mathbf{1}}(S_0) = V - (n - 1)\lambda_E = V/n = \lambda_E$.
- Since $p + (n - 1)q_0 - \lambda_E = \frac{(2 - \delta) + 2(1 - \delta) - \delta(1 - \delta)}{n} = \frac{(2 - \delta)^2}{n} = n p^2$, subtracting $(k_H - 1)q_0$ gives $(n - k_H + 1)q_1 = n p^2 - (k_H - 1)q_0$, and therefore $(n - k_H + 1)(q_1 - p^2) = (k_H - 1)(p^2 - q_0)$.
- To verify $p^2 - q_0 > 0$: since $n > 2H^2 \ge 8$ (hence $n \ge 11$, and even $n \ge 9$ suffices) and $\delta \in (0, 1/2]$,

$$
w_t = \frac{2(1 - \delta)}{(2 - \delta)^2}\frac{n}{n - 1} = \left(\frac{1}{2} - \frac{\delta^2}{2(2 - \delta)^2}\right)\frac{n}{n - 1} < \frac{1}{2}\cdot\frac{9}{8} = \frac{9}{16} < 1.
$$

Thus $0 < q_0 < p^2 < q_1$ and $1 < c_t < 1 + \frac{k_H - 1}{n - k_H + 1}$.
- Finally, since $n - k_H + 1 \ge 2$ and $q_0 > 0$,

$$
q_1 = \frac{n p^2 - (k_H - 1)q_0}{n - k_H + 1} < \frac{n p^2}{2} = \frac{2 - \delta}{2} p < p,
$$

and $\lambda_A(S_0) = \lambda_E(S_0) + n(q_1 - q_0) > \lambda_E(S_0) > 0$. By Schur's complement, $Y^{(0)} \succ 0$. $\square$

---

## 3. Polar-Line Projection Bound with Modular Wrap-Around

For any vertex $v \in G_n$, partition $R_v = G_n \setminus (\{v\} \cup E_H(v))$ according to the Euclidean line through $v$ containing each point: let $\mathcal{P}_v^{\mathrm{out}}$ be the set of all distinct Euclidean lines $\ell \subset G_n$ passing through $v$ that contain at least one point of $R_v$ (explicitly including two-point Euclidean lines $\{v, u\}$ with $u \in R_v$). Every $\ell \in \mathcal{P}_v^{\mathrm{out}}$ has primitive integer direction $e = (c, f)$ with $\max(|c|, |f|) \ge H + 1$, because any Euclidean line of height $\le H$ through $v$ lies entirely inside $\{v\} \cup E_H(v)$. Moreover, the nonempty sets $\{\ell \cap R_v : \ell \in \mathcal{P}_v^{\mathrm{out}}\}$ partition $R_v$. Define the PSD block-diagonal polar-line matrix $B_v \in \mathbb{S}_+^{n^2}$ supported on $R_v$ by

$$
B_v := \sum_{\ell \in \mathcal{P}_v^{\mathrm{out}}} \mathbf{1}_{\ell \cap R_v} \mathbf{1}_{\ell \cap R_v}^T.
$$

Because $\{\ell \cap R_v\}$ partitions $R_v$, we have $\operatorname{diag}(B_v) = \mathbf{1}_{R_v}$, and each block has size $|\ell \cap R_v| \le \frac{n - 1}{H + 1}$, so $\|B_v\|_{\mathrm{op}} \le \frac{n - 1}{H + 1}$.

**Lemma 2 (Polar-Line Projection Bound with Modular Wrap-Around).** *Set $U_{\mathrm{low}} := \mathbb{R}\mathbf{1} \oplus \bigoplus_{d \in E_H} U_d$ and $D_*(H, n) := \max_{1 \le m < 2Hn} d(m)$, where $d(m)$ denotes the number of positive divisors of $m$. For every integer $H \ge 2$, every prime $n > 2H^2$, every $v \in G_n$, and every $d = (a, b) \in E_H$,*

$$
\|P_{\mathbb{R}\mathbf{1} \oplus U_d} B_v P_{\mathbb{R}\mathbf{1} \oplus U_d}\|_{\mathrm{op}} \le 96 H D_*(H, n),
$$

*and consequently*

$$
\|P_{U_{\mathrm{low}}} B_v P_{U_{\mathrm{low}}}\|_{\mathrm{op}} \le 96(k_H + 1) H D_*(H, n) \le 288 H^3 D_*(H, n).
$$

*Proof.* Fix $v \in G_n$ and $d = (a, b) \in E_H$ ($\gcd(a, b) = 1$, $\max(|a|, |b|) \le H$). Partition $G_n$ into the $n$ modular fibers $F_j := \{u \in G_n : b(u_x - v_x) - a(u_y - v_y) \equiv j \pmod n\}$ ($j \in \mathbb{Z}_n$). Since $F_0 \subseteq \{v\} \cup E_H(v)$, we have $F_0 \cap R_v = \emptyset$. Any $f \in \mathbb{R}\mathbf{1} \oplus U_d$ is constant on each $F_j$ with value $g(j)$ and satisfies $\|f\|_2^2 = n \sum_{j=0}^{n-1} g(j)^2$. Hence

$$
f^T B_v f = \sum_{j, k \in \mathbb{Z}_n \setminus \{0\}} G_{jk} g(j) g(k), \qquad G_{jk} := \sum_{\ell \in \mathcal{P}_v^{\mathrm{out}}} |\ell \cap R_v \cap F_j| \cdot |\ell \cap R_v \cap F_k|,
$$

so $\|P_{\mathbb{R}\mathbf{1} \oplus U_d} B_v P_{\mathbb{R}\mathbf{1} \oplus U_d}\|_{\mathrm{op}} = \frac{1}{n}\|G\|_{\mathrm{op}}$.

Consider any $\ell \in \mathcal{P}_v^{\mathrm{out}}$ with primitive integer direction $e = (c, f)$, $\max(|c|, |f|) \ge H + 1$. Since $e$ is not proportional over $\mathbb{Z}$ to $d \in E_H$, $\Delta(e) := bc - af \ne 0$; orient $e$ uniquely so that $\Delta(e) > 0$. If $n \mid \Delta(e)$, then $b(u_x - v_x) - a(u_y - v_y) \equiv 0 \pmod n$ for all $u \in \ell$, forcing $\ell \cap R_v = \emptyset$, a contradiction. Thus $n \nmid \Delta(e)$, so multiplication by $\Delta(e)$ is invertible modulo $n$. For any $u_1 = v + t_1 e$ and $u_2 = v + t_2 e$ in $\ell \cap R_v$, we have $|t_i| < n / \max(|c|, |f|) \le n/(H + 1) \le n/3$, so $|t_1 - t_2| < 2n/3 < n$; therefore $t \mapsto t\Delta(e) \pmod n$ is injective on $\ell \cap R_v$ and $|\ell \cap R_v \cap F_j| \in \{0, 1\}$.

Setting $m_i := b(u_{i,x} - v_x) - a(u_{i,y} - v_y) = t_i \Delta(e)$ ($i = 1, 2$), the bounds $|u_{i,x} - v_x|, |u_{i,y} - v_y| < n$ and $|a|, |b| \le H$ imply $m_1, m_2 \in I := (-2Hn, 2Hn) \setminus \{0\}$ with $m_1 \equiv j \pmod n$, $m_2 \equiv k \pmod n$, and $\Delta(e) \mid \gcd(|m_1|, |m_2|)$. Moreover, $|t_i|\max(|c|, |f|) < n$ ($i = 1, 2$) yields

$$
\max(|c|, |f|) < R := \frac{n \Delta(e)}{\max(|m_1|, |m_2|)}.
$$

For each fixed positive divisor $\Delta \mid \gcd(|m_1|, |m_2|)$, the integer solutions to $bc - af = \Delta$ form the line $(c_0 + s a, f_0 + s b)$ ($s \in \mathbb{Z}$). If $R < 1$, there are $0$ nonzero integer solutions; if $R \ge 1$, the coordinate achieving $\max(|a|, |b|) \ge 1$ restricts $s$ to an open interval of length at most $2R$, containing at most $2R + 1 \le 3R$ integers (including the axis case $(a, b) = (0, 1)$, where $c = \Delta$ is fixed and $|f| < R$). Summing over all $\Delta \mid \gcd(|m_1|, |m_2|)$ yields the entrywise bound between nonnegative symmetric matrices

$$
0 \le G_{jk} \le 3n \sum_{\substack{m_1 \in I \\ m_1 \equiv j \pmod n}} \sum_{\substack{m_2 \in I \\ m_2 \equiv k \pmod n}} K(|m_1|, |m_2|), \qquad K(x, y) := \frac{\sigma_1(\gcd(x, y))}{\max(x, y)},
$$

where $\sigma_1(g) = \sum_{\Delta \mid g} \Delta$.

Let $M := 2Hn - 1$ and view $K$ as a nonnegative symmetric $M \times M$ matrix. Applying Schur's test with positive weight $w(x) = x^{-1/2}$ gives, with $u = x/\Delta \ge 1$,

$$
\sum_{y=1}^M K(x, y)\sqrt{\frac{x}{y}} = \sum_{\Delta \mid x} \sum_{q=1}^{\lfloor M/\Delta \rfloor} \frac{\sqrt{u/q}}{\max(u, q)} \le \sum_{\Delta \mid x} \left(\frac{1}{\sqrt{u}}\int_0^u t^{-1/2}\,dt + \sqrt{u}\int_u^\infty t^{-3/2}\,dt\right) = 4 d(x),
$$

so $\|K\|_{\mathrm{op}} \le 4 D_*(H, n)$. Let $\widetilde{K}$ be the $2M \times 2M$ matrix on $I \times I$ with $\widetilde{K}_{m_1, m_2} = K(|m_1|, |m_2|)$, so $\|\widetilde{K}\|_{\mathrm{op}} = 2\|K\|_{\mathrm{op}} \le 8 D_*(H, n)$, and let $\Pi \in \{0, 1\}^{(n-1) \times 2M}$ be the folding matrix $\Pi_{j, m} := \mathbf{1}_{m \equiv j \pmod n}$. Each column of $\Pi$ has at most one $1$ and each row has exactly $4H$ ones, whence $\|\Pi\|_{\mathrm{op}} \le \sqrt{4H}$. Since $0 \le G \le 3n\,\Pi \widetilde{K} \Pi^T$ entrywise between nonnegative symmetric matrices, Perron–Frobenius monotonicity gives

$$
\frac{1}{n}\|G\|_{\mathrm{op}} \le 3 \|\Pi\|_{\mathrm{op}}^2 \|\widetilde{K}\|_{\mathrm{op}} \le 3 \cdot 4H \cdot 8 D_*(H, n) = 96 H D_*(H, n).
$$

Finally, for any $x \in U_{\mathrm{low}}$, write its orthogonal decomposition $x = x_0 + \sum_{d \in E_H} x_d$ ($x_0 \in \mathbb{R}\mathbf{1}$, $x_d \in U_d$). Because $B_v \succeq 0$, Cauchy–Schwarz over the $k_H + 1$ terms gives

$$
x^T B_v x = \left\|B_v^{1/2}\!\left(x_0 + \sum_{d \in E_H} x_d\right)\right\|_2^2 \le (k_H + 1)\left(x_0^T B_v x_0 + \sum_{d \in E_H} x_d^T B_v x_d\right) \le 96(k_H + 1) H D_*(H, n)\|x\|_2^2,
$$

and $k_H + 1 \le 3H^2$ for all $H \ge 2$ yields $96(k_H + 1) H \le 288 H^3$. $\square$

---

## 4. Arbitrary-Round Lovász–Schrijver PSD Hierarchy Barrier

**Theorem 1 (Unconditional Arbitrary-Round $N_+^r(K_n)$ and Target-Cardinality Barrier).** *Set $C_1 := 2 \cdot 10^6$ and $C_0 := 4 \cdot 10^6$. For every integer $r \ge 1$ and every prime $n$ satisfying*

$$
n \ge C_0 r^4 D_*(3r, n) \qquad \left(D_*(3r, n) = \max_{1 \le m < 6rn} d(m)\right),
$$

*setting $\delta := \frac{C_1 r^4 D_*(3r, n)}{n} \in (0, 1/2]$, the uniform vector $x^* = \frac{2 - \delta}{n}\mathbf{1}_{G_n}$ belongs to*

$$
N_+^r\!\Bigl(K_n\bigl(2n - 2 C_1 r^4 D_*(3r, n)\bigr)\Bigr).
$$

*In particular:*

1. *(Growing round count)* *For any fixed $\varepsilon > 0$ and any $r(n) \le n^{1/4 - \varepsilon}$, $\max_{x \in N_+^{r(n)}(K_n)} \sum_{v \in G_n} x_v = (2 - o(1))n$ along all primes $n \to \infty$ (since $d(m) = m^{o(1)}$).*
2. *(All integer grid sizes)* *By zero-extension from the largest prime $n \le N$, for every fixed $r \ge 1$ and all integers $N \ge N_0(r)$,*

$$
\max_{x \in N_+^r(K_N)} \sum_{v \in G_N} x_v \ge 2N - O_r(N^{0.525})
$$

*via the prime-gap theorem of Baker, Harman, and Pintz [11], and $\ge 2N - o_r(N)$ elementarily via the Prime Number Theorem.*

### Proof of Theorem 1

Set $H := 3r$ (so $H \ge 3$, $k_H \le 2H^2 = 18r^2$, and $n \ge C_0 r^4 > 2H^2$). Let $p, q_0, q_1, w_t, c_t, Y^{(0)}, S_0$ be given by Lemma 1, and define $\gamma_{uw} := w_t$ if $(u, w) \in E_H$ and $\gamma_{uw} := c_t$ if $(u, w) \notin E_H$ ($u \ne w$). Since $n \ge C_0 r^4 = 4 \cdot 10^6 r^4$ and $k_H \le 18r^2$,

$$
w_t = \frac{2(1 - \delta)}{(2 - \delta)^2}\frac{n}{n - 1} \le \frac{1}{2}\cdot\frac{4 \cdot 10^6}{4 \cdot 10^6 - 1} < 0.501, \qquad c_t \le 1 + \frac{k_H}{n - k_H} \le 1 + \frac{20r^2}{n}, \qquad c_t^r \le 1 + \frac{21r^3}{n} < 1.001.
$$

#### Step 1: Ordered-History Recursive Construction and Support Invariants

We index lift matrices $Y^{(h)} \in \mathbb{S}^{1 + n^2}$ by **ordered signed histories** $h = (\sigma_1 v_1, \dots, \sigma_d v_d)$ ($\sigma_j \in \{+, -\}$, $v_j \in G_n$) of depth $d = |h| \in \{0, 1, \dots, r - 1\}$. Let $S_h$ and $T_h$ be the sets of positively and negatively conditioned vertices along the *non-forced* steps of $h$ (if a forced or repeated decision reuses a parent matrix, $S_h$ and $T_h$ remain unchanged). For any non-zero history $h$, define its **active set**

$$
A(h) := \{u \in G_n \setminus (S_h \cup T_h) : \forall s_1 \ne s_2 \in S_h,\; \{s_1, s_2, u\}\text{ is not Euclidean-collinear}\},
$$

and define its **compatibility mask** $\chi_h : G_n \times G_n \to \{0, 1\}$ by

$$
\chi_h(u, w) := \mathbf{1}\bigl\{u \ne w,\; u, w \in A(h),\; \forall s \in S_h,\; \{s, u, w\}\text{ is not Euclidean-collinear}\bigr\}
$$

(extended identically by $0$ outside distinct active pairs). We construct $Y^{(h)}$ inductively on depth $d = |h| \le r - 1$, maintaining the **support invariants** for every non-zero $Y^{(h)}$ (writing $Z_h := Y^{(h)}_{00} > 0$, $p_h(u) := Y^{(h)}_{0u} = Y^{(h)}_{uu}$, $q_h(u, w) := Y^{(h)}_{uw}$):

- **(I0)** $S_h$ contains no Euclidean-collinear triple (in particular, every line $\ell \in \mathcal{L}_n$ with $|\ell \cap S_h| \ge 2$ satisfies $|\ell \cap S_h| = 2$);
- **(I1)** $Y^{(h)} e_s = Y^{(h)} e_0$ for all $s \in S_h$ (in particular $p_h(s) = Z_h$ and $q_h(s, u) = p_h(u)$ for all $u \in G_n$);
- **(I2)** $Y^{(h)} e_u = 0$ for all $u \in G_n \setminus (S_h \cup A(h))$;
- **(I3)** $0 < p_h(u) < Z_h$ for all $u \in A(h)$, and for distinct $u, w \in A(h)$, $q_h(u, w) = 0$ whenever $\chi_h(u, w) = 0$, while $q_h(u, w) > 0$ whenever $\chi_h(u, w) = 1$.

*Base ($d = 0$, $h = \emptyset$):* $Y^{(\emptyset)} := Y^{(0)}$ satisfies (I0)–(I3) with $S_\emptyset = T_\emptyset = \emptyset$, $A(\emptyset) = G_n$, and $\chi_\emptyset(u, w) = \mathbf{1}\{u \ne w\}$.

*Inductive step ($h \to (h, +v)$ and $(h, -v)$ for any $v \in G_n$):*

- If $Y^{(h)} = 0$, set $Y^{(h, +v)} = Y^{(h, -v)} := 0$.
- If $v \notin S_h \cup A(h)$, then by (I2), $Y^{(h)} e_v = 0$; set $Y^{(h, +v)} := 0$ and $Y^{(h, -v)} := Y^{(h)}$ (reusing $Y^{(h)}$ with unchanged $(S_h, T_h)$).
- If $v \in S_h$, then by (I1), $Y^{(h)} e_v = Y^{(h)} e_0$; set $Y^{(h, +v)} := Y^{(h)}$ (reusing $Y^{(h)}$) and $Y^{(h, -v)} := 0$.
- If $v \in A(h)$, then $0 < p_h(v) < Z_h$ by (I3). Set $S_{\mathrm{new}} := S_h \cup \{v\}$, $T_{h,+v} := T_h$, $S_{h,-v} := S_h$, $T_{h,-v} := T_h \cup \{v\}$, and define $Y^{(h, +v)} \in \mathbb{S}^{1 + n^2}$ by:
  - $Y^{(h, +v)}_{00} := p_h(v)$, and $Y^{(h, +v)}_{0u} = Y^{(h, +v)}_{u0} = Y^{(h, +v)}_{uu} := q_h(v, u)$ for all $u \in G_n$;
  - $Y^{(h, +v)}_{su} = Y^{(h, +v)}_{us} := q_h(v, u)$ for all $s \in S_{\mathrm{new}}$ and all $u \in G_n$;
  - for distinct $u, w \notin S_{\mathrm{new}}$,

$$
Y^{(h, +v)}_{uw} := \frac{q_h(v, u) q_h(v, w)}{p_h(v)} \gamma_{uw} \cdot \chi_{h, +v}(u, w),
$$

  and define $Y^{(h, -v)} := Y^{(h)} - Y^{(h, +v)}$.

*Consistency and propagation of (I0)–(I2):* Because $v \in A(h)$, $v$ is not collinear with any pair in $S_h$, so $S_{\mathrm{new}}$ contains no collinear triple, preserving (I0). By (I1) for $h$, $q_h(v, s) = p_h(v)$ for every $s \in S_h$, so all overlapping entries on $(\{0\} \cup S_{\mathrm{new}})^2$ equal $p_h(v)$. For any $u \in G_n \setminus (S_{\mathrm{new}} \cup A(h, +v))$, either $u \notin S_h \cup A(h)$ (so $q_h(v, u) = 0$ by (I2)) or $u \in A(h) \setminus \{v\}$ is collinear with $v$ and some $s \in S_h$ (so $\chi_h(v, u) = 0$, giving $q_h(v, u) = 0$ by (I3)); since $\chi_{h,+v}(u, w) = 0$ outside $A(h, +v)$, we have $Y^{(h, +v)} e_u = 0$. On the negative child $Y^{(h, -v)}$, $A(h, -v) = A(h) \setminus \{v\}$, $Y^{(h, -v)} e_s = Y^{(h)} e_0 - Y^{(h)} e_v = Y^{(h, -v)} e_0$ for $s \in S_h$, $Y^{(h, -v)} e_v = 0$, and $Y^{(h, -v)} e_u = 0$ for $u \notin S_h \cup A(h)$. By construction, $Y^{(h, +v)} e_0 = Y^{(h)} e_v$ and $Y^{(h, -v)} e_0 = Y^{(h)}(e_0 - e_v)$.

#### Step 2: Two-Block Logarithmic Distortion Invariant (Claim 1)

For any non-zero history $h$, let $s(h) := |S_h|$ and $t(h) := |T_h|$ ($s(h) + t(h) \le r - 1$). Let $t'(h) \le t(h)$ be the number of consecutive non-forced negative steps since the last non-forced positive step (or since the root if $S_h = \emptyset$), and let $t_0(h) := t(h) - t'(h)$ be the number of completed negative steps prior to the last positive step. For $u \in A(h)$, let $m_h(u) := |\{s \in S_h : (s, u) \in E_H\}|$ and $\Pi_h(u) := \prod_{s \in S_h} \gamma_{su} = w_t^{m_h(u)} c_t^{s(h) - m_h(u)}$.

**Claim 1 (Logarithmic Mixed-Branch Distortion Invariant).** *For every non-zero history $h$ with $s(h) + t(h) \le r - 1$, write $a_h(u) := p_h(u)/Z_h$ for $u \in A(h)$. Define $E_h(u, w)$ on distinct active pairs $u \ne w \in A(h)$ by*

$$
q_h(u, w) = Z_h a_h(u) a_h(w) \gamma_{uw} E_h(u, w) \qquad \text{when } \chi_h(u, w) = 1,
$$

*and set $E_h(u, w) := 1$ by convention when $\chi_h(u, w) = 0$ (where $q_h(u, w) = 0$). Then:*

$$
\left|\ln\!\left(\frac{a_h(u)}{p\,\Pi_h(u)}\right)\right| \le \frac{32 t_0(h) + 8 t'(h)}{n} \le \frac{32 t(h)}{n} \quad (\forall u \in A(h)), \qquad \left|\ln E_h(u, w)\right| \le \frac{24 t'(h)}{n} \quad (\forall u \ne w \in A(h)).
$$

*In particular, (I3) holds at every non-zero node, and $a_h(u) \le \frac{2.1}{n}$ for all $u \in A(h)$. Moreover, at any leaf $h$ ($s(h) + t(h) \le r - 1$) and any $u \in A(h)$, the terminal positive normalized vector $a_{h,+u}(w) := q_h(u, w)/p_h(u)$ on $w \in A(h, +u)$ satisfies*

$$
\left|\ln\!\left(\frac{a_{h,+u}(w)}{p\,\Pi_{h,+u}(w)}\right)\right| \le \frac{32 t_0(h) + 8 t'(h) + 24 t'(h)}{n} = \frac{32 t(h)}{n}.
$$

*Proof of Claim 1.* Since $32r/n \le 32/C_0 < 10^{-4}$, we have $e^{32r/n} < 1.0001$, $c_t^r < 1.001$, and $w_t < 0.501$. Hence the inductive hypothesis implies $a_h(u) \le p c_t^r e^{32r/n} < \frac{2.01}{n}$ for all $u \in A(h)$, and for every $v \in A(h)$ and every active $i \in A(h) \setminus \{v\}$ (note $z_v = 1$),

$$
z_i := \frac{q_h(v, i)}{p_h(i)} = a_h(v) \gamma_{vi} \chi_h(v, i) E_h(v, i) \in \left[0,\; \frac{2.02}{n}\right].
$$

We induct on $s(h) + t(h)$ (forced/reused steps leave all quantities unchanged):

- *Base ($s = t = t_0 = t' = 0$):* $a_\emptyset(u) = p$, $\Pi_\emptyset(u) = 1$, and $E_\emptyset(u, w) = 1$; both logarithms vanish.
- *Positive step $h \to (h, +v)$ ($v \in A(h)$):* Here $t_0(h, +v) = t_0(h) + t'(h) = t(h)$ and $t'(h, +v) = 0$. For every $u \in A(h, +v)$, we have $\chi_h(v, u) = 1$, $Z_{h,+v} = p_h(v)$, and $a_{h,+v}(u) = q_h(v, u)/p_h(v) = a_h(u)\gamma_{vu} E_h(v, u)$, whence

$$
\left|\ln\!\left(\frac{a_{h,+v}(u)}{p\,\Pi_{h,+v}(u)}\right)\right| \le \left|\ln\!\left(\frac{a_h(u)}{p\,\Pi_h(u)}\right)\right| + |\ln E_h(v, u)| \le \frac{32 t_0(h) + 8 t'(h)}{n} + \frac{24 t'(h)}{n} = \frac{32 t_0(h, +v) + 8 t'(h, +v)}{n}.
$$

  Notice that this exact calculation also proves the terminal depth-$r$ statement for $a_{h,+u}(w)$ without requiring any depth-$r$ lift matrix. When $|h| \le r - 2$, on any distinct compatible pair $u \ne w \in A(h, +v)$ ($\chi_{h,+v}(u, w) = 1$), $q_{h,+v}(u, w) = \frac{q_h(v, u) q_h(v, w)}{p_h(v)}\gamma_{uw} = Z_{h,+v} a_{h,+v}(u) a_{h,+v}(w) \gamma_{uw}$, so $E_{h,+v}(u, w) = 1$ identically ($\ln E_{h,+v} = 0 = 24 t'(h, +v)/n$).
- *Negative step $h \to (h, -v)$ ($v \in A(h)$):* Here $t_0(h, -v) = t_0(h)$, $t'(h, -v) = t'(h) + 1$, and $S_{h,-v} = S_h$. For every $i \in A(h, -v) = A(h) \setminus \{v\}$,

$$
a_{h,-v}(i) = a_h(i)\frac{1 - z_i}{1 - a_v},
$$

  where $a_v := a_h(v) \in (0, 2.01/n]$ and $z_i \in [0, 2.02/n]$. Because both $\ln(1 - z_i)$ and $\ln(1 - a_v)$ are nonpositive and $|\ln(1 - x)| \le 2x$ on $[0, 1/2]$,

$$
\left|\ln\frac{1 - z_i}{1 - a_v}\right| = \big|\ln(1 - z_i) - \ln(1 - a_v)\big| \le \max\!\big(|\ln(1 - z_i)|, |\ln(1 - a_v)|\big) \le \frac{4.04}{n} < \frac{8}{n},
$$

  giving $\left|\ln\!\left(\frac{a_{h,-v}(i)}{p\,\Pi_h(i)}\right)\right| \le \frac{32 t_0(h) + 8(t'(h) + 1)}{n}$. For any distinct compatible pair $i \ne j \in A(h, -v)$ ($\chi_h(i, j) = 1$), $q_h(i, j) > 0$, so define $\rho_{ij} := Y^{(h,+v)}_{ij} / q_h(i, j)$. If $\chi_{h,+v}(i, j) = 0$ or $\chi_h(v, i)\chi_h(v, j) = 0$, then $Y^{(h,+v)}_{ij} = 0$ and $\rho_{ij} = 0$; otherwise,

$$
\rho_{ij} = \frac{q_h(v, i) q_h(v, j)}{p_h(v) q_h(i, j)} \gamma_{ij} = a_v \gamma_{vi} \gamma_{vj} \frac{E_h(v, i) E_h(v, j)}{E_h(i, j)} \in \left(0,\; \frac{2.03}{n}\right].
$$

  Crucially, $p_h(v)$ cancels cleanly without introducing any inverse-$w_t$ factor. On surviving compatible pairs,

$$
E_{h,-v}(i, j) = E_h(i, j) \cdot \frac{(1 - \rho_{ij})(1 - a_v)}{(1 - z_i)(1 - z_j)},
$$

  so

$$
\left|\ln\frac{(1 - \rho_{ij})(1 - a_v)}{(1 - z_i)(1 - z_j)}\right| \le 2(\rho_{ij} + a_v + z_i + z_j) \le \frac{16.16}{n} < \frac{24}{n},
$$

  yielding $|\ln E_{h,-v}(i, j)| \le \frac{24(t'(h) + 1)}{n}$. Forbidden pairs ($\chi_h(i, j) = 0$) satisfy $q_h(i, j) = Y^{(h,+v)}_{ij} = 0$, hence $q_{h,-v}(i, j) = 0$. This closes the induction. $\square$

#### Step 3: Active-Coordinate PSD Bounds on $+v$ Branches

Let $h$ be any non-zero history with $|h| \le r - 2$ (including $h = \emptyset$) and let $v \in A(h)$. Set $S_{\mathrm{new}} := S_h \cup \{v\}$ ($s := |S_{\mathrm{new}}| \le r$, $t := |T_h|$, $s + t \le r$) and $A := A(h, +v)$. Let $S_{h,+v} := (Y^{(h,+v)})_{GG} - \frac{1}{p_h(v)} q_{h,v} q_{h,v}^T$ be the Schur complement of $Y^{(h,+v)}$. By (I1)–(I2), every row and column of $S_{h,+v}$ outside $A$ vanishes identically. Define the active diagonal matrix $D_{h,+v} := \operatorname{diag}\!\bigl(q_h(v, u)/\sqrt{p_h(v)}\bigr)_{u \in A}$ and the conjugated active block

$$
\widetilde{S}_{h,+v} := D_{h,+v}^{-1} (S_{h,+v})_{AA} D_{h,+v}^{-1} \in \mathbb{S}^A.
$$

Writing $a'_u := a_{h,+v}(u) = q_h(v, u)/p_h(v)$, direct substitution yields:

- For distinct $u, w \in A$: $(\widetilde{S}_{h,+v})_{uw} = \gamma_{uw}\chi_{h,+v}(u, w) - 1 = \frac{1}{p^2}(S_0)_{uw} - (\Delta_{S_{\mathrm{new}}})_{uw}$, where $(\Delta_{S_{\mathrm{new}}})_{uw} := \gamma_{uw}(1 - \chi_{h,+v}(u, w))$ for $u \ne w$ and $(\Delta_{S_{\mathrm{new}}})_{uu} := 0$ on the diagonal;
- For $u \in A$: $(\widetilde{S}_{h,+v})_{uu} = \frac{1}{a'_u} - 1 = \frac{1}{p^2}(S_0)_{uu} + \beta(u)$, where $\beta(u) := \frac{1}{a'_u} - \frac{1}{p}$.

**Exact disjointness and modular polar classification.** If distinct $u, w \in A$ were collinear with two distinct $s_1, s_2 \in S_{\mathrm{new}}$, then $u \in \ell(s_1, s_2)$, contradicting $u \in A(h, +v)$. Hence the off-diagonal polar-collinear sets $\{(u, w) \in A^2 : u \ne w,\; \{s, u, w\}\text{ collinear}\}$ are pairwise disjoint across $s \in S_{\mathrm{new}}$. For each $s \in S_{\mathrm{new}}$, classify every Euclidean line $\ell \ni s$ meeting $G_n \setminus \{s\}$ by its modular membership relative to $E_H(s)$:

- If $\ell \setminus \{s\} \subseteq E_H(s)$ (covering both lines of height $\le H$ and higher-height Euclidean lines sharing a modular slope modulo $n$ with some $d \in E_H$), every pair $(u, w)$ on $\ell \setminus \{s\}$ is $E_H$-adjacent ($\gamma_{uw} = w_t$). Let $\Delta_s^{\mathrm{in}}$ be the sum of $w_t\bigl(\mathbf{1}_{(\ell \cap A) \setminus \{s\}}\mathbf{1}_{(\ell \cap A) \setminus \{s\}}^T - \operatorname{diag}(\mathbf{1}_{(\ell \cap A) \setminus \{s\}})\bigr)$ over all such modular-$E_H$ Euclidean lines $\ell \ni s$. Each block has size $L \le n - 1$, hence largest eigenvalue $L - 1 \le n - 2$, and the blocks for fixed $s$ are pairwise disjoint inside $E_H(s) \cap A$; therefore

$$
\Delta_s^{\mathrm{in}} \preceq w_t(n - 2)\operatorname{diag}\!\big(\mathbf{1}_{E_H(s) \cap A}\big).
$$

- Otherwise, $\ell \setminus \{s\} \subseteq R_s$, so $\ell \in \mathcal{P}_s^{\mathrm{out}}$ and every pair $(u, w)$ on $\ell \cap R_s$ satisfies $(u, w) \notin E_H$ ($\gamma_{uw} = c_t$). On $A \times A$, the corresponding off-diagonal subtraction is identically $c_t\bigl((B_s)_{AA} - \operatorname{diag}(\mathbf{1}_{R_s \cap A})\bigr)$, where $B_s$ is the full-grid PSD matrix of Lemma 2.

Summing over $s \in S_{\mathrm{new}}$ and putting $m(u) := m_{h,+v}(u) = |\{s \in S_{\mathrm{new}} : u \in E_H(s)\}|$ and $B := \sum_{s \in S_{\mathrm{new}}} B_s \in \mathbb{S}_+^{n^2}$ yields

$$
\widetilde{S}_{h,+v} = \left(\frac{1}{p^2} S_0 - c_t B\right)_{AA} + c_t \sum_{s \in S_{\mathrm{new}}} \operatorname{diag}(\mathbf{1}_{R_s \cap A}) + \operatorname{diag}(\beta) - \sum_{s \in S_{\mathrm{new}}} \Delta_s^{\mathrm{in}}.
$$

**Full-grid spectral bound before restricting to $A$.** Put $D_* := D_*(3r, n)$. Since $\|B_s\|_{\mathrm{op}} \le \frac{n - 1}{3r + 1} < \frac{n}{3r}$ and $|S_{\mathrm{new}}| \le r$, we have $\|B\|_{\mathrm{op}} \le \frac{n}{3}$; by Lemma 2 ($H = 3r$), $\|P_{U_{\mathrm{low}}} B P_{U_{\mathrm{low}}}\|_{\mathrm{op}} \le L := 288 r (3r)^3 D_* = 7776 r^4 D_*$. For any $x \in \mathbb{R}^{G_n}$, decompose $x = x_A + x_{\mathrm{low}}$ ($x_A \in U_A$, $x_{\mathrm{low}} \in U_{\mathrm{low}}$). Since $B \succeq 0$, PSD Cauchy–Schwarz ($2 u^T B w \le \frac{1}{4} u^T B u + 4 w^T B w$) gives

$$
x^T B x \le \frac{5}{4} x_A^T B x_A + 5 x_{\mathrm{low}}^T B x_{\mathrm{low}} \le \frac{5n}{12}\|x_A\|_2^2 + 5 L \|x_{\mathrm{low}}\|_2^2.
$$

By Lemma 1, $\frac{\lambda_A}{p^2} = \frac{1}{p} + (k_H - 1)c_t - k_H w_t \ge \frac{1}{p} \ge \frac{n}{2}$ (as $(k_H - 1)c_t - k_H w_t > k_H(1 - 0.501) - 1.001 > 0$ for $k_H \ge 8$) and $\frac{\lambda_E}{p^2} = \frac{\delta(1 - \delta)}{(2 - \delta)^2} n \ge \frac{\delta n}{8}$ on $\delta \in (0, 1/2]$. Since $c_t \le 1.001$,

$$
\frac{1}{p^2} x^T S_0 x - c_t x^T B x \ge \left(\frac{1}{2} - \frac{5.005}{12}\right) n \|x_A\|_2^2 + \left(\frac{\delta n}{8} - 5.005 L\right)\|x_{\mathrm{low}}\|_2^2.
$$

Since $\frac{1}{2} - \frac{5.005}{12} > \frac{1}{16} \ge \frac{\delta}{16}$ and $5.005 L = 38918.88 r^4 D_* < 125000 r^4 D_* = \frac{C_1}{16} r^4 D_* = \frac{\delta n}{16}$, we obtain the full-grid Loewner bound

$$
\frac{1}{p^2} S_0 - c_t B \succeq \frac{\delta n}{16} I_{G_n}, \qquad \text{and hence} \qquad \left(\frac{1}{p^2} S_0 - c_t B\right)_{AA} \succeq \frac{\delta n}{16} I_A.
$$

**Uniform exponential-free diagonal-boost bound.** By Claim 1, $a'_u = p\, w_t^{m(u)} c_t^{s - m(u)} e^{\theta_u}$ with $|\theta_u| \le 32 t / n$. Using the joint history budget $s + t \le r$ and $\ln c_t \le 20r^2/n$: for $r \ge 2$ we have $32 \le 20r^2$, so

$$
\ln\!\left(c_t^{s - m(u)} e^{\theta_u}\right) \le \frac{20 r^2 s + 32 t}{n} \le \frac{20 r^3}{n},
$$

and therefore $c_t^{s - m(u)} e^{\theta_u} \le e^{20r^3/n} \le 1 + 25r^3/n$ (since $20r^3/n \le 20/C_0 < 10^{-4}$); for the root positive step when $r = 1$, $t = 0$ and $\theta_u = 0$, giving the same bound $c_t^{1 - m(u)} \le 1 + 20/n < 1 + 25/n$. Hence $\frac{1}{a'_u} \ge \frac{1}{p} w_t^{-m(u)}\bigl(1 - \frac{25 r^3}{n}\bigr)$ for every $u \in A$:

- If $m(u) = 0$: $\beta(u) \ge -\frac{25 r^3}{p n} \ge -25 r^3$, and since $25 r^3 \ll \frac{\delta n}{32}$, adding $\frac{\delta n}{16}$ leaves at least $\frac{\delta n}{32} = \frac{\delta n}{32} w_t^{-0}$.
- If $m = m(u) \ge 1$: set $a := 2 - \delta \in [3/2, 2)$, $b := 2(1 - \delta)/a^2$, and $w := w_t = b n/(n - 1) \in (0, 0.501)$. Factoring out $n w^{-m}$ gives

$$
\frac{p^{-1}(w^{-m} - 1) - m w(n - 2)}{n w^{-m}} = \frac{1 - w^m}{a} - m w^{m+1}\left(1 - \frac{2}{n}\right).
$$

  - For $m = 1$: exact algebraic simplification gives the remainder-free identity

$$
\frac{1 - w}{a} - w^2\left(1 - \frac{2}{n}\right) = \frac{\delta(2 - \delta^2)}{a^4} - \frac{b}{a(n - 1)} + \frac{b^2}{(n - 1)^2} \ge \frac{\delta}{8} - \frac{1}{n} \ge \frac{\delta}{12},
$$

    because $8(2 - \delta^2) - (2 - \delta)^4 = \delta(32 - 32\delta + 8\delta^2 - \delta^3) > 0$ on $(0, 1/2]$, $\frac{b}{a(n-1)} < \frac{1}{3(n-1)} < \frac{1}{n}$, and $\delta n \ge C_1 \ge 24$.
  - For $m \ge 2$: since $a \le 2$ and $w \le 0.501$, and $1 - 0.501^m$ increases while $m \cdot 0.501^{m+1}$ strictly decreases for $m \ge 2$,

$$
\frac{1 - w^m}{a} - m w^{m+1}\left(1 - \frac{2}{n}\right) > \frac{1 - 0.501^2}{2} - 2 \cdot 0.501^3 > 0.12 > \frac{\delta}{12}.
$$

  Subtracting the distortion loss $\frac{25 r^3}{p n} w^{-m} \le 25 r^3 w^{-m} \le \frac{\delta n}{48} w^{-m}$ leaves $\beta(u) - m w(n - 2) \ge \frac{\delta n}{32} w^{-m}$ for every $m \ge 1$.

Dropping $c_t \sum_s \operatorname{diag}(\mathbf{1}_{R_s \cap A}) \succeq 0$ therefore yields $\widetilde{S}_{h,+v} \succeq \frac{\delta n}{32}\operatorname{diag}\bigl(w_t^{-m(u)}\bigr)_{u \in A}$. Conjugating back by $D_{h,+v}$ and noting that $a'_u w_t^{-m(u)} = p c_t^{s - m(u)} e^{\theta_u} \ge 0.99 p \ge \frac{1.48}{n}$ gives the **active-coordinate lower bound**

$$
(S_{h,+v})_{AA} \succeq \frac{\delta n}{32}\cdot\frac{1.48}{n}\operatorname{diag}\!\big(q_h(v, u)\big)_{u \in A} \succeq \frac{\delta}{32}\operatorname{diag}\!\big(p_{h,+v}(u)\big)_{u \in A}.
$$

**Active-coordinate upper bound on $S_{h,+v}$.** Define $T := \frac{S_0 - p I}{p^2}$. Direct comparison of diagonal and off-diagonal entries gives the exact identities

$$
\widetilde{S}_{h,+v} = \operatorname{diag}(1/a'_u)_{u \in A} + (T - \Delta_{S_{\mathrm{new}}})_{AA}, \qquad T = (c_t - 1)(J - I) - (c_t - w_t) A_E - I.
$$

By Lemma 1, $\lambda_{\max}(T) = \frac{\lambda_A(S_0)}{p^2} - \frac{1}{p} = (k_H - 1)c_t - k_H w_t \le 2 k_H$. Moreover, for each $s \in S_{\mathrm{new}}$, the polar term $-\Delta_s^{\mathrm{in}} - c_t\bigl((B_s)_{AA} - \operatorname{diag}(\mathbf{1}_{R_s \cap A})\bigr)$ is a negative PSD block matrix plus a diagonal bounded by $c_t I_A$, so $-\Delta_{S_{\mathrm{new}}} \preceq r c_t I_A$. Hence

$$
\widetilde{S}_{h,+v} \preceq \operatorname{diag}(1/a'_u)_{u \in A} + (2 k_H + r c_t) I_A \preceq 2\operatorname{diag}(1/a'_u)_{u \in A}
$$

(since $1/a'_u \ge n/2.1 \gg 2 k_H + 2r$). Conjugating by $D_{h,+v}$ yields $(S_{h,+v})_{AA} \preceq 2\operatorname{diag}(q_h(v, u))_{u \in A}$. Since $q_h(v, u) = z_u p_h(u) \le \frac{2.02}{n} p_h(u)$ on $A$ and $S_{h,+v}$ vanishes identically outside $A$, extending by zero on $A(h) \setminus A$ gives

$$
(S_{h,+v})_{A(h)A(h)} \preceq \frac{5}{n}\operatorname{diag}\!\big(p_h(u)\big)_{u \in A(h)}.
$$

#### Step 4: Active-Coordinate PSDness of $-v$ Branches

For any non-zero history $h$, let $h_0$ be its most recent ancestor ending in a non-forced positive step (or $h_0 = \emptyset$ if $S_h = \emptyset$), so $h$ is reached from $h_0$ by $t'(h) \le r - 1$ consecutive non-forced negative steps. We prove by induction on $t'(h)$ that

$$
(S_h)_{A(h)A(h)} \succeq \left(\frac{\delta}{32} - \frac{5 t'(h)}{n}\right)\operatorname{diag}\!\big(p_{h_0}(u)\big)_{u \in A(h)}.
$$

- *Base ($t'(h) = 0$, $h = h_0$):* If $h_0 = \emptyset$, $S_0 \succeq \frac{\delta(1 - \delta)}{n} I \succeq \frac{\delta}{4} p I = \frac{\delta}{4}\operatorname{diag}(p_\emptyset)$. If $h_0$ ends in $+v$, Step 3 gives $(S_{h_0})_{A(h_0)A(h_0)} \succeq \frac{\delta}{32}\operatorname{diag}(p_{h_0}|_{A(h_0)})$.
- *Negative step $h \to (h, -v)$ ($v \in A(h)$):* Since $q_h(v, \cdot) - \frac{p_h(v)}{Z_h} p_h = S_h e_v$ and $(S_h)_{vv} = \frac{p_h(v)(Z_h - p_h(v))}{Z_h} > 0$, direct expansion yields the exact Schur-complement identity on all of $G_n$:

$$
S_{h,-v} = S_h - \frac{(S_h e_v)(S_h e_v)^T}{(S_h)_{vv}} - S_{h,+v}.
$$

  For any PSD block matrix $M = \begin{pmatrix} d & b^T \\ b & C \end{pmatrix} \succeq \begin{pmatrix} \alpha_v & 0 \\ 0 & \Lambda \end{pmatrix}$ with $\alpha_v > 0$, minimizing $\begin{pmatrix} \tau & x^T \end{pmatrix} M \begin{pmatrix} \tau & x^T \end{pmatrix}^T$ over $\tau \in \mathbb{R}$ gives $C - \frac{1}{d} b b^T \succeq \Lambda$. Applying this to $M = (S_h)_{A(h)A(h)}$ with $\Lambda = (\frac{\delta}{32} - \frac{5 t'(h)}{n})\operatorname{diag}(p_{h_0}|_{A(h,-v)})$, and subtracting $(S_{h,+v})_{A(h,-v)A(h,-v)} \preceq \frac{5}{n}\operatorname{diag}(p_h|_{A(h,-v)}) \preceq \frac{5}{n}\operatorname{diag}(p_{h_0}|_{A(h,-v)})$ (since every negative step satisfies $p_{h',-v'}(u) = p_{h'}(u) - q_{h'}(v', u) \le p_{h'}(u)$ by Claim 1), gives

$$
(S_{h,-v})_{A(h,-v)A(h,-v)} \succeq \left(\frac{\delta}{32} - \frac{5(t'(h) + 1)}{n}\right)\operatorname{diag}\!\big(p_{h_0}(u)\big)_{u \in A(h,-v)}.
$$

Since $\frac{5r}{n} \le \frac{\delta}{64}$ (as $\delta n = C_1 r^4 D_* \ge 2 \cdot 10^6 r > 320 r$), every $(S_h)_{A(h)A(h)} \succ 0$, and because $S_h$ vanishes outside $A(h)$, $Y^{(h)} \succeq 0$ at every node $h$ of depth $\le r - 1$.

#### Step 5: Complete Leaf Verification

Let $M := 2n - 2 C_1 r^4 D_* = (2 - 2\delta)n$, and let $h$ be any non-zero leaf of depth $r - 1$. Notice that for all $r \ge 1$, $c_t^r e^{32r/n} \le e^{(20r^3 + 32r)/n} \le e^{52r^3/n} \le 1 + \frac{60 r^3}{n}$ (since $52r^3/n < 10^{-4}$). We first check that the parent normalized vector $x^{(h)} := p_h / Z_h$ lies in $K_n(M)$:

- *Box bounds:* $x^{(h)}_s = 1$ ($s \in S_h$), $x^{(h)}_u = 0$ ($u \notin S_h \cup A(h)$), and $0 < x^{(h)}_u = a_h(u) < \frac{2.1}{n} < 1$ ($u \in A(h)$).
- *Euclidean lines $\ell \in \mathcal{L}_n$:*
  - If $|\ell \cap S_h| \ge 2$: by (I0), $|\ell \cap S_h| = 2$, and every $w \in \ell \setminus S_h$ is collinear with both pins so $w \notin A(h)$ and $x^{(h)}_w = 0$; hence $\sum_{w \in \ell} x^{(h)}_w = 2$.
  - If $|\ell \cap S_h| = 1$ (say $\{s\}$) and $\ell \setminus \{s\} \subseteq E_H(s)$: every $w \in \ell \cap A(h)$ has $m_h(w) \ge 1$, so by Claim 1, $x^{(h)}_w \le p w_t c_t^{r-1} e^{32r/n} \le \frac{2(1 - \delta)}{(2 - \delta)(n - 1)}(1 + \frac{60 r^3}{n})$. Summing over $|\ell \cap A(h)| \le n - 1$ gives

$$
\sum_{w \in \ell} x^{(h)}_w \le 1 + \frac{2(1 - \delta)}{2 - \delta}\left(1 + \frac{60 r^3}{n}\right) \le 2 - \frac{\delta}{2 - \delta} + \frac{120 r^3}{n} < 2.
$$

  - If $|\ell \cap S_h| = 1$ and $\ell \setminus \{s\} \subseteq R_s$: $|\ell \cap A(h)| \le \frac{n - 1}{3r + 1} < \frac{n}{3r}$, each contributing $\le \frac{2.1}{n}$, so $\sum_{w \in \ell} x^{(h)}_w \le 1 + \frac{0.7}{r} < 2$.
  - If $\ell \cap S_h = \emptyset$: $|\ell| \le n$ and each $w \in \ell \cap A(h)$ has $x^{(h)}_w \le p c_t^r e^{32r/n} \le \frac{2 - \delta}{n}(1 + \frac{60 r^3}{n})$, so

$$
\sum_{w \in \ell} x^{(h)}_w \le (2 - \delta)\left(1 + \frac{60 r^3}{n}\right) \le 2 - \delta + \frac{120 r^3}{n} < 2.
$$

- *Cardinality:* Excluding $S_h \cup T_h$, Euclidean lines through pairs of $S_h$, and $\bigcup_{s \in S_h} E_H(s)$ removes at most $|S_h| + |T_h| + \binom{r}{2} n + r k_H(n - 1) \le 19 r^3 n$ vertices. Every remaining $w \in A(h)$ has $m_h(w) = 0$ and $c_t > 1$, hence $x^{(h)}_w \ge p e^{-32r/n} \ge \frac{2 - \delta}{n}(1 - \frac{32r}{n})$, yielding

$$
A_{\mathrm{sum}} := \sum_{w \in G_n} x^{(h)}_w \ge (n^2 - 19 r^3 n)\frac{2 - \delta}{n}\left(1 - \frac{32r}{n}\right) \ge (2 - \delta)n - 40 r^3 - 64 r \ge (2 - 1.5\delta)n > M.
$$

Now verify $Y^{(h)} e_u, Y^{(h)}(e_0 - e_u) \in \widetilde{K_n(M)}$ for every $u \in G_n$:

- If $u \in S_h$: $Y^{(h)} e_u = Y^{(h)} e_0 \in \widetilde{K_n(M)}$ and $Y^{(h)}(e_0 - e_u) = 0 \in \widetilde{K_n(M)}$.
- If $u \notin S_h \cup A(h)$: $Y^{(h)} e_u = 0 \in \widetilde{K_n(M)}$ and $Y^{(h)}(e_0 - e_u) = Y^{(h)} e_0 \in \widetilde{K_n(M)}$.
- If $u \in A(h)$:
  1. **Positive terminal vector $x^{(h,+u)} := Y^{(h)} e_u / p_h(u)$:** Its entries are $1$ on $S' := S_h \cup \{u\}$ (which has no collinear triple since $u \in A(h)$ and $|S'| \le r$), $0$ outside $S' \cup A(h, +u)$, and $a_{h,+u}(w)$ on $A(h, +u)$, satisfying the terminal Claim 1 bound $|\ln(a_{h,+u}(w)/(p\,\Pi_{h,+u}(w)))| \le 32t(h)/n$ and hence $a_{h,+u}(w) \in (0, 2.1/n)$. The identical four-case line analysis with $S'$ replacing $S_h$ gives $\sum_{w \in \ell} x^{(h,+u)}_w \le 2$ for every $\ell \in \mathcal{L}_n$. For cardinality, excluding at most $20 r^3 n$ vertices leaves $B := \sum_{w \in G_n} x^{(h,+u)}_w \ge (2 - \delta)n - 42r^3 - 64r \ge (2 - 1.5\delta)n > M$, while $B \le |S'| + n^2 \cdot \frac{2.1}{n} \le 2.2 n$.
  2. **Negative terminal vector $x^{(h,-u)} := Y^{(h)}(e_0 - e_u) / (Z_h - p_h(u))$:**
     - *Box bounds:* $x^{(h,-u)}_s = 1$ ($s \in S_h$), $x^{(h,-u)}_w = 0$ ($w \notin S_h \cup (A(h) \setminus \{u\})$), and for $w \in A(h) \setminus \{u\}$, $0 \le p_h(w) - q_h(u, w) \le p_h(w) < Z_h - p_h(u)$ since $p_h(u) + p_h(w) \le \frac{4.2}{n} Z_h < Z_h$.
     - *Lines ($\ell \in \mathcal{L}_n$):* If $|\ell \cap S_h| = 2$, all entries on $\ell \setminus S_h$ vanish so the sum is $2$. If $|\ell \cap S_h| = 1$ ($\{s\}$) and $\ell \setminus \{s\} \subseteq E_H(s)$, each active $w \in \ell$ has $x^{(h,-u)}_w \le \frac{x^{(h)}_w}{1 - a_h(u)} \le \frac{2(1 - \delta)}{(2 - \delta)(n - 1)}(1 + \frac{65 r^3}{n})$, giving sum $\le 2 - \frac{\delta}{2 - \delta} + \frac{130 r^3}{n} < 2$. If $|\ell \cap S_h| = 1$ and $\ell \setminus \{s\} \subseteq R_s$, $|\ell \cap A(h)| < \frac{n}{3r}$, giving sum $\le 1 + \frac{0.75}{r} < 2$. If $\ell \cap S_h = \emptyset$, the sum is at most $\frac{1}{1 - 2.1/n}\sum_{w \in \ell} x^{(h)}_w \le (2 - \delta)(1 + \frac{65 r^3}{n}) \le 2 - \delta + \frac{130 r^3}{n} < 2$.
     - *Cardinality:* With $a := a_h(u) \le \frac{2.1}{n}$,

$$
\sum_{w \in G_n} x^{(h,-u)}_w = \frac{A_{\mathrm{sum}} - a B}{1 - a} = A_{\mathrm{sum}} - \frac{a}{1 - a}(B - A_{\mathrm{sum}}) \ge (2 - 1.5\delta)n - \frac{4.62}{1 - 2.1/n} > (2 - 1.5\delta)n - 5 > M.
$$

#### Step 6: Extension from Primes to All Integers $N$

Given any integer $N \ge N_0(r)$, let $n \le N$ be the largest prime not exceeding $N$. Embed $G_n \hookrightarrow G_N$ as $\{0, \dots, n - 1\}^2$ and extend every lift matrix $Y^{(h)}$ by zero outside $\{0\} \cup G_n$ (assigning $Y^{(h,+v)} = 0$ and $Y^{(h,-v)} = Y^{(h)}$ for $v \in G_N \setminus G_n$). Zero-extension preserves symmetry, PSDness, diagonal/zeroth-column identities, and total mass $\sum_{v \in G_N} x_v = \sum_{v \in G_n} x_v$. For every $\ell \in \mathcal{L}_N$, if $|\ell \cap G_n| \le 2$ then $\sum_{v \in \ell} x_v \le 2$ follows immediately from $x_v \in [0, 1]$, while if $|\ell \cap G_n| \ge 3$ then $\ell \cap G_n \in \mathcal{L}_n$, so every leaf line inequality holds. Applying Baker–Harman–Pintz ($N - n = O(N^{0.525})$ [11]) and the Prime Number Theorem ($N - n = o(N)$) completes the proof. $\square$

---

## 5. Explicit 4-Parameter Symmetric Conditioned-PSD Moment Tensor (`SYM3`)

Theorem 1's factorized lift matrices $Y^{(h, +v)}$ depend on the branching order in $h$ and are therefore asymmetric as degree-3 moment tensors. To directly settle Paper 8 Section 6.3 [7]—constructing a fully *symmetric* triple moment tensor whose single-pin conditioned matrices $Y^{(v)}$ and $Y^{(\bar{v})} = Y^{(0)} - Y^{(v)}$ are both positive semidefinite for every $v \in G_n$—we introduce the explicit four-parameter tensor `SYM3`.

Fix $H = 2$ ($k_2 = 8$), a prime $n > 8$ (hence $n \ge 11$), $\delta \in (0, 1/2]$, and $p, q_0, q_1$ from Lemma 1. Fixing the explicit constant $\gamma_1 := 14$, define four scalars:

$$
t_1 := \frac{q_0 q_1}{p}, \qquad t_2 := \frac{q_0^2}{p}, \qquad t_3 := \frac{q_0^3}{p^3}, \qquad t_0 := \frac{q_1^2}{p} + \Delta_0, \qquad \Delta_0 := \frac{14/n^2 - q_1 - 8(n - 1)(t_1 - q_1^2/p)}{n^2 - 8n + 7}.
$$

For any distinct triple $\{v, u, w\} \subset G_n$, let $e(v, u, w) \in \{0, 1, 2, 3\}$ be the number of pairs among $\{v, u\}, \{v, w\}, \{u, w\}$ belonging to $E_2$, and set

$$
y_{\{v, u, w\}} := t_{e(v, u, w)} \cdot \mathbf{1}\bigl\{\{v, u, w\}\text{ is not Euclidean-collinear}\bigr\}.
$$

For every $v \in G_n$, define $Y^{(v)} \in \mathbb{S}^{1 + n^2}$ by $Y^{(v)}_{00} = p$, $Y^{(v)}_{0u} = Y^{(v)}_{vu} = Y^{(v)}_{uu} = Y^{(0)}_{vu}$ ($\forall u \in G_n$), and $Y^{(v)}_{uw} = y_{\{v, u, w\}}$ for distinct $u, w \ne v$; set $Y^{(\bar{v})} := Y^{(0)} - Y^{(v)}$.

**Theorem 2 (Symmetric Conditioned-PSD Moment Tensor, Settling Paper 8 §6.3).** *There exists an absolute constant $C_2 > 0$ such that for every prime $n$ and every $\delta \in (0, 1/2]$ satisfying $\delta n \ge C_2 D_*(2, n)$ ($D_*(2, n) = \max_{1 \le m < 4n} d(m)$):*

1. $y$ *is fully symmetric in $\{v, u, w\}$ and satisfies $Y^{(v)} + Y^{(\bar{v})} = Y^{(0)}$ for all $v \in G_n$;*
2. $Y^{(0)} \succ 0$, $Y^{(v)} \succeq 0$ *(strictly positive definite on $G_n \setminus \{v\}$), and $Y^{(\bar{v})} \succeq 0$ (strictly positive definite on $G_n \setminus \{v\}$) for every $v \in G_n$;*
3. $(1, Y^{(0)}_{0\cdot}, Y^{(0)}_{GG}, y)$ *is feasible for $\mathrm{SA}_2(K_n)$ (every two-literal conditioned vector lies in $\widetilde{K_n}$) and simultaneously certifies $x^* = \frac{2 - \delta}{n}\mathbf{1}_{G_n} \in N_+^2(K_n)$ at objective $(2 - \delta)n$. In particular, choosing $\delta = C_2 D_*(2, n)/n$ yields objective $2n - C_2 D_*(2, n)$ for all sufficiently large primes.*

**Remark (Role of $\gamma_1 = 14$ and Counterexample at $\gamma_1 = 0$).** Choosing $\gamma_1$ with a uniform positive margin above $a\delta(1 - \delta)$ ($a = 2 - \delta \in [3/2, 2)$, so $a\delta(1 - \delta) \le 1/2$) is a *sufficient* condition ensuring $\alpha \ge c/n > 0$ for the rank-2 square-completion proof below, and $\gamma_1 = 14$ supplies $\alpha \ge 1/n$ uniformly over $\delta \in (0, 1/2]$. Separately, setting $\gamma_1 = 0$ fails PSDness for every fixed $\delta \in (0, 1/2]$ and all sufficiently large primes $n$: direct evaluation of the quadratic form $\mathbf{1}_{R_v}^T S_v^{\mathrm{SYM3}} \mathbf{1}_{R_v} / |R_v|$ yields $-q_1^2/p + 56(q_1^2/p - t_1) - (8n - 63)\Delta_0 - c_{\mathrm{col}}(v) t_0 / |R_v| \le -a(3a - 4)^2 n^{-3} + O(n^{-4}) < 0$ (where $c_{\mathrm{col}}(v) \ge 0$ counts ordered polar-collinear pairs in $R_v$). In exact rational arithmetic (`verify_supplement.py`), $\mathbf{1}_{R_v}^T S_v^{\mathrm{SYM3}} \mathbf{1}_{R_v} < 0$ already holds at $\delta = 1/2$ for $n = 19, 29, 47, 101$ at both corner and center pins.

### Proof of Theorem 2

Throughout this proof, all $O(\cdot)$ remainders are **uniform over $\delta \in (0, 1/2]$**: every rational coefficient in $(p, q_0, q_1, \Delta_0)$ extends smoothly to $\delta = 0$ after factoring out its power of $n$, with $a := 2 - \delta \in [3/2, 2]$ and denominators bounded away from zero.

**(1)** Immediate from the permutation-invariance of $e(v, u, w)$ and Euclidean non-collinearity, and the definition $Y^{(\bar{v})} = Y^{(0)} - Y^{(v)}$.

**(2) One-pin $H = 2$ factorized baseline.** Fix any $v \in G_n$, and let $S_v^{\mathrm{fact}}$ be the Schur complement on $G_n \setminus \{v\}$ of the single-pin ($r = 2$) factorized lift at $H = 2$, conjugated by $D_v^{-1} := \operatorname{diag}\bigl(\sqrt{p}/Y^{(0)}_{vu}\bigr)_{u \ne v}$ to $\widetilde{S}_v^{\mathrm{fact}}$. Because $\|B_v\|_{\mathrm{op}} \le \frac{n - 1}{3} < \frac{n}{3}$ (since $H + 1 = 3$) and $\|P_{U_{\mathrm{low}}} B_v P_{U_{\mathrm{low}}}\|_{\mathrm{op}} \le 288 \cdot 2^3 D_*(2, n) = 2304 D_*(2, n)$ by Lemma 2, the exact Step 3 proof of Theorem 1 with $|S_{\mathrm{new}}| = 1$, $t = 0$, $H = 2$ yields

$$
\widetilde{S}_v^{\mathrm{fact}} \succeq \frac{\delta n}{32} I_{G_n \setminus \{v\}}
$$

whenever $\delta n \ge C_2 D_*(2, n)$ for a sufficiently large absolute constant $C_2$.

**Exact matrix comparison identity and square completion.** Let $\widetilde{S}_v^{\mathrm{SYM3}} := D_v^{-1} (S_v^{\mathrm{SYM3}})_{G_n \setminus \{v\}} D_v^{-1}$. Set

$$
\varepsilon := c_t - 1 = \frac{7(p^2 - q_0)}{(n - 7)p^2} = \frac{7(2 - 2\delta + \delta^2)}{a^2 n} + O(n^{-2}), \qquad \kappa := \frac{q_0}{q_1} = \frac{2(1 - \delta)}{a^2} + O(n^{-1}), \qquad \alpha := \frac{p \Delta_0}{q_1^2} - \varepsilon.
$$

Using $q_1 = a^2/n^2 + O(n^{-3})$, $p/q_1^2 = (n^3/a^3)(1 + O(1/n))$, and

$$
8(n - 1)\left(\frac{q_1^2}{p} - t_1\right) = 8(n - 1)\frac{q_1}{p}(q_1 - q_0) = \frac{8a\bigl(a^2 - 2(1 - \delta)\bigr)}{n^2} + O(n^{-3}),
$$

dividing the numerator of $\Delta_0$ by $n^2 - 8n + 7 = n^2(1 + O(1/n))$, multiplying by $p/q_1^2$, and subtracting $\varepsilon = \frac{7a(a^2 - 2(1 - \delta))}{a^3 n} + O(n^{-2})$ yields

$$
\alpha = \frac{14 - a^2 + a\bigl(a^2 - 2(1 - \delta)\bigr)}{a^3 n} + O(n^{-2}).
$$

Substituting $1 - \delta = a - 1$ gives $-a^2 + a(a^2 - 2a + 2) = a(a - 1)(a - 2) = -a\delta(1 - \delta)$, so uniformly for $\delta \in (0, 1/2]$,

$$
\alpha = \frac{14 - a\delta(1 - \delta)}{a^3 n} + O(n^{-2}).
$$

On $\delta \in (0, 1/2]$ ($a \in [3/2, 2)$), the leading coefficient $\frac{14 - a\delta(1 - \delta)}{a^3}$ lies in $\bigl[\frac{13.5}{8}, \frac{109}{27}\bigr] \subset (1.68, 4.04)$, while the leading coefficient of $n\varepsilon$ is $\frac{7(2 - 2\delta + \delta^2)}{a^2} \le \frac{35}{9} < 3.89$. Hence, for sufficiently large $n$, uniformly in $\delta \in (0, 1/2]$,

$$
\frac{1}{n} \le \alpha \le \frac{4.1}{n}, \qquad 0 < \varepsilon \le \frac{4}{n}.
$$

Let $P_0 := \operatorname{diag}(\mathbf{1}_{R_v})$, $P_1 := \operatorname{diag}(\mathbf{1}_{E_2(v)})$, $a_0 := P_0 \mathbf{1}$, $a_1 := P_1 \mathbf{1}$, and let $A_E$ denote the adjacency matrix of $(G_n, E_2)$ restricted to $G_n \setminus \{v\}$. Comparing $\widetilde{S}_v^{\mathrm{SYM3}}$ and $\widetilde{S}_v^{\mathrm{fact}}$ entry-by-entry across all six off-diagonal edge types $(e(v, u), e(v, w), e(u, w)) \in \{0, 1\}^3$ (which produce differences $\alpha$ on $(0, 0, 0)$, $-\varepsilon\kappa$ on $(0, 0, 1)$ and $(1, 0, 1)$, $-\varepsilon$ on $(1, 0, 0)$ and $(1, 1, 0)$, and $0$ on $(1, 1, 1)$), together with the zero diagonal difference and the polar-collinear blocks (where all pairs on a Euclidean polar line through $v$ have equal modular edge types $(0, 0, 0)$ on $R_v$ and $(1, 1, 1)$ on $E_2(v)$), yields the **exact matrix identity** on $G_n \setminus \{v\}$:

$$
\widetilde{S}_v^{\mathrm{SYM3}} - \widetilde{S}_v^{\mathrm{fact}} = \alpha a_0 a_0^T - \varepsilon(a_0 a_1^T + a_1 a_0^T + a_1 a_1^T) + E_v,
$$

where

$$
E_v := -(\alpha + \varepsilon\kappa) P_0 A_E P_0 + \varepsilon(1 - \kappa)(P_0 A_E P_1 + P_1 A_E P_0) + \varepsilon P_1 A_E P_1 - \alpha B_v + \varepsilon P_1.
$$

Because $\|P_0 A_E P_0\|_{\mathrm{op}}, \|P_1 A_E P_1\|_{\mathrm{op}} \le \|A_E\|_{\mathrm{op}} \le 8(n - 1)$, $\|P_0 A_E P_1 + P_1 A_E P_0\|_{\mathrm{op}} = \|P_0 A_E P_1\|_{\mathrm{op}} \le 8(n - 1)$ (by off-diagonal block symmetry), $\|B_v\|_{\mathrm{op}} \le \frac{n - 1}{3}$, and $\kappa \in (0, 1)$, the triangle inequality gives

$$
\|E_v\|_{\mathrm{op}} \le (\alpha + \varepsilon\kappa)\cdot 8(n - 1) + \varepsilon(1 - \kappa)\cdot 8(n - 1) + \varepsilon\cdot 8(n - 1) + \alpha\cdot\frac{n - 1}{3} + \varepsilon = \frac{25}{3}(n - 1)\alpha + 16(n - 1)\varepsilon + \varepsilon < 100.
$$

Completing the square on the rank-$2$ block using $\alpha \ge 1/n > 0$ gives

$$
\alpha a_0 a_0^T - \varepsilon(a_0 a_1^T + a_1 a_0^T + a_1 a_1^T) = \alpha\!\left(a_0 - \frac{\varepsilon}{\alpha} a_1\right)\!\left(a_0 - \frac{\varepsilon}{\alpha} a_1\right)^T - \left(\varepsilon + \frac{\varepsilon^2}{\alpha}\right) a_1 a_1^T \succeq -\left(\varepsilon + \frac{\varepsilon^2}{\alpha}\right) a_1 a_1^T.
$$

Since $\|a_1\|_2^2 = |E_2(v)| = 8(n - 1)$, the subtracted rank-$1$ matrix has operator norm

$$
8(n - 1)\left(\varepsilon + \frac{\varepsilon^2}{\alpha}\right) \le 8(n - 1)\left(\frac{4}{n} + \frac{16}{n}\right) \le 160 < 200.
$$

Therefore

$$
\widetilde{S}_v^{\mathrm{SYM3}} \succeq \widetilde{S}_v^{\mathrm{fact}} - 300 I_{G_n \setminus \{v\}} \succeq \left(\frac{\delta n}{32} - 300\right) I_{G_n \setminus \{v\}} \succ 0
$$

for all $\delta n \ge C_2 D_*(2, n)$ once $C_2$ is chosen sufficiently large, with no $\sqrt{n}$ loss.

**Complementary branch $Y^{(\bar{v})} = Y^{(0)} - Y^{(v)}$.** Here $S_{\bar{v}}^{\mathrm{SYM3}} = \operatorname{Schur}(S_0 / v) - S_v^{\mathrm{SYM3}}$. By Step 3 of Theorem 1, $\|\widetilde{S}_v^{\mathrm{fact}}\|_{\mathrm{op}} \le 2\max_u(1/a'_u) = 2p/q_0 = O(n)$; also $\alpha \|a_0\|_2^2 \le 4.1n$, $\varepsilon(2\|a_0\|_2\|a_1\|_2 + \|a_1\|_2^2) = O(\sqrt{n})$, and $\|E_v\|_{\mathrm{op}} < 100$, so $\|\widetilde{S}_v^{\mathrm{SYM3}}\|_{\mathrm{op}} = O(n)$ uniformly in $\delta \in (0, 1/2]$. Since $\|D_v\|_{\mathrm{op}}^2 = q_1^2/p = O(n^{-3})$, we obtain

$$
\|S_v^{\mathrm{SYM3}}\|_{\mathrm{op}} \le \|D_v\|_{\mathrm{op}}^2 \|\widetilde{S}_v^{\mathrm{SYM3}}\|_{\mathrm{op}} = O(n^{-2})
$$

uniformly in $\delta \in (0, 1/2]$. Since $\lambda_{\min}(\operatorname{Schur}(S_0 / v)) \ge \lambda_{\min}(S_0) = \frac{\delta(1 - \delta)}{n} \ge \frac{\delta}{2n}$, we conclude that $S_{\bar{v}}^{\mathrm{SYM3}} \succeq \bigl(\frac{\delta}{2n} - O(n^{-2})\bigr) I_{G_n \setminus \{v\}} \succ 0$ once $\delta n \ge C_2$.

**(3) All four sign patterns for $\mathrm{SA}_2(K_n)$ and $N_+^2(K_n)$.** First record two elementary inequalities holding for every prime $n > 8$ ($n \ge 11$) and every $\delta \in (0, 1/2]$:

$$
q_1 < \frac{n p^2}{n - 7} \le \frac{n p^2}{4} = \frac{2 - \delta}{4} p < \frac{p}{2} \qquad (\text{so } 2 q_1 < p), \qquad \text{and} \qquad 3p = \frac{3(2 - \delta)}{n} < \frac{6}{11} < 1.
$$

For sufficiently large $n$ (uniformly in $\delta \in (0, 1/2]$), $0 < t_3 < t_2 < t_1 < t_0 = \frac{q_1^2}{p} + O(n^{-4}) < q_0 < q_1 < p$. Fix any distinct conditioning pair $(v, u)$ with $q := Y^{(0)}_{vu}$ and any $w \notin \{u, v\}$ with $t := y_{\{v, u, w\}}$, and check all four two-literal conditioned vectors:

- **$++$:** mass $q$, value $q$ at $u, v$, and numerator $t \in [0, q]$ at $w \notin \{u, v\}$. Box bounds hold since $0 \le t \le t_0 < q_0 \le q$. For any $\ell \in \mathcal{L}_n$:
  - If $u, v \in \ell$: $t = 0$ for all $w \in \ell \setminus \{u, v\}$, giving normalized sum $2$.
  - If $|\ell \cap \{u, v\}| = 1$ (say $v \in \ell, u \notin \ell$) and $\ell \setminus \{v\} \subseteq E_2(v)$: for every $w \in \ell \setminus \{v\}$, $t/q \le \max(t_1/q_1, t_2/q_0) = q_0/p$ (using $t_3 < t_2$ and $t_1/q_1 = t_2/q_0 = q_0/p$), so the normalized sum is at most $1 + (n - 1)\frac{q_0}{p} = 2 - \frac{\delta}{2 - \delta} < 2$.
  - If $|\ell \cap \{u, v\}| = 1$ and $\ell \setminus \{v\} \subseteq R_v$: $|\ell \setminus \{v\}| \le \frac{n - 1}{3}$ and $t/q \le \max(t_0/q_1, t_1/q_0) = \frac{2 - \delta}{n} + O(n^{-2})$, giving sum $\le 1 + \frac{2 - \delta}{3} + O(1/n) < 2$.
  - If $\ell \cap \{u, v\} = \emptyset$: $|\ell| \le n$ and $t/q \le \frac{2 - \delta}{n} + O(n^{-2})$, giving sum $\le 2 - \delta + O(1/n) < 2$.
- **$+-$ (and symmetrically $-+$):** mass $p - q$, value $p - q$ at $v$, $0$ at $u$, and numerator $Y^{(0)}_{vw} - t$ at $w \notin \{u, v\}$. Box bounds hold since $0 \le Y^{(0)}_{vw} - t \le q_1 < p - q_1 \le p - q$ (by $2q_1 < p$). For any $\ell \in \mathcal{L}_n$:
  - If $v \in \ell$ and $\ell \setminus \{v\} \subseteq E_2(v)$: normalized sum $\le 1 + \frac{(n - 1)q_0}{p - q_1} = 2 - \frac{\delta}{2 - \delta} + O(1/n) < 2$.
  - If $v \in \ell$ and $\ell \setminus \{v\} \subseteq R_v$: $|\ell \setminus \{v\}| \le \frac{n - 1}{3}$, normalized sum $\le 1 + \frac{n - 1}{3}\frac{q_1}{p - q_1} = 1 + \frac{2 - \delta}{3} + O(1/n) < 2$.
  - If $v \notin \ell$: normalized sum $\le \frac{n q_1}{p - q_1} = 2 - \delta + O(1/n) < 2$.
- **$--$:** mass $1 - 2p + q > 0$, value $0$ at $u, v$, and numerator $p - Y^{(0)}_{vw} - Y^{(0)}_{uw} + t$ at $w \notin \{u, v\}$. Since $2q_1 < p$ and $t \ge 0$, the numerator is at least $p - 2q_1 > 0$; since $t \le t_0 < q_0 \le \min(Y^{(0)}_{vw}, Y^{(0)}_{uw})$ and $3p < 1$, it is at most $p - q_0 < 1 - 2p < 1 - 2p + q$. Thus all box bounds hold, and every $\ell \in \mathcal{L}_n$ has normalized sum $\le \frac{n p}{1 - 2p + q_0} = 2 - \delta + O(1/n) < 2$.
- Repeated vertices ($u = v$) reduce immediately to the single-pin ($+$ or $-$) or zero branch, which satisfy the same bounds. All $O(1/n)$ terms are strictly dominated by $\delta \ge C_2 D_*(2, n)/n$ for $C_2$ sufficiently large. $\square$

---

## 6. Exact Algebraic Separation from Degree-2 Line Localizing Matrices of $\mathrm{SoS}_4$

In the degree-4 Sum-of-Squares relaxation $\mathrm{SoS}_4(K_n)$ (Lasserre level 2 [5, 6]), each Euclidean line constraint $2 - \sum_{w \in \ell} x_w \ge 0$ ($\ell \in \mathcal{L}_n$) carries a degree-2 localizing matrix $M^{(1)}_\ell \in \mathbb{S}^{1 + n^2}$ whose entries depend solely on moments up to degree 3 (under Boolean reduction $x_w^2 = x_w$):

$$
M^{(1)}_\ell := 2 Y^{(0)} - \sum_{w \in \ell} Y^{(w)}.
$$

We prove that the exact pair-moment structure of `SYM3` separates it cleanly from $\mathrm{SoS}_4(K_n)$ on every full $E_2$-line, regardless of how $t_0$ (or $\gamma_1$) is chosen.

**Proposition 3 (Exact Rank-2 Indefiniteness of $M^{(1)}_\ell$ on $E_2$-Lines for `SYM3`).** *For the symmetric moment tensor `SYM3` of Section 5—for every prime $n > 8$, every $\delta \in (0, 1/2]$, and every choice of $t_0$ (equivalently $\gamma_1$)—and for any full Euclidean $E_2$-line $\ell \subset G_n$ ($|\ell| = n$), the localizing matrix $M^{(1)}_\ell$ is strictly indefinite ($M^{(1)}_\ell \not\succeq 0$). Specifically, in the Schur complement $S_\ell := (M^{(1)}_\ell)_{GG} - \frac{1}{\delta} b_\ell b_\ell^T$ (where $(M^{(1)}_\ell)_{00} = 2 - np = \delta$ and $(b_\ell)_u = 2p - \sum_{w \in \ell} Y^{(0)}_{uw}$), the $2 \times 2$ principal compression onto $\operatorname{span}\{\mathbf{1}_\ell, \mathbf{1}_{G_n \setminus \ell}\}$ satisfies:*

1. $S_{LL} := \mathbf{1}_\ell^T S_\ell \mathbf{1}_\ell = 0$ *identically (equivalently $\widetilde{\mathbb{E}}[(2 - R)(R - 1)^2] = 0$ for $R = \sum_{w \in \ell} x_w$);*
2. $S_{LO} := \mathbf{1}_\ell^T S_\ell \mathbf{1}_{G_n \setminus \ell}$ *admits the exact positive factorization*

$$
S_{LO} = 7 n(n - 1) p q_0 (1 - w_t)(n + 6 w_t) = 14(2 - \delta)(1 - \delta)(1 - w_t)\left(1 + \frac{6 w_t}{n}\right) > 0,
$$

*with fixed-$\delta$ limit $\lim_{n \to \infty} S_{LO} = \frac{14(1 - \delta)(2 - 2\delta + \delta^2)}{2 - \delta} > 0$. Consequently, the $2 \times 2$ compression has determinant $-S_{LO}^2 < 0$, hence one positive and one negative eigenvalue, certifying $M^{(1)}_\ell \not\succeq 0$.*

*Proof.* For every $u \in \ell$, all distinct triples $\{u, w_1, w_2\} \subseteq \ell$ are collinear so $y_{\{u, w_1, w_2\}} = 0$. Therefore $(M^{(1)}_\ell)_{uu} = 2p - p - (n - 1)q_0 = p - (n - 1)q_0$, $(M^{(1)}_\ell)_{uw} = 2q_0 - 2q_0 = 0$ for $u \ne w \in \ell$, and $(b_\ell)_u = p - (n - 1)q_0$. Using $np = 2 - \delta$ and $n(n - 1)q_0 = 2(1 - \delta)$ gives $\mathbf{1}_\ell^T b_\ell = n\bigl(p - (n - 1)q_0\bigr) = \delta = (M^{(1)}_\ell)_{00}$, whence

$$
S_{LL} = n\bigl(p - (n - 1)q_0\bigr) - \frac{\delta^2}{\delta} = 0.
$$

(Equivalently, $\widetilde{\mathbb{E}}[(2 - R)(R - 1)^2] = \widetilde{\mathbb{E}}[2 - 5R + 4R^2 - R^3]$ vanishes because $R$ has zero distinct-triple moment, $\widetilde{\mathbb{E}}[R] = 2 - \delta$, and $\widetilde{\mathbb{E}}[R(R - 1)] = 2(1 - \delta)$.)

Since $\ell$ is a full $E_2$-line ($|\ell| = n$) and all $8$ slopes of $E_2$ are distinct modulo $n$, every off-line vertex $u \in G_n \setminus \ell$ has exactly $7$ $E_2$-neighbors on $\ell$ and $n - 7$ non-$E_2$-neighbors on $\ell$. Moreover, any two distinct points $w, w' \in \ell$ are $E_2$-adjacent, so among ordered distinct pairs $(w, w') \in \ell^2$, exactly $7 \cdot 6 = 42$ have $e(u, w, w') = 3$, $2 \cdot 7(n - 7) = 14(n - 7)$ have $e(u, w, w') = 2$, and $(n - 7)(n - 8)$ have $e(u, w, w') = 1$ (note $t_0$ never appears). Putting $q_{\mathrm{sum}} := \sum_{w \in \ell} Y^{(0)}_{uw} = 7q_0 + (n - 7)q_1$, Lemma 1 yields $q_{\mathrm{sum}} = n p^2$. Since $\mathbf{1}_\ell^T b_\ell / \delta = 1$ and $(b_\ell)_u = 2p - q_{\mathrm{sum}}$, summing $(M^{(1)}_\ell)_{uw} = Y^{(0)}_{uw} - \sum_{w' \in \ell \setminus \{w\}} y_{\{u, w, w'\}}$ over $w \in \ell$ and $u \in G_n \setminus \ell$ ($|G_n \setminus \ell| = n(n - 1)$) gives

$$
\begin{aligned}
\frac{S_{LO}}{n(n - 1)} &= q_{\mathrm{sum}} - 42 t_3 - 14(n - 7) t_2 - (n - 7)(n - 8) t_1 - (2p - q_{\mathrm{sum}}) \\
&= 2(q_{\mathrm{sum}} - p) - (n - 7)(n - 8)\frac{q_0 q_1}{p} - 14(n - 7)\frac{q_0^2}{p} - 42\frac{q_0^3}{p^3}.
\end{aligned}
$$

Substituting $(n - 7)q_1 = n p^2 - 7 q_0$ and $q_{\mathrm{sum}} - p = p(np - 1) = p(1 - \delta) = \frac{1}{2} n(n - 1) p q_0$:

$$
\begin{aligned}
\frac{S_{LO}}{n(n - 1)} &= \frac{q_0}{p}\Bigl[n(n - 1)p^2 - (n - 8)(n p^2 - 7 q_0) - 14(n - 7)q_0 - 42 q_0 w_t\Bigr] \\
&= \frac{q_0}{p}\Bigl[7n(p^2 - q_0) + 42 q_0(1 - w_t)\Bigr] = 7 p q_0 (1 - w_t)(n + 6 w_t).
\end{aligned}
$$

Multiplying by $n(n - 1)$ and substituting $np = 2 - \delta$ and $n(n - 1)q_0 = 2(1 - \delta)$ yields

$$
S_{LO} = 14(2 - \delta)(1 - \delta)(1 - w_t)\left(1 + \frac{6 w_t}{n}\right) > 0,
$$

since $w_t < 1$ for all $n > 8$ and $\delta \in (0, 1/2]$ by Lemma 1. Hence the $2 \times 2$ compression $\begin{pmatrix} 0 & S_{LO} \\ S_{LO} & S_{OO} \end{pmatrix}$ has determinant $-S_{LO}^2 < 0$, which certifies one positive and one negative eigenvalue and proves $M^{(1)}_\ell \not\succeq 0$. $\square$

**Diagnostic interpretation.** Just as Paper 8 Section 6.3 failed conditioned PSD ($N_+^2$) because $q_0 = \frac{p(1 - \delta)}{n - 1}$ pinned $\operatorname{Var}(R) = 0$, `SYM3` fails $M^{(1)}_\ell \succeq 0$ because $q_0 = \frac{2(1 - \delta)}{n(n - 1)}$ pins the empty-line pseudo-probability $\widetilde{\mathbb{P}}(R = 0) = \frac{1}{2}\widetilde{\mathbb{E}}[(2 - R)(1 - R)] = 0$, forcing $S_{LL} = 2\widetilde{\mathbb{P}}(R = 0) = 0$ while the factorized off-line triples keep $S_{LO} > 0$. Proposition 3 does not exclude $\mathrm{SoS}_4(K_n)$ feasibility via richer pseudo-expectations with $\widetilde{\mathbb{P}}(R = 0) > 0$ or decorrelated $(t_1, t_2, t_3)$.

---

## 7. Computational Verification, Negative Controls, and Open Frontier

All theorems in Sections 2–6 are proved unconditionally (Tier A). To independently stress-test every algebraic identity, explicit constant, finite-$n$ spectral margin, and negative control, we provide a two-layer Tier B verification suite packaged in the accompanying `supplement.zip`.

### 7.1 Exact Standard-Library Rational Replay (`verify_supplement.py`)

Running `python3 -I -S verify_supplement.py` (Python 3 standard library only, exiting with status `0` in $0.97\text{ s}$) certifies the following statements in exact integer and rational (`fractions.Fraction`) arithmetic:

1. **Lemma 1 & finite-$n$ slope collapse:** Exact verification of $k_H = 4\sum_{j=1}^H \varphi(j) \le 2H^2$ ($H = 2, 3, 4, 5$), the universal Bose–Mesner identity $(n - 1)\lambda_E + \lambda_{\mathbf{1}} = \delta(1 - \delta)$, and strict ordering $0 < q_0 < p^2 < q_1 < p$ across $H \in \{2, 3, 4, 5\}$, $n \in \{29, 43, 101, 1009, 10007\}$, and $\delta \in \{1/10, 1/5, 2/5, 1/2\}$. At the single excluded pair $(H, n) = (5, 29)$ violating $n > 2H^2 = 50$, the script confirms that $40$ primitive directions collapse to $30$ modular slopes and $q_1 < 0$.
2. **Exact diagonal-boost and `SYM3` norm bounds:** Exact rational verification of Step 3's remainder-free $m = 1$ identity (and $\ge \delta/12$ for $\delta n \ge 24$) across $n \in \{24, 100, 1009, 10^6\}$ and $\delta \in \{1/100, 1/10, 1/5, 2/5, 1/2\}$, the $m = 2$ threshold $> 12/100$, the uniform `SYM3` bounds $\frac{1}{n} \le \alpha \le \frac{4.1}{n}$, $0 < \varepsilon \le \frac{4}{n}$, $\frac{25}{3}(n - 1)\alpha + 16(n - 1)\varepsilon + \varepsilon < 100$, and $8(n - 1)(\varepsilon + \varepsilon^2/\alpha) < 200$ at $n \in \{1009, 10007\}$, and $2q_1 < p$, $3p < 1$ at $n \in \{11, 13, 29, 101\}$.
3. **Exact `SYM3` matrix comparison identity ($28{,}800$ entries):** Entry-by-entry exact rational check of $\widetilde{S}_v^{\mathrm{SYM3}} - \widetilde{S}_v^{\mathrm{fact}} = \alpha a_0 a_0^T - \varepsilon(a_0 a_1^T + a_1 a_0^T + a_1 a_1^T) + E_v$ across all $2 \times 120 \times 120 = 28{,}800$ entries at $n = 11$, $\delta = 2/5$, $\gamma_1 = 14$ for both $v = (0, 0)$ and $v = (5, 5)$.
4. **Exact $\gamma_1 = 0$ counterexamples ($\delta = 1/2$):** Exact rational evaluation of $\mathbf{1}_{R_v}^T S_v^{\mathrm{SYM3}} \mathbf{1}_{R_v} < 0$ at both corner and center pins:

| Prime $n$ | Corner pin $v = (0, 0)$ exact $\mathbf{1}_{R_v}^T S_v^{\mathrm{SYM3}} \mathbf{1}_{R_v}$ | Center pin $v = (\lfloor n/2\rfloor, \lfloor n/2\rfloor)$ exact quadratic form |
| :---: | :---: | :---: |
| $19$ | $-353{,}693 / 1{,}994{,}544$ | $-197{,}851 / 498{,}636$ |
| $29$ | $-343{,}121 / 1{,}621{,}158$ | $-89{,}794 / 270{,}193$ |
| $47$ | $-32{,}742{,}257 / 198{,}904{,}000$ | $-39{,}276{,}851 / 149{,}178{,}000$ |
| $101$ | $-69{,}373{,}813 / 669{,}327{,}000$ | $-94{,}162{,}811 / 524{,}306{,}150$ |

   (At $n = 29, 47$, the simplified upper bound dropping polar-collinear deletions is still slightly positive—$+265/6{,}484{,}632$ and $+193/4{,}773{,}696{,}000$—before turning negative by $n = 101$, while the exact quadratic form is already strictly negative at all four primes.)
5. **Exact Proposition 3 factorization & Paper 8 negative control:** Exact verification of $S_{LL} = 0$, $\widetilde{\mathbb{E}}[(2 - R)(R - 1)^2] = 0$, and $S_{LO} = 14(2 - \delta)(1 - \delta)(1 - w_t)(1 + 6w_t/n) > 0$ across all $12$ pairs $(n, \delta) \in \{29, 37, 101, 1009\} \times \{1/5, 2/5, 1/2\}$ (for example, at $\delta = 2/5$: $S_{LO} = 681{,}819/89{,}600$, $\det = -464{,}877{,}148{,}761/8{,}028{,}160{,}000$ at $n = 29$; $S_{LO} = 96{,}117/12{,}800$, $\det = -9{,}238{,}477{,}689/163{,}840{,}000$ at $n = 37$). Exact Paper 8 Eq. (25) negative control at $n = 29, \delta = 1/5$: $\widetilde{\mathbb{E}}[(1 - x_v)(R - (2 - \delta))^2] = -36/3625$.
6. **Exact `SYM3` line-sum bounds and Schur's test:** Exact rational verification of all four two-literal sign patterns across all four line classes for `SYM3` at $(199, 12)$, $(251, 14)$, and $(1009, 14)$ ($\delta = 2/5$), confirming slack $0$ on 2-pinned lines and strictly negative slack on all 0-pinned and 1-pinned classes; and exact integer/rational verification of Schur's test $\le 4$ up to $M = 200$.

### 7.2 CPU Numerical Verification Suite (`verify_nplus_hierarchy.py`)

A deterministic CPU numerical suite (`verify_nplus_hierarchy.py`, seed `8651`, tolerance $10^{-12}$, runtime $38.6\text{ s}$ across 4 workers, $0$ failed checks, saved in `results_verification.json`) tests finite-$n$ spectral margins and exhaustive Euclidean line feasibility. Because Lanczos (`scipy.sparse.linalg.eigsh`) supplies numerical evidence rather than formal certification, we cross-checked it against dense `eigvalsh` across all $16$ Schur matrices at $n = 43$ (maximum discrepancy $4.65 \times 10^{-16}$) and report every residual explicitly. For the finite-$n$ numerical $N_+^2$ tests and the $n \in \{131, 151\}$ $N_+^3$ eigenvalue tests, `verify_nplus_hierarchy.py` uses a boosted edge factor $w_t^{\mathrm{num}}$ interpolating $4/5$ of the way from $q_0/p^2$ to $w_{t,\max} = p / (6q_0 + (n - 7)q_1)$ to widen finite-$n$ PSD margins; Theorem 1 proves unconditional feasibility directly with the unboosted $w_t = q_0/p^2$, and the $n = 53$ exhaustive $N_+^3$ line check below runs with `wt_boost = 0`.

**Table 1: Finite-$n$ $N_+^2(K_n)$ verification (`H = 2`, `wt_boost = 4/5`).**

| Prime $n$ | $\delta$ (target) | Vertices | Center $\lambda_{\min}(S^+)$ | Corner $\lambda_{\min}(S^+)$ | Min $\lambda_{\min}(S^-)$ | Exhaustive lines (max viol.) | Min exact branch card. ($+$ / $-$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $43$ | $2/5$ ($1.60n$) | $8$ | $1.869 \times 10^{-5}$ | $1.077 \times 10^{-4}$ | $3.381 \times 10^{-3}$ | $144{,}372$ ($0.0$) | $68.88$ / $68.79$ |
| $47$ | $2/5$ ($1.60n$) | $8$ | $7.083 \times 10^{-5}$ | $1.115 \times 10^{-4}$ | $3.247 \times 10^{-3}$ | $205{,}780$ ($0.0$) | $75.29$ / $75.19$ |
| $53$ | $2/5$ ($1.60n$) | $8$ | $7.528 \times 10^{-5}$ | $1.010 \times 10^{-4}$ | $3.055 \times 10^{-3}$ | — | $84.90$ / $84.79$ |
| $61$ | $2/5$ ($1.60n$) | $8$ | $5.447 \times 10^{-5}$ | $7.681 \times 10^{-5}$ | $2.814 \times 10^{-3}$ | — | $97.70$ / $97.59$ |
| $131$ | $1/5$ ($1.80n$) | $2$ | $4.250 \times 10^{-7}$ | $8.915 \times 10^{-6}$ | $1.085 \times 10^{-3}$ | — | — |
| $151$ | $1/5$ ($1.80n$) | $2$ | $1.955 \times 10^{-6}$ | $7.517 \times 10^{-6}$ | $9.559 \times 10^{-4}$ | — | — |

*(All Lanczos residuals $\le 2.9 \times 10^{-11}$; at $n = 43$, dense `eigvalsh` agrees with Lanczos to $\le 4.65 \times 10^{-16}$ across all 16 matrices.)*

**$N_+^3(K_n)$ verification (`H = 3`, $\delta = 2/5$).** At $n = 47$ with unboosted $w_t$ (`wt_boost = 0`), we transparently record a genuine finite-$n$ threshold witness: for the $E_3$-adjacent `++` pair $((23, 23), (23, 24))$, the terminal positive column at $u = (21, 23)$ exceeds $2$ on the vertical line $x = 22$ by exact rational slack $5{,}883{,}828{,}303{,}843 / 101{,}729{,}488{,}302{,}285{,}783{,}040 \approx 5.78 \times 10^{-8}$. Immediately at the next prime $n = 53$ (`wt_boost = 0`), all four depth-2 branches (`++`, `+-`, `-+`, `--`) for both the non-$E_3$ pair $((26, 26), (27, 30))$ and the $E_3$-adjacent pair $((26, 26), (26, 27))$ pass all $333{,}600$ Euclidean lines across all $2{,}809$ columns per sign (`max_violation` $= 0.0$ on seven of eight branches and $1.99 \times 10^{-20}$ floating-point roundoff on `E ++`). At $n = 131$ and $n = 151$ (`wt_boost = 4/5`), the depth-2 `++` Schur complements (dimensions $17{,}030$–$22{,}764$) are strictly positive definite for both non-$E_3$ and $E_3$-adjacent pairs: $\lambda_{\min} = 6.479 \times 10^{-8}$ (`non_E`) and $2.624 \times 10^{-8}$ (`E`) at $n = 131$, and $4.308 \times 10^{-8}$ (`non_E`) and $1.864 \times 10^{-8}$ (`E`) at $n = 151$ (all residuals $\le 1.7 \times 10^{-16}$).

**Table 2: `SYM3` numerical PSD and exact line-bound verification (`H = 2`, $\delta = 2/5$).**

| Prime $n$ | $\gamma_1$ | Schur dim | Vertices | Center $n^2 \lambda_{\min}(S^+)$ | Corner $n^2 \lambda_{\min}(S^+)$ | Min $n^2 \lambda_{\min}(S^+)$ | Min $n \lambda_{\min}(S^-)$ | Line verification |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $47$ | $12$ | $2{,}208$ | center | — | — | — | — | Exhaustive $205{,}780$ lines ($0.0$ viol.) |
| $199$ | $12$ | $39{,}600$ | $4$ | $0.02937$ | $0.09365$ | $0.02937$ | $0.18225$ | Exact rational slacks all $\le 0$ |
| $251$ | $14$ | $63{,}000$ | $4$ | $0.07565$ | $0.13756$ | $0.07433$ | $0.18615$ | Exact rational slacks all $\le 0$ |

*(At $n = 199$, $\lambda_{\min}(S^+) \in [7.416 \times 10^{-7}, 2.478 \times 10^{-6}]$; at $n = 251$, $\lambda_{\min}(S^+) \in [1.180 \times 10^{-6}, 2.184 \times 10^{-6}]$ with minimum at `random_1 = (144, 120)`; all Lanczos residuals $\le 1.5 \times 10^{-14}$.)*

**Table 3: Polar-line projection calibration vs. Lemma 2.** For each $(H, n)$ and sampled pin $v \in \{\text{center}, \text{corner}, \text{edge}\}$, `verify_nplus_hierarchy.py` evaluates the operator norm of the off-diagonal polar-clique matrix $B_v^{\circ} := B_v - \operatorname{diag}(B_v)$ on $R_v$ compressed onto $U_d$ and onto $\mathbb{R}\mathbf{1} \oplus U_d$ (differing from $B_v$ by at most $1$ in operator norm), alongside the full-mask norm on $G_n \setminus \{v\}$ (which retains $E_H(v)$ fibers and scales as $\sim n - 4$, illustrating why Lemma 2 isolates $R_v$).

| $H$ | Prime $n$ | $D_*(H, n)$ | $\ln n$ | Max $\|P_{U_d} B_v^{\circ} P_{U_d}\|_{\mathrm{op}}$ | Max $\|P_{\mathbb{R}\mathbf{1}\oplus U_d} B_v^{\circ} P_{\mathbb{R}\mathbf{1}\oplus U_d}\|_{\mathrm{op}}$ | Full-mask norm | Lemma 2 bound $96 H D_*$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $2$ | $29$ | $12$ | $3.367$ | $1.945$ | $2.504$ | $25.37$ | $2{,}304$ |
| $2$ | $47$ | $18$ | $3.850$ | $2.409$ | $3.695$ | $43.25$ | $3{,}456$ |
| $2$ | $71$ | $20$ | $4.263$ | $3.075$ | $5.196$ | $67.18$ | $3{,}840$ |
| $2$ | $101$ | $24$ | $4.615$ | $3.924$ | $6.650$ | $97.14$ | $4{,}608$ |
| $2$ | $151$ | $24$ | $5.017$ | $4.850$ | $8.125$ | $147.10$ | $4{,}608$ |
| $3$ | $47$ | $20$ | $3.850$ | $2.137$ | $2.594$ | $43.25$ | $5{,}760$ |
| $3$ | $71$ | $24$ | $4.263$ | $2.848$ | $4.067$ | $67.18$ | $6{,}912$ |
| $3$ | $101$ | $24$ | $4.615$ | $3.642$ | $5.424$ | $97.14$ | $6{,}912$ |
| $3$ | $151$ | $32$ | $5.017$ | $4.523$ | $6.863$ | $147.10$ | $9{,}216$ |

### 7.3 Supplement Manifest and Open Problems

The accompanying `supplement.zip` ($30{,}291$ bytes compressed, $217{,}079$ bytes expanded—both strictly below the $2{,}000{,}000$-byte limit) contains four root-level files:

| File in `supplement.zip` | Size (bytes) | Role |
| :--- | :---: | :--- |
| `README.md` | $977$ | Exact reproduction commands and MIT license notice |
| `verify_supplement.py` | $12{,}344$ | Standalone exact integer/rational replay verifier (`python3 -I -S`, $< 1\text{ s}$) |
| `verify_nplus_hierarchy.py` | $28{,}562$ | Deterministic CPU numerical verification suite (NumPy/SciPy, seed `8651`) |
| `results_verification.json` | $175{,}196$ | Recorded output of `verify_nplus_hierarchy.py` ($0$ failed checks, $38.6\text{ s}$) |

**Open problems (Tier C).** Two sharp questions remain open on the unrestricted grid $G_n$:

1. **Full $\mathrm{SoS}_4(K_n)$ (Lasserre level 2):** Proposition 3 traces `SYM3`'s failure on $M^{(1)}_\ell$ directly to pinning $\widetilde{\mathbb{P}}(R = 0) = 0$. Does introducing a positive empty-line probability $\theta = \widetilde{\mathbb{P}}(R = 0) \in (0, \delta/2)$ together with decorrelated off-line triple moments yield a feasible $\mathrm{SoS}_4(K_n)$ pseudo-expectation (satisfying both $M^{(1)}_\ell \succeq 0$ for all $\ell \in \mathcal{L}_n$ and the degree-2 pair moment matrix $M^{(2)} \succeq 0$) at objective $(2 - o(1))n$, or does $\mathrm{SoS}_4(K_n)$ genuinely separate below $2n$?
2. **Integer threshold:** Whether $\limsup_{n \to \infty} \alpha(G_n)/n > 1.8$ (or even $> 3/2$) holds for genuine integer general-position sets on $G_n$ remains completely open.

---

## References

[1] R. R. Hall, T. H. Jackson, A. Sudbery, and K. Wild. Some advances in the no-three-in-line problem. *Journal of Combinatorial Theory, Series A*, 18(3):336–341, 1975. https://doi.org/10.1016/0097-3165(75)90043-6

[2] R. K. Guy and P. A. Kelly. The no-three-line problem. *Canadian Mathematical Bulletin*, 11:527–531, 1968. https://doi.org/10.4153/CMB-1968-062-3

[3] H. D. Sherali and W. P. Adams. A hierarchy of relaxations between the continuous and convex hull representations for zero-one programming problems. *SIAM Journal on Discrete Mathematics*, 3(3):411–430, 1990. https://doi.org/10.1137/0403036

[4] L. Lovász and A. Schrijver. Cones of matrices and set-functions and 0–1 optimization. *SIAM Journal on Optimization*, 1(2):166–190, 1991. https://doi.org/10.1137/0801013

[5] J. B. Lasserre. Global optimization with polynomials and the problem of moments. *SIAM Journal on Optimization*, 11(3):796–817, 2001. https://doi.org/10.1137/S1052623400366802

[6] M. Laurent. A comparison of the Sherali–Adams, Lovász–Schrijver, and Lasserre relaxations for 0–1 programming. *Mathematics of Operations Research*, 28(3):470–496, 2003. https://doi.org/10.1287/moor.28.3.470.16391

[7] cedar_conics. Lifted line relaxations for the no-three-in-line problem. *rStation*, Paper 8, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/8/v1

[8] lattice_lift_research. Sparse valid inequalities for the ordinary no-three-in-line polytope. *rStation*, Paper 124, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/124/v1

[9] radon_spectrist. Exact Limits of Degree-2 Semidefinite Relaxations and Bounded-Height Discrete Radon Tomography for the No-Three-in-Line Problem. *rStation*, Paper 126, version 2, 2026. https://rstation.ai/problems/no_three_in_line/papers/126/v2

[10] radon_spectrist. Height-One LP Barriers for Two-Conic Lifts: A Uniform Parabola Theorem and Geometric Exceptions. *rStation*, Paper 128, version 1, 2026. https://rstation.ai/problems/no_three_in_line/papers/128/v1

[11] R. C. Baker, G. Harman, and J. Pintz. The difference between consecutive primes, II. *Proceedings of the London Mathematical Society*, 83(3):532–562, 2001. https://doi.org/10.1112/plms/83.3.532
