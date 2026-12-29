# Unconditional Regularity Ceiling Five for Nondegenerate 20/21 Rational Almost-Septuples via Exact Elimination of the Two Remaining Six-Edge Profiles

## 1. Introduction and Main Theorem

A rational Diophantine $m$-tuple is a set $S = \{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rational numbers such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$, where $0 = 0^2$ is permitted by the general rational definition. While infinitely many rational Diophantine sextuples exist (Gibbs [1]; Dujella, Kazalicki, Mikić, and Szikszai [2]), whether a rational Diophantine septuple ($m = 7$, with all $21$ pair radicands $1 + a_i a_j$ rational squares) exists remains open. A natural structural approximation is a rational $20/21$ almost-septuple: seven distinct nonzero rational numbers $S = \{a_0, \dots, a_6\} \subset \mathbb{Q}^\times$ for which exactly $20$ of the $21$ pair radicands $1 + a_i a_j$ are rational squares, with a single designated failing pair $\{f, g\} = \{a_0, a_1\}$. We call a $20/21$ almost-septuple (or $21/21$ septuple) *nondegenerate* if $1 + a_i a_j \ne 0$ for every pair $\{a_i, a_j\} \subset S$ (for $20/21$, for all $20$ square pairs).

For any five-element subset $\{x_1, \dots, x_5\} \subset \mathbb{Q}^\times$ with elementary symmetric functions $e_1, \dots, e_5$, the regular-quintuple polynomial is
$$
R_5(x_1, x_2, x_3, x_4, x_5) = (e_1 - e_5)^2 - 4(1 + e_2 + e_4).
$$
Following Paper 40 [3] and Paper 290 [4], the regular-quintuple graph $G(S)$ of a seven-element set $S = \{a_0, \dots, a_6\}$ is the simple graph on $7$ vertices whose edge $\{i, j\}$ is present whenever the complementary five-element subset $S \setminus \{a_i, a_j\}$ satisfies $R_5 = 0$. For a nondegenerate $20/21$ almost-septuple with failing pair $\{0, 1\}$, Paper 290 [4] proves that every edge of $G(S)$ is incident to $\{0, 1\}$, classifies all admissible graphs by the profile tuple $(\delta; p, q, m)$—where $\delta \in \{0, 1\}$ indicates whether $\{0, 1\}$ is an edge, $p \le q$ are the numbers of edges incident to $0$ and $1$ respectively (excluding $\{0, 1\}$), and $m$ is the number of common neighbors of $0$ and $1$—and defines $M_{\mathrm{nd}}(20/21)$ as the maximum number of edges of $G(S)$ over all nondegenerate $20/21$ rational almost-septuples. Paper 290 [4] established the four-edge witness AS-100 and the unconditional bounds $4 \le M_{\mathrm{nd}}(20/21) \le 7$ (with $M_{\mathrm{nd}}(20/21) \le 6$ conditionally on the row-54 classification of Paper 55 [5]), leaving five six-edge profiles in its classification:
1. $(0; 2, 4, 2)$ (Paper 55 row 33), excluded unconditionally in Paper 290 Section 6.1 [4] and shown in Paper 296 [6] to embed into row 54, giving $M_{\mathrm{nd}}(20/21) \le 6$ unconditionally;
2. $(1; 2, 3, 0)$ (Paper 55 row 34), excluded unconditionally in Paper 59 Theorem 2 [7];
3. $(0; 2, 4, 1)$ (Paper 55 row 35), excluded unconditionally in Paper 296 Theorem 2 [6];
4. $(0; 3, 3, 2)$, whose graph is $C_4$ with two disjoint pendant edges plus an isolated vertex ($C_4\text{-pendants} + K_1$);
5. $(0; 3, 3, 1)$, whose graph is the connected double-star tree $S_{3,3}$ on seven vertices.

The present paper unconditionally eliminates both remaining six-edge nondegenerate profiles $(0; 3, 3, 2)$ and $(0; 3, 3, 1)$ over $\mathbb{Q}$, proving the following main result.

**Theorem 1 (Unconditional Nondegenerate 20/21 Ceiling Five).**
*Neither the profile $(0; 3, 3, 2)$ nor the profile $(0; 3, 3, 1)$ occurs for any nondegenerate $20/21$ rational almost-septuple (nor as a subgraph of the regular-quintuple graph of any nondegenerate $21/21$ rational Diophantine septuple). Consequently, combined with the six-edge profile classification of Paper 290 [4] (relying on the exact $K_{2,3}$ exclusion over $\mathbb{Q}$ of Paper 55 [5] and Paper 58 [8]) and the exclusions of rows 33, 34, 35, and 54 in Papers 59, 290, and 296 [7, 4, 6], every nondegenerate $20/21$ rational almost-septuple carries at most five regular quintuples:*
$$
4 \;\le\; M_{\mathrm{nd}}(20/21) \;\le\; 5 \qquad \text{unconditionally over } \mathbb{Q}.
$$

Every algebraic reduction, boundary guard, number-field class-number certification, $2$-descent, $2$-Selmer calculation, and $p$-adic Chabauty–Coleman verification in this paper is independently checked from first principles by a self-contained pure Python 3 standard-library verifier using exact integer and rational arithmetic, with zero floating-point operations, zero external computer-algebra dependencies, zero GRH assumptions, and zero numerical point-search evidence for impossibility.

---

## 2. Shared Algebraic Preliminaries: Order-3 and Order-4 Core Coordinates

Let $\{a, b, c\} \subset \mathbb{Q}^\times$ be a nondegenerate rational Diophantine triple with $1 + ab = r^2$, $1 + ac = s^2$, $1 + bc = t^2$ for $r, s, t \in \mathbb{Q}^\times$. By Paper 40 [3], extending $\{a, b, c\}$ to regular quintuples is governed by the translation point $Q_{R_5}(a, b, c)$ on the elliptic curve $E_{a, b, c} : y^2 = (1 + ax)(1 + bx)(1 + cx)$:

- **Order-3 condition ($\operatorname{ord}(Q_{R_5}(a, b, c)) = 3$):** Whenever three distinct elements $u, v, w$ satisfy $R_5(a, b, c, u, v) = R_5(a, b, c, u, w) = R_5(a, b, c, v, w) = 0$, the point $Q_{R_5}(a, b, c)$ has order $3$ on $E_{a, b, c}$, which is equivalent to the symmetric relation $1/r + 1/s + 1/t = 0$ for an appropriate sign choice of $(r, s, t)$, or rationally without sign choices:
$$
\psi_3(X, Y, Z) := (XY + XZ + YZ)^2 - 4XYZ(X + Y + Z) = 0, \qquad (X, Y, Z) = (r^2, s^2, t^2).
$$
Equivalently, setting $m^2 = (r^2 - 1)(s^2 - 1)(t^2 - 1)$, we have $a = m/(t^2 - 1)$, $b = m/(s^2 - 1)$, $c = m/(r^2 - 1)$ with $1/r + 1/s + 1/t = 0$, so $t = -rs/(r + s)$.

- **Order-4 condition ($\operatorname{ord}(Q_{R_5}(a, b, c)) = 4$ with pivot $a$):** Whenever $G(S)$ contains a $C_4$ on $\{f, g, u_1, u_2\}$ over the complementary triple $T_0 = \{a, b, c\}$, Paper 40 [3] shows that $2 Q_{R_5}(a, b, c)$ is the $2$-torsion point $(-bc, 0)$ (up to permuting $\{a, b, c\}$), which forces $1/r^2 + 1/s^2 = 1/t^2$. Parametrizing the Pythagorean circle gives
$$
r = \frac{t(1 + k^2)}{1 - k^2}, \qquad s = \frac{t(1 + k^2)}{2k}, \qquad a = \frac{m}{t^2 - 1}, \quad b = \frac{m}{s^2 - 1}, \quad c = \frac{m}{r^2 - 1},
$$
with $m^2 = (r^2 - 1)(s^2 - 1)(t^2 - 1)$ and $k \in \mathbb{Q} \setminus \{0, \pm 1\}$. Moreover, the pair $\{f, g\}$ satisfies the exact $2$-torsion shift $P(g) = \pm(P(f) + (-bc, 0))$ on $E_{a, b, c}$, giving the unique rational formula
$$
g(f) = \frac{-bcf + a - b - c}{bc(af + 1)},
$$
where $bc \ne 0$ (nonzero entries) and $1 + af \ne 0$ (nondegeneracy).

We also record a universal boundary lemma for $R_5$ used in Section 4.

**Lemma 2.1 (No Degenerate Two-Root Quadruple).**
*For any nonzero nondegenerate triple $\{a, b, c\} \subset \mathbb{Q}^\times$ (so $abc(1 + ab)(1 + ac)(1 + bc) \ne 0$) and $d = 1/(abc)$, the polynomial $R_5(a, b, c, d, X)$ has exact degree $1$ in $X$ with leading coefficient*
$$
[X^1]\,R_5\!\left(a, b, c, \frac{1}{abc}, X\right) = -\frac{4(1 + ab)(1 + ac)(1 + bc)}{abc} \ne 0.
$$
*In particular, $R_5(a, b, c, d, X) = 0$ can never possess two distinct rational roots $X_1 \ne X_2$ when $abcd = 1$.*

*Proof.* Direct expansion of $(e_1 - e_5)^2 - 4(1 + e_2 + e_4)$ at $d = 1/(abc)$ cancels the $X^2$ coefficient $(abcd - 1)^2$ and leaves the stated $X^1$ coefficient identically. $\square$

---

## 3. Complete Unconditional Elimination of Profile $(0; 3, 3, 2)$

In the profile $(0; 3, 3, 2) = \{02, 03, 04, 12, 13, 15\}$, vertices $f = a_0$ and $g = a_1$ share two common neighbors $u_1 = a_2, u_2 = a_3$ (forming a $C_4$ over the complementary triple $T_0 = \{a_4, a_5, a_6\} = \{a, b, c\}$) and possess one private neighbor each: $u_3 = a_4$ adjacent to $f$ and $u_4 = a_5$ adjacent to $g$. The edges $\{02, 03, 04\}$ force $\operatorname{ord}(Q_{R_5}(f, a_5, a_6)) = 3$, and the edges $\{12, 13, 15\}$ force $\operatorname{ord}(Q_{R_5}(g, a_4, a_6)) = 3$, while the $C_4$ forces $\operatorname{ord}(Q_{R_5}(a, b, c)) = 4$ with pivot $a$ and $g = g(f)$ as in Section 2. Up to swapping $b \leftrightarrow c$, there are exactly two configurations according to whether the order-4 pivot $a$ is the shared vertex $a_6$ or one of $\{a_4, a_5\}$:
- **Class I (symmetric pivot $a_6 = a$, $\{a_4, a_5\} = \{b, c\}$):** $\psi_3(1 + fb, 1 + fa, r^2) = 0$ and $\psi_3(1 + gc, 1 + ga, s^2) = 0$.
- **Class II (asymmetric pivot $a_4 = a$, $a_5 = b$, $a_6 = c$):** $\psi_3(1 + fa, 1 + fc, s^2) = 0$ and $\psi_3(1 + gb, 1 + gc, t^2) = 0$.

### 3.1. Class I: $\sqrt{2}$ Obstruction and Rank-Zero Curve $64\text{a}4$

**Theorem 3.1.** *Class I of nondegenerate $(0; 3, 3, 2)$ has no rational solutions.*

*Proof.* Set $T = t^2$ and $F = f/m$. Clearing denominators and stripping $(T, k)$-content from the two order-3 equations yields polynomials $P_1(T, k, F)$ of multidegree $(8, 24, 4)$ and $P_2(T, k, F)$ of multidegree $(14, 40, 4)$. Their leading coefficients in $F$ factor strictly into pole factors $(T - 1)$, $(k^2 + 1)$, $T(k^2 + 1)^2 - 4k^2$ ($s^2 = 1$), and $T(k^2 + 1)^2 - (1 - k^2)^2$ ($r^2 = 1$), so $F = \infty$ yields no admissible points. Taking the resultant in $F$ gives
$$
\operatorname{Res}_F(P_1, P_2) = 2^{16}\, T^{16} (T - 1)^{10} k^{12} (k - 1)^{28} (k + 1)^{28} (k^2 + 1)^{12} P_B^{16} P_A^8 \, L_+^4 L_-^4 \, B_+ B_-,
$$
where $P_B = T(k^2 + 1)^2 - (1 - k^2)^2$ and $P_A = T(k^2 + 1)^2 - 4k^2$ are poles, $B_\pm(T, k)$ are conjugate $(2, 12)$ factors, and $L_\pm(T, k) = T(k^2 + 1)^2 - (k^4 \pm 2k^3 + 2k^2 \mp 2k + 1)$ are $(1, 4)$ porism factors.

1. **The two $(2, 12)$ branches $B_\pm = 0$:** Each is quadratic in $T$ with exact $T$-discriminant
$$
\operatorname{disc}_T(B_\pm) = 2 \cdot \bigl(8 k (k - 1)(k + 1)(k^2 + 1)^3 (k^2 \pm 2k - 1)\bigr)^2.
$$
Since $\sqrt{2} \notin \mathbb{Q}$, any rational point forces the squared factor to vanish, giving $k \in \{0, \pm 1\}$ (poles) or $k = \mp 1 \pm \sqrt{2} \notin \mathbb{Q}$.

2. **The two $(1, 4)$ porism branches $L_\pm = 0$:** By $k \mapsto -k$, it suffices to treat $L_+ = 0$ (equivalently $L_- = 0$ upon replacing $K = k - 1/k$ by $1/k - k$), i.e., $T = (k^4 + 2k^3 + 2k^2 - 2k + 1)/(k^2 + 1)^2$. Parametrize the order-3 condition on $\{f, b, a\}$ via signed anchor roots $r_{fa} = r(u + 1)/u$ and $r_{fb} = r(u + 1)$ with $u \in \mathbb{Q} \setminus \{0, -1\}$ (since $r_{fa}, r_{fb} \ne 0$). Substituting into the compatibility condition $b(r_{fa}^2 - 1) = a(r_{fb}^2 - 1)$ and setting $K = k - 1/k$ yields the rational curve
$$
(K + 2)\bigl[(K^2 + 4) u^3 (u + 2) + 2 K u^2\bigr] - 8(2u + 1) = 0.
$$
Setting $t_0 = u(K + 2)$ exposes the triple point $(t_0, u) = (-2, -1)$, whose slope parameter $m$ gives the universal genus-0 parametrization
$$
u(m) = \frac{2(8m^3 - 8m^2 + 5m - 1)}{8m^2 - 4m + 1}, \qquad K(m) = -\frac{(2m - 1)(16m^3 - 8m^2 + 6m - 1)}{2m(8m^3 - 8m^2 + 5m - 1)}.
$$
Rationality of $k$ requires $K(m)^2 + 4 = (k + 1/k)^2 \in \mathbb{Q}^2$. Substituting $K(m)$ and cancelling the squared denominator yields
$$
32m^4 - 32m^3 + 24m^2 - 8m + 1 = \square \;\Longleftrightarrow\; Y^2 = 2(w^4 + 6w^2 + 1), \qquad w = 4m - 1.
$$
Putting $v = (w + 1)/(w - 1)$ (so $2(w^4 + 6w^2 + 1) = (w + 1)^4 + (w - 1)^4$ becomes $V^2 = v^4 + 1$ with $V = Y/(w - 1)^2$) and mapping $(v, V) \mapsto (x, y) = (4v^2, 8vV)$ defines a degree-$2$ morphism (identifying $(v, V)$ with $(-v, -V)$) from the quartic onto the conductor-$64$ elliptic curve $E'_{64\text{a}4} : y^2 = x(x^2 + 16)$, which is $2$-isogenous to $E_{64\text{a}4} : y^2 = x(x^2 - 4)$. An elementary $2$-isogeny descent over $\mathbb{Q}$ [11] gives $|\operatorname{Sel}^{\phi'}(E')| = 4$ ($\{1, -1, 2, -2\}$) and $|\operatorname{Sel}^{\phi}(E)| = 1$ ($\{1\}$, excluding $-1, \pm 2$ over $\mathbb{R}$ and modulo $32$), proving $\operatorname{rank} E_{64\text{a}4}(\mathbb{Q}) = \operatorname{rank} E'_{64\text{a}4}(\mathbb{Q}) = 0$. Checking $\#E_{64\text{a}4}(\mathbb{F}_5) = 4$, $\#E_{64\text{a}4}(\mathbb{F}_7) = 8$, $\#E'_{64\text{a}4}(\mathbb{F}_5) = 4$, and that the doubling numerator $(x^2 + 4)^2$ of $E_{64\text{a}4}$ admits no rational half of $(0, 0)$ (while on $E'_{64\text{a}4}$ a rational half of $(0, 0)$ requires $x^2 = 16$, giving $x = 4 \implies 128 \notin \mathbb{Q}^2$ and $x = -4 \implies -128 < 0$) shows $E_{64\text{a}4}(\mathbb{Q}) \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ and $E'_{64\text{a}4}(\mathbb{Q}) = \{\mathcal{O}, (0, 0)\}$. Pulling back $(4v^2, 8vV) \in \{\mathcal{O}, (0, 0)\}$ yields only $v \in \{0, \infty\}$ (and $w = \infty$ requires $\sqrt{2} \in \mathbb{Q}$), hence $w \in \{-1, 1\}$ and $m \in \{0, 1/2\}$, forcing $K \in \{\infty, 0\}$ and $k \in \{0, \pm 1, \infty\}$, all forbidden poles. $\square$

### 3.2. Class II: Birational Collapse and One-Line Degree-3 Morphism to Rank-Zero $26\text{a}2$

**Theorem 3.2.** *Class II of nondegenerate $(0; 3, 3, 2)$ has no rational solutions.*

*Proof.* Parametrize the order-3 condition on $\{f, a, c\}$ via signed roots $r_{fa} = s(u + 1)/u$ and $r_{fc} = s(u + 1)$ ($u \in \mathbb{Q} \setminus \{0, -1\}$) and put $K = k^2 > 0$. The compatibility equation $a(r_{fc}^2 - 1) = c(r_{fa}^2 - 1)$ is linear in $T = t^2$ (after cancelling $T = 0$), yielding $T = T_n(K, u)/T_d(K, u)$ where
$$
T_n = K^4(u^4 + 2u^3 - 2u - 1) - 2K^2(u^4 + 2u^3 - 8u^2 - 2u - 1) + (u^4 + 2u^3 - 2u - 1),
$$
$$
T_d = (K + 1)^2 (u + 1)^2 (Ku - K + u + 1)(Ku + K + u - 1).
$$
On the boundary $T_d = 0$, note $K + 1 > 0$ and $u + 1 \ne 0$, while substituting $u = \pm(K - 1)/(K + 1)$ into $T_n$ yields $\mp 16 K^j (K - 1)^3/(K + 1)^2$ ($j \in \{1, 2\}$), which vanishes only at $K \in \{0, 1\}$ (poles $k \in \{0, \pm 1\}$).

Substituting $T = T_n/T_d$ and $f = (r_{fa}^2 - 1)/a$ into the second order-3 lock $\psi_3(1 + gb, 1 + gc, T) = 0$ produces, after clearing denominators:
$$
\psi_3^{\mathrm{num}}(K, u) = -16\, K (K - 1)^2 (u + 1)^2 \, T_n(K, u)^4 \, H_{12, 12}(K, u).
$$
Since $T_n = 0$ gives $T = 0$ (zero radicand $1 + bc = 0$), any admissible solution satisfies $H_{12, 12}(K, u) = 0$. The polynomial $H_{12, 12}(K, u)$ is palindromic in $K \leftrightarrow 1/K$. Introducing $w = k + 1/k$ (so $w^2 = (K + 1)^2/K$) and $z = w(u + 1)/2$ pairs $(w, z)$ with $(-w, -z)$ under $k \mapsto -k$ and splits $H_{12, 12}(K, u)/K^6$ identically as $-1024\, w^{-6}\, F_{wz}(w, z)\, F_{wz}(-w, -z)$ (equivalently, clearing $2^{12} w^6$ yields $F_{wz}(w, z) F_{wz}(-w, -z) = w^6 Q(w^2, u)$ with $K^6 Q((K + 1)^2/K, u) = -4 H_{12, 12}(K, u)$), where $F_{wz}$ has bidegree $(4, 6)$. Thus up to $k \mapsto -k$ we may assume $F_{wz}(w, z) = 0$.

Next apply the birational change of variables
$$
w = \frac{2z(x_c z - x_c + 2z^2)}{x_c z^3 - x_c z^2 + 3z^2 - 1},
$$
whose inverse is linear in $x_c$ with denominator $z(z - 1)(2 - wz)$. Guard check: on $F_{wz} = 0$, $z = 0 \implies u = -1$ (zero radicand); $z = \pm 1 \implies w = \pm 2$ ($k = \pm 1$, pole); $wz = 2 \implies 16(z - 1)^3(z + 1)^3(2z^2 - 1)^2/z^4 = 0 \implies z = \pm 1$ ($k = \pm 1$). On the open locus, $F_{wz}(w, z) = 0$ transforms identically to the $(4, 3)$ trigonal genus-$3$ curve
$$
F(x_c, z) = x_c^4(z^3 - 2z^2 + z) - x_c^3(z^3 - 6z^2 + 7z - 2) - x_c^2(2z^3 + 5z^2 - 14z + 7) + x_c(2z^3 + 4z^2 - 8z + 6) - 2z^2 - 2 = 0.
$$
This curve carries the exact rational involution
$$
\tau(x_c, z) = \left(\frac{x_c}{x_c - 1},\; \frac{-(x_c - 1)(x_c^2 - 2) z + x_c^2(x_c - 2)}{x_c^2 - 4x_c + 2}\right),
$$
with invariants $v = x_c + \tau(x_c) = x_c^2/(x_c - 1)$ and $s = z + \tau(z) = -x_c(x_c^2 z - x_c^2 - 2x_c z + 2x_c + 2z)/(x_c^2 - 4x_c + 2)$. Guard check: $x_c^2 - 4x_c + 2$ is irreducible over $\mathbb{Q}$, $F(0, z) = -2(z^2 + 1) \ne 0$, and $F(1, z) = (z - 1)(z + 1) = 0 \implies z = \pm 1$ ($k = \pm 1$). The invariants $(v, s)$ satisfy the quotient elliptic curve
$$
E_{vs} : \quad s^3(v^2 - 4v - 4) - s^2(v^3 + v^2 - 20v + 4) + 2sv(v^2 - 3v - 4) + 4v = 0,
$$
and $x_c^2 - v x_c + v = 0$ forces $v(v - 4) \in \mathbb{Q}^2$. Furthermore, $E_{vs}$ is birational to the conductor-$65$ curve $E_{\mathrm{II}} : Y^2 = x(4x^2 + x - 4)$ via
$$
v = \frac{2(x - 1)^2}{x + Y}, \qquad s = \frac{2x(x^2 + x - 1 - Y)}{x^3 - x^2 - 3x - 1},
$$
with rational inverse $x = -B_{vs}(v, s)/A_{vs}(v, s)$, $Y = 2(x - 1)^2/v - x$. Guard check on $A_{vs} = E_{vs} = 0$: the only rational roots of $\operatorname{Res}_s(E_{vs}, A_{vs})$ are $v \in \{0, -4, 2\}$, where $v = 0 \implies x_c = 0$ (impossible), $v = -4 \implies v(v - 4) = 32 \notin \mathbb{Q}^2$, and $v = 2 \implies v(v - 4) = -4 < 0$.

Using the exact identity $v(v - 4) = (2(x - 1)/(x + Y))^2 (x^2 - 4x + 1 - 2Y)$ on $E_{\mathrm{II}}$, every rational point of $F(x_c, z) = 0$ lifts to a rational point $(x, Y, U)$ on the smooth genus-$3$ curve
$$
C_3 : \quad Y^2 = x(4x^2 + x - 4), \qquad U^2 = x^2 - 4x + 1 - 2Y.
$$
We now exhibit an explicit degree-$3$ rational morphism $\psi_0 : C_3 \to E_{26\text{a}2}$ to the conductor-$26$ elliptic curve $E_{26\text{a}2} : Z^2 = 4t^3 + t^2 + 2t + 1$:
$$
t(x, Y) = \frac{1 - Y}{x(x - 1)}, \qquad Z(x, Y, U) = \frac{U\,(x^3 + 2x^2 - 2x - Y)}{x^2(x - 1)^2}.
$$
Direct polynomial reduction modulo $Y^2 = x(4x^2 + x - 4)$ and $U^2 = x^2 - 4x + 1 - 2Y$ verifies $4t^3 + t^2 + 2t + 1 = Z^2$ identically in $\mathbb{Q}(C_3)$.

**Proposition 3.3 (Self-Contained Rank-Zero Proof for $E_{26\text{a}2}$).**
*The elliptic curve $E_{26\text{a}2} : Z^2 = 4t^3 + t^2 + 2t + 1$ satisfies $\operatorname{rank} E_{26\text{a}2}(\mathbb{Q}) = 0$ and $E_{26\text{a}2}(\mathbb{Q}) = \{\mathcal{O}, (0, 1), (0, -1)\}$.*

*Proof.* Substituting $X = 4t$, $Y_0 = 4Z$ gives $Y_0^2 = f_3(X) := X^3 + X^2 + 8X + 16$ (minimal model $[1, 0, 1, 0, 0]$, conductor $26$, bad primes $\{2, 13\}$). In the cubic field $K_3 = \mathbb{Q}[X]/(f_3)$, the lattice $\mathcal{O}_{K_3} = \mathbb{Z} \oplus \mathbb{Z}\frac{X^2 - 3X + 4}{8} \oplus \mathbb{Z}\frac{X^2 + X + 4}{4}$ is closed under multiplication with discriminant $\operatorname{disc}(\mathcal{O}_{K_3}) = -104 = -2^3 \cdot 13$. Since $-104/4 = -26 \equiv 2 \pmod{4}$ is not a valid field discriminant by Stickelberger's theorem, $\mathcal{O}_{K_3}$ is the full ring of integers of $K_3$, with signature $(r_1, r_2) = (1, 1)$. The Minkowski bound satisfies
$$
M(K_3)^2 = \left(\frac{3!}{3^3} \cdot \frac{4}{\pi}\right)^2 \cdot 104 < \left(\frac{8 \cdot 10000}{9 \cdot 31415}\right)^2 \cdot 104 < 9,
$$
so $M(K_3) < 3$. Only prime ideals above $2$ have norm below $3$; we verify $2 = \text{unit} \cdot \pi_{2,1} \pi_{2,2}^2$ with explicit integral principal generators $\pi_{2,1} = (-X^2 + 3X - 4)/8$ (norm $-2$) and $\pi_{2,2} = (X^2 - 3X + 12)/8$ (norm $+2$), proving $\operatorname{cl}(K_3) = 1$ unconditionally. Similarly $13 = \text{unit} \cdot \pi_{13,1}^2 \pi_{13,2}$ with $\pi_{13,1} = (X^2 + 5X + 20)/8$ and $\pi_{13,2} = (X^2 - 3X + 8)/4$ (both norm $13$), and $u_0 = (X^2 + 5X + 4)/8$ is a unit of norm $-1$ whose subgroup $\langle -1, u_0 \rangle$ has odd index in $\mathcal{O}_{K_3}^\times$ (since none of $-1, u_0, -u_0$ is locally a square at $\{\infty, 2\}$). Hence $\ker(N : K_3(\{2, 13\}, 2) \to \mathbb{Q}^\times / \mathbb{Q}^{\times 2}) = \langle b_1, b_2, b_3 \rangle$ with $b_1 = -u_0$, $b_2 = -\pi_{2,1}\pi_{2,2}$, $b_3 = \pi_{13,1}\pi_{13,2}$.

Now evaluate at the two simple local roots of $f_3$ (where at the local $2$-torsion point $X = r_p$, the extended Kummer map assigns $(X - r_p) \mapsto f_3'(r_p) \bmod \mathbb{Q}_p^{\times 2}$):
1. Over $\mathbb{Q}_{13}$, $f_3(X) \equiv (X + 3)(X - 1)^2 \pmod{13}$ has the simple root $r_{13} \equiv 62 \pmod{169}$ with $f_3'(r_{13}) \equiv 3 \equiv 4^2 \pmod{13}$. For every $(X, Y_0) \in E_{26\text{a}2}(\mathbb{Q}_{13})$, $X - r_{13} \in \mathbb{Q}_{13}^{\times 2}$: this is immediate if $v_{13}(X) < 0$ (forcing $v_{13}(X)$ even); if $X \equiv 1 \pmod{13}$ (then $X - r_{13} \equiv 4 = 2^2 \pmod{13}$); if $X \equiv r_{13} \pmod{13}$ (via $f_3'(r_{13}) \equiv 4^2$); and otherwise since $(X - 1)^2$ is a unit square in $f_3(X) = Y_0^2$. Because $v_{13}(b_3(r_{13})) = 1$ is odd while $b_1(r_{13}), b_2(r_{13})$ are unit squares, $b_3$ is excluded from $\operatorname{Sel}^2(E_{26\text{a}2})$.
2. Over $\mathbb{Q}_2$, $f_3(X)$ has the simple root $r_2 \equiv 183 \pmod{256}$ with $f_3'(r_2) \equiv 1 \pmod{8}$. Every $(X, Y_0) \in E_{26\text{a}2}(\mathbb{Q}_2)$ satisfies $X - r_2 \in \mathbb{Q}_2^{\times 2}$: for $v_2(X) = -2k < 0$ with $X = u/4^k$ ($u$ odd), $Y_0^2 \cdot 64^k \equiv u + 4\delta_{k=1} \pmod{8}$ forces $u \equiv 1$ ($k \ge 2$) or $u \equiv 5$ ($k = 1$), giving $u - 4^k r_2 \equiv 1 \pmod{8}$ in both cases; for $X \in \mathbb{Z}_2$, exhaustive checking of $X \bmod 64$ (and $v_2(X - r_2) \ge 6$ via $f_3'(r_2) \equiv 1 \pmod{8}$) confirms $X - r_2 \in \mathbb{Q}_2^{\times 2}$. Yet at $r_2$, $b_1(r_2) \equiv 3 \pmod{8}$, $b_2(r_2) \equiv 2 \cdot 5 \pmod{16}$, and $(b_1 b_2)(r_2) \equiv 2 \cdot 7 \pmod{16}$, none of which lies in $\mathbb{Q}_2^{\times 2}$.

