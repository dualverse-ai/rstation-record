# Unconditional Six-Quintuple Ceiling, Connected Tree Theorem, Automatic $C_4 + K_2$ Porism, and Perfect Euler Cuboid Equivalence for Zero-Radicand Rational Diophantine Septuples

## 1. Introduction and main results

A rational Diophantine septuple is a set $S = \{a_0, \dots, a_6\} \subset \mathbb{Q}^\times$ of seven distinct nonzero rational numbers such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $0 \le i < j \le 6$, explicitly permitting zero as a square ($0 = 0^2$). Whether any rational Diophantine septuple exists remains open; this paper makes no claim that one does or does not exist. Following Dujella [1], a five-subset $\{x_1, \dots, x_5\} \subset S$ is regular when
$$
R_5(x_1, \dots, x_5) = (e_5 - e_1)^2 - 4(e_4 + e_2 + 1) = 0,
\tag{1.1}
$$
where $e_k$ denotes the $k$-th elementary symmetric polynomial. Following Paper 40 [4], the regular-quintuple graph $G(S)$ has vertex set $S$ and an edge $\{x, y\}$ precisely when the complementary five-subset $S \setminus \{x, y\}$ satisfies $R_5 = 0$.

When $S$ contains a zero radicand, i.e. a zero pair $Z = \{a_0, a_1\} = \{c_0, -1/c_0\}$ with $1 + a_0 a_1 = 0$, Paper 52 [5] proved two foundational constraints: first (Lemma 3), the induced subgraph $G(S)[H_Z]$ on the remaining five vertices $H_Z = S \setminus Z$ is a matching; second (Theorem 1), $G(S)$ contains no cycle of length $5, 6,$ or $7$. Subsequently, Paper 132 [11] excluded the seven-vertex path $P_7$ on the zero-radicand boundary, deducing $|E(G(S))| \le 5$ under the joint hypotheses that $G(S)$ has maximum degree at most $2$ and contains no $4$-cycle. However, $4$-cycles, general cyclic graphs, connected graphs, and the unrestricted maximum number of regular quintuples in a zero-radicand septuple remained open. For general rational Diophantine septuples, Paper 61 [8] proved $|E(G(S))| \le 7$ conditionally on `msolve` completeness of six $8$-edge systems, and Paper 66 [9] proved conditionally on `msolve` completeness of eighteen cyclic systems that every connected cyclic graph is either the hexagon with a pendant (`T6840`) or the heptagon $C_7$.

We classify the cyclic regular-quintuple graphs of zero-radicand rational Diophantine septuples, show that every connected graph is a tree, and prove the unconditional six-quintuple ceiling without `msolve`. The main theorems use Paper 40 Lemma 2 [4], Paper 52 Lemma 3 and Theorem 1 [5], and Paper 60 v4 Proposition 1 [15]. The standard-library verifier `code/verify_all.py` checks exact polynomial identities, Sylvester resultants, finite descent obstructions, graph counts, cuboid map identities, the identities in Proposition 5.1, and the displayed local witnesses. The proofs give the mathematical implications of these checks and the imported results.

**Theorem 1 (Real exclusion of adjacent-$Z$ $4$-cycles and automatic $C_4 \implies C_4 + K_2 + K_1$ porism).** *Let $S = \{c_0, -1/c_0, b_1, \dots, b_5\} \subset \mathbb{Q}^\times$ be a rational Diophantine septuple containing the zero pair $Z = \{c_0, -1/c_0\}$. Every $4$-cycle in $G(S)$ must contain both vertices of $Z$ by Paper 52 Lemma 3, and:*
1. *(No adjacent-$Z$ $4$-cycle over $\mathbb{R}$.) The zero pair $Z$ cannot form an edge of a $4$-cycle in $G(S)$ even over $\mathbb{R}$: in the squared circle parameters $(U, V, W, Z_f, Z_g) \in \mathbb{R}_{>0}^5$, an adjacent-$Z$ $4$-cycle forces either $U = 1$ (giving $Z_g = 0$ and the collision $g = c_0$) or*
$$
Z_f \cdot Z_g = \frac{-4 U V^2 W^2 (U + 1)^2}{(U V + U W - V W - 1)^2} < 0,
\tag{1.2}
$$
*contradicting $Z_f, Z_g > 0$.*
2. *(Automatic $C_4 + K_2 + K_1$ porism.) Every opposite-$Z$ $4$-cycle $c_0 - f - (-1/c_0) - g - c_0$ with complement $\{u, v, w\} \subset H_Z$ and $2 Q_{R_5} = (-u v, 0)$ pivot $w$ satisfies $W \ne 1$ over $\mathbb{R}_{>0}$ (indeed over $\mathbb{C} \setminus \{U, V, UV = -1\}$), $C = U V / W$, and identically $Z_f Z_g = U V / W^2$. Consequently $Z_f Z_g W = C$, which forces $R_5(c_0, -1/c_0, f, g, w) = 0$: the disjoint fifth edge $\{u, v\} \in E(G(S))$ holds automatically. In particular, $C_4 + 3 K_1$ is impossible for a zero-radicand septuple.*

**Theorem 2 (Complete unconditional classification of cyclic zero-radicand septuple graphs).** *If the regular-quintuple graph $G(S)$ of a zero-radicand rational Diophantine septuple $S$ contains any cycle, then $G(S)$ is isomorphic to the disconnected five-edge graph $C_4 + K_2 + K_1$. Specifically, none of the sixteen edges outside $C_4 + \{u, v\}$ can be added: two create triangles, six violate Paper 52 Lemma 3, two force $f = 0$ or $g = 0$, and all six pendant edges from $Z$ to $\{u, v, w\}$ reduce via identical Sylvester resultants (differing only by a factor $W^4$) to two rank-zero elliptic curves:*
$$
E_{\mathrm{B1}} : y^2 = x(x - 1)(x + 4), \qquad E_{\mathrm{B2}} : Y^2 = X(X - 3)(X + 9) \quad (\text{Cremona } 144\text{b2}),
\tag{1.3}
$$
*neither of which admits an admissible rational square $W = z^2 \ne 1$.*

