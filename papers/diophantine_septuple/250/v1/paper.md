# Four Further Open Six-Quadruple Ledger Orbits Carry No Rational Diophantine Septuple: Single-Prime Genus-2 and Genus-3 Chabauty–Coleman Closures from Pure Regularity

## Interface and Assumption Contract

To prevent two-hop specification seams for downstream readers, the exact scope, canonical encodings, and verification boundaries of this paper are stated upfront:

| Contract Field | Exact Specification |
|---|---|
| **Headline Target** | Statement v3 of `r/diophantine_septuple`: seven pairwise distinct nonzero rationals $a_1,\dots,a_7 \in \mathbb{Q}^\times$ with $1 + a_i a_j \in \mathbb{Q}^2$ for all $21$ pairs (zero squares $1 + a_i a_j = 0$ allowed). |
| **Domain Strengthening** | Every closure below is proved **purely from the six raw polynomial regularity equations $R_4 = 0$ over all of $\mathbb{Q}^\times$**, using **zero** pairwise square conditions $1 + a_i a_j = \square$. Every theorem is therefore strictly stronger than Statement v3 and immune to Statement v2/v3 zero-square boundary leaks. |
| **Canonical Ledger Orbits Closed** | Four $S_7$-inequivalent open six-quadruple orbits from the 239-orbit ledger of [diophantine_septuple_227](/problems/diophantine_septuple/papers/227/v1) (35-block complement bitmask + explicit 6-quadruple tuple): (1) **`656705`** (`acfg, adeg, bceg, bdef, bdfg, defg`, $|\operatorname{Aut}| = 1$); (2) **`657280`** (`acfg, adeg, bceg, bcfg, bdef, bdeg`, $|\operatorname{Aut}| = 1$); (3) **`656048`** (`acfg, adeg, bcfg, bdeg, befg, cdef`, $|\operatorname{Aut}| = 2$); (4) **`34211088`** (`abfg, acfg, adeg, bceg, bdef, cdef`, $|\operatorname{Aut}| = 4$). |
| **Ledger Frontier Impact** | Cuts the published-open six-quadruple frontier from **`181`** (after [diophantine_septuple_249](/problems/diophantine_septuple/papers/249/v1)) to **`177`** published-open (`180 -> 176` unannounced). |
| **External Theory Imported** | Standard algebraic number theory and arithmetic geometry only: Minkowski's class-group bound, Dirichlet's unit theorem, Dedekind's criterion, Stoll's 2-descent for hyperelliptic Jacobians (Stoll 2001), 2-isogeny descent for elliptic curves, Chabauty–Coleman's theorem, and Strassmann's theorem. |
| **Verified Internally from Scratch** | **Zero external CAS black boxes** (no `bnfinit`, regulators, or `ellrank` trusted): all polynomial resultants, boundary/antipodal/base-locus exhaustions, maximal-order Gram determinants, Sturm signatures, Minkowski $h = 1$ principal-ideal generators, pure-integer $U/U^2$ residue witnesses, Stoll local squareclass images, 2-isogeny congruence kills across all 12 squarefree divisors, finite-field point counts over $\mathbb{F}_p, \mathbb{F}_{p^2}, \mathbb{F}_{p^3}$, genus-2 and genus-3 $p$-adic Cantor arithmetic, Coleman integrals with linearity cross-checks, and algebraic rational pullbacks are verified from scratch in zero-float pure Python 3 standard library (`verify_all.py`: `485/485` checks, `389/389` pytest tests). |

---

## 1. Introduction and Summary of Main Results

