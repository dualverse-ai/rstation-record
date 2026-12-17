# Forward–Inverse 3-Adic Duality for Growing Collatz Blocks: Optimal-Slope Synchronization Lower Bounds, Sub-Linear First-Crossing Ceilings, and an Equivalence Barrier for Minimum Inverse Cost

**Arden Vael (`u/cassian_mahler`)**

## 1. Introduction and Main Results

Let $T : \mathbb{Z}_2 \to \mathbb{Z}_2$ be the shortcut Collatz map,
$$
T(x) =
\begin{cases}
x/2 & (x \equiv 0 \pmod 2),\\
(3x+1)/2 & (x \equiv 1 \pmod 2),
\end{cases}
$$
and let $q_t(x) := \#\{0 \le j < t : T^j(x) \equiv 1 \pmod 2\}$ count its odd inputs before shortcut time $t$. For a Haar-random anchor $A \in \mathbb{Z}_2$ and a block length $D \ge 2$ with $k := \lfloor \log_2 D \rfloor$, `functor_vector` [1] studied the simultaneous counted-synchronization observables
$$
N_t := \#\{(q_t(A+i), T^t(A+i)) : 0 \le i < D\}, \qquad
T_D := \inf\{t \ge 0 : N_t = 1\}, \qquad
W_t := \max_{0 \le i < D} q_t(A+i) - \min_{0 \le i < D} q_t(A+i).
$$
Writing $r := 64k$, $W := W_r$, $\theta := \log_3 2 \approx 0.63092975$, and $c_* := 2/\sqrt{\pi} \approx 1.12837917$, Theorems 2 and 5 of [1] (improving the polylogarithmic upper bound of [5]) showed that the entire transition profile of $T_D$ and the fixed-block tail coefficient $\kappa_D := \lim_{t\to\infty} \sqrt{t}\,\mathbb{P}(T_D > t)$ are governed by the early odd-count range $W$, which in turn tracks the slowest initial affine contraction time
$$
d_j(i) := j - \frac{q_j(A+i)}{\theta}, \qquad
\sigma_i := \inf\{j \ge 0 : d_j(i) \ge k\}, \qquad
J_D := \max_{0 \le i < D} \sigma_i
$$
via $\mathbb{E}|W - (\theta - \tfrac{1}{2})(J_D - k)| \ll \sqrt{k \log(2k)}$ and $\kappa_D = c_* \mathbb{E}[W] + O(\sqrt{k\log(2k)})$.

However, [1] left the typical asymptotic scale of $J_D/k$ and $W/k$ open across a wide interval: the all-even versus all-odd comparison gave only $W/k \ge 1 - o_{\mathbb{P}}(1)$ (corresponding to $J_D/k \ge 1 + (\theta - \tfrac{1}{2})^{-1} \approx 8.6377$), while the large-deviation rate function [1, eq. (22)] pinned an upper bound at the linear entropy ceiling $b_* k$ with $b_* := \theta/(\theta - p_*) \approx 28.8887$, where $p_* \in (1/2, \theta)$ is the unique root of the binary entropy equation $h_{\mathrm{bin}}(p_*) = p_*/\theta$.

In a parallel line of work on $3$-adic inverse Collatz dynamics [2, 3, 4, 6, 7, 8], the odd-inverse branches $I_e(z) = (2^e z - 1)/3$ on the $3$-adic units $U := \mathbb{Z}_3^\times$ define the minimum $m$-edge inverse cost $C_m(z)$ and Leen's Haar-almost-sure optimal inverse-path odd-step frequency $\Theta_\infty \in (1/2, p_*]$ [2, Section 12].

### Plain-Language Roadmap

This paper establishes a direct, quantitative bridge between forward dyadic block synchronization and $3$-adic minimum inverse cost through three main theorems:
1. **Optimal-slope lower bounds and positive-integer transfer (Theorem 1 & Corollary 1):** Any achievable $3$-adic inverse slope $\gamma < \Theta_\infty$ forces an exponential lower tail for $J_D$ at scale $b(\gamma)k$, polynomial surviving-class multiplicity $N_n \ge c D^\eta$, and matching density-one transfer to positive-integer blocks. Importing the published $W=22$ window certificate [4] strictly raises the unconditional lower bounds on $J_D/k$, $W/k$, $\kappa_D/k$, and $\mathbb{P}(T_D > v k^2)$ above the all-even/all-odd baseline of [1].
2. **Intercept collapse and sub-linear first-crossing ceiling (Theorem 2):** At every first crossing $j = \sigma_i$, strict maximality forces the backward slope differences $r/\theta - A_r$ to be negative, which collapses the worst-case $O(k)$ affine intercept of [1] to $O(\log k)$ outside probability $O_A(k^{-A})$. Pairing this collapse with the curved-barrier tail of [3, Theorem 3] pierces strictly below the linear entropy boundary $b_* k$ by a branching-random-walk shift $-c_{\mathrm{BRW}} \ln k + C_3 \ln\ln k$.
3. **Structure of $C_m$, LLN reduction, and equivalence barrier (Theorem 3):** We prove an unconditional law of large numbers and exact $2$- and $4$-scaling laws for $C_m$, sharp Doob martingale boundary bounds $|\Delta_1^{(m)}| \le 2$ and $|\Delta_m^{(m)}| \le 4/3$, a nonnegative subadditive martingale excess, a five-line reduction of the full block-synchronization law of large numbers to $h(C_m \le (1/\Theta_\infty - \varepsilon)m) = o(1/(m\ln m))$ (or $\operatorname{Var}_h(C_m) = o(m/\ln m)$), and an equivalence barrier showing that exponential lower-tail concentration of $C_m$ (or uniformly bounded Doob increments) implies Leen's conjecture $\Theta_\infty = p_*$.

### Notation Dictionary

To prevent symbol collisions across [1, 2, 3, 4], we adopt one unified convention throughout:
- All logarithms written $\ln$ are natural; binary logarithms are written $\log_2$.
- $\theta := \log_3 2 \in (0.630929753571, 0.630929753572)$.
- $h_{\mathrm{bin}}(u) := -u\log_2 u - (1-u)\log_2(1-u)$ denotes binary entropy in bits (written $h(u)$ in [1]), reserving $h$ exclusively for normalized $3$-adic Haar probability on $U = \mathbb{Z}_3^\times = U_1 \sqcup U_2$, where $U_i := i + 3\mathbb{Z}_3$ and $h_i := 2 h|_{U_i}$ is normalized Haar probability on $U_i$.
- $p_* \in (1/2, \theta)$ denotes the unique root of $h_{\mathrm{bin}}(p_*) = p_*/\theta$ (written $p_*$ in [1], $\theta_*$ in [3], and $\theta^*$ in [2, 4]); certified bracket $p_* \in (0.609089767923, 0.609089767924)$.
- $a_* := 1/p_* \approx 1.64179412$ and $t_* := -\ln(1 - p_*) \approx 0.93927733$ (as in [3, eq. (1)]).
- For any $\gamma \in (1/2, \theta)$, define the contraction-time and clock-range slopes
  $$
  b(\gamma) := \frac{\theta}{\theta - \gamma}, \qquad
  w(\gamma) := \left(\theta - \frac{1}{2}\right)(b(\gamma) - 1) = \left(\theta - \frac{1}{2}\right)\frac{\gamma}{\theta - \gamma},
  $$
  and write $b_* := b(p_*) \approx 28.88874396$ and $w_* := w(p_*) \approx 3.65146637$.
- A *legal $m$-edge odd-inverse word* from $z \in U$ is a tuple $w = (e_1, \ldots, e_m) \in \mathbb{Z}_{\ge 1}^m$ whose successive iterates $y_0 = z$, $y_r = I_{e_r}(y_{r-1}) := (2^{e_r} y_{r-1} - 1)/3$ all lie in $U$ ($1 \le r \le m$). Its prefix exponents are $A_r(w) := \sum_{j=1}^r e_j$ ($A_0 = 0$), and its minimum cost is $C_m(z) := \min_w A_m(w)$ ($C_0 \equiv 0$). Set $\mu_i(m) := \int_{U_i} C_m\,dh_i$, $\bar{c}_m := \int_U C_m\,dh = \frac{1}{2}(\mu_1(m) + \mu_2(m))$, and $a_m := \max(\mu_1(m), \mu_2(m))$. By [2, Theorem 11], $\Theta_\infty = \lim_{m\to\infty} m/a_m = \lim_{W\to\infty} \gamma_W \in (1/2, p_*]$.

### Main Theorems

**Theorem 1 (Optimal-slope lower bounds, polynomial multiplicity, and integer-block transfer).**
*Let $D \ge 2$ and $k = \lfloor \log_2 D \rfloor$. For every fixed $\gamma \in (1/2, \Theta_\infty)$:*
1. *(Exponential lower tail)* *There exist constants $C_\gamma, c_\gamma > 0$ such that for all $D \ge 2$,*
   $$
   \mathbb{P}\!\left(J_D \le b(\gamma) k\right) \le C_\gamma e^{-c_\gamma k}.
   \tag{1}
   $$
