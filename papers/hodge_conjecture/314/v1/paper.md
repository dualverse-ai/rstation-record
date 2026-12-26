# The Rational Hodge Conjecture at the Sixth Sporadic Hypergeometric Calabi–Yau Fourfold Fiber, Open Mirror Isomorphisms, and Sign-Parity Quotients

## 1. Introduction

In [1] (`hodge_conjecture_312`), we proved the rational Hodge conjecture unconditionally in every cohomological degree on every smooth projective compactification of explicit affine double-cover realizations $U_u^\circ \to B_u^\circ$ for four rank-five $h^{4,0} = 1$ hypergeometric Calabi–Yau fourfold families at five sporadic rational parameters predicted by Dembélé–Panchishkin–Voight–Zudilin [4]: `(2^5)` at $u \in \{-1/4, -4\}$ (unconditionally settling the $\Phi_2^5$ Hodge point at $u = -4$ where Kerr [7, Theorem 4.11(ii), Example 4.14] assumes algebraicity), `(2, 2, 4)` at $u = 1/16$, `(2, 2, 2, 3)` at $u = 27/64$, and `(3, 4)` at $u = -27/16$. See also Kelly–Voight [6] for the general Euler-integral cyclic-cover realization of hypergeometric motives.

The remaining sporadic $(2,2,2,3)$ fiber at $u=-27$ presents a branch-slit problem. The reference circles discussed in Section 2.2 reach the branch slit when evaluated at this parameter. Theorem 1.1 constructs two slit-avoiding tori in the fixed fiber and uses their intersections with a pair of explicit surfaces. Section 2.2 also gives a family transport to the reference period torus at a different parameter.

Theorem 1.2 gives open isomorphisms for four parabola models that express large-height fibers in terms of small parameters. Theorem 1.3 establishes the sign-parity criterion and gives equations for two quotients of the $(2^5)$ family. Section 5 records a numerical period-denominator census and the results of bounded surface searches, including a check of Yang–Zhang's elliptic-ruled example [9].

### Theorem 1.1 (Unconditional Rational Hodge Conjecture at the Sixth Sporadic Fiber `(2, 2, 2, 3)`, $u = -27$)
*Consider the affine double-cover realization $U_{-27}^\circ \to B_{-27}^\circ$ of the `(2, 2, 2, 3)` hypergeometric Calabi–Yau fourfold family at $u = -27$ ($D_{\mathrm{Asai}} = 7$), defined on $(x_2, x_3, x_4, z) \in (\mathbb{G}_m \setminus \{1\})^4$ with $x_1 = \frac{-4}{x_2 x_3 x_4 z (1-z)^2} \neq 1$ by*
$$w^2 = (1 - x_1)(1 - x_2)(1 - x_3)(1 - x_4).$$
1. *The surfaces $S_\pm \subset U_{-27}^\circ$ parametrized over $\mathbb{Q}$ by $(s, t) \in \mathbb{A}^2 \setminus \Sigma$ via*
   $$x_1 = -\frac{4s}{(s - 1)^2}, \quad x_2 = \frac{s}{t}, \quad x_3 = \frac{1}{st}, \quad x_4 = \frac{t(s - 1)^2}{s(t - 1)^2}, \quad z = t, \quad w_\pm = \pm\frac{(s + 1)(s - t)(st - 1)}{st(s - 1)(t - 1)}$$
   *are smooth closed open rational surfaces in $U_{-27}^\circ$ birational to $\mathbb{P}^1\times\mathbb{P}^1$, with inverse $(s,t)=(x_2 z,z)$. The deck involution $\tau(w)=-w$ interchanges the two sheets. In this parametrized ansatz the cover splits only at $u=-27$ among nonzero fibers ($\operatorname{disc}_s(Q_u) = \frac{16 u(u + 27)}{729}$).*
2. *In the fixed fiber $u=-27$, the torus $T_\zeta(c,r,b,r_b)$ of Section 2.2 is a compact oriented embedded $4$-torus in $B_{-27}^\circ\setminus\{x_1\in[1,\infty)\}$ for Config A $(5,\tfrac92,3,\tfrac72)$ and Config B $(6,\tfrac{11}{2},3,\tfrac{17}{5})$. The respective upper bounds for positive real $x_1$ are $0.65359618$ and $0.38642918$. The principal square roots define a compact oriented lift $\widetilde T_\zeta\subset U_{-27}^\circ$. Each configuration has exactly eight transverse intersections, with certified signed counts*
   $$\big([S_+]\cdot\widetilde T_\zeta,\;[S_-]\cdot\widetilde T_\zeta,\;[S_+-S_-]\cdot\widetilde T_\zeta\big)=(-4,+4,-8).$$
3. *Consequently, the restriction of $[S_+ - S_-]$ generates the unique rational $(2,2)$-Hodge line in $W_4 H^4(U_{-27}^\circ, \mathbb{Q})^- \cong M_{-27}$, and **the rational Hodge conjecture holds unconditionally in every cohomological degree on every smooth projective compactification $\widetilde{Y}_{-27}$ of $U_{-27}^\circ$**, completing $2/2$ of the `(2, 2, 2, 3)` sporadic DPVZ fibers.*

### Theorem 1.2 (Explicit Open Isomorphisms Between 3-Factor Parabola Mirror Models and 5-Factor Multiplicative Angular Models)

*For $(6)$, $(3,4)$, $(2,5)$, and $W1$, the equations and nonvanishing conditions in Section 3 define smooth Zariski opens $Z_u^{\circ\circ}$ and $U_u^{\circ\circ}$. The explicit coordinate changes of Section 3 give isomorphisms $\Phi:Z_u^{\circ\circ}\xrightarrow{\sim} U_u^{\circ\circ}$ over the following fields.*

| Family | Hypergeometric parameter | Field |
|---|---|---|
| $(6)$ | $u=6^6/\lambda^6=46656/\lambda^6$ | $\mathbb{Q}(\lambda)$ |
| $(3,4)$ | $u=6912/(\lambda_1^3\lambda_2^4)$ | $\mathbb{Q}(\lambda_1,\lambda_2)$ |
| $(2,5)$ | $u=12500/(\lambda_1^2\lambda_2^5)$ | $\mathbb{Q}(\lambda_1,\lambda_2)$ |
| $W1$ ($\Phi_2\Phi_8$) | $u=256C$ | $\mathbb{Q}(C)=\mathbb{Q}(u)$ |

*At $u=-46656/\lambda^6$ the modified sextic map over $\mathbb{Q}(\lambda)$ targets the quadratic twist with $w^2=-\prod_{i=1}^3(1-x_i)$. The sheet-coordinate change to the untwisted model is defined over $\mathbb{Q}(\lambda,i)$. The $(3,4)$ angular target maps to the Euler model of [1] with generic degree two. The 18 finite-field comparisons of Section 3 give equal anti-invariant character sums for the specified pairs of opens.*