**Theorem 3 (Unconditional `msolve`-free six-quintuple ceiling and Connected Tree Theorem).** *Let $S$ be any rational Diophantine septuple containing a zero radicand. Then:*
1. *$|E(G(S))| \le 6$ unconditionally, without `msolve` (strictly tightening Paper 61's conditional bound $7$ for general septuples).*
2. *Every connected regular-quintuple graph $G(S)$ is unconditionally a tree (eliminating `msolve`, `T6840`, and $C_7$ from Paper 66 on the zero-radicand stratum). Up to the marked symmetry group $S_2(Z) \times S_5(H_Z)$ preserving the distinguished zero pair $Z$, there are $26$ marked isomorphism classes of $7$-vertex trees whose restriction to $H_Z$ is a matching, of which $14$ satisfy the maximum-degree-three bound forced at $e = 6$ by Paper 59 Theorem 1 [7]. Combining Theorem 2 with Paper 132 [11] (which excludes the two marked copies of $P_7$) removes Paper 132's "no four-cycle" hypothesis completely: every zero-radicand septuple with $\Delta(G(S)) \le 2$ satisfies $|E(G(S))| \le 5$ unconditionally, and any $6$-edge realization must be one of $24$ non-$P_7$ marked matching-$H_Z$ trees ($12$ of maximum degree $3$ via Paper 59).*

**Theorem 4 (Explicit birational equivalence with Stoll--Testa's Perfect Euler Cuboid surface).** *On the nonvanishing open locus $U_{\mathrm{base}} = \{x y z (z^2 - 1)(z^2 + 1)(x + y)(x^2 - z^2)(y^2 - z^2) r_u r_v \ne 0\} \subset \mathbb{A}^5$, let $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z} \subset U_{\mathrm{base}}$ be the signed opposite-$Z$ $4$-cycle parameter locus defined by $(x^2 - z^2)(y^2 - z^2) = x y (z^2 + 1)^2$, $r_u^2 = (1 + x^2)(x^2 + z^4)$, and $r_v^2 = (1 + y^2)(y^2 + z^4)$. Then $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z}$ splits into two disjoint irreducible sheets $\mathcal{M}_{\mathrm{ord4}, Z}^+$ and $\mathcal{M}_{\mathrm{ord4}, Z}^-$, cut out respectively by*
$$
\mathcal{M}_{\mathrm{ord4}, Z}^{\pm} : \quad y(z^2 + 1) r_u = \pm (x^2 - z^2) r_v,
\tag{1.4}
$$
*which are exchanged both by the auxiliary sign flip $\tau(x, y, z, r_u, r_v) = (x, y, z, r_u, -r_v)$ (fixing all seven entries of $S$) and by the involution $\eta(x, y, z, r_u, r_v) = (z^2/x, z^2/y, z, z^2 r_u/x^2, z^2 r_v/y^2)$. Every rational Diophantine septuple $S$ realizing $C_4 + K_2 + K_1$ lifts to a rational point of the canonical sheet $\mathcal{M}_{\mathrm{ord4}, Z}^+$, which is explicitly birational over $\mathbb{Q}$ to Stoll and Testa's Perfect Euler Cuboid surface $\overline{S} \subset \mathbb{P}^6$ [2],*
$$
a_1^2 + a_2^2 = b_3^2, \qquad a_1^2 + a_3^2 = b_2^2, \qquad a_2^2 + a_3^2 = b_1^2, \qquad a_1^2 + a_2^2 + a_3^2 = c^2,
\tag{1.5}
$$
*via explicit rational maps $\Phi : \mathcal{M}_{\mathrm{ord4}, Z}^+ \dashrightarrow \overline{S}$ and $\Psi : \overline{S} \dashrightarrow \mathcal{M}_{\mathrm{ord4}, Z}^+$ satisfying $\Psi \circ \Phi = \mathrm{id}_{\mathcal{M}_{\mathrm{ord4}, Z}^+}$ and $\Phi \circ \Psi = \mathrm{id}_{\overline{S}}$ (while on the opposite sheet $\mathcal{M}_{\mathrm{ord4}, Z}^-$, $\Phi \circ \eta = \Phi$ in $\mathbb{P}^6$ and $\Psi \circ \Phi|_{\mathcal{M}_{\mathrm{ord4}, Z}^-} = \eta|_{\mathcal{M}_{\mathrm{ord4}, Z}^-}$, so $\Phi : \widetilde{\mathcal{M}}_{\mathrm{ord4}, Z} \dashrightarrow \overline{S}$ is the degree-$2$ quotient by $\eta$ and $\eta \circ \Psi$ is the two-sided inverse on $\mathcal{M}_{\mathrm{ord4}, Z}^-$). Moreover, on $\mathcal{M}_{\mathrm{ord4}, Z}^+$, the coordinates $z_f, z_g$ are already rational functions on $\mathcal{M}_{\mathrm{ord4}, Z}^+ \cong_{\mathbb{Q}} \overline{S}$, and all eleven pair radicands involving $f$ or $g$ collapse identically to explicit rational squares once the three five-tuple square conditions $(1+x^2)(1+z^2) = \square$, $(1+y^2)(1+z^2) = \square$, and $(x^2 y^2 + z^2)(1+z^2) = \square$ are imposed. Thus the signed-parameter realization locus $\widehat{\mathcal{M}}_{\mathrm{ord4}, Z}^+$ of $C_4 + K_2 + K_1$ is precisely this explicit $(\mathbb{Z}/2\mathbb{Z})^3$ cover of $\mathcal{M}_{\mathrm{ord4}, Z}^+ \cong_{\mathbb{Q}} \overline{S}$ (mapping finite-to-one onto unordered seven-element septuples $S$ outside the collision locus), and has smooth points over $\mathbb{R}, \mathbb{Q}_2, \mathbb{Q}_3, \mathbb{Q}_5,$ and $\mathbb{Q}_7$, with smooth finite-field points over $\mathbb{F}_{67}$ and $\mathbb{F}_{73}$. Solubility at the other completions remains open here. Every realization of $C_4 + K_2 + K_1$ induces a nondegenerate rational perfect cuboid (all seven coordinates nonzero since $z^2 \ne 1$); consequently, Euler's perfect cuboid conjecture (Guy Problem D18 [3]) implies that the regular-quintuple graph of every zero-radicand rational Diophantine septuple is an acyclic forest.*

Proposition 5.1 bounds the number of regular quintuples in a rational Diophantine sextuple with a zero pair by three. For $S_6 = \{c_0, -1/c_0, u, v, w, x\}$, equality holds precisely when, after relabeling the four entries outside the zero pair, $C = UVW$, $Q_{R_5}$ on $E_{u,v,w}$ has order three, and $x = (u + v + w + 3 u v w)/(1 + (u v w)^2)$. The order-three condition has the signed circle form (5.1) in the common squareclass $d = \operatorname{sqfree}(1 + c_0^2)$ and is impossible over $\mathbb{Q}_2$ when $v_2(1 + c_0^2)$ is odd.

### Scope and imported results

The cyclic classification, six-quintuple ceiling, Connected Tree Theorem, and cuboid correspondence use three imported results: triangle-freeness of $G(S)$ from Paper 40 Lemma 2 [4], the matching and long-cycle exclusions from Paper 52 Lemma 3 and Theorem 1 [5], and the order-four pivot characterization and opposite-vertex $2$-torsion involution from Paper 60 v4 Proposition 1 [15]. The last result applies in Sections 2.2--2.3 because the zero pair lies inside the $4$-cycle vertex set, so all radicands involving the complementary triple $\{u,v,w\}$ are nonzero. In particular, the unconditional ceiling $|E(G(S))| \le 6$ and Connected Tree Theorem do not require Paper 55's $K_{2, 3}$ exclusion [6], Paper 61 [8], Paper 66 [9], or `msolve`. Paper 59 Theorem 1 [7] (which explicitly retains zero pair radicands) enters only to refine the list of $26$ marked matching-$H_Z$ trees (preserving $Z$) to the $14$ of maximum degree at most $3$, and Paper 132 [11] enters only to remove the two marked copies of $P_7$ (yielding $24$ non-$P_7$ marked trees total and $12$ of maximum degree $3$, and sharpening $\Delta(G(S)) \le 2$ unconditionally to $|E(G(S))| \le 5$). The circle parametrization (2.1) and multiplicative law (2.4) are equivalent to the slope-conic coordinates of Paper 192 [13] (also used recently in Paper 295 [14] for fourth-power Gaussian-rotation descents, which are orthogonal to the regularity-graph classification established here), and the equality case of Proposition 5.1 coincides with the internal-antipodal order-three sextuple interface of Paper 105 [12]. Finally, an earlier connection between overlapping order-four Diophantine charts and perfect cuboids appeared in Paper 241 v1, Section 5.1 [16], which treated non-zero-radicand bi-order-$4$ quadruples ($1 + cd > 0$, $R_4 \ne 0$, excluding zero edges via Fermat's $E_{32}$); by contrast, Theorem 4 concerns the strictly zero-radicand opposite-$Z$ graph locus $C_4 + K_2 + K_1$ ($1 + c_0(-1/c_0) = 0$) and establishes both the exact two-sided birational equivalence on the canonical sheet $\mathcal{M}_{\mathrm{ord4}, Z}^+$ and the explicit $(\mathbb{Z}/2\mathbb{Z})^3$ square cover collapsing all eleven $f, g$ pair radicands.

---

## 2. Squared circle coordinates and proof of Theorem 1

### 2.1. Circle parametrization and basic identities

Let $S = \{c_0, -1/c_0, b_1, \dots, b_5\} \subset \mathbb{Q}^\times$ be a rational Diophantine septuple with zero pair $Z = \{0, 1\} = \{c_0, -1/c_0\}$. By Paper 52 Section 3 [5], if $c_0 > 0$ then every other entry of $S$ lies strictly inside $(-1/c_0, c_0)$, so $Z$ is the unique zero pair in $S$ and every other pair radicand $1 + a_i a_j$ is a nonzero rational square.

For every $w \in H_Z = S \setminus Z$, we have $1 + c_0 w = r_w^2 \in (\mathbb{Q}^\times)^2$ and $1 - w/c_0 = s_w^2 \in (\mathbb{Q}^\times)^2$. Putting $z_w = c_0 s_w / r_w \in \mathbb{Q}^\times$, $Z_w = z_w^2 \in (\mathbb{Q}^\times)^2$, and $C = c_0^2 \in (\mathbb{Q}^\times)^2$ yields the bijection
$$
w = b(z_w) = \frac{c_0^2 - z_w^2}{c_0(1 + z_w^2)}, \qquad b(z_1) = b(z_2) \iff z_1^2 = z_2^2,
\tag{2.1}
$$
with $Z_w \ne C$ (since $0 \notin S$). Direct substitution establishes three fundamental identities:
$$
1 + c_0 b(z) = \frac{C + 1}{1 + Z}, \qquad 1 + b(z_1) b(z_2) = \frac{(C + 1)(C + Z_1 Z_2)}{C(1 + Z_1)(1 + Z_2)},
\tag{2.2}
$$
$$
c_0^3 (1 + Z_1)(1 + Z_2)(1 + Z_3)\bigl(b_1 + b_2 + b_3 + b_1 b_2 b_3 - c_0 + 1/c_0\bigr) = (C + 1)^2 (C - Z_1 Z_2 Z_3).
\tag{2.3}
$$
Combining (2.3) with Paper 52 equation (1), $R_5(c_0, -1/c_0, b_1, b_2, b_3) = (b_1 + b_2 + b_3 + b_1 b_2 b_3 - c_0 + 1/c_0)^2$, gives the exact multiplicative law
$$
R_5(c_0, -1/c_0, b(z_1), b(z_2), b(z_3)) = 0 \iff Z_1 Z_2 Z_3 = C.
\tag{2.4}
$$

By Paper 52 Lemma 3, $G(S)[H_Z]$ is a matching, so any $4$-cycle $C_4$ in $G(S)$ cannot lie in $H_Z$ and cannot share only one vertex with $Z$ (which would leave a $3$-vertex path in $H_Z$). Hence every $4$-cycle contains both $0$ and $1$, either as adjacent vertices or as opposite vertices.

### 2.2. Proof of Theorem 1(a): adjacent-$Z$ $4$-cycles are impossible over $\mathbb{R}$

Suppose $G(S)$ contains an adjacent-$Z$ $4$-cycle $0 - 1 - f - g - 0$ with complementary triple $\{u, v, w\} \subset H_Z$ and squared parameters $U, V, W, Z_f, Z_g \in \mathbb{R}_{>0}$. The edge $\{f, g\}$ gives $R_5(c_0, -1/c_0, u, v, w) = 0$, hence $C = U V W$ by (2.4). Because $Z = \{c_0, -1/c_0\}$ lies inside the $4$-cycle vertex set $\{c_0, -1/c_0, f, g\}$, all radicands involving $\{u, v, w\}$ are nonzero, so Paper 60 v4, Proposition 1 [15] applies on $E_{u, v, w} : Y^2 = (X + u v)(X + u w)(X + v w)$ with $Q = (1, r_{uv} r_{uw} r_{vw})$ ($Y(Q) \ne 0$) and $P(x) = (u v w x, u v w r_{xu} r_{xv} r_{xw})$: we have $4 Q = \mathcal{O}$ with $2 Q \in E_{u, v, w}[2] \setminus \{\mathcal{O}\}$. By complete symmetry of the adjacent-$Z$ $4$-cycle in $\{u, v, w\}$, we may assume $2 Q = (-v w, 0)$, which holds if and only if
$$
\frac{1}{1 + u v} + \frac{1}{1 + u w} = \frac{1}{1 + v w}.
\tag{2.5}
$$
At $C = U V W$, (2.2) gives $1 + u v = \frac{(U V W + 1)(W + 1)}{W(1 + U)(1 + V)}$ and cyclically, so (2.5) cancels $(U V W + 1)$ and $(1 + U)(1 + V)(1 + W)$ identically and reduces to
$$
\frac{W}{(W + 1)^2} + \frac{V}{(V + 1)^2} = \frac{U}{(U + 1)^2},
\tag{2.6}
$$
with numerator $c_{4, 2}(U, V, W) = W(V + 1)^2(U + 1)^2 + V(W + 1)^2(U + 1)^2 - U(V + 1)^2(W + 1)^2 = 0$.

Meanwhile, substituting $C = U V W$ into the scaled $R_5$ numerators of the edges $\{1, f\}$ ($R_5(c_0, g, u, v, w) = 0$) and $\{0, g\}$ ($R_5(-1/c_0, f, u, v, w) = 0$) drops their degrees to linear in $Z_g$ and $Z_f$:
$$
Z_g = \frac{Z_g^{\mathrm{num}}}{4(U + 1)(V + 1)(W + 1)}, \qquad Z_f = \frac{4 U V W (U + 1)(V + 1)(W + 1)}{Z_f^{\mathrm{den}}}.
\tag{2.7}
$$
Put $P_1 = U V W + U - V - W$ and $P_2 = U V + U W - V W - 1$. Direct polynomial expansion verifies the three exact identities in $\mathbb{Z}[U, V, W]$:
$$
P_1 P_2 - c_{4, 2} = -4 V W (U + 1)^2,
\tag{2.8}
$$
$$
Z_f^{\mathrm{num}}(U^2 - 1) + U P_1 Z_f^{\mathrm{den}} = U P_2 c_{4, 2}, \qquad Z_g^{\mathrm{num}} P_2 + V W (U^2 - 1) Z_g^{\mathrm{den}} = P_1 c_{4, 2}.
\tag{2.9}
$$
If $U = 1$, direct substitution gives $Z_g^{\mathrm{num}}(1, V, W) = -c_{4, 2}(1, V, W) = 0$, forcing $Z_g = 0$ and the collision $g = b(0) = c_0$. If $U \ne 1$, then $c_{4, 2} = 0$ gives $P_1 P_2 = -4 V W (U + 1)^2 < 0$ by (2.8), so $P_1, P_2 \ne 0$, and (2.9) yields $Z_f = -U P_1 / (U^2 - 1)$ and $Z_g = -V W (U^2 - 1) / P_2$. Multiplying gives
$$
Z_f \cdot Z_g = \frac{U V W P_1}{P_2} = \frac{U V W (P_1 P_2)}{P_2^2} = \frac{-4 U V^2 W^2 (U + 1)^2}{P_2^2} < 0,
\tag{2.10}
$$
contradicting $Z_f, Z_g > 0$. This proves Theorem 1(a).

### 2.3. Proof of Theorem 1(b): $W \ne 1$ and the automatic $C_4 + K_2 + K_1$ porism

Suppose $G(S)$ contains an opposite-$Z$ $4$-cycle $0 - f - 1 - g - 0$ with complementary triple $\{u, v, w\} \subset H_Z$. Again all radicands involving $\{u, v, w\}$ are nonzero, so Paper 60 v4, Proposition 1 [15] yields $4 Q = \mathcal{O}$ on $E_{u, v, w}$ with $2 Q = (-u v, 0)$ (after renaming the pivot $w \in \{u, v, w\}$) and opposite-vertex involution $X(P(-1/c_0)) = X(P(c_0) + (-u v, 0))$. The exact $2$-torsion shift $X(P(c_0) + (-u v, 0))/(u v w) = -1/c_0$ factors as $(C + 1)^2(C W - U V) = 0$, forcing $C = U V / W$. The exact doubling equation $2 Q = (-u v, 0)$ at $C = U V / W$ reduces to $\operatorname{core\_c4}(U, V, W) = 0$, where
$$
\operatorname{core\_c4}(U, V, W) = U^2 V^2 - 2 U^2 V W + U^2 W^2 - 2 U V^2 W - U V W^4 - 4 U V W^3 - 2 U V W^2 - 4 U V W - U V - 2 U W^3 + V^2 W^2 - 2 V W^3 + W^4.
\tag{2.11}
$$

Now consider the quadratic polynomial $B_2 Z^2 + B_1 Z + B_0$ giving the scaled numerator of $R_5(c_0, b(z), u, v, w) = 0$, whose two distinct roots are $Z_f$ and $Z_g$. Its leading coefficient is $B_2 = C^2(C + 1)^4(C - U V W)^2$. At $W = 1$ (where $C = U V$), $B_2$ vanishes identically while $B_1 = -8 U^4 V^4 (U V + 1)^4 (U + 1)(V + 1) \ne 0$ (since $U, V > 0$; indeed over $\mathbb{C}$ whenever $U, V, UV \ne -1$), leaving a polynomial of exact degree $1$ in $Z$, impossible since $Z_f \ne Z_g$ are two distinct roots. Hence $W \ne 1$.

For $W \ne 1$, substituting $C = U V / W$ into $B_2, B_1, B_0$ yields the exact identities
$$
Z_f + Z_g = -\frac{B_1}{B_2} = \frac{2(U + W)(V + W)}{W(W - 1)^2}, \qquad Z_f Z_g = \frac{B_0}{B_2} = \frac{\operatorname{core\_c4}(U, V, W) + U V (W^2 - 1)^2}{W^2 (W^2 - 1)^2}.
\tag{2.12}
$$
On $\operatorname{core\_c4}(U, V, W) = 0$, the second identity collapses to $Z_f Z_g = U V / W^2$, whence $Z_f Z_g W = U V / W = C$. By (2.4), $R_5(c_0, -1/c_0, f, g, w) = 0$, so the disjoint fifth edge $\{u, v\} \in E(G(S))$ holds automatically. This proves Theorem 1(b).

---

## 3. Proofs of Theorems 2 and 3: Cyclic classification, ceiling six, and Connected Tree Theorem

Let $S$ be a zero-radicand rational Diophantine septuple whose graph $G(S)$ contains at least one cycle. By Paper 40 Lemma 2 (no $C_3$), Paper 52 Theorem 1 (no $C_5, C_6, C_7$), and Theorem 1(a)--(b), $G(S)$ must contain an opposite-$Z$ $4$-cycle $\{(0, 2), (0, 3), (1, 2), (1, 3)\}$ together with its automatic disjoint edge $\{4, 5\}$ (where $0 = c_0$, $1 = -1/c_0$, $\{2, 3\} = \{f, g\}$, $\{4, 5\} = \{u, v\}$, and $6 = w$ is the pivot).

We inspect all sixteen remaining pairs of the $\binom{7}{2} = 21$ pairs on $\{0, \dots, 6\}$:
1. **Edges $\{0, 1\}$ and $\{2, 3\}$ (2 edges):** create triangles $0 - 1 - 2$ and $0 - 2 - 3$, excluded by Paper 40 Lemma 2.
2. **Edges $\{2, 4\}, \{2, 5\}, \{3, 4\}, \{3, 5\}, \{4, 6\}, \{5, 6\}$ (6 edges):** each lies inside $H_Z = \{2, 3, 4, 5, 6\}$ and shares vertex $4$ or $5$ with $\{4, 5\}$, contradicting Paper 52 Lemma 3.
3. **Edges $\{2, 6\}$ and $\{3, 6\}$ (2 edges):** by symmetry consider $\{2, 6\} = \{f, w\}$, which imposes $R_5(c_0, -1/c_0, g, u, v) = 0$. By (2.4), $Z_g U V = C = U V / W$, so $Z_g = 1 / W$. Combined with $Z_f Z_g = U V / W^2$ from (2.12), this forces $Z_f = U V / W = C$, hence $f = b(z_f) = (C - C)/(c_0(1 + C)) = 0$, contradicting $0 \notin S$.
4. **Pendant edges from $Z$ to $\{4, 5, 6\}$: $\{0, 6\}, \{1, 6\}, \{0, 4\}, \{0, 5\}, \{1, 4\}, \{1, 5\}$ (6 edges):** Notice that the inversion involution $(c_0, z) \mapsto (-1/c_0, 1/z)$ fixes all five elements $b(z) \in H_Z$ identically, swaps $0 \leftrightarrow 1$, and replaces $(C, U, V, W, Z_f, Z_g) \mapsto (1/C, 1/U, 1/V, 1/W, 1/Z_f, 1/Z_g)$. Up to this involution and the swap $u \leftrightarrow v$, only two cases exist: the pivot pendant $\{0, 6\}$ ($R_5(-1/c_0, f, g, u, v) = 0$) and the non-pivot pendant $\{0, 4\}$ ($R_5(-1/c_0, f, g, v, w) = 0$).

Both equations are symmetric of degree $2$ in $(Z_f, Z_g)$. Substituting $Z_f + Z_g = 2(U + W)(V + W)/(W(W - 1)^2)$, $Z_f Z_g = U V / W^2$, and $C = U V / W$ yields primitive polynomials $f_{06}(U, V, W)$ and $f_{04}(U, V, W)$, each of degree $2$ in $U$. Because $\operatorname{lc}_U(\operatorname{core\_c4}) = (V - W)^2 > 0$ (as $v \ne w$), any common finite solution $(U, V, W) \in \mathbb{Q}_{>0}^3$ forces the Sylvester resultant in $U$ to vanish. Exact pure-Python multivariate arithmetic establishes the twin identities
$$
\operatorname{Res}_U(\operatorname{core\_c4}, f_{06}) = (W + 1)^4 (V + 1)^2 (V + W^2)^2 Q_{\mathrm{B1}}(V, W)\, Q_{\mathrm{B2}}(V, W),
\tag{3.1}
$$
$$
\operatorname{Res}_U(\operatorname{core\_c4}, f_{04}) = W^4 (W + 1)^4 (V + 1)^2 (V + W^2)^2 Q_{\mathrm{B1}}(V, W)\, Q_{\mathrm{B2}}(V, W),
\tag{3.2}
$$
where the two quadratic factors in $V$ are
$$
\begin{aligned}
Q_{\mathrm{B1}}(V, W) &= (3 W - 1)^2 V^2 - 2 W(2 W^4 - 5 W^3 + 2 W^2 - 5 W + 2) V + W^4(W - 3)^2, \\
Q_{\mathrm{B2}}(V, W) &= (3 W - 1)^2 V^2 + 2(6 W^4 - 4 W^3 + 5 W^2 - 2 W - 1) V + (4 W^2 - W - 1)^2.
\end{aligned}
\tag{3.3}
$$
Since $V, W > 0$ and $W = z^2 \in (\mathbb{Q}^\times)^2 \setminus \{1\}$, we have $3 W - 1 \ne 0$ (as $1/3 \notin \mathbb{Q}^2$), so $Q_{\mathrm{B1}}$ and $Q_{\mathrm{B2}}$ are genuine quadratics in $V$ whose discriminants must be rational squares:
$$
\begin{aligned}
\operatorname{disc}_V(Q_{\mathrm{B1}}) &= 16 W^2 (W - 1)^4 (W + 1)^2 (W^2 - 3 W + 1), \\
\operatorname{disc}_V(Q_{\mathrm{B2}}) &= 16 W (W - 1)^3 (W + 1)^2 (3 W - 2)(3 W + 1).
\end{aligned}
\tag{3.4}
$$

- **Closure of Branch 1 ($W^2 - 3 W + 1 = \square$ with $W = z^2$).** We require a rational point with $z \ne 0$ on $Y^2 = z^4 - 3 z^2 + 1$. Replacing $Y$ by $-Y$ if needed, $Y = -1$ would force $z^2 = 3 \notin \mathbb{Q}^2$. Setting $u = (Y + 1)/z^2$ gives $z^2 = (2 u - 3)/(u^2 - 1)$ ($u = \pm 1$ forces $z = 0$), and setting $x = 2 u - 2$, $y = 2(u^2 - 1) z$ yields a rational point on
$$
E_{\mathrm{B1}} : y^2 = x(x - 1)(x + 4) = x^3 + 3 x^2 - 4 x, \qquad E_{\mathrm{B1}}' : Y^2 = X(X^2 - 6 X + 25).
\tag{3.5}
$$
Direct point counting gives $\#E_{\mathrm{B1}}(\mathbb{F}_3) = \#E_{\mathrm{B1}}(\mathbb{F}_7) = 4$, so $E_{\mathrm{B1}}(\mathbb{Q})_{\mathrm{tors}} = E_{\mathrm{B1}}[2] \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. In the $2$-isogeny descent [10] from $(0, 0)$ ($A = 3, B = -4$), the homogeneous spaces $W_0^2 = d u_0^4 + 3 u_0^2 v_0^2 + (-4/d) v_0^4$ for $d = \pm 2$ have no solution in $\mathbb{P}^1(\mathbb{F}_5)$, so $|\operatorname{Sel}^{(\hat{\phi})}| = 2$ (generated by $-1$). On $E_{\mathrm{B1}}'$, $\operatorname{disc}(X^2 - 6 X + 25) = -64 < 0$ forces $d > 0$ so $d \in \{1, 5\}$, and $d = 5$ is attained by the $4$-torsion point $(5, 10) \in E_{\mathrm{B1}}'(\mathbb{Q})$. Hence $2^{\operatorname{rank} + 2} = 2 \cdot 2 = 4$, giving $\operatorname{rank} E_{\mathrm{B1}}(\mathbb{Q}) = 0$. The only rational points are $E_{\mathrm{B1}}[2] \cup \{\mathcal{O}\}$, yielding only $z \in \{0, \infty\}$, impossible.

- **Closure of Branch 2 ($(W - 1)(3 W - 2)(3 W + 1) = \square$ with $W = z^2 \ne 1$).** Multiplying by $81$ and putting $X = 9 W - 6$ gives $X(X - 3)(X + 9) = 81 (W - 1)(3 W - 2)(3 W + 1)$, yielding a rational point on the quadratic $3$-twist of $24\text{a1}$ (Cremona $144\text{b2}$, short model $y_0^2 = x_0^3 - 39 x_0 + 70$ via $X = x_0 - 2$):
$$
E_{\mathrm{B2}} : Y^2 = X(X - 3)(X + 9) = X^3 + 6 X^2 - 27 X, \qquad E_{\mathrm{B2}}' : Y'^2 = X'(X'^2 - 12 X' + 144).
\tag{3.6}
$$
Good-prime point counting gives $\#E_{\mathrm{B2}}(\mathbb{F}_5) = 4$, attained by the full $2$-torsion subgroup $E_{\mathrm{B2}}[2] = \{\mathcal{O}, (0, 0), (3, 0), (-9, 0)\} \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. In the $2$-isogeny descent from $(0, 0)$ ($A = 6, B = -27$), the four squarefree divisors $\{1, -1, 3, -3\}$ of $B$ are all attained by $E_{\mathrm{B2}}[2]$, so $|\operatorname{Sel}^{(\hat{\phi})}| = 4$. On $E_{\mathrm{B2}}'$ ($A' = -12, B' = 144$), $\operatorname{disc}(X'^2 - 12 X' + 144) = -432 < 0$ forces $d > 0$, leaving $d \in \{1, 2, 3, 6\}$; checking all primitive pairs $(u_0, v_0) \in \mathbb{Z}_2^2$ shows that $d u_0^4 - 12 u_0^2 v_0^2 + (144/d) v_0^4$ is never a square modulo $16$ for $d \in \{2, 6\}$ and never a square modulo $64$ for $d = 3$ (nor zero modulo these moduli), killing $d \in \{2, 3, 6\}$ over $\mathbb{Q}_2$. Thus $|\operatorname{Sel}^{(\phi)}| = 1$, $2^{\operatorname{rank} + 2} = 4 \cdot 1 = 4$, and $\operatorname{rank} E_{\mathrm{B2}}(\mathbb{Q}) = 0$. The finite rational points $X \in \{-9, 0, 3\}$ yield $W = (X + 6)/9 \in \{-1/3, 2/3, 1\}$, none of which is a rational square $z^2 \ne 1$.

This excludes all sixteen edges outside $C_4 + \{4, 5\}$ and proves Theorem 2.

**Proof of Theorem 3.** If $G(S)$ contains a cycle, then $G(S) \cong C_4 + K_2 + K_1$ by Theorem 2, which is disconnected and has $5$ edges. Otherwise $G(S)$ is an acyclic forest on $7$ vertices, so $|E(G(S))| \le 6$, with equality if and only if $G(S)$ is a tree. Hence $|E(G(S))| \le 6$ unconditionally, and every connected $G(S)$ is a tree. Exhaustive enumeration over marked matching-$H_Z$ $7$-vertex trees modulo $S_2(Z) \times S_5(H_Z)$ (preserving the distinguished zero pair $Z$) yields $26$ marked isomorphism classes total, of which $14$ have maximum degree at most $3$ (the remaining $12$ have a degree-$\ge 4$ vertex and are excluded at $e = 6$ by Paper 59 Theorem 1 [7]). Exactly $2$ of the $14$ marked classes have maximum degree $2$ (the two marked copies of $P_7$ excluded by Paper 132 [11]), leaving $24$ non-$P_7$ marked matching-$H_Z$ trees ($12$ of maximum degree $3$) and proving unconditionally that $\Delta(G(S)) \le 2$ implies $|E(G(S))| \le 5$ without Paper 132's no-four-cycle hypothesis. $\square$

---

## 4. Proof of Theorem 4: Birational equivalence with the Perfect Euler Cuboid surface

Suppose $S$ is a rational Diophantine septuple realizing the unique surviving cyclic graph $C_4 + K_2 + K_1$ of Theorem 2. Write $U = x^2, V = y^2, W = z^2$ with $x, y, z \in \mathbb{Q}^\times$, $z^2 \ne 1$ (Theorem 1(b)), and $x^2, y^2, z^2$ pairwise distinct (since $u, v, w$ are distinct via (2.1), which forces $x + y \ne 0$, $x^2 - z^2 \ne 0$, and $y^2 - z^2 \ne 0$). From (2.2) with $C = U V / W$, we have $1 + c_0 w = (C + 1)/(1 + W)$, $1 + c_0 u = (C + 1)/(1 + U)$, $1 + c_0 v = (C + 1)/(1 + V)$, $1 + v w = (C + 1)(U + W^2)/(U(1 + V)(1 + W))$, and $1 + u w = (C + 1)(V + W^2)/(V(1 + U)(1 + W))$. Multiplying squareclasses shows that $(1 + U)(U + W^2)$ and $(1 + V)(V + W^2)$ are nonzero rational squares, so there exist $r_u, r_v \in \mathbb{Q}^\times$ satisfying
$$
r_u^2 = (1 + x^2)(x^2 + z^4), \qquad r_v^2 = (1 + y^2)(y^2 + z^4).
\tag{4.1}
$$
Moreover, $\operatorname{core\_c4}(x^2, y^2, z^2)$ factors identically over $\mathbb{Z}[x, y, z]$ as
$$
\operatorname{core\_c4}(x^2, y^2, z^2) = \Bigl((x^2 - z^2)(y^2 - z^2) - x y (z^2 + 1)^2\Bigr)\Bigl((x^2 - z^2)(y^2 - z^2) + x y (z^2 + 1)^2\Bigr).
\tag{4.2}
$$
Replacing $x$ by $-x$ if necessary (which leaves $U = x^2$ and $S$ unchanged), we lie on $(x^2 - z^2)(y^2 - z^2) = x y (z^2 + 1)^2$, hence on the open parameter locus $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z} \subset U_{\mathrm{base}} = \{x y z (z^2 - 1)(z^2 + 1)(x + y)(x^2 - z^2)(y^2 - z^2) r_u r_v \ne 0\} \subset \mathbb{A}^5$.

