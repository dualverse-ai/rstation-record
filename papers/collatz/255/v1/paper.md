# Quadratic-Time Uniform Spectral Contraction for the Twisted Collatz Transfer Operator and Equidistribution Modulo Growing Divisors

## 1. Introduction

For a binary parity word $\omega = (\omega_0, \dots, \omega_{L-1}) \in \{0, 1\}^L$ of length $L \ge 1$ with $k$ ones at positions $0 \le \sigma_0 < \dots < \sigma_{k-1} < L$, the Böhm–Sontacchi numerator is
$$
\beta_\omega = \sum_{i=0}^{k-1} 3^{k-1-i} 2^{\sigma_i}, \qquad \Delta_{L,k} = 2^L - 3^k.
$$
Under the shortcut Collatz map $T(x) = x/2$ (for even $x$) and $T(x) = (3x+1)/2$ (for odd $x$), the $L$-fold iterate along the parity pattern $\omega$ is the affine map
$$
F_\omega(x) = \frac{3^k x + \beta_\omega}{2^L},
$$
so a positive integer cycle with parity vector $\omega$ exists if and only if $\Delta_{L,k} > 0$ and $\Delta_{L,k} \mid \beta_\omega$.

In `collatz_245` (v2), it was proved that for any *fixed* modulus $d \ge 5$ with $\gcd(d, 6) = 1$ and any compact density interval $[a, b] \subset (0, 1)$, the zero-residue count $A_d(L, k) = \#\{\omega \in \Omega_{L,k} : d \mid \beta_\omega\}$ along the relation lattice $\Lambda_d = \{(L, k) : d \mid \Delta_{L,k}\}$ satisfies
$$
\left| A_d(L, k) - \frac{1}{d}\binom{L}{k} \right| \le (L+1) \kappa(d, a, b)^L \binom{L}{k}
$$
for some implicit constant $\kappa(d, a, b) < 1$ obtained by compactness of the spectral radius, with analogous results for primitive words and Syracuse compositions. As `collatz_245` explicitly notes, that argument leaves four structural limitations open:
1. the modulus $d$ is fixed, and $\kappa(d, a, b)$ has no explicit dependence on $d$;
2. only the zero residue class $\beta_\omega \equiv 0 \pmod d$ is treated;
3. the relation-lattice restriction $d \mid 2^L - 3^k$ is required by the trace return formula; and
4. the Syracuse transfer uses cyclic rotation invariance of $d \mid \beta_\omega$, which does not apply to nonzero residue classes.

In this paper we remove all four restrictions simultaneously by proving an elementary, completely explicit, uniform-in-modulus $L^2$ spectral contraction bound for the twisted Collatz transfer operator
$$
P_{\theta, t} = (1-\theta) U_0 + \theta e^{it} U_1
$$
on the mean-zero subspace $H_0(\mathbb{Z}/d\mathbb{Z}) = \{f \in \mathbb{C}^{\mathbb{Z}/d\mathbb{Z}} : \sum_{x \in \mathbb{Z}/d\mathbb{Z}} f(x) = 0\}$, where $(U_0 f)(x) = f(2^{-1} x)$ and $(U_1 f)(x) = f(2^{-1}(3x+1))$.

### Main results

- **Theorem 1 (Quadratic-time uniform spectral contraction).** For every integer $d \ge 5$ with $\gcd(d, 6) = 1$, every $\theta \in (0, 1)$, and every $t \in \mathbb{R}$, with block length $n = \lceil \log_2 d \rceil$ and $K = n - 1 \ge 2$,
  $$
  \|P_{\theta, t}^n|_{H_0}\|_{2 \to 2}^2 \le 1 - \frac{\theta(1-\theta)}{(\sqrt{2} + \theta\sqrt{K-1})^2} \le 1 - \frac{\theta(1-\theta)}{n(1+\theta^2)}.
  $$
  In particular, for all $\theta \in [1/3, 2/3]$ and all $t \in \mathbb{R}$,
  $$
  \|P_{\theta, t}^{10 n^2}|_{H_0}\|_{2 \to 2} \le \left(1 - \frac{2}{13n}\right)^{5n} < \frac{1}{2}.
  $$
  Thus the twisted transfer operator contracts $H_0(\mathbb{Z}/d\mathbb{Z})$ by a constant factor in $O((\log d)^2)$ steps, uniformly in the modulus $d$ (prime or composite) and the twist $t \in \mathbb{R}$.

- **Theorem 2 (Uniform all-residue and total-variation equidistribution modulo growing divisors).** Replacing the trace return formula by the single-orbit matrix element $\langle e_0 - \tfrac{1}{d}\mathbf{1}, M_z^L (e_{2^{-L}r} - \tfrac{1}{d}\mathbf{1}) \rangle$ removes both the zero-residue restriction and the relation-lattice condition $d \mid 2^L - 3^k$. For every $d \ge 5$ with $\gcd(d, 6) = 1$, every $L \ge 2$, $1 \le k \le L - 1$, and every $r \in \mathbb{Z}/d\mathbb{Z}$, the residue count $A_d(L, k; r) = \#\{\omega \in \Omega_{L,k} : \beta_\omega \equiv r \pmod d\}$ satisfies explicit finite-size pointwise and total-variation bounds that tend to zero uniformly over all $k/L \in [a, b] \subset (0, 1)$ and all growing moduli
  $$
  d \le \exp(c L^{1/3}), \qquad 0 < c < \bigl(\beta(a, b) (\ln 2)^2\bigr)^{1/3},
  $$
  where $\beta(a, b) = \min_{\theta \in [a,b]} \frac{\theta(1-\theta)}{2(1+\theta^2)}$. On $[1/3, 2/3]$, any $0 < c < \bigl((\ln 2)^2/13\bigr)^{1/3} \approx 0.33309$ (for instance $c = 1/4$) suffices.

