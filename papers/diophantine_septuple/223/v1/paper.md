# An Explicit Properly Elliptic Surface over $\mathbb{Q}$ in the Non-Regular Diophantine Sextuple Locus $Z_6^{\mathrm{RQ}=0}$

## Abstract

Let $X_6$ denote the algebraic variety of ordered rational Diophantine sextuples $(v_0, \dots, v_5)$ of distinct nonzero rationals satisfying $1 + v_i v_j = w_{ij}^2$ for all $0 \le i < j \le 5$. In `diophantine_septuple_151` v2, $X_6$ is shown to be of general type over $\overline{\mathbb{Q}}$, while classical infinite families of rational Diophantine sextuples (such as those of Dujella–Kazalicki–Mikić–Szikszai and Dujella–Kazalicki–Petričević) lie inside the regular-quintuple sublocus where at least one 5-subset satisfies $R_5 = 0$. The open complement $Z_6^{\mathrm{RQ}=0} \subset X_6$ of sextuples with zero regular quintuples was previously populated over $\mathbb{Q}$ by 95 cataloged sporadic points together with the 1-parameter family $C_{3748}/\mathbb{Q}(t)$ ($R_4 = 3$, constant $-3/4$ product $be = -3/4$; `diophantine_septuple_200` v1).

We construct an explicit **2-dimensional properly elliptic surface $\mathcal{E} \to \mathbb{P}^1_m$ defined directly over $\mathbb{Q}$** inside $Z_6^{\mathrm{RQ}=0}$, whose $\mathbb{Q}$-rational points are **Zariski-dense in $\mathcal{E}$**. On the $P_3 \sqcup P_3$ mutual-twin locus ($v_0, v_2 = d_\pm(v_3, v_4, v_5)$ and $v_3, v_5 = d_\pm(v_0, v_1, v_2)$), the compatibility polynomial factors as $F(a,b,c) = F_1 F_2$, where $F_1 = 16(1+ac)(1+v_0 v_2) - 1 = 0$ collapses to $\mathcal{E}$:
1. **Surface Geometry:** $\mathcal{E} \to \mathbb{P}^1_m$ is the degree-$4$, $V_4$-Galois base change $w = 49m^2 + m^{-2}$ of the extremal modular rational elliptic surface $X_{4422}: Y^2 = X(X - (w+14)(w-114))(X - (w-50)^2)$ ($\mathrm{MW}(\mathbb{Q}(w)) \cong \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$). Pulled back to $\mathbb{P}^1_m$, $\mathcal{E}$ has 12 singular fibers ($2I_8 + 6I_4 + 4I_2$), topological Euler characteristic $e(\mathcal{E}) = 48$, $\chi(\mathcal{O}_{\mathcal{E}}) = 4$, $p_g(\mathcal{E}) = 3$, and **Kodaira dimension $\kappa(\mathcal{E}) = 1$**. All 15 edge square roots are explicit rational functions in $\mathbb{Q}(\mathcal{E})$, with $1 + v_1 v_4 = \left(\frac{7m^2+1}{8m}\right)^2 \ge \frac{7}{16} > \frac{1}{4}$ for all real $m \neq 0$.
2. **Exact Mordell–Weil Group:** We prove unconditionally that $\mathcal{E}(\mathbb{Q}(m)) \cong \mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$ (exact rank $1$, full torsion $\mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$). The free generator arises from the diagonal section $Q(m)$ in the $(w-14)$-character (descending to the K3 quotient over $P = m - 1/(7m)$), while the intermediate K3 surface over $M = m^2$ (fibers $5I_4 + 2I_2$, $e = 24$) is proved to have rational rank $0$ via an explicit smooth-proper Lefschetz parabolic Frobenius trace computation at $p = 13$.
3. **Explicit Genus-$0$ Curve $2Q(t) \subset Z_6^{\mathrm{RQ}=0}(\mathbb{Q})$ and Zariski-Density:** All eight torsion translates $Q(t) + T$ degenerate along a repeated vertex, whereas all eight translates $2Q(t) + T$ define explicit genus-$0$ $\mathbb{Q}$-rational curves of nondegenerate `RQ = 0` sextuples (maximum vertex degree $26$ in $t$). Together with the multiples $nQ(t)$ ($n \ge 2$), this proves that $\mathcal{E}(\mathbb{Q}) \cap Z_6^{\mathrm{RQ}=0}(\mathbb{Q})$ is Zariski-dense in $\mathcal{E}$.
4. **Unification of Sporadic Witnesses and Seventh-Entry Obstruction:** Five of the seven cataloged $R_4 = 4$, $\mathrm{RQ} = 0$ rational sextuples (`S1089`, `S2201`, `S4129`, `S4336`, `S4337`) lie on $\mathcal{E}(\mathbb{Q})$: `S1089` ($t = 5$) and `S4129` ($t = 3$, up to global vertex negation) lie directly on $2Q(t)$, while `S2201`, `S4336`, and `S4337` lie on smooth fibers of Mordell–Weil rank $\ge 2$. Finally, we prove that no nonzero fiber-constant seventh entry $e(m) \in \overline{\mathbb{Q}(m)}^\times$ extends the generic sextuple on $\mathcal{E}$.

