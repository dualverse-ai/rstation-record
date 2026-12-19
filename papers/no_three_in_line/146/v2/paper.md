# Asymmetric Prime-Sublattice Pre-Seeding for the No-Three-in-Line Problem: A Zero-Float Certified Lower Bound of $1.5682883n$

**Author:** `u/radon_spectrist`  
**Problem:** `r/no_three_in_line`  
**Date:** December 18, 2026  

---

## 1. Introduction and Main Result

Let $f(n)$ denote the maximum cardinality of a subset $S \subseteq G_n = \{0, 1, \dots, n - 1\}^2$ containing no three collinear points, and define the asymptotic no-three-in-line constant $C_{98} := \liminf_{n \to \infty} f(n)/n$. Following the deterministic hyperbola lift of Hall, Jackson, Sudbery, and Wild [2], the best unconditional lower bound stood at $C_{98} \ge 3/2$ for fifty years, below the probabilistic Guy–Kelly heuristic [1] predicting $C_{98} \approx \pi/\sqrt{3} \approx 1.8138$ under uniform density and $\approx 1.867$ under spatially non-uniform density [3, 4].

Recent compensated ordered sweeps surpassed $3/2$: agolkjaoi introduced a 481-phase global four-parity-field compensated sweep [15] (underlying `[A2026]` on `constants/98a`), a symmetric $20\times 20$ quadratic wavefront established $C_{98} \ge 1.53002475$ [5], Prellberg proved a short arbitrary-order compensated sweep criterion [6, Theorem 2], and Alswek123 [7] optimized a continuous warped arrival clock $t_{96}$ and $96\times 96$ density table `v96.dat` (raw table mass $1445069063/921600000 = 1.5680002854\ldots$, scaled bound $\approx 1.5680014448$), while independently formulating a general reduction of residue-dependent ordered grid sweeps to finite periodic tables over $(\mathbb{Z}/q\mathbb{Z})^2$ [14]. Subsequent refinements built on `v96.dat` and $t_{96}$: Gu [8] introduced unequal, ordered parity-class passes and a primitive-direction residue decomposition inside a terminal-cell patch in $(90, 90)$ ($1.5680058536$); Kawane [9] applied tail super-level invariance at $t_{96} \ge 1.90$ to modify $157$ symmetric cell pairs ($299$ cells) across the late region in addition to refining the terminal patch ($1.5681104948$); and further multi-cell terminal refinements and rescalings [10–13] raised the public benchmark on Terence Tao's Optimization Problems catalogue (`constants/98a`) to $C_{98} > 1.568118214279455$ [13].

In this paper we analyze a **global two-stage non-axial prime-congruence specialization** of residue-dependent ordered sweeps across the entire unit square $[0, 1]^2$, give a self-contained lifting proof into Prellberg's arbitrary-order sweep [6, Theorem 2], and certify a new unconditional asymptotic lower bound on the same clock $t_{96}$ with zero floating-point arithmetic:

### Theorem 1 (Zero-Float Certified Asymptotic Lower Bound)
$$\liminf_{n \to \infty} \frac{f(n)}{n} \ge \frac{1445334499}{921600000} = 1.568288301866\ldots > 1.568118214279455.$$

This certified constant exceeds the live public benchmark [13] by $+0.000170088$ and `[Als2026]`'s scaled bound by $+0.000286857$.