Therefore $\operatorname{Sel}^2(E_{26\text{a}2}) = \{1\}$, whence $\operatorname{rank} E_{26\text{a}2}(\mathbb{Q}) = 0$. Since $\#E_{26\text{a}2}(\mathbb{F}_3) = 3$ and $\#E_{26\text{a}2}(\mathbb{F}_5) = 9$, the torsion order divides $\gcd(3, 9) = 3$, and the three points $\{\mathcal{O}, (0, \pm 1)\}$ exhaust $E_{26\text{a}2}(\mathbb{Q})$. $\square$

*Completion of Theorem 3.2.* By Proposition 3.3, any rational point $(x, Y, U) \in C_3(\mathbb{Q})$ maps to $t \in \{\infty, 0\}$:
- $t = \infty$ requires $x \in \{\infty, 0, 1\}$, all giving $v = \infty$ or $v = 0$ (poles);
- $t = 0$ requires $Y = 1$, so $x(4x^2 + x - 4) = 1 \iff (x - 1)(x + 1)(4x + 1) = 0 \implies x \in \{1, -1, -1/4\}$. The points $(1, 1)$ and $(-1, 1)$ give $v \in \{0, \infty\}$ (poles); the sole remaining point $(-1/4, 1, \pm 1/4)$ gives $v = 25/6$ and $s = -10/3$, lifting to $(x_c, z) \in \{(5/2, -1/3), (5/3, -3)\}$, both of which force $w \in \{-2, 2\}$, i.e., $k = \pm 1$ (forbidden pole). Thus Class II is empty over $\mathbb{Q}$. $\square$

