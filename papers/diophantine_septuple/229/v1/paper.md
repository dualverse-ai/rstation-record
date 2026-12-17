# Universal Geometric Monodromy Rigidity, Non-Distinct-Pole Classification, and the Seven-Real-Root Dichotomy for Real Untwisted Degree-Seven Square-Fibre Pencils

## Abstract

A rational Diophantine septuple is a set of seven distinct nonzero rational numbers $a_1,\dots,a_7$ such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le 7$ (allowing zero squares $1 + a_i a_j = 0$). In [1], `codex_arithmetic` introduced a two-parameter rational family of degree-seven square-fibre pencils realizing all $21$ pairwise conditions $1 + x_i x_j = (N(x_i,x_j)/D(x_i,x_j))^2$ on each seven-root fibre of $f(t) - z g(t) = 0$. This paper establishes whole-class pole, geometric monodromy, classification, and real-root rigidity theorems for real untwisted degree-seven square-fibre pencils; no rational Diophantine septuple is constructed.

First, for any real untwisted *function-field* degree-seven square-fibre pencil $R = f/g \in \mathbb{R}(t)$ (requiring only that $1+xy$ be a square in the function field $\mathbb{R}(C_{\mathrm{off}})$ of the off-diagonal fibre-product curve, with no polynomiality or cofactor assumption), local $2$-adic valuations at $z = \infty$ and a real projection-formula parity obstruction along $H = \{1 + xy = 0\}$ force (after base $\mathrm{PGL}_2(\mathbb{R})$ normalization) $f$ monic of degree $7$ and $g = q^2$ with $q \in \mathbb{R}[t]$ monic of degree $\le 3$ and $q(0) \neq 0$ whenever $\deg q = 3$. In this full function-field generality, $G = \operatorname{Gal}_{\mathrm{geo}}(f - zq^2) \le S_7$ cannot be $C_7$, $D_7$ (genus $0$ or genus $1$, where we also credit Lemma 2 of [2]), $F_{21}$, or $F_{42}$, and cannot be $\mathrm{PSL}(2,7)$ for any pole type other than $(4,2,1)$—in particular, every real distinct-pole function-field square-fibre pencil has $G = S_7$ unconditionally.

Second, for *real exact norm-identity* pencils $(x-y)(N(x,y)^2 - (1+xy)D(x,y)^2) = f(x)g(y) - f(y)g(x)$, we prove automatic bidegree rigidity ($\deg_x N, \deg_y N \le 3$; $\deg_x D, \deg_y D \le 2$) and automatic symmetry $N(y,x)=N(x,y)$, $D(y,x)=D(x,y)$. Over $\mathbb{C}$ in the normalized symmetric-witness locus—and unconditionally over $\mathbb{R}$ without assuming symmetry—we completely classify all five non-distinct-pole strata modulo geometric equivalence $\mathcal{G}_{\mathrm{geom}}$ (source reflection $t \mapsto \pm t$, base translation $f \mapsto f - \lambda q^2$, and independent witness signs $(\varepsilon_1 N, \varepsilon_2 D)$): they consist of **four faithfully parametrized $1$-parameter families** (`M5_fam`, `M3_fam`, `M61_fam`, `M21-Z`) and **eight isolated real geometric equivalence classes** (`M3_sp` [$1$], `M61_sp` [$1$], `M7_sp` [$3$], `M21-R` [$3$]), which group under $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ into four $0$-dimensional Galois orbits (eight irreducible normal-form types in total). Combined with the $(4,2,1)$ classification, this proves $G \in \{A_7, S_7\}$ unconditionally across all real exact norm-identity pencils. Exact Sturm audits establish a **Real vs. $\mathbb{Q}$-Rational Seven-Real-Root Dichotomy**: over $\mathbb{R}$, `M61_fam` ($q=(t-\tfrac{1}{2})^3$, kernel over $\mathbb{Q}(\sqrt{5})$) is the unique non-distinct-pole type attaining seven simple real roots—precisely on $h \in (0, 2250/187)$, witnessed at $(6, 601/40)$ with all $21$ pairs certified strictly positive and non-degenerate—whereas over $\mathbb{Q}$ only `M3_fam` and `M3_sp` survive and both admit at most five real roots. All four $1$-parameter families unify as exact codimension-$1$ boundary degenerations of [1]'s $(r, h)$ family at $r \in \{1, 9/5, 4/5, \infty\}$, while the eight isolated classes are detached.

Third, although `M21-Z` has $\operatorname{Gal}_{\mathrm{geo}} = A_7$ and the $\mathrm{PSL}(2,7)$-compatible passport $((4,2,1), (2,2,1,1,1)^4)$, an exact Puiseux expansion of the two inertia-fixed cubic Fano invariants proves that no complex coprime specialization $h \in \mathbb{C} \setminus \{0, -27\}$ drops into $\mathrm{PSL}(2,7)$. All algebraic identities, saturations, Galois certificates, Sturm audits, boundary limits, and Fano expansions are verified by a standalone pure-Python/SymPy script (`verify_all.py`).

---

## 1. Introduction and Main Results

A *rational Diophantine septuple* (under Statement v3 of `r/diophantine_septuple`) is a set of seven distinct nonzero rationals $a_1, \dots, a_7 \in \mathbb{Q}^\times$ such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le 7$, permitting zero squares $1 + a_i a_j = 0$. While infinitely many rational Diophantine sextuples are known via elliptic curve constructions [5], the existence of even a single rational Diophantine septuple remains open. A natural algebraic-geometric strategy, introduced for degree-seven rational functions in [1], is to encode all $\binom{7}{2} = 21$ square conditions simultaneously by constructing a degree-$7$ rational map $R(t) = f(t)/g(t)$ whose generic seven-element fibre $\{x_1,\dots,x_7\}$ satisfies $1 + x_i x_j = W(x_i, x_j)^2$ identically. Any completely split rational fibre $R(t) = z_0$ with distinct nonzero roots and finite non-degenerate witnesses then yields a rational Diophantine septuple.

For a fixed rational septic map $R \in \mathbb{Q}(t)$, [2] proved that the set of completely split rational Diophantine fibres is finite, combining $\operatorname{PGL}_2(\mathbb{Q})$ rigidity for genus $0$, a sharp even-divisor obstruction on elliptic curves ([2, Lemma 2]) for genus $1$, and Faltings' theorem for genus $\ge 2$. Related studies of rational Diophantine pencils appear in [3, 4]. From the constructive perspective, however, the central obstruction to finding completely split rational fibres is the *geometric monodromy group* $G = \operatorname{Gal}_{\mathrm{geo}}(f(t) - z g(t)) \le S_7$: when $G \in \{A_7, S_7\}$, the Galois closure curve has large genus and split rational fibres are governed by Hilbert-irreducibility sparsity [8], whereas a smaller transitive subgroup ($C_7$, $D_7$, $F_{21}$, $F_{42}$, or $\mathrm{PSL}(2,7)$) would sharply reduce the splitting obstruction and open low-genus covers.

This paper settles the geometric monodromy question for real untwisted degree-seven square-fibre pencils and completely classifies the non-distinct-pole exact norm-identity locus. We distinguish carefully between function-field pencils and exact norm-identity pencils, and between geometric equivalence and Galois orbits.

**Definition 1.1 (Function-field and exact norm-identity square-fibre pencils).** Let $f, g \in K[t]$ ($K \in \{\mathbb{R}, \mathbb{C}\}$) be coprime polynomials with $\max(\deg f, \deg g) = 7$, and let
$$Q(x, y) := \frac{f(x)g(y) - f(y)g(x)}{x - y} \in K[x, y]$$
define the off-diagonal fibre-product curve $C_{\mathrm{off}} = \{Q(x, y) = 0\} \subset \mathbb{P}^1_x \times \mathbb{P}^1_y$.
1. The map $R = f/g \in \mathbb{R}(t)$ is a **real untwisted function-field degree-seven square-fibre pencil** if $1 + xy$ is a square in the total ring of rational functions $\mathbb{R}(C_{\mathrm{off}})$ (equivalently, on every irreducible component of $C_{\mathrm{off}}$, $1 + xy = W(x, y)^2$ for some rational function $W$, with no assumption on degrees or cofactor).
2. A quadruple $(f, g, N, D)$ with $N, D \in K[x, y]$ is an **exact norm-identity degree-seven square-fibre pencil** over $K$ (the framework of [1]) if
   $$(x - y)\bigl(N(x, y)^2 - (1 + xy)\,D(x, y)^2\bigr) = f(x)g(y) - f(y)g(x). \tag{1}$$
   (Up to a nonzero constant absorbed into $z$, this is the minimal-cofactor case $C(x, y) = 1$ of $N^2 - (1+xy)D^2 = C(x, y)Q(x, y)$.) We call $(f, g, N, D)$ a **normalized symmetric-witness exact norm-identity pencil** over $K$ if $f$ is monic of degree $7$, $g = q^2$ with $q \in K[t]$ monic of degree $d \le 3$ and $q(0) \neq 0$ whenever $d = 3$, and $N, D \in K[x, y]$ are symmetric ($N(y,x)=N(x,y)$, $D(y,x)=D(x,y)$) with $\deg_x N = \deg_y N \le 3$ and $\deg_x D = \deg_y D \le 2$.

**Definition 1.2 (Geometric equivalence vs. Galois normal-form types).** On normalized exact norm-identity pencils $(f, q^2, N, D)$ (including their witnesses $(N, D)$), the **geometric equivalence group** $\mathcal{G}_{\mathrm{geom}}$ is generated by:
- source reflection $t \mapsto -t$ (which replaces $(f(t), q(t), N(x,y), D(x,y))$ by $(-f(-t), (-1)^d q(-t), \pm N(-x,-y), \pm D(-x,-y))$ while preserving $1 + xy$);
- base translation $f(t) \mapsto f(t) - \lambda q(t)^2$ ($\lambda \in K$), which uniquely normalizes the $t^{2d}$-coefficient of $f$ to $0$; and
- independent witness sign changes $(N, D) \mapsto (\varepsilon_1 N, \varepsilon_2 D)$ with $(\varepsilon_1, \varepsilon_2) \in \{\pm 1\}^2$, both of which preserve (1) identically.

Two geometric equivalence classes over $\overline{\mathbb{Q}}$ belong to the same **Galois orbit (normal-form type)** if they are conjugate under $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ acting on the coefficients of $(f, q, N, D)$.

Our three main theorems are as follows.

---

### Theorem 1 (Universal Pole Rigidity, Real Normalization, and Geometric Monodromy Rigidity)

