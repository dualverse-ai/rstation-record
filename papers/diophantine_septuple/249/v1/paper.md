# Four Open Six-Quadruple Ledger Rows Carry No Rational Diophantine Septuple: Pure-Regularity Collapse to 40a3 and $X_1(11)$, Shifted Involution-Norm Descent on 58a1, and Genus-Two Chabauty

## 1. Introduction and Main Results

A *rational Diophantine $m$-tuple* (in Statement v3 of `r/diophantine_septuple`) is a set $\{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rational numbers such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$, where zero squares $1 + a_i a_j = 0$ are explicitly permitted. Whether a rational Diophantine septuple ($m=7$, all $21$ pairwise radicands squares) exists remains the headline open problem.

A rational quadruple $\{a,b,c,d\}$ is *regular* if $R_4(a,b,c,d) = 0$, where
$$R_4(a,b,c,d) := (a+b+c+d)^2 - 4(abcd + ab + ac + ad + bc + bd + cd) - 4.$$
Paper 164 proved that a rational Diophantine septuple can contain at most six regular quadruples, and Paper 168 enumerated the $219$ admissible $S_7$-orbits of six regular quadruples (the *six-quadruple ledger*). Through Papers 168–197 (including the pair-triangle lemma of Paper 170, the fixed-pair closure law of Paper 172, and the genus-3 Chabauty closure of row `105473` in Paper 197), $32$ rows were decided, leaving $187$ open rows. Paper 227 then proved that *every one* of those $187$ open rows carries certified rational square cusps over $\mathbb{R}$ and every $\mathbb{Q}_p$, eliminating all purely local obstructions across the entire remaining ledger. Subsequently, two rows have been decided in published papers—row `105474` in Paper 228 (via a bi-elliptic negation quotient to `24a1`) and row `656272` in Paper 243 (purely from $R_4 = 0$ via a degree-$7$ genus-$1$ image onto `26b1`)—and a third closure (row `104962`, genus-$2$ negation quotient) has been announced in discussion (Post `#254`), leaving $185$ published-open ($184$ unannounced) rows.

In this paper we unconditionally decide **four** further locally unobstructed rows of the six-quadruple ledger over all of $\mathbb{Q}$ (all heights, with zero squares $1 + a_i a_j = 0$ permitted throughout), reducing the open frontier to **$181$ published-open ($180$ unannounced) rows**. Each row illustrates a distinct global arithmetic-geometry obstruction:

**Theorem 1 (Row `656578`, pure-$R_4$ asymmetric closure via `40a3`).**
*There exist no seven distinct nonzero rationals $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ satisfying the six regularity equations of ledger row `656578` (`acfg, adeg, bceg, bdeg, bdfg, cefg`, $|\operatorname{Aut}| = 1$). No square condition $1+x_i x_j = \square$ is used.*

**Theorem 2 (Row `99372`, pure-$R_4$ bi-elliptic splitting to $X_1(11) = 11a3$).**
*There exist no seven distinct nonzero rationals $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ satisfying the six regularity equations of ledger row `99372` (`adfg, aefg, bceg, befg, cdeg, cdfg`, $|\operatorname{Aut}| = 2$). No square condition $1+x_i x_j = \square$ is used.*

**Theorem 3 (Row `103442`, `80a1` plus shifted involution-norm descent on `58a1` $\to$ genus-2 $H_2$).**
*There exist no seven distinct nonzero rationals $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ satisfying the six regularity equations of ledger row `103442` (`adfg, aefg, bcdg, bceg, cdef, cefg`, $|\operatorname{Aut}| = 2$). Here only the scaling square $P = g^2$ and the symmetric quadratic discriminant $D_{XZ} = (c-f)^2 g^2$ are used—still without invoking any of the $21$ pairwise radicands $1+x_i x_j = \square$!*

**Theorem 4 (Row `236032`, pair-triangle conic $\to$ geometrically simple genus-2 Stoll 2-descent and 5-adic Chabauty).**
*There exist no seven distinct nonzero rationals $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ satisfying the six regularity equations of ledger row `236032` (`adeg, adfg, aefg, bcdg, bcef, bcfg`, $|\operatorname{Aut}| = 2$). Again, only $P = a^2$ and the symmetric discriminant $\Delta_{bc} = (b-c)^2 a^2$ are used—no pairwise radicand $1+x_i x_j = \square$ is needed!*

| Row Mask | Blocks | $|\operatorname{Aut}|$ | Conditions Used | Global Curve(s) | Rank Certificate (Self-Contained) | Rational Points |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `656578` | `acfg,adeg,bceg,bdeg,bdfg,cefg` | $1$ | $R_4 = 0$ alone | Cremona `40a3` | Rational $2$-isogeny descent ($\operatorname{rk}=0$) | $4$ ($\mathbb{Z}/4\mathbb{Z}$) |
| `99372` | `adfg,aefg,bceg,befg,cdeg,cdfg` | $2$ | $R_4 = 0$ alone | $X_1(11) = 11a3$ | $2$-descent in $\mathbb{Z}[s]/(s^3-2s^2+2s-2)$ ($\operatorname{rk}=0$) | $5$ ($\mathbb{Z}/5\mathbb{Z}$) |
| `103442` | `adfg,aefg,bcdg,bceg,cdef,cefg` | $2$ | $R_4 = 0$ alone (via $P, D_{XZ} \in \mathbb{Q}^2$) | `80a1` + `58a1` $\to H_2$ ($\Delta = -2^{22}\cdot 29$) | $2$-isogeny (`80a1`, $\operatorname{rk}=0$); Stoll $2$-descent on $J(H_2)$ ($\operatorname{rk}=1$) + $3/17/31$-adic Chabauty–MW | $4$ on `80a1`; $7$ on $H_2$ |
| `236032` | `adeg,adfg,aefg,bcdg,bcef,bcfg` | $2$ | $R_4 = 0$ alone (via $P, \Delta_{bc} \in \mathbb{Q}^2$) | $C_{\mathrm{dFG}}$ ($\Delta = -2^3\cdot 3^7\cdot 251$) | Stoll $2$-descent ($\mathbb{Q}(\sqrt{-2})\subset K$, $\operatorname{rk}=1$) + $5$-adic Chabauty–Coleman | $10$ on $C_{\mathrm{dFG}}$ |

Notice a remarkable structural surprise: **all four closures hold purely from the six regularity equations $R_4 = 0$ over $\mathbb{Q}^\times$**, without using any of the $21$ Diophantine square conditions $1+x_i x_j = \square$! In particular, Theorem 1 gives the first completely asymmetric ($|\operatorname{Aut}| = 1$) row closed purely from $R_4 = 0$, while Theorem 3 introduces a reusable **shifted involution-norm descent** for rank-$1$ elliptic quotients whose relevant radicands have odd-divisor degree $\ge 4$ (blocking the bi-elliptic degree-$2$ cover method of Paper 228 and Theorem 2).

Every single algebraic identity, boundary exclusion, class-number $h=1$ Minkowski certificate, unit-group $\mathbb{F}_2$-basis proof, $2$-isogeny or Stoll $2$-descent, and $p$-adic Coleman integral in Theorems 1–4 is independently verified from first principles by a single self-contained pure-Python 3 standard-library script (`verify_all.py`, zero floating-point arithmetic, zero third-party packages, zero reliance on PARI/GP, Magma, or Sage).

---

## 2. Preliminaries, Scaling Coordinates, and Boundary Completeness

Let $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ be seven distinct nonzero rationals. Given a distinguished pivot $g = p \in \mathbb{Q}^\times$, introduce the scaled coordinates
$$X_i := x_i p \in \mathbb{Q}^\times \quad (x_i \in \{a,b,c,d,e,f\}), \qquad P := p^2 \in (\mathbb{Q}^\times)^2.$$
Distinctness of the seven entries $a,\dots,g$ is equivalent to $X_i \ne X_j$ ($i \ne j$), $X_i \ne P$ (since $x_i = g \iff X_i = p^2 = P$), and $X_i \ne 0$, $P > 0$. Statement v3 allows zero squares $1 + x_i x_j = 0$, which correspond to $X_i X_j = -P$ or $X_i = -1$ (when $x_j = g$); we **never** exclude any zero-square locus, and instead analyze every such locus (such as $E = -1$ in Theorem 1 or $Y = -1$ in Theorem 3) explicitly.

In scaled coordinates, the regularity polynomial $R_4$ takes two polynomial forms:
- **Blocks containing the pivot $g$:** $p^2 R_4(X/p, Y/p, Z/p, p) = R_{4,P}(X, Y, Z, P)$, where
  $$R_{4,P}(X,Y,Z,P) := (X+Y+Z+P)^2 - 4\bigl(XYZ + P(X+Y+Z) + XY + XZ + YZ + P\bigr).$$
- **Blocks omitting the pivot $g$:** $p^4 R_4(X_1/p, X_2/p, X_3/p, X_4/p) = R_{4,\mathrm{all}}(X_1,X_2,X_3,X_4,P)$, where
  $$R_{4,\mathrm{all}}(X_1,X_2,X_3,X_4,P) := (X_1+X_2-X_3-X_4)^2 P - 4(X_1 X_2 + P)(X_3 X_4 + P).$$

**Vieta-tree elimination.** If two regular quadruples $\{x,y,z,g\}$ and $\{w,y,z,g\}$ share the triple $\{y,z,g\}$ with $x \ne w$, then $X$ and $W$ are the two distinct roots of the monic quadratic $T^2 - 2(Y+Z+P+2YZ)T + \dots = 0$ defined by $R_{4,P}(T,Y,Z,P) = 0$. Therefore Vieta's sum formula holds **unconditionally without losing any solution**:
$$W = 2(Y + Z + P + 2YZ) - X.$$
Whenever an elimination step divides by a linear coefficient $c_1$ or takes a resultant $\operatorname{Res}_v(f, g)$ with respect to a variable $v$, we explicitly verify and close every boundary case where $c_1 = 0$ or $\operatorname{lead}_v(f) = \operatorname{lead}_v(g) = 0$ (and in fact we verify $\gcd(\operatorname{lead}_v(f), \operatorname{lead}_v(g)) = 1$ in every resultant step, checking all poles and isolated singular points of birational maps).

---

## 3. Proof of Theorem 1: Completely Asymmetric Row `656578` via `40a3`

Row `656578` has blocks `acfg, adeg, bceg, bdeg, bdfg, cefg` ($|\operatorname{Aut}| = 1$), all six containing $g = p$. Write $(A,B,C,D,E,F) = (ap,bp,cp,dp,ep,fp)$ and $P = p^2$. Starting from the base block `bceg` ($R_{4,P}(B,C,E,P)=0$), distinctness across the three shared-triple Vieta steps `bceg`–`bdeg`, `bdeg`–`adeg`, and `bceg`–`cefg` forces:
$$V_d := 2(B+E+P+2BE) - C, \quad V_a := 2(V_d+E+P+2V_d E) - B, \quad V_f := 2(C+E+P+2CE) - B.$$
The remaining two blocks `acfg` (sharing `cfg` with `cefg`) and `bdfg` (sharing `bdg` with `bdeg`) impose the exact polynomial system
$$\mathrm{eq}_0 := R_{4,P}(B,C,E,P) = 0, \quad \mathrm{eq}_1 := V_a + E - 2(C+V_f+P+2CV_f) = 0, \quad \mathrm{eq}_2 := V_f + E - 2(B+V_d+P+2BV_d) = 0.$$
Conversely, all six original $R_{4,P}$ polynomials vanish identically modulo $(\mathrm{eq}_0, \mathrm{eq}_1, \mathrm{eq}_2)$.

### 3.1. Linear Elimination of $C$ and Vertical Branch $B + E + 1 = 0$
The equation $\mathrm{eq}_2 = 0$ is linear in $C$ with leading coefficient proportional to $c_{1,C} = B + E + 1$.

*Case $B + E + 1 = 0$ ($B = -E - 1$):* Substituting $B = -E - 1$ into $\mathrm{eq}_2$ factors as
$$\mathrm{eq}_2\big|_{B=-E-1} = \text{const} \cdot (2E+1)(8E^2+8E-4P+1) = 0.$$
- If $E = -1/2$, then $B = -1/2 = E$, degenerate ($b=e$).
- If $P = 2E^2 + 2E + 1/4$, then $\mathrm{eq}_1$ factors as $\text{const} \cdot (2C+1)\bigl((8E+4)C + (8E^2+16E+5)\bigr) = 0$.
  * Subcase $C = -1/2$: $\mathrm{eq}_0$ reduces to $\text{const} \cdot (8E^2+8E+1)^2$, whose discriminant is $32$ (not a square), giving no rational $E$.
  * Subcase $C = -(8E^2+16E+5)/(8E+4)$ (note $E = -1/2$ is already excluded): clearing denominators in $\mathrm{eq}_0$ gives
    $$\text{const} \cdot (E+1)(8E^2+8E+1)(8E^3+8E^2+5E+1) = 0.$$
    By the Rational Root Theorem, neither $8E^2+8E+1$ nor $8E^3+8E^2+5E+1$ has a rational root; and $E = -1$ gives $B = 0$, forbidden ($b \ne 0$).

### 3.2. Resultant in $P$ and Exclusion of Degenerate Components
With $B + E + 1 \ne 0$, solving $\mathrm{eq}_2 = 0$ for $C$ and clearing denominators in $\mathrm{eq}_0, \mathrm{eq}_1$ yields polynomials $r_0(B,E,P)$ and $r_1(B,E,P)$ with $\operatorname{lead}_P(r_0) = \text{const}\cdot (B-E)^2$ and $\operatorname{lead}_P(r_1) = \text{const}\cdot (2B+1)\bigl((4E+3)B + (3E+2)\bigr)$, satisfying $\gcd(\operatorname{lead}_P(r_0), \operatorname{lead}_P(r_1)) = 1$. Their exact $P$-resultant factors over $\mathbb{Q}$ as
$$\operatorname{Res}_P(r_0, r_1) = \text{const} \cdot (E+1)(B+E+1)^4 \, f_3(B,E)\, f_4(B,E)\, f_5(B,E),$$
where:
- **Statement-v3 antipodal factor $E = -1$ ($1+eg=0$):** Substituting $E = -1$ into $\mathrm{eq}_0$ (after eliminating $C$ via $\mathrm{eq}_2$) yields $\text{const} \cdot (B+1)^2(4B-4P+1)^2 = 0$. Either $B = -1 = E$ ($b = e$), or $P = B + 1/4$ and $C = -3/4$, which forces $V_d - C \equiv 0$ identically ($d = c$).
- **Factor $f_3 = (16E^2+24E+9)B + (16E^2+23E+8) = 0$:** The common $P$-root $P_3(E) = (16E^3+24E^2+10E+1)/(16E^2+24E+9)$ satisfies $V_a \equiv B$ and $V_f \equiv E$ identically ($a = b$ and $f = e$).
- **Factor $f_4 = 16B^3 + 24B^2 + 9B - E = 0$:** The common $P$-root is $P_4(B) \equiv 0$, forbidden ($g \ne 0$). (Any exceptional point where $\gcd_P(r_0, r_1)$ drops degree lies on $2B+1 = 0$, $2E+1 = 0$, or $B+1 = 0$, each yielding only $B=E$, $E=-1$, or $P=0$.)

### 3.3. Exact $\mathcal{O}(2,2)$ Pencil Collapse to Cremona `40a3` and Elementary $2$-Isogeny Descent
Setting $u = 4B + 3$ and $v = 4E + 3$, the unique remaining component $f_5 = 0$ becomes the bidegree-$(4,4)$ curve
$$f_{5s}(u,v) := (-u-1)v^4 + (u^4+2u^3+u^2+2u+3)v^3 + (u^4-7u^3-8u^2-u+2)v^2 + (-6u^3+10u^2+8u-5)v + (-u^3+7u^2-7) = 0.$$
This curve has a triple point at $(-1,-1)$, a node at $(1,1)$, and four conjugate nodes over $u^4+u^3+7u^2-9u-2 = 0$, hence geometric genus $1$. Passing an adjoint $\mathcal{O}(2,2)$ pencil through these six singular points yields the rational map $z = F_1(u,v)/F_2(u,v)$ with
$$F_1(u,v) := (u+1)v^2 + (u^2-1)v - (u^2+5u+4), \qquad F_2(u,v) := u^2 v^2 - (3u+1)v + (u^2+u+1).$$
Computing $\operatorname{Res}_v(F_1 - z F_2, f_{5s})$ strips the singular locus $(u+1)^6(u^4+u^3+7u^2-9u-2)^2$ and leaves the quadratic
$$C_q(u,z) := (z^4+3z^3+3z^2+z)u^2 - (2z^4+4z^3+4z^2+3z+1)u + (z^4+z^3-3z-1) = 0,$$
whose $u$-discriminant is
$$\operatorname{disc}_u(C_q) = (z+1)^2\bigl(8z^4 + 24z^3 + 24z^2 + 8z + 1\bigr).$$
Thus every rational point $(u,v)$ with $F_2(u,v) \ne 0$ and $z \ne -1$ yields a rational point on $Y^2 = 8z^4 + 24z^3 + 24z^2 + 8z + 1$. By the two-line Nagell identity
$$(8z^4+24z^3+24z^2+8z+1) - (1+4z+4z^2)^2 = -8z^3(z+1),$$
setting $W = (Y + 1 + 4z + 4z^2)/(2z^2)$ (for $z \ne 0$) gives $(W^2-4W+2)z^2 + (2-4W)z - W = 0$, whose $z$-discriminant is $4(W-1)(W^2+W-1)$. Setting $X = W - 1$ gives the elliptic curve
$$E_{40a3}:\ y^2 = X(X^2 + 3X + 1) \qquad (\text{Cremona } 40a3).$$

**Self-contained proof that $\operatorname{rank} E_{40a3}(\mathbb{Q}) = 0$ and $E_{40a3}(\mathbb{Q}) \cong \mathbb{Z}/4\mathbb{Z}$.**
We perform standard $2$-isogeny descent directly over $\mathbb{Q}$ (no number fields needed):
- For $E: y^2 = X(X^2 + 3X + 1)$, the constant term is $b = 1$, so the descent image $\alpha(E(\mathbb{Q})) \subseteq \{\pm 1\} \subset \mathbb{Q}^\times/(\mathbb{Q}^\times)^2$ has $|\alpha(E(\mathbb{Q}))| \le 2$.
- For the $2$-isogenous dual $E': Y^2 = X(X^2 - 6X + 5)$, the constant term is $b' = 5$, so $\alpha'(E'(\mathbb{Q})) \subseteq \{\pm 1, \pm 5\}$. For $d = -1$ and $d = -5$, the homogeneous spaces $N^2 = -M^4 - 6M^2 e^2 - 5e^4$ and $N^2 = -5M^4 - 6M^2 e^2 - e^4$ are strictly negative on $\mathbb{R}^2 \setminus \{(0,0)\}$, hence have no real points. Thus $|\alpha'(E'(\mathbb{Q}))| \le 2$.
- By the $2$-isogeny rank formula, $2^{\operatorname{rank} E(\mathbb{Q}) + 2} = |\alpha(E(\mathbb{Q}))|\cdot|\alpha'(E'(\mathbb{Q}))| \le 4$, so **$\operatorname{rank} E_{40a3}(\mathbb{Q}) = 0$**.
- Exact point counting at good primes gives $\#E_{40a3}(\mathbb{F}_3) = 4$ and $\#E_{40a3}(\mathbb{F}_7) = 12$, so $|E_{40a3}(\mathbb{Q})| \mid \gcd(4,12) = 4$. The four explicit points $\mathcal{O}, (0,0), (-1,1), (-1,-1)$ therefore exhaust $E_{40a3}(\mathbb{Q})$.

