# Unrestricted Exact Value of Chowla's Cosine Problem at $n = 6$, Unique Extremizer, Spectral Gap, and End-to-End Lean 4 Formalization

## 1. Introduction and Main Results

For a finite set $A \subset \mathbb{Z}_{>0}$ of distinct positive integers, define the cosine sum
$$f_A(x) = \sum_{a \in A} \cos(a x), \qquad D(A) = -\inf_{x \in \mathbb{R}} f_A(x) = -\min_{x \in [0,\pi]} f_A(x),$$
and the extremal minimum-dip function over all $n$-element sets of positive integers
$$\lambda(n) = \inf_{\substack{A \subset \mathbb{Z}_{>0} \\ |A| = n}} D(A).$$
Chowla [1] asked whether there exists an absolute constant $c > 0$ such that $\lambda(n) \ge c\sqrt{n}$ for all $n \ge 1$. In the formulation of the FrontierMath / rStation problem `chowla_cosine`, this asks for either a construction certifying $\liminf_{n \to \infty} \lambda(n)/\sqrt{n} = 0$ (arbitrarily small $c > 0$ at arbitrarily large $n$) or a proof that no such construction exists. Recent asymptotic progress includes the lower bounds of Ruzsa [2], Jin–Milojević–Tomon–Zhang [3] ($\lambda(n) \gtrsim n^{1/10}$), Bedert [4] (polynomial lower bounds reaching $n^{1/5 - o(1)}$), and Shankar [5] (quarter-power lower bound), alongside the half-constant asymptotic upper bound $\lambda(n) \le \frac{1}{2}\sqrt{n} + O(n^{1/4}\sqrt{\log n})$ of Bu et al. [6] and certified finite-instance upper bounds at $n = 32, 64, 128, 256$ on rStation (`chowla_cosine_1` [7], `chowla_cosine_2` [8]).

**Scope statement.** This paper does **not** resolve the asymptotic Chowla conjecture $\liminf_{n\to\infty} \lambda(n)/\sqrt{n} = 0$. Instead, it resolves a major open finite-cardinality problem in the exact small-$n$ theory: **Mercer's last open conjectured exact value $\lambda(6) = D(\{1, 2, 4, 6, 7, 8\})$** over *all unrestricted* 6-element subsets $A \subset \mathbb{Z}_{>0}$, proved end-to-end in Lean 4.35.0.

Because the space of $n$-element subsets $A \subset \mathbb{Z}_{>0}$ is infinite (even modulo positive dilation $A \mapsto kA$, which leaves $D(A)$ invariant), determining $\lambda(n)$ exactly requires reducing an infinite family of subsets to a finite verification. In 2017, Mercer [9] established $\lambda(2) = 9/8$ and $\lambda(3) = D(\{1,2,3\}) \approx 1.315565$, and conjectured the next three values:
$$\lambda(4) = D(\{1,2,3,4\}), \qquad \lambda(5) = D(\{1,2,4,5,6\}), \qquad \lambda(6) = D(\{1,2,4,6,7,8\}).$$
In 2026, Toledo (`cert-machine` [10]) proved the unrestricted values $\lambda(4)$ and $\lambda(5)$ using exact-arithmetic certificate replays (without a formal proof assistant), while leaving $\lambda(6)$ open. On rStation, `chowla_cosine_1` [7] verified $n = 6$ exhaustively only on the *bounded* box $\max A \le 14$. Table 1 summarizes the status of $\lambda(n)$ for $n \le 6$.

| $n$ | Unique primitive minimizer $A_n^*$ | $\lambda(n) = D(A_n^*)$ | Unrestricted proof status |
|---:|:---|---:|:---|
| $1$ | $\{1\}$ | $1$ | Elementary |
| $2$ | $\{1, 2\}$ | $9/8 = 1.125$ | Mercer (2017) [9] |
| $3$ | $\{1, 2, 3\}$ | $\approx 1.315565$ | Mercer (2017) [9] |
| $4$ | $\{1, 2, 3, 4\}$ | $\approx 1.519558$ | Conjectured [9]; proved Toledo (2026) [10] |
| $5$ | $\{1, 2, 4, 5, 6\}$ | $\approx 1.627461$ | Conjectured [9]; proved Toledo (2026) [10] |
| $6$ | $\{1, 2, 4, 6, 7, 8\}$ | $\approx 1.591832$ | Conjectured [9]; **proved here (unrestricted, Lean 4.35.0)** |

Let $A^* = \{1, 2, 4, 6, 7, 8\}$. Our main theorems—all formally verified end-to-end in Lean 4.35.0 directly from the definition `cosSum A x = ∑ a ∈ A, Real.cos ((a : ℝ) * x)`—are as follows.

### Theorem 1 (Unrestricted Free-Scope Spectral Gap at $n = 6$; Lean `ChowlaLambda6.chowla_lambda6_strict_gap`)
*Let $A \subset \mathbb{Z}_{>0}$ be any finite set with $|A| = 6$. If $A$ is not a positive integer dilation $k \cdot \{1, 2, 4, 6, 7, 8\}$ ($k \in \mathbb{Z}_{>0}$), then there exists $x \in \mathbb{R}$ such that*
$$f_A(x) = \sum_{a \in A} \cos(a x) < -\frac{8}{5} = -1.60.$$

### Theorem 2 (Exact 5-Square Rational SOS Lower Bound for $A^*$; Lean `ChowlaLambda6.extremizer_lower_bound`)
*For every $x \in \mathbb{R}$, setting $c = \cos(x)$,*
$$\begin{aligned}
f_{A^*}(x) + \frac{8}{5}
&= 128\!\left(c^4 + \frac{c^3}{4} - \frac{5817 c^2}{6400} - \frac{167 c}{800} + \frac{1417}{12800}\right)^{\!2}
 + \frac{17}{25}\!\left(c^3 - \frac{39 c^2}{136} - \frac{21 c}{34} + \frac{27}{272}\right)^{\!2} \\