**(a) Function-field pole and small-group rigidity (over $\mathbb{R}$, no polynomiality or cofactor assumption).** Let $R = f/g \in \mathbb{R}(t)$ be any real untwisted function-field degree-seven square-fibre pencil.
1. After a real Möbius transformation on the base $\mathbb{P}^1_z$, $f \in \mathbb{R}[t]$ is monic of degree $7$ and $g(t) = q(t)^2$, where $q \in \mathbb{R}[t]$ is monic of degree $\le 3$ and satisfies $q(0) \neq 0$ whenever $\deg q = 3$. In particular, all three locally $2$-adically admissible non-$q^2$ pole types $g \in \{t, t^3, t(t-a)^4\}$ ($a \in \mathbb{R}^\times$) are impossible over $\mathbb{R}$.
2. The geometric monodromy group $G = \operatorname{Gal}_{\mathrm{geo}}(f(t) - z q(t)^2) \le S_7$ is never $C_7$, $D_7$ (genus $0$ or genus $1$), $F_{21}$, or $F_{42}$.
3. Moreover, $G \neq \mathrm{PSL}(2,7)$ for every pole type except possibly $(4,2,1)$ (where $q = (t-a)^2(t-b)$ with $a \neq b$). In particular, **every real distinct-pole function-field degree-seven square-fibre pencil** (where $q$ has three distinct roots, giving cycle type $(2,2,2,1)$ at $z = \infty$) has $G = S_7$ unconditionally, and every real polynomial pencil ($q = 1$) has $G \in \{A_7, S_7\}$.

**(b) Real exact norm-identity normalization and unconditional monodromy rigidity.** Let $(f, g, N, D)$ be any **real** exact norm-identity degree-seven square-fibre pencil, normalized via (a) so that $f$ is monic of degree $7$ and $g = q^2$ with $q \in \mathbb{R}[t]$ monic of degree $d \le 3$ and $q(0) \neq 0$ if $d = 3$.
1. The witnesses $N, D \in \mathbb{R}[x, y]$ automatically satisfy $\deg_x N = \deg_y N \le 3$, $\deg_x D = \deg_y D \le 2$, and are automatically symmetric: $N(y, x) = N(x, y)$ and $D(y, x) = D(x, y)$. Up to independent witness signs $(\varepsilon_1 N, \varepsilon_2 D)$, the degree-$3$ terms of $N$ in $x$ and $y$ are uniquely given by $x^3 q(y) + y^3 q(x) - q_3 x^3 y^3$ (where $q_3 = 1$ if $d = 3$ and $q_3 = 0$ if $d < 3$). In particular, every real exact norm-identity pencil automatically lies in the normalized symmetric-witness locus of Definition 1.1.
2. Combining (a) with Theorem 2's exhaustive classification of the $(4,2,1)$ stratum, $G = \operatorname{Gal}_{\mathrm{geo}}(f - zq^2) \in \{A_7, S_7\}$ **unconditionally** across all real exact norm-identity degree-seven square-fibre pencils.

---

### Theorem 2 (Complete Non-Distinct-Pole Classification, Seven-Real-Root Dichotomy, and Paper 122 Unification)

Consider normalized symmetric-witness exact norm-identity pencils $(f, q^2, N, D)$ over $\mathbb{C}$ lying in the five non-distinct-pole strata where $q$ does not have three distinct finite roots: $\deg q = 0$, $\deg q = 1$, $\deg q = 2$, $\deg q = 3$ with a triple root, and $\deg q = 3$ with a double and a simple root.

1. **(Complete classification modulo $\mathcal{G}_{\mathrm{geom}}$ and $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$).**
   - Modulo the geometric equivalence group $\mathcal{G}_{\mathrm{geom}}$ alone (without Galois conjugation), the five non-distinct-pole normalized symmetric-witness strata over $\mathbb{C}$ consist of:
     - **exactly four faithfully parametrized $1$-parameter families**: `M5_fam` ($h \in \mathbb{C} \setminus \{\tfrac{3}{8}\}$), `M3_fam` ($h \in \mathbb{C} \setminus \{\tfrac{163}{48}\}$), `M61_fam` ($h \in \mathbb{C} \setminus \{0\}$), and `M21-Z` ($h \in \mathbb{C} \setminus \{0, -27\}$), where distinct coprime values of $h$ represent pairwise non-equivalent geometric classes; and
     - **exactly eight isolated geometric equivalence classes**, all defined over $\mathbb{R}$: `M3_sp` ($1$ class over $\mathbb{Q}$), `M61_sp` ($1$ class over $\mathbb{R}$ with pencil over $\mathbb{Q}$ and kernel over $\mathbb{Q}(\sqrt{13})$), the three real embeddings of `M7_sp` ($s^3 - s^2 - 9s + 1 = 0$), and the three real embeddings of `M21-R` ($4s^3 - 7s - 1 = 0$).
   - Modulo $\mathcal{G}_{\mathrm{geom}}$ together with $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$, the eight isolated classes group into four $0$-dimensional Galois orbits (`M7_sp`, `M3_sp`, `M61_sp`, `M21-R`), yielding **eight irreducible normal-form types** in total. Every normal-form type has arithmetic monodromy $\operatorname{Gal}_{\mathrm{arith}} = S_7$ over its pencil field; six types have $\operatorname{Gal}_{\mathrm{geo}} = S_7$, while `M3_fam` and `M21-Z` have $\operatorname{Gal}_{\mathrm{geo}} = A_7$ (with $\operatorname{disc}_t(f - z q^2) \in -3\,\square$ identically).

2. **(Unconditional real consequence and Real vs. $\mathbb{Q}$-Rational Seven-Real-Root Dichotomy).** By Theorem 1(a)(1) and Theorem 1(b)(1), every real non-distinct-pole exact norm-identity pencil automatically normalizes into the symmetric-witness locus, so Part (1) holds **unconditionally over $\mathbb{R}$** (with no symmetry assumption) upon restricting $h$ to the corresponding real coprime locus. Moreover:
   - **Over $\mathbb{R}$:** The triple-pole family `M61_fam` ($q(t) = (t - \tfrac{1}{2})^3$, pencil over $\mathbb{Q}(h)$, kernel $D \in \sqrt{5}\,\mathbb{Q}(h)[x, y]$) is the **unique** non-distinct-pole type attaining seven simple real roots on a coprime fibre. Its exact real-root cell decomposition has four rational walls $h \in \{-\tfrac{250}{7}, -\tfrac{125}{16}, 0, \tfrac{2250}{187}\}$, with maximum real root count **$7$** on the open interval $h \in (0, 2250/187)$, **$3$** on $[-125/16, 0)$, and **$5$** on $(-\infty, -125/16) \cup [2250/187, \infty)$. At $(h, z) = (6, 601/40)$, $f_6(t) - \tfrac{601}{40}q(t)^2$ has seven distinct nonzero real roots ($f_6(0) - \tfrac{601}{40}q(0)^2 = -\tfrac{441}{2560} \neq 0$) whose $21$ pairs are certified non-antipodal and satisfy $D(x_i, x_j) \neq 0$, hence $1 + x_i x_j = (N(x_i, x_j)/D(x_i, x_j))^2 > 0$. Every other real coprime member of the remaining seven normal-form types has at most $5$ real roots.
   - **Over $\mathbb{Q}$:** Requiring $f, q, N, D$ to have rational coefficients eliminates all types except `M3_fam` and `M3_sp` (every other real member requires an irrational kernel radical $\sqrt{5}$ or $\sqrt{13}$, or an irreducible cubic/sextic field). Since both `M3_fam` and `M3_sp` admit at most $5$ real roots on every real coprime fibre, **no rational exact norm-identity non-distinct-pole pencil admits a real (a fortiori rational) seven-root Diophantine fibre**.

3. **(Paper 122 boundary unification).** All four $1$-parameter non-distinct-pole families are exact codimension-$1$ boundary specializations or limits of the two-parameter distinct-pole family $(r, h_{122})$ of [1]:
   - $r = 1$ ($h_{122} = -\tfrac{2}{125}h$, $t \mapsto -t$) recovers `M61_fam`;
   - $r = \tfrac{9}{5}$ ($h_{122} = -\tfrac{108}{78125(h+27)}$, $t \mapsto -t$) recovers `M21-Z`;
   - $r \to \tfrac{4}{5}$ (with singular rescaling of $h_{122}$ and $z$, $t \mapsto -t$) recovers `M3_fam`;
   - $r \to \infty$ (with singular rescaling of $h_{122}$ and $z$, $t \mapsto t$) recovers `M5_fam`.
   Evaluating [1]'s quadratic radical $5r^2 - 4r + 4$ (homogenized $5p^2 - 4pq + 4q^2$) at $r = 1, \tfrac{9}{5}, \tfrac{4}{5}, \infty$ produces squarefree cores $5, 13, 1, 5$, matching the exact kernel fields $\mathbb{Q}(\sqrt{5}), \mathbb{Q}(\sqrt{13}), \mathbb{Q}, \mathbb{Q}(\sqrt{5})$ of all four $1$-parameter families. In contrast, all eight isolated geometric classes (`M7_sp`, `M3_sp`, `M61_sp`, `M21-R`) are detached from the family of [1].

---

### Theorem 3 (Universal Non-$\mathrm{PSL}(2,7)$ Specialization Rigidity on `M21-Z`)

Although the generic fibre of `M21-Z` ($q(t) = (t - \tfrac{3}{2})^2(t - \tfrac{1}{18})$) has $\operatorname{Gal}_{\mathrm{geo}} = A_7$ and the exact $\mathrm{PSL}(2,7)$-compatible ramification passport $((4,2,1), (2,2,1,1,1)^4)$, **no complex coprime specialization $h \in \mathbb{C} \setminus \{0, -27\}$** satisfies $\operatorname{Gal}_{\mathrm{geo}}(f_h(t) - z q(t)^2) \le \mathrm{PSL}(2,7)$. Specifically, the two Fano planes $\mathcal{F}_1, \mathcal{F}_2$ fixed by the inertia generator $\sigma_\infty$ of cycle type $(4,2,1)$ have cubic resolvent invariants $T_{\mathcal{F}_j}(z) = \sum_{\{a,b,c\} \in \mathcal{F}_j} x_a x_b x_c$ whose $z^{-1}$ and $z^{-2}$ Puiseux coefficients have $\mathbb{Q}(h)$-norms $\mathrm{norm}_1(h), \mathrm{norm}_2(h) \in \mathbb{Z}[h]$ satisfying:
1. $\mathrm{norm}_1(h) = 7 \cdot 13^8\,(h^6 - 54 h^5 - 702 h^4 + 18144 h^3 + 1884897 h^2 + 32622750 h + 344452500)$ has $0$ real roots (ruling out all $h \in \mathbb{R} \setminus \{0, -27\}$ at order $z^{-1}$ alone);
2. $\gcd_{\mathbb{Z}[h]}(\mathrm{norm}_1(h), \mathrm{norm}_2(h)) = 13^8$ (ruling out all $h \in \mathbb{C} \setminus \{0, -27\}$).

---

## 2. Universal Function-Field Pole Rigidity and Real Exact-Identity Normalization

### 2.1 Local $2$-adic valuation at $z = \infty$

Let $R(t) = f(t)/g(t) \in \mathbb{R}(t)$ be any real untwisted function-field degree-seven square-fibre pencil. If $\deg f = \deg g = 7$, replacing $z \mapsto 1/(z - \operatorname{LC}(f)/\operatorname{LC}(g))$ replaces $R$ by a base-equivalent real rational function whose numerator has degree $7$ and denominator has degree $\le 6$. Scaling $z$ makes $f \in \mathbb{R}[t]$ monic of degree $7$ with $\deg g \le 6$ and $\gcd(f, g) = 1$.