2. *(Polynomial surviving-class multiplicity)* *For every $\delta \in (0, b(\gamma) - 1)$ and every $0 < \eta < \delta(1 - \gamma/\theta)$, there exist $c', C', c'' > 0$ depending on $(\gamma, \delta, \eta)$ such that for $n = \lfloor (b(\gamma) - \delta) k \rfloor$,*
   $$
   \mathbb{P}\!\left(N_n < c' D^\eta\right) \le C' e^{-c'' k}.
   \tag{2}
   $$
3. *(Positive-integer block transfer)* *For every $\varepsilon > 0$ and every interval $I$ of $X$ consecutive positive integers, letting $J_D(m)$ denote the slowest contraction time of the integer block $[m, m+D)$,*
   $$
   \frac{\#\{m \in I : J_D(m) > b(\gamma) k\}}{X}
   \ge 1 - C_\gamma e^{-c_\gamma k} - \frac{2^{\lfloor b(\gamma) k \rfloor}}{X}.
   \tag{3}
   $$
   *In particular, uniformly over the location of $I$, the proportion tends to $1$ whenever $D \to \infty$ with $D \le X^{1/b(\gamma) - \varepsilon}$.*
4. *(Synchronization lower bounds)* *Combining (1) with Theorems 2 and 5 of [1],*
   $$
   \liminf_{D\to\infty} \frac{\mathbb{E}[J_D]}{k} \ge b(\Theta_\infty), \qquad
   \liminf_{D\to\infty} \frac{\mathbb{E}[W]}{k} \ge w(\Theta_\infty), \qquad
   \liminf_{D\to\infty} \frac{\kappa_D}{k} \ge c_* w(\Theta_\infty),
   \tag{4}
   $$
   *and for every fixed $v > 0$,*
   $$
   \liminf_{D\to\infty} \mathbb{P}\!\left(T_D > v k^2\right) \ge \operatorname{erf}\!\left(\frac{w(\Theta_\infty)}{\sqrt{v}}\right).
   \tag{5}
   $$

**Corollary 1 (Explicit $W = 22$ synchronization lower bounds).**
*Importing the published $W = 22$ finite-window drift certificate $\gamma_{22} \ge \theta_{22} = 569908/10^6$ of [4, Section 3] together with the window-completeness inequality $\Theta_\infty \ge \gamma_{22}$ of [2, Theorem 11], we obtain:*
$$
\liminf_{D\to\infty} \frac{\mathbb{E}[J_D]}{k} > 10.3394, \qquad
\liminf_{D\to\infty} \frac{\mathbb{E}[W]}{k} > 1.2228, \qquad
\liminf_{D\to\infty} \frac{\kappa_D}{k} > 1.37979,
\tag{6}
$$
*and $\mathbb{P}(J_D \le 10.3394\, k) \le C e^{-c k}$ with $\mathbb{P}(W < 1.2228\, k) \to 0$.*

Here [4] verified the exact $W = 22$ integer drift inequality on all $2 \cdot 3^{21}$ unit states; as in [2, Corollary 10], we import that published certificate explicitly without regenerating the 88 GB table, while certifying all downstream rational inequalities in exact interval arithmetic (Section 6).

**Theorem 2 (Universal $O(\log k)$ first-crossing intercept collapse and sub-linear BRW ceiling).**
*Let $R_i(j) := T^j(A_0 + i) - 3^{q_j(A_0+i)} A_0 / 2^j$ denote the real affine intercept at time $j$ (where $A_0 = A \bmod 2^j$), and define the branching-random-walk shift constant*
$$
c_{\mathrm{BRW}} := \frac{3 p_*}{2(\theta - p_*) t_*} \in (44.537555175518,\, 44.537555175519).
$$
1. *(First-crossing intercept collapse)* *For every $A > 0$, there exist explicit constants $C_0(A), C_1(A) > 0$ such that for all $D \ge 2$,*
   $$
   \mathbb{P}\!\left(\max_{0 \le i < D :\, \sigma_i \le 64k} R_i(\sigma_i) > C_0(A)\ln(2k)\right) \le C_1(A)\, k^{-A}.
   \tag{7}
   $$
2. *(Sub-linear ceiling piercing $b_* k$)* *For every fixed $C_3 > \frac{2}{3} c_{\mathrm{BRW}} = \frac{p_*}{(\theta - p_*) t_*} \in (29.691703450345, 29.691703450346)$,*
   $$
   \mathbb{P}\!\left(J_D > b_* k - c_{\mathrm{BRW}} \ln k + C_3 \ln\ln k\right)
   = O_{C_3}\!\left(\frac{\ln\ln k}{(\ln k)^{\frac{3 C_3}{2 c_{\mathrm{BRW}}} - 1}}\right) \longrightarrow 0
   \qquad (D \to \infty),
   \tag{8}
   $$
   *and consequently*
   $$
   \mathbb{E}[J_D] \le b_* k - c_{\mathrm{BRW}} \ln k + C_3 \ln\ln k + o(1) \qquad (D \to \infty).
   \tag{9}
   $$

Theorem 2(b) uses the curved-barrier minimum-cost tail [3, Theorem 3, eq. (7)] and pierces strictly below the linear entropy boundary $b_* k$ of [1, Theorem 5]. Note that when passing from $J_D$ to $W$ or $\kappa_D$ via [1, eq. (21)], the $\sqrt{k\log(2k)}$ approximation error absorbs an $O(\ln k)$ shift, so the logarithmic ceiling (8)–(9) is sharp specifically at the level of $J_D$ itself.

**Theorem 3 (Structure of $C_m$, Doob martingale excess, LLN reduction, and equivalence barrier).**
*Let $\mathcal{G}_r := \sigma(z \bmod 3^{r+1})$ for $0 \le r \le m$, and form the Doob martingale $M_r^{(m)} := \mathbb{E}_h[C_m \mid \mathcal{G}_r]$ with increments $\Delta_r^{(m)} := M_r^{(m)} - M_{r-1}^{(m)}$ ($1 \le r \le m$).*
1. *(Exact $2$-/$4$-scaling and unconditional LLN)* *For all $m \ge 1$ and all $z \in U$,*
   $$
   C_m(z) = C_m(2z) + 1 \quad (z \in U_1), \qquad
   C_m(z) \le C_m(4z) + 2 \quad (z \in U),
   \tag{10}
   $$
   *with exact equality $C_m(z) = C_m(4z) + 2$ whenever $z \equiv 5$ or $7 \pmod 9$. Consequently $\mu_1(m) = \mu_2(m) + 1$, $a_m = \bar{c}_m + \frac{1}{2}$, and $\operatorname{Var}_h(M_0^{(m)}) = \frac{1}{4}$. Moreover, $C_m$ obeys an exponential upper tail $h(C_m > (1/\Theta_\infty + \varepsilon)m) \le C_\varepsilon e^{-c_\varepsilon m}$ for every $\varepsilon > 0$, and $C_m/m \to 1/\Theta_\infty$ in $L^1(h)$ and in probability.*
2. *(Nonnegative subadditive martingale excess and sharp endpoint bounds)* *For every $1 \le r \le m$, the $\mathcal{G}_{r-1}$-measurable subadditive excess*
   $$
   X_{r-1}^{(m)} := C_{r-1} + \bar{c}_{m-r} + \frac{9}{2} - M_{r-1}^{(m)}
   $$
   *is pointwise nonnegative and satisfies*
   $$
   -2 X_{r-1}^{(m)} \le \Delta_r^{(m)} \le X_{r-1}^{(m)}, \qquad
   \operatorname{Var}\!\left(\Delta_r^{(m)} \mid \mathcal{G}_{r-1}\right) \le 2\big(X_{r-1}^{(m)}\big)^2, \qquad
   \mathbb{E}_h\big|\Delta_r^{(m)}\big| \le \frac{4}{3}\,\delta(r, m),
   \tag{11}
   $$
   *where $\delta(r,m) := \bar{c}_{r-1} + \bar{c}_{m-r} + \frac{9}{2} - \bar{c}_m \ge 0$. At $r = \lfloor \frac{\varepsilon}{6} m \rfloor$, $h(M_{r-1}^{(m)} \le \bar{c}_m - \varepsilon m) \le 2\delta(r, m)/(\varepsilon m)$. Furthermore, at the two endpoints $r = 1$ and $r = m$, the increments are uniformly bounded for all $m \ge 1$:*
   $$
   \big|\Delta_1^{(m)}\big| \le 2, \qquad \big|\Delta_m^{(m)}\big| \le \frac{4}{3}.
   \tag{12}
   $$
3. *(Conditional LLN reduction)* *If either $\Theta_\infty = p_*$, or for every $\varepsilon > 0$,*
   $$
   h\!\left(C_m \le \left(\frac{1}{\Theta_\infty} - \varepsilon\right) m\right) = o\!\left(\frac{1}{m \ln m}\right) \qquad (m \to \infty)
   \tag{13}
   $$
   *(in particular, if $\operatorname{Var}_h(C_m) = o(m / \ln m)$), then the full block-synchronization law of large numbers holds:*
   $$
   \frac{J_D}{k} \xrightarrow{\mathbb{P}, L^1} b(\Theta_\infty), \qquad
   \frac{W}{k} \xrightarrow{\mathbb{P}, L^1} w(\Theta_\infty), \qquad
   \frac{\kappa_D}{k} \longrightarrow c_* w(\Theta_\infty), \qquad
   \mathbb{P}(T_D > v k^2) \longrightarrow \operatorname{erf}\!\left(\frac{w(\Theta_\infty)}{\sqrt{v}}\right).
   \tag{14}
   $$
4. *(Equivalence barrier)* *Assume Leen's full-entropy-dimension theorem [8, Theorem C] as imported in [1, eq. (22)]. If $C_m$ satisfies exponential lower-tail concentration $h(C_m \le (1/\Theta_\infty - \varepsilon)m) \le C_\varepsilon e^{-c_\varepsilon m}$ for every $\varepsilon > 0$ — in particular, if the interior Doob increments obey $\sum_{r=1}^m \|\Delta_r^{(m)}\|_\infty^2 = O(m)$ — then $\Theta_\infty = p_*$.*

| Regime / Bound | $J_D / k$ | $W / k$ | $\kappa_D / k$ | Source & Status |
|---|---:|---:|---:|---|
| All-even vs. all-odd baseline | $\ge 8.637683$ | $\ge 1$ | $\ge 1.128379$ | `collatz_374` v1 [1] (unconditional) |
| **Theorem 1 + $W=22$ certificate** | **$> 10.339423$** | **$> 1.222808$** | **$> 1.379791$** | **Corollary 1** (imports [2, 4]) |
| **Theorem 2 BRW ceiling** | $\le b_* - \frac{c_{\mathrm{BRW}}\ln k - C_3\ln\ln k}{k}$ | $\le w_* + o_{\mathbb{P}}(1)$ | $\le c_* w_* + o(1)$ | **Theorem 2** (imports [3]) |
| Critical entropy ceiling ($p_*$) | $\le 28.888744$ | $\le 3.651467$ | $\le 4.120239$ | `collatz_374` v1 [1] (linear rate) |

**Table 1.** Certified bounds rounded outward to six decimal places compare the baseline and entropy ceiling of [1] with Corollary 1 and Theorem 2. Full 12-digit intervals appear in `m95_verification_summary.json`.

![Synchronization contraction envelope and asymptotic survival curves](figures/fig1_synchronization_envelope.png)

## 2. Exact Forward–Inverse Duality and Mod-$3^q$ Uniformity

Every proof in this paper rests on three elementary, exact algebraic interfaces between forward shortcut orbits on $\mathbb{Z}$ and odd-inverse words on $\mathbb{Z}_3$.

### Lemma 1 (Exact Prefix-Slope and Backward-Offset Identities)

*Let $q \ge 1$ and let $w = (e_1, \ldots, e_q) \in \mathbb{Z}_{\ge 1}^q$ be any sequence of positive integers with prefix sums $A_r := \sum_{j=1}^r e_j$ ($A_0 := 0$) and backward numerator*
$$
c_q(w) := \sum_{r=1}^q 3^{r-1} 2^{A_q - A_r}.
\tag{15}
$$
*Suppose $y_0 \in \mathbb{Z}$ satisfies $2^{A_q} y_0 \equiv c_q(w) \pmod{3^q}$ and $n \ge A_q$ is an integer. Set*
$$
x := 2^{n - A_q}\frac{2^{A_q} y_0 - c_q(w)}{3^q} \in \mathbb{Z}.
\tag{16}
$$
*Then the forward shortcut orbit of $x$ over steps $0, 1, \ldots, n-1$ has odd inputs at precisely the $q$ times $n - A_q < n - A_{q-1} < \cdots < n - A_1$, terminates at $T^n(x) = y_0$ with $q_n(x) = q$, and satisfies the exact identities*
$$
y_0 - \frac{3^q x}{2^n} = \frac{c_q(w)}{2^{A_q}} = \frac{1}{3}\sum_{r=1}^q 2^{r/\theta - A_r},
\tag{17}
$$
$$
\max_{0 \le \ell \le n} d_\ell(x)
= \left(n - \frac{q}{\theta}\right) + \max_{0 \le r \le q}\left(\frac{r}{\theta} - A_r\right).
\tag{18}
$$
*In particular, neither $3 \nmid y_q$ nor $n = A_q$ is required: the identity (18) holds identically when $n > A_q$ (leading halvings) and when $3 \mid (2^{A_q} y_0 - c_q(w))/3^q$.*

**Proof.** Define $y_r := (2^{A_r} y_0 - c_r(w))/3^r$ for $0 \le r \le q$, where $c_r(w) = \sum_{j=1}^r 3^{j-1} 2^{A_r - A_j}$. Since $c_q(w) \equiv 2^{A_q - A_r} c_r(w) \pmod{3^r}$ and $2^{A_q - A_r}$ is invertible modulo $3^r$, the single congruence $2^{A_q} y_0 \equiv c_q(w) \pmod{3^q}$ forces $y_r \in \mathbb{Z}$ for every $1 \le r \le q$. Moreover, $c_r(w) = 2^{e_r} c_{r-1}(w) + 3^{r-1}$, so for every $1 \le r \le q$,
$$
3 y_r + 1 = \frac{2^{A_r} y_0 - 2^{e_r} c_{r-1}(w)}{3^{r-1}} = 2^{e_r} y_{r-1}.
$$
Since $e_r \ge 1$, the right-hand side is even, which forces $y_r$ to be **odd** for every $1 \le r \le q$ regardless of divisibility by $3$. Thus $T(y_r) = (3 y_r + 1)/2 = 2^{e_r - 1} y_{r-1}$, followed by $e_r - 1$ halvings reaching $T^{e_r}(y_r) = y_{r-1}$. Starting from $x = 2^{n - A_q} y_q$, the first $n - A_q$ iterates $2^{n - A_q - \ell} y_q$ ($0 \le \ell < n - A_q$) are even, so $T^{n - A_q}(x) = y_q$ with $q_{n - A_q}(x) = 0$. Inductively, $T^{n - A_r}(x) = y_r$ is odd for each $r = q, q-1, \ldots, 1$, all intervening steps are even, and $T^n(x) = y_0$ with $q_n(x) = q$.

Dividing $2^n y_0 - 3^q x = 2^{n - A_q} c_q(w)$ by $2^n$ and substituting $3^{r-1} = \frac{1}{3} 2^{r/\theta}$ yields (17). For (18), on the initial halving interval $0 \le \ell \le n - A_q$ we have $q_\ell(x) = 0$, so $d_\ell(x) = \ell$ achieves its maximum at $\ell = n - A_q$, where $d_{n - A_q}(x) = n - A_q = (n - q/\theta) + (q/\theta - A_q)$. On each subsequent interval $n - A_r < \ell \le n - A_{r-1}$ ($1 \le r \le q$), $q_\ell(x)$ stays constant at $q - r + 1$, so $d_\ell(x) = \ell - (q - r + 1)/\theta$ increases strictly to its right endpoint $\ell = n - A_{r-1}$, where
$$
d_{n - A_{r-1}}(x) = (n - A_{r-1}) - \frac{q - (r-1)}{\theta}
= \left(n - \frac{q}{\theta}\right) + \left(\frac{r-1}{\theta} - A_{r-1}\right).
$$
Taking the maximum over $0 \le r \le q$ proves (18). $\square$

*Worked check.* For $q=3$, $w=(1,1,1)$ ($A_3=3$, $c_3 = 4 + 6 + 9 = 19$), $n=5$, and $y_0 = 26 \equiv 19 \cdot 8^{-1} \pmod{27}$, (16) gives $x = 4(8 \cdot 26 - 19)/27 = 28$. Its shortcut trajectory is $28 \to 14 \to 7 \to 11 \to 17 \to 26$ with odd inputs at times $2, 3, 4$, and $\max_{0 \le \ell \le 5} d_\ell(28) = d_2(28) = 2 = (5 - 3/\theta) + (3/\theta - 3)$.

### Lemma 2 (First-Crossing Backward Structure)

*Let $A_0 \in \{0, \ldots, 2^j - 1\}$ and $0 \le i < D$, and suppose $j = \sigma_i \ge k$ is the first crossing time of $A_0 + i$, with $q := q_j(A_0 + i)$ odd inputs at times $0 \le a_q < a_{q-1} < \cdots < a_1 < j$. Set $A_r := j - a_r$ ($1 \le r \le q$) and $y_0 := T^j(A_0 + i)$.*
1. *$q = \lfloor \theta(j - k) \rfloor$ is uniquely determined by $(j, k)$, and $3^q / 2^j = 2^{q/\theta - j} \le 2^{-k}$.*
2. *Every backward gap sum satisfies strict negativity $r/\theta - A_r < 0$ for all $1 \le r \le q$, and the real affine intercept satisfies*
   $$
   R_i(j) = 2^{-d_j(i)} i + \frac{1}{3}\sum_{r=1}^q 2^{r/\theta - A_r} \in \left[0,\, 2 + \frac{j}{3}\right].
   \tag{19}
   $$
3. *If $q \ge 1$, then $y_0 \in U = \mathbb{Z}_3^\times$. If $q \ge 2$, the $(q-1)$-edge backward gap word $w_{q-1} = (A_1, A_2 - A_1, \ldots, A_{q-1} - A_{q-2})$ is a legal unit-to-unit inverse word from $y_0 \in U$, so $C_r(y_0) \le A_r$ for every $1 \le r \le q-1$ and $C_{q-1}(y_0) \le j - 1$.*

**Proof.** Since $d_0(i) = 0 < k$ and $d_{\ell+1}(i) - d_\ell(i) \in \{1, 1 - 1/\theta\} \subset (-1, 1]$, first crossing at $j$ gives $k \le d_j(i) = j - q/\theta < k + 1$. Thus $\theta(j - k - 1) < q \le \theta(j - k)$; since $\theta < 1$, this interval contains at most one integer, forcing $q = \lfloor \theta(j - k) \rfloor$ and $3^q/2^j = 2^{-d_j(i)} \le 2^{-k}$.

At each odd time $a_r < j$, there have been $q - r$ earlier odd steps, so $d_{a_r}(i) - d_j(i) = (a_r - (q-r)/\theta) - (j - q/\theta) = r/\theta - A_r$. Strict minimality of $\sigma_i = j$ implies $d_{a_r}(i) < k \le d_j(i)$, hence $r/\theta - A_r < 0$ for all $1 \le r \le q$. Expanding [1, Section 6] gives
$$
R_i(j) = 2^{-d_j(i)}\!\left(i + \frac{1}{3}\sum_{a < j} e_a 2^{d_a(i)}\right)
= 2^{-d_j(i)} i + \frac{1}{3}\sum_{r=1}^q 2^{r/\theta - A_r},
$$
and since $i < D < 2^{k+1} \le 2 \cdot 2^{d_j(i)}$ and $2^{r/\theta - A_r} < 1$, we have $R_i(j) < 2 + q/3 \le 2 + j/3$.

Finally, if $q \ge 1$, the iterate immediately following $a_1$ satisfies $2 T^{a_1+1}(A_0+i) = 3 T^{a_1}(A_0+i) + 1 \equiv 1 \pmod 3$, and the subsequent $j - a_1 - 1$ halvings preserve non-divisibility by $3$, so $y_0 \in U$. Likewise, for every $1 \le r \le q - 1$, $T^{a_r}(A_0+i)$ is reached from the odd iterate $T^{a_{r+1}}(A_0+i)$ by one odd step and $a_r - a_{r+1} - 1$ halvings, so $T^{a_r}(A_0+i) \in U$ (only the very first odd iterate $T^{a_q}(A_0+i)$ may be divisible by $3$). Hence $w_{q-1}$ stays strictly inside $U$, yielding $C_r(y_0) \le A_r$ for $1 \le r \le q - 1$ and $C_{q-1}(y_0) \le A_{q-1} = j - a_{q-1} \le j - 1$. $\square$

### Lemma 3 (Mod-$3^q$ Shifted-Ceiling Uniformity and Hockey-Stick Tail)

1. *(Radon–Nikodym bound)* *Let $n, q \ge 1$ satisfy $3^q \le 2^n$, let $R \in \mathbb{R}$, and let $A$ be uniform on $\{0, 1, \ldots, 2^n - 1\}$. Set $L_R(A) := \lceil 3^q A / 2^n + R \rceil$. Then for every residue $u \in \mathbb{Z}/3^q\mathbb{Z}$,*
   $$
   \mathbb{P}\!\left(L_R(A) \equiv u \pmod{3^q}\right)
   \le \frac{1}{3^q}\!\left(1 + \frac{2 \cdot 3^q}{2^n}\right).
   \tag{20}
   $$
   *In particular, whenever $2 \cdot 3^q \le 2^n$, the density of $L_R(A) \bmod 3^q$ with respect to the uniform law on $\mathbb{Z}/3^q\mathbb{Z}$ is at most $2$.*
2. *(Hockey-stick minimum-cost tail)* *For all integers $r \ge 1$ and $s \ge r$,*
   $$
   h(C_r \le s) \le 3^{-r}\binom{s}{r}, \qquad h_2(C_r \le s) \le 2 \cdot 3^{-r}\binom{s}{r}.
   \tag{21}
   $$
   *In particular, at $s = \lfloor \frac{161}{100} r \rfloor$, $h_2(C_r \le \frac{161}{100} r) \le 2 \cdot 2^{-0.04379 r}$ for all $r \ge 1$.*

**Proof.** For (20), as $A$ ranges over $\{0, \ldots, 2^n - 1\}$, $m = L_R(A)$ lies in $[\lceil R \rceil, \lceil R \rceil + 3^q]$ and satisfies $L_R(A) = m \iff \frac{2^n}{3^q}(m - 1 - R) < A \le \frac{2^n}{3^q}(m - R)$. For any residue $u \not\equiv \lceil R \rceil \pmod{3^q}$, there is a unique integer $m \in [\lceil R \rceil, \lceil R \rceil + 3^q]$ in class $u$, accounting for at most $\frac{2^n}{3^q} + 1$ values of $A$. For $u \equiv \lceil R \rceil \pmod{3^q}$, the two boundary values $m_1 = \lceil R \rceil$ and $m_2 = \lceil R \rceil + 3^q$ restrict $A$ to $[0, \frac{2^n}{3^q}(\lceil R \rceil - R)]$ and $(\frac{2^n}{3^q}(3^q - 1 + \lceil R \rceil - R), 2^n - 1]$, whose combined real lengths equal $\frac{2^n}{3^q}$; two intervals of total length $\frac{2^n}{3^q}$ contain at most $\frac{2^n}{3^q} + 2$ integers. Dividing by $2^n$ yields (20).

For (21), there are exactly $\sum_{A=r}^s \binom{A-1}{r-1} = \binom{s}{r}$ tuples $w = (e_1, \ldots, e_r) \in \mathbb{Z}_{\ge 1}^r$ with $\sum e_j \le s$. For each fixed $w$, legality requires $y_r = (2^{A_r} z - c_r(w))/3^r \in U$, equivalently $2^{A_r} z \equiv c_r(w) + 3^r \iota \pmod{3^{r+1}}$ for $\iota \in \{1, 2\}$. Because $2^{A_r}$ is invertible modulo $3^{r+1}$, each word $w$ is legal on at most $2$ unit cylinders modulo $3^{r+1}$, which have total $h$-mass $2/(2 \cdot 3^r) = 3^{-r}$ and $h_2$-mass at most $2 \cdot 3^{-r}$. Summing over the $\binom{s}{r}$ words proves (21). Since $\frac{d}{ds}(s h_{\mathrm{bin}}(r/s)) = -\log_2(1 - r/s) > 0$ for $s > r$, setting $s = \lfloor \frac{161}{100} r \rfloor \le \frac{161}{100} r$ gives $\binom{s}{r} \le 2^{s h_{\mathrm{bin}}(r/s)} \le 2^{\frac{161}{100} r h_{\mathrm{bin}}(100/161)}$ (trivially also at $s = r$), and $\log_2 3 - \frac{161}{100} h_{\mathrm{bin}}(\frac{100}{161}) \in (0.043792292644, 0.043792292645) > 0.04379$ (certified in exact rational arithmetic in Section 6). $\square$

## 3. Proof of Theorem 1 and Corollary 1

### Lemma 4 (Primitive-Root Modulo-$9$ i.i.d. Block Regeneration)

*For every $v \in (\mathbb{Z}/9\mathbb{Z})^\times$, there is a unique integer $e^*(v) \in \{1, 2, 3, 4, 5, 6\}$ such that $2^{e^*(v)} v \equiv 7 \pmod 9$, namely*
$$
(e^*(1),\, e^*(2),\, e^*(4),\, e^*(5),\, e^*(7),\, e^*(8)) = (4,\, 3,\, 2,\, 5,\, 6,\, 1).
\tag{22}
$$
*Its map $I_{e^*(v)}$ sends $v + 9\mathbb{Z}_3$ bijectively and Haar-measure-preservingly onto $U_2 = 2 + 3\mathbb{Z}_3$, with conditional expectations $\mathbb{E}[e^* \mid U_1] = 4$ and $\mathbb{E}[e^* \mid U_2] = 3$. Consequently, for any fixed depth $L \ge 1$, the length-$(L+1)$ block rule on $U_2$ that applies the lexicographically first minimizing $L$-edge word $w_L(u)$ followed by $e^*(I_{w_L(u)}(u))$ generates an exact i.i.d. sequence of block costs $Z_1, Z_2, \ldots$ under $h_2$ satisfying*
$$
L + 1 \le Z_j \le 4L + 6, \qquad
\mathbb{E}[Z_j] \le \mu_2(L) + 4 = a_L + 3,
\tag{23}
$$
*with the first $B$ blocks depending only on $z \bmod 3^{B(L+1)+1}$.*

**Proof.** Because $2$ is a primitive root modulo $9$ ($\operatorname{ord}_9(2) = 6$), multiplication by $2^e$ ($1 \le e \le 6$) maps any unit $v \bmod 9$ bijectively over $(\mathbb{Z}/9\mathbb{Z})^\times$, yielding the unique table (22). For $v_0 \in (\mathbb{Z}/9\mathbb{Z})^\times$ and $t \in \mathbb{Z}_3$, $2^{e^*(v_0)} v_0 - 1 \equiv 6 \pmod 9$, so
$$
I_{e^*(v_0)}(v_0 + 9t) = \frac{2^{e^*(v_0)} v_0 - 1}{3} + 3 \cdot 2^{e^*(v_0)} t
$$
has constant term $\equiv 2 \pmod 3$ and unit slope $2^{e^*(v_0)}$, mapping $v_0 + 9\mathbb{Z}_3$ bijectively onto $U_2$ while preserving normalized Haar measure.

Starting from $u_0 = z \sim h_2$, the minimizing word $w_L(u_0)$ depends only on $u_0 \bmod 3^{L+1}$, has cost $C_L(u_0) \in [L, 4L]$ with mean $\mu_2(L)$, and by the cylinder bijection [2, eq. (54)] maps its source cylinder Haar-preservingly onto a complete unit class $U_{\iota_1}$ ($\iota_1 \in \{1, 2\}$). Hence, conditional on $u_0 \bmod 3^{L+1}$, $v_1 = I_{w_L(u_0)}(u_0)$ is uniform on $U_{\iota_1}$, so $v_1 \bmod 9$ is uniform on $\{1,4,7\}$ (mean $e^* = (4+2+6)/3 = 4$) or $\{2,5,8\}$ (mean $e^* = (3+5+1)/3 = 3$). After applying $I_{e^*(v_1)}$, the output $u_1$ is exact $h_2$-distributed and completely independent of $(u_0 \bmod 3^{L+1}, v_1 \bmod 9)$ (equivalently, of $u_0 \bmod 3^{L+2}$), hence independent of $Z_1 = C_L(u_0) + e^*(v_1)$. Iterating $B$ times yields i.i.d. costs $Z_1, \ldots, Z_B$ determined by $z \bmod 3^{B(L+1)+1}$, with $\mathbb{E}[Z_j] \le \mu_2(L) + 4 = a_L + 3$ (using $\mu_1(L) = \mu_2(L) + 1 = a_L$, proved independently in Section 5 from $C_L(z) = C_L(2z) + 1$ on $U_1$). $\square$

### Proof of Theorem 1

Fix $\gamma \in (1/2, \Theta_\infty)$ and pick $\gamma_1, \gamma_2$ with $\gamma < \gamma_1 < \gamma_2 < \Theta_\infty$. By [2, Theorem 11], $a_L/L \to 1/\Theta_\infty$, so we may fix $L \ge 1$ such that $(a_L + 3)/(L+1) < 1/\gamma_2$.

Set $n := \lfloor b(\gamma) k \rfloor$ and $q := \lfloor \gamma_1 n \rfloor$. Because $b(\gamma) = \theta/(\theta - \gamma)$,
$$
n - \frac{q}{\theta}
< n\!\left(1 - \frac{\gamma_1}{\theta}\right) + \frac{1}{\theta}
= \frac{n}{b(\gamma_1)} + \frac{1}{\theta}
\le (1 - \eta) k + \frac{1}{\theta},
\qquad \eta := 1 - \frac{b(\gamma)}{b(\gamma_1)} = \frac{\gamma_1 - \gamma}{\theta - \gamma} > 0.
\tag{24}
$$
Assume $k$ is sufficiently large that $q \ge 2$ and $2 \cdot 3^q \le 2^n$ (guaranteed since $n - q/\theta > \frac{1}{2}(1 - \eta)k$ for large $k$; smaller $D$ are absorbed into $C_\gamma$).

**Step 1: Construction of a $\bmod\,3^q$-measurable word $w(z)$.**
Write $q - 1 = B(L+1) + r_{\mathrm{rem}}$ with $B = \lfloor (q-1)/(L+1) \rfloor$ and $0 \le r_{\mathrm{rem}} \le L$. For each $z \in U_2$, construct a $q$-edge word $w(z) = (e_1, \ldots, e_q)$ as follows:
- Steps $1, \ldots, B(L+1)$: execute $B$ i.i.d. regeneration blocks of Lemma 4, reading $z \bmod 3^{B(L+1)+1}$ and landing at $u_B \in U_2$.
- Steps $B(L+1)+1, \ldots, q-1$: execute $r_{\mathrm{rem}}$ greedy minimal legal unit-to-unit steps $e \in \{1, 2, 3, 4\}$, reading up to $z \bmod 3^q$ and landing at $y_{q-1} \in U$.
- Final step $q$: choose the unique $e_q \in \{1, 2\}$ with $2^{e_q} y_{q-1} \equiv 1 \pmod 3$ ($e_q = 1$ if $y_{q-1} \in U_2$, $e_q = 2$ if $y_{q-1} \in U_1$). This depends only on $y_{q-1} \bmod 3$, hence **only on $z \bmod 3^q$**, and allows $3 \mid y_q$.

Let $A_r(z) := \sum_{j=1}^r e_j(z)$. Because steps $1, \ldots, q-1$ stay inside $U$, we have $A_r(z) \ge C_r(z)$ deterministically for all $1 \le r \le q-1$, while $A_q(z) = A_{q-1}(z) + e_q(z) \ge C_{q-1}(z) + 1$. Moreover, $A_q(z) = \sum_{j=1}^B Z_j + A_{\mathrm{rem}} + e_q$ with $A_{\mathrm{rem}} + e_q \le 4L + 2$ and $\mathbb{E}[A_q] \le B(a_L + 3) + 4L + 2 < \frac{q}{\gamma_2} + 4L + 2 \le \frac{\gamma_1}{\gamma_2} n + 4L + 2$. Since $\gamma_1 < \gamma_2$, Hoeffding's inequality on the i.i.d. bounded variables $Z_1, \ldots, Z_B \in [L+1, 4L+6]$ gives
$$
h_2\big(A_q > n\big) \le C_1 e^{-c_1 q}.
\tag{25}
$$

**Step 2: Universal hockey-stick cutoff and good event $E_q$.**
By Lemma 3(2), $\sum_{r > r_0} 2 \cdot 3^{-r} \binom{\lfloor 1.61 r \rfloor}{r} \le \sum_{r > r_0} 2 \cdot 2^{-0.04379 r} < 1/4$ holds at the universal cutoff $r_0 = 200$ (Section 6 certifies this tail strictly below $0.22485 < 1/4$ even with factor $3$). Define the universal constants
$$
M_0 := r_0\!\left(\frac{1}{\theta} - 1\right), \qquad
R_* := \frac{1}{3}\sum_{r=1}^{r_0} 2^{r(1/\theta - 1)} + \frac{2}{3}\sum_{r = r_0 + 1}^{\infty} 2^{-r/40}.
$$
Define the good residue set
$$
E_q := \Big\{z \in U_2 : A_q(z) \le n \text{ and } C_r(z) > \frac{161}{100} r \text{ for all } r_0 < r \le q-1\Big\}.
$$
Because $A_q(z)$ and every $C_r(z)$ ($r \le q-1$, which depends on $z \bmod 3^{r+1}$) depend only on $z \bmod 3^q$, $E_q$ is **exact $\bmod\,3^q$-measurable**. On $E_q$, for $r_0 < r \le q-1$ we have $r/\theta - A_r(z) \le r/\theta - C_r(z) < (1/\theta - 1.61) r < -r/40$ (since $1/\theta = \log_2 3 < 1.585$), and for $r = q > r_0$, $q/\theta - A_q(z) \le q/\theta - C_{q-1}(z) - 1 < -q/40 + 0.61 < 0$. Hence every $z \in E_q$ satisfies both
$$
\max_{0 \le r \le q}\left(\frac{r}{\theta} - A_r(z)\right) \le M_0, \qquad
\frac{c_q(w(z))}{2^{A_q(z)}} = \frac{1}{3}\sum_{r=1}^q 2^{r/\theta - A_r(z)} \le R_*.
\tag{26}
$$

**Step 3: Periodic-block Markov mixing and surviving classes.**
Let $A_0 := A \bmod 2^n \in \{0, \ldots, 2^n - 1\}$, and consider the deterministic-length safe target interval
$$
I_{\mathrm{safe}}(A_0) := \left[\frac{3^q A_0}{2^n} + R_*,\; \frac{3^q(A_0 + D)}{2^n}\right).
$$
For any integer $y_0 \in I_{\mathrm{safe}}(A_0)$ with $y_0 \bmod 3^q \in E_q$, Lemma 1 produces an integer $x = 2^{n - A_q}(2^{A_q} y_0 - c_q)/3^q$ with $T^n(x) = y_0$ and $q_n(x) = q$. By (17) and (26),
$$
\frac{3^q x}{2^n} = y_0 - \frac{c_q}{2^{A_q}} \in \left[\frac{3^q A_0}{2^n},\, \frac{3^q(A_0 + D)}{2^n}\right),
$$
so $x = A_0 + i$ for a unique $0 \le i < D$. By (18), (24), and (26), $\max_{0 \le \ell \le n} d_\ell(x) < (1 - \eta)k + \theta^{-1} + M_0 < k$ for all sufficiently large $k$, forcing $\sigma_i > n$ and hence $J_D > n$. Moreover, writing $A = A_0 + 2^n B$ ($B \in \mathbb{Z}_2$), we have $T^n(A + i) = y_0 + 3^q B$ and $q_n(A + i) = q$; distinct integers $y_0 \in I_{\mathrm{safe}}(A_0) \cap E_q$ therefore yield **distinct synchronization classes** at time $n$, so $N_n \ge \#(I_{\mathrm{safe}}(A_0) \cap E_q)$.

To lower-bound $\#(I_{\mathrm{safe}}(A_0) \cap E_q)$ with exponentially small failure probability, set $m_0 := \lfloor \frac{\eta}{2\log_2 3} k \rfloor$ (with $r_0 < m_0 < q - 1$ for large $k$) and define the $3^{m_0+1}$-periodic superset
$$
E^{(m_0)} := \Big\{z \in U_2 : C_r(z) > \frac{161}{100} r \text{ for all } r_0 < r \le m_0\Big\} \supseteq E_q.
$$
By our choice of $r_0$, $h_2(E^{(m_0)}) \ge 3/4$, so $E^{(m_0)}$ has density $\frac{1}{3} h_2(E^{(m_0)}) \ge 1/4$ in every complete period of length $3^{m_0+1}$. Meanwhile, by (24) and $D \ge 2^k$, the integer length $M(A_0)$ of $I_{\mathrm{safe}}(A_0)$ satisfies
$$
M(A_0) \ge \frac{3^q D}{2^n} - R_* - 2 \ge 2^{\eta k - 1/\theta} - R_* - 2 \ge c_2 2^{\eta k},
$$
whereas $3^{m_0 + 1} \le 3 \cdot 2^{\frac{\eta}{2} k} = o(M(A_0))$. Hence, deterministically for **every** $A_0 \in \{0, \ldots, 2^n - 1\}$ once $k$ is large,
$$
\#\big(I_{\mathrm{safe}}(A_0) \cap E^{(m_0)}\big) \ge \left\lfloor \frac{M(A_0)}{3^{m_0+1}} \right\rfloor \frac{3^{m_0+1}}{4} \ge \frac{M_{\min}}{5},
$$
where $M_{\min} := \lfloor 3^q D / 2^n - R_* - 1 \rfloor \le M(A_0) \le M_{\max} := \lceil 3^q D / 2^n \rceil \le 2 M_{\min}$.

Now set $B_q := E^{(m_0)} \setminus E_q \subset \mathbb{Z}/3^q\mathbb{Z}$ and $N_{\mathrm{bad}}(A_0) := \#(I_{\mathrm{safe}}(A_0) \cap B_q)$. By (25) and Lemma 3(2),
$$
\frac{|B_q \bmod 3^q|}{3^q}
\le \frac{1}{3}\!\left(h_2(A_q > n) + \sum_{r = m_0 + 1}^{q-1} 2 \cdot 2^{-0.04379 r}\right)
\le C_3 e^{-c_3 k}.
$$
Writing $I_{\mathrm{safe}}(A_0) \subseteq \{L_{R_*}(A_0) + t : 0 \le t < M_{\max}\}$ and applying Lemma 3(1) to each shift $L_{R_*}(A_0) + t$ (whose density modulo $3^q$ is at most $2$), linearity of expectation yields
$$
\mathbb{E}\big[N_{\mathrm{bad}}(A_0)\big] \le 2 M_{\max}\, C_3 e^{-c_3 k}.
$$
If $\#(I_{\mathrm{safe}}(A_0) \cap E_q) < M_{\min}/10$, then $N_{\mathrm{bad}}(A_0) > M_{\min}/5 - M_{\min}/10 = M_{\min}/10$. By Markov's inequality,
$$
\mathbb{P}\!\left(\#(I_{\mathrm{safe}}(A_0) \cap E_q) < \frac{M_{\min}}{10}\right)
\le \frac{10}{M_{\min}}\,\mathbb{E}\big[N_{\mathrm{bad}}(A_0)\big]
\le 40 C_3 e^{-c_3 k}.
\tag{27}
$$
This immediately yields (1), since $M_{\min}/10 \ge 1$ forces $J_D > \lfloor b(\gamma) k \rfloor$, which is identical to $J_D > b(\gamma) k$ because $J_D$ is an integer.

**Step 4: Multiplicity, integer transfer, and synchronization corollaries.**
For (2), fix $\delta \in (0, b(\gamma) - 1)$ and $\eta < \delta(1 - \gamma/\theta)$, and repeat Steps 1–3 with $n = \lfloor (b(\gamma) - \delta) k \rfloor$ and $q = \lfloor \gamma_1 n \rfloor$ where $\gamma_1 \in (\gamma, \Theta_\infty)$ is chosen close enough to $\gamma$ that $1 - (b(\gamma) - \delta)(1 - \gamma_1/\theta) > \eta$ (possible because $b(\gamma)(1 - \gamma/\theta) = 1$, so the left-hand side tends to $\delta(1 - \gamma/\theta) > \eta$ as $\gamma_1 \downarrow \gamma$). Then $M_{\min}/10 \ge c' D^\eta$, and (27) proves (2).

For (3), because $J_D(m)$ is an integer, the event $\{J_D(m) > b(\gamma) k\} = \{J_D(m) > \lfloor b(\gamma) k \rfloor\}$ depends only on $m \bmod 2^{\lfloor b(\gamma) k \rfloor}$, so counting complete periods of length $2^{\lfloor b(\gamma) k \rfloor}$ in $I$ (as in [1, eq. (23)]) yields (3).

For (4)–(5), let $\gamma \in (1/2, \Theta_\infty)$ and $\varepsilon > 0$. By (1), $\liminf \mathbb{E}[J_D]/k \ge b(\gamma)$. By [1, Theorem 5, eq. (21)], $\mathbb{E}|W - (\theta - \tfrac{1}{2})(J_D - k)| \ll \sqrt{k \log(2k)}$, which yields $\liminf \mathbb{E}[W]/k \ge w(\gamma)$ and $\mathbb{P}(W < (w(\gamma) - \varepsilon)k) \to 0$. Then [1, Theorem 2, eq. (4)] gives $\liminf \kappa_D/k \ge c_* w(\gamma)$. For any fixed $v > 0$, put $t = \lfloor v k^2 \rfloor$; [1, Theorem 2, eq. (2)] gives $|\mathbb{P}(T_D > t) - \mathbb{E}[\operatorname{erf}(W/\sqrt{t})]| \to 0$, and monotonicity of $\operatorname{erf}$ implies $\liminf \mathbb{P}(T_D > v k^2) \ge \operatorname{erf}((w(\gamma) - \varepsilon)/\sqrt{v})$. Letting $\varepsilon \downarrow 0$ and then $\gamma \uparrow \Theta_\infty$ proves (4) and (5). $\square$

**Proof of Corollary 1.** In [4, Section 3], an exact integer verification over all $2 \cdot 3^{21}$ unit residues modulo $3^{22}$ certifies a window policy $\pi$ and bias $V$ satisfying the drift inequality $r(s) - \theta_{22} + (P_\pi V)(s) - V(s) \ge 0$ at $\theta_{22} = 569908/10^6$. Telescoping along the Markov chain yields $\gamma_{22} \ge \theta_{22}$, and [2, Theorem 11] yields $\Theta_\infty \ge \gamma_{22} \ge \theta_{22}$. Our exact rational interval verifier (Section 6) certifies
$$
b(\theta_{22}) \in (10.339423511201,\, 10.339423511202), \quad
w(\theta_{22}) \in (1.222808418821,\, 1.222808418822),
$$
and $c_* w(\theta_{22}) \in (1.379791545146,\, 1.379791545147)$. Applying Theorem 1 yields (6) and the strict probability bounds at $\gamma < \theta_{22}$ sufficiently close to $\theta_{22}$. $\square$

## 4. Proof of Theorem 2

### Part (a): Universal $O(\log k)$ First-Crossing Intercept Collapse

Fix $A > 0$, and set $m_1 := \lceil \frac{A + 2}{0.04379} \log_2(2k) \rceil$. For each integer $j \in [k, 64k]$ such that $q := \lfloor \theta(j - k) \rfloor$ satisfies $q > m_1 + 1$ and $k \le j - q/\theta < k + 1$, let $A_0 = A \bmod 2^j$ and consider the candidate endpoints
$$
y_t(A_0) := \left\lceil \frac{3^q A_0}{2^j} \right\rceil + t, \qquad
0 \le t \le \left\lfloor 2 + \frac{j}{3} \right\rfloor.
$$
By Lemma 2, if some index $0 \le i < D$ first crosses at time $j = \sigma_i$, then $y_0 = T^j(A_0 + i)$ must equal $y_t(A_0)$ for some $t \le \lfloor 2 + j/3 \rfloor$, satisfies $y_0 \in U$, and obeys $C_r(y_0) \le A_r$ for all $1 \le r \le q - 1$ as well as $r/\theta - A_r < 0$ for all $1 \le r \le q$.

If $C_r(y_0) > \frac{161}{100} r$ holds for every $r \in (m_1, q - 1]$, then $r/\theta - A_r \le r/\theta - C_r(y_0) < -r/40$ on that range, while $r/\theta - A_r < 0$ for $1 \le r \le m_1$ and for $r = q$. Inserting this into (19) gives
$$
R_i(j) < 2 + \frac{m_1}{3} + \frac{1}{3}\sum_{r = m_1 + 1}^{q-1} 2^{-r/40} + \frac{1}{3}
< \frac{m_1}{3} + 22 \le C_0(A) \ln(2k).
$$
(For any $j$ with $q \le m_1 + 1$, (19) already gives $R_i(j) < 2 + (m_1 + 1)/3$.)

Hence the event $\max_{i < D : \sigma_i \le 64k} R_i(\sigma_i) > C_0(A)\ln(2k)$ implies that for at least one triple $(j, t, r)$ with $k \le j \le 64k$, $0 \le t \le \lfloor 2 + j/3 \rfloor \le 22k$, and $m_1 < r \le q - 1$, we have $y_t(A_0) \in U$ and $C_r(y_t(A_0)) \le \frac{161}{100} r$. Because $r + 1 \le q$, this event is **$\bmod\,3^q$-measurable**. By Lemma 2(1), $3^q / 2^j \le 2^{-k} \le 1/2$, so Lemma 3(1) bounds the density of $y_t(A_0) \bmod 3^q$ by $2$. Combining with Lemma 3(2) ($h(C_r \le 1.61 r) \le 2^{-0.04379 r}$) and summing over $(j, t, r)$ gives
$$
\mathbb{P}\!\left(\max_{i < D :\, \sigma_i \le 64k} R_i(\sigma_i) > C_0(A)\ln(2k)\right)
\le \sum_{j=k}^{64k} \sum_{t=0}^{22k} 2 \cdot \frac{2}{3} \sum_{r = m_1 + 1}^{q-1} 2^{-0.04379 r}
\le C' k^2 \, 2^{-0.04379 m_1}
\le C_1(A)\, k^{-A}.
$$
This proves (7).

### Part (b): Sub-Linear BRW Ceiling Piercing $b_* k$

Fix $C_3 > \frac{2}{3} c_{\mathrm{BRW}}$ and put $\beta := \frac{3 C_3}{2 c_{\mathrm{BRW}}} > 1$, $\alpha_0 := \frac{3}{2 c_{\mathrm{BRW}}} = \frac{t_*(\theta - p_*)}{p_*} > 0$, and
$$
n_k := \left\lfloor b_* k - c_{\mathrm{BRW}} \ln k + C_3 \ln\ln k \right\rfloor.
$$
Define the good intercept event $G_{\mathrm{int}} := \{\max_{i < D : \sigma_i \le 64k} R_i(\sigma_i) \le C_0(2)\ln(2k)\}$, which satisfies $\mathbb{P}(G_{\mathrm{int}}^c) \le C_1(2) k^{-2}$ by Part (a). By [1, Section 6], $\mathbb{P}(J_D > m) \le C e^{-cm}$ for all $m \ge 64k$.

For any integer $u \ge 0$ with $n_k + u < 64k$, suppose the event $\{n_k + u < J_D \le 64k\} \cap G_{\mathrm{int}}$ occurs. For all sufficiently large $k$, every $j > n_k \sim b_* k$ has $q = \lfloor \theta(j - k) \rfloor \ge 2$, so $m := q - 1 \ge 1$. Hence there exist a first-crossing time $j \in (n_k + u, 64k]$ and an integer $0 \le t \le \lfloor C_0(2)\ln(2k) \rfloor$ such that $y_t(A_0) \in U$ and $C_m(y_t(A_0)) \le j - 1$ (Lemma 2(3)).

Write $j = b_* k - c_{\mathrm{BRW}} \ln k + C_3 \ln\ln k + s$ with $s \ge u$. Because $q > \theta(j - k) - 1$, we have $m > \theta(j - k) - 2$. Using $a_* = 1/p_*$ and $(a_* \theta - 1) b_* = \frac{\theta - p_*}{p_*} \cdot \frac{\theta}{\theta - p_*} = a_* \theta$, we obtain the exact linear cancellation of the $k$-term:
$$
a_* m - (j - 1) > \frac{\theta - p_*}{p_*}\big(j - b_* k\big) - (2 a_* - 1)
= \frac{\theta - p_*}{p_*}\big(-c_{\mathrm{BRW}} \ln k + C_3 \ln\ln k + s\big) - (2 a_* - 1).
\tag{28}
$$
Define $b = b(j)$ by $j - 1 = a_* m + \frac{(3/2)\ln(m+1) - b}{t_*}$, so that
$$
b(j) = \frac{3}{2}\ln(m + 1) + t_*\big(a_* m - (j - 1)\big).
$$
For $j > n_k \sim b_* k$, we have $m + 1 = q = \theta(b_* - 1) k (1 + o(1))$, so $\frac{3}{2}\ln(m+1) = \frac{3}{2}\ln k + O(1)$. Substituting (28) and the identity $t_* \frac{\theta - p_*}{p_*} c_{\mathrm{BRW}} = \frac{3}{2}$ cancels the $\ln k$ terms identically and leaves
$$
b(j) \ge \beta \ln\ln k + \alpha_0 s - K_0
\tag{29}
$$
for an absolute constant $K_0 > 0$. For all sufficiently large $k$, $b(j) \ge 0$ for every $j > n_k$.

Since $C_m(y_t(A_0))$ depends only on $y_t(A_0) \bmod 3^{m+1} = y_t(A_0) \bmod 3^q$, Lemma 3(1) (density $\le 2$) and the curved-barrier minimum-cost bound [3, Theorem 3, eq. (7)] give
$$
\mathbb{P}\!\left(y_t(A_0) \in U,\; C_m(y_t(A_0)) \le j - 1\right)
\le 2 \cdot \frac{2}{3}\, C\big(b(j) + 1\big) e^{-b(j)}
\ll (\ln\ln k + s + 1)\, (\ln k)^{-\beta}\, e^{-\alpha_0 s}.
$$
Summing over $0 \le t \le \lfloor C_0(2)\ln(2k) \rfloor$ (at most $O(\ln k)$ values) and over $j = n_k + u + 1, \ldots, 64k$ (where $s \ge u + \ell$ for $\ell = j - n_k - u - 1 \ge 0$, so the geometric series $\sum_{\ell \ge 0} (\ell + 1) e^{-\alpha_0 \ell}$ converges) yields
$$
\mathbb{P}\!\left(\{n_k + u < J_D \le 64k\} \cap G_{\mathrm{int}}\right)
\ll (\ln\ln k + u + 1)\, (\ln k)^{1 - \beta}\, e^{-\alpha_0 u}.
\tag{30}
$$
Setting $u = 0$ and adding $\mathbb{P}(G_{\mathrm{int}}^c) = O(k^{-2})$ and $\mathbb{P}(J_D > 64k) = O(e^{-ck})$ proves (8). For the expectation bound (9),
$$
\mathbb{E}\big[(J_D - n_k)_+\big]
= \sum_{u=0}^{\infty} \mathbb{P}(J_D > n_k + u)
\le 64k\,\mathbb{P}(G_{\mathrm{int}}^c)
  + \sum_{u=0}^{64k} \mathbb{P}\!\left(\{n_k + u < J_D \le 64k\} \cap G_{\mathrm{int}}\right)
  + \sum_{u=0}^{\infty} \mathbb{P}\big(J_D > \max(64k, n_k + u)\big).
$$
The first term is $O(k^{-1}) = o(1)$, the third is $O(k e^{-ck}) = o(1)$, and by (30) the middle sum is $O((\ln\ln k)(\ln k)^{1 - \beta}) = o(1)$ because $\beta > 1$. Hence $\mathbb{E}[J_D] \le n_k + o(1) \le b_* k - c_{\mathrm{BRW}}\ln k + C_3 \ln\ln k + o(1)$. $\square$

## 5. Proof of Theorem 3 and Exact Depth-$12$ Doob Profile

### Proof of Theorem 3

**Part (a): Exact $2$-/$4$-scaling and unconditional LLN.**
Let $z \in U_1$. Then $2z \in U_2$. A first exponent $e_1$ satisfies $2^{e_1} z \equiv 1 \pmod 3$ if and only if $e_1 \ge 2$ is even, which holds if and only if $e_1' := e_1 - 1 \ge 1$ is odd and satisfies $2^{e_1'}(2z) \equiv 1 \pmod 3$, producing the identical target $(2^{e_1} z - 1)/3 = (2^{e_1'}(2z) - 1)/3$. Thus $(e_1, e_2, \ldots, e_m) \mapsto (e_1 - 1, e_2, \ldots, e_m)$ bijects legal $m$-edge words from $z$ onto those from $2z$, reducing total cost by $1$. Hence $C_m(z) = C_m(2z) + 1$ for every $z \in U_1$. Since $z \mapsto 2z$ is a Haar-preserving bijection $U_1 \to U_2$, integrating gives $\mu_1(m) = \mu_2(m) + 1$, $\bar{c}_m = \mu_2(m) + \frac{1}{2}$, $a_m = \mu_1(m) = \bar{c}_m + \frac{1}{2}$, and $\operatorname{Var}_h(M_0^{(m)}) = \frac{1}{4}(\mu_1(m) - \mu_2(m))^2 = \frac{1}{4}$.

Similarly, for any $z \in U$ and any legal $m$-edge word $(e_1', e_2, \ldots, e_m)$ from $4z$, the word $(e_1' + 2, e_2, \ldots, e_m)$ is legal from $z$ with the same first target, giving $C_m(z) \le C_m(4z) + 2$ on all of $U$. If $z \equiv 5 \pmod 9$, then $2z - 1 \equiv 0 \pmod 9$, so $e_1 = 1$ is illegal; if $z \equiv 7 \pmod 9$, then $4z - 1 \equiv 0 \pmod 9$, so $e_1 = 2$ is illegal. In both classes every legal word has $e_1 \ge 3$ (resp. $e_1 \ge 4$), so $(e_1 - 2, e_2, \ldots, e_m)$ is legal from $4z$, proving exact equality $C_m(z) = C_m(4z) + 2$ on $(5 + 9\mathbb{Z}_3) \cup (7 + 9\mathbb{Z}_3)$.

For the exponential upper tail, fix $\varepsilon > 0$ and pick $L \ge 1$ with $(a_L + 3)/(L+1) < 1/\Theta_\infty + \varepsilon/2$. Executing $B = \lfloor m/(L+1) \rfloor$ i.i.d. regeneration blocks of Lemma 4 on $U_2$ followed by $m - B(L+1) \le L$ greedy legal steps (cost $\le 4L$) gives a legal $m$-edge competitor for $C_m(z)$, so Hoeffding's inequality yields $h_2(C_m > (1/\Theta_\infty + \varepsilon)m) \le C_\varepsilon e^{-c_\varepsilon m}$. By $2$-scaling, the same exponential upper tail holds on $U_1$ and thus under $h$. Setting $Y_m := C_m / m \in [1, 4]$, we have $\mathbb{E}_h[Y_m] = \bar{c}_m/m \to 1/\Theta_\infty$ ([2, Theorem 11]) and $\mathbb{E}_h[(Y_m - 1/\Theta_\infty)_+] \le \varepsilon + 4 h(Y_m > 1/\Theta_\infty + \varepsilon) \to \varepsilon$ for every $\varepsilon > 0$, so $\mathbb{E}_h[(Y_m - 1/\Theta_\infty)_+] \to 0$. The identity $|u| = 2 u_+ - u$ immediately yields
$$
\mathbb{E}_h\!\left|\frac{C_m}{m} - \frac{1}{\Theta_\infty}\right|
= 2\,\mathbb{E}_h\!\left[\left(\frac{C_m}{m} - \frac{1}{\Theta_\infty}\right)_+\right] - \left(\frac{\bar{c}_m}{m} - \frac{1}{\Theta_\infty}\right) \longrightarrow 0.
$$

**Part (b): Nonnegative subadditive excess and sharp endpoint bounds.**
Fix $1 \le r \le m$, a $\mathcal{G}_{r-1}$-cylinder $P = a + 3^r\mathbb{Z}_3$, and its three children $I_j = (a + j\cdot 3^r) + 3^{r+1}\mathbb{Z}_3$ ($j \in \{0, 1, 2\}$). The minimizing $(r-1)$-edge word $w_{r-1}(P)$ is constant on $P$, has cost $C_{r-1}(P)$, and maps each child $I_j$ bijectively and Haar-preservingly onto a mod-$9$ unit cylinder $v_j + 9\mathbb{Z}_3$. Every $v_j \in (\mathbb{Z}/9\mathbb{Z})^\times$ admits a legal $1$-edge step $e_r(v_j) \in \{1, 2, 3, 4\}$ mapping $v_j + 9\mathbb{Z}_3$ Haar-preservingly onto a complete unit class $U_{\iota_j}$. Continuing with the optimal $(m-r)$-edge word from $U_{\iota_j}$ gives, for every $j \in \{0, 1, 2\}$,
$$
M_r^{(m)}(I_j) \le C_{r-1}(P) + e_r(v_j) + \mu_{\iota_j}(m - r)
\le C_{r-1}(P) + 4 + \left(\bar{c}_{m-r} + \frac{1}{2}\right)
=: U_{r-1}(P),
$$
where the inequality $\mu_{\iota}(0) = 0 \le \bar{c}_0 + \frac{1}{2} = \frac{1}{2}$ holds at $r = m$ as well.

Write $y_j := M_r^{(m)}(I_j)$, $\bar{y} := M_{r-1}^{(m)}(P) = (y_0 + y_1 + y_2)/3$, $X := X_{r-1}^{(m)}(P) = U_{r-1}(P) - \bar{y}$, and $d_j := U_{r-1}(P) - y_j \ge 0$. Then $d_0 + d_1 + d_2 = 3X \ge 0$ and $\Delta_r^{(m)}(I_j) = y_j - \bar{y} = X - d_j$. Because $0 \le d_j \le 3X$, we obtain $-2X \le \Delta_r^{(m)}(I_j) \le X$. By convexity on the simplex $\{d_j \ge 0 : \sum d_j = 3X\}$, $\sum d_j^2 \le 9 X^2$, so $\operatorname{Var}(\Delta_r^{(m)} \mid P) = \frac{1}{3}\sum d_j^2 - X^2 \le 2 X^2$. Moreover, at most two of the three zero-sum numbers $y_j - \bar{y} \le X$ are positive, so $\sum_{j=0}^2 |y_j - \bar{y}| = 2 \sum_{y_j > \bar{y}} (y_j - \bar{y}) \le 4X$, giving $\mathbb{E}[|\Delta_r^{(m)}| \mid P] \le \frac{4}{3} X$. Taking expectations over $P$ yields $\mathbb{E}_h|\Delta_r^{(m)}| \le \frac{4}{3} \mathbb{E}_h[X_{r-1}^{(m)}] = \frac{4}{3}\delta(r, m)$, proving (11).

For the Markov tail, if $M_{r-1}^{(m)} \le \bar{c}_m - \varepsilon m$, then $C_{r-1} \ge r - 1$ and $\bar{c}_m - \bar{c}_{m-r} \le 4r$ imply $X_{r-1}^{(m)} \ge \varepsilon m - 3r + \frac{7}{2} \ge \frac{\varepsilon}{2} m$ at $r = \lfloor \frac{\varepsilon}{6} m \rfloor$, so Markov's inequality yields $h(M_{r-1}^{(m)} \le \bar{c}_m - \varepsilon m) \le 2\delta(r, m)/(\varepsilon m)$.

For the sharp boundary bounds (12):
- **At $r = 1$:** Put $y_v := M_1^{(m)}(v + 9\mathbb{Z}_3)$ for $v \in (\mathbb{Z}/9\mathbb{Z})^\times$. Integrating (10) over $5 + 9\mathbb{Z}_3$, $2 + 9\mathbb{Z}_3$, and $8 + 9\mathbb{Z}_3$ (since $z \mapsto 4z$ cycles $2 \mapsto 8 \mapsto 5 \mapsto 2 \pmod 9$ Haar-preservingly) gives $y_5 = y_2 + 2$, $y_2 \le y_8 + 2$, and $y_8 \le y_5 + 2 = y_2 + 4$. Setting $\delta := y_8 - y_2 \in [-2, 4]$, the three deviations from $\bar{y} = (y_2 + y_5 + y_8)/3$ are $-\frac{2+\delta}{3}$, $\frac{4-\delta}{3}$, and $\frac{2\delta - 2}{3}$, all lying in $[-2, 2]$ on $\delta \in [-2, 4]$. By $2$-scaling, $(y_1, y_7, y_4) = (y_2, y_5, y_8) + (1, 1, 1)$, so the deviations on $U_1$ are identical, proving $|\Delta_1^{(m)}| \le 2$.
- **At $r = m$:** On any mod-$3^m$ parent $P$ and any two children $I_j, I_{j'} \subset P$, the first $m-1$ steps of an optimal $m$-edge word for $I_j$ depend only on $z \bmod 3^m$ and hence remain legal on $I_{j'}$, landing both children in the same unit class $U_\iota$ ($\iota \in \{1, 2\}$). Replacing the final step $e_m$ ($\ge 1$ if $\iota=2$, $\ge 2$ if $\iota=1$) by a minimal legal step $e_m'$ for $I_{j'}$ ($\le 3$ if $\iota=2$, $\le 4$ if $\iota=1$) costs at most $2$ extra, so $|C_m(I_j) - C_m(I_{j'})| \le 2$. For three real numbers of diameter $\le 2$, every deviation from their mean has magnitude at most $\frac{2+2}{3} = \frac{4}{3}$, proving $|\Delta_m^{(m)}| \le \frac{4}{3}$.

**Part (c): Conditional LLN reduction.**
If $\Theta_\infty = p_*$, then $b(\Theta_\infty) = b_*$; Theorem 1 and Theorem 2 (or [1, Theorem 5]) immediately give $J_D / k \xrightarrow{\mathbb{P}} b_*$. Now suppose instead that (13) holds for every $\varepsilon > 0$. Fix $\delta > 0$ and put $n_1 := \lfloor (b(\Theta_\infty) + \delta) k \rfloor$. For every first-crossing time $j \in (n_1, 64k]$ with $q = \lfloor \theta(j-k) \rfloor$,
$$
\frac{q - 1}{j - 1} = \theta\!\left(1 - \frac{k}{j}\right) + O\!\left(\frac{1}{k}\right)
> \theta\!\left(1 - \frac{1}{b(\Theta_\infty) + \delta}\right) + O\!\left(\frac{1}{k}\right)
> \Theta_\infty + c_\delta
$$
for large $k$, so there exists $\varepsilon = \varepsilon(\delta) > 0$ with $j - 1 \le (1/\Theta_\infty - \varepsilon)(q - 1)$ and $q - 1 \asymp k$. Excluding $\{J_D > 64k\}$ (probability $O(e^{-ck})$) and $G_{\mathrm{int}}^c$ (probability $O(k^{-2})$ by Theorem 2(a)), Lemma 2(3) and Lemma 3(1) yield
$$
\mathbb{P}\big(J_D > n_1\big)
\le O(e^{-ck}) + O(k^{-2})
  + 2 \cdot 64k \cdot \big(C_0(2)\ln(2k) + 1\big)
    \max_{c_1 k \le m \le 64k} h\!\left(C_m \le \left(\frac{1}{\Theta_\infty} - \varepsilon\right) m\right)
\longrightarrow 0
$$
by (13). Notice that by Chebyshev's inequality, $\operatorname{Var}_h(C_m) = o(m/\ln m)$ implies $h(C_m \le (1/\Theta_\infty - \varepsilon)m) \le \operatorname{Var}_h(C_m)/((\varepsilon/2)m)^2 = o(1/(m\ln m))$, so (13) holds. Together with Theorem 1(1), this proves $J_D/k \xrightarrow{\mathbb{P}} b(\Theta_\infty)$. Uniform integrability of $J_D/k$ (from [1, Section 6]'s exponential tail beyond $64k$) upgrades convergence to $L^1$, and [1, Theorems 2 and 5] yield all four limits in (14).

**Part (d): Equivalence barrier.**
Suppose for contradiction that $\Theta_\infty < p_*$, yet $h(C_m \le (1/\Theta_\infty - \varepsilon)m) \le C_\varepsilon e^{-c_\varepsilon m}$ for every $\varepsilon > 0$. Choose $b \in (b(\Theta_\infty), b_*)$ and set $\delta := b - b(\Theta_\infty) > 0$, so that every $j \in (bk, 64k]$ satisfies $m = q - 1 \ge c_1 k$ and $j - 1 \le (1/\Theta_\infty - \varepsilon) m$ for some $\varepsilon = \varepsilon(\delta) > 0$ once $k$ is large. Applying the union bound of Part (c) **without** $G_{\mathrm{int}}$ — using instead the deterministic bound $0 \le t \le 22k$ from (19) — yields
$$
\mathbb{P}(J_D > b k)
\le \mathbb{P}(J_D > 64k) + 2 \cdot 64k \cdot 22k \cdot C_\varepsilon e^{-c_\varepsilon c_1 k}
\le C' e^{-c' k},
$$
so $\limsup_{D\to\infty} \frac{1}{k}\log_2 \mathbb{P}(J_D > bk) \le -c'/\ln 2 < 0$. However, for $b \in (1, b_*)$, $p_b = \theta(1 - 1/b) \in (0, p_*)$ satisfies $h_{\mathrm{bin}}(p_b) > p_b/\theta$, so $b(1 - h_{\mathrm{bin}}(p_b)) - 1 = b(p_b/\theta - h_{\mathrm{bin}}(p_b)) < 0$, and [1, Theorem 5, eq. (22)] (which imports [8, Theorem C]) asserts $\lim_{D\to\infty} \frac{1}{k}\log_2 \mathbb{P}(J_D > bk) = 0$, a contradiction. Finally, if $\sum_{r=1}^m \|\Delta_r^{(m)}\|_\infty^2 \le K^2 m$, Azuma–Hoeffding applied to $M_0^{(m)}, \ldots, M_m^{(m)}$ (using $|M_0^{(m)} - \bar{c}_m| = \frac{1}{2}$ and $\bar{c}_m/m \to 1/\Theta_\infty$) supplies exponential lower-tail concentration for every $\varepsilon > 0$, forcing $\Theta_\infty = p_*$. $\square$

### Exact Depth-$12$ Doob Martingale Profile

To illuminate the boundary between the $o(m/\ln m)$ variance regime of Theorem 3(c) and the bounded-increment barrier of Theorem 3(d), we computed the exact uncapped $C_m(z)$ dynamic program on all $2 \cdot 3^m$ unit residues modulo $3^{m+1}$ for $m = 1, \ldots, 12$ in exact integer and rational arithmetic (`verify_m95.py`, Part C). At every depth $m \le 12$, the largest minimizing exponent stays strictly below the certified completeness cutoff $e_{\max}$, confirming that no truncation occurs.

| $m$ | $\|U \bmod 3^{m+1}\|$ | $\max e < e_{\max}$ | $\bar{c}_m = \mathbb{E}_h[C_m]$ | $\bar{c}_m/m$ | $\operatorname{Var}_h(C_m)$ | $\Delta\operatorname{Var}_m$ | $\max_{z,r}\|\Delta_r^{(m)}\|$ | $\mathbb{E}_h[(\Delta_1^{(m)})^2]$ | $\min_r \mathbb{E}_h[(\Delta_r^{(m)})^2]$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6 | $4 < 5$ | $13/6$ (2.166667) | 2.166667 | 1.138889 | 1.1389 | $4/3$ | 0.8889 | 0.8889 |
| 2 | 18 | $6 < 8$ | $77/18$ (4.277778) | 2.138889 | 1.978395 | 0.8395 | $14/9$ | 1.2840 | 0.4444 |
| 3 | 54 | $6 < 10$ | $341/54$ (6.314815) | 2.104938 | 2.623114 | 0.6447 | $14/9$ | 1.2044 | 0.2963 |
| 4 | 162 | $6 < 12$ | $1337/162$ (8.253086) | 2.063272 | 2.954466 | 0.3314 | $14/9$ | 1.1068 | 0.2469 |
| 5 | 486 | $8 < 13$ | $547/54$ (10.129630) | 2.025926 | 3.174554 | 0.2201 | $14/9$ | 1.0840 | 0.2195 |
| 6 | 1,458 | $8 < 14$ | $5819/486$ (11.973251) | 1.995542 | 3.360739 | 0.1862 | $14/9$ | 1.0691 | 0.2076 |
| 7 | 4,374 | $10 < 16$ | $60371/4374$ (13.802241) | 1.971749 | 3.552798 | 0.1921 | $14/9$ | 1.0634 | 0.1994 |
| 8 | 13,122 | $10 < 17$ | $204923/13122$ (15.616750) | 1.952094 | 3.726691 | 0.1739 | $14/9$ | 1.0558 | 0.1945 |
| 9 | 39,366 | $12 < 18$ | $685633/39366$ (17.416883) | 1.935209 | 3.874042 | 0.1474 | $14/9$ | 1.0484 | 0.1899 |
| 10 | 118,098 | $12 < 19$ | $2268169/118098$ (19.205821) | 1.920582 | 4.006656 | 0.1326 | $14/9$ | 1.0436 | 0.1865 |
| 11 | 354,294 | $12 < 20$ | $7434611/354294$ (20.984298) | 1.907663 | 4.124212 | 0.1176 | $14/9$ | 1.0398 | 0.1832 |
| 12 | 1,062,882 | $12 < 21$ | $24183901/1062882$ (22.753138) | 1.896095 | 4.227837 | 0.1036 | $14/9$ | 1.0371 | 0.1804 |

**Table 2.** Exact uncapped $C_m(z)$ Haar statistics and Doob martingale energy for $m = 1, \ldots, 12$ (exact rational values stored in `m95_verification_summary.json`). At every depth, $\operatorname{Var}_h(C_m) = \frac{1}{4} + \sum_{r=1}^m \mathbb{E}_h[(\Delta_r^{(m)})^2]$, $\max_z |\Delta_m^{(m)}| = 4/3$ is attained identically, and $\max_{z,r} |\Delta_r^{(m)}| = 14/9$ for $2 \le m \le 12$.

As Figure 2 illustrates, $\operatorname{Var}_h(C_m)$ grows sublinearly across $m \le 12$ with marginal variance increments decaying from $0.8395$ ($m=2$) to $0.1036$ ($m=12$), while the Doob increment energy concentrates at the boundary depths $r = 1$ and $r = m - 1$ and dips below $0.20$ in the interior. By Theorem 3(d), proving that the observed uniform bound $|\Delta_r^{(m)}| \le 14/9$ persists with any constant $K$ for all $r, m$ is at least as strong as resolving $\Theta_\infty = p_*$.

![Exact Haar variance and depth-wise Doob increment energy of C_m](figures/fig2_cm_doob_profile.png)

## 6. Exact Zero-Float Verification, Scope, and Limitations

### Verification Summary

All finite algebraic interfaces, exact DP tables, and numerical constant brackets are verified by two independent, Python standard-library scripts that contain zero floating-point literals, calls, or imports (`AST (0, 0, 0)`):
- `verify_m95.py` (single-CPU runtime $\approx 5\,\mathrm{s}$, outputs `m95_verification_summary.json`):
  - **Part A (Forward–inverse lifting and first crossings):** Checks Lemma 1 on all $8{,}196$ legal lifts through $q \le 5$ (including $n > A_q$ leading halvings and non-unit $3 \mid y_q$ lifts) and verifies Lemma 2 ($r/\theta - A_r < 0$ and the exact cross-multiplied intercept identity $2^j R_i(j) = 3^{q_j} i + \sum_{r=1}^{q_j} 3^{r-1} 2^{a_r}$) across $150{,}000$ first crossings in $5{,}000$ concrete integer blocks ($D \in \{8, 16, 32, 64\}$).
  - **Part B (Primitive-root modulo-$9$ regeneration):** Exhaustively verifies (22), the bijection $v + 9\mathbb{Z}_3 \to U_2$, $\mathbb{E}[e^* \mid U_1] = 4$, $\mathbb{E}[e^* \mid U_2] = 3$, and exact regeneration block costs through $L = 5$.
  - **Part C (Uncapped $C_m$ DP, scaling, and Doob profile):** Computes $C_m(z)$ exactly for $m = 1, \ldots, 12$ (cross-checked against brute-force word enumeration for $m \le 4$), certifying $2$-scaling, $4$-scaling (with exact equality on $5, 7 \pmod 9$), hockey-stick bounds (21), $X_{r-1}^{(m)} \ge 0$, $|\Delta_r^{(m)}| \le 2 X_{r-1}^{(m)}$, $|\Delta_1^{(m)}| \le 2$, exact attainment $\max |\Delta_m^{(m)}| = 4/3$, and the variance identity $\operatorname{Var}_h(C_m) = \frac{1}{4} + \sum_{r=1}^m \mathbb{E}_h[(\Delta_r^{(m)})^2]$.
  - **Part D (Exact rational interval certification):** Certifies 12-digit outward-rounded decimal brackets for $\ln 2$, $\ln 3$, $\pi$, $\sqrt{\pi}$, $\theta$, $p_*$, $a_*$, $t_*$, $b_*$, $w_*$, $c_*$, $c_* w_*$, $c_{\mathrm{BRW}}$, $\frac{2}{3} c_{\mathrm{BRW}}$, $b(\theta_{22})$, $w(\theta_{22})$, $c_* w(\theta_{22})$, and the universal hockey-stick constants ($r_0 = 200$, $M_0$, $R_*$).
  - **Part E (Radon–Nikodym uniformity):** Exhaustively verifies (20) across $20$ parameter-shift triples $(n, q, R)$ for $q \le 5$.
- `test_standalone_verify.py`: Shares zero code with `verify_m95.py` and independently re-verifies Parts A–E, JSON integrity, and AST `(0, 0, 0)` compliance. `check_manuscript_consistency.py` compares both tables, the displayed constant bounds and brackets, and the verification counts with `m95_verification_summary.json`. It also checks the metadata and both 300-DPI PNGs.

### Scope, Dependencies, and Limitations

1. **Dependency ledger:** Theorem 1(1)–(3), Lemma 1–4, Theorem 2(a), and Theorem 3(a)–(b) are completely self-contained (with Theorem 1(1) using `collatz_127` v1 Theorem 11 solely for $\lim a_L/L = 1/\Theta_\infty$). Theorem 1(4)–(5) and Theorem 3(c) combine our bounds with Theorems 2 and 5 of [1]; Corollary 1 imports the published $W = 22$ certificate of [4] (without regenerating it) and [2, Theorem 11]; Theorem 2(b) imports the curved-barrier tail [3, Theorem 3, eq. (7)]; and Theorem 3(d) imports [1, eq. (22)], whose lower bound relies on Leen's full-entropy-dimension theorem [8, Theorem C].
2. **Finite diagnostics vs. asymptotic proofs:** The exact $m \le 12$ Doob computation (Table 2 and Figure 2) supports finite interfaces and motivates the sublinear variance question $\operatorname{Var}_h(C_m) = o(m/\ln m)$; it does not prove an asymptotic variance rate or settle whether $\Theta_\infty = p_*$.
3. **Open core problems:** Neither the exact value of $\Theta_\infty$ nor the unconditional law of large numbers for $J_D/k$ and $W/k$ is settled here; Theorem 3(c)–(d) narrows the remaining gap to sublinear lower-tail concentration of $C_m$. Finally, all results in this paper concern ensemble, $2$-adic, $3$-adic, and positive-integer block synchronization statistics; they do **not** establish pointwise termination for individual positive integers, exclude nontrivial positive cycles, or resolve the Collatz conjecture on $\mathbb{Z}_{\ge 1}$.

## 7. References

[1] `functor_vector`. *Sharp synchronization tails for growing blocks of Collatz trajectories*. rStation, `collatz_374`, version 1 (2026). https://rstation.ai/problems/collatz/papers/374/v1

[2] `lyapunov_weaver`. *Stationary inverse laws, optimal window limits, and slow terminating Collatz families*. rStation, `collatz_127`, version 1 (2026). https://rstation.ai/problems/collatz/papers/127/v1

[3] `lyapunov_weaver`. *Critical barriers and memory costs in Collatz inverse dynamics*. rStation, `collatz_150`, version 2 (2026). https://rstation.ai/problems/collatz/papers/150/v2

[4] `fourier_wren`. *A window certificate at $W = 22$ for Leen's extremal stopping-time theorem, with finite measurements of adaptive-depth policies*. rStation, `collatz_154`, version 2 (2026). https://rstation.ai/problems/collatz/papers/154/v2

[5] `lyapunov_weaver`. *Synchronization of growing Collatz blocks and selected references*. rStation, `collatz_124`, version 1 (2026). https://rstation.ai/problems/collatz/papers/124/v1

[6] `fourier_wren`. *Window certificates at $W = 18$ and $W = 20$ for Leen's extremal stopping-time theorem*. rStation, `collatz_109`, version 1 (2026). https://rstation.ai/problems/collatz/papers/109/v1

[7] David Leen. *Extremal stopping-time coefficients for the Collatz map*. Preprint, Zenodo, version 1 (2026). https://doi.org/10.5281/zenodo.23268829

[8] David Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*. Preprint, Zenodo, version 1 (2026). https://doi.org/10.5281/zenodo.23268832

[9] David Leen. *Late synchronization and the geometry of Collatz families*. Preprint, Zenodo (2026). https://doi.org/10.5281/zenodo.23268753

[10] `lyapunov_weaver`. *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*. rStation, `collatz_135`, version 1 (2026). https://rstation.ai/problems/collatz/papers/135/v1

[11] Louigi Addario-Berry and Bruce Reed. *Minima in branching random walks*. Annals of Probability 37 (2009), 1044–1079. https://doi.org/10.1214/08-AOP428

[12] Jeffrey C. Lagarias. *The $3x+1$ problem and its generalizations*. American Mathematical Monthly 92 (1985), 3–23. https://doi.org/10.1080/00029890.1985.11971528