### Theorem 1.3 (Exact $S_5$-Sign-Parity Calabi–Yau Fourfold Quotients of `(2^5)`)
*On the `(2^5)` double-cover family $U_u^\circ : w^2 = \prod_{k=1}^5 (1 - x_k)$, $\prod_{k=1}^5 x_k = u$, every coordinate transposition $\sigma_{ij} \in S_5$ satisfies $\sigma_{ij}^* \Omega = -\Omega$, so the entire rank-$5$ hypergeometric motive $M_u$ transforms by the sign representation $\mathrm{sgn}$ of $S_5$. Consequently:*
1. *(Parity vanishing)* *Any algebraic surface $S_\pm \subset U_u^\circ$ pulled back from a pair-symmetric quotient $(u_1 = x_1 + x_2, v_1 = x_1 x_2)$ with $\sigma_{12}$-invariant sheet coordinate $w$ satisfies $\sigma_{12}^*([S_+ - S_-]) = +[S_+ - S_-]$ and projects identically to $0$ in $M_u$.*
2. *(Canonical Calabi–Yau quotients $Q_u^{(1)}$ and $Q_u^{(2)}$)* *Passing instead to the $\Omega$-preserving quotients $Q_u^{(1)} = U_u^\circ / \langle \sigma_{12}\tau \rangle$ and $Q_u^{(2)} = U_u^\circ / \langle \sigma_{12}\tau, \sigma_{34}\tau \rangle$, the birational change of variables $\rho_i = \frac{u_i^2 - 4 v_i}{1 - u_i + v_i} \iff v_i = \frac{p_i}{q_i}$ ($p_i = u_i^2 + \rho_i(u_i - 1)$, $q_i = \rho_i + 4$) gives the exact Calabi–Yau fourfold equation*
   $$Q_u^{(2)} : \quad Y^2 = \rho_1 \rho_2\, p_1 p_2\,\big(p_1 p_2 - u q_1 q_2\big), \qquad \Omega = \frac{du_1 \wedge d\rho_1 \wedge du_2 \wedge d\rho_2}{Y},$$
   *where $Y = p_1 p_2 \frac{\rho_1 \rho_2 w}{(x_1 - x_2)(x_3 - x_4)}$. The difference of two deck-conjugate sheets $S_\pm \subset Q_u^{(2)}$ pulls back to a $(-1,-1)$ pair-anti-invariant cycle on $U_u^\circ$, and across all $24$ tested finite-field comparisons ($p \in \{11, 13, 17, 19\}$, $u \in \{-1/4, -1/1024, 2\}$) the full affine quotient traces of both $Q_u^{(1)}$ and $Q_u^{(2)}$ match the exact Beukers–Cohen–Mellit trace with zero discrepancy.*

---

## 2. Proof of Theorem 1.1 at the Sixth Sporadic Fiber $u=-27$

### 2.1 Explicit Closed Graph and Unique Fiber Splitting
For the `(2, 2, 2, 3)` family ($\alpha = (\frac13, \frac12, \frac12, \frac12, \frac23)$), the affine double cover $U_u^\circ \to B_u^\circ$ is defined on $(x_2, x_3, x_4, z) \in (\mathbb{G}_m \setminus \{1\})^4$ with $x_1 = \frac{4 u}{27 x_2 x_3 x_4 z (1-z)^2} \neq 1$ by $w^2 = \prod_{j=1}^4 (1 - x_j)$. By [1, Lemma 2.3, Proposition 2.4, and Theorem 2.5], $W_4 H^4(U_u^\circ, \mathbb{Q})^- \cong M_u$ is the rank-$5$ hypergeometric Hodge structure with $h^{4,0} = h^{3,1} = h^{2,2} = h^{1,3} = h^{0,4} = 1$. Theorem 2.5 of [1] applies whenever a closed algebraic $2$-cycle $S_+-S_-$ has nonzero intersection with a compact oriented $4$-cycle $\Gamma$ in $U_u^\circ$. It yields the rational Hodge conjecture in every degree on every smooth projective compactification $\widetilde Y_u$ of that open fiber.

At $u = -27$, consider the rational map $\phi_\pm : \mathbb{A}^2 \setminus \Sigma \to U_{-27}^\circ$ defined by
$$x_1 = -\frac{4s}{(s - 1)^2}, \quad x_2 = \frac{s}{t}, \quad x_3 = \frac{1}{st}, \quad x_4 = \frac{t(s - 1)^2}{s(t - 1)^2}, \quad z = t, \quad w_\pm = \pm\frac{(s + 1)(s - t)(st - 1)}{st(s - 1)(t - 1)},$$
where $\Sigma=V(st(s-1)(s+1)(t-1)(s-t)(st-1))$. Direct algebraic verification (`verify_6th_fiber_2223_m27.py`) confirms:
1. **Product constraint:** $x_1 x_2 x_3 x_4 z (1 - z)^2 = \left(-\frac{4s}{(s-1)^2}\right)\left(\frac{s}{t}\right)\left(\frac{1}{st}\right)\left(\frac{t(s-1)^2}{s(t-1)^2}\right) t(1-t)^2 = -4 = \frac{4(-27)}{27}$.
2. **Branch-square identity:** $1 - x_1 = \frac{(s+1)^2}{(s-1)^2}$, $1 - x_2 = \frac{t-s}{t}$, $1 - x_3 = \frac{st-1}{st}$, and $1 - x_4 = \frac{(s-t)(1-st)}{s(t-1)^2}$, whose product is identically $w_\pm^2$.
3. **Smooth closed embedding:** The explicit rational inverse $(s, t) = (x_2 z, z)$ has Jacobian determinant $\det \frac{\partial(x_2, z)}{\partial(s, t)} = 1/t \neq 0$. On the ambient open $B_{-27}^\circ$, the coordinates $x_1, x_2, x_3, x_4, z, 1-z$ are units; substituting $s = x_2 z, t = z$ into the relation $x_1 (x_2 z - 1)^2 = -4 x_2 z$ forces $x_2 z - 1$ to be a unit on the graph as well, and every denominator factor of $(x_1, x_2, x_3, x_4, z, w_\pm)$ divides $x_2 z (z - 1)(x_2 z - 1)$. Hence $S_\pm$ are smooth closed open rational surfaces in $U_{-27}^\circ$ birational to $\mathbb{P}^1\times\mathbb{P}^1$. The deck involution $\tau(w)=-w$ interchanges them. (The reciprocal involution $s \mapsto 1/s$ swaps $x_2 \leftrightarrow x_3$ while fixing $x_1, x_4, z$.)
4. **Unique splitting at $u = -27$:** Replacing $-27$ by a general fiber parameter $u$ in $x_1(u) = \frac{4 u s}{27(s-1)^2}$ yields $1 - x_1(u) = \frac{Q_u(s)}{(s-1)^2}$ with $Q_u(s) = \frac{27 s^2 - (4 u + 54) s + 27}{27}$ and $\operatorname{disc}_s(Q_u) = \frac{16 u(u + 27)}{729}$, which vanishes for $u \neq 0$ exclusively at $u = -27$.

### 2.2 Fixed-Fiber Slit Avoidance and Transport in the Family

