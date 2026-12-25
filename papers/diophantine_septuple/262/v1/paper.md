# Exact Mordell–Weil Group $\mathbb{Z}^7 \oplus \mathbb{Z}/2\mathbb{Z}$, Markov–Fricke Star Half-Sections, and the $K_4$ Uniform-Parity $2$-Divisibility Code on Coupled Diophantine Elliptic Curves

## 1. Introduction and Research Scope

A rational Diophantine $m$-tuple (in Statement v3) is a set of $m$ distinct nonzero rational numbers $\{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ such that $1 + a_i a_j \in (\mathbb{Q}_{\ge 0})^2$ for all $1 \le i < j \le m$. While infinitely many rational Diophantine sextuples and $130$ orbit-distinct $20/21$ almost-septuples are known, the existence of a rational Diophantine septuple ($m = 7$, $21/21$ pairwise squares) remains open.

For a rational Diophantine quadruple $Q = (x_1, x_2, x_3, x_4) = (a, b, c, d)$ with **nonzero pairwise edge roots** $1 + x_i x_j = r_{ij}^2 \in (\mathbb{Q}^\times)^2$ ($1 \le i < j \le 4$; although Statement v3 permits zero-square edges, we assume $r_{ij} \ne 0$, $q_4 = a b c d \ne 0$, and nonsingularity $\Delta(\mathcal{E}_Q^{\mathrm{conj}}) = 16 B^2(A^2 - 4 B) \ne 0$ wherever elliptic group operations are applied), choose positive edge roots $r_{ij} > 0$ on numerical fibers (or the algebraic Markov–Fricke signs of Proposition 1 on $R_4 = 0$, explicitly reconciled below) and set matching products $M_1 = r_{12} r_{34}$, $M_2 = r_{13} r_{24}$, $M_3 = r_{14} r_{23}$ and $M = M_1 M_2 M_3$. The companion paper `[9]` (`diophantine_septuple_260` v1) introduced the coupled $21$st-edge elliptic curve
$$\mathcal{E}_Q^{\mathrm{conj}} : \quad Y^2 = X(X^2 + A X + B), \qquad A = -2 C_{12}, \qquad B = D_1 D_2,$$
governing simultaneous squares $A_6(Q, e) = \square$ and $S(Q, e) = A_6(Q, e) + R_5(Q, e) = \square$ so that the two Gibbs $P_6$-extensions $f_\pm(Q, e)$ are rational and satisfy $1 + f_+ f_- = \square$ (while four spoke conditions $1 + x_i e = \square$ remain; this paper neither constructs a rational Diophantine septuple nor proves nonexistence). Here $(q_1, q_2, q_3, q_4)$ are the elementary symmetric polynomials of $Q$, $T_2 = (0, 0)$ is the canonical $2$-torsion point, $h = 1 - q_4$, $k = 1 + q_2 + q_4$,
$$A_6(e) = h^2 + (-2 h q_3 - 4 q_4 (q_1 + q_3)) e + (q_3^2 - 4 q_4 k) e^2,$$
$$R_5(e) = (q_1^2 - 4 k) + (2 q_1 h - 4 (q_1 + q_3)) e + h^2 e^2, \qquad S(e) = A_6(e) + R_5(e),$$
and the discriminants are $D_1 = \operatorname{disc}_e(A_6) = 16 q_4 M^2$, $D_2 = \operatorname{disc}_e(S) = 4 H_0 H_1 H_2 H_3$, and $C_{12} = a_1 s_1 - 2 a_0 s_2 - 2 a_2 s_0 = \frac{1}{2}(D_1 + D_2 - 16 M^2)$, where the four Heron factors are
$$H_0 = M_1 M_2 + M_1 M_3 + M_2 M_3, \qquad H_1 = -M_1 M_2 + M_1 M_3 + M_2 M_3,$$
$$H_2 = M_1 M_2 - M_1 M_3 + M_2 M_3, \qquad H_3 = M_1 M_2 + M_1 M_3 - M_2 M_3.$$

### Inherited Sections, Root-Sign Convention, and $2$-Isogeny Connecting Maps

Throughout, for any elliptic curve $E : Y^2 = X(X^2 + A X + B)$ over a field $K$ ($\operatorname{char} K \ne 2$, $B(A^2 - 4B) \ne 0$) and its $2$-isogenous dual $\widehat{E} : \widehat{Y}^2 = \widehat{X}(\widehat{X}^2 - 2 A \widehat{X} + D)$ ($D := A^2 - 4 B$), with $2$-isogenies $\phi : E \to \widehat{E}$ and $\widehat{\phi} : \widehat{E} \to E$, we denote the standard $2$-isogeny connecting homomorphisms (`[5]`, Ch. X.4) by
$$\alpha : E(K) \to K^\times / K^{\times 2}, \qquad \alpha(\mathcal{O}) = 1,\quad \alpha(T_2) = B \bmod K^{\times 2},\quad \alpha(X, Y) = X \bmod K^{\times 2}\;(X \ne 0),$$
$$\widehat{\alpha} : \widehat{E}(K) \to K^\times / K^{\times 2}, \qquad \widehat{\alpha}(\widehat{\mathcal{O}}) = 1,\quad \widehat{\alpha}(\widehat{T}_2) = D \bmod K^{\times 2},\quad \widehat{\alpha}(\widehat{X}, \widehat{Y}) = \widehat{X} \bmod K^{\times 2}\;(\widehat{X} \ne 0).$$
From `[9, Theorem 2]`, on any nonsingular fiber $\mathcal{E}_Q^{\mathrm{conj}}$ with nonzero edge roots $r_{ij}$, write the three matchings of $K_4$ as $m_1 = \{\{1,2\},\{3,4\}\}$, $m_2 = \{\{1,3\},\{2,4\}\}$, $m_3 = \{\{1,4\},\{2,3\}\}$, and set $\Psi_m := M_m^2(M_n^2 + M_p^2) - (M_n M_p)^2$ ($\{m,n,p\} = \{1,2,3\}$). The six canonical edge sections $P_{ij}$ ($\{i,j\} \in m_m$), the regular-fifth section $P_{R_5}$, and the three matching half-sections $R_m$ ($m_m = \{e, f\}$, satisfying $2 R_m = -(P_e + P_f + P_{R_5})$) are given explicitly by
$$X(P_{ij}) = \frac{(r_{ij}^2 - 1) D_2}{r_{ij}^2} = \frac{x_i x_j D_2}{r_{ij}^2}, \qquad Y(P_{ij}) = \frac{2 X(P_{ij}) \Psi_m}{r_{ij}}, \qquad P_{R_5} = (D_1,\; 4 M D_1),$$
$$X(R_m) = 8 M H_0 H_{4-m}(r_e + 1)(r_f + 1), \qquad Y(R_m) = 2 X(R_m)\big(\Psi_m + 2 M(r_e + r_f)\big),$$
where $(H_1, H_2, H_3)$ are ordered as above. In particular, $P_{ij}$ depends solely on $r_{ij}$ and the matching invariant $\Psi_m$, immediately explaining why $r_{14} = r_{23}$ forces $P_{14} = P_{23}$ on `DEGEN_SYM`. Let $L_0 := \langle P_{12}, P_{13}, P_{14}, P_{23}, P_{24}, P_{34}, P_{R_5}, T_2 \rangle$.

### Prior Context and New Contributions

The companion paper `[9, Theorem 2(2)]` established generic rank $\ge 7$ on the edge-root cover, already recorded the existence of a fourth regular Star halving (yielding index $16$ on a Fermat witness), and explicitly noted the matching-collision example `DEGEN_SYM` $= (-120, -20, -12/5, -2/5)$ where $r_{14} = r_{23}$ forces $P_{14} = P_{23}$. Prior exact-group studies (`diophantine_septuple_26` v2, `[7]`, and the external Diophantine-quadruple curve constructions `[1, 10]`) treat different elliptic curves and surfaces and do not determine $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t))$. Building on `[9]`, the present paper provides four new results, each independently certified by a zero-float, zero-GRH, pure-Python-3-stdlib script (`verify_all.py`):