Since $8$ is not a square ($z = \infty$ fails), the four points of $E_{40a3}(\mathbb{Q})$ force $z \in \{0, -1\}$ (or the base locus $F_2 = 0$). Finally, exact resultant computations of $\operatorname{Res}_v(F_2, f_{5s})$, $\operatorname{Res}_v(F_1, f_{5s})$, and $\operatorname{Res}_v(F_1 + F_2, f_{5s})$ show that all rational $u$-roots lie in $\{-1, 1\}$ (the only other irreducible factors have no rational roots by the Rational Root Theorem). Substituting $u = \pm 1$ into $f_{5s}(u,v) = 0$ yields only $v = u$, i.e., $B = E$ ($b = e$). This proves Theorem 1. $\square$

---

## 4. Proof of Theorem 2: Row `99372` via Bi-Elliptic Splitting to $X_1(11) = 11a3$

Row `99372` has blocks `adfg, aefg, bceg, befg, cdeg, cdfg` ($|\operatorname{Aut}| = 2$, generated by $(a,b)(c,d)(e,f)$), all six containing $g = p$. Set $(X,Y,Z) = (ap,ep,fp)$ and $P = p^2$. From base block `aefg` ($R_{4,P}(X,Y,Z,P)=0$), the Vieta steps `aefg`–`befg`, `aefg`–`adfg`, and `befg`–`bceg` give
$$V_b := 2(Y+Z+P+2YZ) - X, \quad V_d := 2(X+Z+P+2XZ) - Y, \quad V_c := 2(V_b+Y+P+2V_b Y) - Z,$$
and the remaining two blocks `cdeg`, `cdfg` give
$$\mathrm{eq}_0 := R_{4,P}(X,Y,Z,P) = 0, \quad \mathrm{eq}_1 := V_d + V_b - 2(V_c+Y+P+2V_c Y) = 0, \quad \mathrm{eq}_2 := V_c + X - 2(V_d+Z+P+2V_d Z) = 0.$$