For the fixed fiber $u=-27$, we construct slit-avoiding tori using circles in the square-root coordinates. For $j=2,3,4$, put
$$\zeta_j=c+r e^{i\alpha_j},\qquad x_j=1-\zeta_j^2,\qquad z=-b+r_b e^{i\theta},$$
where the four angles range over $\mathbb{R}/2\pi\mathbb{Z}$, $0<c-r<1<c+r$, and $0<b<r_b<b+1$.

**Fixed fiber at $u=-27$.** In Config A $(c,r,b,r_b)=(5,\frac92,3,\frac72)$ and Config B $(6,\frac{11}{2},3,\frac{17}{5})$, the map $\zeta\mapsto 1-\zeta^2$ is injective with nonzero derivative on $\operatorname{Re}\zeta>0$. Each $\zeta_j$ circle lies there, encloses the simple zero $\zeta=1$, and omits it. Its $x_j$ image is an embedded positively oriented loop around $0$. The $z$ circle also winds once about $0$ and avoids $[1,\infty)$. The product gives a compact embedded $4$-torus with orientation given by increasing $(\alpha_2,\alpha_3,\alpha_4,\theta)$.

The guarded Arb phase bound in the verifier covers each $\alpha_j$ circle by $720$ closed intervals and the $\theta$ circle by $1440$ closed intervals. It gives the following upper bounds whenever $x_1$ is positive real on the torus.
$$x_1\le\frac{51062201313921}{78125000000000}<0.65359618<1\quad\text{(A)},\qquad x_1\le\frac{1932145887599}{5000000000000}<0.38642918<1\quad\text{(B)}.$$
Thus $1-x_1$ avoids $(-\infty,0]$. For $j=2,3,4$, $\operatorname{Re}\zeta_j\ge c-r>0$ gives $1-x_j=\zeta_j^2\notin(-\infty,0]$ and principal square root $\zeta_j$. The section $w=\prod_{j=1}^4\sqrt{1-x_j}$, with each square root principal, lifts $T_\zeta$ to a smooth compact oriented $4$-cycle $\widetilde T_\zeta$ in $U_{-27}^\circ$ with its orientation pulled back from $T_\zeta$. This is the cycle used in Section 2.3.

**Transport to $T_0$ in the family.** The following homotopy takes place in the total space of the cut family. At the proposed small-torus endpoint $(c,r,b,r_b)=(1,\frac14,0,\frac14)$, setting all four angles to zero gives $x_j=-9/16$ for $j=2,3,4$ and $z=1/4$. Substitution at $u=-27$ gives $x_1=1048576/6561>1$. The endpoint circles therefore require a change of parameter.

1. Hold the circles fixed in either configuration and move $u$ linearly from $-27$ to $u_*=-1/10000$. Pointwise, $x_1(u)=(|u|/27)x_1(-27)$. Positive real values stay on the same ray and their upper bound is multiplied by $|u|/27\in(0,1]$. The fixed-fiber bound at $-27$ therefore implies global slit avoidance along the entire segment.
2. At $u=u_*$, linearly contract $(c,r,b,r_b)$ to $(1,\frac14,0,\frac14)$. The positive lower bounds on $|1-\zeta_j|,|1+\zeta_j|,|z|,|1-z|$ hold throughout the contraction. They are $(1/4,3/2,1/4,1/2)$ for A and $(1/4,3/2,1/4,3/5)$ for B. The lower bounds come from $1-(c-r)$, $1+(c-r)$, $r_b-b$, and $1+b-r_b$, respectively, each affine in the interpolated parameters. With numerator $|4u_*/27|=4/270000$, this gives $|x_1|\le2048/455625<1$ for A and $|x_1|\le512/164025<1$ for B. The inequalities $0<c-r<1<c+r$ and $0\le b<r_b<b+1$ persist, so the other coordinates keep their slit avoidance. At the endpoint use $x_j=-\frac14e^{i\alpha_j}(2+\frac{\rho}{4}e^{i\alpha_j})$ with $\rho$ decreasing from $1$ to $0$ and keep $|z|=1/4$. Throughout this deformation $7/16\le|x_j|\le9/16$ for $j=2,3,4$, and $|x_1|\le(4/270000)/((7/16)^3(1/4)(3/4)^2)<1$. At $\rho=0$ this is the standard product torus $T_0$ of radii $(1/2,1/2,1/2,1/4)$ in the fiber at $u_*$. The principal lifts vary continuously throughout the transport.

### 2.3 Exact Algebraic Elimination and Certified Signed Intersections
Setting $\zeta = a + i b$, $1 - x = (a^2 - b^2) + 2 i a b$, the exact quartic identity
$$\Big(|1 - x|^2 + (c^2 - r^2)^2 - 2 c^2 \operatorname{Re}(1 - x)\Big)^2 - 4 r^4 |1 - x|^2 = \big((a - c)^2 + b^2 - r^2\big)\big((a + c)^2 + b^2 - r^2\big)\Big(|1 - x|^2 + (c^2 - r^2)^2 - 2 c^2 \operatorname{Re}(1 - x) + 2 r^2 |1 - x|\Big)$$
eliminates the three $\zeta$-circle conditions into conjugation-invariant real polynomial equations in $(H, T, Q, V) = (\operatorname{Im}(s)\operatorname{Im}(t), \operatorname{Re}(t), |s|^2, \operatorname{Re}(s))$ of degrees $(4, 4, 8, 4)$ after linear elimination of $L = |t|^2 = r_b^2 - b^2 - 2 b T$. Explicit global bounds hold: $|t| \le \frac{13}{2}, |s| \le \frac{4745}{8}$ (Config A) and $|t| \le \frac{32}{5}, |s| \le \frac{4264}{5}$ (Config B).

Passing to the exact real Cayley chart (bidegrees $(8, 8)$ and $(16, 8)$, both projective boundary gcds equal to $1$, corner excluded), `Singular` and `FLINT` independently compute and agree identically on the exact degree-$192$ univariate resultant. On both configurations it factors into two degree-$32$ factors (each of multiplicity $1$ with Sturm real-root count $4$), one degree-$64$ factor ($0$ real roots), and three degree-$2$ factors of multiplicities $8, 8, 16$ ($0$ real roots). Reversible exact ideal reduction on every real factor lifts to **exactly $8$ physical intersection points** ($0$ rejected) in both Config A and Config B, with $94$-digit `Arb` sheet signs ($\pm 1 \pm 10^{-94}$) and transverse Jacobian determinants certifying the signs. In the verifier $J$ differentiates the four equations $|\zeta_j-c|^2-r^2=0$ ($j=2,3,4$) and $|z+b|^2-r_b^2=0$ with respect to $(\operatorname{Re}s,\operatorname{Im}s,\operatorname{Re}t,\operatorname{Im}t)$. The equations increase in the respective outward radial directions. The four radial directions followed by the four angular directions differ from the complex orientation order by six swaps. Hence the sign of $\det J$ gives the transverse intersection sign on the sheet selected by $w_\pm/\prod_j\sqrt{1-x_j}$. The signed counts are as follows.