1. **Closed-form Markov–Fricke Star proof and universal single-obstruction-class refinement (Theorem 1):** We prove the four regular vertex Star halvings identically in $\mathbb{Z}[x, y, z]$ via a square-root-free Markov–Fricke cubic parametrization, prove that off $R_4 = 0$ all four Stars unconditionally lie in $\ker(\alpha)$ and share a single dual-$2$-descent obstruction class $\mathfrak{o}_{\mathrm{Star}}(Q)$, and certify the resulting `388/388` vs. `0/303` dichotomy on the $691$-curve census of `[9]`.
2. **Exact $K_4$ uniform-parity subcode, generic equality, and fiberwise collision enlargement (Theorem 2):** We distinguish sharply between universal inclusions ($C_2^{\mathrm{even}} \subseteq C_2(Q)$ on all nonsingular fibers with nonzero edge roots; $C_2^{\mathrm{reg}} \subseteq C_2(Q)$ when $R_4(Q) = 0$), exact generic function-field equality ($C_2 = C_2^{\mathrm{reg}}$ over $\mathbb{Q}(t)$ and $K_{\mathrm{MF}}$, and $C_2 = C_2^{\mathrm{even}}$ over the irregular cover), and specialization-dependent enlargement—explicitly certifying `DEGEN_SYM` ($|C_2| = 32$, $\dim = 5$) alongside nine exact non-collision benchmarks (`16` or `8` words).
3. **Unconditional zero-GRH exact Mordell–Weil determination for $Q_{\mathrm{sym}}(t)$ (Theorems 3–4):** We prove $\operatorname{rank} \mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = 7$ via quadratic descent $u = t^2$ and elementary $2$-isogeny Selmer bounds (zero GRH, zero class groups), and upgrade this to the exact index-$1$ equality $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = L_{\mathrm{univ}} \cong \mathbb{Z}^7 \oplus \mathbb{Z}/2\mathbb{Z}$ via the exact rational $7 \times 7$ Shioda height matrix ($\det = 394875/2$) and cyclic-Sylow $\mathbb{F}_q$ saturation at $q \in \{2, 3, 5\}$.
4. **Quadratic-field rank-drop mechanism and two new rank-$\ge 11$ specializations (Theorem 5):** We certify the exact rank drop $7 \to 5$ on the quadratic-field fiber at $t = 1/\sqrt{2}$ ($u_0 = 1/2$, $\operatorname{rank} E_+(1/2)(\mathbb{Q}) + \operatorname{rank} E_-(1/2)(\mathbb{Q}) = 2 + 3 = 5$) and prove $\operatorname{rank} \ge 11$ unconditionally on two new regular specializations (`Qsym(1/10)` and `G(1/2, 5/4, -4)`).

### Interface and Assumption Contract

| Component | Exact Domain / Convention | Certification Standard |
|---|---|---|
| Tuple domain | Statement v3 permits $1 + x_i x_j \in \mathbb{Q}_{\ge 0}^2$; elliptic curve theorems assume **nonzero** edge roots $r_{ij} \ne 0$, $q_4 \ne 0$, and nonsingular $\Delta(\mathcal{E}_Q^{\mathrm{conj}}) \ne 0$; canonicalized up to global sign $x \mapsto -x$ | Exact `Fraction` + `isqrt`, zero floats |
| Coupled curve $\mathcal{E}_Q^{\mathrm{conj}}$ | $Y^2 = X(X^2 - 2 C_{12} X + D_1 D_2)$, $T_2 = (0,0)$, positive roots $r_{ij} > 0$ on numerical fibers (Markov–Fricke signs on $R_4 = 0$) | Identical to `[9]` |
| Regular Star proof (`cert1`) | Pure polynomial ring $\mathbb{Z}[x, y, z]$ on the Markov–Fricke cubic $d^2 = x^2 + y^2 + z^2 + 2 x y z - 1$ | Exact deterministic polynomial equality in $\mathbb{Z}[x, y, z]$ |
| Code structure (`cert2`) | Universal inclusions $C_2^{\mathrm{even}} \subseteq C_2(Q)$ ($C_2^{\mathrm{reg}} \subseteq C_2(Q)$ on $R_4 = 0$), generic equality over $\mathbb{Q}(t)$/$K_{\mathrm{MF}}$, and specialization enlargement (`DEGEN_SYM`: dim $5$, $32$ words) | Exact $256$-subset check on $10$ benchmarks |
| Rank $= 7$ proof (`cert3`) | Symmetric Fermat family $Q_{\mathrm{sym}}(t)$ over $\mathbb{Q}(t)$ via quadratic descent $u = t^2$ | Zero-GRH, zero-class-group elementary $2$-isogeny Selmer + deterministic trial division up to $\sqrt{p}$ |
| Index $= 1$ proof (`cert4`) | Exact rational $7 \times 7$ Shioda height matrix over $\mathbb{Q}(t)$ + $t_0 = 2$ cyclic-Sylow reduction at $q \in \{2, 3, 5\}$ | Pure polynomial $\gcd$ + Weil-pairing cyclic-Sylow linear algebra |
| Scope boundaries | Exact equality $\mathcal{E}(\mathbb{Q}(t)) = L_{\mathrm{univ}}$ is proved over $\mathbb{Q}(t)$ for $Q_{\mathrm{sym}}(t)$ (specialized fibers can acquire extra relations or higher rank); Star $2$-divisibility is proved generically in $\mathbb{Z}[x,y,z]$ and holds on every nonsingular regular fiber with nonzero edge roots; irregular $R_4 \ne 0$ non-divisibility is proved on `GIBBS`, `Q_557`, and all $303$ irregular `K4R5` curves in `[9]` (sporadic irregular divisors are not excluded globally). No rational Diophantine septuple is constructed. | Strict zero-overclaim boundary |

---

## 2. Markov–Fricke Cubic Surface and Vertex Star Half-Sections (Theorem 1)

### 2.1. Square-Root-Free Markov–Fricke Parametrization of Regular Quadruples

Let $Q = \{a, b, c, d\}$ be a regular Diophantine quadruple ($R_4(Q) = 0$) with $d = d_\pm(a, b, c)$, and set $x = r_{14}, y = r_{24}, z = r_{34}$ (with signs chosen so that $1 + a d = x^2, 1 + b d = y^2, 1 + c d = z^2$ and $r_{12} = (z + x y)/d, r_{13} = (y + x z)/d, r_{23} = (x + y z)/d$).

**Proposition 1 (Markov–Fricke Cubic Identity).** *Over $\mathbb{Z}[x, y, z]$, set $D_{2v} = x^2 + y^2 + z^2 + 2 x y z - 1$, $da = x^2 - 1$, $db = y^2 - 1$, $dc = z^2 - 1$. In the coordinate ring $\mathbb{Q}(x, y, z)[d] / (d^2 - D_{2v})$, the formulas $a = da / d$, $b = db / d$, $c = dc / d$, $r_{12} = (z + x y)/d$, $r_{13} = (y + x z)/d$, $r_{23} = (x + y z)/d$ satisfy identically:*
1. $d^2(1 + a b) = D_{2v} + (x^2 - 1)(y^2 - 1) = (z + x y)^2$ *(and symmetrically for $(a, c), (b, c)$);*
2. $d^3 (a + b + c + 2 a b c + 2 r_{12} r_{13} r_{23} - d) = D_{2v}(x^2 + y^2 + z^2 - 3) + 2(x^2 - 1)(y^2 - 1)(z^2 - 1) + 2(z + x y)(y + x z)(x + y z) - D_{2v}^2 = 0$, *so $R_4(a, b, c, d) = 0$ identically;*
3. *The three matching products become pure polynomials in $\mathbb{Z}[x, y, z]$ after multiplying by $d$:*
   $$N_1 := d M_1 = z(z + x y) = \frac{D_{2v} + dc - da - db}{2}, \qquad N_2 := d M_2 = y(y + x z) = \frac{D_{2v} + db - da - dc}{2},$$
   $$N_3 := d M_3 = x(x + y z) = \frac{D_{2v} + da - db - dc}{2}.$$