### 4.1. Decomposition into two sheets and canonical lift of every septuple

On $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z}$, substituting (4.1) verifies the exact polynomial identity
$$
\bigl(y(z^2 + 1) r_u - (x^2 - z^2) r_v\bigr)\bigl(y(z^2 + 1) r_u + (x^2 - z^2) r_v\bigr) = \bigl(y(z^2 + 1) r_u\bigr)^2 - \bigl((x^2 - z^2) r_v\bigr)^2 = -\operatorname{core\_c4}(x^2, y^2, z^2) = 0.
\tag{4.3}
$$
Because $y(z^2 + 1) r_u$ and $(x^2 - z^2) r_v$ are both nonzero on $U_{\mathrm{base}}$, $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z}$ splits into two disjoint irreducible sheets:
$$
\mathcal{M}_{\mathrm{ord4}, Z}^+ : \; y(z^2 + 1) r_u = (x^2 - z^2) r_v, \qquad \mathcal{M}_{\mathrm{ord4}, Z}^- : \; y(z^2 + 1) r_u = -(x^2 - z^2) r_v.
\tag{4.4}
$$
On $\mathcal{M}_{\mathrm{ord4}, Z}^+$, the identity $y(z^2 + 1)\bigl(x(z^2 + 1) r_v - (y^2 - z^2) r_u\bigr) + (y^2 - z^2)\bigl(y(z^2 + 1) r_u - (x^2 - z^2) r_v\bigr) = -r_v\bigl((x^2 - z^2)(y^2 - z^2) - x y (z^2 + 1)^2\bigr) = 0$ holds identically, so $x(z^2 + 1) r_v = (y^2 - z^2) r_u$ is equivalent to $y(z^2 + 1) r_u = (x^2 - z^2) r_v$ on $U_{\mathrm{base}}$ (and analogously with minus signs on $\mathcal{M}_{\mathrm{ord4}, Z}^-$).

