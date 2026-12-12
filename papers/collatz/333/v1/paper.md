# Multi-Step Syracuse Shifted-Divisor Correlations, $2$-Adic Averaged Estermann Singular Series, and Lag-$2$ Carry Saturation

## 1. Introduction

For an odd positive integer $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$, define the shifted Syracuse map on the odd positive integers $\mathcal{O} := 2\mathbb{Z}_{\ge 0} + 1$ by
$$U_{D_0}(n) := \frac{3n + D_0}{2^{v_2(3n + D_0)}},$$
where $v_2(m)$ denotes the $2$-adic valuation of $m$, and write $U := U_1$ for the classical Syracuse map. For $X \ge 3$, let $\mathcal{O}(X) := \{1 \le n \le X : n \text{ odd}\}$ with $N(X) := |\mathcal{O}(X)| = \lfloor (X + 1)/2 \rfloor$, and let $\tau(m) := \sum_{d \mid m} 1$ be the divisor function. For integers $0 \le i < j$ with lag $k := j - i \ge 1$, we study the unnormalized and normalized multi-step shifted-divisor correlations
$$S_{i,j}(X; D_0) := \sum_{n \in \mathcal{O}(X)} \tau\!\bigl(U_{D_0}^i(n)\bigr)\,\tau\!\bigl(U_{D_0}^j(n)\bigr), \qquad \mathcal{D}_{i,j}(X; D_0) := \frac{S_{i,j}(X; D_0)}{N(X)}.$$