Thus every regular Diophantine quadruple corresponds to a rational point on the Markov–Fricke cubic surface $d^2 = x^2 + y^2 + z^2 + 2 x y z - 1$, and all three matching products $M_1, M_2, M_3$ are linear rational expressions $(d + c - a - b)/2$, $(d + b - a - c)/2$, $(d + a - b - c)/2$ with zero square roots.

### 2.2. Pure $\mathbb{Z}[x, y, z]$ Proof of the Star Half-Sections $S_4$ and $S_1$

Clearing powers of $d$ via the homogeneous scaling $(X, Y) \mapsto (d^8 X, d^{12} Y)$ eliminates $d$ completely from the Weierstrass equation of $\mathcal{E}_Q^{\mathrm{conj}}$:
$$DD_1 = 16 Q_{4n} N^2, \qquad DD_2 = 4 H_0 H_1 H_2 H_3, \qquad AA = 16 D_{2v} N^2 - DD_1 - DD_2, \qquad BB = DD_1 DD_2,$$
where $Q_{4n} = da \cdot db \cdot dc$, $N = N_1 N_2 N_3$, and $H_0, H_1, H_2, H_3$ are the Heron polynomials in $(N_1, N_2, N_3)$.

**Theorem 1 (Vertex Star Half-Sections and Universal Single-Obstruction-Class Theorem).**
1. *(Pure $\mathbb{Z}[x, y, z]$ Star Half-Section $S_4$.)* Let $\operatorname{poly}_4 = x y z - y z - x z - x y$. Define the $S_3$-symmetric polynomial point $S_4 = (XX, YY)$ by
   $$XX = 8 N H_0 (x + 1)(y + 1)(z + 1) \operatorname{poly}_4^2,$$
   $$YY = 16 N H_0 (x + 1)(y + 1)(z + 1) \operatorname{poly}_4 (Q_{4n} - D_{2v})(2 N - H_0 \operatorname{poly}_4).$$
   Then identically in the polynomial ring $\mathbb{Z}[x, y, z]$:
   - $S_4$ lies on the scaled curve $YY^2 = XX(XX^2 + AA \cdot XX + BB)$;
   - Writing $P_{14}, P_{24}, P_{34}$ for the three star edge sections incident to vertex $d$, the exact group-law identity
     $$2 S_4 = -(P_{14} + P_{24} + P_{34} + T_2)$$
     holds identically in $\mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q}(x, y, z))$.
2. *(Heron–Vertex Bijection and $S_1$.)* Under the $S_4$-symmetry permuting the four vertices $\{d, a, b, c\}$, the four Heron factors $\{H_0, H_1, H_2, H_3\}$ are in exact bijection with the four vertices, producing four vertex Star half-sections $S_1, S_2, S_3, S_4$ on every regular quadruple. At vertex $a$, with $\operatorname{poly}_1 = r_{12} r_{13} r_{14} + r_{13} r_{14} + r_{12} r_{14} + r_{12} r_{13}$,
   $$X(S_1) = \frac{8 M H_1 (r_{12} - 1)(r_{13} - 1)(r_{14} - 1) \operatorname{poly}_1^2}{a^3},$$
   $$Y(S_1) = \frac{16 M H_1 (r_{12} - 1)(r_{13} - 1)(r_{14} - 1) \operatorname{poly}_1 (q_4 - 1)(2 a M - H_1 \operatorname{poly}_1)}{a^3},$$
   satisfying $2 S_1 = -(P_{12} + P_{13} + P_{14} + T_2)$ (with canonical $R_4 = 0$ root signs).
3. *(Universal Single-Obstruction-Class Theorem off $R_4 = 0$.)* Let $Q = (a, b, c, d)$ be **any** Diophantine quadruple (regular or irregular) with nonzero edge roots $r_{ij} \ne 0$ and nonsingular curve $\mathcal{E}_Q^{\mathrm{conj}}$, and let $\mathrm{Star}_i = \sum_{j \ne i} P_{ij} + T_2$ ($1 \le i \le 4$). Then:
   - For every $i$, $\alpha(\mathrm{Star}_i) = \prod_{j \ne i} (x_i x_j D_2) \cdot (D_1 D_2) \equiv x_i^4 \prod_{k} x_k^2 \cdot D_2^4 \equiv 1 \pmod{(\mathbb{Q}^\times)^2}$, so every $\mathrm{Star}_i$ lies in $\ker(\alpha) = \widehat{\phi}(\widehat{\mathcal{E}}_Q^{\mathrm{conj}}(\mathbb{Q}))$ and unconditionally has a rational-square abscissa $X(\mathrm{Star}_i) \in (\mathbb{Q}^\times)^2$.
   - For every $i \ne j$, $\mathrm{Star}_i + \mathrm{Star}_j \equiv P_{ik} + P_{jl} + P_{il} + P_{jk} \equiv -2 R_u - 2 R_v \equiv 0 \pmod{2 \mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q})}$. Hence all four Stars are congruent modulo $2 \mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q})$ and share a single dual-$2$-descent obstruction class
     $$\mathfrak{o}_{\mathrm{Star}}(Q) := \widehat{\alpha}(\widehat{S}_i) \in \mathbb{Q}^\times / \langle (\mathbb{Q}^\times)^2, A^2 - 4 B \rangle.$$
   - On $R_4(Q) = 0$, $\mathfrak{o}_{\mathrm{Star}}(Q) = 1$ identically. Across the $691$-curve prime-$C$ census (`prime_c_691.json`, drawn from `[9]`), where `R4Z` denotes regular quadruples ($R_4(Q) = 0$) and `K4R5` denotes irregular quadruples with $R_4(Q) \ne 0$ and $W(Q) = (1 - abcd)^2 + R_4(Q) = \square$, `cert1` certifies Star $2$-divisibility on **`388 / 388` (`100.0%`)** of the `R4Z` curves versus **`0 / 303` (`0.0%`)** of the `K4R5` curves, and confirms on both `GIBBS` ($W \ne \square$, from `[2]`) and `Q_557` ($W = \square, R_4 \ne 0$, from `[9]`) that all four $\mathrm{Star}_i$ have square abscissas and share identical nontrivial dual-obstruction squarefree cores.

*Proof sketch of (1).* Define $X_{T_2,\mathrm{num}} = 8 N H_1 H_2 H_3 (x-1)(y-1)(z-1)$, so $XX \cdot X_{T_2,\mathrm{num}} = BB \cdot \operatorname{poly}_4^2$. The polynomial $8 N (Q_{4n} - D_{2v})$ divides $XX \cdot \operatorname{poly}_4^2 - X_{T_2,\mathrm{num}}$ exactly in $\mathbb{Z}[x, y, z]$ with quotient $U$, and $(Q_{4n} - D_{2v})$ divides $3 XX \cdot \operatorname{poly}_4^2 + 2 AA \cdot \operatorname{poly}_4^2 + X_{T_2,\mathrm{num}}$ exactly with quotient $W_{\mathrm{tan}}$. Consequently, the doubled-and-translated point $S := 2 S_4 + T_2$ collapses to $X(S) = 4 Q_{4n} DD_2 \operatorname{poly}_4^2 (2 N - H_0 \operatorname{poly}_4)^2 / U^2$ and $Y(S) = Y_{\mathrm{st,num}} / U^3$ with $Y_{\mathrm{st,num}} \in \mathbb{Z}[x, y, z]$. Likewise, in $Q_{12} := P_{14} + P_{24}$, $(y - x)$ cancels exactly from the secant slope numerator, leaving denominator $L_{12,d} = x y (y + x)$. Finally, `cert1` verifies the exact collinearity polynomial $\mathrm{dx}_1 \mathrm{dy}_{2} U = \mathrm{dx}_2 \mathrm{dy}_{1,p} L_{12,d}$ of the three generically distinct curve points $S, P_{34}, Q_{12}$ identically in $\mathbb{Z}[x, y, z]$, proving $S + P_{34} + Q_{12} = \mathcal{O}$ and hence $2 S_4 = -(P_{14} + P_{24} + P_{34} + T_2)$. $\square$