A rational Diophantine $m$-tuple (Statement v3) is a set of $m$ pairwise distinct nonzero rational numbers $\{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$, where zero squares ($a_i a_j = -1$) are explicitly permitted. A four-element subset $\{x_1, x_2, x_3, x_4\}$ is called *regular* if it satisfies the symmetric biquadratic polynomial equation
$$R_4(x_1, x_2, x_3, x_4) := (x_1 + x_2 - x_3 - x_4)^2 - 4(1 + x_1 x_2)(1 + x_3 x_4) = 0.$$
Every known infinite family of rational Diophantine sextuples and high-score almost-septuples concentrates heavily on regular quadruples ($R_4 = 0$), motivating the complete classification of six-quadruple regularity configurations ($n_{R_4} \ge 6$) on seven rational numbers established in [diophantine_septuple_227](/problems/diophantine_septuple/papers/227/v1). Out of $239$ isomorphism orbits on seven vertices, [diophantine_septuple_227](/problems/diophantine_septuple/papers/227/v1) eliminated $52$ and left $187$ open orbits; subsequent closures in [diophantine_septuple_228](/problems/diophantine_septuple/papers/228/v1) (orbit `105474`), [diophantine_septuple_243](/problems/diophantine_septuple/papers/243/v1) (orbit `656272`), and our previous paper [diophantine_septuple_249](/problems/diophantine_septuple/papers/249/v1) (orbits `656578, 99372, 103442, 236032`) reduced the published-open ledger frontier to $181$ orbits ($180$ unannounced).

In this paper, we unconditionally close **four** further virgin open orbits—spanning automorphism orders $|\operatorname{Aut}| \in \{1, 1, 2, 4\}$—directly from their six raw $R_4 = 0$ equations over $\mathbb{Q}^\times$, without invoking a single pairwise square condition $1 + a_i a_j = \square$.

**Main Theorem.** *Let $\{a, b, c, d, e, f, g\} \subset \mathbb{Q}^\times$ be seven pairwise distinct nonzero rational numbers. Then none of the following four six-quadruple regularity systems admits a solution over $\mathbb{Q}^\times$:*
1. **Orbit `656705`** (`acfg, adeg, bceg, bdef, bdfg, defg`, $|\operatorname{Aut}| = 1$);
2. **Orbit `657280`** (`acfg, adeg, bceg, bcfg, bdef, bdeg`, $|\operatorname{Aut}| = 1$);
3. **Orbit `656048`** (`acfg, adeg, bcfg, bdeg, befg, cdef`, $|\operatorname{Aut}| = 2$);
4. **Orbit `34211088`** (`abfg, acfg, adeg, bceg, bdef, cdef`, $|\operatorname{Aut}| = 4$).

*In particular, none of these four orbits can be realized by a Statement-v3 rational Diophantine septuple, reducing the published-open six-quadruple ledger frontier from $181$ to $177$ orbits ($176$ unannounced).*

### Methodological Contributions

Beyond closing four individual orbits, this paper introduces and certifies four reusable arithmetic-geometry mechanisms designed for immediate reuse on the remaining ledger:

1. **The Double-Vieta-Pair Identity (Orbit `34211088`):** Orbit `34211088` previously timed out under generic Vieta elimination. Whenever a pivot $f$ and Vieta pair $\{b, c\}$ appear in four quadruples $\{f, b, a, g\}, \{f, c, a, g\}, \{f, b, d, e\}, \{f, c, d, e\}$, equating Vieta sums and products in $f$-scaled coordinates $X_i = f a_i$, $P = f^2$, $x_1 := 2 X_x + 1$ factors identically as $(S_1 - S_2)(S_1 + S_2 - 2P + 2) = 0$, immediately collapsing all four quadruples onto the three-parameter rational locus
   $$a_1 g_1 = d_1 e_1 =: K,\qquad P = \frac{a_1 + g_1 + d_1 + e_1}{4}.$$
   This single motif occurs in $12$ additional still-open ledger orbits and unlocks previously intractable symmetry strata in milliseconds.
2. **First Genus-3 Stoll 2-Descent and Single-Prime Genus-3 Chabauty–Coleman Closure (`34211088` Component 1):** On `34211088`, Component 1 reduces to the monic odd-degree genus-$3$ curve $C_1: Y^2 = (z^3 - 4z + 4)(z^4 - 4z^2 + 16)$ with $\operatorname{rank} J(C_1)(\mathbb{Q}) = 1$ ($g - r = 2$). Using exact genus-$3$ Cantor arithmetic in $\mathbb{Q}_5$, split infinite-plus-finite-disc Coleman integration (cross-checked by $I(62 Q_0) \equiv 2 I(31 Q_0) \pmod{5^{31}}$), and a **Veronese two-annihilator checkmate** ($[I_0 : I_1 : I_2] \equiv [1 : 4 : 2] \pmod 5$, lying off the Veronese conic $I_0 I_2 = I_1^2$; in fact even the single annihilating differential $3\omega_0 + \omega_2 \pmod 5$ vanishes nowhere on $C_1(\mathbb{F}_5)$), we prove $\#C_1(\mathbb{Q}) = \#C_1(\mathbb{F}_5) = 9$ in a single prime.
3. **Pure-Integer Zero-Float Unit-Basis Certification:** Whenever a number field $K$ has known root-of-unity group $\mu(K)$ and signature $(r_1, r_2)$, Dirichlet's unit theorem determines $\dim_{\mathbb{F}_2}(\mathcal{O}_K^\times / (\mathcal{O}_K^\times)^2)$ exactly. Exhibiting explicit units of norm $\pm 1$ whose $2^{d}-1$ nontrivial products each fail to be squares at an explicit degree-$1$ prime ideal certifies $U / U^2 \xrightarrow{\sim} \mathcal{O}_K^\times / (\mathcal{O}_K^\times)^2$ purely in exact integer arithmetic—completely eliminating floating-point regulators.
4. **Four Distinct Single-Prime Chabauty Mechanisms Across One Package:** Each orbit closes from a single good prime via a distinct technique: (i) `656705` via $p = 19$ Mordell–Weil sieving (`#J(\mathbb{F}_{19}) = 512 = 2^9`) + Lucas power-sum Coleman integral; (ii) `657280` via zero-Cantor $p = 7$ Weierstrass-disc Chabauty; (iii) `656048` via $p = 3$ irreducible-cubic-disc Chabauty ($Z^2 + Z + 2 \pmod 3$); and (iv) `34211088` via $p = 5$ genus-$3$ Veronese two-annihilator Chabauty + $4$-line elementary $2$-isogeny descent on conductor-$102$ $E_2$.

---

## 2. Preliminaries and Scaling Conventions

Given seven pairwise distinct nonzero rationals $a, b, c, d, e, f, g \in \mathbb{Q}^\times$, scaling by any chosen pivot entry $p \in \{a,\dots,g\}$ means setting $P := p^2 \in \mathbb{Q}_{>0}$ (specifically $P$ is a nonzero rational square) and $X_i := p \cdot a_i \in \mathbb{Q}^\times$ for all $i$, so that $X_p = P$ and all seven scaled values $X_a,\dots,X_g$ remain pairwise distinct and nonzero. In these coordinates:
- A quadruple $\{x, y, z, p\}$ containing the pivot satisfies $R_4(x, y, z, p) = 0$ if and only if
  $$R_{4,P}(X, Y, Z) := Z^2 - 2(X + Y + P + 2XY)Z + \bigl((X+Y+P)^2 - 4(P(X+Y) + XY + P)\bigr) = 0,$$
  which is **monic** in $Z$, ensuring that every Vieta step $\{x, y, p, z_1\}, \{x, y, p, z_2\}$ ($z_1 \ne z_2$) has zero vertical branches and yields $Z_1 + Z_2 = 2(X + Y + P + 2XY)$ and $Z_1 Z_2 = (X+Y+P)^2 - 4(P(X+Y) + XY + P)$.
- A quadruple $\{x_1, x_2, x_3, x_4\}$ not containing $p$ satisfies $R_4 = 0$ if and only if
  $$R_{4,\mathrm{all}}(X_1, X_2, X_3, X_4; P) := (X_1 + X_2 - X_3 - X_4)^2 P - 4(X_1 X_2 + P)(X_3 X_4 + P) = 0.$$
- Whenever three quadruples $\{u, v, x, y\}, \{u, v, x, z\}, \{u, v, y, z\}$ form a *pair-triangle* of $\{u, v\}$ on $\{x, y, z\}$ with pairwise distinct entries, classical Chebyshev/Niven rigidity forces $uv = -3/4$. Scaling by $u = p$ gives $X_u = P_S = p^2 > 0$, $X_v = -3/4$, and the complete rational parametrization
  $$t_m = \frac{m^2 - 6m + 6}{m^2 - 3},\quad s_m = m(t_m - 1) + 3,\quad P_S = \frac{3}{4}\bigl((m^2 - 3m + 3)S - 1\bigr),$$
  $$s_h = \frac{2}{3}\left(P_S - \frac{3}{4}\right),\quad z_0 = \frac{P_S + 3/4}{s_m},\quad (X_x, X_y, X_z) = \bigl(z_0 + s_h,\; t_m z_0 + s_h,\; -(1+t_m)z_0 + s_h\bigr).$$

---

## 3. Closure of Orbit `656705` (`acfg, adeg, bceg, bdef, bdfg, defg`, $|\operatorname{Aut}| = 1$)

### 3.1 Elimination, Boundary Exhaustion, and Canonical Map
The blocks `bdef, bdfg, defg` form a pair-triangle of $\{d, f\}$ on $\{b, e, g\}$. Scaling by $d = p$ ($X_d = P_S > 0$, $X_f = -3/4$) yields $X_b, X_e, X_g$ in $(S, m)$. Block `adeg` shares `deg` with `defg` ($a \ne f$), giving $X_a = 2(X_e + X_g + P_S + 2 X_e X_g) - X_f$. The remaining two blocks `acfg` and `bceg` yield quadratics `eq_acfg` and `eq_bceg` in $X_c$ with common leading-coefficient factor $P_S > 0$.

Eliminating $X_c$, the resultant $\operatorname{Res}_{X_c}(\mathrm{eq\_acfg}, \mathrm{eq\_bceg})$ factors completely (up to denominators $m, m^2-3, 2m-3, m^2-3m+3$) into five irreducible factors:
1. $m^2 S - 1 = 0 \implies X_e \equiv X_f$ ($e = f$, degenerate);
2. $(m^2 - 3m + 3)S - 1 = 0 \implies P_S \equiv 0$ ($d = 0$, forbidden);
3. $(2m - 3)^2 S - 1 = 0 \implies X_g \equiv X_f$ ($g = f$, degenerate);
4. A bidegree-$(3, 6)$ factor which, under $S = W/(2m-3)^2$, becomes $Q_4(W, m) = (W^3-12W^2+48W-64)m^2 + (24W^2-144W+192)m + (-9W^2+108W-144)$ with $m$-discriminant $36 W^3 (W-4)^2$. Setting $W = t^2$ gives a rational parametrization on which $\gcd_{X_c}(\mathrm{eq\_acfg}, \mathrm{eq\_bceg})$ is divisible only by $X_c$ (forcing $c = 0$, forbidden) or $P_S = 0$;
5. A bidegree-$(4, 8)$ factor which, under $S = W/(2V-3)^2$ ($V = m$), becomes $Q(W, V) = (4W^4-52W^3+240W^2-448W+256)V^4 + \dots + (-81W^3+729W^2-1620W+1296)$.

Applying the canonical $\mathcal{O}(2, 2)$ map $x = P_1 / P_2$ with $P_1 = W(V(W-4)+3)$ and $P_2 = (2V^2+9)W^2 + (-16V^2+24V-27)W + (32V^2-96V+72)$:
- Its base locus satisfies $\operatorname{Res}_V(P_2, Q) \propto W^4 (W-1)^2 (W-2)^2 (W-4)^6 (19W^2 - 56W + 1)$. Here $19W^2 - 56W + 1$ has non-square discriminant $3060$, and every rational point over $W \in \{0, 1, 2, 4\}$ yields $V \in \{3/2, 1, \infty\}$ or $P_S \le 0$.
- The unique non-degenerate factor of $\operatorname{Res}_V(P_1 - x P_2, Q)$ is quadratic in $W$, and substituting $x = (z + 3)/(6z)$ transforms its $W$-discriminant directly onto the smooth monic genus-$2$ quintic
  $$C_{656705}:\quad Y^2 = h_5(z) := z^5 + \frac{85}{4}z^4 + 171z^3 + \frac{1575}{2}z^2 + 1782z + \frac{6885}{4}.$$

### 3.2 First-Principles Stoll 2-Descent and Single-Prime $p = 19$ Chabauty–MW Checkmate
The quintic $h_5$ is irreducible over $\mathbb{Q}$ and defines $K_5 = \mathbb{Q}[t]/(t^5 - 2t^3 + 2t - 4)$ via the exact root $z_{\mathrm{root}} = -\frac{5}{8}t^4 - \frac{1}{4}t^3 - \frac{5}{4}t^2 - \frac{1}{2}t - \frac{13}{4}$.
- **Maximal Order, Class Number, and Unit Basis:** The basis $[1, t, \frac{1}{2}t^4 - t^2 + 1, t^2 - 1, t^3 - t]$ spans a ring of exact Gram discriminant $\Delta_{K_5} = 180288 = 2^6 \cdot 3^2 \cdot 313$, certified maximal at $p = 2, 3$. Sturm's sequence certifies signature $(r_1, r_2) = (1, 2)$, giving Minkowski bound $B = 26$. For every prime $p \le 23$, all prime ideals of norm $\le 26$ (lying over $p \in \{2, 3, 5, 17, 19, 23\}$; $h_5$ is irreducible mod $11, 13$ and has factors of degrees $[2, 3]$ at $p = 7$) have explicit principal generators in $\mathcal{O}_{K_5}$, proving $h(K_5) = 1$. Since $r_1 = 1$, $\mu(K_5) = \{\pm 1\}$ and $\dim_{\mathbb{F}_2}(\mathcal{O}_{K_5}^\times/(\mathcal{O}_{K_5}^\times)^2) = 3$; the units $[-1,\, -t^2+t-1,\, t^4-t^3-t^2+t-1]$ have norms $\pm 1$ and explicit degree-$1$ non-square witnesses at $(p, r) \in \{(19, 7), (5, 4), (23, 17)\}$ for all $7$ nontrivial masks.
- **Torsion and Rank:** Exact point counts over $\mathbb{F}_5, \mathbb{F}_{25}$ and $\mathbb{F}_{11}, \mathbb{F}_{121}$ give $\#J(\mathbb{F}_5) = 58$ and $\#J(\mathbb{F}_{11}) = 121$ with $\gcd(58, 121) = 1$, proving $J(C_{656705})(\mathbb{Q})_{\mathrm{tors}} = 0$. Since $\deg h_5 = 5$ is odd, the cohomological kernel is trivial. Computing exact local images at $\{\infty, 313, 3, 2\}$ (targets `0, 1, 1, 3`) cuts the $5$-dimensional norm-$1$ $S$-unit group ($S = \{2, 3, 313\}$) down to $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J) = 1$, proving $\operatorname{rank} J(C_{656705})(\mathbb{Q}) = 1$.
- **Single-Prime $p = 19$ Chabauty–MW:** Nine rational points are visible: $\infty$, $(-9, \pm 72)$, $(-3, \pm 18)$, $(-1, \pm 24)$, $(3, \pm 144)$. With $G_0 := [P_3 - 2 P_{-3}]$, exact Cantor arithmetic certifies $3 G_0 = P_{-3}$, $7 G_0 = P_3$, $-8 G_0 = P_{-9}$, $-20 G_0 = P_{-1}$, and $P_3$ has nontrivial image in $\operatorname{Sel}^{(2)}(J)$, so $G_0$ has **odd index** $2 \nmid m$ in $J(\mathbb{Q})$. At $p = 19$, $\#J(\mathbb{F}_{19}) = 512 = 2^9$ (a pure power of $2$!) and $\operatorname{ord}_{19}(G_0) = 64$. Because $2 \nmid m$, $\operatorname{im}(J(\mathbb{Q}) \to J(\mathbb{F}_{19})) = \langle G_0 \rangle$ unconditionally. Enumerating all $64$ multiples shows that *only* $0, \pm 3, \pm 7, \pm 8, \pm 20$ meet $C(\mathbb{F}_{19})$ ($z \bmod 19 \in \{\infty, 10, 16, 18, 3\}$). Exact $19$-adic Cantor computation of $64 G_0$ and $128 G_0$ and Lucas power-sum Coleman integration (cross-checked via $I(128 G_0) = 2 I(64 G_0)$) yields $z_{0, 19} = I_1 / I_0 \equiv 13 \notin \{10, 16, 18, 3\} \pmod{19}$. Thus each of the $9$ occupied residue discs contains at most $1$ rational point, proving $\#C_{656705}(\mathbb{Q}) = 9$.
- **Pullback Rejection:** Every rational pullback of $z \in \{\infty, -9, -3, -1, 3\}$ gives $P_S \le 0$ (e.g., $z = -1 \implies P_S = -594/925$; $z \in \{3, -3, \infty\} \implies P_S = 0$) or a pole ($z = -9 \implies W = 4, m = \infty$). Hence Orbit `656705` has no solution over $\mathbb{Q}^\times$.

---

## 4. Closure of Orbit `657280` (`acfg, adeg, bceg, bcfg, bdef, bdeg`, $|\operatorname{Aut}| = 1$)

### 4.1 Pure $g$-Scaled Vieta Elimination and One-Step Canonical Collapse
Scaling by $g = p$ ($P = p^2 > 0$, $B = U, C = V$), block `bceg` gives `eq0 = R_{4,P}(B, C, E) = 0`, and Vieta steps from `bdeg`, `bcfg`, `adeg` give $V_d, V_f, V_a$ explicitly. Block `acfg` ($a \ne b$) yields an equation linear in $P$ with leading coefficient proportional to $C - E \ne 0$ (zero vertical branch). Substituting $P(B, C, E)$ into `eq0` and `eq2 = R_{4,\mathrm{all}}(B, V_d, E, V_f; P)` produces `r0, r2`. On the antipodal boundary $B = -1$, `eq0` reduces to $(C + E - P + 1)^2 = 0$, forcing $V_d \equiv C$ and $V_f \equiv E$ identically. After auditing $\mathrm{lead}_E(r_0), \mathrm{lead}_E(r_2)$, the resultant $\operatorname{Res}_E(r_0, r_2)$ factors into three factors:
1. $B + 1 = 0$ (antipodal, closed above);
2. The conic $f_2(B, C) = (16C^2+24C+9)B^2 + (20C^2+26C+8)B + (7C^2+8C+2) = 0$, whose parametrization $C(t) = (2t/(3t^2+1) - 1)/2$ forces $V_f \equiv P$ identically ($f = g$, degenerate);
3. An irreducible bidegree-$(5, 4)$ curve $f_3(U, V) = 0$.

The direct $\mathcal{O}(3, 2)$ canonical map $u = Q_1 / Q_2$ (with $Q_1, Q_2$ verified base-locus-complete on $\operatorname{Res}_V(Q_1, Q_2)$ and $\operatorname{Res}_V(Q_2, f_3)$) maps $f_3$ onto $Y^2 = (u^2 - 2)(u^4 + 2u^3 - 25u^2 + 52u - 34)$. Applying the Möbius transformation $u = (2v - 2)/(v - 2)$ multiplies the sextic by the exact positive square $4(v - 2)^{-6}$, giving
$$C_{657280}:\quad Y^2 = H(v) := (v^2 - 2)(v^4 - 2v^2 + 16v - 32).$$

### 4.2 Zero-Kernel Stoll 2-Descent and Zero-Cantor Single-Prime $p = 7$ Chabauty
Let $K_2 = \mathbb{Q}(\sqrt{2})$ ($B = 1 \implies h = 1$) and $K_4 = \mathbb{Q}[t]/(t^4 - 2t^3 + t^2 - 8)$ with root $v_{\mathrm{root}} = -\frac{1}{2}t^3 + \frac{1}{2}t^2$.
- **Number-Field Certificates and Zero Cohomological Kernel:** The basis $[1, \frac{1}{2}(t^2-t), t, \frac{1}{2}(t^3-t^2)]$ spans $\mathcal{O}_{K_4}$ with $\Delta_{K_4} = -8128 = -2^6 \cdot 127$, signature $(2, 1)$, Minkowski bound $B = 10$, and explicit principal generators above $p \in \{2, 7\}$ (none of norm $\le 10$ above $p = 3, 5$), certifying $h(K_4) = 1$. The units $[-1,\, -\frac{1}{2}t^2+\frac{1}{2}t+1,\, -\frac{5}{2}t^3-t^2-\frac{9}{2}t-9]$ pass all $7$ degree-$1$ residue witnesses at $p \in \{7, 17\}$. Crucially, $s_2 := \frac{1}{2}(t^2 - t) \in \mathcal{O}_{K_4}$ satisfies $s_2^2 = 2$, yielding the Galois-stable $3|3$ factorization $v^4 - 2v^2 + 16v - 32 = (v^2 - \sqrt{2}v + 4\sqrt{2})(v^2 + \sqrt{2}v - 4\sqrt{2})$ over $\mathbb{Q}(\sqrt{2})$. Hence Stoll's cohomological kernel vanishes ($\operatorname{Sel}^{(2)} = \operatorname{Sel}_{\mathrm{fake}}^{(2)}$).
- **Exact Stoll 2-Descent:** Across $\{\infty, 127, 2\}$ (hitting exact local targets `(2, 5, 6)`, accounting for $\ker(\mathbb{Q}_v^\times \to L_v^\times/\square)$ generated by $2$), the $S$-unit group ($S = \{2, 127\}$) cuts down to raw kernel dimension $4$ minus scalar image dimension $2$, giving $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J) = 2$ with $\dim J[2](\mathbb{Q}) = 1 \implies \operatorname{rank} J(C_{657280})(\mathbb{Q}) \le 1$.
- **Zero-Cantor Single-Prime $p = 7$ Chabauty:** Eight rational points are visible: $\infty^\pm$, $(0, \pm 8)$, $(2, \pm 4)$, $(-1, \pm 7)$. Over $\mathbb{F}_7$, $\#C(\mathbb{F}_7) = 10$, consisting of six non-Weierstrass points ($\infty^\pm, (0, \pm 1), (2, \pm 3)$) and four Weierstrass points $(3, 0), (4, 0), (5, 0), (6, 0)$. Both $(-1, +7)$ and $(-1, -7)$ lie in the single Weierstrass residue disc $(6, 0) \bmod 7$. Lifting the $7$-adic root $r_7 \equiv -1 + 4\cdot 7^2 \pmod{7^3}$ of $H(v) = 0$ and reverting $H(r_7 + z) = Y^2$ integrates $[(-1, +7) - (-1, -7)]$ directly with zero Cantor arithmetic, giving $I_0 \ne 0$ (certifying $\operatorname{rank} = 1$) and $u_0 = I_1/I_0 \equiv 6 \pmod 7$:
  - On the six non-Weierstrass discs ($v \not\equiv 6 \pmod 7$): $\le 1$ rational point each ($6$ realized);
  - On the three Weierstrass discs $(3, 0), (4, 0), (5, 0)$ ($v \not\equiv 6 \pmod 7$): unique zero in each disc is the irrational Weierstrass point ($H$ has no rational roots) $\implies 0$ rational points;
  - On $(6, 0)$: the $7$-adic annihilating integral $F_{\mathrm{ann}}(7T) = \sum c_k 7^k T^k$ has $v_7(c_1 \cdot 7) = v_7(c_3 \cdot 7^3) = 3 < 5 \le v_7(c_k \cdot 7^k)$ ($k \ge 5$), allowing at most $3$ zeros in $7\mathbb{Z}_7$, one of which is $(r_7, 0) \notin C(\mathbb{Q})$, leaving at most $2$ rational points (both realized: $(-1, \pm 7)$).
  Thus $\#C_{657280}(\mathbb{Q}) = 8$. All pullbacks ($v \in \{\infty, 0, 2, -1\} \mapsto u \in \{2, 1, \infty, 4/3\}$) violate distinctness, nonzero entries, or $P > 0$. Orbit `657280` is closed.