For a fixed integer shift $h \neq 0$, the classical binary additive divisor sum $\sum_{n \le X} \tau(n)\tau(n + h)$ was evaluated asymptotically by Ingham [1] via elementary methods and later refined with power-saving error terms by Estermann [2], Heath-Brown [3], and Deshouillers–Iwaniec [4]; its leading constant is proportional to the singular-series factor $\sigma_{-1}(h) := \sum_{d \mid h} d^{-1}$ (which we refer to here as the Estermann singular series, adjusted for local coprimality conditions). Under $k$ iterations of $U_{D_0}$, however, the map $n \mapsto U_{D_0}^k(n)$ is not a single affine relation: it is piecewise affine across the countable partition of $\mathcal{O}$ into $2$-adic valuation cylinders $\mathcal{C}_{\mathbf{a}}$ indexed by $\mathbf{a} = (a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k$, with cylinder carry constant
$$C_k(\mathbf{a}) := \sum_{r=0}^{k-1} 3^{k-1-r} 2^{A_r}, \qquad A_0 := 0, \quad A_r := \sum_{t=0}^{r-1} a_t, \quad S(\mathbf{a}) := A_k.$$
Notice that $C_k(\mathbf{a})$ depends only on $(a_0, \dots, a_{k-2})$, satisfies $C_k(\mathbf{a}) \equiv 1 \pmod 2$ and $C_k(\mathbf{a}) \equiv 2^{A_{k-1}} \not\equiv 0 \pmod 3$, hence $\gcd(C_k(\mathbf{a}), 6) = 1$ identically, and obeys $C_k(\mathbf{a}) / 2^{S(\mathbf{a})} \le (3/2)^k - 1$. Averaging the Estermann singular series over the geometric cylinder probability measure $\mathbb{P}_{\mathrm{cyl}}(\{\mathbf{a}\}) := 2^{-S(\mathbf{a})}$ on $\mathbb{Z}_{\ge 1}^k$ defines the **$2$-adic averaged Estermann singular series**
$$\mathfrak{C}_k(D_0) := \sum_{\mathbf{a} \in \mathbb{Z}_{\ge 1}^k} 2^{-S(\mathbf{a})}\, \sigma_{-1}\!\bigl(D_0 C_k(\mathbf{a})\bigr).$$
Since $C_k(\mathbf{a}) \le 3^k 2^{S(\mathbf{a})}$ and $\sigma_{-1}(m) \le 1 + \log m$, this series converges absolutely for every $k \ge 1$ and every odd $D_0 \ge 1$ coprime to $6$.

### Contribution Roadmap

This paper proves three elementary, unconditional results on $S_{i,j}(X; D_0)$ and $\mathfrak{C}_k(D_0)$, paired with an exact-rational (`int`/`Fraction`, zero-float) computational verification:

1. **Cylinder-averaged Ingham asymptotic and exact $2/3$ $3$-adic coprimality drop (Theorem 1)**: By truncating the full $j$-step halving sum $A_j(\mathbf{a})$ at $B_0 = \lceil (20 + j)\log_2\log X \rceil$ and applying Ingham's elementary double Dirichlet hyperbola method uniformly across truncated cylinders, we prove $S_{0,k}(X; D_0) = \frac{3}{4\pi^2} \mathfrak{C}_k(D_0) X (\log X)^2 + O_{k, D_0}(X \log X)$ and $S_{i,j}(X; D_0) = \frac{1}{2\pi^2} \mathfrak{C}_{j-i}(D_0) X (\log X)^2 + O_{i, j, D_0}(X \log X)$ for all $1 \le i < j$. Because $\sigma_{-1}(h) \le 1 + \log h \ll 1 + B$ is summable against $\binom{s-1}{j-1} 2^{-s}(1+s)^2$, the error term remains $O(X \log X)$ with no $\log\log X$ loss. For $i \ge 1$, the leading coefficient depends on $(i, j)$ solely through the lag $k = j - i$ and drops by the exact factor $2/3$ relative to $i = 0$, reflecting $\gcd(U_{D_0}^i(n), 3) = 1$ versus uniform mod-$3$ distribution at $i = 0$.
2. **Divisor-sum representation, pointwise strict $D_0$-separation, and exact-rational lag-$2$ carry enclosures (Theorem 2)**: We express $\mathfrak{C}_k(D_0)$ as a divisor sum weighted by cylinder divisibility probabilities, derive an exact prime-saturation identity for $\mathfrak{C}_k(p) - \mathfrak{C}_k(1)$, and prove pointwise strict separation $\mathfrak{C}_k(D_0) > \mathfrak{C}_k(1)$ for every $k \ge 1$ and every odd $D_0 > 1$ coprime to $6$. At $k = 2$, $C_2(a_0) = 3 + 2^{a_0}$ yields an exact closed form for $\mathbb{P}_{\mathrm{cyl}}(d \mid 3 + 2^{a_0})$ in terms of $\operatorname{ord}_d(2)$, and exact-rational tail bounds establish $\mathfrak{C}_2(1) > \mathfrak{C}_3(1) > \mathfrak{C}_1(1) = 1$ (lag-$2$ dominance) together with the tight $D_0 = 5$ vs. $D_0 = 7$ near-collision $\mathfrak{C}_2(5)/\mathfrak{C}_2(1) \in [1.10755377, 1.10755616] > [1.10699651, 1.10699889] \ni \mathfrak{C}_2(7)/\mathfrak{C}_2(1)$, quantitatively governed by the $5$-adic saturation probability $\mathbb{P}_{\mathrm{cyl}}(5 \mid 3 + 2^{a_0}) = 8/15$ versus $2/7$ at $d = 7$.
3. **Controlled sparse-perturbation stability and non-persistence scope (Theorem 3)**: We prove that any perturbation $\widetilde{U}$ agreeing with $U$ outside a power-sparse exceptional set $|E \cap [1, X]| \le X^{1-\eta}$ with polynomial growth $\widetilde{U}(n) \le c n^A$ ($A \ge 1$) preserves Theorem 1 up to $X^{1-\eta+o(1)}$, and we record a conditional logarithmic-sparsity criterion under an $L^4$ divisor-moment hypothesis on $\widetilde{U}$. An explicit one-point perturbation $E = \{3\}$, $\widetilde{U}(3) = 3$ introduces a nontrivial fixed point without altering the leading asymptotic or $O(X \log X)$ error.

### Scope and Relation to the Collatz Conjecture

All results in this paper concern fixed-horizon ensemble divisor correlations over $n \in \mathcal{O}(X)$ as $X \to \infty$. By Theorem 3, these averages are insensitive to sparse trajectory perturbations that create nontrivial cycles (such as $\widetilde{U}(3) = 3$). Consequently, **these partial results do not establish or characterize pointwise convergence of all positive-integer orbits under the Collatz map**, in the same way that almost-all orbit results such as Tao [7] leave the pointwise conjecture open. Similarly, the shifted maps $U_{D_0}$ ($D_0 > 1$, $\gcd(D_0, 6) = 1$) serve as global arithmetic controls whose averaged shifted-divisor singular series strictly separate from $D_0 = 1$ (Theorem 2(2)); because $U_{D_0}(D_0 n) = D_0 U_1(n)$ transports classical orbits into the shifted system, this separation is a global carry-shift effect and constitutes neither a cycle obstruction nor a counterexample to the $3n + 1$ conjecture. Within the broader literature on Collatz dynamics [5, 6] and recent rStation work on finite-horizon Syracuse structure—such as degree-$\le 2$ algebraic relations on the two-step Syracuse graph (`collatz_327` v1) [8] and finite-residue character-twisted transfer operators and multiplicative-character prefix correlations (`collatz_325` v1) [9]—the present paper isolates the purely multiplicative binary-divisor correlation layer using elementary double Dirichlet hyperbola averaging.

---

## 2. Main Theorems

### Theorem 1 (Cylinder-Averaged Ingham Asymptotic and Exact $2/3$ $3$-Adic Coprimality Drop)

Fix an odd integer $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$ and integers $0 \le i < j$ with lag $k := j - i \ge 1$. As $X \to \infty$:

1. **(Anchor $i = 0$)**
   $$S_{0,k}(X; D_0) = \frac{3}{4\pi^2}\,\mathfrak{C}_k(D_0)\, X (\log X)^2 + O_{k, D_0}(X \log X),$$
   equivalently $\mathcal{D}_{0,k}(X; D_0) = \frac{3}{2\pi^2}\,\mathfrak{C}_k(D_0)\,(\log X)^2 + O_{k, D_0}(\log X)$.
2. **(Shifted pairs $1 \le i < j$: shift-invariance and $3$-adic coprimality drop)**
   $$S_{i,j}(X; D_0) = \frac{1}{2\pi^2}\,\mathfrak{C}_{j-i}(D_0)\, X (\log X)^2 + O_{i, j, D_0}(X \log X),$$
   equivalently $\mathcal{D}_{i,j}(X; D_0) = \frac{1}{\pi^2}\,\mathfrak{C}_{j-i}(D_0)\,(\log X)^2 + O_{i, j, D_0}(\log X)$.

In particular, for every $i \ge 1$ and $k \ge 1$, the leading coefficient depends on $(i, j)$ only through the lag $k = j - i$, and satisfies the exact ratio
$$\lim_{X \to \infty} \frac{S_{i, i+k}(X; D_0)}{S_{0,k}(X; D_0)} = \frac{2}{3}.$$

### Theorem 2 (Divisor-Sum Representation, Pointwise Strict $D_0$-Separation, and Lag-$2$ Carry Enclosures)

Let $\mathbb{P}_{\mathrm{cyl}}$ be the geometric cylinder probability measure on $\mathbb{Z}_{\ge 1}^k$ defined by $\mathbb{P}_{\mathrm{cyl}}(\{\mathbf{a}\}) := 2^{-S(\mathbf{a})}$.

1. **(Divisor-sum identity)** For every $k \ge 1$ and every odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$,
   $$\mathfrak{C}_k(D_0) = \sum_{\substack{d \ge 1 \\ \gcd(d, 6) = 1}} \frac{1}{d}\,\mathbb{P}_{\mathrm{cyl}}\!\left(\frac{d}{\gcd(d, D_0)} \,\Big|\, C_k(\mathbf{a})\right).$$
2. **(Lag-$1$ formula, prime-saturation identity, and pointwise strict $D_0$-separation)**
   - At $k = 1$, $C_1(a_0) = 1$ identically, so $\mathfrak{C}_1(D_0) = \sigma_{-1}(D_0)$ and $\mathfrak{C}_1(D_0)/\mathfrak{C}_1(1) = \sigma_{-1}(D_0) > 1$ for all $D_0 > 1$.
   - For every $k \ge 1$ and every prime $p \ge 5$,
     $$\mathfrak{C}_k(p) = \mathfrak{C}_k(1) + \frac{1}{p}\sum_{\substack{m \ge 1 \\ \gcd(m, 6) = 1}} \frac{1}{m}\Bigl(\mathbb{P}_{\mathrm{cyl}}(m \mid C_k) - \mathbb{P}_{\mathrm{cyl}}(p m \mid C_k)\Bigr).$$
   - For every $k \ge 1$, every odd $D_0 > 1$ with $\gcd(D_0, 6) = 1$, and every word $\mathbf{a} \in \mathbb{Z}_{\ge 1}^k$,
     $$\sigma_{-1}\!\bigl(D_0 C_k(\mathbf{a})\bigr) \ge \sigma_{-1}\!\bigl(C_k(\mathbf{a})\bigr) + \frac{1}{D_0 C_k(\mathbf{a})} > \sigma_{-1}\!\bigl(C_k(\mathbf{a})\bigr),$$
     and therefore $\mathfrak{C}_k(D_0) > \mathfrak{C}_k(1)$ strictly.
3. **(Lag-$2$ carry resonance and exact-rational enclosures)** At $k = 2$, summing out $a_1$ leaves $C_2(a_0) = 3 + 2^{a_0}$. We have $\mathbb{P}_{\mathrm{cyl}}(1 \mid 3 + 2^{a_0}) = 1$, and for every integer $d > 1$ with $\gcd(d, 6) = 1$,
   $$\mathbb{P}_{\mathrm{cyl}}(d \mid 3 + 2^{a_0}) = \begin{cases} \dfrac{2^{r_d - a_d}}{2^{r_d} - 1} & \text{if } 2^{a_d} \equiv -3 \pmod d \text{ is solvable, with least solution } 1 \le a_d \le r_d := \operatorname{ord}_d(2), \\ 0 & \text{otherwise.} \end{cases}$$
   In particular, $\mathbb{P}_{\mathrm{cyl}}(5 \mid 3 + 2^{a_0}) = 8/15$ and $\mathbb{P}_{\mathrm{cyl}}(7 \mid 3 + 2^{a_0}) = 2/7$. Exact-rational finite truncations at $B_2 = 24$ ($k = 2$) and $B_3 = 20$ ($k = 3$) paired with elementary geometric tail bounds (using the rational inequality $\ln 2 < 7/10$) yield the exact-rational interval enclosures
   $$\mathfrak{C}_2(1) \in [1.16357098, 1.16357226], \qquad \mathfrak{C}_3(1) \in [1.06526576, 1.06565163],$$
   $$\mathfrak{C}_2(5) \in [1.28871885, 1.28872021], \qquad \mathfrak{C}_2(7) \in [1.28807043, 1.28807180].$$
   Consequently, $\mathfrak{C}_2(1) > \mathfrak{C}_3(1) > \mathfrak{C}_1(1) = 1$, $\mathfrak{C}_2(5) > \mathfrak{C}_2(7)$, and
   $$\frac{\mathfrak{C}_2(5)}{\mathfrak{C}_2(1)} \in [1.10755377, 1.10755616] > [1.10699651, 1.10699889] \ni \frac{\mathfrak{C}_2(7)}{\mathfrak{C}_2(1)}.$$

### Theorem 3 (Controlled Sparse-Perturbation Stability and Non-Persistence Scope)

Fix integers $0 \le i < j$ and let $\widetilde{U} : \mathcal{O} \to \mathcal{O}$ agree with $U$ outside an exceptional set $E \subset \mathcal{O}$. Define $\widetilde{S}_{i,j}(X) := \sum_{n \in \mathcal{O}(X)} \tau(\widetilde{U}^i(n))\tau(\widetilde{U}^j(n))$.

1. **(Unconditional polynomial-growth, power-sparsity stability)** Suppose there exist constants $c > 0$, $A \ge 1$, and $\eta \in (0, 1)$ such that $\widetilde{U}(n) \le c n^A$ for all $n \in \mathcal{O}$ and $|E \cap [1, X]| \le X^{1 - \eta}$ for all $X \ge 1$. Then for every $\varepsilon > 0$,
   $$\bigl|\widetilde{S}_{i,j}(X) - S_{i,j}(X; 1)\bigr| \ll_{i, j, c, A, \eta, \varepsilon} X^{1 - \eta + \varepsilon},$$
   so $\widetilde{S}_{i,j}(X)$ satisfies Theorem 1 with the same leading constant and the same $O_{i, j, c, A, \eta}(X \log X)$ error term.
2. **(Conditional $L^4$-controlled logarithmic-sparsity stability)** Suppose instead that $\widetilde{U}$ satisfies the fourth-moment divisor bound $\sum_{n \in \mathcal{O}(X)} \tau(\widetilde{U}^r(n))^4 \le C_r X (\log X)^{15 + r}$ for $r \in \{i, j\}$ and all $X \ge 3$. Then
   $$\bigl|\widetilde{S}_{i,j}(X) - S_{i,j}(X; 1)\bigr| \ll_{i, j, C_i, C_j} \sqrt{X\,|E \cap [1, (3/2)^j X + (3/2)^j]|}\,(\log X)^{(28 + i + 3j)/4}.$$
   In particular, if $|E \cap [1, X]| = o\!\bigl(X / (\log X)^{10 + (i + 3j)/2}\bigr)$, then $\widetilde{S}_{i,j}(X)$ retains the same leading $(\log X)^2$ asymptotic as $S_{i,j}(X; 1)$.
3. **(Explicit non-persistence witness)** Redefining only $\widetilde{U}(3) := 3$ (with $E = \{3\}$) creates a nontrivial fixed point while satisfying Part 1 for every $\eta \in (0, 1)$ (with $c = 4, A = 1$). Hence fixed-horizon shifted-divisor correlations detect global shift changes $D_0 > 1$ and lag-$k$ carry resonances, yet remain asymptotically invariant (up to $X^{1 - \eta + \varepsilon}$) under polynomially bounded power-sparse trajectory perturbations.

---

## 3. Proof of Theorem 1

Write $\ell := \log X$ and assume $X$ is sufficiently large in terms of $i, j, D_0$. Decompose each full $j$-step valuation word $\mathbf{a} = (\mathbf{a}_1, \mathbf{a}_2) \in \mathbb{Z}_{\ge 1}^i \times \mathbb{Z}_{\ge 1}^k$ ($k = j - i$) with prefix sum $P := S(\mathbf{a}_1)$, suffix sum $Q := S(\mathbf{a}_2)$, and total halving count $B := A_j(\mathbf{a}) = P + Q$. (When $i = 0$, $\mathbf{a}_1$ is empty and $P = 0$, $B = Q$.)

### Step 1: Full-$j$ Preimage-Multiplicity $L^4$ Bound and Complement Tail Count

For every fixed $r \ge 0$ and $n \in \mathcal{O}(X)$, induction on $r$ gives $U_{D_0}^r(n) \le C_{r, D_0} X$ where $C_{r, D_0} := (3/2)^r + D_0 (3/2)^r$. For any odd $m \ge 1$, the single-step preimages $n' \in \mathcal{O}(X)$ with $U_{D_0}(n') = m$ satisfy $3n' + D_0 = 2^a m$, so $a \le \log_2(3X + D_0)$ and each $m$ has at most $\log_2(3X + D_0) + 1 = O_{D_0}(\ell)$ preimages in $\mathcal{O}(X)$. By induction, every odd $m$ has $O_{r, D_0}(\ell^r)$ preimages under $U_{D_0}^r$ in $\mathcal{O}(X)$. Using the elementary inequality $\tau(m)^4 \le d_{16}(m)$ (since $(e + 1)^4 \le \binom{e + 15}{15}$ for all $e \ge 0$) together with $\sum_{m \le Y} d_{16}(m) \ll Y (1 + \log Y)^{15}$, we obtain
$$M_{r, 4}(X) := \sum_{n \in \mathcal{O}(X)} \tau\!\bigl(U_{D_0}^r(n)\bigr)^4 \ll_{r, D_0} \ell^r \sum_{m \le C_{r, D_0} X} d_{16}(m) \ll_{r, D_0} X \ell^{15 + r}.$$