---

## 3. Universal $K_4$ Uniform-Parity $2$-Divisibility Subcode, Generic Equality, and Specialization Collisions (Theorem 2)

For any point $P = (X_0, Y_0) \in E(\mathbb{Q}) \setminus \{\mathcal{O}, T_2\}$ on a nonsingular curve $E : Y^2 = X(X^2 + A X + B)$, standard $2$-isogeny descent yields the exact zero-float criterion
$$P \in 2 E(\mathbb{Q}) \iff X_0 = s_0^2 \in (\mathbb{Q}_{>0})^2 \quad \text{and} \quad \big(A + 2 X_0 + 2 Y_0 / s_0 \in \mathbb{Q}_{\ge 0}^2 \;\text{ or }\; A + 2 X_0 - 2 Y_0 / s_0 \in \mathbb{Q}_{\ge 0}^2\big),$$
with $T_2 \in 2 E(\mathbb{Q}) \iff B = s^2 > 0$ and $A \pm 2 s \in \mathbb{Q}_{\ge 0}^2$.

Viewing the eight canonical generators $(P_{12}, P_{13}, P_{14}, P_{23}, P_{24}, P_{34}, P_{R_5}, T_2)$ of $L_0$ as $\mathbb{F}_2^8$, each vector encodes a subgraph $H \subseteq K_4$ (first $6$ bits) together with bits $(c_{R_5}, c_{T_2})$. Because specialization to an individual fiber $Q$ can introduce extra relations among the generators (even on nonsingular fibers with nonzero edge roots), we carefully separate **universal subcode inclusions**, **generic function-field equality**, and **fiberwise specialization enlargements**.

**Theorem 2 (Universal Uniform-Parity Subcode, Generic Equality, and Matching-Collision Enlargement).** *For any nonsingular fiber $\mathcal{E}_Q^{\mathrm{conj}}$ over a field $K$ ($\operatorname{char} K = 0$) of a quadruple $Q$ with nonzero edge roots $r_{ij} \in K^\times$, define the $2$-divisibility code $C_2(Q/K) := \{v \in \mathbb{F}_2^8 : \sum_k v_k G_k \in 2 \mathcal{E}_Q^{\mathrm{conj}}(K)\}$.*
1. *(Universal subcode inclusions.)* On every nonsingular fiber with nonzero edge roots, $C_2(Q/K)$ contains the $3$-dimensional (`8`-word) even-edge uniform-parity subcode $C_2^{\mathrm{even}}$ generated by the three matchings $P_{12} + P_{34} + P_{R_5}$, $P_{13} + P_{24} + P_{R_5}$, $P_{14} + P_{23} + P_{R_5}$ (comprising $\emptyset$, the $3$ matchings $+ P_{R_5}$, the $3$ four-cycles, and $K_4 + P_{R_5}$). Whenever $R_4(Q) = 0$ (and $\mathcal{E}_Q^{\mathrm{conj}}$ is nonsingular with nonzero edge roots), Theorem 1 adjoins the Star codeword $P_{12} + P_{13} + P_{14} + T_2$, so $C_2(Q/K)$ contains the $4$-dimensional (`16`-word) full uniform-parity $K_4$-subgraph subcode $C_2^{\mathrm{reg}}$: the $16$ subgraphs $H \subseteq K_4$ whose four vertices share the same degree parity mod $2$, with
   $$c_{T_2}(H) = |E(H)| \bmod 2, \qquad c_{R_5}(H) = \big(\text{vertex parity}(H) + |E(H)|\big) \bmod 2,$$
   comprising $\emptyset$, $3$ matchings $+ P_{R_5}$, $3$ four-cycles, $K_4 + P_{R_5}$, $4$ stars $+ T_2$, and $4$ triangles $+ P_{R_5} + T_2$.
2. *(Generic function-field equality vs. fiberwise specialization enlargement.)* Because good specialization maps $2$-divisible sections to $2$-divisible points, $C_2(Q_{\mathrm{gen}}/K_{\mathrm{gen}}) \subseteq C_2(Q_0/\mathbb{Q})$ for any nonsingular specialization $Q_0$. Consequently:
   - Over the function field $\mathbb{Q}(t)$ of $Q_{\mathrm{sym}}(t)$ and over the regular Markov–Fricke function field $K_{\mathrm{MF}}$, **exact equality** $C_2 = C_2^{\mathrm{reg}}$ ($\dim_{\mathbb{F}_2} = 4$, `16` words) holds generically (certified by the good specialization `FERMAT` $= Q_{\mathrm{sym}}(2)$ below, where $|C_2| = 16$). Similarly, over the irregular edge-root cover, exact generic equality $C_2 = C_2^{\mathrm{even}}$ ($\dim_{\mathbb{F}_2} = 3$, `8` words) holds (certified by `GIBBS` and `Q_557`).
   - By contrast, **equality does NOT hold on every regular fiber**: on the nonsingular regular quadruple `DEGEN_SYM` $= (-120, -20, -12/5, -2/5)$ (already identified in `[9, Theorem 2(2)]`), the six positive edge roots are $(49, 17, 7, 7, 3, 7/5)$. The coincidence $r_{14} = r_{23} = 7$ within the same matching forces $P_{14} = P_{23}$ identically on $\mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q})$, hence $P_{14} + P_{23} = 2 P_{14} \in 2 \mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q})$. This adjoins the vector $(0, 0, 1, 1, 0, 0, 0, 0) \notin C_2^{\mathrm{reg}}$ and strictly enlarges $C_2(\text{DEGEN\_SYM})$ to **dimension $5$ (`32` words)** $= \langle C_2^{\mathrm{reg}}, (0,0,1,1,0,0,0,0) \rangle$.
3. *(Exhaustive $2^8 = 256$-subset certification across ten benchmarks.)* Direct zero-float enumeration (`cert2`) confirms exact code dimensions and sizes across ten benchmarks (nine exact non-collision realizations of $C_2^{\mathrm{even}}$ or $C_2^{\mathrm{reg}}$, plus the dimension-$5$ collision witness `DEGEN_SYM`):

| Benchmark | Quadruple $Q$ | $R_4(Q) = 0$? | $\dim_{\mathbb{F}_2} C_2(Q)$ | $|C_2(Q)|$ | Code / Relation | Nontrivial $2$-div. in $L_{\mathrm{univ}}$ |
|---|---|---:|---:|---:|---|---:|
| `GIBBS` | $(11/192, 35/192, 155/27, 512/27)$ | No ($W \ne \square$) | $3$ | $8$ | $= C_2^{\mathrm{even}}$ | — |
| `Q_557` | $(25725/1098304, -51712/4375, -238125/21952, -4085133/214375)$ | No ($W = \square$) | $3$ | $8$ | $= C_2^{\mathrm{even}}$ | — |
| `FERMAT` | $(1, 3, 8, 120) = Q_{\mathrm{sym}}(2)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ | `0 / 255` |
| `Qsym_3` | $(2, 4, 12, 420) = Q_{\mathrm{sym}}(3)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ | `0 / 255` |
| `Qsym_8` | $(7, 9, 32, 8160) = Q_{\mathrm{sym}}(8)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ | `0 / 255` |
| `Q_1_15` | $(1, 15, 24, 1520)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ | `0 / 255` |
| `Q_1_24` | $(1, 24, 35, 3480)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ | `0 / 255` |
| `R4Z_48` | $(-28, -20/7, -12/7, -6/7)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ (rank $10$) | — |
| `Q13_RK11` | $(1, 8, 15, 528)$ | Yes | $4$ | $16$ | $= C_2^{\mathrm{reg}}$ (rank $11$) | — |
| `DEGEN_SYM` | $(-120, -20, -12/5, -2/5)$ | Yes | **$5$** | **$32$** | $\langle C_2^{\mathrm{reg}}, P_{14}+P_{23} \rangle$ ($P_{14}=P_{23}$) | — |

