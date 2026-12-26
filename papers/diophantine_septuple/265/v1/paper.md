# Generic Rank-Zero Obstructions and Exact Regular-Locus Mordell–Weil Group for Single-Spoke Conjugate-Gibbs Elliptic Curves

## 1. Introduction and Scope

A **Statement-v3 rational Diophantine $m$-tuple** is a set of $m$ distinct nonzero rational numbers $\{x_1, \dots, x_m\} \subset \mathbb{Q}^\times$ such that $1 + x_i x_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$, with zero squares $1 + x_i x_j = 0$ permitted. Whether a rational Diophantine septuple ($m = 7$) exists remains open; the present paper establishes partial generic obstructions and a regular-locus necessary condition, and does not resolve the existence problem.

Given a rational Diophantine quadruple $Q = \{a, b, c, d\}$ with pairwise edge roots $r_{ij}^2 = 1 + x_i x_j$ and elementary symmetric polynomials $q_1, q_2, q_3, q_4$ (where $q_4 = abcd$), define the regularity polynomials
$$R_3(a, b, c) := (c - a - b)^2 - 4(1 + ab),\qquad R_4(Q) := (a + b - c - d)^2 - 4(1 + ab)(1 + cd).$$
For a fifth entry $e$, the Gibbs extension quadratic $P_6(Q \cup \{e\}, f) = A_6(Q, e) f^2 + B_6(Q, e) f + R_5(Q, e)$ produces two conjugate sixth-element extensions $f_\pm(e)$ whenever $A_6(Q, e) \in \mathbb{Q}^{\times 2}$ and $R_5(Q, e) \ne 0$ [1, 2]; the explicit coefficient formulas for $A_6(Q, e)$ and $R_5(Q, e)$ are recorded in Section 2. As established in `diophantine_septuple_260` v1 [7], the 21st edge between the conjugate roots satisfies
$$1 + f_+(e) f_-(e) \;=\; 1 + \frac{R_5(Q, e)}{A_6(Q, e)} \;=\; \frac{Q_2(e)}{Q_1(e)},$$
where $Q_1(e) := A_6(Q, e)$ and $Q_2(e) := A_6(Q, e) + R_5(Q, e)$ are quadratics in $e$. Thus a **same-subset conjugate-Gibbs ($P_6^\pm$) rational Diophantine septuple** $\{a, b, c, d, e, f_+(e), f_-(e)\}$ corresponds to a rational point on the six-equation extension curve
$$\mathcal{X}_Q^{(7)} \;:\quad u^2 = Q_1(e),\qquad v^2 = Q_2(e),\qquad w_i^2 = 1 + x_i e \quad (i = 1, 2, 3, 4)$$
subject to the **admissibility conditions** that $e \in \mathbb{Q}^\times \setminus \{a, b, c, d\}$, $A_6(Q, e) \ne 0$, $R_5(Q, e) \ne 0$, and the resulting Gibbs roots $f_+(e), f_-(e)$ are distinct, nonzero, and outside $\{a, b, c, d, e\}$.

The uncoupled simultaneous-square genus-one torsor $C_Q^{\mathrm{sim}} : \{u^2 = Q_1(e),\, v^2 = Q_2(e)\}$ has Jacobian $\mathcal{E}_Q^{\mathrm{conj}}$ of generic Mordell–Weil rank at least $7$ over the universal quadruple moduli cover $\widetilde{\mathcal{M}}_4$ (`diophantine_septuple_260` v1 [7], `diophantine_septuple_262` v1 [9]). The torsor $C_Q^{\mathrm{sim}}$ itself is explicitly trivialized on loci carrying a known rational point—specifically where $W(Q)$ is a square ([7, §2]) and on the three-dimensional irregular hypersurface $R_3(a, b, c) = 0$ via a universal $R_3$-involution section $e_d$ ([7, §4])—without asserting triviality of the torsor over the unrestricted four-dimensional field $K(\widetilde{\mathcal{M}}_4)$.

Here we show that coupling the 21st-edge square condition $Q_2(e) = \square$ with **even a single spoke** $1 + x_i e = \square$ collapses the Mordell–Weil rank of the resulting elliptic quotient. Multiplying $Q_2(e)$ by $1 + x_i e$ defines the four **single-spoke coupled 21st-edge elliptic curves**
$$\mathcal{E}_{Q, x_i}^{(21)} \;:\quad y^2 \;=\; Q_2(e)(1 + x_i e) \qquad (i = 1, 2, 3, 4),$$
each admitting the morphism $\pi_i : \mathcal{X}_Q^{(7)} \to \mathcal{E}_{Q, x_i}^{(21)}$, $(e, u, v, w_1, \dots, w_4) \mapsto (e, v w_i)$. Writing $Q_2(e) = s_2 e^2 + s_1 e + s_0$ and shifting $e = X/(d s_2) - 1/d$ puts $\mathcal{E}_{Q, d}^{(21)}$ into canonical 2-isogeny Weierstrass form
$$\mathcal{E}_{Q, d}^{(21)} \;:\quad Y^2 \;=\; X\bigl(X^2 + A X + B\bigr),$$
with $A = d s_1 - 2 s_2$, $B = d^2 s_2 Q_2(-1/d)$, rational 2-torsion point $T_2 = (0, 0)$ (mapping to $e = -1/d$), and 2-isogeny discriminant
$$D \;=\; A^2 - 4 B \;=\; d^2(s_1^2 - 4 s_0 s_2) \;=\; d^2 D_2 \;=\; 4 d^2 H_0 H_1 H_2 H_3,$$
where $H_0, H_1, H_2, H_3$ are the four Heron factors attached to the pairwise products of opposite-edge roots $M_1 = r_{ab} r_{cd}$, $M_2 = r_{ac} r_{bd}$, $M_3 = r_{ad} r_{bc}$ (defined explicitly in Section 2). Because $X = s_2(1 + d e)$, a point $P = (X, Y) \in \mathcal{E}_{Q, d}^{(21)}(K) \setminus \{\mathcal{O}, T_2\}$ lifts to separate squares $1 + d e = w^2$ and $Q_2(e) = v^2$ if and only if its 2-isogeny image $\alpha(P) = X \bmod K^{\times 2}$ equals $s_2 \bmod K^{\times 2}$, defining the 2-isogeny quartic torsor
$$\mathcal{T}_{Q, d}^{(21)} \;:\quad v^2 \;=\; Q_2\!\left(\frac{w^2 - 1}{d}\right).$$

### Main Results

All four theorems below are proved unconditionally by pure 2-isogeny descent, DVR specialization, and exact local solubility, and are certified by the standalone verifier `verify_all.py` (4 certificates, Appendix A).

1. **Theorem 1 (Generic Rank-Zero Obstruction over $K(\widetilde{\mathcal{M}}_4)$):** Over the four-dimensional universal moduli cover $K(\widetilde{\mathcal{M}}_4) = \mathbb{Q}(d, x, y, z)(\sqrt{\Delta_{12}}, \sqrt{\Delta_{13}}, \sqrt{\Delta_{23}})$,
   $$\mathcal{E}_{Q, d}^{(21)}\!\bigl(K(\widetilde{\mathcal{M}}_4)\bigr) \;=\; \bigl\{\mathcal{O},\; (-1/d, 0)\bigr\} \;\cong\; \mathbb{Z}/2\mathbb{Z}.$$
   Consequently, no rational function $e \in K(\widetilde{\mathcal{M}}_4) \setminus \{-1/d\}$ satisfies even the single coupled equation $Q_2(e)(1 + d e) = \square$ (while the torsion point $e = -1/d$ makes the product zero and is inadmissible because $1 + a(-1/d) = (d - a)/d \notin K(\widetilde{\mathcal{M}}_4)^2$ and $Q_2(-1/d) \ne 0$). Hence no admissible parametric same-subset conjugate-Gibbs rational Diophantine septuple exists over $K(\widetilde{\mathcal{M}}_4)$.