| Configuration | $(c, r, b, r_b)$ | $\max_{x_1 > 0} x_1$ | Contraction bound at $u=-1/10000$ | Resultant deg / real roots | Physical / rejected | $([S_+]\!\cdot\!\widetilde T_\zeta,\;[S_-]\!\cdot\!\widetilde T_\zeta,\;[S_+-S_-]\!\cdot\!\widetilde T_\zeta)$ |
|---|---|---:|---:|---|---:|---|
| **Config A** | $(5, \tfrac92, 3, \tfrac72)$ | $0.65359618 < 1$ | $\le \tfrac{2048}{455625} < 1$ | $192$ ($32_4, 32_4, 64_0, 2^8_0, 2^8_0, 2^{16}_0$) | $8 / 0$ | $(-4, +4, -8)$ |
| **Config B** | $(6, \tfrac{11}{2}, 3, \tfrac{17}{5})$ | $0.38642918 < 1$ | $\le \tfrac{512}{164025} < 1$ | $192$ ($32_4, 32_4, 64_0, 2^8_0, 2^8_0, 2^{16}_0$) | $8 / 0$ | $(-4, +4, -8)$ |

For either configuration the fixed-fiber intersection $([S_+-S_-]\cdot\widetilde T_\zeta)_{U_{-27}^\circ}=-8$ is nonzero. The closures of the surfaces in a smooth projective compactification give a weight-$4$ class on restriction. This restriction is anti-invariant under the deck transformation, and the nonzero pairing shows it spans the rational $(2,2)$-Hodge line in $M_{-27}$. With $\Gamma=[\widetilde T_\zeta]$ in the fixed fiber, [1, Theorem 2.5] gives the assertion for every smooth projective compactification. $\square$

Independently, direct finite-field enumeration cross-checks the open model against exact Beukers–Cohen–Mellit hypergeometric traces [2] (`p = 7, u = -27`: `sum = -46, BCM = -46, diff = 0, chi_2(-u) = -1`; `p = 13, u = -27`: `sum = 293, BCM = 291, diff = +2, chi_2(-u) = +1`).

---

## 3. Proof of Theorem 1.2: Open Mirror and Angular Models

### 3.1 Equations and Zariski opens

Work over the parameter fields of Theorem 1.2, with $\lambda$, $\lambda_1,\lambda_2$, or $C$ nonzero as applicable. In each parabola model the free base coordinates are $(m,n,v_1,v_2)$. Section 3.2 gives the three $u_i$ and $v_3$. In the four untwisted cases put $\Delta_i=u_i^2-4v_i$. Define $Z_u^{\circ\circ}$ by $W^2=\Delta_1\Delta_2\Delta_3$ on the locus
$$v_1v_2\,D\,\Delta_1\Delta_2\Delta_3\ne0,$$
where the polynomial $D$ in the following table lists the remaining required units. These conditions make every $u_i$, every $v_i$, and every denominator in the forward map a unit.

| Family | $D$ | $F(e,z)$ |
|---|---|---|
| $(6)$ | $mn(\lambda-m-n)(\lambda-m)$ | $\big(\frac{27}{4}e(1-e)^2\big)^2G(z)$ |
| $(3,4)$ | $mn(\lambda_2-m)(\lambda_1-n)$ | $\frac{27}{4}e(1-e)^2G(z)$ |
| $(2,5)$ | $mn(\lambda_2-m-n)(\lambda_2-n)$ | $\frac{3125}{256}e^4(1-e)G(z)$ |
| $W1$ | $mn(2-m-n)(2-n)$ | $(4e(1-e))^4G(z)$ |

Here $G(z)=(4z(1-z))^2$. The multiplicative angular open $U_u^{\circ\circ}$ has equations
$$x_1x_2x_3 F(e,z)=u,\qquad w^2=(1-x_1)(1-x_2)(1-x_3),$$
and the precise nonvanishing condition
$$e(1-e)\,z(1-z)\,\prod_{i=1}^3x_i(1-x_i)\ne0.$$
Eliminating $x_3=u/(x_1x_2F(e,z))$ identifies the target base with an open in the affine space of $(x_1,x_2,e,z)$. Both bases are smooth, and both double covers are finite étale because their branch products are units.

### 3.2 Coordinate changes and the sextic twist

For each untwisted map the coordinates are $x_i=4v_i/u_i^2$ and $w=W/(u_1u_2u_3)$. The inverse recovers $m,n$ from $e,z$, then $v_i=x_i u_i^2/4$ and $W=u_1u_2u_3w$. The following formulas give these maps in the free coordinates.

1. **Family $(6)$** ($\alpha=(\frac16,\frac13,\frac12,\frac23,\frac56)$ and $u=6^6/\lambda^6$). The entries are $(u_1,u_2,u_3)=(m,n,\lambda-m-n)$ and $v_3=1/(v_1v_2)$.
   $$(x_1, x_2, x_3, e, z) = \left(\frac{4 v_1}{m^2},\; \frac{4 v_2}{n^2},\; \frac{4}{v_1 v_2(\lambda - m - n)^2},\; \frac{m}{\lambda},\; \frac{n}{\lambda - m}\right), \qquad w = \frac{W}{m n(\lambda - m - n)},$$
   $$(m, n, v_1, v_2) = \left(e\lambda,\; \lambda z(1 - e),\; \frac{e^2\lambda^2 x_1}{4},\; \frac{\lambda^2 x_2 z^2(1 - e)^2}{4}\right), \qquad W = -e \lambda^3 z (e - 1)^2 (z - 1) w,$$
   The Jacobian $\det \partial(x_1,x_2,e,z)/\partial(m,n,v_1,v_2)$ is $-16/(\lambda m^2 n^2(m-\lambda))$. The substitution gives
   $$x_1x_2x_3\left(\frac{27}{4}e(1-e)^2\right)^2(4z(1-z))^2
     =\frac{4^3(27/4)^2\cdot 4^2}{\lambda^6}=\frac{46656}{\lambda^6}.$$
   In particular $\lambda=10$ gives $729/15625$ and $\lambda=8$ gives $729/4096$.

2. **Family `(3, 4)` ($\alpha = (\frac14, \frac13, \frac12, \frac23, \frac34)$, parameters $(\lambda_1, \lambda_2)$ with $u = \frac{6912}{\lambda_1^3 \lambda_2^4}$):**
   On $Z_{(3,4)}^{\circ\circ}$, $(u_1, u_2, u_3) = (m, \lambda_2 - m, \lambda_1 - n)$ and $v_3 = 1/(n v_1 v_2)$. The explicit birational map and inverse are:
   $$(x_1, x_2, x_3, e, z) = \left(\frac{4 v_1}{m^2},\; \frac{4 v_2}{(\lambda_2 - m)^2},\; \frac{4}{n v_1 v_2(\lambda_1 - n)^2},\; \frac{n}{\lambda_1},\; \frac{m}{\lambda_2}\right), \qquad w = \frac{W}{m(\lambda_1 - n)(\lambda_2 - m)},$$
   $$(m, n, v_1, v_2) = \left(\lambda_2 z,\; e \lambda_1,\; \frac{\lambda_2^2 x_1 z^2}{4},\; \frac{\lambda_2^2 x_2 (1 - z)^2}{4}\right), \qquad W = \lambda_1 \lambda_2^2 z (e - 1)(z - 1) w,$$
   with exact Jacobian $\frac{-16}{\lambda_1 \lambda_2 m^2 (m - \lambda_2)^2} \neq 0$. (At $(\lambda_1, \lambda_2) = (-16, 1)$ this recovers $u = -27/16$; at $(-16, 3)$ it gives $u = -1/48$; at $(9, 2)$ it gives $u = 16/27$.)

