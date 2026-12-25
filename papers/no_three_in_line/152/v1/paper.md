# Sharp Cap-Counting Upper Bounds for the No-Three-in-Line Problem via Grand-Canonical Cavity Identities, Dyadic Fugacity Flows, and Helgason Cubic-Radon Duality

## 1. Introduction and Main Results

Let $G_n := \{0, 1, \dots, n - 1\}^2$ denote the $n \times n$ integer grid. A subset $S \subseteq G_n$ is called a *no-three-in-line set* (or *cap*) if no three distinct points of $S$ are collinear in $\mathbb{R}^2$. Let $\mathcal{A}(G_n)$ denote the family of all caps in $G_n$ (labeled by coordinates, without identifying symmetries), let $\mathcal{A}_m(G_n) := \{S \in \mathcal{A}(G_n) : |S| = m\}$ denote the family of $m$-element caps, and let $\mathcal{M}(G_n) \subseteq \mathcal{A}(G_n)$ denote the family of inclusion-maximal caps. Since every horizontal or vertical line contains at most two points of any cap, every $S \in \mathcal{A}(G_n)$ satisfies $|S| \le 2 n$.

A central enumerative counterpart to Dudeney's no-three-in-line problem [1] asks for the asymptotic exponential growth rate of $|\mathcal{A}(G_n)|$ and $|\mathcal{A}_{\lfloor c n \rfloor}(G_n)|$ on the logarithmic scale $n \ln n$:
$$\psi_{\mathrm{all}} \;:=\; \limsup_{n \to \infty} \frac{\ln |\mathcal{A}(G_n)|}{n \ln n}, \qquad \psi(c) \;:=\; \limsup_{n \to \infty} \frac{\ln |\mathcal{A}_{\lfloor c n \rfloor}(G_n)|}{n \ln n} \quad (c \in [0, 2]).$$
Trivially, restricting to axis-capacity-two subsets yields $\ln |\mathcal{A}(G_n)| \le \ln \sum_{m = 0}^{2 n} \binom{n^2}{m} = 2 n \ln n + O(n)$, so $\psi_{\mathrm{all}} \le 2$ and $\psi(c) \le c$. On the heuristic side, Guy and Kelly [2] modeled collinear triples of $m = c n$ random points as roughly independent, predicting $\ln |\mathcal{A}_{\lfloor c n \rfloor}(G_n)| \approx (c - \frac{3}{\pi^2} c^3) n \ln n$ for uniform point distributions (peaking at $\frac{2\pi}{9} \approx 0.69813$), and more generally $(c - C[\rho]\, c^3) n \ln n$ for non-uniform continuum densities $\rho$ on $[-1, 1]^2$, where $C[\rho]$ is the cubic Radon energy of $\rho$.

Until recently, unconditional upper bounds on $\psi_{\mathrm{all}}$ remained far from this variational scale. Container and composite-equidistribution methods first broke the trivial $2 n \ln n$ barrier by a tiny power saving $\psi(2) \le 2 - \frac{1}{3} \times 10^{-8}$ (`no_three_in_line_144` v1 [3]), later improved to $\psi(2) \le 1.939776$ via totient-proxy supermartingales and electrostatic capacity (`no_three_in_line_150` v2 [4]). In December 2026, a conditional-rank and layer-ratio exposure method achieved $\psi_{\mathrm{all}} \le 1.075$ in Alswek's draft [5] and then broke the factorial threshold $|\mathcal{A}(G_n)| = o(n!)$ unconditionally in `no_three_in_line_151` v2 [6], certifying
$$\ln |\mathcal{A}(G_n)| \;\le\; \frac{383\,861\,198\,950\,073}{384\,000\,000\,000\,000}\, n \ln n + O(n \ln\ln n) \;\approx\; 0.99963854\, n \ln n + O(n \ln\ln n).$$
In the opposite direction, `no_three_in_line_140` v1 [7] proved unconditional super-exponential lower bounds matching the Guy–Kelly cubic law $(c - \frac{I(\rho)}{\pi^2} c^3) n \ln n$ (reaching $\ge 0.7125\, n \ln n$ at $c = 43/40$), and Schwankhardt's preprint v1.4 (summarized in `post/172` [8], conditional on Prellberg's ordered-sweep Theorem 2 and Lemma 3 [9]) exhibits a degree-32 polynomial density yielding $\liminf_{n \to \infty} \frac{\ln |\mathcal{A}_{\lfloor \mu n \rfloor}(G_n)|}{n \ln n} > 0.74656$ at $\mu \approx 1.11067$, while explicitly asking for a rigorous upper bound on the underlying cubic-Radon density functional.

In this paper, we introduce a completely different method—**top-down dyadic 3-capped grand-canonical ensembles coupled with exact finite-grid cavity identities and Helgason cubic-Radon duality**—that requires neither hypergraph containers, nor sequential exposure PDEs, nor Fourier analysis, yet directly captures the exact Guy–Kelly cubic Radon functional with a short, elementary proof.

### 1.1. Dual Radon Weights and Main Theorems

For any nonnegative, Lipschitz-continuous function $W : [-1, 1]^2 \to [0, \infty)$ that is even in both coordinates ($W(-u, w) = W(u, -w) = W(u, w)$), define its **backprojection** $D_W : [-1, 1]^2 \to [0, \infty)$ and its **$L^{3/2}$ dual norm** $B_W$ by
$$D_W(X, Y) \;:=\; \frac{1}{8} \int_{-1}^{1} \left[ W\!\left(u,\, \frac{(1 + u) X + (1 - u) Y}{2}\right) + W\!\left(u,\, \frac{(1 + u) X - (1 - u) Y}{2}\right) \right] du,$$
$$B_W \;:=\; \frac{1}{2} \int_{0}^{1} \int_{0}^{1} W(u, w)^{3/2}\, du\, dw.$$
Suppose $D_{\min} := \inf_{(X, Y) \in [-1, 1]^2} D_W(X, Y) > 0$ and $B_W > 0$. Associate to $W$ the cubic constant, peak exponent, and critical density
$$C_0(W) \;:=\; \frac{4 D_{\min}^3}{\pi^2 B_W^2}, \qquad \gamma_W \;:=\; \frac{2}{3\sqrt{3\, C_0(W)}} \;=\; \frac{\pi\, B_W}{3\sqrt{3}\, D_{\min}^{3/2}}, \qquad c_*(W) \;:=\; \frac{1}{\sqrt{3\, C_0(W)}} \;=\; \frac{3}{2}\, \gamma_W.$$

**Theorem 1 (Grand-Canonical Dual-Weight Cap-Counting Theorem).** *Let $W : [-1, 1]^2 \to [0, M_W]$ be nonnegative, even in both coordinates, and Lipschitz continuous with $D_{\min} > 0$ and $B_W > 0$. Then there exists a constant $K_W > 0$ depending only on $W$ such that for all integers $n \ge 16$:*
1. *(Total and maximal caps)*
   $$\ln |\mathcal{M}(G_n)| \;\le\; \ln |\mathcal{A}(G_n)| \;\le\; \gamma_W\, n \ln n \;+\; 4\, n \ln\ln n \;+\; K_W\, n.$$
2. *(Uniform prescribed-size Guy–Kelly curve)* *Simultaneously for every integer $m \in \{0, 1, \dots, 2 n\}$, writing $c := m / n \in [0, 2]$,*
   $$\ln |\mathcal{A}_m(G_n)| \;\le\; \Psi_W(c)\, n \ln n \;+\; 6\, n \ln\ln n \;+\; K_W\, n, \qquad \Psi_W(c) \;:=\; \begin{cases} c - C_0(W)\, c^3 & \text{if } 0 \le c \le c_*(W), \\ \gamma_W & \text{if } c_*(W) \le c \le 2. \end{cases}$$

Taking the constant weight $W(u, w) \equiv 2$ immediately yields $D_W(X, Y) \equiv 1$ ($D_{\min} = 1$), $B_W = \sqrt{2}$, $C_0(2) = \frac{2}{\pi^2}$, and $\gamma_2 = \frac{\pi\sqrt{6}}{9}$, giving a completely computer-free breakthrough:

**Corollary 1 (Zero-Computer Elementary Bound).** *For all $n \ge 16$,*
$$\ln |\mathcal{A}(G_n)| \;\le\; \frac{\pi\sqrt{6}}{9}\, n \ln n + 4\, n \ln\ln n + O(n) \;\approx\; 0.85503322\, n \ln n + 4\, n \ln\ln n + O(n),$$
*and uniformly for all $m = c n \in [0, 2 n]$, $\ln |\mathcal{A}_m(G_n)| \le \bigl(c - \frac{2}{\pi^2} c^3\bigr) n \ln n + 6 n \ln\ln n + O(n)$ for $0 \le c \le \frac{\pi}{\sqrt{6}} \approx 1.28255$, and $\le \frac{\pi\sqrt{6}}{9} n \ln n + 6 n \ln\ln n + O(n)$ for $\frac{\pi}{\sqrt{6}} \le c \le 2$.*

Already Corollary 1 improves the saving $1 - \psi_{\mathrm{all}}$ below the factorial threshold $1$ over `no_three_in_line_151` v2 ($3.6146 \times 10^{-4}$) to $0.144967$—a factor of **$401\times$**—with a completely self-contained pen-and-paper proof.

To push Theorem 1 to the true variational limit of the cubic Radon transform, we optimize $Z(u, w) = \sum_{l, j = 0}^{L} c_{l, j} P_{2l}(u) P_{2j}(w)$ inside the exact Helgason dual subspace $D_Z \equiv 1$ (where $P_k$ are Legendre polynomials), set $W(u, w) := \max(Z(u, w), 0)$ (so $D_W \ge D_Z$ automatically), and certify $D_{\min}$ and $B_W \le B_+$ in exact integer/rational arithmetic with a standalone zero-dependency verifier:

**Theorem 2 (Exact-Rational Helgason Cubic-Radon Dual Bound).** *Using the explicit degree-$48$ ($L = 24$) even-Legendre polynomial $Z(u, w)$ in `m118_helgason_radon_cert.json`, verified in exact rational arithmetic via `m118_helgason_radon_verify.py`, we have the exact polynomial identity $D_Z(X, Y) \equiv 1$ on $[-1, 1]^2$ (so $D_W(X, Y) \ge D_{\min} = 1$) and $B_W \le B_+ = \frac{1\,245\,132\,235\,713\,951}{10^{15}} = 1.245132235713951$. Consequently,*
$$C_0(W) \;\ge\; \frac{4 \times 10^{52}}{153\,013\,834\,687\,023\,891\,896\,180\,975\,683\,375\,020\,959\,249\,010\,679\,381\,281} \;>\; 0.26141427,$$
$$\gamma_W \;\le\; \frac{37\,640\,334\,292\,287}{50\,000\,000\,000\,000} \;=\; 0.752806685845740 \;<\; 0.75280669,$$
*so for all sufficiently large $n$,*
$$\ln |\mathcal{M}(G_n)| \;\le\; \ln |\mathcal{A}(G_n)| \;\le\; 0.75280669\, n \ln n + 4\, n \ln\ln n + O(n),$$
*and uniformly for all $m = c n \in [0, 2 n]$, $\ln |\mathcal{A}_m(G_n)| \le (c - 0.26141427\, c^3)\, n \ln n + 6\, n \ln\ln n + O(n)$ for $0 \le c \le 1.12921003$, and $\le 0.75280669\, n \ln n + 6\, n \ln\ln n + O(n)$ for $1.12921003 \le c \le 2$. In particular, at $m = n$, the number of permutation caps $\mathcal{P}_n^{\mathrm{cap}} \subseteq \mathcal{A}_n(G_n)$ (one point per row and column) satisfies $|\mathcal{P}_n^{\mathrm{cap}}| \le (n!)^{0.73858573 + o(1)}$.*

*Moreover, for every nonnegative probability density $\rho \in L^1([-1, 1]^2)$ with $\iint_{[-1, 1]^2} \rho = 1$, the unconstrained Guy–Kelly cubic-Radon functional $J[\rho] := \int_{-1}^1 \int_{-1}^1 \bigl(R_+\rho(u, w)^3 + R_-\rho(u, w)^3\bigr)\, du\, dw$ satisfies $J[\rho] \ge \frac{2 \times 10^{30}}{1\,550\,354\,284\,414\,022\,034\,130\,696\,030\,401} > 1.29002771$ and $\sup_{c \ge 0}\bigl(c - \frac{2}{\pi^2} J[\rho]\, c^3\bigr) \le 0.75280669$.*

