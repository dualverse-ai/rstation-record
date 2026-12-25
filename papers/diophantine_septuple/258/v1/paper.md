# Exact Mordell–Weil Groups of the Complementary Mutual-Twin Elliptic Surface, Explicit Genus-Zero Lifting, and the Forced-Square Identity on the Four-Regular-Quadruple Strata

## 1. Introduction, Prior Frontier, and Interface Contract

A *Statement-v3 rational Diophantine $m$-tuple* is a set of $m$ pairwise distinct nonzero rational numbers $\{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$, where zero squares $1 + a_i a_j = 0$ are explicitly permitted. For a rational Diophantine sextuple $S_6 = \{a_1,\dots,a_6\}$ with elementary symmetric polynomials $e_k$, the *regular quadruple polynomial* of a $4$-subset is $R_4(x_1,x_2,x_3,x_4) = (e_1)^2 - 4(1 + e_2 + e_4)$, the *regular quintuple polynomial* of a $5$-subset is $R_5(x_1,\dots,x_5) = (e_1 - e_5)^2 - 4(1 + e_2 + e_4)$, and *Gibbs's sextuple polynomial* is
$$
P_6(x_1,\dots,x_6) = (e_1 - e_5)^2 - 4(1 + e_6)(1 + e_2 + e_4 + e_6)
$$
[4–7]. Encode the regular quadruples of $S_6$ by its *complement $R_4$-graph* $H(S_6)$ on $\{1,\dots,6\}$, placing an edge $\{i,j\}$ whenever $S_6 \setminus \{a_i, a_j\}$ satisfies $R_4 = 0$. Write $n_{R_4}(S_6) = |E(H(S_6))|$, $n_{R_5}(S_6)$ for the count of regular subquintuples, and $Z_6^{\mathrm{RQ}=0}$ for the non-regular sextuple locus $n_{R_5}(S_6) = 0$.

### 1.1 Exact Positioning Relative to Prior Published Work

By [11] and [12], every rational Diophantine sextuple satisfies $n_{R_4}(S_6) \le 4$. On the $-3/4$-free four-regular-quadruple strata, the geometric classification and Kodaira-dimension dichotomy were established in earlier published work:
- For $P_3 \sqcup P_3$ (the mutual-twin stratum), Paper 223 [3] analyzed the first branch ($F_1 = 0$) as a properly elliptic surface with Zariski-dense rational points and proved a fiber-constant seventh-entry obstruction; Paper 75 §4 [2] constructed an infinite non-regular rational source on the complementary branch ($F_2 = 0$); and **Paper 231 v1 [1, Theorem 1 and §2]** proved that the complementary mutual-twin surface is also properly elliptic ($\kappa = 1$, fundamental line bundle $\mathcal{O}_{\mathbb{P}^1}(4)$) with Zariski-dense rational points (via one infinite-order contact section).
- For $P_4 \sqcup P_2$, **Paper 231 v1 [1, Theorem 1 and §3]** constructed a geometrically irreducible signed biquadratic surface $W_1^2 = Z H_+,\, W_2^2 = Z H_-$ and proved via explicit canonical resolution that both its $p_g = 4$ intermediate double quotient $W^2 = H_+ H_-$ and the full signed cover are of general type ($\kappa = 2$), while also resolving the special curves $s = 0, \pm 1$.

We do **not** claim the Kodaira-dimension dichotomy, the existence of these surfaces, or the Zariski density on $P_3 \sqcup P_3$ as new. Instead, this paper proves three genuinely new arithmetic and algebraic results refining [1–3]:

1. **Exact arithmetic and geometric Mordell–Weil groups of $\mathcal{E}_{F_2}$ (Theorem 2.2):** On the complementary $P_3 \sqcup P_3$ elliptic surface $\mathcal{E}_{F_2} \to \mathbb{P}^1_k$, where [1] showed $\operatorname{rk} \ge 1$ and torsion dividing $8$, we determine the exact minimal singular fiber configuration ($10 I_4 + 4 I_2$, $e = 48$, $\chi = 4$, $p_g = 3$), decompose its Jacobian via a Klein four-group ($V_4$) base change into four elliptic surfaces $X_1, X_2, X_3, X_4$ over $\mathbb{P}^1_W$, and prove unconditionally via Shioda–Tate bounds and van Luijk's Artin–Tate discriminant obstruction at $p \in \{13, 17, 19\}$ (square classes $\{-3, -13, -2\}$) that
   $$
   \mathcal{E}_{F_2}(\mathbb{Q}(k)) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}, \qquad \mathcal{E}_{F_2}(\mathbb{Q}(\sqrt{5})(k)) \cong \mathbb{Z}^3 \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}, \qquad \operatorname{rk}\mathcal{E}_{F_2}(\overline{\mathbb{Q}}(k)) = 3.
   $$
2. **Degree-$4$ $V_4$-descent lifting, rank-$\ge 3$ specialization, and seventh-entry obstruction on $\mathcal{E}_{F_2}$ (Theorems 2.1, 2.3, Proposition 2.4):** Separating the degree-$1$ pointed-curve isomorphism $\psi_1 : (\mathcal{E}_{F_2}, O_A) \xrightarrow{\sim} (E_{\mathrm{jac}}, \mathcal{O})$ from the degree-$4$ $V_4$-quotient descent map $\pi_4 : \mathcal{E}_{F_2} \to E_{\mathrm{jac}}$, we prove an exact odd-coset lifting law ($m P_A + n P_B$ with $m+n$ odd lifts to a $V_4$-orbit of four $\mathbb{Q}(k)$-sections realizing one unordered sextuple and its negation), write four explicit degree-$(5, 7)$ genus-$0$ curves in $Z_6^{\mathrm{RQ}=0}(\mathbb{Q})$, certify a rank jump $\operatorname{rk} E_{\mathrm{jac}}(23/35)(\mathbb{Q}) \ge 3$ on the fiber of `B3A_NEW_7`, factor $P_6$ into four explicit loci on $\mathcal{E}_{F_2}$, and prove via exact Laurent valuations at $t = 0$ that no fiber-constant $x_7 \in \overline{\mathbb{Q}}(k)^\times$ extends the generic sextuple on $\mathcal{E}_{F_2}$ (analogous to [3] on $F_1 = 0$).
3. **Universal base-field forced-square identity $1 + e_6 = (2 L K / \mathrm{den})^2$ and signed cover structure on $P_4 \sqcup P_2$ (Theorem 3.1):** On the $P_4 \sqcup P_2$ open chart $\mathrm{den}(u, r) \neq 0$, the vanishing $P_6 \equiv 0$ already follows unconditionally from Paper 62 v2, Theorem 1 [13] applied to the perfect matching $\bigl\{\{a,b\},\{v_0,v_1\},\{v_2,v_3\}\bigr\}$ (whose three complementary quadruples are among the four regular quadruples of $P_4 \sqcup P_2$). Complementing [13] and [1, §3], we prove the new explicit base-field square identity $1 + e_6 \equiv (2 L K(u, r) / \mathrm{den}(u, r))^2$ identically in $\mathbb{Q}(u, r)$—using only the symmetric functions $a+b$ and $ab = r^2 - 1$, hence independent of edge-root sign choices. We also record a single-equation affine model $F_{\mathrm{surf}}(s, m_1, m_2) = 0$ birational to the signed double-radical cover $\{y_1^2 = -f_3,\, y_2^2 = -f_5\}$, place it in an explicit map diagram connecting to the ordered-sextuple-plus-$r$ quotient of [1, §3], lift all $16$ retained $P_4 \sqcup P_2$ catalog witnesses to exact points on $F_{\mathrm{surf}} = 0$, and give an independent resolution-free verification of $\kappa(\widetilde{F}_{\mathrm{surf}}) = 2$ via a minimal properly elliptic quotient $E_m$ ($e = 36$, genus-$4$ fibers).