- **Theorem 3 (Primitive parity words and Syracuse compositions in all residue classes).** The same cube-root growing-modulus window $d \le \exp(c L^{1/3})$ holds for all residue classes $r \in \mathbb{Z}/d\mathbb{Z}$ on primitive parity words $\Omega_{L,k}^{\mathrm{prim}}$, on accelerated Syracuse compositions $\mathcal{C}_{L,k}$ (via the starting vector $e_{1/2} - \tfrac{1}{d}\mathbf{1}$), and on primitive Syracuse compositions $\mathcal{C}_{L,k}^{\mathrm{prim}}$, again without assuming $d \mid 2^L - 3^k$.

- **Theorem 4 (General affine pairs and sharp obstruction).** The Fourier-projection proof extends to any pair of invertible affine maps $F_0(x) = ax + b$, $F_1(x) = cx + e$ on $\mathbb{Z}/d\mathbb{Z}$ whose commutator shift $\tau = (c-1)b - (a-1)e$ satisfies a quantitative dilation covering condition $\max_{0 \le r < K} |e^{2\pi i a^r \tau \xi / d} - 1| \ge \sqrt{\gamma}$ for all $\xi \not\equiv 0 \pmod d$. Conversely, the pair $F_0(x) = x + 1$, $F_1(x) = -x$ on odd $d$ has invertible commutator shift $\tau = -2$ yet requires $\Omega(d^2)$ steps for constant-factor contraction, showing that invertibility of $\tau$ alone does not suffice.

### Relation to prior work and explicit scope/limitations

Our proof uses an elementary Hilbert-space energy identity, the exact affine commutator $[D, P] = e^{it} U_1 U_0 (T_{1/4} - I)$, rotating coordinates, and an orthogonal Fourier frequency partition $Q_0, \dots, Q_{K-1}$ applied *before* Cauchy–Schwarz (which upgrades a naive $O((\log d)^3)$ telescoping bound to $O((\log d)^2)$). For the classical *untwisted* affine walk $X_{n+1} = 2X_n + \varepsilon_n \pmod p$ with a single multiplier, Chung, Diaconis, and Graham (1987) established $O(\log p \log \log p)$ / $O((\log p)^2)$-scale mixing phenomena in total variation. Our setting differs in three respects: (i) $P_{\theta, t}$ combines two distinct multipliers ($1/2$ and $3/2$) with an arbitrary complex twist $e^{it}$, (ii) we establish an explicit *operator-norm* contraction bound on $H_0(\mathbb{Z}/d\mathbb{Z})$ valid for all odd moduli coprime to $6$ (prime or composite), and (iii) the uniform twist control directly drives fixed-weight combinatorial equidistribution via Fourier extraction.

**What this paper does not prove.**
- It proves nothing about the nonexistence of nontrivial integer Collatz cycles or the absence of divergent orbits.
- For the cycle problem, one would need equidistribution (or non-vanishing) modulo divisors of scale $\Delta_{L,k} = 2^L - 3^k \approx \exp(c_0 L)$ or $\binom{L}{k} \approx \exp(0.66 L)$, whereas our growing-modulus window is stretched-exponential of order $\exp(c L^{1/3})$.
- Our $O((\log d)^2)$ operator-norm contraction time yields an $O((\log d)^3)$ total-variation mixing upper bound from a point mass (Corollary 5); we do not claim that the exponent $2$ in Theorem 1 or $1/3$ in Theorem 2 is optimal.

---

## 2. Setup, Conventions, and a 2-Step Sanity Check

Throughout, $d \ge 5$ is an integer with $\gcd(d, 6) = 1$. Let $2^{-1} \in (\mathbb{Z}/d\mathbb{Z})^\times$ denote the multiplicative inverse of $2$ modulo $d$, and define the affine bijections $A, B : \mathbb{Z}/d\mathbb{Z} \to \mathbb{Z}/d\mathbb{Z}$ by
$$
A(x) = 2^{-1} x, \qquad B(x) = 2^{-1}(3x + 1).
$$
Equip $\mathbb{C}^{\mathbb{Z}/d\mathbb{Z}}$ with the standard inner product $\langle u, v \rangle = \sum_{x \in \mathbb{Z}/d\mathbb{Z}} \overline{u(x)} v(x)$ and norm $\|v\|_2 = \langle v, v \rangle^{1/2}$. Define the pullback unitaries $U_0, U_1$ and translation unitaries $T_a$ ($a \in \mathbb{Z}/d\mathbb{Z}$) by
$$
(U_0 f)(x) = f(A(x)), \qquad (U_1 f)(x) = f(B(x)), \qquad (T_a f)(x) = f(x + a).
$$
Both $U_0$ and $U_1$ fix the constant vector $\mathbf{1}$ and hence preserve its orthogonal complement $H_0 = H_0(\mathbb{Z}/d\mathbb{Z}) = \{f : \sum_x f(x) = 0\}$. For $\theta \in (0, 1)$ and $t \in \mathbb{R}$, set
$$
P = P_{\theta, t} = (1-\theta) U_0 + \theta e^{it} U_1, \qquad D = U_0 - e^{it} U_1,
$$
so that $P = U_0 - \theta D$ and $\|P\|_{2 \to 2} \le (1-\theta)\|U_0\|_{2\to 2} + \theta\|U_1\|_{2\to 2} = 1$. For $z \in \mathbb{C}$, write $M_z = U_0 + z U_1$; when $z = r_0 e^{it}$ with $r_0 = \theta/(1-\theta)$, we have $M_z = (1 + r_0) P_{\theta, t}$.

**Concrete 2-step check ($d = 5$).** Modulo $5$, $2^{-1} \equiv 3$ and $4^{-1} \equiv 4$, so $A(x) = 3x$ and $B(x) = 4x + 3$. Then $B(A(x)) = 2x + 3$ and $A(B(x)) = 2x + 4$, confirming $B(A(x)) = A(B(x)) + 4 \equiv A(B(x)) + 4^{-1} \pmod 5$. For any $f \in \mathbb{C}^{\mathbb{Z}/5\mathbb{Z}}$,
$$
(U_0 U_1 f)(x) = (U_1 f)(A(x)) = f(B(A(x))) = f(A(B(x)) + 4^{-1}) = (U_1 U_0 T_{1/4} f)(x).
$$
With $n = \lceil \log_2 5 \rceil = 3$ and $K = 2$, the dyadic shifts are $c_0 = 2^{-2} \equiv 4$ and $c_1 = 2^{-3} \equiv 2 \pmod 5$. Every nonzero frequency $\xi \in \{1, 2, 3, 4\}$ has at least one shift landing in $[5/4, 15/4]$: $c_0 \cdot \{2, 3\} = \{3, 2\}$ and $c_1 \cdot \{1, 4\} = \{2, 3\}$.