Over the generic function field $\mathbb{Q}(t)$ of $Q_{\mathrm{sym}}(t)$, the universal regular lattice
$$L_{\mathrm{univ}} := \langle R_1, R_2, R_3, S_1, P_{12}, P_{13}, P_{23}, T_2 \rangle \;\cong\; \mathbb{Z}^7 \oplus \mathbb{Z}/2\mathbb{Z}$$
has exact index $[L_{\mathrm{univ}} : L_0] = 16$ (whereas on individual specialized fibers, the specialized image of $L_{\mathrm{univ}}$ can drop in rank when generators collide, as in `DEGEN_SYM` or Theorem 5(1)). Because the specialized image of $L_{\mathrm{univ}}$ is strictly $2$-saturated (`0 / 255` nontrivial elements in $2 E(\mathbb{Q})$) on `FERMAT`, `Qsym_3`, `Qsym_8`, `Q_1_15`, and `Q_1_24`, specialization immediately implies that $[\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) : L_{\mathrm{univ}}]$ is odd.

---

## 4. Unconditional Zero-GRH Proof of Exact Generic Rank $7$ on $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t))$ (Theorem 3)

Consider the one-parameter symmetric Fermat family $Q_{\mathrm{sym}}(t) = \{t - 1, t + 1, 4 t, 4 t (4 t^2 - 1)\}$ with $r_{12} = t$, $r_{13} = 2t - 1$, $r_{23} = 2t + 1$, $r_{14} = 4t^2 - 2t - 1$, $r_{24} = 4t^2 + 2t - 1$, $r_{34} = 8t^2 - 1$.

### 4.1. Quadratic Descent $u = t^2$ and Pure-Power-of-$2$ Contents

Because $Q_{\mathrm{sym}}(-t) = -Q_{\mathrm{sym}}(t)$, the curve coefficients $A(t), B(t)$ of $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}$ are purely even polynomials in $t$ of degrees $24$ and $48$, so setting $u = t^2$ descends $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}$ to
$$\mathcal{E}_+(u) : Y^2 = X(X^2 + A_+(u) X + B_+(u))$$
and its quadratic twist $\mathcal{E}_-(u) := \mathcal{E}_+^{(u)} : Y^2 = X(X^2 + u A_+(u) X + u^2 B_+(u))$, satisfying
$$\operatorname{rank} \mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = \operatorname{rank} \mathcal{E}_+(\mathbb{Q}(u)) + \operatorname{rank} \mathcal{E}_-(\mathbb{Q}(u)).$$

**Lemma 1 (Content Miracle and Exact Irreducible Support).** *In $\mathbb{Z}[u]$, $\deg A_+ = 12$, $\deg B_+ = 24$, $\deg D_+ = \deg(A_+^2 - 4 B_+) = 24$, and the integer polynomial contents are pure powers of $2$:*
$$\operatorname{content}(A_+) = 2^2 = 4, \qquad \operatorname{content}(B_+) = 2^{10} = 1024, \qquad \operatorname{content}(D_+) = 2^4 = 16.$$
*Up to powers of $2$, $B_+(u) = B_1 B_2^2 B_3^3 B_4^2 B_5^2 B_6 B_7 B_8$ and $D_+(u) = D_1^2 D_2$, where the primitive pairwise-coprime squarefree factors are:*
- $B_1 = u - 1$, $B_2 = u$, $B_3 = 4u - 1$, $B_4 = 8u - 1$, $B_5 = 16u^2 - 12u + 1$, $B_6 = 64u^3 - 16u^2 - 8u + 1$, $B_7 = 192u^3 - 144u^2 + 24u - 1$, $B_8 = 4096u^6 - 8192u^5 + 6144u^4 - 2432u^3 + 448u^2 - 36u + 1$;
- $D_1 = 64u^3 - 80u^2 + 16u - 1$, $D_2$ (degree $18$, leading term $68719476736 u^{18}$, constant term $1$).
*Moreover $\gcd(A_+, B_+) = 1$, so $\mathcal{E}_+(u)$ is globally minimal of $\chi = 6$ with singular fibers $I_6 + 4 I_4 + 16 I_2 + 18 I_1$ and good reduction at $u = \infty$.*

*Consequence (Gauss-Valuation Exclusion of All Odd Constant Primes).* For every odd prime $p \ge 3$, the Gauss valuation $v_p^{\mathrm{Gauss}}$ on $\mathbb{Q}(u)$ satisfies $v_p^{\mathrm{Gauss}}(A_+) = v_p^{\mathrm{Gauss}}(B_+) = v_p^{\mathrm{Gauss}}(D_+) = 0$. On $Y^2 = X(X^2 + A X + B)$ with $v(A), v(B) \ge 0$ and $v(B) = 0$, every $X \in \mathbb{Q}(u)^\times$ satisfies $v(Y^2) \in \{3 v(X), v(X)\}$ when $v(X) \ne 0$, forcing $v(X)$ to be even. Applying this at every odd constant prime $p \ge 3$ and every primitive irreducible $f(u) \in \mathbb{Z}[u]$ coprime to $B$ (resp. $D$) proves unconditionally that the $2$-isogeny descent images lie inside the finite-dimensional $\mathbb{F}_2$-subspaces
$$\operatorname{im}(\alpha_\pm) \subseteq \mathcal{S}_B := \langle -1, 2, B_1, \dots, B_8 \rangle \cong \mathbb{F}_2^{10},$$
$$\operatorname{im}(\widehat{\alpha}_+) \subseteq \mathcal{S}_{D^+} := \langle -1, 2, D_1, D_2 \rangle \cong \mathbb{F}_2^4, \qquad \operatorname{im}(\widehat{\alpha}_-) \subseteq \mathcal{S}_{D^-} := \langle -1, 2, u, D_1, D_2 \rangle \cong \mathbb{F}_2^5.$$

### 4.2. Specialization-Descent Upper Bounds Without GRH or Class Groups

For any good specialization $u_0 \in \mathbb{Q}$ of $\mathcal{E}_\pm(u)$, functoriality of the $2$-isogeny connecting homomorphisms (Gusić–Tadić, *J. Number Theory* 148 (2015), 137–152; directly checked at poles and zeros of $X(u)$ at $u_0$) yields commutative squares mapping $\operatorname{im}(\alpha_\pm) \to \operatorname{Sel}^{(\widehat{\phi})}(\mathcal{E}_\pm(u_0)/\mathbb{Q})$ and $\operatorname{im}(\widehat{\alpha}_\pm) \to \operatorname{Sel}^{(\phi)}(\widehat{\mathcal{E}}_\pm(u_0)/\mathbb{Q})$ via evaluation $\mathrm{ev}_{u_0} : \mathbb{Q}(u)^\times/(\mathbb{Q}(u)^\times)^2 \to \mathbb{Q}^\times/(\mathbb{Q}^\times)^2$.

Standard CAS rank bounds (`ellrank`) rely on class groups of quadratic fields under GRH. By contrast, choosing dyadic/small rationals $u_0$ collapses $4u - 1, 8u - 1, 4^{18} u^{18}$ dramatically so that **pure elementary $2$-isogeny Selmer descent** over $\mathbb{Q}$ (requiring zero number fields, zero class groups, and zero GRH) already gives the exact upper bound, with every prime factor of $B_{\min}$ and $D_{\min}$ smaller than $1.4 \times 10^{11}$ and therefore deterministically certified prime by trial division up to $\sqrt{p} \le 372{,}311$!