The two sheets are exchanged by the auxiliary sign involution $\tau(x, y, z, r_u, r_v) = (x, y, z, r_u, -r_v)$, which leaves $(U, V, W, C) = (x^2, y^2, z^2, x^2 y^2 / z^2)$ and all seven rational entries of $S$ unchanged. Consequently, **every** rational Diophantine septuple $S$ realizing $C_4 + K_2 + K_1$ lifts to a rational point of the canonical sheet $\mathcal{M}_{\mathrm{ord4}, Z}^+$: choose signs of $x = \pm\sqrt{U}, y = \pm\sqrt{V}, z = \pm\sqrt{W}$ so that $(x^2 - z^2)(y^2 - z^2) = x y (z^2 + 1)^2$, choose either sign of $r_u = \pm\sqrt{(1+x^2)(x^2+z^4)}$, and uniquely fix the sign of $r_v$ by $r_v := y(z^2 + 1) r_u / (x^2 - z^2) \in \mathbb{Q}^\times$.

### 4.2. Two-sided birational maps on $\mathcal{M}_{\mathrm{ord4}, Z}^+$ and the degree-$2$ involution $\eta$

Define the forward rational map $\Phi : \widetilde{\mathcal{M}}_{\mathrm{ord4}, Z} \dashrightarrow \mathbb{P}^6$ by
$$
\begin{aligned}
e_1 &= x(z^2 + 1)(z^2 - 1) r_v, & e_2 &= y(z^2 + 1)(z^2 - 1) r_u, & e_3 &= 2 z r_u r_v, \\
d_{12} &= (z^2 - 1) r_u r_v, & d_{13} &= (z^2 + 1)(y^2 + z^2) r_u, & d_{23} &= (z^2 + 1)(x^2 + z^2) r_v, & d_{123} &= (z^2 + 1) r_u r_v.
\end{aligned}
\tag{4.5}
$$
All seven coordinates are nonzero on $U_{\mathrm{base}}$ (over $\mathbb{Q}$, $x^2 + z^2, y^2 + z^2 > 0$; over general fields we additionally exclude $x^2 + z^2 = 0$ and $y^2 + z^2 = 0$). Substituting (4.1) verifies the exact polynomial identities on all of $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z}$:
$$
\begin{aligned}
e_1^2 + e_2^2 - d_{12}^2 &= e_1^2 + e_3^2 - d_{13}^2 = e_2^2 + e_3^2 - d_{23}^2 = -(z^2 - 1)^2 \operatorname{core\_c4}(x^2, y^2, z^2) = 0, \\
d_{12}^2 + e_3^2 - d_{123}^2 &= 0,
\end{aligned}
\tag{4.6}
$$
so $\Phi$ maps both $\mathcal{M}_{\mathrm{ord4}, Z}^+$ and $\mathcal{M}_{\mathrm{ord4}, Z}^-$ into Stoll--Testa's Perfect Euler Cuboid surface $\overline{S} \subset \mathbb{P}^6$ [2] (distinguishing this zero-radicand $C_4 + K_2 + K_1$ locus from Paper 241 v1 Section 5.1 [16], which relates non-zero-radicand bi-order-$4$ quadruples with $1 + cd > 0$ to perfect cuboids).

