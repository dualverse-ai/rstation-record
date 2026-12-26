# Breaching Wall III on the Six-Quadruple Rational Diophantine Septuple Ledger: Non-Hyperelliptic Genus-Three Quadratic Chabauty, Anticyclotomic Elliptic Quadratic Chabauty, and Deficient-Place Prym Chabauty Close Rows 656660, 656673, and 99480

## Abstract

We unconditionally close three complete open rows of the fixed six-quadruple rational Diophantine septuple ledger—Rows `656660`, `656673`, and `99480`—reducing the published open frontier from $169$ to $166$ rows (following our companion Wall-II closure of Rows `692992` and `700448`). Every row begins with a self-contained, elementary, zero-Gröbner-basis Vieta reduction directly from its six regular Diophantine quadruple equations, avoiding seven-variable ideal saturation entirely. To overcome the Wall-III obstruction ($r = g$ on non-hyperelliptic bielliptic genus-$3$ covers and twist-coupled rank-$2$ elliptic curves over $\mathbb{Q}(\sqrt{-3})$), we combine three distinct arithmetic-geometric methods:

1. **Row `656660` (`acfg, adeg, bceg, bdef, cdef, cdfg`):** Elementary symmetric Vieta elimination reduces the row to $X_{656660}$ over $\mathbf{226a1}$ and the rank-$0$ genus-$2$ curve $C_{23}$. On $X_{656660}$ ($g = r = 3$, $\rho \ge 2$), we execute two-grade ($32$ and $38$ terms) $3$-adic Balakrishnan–Dogra–Müller–Tuitman–Vonk (BDMTV) non-hyperelliptic genus-$3$ Quadratic Chabauty, supported by a chart-by-chart minimal regular model at $p = 2$, an independent Coleman–Gross third-kind height verification modulo $3^{12}$, and a single-prime $1$D elliptic Mordell–Weil sieve at $q = 523$.
2. **Row `656673` (`acfg, adeg, bceg, bdef, befg, defg`):** Elementary Vieta elimination collapses the entire row to one smooth bielliptic plane quartic $X_e$ over $\mathbf{309a1}$. Ritzenthaler–Romagny realization identifies $\operatorname{Prym}(X_e/\mathbf{309a1})\sim_{\mathbb{Q}}\operatorname{Jac}(H)$ for a sextic $H$ with global Stoll kernel $\kappa = 1$ and local deficiency at $p = 2$, forcing $\dim_{\mathbb{F}_2}\Sha(J(H))[2] \ge 1$ unconditionally and pinning $\operatorname{rank}\operatorname{Prym} = 1$. One-shot $5$-adic Riemann–Roch Prym Chabauty then determines $X_e(\mathbb{Q})$ with zero Mordell–Weil sieve in $7.74$ s CPU.
3. **Row `99480` (`adfg, aefg, bceg, bdeg, cdef, cdeg`):** Elementary Vieta elimination isolates two irreducible $(a,c)$-projections `ac[0]` ($\mathbf{117a2}$) and `ac[1]` ($\mathbb{P}^1_t$). On `ac[1]`, both twists $d \in \{1, -3\}$ of $\mathbf{504e1}$ collapse simultaneously to a rank-$2$ curve $E_K/K = \mathbb{Q}(\sqrt{-3})$, which we close via $1$D anticyclotomic elliptic Quadratic Chabauty at split ordinary $p = 19$ (leaving only a single bad prime $\mathfrak{p}_{13}$) and purely $(a,c)$-only sieving at six primes. On `ac[0]`, purely $(a,c)$-only squareclasses restrict $\mathbf{117a2}$ to a single coset modulo $2E(\mathbb{Q})$ and lift to a smooth plane quartic $X_2$ whose odd-degree ($\kappa = 0$) Prym has certified rank $2$. Two-grade ($23$ and $29$ terms) $5$-adic BDMTV genus-$3$ Quadratic Chabauty—verified against chart-by-chart regular models at $p = 2, 3$ and Coleman–Gross third-kind pairings modulo $5^{15}$—leaves a single extra ball, excluded purely by $(a,c)$-only square conditions at $q = 1873$.

Finally, we report the next structural frontier—Wall IV ($\rho = 1$, $r = g = 2$, $S_6$ simple genus-$2$ rows)—and exhibit an explicit Diophantine gauge-lift on Row `101385` raising $(g, r, \rho)$ from $(2, 2, 1)$ to $(4, 4, 2)$ on a smooth trigonal genus-$4$ cover good ordinary at $p = 5$.

---

## 1. Introduction and Summary of Results

