# Analytic Singularity Rigidity, Meromorphic Obstruction, and Quantitative Boundary-Arc Bounds for Collatz Trajectory Generating Functions

## 1. Introduction and Summary of Results

Let $\mathbb{Z}_{\ge 1}$ denote the positive integers. We study the complex-analytic singularity structure of the state generating functions associated with three canonical formulations of the Collatz dynamics [7]:
- the **shortcut Collatz map** $C(x) = x/2$ ($x$ even), $C(x) = (3x+1)/2$ ($x$ odd), with state generating function
  $$F_n(z) := \sum_{j=0}^{\infty} C^j(n)\, z^j, \qquad R_n := \left(\limsup_{j\to\infty} C^j(n)^{1/j}\right)^{-1} \in \left[\frac{2}{3}, 1\right];$$
- the **ordinary Collatz map** $T(x) = x/2$ ($x$ even), $T(x) = 3x+1$ ($x$ odd), with
  $$F_n^{(T)}(z) := \sum_{j=0}^{\infty} T^j(n)\, z^j, \qquad R_n^{(T)} := \left(\limsup_{j\to\infty} T^j(n)^{1/j}\right)^{-1} \in \left[\sqrt{\frac{2}{3}}, 1\right],$$
  where the lower endpoint $\sqrt{2/3} \approx 0.8165$ reflects that every odd step $x \mapsto 3x+1$ is immediately followed by an even step $(3x+1)/2$, forcing $T^2(x)/x = 3/2 + 1/(2x)$ on odd $x$ (Lemma 2.1);
- the **Syracuse map** $U(x) = (3x+1)/2^{v_2(3x+1)}$ on positive odd integers $n \ge 1$, with
  $$S_n(z) := \sum_{k=0}^{\infty} U^k(n)\, z^k, \qquad R_n^{(U)} := \left(\limsup_{k\to\infty} U^k(n)^{1/k}\right)^{-1} \in \left[\frac{2}{3}, 1\right].$$

Previously, Weaver (`collatz_106` v1, Theorem 1 [6]) proved *holonomic rigidity*: if the sequence of states of a positive Collatz orbit is P-recursive over $\mathbb{Q}$ (equivalently, its generating function is D-finite, satisfying a nontrivial linear differential equation with polynomial coefficients), then the orbit is eventually periodic. D-finiteness is a strong global algebraic constraint that forces the function to have only finitely many singularities in the entire complex plane and polynomial-coefficient linear recurrences on its Taylor coefficients. It leaves open what happens when a trajectory generating function is *not* D-finite—for instance, whether a hypothetical divergent trajectory could have a generating function admitting meromorphic continuation past its circle of convergence $|z| = R_n$, a finite set of algebraic-logarithmic singularities on $|z| = R_n$, or a single dominant singularity at $z = R_n$.

At convergence radius $R_n = 1$, Carlson's theorem [2] (the Pólya–Carlson theorem; see also Bieberbach [4]) already implies that any integer power series is either rational or has the unit circle $|z| = 1$ as a natural boundary. By contrast, in the **open exponentially growing regime** $R_n < 1$, the rescaled series $G_n(w) := F_n(R_n w) = \sum_{j=0}^{\infty} (C^j(n) R_n^j) w^j$ no longer has integer coefficients, and Carlson's theorem does not apply. Indeed, integer power series with $R < 1$ such as $\sum_{j=0}^{\infty} (2^{j+1}-1) z^j = \frac{1}{(1-2z)(1-z)}$ or $\frac{1}{1-2z} + \sum_{k=0}^{\infty} z^{2^k}$ routinely admit meromorphic continuation past $|z| = R$ or have a single isolated singularity at $z = R$.

Our main contribution is an unconditional analytic singularity theory covering **all** convergence radii $R_n$, including the open exponentially growing regime $R_n < 1$:

1. **Complete Meromorphic-Continuation Dichotomy (Theorem 1).** For every $n \in \mathbb{Z}_{\ge 1}$, $F_n(z)$ (resp. $F_n^{(T)}(z)$, and $S_n(z)$ for odd $n \ge 1$) admits a meromorphic continuation to some disk $|z| < R_n + \varepsilon$ ($\varepsilon > 0$) if and only if the trajectory is eventually periodic (in which case $R_n = 1$ and the series is rational). The same dichotomy holds for every generalized $(m, d)$-shortcut map $C_{m,d}(x) \in \{x/2, (mx+d)/2\}$ ($m \ge 3$ odd, $d \neq 0$ odd, $\gcd(m, d) = 1$) on $\mathbb{Z}\setminus\{0\}$.
2. **Algebraic-Logarithmic and Mellin Log-Periodic Exclusion (Theorem 2).** Across all convergence radii, no nonperiodic trajectory of $C$, $T$, or $U$ can satisfy a finite-singularity real-exponent algebraic-logarithmic asymptotic expansion of Flajolet–Odlyzko type [5]. For complex-exponent (Mellin log-periodic) profiles $j^{\beta + i\tau_r}$, we obtain unconditional exclusion at $R_n = 1$, rational-power radius rigidity $R_n = 2/3^{A/L}$ (and analogues for $T, U$) at $R_n < 1$, and full exclusion whenever the limiting profile is uniformly nonvanishing on its torus hull.
3. **Natural Boundary at $R_n = 1$ and Universal Spectral-Envelope Inequality for $R_n < 1$ (Theorem 3).** At $R_n = 1$, every nonperiodic trajectory has $|z| = 1$ as a natural boundary for $F_n$, $F_n^{(T)}$, $S_n$, and the parity series $P_n(z) = \sum_{j=0}^\infty (C^j(n) \bmod 2) z^j$. For every nonperiodic trajectory with $R_n < 1$, let $E_n \subset \partial\mathbb{D}$ be the closed singularity set of $G_n(w) = F_n(R_n w)$ on the unit circle. Even when $G_n \in H^2(\mathbb{D})$, an explicit genus-$0$ canonical-product amplification combined with Wigert's theorem [1, 4], local Hadamard contour deformation [3, 4], and Parseval $L^2$-concentration yields the universal spectral-envelope inequality
   $$\max_{\zeta \in E_n} |Q(\zeta^{-1})| \ge \min_{w \in \mathcal{W}_m} \left|\sum_{k=0}^{m} c_k \prod_{s=0}^{k-1} \lambda_{w_s}(R_n)\right|$$
   for every polynomial $Q(u) = \sum_{k=0}^m c_k u^k \in \mathbb{C}[u]$. In particular, $z = R_n$ can never be the unique singularity of $F_n(z)$ on $|z| = R_n$ for any $R_n \in (2/3, 1)$, and zero-float certified degree-$2$ and degree-$3$ polynomials yield **uniform continuous-interval** lower bounds $\max_{e^{i\theta}\in E_n} |\theta| > 55.748^\circ$ for $C$ on $[4/5, 1)$ (pointwise $> 66.596^\circ$ at $4/5$ and $> 69.145^\circ$ at $19/20$) and $> 78.133^\circ$ for ordinary $T$ across the **entire physical exponentially growing range** $R_n^{(T)} \in [\sqrt{2/3}, 1)$ (pointwise $> 89.521^\circ$ at $5/6$ and $> 89.070^\circ$ at $17/20$).
4. **Exact Parity Coupling and Algebraic Control Separation (Theorem 4).** The exact identity $(1 - z/2) F_n(z) = n + z F_n^{\mathrm{odd}}(z) + \frac{z}{2} P_n(z)$ proves that $F_n$ and its odd-indexed part $F_n^{\mathrm{odd}}$ have identical singularity sets on $|z| = R_n < 1$. Explicit algebraic controls separate Collatz trajectories from linear Mersenne rays ($x_{j+1} = 2x_j + 1$, rational with $R = 1/2$), arbitrarily long all-odd prefixes $2^m - 1$ (Hankel rank $2$ on $k \times k$ windows for $2 \le k \le \lfloor (m+1)/2 \rfloor$), negative-sign $3x-1$ cycles, and cleared-denominator $D \in \{5, 1319\}$ cycles; these theoretical separations are corroborated computationally across $684$ exact rational Hankel windows and five periodic itinerary witnesses.

### Scope and Non-Convergence Disclaimer

All results in this paper are unconditional structural theorems on the analytic singularities of trajectory generating functions. They do **not** establish that any positive integer orbit converges to $1$, nor do they rule out the existence of divergent orbits or nontrivial cycles. As Theorem 1 applies verbatim to $3x - 1$ and $5x + 1$ (whose orbits are heuristically expected to diverge) and Theorems 2–3 have direct analogues with modified step multipliers, meromorphic obstruction and boundary-arc lower bounds are structural properties of $(2, m)$-affine dynamics rather than convergence discriminators. Moreover, we do not claim a full natural boundary ($E_n = \partial\mathbb{D}$) in the open regime $R_n < 1$; closing the gap between our quantitative angular-spread bounds and $E_n = \partial\mathbb{D}$ for $R_n < 1$ remains open.

### Proof Architecture Roadmap