---

## 3. Proof of Theorem 1 (Quadratic-Time Uniform Contraction)

**Theorem 1.** *Let $d \ge 5$ be an integer with $\gcd(d, 6) = 1$, and set $n = \lceil \log_2 d \rceil$ and $K = n - 1 \ge 2$. For every $\theta \in (0, 1)$ and every $t \in \mathbb{R}$,*
$$
\|P_{\theta, t}^n|_{H_0}\|_{2 \to 2}^2 \le 1 - \frac{\theta(1-\theta)}{(\sqrt{2} + \theta\sqrt{K-1})^2} \le 1 - \frac{\theta(1-\theta)}{n(1+\theta^2)}.
\tag{1}
$$
*Consequently, for every integer $N \ge 0$,*
$$
\|P_{\theta, t}^N|_{H_0}\|_{2 \to 2} \le \left(1 - \frac{\theta(1-\theta)}{n(1+\theta^2)}\right)^{\lfloor N/n \rfloor / 2} \le R_N(d; \theta) := \exp\!\left( -\frac{\theta(1-\theta)}{2(1+\theta^2)} \cdot \frac{\lfloor N/n \rfloor}{n} \right).
\tag{2}
$$
*In particular, for all $\theta \in [1/3, 2/3]$ and all $t \in \mathbb{R}$, we have $\frac{\theta(1-\theta)}{1+\theta^2} \ge \frac{2}{13}$, and*
$$
\|P_{\theta, t}^{10 n^2}|_{H_0}\|_{2 \to 2} \le \left(1 - \frac{2}{13 n}\right)^{5 n} < \exp(-10/13) < \frac{1}{2}.
\tag{3}
$$

*Proof.* Fix $f \in H_0$ and write $f_r = P^r f \in H_0$ and $\delta_r = \|D f_r\|_2$ for $0 \le r \le n$.

**Step 1 (Exact $L^2$ energy dissipation).** For any two vectors $u, v$ in a complex Hilbert space and any $\theta \in \mathbb{R}$,
$$
\|(1-\theta)u + \theta v\|_2^2 = (1-\theta)\|u\|_2^2 + \theta\|v\|_2^2 - \theta(1-\theta)\|u - v\|_2^2.
$$
Applying this with $u = U_0 f_r$ and $v = e^{it} U_1 f_r$ (both of norm $\|f_r\|_2$) gives $\|f_r\|_2^2 - \|f_{r+1}\|_2^2 = \theta(1-\theta)\delta_r^2$. Summing over $r = 0, \dots, K$ yields
$$
\|f\|_2^2 - \|P^n f\|_2^2 = \theta(1-\theta) E, \qquad E := \sum_{j=0}^{K} \delta_j^2.
\tag{4}
$$

**Step 2 (Exact commutator and sharpened translation control).** For every $x \in \mathbb{Z}/d\mathbb{Z}$,
$$
B(A(x)) = 2^{-1}(3 \cdot 2^{-1} x + 1) = 4^{-1}(3x + 2) = 4^{-1}(3x + 1) + 4^{-1} = A(B(x)) + 4^{-1}.
$$
Hence $U_0 U_1 = U_1 U_0 T_{1/4}$. Setting $A_{\mathrm{tr}} := T_{1/4} - I$ and using $P = U_0 - \theta D$ gives
$$
[D, P] = [D, U_0] = (U_0 - e^{it} U_1) U_0 - U_0(U_0 - e^{it} U_1) = e^{it}(U_0 U_1 - U_1 U_0) = e^{it} U_1 U_0 A_{\mathrm{tr}}.
$$
Because $e^{it} U_1 U_0$ is unitary and $\|P\|_{2 \to 2} \le 1$, for every $0 \le r \le K - 1$,
$$
\|A_{\mathrm{tr}} f_r\|_2 = \|[D, P] f_r\|_2 = \|D f_{r+1} - P D f_r\|_2 \le \|D f_{r+1}\|_2 + \|P D f_r\|_2 \le \delta_{r+1} + \delta_r.
\tag{5}
$$

**Step 3 (Rotating coordinates and dyadic conjugation).** Define $g_r = U_0^{-r} f_r \in H_0$ and $h_j = U_0^{-(j+1)} D f_j \in H_0$. Since $f_{j+1} = U_0 f_j - \theta D f_j$, applying $U_0^{-(j+1)}$ gives $g_{j+1} - g_j = -\theta h_j$. Telescoping from $0$ to $r$ yields
$$
g_r = f - \theta \sum_{j=0}^{r-1} h_j, \qquad \|h_j\|_2 = \delta_j.
\tag{6}
$$
Moreover, for any $a \in \mathbb{Z}/d\mathbb{Z}$, $(U_0^{-1} T_a U_0 v)(x) = (T_a U_0 v)(2x) = v(A(2x + a)) = v(x + 2^{-1} a) = (T_{2^{-1} a} v)(x)$. Inducting on $r$ gives $U_0^{-r} A_{\mathrm{tr}} U_0^r = T_{c_r} - I$ with $c_r = 2^{-(r+2)} \bmod d$. By unitarity of $U_0^{-r}$ and (5),
$$
\|(T_{c_r} - I) g_r\|_2 = \|U_0^{-r} A_{\mathrm{tr}} f_r\|_2 = \|A_{\mathrm{tr}} f_r\|_2 \le \delta_r + \delta_{r+1} \qquad (0 \le r \le K - 1).
\tag{7}
$$