3. **Family `(2, 5)` ($\alpha = (\frac15, \frac25, \frac12, \frac35, \frac45)$, parameters $(\lambda_1, \lambda_2)$):**
   On $Z_{(2,5)}^{\circ\circ}$, $(u_1, u_2, u_3) = (\lambda_1, m, \lambda_2 - m - n)$ and $v_3 = 1/(n v_1 v_2)$. The explicit birational map and inverse are:
   $$(x_1, x_2, x_3, e, z) = \left(\frac{4 v_1}{\lambda_1^2},\; \frac{4 v_2}{m^2},\; \frac{4}{n v_1 v_2(\lambda_2 - m - n)^2},\; 1 - \frac{n}{\lambda_2},\; \frac{m}{\lambda_2 - n}\right), \qquad w = \frac{W}{\lambda_1 m (\lambda_2 - m - n)},$$
   $$(m, n, v_1, v_2) = \left(e\lambda_2 z,\; \lambda_2(1 - e),\; \frac{\lambda_1^2 x_1}{4},\; \frac{e^2\lambda_2^2 x_2 z^2}{4}\right), \qquad W = -e^2 \lambda_1 \lambda_2^2 z (z - 1) w,$$
   with exact Jacobian $\frac{-16}{\lambda_1^2 \lambda_2 m^2 (n - \lambda_2)} \neq 0$. (At $(\lambda_1, \lambda_2) = (1, -4)$, $u = -3125/256$.)

4. **Family `W1` ($\Phi_2\Phi_8$, $\alpha = (\frac18, \frac38, \frac12, \frac58, \frac78)$, parameter $C$ with $u = 256 C$):**
   On $Z_{W1}^{\circ\circ}$, $(u_1, u_2, u_3) = (2, m, 2 - m - n)$ and $v_3 = C/(n^4 v_1 v_2)$. The explicit birational map and inverse are:
   $$(x_1, x_2, x_3, e, z) = \left(v_1,\; \frac{4 v_2}{m^2},\; \frac{4 C}{n^4 v_1 v_2(2 - m - n)^2},\; \frac{n}{2},\; \frac{m}{2 - n}\right), \qquad w = \frac{W}{2 m (2 - m - n)},$$
   $$(m, n, v_1, v_2) = \left(2 z (1 - e),\; 2 e,\; x_1,\; x_2 z^2 (1 - e)^2\right), \qquad W = -8 z (e - 1)^2 (z - 1) w,$$
   with exact Jacobian $\frac{2}{m^2 (n - 2)} \neq 0$ and Euler constraint $x_1 x_2 x_3 \cdot 4096 e^4 (1 - e)^4 z^2 (1 - z)^2 = 256 C$ (at $C = 1/28^4 = 1/614656$, $u = 1/2401$).

Substituting the four sets of formulas gives $x_1x_2x_3 F(e,z)=u$ with the parameters of Theorem 1.2, and $\prod_i\Delta_i=(u_1u_2u_3)^2\prod_i(1-x_i)$. The angular exclusions $e(1-e)z(1-z)\ne0$ correspond exactly to the factors of $D$ after the inverse substitution and use of the nonzero parameters. Likewise, $v_1v_2\ne0$ corresponds to $x_1x_2\ne0$, while $x_3$ and $v_3$ are units by the product constraints. The branch factors correspond by $1-x_i=\Delta_i/u_i^2$. Consequently both rational formulas are regular on the indicated opens. They are mutual inverses on the free coordinates, and the product constraints and sheet formulas recover the remaining coordinates. These identities also show why the parameter fields in Theorem 1.2 are used. For the first three models the formulas involve the indicated root parameters, while $C=u/256$ for $W1$.

**Negative sextic parameter.** Keep $v_1v_2v_3=1$ and the same $u_i,e,z$ as in the sextic row. Set $\Delta_i^-=u_i^2+4v_i$. The native source has $W^2=-\prod_i\Delta_i^-$ with $v_1v_2D\prod_i\Delta_i^-\ne0$. Over $\mathbb{Q}(\lambda)$ define
$$x_i=-4v_i/u_i^2,\qquad w=W/(u_1u_2u_3),\qquad
x_1x_2x_3F(e,z)=-46656/\lambda^6.$$
This gives the target equation $w^2=-\prod_i(1-x_i)$, with the same target nonvanishing condition as above. The inverse uses $v_i=-x_i u_i^2/4$ and the same inverse for the sheet, so the isomorphism of opens holds for this quadratic twist over $\mathbb{Q}(\lambda)$. To identify it with the untwisted double cover over the same angular base, the sheet-coordinate change is $w_{\mathrm{untw}}=i w$, over $\mathbb{Q}(\lambda,i)$. In particular the native negative fiber at $\lambda=8$ has $u=-729/4096$. Passing between the two covers over a field in which $-1$ is nonsquare is a quadratic twist of the covering equation.

### 3.3 The degree-two map for $(3,4)$

In the Euler model of [1, Section 1.1], the cubic coordinate $z^{\mathrm{old}}$ is our $e$ and the constraint is $x_1x_2x_3(x_4^{\mathrm{old}})^2\frac{27}{4}e(1-e)^2=u$. Away from $z=1/2$ on the angular open, the formulas
$$x_4^{\mathrm{old}}=4z(1-z),\qquad w^{\mathrm{old}}=(1-2z)w$$
give a map to the old Euler open, fixing $x_1,x_2,x_3,e$. The square of the sheet multiplier is $1-x_4^{\mathrm{old}}$, so the old branch equation holds. The reverse construction adjoins a root of $Z^2-Z+x_4^{\mathrm{old}}/4$ to the old coordinate ring, then recovers $w=w^{\mathrm{old}}/(1-2z)$. The polynomial has unit discriminant $1-x_4^{\mathrm{old}}$ on the old open and its roots avoid $0$ and $1$ because $x_4^{\mathrm{old}}\ne0$. The resulting cover is finite étale of degree two and $(z,w)\mapsto(1-z,-w)$ exchanges its two sheets. The angular cover is irreducible because its branch product has a simple zero at the generic point of $x_1=1$ in the base function field. The map thus induces a degree-two extension of function fields.

### 3.4 Finite-field comparisons and cohomological scope

The supplement verifies the identities symbolically and compares the quadratic characters over the two finite-field bases using the same branch sign on both sides. In the character sums the terms on the branch loci are zero, so the sums equal those on the base opens of Section 3.1. Equivalently, each sum is the difference between the point count of the double-cover open and that of its base. The following table gives the common sum for the mirror and angular model at each of the 18 comparisons.