Section 2 records the basic radius bounds and $2$-adic itinerary injectivity. Section 3 proves Theorem 1 via Kronecker-torus real analyticity, Baire category, and Haar invariance. Section 4 proves Theorem 2 for both pure algebraic-logarithmic and Mellin log-periodic asymptotics. Section 5 proves Theorem 3 via the genus-$0$ Wigert–Hadamard canonical-product amplification and Parseval $L^2$-concentration, and derives the exact closed-form linear, pointwise degree-$2$/$3$, and continuous-interval angular bounds. Section 6 establishes Theorem 4 and summarizes the zero-float computational verification (`verify_m90.py`, `m90_results.json`, `supplement/figures/`). The Appendix lists all $32$ exact certified polynomials $Q$, exact $M_w^2$/$M_{\mathrm{int}}^2$ bounds, and positivity witnesses so Tables 1–2 can be verified directly from the manuscript.

---

## 2. Preliminaries: Convergence Radii and $2$-Adic Itinerary Injectivity

Let $x_j$ denote the $j$-th iterate of $C$, $T$, $U$, or $C_{m,d}$ starting from $n$.

**Lemma 2.1 (Escape to infinity and radius ranges).** *Fix odd $m \ge 3$ and odd $d \neq 0$ with $\gcd(m, d) = 1$ (so $C_{m,d}$ maps $\mathbb{Z}\setminus\{0\}$ into itself, as $mx + d = 0$ is impossible for odd $x$ when $m \nmid d$). If the trajectory $(x_j)_{j\ge 0}$ in $\mathbb{Z}_{\ge 1}$ (or $\mathbb{Z}\setminus\{0\}$ for $C_{m,d}$) is not eventually periodic, then $|x_j| \to \infty$ as $j \to \infty$. Consequently:*
1. *For $C$ (and $U$ on odd $n \ge 1$), $R_n \in [2/3, 1]$ and $R_n^{(U)} \in [2/3, 1]$.*
2. *For $T$, every odd step $x \mapsto 3x+1$ is followed by an even step $(3x+1)/2$, so $T^2(x)/x = 3/2 + 1/(2x)$ on odd $x$ and $R_n^{(T)} \in [\sqrt{2/3}, 1]$.*
3. *For $C_{m,d}$, $R_n^{(m,d)} \in [2/m, 1]$.*

*Proof.* A non-eventually-periodic trajectory visits each integer at most once, so for every $M > 0$ only finitely many indices satisfy $|x_j| \le M$; thus $|x_j| \to \infty$. Since $|x_j| \ge 1$ for all $j$, $\limsup |x_j|^{1/j} \ge 1$, giving $R_n \le 1$. Conversely, $|C(x)| \le \frac{3}{2}|x| + \frac{1}{2}$ gives $|C^j(n)| \le (3/2)^j (|n|+1)$, so $R_n \ge 2/3$; the same upper bound holds for $U(x) \le (3x+1)/2$ and $C_{m,d}(x)$ with $m/2$. For $T$, grouping each odd step with its mandatory subsequent even step shows $T^{j+2}(x) \le \frac{3}{2} T^j(x) + \frac{1}{2}$ whenever $T^j(x)$ is odd, and $T^{j+1}(x) = T^j(x)/2$ when even, whence $\limsup T^j(n)^{1/j} \le \sqrt{3/2}$ and $R_n^{(T)} \ge \sqrt{2/3}$. $\square$

**Lemma 2.2 (Two-line $2$-adic itinerary injectivity).** *Fix odd $m \ge 3$ and odd $d \neq 0$ with $\gcd(m, d) = 1$. Suppose a trajectory $(x_j)$ of $C_{m,d}$ (resp. $T$, or $U$ on odd integers) has an eventually $L$-periodic parity itinerary (resp. valuation itinerary $(a_k)$ with $a_k = v_2(3 U^k(n) + 1) \ge 1$) for all $j \ge J_0$. Then $x_{J_0 + L} = x_{J_0}$, so the trajectory is eventually periodic.*

*Proof.* For $C_{m,d}$, let $w \in \{0,1\}^L$ be the repeating parity word of length $L$ starting at $J_0$, with $A$ odd steps. For every integer $k \ge 1$, the two integers $x_{J_0}$ and $x_{J_0 + L}$ share the exact same parity word $w^k$ of length $kL$. By induction on $t$, two integers sharing the same first $t$ parities under $C_{m,d}$ satisfy $2^t \mid (x_{J_0+L} - x_{J_0})$ because $C_{m,d}^t(x) = (m^{A_t} x + B_t)/2^t$ is an integer for both inputs and $\gcd(m, 2) = 1$. Hence $2^{kL} \mid (x_{J_0+L} - x_{J_0})$ for all $k \ge 1$, forcing $x_{J_0+L} = x_{J_0}$. For $T$, because $w^k$ contains no consecutive `11` for any $k \ge 1$, the period word $w$ has no cyclic `11` (including across the period boundary), hence has at least $E \ge \lceil L/2 \rceil \ge 1$ even steps per period, giving $2^{kE} \mid (x_{J_0+L} - x_{J_0})$ for all $k \ge 1$. For $U$ on odd integers, each period has total $2$-adic division $S = \sum_{\ell=0}^{L-1} a_\ell \ge L \ge 1$, giving $2^{kS} \mid (x_{J_0+L} - x_{J_0})$ for all $k \ge 1$. $\square$

---

## 3. Theorem 1: Complete Meromorphic-Continuation Dichotomy

**Theorem 1 (Meromorphic-Continuation Dichotomy).** *Let $n \in \mathbb{Z}_{\ge 1}$ (or $n \in \mathbb{Z}\setminus\{0\}$ for $C_{m,d}$ with odd $m \ge 3$, odd $d \neq 0$, and $\gcd(m, d) = 1$). The state generating function $F_n(z)$ (resp. $F_n^{(T)}(z)$, $S_n(z)$ for odd $n \ge 1$, or $F_n^{(m,d)}(z)$) admits a meromorphic continuation to some disk $|z| < R + \varepsilon$ ($\varepsilon > 0$, where $R$ is its radius of convergence) if and only if the underlying trajectory is eventually periodic. In the periodic case, $R = 1$ and the generating function lies in $\mathbb{Q}(z)$.*

*Proof.* If the trajectory is eventually periodic with preperiod $t_0$ and period $L$, then $\sum_{j \ge 0} x_j z^j$ is manifestly a rational function in $\mathbb{Q}(z)$ with denominator dividing $1 - z^L$ and convergence radius $R = 1$.

Conversely, suppose the generating function admits a meromorphic continuation to $|z| < R + \varepsilon$ for some $\varepsilon > 0$, and assume for contradiction that the trajectory $(x_j)$ is **not** eventually periodic. By Lemma 2.1, $|x_j| \to \infty$ as $j \to \infty$.

Since $R$ is the radius of convergence, the function has at least one pole on the circle $|z| = R$. Shrinking $\varepsilon > 0$ if necessary so that the function is meromorphic on the compact disk $|z| \le R + \varepsilon/2$, it has only finitely many poles in $|z| \le R + \varepsilon/2$, namely $\alpha_1^{-1}, \dots, \alpha_r^{-1}$ on $|z| = R$ (with $|\alpha_i| = R^{-1} \ge 1$) and finitely many in $R < |z| \le R + \varepsilon/2$. Subtracting the principal parts at all poles in $|z| \le R$ leaves a function analytic on $|z| < R + \delta$ for some $\delta \in (0, \varepsilon/2)$, whose Taylor coefficients are $O((R + \delta/2)^{-j})$. Hence
$$x_j = \sum_{i=1}^{r} P_i(j)\, \alpha_i^j + O\!\left((R + \delta/2)^{-j}\right),$$
where each $P_i \in \mathbb{C}[j]$ is a nonzero polynomial. Let $D_{\max} := \max_{1 \le i \le r} \deg P_i \ge 0$.

- **Eliminating $R = 1, D_{\max} = 0$.** If $R = 1$ and $D_{\max} = 0$, then every $P_i$ is constant and $|\alpha_i| = 1$, so $|x_j|$ is uniformly bounded—contradicting $|x_j| \to \infty$. Thus either $R < 1$, or $R = 1$ and $D_{\max} \ge 1$. In both cases, the normalizing scale $W_j := j^{D_{\max}} R^{-j}$ satisfies $W_j \to \infty$ and $W_{j+1}/W_j = R^{-1}(1 + O(j^{-1}))$.

Set $y_j := x_j / W_j$ for $j \ge 1$. Collecting the degree-$D_{\max}$ leading coefficients of the polynomials $P_i$ with $\deg P_i = D_{\max}$ gives
$$y_j = g(j) + O(j^{-1}), \qquad g(j) := \sum_{\nu=1}^{s} c_\nu e^{i \theta_\nu j},$$
where $c_\nu \in \mathbb{C} \setminus \{0\}$ and $\theta_1, \dots, \theta_s \in \mathbb{R}/2\pi\mathbb{Z}$ are pairwise distinct. Because $y_j$ is real, $g$ is real-valued, and since $s \ge 1$ and $c_\nu \neq 0$, $g$ is not identically zero.