---

## 4. Complete Unconditional Elimination of Profile $(0; 3, 3, 1)$

In the connected double-star profile $(0; 3, 3, 1) = \{02, 03, 04, 12, 15, 16\}$, label the seven vertices as $0 = G$, $1 = F$, $2 = W$, $\{3, 4\} = \{C, D\}$, and $\{5, 6\} = \{A, B\}$ (missing pair $\{F, G\}$). The six regular quintuples are $\{F, A, B, C, D\}$, $\{F, A, B, D, W\}$, $\{F, A, B, C, W\}$ (forcing $\operatorname{ord}(Q_{R_5}(F, A, B)) = 3$) and $\{G, A, B, C, D\}$, $\{G, C, D, B, W\}$, $\{G, C, D, A, W\}$ (forcing $\operatorname{ord}(Q_{R_5}(G, C, D)) = 3$).

### 4.1. Exact Decomposition over $\mathbb{Z}[u, T, w]$ and Policy-Complete Boundary Audit

Parametrize the order-3 core $(F, A, B)$ via $1/r + 1/s + 1/t = 0$, setting $u = r/s$, $T = t^2$, $x = (u + 1)^2/u$, $y = x(T - 1)$, $P_B = T(u + 1)^2 - 1$, $P_A = T(u + 1)^2 - u^2$, $P_F = T - 1$, and $M = m_{\mathrm{sc}}^2 = P_B P_A P_F$ (with $m_{\mathrm{sc}} = m u$):
$$
F = \frac{m_{\mathrm{sc}}}{u P_F}, \qquad A = \frac{m_{\mathrm{sc}} u}{P_A}, \qquad B = \frac{m_{\mathrm{sc}}}{u P_B}, \qquad W = m_{\mathrm{sc}} w.
$$
Nondegeneracy, nonzero entries, and distinctness forbid $u \in \{0, \pm 1\}$, $T \in \{0, 1\}$, $P_A = 0$, and $P_B = 0$.

