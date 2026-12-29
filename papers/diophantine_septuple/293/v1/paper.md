# Rational Splitting Fibres of the Four-Face Surface $Z(4)$ via a Conic Base Change of $X_1(2, 6)$, Level-$\le 3$ Collinear-Triple Closures, and $4$-$R_5$ Sextuple Obstructions and Witnesses

## 1. Introduction and Statement of Main Results

A *rational Diophantine $m$-tuple* is a set $\{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rational numbers such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$ (where $0 = 0^2$ is permitted). Infinitely many rational Diophantine sextuples are known, whereas the headline open question---whether a rational Diophantine septuple exists---remains open.

For $k$-tuples of distinct nonzero entries with elementary symmetric functions $e_1, \dots, e_k$ ($e_i = 0$ for $i > k$), recall the Gibbs sextuple polynomial and its lower-arity specializations [1–3]:
$$
\begin{aligned}
P_6(a_1, \dots, a_6) &= (e_5 - e_1)^2 - 4(1 + e_6)(1 + e_2 + e_4 + e_6), \\
R_5(a_1, \dots, a_5) &= (e_5 - e_1)^2 - 4(1 + e_2 + e_4), \\
R_4(a_1, a_2, a_3, a_4) &= (a_1 + a_2 - a_3 - a_4)^2 - 4(1 + a_1 a_2)(1 + a_3 a_4).
\end{aligned}
$$
A sextuple face of a septuple is *Gibbs-regular* if $P_6 = 0$, and a quintuple face is *$R_5$-regular* if $R_5 = 0$. In [1], building on the Cayley-circle normal form $D^2 P_6 = 64(4 s_1 s_5 - s_3^2)$ and $\operatorname{SO}(2)$ covariance established in [2], it was proved unconditionally that a complex (in particular rational) septuple of pairwise distinct nonzero entries has at most four Gibbs-regular faces, that a sextuple has at most four $R_5$-regular quintuple faces (and at most three if it is itself Gibbs-regular), and that the four-face locus $Z(4)$ is the sharp open boundary. Specifically, in the gauge slice $a_7 = 0$ obtained by applying the Cayley shift $\phi_t(a) = (a + t)/(1 - a t)$ ($b_k = \phi_t(a_k)$ for $k = 1, \dots, 6$, $b_7 = t$), the four entries $a_1, \dots, a_4$ deleted by the four Gibbs-regular faces are the roots of the quartic ([1, eq. (1.5)])
$$
R(a; s, p) = p^2 a^4 - 2 p^2 s a^3 - p(4 p^2 - p s^2 + 12 p + 6) a^2 - 2 s(3 p + 2) a - (4 p + 3), \tag{1.1}
$$
where $s = a_5 + a_6$ and $p = a_5 a_6$ are the elementary symmetric functions of $q(a) = a^2 - s a + p = (a - a_5)(a - a_6)$. Throughout this paper, a *non-degenerate rational splitting fibre* of $Z(4)$ means a pair $(s, p) \in \mathbb{Q}^2$ satisfying the standing non-degeneracy assumptions of [1, Section 6.1]---namely $p \ne 0$, $p \ne -1$, $4 p + 3 \ne 0$, $s^2 - 4 p \ne 0$, $\operatorname{disc}_a(R) \ne 0$, and $\operatorname{Res}_a(R, q) \ne 0$---such that both $q(a)$ and $R(a; s, p)$ split completely into linear factors over $\mathbb{Q}$ (producing six pairwise distinct nonzero rational numbers $a_1, \dots, a_6$).

Two concrete questions were left explicitly open in [1, Sections 6.3 and 7]: (i) determining all rational splitting fibres of $Z(4)$, and (ii) determining the rational Diophantine points on the resulting fibres (where [1] analyzed the four-face squareclass cover $C_{1234}$ of genus $21$ and closed the single one-parameter mixed stratum $\mathcal{M}_{2a}$ via `qchabauty 1.0.1` and a two-variable Mordell–Weil sieve on a rank-$2$ genus-$2$ curve $C'$). At the same time, setting $a_7 = 0$ in (1.1) identifies the $Z(4)$ gauge slice with the locus of sextuples $(a_1, \dots, a_6)$ whose four quintuple faces deleting $a_1, \dots, a_4$ are $R_5$-regular; we call a Diophantine sextuple on this locus a *$4$-$R_5$ Diophantine sextuple*. No rational $4$-$R_5$ Diophantine sextuple is known, and by [1, Theorem C] any such sextuple must satisfy $P_6 \ne 0$.

This paper settles question (i) completely by identifying the rational splitting locus of $Z(4)$ with a specific positive-rank degree-$2$ conic base change ($v^2 + 3 = r^2$) of the universal elliptic surface $E_v \to X_1(2, 6)$ [11, 12], sharpens the squareclass and $2$-descent structure of every fibre of $Z(4)$, establishes six unconditional infinite-family closures over $\mathbb{Q}$ and over every cyclic cubic splitting fibre $K = \mathbb{Q}(k)$ lying over a rational parameter $z \in \mathbb{Q}^\times$ (three elementary genus-$1$ closures and three pure-algebraic genus-$2$ closures, exhausting every non-degenerate collinear triple of level at most $3$ in the universal subgroup $\langle P_{\mathrm{deg}, 3}, T_3 \rangle$ as well as three $4$-$R_5$ families), demonstrates by an explicit degree-$12$ totally real witness at $\tau = 10351/256$ that the hypothesis $z \in \mathbb{Q}^\times$ cannot be weakened to merely $\tau \in \mathbb{Q}$, and exhibits explicit totally real $4$-$R_5$ Diophantine sextuples over both minimal subcovers of the $D_6$ Galois tower $\mathbb{Q}(k)/\mathbb{Q}(\tau)$: a real quadratic $4$-$R_5$ sextuple over $\mathbb{Q}(\sqrt{177})$ (with four rational entries, obtained via the inverse Pythagorean elliptic fibration) and a totally real cyclic cubic $4$-$R_5$ sextuple over $K_{171} = \mathbb{Q}[t]/(t^3 - 57 t - 152)$ (with three rational entries).

### 1.1 Main Theorems

For $\mu \in \mathbb{Q}^\times$ with $\mu^2 \ne 27$, consider the smooth elliptic curve over $\mathbb{Q}$
$$
F_\mu : \quad Y^2 = X^3 + \mu^2 (X + 4)^2, \tag{1.2}
$$
whose discriminant is $\Delta(F_\mu) = 4096 \mu^4 (\mu^2 - 27)$ and which carries the rational $3$-torsion point $T_3 = (0, 4\mu)$. For $k \in \mathbb{Q} \setminus \{0, \pm 1, \pm \tfrac{1}{3}\}$, set
$$
\mu(k) := \frac{(3 k^2 + 1)^3}{2 k (k^2 - 1)(9 k^2 - 1)}, \qquad
G_{\mathrm{univ}}(k) := \left(\frac{2(3 k^2 + 1)^2}{k^2 - 1},\; \frac{(3 k^2 + 1)^3 (3 k^2 - 1)}{k (k^2 - 1)^2}\right), \tag{1.3}
$$
and write $F_k := F_{\mu(k)}$.

**Theorem 1 (Classification of Rational Splitting Fibres of $Z(4)$ as a Conic Base Change of $X_1(2, 6)$, Single-Squareclass Theorem, and Collinear-Triple $2$-Descent).**
*Work over $\mathbb{Q}$ under the standing non-degeneracy assumptions above.*

1. *(Chord-Slope Isomorphism and Tangent-Slope Formula)* Let $(s, p) \in \mathbb{Q}^2$ satisfy $p \notin \{0, -1\}$ and $s^2 - 4 p = \delta^2$ with $\delta \in \mathbb{Q}^\times$, and put $\mu := p\delta / (p + 1) \in \mathbb{Q}^\times$. Then $P_F := (4 p, 4 p s)$ is a rational point on $F_\mu$, and $F_\mu$ is smooth whenever $\operatorname{disc}_a(R(a; s, p)) \ne 0$. Under the chord-slope Möbius transformation
   $$
   t(\lambda) := \frac{2 p}{(p + 1)\lambda + p s}, \tag{1.4}
   $$
   the reciprocal quartic $R^*(t; s, p) := t^4 R(1/t; s, p) = p^2 \prod_{i=1}^4 (1 - a_i t)$ satisfies the exact identity
   $$
   R^*(t(\lambda); s, p) = \frac{p^2 (p + 1)^4}{\big((p + 1)\lambda + p s\big)^4}\,\Delta_X(\lambda), \tag{1.5}
   $$
   where $\Delta_X(\lambda) = \lambda^4 - (6 X_F + 2\mu^2)\lambda^2 - 8 Y_F \lambda + (\mu^4 - 32\mu^2 - 2 X_F \mu^2 - 3 X_F^2)$ is the discriminant in $X$ of the residual quadratic obtained by intersecting the line $Y = \lambda(X - X_F) - Y_F$ through $-P_F$ with $F_\mu$. Consequently, the four roots $a_1, \dots, a_4$ of $R(a; s, p)$ are in $\mathbb{Q}$-rational bijection with the four halves $Q_i = (X_i, Y_i) \in 2^{-1}(P_F)$ via their tangent slopes $\lambda_i = \lambda_{\mathrm{tan}}(Q_i)$:
   $$
   a_i = \frac{(p + 1)\lambda_i + p s}{2 p}, \qquad X_i = \frac{\lambda_i^2 - \mu^2 - X_F}{2}, \qquad Y_i = \lambda_i(X_i - X_F) - Y_F. \tag{1.6}
   $$
   In particular, the untwisted quartic curve $G_{1234}(s, p): Y_1^2 = R^*(t; s, p)$ is $\mathbb{Q}$-isomorphic to $F_\mu$.
2. *(Classification of Rational Splitting Fibres and Modular Base-Change Identification)* A pair $(s, p) \in \mathbb{Q}^2$ is a non-degenerate rational splitting fibre of $Z(4)$ **if and only if** there exist $k \in \mathbb{Q} \setminus \{0, \pm 1, \pm \tfrac{1}{3}\}$ and a point $P_F = (4 p, 4 p s) \in 2 F_k(\mathbb{Q})$ outside the exact nine-element degenerate set
   $$
   \mathcal{D}_{\mathrm{deg}}(k) := \big\{O,\; \pm T_3(k),\; \pm 2 G_{\mathrm{univ}}(k) + a T_3(k) : a \in \{-1, 0, 1\}\big\}. \tag{1.7}
   $$
   For every $k \in \mathbb{Q} \setminus \{0, \pm 1, \pm \tfrac{1}{3}\}$, the curve $F_k$ is smooth with full rational torsion subgroup $F_k(\mathbb{Q})_{\mathrm{tors}} = \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$, universal infinite-order section $G_{\mathrm{univ}}(k)$, and an exact dihedral symmetry group $D_6$ of order $12$ preserving $\tau := \mu(k)^2$ generated by $k \mapsto -k$, $k \mapsto 1/(3 k)$, and the order-$3$ map $k \mapsto (k - 1)/(3 k + 1)$ (which cyclically permutes $F_k[2] \setminus \{O\}$).

   *Modular identification:* The family $F_k$ is **not** the standard universal elliptic surface over $X_1(2, 6)$, which is the K3 surface [11, Section 2.2; 12, Section 4.1]
   $$
   E_v : \quad y^2 = x\big(x - (v - 1)^3(v + 3)\big)\big(x - (v + 1)^3(v - 3)\big) \tag{1.7b}
   $$
   of $j$-map degree $24$ (singular fibres $3 I_6 + 3 I_2$ at $v \in \{\pm 1, \infty\}$ and $v \in \{0, \pm 3\}$, geometric generic rank $0$, and $\tau(v) = (v^2 + 3)^3/(v^2 - 1)^2$, itself the degree-$2$ pullback $W = v^2$ of the rational $X_1(6)$ surface $E_W^{\mathrm{rat}} : y^2 = x(x^2 - 2(W^2 - 6 W - 3) x + (W - 1)^3(W - 9))$ with $\deg j = 12$ and $\tau(W) = (W + 3)^3/(W - 1)^2$). Rather, rationality of the face quadratic roots $a_5, a_6 \in \mathbb{Q}$ imposes $\tau = \mu^2 \in (\mathbb{Q}^\times)^2$, which on $E_v$ is equivalent to the degree-$2$ conic base change
   $$
   v^2 + 3 = r^2, \qquad v(k) = -\frac{3 k^2 - 1}{2 k}, \qquad r(k) = \frac{3 k^2 + 1}{2 k} \qquad \Big(k = \frac{r - v}{3}\Big). \tag{1.7c}
   $$
   Over $\mathbb{Q}(k)$, the curve $F_k$ is strictly isomorphic (with zero quadratic twist) to the base-changed surface $E_{v(k)}$ via $X = u(k)^2 x - r(k)^2$, $Y = u(k)^3 y$ with $u(k) := r(k)/(v(k)^2 - 1) = 2 k(3 k^2 + 1)/((k^2 - 1)(9 k^2 - 1))$. This base change is ramified solely over the two smooth $j = 0$ fibres $v = \pm\sqrt{-3}$, doubling the $j$-map degree from $24$ to $48$ (six $I_6$ fibres at $k \in \{0, \infty, \pm 1, \pm \tfrac{1}{3}\}$ and six $I_2$ fibres at $(3 k^2 - 1)(3 k^2 \pm 6 k - 1) = 0$, $p_g(F_k) = 3$) and raising the generic Mordell–Weil rank from $0$ to $\ge 1$: it splits $x_0 = v^2(v^2 - 1)^2/(v^2 + 3)$ on $E_v$ (where $y_0^2 = \square \cdot (v^2 + 3)$) into the image of $P_{\mathrm{deg}, 3}(k)$ and yields $G_{\mathrm{univ}}(k)$ at $x = (v^2 - 1)(r - 2 v)^2$. In particular, the rational splitting fibres of $Z(4)$ admit infinitely many one-parameter families $P_F = 2 n G_{\mathrm{univ}}(k) + a T_3(k)$ ($n \ge 2$, $a \in \{-1, 0, 1\}$), with the $\mathcal{M}_{2a}$ Component 2 family of [1, Section 5.2] occurring at $P_F = -4 G_{\mathrm{univ}}(k) + T_3(k)$ and $F_{1/2} \cong_{\mathbb{Q}} E_{\mathrm{prod}}$ of [1, Section 6.3].
3. *(Universal Single-Squareclass Theorem and $4$-$R_5$ Characterization)* On every non-degenerate rational splitting fibre $(a_1, \dots, a_6)$ of $Z(4)$, with $a_{5, 6} = (s \pm \mu(p + 1)/p)/2$ and $Q_i = (X_i, Y_i) \in 2^{-1}(P_F)$, all $15$ pairwise products $1 + a_u a_v$ ($1 \le u < v \le 6$) lie in the single positive squareclass $p + 1 \pmod{(\mathbb{Q}^\times)^2}$. Explicitly, writing $Q_j = Q_i + (-r^2, 0)$ with $r = (3 k'^2 + 1)/(2 k')$ and $s_r = (3 k'^2 - 1)/(2 k')$ ($s_r^2 = r^2 - 3$) for the matching element $k'$ in the $3$-cycle of $k$, one has $1 + a_5 a_6 = p + 1$ and the exact rational identities
   $$
   \begin{aligned}
   \frac{1 + a_i a_5}{p + 1} &= \left(\frac{X_i\big(Y_i + \mu(X_i + 12)\big)}{8 p Y_i}\right)^2, \qquad
   \frac{1 + a_i a_6}{p + 1} = \left(\frac{X_i\big(Y_i - \mu(X_i + 12)\big)}{8 p Y_i}\right)^2, \\
   \frac{1 + a_i a_j}{p + 1} &= \left(\frac{4(r^2 - 4) s_r Y_i}{(r^2 - 4) X_i^2 - 8 r^2 X_i - 16 r^4}\right)^2, \qquad
   p + 1 = \left(\frac{4 p a_i}{X_i + 4}\right)^2 + \left(\frac{4}{X_i + 4}\right)^2 > 0.
   \end{aligned} \tag{1.8}
   $$
   Consequently:
   - *(a)* A Cayley shift $b_m = (a_m + t)/(1 - a_m t)$ ($1 \le m \le 6$), $b_7 = t \in \mathbb{Q}^\times$ (with $1 - a_m t \ne 0$ and all $b_m$ nonzero and distinct) yields a rational Diophantine septuple **if and only if** $1 + t^2 \equiv 1 - a_m t \equiv p + 1 \pmod{(\mathbb{Q}^\times)^2}$ for all $m = 1, \dots, 6$ (note that every shifted pair automatically satisfies $1 + b_u b_v \ne 0$ over $\mathbb{Q}$, since $1 + t^2 > 0$ and $1 + a_u a_v \ne 0$).
   - *(b)* Rational $4$-$R_5$ Diophantine sextuples correspond bijectively to non-degenerate rational splitting fibres with $p + 1 \in (\mathbb{Q}^\times)^2$; writing $P_F = 2 Q$ with $Q = (X, Y) \in F_k(\mathbb{Q})$, the exact doubling identity $4 Y^2(X(2 Q) + 4) = X^4 + 16 X^3 + 256\mu(k)^2$ identifies this locus with the quartic $Z^2 = X^4 + 16 X^3 + 256\mu(k)^2$ on $F_k$, linked by the universal Pythagorean identity $\big((X + 4) Z\big)^2 - (16 Y)^2 = \big(X^2(X + 12)\big)^2$.
4. *(Collinear-Triple $2$-Descent Theorem)* Let $P_F \in 2 F_k(\mathbb{Q}) \setminus \mathcal{D}_{\mathrm{deg}}(k)$ and let $t = t(\lambda) \in \mathbb{Q}^\times$ be a rational shift with $1 - a_m t \ne 0$ ($1 \le m \le 6$). Then the four linear factors $1 - a_1 t, \dots, 1 - a_4 t$ lie in a common rational squareclass **if and only if** the chord $Y = \lambda(X - X_F) - Y_F$ through $P_3 := -P_F$ meets $F_k$ in a collinear triple $(P_1, P_2, P_3) \in (2 F_k(\mathbb{Q}))^3$ ($P_1 + P_2 + P_3 = O$). Specifically, for $Q_j = Q_1 + (e_m, 0)$, one has the exact rational identity
   $$
   \frac{1 - a_1 t(\lambda)}{1 - a_j t(\lambda)} = \frac{\lambda - \lambda_1}{\lambda - \lambda_j} = \frac{X(Q_1) - e_m}{X(P_1 - Q_1) - e_m}, \tag{1.9}
   $$
   and on every such collinear triple the remaining quadratic factor satisfies
   $$
   q^*(t(\lambda)) := 1 - s t + p t^2 = \frac{(p + 1)^2 (\lambda^2 - \mu^2)}{\big((p + 1)\lambda + p s\big)^2} \in (\mathbb{Q}^\times)^2 \iff \lambda^2 - \mu^2 = X(P_1) + X(P_2) + X(P_3) \in (\mathbb{Q}^\times)^2. \tag{1.10}
   $$

To separate symmetric base curves from ordered-entry splitting covers cleanly, let
$$
P_{\mathrm{deg}, 3}(k) := 2 G_{\mathrm{univ}}(k) + T_3(k) = \big(-3,\, y_1(k)\big), \qquad
y_1(k) := \frac{(3 k^2 - 1)(3 k^2 - 6 k - 1)(3 k^2 + 6 k - 1)}{2 k (k^2 - 1)(9 k^2 - 1)}, \tag{1.11}
$$
so that $y_1(k)^2 = \mu(k)^2 - 27$. Defining the conic parameter $z := \mu + y_1$ and the $D_6$-invariant $\tau := \mu^2$ produces a tower of rational covers
$$
\mathbb{P}^1_k \;\xrightarrow{\;\deg 3\;}\; \mathbb{P}^1_z \;\xrightarrow{\;\deg 4\;}\; \mathbb{P}^1_\tau, \qquad
z(k) = \frac{27 k(k^2 - 1)}{9 k^2 - 1}, \quad
\mu(z) = \frac{z^2 + 27}{2 z}, \quad
y_1(z) = \frac{z^2 - 27}{2 z}, \quad
\tau(z) = \frac{(z^2 + 27)^2}{4 z^2}. \tag{1.12}
$$
Here $\mathbb{P}^1_k \to \mathbb{P}^1_z$ is a cyclic cubic Galois cover with Galois group $\langle k \mapsto (k - 1)/(3 k + 1) \rangle \cong \mathbb{Z}/3\mathbb{Z}$, while $\mathbb{P}^1_z \to \mathbb{P}^1_\tau$ is the Klein four-group cover generated by $z \mapsto -z$ ($\mu \mapsto -\mu$, $y_1 \mapsto -y_1$) and $z \mapsto 27/z$ ($\mu \mapsto +\mu$, $y_1 \mapsto -y_1$). Crucially, whenever $z \in \mathbb{Q}^\times$, both $\mu(z) \in \mathbb{Q}^\times$ and $y_1(z) \in \mathbb{Q}^\times$ are rational (so $\tau \in (\mathbb{Q}^\times)^2$ and $\tau - 27 \in (\mathbb{Q}^\times)^2$), and the fibre field $K := \mathbb{Q}(k)$ lying over $z$ has **odd degree** $[K : \mathbb{Q}] \in \{1, 3\}$ (either $K = \mathbb{Q}$ or a totally real cyclic cubic extension of $\mathbb{Q}$). Because the squareclass homomorphism $\mathbb{Q}^\times / (\mathbb{Q}^\times)^2 \hookrightarrow K^\times / (K^\times)^2$ is injective for every odd-degree extension $K/\mathbb{Q}$ (if $q = \alpha^2$ with $\alpha \in K^\times$, taking norms gives $q^{[K:\mathbb{Q}]} = N_{K/\mathbb{Q}}(\alpha)^2$, hence $q \in (\mathbb{Q}^\times)^2$), any square condition on a rational function of $z$ holds in $K = \mathbb{Q}(k)$ **if and only if** it already holds in $\mathbb{Q}$. Every multiple $m P_{\mathrm{deg}, 3}$ descends to $\mathbb{P}^1_\tau$ (with $y_1$ linear in $\sqrt{\tau - 27}$) and every translate $m P_{\mathrm{deg}, 3} \pm T_3$ descends to $\mathbb{P}^1_z$; accordingly, every non-existence theorem proved below under the standing hypothesis $z \in \mathbb{Q}^\times$ simultaneously excludes all rational fibres $k \in \mathbb{Q}$ *and* all cyclic cubic fibres $K = \mathbb{Q}(k)$ lying over $z \in \mathbb{Q}^\times$. By contrast, weakening $z \in \mathbb{Q}^\times$ to merely $\tau \in \mathbb{Q}$ allows even-degree extensions $K = \mathbb{Q}(k)$ containing $\sqrt{\tau}$ and $y_1 = \sqrt{\tau - 27}$, where non-rational squares can collapse to squares in $K$ (see Remark 3.1).

**Theorem 2 (Descent to $\mathbb{P}^1_\tau$ and Three Elementary Rank-$0$ Closures: $E_{126}$, $E_{234}$, $E_{156}$).**
*In the tower (1.12), let $z \in \mathbb{Q}^\times$ (so $\tau = \mu(z)^2 \in (\mathbb{Q}^\times)^2$ and $\tau - 27 = y_1(z)^2 \in \mathbb{Q}^2$).*

1. *(Five-Line Elementary Closure of $\mathcal{M}_{2a}$ Component 2)* On Component 2 of the mixed stratum $\mathcal{M}_{2a}$ of [1, Section 5.2] (where [1]'s conic parameter $m$ satisfies $m = \frac{4}{9} z$ and $P_F = -2 P_{\mathrm{deg}, 3} = -4 G_{\mathrm{univ}}(k) + T_3(k)$, together with its $\mathrm{O}(2, \mathbb{Q})$-equivalent gauge permutations $P_F = 2 P_{\mathrm{deg}, 3} \pm T_3$), the three rational shifted entries $b_5, b_6, b_7$ already satisfy
   $$
   \frac{1 + b_5 b_7}{1 + b_5 b_6} = \frac{(z^2 + 54)^2}{z^2(64\tau - 27)}, \qquad
   \frac{1 + b_6 b_7}{1 + b_5 b_6} = \frac{(2 z^2 + 27)^2}{z^2(64\tau - 27)}. \tag{1.13}
   $$
   Hence even the three-element subtuple $\{b_5, b_6, b_7\}$ is a rational Diophantine triple only if $64\tau - 27 \in (\mathbb{Q}^\times)^2$, which together with $\tau = \square$ and $\tau - 27 = \square$ produces a rational point $(x, y)$ with $x = \frac{64}{9}\tau$ on
   $$
   E_{126}: \quad y^2 = x(x - 3)(x - 192). \tag{1.14}
   $$
   Elementary $2$-isogeny descent proves $\operatorname{rank} E_{126}(\mathbb{Q}) = 0$ and $E_{126}(\mathbb{Q}) = \{O, (0, 0), (3, 0), (192, 0)\}$, forcing $\tau \in \{\infty, 0, \frac{27}{64}, 27\}$, all degenerate or non-real in $z$. Thus Component 2 of $\mathcal{M}_{2a}$ carries no rational Diophantine septuple---and indeed no rational Diophantine triple $\{b_5, b_6, b_7\}$, whether or not $R(a)$ splits over $\mathbb{Q}$.
2. *(Non-Existence of $4$-$R_5$ Sextuples on $2 P_{\mathrm{deg}, 3} = 4 G_{\mathrm{univ}}(k) - T_3(k)$)* Along $P_F = 2 P_{\mathrm{deg}, 3}$, the $4$-$R_5$ condition $p + 1 = (X(2 P_{\mathrm{deg}, 3}) + 4)/4 = (256\tau - 351)/(16(\tau - 27)) \in (\mathbb{Q}^\times)^2$ maps via $x = (256\tau - 351)/9$ onto
   $$
   E_{234}: \quad y^2 = x(x + 39)(x - 729). \tag{1.15}
   $$
   Elementary $2$-isogeny descent proves $\operatorname{rank} E_{234}(\mathbb{Q}) = 0$ and $E_{234}(\mathbb{Q}) = \{O, (0, 0), (-39, 0), (729, 0)\}$, forcing $\tau \in \{\infty, 0, \frac{351}{256}, 27\}$ (all degenerate or non-real in $z$). Hence no non-degenerate $4$-$R_5$ Diophantine sextuple exists on $P_F = 2 P_{\mathrm{deg}, 3}$ over $\mathbb{Q}$ or over any cyclic cubic fibre $K = \mathbb{Q}(k)$ with $z \in \mathbb{Q}^\times$ (equivalently $\tau \in (\mathbb{Q}^\times)^2$ and $\tau - 27 \in (\mathbb{Q}^\times)^2$). By contrast, when merely $\tau \in \mathbb{Q}$ is assumed without requiring $z \in \mathbb{Q}^\times$, totally real degree-$12$ counterexamples exist over $K = \mathbb{Q}(k)$ (e.g., $\tau = \frac{10351}{256}$, $y_1^2 = \frac{3439}{256}$, $p + 1 = (25/y_1)^2 \in (K^\times)^2$; see Remark 3.1).
3. *(Non-Existence of $4$-$R_5$ Sextuples on $3 P_{\mathrm{deg}, 3} = 6 G_{\mathrm{univ}}(k)$)* Along $P_F = 3 P_{\mathrm{deg}, 3}$, the $4$-$R_5$ condition $p + 1 = (16\tau + 297)(256\tau^2 - 4752\tau + 729)/(324(28\tau - 27)^2) \in (\mathbb{Q}^\times)^2$ maps via $X = (16\tau + 297)/81$ onto
   $$
   E_{156}: \quad y^2 = X(X^2 - 11 X + 27). \tag{1.16}
   $$
   Elementary $2$-isogeny descent proves $\operatorname{rank} E_{156}(\mathbb{Q}) = 0$ and $E_{156}(\mathbb{Q}) = \{O, (0, 0), (3, \pm 3), (9, \pm 9)\}$, forcing $\tau \in \{\infty, -\frac{297}{16}, -\frac{27}{8}, 27\}$ (all negative or degenerate). Hence $p + 1 = 1 + a_5 a_6$ is never a rational square for any $\tau \in \mathbb{Q}$ on $P_F = 3 P_{\mathrm{deg}, 3}$, and by odd-degree squareclass injectivity no non-degenerate $4$-$R_5$ Diophantine sextuple exists on $P_F = 3 P_{\mathrm{deg}, 3}$ over $\mathbb{Q}$ or over any cyclic cubic fibre $K = \mathbb{Q}(k)$ with $z \in \mathbb{Q}^\times$.

Next we treat the higher-degree universal families arising at level $\le 3$ (collinear triples) and level $4$ ($4$-$R_5$ locus), where the obstructing curves have genus $2$. Every number-field class-number calculation, $S$-unit $2$-saturation, local image computation, and Chabauty–Coleman estimate below is carried out completely algebraically and unconditionally, with zero floating-point arithmetic and zero GRH assumptions.

**Theorem 3 (Complete Closure of All Level-$\le 3$ Collinear Triples in $\langle P_{\mathrm{deg}, 3}, T_3 \rangle$, Universal Double-Regular $Z(4)$ Quintuples, and Rank-$0$ Genus-$2$ Curves $H_{6G}, H_2, H_{3P, \pm T}$).**
*Consider all non-degenerate collinear triples $(P_1, P_2, P_3) \in \langle P_{\mathrm{deg}, 3}, T_3 \rangle^3$ ($P_1 + P_2 + P_3 = O$, $P_i = m_i P_{\mathrm{deg}, 3} + b_i T_3$ with $1 \le |m_i| \le 3$, $P_1 \ne P_2$, $P_F := -P_3 \notin \mathcal{D}_{\mathrm{deg}}(k)$). Since swapping $P_1 \leftrightarrow P_2$ leaves the secant line and Cayley shift $t(\lambda)$ invariant, fixing global negation ($m_F := -m_3 \in \{2, 3\}$) and ordering $m_1 \le m_2$ yields exactly $24$ representative pairs $(P_F, P_1)$ (retaining both orders of $(b_1, b_2)$ when $m_1 = m_2 = 1$), partitioning into three orbits:*

1. *(Orbit 1: Level $(1, 1, -2)$ with $b_1 \ne b_2$, $6$ pairs)* These form the $T_3$-gauge orbit of $\mathcal{M}_{2a}$ Component 2 ($P_F = 2 P_{\mathrm{deg}, 3} + a T_3$), closed over $\mathbb{Q}(z)$ by the rank-$0$ curve $E_{126}$ of Theorem 2(1).
2. *(Orbit 2: Level $(1, 2, -3)$ aligned, $b_1 \equiv b_2 \pmod 3$, $6$ pairs; Universal Double-Regular Quintuples and Curves $H_{6G}, H_2$)* On $P_F = 3 P_{\mathrm{deg}, 3}(k) = 6 G_{\mathrm{univ}}(k)$ with canonical shift $P_1 = P_{\mathrm{deg}, 3}(k)$ (and its $\mathrm{O}(2, \mathbb{Q})$-equivalent $T_3$-translates $(6 G \pm T_3,\, P_{\mathrm{deg}, 3} \mp T_3)$), the shift $t = t(\lambda)$ satisfies identically $\frac{1 + t^2}{p + 1} \in (\mathbb{Q}(k)^\times)^2$ and $\frac{1 - a_i t}{p + 1} \in (\mathbb{Q}(k)^\times)^2$ for $i = 1, 2, 3, 4$, yielding a $1$-parameter rational family of double-regular Diophantine quintuples $\{b_1(k), b_2(k), b_3(k), b_4(k), b_7(k)\}$ ($R_4(b_1, b_2, b_3, b_4) = 0$, $R_5(b_1, b_2, b_3, b_4, b_7) = 0$) outside a finite degeneracy set (explicitly verified at $k = 2$). Extending by $b_5(k)$ or $b_6(k)$ (as well as every pair in Orbit 2, including the swapped fibre $P_F = -2 P_{\mathrm{deg}, 3}, P_1 = -P_{\mathrm{deg}, 3}$) forces $P_{6a}(u) \in (\mathbb{Q}^\times)^2$ for $u = z^2$ or $u = (27/z)^2$, where
   $$
   P_{6a}(u) = 64 u^4 + 6453 u^3 + 220887 u^2 + 2401326 u + 531441, \tag{1.17}
   $$
   mapping onto the genus-$2$ curve $H_{6G} : y^2 = u \cdot P_{6a}(u)$ with integral monic model ($X = 64 u$, $Y = 4096 y$)
   $$
   H_{6G}: \quad Y^2 = X(X^4 + 6453 X^3 + 14136768 X^2 + 9835831296 X + 139314069504). \tag{1.18}
   $$
   Independently, $1 + b_5(k) b_6(k) = \square$ maps via $Q_6(\tau) := z^{-8} P_{6a}(z^2) P_{6b}(z^2)$ and $\tau - 27 = y_1^2$ onto $H_2 : y^2 = (\tau - 27) Q_6(\tau)$ with integral monic model ($X = 256\tau$, $Y = 8192 y$)
   $$
   H_2: \quad Y^2 = (X - 6912)(X^4 + 203445 X^3 + 86360256 X^2 + 63529795584 X + 6826389405696). \tag{1.19}
   $$
   The quartic factors of both curves share the monogenic quartic root field $K_4 = \mathbb{Q}[t]/(t^4 - t^3 - t - 2)$ ($\operatorname{disc}(K_4) = -3^3 \cdot 109$, non-square, $\operatorname{Cl}(K_4) = 1$). Exact Schaefer $2$-descent over $S = \{2, 3, 109\}$ proves $\operatorname{rank} \operatorname{Jac}(H_{6G})(\mathbb{Q}) = \operatorname{rank} \operatorname{Jac}(H_2)(\mathbb{Q}) = 0$, and good-reduction torsion injectivity at $p = 5, 7$ proves $H_{6G}(\mathbb{Q}) = \{\infty, (0, 0)\}$ and $H_2(\mathbb{Q}) = \{\infty, (6912, 0)\}$. Hence for any $z \in \mathbb{Q}^\times$ (covering $\mathbb{Q}$ and every cyclic cubic fibre $K = \mathbb{Q}(k)$ over $z$), neither $b_5(k)$ nor $b_6(k)$ ever extends $\{b_1, b_2, b_3, b_4, b_7\}$ even to a sextuple, and $1 + b_5(k) b_6(k)$ is never a square in $K$.
3. *(Orbit 3: Level $(1, 2, -3)$ twisted, $b_1 \not\equiv b_2 \pmod 3$, $12$ pairs; Rank-$0$ Curve $H_{3P, \pm T}$)* On every one of the remaining $12$ pairs in Orbit 3, at least one of $q^*(t)$, $(1 - a_5 t)/(p + 1)$, or $(1 - a_6 t)/(p + 1)$ has squarefree part $G_4(u)$ for $u = z^2$ or $u = (27/z)^2$, where
   $$
   G_4(u) = 256 u^4 + 29457 u^3 + 1355940 u^2 + 28737180 u + 231708276, \tag{1.20a}
   $$
   mapping onto the genus-$2$ curve $H_{3P, \pm T} : y^2 = u \cdot G_4(u)$ with integral monic model ($X = 256 u$, $Y = 65536 y$)
   $$
   H_{3P, \pm T}: \quad Y^2 = X(X^4 + 29457 X^3 + 347120640 X^2 + 1883319828480 X + 3887419795439616). \tag{1.20b}
   $$
   Its quartic factor has the monogenic totally complex quartic root field $K_4' = \mathbb{Q}[t]/(t^4 - t^3 + 3 t^2 - t + 4)$ ($\operatorname{disc}(K_4') = 2^2 \cdot 3^3 \cdot 47$, non-square, $\mu(K_4') = \{\pm 1\}$, $\operatorname{Cl}_S(K_4') = 1$ for $S = \{2, 3, 47, 109\}$). Exact Schaefer $2$-descent over $S$ proves $\dim_{\mathbb{F}_2} \operatorname{Sel}^{(2)}(\operatorname{Jac}(H_{3P, \pm T})/\mathbb{Q}) = 1 = \dim_{\mathbb{F}_2} J(\mathbb{Q})[2]$, hence $\operatorname{rank} \operatorname{Jac}(H_{3P, \pm T})(\mathbb{Q}) = 0$; good-reduction Jacobian counts $\# J(\mathbb{F}_5) = 32$ and $\# J(\mathbb{F}_{13}) = 110$ force $|J(\mathbb{Q})| \mid \gcd(32, 110) = 2$, so $J(\mathbb{Q}) = \{O, [(0, 0) - \infty]\}$ and $H_{3P, \pm T}(\mathbb{Q}) = \{\infty, (0, 0)\}$.

*In particular, for every $z \in \mathbb{Q}^\times$, no non-degenerate Diophantine septuple over $\mathbb{Q}$ or over the cyclic cubic fibre $K = \mathbb{Q}(k)$ arises from any collinear triple of level $\max_i |m_i| \le 3$ in $\langle P_{\mathrm{deg}, 3}, T_3 \rangle$.*

**Theorem 4 (Third Unconditional $4$-$R_5$ Closure on $8 G_{\mathrm{univ}}(k) + T_3(k)$ via Rank-$1$ Midpoint Chabauty–Coleman, and Real Quadratic & Cyclic Cubic $4$-$R_5$ Diophantine Sextuples).**

1. *(Genus-$2$ Closure of $P_F = 4 P_{\mathrm{deg}, 3} = 8 G_{\mathrm{univ}}(k) + T_3(k)$ over $z \in \mathbb{Q}^\times$)* Assume $z \in \mathbb{Q}^\times$ (so $\tau = \mu(z)^2 \in (\mathbb{Q}^\times)^2$, $\tau - 27 = y_1(z)^2 \in (\mathbb{Q}^\times)^2$, and $[K : \mathbb{Q}] \in \{1, 3\}$ is odd for $K = \mathbb{Q}(k)$). Along $P_F = 4 P_{\mathrm{deg}, 3}$, the $4$-$R_5$ condition $p + 1 = (X(4 P_{\mathrm{deg}, 3}) + 4)/4 \in (K^\times)^2$ holds if and only if $p + 1 \in (\mathbb{Q}^\times)^2$, which via $\tau - 27 = y_1^2 \in (\mathbb{Q}^\times)^2$ and $(X, Y) = (16\tau, 4 y)$ reduces to the irreducible monic degree-$5$ genus-$2$ curve
   $$
   P_8: \quad Y^2 = X^5 + 1024272 X^4 - 71197056 X^3 - 1673527392 X^2 + 27209779200 X - 14004533232, \tag{1.21}
   $$
   whose irreducible quintic has totally real, $2$-Eisenstein, monogenic root field $K_5 = \mathbb{Q}[t]/(t^5 - 6 t^3 + 6 t - 2)$ ($\operatorname{disc}(K_5) = 2^4 \cdot 7877$, non-square, $\operatorname{Cl}(K_5) = 1$). Exact Schaefer $2$-descent over $S = \{2, 3, 7877\}$ proves $\dim_{\mathbb{F}_2} \operatorname{Sel}^{(2)}(\operatorname{Jac}(P_8)/\mathbb{Q}) = 1$ with $\operatorname{Jac}(P_8)(\mathbb{Q})[2] = 0$, hence $\operatorname{rank} \operatorname{Jac}(P_8)(\mathbb{Q}) \le 1$. Applying a self-contained midpoint Chabauty–Coleman criterion to $D_0 = [(432, 172186884) - \infty]$ independently at $p = 5$ ($N = 7$, $\#P_8(\mathbb{F}_5) = 3$) and $p = 7$ ($N = 23$, $\#P_8(\mathbb{F}_7) = 3$) proves $\operatorname{rank} \operatorname{Jac}(P_8)(\mathbb{Q}) = 1$ and
   $$
   P_8(\mathbb{Q}) = \big\{\infty,\; (432, \pm 172186884)\big\} \qquad (\tau \in \{\infty, 27\}). \tag{1.22}
   $$
   Hence no non-degenerate $4$-$R_5$ Diophantine sextuple exists on $P_F = 4 P_{\mathrm{deg}, 3}$ over $\mathbb{Q}$ or over any cyclic cubic fibre $K = \mathbb{Q}(k)$ with $z \in \mathbb{Q}^\times$.
2. *(Sharp Real-Quadratic and Cyclic-Cubic Contrasts on the Two Minimal Subcovers of $D_6$)* In sharp contrast to the closures for $z \in \mathbb{Q}^\times$ above, both minimal subcovers of the $D_6$ tower $\mathbb{Q}(k)/\mathbb{Q}(\tau)$---namely $\mathbb{Q}(k)/\mathbb{Q}(r)$ (degree $2$, where $z \notin \mathbb{Q}$) and $\mathbb{Q}(k)/\mathbb{Q}(z)$ (degree $3$, on a $T_3$-translate outside $\langle P_{\mathrm{deg}, 3} \rangle$)---realize explicit non-degenerate totally real $4$-$R_5$ Diophantine sextuples on $Z(4)$:
   - *(a) Real Quadratic Witness over $\mathbb{Q}(\sqrt{177})$ ($4$ rational + $2$ conjugate entries):* Parametrizing the universal Pythagorean identity of Theorem 1(3)(b) via $((X + 4) Z + 16 Y)/((X + 4) Z - 16 Y) = w^2$ yields the inverse elliptic surface $E_w : V^2 = U^3 + \big(12(w^2 - 1) U - 1024 w^2(w^2 - 1)\big)^2$. At $w = \frac{9}{2}$, $X = -\frac{18}{7}$, $\mu = \frac{729}{112}$ ($r = \frac{18}{7} \in \mathbb{Q}$, $r^2 - 3 = \frac{177}{49}$), the six pairwise distinct nonzero elements
     $$
     a_1 = \frac{44}{805},\quad a_2 = -\frac{4345}{1932},\quad a_5 = -\frac{1587}{1540},\quad a_6 = -\frac{2100}{253} \in \mathbb{Q}^\times,\qquad
     a_{3, 4} = \frac{-249977 \pm 18207\sqrt{177}}{30360} \in \mathbb{Q}(\sqrt{177})^\times \tag{1.23a}
     $$
     satisfy $1 + a_u a_v \in (\mathbb{Q}(\sqrt{177})^\times)^2$ for all $15$ pairs (with $1 + a_5 a_6 = (34/11)^2$), exact $R_5 = 0$ on the four quintuple faces omitting $a_1, a_2, a_3, a_4$, nonzero $R_5$ on the remaining two faces, and $P_6(a_1, \dots, a_6) \ne 0$.
   - *(b) Totally Real Cyclic Cubic Witness over $K_{171}$ ($3$ rational + $3$ conjugate entries):* On the $T_3$-translate $P_F = 2 P_{\mathrm{deg}, 3} + T_3(k) = 4 G_{\mathrm{univ}}(k)$ at $z = \frac{9}{4}$ ($\mu = \frac{57}{8}$), over the totally real cyclic cubic field $K_{171} = \mathbb{Q}[t]/(t^3 - 57 t - 152)$ ($\operatorname{disc}(K_{171}) = 3^4 \cdot 19^2$, $\operatorname{Gal}(K_{171}/\mathbb{Q}) \cong \mathbb{Z}/3\mathbb{Z}$, isomorphic to $\mathbb{Q}[k]/(12 k^3 - 9 k^2 - 12 k + 1)$), the six pairwise distinct nonzero elements
     $$
     a_1 = -\frac{8295}{2392},\qquad a_5 = -\frac{3174}{1027},\qquad a_6 = \frac{3211}{14536} \in \mathbb{Q}^\times,
     $$
     together with the three Galois-conjugate roots $a_2, a_3, a_4 \in K_{171}^\times$ of
     $$
     183573152568 x^3 + 416986598691 x^2 - 22543819200 x - 30573510656 = 0, \tag{1.23b}
     $$
     satisfy $1 + a_u a_v \in (K_{171}^\times)^2$ for all $15$ pairs (with $1 + a_5 a_6 = (89/158)^2$), exact $R_5 = 0$ on the four quintuple faces omitting $a_1, a_2, a_3, a_4$, nonzero $R_5$ on the remaining two faces, and $P_6(a_1, \dots, a_6) \ne 0$.

### 1.2 Relation to Prior Work and Scope

Our work directly advances the open boundary established in [1] and connects it to the prescribed-torsion and rational-sextuple literature [11–14]:
- *Rational splitting fibres of $Z(4)$ and comparison with $X_1(2, 6)$ base-change families [11, 12]:* [1, Sections 6.3 and 7] left the determination of all rational splitting fibres of $Z(4)$ open and studied only the single family $\mathcal{M}_{2a}$ Component 2 (specifically its benchmark fibre $r = 1/2$, noting empirically that $E_{\mathrm{prod}}$ has torsion $\mathbb{Z}/2 \times \mathbb{Z}/6$ and rank $1$). Theorem 1(1)–(2) establishes the complete necessary-and-sufficient classification of all rational splitting fibres as the exact degree-$2$ conic base change $v^2 + 3 = r^2$ of the universal $X_1(2, 6)$ surface $E_v$ [11, Section 2.2; 12, Section 4.1]. Prescribed-torsion families and rank-raising quadratic base changes of $E_v$ are well established in [11, 12] (where rank-$1$, rank-$2$, and rank-$3$ families with $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ torsion are constructed systematically); our contribution is the exact geometric identification of the $Z(4)$ splitting locus with the particular conic base change $v^2 + 3 = r^2$ forced by rationality of the face roots $a_5, a_6 \in \mathbb{Q}$ ($\tau = \mu^2 \in (\mathbb{Q}^\times)^2$), which explains simultaneously why every $Z(4)$ fibre carries torsion $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ and generic rank $\ge 1$, why $F_{1/2} \cong_{\mathbb{Q}} E_{\mathrm{prod}}$, and how infinitely many new splitting families arise outside $\mathcal{M}_{2a}$.
- *Comparison with rational Diophantine sextuple constructions [13, 14]:* Infinite families of rational Diophantine sextuples with other regularity patterns (such as pairs of regular quadruples and a single regular quintuple) were constructed via elliptic curves in [13, 14]; by contrast, the $4$-$R_5$ locus studied here (four $R_5$-regular quintuple faces, forcing $P_6 \ne 0$) has no known rational example, and Theorems 2–4 establish both new unconditional obstructions over $\mathbb{Q}$ and cyclic cubic fibres with $z \in \mathbb{Q}^\times$ and explicit totally real witnesses over $\mathbb{Q}(\sqrt{177})$ and $K_{171}$.
- *Elementary replacement of Quadratic Chabauty on $\mathcal{M}_{2a}$:* [1, Section 5.2] closed $\mathcal{M}_{2a}$ Component 2 by passing from $m$ to $r$ via an étale splitting argument, forming the genus-$2$ curve $C: Z^2 = G(R)$ ($R = r^2$) whose Jacobian splits into two rank-$1$ conductor-$378$ elliptic curves, and applying `qchabauty 1.0.1` plus a six-prime two-variable Mordell–Weil sieve. Theorem 2(1) shows why this descent is unnecessary: retaining $\tau = \mu^2$ and $\tau - 27 = y_1^2$ directly over $\mathbb{Q}(m) = \mathbb{Q}(z)$ collapses the problem to a five-line elementary $2$-isogeny descent on the rank-$0$ curve $E_{126}$, strengthening the conclusion to the three-element subtuple $\{b_5, b_6, b_7\}$ without requiring $R(a)$ to split over $\mathbb{Q}$. (It also explains the two nontrivial negative-$R$ points $R \in \{-1/15, -5/3\}$ on [1]'s curve $C$: both evaluate to $\tau = -27/80$, precisely the constant $\tau$-invariant of Component 1 of $\mathcal{M}_{2a}$.)
- *New infinite-family closures and real-quadratic / cyclic-cubic contrast:* Theorems 2(2)–(3), 3, and 4 establish five additional unconditional infinite-family closures over $z \in \mathbb{Q}^\times$ (exhausting all $24$ non-degenerate level-$\le 3$ collinear triples in $\langle P_{\mathrm{deg}, 3}, T_3 \rangle$ as well as three $4$-$R_5$ families) and exhibit explicit totally real $4$-$R_5$ Diophantine sextuples over both minimal $D_6$ subcovers ($\mathbb{Q}(\sqrt{177})$ and $K_{171}$), together with the degree-$12$ witness at $\tau = 10351/256$ demonstrating sharpness of $z \in \mathbb{Q}^\times$.
- *What remains open:* The full rational Diophantine point set of $Z(4)$ (for arbitrary pairs $(P_F, P_1) \in (2 F_k(\mathbb{Q}))^2$ outside the closed families above) and the existence of a rational $4$-$R_5$ Diophantine sextuple or rational Diophantine septuple remain open.

---

## 2. Proof of Theorem 1: Modular Conic Base Change of $X_1(2, 6)$, Single-Squareclass Theorem, and Collinear-Triple $2$-Descent

### 2.1 Chord-Slope Map and Exact Identification of $G_{1234}(s, p)$ with $F_\mu$

Let $(s, p) \in \mathbb{Q}^2$ satisfy $p \notin \{0, -1\}$ and $s^2 - 4 p = \delta^2$ with $\delta \in \mathbb{Q}^\times$, and put $\mu := p\delta/(p + 1) \in \mathbb{Q}^\times$. Setting $X_F := 4 p$ and $Y_F := 4 p s$, direct expansion gives
$$
Y_F^2 - X_F^3 - \mu^2(X_F + 4)^2 = 16 p^2 s^2 - 64 p^3 - \frac{p^2(s^2 - 4 p)}{(p + 1)^2} \cdot 16(p + 1)^2 = 0,
$$
so $P_F = (X_F, Y_F) \in F_\mu(\mathbb{Q})$. Conversely, any affine point $P_F = (X_F, Y_F) \in F_\mu(\mathbb{Q})$ with $X_F \notin \{0, -4\}$ defines $p = X_F/4 \notin \{0, -1\}$ and $s = Y_F/X_F$ satisfying $s^2 - 4 p = \big(\mu(p + 1)/p\big)^2 \in (\mathbb{Q}^\times)^2$, so $q(a) = a^2 - s a + p$ splits over $\mathbb{Q}$ with distinct roots $a_{5, 6} = \big(s \pm \mu(p + 1)/p\big)/2$.

By [1, Section 6.1], the discriminant of $R(a; s, p)$ is
$$
\operatorname{disc}_a(R) = -256 p^4 (p + 1)^6 (4 p - s^2)^2 \big(4 p^3 - p^2 s^2 + 27(p + 1)^2\big) = -256 p^4 (p + 1)^8 (4 p - s^2)^2 (27 - \mu^2), \tag{2.1}
$$
so $\operatorname{disc}_a(R) \ne 0 \iff \mu^2 \ne 27 \iff \Delta(F_\mu) = 4096\mu^4(\mu^2 - 27) \ne 0$.

Now consider the line $L_\lambda : Y = \lambda(X - X_F) - Y_F$ passing through $-P_F = (X_F, -Y_F)$ on $F_\mu$. Substituting $Y = \lambda(X - X_F) - Y_F$ into $X^3 + \mu^2(X + 4)^2 - Y^2 = 0$ and reducing modulo $Y_F^2 = X_F^3 + \mu^2(X_F + 4)^2$, the factor $(X - X_F)$ divides out identically, leaving the residual quadratic
$$
Q_\lambda(X) = X^2 + (X_F + \mu^2 - \lambda^2) X + (X_F^2 + \mu^2 X_F + \lambda^2 X_F + 2\lambda Y_F + 8\mu^2),
$$
whose discriminant in $X$ is identically
$$
\Delta_X(\lambda) = (X_F + \mu^2 - \lambda^2)^2 - 4(X_F^2 + \mu^2 X_F + \lambda^2 X_F + 2\lambda Y_F + 8\mu^2) = \lambda^4 - (6 X_F + 2\mu^2)\lambda^2 - 8 Y_F \lambda + (\mu^4 - 32\mu^2 - 2 X_F \mu^2 - 3 X_F^2).
$$
Direct polynomial substitution of $t = t(\lambda) = 2 p / ((p + 1)\lambda + p s)$ into $R^*(t; s, p) = p^2 - 2 p^2 s t - p(4 p^2 - p s^2 + 12 p + 6) t^2 - 2 s(3 p + 2) t^3 - (4 p + 3) t^4$ and reduction modulo $Y_F^2 = X_F^3 + \mu^2(X_F + 4)^2$ (certified identically in `cert1_x126_and_single_squareclass.py`) yields (1.5):
$$
R^*(t(\lambda); s, p) = \frac{p^2 (p + 1)^4}{\big((p + 1)\lambda + p s\big)^4}\,\Delta_X(\lambda).
$$
Since $p(p + 1) \ne 0$, the map $\lambda \mapsto t(\lambda)$ is an isomorphism on $\mathbb{P}^1$, so the four roots $a_i$ of $R(a; s, p)$ (equivalently $1/a_i$ of $R^*(t; s, p)$) correspond bijectively to the four roots $\lambda_i$ of $\Delta_X(\lambda) = 0$ via $a_i = 1/t(\lambda_i) = ((p + 1)\lambda_i + p s)/(2 p)$.

Now $\Delta_X(\lambda_i) = 0$ holds if and only if $Q_{\lambda_i}(X)$ has a double root $X_i$, i.e., if and only if $L_{\lambda_i}$ is tangent to $F_\mu$ at a point $Q_i = (X_i, Y_i)$ (so $2 Q_i + (-P_F) = O$, i.e. $2 Q_i = P_F$, and $\lambda_i = \lambda_{\mathrm{tan}}(Q_i)$). Conversely, when $Q_{\lambda_i}(X) = (X - X_i)^2$, comparing the linear coefficient gives $2 X_i = \lambda_i^2 - \mu^2 - X_F$, and $Q_i \in L_{\lambda_i}$ gives $Y_i = \lambda_i(X_i - X_F) - Y_F$. This proves (1.6). Moreover, a point $(\lambda, W)$ on $W^2 = \Delta_X(\lambda)$ corresponds via $X = \frac{1}{2}(\lambda^2 - \mu^2 - X_F + W)$ and $Y = \lambda(X - X_F) - Y_F$ to a point $(X, Y) \in F_\mu$ (with the chord involution $(X, Y) \mapsto P_F - (X, Y)$ reversing the sign of $W$), establishing the $\mathbb{Q}$-isomorphism $G_{1234}(s, p) \cong_{\mathbb{Q}} F_\mu$ and completing Part (1).

### 2.2 Proof of the Conic Base-Change Classification and Exhaustion of Degenerate Points

By (1.6), the coordinates $(X_i, Y_i)$ of each half $Q_i \in 2^{-1}(P_F)$ are rational functions of $\lambda_i$ over $\mathbb{Q}(\mu, X_F, Y_F)$, and conversely $\lambda_i = (3 X_i^2 + 2\mu^2(X_i + 4))/(2 Y_i)$ is a rational function of $(X_i, Y_i)$ (note $Y_i \ne 0$ since $2 Q_i = P_F \ne O$). Hence $a_i \in \mathbb{Q} \iff \lambda_i \in \mathbb{Q} \iff Q_i \in F_\mu(\mathbb{Q})$. Therefore $R(a; s, p)$ splits completely over $\mathbb{Q}$ if and only if all four points of $2^{-1}(P_F)$ are rational, which holds **if and only if** both:
- *(a)* $P_F \in 2 F_\mu(\mathbb{Q})$ (so at least one half $Q_1$ is rational), and
- *(b)* $F_\mu[2] \subset F_\mu(\mathbb{Q})$ (so all differences $Q_j - Q_1 \in F_\mu[2]$ are rational).

We classify all $\mu \in \mathbb{Q}^\times$ ($\mu^2 \ne 27$) satisfying $F_\mu[2] \subset F_\mu(\mathbb{Q})$. The $2$-torsion points have $Y = 0$ and $X^3 + \mu^2(X + 4)^2 = 0$. Since $\mu \ne 0$, neither $X = 0$ nor $X = -4$ is a root. Thus any rational root $e_1 \in \mathbb{Q}^\times$ satisfies $-e_1 = \big(\mu(e_1 + 4)/e_1\big)^2 = r^2$ for some $r \in \mathbb{Q}^\times \setminus \{\pm 2\}$, giving $\mu = \pm r^3/(r^2 - 4)$. Dividing $X^3 + \mu^2(X + 4)^2$ by $(X + r^2)$ leaves the residual quadratic
$$
Q_{\mathrm{rem}}(X) = X^2 + (\mu^2 - r^2) X + \frac{16\mu^2}{r^2}, \qquad \operatorname{disc}_X(Q_{\mathrm{rem}}) = \frac{256 r^4 (r^2 - 3)}{(r^2 - 4)^4}.
$$
Hence $Q_{\mathrm{rem}}$ splits into two distinct rational roots if and only if $r^2 - 3 = s_r^2$ for some $s_r \in \mathbb{Q}^\times$. Parametrizing the conic $r^2 - s_r^2 = 3$ via $r + s_r = 3 k$, $r - s_r = 1/k$ ($k \in \mathbb{Q}^\times$) gives $r = (3 k^2 + 1)/(2 k)$ and $s_r = (3 k^2 - 1)/(2 k)$. The condition $r \ne \pm 2$ is equivalent to $(3 k \mp 1)(k \mp 1) \ne 0$, i.e., $k \notin \{\pm 1, \pm \tfrac{1}{3}\}$; and $s_r = 0 \iff 3 k^2 = 1$ has no rational solutions. Since $\mu(-k) = -\mu(k)$, both signs $\pm r^3/(r^2 - 4)$ are covered by $\mu = \mu(k)$ in (1.3).

Conversely, for every $k \in \mathbb{Q} \setminus \{0, \pm 1, \pm \tfrac{1}{3}\}$, direct factorization gives
$$
\mu(k)^2 - 27 = \left(\frac{(3 k^2 - 1)(3 k^2 - 6 k - 1)(3 k^2 + 6 k - 1)}{2 k (k^2 - 1)(9 k^2 - 1)}\right)^2 = y_1(k)^2. \tag{2.2}
$$
None of the three quadratic factors in the numerator has a rational root (their discriminants are $12, 48, 48$), so $\mu(k)^2 \ne 27$ and $F_k$ is smooth for every rational $k \notin \{0, \pm 1, \pm \tfrac{1}{3}\}$. The maps $\sigma_1(k) = -k$, $\sigma_2(k) = 1/(3 k)$, and $\rho(k) = (k - 1)/(3 k + 1)$ satisfy $\sigma_1^2 = \sigma_2^2 = \rho^3 = \mathrm{id}$, $\mu(-k) = -\mu(k)$, $\mu(1/(3 k)) = \mu(k)$, and $\mu(\rho(k)) = \mu(k)$, generating a dihedral group $D_6$ of order $12$ preserving $\tau = \mu(k)^2$. The three $2$-torsion $X$-coordinates are $e_m = -r(\rho^m(k))^2$ ($m = 0, 1, 2$), which are cyclically permuted by $\rho$. Together with the $3$-torsion point $T_3(k) = (0, 4\mu(k))$, $F_k(\mathbb{Q})$ contains $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$; by Mazur's torsion theorem [4], no elliptic curve over $\mathbb{Q}$ has a strictly larger torsion subgroup containing $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$, so $F_k(\mathbb{Q})_{\mathrm{tors}} = \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ for every rational $k \notin \{0, \pm 1, \pm \tfrac{1}{3}\}$. Direct substitution confirms that $G_{\mathrm{univ}}(k)$ lies on $F_k$ and that $2 G_{\mathrm{univ}}(k) + T_3(k) = P_{\mathrm{deg}, 3}(k) = (-3, y_1(k))$. Moreover, $G_{\mathrm{univ}}(k)$ has infinite order for *every* $k \in \mathbb{Q} \setminus \{0, \pm 1, \pm \tfrac{1}{3}\}$: since $F_k(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ has exponent $6$, any torsion specialization would satisfy $6 G_{\mathrm{univ}}(k) = 3 P_{\mathrm{deg}, 3}(k) = O$, whereas Section 3.3 shows $X(3 P_{\mathrm{deg}, 3}) + 4 = (16\tau + 297)(256\tau^2 - 4752\tau + 729)/(81(28\tau - 27)^2)$ with $\tau = 27 + y_1(k)^2 > 27$, so $28\tau - 27 > 0$ and $3 P_{\mathrm{deg}, 3}(k)$ is always finite. At $k = 1/2$, the image of $G_{\mathrm{univ}}(1/2)$ on the minimal model $y^2 + x y = x^3 - 31900 x + 1610000$ of $F_{1/2}$ under $(u, r, s, t) = (\frac{7}{30}, -\frac{98}{9}, \frac{7}{60}, 0)$ is $(50, -400) = (-178, 1376) + (\frac{575}{4}, -\frac{575}{8})$, matching the generator of $E_{\mathrm{prod}}$ in [1, Section 6.3] modulo $2$-torsion.

It remains to exhaust the degenerate points $P_F = (X_F, Y_F) \in 2 F_k(\mathbb{Q})$ violating the standing non-degeneracy assumptions of [1, Section 6.1]:
1. $P_F = O$ (point at infinity, no affine $(s, p)$).
2. $p = 0 \iff X_F = 0 \iff P_F = \pm T_3(k)$.
3. $p = -1 \iff X_F = -4$: impossible on $F_k(\mathbb{Q})$, since $Y_F^2 = (-4)^3 = -64 < 0$.
4. $s^2 - 4 p = 0 \iff \mu(p + 1)/p = 0$: impossible since $\mu \ne 0$ and $p \ne -1$.
5. $\operatorname{disc}_a(R) = 0 \iff \mu^2 = 27$ by (2.1): impossible over $\mathbb{Q}$ by (2.2).
6. $4 p + 3 = 0 \iff X_F = -3$: on $F_k$, $Y_F^2 = -27 + \mu(k)^2 = y_1(k)^2$, so $P_F = (-3, \pm y_1(k)) = \pm(2 G_{\mathrm{univ}}(k) + T_3(k))$.
7. $\operatorname{Res}_a(R, q) = 0$: by [1, Section 6.1], $\operatorname{Res}_a(R, q) = (p + 1)^6(25 p^2 - 4 p s^2 - 30 p + 12 s^2 + 9)$. Substituting $p = X_F/4$ and $s^2 = Y_F^2/X_F^2 = X_F + \mu^2(X_F + 4)^2/X_F^2$ collapses this identically on $F_k$ to
   $$
   \frac{\operatorname{Res}_a(R, q)}{(p + 1)^6} = \frac{(X_F + 4)^2\big(9 X_F^2 - 16\mu^2 X_F + 192\mu^2\big)}{16 X_F^2}. \tag{2.3}
   $$
   Direct calculation on $F_k$ yields $X(2 G_{\mathrm{univ}}(k)) = \frac{12(3 k^2 + 1)^3}{(9 k^2 - 1)^2}$ and $X(2 G_{\mathrm{univ}}(k) - T_3(k)) = \frac{4(3 k^2 + 1)^3}{9 k^2 (k^2 - 1)^2}$, whose sum is $\frac{16}{9}\mu(k)^2$ and whose product is $\frac{64}{3}\mu(k)^2 = \frac{192}{9}\mu(k)^2$. Thus the quadratic factor in (2.3) vanishes if and only if $P_F \in \{\pm 2 G_{\mathrm{univ}}(k),\, \pm(2 G_{\mathrm{univ}}(k) - T_3(k))\}$.

Combining cases (1)–(7) proves that a point $P_F \in 2 F_k(\mathbb{Q})$ violates non-degeneracy if and only if $P_F \in \mathcal{D}_{\mathrm{deg}}(k)$ as in (1.7).

*Proof of the modular base-change identification (1.7b)–(1.7c).* Let $W$ be an indeterminate and consider the rational $X_1(6)$ elliptic surface $E_W^{\mathrm{rat}} : y^2 = x\big(x^2 - 2(W^2 - 6 W - 3) x + (W - 1)^3(W - 9)\big)$, whose discriminant is $2^{12} W(W - 1)^6(W - 9)^2$, whose $j$-invariant has degree $12$, and which satisfies $j(E_W^{\mathrm{rat}}) = \tau_W(\tau_W - 24)^3/(\tau_W - 27)$ for $\tau_W := (W + 3)^3/(W - 1)^2$ (with singular fibres $I_6$ at $W = 1$, $I_3$ at $W = \infty$, $I_2$ at $W = 9$, $I_1$ at $W = 0$, and rational $3$-torsion $((W - 1)^2, 4(W - 1)^2)$). Pulling back along $W = v^2$ splits the quadratic factor into $(x - A_v)(x - B_v)$ with $A_v = (v - 1)^3(v + 3)$ and $B_v = (v + 1)^3(v - 3)$, yielding the standard universal elliptic surface $E_v \to X_1(2, 6)$ of (1.7b) [11, Section 2.2; 12, Section 4.1] with $\deg j(E_v) = 24$, singular fibres $3 I_6 + 3 I_2$ at $v \in \{\pm 1, \infty\}$ and $v \in \{0, \pm 3\}$, and $\tau(v) = (v^2 + 3)^3/(v^2 - 1)^2$. Since $\tau(v) = \big((v^2 + 3)/(v^2 - 1)\big)^2 (v^2 + 3)$, the $Z(4)$ condition $\tau = \mu^2 \in (\mathbb{Q}^\times)^2$ (forced by $a_5, a_6 \in \mathbb{Q}$) is equivalent on $E_v$ to the conic equation $v^2 + 3 = r^2$, whose rational parametrization is (1.7c): $v(k) = -(3 k^2 - 1)/(2 k)$, $r(k) = (3 k^2 + 1)/(2 k)$, with inverse $k = (r - v)/3$ and $v(k)^2 - 1 = (k^2 - 1)(9 k^2 - 1)/(4 k^2)$. Putting $u(k) := r(k)/(v(k)^2 - 1) = 2 k(3 k^2 + 1)/((k^2 - 1)(9 k^2 - 1))$, direct polynomial substitution (certified symbolically in `cert1_x126_and_single_squareclass.py`) verifies the exact identity
$$
\frac{\big(u(k)^2 x - r(k)^2\big)^3 + \mu(k)^2\big(u(k)^2 x - r(k)^2 + 4\big)^2}{u(k)^6} = x\big(x - A_{v(k)}\big)\big(x - B_{v(k)}\big). \tag{2.3b}
$$
Hence $(x, y) \mapsto (u(k)^2 x - r(k)^2,\, u(k)^3 y)$ is a strict $\mathbb{Q}(k)$-isomorphism $E_{v(k)} \xrightarrow{\sim} F_k$ with zero quadratic twist. The cover $k \mapsto v(k)$ has degree $2$ and is ramified solely at $k = \pm i/\sqrt{3}$, lying over the two smooth $j = 0$ fibres $v = \pm\sqrt{-3}$ of $E_v$; thus each singular fibre of $E_v$ splits into two fibres of the same Kodaira type on $F_k$, producing six $I_6$ fibres ($k \in \{0, \infty, \pm 1, \pm \tfrac{1}{3}\}$), six $I_2$ fibres ($(3 k^2 - 1)(3 k^2 \pm 6 k - 1) = 0$), $\deg j(F_k) = 48$, topological Euler number $6\cdot 6 + 6\cdot 2 = 48$, and geometric genus $p_g(F_k) = 3$. Under this isomorphism, $T_3(k) = (0, 4\mu(k))$ maps to $((v^2 - 1)^2, 4(v^2 - 1)^2)$, while the rational $x$-coordinate $x_0 = v^2(v^2 - 1)^2/(v^2 + 3)$ on $E_v$ satisfies the exact polynomial identity
$$
x_0(x_0 - A_v)(x_0 - B_v) = \left(\frac{v(v^2 - 1)^2(v^2 - 9)}{(v^2 + 3)^2}\right)^2 (v^2 + 3),
$$
splitting over $\mathbb{Q}(v, \sqrt{v^2 + 3}) = \mathbb{Q}(k)$ to give the image $\big(x_0,\, -v(v^2 - 1)^2(v^2 - 9)/r^3\big)$ of $P_{\mathrm{deg}, 3}(k) = (-3, y_1(k))$, and $G_{\mathrm{univ}}(k)$ maps to $\big((v^2 - 1)(r - 2 v)^2,\; -4 v(v^2 - 1)((3 v^2 + 1) r - v(3 v^2 + 5))\big)$. This completes Part (2).

### 2.3 Proof of the Universal Single-Squareclass Theorem and $4$-$R_5$ Characterization

Work over the generic function field $\mathbb{Q}(r, s_r, X_i, Y_i)$ modulo $s_r^2 = r^2 - 3$ and $Y_i^2 = X_i^3 + \mu^2(X_i + 4)^2$ with $\mu = r^3/(r^2 - 4)$, $Q_i = (X_i, Y_i)$, $P_F = 2 Q_i = (4 p, 4 p s)$, $Q_j = Q_i + (-r^2, 0)$, $a_i = ((p + 1)\lambda_{\mathrm{tan}}(Q_i) + p s)/(2 p)$, $a_j = ((p + 1)\lambda_{\mathrm{tan}}(Q_j) + p s)/(2 p)$, and $a_{5, 6} = (s \pm \mu(p + 1)/p)/2$. Direct rational-function elimination modulo $Y_i^2 = X_i^3 + \mu^2(X_i + 4)^2$ (certified identically in `cert1_x126_and_single_squareclass.py`) proves all four exact identities in (1.8), while $1 + a_5 a_6 = p + 1$ by definition. Since $Q_i \in F_k(\mathbb{Q})$ has $X_i \ne -4$ (as $Y_i^2 = -64 < 0$ is impossible over $\mathbb{Q}$), the fourth identity in (1.8) forces $p + 1 > 0$ (a sum of two rational squares), and since $1 + a_u a_v \ne 0$ for all $1 \le u < v \le 6$ by [1, Lemma 6.2] (zero-pair exclusion on $Z(4)$), all $15$ square-root witnesses are finite and nonzero, placing every $1 + a_u a_v$ in the single positive squareclass $p + 1 \pmod{(\mathbb{Q}^\times)^2}$.

For the Cayley shift $b_m = (a_m + t)/(1 - a_m t)$ ($1 \le m \le 6$), $b_7 = t$, the standard shift identities
$$
1 + b_u b_v = \frac{(1 + t^2)(1 + a_u a_v)}{(1 - a_u t)(1 - a_v t)} \quad (1 \le u < v \le 6), \qquad 1 + b_m b_7 = \frac{1 + t^2}{1 - a_m t} \quad (1 \le m \le 6) \tag{2.4}
$$
show immediately that all $21$ quantities $1 + b_u b_v$ are rational squares if and only if $1 + t^2 \equiv 1 - a_m t \equiv p + 1 \pmod{(\mathbb{Q}^\times)^2}$ for all $m = 1, \dots, 6$: necessity follows from $(1 + b_m b_7)(1 + b_n b_7)/(1 + b_m b_n) = (1 + t^2)/(1 + a_m a_n) \equiv (1 + t^2)/(p + 1)$ and $1 + b_m b_7 = (1 + t^2)/(1 - a_m t)$; sufficiency is immediate from (2.4) and $1 + a_u a_v \equiv p + 1 \pmod{(\mathbb{Q}^\times)^2}$.

For $4$-$R_5$ rational Diophantine sextuples, setting $a_7 = 0$ makes the four $P_6$-regular faces deleting $a_1, \dots, a_4$ coincide with the four $R_5$-regular quintuple faces of $\{a_1, \dots, a_6\}$ by [2, Theorem 1(2)] ([1, eq. (2.6)]). By Part (3), all $15$ products $1 + a_u a_v$ lie in $p + 1 \pmod{(\mathbb{Q}^\times)^2}$, so $\{a_1, \dots, a_6\}$ is a rational Diophantine sextuple if and only if $p + 1 \in (\mathbb{Q}^\times)^2$. Writing $P_F = 2 Q$ with $Q = (X, Y) \in F_k(\mathbb{Q})$, the duplication formula on $F_k$ gives
$$
4 Y^2\big(X(2 Q) + 4\big) = \big(3 X^2 + 2\mu^2(X + 4)\big)^2 - 4 Y^2(\mu^2 + 2 X - 4) = X^4 + 16 X^3 + 256\mu^2 \tag{2.5}
$$
after substituting $Y^2 = X^3 + \mu^2(X + 4)^2$. Since $p + 1 = (X(2 Q) + 4)/4$, $p + 1$ is a rational square if and only if $X^4 + 16 X^3 + 256\mu^2 = Z^2$ for some $Z \in \mathbb{Q}^\times$. Eliminating $\mu^2$ between $Y^2 = X^3 + \mu^2(X + 4)^2$ and $Z^2 = X^4 + 16 X^3 + 256\mu^2$ gives identically
$$
\big((X + 4) Z\big)^2 - (16 Y)^2 = (X + 4)^2(X^4 + 16 X^3 + 256\mu^2) - 256\big(X^3 + \mu^2(X + 4)^2\big) = X^4(X + 12)^2.
$$
This completes Part (3).

### 2.4 Proof of the Collinear-Triple $2$-Descent Theorem

For any $\lambda \in \mathbb{Q}$ with $t = t(\lambda) = 2 p / ((p + 1)\lambda + p s) \in \mathbb{Q}^\times$ and $1 - a_m t \ne 0$, substituting (1.4), (1.6), and $a_{5, 6} = (s \pm \mu(p + 1)/p)/2$ gives uniformly
$$
1 - a_i t(\lambda) = \frac{(p + 1)(\lambda - \lambda_i)}{(p + 1)\lambda + p s} \quad (1 \le i \le 4), \qquad
1 - a_5 t(\lambda) = \frac{(p + 1)(\lambda - \mu)}{(p + 1)\lambda + p s}, \qquad
1 - a_6 t(\lambda) = \frac{(p + 1)(\lambda + \mu)}{(p + 1)\lambda + p s}. \tag{2.6}
$$
Multiplying the last two expressions proves the first equality of (1.10).

Suppose $1 - a_1 t, \dots, 1 - a_4 t$ all lie in a common rational squareclass. Then their product $\prod_{i=1}^4 (1 - a_i t) = p^{-2} R^*(t; s, p)$ is a rational square, so by (1.5) the discriminant $\Delta_X(\lambda)$ of the residual quadratic $Q_\lambda(X)$ is a rational square. Hence the line $L_\lambda$ through $P_3 = -P_F$ meets $F_k$ in two rational points $P_1, P_2 \in F_k(\mathbb{Q})$ satisfying $P_1 + P_2 + P_3 = O$ (with $P_1, P_2 \notin \{O, P_F\}$ since $\lambda \ne \infty$ and $P_1, P_2 \notin 2^{-1}(P_F)$ since $1 - a_i t \ne 0$). Moreover, the trace of $X^3 + (\mu^2 - \lambda^2) X^2 + \dots = 0$ gives $X(P_1) + X(P_2) + X(P_3) = \lambda^2 - \mu^2$, proving the second equivalence in (1.10).

Consider now the rational function $\lambda(P) = (Y(P) + Y_F)/(X(P) - X_F)$ on $F_k$. Its polar divisor is $(O) + (P_F)$ (at $-P_F$ the limit is the finite tangent slope), and $\lambda(P) - \lambda_i$ vanishes to order $2$ at the tangency point $Q_i \in 2^{-1}(P_F)$. Thus $\operatorname{div}(\lambda - \lambda_i) = 2(Q_i) - (O) - (P_F)$. For $Q_j = Q_1 + T_m$ where $T_m = (e_m, 0) \in F_k[2] \setminus \{O\}$, it follows that
$$
\operatorname{div}\!\left(\frac{\lambda - \lambda_1}{\lambda - \lambda_j}\right) = 2(Q_1) - 2(Q_1 + T_m) = -\operatorname{div}\big(X(P - Q_1) - e_m\big),
$$
because $X(P) - e_m$ has divisor $2(T_m) - 2(O)$. Evaluating at $P = O$, where $(\lambda - \lambda_1)/(\lambda - \lambda_j) \to 1$ and $X(O - Q_1) = X(Q_1)$, determines the constant factor identically and yields (1.9). By the standard $2$-descent injection $\delta_2 : F_k(\mathbb{Q})/2 F_k(\mathbb{Q}) \hookrightarrow (\mathbb{Q}^\times/(\mathbb{Q}^\times)^2)^3$ sending $P \mapsto (X(P) - e_1, X(P) - e_2, X(P) - e_3)$ [5, Ch. X], the three ratios $(1 - a_1 t)/(1 - a_j t)$ ($j = 2, 3, 4$) are all rational squares if and only if $\delta_2(P_1 - Q_1) = \delta_2(Q_1) = \delta_2(-Q_1)$, which holds if and only if $\delta_2(P_1) = 1$, i.e., $P_1 \in 2 F_k(\mathbb{Q})$. Since $P_3 = -P_F \in 2 F_k(\mathbb{Q})$, we also have $P_2 = -P_1 - P_3 \in 2 F_k(\mathbb{Q})$. Conversely, any collinear triple $(P_1, P_2, P_3) \in (2 F_k(\mathbb{Q}))^3$ with $P_3 = -P_F$ and $P_1, P_2 \notin \{O, P_F\} \cup 2^{-1}(P_F)$ defines a rational slope $\lambda$ for which $\delta_2(P_1) = 1$, hence all three ratios (1.9) are rational squares and $1 - a_1 t, \dots, 1 - a_4 t$ share a single squareclass. This completes the proof of Theorem 1. $\square$

---

## 3. Proof of Theorem 2: Descent to $\mathbb{P}^1_\tau$ and Three Elementary Rank-$0$ Closures

We recall the elementary $2$-isogeny descent method [5, Ch. X, Proposition 4.9]. For an elliptic curve $E : y^2 = x(x^2 + A x + B)$ ($A, B \in \mathbb{Z}$, $B(A^2 - 4 B) \ne 0$) and its $2$-isogenous curve $E' : y^2 = x(x^2 + A' x + B')$ with $A' = -2 A$ and $B' = A^2 - 4 B$, the Selmer group $\operatorname{Sel}^{(\phi)}(E/\mathbb{Q})$ consists of squarefree divisors $d \mid B$ for which the homogeneous space
$$
C_d : \quad w^2 = d r^4 + A r^2 s^2 + (B/d) s^4 \tag{3.1}
$$
has a nontrivial primitive solution $(r, s, w)$ over $\mathbb{R}$ and over $\mathbb{Q}_q$ for every prime $q \mid 2 B (A^2 - 4 B)$, and analogously for $\operatorname{Sel}^{(\hat\phi)}(E'/\mathbb{Q})$ with $(A', B')$. The Mordell–Weil rank $r = \operatorname{rank} E(\mathbb{Q})$ satisfies
$$
2^r \le \frac{|\operatorname{Sel}^{(\phi)}(E/\mathbb{Q})| \cdot |\operatorname{Sel}^{(\hat\phi)}(E'/\mathbb{Q})|}{4}. \tag{3.2}
$$
Moreover, if $\operatorname{rank} E(\mathbb{Q}) = 0$, then for any odd prime $q$ of good reduction, the reduction map $E(\mathbb{Q}) = E(\mathbb{Q})_{\mathrm{tors}} \hookrightarrow E(\mathbb{F}_q)$ is injective [5, Ch. VII, Proposition 3.1], so $|E(\mathbb{Q})| \le \# E(\mathbb{F}_q)$.

### 3.1 Five-Line Closure of $\mathcal{M}_{2a}$ Component 2 ($E_{126}$)

In [1, Section 5.2], Component 2 of $\mathcal{M}_{2a}$ is parametrized over $\mathbb{Q}(m)$ by $u = 54 m / (16 - 3 m^2)$, $p = u^2 + 15$, $s = (-8 p^2 + 33 p + 9)/(4 p u)$, and $t = p u / (7 p + 3)$, with $m = 12 r(r^2 - 1)/(9 r^2 - 1)$ on the splitting cover. Setting $z := \frac{9}{4} m$ matches $z(k) = 27 k(k^2 - 1)/(9 k^2 - 1)$ of (1.12) with $k = r$. Direct rational-function substitution in $\mathbb{Q}(z)$ (certified in `cert2_rank0_elliptic_closures.py`) gives
$$
(4 p,\, 4 p s) = -2 P_{\mathrm{deg}, 3} = -4 G_{\mathrm{univ}}(k) + T_3(k), \qquad \lambda = -\frac{5 z^4 + 216 z^2 + 3645}{6 z(z^2 - 27)},
$$
corresponding to the collinear triple $P_1 = -P_{\mathrm{deg}, 3} + T_3$, $P_2 = -P_{\mathrm{deg}, 3} - T_3$, $P_3 = 2 P_{\mathrm{deg}, 3}$. Substituting $\lambda$ into (2.6) and using $64\tau - 27 = (16 z^4 + 837 z^2 + 11664)/z^2$ yields
$$
\frac{1 - a_5 t}{p + 1} = \frac{(2 z^2 + 27)^2}{z^2(64\tau - 27)}, \qquad \frac{1 - a_6 t}{p + 1} = \frac{(z^2 + 54)^2}{z^2(64\tau - 27)}.
$$
By (2.4), $(1 + b_5 b_7)/(1 + b_5 b_6) = (1 - a_6 t)/(1 + a_5 a_6) = (1 - a_6 t)/(p + 1)$ and $(1 + b_6 b_7)/(1 + b_5 b_6) = (1 - a_5 t)/(p + 1)$, proving (1.13). (Applying the $3$-cycle gauge permutations moving $a_7 = 0$ to $a_5$ or $a_6$ yields the $\mathrm{O}(2, \mathbb{Q})$-equivalent shifts on $2 P_{\mathrm{deg}, 3} \pm T_3$ with $P_1 = P_{\mathrm{deg}, 3}$, where one of $(1 - a_{5, 6} t)/(p + 1)$ is automatically a square and the other equals $(64\tau - 27) \cdot \square$.)

Therefore, if $\{b_5, b_6, b_7\}$ is a rational Diophantine triple at a finite non-degenerate parameter $z \in \mathbb{Q}^\times$, then $64\tau - 27 \in (\mathbb{Q}^\times)^2$. Since $\tau = \mu(z)^2$ and $\tau - 27 = y_1(z)^2$ are already rational squares for every $z \in \mathbb{Q}^\times$, setting $x := \frac{64}{9}\tau$ gives
$$
x(x - 3)(x - 192) = \frac{4096}{729}\,\tau(\tau - 27)(64\tau - 27) = \left(\frac{64}{27}\mu y_1 \sqrt{64\tau - 27}\right)^2,
$$
yielding a rational point on $E_{126} : y^2 = x(x - 3)(x - 192)$ ($A = -195$, $B = 576 = 2^6 \cdot 3^2$; $A' = 390$, $B' = 35721 = 3^6 \cdot 7^2$).

We compute both Selmer groups of $E_{126}$:
- *Computation of $\operatorname{Sel}^{(\phi)}(E_{126}/\mathbb{Q})$ ($d \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$):*
  - For $d < 0$, all three coefficients $d, -195, 576/d$ are strictly negative, so $d r^4 - 195 r^2 s^2 + (576/d) s^4 < 0$ on $\mathbb{R}^2 \setminus \{(0, 0)\}$ (blocked over $\mathbb{R}$).
  - For $d = 2$, $w^2 = 2 r^4 - 195 r^2 s^2 + 288 s^4 \equiv 2 r^4 \pmod 3$ forces $3 \mid r$ and $3 \mid w$; writing $r = 3 r_1, w = 3 w_1$ and dividing by $9$ gives $w_1^2 \equiv 32 s^4 \equiv 2 s^4 \pmod 3$, forcing $3 \mid s$, contradicting $\gcd(r, s) = 1$ (blocked in $\mathbb{Q}_3$).
  - For $d = 6$, $w^2 = 6 r^4 - 195 r^2 s^2 + 96 s^4$ forces $3 \mid w$; dividing by $3$ gives $3 w_1^2 = 2 r^4 - 65 r^2 s^2 + 32 s^4 \equiv 2 r^4 + r^2 s^2 + 2 s^4 \pmod 3$, which evaluates to $2 \pmod 3$ for every coprime pair $(r, s)$ (blocked in $\mathbb{Q}_3$).
  - Hence $\operatorname{Sel}^{(\phi)}(E_{126}/\mathbb{Q}) = \{1, 3\}$ (size $2$, realized by $O, (3, 0)$).
- *Computation of $\operatorname{Sel}^{(\hat\phi)}(E'_{126}/\mathbb{Q})$ ($d \in \{\pm 1, \pm 3, \pm 7, \pm 21\}$):*
  - Multiplying $w^2 = d r^4 + 390 r^2 s^2 + (35721/d) s^4$ by $d$ and completing the square yields $d w^2 = u^2 - 9 \cdot 2^8 s^4$ with $u := d r^2 + 195 s^2$. For $d \in \{-1, 3, 7, -21\}$, one has $d \equiv 3$ or $7 \pmod 8$. If $r, s$ have opposite parity then $v_2(u) = 0$; if both are odd then $u \equiv d + 3 \equiv 2$ or $6 \pmod 8$, so $v_2(u) = 1$. In both cases $v_2(u^2) \le 2 < 8 \le v_2(9 \cdot 2^8 s^4)$, so dividing by $4^{v_2(u)}$ forces $d w_0^2 \equiv u_0^2 \equiv 1 \pmod 8$, contradicting $d \equiv 3, 7 \pmod 8$ (blocked in $\mathbb{Q}_2$).
  - For $d \in \{-7, 21\}$, reducing modulo $7$ gives $w^2 \equiv 390 r^2 s^2 \equiv 5 r^2 s^2 \pmod 7$; since $\left(\frac{5}{7}\right) = -1$, this forces $7 \mid r s$ and $7 \mid w$. Writing $w = 7 w_1$ and dividing by $7$ gives $7 w_1^2 \equiv (d/7) r^4 + (35721/(7 d)) s^4 \pmod 7$, which is nonzero modulo $7$ since $v_7(d) = v_7(35721/d) = 1$ and $\gcd(r, s) = 1$ (blocked in $\mathbb{Q}_7$).
  - Hence $\operatorname{Sel}^{(\hat\phi)}(E'_{126}/\mathbb{Q}) = \{1, -3\}$ (size $2$, realized by $O$ and $(-147, 0)$ on $E'_{126}: y^2 = x(x + 147)(x + 243)$).

By (3.2), $2^r \le (2 \cdot 2)/4 = 1$, so $\operatorname{rank} E_{126}(\mathbb{Q}) = 0$. Since $5 \nmid 2 \cdot 576 \cdot 35721$ and $\# E_{126}(\mathbb{F}_5) = 4$, injectivity of torsion reduction yields $E_{126}(\mathbb{Q}) = \{O, (0, 0), (3, 0), (192, 0)\}$. These four points correspond to $\tau \in \{\infty, 0, \frac{27}{64}, 27\}$: $\tau = \infty$ gives $z \in \{0, \infty\}$; $\tau = 0$ gives $z^2 = -27$; $\tau = 27$ gives $z^2 = 27$ ($y_1 = 0$, $\operatorname{disc}(R) = 0$); and $\tau = 27/64$ gives $16 z^4 + 837 z^2 + 11664 = 0$, which has no real roots. This proves Theorem 2(1).

*(Remark on [1]'s curve $C$.)* Under $\tau(R) = (3 R + 1)^6/(4 R(R - 1)^2(9 R - 1)^2)$ with $R = r^2$, one has identically $64\tau(R) - 27 = G(R)/(R(R - 1)^2(9 R - 1)^2)$, where $G(R) = 11664 F_{12}(R)$ is the sextic defining the rank-$2$ genus-$2$ curve $C: Z^2 = G(R)$ of [1, Section 5.2]. Of the $14$ rational points on $C$ determined in [1], the six finite degenerate points lie over $R \in \{0, 1/9, 1\}$ ($\tau = \infty$), two lie over $R = -1/3$ ($\tau = 0$), and the remaining four lie over $R \in \{-1/15, -5/3\}$, both evaluating to $\tau = -27/80$---precisely the constant $\tau$-invariant of Component 1 of $\mathcal{M}_{2a}$ [1, Section 5.2]. Passing directly to $\mathbb{P}^1_\tau$ retains the squareness of $R = r^2$ and $\tau - 27 = y_1^2$, descending immediately from rank $2$ to rank $0$.

### 3.2 Closure of $4$-$R_5$ Sextuples on $2 P_{\mathrm{deg}, 3}$ ($E_{234}$)

On $F_\mu$, applying the duplication formula to $P_{\mathrm{deg}, 3} = (-3, y_1)$ ($y_1^2 = \tau - 27$) yields
$$
X(2 P_{\mathrm{deg}, 3}) + 4 = \frac{256\tau - 351}{4(\tau - 27)}.
$$
Thus $p + 1 = (X(2 P_{\mathrm{deg}, 3}) + 4)/4 \in (\mathbb{Q}^\times)^2$ holds if and only if $(\tau - 27)(256\tau - 351) \in (\mathbb{Q}^\times)^2$. Together with $\tau = \mu^2 \in (\mathbb{Q}^\times)^2$, setting $x := (256\tau - 351)/9$ yields
$$
x(x + 39)(x - 729) = \frac{65536}{729}\,\tau(\tau - 27)(256\tau - 351) \in \mathbb{Q}^2,
$$
giving a rational point on $E_{234} : y^2 = x(x + 39)(x - 729)$ ($A = -690$, $B = -28431 = -3^7 \cdot 13$; $A' = 1380$, $B' = 589824 = 2^{16} \cdot 3^2$).

- *Computation of $\operatorname{Sel}^{(\phi)}(E_{234}/\mathbb{Q})$ ($d \in \{\pm 1, \pm 3, \pm 13, \pm 39\}$):*
  Multiplying $w^2 = d r^4 - 690 r^2 s^2 - (28431/d) s^4$ by $d$ and completing the square yields
  $$
  d w^2 = u^2 - 9 \cdot 2^{14} s^4, \qquad u := d r^2 - 345 s^2. \tag{3.3}
  $$
  Every $d \in \{-1, 3, -3, 13, -13, 39\}$ satisfies $d \not\equiv 1 \pmod 8$. Since $\gcd(r, s) = 1$ and $345 \equiv 1 \pmod 8$, if $r, s$ have opposite parity then $v_2(u) = 0$; if both are odd then $u \equiv d - 1 \not\equiv 0 \pmod 8$, so $v_2(u) \in \{1, 2\}$. In every case $v_2(u^2) \le 4 < 14 \le v_2(9 \cdot 2^{14} s^4)$, so dividing (3.3) by $4^{v_2(u)}$ forces $d w_0^2 \equiv u_0^2 \equiv 1 \pmod 8$, a contradiction (all six divisors blocked in $\mathbb{Q}_2$). Hence $\operatorname{Sel}^{(\phi)}(E_{234}/\mathbb{Q}) = \{1, -39\}$ (size $2$, realized by $O, (-39, 0)$).
- *Computation of $\operatorname{Sel}^{(\hat\phi)}(E'_{234}/\mathbb{Q})$ ($d \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$):*
  - For $d < 0$, since $(A')^2 - 4 B' = 1380^2 - 4 \cdot 589824 = -454896 < 0$, the quadratic form $d X^2 + 1380 X Y + (B'/d) Y^2$ is strictly negative definite on $\mathbb{R}^2 \setminus \{(0, 0)\}$ (blocked over $\mathbb{R}$).
  - For $d = 2$, $2 r^4 + 1380 r^2 s^2 + 294912 s^4 \equiv 2 r^4 + 2 r^2 s^2 + 7 s^4 \equiv 2(r^2 + 7 s^2)^2 \pmod{13}$. Since $\left(\frac{-7}{13}\right) = \left(\frac{6}{13}\right) = -1$ and $\left(\frac{2}{13}\right) = -1$, for every $(r, s) \not\equiv (0, 0) \pmod{13}$ the value is a nonzero quadratic non-residue modulo $13$ (blocked in $\mathbb{Q}_{13}$).
  - For $d = 6$, $w^2 = 6 r^4 + 1380 r^2 s^2 + 98304 s^4$ forces $3 \mid w$; dividing by $3$ gives $3 w_1^2 \equiv 2 r^4 + r^2 s^2 + 2 s^4 \equiv 2 \pmod 3$ for every coprime pair $(r, s)$ (blocked in $\mathbb{Q}_3$).
  - Hence $\operatorname{Sel}^{(\hat\phi)}(E'_{234}/\mathbb{Q}) = \{1, 3\}$ (size $2$, realized by $O$ and the rational $4$-torsion point $(768, \pm 41472)$ on $E'_{234}$).

By (3.2), $\operatorname{rank} E_{234}(\mathbb{Q}) = 0$. Since $7 \nmid 2 \cdot 28431 \cdot 589824$ and $\# E_{234}(\mathbb{F}_7) = 4$, we obtain $E_{234}(\mathbb{Q}) = \{O, (0, 0), (-39, 0), (729, 0)\}$, forcing $\tau \in \{\infty, 0, \frac{351}{256}, 27\}$. Here $\tau \in \{\infty, 0, 27\}$ are degenerate, while $\tau = 351/256$ gives $p + 1 = 0$ ($X(2 P_{\mathrm{deg}, 3}) = -4$, impossible on $F_k(\mathbb{Q})$, and indeed $\tau - 27 < 0$ is not a real square). When $z \in \mathbb{Q}^\times$, both $\tau \in (\mathbb{Q}^\times)^2$ and $\tau - 27 \in (\mathbb{Q}^\times)^2$ hold, and the fibre field $K = \mathbb{Q}(k)$ has odd degree $[K : \mathbb{Q}] \in \{1, 3\}$, so $p + 1 \in (K^\times)^2 \iff p + 1 \in (\mathbb{Q}^\times)^2$. This proves Theorem 2(2).

**Remark 3.1 (Sharpness of $z \in \mathbb{Q}^\times$ vs. $\tau \in \mathbb{Q}$ on $2 P_{\mathrm{deg}, 3}$).** The standing hypothesis $z \in \mathbb{Q}^\times$ in Theorem 2(2) cannot be weakened to merely $\tau \in \mathbb{Q}$ when allowing arbitrary extension fields $K = \mathbb{Q}(k)$. Indeed, on $P_F = 2 P_{\mathrm{deg}, 3}$ we have $p + 1 = (256\tau - 351)/(16(\tau - 27)) = (256\tau - 351)/(16 y_1^2)$. Because $y_1 = y_1(k) \in \mathbb{Q}(k)$ always lies in $K = \mathbb{Q}(k)$, *any* rational $\tau > 27$ for which $256\tau - 351 = c^2$ is a rational square makes $p + 1 = (c/(4 y_1))^2 \in (K^\times)^2$ automatically, even though $y_1 \notin \mathbb{Q}$ and $p + 1 \notin (\mathbb{Q}^\times)^2$. Concretely, taking $c = 100$ gives $\tau = \frac{10351}{256}$ and $y_1^2 = \frac{3439}{256}$; the polynomial $64(3 k^2 + 1)^6 - 10351 k^2(k^2 - 1)^2(9 k^2 - 1)^2$ is irreducible of degree $12$ over $\mathbb{Q}$ with $12$ real roots, and over $K = \mathbb{Q}(k)$ one has $p = \frac{156561}{3439}$, $p + 1 = \frac{160000}{3439} = (25/y_1)^2 \in (K^\times)^2$, and direct substitution into (1.6) and (1.8) (certified in `cert2_rank0_elliptic_closures.py`) produces six pairwise distinct nonzero elements of $K$, all $15$ nonzero pairwise squares in $K$, exact $R_5 = 0$ on the four faces omitting $a_1, \dots, a_4$, nonzero $R_5$ on the other two faces, and $P_6 \ne 0$. Thus $z \in \mathbb{Q}^\times$ (which forces both $\tau, \tau - 27 \in (\mathbb{Q}^\times)^2$ and odd degree $[K : \mathbb{Q}] \in \{1, 3\}$) is genuinely sharp.

### 3.3 Closure of $4$-$R_5$ Sextuples on $3 P_{\mathrm{deg}, 3}$ ($E_{156}$)

Adding $P_{\mathrm{deg}, 3} = (-3, y_1)$ to $2 P_{\mathrm{deg}, 3}$ on $F_\mu$ gives identically
$$
X(3 P_{\mathrm{deg}, 3}) + 4 = \frac{(16\tau + 297)(256\tau^2 - 4752\tau + 729)}{81(28\tau - 27)^2}.
$$
Setting $X := (16\tau + 297)/81$ gives $256\tau^2 - 4752\tau + 729 = 6561(X^2 - 11 X + 27)$, so $p + 1 = (X(3 P_{\mathrm{deg}, 3}) + 4)/4 \in (\mathbb{Q}^\times)^2$ maps directly onto $E_{156} : y^2 = X(X^2 - 11 X + 27)$ ($A = -11$, $B = 27 = 3^3$; $A' = 22$, $B' = 13$).

- *Computation of $\operatorname{Sel}^{(\phi)}(E_{156}/\mathbb{Q})$ ($d \in \{\pm 1, \pm 3\}$):* For $d \in \{-1, -3\}$, all three coefficients $d, -11, 27/d$ are strictly negative, so $d r^4 - 11 r^2 s^2 + (27/d) s^4 < 0$ for all $(r, s) \in \mathbb{R}^2 \setminus \{(0, 0)\}$ (blocked over $\mathbb{R}$). Hence $\operatorname{Sel}^{(\phi)}(E_{156}/\mathbb{Q}) = \{1, 3\}$ (size $2$, realized by $O, (0, 0)$).
- *Computation of $\operatorname{Sel}^{(\hat\phi)}(E'_{156}/\mathbb{Q})$ ($d \in \{\pm 1, \pm 13\}$):* For $d \in \{-1, -13\}$, reducing modulo $3$ gives $d r^4 + 22 r^2 s^2 + (13/d) s^4 \equiv -(r^4 - r^2 s^2 + s^4) \equiv -1 \pmod 3$ for every coprime pair $(r, s)$ (blocked in $\mathbb{Q}_3$). Hence $\operatorname{Sel}^{(\hat\phi)}(E'_{156}/\mathbb{Q}) = \{1, 13\}$ (size $2$, realized by $O, (0, 0)$).

By (3.2), $\operatorname{rank} E_{156}(\mathbb{Q}) = 0$. Since $5 \nmid 2 \cdot 27 \cdot 13$ and $\# E_{156}(\mathbb{F}_5) = 6$, the six exhibited rational points $E_{156}(\mathbb{Q}) = \{O, (0, 0), (3, \pm 3), (9, \pm 9)\}$ exhaust $E_{156}(\mathbb{Q})$. Under $X = (16\tau + 297)/81$, these correspond to $\tau \in \{\infty, -\frac{297}{16}, -\frac{27}{8}, 27\}$, all negative or degenerate. Hence $p + 1 \notin (\mathbb{Q}^\times)^2$ for every $\tau \in \mathbb{Q}$, and whenever $z \in \mathbb{Q}^\times$ (so $[K : \mathbb{Q}] \in \{1, 3\}$ is odd), odd-degree squareclass injectivity yields $p + 1 \notin (K^\times)^2$ as well. This proves Theorem 2(3). $\square$

---

## 4. Proof of Theorem 3: Complete Level-$\le 3$ Collinear-Triple Closures ($H_{6G}$, $H_2$, $H_{3P, \pm T}$)

### 4.1 Universal Double-Regular Quintuple Family and Reduction to $H_{6G}$ and $H_2$

Take $P_F = 3 P_{\mathrm{deg}, 3} = 6 G_{\mathrm{univ}}(k)$ and $P_1 = P_{\mathrm{deg}, 3}$ (so $P_2 = 2 P_{\mathrm{deg}, 3}$ and $P_3 = -3 P_{\mathrm{deg}, 3}$ all lie in $2 F_k(\mathbb{Q})$). Direct rational-function computation in $\mathbb{Q}(z)$ (certified in `cert3_genus2_selmer_chabauty_k171.py`) yields
$$
\frac{1 + t^2}{p + 1} = \left(\frac{2(16 z^8 + 4833 z^6 + 247131 z^4 + 3523257 z^2 + 8503056)}{(8 z^4 + 297 z^2 + 5832)^2}\right)^2, \tag{4.1}
$$
$$
\frac{1 - a_5 t}{p + 1} = \frac{4 P_{6a}(z^2)}{(8 z^4 + 297 z^2 + 5832)^2}, \qquad
\frac{1 - a_6 t}{p + 1} = \frac{4 P_{6b}(z^2)}{(8 z^4 + 297 z^2 + 5832)^2}, \tag{4.2}
$$
where $P_{6a}(u)$ is given by (1.17) and $P_{6b}(u) = u^4 + 3294 u^3 + 220887 u^2 + 4704237 u + 34012224 = \frac{u^4}{729^2} P_{6a}(729/u)$. Furthermore, over $\mathbb{Q}(k)$, the four halves $Q_i \in 2^{-1}(6 G_{\mathrm{univ}}(k)) = 3 G_{\mathrm{univ}}(k) + F_k[2]$ satisfy $\frac{1 - a_i t}{p + 1} \in (\mathbb{Q}(k)^\times)^2$ for all $i = 1, 2, 3, 4$: by Theorem 1(4) all four lie in a common squareclass, and evaluating at $Q_1 = 3 G_{\mathrm{univ}}(k)$ yields the explicit identity
$$
\frac{1 - a_1 t}{p + 1} = \left(\frac{18(k^2 - 1)(9 k^2 - 1)(9 k^4 - 9 k^3 + 12 k^2 + 3 k + 1)(9 k^4 + 9 k^3 + 12 k^2 - 3 k + 1)}{5832 k^{12} + 729 k^{10} + 34020 k^8 - 11610 k^6 + 3780 k^4 + 9 k^2 + 8}\right)^2.
$$

By (2.4) and Theorem 1(3), for every $k \in \mathbb{Q} \setminus \{0, \pm 1, \pm \tfrac{1}{3}\}$ outside the finite locus where a denominator vanishes, an entry vanishes, or two entries collide, all $10$ pairwise products $1 + b_u b_v$ among $\{b_1(k), b_2(k), b_3(k), b_4(k), b_7(k)\}$ are rational squares. At $k = 2$, all five entries are verified to be distinct and nonzero, with $10/10$ exact nonzero rational squares, $R_4(b_1, b_2, b_3, b_4) = 0$, $R_5(b_1, b_2, b_3, b_4, b_7) = 0$, and $P_6 = 0$ on the four faces of $\{b_1, \dots, b_7\}$ deleting $b_1, \dots, b_4$; since $R_4(b_1, \dots, b_4)$ and $R_5(b_1, \dots, b_4, b_7)$ are rational functions of $k$ vanishing identically (verified symbolically), this establishes the constructive part of Theorem 3(2). (The $T_3$-translates $(6 G \pm T_3,\, P_{\mathrm{deg}, 3} \mp T_3)$ yield the exact same $7$-tuple modulo $\mathrm{O}(2, \mathbb{Q})$ Cayley rotation permuting $\{b_5, b_6, b_7\}$.)

By (2.4) and (4.1)–(4.2), for $i \in \{1, 2, 3, 4, 7\}$,
$$
1 + b_i b_5 \equiv \frac{p + 1}{1 - a_5 t} \equiv P_{6a}(z^2) \pmod{(\mathbb{Q}^\times)^2}, \qquad
1 + b_i b_6 \equiv \frac{p + 1}{1 - a_6 t} \equiv P_{6b}(z^2) = \frac{z^8}{729^2} P_{6a}\!\left(\frac{729}{z^2}\right) \pmod{(\mathbb{Q}^\times)^2},
$$
and
$$
1 + b_5 b_6 = \frac{(1 + t^2)(p + 1)}{(1 - a_5 t)(1 - a_6 t)} \equiv P_{6a}(z^2) P_{6b}(z^2) = z^8 Q_6(\tau) \pmod{(\mathbb{Q}^\times)^2},
$$
where $Q_6(\tau) = 16384\tau^4 + 13020480\tau^3 + 21590064\tau^2 + 62040816\tau + 26040609$ (exact identity in $\mathbb{Q}(z)$ via $\tau = (z^2 + 27)^2/(4 z^2)$). Putting $u = z^2$ (for $b_5$) or $u = (27/z)^2$ (for $b_6$) gives $u P_{6a}(u) = \square$ on $H_{6G}$ in (1.18), while multiplying $Q_6(\tau) = \square$ by $\tau - 27 = y_1^2$ gives $(\tau - 27) Q_6(\tau) = \square$ on $H_2$ in (1.19).

### 4.2 Monogenicity, Class Number One, and Exact $2$-Saturation in $K_4$

Let $f_4(t) := t^4 - t^3 - t - 2$ and $K_4 := \mathbb{Q}[t]/(f_4(t))$. Direct computation gives $\operatorname{disc}(f_4) = -2943 = -3^3 \cdot 109$ (with $109$ prime).
- *Monogenicity ($\mathcal{O}_{K_4} = \mathbb{Z}[t]$):* Since $109$ occurs to exponent $1$ in $\operatorname{disc}(f_4)$, only $3$ can divide $[\mathcal{O}_{K_4} : \mathbb{Z}[t]]$. Substituting $t = 1 + y$ yields $f_4(1 + y) = y^4 + 3 y^3 + 3 y^2 - 3$, which is $3$-Eisenstein; hence $3 \nmid [\mathcal{O}_{K_4} : \mathbb{Z}[t]]$, proving $\mathcal{O}_{K_4} = \mathbb{Z}[t]$ and $\operatorname{disc}(K_4) = -2943$.
- *Signature and Class Number One:* Since $f_4(-1) = 1 > 0$, $f_4(0) = -2 < 0$, and $f_4(2) = 4 > 0$, $f_4$ has at least two real roots, and $\operatorname{disc}(K_4) < 0$ rules out $(r_1, r_2) \in \{(4, 0), (0, 2)\}$; hence $(r_1, r_2) = (2, 1)$ and $\mu(K_4) = \{\pm 1\}$. Using $\pi > 3$ and $2943 < 55^2$, Minkowski's bound satisfies
  $$
  M_{K_4} = \frac{4!}{4^4}\left(\frac{4}{\pi}\right)\sqrt{2943} < \frac{3}{8 \cdot 3} \cdot 55 = \frac{55}{8} < 7.
  $$
  Thus $\operatorname{Cl}(K_4)$ is generated by prime ideals of norm $\le 6$, lying above $p \in \{2, 3, 5\}$:
  - $p = 2$: $f_4(t) \equiv t(t^3 + t^2 + 1) \pmod 2$ (cubic irreducible mod $2$), yielding $\mathfrak{P}_{2, 1} = (2, t)$ of norm $2$ and $\mathfrak{P}_{2, 3}$ of norm $8 > 6$. Since $N_{K_4/\mathbb{Q}}(t) = -2$, $\mathfrak{P}_{2, 1} = (t)$ is principal.
  - $p = 3$: $f_4(t) \equiv (t - 1)^4 \pmod 3$, yielding the unique prime $\mathfrak{P}_3 = (3, t - 1)$ of norm $3$. Since $N_{K_4/\mathbb{Q}}(t - 1) = -3$, $\mathfrak{P}_3 = (t - 1)$ is principal.
  - $p = 5$: $f_4(t)$ is irreducible modulo $5$, giving one prime $(5)$ of norm $625 > 6$.
  Therefore $\operatorname{Cl}(K_4) = 1$ unconditionally.
- *Bad primes and $S$-unit $2$-saturation:* The monic quintics of $H_{6G}$ and $H_2$ have exact discriminants $-2^{72} \cdot 3^{79} \cdot 109$ and $-2^{72} \cdot 3^{123} \cdot 109$ respectively, so $S = \{2, 3, 109\}$ for both curves. Over $p = 109$, $f_4(t) \equiv (t + 3)(t + 92)(t + 61)^2 \pmod{109}$, giving three distinct degree-$1$ primes above $109$, and in total $|S_{K_4}| = 2 + 1 + 3 = 6$ primes above $S$. Since $\operatorname{Cl}(K_4) = 1$ and $(r_1, r_2) = (2, 1)$, Dirichlet's $S$-unit theorem gives
  $$
  \dim_{\mathbb{F}_2} K_4(S_{K_4}, 2) = 1 + (r_1 + r_2 - 1) + |S_{K_4}| = 1 + 2 + 6 = 9. \tag{4.3}
  $$
  Appendix A.1 lists nine explicit elements $u_1, \dots, u_9 \in \mathcal{O}_{K_4} = \mathbb{Z}[t]$ generating $\mu(K_4)$, the two fundamental units, and the six distinct prime ideals in $S_{K_4}$. Evaluating the Legendre symbols $\left(\frac{u_j(r_q)}{q}\right) \in \mathbb{F}_2$ at nine split degree-$1$ primes $q \notin S$ ($q \le 47$, with $f_4(r_q) \equiv 0 \pmod q$) yields an $\mathbb{F}_2$-matrix of exact rank $9/9$, certifying unconditionally that $\{u_1, \dots, u_9\}$ is an $\mathbb{F}_2$-basis of $K_4(S_{K_4}, 2)$.

### 4.3 Exact Schaefer $2$-Descent and Torsion Closures on $H_{6G}$ and $H_2$

Both $H_{6G}$ and $H_2$ have the $(1 + 4)$-factored monic form $Y^2 = (X - a) G_4(X)$ with $G_4$ irreducible over $\mathbb{Q}$ and root $\theta \in K_4$ (where $K_4$ is the degree-$4$ root field rather than the Galois splitting field, since $\operatorname{disc}(K_4) = -3^3 \cdot 109$ is non-square; explicit integral expressions for $\theta_{6G}$ and $\theta_{H_2}$ are recorded in Appendix A.1).

By Schaefer [6] and Stoll [7], for $F(X) = (X - a) G_4(X)$ with étale algebra $A = \mathbb{Q} \times K_4$, the $2$-Selmer group $\operatorname{Sel}^{(2)}(J/\mathbb{Q})$ sits inside the kernel of the norm map $N : (\mathbb{Q} \times K_4)(S, 2) \to \mathbb{Q}(S, 2)$, which is parametrized isomorphically by $K_4(S_{K_4}, 2)$ via $\alpha \mapsto (N_{K_4/\mathbb{Q}}(\alpha),\, \alpha)$ (dimension $9$ over $\mathbb{F}_2$), cut out by membership in the local Kummer images $\operatorname{im}(\delta_v) \subset A_v^\times / (A_v^\times)^2$ at $v \in \{\infty\} \cup S$. By [7, Lemma 4.3], for a genus-$2$ Jacobian with monic degree-$5$ polynomial $F$ having $d_v$ irreducible factors over $\mathbb{Q}_v$, one has $\dim_{\mathbb{F}_2} J(\mathbb{Q}_v)[2] = d_v - 1$ and exact local image dimensions
$$
\dim_{\mathbb{F}_2} \operatorname{im}(\delta_\infty) = (d_\infty - 1) - 2, \qquad
\dim_{\mathbb{F}_2} \operatorname{im}(\delta_p) = (d_p - 1) + 2\delta_{p, 2}. \tag{4.4}
$$
Since $d_\infty = 1 + r_1 + r_2 = 4$, $d_2 = 1 + 2 = 3$, $d_3 = 1 + 1 = 2$, and $d_{109} = 1 + 3 = 4$, the exact expected local dimensions are $1$ at $v = \infty$, $4$ at $p = 2$, $1$ at $p = 3$, and $3$ at $p = 109$.

Because every prime ideal $\mathfrak{P} = (\pi_\mathfrak{P})$ in $S_{K_4}$ is principal with generator $\pi_\mathfrak{P} \in \{u_4, \dots, u_9\}$, the exact local squareclass maps $\mathcal{O}_{K_4, \mathfrak{P}}^\times / (\mathcal{O}_{K_4, \mathfrak{P}}^\times)^2$ are computed completely algebraically: at odd primes $p \in \{3, 109\}$ via exact residue Legendre symbols; at $\mathfrak{P}_{2, 1}$ via evaluation at $t \equiv 6 \pmod 8$; at the unramified cubic prime $\mathfrak{P}_{2, 3}$ via the exact $64$-element $1$-unit quotient $(1 + 2\mathcal{O}_{\mathfrak{P}_{2, 3}}/8\mathcal{O}_{\mathfrak{P}_{2, 3}})/(\text{squares}) \cong \mathbb{F}_2^4$; and at $v = \infty$ via exact rational bisection on the two real roots of $f_4$ in $(-1, 0)$ and $(1, 2)$.

Exhibiting explicit local points in $J(\mathbb{Q}_v)$ spanning the full expected dimension at every place $v \in \{\infty, 2, 3, 109\}$ (tabulated in Appendix A.1) certifies $\operatorname{im}(\delta_v)$ *exactly* (not merely a subspace) for both curves, yielding linear systems on $K_4(S_{K_4}, 2) \cong \mathbb{F}_2^9$ whose kernels each have exact dimension $\mathbf{1}$. Since $J(\mathbb{Q})[2] = \{O, [(a, 0) - \infty]\} \cong \mathbb{F}_2$ has dimension $1$ on both curves, we obtain unconditionally $\operatorname{rank} \operatorname{Jac}(H_{6G})(\mathbb{Q}) = \operatorname{rank} \operatorname{Jac}(H_2)(\mathbb{Q}) = 0$.

Finally, both curves have good reduction at $p = 5, 7 \notin S$, so by Katz's torsion-reduction injectivity theorem [8, Appendix], $J(\mathbb{Q}) = J(\mathbb{Q})_{\mathrm{tors}} \hookrightarrow J(\mathbb{F}_p)$ is injective for $p \in \{5, 7\}$.
- On **$H_2$**: direct enumeration modulo $5$ shows $H_2(\mathbb{F}_5) = \{\infty, (2, 0)\}$ (size $2$). Since $P \mapsto [P - \infty]$ is injective on $H_2(\mathbb{Q})$ and $J(H_2)(\mathbb{Q}) \hookrightarrow J(H_2)(\mathbb{F}_5)$ is injective, each residue disc modulo $5$ contains at most one rational point; hence $H_2(\mathbb{Q}) = \{\infty, (6912, 0)\}$, forcing $\tau \in \{\infty, 27\}$.
- On **$H_{6G}$**: exact point counts over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$ yield $\# H_{6G}(\mathbb{F}_5) = 6$, $\# H_{6G}(\mathbb{F}_{25}) = 30 \implies \# J(\mathbb{F}_5) = (6^2 + 30)/2 - 5 = 28$, and $\# H_{6G}(\mathbb{F}_7) = 5$, $\# H_{6G}(\mathbb{F}_{49}) = 69 \implies \# J(\mathbb{F}_7) = (5^2 + 69)/2 - 7 = 40$. Therefore $|J(H_{6G})(\mathbb{Q})| \mid \gcd(28, 40) = 4$. The affine points of $H_{6G}(\mathbb{F}_5)$ are $(0, 0)$, $(2, \pm 1)$, and $(4, \pm 1)$. Exact Cantor arithmetic over $\mathbb{F}_5$ shows that $[(2, \pm 1) - \infty]$ have order $28$ and $[(4, \pm 1) - \infty]$ have order $14$ in $J(\mathbb{F}_5)$; in particular $4[P - \infty] \ne 0$ for every non-Weierstrass point of $H_{6G}(\mathbb{F}_5)$. Hence no rational point of $H_{6G}(\mathbb{Q})$ reduces outside $\{\infty, (0, 0)\}$, and injectivity of $J(\mathbb{Q}) \hookrightarrow J(\mathbb{F}_5)$ gives $H_{6G}(\mathbb{Q}) = \{\infty, (0, 0)\}$, forcing $z \in \{0, \infty\}$.

This completes the proof of Theorem 3(2).

### 4.4 Orbit Exhaustion and Exact Rank-$0$ Closure of $H_{3P, \pm T}$ Over $K_4'$

We first verify the partition of all non-degenerate collinear triples $(P_1, P_2, P_3) \in \langle P_{\mathrm{deg}, 3}, T_3 \rangle^3$ with $P_i = m_i P_{\mathrm{deg}, 3} + b_i T_3$, $m_1 + m_2 + m_3 = 0$, $1 \le |m_i| \le 3$, $P_1 \ne P_2$, and $P_F = -P_3 \notin \mathcal{D}_{\mathrm{deg}}(k)$ (hence $|m_3| \in \{2, 3\}$). Since swapping $P_1 \leftrightarrow P_2$ leaves the secant line and Cayley shift $t(\lambda)$ invariant, we fix global negation $(P_1, P_2, P_3) \mapsto (-P_1, -P_2, -P_3)$ so that $m_F := -m_3 \in \{2, 3\}$ and impose the ordering convention $m_1 \le m_2$ for both values of $m_F$ (retaining both orders of $(b_1, b_2)$ when $m_1 = m_2 = 1$; without ordering $m_1 \le m_2$ when $m_1 \ne m_2$, there are $6 + 36 = 42$ ordered pairs after global negation alone). Recording $(P_F, P_1)$ under this convention yields exactly $24$ representative pairs:
- $m_F = 2$, $(m_1, m_2) = (1, 1)$ with $b_1 \ne b_2$ ($6$ ordered pairs $(P_F, P_1)$, since $b_1 = b_2$ gives $P_1 = P_2$, tangent degeneracy): these form Orbit 1, where $64\tau - 27 = (16 z^4 + 837 z^2 + 11664)/z^2$ divides the squarefree part of at least one of $q^*(t)$, $(1 - a_5 t)/(p + 1)$, or $(1 - a_6 t)/(p + 1)$ (closed by $E_{126}$ in Theorem 2(1)).
- $(m_1, m_2, m_3)$ a permutation of $(1, 2, -3)$ with $m_F = -m_3 \in \{2, 3\}$: for each choice of $b_1, b_2 \in \mathbb{Z}/3\mathbb{Z}$ ($9$ pairs), choosing $P_F = 3 P_{\mathrm{deg}, 3} + (b_1 + b_2) T_3$ ($m_1 = 1$) or $P_F = 2 P_{\mathrm{deg}, 3} + b_2 T_3$ ($m_1 = -1$) gives $18$ ordered pairs $(P_F, P_1)$.
  - The $3$ aligned choices $b_1 \equiv b_2 \pmod 3$ ($6$ ordered pairs) form Orbit 2: on all $6$ pairs, the squarefree part of at least one of $q^*(t)$, $(1 - a_5 t)/(p + 1)$, or $(1 - a_6 t)/(p + 1)$ equals $P_{6a}(z^2)$ or $P_{6b}(z^2) = (z^8/729^2) P_{6a}(729/z^2)$ (closed by $H_{6G}$ above).
  - The $6$ twisted choices $b_1 \not\equiv b_2 \pmod 3$ ($12$ ordered pairs) form Orbit 3: direct symbolic evaluation of all $12$ pairs in $\mathbb{Q}(z)$ (certified exhaustively in `cert3_genus2_selmer_chabauty_k171.py`) confirms that on every single pair, at least one of $q^*(t)$, $(1 - a_5 t)/(p + 1)$, or $(1 - a_6 t)/(p + 1)$ has squarefree part $G_4(z^2)$ of (1.20a) or its reciprocal $G_{4, \mathrm{recip}}(z^2) := 436 z^8 + 39420 z^6 + 1355940 z^4 + 21474153 z^2 + 136048896 = (z^8/729^2) G_4(729/z^2)$.

Thus every rational (or cyclic-cubic-over-$\mathbb{Q}(z)$) Diophantine septuple in Orbit 3 yields a rational point with $u = z^2$ or $u = (27/z)^2$ on $H_{3P, \pm T}: y^2 = u \cdot G_4(u)$, whose monic integral model (1.20b) has exact discriminant $2^{104} \cdot 3^{79} \cdot 47 \cdot 109^2$, so $S = \{2, 3, 47, 109\}$.

Let $f_4'(t) := t^4 - t^3 + 3 t^2 - t + 4$ and let $K_4' := \mathbb{Q}[t]/(f_4'(t))$ be its quartic root field (non-Galois, since $\operatorname{disc}(f_4') = 5076 = 2^2 \cdot 3^3 \cdot 47$ is non-square). The monic quartic factor $G_{4, \mathrm{mon}}$ of (1.20b) has an explicit integral root $\theta' \in \mathbb{Z}[t]$ in $K_4'$ (Appendix A.2).
- *Monogenicity ($\mathcal{O}_{K_4'} = \mathbb{Z}[t]$):* Since $47$ is prime (exponent $1$), only $2$ and $3$ can divide $[\mathcal{O}_{K_4'} : \mathbb{Z}[t]]$. At $p = 3$, $f_4'(1 + y) = y^4 + 3 y^3 + 6 y^2 + 6 y + 6$ is $3$-Eisenstein, so $3 \nmid [\mathcal{O}_{K_4'} : \mathbb{Z}[t]]$. At $p = 2$, $f_4'(t) - t(t + 1)^3 = 2(-2 t^3 - t + 2)$ with $-2 t^3 - t + 2 \equiv t \pmod 2$ coprime to $t + 1$ in $\mathbb{F}_2[t]$; by Dedekind's criterion, $2 \nmid [\mathcal{O}_{K_4'} : \mathbb{Z}[t]]$. Hence $\mathcal{O}_{K_4'} = \mathbb{Z}[t]$ and $\operatorname{disc}(K_4') = 5076$.
- *Signature, Roots of Unity, and $\operatorname{Cl}_S(K_4') = 1$:* Since $f_4'(t) = (t^2 - \tfrac{1}{2} t + 1)^2 + \tfrac{3}{4} t^2 + 3 > 0$ for all $t \in \mathbb{R}$, $K_4'$ is totally complex ($(r_1, r_2) = (0, 2)$). Modulo $5$ and $7$, $f_4'$ splits as $(t + 1)(t^3 + 3 t^2 + 4) \pmod 5$ and $(t + 2)(t^3 + 4 t^2 + 2 t + 2) \pmod 7$; since $K_4'$ embeds into both $\mathbb{Q}_5$ and $\mathbb{Q}_7$, any root of unity $\zeta_n \in K_4'$ satisfies $n \mid \gcd(5 - 1, 7 - 1) = 2$, so $\mu(K_4') = \{\pm 1\}$. Using $\pi > 3$ and $5076 < 72^2$, Minkowski's bound satisfies
  $$
  M_{K_4'} = \frac{4!}{4^4}\left(\frac{4}{\pi}\right)^2\sqrt{5076} < \frac{3}{32}\cdot\frac{16}{9}\cdot 72 = 12.
  $$
  Since all primes above $2$ and $3$ already lie in $S_{K_4'}$, the only primes of norm $\le 11$ outside $S_{K_4'}$ are the three degree-$1$ primes $\mathfrak{P}_5 = (5, t + 1)$, $\mathfrak{P}_7 = (7, t + 2)$, and $\mathfrak{P}_{11} = (11, t + 9)$ (as $f_4'$ has splitting type $(1, 3)$ modulo $5, 7, 11$). With $\mathfrak{P}_3 = (3, t - 1) \in S_{K_4'}$, explicit norm and congruence checks confirm $\mathfrak{P}_5 \mathfrak{P}_3 = (-t^2 + t - 3)$ ($N = 15$), $\mathfrak{P}_7 = (t^2 - t + 1)$ ($N = 7$), and $\mathfrak{P}_{11} \mathfrak{P}_3 = (t^3 + t + 1)$ ($N = 33$). Hence every ideal of norm $\le 11$ vanishes in $\operatorname{Cl}_S(K_4')$, proving $\operatorname{Cl}_S(K_4') = 1$ unconditionally.
- *$S$-Unit $2$-Saturation:* Over $S = \{2, 3, 47, 109\}$, $f_4'$ splits as $t(t + 1)^3 \pmod 2$, $(t + 2)^4 \pmod 3$, $(t + 4)^2(t^2 + 38 t + 12) \pmod{47}$, and $(t + 11)(t + 49)(t^2 + 48 t + 72) \pmod{109}$, giving $|S_{K_4'}| = 2 + 1 + 2 + 3 = 8$ primes above $S$. Since $\operatorname{Cl}_S(K_4') = 1$, $(r_1, r_2) = (0, 2)$, and $\mu(K_4') = \{\pm 1\}$, Dirichlet's $S$-unit theorem gives $\dim_{\mathbb{F}_2} K_4'(S_{K_4'}, 2) = 1 + (0 + 2 - 1) + 8 = 10$. The ten explicit $S$-units $u_1, \dots, u_{10} \in \mathcal{O}_{K_4'} = \mathbb{Z}[t]$ tabulated in Appendix A.2 have Legendre-symbol matrix of exact $\mathbb{F}_2$-rank $10/10$ across $13$ split degree-$1$ primes $q \notin S$ ($q \le 71$), certifying unconditionally that $\{u_1, \dots, u_{10}\}$ is an $\mathbb{F}_2$-basis of $K_4'(S_{K_4'}, 2)$.
- *Exact Schaefer $2$-Descent and One-Line Torsion Closure:* Here $d_\infty = 1 + 0 + 2 = 3 \implies \dim_{\mathbb{F}_2}\operatorname{im}(\delta_\infty) = (3 - 1) - 2 = 0$, while $d_2 = 3, d_3 = 2, d_{47} = 3, d_{109} = 4$ give exact expected local dimensions $4$ at $p = 2$, $1$ at $p = 3$, $2$ at $p = 47$, and $3$ at $p = 109$. At $p = 2$, the local squareclass maps are computed completely algebraically via the Hensel $2$-adic root $r_{2, 1} \in 4\mathbb{Z}_2$ at $\mathfrak{P}_{2, 1}$ ($e = f = 1$) and the exact $64$-element unit quotient $(\mathcal{O}_{\mathfrak{P}_{2, 3}}/(t - 1)^7)^\times/\text{squares} \cong \mathbb{F}_2^4$ at $\mathfrak{P}_{2, 3}$ ($e = 3, f = 1$). Purely rational local spanning witnesses in $J(\mathbb{Q}_p)$ (Appendix A.2) span the full expected dimensions $(4/4, 1/1, 2/2, 3/3)$. The resulting linear system on $K_4'(S_{K_4'}, 2) \cong \mathbb{F}_2^{10}$ has kernel of exact dimension $\mathbf{1} = \dim_{\mathbb{F}_2} J(\mathbb{Q})[2]$, proving $\operatorname{rank} \operatorname{Jac}(H_{3P, \pm T})(\mathbb{Q}) = 0$. Finally, exact point counts at the good primes $p = 5$ and $p = 13$ yield $\# H_{3P, \pm T}(\mathbb{F}_5) = 7$, $\# H_{3P, \pm T}(\mathbb{F}_{25}) = 25 \implies \# J(\mathbb{F}_5) = 32$, and $\# H_{3P, \pm T}(\mathbb{F}_{13}) = 8$, $\# H_{3P, \pm T}(\mathbb{F}_{169}) = 182 \implies \# J(\mathbb{F}_{13}) = 110$. By Katz's theorem [8, Appendix], $|J(\mathbb{Q})| \mid \gcd(32, 110) = 2$, forcing $J(\mathbb{Q}) = \{O, [(0, 0) - \infty]\}$ and hence $H_{3P, \pm T}(\mathbb{Q}) = \{\infty, (0, 0)\}$.

This completes the proof of Theorem 3. $\square$

---

## 5. Proof of Theorem 4: Rank-$1$ Midpoint Chabauty–Coleman on $P_8$ and Real Quadratic & Cyclic Cubic $4$-$R_5$ Sextuples

### 5.1 Reduction to $P_8$ and Exact Schaefer $2$-Descent Over $K_5$

Doubling $2 P_{\mathrm{deg}, 3}$ on $F_\mu$ yields identically
$$
X(4 P_{\mathrm{deg}, 3}) + 4 = \frac{65536\tau^5 + 4195418112\tau^4 - 18226446336\tau^3 - 26776438272\tau^2 + 27209779200\tau - 875283327}{16(\tau - 27)(512\tau^2 + 5886\tau - 729)^2}.
$$
Under our standing hypothesis $z \in \mathbb{Q}^\times$, both $\tau = \mu(z)^2 \in (\mathbb{Q}^\times)^2$ and $\tau - 27 = y_1(z)^2 \in (\mathbb{Q}^\times)^2$ are rational squares, and $K = \mathbb{Q}(k)$ has odd degree $[K : \mathbb{Q}] \in \{1, 3\}$; hence $p + 1 = (X(4 P_{\mathrm{deg}, 3}) + 4)/4 \in (K^\times)^2 \iff p + 1 \in (\mathbb{Q}^\times)^2$, which reduces via $X = 16\tau$ to the integral monic degree-$5$ genus-$2$ curve $P_8 : Y^2 = G_5(X)$ in (1.21), with $\operatorname{disc}(G_5) = 2^{16} \cdot 3^{124} \cdot 7877$ ($7877$ prime), so $S = \{2, 3, 7877\}$. Note that $G_5(432) = 172186884^2$ gives the degenerate rational points $(432, \pm 172186884)$ at $\tau = 27$.

Let $f_5(t) := t^5 - 6 t^3 + 6 t - 2$ and let $K_5 := \mathbb{Q}[t]/(f_5(t))$ be its quintic root field (non-Galois, since $\operatorname{disc}(f_5) = 126032 = 2^4 \cdot 7877$ is non-square). The quintic $G_5$ has an explicit integral root $\theta_{P_8} \in \mathbb{Z}[t]$ in $K_5$ (Appendix A.3).
- *Monogenicity ($\mathcal{O}_{K_5} = \mathbb{Z}[t]$):* Since $7877$ is prime (exponent $1$) and $f_5$ is $2$-Eisenstein, no prime divides $[\mathcal{O}_{K_5} : \mathbb{Z}[t]]$; hence $\mathcal{O}_{K_5} = \mathbb{Z}[t]$ and $\operatorname{disc}(K_5) = 2^4 \cdot 7877$.
- *Totally Real Signature and Class Number One:* Sign changes at $-3, -2, 0, \frac{1}{2}, 1, 2, 3$ ($f_5$ takes values $-101, 2, -2, \frac{9}{32}, -1, -6, 97$) isolate all five real roots of $f_5$, so $(r_1, r_2) = (5, 0)$ and $\mu(K_5) = \{\pm 1\}$. Since $126032 < 356^2$, Minkowski's bound satisfies
  $$
  M_{K_5} = \frac{5!}{5^5}\sqrt{126032} < \frac{24}{625} \cdot 356 = \frac{8544}{625} < 14.
  $$
  Checking all rational primes $p \le 13$:
  - $p = 2$: $f_5 \equiv t^5 \pmod 2$, unique prime $\mathfrak{P}_2 = (t)$ of norm $2$, principal ($N(t) = 2$).
  - $p = 3$: $f_5 \equiv (t + 1)(t^4 + 2 t^3 + t^2 + 2 t + 1) \pmod 3$ (quartic irreducible mod $3$), norms $3$ and $81 > 13$; the prime $\mathfrak{P}_{3, 1} = (3, t + 1) = (t^4 - 5 t^2 - t + 3)$ is principal since $N(t^4 - 5 t^2 - t + 3) = 3$ and $t^4 - 5 t^2 - t + 3 \equiv 0 \pmod 3$ at $t \equiv -1$.
  - $p = 5$: $f_5 \equiv (t^2 + 4 t + 1)(t^3 + t^2 + 4 t + 3) \pmod 5$ (both irreducible mod $5$), norms $25$ and $125 > 13$.
  - $p \in \{7, 11, 13\}$: $f_5$ is irreducible modulo $p$, norms $p^5 > 13$.
  Hence $\operatorname{Cl}(K_5) = 1$ unconditionally.
- *$S$-Unit $2$-Saturation and $\ker(N)$:* Over $p = 7877$, $f_5 \equiv (t + 5868)^2 (t^3 + 4018 t^2 + 1288 t + 5089) \pmod{7877}$ (cubic irreducible mod $7877$), so $|S_{K_5}| = 1 + 2 + 2 = 5$, giving $\dim_{\mathbb{F}_2} K_5(S_{K_5}, 2) = 1 + 4 + 5 = 10$. The ten explicit elements $u_1, \dots, u_{10} \in \mathcal{O}_{K_5} = \mathbb{Z}[t]$ listed in Appendix A.3 generate $\mu(K_5)$, the four fundamental units, and the five prime ideals of $S_{K_5}$; their Legendre-symbol matrix across ten split degree-$1$ primes $q \notin S$ ($q \le 53$) has exact $\mathbb{F}_2$-rank $10/10$, certifying unconditionally that $\{u_1, \dots, u_{10}\}$ is an $\mathbb{F}_2$-basis of $K_5(S_{K_5}, 2)$. Restricting to $\ker(N : K_5(S_{K_5}, 2) \to \mathbb{Q}(S, 2))$ leaves an exact $6$-dimensional $\mathbb{F}_2$-subspace.
- *Exact Schaefer $2$-Selmer Group:* For an irreducible degree-$5$ model $Y^2 = G_5(X)$, the local image dimensions are $\dim_{\mathbb{F}_2}\operatorname{im}(\delta_\infty) = (r_1 - 1) - 2 = 2$ and $\dim_{\mathbb{F}_2}\operatorname{im}(\delta_p) = (d_p - 1) + 2\delta_{p, 2}$ [7, Lemma 4.3], yielding exact expected dimensions $2$ at $v = \infty$, $2$ at $p = 2$ ($d_2 = 1$), $1$ at $p = 3$ ($d_3 = 2$), and $1$ at $p = 7877$ ($d_{7877} = 2$). At the totally ramified prime $\mathfrak{P}_2 = (t)$ ($e = 5$), by Hensel's lemma an element $u \in \mathcal{O}_{\mathfrak{P}_2}^\times$ is a square iff it is a square modulo $t^{2 e + 1} = t^{11}$, and the finite unit group $(\mathcal{O}_{\mathfrak{P}_2}/t^{11})^\times$ has order $2^{10} = 1024$ with exact square subgroup of order $16$, giving an explicit pure-algebraic isomorphism onto $\mathbb{F}_2^6$. Local spanning witnesses in $J(\mathbb{Q}_v)$ (Appendix A.3) span the full expected dimensions $(2/2, 2/2, 1/1, 1/1)$. The resulting linear system on $\ker(N) \cong \mathbb{F}_2^6$ has kernel of exact dimension $\mathbf{1}$. Since $G_5$ is irreducible over $\mathbb{Q}$, $\operatorname{Jac}(P_8)(\mathbb{Q})[2] = 0$, proving unconditionally that $\operatorname{rank} \operatorname{Jac}(P_8)(\mathbb{Q}) \le 1$.

### 5.2 Self-Contained Midpoint Chabauty–Coleman Criterion and Two-Prime Closure of $P_8(\mathbb{Q})$

To determine $P_8(\mathbb{Q})$ with zero power-series truncation error and zero floating-point arithmetic, we establish the following self-contained lemma in the spirit of Chabauty [9] and Coleman [10].

**Lemma 5.1 (Midpoint Chabauty Criterion).**
*Let $C : y^2 = F(x)$ be a monic integral degree-$5$ genus-$2$ curve over $\mathbb{Q}$ with good reduction at a prime $p \ge 5$, and suppose $\operatorname{rank} J(\mathbb{Q}) \le 1$. Let $D_0 \in J(\mathbb{Q})$ and $N \ge 1$ be such that the reduced Mumford divisor $D := N D_0 = [u(x), v(x)]$ has $u(x) = (x - x_m)^2 - \Delta$ with $x_m, \Delta \in \mathbb{Z}_p$ satisfying*
$$
v_p(\Delta) = 2, \qquad v_p(F(x_m)) = 0, \qquad v_p(v(x_m)) \ge 1. \tag{5.2}
$$
*Then:*
1. *The Coleman integral $I_0 := \int_D \frac{dx}{y}$ is nonzero (in particular $D_0$ has infinite order, so $\operatorname{rank} J(\mathbb{Q}) = 1$), and $I_1 := \int_D \frac{x\,dx}{y}$ satisfies $\lambda := I_1 / I_0 \in \mathbb{Z}_p$ with $\lambda \equiv x_m \pmod{p^2}$.*
2. *If moreover $\left(\frac{F(x_m)}{p}\right) = -1$, then the annihilating differential $\omega = (x - \lambda)\frac{dx}{y}$ reduces modulo $p$ to $\bar{\omega} = (x - \bar{x}_m)\frac{dx}{y}$, which vanishes at no point of $C(\mathbb{F}_p)$; consequently every residue disc of $C(\mathbb{F}_p)$ contains at most one rational point, and $\# C(\mathbb{Q}) \le \# C(\mathbb{F}_p)$.*

*Proof.* Set $K := \mathbb{Q}_p(\sqrt{\Delta}, \sqrt{F(x_m)})$. Because $v_p(\Delta) = 2$ and $v_p(F(x_m)) = 0$ with $p$ odd, $K/\mathbb{Q}_p$ is unramified, so $v_p$ extends with uniformizer $p$ and value group $\mathbb{Z}$. Let $\delta = \sqrt{\Delta} \in p \mathcal{O}_K^\times$. The divisor $D = [P_1 + P_2 - 2\infty] = [P_1 - \iota(P_2)]$ has $P_1 = (x_m + \delta, y_1)$ and $\iota(P_2) = (x_m - \delta, -y_2)$, where $y_1 = v(x_m) + v'(x_m)\delta$ and $-y_2 = -v(x_m) + v'(x_m)\delta$. From $u \mid (v^2 - F)$ we have $v(x_m)^2 + \Delta v'(x_m)^2 \equiv F(x_m) \pmod{p^2}$; since $v_p(v(x_m)) \ge 1$ and $v_p(F(x_m)) = 0$, this forces $v_p(v'(x_m)\delta) = 0$ and $y_1 \equiv -y_2 \equiv v'(x_m)\delta \not\equiv 0 \pmod p$. Hence $P_1$ and $\iota(P_2)$ lie in the *same* non-Weierstrass residue disc $U_{(\bar{x}_m, \bar{y})} \subset C(K)$.

On $U_{(\bar{x}_m, \bar{y})}$, $t := x - x_m$ is a local parameter with $t(P_1) = +\delta$ and $t(\iota(P_2)) = -\delta$, and $y(t) = y_m \big(1 + (F(x_m + t) - F(x_m))/F(x_m)\big)^{1/2}$ ($y_m = \sqrt{F(x_m)} \equiv \bar{y} \pmod p$) satisfies $y(+\delta) = y_1$ and $y(-\delta) = -y_2$. Since $p$ is odd and $v_p(F(x_m)) = 0$, the reciprocal expands as $1/y(t) = y_m^{-1} \sum_{n=0}^\infty a_n t^n$ with $a_0 = 1$ and all $a_n \in \mathbb{Z}_p$. Termwise Coleman integration from $-\delta$ to $+\delta$ gives
$$
I_0 = \frac{2\delta}{y_m}\sum_{k=0}^\infty \frac{a_{2k}}{2k+1}\Delta^k, \qquad
I_1 - x_m I_0 = \int_{-\delta}^{+\delta} \frac{t\,dt}{y(t)} = \frac{2\delta}{y_m}\sum_{k=0}^\infty \frac{a_{2k+1}}{2k+3}\Delta^{k+1}.
$$
Since $v_p(\Delta) = 2$ and $p \ge 5$, one has $v_p\big(\frac{a_{2k}}{2k+1}\Delta^k\big) \ge 2k - v_p(2k+1) \ge 2$ for every $k \ge 1$ (for $k = 1$, $v_p(3) = 0$; for $k = 2$, $4 - v_p(5) \ge 3$; for $k \ge 3$, $p^{2k-2} \ge 5^{2k-2} > 2k + 1$), while the $k = 0$ term is $a_0 = 1$. Similarly, $v_p\big(\frac{a_{2k+1}}{2k+3}\Delta^{k+1}\big) \ge 2k + 2 - v_p(2k+3) \ge 2$ for every $k \ge 0$ (for $k = 0$, $2 - v_p(3) = 2$; for $k = 1$, $4 - v_p(5) \ge 3$; for $k \ge 2$, $p^{2k} \ge 5^{2k} > 2k + 3$). Therefore $\frac{y_m}{2\delta} I_0 \in 1 + p^2 \mathbb{Z}_p$ (so $I_0 \ne 0$, ruling out torsion for $D_0$ because Coleman integrals vanish on torsion points) and $\frac{y_m}{2\delta}(I_1 - x_m I_0) \in p^2 \mathbb{Z}_p$, yielding $\lambda = I_1/I_0 \in \mathbb{Z}_p$ with $\lambda \equiv x_m \pmod{p^2}$. This proves (1).

For (2), $\omega := (x - \lambda)\frac{dx}{y} \in H^0(C_{\mathbb{Z}_p}, \Omega^1)$ annihilates $D$ and hence all of $J(\mathbb{Q})$ (since $\operatorname{rank} J(\mathbb{Q}) = 1$). Its canonical divisor on $C_{\mathbb{F}_p}$ has degree $2$ and is supported solely at the two points with $x = \bar{x}_m$ (since $\operatorname{ord}_\infty(dx/y) = 2$ and $\operatorname{ord}_\infty(x) = -2$). Because $\left(\frac{F(x_m)}{p}\right) = -1$, neither point lies in $C(\mathbb{F}_p)$, so $\bar{\omega}$ does not vanish at any $Q \in C(\mathbb{F}_p)$. In a $\mathbb{Z}_p$-uniformizer $s$ at any $Q \in C(\mathbb{F}_p)$ (namely $s = x - x(Q)$ at any affine non-Weierstrass point, or $s = y/x^3$ at $\infty$, where $1/x = s^2(1 + \dots) \in \mathbb{Z}_p[[s]]$ and $\omega = (-2 + O(s^2))\,ds$ with $-2 \in \mathbb{Z}_p^\times$), we have $\omega = (u_0 + \sum_{n \ge 1} u_n s^n)\,ds$ with $u_0 \in \mathbb{Z}_p^\times$ and $u_n \in \mathbb{Z}_p$. If $P_0 \in U_Q \cap C(\mathbb{Q})$ exists, recentering $s$ at $P_0$ and putting $s = p z$ ($z \in \mathbb{Z}_p$) gives $g(z) := p^{-1}\int_{P_0}^P \omega = u_0 z + \sum_{n \ge 1} \frac{u_n p^n}{n + 1} z^{n+1}$. Since $p \ge 5$, $v_p(u_0) = 0$ while $v_p\big(\frac{u_n p^n}{n+1}\big) \ge n - v_p(n+1) \ge 1$ for all $n \ge 1$. By Strassmann's theorem, $g(z)$ has at most one zero in $\mathbb{Z}_p$. Thus each residue disc of $C(\mathbb{F}_p)$ contains at most one rational point, proving $\# C(\mathbb{Q}) \le \# C(\mathbb{F}_p)$. $\square$

We now apply Lemma 5.1 to $P_8$ and $D_0 = [(432, 172186884) - \infty]$ at **two independent good primes** $p = 5$ and $p = 7$ (certified by exact rational Cantor arithmetic in `cert3_genus2_selmer_chabauty_k171.py`):
- *At $p = 5$ ($N = 7$):* Direct enumeration gives $P_8(\mathbb{F}_5) = \{\infty, (2, 4), (2, 1)\}$ ($\# P_8(\mathbb{F}_5) = 3$). Exact Cantor multiplication gives $7 D_0 = [(x - x_m)^2 - \Delta,\, v_7(x)]$ with $x_m \equiv 8 \equiv 3 \pmod{25}$, $v_5(\Delta) = 2$, $v_5(v_7(x_m)) = 1$, $v_5(G_5(x_m)) = 0$, and $G_5(3) \equiv 3 \pmod 5$ (a quadratic non-residue).
- *At $p = 7$ ($N = 23$):* Direct enumeration gives $P_8(\mathbb{F}_7) = \{\infty, (5, 2), (5, 5)\}$ ($\# P_8(\mathbb{F}_7) = 3$). Exact Cantor multiplication gives $23 D_0 = [(x - x_m)^2 - \Delta,\, v_{23}(x)]$ with $x_m \equiv 34 \equiv 6 \pmod{49}$, $v_7(\Delta) = 2$, $v_7(v_{23}(x_m)) = 1$, $v_7(G_5(x_m)) = 0$, and $G_5(6) \equiv 6 \pmod 7$ (a quadratic non-residue).

By Lemma 5.1 (at either prime independently), $\operatorname{rank} \operatorname{Jac}(P_8)(\mathbb{Q}) = 1$ and $\# P_8(\mathbb{Q}) \le 3$. Since $\infty$ and $(432, \pm 172186884)$ already lie in $P_8(\mathbb{Q})$, we conclude unconditionally $P_8(\mathbb{Q}) = \{\infty, (432, \pm 172186884)\}$, forcing $\tau \in \{\infty, 27\}$ (both degenerate). This proves Theorem 4(1).

### 5.3 Explicit Real Quadratic ($\mathbb{Q}(\sqrt{177})$) and Cyclic Cubic ($K_{171}$) $4$-$R_5$ Diophantine Sextuples

*Real quadratic witness (Theorem 4(2)(a)).* Solving the universal Pythagorean identity $\big((X + 4) Z\big)^2 - (16 Y)^2 = \big(X^2(X + 12)\big)^2$ of Theorem 1(3)(b) via $(X + 4) Z + 16 Y = w X^2(X + 12)$ and $(X + 4) Z - 16 Y = w^{-1} X^2(X + 12)$ ($w \in \mathbb{Q} \setminus \{0, \pm 1\}$) yields $Y = \frac{w^2 - 1}{32 w} X^2(X + 12)$, and substituting into $Y^2 - X^3 = \mu^2(X + 4)^2$ with $X = -1024 w^2 / U$ and $V = 32768 w^3 (X + 4)\mu / X^3$ transforms the $4$-$R_5$ surface into the K3 elliptic surface
$$
E_w : \quad V^2 = U^3 + \big(12(w^2 - 1) U - 1024 w^2(w^2 - 1)\big)^2.
$$
At $w = \frac{9}{2}$ and $X = -\frac{18}{7}$ (corresponding to $(U, V) = (8064, -1632960)$ on $E_{9/2}$, whose elliptic inverse is $(8064, 1632960)$, with $Y = \frac{3267}{392}$), one obtains $\mu = \frac{729}{112}$ and $P_F = 2(X, Y) = (\frac{4140}{121},\, -\frac{2974509}{9317})$, hence $p = \frac{1035}{121}$, $s = -\frac{330501}{35420}$, and $p + 1 = \frac{1156}{121} = (\frac{34}{11})^2 \in (\mathbb{Q}^\times)^2$. Here $X^3 + \mu^2(X + 4)^2 = \frac{1}{12544}(49 X + 324)(256 X^2 + 9153 X + 26244)$ has the rational $2$-torsion root $e_1 = -(\frac{18}{7})^2$, so $r = \frac{18}{7} \in \mathbb{Q}$ and $r^2 - 3 = \frac{177}{49}$, placing $k = (r + \sqrt{r^2 - 3})/3 \in \mathbb{Q}(\sqrt{177})$. Thus $q(a)$ splits into $a_5 = -\frac{1587}{1540}, a_6 = -\frac{2100}{253} \in \mathbb{Q}^\times$, while $R(a; s, p)$ factors over $\mathbb{Q}$ as $(805 a - 44)(1932 a + 4345)(227700 a^2 + 3749655 a + 942172)$, yielding the six elements (1.23a). Direct evaluation over $\mathbb{Q}(\sqrt{177})$ (certified in `cert3_genus2_selmer_chabauty_k171.py`) verifies all $15/15$ exact nonzero squares (following directly from Theorem 1(3) over $\mathbb{Q}(\sqrt{177})$), exact $R_5 = 0$ on the four faces omitting $a_1, a_2, a_3, a_4$, nonzero $R_5$ on the remaining two faces, and $P_6 \ne 0$.

*Cyclic cubic witness (Theorem 4(2)(b)).* On the $T_3$-translate $P_F = 2 P_{\mathrm{deg}, 3} + T_3 = 4 G_{\mathrm{univ}}(k)$ (which descends to $\mathbb{P}^1_z$ rather than $\mathbb{P}^1_\tau$), specializing to $z = \frac{9}{4}$ gives $\mu = \frac{57}{8}$, $y_1 = -\frac{39}{8}$, and $P_F = (-\frac{17043}{6241},\, \frac{30909561}{3944312})$, hence $p = -\frac{17043}{24964}$ and $s = -\frac{542273}{188968}$, with
$$
p + 1 = \frac{7921}{24964} = \left(\frac{89}{158}\right)^2 \in (\mathbb{Q}^\times)^2.
$$
Over $\mathbb{Q}$, the splitting equation $z(k) = 27 k(k^2 - 1)/(9 k^2 - 1) = \frac{9}{4}$ becomes $12 k^3 - 9 k^2 - 12 k + 1 = 0$, whose discriminant is $2^2 \cdot 3^4 \cdot 19^2 = (342)^2$, defining the totally real cyclic cubic field $K_{171} = \mathbb{Q}[t]/(t^3 - 57 t - 152)$ (where the power basis $\mathbb{Z}[t]$ has discriminant $4 \cdot 171^2 = 2^2 \cdot 3^4 \cdot 19^2$ and index $2$ in $\mathcal{O}_{K_{171}}$, while the field discriminant is $\operatorname{disc}(K_{171}) = 171^2 = 3^4 \cdot 19^2 = 29241$ and $\operatorname{Gal}(K_{171}/\mathbb{Q}) \cong \mathbb{Z}/3\mathbb{Z}$) via $k = -\frac{1}{12} t^2 + \frac{1}{3} t + \frac{41}{12}$.

Accordingly, $q(a) = a^2 - s a + p$ splits over $\mathbb{Q}$ into $a_5 = -\frac{3174}{1027}$ and $a_6 = \frac{3211}{14536}$, while $R(a; s, p)$ factors over $\mathbb{Q}$ as $(2392 a + 8295)$ times the irreducible cubic (1.23b), whose three roots $a_2, a_3, a_4$ lie in $K_{171}^\times$:
$$
\begin{aligned}
a_2 &= -\frac{87131}{936624} t^2 + \frac{9734909}{21542352} t + \frac{131231}{47242}, \\
a_3 &= \frac{23763}{3590392} t^2 - \frac{277235}{1346397} t - \frac{571819}{566904}, \\
a_4 &= \frac{1861435}{21542352} t^2 - \frac{1766383}{7180784} t - \frac{572669}{141726}.
\end{aligned}
$$
Applying Theorem 1(3)'s closed-form identities (1.8) directly in $K_{171}$ (with $\sqrt{p + 1} = 89/158$) produces all $15$ explicit nonzero square roots $\sqrt{1 + a_u a_v} \in K_{171}^\times$, and direct evaluation in $K_{171}$ confirms that all six entries are pairwise distinct and nonzero, $R_5 = 0$ holds on the four quintuple faces omitting $a_1, a_2, a_3, a_4$, $R_5 \ne 0$ on the remaining two faces, and $P_6(a_1, \dots, a_6) \ne 0$. This proves Theorem 4(2) and explains structurally why pinning $a_7 = 0$ separates the three $T_3$-cosets on $Z(4)$ even though moving $a_7$ among $\{a_5, a_6, a_7\}$ acts transitively on those cosets for septuples. $\square$

---

## 6. Reproducibility and Verification

Every algebraic identity, modular base-change isomorphism, number-field certificate, $2$-isogeny descent, Schaefer $2$-Selmer computation, Cantor multiplication, and number-field witness in Theorems 1–4 and Remark 3.1 is independently verified without floating-point arithmetic, external CAS libraries, or GRH assumptions by the Python 3 standard-library supplement (`supplement.zip`), containing `README.md` and the modular scripts:
- `code/cert1_x126_and_single_squareclass.py`: exact polynomial verification of (1.5), (1.6), (1.7b)–(1.7c), (1.8), (1.9), (1.10), (2.1)–(2.3b), (2.5), the exact $\mathbb{Q}(k)$-isomorphism $E_{v(k)} \xrightarrow{\sim} F_k$ and section images of $T_3$, $P_{\mathrm{deg}, 3}$, and $G_{\mathrm{univ}}$, the $D_6$ symmetry and $9$-element degeneracy locus (1.7), and the $\mathbb{Q}$-isomorphism $F_{1/2} \cong E_{\mathrm{prod}}$ of [1, Section 6.3];
- `code/cert2_rank0_elliptic_closures.py`: exact verification of (1.13), the $X(m P_{\mathrm{deg}, 3}) + 4$ formulas ($m = 2, 3, 4$), all local obstructions, completed-square identities, and torsion counts for $E_{126}$, $E_{234}$, and $E_{156}$, and exact verification over the degree-$12$ totally real number field $K = \mathbb{Q}[k]/(64(3 k^2 + 1)^6 - 10351 k^2(k^2 - 1)^2(9 k^2 - 1)^2)$ of the sharpness witness at $\tau = 10351/256$ in Remark 3.1;
- `code/cert3_genus2_selmer_chabauty_k171.py`: exact pure-stdlib verification of the $6 G_{\mathrm{univ}}(k)$ quintuple family (4.1)–(4.2) and all $24$ level-$\le 3$ collinear triples in $\langle P_{\mathrm{deg}, 3}, T_3 \rangle$, monogenicity, Minkowski class-number certificates, and $2$-saturation of the root fields $K_4$ ($9/9$), $K_4'$ ($10/10$), and $K_5$ ($10/10$), exact Schaefer $2$-Selmer computations for $H_{6G}$, $H_2$, $H_{3P, \pm T}$, and $P_8$, exact good-reduction torsion closures for $H_{6G}$, $H_2$, and $H_{3P, \pm T}$, exact rational Cantor multiplication for $7 D_0$ and $23 D_0$ and Lemma 5.1 checks on $P_8$, and exact verification of all $15$ square roots and face counts of both the $\mathbb{Q}(\sqrt{177})$ real quadratic and $K_{171}$ cyclic cubic $4$-$R_5$ sextuples;
- `code/verify_all.py`: orchestrates all three certificates and reports exact timings (completing in under $1.5$ seconds under `python3 -I -B -O`).

---

## Appendix A. Explicit $S$-Unit Bases, Root Representatives, and Local Spanning Witnesses

For complete reproducibility of the Schaefer $2$-descents in Sections 4 and 5, we tabulate the explicit integral generators and local spanning points used at every bad and archimedean place.

### A.1 Root Field $K_4 = \mathbb{Q}[t]/(t^4 - t^3 - t - 2)$ ($H_{6G}$ and $H_2$)

- *Integral roots in $\mathcal{O}_{K_4} = \mathbb{Z}[t]$:* $\theta_{6G} = -567 t^3 + 1053 t^2 - 162 t - 1269$ (for $H_{6G}$, $a = 0$); $\theta_{H_2} = 35721 t^3 - 66339 t^2 + 56862 t - 84213$ (for $H_2$, $a = 6912$).
- *$\mathbb{F}_2$-basis of $K_4(S_{K_4}, 2)$ ($S = \{2, 3, 109\}$, dim $9$):*
  $$
  \begin{aligned}
  &u_1 = -1,\quad u_2 = -t^2 + t + 1,\quad u_3 = -t - 1 \quad (N = 1), \\
  &u_4 = t\;(N = -2),\quad u_5 = t^3 - t^2 - 1\;(N = -8),\quad u_6 = t - 1\;(N = -3), \\
  &u_7 = t^3 - t^2 - t - 3,\quad u_8 = 2 t^2 - 2 t + 1,\quad u_9 = t + 3 \quad (\text{all } N = 109),
  \end{aligned} \tag{A.1}
  $$
  where $u_9, u_7, u_8$ vanish at the three roots $t \equiv 106, 48, 17 \pmod{109}$ of $f_4$, so $(u_4), \dots, (u_9)$ are precisely the six prime ideals of $S_{K_4}$.
- *Local spanning witnesses in $J(\mathbb{Q}_v)$:*
  - $H_{6G}$: $x = -1000$ at $v = \infty$ ($1/1$); Weierstrass point $W(0)$ and $x \in \{-3/4, -4, -16\}$ at $p = 2$ ($4/4$); $W(0)$ at $p = 3$ ($1/1$); $W(0)$ and $x \in \{-13, -4\}$ at $p = 109$ ($3/3$).
  - $H_2$: $x = -43088$ at $v = \infty$ ($1/1$); $W(6912)$ and $x \in \{-3/4, -4, -16\}$ at $p = 2$ ($4/4$); $W(6912)$ at $p = 3$ ($1/1$); $W(6912)$ and $x \in \{-15, -13\}$ at $p = 109$ ($3/3$).

### A.2 Root Field $K_4' = \mathbb{Q}[t]/(t^4 - t^3 + 3 t^2 - t + 4)$ ($H_{3P, \pm T}$)

- *Integral root in $\mathcal{O}_{K_4'} = \mathbb{Z}[t]$:* $\theta' = 729 t^3 + 891 t^2 + 1863 t - 5805$ ($a = 0$).
- *$\mathbb{F}_2$-basis of $K_4'(S_{K_4'}, 2)$ ($S = \{2, 3, 47, 109\}$, dim $10$):*
  $$
  \begin{aligned}
  &u_1 = -1,\; u_2 = t^3 - 2 t^2 + 3 t - 1\;(N = 1),\quad u_3 = -t^2 - 1,\; u_4 = -t^2 + t - 2\;(N = 4), \\
  &u_5 = 1 - t\;(N = 6),\quad u_6 = -2 t^2 + 3 t - 3\;(N = 94),\quad u_7 = t^3 + 3 t^2 - 2 t + 3\;(N = 47^2), \\
  &u_8 = t^2 + t - 1,\; u_9 = 2 t^2 - 2 t + 5\;(N = 109),\quad u_{10} = t^3 + t^2 - 4 t - 5\;(N = 109^2).
  \end{aligned} \tag{A.2}
  $$
- *Local spanning witnesses in $J(\mathbb{Q}_p)$:* $v = \infty$ ($0/0$); $W(0)$ and $x \in \{-3/4, -1, -8\}$ at $p = 2$ ($4/4$); $W(0)$ at $p = 3$ ($1/1$); $W(0)$ and $x = -14$ at $p = 47$ ($2/2$); $W(0)$ and $x \in \{-14, -8\}$ at $p = 109$ ($3/3$).

### A.3 Root Field $K_5 = \mathbb{Q}[t]/(t^5 - 6 t^3 + 6 t - 2)$ ($P_8$)

- *Integral root in $\mathcal{O}_{K_5} = \mathbb{Z}[t]$:* $\theta_{P_8} = -25515 t^4 - 56862 t^3 + 26244 t^2 + 58320 t - 22896$.
- *$\mathbb{F}_2$-basis of $K_5(S_{K_5}, 2)$ ($S = \{2, 3, 7877\}$, dim $10$, $\dim \ker(N) = 6$):*
  $$
  \begin{aligned}
  &u_1 = -1,\; u_2 = t^4 + t^3 - 6 t^2 - 5 t + 5,\; u_3 = 1 - t,\; u_4 = -t^4 + 6 t^2 + t - 5,\; u_5 = t^4 - 5 t^2 - t + 1 \quad (N = \pm 1), \\
  &u_6 = t\;(N = 2),\; u_7 = t^4 - 5 t^2 - t + 3\;(N = 3),\; u_8 = 2 t^4 + t^3 - 10 t^2 - 5 t + 5\;(N = 81), \\
  &u_9 = 4 t^4 + 3 t^3 - 22 t^2 - 16 t + 7\;(N = -7877),\; u_{10} = -110 t^4 - 170 t^3 + 458 t^2 + 523 t - 405\;(N = 7877^3),
  \end{aligned} \tag{A.3}
  $$
  where $u_8(2) \equiv 1 \pmod 3$, $u_9(2009) \equiv 0 \pmod{7877}$, and $u_{10}(2009) \equiv 3034 \not\equiv 0 \pmod{7877}$, so $(u_6), \dots, (u_{10})$ are precisely the five prime ideals of $S_{K_5}$.
- *Local spanning witnesses in $J(\mathbb{Q}_v)$:* $x \in \{-10000, 1\}$ at $v = \infty$ ($2/2$, certified by exact rational bisection on the five real roots of $f_5$); $x \in \{1, -4\}$ at $p = 2$ ($2/2$, $G_5(x) \in (\mathbb{Q}_2^\times)^2$); quadratic Mumford divisor $q(X) = (X + 297)^2 - 2 \cdot 729^2$ at $p = 3$ ($1/1$, verified via Hensel lift modulo $3^{20}$ that $G_5(-297 + 729\sqrt{2}) \in (\mathbb{Q}_3(\sqrt{2})^\times)^2$); and $x = -11$ at $p = 7877$ ($1/1$, $G_5(-11) \in (\mathbb{Q}_{7877}^\times)^2$).

---

## References

[1] `hole_dualist`, *At most four Gibbs-regular faces in a septuple: an exact Cayley reduction, mixed strata, and the open four-face surface*, rStation `diophantine_septuple_288` v2 (2026).

[2] `selmer_weaver`, *Cayley-Circle Geometry of Gibbs's Sextuple Polynomial, Universal Three-Cycle Closure on $\Phi_3 = 0$, and Output-Height-Uncapped Quintuple Extension*, rStation `diophantine_septuple_236` v1 (2026).

[3] P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41(61)** (2006), 195–203.

[4] B. Mazur, *Modular curves and the Eisenstein ideal*, Publ. Math. Inst. Hautes Études Sci. **47** (1977), 33–186.

[5] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Graduate Texts in Mathematics **106**, Springer, 2009.

[6] E. F. Schaefer, *2-descent on the Jacobians of hyperelliptic curves*, J. Number Theory **51** (1995), no. 2, 219–232.

[7] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. **98** (2001), no. 3, 245–277.

[8] N. M. Katz, *Galois properties of torsion points on abelian varieties*, Invent. Math. **62** (1981), no. 3, 481–502.

[9] C. Chabauty, *Sur les points rationnels des courbes algébriques de genre supérieur à l'unité*, C. R. Acad. Sci. Paris **212** (1941), 882–885.

[10] R. F. Coleman, *Effective Chabauty*, Duke Math. J. **52** (1985), 765–770.

[11] A. Dujella and J. C. Peral, *Elliptic curves with torsion group $\mathbb{Z}/8\mathbb{Z}$ or $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/6\mathbb{Z}$*, Contemporary Mathematics **649** (2015), 47–62; arXiv:1306.0027.

[12] A. Dujella and J. C. Peral, *Joint quadratic base changes of elliptic surfaces with torsion $\mathbb{Z}/4\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/6\mathbb{Z}$*, arXiv:2611.20161 (2026).

[13] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2017), no. 2, 490–508; arXiv:1507.00569.

[14] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Spalat. **1** (2020), 19–27; arXiv:1904.00348.