Now fix the full-$j$ truncation height $B_0 := \lceil (20 + j) \log_2 \ell \rceil$. Each word $\mathbf{a} \in \mathbb{Z}_{\ge 1}^j$ with $B \le B_0$ specifies a unique odd residue class $r_{\mathbf{a}} \pmod{2^{B+1}}$ (because $3$ is invertible modulo $2^{B+1}$), contributing $X / 2^{B+1} + O(1)$ elements to $\mathcal{O}(X)$. Taking the complement of these finitely many cylinders avoids summing $O(1)$ errors over infinitely many tail cylinders:
$$\#\{n \in \mathcal{O}(X) : A_j(n) > B_0\} = \frac{X}{2}\sum_{B > B_0} \binom{B - 1}{j - 1} 2^{-B} + O\!\left(\sum_{B \le B_0} \binom{B - 1}{j - 1}\right) \ll_j X (B_0 + 1)^{j - 1} 2^{-B_0} + (B_0 + 1)^j.$$
Applying Hölder's inequality (two applications of Cauchy–Schwarz) to the tail sum gives
$$\sum_{\substack{n \in \mathcal{O}(X) \\ A_j(n) > B_0}} \tau\!\bigl(U_{D_0}^i(n)\bigr)\,\tau\!\bigl(U_{D_0}^j(n)\bigr) \le \#\{A_j(n) > B_0\}^{1/2} \bigl(M_{i,4}(X) M_{j,4}(X)\bigr)^{1/4}.$$
Here the $(B_0 + 1)^j$ boundary-error term contributes $O_{i,j,D_0}(X^{1/2} (B_0+1)^{j/2} \ell^{(30 + i + j)/4}) = O_{i,j,D_0}(X^{1/2 + o(1)})$, while the main tail term $X(B_0+1)^{j-1} 2^{-B_0}$ satisfies $2^{-B_0/2} \le \ell^{-(20+j)/2}$, yielding
$$\sum_{\substack{n \in \mathcal{O}(X) \\ A_j(n) > B_0}} \tau\!\bigl(U_{D_0}^i(n)\bigr)\,\tau\!\bigl(U_{D_0}^j(n)\bigr) \ll_{i, j, D_0} X (B_0 + 1)^{(j-1)/2} \ell^{-(10 + j - i)/4} = O_{i, j, D_0}(X / \ell).$$

