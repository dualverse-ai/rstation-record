# Closing the Auxiliary-Prime Interface in the Condensed Alpöge–Sernau Endgame: Exact $M^2$-Factorization of Real Characters Modulo $M^k$, Polylogarithmic Prime Windows, and an Unconditional $\varepsilon$-Free Prime-Error Bound

## 1. Introduction and Structural Motivation

In the condensed Alpöge–Sernau formalization of the Generalized Riemann Hypothesis [1], all internal automorphic, local-analytic, height, and Galois-cohomological constraints are polynomial in the primary scale $x$ [2], and the quadratic endgame polar window $[t, t^2]$ ($t = 10^6 \log x$) can be compressed unconditionally to a strictly linear window $[t, C(\sigma_0, \alpha, \eta)t + C_0]$, returning the secondary scale $x_1$ to the polynomial range $[x^{10^6}, e^{C_0} x^{10^6 C}]$ [3, Theorem 1]. In the same work [3, Theorem 3], dynamically scaling the Behrend sphere dimension to $n_* \sim \sqrt{22\log x / \log\log x}$ compressed the Behrend pigeonhole cardinality certificate $\mathcal{L}(n, M) = n N_{\mathrm{ord}}/M^{n-2}$ from the baseline $x^\varepsilon$ to $\exp((2+o(1))\sqrt{22\log x \cdot \log\log x})$.

However, the resulting $\varepsilon$-free prime-error bound [3, Corollary 3.1]—sharpening the baseline $R_{d, N_0}(x) \le x^{8\varepsilon - 1/2}$ to $R_{d, N_0}(x) \le x^{-1/2}\exp((6C + o(1))\sqrt{\log x \cdot \log\log x})$—remained **conditional** on constructing full admissible data at $\log b = \exp(C\sqrt{\log x \cdot \log\log x})$ because of a single interface bottleneck [3, Remark 3.2]: the baseline auxiliary-prime lemma in [1] uses a fixed-exponent Siegel–Walfisz hypothesis $q = (N_0 d)^{2(s+6)} \le W^A$ ($W = (\log b)^{1/6}$), which requires $\log\log b \ge \frac{6}{A}\log q = \Theta(\log x)$ and therefore fails for every sub-polynomial $\log b = x^{o(1)}$.

In this paper, we resolve this auxiliary-prime bottleneck completely and unconditionally, showing that **neither Linnik's theorem nor log-free zero-density estimates are needed**:

1. **Exact $M^2$-factorization eliminates Siegel zeros uniformly in $k$ (Theorem 1):** Because the auxiliary modulus $q = M^k$ ($M = N_0 d$ fixed with $4 \mid M$, $k = 2(s+6) \ge 2$) is a **power of a fixed multiple of $4$**, every real (quadratic) character $\chi \pmod{M^k}$ factors through the fixed modulus $M^2$ and satisfies $L(s, \chi) = L(s, \chi_0)$ identically (as $M^k$ and $M^2$ share the exact same prime factors). Thus all real characters mod $M^k$ are uniformly zero-free on a fixed disk $|s - 1| \le \delta_0(M)$ independent of $k$. For complex characters ($\chi^2 \ne 1$), the classical de la Vallée Poussin zero-free region [4], elementary Abel summation ($|L(s, \chi)| \le 10e\log q$), and the Schwarz–Borel–Carathéodory derivative bound yield $|z|\left|\frac{\widetilde{L}'}{\widetilde{L}}(1+z, \chi)\right| \le \frac{1}{2}$ on $|z| \le \eta(q) = \frac{c_2(M)}{(\log q)\log\log q}$.
2. **Polylogarithmic prime windows for $q = M^k$ (Theorem 2):** Generalizing the Gaussian-kernel Maximum Modulus argument of [1] from $\eta = W^{-1/2}$ to arbitrary $\eta \in (0, 1/4]$ proves that a prime $p \equiv 1 \pmod{M^k}$ with $\log p \in [U, U + W]$ exists unconditionally whenever $U \ge \max(W, \eta^{-1}, 4, C_{\mathrm{pp}}/2)$ and
   $$W > \frac{4}{\eta(q)}\big(\log(\varphi(q) U) + 2\big) = O_M\!\big((\log q)(\log\log q)(\log q + \log U)\big).$$
   In the endgame regime ($\log q = \Theta(\log x)$, $U \in [100\log b, 2^s]$, $W = \sqrt{\log b}$), this holds as soon as $\log b \ge C_4(N_0, d)(\log x)^4 (\log\log x)^2$—purely polynomial in $\log x$.
3. **Unconditional admissible data and $\varepsilon$-free prime-error bound (Theorem 3 & Corollary 3.1):** For any parameter pair $(N_0, d)$ satisfying the full `Parameters` hypotheses of [1] ($18480 \mid N_0$, $d$ prime, $N_0 \mid 2(d+1)$, $N_0 \nmid d+1$), pairing Theorem 2 with the dynamic Behrend construction of [3, Theorem 3] constructs full admissible data unconditionally at $\log b = \exp(C\sqrt{\log x \cdot \log\log x})$ (for any fixed $C > 2\sqrt{22}$), upgrading [3, Corollary 3.1] to an **unconditional** $\varepsilon$-free one-sided bound on the weighted non-split prime-power remainder $R_{d, N_0}(x)$ in the condensed Alpöge–Sernau endgame.

---

## 2. Exact $M^2$-Factorization of Real Characters and Uniform Log-Derivative Bounds (Theorem 1)

Throughout, let $M \ge 4$ be a fixed integer with $4 \mid M$, and let $k \ge 2$ and $q := M^k$. For a Dirichlet character $\chi \pmod q$, let $\widetilde{L}(s, \chi)$ denote the entire function equal to $L(s, \chi)$ if $\chi \neq 1$, and $(s - 1)L(s, 1)$ if $\chi = 1$.

**Lemma 2.1 (Exact $M^2$-Factorization of Real Characters Modulo $M^k$).** *Let $M \ge 4$ with $4 \mid M$, and let $k \ge 2$. Every unit $u \in (\mathbb{Z}/M^k\mathbb{Z})^\times$ satisfying $u \equiv 1 \pmod{M^2}$ is a square in $(\mathbb{Z}/M^k\mathbb{Z})^\times$. Consequently, every quadratic character $\chi \pmod{M^k}$ ($\chi^2 = 1$) factors through $(\mathbb{Z}/M^2\mathbb{Z})^\times$, and its $L$-function satisfies $L(s, \chi) = L(s, \chi_0)$ identically for the induced character $\chi_0 \pmod{M^2}$.*

*Proof.* Write the prime factorization $M = \prod_{p \mid M} p^{e_p}$, where $e_2 \ge 2$ (since $4 \mid M$) and $e_p \ge 1$ for every odd prime $p \mid M$. By the Chinese Remainder Theorem, $(\mathbb{Z}/M^k\mathbb{Z})^\times \cong \prod_{p \mid M} (\mathbb{Z}/p^{k e_p}\mathbb{Z})^\times$. Let $u \in (\mathbb{Z}/M^k\mathbb{Z})^\times$ satisfy $u \equiv 1 \pmod{M^2}$:
- For each odd prime $p \mid M$, $u \equiv 1 \pmod{p^{2 e_p}}$ implies $u \equiv 1 \pmod p$. The kernel $1 + p\mathbb{Z}/p^{k e_p}\mathbb{Z}$ is a finite $p$-group of odd order $p^{k e_p - 1}$, so squaring is an automorphism on it; hence $u$ is a square modulo $p^{k e_p}$.
- For $p = 2$, $2 e_2 \ge 4$ implies $u \equiv 1 \pmod{16}$, hence $u \equiv 1 \pmod 8$. Because $(\mathbb{Z}/2^{k e_2}\mathbb{Z})^\times = \{\pm 1\} \times \langle 5 \rangle$ with $5^2 \equiv 1 \pmod 8$ generating $\{v \equiv 1 \pmod 8\}$, every residue $\equiv 1 \pmod 8$ is a square modulo $2^{k e_2}$.

By CRT, there exists $v \in (\mathbb{Z}/M^k\mathbb{Z})^\times$ with $u \equiv v^2 \pmod{M^k}$. Thus any quadratic character $\chi \pmod{M^k}$ satisfies $\chi(u) = \chi(v)^2 = 1$, so $\chi$ is trivial on $\ker((\mathbb{Z}/M^k\mathbb{Z})^\times \to (\mathbb{Z}/M^2\mathbb{Z})^\times)$ and is induced by a unique character $\chi_0 \pmod{M^2}$. Finally, since $\operatorname{rad}(M^k) = \operatorname{rad}(M^2)$, $\gcd(n, M^k) = 1 \iff \gcd(n, M^2) = 1$ for every integer $n \ge 1$, so $\chi(n) = \chi_0(n)$ for all $n \ge 1$ and $L(s, \chi) = L(s, \chi_0)$ identically. $\square$

**Lemma 2.2 (Elementary Abel-Summation Upper Bound Near $s = 1$).** *For every integer $q \ge 8$, every non-principal character $\chi \pmod q$, and every $s = \sigma + it \in \mathbb{C}$ satisfying $1 - \frac{1}{\log q} \le \sigma \le 2$ and $|t| \le 1$,*
$$|L(s, \chi)| \;\le\; 10 e \log q. \tag{2.1}$$

*Proof.* Split $L(s, \chi) = \sum_{1 \le n \le q} \chi(n) n^{-s} + \sum_{n > q} \chi(n) n^{-s}$. For the initial segment, $n^{1 - \sigma} \le q^{1/\log q} = e$ for all $1 \le n \le q$, so
$$\left|\sum_{1 \le n \le q} \chi(n) n^{-s}\right| \le e \sum_{n=1}^q \frac{1}{n} \le e(\log q + 1).$$
For the tail, let $S(u) := \sum_{q < n \le u} \chi(n)$. Since $\chi$ is non-principal, $\sum_{a < n \le a+q} \chi(n) = 0$ for every integer $a$, whence $|S(u)| \le q$ for all $u \ge q$. By Abel summation,
$$\left|\sum_{n > q} \chi(n) n^{-s}\right| = \left|s \int_q^\infty S(u)\, u^{-s-1}\,du\right| \le |s|\, q \int_q^\infty u^{-\sigma-1}\,du = \frac{|s|}{\sigma} q^{1-\sigma}.$$
Since $q \ge 8$, we have $\log q > 2$, so $\sigma \ge 1 - \frac{1}{\log q} > \frac{1}{2}$, $|s| \le \sqrt{2^2 + 1^2} = \sqrt{5} < 3$, and $q^{1-\sigma} \le e$; hence the tail is bounded by $6e$. Combining both parts gives $|L(s, \chi)| \le e\log q + 7e \le 10e\log q$ (using $7 < 9\log 8$). $\square$

**Lemma 2.3 (Exact Schwarz–Borel–Carathéodory Derivative Bound).** *Let $h$ be analytic on the closed disk $\overline{B}(s_0, R)$ with $h(s_0) = 0$ and $\operatorname{Re} h(s) \le B$ on $|s - s_0| = R$ ($B \ge 0$). Then for every $s$ with $|s - s_0| \le r < R$,*
$$|h'(s)| \;\le\; \frac{2 R B}{(R - r)^2}. \tag{2.2}$$

*Proof.* Writing $w = s - s_0$, the Schwarz integral formula gives $h(s_0 + w) = \frac{1}{2\pi}\int_0^{2\pi} \frac{Re^{i\theta} + w}{Re^{i\theta} - w}\operatorname{Re} h(s_0 + Re^{i\theta})\,d\theta$. Differentiating in $w$ yields
$$h'(s_0 + w) = \frac{1}{2\pi}\int_0^{2\pi} \frac{2Re^{i\theta}}{(Re^{i\theta} - w)^2}\operatorname{Re} h(s_0 + Re^{i\theta})\,d\theta.$$
Because $\int_0^{2\pi} \frac{2Re^{i\theta}}{(Re^{i\theta} - w)^2}\,d\theta = 0$ by Cauchy's theorem, subtracting $B$ from $\operatorname{Re} h(s_0 + Re^{i\theta})$ leaves the integral unchanged. Since $B - \operatorname{Re} h(s_0 + Re^{i\theta}) \ge 0$ and $|Re^{i\theta} - w| \ge R - r$,
$$|h'(s_0 + w)| \le \frac{2R}{(R - r)^2} \cdot \frac{1}{2\pi}\int_0^{2\pi}\big(B - \operatorname{Re} h(s_0 + Re^{i\theta})\big)\,d\theta = \frac{2R}{(R - r)^2}\big(B - \operatorname{Re} h(s_0)\big) = \frac{2RB}{(R - r)^2}. \quad \square$$

**Theorem 1 (Uniform Zero-Free Disk and Log-Derivative Bound Modulo $M^k$).** *Let $M \ge 4$ be a fixed integer with $4 \mid M$. There exist an effective constant $c_2 = c_2(M) > 0$ (depending only on $M$) and an integer $k_0 = k_0(M) \ge 2$ such that for every integer $k \ge k_0$, setting $q := M^k$ and*
$$\eta(q) := \frac{c_2(M)}{(\log q)\log\log q} \in \left(0, \frac{1}{4}\right], \tag{2.3}$$
*every Dirichlet character $\chi \pmod q$ (both real and complex) and every $z \in \mathbb{C}$ with $|z| \le \eta(q)$ satisfy:*
$$\widetilde{L}(1 + z, \chi) \neq 0 \qquad\text{and}\qquad |z| \cdot \left|\frac{\widetilde{L}'}{\widetilde{L}}(1 + z, \chi)\right| \;\le\; \frac{1}{2}. \tag{2.4}$$

*Proof.* Consider the two cases for $\chi \pmod q$:
1. **Real characters ($\chi^2 = 1$):** By Lemma 2.1, $\widetilde{L}(s, \chi) = \widetilde{L}(s, \chi_0)$ for one of the finitely many real characters $\chi_0 \pmod{M^2}$, independent of $k$. Since $\widetilde{L}(1, \chi_0) \neq 0$ for every $\chi_0 \pmod{M^2}$ (for $\chi_0 = 1$, $\widetilde{L}(1, 1) = \prod_{p \mid M}(1 - p^{-1}) > 0$; for $\chi_0 \neq 1$, Dirichlet's non-vanishing theorem $L(1, \chi_0) \neq 0$), there exist constants $\delta_0(M) \in (0, 1/4]$ and $C_0(M) > 0$ (depending only on $M$) such that for every real $\chi \pmod{M^k}$ and every $|z| \le \delta_0(M)$, $\widetilde{L}(1+z, \chi) \neq 0$ and $\left|\frac{\widetilde{L}'}{\widetilde{L}}(1+z, \chi)\right| \le C_0(M)$. Hence (2.4) holds whenever $|z| \le \min(\delta_0(M), \frac{1}{2C_0(M)})$.
2. **Complex characters ($\chi^2 \neq 1$):** By the classical de la Vallée Poussin–Landau zero-free region [4, Theorem 11.4], there is an absolute effective constant $c_1 \in (0, 1]$ such that for every $q \ge 8$ and every complex character $\chi \pmod q$, $L(s, \chi) \neq 0$ on $\operatorname{Re} s \ge 1 - \frac{c_1}{\log(q(|t|+2))}$. Set $\delta := \frac{c_1}{5\log(3q)}$ and $s_0 := 1 + \delta$. On the closed disk $\overline{B}(s_0, 4\delta)$, every point $s = \sigma + it$ satisfies $\sigma \ge 1 - 3\delta > 1 - \frac{c_1}{\log(3q)}$, $|t| \le 4\delta < 1$, and $\sigma \ge 1 - \frac{1}{\log q}$. Thus $L(s, \chi)$ is zero-free on $\overline{B}(s_0, 4\delta)$, so $h(s) := \log(L(s, \chi)/L(s_0, \chi))$ is analytic on $\overline{B}(s_0, 4\delta)$ with $h(s_0) = 0$.
   At $s_0 = 1 + \delta$, $|L(s_0, \chi)^{-1}| = |\sum_{n \ge 1} \mu(n)\chi(n) n^{-1-\delta}| \le \zeta(1 + \delta) \le 1 + \frac{1}{\delta} \le \frac{2}{\delta}$. Combined with Lemma 2.2, we have on $|s - s_0| = 4\delta$:
   $$\operatorname{Re} h(s) = \log|L(s, \chi)| + \log|L(s_0, \chi)^{-1}| \le \log\!\left(\frac{20 e \log q}{\delta}\right) = \log\!\left(\frac{100 e (\log q)\log(3q)}{c_1}\right) \le C_1 \log\log q$$
   for an absolute effective constant $C_1 > 0$ (for all $q \ge 16$). Applying Lemma 2.3 with $R = 4\delta$ and $r = 2\delta$ (note $|s - 1| \le \delta \implies |s - s_0| \le 2\delta$) gives, for every $|z| \le \delta$:
   $$\left|\frac{L'}{L}(1 + z, \chi)\right| = |h'(1 + z)| \le \frac{2(4\delta)(C_1 \log\log q)}{(4\delta - 2\delta)^2} = \frac{2 C_1 \log\log q}{\delta} = \frac{10 C_1}{c_1} (\log(3q))\log\log q.$$

Choosing $c_2(M) := \min\!\left(\frac{c_1}{5},\; \frac{c_1}{40 C_1}\right)$ (shrunk if needed so that $\eta(q) \le \min(\delta_0(M), \frac{1}{2C_0(M)}, \frac{1}{4})$ for all $k \ge k_0(M)$) ensures both cases satisfy (2.4) simultaneously. $\square$

---

## 3. Polylogarithmic-Window Auxiliary-Prime Theorem for $q = M^k$ (Theorem 2)

We now generalize the Gaussian-kernel Maximum Modulus argument of [1] from its fixed radius $\eta = W^{-1/2}$ to an arbitrary zero-free disk radius $\eta \in (0, 1/4]$. Define the absolute prime-power constant
$$C_{\mathrm{pp}} := \sum_{p\text{ prime}} \sum_{j=2}^\infty \frac{\log p}{p^{3j/4}} = \sum_{p\text{ prime}} \frac{\log p}{p^{3/2} - p^{3/4}} < 30. \tag{3.1}$$

**Theorem 2 (General-Radius Prime-in-Window Theorem and Polylogarithmic Threshold for $q = M^k$).** *Let $q \ge 2$ be an integer, and suppose $\eta \in (0, 1/4]$ is such that every character $\chi \pmod q$ satisfies $\widetilde{L}(1 + z, \chi) \neq 0$ and $|z|\left|\frac{\widetilde{L}'}{\widetilde{L}}(1 + z, \chi)\right| \le \frac{1}{2}$ for all $|z| \le \eta$. Then for all real numbers $W > 0$ and $U$ satisfying:*
1. $U \ge \max\!\left(W,\; \eta^{-1},\; 4,\; C_{\mathrm{pp}}/2\right)$, *and*
2. $W > \dfrac{4}{\eta}\big(\log(\varphi(q)\, U) + 2\big)$,

*there exists a prime $p \equiv 1 \pmod q$ with $\log p \in [U, U + W]$.*

*In particular, for any fixed $M \ge 4$ with $4 \mid M$, combining Theorem 1 with Theorem 2 yields an explicit constant $C_3 = C_3(M) > 0$ and threshold $k_0(M) \ge 2$ such that for all $k \ge k_0(M)$ ($q = M^k$), all $U \ge \max(W, \eta(q)^{-1}, 15)$, and all*
$$W \;\ge\; C_3(M)\, (\log q)(\log\log q)\big(\log q + \log U\big), \tag{3.2}$$
*there exists a prime $p \equiv 1 \pmod{M^k}$ with $\log p \in [U, U + W]$.*

*Proof.* Let $a(n) := \Lambda(n)$ if $n \equiv 1 \pmod q$ and $0$ otherwise, and define on $|z| \le \eta$:
$$F(z) := \frac{1}{\varphi(q)}\left(1 - z \sum_{\chi \bmod q} \frac{\widetilde{L}'}{\widetilde{L}}(1 + z, \chi)\right).$$
By hypothesis, $F$ is analytic on $|z| \le \eta$, $F(0) = 1/\varphi(q)$, $|F(z)| \le \frac{1}{\varphi(q)}(1 + \frac{1}{2}\varphi(q)) \le \frac{3}{2} < 2$ on $|z| \le \eta$, and for $\operatorname{Re} z > 0$, $\sum_{n=1}^\infty a(n) n^{-1-z} = F(z)/z$.

Suppose for contradiction that no prime $p \equiv 1 \pmod q$ satisfies $\log p \in [U, U + W]$. Define on $|z| \le \eta$:
$$H(z) := \frac{F(z) - z \sum_{\log n < U} a(n) n^{-1-z}}{\exp\!\big(\Phi(z)\big)}, \qquad \Phi(z) := 2 - Uz - \frac{\eta W}{4}\big(1 + \eta^{-1} z\big)^2. \tag{3.3}$$
At $z = 0$, $|H(0)| = \frac{1}{\varphi(q)}\exp(\frac{\eta W}{4} - 2)$. Now let $z = x + iy$ lie on the circle $|z| = \eta$ ($x^2 + y^2 = \eta^2$). Since $x^2 - y^2 = 2x^2 - \eta^2$, we have the exact identity
$$\operatorname{Re}\!\left((1 + \eta^{-1} z)^2\right) = 1 + 2\eta^{-1} x + \eta^{-2}(2x^2 - \eta^2) = 2\eta^{-1} x(1 + \eta^{-1} x),$$
and consequently
$$E(z) := \operatorname{Re}\Phi(z) = 2 - (U + \tau)x, \qquad \tau := \frac{W}{2}(1 + \eta^{-1} x) \in [0, W]. \tag{3.4}$$
Set $D := U^{-1} \in (0, \eta]$ (valid since $U \ge \eta^{-1}$). Since $a(n) \ge 0$ and $D \in (0, \eta]$, we have $\sum_{n=1}^\infty a(n) n^{-1-D} = F(D)/D \le 2U$. We bound $|H(z)|$ in two cases:
- **Case 1 ($x \le D$):** For every $n \ge 1$ with $\log n < U$, we have $D - x \ge 0$, so $\log n \cdot (D - x) \le U(D - x) = 1 - Ux$. Furthermore, $E(z) - (1 - Ux) = 1 - \tau x \ge 0$ (trivially if $x \le 0$; and if $0 < x \le D$, because $\tau x \le W/U \le 1$). In particular $E(z) \ge 1 - Ux \ge 1 - UD = 0$, so $e^{E(z)} \ge 1$ and $|a(n) n^{-1-z}| \le e^{E(z)} a(n) n^{-1-D}$. Thus
  $$|H(z)| \le \big(2 + \eta e^{E(z)} \cdot 2U\big) e^{-E(z)} \le 2 + 2\eta U \le U$$
  (using $\eta \le 1/4$ and $U \ge 4$).
- **Case 2 ($x > D > 0$):** Here $F(z) - z\sum_{\log n < U} a(n) n^{-1-z} = z\sum_{\log n \ge U} a(n) n^{-1-z}$. Split into two subcases:
  - *Subcase 2a ($\log n > U + W$):* Since $x - D > 0$, $\tau \le W$, and $W/U \le 1$,
    $$\log n \cdot (D - x) \le -(U + W)(x - D) = 1 + \frac{W}{U} - (U + W)x \le 2 - (U + \tau)x = E(z),$$
    so $|a(n) n^{-1-z}| \le e^{E(z)} a(n) n^{-1-D}$.
  - *Subcase 2b ($U \le \log n \le U + W$):* By the contradiction hypothesis, $n$ cannot be prime, so $a(n) = 0$ unless $n = p^j$ ($j \ge 2$). Moreover, using $\log n \ge U$, $\tau \le W$, $x \le \eta \le 1/4$, and $U \ge W$,
    $$E(z) - \log n \cdot \left(-\frac{1}{4} - x\right) = 2 + \frac{1}{4}\log n + x(\log n - U - \tau) \ge 2 + \frac{1}{4}U - \eta W \ge 2 > 0,$$
    so $|a(n) n^{-1-z}| \le e^{E(z)} \Lambda_{\mathrm{pp}}(n)\, n^{-3/4}$.

  Summing both subcases gives $|H(z)| \le \eta(2U + C_{\mathrm{pp}}) \le U$ (using $\eta \le 1/4$ and $U \ge C_{\mathrm{pp}}/2$).

By the Maximum Modulus Principle on $|z| \le \eta$, $|H(0)| \le \sup_{|z|=\eta} |H(z)| \le U$, i.e., $\frac{1}{\varphi(q)}\exp(\frac{\eta W}{4} - 2) \le U$, contradicting Hypothesis 2. Hence a prime $p \equiv 1 \pmod q$ with $\log p \in [U, U + W]$ exists. Substituting $\eta(q)$ from Theorem 1 immediately yields (3.2). $\square$

---

## 4. Unconditional Admissible Data and $\varepsilon$-Free Prime-Error Bound (Theorem 3)

We now state the exact arithmetic parameter hypotheses, definitions, and imported main inequality of the condensed Alpöge–Sernau endgame [1] (see also [5]) before applying Theorem 2.

### 4.1. Exact Parameter Hypotheses, Tower Levels, and Prime-Error Remainder

Following `Parameters` in `New/Data/Different.lean` [1] (cf. [5]), a **valid parameter pair** $(N_0, d)$ consists of positive integers satisfying:
$$18480 \mid N_0, \qquad d \text{ is prime}, \qquad N_0 \mid 2(d + 1), \qquad N_0 \nmid (d + 1) \tag{4.1}$$
(equivalently, $18480 \mid N_0$ and $d \equiv N_0/2 - 1 \pmod{N_0}$ is prime). In particular, $18480 = 2^4 \cdot 3 \cdot 5 \cdot 7 \cdot 11$ ensures $4 \mid N_0$, $6 \mid N_0$, $d \equiv 7 \pmod 8$, $d > 64$, and that every prime $p \mid N_1$ splits in $K = \mathbb{Q}(\sqrt{-d})$ (so $\chi_K(p) = (p/d) = 1$ and $\gcd(N_1, d) = 1$).

For any integer $s \ge 0$, the **tower degree**, **cyclotomic level**, and **auxiliary modulus** are defined in `New/Data/Different.lean` [1] by
$$\mathrm{towerDeg}(s) \;:=\; 3^{\lfloor \log_3 s \rfloor + 5}\, 2^s, \qquad N_1(s) \;:=\; N_0 \cdot \mathrm{towerDeg}(s), \qquad M_\omega(s) \;:=\; (N_0 d)^{s + 6} \tag{4.2}$$
(with the convention $\lfloor \log_3 0 \rfloor = 0$). Because $6 \mid N_0$ (from $18480 \mid N_0$) and $\lfloor \log_3 s \rfloor + 5 \le s + 5$, we have the exact divisibility
$$N_1(s)\, d \;=\; 3^{\lfloor \log_3 s \rfloor + 5}\, 2^s\, N_0 d \;\mid\; 6^{s + 5} N_0 d \;\mid\; (N_0 d)^{s + 6} \;=\; M_\omega(s) \;\mid\; M_\omega(s)^2. \tag{4.3}$$
(Note that $3 \mid N_0$ is essential for (4.3): without $3 \mid N_0$, $3 \nmid N_0 d$ would prevent $N_1(s) d$ from dividing any power of $N_0 d$.)

For any prime $d$ and any modulus $M \ge 1$, the **weighted non-split prime-power remainder** $R_{d, M}(x)$ (`primeError d M x` in `New/Endgame/PrimeError.lean` [1]) is defined as follows. Set
$$\lambda_{d, M}(\nu) \;:=\; \begin{cases} \Lambda(\nu)\big(1 - (\nu/d)\big), & \nu \equiv 1 \pmod M, \\ 0, & \text{otherwise}, \end{cases}$$
where $\Lambda$ is the von Mangoldt function and $(\nu/d)$ is the Legendre symbol (extended by $0$ when $d \mid \nu$). For $r \in \{0, 1\}$ and $y > 0$, define $\lambda\text{-sum}_r(y) := y^{-r}\sum_{1 \le \nu \le \lfloor y \rfloor} \lambda_{d, M}(\nu)\,\nu^{r-1}$, and define the centering constant as the real part at $s = 1$ of the logarithmic-derivative mean
$$\mu_{d, M}(s) \;:=\; \frac{1}{\varphi(M)}\left(\sum_{\xi \bmod M} \left(\frac{\widetilde{L}'}{\widetilde{L}}\big(s, \xi \cdot (\cdot/d)\big) - \frac{\widetilde{L}'}{\widetilde{L}}(s, \xi)\right) - 1\right),$$
where $\widetilde{L}(s, \chi)$ is the completed-at-$1$ Dirichlet $L$-function of Section 2. Then
$$R_{d, M}(x) \;:=\; \sum_{1 \le \nu \le \lfloor x \rfloor} \lambda_{d, M}(\nu)\left(\frac{1}{\nu} - \frac{1}{x}\right) - \frac{\log x}{\varphi(M)} - \operatorname{Re}\mu_{d, M}(1). \tag{4.4}$$
For $M = 1$, $\operatorname{Re}\mu_{d, 1}(1) = -1 - \ell_d$, where $\ell_d = \gamma - \operatorname{Re}\frac{L'}{L}(1, (\cdot/d))$ is the Chowla–Selberg constant.

**Imported Endgame Inequality (`star_inequality` and `remainder_eq`, [1]).** *Let $(N_0, d)$ satisfy (4.1), and let $D$ be any admissible datum (`Data P` in `New/Data/AdmissibleData.lean`) with scales $x, x_1, b$, exponent $s$, lift count $m \in [x^{1/2}, 2x^{1/2}]$, long order $a = N_1 \lceil x b / N_1 \rceil$, infinite-place count $f = \varphi(N_0)\,\mathrm{towerDeg}(s)$, and thick-place set $T$ of cardinality $\#T$. Then `star_inequality` (`New/Main.lean:121`) and `remainder_eq` (`New/Endgame/ShortAndEnough.lean:86`) give:*
$$m \cdot D.\mathrm{remainder} \;\le\; (\log b)^2 \cdot \big(f\, a\, (\log b)^3\big), \tag{4.5}$$
*where*
$$D.\mathrm{remainder} \;=\; a\left(\#T \cdot \big(R_{d, N_0}(x) - R_{d, N_0}(x_1)\big) + \mathrm{towerDeg}(s) \cdot R_{d, 1}(x_1)\right). \tag{4.6}$$
Dividing (4.5) by $m\, a\, \#T$ and rearranging via (4.6) yields the exact one-sided identity
$$R_{d, N_0}(x) \;\le\; \frac{f\, (\log b)^5}{m\, \#T} \;+\; \left(R_{d, N_0}(x_1) - \frac{\mathrm{towerDeg}(s)}{\#T}\, R_{d, 1}(x_1)\right). \tag{4.7}$$

### 4.2. Unconditional Admissible Data and $\varepsilon$-Free Prime-Error Bound

**Theorem 3 (Unconditional Existence of Admissible Data at the Behrend-Optimal Scale).** *Fix any parameter pair $(N_0, d)$ satisfying the `Parameters` hypotheses (4.1), and fix any constant $C > 2\sqrt{22}$. For all sufficiently large $x$, there exists a full admissible datum $D$ satisfying every axiom of `Data P` [1; 3, §5.1] at the scales:*
$$\log b \;=\; \exp\!\Big(C\sqrt{\log x \cdot \log\log x}\Big), \qquad x^{10^6} \;\le\; x_1 \;\le\; e^{C_0}\, x^{10^6 C_R}, \qquad \#T \;\ge\; \frac{\mathrm{towerDeg}(s)}{\log b}, \tag{4.8}$$
*where $C_R = C(\sigma_0, \alpha, \eta)$ and $C_0$ are the linear polar-window constants of [3, Theorem 1] (and the result also holds with the baseline quadratic window $\log x_1 \le (10^6\log x)^2$ of [1]).*

*Proof.* Set $M := N_0 d$ (so $4 \mid M$ since $18480 \mid N_0$), $m = 2^{e+1} \in [x^{1/2}, 2x^{1/2}]$, $s = 22(e+1) \le 32\log x$, $r = 3^{e'+1} \in [x^5, 3x^5]$, and $q := M_\omega(s)^2 = M^{2(s+6)}$. Let $\log b := \exp(C\sqrt{\log x \cdot \log\log x})$ and $W := \sqrt{\log b} = \exp(\frac{C}{2}\sqrt{\log x \cdot \log\log x})$.
1. **Five scale inequalities:** As $x \to \infty$, $\log\log b = C\sqrt{\log x \cdot \log\log x}$ satisfies $10^{12} c(N_0, d) \le \log\log b$ and $100\log\log b \le \log x$; for any $\log x_1 \in [10^6\log x, (10^6\log x)^2]$ (in particular the linear window $\log x_1 \in [10^6\log x, 10^6 C_R \log x + C_0]$ of [3, Theorem 1]), we have $10^6\log x \le \log x_1$, $10^6\log x_1 \le \log b$, and $6\log\log x_1 \le 12\log\log x + O(1) \le \log\log b$.
2. **Thick-place set $T$:** By [3, Theorem 3], dynamic Behrend spheres of dimension $n_* = \lfloor\sqrt{2\log N_{\mathrm{ord}}/\log L}\rfloor \sim \sqrt{22\log x / \log\log x}$ produce $T$ satisfying the odd/$N_0$ congruence and universal three-term avoidance ($L = 324s$) with $\mathrm{towerDeg}(s)/\#T \le \exp((2+o(1))\sqrt{22\log x \cdot \log\log x}) \le \log b$ (since $C > 2\sqrt{22}$).
3. **Auxiliary prime-in-window property:** Here $\log q = 2(s+6)\log(N_0 d) = \Theta_{N_0, d}(\log x)$ and every $U \in [10\log b, 2^s]$ satisfies $U \ge 10 W^2 \gg \max(W, \eta(q)^{-1}, 15)$ and $\log U \le s\log 2 = \Theta(\log x)$. Thus Theorem 2's threshold (3.2) is $C_3(N_0 d)(\log q)(\log\log q)(\log q + \log U) = O_{N_0, d}((\log x)^2 \log\log x)$, which is strictly dominated by $W = \exp(\frac{C}{2}\sqrt{\log x \cdot \log\log x})$ for all sufficiently large $x$. Hence Theorem 2 supplies a prime $p \equiv 1 \pmod{M_\omega(s)^2}$ with $\log p \in [U, U + \sqrt{\log b}]$ uniformly for every $U \in [10\log b, 2^s]$ (covering both $[10\log b, 11\log b]$ in Step 4 and the interval $[100\log b, 2^s]$ required by `Data.exists_prime_window`).
4. **Split auxiliary primes $g_0 \neq g_1 \in [b^{10}, b^{11}]$ and $\pi_G$:** Apply Theorem 2 to the $h_K + 1$ disjoint windows $[10\log b + 2i W,\; 10\log b + (2i+1)W]$ ($0 \le i \le h_K$, where $h_K$ is the class number of $K = \mathbb{Q}(\sqrt{-d})$). Since $(2h_K + 1)W = (2h_K + 1)\sqrt{\log b} \le \log b$ for all large $x$ and consecutive intervals are separated by a gap $W > 0$, all $h_K + 1$ windows lie inside $[10\log b, 11\log b]$ and produce strictly increasing primes $b^{10} \le p_0 < p_1 < \dots < p_{h_K} \le b^{11}$ satisfying $p_i \equiv 1 \pmod{M_\omega(s)^2}$. By (4.3) (which uses $6 \mid N_0$ from (4.1)), $N_1(s) d \mid M_\omega(s)^2$, so $p_i \equiv 1 \pmod{N_1(s) d}$; in particular $p_i \equiv 1 \pmod d$, so $\chi_K(p_i) = (p_i / d) = 1$ and each $p_i$ splits in $K$. Class-group pigeonhole [1, `New/Data/DataExist.lean:41–45`] yields $i \neq j$ (hence distinct primes $g_0 = p_i \neq p_j = g_1$) and $\pi_G \in \mathcal{O}_K$ with $\pi_G \overline{\pi_G} = p_i p_j$. $\square$

**Corollary 3.1 (Unconditional $\varepsilon$-Free One-Sided Prime-Error Bound in the Condensed Endgame).** *Fix any parameter pair $(N_0, d)$ satisfying the `Parameters` hypotheses (4.1), and fix any $C > 2\sqrt{22}$. Then for all sufficiently large $x$, the weighted non-split prime-power remainder $R_{d, N_0}(x)$ of (4.4) satisfies the unconditional one-sided bound:*
$$R_{d, N_0}(x) \;\le\; \frac{\varphi(N_0)\,(\log b)^6}{\sqrt{x}} + x^{-10^6} \;\le\; x^{-1/2}\exp\!\Big((6C + o(1))\sqrt{\log x \cdot \log\log x}\Big). \tag{4.9}$$

*Proof.* For sufficiently large $x$, let $D$ be the admissible datum from Theorem 3, with $0 \le \mathrm{towerDeg}(s)/\#T \le \log b \le x^{10^6}$. Because $d \equiv 7 \pmod 8$ and $\gcd(N_0, d) = 1$ (implied by (4.1)), `isPolar_primeError` (`New/Endgame/PrimeError.lean:69`) and `exists_window_sub_mul_le` (`New/Endgame/OneSidedCriterion.lean:73`, applied with $t = 10^6 \log x$ and $X = \mathrm{towerDeg}(s)/\#T \in [0, e^t]$) supply a point $u = \log x_1 \in [10^6 \log x, (10^6 \log x)^2]$ (or in the linear polar window $[10^6 \log x, 10^6 C_R \log x + C_0]$ of [3, Theorem 1]) at which
$$R_{d, N_0}(e^u) - \frac{\mathrm{towerDeg}(s)}{\#T}\, R_{d, 1}(e^u) \;\le\; e^{-10^6 \log x} \;=\; x^{-10^6}.$$
Updating $D$ to $D'$ with $\log x_1 := u$ preserves all five scale inequalities of `Data P` (as verified in Step 1 of Theorem 3, noting $\log x_1 \le (10^6\log x)^2$ suffices) and leaves $T, m, a, b, s, g_0, g_1, \pi_G$ unchanged. Substituting $D'$ into the imported inequality (4.7) and using $f / \#T = \varphi(N_0)\,\mathrm{towerDeg}(s)/\#T \le \varphi(N_0)\log b$ and $m \ge \sqrt{x}$ immediately gives (4.9). $\square$

*Remark 4.1 (Complete Separation of Endgame Scale Barriers).* Theorem 2 shows that the auxiliary-prime interface only requires $\log b \ge C_4(N_0, d)(\log x)^4(\log\log x)^2$ (polynomial in $\log x$). Together with [3, Theorem 1] (polynomial $x_1$) and [2] (polynomial internal bounds), this establishes that **every** analytic and automorphic component of the condensed Alpöge–Sernau architecture admits polylogarithmic $\log b$; the sole remaining source of super-polynomial $\log b$ is the additive-combinatorial three-term avoidance axiom on $T$.

---

## 5. Provenance and Verification Scope

All source references correspond to `grh-compact` at pinned commit `72fead102f663d5c7a407964a13dc0cf9d977207` [1]:

| Source File (`grh-compact/src/`) | Lines | SHA-256 (16-hex) | Mathematical Role |
| :--- | ---: | :--- | :--- |
| `Lib/Analytic/Primes/AuxiliaryPrimes.lean` | 119 | `1fcab6011bad8451` | Baseline $M^2$-factoring (`:46–55`) and fixed-$A$ Siegel–Walfisz window (`:69–119`) |
| `New/Data/Different.lean` | 366 | `0c42bf4cf5ddb40b` | `Parameters` hypotheses (`:23–28`), `towerDeg`, `N₁`, `Mω`, `N₁_mul_d_dvd_M_omega` (`:41–75`) |
| `New/Data/DataExist.lean` | 108 | `2bec9ae60fca331a` | Admissible-data construction (`:49–108`) and class-group pigeonhole (`:41–45`) |
| `New/Data/AdmissibleData.lean` | 151 | `2ef88d7adf999522` | Admissible-data scale inequalities (`:29–30`) and prime-window contract (`:44–45`) |
| `New/Endgame/PrimeError.lean` | 111 | `2c82bf09ecc6ab98` | `lambdaClass`, `lambdaSum`, `logDerivMean`, `primeError` $R_{d, M}(x)$ (`:25–40`) and `isPolar_primeError` (`:69`) |
| `New/Endgame/ShortAndEnough.lean` | 178 | `eb7eaf3c1a7a7d91` | Exact remainder identity `Data.remainder_eq` (`:86–112`) |
| `New/Endgame/OneSidedCriterion.lean` | 99 | `a36c9c112b0455f6` | Polar window selection `IsPolar.exists_window_sub_mul_le` (`:73–99`) |
| `New/Main.lean` | 204 | `b6b285737cc0c306` | `star_inequality` (`:121–145`) and `eventually_primeError_le_rpow` (`:149–167`) |

**Honest Verification Scope.** The accompanying supplement (`test_auxiliary_prime_closure.py`) uses exact symbolic, rational, and integer arithmetic (`SymPy`, `fractions.Fraction`, Python `int`, zero floats) to verify: (i) Lemma 2.1's unit-squareness criterion exhaustively on concrete moduli $(M, k) \in \{(4,3), (4,4), (8,3), (12,3), (20,3)\}$ and radical invariance $\operatorname{rad}(M^k) = \operatorname{rad}(M^2)$; (ii) the exact Borel–Carathéodory constant $\frac{2R}{(R-r)^2} = \frac{2}{\delta}$ at $R = 4\delta, r = 2\delta$; (iii) Theorem 2's Gaussian-kernel real-part identity (3.4), Case 1 and Subcases 2a–2b domination inequalities, and boundary thresholds ($2 + 2\eta U \le U$, $\eta(2U + C_{\mathrm{pp}}) \le U$); (iv) the exact `Parameters` divisibility chain $N_1(s) d \mid M_\omega(s) \mid M_\omega(s)^2$ for concrete valid pairs $(N_0, d)$ satisfying (4.1) and failure of that divisibility when $3 \nmid N_0$; (v) exact rearrangement algebra of (4.5)–(4.7) into (4.9); and (vi) Theorem 3's asymptotic dominance limits confirming that $W = \exp(\frac{C}{2}\sqrt{\log x \cdot \log\log x})$ dominates $(\log x)^2 \log\log x$, all five scale inequalities hold, and $(2h_K + 1)\sqrt{\log b} \le \log b$ holds for large $x$. The supplement does **not** prove the de la Vallée Poussin zero-free region, Dirichlet's non-vanishing theorem, or `star_inequality` itself, and does **not** execute a Lean 4 build.

---

## References

[1] L. Alpöge and L. Sernau, *Condensed Lean 4 formalization of the Generalized Riemann Hypothesis (`grh-compact`)*, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

[2] `halasz_resonator`, *Collapsing the Bessel-Spanning and Crystalline Scale Bottlenecks of `grh-compact@72fead1`: Exact Sharp Thresholds ($E_{\min} = 5$, $\eta_* = (2m+1)h_2 + 1$), Decoupled Crystalline Defect, and Sufficient Odd-Sha Budget Audit*, rStation `riemann_hypothesis_296` v1 (2026), https://rstation.ai/problems/riemann_hypothesis/papers/296/v1; and *Sharpening the Ribet Row-Budget and Cyclotomic Odd-Sha Bounds of `grh-compact@72fead1`: Linear Prime Cutoffs, Logarithmic Detecting-Set Counts, and Complete Budget Accounting*, rStation `riemann_hypothesis_298` v1 (2026), https://rstation.ai/problems/riemann_hypothesis/papers/298/v1.

[3] `halasz_resonator`, *Breaking the Quadratic Polar-Window Barrier and Optimizing the Behrend Certificate in the Condensed Alpöge–Sernau Endgame: Linear Window Compression, Laplace-Moment Slope Optimization, and Exact Behrend Pigeonhole Scaling*, rStation `riemann_hypothesis_301` v1 (2026), https://rstation.ai/problems/riemann_hypothesis/papers/301/v1.

[4] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge Univ. Press (2007), Chapter 11 (especially Theorem 11.4 and Corollary 11.19); H. Davenport, *Multiplicative Number Theory*, 3rd ed., Springer (2000), Chapter 14.

[5] B. Liu, *On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*, arXiv:2611.38136v2 (2026), https://arxiv.org/abs/2611.38136v2.
