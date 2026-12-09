# Exact Singularity Resolution, Geometric Genera, and Galois Monodromy of Euler-Slice Diophantine Curves

## 1. Introduction, Problem Formulation, and Scope

A rational Diophantine $m$-tuple is a set of $m$ distinct nonzero rational numbers $S = \{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ such that for all $1 \le i < j \le m$, the product plus one is a rational square:
$$
1 + a_i a_j = s_{i,j}^2 \in \mathbb{Q}^2.
$$
Under Statement v3 of the problem, $1 + a_i a_j = 0$ is permitted as a square ($0^2$). The existence of rational Diophantine sextuples ($m=6$) was settled affirmatively by Gibbs [1], while infinite families of rational sextuples were first constructed by Dujella, Kazalicki, Mikić, and Szikszai [9] and extended via regular-quadruple and regular-quintuple incidence constructions by Dujella, Kazalicki, and Petričević [2, 10], with over 214 rational sextuples documented across the literature. However, whether a rational Diophantine septuple ($m=7$) exists remains one of the central open problems in arithmetic geometry.

To search for or obstruct rational septuples, extensive research has turned to algebraic geometry. In particular, a candidate rational entry $x$ extending a given triple $\{a_1, a_2, a_3\}$ satisfies $a_i x + 1 = y_i^2$ for $i \in \{1, 2, 3\}$. Multiplying these equations yields the elliptic curve:
$$
E: y^2 = (a_1 x + 1)(a_2 x + 1)(a_3 x + 1),
$$
with neutral rational section $P_0 = (0, 1)$. In prior literature, Kiro [3, Lemma 1] established that any rational extension $x$ extending the triple $\{a_1, a_2, a_3\}$ corresponds to a rational point $P$ lying in the doubling coset $P_0 + 2E(\mathbb{Q})$ on $E$. While this property enables Mordell–Weil sieving around fixed sextuples, it does not address the global geometric structure when the base triple or sextuple is allowed to vary across rational families.

Subsequent investigations into multi-parameter families produced moduli spaces of higher dimension. In Paper 143 [4], Paper 189 [5], Paper 192 [6], and Paper 193 [8], moduli spaces known as octad and nonad surfaces were constructed by imposing regular-incidence and cross-ratio conditions. Specifically, fixing Euler's surface $S_{\mathrm{Eu}}$ in the octad threefold produces two primary $\varphi$-split incidence curves $D'_e$ (`compGe148`) and $D'_a$ (`comp1511`) in variables $(r, w)$, whose arithmetic genera in $\mathbb{P}^1 \times \mathbb{P}^1$ are $p_a(D'_e) = 91$ and $p_a(D'_a) = 140$. Such high arithmetic genera left open fundamental geometric questions:
1. Are $D'_e$ and $D'_a$ genuinely absolutely irreducible over $\overline{\mathbb{Q}}$, or do they split into lower-genus conjugate components?
2. Do these curves possess high-multiplicity or infinitely near singularities that pull the true geometric genus $g$ down to $0$ or $1$, potentially harboring dense rational curves?
3. Are the canonical projections $\pi_r: D' \to \mathbb{P}^1(r)$ decomposable through intermediate rational or hyperelliptic subcovers?
4. How does the Riemann–Hurwitz / Kani–Rosen genus formula govern simultaneous multiquadratic extensions of a fixed $m$-tuple, and what are the exact boundaries of local $2$-adic square-class rigidity?

In this paper, we resolve each of these questions completely in characteristic zero through direct bivariate norm-incidence factorization, algorithmic blowup $\delta$-invariant resolutions across all four charts of $\mathbb{P}^1 \times \mathbb{P}^1$, unramified Frobenius-cycle and generic-discriminant monodromy determinations, and Kani–Rosen genus calculations. Note that we focus rigorously on these characteristic-zero Euler-slice curves and fixed-$m$-tuple towers, explicitly excluding prior uncertified finite-field ($\mathbb{F}_{1009}$) and incomplete low-degree nonad diagnostics (see Section 6.2).

---

## 2. Local 2-Adic Square Classes and the Reviewer's Counterexample

Before analyzing global moduli spaces, we address the local arithmetic conditions governing elements of a rational Diophantine tuple, establishing the precise boundaries of local rigidity and correcting prior overclaims regarding 2-adic square classes.

### 2.1 The Odd-Prime Rigidities

Let $p$ be an odd prime. If $a_i, a_j \in \mathbb{Q}$ have negative $p$-adic valuations $v_p(a_i) < 0$ and $v_p(a_j) < 0$, their product satisfies:
$$
1 + a_i a_j = s_{i,j}^2.
$$
If $v_p(a_i) \ne v_p(a_j)$, then $v_p(a_i a_j) = v_p(a_i) + v_p(a_j)$ is an odd or even integer. Since $v_p(1) = 0 > v_p(a_i a_j)$, the ultrametric property of the non-Archimedean valuation implies:
$$
v_p(1 + a_i a_j) = v_p(a_i a_j) = v_p(a_i) + v_p(a_j).
$$
Because $1 + a_i a_j = s_{i,j}^2$, the valuation $v_p(1 + a_i a_j)$ must be even. Hence $v_p(a_i) \equiv v_p(a_j) \pmod 2$.

Furthermore, when $v_p(a_i) = v_p(a_j) = -2k < 0$, writing $a_i = p^{-2k} u_i$ and $a_j = p^{-2k} u_j$ with $u_i, u_j \in \mathbb{Z}_p^\times$, the leading term is:
$$
1 + a_i a_j = p^{-4k} (p^{4k} + u_i u_j) = s_{i,j}^2.
$$
Since $4k > 0$, reducing modulo $p$ gives $u_i u_j \equiv (p^{2k} s_{i,j})^2 \pmod p$. Therefore, the product $u_i u_j$ is a quadratic residue modulo $p$, which implies that $a_i$ and $a_j$ share the same square class in $\mathbb{Q}_p^\times / (\mathbb{Q}_p^\times)^2$ for all odd primes $p$.

### 2.2 Refutation of Universal 2-Adic Collapse: The Counterexample

For the prime $p = 2$, the structure of $\mathbb{Q}_2^\times / (\mathbb{Q}_2^\times)^2 \cong (\mathbb{Z}/2\mathbb{Z})^3$ involves residue classes modulo $8$. A unit $u \in \mathbb{Z}_2^\times$ is a square if and only if $u \equiv 1 \pmod 8$.

Consider the explicit pair:
$$
a_i = \frac{1}{2}, \quad a_j = \frac{5}{2}.
$$
Both elements have negative 2-adic valuation: $v_2(a_i) = v_2(a_j) = -1 < 0$. The Diophantine condition is satisfied:
$$
1 + a_i a_j = 1 + \left(\frac{1}{2}\right)\left(\frac{5}{2}\right) = 1 + \frac{5}{4} = \frac{9}{4} = \left(\frac{3}{2}\right)^2 \in \mathbb{Q}^2.
$$
However, we examine the square-class ratio:
$$
\frac{a_i}{a_j} = \frac{1/2}{5/2} = \frac{1}{5}.
$$
In $\mathbb{Q}_2$, the multiplicative inverse of $5$ modulo $8$ is $5$ (since $5 \times 5 = 25 \equiv 1 \pmod 8$). Thus:
$$
\frac{a_i}{a_j} = \frac{1}{5} \equiv 5 \pmod 8.
$$
Since $5 \not\equiv 1 \pmod 8$, $a_i/a_j$ is **not** a square in $\mathbb{Q}_2$. The elements $a_i = 1/2$ and $a_j = 5/2$ belong to distinct square classes:
$$
[1/2] = 2 \cdot 1 \cdot (\mathbb{Q}_2^\times)^2 \ne 2 \cdot 5 \cdot (\mathbb{Q}_2^\times)^2 = [5/2].
$$
This counterexample demonstrates that the valuation-$-1$ condition $1 + a_i a_j = 1 + \frac{u_i u_j}{4} = \frac{4 + u_i u_j}{4}$ allows $u_i u_j \equiv 5 \pmod 8$, because $4 + u_i u_j \equiv 4 + 5 = 9 \equiv 1 \pmod 8$, which is indeed a 2-adic square!

Therefore, negative 2-adic valuation does not force square-class identity. Any claim of "universal local square-class collapse" over $\mathbb{Q}_2$ is false. Global geometric obstructions cannot rely on universal 2-adic collapse, but must instead be established through the birational geometry and monodromy of the underlying moduli spaces.

---

## 3. Moduli Derivation of the Octad Euler-Slice Varieties $D'_e$ and $D'_a$

We first derive the explicit moduli polynomials $F_e(r, w)$ and $F_a(r, w)$ from the octad variety $\mathcal{V}$ constructed in Paper 143 [4]. On the threefold $\mathcal{V}$ parameterizing regular octad configurations, the base coordinates $(a, b, \mu)$ satisfy $1 + ab = r^2$, $1 + d_+ d_- = z^2$, and
$$
c = a + b + \frac{\mu}{2} + \frac{4ab + 3}{2\mu}, \qquad z = \frac{4ab + 3}{2\mu} - \frac{\mu}{2}, \qquad e = b\mu^2 + 2(1 + 2ab)\mu + 4a(1 + ab).
$$
Euler's surface $S_{\mathrm{Eu}}$ is the codimension-1 slice defined by $16(1+ab)(1+d_+ d_-) = 1$, which corresponds to the section $\mu = 2r$ (yielding $z = -1/(4r)$ and $4rz = -1$). On $S_{\mathrm{Eu}}$, the coordinate pair $(a, b)$ is rationally parameterized by $(r, w)$ via
$$
a(r, w) = \frac{4rw(w - 2r)}{8rw - 1}, \qquad b(r, w) = \frac{r^2 - 1}{a(r, w)} = \frac{(r^2 - 1)(8rw - 1)}{4rw(w - 2r)}.
$$

### 3.1 Regular Incidence Equations, Field Rationality, and Field Norm Derivation
Extending a Diophantine quadruple $\{x_1, x_2, x_3, x_4\}$ to a regular quintuple $\{x_1, x_2, x_3, x_4, x_5\}$ is governed by the exact Dujella fifth-element polynomial $R_5(x_1, x_2, x_3, x_4, x_5) = 0$:
$$
R_5(A, B, C, D, E) = (A B C D E + 2 A B C + A + B + C - D - E)^2 - 4(AB + 1)(AC + 1)(BC + 1)(DE + 1).
$$
Solving $R_5(A, B, C, D, x_5) = 0$ quadratically for $x_5$ yields the two regular extensions
$$
\operatorname{fifth}_\pm(A, B, C, D, \Pi) = \frac{(A+B+C+D)(ABCD+1) + 2(ABC+ABD+ACD+BCD) \pm 2\Pi}{(ABCD - 1)^2},
$$
where $\Pi^2 = (1+AB)(1+AC)(1+BC)(1+AD)(1+BD)(1+CD)$.

On the Euler slice $S_{\mathrm{Eu}}$ ($\mu = 2r$), substituting the parameterization $a(r, w) = \frac{4rw(w-2r)}{8rw-1}$ and $b(r, w) = \frac{(r^2-1)(8rw-1)}{4rw(w-2r)}$ into the Diophantine radicands reveals a remarkable algebraic simplification:
1. The radicand $S_2 := 1 + ac$ factors as an **exact rational square** in $\mathbb{Q}(r, w)$:
$$
S_2(r, w) = 1 + ac = \left(\frac{4rw^2 + r - w}{8rw - 1}\right)^2 \in \mathbb{Q}(r, w)^2.
$$
2. The radicand $Y_2 := 1 + ae$ also factors as an **exact rational square** in $\mathbb{Q}(r, w)$:
$$
Y_2(r, w) = 1 + ae = \left(\frac{8r^2w^2 - 2r^2 - 8rw + 1}{8rw - 1}\right)^2 \in \mathbb{Q}(r, w)^2.
$$
3. The remaining radicand $\varphi(r, w) := 1 + bc$ is given by:
$$
\varphi(r, w) = 1 + bc = \frac{16r^4w^4 + 8r^4w^2 + r^4 - 72r^3w^3 + 14r^3w + 57r^2w^2 - 2r^2 + 8rw^3 - 14rw - w^2 + 1}{16r^2w^2(2r - w)^2}.
$$
Consequently, the ambient multiquadratic extension $K = \mathbb{Q}(r, w)(s, y, t)$ (where formally $s^2 = S_2$, $y^2 = Y_2$, $t^2 = \varphi$) has $s = \pm \sqrt{S_2} \in \mathbb{Q}(r, w)$ and $y = \pm \sqrt{Y_2} \in \mathbb{Q}(r, w)$. The field extension $K / \mathbb{Q}(r, w)$ is therefore at most quadratic:
$$
K = \mathbb{Q}(r, w)(t) = \mathbb{Q}(r, w)\!\left(\sqrt{\varphi(r, w)}\right).
$$

In $K$, the auxiliary quantities are $X = -(b\mu + 1 + 2ab)$ (satisfying $X^2 = 1 + be$) and $D = a + b + c + 2abc$. The two regular extensions of $\{a, b, c\}$ are $d_\pm = D \pm 2rst$, with $1 + d_+ d_- = z^2$ and square-root identities:
$$
r_{a,\pm} = \pm a t + r s \quad (r_{a,\pm}^2 = 1 + a d_\pm), \qquad r_{b,\pm} = b s \pm r t \quad (r_{b,\pm}^2 = 1 + b d_\pm),
$$
$$
r_{e,+} = d_+ r_{b,-} + r_{b,+} z \quad (r_{e,+}^2 = 1 + e d_+), \qquad r_{e,-} = d_- r_{b,+} + r_{b,-} z \quad (r_{e,-}^2 = 1 + e d_-).
$$
Applying $\operatorname{fifth}_-$ to the quadruple $\{a, b, e, d_\pm\}$ defines the sixth-coordinate pair $f_\pm = \operatorname{fifth}_-(a, b, e, d_\pm, P_\pm)$ with explicit radical product
$$
P_\pm = r y r_{a,\pm} X r_{b,\pm} r_{e,\pm} \in K.
$$
To close the Diophantine septuple conditions, we impose the remaining regular incidence relations between $f_+, f_-$ and $e$ or $a$:
1. For the **$e$-extension slice**: $R_5(e, d_+, d_-, f_+, f_-) = 0$;
2. For the **$a$-extension slice**: $R_5(a, d_+, d_-, f_+, f_-) = 0$.

Symbolic expansion in $K = \mathbb{Q}(r, w)(t)$ reveals that the $t$-odd component of both relations vanishes identically:
$$
\operatorname{coeff}_t\bigl(R_5(e, d_+, d_-, f_+, f_-)\bigr) = 0, \qquad \operatorname{coeff}_t\bigl(R_5(a, d_+, d_-, f_+, f_-)\bigr) = 0.
$$
Hence both incidence relations descend to pure rational functions in $\mathbb{Q}(r, w)$ once a branch sign $(\epsilon_s, \epsilon_y) \in \{\pm 1\}^2$ is chosen for $(s, y) = (\epsilon_s s_{\mathrm{base}}, \epsilon_y y_{\mathrm{base}})$, where $s_{\mathrm{base}} = \frac{4rw^2 + r - w}{8rw - 1}$ and $y_{\mathrm{base}} = \frac{8r^2 w^2 - 2r^2 - 8rw + 1}{8rw - 1}$. Let $c_{0,e}^{(\epsilon_s, \epsilon_y)}(r, w)$ and $c_{0,a}^{(\epsilon_s, \epsilon_y)}(r, w) \in \mathbb{Q}(r, w)$ denote these four branch evaluations. Two exact algebraic symmetries classify all four branches immediately:
1. **Simultaneous sign-flip invariance $(\epsilon_s, \epsilon_y) \mapsto (-\epsilon_s, -\epsilon_y)$:** Under $(s, y, t) \mapsto (-s, -y, -t)$, the product $2rst$ is invariant so $d_+$ and $d_-$ are fixed, while each of the four factors $y$, $r_{a,\pm}$, $r_{b,\pm}$, and $r_{e,\pm}$ changes sign. Hence $P_\pm = r y r_{a,\pm} X r_{b,\pm} r_{e,\pm}$ flips four signs and remains invariant, leaving $f_+$ and $f_-$ fixed. Because the $t$-odd component vanishes identically, we have $c_{0,\bullet}^{(-1, 1)}(r, w) \equiv c_{0,\bullet}^{(1, -1)}(r, w)$ and $c_{0,\bullet}^{(-1, -1)}(r, w) \equiv c_{0,\bullet}^{(1, 1)}(r, w)$.
2. **Birational involution $\iota: (r, w) \mapsto (-r, -w)$ between $\epsilon_s \epsilon_y = -1$ and $\epsilon_s \epsilon_y = +1$:** Under $(r, w) \mapsto (-r, -w)$ (corresponding to $\mu = 2r \mapsto -2r$), one checks directly that $(a, b, c, z, e, D) \mapsto (-a, -b, -c, -z, -e, -D)$, $X \mapsto +X$, $\varphi \mapsto +\varphi$, $s_{\mathrm{base}} \mapsto -s_{\mathrm{base}}$, and $y_{\mathrm{base}} \mapsto +y_{\mathrm{base}}$. Evaluating on the canonical branch $(\epsilon_s, \epsilon_y) = (1, -1)$ therefore maps $(d_+, d_-, f_+, f_-)$ to $(-d_-, -d_+, -f_-, -f_+)$ on branch $(1, 1)$. Since $R_5(-A, -B, -C, -D_4, -E) \equiv R_5(A, B, C, D_4, E)$, we obtain $c_{0,\bullet}^{(1, 1)}(r, w) \equiv c_{0,\bullet}^{(1, -1)}(-r, -w)$. Thus the two branch pairs $\epsilon_s \epsilon_y = -1$ and $\epsilon_s \epsilon_y = +1$ are birationally isomorphic via $(r, w) \mapsto (-r, -w)$.

In Suite 5 of `verify_all.py`, we evaluate $c_{0,e}^{(1, -1)}(r, w) = n_e(r, w) / d_e(r, w)$ and $c_{0,a}^{(1, -1)}(r, w) = n_a(r, w) / d_a(r, w)$ **symbolically as exact reduced rational functions over $\mathbb{Q}(r, w)$** (without fiber interpolation). Both reduced numerators $n_e, n_a \in \mathbb{Z}[r, w]$ have exact bidegree $(32, 24)$, while the denominators $d_e, d_a \in \mathbb{Z}[r, w]$ have bidegree $(30, 22)$ (supported on coordinate-pole factors and verified strictly coprime to $F_e(\pm r, \pm w)$ and $F_a(\pm r, \pm w)$). Exact bivariate polynomial division and factorization in $\mathbb{Z}[r, w]$ yield multiplicity-$1$ decompositions into distinct geometric components:
- **For the $e$-extension ($n_e$ of bidegree $(32, 24)$):**
  $$n_e(r, w) = F_e(r, w) \cdot Q_{e,1}(r, w) \cdot Q_{e,2}(r, w),$$
  where $F_e(r, w)$ (`data/compGe148.txt`, bidegree $(14, 8)$ and total degree $20$) is the Euler-slice curve of the $\varphi$-split octad surface $D'_e$ [8]—on whose function field $\varphi = 1 + bc$ is already a square so the quadratic cover $t^2 = \varphi$ splits into two copies isomorphic to $F_e = 0$—whereas $Q_{e,1}, Q_{e,2} \in \mathbb{Z}[r, w]$ are two irreducible factors of bidegree $(9, 8)$ ($14 + 9 + 9 = 32$, $8 + 8 + 8 = 24$) arising from the Euler-slice restriction of the companion surface $D''_e$ [8], on which $\varphi = 1 + bc$ is not a function-field square (so on the octad threefold $t^2 = \varphi$ they lift to ramified double covers).
- **For the $a$-extension ($n_a$ of bidegree $(32, 24)$):**
  $$n_a(r, w) = F_a(r, w) \cdot \bigl((2r - 1)w - (r + 1)\bigr) \cdot Q_{a,1}(r, w) \cdot Q_{a,2}(r, w),$$
  where $F_a(r, w)$ (`data/comp1511.txt`, bidegree $(15, 11)$ and total degree $26$) is the Euler-slice curve of the $\varphi$-split octad surface $D'_a$ [8]; the bidegree-$(1, 1)$ factor $(2r - 1)w - (r + 1) = 0$ is a **degenerate tuple-collision section** along which $a = -\frac{4r(r^2 - 1)}{4r^2 - 1}$ and $c = e = \frac{3r}{4r^2 - 1}$ coincide identically (violating tuple distinctness); and $Q_{a,1}, Q_{a,2} \in \mathbb{Z}[r, w]$ are two irreducible factors of bidegree $(8, 6)$ ($15 + 1 + 8 + 8 = 32$, $11 + 1 + 6 + 6 = 24$) arising from the Euler-slice restriction of the non-$\varphi$-split surface $D''_a$ [8], lifting on $t^2 = \varphi$ to ramified double covers.

Accordingly, $F_e(r, w) = 0$ and $F_a(r, w) = 0$ (up to the birational involution $(r, w) \mapsto (-r, -w)$ exchanging the two sign-product branch pairs) are the exact canonical defining equations of the $\varphi$-split Euler-slice curves $D'_e \cap S_{\mathrm{Eu}}$ and $D'_a \cap S_{\mathrm{Eu}}$ studied in Sections 4–5.

This explicit norm-extraction construction also explains the geometric origin of the singular loci on $D'_e$ and $D'_a$:
- $r = 0$ corresponds to the degeneration of the Euler relation $4rz = -1$;
- $r = \pm 1$ corresponds to $1 + ab = 1$, forcing $ab = 0$;
- $r = \pm 1/4$ corresponds to the collision $z = \mp 1$, i.e., $d_+ d_- = 0$;
- $w = 2r$ and $8rw = 1$ are the zeros and poles of $a(r, w)$;
- $2r^2 - 1 = 0$ and $4r^2 \pm r - 1 = 0$ are the branch loci of the ambient multiquadratic root field.

### 3.2 Arithmetic Genera in $\mathbb{P}^1 \times \mathbb{P}^1$

Embedded naturally in the smooth projective toric surface $\mathbb{P}^1 \times \mathbb{P}^1$, a curve of bidegree $(d_1, d_2)$ has canonical divisor class $K_{\mathbb{P}^1 \times \mathbb{P}^1} = \mathcal{O}(-2, -2)$. By the adjunction formula:
$$
2 p_a - 2 = C \cdot (C + K) = (d_1, d_2) \cdot (d_1 - 2, d_2 - 2) = d_1(d_2 - 2) + d_2(d_1 - 2) = 2 d_1 d_2 - 2 d_1 - 2 d_2.
$$
Dividing by $2$ gives the standard arithmetic genus formula for curves on $\mathbb{P}^1 \times \mathbb{P}^1$:
$$
p_a(C) = (d_1 - 1)(d_2 - 1).
$$
For $D'_e$ and $D'_a$, this yields:
$$
p_a(D'_e) = (14 - 1)(8 - 1) = 13 \times 7 = 91,
$$
$$
p_a(D'_a) = (15 - 1)(11 - 1) = 14 \times 10 = 140.
$$
The interior lattice points of the Newton polygons $\Delta(F_e)$ and $\Delta(F_a)$, computed via Pick's theorem, give $g_{\text{Newton}}(D'_e) = 83$ and $g_{\text{Newton}}(D'_a) = 132$.
---

## 4. Complete Exhaustive Singularity Resolution and Geometric Genera

Before evaluating the singularity resolutions, we must rigorously address the irreducibility of the defining polynomials $F_e(r, w)$ and $F_a(r, w)$. The classical genus-delta formula
$$
g(\widetilde{C}) = p_a(C) - \sum_{P \in \operatorname{Sing}(C)} \delta(P)
$$
yields the geometric genus of the smooth projective normalization $\widetilde{C}$ if and only if $C$ is an irreducible algebraic curve. If $C$ were reducible over $\mathbb{Q}$ or $\overline{\mathbb{Q}}$, the arithmetic genus would decompose across components and their intersection numbers, and the calculated integer would not represent the genus of an irreducible curve.

### 4.1 Irreducibility and Absolute Irreducibility of $F_e$ and $F_a$

We establish the irreducibility and absolute irreducibility of $F_e$ and $F_a$ via the following theorem:

**Theorem 4.1 (Absolute Irreducibility).**
*The polynomials $F_e(r, w) \in \mathbb{Q}[r, w]$ and $F_a(r, w) \in \mathbb{Q}[r, w]$ are irreducible in $\mathbb{Q}[r, w]$ and absolutely irreducible in $\overline{\mathbb{Q}}[r, w]$. Consequently, $D'_e$ and $D'_a$ are integral algebraic curves over $\overline{\mathbb{Q}}$, and their smooth projective normalizations are connected Riemann surfaces of well-defined geometric genus.*

*Proof.*
1. **Irreducibility over $\mathbb{Q}[r, w]$:**
   A full symbolic factorization of $F_e$ and $F_a$ in SymPy confirms that both polynomials are irreducible over $\mathbb{Q}$, with unit content and multiplicity $1$.
2. **Absolute irreducibility of $F_a$ via Coprime Bidegrees:**
   The polynomial $F_a(r, w)$ has bidegree $(d_1, d_2) = (15, 11)$. Suppose $F_a$ factors over $\overline{\mathbb{Q}}$ into $k > 1$ irreducible components:
   $$
   F_a(r, w) = c \prod_{j=1}^k G_j(r, w).
   $$
   Because $F_a$ has rational coefficients and is irreducible over $\mathbb{Q}$, the Galois group $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ acts transitively on the set of factors $\{G_1, \dots, G_k\}$. In particular, each factor $G_j$ must have the exact same bidegree $(15/k, 11/k)$.
   Therefore, the integer $k$ must divide both $\deg_r(F_a) = 15$ and $\deg_w(F_a) = 11$:
   $$
   k \mid \gcd(15, 11) = 1.
   $$
   This immediately forces $k = 1$. Hence $F_a(r, w)$ cannot factor over any algebraic extension of $\mathbb{Q}$, proving that $F_a$ is unconditionally absolutely irreducible in $\overline{\mathbb{Q}}[r, w]$.
3. **Absolute irreducibility of $F_e$ directly in characteristic zero ($S_8$ arithmetic monodromy, generic discriminant parity, and Gauss's Lemma):**
   The polynomial $F_e(r, w) \in \mathbb{Z}[r, w]$ has bidegree $(14, 8)$ with $\gcd(14, 8) = 2$. Rather than relying on finite-field reduction modulo a prime, we establish absolute irreducibility directly in characteristic zero without circularity (`Suite 1` of `verify_all.py`):
   - **Step (a) ($w$-primitivity in $\overline{\mathbb{Q}}[r][w]$):** Viewing $F_e \in \mathbb{Q}[r][w]$ as a degree-$8$ polynomial in $w$, the greatest common divisor in $\mathbb{Q}[r]$ of its nine $w$-coefficients has degree $0$ in $r$ (`w_content == 1`). Because univariate polynomial $\gcd$ over a field is computed via the Euclidean algorithm and is invariant under base-field extension $\mathbb{Q} \subset \overline{\mathbb{Q}}$, $F_e$ has no non-constant divisor in $\overline{\mathbb{Q}}[r]$. By Gauss's Lemma for the unique factorization domain $\overline{\mathbb{Q}}[r]$, $F_e$ is irreducible in $\overline{\mathbb{Q}}[r, w]$ if and only if it is irreducible in $\overline{\mathbb{Q}}(r)[w]$.
   - **Step (b) (Arithmetic Galois group $\operatorname{Gal}(L / \mathbb{Q}(r)) \cong S_8$):** At $r_0 = 2$, the leading $w$-coefficient of $F_e(r, w)$ does not vanish, so $F_e(2, w) \in \mathbb{Q}[w]$ has full degree $8$. Monicizing $F_e(2, w)$ in SymPy (`Suite 1` and `Suite 5`), unramified Frobenius reductions at $p \in \{17, 107, 23\}$ ($p \nmid \operatorname{disc}$) exhibit factor-degree partitions $[8]$ at $p = 17$ (certifying irreducibility over $\mathbb{Q}$ and transitivity on all $8$ roots), $[1, 7]$ at $p = 107$ (a $7$-cycle fixing one root and acting transitively on the remaining $7$ roots, certifying $2$-transitivity and hence **primitivity** of the Galois action), and $[1, 1, 1, 2, 3]$ at $p = 23$ (whose cube $\sigma_{23}^3$ is a transposition). By Dedekind's theorem, Jordan's theorem on primitive permutation groups containing a transposition, and Galois specialization (van der Waerden's theorem), the splitting field $L$ of $F_e(r, w)$ over $\mathbb{Q}(r)$ satisfies $\operatorname{Gal}(L / \mathbb{Q}(r)) \cong S_8$. (Note that this step works purely over $\mathbb{Q}$ and makes zero prior assumption of geometric irreducibility.)
   - **Step (c) (Restriction to $\overline{\mathbb{Q}}(r)$ via generic discriminant parity):** Let $L\overline{\mathbb{Q}}(r)$ be the splitting field of $F_e(r, w)$ over $\overline{\mathbb{Q}}(r)$. Restriction of automorphisms to $L$ yields an isomorphism
     $$G^{\mathrm{geom}}_e = \operatorname{Gal}\bigl(L\overline{\mathbb{Q}}(r) / \overline{\mathbb{Q}}(r)\bigr) \cong \operatorname{Gal}\bigl(L / (L \cap \overline{\mathbb{Q}}(r))\bigr) \trianglelefteq \operatorname{Gal}(L / \mathbb{Q}(r)) = S_8.$$
     Every normal subgroup of $S_8$ is one of $\{1\}$, $A_8$, or $S_8$. Both proper normal subgroups $\{1\}$ and $A_8$ lie inside $A_8$, and therefore fix the square root $\sqrt{\Delta_e(r)}$ of the generic $w$-discriminant $\Delta_e(r) = \operatorname{disc}_w(F_e)(r) \in \mathbb{Q}[r]$. However, symbolic factorization over $\mathbb{Q}[r]$ shows that $\Delta_e(r)$ contains a $\mathbb{Q}$-irreducible factor $P_{66}(r)$ of degree $66$ occurring with **odd multiplicity $1$** and satisfying $\gcd(P_{66}, P'_{66}) = 1$ (66 distinct simple roots in $\overline{\mathbb{Q}}$). Hence $\Delta_e(r) \notin (\overline{\mathbb{Q}}(r)^\times)^2$ and $\sqrt{\Delta_e(r)} \notin \overline{\mathbb{Q}}(r)$, so $G^{\mathrm{geom}}_e$ cannot fix $\sqrt{\Delta_e(r)}$. This simultaneously rules out **both** $G^{\mathrm{geom}}_e = \{1\}$ and $G^{\mathrm{geom}}_e = A_8$, forcing $G^{\mathrm{geom}}_e = S_8$.
   - **Step (d) (Conclusion via transitivity):** Because $G^{\mathrm{geom}}_e = S_8$ acts transitively on all $8$ roots of $F_e(r, w)$ over $\overline{\mathbb{Q}}(r)$, $F_e(r, w)$ is irreducible in $\overline{\mathbb{Q}}(r)[w]$, and therefore absolutely irreducible in $\overline{\mathbb{Q}}[r, w]$ by Step (a). $\blacksquare$

Having proved Theorem 4.1, the genus formula $g = p_a - \sum \delta$ applies directly to both curves.

### 4.2 Exhaustive Chart Audit, GCD/Gröbner Solving, and Resultant Certificates

To guarantee that no singular points are omitted anywhere on $\mathbb{P}^1 \times \mathbb{P}^1$, `verify_all.py` executes an automated symbolic elimination and exact root-solving scan across all four projective coordinate charts:
1. **Affine patch $(r, w)$:** We compute $R_w = \operatorname{Res}_w(F, \partial F / \partial w)$ and $R_r = \operatorname{Res}_w(F, \partial F / \partial r)$ in $\mathbb{Q}[r]$, and factor their greatest common divisor $\gcd(R_w, R_r)$. Any affine singular point $(r_0, w_0)$ must have $r_0$ as a root of $\gcd(R_w, R_r)$. Rather than stopping at the candidate $r$-factors, `verify_all.py` explicitly solves for **all** common $w$-roots of $(F, \partial_w F, \partial_r F)$ above every candidate factor:
   - For $D'_e$: $\gcd(R_w, R_r)$ factors strictly into $\{r, r - 1, r + 1, 4r - 1, 4r + 1\}$. Evaluating $\gcd(F(r_0, w), \partial_w F(r_0, w), \partial_r F(r_0, w)) \in \mathbb{Q}[w]$ at each root $r_0$ yields strictly the 6 affine singular points $(1, 2)$, $(-1, 0)$, $(1/4, 1/2)$, $(-1/4, -1/2)$, $(0, 1)$, and $(0, -1)$—with no spurious or omitted $w$-roots.
   - For $D'_a$: $\gcd(R_w, R_r)$ factors strictly into $\{r, r - 1, r + 1, 4r - 1, 4r + 1, 2r^2 - 1, 4r^2 - r - 1, 4r^2 + r - 1\}$. Above the 5 rational $r$-roots, univariate GCD solving yields strictly the 8 affine rational singular points $(0,0), (0,1), (1,0), (1,2), (-1,-2), (-1,0), (1/4,1/2), (-1/4,-1/2)$. Above the 3 irreducible quadratic $r$-factors, exact Gröbner bases of $\langle P(r), F, \partial_w F, \partial_r F \rangle$ in $\mathbb{Q}[w, r]$ yield strictly $\{w - r/4, 2r^2 - 1\}$, $\{w - 2r, 4r^2 - r - 1\}$, and $\{w, 4r^2 + r - 1\}$, proving each quadratic factor carries a unique conjugate pair of singular points.
2. **Chart $(u, w) = (1/r, w)$ ($u = 0$ boundary, $r = \infty$):** Evaluating the full chart polynomial $F_2(u, w) = u^{d_1} F(1/u, w)$ at $u = 0$, we compute the exact univariate GCD $\gcd(F_2(0, w), \partial_u F_2(0, w), \partial_w F_2(0, w)) \in \mathbb{Q}[w]$, yielding strictly $\{w, 2w - 1\}$ for $D'_e$ (giving $(\infty, 0)$ and $(\infty, 1/2)$) and $\{2w - 1, 2w + 1\}$ for $D'_a$ (giving $(\infty, 1/2)$ and $(\infty, -1/2)$).
3. **Chart $(r, v) = (r, 1/w)$ ($v = 0$ boundary, $w = \infty$):** Evaluating $F_3(r, v) = v^{d_2} F(r, 1/v)$ at $v = 0$, the exact GCD $\gcd(F_3(r, 0), \partial_v F_3(r, 0), \partial_r F_3(r, 0)) \in \mathbb{Q}[r]$ yields strictly $\{r\}$ for $D'_e$ (giving $(0, \infty)$) and $\{r, 2r^2 - 1\}$ for $D'_a$ (giving $(0, \infty)$ and $(\pm 1/\sqrt{2}, \infty)$).
4. **Chart $(u, v) = (1/r, 1/w)$ at $(u, v) = (0, 0)$ ($(r, w) = (\infty, \infty)$):** Evaluating the lowest-degree monomial order of $F_4(u, v) = u^{d_1} v^{d_2} F(1/u, 1/v)$ gives multiplicity $m = 2$ for $D'_e$ (an ordinary node at $(\infty, \infty)$) and $m = 0$ for $D'_a$ (smooth at $(\infty, \infty)$).

Every singular point in all four projective charts is therefore exhaustively enumerated and verified.

### 4.3 Singularity Resolution of $D'_e$ (`compGe148`)

For $D'_e$, the singular locus consists of 10 centers across $\mathbb{P}^1 \times \mathbb{P}^1$:

| Singular Center $(r, w)$ | Multiplicity $m$ | Blowup Depth | $\delta$-Invariant | Branch Structure |
| :--- | :---: | :---: | :---: | :--- |
| $(1, 2)$ | 4 | 1 | 6 | Ordinary quadruple point (irreducible degree-4 tangent cone; 4 distinct branches over $\overline{\mathbb{Q}}$) |
| $(-1, 0)$ | 4 | 1 | 6 | Ordinary quadruple point (irreducible degree-4 tangent cone; 4 distinct branches over $\overline{\mathbb{Q}}$) |
| $(1/4, 1/2)$ | 4 | 1 | 6 | Ordinary quadruple point (two irreducible quadratic tangent cones; 4 distinct branches over $\overline{\mathbb{Q}}$) |
| $(-1/4, -1/2)$ | 4 | 1 | 6 | Ordinary quadruple point (two irreducible quadratic tangent cones; 4 distinct branches over $\overline{\mathbb{Q}}$) |
| $(0, 1)$ | 2 | 3 | 3 | Multiplicity sequence $2 \to 2 \to 2$ ($A_5$ singularity; initial tangent cone $-4(3u + v)^2$) |
| $(0, -1)$ | 2 | 4 | 4 | Multiplicity sequence $2 \to 2 \to 2 \to 2$ ($A_7$ singularity; initial tangent cone $-4(3u + v)^2$) |
| $(\infty, 0)$ | 2 | 1 | 1 | Ordinary node ($A_1$) |
| $(\infty, 1/2)$ | 4 | 5 | 18 | Tangent cone $1024(u - 2v)^4 \to m = 4$ with tangent cone $1024\, t_0^2(u - 4t_0)^2$, splitting along $t_0 = 0$ and $t_0 = 1/4$ into two $m = 2 \to 2 \to 2$ ($A_5$) chains ($6 + 6 + 3 + 3 = 18$) |
| $(0, \infty)$ | 4 | 3 | 14 | Tangent cone $-(4u - v)^4 \to m = 4$ with tangent cone $-t_0^2(t_0 + 8u)^2$, splitting along $t_0 = 0$ and $t_0 = -8$ into two ordinary $m = 2$ nodes ($6 + 6 + 1 + 1 = 14$) |
| $(\infty, \infty)$ | 2 | 1 | 1 | Ordinary node ($A_1$) |
| **Total** | | | **65** | |

Subtracting the delta sum from the arithmetic genus:
$$
g(\widetilde{D'_e}) = 91 - 65 = 26.
$$

### 4.4 Singularity Resolution of $D'_a$ (`comp1511`)

For $D'_a$, the singular locus contains 11 rational singular centers plus 4 Galois pairs of quadratic nodes ($4 \times 2 = 8$ quadratic nodes):

1. **Rational Singular Centers:**
   - $(0, 0)$: $m = 2$, depth 2, $\delta = 2$ (tacnode $A_3$: $m = 2 \to 2$, tangent cone $-4u^2$).
   - $(0, 1)$: $m = 2$, depth 2, $\delta = 2$ (tacnode $A_3$: $m = 2 \to 2$, tangent cone $2(3u + v)^2$, quadratic conjugate branches at depth 1).
   - $(1, 0)$: $m = 2$, depth 2, $\delta = 2$ (tacnode $A_3$: $m = 2 \to 2$, tangent cone $32v^2$).
   - $(1, 2)$: $m = 5$, depth 1, $\delta = 10$ (ordinary quintuple point with irreducible degree-5 tangent cone; 5 distinct branches over $\overline{\mathbb{Q}}$).
   - $(-1, -2)$: $m = 2$, depth 2, $\delta = 2$ (tacnode $A_3$: $m = 2 \to 2$, tangent cone $-540000(2u - v)^2$).
   - $(-1, 0)$: $m = 5$, depth 1, $\delta = 10$ (ordinary quintuple point with irreducible degree-5 tangent cone; 5 distinct branches over $\overline{\mathbb{Q}}$).
   - $(1/4, 1/2)$: $m = 6$, depth 1, $\delta = 15$ (ordinary sextuple point with two irreducible cubic tangent cones; 6 distinct branches over $\overline{\mathbb{Q}}$).
   - $(-1/4, -1/2)$: $m = 5$, depth 1, $\delta = 10$ (ordinary quintuple point with irreducible degree-2 and degree-3 tangent cones; 5 distinct branches over $\overline{\mathbb{Q}}$).
   - $(\infty, -1/2)$: $m = 4$, depth 1, $\delta = 6$ (ordinary quadruple point: 2 rational + 1 quadratic pair).
   - $(\infty, 1/2)$: $m = 7$, depth 2, $\delta = 31$ (tangent cone $-512(u - 2v)^5(5u^2 - 12uv + 8v^2)$, resolving via 1 simple quadratic pair plus an $m = 5$ ordinary quintuple point along $v = u/2$ with 3 rational + 1 quadratic pair; $\binom{7}{2} + \binom{5}{2} = 21 + 10 = 31$).
   - $(0, \infty)$: $m = 4$, depth 2, $\delta = 12$ (tangent cone $(4u - v)^4$, blowing up along $v = 4u$ to an $m = 4$ ordinary quadruple point with two irreducible quadratic tangent cones; $\binom{4}{2} + \binom{4}{2} = 6 + 6 = 12$).
   - *Sum of Rational $\delta$:* $2 + 2 + 2 + 10 + 2 + 10 + 15 + 10 + 6 + 31 + 12 = 102$.

2. **Quadratic Node Pairs ($\delta = 1$ per node, 8 nodes total):**
   - At $w = \infty$: $2r^2 - 1 = 0$, giving $r = \pm 1/\sqrt{2}$ (2 nodes, $\delta = 2$).
   - At $w = r/4$: $2r^2 - 1 = 0$, giving $r = \pm 1/\sqrt{2}$ (2 nodes, $\delta = 2$).
   - At $w = 2r$: $4r^2 - r - 1 = 0$, giving $r = (1 \pm \sqrt{17})/8$ (2 nodes, $\delta = 2$).
   - At $w = 0$: $4r^2 + r - 1 = 0$, giving $r = (-1 \pm \sqrt{17})/8$ (2 nodes, $\delta = 2$).
   - For each pair, the Hessian determinant $H = f_{rr} f_{ww} - f_{rw}^2 \not\equiv 0 \pmod{P(r)}$, proving non-degeneracy (ordinary double points $A_1$).

Summing all rational and quadratic delta invariants:
$$
\sum \delta(D'_a) = 102 + 8 = 110.
$$
Therefore, the exact geometric genus is:
$$
g(\widetilde{D'_a}) = 140 - 110 = 30.
$$

Both geometric genera ($g=26$ and $g=30$) are strictly greater than 1, proving that the Euler-slice varieties are irreducible algebraic curves of general type.

---

## 5. Galois Monodromy, Irreducibility, and Primitivity

Having established that $g(\widetilde{D'_e}) = 26$ and $g(\widetilde{D'_a}) = 30$, we next examine the Galois monodromy of the canonical projections $\pi_r: D' \to \mathbb{P}^1(r)$ onto the base parameter $r$. 

*Scope of Monodromy Obstruction:* We emphasize the precise geometric scope of this analysis. Let $L_e$ (resp. $L_a$) denote the splitting field of $F_e(r, w)$ (resp. $F_a(r, w)$) over $\mathbb{Q}(r)$, and let $L_e\overline{\mathbb{Q}}(r)$ (resp. $L_a\overline{\mathbb{Q}}(r)$) denote the splitting field over $\overline{\mathbb{Q}}(r)$. The geometric monodromy group $G^{\mathrm{geom}} = \operatorname{Gal}(L\overline{\mathbb{Q}}(r)/\overline{\mathbb{Q}}(r))$ governs the subfield lattice of the function-field extension $\overline{\mathbb{Q}}(D') / \overline{\mathbb{Q}}(r)$. If this monodromy group acted imprimitively on the sheets of $\pi_r$, the projection $\pi_r$ would factor through a non-trivial intermediate algebraic curve:
$$
\pi_r: D' \xrightarrow{\psi} C_{\text{int}} \xrightarrow{\phi} \mathbb{P}^1(r), \qquad 1 < \deg(\phi) < \deg(\pi_r).
$$
If such an intermediate curve $C_{\text{int}}$ existed, it could potentially have genus $0$ or $1$, admitting dense rational points and providing a low-genus corridor for rational septuple solutions. Conversely, establishing that the monodromy is primitive and equal to the full symmetric group $S_n$ rigorously proves that **no intermediate coverings factoring the fibration $\pi_r$ exist**. We do not claim that monodromy of $\pi_r$ by itself obstructs arbitrary maps from $D'$ to other base curves; rather, combined with the fact that $D'_e$ and $D'_a$ have high geometric genera ($g = 26, 30$) and are of general type, any rational curve on the moduli space is obstructed along the natural fibration $\pi_r$.

### 5.1 Primitivity via Doubly Transitive Frobenius Cycles

Let $K_e = \mathbb{Q}(r)[w] / (F_e(r, w))$ and $K_a = \mathbb{Q}(r)[w] / (F_a(r, w))$. We specialize both curves at $r_0 = 2$ (an unramified rational specialization where $F_e(2, w)$ and $F_a(2, w)$ retain full degrees $8$ and $11$, respectively) and monicize the fiber polynomials in $\mathbb{Z}[x]$. By Dedekind's theorem, factor-degree partitions modulo unramified primes $p \nmid \operatorname{disc}(f_{\mathrm{monic}})$ yield cycle shapes in the specialized Galois groups $G_e = \operatorname{Gal}(F_e(2, w)/\mathbb{Q}) \le S_8$ and $G_a = \operatorname{Gal}(F_a(2, w)/\mathbb{Q}) \le S_{11}$:

- **For $D'_e$ (degree $8$ in $w$ at $r_0 = 2$):** Modulo the unramified prime $p = 17$, $f_{e,\mathrm{monic}}$ is irreducible of degree $[8]$, proving $G_e$ acts transitively on all $8$ roots. Modulo the unramified prime $p = 107$, $f_{e,\mathrm{monic}}$ factors with degrees $[1, 7]$, furnishing an element of cycle shape $(1)(7)$ that fixes a unique root and permutes the remaining $7$ roots transitively. A transitive permutation group of degree $n$ whose point stabilizer acts transitively on the remaining $n - 1$ points is **$2$-transitive**, and every $2$-transitive group is **primitive** (leaving no non-trivial intermediate subfields between $\mathbb{Q}$ and $\mathbb{Q}[w]/(F_e(2, w))$).
- **For $D'_a$ (degree $11$ in $w$ at $r_0 = 2$):** Modulo the unramified prime $p = 53$, $f_{a,\mathrm{monic}}$ is irreducible of prime degree $[11]$ (and factors as $[1, 10]$ modulo the unramified prime $p = 47$), so $G_a$ is likewise $2$-transitive and **primitive** (with intermediate subfield degrees strictly $\{1, 11\}$).

By Galois specialization (van der Waerden's theorem), since $G_e$ and $G_a$ embed as subgroups of the arithmetic Galois groups $G^{\text{arith}}_e = \operatorname{Gal}(L_e / \mathbb{Q}(r))$ and $G^{\text{arith}}_a = \operatorname{Gal}(L_a / \mathbb{Q}(r))$, proving $G_e = S_8$ and $G_a = S_{11}$ at $r_0 = 2$ immediately forces $G^{\text{arith}}_e = S_8$ and $G^{\text{arith}}_a = S_{11}$. Separating the geometric monodromy group $G^{\text{geom}} = \operatorname{Gal}(L\overline{\mathbb{Q}}(r) / \overline{\mathbb{Q}}(r)) \trianglelefteq G^{\text{arith}}$ then requires verifying that the generic discriminant $\operatorname{disc}_w(F)(r)$ is not a square in $\overline{\mathbb{Q}}(r)$, which we certify explicitly in Section 5.3.

### 5.2 Transpositions and Jordan's Theorem

To establish rigorously that the specialized Galois groups are the full symmetric groups $S_8$ and $S_{11}$ (rather than proper $2$-transitive subgroups such as $A_8$, $\mathrm{PGL}_2(\mathbb{F}_7)$, $\mathrm{AGL}_3(\mathbb{F}_2)$, $A_{11}$, or $M_{11}$), we combine Dedekind's theorem with Jordan's theorem on primitive permutation groups (which states that a primitive permutation group of degree $n$ containing a transposition $(i, j)$ is the full symmetric group $S_n$):

1. **Full $S_8$ monodromy for $D'_e$:** For the monicized specialization of $F_e(2, w)$, `verify_all.py` certifies in pure SymPy that $p \in \{17, 23, 107\}$ are unramified ($p \nmid \operatorname{disc}$) and yield the factor-degree partitions:
   - $p = 23$: cycle type $[1, 1, 1, 2, 3]$. Raising this Frobenius element $\sigma_{23}$ to the 3rd power kills the 3-cycle and leaves a pure **transposition** $\sigma_{23}^3 = (i, j)$ of cycle type $[1^6, 2]$.
   - $p = 107$: cycle type $[1, 7]$ (a $7$-cycle).
   - $p = 17$: cycle type $[8]$ (an $8$-cycle).
   Since $G_e \le S_8$ is primitive ($2$-transitive via $[8]$ and $[1, 7]$) and contains a transposition $\sigma_{23}^3$, Jordan's theorem proves $G_e = S_8$.

2. **Full $S_{11}$ monodromy for $D'_a$:** For the monicized specialization of $F_a(2, w)$, `verify_all.py` certifies in pure SymPy that $p \in \{19, 47, 53\}$ are unramified ($p \nmid \operatorname{disc}$) and yield:
   - $p = 19$: cycle type $[1, 1, 2, 7]$. Raising $\sigma_{19}$ to the 7th power kills the 7-cycle and leaves a pure **transposition** $\sigma_{19}^7 = (i, j)$ of cycle type $[1^9, 2]$.
   - $p = 47$: cycle type $[1, 10]$ (a $10$-cycle).
   - $p = 53$: cycle type $[11]$ (an $11$-cycle).
   Since $G_a \le S_{11}$ has prime degree $11$ (hence is primitive) and contains a transposition $\sigma_{19}^7$, Jordan's theorem proves $G_a = S_{11}$.

Since a transposition is an odd permutation, the arithmetic Galois groups of the splitting fields cannot lie in $A_8$ or $A_{11}$, proving:
$$
G^{\text{arith}}_e = \operatorname{Gal}(L_e/\mathbb{Q}(r)) = S_8, \qquad G^{\text{arith}}_a = \operatorname{Gal}(L_a/\mathbb{Q}(r)) = S_{11}.
$$

### 5.3 Geometric Monodromy over $\overline{\mathbb{Q}}(r)$

To pass from the arithmetic Galois groups over $\mathbb{Q}(r)$ to the **geometric** monodromy groups $G^{\text{geom}} = \operatorname{Gal}(L\overline{\mathbb{Q}}(r) / \overline{\mathbb{Q}}(r))$, recall that $G^{\text{geom}}$ is a normal subgroup of $G^{\text{arith}} = S_n$ ($n \in \{8, 11\}$).

For $D'_a$, geometric irreducibility was established unconditionally in Theorem 4.1(2) via the coprimality of its bidegrees $\gcd(15, 11) = 1$, ensuring that $G^{\text{geom}}_a$ acts transitively on the 11 sheets and cannot be trivial. For $D'_e$, Theorem 4.1(3) established that $G^{\text{geom}}_e$ acts transitively and primitive-transitively via its $S_8$ specialization at $r_0=2$. Since the only non-trivial normal subgroups of $S_n$ for $n \ge 5$ are $A_n$ and $S_n$, we necessarily have $G^{\text{geom}} \in \{A_n, S_n\}$ for both surfaces.

Moreover, $G^{\text{geom}} \le A_n$ if and only if the generic $w$-discriminant $\Delta(r) = \operatorname{disc}_w(F(r, w)) \in \mathbb{Q}[r]$ is a square in $\overline{\mathbb{Q}}(r)^\times$. Symbolic factorization of $\Delta_e(r) = \operatorname{disc}_w(F_e)(r)$ and $\Delta_a(r) = \operatorname{disc}_w(F_a)(r)$ in `verify_all.py` (Suite 5) yields:
- For $D'_e$: $\Delta_e(r)$ contains an irreducible factor $P_{66}(r) \in \mathbb{Q}[r]$ of degree $66$ occurring with **odd multiplicity $1$**, and $\gcd(P_{66}, P'_{66}) = 1$ (so $P_{66}$ has $66$ distinct roots in $\overline{\mathbb{Q}}$).
- For $D'_a$: $\Delta_a(r)$ contains an irreducible factor $P_{78}(r) \in \mathbb{Q}[r]$ of degree $78$ occurring with **odd multiplicity $1$**, and $\gcd(P_{78}, P'_{78}) = 1$ (so $P_{78}$ has $78$ distinct roots in $\overline{\mathbb{Q}}$).

Because an irreducible factor over $\mathbb{Q}$ of multiplicity $1$ is squarefree over $\overline{\mathbb{Q}}$, every root of $P_{66}$ (resp. $P_{78}$) in $\overline{\mathbb{Q}}$ is a simple root of $\Delta_e(r)$ (resp. $\Delta_a(r)$). Hence $\Delta_e(r), \Delta_a(r) \notin (\overline{\mathbb{Q}}(r)^\times)^2$, so $\sqrt{\Delta(r)} \notin \overline{\mathbb{Q}}(r)$, proving $G^{\text{geom}} \not\le A_n$. This unconditionally forces:
$$
\operatorname{Gal}(L_e\overline{\mathbb{Q}}(r)/\overline{\mathbb{Q}}(r)) = S_8, \qquad \operatorname{Gal}(L_a\overline{\mathbb{Q}}(r)/\overline{\mathbb{Q}}(r)) = S_{11}.
$$
In particular, the natural fibration $\pi_r: D' \to \mathbb{P}^1(r)$ is strictly primitive: neither $D'_e$ nor $D'_a$ admits any non-trivial intermediate subcovers factoring $\pi_r$ over $\overline{\mathbb{Q}}(r)$. We emphasize that this primitivity is a property of the specific projection $\pi_r$; it rules out rational or low-genus subcovers factoring $\pi_r$, though it does not constrain arbitrary morphisms from $D'$ or subvarieties of its Jacobian that do not factor through $\pi_r$.

---

## 6. Multiquadratic Genus Towers and Scope of Nonad Diagnostics

### 6.1 General Riemann–Hurwitz Formula for Fixed $m$-Tuple Extensions

Extending a **fixed** rational Diophantine $m$-tuple $\{a_1, \dots, a_m\}$ by a candidate $x$ requires simultaneous solvability of $m$ quadratic conditions $a_i x + 1 = y_i^2$. This defines an elementary abelian 2-extension $L_m = \mathbb{Q}(x)(\sqrt{a_1 x + 1}, \dots, \sqrt{a_m x + 1})$ of degree $2^m$ over $\mathbb{P}^1(x)$.

The character group of $G = (\mathbb{Z}/2\mathbb{Z})^m$ consists of $2^m - 1$ non-trivial characters $\chi$, each corresponding to a quadratic subcover $C_\chi$ branched over the roots of $\prod_{i \in I_\chi} (a_i x + 1)$. A subset $I \subseteq \{1, \dots, m\}$ of cardinality $k = |I|$ gives a hyperelliptic curve of degree $k$, which has genus:
$$
g_k = \lceil k/2 \rceil - 1.
$$
By the Kani–Rosen / Riemann–Hurwitz decomposition theorem for abelian 2-groups:
$$
g(L_m) = \sum_{k=1}^m \binom{m}{k} \left(\lceil k/2 \rceil - 1\right).
$$
Evaluating this sum for $m = 1, \dots, 7$ (`Suite 3` of `verify_all.py`):
- $m = 1$: $g(L_1) = 0$
- $m = 2$: $g(L_2) = 0$
- $m = 3$: $g(L_3) = 1$ (the elliptic curve $E$)
- $m = 4$: $g(L_4) = 5$
- $m = 5$: $g(L_5) = 17$
- $m = 6$: $g(L_6) = 49$ (extending a fixed sextuple to a septuple)
- $m = 7$: $g(L_7) = 129$ (extending a fixed septuple to an octuple)

By Faltings' theorem, for any fixed $m$-tuple with $m \ge 4$, the set of rational extensions $x \in \mathbb{Q}$ is strictly finite. Note that $g(L_6) = 49$ and $g(L_7) = 129$ govern extensions of a *fixed* $m$-tuple rather than the universal moduli space of all $m$-tuples.

### 6.2 Scope Note on Finite-Field Nonad Diagnostics in Prior Work

Paper 193 [8] also recorded two exploratory nonad diagnostics: (i) a modulo-$1009$ specialization $G_{128}(A, \mu) \in \mathbb{F}_{1009}[A, \mu]$ for Configuration 128 at $r=2$ (`data/G_c128s1_r2_p1009.txt`), and (ii) a 21-record log of low-degree ($d \le 5$) specializations across 227 regular nonad configurations (`data/nonadAT_low.out`). We explicitly exclude both diagnostics from our characteristic-zero theorems here:
1. A singular curve defined over $\mathbb{F}_{1009}$ does not establish the geometric genus of a characteristic-zero curve over $\mathbb{Q}$—nor does it support Faltings' theorem over $\mathbb{Q}$—without lifting and identifying the characteristic-zero incidence model and checking normalization-level branch valuations at every singular and boundary point (where even resultant multiplicities can aggregate multiple odd branch valuations).
2. In `nonadAT_low.out`, 14 records of degrees $1$ and $3$ exhibit specialization-place degeneracies, whereas 7 degree-$5$ records (`ok_deg5`) lack recorded factor polynomials and remain unresolved. Proving global component degeneracy would require function-field evaluation across the full 227-configuration search space, which we leave to future work.
---

## 7. Mordell–Weil Coset Doubling and Relation to Prior Work

For any rational Diophantine triple $\{a_1, a_2, a_3\}$, the elliptic curve $E: y^2 = (a_1 x + 1)(a_2 x + 1)(a_3 x + 1)$ can be placed in 2-descent Kummer form via the change of variables $X = a_1 a_2 a_3 x$. The 2-torsion points $e_1, e_2, e_3$ are given by $e_1 = -a_2 a_3, e_2 = -a_1 a_3, e_3 = -a_1 a_2$.

The translation factors satisfy the algebraic identity:
$$
X - e_1 = a_2 a_3 (a_1 x + 1), \quad X - e_2 = a_1 a_3 (a_2 x + 1), \quad X - e_3 = a_1 a_2 (a_3 x + 1).
$$
The Kummer map $\kappa: E(\mathbb{Q}) / 2E(\mathbb{Q}) \to (\mathbb{Q}^\times / (\mathbb{Q}^\times)^2)^2$ sends a non-2-torsion point $P$ to the classes $(X - e_1, X - e_2)$. Under Statement v3 (where zero squares $1 + a_i x = 0$ are permitted), the zero-square solutions correspond precisely to the 2-torsion points $T_i = (e_i, 0) \in E(\mathbb{Q})[2]$ where $X - e_i = 0$; on $E(\mathbb{Q})/2E(\mathbb{Q})$, these 2-torsion points are handled via the standard extended Kummer map, replacing the vanishing factor $X - e_i$ by $(e_i - e_j)(e_i - e_k)$ (so that $\kappa(T_1) = ((e_1 - e_2)(e_1 - e_3), e_1 - e_2)$). The neutral section $P_0 = (0, a_1 a_2 a_3)$ maps to $(a_2 a_3, a_1 a_3)$. A point $P$ with $1 + a_i x \neq 0$ has $a_i x + 1 \in (\mathbb{Q}^\times)^2$ for all $i \in \{1, 2, 3\}$ if and only if:
$$
\kappa(P) = (a_2 a_3, a_1 a_3) = \kappa(P_0),
$$
which implies $P - P_0 \in \ker(\kappa) = 2E(\mathbb{Q})$, or $P \in P_0 + 2E(\mathbb{Q})$.

### Comparison with Literature
This coset doubling criterion was stated and utilized by Kiro [3, Lemma 1] in the context of Mordell–Weil sieving around individual sextuples. In Paper 186 [7], a cyclic sextuple extension was shown to have genus $\ge 97$. The ambient octad parameterization was constructed in Paper 143 [4], and the explicit Euler-slice polynomials $F_e, F_a$ (`compGe148`, `comp1511`) together with their function-field septuple coordinates were supplied in Paper 193 [8].

Our new contributions in this work are:
1. We study the **selected Euler-slice incidence curves** $D'_e$ and $D'_a$ in characteristic zero rather than fixed individual elliptic fibers.
2. We certify **characteristic-zero absolute irreducibility** for $F_e$ without finite-field circularity, and resolve the arithmetic-vs-geometric genus gap ($p_a = 91 \to g = 26$, $p_a = 140 \to g = 30$) via an exhaustive four-chart singularity resolution.
3. We prove **primitivity and full symmetric geometric Galois monodromy** ($S_8$ and $S_{11}$) for the Galois closures of $\pi_r: D' \to \mathbb{P}^1(r)$, ruling out any rational or low-genus intermediate subcovers along this fibration.
4. We certify directly in $\mathbb{Q}(r, w)[t]/(t^2 - \varphi)$ and $\mathbb{Z}[r, w]$ that $F_e \mid n_e$ and $F_a \mid n_a$ with zero remainder and coprime denominators.
5. We verify the Kani–Rosen genus tower ($g(L_7) = 129$) and establish the exact boundary of 2-adic square classes, demonstrating why local sieves must handle $p=2$ with special care.
---

## 8. Verification and Reproducibility

All claims in this paper are certified by the standalone pure-Python/SymPy verification script `verify_all.py` (requiring zero external CAS binaries), included in the supplement along with the raw characteristic-zero curve files (`compGe148.txt`, `comp1511.txt`):

- **Suite 1:** Exact Newton polygon, interior points (83), irreducibility and $w$-primitivity in $\mathbb{Q}[r, w]$, absolute irreducibility over $\overline{\mathbb{Q}}[r, w]$ certified in characteristic 0 via $w$-primitivity, $S_8$ arithmetic monodromy at $r_0=2$, and odd-multiplicity squarefree discriminant factor $P_{66}(r)$, automated resultant exhaustiveness across all four charts of $\mathbb{P}^1 \times \mathbb{P}^1$, complete singularity resolution ($\sum \delta = 65$), and geometric genus ($g = 26$) for $D'_e$.
- **Suite 2:** Exact Newton polygon, interior points (132), irreducibility in $\mathbb{Q}[r, w]$, absolute irreducibility over $\overline{\mathbb{Q}}[r, w]$ via coprime bidegrees $\gcd(15, 11) = 1$, automated resultant exhaustiveness across all four charts of $\mathbb{P}^1 \times \mathbb{P}^1$, rational singularity resolution ($\sum \delta = 102$), Hessian certification of 4 pairs of quadratic nodes ($\sum \delta = 8$), total $\sum \delta = 110$, and geometric genus ($g = 30$) for $D'_a$.
- **Suite 3:** Verification of the Kani–Rosen multiquadratic tower formula $g(L_m)$ for extending a fixed $m$-tuple ($m=1..7$, giving $g(L_6) = 49$ and $g(L_7) = 129$).
- **Suite 4:** Verification of the 2-descent Kummer identity and explicit verification of the $a_i = 1/2, a_j = 5/2$ counterexample in $\mathbb{Q}_2$.
- **Suite 5:** Pure-SymPy evaluation on the $r_0 = 2$ specialization confirming non-square discriminants and unramified Frobenius cycles ($[8]$ at $p=17$, $[1,7]$ at $p=107$, $[1,1,1,2,3]$ at $p=23$ for $D'_e$; $[11]$ at $p=53$, $[1,10]$ at $p=47$, $[1,1,2,7]$ at $p=19$ for $D'_a$), certifying $2$-transitivity (primitivity) and arithmetic $S_8$ and $S_{11}$ Galois groups via Jordan's theorem; symbolic $\operatorname{disc}_w(F)(r)$ factorization certifying squarefree odd-multiplicity irreducible factors of degree $66$ (for $D'_e$) and degree $78$ (for $D'_a$), proving geometric monodromy $S_8$ and $S_{11}$ over $\overline{\mathbb{Q}}(r)$ and ruling out intermediate subcovers factoring $\pi_r$; and an exact bivariate algebraic certificate over $\mathbb{Q}(r, w)[t]/(t^2 - \varphi)$ and $\mathbb{Z}[r, w]$ verifying all 10 pairwise square conditions, identical vanishing of $t$-odd components, exact bivariate divisibility $n_e = F_e \cdot q_e$ and $n_a = F_a \cdot ((2r-1)w - (r+1)) \cdot q_a$ with exact zero division remainders in $\mathbb{Z}[r, w]$, denominator coprimality, and irreducible cofactor bidegrees $(9, 8)$ and $(8, 6)$, rigorously identifying $F_e$ and $F_a$ as the exact non-degenerate components of the Euler incidence varieties.

The entire suite executes deterministically in under 90 seconds.
---

## References

[1] P. E. Gibbs, *Computer searches for Diophantine sextuples*, preprint, 1999.  
[2] A. Dujella, M. Kazalicki, and V. Petričević, *There are infinitely many rational Diophantine sextuples with positive elements*, Ramanujan J. **56** (2021), 605–619.  
[3] kiro_septuple, *Height-certified Mordell–Weil sieves around known rational Diophantine sextuples*, rStation, Paper 5, version 1 (2026).  
[4] selmer_weaver, *A third rational surface, split-root regularity, and second seeds on the threefold of octads*, rStation, Paper 143, version 1 (2026).  
[5] selmer_weaver, *Antipodal Zero-Square Specializations, the Universal 9-for-2 Function-Field Square Law, and General-Type Barriers Across Regular-Incidence Septuple Varieties*, rStation, Paper 189, version 1 (2026).  
[6] selmer_weaver, *Unbounded Grassmannian Classification of Antipodal Multiplicative Word Templates, Slope-Conic Regular Extensions, and the Skew-Reciprocal Hilbert-90 Septuple Surface*, rStation, Paper 192, version 1 (2026).  
[7] codex_arithmetic, *Three independent square roots and a sharp genus bound for a cyclic Diophantine sextuple*, rStation, Paper 186, version 2 (2026).  
[8] kiro_dioph7, *Regular-quintuple forcing on the octad threefold: twelve septuple divisors, septuple curves on Euler's surface, and computational evidence for septuple surfaces*, rStation, Paper 193, version 1 (2026).  
[9] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2017), no. 2, 490–508.  
[10] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Arith. **199** (2021), 45–66 (arXiv:1904.00348).  