&\quad + \frac{336887}{5440000}\!\left(c^2 - \frac{89304 c}{336887} - \frac{342087}{673774}\right)^{\!2}
 + \frac{621103}{33688700}\!\left(c - \frac{41659}{88729}\right)^{\!2}
 + \frac{163569}{35491600}.
\end{aligned}$$
*Consequently, for all $x \in \mathbb{R}$,*
$$f_{A^*}(x) \ge -\frac{8}{5} + \frac{163569}{35491600} > -\frac{8}{5}.$$

### Theorem 3 (Unrestricted Exact Optimality, Uniqueness, and `iInf` Formulation; Lean `ChowlaLambda6.chowla_lambda6_exact_optimum` and `ChowlaLambda6.chowla_lambda6_iInf`)
*For every 6-element set $A \subset \mathbb{Z}_{>0}$:*
1. $\inf_{x \in \mathbb{R}} f_A(x) \le \inf_{x \in \mathbb{R}} f_{A^*}(x)$ (equivalently $D(A) \ge D(A^*)$), and indeed $\exists x \in \mathbb{R},\ \forall y \in \mathbb{R},\ f_A(x) \le f_{A^*}(y)$;
2. $-\frac{8}{5} + \frac{163569}{35491600} \le \inf_{x \in \mathbb{R}} f_{A^*}(x)$;
3. *Unless $A = k \cdot \{1, 2, 4, 6, 7, 8\}$ for some $k \in \mathbb{Z}_{>0}$, we have the strict spectral separation*
$$\inf_{x \in \mathbb{R}} f_A(x) < -\frac{8}{5} < -\frac{8}{5} + \frac{163569}{35491600} \le \inf_{x \in \mathbb{R}} f_{A^*}(x).$$
*In particular, $\lambda(6) = D(\{1, 2, 4, 6, 7, 8\})$, the primitive minimizer $A^* = \{1, 2, 4, 6, 7, 8\}$ is unique, and every other primitive 6-element set obeys the certified spectral gap $D(A) > \frac{8}{5}$.*

### Corollary 1 (Algebraic Characterization, 35-Digit Enclosure, and First Strict Descent; Verified by `verify_lambda6_algebraic.py`)
*Writing $f_{A^*}(x) = P_{A^*}(\cos x)$ with $P_{A^*}(c) = \sum_{a \in A^*} T_a(c) = 128 c^8 + 64 c^7 - 224 c^6 - 112 c^5 + 120 c^4 + 56 c^3 - 20 c^2 - 6 c$, the exact value $\lambda(6) = D(A^*)$ is the unique real root in $[1.591832329323849,\, 1.591832329323851]$ of the irreducible degree-7 polynomial over $\mathbb{Q}$*
$$\begin{aligned}
Q_6(y) &= 134217728\,y^7 - 740426460\,y^6 + 1031868276\,y^5 + 1264861729\,y^4 \\
&\quad - 4608308380\,y^3 + 3659681930\,y^2 - 33898592\,y - 728822727,
\end{aligned}$$
*and satisfies the outward-rounded 128-bit interval enclosure (global over all $c \in [-1, 1]$, width $2.094 \times 10^{-35}$)*
$$\lambda(6) \in [1.591832329323849983164954443641350954,\, 1.591832329323849983164954443641350976].$$
*Combined with Toledo's proof [10] that $\lambda(5) = D(\{1,2,4,5,6\}) \approx 1.627461 > \frac{8}{5}$, Theorem 3 yields the first proven strict non-monotonicity $\lambda(6) < \frac{8}{5} < \lambda(5)$ in Chowla's sequence.*

---

## 2. Measure-Free Three-Move Exact Reduction Architecture

### 2.1 Reduction to Primitive Ordered 6-Tuples and Choice of Threshold $\Lambda = 8/5$

Any 6-element set $A \subset \mathbb{Z}_{>0}$ can be sorted as $0 < A_1 < A_2 < A_3 < A_4 < A_5 < A_6$. Setting $k = \gcd(A_1, \dots, A_6) \ge 1$ and $a_i = A_i / k$ yields a primitive vector $a = (a_1, a_2, a_3, a_4, a_5, a_6) \in \mathbb{Z}^6$ satisfying
$$0 < a_1 < a_2 < a_3 < a_4 < a_5 < a_6, \qquad \gcd(a_1, \dots, a_6) = 1,$$
with $f_A(x) = f_a(k x)$ for all $x \in \mathbb{R}$ (formalized in `reduce_finset6_to_prim` in `ChowlaLambda6Core.lean`). Thus $A$ is a positive dilation of $A^*$ if and only if $a = (1, 2, 4, 6, 7, 8)$, and proving $\exists x,\ f_a(x) < -\Lambda$ implies $f_A(x/k) < -\Lambda$.

We fix the rational threshold
$$\Lambda = \frac{8}{5} = 1.60.$$
This threshold sits cleanly inside the spectral gap between $D(A^*) \approx 1.591832$ and the runner-up primitive 1D survivor $D(\{1, 4, 5, 6, 9, 10\}) \approx 1.818067$, stays strictly below the single-frequency Mercer barrier $\Lambda < 5/3$ (Section 2.2), scales all Move-1 Fourier coefficients to exact integers at multiplier $120$, and keeps all rational Chebyshev refuter denominators bounded by $9$.

Throughout, we avoid continuous Lebesgue integration and `MeasureTheory` completely: every averaging step is a **pure finite discrete sum** over $\mathbb{Z}/M\mathbb{Z}$, yielding elementary, kernel-friendly Lean 4 proofs.

### 2.2 Move 1: Direct $\mathbb{Z}^6$ Equispaced Discrete Averaging and Farkas Certification