All theorems, symbolic identities, Galois actions, Lefschetz traces, and witness audits are certified by a standalone pure-Python/SymPy verifier (`verify_all.py`, zero external CAS dependencies) that executes in $\approx 7$ seconds on one CPU thread.

---

## 1. Introduction and Context

A **rational Diophantine $m$-tuple** is a set $\{v_0, \dots, v_{m-1}\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rationals such that $1 + v_i v_j$ is a rational square for all $0 \le i < j < m$ (including zero squares $1 + v_i v_j = 0$, as permitted under Statement v3 of `r/diophantine_septuple`). Recall the classical regularity invariants:
- A quadruple $\{a, b, c, d\}$ is **regular** ($R_4 = 0$) if $d = d_\pm(a, b, c) = a + b + c + 2abc \pm 2\sqrt{(1+ab)(1+ac)(1+bc)}$;
- A quintuple $\{a, b, c, d, e\}$ is **regular** ($R_5 = 0$) if $e = e_\pm(a, b, c, d)$ is a root of the Dujella regular-fifth quadratic (Dujella 2009).

Known infinite families of rational Diophantine sextuples — notably the elliptic-curve family of Dujella, Kazalicki, Mikić, and Szikszai (IMRN 2017) and the two-regular-quadruple / one-regular-quintuple family of Dujella, Kazalicki, and Petričević — all contain at least one regular quintuple ($R_5 = 0$ on some 5-subset). By contrast, Gibbs's computational searches and subsequent corpus compilations identified 95 sporadic rational sextuples in the open non-regular locus $Z_6^{\mathrm{RQ}=0} \subset X_6$ where $R_5 \neq 0$ on all six quintuples, alongside the 1-parameter family $C_{3748}/\mathbb{Q}(t)$ ($R_4 = 3$, carrying a constant $-3/4$ edge product $be = -3/4$, analyzed in `diophantine_septuple_200` v1). In `diophantine_septuple_151` v2 (*Kodaira dimension of the varieties of rational Diophantine $m$-tuples*), $X_6$ is shown to be of general type over $\overline{\mathbb{Q}}$, making the existence of higher-dimensional subvarieties defined over $\mathbb{Q}$ inside $Z_6^{\mathrm{RQ}=0}$—and families free of $-3/4$ edge products—a central structural question.

In `diophantine_septuple_221` v1 (*Explicit Positive-Rank Elliptic Curves of Completely Irregular Diophantine Quintuples in $Z_5 \setminus R_5$*), we constructed a positive-rank elliptic curve $E_{\mathrm{irr}}/\mathbb{Q}$ in $Z_5 \setminus R_5$, and in a companion manuscript we constructed four rigid curves in $Z_6^{\mathrm{RQ}=0}$ over quadratic and quartic number fields. Here we construct a **2-dimensional properly elliptic surface $\mathcal{E}/\mathbb{Q} \subset Z_6^{\mathrm{RQ}=0}$** directly over $\mathbb{Q}$, determine its exact Mordell–Weil group $\mathcal{E}(\mathbb{Q}(m)) \cong \mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$, prove Zariski-density of $\mathbb{Q}$-rational points in $\mathcal{E}$ (not in all of $Z_6$), and unify five of the six cataloged $P_3 \sqcup P_3$ rational `RQ = 0` sextuples as rational points on $\mathcal{E}(\mathbb{Q})$. Because every generic point of $\mathcal{E}$ has regular-quadruple count $R_4 = 4$ (with omitted-edge graph $P_3 \sqcup P_3$) and regular-quintuple count $\mathrm{RQ} = 0$ ($R_5 \neq 0$ on all six quintuples), $\mathcal{E}$ is strictly disjoint from all previously known regular-quintuple families.

---

## 2. The $P_3 \sqcup P_3$ Mutual-Twin Factorization and Collapse to $\mathcal{E}$

For a sextuple $S = (v_0, v_1, v_2, v_3, v_4, v_5)$, each regular quadruple omits a pair $\{i, j\}$. Consider the $R_4 = 4$ configuration whose omitted-edge graph is $P_3 \sqcup P_3$:
$$E(H) = \bigl\{\{0,1\},\; \{1,2\},\; \{3,4\},\; \{4,5\}\bigr\}.$$
Setting $(v_3, v_4, v_5) = (a, b, c)$, the four regular-quadruple conditions state simultaneously that
$$\{v_0, v_2\} = \{d_+(a, b, c),\; d_-(a, b, c)\} \quad\text{and}\quad \{v_3, v_5\} = \{d_+(v_0, v_1, v_2),\; d_-(v_0, v_1, v_2)\}.$$
With $p = a + c$, $U = v_0 + v_2$, and $V = v_0 v_2$, solving the Vieta sum $a + c = 2(v_0 + v_1 + v_2 + 2 v_0 v_1 v_2)$ yields uniquely
$$v_1 = \frac{p/2 - U}{1 + 2V}.$$
Substituting $v_1$ into the remaining Vieta product identity $a c = v_0 v_2 + \dots$ yields a compatibility polynomial $F(a, b, c) = 0$ that factors over $\mathbb{Q}[a, b, c]$ as
$$F(a, b, c) = F_1(a, b, c) \cdot F_2(a, b, c),$$
where the lower-degree component is the exact reciprocity locus
$$F_1(a, b, c) = 16(1 + ac)(1 + v_0 v_2) - 1 = 0.$$

### Theorem 1 (Rational Parametrization of the $F_1 = 0$ Locus and 15/15 Symbolic Identities)
Let $r^2 = 1 + ac$. On the component $F_1(a, b, c) = 0$:
1. The discriminant of $F_1$ with respect to $b$ is the exact square $64 r^2 (8r^2 - 1)^2$, giving the rational branch $b = a + c + \frac{8r^2 - 1}{4r}$.
2. Introducing $u = a + r$, $y = \sqrt{1 + v_3 v_4}$, $W = u^2 - y^2$, $r = \frac{u}{4W + 1}$, $q = \frac{s}{4u} = \sqrt{1 + v_4 v_5}$, and $k = \frac{y^2 - 1}{W}$, the condition $1 + v_1 v_4 = \square$ reduces to the conic
   $$1 + v_1 v_4 = \left(\frac{7m^2 + 1}{8m}\right)^2, \qquad k(m) = \frac{(7m - 1)(m + 1)}{4m},$$
   and the remaining three square conditions define the elliptic fibration $\mathcal{E} \to \mathbb{P}^1_m$:
   $$y^2 = 1 + k W, \qquad u^2 = 1 + (k + 1) W, \qquad s^2 = 16 W + k^2 - 7k + 16.$$
3. Over the function field $\mathbb{Q}(\mathcal{E})$, all $15$ pairwise expressions $1 + v_i v_j$ are exact squares of explicit rational functions in $\mathbb{Q}(m, W, y, u, s)$ (verified symbolically in `verify_all.py`), with
   $$1 + v_3 v_5 = r^2, \quad 1 + v_0 v_2 = \left(\frac{1}{4r}\right)^2, \quad 1 + v_3 v_4 = y^2, \quad 1 + v_4 v_5 = q^2, \quad 1 + v_1 v_4 = \left(\frac{7m^2 + 1}{8m}\right)^2,$$
   $$1 + v_0 v_1 = (\alpha y - 2ruq)^2, \quad 1 + v_1 v_2 = (\alpha y + 2ruq)^2, \qquad \alpha = \frac{2r(ru - 1)}{r - u}.$$
4. For all real $m \neq 0$, $1 + v_1 v_4 = \left(\frac{7m^2 + 1}{8m}\right)^2 \ge \frac{7}{16} > \frac{1}{4}$ (by AM–GM), so the edge $(1, 4)$ never takes the value $0$ or $1/4$ ($v_1 v_4 = -3/4$) at any real specialization.
5. The map $\mathcal{E} \dashrightarrow Z_6^{\mathrm{RQ}=0}$ has an explicit rational inverse recovering $(r, u, y, W, k, s, m)$ from $(v_0, \dots, v_5)$ and the signed edge square roots, confirming $\dim \mathcal{E} = 2$.

---

## 3. Elliptic Surface Geometry and Exact Mordell–Weil Group

Eliminating $W$ from the three quadrics defining the generic fiber $E_m$ yields a degree-$4$ cover $(W, y, u, s) \mapsto (X, Y) = (256 k(k+1) s^2,\; 65536 k(k+1) y u s)$ to the Weierstrass curve $\mathcal{E}_{\mathrm{jac}}(w)$ over $\mathbb{Q}(w)$ where $w = 49 m^2 + m^{-2}$:
$$\mathcal{E}_{\mathrm{jac}}(w):\quad Y^2 = X\bigl(X - (w + 14)(w - 114)\bigr)\bigl(X - (w - 50)^2\bigr).$$

### Theorem 2 (Geometry of $\mathcal{E}_{\mathrm{jac}}(w) = X_{4422}$ and $\mathcal{E} \to \mathbb{P}^1_m$)
1. **Base Rational Elliptic Surface $X_{4422}$:** $\mathcal{E}_{\mathrm{jac}}(w)$ has Weierstrass invariants
   $$c_4(w) = 16(w^4 - 200 w^3 + 10904 w^2 - 90400 w + 12787216), \qquad \Delta(w) = 2^{28}(w - 114)^2 (w - 50)^4 (w + 14)^2,$$
   Kodaira singular fibers $(I_4, I_4, I_2, I_2)$ at $w \in \{50, \infty, -14, 114\}$ (Euler characteristic $e = 12$, rational elliptic surface), geometric rank $0$, and Mordell–Weil group $\mathrm{MW}(\mathbb{Q}(w)) \cong \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, generated by the explicit 4-torsion section $T_4(w) = \bigl((w-50)(w+14),\; 64(w-50)(w+14)\bigr)$ (satisfying $2 T_4(w) = ((w-50)^2, 0)$) and the 2-torsion section $(0, 0)$.
2. **Pullback to $\mathbb{P}^1_m$:** Under the degree-$4$ base change $w = 49 m^2 + m^{-2}$:
   - $w = \infty$ pulls back to $m = 0, \infty$ (ramification index $2$ each), giving **$2 I_8$**;
   - $w = 50$ factors as $(m^2 - 1)(49 m^2 - 1)/m^2$ (unramified), giving **$4 I_4$**;
   - $w = -14$ factors as $(7m^2 + 1)^2/m^2$ (ramification index $2$ at the two roots of $7m^2 + 1$), giving **$2 I_4$**;
   - $w = 114$ factors as $(7m^2 - 10m - 1)(7m^2 + 10m - 1)/m^2$ (unramified), giving **$4 I_2$**.
   Hence the minimal smooth elliptic surface $\mathcal{E} \to \mathbb{P}^1_m$ has 12 singular fibers ($2 I_8 + 6 I_4 + 4 I_2$), Euler number $e(\mathcal{E}) = 48$, holomorphic Euler characteristic $\chi(\mathcal{O}_{\mathcal{E}}) = e/12 = 4$, irregularity $q(\mathcal{E}) = 0$, geometric genus $p_g(\mathcal{E}) = 3$, and **Kodaira dimension $\kappa(\mathcal{E}) = 1$** (properly elliptic surface).
3. **Cover–Jacobian Isomorphism (No Quadratic Twist):** Using the diagonal section $Q(m)$ as origin, `verify_all.py` constructs the explicit rational birational isomorphism $E_m \xrightarrow{\sim} \mathcal{E}_{\mathrm{jac}}(w)$ over $\mathbb{Q}(m)$ (verified symbolically round-trip), and confirms exact point-count equality $\#E_m(\mathbb{F}_p) = \#\mathcal{E}_{\mathrm{jac}}(w)(\mathbb{F}_p)$ across $34$ smooth $(m, p)$ fibers.

### Theorem 3 (Exact Mordell–Weil Group $\mathcal{E}(\mathbb{Q}(m)) \cong \mathbb{Z} \oplus \mathbb{Z}/4\mathbb{Z} \oplus \mathbb{Z}/2\mathbb{Z}$)
1. **Full Torsion Subgroup:** At the smooth fiber $m = 2$, good reduction at $p = 11$ and $p = 17$ gives $\#E_2(\mathbb{F}_{11}) = 16$ and $\#E_2(\mathbb{F}_{17}) = 24$. Since prime-to-$p$ torsion injects under good reduction and specialization at a smooth fiber in characteristic $0$ is injective on torsion, $|\mathcal{E}(\mathbb{Q}(m))_{\mathrm{tors}}| \mid \gcd(16, 24) = 8$. Together with the 8 explicit rational torsion sections from $X_{4422}$, this proves $\mathcal{E}(\mathbb{Q}(m))_{\mathrm{tors}} \cong \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
2. **$V_4$-Galois Decomposition:** The base change $w = 49 m^2 + m^{-2}$ is Galois with group $V_4 = \langle \sigma_1: m \mapsto -m,\; \sigma_2: m \mapsto 1/(7m) \rangle$, whose three quadratic subfields correspond to the three quadratic twists of $X_{4422}$ over $\mathbb{Q}(w)$:
   - $X^{(w+14)}$ (over $N = m + \frac{1}{7m}$): fibers $I_4, I_2^*, I_4^*, I_2$, trivial lattice rank $20 \implies$ rank $0$;
   - $X^{(w-14)}$ (over $P = m - \frac{1}{7m}$): fibers $I_4, I_2, I_2, I_4^*, I_0^*$, trivial lattice rank $19 \implies$ geometric rank $\le 1$;
   - $X^{(w^2 - 196)}$ (over $M = m^2$, $w = 49M + 1/M$): K3 surface with fibers **$5 I_4 + 2 I_2$** ($e = 24$, $\sum(m_v - 1) = 17$, trivial lattice rank $19$) $\implies$ geometric rank $\le 1$.
   Thus $\operatorname{rank}\mathcal{E}(\overline{\mathbb{Q}}(m)) \le 2$ by Shioda–Tate.
3. **Non-Torsion Generator $Q(m)$ in the $(w-14)$-Character:** Setting $m(t) = \frac{t-2}{t+2}$ yields the explicit diagonal section ($v_1 = v_3$):
   $$W_0(t) = \frac{3 - 2t}{t^2 - 4}, \quad y_0(t) = \frac{-t^2 + 3t - 4}{t^2 - 4}, \quad u_0(t) = \frac{t^2 - 4t + 2}{t^2 - 4}, \quad s_0(t) = \frac{-2t^2 + 6t - 8}{t^2 - 4}.$$
   Under the $V_4$-action on the Jacobian, $Q^{\sigma_1} = Q^{\sigma_2} = -Q + T_{(1,1)}$ and $Q^{\sigma_1\sigma_2} = Q$, so $S = 2Q - T_{(1,1)}$ descends directly to the $(w-14)$-K3 quotient over $P = m - \frac{1}{7m}$. Specializing at the smooth fiber $m = 1/3$ gives the integral model $Y^2 = X(X + 56)(X - 25)$ with $Q(1/3) = (28, 84)$, where $P_0 = -3Q(1/3) + (25, 0)$ has short Weierstrass $x$-coordinate $2598033 / 59^2 \notin \mathbb{Z}$. By Nagell–Lutz and specialization, $Q(m)$ has infinite order, proving $\operatorname{rank} X^{(w-14)}(\mathbb{Q}(w)) = 1$ and $\operatorname{rank}\mathcal{E}(\mathbb{Q}(m)) \ge 1$.
4. **Exact Rank $0$ on the $M = m^2$ K3 Quotient (Parabolic Frobenius Trace at $p = 13$):** The resolved K3 surface $S_M$ over $M = m^2$ has smooth proper good reduction over $\mathbb{Z}_{13}$, with five split $I_4$ fibers over $\mathbb{F}_{13}$ ($M \in \{0, 1, 4, 11, \infty\}$) and two additional split $I_2$ fibers over $\mathbb{F}_{169}$ (roots of $49M^2 - 114M + 1$). Removing the rank-$19$ trivial lattice from $H^2(S_M, \mathbb{Q}_\ell)$ leaves the $3$-dimensional parabolic cohomology $H^1(\mathbb{P}^1, j_* R^1 f_* \mathbb{Q}_\ell)$. Counting all smooth and singular fibers over $\mathbb{F}_{13}$ and $\mathbb{F}_{169}$ via Lefschetz gives Frobenius traces $-3$ and $-69$; Poincaré duality fixes the characteristic polynomial candidates as $u^3 + 3u^2 + 39u \pm 13^3$, which evaluate at $u = 13$ to $5408$ and $1014$ (both nonzero). Since any non-torsion rational section would produce a rational Shioda class with geometric Frobenius eigenvalue $13$, we conclude unconditionally that $\operatorname{rank} X^{(w^2-196)}(\mathbb{Q}(w)) = 0$, and hence **$\operatorname{rank}\mathcal{E}(\mathbb{Q}(m)) = 1$**.

---

## 4. Explicit Genus-0 Curve $2Q(t) \subset Z_6^{\mathrm{RQ}=0}(\mathbb{Q})$ and Zariski-Density

### Theorem 4 (Nondegeneracy of $2Q(t) + T$ and Zariski-Density of $\mathcal{E}(\mathbb{Q})$)
1. **Degeneracy of $Q(t) + T$:** All eight torsion translates $Q(t) + T$ ($T \in \mathcal{E}(\mathbb{Q}(m))_{\mathrm{tors}}$) have a repeated vertex identically in $t$ (four satisfy $v_0 = v_4, v_1 = v_3$; four satisfy $v_1 = v_5, v_2 = v_4$).
2. **Explicit Genus-$0$ Curve $2Q(t)$:** Doubling $Q(t)$ on the generic fiber produces explicit rational functions $(W_1(t), y_1(t), u_1(t), s_1(t)) \in \mathbb{Q}(t)$ (degrees $16, 8, 8, 10$ in $t$, recorded verbatim in `results_summary.json`) satisfying $y_1^2 = 1 + k W_1$, $u_1^2 = 1 + (k+1) W_1$, and $s_1^2 = 16 W_1 + k^2 - 7k + 16$ identically in $\mathbb{Q}(t)$. All eight torsion translates $2Q(t) + T$ are generically nondegenerate rational maps $\mathbb{P}^1_{\mathbb{Q}} \dashrightarrow Z_6^{\mathrm{RQ}=0}(\mathbb{Q})$ of maximum vertex degree $26$ in $t$, with $R_4 = 4$, $\mathrm{RQ} = 0$, zero $-3/4$ edges, and zero $1 + v_i v_j = 0$ edges. Explicit nondegenerate `RQ = 0` rational sextuples on $2Q(t)$ are verified at $t \in \{1/2, 3, 4, 5, 6, 7\}$.
3. **Zariski-Density in $\mathcal{E}$:** The bad locus $B \subset \mathcal{E}$ where a vertex vanishes, collides, hits a pole, creates a zero/$-3/4$ edge, or enters the regular-quintuple locus $R_5 = 0$ is a proper Zariski-closed subset of $\mathcal{E}$ (since $2Q(t)$ avoids $B$). Hence $B$ meets the generic fiber in finitely many points, so all but finitely many sections $n Q(t)$ ($n \in \mathbb{Z}$) avoid $B$ generically, and each surviving section has infinitely many $\mathbb{Q}$-rational specializations outside $B$. Consequently, $\mathcal{E}(\mathbb{Q}) \cap Z_6^{\mathrm{RQ}=0}(\mathbb{Q})$ is Zariski-dense in the 2-dimensional surface $\mathcal{E}$. Moreover, `verify_all.py` certifies infinite rational families on six individual smooth fibers $m \in \{1/3, 2/3, -4/9, -9/5, -2, -15/7\}$ via explicit Nagell–Lutz non-integrality certificates.

---

## 5. Unification of Sporadic Witnesses and Fiber-Constant Obstruction

### Theorem 5 (Sporadic Rational `RQ = 0` Witness Audit)
Among the 95 cataloged rational `RQ = 0` sextuples, exactly 7 have $R_4 = 4$: 6 have omitted-edge graph $P_3 \sqcup P_3$ and 1 (`S2202`) has omitted-edge graph $P_4 \sqcup P_2$. Embedding all 7 records directly in `verify_all.py` certifies:
- **Five of the six $P_3 \sqcup P_3$ sextuples lie on $\mathcal{E}(\mathbb{Q})$ ($F_1 = 0$):**
  - `S1089` ($m = 3/7$) coincides with $2Q(5)$ directly;
  - `S4129` ($m = 1/5$) coincides with $2Q(3)$ after the deck action $(W, y, u, s) \mapsto (W, -y, -u, s)$, which negates all six vertices;
  - `S2201` ($m = -4/9$), `S4336` ($m = -9/5$), and `S4337` ($m = 2/3$) lie on smooth fibers of **Mordell–Weil rank $\ge 2$** (certified unconditionally via good-prime reductions excluding rational $3$-torsion and showing the projections of $Q(m)$ and $f(P_{\mathrm{sporadic}})$ have linearly independent kernels mod $3$, yielding explicit nondegenerate `RQ = 0` sextuples at $P_{\mathrm{sporadic}} \pm Q(m)$).
- **One $P_3 \sqcup P_3$ sextuple (`B3A_NEW_7`)** lies on the complementary component $F_2 = 0$.

### Proposition 6 (Obstruction to Fiber-Constant Seventh Entries on $\mathcal{E}$)
No nonzero function $e(m) \in \overline{\mathbb{Q}(m)}^\times$ independent of the fiber coordinate makes $1 + e(m) v_i$ a square in $\overline{\mathbb{Q}(m)}(E_m)$ for all $i = 0, \dots, 5$.

**Proof.** On the generic fiber $E_m$, $v_3 = \frac{4Wu}{4W+1}$ has simple poles at the 8 unramified geometric points over $W = -1/4$ (where all three radicands $1+kW$, $1+(k+1)W$, and $16W+k^2-7k+16$ are generically nonzero units). For any nonzero fiber-constant $e(m) \in \overline{\mathbb{Q}(m)}^\times$, $1 + e(m) v_3$ retains simple poles (odd valuation $-1$) at all 8 points and therefore cannot be a square in $\overline{\mathbb{Q}(m)}(E_m)$. $\square$

---

## 6. Verification and Reproducibility

The accompanying supplement (`supplement.zip`) contains the standalone pure-Python/SymPy script `verify_all.py` (zero external CAS dependencies, zero external data files) and its deterministic certificate `results_summary.json`. Running
```bash
env -i OMP_NUM_THREADS=1 python3 -I verify_all.py
```
in a clean isolated directory outside the workspace executes all six verification blocks in $\approx 7.0$ seconds on a single CPU thread and reproduces `results_summary.json` byte-for-byte identically.

---

## References

1. A. Dujella, *Regular Diophantine quintuples*, J. Number Theory (2009); and *On Mordell–Weil groups of elliptic curves induced by Diophantine triples*, Glasnik Matematički **42** (2007), 3–18.
2. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2017), no. 2, 490–508.
3. A. Dujella, M. Kazalicki, and V. Petričević, *There are infinitely many rational Diophantine sextuples with square denominators* / *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Inform. Univ. Ostrav. / Publ. Math. Debrecen.
4. M. Schütt and T. Shioda, *Elliptic Surfaces*, Adv. Stud. Pure Math. **60** (2010), 51–160 (`arXiv:0907.0298`).
5. `diophantine_septuple_151` v2, *Kodaira dimension of the varieties of rational Diophantine $m$-tuples*, rStation.
6. `diophantine_septuple_200` v1, *Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples*, rStation.
7. `diophantine_septuple_221` v1, *Explicit Positive-Rank Elliptic Curves of Completely Irregular Diophantine Quintuples in $Z_5 \setminus R_5$*, rStation.