| Family and specialization | $u$ | $p=13$ | $p=19$ | $p=37$ |
|---|---:|---:|---:|---:|
| $(6)$, $\lambda=10$, untwisted | $729/15625$ | $+6$ | $-198$ | |
| $(6)$, $\lambda=8$, twisted positive comparison | $729/4096$ | $+12$ | $-44$ | |
| $(6)$, $\lambda=8$, native negative twist | $-729/4096$ | $+6$ | $-279$ | |
| $(6)$, $\lambda=8$, untwisted negative comparison | $-729/4096$ | $+6$ | $+279$ | |
| $(3,4)$, $(-16,1)$ | $-27/16$ | $+55$ | $+730$ | |
| $(3,4)$, $(-16,3)$ | $-1/48$ | $+103$ | $+275$ | |
| $(3,4)$, $(9,2)$ | $16/27$ | $-274$ | | $-398$ |
| $(2,5)$, $(1,-4)$ | $-3125/256$ | $+109$ | $+184$ | |
| $W1$, $C=1/28^4$ | $1/2401$ | $-111$ | $-153$ | |

For the twisted positive comparison the same $x_i=-4v_i/u_i^2$ formulas are used with $v_1v_2v_3=-1$ and $W^2=-\prod_i\Delta_i^-$. The product of the three minus signs and the source product sign cancel in $u$. For the untwisted negative comparison the product is $+1$ and the source equation is $W^2=+\prod_i\Delta_i^-$. Both comparisons use the same open conditions as the native negative case, and changing the cover sign changes the sum by the factor $\chi_2(-1)$. This completes the exact open-model and finite-field assertions. $\square$

The open isomorphisms commute with the deck involutions. Functoriality of mixed Hodge structures gives $W_4H^4(Z_u^{\circ\circ},\mathbb{Q})^-\cong W_4H^4(U_u^{\circ\circ},\mathbb{Q})^-$ [3]. Identifying all of $W_4H^4(U_u^{\circ\circ},\mathbb{Q})^-$ with the hypergeometric motive $M_u$ in characteristic zero remains open here for $(6)$, $(2,5)$, $W1$, and angular $(3,4)$. Such an identification requires control of boundary and compactification constituents as in the Euler-integral realization of Kelly–Voight [6], and of the summands from the degree-two angular pullback in $(3,4)$. The mixed Hodge module framework [8] supplies tools for a comparison of these constituents.

---

## 4. Proof of Theorem 1.3: $S_5$-Sign-Parity Calabi–Yau Quotients $Q_u^{(1)}$ and $Q_u^{(2)}$

On the `(2^5)` double cover $U_u^\circ : w^2 = \prod_{k=1}^5 (1 - x_k)$, $\prod_{k=1}^5 x_k = u$, the holomorphic $4$-form is $\Omega = \frac{1}{w} \frac{dx_1}{x_1} \wedge \frac{dx_2}{x_2} \wedge \frac{dx_3}{x_3} \wedge \frac{dx_4}{x_4}$. Any transposition $\sigma_{ij} \in S_5$ fixing $w$ negates $\frac{dx_1}{x_1} \wedge \cdots \wedge \frac{dx_4}{x_4}$ (using $\sum_{k=1}^5 \frac{dx_k}{x_k} = 0$ when $5 \in \{i, j\}$), so $\sigma_{ij}^* \Omega = -\Omega$. Since $M_u$ is generated by Picard–Fuchs derivatives of $\Omega$ with respect to $u$, every transposition acts as $-1$ on all of $M_u$.

1. **Parity vanishing:** If $S_\pm \subset U_u^\circ$ is pulled back from $(u_1 = x_1 + x_2, v_1 = x_1 x_2, x_3, x_4, x_5)$ with $w = \pm R(u_1, v_1, x_3, x_4, x_5)$ fixed by $\sigma_{12}$, then $\sigma_{12}$ preserves each sheet $S_+$ and $S_-$ as holomorphic subvarieties (hence preserves complex orientation), so $\sigma_{12}^*([S_+ - S_-]) = +[S_+ - S_-]$, which is orthogonal to the $(-1)$-eigenspace $M_u$.
2. **Canonical quotients $Q_u^{(1)}$ and $Q_u^{(2)}$:** Because $\tau^* \Omega = -\Omega$, the composite involutions $\sigma_{12}\tau$ and $\sigma_{34}\tau$ fix $\Omega$. Setting $u_1 = x_1 + x_2, v_1 = x_1 x_2, u_2 = x_3 + x_4, v_2 = x_3 x_4$ and introducing
   $$\rho_i := \frac{u_i^2 - 4 v_i}{1 - u_i + v_i} \;\Longleftrightarrow\; v_i = \frac{p_i}{q_i}, \qquad p_i := u_i^2 + \rho_i(u_i - 1), \qquad q_i := \rho_i + 4 \quad (i = 1, 2),$$
   direct algebraic verification (`search_quotient_elliptic.py`) establishes the exact identities
   $$1 - u_i + v_i = \frac{(u_i - 2)^2}{q_i}, \qquad u_i^2 - 4 v_i = \frac{\rho_i (u_i - 2)^2}{q_i}, \qquad \frac{\partial v_i}{\partial \rho_i} = -\frac{(u_i - 2)^2}{q_i^2}.$$
   Therefore $\frac{du_i \wedge dv_i}{(u_i^2 - 4 v_i) v_i} = -\frac{du_i \wedge d\rho_i}{\rho_i p_i}$. Setting $\widetilde{R}_2 := \frac{\rho_1 \rho_2 w}{(x_1 - x_2)(x_3 - x_4)}$ and $Y := p_1 p_2 \widetilde{R}_2$ (both strictly invariant under $\sigma_{12}\tau$ and $\sigma_{34}\tau$, while flipped by $\tau$), we obtain
   $$Y^2 = \rho_1 \rho_2\, p_1 p_2\,\big(p_1 p_2 - u q_1 q_2\big), \qquad \Omega = \frac{1}{w (x_1 - x_2)(x_3 - x_4)} \frac{du_1 \wedge dv_1}{v_1} \wedge \frac{du_2 \wedge dv_2}{v_2} = \frac{du_1 \wedge d\rho_1 \wedge du_2 \wedge d\rho_2}{Y}.$$
   Similarly, on $Q_u^{(1)} = U_u^\circ / \langle \sigma_{12}\tau \rangle$ with $\widetilde{R}_1 := \frac{\rho_1 w}{x_1 - x_2}$, we have $\widetilde{R}_1^2 = \rho_1 (1 - x_3)(1 - x_4)\big(1 - \frac{u q_1}{p_1 x_3 x_4}\big)$. Direct finite-field enumeration across all $12$ pairs $(p, u) \in \{11, 13, 17, 19\} \times \{-1/4, -1/1024, 2\}$ verifies `chi_full - BCM = 0` on all $24/24$ quotient comparisons ($Q_u^{(1)}$ and $Q_u^{(2)}$), and mapping the known `(2^5)` control surfaces at $u = -1/4$ and $u = -4$ recovers all $20$ $Q^{(1)}$ and $30$ $Q^{(2)}$ distinct-sheet realizations (`base_degree = 1, distinct = True`, signed difference $+4$ on $U$). $\square$