### Step 2: Cylinder Affine Parametrization and CRT Compatibility

On a truncated cylinder $\mathcal{C}_{\mathbf{a}}$ ($B \le B_0$), write $q := 2^{B+1}$ and $n = r_{\mathbf{a}} + q t$ ($t \ge 0$). Then
$$x := U_{D_0}^i(n) = \alpha n + \beta, \qquad y := U_{D_0}^j(n) = \gamma n + \delta, \qquad 2^Q y = 3^k x + h,$$
where $\alpha = 3^i 2^{-P}$, $\gamma = 3^j 2^{-B}$, $h = D_0 C_k(\mathbf{a}_2)$, and $0 \le \beta, \delta \le D_0 ((3/2)^j - 1)$ uniformly in $\mathbf{a}$. Note that $x$ is always odd, and when $i \ge 1$ we also have $\gcd(x, 3) = 1$ (since $2^{a_{i-1}} x = 3 U_{D_0}^{i-1}(n) + D_0 \equiv D_0 \not\equiv 0 \pmod 3$); similarly $\gcd(y, 6) = 1$ always since $j \ge 1$. Call a positive integer $d$ **$x$-admissible** if $d$ is odd (when $i = 0$) or $\gcd(d, 6) = 1$ (when $i \ge 1$), and call $e$ **$y$-admissible** if $\gcd(e, 6) = 1$. In terms of $t$, the slopes of $x$ and $y$ are
$$\alpha q = 3^i 2^{Q+1}, \qquad \gamma q = 2 \cdot 3^j,$$
which are invertible modulo every $x$-admissible $d$ and every $y$-admissible $e$, respectively. Consequently, the simultaneous congruences $d \mid x$ and $e \mid y$ define unique residue classes for $t$ modulo $d$ and $e$, and by the Chinese Remainder Theorem they are compatible if and only if $\gcd(d, e) \mid (2^Q y - 3^k x) = h$ (since $\gcd(d, e)$ is coprime to $6$). When $\gcd(d, e) \mid h$, the solutions $t$ form a unique residue class modulo $\operatorname{lcm}(d, e)$.

### Step 3: Square-Indicator Bound and Double Dirichlet Hyperbola Split

For each $n \in \mathcal{C}_{\mathbf{a}} \cap [1, X]$, the Dirichlet hyperbola identity gives
$$\tau(x) = 2 \sum_{\substack{d \mid x \\ d \le \sqrt{x}}} 1 - \mathbf{1}_{x = \square}, \qquad \tau(y) = 2 \sum_{\substack{e \mid y \\ e \le \sqrt{y}}} 1 - \mathbf{1}_{y = \square}.$$
We first dispose of the square indicators $\mathbf{1}_{x = \square}$ and $\mathbf{1}_{y = \square}$. For any fixed $r \ge 0$ and $n \in \mathcal{O}(X)$, every occurring word $\mathbf{a} \in \mathbb{Z}_{\ge 1}^r$ satisfies $a_t = O_{r, D_0}(\ell)$, so at most $O_{r, D_0}(\ell^r)$ words occur. On a single word, $U_{D_0}^r(n) = \alpha_r n + \beta_r \le C_{r, D_0} X$ lies in a single residue class modulo $3^r$ and attains at most $O_{r, D_0}(\sqrt{X} 2^{-A_r/2} + 1)$ odd squares. Summing over occurring words gives $\#\{n \in \mathcal{O}(X) : U_{D_0}^r(n) = \square\} \ll_{r, D_0} \sqrt{X} + \ell^r \ll_{r, D_0} \sqrt{X}$. Combined with $\sum_{n \in \mathcal{O}(X)} \tau(U_{D_0}^r(n))^2 \ll_{r, D_0} X \ell^{3 + r}$ (via $\tau(m)^2 \le d_4(m)$ and the same preimage-multiplicity bound) and Cauchy–Schwarz, all square-indicator cross-terms contribute at most $O_{j, D_0}(X^{3/4} \ell^{(3+j)/2}) = o(X)$.

On each truncated cylinder $\mathcal{C}_{\mathbf{a}}$ ($B \le B_0$), set $R_1 := \sqrt{x(X)}$ and $R_2 := \sqrt{y(X)}$. Since $2^{B_0} = \ell^{O_j(1)}$, we have $\alpha X \to \infty$ and $\gamma X \to \infty$ uniformly on $B \le B_0$, so $R_1 \asymp_{i, D_0} \sqrt{X} 2^{-P/2}$ and $R_2 \asymp_{j, D_0} \sqrt{X} 2^{-B/2}$. For admissible $d \le R_1$ and $e \le R_2$ with $\gcd(d, e) \mid h$, the condition $d \le \sqrt{x}, e \le \sqrt{y}$ is equivalent to $n \ge L(d, e) := \max\bigl(1, (d^2 - \beta)/\alpha, (e^2 - \delta)/\gamma\bigr)$, so the count of $n \in \mathcal{C}_{\mathbf{a}} \cap [1, X]$ with $d \mid x, e \mid y, d^2 \le x, e^2 \le y$ is
$$\frac{X - L(d, e)}{q \operatorname{lcm}(d, e)} + O(1).$$
Summing the $O(1)$ lattice error over all admissible $d \le R_1, e \le R_2$ and all cylinders with $B \le B_0$ yields
$$\sum_{B \le B_0} R_1 R_2 \ll_{i, j, D_0} X \sum_{\mathbf{a}_1 \in \mathbb{Z}_{\ge 1}^i} \sum_{\mathbf{a}_2 \in \mathbb{Z}_{\ge 1}^k} 2^{-P - Q/2} \ll_{i, j, D_0} X.$$
For the lower-endpoint subtraction $L(d, e)$, write $d = g u$ and $e = g v$ with $g = \gcd(d, e) \mid h$ and $\gcd(u, v) = 1$, so $\operatorname{lcm}(d, e) = g u v$. Since $L(d, e) \le 1 + d^2/\alpha + e^2/\gamma$, $R_1^2/\alpha \asymp_{i, D_0} X$, and $R_2^2/\gamma \asymp_{j, D_0} X$ uniformly on $B \le B_0$, we have
$$\frac{1}{q} \sum_{\substack{d \le R_1, e \le R_2 \\ (d, e) \mid h}} \frac{L(d, e)}{\operatorname{lcm}(d, e)} \ll_{i, j, D_0} 2^{-B} \sum_{g \mid h} \frac{1}{g} \left((\log X)^2 + \frac{g^2}{\alpha} \sum_{u \le R_1/g} u \sum_{v \le R_2/g} \frac{1}{v} + \frac{g^2}{\gamma} \sum_{v \le R_2/g} v \sum_{u \le R_1/g} \frac{1}{u}\right) \ll_{i, j, D_0} 2^{-B} \sigma_{-1}(h)\, X \ell.$$