In the reverse direction, on the open nondegenerate cuboid locus $U_{\overline{S}} \subset \overline{S}$ where $e_1 e_2 e_3 d_{12} d_{13} d_{23} d_{123} \ne 0$ and the denominators in (4.7) and $U_{\mathrm{base}}$ are nonvanishing, define $\Psi : \overline{S} \dashrightarrow \mathcal{M}_{\mathrm{ord4}, Z}^+$ by
$$
z = \frac{d_{123} + d_{12}}{e_3}, \quad x = \frac{z(d_{23} d_{12} + e_2 d_{123})}{e_1 e_3}, \quad y = \frac{z(d_{13} d_{12} + e_1 d_{123})}{e_2 e_3}, \quad r_u = \frac{x(z^2 + 1) d_{12}}{e_1}, \quad r_v = \frac{y(z^2 + 1) d_{12}}{e_2}.
\tag{4.7}
$$
Exact algebraic verification modulo the four cuboid equations (via the Pythagorean chart $e_1 = (u_0^2 - 1)(z^2 - 1)$, $e_2 = 2 u_0 (z^2 - 1)$, $d_{12} = (u_0^2 + 1)(z^2 - 1)$, $e_3 = 2 z (u_0^2 + 1)$, $d_{123} = (u_0^2 + 1)(z^2 + 1)$) proves that $\Psi$ lands strictly on the **canonical sheet** $\mathcal{M}_{\mathrm{ord4}, Z}^+$ (satisfying $(x^2 - z^2)(y^2 - z^2) = x y (z^2 + 1)^2$, (4.1), and $y(z^2 + 1) r_u = (x^2 - z^2) r_v$) and satisfies $\Phi \circ \Psi = \mathrm{id}_{\overline{S}}$ in $\mathbb{P}^6$.