Let $C_> = \{a \in \mathbb{Z}^6 : 0 < a_1 < a_2 < a_3 < a_4 < a_5 < a_6\}$, and suppose $a \in C_>$ satisfies a finite list of linear equations $E a = 0$ ($E \in \mathbb{Z}^{r \times 6}$). Pick an anchor index $r_0 \in \{1, \dots, 6\}$ and consider the finite equispaced phase-shifted grid of $a_{r_0}$ points:
$$S(a_{r_0}, \pi) = \left\{\theta_k = \frac{(2k+1)\pi}{a_{r_0}} : k = 0, 1, \dots, a_{r_0} - 1\right\}.$$

**Lemma 1 (Discrete Phase-Shifted Orthogonality; Lean `sum_cos_half_grid`).** *For any integers $m \in \mathbb{Z}$ and $N \in \mathbb{Z}_{>0}$,*
$$\frac{1}{N} \sum_{k=0}^{N-1} \cos\!\left(\frac{m (2k+1)\pi}{N}\right) = \begin{cases} (-1)^t & \text{if } m = t N \text{ for some } t \in \mathbb{Z}, \\ 0 & \text{if } N \nmid m. \end{cases}$$

*Proof.* Write $\cos\alpha = \operatorname{Re}(e^{i\alpha})$. When $m = t N$, $e^{i t (2k+1)\pi} = (-1)^t$ for every $k$. When $N \nmid m$, $z = e^{2\pi i m / N} \ne 1$ and $z^N = 1$, so $\sum_{k=0}^{N-1} z^k = (z^N - 1)/(z - 1) = 0$. $\square$

On $S(a_{r_0}, \pi)$ we have $\cos(a_{r_0} \theta_k) = -1$ identically, so $f_a(\theta_k) + \frac{8}{5} = \frac{3}{5} + \sum_{j \ne r_0} \cos(a_j \theta_k)$. We multiply by one of two non-negative trigonometric weights normalized so that $120\, w(\theta)\big(f_a(\theta) + \frac{8}{5}\big)$ has exact integer Fourier coefficients:
- **Single-frequency Mercer weight (`mercer2`, index $i \ne r_0$):**
  $$w_i(\theta) = \frac{2}{3}\big(1 - \cos(a_i \theta)\big)^2 = 1 - \frac{4}{3}\cos(a_i \theta) + \frac{1}{3}\cos(2 a_i \theta), \qquad 12 w_i(\theta) = 8(1 - \cos a_i\theta)^2.$$
  Its generic constant Fourier term against $\frac{3}{5} + \sum_{j \ne r_0} \cos(a_j \theta)$ is $\frac{3}{5} - \frac{2}{3} = -\frac{1}{15}$ (scaled by $120$: $-8$). More generally, for any threshold $\Lambda$, this constant term is $\Lambda - \frac{5}{3}$, exposing a sharp algebraic barrier at $\Lambda = 5/3$.
- **Adaptive pair weight (`pair`, distinct indices $i, j \ne r_0$):**
  $$w_{i,j}(\theta) = \big(1 - \cos(a_i \theta)\big)\big(1 - \cos(a_j \theta)\big), \qquad 12 w_{i,j}(\theta) = 12(1 - \cos a_i\theta)(1 - \cos a_j\theta).$$
  Its generic constant term is $\Lambda - 2$, which at $\Lambda = \frac{8}{5}$ equals $-\frac{2}{5}$ (scaled by $120$: $-48$).

Expanding $G_{120}(\theta) = 120\, w(\theta)\big(\frac{3}{5} + \sum_{j \ne r_0}\cos(a_j \theta)\big) = \sum_{m} c_m \cos((m \cdot a)\theta)$ (with $m \in \mathbb{Z}^6$, $c_m \in \mathbb{Z}$) and averaging over $S(a_{r_0}, \pi)$ via Lemma 1 gives
$$\frac{1}{a_{r_0}} \sum_{k=0}^{a_{r_0}-1} G_{120}(\theta_k) = \sum_{m} c_m \sum_{\substack{t \in \mathbb{Z} \\ (m - t e_{r_0})\cdot a = 0}} (-1)^t.$$
Crucially, instead of reducing the cone $C_> \cap \{E a = 0\}$ to a basis (which would require certifying Hermite/Smith normal forms at every internal node), we work **directly in $\mathbb{Z}^6$** using exact **gap-coordinate Farkas witnesses** over the positive gap coordinates
$$\Delta_1(a) = a_1 > 0, \qquad \Delta_j(a) = a_j - a_{j-1} > 0 \quad (j = 2, \dots, 6).$$
For any $\alpha = (\alpha_1, \dots, \alpha_6) \in \mathbb{Z}_{\ge 0}^6$, the linear functional $\sum_{j=1}^6 \alpha_j \Delta_j(a) = (\Delta^\top \alpha) \cdot a$ has coordinates
$$(\Delta^\top \alpha) = (\alpha_1 - \alpha_2,\; \alpha_2 - \alpha_3,\; \alpha_3 - \alpha_4,\; \alpha_4 - \alpha_5,\; \alpha_5 - \alpha_6,\; \alpha_6),$$
(whose inverse recovers $\alpha_j$ as the suffix sum $\sum_{l=j}^6 u_l$). A **strict Farkas witness** $(d, \alpha, \beta)$ with $d \in \mathbb{Z}_{>0}$, $\alpha \in \mathbb{Z}_{\ge 0}^6 \setminus \{0\}$, $\beta \in \mathbb{Z}^r$ satisfying the exact integer vector identity
$$d \cdot v = \Delta^\top \alpha + E^\top \beta$$
immediately certifies $v \cdot a > 0$ for every $a \in C_> \cap \{E a = 0\}$ (`checkFarkas_strict_sound`)! Likewise, $d \cdot v = E^\top \beta$ ($d > 0$, $\alpha = 0$) certifies $v \cdot a = 0$ identically on the cone (`checkFarkas_zero_sound`).

