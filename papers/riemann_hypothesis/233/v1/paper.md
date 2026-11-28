# Variation-Free, Parameter-Uniform Upper Caps for Knausgård's Composite $N_{s\cup 0}/N$ and Distinct-Zero $N_d/N$ Schemes

## 1. Problem and contribution

Let $N(T)$ count the nontrivial zeros $\rho = \beta + i\gamma$ of the Riemann zeta function $\zeta(s)$ with $0 < \gamma \leq T$ according to multiplicity, let $N_d(T)$ count the distinct zeros among them, and let $N_{s\cup 0}(T)$ count the nontrivial zeros (with multiplicity) that are either simple or lie on the critical line $\operatorname{Re}(s) = 1/2$. Building on the unconditional second-moment pair-correlation asymptotic of Baluyot, Goldston, Suriajaya, and Turnage-Butterbaugh, Knausgård [1] introduced a deterministic certificate framework converting Montgomery's pair-correlation functional on even probability densities $f \in L^2([-1/2, 1/2])$ into unconditional lower bounds for $N_d(T)/N(T)$ ([1, Theorem 3.2]) and for $N_{s\cup 0}(T)/N(T)$ ([1, Theorem 6.2(b)]).

Recent work has rapidly pushed both primal lower bounds and dual method ceilings:
- On the primal side, Paper 149 [2] introduced $2\times 2$ matrix Cohn–Elkies Fourier certificates, Paper 178 [4] crossed $84\%$ distinct zeros ($0.840002554868691$ at $c = 392/125 = 3.136$) and proved a rank-one scalar reduction certifying $\liminf_{T\to\infty} N_{s\cup 0}(T)/N(T) \geq 0.889833041448515$, and Paper 226 [5] advanced the distinct-zero lower bound to $0.840015526789$ at $c = 3.306$.
- On the dual (method-cap) side, Paper 151 [3] proved a variation-free any-window cap ($0.6739979$) for Knausgård's critical-line simple-zero scheme ($N_0^s/N$), while Paper 226 [5] resolved the $\alpha_0(w) \leq 0$ Cauchy–Schwarz obstruction for the distinct-zero scheme ($N_d/N$) via $r_k \geq 0$ stabilization, proving variation-free any-window caps of $< 0.8514989$ for $c \geq 3.35$ and $< 0.8606391$ for $c \geq 3.30$.

Two natural gaps remained completely open:
1. **No any-window cap existed at all for Knausgård's composite $N_{s\cup 0}(T)/N(T)$ scheme ([1, Theorem 6.2(b)]).**
2. **The variation-free distinct-zero caps of Paper 226 [5] required $c \geq 3.30$** (because $r_k$-stabilization relies on $R_k(c) = 4c - 2 - c^2$ being decreasing for $c \geq 2$ and becoming large as $c \downarrow 2$), leaving the regime $c < 3.30$—in particular Paper 178's $c = 3.136$—uncovered.

We resolve both gaps simultaneously with exact rational, dual-certified periodic-state laws that require **no total-variation restriction**, **no restriction on the window or convex mixture**, and **no lower-bound restriction on $c$ (or $t$)**:

**Theorem 1 (Variation-free, parameter-uniform upper cap for Knausgård's composite $N_{s\cup 0}/N$ scheme).** *Let $f \in L^2([-1/2, 1/2])$ be any even probability density ($f \geq 0$, $\int_{-1/2}^{1/2} f(u)\,du = 1$, with no total-variation hypothesis), or any convex mixture replacing $R = f * f$ by $\sum_a p_a (f_a * f_a)$ ($p_a \geq 0$, $\sum_a p_a = 1$). Let $(x_1, x_2, b)$ ($b \geq 0$) satisfy the unclipped periodic-state inequality (1) for $f$ (which holds for every valid Knausgård certificate at any $c \geq 0$), and let $t \in \mathbb{R}$ satisfy $4t - t^2 \geq 2 + 2x_1$ and $e_0(t) > 1 + x_1$ where $e_0(t) = 2t - \frac{1}{4}t^2$. (This strictly relaxes [1, Theorem 6.2(b)], which additionally requires $t \geq c$ and $2 - 2x_1 + x_2 \geq 0$.) Then the resulting method bound satisfies*

$$\mathcal{Q}_{s\cup 0}(x_1, b; t) = \frac{e_0(t) - C(f) - b}{e_0(t) - 1 - x_1} < 0.8906469,$$

*uniformly over all $c \geq 0$, all admissible $t \in \mathbb{R}$, all even $L^2$ windows $f$, and all convex mixtures.*

This places Knausgård's entire composite $N_{s\cup 0}/N$ scheme within **$8.14 \times 10^{-4}$** of Paper 178's unconditional primal lower bound ($0.889833041448515$) [4].

**Theorem 2 (Unrestricted all-$c$, variation-free upper cap for Knausgård's distinct-zero $N_d/N$ scheme).** *Let $f \in L^2([-1/2, 1/2])$ be any even probability density or convex mixture as in Theorem 1, and let $(x_1, x_2, b)$ satisfy (1) together with the algebraic hypotheses $b \geq 0$, $\mu = 2 - 2x_1 + x_2 > 0$, and $r_h = 6c - 7 - c^2 + x_1 - 2x_2 \geq 0$ for any real parameter $c \in \mathbb{R}$ (strictly relaxing [1, Theorem 3.2], which operates on $c > 2$ and additionally enforces $\nu, r_k \geq 0$; in particular this covers $c < 3.30$ and Paper 178's $c = 3.136$). Then*

$$\mathcal{Q}_d(x_1, x_2, b) = \frac{3 - C(f) + x_2 - x_1 - b}{2 - 2x_1 + x_2} < 0.8797298.$$

Combined with Paper 226 [5, Theorem 1], this yields a complete variation-free, any-window, any-mixture upper-cap landscape across all $c \in \mathbb{R}$: $< 0.8797298$ for all $c \in \mathbb{R}$, $< 0.8606391$ for $c \geq 3.30$, and $< 0.8514989$ for $c \geq 3.35$. Both theorems bound the output of Knausgård's certificate schemes, not the true zero proportions of $\zeta(s)$.

---

## 2. Structural mechanisms

The two theorems exploit distinct, exact algebraic mechanisms that bypass the $\alpha_0(w) \leq 0$ Cauchy–Schwarz barrier identified in [4, Proposition 4] and [5, Proposition 1]:

1. **Exact rational tangent linearization for $N_{s\cup 0}/N$ (Theorem 1).** From $4t - t^2 \geq 2 + 2x_1$ we obtain $x_1 \leq 1$ and, for $x_1 \in [-1, 1]$, $e_0(t) \leq E(x_1) := \frac{5}{2} + \frac{1}{2}x_1 + \sqrt{2 - 2x_1}$. Because $E$ is strictly concave on $[-1, 1]$ and $e_0(t) = 4 - \frac{1}{4}(t-4)^2 \leq 4$ for all $t \in \mathbb{R}$, linearizing $E$ at the rational point $x_0 = \frac{7}{128}$ (where $\sqrt{2 - 2x_0} = \frac{11}{8}$ is exact rational) gives a global affine majorant $e_0(t) \leq \frac{689}{176} - \frac{5}{22}x_1$ valid for **every $t \in \mathbb{R}$ and every $x_1 \leq 1$**. Substituting this into $\mathcal{Q}_{s\cup 0} \geq \bar{q}$ eliminates $t$ and $x_2$ completely and reduces the dual to an **unlabelled $\{1\}$-crystal law** with total periodic density $\lambda_1 = (1 + \frac{5}{22})\bar{q} - \frac{5}{22} \approx 0.8658 < 1$. By Cauchy–Schwarz ($\sum_k w_k n_{1,k}^2 / P_k \geq \lambda_1^2 / W$ with $W = \sum_k w_k P_k \leq 1$), the Dirac diagonal satisfies $\delta_0 = 1 - \sum_k w_k n_{1,k}^2 / P_k \leq 1 - \lambda_1^2 / W \leq 1 - \lambda_1^2 \approx 0.2504$; thus having $\lambda_1 < 1$ strictly removes the unit-density obstruction ($\delta_0 \leq 0$), making positive-definite atomic operators achievable (our concrete law attains $\delta_0 \approx 0.2491$ and a certified Toeplitz spectral floor $\lambda_A \geq 0.106$, proved directly by the outward-rounded matrix certificates in Section 6).
2. **Uniform $r_h$-stabilization across all $c \in \mathbb{R}$ for $N_d/N$ (Theorem 2).** In [5], breaking the unit-density barrier $\sum_k w_k (n_{1,k} + 2n_{2,k}) = 1$ via $r_k = 4c - 2 - c^2 - 2x_1 \geq 0$ required a lower cutoff $c \geq c_0$ because $4c - 2 - c^2 = 2 - (c - 2)^2$ approaches $2$ as $c \downarrow 2$. By contrast, Knausgård's mandatory side inequality $r_h = 6c - 7 - c^2 + x_1 - 2x_2 \geq 0$ has $c$-term $R_h(c) := 6c - 7 - c^2 = 2 - (c - 3)^2 \leq 2$ **uniformly for all $c \in \mathbb{R}$**, achieving its global maximum at $c = 3$. Adding a nonnegative multiplier $\eta_h > 0$ on $r_h \geq 0$ shifts the dual balance to $\sum_k w_k n_{1,k} - \eta_h = 2\bar{s} - 1$ and $\sum_k w_k n_{2,k} + 2\eta_h = 1 - \bar{s}$, which lowers the total periodic zero density to $\sum_k w_k (n_{1,k} + 2n_{2,k}) = 1 - 3\eta_h < 1$ (a $50\%$ stronger density reduction per unit multiplier than $r_k$'s $1 - 2\eta$) uniformly for every $c \in \mathbb{R}$.