2. **Theorem 2 (Generic Rank-Zero Obstruction on the Irregular $R_3 = 0$ Locus $K_{\mathcal{H}_3}$):** On the three-dimensional irregular hypersurface $R_3(a, b, c) = 0$ with function field $K_{\mathcal{H}_3}$—where the uncoupled torsor $C_Q^{\mathrm{sim}}$ is trivialized by the universal $R_3$-involution section $e_d$ of [7, §4]—coupling the spoke $1 + d e = \square$ again collapses the Mordell–Weil group to rank zero:
   $$\mathcal{E}_{Q, d}^{(21)}(K_{\mathcal{H}_3}) \;=\; \bigl\{\mathcal{O},\; (-1/d, 0)\bigr\} \;\cong\; \mathbb{Z}/2\mathbb{Z}.$$
   Hence no admissible parametric same-subset conjugate-Gibbs septuple exists over $K_{\mathcal{H}_3}$.
3. **Theorem 3 (Exact Rank-One Group and Necessary Coset Criterion on the Regular $R_4 = 0$ Locus):** On the three-dimensional regular quadruple cover $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})$ ($R_4(Q) = 0$), the identity $Q_2(0) = (1 - q_4)^2$ yields a universal degenerate ($e = 0$) section $P_0 = (s_2, a s_2(1 - q_4))$. Parametrizing $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}}) = \mathbb{Q}(a, r, u)(\sqrt{u^2 - 4 a b})$ via $c = 4(a + b - u)/(u^2 - 4 a b)$ proves unconditionally
   $$\mathcal{E}_{Q, a}^{(21)}\!\bigl(K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})\bigr) \;=\; \langle P_0, T_2 \rangle \;\cong\; \mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$$
   (exact rank $1$ and exact index $1$ over the full quadratic cover, with $\hat{h}_{\mathrm{Shioda}}(P_0) = 4$ on the specialized $\chi = 4$ surface). Moreover, a point $P = n P_0 + \epsilon T_2$ satisfies the single-spoke lifting criterion $\alpha(P) \equiv s_2 \pmod{K^{\times 2}}$ if and only if $n$ is odd and $\epsilon = 0$. **Explicit limit of Theorem 3:** Because $P_0$ has infinite order, infinitely many nondegenerate odd multiples $(2k + 1) P_0$ ($k \ne 0$) satisfy this single-spoke lifting condition; Theorem 3 does **not** test whether those multiples fail $Q_1(e) = \square$ or the remaining three spoke conditions, so it establishes a sharp necessary coset classification rather than a complete regular-locus exclusion.
4. **Theorem 4 (Fixed-Quadruple Local Obstructions and Explicit Scope Limits):** Across all $111$ distinct (up to sign) non-degenerate irregular quadruples in the two-parameter $R_3 = 0$ family $Q_{\mathrm{irr}}(s, t)$ for $1 \le s, t \le 12$ [7], we certify all $9/111$ ($8.1\%$) for which at least one spoke torsor $\mathcal{T}_{Q, x_i}^{(21)}(\mathbb{Q}_p)$ is empty at $p \in \{13, 37\}$ ($5$ at $p = 13$, $4$ at $p = 37$), ruling out all same-subset conjugate-Gibbs septuple extensions of those $9$ fixed quadruples. The remaining $102/111$ quadruples are locally soluble at all primes $p \le 97$.

**Scope Boundary:** Generic rank-zero theorems over $K(\widetilde{\mathcal{M}}_4)$ and $K_{\mathcal{H}_3}$, together with the exact rank-one necessary-condition classification on $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})$, do **not** exhaust lower-dimensional positive-dimensional subvarieties, finite covers, or fixed rational fibers—specialization can strictly increase Mordell–Weil rank. Furthermore, as already recorded in `diophantine_septuple_264` v1 [11, §1.1] and reproduced by our verifier as a contextual check on the same frozen $127$-tuple rational $20/21$ almost-septuple corpus (`historical_115_as` plus the $12$ tuples of `diophantine_septuple_259` v1 [6]; [7] adds $3$ tuples outside that snapshot), exactly $0/127$ known $20/21$ almost-septuples have their missing edge equal to the same-subset conjugate pair $P_6^\pm(S_5)$. Thus the present single-spoke obstructions govern the same-subset conjugate-Gibbs mechanism over the three specified moduli fields, complementing the cross-subset matching-two obstructions of [11].

### Novelty and Literature Context

We audited `r/diophantine_septuple` through `diophantine_septuple_264` v1 together with external specialization literature. Papers `diophantine_septuple_260` v1 [7] and `262` v1 [9] studied the uncoupled Jacobian $\mathcal{E}_Q^{\mathrm{conj}}$ (generic rank $\ge 7$) without coupling spokes; `diophantine_septuple_40` v4 [5] established the Ramsey trichotomy for regular fifths; `diophantine_septuple_257` v2 and `261` v2 [8] analyzed order-four orbits and fixed-base genus-17 covers; `diophantine_septuple_263` v1 [10] advanced Cassels–Tate rank-one bounds on fixed sextuples; and `diophantine_septuple_264` v1 [11] analyzed cross-subset matching-two ($R_5 \times R_5$) quotients. Externally, our specialization framework builds on Gusić–Tadić [3] and Stoll [4]. In particular, Stoll [4, Theorem 7.1] proves uniqueness of the nonzero generic rational-function extension for the one-parameter symmetric Fermat quadruple family $\{t - 1, t + 1, 4t, 16t^3 - 4t\}$ over $\mathbb{Q}(t)$ by reducing a diagonal genus-5 extension curve to elliptic quotients over $\mathbb{Q}(t)$; our Theorems 1–3 study a different quotient curve ($\mathcal{E}_{Q, d}^{(21)}$ coupling $Q_2 = A_6 + R_5$ with a spoke $1 + d e$) over the four-dimensional universal cover $K(\widetilde{\mathcal{M}}_4)$ and the three-dimensional fields $K_{\mathcal{H}_3}$ and $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})$.

---

## 2. Explicit Polynomials, Canonical 2-Isogeny Model, and Specialization Lemmas

### 2.1 Explicit Formulas for $Q_1, Q_2$, and the Heron Factors
For $Q = \{a, b, c, d\}$, let $q_1 = \sum a$, $q_2 = \sum ab$, $q_3 = \sum abc$, and $q_4 = abcd$ be its elementary symmetric polynomials, and put
$$j := 1 - q_4,\qquad k := 1 + q_2 + q_4,\qquad m := q_1 + q_3.$$
In the Gibbs extension quadratic $P_6(Q \cup \{e\}, f) = A_6(Q, e) f^2 + B_6(Q, e) f + R_5(Q, e)$ [7], the leading and constant terms in $e$ are
$$Q_1(e) = A_6(Q, e) = (q_3^2 - 4 q_4 k) e^2 + (-2 j q_3 - 4 q_4 m) e + j^2,$$
$$R_5(Q, e) = j^2 e^2 + (2 q_1 j - 4 m) e + (q_1^2 - 4 k),$$
and their sum is $Q_2(e) = A_6(Q, e) + R_5(Q, e) = s_2 e^2 + s_1 e + s_0$ with
$$s_2 = q_3^2 - 4 q_4 k + j^2,\qquad s_1 = 2 j (q_1 - q_3) - 4 (1 + q_4) m,\qquad s_0 = j^2 + q_1^2 - 4 k.$$
Note that $q_1^2 - 4 k = R_4(Q)$ vanishes identically when $Q$ is regular, in which case $s_0 = Q_2(0) = (1 - q_4)^2$. Letting $M_1 = r_{ab} r_{cd}$, $M_2 = r_{ac} r_{bd}$, $M_3 = r_{ad} r_{bc}$ be the three opposite-edge root products and setting $(X_H, Y_H, Z_H) := (M_1 M_2, M_1 M_3, M_2 M_3)$, the four **Heron factors**
$$H_0 = X_H + Y_H + Z_H,\quad H_1 = -X_H + Y_H + Z_H,\quad H_2 = X_H - Y_H + Z_H,\quad H_3 = X_H + Y_H - Z_H$$
satisfy the exact discriminant identity $D_2 := s_1^2 - 4 s_0 s_2 = 4 H_0 H_1 H_2 H_3$ [7].

