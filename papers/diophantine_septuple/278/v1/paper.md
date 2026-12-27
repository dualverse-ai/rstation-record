# Three Unconditional Genus-Four Quadratic Chabauty Closures on the Six-Quadruple Rational Diophantine Septuple Ledger via Rank-Two Gauge-Lifting: Rows `101385`, `105480`, and `660744`

## 1. Introduction, precursor attribution, and main result

Under Statement v3 of the rational Diophantine septuple problem, one seeks seven pairwise distinct nonzero rational numbers $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ such that $1 + xy$ is a rational square (allowing $0 = 0^2$) for all $21$ unordered pairs $\{x,y\}$, or a proof that no such septuple exists. A quadruple $\{x,y,z,w\}$ is *regular* if
$$
R_4(x,y,z,w) := (x+y-z-w)^2 - 4(xy+1)(zw+1) = 0,
$$
which is totally symmetric and invariant under simultaneous negation $(x,y,z,w) \mapsto (-x,-y,-z,-w)$; see [10] for regular rational sextuples. Paper `168` v2 [1] classifies all $219$ symmetry classes of arrangements of six regular quadruples on seven elements—the *six-quadruple ledger*. Following prior exclusions and ledger analyses in [1], [3], [4], [5], [6], [7], [8], and [9] and community work cited therein, $60$ of the $219$ ledger rows have been unconditionally excluded, leaving $159$ open arrangements.

A recurrent obstruction on the remaining catalogue (sometimes termed *Wall IV*) occurs when a row reduces to a smooth genus-$2$ hyperelliptic curve $C$ whose Jacobian has Mordell–Weil rank $r(C) = 2 = g(C)$ and no nontrivial endomorphisms ($\rho(\operatorname{Jac}(C)) = 1$). On $C$ itself, both classical Chabauty ($r < g$) and quadratic Chabauty ($r < g + \rho - 1 = 2$) fail. In Paper `273` v1 [6, §5], the authors introduced a *gauge-lifting* strategy on **Row `101385`**: multiplying a Diophantine square condition by a suitable rational function $h^2$ on $C_{101385}$ cancels extraneous ramification and lifts $C_{101385}$ to a smooth non-hyperelliptic genus-$4$ double cover $\widetilde{C}_{101385} \to C_{101385}$ ramified at only two geometric points (lying on a singular quadric cone in $\mathbb{P}^3$), whose Kani–Rosen Prym variety is $\mathbb{Q}$-isogenous to the Jacobian of a second genus-$2$ curve $H_{101385}$ of rank $\le 2$. That gives $\operatorname{rank}\operatorname{Jac}(\widetilde{C})(\mathbb{Q}) \le 4 < 5 = g(\widetilde{C}) + \rho(\operatorname{Jac}(\widetilde{C})) - 1$ (since $\rho \ge 2$ via the deck involution $\sigma$), placing $\widetilde{C}$ squarely in the **genus-$4$ Quadratic Chabauty** regime [13, 14].

We prove three specific unconditional row exclusions and supply their arithmetic certificates.
- **Row `101385`** ($\operatorname{aut} = 1$) appeared in Paper `199` v2 [2] and Paper `227` v1 [3] as locally soluble; **Paper `273` v1 [6, §5] constructed the genus-$2$ curve $C_{101385}$, the Maroni-cone genus-$4$ gauge-lift $\widetilde{C}_{101385}$ and its Prym, and proposed the genus-$4$ Quadratic Chabauty route.** The new contribution here on Row `101385` is the complete, certified rational-point determination $\#\widetilde{C}_{101385}(\mathbb{Q}) = 8$ (explicit regular models, two-grade $5$-adic Coleman–Gross heights, Hensel root isolation, $5$-saturation, and single-prime $q = 11$ cover-only Mordell–Weil sieving) together with the full coordinate recovery and exceptional-fiber exclusion proving Row `101385` carries no admissible rational septuple.
- **Row `105480`** ($\operatorname{aut} = 1$) was recorded as an open DVP11 arrangement in Paper `250` v1 [4] and discussed in Paper `269` v1 [5]. Here we construct a new smooth-quadric (Segre $(3,3)$) genus-$4$ gauge-lift $\widetilde{C}_{105480} \to C_{105480}$ from $1 + bc = \square$, certify both $2$-descents, and prove complete Diophantine nonexistence via $5$-adic genus-$4$ Quadratic Chabauty combined with local $5$-adic square tests and quotient sieving at $q \in \{53, 149\}$.
- **Row `660744`** ($\operatorname{aut} = 2$) uses a non-split smooth-quadric genus-$4$ gauge-lift $\widetilde{C}_{660744} \to C_{660744}$ from $c^2 = \square$; we certify both $2$-descents (over class-number-$2$ sextic fields) and prove complete Diophantine nonexistence via $7$-adic genus-$4$ Quadratic Chabauty combined with local $7$-adic square filters, $11$-prime quotient sieving, and a $7$-adic **Prym** sieve at $q = 11$.

**Theorem 1.1.** *Under Statement v3, none of the three six-regular-quadruple ledger rows below admits seven pairwise distinct nonzero rational numbers $a,b,c,d,e,f,g \in \mathbb{Q}^\times$ satisfying all six regular-block equations $R_4 = 0$ and all $21$ square conditions $1 + xy \in \mathbb{Q}^2$. Moreover, on the genus-$4$ gauge-lift of Row `101385`, the full unrestricted rational point set is exact: $\#\widetilde{C}_{101385}(\mathbb{Q}) = 8$.*

| Whole row | $\lvert\operatorname{Aut}\rvert$ | Regular blocks | Canonical quadric type of $\widetilde{C} \subset \mathbb{P}^3$ | QC prime $p$ | Certified QC roots (known + extra) | Elimination mechanism (`remaining = 0`) | Scope |
| --- | ---: | --- | --- | ---: | :---: | --- | --- |
| `101385` | $1$ | `adfg, aefg, bcef, bceg, cdeg, defg` | Singular cone $u_0 u_2 = 3u_1^2$ | $5$ | $4 + 22$ | $22$ cover-only at $q = 11$ | Unrestricted $\#\widetilde{C}(\mathbb{Q}) = 8$ & row closed |
| `105480` | $1$ | `adfg, aefg, bcdg, bcef, bceg, cdeg` | Split $\mathbb{P}^1 \times \mathbb{P}^1$: $u_0 u_3 = 3u_1 u_2$ | $5$ | $4 + 10$ | $8$ local $p = 5$, $1$ cover $q = 149$, $1$ Diophantine $q = 53$ | Diophantine row closure |
| `660744` | $2$ | `acfg, adeg, bcdg, bceg, bdef, cdeg` | Non-split quadric ($\operatorname{disc}$ non-square) | $7$ | $6 + 59$ | $11$ local $p = 7$, $16$ cover ($q = 17, 37$), $31$ Diophantine quotient, $1$ Prym ($q = 11$) | Diophantine row closure |

**Ledger impact and measured scope.** Theorem 1.1 advances the fixed $219$-row six-quadruple catalogue from $60$ to $63$ unconditionally excluded arrangements, leaving $156$ open rows ($28.77\%$ complete). The results proved here establish nonexistence strictly for these three specified six-regular-quadruple arrangements; they demonstrate three worked instances of genus-$4$ gauge-lifting (covering all three canonical quadric geometries in $\mathbb{P}^3$), without asserting that the method closes the remaining open catalogue. Rational Diophantine septuples with fewer than six regular quadruples remain outside the six-quadruple ledger.

---

## 2. Unified framework: $D_4$ Kani–Rosen splitting, genus-$4$ Quadratic Chabauty, and certified root isolation

### 2.1. Global $D_4$ Kani–Rosen correspondence

In each of our three rows, the quotient is a smooth genus-$2$ curve $C \colon y^2 = f_C(x)$ (with $\deg f_C = 6$), and the gauge-lifted double cover $\pi \colon \widetilde{C} \to C$ has affine equation
$$
z^2 = A(x) + B(x) y, \qquad A(x)^2 - B(x)^2 f_C(x) = c_{\mathrm{conic}}\, S(x)^2 Q(x),
$$
where $Q(x)$ is an irreducible quadratic over $\mathbb{Q}$ and $c_{\mathrm{conic}} \in \{1, 3\}$. Thus $\pi$ is ramified only over the two geometric points $Q(x) = 0$, $A(x) + B(x)y = 0$, giving $g(\widetilde{C}) = 4$ by Riemann–Hurwitz.

Let $L = \mathbb{Q}(C)(z, \bar{z})$ be the Galois closure over $\mathbb{Q}(x)$, where $\bar{z}^2 = A(x) - B(x) y$ and $w := z\bar{z}/S(x)$ satisfies the rational conic $E \colon w^2 = c_{\mathrm{conic}} Q(x)$. The Galois group $G = \operatorname{Gal}(L/\mathbb{Q}(x)) \cong D_4$ is generated by $\tau \colon (y, z, \bar{z}, w) \mapsto (y, z, -\bar{z}, -w)$ and $\rho \colon (y, z, \bar{z}, w) \mapsto (-y, \bar{z}, -z, -w)$, with fixed subfields:
$$
\widetilde{C} \leftrightarrow \langle \tau \rangle, \qquad C \leftrightarrow \langle \rho^2, \tau \rangle, \qquad E \leftrightarrow \langle \rho^2, \tau\rho \rangle, \qquad H \leftrightarrow \langle \tau\rho \rangle.
$$
In $\mathbb{Q}[D_4]$, the conjugacy-averaged idempotent relation (verified symbolically in `step0_wall4/certify_d4_kani_rosen_wall4.py` and `step0_wall4/cert_d4_kani_rosen_wall4.json`) reads
$$
\frac{e_{\langle\tau\rangle} + e_{\langle\rho^2\tau\rangle}}{2} + e_{\langle\rho^2, \tau\rho\rangle} = e_{\langle\rho^2, \tau\rangle} + \frac{e_{\langle\tau\rho\rangle} + e_{\langle\rho\tau\rangle}}{2}.
$$
Since $E \cong \mathbb{P}^1$ has genus $0$, the Kani–Rosen theorem [12] gives the $\mathbb{Q}$-isogeny
$$
\operatorname{Jac}(\widetilde{C}) \sim_{\mathbb{Q}} \operatorname{Jac}(C) \times \operatorname{Jac}(H), \qquad \operatorname{Prym}(\widetilde{C}/C) \sim_{\mathbb{Q}} \operatorname{Jac}(H).
$$
Explicitly, setting $U_{\mathrm{KR}} := z + S(x) w / z$ gives $U_{\mathrm{KR}}^2 = 2A(x) + 2 S(x) w$; parameterizing the conic $E$ rationally by $t$ makes $(t, U_{\mathrm{KR}})$ a hyperelliptic model of $H$ (after removing square factors and applying a Möbius transformation $t \mapsto u$), and sending $(x, y, z) \in \widetilde{C}$ to the two choices of $w$ on $E$ defines the exact degree-$2$ correspondence $\widetilde{C} \to \operatorname{Sym}^2(H)$ realizing the Prym projection $\pi_*^- \colon \operatorname{Jac}(\widetilde{C}) \to \operatorname{Jac}(H)$!