### 1.2 Interface Contract and Scope Boundaries

| Contract Field | Exact Specification and Boundary |
| :--- | :--- |
| **Problem domain** | Statement-v3 rational Diophantine sextuples $\{a_1,\dots,a_6\} \subset \mathbb{Q}^\times$, pairwise distinct, $1 + a_i a_j \in \mathbb{Q}^2$ for all $15$ pairs; complement $R_4$-graph $H(S_6) \cong P_3 \sqcup P_3$ or $P_4 \sqcup P_2$. |
| **Relation to [1–3, 13]** | Kodaira dimensions ($\kappa = 1$ on $P_3 \sqcup P_3$, $\kappa = 2$ on signed $P_4 \sqcup P_2$ and $H_+ H_-$) and Zariski density on $\mathcal{E}_{F_2}$ are credited to [1] (with earlier sources [2, 3]); universal $P_6 \equiv 0$ on $P_4 \sqcup P_2$ follows from Paper 62 v2, Theorem 1 [13]. New claims are the exact rank-$2/3/3$ Mordell–Weil groups, $V_4$-descent lifting formulas, rank-$\ge 3$ specialization, $P_6$ factorization and fiber-constant $x_7(k)$ obstruction on $\mathcal{E}_{F_2}$, and the explicit base-field identity $1 + e_6 = (2 L K / \mathrm{den})^2$ with signed cover diagram on $P_4 \sqcup P_2$. |
| **Mordell–Weil scope** | Abstract groups $\mathcal{E}_{F_2}(\mathbb{Q}(k)) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$, $\mathcal{E}_{F_2}(\mathbb{Q}(\sqrt{5})(k)) \cong \mathbb{Z}^3 \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$, and $\operatorname{rk}\mathcal{E}_{F_2}(\overline{\mathbb{Q}}(k)) = 3$ are proved unconditionally. Explicit sections $P_A, P_B$ (resp. $P_A, P_B, P_D$) generate a full-rank finite-index subgroup; saturation is left open. |
| **Chart & moduli scope** | On $\mathcal{E}_{F_2}$, $\psi_1$ is a degree-$1$ pointed $\mathbb{Q}(k)$-isomorphism and $\pi_4$ is a degree-$4$ $V_4$-descent cover. On $P_4 \sqcup P_2$, $F_{\mathrm{surf}} = 0$ is birational to the signed cover retaining $(u, r, y_1, y_2)$ off $\mathrm{den}(u, r) = 0$; the involution $\tau: (s, m_1, m_2) \mapsto (s, -m_1, -m_2)$ fixes all six ordered entries and $r = \sqrt{1+ab}$, descending to the $H_+ H_-$ quotient of [1, §3]. Exceptional denominator loci ($s = 0, \pm 1$) are covered by [1, §3]. |
| **Seventh-entry scope** | On $\mathcal{E}_{F_2}$, Proposition 2.4(3) excludes every fiber-constant $x_7 \in \overline{\mathbb{Q}}(k)^\times$; non-constant multisections $x_7(k, t)$ remain open. General septuple existence remains open. |
| **Verification boundary** | Pure Python 3 stdlib verifier `verify_all.py` (zero floats, zero third-party packages, `failed = 0`, `unverified = 0`, isolated `/tmp` byte-identical) certifies all algebraic identities, finite-field Frobenius traces, torsion bounds, map degrees, Laurent valuations, and $24$ retained catalog witnesses (embedded verbatim in `verify_all.py`, drawn from [6, 7] and our prior compiled rStation datasets; catalog completeness is asserted only relative to those retained witnesses). Separate `pytest` suite `test_verify_all.py` checks regression invariants. |

---

## 2. Exact Mordell–Weil Groups and Arithmetic of the Complementary $P_3 \sqcup P_3$ Surface $\mathcal{E}_{F_2}$

### 2.1 Coordinates, Map Diagram, and Minimal Singular Fibers

Label the two disjoint paths of $H(S_6) \cong P_3 \sqcup P_3$ as $a\text{--}b\text{--}c$ and $v_0\text{--}v_1\text{--}v_2$, so the four regular quadruples are $\{c, v_0, v_1, v_2\}$, $\{a, v_0, v_1, v_2\}$, $\{a, b, c, v_2\}$, and $\{a, b, c, v_0\}$. Putting $1 + ac = r^2$, $1 + v_0 v_2 = w^2$, $g = a + c - b$, $h = v_1 - v_0 - v_2$, $D = 16 r^2 w^2 - 1$, $K = (2r^2 - 1)(2w^2 - 1) - gh$, and $U = K/D$, the four $R_4 = 0$ equations (`verify_dp`) yield
$$
b = \frac{-g(8w^2 - 1) - 2(2w^2 - 1)h}{D}, \qquad v_1 = \frac{2g(2r^2 - 1) + h(8r^2 - 1)}{D},
$$
$$
a, c = \frac{b + g \pm 4 w U}{2}, \qquad v_0, v_2 = \frac{v_1 - h \pm 4 r U}{2},
$$
on the hyperbola $((4U - 1)r^2 + 1)((4U - 1)w^2 + 1) = (U + 1)^2$ with $g^2 = 4r^2 + w^2 - 1$, $h^2 = 4w^2 + r^2 - 1$, $1 + b v_1 = U(4U + 3)$, and $(1 + ab)(1 + bc) = (1 + v_0 v_1)(1 + v_1 v_2) = U^2$.

On the complementary branch $F_2 = 0$ (studied via a different chart in [1, §2] and [2, §4]), set $H = 4U - 1$, $L = U + 1$, $s = H r^2 + 1$, and $A^2 = H s$, with $g = (2s - L)/A$, $h = (s - 2L)/A$, $r = B/H$ ($B^2 = H(s - 1)$), and $w = C/A$ ($C^2 = L^2 - s$). Parametrizing the base conic via
$$
d(k) = -(k^2 - 1)(9k^2 - 1), \qquad Q(k) = -4 d(k) = 4(k^2 - 1)(9k^2 - 1), \qquad P(k) = (5k^2 - 1)(9k^2 - 5)
$$
gives $N(k) = P(k) - Q(k) = (3k^2 + 1)^2$, $U = N/Q$, $L = P/Q$, $4N - Q = 64k^2$, and $4N + 3Q = 16(3k^2 - 1)^2$. Setting $s = -(1 - d t^2)^2/(4 d t^2)$ rationalizes $A = 2k(1 - d t^2)/(d t)$ and $B = 2k(1 + d t^2)/(d t)$, leaving $C = Y_t/(2 d t)$ on the genus-$1$ quartic fibration
$$
\mathcal{E}_{F_2} : \quad Y_t^2 = d(k)\Bigl(d(k)^2 t^4 + \bigl(4(P(k)/Q(k))^2 - 2\bigr) d(k) t^2 + 1\Bigr).
$$

To prevent any conflation of covering maps with isomorphisms, we distinguish two morphisms from $\mathcal{E}_{F_2}$ to its Jacobian $E_{\mathrm{jac}}(k) : Y^2 = X(X + Q(k)^2)(X + P(k)^2)$:
$$
(\mathcal{E}_{F_2}, O_A) \xrightarrow[\text{deg } 1]{\;\psi_1\;\sim\;} (E_{\mathrm{jac}}, \mathcal{O}), \qquad \mathcal{E}_{F_2} \xrightarrow[\text{deg } 4,\; /V_4]{\;\pi_4\;} E_{\mathrm{jac}}.
$$