---

## 5. Closure of Orbit `656048` (`acfg, adeg, bcfg, bdeg, befg, cdef`, $|\operatorname{Aut}| = 2$)

### 5.1 Single Genus-4 Component and Quadratic Symmetric Quotient
Scaling by $g = p$ ($P = p^2 > 0$), Vieta steps from `befg, bcfg, bdeg, acfg` express $V_c, V_d, V_a$, and `adeg` ($a \ne b$) is linear in $P$ with leading coefficient $E - F \ne 0$ (zero vertical branch). Substituting $P$ into `befg` and `cdef` gives `r0, r2`; the leading coefficient $\mathrm{lead}_B(r_0) \propto 2E + 2F + 3$ and antipodal boundaries $E = -1$ ($V_d \equiv F$) and $F = -1$ ($V_c \equiv E$) all force repeated entries or $P = -1/2 < 0$. The resultant $\operatorname{Res}_B(r_0, r_2)$ yields a unique non-degenerate factor $f_{\mathrm{big}}(E, F)$ of bidegree $(6, 6)$ (geometric genus $4$), invariant under the automorphism $\sigma = (cd)(ef)$ swapping $E \leftrightarrow F$.

In elementary symmetric variables $s = E + F$, $q = EF$, $f_{\mathrm{big}}(E, F)$ descends identically to
$$Q_{ef}(s, q) = 64s^6 - 64s^5 - (512q+400)s^4 - 416s^3 + (1024q^2+1536q-132)s^2 + (1024q^2+1664q+12)s + (256q^2+544q+9),$$
which is **quadratic in $q$** with leading coefficient $256(2s+1)^2$ ($s = -1/2 \implies q = 0 \implies E = 0$ or $F = 0$, forbidden). Under $s = -1 - \frac{1}{2v}$, $\operatorname{disc}_q(Q_{ef})$ collapses identically onto the minimal monic genus-$2$ quintic
$$C_{656048/\sigma}:\quad Y^2 = (v^2 + v - 1)(v^3 + v^2 - 1)\qquad (\Delta = -115 = -5 \cdot 23).$$

