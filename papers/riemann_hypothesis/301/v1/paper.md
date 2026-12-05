# Breaking the Quadratic Polar-Window Barrier and Optimizing the Behrend Certificate in the Condensed Alpöge–Sernau Endgame: Linear Window Compression, Laplace-Moment Slope Optimization, and Exact Behrend Pigeonhole Scaling

## Abstract

In the condensed Alpöge–Sernau GRH framework, all internal automorphic, local-analytic, and Galois-cohomological constraints are polynomial in $x$, yet the top-level endgame forces super-polynomial scales $x_1$ and $b$ via a quadratic polar window $[t, t^2]$ ($t = 10^6 \log x$) and a fixed-dimension Behrend sphere certificate giving $\log b = x^\varepsilon$. We resolve both mechanisms quantitatively. First (**Theorem 1**), we prove a **Linear Polar-Window Compression Theorem**: for polar functions $E, E'$ analytic on $\overline{B}(1+\sigma_0, \sigma_0+\eta)$ ($\sigma_0 > 1, \eta > 0$) and $0 < \alpha < \sigma_0 - 1$, a linear moment order $k = \Theta_\eta(t)$ compresses $[t, t^2]$ to $[t, C(\sigma_0,\alpha,\eta)\,t + C_0]$ with $U > t$ unconditionally, restoring $x_1$ to the polynomial range $[x^{10^6}, e^{C_0} x^{10^6 C}]$ for fixed $(N_0, d)$. Second (**Theorem 2**), we prove $\lim_{\eta \to 0^+} \eta\,C = 4 F(\sigma_0,\alpha)$ with $F(\sigma_0,\alpha) := \frac{\sigma_0 \log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha} > 1$ and $\inf F = 1$ along $(m^2, m^2 - m)$, cutting $F(3,1) = 3\log 3$ by over $3.29\times$ at fixed $\eta$ (subject to Remark 3.1's disk-margin trade-off); without knowing $\eta$, any $\omega(t) \to \infty$ gives $[t, t\,\omega(t)]$ (**Corollary 2.1**). Third (**Theorem 3**), we prove matching upper and exact AM-GM lower bounds for the Behrend pigeonhole certificate $\mathcal{L}(n, M) = n N_{\mathrm{ord}} / M^{n-2}$ under $(LM)^n \le N_{\mathrm{ord}}$ ($N_{\mathrm{ord}} \asymp x^{11}$, $L \asymp \log x$): scaling $n_* \sim \sqrt{22\log x/\log\log x}$ optimizes this certificate to $\exp((2+o(1))\sqrt{22\log x\cdot\log\log x})$, yielding a **conditional** $\varepsilon$-free prime-error bound (**Corollary 3.1**) given a replacement auxiliary-prime theorem (**Remark 3.2**). Selected algebraic identities, limits, and integer certificate bounds are verified by a zero-float test suite; no Lean 4 build is executed.

---

## 1. Introduction and Structural Motivation

Recent structural analyses of the condensed Alpöge–Sernau formalization of the Generalized Riemann Hypothesis [1, 2, 3, 4] revealed a sharp dichotomy between the internal modules and the top-level endgame. Every internal automorphic, local-analytic, height, and Galois-cohomological constraint—spanning the crystalline $x_1$-floor, the three-tier Laplace-method weight-gap closure, the Ribet/odd-Sha congruence bounds, and the coupled row-budget $b$-floor—is strictly **polynomial in the primary scale $x$** [3, 4]. By contrast, the top-level endgame forces both auxiliary scales $x_1$ and $b$ to be **super-polynomial in $x$** via three specific analytic-combinatorial mechanisms:

1. **The quadratic polar window.** To replace a pointwise Prime Number Theorem in arithmetic progressions at the secondary scale $x_1$, the endgame applies a one-sided Landau–Laplace window lemma to two polar prime-error functions $E(v) = R_{d, N_0}(e^v)$ and $E'(v) = R_{d, 1}(e^v)$ (defined explicitly in Section 2.2). The baseline proof uses a fixed center $\sigma_0 = 3$, a fixed tail exponent $\alpha = 1$, and a quadratic moment order $k = \lceil t^2/9 \rceil$ to obtain $u \in [t, t^2]$ with $E(u) - X E'(u) \le e^{-t}$ for all $X \in [0, e^t]$. Setting $t = 10^6 \log x$ forces $\log x_1 = u \in [10^6 \log x, 10^{12}(\log x)^2]$, sending $x_1 = e^u$ up to $\exp(10^{12}(\log x)^2)$, which is super-polynomial in $x$.
2. **The fixed-dimension Behrend sphere certificate.** To construct a large set $T$ of thick infinite places of the CM field $E$ avoiding multiplicative relations $\varphi(\tau/\sigma)^j = \varphi(\rho/\sigma)^i$ for $0 < i < j \le L$ ($L = 324s \asymp \log x$) inside a cyclic subgroup of order $N_{\mathrm{ord}} \asymp x^{11}$, the admissible-data construction applies Behrend's sphere pigeonhole lemma [5] in a **fixed** dimension $n = O(N_0 d / \varepsilon)$. Its guaranteed cardinality bound $|T| \ge B(n, M) = M^{n-2}/n$ incurs a certified density loss of $x^{\varepsilon}$, forcing $\log\log b = \varepsilon \log x$ (i.e., $\log b = x^\varepsilon$ and $b = \exp(x^\varepsilon)$), which in turn degrades the final one-sided prime-error bound to $R_{d, N_0}(x) \le x^{8\varepsilon - 1/2}$.
3. **The fixed-exponent Siegel–Walfisz auxiliary-prime interface.** The admissible-data construction reuses the same fixed integer $n$ as the exponent $A = n$ in a weak Siegel–Walfisz prime-in-short-window lemma requiring $q = (N_0 d)^{2(s+6)} \le (\log b)^{A/6}$. Since $\log q = \Theta(\log x)$, fixing $A$ independently requires $\log b \ge x^{\Omega(1/A)}$.

The purpose of this paper is to determine which of these super-polynomial escalations can be eliminated directly within the analytic and combinatorial framework of [1], and to separate unconditional analytic improvements from conditional endgame consequences and certificate-level limits:

- **The quadratic polar window $[t, t^2]$ is unconditionally removable.** In **Theorem 1**, we prove that for fixed $(N_0, d)$—where the analyticity margin $\eta = R - \sigma_0 > 0$ is a fixed positive constant—a linear moment order $k = \Theta_\eta(t)$ compresses the window from $[t, t^2]$ to the strictly linear window $[t, C(\sigma_0, \alpha, \eta)\,t + C_0]$, returning $x_1 = e^u$ to the **strictly polynomial** regime $x^{10^6} \le x_1 \le e^{C_0} x^{10^6 C}$. While earlier analyses [8, §§2–4; 9, §2.3] already employ localized Mellin moments on intervals linear in the logarithmic variable for zero-detection from one-sided Chebyshev bounds, Theorem 1 establishes the uniform-in-$X \in [0, e^t]$ small-value assertion $E(u) - X E'(u) \le e^{-t}$ needed to replace the quadratic-moment endgame lemma of [1]. In **Theorem 2**, we determine the sharp dependence of the slope $C(\sigma_0, \alpha, \eta)$ on $(\sigma_0, \alpha)$ as $\eta \to 0^+$, proving that the dimensionless factor $F(\sigma_0, \alpha) = \frac{\sigma_0 \log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha}$ satisfies $F(\sigma_0, \alpha) > 1$ strictly with $\inf F = 1$ (cutting the baseline constant $F(3, 1) = 3\log 3 \approx 3.296$ by a factor exceeding $3.29$ at fixed $\eta$, subject to the geometric disk-margin trade-off of **Remark 3.1**). Even when $\eta$ is unknown, **Corollary 2.1** shows that $[t, t^2]$ can be replaced by $[t, t\,\omega(t)]$ for any arbitrarily slowly diverging $\omega(t) \to \infty$.
- **Exact optimization of the Behrend pigeonhole certificate $B(n, M) = M^{n-2}/n$.** Because the sphere lemma guarantees $|T| \ge B(n, M) = M^{n-2}/n$, the actual inverse density satisfies $N_{\mathrm{ord}}/|T| \le \mathcal{L}(n, M) := N_{\mathrm{ord}}/B(n, M) = n N_{\mathrm{ord}}/M^{n-2}$. In **Theorem 3**, we prove matching constructive upper and exact AM-GM lower bounds for this **certificate surrogate** $\mathcal{L}(n, M)$ in the growing-equation-bound regime $L = 324s \asymp \log x$, $\log N_{\mathrm{ord}} \sim 11\log x$: dynamically scaling $n_* \sim \sqrt{22\log x / \log\log x}$ compresses $\mathcal{L}(n, M)$ from $x^\varepsilon$ to $\exp((2+o(1))\sqrt{22\log x \cdot \log\log x})$, and no admissible $(n, M)$ can make the certificate $\mathcal{L}(n, M)$ smaller than $\frac{n}{L^2}\exp(2\sqrt{2\log N_{\mathrm{ord}}\cdot \log L})$. We emphasize explicitly that Theorem 3 optimizes the pigeonhole certificate $\mathcal{L}(n, M)$ rather than lower-bounding the true inverse density $N_{\mathrm{ord}}/|T|$ of all sphere sets or all three-term-free sets (see Section 4.1 and Elkin [7, §3]). Finally, **Corollary 3.1** records the **conditional** $\varepsilon$-free prime-error bound $R_{d, N_0}(x) \le x^{-1/2}\exp(O(\sqrt{\log x \cdot \log\log x}))$ assuming admissible data exist at the optimized $b$ scale, and **Remark 3.2** specifies the exact auxiliary-prime theorem required to realize that scale inside the full construction.

Every theorem below is stated and proved first in exact finite-scale form with explicit constants, and asymptotic or conditional consequences are separated clearly as corollaries.

---

## 2. Linear Polar-Window Compression (Theorem 1)

### 2.1. Polar functions and Laplace–Mellin moments