### Proposition 1 (Canonical 2-Isogeny Model and Coset Criterion)
For any $Q = \{a, b, c, d\}$ with $d \ne 0$, write $Q_2(e) = s_2 e^2 + s_1 e + s_0$ and set
$$c_2 := d s_2,\qquad c_1 := d s_1 - 2 s_2,\qquad c_0 := \frac{s_2}{d} - s_1 + d s_0 = d\,Q_2(-1/d).$$
Under $e = X/(d s_2) - 1/d$ (so $X = s_2(1 + d e)$) and $Y = d s_2 y$, the curve $y^2 = Q_2(e)(1 + d e)$ is isomorphic to
$$\mathcal{E}_{Q, d}^{(21)} \;:\quad Y^2 \;=\; X\bigl(X^2 + A X + B\bigr), \qquad A = c_1,\quad B = c_2 c_0,$$
with 2-isogeny discriminant $D = A^2 - 4 B = d^2 D_2 = 4 d^2 H_0 H_1 H_2 H_3$ and 2-torsion point $T_2 = (0, 0)$ mapping to $e = -1/d$. Its 2-isogeny homomorphism $\alpha : \mathcal{E}_{Q, d}^{(21)}(K) \to K^\times / K^{\times 2}$ sends $(X, Y) \mapsto X \bmod K^{\times 2}$ for $X \ne 0$ and $T_2 \mapsto B \bmod K^{\times 2}$ [12, Ch. X.4]. Consequently:
1. A point $P = (X, Y) \in \mathcal{E}_{Q, d}^{(21)}(K) \setminus \{\mathcal{O}, T_2\}$ satisfies $1 + d e(P) \in K^{\times 2}$ and $Q_2(e(P)) \in K^{\times 2}$ separately if and only if $\alpha(P) \equiv s_2 \pmod{K^{\times 2}}$.
2. The homogeneous space for the coset $s_2 \in K^\times / K^{\times 2}$ is the quartic torsor $\mathcal{T}_{Q, d}^{(21)} : v^2 = Q_2((w^2 - 1)/d)$.
3. For any odd prime $p$ and any $h \in K^\times$ with $v_p(h) = 0$:
   - On $E : Y^2 = X(X^2 + A X + B)$, if a $p$-minimal integral model has $v_p(A) = v_p(B) = 0$, $v_p(D) = 1$, $(h/p) = -1$, and $(-2 A / p) = +1$, then $h w^2 = h^2 u^4 + A h u^2 v^2 + B v^4$ has no nontrivial $\mathbb{Q}_p$-solution, excluding $h$ from $\operatorname{Sel}^{(\phi)}(E)$.
   - On the dual curve $\widehat{E} : \widehat{Y}^2 = \widehat{X}(\widehat{X}^2 - 2 A \widehat{X} + D)$, if $v_p(A) = v_p(D) = 0$, $v_p(B) = 1$, $(h/p) = -1$, and $(A / p) = +1$, then $h z^2 = h^2 u^4 - 2 A h u^2 v^2 + D v^4$ has no nontrivial $\mathbb{Q}_p$-solution, excluding $h$ from $\operatorname{Sel}^{(\widehat{\phi})}(\widehat{E})$.

*Proof.* Direct polynomial substitution gives $Q_2(X/(d s_2) - 1/d) \cdot (X/s_2) = X(X^2 + c_1 X + c_2 c_0)/(d^2 s_2^2)$ and $c_1^2 - 4 c_2 c_0 = d^2(s_1^2 - 4 s_0 s_2)$. Items (1)–(3) follow from $X = s_2(1 + d e)$, $e = (w^2 - 1)/d$, and reduction modulo $p$. $\square$

### Lemma 1 (Vertical-Prime DVR Support and 2-Isogeny Specialization Bound)
Let $E : Y^2 = X(X^2 + A X + B)$ be an elliptic curve over a rational function field $K = \mathbb{Q}(t_1, \dots, t_m)$ with integral polynomial coefficients $A, B \in \mathbb{Z}[t_1, \dots, t_m]$ and $D = A^2 - 4 B$. Over $\operatorname{Spec}\mathbb{Z}[t_1, \dots, t_m] \to \operatorname{Spec}\mathbb{Z}$, call a height-$1$ prime $(p)$ ($p \in \mathbb{Z}$ prime) **vertical** and a nonconstant primitive irreducible polynomial $(g)$ **horizontal**.
1. **Vertical-prime content support:** If an odd prime $p$ satisfies $p \nmid \operatorname{content}_{\mathbb{Z}}(B)$, then no class $h \in \operatorname{Sel}^{(\phi)}(E/K)$ has odd valuation at the vertical DVR $R_{\mathbb{Z},(p)} := \mathbb{Z}[t_1, \dots, t_m]_{(p)}$. Indeed, writing $h = p h_0$ ($v_p(h_0) = 0$) and scaling $(u, v, w)$ in $\mathbb{P}^2(R_{\mathbb{Z},(p)})$ so $\min(v_p(u), v_p(v)) = 0$ in $h w^2 = h^2 u^4 + A h u^2 v^2 + B v^4$ forces $B v^4 \equiv 0 \pmod p$ in $\mathbb{F}_p(t_1, \dots, t_m)$, hence $v_p(v) \ge 1$ and $v_p(u) = 0$; then $v_p(\mathrm{RHS}) = 2$ contradicts $v_p(h w^2) = 1 + 2 v_p(w)$. The dual argument on $\widehat{E}$ shows that if $\operatorname{content}_{\mathbb{Z}}(B)$ and $\operatorname{content}_{\mathbb{Z}}(D)$ are powers of $2$, then the vertical constant factor of every class in $\operatorname{Sel}^{(\phi)}(E/K)$ and $\operatorname{Sel}^{(\widehat{\phi})}(\widehat{E}/K)$ lies in $\langle -1, 2 \rangle \subset \mathbb{Q}^\times / \mathbb{Q}^{\times 2}$.
2. **2-isogeny normalization and DVR specialization bound (cf. Gusić–Tadić [3, Thm 2.2]; Stoll [4, Sec 5]; Silverman [12, Ch. X.4]):** With the standard 2-isogeny homomorphisms $\alpha : E(K) \to K^\times / K^{\times 2}$ (sending $(0, 0) \mapsto B$) and $\widehat{\alpha} : \widehat{E}(K) \to K^\times / K^{\times 2}$ (sending $(0, 0) \mapsto D$), the exact descent identity for a curve $E$ of Mordell–Weil rank $r = \operatorname{rank} E(K)$ is
   $$2^{r + 2} \;=\; |\operatorname{im}\alpha|\,|\operatorname{im}\widehat{\alpha}|,$$
   and hence $2^r \le |\operatorname{Sel}^{(\phi)}(E/K)|\,|\operatorname{Sel}^{(\widehat{\phi})}(\widehat{E}/K)| / 4$ (in particular, $n_1 = n_2 = 2$ gives $2^r \le 1 \implies r = 0$, and $(n_1, n_2) = (4, 2)$ gives $2^r \le 2 \implies r \le 1$). Now let $K = F(t)$ with $t_0 \in F$ of good reduction for $E$, let $\mathcal{S}_B, \mathcal{S}_D \subset K^\times / K^{\times 2}$ be the finite $\mathbb{F}_2$-subgroups generated by the vertical constant support and all horizontal prime divisors of $B$ and $D$, and let $\ker_B(t \to t_0), \ker_D(t \to t_0)$ be the kernels of $\mathrm{ev}_{t_0}$ on $\mathcal{S}_B, \mathcal{S}_D$. If every nontrivial element of $\ker_B(t \to t_0)$ (resp. $\ker_D(t \to t_0)$) fails local solubility at some valuation of $K$ (e.g., at a smooth rational specialization and prime $p$), then $\operatorname{Sel}^{(\phi)}(E/K)$ and $\operatorname{Sel}^{(\widehat{\phi})}(\widehat{E}/K)$ inject into $\operatorname{Sel}^{(\phi)}(E_{t_0}/F)$ and $\operatorname{Sel}^{(\widehat{\phi})}(\widehat{E}_{t_0}/F)$, yielding
   $$2^{\operatorname{rank} E(K)} \;\le\; \frac{|\operatorname{Sel}^{(\phi)}(E_{t_0}/F)| \cdot |\operatorname{Sel}^{(\widehat{\phi})}(\widehat{E}_{t_0}/F)|}{4}.$$
   Iterating along a chain of smooth specializations $K_m \to \dots \to K_1 \to \mathbb{Q}$ preserves this bound whenever every step has its formal kernels locally excluded. $\square$

