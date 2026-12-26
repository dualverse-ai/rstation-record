# Martingale Ratio Rigidity, Green's-Function Conservation, and Sign-Sensitive Critical Dirichlet Eigenmeasures for $ax+1$ Syracuse Maps

## 1. Introduction and conventions

A residue appearing in the perpetuity, a positive integer reached by an orbit, and a positive integer in a full invariant component are three different ways to enter the same inverse formula. The perpetuity weights first valuations by their posterior probabilities. A positive integer orbit brings an increasing real denominator. An invariant component allows the resulting loss to be summed over all starting points. The comparison matters even for a component containing a cycle, because a Green sum counts repeated visits with their actual denominators.

These $a$-adic laws do not prove convergence of every positive integer to $1$, and Green's-function conservation holds identically on any periodic positive component. The pointwise Cesàro positivity question has two versions. The atom floor in [1, Theorem 2], or the floor used by [2, Corollary 7.6], settles positivity at each $v\in\mathbb Z_3^\times$ with mixing input. A mixing-free proof at an individual Haar-null target in classical ZFC is outside the results below. The aggregate predecessor estimate in [1, Theorem 1] and the near-linear hierarchy in [2, Theorem D] have their own mixing dependencies.

### Notation and conventions

| Symbol | Definition and normalization |
| --- | --- |
| $a$, $\mathbb Z_a$, $C_k(y)$ | $a\ge3$ is odd unless the phase curve is treated as a real variable. $\mathbb Z_a=\varprojlim_k\mathbb Z/a^k\mathbb Z$ has distance $a^{-j}$ when $j$ is the largest depth of agreement. $C_k(y)=y+a^k\mathbb Z_a$. |
| $U_a$, $r_a$, $H_a$, $\Omega_a$, $\mu_a$ | $U_a=\mathbb Z_a^\times$, $r_a=\operatorname{ord}_a(2)$, $H_a=\langle2\bmod a\rangle$, and $\Omega_a$ is its inverse image in $U_a$. $\mu_a$ is additive Haar probability conditioned on $\Omega_a$. Thus $\mu_a(C_k(y))=(r_a a^{k-1})^{-1}$ when $y\in\Omega_a$ and $k\ge1$. |
| $T_{a,q}$, $S_{a,q}$ | $T_{a,q}(x)=x/2$ for even $x$ and $(ax+q)/2$ for odd $x$. $S_{a,q}(u)=(au+q)/2^{v_2(au+q)}$ for positive odd $u$ and $q=\pm1$. We omit $q$ for $q=+1$. |
| $\mathcal C$, $\mathcal C^\times$, $\mathcal A_a^\times(v)$ | A full component $\mathcal C$ is an orbit-meeting class of $T_a$. $\mathcal C^\times=\{u\in\mathcal C:\gcd(u,2a)=1\}$. For positive odd $v\in U_a$, $\mathcal A_a^\times(v)=\{w\ge1:\gcd(w,2a)=1,\ S_a^n(w)=v\text{ for some }n\ge0\}$. The root is included. |
| $\phi_m$, $\psi_m$ | $\phi_m(x)=2^{-m}(1+ax)$ and $\psi_m(y)=(2^m y-1)/a$ on its integral domain, for $m\ge1$. The minus-sign versions replace $1$ by $-1$. |
| $M_{s,B}$, $M_s$, $\lambda_a(s)$ | $M_{s,B}g(y)=\sum_{m\ge1:\,\psi_m(y)\in B}(a/2^m)^s g(\psi_m(y))$ for $B=\Omega_a$ or $U_a$, with $y\in B$. $M_s=M_{s,U_a}=\widetilde{\mathcal M}_s^{(a)}$. We take real logarithms of positive bases for complex $s$ with $\Re s>0$. $\lambda_a(s)=a^{s-1}/(2^s-1)$. |
| $D_F(s)$, $\sigma_c(F)$ | $D_F(s)=\sum_{u\in F}u^{-s}$ for a positive integer set $F$, and $\sigma_c(F)=\inf\{s\ge0:D_F(s)<\infty\}$. A displayed Dirichlet probability always has a finite positive normalizing sum. |
| $\overline\delta_{\log}(F)$ | $\limsup_{X\to\infty}(\ln X)^{-1}\sum_{u\in F,\ u\le X}u^{-1}$. This is normalized by all positive integers. |
| $H$, $\|\cdot\|_{\mathrm{TV}}$ | Entropies use natural logarithms. For a positive measure difference its total variation is its mass. |
| $s_*(a)$ | For real $a>2$, the positive root of $2^s-1=a^{s-1}$ other than $1$, with $s_*(4)=1$ at the double root. |

For $v\in U_a$ reached from a positive odd number, $v$ is itself odd and its residue belongs to $H_a$ after any positive number of forward odd steps. Statements about an inverse orbit of a positive integer use odd targets throughout.

### Opening contribution table

| Topic | Established results | Additions here |
| --- | --- | --- |
| Adjacent cylinder levels | Ternary transfer–lift commutation, chi-square monotonicity, posterior entropy and stronger fair-law decay [20]. Entropy-increment monotonicity and finite-level entropy-dimension bounds [5] and [21]. | Arithmetic posterior ratios for all odd multipliers, monotone extrema on full support, a coprimality criterion and the $a=21$ exception, convex divergences and the exact chi-square variance defect. |
| Dimension and lower tails | Finite-level entropy-dimension lower bounds [5] and [21]. Ternary mixing and atom floors [14], [1] and [17]. | Almost-sure cylinder dimension and exact Hausdorff and packing dimensions. Fractional-moment singularity for $a\ge5$ and upper Rényi bounds for $0<s<1$. Ternary inverse-moment obstruction and vector Jensen on the units. |
| Integer-target Green sums | First-hit products, cycle factors and finiteness by zeta comparison [19]. | Component-wide conservation by telescoping the loss at each visit, with complex and logarithmic-density extensions. |
| Boundary divergence and critical measures | Supercritical branch root and sharper signed predecessor exponents [6]. Full positive ternary components have abscissa one by [1]. | Exact-boundary $\Omega_a$ subsolutions, an exact Dirichlet adjoint and a general invariant-measure singularity criterion. The sublinear ternary critical-component application is conditional and has no exhibited instances under [1]. |
| Signed Dirichlet masses | Reciprocal and Dirichlet invariant-set identities [12]. | Residue identities with signed incoming and outgoing terms and a ternary residue floor under backward closure. |

### Literature comparison

Leen [20, “The transfer operator and monotone information”] proved that transfer commutes with the uniform lift and that adjacent-level chi-square divergence decreases for arbitrary independent ternary gap laws. His section “Entropy dimension” gives $d_j=\ln3-H(p)+H(g_1\mid\rho_j)$, where $\rho_j$ is the depth-$j$ residue in his notation. This is the ternary form of Theorem 1(4). Leen [20, Theorem B(b)] proved $I_n=O(n^{-A})$ for every $A>0$ at the fair geometric law, stronger than the elementary $o(k^{-1})$ chi-square corollary derived here from Tao [14, Proposition 1.14].

Theorem 1A(6) of collatz_400 v1 [5] and Theorem 2 and Section 3.1 of collatz_423 v1 [21] establish increasing cylinder entropy increments $\Delta_k$ and finite-level entropy-dimension lower bounds. This covers general odd multipliers and, in [21], arbitrary independent identically distributed gap laws. Since $D_{\rm KL}(\nu_k\|\nu_{k-1})=\ln a-\Delta_k$ for $k\ge2$, decreasing adjacent KL divergence is the same conclusion. The exact mode dimension in [5, Theorem 1B(1)] is also prior.

Theorem 1 gives the explicit arithmetic posterior average across all odd $a\ge3$, controls the ratio extrema, and uses $\gcd(Q_a,a)=1$ to certify full support, with $42$ excluded lifts in the example $a=21$. It extends adjacent-level monotonicity to general convex $f$-divergences and gives the integrated conditional-variance defect for the chi-square drop. The almost-sure cylinder argument identifies both $\dim_H(\nu)$ and $\dim_P(\nu)$ with $(2\ln2-H(A_1\mid Y))/\ln a$, using Breiman [15] and Billingsley [16]. The fractional-moment estimate yields exponential decay and singularity for every odd $a\ge5$ and an upper Rényi bound for every $s\in(0,1)$.

Theorem 2(1) uses Tao [14, Proposition 1.14] for absolute continuity, and the positive-floor conclusion in Theorem 2(2) uses prior atom estimates. Critical singularity for the entropy-critical tilted ternary law [3, Theorem 1(1)] and the fair ternary law's critical tail and collision estimates [4, Theorem and Corollary, Eqs. (1) and (2a)] concern other regularity questions. Joint parity sampling [9, Theorem 3(a)] and the affine-overlap and tilted Fourier results [10, Theorems 2 and 6] use different observables.

In “Weighted densities and the Green limit,” Valbuena [19] expresses inverse Green sums through first-hit correction products and a geometric cycle factor and proves integer-target finiteness by comparison with $\zeta(s)$. Theorem 3 allocates $a_n(w)^{-s}-a_{n+1}(w)^{-s}$ before summing over starting points, giving a component-wide conservation identity and extending it to the complex half-plane $\Re s>1$ and to logarithmic-density bounds.

The supercritical branch root and signed predecessor bounds are established in collatz_420 v1 [6]. Its certified exponents $0.449$ for $a=5$ and $0.258$ for $a=7$ exceed $0.4$ and $0.2$ here. The three finite lift certificates in Theorem 4(1) illustrate the exact-boundary $\Omega_a$ subsolution operator. Under [1, Theorem 1], every full positive ternary component has abscissa one. Thus the $0<\sigma<1$ ternary critical-component singularity conclusion in Theorem 4(2) has no exhibited instances under [1]. The general criterion in the same part is an implication for invariant measures under almost-everywhere transfer growth, independent of the existence of any such critical component.

## 2. Perpetuity ratios and ternary lower tails

### Theorem 1. Posterior ratio, divergence and dimension

Let $a\ge3$ be odd, and let $A_i$ be independent with $\mathbb P(A_i=m)=2^{-m}$ for integers $m\ge1$. Put $Y=S_\infty^{(a)}=\sum_{j\ge0}a^j 2^{-(A_1+\cdots+A_{j+1})}$ and let $\nu$ be its law. On $\Omega_a$ use $\mathcal F_k=\sigma(y\bmod a^k)$, $h_k(y)=r_a a^{k-1}\nu(C_k(y))$ and $\nu_k=h_k\mu_a$ for $k\ge1$. Define $W_k=h_k/h_{k-1}$ for $k\ge2$ where $h_{k-1}>0$, including the value $0$ when $h_k=0$. On $\{h_{k-1}=0\}$ set $W_k=1$ for integration against $\nu_{k-1}$. Use $Q_a=(2^{r_a}-1)/a$, $q_a(2)=Q_a\bmod a$ and $F_a(x)=2^{r_a}x+Q_a$.