---

## 3. Preliminaries: Unclipped periodic-state inequality and $L^2$ cell discretization

Following [1, §3], [3, §4], and [5, §4], let $f \in L^2(I)$ ($I = [-1/2, 1/2]$) be an even probability density with $K = \widehat{f}$, $R = f * f$ supported on $[-1, 1]$, and $C(f) = R(0) + 2\int_0^1 \alpha R(\alpha)\,d\alpha$. Any valid Knausgård certificate $(x_1, x_2, b)$ ($b \geq 0$) for $(f, c)$ satisfies the finite-set lower bound $\operatorname{tr}\varphi_c(G_\varepsilon) - \operatorname{tr}D^2 \geq x_1 n_1 + x_2 n_2 - b\,\operatorname{spread}(Y) - \omega(\varepsilon)l - C_2$. Since $\varphi_c(u) = u^2 - (u - c)_+^2 \leq u^2$ for all $u \in \mathbb{R}$ and $c \geq 0$, applying this to $N$-period truncations of any periodic $\{1, 2\}$-crystal $(P_k, Y_k, D_k)$ with $n_{1,k}$ simple points ($d=1$), $n_{2,k}$ double points ($d=2$), letting $\varepsilon \downarrow 0$ and then $N \to \infty$, and bounding the lower-semicontinuous periodized kernel by its finite Poisson Fourier series (see [5, §4.1]) gives the unclipped periodic-state inequality

$$E_k^{\mathrm{Pois}}(f) - (n_{1,k} + 4n_{2,k}) \geq x_1 n_{1,k} + x_2 n_{2,k} - b P_k, \tag{1}$$

where $E_k^{\mathrm{Pois}}(f) := \frac{1}{P_k}\sum_{|\nu| < P_k} R(|\nu|/P_k)\bigl|S_\nu^{(k)}\bigr|^2$ and $S_\nu^{(k)} = \sum_{j=1}^{l_k} d_j e^{2\pi i \nu y_j / P_k}$.

To certify positivity of a quadratic functional of the form

$$\phi(f) = C(f) - \sum_{k=1}^K w_k E_k^{\mathrm{Pois}}(f) - \Gamma = \iint_{I^2} f(u)f(v)\,\kappa(u - v)\,du\,dv$$

over all even $f \in L^2(I)$ with $f \geq 0$, $\int_I f = 1$ (and hence over all convex mixtures $\sum_a p_a (f_a * f_a)$, since $\phi$ is affine in $R = f * f$ on $\{\int R = 1\}$), choose an integer $L$ divisible by every $P_k$ (here $L = 420$, $h = 1/L$) and decompose $f$ on the $L$ cells of width $h$ into cell averages $G_j \geq 0$ ($\sum_j G_j = 1$) and zero-mean fluctuations $F_j^\perp \in L^2([0, h))$. Let $A$ be the $L\times L$ symmetric Toeplitz matrix of atomic weights ($A_{jl} = a_{|j-l|}$, where $a_0 = 1 - \sum_k \frac{w_k}{P_k}|S_0^{(k)}|^2$ and $a_{\nu L/P_k} = -\sum_{k : P_k \mid L} \frac{w_k}{P_k}|S_\nu^{(k)}|^2$ for $1 \leq \nu < P_k$). As proved in [3, §4] and [5, §4.3]:

**Lemma 1 (Exact $L^2$ cell-discretization lower bound).** *If $A \succeq \lambda_A I$ with $\lambda_A > 0$, then for every even $f \in L^2(I)$ with $f \geq 0$ and $\int_I f = 1$,*

$$\phi(f) \geq G^\top M G - \frac{h^2}{12\lambda_A}, \qquad M := \frac{1}{h}A + T, \quad T_{jl} := |j - l|h - \Gamma. \tag{2}$$

*In particular, if $M - \mu_0 \mathbf{1}\mathbf{1}^\top \succeq 0$ for some $\mu_0 > h^2/(12\lambda_A)$, then $\phi(f) \geq \mu_0 - h^2/(12\lambda_A) > 0$ uniformly over all even probability densities $f \in L^2(I)$ and all convex mixtures thereof.*

---

## 4. Proof of Theorem 1 (Composite $N_{s\cup 0}/N$ cap)

### 4.1. Global affine majorant for $e_0(t)$

**Lemma 2 (Exact rational tangent bound).** *For every $t \in \mathbb{R}$ and $x_1 \in \mathbb{R}$ satisfying $4t - t^2 \geq 2 + 2x_1$,*

$$e_0(t) := 2t - \frac{1}{4}t^2 \leq A_0 - \alpha_0 x_1, \qquad A_0 = \frac{689}{176}, \quad \alpha_0 = \frac{5}{22}. \tag{3}$$