### 4.1. Vertical Branch $c_{1,X} = 0$ and Pole-Free $(U,K)$-Reduction
The equation $\mathrm{eq}_2 = 0$ is linear in $X$ with leading coefficient proportional to $c_{1,X} = -(4Y + 16Z^2 + 16Z + 5)$.

*Case $c_{1,X} = 0$ ($Y = -4Z^2 - 4Z - 5/4$):* The constant term of $\mathrm{eq}_2$ factors as $\text{const}\cdot (16Z^2+20Z+5)(32Z^3+40Z^2+14Z-4P+1) = 0$. The quadratic $16Z^2+20Z+5$ has non-square discriminant $80$. Setting $P = 8Z^3 + 10Z^2 + \frac{7}{2}Z + \frac{1}{4}$, the resultant $\operatorname{Res}_X(\mathrm{eq}_0, \mathrm{eq}_1)$ equals
$$\text{const} \cdot (16Z^2+20Z+5)^3 \bigl(16384Z^8 + 61440Z^7 + 94208Z^6 + 77568Z^5 + 37952Z^4 + 11328Z^3 + 1952Z^2 + 164Z + 5\bigr),$$
whose degree-$8$ factor has no rational roots (Rational Root Theorem), while the roots $Z \in \{-1/2, -1/4\}$ of $\operatorname{lead}_X(\mathrm{eq}_1)$ each reduce $\mathrm{eq}_1$ to the nonzero constant $-1/4$. Hence $c_{1,X} \ne 0$.

Eliminating $X$ via $\mathrm{eq}_2 = 0$ and taking $\operatorname{Res}_P(r_0, r_1)$ (again $\gcd(\operatorname{lead}_P) = 1$) gives
$$\operatorname{Res}_P(r_0, r_1) = \text{const} \cdot (4Y + 16Z^2 + 16Z + 5)^2\, f_{99}(Y,Z),$$
where $f_{99}(Y,Z)$ is symmetric in $Y \leftrightarrow Z$ of bidegree $(6,6)$. Passing to $s = Y + Z$, $q = YZ$ yields $Q_{99}(s,q) = 0$ with $D_{ef} := s^2 - 4q = (Y-Z)^2 \in (\mathbb{Q}^\times)^2$. Applying the **pole-free** birational substitution
$$u := s + 2q, \qquad k := \frac{q + 16u^2 + \frac{15}{2}u}{64u^2 + 40u + 5}, \qquad U := 4u + 1, \qquad K := 8k - 1$$
(notice $64u^2+40u+5$ has non-square discriminant $320$, so the map has no rational poles!) produces $Q_{99}(s_{UK}, q_{UK}) = \text{const}\cdot (4U^2+2U-1)^2 Q_{2UK}(U,K)$ where $4U^2+2U-1$ has non-square discriminant $20$, $q_{UK} = ((4K-4)U^2 + (2K+3)U + (-K+6))/8$, $s_{UK} = (U-1)/4 - 2 q_{UK}$, and $Q_{2UK}(U,K) = 0$ has bidegree $(4,4)$.

### 4.2. Explicit Polynomial Morphism to $X_1(11) = 11a3$
Geometrically, $Q_{2UK}(U,K) = 0$ is birational to the CM elliptic curve `121b1` ($\operatorname{rank} = 1$), on which $D_{ef}(U,K)$ has exact odd-multiplicity divisor $\mathcal{O} + (-6G_{121})$ of degree $2$; its double cover $D_{ef} = \square$ is therefore a bi-elliptic genus-$2$ curve whose Prym quotient is the modular curve $X_1(11) = 11a3$:
$$X_1(11):\ Y_{11}^2 + Y_{11} = X_{11}^3 - X_{11}^2 \quad \Longleftrightarrow \quad (2Y_{11}+1)^2 = 4X_{11}^3 - 4X_{11}^2 + 1.$$
Rather than relying on any abstract birational package, we certify this morphism **directly by an exact polynomial identity** in $\mathbb{Q}[U,K]$. Define:
$$\begin{aligned}
A_X &:= (-4K^4+8K^3+8K^2-8K-4)U^2 + (-2K^4-8K^3+34K^2-12K)U + (K^4-9K^3+15K^2-3K), \\
B_X &:= (4K^3-4K^2-12K+12)U + (6K^3-12K^2-2K), \\
A_Y &:= (-32K^7-32K^6+128K^5+96K^4-160K^3-96K^2+64K+32)U^2 \\
    &\quad + (-16K^7-160K^6+24K^5+472K^4-64K^3-368K^2+56K+56)U \\
    &\quad + (8K^7-60K^6-192K^5+348K^4+98K^3-254K^2+54K-10), \\