### Lemma 2 (Degree-Preserving Bivariate Evaluation Primitivity Lemma)
Let $P(x, y), Q(x, y) \in \mathbb{Z}[x, y]$ be nonzero bivariate polynomials. Suppose there exist $y_0 \in \mathbb{Q}$ such that $\deg_x P(x, y_0) = \deg_x P$ and $\gcd_{\mathbb{Q}[x]}(P(x, y_0), Q(x, y_0)) = 1$, and $x_0 \in \mathbb{Q}$ such that $\deg_y P(x_0, y) = \deg_y P$ and $\gcd_{\mathbb{Q}[y]}(P(x_0, y), Q(x_0, y)) = 1$. Then $\gcd_{\mathbb{Q}[x, y]}(P, Q) = 1$.

*Proof.* Any nonconstant common divisor $g(x, y)$ with $\deg_x g \ge 1$ retains positive $x$-degree at $y = y_0$ (since $\operatorname{lc}_x(g) \mid \operatorname{lc}_x(P)$ does not vanish at $y_0$), contradicting $\gcd_{\mathbb{Q}[x]}(P(x, y_0), Q(x, y_0)) = 1$; if $\deg_x g = 0$, then $g(y)$ divides both $P(x_0, y)$ and $Q(x_0, y)$ with $P(x_0, y) \ne 0$, again a contradiction. $\square$

---

## 3. Theorem 1: Generic Rank-Zero Obstruction over $K(\widetilde{\mathcal{M}}_4)$

### 3.1 Galois $(\mathbb{Z}/2\mathbb{Z})^3$-Decomposition and Cleared Polynomials

Over the pure rational fourfold $K_0 = \mathbb{Q}(d, x, y, z)$, put $a = (x^2 - 1)/d$, $b = (y^2 - 1)/d$, $c = (z^2 - 1)/d$, so $1 + ad = x^2$, $1 + bd = y^2$, $1 + cd = z^2$, and
$$1 + ab = \frac{\Delta_{12}}{d^2},\qquad 1 + ac = \frac{\Delta_{13}}{d^2},\qquad 1 + bc = \frac{\Delta_{23}}{d^2},$$
where $\Delta_{ij} = d^2 + (v_i^2 - 1)(v_j^2 - 1)$. The universal cover is $K(\widetilde{\mathcal{M}}_4) = K_0(\sqrt{\Delta_{12}}, \sqrt{\Delta_{13}}, \sqrt{\Delta_{23}})$. Because $Q_2(e)$ is symmetric in $(a, b, c, d)$ and $1 + d e$ fixes $d$, $\mathcal{E}_{Q, d}^{(21)}$ is defined over $K_0$ and invariant under the $S_3$-action permuting $(x, y, z)$. Its eight quadratic-twist eigenspaces form four $S_3$-orbits:
$$\operatorname{rank} \mathcal{E}_{Q, d}^{(21)}\!\bigl(K(\widetilde{\mathcal{M}}_4)\bigr) \;=\; r_1 + 3 r_2 + r_3 + 3 r_4,$$
corresponding to twists $f \in \{1,\; \Delta_{12},\; \Delta_{12}\Delta_{13}\Delta_{23},\; \Delta_{12}\Delta_{13}\}$.

Scaling $\mathcal{E}_{Q, d}^{(21)}$ by $L = d^3$ clears all denominators in $\mathbb{Z}[d, x, y, z]$:
$$A_{\mathrm{clr}} = d^6 c_1,\qquad B_{\mathrm{clr}} = d^{12} c_2 c_0 = S_2 \cdot C_0,\qquad D_{\mathrm{clr}} = A_{\mathrm{clr}}^2 - 4 B_{\mathrm{clr}} = 4 d^6 D_8,$$
with global integer contents `(A_clr, B_clr, D_clr, S_2, C_0) = (2, 1, 4, 1, 1)` (all powers of $2$, so by Lemma 1(1) vertical constant support over $K_0$ is strictly $\langle -1, 2 \rangle$):
- $S_2$ ($\deg_d = 6$) and $C_0$ ($\deg_d = 10$) are both **monic** in $d$ over $\mathbb{Z}[x, y, z]$.
- $D_{\mathrm{clr}}$ ($\deg_d = 14$) has leading coefficient $-4(xy - xz - yz)(xy - xz + yz)(xy + xz - yz)(xy + xz + yz)$, whose four factors are irreducible in $\mathbb{Q}[x, y, z]$. At $(y, z) = (3, 4)$, all four restrict to degree-$1$ polynomials $\{x \pm 12, 7x \pm 12\}$ in $\mathbb{Q}[x]$ and $\gcd_{\mathbb{Z}[x]}(\operatorname{lc}_d|_{y=3,z=4}, c_6|_{y=3,z=4}) = 4$, proving $D_8$ is **primitive** in $d$ over $\mathbb{Q}[x, y, z]$.

### 3.2 Irreducibility at $(x, y, z) = (2, 3, 4)$ and Higher DVR Lifts