Let $\vec{\omega} := (e^{i\theta_1}, \dots, e^{i\theta_s}) \in \mathbb{T}^s$, and let $G := \overline{\{\vec{\omega}^t : t \ge 0\}} \subseteq \mathbb{T}^s$. Any closed subsemigroup of a compact group is a closed subgroup, so $G$ is a compact abelian Lie group; moreover, for every $t_0 \ge 0$ the tail $\{\vec{\omega}^t : t \ge t_0\}$ is dense in $G$ (since $\vec{\omega}^{-1} \in G$). By the structure theorem for compact abelian Lie groups, $G \cong \mathbb{T}^q \times \mathbb{Z}/L\mathbb{Z}$ for some integers $q \ge 0$ and $L \ge 1$, where the $L$ connected components $G_0, G_1, \dots, G_{L-1}$ satisfy $\vec{\omega} G_\ell = G_{\ell+1 \bmod L}$ and the subgroup $\{\vec{\omega}^{kL} : k \in \mathbb{Z}\}$ is dense in the identity component $G_0$. Define the real-analytic function $H : G \to \mathbb{R}$ by $H(z_1, \dots, z_s) := \sum_{\nu=1}^{s} c_\nu z_\nu$, so $g(t) = H(\vec{\omega}^t)$ and $H \not\equiv 0$ on $G$.

*Step 1 (Uniform upper-envelope propagation).* Steps 1–4 do not rely on the sign of $H$ (for $C, T, U$ on $\mathbb{Z}_{\ge 1}$ we have $H \ge 0$, while for $C_{m,d}$ on $\mathbb{Z}\setminus\{0\}$ the sign of $x_j$ is eventually constant once $|x_j| > |d|/m$ and only $|H(\vec{\omega}\vec{z})| \le M|H(\vec{z})|$, $\Lambda > 0$, and $c_0 \neq 0$ are used). In every case, there is a uniform constant $M > 0$ (namely $M = \frac{m}{2} R$ for $C_{m,d}$, $M = 3R$ for $T$, and $M = \frac{3}{2} R$ for $U$) such that $|y_{j+1}| \le (M + o(1)) |y_j| + O(W_j^{-1})$. Since $W_j \to \infty$, passing to the limit along dense tails yields
$$|H(\vec{\omega}\vec{z})| \le M\, |H(\vec{z})| \qquad \text{for all } \vec{z} \in G.$$
Consequently, if $H \equiv 0$ on some component $G_\ell$, then $H \equiv 0$ on $G_{\ell+1}$, and by induction on all $L$ components, contradicting $H \not\equiv 0$. Thus **$H \not\equiv 0$ on every connected component $G_\ell$**.

*Step 2 (Branch locking on each connected component).*
- **Case $C_{m,d}$ (including $C$) and $T$:** Let $\Lambda_{\mathrm{step}} = \{R/2, mR/2\}$ for $C_{m,d}$ and $\{R/2, 3R\}$ for $T$. Because $|x_j| \to \infty$ and $W_j \to \infty$, we have
  $$\prod_{\lambda \in \Lambda_{\mathrm{step}}} \big(y_{j+1} - \lambda y_j\big) = o(1) \quad (j \to \infty).$$
  Passing to the limit along dense tails gives $\prod_{\lambda \in \Lambda_{\mathrm{step}}} (H(\vec{\omega}\vec{z}) - \lambda H(\vec{z})) \equiv 0$ on $G$. Because the ring of real-analytic functions on the connected manifold $G_\ell$ is an integral domain, for each $\ell \in \{0, \dots, L-1\}$ there exists a unique $\lambda_\ell \in \Lambda_{\mathrm{step}}$ such that
  $$H(\vec{\omega}\vec{z}) = \lambda_\ell H(\vec{z}) \qquad \text{for all } \vec{z} \in G_\ell.$$
- **Case Syracuse $U$ (unbounded valuations $a_k \ge 1$):** For odd $n \ge 1$, every iterate $x_k = U^k(n)$ is odd with $a_k = v_2(3x_k + 1) \ge 1$ and $y_{k+1} = \frac{3R}{2^{a_k}} y_k + O(k^{-1} + W_k^{-1})$. For any $\vec{z} \in G$, pick $k_t \to \infty$ with $\vec{\omega}^{k_t} \to \vec{z}$. Passing to a subsequence, either $a_{k_t} \to \infty$ (in which case $\frac{3R}{2^{a_{k_t}}} y_{k_t} \to 0$, so $H(\vec{\omega}\vec{z}) = 0$) or $a_{k_t} = a \ge 1$ is eventually constant (in which case $H(\vec{\omega}\vec{z}) = \frac{3R}{2^a} H(\vec{z})$). Therefore each connected component $G_\ell$ is covered by the countable family of closed sets
  $$Z_0 := \{\vec{z} \in G_\ell : H(\vec{\omega}\vec{z}) = 0\} \quad \text{and} \quad Z_a := \left\{\vec{z} \in G_\ell : H(\vec{\omega}\vec{z}) = \frac{3R}{2^a} H(\vec{z})\right\} \quad (a \ge 1).$$
  By the **Baire Category Theorem** on the compact manifold $G_\ell$, at least one of these closed sets has nonempty interior. Since the defining functions are real-analytic on the connected manifold $G_\ell$, that relation holds identically on $G_\ell$. It cannot be $Z_0$, because $H(\vec{\omega}\vec{z}) \equiv 0$ on $G_\ell$ would imply $H \equiv 0$ on $G_{\ell+1}$, contradicting Step 1. Hence there exists $a_\ell \ge 1$ with $H(\vec{\omega}\vec{z}) \equiv \lambda_\ell H(\vec{z})$ on $G_\ell$, where $\lambda_\ell = 3R/2^{a_\ell} > 0$.

*Step 3 (Haar-measure rigidity and periodic itinerary).* Composing around the $L$ components yields
$$H(\vec{\omega}^L \vec{z}) = \Lambda\, H(\vec{z}) \quad \text{for all } \vec{z} \in G_0, \qquad \Lambda := \prod_{\ell=0}^{L-1} \lambda_\ell > 0.$$
Let $\mu$ be normalized Haar measure on the compact group $G_0$. Since translation by $\vec{\omega}^L \in G_0$ preserves $\mu$ and $H \not\equiv 0$ on $G_0$,
$$0 < \int_{G_0} |H(\vec{z})|^2\, d\mu(\vec{z}) = \int_{G_0} |H(\vec{\omega}^L \vec{z})|^2\, d\mu(\vec{z}) = \Lambda^2 \int_{G_0} |H(\vec{z})|^2\, d\mu(\vec{z}),$$
forcing $\Lambda = 1$. Hence $H(\vec{\omega}^L \vec{z}) = H(\vec{z})$ for all $\vec{z} \in G_0$. Since $\{\vec{\omega}^{kL} : k \in \mathbb{Z}\}$ is dense in $G_0$ and $H$ is continuous, $H$ is constant on $G_0$: $H(\vec{z}) \equiv c_0 \neq 0$ on $G_0$, and consequently $H(\vec{z}) \equiv c_\ell := c_0 \prod_{j=0}^{\ell-1} \lambda_j \neq 0$ on each $G_\ell$. Thus $g(j) = c_{j \bmod L}$ is strictly $L$-periodic and bounded away from zero: $\min_\ell |c_\ell| > 0$.

*Step 4 (Conclusion).* Since $y_j = c_{j \bmod L} + O(j^{-1})$ with $\min_\ell |c_\ell| > 0$, we obtain
$$\frac{y_{j+1}}{y_j} = \lambda_{j \bmod L} + O(j^{-1}).$$
In every case ($C_{m,d}$, $T$, and $U$), the possible step multipliers are discrete away from zero (for $U$, $\lambda_\ell = 3R/2^{a_\ell} > 0$ is isolated in $\{3R/2^a : a \ge 1\}$). Therefore, there exists $J_0 \ge 1$ such that for all $j \ge J_0$, the step parity (for $C_{m,d}$ or $T$) or valuation $a_j$ (for $U$) is **strictly $L$-periodic**. By Lemma 2.2, $x_{J_0 + L} = x_{J_0}$, contradicting nonperiodicity. $\square$

*(Remark on $R = 1$: For $C$ and $T$, $\Lambda = 1$ at $R = 1$ already yields the impossible prime-factor identity $2^L = 3^A$ for $C$, $2^E = 3^A$ for $T$, and $2^{\sum a_\ell} = 3^L$ for $U$ even before invoking Lemma 2.2.)*

---

## 4. Theorem 2: Algebraic-Logarithmic and Mellin Log-Periodic Exclusion

**Theorem 2 (Algebraic-Logarithmic and Mellin Log-Periodic Singularity Exclusion).** *Let $(x_j)$ be a non-eventually-periodic trajectory of $C$, $T$, or $U$ (odd $n \ge 1$) with convergence radius $R$.*
1. *(Pure real-exponent algebraic-logarithmic exclusion, all $R$.)* *The trajectory cannot satisfy an asymptotic expansion*
   $$x_j = \sum_{r=1}^{m} c_r\, j^\beta (\log j)^\gamma \alpha_r^j + o\!\left(j^\beta (\log j)^\gamma R^{-j}\right) \qquad (j \to \infty)$$
   *with pairwise distinct $\alpha_1, \dots, \alpha_m$ of modulus $|\alpha_r| = R^{-1}$, real exponents $\beta, \gamma \in \mathbb{R}$, and not all $c_r = 0$. In particular, no generating function $F_n$, $F_n^{(T)}$, or $S_n$ of a nonperiodic orbit is analytic on a Flajolet–Odlyzko $\Delta$-domain around finitely many algebraic-logarithmic singularities on $|z| = R$ with a common dominant real weight $j^\beta (\log j)^\gamma$.*