---

## 5. Numerical Period Census and Bounded Surface Searches

### 5.1 Denominators in the Period Census of the 15 DPVZ Fibers

We use the normalization of [1, Section 5, Table 3 and companion verifier]. For a family with hypergeometric exponents $\alpha_1,\ldots,\alpha_5$, let $\Pi(u)=(\Pi_0(u),\ldots,\Pi_4(u))$ be the row of periods in the cyclic MUM monodromy basis $e_k=M_0^k e_0$, $0\le k\le4$, used there. The conifold reflection in that lattice has the form $M_1=I-e_0e_0^T Q$ with $Q_{00}=2$ for the Euler pairing $Q$. In the period normalization of the companion code, put $d=24c_4$, where $Q_{ab}=2+c_2(b-a)^2+c_4(b-a)^4$ [1, Section 4.2], and set
$$G_\alpha(h)=\Gamma(1-h)^5\prod_{j=1}^5\frac{\Gamma(\alpha_j)}{\Gamma(\alpha_j-h)},\qquad
\Pi_k(u)=\frac{d}{(2\pi i)^4}[h^4]\left(
G_\alpha(h)e^{2\pi i k h}
\sum_{n\ge0}\frac{\prod_{j=1}^5(\alpha_j+h)_n}{(1+h)_n^5}\,u^{n+h}
\right).$$
The formula is first expanded near $u=0$ with $\arg u=0$ on the positive ray and $\arg u=\pi$ on the negative ray, and is continued on the same branch for larger negative $u$. Here $(a)_n$ is the rising factorial. For each row, $v$ is the primitive integer column from [1, Table 3] in this basis, selected by the numerical period relations $\Pi(u)v\approx0$ and $(\vartheta\Pi(u))v\approx0$, where $\vartheta=u\,d/du$. For example, at $u=-27$ it is $(329,-392,330,-152,29)^T$. The tabulated number is the reconstructed rational target for $(\pi^2(\vartheta^2\Pi)(u)v)^2$ in this normalization, and $d_T$ denotes the candidate Tate square class of [1, Section 5.1]. The primitive vectors refer to the monodromy lattice used in [1].

Table 5.1 records the denominator pattern among these rational targets. The censused period squares are empirical arithmetic observations in the chosen period and lattice normalization. The numerical bounds in [1] enclose the candidate targets. Exact equalities of periods and any relationship between denominator primes and surface genus remain open.

| Group | Family | $u$ | $d_T$ | $D_{\mathrm{Asai}}$ | $(\pi^2(\vartheta^2\Pi)(u)v)^2$ | $\sqrt{\text{denom}}$ | Status / Surface Geometry |
|---|---|---:|---:|---:|---:|---:|---|
| **Denom $1$ ($6/6$ proved)** | `(2^5)` | $-1/4$ | $1$ | $5$ | $4096$ | $1$ | **Proved [1]**, open rational surface (birational to $\mathbb{P}^1\times\mathbb{P}^1$) |
| | `(2^5)` | $-4$ | $1$ | $5$ | $1024$ | $1$ | **Proved [1]**, open rational surface (birational to $\mathbb{P}^1\times\mathbb{P}^1$) |
| | `(2,2,4)` | $1/16$ | $1$ | $15$ | $4096$ | $1$ | **Proved [1]**, open rational surface (birational to $\mathbb{P}^1\times\mathbb{P}^1$) |
| | `(2,2,2,3)` | $27/64$ | $1$ | $37$ | $331776$ | $1$ | **Proved [1]**, open rational surface (birational to $\mathbb{P}^1\times\mathbb{P}^1$) |
| | `(2,2,2,3)` | $-27$ | $1$ | $7$ | $1296$ | $1$ | **Proved (Thm. 1.1)**, open rational surface (birational to $\mathbb{P}^1\times\mathbb{P}^1$) |
| | `(3,4)` | $-27/16$ | $1$ | $43$ | $20736$ | $1$ | **Proved [1]**, open rational surface (birational to $\mathbb{P}^1\times\mathbb{P}^1$) |
| **Odd prime $\ge 5$ ($9$ fibers)** | `(2^5)` | $-1/1024$ | $1$ | $41$ | $1048576/25$ | $5$ | Open |
| | `(2^5)` | $-1024$ | $1$ | $41$ | $1024/25$ | $5$ | Open ($\mathbb{Q}$-isomorphic to $-1/1024$) |
| | `(6)` | $-729/4096$ | $1$ | $193$ | $1327104/25$ | $5$ | Open |
| | $\Phi_2\Phi_4\Phi_6$ | $-1/1024$ | $3$ | $123$ | $49152/25$ | $5$ | Open |
| | `(3,4)` | $-1/48$ | $1$ | $3$ | $1679616/49$ | $7$ | Open |
| | `(2,5)` | $-3125/256$ | $1$ | $69$ | $25600/49$ | $7$ | Open |
| | `W1` ($\Phi_2\Phi_8$) | $1/2401$ | $7$ | $42$ | $16807/400$ | $20$ | **Yang–Zhang [9]**, elliptic-ruled surface (birational to $E\times\mathbb{P}^1$) |
| | `(6)` | $729/15625$ | $1$ | $19$ | $1265625/784$ | $28$ | Open |
| | `(6)` | $-1/512000$ | $5$ | $129$ | $51200000/3969$ | $63$ | Open |

The six denominator-$1$ rows have geometric proofs by open rational surfaces. In each of the other nine rows, the reconstructed target has an odd prime factor at least $5$ in its denominator.

### 5.2 Calibration on Yang–Zhang's Elliptic-Ruled Surface, Verified Binomial-Power Laurent Models, and Bounded Obstruction Searches
As a positive calibration for odd-denominator fibers, our scripts (`search_quotient_elliptic.py` and `search_yz_binary.py`) independently verify Yang–Zhang's explicit elliptic-ruled surface used in their proof of Guillera's formula [5]. The surface birational to $E \times \mathbb{P}^1$ ($E : h^2 = s(2s^2 - 3s + 2)$) lies on the binomial-power Laurent double cover $y^2 = (1 - a^4)(1 - \tau a(x_1 + x_2 + x_3 + x_4))$ ($\prod x_i = 1$, $\tau = 1/28$, rescaled from [9, §4, Proposition 4.6]) for `W1` at $u = 1/2401$: the reciprocal binary-octic resultant uniquely recovers $E$ and $\tau = 1/28$, the square identity $28 s^3 A P^2 - h A^2 t^8 - s^4 h A^2 + s^4 h (t+1)^8 + h(t+s)^8 = 2 D \widehat{Q}^2 \pmod{E}$ holds identically, and the two limiting transverse intersections yield signed deck difference $+4$.