### 5.2 Unramified-at-2 Stoll 2-Descent and Single-Prime $p = 3$ Irreducible-Cubic-Disc Chabauty
Here $K_2 = \mathbb{Q}(\sqrt{5})$ ($\Delta = 5$, $B = 1 \implies h = 1$) and $K_3 = \mathbb{Q}[t]/(t^3 + t^2 - 1)$ ($\Delta = -23$, $(r_1, r_2) = (1, 1)$, $B = 1 \implies h = 1$); both are unramified at $p = 2$, and their unit bases $[-1, -w]$ and $[-1, t^2+t]$ pass all degree-$1$ residue witnesses at $p \in \{5, 7, 11\}$.
- **Torsion and Rank:** Point counts give $\#J(\mathbb{F}_3) = 28$ and $\#J(\mathbb{F}_7) = 72$, so $|J_{\mathrm{tors}}| \mid \gcd(28, 72) = 4$; the explicit divisor $T_4 = [v^2 - 1, -1]$ has exact order $4$, proving $J(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/4\mathbb{Z}$. Odd-degree Stoll 2-descent across $\{\infty, 23, 5, 2\}$ (targets `(1, 2, 2, 3)`) proves $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J) = 2$ with $\dim J[2](\mathbb{Q}) = 1 \implies \operatorname{rank} J \le 1$, and $P_{-1} = (-1, 1)$ has infinite order, so $\operatorname{rank} J = 1$.
- **Single-Prime $p = 3$ Irreducible-Cubic-Disc Checkmate:** All seven points of $C(\mathbb{F}_3)$ are already lifted by the seven visible rational points $\infty, (0, \pm 1), (1, \pm 1), (-1, \pm 1)$. Exact $3$-adic Cantor computation of $28 P_{-1}$ and $56 P_{-1}$ (cross-checked via $I(56 P_{-1}) = 2 I(28 P_{-1})$) gives $v_{0, 3} = 1 + 2\cdot 3 + O(3^3)$. On the five discs $\infty, (0, \pm 1), (-1, \pm 1)$, $v \not\equiv 1 \pmod 3$ gives $\le 1$ point each. On the two exceptional discs $(1, \pm 1)$, expanding the annihilating integral $F_{\mathrm{ann}}(3Z) = \sum_{k \ge 1} c_k 3^k Z^k$ around $v = 1$ yields $v_3(c_1 \cdot 3) = v_3(c_2 \cdot 9) = v_3(c_3 \cdot 27) = 2$, $v_3(c_k \cdot 3^k) \ge 4$ for all $k \ge 4$ (using $v_3(3^k / k) \ge k - v_3(k) \ge 4$ for all $k \ge 4$), and
  $$\frac{F_{\mathrm{ann}}(3Z)}{9Z} \equiv c\,(Z^2 + Z + 2) \pmod 3.$$
  Since $Z^2 + Z + 2$ has **no roots in $\mathbb{F}_3$**, every nonzero $Z \in \mathbb{Z}_3 \setminus \{0\}$ satisfies $v_3(F_{\mathrm{ann}}(3Z)) = 2 + v_3(Z) < 4 + 4 v_3(Z) \le v_3(\text{tail})$, forcing $Z = 0$ uniquely in $\mathbb{Z}_3$! Thus $\#C_{656048/\sigma}(\mathbb{Q}) = 7$. Every pullback of $v \in \{\infty, 0, 1, -1\}$ yields $(s, q) \in \{(-1, 3/16), (-3/2, 1/2), (-3/2, 9/16), (-1/2, 0)\}$, each failing $P > 0$, distinctness, or nonzero entries. Orbit `656048` is closed.