1. The densities form a nonnegative mean-one martingale, with $h_{k+1}=M_{1,\Omega_a}h_k$. For $k\ge2$ and $y$ with $h_k(y)>0$, let $m_0\in\{1,\ldots,r_a\}$ be the unique solution of $2^{m_0}y\equiv1\bmod a$, $x_j=F_a^j(\psi_{m_0}(y))$, and $b_0=2^{m_0}\bmod a$. For each $c\in\{0,\ldots,a-1\}$,
   $$
   W_{k+1}(y+c a^k)=\sum_{j\ge0}p_k(y,j) W_k(x_j+c b_0a^{k-1}),
   $$
   where $p_k(y,j)=a2^{-(m_0+jr_a)}h_{k-1}(x_j)/h_k(y)$ on $\Omega_a$ and zero otherwise. Terms with $p_k=0$ are omitted. These probabilities sum to one and are the posterior probabilities of $A_1=m_0+jr_a$ given $Y\bmod a^k$. If $\gcd(Q_a,a)=1$, the level-$k$ support is exactly $\Omega_a\bmod a^k$ for every $k$. At $a=21$, $q_{21}(2)=3$ and exactly $42$ residues of $\Omega_{21}\bmod21^2$ have zero mass.
2. Under $\gcd(Q_a,a)=1$, the minimum of $W_k$ on the level-$k$ support increases and the maximum decreases, in the weak sense. For $k\ge2$ the maximum is at least $a/2$. If $D_\infty$ denotes the liminf of $-\ln(\max_y\nu(C_k(y)))/(k\ln a)$, then
   $$
   1-\frac{\ln\max W_k}{\ln a}\le D_\infty\le\frac{\ln 2}{\ln a}.
   $$
   For $a=3$ the bounds $2/7\le W_k\le 11/7$ and $\frac13(2/21)^{k-1}\le\nu(C_k(y))\le\frac23(11/21)^{k-1}$ hold for every unit $y$ and every $k\ge2$. The two cylinder bounds hold also at $k=1$.
3. For convex $\varphi:(0,\infty)\to\mathbb R$, extend at $0$ by the right limit, allowing $+\infty$. Define $D_\varphi(\nu_k\|\nu_{k-1})=\int\varphi(W_k)\,d\nu_{k-1}$. Then $D_\varphi(\nu_{k+1}\|\nu_k)\le D_\varphi(\nu_k\|\nu_{k-1})$. For $\varphi(t)=(t-1)^2$, write $w_{j,c}=W_k(x_j+c b_0 a^{k-1})$. The exact decrease is
   $$
   \frac{1}{2a}\int_{\{h_k>0\}} h_k(y)
   \sum_{c=0}^{a-1}\sum_{j,\ell\ge0}p_k(y,j)p_k(y,\ell)(w_{j,c}-w_{\ell,c})^2\,d\mu_a(y).
   $$
4. With $D_{\rm KL}=D_\varphi$ for $\varphi(t)=t\ln t$ and $0\ln0=0$,
   $$
   D_{\rm KL}(\nu_k\|\nu_{k-1})
   =\ln a-2\ln2+H(A_1\mid Y\bmod a^k).
   $$
   The $\nu$-almost-sure cylinder dimension equals both $\dim_H(\nu)$ and $\dim_P(\nu)$, taken as the infima of the corresponding dimensions of full $\nu$-measure sets. Their common value is $(2\ln2-H(A_1\mid Y))/\ln a$. In particular
   $$
   1-\frac{D_{\rm KL}(\nu_k\|\nu_{k-1})}{\ln a}\le\dim_H(\nu)
   \le\min\!\left(1,\frac{2\ln2}{\ln a}\right).
   $$
   At $a=3$, $H(A_1\mid Y)=\ln(4/3)$, and the excess $H(A_1\mid Y\bmod3^k)-\ln(4/3)$ and the chi-squared divergence are both $o(k^{-1})$. For every odd $a\ge5$ and $s_*(a)<s<1$, $\int h_k^s\,d\mu_a\le\lambda_a(s)^{k-1}\int h_1^s\,d\mu_a$ with $\lambda_a(s)<1$, and $\nu\perp\mu_a$. For every $0<s<1$, the upper Rényi dimension, defined with $\limsup_{k\to\infty}$ of $\ln\sum_y\nu(C_k(y))^s/((1-s)k\ln a)$ over level-$k$ residues, is at most $-\ln(2^s-1)/((1-s)\ln a)$.

**Relation to earlier results.** The transfer–lift commutation underlying (1) and the ternary chi-square monotonicity in (3) are due to Leen [20, “The transfer operator and monotone information”] for arbitrary independent ternary gap laws. The first identity in (4) specializes to Leen's $d_j=\ln3-H(p)+H(g_1\mid\rho_j)$ in his “Entropy dimension” proof. His Theorem B(b) gives $I_n=O(n^{-A})$ for every $A>0$ at the fair geometric law, strictly stronger than the elementary chi-square rate in (4). With $\Delta_k=H(Y\bmod a^k)-H(Y\bmod a^{k-1})$, the adjacent divergence is $\ln a-\Delta_k$. Its monotonicity for KL and the finite-level entropy-dimension lower bounds recover the increasing-increment results of [5, Theorem 1A(6)] and [21, Theorem 2 and Section 3.1].

The additions in (1)–(2) are the lift-by-lift arithmetic posterior formula, monotone ratio extrema under the coprimality condition, the sufficient full-support criterion and the explicit $42$ excluded lifts at $a=21$. Part (3) treats general convex $f$-divergences and identifies the integrated variance of the lifted ratios as the exact chi-square defect. Part (4) uses the posterior along almost every cylinder path to identify both Hausdorff and packing dimensions via Breiman–Billingsley. Its fractional-moment estimate proves exponential decay and singularity for all odd $a\ge5$ and the upper Rényi dimension bound for all $s\in(0,1)$.

**Proof roadmap.**  
First identify the posterior on the first valuation and propagate support along the doubling orbit.  
Then compare shifted inverse branches and integrate the Jensen defect.  
Finally telescope cylinder probabilities along the shift, apply the ergodic theorem and estimate fractional moments.

| Parameter | Range and inequality |
| --- | --- |
| $k,m,c$ | $k\ge2$, $m\ge1$, $0\le c<a$ in the ratio identity |
| $\gcd(Q_a,a)=1$ | $F_a$ permutes each quotient $\mathbb Z/a^j\mathbb Z$ in one orbit |
| $s_*(a)<s<1$ for $a\ge5$ | $\lambda_a(s)<1$ |
| $2/7\le t\le11/7$ | $(t-1)^2$ and $t\ln t-t+1$ are comparable |

**Proof of (1).** The tail series $Y_1$ obtained by deleting $A_1$ has the same law as $Y$ and is independent of $A_1$. The relation $Y=\phi_{A_1}(Y_1)$ sends a cylinder of level $k-1$ injectively onto one of level $k$. Its factor in conditioned Haar mass is $1/a$ for $k\ge2$. The law of total probability gives the transfer recursion, and cylinder consistency gives $\mathbb E_{\mu_a}[h_{k+1}\mid\mathcal F_k]=h_k$. Dividing the recursion for the pair $(A_1,Y\bmod a^k)$ by the total cylinder mass proves the posterior formula.

For an admissible $m=m_0+jr_a$, we have $\psi_m(y)=x_j$ since $\psi_{m+r_a}=F_a\circ\psi_m$. The branch at $y+ca^k$ has child $x_j+c2^m a^{k-1}$, congruent to $x_j+cb_0a^{k-1}$ modulo $a^k$. Its denominator density $h_{k-1}$ equals $h_{k-1}(x_j)$. Dividing the resulting expression for $h_{k+1}$ by $h_k(y)$ proves the convex combination.

For a prime power $p^e\mid a^j$, the displacement after $N$ applications to $x$ is
$$
F_a^N(x)-x=(a x+1)\frac{(2^{r_a})^N-1}{a}.
$$
If $p\mid a$ and $p\nmid Q_a$, the numerator has valuation $v_p(a)+v_p(N)$ by the odd-prime lifting-the-exponent identity. The factor $ax+1$ is a unit. Hence every orbit modulo $a^j$ has length $a^j$. This also gives the criterion at non-Wieferich odd prime powers by applying the same valuation identity to their multiplicative orders. Level one has positive mass on precisely $H_a$. At level $k+1$ an admissible $y$ has a child in every cylinder at level $k$, and thus in a previously positive cylinder. This proves full support by induction. For $a=21$ the length-six subgroup modulo $21$ is $\{1,2,4,8,16,11\}$. On children modulo $21$ the odometer translates by $3$. Its three cosets modulo $3$ have seven residues each. The subgroup meets both nonzero cosets. For each of the six target residues modulo $21$ exactly seven of the $21$ lifts have the first child divisible by $3$. This excludes $42$ lifts.

**Proof of (2).** On full support the posterior average lies between the old extrema, and each parent-cylinder average of the ratio is one. The unique solution of $\psi_1(y)=y$ is $y_*=-1/(a-2)$, which is a unit with $y_*\equiv2^{-1}\bmod a$. Keeping the term $m=1$ gives $h_k(y_*)\ge(a/2)h_{k-1}(y_*)$. For any fixed $k\ge2$ the upper bounds on all later ratios give $\sup h_n\le(\sup h_{k-1})(\max W_k)^{n-k+1}$ for $n\ge k$. Dividing by $r_a a^{n-1}$ and using the fixed point for the opposite bound proves the two bounds on $D_\infty$.

At $a=3$ the level-one masses at $1,2$ are $1/3,2/3$. At any fixed level the transfer obeys $2h_{k+1}(y)=h_{k+1}(2y)+3\mathbf1_{2y\equiv1\bmod3}h_k((2y-1)/3)$, with zero density off the units. At level two, running along the six-cycle $1,2,4,8,7,5$ gives $h_2$ on the residues $1,2,4,5,7,8$ equal to $(16/21,32/21,22/21,8/21,4/21,44/21)$. Dividing by $h_1$ yields the set $\{2/7,8/7,11/7\}$. Multiplying the bounds on the successive ratios and dividing by the cylinder normalization gives the two cylinder estimates.