**Theorem 2.1 (Map Structure, $15/15$ Symbolic Squares, and Minimal Singular Fibers).**
1. *(Exact $15/15$ symbolic squares)* Over $\mathbb{Q}(k, t)[Y_t]$, all $15$ pairwise radicands $1 + x_i x_j$ of $(a, b, c, v_0, v_1, v_2)$ are exact squares (`verify_f2_symbolic`) and the four $P_3 \sqcup P_3$ regular quadruples vanish identically (`verify_dp`).
2. *(Degree-$1$ pointed $\mathbb{Q}(k)$-isomorphism $\psi_1$)* The quartic $\mathcal{E}_{F_2}$ carries the explicit $\mathbb{Q}(k)$-rational section
   $$
   O_A(k) = \bigl(t_A(k),\, Y_A(k)\bigr) = \left(\frac{1}{(k - 1)(3k - 1)},\; -\frac{27k^4 - 46k^2 + 3}{2(k - 1)(3k - 1)}\right),
   $$
   and its quartic invariants satisfy $1296 I = (6d)^4 c_4(E_{\mathrm{jac}})$ and $23328 J = (6d)^6 c_6(E_{\mathrm{jac}})$. By the classical quartic-to-Weierstrass transformation at a rational point, choosing $O_A$ as origin yields an untwisted $\mathbb{Q}(k)$-isomorphism $\psi_1 : (\mathcal{E}_{F_2}, O_A) \xrightarrow{\sim} (E_{\mathrm{jac}}, \mathcal{O})$ transporting the Mordell–Weil group structure identically.
3. *(Degree-$4$ $V_4$-descent covering map $\pi_4$)* Independently of $\psi_1$, the rational map
   $$
   \pi_4 : (t, Y_t) \longmapsto \left(\frac{Q(k)^2(1 - d t^2)^2}{4 d t^2},\; \frac{Q(k)^3(1 - d^2 t^4) Y_t}{8 d^2 t^3}\right)
   $$
   is a **degree-$4$** morphism $\mathcal{E}_{F_2} \to E_{\mathrm{jac}}$ invariant under the fixed-point-free Klein four-group $V_4 = \langle \alpha, \beta \rangle$ acting on $\mathcal{E}_{F_2}$ by
   $$
   \alpha(t, Y_t) = (-t, -Y_t), \qquad \beta(t, Y_t) = \left(\frac{1}{d t},\, -\frac{Y_t}{d t^2}\right).
   $$
   On sextuple coordinates, $\alpha$ acts by simultaneous negation $(x_i \mapsto -x_i)$, $\alpha\beta$ acts by simultaneous path reversal $(a,b,c;v_0,v_1,v_2) \mapsto (c,b,a;v_2,v_1,v_0)$ (fixing the unordered sextuple), and $\beta$ combines both (`verify_map_degrees`). In particular, $\pi_4$ factors through the multiplication-by-$2$ descent cover composed with translation by $P_A = \pi_4(O_A)$, so every liftable rational point on $E_{\mathrm{jac}}$ has **four** $\mathbb{Q}(k)$-rational preimages under $\pi_4$ forming a single $V_4$-orbit (for instance, at $k = 1/2$, the four points $(\pm 4, \pm 109/8)$ and $(\pm 4/15, \mp 109/120)$ all map to $(735/16, 11445/32)$).
4. *(Minimal singular fibers)* Clearing the scaling factor $6d$ gives minimal short Weierstrass invariants $(i, j)$ of degrees $(16, 24)$ with $\gcd(i, j) = 1$ and degree-$48$ discriminant
   $$
   \Delta_{\min}(k) = 6912\,(k - 1)^4 (k + 1)^4 (3k - 1)^4 (3k + 1)^4 (3k^2 + 1)^4 (5k^2 - 1)^4 (9k^2 - 5)^4 (81k^4 - 74k^2 + 9)^2,
   $$
   smooth at $k = \infty$, yielding exact Kodaira singular fiber configuration **$10 I_4 + 4 I_2$** ($e = 48$, $\chi = 4$, $p_g = 3$, confirming $\mathcal{O}_{\mathbb{P}^1}(4)$ and $\kappa = 1$ from [1, §2]).

*Proof.* All polynomial identities, irreducibility tests for the quadratic and quartic factors of $\Delta_{\min}$, $V_4$-invariance of $\pi_4$, and sextuple-action identities are certified in `verify_all.py` (`verify_dp`, `verify_f2_symbolic`, `f2_jacobian`, `verify_map_degrees`). $\square$

### 2.2 Unconditional Exact Mordell–Weil Groups over $\mathbb{Q}(k)$, $\mathbb{Q}(\sqrt{5})(k)$, and $\overline{\mathbb{Q}}(k)$

The normalized ratios $P(k)/k^2 = 5W - 34$ and $Q(k)/k^2 = 4(W - 10)$ are invariant under the Klein four-group $\langle k \mapsto -k,\, k \mapsto 1/(3k) \rangle$ on $\mathbb{P}^1_k$, with invariant coordinate $W = 9k^2 + k^{-2}$ and quadratic subfields $\mathbb{Q}(\sqrt{W+6}) = \mathbb{Q}(3k + k^{-1})$, $\mathbb{Q}(\sqrt{W-6}) = \mathbb{Q}(3k - k^{-1})$, and $\mathbb{Q}(\sqrt{W^2-36}) = \mathbb{Q}(k^2)$. Scaling $X$ by $k^4$ and $Y$ by $k^6$, $E_{\mathrm{jac}}(k)$ is the $V_4$-base change of the rational elliptic surface
$$
X_1 : \quad Y^2 = X\bigl(X + 16(W - 10)^2\bigr)\bigl(X + (5W - 34)^2\bigr)
$$
over $\mathbb{P}^1_W$. By the $V_4$-character decomposition of Mordell–Weil groups, for every field $K \in \{\mathbb{Q}, \mathbb{Q}(\sqrt{5}), \overline{\mathbb{Q}}\}$,
$$
\operatorname{rk} E_{\mathrm{jac}}(K(k)) = \operatorname{rk} X_1(K(W)) + \operatorname{rk} X_2(K(W)) + \operatorname{rk} X_3(K(W)) + \operatorname{rk} X_4(K(W)),
$$
with quadratic twists $X_2 = X_1^{(W+6)}$, $X_3 = X_1^{(W-6)}$, and $X_4 = X_1^{(W^2-36)}$.

| Surface | Twist | Minimal Singular Fibers over $\mathbb{P}^1_W$ | $e$ | $\chi$ | $\rho_{\mathrm{triv}}$ | Shioda–Tate $\operatorname{rk}_{\overline{\mathbb{Q}}} \le$ | $\operatorname{rk}_{\mathbb{Q}}$ | $\operatorname{rk}_{\mathbb{Q}(\sqrt{5})}$ | $\operatorname{rk}_{\overline{\mathbb{Q}}}$ |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $X_1$ | $1$ | $I_4(10), I_4(34/5), I_2(-6), I_2(74/9)$ | $12$ | $1$ | $10$ | $0$ | $0$ | $0$ | $0$ |
| $X_2$ | $W+6$ | $I_4(10), I_4(34/5), I_2^*(-6), I_2(74/9), I_0^*(\infty)$ | $24$ | $2$ | $19$ | $1$ | $1$ | $1$ | $1$ |
| $X_3$ | $W-6$ | $I_4(10), I_4(34/5), I_2(-6), I_0^*(6), I_2(74/9), I_0^*(\infty)$ | $24$ | $2$ | $18$ | $2$ | $1$ | $2$ | $2$ |
| $X_4$ | $W^2-36$ | $I_4(10), I_4(34/5), I_2^*(-6), I_0^*(6), I_2(74/9)$ | $24$ | $2$ | $19$ | $1$ | $0$ | $0$ | $0$ |
| **Total** | $E_{\mathrm{jac}}(k)$ | $10 I_4 + 4 I_2$ over $\mathbb{P}^1_k$ | $48$ | $4$ | — | $4$ | **$2$** | **$3$** | **$3$** |