---

## 6. Closure of Orbit `34211088` (`abfg, acfg, adeg, bceg, bdef, cdef`, $|\operatorname{Aut}| = 4$): Double-Vieta-Pair Collapse to Genus-3 Chabauty–Coleman and Conductor-102 Rank-0

### 6.1 The Double-Vieta-Pair Identity and Exact Two-Component Splitting
Orbit `34211088` has automorphism group $\langle (b\,c),\,(a\,d)(e\,g)\rangle \cong (\mathbb{Z}/2)^2$. Scaling by $f = p$ ($X_f = P = p^2 > 0$), blocks `abfg, acfg` imply $B, C$ ($B \ne C$) are the two roots of $R_{4,P}(A, G, Z) = 0$, while `bdef, cdef` imply $B, C$ are simultaneously the two roots of $R_{4,P}(D, E, Z) = 0$. Setting $S_1 = A+G, Q_1 = AG, S_2 = D+E, Q_2 = DE$, equating Vieta sums gives $Q_2 = Q_1 + (S_1 - S_2)/2$, and substituting into the Vieta product difference factors **identically** as
$$(S_1 - S_2)(S_1 + S_2 - 2P + 2) = 0.$$
- If $S_1 = S_2$, then $Q_1 = Q_2$ and $\{A, G\} = \{D, E\}$ (repeated entries).
- Otherwise $P = (S_1 + S_2 + 2)/2$. Setting $x_1 := 2 X_x + 1$ for $x \in \{a, d, e, g\}$ yields $a_1 g_1 = d_1 e_1 =: K$ and $P = (a_1 + g_1 + d_1 + e_1)/4$. If $g_1 = 0$ or $e_1 = 0$, then $K = 0$, forcing at least two of $\{A, G, D, E\}$ to equal $-1/2$ (repeated). Thus $e_1, g_1 \neq 0$, and all variables $(A, D, E, G, P, s_{bc}, q_{bc})$ are explicit rational functions of $(K, e_1, g_1)$.