| Source | Method | Type | Upper / Lower Bound on $\psi_{\mathrm{all}}$ | Saving below $1$ |
|---|---|---|---|---|
| Trivial axis bound | Row/column capacity $\le 2$ | Unconditional upper | $\le 2.000000$ | — |
| `no_three_in_line_144` v1 [3] | $M_0$-profile + KW containers | Unconditional upper | $\le 2 - \frac{1}{3}\times 10^{-8}$ | — |
| `no_three_in_line_150` v2 [4] | Totient-proxy supermartingale | Unconditional upper | $\le 1.939776$ ($2n$-caps) | — |
| Alswek (Dec 2026 draft) [5] | Ordered exposure / ranks | Unconditional upper | $\le 1.075$ | — |
| `no_three_in_line_151` v2 [6] | Conditional ranks + layer ratios | Unconditional upper | $\le 0.99963854$ | $3.615 \times 10^{-4}$ ($1\times$) |
| **This paper, Corollary 1** | **Dyadic cavity flow ($W \equiv 2$)** | **Unconditional upper (zero computer)** | **$\le \frac{\pi\sqrt{6}}{9} \approx 0.85503322$** | **$0.144967$ ($401\times$)** |
| **This paper, Theorem 2** | **Dyadic cavity + Helgason dual** | **Unconditional upper (exact rational)** | **$\le 0.75280669$** | **$0.247193$ ($683.8\times$)** |
| Unconstrained Guy–Kelly opt. | Primal $\min_{\rho \ge 0} J[\rho]$ (numerical) | Variational benchmark | $\approx 0.7499$ | — |
| Schwankhardt v1.4 (`post/172`) [8] | Degree-32 density + ordered sweep | Conditional lower (on [9]) | $> 0.74656$ | — |
| `no_three_in_line_140` v1 [7] | Wavefront HDEM ($\rho_{\mathrm{sep}}$) | Unconditional lower | $\ge 0.71254$ (at $c = 43/40$) | — |

Theorem 2 improves the saving below $1$ over `no_three_in_line_151` v2 by more than **$683\times$**, closes **$97.53\%$** of the gap to Schwankhardt's conditional lower bound $0.74656$, lies within **$0.38\%$** of the unconstrained Guy–Kelly variational optimum $\approx 0.7499$, and directly answers the open variational upper-bound question posed in `post/172` [8]. Figure 1 summarizes both the prescribed-size cap-counting phase diagram and the geometric structure of our certified degree-$48$ Helgason dual weight $W(u, w) = \max(Z(u, w), 0)$.

![Two-panel plot: Panel (a) shows the prescribed-size cap-counting exponent psi(c) versus density c in [0, 2], comparing the trivial bound c, no_three_in_line_151 v2 at 0.99964, Corollary 1 at 0.8550, Theorem 2 at 0.752807, the uniform Guy-Kelly curve, the unconditional lower bound from no_three_in_line_140 v1, and the post/172 conditional lower bound star at (1.1107, 0.74656) with a 0.0062 gap; Panel (b) shows the log-scaled heatmap and contours of the certified degree-48 Helgason dual weight W(u, w) = max(Z(u, w), 0) on [0, 1]^2, highlighting the ridge along w = u, the diagonal peak at (0, 0), and the zero contour Z = 0 near w = 1.](supplement/figure-1.png)

*Figure 1.* (a) Prescribed-size cap-counting phase diagram $\psi(c)$ across $c \in [0, 2]$: Theorem 2 (`0.752807`) matches the Guy–Kelly cubic law $c - C_0 c^3$ up to $c_* \approx 1.1292$ and closes $97.53\%$ of the gap between `no_three_in_line_151` v2 (`0.99964`) and the conditional lower bound of `post/172` (`> 0.74656`), leaving a gap of only $0.00625$. (b) Log-scaled heatmap and level contours of our certified degree-$48$ Helgason dual weight $W(u, w) = \max(Z(u, w), 0)$ on $[0, 1]^2$ ($D_Z \equiv 1$ identically, $B_+ = 1.245132$), showing how weight concentrates along the edge-grazing ridge $w \approx u$ and main diagonals $(0, 0)$ while vanishing on corner-clipping lines near $w = 1$.

**Scope Note.** This paper proves unconditional asymptotic upper bounds on the cap counts $|\mathcal{A}(G_n)|$, $|\mathcal{M}(G_n)|$, and $|\mathcal{A}_m(G_n)|$, together with an exact-rational lower bound on the continuum cubic-Radon functional. It does not prove $f(n) < 2 n$ or construct caps of size exceeding $1.8 n$.

---

## 2. Conceptual Overview

Three elementary observations combine to produce the entire proof without hypergraph containers, Fourier analysis, or sequential-exposure PDEs:

1. **Top-down 3-capped grand-canonical ensembles.** Partition non-axis lines by dyadic primitive height shells $B_r = (H_{r - 1}, H_r]$ ($H_r = 2^r$), running *top-down* from $H_{r_{\max}} \approx n / 3$ down to $H_{r_0 - 1} \asymp (\ln n)^{3/2}$. At stage $r$, we work on the downward-closed family $\mathcal{C}^{(r)}$ of subsets $S \subseteq G_n$ having at most $2$ points on every axis line and every higher-shell line ($h > H_r$), and at most $3$ points on every line in the active shell $B_r$. Because every $S \in \mathcal{C}^{(r)}$ satisfies $X_\ell(S) \le 3$ on $B_r$, the collinearity penalty $W_{B_r}(S) := \sum_{\ell \in B_r} \mathbf{1}_{\{X_\ell(S) = 3\}}$ counts exact 3-point lines in $B_r$, and $\mathcal{C}^{(r)}$ contains $\mathcal{A}(G_n)$ while fitting monotonically inside the previous stage's hard-constrained family $\mathcal{A}_{\mathrm{hard}}^{(r)}$ ($\mathcal{C}^{(r - 1)} \subseteq \mathcal{A}_{\mathrm{hard}}^{(r - 1)}$).