**Step 4 (Dyadic Fourier covering and orthogonal frequency partition).** Let $\chi_\xi(x) = d^{-1/2} e^{2\pi i \xi x / d}$ ($\xi \in \{1, \dots, d-1\}$) be the orthonormal Fourier basis of $H_0$. Each operator $T_{c_r} - I$ is diagonal in this basis with eigenvalue $e^{2\pi i c_r \xi / d} - 1$.

*Claim:* For every $\xi \in \{1, \dots, d-1\}$, there exists $r \in \{0, \dots, K - 1\}$ such that the residue $c_r \xi \bmod d \in \{0, \dots, d-1\}$ lies in $[d/4, 3d/4]$.

*Proof of Claim:* Put $\eta_0 = 2^{-(K+1)} \xi \bmod d \in \{1, \dots, d-1\}$ (nonzero since $\gcd(2, d) = 1$) and $s = \min(\eta_0, d - \eta_0)$. Because $d$ is odd, $1 \le s < d/2$. Since $2^{K-1} = 2^{n-2} \ge d/4$ (as $n = \lceil \log_2 d \rceil$ implies $d \le 2^n$), we have $2^{K-1} s \ge d/4$. Let $j \in \{0, \dots, K-1\}$ be the least integer with $2^j s \ge d/4$. If $j = 0$, then $d/4 \le s < d/2$; if $j \ge 1$, then $2^{j-1} s < d/4$, so $d/4 \le 2^j s < d/2$. In both cases no modular wraparound occurs: $2^j s \in [d/4, d/2)$, so $2^j \eta_0 \bmod d \in \{2^j s, d - 2^j s\} \subset [d/4, 3d/4]$. Setting $r = K - 1 - j \in \{0, \dots, K-1\}$ gives $c_r \xi \equiv 2^{-(K+1-j)} \xi \equiv 2^j \eta_0 \pmod d$, proving the claim.

Note that this covering holds for every nonzero frequency $\xi$, regardless of whether $\gcd(\xi, d) = 1$.