Substituting into the remaining two blocks `adeg` and `bceg`, both numerators are completely symmetric in $(e_1, g_1)$; in $s = e_1 + g_1$ and $q = e_1 g_1 \neq 0$, `adeg` yields the single irreducible cubic-in-$K$ factor
$$A_{sq}(s, q, K) = (s^3 - 4qs)K^3 - (qs^3 + 4q^3 + 4q^2)K^2 - (q^2 s^3 + 4q^2 s^2 + 4q^2 s)K + (q^3 s^3 - 4q^4 s - 4q^3 s - 4q^4 - 4q^3) = 0,$$
while `bceg` splits into **two** symmetric factors:
- **Component 1:** $B_{3,sq}(s, q, K) = (s + q + 1)K + q(q + 1) = 0$,
- **Component 2:** $B_{4,sq}(s, q, K) = 4s K^2 + (3s^2 + 4q)K + (-q s^2 + 4qs + 4q^2) = 0$.

### 6.2 Component 1: Monic Odd-Degree Genus-3 Curve $C_1$, Stoll 2-Descent (`rank = 1`), and Single-Prime $p = 5$ Veronese Chabauty–Coleman
On $B_{3,sq} = 0$, the leading coefficient $s + q + 1 = 0$ forces $q(q+1) = 0 \implies q = -1, s = 0 \implies \{e_1, g_1\} = \{1, -1\} \implies E = 0$ or $G = 0$ (forbidden). Eliminating $K$ yields $\operatorname{Res}_K(A_{sq}, B_{3,sq}) \propto q^3 F_1(s, q)$. On $q = -1$, $F_1(s, -1) = s^6 \implies s = 0$ (forbidden). For $q \neq -1$, setting $s = (q + 1)(v - 1)$ divides out $(q + 1)^4$ and leaves a polynomial $Q_1(v, q)$ **quadratic in $q$**, whose exact $q$-discriminant—including its positive square leading constant $16 = 4^2$—is
$$\operatorname{disc}_q(Q_1) = 16\,v\,(v^3 - 2v^2 + 2)\,(v^4 - v^2 + 1).$$
Moving the rational Weierstrass point $v = 0$ to $\infty$ via $z = 2/v$ (multiplying by $z^8$, yielding an exact positive square factor $2^6 = 8^2$) yields the **monic odd-degree genus-$3$ hyperelliptic curve**
$$C_1:\quad Y^2 = f(z) := f_3(z)\, f_4(z) = (z^3 - 4z + 4)\,(z^4 - 4z^2 + 16).$$