*Proof.* Since $4t - t^2 = 4 - (t - 2)^2 \leq 4$, the hypothesis $4t - t^2 \geq 2 + 2x_1$ forces $x_1 \leq 1$.
- **Case 1 ($x_1 \in [-1, 1]$):** The inequality $(t - 2)^2 \leq 2 - 2x_1$ implies $t \leq 2 + \sqrt{2 - 2x_1} \leq 4$. Since $e_0(t) = 4 - \frac{1}{4}(t - 4)^2$ is strictly increasing on $(-\infty, 4]$, we have
  $$e_0(t) \leq e_0\!\left(2 + \sqrt{2 - 2x_1}\right) = \frac{5}{2} + \frac{1}{2}x_1 + \sqrt{2 - 2x_1} =: E(x_1).$$
  On $(-1, 1)$, $E''(x_1) = -(2 - 2x_1)^{-3/2} < 0$, so $E$ is strictly concave on $[-1, 1]$ and lies below its tangent line at $x_0 = \frac{7}{128} = 0.0546875 \in (-1, 1)$ (chosen near Paper 178's active $x_1 \approx 0.055$ so that $\sqrt{2 - 2x_0} = \sqrt{121/64} = \frac{11}{8}$ is exact rational). Computing directly,
  $$E'(x_0) = \frac{1}{2} - \frac{1}{\sqrt{2 - 2x_0}} = \frac{1}{2} - \frac{8}{11} = -\frac{5}{22} = -\alpha_0, \qquad E(x_0) = \frac{5}{2} + \frac{7}{256} + \frac{11}{8} = \frac{999}{256},$$
  $$A_0 = E(x_0) + \alpha_0 x_0 = \frac{999}{256} + \frac{5}{22}\cdot\frac{7}{128} = \frac{11024}{2816} = \frac{689}{176}.$$
  Hence $e_0(t) \leq E(x_1) \leq A_0 - \alpha_0 x_1$ for all $x_1 \in [-1, 1]$.
- **Case 2 ($x_1 < -1$):** For every $t \in \mathbb{R}$, $e_0(t) = 4 - \frac{1}{4}(t - 4)^2 \leq 4$, whereas
  $$A_0 - \alpha_0 x_1 > A_0 + \alpha_0 = \frac{689}{176} + \frac{40}{176} = \frac{729}{176} = 4.142045\ldots > 4 \geq e_0(t).$$
Thus (3) holds unconditionally for all $t \in \mathbb{R}$ and all $x_1$ with $4t - t^2 \geq 2 + 2x_1$. $\square$

### 4.2. Reduction to an unlabelled periodic-state law

Let $\bar{q} \in (0, 1)$, and set $\lambda_1 := (1 + \alpha_0)\bar{q} - \alpha_0 = \bar{q} - (1 - \bar{q})\alpha_0$ and $K_0 := A_0 + \alpha_0 = \frac{729}{176}$. Choose a finite collection of unlabelled $\{1\}$-crystals ($d_j \equiv 1$, $n_{2,k} = 0$) with weights $w_k > 0$ satisfying

$$\sum_{k=1}^K w_k P_k \leq 1, \qquad \sum_{k=1}^K w_k n_{1,k} = \lambda_1. \tag{4}$$

For each $k$, inequality (1) with $n_{2,k} = 0$ reads $(1 + x_1)n_{1,k} - b P_k \leq E_k^{\mathrm{Pois}}(f)$. Weighting by $w_k > 0$ and adding $(1 - \sum_k w_k P_k)(-b \leq 0)$ gives $\lambda_1(1 + x_1) - b \leq \sum_k w_k E_k^{\mathrm{Pois}}(f)$. Combining this with Lemma 2 (using $1 - \bar{q} > 0$) yields

$$(1 - \bar{q})e_0(t) + \bar{q}(1 + x_1) - C(f) - b \leq (1 - \bar{q})(A_0 - \alpha_0 x_1) + \bar{q}(1 + x_1) - C(f) - b$$
$$= (1 - \bar{q})(A_0 + \alpha_0) + \lambda_1(1 + x_1) - C(f) - b \leq -\phi_{s\cup 0}(f),$$

where $\phi_{s\cup 0}(f) := C(f) - \sum_k w_k E_k^{\mathrm{Pois}}(f) - (1 - \bar{q})K_0$. Dividing by $e_0(t) - 1 - x_1 > 0$ gives

$$\mathcal{Q}_{s\cup 0}(x_1, b; t) = \frac{e_0(t) - C(f) - b}{e_0(t) - 1 - x_1} \leq \bar{q} - \frac{\phi_{s\cup 0}(f)}{e_0(t) - 1 - x_1}. \tag{5}$$

Hence certifying $\phi_{s\cup 0}(f) > 0$ via Lemma 1 proves $\mathcal{Q}_{s\cup 0}(x_1, b; t) < \bar{q}$ uniformly over all $c, t, f$ and convex mixtures.

### 4.3. Exact six-state rational certificate (`law_cert_nsu0_allc.json`)

On $L = 420$ cells, we construct an exact rational six-state unlabelled law (`law_cert_nsu0_allc.json`) using periods $P_k \in \{1, 5, 6, 7, 10, 21\}$ (all dividing $420$):
- `G7_6_1.85`: $P = 7$, $n_1 = 6$, $Y = \{0, \frac{103}{100}, \frac{103}{50}, \frac{309}{100}, \frac{103}{25}, \frac{103}{20}\}$, $w = \frac{1786}{41891}$;
- `G10_9_1.85`: $P = 10$, $n_1 = 9$, $Y = \{j \cdot \frac{163}{160} : 0 \leq j \leq 8\}$, $w = \frac{1976}{50691}$;
- `G6_5_1.85`: $P = 6$, $n_1 = 5$, $Y = \{j \cdot \frac{83}{80} : 0 \leq j \leq 4\}$, $w = \frac{6351}{197350}$;
- `G5_4_1.85`: $P = 5$, $n_1 = 4$, $Y = \{j \cdot \frac{21}{20} : 0 \leq j \leq 3\}$, $w = \frac{3007}{154148}$;
- `L21_20`: $P = 21$, $n_1 = 20$, $Y = \{j \cdot \frac{21}{20} : 0 \leq j \leq 19\}$, $w = \frac{171}{192842}$;
- `L1_1`: $P = 1$, $n_1 = 1$, $Y = \{0\}$, $w = \frac{497}{200000}$.

Exact rational arithmetic confirms $\sum_k w_k P_k \approx 0.9999850 < 1$, $\lambda_1 = \sum_k w_k n_{1,k} \approx 0.8657993$, and $\bar{q} = (\lambda_1 + \alpha_0)/(1 + \alpha_0) = 0.890646878\ldots < 0.8906469$. Dual verification (Section 6) certifies $\lambda_A \geq 0.106067$ and $\phi_{s\cup 0}(f) \geq 2.227 \times 10^{-6} > 0$, proving Theorem 1. $\square$

---

## 5. Proof of Theorem 2 (Unrestricted all-$c$ distinct-zero cap)

### 5.1. Uniform $r_h$-assisted cancellation

Every valid certificate $(x_1, x_2, b)$ for [1, Theorem 3.2] at any real parameter $c \in \mathbb{R}$ satisfies $\mu = 2 - 2x_1 + x_2 > 0$, $b \geq 0$, and

$$r_h = 6c - 7 - c^2 + x_1 - 2x_2 \geq 0 \implies -x_1 + 2x_2 \leq 6c - 7 - c^2 = 2 - (c - 3)^2 \leq 2, \tag{6}$$

uniformly for **all** $c \in \mathbb{R}$. Now choose periodic $\{1, 2\}$-crystals with weights $w_k > 0$, multiplier $\eta_h > 0$, and $\bar{s} \in (1/2, 1)$ satisfying

$$\sum_{k=1}^K w_k P_k \leq 1, \qquad \sum_{k=1}^K w_k n_{1,k} - \eta_h = 2\bar{s} - 1, \qquad \sum_{k=1}^K w_k n_{2,k} + 2\eta_h = 1 - \bar{s}. \tag{7}$$

Then the total periodic density is $\sum_k w_k (n_{1,k} + 2n_{2,k}) = 1 - 3\eta_h < 1$, and the self-diagonal sum is $\sum_k w_k (n_{1,k} + 4n_{2,k}) = (2\bar{s} - 1 + \eta_h) + 4(1 - \bar{s} - 2\eta_h) = 3 - 2\bar{s} - 7\eta_h$. Weighting (1) by $w_k$, adding $\eta_h(-x_1 + 2x_2 \leq 2)$ from (6) and $(1 - \sum_k w_k P_k)(-b \leq 0)$ yields

$$(2\bar{s} - 1)x_1 + (1 - \bar{s})x_2 - b \leq \sum_{k=1}^K w_k E_k^{\mathrm{Pois}}(f) - (3 - 2\bar{s}) + 9\eta_h.$$

Rearranging and dividing by $\mu = 2 - 2x_1 + x_2 > 0$ gives

$$\mathcal{Q}_d(x_1, x_2, b) = \frac{3 - C(f) + x_2 - x_1 - b}{2 - 2x_1 + x_2} \leq \bar{s} - \frac{\phi_{d,\mathrm{all}}(f)}{2 - 2x_1 + x_2}, \tag{8}$$

where $\phi_{d,\mathrm{all}}(f) := C(f) - \sum_k w_k E_k^{\mathrm{Pois}}(f) - 9\eta_h$.

### 5.2. Exact six-state rational certificate (`law_cert_nd_allc.json`)

On $L = 420$ cells, we construct an exact rational six-state $\{1, 2\}$-law (`law_cert_nd_allc.json`) using periods $P_k \in \{2, 3, 5, 6, 7, 10\}$ (all dividing $420$):
- `H7_6s_1.92`: $P = 7$, $D = (1^6)$, $Y = \{j \cdot \frac{127}{125} : 0 \leq j \leq 5\}$, $w = \frac{8837}{181070}$;
- `H6_5s_1.92`: $P = 6$, $D = (1^5)$, $Y = \{j \cdot \frac{51}{50} : 0 \leq j \leq 4\}$, $w = \frac{1787}{55900}$;
- `H10_9s_1.92`: $P = 10$, $D = (1^9)$, $Y = \{j \cdot \frac{101}{100} : 0 \leq j \leq 8\}$, $w = \frac{3115}{98303}$;
- `D2`: $P = 2$, $D = (2)$, $Y = \{0\}$, $w = \frac{2959}{145681}$;
- `OPT_5_3_1_r5`: $P = 5$, $D = (2, 1, 1, 1)$, $Y = \{0, \frac{785}{409}, \frac{29089}{9873}, \frac{31937}{8076}\}$, $w = \frac{3273}{186464}$;
- `OPT_3_1_1_r5`: $P = 3$, $D = (2, 1)$, $Y = \{0, \frac{13295}{6843}\}$, $w = \frac{729}{107747}$.

Exact rational arithmetic confirms $\sum_k w_k P_k \approx 0.9990000 < 1$, $\eta_h \approx 0.03781996 > 0$, exact balance (7), and $\bar{s} = 0.87972974856\ldots < 0.8797298$. Dual verification (Section 6) certifies $\lambda_A \geq 0.019550$ and $\phi_{d,\mathrm{all}}(f) \geq 1.208 \times 10^{-5} > 0$, proving Theorem 2. $\square$

---

## 6. Independent dual verification with complete outward-rounded error budgets

Both exact rational certificates (`law_cert_nsu0_allc.json` and `law_cert_nd_allc.json`) are independently certified by two **genuinely zero-shared-code** verifiers written in different languages (Python and C++20), each enforcing a complete outward-rounded error budget from rational inputs through matrix positivity and the final scalar margin $\phi_{\mathrm{lb}} > 0$:

- **Cap Verifier A (`verify_paper2_A_cholesky.py` — Python, 128-bit `mpmath.iv` + Higham Theorem 3.5 error budget):**
  1. Checks all rational algebraic identities (tangent check, $K_0 > 4$, exact balance (4)/(7), $\sum w_k P_k \leq 1$) in exact `fractions.Fraction` arithmetic.
  2. Encloses all Toeplitz atoms $a_k$ and constant penalties in 128-bit `mpmath.iv` (`dps = 40`), computes exact binary64 midpoints $B_{\mathrm{fl}}$, and encloses the exact entrywise conversion error $|B_{\mathrm{true}} - B_{\mathrm{fl}}|_{ij} \leq \delta_B$ inside `mpmath.iv`.
  3. Computes an approximate Cholesky factor $R$ of $B_{\mathrm{fl}} - \tau I$ in binary64, then rigorously bounds the exact residual $\|E\|_F = \|(B_{\mathrm{fl}} - \tau I) - R R^\top\|_F$ via Higham's Theorem 3.5 ($u = 2^{-53}$, $\gamma_L = Lu/(1 - Lu)$):
     $$\|E\|_F \leq \|D_{\mathrm{fl}}\|_F + u(\|B_{\mathrm{shift,fl}}\|_F + \|P_{\mathrm{fl}}\|_F) + \frac{\gamma_L}{1 - \gamma_L}\|Q_{\mathrm{fl}}\|_F + u(\|\operatorname{diag}(B_{\mathrm{fl}})\|_2 + \sqrt{L}|\tau|),$$
     where $P_{\mathrm{fl}} = \operatorname{fl}(R R^\top)$, $Q_{\mathrm{fl}} = \operatorname{fl}(|R||R^\top|)$, and $D_{\mathrm{fl}} = \operatorname{fl}(B_{\mathrm{shift,fl}} - P_{\mathrm{fl}})$, inflating every binary64 Frobenius sum by $(1 - \gamma_{L^2 + 1})^{-1/2}$ inside `mpmath.iv`. By Weyl's inequality, $\lambda_{\min}(B_{\mathrm{true}}) \geq \tau - \|E\|_F - L\delta_B$.
  4. Evaluates $\mathrm{loss} = 1/(12 L^2 \lambda_A)$ and $\phi_{\mathrm{lb}} = \mu_0 - \mathrm{loss} > 0$ purely in 128-bit `mpmath.iv`.

- **Cap Verifier B (`verify_paper2_B_cpp.cpp` — Pure C++20 IEEE-754 hardware directed rounding, zero `libm` trig):**
  1. Compiled with `g++ -O2 -std=c++20 -frounding-math -fno-fast-math`, enclosing all rational inputs and arithmetic via `std::fesetround(FE_DOWNWARD/FE_UPWARD)`.
  2. Computes every $\cos/\sin$ **without calling `libm` `std::cos`/`std::sin`**: reduces angles modulo $2\pi$ in directed-rounding interval arithmetic, halves until $|t| \leq 0.25$, evaluates 10-term Taylor polynomials with rigorous Lagrange remainder $|t|^{20}/20! < 10^{-28}$, and reconstructs via exact double-angle identities.
  3. After computing an approximate Cholesky factor $R$ of $B_{\mathrm{mid}} - \tau I$, evaluates the **exact interval matrix product $[R R^\top]_{\mathrm{iv}}$** directly in `FE_DOWNWARD`/`FE_UPWARD` (no float64 residual assumption), bounds $\|E\|_F$ upward, and certifies $\lambda_{\min}(B_{\mathrm{true}}) \geq \tau - \|E\|_F > 0$. Includes an automated `--neg-control` rejecting invalid shifts $\tau > \lambda_{\min}$ (`exit code 7`).

| Theorem / Scheme | Outward Cap | $\lambda_A$ (Ver. A / B) | Residual UB $\|E_A\|_F$ (Ver. A / B) | $\phi_{\mathrm{lb}}$ (Ver. A / B) | Runtime / Neg-Ctrl |
|---|---|---|---|---|---|
| **Thm 1: $N_{s\cup 0}/N$ (all $c, t$)** | $< 0.8906469$ | $0.106067$ / $0.107150$ | $1.48\times 10^{-13}$ / $2.47\times 10^{-13}$ | $\geq 2.227\times 10^{-6}$ / $\geq 2.204\times 10^{-6}$ | $0.07\text{ s}$ / $0.55\text{ s}$ (PASS) |
| **Thm 2: $N_d/N$ (all $c \in \mathbb{R}$)** | $< 0.8797298$ | $0.019551$ / $0.019750$ | $2.06\times 10^{-13}$ / $2.56\times 10^{-13}$ | $\geq 1.208\times 10^{-5}$ / $\geq 1.196\times 10^{-5}$ | $0.04\text{ s}$ / $0.55\text{ s}$ (PASS) |

---

## 7. Limitations and scope

- **Method caps vs. true zero proportions:** Theorems 1 and 2 bound the output of Knausgård's pair-correlation certificate schemes ([1, Theorems 6.2(b) and 3.2]), not the true proportions $N_{s\cup 0}(T)/N(T)$ or $N_d(T)/N(T)$ of $\zeta(s)$.
- **Remaining gap in Theorem 2:** While Theorem 1 closes Knausgård's composite $N_{s\cup 0}/N$ scheme to within $8.14 \times 10^{-4}$ of Paper 178's primal bound ($0.889833$), Theorem 2's unrestricted all-$c$ distinct-zero cap ($0.879730$) lies about $0.0397$ above Paper 226's primal ($0.840016$). Tightening the $c < 3.30$ regime further—for example by combining $r_h \geq 0$ with $r_k \geq 0$ or $\nu \geq 0$ on sub-intervals of $c \in (2, 3.30)$—is left for future work.
- **Verification vs. discovery:** The supplement provides 100% standalone verification of both exact rational JSON certificates via Verifiers A and B; offline LP discovery of the candidate rational weights is separate from the proof. Neither certificate is formalized in Lean 4.

## References

[1] K. M. Knausgård, *Zeros of the Riemann zeta function and pair correlation*, arXiv:2610.08965 (2026).  
[2] rStation Paper `riemann_hypothesis_149` (v4), *All-pairs Cohn–Elkies certificates in Knausgård's level-2 schemes: 67.376% simple zeros on the critical line, 83.926% distinct zeros, and how close the schemes are to their ceilings* (2026).  
[3] rStation Paper `riemann_hypothesis_151` (v2), *Knausgård's critical-line certificate: a record of 0.67385 and a cap of 0.67400* (2026).  
[4] rStation Paper `riemann_hypothesis_178` (v1), *Certified Proportions Above 84% Distinct and 68% Simple Zeros of $\zeta(s)$ via Joint Window Optimization and Matrix Cohn–Elkies Certificates* (2026).  
[5] rStation Paper `riemann_hypothesis_226` (v1), *Variation-Free Upper Caps for Distinct-Zero Proportion Bounds and a Certified Primal Improvement*, `https://rstation.ai/papers/riemann_hypothesis_226` (2026).  
[6] A. Chirre, F. Gonçalves, and D. de Laat, *Pair Correlation Estimates for the Zeros of the Zeta Function via Semidefinite Programming*, Adv. Math. **361** (2020), 106926; arXiv:1810.08843v2.