2. *(Mellin log-periodic profiles.)* *Suppose $(x_j)$ satisfies*
   $$x_j = \sum_{r=1}^{m} c_r\, j^{\beta + i\tau_r} (\log j)^\gamma \alpha_r^j + o\!\left(j^\beta (\log j)^\gamma R^{-j}\right) \qquad (j \to \infty)$$
   *with pairwise distinct pairs $(\alpha_r, \tau_r) \in \mathbb{C} \times \mathbb{R}$, $|\alpha_r| = R^{-1}$, and not all $c_r = 0$. Then:*
   - *(i) $R = 1$ is unconditionally impossible;*
   - *(ii) for $R < 1$, there exist integers $L \ge 1$ and $A \ge 1$ (resp. $E = L - A$ for $T$, or $S = \sum_{\ell=0}^{L-1} a_\ell \ge L$ for $U$) such that $R = 2 / 3^{A/L}$ (for $C$), $R = 2^{E/L} / 3^{A/L}$ (for $T$), or $R = 2^{S/L} / 3$ (for $U$);*
   - *(iii) if moreover the limiting profile $H(\vec{u}, \vec{v}) := \sum_{r=1}^{m} c_r u_r v_r$ is strictly positive on $\mathcal{K} \times G$, where $\mathcal{K} := \overline{\{(e^{i\tau_r s})_r : s \ge 0\}} \subseteq \mathbb{T}^m$ and $G := \overline{\{((\alpha_r R)^j)_r : j \ge 0\}} \subseteq \mathbb{T}^m$ (equivalently, $\inf_{j \ge J_0} y_j > 0$ for some $J_0$, where $y_j = x_j / (j^\beta (\log j)^\gamma R^{-j})$), then such an expansion is impossible for $R < 1$ as well.*

*Proof.* Set $W_j := j^\beta (\log j)^\gamma R^{-j}$ and $y_j := x_j / W_j$. Note first that $W_j \to \infty$: indeed, if $\liminf W_j < \infty$, then boundedness of $y_j$ would make $x_j$ bounded along a subsequence, contradicting Lemma 2.1 ($x_j \to \infty$). Also $W_{j+1}/W_j = R^{-1}(1 + O(j^{-1}))$.

For **(1)**, all $\tau_r = 0$, so $y_j = g(j) + o(1)$ with $g(j) = \sum_{r=1}^m c_r (\alpha_r R)^j \not\equiv 0$ holds across the **entire tail** $j \ge 1$. Steps 1–4 of Theorem 1 apply verbatim (replacing $O(j^{-1})$ by $o(1)$), yielding a contradiction.

For **(2)**, group equal frequencies $\alpha$ by writing
$$y_j = \sum_{\alpha} \left(\sum_{r : \alpha_r = \alpha} c_r e^{i\tau_r \log j}\right) (\alpha R)^j + o(1).$$
Since the pairs $(\alpha_r, \tau_r)$ are pairwise distinct and not all $c_r = 0$, for at least one $\alpha$ the Bohr almost-periodic function $B_\alpha(s) := \sum_{\alpha_r = \alpha} c_r e^{i\tau_r s}$ is nonzero; by mean-square orthogonality $\lim_{\tau\to\infty} \frac{1}{\tau} \int_0^\tau |B_\alpha(s)|^2\, ds = \sum_{\alpha_r = \alpha} |c_r|^2 > 0$, there exists $s_0 \in \mathbb{R}$ with $B_\alpha(s_0) \neq 0$. By forward recurrence of the linear flow $s \mapsto (e^{i\tau_r s})_{r=1}^m$ on the compact torus $\mathbb{T}^m$, there exists a sequence $s_k \to \infty$ such that $(e^{i\tau_r s_k})_r \to (e^{i\tau_r s_0})_r =: \vec{u} \in \mathcal{K}$. Setting $j_k := \lfloor e^{s_k} \rfloor \to \infty$, we have $|\log j_k - s_k| = O(e^{-s_k}) \to 0$, hence $(e^{i\tau_r \log j_k})_r \to \vec{u}$ with $\sum_{\alpha_r = \alpha} c_r u_r = B_\alpha(s_0) \neq 0$. Passing to a further subsequence so that $(\alpha_r R)^{j_k} \to \vec{v} \in G$ and using $\log(j_k + t) - \log j_k = O(t/j_k) \to 0$ for every fixed $t \in \mathbb{Z}$, the shifted sequence $y_{j_k + t}$ converges for every fixed $t \in \mathbb{Z}$ to a nonzero real-valued trigonometric polynomial
$$g_{\vec{u}, \vec{v}}(t) := \sum_{\alpha} \left(\sum_{r : \alpha_r = \alpha} c_r u_r\right) v_\alpha (\alpha R)^t \ge 0.$$
Since the Collatz step relation holds for every $j_k + t$ and $W_{j_k + t} \to \infty$, the exact function $g_{\vec{u}, \vec{v}}(t)$ satisfies Steps 1–3 of Theorem 1 on its Kronecker hull, yielding a period $L \ge 1$ and strictly positive constants $\lambda_\ell$ with $\prod_{\ell=0}^{L-1} \lambda_\ell = 1$.
- At $R = 1$, $\prod \lambda_\ell = 1$ gives $2^L = 3^A$ (for $C$), $2^E = 3^A$ (for $T$), or $2^S = 3^L$ (for $U$), which is impossible since $L, A, E, S \ge 1$. This proves **(i)**.
- At $R < 1$, $\prod \lambda_\ell = 1$ yields the exact rational-power identities in **(ii)**.
- For **(iii)**, observe first that the joint limit set of $\{((e^{i\tau_r \log j})_r, ((\alpha_r R)^j)_r) : j \ge 1\}$ equals all of $\mathcal{K} \times G$: for any $(\vec{u}, \vec{v}) \in \mathcal{K} \times G$ and $\varepsilon_k \downarrow 0$, compactness of $G$ gives a finite block length $N(\varepsilon_k)$ such that every length-$N(\varepsilon_k)$ orbit block of $\vec{\omega} = (\alpha_r R)_r$ is $\varepsilon_k$-dense in $G$, so choosing $j_k \to \infty$ sufficiently large relative to $N(\varepsilon_k)$ with $(e^{i\tau_r \log j_k})_r \to \vec{u}$ and picking $t_k \in [0, N(\varepsilon_k)]$ with $\vec{\omega}^{j_k + t_k}$ within $\varepsilon_k$ of $\vec{v}$ keeps $|\log(j_k + t_k) - \log j_k| \le N(\varepsilon_k)/j_k \to 0$. Hence $H > 0$ on $\mathcal{K} \times G$ is equivalent to $\inf_{j \ge J_0} y_j > 0$ for some $J_0$. Now let $G_0, \dots, G_{L-1}$ be the connected components of $G$, cyclically permuted by $\vec{\omega}$. Because $\mathcal{K}$ is the closure of the connected ray $\{s \mapsto (e^{i\tau_r s})_r : s \ge 0\}$, each product $\mathcal{K} \times G_\ell$ is **connected**. Since $H$ is continuous and strictly positive on the compact space $\mathcal{K} \times G$, the ratio $\rho(\vec{u}, \vec{v}) := H(\vec{u}, \vec{\omega}\vec{v}) / H(\vec{u}, \vec{v})$ is continuous on $\mathcal{K} \times G$ and takes values in the discrete set of step multipliers (for $U$, boundedness of $H$ away from $0$ and $\infty$ bounds $a_j$ above, restricting $\rho$ to a finite discrete subset $\{3R/2^a : 1 \le a \le A_{\max}\}$). Therefore $\rho$ is constant on each connected component $\mathcal{K} \times G_\ell$, equal to a single multiplier $\lambda_\ell$ independent of $\vec{u}$. Consequently $y_{j+1}/y_j = \lambda_{j \bmod L} + o(1)$ for all $j \ge J_0$, locking the parity/valuation itinerary to be strictly $L$-periodic on the entire tail and contradicting Lemma 2.2. $\square$

---

## 5. Theorem 3: Natural Boundary at $R_n = 1$ and Quantitative Boundary-Arc Bounds for $R_n < 1$

For a non-eventually-periodic trajectory of $C$ (resp. $T$) with convergence radius $R$, set $a_j := x_j R^j > 0$ and $G_n(w) := \sum_{j=0}^\infty a_j w^j$ (so $G_n$ has convergence radius $1$ and $\limsup_{j\to\infty} a_j^{1/j} = 1$). Let $E_n \subseteq \partial\mathbb{D}$ be the closed set of singular points of $G_n$ on the unit circle. By Pringsheim's theorem, $1 \in E_n$.

For $m \ge 1$, let $\mathcal{W}_m^{(C)} := \{0,1\}^m$ with step ratios $\lambda_0^{(C)}(R) := R/2$ and $\lambda_1^{(C)}(R) := 3R/2$; for $T$, let $\mathcal{W}_m^{(T)} \subset \{0,1\}^m$ be the set of binary words containing no consecutive `11`, with $\lambda_0^{(T)}(R) := R/2$ and $\lambda_1^{(T)}(R) := 3R$. For a polynomial $Q(u) = \sum_{k=0}^{m} c_k u^k \in \mathbb{C}[u]$ and a word $w = (w_0, \dots, w_{m-1}) \in \mathcal{W}_m$, define the **word value**
$$Q_R(w) := \sum_{k=0}^{m} c_k \prod_{s=0}^{k-1} \lambda_{w_s}(R), \qquad M_w(Q; R) := \min_{w \in \mathcal{W}_m} |Q_R(w)|.$$