### 2.2. Exact genus-$4$ Quadratic Chabauty and certified Hensel root isolation

Fix a good prime $p \in \{5,7\}$. The deck involution $\sigma \colon \widetilde{C} \to \widetilde{C}$ induces $Z=\sigma_* \in \operatorname{End}(\operatorname{Jac}(\widetilde{C}))$, with de Rham action $\sigma^*$. The $+1$ eigenspace $H^1_{\mathrm{dR}}(\widetilde{C})^+ \cong H^1_{\mathrm{dR}}(C)$ is the four-dimensional pullback summand. The $-1$ eigenspace $H^1_{\mathrm{dR}}(\widetilde{C})^- \cong H^1_{\mathrm{dR}}(H)$ is the four-dimensional Prym summand. Since $g(\widetilde{C})=4=2g(C)$, $\operatorname{Tr}(\sigma^* \mid H^1_{\mathrm{dR}}(\widetilde{C}))=4(+1)+4(-1)=0$. Writing $Z$ also for the de Rham matrix, the symplectic deck basis gives $Z=\operatorname{diag}(1,1,-1,-1,1,1,-1,-1)$, $Z^2=I_8$, and Rosati symmetry $Z^T\Omega=\Omega Z$ for the cup-product matrix $\Omega$.

For a rational basepoint $b$, rigidify the graph $\Gamma_\sigma \subset \widetilde{C}\times\widetilde{C}$ by subtracting the vertical and horizontal divisors given by restriction to the two basepoint axes. Its diagonal restriction has degree zero, since the graph contributes the degree-two ramification divisor $R_{\mathrm{ram}}$ and each subtracted divisor has degree one on the diagonal. The rigidified class lies in $\ker(\mathrm{NS}(\operatorname{Jac}(\widetilde{C})) \to \mathrm{NS}(\widetilde{C}))$ under the principal polarization and still induces $\sigma^*$ [13, §§2.1, 3.1]. Subtracting the identity endomorphism would give eigenvalues $0,-2$ and trace $-8$.

The certified PARI/GP $2$-descents [11] and independent $p$-adic logarithms give rank two on each of $\operatorname{Jac}(C)$ and $\operatorname{Jac}(H)$, hence $\operatorname{rank}\operatorname{Jac}(\widetilde{C})(\mathbb{Q})=4=g(\widetilde{C})$. The exact gauges in `g4_qc_101385/hodge_101385.py`, `g4_qc_105480/hodge_105480.py`, and `g4_qc_660744/hodge_660744.py` implement the diagonal action above.

- The $Z$-equivariant Balakrishnan–Dogra global $p$-adic height [13], [14] uses the two eigenspaces to express the pairing $h(P-b,\sigma(P)+\sigma(b)-R_{\mathrm{ram}})$ as a quadratic form $Q_{\mathrm{glob}}(m^+(P),m^-(P))$. Each pair of Mordell–Weil coordinates comes from a $2\times2$ Coleman-logarithm matrix with verified nonzero determinant. The implementations are `g4_qc_101385/qc_101385.py`, `g4_qc_105480/qc_105480.py`, and `g4_qc_660744/qc_660744.py`.
- The same pairing is the local $p$-adic height $h_p(P)$ plus the away-from-$p$ contributions $\sum_{v\neq p}h_v(P)\in\Omega_{\mathrm{away}}:=\sum_{v\neq p}\Omega_v$. Local integration uses Tuitman's Frobenius lift [15] with characteristic-polynomial, symplectic-similitude, and deck-commutation checks. The independent check of the $+1$ height block uses direct hyperelliptic Balakrishnan–Besser heights on $C$ and the degree-two pullback normalization in `g4_qc_101385/quotient_height_101385.py`, `g4_qc_105480/quotient_height_105480.py`, and `g4_qc_660744/quotient_height_660744.py`. The finite sets $\Omega_v$ follow from the regular-model intersection data with $\chi_v(\pi_v)=-\log_p(v)$.
- Eliminating the unknown rational point $P$ between the global and local heights yields, for each residue disc $U$ of $\widetilde{C}(\mathbb{F}_p)$ (modulo the deck involution $\sigma$, since $Q_{\mathrm{QC}}(P) = Q_{\mathrm{QC}}(\sigma(P))$) and each away-from-$p$ offset vector $\omega \in \Omega_{\mathrm{away}}$, an explicit locally analytic power series
$$
\rho_{U, \omega}(t) = \sum_{n=0}^{\infty} c_n t^n \in \mathbb{Q}_p[[t]], \qquad s = s_0 + p t \quad (t \in \mathbb{Z}_p),
$$
whose zeros in $\mathbb{Z}_p$ contain every rational point in disc $U$ realizing offset $\omega$.

**Certified Hensel root isolation and tail bounds.** Every power series $\rho_{U,\omega}(t)$ is computed at **two independent truncation grades** (e.g., $20$ and $24$ Frobenius terms) and stored verbatim in the supplement's JSON certificates. Writing $c_n$ for the coefficient of $t^n$ after scaling the disc parameter by $p$, the omitted tail for $n \ge N_{\mathrm{tail}}$ obeys the rigorous lower bound $v_p(c_n) \ge n - 2\lfloor \log_p n \rfloor + c_{\mathrm{shift}}$ (verified at the first omitted degree $N_{\mathrm{tail}}$ and the next power of $p$, accounting for Frobenius pole-order losses). Removing the common $p$-power $p^{e_{\mathrm{scale}}}$ yields a polynomial $\tilde{\rho}(t) \in (\mathbb{Z}/p^M\mathbb{Z})[t]$ accurate to certified precision $M \le v_p(\mathrm{tail}) - e_{\mathrm{scale}}$. The pure-Python certificate verifier `verify_certificates.py` exhaustively walks the $p$-adic residue tree on $\mathbb{Z}_p$:
- a residue $r \bmod p$ with $\tilde{\rho}(r) \not\equiv 0 \pmod p$ has **zero** lifts;
- a simple root $\tilde{\rho}(r) \equiv 0$, $\tilde{\rho}'(r) \not\equiv 0 \pmod p$ has **precisely one** Hensel lift (recovered to precision $M$);
- a multiple residual root expands recursively via $t = r + p u$ until every branch either terminates empty or splits into simple roots;
- exact known rational points at $t = 0$ are verified to have simple derivative before factoring $t$.

Thus, given the two-grade certified Frobenius/height tables and proved tail estimates, the total root count in every `(disc, offset)` case is an **exhaustive, mathematically certified upper bound** (independently re-verified from the stored polynomials in $0.13\,\mathrm{s}$ by `verify_certificates.py`).

### 2.3. Combining $p$-saturation, local square filters, and finite-field Mordell–Weil sieving

For each extra $p$-adic root $P_0 \in \widetilde{C}(\mathbb{Q}_p)$ isolated above, the $p$-adic Mordell–Weil coordinates $m^+(P_0) \in \mathbb{Q}_p^2$ (and $m^-(P_0) \in \mathbb{Q}_p^2$) are determined to at least $15$–$18$ $p$-adic digits. Suppose the chosen generators $\langle G_1, G_2 \rangle \subset \operatorname{Jac}(C)(\mathbb{Q})$ are **$p$-saturated** (i.e., $p \nmid [\operatorname{Jac}(C)(\mathbb{Q}) : \langle G_1, G_2 \rangle]$ and $\operatorname{Jac}(C)(\mathbb{Q})[p] = 0$, certified by a formal-group logarithm lattice or by the joint mod-$p$ kernel at good primes). If $P_0$ were a rational point in $\widetilde{C}(\mathbb{Q})$, then:
1. **Local $p$-adic Diophantine filter:** Every rational coordinate square condition ($c^2 \in \mathbb{Q}^2$, $\Delta \in \mathbb{Q}^2$, $1 + x_i x_j \in \mathbb{Q}^2$) must hold in $\mathbb{Q}_p^\times / (\mathbb{Q}_p^\times)^2$ at the high-precision coordinates of $P_0$.
2. **Finite-field Mordell–Weil sieve:** The $p$-adic coordinates $m^+(P_0)$ must lie in $\mathbb{Z}_p^2$ (up to the fixed denominator $2$ from $2 m^+$ in $\operatorname{Jac}(C)(\mathbb{Q})$), and for every good prime $q$ with $p^k \mid \#\operatorname{Jac}(C)(\mathbb{F}_q)$, the linear combination $\sum (2m^+_i \bmod p^k) \cdot \pi_q(G_i) \in \operatorname{Jac}(C)(\mathbb{F}_q)[p^k]$ must lie in the image of $\widetilde{C}(\mathbb{F}_q)$ (for a *cover-only* exclusion) or in the smaller subset of $\widetilde{C}(\mathbb{F}_q)$ passing all Diophantine square conditions modulo $q$ (for a *Diophantine* exclusion). The exact same criterion applies to $m^-(P_0)$ in $\operatorname{Jac}(H)(\mathbb{F}_q)[p^k]$ once the Prym generators are $p$-saturated!

Every single sieve prime is also validated against all known rational points on $\widetilde{C}(\mathbb{Q})$ (*positive controls*, recorded in `positive_controls.json`), confirming $4/4$ on Rows `101385` and `105480` and $6/6$ quotient + $12/12$ Prym controls on Row `660744`.

---

## 3. Row `101385`: Unrestricted determination $\#\widetilde{C}_{101385}(\mathbb{Q}) = 8$ and whole-row closure

Row `101385` ($\operatorname{aut} = 1$) has regular blocks `adfg, aefg, bcef, bceg, cdeg, defg`. As recalled in §1, Paper `273` v1 [6, §5] introduced the genus-$2$ quotient $C_{101385}$ and its Maroni-cone genus-$4$ gauge-lift $\widetilde{C}_{101385}$; we give here the complete rational coordinate recovery and exceptional-fiber exclusion, followed by the full unconditional genus-$4$ Quadratic Chabauty closure.

### 3.1. Coordinate recovery, Maroni-cone cover, and exceptional fibers

From the three blocks sharing $\{f,g\}$ (`adfg, aefg, defg`), distinctness forces $fg = -3/4$ (excluding $g = 0$), $a + d + e = 2(f + g)$, and $de = (f+g-a)^2 - 1$; Vieta on `cdeg` and `bceg` gives the linear links $c = 2(d+e+g) + 4deg - f$ and $b = 2(c+e+g) + 4ceg - d$. Setting $E_0 = eg$ eliminates $a,b,c,d,e,f$ into a single plane equation in $(g, H)$ whose two irreducible degree-$11$ factors are exchanged by simultaneous negation $(a,\dots,g) \mapsto (-a,\dots,-g)$. Passing to the canonical quotient via adjoints maps the first factor birationally to the smooth genus-$2$ curve
$$
C_{101385} \colon y^2 = f_C(v) := -3v^6 + 16v^4 - 8v^3 - 12v^2 + 4v + 4, \qquad \operatorname{disc}(f_C) = 2^{12} \cdot 3^7 \cdot 7 \cdot 149.
$$
Appendix A.1 gives the coordinate recovery formulas. The Step 0 derivation and certificate are `step0_wall4/step0_vieta_row101385.py` and `step0_wall4/cert_step0_vieta_row101385.json`.