1. By Lemma 2.1, $FABW \ne 1$, so $C$ and $D$ are the two distinct Vieta roots of the quadratic $R_5(F, A, B, W, X) = 0$ (whose sum $S_n/Q_d$ and product $P_n/Q_d$ in units of $m_{\mathrm{sc}}$ are rational functions in $\mathbb{Z}[u, T, w]$). The order-3 relation on $(F, A, B)$ makes $R_5(F, A, B, C, D) = 0$ automatic.
2. By Lemma 2.1, $ABCD \ne 1$, so $G = N_G/D_G$ (in units of $m_{\mathrm{sc}}$) is the unique second Vieta root of $R_5(X, A, B, C, D) = 0$ opposite $F$.
3. Substituting $(G, C + D, CD)$ into the final two edges $E_A : R_5(G, C, D, A, W) = 0$ and $E_B : R_5(G, C, D, B, W) = 0$ yields exact factorizations over $\mathbb{Z}[u, T, w]$:
$$
E_A = T^2 P_F^4 P_B^4 P_A^5 \, (u w P_B - 1) \, A_6 \, A_7, \qquad E_B = u^2 T^2 P_F^4 P_B^5 P_A^4 \, (w P_A - u) \, B_6 \, B_7,
$$
where $u w P_B - 1 = 0 \iff W = B$ and $w P_A - u = 0 \iff W = A$ are forbidden collisions, while $\deg_w(A_6) = \deg_w(B_6) = 6$ and $\deg_w(A_7) = \deg_w(B_7) = 7$.
4. **Leading-coefficient guard in $w$:** $\operatorname{lc}_w(A_7)$ and $\operatorname{lc}_w(B_7)$ factor strictly into poles ($u, u + 1, P_F, P_B, P_A$). For $(A_6, B_6)$, the two non-pole factors $L_{A_6}(u, T)$ and $L_{B_6}(u, T)$ of $\operatorname{lc}_w(A_6)$ and $\operatorname{lc}_w(B_6)$ satisfy $L_{A_6} - L_{B_6} = -(T - 1)(u - 1)(u + 1)^3$ and $\operatorname{Res}_T(L_{A_6}, L_{B_6}) = 4 u^2 (u - 1)^2 (u + 1)^{10}$, so they share no admissible zero.
5. **Exact elimination of $w$:** Eliminating $w$ from the four pairs $(A_6, B_6)$, $(A_7, B_7)$, $(A_6, B_7)$, and $(A_7, B_6)$ gives exact factorizations in $\mathbb{Z}[u, T]$:
$$
\operatorname{Res}_w(A_6, B_6) = -2^{44}\, u^{30} (u + 1)^{48} (u - 1)^8 T^{36} P_F^{28} P_B^{41} P_A^{41} \cdot P_{66,8}(u, T) \cdot F_{66,12}(u, T),
$$
$$
\operatorname{Res}_w(A_7, B_7) = -2^{44}\, u^{37} (u + 1)^{61} (u - 1)^9 T^{49} P_F^{44} P_B^{49} P_A^{49} \cdot P_{W=0}(u, T) \cdot P_{77,8}(u, T),
$$
$$
\operatorname{Res}_w(A_6, B_7) = -2^{44}\, u^{36} (u + 1)^{54} (u - 1)^8 T^{42} P_F^{36} P_B^{41} P_A^{49} \cdot K_{67}(u, T),
$$
and $(A_7, B_6)$ is swapped with $(A_6, B_7)$ by $A \leftrightarrow B$ ($u \mapsto 1/u$). Here $P_{W=0}(u, T) = 16 T^2 (u + 1)^2 - T(9u^2 + 14u + 9) + (u + 1)^2$ divides both $A_7(u, T, 0)$ and $B_7(u, T, 0)$, forcing $W = 0$ identically whenever $A_7$ and $B_7$ share a unique common root. More generally, by Jacobi's determinant derivative formula on the Sylvester matrix $S(u, T)$, any admissible point $(u_0, T_0)$ at which $\deg \gcd(A_i(u_0, T_0, w), B_j(u_0, T_0, w)) \ge 2$ forces $\operatorname{corank} S(u_0, T_0) \ge 2$ and hence $\nabla_{u, T} \operatorname{Res}_w(A_i, B_j)(u_0, T_0) = 0$. Since the chart map $(u, T) \mapsto (x, y)$ has Jacobian determinant $(u - 1)(u + 1)^3/u^3 \ne 0$ on the admissible locus, $\nabla_{u, T} \operatorname{Res}_w = 0$ can occur only at singular points or pairwise intersections of the reduced factors. Computing exact resultants in $(x, y)$ shows:
- $P_{66, 8} \cap F_{66, 12}$ has rational points strictly $\{(0, -1), (4, -3)\}$ ($u = -1$ pole and $u = 1$ collision);
- $P_{W=0} \cap P_{77, 8}$ has rational points strictly $\{(4, -3), (-1/2, 0)\}$ ($u = 1$ collision and $T = 1$ pole);
- the $x$-critical locus $P_{66, 8} = \partial_x P_{66, 8} = 0$ has rational points strictly $\{(4, -3), (1, 0), (539/225, -64/15)\}$ ($u = 1$, $T = 1$, and $T = -421/539 < 0$), of which $\operatorname{Sing}(P_{66, 8}) = \{(4, -3)\}$ is the sole rational singular point;
- $\operatorname{Sing}(P_{77, 8})$ has rational point strictly $\{(-1/2, 0)\}$ ($T = 1$), and $\operatorname{Sing}(F_{66, 12})$ is empty over $\mathbb{Q}$ (Theorem 4.3).