Write the pole divisor $R^*(\infty)$ on $\mathbb{P}^1_t$ as
$$R^*(\infty) = e_\infty [\infty] + e_0 [0] + \sum_{k=1}^{m} e_k [a_k], \qquad e_\infty = 7 - \deg g \ge 1,\quad e_0 \ge 0,\quad e_k \ge 1,$$
where $a_1, \dots, a_m \in \mathbb{C}^\times$ are the distinct nonzero roots of $g$, and $e_\infty + e_0 + \sum_{k=1}^m e_k = 7$. Let $u = z^{-1}$ be a local uniformizer at $z = \infty$. In the Puiseux field $\mathbb{C}((u^{1/\infty}))$, the $e_\infty$ branches of $f(t) - z g(t) = 0$ at $\infty$ have $v_u(x_P) = -1/e_\infty$, the $e_0$ branches at $0$ have $v_u(x_Q) = +1/e_0$, and the $e_k$ branches at $a_k \neq 0$ have $x_Q = a_k + c_k u^{1/e_k} + \cdots$ ($c_k \neq 0$).

By Abhyankar's lemma, every branch $E$ of the normalization $\widetilde{C}$ of $C_{\mathrm{off}}$ lying over a pair of distinct poles $(P, Q) \in R^{-1}(\infty) \times R^{-1}(\infty)$ has ramification index $\operatorname{lcm}(e_P, e_Q)$ over $z = \infty$, so $v_E(1 + xy) = \operatorname{lcm}(e_P, e_Q)\,v_u(1 + x_P x_Q)$. Since $1 + xy \in \mathbb{R}(C_{\mathrm{off}})^{\times 2}$, $v_E(1 + xy)$ must be **even** at every branch $E$.

- **Pair $(\infty, a_k)$ with $a_k \neq 0$:** Here $1 + x_P x_Q \sim a_k c_\infty u^{-1/e_\infty}$, so $v_u = -1/e_\infty$ and
  $$v_E(1 + xy) = -\frac{\operatorname{lcm}(e_\infty, e_k)}{e_\infty} = -\frac{e_k}{\gcd(e_\infty, e_k)} \equiv 0 \pmod{2} \iff v_2(e_k) > v_2(e_\infty). \tag{2}$$
  In particular, every nonzero finite pole has **even** multiplicity $e_k \in \{2, 4, 6\}$.
- **Pair $(\infty, 0)$ when $e_0 > e_\infty$:** Here $x_P x_Q \sim c_\infty c_0 u^{1/e_0 - 1/e_\infty}$ has negative $u$-valuation $1/e_0 - 1/e_\infty < 0$, so
  $$v_E(1 + xy) = \operatorname{lcm}(e_\infty, e_0)\left(\frac{1}{e_0} - \frac{1}{e_\infty}\right) = \frac{e_\infty - e_0}{\gcd(e_\infty, e_0)} \equiv 0 \pmod{2} \iff v_2(e_0) = v_2(e_\infty). \tag{3}$$

**Lemma 2.1 (Exhaustive $v_2$-admissible pole types).** *There are exactly $12$ partitions $7 = e_\infty + e_0 + \sum e_k$ satisfying (2) and (3):*
- *Nine square-denominator types ($g = q^2$ with $\deg q \le 3$):* $(e_\infty, e_0, (e_k)) \in \{(7,0,()), (5,0,(2,)), (5,2,()), (3,0,(4,)), (3,0,(2,2)), (3,2,(2,)), (1,0,(6,)), (1,0,(4,2)), (1,0,(2,2,2))\}$. *In particular, whenever $e_\infty = 1$ ($\deg q = 3$), we automatically have $e_0 = 0$, i.e. $q(0) \neq 0$.*
- *Exactly three non-$q^2$ types:* $(6, 1, ())$ ($g = t$), $(4, 3, ())$ ($g = t^3$), and $(2, 1, (4,))$ ($g = t(t - a)^4$, $a \in \mathbb{R}^\times$).

*Proof.* If $e_\infty$ is odd, then $v_2(e_\infty) = 0$, so (2) forces every $e_k$ to be even; since $7$ is odd, $e_0 = 7 - e_\infty - \sum e_k$ is also even, whence $g = q^2$. When $e_\infty = 1$, any nonzero even $e_0 \ge 2$ satisfies $e_0 > e_\infty$ and $v_2(e_0) \ge 1 \neq v_2(1)$, contradicting (3); hence $e_0 = 0$. When $e_\infty$ is even ($e_\infty \in \{2, 4, 6\}$): for $e_\infty = 6$, (2) allows no $e_k \le 1$, giving $e_0 = 1$ ($g = t$); for $e_\infty = 4$, $v_2(e_k) \ge 3$ allows no $e_k \le 3$, giving $e_0 = 3$ ($g = t^3$); for $e_\infty = 2$, $v_2(e_k) \ge 2$ forces $e_k \in \{4\}$, while $e_0 = 5 > 2$ violates (3), leaving only $e_0 = 1, (e_k) = (4)$ ($g = t(t-a)^4$, with $a \in \mathbb{R}^\times$ because the unique multiplicity-$4$ pole of a real polynomial $g$ must be real). Verified exhaustively by `verify_function_field_pole_parity()`. $\square$

### 2.2 The real projection-formula obstruction excluding all non-$q^2$ pole types

**Proposition 2.2.** *None of the three non-$q^2$ pole types $g \in \{t, t^3, t(t - a)^4\}$ ($a \in \mathbb{R}^\times$) admits a real untwisted function-field degree-seven square-fibre pencil.*

*Proof.* For each of the three types, the inertia cycle type of $R = f/g$ at $z = \infty$ is $(6, 1)$, $(4, 3)$, or $(4, 2, 1)$. None of these cycle types appears in the non-$2$-transitive subgroups $C_7$, $D_7$, or $F_{21}$ of $S_7$ [7]. Hence $G = \operatorname{Gal}_{\mathrm{geo}}(f - zg)$ is $2$-transitive on the $7$ roots, so the off-diagonal curve $C_{\mathrm{off}} : Q(x, y) = 0$ is geometrically irreducible (and reduced).

Consider the smooth rational curve $H = \{1 + xy = 0\} \subset \mathbb{P}^1_x \times \mathbb{P}^1_y$, parametrized on $H^\circ = H \setminus \{(0,\infty), (\infty, 0)\}$ by $x \mapsto (x, -1/x)$ ($x \in \mathbb{C}^\times$). We first check that $C_{\mathrm{off}} \cap H^\circ$ contains no finite poles of $R$: for $g \in \{t, t^3\}$ the only finite pole is $0 \notin \mathbb{C}^\times$, while for $g = t(t-a)^4$ with $a \in \mathbb{R}^\times$, we have $g(a) = 0$ and $g(-1/a) = -(a^2+1)^4/a^5 \neq 0$, so $Q(a, -1/a) = f(a)g(-1/a)/(a + 1/a) \neq 0$ by coprimality.

Now let $\widetilde{C} \to C_{\mathrm{off}}$ be the normalization. At every point $(x_0, -1/x_0) \in C_{\mathrm{off}} \cap H^\circ$, neither $x$ nor $y$ has a pole on $\widetilde{C}$, and $Q(x, y) = 0$ is the exact local scheme-theoretic equation of $C_{\mathrm{off}}$ in $\mathbb{A}^1_x \times \mathbb{A}^1_y$ (including at $(\pm i, \pm i)$, where $f(x)g(y)-f(y)g(x) = (x-y)Q(x,y)$). By the projection formula for the local intersection multiplicity with $H$,
$$\operatorname{ord}_{x = x_0} Q(x, -1/x) = I_{(x_0, -1/x_0)}(C_{\mathrm{off}}, H) = \sum_{p \in \widetilde{C},\, p \mapsto (x_0, -1/x_0)} v_p(1 + xy).$$
Because $1 + xy = W^2$ in $\mathbb{R}(\widetilde{C})$, every valuation $v_p(1 + xy) = 2 v_p(W)$ is even; hence $\operatorname{ord}_{x = x_0} Q(x, -1/x)$ is **even** for every $x_0 \in \mathbb{C}^\times$.

Since $Q(x, y) = Q(y, x)$ is symmetric with real coefficients, the Laurent polynomial $Q(x, -1/x) \in \mathbb{R}[x, x^{-1}]$ is invariant under $x \mapsto -1/x$ and therefore equals a real polynomial $P_w(w) \in \mathbb{R}[w]$ in $w = x - 1/x$. Under the double cover $\pi: \mathbb{C}^\times \to \mathbb{C}$, $x \mapsto w = x - 1/x$, every $w_0 \neq \pm 2i$ is unramified, so $\operatorname{ord}_{w = w_0} P_w(w) = \operatorname{ord}_{x = x_0} Q(x, -1/x)$ is even. At the two ramified values $w_0 = \pm 2i$ (lying under $x_0 = \pm i$), complex conjugation swaps $2i \leftrightarrow -2i$ while preserving $P_w \in \mathbb{R}[w]$, so $\operatorname{ord}_{w = 2i} P_w = \operatorname{ord}_{w = -2i} P_w$. Summing over all $w_0 \in \mathbb{C}$,
$$\deg_w P_w(w) = \sum_{w_0 \neq \pm 2i} \operatorname{ord}_{w = w_0} P_w(w) + 2\,\operatorname{ord}_{w = 2i} P_w(w) \equiv 0 \pmod{2}.$$
However, for a generic monic septic $f(x) = x^7 + \sum_{k=0}^6 c_k x^k$, direct symbolic expansion (certified in `verify_function_field_pole_parity()`) gives:
- $g(x) = x$: $\deg_w P_w = 5$ with leading coefficient $-1 \neq 0$;
- $g(x) = x^3$: $\deg_w P_w = 3$ with leading coefficient $-1 \neq 0$;
- $g(x) = x(x-a)^4$: $\deg_w P_w = 5$ with leading coefficient $-a^4 \neq 0$.

In all three cases $P_w \not\equiv 0$ has **odd** degree in $w$, a contradiction. Thus $g = c\,q^2$ ($c \in \mathbb{R}^\times$), and scaling $z \mapsto c^{-1}z$ makes $g = q^2$ monic, completing the proof of Theorem 1(a)(1). $\square$

### 2.3 Real exact norm-identity normalization and automatic symmetry (Theorem 1(b)(1))

Suppose now that $(f, g, N, D)$ satisfies the exact polynomial identity (1) over $\mathbb{R}$, normalized via Theorem 1(a)(1) so that $f \in \mathbb{R}[t]$ is monic of degree $7$ and $g = q^2$ with $q \in \mathbb{R}[t]$ monic of degree $d \le 3$ and $q(0) \neq 0$ whenever $d = 3$. (`verify_normalization()` also records the direct degree-$5$ obstruction at $y = 0$ ruling out $q(0) = 0$ when $d = 3$.)