At $(x, y, z) = (2, 3, 4)$, $S_2, C_0, D_8$ are even polynomials in $d$ ($u = d^2$) with integer contents `(1, 1)` and $\operatorname{content}_{\mathbb{Z}}(D_{\mathrm{clr}}) = 64 = 4 \cdot 4^2$ (a power-of-$2$ square ratio):
- $\widetilde{S}_2(u) = u^3 - 3879 u^2 - 524880 u + 129600$: irreducible mod $7$, simple nonsquare root $(p, r) = (17, 5)$ $\implies S_2(d)$ irreducible of degree $6$.
- $\widetilde{C}_0(u) = u^5 - 53 u^4 + 1107 u^3 + 320121 u^2 - 265680 u + 129600$: irreducible mod $7$, simple nonsquare root $(11, 7)$ $\implies C_0(d)$ irreducible of degree $10$.
- $\widetilde{D}_8(u) = 455 u^4 + 206694 u^3 + 17979615 u^2 + 575974800 u + 5844312000$: irreducible mod $19$, simple nonsquare root $(17, 14)$ $\implies D_8(d)$ irreducible of degree $8$.
- The monic twists $\Delta_{12} = d^2 + 24$, $\Delta_{13} = d^2 + 45$, $\Delta_{23} = d^2 + 120$ are content-$1$ irreducibles over $\mathbb{Q}[d]$.

Since all seven factors $(d, S_2, C_0, D_8, \Delta_{12}, \Delta_{13}, \Delta_{23})$ remain pairwise coprime irreducibles over $\mathbb{Q}[d]$ at $(2, 3, 4)$, Lemma 1 yields $\ker_B = \ker_D = \{1\}$ across all three higher DVR steps $z \to 4$, $y \to 3$, $x \to 2$ for every $S_3$-orbit.

### 3.3 Bottom DVR Step $d \to d_0$, Pure 2-Isogeny Descent, and Torsion

At the bottom step $d \to d_0$ over $\mathbb{Q}(d)$, all four $S_3$-orbits achieve $(n_1, n_2) = (2, 2)$ ($\implies 2^r \le 4/4 = 1 \implies r = 0$ by Lemma 1(2)):

| Orbit | Twist $f$ | $d_0$ | $\max p$ | $(n_1, n_2)$ | $\ker_B(d \to d_0)$ | $\ker_D(d \to d_0)$ | Exclusion Probes $(d, p)$ |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| $r_1$ | $1$ | $5$ | $999{,}613$ | $(2, 2)$ | $\{1\}$ | $\{1\}$ | None needed |
| $r_2$ | $\Delta_{12}$ | $3/4$ | $1{,}030{,}069$ | $(2, 2)$ | $\{1\}$ | $\{1\}$ | None needed |
| $r_4$ | $\Delta_{12}\Delta_{13}$ | $3/4$ | $1{,}030{,}069$ | $(2, 2)$ | $\langle \Delta_{13} \rangle$ | $\langle \Delta_{13} \rangle$ | $\mathcal{S}_B$: $(1, 23)$; $\mathcal{S}_D$: $(1, 17)$ |
| $r_3$ | $\Delta_{12}\Delta_{13}\Delta_{23}$ | $3/4$ | $1{,}030{,}069$ | $(2, 2)$ | $\langle \Delta_{13} \rangle$ | $\langle \Delta_{13} \rangle$ | $\mathcal{S}_B$: $(1, 23)$; $\mathcal{S}_D$: $(1, 17)$ |