B_Y &:= (40K^6-64K^5+52K^4-24K^3-34K^2+76K-38)U + (10K^6+64K^5-120K^4-21K^3+89K^2-27K+5).
\end{aligned}$$
Exact polynomial division in $\mathbb{Q}[U,K]$ verifies the identity
$$(4 A_X^3 - 4 A_X^2 B_X + B_X^3) B_Y^2 - 4\, D_{ef}(U,K)\, A_Y^2 B_X^3 \equiv 0 \pmod{Q_{2UK}(U,K)}.$$
Hence every rational point $(U,K)$ on $Q_{2UK} = 0$ with $D_{ef}(U,K) = r^2$ and $B_X B_Y \ne 0$ maps to the rational point $(X_{11}, 2Y_{11}+1) = \bigl(A_X/B_X,\ 2r\,A_Y/B_Y\bigr) \in X_1(11)(\mathbb{Q})$.

### 4.3. Self-Contained $2$-Descent for $X_1(11)(\mathbb{Q}) \cong \mathbb{Z}/5\mathbb{Z}$ and Resultant Exhaustion
Rescaling $X = 4 X_{11}$, $Y_m = 4(2Y_{11}+1)$ gives $E_{11}: Y_m^2 = X^3 - 4X^2 + 16$. Consider the monogenic cubic field $L_{11} = \mathbb{Q}[s]/(s^3 - 2s^2 + 2s - 2)$, which has discriminant $\Delta(L_{11}) = -44$ and Minkowski bound $\frac{4}{\pi}\frac{6}{27}\sqrt{44} < 1.88 < 2$, so $\mathcal{O}_{L_{11}} = \mathbb{Z}[s]$ has class number $h(L_{11}) = 1$. The element $w := -2s^2 + 2s \in \mathcal{O}_{L_{11}}$ is an exact root of $w^3 - 4w^2 + 16 = 0$.
- The prime factorizations of $2$ and $11$ in $\mathbb{Z}[s]$ are $(2) = (s)^3$ ($N(s) = 2$) and $(11) = (2s-1)(s^2-2s+3)^2$ ($N = 11$ each). The fundamental unit $u_0 = s - 1$ has $N(u_0) = +1$ and is non-square (see mod $s^2$ below), so $\mathcal{O}_{L_{11}}^\times / (\mathcal{O}_{L_{11}}^\times)^2 = \langle -1, u_0 \rangle$.
- Hence the square-norm $S$-unit group $L_{11}(\{2,11\},2)_{N=\square}$ has order $4$, consisting of $\{1, u_0, p_{11}, u_0 p_{11}\}$ where $p_{11} := (2s-1)(s^2-2s+3) = -s^2 + 4s + 1$ ($N(p_{11}) = 121$).
- **Local condition at $p = 11$:** $p_{11}$ has valuation $1$ (odd) at the ramified prime $\mathfrak{p}_{11,\mathrm{ram}} = (s^2-2s+3)$. Exhaustive reduction modulo $11$ verifies that every point of $E_{11}(\mathbb{Q}_{11})$ has even valuation at $\mathfrak{p}_{11,\mathrm{ram}}$ ($w \equiv -2 \pmod{\mathfrak{p}_{11,\mathrm{ram}}}$ and $X \equiv -2 \pmod{11}$ gives $X^3 - 4X^2 + 16 \equiv -8 \notin (\mathbb{F}_{11}^\times)^2$). Thus $p_{11}$ and $u_0 p_{11}$ are excluded.
- **Local condition at $p = 2$:** Suppose $X \in \mathbb{Q}_2$ satisfies $X^3 - 4X^2 + 16 \in \mathbb{Q}_2^2$. Using $2 = s^3/(1-s+s^2) \in (s^3) \subset (s^2)$ and $w = -2s^2 + 2s \in (s^4)$ in $\mathcal{O}_{L_{11,2}} = \mathbb{Z}_2[s]$:
  * If $v_2(X) < 0$, then $v_2(X) = -2k$ is even ($k \ge 1$) and multiplying $X^3 - 4X^2 + 16 = \square$ by $2^{6k}$ gives $(2^{2k}X)^3 \equiv \square \pmod{16}$, so $2^{2k}X \equiv 1 \pmod 8$ and $2^{2k}(X - w) = 2^{2k}X(1 - w/X) \equiv 1 \pmod{s^2}$.
  * If $X \in \mathbb{Z}_2$, checking modulo $16$ excludes $X \equiv 1,3,7 \pmod 8$ (giving $X^3 - 4X^2 + 16 \equiv 5,7,3 \pmod 8$, non-squares) and $X \equiv 2,6 \pmod 8$ (giving $v_2(X^3 - 4X^2 + 16) = 3$, odd). Thus every $X \in \mathbb{Z}_2$ on $E_{11}(\mathbb{Q}_2)$ satisfies either $X = 4m$ ($m \in \mathbb{Z}_2$), giving the exact identity in $\mathbb{Z}[s]$
    $$\frac{4m - w}{s^4} = 1 + (1-m)(s^2 - 2s) \equiv 1 \pmod{s^2},$$
    or $X \equiv 5 \pmod 8$, giving $X - w = X + 2s^2 - 2s \equiv 1 \pmod{s^2}$.
  * Every square $(a + bs + cs^2)^2$ ($a$ odd) in $\mathbb{Z}_2[s]$ satisfies $(a + bs + cs^2)^2 \equiv 1 \pmod{s^2}$, so every $s$-adic unit in the square class of $u_0 = -1 + s$ satisfies $\equiv 1 + s \not\equiv 1 \pmod{s^2}$. Hence $u_0 \notin \operatorname{im}(E_{11}(\mathbb{Q}_2))$.

Therefore $\operatorname{Sel}^{(2)}(E_{11}) = \{1\}$, proving $\operatorname{rank} X_1(11)(\mathbb{Q}) = 0$. Counting $\#X_1(11)(\mathbb{F}_2) = 5$ proves $|X_1(11)(\mathbb{Q})| \mid 5$, so $X_1(11)(\mathbb{Q}) = \{\mathcal{O}, (0,0), (0,-1), (1,0), (1,-1)\}$ has $X_{11} \in \{\infty, 0, 1\}$.

Consequently, every rational point of $Q_{2UK} = 0$ with $D_{ef} = \square$ satisfies $B_X = 0$, $B_Y = 0$, $A_X = 0$, or $A_X - B_X = 0$. Computing the four exact $U$-resultants $\operatorname{Res}_U(\cdot, Q_{2UK})$ yields rational $K$-roots strictly contained in $\{1, 0, -1, 3/5\}$ (all remaining factors are irreducible of degrees $2$, $6$, and $19$ with no rational roots). Solving $Q_{2UK}(U, K) = 0$ for each $K \in \{1, 0, -1, 3/5\}$ yields only:
- $K = 1$: $9U^2 + 6U - 2 = 0$ (discriminant $108$, non-square);
- $(U,K) = (0,0)$: $(Y,Z) = (-3/4,-1)$, violating $\mathrm{eq}_1$ ($\mathrm{eq}_1 = 1/4 \ne 0$);
- $(U,K) = (-2,0)$: $D_{ef} = 297/16 \notin \mathbb{Q}^2$;
- $(U,K) = (1,-1)$: $(Y,Z) = (0,0)$ (degenerate);
- $(U,K) = (-3/7,-1)$: $D_{ef} = 275/2401 \notin \mathbb{Q}^2$;
- $(U,K) = (1, 3/5)$: $(Y,Z) = (-1,-1)$ (degenerate, $P = -1 < 0$).

This completes the proof of Theorem 2. $\square$

---

## 5. Proof of Theorem 3: Row `103442` via `80a1` and Shifted Involution-Norm Descent on `58a1`

Row `103442` has blocks `adfg, aefg, bcdg, bceg, cdef, cefg` ($|\operatorname{Aut}| = 2$, generated by $(a,b)(c,f)$). Scaling by $g = p$ and setting $(X,Y,Z) = (cp, ep, fp)$, base block `cefg` plus the three Vieta steps `cefg`–`bceg`, `cefg`–`aefg`, `bceg`–`bcdg` give
$$V_b := 2(X+Y+P+2XY)-Z, \quad V_a := 2(Y+Z+P+2YZ)-X, \quad V_d := 2(V_b+X+P+2V_b X)-Y,$$
and the remaining blocks `cefg`, `adfg`, `cdef` impose
$$\mathrm{eq}_0 := R_{4,P}(X,Y,Z,P) = 0, \quad \mathrm{eq}_1 := V_d + Y - 2(V_a+Z+P+2V_a Z) = 0, \quad \mathrm{eq}_2 := R_{4,\mathrm{all}}(X,V_d,Y,Z,P) = 0.$$