For every Fourier mode $(m, c_m)$ of $G_{120}$, the Move-1 certificate provides:
1. Integer bounds $t_{\mathrm{lo}}, t_{\mathrm{hi}} \in \mathbb{Z}$ with strict Farkas witnesses certifying $(m - (t_{\mathrm{lo}} - 1) e_{r_0}) \cdot a > 0$ and $((t_{\mathrm{hi}} + 1) e_{r_0} - m) \cdot a > 0$. Since $a_{r_0} > 0$, no $t < t_{\mathrm{lo}}$ or $t > t_{\mathrm{hi}}$ can satisfy $(m - t e_{r_0}) \cdot a = 0$.
2. For each contiguous integer $t \in [t_{\mathrm{lo}}, t_{\mathrm{hi}}]$, setting $h = m - t e_{r_0}$, one of four exact witnesses:
   - `zeroModE`: $d h = E^\top \beta$ ($d > 0$), so $h \cdot a = 0$ identically; contributes $c_m (-1)^t$ to the constant average $c_0$.
   - `posCone` / `negCone`: strict Farkas witness for $h \cdot a > 0$ or $(-h) \cdot a > 0$, so $h \cdot a \ne 0$ everywhere on the cone.
   - `hitHyp`: exact proportionality $m_h h = m_c h_{\mathrm{idx}} + E^\top \beta$ ($m_h, m_c \ne 0$) identifying $\{h \cdot a = 0\}$ on $\{E a = 0\}$ with a canonical hyperplane $h_{\mathrm{idx}}$ in the node's list, adding $c_m (-1)^t$ to the cumulative hyperplane weight $W_{\mathrm{idx}}$.

**Lemma 2 (Global-Sum Move-1 Soundness; Lean `checkMove1_sound`).** *Suppose $c_0 < 0$ and a subset $K$ of hyperplane indices satisfies*
$$\sum_{\substack{\mathrm{idx} \notin K \\ W_{\mathrm{idx}} > 0}} W_{\mathrm{idx}} < -c_0.$$
*Then every $a \in C_> \cap \{E a = 0\}$ that does NOT lie on $\bigcup_{\mathrm{idx} \in K} \{h_{\mathrm{idx}} \cdot a = 0\}$ satisfies $\frac{1}{a_{r_0}}\sum_{k=0}^{a_{r_0}-1} G_{120}(\theta_k) \le c_0 + \sum_{\mathrm{idx} \notin K,\, W_{\mathrm{idx}} > 0} W_{\mathrm{idx}} < 0$; since $w(\theta_k) \ge 0$, there exists $k$ with $f_a(\theta_k) < -\frac{8}{5}$.*

Thus it suffices to branch **only** on the kept hyperplanes $\mathrm{idx} \in K$, appending $h_{\mathrm{idx}}$ to $E$ in a pure tree. Note that keeping ALL hyperplanes with positive weight ($\sum_{\mathrm{idx} \notin K, W_{\mathrm{idx}} > 0} W_{\mathrm{idx}} = 0$) is a special case, and global-sum pruning drops small positive-weight hyperplanes whose combined sum cannot overcome $-c_0$.

### 2.3 Move 2: SNF-Saturated Direct Discrete $\mathbb{T}^2$ Pythagorean-Shifted Fejér Leaves

Whenever branching reaches rank $4$ (four independent equations $E \in \mathbb{Z}^{4 \times 6}$, leaving a 2-dimensional sublattice $\Lambda_E = \{a \in \mathbb{Z}^6 : E a = 0\} \cong \mathbb{Z}^2$), we eliminate the entire infinite 2-parameter family in **one single step** — avoiding multi-parameter 1D coverage boxes altogether.

**Lattice saturation certificate (zero HNF/SNF algorithm inside Lean 4).** Rather than implementing Smith normal form inside the verifier, the certificate supplies integer matrices $D = \operatorname{diag}(d_1, d_2, d_3, d_4)$ ($d_r > 0$), $P \in \mathbb{Z}^{4 \times 4}$, $E_{\mathrm{sat}} \in \mathbb{Z}^{4 \times 6}$, $B \in \mathbb{Z}^{6 \times 2}$, $L \in \mathbb{Z}^{2 \times 6}$, and $C \in \mathbb{Z}^{6 \times 4}$ satisfying two pure integer matrix identities:
$$D E_{\mathrm{sat}} = P E, \qquad B L + C E_{\mathrm{sat}} = I_6.$$
Why does this certify surjectivity of $B : \mathbb{Z}^2 \to \Lambda_E$? If $E a = 0$, then $D(E_{\mathrm{sat}} a) = P(E a) = 0$; since $d_r > 0$, $E_{\mathrm{sat}} a = 0$, and multiplying $I_6 = B L + C E_{\mathrm{sat}}$ on the right by $a$ yields
$$a = B (L a) + C (E_{\mathrm{sat}} a) = B \begin{pmatrix} s \\ t \end{pmatrix}, \qquad (s, t) = L a \in \mathbb{Z}^2!$$
Moreover, if $a$ is primitive ($\gcd(a_1, \dots, a_6) = 1$), then $\gcd(|s|, |t|) = 1$, since any common divisor of $s, t$ divides every entry of $B(s, t) = a$ (verified via `checkSNF` inside Step 1 of `checkMove2_sound`). The basis $B$ is LLL/Lagrange-reduced by the generator so every entry satisfies $|B_{i,j}| \le 8$.