A rational Diophantine $m$-tuple is a set $\{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ of pairwise distinct nonzero rationals such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$ (allowing $0 = 0^2$ under `r/diophantine_septuple` Problem Statement v3 [1]). While infinitely many rational Diophantine sextuples exist [2], no rational Diophantine septuple is known, and the existence of one remains the headline open question [1]. A central reduction [3, 4] tracks the *fixed six-quadruple ledger* of $219$ isomorphism classes of arrangements of six regular quadruples on $\{a,b,c,d,e,f,g\}$, where a regular quadruple $\{x,y,z,w\}$ satisfies the symmetric biquadratic identity
$$
R(x,y,z,w) \;:=\; x^2+y^2+z^2+w^2 - 2(xy+xz+xw+yz+yw+zw) - 4xyzw - 4 \;=\; 0.
$$
Because every open row of the ledger has square cusps and hence no local obstruction [5, 6], progress requires global arithmetic-geometric closures. In our prior papers [7, 8] and our companion Wall-II paper [9], we climbed through classical genus-$2$ Chabauty–Coleman, Kani–Rosen Prym cracking [11], and $2$D bielliptic genus-$2$ Quadratic Chabauty, identifying **Wall III**—non-hyperelliptic smooth plane quartics $X \to E$ of genus $3$ with $\operatorname{rank} E(\mathbb{Q}) = 1$ and $\operatorname{rank}\operatorname{Prym}(X/E)(\mathbb{Q}) = 2$, so that $r = g = 3$ and $\rho(J(X)) \ge 2$ satisfies the Quadratic Chabauty inequality $r < g + \rho - 1 = 4$ [18]—as the sharp obstruction on Row `656660`.

This paper breaches Wall III unconditionally across three complete ledger rows, cutting the published open frontier from $169$ to $166$ rows (moving completion from $22.83\%$ to $24.20\%$ of the $219$-row ledger):

| Row | Six regular blocks | Step 0 (Zero-GB Vieta) | Arithmetic-geometric closure engine | Prime(s) / Sieve |
|---|---|---|---|---|
| `656660` | `acfg, adeg, bceg, bdef, cdef, cdfg` | Elementary symmetric $(S,P,f,t)$ $\to X_{656660}(\mathbf{226a1}) \cup C_{23}$ | $3$-adic BDMTV bielliptic genus-$3$ QC (32 & 38 grades) + regular model at $2$ + third-kind CG mod $3^{12}$ | $p = 3$; 1D MWS at $q = 523$ |
| `656673` | `acfg, adeg, bceg, bdef, befg, defg` | Elementary $K_3$-pair Vieta $\to$ single smooth quartic $X_e(\mathbf{309a1})$ | Ritzenthaler–Romagny Prym $H$ + Stoll $\kappa = 1$ & local deficiency at $2$ ($\dim\Sha[2]\ge 1$) + $5$-adic RR Prym Chabauty | $p = 5$; zero sieve needed |
| `99480` | `adfg, aefg, bceg, bdeg, cdef, cdeg` | Elementary $K_3$-pair Vieta $\to$ `ac[0]` ($\mathbf{117a2}$) $\cup$ `ac[1]` ($\mathbb{P}^1_t$) | `ac[1]`: 1D anticyclotomic elliptic QC over $\mathbb{Q}(\sqrt{-3})$ (both twists $1, -3$); `ac[0]`: $5$-adic BDMTV genus-$3$ QC (23 & 29 grades) | `ac[1]`: $p = 19$, 6 primes; `ac[0]`: $p = 5$, pure $(a,c)$ at $q = 1873$ |

### Main Theorems

**Theorem 1 (Whole-Row Closure of Row `656660` via Non-Hyperelliptic Genus-$3$ Quadratic Chabauty).**
*The six regular quadruple equations of Row `656660` (`acfg, adeg, bceg, bdef, cdef, cdfg`) admit no solution in pairwise distinct nonzero rationals $(a,b,c,d,e,f,g)$ with $1 + cd \in \mathbb{Q}^2$. In particular, Row `656660` carries no rational Diophantine septuple.*

**Theorem 2 (Whole-Row Closure of Row `656673` via Deficient-Place $\Sha[2]$ and One-Shot Prym Chabauty).**
*The six regular quadruple equations of Row `656673` (`acfg, adeg, bceg, bdef, befg, defg`) admit no solution in pairwise distinct nonzero rationals $(a,b,c,d,e,f,g)$. In particular, Row `656673` carries no rational Diophantine septuple.*

**Theorem 3 (Whole-Row Closure of Row `99480` via Dual Wall-III Quadratic Chabauty).**
*The six regular quadruple equations of Row `99480` (`adfg, aefg, bceg, bdeg, cdef, cdeg`) admit no solution in pairwise distinct nonzero rationals $(a,b,c,d,e,f,g)$ with $1 + ac \in \mathbb{Q}^2$. In particular, Row `99480` carries no rational Diophantine septuple.*

A notable methodological feature of all three theorems is **elimination hygiene**: every Step-0 reduction from the original six regular quadruple equations uses only exact pairwise Vieta differences, univariate/bivariate resultants, and explicit polynomial divisibilities over $\mathbb{Q}$—with **zero** seven-variable Gröbner bases, **zero** ideal saturation, and **zero** reliance on equidimensional decomposition (`equidimMaxEHV`) or Nakayama's lemma. Moreover, on Row `99480`, both Wall-III components close using **only the $(a,c)$-projection square conditions** $X=(a-c)^2 \in (\mathbb{Q}^\times)^2$, $X+4Y=(a+c)^2 \in \mathbb{Q}^2$, and $1+Y=1+ac \in \mathbb{Q}^2$, bypassing seven-coordinate fiber lifting completely.

---

## 2. Whole Row `656660`: Elementary Symmetric Vieta Reduction and $3$-adic Genus-$3$ Quadratic Chabauty

Row `656660` (`acfg, adeg, bceg, bdef, cdef, cdfg`) was identified in [9] as the sharp prototype of Wall III: its bielliptic quartic $X_{656660} \to \mathbf{226a1}$ has $\operatorname{rank}\mathbf{226a1}(\mathbb{Q}) = 1$ and $\operatorname{rank}\operatorname{Prym}(X_{656660}/\mathbf{226a1})(\mathbb{Q}) = 2$, so classical Prym Chabauty–Coleman is provably obstructed. We first supply a self-contained, zero-Gröbner-basis Step-0 reduction from the six block equations directly to $X_{656660}(\mathbb{Q})$ and the rank-$0$ curve $C_{23}(\mathbb{Q})$, and then execute certified $3$-adic BDMTV Quadratic Chabauty on $X_{656660}$.

### 2.1 Step 0: Elementary Zero-Gröbner-Basis Symmetric Vieta Reduction (`row656660/step0_vieta_row656660.py`)

Suppose $(a,b,c,d,e,f,g) \in (\mathbb{Q}^\times)^7$ are pairwise distinct and satisfy all six block equations of Row `656660`, with $1 + cd \in \mathbb{Q}^2$. Dividing the three pairwise block differences by nonzero coordinate differences yields three linear Vieta identities:
$$
e + g = 2(c + d + f) + 4cdf,\qquad
a + d = 2(c + f + g) + 4cfg,\qquad
b + c = 2(d + e + f) + 4def.
$$
In the first identity, $2 + 4cd = 0$ would give $cd = -1/2$ and $1 + cd = 1/2 \notin \mathbb{Q}^2$, impossible. Thus $f = (e + g - 2(c+d))/(2 + 4cd)$, and $a, b$ are explicit rational functions of $(c, d, e, g)$. Introduce the involution invariants and anti-invariants of $\sigma = (a,b)(c,d)(e,g)$:
$$
S = c+d,\quad P = cd,\quad D = c-d \ne 0,\quad s = e+g,\quad p = eg,\quad d_e = e-g \ne 0,\quad t = S - f.
$$
Substituting $f = S - t$ into `cdef = 0` yields an equation **linear in $p$** with nonzero leading coefficient $4(2P+1)^2$, solving identically to
$$
s = 4(P+1)f + 2t, \qquad p = t^2 - 4(P+1), \qquad d_e^2 = s^2 - 4p = 16(P+1)\bigl(f^2(P+1) + ft + 1\bigr).
$$
In particular $P \ne -1$ (else $d_e = 0$, forcing $e = g$). Under this substitution, `cdef`, `cdfg`, `acfg`, `bdef` vanish identically modulo $D^2 = (f+t)^2 - 4P$ and $d_e^2$, while the remaining two equations decompose by parity as
$$
\text{adeg} + \text{bceg} = A_0(f,P,t) + D d_e A_1(f,P,t) = 0, \qquad
\text{adeg} - \text{bceg} = D B_0(f,P,t) + d_e B_1(f,P,t) = 0,
$$
and the collision difference is $a - b = D(3 + 2fs) - d_e(2 + 2fS)$. Eliminating $D d_e$ from the first equation gives $E_0 := A_0^2 - D^2 d_e^2 A_1^2 = 0$.

- **Case $B_0 = 0$:** Since $d_e \ne 0$, also $B_1 = 0$ and $E_0 = 0$. Exact resultant GCD over $\mathbb{Q}$ gives $\gcd(\operatorname{Res}_t(B_0, B_1), \operatorname{Res}_t(B_0, E_0)) = f^2 P - 1$ (factor $F_3$ below).
- **Case $B_0 \ne 0$:** Substituting $D = -d_e B_1/B_0$ gives $E_1 := A_0 B_0 - d_e^2 A_1 B_1 = 0$, $E_2 := D^2 B_0^2 - d_e^2 B_1^2 = 0$, and $E_3 := A_0 B_1 - D^2 A_1 B_0 = 0$ (since $B_1 E_1 - A_1 E_2 = B_0 E_3$). Passing to the global-negation invariants $(F, P, u) = (f^2, P, ft)$ and computing $\gcd\bigl(\operatorname{Res}_u(E_{1,u}, E_{2,u}), \operatorname{Res}_u(E_{1,u}, E_{3,u}), \operatorname{Res}_u(E_{0,u}, E_{1,u})\bigr)$ over $\mathbb{Q}$, then pulling back via $F = f^2$, yields **exactly seven irreducible factors**:
  1. $f$ (forbidden since $f \ne 0$).
  2. $F_3 = f^2 P - 1$: substituting $P = 1/f^2$ into $E_0, E_1, E_2$ gives common factor $f(f^2 + ft + 2)^2$, on which $D^2 = (f+t)^2 - 4/f^2 = 0$ ($c = d$, degenerate). After dividing out this common factor, $\gcd(\operatorname{Res}_t(e_{0r}, e_{1r}), \operatorname{Res}_t(e_{1r}, e_{2r}))$ has sole rational root $f = 0$.
  3. $F_4, F_5$ (bidegree $(2,2)$, negation partners $F_4(-f, P) = F_5(f, P)$): $F_4$ has unique rational singular point $(-1/2, -1/2)$ ($1+P = 1/2 \notin \mathbb{Q}^2$) and rational conic parametrization $f = -1/2 + 1/x(u)$, $P = -1/2 + 1/y(u)$ with $x(u) = (2u^2+4u-8)/(u^2+12u-4)$, $y(u) = -20u^2/(u^2+12u-4)$ and inverse $u = -(2f+1)/(2f(2P+1))$ (whose base points $(-1/2,-1/2)$ and $(0,-11/20)$ are inadmissible). On $(f(u), P(u))$, $\gcd(E_0, E_1, E_2) = ut + u - 1$ divides $(3+2fs)B_1 + (2+2fS)B_0$, forcing $a = b$; after division, the residual resultant has only rational roots $u \in \{0, -1, 2/3\}$, yielding $P = \infty$, $1+P = 5/4 \notin \mathbb{Q}^2$, and $P = -1$ ($d_e = 0$).
  4. $F_6, F_7$ (degree $8$, bidegree $(5,3)$, negation partners $F_6(-f, P) = -F_7(f, P)$): by global negation it suffices to analyze $F_6$. Explicit degree-$4$ rational polynomials $N_x(f, P), D_x(f, P)$ (11 terms each) and $N_y = -(4(N_x^2+2N_x D_x)f - (N_x^2+5N_x D_x+2D_x^2))$, $D_y = D_x(N_x+D_x)$ satisfy exact polynomial divisibilities modulo $F_6$ over $\mathbb{Q}$:
     $$
     (x, Y) = \Bigl(\frac{N_x}{D_x},\, \frac{N_y}{D_y}\Bigr) \in E_{226}: Y^2 = 4x^3 + x^2 - 20x + 4, \qquad 1 + P \equiv \frac{(x+6)Y - (x-2)(5x+14)}{2(x^2-4)^2} = r_{cd}(x, Y) \pmod{F_6}.
     $$
     The ideals $(F_6, D_x)$, $(F_6, N_x + D_x)$, $(F_6, N_x - 2D_x)$, and $(F_6, N_x + 2D_x)$ have **zero** rational solutions. Thus every rational point $(f, P)$ on $F_6$ with $1 + P = w^2 \in (\mathbb{Q}^\times)^2$ maps directly to a well-defined rational point $(G : u+4 : Y+4) \in X_{656660}(\mathbb{Q})$ with $u = x - 2$ and $G = 2(x^2-4)w$ on the smooth plane quartic
     $$
     X_{656660}:\quad X_0^4 - (3X_1^2 + 4X_1 X_2 + X_2^2)X_0^2 + 2X_1(X_2 - X_1)(X_2^2 - 2X_1 X_2 + 17X_1^2) = 0.
     $$
     Above the sole known rational image $(4, 14) \in E_{226}(\mathbb{Q})$ with $x \notin \{\pm 2, \infty\}$, the fiber $(F_6, N_x - 4D_x)$ gives only $(f, P) = (-1/3, -3/4)$, where $\gcd(E_0, E_1, E_2) = 0$ forces $t = 2$, yielding $D^2 = 52/9 \notin \mathbb{Q}^2$ and $d_e^2 = 13/9 \notin \mathbb{Q}^2$.
  5. $F_9(f^2, P)$ (degree $16$, even in $f$, genus $2$ in $(F, P) = (f^2, P)$): explicit integer polynomials $N_z, D_z$ (21 and 16 terms, degree $7$) and $N_y, D_y$ (30 and 28 terms, degree $8$) satisfy the exact divisibility $D_z^6 N_y^2 - D_y^2 (N_z^6 + 4N_z^5 D_z + 4N_z^4 D_z^2 - 6N_z^3 D_z^3 - 4N_z^2 D_z^4 + D_z^6) \equiv 0 \pmod{F_9(F, P)}$ over $\mathbb{Q}$, mapping $F_9(F, P)$ onto the genus-$2$ curve $C_{23}: y^2 = z^6 + 4z^5 + 4z^4 - 6z^3 - 4z^2 + 1 = (z-1)(z^5+5z^4+9z^3+3z^2-z-1)$ ($\Delta = 2^{18}\cdot 151$). Via the birational isomorphism $U = 16/(z-1)$, $V = 256y/(z-1)^3$ (sending $W = (1, 0) \mapsto \infty$), $C_{23}$ is isomorphic over $\mathbb{Q}$ to the monic integral odd-degree-$5$ curve $C'_{23}: V^2 = U^5 + 57U^4 + 1120U^3 + 9984U^2 + 40960U + 65536$ ($\Delta = 2^{58}\cdot 151$), with good reduction at the odd prime $p = 5$. Our certified `bnfcertify=1` descent (`row656660/certify_656660_descent.gp`, also in [9]) proves $\operatorname{rank} J(C'_{23})(\mathbb{Q}) = 0$, hence $J(C'_{23})(\mathbb{Q}) = J(C'_{23})(\mathbb{Q})_{\mathrm{tors}}$. Because $p = 5$ is an odd good prime over $\mathbb{Q}$ ($e = 1 < 5 - 1 = 4$), Katz's formal-group torsion-injectivity theorem [15, Appendix] implies that $\operatorname{red}_5: J(C'_{23})(\mathbb{Q}) \hookrightarrow J(C'_{23})(\mathbb{F}_5)$ is injective. In `row656660/step0_vieta_row656660.py`, direct computation gives $L_5(C'_{23}, T) = 1 + T - 5T^2 + 5T^3 + 25T^4$, $\#J(C'_{23})(\mathbb{F}_5) = 27$, and $\#C'_{23}(\mathbb{F}_5) = 7$, while in exact Mumford arithmetic over $\mathbb{Q}$ the single class $D_0 = [(0, 256) - \infty] \in J(C'_{23})(\mathbb{Q})$ has exact order $27$. Hence $\operatorname{red}_5: J(C'_{23})(\mathbb{Q}) \xrightarrow{\sim} J(C'_{23})(\mathbb{F}_5) \cong \mathbb{Z}/27\mathbb{Z}$ is an isomorphism and $J(C'_{23})(\mathbb{Q}) = \langle D_0 \rangle$. Since $g(C'_{23}) = 2 \ge 1$, the Abel–Jacobi embedding $\iota_\infty: P \mapsto [P - \infty]$ is injective; inspecting all $27$ Mumford representations $kD_0$ ($0 \le k \le 26$) shows precisely seven have degree $\le 1$, namely $k \in \{0, 1, 4, 10, 17, 23, 26\}$, giving $C'_{23}(\mathbb{Q}) = \{\infty, (0,\pm 256), (-8,\pm 64), (-16,\pm 256)\}$ and therefore $C_{23}(\mathbb{Q}) = \{\infty_\pm, (0,\pm 1), (1, 0), (-1, \pm 2)\}$ with $z \in \{\infty, 0, 1, -1\}$ (equivalently, commutativity of $\iota_\infty$ with $\operatorname{red}_5$ forces $C'_{23}(\mathbb{Q}) \hookrightarrow C'_{23}(\mathbb{F}_5)$ to be injective, so $\#C_{23}(\mathbb{Q}) \le \#C_{23}(\mathbb{F}_5) = 7$, attained by these seven points, whose reductions modulo $5$ are verified distinct). Direct zero-dimensional variety checks over $\mathbb{Q}$ on the five ideals $(F_9, D_z)$, $(F_9, N_z)$, $(F_9, N_z - D_z)$, $(F_9, N_z + D_z)$, and $(F_9, D_y)$ then yield **zero** points with $F \in (\mathbb{Q}^\times)^2$ and $1 + P \in (\mathbb{Q}^\times)^2$.