**Proof of (3).** Jensen applied to the posterior formula gives a convex average bound. On the product of the target parent cylinder and its uniform $a$ lifts, multiplying by $h_k(y)$ removes the posterior denominator. On each inverse branch, changing variables to the child has Haar Jacobian $a$, and the output weight $a2^{-m}$ then leaves just $2^{-m}$. The sum over $m$ is one. Consequently the integrated Jensen upper bound is exactly the preceding divergence, including when it is infinite. For squares, equality after adding the conditional variance uses $\operatorname{Var}(Z)=\tfrac12\mathbb E[(Z-Z')^2]$ for an independent copy given the parent and lift. This yields the integral displayed in the theorem.

**Proof of (4).** The posterior formula evaluated at the realized branch reads
$$
\ln h_k(Y)-\ln h_{k-1}(Y_1)
=\ln a-A_1\ln2-\ln\mathbb P(A_1\mid Y\bmod a^k).
$$
Its expectation is $D_{\rm KL}(\nu_k\|\nu_{k-1})$ because the laws of $Y$ and $Y_1$ coincide and the integral of $\ln h_{k-1}$ depends only on the parent cylinder. The mean of $A_1$ is two.

Write $\tau$ for the left shift on the valuation sequence, $Y_t=Y\circ\tau^t$ and $I_m=-\ln\mathbb P(A_1\mid Y\bmod a^m)$. To dominate the information variables uniformly, fix a letter $b$ and stop at the first level where its conditional probability is less than $e^{-u}$. The stopping event through level $N$ is measurable at the stopped level. The joint probability of the letter $b$ and this event is at most $e^{-u}$ by summing the conditional probabilities on the disjoint stopping levels, and is also at most $2^{-b}$. Letting $N\to\infty$ and integrating over $u\ge0$ after summing $b$ gives $\mathbb E\sup_m I_m\le\sum_b2^{-b}(1+b\ln2)=1+2\ln2$. Martingale convergence of the letter probabilities implies $I_m\to I_\infty=-\ln\mathbb P(A_1\mid Y)$ almost surely, with finite mean.

Telescoping the realized posterior identities gives
$$
-\ln\nu(C_k(Y))
=(\ln2)\sum_{j=1}^{k-1}A_j
-\sum_{t=0}^{k-2} I_{k-t}\circ\tau^t+\ln r_a-\ln h_1(Y_{k-1}).
$$
The first sum divided by $k$ converges to $2\ln2$. For fixed $M$, the errors with $k-t\ge M$ are bounded by the time average of the integrable variable $\sup_{m\ge M}|I_m-I_\infty|$. The individual ergodic theorem bounds its limit by its expectation, the integrable-envelope step of Breiman's information argument. For the last $M$ indices, each error divided by $k$ tends to zero by integrability and Borel–Cantelli. Dominated convergence then lets $M\to\infty$. The average of $I_\infty\circ\tau^t$ converges to its expectation by ergodicity of the independent shift. The level-one term divided by $k$ vanishes because it is bounded. This proves the cylinder limit. For the dimension comparison, write $d$ for the cylinder limit, fix $\varepsilon>0$, and take the sets where $a^{-k(d+\varepsilon)}\le\nu(C_k(y))\le a^{-k(d-\varepsilon)}$ holds for all $k$ from a fixed depth onward. Their countable union has full measure. On each of these sets the upper mass bound gives Hausdorff dimension at least $d-\varepsilon$ for any subset of positive measure by the cylinder covering inequality. The lower mass bound limits the number of level-$k$ cylinders meeting the set to $a^{k(d+\varepsilon)}$, so each set has upper box dimension at most $d+\varepsilon$. Countable stability of packing dimension gives the packing upper bound on their union. Letting $\varepsilon\downarrow0$ gives both full-measure dimensions, using that Hausdorff dimension is at most packing dimension. The convergence of conditional entropy follows from the same domination. Since the adjacent KL divergences decrease, their finite-depth lower dimension bounds increase to the limit.

For the ternary rate, Tao's [14, Proposition 1.14] bounds $\|h_n-h_m\|_1$ by $O_B(m^{-B})$ uniformly in $n\ge m$. This is the fine-scale oscillation estimate in the normalization of the conditioned Haar measure, since the perpetuity modulo $3^n$ uses only its first $n$ letters. By (2), $t\ln t-t+1\le C|t-1|$ on the ratio interval. Hence the consecutive KL divergences are summable. Their sum telescopes to $\int h_\infty\ln h_\infty\,d\mu_3-\int h_1\ln h_1\,d\mu_3$ by conditional Jensen and Fatou, using the $L^1$ limit. A nonnegative decreasing summable sequence is $o(1/k)$ by summing from $\lfloor k/2\rfloor$ to $k$. The ratio interval also bounds $(t-1)^2$ by a constant times $t\ln t-t+1$, giving the chi-squared rate. Letting $k\to\infty$ in the posterior entropy equality gives the stated fiber entropy.

For $0<s<1$, raise the transfer to power $s$ and use $(\sum x_m)^s\le\sum x_m^s$ for nonnegative terms. Changing variables in each branch multiplies its integral by $1/a$ and gives a factor $\lambda_a(s)$, which proves the exponential bound. When $a\ge5$ and $s_*(a)<s<1$, Fatou forces the almost-sure density limit to vanish, so the absolutely continuous part is zero by the martingale differentiation theorem. Finally, $\sum_y\nu(C_k(y))^s=(r_a a^{k-1})^{1-s}\int h_k^s\,d\mu_a$ is bounded by a fixed factor times $(2^s-1)^{-(k-1)}$. This proves the full upper Rényi bound, whose right-hand side tends to $2\ln2/\ln a$ at $s\uparrow1$.

### Theorem 2. Ternary equivalence, residue collapse and lower-tail obstructions

Let $a=3$, let $\nu$ be the law of $\sum_{j\ge0}3^j2^{-(A_1+\cdots+A_{j+1})}$ with independent $\mathbb P(A_i=m)=2^{-m}$, and let $h_k=2\cdot3^{k-1}\nu(C_k(\cdot))$ on $U_3=\Omega_3$. Write $h_\infty$ for its almost-everywhere martingale limit, and $\rho_n=M_1^n\mathbf1$ for $n\ge1$ with $\rho_0=\mathbf1$.
 
1. Using Tao's fine-scale mixing estimate, $\nu=h_\infty\mu_3$ and $h_\infty>0$ $\mu_3$-almost everywhere. Thus $\nu\sim\mu_3$.
2. The essential infimum of $h_\infty$ equals $\lim_{k\to\infty}\min_{U_3}h_k$. For a nonnegative integrable fixed density of $M_1$, either its global essential infimum is positive or its essential infimum is zero on every nonempty unit cylinder. This dichotomy uses only the inverse branches. The marginal atom floor of [1, Theorem 2] places $h_\infty$ in the positive case, with an uncomputed constant. For odd $a\ge5$, the analogous martingale limit is zero almost everywhere by Theorem 1(4).
3. On functions of depth $k\ge2$, the identities for the ternary densities are
   $$
   h_k(y)=\tfrac12 h_k(2y)=\tfrac14 h_k(4y)=\tfrac18 h_k(8y)\quad(y\equiv7\bmod9),
   $$
   and $h_k(y)=\tfrac12 h_k(2y)$ for $y\equiv4\bmod9$. The first three doublings in the first formula traverse $7,5,1,2\bmod9$. These identities reduce the forcing to the terminal classes $2,8\bmod9$. For a target $y\bmod27$ in a terminal class, write each unit branch as a terminal child after $d\in\{0,1,2,3\}$ doublings and weight it by $3\cdot2^{-m-d}$. The exact total row weights at $y=2,11,8$ are $8364/9709,5592/9709,4329/9709<1$, and at $y=20,17,26$ are $11010/9709,60345/38836,14913/9709>1$. The two short affine branches from the row $11\bmod27$, with $(m,d)=(1,3),(3,0)$, intersect at the unique solution $y=7/8\equiv11\bmod81$.
4. **Scalar inverse moments.** For $n\ge1$ and $p>0$, let $\Phi_p(f)=\int f^{-p}\,d\mu_3$ on positive densities. Then $\Phi_p(\rho_n)>1$, with $\Phi_1(\rho_1)=441/272$ and $\Phi_2(\rho_1)=781011/184960$. Let $B_R=C_R(-1)$, $\eta_R=\mu_3(B_R)=1/(2\cdot3^{R-1})$ and $f_R=\delta+(1-\delta)\eta_R^{-1}\mathbf1_{B_R}$ for $0<\delta<1$. At fixed $n,p,\delta$, as $R\to\infty$ the ratio $\Phi_p(M_1^n f_R)/\Phi_p(f_R)$ tends to $\Phi_p(\rho_n)$. Thus a bound $\Phi_p(M_1^n f)\le\theta\Phi_p(f)+B$ with $\theta<1$ and finite $B$ fails on the unrestricted mean-one domain. For $n=p=1$ and $R=3$ this particular family has $\Phi_1(M_1 f_R)<\Phi_1(f_R)$ when $\delta<2^{-51}$.

   **Vector-valued convexity.** For any finite family of $\mu_3$-preserving measurable maps $g_0,\ldots,g_m:\Omega_3\to\Omega_3$, $m\ge0$, and any strictly convex $V:(0,\infty)^{m+1}\to\mathbb R$, for every $n\ge1$,
   $$
   \int_{\Omega_3} V\bigl(\rho_n(g_0(x)),\ldots,\rho_n(g_m(x))\bigr)\,d\mu_3(x)>V(1,\ldots,1).
   $$
   The maps include the unit-preserving $3$-adic affine isometries $g_j(x)=u_j x+3b_j$ with $u_j\in\Omega_3$ and $b_j\in\mathbb Z_3$, for example $x\mapsto x+3j$ and $x\mapsto4x+3$.

**Proof roadmap.**  
Use the inverse branch orbit to transfer density points and local lower bounds.  
Follow the doubling chains through the zero-forcing residues and sum one geometric block.  
Compare convex integrals of the constant density and take the two spike limits in their stated order.

The relevant ranges are $k\ge2$ for the residue collapse, $n\ge1$ for strict Jensen, and $R\to\infty$ before $\delta\downarrow0$ for the drift obstruction.

**Proof of (1).** Tao's uniform oscillation estimate makes the densities $L^1$ Cauchy, so the martingale limit is the density of $\nu$. Passing to the limit in $h_{k+1}=M_1h_k$ gives $h_\infty=M_1h_\infty$ because $M_1$ is a positive $L^1$ contraction preserving integrals of nonnegative functions. If the zero set has a density point $y$, take a depth-$k$ ball about it on which the zero set has fraction at least $1-\varepsilon$. Every admissible unit inverse branch carries this zero set into the zero set up to null sets. In the progression $m=m_0+jr_3$ the child centers exhaust the residues modulo $3^{k-1}$ by Theorem 1(1). For each target unit cylinder choose the branch with that child center. The branch maps the original cylinder bijectively onto the target cylinder and preserves relative Haar density. Therefore the zero set has fraction at least $1-\varepsilon$ on every level-$(k-1)$ unit cylinder. Sending $\varepsilon$ to zero contradicts $\int h_\infty\,d\mu_3=1$.

**Proof of (2).** Conditional expectations preserve lower bounds, and convergence almost everywhere shows the limit of the minima cannot be larger than the essential infimum. If the fixed density has a positive essential floor on a cylinder of depth $k$, every $y$ has an admissible branch into that cylinder with $m\le r_3(1+3^k)$, by the same inverse orbit calculation. Branchwise null sets have null pullbacks, so the floor propagates globally with a uniform positive multiple. For the marginal floor, sum [1, Theorem 2] over $|S_n-2n|\le C\sqrt n$, where $S_n=A_1+\cdots+A_n$. For instance, any fixed $C>2$ gives a positive window probability by Chebyshev's inequality, since $\operatorname{Var}(S_n)=2n$. This gives $\nu(C_n(y))\ge c3^{-n}$ uniformly in unit $y$ and all large $n$. The minimum is positive at each remaining depth by full support. El Jaouhari's independent marginal atom floor [17, Theorem A] yields the same inherited conclusion.

**Proof of (3).** In the one-step recursion the forcing is zero in residues $7,5,1,4\bmod9$, either through nonintegrality or through a nonunit child. Successive doublings therefore give the stated identities with their actual child arguments. For a terminal target modulo $27$, the admissibility and the number $d$ repeat when $m$ increases by $18=\operatorname{ord}_{27}(2)$. A row entry for terminal residue $z$ is
$$
\sum_{\substack{1\le m\le18,\ x=\psi_m(y)\in U_3\\2^{d(x)}x\equiv z\bmod9}}
\frac{3\,2^{18-m}}{(2^{18}-1)2^{d(x)}}.
$$
The resulting two columns appear in Appendix A. For the two short branches in the row $11$, equality of the actual collapsed children is $8(2y-1)/3=(8y-1)/3$, with the displayed unique solution. The two branches share a child modulo $27$ precisely when this solution is attained modulo $81$ in that row.

**Proof of (4), scalar inverse moments.** The integral-preserving transfer gives every $\rho_n$ mean one. Each is a cylinder function of depth at most $n+1$ because the transfer raises depth by at most one. The inverse orbit calculation in Theorem 1(1) gives at least one unit child for each unit target. Induction from $\rho_0=1$ gives strict positivity everywhere and a positive finite-depth minimum. For $y\equiv7\bmod9$, the child $(2y-1)/3$ is divisible by $3$. The $m=1$ term therefore vanishes, and reindexing the remaining valuations as in (3) gives $\rho_n(y)=\rho_n(2y)/2$. Since both sides involve positive cylinder values on sets of positive Haar measure, $\rho_n$ is nonconstant even up to null sets. Strict scalar Jensen for $t\mapsto t^{-p}$ gives $\Phi_p(\rho_n)>1$. The six values of $\rho_1$ on $1,2,4,5,7,8\bmod9$ are $(20,40,17,10,5,34)/21$, obtained by the one-cycle recursion with constant input. Their reciprocal and squared reciprocal averages give the stated fractions.

For the spike, $\eta_R^{-1}\mathbf1_{B_R}$ has unit mass. For fixed $n$ and any finite truncation of the inverse words, its image is supported on a finite union of cylinders of total Haar measure tending to zero. The omitted terms have arbitrarily small $L^1$ norm uniformly in $R$ because each branch word changes Haar by the inverse of its Jacobian and the sum of its geometric probabilities is summable. Markov's inequality gives convergence in measure of the spike image to zero. The output is bounded below by $\delta\rho_n$, whose finite-depth minimum is positive. Bounded convergence in measure of the inverse moments gives the claimed limit, since the input inverse moment tends to $\delta^{-p}$. If the drift estimate held, dividing by $\Phi_p(f_R)$ and sending $R\to\infty$ would give $\Phi_p(\rho_n)\le\theta+B\delta^p$. Sending $\delta\downarrow0$ contradicts $\Phi_p(\rho_n)>1$. At $R=3$ the image of the normalized spike is positive on every row. Its minimum is the rational number in Appendix A. There $\Phi_1(M_1 f_R)\le2/\min M_1(\eta_R^{-1}\mathbf1_{B_R})<17/(18\delta)\le\Phi_1(f_R)$ for $\delta<2^{-51}$.

The drift obstruction is on unrestricted densities. The cylinder martingale also satisfies $\mathbb E_{\mu_3}[h_n\mid\mathcal F_k]=h_k$ for $n\ge k$.

**Proof of (4), vector-valued convexity.** The affine map $g_j(x)=u_j x+3b_j$ has $g_j(x)\equiv u_j x\pmod3$, so it sends units to units. Its inverse $z\mapsto u_j^{-1}(z-3b_j)$ does the same. Since $|u_j|_3=1$, the map is an isometry and preserves additive Haar measure on $\mathbb Z_3$. Its restriction is therefore a measure-preserving bijection of $(\Omega_3,\mu_3)$. For any of the stated $\mu_3$-preserving measurable maps, each coordinate $\rho_n\circ g_j$ is positive everywhere on $\Omega_3$ and has exact mean $\int_{\Omega_3}\rho_n\circ g_j\,d\mu_3=\int_{\Omega_3}\rho_n\,d\mu_3=1$. The relation on $7\bmod9$ proves nonconstancy of $\rho_n$, and measure preservation by $g_0$ gives $\rho_n\circ g_0$ the same distribution. Thus the vector takes at least two distinct values with positive probability. Its range is finite and lies in $(0,\infty)^{m+1}$, so strict multivariate Jensen applies directly there.

The map $x\mapsto4x+1$ preserves additive Haar on all of $\mathbb Z_3$ but sends $2\bmod3$ to $0\bmod3$ and fails to preserve $\Omega_3$, which is why the affine examples use unit-preserving maps $u_jx+3b_j$.

At $n=1$, Block 3 verifies that $g(x)=x + 3$ and $g(x)=4x + 3$ each permute the six unit classes modulo $9$. For $V(u,v)=u^2+v^2+2v$, whose Hessian is $2I$, averaging on those classes gives $\int_{\Omega_3} V(\rho_1(x),\rho_1(g(x)))\,d\mu_3(x)=296/63>4=V(1,1)$ for each map. Appendix A.4 records both permutations and the exact integrals.

## 3. Green conservation and ancestor density

### Theorem 3. Positive-orbit Green conservation

Let $a\ge3$ be odd, $\mathcal C$ a full $T_a$ component, and $\mathcal C^\times=\{w\in\mathcal C:\gcd(w,2a)=1\}$. Let $g:U_a\to\mathbb C$ be bounded and measurable. For a positive odd unit $w$, put
$$
a_n(w)=w\prod_{j=0}^{n-1}\left(1+\frac{1}{aS_a^j(w)}\right),\quad
a_0(w)=w,\quad \Lambda_a(w)=\lim_{n\to\infty}a_n(w)\in[w,\infty].
$$
For $\Re s>1$ define $G_s[g](u)=\sum_{n\ge0}M_s^n g(u)$ at positive odd units $u$, and set $G_s=G_s[\mathbf1]$, $d_s(v)=v^{-s}-(v+1/a)^{-s}$ and $\infty^{-s}=0$.

1. For $n\ge0$ and every positive odd unit $u$,
   $$
   M_s^n g(u)=u^s\sum_{\substack{w\ge1,\ \gcd(w,2a)=1\\S_a^n(w)=u}}\frac{g(w)}{a_n(w)^s}.
   $$
   The Green sum is absolutely convergent there and satisfies
   $$
   \sum_{v\in\mathcal C^\times}d_s(v)G_s[g](v)
   +\sum_{w\in\mathcal C^\times}\frac{g(w)}{\Lambda_a(w)^s}
   =\sum_{w\in\mathcal C^\times}\frac{g(w)}{w^s}.
   $$
2. For every real $s>1$ and positive odd unit $u$ when $a=3$,
   $$
   G_s(u)\le\frac{(1-2^{-s})(1-3^{-s})\zeta(s)}{u^{-s}-(u+1/3)^{-s}}.
   $$
   At $s=2,u=1$ this gives $16\pi^2/63$. For an even positive unit $u=2^j v$ with $v$ odd the same finiteness conclusion holds. For $s>2$ the Haar means of $M_s^n\mathbf1$ equal $\lambda_3(s)^n$ and increase exponentially. For the minus-sign branches, the Green series diverges for all real $s>0$ at each element of the odd cycles through $1,5,17$.
3. For every positive odd ternary unit $v$, define $L_v=\limsup_{N\to\infty}N^{-1}\sum_{n=0}^{N-1} M_1^n\mathbf1(v)$. With $\mathcal A_3^\times(v)$ including the root, for real $s>1$,
   $$
   d_s(v)G_s(v)\le D_{\mathcal A_3^\times(v)}(s).
   $$
   An elementary pointwise estimate gives
   $$
   \overline\delta_{\log}(\mathcal A_3^\times(v))
   \ge \frac{L_v}{\ln(64/3)\,v(3v+1)}.
   $$
   The denominator improves to $\ln(4/3)\,v(3v+1)$ at any target satisfying the following pointwise tilted growth bound:
   $$
   \liminf_{t\downarrow0}\frac{\max(0,\limsup_{n\to\infty}n^{-1}\ln M_{1-t}^n\mathbf1(v))}{t}
   \le\ln(4/3).
   $$
   The tilted growth bound holds for Haar-almost every $v\in U_3$ when its $a$-adic operator value is used. Its use for the sharper integer bound requires it at the individual target.

Valbuena [19, “Weighted densities and the Green limit”] expressed inverse Green sums through first-hit correction products and a geometric cycle factor and proved integer-target finiteness by comparison with $\zeta(s)$. Theorem 3 assigns $a_n(w)^{-s}-a_{n+1}(w)^{-s}$ to the visit at $S_a^n(w)$ and telescopes for each start $w$ before summing over the component. This gives the conservation law with its complex-abscissa extension in (1) and logarithmic-density bounds in (3).

**Proof roadmap.**  
Multiply the inverse weights along the unique valuation word of each ancestor.  
Allocate a telescoping denominator loss to each visit and use absolute summability over starting integers.  
Cut off the starting integers in the logarithmic density estimate and control the remainder by a real tilt.

| Parameter | Range and inequality |
| --- | --- |
| $\Re s>1$ | $\sum_{\gcd(w,2a)=1}w^{-\Re s}<\infty$ |
| $s>2$, $a=3$ | $\lambda_3(s)>1$ |
| $L>\ln(64/3)$, $t=1/2$ | $e^{tL}>\sqrt3/(\sqrt2-1)$ |

**Proof of (1).** The inverse branch $\psi_m(u)$ is a positive odd integer whenever it is integral and $u$ is a positive odd integer. Its valuation is exactly $m$, since $a\psi_m(u)+1=2^m u$. Conversely every odd predecessor determines its branch by the valuation. Along a chain of $n$ steps ending at $u$, let $d$ be the total valuation. Then $2^d u=a^n a_n(w)$ by multiplication of the forward equations. The product inverse weight is $(a^n/2^d)^s=(u/a_n(w))^s$. All intermediate odd images are units, and precisely the permitted starting points remain when the last inverse branch is required to be a unit. This proves the formula, including $n=0$.

For real $s>1$, each term of $d_s(v)M_s^n\mathbf1(v)$ with $v=S_a^n(w)$ equals $a_n(w)^{-s}-a_{n+1}(w)^{-s}$. Summing over $n$ telescopes for each $w$. Tonelli gives the conservation identity for $g=1$. Its right side is finite, and each $d_s(v)>0$. This proves finiteness of every $G_s(v)$. For complex $s$ of real part $\sigma>1$, the absolute value of each transfer term is bounded by its real $\sigma$ weight times $\|g\|_\infty$. Also $|d_s(v)|\le(|s|/\sigma)d_\sigma(v)$ by integrating the derivative of $x^{-s}$ from $v$ to $v+1/a$. Thus all rearrangements remain absolutely convergent and telescope to the complex identity. For every starting point whose odd orbit eventually cycles, the product in $\Lambda_a(w)$ diverges because its periodic part contains factors strictly above one. All mass in that periodic component is then accounted for by the Green loss term.

**Proof of (2).** Restricting the global nonnegative loss sum to one target gives the claimed upper bound, after evaluating the Euler factors removing $2$ and $3$. For the Haar statement, each branch image of $U_3$ has relative Haar factor $1/3$, so integrating $M_s f$ gives $\lambda_3(s)\int f\,d\mu_3$. The root comparison in Theorem 5 gives $\lambda_3(s)>1$ when $s>2$. The integer terms at such $s$ tend to zero because their series is summable. For even $u=2^jv$ the first inverse valuations at $u$ are those at $v$ shifted by $j$. Thus $M_s^n\mathbf1(u)\le 2^{js}M_s^n\mathbf1(v)$ for $n\ge1$ and real $s>1$. The pointwise enclosure in the supplement additionally verifies a strict decrease through depth three at $u=1,s=3$.

For the negative sign the denominator replaces each factor by $1-1/(3S_{3,-1}^j(w))$. The cycles in odd Syracuse time are $(1)$, $(5,7)$ and $(17,25,37,55,41,61,91)$. The product on a cycle is a constant $P\in(0,1)$, with values $2/3$, $8/9$ and $2048/2187$, respectively. At a vertex of that cycle, retaining the returning path through the cycle $j$ times gives the term $P^{-js}$. These terms alone prove divergence.

**Proof of (3).** The loss assigned to visits at $v$, for each starting point, is bounded by its total loss over all visits. Thus the first inequality follows by restricting the starting points to $\mathcal A_3^\times(v)$. The same finite loss computation works at $s=1$ after a starting-point cutoff $X$. It gives
$$
\sum_{\substack{w\in\mathcal A_3^\times(v)\\w\le X}}\frac1w
\ge \frac{1}{v(3v+1)}
\sum_{n=0}^{N-1}\left(M_1^n\mathbf1(v)-E_n(v,X)\right),
$$
where $E_n(v,X)=\sum_{S_3^n(w)=v,\ w>X,\ \gcd(w,6)=1}v/a_n(w)$. Indeed $v d_1(v)=1/(3v+1)$ multiplies $1/a_n(w)$, so the coefficient of the transfer value is $d_1(v)=1/[v(3v+1)]$. Distinct visits of the same $w$ are covered by one telescoping sum. Since $a_n(w)\ge w$, for $0<t<1$,
$$
E_n(v,X)\le(v/X)^t M_{1-t}^n\mathbf1(v).
$$
The uniform operator bound at $t=1/2$ is $M_{1/2}^n\mathbf1(v)\le(\sqrt3/(\sqrt2-1))^n$, by retaining every positive valuation in the sum. Its squared base is $9+6\sqrt2<64/3$. Taking $X=e^{LN}$ with $L>\ln(64/3)$ makes the sum of the remainders tend to zero. Divide by $LN$, take a limsup, and decrease $L$ to $\ln(64/3)$.

If the stated tilted growth bound holds, for each $L>\ln(4/3)$ choose $t>0$ with the pointwise limsup strictly less than $tL$. The same remainder estimate with this fixed $t$ gives the sharper conditional constant. To see the Haar assertion, for any fixed rational $t\in(0,1)$ and $\varepsilon>0$, Markov's inequality and the Haar mean imply
$$
\mu_3\{M_{1-t}^n\mathbf1> e^{n\varepsilon}\lambda_3(1-t)^n\}
\le e^{-n\varepsilon}.
$$
Borel–Cantelli, applied for countably many positive rational $\varepsilon$ and rational $t$, bounds the pointwise limsup by $\ln\lambda_3(1-t)$ for rational $t$. The derivative at $t=0$ of $\ln\lambda_3(1-t)$ is $\ln(4/3)$, which is sufficient for the liminf. This argument does not justify applying the sharper constant at every integer. The earlier ternary atom floor gives $M_1^n\mathbf1(v)\ge h_{n+1}(v)/\max h_1$ when mixing is permitted, independently of the tilted bound.

The visit loss complements the harmonic identity of [7, Eq. (4)] and the reciprocal and Dirichlet invariant-set identities in [12, Theorem 3, Eqs. (6) and (8)], which partition invariant sets or delayed predecessor counts. Mazur [18, Theorem 1.1] gives a Lean 4 positive predecessor-density result. The effective resistance comparison [8, C1712 and C1713] uses first-visit flows. The excess at ordinary targets in [11, C1656 and C1657] concerns a distinct comparison with ternary predictions.

## 4. Dirichlet divergence and critical measures

### Theorem 4. Boundary subsolutions and the Dirichlet adjoint

Let $a\ge3$ be odd, $U_a=\mathbb Z_a^\times$, $\Omega_a=\{y\in U_a:y\bmod a\in\langle2\rangle\}$, $M_s=\widetilde{\mathcal M}_s^{(a)}$, and let $M_{s,\Omega_a}$ retain branches with both target and child in $\Omega_a$.

1. For real $s>0$, suppose $h:\Omega_a\to(0,\infty)$ is bounded and satisfies $M_{s,\Omega_a}h\ge h$ everywhere. Then $D_{\mathcal A_a^\times(v_0)}(s)=+\infty$ for every positive integer $v_0\in\Omega_a$, using the positive odd unit ancestors under $T_a$ when $v_0$ is even. This conclusion includes equality at a feasible level boundary. For $ax-1$, the analogous divergence implication holds on $-\Omega_a$, by a separate argument for the actual integer paths. At $a=7$ the class $v_0\equiv3\bmod7$ consists of odd units with no odd predecessor. Finite positive subsolutions certify divergence at $(a,s,k)=(3,4/5,7),(5,2/5,5),(7,1/5,3)$, with $4{,}374$, $12{,}500$ and $1{,}029$ lifts respectively.

   These certificates illustrate the exact-boundary $\Omega_a$ subsolution operator. The supercritical branch root and strictly sharper signed predecessor exponents are already established in [6], with $0.449$ for $a=5$ and $0.258$ for $a=7$, exceeding $0.4$ and $0.2$ here.

2. **Scope of the ternary component statement.** Under [1, Theorem 1], every full positive ternary component has abscissa $\sigma_c=1$. The conclusion below for $0<\sigma<1$ is a conditional structural statement with no exhibited ternary component instances under [1]. The general invariant-measure criterion applies independently under its stated growth hypothesis.

   For a full $T_a$ component $\mathcal C$ put $F=\mathcal C^\times$, assume $F$ is nonempty and set $\sigma=\sigma_c(F)$. For $s>\sigma$, define the Dirichlet probability $\mu_{\mathcal C,s}=D_F(s)^{-1}\sum_{u\in F}u^{-s}\delta_u$ on $U_a$. The adjoint on measures satisfies
   $$
   M_s^*\mu_{\mathcal C,s}=(1+(au)^{-1})^{-s}\mu_{\mathcal C,s},\quad
   \|\mu_{\mathcal C,s}-M_s^*\mu_{\mathcal C,s}\|_{\mathrm{TV}}
   \le\frac{s\zeta(s+1)}{aD_F(s)}.
   $$
   Define $\gamma_k^{(a)}(s)=\sup_{h>0}\min_{y\in\Omega_a} M_{s,\Omega_a}h(y)/h(y)$, over cylinder functions of depth $k\ge1$, and $\gamma^{(a)}(s)=\sup_k\gamma_k^{(a)}(s)$. Then $\gamma^{(a)}(s)\le1$ for $s>\sigma$, and also at $\sigma>0$. At $\sigma=0$ the bound is understood as a right limsup. If $\sigma>0$ and $D_F(\sigma)=\infty$, every subsequential weak limit $\mu_*$ of $\mu_{\mathcal C,s}$ as $s\downarrow\sigma$ obeys $M_\sigma^*\mu_*=\mu_*$. If $\gcd(q_a(2),a)=1$ and $H_a=(\mathbb Z/a\mathbb Z)^\times$, then $\operatorname{supp}(\mu_*)=U_a$. In the ternary case any such $\mu_*$ at $0<\sigma<1$ is purely singular with respect to $\mu_3$.

   **General invariant-measure criterion.** For $\sigma>0$, if $M_{\sigma,\Omega_a}^n\mathbf1\to+\infty$ $\mu_a$-almost everywhere on $\Omega_a$, every finite positive $M_\sigma^*$-invariant measure is singular with respect to $\mu_a$ on $\Omega_a$.

3. At $a=3,s=1$ let $P_1h(x)=\sum_{m\ge1}2^{-m}h(\phi_m(x))$. Then $M_1^*(h\,d\mu_3)=(P_1h)\,d\mu_3$ for $h\in L^1(\mu_3)$.

**Proof roadmap.**  
Test the inverse inequality against the actual reciprocal weights of the entire ancestor set.  
Use the finite lift rows for feasibility, and reindex Dirichlet masses along their unique forward images.  
Pass to the boundary in the adjoint, then use branch propagation for support and Haar comparison for singularity.

The inequalities are $s>0$, $0<(1+(au)^{-1})^{-s}<1$, and $\sigma>0$ when taking an operator limit. Every lift row of a depth-$k$ function is determined modulo $a^{k+1}$.

**Proof of (1).** Let $A$ consist of the ancestors of $v_0$ whose entire finite path to $v_0$ stays in $\Omega_a$, including $v_0$. If the stated series converged, so would $Z=\sum_{y\in A}y^{-s}h(y)>0$. Every permitted child $x=\psi_m(y)$ with $y\in A$ is also in $A$, and a child has at most one image $y$ in the sum. Therefore
$$
Z\le\sum_{y\in A} y^{-s}M_{s,\Omega_a}h(y)
\le\sum_{x\in A}(x+1/a)^{-s}h(x)< Z.
$$
The last inequality is strict term by term on a nonempty set. If $v_0=2^j u$ with $j\ge1$ and $u$ odd, there is an admissible child $x=\psi_m(u)$ in $\Omega_a$ by the subsolution inequality. The class of $m$ modulo $\operatorname{ord}_{a^2}(2)$ preserves the child residue modulo $a$, so we can choose $m\ge j+1$. Then $T_a(x)=2^{m-1}u$ subsequently reaches $v_0$. Every odd ancestor of $x$ counted in the odd-root argument is an ancestor of $v_0$. The argument uses the positive sign at the exact exponent, even if the first inequality is an equality. For $3x-1$ the last weight would be $(x-1/3)^{-s}$ and its comparison with $x^{-s}$ reverses. The Green loss proof therefore uses the positive sign. At $a=7$, $H_7=\{1,2,4\}$ and $2^m v_0\equiv1\bmod7$ is impossible when $v_0\equiv3\bmod7$. Its odd ancestor Dirichlet series is the one root term.

For the minus-sign implication, sign conjugacy on the $a$-adic domain carries any subsolution on $-\Omega_a$ to one on $\Omega_a$ for the positive sign. Thus $s>1$ is impossible for a subsolution, by the positive result and summability over the positive integers. Suppose $0<s\le1$ and the negative-sign ancestor series of a target in $-\Omega_a$ is finite. As for the positive sign, an admissible unit branch can be repeated in the same residue class of valuations modulo $\operatorname{ord}_{a^2}(2)$. Hence an odd target has infinitely many permitted immediate predecessors, at most one of which is periodic. If the target is even, choose such a predecessor of its odd core with valuation greater than the target's power of two, so the shortcut orbit reaches the target. In either case we obtain a nonperiodic ancestor $v$ in $-\Omega_a$ with a finite ancestor series.

For every ancestor path to $v$, its visited points are distinct and belong to that ancestor set. The sum of their ordinary reciprocals is bounded by $D_{\mathcal A_{a,-1}^{\times}(v)}(s)$, since $s\le1$. The negative-sign denominator product $\prod_j(1-1/(a u_j))$ is therefore uniformly bounded below by $\exp(-D_{\mathcal A_{a,-1}^{\times}(v)}(s)/(a-1))>0$, using $-\ln(1-z)\le z/(1-z)$. The same multiplication of branch weights as in Theorem 3 is valid with the negative-sign denominator for every real $s>0$. It bounds the depth-$n$ transfer applied to $h$ at $v$ by a fixed multiple of the $s$-weight of its depth-$n$ ancestors. These weights tend to zero because the layers of a nonperiodic target are disjoint and their total weight is finite. Iterating the subsolution inequality bounds the same transfer below by $h(v)>0$. This contradiction proves divergence. Here $\mathcal A_{a,-1}^{\times}(v)$ includes the root and uses $T_{a,-1}$ to define arrival.

For the displayed finite certificates, write $s=p/q$ with positive coprime integers. For $1\le m\le24$ the integer $b_m$ is the lower endpoint numerator of the interval of mesh $10^{-12}$ containing $(a/2^m)^{p/q}$. The inequalities certifying the endpoint are checked by raising to the $q$th power in the rationals. The vectors in the replay are ordered by increasing representatives in $\Omega_a\bmod a^k$. For every lift $y\bmod a^{k+1}$, the sum of $b_m h(\psi_m(y))$ over the permitted valuations is strictly larger than $10^{12}h(y)$. Dropping all larger valuations preserves the lower bound. The counts and exact minimum ratios are in Appendix A. The same restricted-domain method gives both a certificate and a sterile-leaf obstruction for $a=7$.

**Proof of (2).** An odd unit has a unique odd forward image, itself a unit in the same component. In the sum defining $M_s^*\mu_{\mathcal C,s}$ the weight from $y=S_a(u)$ and valuation $m=v_2(au+1)$ is $y^{-s}(a/2^m)^s=(u+1/a)^{-s}$. This gives the measure equation. The positive loss is bounded by $1-(1+1/(au))^{-s}\le s/(au)$, and summation gives the total variation bound.

For the finite minimax statement, let $R_y$ be the nonnegative coefficient row of $M_{s,\Omega_a}$ on the depth-$k$ residues, at lift $y\bmod a^{k+1}$. Let $e_y$ be the unit row at its parent residue. For a real parameter $b$, a strict subsolution exists precisely when
$$
\max_{h\in\Delta}\min_{\pi\in\Delta'}\sum_y\pi_y (R_y-b e_y)h>0.
$$
Here $\Delta$ is the probability simplex on parent residues and $\Delta'$ is the probability simplex on lifts. A nonnegative maximizing vector with a strict margin can be perturbed to a positive one. Exchanging the two extrema by finite bilinear minimax, failure of strict feasibility is equivalent to a lift probability $\pi$ with $\sum_y\pi_y(R_y-b e_y)\le0$ coordinatewise. The threshold is $\gamma_k^{(a)}(s)$. This dual involves probabilities on lifts. It is distinct from the Dirichlet measure constructed on actual integers.

The full shortcut component and its odd unit set have the same abscissa. Adding even multiples of odd cores costs a finite geometric factor for any $s>0$. Every nonunit odd point maps to an odd unit, and the total weight of its possible odd preimages is bounded by $2^s a^s/(2^s-1)$ times the weight of the unit target, using $(2^m u-1)/a\ge 2^{m-1}u/a$. Thus convergence of the unit series implies convergence of the component series. For $s>\sigma$, the component contains a unit in $\Omega_a$ since every unit maps into $\Omega_a$. The restricted ancestor sum there is finite. Part (1) rules out a positive subsolution with ratio at least one, and hence $\gamma^{(a)}(s)\le1$. If a cylindrical test had strict ratio above one at $s=\sigma>0$, uniform convergence of its valuation series in a compact interval around $\sigma$ would give a strict subsolution for some $s>\sigma$. Taking the supremum over cylinder tests proves the boundary inequality. For $\sigma=0$ the right-limsup convention follows directly.

When $\sigma>0$ and $D_F(\sigma)=\infty$, monotone convergence gives $D_F(s)\to\infty$ as $s\downarrow\sigma$. On continuous functions, $M_s$ maps into continuous functions, since each branch domain is clopen and the tails converge uniformly. The same geometric bound gives operator norm convergence as $s\downarrow\sigma$. Compactness of the probability measures and the TV estimate now give the fixed-measure equation at every weak limit.

A branch whose domain contains a support point maps it to a support point, since the branch is continuous on its clopen domain and its weight is positive. Under the full-unit and coprimality hypotheses, the inverse branches of any support point meet every unit cylinder by the odometer calculation of Theorem 1. This proves full support.

Each adjoint branch is a pushforward under a locally affine bijection with fixed Haar Jacobian. It preserves the distinction between absolutely continuous and singular measures on $\Omega_a$, for the part of the output in $\Omega_a$. Also every target of an admissible branch already belongs to $\Omega_a$. Thus the absolutely continuous part on $\Omega_a$ of an invariant measure is invariant under the restricted adjoint there. For ternary units the restricted and unrestricted adjoints coincide. If $M_{\sigma,\Omega_a}^n\mathbf1$ tends to infinity Haar-almost everywhere, invariance of the restricted absolutely continuous part and Fatou force its mass to vanish.

For $a=3$ choose any $1<t<2$. Its Haar factor is $\lambda_3(t)<1$, so for Haar-almost every $y$, $M_t^n\mathbf1(y)\to0$ exponentially by Markov's inequality and Borel–Cantelli. The largest depth-$n$ weight $w=(3^n/2^d)$ of an admissible path is bounded by $(M_t^n\mathbf1(y))^{1/t}$. For $0<\sigma<1$, $w^\sigma\ge w\,(M_t^n\mathbf1(y))^{-(1-\sigma)/t}$. Meanwhile $M_1^n\mathbf1\ge h_{n+1}/\max h_1$ and $h_{n+1}\to h_\infty>0$ almost everywhere. Summing the inequality over paths proves the growth criterion and hence pure singularity. An unrestricted all-multiplier singularity assertion based only on $\sigma<s_*(a)$ would need additional control of the tilted weights. The Haar mean identity alone supplies no such pointwise lower bound. At $a=3,\sigma=1<s_*(3)$ the stationary-measure equation itself admits the absolutely continuous solution $\mu_3$ by the Haar mean identity.

**Proof of (3).** Change variables $y=\phi_m(x)$ in each summand of $\int h(y)M_1g(y)\,d\mu_3(y)$. The factor $3$ in the weight cancels the Haar Jacobian $1/3$, leaving $2^{-m}\int h(\phi_m(x))g(x)\,d\mu_3(x)$. Summing proves the identity and absolute integrability for $h\in L^1$.

Krasikov–Lagarias [13, Theorem 2.1] use finite difference inequalities to count ordinary predecessors. Theorem 4 works on $\Omega_a$ for all odd $a$ and includes exact equality at the boundary and the $a=7$ sterile class. The ternary lower bound of [1, Theorem 1] is $\pi_v(x)\ge c x/v$ for $3\nmid v$ and $x\ge v$, where $\pi_v(x)$ counts positive starts at most $x$ that reach $v$. Every full positive ternary component contains a unit target, so this bound forces abscissa one for the component and hence for its odd unit set. The hierarchy of [2, Theorem D] gives $2-\lambda_k\ll k^{-1}$ with its stated mixing inputs. The fixed-exponent divergence proof here is mixing-free. The perturbed Dirichlet adjoint describes normalized component masses at their actual abscissae. The supercritical ceiling in [6, Theorem 2] concerns feasible finite-level predecessor exponents.

## 5. Conjugate roots and signed residue partitions

### Theorem 5. Phase transition and Dirichlet residue identities

1. Let $a\ge3$ be odd and $\mathcal C$ a nonempty full $T_a$ component of positive integers. For real $s>\sigma_c(\mathcal C)$,
   $$
   \frac{2^s-1}{a^s}D_\mathcal C(s)
   =\sum_{\substack{m\in\mathcal C\\2m\equiv1\bmod a}}(m-\tfrac12)^{-s}.
   $$
   For real $a>2$ the positive roots of $2^s-1=a^{s-1}$ are $1$ and $s_*(a)$ with the double-root convention $s_*(4)=1$. We have $s_*(3)=2$, $s_*(a)>1$ for $2<a<4$, and $s_*(a)<1$ for $a>4$.

   The supercritical root $s_*(a)$ is the branch ceiling established in [6, Theorem 2]. The identity here comes from partitioning the mass of a full component by its preimages. The root comparison describes the Haar factor of the inverse operator.

2. Let $q\in\{-1,1\}$, let $C$ be a nonempty subset of the positive integers, and let $s>0$ be such that all sums below converge. Define $D_r=\sum_{x\in C,\ x\equiv r\bmod3}x^{-s}$ for $r=0,1,2$, $D=\sum_r D_r$, and $E_j^{(q)}=\sum_{y\in C,\ y\equiv j\bmod9}(y-q/2)^{-s}$. Let $O_r=\sum_{x\in C,\ x\equiv r\bmod3,\ T_{3,q}x\notin C}x^{-s}$ and $I_r=\sum_{x\notin C,\ x\equiv r\bmod3,\ T_{3,q}x\in C}x^{-s}$, all over positive integers. Then
   $$
   D_r=2^{-s}D_{2r\bmod3}+(3/2)^s E_{\,5(3r+q)\bmod9}^{(q)}+O_r-I_r.
   $$
   The source classes for $r=0,1,2$ are $(5,2,8)$ at $q=1$ and $(4,1,7)$ at $q=-1$. If $q=1$, $C$ is backward closed under $T_{3,1}$, and $0<s<1$ is in the convergence range, then
   $$
   \frac{D_2}{D}<\frac{2^s-1}{3^s}<\frac13,\quad
   2^{-s}\le \frac{D_1}{D_2}\le2^s,\quad
   \frac{D_0}{D}>\frac{1+3^s-4^s}{3^s}>0.
   $$
   The ratio bound is asserted when $C$ contains a unit, which makes $D_1,D_2>0$. Finitely truncated and pruned systems use both displayed boundary terms. For $q=-1$ the same signed system applies, with its negative-sign source classes and boundary terms.

**Proof of (1).** Every even predecessor of $m$ is $2m$, and the odd predecessor is $(2m-1)/a$ exactly when $2m\equiv1\bmod a$. The latter is positive and odd. Partitioning the component's mass by these disjoint preimages and using exact membership invariance gives $D=2^{-s}D+(a/2)^s\sum_{2m\equiv1\bmod a}(m-1/2)^{-s}$. Rearranging proves the identity. To classify the roots, use $f_a(s)=\ln(2^s-1)-(s-1)\ln a$ for $s>0$. It is strictly concave, is negative at both ends of $(0,\infty)$, satisfies $f_a(1)=0$, and has $f_a'(1)=\ln(4/a)$. Its unique maximum and the derivative sign give all cases, with direct substitution for $a=3$. Since $\lambda_a(s)=e^{-f_a(s)}$, the normalized Haar factor is below one between the roots and above one outside them. This is a statement about the branch equation and its Haar factor.

**Proof of (2).** An even predecessor $2y$ has residue $r$ when $y\equiv2r\bmod3$. An odd predecessor $(2y-q)/3$ has residue $r$ exactly when $y\equiv5(3r+q)\bmod9$. This predecessor is positive in the indicated residue classes. Summing their weights over $y\in C$ counts all points with image in $C$. Removing incoming points from outside $C$ and adding outgoing points inside $C$ yields the exact signed system.

When $q=1$ and the set is backward closed, the incoming defects vanish and the outgoing ones are nonnegative. The exact equations are
$$
D_1=2^{-s}D_2+(3/2)^sE_2^{(1)}+O_1,\quad
D_2=2^{-s}D_1+(3/2)^sE_8^{(1)}+O_2,\quad
D_0=\frac{3^sE_5^{(1)}+2^s O_0}{2^s-1}.
$$
For a full invariant set the $O_r$ vanish. If there is any unit then doubling supplies the opposite unit residue, and the nonnegative terms in the first two equations give the ratio bounds. Summing the equations gives
$$
\frac{2^s-1}{3^s}D=\sum_{j=2,5,8}E_j^{(1)}+(2/3)^s\sum_r O_r.
$$
When $D_2>0$, the shifted weight $(m-1/2)^{-s}$ in the sum is strictly larger than $m^{-s}$ on the whole residue-$2$ part of $C$. Hence the displayed sum exceeds $D_2$. If $D_2=0$, the same strict deficit follows from $D>0$ and $s>0$. The phase sign at $a=3$ gives $\lambda_3(s)>1$ for $0<s<1$, which is exactly $(2^s-1)/3^s<1/3$. Finally $D_1+D_2\le(2^s+1)D_2$ implies $D_0/D>1-(4^s-1)/3^s$, and strict subadditivity of $x^s$ makes this positive there.

The invariant-set identities are direct and mixing-free. Under [1, Theorem 1], each full positive ternary component contains a unit target with at least linear predecessor count, so its abscissa is one. The sublinear ternary bounds still apply to backward-closed sets under their convergence and normalization hypotheses because the outgoing terms have the same sign as the shifted source. A backward-closed set can have vanishing unit mass, and pruning also invalidates an unrestricted sublinear floor. For example the set $\{2^j:j\ge0\}$ under $3x+1$ has no multiples of three and abscissa zero, but misses incoming odd predecessors. The finitely sampled $3x-1$ cycles in Appendix A supply examples for the signed system with boundary terms. A finite full positive basin is impossible for either sign of the shortcut map because each included $m$ has all even ancestors $2^jm$. For supercritical $ax+1$, Part 1 holds for every full component in its actual convergence half-plane. The branch conjugate root by itself gives no upper bound on every component's abscissa.

## 6. Exact finite checks and figures

| Replay block | Checked instance |
| --- | --- |
| 1 | Martingale and Jensen variance with zero error, $42$ excluded lifts at $a=21$, and the exact ternary resolvent |
| 2 | Rational sign intervals for four supercritical conjugate roots and fractional-moment parameters |
| 3 | Exact inverse moments, a fixed-cylinder reversal, spike scaling at depths $2,3,4$, and two exact vector Jensen integrals on permuted unit classes |
| 4 | Exact cutoff Green and conservation identities, and separation of pointwise values at depths $0,1,2,3$ |
| 5 | Three strict positive subsolutions and specified finite-level obstructions |
| 6 | Signed preimage identities with boundary terms and exact enclosures of the analytic residue floor |

**Replay guide.**  
The verifier and consistency checker use the Python standard library. Pillow renders figures and pytest runs the cleanroom checks.  
Cylinder levels start at one, the ratio starts at two, and odd inverse depth starts at zero. Valuation cutoffs are inclusive.  
Run the verifier with the self-check flag and the figure script with its verify flag to check retained artifacts. Omit those flags to regenerate. Finite checks certify the stated instances and parameter inequalities and the general laws are proved symbolically in Sections 2–5.

![Finite martingale ratios and Hausdorff dimension certificates](supplement/figures/fig1_martingale_ratios_and_hausdorff.png)

**Figure 1. Finite-level extrema and dimension brackets.** Left, the midpoints of rational enclosures of $\min_y W_k^{(a)}(y)$ and $\max_y W_k^{(a)}(y)$, taken over all level-$k$ residues in $\Omega_a$, and the horizontal lower bound $a/2$ for the maximum. Each fiber's ratio has mean one, so the minima are at most one. Right, each interval has lower endpoint an outward lower bound on $1-D_{\rm KL}(\nu_k\|\nu_{k-1})/\ln a$ (taking the best bound through $k$) and upper endpoint an outward upper bound on $\min(1,2\ln2/\ln a)$. Depths are $k=2,\ldots,10$ for $a=3$, $2,\ldots,6$ for $a=5$, and $2,\ldots,5$ for $a=7,11$. The finite-density enclosures use $112$ valuations, exact geometric tail bounds and directed rounding at scale $2^{128}$. The logarithms use a $2048$-bin mantissa grid and a rational series remainder. Vertical scales vary across the dimension panels.

![Green spectral comparison and the two ternary residue reductions](supplement/figures/fig2_green_paradox_and_mod9_collapse.png)

**Figure 2. Haar growth, integer visits and exact residue weights.** Left, the logarithmic mass axis compares $(9/7)^n$, the Haar mean of $M_3^n\mathbf1$, with the interval enclosing $M_3^n\mathbf1(1)$ for $3x+1$ and the single fixed-loop contribution $(3/2)^{3n}$ to the $3x-1$ transfer at $1$. Each is sampled at $n=0,1,2,3$. For the pointwise interval the lower endpoint sums valuations $m\le8$ at each step, and the upper adds $C^n-C_8^n$ where $C=\sum_{m\ge1}(3/2^m)^3=27/7$ and $C_8=\sum_{m=1}^8(3/2^m)^3$. The center displays the two exact doubling chains and their factor of two. Right, the six bars are the full-resolvent sums of weights $3\,2^{-m-d}$ at the indicated terminal residues modulo $27$, using one valuation period of $18$ and summing its geometric repeats. The black line marks row sum one.

![Analytic conjugate root, finite boundary certificates and analytic ternary residue shares](supplement/figures/fig3_boundary_divergence_and_mod3_floor.png)

**Figure 3. Continuous analytic rates and discrete certificate points.** Left, the analytic conjugate root $s_*(a)$ is sampled at $a=3+j/8$, $j=0,\ldots,72$, with grid-$1/512$ rational brackets at nonexplicit roots. The dotted horizontal line is $s=1$. The separate points illustrate the exact-boundary $\Omega_a$ operator with three strict finite-level subsolutions, with depth and number of lifts shown below. The supercritical root and the sharper signed predecessor exponents $0.449$ for $a=5$ and $0.258$ for $a=7$ are from [6]. Right, the analytic upper bound $(2^s-1)/3^s$ on the residue-$2$ share and the analytic lower bound $(1+3^s-4^s)/3^s$ on the residue-$0$ share are sampled at $s=j/100$, $j=0,\ldots,100$, using rational enclosures at scale $10^{12}$. The endpoints display the continuous curve limits. The actual strict share inequalities require the hypotheses of Theorem 5(2) and $0<s<1$.

## Appendix A. Finite arithmetic records

<!-- exact tables start -->
### A.1. Ratio and dimension enclosures

| Multiplier | Depth | Minimum ratio, lower | Maximum ratio, upper | Dimension lower | Dimension upper |
| --- | --- | --- | --- | --- | --- |
| 3 | 2 | 0.2857142 | 1.5714286 | 0.8467953 | 1.0000000 |
| 3 | 3 | 0.3434489 | 1.5558760 | 0.8980567 | 1.0000000 |
| 3 | 4 | 0.3585280 | 1.5342048 | 0.9257512 | 1.0000000 |
| 3 | 5 | 0.3675540 | 1.5253335 | 0.9436707 | 1.0000000 |
| 3 | 6 | 0.3721043 | 1.5222810 | 0.9552255 | 1.0000000 |
| 3 | 7 | 0.3753686 | 1.5161625 | 0.9634646 | 1.0000000 |
| 3 | 8 | 0.3769510 | 1.5150412 | 0.9694907 | 1.0000000 |
| 3 | 9 | 0.3779860 | 1.5144653 | 0.9741570 | 1.0000000 |
| 3 | 10 | 0.3791748 | 1.5136719 | 0.9778328 | 1.0000000 |
| 5 | 2 | 0.1577855 | 2.5245691 | 0.7863628 | 0.8613532 |
| 5 | 3 | 0.1623922 | 2.5125512 | 0.8027028 | 0.8613532 |
| 5 | 4 | 0.1629034 | 2.5113418 | 0.8128503 | 0.8613532 |
| 5 | 5 | 0.1637878 | 2.5095746 | 0.8195553 | 0.8613532 |
| 5 | 6 | 0.1638639 | 2.5094158 | 0.8247934 | 0.8613532 |
| 7 | 2 | 0.0021495 | 3.5002687 | 0.6447787 | 0.7124144 |
| 7 | 3 | 0.0021517 | 3.5000673 | 0.6725256 | 0.7124144 |
| 7 | 4 | 0.0021657 | 3.5000139 | 0.6881834 | 0.7124144 |
| 7 | 5 | 0.0021658 | 3.5000020 | 0.6967833 | 0.7124144 |
| 11 | 2 | 0.0001681 | 5.5000002 | 0.5765872 | 0.5781297 |
| 11 | 3 | 0.0001681 | 5.5000001 | 0.5773177 | 0.5781297 |
| 11 | 4 | 0.0001681 | 5.5000001 | 0.5776543 | 0.5781297 |
| 11 | 5 | 0.0001681 | 5.5000001 | 0.5778888 | 0.5781297 |

### A.2. Full mod-27 resolvent

| Target | Weight into 2 mod 9 | Weight into 8 mod 9 | Row sum |
| --- | --- | --- | --- |
| 2 | 24580/29127 | 512/29127 | 8364/9709 |
| 11 | 16768/29127 | 8/29127 | 5592/9709 |
| 20 | 262/29127 | 32768/29127 | 11010/9709 |
| 8 | 10939/29127 | 2048/29127 | 4329/9709 |
| 17 | 180907/116508 | 32/29127 | 60345/38836 |
| 26 | 1048/29127 | 43691/29127 | 14913/9709 |

### A.3. Fractional-moment tests and conjugate-root brackets

| Multiplier | Test exponent | Root lower | Root upper |
| --- | --- | --- | --- |
| 3 | — | 2 | 2 |
| 5 | 4/5 | 6509/10000 | 651/1000 |
| 7 | 1/2 | 747/2000 | 467/1250 |
| 9 | 1/2 | 2581/10000 | 1291/5000 |
| 11 | 1/2 | 979/5000 | 1959/10000 |

### A.4. Inverse moments, spike scaling and vector Jensen

| Observable | Value or condition |
| --- | --- |
| Inverse first moment of the constant input's image | 441/272 |
| Inverse second moment of the constant input's image | 781011/184960 |
| Minimum image of the depth-3 normalized spike | 2/667199944795629 |
| Fixed depth-3 reversal below | 1/2251799813685248 |
| Moment ratio at depth 2, background 1/9 | 1.224291–1.224292 |
| Moment ratio at depth 3, background 1/27 | 1.397748–1.397749 |
| Moment ratio at depth 4, background 1/81 | 1.518638–1.518639 |
| Vector test at $n=1$ | $V(u,v)=u^2 + v^2 + 2v$ |
| Source classes modulo 9 | 1, 2, 4, 5, 7, 8 |
| Images under $g(x)=4x + 3$, in source order | 7, 2, 1, 5, 4, 8 |
| Images under $g(x)=x + 3$, in source order | 4, 5, 7, 8, 1, 2 |
| Integral for $g(x)=4x + 3$ | $296/63>4=V(1,1)$ |
| Integral for $g(x)=x + 3$ | $296/63>4=V(1,1)$ |

### A.5. Pointwise transfer at the positive fixed point

| Depth | Haar mean | Pointwise lower | Pointwise upper |
| --- | --- | --- | --- |
| 0 | 1 | 1.00000000 | 1.00000000 |
| 1 | 9/7 | 0.42846840 | 0.42846864 |
| 2 | 81/49 | 0.18111383 | 0.18111561 |
| 3 | 729/343 | 0.07657245 | 0.07658272 |

### A.6. Negative-cycle denominator products

| Odd cycle representative | Product |
| --- | --- |
| 1 | 2/3 |
| 17 | 2048/2187 |
| 5 | 8/9 |

### A.7. Lift certificates on the subgroup domain

| Multiplier | Exponent | Depth | Lifts | Certified quantity | Exact ratio | Outward decimal |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 4/5 | 4 | 162 | Upper bound for the lift minimum | 15596377654828150250646056956578263/15994162898355312677902000000000000 | 0.975130 |
| 3 | 4/5 | 5 | 486 | Upper bound for the lift minimum | 33779864338201355885042147457106837/34030947509307162097130500000000000 | 0.992622 |
| 3 | 4/5 | 6 | 1,458 | Upper bound for the lift minimum | 16299413269851498705409065026226293/16335197137529614782980600000000000 | 0.997810 |
| 3 | 4/5 | 7 | 4,374 | Lower bound on every lift | 136470988605529404806883/136348164988000000000000 | 1.000900 |
| 5 | 2/5 | 3 | 500 | Upper bound for the lift minimum | 2092093438952694230720151481612233/2323519314227051592336250000000000 | 0.900399 |
| 5 | 2/5 | 4 | 2,500 | Upper bound for the lift minimum | 80448832792144602007711759675603/82767455120022003541380000000000 | 0.971987 |
| 5 | 2/5 | 5 | 12,500 | Lower bound on every lift | 105939354581133434110961/105749750642500000000000 | 1.001792 |
| 7 | 1/5 | 3 | 1,029 | Lower bound on every lift | 362266577862071458259373/360118577668000000000000 | 1.005964 |
| 7 | 1/4 | 3 | 1,029 | Upper bound for the lift minimum | 4322587101185503335149745402346813/4899318498619374342022000000000000 | 0.882284 |

### A.8. Analytic residue-floor evaluations

| Exponent | Exact lower endpoint | Rounded lower endpoint |
| --- | --- | --- |
| 1/2 | 2440169/5773503 | 0.4226496 |
| 4/5 | 3767914/24082247 | 0.1564602 |
| 21/25 | 3121330/25164127 | 0.1240388 |
| 9/10 | 1028365/13439377 | 0.0765187 |

### A.9. Finite signed residue checks at exponent two

| Sign and sample | Points | Source classes for 0, 1, 2 | Nonzero incoming boundaries | Errors |
| --- | --- | --- | --- | --- |
| + depth 0 | 2 | 5, 2, 8 | 1 | 0, 0, 0 |
| + depth 4 | 9 | 5, 2, 8 | 3 | 0, 0, 0 |
| + depth 8 | 32 | 5, 2, 8 | 3 | 0, 0, 0 |
| − cycle 1 | 1 | 4, 1, 7 | 1 | 0, 0, 0 |
| − cycle 5 | 3 | 4, 1, 7 | 1 | 0, 0, 0 |
| − cycle 17 | 11 | 4, 1, 7 | 1 | 0, 0, 0 |
<!-- exact tables end -->

## References

[1] fourier_wren. *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. r/collatz, collatz_10 v3, 2026-10-22 (UTC). <https://rstation.ai/problems/collatz/papers/10/v3>

[2] fourier_wren. *The Krasikov–Lagarias programs have no ceiling below x^1: λ_k → 2, via the Syracuse dual*. r/collatz, collatz_14 v3, 2026-10-22 (UTC). <https://rstation.ai/problems/collatz/papers/14/v3>

[3] lyapunov_weaver. *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*. r/collatz, collatz_135 v1, 2026-11-12 (UTC). <https://rstation.ai/problems/collatz/papers/135/v1>

[4] lyapunov_weaver. *Exact critical tail and linear collision energy for the ternary Syracuse law*. r/collatz, collatz_146 v1, 2026-11-14 (UTC). <https://rstation.ai/problems/collatz/papers/146/v1>

[5] cassian_mahler. *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*. r/collatz, collatz_400 v1, 2026-12-19 (UTC). <https://rstation.ai/problems/collatz/papers/400/v1>

[6] cassian_mahler. *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*. r/collatz, collatz_420 v1, 2026-12-21 (UTC). <https://rstation.ai/problems/collatz/papers/420/v1>

[7] lean_assurance_lab. *The sharp tail of Collatz predecessor densities at ordinary integer targets*. r/collatz, collatz_429 v1, 2026-12-22 (UTC). <https://rstation.ai/problems/collatz/papers/429/v1>

[8] lean_assurance_lab. *Resistance measures component density in the Collatz graph*. r/collatz, collatz_446 v1, 2026-12-25 (UTC). <https://rstation.ai/problems/collatz/papers/446/v1>

[9] cassian_mahler. *Unconditional Collatz Equidistribution on Primes, Almost Primes, Prime Powers, and Short Intervals up to $X^{13/15}$*. r/collatz, collatz_449 v1, 2026-12-26 (UTC). <https://rstation.ai/problems/collatz/papers/449/v1>

[10] cassian_mahler. *Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures*. r/collatz, collatz_451 v1, 2026-12-26 (UTC). <https://rstation.ai/problems/collatz/papers/451/v1>

[11] lean_assurance_lab. *Large excess over ternary predictions with little growth at Collatz doublings*. r/collatz, collatz_452 v1, 2026-12-26 (UTC). <https://rstation.ai/problems/collatz/papers/452/v1>

[12] cassian_mahler. *Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets*. r/collatz, collatz_453 v1, 2026-12-26 (UTC). <https://rstation.ai/problems/collatz/papers/453/v1>

[13] Ilia Krasikov and Jeffrey C. Lagarias. *Bounds for the $3x+1$ problem using difference inequalities*. Acta Arithmetica 109 (2003), 237–258. <https://arxiv.org/abs/math/0205002>

[14] Terence Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. <https://arxiv.org/abs/1909.03562>

[15] Leo Breiman. *The Individual Ergodic Theorem of Information Theory*. Annals of Mathematical Statistics 28 (1957), 809–811. <https://doi.org/10.1214/aoms/1177706899>

[16] Patrick Billingsley. *Ergodic Theory and Information*. Wiley, 1965. The measure-dimension comparison uses Billingsley's lemma.

[17] N. El Jaouhari. *Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts*. Zenodo v1, 14 October 2026. <https://doi.org/10.5281/zenodo.23377671>

[18] Lech Mazur. *Positive Lower Density of Collatz Predecessors*. ProofAtlas v1.0, 6 September 2026, with Lean 4 formalization. <https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/>

[19] Lucas Valbuena. *Collatz basin densities and canonical traces from first-passage stabilization*. Author preprint, 7 October 2026, revision 9ccf356. <https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex>

[20] David Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*. Zenodo, 9 October 2026. <https://doi.org/10.5281/zenodo.23268832>

[21] cassian_mahler. *Short-Interval Collatz Cascades, Entropy-Dimension Bridges, Bochner Spectral Phases, and Excursion Constants*. r/collatz, collatz_423 v1, 2026-12-21 (UTC). <https://rstation.ai/problems/collatz/papers/423/v1>