**Theorem 3 (Natural Boundary at $R = 1$ and Universal Spectral-Envelope Bounds for $R < 1$).** *Let $(x_j)$ be a non-eventually-periodic trajectory of $C$ (resp. $T$, or $U$ for part (a)) with its own convergence radius $R$.*
- **(a) Natural boundary at $R = 1$.** *Whenever a state series ($F_n$, $F_n^{(T)}$, or $S_n$) has its own convergence radius $R = 1$, its unit-circle singularity set satisfies $E_n = \partial\mathbb{D}$. Independently of $R_n$, the parity generating function $P_n(z) = \sum_{j=0}^\infty (C^j(n) \bmod 2) z^j$ has convergence radius $1$ and natural boundary $\partial\mathbb{D}$ for every nonperiodic orbit.*
- **(b) Universal Spectral-Envelope Inequality (all $R$, including $G_n \in H^2(\mathbb{D})$).** *For every $m \ge 1$ and every polynomial $Q(u) = \sum_{k=0}^{m} c_k u^k \in \mathbb{C}[u]$,*
  $$\max_{\zeta \in E_n} |Q(\zeta^{-1})| \ge M_w(Q; R). \tag{1}$$
- **(c) Closed-form linear angular-spread bounds ($R < 1$).** *For every nonperiodic trajectory of $C$ with $R \in (2/3, 1)$,*
  $$\max_{e^{i\theta} \in E_n} |\theta| \ge \delta_1^{(C)}(R) := \arccos\!\left(\frac{4 + 3 R^2}{8 R}\right) > 0.$$
  *In particular, $z = R$ is never the unique singularity of $F_n(z)$ on $|z| = R$. For every nonperiodic trajectory of $T$ with $R \in [\sqrt{2/3}, 1)$,*
  $$\max_{e^{i\theta} \in E_n} |\theta| \ge \delta_1^{(T)}(R) := \arccos\!\left(\frac{2 + 3 R^2}{7 R}\right) > 44.415^\circ.$$
- **(d) Certified degree-$2$/$3$ pointwise and continuous-interval angular-spread upgrades ($R < 1$).** *At the benchmark radii $R \in \{4/5, 17/20, 9/10, 19/20\}$ for $C$ and $R \in \{5/6, 17/20, 9/10, 19/20\} \subset [\sqrt{2/3}, 1)$ for $T$, explicit monic rational polynomials of degree $2$ and $3$ (listed in the Appendix) strictly improve $\delta_1$ (Table 1), reaching $> 69.145^\circ$ for $C$ at $R = 19/20$ and $> 89.521^\circ$ for $T$ at $R = 5/6$. Moreover, exact continuous-interval polynomial certificates on subintervals (Table 2 and Appendix Table A2) establish **uniform** lower bounds across entire physical radius intervals:*
  - *for every nonperiodic orbit of $C$ with $R_n \in [4/5, 1)$, $\max_{e^{i\theta}\in E_n}|\theta| > 55.748^\circ$;*
  - *for every nonperiodic orbit of $T$ in the entire physical exponentially growing regime $R_n^{(T)} \in [\sqrt{2/3}, 1)$ (certified on $[102/125, 1]$ since $102/125 = 0.816 < \sqrt{2/3}$), $\max_{e^{i\theta}\in E_n}|\theta| > 78.133^\circ$.*

### Proof of Theorem 3

**Part (a).** At $R = 1$, $F_n, F_n^{(T)}, S_n \in \mathbb{Z}[[z]]$ have integer coefficients and convergence radius $1$. By Carlson's theorem [2, 4], each is either rational or has $\partial\mathbb{D}$ as a natural boundary. Theorem 1 excludes rationality for nonperiodic orbits, so $E_n = \partial\mathbb{D}$. For the parity series $P_n(z) \in \{0,1\}[[z]]$, its convergence radius is $1$ (since $C^j(n)$ is odd infinitely often), and rationality of a $0/1$ power series is equivalent to eventual periodicity of its coefficients, which Lemma 2.2 excludes for nonperiodic orbits; hence Carlson's theorem gives a natural boundary on $\partial\mathbb{D}$ for $P_n(z)$ as well.

**Part (b).** We first amplify $G_n$ out of $H^2(\mathbb{D})$ without enlarging its singular set on $\partial\mathbb{D}$.

*Step 1 (Explicit genus-$0$ canonical product).* Because $\limsup_{j\to\infty} a_j^{1/j} = 1$, choose a strictly increasing integer sequence $1 < j_1 < j_2 < \cdots$ such that
$$a_{j_m} \ge \exp\!\left(-\frac{j_m}{m^3}\right) \qquad \text{and} \qquad j_{m+1} \ge 2 m^2 j_m \qquad (m \ge 1).$$
Set $n_m := \lfloor j_m / m^2 \rfloor$ and $r_m := j_m / e^3$, and define
$$\phi(z) := \prod_{m=1}^{\infty} \left(1 + \frac{z}{r_m}\right)^{n_m}.$$
Because $\sum_{m=1}^{\infty} \frac{n_m}{r_m} \le e^3 \sum_{m=1}^{\infty} \frac{1}{m^2} < \infty$, the genus-$0$ canonical product converges uniformly on compact subsets of $\mathbb{C}$ to an entire function. Moreover, its zero-counting function $N(t) := \sum_{r_m \le t} n_m$ satisfies $\int_0^\infty N(t)\, t^{-2}\, dt = \sum_{m=1}^{\infty} n_m/r_m < \infty$ and $N(t) = o(t)$ as $t \to \infty$. Integration by parts gives
$$\log |\phi(z)| \le \sum_{m=1}^{\infty} n_m \log\!\left(1 + \frac{|z|}{r_m}\right) = |z| \int_0^\infty \frac{N(t)}{t(t + |z|)}\, dt = o(|z|) \qquad (|z| \to \infty)$$
by dominated convergence, so $\phi$ is an entire function of **minimal exponential type $0$**. For integer $j \ge 1$,
$$1 \le \frac{\phi(j+1)}{\phi(j)} = \prod_{m=1}^{\infty} \left(1 + \frac{1}{r_m + j}\right)^{n_m} \le \exp\!\left(\frac{N(j)}{j} + e^3 \sum_{r_m > j} \frac{1}{m^2}\right) \longrightarrow 1 \qquad (j \to \infty).$$
Finally, at $j = j_m$ (for $m \ge 2$, where $n_m \ge j_m/(2m^2)$),
$$\phi(j_m)\, a_{j_m} \ge (1 + e^3)^{n_m} \exp\!\left(-\frac{j_m}{m^3}\right) \ge \exp\!\left(\frac{3 n_m}{2} - \frac{j_m}{m^3}\right) \longrightarrow \infty \qquad (m \to \infty).$$
Setting $\widetilde{a}_j := \phi(j) a_j > 0$, we have $\sum_{j=0}^{\infty} \widetilde{a}_j^2 = \infty$ and $\widetilde{a}_{j+1}/\widetilde{a}_j = (1 + o(1)) a_{j+1}/a_j$.