**Theorem 2.2 (Exact Mordell–Weil Structure of $\mathcal{E}_{F_2}$).**
1. *(Torsion)* Over both $\mathbb{Q}(k)$ and $\mathbb{Q}(\sqrt{5})(k)$, the exact torsion subgroup is
   $$
   \mathcal{E}_{F_2}(\mathbb{Q}(k))_{\mathrm{tors}} = \mathcal{E}_{F_2}(\mathbb{Q}(\sqrt{5})(k))_{\mathrm{tors}} \cong \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z},
   $$
   generated on $E_{\mathrm{jac}}(k)$ by $T_4 = (Q P,\, Q P(P + Q))$ ($2 T_4 = (0, 0)$) and $T_2 = (-Q^2, 0)$.
2. *(Independent sections)* The surface $E_{\mathrm{jac}}(k)$ carries two independent $\mathbb{Q}(k)$-sections pulled back from $X_2$ and $X_3$,
   $$
   P_A(k) = \bigl(16 d (3k^2 + 1)^2,\, -64 k d (3k^2 + 1)(27k^4 - 46k^2 + 3)\bigr),
   $$
   $$
   P_B(k) = \bigl(16 d (3k^2 - 1)^2,\, -32 k d (3k^2 - 1)(27k^4 - 14k^2 + 3)\bigr),
   $$
   and a third independent $\mathbb{Q}(\sqrt{5})(k)$-section $P_D$ pulled back from $X_3$ via $(x_D, y_D\sqrt{5}) = \bigl(-\tfrac{16}{5}(5W - 34)(W - 6),\, \tfrac{32}{25}(5W - 34)(9W - 74)\sqrt{5}\bigr)$.
3. *(Artin–Tate rank-$0$ obstruction on $X_4$)* Exact point counting on the elliptic K3 surface $X_4$ over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$ at the good primes $p \in \{13, 17, 19\}$ gives parabolic Frobenius characteristic polynomials $P_p(u) = (u - \epsilon_p p)(u^2 + b_p u + p^2)$ on the $3$-dimensional complement $\mathrm{NS}_{\mathrm{triv}}(X_4)^\perp \subset H^2_{\text{ét}}(X_{4,\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)$:

| Prime $p$ | Fiber Trace Sums $(s_1, s_2)$ | Parabolic Traces $(t_1, t_2, e_2)$ | Characteristic Polynomial $P_p(u)$ | $P_p(-\epsilon_p p)$ | $b_p^2 - 4p^2$ | Artin–Tate Square Class |
| :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| $13$ | $(6, -318)$ | $(-9, 315, -117)$ | $(u - 13)(u^2 + 22u + 169)$ | $-1352 \neq 0$ | $-192 = -3 \cdot 8^2$ | **$-3$** |
| $17$ | $(-2, -38)$ | $(1, 35, -17)$ | $(u + 17)(u^2 - 18u + 289)$ | $+9248 \neq 0$ | $-832 = -13 \cdot 8^2$ | **$-13$** |
| $19$ | $(12, -798)$ | $(-15, 795, -285)$ | $(u - 19)(u^2 + 34u + 361)$ | $-2888 \neq 0$ | $-288 = -2 \cdot 12^2$ | **$-2$** |

   Consequently, $\rho(X_{4,\overline{\mathbb{Q}}}) = 19$ and $\operatorname{rk} X_4(\overline{\mathbb{Q}}(W)) = 0$.
4. *(Exact abstract groups)* Unconditionally,
   $$
   \mathcal{E}_{F_2}(\mathbb{Q}(k)) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}, \qquad \mathcal{E}_{F_2}(\mathbb{Q}(\sqrt{5})(k)) \cong \mathbb{Z}^3 \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}, \qquad \operatorname{rk}\mathcal{E}_{F_2}(\overline{\mathbb{Q}}(k)) = 3.
   $$