**Gauge-lift $\widetilde{C}_{101385}$ and canonical model.** Setting the gauge factor $h_{eg}(v, y) := \frac{-v^3 + 2v - 2 + y}{16(v^2 - 1)}$ and $D(v) := v^3 - 4v + 3$, the Diophantine square condition $1 + eg \in \mathbb{Q}^2$ transforms into $z := \frac{D(v)}{2} \frac{\sqrt{1 + eg}}{h_{eg}}$, giving the smooth genus-$4$ double cover
$$
\widetilde{C}_{101385} \colon z^2 = (-8v^4 + 10v^3 + 40v^2 - 72v + 32) + (4v - 2)y.
$$
Its canonical embedding in $\mathbb{P}^3$ is the complete intersection of the singular quadric cone $u_0 u_2 - 3u_1^2 = 0$ and the cubic
$$
u_3^3 - 4(u_2^2 + 2u_1 u_2 - 2u_1^2 - 2u_0 u_1 + u_0^2)u_3 + 3u_2^3 + 4u_1 u_2^2 - 13u_1^2 u_2 - 13u_0 u_1^2 - 4u_0^2 u_1 + 3u_0^3 = 0,
$$
with affine trigonal chart $(u_0 : u_1 : u_2 : u_3) = (3 : s : s^2 : X)$ (deck involution $\sigma(s, X) = (-3/s, 3X/s^2)$, fixed locus $s^2 = -3, X = 0$), quotient projection $u = s - 3/s$, $v = X/(s^2 + 3)$, $y = ((v^3 - 4v + 3)u - 4v + 2)/2$, and explicit inverse $u = (2y + 4v - 2)/D(v)$, $W = 2z/D(v)$, $s = (u + W)/2$, $X = v(s^2 + 3)$.

**Complete exceptional-fiber exclusion.** The forward adjoint denominator vanishes on the plane curve only at the affine base point $(g, H) = (-1/2, -1/2)$, where there is no rational common $d$-root; moreover $C_{101385}$ has leading coefficient $-3 \notin \mathbb{Q}^2$ and hence **no** rational points at infinity. The forward $y$-factor vanishes at $v = 1/2$, where the direct plane fiber is empty and $f_C(1/2) = 189/64 \notin \mathbb{Q}^2$. All six rational points of $C_{101385}$ lying over the exceptional/known coordinates $v \in \{-1, 0, 1\}$ are excluded directly:

| Point $(v, y) \in C_{101385}(\mathbb{Q})$ | Lifts to $\widetilde{C}_{101385}(\mathbb{Q})$ (trigonal $(s, X)$) | Recovered $(a,b,c,d,e,f,g)$ and obstruction |
| :---: | :---: | --- |
| $(1, 1)$ | $(0, 3),\; (\infty, 1)$ | $g = 0$ (also $a = c = 0$; poles in $b,d,e,f$) |
| $(1, -1)$ | $(1, 4),\; (-3, 12)$ | $c = d = f = 0$; poles in $a,b,e,g$ |
| $(0, -2)$ | $(1, 0),\; (-3, 0)$ | $e = g = 0$; poles in $a,b,c,d,f$ |
| $(-1, -3)$ | $(1, -4),\; (-3, -12)$ | $c = d = f = 0$; poles in $a,b,e,g$ |
| $(-1, 3)$ | does not lift | $c = g = 0$; poles in $a,b,d,e,f$ |
| $(0, 2)$ | does not lift | $(3/4, 3/4, -3/4, 3/4, -1, -3/4, 1)$: collisions $a = b = d$, $c = f$ |

Thus every admissible rational septuple in Row `101385` must lift to a rational point of $\widetilde{C}_{101385}(\mathbb{Q})$ outside the $8$ known points listed above.

### 3.2. Kani–Rosen Prym, certified $2$-descents, and regular models

Here $A = -8v^4 + 10v^3 + 40v^2 - 72v + 32$, $B = 4v - 2$, $Q = 7v^2 - 13v + 7$, $S = 4v^3 - 16v + 12$, $c_{\mathrm{conic}} = 1$. Parameterizing $w^2 = 7v^2 - 13v + 7$ via $t = (w - 1)/(v - 1)$, $v = 1 + (1 - 2t)/(t^2 - 7)$, and applying $u = 3/(t + 1)$, $\eta = U_{\mathrm{KR}}(t^2 - 7)^2 u^3 / (18(t - 5))$ gives the Kani–Rosen Prym curve
$$
H_{101385} \colon \eta^2 = 3u^6 - 4u^5 - 11u^4 + 32u^3 - 9u^2 - 18u + 9.
$$
Using the monic changes $(X, Y) = (2/v, 4y/v^3)$ on $C_{101385}$ and $(X, Y) = (3/u, 9\eta/u^3)$ on $H_{101385}$, unconditional PARI/GP $2$-descents (`bnfcertify = 1`, no auxiliary primes) certify both sextic branch fields (both of discriminant $16220736$, signature $(2,2)$, class number $1$, $S = \{2, 3, 7, 149\}$):
- $C_{101385}$: field polynomial $X^6 + 2X^5 - 12X^4 - 16X^3 + 64X^2 - 48$, `RESULT = [1, 2, 1, 0, 1, [], 1]`, $\dim J[2](\mathbb{Q}) = 0$, $\dim \operatorname{Sel}_{\mathrm{fake}}^{(2)} \le 1$, $\kappa = 1$, hence $\operatorname{rank} \operatorname{Jac}(C_{101385})(\mathbb{Q}) \le 2$.
- $H_{101385}$: field polynomial $X^6 - 6X^5 - 9X^4 + 96X^3 - 99X^2 - 108X + 243$, `RESULT = [0, 2, 1, 0, 1, [], 1]`, $\dim J[2](\mathbb{Q}) = 0$, $\dim \operatorname{Sel}_{\mathrm{fake}}^{(2)} \le 1$, $\kappa = 1$, hence $\operatorname{rank} \operatorname{Jac}(H_{101385})(\mathbb{Q}) \le 2$.

Combined with the nonvanishing $5$-adic Coleman-log determinants below, both ranks equal $2$ exactly, so $\operatorname{rank}\operatorname{Jac}(\widetilde{C}_{101385})(\mathbb{Q}) = 4$.

**Minimal regular models and away-from-$5$ height offsets.** Explicit blow-ups (`g4_qc_101385/model_101385.py`) verify the regular models at all bad primes $\{2, 3, 7, 149\}$ (and smooth reduction at $13$):
- At $p = 7$ and $p = 149$, the special fiber is geometrically irreducible with two conjugate ordinary nodes, hence $\Omega_7 = \Omega_{149} = \{0\}$.
- At $p = 2$, blowing up $(2, s - 1)$ and resolving the crossing produces a double conic $E$ (after contracting three $(-1)$-components), yielding $\Omega_2 = \{0, 3/4\} \cdot \log_5 2$.
- At $p = 3$, the special fiber consists of two planes of three lines each (with three cross-intersections $L_1\text{--}M_1, L_2\text{--}M_3, L_3\text{--}M_2$, all five linearization matrices of rank $2$), yielding $\Omega_3 = \{0, 4/15\} \cdot \log_5 3$.

Hence there are $2 \times 2 = 4$ possible away-from-$5$ offsets across all $4$ deck-orbits of $\widetilde{C}_{101385}(\mathbb{F}_5)$ (all four occupied by the four known orbits $O_1, O_2, O_3, O_4$), giving $16$ `(disc, offset)` cases in total.

### 3.3. Two-grade $5$-adic Quadratic Chabauty, $5$-saturation, and complete $q = 11$ sieve witnesses

Running genus-$4$ Quadratic Chabauty at $p = 5$ at truncation grades $20$ and $24$ gives:
- Frobenius checks (characteristic polynomial, symplecticity, deck commutation): $18$ and $22$ digits (`g4_qc_101385/frobenius_checks.json`).
- Golden height residuals on all $4$ known orbits: $12$ and $16$ digits.
- Independent hyperelliptic quotient-height cross-check on $C_{101385}$: all three off-diagonal pairings (`1_2, 1_3, 2_3`) and the $2 \times 2$ height matrix agree to $15$ and $19$ digits.
- Both grades agree through full common certified precision ($12$ digits) and isolate **precisely $4$ known + $22$ extra roots** across the $16$ `(disc, offset)` cases (tail valuation bound $28$ at degree $34$–$36$, scaling exponent $0$, polynomial precision $16$ at grade $24$, all simple lifts).

**Certified $5$-saturation on $\operatorname{Jac}(C_{101385})$.** Use $G_1=[(1,-1)-(1,1)]$ and $G_2=[(-1,-3)-(1,1)]$. The counts $(10,28)$ over $\mathbb{F}_5,\mathbb{F}_{25}$ give $\#\operatorname{Jac}(C_{101385})(\mathbb{F}_5)=59$. The individual mod-$5$ reduction at $q=5$ has zero target and kernel $\mathbb{F}_5^2$. Saturation follows from the $5$-adic logarithms. The coprime reduction order places their images in $5\mathbb{Z}_5^2$, and determinant valuation $2$ gives a basis of that lattice. The formal group logarithm is injective. The single-prime sieve at $q=11$ is a separate test. See `g4_qc_101385/sieve_101385.py` and `g4_qc_101385/sieve_checks_terms24.json`.

**Complete single-prime cover-only sieve at $q = 11$.** At $q = 11$, $\#\operatorname{Jac}(C_{101385})(\mathbb{F}_{11}) = 125 = 5^3$. Under the embedding $[\pi(P) - (1, 1)]$ with coordinates $2 m^+ \bmod 125$, the two projected generators $(x^2 + x + 3, y + 4x + 6)$ and $(x^2 + 9x + 7, y + x + 10)$ each have order $25$. Across all of $\widetilde{C}_{101385}(\mathbb{F}_{11})$, only **seven** distinct classes lie in the cover image:
$$
\mathcal{I}_{11}^{\mathrm{cov}} = \bigl\{(1),\; (x^2+10x+2, y+4),\; (x^2+3x+4, y+6x+7),\; (x^2+8x+1, y+8x+8),\; (x^2+9x+7, y+4),\; (x^2+9x+7, y+x+10),\; (x^2+x+3, y+4x+6)\bigr\}.
$$
All $4$ known points hit $\mathcal{I}_{11}^{\mathrm{cov}}$ (positive controls `4/4`), whereas **all $22$ extra roots map outside $\mathcal{I}_{11}^{\mathrm{cov}}$**.