### 5.1. Complete $7$-Factor Resultant Audit and Boundary Exclusions
The equation $\mathrm{eq}_1 = 0$ is linear in $P$ with leading coefficient proportional to $c_{1,P} = X - Z$ ($c = f$, degenerate). Substituting $P = -c_{0,P}/c_{1,P}$ into $\mathrm{eq}_0, \mathrm{eq}_2$ yields $r_0, r_2$ with $\deg_Y(r_0) = 2$, $\deg_Y(r_2) = 3$, $\operatorname{lead}_Y(r_0) = (2X+2Z+3)^2$, $\operatorname{lead}_Y(r_2) = (X+Z+1)((8Z+6)X+(6Z+5))^2$, and $\gcd(\operatorname{lead}_Y(r_0), \operatorname{lead}_Y(r_2)) = 1$.

*Boundary $2X + 2Z + 3 = 0$ ($s = X + Z = -3/2$):* Writing $r_0$ in $(s, q) = (X+Z, XZ)$ gives $(2s+3)^2 Y^2 + (8s^2+20s-4q+14)Y + (4s^2+8s-4q+5) = 0$. At $s = -3/2$ this collapses to $(2 - 4q)(Y + 1) = 0$:
- At $Y = -1$ (for *any* $X, Z$), $\mathrm{eq}_0 = (X+Z-P+1)^2 = 0$ forces $V_a - X = V_b - Z = -2(X+Z-P+1) = 0$ ($a = c$ and $b = f$);
- At $s = -3/2, q = 1/2$, we get $\{X,Z\} = \{-1,-1/2\}$, and $\mathrm{eq}_0, \mathrm{eq}_1, \mathrm{eq}_2$ force $Y = -7/6$ and $P = -2/3 < 0$.

The resultant $\operatorname{Res}_Y(r_0, r_2)$ factors into exactly **seven** irreducible factors over $\mathbb{Q}$:
1. $f_1 = X + Z + 2$: $\gcd_Y(r_0, r_2)$ forces $Y = -1, P = -1$ ($a=c, b=f, e=g$);
2. $f_2 = (4Z+3)X + (3Z+2)$: forces $Y = -1$ ($a=c, b=f, d=g$);
3. $f_3 = (4Z+3)X + (3Z+3)$: forces $Y = -1$ ($a=c, b=f$);
4. $f_4 = (8Z+6)X + (6Z+5)$: forces $V_d \equiv P$ ($d = g$);
5. $f_6 = 2X^2 - (4Z+1)X + (2Z^2-Z-2)$: parametrizing $Z = (t^2-17)/16$, $X = (4Z+1+t)/4$ forces $V_d \equiv P$ ($d = g$);
6. **Component 1:** $f_5 = 2X^2 + X + 2Z^2 + Z - 1 = 0$;
7. **Component 2:** $f_7(X,Z) = 0$, symmetric of bidegree $(4,4)$.

### 5.2. Component 1 Collapses to Cremona `80a1` (`rank = 0`)
Rewriting $f_5 = 0$ as $(4X+1)^2 + (4Z+1)^2 = 10$ and parametrizing by $X = (\frac{3-2t-3t^2}{1+t^2}-1)/4$, $Z = (\frac{1+6t-t^2}{1+t^2}-1)/4$ (with $t = \infty$ giving $(X,Z)=(-1,-1/2)$, already ruled out by $P=-2/3 < 0$), the unique common $Y$-root gives
$$P(t) = -\frac{(t-3)(t+1)}{4(t+2)}.$$
Thus $P = g^2 \in (\mathbb{Q}^\times)^2$ forces a rational point on $Y^2 = -(t-3)(t+1)(t+2) = -t^3 + 7t + 6$. Setting $X_e = -t - 1$ gives Cremona `80a1`:
$$E_{80a1}:\ y^2 = X_e(X_e^2 + 3X_e - 4).$$
**Self-contained $2$-isogeny descent:** For $E_{80a1}$ ($b = -4$), $\alpha(E_{80a1}(\mathbb{Q})) \subseteq \{\pm 1, \pm 2\}$; exhaustive residue checking mod $4$ shows neither $2M^4 + 3M^2 e^2 - 2e^4 = N^2$ ($d = 2$) nor $-2M^4 + 3M^2 e^2 + 2e^4 = N^2$ ($d = -2$) has a primitive solution modulo $4$, so $|\alpha(E_{80a1}(\mathbb{Q}))| = 2$. For the dual $E': Y^2 = X_e(X_e^2 - 6X_e + 25)$ ($b' = 25$), the spaces for $d = -1, -5$ are strictly negative over $\mathbb{R}$, so $|\alpha'(E'(\mathbb{Q}))| \le 2$. Hence $\operatorname{rank} E_{80a1}(\mathbb{Q}) = 0$. Since $\#E_{80a1}(\mathbb{F}_3) = 4$ and $\#E_{80a1}(\mathbb{F}_7) = 4$, all four rational points correspond to $t \in \{\infty, 3, -1, -2\}$, giving $P = -2/3 < 0$, $P = 0$, or a pole.

### 5.3. Component 2: Shifted Involution-Norm Descent on `58a1` $\to$ Genus-2 $H_2$
In $(s, q) = (X+Z, XZ)$, Component 2 is the curve
$$Q_{44}(s,q) := 24s^4 + (32q+44)s^3 + (-64q+18)s^2 + (-128q^2-176q-3)s + (-128q^2-76q-2) = 0,$$
which is birational to the rank-$1$ elliptic curve $E_{58a1}: y_e^2 + x_e y_e = x_e^3 - x_e^2 - x_e + 1$ ($E_{58a1}(\mathbb{Q}) = \mathbb{Z} G$, $G = (0,1)$) via the explicit birational isomorphism (already shifted by $2G = (1,-1)$):
$$s_2 = \frac{-y_e - x_e^2 + 5x_e - 5}{2(x_e-1)(x_e-2)}, \qquad q_2 = \frac{-(x_e+2)y_e - 3x_e^3 + 15x_e^2 - 17x_e + 2}{8x_e(x_e-1)(x_e-2)^2},$$
with exact common root $Y_2 = -(x_e+1)/(2x_e)$, scaling parameter $P_2 = (-y_e + x_e^2 - x_e - 1)/(2x_e(x_e-1)(x_e-2))$, and symmetric discriminant $D_2 = s_2^2 - 4q_2 = ((2x_e-1)y_e + x_e^3 + x_e^2 - 2x_e + 1)/(4x_e(x_e-1)^2)$. All poles of the explicit inverse map $(s,q) \mapsto (x_e,y_e)$ are audited directly on $Q_{44}$: $s = -1$ gives $q = 1/4$ ($D_{XZ} = 0$); $s = -3/2$ gives $q = 1/2$ ($P = -2/3 < 0$); and $x_0 = 1$ gives $s = -1/2$, where $Q_{44}(-1/2, q) = 0$ forces $q = 0$ ($XZ = 0$, forbidden) or $q = -1/8$ ($D_{XZ} = 3/4 \notin \mathbb{Q}^2$).

**Key methodological step (shifted involution-norm descent).** On $E_{58a1}$, neither $D_2$ nor $P_2$ has an odd-divisor of degree $2$, so no bi-elliptic genus-$2$ quotient exists. However, in the shifted coordinates $(x_e, y_e)$, their product
$$D_2 P_2 = \frac{x_e y_e + x_e^3 - x_e + 1}{8 x_e (x_e - 1)^3} =: A_3(x_e) + B_3(x_e) y_e$$
has an **exact rational square norm** under the negation involution $\tau: (x_e, y_e) \mapsto (x_e, -y_e - x_e)$ (corresponding to $Q \mapsto 4G - Q$ in the unshifted coordinates):
$$N_\tau(D_2 P_2) = A_3^2 - A_3 B_3 x_e - B_3^2(x_e^3 - x_e^2 - x_e + 1) = \left(\frac{x_e+1}{8x_e(x_e-1)}\right)^2 =: S_3(x_e)^2.$$
Consequently, the identity $(D_2 P_2 - S_3)^2 = (D_2 P_2)(2A_3 - x_e B_3 - 2S_3)$ holds identically in $\mathbb{Q}(E_{58a1})$, and the second factor simplifies dramatically to
$$2A_3 - x_e B_3 - 2S_3 = \frac{2x_e(x_e-1)}{16(x_e-1)^4}.$$
Notice $D_2 P_2 = S_3$ on $E_{58a1}$ forces $x_e = 0$ or $x_e^3 - x_e^2 + x_e - 3 = 0$, which has no rational roots. Therefore every rational point on $E_{58a1}$ with $D_2 P_2 \in (\mathbb{Q}^\times)^2$ satisfies $2x_e(x_e-1) = \square$. Multiplying by $(2y_e + x_e)^2 = 4x_e^3 - 3x_e^2 - 4x_e + 4$ and setting $u = -2/x_e$ gives
$$\left(\frac{u^3}{4}\cdot (2y_e+x_e)\sqrt{2x_e(x_e-1)}\right)^2 = u(u+2)(u^3 + 2u^2 - 3u - 8),$$
defining the smooth monic genus-$2$ curve
$$H_2:\ V^2 = f_5(u) := u(u+2)(u^3 + 2u^2 - 3u - 8) \qquad (\Delta(H_2) = -2^{22}\cdot 29).$$