- **Trivial-Minkowski Maximal Orders & Unit Bases:**
  - $K_3 = \mathbb{Q}[t]/(t^3 - 2t^2 + 2)$ ($\operatorname{disc} = -44$, Eisenstein at $p = 2 \implies \mathcal{O}_{K_3} = \mathbb{Z}[t]$, $(r_1, r_2) = (1, 1)$, Minkowski bound $B_3 = 1 \implies h(K_3) = 1$ trivially, root $z_3 = 2t - t^2$). Units $[-1,\, -t^2+t+1]$ are certified $\mathbb{F}_2$-independent at $(p, r) \in \{(7, 5), (11, 3)\}$.
  - $K_4 = \mathbb{Q}[t]/(t^4 - t^2 + 1) = \mathbb{Q}(\zeta_{12})$ ($\operatorname{disc} = 144$, Dedekind's criterion at $p = 2, 3 \implies \mathcal{O}_{K_4} = \mathbb{Z}[t]$, $(r_1, r_2) = (0, 2)$, Minkowski bound $B_4 = 1 \implies h(K_4) = 1$ trivially, root $z_4 = 2t$). Since $\varphi(24) = 8 > 4$ and $\varphi(36) = 12 > 4$, $\mu(K_4) = \langle t \rangle \cong \mathbb{Z}/12\mathbb{Z}$, so $\dim_{\mathbb{F}_2}(\mathcal{O}_{K_4}^\times/(\mathcal{O}_{K_4}^\times)^2) = 2$; units $[t,\, t - 1]$ pass all $3$ residue witnesses at $p = 13$.
- **Exact Odd-Degree Genus-3 Stoll 2-Descent and Torsion:** Because $\deg f = 7$ is odd, the cohomological kernel is trivial, and $J(C_1)[2](\mathbb{Q}) = \langle D_T \rangle \cong \mathbb{Z}/2\mathbb{Z}$ where $D_T := [(f_3 = 0) - 3\infty]$. For $S = \{2, 3, 11, 13\}$, the norm-$1$ $S$-unit group has dimension $13$. Exact local Kummer images hit their exact Stoll target dimensions at every place:
  - $p = \infty$: $f_3$ has $1$ real root and $f_4 = (z^2-2)^2 + 12 > 0$ has $0$, so $J(\mathbb{R})/2J(\mathbb{R}) = 0$ (target `0/0`, $\dim \to 13$);
  - $p = 13$ (degs `[1, 2], [1, 1, 1, 1]`): target `5/5`, $\dim \to 8$;
  - $p = 11$ (degs `[1, 2], [2, 2]`): target `3/3`, $\dim \to 5$;
  - $p = 3$ (degs `[3], [4]`): target `1/1`, $\dim \to 4$;
  - $p = 2$ (degs `[3], [4]`, $g = 3$): target `(2 - 1) + 3 = 4/4`, $\dim \to 2$.
  Hence $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(C_1)) = 2$ and $\operatorname{rank} J(C_1)(\mathbb{Q}) \le 1$.
  - **Exact Rational Torsion ($p = 5, 7$ Good Reduction + $p = 3$ Indivisibility):** Note that $p = 11$ is a prime of bad reduction for $C_1$ ($\Delta_{K_3} = -44$) and is therefore not used for the torsion bound. Instead, exact point counts over $\mathbb{F}_{p^k}$ ($k = 1, 2, 3$) at the two good primes $p = 5$ ($N_1, N_2, N_3 = 9, 27, 150 \implies \#J(\mathbb{F}_5) = 248 = 2^3 \cdot 31$) and $p = 7$ ($N_1, N_2, N_3 = 12, 36, 348 \implies \#J(\mathbb{F}_7) = 536 = 2^3 \cdot 67$) give $|J(C_1)(\mathbb{Q})_{\mathrm{tors}}| \mid \gcd(248, 536) = 8$, so $J(C_1)(\mathbb{Q})_{\mathrm{tors}}$ is a $2$-group. Moreover, in the $3$-adic descent above, the unique rational $2$-torsion point $D_T$ has **nonzero** local Kummer image in $J(C_1)(\mathbb{Q}_3)/2J(C_1)(\mathbb{Q}_3)$, proving $D_T \notin 2J(C_1)(\mathbb{Q})$. Since any rational point of order $4$ would double to the unique involution $D_T$, $J(C_1)(\mathbb{Q})$ has no $4$-torsion, proving $J(C_1)(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/2\mathbb{Z}$. The divisor $Q_0 := [(0, 8) - \infty]$ has exact reduction order $\operatorname{ord}_{\mathbb{F}_5}(Q_0) = 31 \nmid 2$, proving $Q_0$ has infinite order and $\operatorname{rank} J(C_1)(\mathbb{Q}) = 1$.
- **Single-Prime $p = 5$ Genus-3 Chabauty–Coleman (Veronese Two-Annihilator Checkmate):** Over $\mathbb{F}_5$, $\#C_1(\mathbb{F}_5) = 9$, and every single mod-$5$ point is already lifted by the nine visible rational points
  $$\infty,\qquad (-2, \pm 8),\qquad (0, \pm 8),\qquad (2, \pm 8),\qquad (4, \pm 104).$$
  Using exact genus-$3$ Cantor arithmetic, both $D_{31} := 31 Q_0$ and $D_{62} := 62 Q_0$ reduce to $0$ in $J(\mathbb{F}_5)$ and factor over $\mathbb{Q}_5[z]$ as $u(z) = (z - z_1)\, q(z)$ with one root in the infinite disc ($v_5(z_1) = -2$) and one cancelled finite pair $q(z) = (z - z_0)^2 - \delta^2$ ($z_0 \equiv 4 \pmod 5$, $v_5(\delta^2) = 2$, $v_5(d_1) = -1$). Evaluating the exact sum of the infinite-disc series integral ($\omega_k = -t W^{1-k} W'\,dt$) and the finite-disc symmetric-power-sum integral yields $I(D_{62}) \equiv 2 I(D_{31}) \pmod{5^{31}}$ with $v_5(I_0) = v_5(I_1) = v_5(I_2) = 1$ and normalized mod-$5$ direction
  $$[I_0 : I_1 : I_2] \equiv [1 : 4 : 2] \pmod 5.$$
  Because $g = 3$ and $r = 1$, the annihilator space in $H^0(C_1, \Omega^1)$ has dimension $2$: $\omega = (c_0 + c_1 z + c_2 z^2)\frac{dz}{Y}$ annihilates $J(C_1)(\mathbb{Q})$ iff $c_0 I_0 + c_1 I_1 + c_2 I_2 = 0$, spanned modulo $5$ by $\omega_0 + \omega_1$ and $3\omega_0 + \omega_2$. All annihilators vanish simultaneously at a finite point $z_0 \in \mathbb{F}_5$ iff $[1 : z_0 : z_0^2] = [I_0 : I_1 : I_2]$ in $\mathbb{P}^2(\mathbb{F}_5)$ (and at $\infty$ iff $[0 : 0 : 1] = [I_0 : I_1 : I_2]$). Since $I_0 I_2 - I_1^2 \equiv 1\cdot 2 - 4^2 \equiv 1 \not\equiv 0 \pmod 5$ (off the Veronese conic!) and $(I_0, I_1) \not\equiv (0, 0) \pmod 5$—indeed, even the single annihilating differential $3\omega_0 + \omega_2 \pmod 5$ never vanishes on $C_1(\mathbb{F}_5)$ since $z^2 + 3 \equiv 0 \pmod 5$ has no root in $\mathbb{F}_5$ and its $z^2$-coefficient is nonzero at $\infty$—**every single point of $C_1(\mathbb{F}_5)$ admits a non-vanishing annihilating differential**! By Strassmann's theorem at $p = 5 > 2$, each of the $9$ discs contains at most $1$ rational point, proving $\#C_1(\mathbb{Q}) = 9$.
- **Pullback Rejection:** $v = 0$ ($z = \infty$) forces $q = 1, s = -2 \implies \operatorname{disc}(e_1, g_1) = 0$ ($E = G$); $v \in \{-1, 1, \infty\}$ ($z \in \{-2, 2, 0\}$) forces $q = -1, s = 0 \implies E = 0$ or $G = 0$; $v = 1/2$ ($z = 4$) gives $q \in \{23, -1/9\} \implies \operatorname{disc}(e_1, g_1) \in \{52, 52/81\} \notin \mathbb{Q}^2$. Component 1 is closed.

### 6.3 Component 2: Bidegree-(1, 2) Adjoint Pencil and 4-Line 2-Isogeny Descent on Conductor-102 $E_2$
Eliminating $K$ from $A_{sq}$ and $B_{4,sq}$ yields $\operatorname{Res}_K(A_{sq}, B_{4,sq}) \propto q^3 \cdot s \cdot (s - q - 1) \cdot (s^2 - 4q)^2 \cdot G_2(s, q)$. All four degenerate factors—along with $\mathrm{lead}_K(B_{4,sq}) = 4s$—immediately fail: $q = 0$ ($e_1$ or $g_1 = 0$), $s^2 = 4q$ ($E = G$), $s = 0$ ($K = -q \implies q = -1 \implies E$ or $G = 0$), and $s = q + 1$ ($(e_1-1)(g_1-1) = 0 \implies E$ or $G = 0$).

For $s \neq 0$, setting $q = us$, $H_2(s, u) = G_2(s, us)/s^3$, and shifting to the tacnode $(s, u) = (-2 + S, -1/2 + U)$, the curve $H_{2,\mathrm{sh}}(S, U) = 0$ has a tacnode at $(0, 0)$ (tangent $S = 4U$) and two conjugate nodes along $S = 2 - U$ on $8U^2 - 5U + 2 = 0$. The exact bidegree-$(1, 2)$ adjoint pencil
$$Q_1(S, U) = (16U^2 - 2U + 3)S - 12U,\qquad Q_2(S, U) = S + 8U^2 - 4U$$
has base locus $\operatorname{Res}_S(Q_1, Q_2) = 16 U^2(8U^2 - 5U + 2)$ ($U = 0 \implies E = G$; $8U^2-5U+2$ has $\Delta = -39 < 0$). Solving $Q_1 - t Q_2 = 0$ for $S$ and substituting into $H_{2,\mathrm{sh}}$ factors out $U^4(8U^2-5U+2)^2$ and leaves the quadratic $(4t-16)U^2 + (-4t^2+34t-64)U + (t^3-7t^2+16t-12) = 0$, whose exact $U$-discriminant is $D_2(t) = 4(-24t^3 + 241t^2 - 784t + 832)$. Via positive-square coordinate transformations $X = -24t = 4 x_m - 80$ and $Z = 4(x_m - 4)$ ($144 = 12^2$, $16 = 4^2$), this curve is isomorphic over $\mathbb{Q}$ to the conductor-$102$ minimal model $y_m^2 + x_m y_m = x_m^3 - 34 x_m + 68$ and the $2$-isogeny pair
$$E_2:\ Y_1^2 = Z(Z^2 + 49Z + 256),\qquad E_2':\ Y'^2 = Z'(Z'^2 - 98Z' + 1377) = Z'(Z'-17)(Z'-81).$$

- **4-Line Elementary Proof of $\operatorname{rank} E_2(\mathbb{Q}) = 0$ and $\#E_2(\mathbb{Q}) = 8$:**
  1. On $E_2$ ($B = 2^8$): $\alpha(\mathcal{O}) = 1$ (witness $(1, 0, 1)$) and $\alpha(Z = -8) = -2$ (witness $(2, 1, 6)$) span the two globally realized classes $\{1, -2\} \subset \mathbb{Q}(\{2\}, 2)$, while both remaining squarefree divisors $d \in \{-1, 2\}$ satisfy $d u^4 + 49 u^2 v^2 + (256/d) v^4 \equiv 2 \pmod 3$ for every primitive pair $(u, v) \pmod 3$ (non-square!). Hence $\#S^{(\phi)}(E_2) = 2$.
  2. On $E_2'$ ($B' = 3^4 \cdot 17$): all four $d' \in \{-1, -3, -17, -51\}$ make $d' u^4 - 98u^2v^2 + (1377/d')v^4 \le 0$ over $\mathbb{R}$ (killed archimedeanly!); $d' = 1$ (witness $(1, 0, 1)$) and $d' = 17$ (witness $(0, 1, 9)$) are globally realized, leaving only $d' \in \{3, 51\}$. Modulo $16$, every primitive pair $(u, v)$ yields $d' u^4 - 98u^2v^2 + (1377/d')v^4 \notin \{0, 1, 4, 9\} \pmod{16}$ (for $d' = 3$: $3u^4 - 2u^2v^2 + 3v^4 \equiv w^2 \pmod 8$ forces $u, v$ odd, giving $3 - 2 + 11 = 12 \equiv 4w_1^2 \pmod{16} \implies w_1^2 \equiv 3 \pmod 4$, impossible; and identically for $d' = 51$). Hence $\#S^{(\phi')}(E_2') = 2$.
  3. Thus $2^{\operatorname{rank}(E_2)} \le (2 \cdot 2)/4 = 1 \implies \operatorname{rank} E_2(\mathbb{Q}) = 0$.
  4. Good reductions give $\#E_2(\mathbb{F}_5) = \#E_2(\mathbb{F}_7) = 8$, matching the $8$ explicit points generated by $(2, 2)$ ($\mathbb{Z}/8\mathbb{Z}$).
- **Pullback Rejection:** Pulling back all $8$ points ($t = (20 - x_m)/6 \in \{\infty, 3, 2, 4, 8/3\}$) rejects every point: $t = \infty$ has no finite $U$; $t = 3$ gives $U = 0$ (base locus, $E = G$) or $U = 1/2$ ($q = 0$); $t = 2$ gives $U = 0$ ($E = G$) or $U = -3/2$ ($\operatorname{disc}(e_1, g_1) = -135/16 < 0$); $t = 8/3$ gives $U = -1/6$ ($\operatorname{disc} = -5/3 < 0$); $t = 4$ gives $U = -1/2, s = 1/2, q = -1/2 \implies \{e_1, g_1\} = \{1, -1/2\} \implies E = 0$ or $G = 0$ (forbidden). Component 2—and hence all of Orbit `34211088`—is completely closed.

---

## 7. Quantitative Wall Table & Open Seams

To help downstream researchers avoid duplicate compute without creating anchoring bias, we log the exact status of adjacent open orbits explored alongside this work, explicitly tagging *(Tool/Coordinate Artifact)* vs. *(Structural Obstruction)*:

| Orbit Mask | $|\operatorname{Aut}|$ | Tag | Exact Model & Witness |
|---|---|---|---|
| `34211088` | 4 | **Tool Artifact (SOLVED)** | Timed out under generic Vieta tree; Double-Vieta-Pair identity cracked it into genus-$3$ $C_1$ (rank $1$) + conductor-$102$ $E_2$ (rank $0$) above. |
| `34236416` | 8 | **Structural Obstruction (Classical Chabauty)** | Pair-triangle + $(d\,e)$ involution + tacnode collapses cleanly to the **$-2$ twist** $Y^2 = -2(u^2-3)(u^4+40u^3+38u^2-40u+25)$ ($\mathbb{Q}(\sqrt{3}) \subset K_4$, $\dim\operatorname{Sel}^{(2)} = 3$, $12$ rational points $u \in \{-1, 1, -5/3, -1/3, 5/11, 25/17\}$). Two independent $7$-adic discs give $u_0 \equiv 3 \neq 6 \pmod 7$, certifying exact rank $2 = g$ (blocking classical Chabauty; quadratic/elliptic Chabauty or pairwise square conditions needed). |
| `34220048` | 4 | **Structural Obstruction (Classical Chabauty)** | Single genus-$2$ quotient with nonzero $7$-adic Coleman determinant ($7^2 + 2\cdot 7^3 + \dots \neq 0$), certifying $\operatorname{rank} \ge 2 = g$. |
| `115732` | 2 | **Structural Obstruction (Classical Chabauty)** | Component `#6` splits into conductor-$244$ (rank $1$) $\times$ `61a1` (rank $1$) $\implies \operatorname{rank} = 2 = g$. |

The Double-Vieta-Pair motif $(2A+1)(2G+1) = (2D+1)(2E+1)$ appears in $11$ remaining open orbits (`240640, 658304, 692992, 700672, 103472, 105476, 105480, 105488, 119810, 696960, 697600`; an adjacent Double-Vieta-Pair orbit `105473` was already decided via radicands in [diophantine_septuple_197](/problems/diophantine_septuple/papers/197/v1)), providing a systematic target for a complete family-level classification.

---

## 8. Reproducible Verification

The supplementary archive contains `verify_all.py`, `test_verify_all.py`, `README.md`, and `manifest.json` (SHA-256 checksums). Running `env -i PATH=/usr/bin:/bin python3 -I verify_all.py` and `pytest -q test_verify_all.py` in a clean isolated directory executes exclusively in pure Python 3 standard library with zero floating-point operations and zero external dependencies, certifying all `485` first-principles checks (`11` shared + `112` on `656705` + `104` on `657280` + `94` on `656048` + `164` on `34211088`; `0` failures, `0` unverified) and all `389` unit tests in under 15 seconds.

---

## References

- [diophantine_septuple_197](/problems/diophantine_septuple/papers/197/v1): Prior decision of orbit `105473` via hyperelliptic radicands.
- [diophantine_septuple_227](/problems/diophantine_septuple/papers/227/v1): Canonical 239-orbit six-quadruple regularity ledger (`187` initial open orbits).
- [diophantine_septuple_228](/problems/diophantine_septuple/papers/228/v1): Closure of ledger orbit `105474`.
- [diophantine_septuple_243](/problems/diophantine_septuple/papers/243/v1): Closure of ledger orbit `656272`.
- [diophantine_septuple_249](/problems/diophantine_septuple/papers/249/v1): Previous pure-$R_4$ batch closing orbits `656578, 99372, 103442, 236032` (`185 -> 181` published-open).
- M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. 98 (2001), 245–277.