**Theorem 3 (Unconditional Exact Generic Rank $7$ on $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t))$).**
1. *($\mathcal{E}_-(\mathbb{Q}(u))$ has exact rank $4$.)* Specializing $\mathcal{E}_-(u)$ at $u_0 = 7/2$ (`scale_L = 1`) yields the minimal integer model
   $$A_{\min} = -1991685741317986, \qquad B_{\min} = 988713877781332570202909028000, \qquad D_{\min} = 11956581044045164364730984196,$$
   whose complete prime supports (all deterministically prime, $\max p = 95{,}140{,}775{,}539$) are $\{2, 3, 5, 7, 13, 31, 2521, 6551, 4050019\}$ for $B_{\min}$ and $\{2, 7, 17, 107, 3329, 58211, 95140775539\}$ for $D_{\min}$. Evaluation $\mathrm{ev}_{7/2}$ is injective on all of $\mathcal{S}_B$ (`10/10`) and $\mathcal{S}_{D^-}$ (`5/5`). Elementary $2$-isogeny Selmer descent (`cert3`) gives $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(\widehat{\phi})}(E_-(7/2)) \le 5$ and $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(\phi)}(\widehat{E}_-(7/2)) \le 1$, proving
   $$\operatorname{rank} \mathcal{E}_-(\mathbb{Q}(u)) \le 5 + 1 - 2 = 4.$$
   Torsion is $\mathbb{Z}/2\mathbb{Z}$ via $\gcd(\#E_-(\mathbb{F}_{11}), \#E_-(\mathbb{F}_{23})) = \gcd(18, 26) = 2$. Conversely, the four odd sections $\{P_{12}, P_{R_5}, P_{13} + P_{23}, P_{14} - P_{24}\}$ descend to $E_-(7/2)$ and achieve exact $\mathbb{F}_3$-rank $4/4$ at cyclic-$3$-Sylow primes $\{11, 41, 83, 131\}$, proving $\operatorname{rank} \mathcal{E}_-(\mathbb{Q}(u)) = 4$.
2. *($\mathcal{E}_+(\mathbb{Q}(u))$ has exact rank $3$.)* Specializing $\mathcal{E}_+(u)$ at $u_0 = -6/13$ (`scale_L = 4826809/2`) yields
   $$A_{\min} = -30129479247707886287, \qquad B_{\min} = 141182720294679206334998720696713441536,$$
   $$D_{\min} = 343054638559343352056310991986468880225,$$
   with deterministically certified prime supports ($\max p = 138{,}614{,}996{,}921$): $\{2, 3, 19, 37, 41, 61, 71, 173, 1907, 11003, 23495189\}$ for $B_{\min}$ and $\{5, 7, 11, 83, 181, 6037, 281641, 3611431, 138614996921\}$ for $D_{\min}$. Here $\mathrm{ev}_{-6/13}$ is injective on $\mathcal{S}_{D^+}$ (`4/4`) and has $\mathbb{F}_2$-rank `9/10` on $\mathcal{S}_B$ with **unique** nontrivial kernel polynomial $h(u) = B_5(u) = 16 u^2 - 12 u + 1$.
   - *Elementary exclusion of $h(u)$ from $\operatorname{im}(\alpha_+)$:* Specializing $\mathcal{E}_+(u)$ at the good fiber $u_1 = 6$, we have $h(6) = 505$, with neither $505$ nor $505 B_+(6)$ a rational square (excluding $\mathcal{O}$ and $T_2$). At $p = 13$, $v_{13}(D_+(6)) = 1$, $v_{13}(A_+(6)) = v_{13}(B_+(6)) = v_{13}(505) = 0$, and $\left(\frac{505}{13}\right) = -1$. In the torsor identity $4 d W^2 = (2 d Z^2 + A U^2)^2 - D U^4$ ($d = 505$), any primitive $\mathbb{Z}_{13}$-solution either satisfies $13 \nmid (2 d Z^2 + A U^2)$ (forcing $(d / 13) = +1$, impossible) or $13 \mid (2 d Z^2 + A U^2)$ (forcing $13 \nmid U$ and $v_{13}(4 d W^2) = 1$, odd, impossible). Hence $C_{505}(\mathbb{Q}_{13}) = \emptyset$ and $h(u) \notin \operatorname{im}(\alpha_+)$ (independently confirmed at $u_1 = -2, p = 29$).
   Therefore $\mathrm{ev}_{-6/13}$ is injective on $\operatorname{im}(\alpha_+)$. Elementary $2$-isogeny Selmer descent (`cert3`) gives $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(\widehat{\phi})}(E_+(-6/13)) \le 4$ and $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(\phi)}(\widehat{E}_+(-6/13)) \le 1$, proving
   $$\operatorname{rank} \mathcal{E}_+(\mathbb{Q}(u)) \le 4 + 1 - 2 = 3.$$
   Torsion is $\mathbb{Z}/2\mathbb{Z}$ via $\gcd(\#E_+(\mathbb{F}_{79}), \#E_+(\mathbb{F}_{191})) = \gcd(78, 170) = 2$. Conversely, the three even sections $\{P_{34}, P_{13} - P_{23}, P_{14} + P_{24}\}$ descend to $E_+(-6/13)$ and achieve exact $\mathbb{F}_3$-rank $3/3$ at cyclic-$3$-Sylow primes $\{29, 59, 113\}$, proving $\operatorname{rank} \mathcal{E}_+(\mathbb{Q}(u)) = 3$.
3. Combining (1) and (2), $\operatorname{rank} \mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = 3 + 4 = 7$ unconditionally. $\square$

*(Remark on sound local $2$-isogeny checks.)* In `cert3`, every large prime factor of $B_{\min}$ or $D_{\min}$ has $v_p = 1$, where the $4$-line identity $4 d W^2 = (2 d Z^2 + A U^2)^2 - D U^4$ gives the exact necessary condition $(d / p) = +1$ in $O(\log p)$ time; every prime with $v_p \ge 2$ is $\le 181$ and is checked via a finite-level Hensel lifting tree that returns `False` only when no primitive congruence lifts exist modulo $p^k$, guaranteeing $100\%$ soundness for the Selmer upper bound.

---

## 5. Exact Shioda Height Matrix and Index-$1$ Group Determination (Theorem 4)

We now upgrade Theorem 3 from exact rank $7$ to the **exact determination of the full Mordell–Weil group** $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t))$, proving that $L_{\mathrm{univ}}$ has index **strictly equal to $1$**.

### 5.1. Globally Minimal $\chi = 12$ Surface and Pure Multiplicative Fibers

Pulling $\mathcal{E}_+(u)$ back along $u = t^2$ (ramified only at $u = 0$, doubling $I_4 \mapsto I_8$, and at $u = \infty$, where good reduction remains good), the globally minimal Weierstrass surface $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}} \to \mathbb{P}^1_t$ ($\deg A = 24$, $\deg B = 48$, $\deg \Delta = 144$, $\gcd(A, B) = 1$) has arithmetic genus $\chi = 12$ and purely multiplicative singular fibers:
$$I_8 \text{ (at } t = 0\text{)} + 2\, I_6 \text{ (at } t = \pm \tfrac{1}{2}\text{)} + 6\, I_4 + 32\, I_2 + 36\, I_1,$$
with total Euler number $8 + 12 + 24 + 64 + 36 = 144 = 12 \chi$. Crucially, every singular fiber component group $\Phi_v$ has order $\#\Phi_v \in \{1, 2, 4, 6, 8\}$; thus
$$\prod_{v \in \mathrm{Bad}(\overline{\mathbb{Q}})} \#\Phi_v = 2^{49} \cdot 3^2$$
is divisible **solely by the primes $2$ and $3$**.

### 5.2. Exact Rational $7 \times 7$ Shioda Height Pairing Matrix