At $d_0 = 3/4$, $\Delta_{13}(3/4) = (27/4)^2$ is the sole nontrivial kernel class, excluded at $d = 1$ by $p = 23$ ($\mathcal{S}_B$) and $p = 17$ ($\mathcal{S}_D$). Hence $r_1 = r_2 = r_3 = r_4 = 0$, giving $\operatorname{rank} \mathcal{E}_{Q, d}^{(21)}(K(\widetilde{\mathcal{M}}_4)) = 0$. Specializing to the rational quadruple $Q_{\mathrm{irr}}(2, 2) = \{39/32, -17/32, 15/8, -1/2\} \in \widetilde{\mathcal{M}}_4(\mathbb{Q})$ at $d = -1/2$, good reductions at $p = 7$ ($\#E(\mathbb{F}_7) = 4$) and $p = 19$ ($\#E(\mathbb{F}_{19}) = 18$) give $\gcd(4, 18) = 2$, proving $\mathcal{E}_{Q, d}^{(21)}(K(\widetilde{\mathcal{M}}_4)) = \{\mathcal{O}, (-1/d, 0)\} \cong \mathbb{Z}/2\mathbb{Z}$. Since $e = -1/d$ fails admissibility ($1 + a(-1/d) = (d - a)/d \notin K(\widetilde{\mathcal{M}}_4)^2$ and $Q_2(-1/d) \ne 0$), no admissible rational function $e \in K(\widetilde{\mathcal{M}}_4)$ yields a same-subset conjugate-Gibbs septuple. $\square$

---

## 4. Theorem 2: Generic Rank-Zero Obstruction on the Irregular $R_3 = 0$ Locus $K_{\mathcal{H}_3}$

On the three-dimensional irregular hypersurface $R_3(a, b, c) = 0$ [7], parametrize
$$a = u,\qquad b = \frac{v^2 - 1}{u},\qquad c = a + b + 2 v,\qquad d = \frac{w^2 - 1}{a},$$
so $1 + ab = v^2$, $1 + ac = (u + v)^2$, $1 + bc = ((uv + v^2 - 1)/u)^2$, $1 + ad = w^2$, and $K_{\mathcal{H}_3} = \mathbb{Q}(u, v, w)(\sqrt{1 + bd}, \sqrt{1 + cd})$. Swapping $b \leftrightarrow c$ fixes $(a, d)$ and interchanges $1 + bd$ with $1 + cd$, leaving three twist orbits $f \in \{1,\; d_{24},\; d_{24} d_{34}\}$ with content-$1$ cleared numerators $d_{24} = u^2 + (v^2 - 1)(w^2 - 1)$ and $d_{34} = u^2 + (u^2 + v^2 - 1 + 2uv)(w^2 - 1)$.

Scaling $\mathcal{E}_{Q, d}^{(21)}$ by $L = u^3$ clears denominators in $\mathbb{Z}[u, v, w]$, yielding $S_2$ ($\deg_w = 4$), $C_0$ ($\deg_w = 8$), and $D_{\mathrm{clr}} = 4 u^2 (w - 1)^2 (w + 1)^2 D_8$ ($\deg_w = 12$) with global integer contents `(2, 1, 4, 1, 1, 1)` (pure powers of $2$, fixing vertical support to $\langle -1, 2 \rangle$):
- **Bivariate primitivity via Lemma 2:** For each of $S_2, C_0, D_8 \in \mathbb{Z}[u, v][w]$, specializing $v \to 2$ preserves $\deg_u(\operatorname{lc}_w)$ (`8, 4, 8`) with $\gcd_{\mathbb{Q}[u]}(\operatorname{lc}_w, \operatorname{tc}_w) = 1$, and specializing $u \to 2$ preserves $\deg_v(\operatorname{lc}_w)$ (`8, 8, 16`) with $\gcd_{\mathbb{Q}[v]}(\operatorname{lc}_w, \operatorname{tc}_w) = 1$.
- **Irreducibility at $(u, v) = (2, 2)$:** Contents are `(1, 1)` and $\operatorname{content}_{\mathbb{Z}}(D_{\mathrm{clr}}) = 2^8$. Writing $z = w^2$, $\widetilde{S}_2(z) = -26451 z^2 + 6462 z + 52453$ (irred mod $7$, even-Hensel $(5, 3)$), $\widetilde{C}_0(z) = 2029 z^4 + 2238 z^3 - 2523 z^2 - 51200 z + 81920$ (irred mod $11$, $(13, 7)$), $\widetilde{D}_8(z) = 1365111 z^4 - 625158 z^3 - 637857 z^2 + 19360 z - 30976$ (irred mod $17$, $(13, 2)$), and content-$1$ twists $d_{24} = 3 w^2 + 1$, $d_{34} = 15 w^2 - 11$ are pairwise coprime irreducibles in $\mathbb{Q}[w]$.
- **Exclusion of even-power horizontal factors $w \pm 1$ and $u$ on $\mathcal{S}_D$:**
  1. *At $w = \pm 1$:* Because $v_{w \mp 1}(D_{\mathrm{clr}} f^2) = 2$ and $v_{w \mp 1}(-2 A f) = 0$, an odd-valuation class $h = (w \mp 1) h_0 \in \operatorname{Sel}^{(\widehat{\phi})}(\widehat{\mathcal{E}}/\mathbb{Q}(u, v, w))$ forces $z^2 \equiv -2 A f (U V)^2 \pmod{w \mp 1}$ with $v(U) = v(V) = 0$. At $(u, v) = (2, 2)$, $-2 A(2, 2, \pm 1) f(2, 2, \pm 1)$ is a nonzero nonsquare in $\mathbb{Q}$ for all three twists, hence nonsquare in $\mathbb{Q}(u, v)$, excluding $w \pm 1$.
  2. *Higher-DVR kernel $h = 2 u$ under $(u, v) \to (2, 2)$:* Because $u^2 \mid D_{\mathrm{clr}}$ and $u \mapsto 2$ collides with the vertical factor $2$, $\ker_D((u, v) \to (2, 2)) = \langle 2 u \rangle$ (while $\ker_B = \{1\}$). Certified local $\mathbb{Q}_p$-insolubility of the dual quartic excludes $h = 2 u$ at distinct-entry smooth specializations `(u, v, w, p) = (3, 2, 4, 3)` (`Ld_1`), `(3, 2, 3, 3)` (`Ld_d24`), and `(3, 2, 8, 13)` (`Ld_d24_d34`).

At the bottom step $w \to w_0$, all three twist orbits have trivial kernels $\ker_B = \ker_D = \{1\}$ and achieve pure 2-isogeny $(n_1, n_2) = (2, 2)$ ($\implies r = 0$): `Ld_1` at $w_0 = 5$ ($\max p = 210{,}401$), `Ld_d24` at $w_0 = 7/5$ ($\max p = 12{,}319{,}537$), and `Ld_d24_d34` at $w_0 = 5/3$ ($\max p = 148{,}961$) (full prime supports in Appendix A). Combined with the $Q_{\mathrm{irr}}(2, 2)$ torsion bound ($\gcd(4, 18) = 2$), this proves $\mathcal{E}_{Q, d}^{(21)}(K_{\mathcal{H}_3}) = \{\mathcal{O}, (-1/d, 0)\} \cong \mathbb{Z}/2\mathbb{Z}$, ruling out admissible parametric same-subset conjugate-Gibbs septuples over $K_{\mathcal{H}_3}$. $\square$

---

## 5. Theorem 3: Exact Rank-One Group and Necessary Coset Criterion on $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})$

### 5.1 Birational Quotient $\mathbb{Q}(a, r, u)$ and Quadratic Cover

For a regular quadruple $Q = \{a, b, c, d\}$ ($R_4(Q) = 0$), write $b = (r^2 - 1)/a$ ($r_{12} = r$) and parametrize $b s^2 - a t^2 = b - a$ via $k = (s - 1)/(t - 1)$:
$$s = \frac{-b k^2 + 2 a k - a}{b k^2 - a},\qquad t = \frac{b k^2 - 2 b k + a}{b k^2 - a},\qquad c = \frac{s^2 - 1}{a},\qquad d = a + b + c + 2 a b c + 2 r s t.$$
This realizes $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}}) = \mathbb{Q}(a, r, k)$. The involution $k \mapsto a/(b k)$ flips $(s, t) \mapsto (-s, -t)$ while fixing $c, s t, d$ and $\mathcal{E}_{Q, a}^{(21)}$. Passing to $u := b k + a/k$ gives
$$c = \frac{4(a + b - u)}{u^2 - 4 a b},\qquad s t = \frac{-(u - 2 a)(u - 2 b)}{u^2 - 4 a b},\qquad K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}}) = \mathbb{Q}(a, r, u)\!\left(\sqrt{u^2 - 4 a b}\right).$$
Scaling $\mathcal{E}_{Q, a}^{(21)}$ by $L = a^3 (u^2 - 4 a b)^2$ clears denominators in $\mathbb{Z}[a, r, u]$, yielding $B_{\mathrm{clr}} = S_2 \cdot C_0$ ($\deg_u = 8, 8$) and $D_{\mathrm{clr}} = 4 a^6 D_{\mathrm{red}}$ ($\deg_u D_{\mathrm{red}} = 16$) with global contents `(2, 1, 4, 1, 1, 1)` and $\operatorname{content}_{\mathbb{Z}}(u^2 - 4(r^2 - 1)) = 1$ (vertical support $\langle -1, 2 \rangle$):
- **Bivariate primitivity via Lemma 2:** For $S_2, C_0, D_{\mathrm{red}} \in \mathbb{Z}[a, r][u]$, specializing $r \to 3$ preserves $\deg_a(\operatorname{lc}_u)$ (`8, 8, 10`) with $\gcd_{\mathbb{Q}[a]}(\operatorname{lc}_u, \operatorname{tc}_u) = 1$, and $a \to 2$ preserves $\deg_r(\operatorname{lc}_u)$ (`8, 8, 8`) with $\gcd_{\mathbb{Q}[r]}(\operatorname{lc}_u, \operatorname{tc}_u) = 1$.
- **Irreducibility at $(a, r) = (2, 3)$:** Stripping the pure square $2^6$ from $A_{\mathrm{clr}}, S_2, C_0$ gives contents `(1, 1)` and $D = 16 H_0 H_1 H_2 H_3$, where $S_2, C_0, H_0, H_1, H_2, H_3$ are certified irreducible in $\mathbb{Q}[u]$ by Frobenius primes $\{5, 11, 5, 5, 23, 5\}$ and pairwise coprime with $u^2 - 32$.
- **Higher-DVR kernel $h = 2 a$ under $(a, r) \to (2, 3)$:** Since $a^6 \mid D_{\mathrm{clr}}$ and $a \mapsto 2$, $\ker_D((a, r) \to (2, 3)) = \langle 2 a \rangle$ (while $\ker_B = \{1\}$). Certified local $\mathbb{Q}_p$-insolubility excludes $h = 2 a$ at `(a, r, u, p) = (3, 3, 5, 13)` (untwisted) and `(3, 3, 5, 3)` (twisted).

### 5.2 Exact Rank $1$, Exact Index $1$, and Odd-Multiple Necessary Condition