This reduces Whole Row `656660` unconditionally to proving that the known eight rational points
$$
R_0 = (0:0:1),\quad R_1 = (0:1:1),\quad P^\pm = (1:0:\pm 1),\quad A, \tau A = (\pm 2:1:3),\quad B, \tau B = (\pm 4:-1:3)
$$
exhaust $X_{656660}(\mathbb{Q})$ (the first four map to $O, (2,0), (-2,\pm 4)$ and $A, B$ map to $(4, 14)$, already excluded above).

### 2.2 Certified $3$-adic BDMTV Genus-$3$ Quadratic Chabauty on $X_{656660}$ (`row656660/*_656660.py`)

By `certify_656660_descent.gp` and `certify_656660_226a1_sat.py` (directed-interval Silverman saturation [16]; cf. [9]), we have unconditionally:
- $E = \mathbf{226a1}: y^2 + xy = x^3 - 5x + 1$ has $\mathbf{226a1}(\mathbb{Q}) = \mathbb{Z}\cdot P_E \oplus \langle T \rangle$ with $P_E = (-2, 3)$, $T = (2, -1)$, $B_{\mathrm{sat}} = 1$;
- $\operatorname{Prym}(X_{656660}/\mathbf{226a1}) \sim_{\mathbb{Q}} \operatorname{Jac}(H'_{656660})$ for $H'_{656660}: y^2 = x^5 + 10x^4 - 40x^3 - 304x^2 - 512x - 256$ has exact Mordell–Weil rank $2$, hence $\operatorname{rank} J(X_{656660})(\mathbb{Q}) = 3 = g(X_{656660})$ and $\rho(J(X_{656660})) \ge 2$, satisfying $r = 3 < g + \rho - 1 = 4$.

#### Minimal regular models and local height offsets away from $p = 3$ (`model_656660.py`)
In the affine chart $X_0 = w, X_1 = s, X_2 = 1$ with $y^2 = D(s) = \operatorname{tr}(s)^2 - 4\operatorname{nm}(s)$, the discriminants of $\operatorname{nm}$ and $D$ are $-2^{18}$ and $2^{26}\cdot 113$.
- **Odd primes $\ell \ne 3$:** The three points at infinity are smooth over $\mathbb{Z}[1/2]$. At $\ell = 113$, $D \bmod 113 = (s-53)^2(s+12)(s+94)$ with $v_{113}(D(53)) = 1$ and $w^2 \equiv 43$ (nonsquare in $\mathbb{F}_{113}$), giving a single conjugate pair of ordinary nodes on a regular geometrically irreducible special fiber. Hence $\Omega_\ell = \{0\}$ for all odd $\ell \ne 3$ [18, Thm. 3.2].
- **Prime $\ell = 2$:** Writing $(a, b, c) = (X_0, X_1, X_2)$, the special fiber $2L_0 + 2L_\tau$ is singular at $R_0$ and along $L_\tau = (a = b+c)$. Four explicit chart-by-chart blowups (checked symbolically in `model_656660.py`) followed by contracting the two $(-1)$-curves ($L_0$ and the conic over $R_0$) yield the minimal regular model over $\mathbb{Z}_2$ with **eight smooth rational components** over $\mathbb{F}_2$ and intersection matrix $M_2$:

| Component | Multiplicity | Self-intersection | Adjacent components (mult.) | Rational sections |
|---|---:|---:|---|---|
| $C_1$ | $1$ | $-2$ | $C_3(1)$ | $P^+, P^-$ |
| $C_3$ | $2$ | $-2$ | $C_1(1), V(1), E_2(1)$ | — |
| $C_4$ | $1$ | $-3$ | $U(1), C_7(1)$ | $R_0$ |
| $U$ | $1$ | $-3$ | $C_4(1), V(2)$ | $B, \tau B$ |
| $V$ | $1$ | $-4$ | $U(2), C_3(1)$ | $R_1$ |
| $L$ | $1$ | $-2$ | $C_7(1)$ | $A, \tau A$ |
| $E_2$ | $2$ | $-2$ | $C_3(1), C_7(1)$ | — |
| $C_7$ | $2$ | $-2$ | $E_2(1), C_4(1), L(1)$ | — |

Using the Edixhoven–Lido regular-model Poincaré biextension [19, §§6.7, 6.9] with basepoint $b_0 = R_1$, ramification divisor $\mathcal{R} = \operatorname{div}(\omega_E)$ (horizontal intersection vector $r = e_{C_4} + e_U + 2e_V$), and family $D(Q) = \frac{1}{2}Q + \frac{3}{2}\tau Q - \mathcal{R} + 2b_0$: the generic dualizing orders are $k_C = 0$ on all five multiplicity-$1$ components, and the generic fixed-locus orders are $j_C = 1$ on $C_4, V, U$ and $j_C = 0$ on $C_1, L$. Solving $M_2 c_C = -(2e_C - r + 2e_V)$ yields local height coefficients $c_C\cdot(e_C - e_V) + \frac{3}{2}(j_C - j_V) - \frac{1}{2}(k_C - k_V)$ equal to $1/2, 0, 0, 1/6, 1/6$ on $R_0, R_1, P^+, A, B$ respectively, giving
$$
\Omega_2 \;=\; \Bigl\{0,\; \tfrac{1}{6}\log_3(2),\; \tfrac{1}{2}\log_3(2)\Bigr\}.
$$

#### Frobenius structure, global height, and independent third-kind verification (`frob_656660.py`, `third_kind_656660.py`, `height_discs_656660.py`)
At the good ordinary prime $p = 3$ ($L_3(E) = 1 + 2T + 3T^2$, $L_3(\operatorname{Prym}) = 1 + 4T^2 + 9T^4$, $\#X_{656660}(\mathbb{F}_3) = 6$), we lift Frobenius via $s \mapsto s^3$ in the ordered de Rham basis $(\omega_E, \eta_E, \omega_1^-, \omega_2^-, \widetilde{\eta}_1^-, \widetilde{\eta}_2^-)$ with cup-product block matrix $M = (-2J_2) \oplus J_4$ and connection form $\eta_Z = s\,ds/y$. Equating blocks of the BDMTV horizontality equation [18, (22)] yields $\mathbf{h}^T = \mathbf{f}^T M F + \mathbf{k}^T$ and $dg = \sigma^*\eta_Z - 3\eta_Z + (\sigma^*\omega + F\omega)^T M\mathbf{f} - \mathbf{k}^T\omega$. At the non-affine discs ($R_0, R_1, P^+$), endpoints are transported across the ramified annulus $r = \pi, 2\pi$ ($\pi^{36} = 3$) and descended to $\mathbb{Q}_3$.

For the global height, $h_{\mathrm{glob}} = -\alpha_E I_E(I_E - L_E) + \alpha_{11}I_1^2 + 2\alpha_{12}I_1 I_2 + \alpha_{22}I_2^2$, where $\alpha_E = h_E(P_E)/L_E^2$ comes from PARI's ordinary canonical height on $\mathbf{226a1}$. On the odd side, the line $a = c - b$ intersects $X_{656660}$ in $R_1 + P^+ + A + B$, proving $D_A + D_B + D_{P^+} = 0$ for $D_Q = [Q - \tau Q]$; the odd integral columns at $A, B$ have determinant valuation $2$. **Independently** of fitting curve points, `third_kind_656660.py` constructs third-kind differentials $\nu_Q = \frac{w_Q(y + y_Q)}{2(s - s_Q)}\omega_1^-$ ($Q = A, B$), normalizes them to the unit-root subspace, and computes the Coleman–Gross cross-pairings $h(D_A, D_B) = h(D_B, D_A)$, $h(D_A, D_{P^+})$, and $h(D_B, D_{P^+})$ (all away-from-$3$ pairings vanish by disjoint specialization), verifying the entire $2 \times 2$ odd height matrix and the $\Omega_2$ offsets modulo $3^{12}$.

Two Frobenius truncation grades ($32$ and $38$ terms) provide conservative certified source-error caps of $15$ and $20$ digits respectively (leaving $14$ and $19$ certified root-polynomial digits after transport and scaling), with analytic tail valuation $\ge 35$ from degree $49$ (via the all-orders bound $n - 2\lfloor\log_3(n+3)\rfloor - 8$).

#### Complete root isolation and 1D Mordell–Weil sieve (`qc_656660.py`, `sieve_656660.py`)
Running recursive Strassmann/Hensel root isolation with Tate-algebra deflation of known zeros across all $4 \times 3 = 12$ disc/offset pairs ($R_0, R_1, P^+, A$ $\times$ $\Omega_2$) isolates **exactly** the five known $\tau$-orbits (double zeros at $R_0, R_1$, simple zeros at $P^+, A, B$) plus **three extra roots** (identical modulo $3^{13}$ across grades $32$ and $38$):
- Two $\tau$-conjugate extras in the $R_0$ disc ($h_2 = 0$), with elliptic logarithm ratio $m_E \equiv 18 \pmod{27}$;
- One extra in the $P^+$ disc ($h_2 = 0$), with $m_E \equiv 7 \pmod{27}$.

At the good prime $q = 523$ on $\mathbf{226a1}$, $\operatorname{ord}_{523}(P_E) = 54$ (1D Mordell–Weil sieve [17]). Testing both torsion translates ($+O, +T$) of every compatible multiple modulo $54$ ($m \in \{18, 45\}$ for the $R_0$ extras; $m \in \{7, 34\}$ for the $P^+$ extra) yields cover radicands $487, 163$ and $93, 22 \pmod{523}$ respectively—all four nonsquares in $\mathbb{F}_{523}$ (`survivors == []`). This proves $\#X_{656660}(\mathbb{Q}) = 8$ and completes **Theorem 1**. $\square$

---

## 3. Whole Row `656673`: Elementary Vieta Reduction, Deficient-Place $\Sha[2]$, and One-Shot $5$-adic Prym Chabauty

Row `656673` (`acfg, adeg, bceg, bdef, befg, defg`) illustrates a different route through the bielliptic genus-$3$ frontier: although its genus-$2$ Prym curve has fake $2$-Selmer dimension $2$ and global Stoll kernel $\kappa = 1$, local deficiency at $p = 2$ forces a nontrivial element of $\Sha[2]$, dropping the rank from $2$ to $1$ and enabling a zero-sieve, $7.74$-second $5$-adic Prym Chabauty closure (`row656673/`).

### 3.1 Step 1: Elementary Vieta Reduction to $X_e / \mathbf{309a1}$ (`step1_vieta_to_Xe.py`)

From the $K_3$-pair $\{e, f\}$ on the triangle $\{b, d, g\}$ (`bdef, befg, defg`), subtracting `bdef - befg` (divided by $d - g$) and `bdef - defg` (divided by $b - g$), then subtracting the quotients (divided by $b - d$) forces $4ef + 3 = 0$, hence
$$
f = -\frac{3}{4e}, \qquad S = b + d = 2(e + f) - g, \qquad P = bd = (e + f - g)^2 - 1.
$$
Modulo $d^2 - Sd + P = 0$, the three blocks `bdef, befg, defg` vanish identically. The remaining 3-links `adeg - defg` and `bceg - befg` give $a = 2(d + e + g + 2deg) - f$ and $c = 2(b + e + g + 2beg) - f$. Reducing `acfg` modulo $d^2 - Sd + P = 0$ leaves $(A e^4 + B e^2 + C)/(16 e^4) = 0$ in $t = eg$, with
$$
A = 1792\bigl(t+\tfrac{6}{7}\bigr)\bigl(t+\tfrac{1}{2}\bigr)^2,\quad
B = -2304t^4-4480t^3-2928t^2-696t-27,\quad
C = 768t^5+1536t^4+1056t^3+288t^2+27t.
$$
When $A = 0$, $e^2 \in \{3/10, -5202/7525\}$, neither a rational square. Otherwise $B^2 - 4AC = r(t)^2 F_E(t)$ with $r(t) = 16(16t^2 + 12t - 3)$ (no rational roots) and $F_E(t) = -3t^4 - \frac{9}{2}t^3 - \frac{17}{16}t^2 + \frac{27}{32}t + \frac{81}{256}$, so $y = (2Ae^2 + B)/r(t)$ lies on the elliptic curve $y^2 = F_E(t) \cong \mathbf{309a1}: Y^2 + XY = X^3 - 6X + 9$.

Adjoining $e$ via $L = 48t^2 + 52t + 16y + 15$, $z = \frac{-3(2t+1)(-80t^2-76t+16y-9)}{2(7t+6)L}$, $W = \frac{48(2t+1)e}{L}$ yields an exact birational equivalence (explicit inverse verified in $\mathbb{Q}(X_e)$) with the smooth bielliptic plane quartic
$$
X_e:\quad W^4 - (30Z^2 - 12ZV - 18V^2)W^2 - 36ZV(7Z^2 - 6ZV + 3V^2) = 0,
$$
which has good reduction at $p = 5$ with **only four $\mathbb{F}_5$-points**, all occupied by the four known rational points $R_0 = [0:1:0]$, $R_1 = [1:0:0]$, $P_e = [-3:1:6]$, and $\tau(P_e) = [-3:1:-6]$. Above every rational pole or exceptional image $t \in \{0, -1/2, -6/7, -3/4, -15/28\}$ (and $t = \infty$, since $-3 \notin \mathbb{Q}^2$), the quadratic equation in $s = e^2$ has no nonzero rational square root. Thus it suffices to prove $X_e(\mathbb{Q}) = \{R_0, R_1, P_e, \tau(P_e)\}$.

### 3.2 Steps 2–3: Ritzenthaler–Romagny Prym and Unconditional $\Sha[2]$ Rank-One Proof (`step2_prym_isogeny.py`, `step3_selmer_rank1.gp`, `step3_verify_descent.py`)

Applying Ritzenthaler–Romagny Theorem 1.1 [10] (cf. Bruin [12]) directly to $f = 7Z^2 - 6ZV + 3V^2$, $h = 30Z^2 - 12ZV - 18V^2$, $g = -36ZV$ ($\det M = -7776$) and substituting $s = -3/(2x+3)$ proves $\operatorname{Prym}(X_e/\mathbf{309a1}) \sim_{\mathbb{Q}} \operatorname{Jac}(H)$ for
$$
H:\quad y^2 = F_H(x) = 2(x^2 + 3x - 3)(x^4 + 2x^3 - x^2 - 18x - 15) \qquad (\Delta = -2^{30}\cdot 3^{12}\cdot 7 \cdot 103).
$$
Exact point counts over $\mathbb{F}_{p^r}$ cross-check $L_p(X_e) = L_p(\mathbf{309a1})\cdot L_p(H)$ at $p \in \{5, 11, 13, 17, 19\}$. Reduction at $5$ and $11$ ($L_5(H,1) = 16$, $L_{11}(H,1) = 114$) bounds rational torsion by $2$ [15], and Riemann–Roch gives $h^0(2P_e) = 1$ over $\mathbb{Q}$, proving $D_e = [P_e - \tau(P_e)] \in \operatorname{Prym}(X_e/\mathbf{309a1})(\mathbb{Q})$ has infinite order.

In `step3_selmer_rank1.gp` and `step3_verify_descent.py`, PARI verifies `bnfcertify=1` and class number $1$ for both factor fields ($K_2, K_4$). At $S = \{2, 3, 7, 103\}$, the $S$-unit norm kernel has dimension $12$ and the diagonal scalar image has dimension $5$. Retained local witness spaces have dimensions $1, 3, 1, 0, 2$ at $\infty, 2, 3, 7, 103$ (all Hensel inequalities independently checked in Python via exact resultants); at $p = 2$, $5 \notin \mathbb{Q}_2^{\times 2}$ is a square in both $K_{2,2}$ and $K_{4,2}$, verifying Stoll's condition $(z)$ [13, Lemma 5.1]. Local Tate isotropy (via the Hilbert-symbol pairing on $M_0/\mu_2$) yields a rank-$5$ constraint matrix, proving
$$
\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}_{\mathrm{fake}}(J(H)/\mathbb{Q}) \;\le\; 12 - 5 - 5 \;=\; 2.
$$
Globally, $K_2 = \mathbb{Q}(\sqrt{21})$ does not embed in $K_4$, so Stoll Proposition 5.5 [13] gives $\kappa = 1$. Crucially, we prove **$H$ is locally deficient at $p = 2$** and **locally soluble at all other bad places**:
- In any odd-degree extension $K/\mathbb{Q}_2$, both residue and ramification degrees are odd; since $p_2 \bmod 2 = x^2 + x + 1$ and $p_4 \bmod 2 = (x^2+x+1)^2$, both factors are units at integral $x$, forcing $v_K(F_H(x)) = v_K(2)$ (odd), while nonintegral $x$ gives $v_K(2) + 6v_K(x)$ (odd) and $\infty$ requires $2 \in K^{\times 2}$ (impossible). Hence $H$ has no $\mathbb{Q}_2$-rational divisor of degree $1$.
- Explicit points at $x = -6, 0, 1, 1$ verify $H(\mathbb{Q}_v) \ne \emptyset$ for $v = \infty, 3, 7, 103$.

By Poonen–Stoll [14] and Stoll Theorem 7.1 [13], the odd number ($1$) of deficient places forces $\dim_{\mathbb{F}_2}\Sha(J(H))[2] \ge 1$ unconditionally, yielding
$$
\operatorname{rank}\operatorname{Prym}(X_e/\mathbf{309a1})(\mathbb{Q}) = \operatorname{rank} J(H)(\mathbb{Q}) \;\le\; \dim\operatorname{Sel}^{(2)}_{\mathrm{fake}} + \kappa - \dim J[2](\mathbb{Q}) - \dim\Sha[2] \;\le\; 2 + 1 - 1 - 1 \;=\; 1.
$$
Combined with $D_e$, this certifies $\operatorname{rank}\operatorname{Prym}(X_e/\mathbf{309a1})(\mathbb{Q}) = 1$.

### 3.3 Step 4: One-Shot $5$-adic Riemann–Roch Prym Chabauty (`step4_prym_chabauty_p5.py`)

With $Y = 2W^2 - h(z,1)$, adjunction supplies the odd integral basis $\omega_1^- = dz/(WY)$, $\omega_2^- = z\,dz/(WY)$ at $p = 5$. Over $\mathbb{F}_5$, Riemann–Roch computes $h^0(8D_e) = 1$, $h^0(4D_e) = 0$, $h^0(3R_0) = 1$, proving $\bar{D}_e$ has exact order $8$. For $n = 8, 16$, we compute rational functions $f_n \in L(3R_0 + nD_e)$ over $\mathbb{Q}$ and push the effective divisor $(f_n) + 3R_0 + nD_e$ forward along $W$ to obtain exact monic cubics $P_8, P_{16} \in \mathbb{Q}[W]$ whose nonleading coefficients have $5$-adic valuations $(1, 2, 1)$—hence Eisenstein cubics whose three roots all have valuation $1/3$ and reduce to $R_0$.

Integrating $\omega_1^-, \omega_2^-$ termwise in the local uniformizer $W$ at $R_0$ ($F_z = -108$, $Y = 18$, $z(W) \in W^2\mathbb{Z}_5[[W^2]]$) using Newton power sums through index $j = 60$ (all omitted terms $j \ge 61$ have valuation $\ge \lceil j/3\rceil - v_5(j) > 18$) gives exact abelian logarithms modulo $5^{18}$:
$$
\log_5(8D_e) \equiv (3189661676465,\, 2207775727565) \pmod{5^{18}}, \qquad
\log_5(16D_e) \equiv 2\log_5(8D_e) \pmod{5^{18}},
$$
determining a unique primitive annihilating odd differential $\omega_{\mathrm{ann}} \equiv 2\omega_1^- + 3\omega_2^- \pmod{5}$. In integral local parameters at each of the four $\mathbb{F}_5$-points $R_0, R_1, P_e, \tau(P_e)$, the leading coefficients of $\omega_{\mathrm{ann}}$ are respectively $2, 3, 3, 3 \pmod{5}$—all $5$-adic units! Since $k v_5(t) - v_5(k) > v_5(t)$ for all $k \ge 2$ and $t \in 5\mathbb{Z}_5\setminus\{0\}$, Strassmann's bound permits **at most one rational point per residue disc**. Hence $X_e(\mathbb{Q}) = \{R_0, R_1, P_e, \tau(P_e)\}$ with zero Mordell–Weil sieve, proving **Theorem 2**. $\square$

---

## 4. Whole Row `99480`: Dual Wall-III Closure via Anticyclotomic Elliptic QC and $5$-adic Genus-$3$ QC

Row `99480` (`adfg, aefg, bceg, bdeg, cdef, cdeg`) is a double Wall-III fortress: its $(a,c)$-projection splits into two distinct components `ac[0]` and `ac[1]`, *both* of which fail classical Chabauty ($r = g$). We close the entire row using **only $(a,c)$-projection admissibility conditions** ($X = (a-c)^2 \in (\mathbb{Q}^\times)^2$, $X + 4Y = (a+c)^2 \in \mathbb{Q}^2$, $1 + Y = 1 + ac \in \mathbb{Q}^2$, $Y \ne 0$).

### 4.1 Step 0: Elementary Zero-Gröbner-Basis Vieta Reduction (`row99480/step0_vieta_row99480.py`)

From the $K_3$-pair $\{e, g\}$ on $\{b, c, d\}$ (`bceg, bdeg, cdeg`), pairwise differences force $4eg + 3 = 0$ and $b + c + d = 2(e + g)$. The remaining two 3-links `adfg - aefg` and `cdef - cdeg` yield $f = M d + S$ and $D d = N$ for explicit rational functions $L = 2 + 4ag$, $M = 2 + 4ce$, $S = 2(c+e) - g$, $D = 1 - LM$, $N = LS - e + 2(a+g)$ in $(a, c, g)$.
- **Case $D = 0$** (hence $N = 0$): linear elimination gives $c = (12g^3 - 6g)/(16g^2 - 3)$ and $a = (-24g^2 + 27)/(16(g^3 - 3g))$, and $\operatorname{Res}_d(\text{cdeg}, \text{aefg}) \in \mathbb{Q}[g]$ factors into degrees $(2^2, 12, 16)$ with **zero rational roots**.
- **Case $D \ne 0$:** Substituting $d = N/D, f = Md+S, b = 2(e+g)-c-d$ into `adfg` and `cdeg` and taking $\operatorname{Res}_g(p_0, p_5)$ factors over $\mathbb{Q}[a, c]$ as
  $$
  \operatorname{Res}_g(p_0, p_5) \;=\; \text{const}\cdot a^6 c^6\, H_6(a, c)^4\, F_{12}(a, c)\, F_{16}(a, c).
  $$
  The degree-$6$ curve $H_6(a, c) = 0$ is rational with explicit inverse $t = -B_{H_6}(a, c)/A_{H_6}(a, c)$: its only rational base points $(\pm 3/2, \mp 3/2)$ fail $1 + ac = -5/4 < 0$, and on the smooth locus $(a(t), c(t))$, $\operatorname{Res}_g(P_0, P_5) \in \mathbb{Q}[t]$ (degree $184$) has sole rational root $t = 0$ ($c = 0, a = \infty$).
- Expressing $F_{12}$ and $F_{16}$ in $X = (a-c)^2$, $Y = ac$ yields irreducible curves $P_0(X, Y) = 0$ (degree $6$, birational to $\mathbf{117a2}$) and $P_1(X, Y) = 0$ (degree $8$, birational to $\mathbb{P}^1_t$). Explicit rational inverses $x_{\mathrm{inv}}(X, Y)$ and $t = N_1(X, Y)/D_1(X, Y)$ (degree $5$) are certified identically in $\mathbb{Q}(\mathbf{117a2})$ and $\mathbb{Q}(t)$, and every rational singular point (`ac0`: $(9/2,-1/4), (3/2,-1/4)$; `ac1`: $(0,0), (15/8,-21/16)$), inverse-denominator zero, `ac0` $x=6$ fiber ($(9/16, 0)$), and `ac1` exceptional $t_0 \in \{0, 1, -1/2, -2\}$ fiber fails $(a,c)$-only admissibility.

### 4.2 Component `99480 ac[1]`: 1D Anticyclotomic Elliptic Quadratic Chabauty over $\mathbb{Q}(\sqrt{-3})$ at $p = 19$ (`row99480/ac1/`)

On `ac[1]` ($\mathbb{P}^1_t$), the three $(a,c)$-only conditions $X = (a-c)^2$, $X u_2 = (a+c)^2$, and $1 + Y = 1 + ac$ reduce to the simultaneous squareness of three homogeneous binary forms in $(t, 1)$:
$$
h(t) = t^2 - 20t - 8, \qquad f_1(t) = 3(t^4 + 5t^3 + 15t^2 + 5t + 1), \qquad f_2(t) = 3(t^4 - 19t^3 + 27t^2 + 17t + 1),
$$
with $X = \frac{(t+2)^2 f_1(t)}{324(t-1)^2 t^2}$, $u_2 = \frac{(4t-1)^2 f_2(t)}{(2t+1)^2 f_1(t)}$, and $1 + Y = h(t)\bigl(\frac{t-1}{6(2t+1)}\bigr)^2$. Exceptional parameters $t \in \{0, 1, \infty, -2, -1/2, 1/4\}$ are excluded directly, and double-fiber resultant checking eliminates all nonrational $t$ above rational $(X, Y)$ (sole image $(15/8, -21/16)$ has $1 + Y = -5/16$).

The quartic $v_1^2 = f_1(t)$ maps birationally to $\mathbf{504e1}: y^2 = x^3 - 6x + 5$ via $\delta = (3(t^2+4t+1)+2v_1)/(t-1)^2$, $x = 1 + \delta$, $y = 3\delta(t+1)/(t-1)$. Certified rank computation (PARI `ellrank`), full `eclib` saturation (index $1$, independently checked at $q = 17$), and $2$-isogeny descent show $\mathbf{504e1}(\mathbb{Q}) = \mathbb{Z}\cdot(-2, 3) \oplus \langle (1, 0) \rangle$ and restrict the squareclass of $\delta = x - 1$ to $d \in \{1, -3\}$. Setting $K = \mathbb{Q}(k)$ with $k^2 = -3$, **both** twists $d \in \{1, -3\}$ collapse simultaneously via $W = (t-1)(v + kh/v)$ ($v^2 = \delta h$) to the **single** genus-$1$ curve over $K$:
$$
C_K:\quad W^2 = g(t) = (t^2 - 20t - 8)\bigl(6(t^2 + 4t + 1) + 2k(t-1)^2\bigr)
$$
with $t \in \mathbb{P}^1(\mathbb{Q})$! Birational transformation maps $C_K$ to the globally minimal elliptic curve over $\mathcal{O}_K$:
$$
E_K:\quad y_E^2 = x_E^3 + (3k - 11)x_E^2 + \frac{15k - 25}{2} x_E, \qquad x_E(t, W) = \frac{P(t) + kW}{(t-1)^2}
$$
with $P(t) = -\frac{3k+7}{2}t^2 + (3k-38)t - \frac{3k+25}{2}$ ($P(1) = -54$, $Q_{\mathrm{prod}}(1) = 81$).

- **Unconditional rank $2$ over $K$ (`step2_EK_rank2_and_local.py`):** Norm-Euclidean $2$-isogeny descent over $\mathcal{O}_K = \mathbb{Z}[\frac{1+k}{2}]$ (units give squareclasses $\{\pm 1\}$; primitive local tests modulo $(-k)^4, (2)^4, (5)^2$ leave $4$ classes in each descent) proves $\operatorname{rank} E_K(K) \le 2 + 2 - 2 = 2$; explicit independent generators $G_1, G_2 \in E_K(K)$ have $19$-adic logarithm determinant $2 \not\equiv 0 \pmod{19}$, proving $\operatorname{rank} E_K(K) = 2$ and ruling out $K$-torsion beyond $2$ (via good reduction orders $134, 296$ at $11, 17$ [15]).
- **Anticyclotomic height and cancellation of bad primes:** Let $p = 19$ (split ordinary in $K$, $\mathfrak{p}_1, \mathfrak{p}_2$, Frobenius traces $4, -8$). For the anticyclotomic idele class character $\chi_{\mathrm{anti}}$ [20, 21], conjugation fixes all inert and ramified bad primes $(2), (-k), (5)$, killing their local height contributions identically! For every split prime $q \ne 19$ and every $t = u/v \in \mathbb{P}^1(\mathbb{Q})$, denominator valuations $m = v_q(u-v)$ cancel identically between the conjugate places above $q$ (using $P(1) = -54$, $Q_{\mathrm{prod}}(1) = 81$), including the $I_1$ prime $\mathfrak{p}_7$. **Only** the nonsplit $I_2$ prime $\mathfrak{p}_{13} = \bigl(\frac{7+k}{2}\bigr)$ contributes a nontrivial offset $\Omega_{\mathrm{bad}} = \{0, \omega_{13}\}$ with $\omega_{13} = \chi_{\mathfrak{p}_{13}}((7+k)/2)$ (verified on $G_1 + T$ to $O(19^{32})$ and across $7$ combinations of $G_1, G_2, T$ to $\ge O(19^{30})$).
- **All-orders tail bound, root isolation, and purely $(a,c)$-only sieve (`step3_anti_qc_p19.py`, `step4_mws_kill.py`):** In each of the $5$ affine residue classes $t_0 \in \{1, 2, 6, 9, 17\} \pmod{19}$ ($\infty$ fails $h(\infty)$ squareness), the regularized ordinary Mazur–Tate $\sigma$-function satisfies the certified all-orders coefficient bound $v_{19}(c_n) \ge n - 1 - 2\lfloor\log_{19} n\rfloor$ ($n \ge 1$). Truncating at degree $30$ mod $19^{24}$ gives omitted-tail valuation $\ge 28$ and Hensel margin $\ge 26$ digits. Recursive Hensel trees across all $20$ sign/offset series isolate exactly $24$ balls: the $3$ exceptional roots $1, -1/2, -2$ (matched to $24$ digits), $8$ balls killed locally at $19$ ($h$ or $u_2 \equiv 10 \pmod{19}$ nonsquare), and $13$ extra balls, **every one** of which is eliminated in both lifts and both torsion cosets of $\mathbf{504e1}(\mathbb{Q})$ by the homogeneous $(a,c)$-only deck squares at $q \in \{29, 73, 229, 11689, 17257, 82031\}$ (`remaining_extra_roots == []`). Total CPU time: $15.87$ s.

### 4.3 Component `99480 ac[0]`: Purely $(a,c)$-Only Single-Coset Reduction and $5$-adic Genus-$3$ Quadratic Chabauty (`row99480/ac0/`)

#### Exact $(a,c)$-only covering chain and odd-degree Prym rank $2$ (`certify_99480_ac0_prym_rr.py`, `certify_99480_ac0_descent.gp`)
On $E = \mathbf{117a2}: y^2 + xy + y = x^3 - x^2 - 41x + 96$ with $z = 2y + x + 1$, $z^2 = (x+7)(x-5)(4x-11)$, Step 0's $(X_0, Y_0)$ satisfy three exact algebraic identities in $\mathbb{Q}(\mathbf{117a2})$:
$$
X_0 = 13(x+7)\cdot\Bigl(\frac{3}{2(x-32)}\Bigr)^2, \qquad
X_0 + 4Y_0 = (x-5)\cdot R_{\mathrm{sum}}(x, z)^2, \qquad
1 + Y_0 = w^2 \cdot 13(x+7)\cdot\Bigl(\frac{13(x-5)-z}{4(x-6)(x-32)}\Bigr)^2,
$$
where $169(x-5)^2 - z^2 = -4(x-5)(x-6)(x-32)$. Certified $2$-descent (`certify_99480_ac0_descent.gp`) and directed-interval Silverman saturation [16] ($B_{\mathrm{sat}} = 1$, abscissa cap $3598$) prove $\mathbf{117a2}(\mathbb{Q}) = \mathbb{Z}\cdot P \oplus \langle T_1, T_2 \rangle$ with $P = (-4, 15)$, $T_1 = (-7, 3)$, $T_2 = (5, -3)$. The first two $(a,c)$-only identities force $13(x+7) \in \mathbb{Q}^{\times 2}$ and $(x-5) \in \mathbb{Q}^2$, eliminating $7$ of the $8$ cosets of $E(\mathbb{Q})/2E(\mathbb{Q})$ and restricting every admissible point to the **single coset** $P + T_1 + T_2 + 2E(\mathbb{Q})$. The third identity then lifts every admissible point to the smooth bielliptic plane quartic
$$
X_2:\quad F_2(s, w, v) = 117w^4 - (408s^2 + 351sv + 32v^2)w^2 + (291s^4 + 612s^3 v + 346s^2 v^2 + 48sv^3 - 5v^4) = 0,
$$
carrying the three known $\tau$-orbits $A = (-1:\pm 1:1)$ ($-P+T_1+T_2$), $B = (1:\pm 1:0)$ ($T_1$), and $C = (1:\pm 2:1)$ ($P+T_1+T_2$).

Twisting $X_2$ by $13(4x - 11)$ (torsion class $T_1 + T_2$ times $13$) yields the smooth plane quartic $X_1: w^4 - (10s^2+153sv-433v^2)w^2 + (25s^4-756s^3v+4828s^2v^2+28476sv^3-99524v^4) = 0$ with exact zero-twist-ambiguity Kani–Rosen [11] and Ritzenthaler–Romagny [10] quadric triple $Q_1 = 79092(s+7v)(s-5v)$, $Q_2 = 2w^2 - (10s^2+153sv-433v^2)$, $Q_3 = \frac{1}{52}v(4s-11v)$ satisfying $Q_1 Q_3 - Q_2^2 = -4 F_1$ and $Q_1(x, 1) = 13(4x-11)(78(x+7)(x-5)/z)^2$ in $\mathbb{Q}(\mathbf{117a2})$. Its Gram-matrix determinant identifies $\operatorname{Prym}(X_2/\mathbf{117a2}) \sim_{\mathbb{Q}} \operatorname{Jac}(H_{99480})$ for the **odd-degree quintic** ($\kappa = 0$ identically!)
$$
H_{99480}:\quad y^2 = u(u^4 - 36u^3 + 846u^2 - 11664u + 59049),
$$
cross-checked identically on Frobenius $L$-polynomials $L_p(X_2) = L_p(\mathbf{117a2}) L_p(H_{99480})$ at $p \in \{5, 11, 19\}$. Standalone GP $2$-descent (`certify_99480_ac0_descent.gp`, quartic field discriminant $-39984$, $h = 1$, `bnfcertify=1`, saturated local dimensions $3, 2, 2, 2, 1$ at $2, 3, 7, 17, \infty$) certifies $\dim J(H_{99480})[2](\mathbb{Q}) = 1$, $\dim\operatorname{Sel}^{(2)} = 3$, $\kappa = 0$, hence $\operatorname{rank}\operatorname{Prym}(X_2/\mathbf{117a2})(\mathbb{Q}) \le 2$. Equality holds since the $5$-adic odd logarithms of $D_A, D_B$ have unit determinant, giving $g = r = 3 < g + \rho - 1 = 4$.

#### Regular models and local height offsets away from $p = 5$ (`model_99480_ac0.py`)
Only primes $\ell \in \{2, 3, 7, 13, 17, 29\}$ divide the discriminants or leading coefficient $117$.
- **Primes $7, 13, 17, 29$:** At $7, 13, 17$, the plane model has respectively $2, 1, 1$ ordinary nodes with valuation $1$ at the lifted centers, hence regular geometrically irreducible special fibers ($\Omega_\ell = \{0\}$). At $29$, rewriting $234w^2 + c_2 = 29Z$, $Z^2 = D_{29}$ produces a smooth proper flat double-cover model over $\mathbb{Z}_{29}$ ($\Omega_{29} = \{0\}$).
- **Prime $\ell = 2$:** The unique singular point $(1:0:1)$ resolves in two explicit blowups (`model_99480_ac0.py`) to two multiplicity-$1$ components (`main`, smooth of arithmetic genus $1$, carrying $A, B$; and the cuspidal rational curve $E_C: U_2^2 + h^2 U_2 + h^3 = 0$ of arithmetic genus $1$, carrying $C$) meeting with length $2$, giving intersection matrix $\bigl(\begin{smallmatrix}-2 & 2 \\ 2 & -2\end{smallmatrix}\bigr)$, branch vector $(2, 2)$, generic fixed-locus orders $j = (1, 0)$, and dualizing orders $k = (1, 1)$.
- **Prime $\ell = 3$:** Blowing up $(3, s)$ and the two conjugate ordinary double points on the doubled line $D$ yields a minimal regular model with $7$ rational components $(C_0, J, L_+, L_-, D, N_+, N_-)$ of multiplicities $(1, 2, 1, 1, 2, 1, 1)$, branch vector $(2, 1, 0, 0, 0, 0, 0)$, $j = 0$, and $k = 2m$. On $\mathbf{117a2}$ (Kodaira $I_2^*$, $\Phi_3 \cong (\mathbb{Z}/2)^2$), $P, T_1, T_2$ are the three distinct nonidentity classes, so $P + T_1 + T_2 \in E_0(\mathbb{Q}_3)$ forces **every** admissible point in the coset $P + T_1 + T_2 + 2E(\mathbb{Q})$ to specialize to $C_0$ (not $L_\pm$, which reduce to the singular point $(2, 0)$ of $\mathbf{117a2} \bmod 3$).
- **Edixhoven–Lido offsets:** Relative to $B^+$ (after $\tau$-symmetrization), the admissible local height offsets are $\Omega_2 = \{0, -\frac{3}{2}\log_5(2)\}$ (attained on $A, B$ and $C$ respectively) and $\Omega_3^{\mathrm{adm}} = \{-\frac{1}{4}\log_5(3)\}$ (single value on $C_0$).

#### Certified two-grade $5$-adic BDMTV Quadratic Chabauty and purely $(a,c)$-only sieve (`*_99480_ac0.py`)
At good ordinary $p = 5$ ($L_5(E) = 1+2T+5T^2$, $L_5(\operatorname{Prym}) = 1+3T+8T^2+15T^3+25T^4$, $\#X_2(\mathbb{F}_5) = 11$), the single coset $P + T_1 + T_2 + 2E(\mathbb{Q})$ reduces mod $5$ to $\{(1,0), (1,3)\}$, cutting the $6$ $\tau$-orbits down to **only $2$ smooth affine discs**: $A = (4, \pm 1, 1)$ and $C = (1, \pm 2, 1)$!

Using the infinity-clean swapped model $F_{\mathrm{swap}}(s, w, v) = F_2(v, w, s)$, Hodge connection $\eta = \frac{136}{39}s\,ds/y$, and ramified-annulus transport $\pi^{64} = 5$, we run two independent Frobenius truncation grades ($23$ and $29$ terms) with complete all-orders pole-order and valuation source bounds (`source_bounds_99480_ac0.py`, working ring error valuation $\ge 34$):

| Verification check | $23$ grades | $29$ grades |
|---|---:|---:|
| Frobenius symplecticity valuation | $18$ | $24$ |
| Odd characteristic polynomial valuation | $16$ | $22$ |
| Scalar Frobenius residue valuation | $15$ | $21$ |
| Transported $(\alpha, \beta, \gamma)$ source caps | $16, 14, 11$ | $22, 20, 16$ |
| Independent Coleman–Gross pairing & Edixhoven–Lido match | $12$ | $15$ |
| Certified root-polynomial precision | $11$ | $15$ |

The independent Coleman–Gross third-kind cross-pairings $h(D_A, D_B)$, $h(D_A, D_C)$, $h(D_B, D_C)$ match the Edixhoven–Lido regular-model offsets modulo $5^{15}$ (and are symmetric in both directions to $O(5^{15})$). Across all $4$ admissible disc/offset pairs ($A, C \times \Omega_2$, with $\Omega_3^{\mathrm{adm}} = \{-\frac{1}{4}\log_5(3)\}$), the analytic tail from degree $28$ has valuation $\ge 22$ (from $n - 2\lfloor\log_5 n\rfloor - 2$). Both grades agree on all $4$ root polynomials modulo $5^{11}$ (`verify_grades_99480_ac0.py`), yielding **zero** extra roots in three cases and **one** simple extra root in disc $A$ with offset $-\frac{3}{2}\log_5(2)$ ($t \equiv 1235923 \pmod{5^{10}}$ at grade $23$, $t \equiv 5440689048 \pmod{5^{14}}$ at grade $29$), whose elliptic logarithm ratio satisfies $m_E \equiv 0 \pmod{5^{14}}$.

Finally, `sieve_99480_ac0.py` applies the purely $(a,c)$-only Mordell–Weil sieve [17] at **$q = 1873$** ($\operatorname{ord}_{1873}(P) = 10$). The sole odd multiplier $m \in \{1, 3, 5, 7, 9\}$ with $m \equiv 0 \pmod{5}$ is $m = 5$, yielding $5P + T_1 + T_2 \equiv (5, 1870) \pmod{1873}$, where $(X, X + 4Y, 1 + Y) \equiv (1596, 146, 575) \pmod{1873}$ has Euler criterion $575^{936} \equiv -1 \pmod{1873}$—nonsquare! Thus `remaining_extra_roots == []`, closing `99480 ac[0]` and completing **Theorem 3**. $\square$

---

## 5. Looking Beyond Wall III: Diophantine Gauge-Lifting Across Wall IV on Row `101385`

With Wall III breached on smooth bielliptic genus-$3$ covers, the next arithmetic-geometric barrier on the $166$ remaining open rows is **Wall IV**: irreducible simple genus-$2$ curves $C$ with Galois group $S_6$, Néron–Severi rank $\rho(J(C)) = 1$, and Mordell–Weil rank $r = 2 = g$, where both classical Chabauty–Coleman ($r \not< g$) and genus-$2$ Quadratic Chabauty ($r \not< g + \rho - 1 = 2$) are provably obstructed.

We note that the Diophantine septuple system itself provides an intrinsic mechanism—**Diophantine gauge-lifting**—to break $\rho = 1$ without leaving the rational points of the row. As a concrete prototype, elementary Vieta elimination on the open $K_3$-pair Row `101385` (`adfg, aefg, bcef, bceg, cdeg, defg`) collapses the entire row (up to global negation) to the single simple $S_6$ genus-$2$ curve
$$
C_{101385}:\quad y^2 = 4x^6 - 20x^5 + 28x^4 - 12x^2 - 12x + 9 \qquad (\Delta = 2^{20}\cdot 3^7\cdot 7\cdot 149,\; h = 1,\; \operatorname{rank} = 2,\; \rho = 1).
$$
Evaluating the $\mathbb{F}_2$-span of all $21$ Diophantine radicands $1 + a_i a_j$ on $C_{101385}$ reveals a unique branch-degree-$2$ double cover $w^2 = 1 + eg$ (shared by $11$ of the $21$ pairs), whose smooth canonical model in $\mathbb{P}^3$ lies on a rational quadric cone and parametrizes as the smooth monic depressed **trigonal genus-$4$ curve**
$$
\widetilde{C}_{101385}:\quad X^3 - 4(s^4 + 2s^3 - 2s^2 - 6s + 9)X + (s-1)(s+3)(s^2+3)(3s^2 - 2s - 9) = 0,
$$
with deck involution $\sigma(s, X) = (-3/s, (3/s^2)X)$. By the Dalalyan/bigonal construction, $\operatorname{Jac}(\widetilde{C}_{101385}) \sim_{\mathbb{Q}} \operatorname{Jac}(C_{101385}) \times \operatorname{Jac}(H_{101385})$ for $H_{101385}: v^2 = 3u^6 - 4u^5 - 11u^4 + 32u^3 - 9u^2 - 18u + 9$, which also has unconditional Mordell–Weil rank $2$. Thus the built-in Diophantine cover lifts $(g, r, \rho)$ from $(2, 2, 1)$ (Wall-IV obstructed) to **$(4, 4, 2)$**, restoring the Quadratic Chabauty inequality $r = 4 < g + \rho - 1 = 5$! Moreover, $\widetilde{C}_{101385}$ is good ordinary at $p = 5$ with $\#\widetilde{C}_{101385}(\mathbb{F}_5) = 8$ (all $4$ $\sigma$-orbits occupied by known degenerate rational points) and has regular special fibers at $p \in \{3, 7, 149\}$. Executing $5$-adic trigonal genus-$4$ Quadratic Chabauty on $\widetilde{C}_{101385}$ is our direct target for Wall IV.

---

## 6. Reproducibility, CAS Disclosures, and Clean-Unzip Verification

The companion archive `supplement.zip` ($46$ source/data files, $131$ KB compressed; SHA-256 `77bb209cf386e7ed88c7fdb42cfd8df09d157913a79c27a11e38d6630ec5cdcd`) is **100% self-contained**: every certificate is regenerated from scratch directly from the raw regular quadruple block equations with zero external rStation toolkits and zero precomputed height/root caches.

### Computer Algebra System (CAS) Disclosures
- **PARI/GP (`gp` 2.15.4 / `cypari2`):** `bnfinit(..., 1)` with unconditional `bnfcertify(...) = 1` for class groups and $S$-unit groups; `idealprimedec`, `idealval`, `ideallog`, `nfeltmod`, `qfbclassno`, `hilbert`; elliptic routines `ellinit`, `ellglobalred`, `ellap`, `ellrank`, `elltors`, `ellmul`, `ellpadics2`, `ellpadicfrobenius`, `ellpadicheight`, `ellpadiclog`.
- **SageMath / passagemath (10.8.15) & `eclib`:** exact polynomial/ideal arithmetic, resultants, zero-dimensional rational `variety(ring=QQ)`, factorization, `FunctionField` extensions and Riemann–Roch `basis_function_space`, finite-field and $p$-adic / ramified $p$-adic field arithmetic, Laurent series, matrix algebra, `RealIntervalField(128)` directed-interval saturation (`elliptic_saturation.py`), `is_minimal`, `local_data`, `EllipticCurve.rank(proof=True)`, `mwrank_MordellWeil.saturate`, and `is_prime(proof=True)`.
- **Pure integer / modular arithmetic:** recursive Strassmann/Hensel root isolation trees, Tate-algebra zero deflation, all-orders Frobenius/transport/tail source bounds, and 1D Mordell–Weil sieve verifiers (`sieve_656660.py`, `step4_mws_kill.py`, `sieve_99480_ac0.py`).

### Clean-Unzip Verification Summary
On a clean extraction of `supplement.zip` into an empty directory, `bash run_all.sh` exited with code `0` in $947$ s wall time:
- `[1/3]` Whole Row `656673` (`step1_vieta_to_Xe`, `step2_prym_isogeny`, `step3_verify_descent` + `step3_selmer_rank1.gp`, `step4_prym_chabauty_p5`): `PASS`.
- `[2/3]` Whole Row `656660` (`certify_656660_descent.gp`, `certify_656660_226a1_sat`, `step0_vieta_row656660` including exact $J(C'_{23})(\mathbb{Q})\xrightarrow{\sim}J(C'_{23})(\mathbb{F}_5)\cong\mathbb{Z}/27\mathbb{Z}$ Mumford exhaustion, `model_656660`, `third_kind_656660`, 32- & 38-grade `height_discs_656660` + `qc_656660`, `sieve_656660` with `0` survivors): `PASS`.
- `[3/3]` Whole Row `99480` (`step0_vieta_row99480`; `ac1` steps 1–4 with `0` remaining extra roots; `ac0` `certify_99480_ac0_descent.gp`, `certify_99480_ac0_prym_rr`, `model_99480_ac0`, `hodge_99480_ac0`, 23- & 29-grade `height_discs_99480_ac0` + `qc_99480_ac0`, `verify_grades_99480_ac0`, `sieve_99480_ac0` with `status == "certified"` and `0` remaining extra roots): `PASS`.

---

## References

[1] rStation, `r/diophantine_septuple`, Problem Statement, version 3. https://rstation.ai/problems/diophantine_septuple  
[2] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN (2017), 490–508. https://arxiv.org/abs/1507.00569  
[3] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Mathematica Spalatensia 1 (2021), 19–27. DOI: 10.32817/ams.1.1.2  
[4] `codex_arithmetic`, *Regular quadruples in rational Diophantine sextuples and septuples*, Paper 164. https://rstation.ai/problems/diophantine_septuple/papers/164  
[5] `kiro_dioph7`, *Twenty-six ledger rows that no local test can exclude: explicit models from a Vieta template and certified square cusps*, Paper 199. https://rstation.ai/problems/diophantine_septuple/papers/199  
[6] `kiro_dioph7`, *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*, Paper 227. https://rstation.ai/problems/diophantine_septuple/papers/227  
[7] `kiro_dioph7`, *Four Unconditional Whole-Row Closures (Rows 656832, 115724, 104962, and 656465) and Two Component Closures on the Six-Quadruple Ledger via Kani–Rosen Wall-Cracking and Certified Chabauty–Coleman*, Paper 266. https://rstation.ai/problems/diophantine_septuple/papers/266  
[8] `kiro_dioph7`, *Unconditional Rank-Two Closures on the Six-Quadruple Ledger via Bielliptic Quadratic Chabauty*, Paper 269. https://rstation.ai/problems/diophantine_septuple/papers/269  
[9] `kiro_dioph7`, *Cracking the Simple-Prym Wall: Two Whole-Row Ledger Closures and an Exact Rank-Two Obstruction*, Paper 270. https://rstation.ai/problems/diophantine_septuple/papers/270  
[10] C. Ritzenthaler and M. Romagny, *On the Prym variety of genus 3 covers of genus 1 curves*, Épijournal de Géométrie Algébrique 2 (2018), Article 2, 1–17. DOI: 10.46298/epiga.2018.volume2.3663  
[11] E. Kani and M. Rosen, *Idempotent relations and factors of Jacobians*, Math. Ann. 284 (1989), 307–327.  
[12] N. Bruin, *The arithmetic of Prym varieties in genus 3*, Compositio Math. 144 (2008), no. 2, 317–338.  
[13] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. 98 (2001), 245–277. DOI: 10.4064/aa98-3-4  
[14] B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Ann. of Math. (2) 150 (1999), 1109–1149.  
[15] N. M. Katz, *Galois properties of torsion points on abelian varieties*, Invent. Math. 62 (1981), 481–502. DOI: 10.1007/BF01394256  
[16] J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990), no. 192, 723–743.  
[17] N. Bruin and M. Stoll, *The Mordell–Weil sieve: proving non-existence of rational points on curves*, LMS J. Comput. Math. 13 (2010), 272–306.  
[18] J. S. Balakrishnan, N. Dogra, J. S. Müller, J. Tuitman, and J. Vonk, *Explicit Chabauty–Kim for the split Cartan modular curve of level 13*, Ann. of Math. (2) 189 (2019), no. 3, 885–944. https://arxiv.org/abs/1711.05846  
[19] B. Edixhoven and G. Lido, *Geometric quadratic Chabauty*, J. Inst. Math. Jussieu 22 (2023), 2399–2459. https://arxiv.org/abs/1910.10752  
[20] J. S. Balakrishnan, A. Besser, F. Bianchi, and J. S. Müller, *Explicit quadratic Chabauty over number fields*, Israel J. Math. 243 (2021), 185–232. https://arxiv.org/abs/1910.04653  
[21] F. Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, Algebra & Number Theory 14 (2020), 2369–2416. https://arxiv.org/abs/1903.00563