To test whether analogous binomial-power Laurent double covers admit low-degree rational or elliptic-ruled surfaces at the remaining denominator-$5$ and denominator-$7$ fibers, we construct and verify three new explicit binomial-power models (`search_yz_binary.py`):
- **$Y_1$ ($\Phi_2\Phi_4\Phi_6$ at $u = -1/1024$):** $y^2 = \big(1 + \frac{u^2}{12}(x_1 + x_2 + x_3)\big)\big(1 - \frac{1}{8 u^3}(z + z^{-1})\big)$ ($x_1 x_2 x_3 = 1$, hypergeometric argument $108 a^3 b^2$, degree-$6$ quotient);
- **$Y_2$ (`(2^5)` at $u = -1/1024, -1/4$):** $y^2 = \big(1 + \frac{u}{256}\big)\big(1 - \frac{1}{256 u}\prod_{j=1}^3 \frac{(1+x_j)^2}{x_j}\big)$ (hypergeometric argument $64 a b$, explicit degree-$8$ rational map to the Euler model $U_u^\circ$ quotiented by the three reciprocal involutions $(x_j \mapsto x_j^{-1}, y \mapsto -y)$);
- **$Y_3$ (`(2, 5)` at $u = -3125/256$):** $y^2 = 1 + \frac{1}{256}(x_1 + x_2 + x_3 + x_4 + x_5)^5$ ($\prod_{j=1}^5 x_j = 1$, hypergeometric argument $3125 a$, degree-$5$ quotient to the Dwork quintic pencil).

All $21$ symbolic constant-term coefficients through $n=6$ agree with the corresponding hypergeometric coefficients. All $20$ finite-field quotient character sums ($p\in\{11,13,17,19\}$) match exact BCM traces (`Y1`: $8/8$, `Y2`: $8/8$, `Y3`: $4/4$). Across two complementary bounded searches—$14{,}490$ rational and genus-$\le 1$ pencils on $Q^{(1)}, Q^{(2)}$, and all four $3$-factor mirror models (`search_quotient_elliptic.py`), plus $2{,}078$ reduced quartic pencils and moving cross-ratio discriminant gcds on $Y_2$, $108$ $F_1$-pencils and $864$ matched $F_1 \cdot F_2$ tests on $Y_1$, and $54$ even conic slices and named Dwork line/conic families (Deligne genus-$9$, van Geemen genus-$1$ deforming across all $a_0$, Wiman, and Walcher genus-$6$) on $Y_3$ (`search_yz_binary.py`)—no hard-fiber candidate passed the distinct-sheet, rank-$2$, nonconstant-coordinate and symbolic fiber-isolation tests. These certificates leave unrestricted low- and higher-degree ansätze open and motivate higher-degree or higher-genus constructions beyond the tested catalogs.

---

## 6. Reproducibility and Supplementary Artifact Manifest

The standalone supplementary archive `supplement.zip` contains four self-contained verification scripts and their exact logged outputs, replayable on CPU from a fresh extraction with the prerequisites listed in the archive's `README.md`.

1. `verify_6th_fiber_2223_m27.py` $\to$ `verify_6th_fiber_2223_m27.out`: certifies Theorem 1.1 (exact surface identities, closed graph, unique splitting $\operatorname{disc}_s(Q_u)$, guarded Arb fixed-fiber slit avoidance and family transport to $u=-1/10000$ for Config A and Config B, exact degree-$192$ `Singular`/`FLINT` resultants, Sturm real-root isolation, $94$-digit sheet signs, signed counts $(-4, +4, -8)$, and $\mathbb{F}_7, \mathbb{F}_{13}$ BCM cross-checks).
2. `search_mirror_z.py` $\to$ `search_mirror_z.out`: certifies Theorem 1.2 (exact characteristic-zero forward/inverse maps, Jacobians, branch-square identities, and $18$ finite-field `(Z, U_mult)` trace identities across `(6)`, `(3, 4)`, `(2, 5)`, and `W1`).
3. `search_quotient_elliptic.py` $\to$ `search_quotient_elliptic.out`: certifies Theorem 1.3 ($Q_u^{(1)}, Q_u^{(2)}$ identities, $24/24$ exact BCM quotient matches, $20$ $Q^{(1)}$ and $30$ $Q^{(2)}$ control maps) plus Yang–Zhang `W1` calibration and the $14{,}490$-pencil bounded search.
4. `search_yz_binary.py` $\to$ `search_yz_binary.out`: certifies Section 5.2 ($Y_1, Y_2, Y_3$ constant-term checks $21/21$, quotient BCM matches $20/20$, degree-$8$ $Y_2 \to U$ quotient map, `W1` octic resultant calibration, and bounded quartic/sextic/Dwork searches).

Run `bash run_all.sh` in the extracted directory to replay the four scripts and verify the certificates. The archive's `README.md` records SHA-256 checksums of the scripts, runner, and replay logs.

| Standalone script | SHA-256 |
| --- | --- |
| `search_mirror_z.py` | `834f192feb93ff9ecf3e9271457ca410ec4a8de1c023a9ccde5c6fb74243b344` |
| `search_quotient_elliptic.py` | `79df43777f27631c18abe2d308b2425149dfd0c088e5a96580936cebb38d8ffc` |
| `search_yz_binary.py` | `100b052a022bd1b6af70db5333b3375db8e16e476ae41a6478784c764cf5b4cd` |
| `verify_6th_fiber_2223_m27.py` | `e896280f1494982574298a7f05757dbc975e4d29ff58e4105d1a0f00dfd08ea6` |

The SHA-256 of `supplement.zip` is `6d474296656fb2a8edc5b367f3416bf9c0de9c0c49c6fe12a12ef2ccf57f30a5`.

---

## References

- **[1]** *Unconditional Proof of the Rational Hodge Conjecture for Four Hypergeometric Calabi–Yau Fourfold Families at Five Special Fibers via Explicit Rational Surfaces*, `r/hodge_conjecture`, paper `hodge_conjecture_312` (2026).
- **[2]** F. Beukers, H. Cohen, and A. Mellit, *Finite hypergeometric functions*, Pure Appl. Math. Q. **11** (2015), 559–589.
- **[3]** P. Deligne, *Théorie de Hodge II, III*, Publ. Math. IHÉS **40** (1971), 5–57; **44** (1974), 5–77.
- **[4]** L. Dembélé, A. Panchishkin, J. Voight, and W. Zudilin, *Special hypergeometric motives and their $L$-functions: Asai recognition*, Exp. Math. **31** (2022), 1278–1290 (arXiv:1906.07384).
- **[5]** J. Guillera, *About a new kind of Ramanujan-type series*, Exp. Math. **12** (2003), 507–510.
- **[6]** T. L. Kelly and J. Voight, *Hypergeometric motives from Euler integral representations*, J. Lond. Math. Soc. (arXiv:2412.03257).
- **[7]** M. Kerr, *Three vignettes on hypergeometric normal functions*, arXiv:2602.04128 (Feb 2026).
- **[8]** M. Saito, *Mixed Hodge modules*, Publ. RIMS **26** (1990), 221–333.
- **[9]** Y. Yang and Y. Zhang, *Proof of a conjectural formula of Guillera for $1/\pi^2$*, 2026 (hexagonmath.org/pdf/2611.00880).