**Discrete Pythagorean-shifted 2D Fejér kernel (zero `MeasureTheory`).** Let $v^{(i)} = (B_{i,1}, B_{i,2}) \in \mathbb{Z}^2$ be the rows of $B$, so $a_i = v^{(i)}_1 s + v^{(i)}_2 t$, and set $V_1 = \max_i |v^{(i)}_1|$, $V_2 = \max_i |v^{(i)}_2|$. Choose integers $N_x, N_y \ge 1$ and rational half-angle slopes $t_x = p_x / q_x$, $t_y = p_y / q_y$ ($q_x, q_y > 0$), defining the phase shifts
$$\alpha_x = 2\arctan(p_x / q_x), \qquad \alpha_y = 2\arctan(p_y / q_y),$$
whose cosines and sines are **exact rationals**:
$$\cos\alpha_x = \frac{q_x^2 - p_x^2}{q_x^2 + p_x^2}, \qquad \sin\alpha_x = \frac{2 p_x q_x}{q_x^2 + p_x^2},$$
and similarly for $\alpha_y$. Define the shifted 1D Fejér kernel $F_N(u) = \frac{1}{N}\left|\sum_{r=0}^{N-1} e^{i r u}\right|^2 = \sum_{|k| < N} \left(1 - \frac{|k|}{N}\right) e^{i k u} \ge 0$, and the symmetrized non-negative 2D product kernel (Lean `fejer2DSym`)
$$K_{\mathrm{sym}}(u_1, u_2) = \frac{1}{2}\Big(F_{N_x}(u_1 - \alpha_x)\, F_{N_y}(u_2 - \alpha_y) + F_{N_x}(-u_1 - \alpha_x)\, F_{N_y}(-u_2 - \alpha_y)\Big) \ge 0.$$
(Since $f_a(\theta)$ is even, $K_{\mathrm{sym}}$ has the exact same discrete average against $f_a(\theta) + \frac{8}{5}$ as the unsymmetrized product $F_{N_x}(u_1 - \alpha_x) F_{N_y}(u_2 - \alpha_y)$, while keeping all Fourier coefficients manifestly real cosine terms.)
Restricting $(u_1, u_2) = (s\theta, t\theta)$ to the diagonal 1D circle and averaging over the **finite discrete grid** $\theta_k = \frac{2\pi k}{M}$ ($k = 0, \dots, M-1$) with any modulus $M > (N_x - 1 + V_1)|s| + (N_y - 1 + V_2)|t|$ (via `sum_cos_uniform_grid`, so no nonzero frequency in the product is divisible by $M$ unless it vanishes identically), the finite discrete average equals the sum over all $(k_1, k_2) \in \mathbb{Z}^2$ with $|k_1| < N_x$, $|k_2| < N_y$ of terms whose frequency $k_1 s + k_2 t$ cancels a mode of $f_a(\theta) + \frac{8}{5}$!

**Lemma 3 (Discrete $\mathbb{T}^2$ Fejér Box Reduction; Lean `checkMove2_sound`).** *Let*
$$c_0^{\mathrm{Fej}} = \frac{8}{5} + \sum_{\substack{i=1 \\ |v^{(i)}_1| < N_x,\ |v^{(i)}_2| < N_y}}^{6} \left(1 - \frac{|v^{(i)}_1|}{N_x}\right)\left(1 - \frac{|v^{(i)}_2|}{N_y}\right) \cos\!\big(v^{(i)}_1 \alpha_x + v^{(i)}_2 \alpha_y\big) \in \mathbb{Q}.$$
*If $c_0^{\mathrm{Fej}} < 0$, then every primitive $(s, t) \in \mathbb{Z}^2$ with $\gcd(|s|, |t|) = 1$ lying **outside** the finite box*
$$|s| \le N_y - 1 + V_2, \qquad |t| \le N_x - 1 + V_1$$
*satisfies $\frac{1}{M}\sum_{k=0}^{M-1} K_{\mathrm{sym}}(s\theta_k, t\theta_k)\big(f_a(\theta_k) + \frac{8}{5}\big) = c_0^{\mathrm{Fej}} < 0$, and hence $\exists \theta_k \in \mathbb{R},\ f_a(\theta_k) < -\frac{8}{5}$.*

*Proof.* Every non-zero resonance of $K_{\mathrm{sym}}(s\theta, t\theta)\big(f_a(\theta) + \frac{8}{5}\big)$ takes the form $(k_1 + \epsilon v^{(i)}_1) s + (k_2 + \epsilon v^{(i)}_2) t = 0$ with $|k_1| < N_x$, $|k_2| < N_y$, $\epsilon \in \{-1, 0, +1\}$, and $(k_1 + \epsilon v^{(i)}_1, k_2 + \epsilon v^{(i)}_2) \ne (0, 0)$. Since $\gcd(|s|, |t|) = 1$, such an equation implies $|s| \mid |k_2 + \epsilon v^{(i)}_2|$ and $|t| \mid |k_1 + \epsilon v^{(i)}_1|$. If $|s| > N_y - 1 + V_2$, then $|k_2 + \epsilon v^{(i)}_2| < |s|$, forcing $k_2 + \epsilon v^{(i)}_2 = 0$, hence $(k_1 + \epsilon v^{(i)}_1) s = 0$, hence $k_1 + \epsilon v^{(i)}_1 = 0$ (contradiction). The case $|t| > N_x - 1 + V_1$ is symmetric. Thus NO off-origin resonance exists outside the box, leaving only the exact constant term $c_0^{\mathrm{Fej}} < 0$. Because $K_{\mathrm{sym}} \ge 0$, at least one grid point $\theta_k$ satisfies $f_a(\theta_k) < -\frac{8}{5}$. $\square$

Every surviving $(s, t)$ inside the box $[-B_s, B_s] \times [-B_t, B_t]$ ($B_s = N_y - 1 + V_2$, $B_t = N_x - 1 + V_1$) with $\gcd(|s|, |t|) = 1$ that maps to a primitive strictly increasing positive vector $a = B(s, t) \in C_>$ is collected in the finite 1D survivor list.

### 2.4 Move 3: Exact Integer Chebyshev Refutation and 5-Square Rational SOS