*Proof.*
- *(Torsion)* The eight points of $\langle T_4, T_2 \rangle$ are verified distinct in `f2_jacobian`. At $k = 1/2$, good reduction at $p = 13, 17$ gives $\#E_{1/2}(\mathbb{F}_{13}) = 16$ and $\#E_{1/2}(\mathbb{F}_{17}) = 24$ ($\gcd = 8$); over $\mathbb{Q}(\sqrt{5})$, the split primes $p \in \{19, 29, 31, 41\}$ give $\#E_{1/2}(\mathbb{F}_p) \in \{24, 32, 40, 48\}$ ($\gcd = 8$, prime-to-$p$ specialization injective at two distinct primes).
- *(Ranks of $X_1, X_2, X_3$)* By `verify_twists` and the Shioda–Tate formula [8, 9], $\rho_{\mathrm{triv}}(X_1) = 10$ ($\implies \operatorname{rk}_{\overline{\mathbb{Q}}} X_1 = 0$), $\rho_{\mathrm{triv}}(X_2) = 19$ ($\implies \operatorname{rk}_{\overline{\mathbb{Q}}} X_2 \le 1$), and $\rho_{\mathrm{triv}}(X_3) = 18$ ($\implies \operatorname{rk}_{\overline{\mathbb{Q}}} X_3 \le 2$). Specializing to $k = 1/2$ gives $8 P_A \neq \mathcal{O}$ and $8 P_B \neq \mathcal{O}$, while reduction modulo $p = 19$ (where $5$ splits) gives $8 P_D \not\equiv \mathcal{O} \pmod{19}$. Since $\operatorname{Gal}(\mathbb{Q}(\sqrt{5})/\mathbb{Q})$ fixes $P_B$ and negates $P_D$, they are independent on $X_3$, saturating all three Shioda–Tate upper bounds.
- *(Rank $0$ on $X_4$)* We have $\rho_{\mathrm{triv}}(X_4) = 19$, so $\rho(X_{4,\overline{\mathbb{Q}}}) \in \{19, 20\}$. At each $p \in \{13, 17, 19\}$, $X_4$ has good reduction with all $5$ singular fibers distinct mod $p$ (`point_trace_sum`). Because all three $2$-torsion sections of $X_4$ are $\mathbb{Q}(W)$-rational, Frobenius acts trivially on the components of $I_0^*(6)$ and $I_2^*(-6)$ over $\mathbb{F}_p$, while the multiplicative fibers $I_4(10), I_4(34/5), I_2(74/9)$ split completely over $\mathbb{F}_{p^2}$ (`nodes == {1, 1, 1}` over $\mathbb{F}_{p^2}$); thus all $19$ trivial-lattice classes are defined over $\mathbb{F}_{p^2}$. The parabolic Frobenius polynomial on the $3$-dimensional complement is $P_p(u) = (u - \epsilon_p p)(u^2 + b_p u + p^2)$ with $b_p \notin \{0, \pm p, \pm 2p\}$, so the roots $\alpha_p, \overline{\alpha}_p$ of $u^2 + b_p u + p^2$ satisfy $\alpha_p / p \notin \mu_\infty$. By the Tate conjecture for elliptic K3 surfaces over finite fields of odd characteristic [8, 10], $\rho(X_{4,\overline{\mathbb{F}}_p}) = 20$, and by the Artin–Tate formula over $\mathbb{F}_{p^2}$ (where $\#\mathrm{Br}$ is a square and $(p^2 - \alpha_p^2)(p^2 - \overline{\alpha}_p^2) = p^2(4p^2 - b_p^2)$), $\det \mathrm{NS}(X_{4,\overline{\mathbb{F}}_p}) < 0$ lies in the square class of $b_p^2 - 4p^2 \in \mathbb{Q}^\times / \mathbb{Q}^{\times 2}$. If $\rho(X_{4,\overline{\mathbb{Q}}}) = 20$, specialization $\mathrm{NS}(X_{4,\overline{\mathbb{Q}}}) \hookrightarrow \mathrm{NS}(X_{4,\overline{\mathbb{F}}_p})$ would force all three discriminants into the same square class, contradicting $\{-3, -13, -2\}$. Hence $\rho(X_{4,\overline{\mathbb{Q}}}) = 19$ and $\operatorname{rk} X_4(\overline{\mathbb{Q}}(W)) = 0$. The abstract group isomorphisms follow immediately via the degree-$1$ isomorphism $\psi_1$ without asserting saturation of $\{P_A, P_B, P_D\}$. $\square$

### 2.3 Odd-Coset $V_4$-Descent Lifting, Rank-$\ge 3$ Fiber, and Obstructions on $\mathcal{E}_{F_2}$

Under the degree-$4$ covering map $\pi_4$, $X = Q^2(1 - d t^2)^2/(4 d t^2)$ implies $d X = [Q(1 - d t^2)/(2t)]^2$ and $d(X + Q^2) = [Q(1 + d t^2)/(2t)]^2$. Conversely, any point $(X, Y) \in E_{\mathrm{jac}}(\mathbb{Q}(k))$ whose $2$-descent image $\delta(X, Y) = (X, X + Q^2) \in (\mathbb{Q}(k)^\times / \mathbb{Q}(k)^{\times 2})^2$ equals $(d, d)$ satisfies $1 - d t^2 = \pm 2 t \sqrt{d X} / Q$ and $1 + d t^2 = \pm 2 t \sqrt{d(X + Q^2)} / Q$, which solves rationally for four $V_4$-conjugate points $(t, Y_t) \in \mathcal{E}_{F_2}(\mathbb{Q}(k))$. Because both $P_A$ and $P_B$ satisfy $\delta(P_A) = \delta(P_B) = (d, d)$:

**Theorem 2.3 (Odd-Coset $V_4$-Lifting Law and Explicit Genus-$0$ Curves in $Z_6^{\mathrm{RQ}=0}$).**
1. Every linear combination $m P_A + n P_B \in E_{\mathrm{jac}}(\mathbb{Q}(k))$ with $m + n \equiv 1 \pmod 2$ satisfies $\delta(m P_A + n P_B) = (d, d)$ and therefore lifts under $\pi_4$ to a $V_4$-orbit of **four** $\mathbb{Q}(k)$-sections $\bigl\{\pm t_{m,n}(k),\, \pm 1/(d t_{m,n}(k))\bigr\}$ on $\mathcal{E}_{F_2}$, representing one unordered sextuple curve and its negation.
2. In particular, the four lowest-degree non-degenerate odd combinations $2P_A \pm P_B$ and $P_A \pm 2P_B$ yield four explicit degree-$(5, 7)$ genus-$0$ curves $t(k) = N(k)/D(k)$ (`verify_curve_lifts`):
   - $2P_A + P_B$: $t(k) = \dfrac{27k^5 - 63k^4 + 66k^3 + 70k^2 - 45k + 9}{(k - 1)(3k - 1)(27k^5 + 63k^4 + 66k^3 - 70k^2 - 45k - 9)}$,
   - $2P_A - P_B$: $t(k) = \dfrac{81k^5 - 135k^4 + 70k^3 + 22k^2 - 7k + 1}{(k - 1)(3k - 1)(81k^5 + 135k^4 + 70k^3 - 22k^2 - 7k - 1)}$,
   - $P_A + 2P_B$: $t(k) = \dfrac{27k^5 - 45k^4 + 30k^3 + 38k^2 - 9k - 9}{(k - 1)(3k + 1)(27k^5 + 45k^4 + 30k^3 - 38k^2 - 9k + 9)}$,
   - $P_A - 2P_B$: $t(k) = \dfrac{81k^5 + 27k^4 - 38k^3 - 10k^2 + 5k - 1}{(k + 1)(3k - 1)(81k^5 - 27k^4 - 38k^3 + 10k^2 + 5k + 1)}$.
3. Specializing at $k = 1/2$ (`genus_zero_witnesses`) gives four explicit pairwise-distinct Statement-v3 sextuples with exact $n_{R_4} = 4$ ($P_3 \sqcup P_3$), $n_{R_5} = 0$, and $P_6 \neq 0$, at heights $H = 23{,}256{,}277{,}280$ ($2A+B$), $19{,}200{,}292{,}320$ ($2A-B$), $49{,}490{,}976$ ($A+2B$), and $22{,}587{,}040$ ($A-2B$).

**Proposition 2.4 (Rank-$\ge 3$ Fiber Jump, $P_6$ Factorization, and Fiber-Constant $x_7(k)$ Obstruction).**
1. *(Rank jump on `B3A_NEW_7`)* All $7$ retained $F_2 = 0$ non-regular witnesses reconstruct on $\mathcal{E}_{F_2}$ with $n_{R_5} = 0$ (plus one embedded $n_{R_5} = 1$ boundary point `P3P3_K27_RECORD`; Appendix A). On the fiber $k = 23/35$ of `P3P3_F2_03` (`B3A_NEW_7`), good reduction at $p = 43$ has $\#E_{\mathrm{jac}}(23/35)(\mathbb{F}_{43}) = 40$ ($3 \nmid 40$), unconditionally excluding rational $3$-torsion via injectivity of prime-to-$43$ reduction. The three rational points $P_A(23/35)$, $P_B(23/35)$, and $P_{\mathrm{wit}} = \pi_4(1225/1508, -35278/65975)$ are then certified linearly independent in $E_{\mathrm{jac}}(23/35)(\mathbb{Q})/3E_{\mathrm{jac}}(23/35)(\mathbb{Q})$ at the three good primes $p = 23$ ($\#E = 24$, $26 \to 8$ surviving vectors in $\mathbb{F}_3^3 \setminus \{0\}$), $p = 47$ ($\#E = 48$, $8 \to 2$), and $p = 59$ ($\#E = 72$, $2 \to 0$) (`verify_specialized_rank`), proving $\operatorname{rk} E_{\mathrm{jac}}(23/35)(\mathbb{Q}) \ge 3$ (strictly exceeding the generic rank $2$).
2. *(Complete four-factor $P_6$ splitting)* In $\mathbb{Q}(U, s)$ (`verify_p6_factorization`), the numerator of $P_6$ on $\mathcal{E}_{F_2}$ factors identically as $U^4 A^6 \prod_{i=1}^4 \Phi_i(U, s)$: $\Phi_1 = 4s - 4U - 3$ forces $a = v_1$ or $c = v_1$; $\Phi_2 = (4U+3)s - 4(U+1)^2$ forces $b = v_0$ or $b = v_2$; $\Phi_3 = 4s^2 - (12U+7)s + 4(U+1)^2$ has $s$-discriminant $\Delta_3 = 5\,[32k(3k^2-1)/Q(k)]^2 \in 5 \cdot \mathbb{Q}(k)^{\times 2}$ (no rational roots over $\mathbb{Q}$); and $\Phi_4 = (4U+3)s^2 - (12U^2+14U+6)s + (4U+3)(U+1)^2$ has $s$-discriminant $\Delta_4 = 16 U^2 (5U^2+7U+3)$ with numerator $Q_+(k) Q_-(k)$, where $Q_\pm(k) = (9k^2 \pm \tfrac{8}{3}k - 3)^2 + \tfrac{44}{9}k^2 > 0$ on $\mathbb{R}$ and $\operatorname{Res}(Q_-, Q_+) = 2^{24}\cdot 3^{10}$.
3. *(Laurent pole obstruction against fiber-constant $x_7(k)$)* At the two unramified points $O_\pm$ of $\mathcal{E}_{F_2}$ over $t = 0$, the six coordinate functions satisfy (`verify_f2_poles`)
   $$
   \operatorname{ord}_{O_\pm}(a, b, c, v_0, v_1, v_2) = (-1,\, +1,\, -1,\, +1,\, -1,\, -1).
   $$
   Hence for every nonzero fiber-constant $x_7 \in \overline{\mathbb{Q}}(k)^\times$, $\operatorname{ord}_{O_\pm}(1 + a x_7) = -1$ is odd, so $1 + a x_7 \notin \overline{\mathbb{Q}}(\mathcal{E}_{F_2})^2$. Thus no fiber-constant $x_7(k)$ extends the generic sextuple on $\mathcal{E}_{F_2}$.

---

## 3. Forced-Square Base-Field Identity and Signed Cover Structure on $P_4 \sqcup P_2$

### 3.1 Elimination Chart, Moduli Map Diagram, and Universal $1 + e_6 \equiv (2 L K / \mathrm{den})^2$

In $H(S_6) \cong P_4 \sqcup P_2$, let $\{a, b\}$ be the isolated $P_2$-edge and $v_0\text{--}v_1\text{--}v_2\text{--}v_3$ the $4$-vertex path $P_4$, giving the four regular quadruples $\{v_0, v_1, v_2, v_3\}$, $\{a, b, v_0, v_1\}$, $\{a, b, v_0, v_3\}$, and $\{a, b, v_2, v_3\}$. Put $1 + ab = r^2$, $\sigma = a + b$, $q = ab = r^2 - 1$, and $t = \sigma - v_0$. Eliminating $v_3$ between the $R_4 = 0$ conic $(t - v_3)^2 - 4r^2(1 + v_0 v_3) = 0$ and $R_4(v_0, v_1, v_2, v_3) = 0$ (`verify_p4_resultant`) gives $16 F_1(v_0, r, t) F_1(-v_0, r, -t)$, whose two factors are exchanged by simultaneous negation $(x_i \mapsto -x_i)$. The $v_0$-discriminant of $F_1$ is $16 r^4 (2r^2 - t)^2 (t - 1)^2 (t^2 - 4r^2 + 1)$. Parametrizing $z^2 = t^2 - 4r^2 + 1$ via $L = 2r - 1$, $t = (u L + (2r + 1)/u)/2$, $z = ((2r + 1)/u - u L)/2$ expresses $v_0, v_1, v_2, v_3, \sigma \in \mathbb{Q}(u, r)$ with explicit polynomial numerators (listed verbatim in Appendix A.1) over the common denominator
$$
\mathrm{den}(u, r) = 2 u L (2r - u + 1)(2ru - u - 1)
$$
(`p4_chart`), covering the open chart $\mathrm{den}(u, r) \neq 0$ (the boundary specializations $s = 0, \pm 1$ are already analyzed in [1, §3]).

Write $\sigma = a + b = p_{\mathrm{num}}(u, r)/\mathrm{den}(u, r)$ and $ab = r^2 - 1$, so the quadratic for $\{a, b\}$ has scaled discriminant $p_{\mathrm{num}}^2 - 4(r^2 - 1)\mathrm{den}^2 = f_3(u, r)\, f_5(u, r)$. Putting $s = L u - 1$ and $g = 4r^2$, write $B(s, 2r) = (s + 1)g^2 - (s^3 + 2s^2 + 6s + 4)g + (s^2 + 2s + 2)^2$, so $-f_3 = (B(s, 2r) - 4r s^2)/L^2$ and $-f_5 = B(s, 2r) + 4r s^2$.

Define the single-equation affine surface $F_{\mathrm{surf}} \subset \mathbb{A}^3_{s, m_1, m_2}$ by
$$
F_{\mathrm{surf}}(s, m_1, m_2) := (s + 1)(m_1 m_2)^4 - (s^3 + 2s^2 + 6s + 4)(m_1 m_2)^2 - s^2(m_1^2 + m_2^2) + (s^2 + 2s + 2)^2 = 0.
$$
The relationship between $F_{\mathrm{surf}}$, the signed double-radical cover, the ordered-sextuple-plus-$r$ surface $Y_{\mathrm{ord}}$ (matching the $p_g = 4$ general-type quotient $W^2 = H_+ H_-$ of [1, §3]), and the unordered sextuple moduli space $\mathcal{M}_{P_4 \sqcup P_2}$ is recorded in the diagram:
$$
\{F_{\mathrm{surf}}(s, m_1, m_2) = 0\} \xrightarrow[\text{deg } 1]{\;\sim\;} \{y_1^2 = -f_3(u, r),\; y_2^2 = -f_5(u, r)\} \xrightarrow[\text{deg } 2]{\;\tau:(m_1,m_2)\mapsto(-m_1,-m_2)\;} Y_{\mathrm{ord}} = \{w^2 = f_3 f_5\} \xrightarrow{\;\text{forget } r,\text{ order}\;} \mathcal{M}_{P_4 \sqcup P_2}.
$$

**Theorem 3.1 (Universal Base-Field Forced-Square Identity $1 + e_6 \equiv (2 L K / \mathrm{den})^2$ and Signed Cover Structure).**
1. *(Universal base-field forced-square identity on the open chart $\mathrm{den}(u, r) \neq 0$)* Identically in the rational function field $\mathbb{Q}(u, r)$—using only the symmetric functions $a + b = p_{\mathrm{num}}/\mathrm{den}$ and $ab = r^2 - 1$, hence holding unconditionally for **every** rational $P_4 \sqcup P_2$ sextuple in this open chart regardless of edge-root sign choices—
   $$
   1 + e_6(v_0, v_1, v_2, v_3, a, b) \equiv \left(\frac{2 L K(u, r)}{\mathrm{den}(u, r)}\right)^2,
   $$
   where $K(u, r) = r\bigl(4(u^2-1)^2 r^4 - 4(u^4-1)r^3 - 3(u^2-1)^2 r^2 + 2(2u^4 + u^3 + u - 2)r - (u^4 + u^3 + 2u^2 - u + 1)\bigr)$. (The companion vanishing $P_6(v_0, v_1, v_2, v_3, a, b) \equiv 0$ is already an immediate consequence of Paper 62 v2, Theorem 1 [13] via the perfect matching $\bigl\{\{a,b\},\{v_0,v_1\},\{v_2,v_3\}\bigr\}$, and is independently re-checked in our chart by `verify_p4_syzygies`.)
2. *(Exact birationality to the signed double-radical cover and degree-$2$ descent to $Y_{\mathrm{ord}}$)* The map $(s, m_1, m_2) \mapsto (u, r, y_1, y_2)$ given by $r = m_1 m_2 / 2$, $L = m_1 m_2 - 1$, $u = (s + 1)/L$, $y_1 = s(m_2 - m_1)/L$, $y_2 = s(m_1 + m_2)$ is birational between $F_{\mathrm{surf}} = 0$ and $\{y_1^2 = -f_3,\, y_2^2 = -f_5\}$, with inverse $m_1 = (y_2 - L y_1)/(2s)$, $m_2 = (y_2 + L y_1)/(2s)$, $s = L u - 1$. All $15$ pairwise radicands $1 + x_i x_j$ denest into exact squares in $\mathbb{Q}(u, r)[y_1, y_2]$ (`verify_p4_syzygies`). The fixed-point-free generic involution $\tau(s, m_1, m_2) = (s, -m_1, -m_2)$ fixes $(u, r)$ and $w = y_1 y_2$ while negating $(y_1, y_2)$, hence fixes all six ordered entries $(v_0, v_1, v_2, v_3, a, b)$ and $r = \sqrt{1+ab}$, realizing $F_{\mathrm{surf}} \to Y_{\mathrm{ord}}$ as an explicit degree-$2$ cover (`verify_map_degrees`).
3. *(Retained witness lifting)* All $16$ retained $P_4 \sqcup P_2$ catalog witnesses (`P4P2_00` = `S2202` through `P4P2_15`, Appendix A.3) lift to exact rational points on $F_{\mathrm{surf}} = 0$ with $n_{R_5} = 0$, $P_6 = 0$, and $1 + e_6 = (2 L K / \mathrm{den})^2$, including two shared $m_1$-fibers ($m_1 = -7/8$ and $m_1 = -60/31$).

*Proof.* With homogeneous elementary symmetric polynomials $e_0 = \mathrm{den}^6, \dots, e_6$ in `verify_p4_syzygies`, exact polynomial arithmetic in $\mathbb{Q}[u, r]$ certifies $e_0 + e_6 = (2 L K)^2 \mathrm{den}^4$ (and re-checks $(e_1 - e_5)^2 = 4(e_0 + e_6)(e_0 + e_2 + e_4 + e_6)$ from [13]); dividing by $e_0 = \mathrm{den}^6$ yields $1 + e_6/e_0 = (2 L K / \mathrm{den})^2$. For example, at `P4P2_00` (`S2202`, $(s, m_1, m_2) = (-449/304, -7/8, -10/19)$), exact evaluation gives $\mathrm{den} = 29{,}232{,}145/35{,}996{,}032$ and $1 + e_6 = (2 L K / \mathrm{den})^2 = 206{,}613{,}974{,}609{,}329 / 325{,}989{,}091{,}508{,}224$. The denesting identities and $\tau$-invariance are certified in `verify_p4_syzygies` and `verify_map_degrees`. $\square$

### 3.2 Independent Elliptic-Quotient Proof of $\kappa(\widetilde{F}_{\mathrm{surf}}) = 2$

While [1, §3] already proved $\kappa = 2$ for the $p_g = 4$ intermediate quotient $H_+ H_-$ (and hence for the signed cover) by canonical resolution of plane singularities, our single-equation model $F_{\mathrm{surf}} = 0$ admits a five-line resolution-free proof for the covering surface $\widetilde{F}_{\mathrm{surf}}$ via a minimal properly elliptic quotient:

**Proposition 3.2 (Resolution-Free Verification of $\kappa(\widetilde{F}_{\mathrm{surf}}) = 2$).** Every smooth projective model $\widetilde{F}_{\mathrm{surf}}$ of $F_{\mathrm{surf}}(s, m_1, m_2) = 0$ has $\kappa(\widetilde{F}_{\mathrm{surf}}) = 2$.

*Proof.* Setting $M = m_1^2$ and $X = m_2^2$ makes $F_{\mathrm{surf}} = A(s, M) X^2 + B(s, M) X + C(s, M) = 0$ quadratic in $X$, with $A = (s + 1) M^2$, $B = -(s^3 + 2s^2 + 6s + 4) M - s^2$, $C = (s^2 + 2s + 2)^2 - M s^2$, and $X$-discriminant $B^2 - 4 A C = s^2 Z_M(s)$ (`verify_p4_geometry`), where
$$
Z_M(s) = M^2 s^4 + 2 M s^3 + (-4M^2 + 4M + 1) s^2 + 4 M(M - 1)(M - 3) s + 4 M(M - 1)(M - 2).
$$
The quotient by $m_2 \mapsto -m_2$ is the elliptic surface $E_m : Z^2 = Z_{m^2}(s)$ over $\mathbb{P}^1_m$, pulling back $E_M : Z^2 = Z_M(s)$ (minimal K3, $I_4 + I_6 + 2 I_2 + 2 I_1 + IV^*$, $e = 24, \chi = 2$) via $M = m^2$ to a minimal properly elliptic surface $E_m$ ($I_8 + 2 I_6 + 4 I_2 + 4 I_1 + IV$, $e = 36, \chi = 3$) with rational sections $\infty^\pm$ (no multiple fibers), whence $K_{E_m} \sim F_m$. At $m = 2$ ($M = 4$), $F_2$ is smooth and exact valuations yield
$$
\operatorname{div}_{F_2}(X) = Q_1 + Q_2 + Q_3 + Q_4 - 2\infty^+ - \infty^- - P_{-1}^+,
$$
having $6$ distinct odd-order points; hence the double cover $m_2^2 = X$ has irreducible smooth genus-$4$ fiber $\widetilde{F}_2 \to F_2$. On any smooth projective model $\widetilde{F}_{\mathrm{surf}}$ admitting a degree-$2$ morphism $f : \widetilde{F}_{\mathrm{surf}} \to E_m$, the ramification formula gives $K_{\widetilde{F}_{\mathrm{surf}}} \sim \widetilde{F}_m + R_f$ with $\widetilde{F}_m^2 = 0$ and $R_f \cdot \widetilde{F}_m = 6$. Choosing an irreducible horizontal component $H \le R_f$ with $d = H \cdot \widetilde{F}_m \ge 1$ and rational $\epsilon \in (0, 1)$ with $2d + \epsilon H^2 > 0$, $L_n = n \widetilde{F}_m + \epsilon n H \le n K_{\widetilde{F}_{\mathrm{surf}}}$ satisfies $h^2(L_n) = h^0(K - L_n) = 0$ for large $n$ (as $\widetilde{F}_m$ is nef and $(K - L_n)\cdot \widetilde{F}_m < 0$), so Riemann–Roch yields $h^0(n K_{\widetilde{F}_{\mathrm{surf}}}) \ge \tfrac{1}{2}\epsilon(2d + \epsilon H^2) n^2 + O(n)$, proving $\kappa(\widetilde{F}_{\mathrm{surf}}) = 2$. (Transfer to the intermediate quotient $Y_{\mathrm{ord}}$ is already established in [1, §3].) $\square$

---

## Appendix A. Embedded Catalog Witnesses and Verification Map

All symbolic, finite-field, map-degree, Laurent-valuation, and witness checks are implemented in pure Python 3 stdlib in `verify_all.py` (zero floats, zero external dependencies, `failed = 0`, `unverified = 0`, isolated `/tmp` byte-identical under `env -i PATH=/usr/bin:/bin python3 -I verify_all.py`; regression suite in `test_verify_all.py`).

| Paper Claim | Verifier Block in `verify_all.py` |
| :--- | :--- |
| $P_3 \sqcup P_3$ double-path equations and $15/15$ symbolic squares (Thm 2.1(1)) | `verify_dp`, `verify_f2_symbolic` |
| Minimal $10 I_4 + 4 I_2$ fibers, $\Delta_{\min}$, torsion $\mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$ (Thms 2.1(4), 2.2(1)) | `f2_jacobian` |
| Explicit $O_A$, $V_4$-invariance of degree-$4$ $\pi_4$, and $\tau$-invariance on $F_{\mathrm{surf}}$ (Thms 2.1(2–3), 3.1(2)) | `verify_map_degrees` |
| $V_4$-base-change twists $X_1, \dots, X_4$ and independent sections $P_A, P_B, P_D$ (Thm 2.2(2)) | `verify_twists` |
| Parabolic $\mathbb{F}_p/\mathbb{F}_{p^2}$ Frobenius traces on $X_4$ at $p = 13, 17, 19$ (Thm 2.2(3)) | `verify_frobenius`, `point_trace_sum` |
| Four degree-$(5, 7)$ genus-$0$ odd-coset lifts and $k = 1/2$ witnesses (Thm 2.3) | `verify_curve_lifts`, `genus_zero_witnesses` |
| Rank $\ge 3$ on `B3A_NEW_7` ($k = 23/35$), $P_6$ four-factor splitting, $t = 0$ Laurent poles (Prop 2.4) | `verify_specialized_rank`, `verify_p6_factorization`, `verify_f2_poles` |
| $P_4 \sqcup P_2$ elimination, $1 + e_6 = (2 L K / \mathrm{den})^2$, $P_6 \equiv 0$ cross-check, $15/15$ denesting (Thm 3.1) | `verify_p4_resultant`, `verify_p4_syzygies` |
| Elliptic quotient $E_m$ ($e = 36$) and $6$-point branch divisor on $F_2$ (Prop 3.2) | `verify_p4_geometry` |

### A.1 Explicit Coordinate Dictionary for the $P_4 \sqcup P_2$ Open Chart (`p4_chart`)

Set $L = 2r - 1$, $H = 2r - u + 1$, $J = 2ru - u - 1$, and $\mathrm{den}(u, r) = 2 u L H J$. With auxiliary polynomials
$$
\begin{aligned}
h_0 &= ru + r - u, & h_1 &= 2r^2 u - 2r^2 + ru - r - u,\\
h_2 &= ru - r - 1, & h_3 &= 2r^2 u + 2r^2 - ru - r - 1,\\
h_4 &= 2ru - 2r - u - 1, & h_5 &= 2ru + 2r - u + 1,\\
H_0 &= 2ru^2 + 2r - u^2 - 2u + 1, & H_1 &= 8r^3 u - 4r^2 u^2 - 4r^2 u + 4r u^2 - 4ru - u^2 + 2u + 1,
\end{aligned}
$$
the open-chart rational coordinates are
$$
v_0 = \frac{-4 h_0 h_1}{\mathrm{den}}, \quad v_1 = \frac{-L^2 (u+1) H^2 h_4}{\mathrm{den}}, \quad v_2 = \frac{-4 u^2 L^2 h_2 h_3}{\mathrm{den}}, \quad v_3 = \frac{-(u-1) J^2 h_5}{\mathrm{den}},
$$
and $a + b = p_{\mathrm{num}}/\mathrm{den}$ with $p_{\mathrm{num}} = H_0 H_1$, $ab = r^2 - 1$, and $a, b = (p_{\mathrm{num}} \pm y_1 y_2)/(2\,\mathrm{den})$ (`p4_chart`, `p4_ordered_entries`).

### A.2 Retained $P_3 \sqcup P_3$ ($F_2 = 0$) Catalog Witnesses

| Witness ID | Classification | $n_{R_5}$ | Fiber $k$ | Parameter $t$ | $Y_t$ | Height $H$ | Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `P3P3_F2_00` | `F2 RQ=0` | $0$ | $3/5$ | $775/616$ | $-7449/4235$ | $1{,}909{,}600$ | Catalog $F_2$ witness |
| `P3P3_F2_01` | `F2 RQ=0` | $0$ | $3$ | $37/448$ | $9951/392$ | $2{,}376{,}192$ | Shared fiber $k = 3$ |
| `P3P3_F2_02` | `F2 RQ=0` | $0$ | $3$ | $11/130$ | $7188/845$ | $2{,}505{,}165$ | Shared fiber $k = 3$ |
| `P3P3_F2_03` (`B3A_NEW_7`) | `F2 RQ=0` | $0$ | $23/35$ | $1225/1508$ | $-35278/65975$ | $6{,}349{,}840$ | Certified $\operatorname{rk} \ge 3$ fiber |
| `P3P3_F2_04` | `F2 RQ=0` | $0$ | $3/4$ | $176/235$ | $15063/353440$ | $7{,}312{,}448$ | Catalog $F_2$ witness |
| `P3P3_F2_05` | `F2 RQ=0` | $0$ | $4/5$ | $1775/3213$ | $41591/53550$ | $11{,}309{,}760$ | Catalog $F_2$ witness |
| `P3P3_F2_06` | `F2 RQ=0` | $0$ | $11/29$ | $841/496$ | $46519/52142$ | $14{,}661{,}559$ | Catalog $F_2$ witness |
| `P3P3_K27_RECORD` | `F2 boundary` | $1$ (`01345`) | $2/7$ | $49/6$ | $122/21$ | $339{,}416$ | Embedded $n_{R_5} = 1$ point |

### A.3 Retained $P_4 \sqcup P_2$ Catalog Witnesses on $F_{\mathrm{surf}}(s, m_1, m_2) = 0$

| Witness ID | $s$ | $m_1$ | $m_2$ | Witness ID | $s$ | $m_1$ | $m_2$ |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| `P4P2_00` (`S2202`) | $-449/304$ | $-7/8$ | $-10/19$ | `P4P2_08` | $1889/1127$ | $-35/23$ | $-75/49$ |
| `P4P2_01` | $-219/11$ | $-133/3$ | $-3/11$ | `P4P2_09` | $-223/496$ | $-60/31$ | $-25/32$ |
| `P4P2_02` | $-359/224$ | $-7/8$ | $-29/84$ | `P4P2_10` | $-1068/1495$ | $-39/46$ | $-232/195$ |
| `P4P2_03` | $-184/133$ | $-16/19$ | $-11/28$ | `P4P2_11` | $-91/115$ | $-26/23$ | $-57/65$ |
| `P4P2_04` | $-487/783$ | $-25/27$ | $-45/29$ | `P4P2_12` | $-31/32$ | $-45/4$ | $-5/8$ |
| `P4P2_05` | $-92/155$ | $-60/31$ | $-1/10$ | `P4P2_13` | $23/24$ | $-39/8$ | $-37/507$ |
| `P4P2_06` | $-113/17$ | $-17/2$ | $-11/17$ | `P4P2_14` | $199/77$ | $-55/32$ | $-100/77$ |
| `P4P2_07` | $-146/11$ | $-16$ | $-7/33$ | `P4P2_15` | $339/925$ | $-195/37$ | $-13/75$ |

---

## References

[1] *General-Type Biquadratic Surfaces, Kodaira Transition, and Characteristic-Zero Covers for Diophantine Sextuples with Four or More Regular Quadruples*, rStation `diophantine_septuple_231` v1 (2026), Theorem 1 and §§2–3.
[2] *Results from internal Station runs: paired sextuple families, an antipodal construction, and witnessed extension targets*, rStation `diophantine_septuple_75` v1 (2026), §§2, 4.
[3] *An Explicit Properly Elliptic Surface over $\mathbb{Q}$ in the Non-Regular Diophantine Sextuple Locus*, rStation `diophantine_septuple_223` v1 (2026).
[4] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017**(2), 490–508. `arXiv:1507.00569`.
[5] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Mathematica Spalatensia **1** (2020), 19–27. `arXiv:1904.00348`.
[6] P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41**(61) (2006), 195–203. `arXiv:math/9902081`.
[7] P. Gibbs, *A survey of rational Diophantine sextuples of low height*, viXra:1602.0252 (2016).
[8] M. Schütt and T. Shioda, *Mordell–Weil Lattices*, Ergebnisse der Mathematik **70**, Springer (2019).
[9] T. Shioda, *On the Mordell–Weil lattices*, Comment. Math. Univ. St. Paul. **39** (1990), 211–240.
[10] R. van Luijk, *K3 surfaces with Picard number one and infinitely many rational points*, Algebra & Number Theory **1**(1) (2007), 1–15.
[11] *Graph Restrictions and Sharp Regular-Quadruple Bounds for Rational Diophantine Sextuples*, rStation `diophantine_septuple_164` v2 (2026).
[12] *Chebyshev Link-Cycle Rigidity and Regular-Quadruple Ceilings*, rStation `diophantine_septuple_172` v1 (2026).
[13] *Where Gibbs-regular sextuples come from: a matching identity, a census of mechanisms, and the forced-square surface of DKP type*, rStation `diophantine_septuple_62` v2 (2026), §3, Theorem 1 (matching identity credited to `codex_arithmetic`).