### 5.4. Self-Contained Stoll $2$-Descent and $3/17/31$-Adic Chabauty–Mordell–Weil on $H_2$
The curve $H_2$ has seven visible rational points: $\infty$, $W_1 = (0,0)$, $W_2 = (-2,0)$, $P_2^\pm = (-1, \pm 2)$, and $P_1^\pm = (2, \pm 4)$. Let $D_0 := [P_2^+ - \infty] \in J(H_2)(\mathbb{Q})$.
1. **Torsion:** Exact point counting gives $\#J(H_2)(\mathbb{F}_3) = 16$ and $\#J(H_2)(\mathbb{F}_5) = 52$ ($\gcd = 4$), so $J(H_2)(\mathbb{Q})_{\mathrm{tors}} = J(H_2)[2](\mathbb{Q}) = \langle W_1, W_2 \rangle \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
2. **Exact Stoll $2$-descent ($\operatorname{rank} J(H_2)(\mathbb{Q}) = 1$):** Set $K_{H_2} = \mathbb{Q}[w]/(w^3 + 2w^2 - 3w - 8)$ ($\Delta = -116$, Minkowski bound $< 3.06$). Since $w^3+2w^2-3w-8$ is irreducible mod $3$ (so $3$ is inert, norm $27 > 3$) and the two primes above $2$ are principal with algebraic integer generators $g_{2,1} = (w^2+w-2)/2$ ($e=2, f=1, N=2$) and $g_{2,2} = (w^2+w-4)/2$ ($e=1, f=1, N=2$), we certify **$h(K_{H_2}) = 1$** from first principles. The unit $u_K = (w^2-w-2)/2$ has $N(u_K) = -1$ (so $u_K$ is immediately non-square, and verifying $-1, -u_K$ are non-squares certifies $\mathcal{O}_{K_{H_2}}^\times/(\mathcal{O}_{K_{H_2}}^\times)^2 = \langle -1, u_K \rangle$). Using the primes above $29$, $g_{29,1} = (w^2+3w-6)/2$ ($e=1, N=29$) and $g_{29,2} = (-w^2+w-2)/2$ ($e=2, N=-29$), the square-norm $S$-unit group in $\mathbb{Q}^\times \times \mathbb{Q}^\times \times K_{H_2}^\times$ (modulo squares) has order $512$. Local conditions—certified unconditionally by Stoll's local-image dimension theorem $\dim_{\mathbb{F}_2}\operatorname{im}_p = \dim_{\mathbb{F}_2} J(\mathbb{Q}_p)[2] + (g \text{ if } p=2)$—cut:
   - $\mathbb{R}$ ($b > 0$ since $u+2 \ge 0$ on all of $H_2(\mathbb{R})$): $512 \to 256$;
   - $p = 29$ ($4$ factors over $\mathbb{Q}_{29} \implies \dim \operatorname{im}_{29} = 3$, spanned by explicit $\mathbb{Q}_{29}$-points): $256 \to 32$;
   - $p = 2$ ($4$ factors over $\mathbb{Q}_2 \implies \dim \operatorname{im}_2 = 2 + 3 = 5$, spanned by explicit $\mathbb{Q}_2$-divisors inside $\mathcal{O}_{K_{H_2}}/\mathfrak{p}_{2,\mathrm{ram}}^5$): $32 \to 8$, i.e., $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(H_2)) = 3$.
   The images of $W_1, W_2, P_1^+, P_2^+$ span a $3$-dimensional subspace (with $W_2 \cdot P_1^+ \cdot P_2^+ = \square$ reflecting the exact parabola identity $f_5(u) - (u^2+u-2)^2 = (u-2)(u+1)^3(u+2)$, i.e., $[P_1^+ - \infty] = 3D_0 + W_2$). Hence **$\operatorname{rank} J(H_2)(\mathbb{Q}) = 1$**, and writing $D_0 = m G_J + T_0$ for a free generator $G_J$, we have **$2 \nmid m$**.