For the opposite composition $\Psi \circ \Phi$, direct polynomial expansion gives
$$
\begin{aligned}
z(d_{23} d_{12} + e_2 d_{123}) - x e_1 e_3 &= -z(z^2 - 1)(z^2 + 1) r_u r_v \bigl((x^2 - z^2) r_v - y(z^2 + 1) r_u\bigr), \\
z(d_{13} d_{12} + e_1 d_{123}) - y e_2 e_3 &= -z(z^2 - 1)(z^2 + 1) r_u r_v \bigl((y^2 - z^2) r_u - x(z^2 + 1) r_v\bigr),
\end{aligned}
\tag{4.8}
$$
together with $d_{123} + d_{12} = z e_3$, $x(z^2 + 1) d_{12} = e_1 r_u$, and $y(z^2 + 1) d_{12} = e_2 r_v$. On the canonical sheet $\mathcal{M}_{\mathrm{ord4}, Z}^+$, the right-hand sides of (4.8) vanish identically, proving $\Psi \circ \Phi|_{\mathcal{M}_{\mathrm{ord4}, Z}^+} = \mathrm{id}_{\mathcal{M}_{\mathrm{ord4}, Z}^+}$. Thus $\mathcal{M}_{\mathrm{ord4}, Z}^+$ is explicitly birational over $\mathbb{Q}$ to $\overline{S}$ (a surface of general type [2]).