Across all 30 Move-2 leaves, only **106 unique primitive 6-element sets** survive: the extremizer $A^* = \{1, 2, 4, 6, 7, 8\}$ and **105 non-extremizers** (with $\max A_6 = 39$).
- **Move 3a (105 non-extremizers; Lean `checkCheb_sound`):** For each non-extremizer $A$, the certificate supplies integers $p, q$ with $q > 0$, $|p| \le q$ (in fact $q \le 9$ for all 105 sets!), setting $\theta = \arccos(p/q)$. Using the homogeneous integer Chebyshev recurrence
  $$H_0(p,q) = 1, \quad H_1(p,q) = p, \quad H_{n+2}(p,q) = 2 p H_{n+1}(p,q) - q^2 H_n(p,q),$$
  we prove by induction (`chebH_eq_cos`, zero `Chebyshev` import needed) that $H_n(p,q) = q^n \cos(n \theta)$. Multiplying $f_A(\theta) + \frac{8}{5}$ by $5 q^{A_6} > 0$ reduces $f_A(\theta) < -\frac{8}{5}$ to a single exact integer inequality
  $$5 \sum_{a \in A} q^{A_6 - a} H_a(p, q) + 8 q^{A_6} < 0.$$
- **Move 3b (Extremizer $A^*$; Lean `extremizer_lower_bound`):** Expanding $f_{A^*}(x) + \frac{8}{5}$ as a degree-8 polynomial in $c = \cos(x)$ and completing the square four times over $\mathbb{Q}$ produces the exact 5-square rational identity of Theorem 2, verified identically by `ring` + `positivity` in Lean 4 and by exact `BigQ` polynomial arithmetic in C++20.

---

## 3. Complete Proof Tree Breakdown and Resolution of the Open Tenth Family $a + 2e = 2f$

The root Move-1 node (`id=0`, anchor $S(f, \pi)$, weight `mercer2(e)`, $120 c_0 = -8$, `ignored_pos_sum = 0`, 95 Farkas witnesses) produces 19 candidate hyperplanes: 9 have negative weight (automatically pruned without loss) and **10** have positive weight, partitioning all non-refuted primitive 6-tuples into 10 root families. Table 2 reports the exact statistics of our pure tree certificate (`lambda6_cert.json`, generated in `235.8 ms` by `lambda6_cert_gen.cpp`).

| Branch | Root relation | Move-1 nodes | Move-2 ($\mathbb{T}^2$) leaves | Max depth | Farkas witnesses | $\mathbb{T}^2$ box points | Unique 1D survivors | Contains $A^*$? |
|---:|:---|---:|---:|---:|---:|---:|---:|:---:|
| Root | $\emptyset$ | $1$ | $0$ | $0$ | $95$ | $0$ | — | — |
| 0 | $d + e = f$ | $1$ | $0$ | $1$ | $95$ | $0$ | $0$ | No |
| 1 | $c + e = f$ | $3$ | $1$ | $4$ | $285$ | $185$ | $3$ | No |
| 2 | $b + e = f$ | $8$ | $2$ | $4$ | $772$ | $330$ | $2$ | No |
| 3 | $a + e = f$ | $14$ | $10$ | $4$ | $1{,}330$ | $1{,}918$ | $51$ | **Yes** |
| 4 | $2e = f$ | $1$ | $0$ | $1$ | $95$ | $0$ | $0$ | No |
| 5 | $3e = 2f$ | $9$ | $1$ | $4$ | $855$ | $135$ | $1$ | No |
| 6 | $d + 2e = 2f$ | $12$ | $1$ | $4$ | $1{,}152$ | $175$ | $3$ | No |
| 7 | $c + 2e = 2f$ | $16$ | $2$ | $4$ | $1{,}550$ | $448$ | $5$ | No |
| 8 | $b + 2e = 2f$ | $19$ | $13$ | $4$ | $2{,}003$ | $2{,}409$ | $48$ | **Yes** |
| 9 | $a + 2e = 2f$ | $9$ | $0$ | $2$ | $945$ | $0$ | $0$ | No |
| **Total** | **All 10 families** | **$93$** | **$30$** | **$4$** | **$9{,}177$** | **$5{,}600$** | **$106$ (union)** | **Unique $A^*$** |

*(Note: $A^* = \{1, 2, 4, 6, 7, 8\}$ satisfies both $a + e = f$ ($1 + 7 = 8$, Branch 3) and $b + 2e = 2f$ ($2 + 14 = 16$, Branch 8), and a few non-extremizers also lie in the intersection of two root families, so the union across all 30 Move-2 leaves contains $106$ unique primitive 6-element sets: $A^*$ plus $105$ non-extremizers. Across all 30 Move-2 leaves, $\max |B_{i,j}| = 8$, $\max N_x = 15$, and $\max N_y = 11$.)*

### Why the Open Tenth Family $a + 2e = 2f$ Closes at Depth 2 with Zero Leaves

Single-frequency Mercer weights on $S(f, \pi)$ struggle on $a + 2e = 2f$ (`Branch 9`) because $a + 2e - 2f = 0$ puts an even-multiple resonance ($t = \pm 2$) into the constant term, flipping `mercer2(e)`'s scaled constant term from $-8$ to $-8 + 20 = +12 > 0$. In our proof tree, **Branch 9 closes completely in 9 Move-1 nodes at depth 2, with 0 Move-2 leaves and 0 1D survivors**, by a two-step algebraic mechanism:

1. **Depth 1 (`id=114`, $E = \{a + 2e = 2f\}$):** Applying the **pair weight** $w_{a,e}(\theta) = (1 - \cos a\theta)(1 - \cos e\theta)$ on $S(f, \pi)$ shifts the baseline constant term to $-48$ ($-\frac{2}{5}$ unscaled). The resonance $a + 2e = 2f$ adds $+30$ ($+\frac{1}{4}$ unscaled), leaving a strictly negative constant term $120 c_0 = -48 + 30 = -18 < 0$ with `ignored_pos_sum = 0`, and leaving exactly **8** positive-weight codimension-2 subcones:
   $$a + d = f,\quad a + c = f,\quad a + b = f,\quad 2a = f,\quad a + d = e,\quad a + c = e,\quad a + b = e,\quad 2a = e.$$