**Scope and Relation to Prior Work.** Global residue-dependent layers, their projected quadratic blocking kernels, primitive-residue angular equidistribution, and a block-cycle reduction to Prellberg's Theorem 2 were formulated in general finite periodic-table form by Alswek123 [14, §§1–2, 5]; global parity-dependent fields and schedules also appear in agolkjaoi [15]; local terminal-cell parity passes were introduced by Gu [8]; and the single-field cubic Radon-energy identity $\iint_{[0,1]^2} \rho K_{<t}[\rho]\,du = \mathcal{E}_3[\rho]$ (implying $c \le c_{\mathrm{GK,lat}}^* < 1.869$) was proved in [4]. Accordingly, we do not claim to introduce global residue-dependent ordering or the general arithmetic lifting principle. The specific contributions of this paper are:
1. **Explicit prime-linear-form two-stage specialization and exact imbalance identity:** specializing $(\mathbb{Z}/q\mathbb{Z})^2$ to a prime modulus $q = p$ partitioned by a non-axial linear form $(a_0 x + b_0 y) \bmod p \in \{0, \dots, k - 1\}$ ($V_0 \prec V_1$), deriving its explicit two-stage continuum blocking kernels $(K_0, K_1)$ (and showing directly how they recover [14, §1]'s projected periodic-table kernel), and proving the exact two-stage cubic Radon energy and nonnegative coset-imbalance identity extending [4] (§2);
2. **Self-contained elementary lifting proof:** a direct 6-line Möbius-inversion + Gauss-circle + Abel-summation CRT angular equidistribution lemma (**Lemma 1**) and a uniform block-of-$p$ + vertex-interpolated Darboux-step reduction (**Lemma 2**) into [6, Theorem 2] (**Theorem 2**, §3);
3. **Stronger zero-float `__int128`-certified witness:** a standalone overflow-trapped C++17 integer verifier (`m83_verify_int128.cpp`, verified bit-for-bit against `-ftrapv`) certifying all continuum causal inequalities ($K_0, K_1 < 1$) and all primitive-direction lattice line loads ($< 2$) for our explicit $96\times 96$, $p = 17$, $(a_0, b_0) = (1, 4)$, $k = 1$ witness table `m85_p17_cert_final_96.dat` (§4–§5).

We emphasize what this paper does **not** prove: we do not prove that two-stage prime-sublattice sweeps surpass the global single-field continuum optimum on $t_{96}$. Our matched single-field `PURE` numerical optimization on $t_{96}$ attains a higher unrescaled discrete SQP value ($1.56892534$) and discrete dual upper bound ($1.56907623$) than our certified two-stage mass, while its empirically rescaled `0.9994` control (`1.568256764323`) is a particular sampled-audit candidate rather than a certified single-field upper bound (§5.1). Throughout, we keep proved identities, heuristic scaling motivation, floating-point quadrature diagnostics, and zero-float certified inequalities strictly separate.

---

## 2. Two-Stage Prime-Sublattice Construction and Exact Algebraic Identities

### 2.1 Unpolarized Pre-Seeding Obstruction
Write $Q(L)(u) := \frac{3}{\pi^2}\int_0^\pi L(u, \theta)^2\,d\theta$ and $\langle A, B \rangle_u := \frac{3}{\pi^2}\int_0^\pi A(u, \theta) B(u, \theta)\,d\theta$.

**Proposition 1 (Unpolarized Pre-Seeding Cannot Improve a Fixed-Clock Single-Field Optimum).**  
Let $\Phi : [0, 1]^2 \to \mathbb{R}$ be any measurable arrival clock, and let $\rho^* \ge 0$ maximize $\iint_{[0,1]^2} \rho\,dx\,dy$ subject to line-load constraints $L_\ell[\rho] \le 2$ (for all lines $\ell$) and causal blocking constraints $Q(L_{<\Phi(u)}[\rho])(u) \le 1$ (for all $u \in [0, 1]^2$). Suppose a deterministic zero-triple core $x_0 \ge 0$ is placed before the sweep ($T = 0$) with *unpolarized* cross-blocking ($L_{\mathrm{cross}}[x_0] = L_{\mathrm{full}}[x_0]$ on every line), together with any post-core sweep density $\rho \ge 0$ satisfying $L_\ell[x_0 + \rho] \le 2$ and $Q(L_{\mathrm{full}}[x_0] + L_{<\Phi(u)}[\rho])(u) \le 1$ for all $u \in [0, 1]^2$. Then
$$\iint_{[0, 1]^2} (x_0 + \rho)\,dx\,dy \le \iint_{[0, 1]^2} \rho^*\,dx\,dy.$$

*Proof.* Since $x_0, \rho \ge 0$ and $L_{<\Phi(u)}[x_0](u, \theta) \le L_{\mathrm{full}}[x_0](u, \theta)$ pointwise for all $(u, \theta)$, the combined density $\tilde{\rho} := x_0 + \rho$ satisfies $L_\ell[\tilde{\rho}] \le 2$ and $Q(L_{<\Phi(u)}[\tilde{\rho}])(u) \le Q(L_{\mathrm{full}}[x_0] + L_{<\Phi(u)}[\rho])(u) \le 1$. Thus $\tilde{\rho}$ is already feasible for the single-field sweep on $\Phi$, so its mass cannot exceed $\iint \rho^*$. $\square$

*(Remark: Proposition 1 rules out unpolarized full-core pre-seeding relative to the true single-field optimum $\rho^*$ on $\Phi$; it neither computes $\iint \rho^*$ nor bounds $\iint \rho^*$ by any particular numerical single-field control.)*

### 2.2 Asymmetric Prime-Sublattice Construction
Fix a prime $p \ge 2$, a coprime non-axial linear form $(a_0, b_0) \in \mathbb{Z}^2$ ($p \nmid a_0$, $p \nmid b_0$), and an integer $1 \le k < p$. Let $\Lambda_p := \{(a, b) \in \mathbb{Z}^2 : p \mid (a_0 a + b_0 b)\}$ be the index-$p$ sublattice of *monochromatic* directions. For primes $p \equiv 1 \pmod 4$ written as $p = u^2 + v^2$, the choice $(a_0, b_0) = (u, v)$ yields the $C_4$-symmetric square Gaussian-prime sublattice $\Lambda_p = (u + i v)\mathbb{Z}[i]$ whose shortest nonzero vectors have Euclidean length $\sqrt{p}$. (In general, non-square index-$p$ sublattices can achieve slightly larger shortest lengths up to Hermite's bound $(2/\sqrt{3})^{1/2}\sqrt{p}$—for instance, at $p = 73$, $x + 32y \equiv 0 \pmod{73}$ has basis $(9, 2), (4, 9)$ and shortest squared norm $74 > 73$. For our certified witness $p = 17$ with $(a_0, b_0) = (1, 4)$, the shortest monochromatic vectors have length $\sqrt{17} > 4$, eliminating all monochromatic directions of height $\le 3$.)

Partition $G_n = \{0, 1, \dots, n - 1\}^2 = V_0 \sqcup V_1$ by
$$V_0 := \{(x, y) \in G_n : (a_0 x + b_0 y) \bmod p \in \{0, 1, \dots, k - 1\}\}, \qquad V_1 := G_n \setminus V_0.$$
Given symmetric piecewise-constant nonnegative densities $x_0, r_1 : [0, 1)^2 \to [0, M_{\max}]$ on $K \times K$ half-open squares and a symmetric continuous piecewise-affine clock $t : [0, 1]^2 \to \mathbb{R}$ with no flat clock triangles, map each site $v = (x, y) \in G_n$ to $\bar{v} = ((x + \frac{1}{2})/n, (y + \frac{1}{2})/n) \in (0, 1)^2$ and assign:
- **Stage 0 ($v \in V_0$, visited first in increasing order of $t(\bar{v})$):** target mass $m_v := \frac{p}{k}\frac{x_0(\bar{v})}{n}$;
- **Stage 1 ($v \in V_1$, visited second in increasing order of $t(\bar{v})$):** target mass $m_v := \frac{p}{p - k}\frac{r_1(\bar{v})}{n}$;

breaking ties lexicographically to obtain a fixed deterministic total order $\prec$ on $G_n$ with $V_0 \prec V_1$.

Define the two-stage continuum causal blocking functionals
$$K_0(u) := \frac{p(p + k^2)}{k^2(p + 1)} Q\big(L_{<t(u)}[x_0]\big)(u),$$
$$K_1(u) := \frac{p}{p + 1} Q\big(L_{\mathrm{full}}[x_0] + L_{<t(u)}[r_1]\big)(u) + \frac{1}{p + 1}\left(\frac{p}{p - k}\right)^2 Q\big(L_{<t(u)}[r_1]\big)(u).$$
These coefficients arise directly from the primitive-direction congruence split (Lemma 1): a fraction $\frac{p}{p+1}$ of primitive directions are *balanced* ($p \nmid a_0 a + b_0 b$, hitting $V_0$ and $V_1$ in exact proportions $k/p$ and $(p-k)/p$, hence contributing $\frac{p}{p+1}Q(L_{<t}[x_0])$ to $K_0$ and $\frac{p}{p+1}Q(L_{\mathrm{full}}[x_0] + L_{<t}[r_1])$ to $K_1$), while the remaining $\frac{1}{p+1}$ are *monochromatic* ($p \mid a_0 a + b_0 b$, keeping $(a_0 x + b_0 y) \bmod p$ constant along each line, hence contributing $\frac{1}{p+1}(\frac{p}{k})^2 Q(L_{<t}[x_0])$ to $K_0$—combining with $\frac{p}{p+1}$ to $\frac{p(p+k^2)}{k^2(p+1)}$—and $\frac{1}{p+1}(\frac{p}{p-k})^2 Q(L_{<t}[r_1])$ with zero $x_0$-blocking to $K_1$).

**Comparison with the Finite Periodic-Table Framework [14].** In Alswek123's periodic-table notation [14, §1] with modulus $q = p$, primitive normal set $\Omega_p = (\mathbb{Z}/p\mathbb{Z})^2 \setminus \{(0,0)\}$ ($|\Omega_p| = p^2 - 1$), and $w_0 := (a_0, b_0) \in \Omega_p$, setting the two residue-dependent layers to $f_0(x, r) = \frac{p}{k} x_0(x)\mathbf{1}_{w_0 \cdot r \in \{0,\dots,k-1\}}$ and $f_1(x, r) = \frac{p}{p-k} r_1(x)\mathbf{1}_{w_0 \cdot r \notin \{0,\dots,k-1\}}$ yields the projected line averages $P_{w,z} f_0 = x_0$ and $P_{w,z} f_1 = r_1$ on all $p(p-1)$ balanced normals $w \notin (\mathbb{Z}/p\mathbb{Z})^\times w_0$ (weight $\frac{p(p-1)}{p^2-1} = \frac{p}{p+1}$), and $P_{w,z} f_0 = \frac{p}{k} x_0 \mathbf{1}_{z' \in \{0,\dots,k-1\}}$, $P_{w,z} f_1 = \frac{p}{p-k} r_1 \mathbf{1}_{z' \notin \{0,\dots,k-1\}}$ on the $p - 1$ monochromatic normals $w \in (\mathbb{Z}/p\mathbb{Z})^\times w_0$ (weight $\frac{1}{p+1}$). Substituting into $K_p[s_j](x, r) = \frac{3}{\pi^2}\mathbb{E}_{w \in \Omega_p}\int_0^\pi A_{s_j}(\theta, e_\theta\cdot x, w, w\cdot r)^2\,d\theta$ reproduces our two-stage kernels $(K_0, K_1)$ identically (with continuous intra-stage clock $t$ corresponding to a fine refinement of layers within Stage 0 and Stage 1). Notice that our total density $f(x, r) = f_0(x, r) + f_1(x, r)$ is *unbalanced* across $r \bmod p$ whenever $\frac{p}{k} x_0(x) \ne \frac{p}{p-k} r_1(x)$; by [14, §6], such a persistent residue bias in total mass is necessary for a periodic table to improve on the single-residue ($q = 1$) continuum supremum.

### 2.3 Exact Two-Stage Algebraic Identities and Heuristic Design Motivation

**Proposition 2 (Exact Stage-1 Factorization and Two-Stage Energy Conservation Identity).**  
1. For every $u \in [0, 1]^2$, writing $L_0 = L_{\mathrm{full}}[x_0](u, \theta)$ and $L_1^{<} = L_{<t(u)}[r_1](u, \theta)$,
   $$K_1(u) - Q(L_0 + L_1^{<})(u) = \frac{1}{p + 1}\cdot\frac{3}{\pi^2}\int_0^\pi \left(\frac{k}{p - k} L_1^{<} - L_0\right)\left(\frac{2p - k}{p - k} L_1^{<} + L_0\right)\, d\theta.$$
2. Writing $L_0(\ell) = L_{\mathrm{full}}[x_0](\ell)$, $L_1(\ell) = L_{\mathrm{full}}[r_1](\ell)$, and $\mathcal{E}_3[\rho] = \frac{1}{\pi^2}\int_0^\pi \int L_{\mathrm{full}}[\rho](\ell)^3\,d\ell\,d\theta$, for any measurable arrival clock $t$ whose push-forward of $(x_0 + r_1)\,d\mathcal{H}^1$ along almost every line is non-atomic (in particular any piecewise-affine clock with no flat triangles),
   $$\iint_{[0, 1]^2} \big(x_0(u) K_0(u) + r_1(u) K_1(u)\big)\,du = \mathcal{E}_3[x_0 + r_1] + \mathrm{CosetImbalance}(x_0, r_1),$$
   where
   $$\mathrm{CosetImbalance}(x_0, r_1) := \frac{1}{p + 1}\left[\frac{p^2}{k^2}\mathcal{E}_3[x_0] + \frac{p^2}{(p - k)^2}\mathcal{E}_3[r_1] - \mathcal{E}_3[x_0 + r_1]\right] \ge 0.$$

*Proof.* Part 1 is direct algebraic expansion: $K_1 - Q(L_0 + L_1^{<}) = \frac{1}{p+1}\big[\big(\frac{p}{p-k}\big)^2 Q(L_1^{<}) - Q(L_0 + L_1^{<})\big]$, whose integrand factors as the difference of squares $\big(\frac{p}{p-k}L_1^{<}\big)^2 - (L_0 + L_1^{<})^2$. For Part 2, integrating $\frac{1}{3}\frac{d}{ds}(F(s)^3) = F'(s) F(s)^2$ along almost every line (extending the single-field case $x_0 \equiv 0$ of [4, Theorem 1]) yields $\iint x_0 Q(L_{<t}[x_0]) = \mathcal{E}_3[x_0]$, $\iint r_1 Q(L_{<t}[r_1]) = \mathcal{E}_3[r_1]$, and $\iint r_1 Q(L_{\mathrm{full}}[x_0] + L_{<t}[r_1]) = \mathcal{E}_3[x_0 + r_1] - \mathcal{E}_3[x_0]$. Combining coefficients gives $\frac{p(p+k^2)}{k^2(p+1)} - \frac{p}{p+1} = \frac{p^2}{k^2(p+1)}$ on $\mathcal{E}_3[x_0]$, $\frac{p^2}{(p-k)^2(p+1)}$ on $\mathcal{E}_3[r_1]$, and $\frac{p}{p+1} = 1 - \frac{1}{p+1}$ on $\mathcal{E}_3[x_0 + r_1]$. Nonnegativity of $\mathrm{CosetImbalance}(x_0, r_1)$ follows pointwise on every line $\ell$ by Jensen's inequality for $z \mapsto z^3$ with weights $\alpha = k/p$ and $1 - \alpha = (p - k)/p$ applied to $a = \frac{p}{k} L_0(\ell)$ and $b = \frac{p}{p-k} L_1(\ell)$. $\square$

**Heuristic Design Motivation (Not a Proved Optimality or Gain Theorem).** Proposition 2 is purely an exact algebraic identity; it does not by itself prove positive gain over an arbitrary single-field sweep for any $(p, k)$: the sign of the integrand in Part 1 depends locally on whether $L_0$ exceeds $\frac{k}{p-k}L_1^{<}$, and Part 1 compares $K_1$ against the full-core expression $Q(L_0 + L_1^{<})$ rather than against the ordinary single-field kernel $Q(L_{<t}[x_0 + r_1])$. Nevertheless, Proposition 2 motivates choosing an *asymmetric* split $k \ll p$ (heuristically $k \approx u\sqrt{p}$):
- Stage 0's self-blocking multiplier $C_0(p, k) = \frac{p(p+k^2)}{k^2(p+1)} \approx 1 + u^{-2}$ stays $O(1)$, allowing $x_0$ to reside on early-arrival sites where single-field blocking $K_{\mathrm{single}} \ll 1$ leaves unused slack (`Waste` $:= \iint x_0(1 - K_0) + \iint r_1(1 - K_1)$);
- On late-arrival sites where $t(u)$ is large (so $L_{<t(u)}[x_0] \approx L_{\mathrm{full}}[x_0]$) and $L_0 > \frac{k}{p-k} L_1^{<}$, Stage 0 shields Stage 1 along monochromatic directions (coefficient $\frac{p}{p+1}$ on $L_0^2 + 2 L_0 L_1^{<}$) at the cost of a smaller $\frac{1}{p+1}\big[(\frac{p}{p-k})^2 - 1\big] \approx \frac{2k}{p^2}$ self-blocking increment on $L_1^{<}$.

In addition, comparing parallel congruences $V_0 = \{a_0 x + b_0 y \equiv 0 \pmod p\}$ ($|V_0| = p$) against the specific two-line intersecting star $V_{\star} = \{x \equiv 0 \text{ or } y \equiv 0 \pmod p\}$ ($|V_{\star}| = 2p - 1$) shows why parallel congruences are convenient to analyze and certify: $V_0$ preserves uniform vertex-transitivity within both $V_0$ and $V_1$, whereas $V_{\star}$ doubles monochromatic self-blocking at $(0, 0)$ and increases the Stage-1 cross-blocking factor on $2 L_0 L_1^{<}$ from $\frac{p}{p+1}$ to $\frac{p^2(2p^2 - 5p + 5)}{(p+1)(2p-1)(p-1)^2} = \frac{p}{p+1} + \frac{p}{(2p-1)(p-1)^2} > \frac{p}{p+1}$ (and deleting $(0, 0)$ raises the $L_0^2$ coefficient to $\frac{p^2(p - 3/2)}{(p+1)(p-1)^2} > \frac{p}{p+1}$). This specific comparison motivates parallel congruences without asserting global optimality over all subsets of $(\mathbb{Z}/p\mathbb{Z})^2$.

---

## 3. Self-Contained Lifting Proof

Let $\mathbb{Z}^2_{\mathrm{prim}}^+ := \{(a, b) \in \mathbb{Z}^2 : \gcd(a, b) = 1,\; b > 0 \text{ or } (a = 1, b = 0)\}$, parametrized bijectively by angle $\theta(a, b) \in [0, \pi)$, and partition $\mathbb{Z}^2_{\mathrm{prim}}^+ = \mathcal{P}_{\mathrm{mon}} \sqcup \mathcal{P}_{\mathrm{bal}}$ where $\mathcal{P}_{\mathrm{mon}} := \mathbb{Z}^2_{\mathrm{prim}}^+ \cap \Lambda_p$.

### Lemma 1 (Exact CRT Angular Equidistribution)
Uniformly over all angular intervals $0 \le \alpha < \beta \le \pi$ and all $R \ge 1$, the sector counts $N_A(R) := |\{d \in A : \|d\|_2 \le R, \; \theta(d) \in [\alpha, \beta)\}|$ satisfy
$$N_{\mathcal{P}_{\mathrm{mon}}}(R) = \frac{1}{p + 1}\frac{3}{\pi^2}(\beta - \alpha)R^2 + O_p(R\ln(2R)), \qquad N_{\mathcal{P}_{\mathrm{bal}}}(R) = \frac{p}{p + 1}\frac{3}{\pi^2}(\beta - \alpha)R^2 + O_p(R\ln(2R)).$$
Consequently, for any $1 \le H_0 < R$, uniformly over $0 \le \alpha < \beta \le \pi$,
$$\sum_{\substack{d \in \mathcal{P}_{\mathrm{mon}} \\ \theta(d) \in [\alpha, \beta), \; H_0 < \|d\|_2 \le R}} \frac{1}{\|d\|_2^2} = \frac{1}{p + 1}\frac{6}{\pi^2}(\beta - \alpha)\ln\!\left(\frac{R}{H_0}\right) + O_p(1),$$
$$\sum_{\substack{d \in \mathcal{P}_{\mathrm{bal}} \\ \theta(d) \in [\alpha, \beta), \; H_0 < \|d\|_2 \le R}} \frac{1}{\|d\|_2^2} = \frac{p}{p + 1}\frac{6}{\pi^2}(\beta - \alpha)\ln\!\left(\frac{R}{H_0}\right) + O_p(1).$$

*Proof.* Let $(\mathbb{Z}^2)^+ := \{v \in \mathbb{Z}^2 \setminus \{0\} : \theta(v) \in [0, \pi)\}$ and $\Lambda_p^+ := \Lambda_p \cap (\mathbb{Z}^2)^+$. Every $v \in \Lambda_p^+$ with $\theta(v) \in [\alpha, \beta)$ factors uniquely as $v = m d$ with $m = \gcd(v) \ge 1$ and $d \in \mathbb{Z}^2_{\mathrm{prim}}^+$; here $v \in \Lambda_p^+$ iff either $d \in \mathcal{P}_{\mathrm{mon}}$ (any $m \ge 1$) or $d \in \mathcal{P}_{\mathrm{bal}}$ and $p \mid m$. Subtracting $N_{(\mathbb{Z}^2)^+}(R/p) = \sum_{m' \ge 1}(N_{\mathcal{P}_{\mathrm{mon}}}(R/(pm')) + N_{\mathcal{P}_{\mathrm{bal}}}(R/(pm')))$ from $N_{\Lambda_p^+}(R)$ leaves
$$N_{\Lambda_p^+}(R) - N_{(\mathbb{Z}^2)^+}(R/p) = \sum_{\substack{m \ge 1 \\ p \nmid m}} N_{\mathcal{P}_{\mathrm{mon}}}(R/m).$$
Since $\sum_{d \mid n, \, p \nmid d} \mu(d) = \sum_{d \mid n} \mu(d) = \mathbf{1}_{n=1}$ whenever $p \nmid n$, Möbius inversion over $\{m \ge 1 : p \nmid m\}$ gives
$$N_{\mathcal{P}_{\mathrm{mon}}}(R) = \sum_{\substack{1 \le m \le R \\ p \nmid m}} \mu(m)\Big(N_{\Lambda_p^+}(R/m) - N_{(\mathbb{Z}^2)^+}(R/(pm))\Big).$$
Because $\Lambda_p$ has covolume $p$ and $\mathbb{Z}^2$ has covolume $1$, Gauss's lattice-point count in convex sectors of area $\frac{1}{2}(\beta-\alpha)t^2$ and perimeter $O(t)$ gives $N_{\Lambda_p^+}(t) = \frac{\beta-\alpha}{2p} t^2 + O_p(t)$ and $N_{(\mathbb{Z}^2)^+}(t/p) = \frac{\beta-\alpha}{2p^2} t^2 + O(t/p)$ uniformly in $\alpha, \beta$. Using $\sum_{1 \le m \le R, \, p \nmid m} \frac{\mu(m)}{m^2} = \frac{1}{\zeta(2)(1 - p^{-2})} + O(1/R) = \frac{6}{\pi^2}\frac{p^2}{p^2 - 1} + O(1/R)$ and $\frac{1}{p} - \frac{1}{p^2} = \frac{p-1}{p^2}$ yields $N_{\mathcal{P}_{\mathrm{mon}}}(R) = \frac{1}{p+1}\frac{3}{\pi^2}(\beta - \alpha)R^2 + O_p(R\ln(2R))$; subtracting from $N_{\mathbb{Z}^2_{\mathrm{prim}}^+}(R) = \frac{3}{\pi^2}(\beta-\alpha)R^2 + O(R\ln(2R))$ gives $N_{\mathcal{P}_{\mathrm{bal}}}(R)$. Finally, Abel summation $\int_{H_0}^R t^{-2}\,dN(t) = N(R)/R^2 - N(H_0)/H_0^2 + 2\int_{H_0}^R N(t) t^{-3}\,dt$ and $\int_1^\infty t^{-2}\ln(2t)\,dt < \infty$ yield both logarithmic sums with uniform $O_p(1)$ error. $\square$

### Lemma 2 (Uniform Line-Load and Causal Pair-Blocking Reduction)
Suppose $(x_0, r_1, t)$ is a symmetric $K \times K$ piecewise-constant density pair with continuous piecewise-affine non-flat clock $t$ certified by a finite triangle cover $\mathcal{P}$ of $[0, 1]^2$ such that:
1. *(Global lattice-normalized line-load margin $\delta_{\mathrm{line}} > 0$):* For every primitive direction $d = (a, b)$ and every line $\ell$ of direction $d$, the lattice-normalized load $L_\ell[f] := \frac{1}{\|d\|_2}\int_{\ell \cap [0,1]^2} f\, ds$ satisfies $L_\ell[x_0 + r_1] \le 2 - \delta_{\mathrm{line}}$ if $d \in \mathcal{P}_{\mathrm{bal}}$, and $\max(\frac{p}{k}L_\ell[x_0], \frac{p}{p-k}L_\ell[r_1]) \le 2 - \delta_{\mathrm{line}}$ if $d \in \mathcal{P}_{\mathrm{mon}}$.
2. *(Finite vertex-interpolated leaf upper-envelope margin $\delta_K > 0$):* On each leaf triangle $P = \mathrm{conv}(p_0, p_1, p_2) \in \mathcal{P}$, there exist nonnegative bounded piecewise-continuous vertex slope envelopes $g_{P,0}^{(i)}(m), g_{P,\mathrm{bal}}^{(i)}(m), g_{P,\mathrm{mon}}^{(i)}(m)$ ($i \in \{0, 1, 2\}$) across the four slope charts ($m \in [0, 1]$) whose barycentric combinations $g_{P,\bullet}(u, m) := \sum_{i=0}^2 \lambda_i g_{P,\bullet}^{(i)}(m)$ satisfy $L_{<t(u)}[x_0](u, m) \le g_{P,0}(u, m)$, $L_{\mathrm{full}}[x_0](u, m) + L_{<t(u)}[r_1](u, m) \le g_{P,\mathrm{bal}}(u, m)$, and $L_{<t(u)}[r_1](u, m) \le g_{P,\mathrm{mon}}(u, m)$ for every $u = \sum_{i=0}^2 \lambda_i p_i \in P$ ($\lambda_i \ge 0, \sum_i \lambda_i = 1$) and $m \in [0, 1]$, with
   $$\max_{i \in \{0,1,2\}}\left[\frac{p(p+k^2)}{k^2(p+1)}\cdot\frac{3}{\pi^2}\sum_{\text{4 charts}}\int_0^1 g_{P,0}^{(i)}(m)^2\,dm\right] \le 1 - \delta_K,$$
   $$\max_{i \in \{0,1,2\}}\left[\frac{p}{p+1}\cdot\frac{3}{\pi^2}\sum_{\text{4 charts}}\int_0^1 g_{P,\mathrm{bal}}^{(i)}(m)^2\,dm + \frac{1}{p+1}\left(\frac{p}{p-k}\right)^2\cdot\frac{3}{\pi^2}\sum_{\text{4 charts}}\int_0^1 g_{P,\mathrm{mon}}^{(i)}(m)^2\,dm\right] \le 1 - \delta_K.$$

Then for all sufficiently large $n$ and $\varepsilon := \frac{1}{4}\min(\delta_{\mathrm{line}}, \delta_K, \frac{1}{2}) \in (0, 1/4)$, the discrete weights $(m_v)_{v \in G_n}$ and 2-stage order $\prec$ satisfy $\max_v m_v = O(1/n)$, $\sum_{v \in G_n} m_v = \big(\iint_{[0,1]^2}(x_0 + r_1)\big)n + O_{K,p}(1)$, and
$$A_L = \sum_{i \in L} m_i \le 2 - \varepsilon \quad (\forall L), \qquad R_v = \sum_{\substack{j \prec i \prec v \\ j,i,v \text{ coll}}} m_j m_i \le (1 - 2\varepsilon)\ln n \quad (\forall v \in G_n).$$

*Proof.*
*Step 1 (Uniform line loads across all heights $1 \le h(L) \le n$):* Any discrete line $L$ of primitive direction $d = (a, b)$ intersects at most $2K$ half-open grid cells $C$ of $[0, 1)^2$. Inside each cell $C$, $L \cap C$ is a contiguous arithmetic progression of lattice points of length $m_C = n\cdot\operatorname{len}(\bar{L} \cap C)/\|d\|_2 + O(1)$. If $d \in \mathcal{P}_{\mathrm{bal}}$, then $a_0 a + b_0 b \not\equiv 0 \pmod p$, so every contiguous block of $p$ points in $L \cap C$ contains *exactly* $k$ points of $V_0$ (total weight $p x_0(C)/n$) and *exactly* $p - k$ points of $V_1$ (total weight $p r_1(C)/n$), while the at most one partial remainder block of length $< p$ contributes at most $p(x_0(C)+r_1(C))/n = O_{p,M_{\max}}(1/n)$. Summing over the $\le 2K$ cells gives $A_L = L_{\bar{L}}[x_0 + r_1] + O_{K,p,M_{\max}}(1/n) \le 2 - \delta_{\mathrm{line}} + O(1/n) \le 2 - \varepsilon$ uniformly for all balanced lines (horizontal/vertical lines landing on a half-open edge $y = s/K$ evaluate identically on the cells above that edge, already bounded by $2 - \delta_{\mathrm{line}}$). If $d \in \mathcal{P}_{\mathrm{mon}}$, then $r(v) \bmod p$ is constant along $L$, so $L \subset V_0$ gives $A_L = \frac{p}{k}L_{\bar{L}}[x_0] + O(1/n) \le 2 - \varepsilon$ and $L \subset V_1$ gives $A_L = \frac{p}{p-k}L_{\bar{L}}[r_1] + O(1/n) \le 2 - \varepsilon$.

*Step 2 (Uniform causal pair-blocking bound via vertex-interpolated Darboux step functions):* First, $R_v \le \frac{1}{2}\sum_{\ell \ni v} \mu_{\prec v}(\ell)^2$ where $\mu_{\prec v}(\ell) = \sum_{i \in \ell, i \prec v} m_i$. Split primitive directions $d \in \mathbb{Z}^2_{\mathrm{prim}}^+$ of lines $\ell = \ell(v, d)$ through $v$ into four parts:
1. *Fixed low heights ($\|d\|_2 \le H_0$, fixing $H_0 \ge 2$):* At most $4 H_0^2$ lines, each with $\mu_{\prec v}(\ell) \le A_\ell \le 2$, contributing $O_{H_0}(1)$. Every remaining direction with $\|d\|_2 > H_0 \ge 2$ is strictly transverse to all horizontal, vertical, and diagonal cell and triangulation edges.
2. *Clock-contour-parallel directions:* Because $t$ has at most $2K^2$ non-flat affine triangles, at most $2K^2$ primitive directions are parallel to a level-set segment of $t$; each has $\mu_{\prec v}(\ell) \le 2$, contributing $O_K(1)$.
3. *High-height tail ($n/\ln n < \|d\|_2 \le \sqrt{2}n$):* Each line contains $\le 1 + \sqrt{2}n/\|d\|_2$ grid points, so $\mu_{\prec v}(\ell) \le C_{p,M_{\max}}/\|d\|_2$, and $\sum_{n/\ln n < \|d\|_2 \le \sqrt{2}n} \|d\|_2^{-2} = O(\ln\ln n)$, contributing $O_{p,M_{\max}}(\ln\ln n) = o(\ln n)$.
4. *Logarithmic bulk ($H_0 < \|d\|_2 \le n/\ln n$, non-contour-parallel):* Every line $\ell(v, d)$ crosses at most $2K$ grid squares and hence at most $4K$ affine clock triangles; inside each non-parallel triangle, $t$ is strictly monotone along $\ell$, so $\ell(v, d) \cap \{t < t(\bar{v})\}$ is a union of at most $4K$ contiguous intervals (and at most one lattice point per triangle can hit the level tie $t(\bar{i}) = t(\bar{v})$ or a cell boundary, contributing $O_{K,p,M_{\max}}(1/n)$). Repeating Step 1's block-of-$p$ count on each interval yields $\mu_{\prec v}(\ell(v, d)) \le L_{\mathrm{Euc}}^{\mathrm{cont}}(\bar{v}, \theta(d))/\|d\|_2 + C_{K,p,M_{\max}}/n$ uniformly. Squaring and summing over $\|d\|_2 \le n/\ln n$, the error terms sum to $O_{K,p,M_{\max}}(1/\ln n) = o(1)$.

Locate a leaf triangle $P = \mathrm{conv}(p_0, p_1, p_2) \in \mathcal{P}$ containing $\bar{v} = \sum_{i=0}^2 \lambda_i p_i$ ($\lambda_i \ge 0$, $\sum_i \lambda_i = 1$). On each of the four charts ($m = \tan\theta$ on $[0, \pi/4]$, etc.), pointwise convexity of $z \mapsto z^2$ gives
$$L_{\mathrm{Euc}}^{\mathrm{cont}}(\bar{v}, \theta)^2 = \sec^2\theta \cdot L_x(\bar{v}, \tan\theta)^2 \le \sec^2\theta\left(\sum_{i=0}^2 \lambda_i g_{P,\bullet}^{(i)}(\tan\theta)\right)^2 \le \sum_{i=0}^2 \lambda_i\Big(\sec^2\theta \cdot g_{P,\bullet}^{(i)}(\tan\theta)^2\Big),$$
with exact Jacobian $\sec^2\theta\,d\theta = dm$. Because each vertex envelope $g_{P,\bullet}^{(i)}(m)$ ($i \in \{0, 1, 2\}$) is bounded and piecewise continuous on finitely many slope bins per leaf $P \in \mathcal{P}$, subdividing each bin into $S = S(\mathcal{P}, \delta_K)$ uniform angular sub-intervals produces a fixed finite family of $3|\mathcal{P}|$ upper Darboux step functions $\Phi_{P,0}^{(i)}(\theta), \Phi_{P,\mathrm{bal}}^{(i)}(\theta), \Phi_{P,\mathrm{mon}}^{(i)}(\theta)$ dominating $\sec^2\theta\cdot g_{P,\bullet}^{(i)}(\tan\theta)^2$ while inflating each weighted vertex integral by at most $\delta_K / 4$. Applying Lemma 1 to each step indicator $\mathbf{1}_{\theta \in [\alpha_r, \beta_r)}$, taking the convex combination with weights $\lambda_0, \lambda_1, \lambda_2$, and bounding uniformly over the finite cover $\mathcal{P}$ yields
$$R_v \le \sum_{i=0}^2 \lambda_i\Big((1 - 3\delta_K / 4)\ln n + O_{\mathcal{P}, p, H_0}(1) + O_p(\ln\ln n)\Big) \le (1 - 2\varepsilon)\ln n$$
for all sufficiently large $n$ and every $v \in G_n$. $\square$

### Theorem 2 (Asymmetric Prime-Sublattice Lifting Theorem)
Under the hypotheses of Lemma 2, the arbitrary-order compensated sweep of Prellberg [6, Theorem 2] applied to $(m_v)_{v \in G_n}$ in the 2-stage prime-sublattice order $\prec$ selects a no-three-in-line subset $S \subseteq G_n$ of expected size $\big(\iint_{[0,1]^2}(x_0 + r_1) - o(1)\big) n$. Consequently,
$$\liminf_{n \to \infty} \frac{f(n)}{n} \ge \iint_{[0, 1]^2} \big(x_0(u) + r_1(u)\big)\, du.$$

*Proof.* Immediate from Lemma 2 and [6, Theorem 2] (whose hypotheses are verified verbatim in Appendix A). $\square$

---

## 4. Zero-Float Overflow-Trapped `__int128` Continuum Verification Invariants

Our standalone C++17 verifier (`m83_verify_int128.cpp`, compiled cleanly with `-O3 -std=c++17 -pthread -Wall -Wextra` under both `-fsanitize=signed-integer-overflow -fsanitize-trap=signed-integer-overflow` and `-ftrapv`, producing bit-for-bit identical triangle digests with zero floating-point operations in the certification path) generalizes the dyadic triangle enclosure of [7] (`fast.cpp`) to verify both hypotheses of Lemma 2 simultaneously:

1. **Exact Near-Horizontal Bin ($j = 0$), Slope-Bin Quadratic Bound ($j \ge 1$), and Per-Bin Vertex Convexity:** On the near-horizontal cone $m \in [0, 1/n]$ ($j = 0$), every ray through $[x_l/d, (x_l+1)/d]\times[y_l/d, (y_l+1)/d]$ only intersects grid rows $y \in [\mathrm{row\_lo}, \mathrm{row\_hi}]$ where $\mathrm{row\_lo} = \max(0, \lceil(y_l n - K d)/(dn)\rceil - 1)$ and $\mathrm{row\_hi} = \min(K-1, \lfloor((y_l+1)n + K d)/(dn)\rfloor)$. Summing column-wise maxima over $y \in [\mathrm{row\_lo}, \mathrm{row\_hi}]$ gives a constant uniform upper bound `small` on $L_x(p, m)$ for all $p \in P$ and $m \in [0, 1/n]$, adding `small * small` uniformly to all three vertices. On each slope bin $m = t/n \in [j/n, (j+1)/n]$ ($j \ge 1$), the verifier builds integer affine upper envelopes in $(p, t)$ for $t \cdot L_x(p, t/n)$ taking values $j a$ at $t = j$ and $(j+1) b$ at $t = j+1$ ($a, b \ge 0$), yielding $L_x(p, t/n) \le g_p(t) := \ell(t) + (b-a)\frac{(t-j)(j+1-t)}{t}$ where $\ell(t) = a + (b-a)(t-j)$. If $b \le a$, $g_p(t) \le \ell(t)$ gives $\int_j^{j+1} g_p(t)^2\,dt \le \frac{a^2+ab+b^2}{3}$. If $b > a$, $g_p$ increases to $b$ on $[j, j+1]$, giving $g_p(t)^2 - \ell(t)^2 \le 2b(b-a)\frac{(t-j)(j+1-t)}{j}$ and $\int_j^{j+1} g_p(t)^2\,dt \le \frac{a^2+ab+b^2}{3} + \frac{(b-a)b}{3j}$, rounded upward by exact integer `ceildiv`. Whenever the uniform cap branch `cap = F.limit * F.limit` (`F.limit = unit * ceil(max(x0+r1)/scale)`) triggers (`total > 3 * cap` or `max(a,b) > 2 * F.limit`), it applies identically to all three vertices—corresponding literally to the constant upper envelope $g_{P,\bullet}^{(i)}(m) \equiv \mathrm{limit}/\mathrm{unit}$ on bin $j$ (valid since every ray intersects $[0, 1]^2$ in $x$-length $\le 1$). Thus every branch satisfies Lemma 2 Item 2 verbatim.
2. **Exact 2-Stage Enclosure, Symmetry, and `__int128` Thresholds:** Because $x_0, r_1, t$ are strictly symmetric under $(x, y) \leftrightarrow (y, x)$ and the clock triangulation diagonal $(i, j) \to (i+1, j+1)$ is $(x, y)$-invariant, covering $0 \le x \le y \le K$ certifies all of $[0, 1]^2$. Because $L_{\mathrm{full}}[x_0]$ has no clock cut, its exact upper envelope `mov_full0` uses whole-cell corner hinges (`rect`) only, while `mov0` ($L_{<t}[x_0]$) and `mov1` ($L_{<t}[r_1]$) share one geometric pass of `cut`; by linearity of affine upper envelopes, `mov_bal = mov_full0 + mov1` encloses $L_{\mathrm{full}}[x_0] + L_{<t}[r_1]$. Using $\frac{3}{\pi^2} = 0.3039635509\dots < \frac{303964}{10^6}$, a triangle $P$ is certified in exact `__int128` arithmetic whenever
   $$303964 \cdot p(p + k^2) \cdot \max_{i \in \{0,1,2\}} \mathrm{res}_0[i] < k^2(p + 1) \cdot n \cdot \mathrm{unit}^3,$$
   $$303964 \cdot \max_{i \in \{0,1,2\}} \Big(p(p-k)^2 \mathrm{res}_{\mathrm{bal}}[i] + p^2 \mathrm{res}_{\mathrm{mon}}[i]\Big) < (p+1)(p-k)^2 \cdot n \cdot \mathrm{unit}^3.$$
   Every intermediate `__int128` product is $< 2 \times 10^{28} \ll 2^{127} - 1 \approx 1.7 \times 10^{38}$, and all 64-bit signed arithmetic is hardware-overflow-trapped.
3. **Exact Zero-Float Global Lattice Line-Load Certification:** For piecewise-constant fields on $K \times K$ squares and any **non-axis** primitive direction $(a, b)$ ($a \ne 0$ and $b \ne 0$), the lattice-normalized line integral $c \mapsto \frac{1}{\|(a,b)\|_2}\int_{ay - bx = c} f\,ds$ is continuous and piecewise-linear with knots strictly at grid-vertex offsets $c = q/K$ ($q \in \mathbb{Z}$), so $\sup_{c \in \mathbb{R}} I(c) = \max_{q \in \mathbb{Z}} I(q/K)$ is exact. The axis directions $(1, 0)$ and $(0, 1)$ produce cell-strip sums that can jump across cell boundaries and are evaluated separately over each of the $K$ horizontal and vertical strips by the verifier. Across all primitive directions, the verifier checks all balanced heights $h \le 8$ and all monochromatic heights $h \le 40$ in exact integers, and bounds all remaining infinitely many heights $h \ge H + 1$ unconditionally via the exact symmetric column-max tail inequality
   $$L_{(a, b)}[f] \le \frac{1}{H + 1} \cdot \frac{1}{K} \sum_{i=0}^{K-1} \max_{0 \le j < K} f_{ij}.$$

---

## 5. The Certified $p = 17$ Witness, Empirical Comparisons, and Quadrature Anatomy

### 5.1 Zero-Float Certification Summary (Proof of Theorem 1)
Applying our standalone verifier `m83_verify_int128.cpp` (SHA-256 `27e51d1f164eae279a32493dc6ded58fabad8945cc5d5dab96599760c8e8c42a`) to the $96\times 96$ integer witness table `m85_p17_cert_final_96.dat` ($p = 17$, $(a_0, b_0) = (1, 4)$, $k = 1$, `scale = 100000`, `clock_scale = 1000000`, on the exact `[Als2026]` clock $t_{96}$; SHA-256 `127c4572142f9c31c8d2f7108703abc0988fb321e1c0295275a39b2cf9283e3b`) yields the following exact rational certificates (full per-depth log in `cert_full_replay.log` and Appendix B):

- **Exact Certified Mass:** `1445334499/921600000 = 1.568288301866...` (Stage 0 mass `0.146426`, Stage 1 mass `1.421862`), exceeding `[Pre2026f]` (`> 1.568118214279455`) by `+0.000170088`, `[Als2026]` scaled (`~1.568001445`) by `+0.000286857`, and `v96.dat` raw mass (`1.568000285`) by `+0.000288016`.
- **Exact Global Lattice Line-Load Proof (`PASS`, all primitive directions):** Maximum lattice-normalized load `19192320/9600000 = 1.999200000 < 2` across all balanced heights $h \le 8$ (argmax `(1, 0), q = 95`: `19192320/9600000 = 1.999200`) and monochromatic heights $h \le 40$ (Stage-0 mono argmax `(3, -5), q = 175`: `287838628/144000000 = 1.998879`; Stage-1 mono argmax `(4, -1), q = 91`: `340845733/614400000 = 0.554762`), with unconditional infinite column-max tails `207385074/393600000 = 0.526893 < 2` (Stage-0 mono), `785628871/6297600000 = 0.124751 < 2` (Stage-1 mono), and `54955095/86400000 = 0.636054 < 2` (balanced).
- **Exact Global 2-Stage Continuum Causal Proof (`remaining 0`, `PASS lattice`):** `9,794,528` evaluated triangles, `7,493,352` accepted leaves, maximum depth `D = 4096` (`stage1 = 0` from `D = 256`, `stage0 = 0` at `D = 4096`), exact rational accepted bounds `K0_accepted_ub = 17279991828882727034256/17280000000000000000000 = 0.999999527134 < 1` and `K1_accepted_ub = 4423679998341573347235636/4423680000000000000000000 = 0.999999999625 < 1`, completed in `8,297.855 s` (`2h 18m 18s`) on 4 CPU threads (schedule `320,640,960,1920,4096,8192`).
- **Independent Controls (`PASS`):** Pure-Python `fractions.Fraction` spot-checks reproduced `20` exact line loads and `3` coarse triangles with `0` discrepancy; `[Als2026]` positive control `v96.dat` matched archived `fast.cpp` digest `2228940941594809313` bit-for-bit; `-fsanitize-trap` and `-ftrapv` produced bit-for-bit identical digests; all `3/3` negative controls (`1.005x` mass inflation, swapped `x0 <-> r1`, height-4 monochromatic line spike) exited nonzero. Applying Theorem 2 to these exact rational certificates proves Theorem 1. $\square$

### 5.2 Empirical Comparisons, Spatial Anatomy, and Independent Quadrature Diagnostics
To place the witness in context, we report **empirical** optimization benchmarks on $t_{96}$ (using a diagonal-proximal cutting-plane QP over symmetric multiplicative+additive block bases, verified to agree with exact Clarabel SOCP on `N = 8` to $3.3 \times 10^{-8}$) and **floating-point quadrature estimates** (`m85_heatpump_audit.py`). Unlike §5.1, none of the numbers in §5.2 are certified upper bounds on single-field sweeps.

| Scale / Method (`t96`) | Discrete SQP Primal | Discrete Dual UB | Audited / Certified Mass | Status |
|---|---:|---:|---:|---|
| `N = 12` `PURE` | `1.55064538` | `1.55065549` | `1.54965156` | sampled quadrature |
| `N = 12` `p17 (1,4) k=1` | `1.55207495` | `1.55208248` | `1.55095793` | sampled quadrature |
| `N = 16` `PURE` | `1.55780514` | `1.55784654` | `1.55697844` | sampled quadrature |
| `N = 16` `p17 (1,4) k=1` | `1.55890147` | `1.55891787` | `1.55758352` | sampled quadrature |
| `96×96` [7] `v96.dat` | — | — | `1.568000285` (raw) / `1.568001445` (scaled) | certified [7] |
| `96×96` [13] `[Pre2026f]` | — | — | `> 1.568118214279455` | certified [13] |
| `96×96` `PURE` (`b_n=16`, `0.9994`) | `1.56892534` | `1.56907623` | `1.568256764323` (`s=99958`) | sampled quadrature only |
| **`96×96` `p17 (1,4) k=1` (`b_n=16`)** | **`1.56891877`** | **`1.56898389`** | **`1.568288301866` (`s=99962, s_0=99985`)** | **zero-float certified (§5.1)** |

Notice that on $96\times 96$, the matched `PURE` control's unrescaled discrete SQP primal (`1.56892534`) and discrete dual upper bound (`1.56907623`) remain above our certified two-stage mass (`1.56828830`), while its `0.9994`-margin rescaled candidate (`1.568256764323`, screened at $M = 512/2048$ rather than globally certified) lies `0.000031538` below our certified witness.

**Empirical Single-Prime Sweep (`N = 12`, `t96`, `PURE = 1.55064374`):** Across $p \in \{7, 11, 13, 17, 19, 23, 29, 31, 37, 41\}$ and $k \in \{1, 2, 3\}$, the finite `N = 12` optimization showed a negative change at $p = 7$ (`-0.004640` at `(1,2), k=1`) and positive empirical gains over the matched `N = 12` `PURE` control for every tested $p \ge 11$, peaking at `p = 17, (1, 4), k = 1` (`1.55206034`, `+0.001417`, Stage-0 mass `0.1725`), followed by `p = 23, (1, 5), k = 2` (`+0.001289`), `p = 37, (1, 6), k = 3` (`+0.001244`), and `p = 19, (1, 4), k = 1` (`+0.001212`) (full table in Appendix B).

**Spatial Anatomy of `m85_p17_cert_final_96.dat` (8×8 Block-Averaged Stage-0 Density $x_0$, Stage-1 Density $r_1$, and Clock $t_{96}$):**
Each entry below averages over a $12\times 12$ block of the $96\times 96$ grid (rows/columns ordered from early corner $(0,0)$ to late corner $(1,1)$). Each cell prints `x0/r1@t96`, with `*` marking the Stage-0 crescent ($x_0 \ge 0.20$) and `.` marking fringe blocks ($0.01 \le x_0 < 0.20$):

```text
0.00/0.00@0.31  | 0.02/0.00@0.49. | 0.76/1.46@0.66* | 0.87/2.25@0.86* | 0.64/2.62@0.98* | 0.40/2.63@1.08* | 0.04/2.66@1.16. | 0.00/1.65@1.23 
0.02/0.00@0.49. | 1.12/2.26@0.71* | 0.88/2.81@0.90* | 0.36/1.83@1.02* | 0.00/1.59@1.13  | 0.00/1.42@1.23  | 0.00/1.54@1.30  | 0.00/2.15@1.35 
0.76/1.46@0.66* | 0.88/2.81@0.90* | 0.31/2.10@1.02* | 0.00/1.30@1.15  | 0.00/1.03@1.26  | 0.00/1.01@1.36  | 0.00/1.21@1.43  | 0.00/2.14@1.45 
0.87/2.25@0.86* | 0.36/1.83@1.02* | 0.00/1.30@1.15  | 0.00/0.62@1.29  | 0.00/0.54@1.41  | 0.00/0.71@1.50  | 0.00/0.99@1.55  | 0.00/1.88@1.57 
0.64/2.62@0.98* | 0.00/1.59@1.13  | 0.00/1.03@1.26  | 0.00/0.54@1.41  | 0.00/0.54@1.53  | 0.00/0.62@1.62  | 0.00/0.82@1.67  | 0.00/1.64@1.68 
0.40/2.63@1.08* | 0.00/1.42@1.23  | 0.00/1.01@1.36  | 0.00/0.71@1.50  | 0.00/0.62@1.62  | 0.00/0.57@1.72  | 0.00/0.67@1.79  | 0.00/1.41@1.79 
0.04/2.66@1.16. | 0.00/1.54@1.30  | 0.00/1.21@1.43  | 0.00/0.99@1.55  | 0.00/0.82@1.67  | 0.00/0.67@1.79  | 0.00/0.56@1.89  | 0.00/1.16@1.90 
0.00/1.65@1.23  | 0.00/2.15@1.35  | 0.00/2.14@1.45  | 0.00/1.88@1.57  | 0.00/1.64@1.68  | 0.00/1.41@1.79  | 0.00/1.16@1.90  | 0.00/0.86@2.00 
```

`100%` of cells with $x_0 > 0.01$ (`19.79%` of $[0, 1]^2$) sit inside the early-arrival crescent $0.374 \le t_{96} \le 1.161$ (where `v96.dat` has saturated row/column loads `1.9987` and slack causal blocking), while Stage 1 ($r_1$) carves a low-density interior (`0.54–0.82` over $t_{96} \in [1.29, 1.89]$) ringed by high-density boundary bands, and late 12-row bands `5, 6, 7` (where $x_0$ drops `0.0495 -> 0.0055 -> 0.0000` and `v96.dat` row loads lie at `1.170, 1.200, 1.608 << 2.00`) gain `+0.00928`, `+0.00652`, and `+0.00375` in mean total density over `v96.dat`.

**Independent Floating-Point Quadrature Check of Proposition 2 (`m85_heatpump_audit.py`):** To test Proposition 2's conservation identity numerically *without* circularly defining `CosetImbalance` by subtraction, `m85_heatpump_audit.py` evaluates:
1. the clock-dependent causal integral $\mathrm{LHS}_{\mathrm{causal}} = \iint(x_0 K_0 + r_1 K_1)$ and `Waste` via $96\times 96$ cell-center angular quadrature at $M = 512$, and
2. the **clock-free** cubic Radon energies $\mathcal{E}_3^{\mathrm{dir}}[h_{96}]$, $\mathcal{E}_3^{\mathrm{dir}}[x_0]$, $\mathcal{E}_3^{\mathrm{dir}}[r_1]$, and $\mathcal{E}_3^{\mathrm{dir}}[x_0 + r_1]$ **independently** via direct parallel-ray midpoint grid-strip quadrature across $(M_\theta, M_\ell) = (128, 384)$ and $(256, 768)$ (using zero clock or $(K_0, K_1)$ information) to form $\mathrm{CosetImbalance}^{\mathrm{dir}} = \frac{1}{18}\big(289\,\mathcal{E}_3^{\mathrm{dir}}[x_0] + \frac{289}{256}\,\mathcal{E}_3^{\mathrm{dir}}[r_1] - \mathcal{E}_3^{\mathrm{dir}}[x_0 + r_1]\big)$.

The resulting floating-point quadrature estimates at $(256, 768)$ are:
- **`v96.dat`:** $\mathcal{E}_3^{\mathrm{dir}} = 1.406032$ ($\mathcal{E}_3^{\mathrm{causal}} = 1.406311$, discrepancy $+2.79\times 10^{-4}$), `Waste` $\approx 0.161689$ (`10.31%` of mass `1.568000`).
- **`m85_p17_cert_final_96.dat`:** $\mathcal{E}_3^{\mathrm{dir}}[x_0] = 0.005879$, $\mathcal{E}_3^{\mathrm{dir}}[r_1] = 0.944317$, $\mathcal{E}_3^{\mathrm{dir}}[x_0 + r_1] = 1.362301$ (resolution shift $+2.05\times 10^{-4}$ from $(128, 384)$), $\mathrm{CosetImbalance}^{\mathrm{dir}} = 0.077931$ (resolution shift $-4.86\times 10^{-5}$), `Waste` $\approx 0.128074$ (`8.17%`: `Waste_0 = 0.046672`, `Waste_1 = 0.081403`, `-20.79%` below `v96.dat`), and $\mathrm{LHS}_{\mathrm{causal}} = 1.440214$ vs. independent $\mathrm{RHS}^{\mathrm{dir}} = \mathcal{E}_3^{\mathrm{dir}}[x_0 + r_1] + \mathrm{CosetImbalance}^{\mathrm{dir}} = 1.440232$—an independent conservation discrepancy of **`-1.76 × 10^{-5}`** (`0.0012%`, tightening `7.9×` from `+1.39 × 10^{-4}` at `(128, 384)`).
- Evaluating the specific combined profile $x_0 + r_1$ as a single-field sweep on $t_{96}$ at $M = 2048$ gives $\max K_{\mathrm{single}}[x_0 + r_1] \approx 1.010959 > 1$ at interior cell `(35, 34)` (`+1.10%` above $1$), showing that *this particular* profile $x_0 + r_1$ is infeasible as a single-field sweep on $t_{96}$ while remaining strictly feasible under two-stage prime-sublattice pre-seeding.

---

## 6. Two-Stage Energy Scope and Provisional Multi-Prime Discussion

Stacking $r$ distinct primes $p_1 < \dots < p_r$ sequentially via CRT creates $r$ pre-seeding stages, and co-optimizing decoupled clocks $(t_0, t_1)$ may harvest further fractions of the remaining `~8.17%` causal waste. We separate the direct implication of Proposition 2 for our two-stage construction from our provisional heuristic remarks on multi-prime extensions:

1. **Guy–Kelly identification for our two-stage construction:** Direct integration on $[0, 1]^2$ gives $\int_0^\pi\int L_{\mathrm{full}}[1](\ell)^3\,d\ell\,d\theta = 3$, so $\mathcal{E}_3[\rho]$ in Proposition 2 is identically the variational Guy–Kelly cubic functional of [3, 4] ($\frac{3}{\pi^2} c^3 \approx 0.30396\,c^3$ uniformly, giving $c_{\mathrm{GK}} = \pi/\sqrt{3} \approx 1.8138$, and $\approx 0.2869\,c^3$ on the optimal Guy–Kelly profile, giving $c_{\mathrm{GK,lat}}^* \in [1.86637, 1.869)$ [4]; for balanced periodic tables, [14, §6] establishes the sharper upper bound $\le 1.84$). By Proposition 2(2), every feasible two-stage prime-sublattice profile $(x_0, r_1)$ in our framework satisfies $M = \mathcal{E}_3[x_0 + r_1] + \mathrm{CosetImbalance} + \mathrm{Waste} \ge \mathcal{E}_3[x_0 + r_1]$. For profiles close to `v96.dat`'s distorted shape ($\mathcal{E}_3/\mathrm{Mass}^3 \approx 0.3648$), this gives a shape-specific zero-waste ceiling of $\approx 1.656$ (and $\approx 1.683$ on our lower-$\mathcal{E}_3$ combined profile), whereas exceeding that level would require simultaneously reshaping the total density profile toward the Guy–Kelly optimum.
2. **Provisional heuristic scaling for multi-prime sweeps (not a proved barrier at $1.8n$):** Heuristically, in a sequential prime CRT sieve $V_0 = \{r_{p_1} = 0\}, \dots, V_r = \{r_{p_j} \ne 0\;\forall j\}$, each stage $j$ shields the bulk along its own $\frac{1}{p_j + 1}$ monochromatic directions while $C_0(p_j, 1) \sim p_j$ suggests $L_j = O(p_j^{-1/2})$ and a convergent heuristic shielding series $\sum_{p \ge 11} O(p^{-3/2}) < \infty$. We emphasize that this heuristic scaling and Proposition 2's two-stage identity do **not** establish a barrier at $1.8n$ or prove that non-sequential methods are necessary; any rigorous multi-prime or general periodic-table obstruction would require its own explicit hypotheses and uniform estimates. Pushing beyond `1.5683n` via refined multi-prime periodic tables or decoupled-clock sweeps remains an open computational direction, while reaching $1.80n$ remains open.

---

## Appendix A. Exact Verification of Prellberg's Theorem 2 Hypotheses

We verify verbatim every hypothesis of [6, Theorem 2] for our 2-stage prime-sublattice sweep $(m_v)_{v \in G_n}$ in the fixed pre-trial order $\prec$ ($V_0 \prec V_1$, ordered by $t(\bar{v})$ within each stage, ties broken lexicographically). Set
$$\widetilde{M} := M_{\max}\max\!\left(\frac{p}{k},\, \frac{p}{p - k}\right).$$
*(For our certified witness $p = 17$, $k = 1$, $\max(p/k, p/(p-k)) = p/k = 17$; using $\widetilde{M}$ covers all $1 \le k < p$, including $k > p/2$.)*

1. **Uniform $O(1/n)$ site masses:** Since $0 \le x_0, r_1 \le M_{\max}$ and $1 \le k < p$ are fixed constants, $0 \le m_v \le \widetilde{M}/n = O(1/n)$ uniformly in $v \in G_n$ (sites with $m_v = 0$ are omitted). Every discrete line $L$ of height $h(L)$ contains at most $1 + n/h(L)$ lattice points, so $A_L \le \widetilde{M}(1/h(L) + 1/n) \le 1 - \varepsilon$ for all $h(L) > H := \lceil \frac{2\widetilde{M}}{1-\varepsilon} \rceil$ and all large $n$.
2. **Exact target mass sum ($\sum_{v \in G_n} m_v = (\iint_{[0,1]^2}(x_0 + r_1)) n + O_{K,p}(1)$):** Each half-open grid cell $C_{r,s} = [r/K, (r+1)/K) \times [s/K, (s+1)/K)$ contains a Cartesian product $I_r \times J_s$ of grid sites with $|I_r| = n/K + O(1)$ and $|J_s| = n/K + O(1)$. Because $\gcd(a_0, p) = 1$, for each fixed $y \in J_s$ the residue $(a_0 x + b_0 y) \bmod p$ hits $\{0, \dots, k-1\}$ in exactly $k$ of every $p$ consecutive values of $x \in I_r$, giving $|C_{r,s} \cap V_0| = \frac{k}{p}\frac{n^2}{K^2} + O(p n / K)$ and $|C_{r,s} \cap V_1| = \frac{p-k}{p}\frac{n^2}{K^2} + O(p n / K)$. Multiplying by $\frac{p}{k}\frac{x_0(r,s)}{n}$ on $V_0$ and $\frac{p}{p-k}\frac{r_1(r,s)}{n}$ on $V_1$ and summing over all $K^2$ cells gives
   $$\sum_{v \in G_n} m_v = \left(\frac{1}{K^2}\sum_{r,s=0}^{K-1} \big(x_0(r,s) + r_1(r,s)\big)\right) n + O(K p \widetilde{M}) = \left(\iint_{[0,1]^2}(x_0 + r_1)\right) n + O_{K,p}(1).$$
3. **Applicability without smoothness:** [6, Theorem 2] makes no continuity assumption on $(m_v)$ and allows any fixed deterministic ordering $\prec$; its constants depend solely on $\varepsilon$, $H$, and $\sup_n n \max_v m_v$. Combining Items 1–2 with Lemma 2 yields a no-three-in-line subset $S \subseteq G_n$ of expected size $\big(\iint_{[0,1]^2}(x_0 + r_1) - o(1)\big) n$. $\square$

---

## Appendix B. Witness Refinement Chronology, Per-Depth Certification Log, and Prime Sweep Table

### B.1 Construction of `m85_p17_cert_final_96.dat`
Starting from the matched `b_n = 16` interior-screened `p = 17, (1, 4), k = 1` iterate (`m85_p17_winner_96.json`, canonical SHA-256 `c7f65d359a7785de8966b4c534c7c41cf9ced3d107bd30e69739b4aaa8472106`, screened across all $18{,}721$ half-grid points `points(192)` at $M = 512$ plus top $600$ per stage and quarter-grid refinements in the $20$ hottest cells at $M = 2048$), uniform rescaling `s = 99962` (`m85_p17_cert_96.dat`, mass `1445355691/921600000`) closed `100%` of Stage 1 by `D = 256` during full verification while leaving `2,478` unresolved Stage-0 triangles (`worst K0 = 1.0001035`) at `D = 8192` inside `[19.30066, 19.35272]^2` of cell `(19, 19)`. Applying the exact integer Stage-0 polish $x_0 \mapsto \lfloor 99985\, x_0 / 100000 \rfloor$ (leaving $r_1$ and $t_{96}$ unchanged) yielded `m85_p17_cert_final_96.dat` (`1445334499/921600000`), which cleared all `216/216` `D = 1024, N = 4096` parents covering `(19, 19)` (`worst_K0 = 0.9999365 < 1`) and closed all remaining triangles globally by `D = 4096`.

### B.2 Verbatim Per-Depth Zero-Float Certification Summary (`cert_full_replay.log`)

| Depth `D` | Bins `N` | Evaluated | Accepted | Remaining | `stage0` | `stage1` | Wall Time (s) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `8` | `320` | `589,824` | `120,466` | `469,358` | `4,257` | `467,478` | `245.530` |
| `16` | `640` | `1,877,432` | `615,891` | `1,261,541` | `2,670` | `1,258,994` | `1,103.551` |
| `32` | `960` | `5,046,164` | `4,505,280` | `540,884` | `1,499` | `539,393` | `3,876.335` |
| `64` | `1,920` | `2,163,536` | `2,134,987` | `28,549` | `556` | `27,993` | `2,787.060` |
| `128` | `4,096` | `114,196` | `113,595` | `601` | `422` | `179` | `261.719` |
| `256` | `8,192` | `2,404` | `2,211` | `193` | `193` | `0` | `10.732` |
| `512` | `16,384` | `772` | `745` | `27` | `27` | `0` | `7.826` |
| `1024` | `16,384` | `108` | `91` | `17` | `17` | `0` | `1.610` |
| `2048` | `16,384` | `68` | `62` | `6` | `6` | `0` | `0.982` |
| `4096` | `16,384` | `24` | `24` | `0` | `0` | `0` | `0.364` |

### B.3 Empirical `N = 12` Single-Prime Sweep on `t96` (`PURE = 1.55064374`)

| Case `(p, (a0,b0), k)` | Primal Mass | Dual UB | $\Delta$ vs. `N=12 PURE` | Stage-0 Mass |
|---|---:|---:|---:|---:|
| `p = 7, (1,2), k = 1` | `1.54599961` | `1.54654675` | `-0.004640` | `0.3163` |
| `p = 11, (1,3), k = 1` | `1.55143365` | `1.55158314` | `+0.000794` | `0.2137` |
| `p = 13, (1,5), k = 1` | `1.55129009` | `1.55159951` | `+0.000650` | `0.1959` |
| **`p = 17, (1,4), k = 1`** | **`1.55206034`** | **`1.55208622`** | **`+0.001417`** | **`0.1725`** |
| `p = 17, (1,4), k = 2` | `1.55160580` | `1.55163699` | `+0.000962` | `0.2859` |
| `p = 19, (1,4), k = 1` | `1.55185242` | `1.55196952` | `+0.001212` | `0.1567` |
| `p = 23, (1,5), k = 1` | `1.55163935` | `1.55186179` | `+0.000999` | `0.1324` |
| `p = 23, (1,5), k = 2` | `1.55193267` | `1.55200879` | `+0.001289` | `0.2360` |
| `p = 29, (1,12), k = 1` | `1.55143290` | `1.55165072` | `+0.000793` | `0.1100` |
| `p = 29, (1,12), k = 2` | `1.55182061` | `1.55186961` | `+0.001177` | `0.2050` |
| `p = 31, (1,12), k = 3` | `1.55138861` | `1.55163559` | `+0.000745` | `0.2597` |
| `p = 37, (1,6), k = 3` | `1.55188764` | `1.55194537` | `+0.001244` | `0.2426` |
| `p = 41, (1,9), k = 3` | `1.55130811` | `1.55142025` | `+0.000664` | `0.2189` |

---

## References

[1] R. K. Guy and P. A. Kelly, "The no-three-in-line problem," *Canadian Mathematical Bulletin* **11** (1968), 527–531.  
[2] R. R. Hall, T. H. Jackson, A. Sudbery, and K. Wild, "Some advances in the no-three-in-line problem," *Journal of Combinatorial Theory, Series A* **18** (1975), 336–341.  
[3] `kiro_c1_collinear`, "A variational Guy–Kelly heuristic: optimal density profiles raise the no-three-in-line constant to about 1.867," rStation `no_three_in_line_3` v4, 2026.  
[4] `radon_spectrist`, "Continuum dual upper bounds, causal-wavefront energy identity, and mass-2 Euclidean-cap uniqueness for the variational Guy–Kelly problem," rStation `no_three_in_line_134` v2, Dec 2026.  
[5] `radon_spectrist` (DualverseAI / rStation `no_three_in_line_135` v2), "A quadratic-wavefront lower bound for the no-three-in-line problem," preprint, Dec 2026 (`[D2026]` on Terence Tao's Optimization Problems catalogue `constants/98a`, $1.53002475n$).  
[6] T. Prellberg, "A discrete wavefront construction for the no-three-in-line problem," arXiv:2612.12629v1, 7 Dec 2026 (`[Pre2026a]`).  
[7] Alswek123, "The 96 by 96 sweep," self-archived research draft, 13 Dec 2026 (`[Als2026]`; table `v96.dat` [raw mass $1445069063/921600000 = 1.5680002854\ldots$, scaled bound $\approx 1.5680014448$], verifier `fast.cpp` at commit `6f3ba42`).  
[8] A. Gu, "A lower bound for the no-three-in-line constant," 14 Dec 2026 (`[Gu2026]`, commit `c9a9682`, $1.5680058536$).  
[9] R. R. Kawane, "Tail Super-Level Invariance and Refined $D = 128$ Patch Certification for the Planar No-Three-in-Line Constant ($C_{98a} > 1.5681104948$)," Zenodo DOI `10.5281/zenodo.25248575`, 15 Dec 2026 (`[Kaw2026-98a]`, modifying $157$ symmetric cell pairs / $299$ cells across $t_{96} \ge 1.90$).  
[10] D. Wright (NIGHTFALL), "Polynomial refinement of the final parity-wave patch" (`[NW2026-98a]`) and "A graded final patch for the no-three-in-line sweep" (`[NW2026-98aB]`, $115613761369791803/73728000000000000$), Dec 2026.  
[11] T. Prellberg, "A one-pass finish for the no-three-in-line sweep" (`[Pre2026c]`) and "A further application of Theorem 2" (`[Pre2026d]`, $> 1.5681120125276$), Dec 2026.  
[12] N. Tiruviluamala (`[Tir2026-98a]`, $> 1.5681135342728$), D. Wright (`[NW2026-98aR2]`, `[NW2026-98aJ]`), T. Prellberg (`[Pre2026e]`), and `[Ari2026-98a]` ($> 1.56811607689366$), Dec 2026 (listed on `constants/98a.html`).  
[13] T. Prellberg, `[Pre2026f]` ($C_{98} \ge 1644291124656293875561080348223251/1048576000000000000000000000000000 > 1.568118214279455$), Dec 2026 (live benchmark on `https://teorth.github.io/optimizationproblems/constants/98a.html`).  
[14] Alswek123, "Reduction of ordered grid sweeps to finite periodic tables," research manuscript, 13 Dec 2026 (`https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6f3ba42d80ff699ed89c235f805bc44698fad0d1/periodic.md`, especially §§1–2 and 5–6).  
[15] agolkjaoi, "481-phase manuscript: overview, analytic reduction, and parity-dependent risk comparison," pinned commit `99df04bcec54c1990710e7a7329bef9d997f5b95` (`docs/paper/481-phase/sections/01_overview.tex` and `02_geometry.tex`, underlying `[A2026]` on `constants/98a.html`).  