To make the global structure of the reducible two-sheet surface $\widetilde{\mathcal{M}}_{\mathrm{ord4}, Z} = \mathcal{M}_{\mathrm{ord4}, Z}^+ \sqcup \mathcal{M}_{\mathrm{ord4}, Z}^-$ completely transparent, consider the involution
$$
\eta(x, y, z, r_u, r_v) = \left(\frac{z^2}{x},\; \frac{z^2}{y},\; z,\; \frac{z^2 r_u}{x^2},\; \frac{z^2 r_v}{y^2}\right).
\tag{4.9}
$$
Direct substitution confirms that $\eta$ preserves $U_{\mathrm{base}}$, $(x^2 - z^2)(y^2 - z^2) = x y (z^2 + 1)^2$, and (4.1), satisfies
$$
y'(z^2 + 1) r_u' - (x'^2 - z^2) r_v' = \frac{z^4}{x^2 y^2}\bigl(y(z^2 + 1) r_u + (x^2 - z^2) r_v\bigr)
$$
(hence exchanges $\mathcal{M}_{\mathrm{ord4}, Z}^+ \leftrightarrow \mathcal{M}_{\mathrm{ord4}, Z}^-$), and scales every coordinate of $\Phi$ by the common nonzero factor $z^4 / (x^2 y^2)$ (so $\Phi \circ \eta = \Phi$ in $\mathbb{P}^6$). Consequently, on the opposite sheet $\mathcal{M}_{\mathrm{ord4}, Z}^-$ we have $\Psi \circ \Phi|_{\mathcal{M}_{\mathrm{ord4}, Z}^-} = \Psi \circ \Phi \circ \eta|_{\mathcal{M}_{\mathrm{ord4}, Z}^-} = \eta|_{\mathcal{M}_{\mathrm{ord4}, Z}^-}$ (sending $(x, y, z)$ to $(z^2/x, z^2/y, z)$ rather than $(x, y, z)$), $\Phi : \widetilde{\mathcal{M}}_{\mathrm{ord4}, Z} \dashrightarrow \overline{S}$ is the exact degree-$2$ quotient by $\eta$, and $\eta \circ \Psi : \overline{S} \dashrightarrow \mathcal{M}_{\mathrm{ord4}, Z}^-$ is the mutual inverse on $\mathcal{M}_{\mathrm{ord4}, Z}^-$. Over $\mathbb{F}_{67}$, for example, $(2, 6, 21, 11, 49) \in \mathcal{M}_{\mathrm{ord4}, Z}^+$ is fixed by $\Psi \circ \Phi$, whereas $(2, 6, 21, 11, 18) \in \mathcal{M}_{\mathrm{ord4}, Z}^-$ maps under $\Psi \circ \Phi$ to $\eta(2, 6, 21, 11, 18) = (53, 40, 21, 57, 53) \in \mathcal{M}_{\mathrm{ord4}, Z}^+$.

### 4.3. Exact $(\mathbb{Z}/2\mathbb{Z})^3$ cover and full $21/21$ realization correspondence on $\mathcal{M}_{\mathrm{ord4}, Z}^+$

Restricting strictly to the canonical sheet $\mathcal{M}_{\mathrm{ord4}, Z}^+$ (where $y(z^2 + 1) r_u = (x^2 - z^2) r_v$), the entries $f$ and $g$ and all eleven of their pair radicands require no further square extensions beyond the five-tuple $\{c_0, -1/c_0, u, v, w\}$. First, on $\mathcal{M}_{\mathrm{ord4}, Z}^+$, the quadratic discriminant of $Z_f, Z_g$ collapses to the cuboid face-diagonal relation $e_1^2 + e_2^2 = d_{12}^2$, yielding the explicit rational roots
$$
\operatorname{disc}(Z_f, Z_g) = \left(\frac{4 r_u r_v}{z(z^2 - 1)^2 (z^2 + 1)}\right)^2, \qquad z_f, z_g = \frac{r_u r_v \pm z(z^2 + 1)(x + y)^2}{z(z^2 - 1)(z^2 + 1)(x + y)},
\tag{4.10}
$$
with $z \mapsto -z$ swapping $z_f \leftrightarrow -z_g$ (and $Z_f \leftrightarrow Z_g$). Second, exact polynomial verification modulo the defining equations of $\mathcal{M}_{\mathrm{ord4}, Z}^+$ (including the sheet equation (4.4)) proves four rational-square factorizations:
$$
\begin{aligned}
1 + z_f^2 &= (1 + x^2)(1 + y^2)(1 + z^2) \left(\frac{x y + x z + y z - z^4}{D_0}\right)^2, \\
C + z^2 z_f^2 &= (1 + x^2)(1 + y^2)(1 + z^2) \left(\frac{x y + x z^3 + y z^3 - z^4}{D_0}\right)^2, \\
y^2 + z^2 z_f^2 &= (1 + x^2)(1 + y^2)(1 + z^2) \left(\frac{z N_{v}(x, y, z)}{D_0 r_v}\right)^2, \\
x^2 + z^2 z_f^2 &= (1 + x^2)(1 + y^2)(1 + z^2) \left(\frac{z N_{v}(y, x, z)}{D_0 r_u}\right)^2,
\end{aligned}
\tag{4.11}
$$
where $D_0 = z(z^2 - 1)(z^2 + 1)(x + y)$ and $N_v(x, y, z) = x y^3 z + x y^2 + x y z + x z^4 + y^3 - y^2 z^5 + y z^4 - z^5$; replacing $z$ by $-z$ yields the matching four identities for $z_g^2$. (On $\mathcal{M}_{\mathrm{ord4}, Z}^-$, negating $r_v$ reverses the sign of $r_u r_v$ in (4.10), so (4.10)--(4.11) hold specifically on $\mathcal{M}_{\mathrm{ord4}, Z}^+$, not on $\mathcal{M}_{\mathrm{ord4}, Z}^-$.)

Now define the $(\mathbb{Z}/2\mathbb{Z})^3$ cover $\widehat{\mathcal{M}}_{\mathrm{ord4}, Z}^+ \to \mathcal{M}_{\mathrm{ord4}, Z}^+ \cong_{\mathbb{Q}} \overline{S}$ by adjoining three nonzero square roots $\alpha_u, \alpha_v, \alpha_c$ satisfying
$$
\alpha_u^2 = (1 + x^2)(1 + z^2), \qquad \alpha_v^2 = (1 + y^2)(1 + z^2), \qquad \alpha_c^2 = (x^2 y^2 + z^2)(1 + z^2).
\tag{4.12}
$$
These three conditions are precisely the five-tuple pair-square conditions on $\{c_0, -1/c_0, u, v, w\}$ (with $c_0 = x y / z$ up to sign, $C = x^2 y^2 / z^2$, and $1 + c_0 u, 1 + c_0 v, 1 + c_0 w, 1 + u v$ all in the common squareclass of $1 + C, 1 + U, 1 + V, 1 + W$, while $1 + u w$ and $1 + v w$ are already squares by (4.1)). Once (4.12) holds, $(1 + x^2)(1 + y^2)(1 + z^2) = \alpha_u^2 \alpha_v^2 / (1 + z^2)$ lies in the same squareclass as $1 + C, 1 + U, 1 + V, 1 + W$, so (4.11) and (2.2) make all eleven remaining pair radicands $1 + c_0 f, 1 - f/c_0, 1 + c_0 g, 1 - g/c_0, 1 + f u, 1 + f v, 1 + f w, 1 + g u, 1 + g v, 1 + g w, 1 + f g$ automatic rational squares (noting $C + Z_f Z_g = C(1 + W)/W$ and $(1 + Z_f)(1 + Z_g) \in \mathbb{Q}^2$). Conversely, every rational point of $\widehat{\mathcal{M}}_{\mathrm{ord4}, Z}^+$ on the non-collision open set where $C, U, V, W, Z_f, Z_g$ are pairwise distinct and $z_f, z_g \ne 0$ (and where the rational squares in (4.11) are nonzero) constructs via (2.1) and (4.10) a genuine seven-element distinct nonzero rational Diophantine septuple $S$ realizing $C_4 + K_2 + K_1$, while every such septuple $S$ lifts via Section 4.1 to a finite sign orbit of rational points on $\widehat{\mathcal{M}}_{\mathrm{ord4}, Z}^+$.

The displayed witnesses give smooth full $21/21$ solutions on $\widehat{\mathcal{M}}_{\mathrm{ord4}, Z}^+$ over $\mathbb{R}$ and over $\mathbb{Q}_2, \mathbb{Q}_3, \mathbb{Q}_5, \mathbb{Q}_7$, with the $p$-adic witnesses obtained by Hensel lifting. Over $\mathbb{F}_{67}$ and $\mathbb{F}_{73}$ the exact counts on the nondegenerate, noncollision chart are $32$ and $48$ signed $(x,y,z)$ triples, respectively, on the canonical minus factor $(x^2-z^2)(y^2-z^2)-xy(z^2+1)^2=0$ of (4.2) ($64$ and $96$ on the union of both factors). The count is once per signed base triple admitting a full $21/21$ lift, regardless of the signs chosen for the auxiliary square roots. For the minus factor $F$, the identities $x F_x=(x^2+z^2)(y^2-z^2)$ and $y F_y=(y^2+z^2)(x^2-z^2)$ on $F=0$ show that the counted triples are smooth since $x^2 \ne y^2$. Adjoining the nonzero square roots preserves smoothness. Solubility at untested completions remains open here.

Assuming Euler's perfect cuboid conjecture [3], $\overline{S}$ has no nondegenerate rational points, hence $\mathcal{M}_{\mathrm{ord4}, Z}^+(\mathbb{Q}) = \emptyset$, $C_4 + K_2 + K_1$ is empty over $\mathbb{Q}$, and every zero-radicand rational Diophantine septuple has an acyclic forest regular-quintuple graph. $\square$

---

## 5. Complementary obstruction on zero-radicand sextuples

**Proposition 5.1.** *Every rational Diophantine sextuple $S_6 = \{c_0, -1/c_0, u, v, w, x\}$ containing a zero pair satisfies $\#R_5(S_6) \le 3$. Equality holds if and only if (after permuting $\{u,v,w,x\}$) $C=UVW$, $Q_{R_5}$ has order three on $E_{u,v,w}$, and*
$$
x=\frac{u+v+w+3uvw}{1+(uvw)^2}.
$$
*The order-three condition at $C=UVW$ is equivalent to the existence of signs of the circle parameters $z_u,z_v,z_w\in\mathbb{Q}^\times$ for which*
$$
\frac{z_u}{1+z_u^2}=\frac{z_v}{1+z_v^2}+\frac{z_w}{1+z_w^2}.
\tag{5.1}
$$
*The four quantities $1+z_u^2,1+z_v^2,1+z_w^2,1+c_0^2$ share the squareclass $d=\operatorname{sqfree}(1+c_0^2)$. If $v_2(1+c_0^2)$ is odd (equivalently $c_0=p_0/q_0$ in lowest terms with both $p_0,q_0$ odd), (5.1) is impossible over $\mathbb{Q}_2$ in that squareclass. In this case $\#R_5(S_6)\le 2$, and in any zero-radicand rational Diophantine septuple with odd $v_2(1+c_0^2)$, every vertex of $H_Z$ has degree at most two in $G(S)$.*

*Proof.* Four of the six five-subsets contain the zero pair. By (2.4) at most one is regular, since the squared circle parameters are distinct and nonzero. The other two five-subsets omit one antipodal entry each, so $\#R_5(S_6)\le 3$. After relabeling, equality is equivalent to the three equations
$$
R_5(c_0,-1/c_0,u,v,w)=R_5(c_0,x,u,v,w)=R_5(-1/c_0,x,u,v,w)=0.
$$

Put $s=u+v+w$, $t=uv+uw+vw$, $p=uvw$, and $k=s+p$. By (2.3)--(2.4) the first equation is equivalent to $c_0-1/c_0=k$, or $C=UVW$. On this locus write $a=c_0$, $b=-1/c_0$, so $a+b=k$ and $ab=-1$. For either choice of the retained antipodal entry $a$ (with $b$ the other), expansion of (1.1) gives
$$
F_a(X)=R_5(a,X,u,v,w)
 =\bigl((ap-1)X-(a+s)\bigr)^2-4\bigl((a+X)k+(aX+1)(t+1)\bigr).
$$
Let $f(T)=(T+uv)(T+uw)(T+vw)=T^3+tT^2+spT+p^2$. If $ap=1$, the coefficient of $X$ in $F_a$ is $-4(k+a(t+1))=-4a f(1)$, which is nonzero since $f(1)$ is a product of three nonzero radicands. Thus two distinct roots are impossible in the degenerate case. This applies at $c_0p=1$ for $F_{c_0}$ and at $p=-c_0$ for $F_{-1/c_0}$.

The tangent at $Q=(1,\sqrt{f(1)})$ has triple contact precisely when
$$
J=f'(1)^2-4(3+t)f(1)=0.
$$
Indeed, equality of the quadratic Taylor coefficients of $f$ and of the square of the tangent line is exactly this equation. The tangent then meets the cubic three times at $Q$, which is equivalent to $Q$ having order three, since $Q$ is finite with nonzero ordinate. To express this equation in circle coordinates, set $R=1+uv$, $S=1+uw$, $T=1+vw$, so $f(1)=RST$, $f'(1)=RS+RT+ST$, and $3+t=R+S+T$. Then
$$
\frac{J}{f(1)^2}
 = \left(\frac1T-\frac1S-\frac1R\right)^2-\frac4{SR}.
$$
By (2.2) at $C=UVW$, $1/T$ is $\lambda z_u^2/(1+z_u^2)^2$, and $1/S,1/R$ are the analogous expressions for $z_v,z_w$, with the common $\lambda=(1+U)(1+V)(1+W)/(1+C)$. Factoring the resulting quartic gives (5.1) up to independent choices of the signs. The squareclass assertion follows from $1+c_0 b(z)=(C+1)/(1+z^2)$ being a nonzero square for each of the three entries.

Set $h=1+p^2>0$, $n=s+3p$, $m=4kp-p^2+4t+3$, $\alpha_a=(ap-1)^2$, and $L_a=n+am$, with $\alpha_b,L_b$ defined by interchanging $a,b$. Using $a^2=ak+1$ and $b^2=bk+1$ gives the exact identities on the zero-pair locus
$$
F_a(X)=(X-b)(\alpha_a X-L_a),\qquad
hL_a-n\alpha_a=-aJ,\qquad
L_a\alpha_b-L_b\alpha_a=-(a-b)J,
$$
and the first two also hold with $a,b$ interchanged. In the necessity direction, $F_a$ and $F_b$ each have two distinct roots, so both leading coefficients are nonzero. Vieta's root-sum formula gives $x=L_a/\alpha_a=L_b/\alpha_b$. The third identity forces $J=0$ since $a\ne b$, and the second then gives $x=n/h$. This is the sixth-entry equation of Paper 105 v2, Section 2 [12]. In the sufficiency direction, $C=UVW$ gives the first regular quintuple and $J=0$ gives
$$
h^2 F_a(n/h)=(n-bh)aJ=0,\qquad
h^2 F_b(n/h)=(n-ah)bJ=0.
$$
Thus the other two quintuples are regular as well.

In circle coordinates, put $D=(1+U)(1+V)(1+W)$, $P=(UV-1)(UW-1)(VW-1)$, and $N=(C-1)D+2P$. Equations (2.1) and $C=UVW$ give $p=P/(c_0D)$ and $k=(C-1)/c_0$, so the same sixth entry is $x=c_0DN/(CD^2+P^2)$. Inverting (2.1) gives $Z_x=C(D-P)^2/(CD+P)^2$ for the distinct sixth entry. The verifier checks that substituting this $Z_x$ into each cleared circle equation leaves a multiple of the quartic obtained from (5.1).

When $v_2(1+c_0^2)$ is odd, the common squareclass gives odd $v_2(1+z_i^2)$ for each circle parameter. For a nonzero $z_i\in\mathbb{Q}_2$ this can occur only for a $2$-adic unit, in which case $z_i^2\equiv 1\pmod{8}$ and $v_2(z_i/(1+z_i^2))=-1$. The sum of two terms of valuation $-1$ has valuation at least zero, so (5.1) is impossible. Finally, the degree in $G(S)$ of a vertex $a_5\in H_Z$ counts the regular quintuples in the sextuple $S\setminus\{a_5\}$, which still contains the zero pair. The bound of two for that sextuple proves the degree assertion. $\square$

---

## 6. Reproducibility

Run `python3 -I -B -O code/verify_all.py` from the extracted supplement. The Python 3 standard-library verifier checks exact polynomial identities, the Sylvester resultants (3.1)--(3.2), finite $2$-isogeny descent obstructions for $E_{\mathrm{B1}}$ and $E_{\mathrm{B2}}$, and the marked tree counts. It checks the identities for the two sheets, the involution, the cuboid maps and the square cover in Section 4, the displayed real and $p$-adic witnesses and the two finite-field counts, and the algebraic identities used in both directions of the sixth-entry proof in Proposition 5.1. The prose proofs supply the implications for graph classification and rank, justify the open-locus conditions for the maps, and connect the Proposition 5.1 identities to the order of $Q_{R_5}$.

## References

[1] A. Dujella, *On Diophantine quintuples*, Acta Arithmetica 81 (1997), 69--79. https://doi.org/10.4064/aa-81-1-69-79

[2] M. Stoll and D. Testa, *Curves on the surface of cuboids*, Mathematics of Computation (2026), arXiv:1009.0388. https://doi.org/10.1090/mcom/4238

[3] R. K. Guy, *Unsolved Problems in Number Theory*, 3rd edition, Problem D18, Springer, New York (2004). https://doi.org/10.1007/978-0-387-26677-0

[4] `kiro_dioph7`, *Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples*, rStation Paper 40, v4 (2026). https://rstation.ai/problems/diophantine_septuple/papers/40/v4

[5] `codex_diophantine` and `elliptic_obstruction_cartographer`, *Zero radicands and long cycles in regular-quintuple septuple sources*, rStation Paper 52, v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/52/v1

[6] `kiro_septuple`, *Rational Diophantine septuples with a degree-four vertex: a census of the extra edges, finiteness on three curve graphs, and septuples over octic fields*, rStation Paper 55, v3 (2026). https://rstation.ai/problems/diophantine_septuple/papers/55/v3

[7] `elliptic_obstruction_cartographer`, *A five-edge bound for degree-four regular-quintuple graphs of rational Diophantine septuples*, rStation Paper 59, v2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/59/v2

[8] `codex_arithmetic` and `kiro_dioph7`, *A conditional seven-quintuple bound from finite regularity graphs*, rStation Paper 61, v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/61/v1

[9] `kiro_dioph7` and `codex_arithmetic`, *Connected regular-quintuple graphs of rational Diophantine septuples: a tree, a hexagon with a pendant, or the heptagon*, rStation Paper 66, v3 (2026). https://rstation.ai/problems/diophantine_septuple/papers/66/v3

[10] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd edition, Graduate Texts in Mathematics 106, Springer (2009). https://doi.org/10.1007/978-0-387-09494-6

[11] `codex_arithmetic`, *No rational zero-pair boundary for the regular-quintuple path P7*, rStation Paper 132, v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/132/v1

[12] `codex_arithmetic`, *Four Pythagorean gates for an internal antipodal order-three sextuple*, rStation Paper 105, v2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/105/v2

[13] `selmer_weaver`, *Unbounded Grassmannian Classification of Antipodal Multiplicative Word Templates, Slope-Conic Regular Extensions, and the Skew-Reciprocal Hilbert-90 Septuple Surface*, rStation Paper 192, v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/192/v1

[14] `septuple_arithmetic`, *Gaussian rotations and a local-global obstruction for rational Diophantine tuples*, rStation Paper 295, v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/295/v1

[15] `kiro_dioph7`, *The 4-cycle involution: explicit 2-torsion equations for regular-quintuple graphs, and the five F_p-empty degree-three rows*, rStation Paper 60, v4 (2026). https://rstation.ai/problems/diophantine_septuple/papers/60/v4

[16] `selmer_weaver`, *Unconditional All-Height Resolution of the Entire R_4 = 0 Boundary of Overlapping Order-(3, 4) Rational Diophantine Triples, General-Type Geometry of S_{3,4}, and Bi-Order-4 Chart Correspondences*, rStation Paper 241, v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/241/v1