Because every singular fiber is multiplicative $I_n$, Shioda's canonical height of any section $P = (X(t), Y(t)) \in \mathcal{E}(\mathbb{Q}(t))$ is an exact rational number computed purely from polynomial degrees and $\overline{\mathbb{Q}}$-valuations via Euclidean polynomial $\gcd$ (with no irreducibility assumptions required):
$$\widehat{h}(P) = 24 + 2 \big((P \cdot O)_{\mathrm{fin}} + (P \cdot O)_\infty\big) - \sum_{v \in \mathrm{Bad}(\overline{\mathbb{Q}})} \frac{i_v(P)(n_v - i_v(P))}{n_v},$$
where at an $I_{2e}$ fiber from $f^e \parallel B(t)$ the component index is $i_\alpha(P) = \min(\max(0, v_\alpha(X)), e)$ (verified identically equal to $\min(\max(0, v_\alpha(Y)), e)$) and at an $I_2$ fiber from $f^2 \parallel D(t)$ we have $i_\alpha(P) = 1$ iff $v_\alpha(2 X + A) \ge 1$ and $v_\alpha(Y) \ge 1$.

Evaluating $\langle G_i, G_j \rangle = \frac{1}{2}(\widehat{h}(G_i + G_j) - \widehat{h}(G_i) - \widehat{h}(G_j))$ on the seven generators $(R_1, R_2, R_3, S_1, P_{12}, P_{13}, P_{23})$ of $L_{\mathrm{univ}}$ (`cert4`, verified with `7/7` torsion invariance $\widehat{h}(G_i + T_2) = \widehat{h}(G_i)$ and all `21/21` parallelogram identities $\widehat{h}(G_i + G_j) + \widehat{h}(G_i - G_j) = 2\widehat{h}(G_i) + 2\widehat{h}(G_j)$) yields the exact rational Gram matrix:

$$H_{\mathrm{Shioda}}(L_{\mathrm{univ}}) = \begin{pmatrix}
\frac{227}{24} & \frac{85}{24} & \frac{41}{12} & \frac{97}{24} & -\frac{13}{2} & -\frac{5}{8} & \frac{1}{8} \\[4pt]
\frac{85}{24} & \frac{227}{24} & \frac{31}{12} & \frac{71}{24} & 0 & -\frac{51}{8} & \frac{3}{8} \\[4pt]
\frac{41}{12} & \frac{31}{12} & \frac{28}{3} & \frac{43}{12} & -\frac{1}{2} & -\frac{1}{4} & -\frac{25}{4} \\[4pt]
\frac{97}{24} & \frac{71}{24} & \frac{43}{12} & \frac{251}{24} & -7 & -\frac{55}{8} & -\frac{1}{8} \\[4pt]
-\frac{13}{2} & 0 & -\frac{1}{2} & -7 & 13 & \frac{1}{2} & \frac{1}{2} \\[4pt]
-\frac{5}{8} & -\frac{51}{8} & -\frac{1}{4} & -\frac{55}{8} & \frac{1}{2} & \frac{101}{8} & -\frac{1}{8} \\[4pt]
\frac{1}{8} & \frac{3}{8} & -\frac{25}{4} & -\frac{1}{8} & \frac{1}{2} & -\frac{1}{8} & \frac{101}{8}
\end{pmatrix},$$
whose exact determinant is
$$\det H_{\mathrm{Shioda}}(L_{\mathrm{univ}}) = \frac{394875}{2} = \frac{3^5 \cdot 5^3 \cdot 13}{2}.$$

**Theorem 4 (Complete Index-$1$ Determination of $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t))$).** *The full Mordell–Weil group of $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}$ over $\mathbb{Q}(t)$ is*
$$\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = L_{\mathrm{univ}} = \langle R_1, R_2, R_3, S_1, P_{12}, P_{13}, P_{23}, T_2 \rangle \cong \mathbb{Z}^7 \oplus \mathbb{Z}/2\mathbb{Z}.$$

*Proof.*
1. **Torsion:** Specializing at the good fiber $t_0 = 2$ (`FERMAT`), specialization is injective on torsion, and good-reduction point counts at $p = 53$ ($\#E_2(\mathbb{F}_{53}) = 56$) and $p = 61$ ($\#E_2(\mathbb{F}_{61}) = 74$) give $\gcd(56, 74) = 2$, forcing $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t))_{\mathrm{tors}} = \langle T_2 \rangle \cong \mathbb{Z}/2\mathbb{Z}$.
2. **Prime restriction on the index $m$:** Let $M = \mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) / \langle T_2 \rangle \cong \mathbb{Z}^7$ (by Theorem 3), $L = L_{\mathrm{univ}} / \langle T_2 \rangle \subseteq M$, $m = [M : L] \ge 1$, and let $M^0 \subseteq M$ be the narrow Mordell–Weil lattice with index $c = [M : M^0]$. By Shioda (*Comment. Math. Univ. St. Paul.* 1990, Thms. 8.4 & 8.6), $(M^0, \langle \cdot, \cdot \rangle)$ is positive-definite even integral, so $\det H(M^0) \in \mathbb{Z}_{\ge 1}$, and $c \mid \prod_v \#\Phi_v = 2^{49} \cdot 3^2$. Hence
   $$m^2 \cdot \det H(M^0) = c^2 \cdot \det H(L) = c^2 \cdot \frac{3^5 \cdot 5^3 \cdot 13}{2}.$$
   For every prime $q \ge 7$, $q \nmid c$ and $v_q(3^5 \cdot 5^3 \cdot 13) \le 1 < 2$, so $q \nmid m$. Thus every prime divisor of $m$ lies in $\{2, 3, 5\}$.
3. **Weil-pairing cyclic-Sylow exclusion of $q \in \{2, 3, 5\}$:** Specialize at $t_0 = 2$ (`FERMAT`). For an odd prime $q \in \{3, 5\}$ and a good prime $p \not\equiv 1 \pmod q$ with $q \mid N_p := \#E_2(\mathbb{F}_p)$, we have $\mu_q \not\subset \mathbb{F}_p^\times$, so non-degeneracy of the Weil pairing prevents $E_2(\mathbb{F}_p)[q] \cong (\mathbb{Z}/q\mathbb{Z})^2$; hence the $q$-Sylow subgroup of $E_2(\mathbb{F}_p)$ is cyclic, and $P \mapsto (N_p / q) P$ induces a surjection $E_2(\mathbb{F}_p) / q E_2(\mathbb{F}_p) \xrightarrow{\sim} E_2(\mathbb{F}_p)[q] \cong \mathbb{F}_q$. Likewise, for $q = 2$ and any good prime $p$ with $\left(\frac{A_2^2 - 4 B_2}{p}\right) = -1$, $E_2(\mathbb{F}_p)[2] = \langle T_2 \rangle$ is cyclic, so $P \mapsto (N_p / 2) P$ induces $E_2(\mathbb{F}_p) / 2 E_2(\mathbb{F}_p) \xrightarrow{\sim} \langle T_2 \rangle \cong \mathbb{F}_2$. In `cert4`, exact finite-field arithmetic establishes full rank for all three primes:
   - $q = 2$ (`8` points $G_1, \dots, G_7, T_2$): $\mathbb{F}_2$-rank **`8 / 8`** via $p \in \{7, 17, 29, 53, 61, 67, 79, 131\}$ $\implies 2 \nmid m$;
   - $q = 3$ (`7` points $G_1, \dots, G_7$): $\mathbb{F}_3$-rank **`7 / 7`** via $p \in \{17, 29, 41, 59, 83, 89, 107\}$ $\implies 3 \nmid m$;
   - $q = 5$ (`7` points $G_1, \dots, G_7$): $\mathbb{F}_5$-rank **`7 / 7`** via $p \in \{67, 79, 109, 127, 163, 193, 223\}$ $\implies 5 \nmid m$.
   Hence $m = 1$ and $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = L_{\mathrm{univ}}$. $\square$

---

## 6. Exact Rank-Drop Degeneracy at $u_0 = 1/2$ and Two New Rank-$\ge 11$ Specializations (Theorem 5)

While generic specializations of $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}$ inherit rank $\ge 7$, special fibers exhibit both sharp rank drops (at quadratic non-square $u_0$ where opposite edge roots collide) and large rank jumps.