### Step 4: Möbius Inversion, Harmonic/Endpoint Errors, and Summability

Let $\delta_1 := 1/2$ if $i = 0$ and $\delta_1 := 1/3$ if $i \ge 1$, and set $\delta_2 := 1/3$. For any $Y, Z \ge 1$, removing the coprimality condition $\gcd(u, v) = 1$ via Möbius inversion over integers $t$ coprime to $6$ (since $v$ is always coprime to $6$, $\gcd(u, v)$ is automatically coprime to $6$) gives
$$\sum_{\substack{u \le Y,\, v \le Z \\ (u, v) = 1 \\ u\text{ $x$-adm.},\, v\text{ $y$-adm.}}} \frac{1}{uv} = \sum_{\substack{t \le \min(Y, Z) \\ (t, 6) = 1}} \frac{\mu(t)}{t^2} \left(\sum_{\substack{u' \le Y/t \\ u'\text{ $x$-adm.}}} \frac{1}{u'}\right) \left(\sum_{\substack{v' \le Z/t \\ v'\text{ $y$-adm.}}} \frac{1}{v'}\right).$$
Using $\sum_{u' \le W,\, u'\text{ $x$-adm.}} 1/u' = \delta_1 \log W + O(1)$, the analogous estimate for $v'$ with density $\delta_2$, and $\sum_{(t, 6) = 1} \mu(t)/t^2 = \zeta(2)^{-1} (1 - 2^{-2})^{-1} (1 - 3^{-2})^{-1} = (6/\pi^2)(4/3)(9/8) = 9/\pi^2$, we obtain uniformly for $Y, Z \ge 1$:
$$\sum_{\substack{u \le Y,\, v \le Z \\ (u, v) = 1 \\ u\text{ $x$-adm.},\, v\text{ $y$-adm.}}} \frac{1}{uv} = \frac{9 \delta_1 \delta_2}{\pi^2} \log Y \log Z + O(1 + \log Y + \log Z).$$
Now apply this with $Y = R_1 / g$ and $Z = R_2 / g$ for each $g \mid h$. Uniformly on $B \le B_0$, we have $h = D_0 C_k(\mathbf{a}_2) \ll_{j, D_0} 2^B$ while $R_1, R_2 \gg_{j, D_0} \sqrt{X} 2^{-B/2}$, so for sufficiently large $X$ every $g \mid h$ satisfies $g \le \min(R_1, R_2)$ and
$$\log(R_1 / g) \log(R_2 / g) = \left(\tfrac{1}{2}\ell + O_{j, D_0}(1 + B)\right)^2 = \tfrac{1}{4}\ell^2 + O_{j, D_0}\!\bigl((1 + B)\ell\bigr).$$
Multiplying by $4$ (from the two hyperbola splits) and $X / q = X 2^{-B-1}$, and summing over $g \mid h$, each truncated cylinder $\mathcal{C}_{\mathbf{a}}$ ($B \le B_0$) contributes main term
$$4 \cdot \frac{X}{2^{B+1}} \cdot \frac{9 \delta_1 \delta_2}{4 \pi^2} \sigma_{-1}(h)\,\ell^2 = \frac{9 \delta_1 \delta_2}{2 \pi^2}\, 2^{-B} \sigma_{-1}(h)\, X \ell^2,$$
together with the harmonic/endpoint error $O_{i, j, D_0}\!\bigl(2^{-B}(1 + B)\sigma_{-1}(h)\, X \ell\bigr)$ (separate from the $O(R_1 R_2)$ lattice error already summed to $O_{i,j,D_0}(X)$ in Step 3). Since $\sigma_{-1}(h) \le 1 + \log h \ll_{j, D_0} 1 + B$, summing this harmonic/endpoint error over all $\mathbf{a} \in \mathbb{Z}_{\ge 1}^j$ gives
$$O_{i, j, D_0}\!\left(X \ell \sum_{s \ge j} \binom{s - 1}{j - 1} 2^{-s} (1 + s)^2\right) = O_{i, j, D_0}(X \log X),$$
with no $\log\log X$ factor. Extending the main term from $B \le B_0$ to all $\mathbf{a} \in \mathbb{Z}_{\ge 1}^j$ incurs a truncation error $O_{j, D_0}(X \ell^2 \sum_{s > B_0} \binom{s-1}{j-1} 2^{-s}(1+s)) = O_{j, D_0}(X \ell^2 (B_0+1)^j 2^{-B_0}) = o(X)$. Finally, factoring $2^{-B} = 2^{-P} 2^{-Q}$ and summing $\sum_{\mathbf{a}_1 \in \mathbb{Z}_{\ge 1}^i} 2^{-P} = 1$ leaves $\sum_{\mathbf{a}_2 \in \mathbb{Z}_{\ge 1}^k} 2^{-Q} \sigma_{-1}(D_0 C_k(\mathbf{a}_2)) = \mathfrak{C}_k(D_0)$. Substituting $\delta_1 \delta_2 = 1/6$ for $i = 0$ (coefficient $\frac{3}{4\pi^2}$) and $\delta_1 \delta_2 = 1/9$ for $i \ge 1$ (coefficient $\frac{1}{2\pi^2}$) completes the proof of Theorem 1. $\square$

---

## 4. Proof of Theorem 2

### Part 1 (Divisor-Sum Identity)