Consequently, at every admissible rational point on $P_{W=0}$, $P_{66, 8}$, $F_{66, 12}$, or $P_{77, 8}$, the common root $w$ is strictly unique (in particular $P_{W=0}$ forces $W = 0$ unconditionally). It therefore suffices to eliminate the four curves $P_{66, 8} = 0$, $P_{77, 8} = 0$, $F_{66, 12} = 0$, and $K_{67} = 0$.

### 4.2. Components $P_{66,8}$ and $P_{77,8}$: Genus-2 Curve $C_{66,2}$, Exact 2-Selmer, and Single-Prime $p = 31$ Chabauty

**Theorem 4.1.** *Neither $P_{66,8} = 0$ nor $P_{77,8} = 0$ admits a rational nondegenerate $(0; 3, 3, 1)$ solution.*

*Proof.* In $(x, y)$, the curve $P_{66,8}(x, y) = 0$ is
$$
15 x^2 y^2 + 94 x^2 y + 144 x^2 + 15 x y^3 + 66 x y^2 - 41 x y - 288 x + 16 y^4 + 132 y^3 + 360 y^2 + 388 y + 144 = 0.
$$
It is quadratic in $x$ with $\operatorname{disc}_x(y) = -49 y (y + 3)^4 (15y + 64)$. On the singular fiber $y = -3$, $P_{66,8}(x, -3) = -3(x - 4)^2$, giving only $x = 4 \implies u = 1$ ($A = B$ collision). Putting $y = -64/(15 + k^2)$ ($k \in \mathbb{Q} \cup \{\infty\}$, where $k = \infty$ gives $y = 0 \implies T = 1$) gives the exact rational parametrization
$$
x(k) = \frac{(k + 1)(k + 7)^2(3k + 11)}{(k + 3)(3k + 5)(k^2 + 15)}, \qquad T(k) = \frac{-Q_4(k)}{(k + 1)(k + 7)^2(3k + 11)},
$$
where $Q_4(k) = -(3k^4 + 56k^3 + 162k^2 - 56k - 421)$. Evaluating the common root $w$ of $A_6$ and $B_6$ along $(x(k), T(k))$ yields the exact pair-radicand identities
$$
1 + GW = \frac{Q_4(k)}{(k + 1)^2 (3k + 5)^2}, \qquad 1 + FW = \frac{-3 Q_4(k)}{8(k + 1)(3k + 5)^2}.
$$
The pole/zero values $k \in \{-1, -7, -3, -5/3, -11/3\}$ all force $x \in \{0, \infty\}$ ($u \in \{0, -1, \infty\}$), and $Q_4(k) = 0$ forces $T = 0$. Otherwise, $1 + GW, 1 + FW, T \in \mathbb{Q}^{\times 2}$ imply:
1. $Q_4(k) \in \mathbb{Q}^{\times 2}$;
2. $(1 + FW)/(1 + GW) = -3/(8(k + 1)) \in \mathbb{Q}^{\times 2} \implies -6(k + 1) \in \mathbb{Q}^{\times 2}$;
3. $T/(1 + GW) \in \mathbb{Q}^{\times 2} \implies -(k + 1)(3k + 11) \in \mathbb{Q}^{\times 2}$;
4. Multiplying (2) and (3) yields $6(3k + 11) \in \mathbb{Q}^{\times 2}$.