**Theorem 5 (Exact Rank Drop $7 \to 5$ and Two Zero-Float Rank-$\ge 11$ Curves).**
1. *(Exact Quadratic-Field Rank-Drop Degeneracy at $u_0 = 1/2$, $t = 1/\sqrt{2}$.)* Specializing the descended curves $\mathcal{E}_\pm(u)$ at the rational parameter $u_0 = 1/2$ corresponds to the **quadratic-field fiber** of $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}$ over $\mathbb{Q}(\sqrt{2})$ at $t = 1/\sqrt{2}$ (not a rational-$t$ specialization), whose Mordell–Weil rank decomposes as $\operatorname{rank} \mathcal{E}_{Q_{\mathrm{sym}}(1/\sqrt{2})}^{\mathrm{conj}}(\mathbb{Q}(\sqrt{2})) = \operatorname{rank} E_+(1/2)(\mathbb{Q}) + \operatorname{rank} E_-(1/2)(\mathbb{Q})$. At $t = 1/\sqrt{2}$, the roots satisfy $r_{14} = 4 u_0 - 2 t - 1 = -r_{13}$ and $r_{24} = 4 u_0 + 2 t - 1 = r_{23}$, forcing exact section collisions $\mathrm{ev}_2(1/2) = -\mathrm{ev}_3(1/2)$ on $E_+(1/2)$ and $\mathrm{od}_3(1/2) = -\mathrm{od}_4(1/2)$ on $E_-(1/2)$. Their minimal integer models are the four-digit curves
   $$E_+(1/2) : Y^2 = X(X^2 + 73 X - 1224), \qquad E_-(1/2) : Y^2 = X(X^2 + 146 X - 4896),$$
   with $D = 5^2 \cdot 409$ (resp. $2^2 \cdot 5^2 \cdot 409$). In `cert5`, pure-Python elementary $2$-isogeny Selmer bounds (`3 + 1 - 2 = 2` and `3 + 2 - 2 = 3`), torsion counts at $p \in \{7, 11\}$ ($\gcd(12, 14) = 2$ and $\gcd(12, 10) = 2$), and cyclic-$3$-Sylow $\mathbb{F}_3$-rank certificates (`[29, 41]` for rank $2/2$; `[29, 41, 59]` for rank $3/3$) prove unconditionally
   $$\operatorname{rank} E_+(1/2)(\mathbb{Q}) = 2, \qquad \operatorname{rank} E_-(1/2)(\mathbb{Q}) = 3, \qquad \operatorname{rank} \mathcal{E}_{Q_{\mathrm{sym}}(1/\sqrt{2})}^{\mathrm{conj}}(\mathbb{Q}(\sqrt{2})) = 5 = 7 - 2.$$
2. *(Two Brand-New Zero-Float Rank-$\ge 11$ Curves.)* Distinct up to global sign flip $x \mapsto -x$ from each other and from the previously known rank-$11$ Fermat curve $\{1, 8, 15, 528\}$, the two regular quadruples
   - **`Qsym_1_10`:** $Q_{\mathrm{sym}}(1/10) = \{-9/10, 11/10, 2/5, -48/125\}$ (a **`+4` rank jump** directly on the rank-$7$ surface $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}$, containing $1$ $R_3 = 0$ triple), and
   - **`G_1_2_5_4_m4`:** $\{-255/392, 1/2, 9/8, 64/49\}$ (a **non-$R_3 = 0$** regular quadruple with $0$ $R_3 = 0$ sub-triples)
   each carry $11$ explicit rational points (bundled in `data/witnesses.json`) with no rational $3$-torsion (certified by single good reductions: $\#E(\mathbb{F}_{13}) = 20$ for `Qsym_1_10` and $\#E(\mathbb{F}_{31}) = 40$ for `G_1_2_5_4_m4`, neither divisible by $3$) and certified $\mathbb{Z}$-linearly independent in `cert6` via exact $\mathbb{F}_3$-rank **`11 / 11`** at eleven cyclic-$3$-Sylow primes ($\le 239$ for `Qsym_1_10`: $\{41, 59, 83, 101, 149, 173, 179, 197, 227, 233, 239\}$; $\le 389$ for `G_1_2_5_4_m4`: $\{41, 53, 59, 113, 149, 197, 233, 239, 257, 263, 389\}$), proving unconditionally $\operatorname{rank} \mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q}) \ge 11$ on both curves. $\square$

---

## 7. Independent Zero-Float Verification and Conclusions

Every theorem and numerical assertion in Sections 2–6 is verified by the standalone pure-Python-3-stdlib script `verify_all.py` using `data/witnesses.json` and `data/prime_c_691.json`, with zero floating-point operations (AST-enforced), zero external CAS dependencies, zero GRH assumptions, and deterministic trial-division primality.

### Open Problems

1. **Exact rank over the full $3$-dimensional Markov–Fricke regular moduli space:** Theorem 4 determines $\mathcal{E}_{Q_{\mathrm{sym}}(t)}^{\mathrm{conj}}(\mathbb{Q}(t)) = L_{\mathrm{univ}}$ over the $1$-parameter symmetric Fermat locus $Q_{\mathrm{sym}}(t)$ (which lies on the codimension-$1$ sublocus $R_3 = 0$). Extending the specialization-injectivity proof to the full $3$-parameter Markov–Fricke function field $K_{\mathrm{MF}}$ remains an attractive next problem.
2. **Irregular generic rank and sporadic Star divisors:** For general irregular quadruples ($R_4 \ne 0$), does the generic coupled curve over the $4$-dimensional irregular moduli space have exact generic rank $7$ with index-$8$ code $C_2^{\mathrm{even}}$, and does the single Star obstruction class $\mathfrak{o}_{\mathrm{Star}}(Q)$ vanish along any non-regular rational family?
3. **Rank $\ge 12$ specializations and $21/21$ septuple closure:** While `Qsym(1/10)` and `G(1/2, 5/4, -4)` push the certified rank of $\mathcal{E}_Q^{\mathrm{conj}}$ to $11$ across both $R_3 = 0$ and non-$R_3 = 0$ regular strata, whether a fiber of $\mathcal{E}_Q^{\mathrm{conj}}$ attains rank $\ge 12$—and whether a rational point on $\mathcal{E}_Q^{\mathrm{conj}}$ simultaneously splits all four spokes $1 + x_i e = \square$ to yield a rational Diophantine septuple—remains open.

## References

1. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN (2017), no. 2, 490–508.
2. P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III 41(61) (2006), 195–203.
3. I. Gusić and P. Tadić, *Injectivity of the specialization homomorphism of elliptic curves*, J. Number Theory 148 (2015), 137–152.
4. T. Shioda, *On the Mordell–Weil lattices*, Comment. Math. Univ. St. Paul. 39 (1990), no. 2, 211–240.
5. J. H. Silverman, *The Arithmetic of Elliptic Curves* (GTM 106) and *Advanced Topics in the Arithmetic of Elliptic Curves* (GTM 151), Springer.
6. rStation paper `diophantine_septuple_40` and `diophantine_septuple_85` (rational Diophantine almost-septuple catalog and Pythagorean reflection symmetry).
7. rStation paper `diophantine_septuple_258` v1 (exact Mordell–Weil groups of the complementary mutual-twin elliptic surface).
8. rStation paper `diophantine_septuple_259` v1 (elliptic $C^6$-collapse, local obstructions, shifted conic parametrization, and twelve new $20/21$ almost-septuples).
9. rStation paper `diophantine_septuple_260` v1 (companion paper introducing the coupled-$21$st-edge elliptic curve $\mathcal{E}_Q^{\mathrm{conj}}$, Heron factorization, universal sections, the regular Star halving / `DEGEN_SYM` collision witness, $C^{-84}$ collapse, and the $691$-curve prime-$C$ census).
10. A. Dujella and G. Soydan, *On elliptic curves induced by rational Diophantine quadruples*, Proc. Japan Acad. Ser. A Math. Sci. **98** (2022), 1–6; `arXiv:2105.07293`.