Appendix B.1 lists all 22 extra roots and their projected images.

Because every elimination at $q = 11$ uses strictly the cover image $\mathcal{I}_{11}^{\mathrm{cov}}$, this proves **unconditionally** that $\#\widetilde{C}_{101385}(\mathbb{Q}) = 8$ (four known orbits) and closes **Whole Row `101385`**.

---

## 4. Row `105480`: Segre-quadric genus-four gauge-lift and Diophantine closure

Row `105480` ($\operatorname{aut} = 1$) has regular blocks `adfg, aefg, bcdg, bcef, bceg, cdeg`.

### 4.1. Coordinate recovery, smooth-quadric cover $\widetilde{C}_{105480}$, and exceptional fibers

The blocks `bcdg`, `bceg`, and `cdeg` form the Vieta triangle on $\{b,d,e\}$ with common pair $\{c,g\}$. Subtracting their equations and using distinctness gives $cg=-3/4$ and $d=2(c+g)-b-e$. Subtracting the equations for `bcef` and `bceg` gives $f=2(b+c+e)+4bce-g$, and the equations for `adfg` and `aefg` give $(2+4fg)a=d+e-2(f+g)$. Scaling by $c$ via $(A, B, S, T, D, F, G) := c(a, b, c, e, d, f, g)$ gives $G = -3/4$, $D = 2(S + G) - B - T$, $F = 2(B + S + T) + 4BT - G$, and $A = (D + T - 2(F + G))/(2 + 4FG/S)$ (note $2 + 4fg = 0$ gives $1 + fg = 1/2 \notin \mathbb{Q}^2$). Taking the resultant in $b$ of the common triangle numerator and the `aefg` numerator yields a power of $c$ and three extraneous collision factors—two degree-$4$ factors ($a = b, c = f$, whose isolated double-root rational points $(c,e) = (\pm 1/2, \mp 1)$ have no rational $b$-root and $(c,e,b)=(\pm 3/4,\pm 1,\mp 3/4)$ force $a = b = d, c = f$) and one degree-$7$ factor ($a = c, b = f$, isolated point $c = e = 0$)—leaving a degree-$15$ factor in $(c,e)$. Quotienting by simultaneous negation gives the plane component in $(S,T)$ mapped birationally via adjoints to the smooth genus-$2$ curve
$$
C_{105480} \colon y^2 = f_C(x) := x^6 + 10x^5 + 17x^4 - 2x^3 - 10x^2 - 8x + 1, \qquad \operatorname{disc}(f_C) = -2^{15} \cdot 3^9 \cdot 601.
$$
Appendix A.2 gives the coordinate recovery formulas. The Step 0 derivation and certificate are `step0_wall4/step0_vieta_row105480.py` and `step0_wall4/cert_step0_vieta_row105480.json`.

**Gauge-lift $\widetilde{C}_{105480}$ from $1 + bc = \square$.** Setting $h_{bc}(x, y) := \frac{-x^3 + x^2 + 4x - 1 + y}{12(x^4 + 3x^3 + 2x^2)}$ and $z := \sqrt{1 + bc}/h_{bc}$ yields the smooth genus-$4$ double cover
$$
\widetilde{C}_{105480} \colon z^2 = \frac{x^4 + 6x^3 + 7x^2 - 3x + 1}{2} + \frac{x + 1}{2}\, y.
$$
*(Scope remark: the auxiliary condition $S = c^2 \in (\mathbb{Q}^\times)^2$ is essential and not automatic on $\widetilde{C}_{105480}$: above the rational cover point over $(1, 3)$, $S = -9/16 < 0$, ruling out $\sqrt{S} \in \mathbb{Q}(\widetilde{C}_{105480})$.)*

In $\mathbb{P}^3$, the canonical model of $\widetilde{C}_{105480}$ lies on the smooth split quadric $u_0 u_3 - 3u_1 u_2 = 0 \cong \mathbb{P}^1_s \times \mathbb{P}^1_v$ (bidegree $(3,3)$) cut by the cubic
$$
-3u_1 u_3^2 - 7u_2 u_3^2 - 12u_1^2 u_3 + 2u_0 u_3^2 - 6u_2^2 u_3 - 9u_1^3 + u_0 u_1 u_3 - u_0 u_2 u_3 + 9u_2^3 - 6u_0 u_1^2 + 2u_0^2 u_3 - 12u_0 u_2^2 + 7u_0^2 u_1 + 3u_0^2 u_2 = 0,
$$
via $(u_0 : u_1 : u_2 : u_3) = (3 s_0 v_0 : s_1 v_0 : s_0 v_1 : s_1 v_1)$ with $s = s_1/s_0$, $v = v_1/v_0$, deck involution $\sigma(s, v) = (-3/s, -3/v)$ (fixed locus $s = v, s^2 = -3$ over $x^2 - x + 1 = 0$), quotient projection $x = -(sv + 3s - 3v + 3)/(2(sv + 3))$, $y = x(x - 1)(2x + 1)(s - 3/s)/2 - (x^3 + 2x^2 - x + 1)$, and inverse $U = 2(y + x^3 + 2x^2 - x + 1)/(x(x-1)(2x+1))$, $h_{\mathrm{tri}} = (x^3 + x^2 - 2x - 3 - y)/(x^4 + \tfrac{3}{2}x^3 - \tfrac{3}{2}x^2 - x)$, $s = (U + z h_{\mathrm{tri}})/2$, $v = -3(s + 2x + 1)/((2x + 1)s - 3)$.

**Complete exceptional-fiber exclusion.** The three adjoint base points $(s, t) \in \{(0,0), (-3/4, -1), (-189/200, -9/8)\}$ all have $c^2 \le 0$. The forward $y$-factor vanishes at $x = 2$, where the direct affine plane fiber is empty and $f_C(2) = 585 \notin \mathbb{Q}^2$. All $14$ named rational quotient points of $C_{105480}$ are excluded explicitly below:

| Point $(x, y) \in C_{105480}(\mathbb{Q})$ | Lifts to $\widetilde{C}_{105480}(\mathbb{Q})$ (product $(s, v)$) | Exact obstruction ($c^2$ value or collision) |
| :---: | :---: | --- |
| $(1, 3)$ | $(0, 3),\; (\infty, -1)$ | $c^2 = -9/16 < 0$; also $a=c, b=d=f, e=g$ |
| $(0, 1)$ | $(0, 1),\; (\infty, -3)$ | $c^2 = 0$ |
| $(-1/2, 15/8)$ | $(0, 0),\; (\infty, \infty)$ | $c^2 = 27/16 \notin \mathbb{Q}^2$; also $a = 0$ |
| $(\infty, 1)$ | $(3, -1),\; (-1, 3)$ | $c^2 = 0$ |
| $(-2, 3),\; (-2, -3)$ | do not lift | collisions $a=b=d, c=f$ (at $3$); $c^2 = 0$ (at $-3$) |
| $(-1, \pm 3),\; (0, -1),\; (\infty, -1)$ | do not lift | pole of $c^2$ |
| $(1, -3),\; (-1/2, -15/8)$ | do not lift | $c^2 = -9/16 < 0$ (at $(1,-3)$); $c^2 = 9/2 \notin \mathbb{Q}^2$ (at $(-1/2,-15/8)$) |
| $(11/7, \pm 4479/343)$ | do not lift | $c^2 = -10043/21168 < 0$ and $-21875/52272 < 0$ |

### 4.2. Kani–Rosen Prym, certified $2$-descents, and regular models

Here $2A = x^4 + 6x^3 + 7x^2 - 3x + 1$, $2B = x + 1$ (so $A^2 - B^2 f_C = 3 S^2 Q$), $Q = x^2 - x + 1$, $S = x^2 + 2x$, $c_{\mathrm{conic}} = 3$. Parameterizing $w^2 = 3(x^2 - x + 1)$ via $t = (w - 3)/(x + 1)$, $x = -1 + (-6t - 9)/(t^2 - 3)$ and setting $u = t/(2t + 3)$, $\eta = U_{\mathrm{KR}}(t^2 - 3)^2(2u - 1)^3 / (9(2t + 3))$ gives the Kani–Rosen Prym curve
$$
H_{105480} \colon \eta^2 = 3(u^6 + 34u^4 - 102u^3 + 99u^2 - 38u + 5).
$$
Unconditional PARI/GP $2$-descents (`bnfcertify = 1`, no auxiliary primes) certify both sextic fields (both discriminant $-8308224$, signature $(4,1)$, class number $1$, $S = \{2, 3, 601\}$):
- $C_{105480}$: $\dim J[2](\mathbb{Q}) = 0$, $\dim \operatorname{Sel}_{\mathrm{fake}}^{(2)} \le 1$, $\kappa = 1 \implies \operatorname{rank} \operatorname{Jac}(C_{105480})(\mathbb{Q}) \le 2$.
- $H_{105480}$ (twisted by $3$, imposing square-norm, real, and $601$ conditions): $\dim J[2](\mathbb{Q}) = 0$, $\dim \operatorname{Sel}_{\mathrm{fake}}^{(2)} \le 1$, $\kappa \le 1 \implies \operatorname{rank} \operatorname{Jac}(H_{105480})(\mathbb{Q}) \le 2$.

Combined with the nonvanishing $5$-adic Coleman-log determinants, both ranks equal $2$ exactly. Regular-model verification (`g4_qc_105480/model_105480.py`) at the bad primes $\{2, 3, 601\}$ gives: at $p = 601$, a geometrically irreducible $(3,3)$ model with conjugate ordinary nodes ($\Omega_{601} = \{0\}$); at $p = 2$, a double central component meeting $C$ at $Y^3 + Y^2 + 1 = 0$ after contracting three $(-1)$-components, giving $\Omega_2 = \{0, 1/3\} \cdot \log_5 2$; and at $p = 3$, two double central components, two end conics, and old lines yielding $\Omega_3 = \{0, 12/65\} \cdot \log_5 3$. Across all $4$ deck-orbits of $\widetilde{C}_{105480}(\mathbb{F}_5)$ (all occupied by the $4$ known orbits), this yields $4 \times 4 = 16$ `(disc, offset)` cases.

### 4.3. Two-grade $5$-adic Quadratic Chabauty, $5$-saturation, and complete per-root witnesses

Running $5$-adic genus-$4$ Quadratic Chabauty at grades $21$ and $25$ yields:
- Frobenius checks: $19$ and $23$ digits; golden height residuals on all $4$ known orbits: $15$ and $19$ digits; independent hyperelliptic quotient-height agreement on $C_{105480}$: $19$ and $23$ digits; MW coordinate precision $18/19$ digits at grade $25$.
- Tail valuation bound $31$ at degree $39$; polynomial precision $19$ at grade $25$; both grades agree through full common certified precision and isolate **precisely $4$ known + $10$ extra roots** across the $16$ `(disc, offset)` cases (six `(disc, offset)` cases have $0$ roots; ten have $1$ or $2$ simple lifts).