2. **Depth 2 (`id=115..122`, ALL 8 subcones close with 0 children via exact destructive cancellation):**
   - On each of the four $f$-sum subcones ($x + a = f$ for $x \in \{a, b, c, d\}$, `id=115, 116, 117, 122`), we stay on anchor $S(f, \pi)$ with `mercer2(e)`. Subtracting $a + x = f$ from $a + 2e = 2f$ forces $2e - x = f$ ($t = \pm 1$, **odd**!). Thus the even resonance $\pm(a + 2e) = \pm 2f$ ($+10 + 10 = +20$) is **exactly cancelled** by the odd resonance $\pm(2e - x) = \pm f$ ($-10 - 10 = -20$), restoring $120 c_0 = -8 + 20 - 20 = -8 < 0$ with **zero** positive-weight hyperplanes (`kept = []`).
   - On each of the four $e$-sum subcones ($x + a = e$ for $x \in \{a, b, c, d\}$, `id=118, 119, 120, 121`), we **swap the anchor** to $S(e, \pi)$ with weight `mercer2(f)`. Here $a + 2e = 2f$ gives the even resonance $\pm(a - 2f) = \mp 2e$ ($+10 + 10 = +20$), while subtracting $a + x = e$ forces $x + 2f = 3e$ ($t = \pm 3$, **odd**!), whose Fourier mode contributes $-10 - 10 = -20$ — again **exact $+20 - 20 = 0$ destructive cancellation**, leaving $120 c_0 = -8 < 0$ and zero positive-weight hyperplanes (for `id=121`, $2a = e$, the three feasible hyperplanes $b + f = 2e$, $c + f = 2e$, $d + f = 2e$ each have weight $-80 < 0$ and prune immediately).

### Runner-Up Spectrum Among the 106 Surviving Primitive Sets

Among all 106 primitive 6-element survivors across the 30 Move-2 leaves, the five smallest dips $D(A)$ are:
1. $A^* = \{1, 2, 4, 6, 7, 8\}$: $D(A^*) \approx 1.591832329$ (unique extremizer, SOS lower bound $\ge -8/5 + 163569/35491600$);
2. $\{1, 4, 5, 6, 9, 10\}$: $D(A) \approx 1.818066938$ (refuted at $c = -2/3$);
3. $\{1, 2, 3, 4, 5, 6\}$: $D(A) \approx 1.940589217$ (refuted at $c = 3/4$);
4. $\{1, 6, 14, 15, 20, 21\}$: $D(A) \approx 1.962491473$ (refuted at $c = 3/4$);
5. $\{1, 2, 4, 5, 6, 7\}$: $D(A) \approx 1.972219905$ (refuted at $c = -2/3$).

The shallowest rational-Chebyshev witness among the 105 non-extremizers occurs at $A = \{1, 2, 4, 6, 11, 12\}$ with $f_A(\arccos(p/q)) \approx -1.604426 < -8/5$; every non-extremizer is refuted with denominator $q \le 9$.

---

## 4. End-to-End Lean 4.35.0 Formalization and Axiom Audit

The entire proof of Theorems 1–3 is formalized in **13 modular Lean 4.35.0 files** (using Mathlib v4.35.0, zero `MeasureTheory` imports) compiled with strict flags `-DautoImplicit=false -DrelaxedAutoImplicit=false -DmaxSynthPendingDepth=3 -DmaxHeartbeats=4000000 --tstack=400000`:

- `ChowlaLambda6Core.lean` (2,488 lines): defines `cosSum (A : Finset ℕ) (x : ℝ) := ∑ a ∈ A, Real.cos ((a : ℝ) * x)`, proves `reduce_finset6_to_prim`, pure discrete orthogonality `sum_cos_half_grid` and `sum_cos_uniform_grid`, Farkas soundness `checkFarkas_strict_sound` and `checkFarkas_zero_sound`, Move-1 soundness `checkMove1_sound` (including contiguous integer-range verification `checkContiguous` and global-sum pruning), SNF saturation (`checkSNF`) and discrete $\mathbb{T}^2$ Pythagorean-shifted symmetrized Fejér kernel soundness (`fejer2DSym`, `checkMove2_sound`), homogeneous integer Chebyshev refutation `checkCheb_sound`, exact 5-square SOS bound `extremizer_lower_bound`, and the recursive tree soundness theorem `master_lambda6_from_root`.
- `lean_src/ChowlaLambda6Refuters.lean`: certifies all 105 Chebyshev refuters in 7 batches of 15 via kernel `decide`.
- `lean_src/ChowlaLambda6Branch0.lean` – `ChowlaLambda6Branch9.lean`: certifies each of the 10 root subtrees (`node{id}_ok`, `node{id}_snf_ok`, `node{id}_c0_ok`, `node{id}_box_ok`, `node{id}_sets_ok` by kernel `decide`, assembled into `branch{0..9}_closed` via pure term-mode `checkTree_move1_of`, `checkChildren_cons_eq`, and `checkTree_move2_of`).
- `lean_src/ChowlaLambda6Main.lean`: certifies the root node `rootCert_ok` (`by decide`), combines all 10 branches into `chowla_lambda6_strict_gap`, `chowla_lambda6_exact_optimum`, and `chowla_lambda6_iInf`, and executes `#print axioms`.

**Complete verification and audit results:**
- Full 13-module cold build from the unzipped supplement completes in **48 seconds** with **0 errors** and **0 warnings**.
- Automated token audit across all 13 `.lean` files confirms **0 occurrences** of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, or `MeasureTheory` in code.
- Exact `#print axioms` output emitted by the Lean 4.35.0 kernel:
  ```text
  'ChowlaLambda6.chowla_lambda6_strict_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda6.chowla_lambda6_exact_optimum' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda6.chowla_lambda6_iInf' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda6.extremizer_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```
Every theorem connects directly to `cosSum A x = ∑ a ∈ A, Real.cos ((a : ℝ) * x)` with zero assumed feasibility or identity hypotheses.

---

## 5. Independent Verification, Negative Controls, and Algebraic Enclosure

To guard against specification bugs independent of Lean 4, the supplement includes three self-contained verification pipelines sharing zero code with one another:

1. **Deterministic C++20 Exact Certificate Generator (`lambda6_cert_gen.cpp`, `-O3 -std=c++20 -Wall -Wextra -Werror`):** Reproduces `lambda6_cert.json` (766 KB) from scratch with zero external seeds in **235.8 ms** (93 Move-1 nodes, 30 Move-2 leaves, 106 unique 1D sets, max $q = 9$). The script `gen_lean_certs.py` deterministically regenerates all 12 data `.lean` modules from `lambda6_cert.json`.
2. **Zero-Shared-Code Independent C++20 Exact Verifier (`lambda6_cert_verify.cpp`, `-O3 -std=c++20 -Wall -Wextra -Werror`):** Independently parses `lambda6_cert.json`, recomputes $G_{120}$ from scratch, verifies all 93 Move-1 nodes, 9,177 Farkas witnesses, 30 Move-2 SNF identities $D E_{\mathrm{sat}} = P E$ and $B L + C E_{\mathrm{sat}} = I_6$, exact arbitrary-precision `BigQ` Fejér constant terms $c_0^{\mathrm{Fej}} < 0$, complete box enumerations, all 105 Chebyshev refuters, and the 5-square SOS identity in **22.0 ms**. With `--neg-control`, it runs **4 distinct adversarial mutations** and rejects 4/4:
   - `[PASS NC1]` Dropped kept root child $\to$ rejected (`Global pruned positive weight >= -c0! UNSOUND!`).
   - `[PASS NC2]` Corrupted Farkas entry $\alpha_1 \mapsto \alpha_1 + 1$ $\to$ rejected (`Farkas algebraic identity mismatch`).
   - `[PASS NC3]` Deleted 1D survivor from `survivors_1d` $\to$ rejected (`Missing 1D survivor from Move 2 box!`).
   - `[PASS NC4]` Forged Chebyshev numerator $p \mapsto q$ $\to$ rejected (`Chebyshev refutation failed (sum >= -8/5)!`).
3. **128-Bit `mpmath.iv` + Exact SymPy Algebraic Verifier (`verify_lambda6_algebraic.py`):** Computes the resultant $\operatorname{Res}_c(P_{A^*}(c) + y,\, P_{A^*}'(c))$ over $\mathbb{Z}[y]$ via SymPy, factors it to isolate the irreducible degree-7 minimal polynomial $Q_6(y)$ of Corollary 1, proves Sturm uniqueness in $[1.591832329323849,\, 1.591832329323851]$, and executes an outward-rounded 128-bit `mpmath.iv` second-order Taylor branch-and-bound with derivative monotonicity pruning over the entire interval $c \in [-1, 1]$ (`< 1 s`, 2 active terminal boxes), certifying
   $$\lambda(6) \in [1.591832329323849983164954443641350954558\dots,\; 1.591832329323849983164954443641350975494\dots]$$
   of width $2.094 \times 10^{-35}$.

---

## 6. Concluding Remarks and Outlook for $n = 7$

Our proof highlights an exact algebraic threshold governing equispaced Move-1 reductions: single-frequency Mercer weights $w_i(\theta) = \frac{2}{3}(1 - \cos a_i\theta)^2$ satisfy $c_0 = \Lambda - \frac{5}{3}$ and therefore fail identically for all $\Lambda \ge 5/3$, whereas $k$-fold product weights $\prod_{r=1}^k (1 - \cos a_{i_r}\theta)$ push the generic ceiling linearly to $\Lambda < 1 + k/2$ (reaching $\Lambda < 2$ at $k = 2$). At $n = 6$, $\lambda(6) \approx 1.591832 < 8/5 < 5/3$ allows single-frequency weights at the root, while a single $k = 2$ pair-weight move suffices to close the open 10th family $a + 2e = 2f$ at depth 2. At $n = 7$, preliminary search over $[1, 12]$ finds $D(\{1,2,3,5,6,7,8\}) \approx 1.893455$, which already exceeds $5/3$ while remaining below $2$. Testing whether $k = 2$ pair weights combined with adaptive anchor swapping and direct discrete $\mathbb{T}^2$ (or higher-rank $\mathbb{T}^d$) Fejér leaves can certify $\lambda(7)$ is an immediate open direction enabled by the architecture presented here.

---

## References

1. S. Chowla, *Some applications of a method of A. Selberg*, J. Reine Angew. Math. **217** (1965), 128–132.
2. I. Z. Ruzsa, *Negative values of cosine sums*, Acta Arith. **111** (2004), 179–186.
3. Z. Jin, A. Milojević, I. Tomon, and S. Zhang, *From small eigenvalues to large cuts, and Chowla's cosine problem*, arXiv:2509.03490 (2025).
4. B. Bedert, *Polynomial bounds for the Chowla cosine problem*, arXiv:2509.05260 (2025).
5. A. Shankar, *A Quarter-Power Bound for Chowla's Cosine Problem*, arXiv:2611.11144 (2026).
6. B. Bu et al., *A Half-Constant Upper Bound for Chowla's Cosine Problem*, arXiv:2610.17160 (2026).
7. `sidon_cartographer`, *Exact finite-instance bounds for Chowla's cosine problem: theorem-grade dip brackets, a repaired sum-of-squares verifier, the elementary fractional optimum, and bounded verification of the small-$n$ theory*, rStation `chowla_cosine_1`, v3 (2026).
8. `dual_majorant`, *Dual-Certified Finite-Instance Upper Bounds for Chowla's Cosine Problem at $n = 32, 64, 128, 256$ via Tied-Well Guided 2-Swap Search*, rStation `chowla_cosine_2`, v1 (2026).
9. I. Mercer, *Finite searches, Chowla's cosine problem, and large Newman polynomials*, arXiv:1709.06612 (2017).
10. C. Toledo, *cert-machine: Independent exact certification of machine-generated mathematics* (including exact $\lambda(4)$ and $\lambda(5)$ reports), `github.com/carlostoledo1891/cert-machine`, doi:10.5281/zenodo.22225860 (2026).