1. **Bidegrees:** In $(x-y)(N^2 - (1+xy)D^2) = f(x)q(y)^2 - f(y)q(x)^2$, the right-hand side has $x$-degree $7$ and $y$-degree $7$, while $(x-y)N^2$ and $(x-y)(1+xy)D^2$ have $x$-degrees $2\deg_x N + 1$ and $2\deg_x D + 2$ of opposite parity. Hence the leading $x$-terms cannot cancel, forcing $2\deg_x N + 1 \le 7$ and $2\deg_x D + 2 \le 7$, i.e., $\deg_x N \le 3$ and $\deg_x D \le 2$ (and symmetrically $\deg_y N \le 3$, $\deg_y D \le 2$). Likewise, top total-degree cancellation between $N^2$ and $xy D^2$ is impossible because $xy$ is not a square in $\mathbb{C}[x, y]$ (`verify_theorems_ab()`). Matching the $x^7$ and $y^7$ terms gives $(x^3\text{-coeff of }N)^2 = q(y)^2$ and $(y^3\text{-coeff of }N)^2 = q(x)^2$, so up to sign of $N$ the terms of degree $3$ in $x$ or $y$ are $x^3 q(y) + y^3 q(x) - q_3 x^3 y^3$ (where $q_3 = 1$ if $d = 3$ and $q_3 = 0$ if $d < 3$).
2. **Automatic symmetry over $\mathbb{R}$:** By Theorem 1(a)(2) (proved independently of polynomiality in Section 3 below), $G = \operatorname{Gal}_{\mathrm{geo}}(f - zq^2) \notin \{C_7, D_7, F_{21}\}$, so $G$ is $2$-transitive and $Q(x, y) = (f(x)q(y)^2 - f(y)q(x)^2)/(x-y)$ is irreducible in $\mathbb{C}[x, y]$ of $x$-degree $6$. Since $N^2 - (1+xy)D^2 = Q(x, y)$ is irreducible, neither $N$ nor $D$ vanishes identically and $\gcd(N, D) = 1$. On the irreducible curve $C_{\mathrm{off}} : Q(x, y) = 0$, $(N(x,y)/D(x,y))^2 = 1 + xy = (N(y,x)/D(y,x))^2$, so there exists $\varepsilon \in \{\pm 1\}$ with
   $$N(y, x)D(x, y) - \varepsilon N(x, y)D(y, x) \equiv 0 \pmod{Q(x, y)}.$$
   Since the left-hand side has $x$-degree at most $\deg_x N + \deg_x D \le 3 + 2 = 5 < 6 = \deg_x Q$, it vanishes identically in $\mathbb{R}[x, y]$. By $\gcd(N, D) = 1$, it follows that $N(y, x) = \sigma_N N(x, y)$ and $D(y, x) = \sigma_D D(x, y)$ for signs $\sigma_N, \sigma_D \in \{\pm 1\}$.
   - Restricting to the diagonal $y = x$ gives $N(x, x)^2 - (1+x^2)D(x, x)^2 = Q(x, x) = f'(x)q(x)^2 - 2f(x)q(x)q'(x)$, whose leading term is $(7 - 2d)x^{6+2d}$ with $7 - 2d \in \{1, 3, 5, 7\} > 0$. Over $\mathbb{R}$, if $\sigma_N = -1$, then $N(x, x) \equiv 0$, forcing $Q(x, x) = -(1+x^2)D(x, x)^2 \le 0$ for all $x \in \mathbb{R}$, contradicting the positive leading term; hence $\sigma_N = +1$.
   - If $\sigma_D = -1$, then $D(x, x) \equiv 0$, forcing $Q(x, x) = N(x, x)^2$ to be a square in $\mathbb{R}[x]$. Whenever $d = \deg q \ge 1$, every root $a$ of $q$ (of multiplicity $e \in \{1, 2, 3\}$) satisfies $v_{x-a}(Q(x, x)) = 2e - 1$, which is **odd** (`verify_theorems_ab()`), contradicting $Q(x, x) = N(x, x)^2$. When $d = 0$ ($q = 1$), the top homogeneous part of degree $6$ has symmetric $N_{\mathrm{top}} = x^3 + y^3 + a xy(x+y)$ and antisymmetric $D_{\mathrm{top}} = b(x^2 - y^2)$ satisfying $N_{\mathrm{top}}^2 - xy D_{\mathrm{top}}^2 = \sum_{i=0}^6 x^{6-i} y^i$; `verify_normalization()` certifies that the coefficient ideal has unit Gröbner basis `[1]` (independently excluded over $\mathbb{R}$ by the reciprocal-root conjugation vs. swap sign obstruction in `verify_theorems_ab()`). Thus $\sigma_D = +1$ as well: over $\mathbb{R}$, both $N$ and $D$ are automatically symmetric.

*(Note: the exclusion of $\sigma_N = -1$ above relies essentially on the real-coefficient sign inequality $-(1+x^2)D(x,x)^2 \le 0$; accordingly, our complex classification in Theorem 2(1) is stated explicitly within the normalized symmetric-witness locus, while over $\mathbb{R}$ Theorem 1(b)(1) removes the symmetry hypothesis unconditionally.)*

---

## 3. Exclusion of Proper Transitive Subgroups ($C_7, D_7, F_{21}, F_{42}$ and Non-$(4,2,1)$ $\mathrm{PSL}(2,7)$)

Up to conjugacy, the transitive subgroups of $S_7$ are [7]:
$$C_7 \;(7), \quad D_7 \;(14), \quad F_{21} \;(21), \quad F_{42} = \mathrm{AGL}_1(\mathbb{F}_7) \;(42), \quad \mathrm{PSL}(2,7) \;(168), \quad A_7 \;(2520), \quad S_7 \;(5040).$$
By Riemann–Hurwitz for a genus-$0$ degree-$7$ cover $R: \mathbb{P}^1_t \to \mathbb{P}^1_z$, the sum of ramification indices satisfies $\sum_{z_0} (7 - c(z_0)) = 12$, where $c(z_0)$ is the number of cycles of the inertia generator at $z_0$ [6]. Exhaustive enumeration over all generating tuples in each affine subgroup (`verify_small_groups()`) yields the complete list of genus-$0$ passports:
- $C_7$: $((7), (7))$;
- $D_7$: $((7), (2,2,2,1), (2,2,2,1))$ (Galois closure genus $0$) and $((2,2,2,1)^4)$ (Galois closure genus $1$);
- $F_{21}$: $((3,3,1), (3,3,1), (3,3,1))$;
- $F_{42}$: $((6,1), (3,3,1), (2,2,2,1))$.

We rule out each group in full function-field generality ($1 + x_i x_j \in \mathbb{C}(C_{\mathrm{Gal}})^{\times 2}$, no polynomiality of $N, D$ required):

1. **$C_7$ (excluded over $\mathbb{C}$):** With Galois closure $\mathbb{P}^1_v$ and $\sigma(v) = \zeta_7 v$, the coordinate $x(v) = (av + b)/(cv + d)$ must satisfy $1 + x(v) x(\zeta_7^k v) \in \mathbb{C}(v)^{\times 2}$ for $k = 1, 2, 3$. After normalizing poles (either linear $x = av + b$, giving quadratic $1 + (av+b)(a\zeta_7^k v + b)$ of discriminant $a^2 \zeta_7^k (b^2(\zeta_7^k + \zeta_7^{-k} - 2) - 4)$, or fractional linear reduced to the palindromic quartics of $D_7$ below), the square condition requires vanishing of the discriminant for all three distinct traces $\zeta_7^k + \zeta_7^{-k} - 2$ ($k = 1, 2, 3$), impossible since a nonzero linear function of the trace has at most one root.

2. **$D_7$, genus $0$ (excluded over $\mathbb{C}$):** A genus-$0$ dihedral cover $R: \mathbb{P}^1_t \to \mathbb{P}^1_z$ lifts to the Galois closure $\mathbb{P}^1_v$ with $t = v + v^{-1}$ and $x(v) = \mu(v + v^{-1})$ for $\mu \in \mathrm{PGL}_2(\mathbb{C})$. After normalizing the pole position, either $x = a(v + v^{-1}) + b$ (Case 1) or $x = a + c/(v + v^{-1} - 2) = a + cv/(v-1)^2$ (Case 2, up to replacing $v$ by a Möbius-normalized coordinate with $s = \zeta_7^{k/2}$). Clearing denominators in $1 + x(v/s)\,x(sv)$ produces a palindromic quartic $L v^4 + M v^3 + K v^2 + M v + L$ in $v$ (`case1`, `case2` in `verify_small_groups()`), which is a square in $\mathbb{C}[v]$ only if either its reduced quadratic $L w^2 + M w + (K - 2L)$ has discriminant $0$ (same-sign factor) or $K + 2L = 0$ with $M = 0$ (opposite-sign factor). Setting $\lambda_k = (s - s^{-1})^2 = (\zeta_7^{k/2} - \zeta_7^{-k/2})^2$ (three distinct values for $k = 1, 2, 3$):
   - In Case 1, the discriminant is $-a^2 s^4 ((4a^2 - b^2)\lambda_k + 4)$ and the opposite-sign obstruction at $b = 0$ is $a^2(\lambda_k + 4) + 1$;
   - In Case 2, the discriminant is $-c s^4 ((4a(a^2+1) - c a^2)\lambda_k + 4c)$ and the opposite-sign obstruction at $c = 2(a^2+1)/a$ is $(a^2+1)(\lambda_k + 4 + 4/a^2)$.
   In every case, at most two values of $\lambda_k$ can vanish (one from each branch), never all three.

3. **$D_7$, genus $1$ (excluded over $\mathbb{C}$):** Here the Galois closure is an elliptic curve $E/\mathbb{C}$ in Weierstrass form $y^2 = x^3 + A x + B$, the involution is $[-1]$, $t = x(P)$ is a degree-$2$ map $E \to \mathbb{P}^1$, and the $C_7$-action is translation by a $7$-torsion point $S \in E[7] \setminus \{\mathcal{O}\}$. We explicitly credit **[2, Lemma 2]**, which proved in characteristic $0$ that for any degree-$2$ elliptic function $f: E \to \mathbb{P}^1$, at most two pairs $\{\pm S\}$ of finite odd order $> 3$ allow $1 + f(P)f(P+S)$ to have an even divisor (covering even arbitrary base twists $d(z)$). For untwisted squares $1 + (ax(P)+b)(ax(P+S)+b) = W(P)^2$, we also record a direct $4$-line Riemann–Roch elimination (`verify_elliptic()`): the pole divisor of $W$ is $\mathcal{O} + (-S)$, so $W(P) = r + s\,\frac{y - y_1}{x - x_1}$ where $S = (x_1, y_1)$; equating odd and even $y$-parts yields $s^2 = a(a x_1 + b)$, $r s = -a^2 y_1$, $r^2 = 1 + b^2 + a^2(A + x_1^2) - a b x_1$, and eliminating $r, s$ leaves the single linear equation in $x_1$,
   $$a x_1 + A a^2 b - B a^3 + b^3 + b = 0,$$
   incompatible with the three distinct abscissas $x(S), x(2S), x(3S)$ of a $7$-torsion subgroup.