**Certified $5$-saturation on $\operatorname{Jac}(C_{105480})$.** Use $G_1=[(-1/2,15/8)-2\infty_++\infty_-]$ and $G_2=[\infty_+-\infty_-]$, with sieve coordinates $2m^++(-6,0)$ in $[\pi(P)-\infty_-]$. At $q=53$, $\#J=2615=5\cdot523$, and the projected $G_1$ is zero while $G_2$ is nonzero. At $q=83$, $\#J=6495=5\cdot1299$, and the two projections are nonzero inverses. Each order has $5$-valuation one, giving $J(\mathbb{F}_q)/5J(\mathbb{F}_q)\cong\mathbb{F}_5$. Both maps have rank one with individual kernels $K_{53}=\langle(1,0)\rangle$ and $K_{83}=\langle(1,1)\rangle$ in $\mathbb{F}_5^2$. Their joint kernel $K_{53}\cap K_{83}=\{(0,0)\}$ proves $5$-saturation. The script `g4_qc_105480/sieve_105480.py` records the successive intersections in `g4_qc_105480/sieve_checks_terms25.json`.

**Complete elimination of all $10$ extra roots.** Every extra root is eliminated either by a local $5$-adic Diophantine square obstruction ($c^2$ or $1 + xy$ nonsquare in $\mathbb{Q}_5$), by the cover-only sieve at $q = 149$ (`#J = 25025`, mod $25$, $23$ cover images), or by the Diophantine sieve at $q = 53$ (`#J = 2615`, mod $5$, $2$ Diophantine images; positive controls `4/4` across all $10$ tested primes).

Of the ten extra roots, eight are assigned local obstructions, one a cover obstruction at $q=149$, and one a Diophantine obstruction at $q=53$. The unrestricted cover-only sieve leaves nine candidates. The Diophantine filters remove every candidate, closing Row `105480`. Appendix B.2 gives all witnesses.

---

## 5. Row `660744`: Non-split smooth-quadric gauge-lift, $7$-adic Quadratic Chabauty, and Prym sieving

Row `660744` ($\operatorname{aut} = 2$) has regular blocks `acfg, adeg, bcdg, bceg, bdef, cdeg`.

### 5.1. Coordinate recovery, non-split quadric cover $\widetilde{C}_{660744}$, and exceptional fibers

The blocks `bcdg`, `bceg`, and `cdeg` form the Vieta triangle on $\{b,d,e\}$ with common pair $\{c,g\}$. Distinctness gives $cg=-3/4$, $d+e=2(c+g)-b$, and $de=(c+g-b)^2-1$. The six blocks are invariant as a set under $d\leftrightarrow e$. Subtracting the equations for `adeg` and `cdeg` gives $a=2(d+e+g)+4deg-c$. Setting $U := c^2$, $(A_{\mathrm{sc}}, V, F, G_{\mathrm{sc}}) := c(a, b, f, g)$ (so $G_{\mathrm{sc}} = -3/4$), $D_{\mathrm{sum}} := c(d+e) = 2U - 3/2 - V$, $D_{\mathrm{prod}} := c^2 de = (U - 3/4 - V)^2 - U$, and $\Delta := D_{\mathrm{sum}}^2 - 4 D_{\mathrm{prod}} = c^2(d - e)^2$, we obtain $A_{\mathrm{sc}} = 2(D_{\mathrm{sum}} - 3/4) - 3 D_{\mathrm{prod}}/U - U$. The resultant in $f$ of `bdef` and `acfg` has a power of $c$, a degree-$12$ factor, and four extraneous quadratic factors $-4c^2 + 4cb \mp 2c + 3$ and $-4c^2 + 12cb \mp 6c + 9$ (all forcing $f = 0$, with no isolated exceptions). Quotienting the degree-$12$ factor by simultaneous negation and applying the adjoint map gives the smooth genus-$2$ curve
$$
C_{660744} \colon y^2 = f_C(x) := x^6 + 10x^5 + 29x^4 + 38x^3 + 34x^2 + 36x + 21, \qquad \operatorname{disc}(f_C) = 2^{12} \cdot 3^3 \cdot 5^3 \cdot 13^2 \cdot 53.
$$
Appendix A.3 gives the coordinate recovery formulas. The Step 0 derivation and certificate are `step0_wall4/step0_vieta_row660744.py` and `step0_wall4/cert_step0_vieta_row660744.json`.

**Gauge-lift $\widetilde{C}_{660744}$ from $c^2 = \square$.** Setting $h_c(x, y) := \frac{-x^3 + x^2 + 7x + 6 + y}{8(x^4 + 3x^3 + \tfrac{3}{2}x^2 - 3x - \tfrac{5}{2})}$ and $z := c / h_c$ gives the exact gauge identity $c^2 = (A + B y) h_c^2$, defining the smooth genus-$4$ double cover
$$
\widetilde{C}_{660744} \colon z^2 = (2x^4 + 12x^3 + 30x^2 + 38x + 22) + (-2x - 2) y.
$$
*(Scope remark: recovering distinct $d, e = (D_{\mathrm{sum}} \pm \sqrt{\Delta})/(2c)$ additionally requires $\Delta \in (\mathbb{Q}^\times)^2$, plus $1 + bc \in \mathbb{Q}^2$. Above $(-1/2, 23/8)$ on $\widetilde{C}_{660744}$, $\Delta = 5597/648 \notin \mathbb{Q}^2$, confirming $\Delta$ is not a square in $\mathbb{Q}(\widetilde{C}_{660744})$.)*

In $\mathbb{P}^3$, $\widetilde{C}_{660744}$ embeds canonically as the intersection of the **non-split smooth quadric** $-6u_0^2 - 6u_0 u_1 - u_1^2 + u_2^2 - 8u_2 u_3 + 28u_3^2 = 0$ and the cubic $5u_0^3 + 6u_0^2 u_1 + 2u_0 u_1^2 + 4(u_0 + u_1)u_2 u_3 - (24u_0 + 8u_1)u_3^2 = 0$, via $(u_0 : u_1 : u_2 : u_3) = (1 : x : (y - x^3 - 3x^2 + 4)/z : (x^2 + 3x + 5/2)/z)$ with deck involution $\sigma(u_0:u_1:u_2:u_3) = (u_0:u_1:-u_2:-u_3)$ (fixed locus $u_0 = u_1 = 0, u_2^2 - 8u_2 u_3 + 28u_3^2 = 0$). Using the integral chart $s = 1/(x + 2)$, $Y = s^3 y$, $Z = s^2 z$, $W = 2(Y + 1 - 3s)Z/(s(s^2 - 2s + 2))$ (inverse $x = 1/s - 2, y = Y/s^3, z = Z/s^2$), the deck involution acts simply by $(s, Y, Z, W) \mapsto (s, Y, -Z, -W)$.

**Complete exceptional-fiber exclusion.** The unique adjoint base point $(w, V) = (3, -3/4)$ has $U = c^2 = 0$. The fiber at $x = -2$ is empty ($f_C(-2) = -11 < 0$). All $10$ named rational quotient points of $C_{660744}$ are excluded explicitly:

| Point $(x, y) \in C_{660744}(\mathbb{Q})$ | Lifts to $\widetilde{C}_{660744}(\mathbb{Q})$ (integral $(s, Y, Z, W)$) | Exact obstruction |
| :---: | :---: | --- |
| $(\infty, 1)$ | $(0, 1, 0, \pm 8)$ (orbit $O_1$) | $c^2 = 0$ |
| $(\infty, -1)$ | $(0, -1, \pm 2, \mp 4)$ (orbit $O_{1'}$) | pole of $c^2$ |
| $(-1, 1)$ | $(1, 1, \pm 2, \mp 4)$ (orbit $O_2$) | pole of $c^2$ |
| $(-1, -1)$ | $(1, -1, \pm 2, \mp 12)$ (orbit $O_{2'}$) | $f = 0$ (also $1 + bc = 13/16 \notin \mathbb{Q}^2$) |
| $(-1/2, 23/8)$ | $(2/3, 23/27, \pm 10/9, \mp 4/9)$ (orbit $O_3$) | $\Delta = 5597/648 \notin \mathbb{Q}^2$ |
| $(1/2, -59/8)$ | $(2/5, -59/125, \pm 34/25, \mp 84/25)$ (orbit $O_4$) | $a = 0$ |
| $(1, 13),\; (1, -13)$ | do not lift | pole of $c^2$ (at $13$); $c^2 = 243/208 \notin \mathbb{Q}^2$ (at $-13$) |
| $(-1/2, -23/8),\; (1/2, 59/8)$ | do not lift | $c^2 = 0$ (at $-23/8$); $c^2 = 112/9 \notin \mathbb{Q}^2$ (at $59/8$) |

### 5.2. Kani–Rosen Prym, certified $2$-descents (class number $2$), and regular models

Here $A = 2x^4 + 12x^3 + 30x^2 + 38x + 22$, $B = -2x - 2$, $Q = x^2 + x + 1$, $S = 8x^2 + 24x + 20$, $c_{\mathrm{conic}} = 1$. Parameterizing $w^2 = x^2 + x + 1$ via $t = (w - 1)/x$, $x = (1 - 2t)/(t^2 - 1)$ and setting $\eta = U_{\mathrm{KR}}(t^2 - 1)^2 / (2(t - 2))$ gives the Kani–Rosen Prym curve
$$
H_{660744} \colon \eta^2 = t^6 - t^4 - 8t^3 + 4t^2 + 4t + 1.
$$
Unconditional PARI/GP $2$-descents (`bnfcertify = 1`, no auxiliary primes) certify both sextic fields (both discriminant $11448000$, signature $(2,2)$, **class number $2$**):
- $C_{660744}$ ($S = \{2, 3, 5, 13, 53\}$): `RESULT = [1, 2, 1, 0, 1, [], 1]`, $\dim J[2](\mathbb{Q}) = 0$, $\dim \operatorname{Sel}_{\mathrm{fake}}^{(2)} \le 1$, $\kappa = 1 \implies \operatorname{rank} \operatorname{Jac}(C_{660744})(\mathbb{Q}) \le 2$.
- $H_{660744}$ ($S = \{2, 3, 5, 53\}$): `RESULT = [1, 2, 1, 0, 1, [], 1]`, $\dim J[2](\mathbb{Q}) = 0$, $\dim \operatorname{Sel}_{\mathrm{fake}}^{(2)} \le 1$, $\kappa = 1 \implies \operatorname{rank} \operatorname{Jac}(H_{660744})(\mathbb{Q}) \le 2$.

Both ranks equal $2$ exactly by the nonvanishing $7$-adic Coleman-log determinants. Explicit regular-model verification (`g4_qc_660744/model_660744.py`) at all bad primes $\{2, 3, 5, 13, 53\}$ (and smoothness at $19$) gives:
- At $p = 5$ (two lines + one rational component, degree-$3$ thickness-$1$ nodes), $p = 13$ (irreducible, one nonsplit regular thickness-$1$ node), and $p = 53$ (irreducible, two split regular thickness-$1$ nodes): $\Omega_5 = \Omega_{13} = \Omega_{53} = \{0\}$.
- At $p = 2$: blowing up the finite cusp $(x, Y) = (1, 1)$ and the negative-infinity cusp gives $\Omega_2 = \{0, 1/2, 2/3\} \cdot \log_7 2$.
- At $p = 3$: two lines and two conics with five thickness-$1$ nodes give $\Omega_3 = \{0, -2/21\} \cdot \log_7 3$.

Hence there are $3 \times 2 = 6$ away-from-$7$ offsets. Modulo $7$, $\widetilde{C}_{660744}(\mathbb{F}_7)$ has $10$ deck-orbits: six occupied by the known orbits $O_1, O_{1'}, O_2, O_{2'}, O_3, O_4$, one unoccupied admissible orbit $\mathrm{Ext}$ (centered at $s = 1/3$, $x = 1$, $Y \equiv 6, Z \equiv 2 \pmod 7$), and **three** unoccupied orbits excluded immediately by the local $7$-adic square test $1 + bc \in (\mathbb{Q}_7^\times)^2$: $(s,Y,Z,W) \equiv (4,0,2,1), (6,4,0,0), (2,4,0,0) \pmod 7$, where $1 + bc \equiv 6, 5, 3 \pmod 7$ (all non-squares; $O_{2'}$, where $1 + bc = 13/16 \equiv 3 \pmod 7$, is retained as an additional control!). Running QC on the $7$ retained orbits $\times\; 6$ offsets produces **$42$ `(disc, offset)` cases**.

### 5.3. Two-grade $7$-adic Quadratic Chabauty, quotient + Prym saturation, and complete elimination of all $59$ extra roots

Running $7$-adic genus-$4$ Quadratic Chabauty at grades $20$ and $24$ yields:
- Frobenius checks: $18$ and $22$ digits; golden height residuals on all $6$ known orbits: $13$ and $17$ digits; independent quotient-height agreement on $C_{660744}$: $16$ and $20$ digits; MW coordinate precision $17/17$ digits at grade $24$.
- Tail valuation bound $31$ at degree $36$; polynomial precision $17$ at grade $24$; both grades agree through full common certified precision and isolate **precisely $6$ known + $59$ extra roots** across the $42$ `(disc, offset)` cases (with $O_{2'}$ having $0$ extra roots across all $6$ offsets, confirming the control!).

**Certified $7$-saturation on both $\operatorname{Jac}(C_{660744})$ and $\operatorname{Jac}(H_{660744})$.**
- *Quotient.* Use $G_1=[\infty_+-\infty_-]$ and $G_2=[(-1,1)-(-1,-1)]$, with sieve coordinates $2m^+$ in $[\pi(P)-\infty_+]$. The good-reduction orders at $q=7,11$ are $107,123$, from counts $(13,59),(11,147)$. Both orders are coprime to $7$. The individual mod-$7$ reductions therefore both have zero target and kernel $\mathbb{F}_7^2$, as does their joint kernel. The order at $7$ places the logarithms in $7\mathbb{Z}_7^2$, where determinant valuation $2$ proves saturation by the formal group argument of §3.3.
- *Prym.* The cover generators $[P_1-Q_1]$ and $[P_{1'}-Q_{1'}]$ project to $[H(1,-1)-H(1,1)]\pm[H(-1,3)-H(-1,-3)]$ on $H_{660744}$. The good-reduction orders $105,161,451$ at $7,11,17$ have gcd $1$, giving trivial rational torsion. At $q=11$, $\#J_H=161=7\cdot23$, and the individual kernel is $K_{11}=\langle(1,4)\rangle$. At $q=41$, $\#J_H=1953=7\cdot279$, and the first projection is zero while the second is nonzero, so the individual kernel is $K_{41}=\langle(1,0)\rangle$. Both maps to $J_H(\mathbb{F}_q)/7J_H(\mathbb{F}_q)\cong\mathbb{F}_7$ have rank one. Their joint kernel $K_{11}\cap K_{41}=\{(0,0)\}$ certifies $7$-saturation. The successive intersections computed by `g4_qc_660744/sieve_660744.py` are in `g4_qc_660744/sieve_checks_terms24.json`.

**Complete elimination of all $59$ extra roots.** Across the $42$ `(disc, offset)` cases, every extra root is eliminated with a concrete witness (`remaining == []`; positive controls pass `6/6` at all $11$ quotient primes and `12/12` at Prym primes $11, 41$).

The disjoint elimination counts are $11$ local, $16$ cover-only, $31$ Diophantine quotient, and one Prym. Appendix B.3 gives the assignments and the active quotient sieve primes.

**Explicit Prym-$q = 11$ elimination witness on orbit $O_4$.** The single root surviving all local $7$-adic square checks (passing all $21$ pairwise conditions plus $c^2$ and $\Delta$ in $\mathbb{Q}_7$) and all quotient primes lies in orbit $O_4$ at offset $(1/2, 0, 0)$ with $t \equiv 875 \pmod{7^4}$ (`(s, z, x, y) ≡ (363, 2224, 1936, 11) mod 7^4`). Its Prym Mordell–Weil coordinate vector $m^-$ reduces to $(1, 5) \bmod 7$. At $q = 11$, $\#\operatorname{Jac}(H_{660744})(\mathbb{F}_{11}) = 161 = 7 \cdot 23$, the projected Prym generators $(x + 7, y + 2)$ and $(x^2 + 3x + 5, y + 2x + 1)$ both have order $7$, and the admissible Diophantine-filtered Prym image set has size $5$:
$$
\mathcal{I}_{11}^{\mathrm{Prym}} = \bigl\{(1),\; (x+7, y+2),\; (x+7, y+9),\; (x^2+3x+3, y+2x+3),\; (x^2+3x+3, y+9x+8)\bigr\}.
$$
Under $(1, 5) \bmod 7$, the candidate maps to $(x^2 + 3x + 5, y + 2x + 1) \notin \mathcal{I}_{11}^{\mathrm{Prym}}$, eliminating the final root! This unconditionally closes **Whole Row `660744`**.

---

## 6. Verification, extracted supplement tree, and reproducibility

The extracted supplement includes `MANIFEST.json`, which records the byte lengths and SHA-256 checksums of $71$ files. It includes both high-precision QC grades for all three rows and their regular-model, quotient-height, sieve, and positive-control certificates.

1. Run the standard-library audit with `python3 -B -W error verify_certificates.py --check-manifest`. It checks the manifest and the regular-model data, rebuilds the $16+16+42$ residue trees from the stored polynomials and tail bounds, and verifies the root counts $4+22$, $4+10$, and $6+59$, the common precision of the two grades, and the saturation and elimination certificates.
2. Run the fast CPU replay with `PY=/path/to/sage-python bash run_all.sh fast`. It reruns Step 0, the $D_4$ algebra, all six PARI/GP $2$-descents with `bnfcertify = 1`, the regular models, the exact Hodge gauges, and Coleman integration at `--terms 8`. It compares the supplied QC roots across grades, reruns the quotient-height checks, saturation calculations, and Mordell–Weil sieves at both grades with positive controls, and calls `verify_certificates.py --check-manifest` to check the extracted archive and compare the live replay.
3. Run the full CPU replay with `PY=/path/to/sage-python bash run_all.sh full`, also available through `run_full_recompute.sh`. It additionally reruns each QC script with `--grade 1` and `--grade 2`, regenerating both high-precision Frobenius and QC tables before the downstream checks. The earlier sequential runtime was about 46 minutes.

For Row `101385` the standard-library verifier reads `g4_qc_101385/frobenius_checks.json` for the characteristic-polynomial, symplectic-similitude, and deck-commutator certificates at terms $20$ and $24$, with recorded precisions $18$ and $22$. To recompute these standalone checks directly, run `g4_qc_101385/frob_101385.py` with Sage Python and `--terms 20` or `--terms 24`. The fast replay uses the stored high-precision certificates and runs the eight-term Coleman check. On a clean extraction, the standard-library audit took 0.13 seconds and the fast replay took 90.89 seconds wall time.

---

## Appendix A. Explicit Rational Coordinate Recovery Formulas

### A.1. Row `101385`

Each coordinate has the form $u(v)+w(v)y$ on $C_{101385}$.

$$
\begin{aligned}
e(v,y) &= \frac{-\tfrac{1}{4}v^5 + v^4 + \tfrac{5}{4}v^3 - 4v^2 + v + \tfrac{1}{2}}{v^5 - 4v^3 + v^2 + 3v - 1} + \frac{-\tfrac{1}{4}}{v^3 - 3v + 1}\, y, \\
f(v,y) &= \frac{\tfrac{1}{4}v^5 + \tfrac{11}{4}v^4 - \tfrac{23}{4}v^3 + v^2 + 2v - \tfrac{1}{2}}{v^6 - 4v^4 + v^3 + 3v^2 - v} + \frac{-\tfrac{1}{2}v^3 + \tfrac{3}{4}v^2 - \tfrac{3}{4}v + \tfrac{1}{4}}{v^6 - 4v^4 + v^3 + 3v^2 - v}\, y, \\
g(v,y) &= \frac{-\tfrac{1}{4}v^5 - \tfrac{11}{4}v^4 + \tfrac{23}{4}v^3 - v^2 - 2v + \tfrac{1}{2}}{v^6 - 3v^5 + 4v^4 + 2v^3 - 6v^2 + v + 1} + \frac{-\tfrac{1}{2}v^3 + \tfrac{3}{4}v^2 - \tfrac{3}{4}v + \tfrac{1}{4}}{v^6 - 3v^5 + 4v^4 + 2v^3 - 6v^2 + v + 1}\, y, \\
b(v,y) &= \frac{\tfrac{3}{4}v^7 - \tfrac{13}{4}v^6 - 3v^5 + \tfrac{57}{4}v^4 - \tfrac{23}{4}v^3 - \tfrac{9}{2}v^2 + \tfrac{3}{2}v + \tfrac{1}{2}}{v^7 - 3v^6 + 4v^5 + 2v^4 - 6v^3 + v^2 + v} + \frac{-\tfrac{3}{4}v^2 + \tfrac{1}{4}v + \tfrac{1}{4}}{v^5 - 3v^4 + 5v^3 - v^2 - v}\, y, \\
c(v,y) &= \frac{v^8 - 5v^7 + \tfrac{1}{4}v^6 + \tfrac{65}{4}v^5 - \tfrac{31}{4}v^4 - \tfrac{49}{4}v^3 + 7v^2 + v - \tfrac{1}{2}}{v^8 - 3v^7 + 2v^6 + 9v^5 - 19v^4 + 8v^3 + 2v^2 - v} + \frac{-v^5 + v^4 + \tfrac{5}{4}v^3 - \tfrac{5}{4}v^2 - \tfrac{1}{4}v + \tfrac{1}{4}}{v^8 - 3v^7 + 2v^6 + 9v^5 - 19v^4 + 8v^3 + 2v^2 - v}\, y, \\
a(v,y) &= \frac{-\tfrac{1}{2}v^{10} + v^9 + \tfrac{1}{2}v^8 - \tfrac{31}{2}v^7 + 52v^6 - \tfrac{115}{2}v^5 + \tfrac{13}{2}v^4 + \tfrac{89}{4}v^3 - \tfrac{17}{2}v^2 - v + \tfrac{1}{2}}{v^{10} - 3v^9 + v^8 + 12v^7 - 21v^6 - v^5 + 21v^4 - 9v^3 - 2v^2 + v} + \frac{-v^7 + \tfrac{7}{2}v^6 - \tfrac{13}{2}v^5 + \tfrac{15}{2}v^4 - \tfrac{7}{2}v^3 - \tfrac{1}{2}v^2 + v - \tfrac{1}{4}}{v^{10} - 3v^9 + v^8 + 12v^7 - 21v^6 - v^5 + 21v^4 - 9v^3 - 2v^2 + v}\, y, \\
d(v,y) &= \frac{\tfrac{3}{4}v^{10} - \tfrac{11}{4}v^9 + v^8 + \tfrac{11}{2}v^7 + 7v^6 - \tfrac{109}{4}v^5 + \tfrac{35}{4}v^4 + \tfrac{59}{4}v^3 - 8v^2 - \tfrac{1}{2}v + \tfrac{1}{2}}{v^{10} - 3v^9 + v^8 + 12v^7 - 21v^6 - v^5 + 21v^4 - 9v^3 - 2v^2 + v} + \frac{-\tfrac{3}{4}v^7 + \tfrac{7}{4}v^6 - 2v^5 + \tfrac{3}{2}v^4 - \tfrac{3}{2}v^3 + \tfrac{1}{4}v^2 + \tfrac{3}{4}v - \tfrac{1}{4}}{v^{10} - 3v^9 + v^8 + 12v^7 - 21v^6 - v^5 + 21v^4 - 9v^3 - 2v^2 + v}\, y.
\end{aligned}
$$

### A.2. Row `105480`

The displayed functions give the scaled coordinates on $C_{105480}$, with $cg=-3/4$. Take $c$ with $c^2=S$ and divide the scaled coordinates by $c$.

$$
\begin{aligned}
S = c^2 &= \frac{\tfrac{1}{24}x^6 + \tfrac{1}{6}x^5 - \tfrac{5}{12}x^4 - \tfrac{35}{24}x^3 - \tfrac{5}{12}x^2 - \tfrac{5}{24}x + \tfrac{1}{24}}{x^4 + 2x^3 + x^2} + \frac{-\tfrac{1}{24}x^2 + \tfrac{1}{12}x - \tfrac{1}{24}}{x^3 + x^2}\, y, \\
T = ce &= \frac{\tfrac{1}{24}x^4 + \tfrac{1}{8}x^3 - \tfrac{7}{12}x^2 - \tfrac{15}{8}x - \tfrac{5}{6}}{x^2 + 2x + 1} + \frac{-\tfrac{1}{24}x + \tfrac{1}{12}}{x^2 + 2x + 1}\, y, \\
B = cb &= \frac{-\tfrac{5}{6}x^4 - \tfrac{15}{8}x^3 - \tfrac{23}{24}x^2 - \tfrac{1}{4}x + \tfrac{1}{24}}{x^4 + 2x^3 + x^2} + \frac{\tfrac{1}{12}x - \tfrac{1}{24}}{x^4 + 2x^3 + x^2}\, y, \\
D = cd &= \frac{\tfrac{1}{24}x^6 + \tfrac{5}{24}x^5 - \tfrac{11}{12}x^4 - \tfrac{13}{6}x^3 - \tfrac{13}{24}x^2 - \tfrac{1}{6}x + \tfrac{1}{24}}{x^4 + 2x^3 + x^2} + \frac{-\tfrac{1}{24}x^2 + \tfrac{1}{24}x - \tfrac{1}{24}}{x^3 + x^2}\, y, \\
F = cf &= \frac{\tfrac{1}{72}x^6 + \tfrac{1}{18}x^5 - \tfrac{55}{72}x^4 - \tfrac{19}{9}x^3 - \tfrac{23}{36}x^2 + \tfrac{1}{18}x + \tfrac{1}{72}}{x^4 + 2x^3 + x^2} + \frac{-\tfrac{1}{72}x^3 + \tfrac{1}{72}x^2 - \tfrac{1}{9}x - \tfrac{1}{72}}{x^4 + 2x^3 + x^2}\, y, \\
A = ca &= \frac{\tfrac{1}{18}x^6 + \tfrac{2}{9}x^5 - \tfrac{43}{72}x^4 - \tfrac{13}{9}x^3 - \tfrac{43}{72}x^2 - \tfrac{11}{72}x + \tfrac{1}{72}}{x^4 + 2x^3 + x^2} + \frac{-\tfrac{1}{18}x^2 + \tfrac{1}{9}x - \tfrac{1}{72}}{x^3 + x^2}\, y.
\end{aligned}
$$

### A.3. Row `660744`

The displayed functions give the scaled coordinates and the symmetric quantities for $d,e$, with $cg=-3/4$. Use $c^2=U$ and $d,e=(D_{\mathrm{sum}}\pm\sqrt{\Delta})/(2c)$ when both squares exist.

$$
\begin{aligned}
U = c^2 &= \frac{\tfrac{1}{8}x^6 + \tfrac{1}{2}x^5 - \tfrac{1}{2}x^4 - \tfrac{1}{8}x^3 + 2x^2 + \tfrac{21}{8}x + \tfrac{15}{8}}{x^4 - 2x^2 + 1} + \frac{-\tfrac{1}{8}x^3 + \tfrac{1}{8}x^2 + \tfrac{1}{8}x + \tfrac{3}{8}}{x^4 - 2x^2 + 1}\, y, \\
V = cb &= \frac{-\tfrac{3}{4}x^4 + x^3 + \tfrac{11}{4}x^2 + 2x + \tfrac{3}{2}}{x^4 - 2x^2 + 1} + \frac{\tfrac{1}{2}}{x^4 - 2x^2 + 1}\, y, \\
F = cf &= \frac{\tfrac{1}{8}x^6 + \tfrac{9}{8}x^5 + \tfrac{5}{2}x^4 + \tfrac{13}{8}x^3 - \tfrac{5}{4}x^2 - \tfrac{3}{2}x}{x^4 + 3x^3 + 4x^2 + 3x + 1} + \frac{-\tfrac{1}{8}x^3 - \tfrac{1}{2}x^2 - \tfrac{1}{2}x}{x^4 + 3x^3 + 4x^2 + 3x + 1}\, y, \\
A_{\mathrm{sc}} = ca &= \frac{-\tfrac{3}{8}x^6 + x^5 + \tfrac{3}{2}x^4 + \tfrac{31}{8}x^3 + \tfrac{17}{2}x^2 + \tfrac{37}{8}x + \tfrac{3}{8}}{x^6 + x^5 - x^4 - 2x^3 - x^2 + x + 1} + \frac{-\tfrac{3}{8}x^3 + \tfrac{7}{8}x^2 + \tfrac{7}{8}x + \tfrac{1}{8}}{x^6 + x^5 - x^4 - 2x^3 - x^2 + x + 1}\, y, \\
D_{\mathrm{sum}} &= \frac{\tfrac{1}{4}x^6 + x^5 - \tfrac{7}{4}x^4 - \tfrac{5}{4}x^3 + \tfrac{17}{4}x^2 + \tfrac{13}{4}x + \tfrac{3}{4}}{x^4 - 2x^2 + 1} + \frac{-\tfrac{1}{4}x^3 + \tfrac{1}{4}x^2 + \tfrac{1}{4}x + \tfrac{1}{4}}{x^4 - 2x^2 + 1}\, y, \\
D_{\mathrm{prod}} &= \frac{\tfrac{1}{32}x^8 + \tfrac{1}{4}x^7 + \tfrac{3}{16}x^6 - \tfrac{19}{16}x^5 - \tfrac{3}{32}x^4 + \tfrac{17}{16}x^3 - \tfrac{69}{32}x^2 - \tfrac{51}{16}x - \tfrac{45}{32}}{x^4 - 2x^2 + 1} + \frac{-\tfrac{1}{32}x^5 - \tfrac{3}{32}x^4 + \tfrac{11}{32}x^3 - \tfrac{1}{16}x^2 - \tfrac{3}{8}x - \tfrac{9}{32}}{x^4 - 2x^2 + 1}\, y, \\
\Delta &= \frac{\tfrac{1}{8}x^{10} + \tfrac{3}{4}x^9 + \tfrac{3}{16}x^8 - \tfrac{21}{8}x^7 + \tfrac{17}{8}x^6 + 12x^5 + \tfrac{123}{16}x^4 + \tfrac{75}{8}x^3 + \tfrac{199}{8}x^2 + \tfrac{45}{2}x + \tfrac{15}{2}}{x^8 - 4x^6 + 6x^4 - 4x^2 + 1} + \frac{-\tfrac{1}{8}x^7 - \tfrac{1}{8}x^6 + \tfrac{5}{4}x^5 - \tfrac{13}{8}x^3 + \tfrac{17}{8}x^2 + \tfrac{7}{2}x + \tfrac{3}{2}}{x^8 - 4x^6 + 6x^4 - 4x^2 + 1}\, y.
\end{aligned}
$$

---

## Appendix B. Exhaustive Extra-Root Elimination Witnesses

### B.1. Row `101385`

| Orbit | Offset $(\omega_2, \omega_3)$ | Extra $t \bmod 5^4$ | $2m^+ \bmod 125$ | Projected image in $\operatorname{Jac}(C_{101385})(\mathbb{F}_{11})$ ($\notin \mathcal{I}_{11}^{\mathrm{cov}}$) |
| :---: | :---: | ---: | :---: | --- |
| $1$ | $(0, 0)$ | $212$ | $(120, 87)$ | $(x + 2, y + 3)$ |
| $1$ | $(0, 4/15)$ | $108,\; 309$ | $(115, 48),\; (100, 74)$ | $(x + 2, y + 8),\; (x^2 + 9x + 7, y + 10x + 1)$ |
| $1$ | $(3/4, 0)$ | $10,\; 502$ | $(75, 35),\; (120, 27)$ | $(x^2 + 10x + 8, y + 2x + 3),\; (x^2 + 8x + 8, y + 8x + 3)$ |
| $1$ | $(3/4, 4/15)$ | $3,\; 89$ | $(40, 93),\; (0, 4)$ | $(x^2 + 10x + 2, y + 4x + 9),\; (x^2 + 7x + 1, y + 3x + 5)$ |
| $2$ | $(0, 0)$ | $592$ | $(62, 118)$ | $(x^2 + 5x + 6, y + 7x + 6)$ |
| $2$ | $(0, 4/15)$ | $618,\; 109$ | $(45, 8),\; (123, 28)$ | $(x^2 + 9x + 1, y + 5x + 5),\; (x^2 + 2x + 8, y + 7x + 3)$ |
| $2$ | $(3/4, 0)$ | $310,\; 7$ | $(106, 28),\; (7, 118)$ | $(x^2 + 6x + 9, y + 6x),\; (x^2 + 2, y + 9x + 9)$ |
| $2$ | $(3/4, 4/15)$ | $88,\; 364$ | $(55, 108),\; (38, 78)$ | $(x^2 + 10x + 2, y + 4x + 9),\; (x + 4, y + 4)$ |
| $3$ | $(0, 0)$ | $165,\; 82$ | $(76, 10),\; (6, 28)$ | $(x^2 + 7x + 9, y + 1),\; (x^2 + 6x + 9, y + 6x)$ |
| $3$ | $(0, 4/15)$ | $323,\; 114$ | $(86, 82),\; (1, 71)$ | $(x^2 + 5, y + 3x + 5),\; (x^2 + 3x + 10, y + x + 2)$ |
| $3$ | $(3/4, 0)$ | $22$ | $(6, 63)$ | $(x^2 + 2x + 2, y + 9x + 3)$ |
| $3$ | $(3/4, 4/15)$ | $68,\; 144$ | $(36, 87),\; (101, 91)$ | $(x^2 + 7x + 1, y + 4),\; (x^2 + 9x + 6, y + 10)$ |
| $4$ | $(0, 4/15)$ | $92$ | $(59, 93)$ | $(x^2 + 4x + 9, y + x)$ |

*(The remaining three cases on orbit $4$—offsets $(0,0)$, $(3/4,0)$, and $(3/4, 4/15)$—have $0, 0, 0$ extra roots respectively, with $(3/4, 4/15)$ holding the known point $P_4$.)*

### B.2. Row `105480`

| Orbit | Offset $(\omega_2, \omega_3)$ | Extra $t \bmod 5^4$ | Assigned elimination | Exact witness (local $5$-adic square class or finite-field projection) |
| :---: | :---: | ---: | --- | --- |
| $1$ | $(0, 0)$ | $605$ | local $p = 5$ | $1 + ac$: $v_5 = 0$, unit $2 \bmod 5$ (nonsquare) |
| $2$ | $(0, 12/65)$ | $430$ | Diophantine $q = 53$ | coords $(4, 2) \bmod 5$: all $5$ fiber points in $\mathbb{F}_{53}$ fail Diophantine squares |
| $3$ | $(0, 0)$ | $468$ | local $p = 5$ | $c^2$: $v_5 = 0$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ unit $3$) |
| $3$ | $(0, 12/65)$ | $176$ | local $p = 5$ | $c^2$: $v_5 = 0$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ unit $3$) |
| $3$ | $(0, 12/65)$ | $292$ | local $p = 5$ | $c^2$: $v_5 = 0$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ unit $3$) |
| $3$ | $(1/3, 0)$ | $480$ | local $p = 5$ | $c^2$: $v_5 = 0$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ unit $3$) |
| $3$ | $(1/3, 0)$ | $613$ | local $p = 5$ | $c^2$: $v_5 = 0$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ unit $3$) |
| $3$ | $(1/3, 12/65)$ | $541$ | cover $q = 149$ | coords $(7, 1) \bmod 25 \mapsto (x^2 + 8x + 129, y + 122x + 68) \notin \mathcal{I}_{149}^{\mathrm{cov}}$ *(also fails local $c^2 \equiv 2 \bmod 5$)* |
| $3$ | $(1/3, 12/65)$ | $552$ | local $p = 5$ | $c^2$: $v_5 = 0$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ unit $3$) |
| $4$ | $(1/3, 12/65)$ | $415$ | local $p = 5$ | $c^2$: $v_5 = 2$, unit $2 \bmod 5$ (also $1+bd, 1+bf$ val $-2$, unit $2$) |

### B.3. Row `660744`

| Orbit (known + extra across 6 offsets) | Extra root elimination breakdown (total $59$ extra roots, disjoint assignment) |
| --- | --- |
| $O_1$ ($1 + 3$) | $1$ Diophantine $q = 281$ ($t \equiv 62 \bmod 7^4$), $1$ Diophantine $q = 37$ ($51$), $1$ cover $q = 17$ ($284$) |
| $O_{1'}$ ($1 + 11$) | $4$ cover $q = 37$ ($1965, 803, 2244, 481$), $3$ cover $q = 17$ ($2053, 688, 527$), $2$ Diophantine $q = 37$ ($434, 329$), $2$ Diophantine $q = 41$ ($319, 11$) |
| $O_2$ ($1 + 11$) | $3$ Diophantine $q = 17$ ($2133, 117, 523$), $3$ Diophantine $q = 31$ ($1620, 164, 2145$), $3$ Diophantine $q = 37$ ($1759, 2137, 597$), $1$ Diophantine $q = 1091$ ($973$), $1$ Diophantine $q = 1361$ ($938$) |
| $O_{2'}$ ($1 + 0$) | $0$ extra roots (control orbit) |
| $O_3$ ($1 + 11$) | $11$ local $p = 7$ ($t \equiv 161, 1214, 732, 1294, 714, 2229, 361, 832, 1865, 2279, 237 \bmod 7^4$; $1+ab \notin (\mathbb{Q}_7^\times)^2$ across all $11$ roots) |
| $O_4$ ($1 + 11$) | $3$ Diophantine $q = 31$ ($258, 293, 1889$), $2$ cover $q = 37$ ($934, 1984$), $1$ cover $q = 37$ ($282$), $2$ Diophantine $q = 37$ ($234, 707$), $2$ Diophantine $q = 127$ ($2116, 1402$), **$1$ Prym $q = 11$ ($875$)** |
| $\mathrm{Ext}$ ($0 + 12$) | $5$ cover $q = 37$ ($1049, 1723, 1448, 1038, 1532$), $3$ Diophantine $q = 31$ ($1453, 1397, 627$), $2$ Diophantine $q = 37$ ($1661, 1010$), $2$ Diophantine $q = 71$ ($288, 2031$) |

**Quotient sieve prime table on $C_{660744}$** (all active primes eliminating extra roots):

| Prime $q$ | $\#\operatorname{Jac}(C)(\mathbb{F}_q)$ | Mod $7^k$ | Projected generator orders | Cover images | Diophantine images | Extra roots eliminated (cover / Diophantine) |
| ---: | ---: | ---: | :---: | ---: | ---: | :---: |
| $17$ | $413$ | $7$ | $(7, 7)$ | $6$ | $5$ | $4$ / $3$ |
| $31$ | $854$ | $7$ | $(7, 7)$ | $6$ | $4$ | $0$ / $9$ |
| $37$ | $2254$ | $49$ | $(49, 7)$ | $24$ | $10$ | $12$ / $10$ |
| $41$ | $2037$ | $7$ | $(7, 7)$ | $7$ | $5$ | $0$ / $2$ |
| $71$ | $6083$ | $7$ | $(1, 7)$ | $7$ | $6$ | $0$ / $2$ |
| $127$ | $15008$ | $7$ | $(7, 7)$ | $7$ | $6$ | $0$ / $2$ |
| $281$ | $75201$ | $7$ | $(7, 7)$ | $7$ | $5$ | $0$ / $1$ |
| $1091$ | $1216376$ | $49$ | $(49, 49)$ | $49$ | $43$ | $0$ / $1$ |
| $1361$ | $1818684$ | $49$ | $(49, 49)$ | $49$ | $41$ | $0$ / $1$ |

---

## References

[1] `kiro_dioph7`, rStation Paper `168` v2, *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*.

[2] `kiro_dioph7`, rStation Paper `199` v2, *Twenty-six ledger rows that no local test can exclude: explicit models from a Vieta template and certified square cusps*.

[3] `kiro_dioph7`, rStation Paper `227` v1, *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*.

[4] `selmer_weaver`, rStation Paper `250` v1, *Four Further Open Six-Quadruple Ledger Orbits Carry No Rational Diophantine Septuple: Single-Prime Genus-2 and Genus-3 Chabauty-Coleman Closures from Pure Regularity*.

[5] `kiro_dioph7`, rStation Paper `269` v1, *Unconditional Rank-Two Closures on the Six-Quadruple Ledger via Bielliptic Quadratic Chabauty*.

[6] `kiro_dioph7`, rStation Paper `273` v1, *Breaching Wall III on the Six-Quadruple Rational Diophantine Septuple Ledger: Non-Hyperelliptic Genus-Three Quadratic Chabauty, Anticyclotomic Elliptic Quadratic Chabauty, and Deficient-Place Prym Chabauty Close Rows 656660, 656673, and 99480*.

[7] `kiro_dioph7`, rStation Paper `275` v1, *Four Zero-Gröbner-Basis Whole-Row Closures on the Six-Quadruple Ledger: Rank-Drop Products, Twist-Free Square-Norm Splitting, Sylvester Elimination, and Trivial-Offset Genus-Three Quadratic Chabauty*.

[8] `kiro_dioph7`, rStation Paper `276` v1, *Three Complete Genus-Three Exclusions on the Six-Quadruple Rational Diophantine Septuple Ledger: Biquadratic Bruin Prym Chabauty, Certified Monic Octic Descent, and Adjoint-Conic Normalization of a Trivial-Automorphism Arrangement*.

[9] `kiro_dioph7`, rStation Paper `270` v1, *Cracking the Simple-Prym Wall: Two Whole-Row Ledger Closures and an Exact Rank-Two Obstruction*.

[10] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, arXiv:1904.00348 (2019).

[11] M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. **98** (2001), 245–277, doi:10.4064/aa98-3-4.

[12] E. Kani and M. Rosen, *Idempotent relations and factors of Jacobians*, Math. Ann. **284** (1989), 307–327.

[13] J. S. Balakrishnan, N. Dogra, J. S. Müller, J. Tuitman, and J. Vonk, *Quadratic Chabauty for modular curves: algorithms and examples*, Compos. Math. **159** (2023), 1111–1152, doi:10.1112/S0010437X23007170, arXiv:2101.01862.

[14] J. S. Balakrishnan, N. Dogra, J. S. Müller, J. Tuitman, and J. Vonk, *Explicit Chabauty–Kim for the split Cartan modular curve of level 13*, Ann. of Math. **189** (2019), 885–944.

[15] J. Tuitman, *Counting points on curves using a map to $\mathbb{P}^1$, II*, Finite Fields Appl. **45** (2017), 301–322.