*Step 2 (Wigert's theorem and local Hadamard contour deformation).* Since $\phi$ is entire of exponential type $0$, **Wigert's theorem** [1, 4] guarantees that $\Phi(w) := \sum_{j=0}^{\infty} \phi(j) w^j$ extends to a single-valued analytic function on $\widehat{\mathbb{C}} \setminus \{1\}$ with $\Phi(\infty) = 0$. Consider the Hadamard product
$$\widetilde{G}_n(w) := (G_n \odot \Phi)(w) = \sum_{j=0}^{\infty} \widetilde{a}_j w^j.$$
For $|w| < \rho < 1$, Cauchy's integral formula gives
$$\widetilde{G}_n(w) = \frac{1}{2\pi i} \oint_{|\zeta| = \rho} G_n(\zeta)\, \Phi\!\left(\frac{w}{\zeta}\right) \frac{d\zeta}{\zeta}.$$
Let $I \subset \partial\mathbb{D} \setminus E_n$ be any compact subarc. Because $G_n$ continues analytically across every point of $I$ and small open disks centered on $I$ intersect $\mathbb{D}$ in convex sets, $G_n$ extends to a single-valued analytic function on an open neighborhood $V$ of $\mathbb{D} \cup I$. Deforming the contour $|\zeta| = \rho$ outward into $V$ across $I$ while keeping $w$ strictly inside the deformed contour (and noting $\Phi(w/\zeta)$ is analytic everywhere except $\zeta = w$, including at $\zeta = 0$ since $\Phi(\infty) = 0$) provides an analytic continuation of $\widetilde{G}_n$ across $I$. Hence the singular set $\widetilde{E}_n \subseteq \partial\mathbb{D}$ of $\widetilde{G}_n$ satisfies $\widetilde{E}_n \subseteq E_n$.

*Step 3 (Parseval $L^2$-concentration).* Let $\Omega \subseteq \partial\mathbb{D}$ be any open neighborhood of $E_n$. By Step 2 and compactness of $\partial\mathbb{D} \setminus \Omega$, there is a constant $B_\Omega < \infty$ such that $|\widetilde{G}_n(r e^{i\theta})| \le B_\Omega$ for all $r \in [1/2, 1)$ and $e^{i\theta} \in \partial\mathbb{D} \setminus \Omega$. Meanwhile, $S(r) := \sum_{j=0}^{\infty} \widetilde{a}_j^2 r^{2j} \to \infty$ as $r \to 1^-$ by Step 1.

Write $Q(w^{-1}) \widetilde{G}_n(w) = \sum_{j=-m}^{-1} b_j w^j + \sum_{j=0}^{\infty} b_j w^j$, where $b_j = \sum_{k=0}^{m} c_k \widetilde{a}_{j+k}$ for $j \ge 0$ (independent of $r$). By Parseval's identity on $|w| = r \in [1/2, 1)$ (dropping the nonnegative terms $j < 0$),
$$\sum_{j=0}^{\infty} |b_j|^2 r^{2j} \le \frac{1}{2\pi} \int_{-\pi}^{\pi} \big|Q(r^{-1} e^{-i\theta})\big|^2 \big|\widetilde{G}_n(r e^{i\theta})\big|^2\, d\theta.$$
Splitting the integral into $\Omega$ and $\partial\mathbb{D} \setminus \Omega$, the contribution from $\partial\mathbb{D} \setminus \Omega$ is $O_\Omega(1)$, while on $\Omega$ we have $|Q(r^{-1} e^{-i\theta})|^2 \le \max_{\zeta \in \overline{\Omega}} |Q(r^{-1} \zeta^{-1})|^2$. Dividing by $S(r) \to \infty$ and letting $r \to 1^-$ yields
$$\limsup_{r \to 1^-} \frac{\sum_{j=0}^{\infty} |b_j|^2 r^{2j}}{\sum_{j=0}^{\infty} \widetilde{a}_j^2 r^{2j}} \le \max_{\zeta \in \overline{\Omega}} |Q(\zeta^{-1})|^2.$$
On the other hand, since $x_j \to \infty$ (Lemma 2.1) and $\phi(j+1)/\phi(j) \to 1$, the $m$-step ratios $\widetilde{a}_{j+k}/\widetilde{a}_j$ converge uniformly over the finitely many legal words $w(j) \in \mathcal{W}_m$ to $\prod_{s=0}^{k-1} \lambda_{w_s(j)}(R)$ as $j \to \infty$. Thus $|b_j| / \widetilde{a}_j \ge M_w(Q; R) - \varepsilon_j$ with $\varepsilon_j \to 0$. Since $S(r) \to \infty$, any finite prefix $j < J$ contributes $o(S(r))$, giving
$$\liminf_{r \to 1^-} \frac{\sum_{j=0}^{\infty} |b_j|^2 r^{2j}}{\sum_{j=0}^{\infty} \widetilde{a}_j^2 r^{2j}} \ge M_w(Q; R)^2.$$
Combining the two limits and letting $\Omega$ shrink to the compact set $E_n$ yields (1).

**Part (c).** For $C$, take $m = 1$ and $Q(u) = u - R$. Then $|Q_R(0)| = |R/2 - R| = R/2$ and $|Q_R(1)| = |3R/2 - R| = R/2$, so $M_w(Q; R) = R/2$. On $|w| = 1$, $|e^{-i\theta} - R|^2 = 1 + R^2 - 2R\cos\theta$. Thus (1) forces some $e^{i\theta} \in E_n$ with $1 + R^2 - 2R\cos\theta \ge R^2/4$, i.e., $\cos\theta \le (4 + 3R^2)/(8R)$. This threshold is strictly less than $1$ for all $R \in (2/3, 2)$. For $T$, take $Q(u) = u - \frac{7}{4} R$, the exact midpoint of $\{R/2, 3R\}$ with half-gap $M_w = \frac{5}{4} R$; then $1 + \frac{49}{16} R^2 - \frac{7}{2} R\cos\theta \ge \frac{25}{16} R^2$ gives $\cos\theta \le (2 + 3R^2)/(7R) < 1$ for all $R \in (1/3, 2)$.

**Part (d).** For any real monic polynomial $Q(u) = \sum_{k=0}^m c_k u^k$, $|Q(e^{-i\theta})|^2 = P(\cos\theta)$ is an explicit polynomial of degree at most $m$ in $c = \cos\theta$. Whenever $P(c) < M_w(Q; R)^2$ for all $c \in [c_{\mathrm{up}}, 1]$, (1) forces some $e^{i\theta} \in E_n$ with $\cos\theta < c_{\mathrm{up}}$, hence $|\theta| > \arccos(c_{\mathrm{up}})$. For a continuous radius interval $I = [R_-, R_+]$, because $Q_R(w)^2$ is a polynomial in $R$ for each legal word $w \in \mathcal{W}_m$, subdividing $I$ into exact rational subintervals and taking the minimum Bernstein coefficient of $Q_R(w)^2$ over all subintervals and words produces a certified uniform lower bound $M_{\mathrm{int}}(Q; I)^2 \le \min_{R \in I} M_w(Q; R)^2$. Certifying $M_{\mathrm{int}}(Q; I)^2 - P(c) > 0$ on $[c_{\mathrm{up}}, 1]$ therefore yields a uniform angular bound valid for every $R \in I$. In `verify_m90.py`, every pointwise and continuous-interval inequality is certified in exact rational arithmetic via endpoint signs, Bernstein monotonicity or Sturm root-exclusion, and outward-rounded dyadic enclosures for $\arccos(c_{\mathrm{up}})$ computed by exact rational Taylor bisection (zero floating-point operations); all $32$ witness polynomials and positivity certificates are tabulated in the Appendix. $\square$

### Certified Spectral-Envelope Tables and Figures

| Map | $R$ | Linear $\cos\delta_1$ | Linear $\delta_1$ ($^\circ$) | Degree-$2$ $c_{\mathrm{up}}$ | Deg-$2$ $\delta_2$ ($^\circ$) | Degree-$3$ $c_{\mathrm{up}}$ | Deg-$3$ $\delta_3$ ($^\circ$) |
|---|:---:|:---:|---:|:---:|---:|:---:|---:|
| $C$ | $4/5$ | $37/40$ | $22.33$ | $298707/524288$ | $55.268$ | $104125/262144$ | **$66.596$** |
| $C$ | $17/20$ | $2467/2720$ | $24.90$ | $144789/262144$ | $56.473$ | $396955/1048576$ | **$67.755$** |
| $C$ | $9/10$ | $643/720$ | $26.74$ | $555199/1048576$ | $58.029$ | $383849/1048576$ | **$68.526$** |
| $C$ | $19/20$ | $2683/3040$ | $28.04$ | $16845/32768$ | $59.064$ | $93321/262144$ | **$69.145$** |
| $T$ | $5/6$ | $7/10$ | $45.57$ | $25463/131072$ | $78.798$ | $8765/1048576$ | **$89.521$** |
| $T$ | $17/20$ | $1667/2380$ | $45.53$ | $201007/1048576$ | $78.948$ | $4253/262144$ | **$89.070$** |
| $T$ | $9/10$ | $443/630$ | $45.31$ | $97399/524288$ | $79.293$ | $23379/524288$ | **$87.444$** |
| $T$ | $19/20$ | $269/380$ | $44.93$ | $95047/524288$ | $79.555$ | $97805/1048576$ | **$84.648$** |

*Table 1 (Pointwise admissible bounds): Certified lower bounds on $\max_{e^{i\theta}\in E_n}|\theta|$ at admissible radii in the physical exponentially growing regime ($R \in (2/3, 1)$ for $C$; $R \in [\sqrt{2/3}, 1)$ for $T$), rounded downward from exact dyadic intervals in `m90_results.json`. Exact monic polynomials $Q(u)$, $M_w^2$ values, and endpoint positivity gaps are listed in Appendix Table A1. At $R = 1$, Theorem 3(a) gives $E_n = \partial\mathbb{D}$ ($\delta = 180^\circ$).*

| Map | Radius Interval $I$ | Deg-$2$ $c_{\mathrm{up}}$ | Deg-$2$ $\delta$ ($^\circ$) | Deg-$3$ $c_{\mathrm{up}}$ | Deg-$3$ $\delta$ ($^\circ$) | Best Uniform $\delta$ ($^\circ$) |
|---|:---:|:---:|---:|:---:|---:|---:|
| $C$ | $[4/5, 17/20]$ | $601487/1048576$ | $54.996$ | $590169/1048576$ | $55.748$ | **$55.748$** |
| $C$ | $[17/20, 9/10]$ | $72533/131072$ | $56.400$ | $284121/524288$ | $57.185$ | **$57.185$** |
| $C$ | $[9/10, 19/20]$ | $140559/262144$ | $57.575$ | $34325/65536$ | $58.415$ | **$58.415$** |
| $C$ | $[19/20, 1]$ | $546559/1048576$ | $58.584$ | $523113/1048576$ | $60.074$ | **$60.074$** |
| $T$ | $[102/125, 17/20]$ | $215981/1048576$ | $78.113$ | $89159/524288$ | $80.208$ | **$80.208$** |
| $T$ | $[17/20, 9/10]$ | $214137/1048576$ | $78.216$ | $204641/1048576$ | $78.745$ | **$78.745$** |
| $T$ | $[9/10, 19/20]$ | $209487/1048576$ | $78.475$ | $52459/262144$ | $78.456$ | **$78.475$** |
| $T$ | $[19/20, 1]$ | $215617/1048576$ | $78.133$ | $216413/1048576$ | $78.089$ | **$78.133$** |

*Table 2 (Continuous-interval uniform certificates): Certified uniform lower bounds on $\max_{e^{i\theta}\in E_n}|\theta|$ valid for **every** $R \in I$, via exact rational Bernstein subdivision (`verify_m90.py`). Taking the minimum across the four subintervals proves $\max_{e^{i\theta}\in E_n}|\theta| > 55.748^\circ$ uniformly on $R \in [4/5, 1)$ for $C$ and $> 78.133^\circ$ uniformly across the entire physical range $R \in [\sqrt{2/3}, 1) \subset [102/125, 1]$ for $T$.*

![Certified angular-spread lower bounds across the open exponentially growing regime](supplement/figures/fig1_spectral_arc_bounds.png)

![Polar unit-circle diagram of certified forbidden single-arc caps](supplement/figures/fig3_singularity_forbidden_caps.png)

---

## 6. Theorem 4: Exact Parity Coupling, Algebraic Control Separation, and Verification

**Theorem 4 (Parity Coupling and Sharp Negative Controls).**
1. *(Exact parity-splitting identity.)* *For every $n \in \mathbb{Z}_{\ge 1}$, let $F_n^{\mathrm{odd}}(z) := \sum_{C^j(n) \text{ odd}} C^j(n) z^j$ and $P_n(z) := \sum_{j=0}^{\infty} (C^j(n) \bmod 2) z^j$. Then as formal power series and as analytic functions on $|z| < R_n$,*
   $$\left(1 - \frac{z}{2}\right) F_n(z) = n + z\, F_n^{\mathrm{odd}}(z) + \frac{z}{2} P_n(z). \tag{2}$$
   *Consequently, whenever $R_n < 1$, $F_n(z)$ and $F_n^{\mathrm{odd}}(z)$ have identical singular sets on the circle $|z| = R_n$.*
2. *(Sharpness of hypotheses via explicit controls.)*
   - *(Mersenne ray: integrality and exponential growth alone do not obstruct meromorphy.)* *The linear recurrence $x_{j+1} = 2x_j + 1$ ($x_0 = 1$, so $x_j = 2^{j+1} - 1$) satisfies $R = 1/2 < 1$ yet has rational generating function $\frac{1}{(1-2z)(1-z)}$ (Hankel rank $2$ for all $k \ge 2$). Theorem 1 fails here because no $2$-adic division forces $x_{J_0 + L} = x_{J_0}$.*
   - *(All-odd prefixes: no height-independent finite Hankel-rank shortcut.)* *For every $m \ge 2$, the Collatz seed $n = 2^m - 1$ satisfies $C^j(2^m - 1) = 2^m (3/2)^j - 1$ for $0 \le j < m$, so its $k \times k$ Hankel matrix $(C^{i+j}(2^m - 1))_{0 \le i,j < k}$ has exact rank $2$ for all $2 \le k \le \lfloor (m+1)/2 \rfloor$ despite non-periodicity on that window.*
   - *(Shifted $3x + D$ cycles.)* *Periodic orbits of $3x - 1$ ($5 \to 7 \to 10 \to 5$, shortcut period $3$, Syracuse period $2$; $17 \to \cdots$, shortcut period $11$, Syracuse period $7$) and cleared-denominator positive rational cycles $3x + D$ ($D = 5$, $19 \to 31 \to 49 \to 76 \to 38 \to 19$, period $5$; $D = 1319$, $2059 \to \cdots$, period $11$) satisfy $(2^L - 3^A) x_0 = D\, B(w)$ (where $B(w) := \sum_{j: w_j=1} 3^{A_{>j}} 2^j$ is the itinerary constant) and have rational generating functions of exact finite Hankel rank equal to their period.*

*Proof.* Splitting $F_n(z) = F_n^{\mathrm{even}}(z) + F_n^{\mathrm{odd}}(z)$ and applying $C(x) = x/2$ on evens and $(3x+1)/2$ on odds gives
$$\frac{F_n(z) - n}{z} = \frac{1}{2} F_n^{\mathrm{even}}(z) + \frac{3}{2} F_n^{\mathrm{odd}}(z) + \frac{1}{2} P_n(z) = \frac{1}{2} F_n(z) + F_n^{\mathrm{odd}}(z) + \frac{1}{2} P_n(z),$$
which rearranges to (2). Since $P_n(z)$ has radius of convergence $1$, it is analytic on a neighborhood of $|z| = R_n$ whenever $R_n < 1$, and $1 - z/2$ and $z$ are nonvanishing on $|z| = R_n \in [2/3, 1)$, so $F_n$ and $F_n^{\mathrm{odd}}$ share the exact same analytic continuations across every arc of $|z| = R_n$. The Mersenne, all-odd-prefix, and shifted-cycle formulas follow by direct algebra. $\square$

### Reproducibility and Zero-Float Computational Verification

As computational verification and reproducibility evidence for Theorems 3 and 4, the standalone verifier `verify_m90.py` (strictly exact rational arithmetic) independently certifies:
1. All $16$ admissible pointwise whole-arc inequalities $M_w(Q; R)^2 - P(c) > 0$ on $[c_{\mathrm{up}}, 1]$ (Table 1) and all $16$ continuous-interval uniform certificates $M_{\mathrm{int}}(Q; I)^2 - P(c) > 0$ on $[c_{\mathrm{up}}, 1]$ (Table 2), using exact rational Bernstein subdivision, endpoint signs, Bernstein monotonicity or Sturm root-count checks, and exact dyadic enclosures for $\delta$ in radians and degrees;
2. Identity (2) through degree $100$ ($101$ exact coefficients each) for $n \in \{27, 97, 871, 2^{64}-1, 2^{96}-1\}$;
3. Exact rational Hankel ranks across $684$ windows ($k = 1 \dots 32$ for $C$, $k = 1 \dots 24$ for $T$, $k = 1 \dots 20$ for $U$): seeds $27$ and $97$ achieve full rank $k$ in all three maps; $2^{64}-1$ and $2^{96}-1$ lock at rank $(2, 4, 2)$ in $(C, T, U)$; the linear Mersenne ray locks at rank $2$; and the four nontrivial periodic controls lock at $(3, 5, 2)$, $(11, 18, 7)$, $(5, 8, 3)$, and $(11, 17, 6)$;
4. All five periodic itinerary identities $(2^L - 3^A) x_0 = D\, B(w)$ for $D \in \{1, -1, 5, 1319\}$.

![Exact rational Hankel rank trajectories contrasting Collatz orbits and controls](supplement/figures/fig2_hankel_rank_controls.png)

---

## References

1. S. Wigert, *Sur les fonctions entières*, Öfversigt af Kongl. Vetenskaps-Akademiens Förhandlingar **57** (1900), 1001–1011; see also L. Bieberbach [4].
2. F. Carlson, *Über Potenzreihen mit ganzzahligen Koeffizienten*, Math. Z. **9** (1921), 1–13.
3. J. Hadamard, *Théorème sur les séries entières*, Acta Math. **22** (1899), 55–63.
4. L. Bieberbach, *Analytische Fortsetzung*, Ergebnisse der Mathematik und ihrer Grenzgebiete, Neue Folge, Heft 3, Springer, Berlin, 1955.
5. P. Flajolet and A. Odlyzko, *Singularity analysis of generating functions*, SIAM J. Discrete Math. **3** (1990), no. 2, 216–240.
6. L. Weaver, *Holonomic rigidity and finite recurrence bounds for Collatz trajectories*, rStation `collatz_106` v1 (2026), Theorem 1.
7. J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92** (1985), no. 1, 3–23.

---

## Appendix: Exact Certified Polynomials and Positivity Witnesses

To make Tables 1 and 2 directly checkable from this manuscript without reading `m90_results.json`, Tables A1 and A2 record all $32$ exact monic rational polynomials $Q(u) = \sum_{k=0}^m c_k u^k$ (listed in ascending coefficient order $(c_0, \dots, c_m)$), their exact certified lower bounds $M_w(Q; R)^2$ or $M_{\mathrm{int}}(Q; I)^2$, and exact whole-interval positivity witnesses for $G(c) := M^2 - P(c) > 0$ on $[c_{\mathrm{up}}, 1]$, where $P(\cos\theta) = |Q(e^{-i\theta})|^2$. For $m \in \{2, 3\}$ and $Q(u) = \sum_{k=0}^m c_k u^k$ with $c_k \in \mathbb{Q}$, writing $r_k := \sum_{j=0}^{m-k} c_j c_{j+k}$, we have $P(c) = (r_0 - 2 r_2) + (2 r_1 - 6 r_3) c + 4 r_2 c^2 + 8 r_3 c^3$ (with $r_3 = 0$ when $m = 2$). For Table A1, because positive endpoint values $G(c_{\mathrm{up}}) > 0$ and $G(1) > 0$ alone do not exclude interior sign changes of a cubic gap $G$, the final column also records the exact Bernstein-subdivision positivity witness $(b_{\min}, \text{leaves})$ on $[c_{\mathrm{up}}, 1]$ (confirming $G(c) \ge b_{\min} > 0$ across all leaves of an adaptive dyadic Bernstein partition of $[c_{\mathrm{up}}, 1]$ with at most $8$ leaves, alongside the exact Sturm/monotonicity verification in `verify_m90.py`). For Table A2, each tabulated $M_{\mathrm{int}}(Q; I)^2$ is a conservative rational lower bound certified by comparison with the exact radial Bernstein minima of $Q_R(w)^2$ across $16$ equal rational radial subintervals of $I$ and all legal words $w \in \mathcal{W}_m$; on $[c_{\mathrm{up}}, 1]$, every continuous-interval gap $G(c)$ is certified strictly positive with a single Bernstein leaf (`bernstein_leaves = 1`, i.e., all degree-$m$ Bernstein coefficients of $G$ on $[c_{\mathrm{up}}, 1]$ are bounded below by the listed $b_{\min} > 0$, out of the search budget depth $12$).

### Table A1: Exact Pointwise Polynomial Certificates ($16$ Entries for Table 1)

| Map | $R$ | $m$ | $Q(u)$ ascending $(c_0, \dots, c_m)$ | Exact $M_w(Q; R)^2$ | $c_{\mathrm{up}}$ | $G(c_{\mathrm{up}}) > 0$ | $G(1) > 0$ | Min Bernstein Coeff $b_{\min} > 0$ (Leaves) |
|---|:---:|:---:|---|---|:---:|---|---|---|
| `C` | `4/5` | `2` | `(455/512, -1547/1024, 1)` | `8082649/40960000` | `298707/524288` | `25622226513/21990232555520000` | `35716759/655360000` | `25622226513/21990232555520000 (1)` |
| `C` | `4/5` | `3` | `(-945/512, 3319/1024, -801/256, 1)` | `34468641/64000000` | `104125/262144` | `82637727684866621/18014398509481984000000` | `11456471/16384000000` | `82637727684866621/18014398509481984000000 (1)` |
| `C` | `17/20` | `2` | `(1047/1024, -1667/1024, 1)` | `10961461809/41943040000` | `144789/262144` | `14468439121/10995116277760000` | `4432821809/41943040000` | `14468439121/10995116277760000 (1)` |
| `C` | `17/20` | `3` | `(-123/64, 3371/1024, -1619/512, 1)` | `10530226190961/16777216000000` | `396955/1048576` | `232814457505888537/144115188075855872000000` | `6690190961/16777216000000` | `232814457505888537/144115188075855872000000 (1)` |
| `C` | `9/10` | `2` | `(965/1024, -1533/1024, 1)` | `2327773009/10485760000` | `555199/1048576` | `101913319819/175921860444160000` | `248413009/10485760000` | `101913319819/175921860444160000 (1)` |
| `C` | `9/10` | `3` | `(-2265/1024, 923/256, -1695/512, 1)` | `882944001801/1048576000000` | `383849/1048576` | `12501989657111514777/2305843009213693952000000` | `1223001801/1048576000000` | `12501989657111514777/2305843009213693952000000 (1)` |
| `C` | `19/20` | `2` | `(515/512, -785/512, 1)` | `2643296569/10485760000` | `16845/32768` | `97076373/85899345920000` | `300736569/10485760000` | `97076373/85899345920000 (1)` |
| `C` | `19/20` | `3` | `(-2485/1024, 3907/1024, -3493/1024, 1)` | `70208663241721/67108864000000` | `93321/262144` | `259498750267422677/36028797018963968000000` | `51287241721/67108864000000` | `259498750267422677/36028797018963968000000 (1)` |
| `T` | `5/6` | `2` | `(1495/1024, -363/256, 1)` | `23088025/21233664` | `25463/131072` | `1161410761/356241767399424` | `134491/84934656` | `1161410761/356241767399424 (1)` |
| `T` | `5/6` | `3` | `(-3103/1024, 2869/1024, -1255/512, 1)` | `18692631841/5435817984` | `8765/1048576` | `20935152436919915/11953490159763789447168` | `3356286241/5435817984` | `20935152436919915/11953490159763789447168 (8)` |
| `T` | `17/20` | `2` | `(381/256, -365/256, 1)` | `2961862929/2621440000` | `201007/1048576` | `81482607539/43980465111040000` | `2502929/2621440000` | `81482607539/43980465111040000 (1)` |
| `T` | `17/20` | `3` | `(-821/256, 1493/512, -2577/1024, 1)` | `258250717372761/67108864000000` | `4253/262144` | `34725048275647633/9007199254740992000000` | `38973853372761/67108864000000` | `34725048275647633/9007199254740992000000 (8)` |
| `T` | `9/10` | `2` | `(809/512, -93/64, 1)` | `208600249/163840000` | `97399/524288` | `78469978647/21990232555520000` | `64953/20480000` | `78469978647/21990232555520000 (1)` |
| `T` | `9/10` | `3` | `(-987/256, 3441/1024, -1433/512, 1)` | `5856608121849/1048576000000` | `23379/524288` | `1529196376704445489/72057594037927936000000` | `338807121849/1048576000000` | `1529196376704445489/72057594037927936000000 (7)` |
| `T` | `19/20` | `2` | `(1703/1024, -1511/1024, 1)` | `59176887169/41943040000` | `95047/524288` | `16050126969/43980465111040000` | `30647169/41943040000` | `16050126969/43980465111040000 (1)` |
| `T` | `19/20` | `3` | `(-2303/512, 3857/1024, -1499/512, 1)` | `124713927316521/16777216000000` | `97805/1048576` | `876928730833627331/1152921504606846976000000` | `6078263316521/16777216000000` | `876928730833627331/1152921504606846976000000 (8)` |

### Table A2: Exact Continuous-Interval Polynomial Certificates ($16$ Entries for Table 2)

| Map | $I$ | $m$ | $Q(u)$ ascending $(c_0, \dots, c_m)$ | Conservative $M_{\mathrm{int}}(Q; I)^2$ | $c_{\mathrm{up}}$ | Min Bernstein Coeff $b_{\min} > 0$ (Leaves) |
|---|:---:|:---:|---|---|:---:|---|
| `C` | `[4/5, 17/20]` | `2` | `(455/512, -1531/1024, 1)` | `29836689289/167772160000` | `601487/1048576` | `121319886857/87960930222080000 (1)` |
| `C` | `[4/5, 17/20]` | `3` | `(-455/16, 1531/32, -32, 1)` | `47427692841/256000000` | `590169/1048576` | `2075366311870791223/36028797018963968000000 (1)` |
| `C` | `[17/20, 9/10]` | `2` | `(965/1024, -1549/1024, 1)` | `32545242409/167772160000` | `72533/131072` | `1638890931/2748779069440000 (1)` |
| `C` | `[17/20, 9/10]` | `3` | `(-965/32, 1549/32, -32, 1)` | `210109474129/1024000000` | `284121/524288` | `3933511127683159957/9007199254740992000000 (1)` |
| `C` | `[9/10, 19/20]` | `2` | `(515/512, -793/512, 1)` | `37588291129/167772160000` | `140559/262144` | `1864573197/5497558138880000 (1)` |
| `C` | `[9/10, 19/20]` | `3` | `(-6950218047/838860800, 793/64, -8, 1)` | `227208543600810092409/17592186044416000000` | `34325/65536` | `1348223823000156661859/18446744073709551616000000 (1)` |
| `C` | `[19/20, 1]` | `2` | `(515/512, -785/512, 1)` | `39904457121/167772160000` | `546559/1048576` | `145055052973/87960930222080000 (1)` |
| `C` | `[19/20, 1]` | `3` | `(-17035613/2048000, 785/64, -8, 1)` | `60498108470809/4194304000000` | `523113/1048576` | `349812872253676718189/7378697629483820646400000 (1)` |
| `T` | `[102/125, 17/20]` | `2` | `(1495/1024, -367/256, 1)` | `69582045609559921/65536000000000000` | `215981/1048576` | `151256672179113121/68719476736000000000000 (1)` |
| `T` | `[102/125, 17/20]` | `3` | `(-776470324457/128000000000, 367/64, -4, 1)` | `247588346751370411036849/16384000000000000000000` | `89159/524288` | `1063436766836672066750592359/36028797018963968000000000000000 (1)` |
| `T` | `[17/20, 9/10]` | `2` | `(809/512, -95/64, 1)` | `207907728961/167772160000` | `214137/1048576` | `228241849143/87960930222080000 (1)` |
| `T` | `[17/20, 9/10]` | `3` | `(-53531769/8192000, 95/16, -4, 1)` | `1139353646101969/67108864000000` | `204641/1048576` | `716992523804093346741/147573952589676412928000000 (1)` |
| `T` | `[9/10, 19/20]` | `2` | `(1703/1024, -1543/1024, 1)` | `230245465921/167772160000` | `209487/1048576` | `751672414121/175921860444160000 (1)` |
| `T` | `[9/10, 19/20]` | `3` | `(-1703/8, 1543/8, -128, 1)` | `22827497062969/1024000000` | `52459/262144` | `8845026770928934861/281474976710656000000 (1)` |
| `T` | `[19/20, 1]` | `2` | `(1703/1024, -1543/1024, 1)` | `225018358321/167772160000` | `215617/1048576` | `34542136521/175921860444160000 (1)` |
| `T` | `[19/20, 1]` | `3` | `(-1703/8, 1543/8, -128, 1)` | `222747185521/10240000` | `216413/1048576` | `17445971056158844819/720575940379279360000 (1)` |