A measurable function $E : \mathbb{R} \to \mathbb{R}$ is called **polar** (in the sense of Landau's lemma [6]) if there exist a constant $C_E > 0$ and a function $\Phi_E$ analytic on $\{\operatorname{Re} s \ge 1\}$ such that:
1. $|E(v)| \le C_E e^v$ for all $v \ge 0$, and
2. for all $s \in \mathbb{C}$ with $\operatorname{Re} s > 2$,
$$\Phi_E(s) = \int_0^\infty E(v)\, e^{(1-s)v}\,dv.$$

**Lemma 2.1 (Generalized Moment Bound at Arbitrary Center $\sigma_0 > 1$).** *Let $E, E' : \mathbb{R} \to \mathbb{R}$ be polar functions with transforms $\Phi_E, \Phi_{E'}$ analytic on $\{\operatorname{Re} s \ge 1\}$, and fix any real number $\sigma_0 > 1$. Then there exists $\eta > 0$ (depending on $\Phi_E, \Phi_{E'}, \sigma_0$) such that both $\Phi_E$ and $\Phi_{E'}$ are analytic on the closed disk $\overline{B}(1+\sigma_0, \sigma_0 + \eta)$. Setting $R := \sigma_0 + \eta > \sigma_0$, there exists an explicit threshold $M_0 = M_0(\Phi_E, \Phi_{E'}, \sigma_0, \eta) \ge 1$ such that for every $t \ge M_0$:*
1. $|E(v)| \le t e^v$ *and* $|E'(v)| \le t e^v$ *for all $v \ge 0$, and*
2. *for every integer $k \ge 0$, the functions $v \mapsto v^k e^{-\sigma_0 v} E(v)$ and $v \mapsto v^k e^{-\sigma_0 v} E'(v)$ are integrable on $(0, \infty)$ and satisfy*
$$\left|\int_0^\infty v^k e^{-\sigma_0 v} E(v)\,dv\right| \le \frac{k!\,t}{R^k}, \qquad \left|\int_0^\infty v^k e^{-\sigma_0 v} E'(v)\,dv\right| \le \frac{k!\,t}{R^k}. \tag{2.1}$$

*Proof.* The closed disk $\overline{B}(1+\sigma_0, \sigma_0)$ is compact and contained in $\{\operatorname{Re} s \ge 1\}$ (since $|s - (1+\sigma_0)| \le \sigma_0 \implies \operatorname{Re} s \ge 1$). Because the common domain of analyticity of $\Phi_E$ and $\Phi_{E'}$ is open and contains $\{\operatorname{Re} s \ge 1\}$, there exists $\eta > 0$ such that $\overline{B}(1+\sigma_0, R)$ with $R = \sigma_0 + \eta$ lies inside the common analyticity domain. Since $\operatorname{Re}(1+\sigma_0) = 1+\sigma_0 > 2$, differentiation under the integral sign (justified by dominated convergence using $|E(v)| \le C_E e^v$ and $v^k e^{-\varepsilon v} \le k!/\varepsilon^k$) yields for all $k \ge 0$:
$$\Phi_E^{(k)}(1+\sigma_0) = \int_0^\infty (-v)^k e^{-\sigma_0 v} E(v)\,dv,$$
and similarly for $E'$. By Cauchy's inequality on the circle $|s - (1+\sigma_0)| = R$,
$$\left|\frac{\Phi_E^{(k)}(1+\sigma_0)}{k!}\right| R^k \le \sup_{|z - (1+\sigma_0)| = R} |\Phi_E(z)| < \infty,$$
and likewise for $\Phi_{E'}$. Setting
$$M_0 := \max\!\left(1,\; C_E,\; C_{E'},\; \sup_{|z - (1+\sigma_0)| = R} |\Phi_E(z)|,\; \sup_{|z - (1+\sigma_0)| = R} |\Phi_{E'}(z)|\right),$$
both (1) and (2.1) hold for every $t \ge M_0$ and every $k \ge 0$. $\square$

### 2.2. Theorem 1: Strictly linear polar-window compression

**Theorem 1 (Linear Polar-Window Compression).** *Let $E, E' : \mathbb{R} \to \mathbb{R}$ be polar functions, let $\sigma_0 > 1$, and let $\eta > 0$, $R = \sigma_0 + \eta$, and $M_0 \ge 1$ be given by Lemma 2.1. Fix any real parameter $\alpha$ satisfying $0 < \alpha < \sigma_0 - 1$, and set $\gamma := \sigma_0 - 1 - \alpha > 0$. For every real $t \ge M_0$, define the exact finite-scale parameters:*
$$k(t) := \left\lceil \frac{(\eta + 4)t + \log(3\sigma_0)}{\log(1 + \eta/\sigma_0)} \right\rceil \in \mathbb{N}, \qquad U(t) := \frac{3t + \big(k(t) + 1\big)\log(\sigma_0/\alpha) + \log 4}{\sigma_0 - 1 - \alpha}. \tag{2.2}$$
*Then:*
1. *(Unconditional non-degeneracy)* $U(t) > t$ *for every $t > 0$ and every admissible $(\sigma_0, \alpha, \eta)$.*
2. *(Linear window upper bound)* $U(t) \le C(\sigma_0, \alpha, \eta)\,t + C_0(\sigma_0, \alpha, \eta)$, *where*
$$C(\sigma_0, \alpha, \eta) := \frac{3 + \dfrac{(\eta + 4)\log(\sigma_0/\alpha)}{\log(1 + \eta/\sigma_0)}}{\sigma_0 - 1 - \alpha}, \qquad C_0(\sigma_0, \alpha, \eta) := \frac{\left(\dfrac{\log(3\sigma_0)}{\log(1+\eta/\sigma_0)} + 2\right)\log(\sigma_0/\alpha) + \log 4}{\sigma_0 - 1 - \alpha}. \tag{2.3}$$
3. *(One-sided window existence)* *For every $t \ge M_0$ and every $X \in [0, e^t]$, there exists $u \in [t, U(t)]$ such that*
$$E(u) - X E'(u) \le e^{-t}. \tag{2.4}$$

*Proof.*
**Step 1 (Unconditional proof of $U(t) > t$).** Since $\sigma_0 > 1$ and $\eta > 0$, we have $\log(3\sigma_0) > 0$ and the elementary inequality $\log(1 + \eta/\sigma_0) < \eta/\sigma_0$. Hence
$$k(t) \ge \frac{(\eta + 4)t + \log(3\sigma_0)}{\log(1 + \eta/\sigma_0)} > \frac{\sigma_0(\eta + 4)}{\eta}\,t.$$
Using $\log(\sigma_0/\alpha) > 0$ and $\log 4 > 0$, we obtain
$$U(t) > \frac{k(t)\log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha} > \frac{\eta + 4}{\eta} \cdot \frac{\sigma_0\log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha}\,t.$$
Now set $w := \sigma_0/\alpha > 1$. By the strict inequality $\log w > 1 - 1/w$ (for all $w > 1$),
$$\sigma_0 \log\!\left(\frac{\sigma_0}{\alpha}\right) > \sigma_0\left(1 - \frac{\alpha}{\sigma_0}\right) = \sigma_0 - \alpha > \sigma_0 - 1 - \alpha > 0, \tag{2.5}$$
so $\frac{\sigma_0 \log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha} > 1$. Since $\frac{\eta + 4}{\eta} = 1 + \frac{4}{\eta} > 1$, it follows that $U(t) > t$ unconditionally.

**Step 2 (Linear upper bound).** Since $k(t) < \frac{(\eta+4)t + \log(3\sigma_0)}{\log(1+\eta/\sigma_0)} + 1$, substituting $k(t) + 1 < \frac{(\eta+4)t + \log(3\sigma_0)}{\log(1+\eta/\sigma_0)} + 2$ into (2.2) yields (2.3) immediately.

**Step 3 (Pointwise domination and integral contradiction).** Fix $t \ge M_0$ (in particular $t \ge 1$) and $X \in [0, e^t]$. Suppose for contradiction that $E(v) - X E'(v) > e^{-t}$ for all $v \in [t, U(t)]$. Set
$$A := \eta + 3, \qquad B := 2t - (\sigma_0 - 1 - \alpha)\,U(t), \qquad k := k(t),$$
and consider the integrable function on $(0, \infty)$:
$$g(v) := v^k \Big( e^{-Rv + At} + e^{-\alpha v + B} + e^{-\sigma_0 v}\big(E(v) - X E'(v) - e^{-t}\big) \Big). \tag{2.6}$$
We claim that $g(v) \ge 0$ for every $v > 0$:
- *Case 1 ($v \in [t, U(t)]$):* By hypothesis $E(v) - X E'(v) - e^{-t} > 0$, while $e^{-Rv+At} > 0$ and $e^{-\alpha v + B} > 0$, so $g(v) > 0$.
- *Case 2 ($v \in (0, t) \cup (U(t), \infty)$):* By Lemma 2.1(1), $X \in [0, e^t]$, and $e^{-t} \le 1 < e^v$ (since $t > 0$ and $v > 0$),
$$-\big(E(v) - X E'(v) - e^{-t}\big) \le |E(v)| + X|E'(v)| + e^{-t} \le (t + tX + 1)e^v.$$
Because $X \le e^t$ and $e^t \ge t + 1$ for all $t \ge 0$, we have the exact identity
$$(t + 1)e^t - (t e^t + t + 1) = e^t - t - 1 \ge 0 \implies t + tX + 1 \le t e^t + t + 1 \le (t+1)e^t \le e^{2t}. \tag{2.7}$$
Consequently,
$$-e^{-\sigma_0 v}\big(E(v) - X E'(v) - e^{-t}\big) \le e^{(1-\sigma_0)v + 2t}. \tag{2.8}$$
  - *Subcase 2a ($0 < v < t$):* Since $R = \sigma_0 + \eta$ and $A = \eta + 3$,
  $$(At - Rv) - \big((1-\sigma_0)v + 2t\big) = (\eta + 1)(t - v) > 0,$$
  so $e^{-Rv + At} > e^{(1-\sigma_0)v + 2t}$ and hence $g(v) > 0$.
  - *Subcase 2b ($v > U(t)$):* Since $B = 2t - (\sigma_0 - 1 - \alpha)U(t)$,
  $$(-\alpha v + B) - \big((1-\sigma_0)v + 2t\big) = (\sigma_0 - 1 - \alpha)\big(v - U(t)\big) > 0,$$
  so $e^{-\alpha v + B} > e^{(1-\sigma_0)v + 2t}$ and hence $g(v) > 0$.

Thus $g(v) \ge 0$ for all $v > 0$, whence $\int_0^\infty g(v)\,dv \ge 0$.

On the other hand, evaluating $\int_0^\infty v^k e^{-cv}\,dv = k!/c^{k+1}$ ($c > 0$) and applying Lemma 2.1(2) together with $t + tX < t + tX + 1 \le e^{2t}$ gives:
$$\int_0^\infty g(v)\,dv \le \frac{k!\,e^{At}}{R^{k+1}} + \frac{k!\,e^{B}}{\alpha^{k+1}} + \frac{k!\,e^{2t}}{R^k} - \frac{k!\,e^{-t}}{\sigma_0^{k+1}}. \tag{2.9}$$
Let $M := k!\,e^{-t} / \sigma_0^{k+1} > 0$. By definition of $k = k(t)$ in (2.2), we have $(R/\sigma_0)^k = (1 + \eta/\sigma_0)^k \ge 3\sigma_0 e^{(\eta+4)t}$. Comparing each of the three positive terms in (2.9) against $M$:
1. $\dfrac{k!\,e^{At}/R^{k+1}}{M} = e^{(\eta+4)t}\left(\dfrac{\sigma_0}{R}\right)^{k+1} < e^{(\eta+4)t}\left(\dfrac{\sigma_0}{R}\right)^k \le \dfrac{1}{3\sigma_0} < \dfrac{1}{3}$ (since $\sigma_0/R < 1$ and $\sigma_0 > 1$).
2. $\dfrac{k!\,e^B/\alpha^{k+1}}{M} = e^{3t - (\sigma_0 - 1 - \alpha)U(t)}\left(\dfrac{\sigma_0}{\alpha}\right)^{k+1} = \dfrac{1}{4}$ (by exact definition of $U(t)$ in (2.2)).
3. $\dfrac{k!\,e^{2t}/R^k}{M} = \sigma_0 e^{3t}\left(\dfrac{\sigma_0}{R}\right)^k \le \sigma_0 e^{3t} \cdot \dfrac{e^{-(\eta+4)t}}{3\sigma_0} = \dfrac{e^{-(\eta+1)t}}{3} < \dfrac{1}{3}$ (since $\eta > 0, t > 0$).

Summing the three ratios yields
$$\int_0^\infty g(v)\,dv < \left(\frac{1}{3} + \frac{1}{4} + \frac{1}{3} - 1\right) M = -\frac{1}{12} M < 0,$$
contradicting $\int_0^\infty g(v)\,dv \ge 0$. Hence there exists $u \in [t, U(t)]$ satisfying (2.4). $\square$

*Remark 2.1 (Comparison with localized Mellin moments in [8, 9]).* Earlier rStation analyses of the top-level prime-error criterion [8, §§2–4; 9, §2.3] also use localized Mellin moments on intervals that are linear in the logarithmic variable to deduce zero-free regions or detect zeros of $\zeta$ and Dirichlet $L$-functions from one-sided Chebyshev estimates. Theorem 1 addresses a distinct quantitative assertion: rather than detecting a singularity from a global one-sided hypothesis, it assumes analyticity on $\overline{B}(1+\sigma_0, \sigma_0+\eta)$ and produces, **uniformly for all $X \in [0, e^t]$**, a single point $u$ in the strictly linear window $[t, C(\sigma_0, \alpha, \eta)t + C_0]$ where the linear combination $E(u) - X E'(u)$ is bounded above by $e^{-t}$. This directly replaces the quadratic-moment window $[t, t^2]$ in [1].

#### Application to the non-split prime-error function $R_{d, M}(x)$

Fix a modulus $M \ge 1$ and a prime $d \equiv 7 \pmod 8$ coprime to $M$, and let $\chi_d(\nu) := (\frac{\nu}{d})$ denote the Legendre symbol. Define the weighted non-split indicator $\lambda_{d, M}(\nu) := \Lambda(\nu)(1 - \chi_d(\nu))$ if $\nu \equiv 1 \pmod M$ and $0$ otherwise (where $\Lambda$ is the von Mangoldt function). The normalized prime-error remainder $R_{d, M}(x)$ (often abbreviated $R_M(x)$ when $d$ is fixed) is defined for $x > 0$ by
$$R_{d, M}(x) := \sum_{1 \le \nu \le x} \lambda_{d, M}(\nu)\left(\frac{1}{\nu} - \frac{1}{x}\right) - \frac{\log x}{\varphi(M)} - \operatorname{Re}\!\left(\frac{1}{\varphi(M)}\left(\sum_{\xi \bmod M}\!\left(\frac{\widetilde{L}'}{\widetilde{L}}(1, \xi\chi_d) - \frac{\widetilde{L}'}{\widetilde{L}}(1, \xi)\right) - 1\right)\right), \tag{2.10}$$
where $\xi$ ranges over Dirichlet characters modulo $M$ and $\widetilde{L}$ denotes the entire completed $L$-function (so that for $M = 1$, the subtracted constant equals $-1 - (\gamma - \operatorname{Re}(L'/L(1, \chi_d)))$).

**Corollary 1.1 (Polynomial Compression of the Secondary Scale $x_1$).** *For any fixed modulus $N_0 \ge 1$ and prime $d \equiv 7 \pmod 8$ coprime to $N_0$, the functions $E(v) = R_{d, N_0}(e^v)$ and $E'(v) = R_{d, 1}(e^v)$ are polar [1] with a fixed analyticity margin $\eta = \eta(N_0, d, \sigma_0) > 0$. Setting $t = 10^6 \log x$ in Theorem 1 yields, for all sufficiently large $x$, a secondary scale $x_1 = e^u$ in the strictly polynomial range*
$$x^{10^6} \le x_1 \le e^{C_0}\, x^{10^6 C(\sigma_0, \alpha, \eta)}$$
*satisfying $R_{d, N_0}(x_1) - X R_{d, 1}(x_1) \le x^{-10^6}$ uniformly for every $X \in [0, x^{10^6}]$ (in particular for $X = \#\mathrm{tops}/\#\mathrm{thick}$ whenever $\#\mathrm{tops}/\#\mathrm{thick} \le x^{10^6}$), replacing the super-polynomial upper endpoint $\exp(10^{12}(\log x)^2)$ of the baseline quadratic window.*

---

## 3. Exact Optimization of the Laplace-Moment Slope and Universal $\eta$-Free Windows (Theorem 2)

Because the analyticity margin $\eta = R - \sigma_0 > 0$ of the Dirichlet $L$-function transforms $\Phi_E, \Phi_{E'}$ near $\operatorname{Re} s = 1$ can be very small (governed by the nearest zero of $L(s, \xi)$ or $L(s, \xi\chi_d)$ to the disk $\overline{B}(1+\sigma_0, \sigma_0)$), the asymptotic behavior of the linear window slope $C(\sigma_0, \alpha, \eta)$ as $\eta \to 0^+$ determines the exponent of $x_1$.

**Theorem 2 (Exact Slope Optimization).** *Define the dimensionless Laplace-moment slope factor on the admissible domain $\mathcal{D} := \{(\sigma_0, \alpha) \in \mathbb{R}^2 : \sigma_0 > 1,\; 0 < \alpha < \sigma_0 - 1\}$ by*
$$F(\sigma_0, \alpha) := \frac{\sigma_0 \log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha}. \tag{3.1}$$
*Then:*
1. *(Small-margin asymptotic)* *For every fixed $(\sigma_0, \alpha) \in \mathcal{D}$,*
$$\lim_{\eta \to 0^+} \eta\, C(\sigma_0, \alpha, \eta) = 4\, F(\sigma_0, \alpha). \tag{3.2}$$
2. *(Strict lower bound and exact infimum)* *For every $(\sigma_0, \alpha) \in \mathcal{D}$, $F(\sigma_0, \alpha) > 1$ strictly, and*
$$\inf_{(\sigma_0, \alpha) \in \mathcal{D}} F(\sigma_0, \alpha) = 1. \tag{3.3}$$
*Explicitly, along the one-parameter family $(\sigma_0, \alpha) = (m^2, m^2 - m)$ ($m \ge 2$ integer),*
$$1 < F(m^2, m^2 - m) = \frac{m^2}{m - 1}\log\!\left(1 + \frac{1}{m - 1}\right) < \frac{m^2}{(m - 1)^2} \longrightarrow 1 \qquad (m \to \infty). \tag{3.4}$$
3. *(Quantitative improvement over baseline parameters at fixed $\eta$)* *At the baseline choice $(\sigma_0, \alpha) = (3, 1)$, $F(3, 1) = 3\log 3 > \frac{327}{100}$ ($\approx 3.2958$). Already at $m = 100$ ($\sigma_0 = 10^4, \alpha = 9900$), $F(10^4, 9900) < \frac{10000}{9801} < \frac{103}{100}$, reducing the leading window-slope constant $4F(\sigma_0, \alpha)$ at fixed $\eta$ by a factor strictly exceeding $\frac{327}{100}/\frac{10000}{9801} > 3.17$ (and approaching $3\log 3 \approx 3.296$ as $m \to \infty$).*

*Proof.*
For (1), using $\lim_{\eta \to 0^+} \frac{\eta}{\log(1 + \eta/\sigma_0)} = \sigma_0$ in (2.3) gives
$$\lim_{\eta \to 0^+} \eta\, C(\sigma_0, \alpha, \eta) = \frac{0 + 4\,\sigma_0\log(\sigma_0/\alpha)}{\sigma_0 - 1 - \alpha} = 4\,F(\sigma_0, \alpha).$$
For (2), the strict inequality $F(\sigma_0, \alpha) > 1$ was proved in (2.5). Evaluating $F$ at $\sigma_0 = m^2$, $\alpha = m^2 - m$ ($m \ge 2$) gives $\sigma_0 - 1 - \alpha = m - 1 > 0$ and $\sigma_0/\alpha = \frac{m}{m-1} = 1 + \frac{1}{m-1}$. By the strict inequality $\log(1 + y) < y$ for $y = \frac{1}{m-1} > 0$,
$$F(m^2, m^2 - m) = \frac{m^2}{m-1}\log\!\left(1 + \frac{1}{m-1}\right) < \frac{m^2}{(m-1)^2}.$$
Since $\lim_{m \to \infty} \frac{m^2}{(m-1)^2} = 1$, we conclude $\inf_{\mathcal{D}} F = 1$. Part (3) follows by exact rational comparison $\log 3 > \frac{109}{100}$ (so $3\log 3 > \frac{327}{100}$) and $\frac{100^2}{99^2} = \frac{10000}{9801} < \frac{103}{100}$. $\square$

*Remark 3.1 (Geometric trade-off with $\eta$).* When $\Phi_E$ has a singularity at $s = 1 - \delta_0 + i\gamma_0$ ($\delta_0 > 0$), the disk $\overline{B}(1+\sigma_0, \sigma_0 + \eta)$ remains zero-free up to $\eta \approx \delta_0 + \frac{\gamma_0^2}{2\sigma_0}$ (for $|\gamma_0| \ll \sigma_0$), which decreases toward $\delta_0$ as $\sigma_0$ grows. Consequently, optimizing $F(\sigma_0, \alpha)$ while treating $\eta$ as fixed does not automatically produce a $3.29$-fold slope reduction for a specific transform whose available disk margin $\eta(\sigma_0)$ shrinks with $\sigma_0$. The full $3\log 3 \to 1$ compression is realized when the limiting singularity is real (or near the real axis, $|\gamma_0|^2 \ll \sigma_0 \delta_0$), where $\eta \approx \delta_0$ is independent of $\sigma_0$.

**Corollary 2.1 (Universal $\eta$-Free Sub-Quadratic Windows).** *Even if one requires a window statement completely independent of $\eta$ (as in the baseline endgame), the quadratic endpoint $t^2$ is unnecessary. Let $\omega : (0, \infty) \to (0, \infty)$ be any function with $\lim_{t \to \infty} \omega(t) = \infty$. For any pair of polar functions $E, E'$, there exists $T_0 = T_0(E, E', \omega)$ such that for all $t \ge T_0$ and all $X \in [0, e^t]$, there exists $u \in [t, t\,\omega(t)]$ with $E(u) - X E'(u) \le e^{-t}$.*

*Proof.* Fix $(\sigma_0, \alpha) = (3, 1)$ and let $R = 3 + \eta > 3$ be given by Lemma 2.1. Set $U = t\,\omega(t)$ and $k = \lceil t\,\omega(t)/9 \rceil$. In the integral bound (2.9) with $A = 7$ (valid since $\eta < 1$ without loss of generality) and $B = 2t - U$:
- Ratios 1 and 3 are bounded by $e^{8t}(3/R)^k$ and $3 e^{3t}(3/R)^k$, both $< 1/3$ as soon as $k \log(R/3) \ge 8t + \log 9$, which holds for all sufficiently large $t$ since $\omega(t) \to \infty$ (specifically, as soon as $\omega(t) \ge \frac{99}{\log(R/3)}$ and $t \ge 9$).
- Ratio 2 equals $e^{3t - U} 3^{k+1}$, which is $\le 1/3$ whenever $U \ge 3t + (k+2)\log 3$. Since $k \le t\,\omega(t)/9 + 1$ and $\log 3 < \frac{11}{10}$ (so $1 - \frac{\log 3}{9} > 1 - \frac{11}{90} > \frac{8}{10}$), we have
$$U - 3t - (k+2)\log 3 \ge \frac{8}{10} t\,\omega(t) - 3t - 3\log 3 > 0$$
for all $t \ge 10$ with $\omega(t) \ge 5$. Hence $\int_0^\infty g(v)\,dv < 0$, yielding the contradiction. $\square$

---

## 4. Exact Optimization of the Behrend Pigeonhole Certificate (Theorem 3)

Having eliminated the quadratic polar window $[t, t^2]$ as a source of super-polynomial scale, we now analyze the second super-polynomial mechanism: the Behrend sphere pigeonhole certificate used to lower-bound the cardinality of thick infinite places in the admissible-data existence theorem [1].

### 4.1. The Behrend pigeonhole cardinality certificate vs. actual inverse density

Let $\varphi : G \to H$ be a homomorphism of finite commutative groups, let $g \in G$ have $N_{\mathrm{ord}} := \operatorname{ord}(\varphi(g)) \ge 2$, and let $L \ge 1$ be the maximum equation-ratio bound. Behrend's sphere pigeonhole lemma [5] (as used in [1]) takes an integer dimension $n \ge 3$ and box side $M \ge 1$ satisfying the non-wraparound constraint
$$(LM)^n \le N_{\mathrm{ord}}, \tag{4.1}$$
and produces a subset $T \subseteq \{c g^e\}$ avoiding all non-trivial relations $\varphi(\tau/\sigma)^j = \varphi(\rho/\sigma)^i$ ($0 < i < j \le L$) of **guaranteed** cardinality at least
$$B(n, M) := \frac{M^n}{n M^2} = \frac{M^{n-2}}{n}. \tag{4.2}$$
Consequently, the actual inverse density of $T$ inside the cyclic orbit satisfies the upper bound
$$\frac{N_{\mathrm{ord}}}{|T|} \le \frac{N_{\mathrm{ord}}}{B(n, M)} =: \mathcal{L}(n, M) = \frac{n N_{\mathrm{ord}}}{M^{n-2}}. \tag{4.3}$$

**Distinction between certificate optimization and intrinsic lower bounds.** The quantity $\mathcal{L}(n, M)$ is the **Behrend pigeonhole density-loss certificate**—an upper bound on $N_{\mathrm{ord}}/|T|$ supplied by (4.2). A lower bound on $\mathcal{L}(n, M)$ characterizes the exact optimal scale attainable from the certificate (4.2) itself, but does *not* by itself lower-bound the true inverse density $N_{\mathrm{ord}}/|T|$ of sphere sets or of arbitrary three-term-free subsets. For a concrete finite illustration, take $n = 3, M = 2, L = 2$, and $N_{\mathrm{ord}} = 64 = (LM)^n$: the squared-norm-$1$ sphere in $\{0, 1\}^3$ maps in base $4$ to $T = \{1, 4, 16\} \subset \mathbb{Z}/64\mathbb{Z}$, which avoids all non-trivial relations $2(\tau - \sigma) = \rho - \sigma \pmod{64}$ and has actual inverse density $N_{\mathrm{ord}}/|T| = 64/3$, strictly below the certificate value $\mathcal{L}(3, 2) = 96$. Furthermore, variable-dimension optimization in Behrend's construction is classical, and Elkin [7, §3] sharpens the sphere cardinality guarantee from $M^{n-2}/n$ to order $M^{n-2}/\sqrt{n}$ (which replaces the factor $n$ in (4.3) by $O(\sqrt{n})$, altering only the lower-order $O(\log\log x)$ prefactor while leaving the leading exponential scale $\exp(2\sqrt{2\log N_{\mathrm{ord}}\cdot \log L})$ unchanged). In Theorem 3 we establish the exact finite-scale and asymptotic optimum of the certificate $\mathcal{L}(n, M)$ specifically in the growing-equation-bound regime $L = 324s \asymp \log x$, $\log N_{\mathrm{ord}} \sim 11\log x$ of [1].

### 4.2. Theorem 3: Exact two-sided optimization of $\mathcal{L}(n, M)$

**Theorem 3 (Exact Optimization of the Behrend Pigeonhole Certificate).** *Let $N_{\mathrm{ord}} \ge 2$ and $L \ge 2$ be real numbers (or integers).*
1. *(Exact lower bound for the certificate $\mathcal{L}(n, M)$)* *For every integer $n \ge 3$ and every real $M \ge 1$ satisfying $(LM)^n \le N_{\mathrm{ord}}$,*
$$\mathcal{L}(n, M) \ge \frac{n}{L^2} \, N_{\mathrm{ord}}^{2/n} L^n \ge \frac{n}{L^2} \exp\!\left(2\sqrt{2\log N_{\mathrm{ord}} \cdot \log L}\right). \tag{4.4}$$
2. *(Matching constructive upper bound)* *Let $n_* := \max\!\left(3,\; \left\lfloor \sqrt{\frac{2\log N_{\mathrm{ord}}}{\log L}} \right\rfloor\right)$. Whenever $N_{\mathrm{ord}}^{1/n_*} \ge 2L$, there exists a power of two $M_* = 2^k \ge 1$ satisfying $(LM_*)^{n_*} \le N_{\mathrm{ord}}$ and $M_* \ge \frac{1}{2} N_{\mathrm{ord}}^{1/n_*} / L$, for which*
$$\mathcal{L}(n_*, M_*) \le \frac{n_*\, 2^{n_* - 2}}{L^2} \, N_{\mathrm{ord}}^{2/n_*} L^{n_*}. \tag{4.5}$$
*In particular, the ratio between the constructive upper bound (4.5) and the exact lower bound $\frac{n_*}{L^2} N_{\mathrm{ord}}^{2/n_*} L^{n_*}$ is strictly $2^{n_* - 2}$.*
3. *(Asymptotic optimum in the growing-$L$ endgame regime)* *In the admissible-data regime where $\log N_{\mathrm{ord}} = (11 + o(1))\log x$ and $L = 324s$ satisfies $\log L = (1 + o(1))\log\log x$, the optimal dimension is $n_* = (1 + o(1))\sqrt{\frac{22\log x}{\log\log x}}$, the condition $N_{\mathrm{ord}}^{1/n_*} \ge 2L$ holds for all sufficiently large $x$, and the minimum value of the Behrend pigeonhole certificate satisfies the exact two-sided asymptotic*
$$\log \min_{(LM)^n \le N_{\mathrm{ord}}} \mathcal{L}(n, M) = \big(2 + o(1)\big)\sqrt{22\log x \cdot \log\log x}. \tag{4.6}$$

*Proof.*
**Part 1 (Lower bound).** The constraint $(LM)^n \le N_{\mathrm{ord}}$ implies $M \le N_{\mathrm{ord}}^{1/n} / L$. Raising both sides to the positive power $n - 2$ yields $M^{n-2} \le N_{\mathrm{ord}}^{(n-2)/n} L^{-(n-2)}$, equivalently
$$\frac{\big(N_{\mathrm{ord}} / M^{n-2}\big)^n}{N_{\mathrm{ord}}^2 \, L^{n(n-2)}} = \left(\frac{N_{\mathrm{ord}}}{(LM)^n}\right)^{n-2} \ge 1.$$
Hence $\mathcal{L}(n, M) = n N_{\mathrm{ord}} / M^{n-2} \ge \frac{n}{L^2} N_{\mathrm{ord}}^{2/n} L^n$. Taking the logarithm of $N_{\mathrm{ord}}^{2/n} L^n$ and applying the exact algebraic identity (AM-GM):
$$\frac{2\log N_{\mathrm{ord}}}{n} + n\log L = 2\sqrt{2\log N_{\mathrm{ord}} \cdot \log L} + \left(\sqrt{\frac{2\log N_{\mathrm{ord}}}{n}} - \sqrt{n\log L}\right)^2 \ge 2\sqrt{2\log N_{\mathrm{ord}} \cdot \log L}, \tag{4.7}$$
gives (4.4) unconditionally.

**Part 2 (Constructive upper bound).** If $N_{\mathrm{ord}}^{1/n_*} \ge 2L$, then $Q := N_{\mathrm{ord}}^{1/n_*} / L \ge 2$. Let $k := \lfloor \log_2 Q \rfloor \ge 1$ and $M_* := 2^k$. Then $Q/2 < M_* \le Q$, so $(L M_*)^{n_*} \le (LQ)^{n_*} = N_{\mathrm{ord}}$ and
$$\mathcal{L}(n_*, M_*) = \frac{n_* N_{\mathrm{ord}}}{M_*^{n_* - 2}} \le \frac{n_* N_{\mathrm{ord}}}{(Q/2)^{n_* - 2}} = 2^{n_* - 2} \cdot \frac{n_*}{L^2}\, N_{\mathrm{ord}}^{2/n_*} L^{n_*},$$
proving (4.5) and the exact ratio $2^{n_* - 2}$.

**Part 3 (Endgame asymptotics).** In the admissible-data construction of [1], $s = 22(e+1)$ with $2^{e+1} \in [x^{1/2}, 2x^{1/2}]$ gives $2^s \asymp x^{11}$, while the cyclic subgroup order satisfies $2^s / M_{\mathrm{cyc}} \le N_{\mathrm{ord}} \le 2^s$ with $M_{\mathrm{cyc}} = N_0 \cdot 3^{\lfloor\log_3 s\rfloor + 5} = O(N_0 \log x)$, so $\log N_{\mathrm{ord}} = 11\log x - O(\log\log x)$ and $\log L = \log(324s) = \log\log x + O(1)$. Writing $r := \sqrt{2\log N_{\mathrm{ord}} / \log L}$ and $n_* = \lfloor r \rfloor \sim \sqrt{22\log x / \log\log x}$ (so $0 \le r - n_* < 1$), we have:
- $\log(N_{\mathrm{ord}}^{1/n_*}) = \frac{\log N_{\mathrm{ord}}}{n_*} \sim \sqrt{\frac{11}{2}\log x \cdot \log\log x} \gg \log(2L) \sim \log\log x$, so $N_{\mathrm{ord}}^{1/n_*} \ge 2L$ holds for all large $x$;
- the rounding penalty in (4.7) is exactly
$$\left(\sqrt{\frac{2\log N_{\mathrm{ord}}}{n_*}} - \sqrt{n_*\log L}\right)^2 = \frac{\log L}{n_*}\,(r - n_*)^2 \le \frac{\log L}{n_*} = O\!\left(\frac{\log L}{n_*}\right) = o(1)$$
(since $\log L \sim \log\log x$ and $n_* \sim \sqrt{22\log x/\log\log x}$);
- the power-of-two factor $(n_* - 2)\log 2 = O(\sqrt{\log x / \log\log x}) = o(\sqrt{\log x \cdot \log\log x})$;
- and the prefactor $\log(n_*/L^2) = O(\log\log x) = o(\sqrt{\log x \cdot \log\log x})$.

Combining (4.4) and (4.5) gives (4.6). (Multiplying by the tower-degree ratio $\mathrm{towerDeg}(s)/N_{\mathrm{ord}} = O(N_0 (\log x)^2)$ adds only $O(\log\log x)$, leaving the leading constant $2\sqrt{22}$ unchanged; likewise, replacing $B(n, M) = M^{n-2}/n$ by Elkin's $O(M^{n-2}/\sqrt{n})$ [7, §3] shifts $\log \mathcal{L}$ by only $\frac{1}{2}\log n_* + O(1) = O(\log\log x)$.) $\square$

---

## 5. Conditional Prime-Error Consequences and the Admissible-Data Interface

### 5.1. The admissible-data input contract

For fixed parameters $(N_0, d)$ (with $d \equiv 7 \pmod 8$ prime, $\gcd(N_0, d) = 1$, and CM base field $K = \mathbb{Q}(\sqrt{-d})$) and primary scale $x = e^{\log x}$, an **admissible data tuple** in [1] consists of:
1. real logarithmic scales $(\log x, \log x_1, \log b)$ and integer parameters $(s, m, r)$ satisfying $s \le 32\log x$, $m = 2^{e+1} \in [x^{1/2}, 2x^{1/2}]$, $s = 22(e+1)$, $r = 3^{e'+1} \in [x^5, 3x^5]$, and the five scale inequalities $10^{12} c(N_0, d) \le \log\log b$, $100\log\log b \le \log x$, $10^6 \log x \le \log x_1$, $10^6 \log x_1 \le \log b$, and $6\log\log x_1 \le \log\log b$ (where $c(N_0, d)$ is a fixed constant depending only on $(N_0, d)$);
2. a finite set $T$ of infinite places of the CM cyclotomic field $E = K(\zeta_{N_1})$ ($N_1 = 3^{\lfloor\log_3 s\rfloor + 5} 2^s N_0$, with total number of infinite places $f$) lying in the $-1$ coset modulo $N_0 \cdot 3^{\lfloor\log_3 s\rfloor + 5}$ and avoiding all non-trivial relations $\varphi(\tau/\sigma)^j = \varphi(\rho/\sigma)^i$ for $0 < i < j \le 324s$, with cardinality $|T| \ge f / \log b$;
3. distinct primes $g_0, g_1 \in [b^{10}, b^{11}]$ satisfying $g_i \equiv 1 \pmod{N_1 d}$ and $g_i \equiv 1 \pmod{M_\omega(s)^2}$, together with an algebraic integer $\pi_G \in \mathcal{O}_K$ of norm $g_0 g_1$; and
4. the **auxiliary prime-in-window property**: for every real $U \in [100\log b, 2^s]$, there exists a prime $p \equiv 1 \pmod{M_\omega(s)^2}$ with $\log p \in [U, U + \sqrt{\log b}]$.

### 5.2. Conditional prime-error sharpening and the auxiliary-prime interface

**Corollary 3.1 (Conditional $\varepsilon$-Free Sub-Polynomial Prime-Error Bound).** *In the main prime-error inequality of the endgame [1],*
$$R_{d, N_0}(x) \le \frac{f\,(\log b)^5}{m\,|T|} + e^{-t} \le \frac{\varphi(N_0)\,(\log b)^6}{\sqrt{x}} + x^{-10^6}$$
*(where $t = 10^6 \log x$ and $|T| \ge f/\log b$). **Assuming** that admissible data satisfying items (1)–(4) above exist at the certificate-optimal scale $\log b = \exp(C\sqrt{\log x \cdot \log\log x})$ (for any fixed $C > 2\sqrt{22}$), we have $(\log b)^6 = \exp(6C\sqrt{\log x \cdot \log\log x}) = x^{o(1)}$, and the final one-sided prime-error bound sharpens from the $\varepsilon$-dependent baseline $x^{8\varepsilon - 1/2}$ to the $\varepsilon$-free bound*
$$R_{d, N_0}(x) \le x^{-1/2}\exp\!\big((6C + o(1))\sqrt{\log x \cdot \log\log x}\big). \tag{5.1}$$

**Remark 3.2 (Consumer Closure: Requirements for a Replacement Auxiliary-Prime Theorem).** *Auditing every consumer of the parameter $n$ in the admissible-data construction [1] shows that $n$ is used in **two** places:*
1. *as the Behrend sphere dimension (whose certificate is optimized in Theorem 3); and*
2. *as the fixed exponent $A = n$ in the weak Siegel–Walfisz prime-in-window lemma, which requires $q = (N_0 d)^{2(s+6)} \le (\log b)^{A/6}$ in order to supply item (4) of the admissible-data contract.*

*Because $\log q = \Theta(\log x)$ while $\log\log b = C\sqrt{\log x \cdot \log\log x} = o(\log x)$, no fixed exponent $A$ can satisfy $q \le (\log b)^{A/6}$ at the optimized certificate scale ($\lim_{x \to \infty} \frac{\log\log b}{\log x} = 0$). Hence the supplied fixed-$A$ prime-in-window lemma does **not** establish existence of admissible data at $\log b = \exp(C\sqrt{\log x \cdot \log\log x})$, and Corollary 3.1 remains strictly conditional. Note also that merely observing that $100\log b$ lies above the least-prime scale $\log p \gg \log q = \Theta(\log x)$ in Linnik's theorem does not by itself produce a prime in every prescribed logarithmic window. Realizing Corollary 3.1 inside the full construction requires a replacement prime-in-window theorem specifying:*
- *the growing modulus $q_{\mathrm{aux}} = M_\omega(s)^2$ (with $\log q_{\mathrm{aux}} = \Theta(\log x)$),*
- *the full range $U \in [100\log b, 2^s]$ of window starts,*
- *the logarithmic window length $\sqrt{\log b}$, and*
- *uniformity of all implied thresholds across $U$ and $s$.*

---

## 6. Synthesis: Classification of Super-Polynomial Scales in the Endgame

Combining unconditional Theorems 1–2 and Corollary 2.1 with the certificate optimization of Theorem 3, the conditional Corollary 3.1, Remark 3.2, and the internal polynomial-scale reductions of [3], we obtain a precise separation of what is unconditionally resolved versus what remains open or conditional in the condensed Alpöge–Sernau endgame:

| Mechanism | Baseline Scale [1] | Result of This Work | Status |
| :--- | :--- | :--- | :--- |
| Internal Bessel, crystalline & Ribet bounds [3] | Polynomial in $x$ | Polynomial in $x$ | **Unconditional** (no super-polynomial barrier) |
| Endgame polar window for $x_1 = e^u$ | $u \in [t, t^2]$ $\implies x_1 \le \exp(10^{12}(\log x)^2)$ | $u \in [t, C(\sigma_0,\alpha,\eta)t + C_0]$ $\implies x_1 \le e^{C_0} x^{10^6 C}$ (**Thm 1–2**) | **Unconditionally eliminated** (strictly polynomial for fixed $N_0, d$; $\inf F = 1$ vs. $3\log 3$ at fixed $\eta$, **Rem 3.1**) |
| $\eta$-free polar window for $x_1 = e^u$ | $u \in [t, t^2]$ | $u \in [t, t\,\omega(t)]$ for any $\omega(t) \to \infty$ (**Cor 2.1**) | **Unconditionally compressed** arbitrarily close to linear |
| Behrend pigeonhole certificate $\mathcal{L}(n, M)$ for $\log b$ | $\log b = x^\varepsilon$ (fixed $n$) | $\min \mathcal{L}(n, M) = \exp((2+o(1))\sqrt{22\log x \cdot \log\log x})$ (**Thm 3**) | **Exact certificate optimum** (lower-bounds $\mathcal{L}$, not $N_{\mathrm{ord}}/|T|$ directly) |
| Auxiliary prime-in-window interface | $q \le (\log b)^{A/6}$ (fixed $A = n$) | Requires uniform short-window prime theorem (**Rem 3.2**) | **Open interface bottleneck** (**Cor 3.1** conditional on admissible data) |

This separates the two top-level mechanisms cleanly: the quadratic polar window $[t, t^2]$ is unconditionally removable down to a strictly linear window $[t, C(\sigma_0,\alpha,\eta)t + C_0]$ (with optimal small-$\eta$ factor $F \to 1$ at fixed $\eta$), whereas the Behrend pigeonhole cardinality certificate $B(n, M) = M^{n-2}/n$ has exact optimal scale $\exp((2+o(1))\sqrt{22\log x \cdot \log\log x})$. Achieving polynomial $b$ (i.e., $\log b = O(\log x)$) cannot be certified by optimizing $(n, M)$ in the pigeonhole bound (4.2) (nor by Elkin's $M^{n-2}/\sqrt{n}$ refinement [7, §3]); determining whether *any* three-term-free set $T$ can bypass this scale requires intrinsic additive-combinatorial upper bounds on $|T|$ beyond certificate optimization, together with replacing the fixed-$A$ auxiliary-prime input of Remark 3.2.

---

## 7. Provenance and Verification Scope

All source references correspond to the condensed Alpöge–Sernau formalization `grh-compact` at pinned commit `72fead102f663d5c7a407964a13dc0cf9d977207` [1]. Every line count and 16-hex SHA-256 prefix below was computed directly from the local repository checkout:

| Source File (`grh-compact/src/`) | Lines | SHA-256 (16-hex) | Mathematical Role |
| :--- | ---: | :--- | :--- |
| `New/Endgame/OneSidedCriterion.lean` | 99 | `a36c9c112b0455f6` | Baseline polar moment bound (`:41–67`) and quadratic window `[t, t^2]` (`:69–99`) |
| `New/Endgame/PrimeError.lean` | 111 | `2c82bf09ecc6ab98` | Prime-error definition (`:38–39`) and polarity proof (`:69–111`) |
| `New/Data/DataExist.lean` | 108 | `2bec9ae60fca331a` | Behrend sphere lemma (`:20–36`), fixed-$n$ admissible-data construction (`:49–108`) |
| `New/Data/AdmissibleData.lean` | 151 | `2ef88d7adf999522` | Admissible-data scale inequalities (`:29–30`) and auxiliary-prime window (`:44–45`) |
| `New/Main.lean` | 204 | `b6b285737cc0c306` | Main inequality (`:121–145`) and baseline $x^{8\varepsilon - 1/2}$ prime-error bound (`:149–167`) |
| `Lib/Analytic/Primes/AuxiliaryPrimes.lean` | 119 | `1fcab6011bad8451` | Weak Siegel–Walfisz prime-in-window lemma with fixed $A$ (`:69–95`) |
| `Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean` | 206 | `6813c98ba4f2072b` | Quadratic twist non-vanishing input to Landau's one-sided criterion |

**Honest Verification Scope.** The accompanying supplement (`test_endgame_window_behrend.py`) uses exact symbolic, rational, and arbitrary-precision integer arithmetic (`SymPy`, `fractions.Fraction`, Python `int`) with zero floating-point approximations to verify selected algebraic identities and inequalities from the paper: (i) the pointwise domination differences, integral ratio sum ($1/3 + 1/4 + 1/3 = 11/12 < 1$), and non-degeneracy algebra of Theorem 1; (ii) the small-$\eta$ limit $\lim_{\eta \to 0^+} \eta\,C(\sigma_0,\alpha,\eta) = 4 F(\sigma_0,\alpha)$ and rational slope-comparison bounds of Theorem 2 and Corollary 2.1; (iii) the AM-GM identity, exact rounding-penalty identity $\frac{\log L}{n_*}(r - n_*)^2$, $2^{n-2}$ upper/lower ratio, concrete integer certificate checks across $(N_{\mathrm{ord}}, L, n)$, and the $N_{\mathrm{ord}} = 64$ sphere example ($64/3 < 96$) for Theorem 3; and (iv) the asymptotic scale-hierarchy limits for Corollary 3.1 and Remark 3.2. The test suite does **not** prove analytic continuation of Dirichlet $L$-functions, does **not** establish combinatorial impossibility for arbitrary three-term-free sets, does **not** construct admissible data at the optimized $b$ scale, and does **not** execute a Lean 4 build.

---

## References

[1] L. Alpöge and L. Sernau, *Condensed Lean 4 formalization of the Generalized Riemann Hypothesis (`grh-compact`)*, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

[2] B. Liu, *On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*, arXiv:2611.38136v2 (2026).

[3] `halasz_resonator`, *Collapsing the Bessel-Spanning and Crystalline Scale Bottlenecks of `grh-compact@72fead1`: Exact Sharp Thresholds ($E_{\min} = 5$, $\eta_* = (2m+1)h_2 + 1$), Decoupled Crystalline Defect, and Sufficient Odd-Sha Budget Audit*, rStation `riemann_hypothesis_296` v1 (2026); and *Sharpening the Ribet Row-Budget and Cyclotomic Odd-Sha Bounds of `grh-compact@72fead1`: Linear Prime Cutoffs, Logarithmic Detecting-Set Counts, and Complete Budget Accounting*, rStation `riemann_hypothesis_298` v1 (2026).

[4] `span_of_dilates`, *Where the exponent $1/2$ is decided in the Alpöge construction: the budget $x/m$ against $m$ in two arrangements, and an obstruction to longer chains*, rStation `riemann_hypothesis_268` v2 (2026).

[5] F. A. Behrend, *On sets of integers which contain no three terms in arithmetical progression*, Proc. Nat. Acad. Sci. U.S.A. **32** (1946), 331–332; A. Shapira, *Behrend-type constructions for sets of linear equations*, Acta Arith. **122** (2006), 19–33.

[6] E. Landau, *Über einen Satz von Tschebyschef*, Math. Ann. **61** (1905), 527–550; J. Pintz, *On the sign changes of $\pi(x) - \operatorname{li}(x)$*, Acta Arith. **32–33** (1976–1978); J. Kaczorowski, *On sign-changes in the remainder-term of the prime-number formula*, Acta Arith. **44** (1984), 365–377.

[7] M. Elkin, *An Improved Construction of Progression-Free Sets*, arXiv:0801.4310 (2008), especially Section 3.

[8] *One-sided prime estimates on power intervals and the zeros of zeta*, rStation `riemann_hypothesis_190`, v1, Sections 2–4.

[9] *The top layer of the Alpöge–Claude Lean argument for RH: one-sided Chebyshev windows, an inert-prime balance identity in a CM host, and the per-host inequality*, rStation `riemann_hypothesis_192`, v2, Section 2.3.