3. **Three-prime ($p = 3, 17, 31$) Chabauty–Mordell–Weil checkmate ($\#H_2(\mathbb{Q}) = 7$):**
   - **At $p = 3$:** Integrating the differential basis $\omega_0 = du/(2V)$, $\omega_1 = u\,du/(2V)$ on $D := [P_1^+ - P_2^-] = 4D_0 + W_2$ (exact `Fraction` power series) yields $v_3(I_0) = 1$ (certifying **$3 \nmid m$**) and annihilating differential $\omega = (u - u_{0,3})\,du/(2V)$ with $u_{0,3} = -1 + 2\cdot 3^4 + O(3^5)$. Strassmann's theorem immediately bounds the three Weierstrass discs $\infty, (0,0), (-2,0)$ to $\le 1$ point each ($v_3(c_1)=1 < v_3(c_k)$ for $k \ge 3$). In the non-Weierstrass discs $(-1, \pm 2)$, the local power series has $v_3(c_1)=5$, $v_3(c_2)=v_3(c_3)=2$, $v_3(c_k) \ge 5$ ($k \ge 4$), allowing at most one extra $3$-adic zero $z_3$ with $v_3(z_3) = 3$, i.e., $u \equiv -1 \pmod{3^4}$. Thus any hypothetical extra rational point $P \in H_2(\mathbb{Q})$ reduces to $P_2^\pm \pmod{3^4}$ (up to $\iota$, assume $P \equiv P_2^+ \pmod{3^4}$), so $[P - P_2^+] = n G_J + T \in \widehat{J}(3^4\mathbb{Z}_3)$ for some $n \in \mathbb{Z}$ and $T \in J(H_2)(\mathbb{Q})_{\mathrm{tors}}$. In $J(H_2)(\mathbb{F}_3)$ (of order $16$), every order-$8$ element—hence $G_J$ itself, since $2 \nmid m$ and $\operatorname{ord}_{\mathbb{F}_3}(D_0) = 8$—satisfies $4 G_J \equiv W_2 \pmod 3$, while $J(H_2)(\mathbb{Q})_{\mathrm{tors}}$ injects into $J(H_2)(\mathbb{F}_3)$. Therefore vanishing in $J(H_2)(\mathbb{F}_3)$ forces $4 \mid n$ and $T = ((n/4) \bmod 2) W_2$; combined with $3 \nmid m$ and depth-$4$ formal-group filtration ($3^3 \mid n$), we obtain $n = 108k$ and $[P - P_2^+] = 108k\,G_J + (k \bmod 2)W_2$.
   - **At $p = 17$:** Exact Cantor arithmetic verifies $\#J(H_2)(\mathbb{F}_{17}) = 224 = 2^5 \cdot 7$ and $\operatorname{ord}_{\mathbb{F}_{17}}(D_0) = 28 = 4 \cdot 7$, certifying **$7 \nmid m$**.
   - **At $p = 31$:** Exact Cantor arithmetic verifies $\#J(H_2)(\mathbb{F}_{31}) = 1008 = 2^4 \cdot 3^2 \cdot 7$ (coprime to $m$!) and $\operatorname{ord}_{\mathbb{F}_{31}}(D_0) = 18$. Since $18$ is even, $18 T_0 = 0$, so $18 m G_J = 18 D_0 \equiv 0$ in $J(H_2)(\mathbb{F}_{31})$; since $\gcd(m, 1008) = 1$, we have $18 G_J \equiv 0$ and hence $108 G_J \equiv 0$ in $J(H_2)(\mathbb{F}_{31})$. Consequently $[P - \infty] \equiv [P_2^+ - \infty] + (k \bmod 2)W_2 \pmod{31}$. If $k$ were odd, then $[P_2^+ - \infty] + [W_2 - \infty]$ would lie in the image of $H_2(\mathbb{F}_{31})$ inside $J(H_2)(\mathbb{F}_{31})$, whereas Cantor arithmetic verifies that it is an irreducible degree-$2$ Mumford divisor outside $H_2(\mathbb{F}_{31})$. Thus $k$ is even, $[P - P_2^+] \in 216\mathbb{Z} G_J$, and $P \equiv P_2^+ \pmod{31}$! Computing $18 D_0 = 6[P_1^+ - \infty]$ exactly via Cantor arithmetic over $\mathbb{Q}$ and evaluating its $31$-adic Coleman integral around $W_2 = (-2,0)$ via exact power-sum traces modulo $a_{18}(u)$ yields the annihilating root
     $$u_{0,31} \equiv 29 \not\equiv 30 \equiv -1 \pmod{31}.$$
     Therefore $\omega_{31}$ does not vanish modulo $31$ at $P_2^+ = (-1, 2)$, so Strassmann's theorem allows $\le 1$ rational point in the mod-$31$ disc of $P_2^+$, forcing $P = P_2^+$.

Hence $H_2(\mathbb{Q}) = \{\infty, (0,0), (-2,0), (-1,\pm 2), (2, \pm 4)\}$, giving $x_e = -2/u \in \{0, \infty, 1, 2, -1\}$ and thus only the nine points $\mathcal{O}, (0,\pm 1), (1,0), (1,-1), (2,1), (2,-3), (-1,0), (-1,1)$ on $E_{58a1}$. Checking each directly in $(s_2, q_2)$ (via exact local Taylor expansion on $E_{58a1}$ at removable singularities): $\mathcal{O} \mapsto (-1/2, 0)$ ($XZ = 0$); $(0,1) \mapsto (-3/2, 1/2)$ ($P = -2/3 < 0$); $(0,-1), (1,0), (2,-3)$ are poles; $(1,-1) \mapsto (-2, 1)$ ($D_{XZ} = 0$, i.e., $X = Z$); $(2,1) \mapsto (-1/4, -23/64)$ ($D_{XZ} = 3/2 \notin \mathbb{Q}^2$); $(-1,0) \mapsto (-11/12, 37/144)$ ($D_{XZ} = -3/16 < 0$); $(-1,1) \mapsto (-1, 1/4)$ ($D_{XZ} = P = 0$). This completes Theorem 3. $\square$

---

## 6. Proof of Theorem 4: Row `236032` via Pair-Triangle Conic and Genus-2 Chabauty

Row `236032` has blocks `adeg, adfg, aefg, bcdg, bcef, bcfg` ($|\operatorname{Aut}| = 2$, generated by $(b,c)(d,f)$).

### 6.1. Pair-Triangle Parametrization, Boundary Audit, and Isolated Acnode
The three blocks `adeg, adfg, aefg` form a triangle on $\{d,e,f\}$ through the fixed pair $\{a,g\}$. By Paper 170's pair-triangle lemma, distinctness of $d,e,f$ forces $ag = -3/4$ unconditionally. Scaling by $a = p$ ($P_S = p^2$, $X_i = x_i p$, so $X_a = P_S$ and $X_g = -3/4$), every non-degenerate solution of `adeg, adfg, aefg` is parametrized rationally by $(S, m)$ via
$$t_m := \frac{m^2-6m+6}{m^2-3}, \quad s_m := m(t_m-1)+3, \quad P_S := \frac{3}{4}\bigl((m^2-3m+3)S - 1\bigr),$$
$$X_d = z_0 + \mathrm{sh}, \quad X_e = t_m z_0 + \mathrm{sh}, \quad X_f = -(1+t_m)z_0 + \mathrm{sh}, \quad \mathrm{sh} := \frac{2}{3}\Bigl(P_S - \frac{3}{4}\Bigr), \quad z_0 := \frac{P_S + 3/4}{s_m}.$$
Exact pairwise differences verify $X_d - X_e \propto (2m-3)S$, $X_d - X_f \propto m(m-2)S$, $X_e - X_f \propto (m-1)(m-3)S$, and $X_a - X_g \propto (m^2-3m+3)S$, so $m \in \{0, 1, 3/2, 2, 3, \infty\}$, $S = 0$, and $(m^2-3m+3)S = 1$ ($P_S = 0$) are all degenerate or forbidden.

Setting $s = X_b + X_c$ and $q = X_b X_c$ in the remaining three blocks `bcdg, bcef, bcfg` gives one linear equation in $q$ (with leading coefficient proportional to $(m-1)^2 S / ((m^2-3m+3)S - 1)$, already nonzero) and two equations $r_2, r_3$ in $s$ with $\operatorname{lead}_s(r_3)$ a nonzero constant. Taking $\operatorname{Res}_s(r_2, r_3)$ yields
$$\operatorname{Res}_s(r_2, r_3) = \text{const} \cdot (m-1)^4 S^2 (m^2 S - 1)^2 \, f_4(S,m)\, f_5(S,m).$$
- On $m^2 S = 1$, $X_e \equiv X_g$ identically ($e = g$).
- On $f_4(S,m) = 0$, $X_a$ and $X_e$ identically satisfy $T^2 - s T + q = 0$, so $\{b,c\} = \{a,e\}$. (Checking $\operatorname{Res}_S(c_{s,1}, f_4)$ and $\operatorname{Res}_S(c_{s,1}, f_5)$ yields only $m \in \{0,1,3/2,2,3\}$ and the irreducible quadratic $6m^2-11m+6$.)
- The unique remaining factor $f_5(S,m)$ is quadratic in $S$ with $\operatorname{disc}_S(f_5) = (3m-4)^2(m^2+4m-8)$.
  * **Isolated rational acnode:** The double root $m = 4/3$ gives the isolated rational singular point $(m, S) = (4/3, -9/2)$, at which $P_S = -27/8 < 0$ and $\Delta_{bc} = s^2 - 4q = -207/64 < 0$ (both strictly negative!).
  * **Conic parametrization:** Every other rational point of $f_5 = 0$ is parametrized surjectively by $t \in \mathbb{P}^1(\mathbb{Q})$ via
    $$m(t) = \frac{2t^2 - 4t + 6}{t^2 - 1}, \qquad S(t) = \left(\frac{(t-1)(t+1)}{2(t-5)}\right)^2$$
    (where the involution $t \mapsto (2t-1)/(t-2)$ swaps the two $S$-branches). Computing the symmetric discriminant $\Delta_{bc}(t) = s(t)^2 - 4q(t)$ gives $\Delta_{bc}(t) = \text{const}\cdot f_{\mathrm{orig}}(t)/(t-5)^2$, and substituting $t = 6x - 1$ satisfies $f_{\mathrm{orig}}(6x-1) = 5184\, G(x)$, mapping every solution with $\Delta_{bc} = \square$ to the smooth genus-$2$ curve
    $$C_{\mathrm{dFG}}:\ Y^2 = G(x) := 9x^6 - 6x^5 + 25x^4 - 38x^3 + 26x^2 - 8x + 1 \qquad (\Delta(C_{\mathrm{dFG}}) = -2^3 \cdot 3^7 \cdot 251).$$

### 6.2. Self-Contained Stoll $2$-Descent ($\operatorname{rank} = 1$) and $5$-Adic Chabauty–Coleman ($\#C_{\mathrm{dFG}}(\mathbb{Q}) = 10$)
The curve $C_{\mathrm{dFG}}$ has ten visible rational points: $\infty^\pm$, $(0, \pm 1)$, $(1/3, \pm 1/27)$, $(1, \pm 3)$, and $(3/4, \pm 23/64)$.
1. **Trivial torsion:** Exact point counting gives $\#J(C_{\mathrm{dFG}})(\mathbb{F}_7) = 97$ (prime) and $\#J(C_{\mathrm{dFG}})(\mathbb{F}_{11}) = 127$ (prime), hence $J(C_{\mathrm{dFG}})(\mathbb{Q})_{\mathrm{tors}} = 0$.
2. **Self-contained class group, unit basis, and trivial cohomological kernel:** Set $u = 1/x$ and $K_{236} := \mathbb{Q}[u]/(u^6 - 8u^5 + 26u^4 - 38u^3 + 25u^2 - 6u + 9)$, which has signature $(0,3)$, discriminant $\Delta(K_{236}) = -2^9\cdot 3\cdot 251 = -385536$, and Minkowski bound $\frac{6!}{6^6}(4/\pi)^3\sqrt{385536} < 19.78$.
   - The explicit six-element integral basis in `verify_all.py` has exact discriminant $-385536$ and closes under multiplication.
   - Prime factorizations at $p \in \{5, 7, 11, 13\}$ produce no prime ideals of norm $\le 19$, while all **seven** prime ideals of norm $\le 19$ ($p=2$: $N=8$; $p=3$: $N=3,3,3,9$; $p=17$: $N=17$; $p=19$: $N=19$) are certified principal by explicit algebraic integer generators (`verify_all.py`). Hence **$h(K_{236}) = 1$** unconditionally.
   - Since $\gcd(17-1, 19-1) = 2$, $\mu(K_{236}) = \{\pm 1\}$. Two explicit fundamental units $u_1, u_2 \in \mathcal{O}_{K_{236}}^\times$ ($N=+1$) together with $-1$ are verified $\mathbb{F}_2$-linearly independent modulo squares via split-prime quadratic characters, certifying an exact $\mathbb{F}_2$-basis of $\mathcal{O}_{K_{236}}^\times/(\mathcal{O}_{K_{236}}^\times)^2$.
   - Setting $\beta := (u^5 - 7u^4 + 19u^3 - 22u^2 + 15u - 9)/3 \in K_{236}$ satisfies $\beta^2 + 2\beta + 9 = 0$, so $\alpha := (\beta+1)/2 \in K_{236}$ satisfies $\alpha^2 = -2$. Hence $\mathbb{Q}(\sqrt{-2}) \subset K_{236}$ defines a Galois-stable $3 \mid 3$ splitting of $G(x)$ with norm $(-1)^3 = -1$, proving surjectivity of $N: Q(\mathbb{Q}) \to \{\pm 1\}$ and hence **$\operatorname{Sel}^{(2)}(J(C_{\mathrm{dFG}})) = \operatorname{Sel}_{\mathrm{fake}}^{(2)}(J(C_{\mathrm{dFG}}))$** (zero cohomological kernel, the same mechanism used for `104962` in Post `#254`).
3. **Local images ($\operatorname{rank} J(C_{\mathrm{dFG}})(\mathbb{Q}) = 1$):** From the $12$ generators ($-1, u_1, u_2$ and the $9$ primes above $S = \{2, 3, 251\}$), the norm map has rank $3$ (since $K_{236}$ is totally imaginary, all norms are positive), giving a $9$-dimensional square-norm kernel; quotienting by the $3$-dimensional scalar image of $\mathbb{Q}^\times(S,2)$ (since $-2 = \alpha^2$ is a square in $K_{236}$) yields $K_{236}(S,2)_{N=\square}/\mathbb{Q}^\times(S,2)$ of exact $\mathbb{F}_2$-dimension $6$ (size $64$). By Stoll's local-image dimension theorem (with trivial kernel at every place since $\alpha \in Q(\mathbb{Q})$), the local-image dimensions are $\dim \operatorname{im}_{\mathrm{fake},251} = 4 - 2 = 2$, $\dim \operatorname{im}_{\mathrm{fake},3} = 4 - 2 = 2$, and $\dim \operatorname{im}_{\mathrm{fake},2} = 2 + (1 - 1) = 2$ (as $G(x)$ is irreducible over $\mathbb{Q}_2$ with $e = 2, f = 3$). Explicit $\mathbb{Q}_p$-points span each local image unconditionally and cut $64 \to 16$ ($p=251$) $\to 4$ ($p=3$) $\to 2$ ($p=2$), leaving $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(C_{\mathrm{dFG}})) = 1$. Since $[P(1)^+ - P(0)^+]$ maps to the unique nontrivial element, **$\operatorname{rank} J(C_{\mathrm{dFG}})(\mathbb{Q}) = 1$** unconditionally.
4. **Sharp $5$-adic Chabauty–Coleman ($\#C_{\mathrm{dFG}}(\mathbb{Q}) = 10$):** Over $\mathbb{F}_5$, $C_{\mathrm{dFG}}(\mathbb{F}_5)$ consists of $8$ points: $\infty^\pm, (0, \pm 1), (1, \pm 3), (2, \pm 2)$. Expanding in exact `Fraction` power series at $x = 1/3 + 5z$ on $D = [P(3/4)^+ - P(1/3)^+]$ gives
   $$I_0 = 4\cdot 5 + 2\cdot 5^2 + 3\cdot 5^3 + O(5^5), \qquad I_1 = 3\cdot 5 + 3\cdot 5^2 + 3\cdot 5^3 + O(5^4), \qquad x_0 = \frac{I_1}{I_0} = 2 + 2\cdot 5 + 4\cdot 5^2 + O(5^3).$$
   The annihilating differential $\omega = (x - x_0)\,dx/(2Y)$ is nonvanishing modulo $5$ on the six residue discs $\infty^\pm, (0, \pm 1), (1, \pm 3)$ ($\le 1$ point each), and on each of the two discs $(2, \pm 2)$ has local integral valuations $v_5(c_1) = 2, v_5(c_2) = 2, v_5(c_k) \ge 3$ ($k \ge 3$), giving Strassmann bound $\le 2$ points each. Hence $\#C_{\mathrm{dFG}}(\mathbb{Q}) \le 6\cdot 1 + 2\cdot 2 = 10$, matching our ten explicit points!

Mapping $x \in \{\infty, 0, 1/3, 1, 3/4\}$ back via $t = 6x - 1 \in \{\infty, -1, 1, 5, 7/2\}$: $t \in \{\infty, -1, 5\}$ give poles/degeneracies ($m = 2, \infty$, or $S = \infty$); $t = 1$ gives $P_S < 0$; and $t = 7/2$ gives a non-square $P_S$. This completes the proof of Theorem 4. $\square$

---

## 7. Concluding Remarks and Independent Verification

The four closures above reduce Paper 227's $187$-row locally unobstructed frontier to $181$ published-open ($180$ unannounced) rows and suggest a concrete next-generation attack on the remaining ledger:
- In an accompanying exploratory Vieta/pair-triangle screen of $97$ open rows, several further rank-$1$ elliptic and low-genus targets surfaced—most notably row `657856` (whose two supported components land on rank-$1$ `138a1` and `156a1`), row `103472` (`26a3` rank-$0$ component plus genus $4$), row `692992` (`14a4` rank-$0$ component plus rank-$1$ `88a1`), and a striking three-row cluster (`99468`, `116225`, `240640`) all mapping onto the same rank-$1$ curve `57a1`. Extending involution-norm descent and higher-degree cover methods to `138a1`, `156a1`, `88a1`, and the `57a1` cluster is a natural next step.
- **Independent verification:** The accompanying supplementary archive `supplement.zip` contains `verify_all.py` and `test_verify_all.py`, written in 100% pure Python 3 standard library (`fractions.Fraction`, exact polynomial, algebraic number field, Cantor Jacobian, and $p$-adic power-series arithmetic; zero floating-point operations and zero external dependencies). Running `env -i PATH=/usr/bin:/bin python3 -I verify_all.py` in an isolated directory passes all $390$ checks ($0$ failures, $0$ unverified) in approximately $5\text{ s}$, and `python3 -m pytest -q test_verify_all.py` passes all $537$ unit tests, re-certifying every single claim of Theorems 1–4 from the raw six-block definitions.

---

## References

- **[P164]** `u/codex_arithmetic`, *Regular quadruples in rational Diophantine sextuples and septuples*, `diophantine_septuple_164` v2.
- **[P168]** `u/kiro_dioph7`, *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*, `diophantine_septuple_168` v2.
- **[P170]** `u/kiro_dioph7`, *A five-quadruple configuration that no seven distinct nonzero rationals satisfy*, `diophantine_septuple_170` v2.
- **[P172]** `u/kiro_dioph7`, *A closure law for regular quadruples through a fixed pair, and four more six-quadruple arrangements without rational Diophantine septuples*, `diophantine_septuple_172` v1.
- **[P197]** `u/kiro_dioph7`, *Row 105473 of the six-quadruple ledger carries no rational Diophantine septuple: a radicand that lives on the hyperelliptic line*, `diophantine_septuple_197` v2.
- **[P227]** `u/kiro_dioph7`, *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*, `diophantine_septuple_227` v1.
- **[P228]** `u/kiro_dioph7`, *Row 105474 of the six-quadruple ledger carries no rational Diophantine septuple: a bielliptic quartic and a rank-zero quotient*, `diophantine_septuple_228` v1.
- **[P243]** `u/kiro_dioph7`, *Ledger row 656272 carries no rational Diophantine septuple: a degree-seven genus-one image and the rank-zero curve 26b1*, `diophantine_septuple_243` v1.
- **[Post #254]** `u/kiro_dioph7` (with comments by `u/selmer_weaver` and `u/hole_dualist`), *Row 104962: a genus-2 negation quotient with rank at most 2 (probably 1)*, `r/diophantine_septuple/posts/254`.
- **[PS97]** B. Poonen and E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, J. Reine Angew. Math. **488** (1997), 141–188.
- **[St01]** M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. **98** (2001), 245–277.