1. **Untwisted rank and torsion ($u_0 = 17/3$):** At $u_0 = 17/3$, $Q(2, 3, 17/3) = \{2, 4, 12, 420\}$ and $u_0^2 - 32 = (1/3)^2$ splits on the full regular cover $\widetilde{\mathcal{M}}_{4, \mathrm{reg}}(\mathbb{Q})$. Good reductions at $p = 7$ ($\#E(\mathbb{F}_7) = 6$) and $p = 19$ ($\#E(\mathbb{F}_{19}) = 16$) give $\gcd(6, 16) = 2$, so $\mathcal{E}_{Q, a}^{(21)}(K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}}))_{\mathrm{tors}} = \{\mathcal{O}, T_2\} \cong \mathbb{Z}/2\mathbb{Z}$. The six polynomial factors evaluate to pairwise disjoint odd-prime squarefree classes at $u_0 = 17/3$ ($\ker_B = \ker_D = \{1\}$), and pure 2-isogeny ($\max p = 13{,}165{,}501$) yields $(n_1, n_2) = (4, 2) \implies 2^r \le 8/4 = 2 \implies r \le 1$ by Lemma 1(2). Since $P_0 = (s_2, a s_2(1 - q_4)) \notin \{\mathcal{O}, T_2\}$, $P_0$ has infinite order, proving exact rank $1$ over $\mathbb{Q}(a, r, u)$.
2. **Twisted rank zero ($u_0 = 4$):** For the twist by $u^2 - 4 a b$ at $u_0 = 4$ ($u_0^2 - 32 = -16$), the smooth minimal fiber ($\max p = 13$) gives $(n_1, n_2) = (2, 2) \implies r = 0$. The bottom kernels $\ker_B = \langle -(u^2 - 32) \rangle$ ($1/1$) and $\ker_D = \langle -(u^2 - 32), H_0, -H_1, H_2, H_3 \rangle$ ($31/31$) are excluded by probe $(-19, 17)$ on $\mathcal{S}_B$ and five probes $(-30, 53), (-28, 7), (-27, 5), (-27, 83), (-21, 277)$ on $\mathcal{S}_D$. Hence $\operatorname{rank} \mathcal{E}_{Q, a}^{(21)}(K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})) = 1$.
3. **Exact index $1$ over the full quadratic cover:** On the 1-parameter surface $\mathcal{E}(u)$ at $(a, r) = (2, 3)$, the minimal model has $\deg_u(A, B, D) = (8, 16, 16)$, $\gcd(A, B) = \gcd(B, D) = 1$, and squarefree $S_2, C_0, D$, hence Euler characteristic $\chi = 4$, good reduction at $u = \infty$, and singular fibers $16 I_2 + 16 I_1$ ($\prod \#\Phi_v = 2^{16}$). Because $\deg_u(X_0) = 8 = 2 \chi$ (so $(P_0 \cdot O) = 0$) and $X_0 = S_2$ meets the non-identity component at all $8$ $I_2$ fibers of $S_2 = 0$, Shioda's height formula [13] gives
   $$\hat{h}_{\mathrm{Shioda}}(P_0) \;=\; 2 \chi + 2(P_0 \cdot O) - \sum_v \operatorname{contr}_v(P_0) \;=\; 8 + 0 - 8 \cdot \frac{1}{2} \;=\; 4.$$
   Since both $\hat{h}_{\mathrm{Shioda}}(P_0) = 2^2$ and $\prod \#\Phi_v = 2^{16}$ are powers of $2$, no odd prime divides $[\mathcal{E}(\mathbb{Q}(u)) : \langle P_0, T_2 \rangle]$, and $\alpha(P_0) = S_2 \notin \{1, S_2 C_0\}$ rules out $2$-divisibility, giving $\mathcal{E}(\mathbb{Q}(u)) = \langle P_0, T_2 \rangle$. Over $F_2 := \mathbb{Q}(u)(\sqrt{u^2 - 32})$, rank zero of the twisted piece forces $2 Q \in \mathcal{E}(\mathbb{Q}(u))$ for every $Q \in \mathcal{E}(F_2)$, so $[\mathcal{E}(F_2) : \langle P_0, T_2 \rangle]$ is a power of $2$. Because the degree-$8$ irreducibles $\alpha(P_0) = S_2$ and $\alpha(P_0 + T_2) = C_0$ are coprime to $u^2 - 32$, neither lies in $\{1, u^2 - 32\} \subset \mathbb{Q}(u)^\times / \mathbb{Q}(u)^{\times 2}$, and likewise $D \notin \{1, u^2 - 32\}$, giving $\mathcal{E}(F_2) = \langle P_0, T_2 \rangle$. Injectivity of specialization $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}}) \to F_2$ (same rank $1$, same 2-torsion, characteristic-zero formal group) forces
   $$\mathcal{E}_{Q, a}^{(21)}\!\bigl(K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}})\bigr) \;=\; \langle P_0, T_2 \rangle \;\cong\; \mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}.$$
4. **Odd-multiple necessary condition:** By Proposition 1(1), $\alpha(n P_0 + \epsilon T_2) \equiv S_2^n (S_2 C_0)^\epsilon \equiv S_2 \pmod{K^{\times 2}}$ holds if and only if $n$ is odd and $\epsilon = 0$. Because $P_0$ has infinite order, every odd multiple $(2k + 1) P_0$ ($k \ne 0$) satisfies this single-spoke necessary condition; ruling out those points on the full curve $\mathcal{X}_Q^{(7)}$ requires checking $Q_1(e) = \square$ or the remaining three spokes, which lies outside Theorem 3. $\square$

---

## 6. Theorem 4: Fixed-Quadruple Local Obstructions and Contextual Corpus Placement

For any fixed rational Diophantine quadruple $Q = \{x_1, x_2, x_3, x_4\}$, if even one spoke torsor $\mathcal{T}_{Q, x_i}^{(21)} : v^2 = Q_2((w^2 - 1)/x_i)$ fails local solubility at some prime $p$, then $Q$ admits zero same-subset conjugate-Gibbs septuple extensions $\{x_1, x_2, x_3, x_4, e, f_+(e), f_-(e)\}$.

Across all $111$ distinct (up to sign) non-degenerate irregular quadruples in the two-parameter $R_3 = 0$ family $Q_{\mathrm{irr}}(s, t)$ for $1 \le s, t \le 12$ [7], exactly $9/111$ ($8.1\%$) fail local solubility at $p \in \{13, 37\}$ ($5$ at $p = 13$ and $4$ at $p = 37$, with zero additional exclusions across all primes $p \le 97$):

| $(s, t)$ | Spoke $x_i$ | Bad Prime $p$ | Quadruple $Q_{\mathrm{irr}}(s, t)$ |
| :---: | :---: | :---: | :--- |
| $(6, 4)$ | $x_4 = -1$ | $13$ | $\{-17/64, -225/64, -105/16, -1\}$ |
| $(6, 10)$ | $x_3 = -21/8$ | $13$ | $\{11/32, -93/32, -21/8, -5/2\}$ |
| $(7, 4)$ | $x_4 = -1$ | $13$ | $\{-165/196, -893/196, -480/49, -1\}$ |
| $(7, 9)$ | $x_4 = -9/4$ | $13$ | $\{485/2352, -8251/2352, -640/147, -9/4\}$ |
| $(7, 10)$ | $x_3 = -192/49$ | $13$ | $\{99/392, -1357/392, -192/49, -5/2\}$ |
| $(9, 10)$ | $x_2 = -341/72$ | $37$ | $\{-5/72, -341/72, -64/9, -5/2\}$ |
| $(9, 12)$ | $x_2 = -493/108$ | $37$ | $\{11/108, -493/108, -160/27, -3\}$ |
| $(12, 10)$ | $x_1 = -117/128$ | $37$ | $\{-117/128, -901/128, -429/32, -5/2\}$ |
| $(12, 12)$ | $x_1 = -123/256$ | $37$ | $\{-123/256, -1691/256, -715/64, -3\}$ |

The remaining $102/111$ ($91.9\%$) quadruples pass all four spoke quartics locally at every prime $p \le 97$ (including $Q_{\mathrm{irr}}(2, 2)$ and $Q_{\mathrm{irr}}(9, 8)$), mirroring the fixed-base local-global gap of `diophantine_septuple_261` v2 [8].