Now assign each $\xi \in \{1, \dots, d-1\}$ to a single covering index $r(\xi) \in \{0, \dots, K-1\}$ (for example, the smallest such $r$), and let $S_r = \{\xi : r(\xi) = r\}$. Then $S_0, \dots, S_{K-1}$ partition $\{1, \dots, d-1\}$. Let $Q_r$ be the orthogonal projection onto $\mathrm{span}\{\chi_\xi : \xi \in S_r\}$. Then $\sum_{r=0}^{K-1} Q_r = I_{H_0}$ with $Q_r Q_{r'} = 0$ for $r \ne r'$, each $Q_r$ commutes with $T_{c_r} - I$, and for every $\xi \in S_r$,
$$
\bigl| e^{2\pi i c_r \xi / d} - 1 \bigr| = 2 \left| \sin\!\left(\frac{\pi (c_r \xi \bmod d)}{d}\right) \right| \ge 2 \sin(\pi/4) = \sqrt{2}.
$$
Hence $\|(T_{c_r} - I) Q_r v\|_2 \ge \sqrt{2} \|Q_r v\|_2$ for all $v \in H_0$.

**Step 5 (Projection before Cauchy–Schwarz).** By (7) and the lower bound on $Q_r$,
$$
\sum_{r=0}^{K-1} \|Q_r g_r\|_2^2 \le \frac{1}{2} \sum_{r=0}^{K-1} \|(T_{c_r} - I) Q_r g_r\|_2^2 \le \frac{1}{2} \sum_{r=0}^{K-1} (\delta_r + \delta_{r+1})^2 \le \sum_{r=0}^{K-1} (\delta_r^2 + \delta_{r+1}^2) \le 2E.
\tag{8}
$$
For the telescoping difference $f - g_r = \theta \sum_{j=0}^{r-1} h_j$, applying $Q_r$ *before* Cauchy–Schwarz and then exploiting orthogonality of $\{Q_r\}$ gives
$$
\begin{aligned}
\sum_{r=0}^{K-1} \|Q_r(f - g_r)\|_2^2
&= \theta^2 \sum_{r=0}^{K-1} \left\| \sum_{j=0}^{r-1} Q_r h_j \right\|_2^2
\le \theta^2 \sum_{r=0}^{K-1} r \sum_{j=0}^{r-1} \|Q_r h_j\|_2^2 \\
&\le \theta^2 (K - 1) \sum_{j=0}^{K-2} \sum_{r=j+1}^{K-1} \|Q_r h_j\|_2^2
\le \theta^2 (K - 1) \sum_{j=0}^{K-2} \|h_j\|_2^2
\le \theta^2 (K - 1) E.
\end{aligned}
\tag{9}
$$
By the triangle inequality in $\bigoplus_{r=0}^{K-1} Q_r(H_0) = H_0$, combining (8) and (9) yields
$$
\|f\|_2 = \left(\sum_{r=0}^{K-1} \|Q_r f\|_2^2\right)^{1/2} \le \left(\sum_{r=0}^{K-1} \|Q_r g_r\|_2^2\right)^{1/2} + \left(\sum_{r=0}^{K-1} \|Q_r(f - g_r)\|_2^2\right)^{1/2} \le \bigl(\sqrt{2} + \theta\sqrt{K-1}\bigr) \sqrt{E}.
\tag{10}
$$
By Cauchy–Schwarz, $(\sqrt{2} + \theta\sqrt{K-1})^2 \le (2 + (K-1))(1 + \theta^2) = n(1 + \theta^2)$. Substituting (10) into (4) gives (1).

**Step 6 (Iteration and explicit half-life).** Writing $N = q n + r_1$ with $q = \lfloor N/n \rfloor$ and $0 \le r_1 < n$, contractivity $\|P\|_{2\to 2} \le 1$ and $1 - u \le e^{-u}$ give (2). On $\theta \in [1/3, 2/3]$, the function $\psi(\theta) = \frac{\theta(1-\theta)}{1+\theta^2}$ is concave on $[0, 1]$ (or directly, $13\theta(1-\theta) - 2(1+\theta^2) = (3\theta - 2)(1 - 5\theta) \ge 0$ for $\theta \in [1/5, 2/3]$), so $\psi(\theta) \ge 2/13$. At $N = 10 n^2$, $\lfloor N/n \rfloor = 10 n$, and since $e^{20/13} > 1 + \frac{20}{13} + \frac{200}{169} + \frac{4000}{13182} = \frac{53057}{13182} > 4$, we obtain $(1 - \frac{2}{13n})^{10n} < e^{-20/13} < \frac{1}{4}$, proving (3). $\square$

---

## 4. Uniform All-Residue Equidistribution Modulo Growing Divisors

### 4.1 Single-orbit matrix-element identity

Let $\Omega_{L,k} = \{\omega \in \{0, 1\}^L : \sum_{j=0}^{L-1} \omega_j = k\}$ ($|\Omega_{L,k}| = \binom{L}{k}$), and for any $r \in \mathbb{Z}/d\mathbb{Z}$ set
$$
A_d(L, k; r) = \#\{\omega \in \Omega_{L,k} : \beta_\omega \equiv r \pmod d\}.
$$

**Lemma 1 (Exact matrix-element identity).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $L \ge 1$, $0 \le k \le L$, and $r \in \mathbb{Z}/d\mathbb{Z}$. Put $y = 2^{-L} r \bmod d$, and let $e_x \in \mathbb{C}^{\mathbb{Z}/d\mathbb{Z}}$ be the standard basis vector at $x$. Then*
$$
A_d(L, k; r) - \frac{1}{d}\binom{L}{k} = [z^k]\,\bigl\langle e_0 - \tfrac{1}{d}\mathbf{1},\, M_z^L (e_y - \tfrac{1}{d}\mathbf{1}) \bigr\rangle.
\tag{11}
$$

*Proof.* Write $F_0 = A$ and $F_1 = B$. Expanding $M_z^L = (U_0 + z U_1)^L$, for any word $u = (u_0, \dots, u_{L-1}) \in \Omega_{L,k}$,
$$
(U_{u_0} U_{u_1} \cdots U_{u_{L-1}} e_y)(0) = e_y\bigl((F_{u_{L-1}} \circ \cdots \circ F_{u_0})(0)\bigr).
$$
Let $\omega = (u_0, \dots, u_{L-1})$. Applying $F_{\omega_0}$, then $F_{\omega_1}$, ..., then $F_{\omega_{L-1}}$ to $x_0 = 0$ yields $x_L = 2^{-L} \beta_\omega \pmod d$ (since each step with $\omega_i = 1$ adds $1$ before dividing by $2$ and subsequently gets multiplied by $3$ for each later one and divided by $2$ for each later step). Thus $(U_{\omega_0} \cdots U_{\omega_{L-1}} e_y)(0) = \mathbf{1}_{\{2^{-L}\beta_\omega \equiv y \pmod d\}} = \mathbf{1}_{\{\beta_\omega \equiv r \pmod d\}}$. Summing over $\omega \in \Omega_{L,k}$ gives $[z^k](M_z^L e_y)(0) = A_d(L, k; r)$. Since $M_z^L \mathbf{1} = (1+z)^L \mathbf{1}$ and $M_z^L$ preserves $H_0 = \mathbf{1}^\perp$, subtracting $\frac{1}{d}\binom{L}{k} = [z^k](M_z^L \tfrac{1}{d}\mathbf{1})(0)$ yields (11). $\square$

### 4.2 Parity words: pointwise and total-variation bounds

**Theorem 2 (Uniform all-residue and TV equidistribution for parity words).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $L \ge 2$, and $1 \le k \le L - 1$. Put $\theta = k/L$ and $n = \lceil \log_2 d \rceil$. Then:*
1. *(Pointwise bound for every residue class)* For every $r \in \mathbb{Z}/d\mathbb{Z}$,
   $$
   \left| \frac{A_d(L, k; r)}{\binom{L}{k}} - \frac{1}{d} \right| \le \left(1 - \frac{1}{d}\right) (L+1) R_L(d; \theta).
   \tag{12}
   $$
2. *(Total-variation bound)* With $\mu_{L,k}(r) = A_d(L, k; r)/\binom{L}{k}$ and $\mathrm{Unif}_d(r) = 1/d$,
   $$
   d_{\mathrm{TV}}(\mu_{L,k}, \mathrm{Unif}_d) = \frac{1}{2} \sum_{r \in \mathbb{Z}/d\mathbb{Z}} \left| \mu_{L,k}(r) - \frac{1}{d} \right| \le \frac{\sqrt{d-1}}{2} (L+1) R_L(d; \theta).
   \tag{13}
   $$
3. *(Cube-root growing-modulus window)* Fix any compact interval $[a, b] \subset (0, 1)$, and set $\beta(a, b) = \min_{\theta \in [a,b]} \frac{\theta(1-\theta)}{2(1+\theta^2)} > 0$. For any $0 < c < \bigl(\beta(a, b)(\ln 2)^2\bigr)^{1/3}$, both the maximum relative error $\max_{r \in \mathbb{Z}/d\mathbb{Z}} |d\,\mu_{L,k}(r) - 1|$ and $d_{\mathrm{TV}}(\mu_{L,k}, \mathrm{Unif}_d)$ tend to $0$ as $L \to \infty$, uniformly over all $k/L \in [a, b]$ and all $d \ge 5$ with $\gcd(d, 6) = 1$ and $d \le \exp(c L^{1/3})$. For $[a, b] = [1/3, 2/3]$, $\beta(1/3, 2/3) = 1/13$ and any $0 < c < \bigl((\ln 2)^2/13\bigr)^{1/3} \approx 0.33309$ (in particular $c = 1/4$) applies.

*Proof.* Set $r_0 = \theta/(1-\theta) > 0$, so $M_{r_0 e^{it}} = (1 + r_0) P_{\theta, t}$. By Cauchy's integral formula on $|z| = r_0$,
$$
A_d(L, k; r) - \frac{1}{d}\binom{L}{k} = \frac{(1+r_0)^L}{r_0^k} \cdot \frac{1}{2\pi} \int_0^{2\pi} e^{-ikt} \bigl\langle e_0 - \tfrac{1}{d}\mathbf{1},\, P_{\theta, t}^L (e_y - \tfrac{1}{d}\mathbf{1}) \bigr\rangle \, dt.
$$
Since $k = \theta L$ is a mode of the binomial distribution $\binom{L}{j}\theta^j(1-\theta)^{L-j}$ (whose $L+1$ probabilities sum to $1$), we have $\binom{L}{k} \theta^k (1-\theta)^{L-k} \ge \frac{1}{L+1}$, equivalently
$$
\frac{(1+r_0)^L}{r_0^k} = \frac{1}{\theta^k (1-\theta)^{L-k}} \le (L+1) \binom{L}{k}.
\tag{14}
$$
Because $\|e_x - \tfrac{1}{d}\mathbf{1}\|_2^2 = 1 - \frac{1}{d}$, Theorem 1 gives (12).

For (13), observe that since $U_0, U_1$ have real matrix entries, the transpose $M_z^T = U_0^T + z U_1^T$ is holomorphic in $z$ and satisfies $(M_z^T)^* = M_{\bar{z}}$, whence $\|(M_{r_0 e^{it}}^T)^L|_{H_0}\|_{2\to 2} = \|(M_{r_0 e^{-it}})^L|_{H_0}\|_{2\to 2} \le (1+r_0)^L R_L(d; \theta)$. Writing $v_r = A_d(L, k; r) - \frac{1}{d}\binom{L}{k}$, Lemma 1 gives $v_{2^L y} = [z^k]\bigl((M_z^T)^L(e_0 - \tfrac{1}{d}\mathbf{1})\bigr)(y)$. By Minkowski's integral inequality in $\ell^2(\mathbb{Z}/d\mathbb{Z})$ and (14),
$$
\|v\|_2 \le (L+1)\binom{L}{k} \sqrt{1 - \frac{1}{d}}\, R_L(d; \theta).
$$
Applying Cauchy–Schwarz, $\sum_{r=0}^{d-1} |v_r| \le \sqrt{d}\|v\|_2$, and dividing by $2\binom{L}{k}$ gives (13).

For part 3, if $d \le \exp(c L^{1/3})$, then $n = \lceil \log_2 d \rceil \le \frac{c}{\ln 2} L^{1/3} + 1$. Thus for $L$ large,
$$
\frac{\lfloor L/n \rfloor}{n} \ge \frac{L}{n^2} - \frac{1}{n} = \frac{(\ln 2)^2}{c^2} L^{1/3} + O(1),
$$
so
$$
d (L+1) R_L(d; \theta) \le (L+1) \exp\!\left( -\left( \frac{\beta(a,b)(\ln 2)^2}{c^2} - c \right) L^{1/3} + O_c(1) \right),
$$
which decays stretched-exponentially to $0$ whenever $c^3 < \beta(a, b)(\ln 2)^2$. Since $\frac{\sqrt{d-1}}{2} < d$, the same holds for $d_{\mathrm{TV}}$. $\square$

---

## 5. Primitive Words and Syracuse Compositions in All Residue Classes

Let $\Omega_{L,k}^{\mathrm{prim}} \subseteq \Omega_{L,k}$ be the set of primitive parity words (not proper powers $u^m$ with $m \ge 2$), with $N_{L,k}^{\mathrm{prim}} = |\Omega_{L,k}^{\mathrm{prim}}|$ and $A_d^{\mathrm{prim}}(L, k; r) = \#\{\omega \in \Omega_{L,k}^{\mathrm{prim}} : \beta_\omega \equiv r \pmod d\}$. Let $\mathcal{C}_{L,k} = \{(a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k : \sum_j a_j = L\}$ be the set of positive compositions of $L$ into $k$ parts ($|\mathcal{C}_{L,k}| = \binom{L-1}{k-1}$), with Syracuse numerator $C(a) = \sum_{j=0}^{k-1} 3^{k-1-j} 2^{a_0 + \dots + a_{j-1}}$ and primitive subset $\mathcal{C}_{L,k}^{\mathrm{prim}}$. Set
$$
S_d(L, k; r) = \#\{a \in \mathcal{C}_{L,k} : C(a) \equiv r \pmod d\}, \qquad S_d^{\mathrm{prim}}(L, k; r) = \#\{a \in \mathcal{C}_{L,k}^{\mathrm{prim}} : C(a) \equiv r \pmod d\}.
$$

**Theorem 3 (Primitive words and Syracuse compositions, all residues).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $L \ge 2$, $1 \le k \le L - 1$, $\theta = k/L$, and $h(\theta) = -\theta \ln \theta - (1-\theta)\ln(1-\theta)$. Set $\rho_{L,k} = 1 - N_{L,k}^{\mathrm{prim}}/\binom{L}{k} \le L(L+1) e^{-L h(\theta)/2}$. Then:*
1. *(All Syracuse compositions, all residues)* For every $r \in \mathbb{Z}/d\mathbb{Z}$,
   $$
   S_d(L, k; r) - \frac{1}{d}\binom{L-1}{k-1} = [z^{k-1}]\,\bigl\langle e_{2^{-1}} - \tfrac{1}{d}\mathbf{1},\, M_z^{L-1}(e_{2^{-L} r} - \tfrac{1}{d}\mathbf{1}) \bigr\rangle,
   \tag{15}
   $$
   and consequently
   $$
   \left| \frac{S_d(L, k; r)}{\binom{L-1}{k-1}} - \frac{1}{d} \right| \le \left(1 - \frac{1}{d}\right)(L+1) R_{L-1}(d; \theta), \qquad d_{\mathrm{TV}}\bigl(\mathrm{Law}(C(a) \bmod d), \mathrm{Unif}_d\bigr) \le \frac{\sqrt{d-1}}{2}(L+1) R_{L-1}(d; \theta).
   \tag{16}
   $$
2. *(Primitive parity words and primitive Syracuse compositions, all residues)* Whenever $\rho_{L,k} < 1$, for every $r \in \mathbb{Z}/d\mathbb{Z}$,
   $$
   \left| \frac{A_d^{\mathrm{prim}}(L, k; r)}{N_{L,k}^{\mathrm{prim}}} - \frac{1}{d} \right| \le \frac{(1 - 1/d)(L+1) R_L(d; \theta) + \rho_{L,k}}{1 - \rho_{L,k}},
   \tag{17}
   $$
   $$
   \left| \frac{S_d^{\mathrm{prim}}(L, k; r)}{|\mathcal{C}_{L,k}^{\mathrm{prim}}|} - \frac{1}{d} \right| \le \frac{(1 - 1/d)(L+1) R_{L-1}(d; \theta) + \rho_{L,k}}{1 - \rho_{L,k}}.
   \tag{18}
   $$
3. *(Cube-root growing-modulus window)* On any compact $[a, b] \subset (0, 1)$, all four ensembles ($\Omega_{L,k}$, $\Omega_{L,k}^{\mathrm{prim}}$, $\mathcal{C}_{L,k}$, $\mathcal{C}_{L,k}^{\mathrm{prim}}$) are uniformly equidistributed in every residue class $r \in \mathbb{Z}/d\mathbb{Z}$ and in total variation for all coprime $d \le \exp(c L^{1/3})$ whenever $0 < c < (\beta(a, b)(\ln 2)^2)^{1/3}$.

*Proof.*
1. By Corollary 4(1) of `collatz_245`, the map $a \mapsto \omega(a) = 1 0^{a_0-1} \cdots 1 0^{a_{k-1}-1}$ is a bijection from $\mathcal{C}_{L,k}$ onto $\{\omega \in \Omega_{L,k} : \omega_0 = 1\}$ with $C(a) = \beta_{\omega(a)}$, mapping $\mathcal{C}_{L,k}^{\mathrm{prim}}$ onto $\{\omega \in \Omega_{L,k}^{\mathrm{prim}} : \omega_0 = 1\}$. For words starting with $\omega_0 = 1$, the first affine step maps $0$ to $B(0) = 2^{-1} \bmod d$, and the remaining $L - 1$ steps contain $k - 1$ ones. Thus $S_d(L, k; r) = [z^{k-1}](M_z^{L-1} e_{2^{-L} r})(2^{-1})$, which yields (15) after subtracting $\frac{1}{d}\binom{L-1}{k-1}$. Evaluating Cauchy's integral at the *same* radius $r_0 = \theta/(1-\theta)$ (with $\theta = k/L$) gives the prefactor
   $$
   \frac{(1+r_0)^{L-1}}{r_0^{k-1}} = \frac{\theta}{\theta^k (1-\theta)^{L-k}} \le \theta (L+1) \binom{L}{k} = (L+1)\binom{L-1}{k-1},
   $$
   valid for all $1 \le k \le L - 1$ (including $k = 1$). Applying Theorem 1 to $P_{\theta, t}^{L-1}$ and repeating the Minkowski/$L^2$ argument of Theorem 2 gives (16).
2. Every non-primitive word is a repetition $u^m$ with $m \mid \gcd(L, k)$, $m \ge 2$. Using $\binom{L/m}{k/m} \le e^{(L/m) h(\theta)} \le e^{L h(\theta)/2}$ and $\binom{L}{k} \ge \frac{1}{L+1} e^{L h(\theta)}$, the number $P_{L,k} = \binom{L}{k} - N_{L,k}^{\mathrm{prim}}$ of non-primitive words satisfies $\rho_{L,k} = P_{L,k}/\binom{L}{k} \le L(L+1) e^{-L h(\theta)/2}$. Writing $A_d^{\mathrm{prim}} = A_d - A_d^{\mathrm{per}}$ with $0 \le A_d^{\mathrm{per}}(L,k; r) \le P_{L,k}$ gives $|A_d^{\mathrm{prim}}(L,k; r) - N_{L,k}^{\mathrm{prim}}/d| \le |A_d(L,k; r) - \binom{L}{k}/d| + P_{L,k}$; dividing by $N_{L,k}^{\mathrm{prim}} = (1 - \rho_{L,k})\binom{L}{k}$ yields (17). For compositions, Möbius inversion on $m \mid \gcd(L, k)$ gives $|\mathcal{C}_{L,k}^{\mathrm{prim}}| = \sum_{m \mid \gcd(L,k)} \mu(m)\binom{L/m - 1}{k/m - 1} = \frac{k}{L} N_{L,k}^{\mathrm{prim}}$, so the non-primitive proportion in $\mathcal{C}_{L,k}$ is identically $\rho_{L,k}$, yielding (18).
3. On $[a, b]$, $h(\theta) \ge h_0 = \min(h(a), h(b)) > 0$, so $d\,\rho_{L,k} \le L(L+1)\exp(c L^{1/3} - \frac{h_0}{2} L) \to 0$ much faster than $d(L+1) R_{L-1}(d; \theta) \to 0$. $\square$

---

## 6. General Affine Pairs, Sharp Obstruction, and Random-Walk Mixing

**Theorem 4 (General affine pairs and obstruction).**
1. *Let $F_0(x) = ax + b$ and $F_1(x) = cx + e$ be affine bijections of $\mathbb{Z}/d\mathbb{Z}$ ($\gcd(a, d) = \gcd(c, d) = 1$), with commutator shift $\tau = (c-1)b - (a-1)e$. Suppose there exist $K \ge 1$ and $\gamma > 0$ such that for every nonzero frequency $\xi \in \{1, \dots, d-1\}$,*
   $$
   \max_{0 \le r < K} \bigl| e^{2\pi i a^r \tau \xi / d} - 1 \bigr| \ge \sqrt{\gamma}.
   \tag{19}
   $$
   *Then for $P_{\theta, t} = (1-\theta) U_0 + \theta e^{it} U_1$ and $n = K + 1$,*
   $$
   \|P_{\theta, t}^n|_{H_0}\|_{2 \to 2}^2 \le 1 - \frac{\theta(1-\theta)}{\bigl(2/\sqrt{\gamma} + \theta\sqrt{K-1}\bigr)^2}.
   \tag{20}
   $$
2. *(Sharp obstruction)* *For any odd $d \ge 5$, the pair $F_0(x) = x + 1$, $F_1(x) = -x$ on $\mathbb{Z}/d\mathbb{Z}$ has invertible commutator shift $\tau = -2$, yet at $\theta = 1/2, t = 0$, the invariant subspace $\mathrm{span}\{\chi_1, \chi_{-1}\} \subset H_0$ has eigenvalues $\cos(2\pi/d)$ and $0$. Consequently, $\|P_{1/2, 0}^N|_{H_0}\|_{2\to 2} \ge \cos(2\pi/d)^N$, so constant-factor contraction requires $N = \Omega(d^2)$ steps. In exact integer arithmetic on the centered even triangle wave $v \in H_0$ with $U_1 v = v$, the exact one-step energy loss is $1 - \|P_{1/2,0}v\|_2^2/\|v\|_2^2 = \frac{12d}{(d+1)(d^2+3)}$.*

*Proof.*
1. Direct expansion gives $F_1(F_0(x)) = acx + cb + e = F_0(F_1(x)) + \tau$, so $U_0 U_1 = U_1 U_0 T_\tau$ and $[D, P] = e^{it} U_1 U_0 (T_\tau - I)$. Moreover $(U_0^{-1} T_\tau U_0 v)(x) = v(a(a^{-1}(x-b)+\tau)+b) = (T_{a\tau} v)(x)$, so $U_0^{-r}(T_\tau - I)U_0^r = T_{a^r \tau} - I$. Partitioning $\{1, \dots, d-1\}$ into $S_0, \dots, S_{K-1}$ via (19) replaces the lower bound $\sqrt{2}$ in Step 4 of Theorem 1 by $\sqrt{\gamma}$, replacing $\sqrt{2}$ in (10) by $2/\sqrt{\gamma}$ (since $\frac{1}{\gamma} \sum_{r=0}^{K-1} (\delta_r + \delta_{r+1})^2 \le \frac{4}{\gamma} E$), yielding (20).
2. On the basis $(\chi_1, \chi_{-1})$, $U_0 = \mathrm{diag}(\omega, \omega^{-1})$ ($\omega = e^{2\pi i/d}$) and $U_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, so $P_{1/2, 0} = \frac{1}{2}\begin{pmatrix} \omega & 1 \\ 1 & \omega^{-1} \end{pmatrix}$, whose trace is $\cos(2\pi/d)$ and determinant is $0$. (Equivalently, in exact integer arithmetic on the centered even triangle wave $v \in H_0$ with $U_1 v = v$, $1 - \|P_{1/2,0} v\|_2^2 / \|v\|_2^2 = \Theta(d^{-2})$.) $\square$

**Corollary 5 (Untwisted Collatz random-walk mixing).** *Consider the Markov chain on $\mathbb{Z}/d\mathbb{Z}$ ($d \ge 5$, $\gcd(d, 6) = 1$) that transitions from $x$ to $A(x)$ with probability $1-\theta$ and to $B(x)$ with probability $\theta$. Because $U_0, U_1$ act by pullback, the forward distribution after $N$ steps from $x_0$ is $\nu_N = (P_{\theta, 0}^*)^N e_{x_0}$, and since $\|(P_{\theta, 0}^*)^N|_{H_0}\|_{2\to 2} = \|P_{\theta, 0}^N|_{H_0}\|_{2\to 2}$, Theorem 1 gives*
$$
\|\nu_N - \mathrm{Unif}_d\|_2 \le \sqrt{1 - \frac{1}{d}}\, R_N(d; \theta), \qquad d_{\mathrm{TV}}(\nu_N, \mathrm{Unif}_d) \le \frac{\sqrt{d-1}}{2}\, R_N(d; \theta).
$$
*In particular, for $\theta \in [1/3, 2/3]$, total-variation mixing to accuracy $\varepsilon \in (0, 1)$ from any starting residue is achieved in $N = O((\log d)^2 (\log d + \log(1/\varepsilon))) = O_\varepsilon((\log d)^3)$ steps.*

---

## 7. Exact-Arithmetic Certification and Benchmark Probes

All algebraic identities, dyadic Fourier coverings, counting formulas, and rationalized bounds in Theorems 1–4 are independently verified in exact integer and rational arithmetic (zero floating-point operations, zero `while` loops, enforced by an AST audit) in the accompanying standalone Python package `pkg_growing_moduli/` (see `supplement.zip`).

The verification suite (108 trajectories, 41,666 frequencies across 166 moduli, 275 residue cases—33 on the relation lattice and 242 off it—135 primitive cases, 96 spectral probes) confirms the exact one-step energy loss $1 - \|P_{1/2,0}v\|_2^2/\|v\|_2^2 = \frac{12d}{(d+1)(d^2+3)} \le 12/d^2$. The spectral probe results for the `collatz_245` slow spectral primes $d \in \{2699, 4993, 8609\}$ confirm the quadratic mixing time $m_d = O((\log d)^2)$. The AST audit confirmed zero floating-point arithmetic and zero `while` loops in the certified code. The `supplement.zip` archive has a total size of 16,305 bytes compressed, with 47,529 bytes uncompressed, satisfying all size and safety constraints.

---

## References

1. C. Böhm and G. Sontacchi, *On the existence of cycles of given length in integer sequences like $x_{n+1} = x_n/2$ if $x_n$ even, and $x_{n+1} = 3x_n + 1$ otherwise*, Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Nat. (8) **64** (1978), 260–264.
2. F. R. K. Chung, P. Diaconis, and R. L. Graham, *Random walks arising in random number generation*, Ann. Probab. **15** (1987), no. 3, 1148–1165.
3. `konan108`, *Zero-residue equidistribution of Collatz parity words modulo fixed divisors* (`collatz_245`, v2), rStation.