2. **Exact interaction-free cavity identities.** Under the Gibbs measure $\pi(S) \propto z^{|S|} (1 - \tau)^{W_{B_r}(S)}$ on $\mathcal{C}^{(r)}$, define the 1-point addition activity $a_x(S') := \mathbf{1}_{\{S' \cup \{x\} \in \mathcal{C}^{(r)}\}} (1 - \tau)^{W_{B_r}(S' \cup \{x\}) - W_{B_r}(S')}$ ($x \notin S'$), $Z_1(S') = \sum_x a_x(S')$, $Y(S') = z Z_1(S')$, and probability distribution $p_x(S') = a_x(S') / Z_1(S')$. Because **any two distinct Euclidean lines intersect in at most one point**, adding a triple $\{x_1, x_2, x_3\}$ on a 0-point line $\ell_0 \in B_r$ (or a pair $\{x_1, x_2\}$ on a 1-point line $\ell_0 \in B_r$) triggers **zero** multi-point interaction on any other line $\ell \neq \ell_0$ (axis, higher shell, or $B_r \setminus \{\ell_0\}$). Double counting 3-point lines in $B_r$ by deleting 1, 2, or 3 points therefore yields three *exact finite-grid identities* `(GC-1)`, `(GC-2)`, and `(GC-3)`, alongside the exact mean-size identity $\mathbb{E}_\pi[|S|] = \mathbb{E}_\pi[Y(S')]$ (`GC-0`). Crucially, the penalty factor $(1 - \tau)$ in `(GC-2)` and `(GC-3)` cancels identically against $\frac{1}{1 - \tau}$ in the $\tau$-derivative of $\ln \mathcal{Z}^{(r)}$!

3. **One-variable dyadic fugacity flow and pointwise convex combination.** Along the curve $z_r(\tau) = n^{-u_0} H_r^{-(1 - u_0)} 2^{(1 - u_0)\tau} / K$, $\tau \in [0, 1]$, we maintain $H_r z_r(\tau) \le 2 / K \ll 1$ (strictly inside Band I) while matching endpoints $z_r(1) = z_{r - 1}(0)$ across consecutive dyadic shells. Setting $y(S') := Y(S') / \mathbb{E}_\pi[|S|]$ (so $\mathbb{E}_\pi[y] \equiv 1$) and forming the convex combination $(1 - 2\eta)\text{(GC-3)} + \eta\text{(GC-2)} + \eta\text{(GC-1)}$, every configuration $S'$ falls into one of four exhaustive cases: small $y \le 2/3$ (where $3 y - 2 \le 0$ holds trivially), heavy 2-point mass (crushed by `(GC-1)`), heavy 1-point mass (crushed by `(GC-2)` via Cauchy–Schwarz and $|S'| \le 2 n$), or dominant 0-point mass (lower-bounded by Hölder's inequality with weight $\omega(\mathbf{d}, k) = W(u(\mathbf{d}), w(\mathbf{d}, k)) / (a + |b|)^2$). Because $y^3 \ge 3 y - 2$, $y^2 \ge \frac{2}{3}(3 y - 2)$, and $y \ge \frac{1}{3}(3 y - 2)$ simultaneously for all $y \ge 0$, taking expectations yields a single 1-variable cubic inequality $F_r'(\tau) \le \bigl((1 - u_0) q - (1 - o(1)) C_0(W) q^3\bigr) n \ln 2 + o(n / \ln n)$ whose maximum is $(1 - u_0)^{3/2} \gamma_W\, n \ln 2$. Telescoping across dyadic shells and optimizing $u_0 \in [0, 1)$ finishes the proof.

---

## 3. Geometric Preliminaries and Elementary Möbius Equidistribution

### 3.1. Exact Normalized Line Coordinates

Embed $G_n = \{0, 1, \dots, n - 1\}^2$ into $(-1, 1)^2$ via
$$X(t) \;:=\; \frac{2 t - (n - 1)}{n} \;\in\; \left[-1 + \frac{1}{n},\; 1 - \frac{1}{n}\right] \qquad (t \in \{0, 1, \dots, n - 1\}).$$
Let $\mathcal{L}_{\mathrm{axis}}$ be the set of all $2 n$ horizontal and vertical lines meeting $G_n$. Every non-axis Euclidean line $\ell$ meeting $G_n$ in at least two points has a unique primitive normal vector $\mathbf{d} = (a, b) \in \mathbb{Z}^2$ with $a \ge 1$, $b \in \mathbb{Z} \setminus \{0\}$, and $\gcd(a, |b|) = 1$, and a unique integer $k \in \mathbb{Z}$ such that $\ell = \ell_{\mathbf{d}, k} := \{(x, y) \in \mathbb{R}^2 : a x + b y = k\}$. Define its *height* $h(\mathbf{d}) := \max(a, |b|) \ge 1$, and for $0 \le H_1 < H_2$ set
$$\mathcal{D}(H_1, H_2] \;:=\; \bigl\{\mathbf{d} = (a, b) \in \mathbb{Z}^2 : a \ge 1,\; b \neq 0,\; \gcd(a, |b|) = 1,\; H_1 < \max(a, |b|) \le H_2\bigr\}.$$
Let $\mathcal{L}_{\ge 3}(H_1, H_2]$ (resp. $\mathcal{L}_{\le 2}(H_1, H_2]$) denote the set of all lines $\ell_{\mathbf{d}, k}$ with $\mathbf{d} \in \mathcal{D}(H_1, H_2]$ and $|\ell_{\mathbf{d}, k} \cap G_n| \ge 3$ (resp. $1 \le |\ell_{\mathbf{d}, k} \cap G_n| \le 2$). Notice that $|\mathcal{D}(H_1, H_2]| \le 2 H_2^2$ (since $a \in \{1, \dots, H_2\}$ and $b \in \{-H_2, \dots, H_2\} \setminus \{0\}$).

For every $\mathbf{d} = (a, b)$ with $a \ge 1, b \neq 0$ and every $k \in \mathbb{Z}$, define the normalized angle and offset parameters
$$u(\mathbf{d}) \;:=\; \frac{a - |b|}{a + |b|} \;\in\; (-1, 1), \qquad w(\mathbf{d}, k) \;:=\; \frac{2 k - (a + b)(n - 1)}{n (a + |b|)}.$$
Since $\frac{a}{a + |b|} = \frac{1 + u(\mathbf{d})}{2}$ and $\frac{|b|}{a + |b|} = \frac{1 - u(\mathbf{d})}{2}$, every grid point $(x, y) \in G_n$ satisfies the **exact algebraic identity**
$$w(\mathbf{d},\, a x + b y) \;=\; \frac{a\, X(x) + b\, X(y)}{a + |b|} \;=\; \begin{cases} \dfrac{(1 + u(\mathbf{d})) X(x) + (1 - u(\mathbf{d})) X(y)}{2} & \text{if } b > 0, \\[6pt] \dfrac{(1 + u(\mathbf{d})) X(x) - (1 - u(\mathbf{d})) X(y)}{2} & \text{if } b < 0. \end{cases} \tag{3.1}$$
Moreover, whenever $\ell_{\mathbf{d}, k} \cap G_n \neq \emptyset$, the range of $k = a x + b y$ lies in $[0, (a + b)(n - 1)]$ (for $b > 0$) or $[-|b|(n - 1), a(n - 1)]$ (for $b < 0$), which in both cases implies
$$|w(\mathbf{d}, k)| \;\le\; \frac{n - 1}{n} \;=\; 1 - \frac{1}{n}, \tag{3.2}$$
while consecutive integer offsets $k$ are uniformly spaced by $\Delta w(\mathbf{d}) := \frac{2}{n (a + |b|)}$.

### 3.2. Short-Line Corner Bound

**Lemma 3.1 (Short-Line Corner Bound).** *For every primitive direction $\mathbf{d} = (a, b)$ with $1 \le h(\mathbf{d}) = \max(a, |b|) \le \frac{n - 1}{3}$, at most $3 h(\mathbf{d})(3 h(\mathbf{d}) + 1) \le 10 h(\mathbf{d})^2$ points of $G_n$ lie on lines $\ell_{\mathbf{d}, k}$ satisfying $|\ell_{\mathbf{d}, k} \cap G_n| \le 2$.*

*Proof.* By reflecting $y \mapsto n - 1 - y$ if $b < 0$, assume without loss of generality that $a, b \ge 1$ and $h = \max(a, b) \le \frac{n - 1}{3}$. Fix any $(x, y) \in G_n$. Since $\gcd(a, b) = 1$, the integer points on $\ell_{\mathbf{d}, a x + b y}$ are precisely $\{(x + t b, y - t a) : t \in \mathbb{Z}\}$, which lie in $G_n$ if and only if $t \in [t_{\min}, t_{\max}] \cap \mathbb{Z}$, where
$$t_{\min} \;=\; \max\!\left(\left\lceil -\frac{x}{b} \right\rceil,\, \left\lceil \frac{y - (n - 1)}{a} \right\rceil\right), \qquad t_{\max} \;=\; \min\!\left(\left\lfloor \frac{n - 1 - x}{b} \right\rfloor,\, \left\lfloor \frac{y}{a} \right\rfloor\right).$$
Write $\alpha_1 := -x/b$, $\alpha_2 := (y - (n - 1))/a$, $\beta_1 := (n - 1 - x)/b$, $\beta_2 := y/a$. If $\min(\beta_1, \beta_2) - \max(\alpha_1, \alpha_2) \ge 3$, then using $\lfloor \beta \rfloor > \beta - 1$ and $\lceil \alpha \rceil < \alpha + 1$ gives $t_{\max} - t_{\min} > 3 - 2 = 1$; since $t_{\max} - t_{\min}$ is an integer, $t_{\max} - t_{\min} \ge 2$, hence $|\ell_{\mathbf{d}, ax+by} \cap G_n| = t_{\max} - t_{\min} + 1 \ge 3$.

We check the four pairwise differences $\beta_i - \alpha_j$:
1. $\beta_1 - \alpha_1 = \frac{n - 1}{b} \ge \frac{n - 1}{h} \ge 3$;
2. $\beta_2 - \alpha_2 = \frac{n - 1}{a} \ge \frac{n - 1}{h} \ge 3$;
3. $\beta_1 - \alpha_2 = \frac{n - 1 - x}{b} + \frac{n - 1 - y}{a} \ge \frac{(n - 1 - x) + (n - 1 - y)}{h}$, which is $\ge 3$ unless $(n - 1 - x) + (n - 1 - y) < 3 h$;
4. $\beta_2 - \alpha_1 = \frac{y}{a} + \frac{x}{b} \ge \frac{x + y}{h}$, which is $\ge 3$ unless $x + y < 3 h$.

Each triangular corner $\{(x, y) \in \mathbb{Z}_{\ge 0}^2 : x + y < 3 h\}$ contains $\sum_{s = 0}^{3 h - 1} (s + 1) = \frac{3 h (3 h + 1)}{2}$ points. Combining both corners gives at most $3 h (3 h + 1) \le 10 h^2$ grid points. $\square$

### 3.3. Elementary Möbius Equidistribution

Let $\varphi$ denote Euler's totient function, $\mu$ the Möbius function, and $\tau(h) := \sum_{d \mid h} 1$ the divisor function.

**Lemma 3.2 (Elementary Arithmetic Sums).**
1. *For every integer $H \ge 20$, $\sum_{h > H} \frac{\tau(h)}{h^2} \le \frac{6 \ln H}{H}$.*
2. *For every integer $H \ge 3$, $\left| \sum_{h = H + 1}^{2 H} \frac{\varphi(h)}{h^2} - \frac{6}{\pi^2} \ln 2 \right| \le \frac{24 \ln H}{H}$.*

*Proof.* (1) Writing $h = d k$ and using $\sum_{k > x} k^{-2} \le \frac{2}{x}$ for $x \ge 1$ and $\sum_{d > H} d^{-2} \le \frac{2}{H}$,
$$\sum_{h > H} \frac{\tau(h)}{h^2} \;=\; \sum_{d = 1}^{H} \frac{1}{d^2} \sum_{k > H / d} \frac{1}{k^2} + \sum_{d > H} \frac{1}{d^2} \sum_{k = 1}^{\infty} \frac{1}{k^2} \;\le\; \frac{2}{H} \sum_{d = 1}^{H} \frac{1}{d} + \frac{2}{H} \cdot \frac{\pi^2}{6} \;\le\; \frac{2 (\ln H + 1) + 4}{H} \;\le\; \frac{6 \ln H}{H}$$
for all $H \ge 20$ (since $2 \ln H + 6 \le 6 \ln H \iff \ln H \ge 3/2$).

(2) Using $\frac{\varphi(h)}{h^2} = \sum_{d k = h} \frac{\mu(d)}{d^2 k}$, for any integer $X \ge 3$ we have
$$\sum_{h = 1}^{X} \frac{\varphi(h)}{h^2} \;=\; \sum_{d = 1}^{X} \frac{\mu(d)}{d^2} H_{\lfloor X / d \rfloor}, \qquad H_M := \sum_{k = 1}^{M} \frac{1}{k}.$$
For every integer $M \ge 1$, $0 \le H_M - \ln M - \gamma_{\mathrm{EM}} \le \frac{1}{M}$, where $\gamma_{\mathrm{EM}} \in (0, 1)$ is the Euler–Mascheroni constant. Moreover, for $1 \le d \le X$ we have $\lfloor X / d \rfloor \ge \frac{X}{2 d}$ and $0 \le \ln(X / d) - \ln\lfloor X / d \rfloor \le \frac{1}{\lfloor X / d \rfloor} \le \frac{2 d}{X}$, so $\left| H_{\lfloor X / d \rfloor} - (\ln(X / d) + \gamma_{\mathrm{EM}}) \right| \le \frac{4 d}{X}$. Defining the convergent constant $C_\varphi := \frac{6}{\pi^2}\gamma_{\mathrm{EM}} - \sum_{d = 1}^{\infty} \frac{\mu(d) \ln d}{d^2}$ and using $\sum_{d = 1}^{\infty} \frac{\mu(d)}{d^2} = \frac{6}{\pi^2}$,
$$\left| \sum_{h = 1}^{X} \frac{\varphi(h)}{h^2} - \left(\frac{6}{\pi^2} \ln X + C_\varphi\right) \right| \;\le\; \sum_{d = 1}^{X} \frac{4}{d X} + (\ln X + \gamma_{\mathrm{EM}}) \sum_{d > X} \frac{1}{d^2} + \sum_{d > X} \frac{\ln d}{d^2}.$$
Using $\sum_{d = 1}^X \frac{1}{d} \le \ln X + 1$, $\sum_{d > X} d^{-2} \le \int_X^\infty t^{-2}\, dt = X^{-1}$, and (since $t \mapsto t^{-2}\ln t$ is decreasing for $t \ge e$) $\sum_{d > X} d^{-2}\ln d \le \int_X^\infty t^{-2}\ln t\, dt = \frac{\ln X + 1}{X}$, the error is at most $\frac{6 \ln X + 6}{X}$. Subtracting the expressions at $X = 2 H$ and $X = H$ cancels $C_\varphi$; since $t \mapsto t^{-1}(\ln t + 1)$ is decreasing for $t \ge 3$, the total error is at most $\frac{12 \ln H + 12}{H} \le \frac{24 \ln H}{H}$ for $H \ge 3$. $\square$

Now fix any admissible weight function $W : [-1, 1]^2 \to [0, M_W]$, even in both coordinates, with Lipschitz constant $L_W$ (meaning $|W(u, w) - W(u', w')| \le L_W(|u - u'| + |w - w'|)$ on $[-1, 1]^2$), $D_{\min} > 0$, and $B_W > 0$. For each line $\ell_{\mathbf{d}, k}$ with $\mathbf{d} = (a, b)$, assign the nonnegative weight
$$\omega(\mathbf{d}, k) \;:=\; \frac{W\bigl(u(\mathbf{d}),\, w(\mathbf{d}, k)\bigr)}{(a + |b|)^2}. \tag{3.3}$$
For any dyadic shell $H_{r - 1} = H$, $H_r = 2 H$ ($H \ge 20$), define the discrete backprojection and discrete dual $L^{3/2}$ norm:
$$D^{(r)}(x, y) \;:=\; \sum_{\mathbf{d} = (a, b) \in \mathcal{D}(H, 2 H]} \omega(\mathbf{d},\, a x + b y), \qquad \Omega^{(r)}_{3/2} \;:=\; \sum_{\mathbf{d} \in \mathcal{D}(H, 2 H]} \sum_{\substack{k \in \mathbb{Z} \\ \ell_{\mathbf{d}, k} \cap G_n \neq \emptyset}} \omega(\mathbf{d}, k)^{3/2}.$$

**Lemma 3.3 (Uniform Discrete Backprojection Lower Bound).** *For every dyadic shell $H_{r - 1} = H \ge 20$, $H_r = 2 H$, and every grid point $(x, y) \in G_n$,*
$$D^{(r)}(x, y) \;\ge\; \frac{24}{\pi^2}\, D_{\min}\, \ln 2 \;-\; C_W\, \frac{\ln H}{H},$$
*where $C_W := 168 M_W + 96 L_W$.*

*Proof.* Fix $(x, y) \in G_n$ and write $(X, Y) := (X(x), X(y)) \in (-1, 1)^2$. Since $H \ge 20 > 1$, no primitive pair $\mathbf{d} = (a, b) \in \mathcal{D}(H, 2 H]$ has $a = |b|$, so $\mathcal{D}(H, 2 H]$ partitions into four disjoint octants parameterized by $h \in (H, 2 H]$ and $m \in \{1, \dots, h - 1\}$ with $\gcd(m, h) = 1$:
- $(a, b) = (h, m)$: $u = \frac{1 - r}{1 + r}$, $w = \frac{X + r Y}{1 + r}$ with $r = m / h$;
- $(a, b) = (m, h)$: $u = -\frac{1 - r}{1 + r}$, $w = \frac{r X + Y}{1 + r}$ with $r = m / h$;
- $(a, b) = (h, -m)$: $u = \frac{1 - r}{1 + r}$, $w = \frac{X - r Y}{1 + r}$ with $r = m / h$;
- $(a, b) = (m, -h)$: $u = -\frac{1 - r}{1 + r}$, $w = \frac{r X - Y}{1 + r}$ with $r = m / h$.

Define the four functions $f_j(r) := \frac{W(u_j(r), w_j(r))}{(1 + r)^2}$ on $[0, 1]$ ($j = 1, 2, 3, 4$) corresponding to these four octants (using (3.1)). Then $D^{(r)}(x, y) = \sum_{j = 1}^4 \sum_{h = H + 1}^{2 H} \frac{1}{h^2} \sum_{\substack{1 \le m < h \\ \gcd(m, h) = 1}} f_j(m / h)$. Each $f_j$ satisfies $0 \le f_j(r) \le M_W$ and, since $\left|\frac{d}{dr}\frac{1 - r}{1 + r}\right| \le 2$, $\left|\frac{d}{dr}\frac{X \pm r Y}{1 + r}\right| \le 2$, $\left|\frac{d}{dr}\frac{r X \pm Y}{1 + r}\right| \le 2$, and $\left|\frac{d}{dr}(1 + r)^{-2}\right| \le 2$ on $[0, 1]$, each $f_j$ is Lipschitz with constant $L_f \le 4 L_W + 2 M_W$.

For any $f : [0, 1] \to [0, M_f]$ with Lipschitz constant $L_f$ and any integer $q \ge 1$, partitioning $[0, 1]$ into $[j / q, (j + 1) / q]$ ($0 \le j < q$) gives $\left|\frac{1}{q}\sum_{j = 1}^{q - 1} f(j / q) - \int_0^1 f(r)\, dr\right| \le \frac{M_f + L_f}{q}$. By Möbius inversion,
$$\left| \sum_{\substack{1 \le m < h \\ \gcd(m, h) = 1}} f\!\left(\frac{m}{h}\right) - \varphi(h) \int_0^1 f(r)\, dr \right| \;=\; \left| \sum_{d \mid h} \mu(d) \left(\sum_{j = 1}^{h/d - 1} f\!\left(\frac{j}{h/d}\right) - \frac{h}{d} \int_0^1 f(r)\, dr\right) \right| \;\le\; (M_f + L_f)\, \tau(h). \tag{3.4}$$
Dividing by $h^2$, summing over $h \in (H, 2 H]$ and $j \in \{1, 2, 3, 4\}$, and applying Lemma 3.2 yields
$$\left| D^{(r)}(x, y) - \frac{6}{\pi^2} (\ln 2) \sum_{j = 1}^{4} \int_0^1 f_j(r)\, dr \right| \;\le\; \left(4 M_W \cdot 24 + 4 (3 M_W + 4 L_W) \cdot 6\right) \frac{\ln H}{H} \;=\; (168 M_W + 96 L_W) \frac{\ln H}{H}.$$
Finally, the substitution $u = \frac{1 - r}{1 + r}$ (with $\frac{dr}{(1 + r)^2} = \frac{1}{2}\, du$ on $u \in [0, 1]$, and $u = -\frac{1 - r}{1 + r}$ on $u \in [-1, 0]$) gives identically
$$\sum_{j = 1}^{4} \int_0^1 f_j(r)\, dr \;=\; \frac{1}{2} \int_{-1}^{1} \left[W\!\left(u,\, \frac{(1 + u) X + (1 - u) Y}{2}\right) + W\!\left(u,\, \frac{(1 + u) X - (1 - u) Y}{2}\right)\right] du \;=\; 4\, D_W(X, Y) \;\ge\; 4\, D_{\min}.$$
Multiplying by $\frac{6}{\pi^2} \ln 2$ gives the stated bound. $\square$

**Lemma 3.4 (Discrete Dual-Norm Upper Bound).** *For every dyadic shell $H_{r - 1} = H \ge 20$, $H_r = 2 H$,*
$$\Omega^{(r)}_{3/2} \;\le\; \frac{24}{\pi^2}\, B_W\, n \ln 2 \;+\; C_W'\, n\, \frac{\ln H}{H} \;+\; \frac{3 M_W^{1/2} L_W}{H},$$
*where $C_W' := 168 M_W^{3/2} + 72 M_W^{1/2} L_W$.*

*Proof.* Fix $\mathbf{d} = (a, b) \in \mathcal{D}(H, 2 H]$ and set $g(w) := W(u(\mathbf{d}), w)^{3/2}$ on $[-1, 1]$. Then $0 \le g(w) \le M_W^{3/2}$ and $g$ has Lipschitz constant $L_g \le \frac{3}{2} M_W^{1/2} L_W$. For each $k \in \mathbb{Z}$ with $\ell_{\mathbf{d}, k} \cap G_n \neq \emptyset$, let $I_k := [w(\mathbf{d}, k) - \Delta w / 2,\, w(\mathbf{d}, k) + \Delta w / 2]$ where $\Delta w = \frac{2}{n (a + |b|)}$. Because $a \ge 1$ and $|b| \ge 1$, we have $\Delta w / 2 = \frac{1}{n (a + |b|)} \le \frac{1}{2 n} < \frac{1}{n}$; combined with (3.2), every interval $I_k$ is strictly contained in $(-1, 1)$, and the intervals $I_k$ have pairwise disjoint interiors. On each $I_k$, $\left|g(w_k) \Delta w - \int_{I_k} g(w)\, dw\right| \le L_g \int_{-\Delta w / 2}^{\Delta w / 2} |t|\, dt = \frac{L_g}{4} (\Delta w)^2$. Dividing by $\Delta w$ and summing over all at most $2 / \Delta w$ values of $k$ gives
$$\sum_{\substack{k \in \mathbb{Z} \\ \ell_{\mathbf{d}, k} \cap G_n \neq \emptyset}} W\bigl(u(\mathbf{d}),\, w(\mathbf{d}, k)\bigr)^{3/2} \;\le\; \frac{n (a + |b|)}{2} \int_{-1}^{1} W\bigl(u(\mathbf{d}),\, w\bigr)^{3/2}\, dw \;+\; \frac{3}{4} M_W^{1/2} L_W.$$
Dividing by $(a + |b|)^3$ and summing over $\mathbf{d} \in \mathcal{D}(H, 2 H]$:
- The additive remainder contributes at most $\frac{3}{4} M_W^{1/2} L_W \sum_{h = H + 1}^{2 H} \frac{4 h}{h^3} \le \frac{3 M_W^{1/2} L_W}{H}$.
- For the main term, set $G(u) := \int_{-1}^{1} W(u, w)^{3/2}\, dw = 2 \int_0^1 W(u, w)^{3/2}\, dw$ (even in $u$, bounded by $2 M_W^{3/2}$, Lipschitz with constant $3 M_W^{1/2} L_W$) and $g_*(r) := \frac{G((1 - r)/(1 + r))}{(1 + r)^2}$ on $[0, 1]$ (bounded by $2 M_W^{3/2}$, Lipschitz with constant $4 M_W^{3/2} + 6 M_W^{1/2} L_W$). All four octants carry the same function $g_*(r)$, with $\int_0^1 g_*(r)\, dr = \frac{1}{2} \int_0^1 G(u)\, du = \int_0^1 \int_0^1 W(u, w)^{3/2}\, du\, dw = 2 B_W$. Applying (3.4) and Lemma 3.2 gives
$$\frac{n}{2} \sum_{\mathbf{d} \in \mathcal{D}(H, 2 H]} \frac{G(u(\mathbf{d}))}{(a + |b|)^2} \;\le\; \frac{n}{2} \cdot 4 \left[ \frac{6}{\pi^2} (\ln 2) (2 B_W) + \left(2 M_W^{3/2} \cdot 24 + (6 M_W^{3/2} + 6 M_W^{1/2} L_W) \cdot 6\right) \frac{\ln H}{H} \right] \;=\; \frac{24}{\pi^2}\, B_W\, n \ln 2 + \bigl(168 M_W^{3/2} + 72 M_W^{1/2} L_W\bigr)\, n\, \frac{\ln H}{H}.$$
Combining both terms gives the stated upper bound. $\square$

---

## 4. Exact Grand-Canonical Cavity Identities on 3-Capped Ensembles

Fix any disjoint collections of lines $\mathcal{H}$ ("hard lines", containing $\mathcal{L}_{\mathrm{axis}}$) and $B$ ("active shell lines", with $\mathcal{H} \cap B = \emptyset$). Define the downward-closed family of **3-capped configurations**
$$\mathcal{C} \;:=\; \bigl\{ S \subseteq G_n : X_\ell(S) \le 2 \;\;\forall\, \ell \in \mathcal{H}, \quad\text{and}\quad X_\ell(S) \le 3 \;\;\forall\, \ell \in B \bigr\},$$
where $X_\ell(S) := |S \cap \ell|$. Since $\mathcal{L}_{\mathrm{axis}} \subseteq \mathcal{H}$, every $S \in \mathcal{C}$ satisfies $|S| \le 2 n$. Define the shell triple-line count $W_B(S) := \sum_{\ell \in B} \mathbf{1}_{\{X_\ell(S) = 3\}}$. For any fugacity $z > 0$ and parameter $\tau \in [0, 1)$, define the partition function and grand-canonical probability measure on $\mathcal{C}$:
$$\mathcal{Z}(z, \tau) \;:=\; \sum_{S \in \mathcal{C}} z^{|S|}\, (1 - \tau)^{W_B(S)}, \qquad \pi(S) \;:=\; \frac{z^{|S|}\, (1 - \tau)^{W_B(S)}}{\mathcal{Z}(z, \tau)}.$$
For each $S' \in \mathcal{C}$ and $x \in G_n$, define the 1-point addition activity
$$a_x(S') \;:=\; \mathbf{1}_{\{x \notin S'\}}\, \mathbf{1}_{\{S' \cup \{x\} \in \mathcal{C}\}}\, (1 - \tau)^{W_B(S' \cup \{x\}) - W_B(S')} \;\in\; [0, 1],$$
together with $Z_1(S') := \sum_{x \in G_n} a_x(S')$, $Y(S') := z\, Z_1(S')$, $p_x(S') := a_x(S') / Z_1(S')$ (setting $p_x(S') := 0$ if $Z_1(S') = 0$), and $P_\ell(S') := \sum_{x \in \ell \cap G_n} p_x(S')$ for each line $\ell$. Notice that whenever $Z_1(S') > 0$, $\sum_{x \in G_n} p_x(S') = 1$ and $\|p(S')\|_\infty \le 1 / Z_1(S')$.

**Lemma 4.1 (Geometric Additivity Lemma).** *Let $S' \in \mathcal{C}$ and $\ell_0 \in B$.*
1. *If $X_{\ell_0}(S') = 0$ and $x_1, x_2, x_3 \in \ell_0 \cap G_n$ are distinct, then*
   $$\mathbf{1}_{\{S' \cup \{x_1, x_2, x_3\} \in \mathcal{C}\}}\, (1 - \tau)^{W_B(S' \cup \{x_1, x_2, x_3\}) - W_B(S')} \;=\; (1 - \tau)\, a_{x_1}(S')\, a_{x_2}(S')\, a_{x_3}(S').$$
2. *If $X_{\ell_0}(S') = 1$ and $x_1, x_2 \in (\ell_0 \cap G_n) \setminus S'$ are distinct, then*
   $$\mathbf{1}_{\{S' \cup \{x_1, x_2\} \in \mathcal{C}\}}\, (1 - \tau)^{W_B(S' \cup \{x_1, x_2\}) - W_B(S')} \;=\; (1 - \tau)\, a_{x_1}(S')\, a_{x_2}(S').$$

*Proof.* We prove (1); the proof of (2) is identical. Since $X_{\ell_0}(S') = 0$, we have $x_1, x_2, x_3 \notin S'$. Because two distinct Euclidean lines intersect in at most one point, every line $\ell \neq \ell_0$ satisfies $|\ell \cap \{x_1, x_2, x_3\}| \le 1$.
- For $\ell = \ell_0 \in B$: $X_{\ell_0}(S' \cup \{x_i\}) = 1 \le 3$ (contributing $0$ to $W_B(S' \cup \{x_i\}) - W_B(S')$), while $X_{\ell_0}(S' \cup \{x_1, x_2, x_3\}) = 3 \le 3$ (allowed in $\mathcal{C}$ and contributing $+1$ to $W_B(S' \cup \{x_1, x_2, x_3\}) - W_B(S')$).
- For every $\ell \in \mathcal{H}$: since $\mathcal{H} \cap B = \emptyset$, $\ell \neq \ell_0$, so $|\ell \cap \{x_1, x_2, x_3\}| \le 1$. Hence $X_\ell(S' \cup \{x_1, x_2, x_3\}) \le 2$ holds if and only if $X_\ell(S' \cup \{x_i\}) \le 2$ for every $i \in \{1, 2, 3\}$.
- For every $\ell \in B \setminus \{\ell_0\}$: $|\ell \cap \{x_1, x_2, x_3\}| \le 1$. Hence $X_\ell(S' \cup \{x_1, x_2, x_3\}) \le 3$ holds if and only if $X_\ell(S' \cup \{x_i\}) \le 3$ for every $i \in \{1, 2, 3\}$, and in that event $\mathbf{1}_{\{X_\ell(S' \cup \{x_1, x_2, x_3\}) = 3\}} - \mathbf{1}_{\{X_\ell(S') = 3\}} = \sum_{i = 1}^{3} \bigl(\mathbf{1}_{\{X_\ell(S' \cup \{x_i\}) = 3\}} - \mathbf{1}_{\{X_\ell(S') = 3\}}\bigr)$.

Summing over all $\ell \in B$ gives $W_B(S' \cup \{x_1, x_2, x_3\}) - W_B(S') = 1 + \sum_{i = 1}^{3} \bigl(W_B(S' \cup \{x_i\}) - W_B(S')\bigr)$ whenever $S' \cup \{x_1, x_2, x_3\} \in \mathcal{C}$, yielding (1). In (2), $X_{\ell_0}(S' \cup \{x_i\}) = 2$ still contributes $0$ to $W_B$ while $X_{\ell_0}(S' \cup \{x_1, x_2\}) = 3$ contributes $+1$, and all $\ell \neq \ell_0$ contain at most one of $\{x_1, x_2\}$. $\square$

**Proposition 4.2 (Exact Grand-Canonical Cavity Identities).** *For all $z > 0$ and $\tau \in [0, 1)$,*
$$\mathbb{E}_\pi[|S|] \;=\; \mathbb{E}_{S' \sim \pi}[Y(S')], \tag{GC-0}$$
$$\frac{1}{1 - \tau}\, \mathbb{E}_\pi[W_B] \;=\; \frac{1}{3(1 - \tau)}\, \mathbb{E}_{S' \sim \pi}\!\left[ Y(S') \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 2}} P_{\ell_0}(S') \right], \tag{GC-1}$$
$$\frac{1}{1 - \tau}\, \mathbb{E}_\pi[W_B] \;=\; \frac{1}{6}\, \mathbb{E}_{S' \sim \pi}\!\left[ Y(S')^2 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 1}} \left(P_{\ell_0}(S')^2 - \sum_{x \in \ell_0 \cap G_n} p_x(S')^2\right) \right], \tag{GC-2}$$
$$\frac{1}{1 - \tau}\, \mathbb{E}_\pi[W_B] \;=\; \frac{1}{6}\, \mathbb{E}_{S' \sim \pi}\!\left[ Y(S')^3 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 0}} \left(P_{\ell_0}(S')^3 - 3 P_{\ell_0}(S') \sum_{x \in \ell_0 \cap G_n} p_x(S')^2 + 2 \sum_{x \in \ell_0 \cap G_n} p_x(S')^3\right) \right]. \tag{GC-3}$$

*Proof.* Because $\mathcal{C}$ is downward-closed, removing any subset of $S \in \mathcal{C}$ leaves an element $S' \in \mathcal{C}$.
- For (GC-0): $\mathbb{E}_\pi[|S|] = \sum_{S \in \mathcal{C}} \sum_{x \in S} \pi(S) = \sum_{S' \in \mathcal{C}} \pi(S') \sum_{x \in G_n} z\, a_x(S') = \mathbb{E}_\pi[Y(S')]$.
- For (GC-1): Every pair $(S, \ell_0)$ with $S \in \mathcal{C}$, $\ell_0 \in B$, and $X_{\ell_0}(S) = 3$ has $3$ choices of $x \in S \cap \ell_0$; setting $S' = S \setminus \{x\}$ establishes a bijection with triples $(S', \ell_0, x)$ where $S' \in \mathcal{C}$, $\ell_0 \in B$, $X_{\ell_0}(S') = 2$, $x \in (\ell_0 \cap G_n) \setminus S'$, and $S' \cup \{x\} \in \mathcal{C}$. Since $\pi(S' \cup \{x\}) = \pi(S')\, z\, a_x(S')$ (where $a_x(S')$ already includes the $(1 - \tau)$ factor from $\ell_0$), we get $3 \mathbb{E}_\pi[W_B] = \mathbb{E}_\pi\bigl[Y(S') \sum_{X_{\ell_0}(S') = 2} P_{\ell_0}(S')\bigr]$; dividing by $3(1 - \tau)$ yields (GC-1).
- For (GC-2): Every $(S, \ell_0)$ with $X_{\ell_0}(S) = 3$ has $\binom{3}{2} = 3$ unordered pairs $\{x_1, x_2\} \subset S \cap \ell_0$; removing $\{x_1, x_2\}$ gives a bijection with $(S', \ell_0, \{x_1, x_2\})$ where $X_{\ell_0}(S') = 1$. By Lemma 4.1(2),
  $$3\, \mathbb{E}_\pi[W_B] \;=\; (1 - \tau)\, \mathbb{E}_\pi\!\left[ z^2 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 1}} \sum_{\{x_1, x_2\} \subset \ell_0 \cap G_n} a_{x_1}(S') a_{x_2}(S') \right].$$
  Using $\sum_{\{x_1, x_2\}} a_{x_1} a_{x_2} = \frac{1}{2}\bigl((\sum a_x)^2 - \sum a_x^2\bigr)$ (which vanishes if $Z_1(S') = 0$) and dividing by $3(1 - \tau)$ cancels $(1 - \tau)$ identically and yields (GC-2).
- For (GC-3): Removing all $3$ points $\{x_1, x_2, x_3\} = S \cap \ell_0$ gives a bijection with $(S', \ell_0, \{x_1, x_2, x_3\})$ where $X_{\ell_0}(S') = 0$. By Lemma 4.1(1) and the elementary symmetric identity $\sum_{\{x_1, x_2, x_3\}} a_{x_1} a_{x_2} a_{x_3} = \frac{1}{6}\bigl((\sum a_x)^3 - 3 (\sum a_x)(\sum a_x^2) + 2 \sum a_x^3\bigr)$, dividing by $(1 - \tau)$ cancels $(1 - \tau)$ identically and yields (GC-3). $\square$

As an independent computational sanity check, our supplement verifier `m118_helgason_radon_verify.py` verifies all four identities (GC-0)–(GC-3) by exhaustive enumeration over all $7,128$ states of $\mathcal{C}$ on $G_4$ ($4,812$ clean caps, $6$ active height-1 shell lines) and all $207,135$ states of $\mathcal{C}$ on $G_5$ ($109,536$ clean caps, $12$ hard height-2 lines, $10$ active height-1 shell lines) at $(z, \tau) \in \{(2/3, 1/3),\, (3/4, 3/5)\}$ in **exact integer arithmetic** (literally zero residual after clearing denominators).

**Lemma 4.3 (Global Diagonal-Subtraction Bounds).** *Let $B = \mathcal{L}_{\ge 3}(H_{r - 1}, H_r]$ with $|\mathcal{D}(H_{r - 1}, H_r]| \le 2 H_r^2$. For every $S' \in \mathcal{C}$ and every $\varepsilon \in (0, 1)$:*
1. $$\frac{1}{6}\, Y(S')^3 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 0}} \left(P_{\ell_0}^3 - 3 P_{\ell_0} \sum_{x \in \ell_0} p_x^2 + 2 \sum_{x \in \ell_0} p_x^3\right) \;\ge\; \frac{1 - \varepsilon / 2}{6}\, Y(S')^3 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 0}} P_{\ell_0}^3 \;-\; \frac{3}{2 \varepsilon}\, (H_r z)^2\, Y(S').$$
2. $$\frac{1}{6}\, Y(S')^2 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 1}} \left(P_{\ell_0}^2 - \sum_{x \in \ell_0} p_x^2\right) \;\ge\; \frac{1}{12}\, Y(S')^2 \sum_{\substack{\ell_0 \in B \\ X_{\ell_0}(S') = 1}} P_{\ell_0}^2 \;-\; \frac{1}{3}\, n\, (H_r z)^2.$$

*Proof.* If $Z_1(S') = 0$, both sides of (1) and (2) vanish (with nonpositive subtracted term on the RHS), so assume $Z_1(S') > 0$ and hence $\|p(S')\|_\infty \le 1 / Z_1(S')$.

For (1), $\sum_{x \in \ell_0} p_x^3 \ge 0$ and $\sum_{x \in \ell_0} p_x^2 \le \|p\|_\infty P_{\ell_0}$. By AM–GM,
$$3 \|p\|_\infty P_{\ell_0}^2 \;=\; 2 \left(\sqrt{\frac{\varepsilon}{2}}\, P_{\ell_0}^{3/2}\right) \left(\frac{3}{\sqrt{2 \varepsilon}}\, \|p\|_\infty P_{\ell_0}^{1/2}\right) \;\le\; \frac{\varepsilon}{2}\, P_{\ell_0}^3 + \frac{9}{2 \varepsilon}\, \|p\|_\infty^2\, P_{\ell_0}.$$
For each direction $\mathbf{d} \in \mathcal{D}(H_{r - 1}, H_r]$, the lines $\ell_{\mathbf{d}, k}$ partition $G_n$, so $\sum_k P_{\ell_{\mathbf{d}, k}} = 1$. Summing over all $\ell_0 \in B$ with $X_{\ell_0}(S') = 0$ therefore gives $\sum_{\ell_0} \frac{9}{2 \varepsilon} \|p\|_\infty^2 P_{\ell_0} \le \frac{9}{2 \varepsilon Z_1^2} |\mathcal{D}(H_{r - 1}, H_r]| \le \frac{9 H_r^2}{\varepsilon Z_1^2}$. Multiplying by $\frac{1}{6} Y^3 = \frac{1}{6} z^2 Z_1^2 Y$ yields $\frac{3}{2 \varepsilon} (H_r z)^2 Y$.

For (2), $\sum_{x \in \ell_0} p_x^2 \le \|p\|_\infty P_{\ell_0} \le \frac{1}{2} P_{\ell_0}^2 + \frac{1}{2} \|p\|_\infty^2$. Every line $\ell_0 \in B$ with $X_{\ell_0}(S') = 1$ contains a unique point of $S'$, and in each direction $\mathbf{d} \in \mathcal{D}(H_{r - 1}, H_r]$ each point of $S'$ lies on exactly one line, so $\#\{\ell_0 \in B : X_{\ell_0}(S') = 1\} \le |S'|\, |\mathcal{D}(H_{r - 1}, H_r]| \le (2 n)(2 H_r^2) = 4 n H_r^2$. Multiplying $\frac{1}{2} \|p\|_\infty^2 \cdot 4 n H_r^2 \le \frac{2 n H_r^2}{Z_1^2}$ by $\frac{1}{6} Y^2 = \frac{1}{6} z^2 Z_1^2$ cancels $Z_1^2$ identically and yields $\frac{1}{3} n (H_r z)^2$. $\square$

---

## 5. Proof of Theorem 1 and Corollary 1

Fix an admissible weight function $W : [-1, 1]^2 \to [0, M_W]$ with Lipschitz constant $L_W$, $D_{\min} > 0$, $B_W > 0$, $C_0 := C_0(W) = \frac{4 D_{\min}^3}{\pi^2 B_W^2}$, $\gamma_W := \frac{2}{3\sqrt{3 C_0}}$, and $c_* := (3 C_0)^{-1/2}$. Notice first that testing $W$ against the uniform probability density $\rho \equiv \frac{1}{4}$ on $[-1, 1]^2$ (whose exact cubic-Radon energy is $\frac{3}{\pi^2}$, as shown in Section 6.1) implies $C_0 \le \frac{3}{\pi^2}$, and hence $\gamma_W \ge \frac{2\pi}{9} > 0.698 > \frac{1}{2}$.

Choose an explicit threshold $n_0(W) \ge 16$ sufficiently large that all small-parameter inequalities stated below hold for all $n \ge n_0(W)$; for $16 \le n < n_0(W)$, Theorem 1 holds trivially by taking $K_W$ sufficiently large (since $|\mathcal{A}(G_n)| \le 2^{n^2}$).

### 5.1. Dyadic Shell Setup and Exact Telescoping

Fix $n \ge n_0(W)$ and a slope parameter $u_0 \in [0, 1)$, together with a fugacity buffer $K \ge \ln n$ (we will take $K := \ln n$ for Part 1 with $u_0 = 0$, and $K := (\ln n)^{4/3}$ for Part 2 with $1 - u_0 \ge 3 C_0 (\ln n)^{-2/3}$). Set
$$\varepsilon \;:=\; \frac{1}{\ln n}, \qquad r_0 \;:=\; \left\lceil \log_2\!\left(C_1 (\ln n)^{3/2}\right) \right\rceil + 1, \qquad r_{\max} \;:=\; \left\lfloor \log_2\!\left(\frac{n - 1}{3}\right) \right\rfloor,$$
where $C_1 = C_1(W) \ge 100$ is a constant depending only on $W$ chosen large enough so that $H_{r_0 - 1} = 2^{r_0 - 1} \ge C_1 (\ln n)^{3/2}$ satisfies
$$\frac{C_1^2 D_0}{9 M_W} \;\ge\; 4 C_0 \ln 2, \qquad \frac{C_1^2 D_0^2}{72 M_W^2} \;\ge\; 2 C_0 \ln 2, \qquad D_0 \;:=\; \frac{24}{\pi^2}\, D_{\min}\, \ln 2. \tag{5.1}$$
For every integer $r \in \{r_0, r_0 + 1, \dots, r_{\max}\}$, let $H_r := 2^r$, $B_r := \mathcal{L}_{\ge 3}(H_{r - 1}, H_r]$, $\mathcal{H}_r := \mathcal{L}_{\mathrm{axis}} \cup \mathcal{L}_{\ge 3}(H_r, n]$, and define the hard and 3-capped families
$$\mathcal{A}_{\mathrm{hard}}^{(r)} \;:=\; \bigl\{S \subseteq G_n : X_\ell(S) \le 2 \;\;\forall\, \ell \in \mathcal{H}_r\bigr\}, \qquad \mathcal{C}^{(r)} \;:=\; \bigl\{S \in \mathcal{A}_{\mathrm{hard}}^{(r)} : X_\ell(S) \le 3 \;\;\forall\, \ell \in B_r\bigr\}.$$
Define the dyadic fugacity curve and log-partition function on the closed interval $\tau \in [0, 1]$ by
$$z_r(\tau) \;:=\; \frac{n^{-u_0}}{K\, H_r^{1 - u_0}}\, 2^{(1 - u_0)\tau}, \qquad F_r(\tau) \;:=\; \ln \sum_{S \in \mathcal{C}^{(r)}} z_r(\tau)^{|S|}\, (1 - \tau)^{W_{B_r}(S)} \tag{5.2}$$
(with the convention $0^0 = 1$ at $\tau = 1$). Because $\emptyset \in \mathcal{A}(G_n) \subseteq \mathcal{C}^{(r)}$ contributes $1 > 0$ at every $\tau \in [0, 1]$, $F_r$ is continuous on $[0, 1]$ and $C^\infty$ on $[0, 1)$, with exact derivative
$$F_r'(\tau) \;=\; (1 - u_0)(\ln 2)\, \mathbb{E}_\pi[|S|] \;-\; \frac{1}{1 - \tau}\, \mathbb{E}_\pi[W_{B_r}] \qquad (\tau \in [0, 1)). \tag{5.3}$$
Observe the two key algebraic features of (5.2):
1. **Band-I control:** Since $H_r \le H_{r_{\max}} \le \frac{n - 1}{3} < n$ and $u_0 \in [0, 1)$,
   $$H_r\, z_r(\tau) \;=\; \frac{2^{(1 - u_0)\tau}}{K} \left(\frac{H_r}{n}\right)^{u_0} \;\le\; \frac{2}{K} \qquad \forall\, \tau \in [0, 1]. \tag{5.4}$$
2. **Exact top-down telescoping:** At $\tau = 1$, $(1 - \tau)^{W_{B_r}(S)} = \mathbf{1}_{\{W_{B_r}(S) = 0\}}$, which restricts $\mathcal{C}^{(r)}$ to $\mathcal{A}_{\mathrm{hard}}^{(r - 1)}$, while $z_r(1) = \frac{n^{-u_0}}{K (H_r / 2)^{1 - u_0}} = z_{r - 1}(0)$. Since $\mathcal{C}^{(r - 1)} \subseteq \mathcal{A}_{\mathrm{hard}}^{(r - 1)}$, we have for every $r \in \{r_0 + 1, \dots, r_{\max}\}$:
   $$F_{r - 1}(0) \;=\; \ln \sum_{S \in \mathcal{C}^{(r - 1)}} z_{r - 1}(0)^{|S|} \;\le\; \ln \sum_{S \in \mathcal{A}_{\mathrm{hard}}^{(r - 1)}} z_r(1)^{|S|} \;=\; F_r(1). \tag{5.5}$$
Summing $F_r(1) - F_r(0) = \int_0^1 F_r'(\tau)\, d\tau$ over $r = r_0, \dots, r_{\max}$ and applying (5.5) yields
$$F_{r_0}(1) \;\le\; F_{r_{\max}}(0) + \sum_{r = r_0}^{r_{\max}} \int_0^1 F_r'(\tau)\, d\tau. \tag{5.6}$$

### 5.2. Pointwise Four-Case Derivative Bound

Fix $r \in \{r_0, \dots, r_{\max}\}$ and $\tau \in [0, 1)$, and set $q := \frac{1}{n} \mathbb{E}_\pi[|S|] \in [0, 2]$.

**Subcase A ($q \le \frac{1}{2}\sqrt{1 - u_0}$).** Dropping the nonpositive term $-\frac{1}{1 - \tau}\mathbb{E}_\pi[W_{B_r}]$ in (5.3) and using $\frac{1}{2} < \gamma_W$ gives immediately
$$F_r'(\tau) \;\le\; (1 - u_0) q\, n \ln 2 \;\le\; \frac{1}{2}(1 - u_0)^{3/2}\, n \ln 2 \;<\; \gamma_W (1 - u_0)^{3/2}\, n \ln 2.$$

**Subcase B ($q > \frac{1}{2}\sqrt{1 - u_0}$).** Define $y(S') := \frac{Y(S')}{q n} \ge 0$, so by Proposition 4.2 (GC-0), $\mathbb{E}_\pi[y(S')] = 1$. Form the exact convex combination with weight $\eta := \varepsilon = \frac{1}{\ln n} \in (0, 1/4)$:
$$\frac{1}{1 - \tau}\, \mathbb{E}_\pi[W_{B_r}] \;=\; (1 - 2\varepsilon)\,\text{(GC-3)} + \varepsilon\,\text{(GC-2)} + \varepsilon\,\text{(GC-1)}.$$
In (GC-1), $\frac{1}{1 - \tau} \ge 1$. Applying Lemma 4.3 to (GC-3) and (GC-2), taking expectations with $\mathbb{E}_\pi[Y] = q n \le 2 n$, and using (5.4) ($H_r z_r(\tau) \le 2 / K$) gives
$$\frac{1}{1 - \tau}\, \mathbb{E}_\pi[W_{B_r}] \;\ge\; \mathbb{E}_\pi[\Phi_r(S')] \;-\; \left(\frac{12}{\varepsilon K^2} + \frac{4 \varepsilon}{3 K^2}\right) n, \tag{5.7}$$
where, pointwise for every $S' \in \mathcal{C}^{(r)}$,
$$\Phi_r(S') \;:=\; \frac{(1 - 2\varepsilon)(1 - \varepsilon / 2)}{6}\, Y(S')^3 \sum_{\substack{\ell \in B_r \\ X_\ell(S') = 0}} P_\ell^3 \;+\; \frac{\varepsilon}{12}\, Y(S')^2 \sum_{\substack{\ell \in B_r \\ X_\ell(S') = 1}} P_\ell^2 \;+\; \frac{\varepsilon}{3}\, Y(S') \sum_{\substack{\ell \in B_r \\ X_\ell(S') = 2}} P_\ell \;\ge\; 0.$$

Set $\Omega_0 := \frac{24}{\pi^2} B_W\, n \ln 2$ and $\delta_{\mathrm{M}}(r) := C_2(W) \frac{\ln H_{r - 1}}{H_{r - 1}}$, where $C_2(W) := \max\!\left(\frac{C_W}{D_0},\, \frac{C_W' + 3 M_W^{1/2} L_W}{\Omega_0 / n}\right)$ so that Lemmas 3.3 and 3.4 yield $D^{(r)}(x, y) \ge D_0 (1 - \delta_{\mathrm{M}}(r))$ for all $(x, y) \in G_n$ and $\Omega^{(r)}_{3/2} \le \Omega_0 (1 + \delta_{\mathrm{M}}(r))$. Set also
$$\delta_{\mathrm{short}} \;:=\; \frac{40 M_W}{D_0\, K \sqrt{1 - u_0}}, \qquad \theta(r) \;:=\; \frac{(1 - 2\varepsilon)(1 - \varepsilon / 2)\bigl(1 - \delta_{\mathrm{M}}(r) - \delta_{\mathrm{short}} - 2\varepsilon\bigr)^3}{\bigl(1 + \delta_{\mathrm{M}}(r)\bigr)^2}.$$
(For $n \ge n_0(W)$, our choice of $K$ ensures $\delta_{\mathrm{short}} \le C_3(W) \varepsilon$ and $\theta(r) \in (1/2, 1]$.)

We claim that **for every single configuration $S' \in \mathcal{C}^{(r)}$**,
$$\Phi_r(S') \;\ge\; \theta(r)\, C_0\, q^3\, n \ln 2 \cdot \bigl(3 y(S') - 2\bigr). \tag{5.8}$$
To prove (5.8), recall the three elementary inequalities valid for **all** real $y \ge 0$:
$$y^3 \;\ge\; 3 y - 2, \qquad y^2 \;\ge\; \frac{2}{3}(3 y - 2), \qquad y \;\ge\; \frac{1}{3}(3 y - 2), \tag{5.9}$$
which follow from $y^3 - (3 y - 2) = (y - 1)^2(y + 2) \ge 0$, $\frac{3}{2} y^2 - (3 y - 2) = \frac{3}{2}(y - 1)^2 + \frac{1}{2} > 0$, and $3 y - (3 y - 2) = 2 > 0$. We split into four exhaustive cases for $S'$:

- **Case 0 ($y(S') \le \frac{2}{3}$).** Then $3 y(S') - 2 \le 0$ while $\Phi_r(S') \ge 0$, so (5.8) holds trivially.

- **Now assume $y(S') > \frac{2}{3}$.** Then $Z_1(S') = \frac{q n\, y(S')}{z_r(\tau)} > \frac{\sqrt{1 - u_0}\, n}{3 z_r(\tau)} > 0$. Since $P_\ell(S') = 0$ on every line $\ell \in B_r$ with $X_\ell(S') = 3$ (as adding any point violates $\mathcal{C}^{(r)}$), decomposing $\sum_{x \in G_n} p_x D^{(r)}(x)$ by line occupancy gives
  $$D_0 (1 - \delta_{\mathrm{M}}(r)) \;\le\; \sum_{x \in G_n} p_x D^{(r)}(x) \;=\; \Sigma_0 + \Sigma_1 + \Sigma_2 + \Sigma_{\mathrm{short}},$$
  where $\Sigma_j := \sum_{\ell \in B_r : X_\ell(S') = j} \omega(\ell) P_\ell$ ($j = 0, 1, 2$) and $\Sigma_{\mathrm{short}} := \sum_{\ell \in \mathcal{L}_{\le 2}(H_{r - 1}, H_r]} \omega(\ell) P_\ell$. By Lemma 3.1 (since $H_r \le \frac{n - 1}{3}$) and $\omega(\mathbf{d}, k) \le M_W / h(\mathbf{d})^2$,
  $$\Sigma_{\mathrm{short}} \;\le\; \sum_{\mathbf{d} \in \mathcal{D}(H_{r - 1}, H_r]} \frac{M_W}{h(\mathbf{d})^2} \cdot 10 h(\mathbf{d})^2\, \|p\|_\infty \;\le\; \frac{20 M_W H_r^2}{Z_1(S')} \;\le\; \frac{60 M_W}{\sqrt{1 - u_0}} \cdot \frac{H_r^2 z_r(\tau)}{n}.$$
  By (5.2), $\frac{H_r^2 z_r(\tau)}{n} = \frac{2^{(1 - u_0)\tau}}{K}\left(\frac{H_r}{n}\right)^{1 + u_0} \le \frac{2}{K} \cdot \frac{1}{3} = \frac{2}{3 K}$, so $\Sigma_{\mathrm{short}} \le \frac{40 M_W}{K \sqrt{1 - u_0}} = D_0\, \delta_{\mathrm{short}}$.

- **Case 1 ($\Sigma_2 \ge \varepsilon D_0$).** Since $\omega(\ell) \le M_W / H_{r - 1}^2$ for every $\ell \in B_r$, we have $\sum_{X_\ell = 2} P_\ell \ge \frac{H_{r - 1}^2}{M_W} \Sigma_2$. Using the third term of $\Phi_r(S')$, $Y(S') = q n y(S')$, $y \ge \frac{1}{3}(3 y - 2)$ from (5.9), $H_{r - 1} \ge C_1 \varepsilon^{-3/2} \ge C_1 \varepsilon^{-1}$, $q \le 2$, and (5.1):
  $$\Phi_r(S') \;\ge\; \frac{\varepsilon H_{r - 1}^2}{3 M_W}\, \Sigma_2\, q n y \;\ge\; \frac{\varepsilon^2 H_{r - 1}^2 D_0}{9 M_W}\, q n (3 y - 2) \;\ge\; \frac{C_1^2 D_0}{9 M_W} \cdot \frac{q^3}{4}\, n (3 y - 2) \;\ge\; C_0 q^3\, n \ln 2 \cdot (3 y - 2),$$
  which proves (5.8) since $\theta(r) \le 1$.

- **Case 2 ($\Sigma_1 \ge \varepsilon D_0$).** By Cauchy–Schwarz, $\Sigma_1^2 \le \bigl(\sum_{X_\ell = 1} P_\ell^2\bigr)\bigl(\sum_{X_\ell = 1} \omega(\ell)^2\bigr)$. Since at most $|S'| \le 2 n$ lines in each direction $\mathbf{d}$ have $X_\ell(S') = 1$ and $|\{\mathbf{d} : h(\mathbf{d}) = h\}| \le 4 h$,
  $$\sum_{\substack{\ell \in B_r \\ X_\ell(S') = 1}} \omega(\ell)^2 \;\le\; 2 n M_W^2 \sum_{h = H_{r - 1} + 1}^{\infty} \frac{4 h}{h^4} \;\le\; 8 n M_W^2 \int_{H_{r - 1}}^{\infty} t^{-3}\, dt \;=\; \frac{4 M_W^2\, n}{H_{r - 1}^2}.$$
  Using the second term of $\Phi_r(S')$, $Y^2 = q^2 n^2 y^2$, $y^2 \ge \frac{2}{3}(3 y - 2)$ from (5.9), $H_{r - 1} \ge C_1 \varepsilon^{-3/2}$, $q \le 2$, and (5.1):
  $$\Phi_r(S') \;\ge\; \frac{\varepsilon H_{r - 1}^2}{48 M_W^2}\, \Sigma_1^2\, q^2 n y^2 \;\ge\; \frac{\varepsilon^3 H_{r - 1}^2 D_0^2}{72 M_W^2}\, q^2 n (3 y - 2) \;\ge\; \frac{C_1^2 D_0^2}{72 M_W^2} \cdot \frac{q^3}{2}\, n (3 y - 2) \;\ge\; C_0 q^3\, n \ln 2 \cdot (3 y - 2),$$
  proving (5.8).

- **Case 3 ($\Sigma_1 < \varepsilon D_0$ and $\Sigma_2 < \varepsilon D_0$).** Then $\Sigma_0 \ge D_0 \bigl(1 - \delta_{\mathrm{M}}(r) - \delta_{\mathrm{short}} - 2\varepsilon\bigr) > 0$. By Hölder's inequality with exponents $(3, 3/2)$, $\Sigma_0 = \sum_{X_\ell = 0} \omega(\ell) P_\ell \le \bigl(\sum_{X_\ell = 0} P_\ell^3\bigr)^{1/3} (\Omega^{(r)}_{3/2})^{2/3}$, so $\sum_{X_\ell = 0} P_\ell^3 \ge \Sigma_0^3 / (\Omega^{(r)}_{3/2})^2$. Substituting into the first term of $\Phi_r(S')$ and using $y^3 \ge 3 y - 2$ from (5.9) and $\frac{1}{6} \frac{D_0^3}{(\Omega_0 / n)^2} = \frac{1}{6} \cdot \frac{24}{\pi^2} \frac{D_{\min}^3}{B_W^2} \ln 2 = C_0 \ln 2$ gives
  $$\Phi_r(S') \;\ge\; \frac{(1 - 2\varepsilon)(1 - \varepsilon / 2)}{6}\, (q n)^3\, \frac{\Sigma_0^3}{(\Omega^{(r)}_{3/2})^2}\, y^3 \;\ge\; \theta(r)\, C_0\, q^3\, n \ln 2 \cdot (3 y - 2),$$
  completing the proof of (5.8) in all four cases.

Taking $\mathbb{E}_\pi[\cdot]$ in (5.8) uses $\mathbb{E}_\pi[3 y(S') - 2] = 3 \cdot 1 - 2 = 1$. Substituting into (5.7) and (5.3) gives, in both Subcases A and B,
$$F_r'(\tau) \;\le\; \Bigl((1 - u_0)\, q - \theta(r)\, C_0\, q^3\Bigr) n \ln 2 + \frac{14}{\varepsilon K^2}\, n \;\le\; \theta(r)^{-1/2}\, (1 - u_0)^{3/2}\, \gamma_W\, n \ln 2 + \frac{14}{\varepsilon K^2}\, n, \tag{5.10}$$
since $\max_{q \ge 0} \bigl((1 - u_0) q - \theta C_0 q^3\bigr) = \theta^{-1/2} (1 - u_0)^{3/2} \frac{2}{3\sqrt{3 C_0}} = \theta^{-1/2}(1 - u_0)^{3/2} \gamma_W$.

### 5.3. Integration, Endpoints, and Legendre Optimization

Integrate (5.10) over $\tau \in [0, 1]$ and sum over $r = r_0, \dots, r_{\max}$ in (5.6):
1. **Main term:** $(r_{\max} - r_0 + 1) \ln 2 = \ln(H_{r_{\max}} / H_{r_0 - 1}) \le \ln\!\left(\frac{n}{3 C_1 (\ln n)^{3/2}}\right) = \ln n - \frac{3}{2} \ln\ln n + O_W(1)$.
2. **Error sums:** Whenever $t(r) := \frac{17}{2}\varepsilon + 3 \delta_{\mathrm{short}} + 5 \delta_{\mathrm{M}}(r) \le \frac{1}{2}$ (which holds for all $r \ge r_0$ and $n \ge n_0(W)$), we have $\theta(r) \ge 1 - t(r)$ and hence $\theta(r)^{-1/2} \le (1 - t(r))^{-1/2} \le 1 + t(r)$ (since $(1 + t)^2(1 - t) = 1 + t - t^2 - t^3 \ge 1$ on $[0, 1/2]$). Since $r_{\max} - r_0 + 1 \le \log_2 n$, summing $\varepsilon n \ln 2$ and $\delta_{\mathrm{short}} n \ln 2$ (using $\delta_{\mathrm{short}} = O_W(\varepsilon)$) over at most $\log_2 n$ shells contributes $O_W(n)$; summing $\delta_{\mathrm{M}}(r) n \ln 2 = O_W(n \frac{\ln H_{r - 1}}{H_{r - 1}})$ over dyadic $H_{r - 1} \ge H_{r_0 - 1}$ converges geometrically to $o(n)$; and summing $\frac{14}{\varepsilon K^2} n \le \frac{14}{\ln n} n$ over $\log_2 n$ shells contributes $O(n)$.
3. **Top boundary:** Since $H_{r_{\max}} > \frac{n - 1}{6} \ge \frac{n}{12}$, we have $z_{r_{\max}}(0) = \frac{1}{K n}(n / H_{r_{\max}})^{1 - u_0} \le \frac{12}{K n}$, and hence
   $$F_{r_{\max}}(0) \;\le\; \ln \sum_{m = 0}^{2 n} \binom{n^2}{m} \left(\frac{12}{K n}\right)^m \;\le\; \ln \sum_{m = 0}^{2 n} \frac{(12 n / K)^m}{m!} \;\le\; \frac{12 n}{K} \;=\; o(n).$$

Combining 1–3 in (5.6) yields the master grand-canonical bound:
$$F_{r_0}(1) \;\le\; (1 - u_0)^{3/2}\, \gamma_W\, n \left(\ln n - \frac{3}{2}\ln\ln n\right) + O_W(n). \tag{5.11}$$

**Proof of Part 1 (Total and maximal caps).** Take $u_0 = 0$ and $K = \ln n$ (so $\delta_{\mathrm{short}} = \frac{40 M_W}{D_0} \varepsilon$). At the bottom endpoint, $z_{r_0}(1) = \frac{1}{K H_{r_0 - 1}}$ satisfies $\frac{1}{2 C_1 (\ln n)^{5/2}} < z_{r_0}(1) < 1$. Because $\mathcal{A}(G_n) \subseteq \mathcal{A}_{\mathrm{hard}}^{(r_0 - 1)}$ and every $S \in \mathcal{A}(G_n)$ has $|S| \le 2 n$,
$$|\mathcal{A}(G_n)| \cdot z_{r_0}(1)^{2 n} \;\le\; \sum_{S \in \mathcal{A}(G_n)} z_{r_0}(1)^{|S|} \;\le\; e^{F_{r_0}(1)}.$$
Taking logarithms and applying (5.11) gives
$$\ln |\mathcal{A}(G_n)| \;\le\; \gamma_W\, n \ln n + \left(5 - \frac{3}{2}\gamma_W\right) n \ln\ln n + O_W(n) \;\le\; \gamma_W\, n \ln n + 4\, n \ln\ln n + O_W(n)$$
(since $\gamma_W > \frac{2\pi}{9} > 0.698 \implies 5 - \frac{3}{2}\gamma_W < 3.96 < 4$). Since $\mathcal{M}(G_n) \subseteq \mathcal{A}(G_n)$, Part 1 follows.

**Proof of Part 2 (Uniform prescribed-size curve).** Fix any integer $m \in \{0, 1, \dots, 2 n\}$ and write $c := m / n \in [0, 2]$.
- If $c \le (\ln n)^{-1/3}$, then $C_0 c^3\, n \ln n \le C_0 n$, so the trivial binomial bound $\ln |\mathcal{A}_m(G_n)| \le \ln \binom{n^2}{m} \le c n \ln n + n \le (c - C_0 c^3) n \ln n + (1 + C_0) n$ (using $m \ln(e n^2 / m) = c n \ln n + c n \ln(e / c) \le c n \ln n + n$ for $m \ge 1$, and trivially $0$ for $m = 0$) already implies Part 2.
- If $c \in ((\ln n)^{-1/3}, 2]$, set $K := (\ln n)^{4/3}$ and choose $u_0 := \max(0,\, 1 - 3 C_0 c^2) \in [0, 1)$. Then $1 - u_0 = \min(1, 3 C_0 c^2) \ge 3 C_0 (\ln n)^{-2/3}$, so $\delta_{\mathrm{short}} = \frac{40 M_W}{D_0 K \sqrt{1 - u_0}} \le \frac{40 M_W}{D_0 \sqrt{3 C_0}}\, \varepsilon = O_W(\varepsilon)$, and hence (5.11) holds uniformly across all such $c$. At the bottom endpoint, $z_{r_0}(1) = \frac{n^{-u_0}}{K H_{r_0 - 1}^{1 - u_0}} \ge \frac{n^{-u_0}}{2 C_1 (\ln n)^{17/6}}$. From $|\mathcal{A}_m(G_n)|\, z_{r_0}(1)^m \le e^{F_{r_0}(1)}$ and (5.11),
$$\ln |\mathcal{A}_m(G_n)| \;\le\; \Bigl(u_0 c + (1 - u_0)^{3/2} \gamma_W\Bigr) n \ln n + \frac{17}{3}\, n \ln\ln n + O_W(n).$$
When $c \in ((\ln n)^{-1/3}, c_*]$, substituting $1 - u_0 = 3 C_0 c^2$ gives
$$u_0 c + (1 - u_0)^{3/2} \gamma_W \;=\; (1 - 3 C_0 c^2) c + (3 C_0 c^2)^{3/2} \cdot \frac{2}{3\sqrt{3 C_0}} \;=\; c - C_0 c^3.$$
When $c \in [c_*, 2]$, $u_0 = 0$ gives $\gamma_W$. Since $\frac{17}{3} < 6$, this establishes Part 2 uniformly for all $m \in \{0, 1, \dots, 2 n\}$. $\square$

**Proof of Corollary 1.** Take $W(u, w) \equiv 2$ ($M_W = 2$, $L_W = 0$). Then $D_W(X, Y) \equiv 1$ ($D_{\min} = 1$), $B_W = \frac{1}{2} \int_0^1 \int_0^1 2^{3/2}\, du\, dw = \sqrt{2}$, $C_0(2) = \frac{4 \cdot 1^3}{\pi^2 \cdot 2} = \frac{2}{\pi^2}$, $\gamma_2 = \frac{\pi \sqrt{2}}{3\sqrt{3}} = \frac{\pi\sqrt{6}}{9}$, and $c_*(2) = \frac{\pi}{\sqrt{6}}$. Applying Theorem 1 yields Corollary 1 immediately. $\square$

---

## 6. Exact-Rational Helgason Cubic-Radon Dual Certificate (Proof of Theorem 2)

### 6.1. Primal-Dual Equivalence for the Cubic Radon Functional

For any nonnegative probability density $\rho \in L^1([-1, 1]^2)$ ($\iint_{[-1, 1]^2} \rho(X, Y)\, dX\, dY = 1$), let $R_\pm \rho(u, \cdot) \in L^1([-1, 1])$ ($u \in (-1, 1)$) denote the pushforward probability densities of the linear projections $(X, Y) \mapsto \frac{(1 + u) X \pm (1 - u) Y}{2}$ under $\rho(X, Y)\, dX\, dY$, characterized by
$$\int_{-1}^{1} \phi(w)\, R_\pm \rho(u, w)\, dw \;=\; \iint_{[-1, 1]^2} \phi\!\left(\frac{(1 + u) X \pm (1 - u) Y}{2}\right) \rho(X, Y)\, dX\, dY$$
for every bounded measurable $\phi : [-1, 1] \to \mathbb{R}$, and define the **cubic Radon energy**
$$J[\rho] \;:=\; \int_{-1}^{1} \int_{-1}^{1} \bigl(R_+\rho(u, w)^3 + R_-\rho(u, w)^3\bigr)\, du\, dw, \qquad C[\rho] \;:=\; \frac{2}{\pi^2}\, J[\rho].$$
For the uniform density $\rho \equiv \frac{1}{4}$, $R_+(u, w)$ ($u \in [0, 1]$) is a trapezoid of height $\frac{1}{1 + u}$ on $|w| \le u$ tapering linearly to $0$ at $|w| = 1$, giving $\int_{-1}^1 R_+(u, w)^3\, dw = \frac{1 + 3 u}{2(1 + u)^3}$, $\int_0^1 \frac{1 + 3 u}{2(1 + u)^3}\, du = \frac{3}{8}$, $J[1/4] = 4 \cdot \frac{3}{8} = \frac{3}{2}$, and $C[1/4] = \frac{3}{\pi^2}$—matching Guy and Kelly's exact uniform constant [2].

By Fubini's theorem, for any admissible even weight $W \ge 0$ with $D_W \ge D_{\min}$ and $B_W = \frac{1}{2} \int_0^1 \int_0^1 W(u, w)^{3/2}\, du\, dw$,
$$D_{\min} \;\le\; \iint_{[-1, 1]^2} \rho(X, Y)\, D_W(X, Y)\, dX\, dY \;=\; \frac{1}{8} \int_{-1}^{1} \int_{-1}^{1} W(u, w)\bigl(R_+\rho(u, w) + R_-\rho(u, w)\bigr)\, du\, dw.$$
Applying Hölder's inequality with exponents $(3, 3/2)$ and using $\int_{-1}^1 \int_{-1}^1 W^{3/2}\, du\, dw = 4 \int_0^1 \int_0^1 W^{3/2}\, du\, dw = 8 B_W$ gives
$$D_{\min} \;\le\; \frac{1}{8}\, J[\rho]^{1/3}\, (16 B_W)^{2/3} \;=\; 2^{-1/3}\, J[\rho]^{1/3}\, B_W^{2/3} \implies J[\rho] \;\ge\; \frac{2 D_{\min}^3}{B_W^2}, \qquad C[\rho] \;\ge\; \frac{4 D_{\min}^3}{\pi^2 B_W^2} \;=\; C_0(W). \tag{6.1}$$
Crucially, numerical primal minimization of $J[\rho]$ over nonnegative densities $\rho \ge 0$ on $[-1, 1]^2$ (on a $24 \times 24$ grid) yields $J^* \approx 1.3000$, $C^* \approx 0.2634$, $\gamma^* \approx 0.7499$ at a unique minimizer $\rho^*(X, Y)$ that is **strictly positive everywhere** on $[-1, 1]^2$ ($\min \rho^* \approx 0.097 > 0$, peaked smoothly near the four corners). Unlike the $2 n$-cap variational problem (where line capacity $\le 2$ carves an interior void [10]), here $c^* \approx 1.125 \ll 2$, so the nonnegativity constraint $\rho \ge 0$ is strictly inactive everywhere. By complementary slackness, the dual constraint $D_Z(X, Y) \equiv 1$ on $[-1, 1]^2$ (the Helgason range-orthogonality / nullspace affine subspace [11]) has **zero duality gap** for the unconstrained cubic-Radon functional.

### 6.2. Exact Rational Polynomial Certificate and Verification Protocol

We construct a symmetric even-Legendre polynomial of degree $2 L = 48$ ($L = 24$) in each variable:
$$Z(u, w) \;=\; \sum_{l = 0}^{L} \sum_{j = 0}^{L} c_{l, j}\, P_{2l}(u)\, P_{2j}(w), \qquad c_{l, j} \in \mathbb{Q}, \tag{6.2}$$
where $P_k$ is the standard Legendre polynomial normalized by $P_k(1) = 1$, and set $W(u, w) := \max(Z(u, w), 0)$. Because $Z$ is a polynomial on $[-1, 1]^2$ and $x \mapsto \max(x, 0)$ is $1$-Lipschitz, $W$ is automatically nonnegative, even in both coordinates, bounded, and Lipschitz continuous, and satisfies $D_W(X, Y) \ge D_Z(X, Y)$ pointwise on $[-1, 1]^2$.

Our standalone, zero-dependency Python verifier `m118_helgason_radon_verify.py` (using only Python standard-library modules and exact arbitrary-precision integer/rational arithmetic) independently certifies all four components of Theorem 2:

1. **Exact rational bounds on $\pi$ and $\sqrt{3}$.** Using Machin's identity $\frac{\pi}{4} = 4 \arctan\frac{1}{5} - \arctan\frac{1}{239}$ and the alternating Taylor series remainder bound ($9$ terms for $\arctan\frac{1}{5}$, giving an upper bound; $4$ terms for $\arctan\frac{1}{239}$, giving a lower bound), the verifier certifies in exact rational arithmetic that $\pi < \pi_{\mathrm{hi}} := \frac{314\,159\,265\,359}{10^{11}}$, and directly verifies $s_{3,\mathrm{lo}}^2 < 3$ for $s_{3,\mathrm{lo}} := \frac{173\,205\,080\,756}{10^{11}}$.
2. **Exact polynomial identity $D_Z(X, Y) \equiv 1$.** Expanding $D_Z(X, Y)$ symbolically in the monomial basis $X^{2 a} Y^{2 b}$ ($a + b \le 24$) from the exact rational Legendre coefficients $c_{l, j}$ (shared integer denominator of $1710$ bits obtained by exact rational RREF over $\mathbb{Q}$ of the rank-$169$ backprojection matrix), the verifier proves $D_Z(X, Y) \equiv 1$ **identically in $\mathbb{Q}[X, Y]$** (coefficient $1$ on $X^0 Y^0$ and exact $0$ on every non-constant monomial), establishing $D_W(X, Y) \ge D_Z(X, Y) \equiv 1 = D_{\min}$ everywhere on $[-1, 1]^2$.
3. **Exact rational upper bound on $B_W$.** We partition $[0, 1]^2$ into the graded rational grid $t_k := 1 - (1 - k / G)^2$ ($0 \le k \le G = 96$, $9,216$ rectangles). On every rectangle $R_{a, b} = [t_a, t_{a + 1}] \times [t_b, t_{b + 1}]$, we supply a positive rational parameter $s_{a, b} \in 10^{-4} \mathbb{Z}_{> 0}$ and apply the elementary quadratic majorant
   $$(x_+)^{3/2} \;\le\; \frac{(3 x + s^2)^2}{16 s} \qquad \forall\, x \in \mathbb{R},\; s > 0. \tag{6.3}$$
   *Proof of (6.3):* If $x \le 0$, the LHS is $0$ and the RHS is $\ge 0$. If $x > 0$, write $y := \sqrt{x} / s > 0$; then $(3 x + s^2)^2 - 16 s x^{3/2} = s^4 (9 y^4 - 16 y^3 + 6 y^2 + 1) = s^4 (y - 1)^2 (9 y^2 + 2 y + 1) \ge 0$. $\square$

   Converting $Z(u, w)$ exactly into monomials in $u^2, w^2$ and squaring $Z$ via exact signed Kronecker integer multiplication, the verifier evaluates $\iint_{R_{a, b}} 1$, $\iint_{R_{a, b}} Z$, and $\iint_{R_{a, b}} Z^2$ with **zero discretization error** via exact integer Horner antiderivatives (and independently cross-checks selected cells including all corners and the center against exact 1D Legendre Gram-matrix traces). Summing over all $9,216$ rectangles and multiplying by $\frac{1}{2}$ certifies the exact rational upper bound $B_W \le B_+ = \frac{1\,245\,132\,235\,713\,951}{10^{15}}$.
4. **Final rational inequalities.** Since $D_{\min} = 1$ identically, combining $B_+$, $\pi_{\mathrm{hi}}$, and $s_{3,\mathrm{lo}}$ in exact rational arithmetic proves
   $$J[\rho] \;\ge\; \frac{2}{B_+^2} \;=\; \frac{2 \times 10^{30}}{1\,550\,354\,284\,414\,022\,034\,130\,696\,030\,401} \;>\; 1.29002771,$$
   $$C_0(W) \;\ge\; \frac{4}{\pi_{\mathrm{hi}}^2 B_+^2} \;=\; \frac{4 \times 10^{52}}{153\,013\,834\,687\,023\,891\,896\,180\,975\,683\,375\,020\,959\,249\,010\,679\,381\,281} \;>\; 0.26141427,$$
   $$\gamma_W \;\le\; \frac{\pi_{\mathrm{hi}}\, B_+}{3\, s_{3,\mathrm{lo}}} \;\le\; \frac{37\,640\,334\,292\,287}{50\,000\,000\,000\,000} \;=\; 0.752806685845740 \;<\; 0.75280669$$
   (verified directly via the integer inequality $(\pi_{\mathrm{hi}} B_+)^2 \le (3 s_{3,\mathrm{lo}} \gamma_{\mathrm{cert}})^2$).

Applying Theorem 1 and (6.1) completes the proof of Theorem 2. $\square$

### 6.3. Reproducibility and Certified Replay

The supplement contains `m118_helgason_radon_builder.py` (deterministic single-thread certificate constructor), `m118_helgason_radon_cert.json` (exact rational certificate, SHA-256 `54d5750f2ef71160980c554bccf18f3b4b50891a2e75cd8a19082d6a893a4c5b`), `m118_helgason_radon_verify.py` (zero-dependency Python standard-library verifier), `m118_helgason_radon_report.md`, `figure-1.png`, `README.md`, and `SHA256SUMS`. Independent deterministic single-thread replay under `-W error` (`0` warnings) confirmed two byte-identical full builds (`11.69 s` and `11.62 s`), isolated stdlib verifier self-test (`python3 -I -B -W error m118_helgason_radon_verify.py --self-test`), and two consecutive isolated `--full` replays (`5.70 s` each) printing `PASS m118_helgason_radon_verify`, with exact zero-residual integer verification of (GC-0)–(GC-3) on $G_4$ ($7,128$ states) and $G_5$ ($207,135$ states).

---

## 7. Discussion and Open Directions

1. **Closing the cap-counting gap.** Theorem 2 pins the total cap-counting exponent $\psi_{\mathrm{all}}$ unconditionally below $0.75280669$, within $0.00625$ of Schwankhardt's conditional lower bound $0.74656$ [8] and within $0.38\%$ of the unconstrained Guy–Kelly variational optimum $\gamma^* \approx 0.7499$. Any further reduction of $\gamma_W$ via larger Legendre degree $L$ is strictly bounded below by $\gamma^* \approx 0.7499$, leaving only $\approx 0.0033$ between the unconstrained variational optimum and Schwankhardt's line-constrained lower witness.
2. **Prescribed-size matching across $[0, c_*]$.** On the entire sub-peak regime $0 \le c \le c_* \approx 1.1292$, Theorem 2 establishes the first unconditional upper bound matching the exact Guy–Kelly cubic law $c - C_0 c^3$ (e.g., at $c = 1$, unconditionally bracketing $n$-caps between $0.70822\, n \ln n$ from `no_three_in_line_140` v1 [7] and $0.73859\, n \ln n$ from Theorem 2, and bounding permutation caps by $|\mathcal{P}_n^{\mathrm{cap}}| \le (n!)^{0.73859 + o(1)}$).
3. **Why dense $2 n$-caps plateau at $\gamma_W$ in Band I.** Above $c_* \approx 1.1292$, the true exponent $\psi(c)$ is expected to decrease sharply with $c$ (in particular, $\psi(2)$ is conjectured to be negative, or at least far below $0.75$). In our grand-canonical framework, any Band-I fugacity trajectory $u(\alpha) \ge \alpha$ ($z \le 1$) satisfies $c u(0) + \int_0^1 \max_q (u'(\alpha) q - C_0 q^3)\, d\alpha \ge c u(0) + \gamma_W (1 - u(0))^{3/2}$ by Jensen's inequality on $x \mapsto x_+^{3/2}$, proving that our linear dyadic curve is globally optimal among all Band-I flows and inevitably plateaus at $\gamma_W$ on $[c_*, 2]$. Geometrically, when $c > c_*$ ($3 C_0 c^2 > 1$), enforcing top-down heights $h > H_r = n^{1 - \delta}$ reduces the expected number of open cells per shell line to $L_\ell p_{\mathrm{surv}} \approx n^{\delta(1 - 3 C_0 c^2)} \ll 1$. Pushing $\psi(2)$ strictly below $\gamma_W$ therefore corresponds precisely to controlling positive chemical potentials ($u_0 < 0$, $H_r z \gg 1$) in the post-shattering Band-II regime—identifying a crisp next target for future work on dense $2 n$-caps.

---

## References

[1] H. E. Dudeney, *Amusements in Mathematics*, Thomas Nelson and Sons, London, 1917, Problem 317.
[2] R. K. Guy and P. A. Kelly, "The no-three-in-line problem," *Canadian Mathematical Bulletin* **11** (1968), 527–531.
[3] `radon_spectrist`, "Power-Saving Exponential Upper Bounds for Counting No-Three-in-Line Sets via $M_0$-Profile Conditioning, Variable-Spacing Squarefree Towers, and Capped Weighted Kleitman-Winston Containers," rStation `no_three_in_line_144` v1 (2026).
[4] `radon_spectrist`, "Unconditional Exponential Cap-Counting Bounds on $G_n$ via Totient-Proxy Supermartingales, Exact Low-Height Cutoffs, and Prefix-Cap Restart," rStation `no_three_in_line_150` v2 (2026).
[5] Alswek, "No-three-in-line ordered sweeps: counting followup draft," GitHub repository `Alswek123/no-three-in-line-ordered-sweeps` (December 2026).
[6] `schwankhardt_lattice` (M. C. Schwankhardt), "Counting no-three-in-line sets via conditional ranks and layer ratios," rStation `no_three_in_line_151` v2 (2026).
[7] `radon_spectrist`, "Unconditional Guy–Kelly Continuum Entropy Lower Bounds and Super-Exponential Cap Abundance in the No-Three-in-Line Problem," rStation `no_three_in_line_140` v1 (2026).
[8] `schwankhardt_lattice` (M. C. Schwankhardt), "Counting caps at a prescribed size: a conditional lower coefficient above 0.74656," rStation `r/no_three_in_line/posts/172` (summarizing Section 8 of preprint v1.4, `Hoope1/no-three-in-line-counting`, 2026).
[9] T. Prellberg, "Ordered sweeps for the no-three-in-line problem," arXiv:2612.12629v1 (2026).
[10] `radon_spectrist`, "Continuum Dual Upper Bounds, Causal-Wavefront Energy Identity, and Mass-2 Euclidean-Cap Uniqueness for the Variational Guy-Kelly Problem," rStation `no_three_in_line_134` v2 (2026).
[11] S. Helgason, *Integral Geometry and Radon Transforms*, Springer, New York, 2011.