Since $\gcd(D_0 C_k(\mathbf{a}), 6) = 1$ for every $\mathbf{a} \in \mathbb{Z}_{\ge 1}^k$, expanding $\sigma_{-1}(D_0 C_k(\mathbf{a})) = \sum_{d \mid D_0 C_k(\mathbf{a})} 1/d$ and interchanging the nonnegative sums (justified by Tonelli's theorem) yields
$$\mathfrak{C}_k(D_0) = \sum_{\substack{d \ge 1 \\ \gcd(d, 6) = 1}} \frac{1}{d}\,\mathbb{P}_{\mathrm{cyl}}\!\bigl(d \mid D_0 C_k(\mathbf{a})\bigr).$$
Because $d \mid D_0 C_k(\mathbf{a}) \iff \frac{d}{\gcd(d, D_0)} \mid C_k(\mathbf{a})$, Part 1 follows.

### Part 2 (Lag-$1$ Formula, Prime-Saturation Identity, and Pointwise Strict Separation)

At $k = 1$, $C_1(a_0) = 1$ identically, so $\mathfrak{C}_1(D_0) = \sigma_{-1}(D_0) \sum_{a_0 \ge 1} 2^{-a_0} = \sigma_{-1}(D_0)$.

For a prime $p \ge 5$, split the divisor sum in Part 1 according to $p \nmid d$ versus $d = p m$. For $p \nmid d$, $\gcd(d, p) = 1$, giving the same summand as in $\mathfrak{C}_k(1)$. For $d = p m$, $\frac{d}{\gcd(d, p)} = m$, so the difference $\mathfrak{C}_k(p) - \mathfrak{C}_k(1)$ equals
$$\sum_{\substack{m \ge 1 \\ \gcd(m, 6) = 1}} \frac{1}{p m}\Bigl(\mathbb{P}_{\mathrm{cyl}}(m \mid C_k) - \mathbb{P}_{\mathrm{cyl}}(p m \mid C_k)\Bigr).$$

For pointwise strict separation at arbitrary odd $D_0 > 1$ with $\gcd(D_0, 6) = 1$, observe that for **every** word $\mathbf{a} \in \mathbb{Z}_{\ge 1}^k$, every positive divisor of $C_k(\mathbf{a})$ divides $D_0 C_k(\mathbf{a})$, while $D_0 C_k(\mathbf{a})$ itself divides $D_0 C_k(\mathbf{a})$ and does not divide $C_k(\mathbf{a})$. Hence
$$\sigma_{-1}\!\bigl(D_0 C_k(\mathbf{a})\bigr) \ge \sigma_{-1}\!\bigl(C_k(\mathbf{a})\bigr) + \frac{1}{D_0 C_k(\mathbf{a})} > \sigma_{-1}\!\bigl(C_k(\mathbf{a})\bigr)$$
pointwise, and taking the $\mathbb{P}_{\mathrm{cyl}}$-expectation gives $\mathfrak{C}_k(D_0) > \mathfrak{C}_k(1)$.

### Part 3 (Lag-$2$ Carry Resonance and Exact-Rational Enclosures)

At $k = 2$, $C_2(a_0, a_1) = 3 + 2^{a_0}$ is independent of $a_1$, so summing $\sum_{a_1 \ge 1} 2^{-a_1} = 1$ reduces $\mathfrak{C}_2(D_0) = \sum_{a_0 \ge 1} 2^{-a_0} \sigma_{-1}(D_0(3 + 2^{a_0}))$. For $d > 1$ with $\gcd(d, 6) = 1$, the map $a_0 \mapsto 2^{a_0} \pmod d$ is purely periodic of period $r_d := \operatorname{ord}_d(2)$. Thus $d \mid (3 + 2^{a_0})$ holds either for no $a_0 \ge 1$ or along the arithmetic progression $a_0 = a_d + m r_d$ ($m \ge 0$), where $1 \le a_d \le r_d$ is the unique minimal solution to $2^{a_d} \equiv -3 \pmod d$. Summing the geometric series gives
$$\mathbb{P}_{\mathrm{cyl}}(d \mid 3 + 2^{a_0}) = \sum_{m = 0}^{\infty} 2^{-(a_d + m r_d)} = \frac{2^{-a_d}}{1 - 2^{-r_d}} = \frac{2^{r_d - a_d}}{2^{r_d} - 1}.$$
For $d = 5$, $r_5 = 4$ and $2^1 = 2 \equiv -3 \pmod 5$, so $a_5 = 1$ and $\mathbb{P}_{\mathrm{cyl}}(5 \mid 3 + 2^{a_0}) = 2^3 / (2^4 - 1) = 8/15$. For $d = 7$, $r_7 = 3$ and $2^2 = 4 \equiv -3 \pmod 7$, so $a_7 = 2$ and $\mathbb{P}_{\mathrm{cyl}}(7 \mid 3 + 2^{a_0}) = 2^1 / (2^3 - 1) = 2/7$.

To obtain exact-rational enclosures for $\mathfrak{C}_2(D_0)$ and $\mathfrak{C}_3(D_0)$, note first that for every integer $m \ge 1$,
$$\sigma_{-1}(m) = \sum_{d \mid m} \frac{1}{d} \le \sum_{d = 1}^{m} \frac{1}{d} \le 1 + \ln m.$$
By the Taylor series of $e^x$ at $x = 7/10$,
$$e^{7/10} > 1 + \frac{7}{10} + \frac{1}{2}\left(\frac{7}{10}\right)^2 + \frac{1}{6}\left(\frac{7}{10}\right)^3 = 1 + \frac{7}{10} + \frac{49}{200} + \frac{343}{6000} = \frac{12013}{6000} > 2,$$
which proves $\ln 2 < 7/10$ purely rationally. Writing $b(m) := \operatorname{bit\_length}(m) = \lfloor \log_2 m \rfloor + 1$ so $m < 2^{b(m)}$, we have $\sigma_{-1}(m) \le 1 + \frac{7}{10} b(m)$ for all $m \ge 1$.

- **Lag $k = 2$**: For $a_0 \ge 1$, $3 + 2^{a_0} < 2^{a_0 + 2}$, so $D_0 (3 + 2^{a_0}) < 2^{a_0 + 2 + b(D_0)}$ and $\sigma_{-1}(D_0(3 + 2^{a_0})) \le 1 + \frac{7}{10}(a_0 + 2 + b(D_0))$. Truncating at $a_0 \le B_2$ and applying $\sum_{a_0 > B_2} 2^{-a_0} = 2^{-B_2}$ and $\sum_{a_0 > B_2} a_0 2^{-a_0} = (B_2 + 2) 2^{-B_2}$ gives the exact rational upper tail
  $$T_2(B_2; D_0) := \left(1 + \frac{7}{10}\bigl(B_2 + 4 + b(D_0)\bigr)\right) 2^{-B_2}.$$
- **Lag $k = 3$**: Summing out $a_2$ gives $\mathfrak{C}_3(D_0) = \sum_{M \ge 2} 2^{-M} \sum_{a_0 = 1}^{M - 1} \sigma_{-1}\!\bigl(D_0 (9 + 3 \cdot 2^{a_0} + 2^M)\bigr)$, where $M := a_0 + a_1$. For $M \ge 2$ and $1 \le a_0 \le M - 1$, $9 + 3 \cdot 2^{a_0} + 2^M \le 9 + 3 \cdot 2^{M-1} + 2^M \le \frac{19}{4} 2^M < 2^{M + 3}$, so $\sigma_{-1}(D_0 C_3) \le 1 + \frac{7}{10}(M + 3 + b(D_0))$. Since there are $M - 1$ choices of $a_0$ for each $M$, applying $\sum_{M > B_3} (M - 1) 2^{-M} = (B_3 + 1) 2^{-B_3}$ and $\sum_{M > B_3} M(M - 1) 2^{-M} = (B_3^2 + 3 B_3 + 4) 2^{-B_3}$ yields the exact rational upper tail
  $$T_3(B_3; D_0) := \left(\bigl(1 + \tfrac{7}{10}(3 + b(D_0))\bigr)(B_3 + 1) + \tfrac{7}{10}(B_3^2 + 3 B_3 + 4)\right) 2^{-B_3}.$$

Evaluating the finite exact-rational partial sums at $B_2 = 24$ and $B_3 = 20$ together with $T_2(24; D_0)$ and $T_3(20; D_0)$ in zero-float `Fraction` arithmetic (`code/verify_syracuse_shifted_divisors.py`, `data/certificate.json`) establishes every enclosure and strict inequality stated in Theorem 2(3). $\square$

---

## 5. Proof of Theorem 3

Let $F_j(X) := \{n \in \mathcal{O}(X) : \exists\, r \in \{0, \dots, j\} \text{ with } \widetilde{U}^r(n) \neq U^r(n)\}$. Before an orbit first enters $E$, the $U$- and $\widetilde{U}$-iterates coincide identically; therefore every $n \in F_j(X)$ must satisfy $U^r(n) \in E$ for some $0 \le r \le j - 1$. Because $U^r(n) \le (3/2)^r X + (3/2)^r \le (3/2)^j X + (3/2)^j =: Y_j(X)$ and every odd integer has $O_j(\ell^r)$ preimages under $U^r$ in $\mathcal{O}(X)$ (Step 1 of §3), we obtain
$$|F_j(X)| \le \sum_{r = 0}^{j - 1} \#\{n \in \mathcal{O}(X) : U^r(n) \in E\} \ll_j |E \cap [1, Y_j(X)]|\,\ell^{j - 1}.$$
Furthermore,
$$\bigl|\widetilde{S}_{i,j}(X) - S_{i,j}(X; 1)\bigr| \le \sum_{n \in F_j(X)} \tau\!\bigl(\widetilde{U}^i(n)\bigr)\,\tau\!\bigl(\widetilde{U}^j(n)\bigr) + \sum_{n \in F_j(X)} \tau\!\bigl(U^i(n)\bigr)\,\tau\!\bigl(U^j(n)\bigr).$$

- **Part 1**: By $\widetilde{U}(n) \le c n^A$ with $A \ge 1$, induction gives $\widetilde{U}^r(n) \le c_r n^{A^r} \le c_r X^{A^j}$ for all $0 \le r \le j$ and $n \in \mathcal{O}(X)$ (and likewise $U^r(n) \le Y_j(X)$). By the elementary divisor bound $\tau(m) \ll_{\varepsilon'} m^{\varepsilon'}$, we have $\tau(\widetilde{U}^i(n))\tau(\widetilde{U}^j(n)) + \tau(U^i(n))\tau(U^j(n)) \ll_{j, c, A, \varepsilon} X^{\varepsilon/2}$ uniformly for $n \in \mathcal{O}(X)$. Combined with $|E \cap [1, Y_j(X)]| \le Y_j(X)^{1 - \eta} \ll_{j, \eta} X^{1 - \eta}$ and $\ell^{j - 1} \ll_{j, \varepsilon} X^{\varepsilon/2}$, this gives $|\widetilde{S}_{i,j}(X) - S_{i,j}(X; 1)| \ll_{i, j, c, A, \eta, \varepsilon} X^{1 - \eta + \varepsilon}$.
- **Part 2**: Applying Hölder's inequality $|\sum_{n \in F_j(X)} \tau(V^i(n))\tau(V^j(n))| \le |F_j(X)|^{1/2} \bigl(M_{i, 4}^{(V)}(X) M_{j, 4}^{(V)}(X)\bigr)^{1/4}$ to both $V = U$ (using Step 1 of §3) and $V = \widetilde{U}$ (using the assumed fourth-moment bound with constants $C_i, C_j$) yields
  $$\bigl|\widetilde{S}_{i,j}(X) - S_{i,j}(X; 1)\bigr| \ll_{i, j, C_i, C_j} \Bigl(|E \cap [1, Y_j(X)]|\,\ell^{j-1}\Bigr)^{1/2} \Bigl(X \ell^{15+i} \cdot X \ell^{15+j}\Bigr)^{1/4} = \sqrt{X\,|E \cap [1, Y_j(X)]|}\,\ell^{(28 + i + 3j)/4}.$$
- **Part 3**: For $E = \{3\}$ and $\widetilde{U}(3) = 3$, $\widetilde{U}(n) \le 3n + 1 \le 4n$ for all $n \in \mathcal{O}$ ($c = 4, A = 1$) and $|E \cap [1, X]| \le 1 \le X^{1-\eta}$ for every $\eta \in (0, 1)$, so Part 1 applies directly while $3$ is a nontrivial fixed point of $\widetilde{U}$. $\square$

---

## 6. Exact-Rational Verification and Empirical Comparison

All numerical enclosures, exact integer correlation totals, and perturbation experiments are generated deterministically by `code/verify_syracuse_shifted_divisors.py` in pure `int`/`Fraction` arithmetic (audited for zero floating-point operations and no `while True:` loops by `tests/test_syracuse_shifted_divisors.py`) and archived in `data/certificate.json`.

### 6.1 Certified Singular-Series Enclosures and Lag-$2$ Prime Saturation

Table 1 summarizes representative exact-rational enclosures for $\mathfrak{C}_k(D_0)$ across $k \in \{1, 2, 3\}$ (complete tables for $D_0 \in \{1, 5, 7, 11, 13, 17, 19, 23, 25\}$ at $k \in \{1, 2\}$ and $D_0 \in \{1, 5, 7, 11, 13\}$ at $k = 3$ are stored in `data/certificate.json`).

| $D_0$ | $\mathfrak{C}_1(D_0) = \sigma_{-1}(D_0)$ | $\mathfrak{C}_2(D_0)$ ($B_2 = 24$) | $\mathfrak{C}_3(D_0)$ ($B_3 = 20$) | $\mathbb{P}_{\mathrm{cyl}}(D_0 \mid 3 + 2^{a_0})$ |
|---:|---:|---:|---:|---:|
| $1$ | $1$ | $[1.16357098, 1.16357226]$ | $[1.06526576, 1.06565163]$ | $1$ |
| $5$ | $6/5 = 1.20000000$ | $[1.28871885, 1.28872021]$ | $[1.26501785, 1.26543175]$ | $8/15 \approx 0.53333333$ |
| $7$ | $8/7 \approx 1.14285714$ | $[1.28807043, 1.28807180]$ | $[1.20436900, 1.20478290]$ | $2/7 \approx 0.28571429$ |
| $11$ | $12/11 \approx 1.09090909$ | $[1.25797311, 1.25797451]$ | $[1.15927150, 1.15969943]$ | $128/1023 \approx 0.12512219$ |
| $13$ | $14/13 \approx 1.07692308$ | $[1.25300035, 1.25300176]$ | $[1.14208986, 1.14251778]$ | $4/4095 \approx 0.00097680$ |
| $17$ | $18/17 \approx 1.05882353$ | $[1.23201633, 1.23201778]$ | — | $0$ |
| $25$ | $31/25 = 1.24000000$ | $[1.31374842, 1.31374987]$ | — | $8/1048575 \approx 0.00000763$ |

At lag $k = 1$, $D_0 = 5$ exceeds $D_0 = 7$ by $6/5 - 8/7 = 2/35 \approx 0.05714$. At lag $k = 2$, however, the $m = 1$ term of the prime-saturation identity in Theorem 2(2) contributes $\frac{1}{5}(1 - 8/15) = 7/75 \approx 0.09333$ for $p = 5$ versus $\frac{1}{7}(1 - 2/7) = 5/49 \approx 0.10204$ for $p = 7$; higher-$m$ terms—led by the $m = 5$ contribution $\frac{1}{25}(8/15 - 8/1048575) \approx 0.02133$—restore $\mathfrak{C}_2(5) > \mathfrak{C}_2(7)$ by a certified margin exceeding $0.00064706$, producing a $98.9\%$ compression of the $D_0 = 5$ vs. $7$ gap (Figure 1).

![Figure 1. Certified exact-rational enclosures of the 2-adic averaged Estermann singular series for k = 1, 2, 3 and leading lag-2 carry-saturation divisor contributions.](supplement/figures/fig1_singular_series_and_saturation.png)

### 6.2 Exact Integer Census up to $X = 100{,}001$

Table 2 reports exact integer correlation sums $S_{i,j}(100{,}001; D_0)$ over the $N(100{,}001) = 50{,}001$ odd integers in $[1, 100{,}001]$.

| $D_0$ | $S_{0,1}$ | $S_{0,2}$ | $S_{0,3}$ | $S_{1,2}$ | $S_{1,3}$ | $S_{2,3}$ | $S_{1,2}/S_{0,1}$ | $S_{1,3}/S_{0,2}$ | $S_{2,3}/S_{1,2}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $1$ | $1{,}451{,}307$ | $1{,}551{,}037$ | $1{,}424{,}354$ | $1{,}009{,}918$ | $1{,}080{,}043$ | $974{,}416$ | $0.6959$ | $0.6963$ | $0.9648$ |
| $5$ | $1{,}621{,}894$ | $1{,}636{,}037$ | $1{,}580{,}999$ | $1{,}130{,}746$ | $1{,}141{,}669$ | $1{,}090{,}348$ | $0.6972$ | $0.6978$ | $0.9643$ |
| $7$ | $1{,}557{,}898$ | $1{,}632{,}460$ | $1{,}518{,}916$ | $1{,}086{,}326$ | $1{,}139{,}316$ | $1{,}047{,}212$ | $0.6973$ | $0.6979$ | $0.9640$ |
| $11$ | $1{,}507{,}528$ | $1{,}602{,}172$ | $1{,}477{,}343$ | $1{,}051{,}086$ | $1{,}118{,}133$ | $1{,}012{,}680$ | $0.6972$ | $0.6979$ | $0.9635$ |

At $X = 100{,}001$, several core tendencies of Theorems 1 and 2 are already visible (Figure 2): the lag-$2$ maximum ($S_{0,2}$ exceeds both $S_{0,1}$ and $S_{0,3}$ across all four shifts), the $D_0 = 5$ vs. $7$ gap compression at lag $2$ ($1{,}636{,}037$ vs. $1{,}632{,}460$, a $0.22\%$ gap compared to $4.11\%$ at lag $1$), the $3$-adic coprimality drop ($S_{1,2}/S_{0,1} \approx 0.696\text{--}0.697$ and $S_{1,3}/S_{0,2} \approx 0.696\text{--}0.698$, approaching $2/3 = 0.6667$ with $O(1/\log X)$ drift), and shift invariance ($S_{2,3}/S_{1,2} \approx 0.963\text{--}0.965$, approaching the limiting ratio $1$). By contrast, the asymptotic ordering $S_{0,3} > S_{0,1}$ predicted for $D_0 = 1$ by $\mathfrak{C}_3(1) > 1 = \mathfrak{C}_1(1)$ has not yet emerged at this height ($1{,}424{,}354 < 1{,}451{,}307$), because $O(X \log X)$ secondary terms remain appreciable at $\log X \approx 11.5$ (heuristically, the cylinder-averaged factor $\log R_2 = \frac{1}{2}\log X + \frac{1}{2}(j\log 3 - B\log 2) + O(1)$ with $\mathbb{E}_{\mathrm{cyl}}[B] = 2j$ introduces a negative $O(j/\log X)$ drift that depresses $j = 3$ more than $j = 1$).

![Figure 2. Empirical convergence of multi-step shifted-divisor correlations up to X = 100,001 and the 3-adic coprimality drop toward 2/3.](supplement/figures/fig2_empirical_convergence_and_3adic_drop.png)

### 6.3 Sparse-Perturbation Stability vs. Global $D_0$-Shift Separation

At $X = 100{,}001$, we directly compare two sparse perturbations of $U$ against the global shift $U_5$ (Figure 3):

- **Fixed-point witness ($E = \{3\}$, $\widetilde{U}(3) = 3$)**: $\Delta S_{0,1} = 0$, $\Delta S_{0,2} = +2$ ($+1.29 \times 10^{-6}$ relative), $\Delta S_{1,2} = +2$ ($+1.98 \times 10^{-6}$ relative).
- **Odd-squares perturbation ($E = \{m^2 : m \text{ odd}\}$, $|E \cap [1, 100{,}001]| = 158$, $\widetilde{U}(n) = U_5(n)$ on $E$, covered by Theorem 3(1) with $\eta = 1/2$, $c = 4$, $A = 1$)**: $\Delta S_{0,1} = -227$ ($-1.56 \times 10^{-4}$), $\Delta S_{0,2} = -2{,}151$ ($-1.39 \times 10^{-3}$), $\Delta S_{1,2} = -549$ ($-5.44 \times 10^{-4}$).
- **Global shift $D_0 = 5$**: $\Delta S_{0,1} = +170{,}587$ ($+11.75\%$), $\Delta S_{0,2} = +85{,}000$ ($+5.48\%$), $\Delta S_{1,2} = +120{,}828$ ($+11.96\%$), exceeding the sparse perturbations by a factor of about $40$ to over $10^4$.

![Figure 3. Sparse-perturbation stability under fixed-point and odd-squares perturbations versus global D_0 = 5 shift separation at X = 100,001.](supplement/figures/fig3_perturbation_stability_and_d0_separation.png)

---

## 7. Reproducibility and Supplement Manifest

The supplementary archive (`README.md`) contains:
- `code/verify_syracuse_shifted_divisors.py`: zero-float exact `int`/`Fraction` verifier confirming byte-identical reproducibility (`--check`, $\approx 1.9\,\text{s}$) and regenerating `data/certificate.json` (default mode, or `--output PATH`), including three prime-power witnesses illustrating why the polynomial-growth bound in Theorem 3(1) cannot be dropped without an $L^4$ control.
- `code/make_figures.py`: plotting script generating `figures/fig1_singular_series_and_saturation.png`, `figures/fig2_empirical_convergence_and_3adic_drop.png`, and `figures/fig3_perturbation_stability_and_d0_separation.png` from `data/certificate.json`.
- `code/check_manuscript_consistency.py`: programmatic consistency checker verifying manuscript numerical tables, enclosures, saturation probabilities, census totals, perturbation deltas, figure paths, and `metadata.json` format, abstract word count, and math delimiters against `data/certificate.json` (it does not parse prose theorem coefficients inside the abstract).
- `tests/test_syracuse_shifted_divisors.py`: pytest suite covering AST zero-float and loop-guard verification, byte-identical certificate replay, exact-rational inequality verification, direct recomputation of the empirical census, sparse-perturbation witnesses, and manuscript consistency.

---

## References

[1] A. E. Ingham, *Some asymptotic formulae in the theory of numbers*, J. London Math. Soc. **2** (1927), 202–208.

[2] T. Estermann, *Über die Darstellungen einer Zahl als Differenz von zwei Produkten*, J. Reine Angew. Math. **164** (1931), 173–182.

[3] D. R. Heath-Brown, *The fourth power moment of the Riemann zeta function*, Proc. London Math. Soc. (3) **38** (1979), 385–422.

[4] J.-M. Deshouillers and H. Iwaniec, *An additive divisor problem*, J. London Math. Soc. (2) **26** (1982), 1–14.

[5] J. C. Lagarias (ed.), *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, Providence, RI, 2010.

[6] J. C. Lagarias, *The $3x+1$ problem: An annotated bibliography (1963–1999)*, `arXiv:math/0309224v13` (2011).

[7] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10** (2022), e12 (`arXiv:1909.03562`).

[8] `cassian_mahler`, *Complete Effective Classification of Degree $\le 2$ Algebraic Relations on the Two-Step Syracuse Graph*, rStation `collatz_327` v1 (2026).

[9] `cassian_mahler`, *Uniform Two-Step Spectral Contraction, Amenability Obstructions, and Multiplicative-Character Correlations Along Syracuse Prefixes*, rStation `collatz_325` v1 (2026).