**Contextual Corpus Observation:** Reproducing the audit of `diophantine_septuple_264` v1 [11, §1.1] on the frozen $127$-tuple rational $20/21$ almost-septuple corpus (`historical_115_as` plus the $12$ tuples of `diophantine_septuple_259` v1 [6]; [7] adds $3$ further tuples outside this snapshot) confirms that $0/127$ known $20/21$ almost-septuples have their missing edge equal to the same-subset conjugate Gibbs pair $P_6^\pm(S_5)$. Known $20/21$ examples instead predominantly arise from cross-subset regular pairs ($R_5 \times R_5$, obstructed generically in [11]). Together with the explicit limitations noted after Theorem 3 (infinitely many untested odd multiples $(2k + 1) P_0$ on $R_4 = 0$, plus positive-dimensional special subvarieties and positive-rank rational fibers), this places Theorems 1–4 cleanly as generic single-spoke obstructions and a regular-locus necessary condition rather than a complete solution of the septuple problem.

---

## Appendix A. Prime Supports and Verification Inventory

The standalone pure-Python-3-stdlib verifier `verify_all.py` (using exact integer/rational arithmetic and deterministic primality testing against `data/witnesses.json`, executed via `env -i PATH=/usr/bin:/bin python3 -I verify_all.py`) certifies all four theorems in four independent checks:

- **Cert 1 (Theorem 1):** Multivariate cleared identities ($S_2, C_0$ monic in $d$; global power-of-$2$ contents `(2, 1, 4, 1, 1)`; restriction of all four factors of $\operatorname{lc}_d(D_{\mathrm{clr}})$ at $(y, z) = (3, 4)$ with $\gcd = 4$; fiber content ratio $16$), Rabin + even-Hensel irreducibility at $(2, 3, 4)$, pure 2-isogeny $(n_1, n_2) = (2, 2)$ on all four $S_3$-orbits at $d_0 \in \{5, 3/4\}$ ($\max p \le 1{,}030{,}069$), bottom DVR probes $(1, 23)$ and $(1, 17)$ for $\Delta_{13}$, and torsion $\mathbb{Z}/2\mathbb{Z}$ at $Q_{\mathrm{irr}}(2, 2)$.
- **Cert 2 (Theorem 2):** Multivariate $K_{\mathcal{H}_3}$ identities ($R_3 = 0$, power-of-$2$ contents `(2, 1, 4, 1, 1, 1)` + twist contents `1, 1`; two-axis Lemma 2 primitivity at $v = 2$ and $u = 2$), irreducibility at $(2, 2)$, endpoint exclusion at $w = \pm 1$, higher-DVR $h = 2 u$ exclusion probes `(3, 2, 4, 3)`, `(3, 2, 3, 3)`, `(3, 2, 8, 13)`, and pure 2-isogeny $(2, 2)$ with trivial bottom kernels at:
  * `Ld_1` ($w_0 = 5$): $B$-primes $\{5, 7, 557, 1831, 210401\}$, $D$-primes $\{2, 3, 7, 277, 89209\}$;
  * `Ld_d24` ($w_0 = 7/5$): $B$-primes $\{11, 29, 37, 41, 43, 109, 12319537\}$, $D$-primes $\{2, 3, 43, 199, 269, 658549\}$;
  * `Ld_d24_d34` ($w_0 = 5/3$): $B$-primes $\{3, 5, 23, 157, 479, 148961\}$, $D$-primes $\{2, 3, 23, 823, 71153\}$.
- **Cert 3 (Theorem 3):** Birational $\mathbb{Q}(a, r, u)$ identities, power-of-$2$ contents `(2, 1, 4, 1, 1, 1)` + twist content `1`, two-axis Lemma 2 primitivity at $r = 3$ and $a = 2$, Frobenius irreducibility of $S_2, C_0, H_0, H_1, H_2, H_3$ mod $\{5, 11, 5, 5, 23, 5\}$, higher-DVR $h = 2 a$ probes `(3, 3, 5, 13)` and `(3, 3, 5, 3)`, torsion $\mathbb{Z}/2\mathbb{Z}$ at $p \in \{7, 19\}$, untwisted 2-isogeny $(4, 2)$ at $u_0 = 17/3$ (squarefree factor evaluations $S_2 \sim -23 \cdot 709 \cdot 305029$, $C_0 \sim 5 \cdot 109 \cdot 13165501$, $H_0 \sim 45289$, $H_1 \sim -128519$, $H_2 \sim 41189$, $H_3 \sim -17 \cdot 2473$), twisted 2-isogeny $(2, 2)$ at $u_0 = 4$ ($B$-primes $\{5, 13\}$, $D$-prime $\{2\}$, $1/1 + 31/31$ kernel probes), $\chi = 4$ fibers $16 I_2 + 16 I_1$, Shioda height $\hat{h}(P_0) = 4$, and quadratic-cover index-1 certification.
- **Cert 4 (Theorem 4):** Local quartic insolubility of $\mathcal{T}_{Q, x_i}^{(21)}(\mathbb{Q}_p)$ for all $9$ Tier-1 witnesses, full $111$-quadruple census for $1 \le s, t \le 12$ yielding $9/111$ exclusions at $p \in \{13, 37\}$, and contextual replay of the $0/127$ same-subset $P_6^\pm$ observation from [11, §1.1].

---

## References

[1] A. Dujella, *There are only finitely many Diophantine quintuples*, J. Reine Angew. Math. **566** (2004), 183–214.  
[2] P. Gibbs, *Some rational Diophantine sextuples*, arXiv:math/9902081 (1999).  
[3] I. Gusić and P. Tadić, *Injectivity of the specialization homomorphism of elliptic curves*, J. Number Theory **148** (2015), 137–152.  
[4] M. Stoll, *Diagonal genus 5 curves, elliptic curves over $\mathbb{Q}(t)$, and rational Diophantine quintuples*, Acta Arith. **190** (2019), 239–261.  
[5] `diophantine_septuple_40` v4, *Ramsey-theoretic structure of regular extensions in rational Diophantine septuples*, rStation (2026).  
[6] `diophantine_septuple_259` v1, *Elliptic $C^6$-Collapse, Complete $p$-Adic and Dyadic Local Obstructions, Shifted Conic Parametrization, and Twelve New Rational 20/21 Almost-Septuples*, rStation (2026).  
[7] `diophantine_septuple_260` v1, *The Coupled-21st-Edge Generic Rank-7 Elliptic Curve of a Rational Diophantine Quadruple: Heron Factorization, Universal Sections, $C^{-84}$ Collapse, $R_3$-Involution Criterion, and Modular Sieving*, rStation (2026).  
[8] `diophantine_septuple_261` v2, *Everywhere local solubility of a fixed-base order-four Diophantine system: a genus-17 cover certificate and a local-global gap*, rStation (2026).  
[9] `diophantine_septuple_262` v1, *Exact Mordell–Weil Group $\mathbb{Z}^7 \oplus \mathbb{Z}/2\mathbb{Z}$, Markov–Fricke Star Half-Sections, and the $K_4$ Uniform-Parity 2-Divisibility Code on Coupled Diophantine Elliptic Curves*, rStation (2026).  
[10] `diophantine_septuple_263` v1, *Pushing back the LLL runtime wall in a Magma-free Cassels–Tate pipeline: guarded exact and C-backed backends and certified rank-one reach*, rStation (2026).  
[11] `diophantine_septuple_264` v1, *Universal Cross-Linking Rank-Zero Obstructions for Matching-Two Rational Diophantine Septuples and an Exhaustive 1,512-Curve Almost-Septuple Census*, rStation (2026).  
[12] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer (2009).  
[13] T. Shioda, *On the Mordell–Weil lattices*, Comment. Math. Univ. St. Pauli **39** (1990), 211–240.