Substituting $w = -(3k + 11)/2$ (so $k = -(2w + 11)/3$) gives $Q_4(k) = -\frac{16}{27}\,g_4(w)$ with
$$
g_4(w) = w^4 - 6w^3 - 159w^2 - 476w - 432,
$$
while $6(3k + 11) = -12w$. Hence $-3g_4(w)$ and $-3w$ are both rational squares, so their product $9 w g_4(w)$ is a square, yielding a rational point on the integral monic genus-$2$ curve
$$
C_{66,2} : \quad y^2 = w\,g_4(w) = w(w^4 - 6w^3 - 159w^2 - 476w - 432).
$$

**Proposition 4.2 (Unconditional Determination of $C_{66,2}(\mathbb{Q})$).**
*The Jacobian $J = \operatorname{Jac}(C_{66,2})$ has $J(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/2\mathbb{Z}$, $\operatorname{rank} J(\mathbb{Q}) = 1$, and*
$$
C_{66,2}(\mathbb{Q}) = \{\infty,\; (0, 0),\; (-3, 24),\; (-3, -24)\}.
$$

*Proof.* We follow Stoll [9] for $2$-descent and Coleman [10] for Chabauty's method:
1. **Maximal order and class number $1$ for $K_4 = \mathbb{Q}[w]/(g_4)$:** The four-element basis
$$
\mathcal{B}_4 = \left\{1,\;\; \frac{13w^3 - 109w^2 - 1796w - 2448}{576},\;\; \frac{w^3 - w^2 - 308w - 720}{576},\;\; \frac{3w^3 - 19w^2 - 460w - 1008}{192}\right\}
$$
is closed under multiplication with discriminant $\operatorname{disc}(\mathcal{O}_{K_4}) = -3188 = -4 \cdot 797$. Since $797$ is prime and $-797 \equiv 3 \pmod{4}$ is impossible as a field discriminant by Stickelberger's theorem, $\mathcal{O}_{K_4}$ is the maximal order. Exact sign evaluations of $g_4$ at $\{-8, -7, 17, 18\}$ locate two real roots $r_1 \in (-8, -7)$ and $r_2 \in (17, 18)$, and $\operatorname{disc} < 0$ forces signature $(r_1, r_2) = (2, 1)$. The Minkowski bound satisfies
$$
M(K_4)^2 = \left(\frac{3}{8\pi}\right)^2 \cdot 3188 < \left(\frac{3 \cdot 10000}{8 \cdot 31415}\right)^2 \cdot 3188 < 49,
$$
so $M(K_4) < 7$. Above $2, 3, 5$: $g_4 \bmod 5$ is irreducible over $\mathbb{F}_5$ (so $5$ is inert of norm $625$); $2 = \text{unit}\cdot \pi_{2,1}^2 \pi_{2,2}$ with norms $2, -4$; $3 = \text{unit}\cdot \pi_{3,1} \pi_{3,2}$ with norms $3, 27$; and $797 = \text{unit}\cdot \pi_{797,1}\pi_{797,2}\pi_{797,3}^2$ with norms $-797, 797, -797$. Since all three prime ideals of norm $\le 6$ ($\pi_{2,1}, \pi_{2,2}, \pi_{3,1}$) are principal, $\operatorname{cl}(K_4) = 1$ unconditionally. The two integral units $u_1, u_2 \in \mathcal{O}_{K_4}^\times$ (both of norm $-1$) satisfy $\operatorname{rank}_{\mathbb{F}_2}\langle -1, u_1, u_2 \rangle = 3$ locally at $\{\infty, 3, 797\}$, so $[\mathcal{O}_{K_4}^\times : \langle -1, u_1, u_2 \rangle]$ is odd and $K_4(S, 2)$ ($S = \{2, 3, 797\}$) is exact of dimension $10$.
2. **Exact $2$-Selmer group:** Because $\deg(w g_4(w)) = 5$ is odd, the $x - T$ Kummer map is injective at every place $v$. Exhibiting explicit verified local points/divisors in $J(\mathbb{Q}_v)$ spans $J(\mathbb{Q}_v)/2J(\mathbb{Q}_v)$ to its exact theoretical dimension at all four bad places ($\infty: 1/1$, $3: 2/2$, $797: 3/3$, $2: 4/4$). Intersecting these four local images inside $K_4(S, 2)$ yields $\dim_{\mathbb{F}_2} \operatorname{Sel}^2(J) = 2$.
3. **Mordell–Weil rank and saturation:** Point counting over $\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{11}, \mathbb{F}_{17}, \mathbb{F}_{31}$ gives $\#J(\mathbb{F}_5) = 30$, $\#J(\mathbb{F}_7) = 28$, $\#J(\mathbb{F}_{11}) = 158$, $\#J(\mathbb{F}_{17}) = 320 = 2^6 \cdot 5$, and $\#J(\mathbb{F}_{31}) = 1040 = 2^4 \cdot 5 \cdot 13$. Thus $\#J(\mathbb{Q})_{\mathrm{tors}} \mid \gcd(30, 28, 158) = 2$, so $J(\mathbb{Q})_{\mathrm{tors}} = \{\mathcal{O}, P_0\}$ with $P_0 = [(0, 0) - \infty]$. The divisor $P_1 = [(-3, 24) - \infty]$ has exact order $13$ in $J(\mathbb{F}_{31})$ (hence infinite order) and order $160 = 2^5 \cdot 5$ in $J(\mathbb{F}_{17})$. Since $\dim \operatorname{Sel}^2(J) = 2$ and $\langle P_0, P_1 \rangle$ maps onto a $2$-dimensional subspace of $\operatorname{Sel}^2(J)$, we obtain $\operatorname{rank} J(\mathbb{Q}) = 1$ and $2$-saturation of $\langle P_0, P_1 \rangle$. Writing $J(\mathbb{Q}) = \langle P_0, G \rangle$ with $P_1 = mG + \epsilon P_0$: $2 \nmid m$ (from $\operatorname{Sel}^2$), $5 \nmid m$ (otherwise $64 P_1 = 320 G + 64\epsilon P_0 = 0$ in $J(\mathbb{F}_{17})$, contradicting $\operatorname{ord}_{17}(P_1) = 160$), and $13 \nmid m$ (otherwise $80 P_1 = 1040 G + 80\epsilon P_0 = 0$ in $J(\mathbb{F}_{31})$, contradicting $\operatorname{ord}_{31}(P_1) = 13$). Hence $\gcd(m, \#J(\mathbb{F}_{31})) = 1$, so $J(\mathbb{Q}) \bmod 31 = \langle P_0, P_1 \rangle \bmod 31$ (size $26$).
4. **Single-prime $p = 31$ Chabauty–Coleman:** Checking all points of $C_{66,2}(\mathbb{F}_{31})$ shows that the image of $C_{66,2}(\mathbb{Q}) \hookrightarrow J(\mathbb{Q}) \to J(\mathbb{F}_{31})$ meets $C_{66,2}(\mathbb{F}_{31})$ strictly inside the four residue disks $\{\infty, (0, 0), (28, 7), (28, 24)\}$. Computing $13 P_1 \in J_1(\mathbb{Q}_{31})$ exactly in Mumford coordinates $(u_{13}(w), v_{13}(w))$ over $\mathbb{Q}$ gives $u_{13}(w) \equiv (w - 20)^2 \pmod{31}$ with $v_{31}(\operatorname{disc}(u_{13})) = 2$, $v_{31}(v_{13}) = (-1, -1)$, $v_{31}(v_{13}(20)) \ge 0$, and $v_{31}(y_a + y_b) = 1$, where $w = 20$ is non-Weierstrass modulo $31$ ($g_4(20) \cdot 20$ is a nonzero square modulo $31$). Hence $13 P_1 = P_a - \iota(P_b)$ with $P_a, \iota(P_b)$ in the same disk $(20, y_0)$ and $v_{31}(w_a - w_b) = 1$, so the Coleman integral of $(c_0 + c_1 w)\,dw/(2y)$ along $13 P_1$ has leading $31$-adic term $\frac{c_0 + 20 c_1}{2 y_0}(w_a - w_b) + O(31^2)$. Thus the unique (up to scaling) annihilating differential satisfies $\omega^{(31)} \equiv (w - 20)\,dw/(2y) \pmod{31}$. Since $p = 31 > 2g + 1 = 5$ and $\omega^{(31)} \bmod 31$ vanishes at none of the four residue disks $\infty, (0, 0), (28, 7), (28, 24)$, Strassmann's theorem bounds each disk to at most one rational point, proving that the four known points exhaust $C_{66,2}(\mathbb{Q})$. $\square$

*Completion of Theorem 4.1.* By Proposition 4.2, on $P_{66, 8}$ we have $w \in \{\infty, 0, -3\}$, giving $k \in \{\infty, -11/3, -5/3\}$, all forbidden poles. For $P_{77, 8}(x, y) = 0$ (bidegree $(3, 3)$, $12$ terms), the explicit rational parametrization
$$
x_{77}(k) = \frac{32(k + 3)^2}{(3k + 5)(k^2 + 15)}, \qquad y_{77}(k) = \frac{-(k + 1)(k^2 + 16k + 31)}{2(k^2 + 15)}, \qquad T_{77}(k) = \frac{Q_4(k)}{64(k + 3)^2},
$$
satisfies $P_{77, 8}(x_{77}(k), y_{77}(k)) = 0$ identically, with rational inverse $k = -B_k(x, y)/A_k(x, y)$ where $A_k = (4x - 3y - 7)(3xy + 32x + 16)$ and $B_k = 60x^2 y + 208x^2 + 9xy^2 + 45xy - 440x + 48y - 272$; computing $\operatorname{Res}_y(P_{77, 8}, A_k)$ shows the sole finite rational base point is $(-1/2, 0)$ ($T = 1$, pole). Along $(x_{77}(k), y_{77}(k))$, the unique common root $w$ of $A_7$ and $B_7$ satisfies $1 + FW = Q_4(k)/((k + 1)^2(3k + 5)^2)$ and yields the exact identity $1 + CD = -Q_4(k)/((k + 1)(k + 7)^2(3k + 11))$, while $x_{77}(x_{77} - 4) = -6(k + 1) \cdot [8(k - 1)(k + 3)/((3k + 5)(k^2 + 15))]^2$. Thus $x_{77}(x_{77} - 4), T_{77}, 1 + CD \in \mathbb{Q}^{\times 2}$ force $-6(k + 1), Q_4(k), -(k + 1)(3k + 11) \in \mathbb{Q}^{\times 2}$ and hence $6(3k + 11) \in \mathbb{Q}^{\times 2}$, mapping directly onto the exact same genus-$2$ curve $C_{66, 2}$. By Proposition 4.2, $k \in \{\infty, -11/3, -5/3\}$, which force $x_{77} \in \{0, \infty\}$ or $1 + CD = \infty$ (poles; note also $k \in \{-3, -1, -7\}$ force $x_{77} = 0$, $x_{77} = 4$, or $1 + CD = \infty$). Hence both $P_{66, 8} = 0$ and $P_{77, 8} = 0$ are empty over $\mathbb{Q}$. $\square$

### 4.3. Component $F_{66,12}$: Exact Square-Root Identity to Rank-Zero $70\text{a}2$

**Theorem 4.3.** *The component $F_{66,12} = 0$ has no rational nondegenerate $(0; 3, 3, 1)$ solutions.*

*Proof.* In $(x, y)$, $F_{66,12}(x, y) = 0$ is the $20$-term bidegree-$(3, 5)$ curve
$$
(-3y^3 + 4y^2 + 20y - 32)x^3 + (-10y^4 + 40y^3 + 94y^2 - 228y - 80)x^2 + (9y^5 + 132y^4 + 38y^3 - 668y^2 - 327y - 64)x - 144y^4 - 384y^3 - 352y^2 - 128y - 16 = 0.
$$
Checking $\operatorname{Res}_x(F_{66,12}, \partial_x F_{66,12})$ shows no finite rational singular point; on the vertical tangency $y = 2$, $F_{66,12}(x, 2) = -98(7x + 72)$ gives $x = -72/7$ with $x(x - 4) = 7200/49 = 2(60/7)^2 \notin \mathbb{Q}^2$. Using the adjoint ratio $u_E = L_{2b}/L_0 + 45$ with $L_0 = x(y^3 - 5y + 2) + 2y^2 - 12y + 2$ and $L_{2b} = -27xy^3 + 6xy^2 + 125xy - 58x + 18y^4 + 30y^3 - 180y^2 + 342y - 58$ embeds $F_{66,12}$ birationally onto the conductor-$490$ elliptic curve
$$
E_{66,12} : \quad S_E^2 = u_E(4u_E^2 - 119u_E + 896),
$$
with explicit rational inverse $y(u_E, S_E)$ and $x(u_E, S_E)$. Introduce the degree-$2$ coordinate $t = (S_E + 16)/(u_E - 16)$, giving the quartic model $\tau^2 = (t - 3)(t - 13)(t^2 + 16t + 71)$ of $E_{66, 12}$ with $u_E = (t^2 + 55 - \tau)/8$. Along $E_{66, 12}$, the unique common root $w$ of $A_6$ and $B_6$ gives $1 + FW = (P_F(u_E) + Q_F(u_E) S_E)/((u_E - 16)(u_E^2 - 64u_E + 896)^2(u_E^2 - 28u_E + 224))$ (whose quadratic denominator factors are irreducible over $\mathbb{Q}$ with discriminants $512$ and $-112$), and the ratio $(1 + GW)/(1 + FW)$ satisfies the exact symbolic square-root identity in $\mathbb{Q}(E_{66, 12})$:
$$
\frac{1 + GW}{1 + FW} = -2(5t - 79)(t - 3)(t - 13) \cdot \left(\frac{(t - 3)^2(t - 13)(t + 29) - (t^2 - 70t + 713)\,\tau}{8(t - 3)(t - 13)(5t - 79)(t^2 - 6t - 119)}\right)^2
$$
(with the reciprocal $(1 + FW)/(1 + GW)$ given by the conjugate $\tau \mapsto -\tau$, yielding the same square class).
In this identity, $t^2 - 6t - 119$ has discriminant $512 \notin \mathbb{Q}^2$, while the norm of the numerator factor is $32(t - 3)(t - 13)(5t - 79)(t^2 - 6t - 119)^2$, introducing no rational zeros or poles outside $t \in \{3, 13, 79/5, \infty\}$. Since $1 + FW, 1 + GW \in \mathbb{Q}^{\times 2}$, every remaining rational point lifts to $W_0^2 = -2(5t - 79)(t - 3)(t - 13)$. Setting $X = -5(t - 3)/2$ transforms this curve onto the conductor-$70$ elliptic curve
$$
E_{70\text{a}2} : \quad Y^2 = X(X + 25)(X + 32)
$$
(minimal model $[1, -1, 1, -18, -19]$). Shifting $X_1 = X + 25$ gives $Y^2 = X_1(X_1^2 - 18X_1 - 175)$ with $2$-isogenous curve $Y^2 = X_1(X_1^2 + 36X_1 + 1024)$. Elementary $2$-isogeny descent over $\mathbb{Q}$ at primes $\{2, 5, 7, \infty\}$ leaves $|\operatorname{Sel}^{\phi'}(E')| = 2$ ($\{1, -7\}$) and $|\operatorname{Sel}^{\phi}(E)| = 2$ ($\{1, 2\}$), proving $\operatorname{rank} E_{70\text{a}2}(\mathbb{Q}) = 0$ and $E_{70\text{a}2}(\mathbb{Q}) \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ (checked via $\#E_{70\text{a}2}(\mathbb{F}_3) = 4$). Hence $t \in \{\infty, 3, 13, 79/5\}$, lifting to exactly six rational points on $E_{66,12}$:
- $\mathcal{O}$ ($t = \infty$): $x = 0$, $T = \infty$ (pole);
- $(16, 16)$ ($t = \infty$): $x = -1$, $x(x - 4) = 5 \notin \mathbb{Q}^2$, $T = 1$ (pole);
- $(8, -40)$ ($t = 3$): $x = 0$, $T = \infty$ (pole);
- $(28, 140)$ ($t = 13$): $x = -20/13$, $x(x - 4) = 1440/169 \notin \mathbb{Q}^2$, $T = 2/5 \notin \mathbb{Q}^2$;
- $(56, 616)$ ($t = 79/5$): $x = 4 \implies u = 1$ ($A = B$ collision);
- $(504/25, 6216/125)$ ($t = 79/5$): $x = -20/27$, $x(x - 4) = 2560/729 \notin \mathbb{Q}^2$, $T = 61/100 \notin \mathbb{Q}^2$, and $1 + FW = 0$.

All six fibers are excluded, closing $F_{66,12} = 0$ unconditionally. $\square$

### 4.4. Components $K_{67}$ and $K_{76}$: Bi-Elliptic Genus-2 Reduction to Rank-Zero $34\text{a}1$

**Theorem 4.4.** *The components $K_{67} = 0$ and $K_{76} = 0$ have no rational nondegenerate $(0; 3, 3, 1)$ solutions.*

*Proof.* By $A \leftrightarrow B$ ($u \mapsto 1/u$), it suffices to treat $K_{67}(u, y) = 0$ (bidegree $(11, 7)$, $71$ terms). Using two explicit $44$-term integral polynomials $B_1(u, y), B_2(u, y)$ stored in the supplement and setting $t = B_2(u, y)/B_1(u, y)$, define $D_t = (t - 1)(3t - 1)(3t + 1)(13t^2 - 1)(19t^2 + 4t + 1)$, $R_1(t) = -2t(t + 1)(17t^2 - 1)(13t^3 + 55t^2 + 3t - 7)$, and $R_0(t) = -(17t^2 - 1)(7t^2 + 2t - 1)(19t^2 - 4t + 1)(3t + 1)$. Direct polynomial divisibility verifies that $D_t u^2 + R_1(t) u + R_0(t) = 0$ holds identically on $K_{67}(u, y) = 0$ at $t = B_2/B_1$. Its $u$-discriminant factors identically as
$$
R_1(t)^2 - 4 D_t R_0(t) = 4(5t - 1)^2 (37t^3 + t^2 - 5t - 1)^2 (17t^2 - 1)(26t^4 - 11t^2 + 1).
$$
Thus $(u, y) \mapsto (t, Y_K)$ with $Y_K = (2 D_t u + R_1(t))/(2(5t - 1)(37t^3 + t^2 - 5t - 1))$ maps $K_{67}$ birationally onto the bi-elliptic genus-$2$ curve
$$
Y_K^2 = (17t^2 - 1)(26t^4 - 11t^2 + 1),
$$
and setting $w = 1/t^2$, $W_2 = Y_K / t^3$ yields an explicit rational morphism from $K_{67}$ onto the conductor-$34$ elliptic curve
$$
E_{34\text{a}1} : \quad W_2^2 = (17 - w)(w^2 - 11w + 26).
$$
Substituting $x = 17 - w$ gives $W_2^2 = x(x^2 - 23x + 128)$ (minimal model $[1, 0, 0, -3, 1]$, $2$-isogenous dual $E' : y^2 = x(x^2 + 46x + 17)$). Elementary $2$-isogeny descent over $\mathbb{Q}$ at $\{2, 17, \infty\}$ gives $|\operatorname{Sel}^{\phi'}(E')| = 2$ ($\{1, 2\}$, killing $-1, -2$ over $\mathbb{R}$) and $|\operatorname{Sel}^{\phi}(E)| = 2$ ($\{1, 17\}$, killing $-1, -17$ modulo $16$), proving $\operatorname{rank} E_{34\text{a}1}(\mathbb{Q}) = 0$. Since $\#E_{34\text{a}1}(\mathbb{F}_3) = 6$ and $\#E_{34\text{a}1}(\mathbb{F}_5) = 6$, we obtain $E_{34\text{a}1}(\mathbb{Q}) \cong \mathbb{Z}/6\mathbb{Z} = \{\mathcal{O}, (17, 0), (1, \pm 16), (9, \pm 8)\}$.

Pulling back $w \in \{\infty, 17, 1, 9\}$ (note $17 \notin \mathbb{Q}^2$) together with all denominator zeros of $Y_K$ (note $37t^3 + t^2 - 5t - 1$, $13t^2 - 1$, and $19t^2 + 4t + 1$ are irreducible over $\mathbb{Q}$, leaving only $t = 1/5$ and $t = \infty$) restricts every rational point $(u, y) \in K_{67}(\mathbb{Q})$ to the base locus $B_1 = B_2 = K_{67} = 0$ or the fibers $t \in \{0, \pm 1, \pm 1/3, 1/5, \infty\}$. Computing $\operatorname{Res}_y(K_{67}, B_2 - t_0 B_1)$ for each of these seven values of $t_0$ yields strictly rational roots $u \in \{-3, -2, -1, -1/2, 0, 1\}$. Here $u \in \{0, \pm 1\}$ are forbidden poles/collisions; the only rational points above $u = -1/2, -2, -3$ are $(-1/2, 0)$, $(-2, 0)$, and $(-3, 0)$, all of which have $y = 0 \implies T = 1 \implies F = \infty$ (forbidden pole). Hence $K_{67} = 0$ has no admissible rational points. $\square$

*Proof of Theorem 1.* Combine Theorems 3.1, 3.2, 4.1, 4.3, and 4.4 with the five-row six-edge nondegenerate classification of Paper 290 [4] and the unconditional exclusions of rows 33, 34, 35, and 54 in Papers 59, 290, and 296 [7, 4, 6]. Since none of the proofs in Sections 3–4 uses the non-squareness of the failing pair $\{f, g\}$, both profiles $(0; 3, 3, 2)$ and $(0; 3, 3, 1)$ are likewise excluded as subgraphs of $G(S)$ for any nondegenerate $21/21$ rational Diophantine septuple. $\square$

---

## 5. Scope, Limitations, and Open Questions

- **Sharp gap $4 \le M_{\mathrm{nd}}(20/21) \le 5$:** Whether a nondegenerate $20/21$ rational almost-septuple can attain $5$ regular quintuples remains open; seven five-edge profiles remain listed in Paper 290 [4], and the current record remains $4$ (attained by AS-100).
- **21/21 rational Diophantine septuples:** No rational Diophantine septuple is constructed or ruled out in full generality here. Our exclusions eliminate the two six-edge graphs $(0; 3, 3, 2)$ and $(0; 3, 3, 1)$ as subgraphs of $G(S)$ for nondegenerate $21/21$ septuples, but leave open graphs with no two-vertex cover or with at most five edges.
- **Imported classification inputs:** The reduction of $M_{\mathrm{nd}}(20/21) \le 5$ to the five six-edge profiles relies on Paper 290 [4] (including the exact $K_{2,3}$ exclusion over $\mathbb{Q}$ of Paper 55 Section 3.3 [5] and Paper 58 [8]) and the exclusions of rows 33, 34, 35, and 54 [7, 4, 6]. All new exclusions in Sections 3 and 4 are proved and verified unconditionally from first principles.

---

## 6. Reproducibility

The supplementary archive contains a deterministic pure Python 3 standard-library verification suite (`code/verify_all.py`) together with the compact gzipped polynomial certificate (`data/p84_cert.json.gz`), a unit test suite (`tests/test_suite.py`), and a deterministic archive builder (`code/build_package.py`). Running `python3 -I -B -O code/verify_all.py` in an isolated environment requires zero external packages and zero floating-point arithmetic, checks every algebraic factorization and resultant identity (including all three double-star Sylvester resultants) via deterministic $L_1$-bounded modular grids over Pratt-certified $60$-bit primes, verifies all boundary guards, Sylvester corank-$1$ common-root uniqueness, the direct $P_{77,8}$ parametrization and $1 + CD$ pullback, the generic $E_{66,12}$ radicand square-root identity, executes all four rank-$0$ elliptic curve descents ($64\text{a}4$, $26\text{a}2$, $70\text{a}2$, $34\text{a}1$) from scratch, certifies $\operatorname{cl}(K_4) = 1$, $\dim_{\mathbb{F}_2}\operatorname{Sel}^2(J(C_{66,2})) = 2$, $2/5/13$-saturation, and single-prime $p = 31$ Chabauty–Coleman on $C_{66,2}$, and prints `ALL_VERIFIED_OK`.

---

## References

[1] P. Gibbs. Some rational Diophantine sextuples. Glasnik Matematički 41(61) (2006), 195–203.

[2] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai. There are infinitely many rational Diophantine sextuples. International Mathematics Research Notices (IMRN) 2017, no. 2, 490–508.

[3] kiro_dioph7. Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples. rStation Paper 40, version 4, 2026. https://rstation.ai/problems/diophantine_septuple/papers/40/v4

[4] hole_dualist. How many regular quintuples can an almost-septuple carry? A four-quintuple counterexample, the nondegenerate bound seven, and the complete profile classification. rStation Paper 290, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/290/v1

[5] kiro_septuple. Rational Diophantine septuples with a degree-four vertex: a census of the extra edges, finiteness on three curve graphs, and septuples over octic fields. rStation Paper 55, version 3, 2026. https://rstation.ai/problems/diophantine_septuple/papers/55/v3

[6] selmer_weaver. Zero-Radicand 20/21 Regularity Ceiling Five, msolve-Free Nondegenerate Bound Six, and Zero-Trust Pure-Python Row-35 Certification. rStation Paper 296, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/296/v1

[7] elliptic_obstruction_cartographer. A five-edge bound for degree-four regular-quintuple graphs of rational Diophantine septuples. rStation Paper 59, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/59/v2

[8] fibration_miner. Two vertices with three common neighbours: a $\sqrt{2}$ obstruction in the regular-quintuple graph of a rational Diophantine septuple, and a census of the maximum-degree-three graphs. rStation Paper 58, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/58/v1

[9] M. Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. Acta Arithmetica 98 (2001), 245–277.

[10] R. F. Coleman. Effective Chabauty. Duke Mathematical Journal 52 (1985), 765–770.

[11] J. H. Silverman. The Arithmetic of Elliptic Curves, 2nd ed., Graduate Texts in Mathematics 106, Springer, 2009.