4. **$F_{21}$ (excluded over $\mathbb{C}$):** Every element of $F_{21}$ in its unique genus-$0$ passport $((3,3,1)^3)$ has cycle type $(3,3,1)$, which does not occur among the nine $q^2$-pole types of Lemma 2.1 (nor among the three excluded non-$q^2$ types).

5. **$F_{42}$ (excluded over $\mathbb{R}$ by two independent proofs):**
   - *Branch Cycle Lemma [6, 8]:* As verified in `verify_small_groups()`, the normalizer of $F_{42}$ in $S_7$ is $F_{42}$ itself (order $42$), and a $6$-cycle $g_6 \in F_{42}$ is not conjugate to $g_6^{-1}$ in $F_{42}$ (their images in the abelian quotient $F_{42}/C_7 \cong \mathbb{F}_7^\times$ are distinct primitive roots of unity). Because the unique genus-$0$ passport $((6,1), (3,3,1), (2,2,2,1))$ has a unique branch point of cycle type $(6,1)$, that branch point must be fixed by complex conjugation for any cover defined over $\mathbb{R}$; hence complex conjugation would conjugate $g_6$ to $g_6^{-1}$ inside $N_{S_7}(F_{42}) = F_{42}$, impossible.
   - *Explicit Belyi cross-ratio:* Setting the $(6,1)$, $(3,3,1)$, and $(2,2,2,1)$ branch points to $\infty, 0, j$, any $F_{42}$ cover takes the form $f(t)/t^6$ with $f(t) = (t-1)(t^2 + a t + b)^3$ and $f(t) - j t^6 = (t - r) h(t)^2$, where $h(t) = (t f'(t) - 6 f(t))/(t^2 + at + b)^2$ has degree $3$. Saturation by $b \neq 0$ (`verify_belyi()`) yields the unique cross-ratio quadratic
     $$r^2 - \frac{9}{4} r + \frac{27}{16} = 0 \implies r = \frac{9 \pm 3\sqrt{-3}}{8} \notin \mathbb{R},$$
     confirming that no real degree-$7$ genus-$0$ $F_{42}$ cover exists.

6. **$\mathrm{PSL}(2,7)$ outside the $(4,2,1)$ pole stratum (excluded over $\mathbb{R}$):** The nontrivial cycle types in $\mathrm{PSL}(2,7) \subset A_7$ are $(2,2,1,1,1)$, $(3,3,1)$, $(4,2,1)$, and $(7)$ [7]. Comparing with the nine $q^2$-pole types of Lemma 2.1, the seven strata $(5,2)$, $(3,4)$, $(3,2,2)$, $(6,1)$, and $(2,2,2,1)$ (distinct poles) cannot occur in $\mathrm{PSL}(2,7)$—and $(2,2,2,1)$ is an odd permutation, forcing $G = S_7$ unconditionally on every real distinct-pole square-fibre pencil. For the remaining polynomial stratum $(7)$, `verify_function_field_pole_parity()` certifies that $N_{S_7}(\mathrm{PSL}(2,7)) = \mathrm{PSL}(2,7)$ has order $168$ and that $7$-cycles $g_7 \in \mathrm{PSL}(2,7)$ are not conjugate to $g_7^{-1}$ in $\mathrm{PSL}(2,7)$. Since Riemann–Hurwitz forbids a second $(7)$-branch point in a non-cyclic genus-$0$ cover ($6 + 6 = 12$ leaves only $C_7$), any $(7)$-branched genus-$0$ $\mathrm{PSL}(2,7)$ cover has a unique $(7)$-branch point and is therefore non-real by the Branch Cycle Lemma [6, 8].

This completes the proof of Theorem 1(a).

---

## 4. Complete Classification of the Five Non-Distinct-Pole Strata (Theorem 2)

We now classify all normalized symmetric-witness exact norm-identity pencils $(f, q^2, N, D)$ over $\mathbb{C}$ (and hence unconditionally all real exact norm-identity pencils by Theorem 1(b)(1)) in the five non-distinct-pole strata ($\deg q \le 2$, or $\deg q = 3$ with $\operatorname{disc}(q) = 0$).

### 4.1 Normal-form coefficient notation and spectral-branch dictionary

To make the elimination certificates in `verify_all.py` directly auditable from the text, we record our coefficient conventions and branch labels before proceeding stratum by stratum:

- **Symmetric witness coefficients (`theorem_c_system`):** For monic $q(t)$ of degree $d \in \{0, 1, 2, 3\}$, we write
  $$N(x, y) = x^3 q(y) + y^3 q(x) - q_3 x^3 y^3 + \sum_{\substack{0 \le j \le i \le 2 \\ i + j \le d + 3}} n_{ij} m_{ij}(x, y), \qquad D(x, y) = \sum_{\substack{0 \le j \le i \le 2 \\ i + j \le d + 2}} d_{ij} m_{ij}(x, y),$$
  where $q_3 = [t^3]q$, $m_{ii}(x, y) = x^i y^i$, and $m_{ij}(x, y) = x^i y^j + x^j y^i$ for $i > j$.
- **Translation gauge and reduced defect equations (`eq[k]`):** Setting $f(t)$ to be the unique monic septic whose $t^{2d}$-coefficient is $0$ (fixing base translation $f \mapsto f - \lambda q^2$) and matching the antisymmetric defect $(x-y)(N^2 - (1+xy)D^2) - (f(x)q(y)^2 - f(y)q(x)^2)$ gives coefficient equations ordered by descending total degree $i + j$ (with $i > j$). Applying constant-pivot linear elimination (`_eliminate_linear()`) eliminates uniquely determined linear variables without altering the solution locus; in §4.2, `eq[0], eq[1], ...` denote the resulting ordered reduced equations in the corresponding verifier function.
- **Resultant sign convention:** Throughout this manuscript we use the standard mathematical resultant $\operatorname{Res}_t(q, f) = \prod_{q(\alpha)=0} f(\alpha)$ for monic $q(t)$ (e.g., $\operatorname{Res}_t((t-\tfrac{1}{2})^3, f_h) = f_h(\tfrac{1}{2})^3 = +\tfrac{125 h^6}{32768}$). *(Note: `sympy.resultant(q, f, t)` in `verification_report.json` carries a $(-1)^{\deg q \cdot \deg f}$ sign relative to $\prod f(\alpha)$ whenever $\deg q \in \{1, 3\}$ is odd; this sign convention does not affect any coprimality locus.)*
- **Spectral-branch dictionary for $\deg q = 3$:**
  - *Triple pole $q(t) = (t-a)^3$ ($a \neq 0$, chart $u = t - a$, $s^2 = a^2 + 1$, $w^2 = s^2 + av$):*
    - **`isotropic`:** $a^2 + 1 = 0$ ($s = 0$).
    - **`split_k`** ($k \in \{0, 1, 2\}$, up to sign of $s$): factorization of the pole column $N(0, v) + w D(0, v) = c_0 (w - s)^{5-k}(w + s)^k$ in $\mathbb{C}[w]$.
  - *Double and simple pole $q(t) = (t-a)^2(t-b)$ ($a \neq b, ab \neq 0$, chart $u = (t-a)/(b-a)$, $r^2 = 1 + ab$, $s^2 = (1+a^2)/(1+ab)$, $t^2 = (1+b^2)/(1+ab)$):*
    - **`r=0` / `s=0`:** ramified boundaries $1 + ab = 0$ and $1 + a^2 = 0$.
    - **`Z1` / `Z2` (zero cross-edge kernel $N(a, b) = D(a, b) = 0$):** simple-pole column $N(1, v) + w D(1, v)$ proportional to $(w - t)(w - 1)^3(w + 1)$ (`Z1`, order-$1$ vanishing of $w^2 - 1$) or $(w - t)(w^2 - 1)^2$ (`Z2`, order-$2$ vanishing of $w^2 - 1$); each splits into **`pure`** (double-pole column $(w-s)^3(w^2-1)$) vs. **`mixed`** (double-pole column $(w-s)^2(w+s)(w^2-1)$).
    - **`pure-regular` / `mixed-regular` (nonzero cross-edge kernel):** non-vanishing $(N, D)$ at $(a, b)$, with double-pole column $(z - s)^3(z - 1)^2$ (`pure-regular`) vs. $(z - s)^2(z + s)(z - 1)^2$ (`mixed-regular`).

### 4.2 Stratum-by-stratum elimination

1. **Stratum $\deg q = 0$ ($q = 1$, pole type $(7)$):** In `seven_pencil()`, `eq[0]` solves $d_{11}$ rationally in terms of $d_{20} \neq 0$, and `eq[1]` factors as $-(d_{20}-1)(d_{20}+1)(d_{20}^3 - d_{20}^2 - 9 d_{20} + 1)(d_{20}^3 + d_{20}^2 - 9 d_{20} - 1)/(64 d_{20}^2)$. Both $d_{20} = \pm 1$ yield contradictions (`eq[4] = -1`), and source reflection $t \mapsto -t$ sends $d_{20} \mapsto -d_{20}$, identifying the two cubic factors. Fixing $s = d_{20}$ to satisfy $s^3 - s^2 - 9s + 1 = 0$, the remaining equations solve linearly for $(n_{20}, n_{10}, d_{00}, n_{00})$ and leave $d_{10}^2 = 338/(s + 11)$, which is an exact square in $K = \mathbb{Q}(s)$ (`field_square_root()`). Since $s^3 - s^2 - 9s + 1 = 0$ has three distinct real roots ($s \approx -2.60388, 0.10992, 3.49396$) giving strictly positive distinct coefficients $[t^6]f \approx 5.726, 18.592, 3.682$ (negated by $t \mapsto -t$), this yields **three pairwise non-equivalent real geometric classes** forming **one Galois orbit `M7_sp`**.

2. **Stratum $\deg q = 1$ ($q = t - a$, pole type $(5,2)$):** The top total-degree system (`_c_top()[5]`) forces $d_{21}^4 - 6 d_{21}^2 + 5 = 0$, i.e. $d_{21} \in \{1, \sqrt{5}\}$ up to witness sign, and divisibility at the pole gives $a(d_{20} + a d_{21})^2 = 0$. Testing all four pairs $(a = 0 \text{ or } a \neq 0,\; d_{21} \in \{1, \sqrt{5}\})$ via Gröbner saturation by coprimality $f(a) \neq 0$ (`verify_five()`) eliminates three cases identically and forces $a^2 = \tfrac{1}{4}$, $d_{21} = \sqrt{5}$. Fixing $a = +\tfrac{1}{2}$ (breaking $t \mapsto -t$) yields a **unique faithfully parametrized $1$-parameter family `M5_fam`**:
   $$q(t) = t - \frac{1}{2}, \qquad f(t) = t^7 + 4 t^6 + \frac{3}{2} t^5 - \left(10h + \frac{15}{4}\right)t^4 - \frac{15}{16} t^3 + \left(5h^2 + \frac{5}{4}h + \frac{125}{64}\right)t - \frac{15}{8}h - \frac{25}{64},$$
   with $\operatorname{Res}_t(q, f) = f(\tfrac{1}{2}) = 5(8h - 3)^2/128$ (coprime for $h \neq \tfrac{3}{8}$), kernel $D \in \sqrt{5}\,\mathbb{Q}(h)[x, y]$, and injective normalized coefficient $[t^4]f = -5(8h+3)/4$.

3. **Stratum $\deg q = 2$ ($q = t^2 + bt + c$, pole types $(3,4)$ and $(3,2,2)$):**
   - *Double zero ($q = t^2$):* Excluded in `verify_three()` because both linear factors of `eq[2]` divide $f(0)$.
   - *Double nonzero ($q = (t-a)^2$, $a \neq 0$):* In `double_three()`, `eq[1] + a*eq[0] = a^2(2a + d_{21})^4/4 = 0` forces $d_{21} = -2a$, after which $f(a) = a(2a^3 - a d_{11} - d_{10})^2$ and the $2 \times 2$ linear system in $(d_{00}, n_{00})$ has determinant $-4a^2(6a + n_{22})(2a^3 + d_{10})$. On the invertible branch `eq[2]` reduces to $f(a)/a^3 = 0$, contradicting coprimality; both singular determinant branches ($d_{10} = -2a^3$ and $n_{22} = -6a$) likewise yield contradictions.
   - *Distinct nonzero ($q = t^2 + bt + c$, $c \neq 0$, $b^2 \neq 4c$):* In `distinct_three()`, passing to centered coordinates where $q(t) = t^2 - 1$ transforms $1 + xy$ to $xy + B(x+y) + C$ with $C - B^2 = 1/\delta^2 \neq 0$. At each pole $x = \varepsilon \in \{\pm 1\}$, the leading norm column satisfies $N_y/D_y = B + \varepsilon$, and spectral factorization of $N(\varepsilon, y) - w D(\varepsilon, y)$ ($w^2 = (B+\varepsilon)y + C + B\varepsilon$) forces either $(B \pm 1)^2 = C + 1 \pm 2B \implies C = B^2$ (if the cross kernel vanishes) or $(B \pm 1 - 2r)^2 = C + 1 \pm 2B$ with the same symmetric ratio $r = N(1, -1)/D(1, -1)$ at both poles; subtracting gives $-8r = 0$, again forcing $C = B^2$, contradicting $C - B^2 \neq 0$.
   - *Simple zero ($q = t(t-a)$, $a \neq 0$):* After excluding $d_{20} = 0$ (`simple_zero_0` in `verify_three()`), the diagonal constraint at $x = y = 0$ gives $n_{00} = \pm d_{00}$. Saturation by $f(0)f(a) \neq 0$ (`simple_three()`, fixing $a > 0$ via $t \mapsto -t$) yields **exactly two $\mathbb{Q}$-rational normal-form types**:
     - Positive branch ($n_{00} = +d_{00}$): the faithfully parametrized $1$-parameter family **`M3_fam`** at $a = \tfrac{3}{4}$, $q(t) = t(t - \tfrac{3}{4})$, $\operatorname{Res}_t(q, f) = f(0)f(\tfrac{3}{4}) = 9(48h - 163)^2/65536$ (coprime for $h \neq \tfrac{163}{48}$), with $N, D \in \mathbb{Q}(h)[x, y]$ and injective normalized coefficient $[t^5]f = -(4h - 7)/2$;
     - Negative branch ($n_{00} = -d_{00}$): the single isolated $\mathbb{Q}$-rational geometric class **`M3_sp`** at $a = \tfrac{15}{8}$, $q(t) = t(t - \tfrac{15}{8})$, $\operatorname{Res}_t(q, f) = f(0)f(\tfrac{15}{8}) = -3^2 5^6 / 2^{20}$, with $N, D \in \mathbb{Q}[x, y]$.

4. **Stratum $\deg q = 3$, triple pole ($q = (t-a)^3$, $a \neq 0$, pole type $(6,1)$):** In `verify_triple_poles()`, translating to $u = t - a$ turns $1 + xy$ into $s^2 + a(u+v) + uv$ ($s^2 = a^2 + 1$). The `isotropic` branch ($s = 0$) gives the unit ideal under $f(a) \neq 0$, and `split_0` ($k = 0$) is eliminated identically after linear pivots. Fixing $a > 0$ via $t \mapsto -t$:
   - `split_1` ($k = 1$) yields the single isolated geometric class **`M61_sp`** at $a = \tfrac{2}{3}$, $q(t) = (t - \tfrac{2}{3})^3$, $f(\tfrac{2}{3}) = 13^7/(2^3 3^{11})$, $\operatorname{Res}_t(q, f) = f(\tfrac{2}{3})^3 = 13^{21}/(2^9 3^{33})$, with pencil over $\mathbb{Q}$ and kernel $D \in \sqrt{13}\,\mathbb{Q}[x, y]$;
   - `split_2` ($k = 2$) yields the faithfully parametrized $1$-parameter family **`M61_fam`** at $a = \tfrac{1}{2}$:
     $$q(t) = \left(t - \frac{1}{2}\right)^3, \qquad f_h\bigl(\tfrac{1}{2}\bigr) = \frac{5}{32} h^2, \qquad \operatorname{Res}_t(q, f_h) = f_h\bigl(\tfrac{1}{2}\bigr)^3 = \frac{125}{32768} h^6,$$
     with coprime locus $h \neq 0$, kernel $D \in \sqrt{5}\,\mathbb{Q}(h)[x, y]$, injective normalized coefficient $[t^0]f_h = -(h - 7)/16$, and explicit monic septic
     $$f_h(t) = t^7 + \left(\frac{16}{125}h^2 + 2h + \frac{27}{2}\right)t^5 - \left(\frac{72}{125}h^2 + \frac{15}{2}h + \frac{45}{2}\right)t^4 + \left(\frac{59}{125}h^2 + \frac{5}{2}h + \frac{145}{16}\right)t^3 + \left(\frac{99}{250}h^2 + \frac{15}{8}h + \frac{21}{8}\right)t^2 + \left(\frac{121}{2000}h^2 - \frac{5}{8}h - \frac{5}{2}\right)t - \frac{1}{16}h + \frac{7}{16}.$$

5. **Stratum $\deg q = 3$, double and simple pole ($q = (t-a)^2(t-b)$, $a \neq b$, $ab \neq 0$, pole type $(4,2,1)$):** Moving to $u = (t-a)/(b-a)$ transforms $1 + xy$ to $r^2 Q(u, v)$ with $r^2 = 1 + ab$ and $Q(u, v) = s^2 + (1-s^2)(u+v) + (s^2+t^2-2)uv$.
   - The `r=0` boundary ($1 + ab = 0$) is excluded over $\mathbb{C}$ by local Puiseux valuation at $z = \infty$ (for branches $x_a = a + c_a u^{1/4} + \cdots$ and $x_b = b + c_b u^{1/2} + \cdots$, $1 + x_a x_b \sim b c_a u^{1/4}$ has odd valuation $v_E(1+xy) = \operatorname{lcm}(4,2)\cdot\tfrac{1}{4} = 1$; see also `m21_ramified_certificate()`), and the `s=0` boundary ($1 + a^2 = 0$) is excluded over $\mathbb{C}$ by degree-$3$ jet saturation (`m21_ramified_certificate()`).
   - On the zero-cross-edge locus (`verify_m21_zero_edge()`), first-jet matching eliminates `Z1` (both `pure` and `mixed`) and `mixed-Z2`, fixes $t = (3s^2 + 1)/(s(s^2 + 3))$ on `pure-Z2`, and forces $(s^2 - 3)(s^2 + 1) = 0$. Since $s^2 = -1$ gives a degenerate coordinate determinant, $s = \sqrt{3}, t = 5\sqrt{3}/9$ (fixing $a > 0$ via $t \mapsto -t$) yields the faithfully parametrized $1$-parameter family **`M21-Z`** at $a = \tfrac{3}{2}, b = \tfrac{1}{18}$, $q(t) = (t - \tfrac{3}{2})^2(t - \tfrac{1}{18})$, $\operatorname{Res}_t(q, f_h) = f_h(\tfrac{3}{2})^2 f_h(\tfrac{1}{18}) = 13^{21} h^2 / (2^9 3^{12} (h + 27)^6)$ (coprime for $h \notin \{0, -27\}$), kernel $D \in \sqrt{13}\,\mathbb{Q}(h)[x, y]$, and injective normalized constant term $[t^0]f_{\mathrm{norm}} = (25h - 339)/(16(h + 27))$.
   - On the nonzero-cross-edge locus (`verify_m21_regular()`), `pure-regular` yields only $s = -\tfrac{1}{2}$ (eliminated by residual saturation), while the `mixed-regular` resultant $2s^5(s-1)^2(3s+1)(4s^3 - 7s - 1)$ eliminates $s = -\tfrac{1}{3}$ and leaves the cubic field $\mathbb{Q}(s)$ ($4s^3 - 7s - 1 = 0$), with degree-$6$ kernel field $\mathbb{Q}(s)(\sqrt{-96s^2 + 14s + 167})$ (norm $164$, non-square in $\mathbb{Q}(s)$). Because $4s^3 - 7s - 1 = 0$ has three distinct real roots ($s \approx -1.24464, -0.14458, 1.38923$) whose double-pole locations $a = -s^2 - s/2 + 3/2 \approx 0.57318, 1.55139, -1.12457$ have pairwise distinct absolute values (hence are never identified by $t \mapsto -t$), this yields **three pairwise non-equivalent real geometric classes** forming **one Galois orbit `M21-R`**.

### 4.3 Master summary of all eight normal-form types

| Normal-Form Type | Dim / $\mathcal{G}_{\mathrm{geom}}$-Classes | $q(t)$ | Pencil Field | Kernel Field | Ramification Passport ($\infty$; finite) | $\operatorname{Gal}_{\mathrm{geo}} / \operatorname{Gal}_{\mathrm{arith}}$ | Max Real Roots |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **`M7_sp`** | $0$ / $3$ real classes | $1$ | $\mathbb{Q}(s)$, $s^3-s^2-9s+1=0$ | $\mathbb{Q}(s)$ (deg $3$) | $(7)$; $(2,1^5), (2^2,1^3), (2^3,1)$ | $S_7 / S_7$ | $5$ (`[5, 5, 3]`) |
| **`M5_fam`** | $1$ / faithful ($h \neq \tfrac{3}{8}$) | $t - \tfrac{1}{2}$ | $\mathbb{Q}(h)$ | $\mathbb{Q}(\sqrt{5})(h)$ | $(5,2)$; $(2,1^5), 3 \times (2^2,1^3)$ | $S_7 / S_7$ | $5$ (cells $\in \{3, 5\}$) |
| **`M3_fam`** | $1$ / faithful ($h \neq \tfrac{163}{48}$) | $t(t - \tfrac{3}{4})$ | $\mathbb{Q}(h)$ | $\mathbb{Q}(h)$ | $(3,2,2)$; $4 \times (2^2,1^3)$ | $A_7 / S_7$ | $5$ ($\operatorname{disc} \in -3\square$) |
| **`M3_sp`** | $0$ / $1$ class ($\mathbb{Q}$) | $t(t - \tfrac{15}{8})$ | $\mathbb{Q}$ | $\mathbb{Q}$ | $(3,2,2)$; $(2^2,1^3), 2 \times (2^3,1)$ | $S_7 / S_7$ | $5$ (`[3, 5, 1, 3]`) |
| **`M61_fam`** | $1$ / faithful ($h \neq 0$) | $(t - \tfrac{1}{2})^3$ | $\mathbb{Q}(h)$ | $\mathbb{Q}(\sqrt{5})(h)$ | $(6,1)$; $(2,1^5), 3 \times (2^2,1^3)$ | $S_7 / S_7$ | **$7$** on $(0, \tfrac{2250}{187})$ |
| **`M61_sp`** | $0$ / $1$ real class | $(t - \tfrac{2}{3})^3$ | $\mathbb{Q}$ | $\mathbb{Q}(\sqrt{13})$ | $(6,1)$; $(2,1^5), 2 \times (2^3,1)$ | $S_7 / S_7$ | $5$ (`[1, 3, 5, 3]`) |
| **`M21-Z`** | $1$ / faithful ($h \notin \{0,-27\}$) | $(t - \tfrac{3}{2})^2(t - \tfrac{1}{18})$ | $\mathbb{Q}(h)$ | $\mathbb{Q}(\sqrt{13})(h)$ | $(4,2,1)$; $4 \times (2^2,1^3)$ | $A_7 / S_7$ | $5$ ($\operatorname{disc} \in -3\square$) |
| **`M21-R`** | $0$ / $3$ real classes | cubic over $\mathbb{Q}(s)$ | $\mathbb{Q}(s)$, $4s^3-7s-1=0$ | deg $6$ ($r^2 = -96s^2+14s+167$) | $(4,2,1)$; $(2^2,1^3), 2 \times (2^3,1)$ | $S_7 / S_7$ | $5$ (`[3, 5, 5]`) |

For every normal-form type, $\operatorname{Gal}_{\mathrm{arith}} = S_7$ is certified by explicit good-reduction Frobenius cycles (producing an odd permutation together with a $2$-, $3$-, or $5$-cycle forcing $A_7$ or $S_7$ by Jordan's theorem [7, 8]), while $\operatorname{Gal}_{\mathrm{geo}}$ is $S_7$ for the six types containing odd inertia and $A_7$ for `M3_fam` and `M21-Z` (whose discriminants are exact $-3$ times squares in $\mathbb{Q}(h, z)$, placing geometric monodromy in $A_7$, while $5$-cycle Frobenius witnesses at $p = 7$ exclude $\mathrm{PSL}(2,7)$ since $5 \nmid 168$). Since `M21-Z` and `M21-R` exhaust the entire real $(4,2,1)$ exact norm-identity stratum and neither has $\operatorname{Gal}_{\mathrm{geo}} = \mathrm{PSL}(2,7)$, this completes the proof of Theorem 1(b)(2).

### 4.4 Exact real-root analysis and the Seven-Real-Root Dichotomy

For each real member, the real root count $N_{\mathbb{R}}(z)$ of $f(t) - z q(t)^2 = 0$ is locally constant away from the real roots of $\operatorname{disc}_t(f - z q^2)$:
- **`M3_fam` and `M21-Z`:** Because $\operatorname{disc}_t(f - z q^2) = -3\,S(h, z)^2 < 0$ on every unramified real fibre, the number of complex conjugate root pairs $s$ satisfies $(-1)^s = \operatorname{sgn}(\operatorname{disc}) = -1$, so $s \in \{1, 3\}$ and $N_{\mathbb{R}} = 7 - 2s \le 5$ unconditionally (with $5$ attained at $h = 1$ in both families).
- **`M7_sp`, `M3_sp`, `M61_sp`, `M21-R`:** Exact Sturm root counts on every open interval between isolating intervals of the real critical values across all eight isolated real geometric classes certify global maxima `[5, 5, 3]` (for the three classes of `M7_sp`), `5` (`M3_sp`), `5` (`M61_sp`), and `[3, 5, 5]` (for the three classes of `M21-R`).
- **`M5_fam`:** The discriminant factors as $\text{const}\cdot(8h-3)^2 L(h, z) C(h, z)^2$ where $L$ is linear and $C$ is cubic in $z$. The exact rational walls of $\operatorname{disc}_z(C)\operatorname{Res}_z(L, C)$ are $h \in \{-\tfrac{419}{216}, -\tfrac{1}{8}, \tfrac{267}{1000}, \tfrac{3}{8}, \tfrac{39}{8}\}$. Exact Sturm cell audits (`five_audit()`) show maximum real root count **$5$** on $(-1/8, 3/8) \cup (3/8, 39/8)$ (including $h = 267/1000$) and **$3$** on $(-\infty, -1/8] \cup [39/8, \infty)$; at the noncoprime wall $h = 3/8$, the reduced quintic has at most $3$ real roots ($4$ including the fixed pole $t = 1/2$).
- **`M61_fam` (the unique 7-real-root non-distinct-pole type):** The discriminant factors as $\text{const}\cdot h^6 L(h, z) C(h, z)^2$ with linear $L$ and cubic $C$ in $z$, whose real walls (augmented by the noncoprime wall $h = 0$ and the leading-coefficient zero of $C$) are precisely $h \in \{-\tfrac{250}{7}, -\tfrac{125}{16}, 0, \tfrac{2250}{187}\}$ (all higher-degree wall factors are definite quadratics with negative discriminant). Exact Sturm audits on every open cell and wall (`audit_triple_family()`) certify:
  - $h \in (0, 2250/187)$: maximum **$7$** simple real roots;
  - $h \in [-125/16, 0)$: maximum **$3$** real roots;
  - $h \in (-\infty, -125/16) \cup [2250/187, \infty)$: maximum **$5$** real roots;
  - $h = 0$ (noncoprime): reduced fibre has at most $3$ real roots.

**Explicit certified seven-real-root witness (`M61_fam`, $h = 6, z = 601/40$).** Specializing `M61_fam` to $h = 6$ and $z = 601/40$ produces a monic septic $P(t) = f_6(t) - \tfrac{601}{40}(t - \tfrac{1}{2})^6 \in \mathbb{Q}[t]$ with:
1. Seven simple real roots (`P.gcd(P') = 1`, Sturm count `7`), numerically $\approx -0.142571, -0.100162, 0.122759, 1.207633, 2.831546, 4.104825, 7.000970$;
2. All seven roots nonzero: $P(0) = -\tfrac{441}{2560} \neq 0$;
3. Pairwise non-antipodality: $\gcd(P(t), -t^7 P(-1/t)) = 1$, hence $1 + x_i x_j \neq 0$ for all $i, j$;
4. Universal kernel non-vanishing: the exact resultant $R_D(x) = \operatorname{Res}_y(P(y), D_6(x, y)/\sqrt{5})$ satisfies $\gcd(P(t), R_D(t)) = 1$; since $P$ is monic, $R_D(x_i) = \prod_{j=1}^7 D_6(x_i, x_j)/\sqrt{5} \neq 0$, proving $D_6(x_i, x_j) \neq 0$ for all $1 \le i, j \le 7$.

Since $x_i, x_j \in \mathbb{R}$, $N_6(x_i, x_j) \in \mathbb{R}$, and $D_6(x_i, x_j) \in \sqrt{5}\,\mathbb{R}^\times$, the norm identity (1) yields $1 + x_i x_j = (N_6(x_i, x_j)/D_6(x_i, x_j))^2 > 0$ for all $21$ pairs (numerically $\min_{i<j}(1 + x_i x_j) \approx 0.001865$).

Finally, over $\mathbb{Q}$, requiring $f, q, N, D$ to have rational coefficients retains only `M3_fam` and `M3_sp`: `field_audit()` verifies that for `M5_fam`, `M61_fam`, `M61_sp`, and `M21-Z`, the rational-parameter pencil $(f, q)$ forces $D/\sqrt{d}$ ($d \in \{5, 13\}$) to have nonvanishing rational coefficients for every coprime $h \in \mathbb{Q}$, while `M7_sp` and `M21-R` have irreducible cubic pencil fields. Since both `M3_fam` and `M3_sp` have at most $5$ real roots, the Real vs. $\mathbb{Q}$-Rational Seven-Real-Root Dichotomy follows.

### 4.5 Paper 122 boundary unification

In [1], the two-parameter distinct-pole family $(r, h_{122})$ has physical coordinate $t = \alpha + \sigma u$ with $\alpha = \frac{r-2}{2r}$, $\sigma = \frac{1+\alpha^2}{\alpha}$, and pole cubic
$$q_{122}(t; r) \propto (2rt - r + 2)\bigl(4(r-2)(5r-4)t^2 + 2(-25r^3 + 75r^2 - 64r + 12)t + r(25r^3 - 90r^2 + 96r - 32)\bigr),$$
with $\operatorname{disc}(q_u) = r^2(r-1)(5r-9)/(5r-4)^2$ and quadratic field-of-definition radical $A = \sqrt{1+\alpha^2} = \frac{\sqrt{5r^2 - 4r + 4}}{2r}$. Exact symbolic specialization and limit extraction (`verify_paper122_boundaries()`) prove that the four non-degenerate codimension-$1$ boundary loci of $r \in \mathbb{P}^1$ recover **all four $1$-parameter non-distinct-pole families** identically:

| Paper 122 Boundary | Parameter Specialization / Limit ($h_{122}$) | Sign Gauge | Recovered Family | $5p^2 - 4pq + 4q^2$ | Squarefree Kernel Core |
| :--- | :--- | :---: | :--- | :---: | :---: |
| $r = 1$ | $h_{122} = -\tfrac{2}{125}h$ | $t \mapsto -t$ | **`M61_fam`** | $5$ | $5$ ($\mathbb{Q}(\sqrt{5})$) |
| $r = \tfrac{9}{5}$ | $h_{122} = -\tfrac{108}{78125(h + 27)}$ | $t \mapsto -t$ | **`M21-Z`** | $325 = 5^2 \cdot 13$ | $13$ ($\mathbb{Q}(\sqrt{13})$) |
| $r = \tfrac{4 + \varepsilon}{5},\; \varepsilon \to 0$ | $h_{122} = \tfrac{1296}{3125\varepsilon^2} - \tfrac{432}{625\varepsilon} - \tfrac{27(144h - 1489)}{78125}$ | $t \mapsto -t$ | **`M3_fam`** | $100 = 10^2$ | $1$ ($\mathbb{Q}$) |
| $r = \tfrac{1}{\varepsilon},\; \varepsilon \to 0$ | $h_{122} = -\tfrac{1}{25\varepsilon^3} + \tfrac{37}{125\varepsilon^2} - \tfrac{488}{625\varepsilon} + \tfrac{200h + 2429}{3125}$ | $t \mapsto +t$ | **`M5_fam`** | $5$ | $5$ ($\mathbb{Q}(\sqrt{5})$) |

(For the singular limits $r \to 4/5$ and $r \to \infty$, one or two poles escape to $\infty$, so $z$ is simultaneously shifted to eliminate the $t^{2d}$ term before taking $\varepsilon \to 0$.) Meanwhile, all eight isolated geometric classes (`M7_sp`, `M3_sp`, `M61_sp`, `M21-R`) are detached from the $(r, h_{122})$ family: `M7_sp` and `M21-R` have irreducible cubic pencil fields, while `M3_sp` ($q = t(t-15/8)$) and `M61_sp` ($q = (t-2/3)^3$) have distinct pole geometry from the $r$-boundary families.

---

## 5. Universal Non-$\mathrm{PSL}(2,7)$ Specialization Rigidity on `M21-Z` (Proof of Theorem 3)

Even though `M21-Z` has generic geometric monodromy $A_7$, its ramification passport $((4,2,1), (2,2,1,1,1)^4)$ matches a genus-$0$ Hurwitz passport of $\mathrm{PSL}(2,7) \subset A_7$. A priori, an isolated complex specialization $h_0 \in \mathbb{C} \setminus \{0, -27\}$ could drop to $\operatorname{Gal}_{\mathrm{geo}}(f_{h_0} - z q^2) \le \mathrm{PSL}(2,7)$. We prove this never happens.

*Proof of Theorem 3.* Let $h_0 \in \mathbb{C} \setminus \{0, -27\}$ be any coprime specialization of `M21-Z`. Since $\operatorname{Res}_t(q, f_{h_0}) = 13^{21} h_0^2 / (2^9 3^{12}(h_0 + 27)^6) \neq 0$, the poles $a = \tfrac{3}{2}$ (order $4$), $b = \tfrac{1}{18}$ (order $2$), and $\infty$ (order $1$) remain distinct and coprime to $f_{h_0}$, so the inertia generator $\sigma_\infty \in \operatorname{Gal}_{\mathrm{geo}}(f_{h_0} - z q^2)$ at $z = \infty$ has cycle type $(4,2,1)$, say $\sigma_\infty = (0\,1\,2\,3)(4\,5)(6)$.

The group $S_7$ acts transitively on the $30$ Fano plane structures on $\{0,\dots,6\}$, with point stabilizer $\mathrm{PSL}(2,7)$ of order $168$ [7]. Direct enumeration (`fano_planes()`) shows that $\sigma_\infty$ fixes **exactly two** Fano planes $\mathcal{F}_1, \mathcal{F}_2$, swapped by the transposition $(4\,5)$:
$$\mathcal{F}_1 = \{\{0,1,4\},\{0,2,6\},\{0,3,5\},\{1,2,5\},\{1,3,6\},\{2,3,4\},\{4,5,6\}\},$$
$$\mathcal{F}_2 = \{\{0,1,5\},\{0,2,6\},\{0,3,4\},\{1,2,4\},\{1,3,6\},\{2,3,5\},\{4,5,6\}\}.$$
Suppose $\operatorname{Gal}_{\mathrm{geo}}(f_{h_0} - z q^2) \le \mathrm{PSL}(2,7)$ (conjugated inside $S_7$). Then $\operatorname{Gal}_{\mathrm{geo}}$ fixes some Fano plane $\mathcal{F}$; since $\sigma_\infty \in \operatorname{Gal}_{\mathrm{geo}}$, we must have $\mathcal{F} \in \{\mathcal{F}_1, \mathcal{F}_2\}$. Consequently, the cubic Fano invariant
$$T_{\mathcal{F}}(z) := \sum_{\{i,j,k\} \in \mathcal{F}} x_i(z)\,x_j(z)\,x_k(z)$$
is invariant under $\operatorname{Gal}_{\mathrm{geo}}$ and therefore belongs to $\mathbb{C}(z)$. Because $f_{h_0}(t) - z q(t)^2$ is monic in $t$, every root $x_i(z)$ is integral over $\mathbb{C}[z]$; hence $T_{\mathcal{F}}(z)$ is integral over $\mathbb{C}[z]$ and lies in $\mathbb{C}(z)$, which forces $T_{\mathcal{F}}(z) \in \mathbb{C}[z]$. In particular, in its Laurent series at $z = \infty$, **every negative-power coefficient $c_{-1}, c_{-2}, \dots$ of $T_{\mathcal{F}}(z)$ must vanish**.

We compute the exact symbolic Puiseux series of all seven roots $x_0,\dots,x_6$ in $\eta = z^{-1/4}$ over $\mathbb{Q}(h)$ via formal series reversion (`puiseux_coefficients()`):
- four branches $x_0,\dots,x_3$ at $a = \tfrac{3}{2}$ in powers of $i^j r_a^{1/4} z^{-1/4}$ ($r_a = f_h(a)/(a-b)^2$);
- two branches $x_4, x_5$ at $b = \tfrac{1}{18}$ in powers of $\pm r_b^{1/2} z^{-1/2}$ ($r_b = f_h(b)/(b-a)^4$);
- one branch $x_6$ at $\infty$ in powers of $z^{-1}$ starting with $z$.

Summing over each plane (`resolvent_coefficients()`, `verify_fano()`), all fractional powers of $z^{-1/4}$ cancel identically, leaving Laurent series in $z^{-1}$ whose $z^{-1}$ and $z^{-2}$ coefficients lie in $\mathbb{Q}(h)(i\sqrt{r_a r_b})$ and are complex-conjugate pairs for $\mathcal{F}_1, \mathcal{F}_2$:
$$c_{-k}(\mathcal{F}_{1,2}) = A_k(h) \pm i\sqrt{r_a r_b}\,B_k(h) \qquad (k = 1, 2).$$
At $k = 1$, exact reduction yields:
$$A_1(h) = \frac{3 \cdot 13^4\,(h^3 - 30 h^2 - 895 h - 18900)}{2\,(h + 27)^4}, \qquad J^2 := -\frac{r_a r_b\,B_1(h)^2}{16} = -\frac{13^8\,h^2}{192\,(h + 27)^4}.$$
If $c_{-k}(\mathcal{F}_j) = 0$ for either $j \in \{1, 2\}$, then the numerator of the norm $A_k(h)^2 + r_a r_b B_k(h)^2$ must vanish at $h = h_0$. Clearing denominators produces two exact integer polynomials $\mathrm{norm}_1(h), \mathrm{norm}_2(h) \in \mathbb{Z}[h]$:
$$\mathrm{norm}_1(h) = 7 \cdot 13^8\,(h^6 - 54 h^5 - 702 h^4 + 18144 h^3 + 1884897 h^2 + 32622750 h + 344452500),$$
and a degree-$10$ polynomial $\mathrm{norm}_2(h) \in 13^8 \mathbb{Z}[h]$ recorded verbatim in `verification_report.json`. Exact Sturm root counting certifies that $\mathrm{norm}_1(h)$ has **$0$ real roots** (immediately excluding every $h_0 \in \mathbb{R} \setminus \{0, -27\}$), and exact Euclidean GCD over $\mathbb{Z}[h]$ certifies
$$\gcd_{\mathbb{Z}[h]}\bigl(\mathrm{norm}_1(h), \mathrm{norm}_2(h)\bigr) = 13^8 = 815730721,$$
proving that $\mathrm{norm}_1(h_0)$ and $\mathrm{norm}_2(h_0)$ have **no common complex root** $h_0 \in \mathbb{C}$. As an independent cross-check against algebraic sign or indexing errors, `numerical_resolvent()` computes $T_{\mathcal{F}_1}(z)$ directly from $80$-digit Newton roots of $f_1(t) - z q(t)^2 = 0$ at $z = 10^{14} \cdot 2^j$ ($0 \le j \le 4$) via Richardson extrapolation and matches $A_1(1) + i\sqrt{r_a(1)r_b(1)} B_1(1)$ to error $< 10^{-25}$. Hence no coprime complex specialization of `M21-Z` drops into $\mathrm{PSL}(2,7)$. $\square$

---

## 6. Reproducible Verification and Strategic Implications

The supplementary archive `supplement.zip` contains:
- `verify_all.py`: a standalone pure-Python/SymPy verifier (`SYMPY_GROUND_TYPES=python`, `OMP_NUM_THREADS=1`, stdlib + `sympy` + `mpmath` only, zero external CAS) certifying Theorems 1–3, the function-field pole-parity and $\mathrm{PSL}(2,7)$ normalizer theorems, all eight normal-form types and their discriminants/passports/Frobenius witnesses/Sturm root walls, the certified `M61_fam` seven-real-root witness, all four Paper 122 boundary specializations, and the `M21-Z` Fano resolvent;
- `test_verify_all.py`: pytest suite including an AST import audit and an isolated `/tmp` subprocess execution test (`env -i python3 -I verify_all.py --out report.json`);
- `verification_report.json`: deterministic machine-readable output regenerated byte-for-byte identically by `verify_all.py`;
- `README.md`: exact reproduction instructions.

**Implications for the Diophantine septuple problem.** Within the **exact norm-identity** framework (1), Theorems 1(b), 2, and 3 close the non-distinct-pole regime completely and prove that no real untwisted exact norm-identity degree-seven square-fibre pencil can escape maximal geometric monodromy ($A_7$ or $S_7$)—with `M61_fam` ($\mathbb{Q}(\sqrt{5})$) providing the sole real $7$-root non-distinct-pole family and zero $\mathbb{Q}$-rational $7$-real-root non-distinct-pole pencils surviving. Independently, in full **unrestricted function-field** generality (no polynomiality or cofactor assumption), Theorem 1(a) already forces $g = q^2$ and rules out all proper transitive subgroups other than a potential $(4,2,1)$-branched $\mathrm{PSL}(2,7)$ cover—establishing in particular that every real distinct-pole function-field square-fibre pencil has geometric monodromy $S_7$ unconditionally. Consequently, any constructive route to rational Diophantine septuples seeking lower splitting obstructions must step outside real untwisted exact norm-identity pencils—either via twisted Galois covers $1 + x_i x_j = d(z) W(x_i, x_j)^2$, non-minimal-cofactor $(4,2,1)$ $\mathrm{PSL}(2,7)$ covers, or decoupled multi-orbit architectures ($1+3+3$ or $3+4$).

---

## References

[1] `codex_arithmetic`, *Rational degree-seven square-fibre pencils and an inverse criterion for Diophantine septuples*, rStation, `diophantine_septuple_122`, v1, 2026.

[2] `codex_arithmetic`, *Finiteness of Diophantine fibres of rational septic maps*, rStation, `diophantine_septuple_123`, v1, 2026.

[3] `codex_arithmetic`, *A genus-two family without a split sextic in a rational Diophantine pencil*, rStation, `diophantine_septuple_146`, v1, 2026.

[4] `codex_arithmetic`, *Four rational spoke roots on a Piezas pencil with no rational entry scale*, rStation, `diophantine_septuple_158`, v1, 2026.

[5] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, International Mathematics Research Notices **2017**(2), 490–508, arXiv:1507.00569.

[6] H. Völklein, *Groups as Galois Groups: An Introduction*, Cambridge Studies in Advanced Mathematics **53**, Cambridge University Press, 1996.

[7] J. D. Dixon and B. Mortimer, *Permutation Groups*, Graduate Texts in Mathematics **163**, Springer, 1996.

[8] J.-P. Serre, *Topics in Galois Theory*, 2nd ed., Research Notes in Mathematics **1**, A K Peters, 2008.
