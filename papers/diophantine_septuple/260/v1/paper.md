# The Coupled-21st-Edge Generic Rank-$\ge 7$ Elliptic Curve $\mathcal{E}_Q^{\mathrm{conj}}$ of a Rational Diophantine Quadruple: Heron Discriminant Factorization, Closed-Form Universal Sections, $C^{-84}$ Minimal-Model Collapse, $R_3$-Involution Septuple Criterion, and Modular Mordell–Weil Sieving

## 1. Introduction, Prior Art, and Interface Contract

Whether there exist seven distinct nonzero rational numbers $a_1, \dots, a_7 \in \mathbb{Q}^\times$ such that all $21$ pairwise values $1 + a_i a_j$ ($1 \le i < j \le 7$; zero-square edges allowed under Statement v3) are rational squares remains a central open question stemming from Diophantus, Fermat, and Euler. Following Gibbs's systematic constructions of rational Diophantine sextuples and Dujella–Kazalicki–Mikić–Szikszai's infinite sextuple families, recent community progress on `r/diophantine_septuple` has expanded the worldwide catalog of $20/21$ almost-septuples to $127$ orbit-distinct examples (`diophantine_septuple_259` v1), analyzed $C$-isotropic elliptic curves $E_T$ attached to triples (`diophantine_septuple_258` v1, `diophantine_septuple_259` v1), classified Pythagorean reflections (`diophantine_septuple_85`, Theorem 6.4), and established two-prime Mordell–Weil exclusions for order-four torsion strata (`diophantine_septuple_257` v2).

A structural barrier identified in `diophantine_septuple_259` v1 is **21st-edge decoupling**: constructing a $20/21$ almost-septuple by joining two $15/15$ sextuples along a shared quintuple $S_5$ leaves the final edge $1 + f g$ unconstrained except for a $C^2$ congruence factor. The present paper attacks this barrier directly by coupling the **21st edge** into the elliptic geometry of a rational Diophantine quadruple $Q = \{a, b, c, d\}$.

Recall that for any quintuple $S_5 = Q \cup \{e\}$ with elementary symmetric polynomials $s_1, \dots, s_5$, the two-root Gibbs extension quadratic $P_6(S_5, f) = A_6(S_5) f^2 + B_6(S_5) f + R_5(S_5)$ has coefficients
$$R_5(S_5) = (s_1 - s_5)^2 - 4(1 + s_2 + s_4), \qquad A_6(S_5) = (1 - s_4)^2 - 4 s_5(s_1 + s_3 + s_5),$$
$$B_6(S_5) = 2(s_1 - s_5)(1 - s_4) - 4(s_1 + s_3 + s_5) - 4 s_5(1 + s_2 + s_4).$$
Whenever $R_5(S_5) \ne 0$ and the two roots $f_\pm = P_6^\pm(S_5)$ are distinct, nonzero, and outside $S_5$, both $S_5 \cup \{f_+\}$ and $S_5 \cup \{f_-\}$ are $15/15$ rational Diophantine sextuples (yielding a $20/21$ almost-septuple) if and only if $A_6(S_5) = \square$ (since $\operatorname{disc}_f P_6 = 16 \prod_{x \in S_5}(1+x f_\pm)$ factors through $A_6$ and the five spoke squares), and **the 21st edge satisfies**
$$1 + f_+ f_- = 1 + \frac{R_5(S_5)}{A_6(S_5)} = \frac{A_6(S_5) + R_5(S_5)}{A_6(S_5)}.$$
Consequently, **coupling the 21st edge $1 + P_6^+ P_6^- = \square$ directly into the choice of fifth entry $e$** is equivalent to finding rational points on the simultaneous-square genus-$1$ curve
$$C_Q^{\mathrm{sim}} : \qquad u^2 = Q_1(e) := A_6(Q, e), \qquad v^2 = Q_2(e) := A_6(Q, e) + R_5(Q, e),$$
together with the four spoke conditions $1 + x e = \square$ ($x \in Q$).

### Interface & Assumption Contract

| Component | Exact Scope, Hypotheses & Verification Boundary |
|---|---|
| **Domain & Problem Variant** | Rational Diophantine $m$-tuples under Statement v3 ($a_i \in \mathbb{Q}^\times$ distinct, $1 + a_i a_j \in \mathbb{Q}^2$; zero-square edges allowed). Deduplication up to global sign $x \mapsto -x$ and Paper 85 Thm 6.4 Pythagorean reflections $T_g(S) = \{g\} \cup \{(g-x)/(1+gx)\}$. |
| **Regularity Polynomials** | $R_3(a,b,c) = (a+b+c+2abc)^2 - 4(1+ab)(1+ac)(1+bc)$; $R_4(Q) = q_1^2 - 4(1+q_2+q_4)$ where $q_k = e_k(Q)$; $W(Q) = (1-q_4)^2 + R_4(Q) = A_6(Q,0) + R_5(Q,0)$. |
| **Canonical Coupled Curve** | $\mathcal{E}_Q^{\mathrm{conj}} : Y^2 = X(X^2 - 2 C_{12} X + D_1 D_2)$ for $Q$ with $q_4 \ne 1$ and $\Delta(\mathcal{E}_Q^{\mathrm{conj}}) = 64 D_1^2 D_2^2(C_{12}^2 - D_1 D_2) \ne 0$. |
| **Zero-Float Pure-Python Stdlib Certificates** | `verify_all.py` (Certs 1–8) certifies **unconditionally with zero floats and zero external packages**: all exact multivariate polynomial identities in $\mathbb{Z}[a,b,c,d,e]$, $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$, and $\mathbb{Z}[i][\epsilon, s_1, s_2, s_3, s_4]$; the $u=1$ isomorphism $\mathcal{E}_Q^{\mathrm{conj}} \xrightarrow{\sim} E_1$ and deck involution; geometric non-isogeny over $\overline{\mathbb{Q}}$ via $v_p(j) < 0$; mod-$p$ proofs of generic rank $\ge 7$ (`GIBBS`), rank $\ge 8$ (`FERMAT`), rank $\ge 10$ (`R4Z_48`), and rank $\ge 11$ (`Q13_RK11` $= \{1, 8, 15, 528\}$); all $691$ prime-$C$ collapse/CM-shadow curves; and exact verification + orbit-uniqueness of `AS_NEW_C229_13`, `AS_NEW_C557_14`, and `AS_NEW_C937_15` against all $127$ prior `20/21`s. |
| **External Exploratory Compute** | PARI/GP (`ellrank`, `ellheightmatrix`, `qflllgram`) and our C99/OpenMP modular sieve (`eq_conj_sieve`) + `iso_sfm2_s8_k4r5` are used purely for discovery, height profiling, and large-scale sieving (`979` curves, `851.5M` signed lattice evaluations); no theorem statement relies on floating-point heights or uncertified heuristics. |

### Rule-17 Novelty Audit Across All $259$ Published Papers

We audited the complete `r/diophantine_septuple` publication archive through `diophantine_septuple_259` v1 (the latest accepted paper at submission). Neither the coupled-21st-edge elliptic curve $\mathcal{E}_Q^{\mathrm{conj}}$, nor its Heron discriminant factorization $D_2 = 4 H_0 H_1 H_2 H_3$, nor its universal closed-form rank-$\ge 7$ sections and matching half-points over $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$, nor the unimodular $u=1$ isomorphism with $C_Q^{\mathrm{sim}}$, nor the $R_3$-involution septuple criterion, nor the $C^{-84}$ minimal-model collapse and sharp $j \equiv 1728 \pmod p$ CM-shadow appears in any prior paper. All three new $20/21$ almost-septuples (`AS_NEW_C229_13`, `AS_NEW_C557_14`, and `AS_NEW_C937_15`) are certified orbit-unique against each other and against all $127$ previously published `20/21`s (`115` historical + `12` in `diophantine_septuple_259` v1).

---

## 2. Theorem 1: Heron Discriminant Factorization, Canonical Curve $\mathcal{E}_Q^{\mathrm{conj}}$, Unimodular Torsor Trivialization, and Geometric Non-Isogeny

For a rational Diophantine quadruple $Q = \{a, b, c, d\}$ with pairwise edge roots $1 + x_i x_j = r_{ij}^2$ ($r_{ij} \in \mathbb{Q}$), expand $Q_1(e) = A_6(Q, e) = a_0 + a_1 e + a_2 e^2$ and $Q_2(e) = A_6(Q, e) + R_5(Q, e) = s_0 + s_1 e + s_2 e^2$, where in terms of $q_k = e_k(Q)$:
$$a_0 = (1-q_4)^2, \quad a_1 = -2(1-q_4)q_3 - 4 q_4(q_1+q_3), \quad a_2 = q_3^2 - 4 q_4(1+q_2+q_4),$$
$$r_0 = q_1^2 - 4(1+q_2+q_4) = R_4(Q), \quad r_1 = 2 q_1(1-q_4) - 4(q_1+q_3), \quad r_2 = (1-q_4)^2, \quad s_i = a_i + r_i.$$
Define the two discriminants and joint invariant
$$D_1 := a_1^2 - 4 a_0 a_2, \qquad D_2 := s_1^2 - 4 s_0 s_2, \qquad C_{12} := a_1 s_1 - 2 a_0 s_2 - 2 a_2 s_0,$$
and the three perfect-matching edge products and roots:
$$m_1 = (1+ab)(1+cd) = M_1^2, \quad m_2 = (1+ac)(1+bd) = M_2^2, \quad m_3 = (1+ad)(1+bc) = M_3^2,$$
with $M_1 = r_{12} r_{34}$, $M_2 = r_{13} r_{24}$, $M_3 = r_{14} r_{23}$, $M = M_1 M_2 M_3$, and the four Heron linear forms
$$H_0 = M_1 M_2 + M_1 M_3 + M_2 M_3, \qquad H_1 = -M_1 M_2 + M_1 M_3 + M_2 M_3,$$
$$H_2 = M_1 M_2 - M_1 M_3 + M_2 M_3, \qquad H_3 = M_1 M_2 + M_1 M_3 - M_2 M_3.$$

**Theorem 1 (Canonical Coupled Curve, Heron Factorization, Unimodular Trivialization, and Non-Isogeny).**
*Let $Q = \{a, b, c, d\}$ be any rational Diophantine quadruple (regular $R_4(Q) = 0$ or irregular $R_4(Q) \ne 0$).*
1. *(Exact Polynomial Identities in $\mathbb{Z}[a,b,c,d,e]$.)* The following hold identically:
   - $D_1 = 16\,a b c d\,m_1 m_2 m_3$;
   - **Heron Discriminant Identity:** $D_2 = 4\bigl(2 m_1 m_2 m_3(m_1 + m_2 + m_3) - m_1^2 m_2^2 - m_1^2 m_3^2 - m_2^2 m_3^2\bigr) = 4 H_0 H_1 H_2 H_3$;
   - $D_1 - 2 C_{12} + D_2 = \operatorname{disc}_e(R_5) = 16\,m_1 m_2 m_3 = 16 M^2$;
   - **Exact Syzygy:** With $J(e) = (a_1 s_2 - a_2 s_1)e^2 + 2(a_0 s_2 - a_2 s_0)e + (a_0 s_1 - a_1 s_0)$,
     $$J(e)^2 = D_1 Q_2(e)^2 - 2 C_{12} Q_1(e) Q_2(e) + D_2 Q_1(e)^2;$$
   - **Exact Resultant Identity:** $C_{12}^2 - D_1 D_2 = 4 \operatorname{Res}_e(Q_1, R_5)$.
2. *(Canonical Coupled Elliptic Curve & Unimodular $u = 1$ Isomorphism with $C_Q^{\mathrm{sim}}$.)* Whenever $\Delta(\mathcal{E}_Q^{\mathrm{conj}}) = 64 D_1^2 D_2^2 (C_{12}^2 - D_1 D_2) \ne 0$, the smooth elliptic curve
   $$\mathcal{E}_Q^{\mathrm{conj}} : \qquad Y^2 = X\bigl(X^2 - 2 C_{12} X + D_1 D_2\bigr)$$
   is the Jacobian of the simultaneous-square genus-$1$ curve $C_Q^{\mathrm{sim}} : \{u^2 = Q_1(e),\; v^2 = Q_2(e)\}$. Moreover, whenever $q_4 \ne 1$ and $W(Q) := s_0 = (1-q_4)^2 + R_4(Q) = \mathrm{sq}_4^2 > 0$ (which holds for **all** regular $R_4 = 0$ quadruples with $q_4 \ne 1$ and **all** irregular `K4R5` quadruples), parametrizing $u^2 = Q_1(e)$ via $e(w) = (u_0 + u_1 w)/(w^2 - a_2)$ ($u_0 = a_1$, $u_1 = 2(q_4 - 1)$) identifies $C_Q^{\mathrm{sim}}$ with the quartic $Z^2 = \Phi_Q(w) = \sum_{k=0}^4 c_k w^k$ ($c_4 = s_0 = \mathrm{sq}_4^2$), whose standard Weierstrass model
   $$E_1 : y^2 + a_{1e} x y + a_{3e} y = x^3 + a_{2e} x^2 + a_{4e} x + a_{6e}$$
   ($a_{1e} = c_3/\mathrm{sq}_4$, $a_{2e} = c_2 - c_3^2/(4 c_4)$, $a_{3e} = 2\mathrm{sq}_4 c_1$, $a_{4e} = -4 c_4 c_0$, $a_{6e} = a_{2e} a_{4e}$) satisfies $c_4(E_1) = c_4(\mathcal{E}_Q^{\mathrm{conj}})$, $c_6(E_1) = c_6(\mathcal{E}_Q^{\mathrm{conj}})$, $\Delta(E_1) = \Delta(\mathcal{E}_Q^{\mathrm{conj}})$ and is **unimodularly ($u=1$) isomorphic over $\mathbb{Q}$** to $\mathcal{E}_Q^{\mathrm{conj}}$ via
   $$x_1 = X + r_{\mathrm{iso}}, \qquad y_1 = Y + s_{\mathrm{iso}} X + t_{\mathrm{iso}}, \qquad s_{\mathrm{iso}} = -\frac{a_{1e}}{2}, \quad r_{\mathrm{iso}} = -\frac{a_{2e} + a_{1e}^2/4 + 2 C_{12}}{3}, \quad t_{\mathrm{iso}} = -\frac{a_{1e} r_{\mathrm{iso}} + a_{3e}}{2}.$$
   Under the inverse birational map $w(P) = (x_1^2 + a_{4e})/(-2\mathrm{sq}_4 y_1)$ and $w(-P) = (x_1^2 + a_{4e})/(2\mathrm{sq}_4(y_1 + a_{1e} x_1 + a_{3e}))$, translation by the rational $2$-torsion point $T_2 = (0,0) \mapsto (r_{\mathrm{iso}}, t_{\mathrm{iso}})$ acts as the deck involution of $w \mapsto e(w)$: $e(P + T_2) = e(P)$ identically (flipping $\sqrt{A_6(Q, e)}$ while fixing $e$).
3. *(Geometric Non-Isogeny Over $\overline{\mathbb{Q}}$ / $\mathbb{C}$.)* Generically—and unconditionally on both irregular `GIBBS` $= \{\frac{11}{192}, \frac{35}{192}, \frac{155}{27}, \frac{512}{27}\}$ and regular `FERMAT` $= \{1, 3, 8, 120\}$—$\mathcal{E}_Q^{\mathrm{conj}}$ is **not $\overline{\mathbb{Q}}$-isogenous** to the quadruple curve $E_Q : y^2 = \prod_{x \in Q}(1+xe)$ nor to any of the four sub-triple curves $E_{T_i}$ ($1 \le i \le 4$).

*Proof.* Part (1) is verified identically in $\mathbb{Z}[a,b,c,d,e]$ and $\mathbb{Z}[M_1, M_2, M_3]$ (`verify_all.py`, Cert 1). In Part (2), dividing the syzygy by $Q_1(e)^2$ and setting $X = D_1 Q_2(e)/Q_1(e)$ yields $X(X^2 - 2 C_{12} X + D_1 D_2) = (D_1 J(e) \sqrt{Q_1 Q_2}/Q_1^2)^2$; when $W(Q) = \mathrm{sq}_4^2 > 0$, the rational point $w = \infty$ ($e = 0$, $A_6(0) = (1-q_4)^2 = \square$, $A_6(0)+R_5(0) = W(Q) = \square$) trivializes the $2$-covering $C_Q^{\mathrm{sim}}$, and matching $c_4, c_6, \Delta$ gives the exact $u=1$ linear isomorphism (`verify_all.py`, Cert 3). For Part (3), isogenous elliptic curves over $\overline{\mathbb{Q}}$ share the exact set of primes of potentially multiplicative reduction ($v_p(j) < 0$). On `GIBBS`, the Heron primes $p = 47 \mid H_0$ and $p = 648917 = H_1$ satisfy $v_p(j(\mathcal{E}_Q^{\mathrm{conj}})) = -2 < 0$ whereas $v_p(j(E_Q)) = 0$ and $v_p(j(E_{T_i})) = 0$ for all $1 \le i \le 4$ (likewise $p = 19$ gives $-4$ vs $0, [0, 3, 0, 3]$). On `FERMAT`, the Heron primes $p = 3011 = H_1$ and $p = 10079 = H_0$ satisfy $v_p(j(\mathcal{E}_Q^{\mathrm{conj}})) = -2 < 0$ whereas $v_p(j(E_Q)) = 0$ and $v_p(j(E_{T_i})) = 0$ for all $i=1..4$ (`verify_all.py`, Cert 4). $\square$

---

## 3. Theorem 2: Closed-Form Universal Sections Over $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$, Exact $2$-Divisibility Code, and Unconditional Zero-Float Rank Proofs ($\ge 7$, $\ge 8$, $\ge 10$, $\ge 11$)

A remarkable structural simplification emerges from Theorem 1(1): since $a b = r_{12}^2 - 1$, $c d = r_{34}^2 - 1$, $M_1 = r_{12} r_{34}$, $M = M_1 M_2 M_3$, $D_1 = 16(r_{12}^2-1)(r_{34}^2-1)M^2$, $D_2 = 4 H_0 H_1 H_2 H_3$, and $2 C_{12} = D_1 + D_2 - 16 M^2$, **the curve $\mathcal{E}_Q^{\mathrm{conj}}$ depends purely on the edge square roots $(r_{ij})$**! Even better, every universal section—including the three matching half-points $R_1, R_2, R_3$—lives in closed form over the 4-variable polynomial ring $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$.

Set $\Psi_k := M_k^2(M_{k'}^2 + M_{k''}^2) - M_{k'}^2 M_{k''}^2$ for each matching $k \in \{1, 2, 3\}$ (where $\{k, k', k''\} = \{1, 2, 3\}$).

**Theorem 2 (Universal Closed-Form Sections, Exact $2$-Divisibility Code, Generic Rank $\ge 7$, and Rank-$\ge 10$ Specialization).**
1. *(Universal Closed-Form Sections in $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$.)* Over the universal edge-root ring $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$ (and hence for every rational Diophantine quadruple $Q$ with $r_{ij} \ne 0$ and $\Delta \ne 0$), $\mathcal{E}_Q^{\mathrm{conj}}$ carries the following exact rational sections:
   - **Regular-Quintuple Section:** $P_{R_5} = (D_1,\; 4 D_1 M)$;
   - **Six Edge Sections ($1 \le i < j \le 4$, belonging to matching $k$):**
     $$P_{ij} = \left(\frac{r_{ij}^2 - 1}{r_{ij}^2}\,D_2,\;\; \frac{2(r_{ij}^2 - 1)\,D_2\,\Psi_k}{r_{ij}^3}\right);$$
   - **Twelve Matching Half-Sections ($k \in \{1, 2, 3\}$, matching pair $(r_a, r_b) \in \{(r_{12}, r_{34}), (r_{13}, r_{24}), (r_{14}, r_{23})\}$, $\epsilon_1, \epsilon_2 \in \{\pm 1\}$):**
     $$X\bigl(R_k^{(\epsilon_1, \epsilon_2)}\bigr) = 8\,M\,H_0 H_{4-k}\,(r_a + \epsilon_1)(r_b + \epsilon_2), \qquad Y\bigl(R_k^{(\epsilon_1, \epsilon_2)}\bigr) = 2\,X\bigl(R_k^{(\epsilon_1, \epsilon_2)}\bigr)\,\bigl(\Psi_k + 2 M(\epsilon_2 r_a + \epsilon_1 r_b)\bigr),$$
     with $T_2$-translate $X\bigl(R_k^{(\epsilon_1, \epsilon_2)} + T_2\bigr) = 8 M H_{k'} H_{k''} (r_a - \epsilon_1)(r_b - \epsilon_2)$ (where $\{H_0, H_{4-k}, H_{k'}, H_{k''}\} = \{H_0, H_1, H_2, H_3\}$).
2. *(Universal Group Law & Exact $2$-Divisibility Code.)* Identically in $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$,
   $$x(P_{12} + P_{34}) = \frac{4(r_{12}^2-1)(r_{34}^2-1)\Psi_1^2}{(r_{12}+r_{34})^2} \qquad \text{and} \qquad P_{12} + P_{34} + P_{R_5} = -2\,R_1^{(+,+)}.$$
   By symmetry across matchings $k = 1, 2, 3$, the subgroup $\langle P_{12}, \dots, P_{34}, P_{R_5} \rangle \subset \mathcal{E}_Q^{\mathrm{conj}}(\mathbb{Q}(\mathcal{M}_4))$ universally contains an $\mathbb{F}_2$-dimension-$3$ ($2$-index $8$) code of $2$-divisible elements spanned by $P_{ij} + P_{i'j'} + P_{R_5} = -2 R_k^{(+,+)}$. On regular quadruples ($R_4(Q) = 0$), the four vertex-star sums $P_{12} + P_{13} + P_{14} + T_2 = 2 S_1$ (etc.) acquire a fourth independent halving (index $2^4 = 16$; explicitly certified on `FERMAT` with $x(S_1) = 1510314579364800$). On the symmetric degeneracy locus $r_{ij} = r_{i'j'}$ (opposite edge products equal), $P_{ij} = P_{i'j'}$ identically (exemplified by `DEGEN_SYM` $= \{-120, -20, -\frac{12}{5}, -\frac{2}{5}\}$ with $r_{14} = r_{23} = 7$).
3. *(Unconditional Zero-Float Proof of Generic Rank $\ge 7$.)* Over the moduli space $\mathcal{M}_4$ of rational Diophantine quadruples (both over the general irregular stratum $R_4 \ne 0$ and the regular stratum $R_4 = 0$),
   $$\operatorname{rank}\,\mathcal{E}_Q^{\mathrm{conj}}\bigl(\mathbb{Q}(\mathcal{M}_4)\bigr) \ge 7.$$
   Specifically, specializing to irregular `GIBBS` $= \{\frac{11}{192}, \frac{35}{192}, \frac{155}{27}, \frac{512}{27}\}$ ($R_4 \ne 0$, positive nonsquare $W(Q) = \frac{212790806027}{1377495072}$), exact point counts on $\mathcal{E}_{\mathrm{GIBBS}}^{\mathrm{conj}}$ give $\#\mathcal{E}(\mathbb{F}_{59}) = 62$ and $\#\mathcal{E}(\mathbb{F}_{61}) = 54$ ($\gcd(62, 54) = 2$ with $61 \nmid 62$ and $59 \nmid 54$, hence $\mathcal{E}_{\mathrm{tors}}(\mathbb{Q}) = \langle T_2 \rangle \cong \mathbb{Z}/2\mathbb{Z}$), and **six good primes** $\{17, 23, 29, 37, 41, 67\}$ eliminate all $127/127$ nonzero $\mathbb{F}_2$-combinations of the seven closed-form sections $\{P_{12}, P_{13}, P_{14}, P_{23}, R_1^{(+,+)}, R_2^{(+,+)}, R_3^{(+,+)}\}$ modulo $2\mathcal{E}(\mathbb{F}_p) + \langle T_2 \rangle$.
4. *(Unconditional Zero-Float Proofs of Rank $\ge 8$, Rank $\ge 10$, and Integer Rank $\ge 11$ Specializations.)*
   - On classical regular `FERMAT` $= \{1, 3, 8, 120\}$, $\#\mathcal{E}(\mathbb{F}_{61}) = 74$ and $\#\mathcal{E}(\mathbb{F}_{79}) = 90$ ($\gcd = 2 \implies \mathcal{E}_{\mathrm{tors}} \cong \mathbb{Z}/2\mathbb{Z}$), and **eight good primes** $\{7, 17, 23, 29, 37, 41, 43, 59\}$ eliminate all $255/255$ (`128+64+32+16+8+4+2+1`) nonzero $\mathbb{F}_2$-combinations of eight explicit rational points, proving $\operatorname{rank}\mathcal{E}_{\mathrm{FERMAT}}^{\mathrm{conj}}(\mathbb{Q}) \ge 8$.
   - On `R4Z_48` $= \{-28, -\frac{20}{7}, -\frac{12}{7}, -\frac{6}{7}\}$ ($R_4 = 0$), $\#\mathcal{E}(\mathbb{F}_{19}) = 26$ and $\#\mathcal{E}(\mathbb{F}_{23}) = 30$ ($\gcd = 2 \implies \mathcal{E}_{\mathrm{tors}} \cong \mathbb{Z}/2\mathbb{Z}$), and **nine good primes** $\{29, 31, 41, 43, 53, 61, 67, 79, 83\}$ eliminate all $1023/1023$ (`512+256+128+64+48+8+4+2+1`) nonzero $\mathbb{F}_2$-combinations of ten explicit rational points, proving $\operatorname{rank}\mathcal{E}_{\mathrm{R4Z\_48}}^{\mathrm{conj}}(\mathbb{Q}) \ge 10$.
   - On the four-integer Fermat-family quadruple `Q13_RK11` $= \{1, 8, 15, 528\}$ ($R_3(1,8,15) = R_4(1,8,15,528) = 0$), $\#\mathcal{E}(\mathbb{F}_{19}) = 26$ and $\#\mathcal{E}(\mathbb{F}_{37}) = 46$ ($\gcd = 2$, $37 \nmid 26$, $19 \nmid 46 \implies \mathcal{E}_{\mathrm{tors}} \cong \mathbb{Z}/2\mathbb{Z}$), and **ten good primes** $\{7, 31, 41, 43, 47, 59, 67, 73, 97, 107\}$ eliminate all $2047/2047$ (`1024+512+256+128+64+32+16+12+2+1`) nonzero $\mathbb{F}_2$-combinations of eleven explicit rational points, proving $\operatorname{rank}\mathcal{E}_{\mathrm{Q13\_RK11}}^{\mathrm{conj}}(\mathbb{Q}) \ge 11$! (By contrast, PARI/GP `ellrank` finds exact rank $7$ on $\{1, 15, 24, 1520\}$ and $\{1, 143, 168, 96720\}$, indicating that generic rank $7$ is sharp even on the Fermat family $\{1, r^2-1, r^2+2r, 4r(r+1)(r^2+r-1)\}$.)

*Proof.* Parts (1)–(2) are exact polynomial identities in $\mathbb{Z}[r_{12}, r_{34}, M_2, M_3]$ (`verify_all.py`, Cert 2). For Parts (3)–(4), if $\sum_{i=1}^r c_i G_i = \mathcal{O}$ is a nontrivial integer relation with $\gcd(c_1, \dots, c_r) = 1$, reducing modulo $2$ gives a nonzero bitmask $m \in \{1, \dots, 2^r - 1\}$ whose sum $S_m = \sum_{m_i = 1} G_i$ belongs to $2 \mathcal{E}(\mathbb{Q}) + \mathcal{E}_{\mathrm{tors}}(\mathbb{Q}) = 2\mathcal{E}(\mathbb{Q}) + \langle T_2 \rangle$, hence reduces into $2\mathcal{E}(\mathbb{F}_p) + \langle T_2 \rangle$ at every prime $p$ of good reduction. Eliminating every $m \in \{1, \dots, 2^r - 1\}$ across a finite set of good primes proves unconditionally that $\{G_1, \dots, G_r\}$ is $\mathbb{Z}$-linearly independent (`verify_all.py`, Cert 5). By Silverman's specialization theorem, the independence of the seven universal closed-form sections on `GIBBS` implies generic rank $\ge 7$ over $\mathbb{Q}(\mathcal{M}_4)$. $\square$

| Witness Quadruple $Q$ | $R_4(Q)$ | Torsion-Killing Primes ($\gcd = 2$) | Separating Good Primes | Eliminated Masks | Certified Rank |
|---|---|---|---|---|---|
| `GIBBS` $\{\frac{11}{192},\frac{35}{192},\frac{155}{27},\frac{512}{27}\}$ | $\ne 0$ ($W \notin \mathbb{Q}^2$) | $p=59$ ($62$), $p=61$ ($54$) | $\{17,23,29,37,41,67\}$ (6 primes) | $127/127$ | $\ge 7$ (generic!) |
| `FERMAT` $\{1,3,8,120\}$ | $= 0$ | $p=61$ ($74$), $p=79$ ($90$) | $\{7,17,23,29,37,41,43,59\}$ (8 primes) | $255/255$ | $\ge 8$ |
| `R4Z_48` $\{-28,-\frac{20}{7},-\frac{12}{7},-\frac{6}{7}\}$ | $= 0$ | $p=19$ ($26$), $p=23$ ($30$) | $\{29,31,41,43,53,61,67,79,83\}$ (9 primes) | $1023/1023$ | $\ge 10$ |
| `Q13_RK11` $\{1,8,15,528\}$ | $= 0$ | $p=19$ ($26$), $p=37$ ($46$) | $\{7,31,41,43,47,59,67,73,97,107\}$ (10 primes) | $2047/2047$ | $\ge 11$ |

---

## 4. Theorem 3: The $R_3$-Involution `21/21` Septuple Criterion, Universal Torsor Trivialization, and Antipodal Dichotomy

Even when $W(Q) \ne \square$ (so the point $w = \infty$ is not rational on $C_Q^{\mathrm{sim}}$), there exists a second algebraic mechanism that simultaneously forces $A_6 = \square$ and $A_6 + R_5 = \square$ identically.

**Theorem 3 ($R_3$-Involution Septuple Criterion, Torsor Trivialization, and Antipodal Collapse).**
*For indeterminates $a, b, c, d$, set $\Sigma := a + b + c + abc$, $\Delta_d := 1 + \Sigma d$, and define the Möbius involution $e_d := -d / \Delta_d$ (equivalently $\frac{1}{d} + \frac{1}{e_d} = -\Sigma$).*
1. *(Exact Square & $R_3$-Splitting Identities in $\mathbb{Z}[a,b,c,d]$.)* Setting $P_A := \Delta_d + \bigl(ab + ac + bc + abc(a + b + c + abc)\bigr) d^2 \in \mathbb{Z}[a,b,c,d]$ and clearing the denominator $\Delta_d^2$,
   $$\Delta_d^2\,A_6(a, b, c, d, e_d) = P_A^2$$
   and
   $$\Delta_d^2\bigl(A_6(a, b, c, d, e_d) + R_5(a, b, c, d, e_d)\bigr) - \bigl(2 d^2 (1+ab)(1+ac)(1+bc) - P_A\bigr)^2 = (\Delta_d - d^2)^2\,R_3(a, b, c)$$
   identically in $\mathbb{Z}[a,b,c,d]$.
2. *(Universal Torsor Trivialization & `21/21` Closure Criterion.)* Consequently, whenever $Q = \{a,b,c,d\}$ contains a regular triple $R_3(a,b,c) = 0$ (even if $R_4(Q) \ne 0$ and $W(Q) \notin \mathbb{Q}^2$), $e = e_d$ yields a rational point on $C_Q^{\mathrm{sim}}$, trivializing the coupled torsor! Moreover, **any** rational Diophantine quintuple $\{a, b, c, d, e\}$ satisfying $R_3(a,b,c) = 0$, $\frac{1}{d} + \frac{1}{e} = -(a+b+c+abc)$, $R_5(a,b,c,d,e) \ne 0$, and non-degenerate distinct nonzero Gibbs roots $P_6^\pm \notin \{a,b,c,d,e\}$ **automatically closes via $\{P_6^+, P_6^-\}$ to a complete $21/21$ rational Diophantine septuple!** Non-degeneracy is witnessed on $T = \{1, 3, 8\}$, where $\operatorname{disc}_f P_6(1,3,8,d,e_d,f) = 14400(1+d)(1+3d)(1+8d)(1+35d)(1+33d)(1+28d)(1+36d-d^2)/(1+36d)^4 \not\equiv 0$, and the simultaneous $7$-square system $\{1+xd, 1+x e_d, 1+d e_d = \square\}$ is everywhere locally solvable (an open real and $p$-adic neighborhood of $d = 0$ maps all seven radicands to $1$).
3. *(Antipodal Collapse, $R_5 = 0$ Gibbs Dichotomy, and Isotropic $R_3$ Impossibility.)*
   - For any antipodal pair $b = -1/a$, $\operatorname{disc}_f P_6(a, -1/a, c, d, e, f) \equiv 0$ identically in $\mathbb{Q}(a,c,d,e)$ (explaining why antipodal quintuples never yield two distinct $P_6$ roots).
   - For any non-antipodal regular quintuple $S_5$ ($R_5(S_5) = 0$), the unique nonzero Gibbs root $f = -B_6(S_5)/A_6(S_5)$ extends $S_5$ to a $15/15$ $K_6$ if and only if $A_6(S_5) = \square$.
   - Over $\mathbb{Z}[i][\epsilon, s_1, s_2, s_3]$ with $x_j = i + \epsilon s_j$, $R_3(x_1, x_2, x_3) \equiv -1 \pmod{\epsilon}$; hence **no $p$-isotropic triple ($a \equiv b \equiv c \equiv \alpha \pmod p$, $\alpha^2 \equiv -1 \pmod p$) for any odd prime $p$ ever satisfies $R_3(a,b,c) = 0$.**

*Proof.* All three polynomial identities and the $T=\{1,3,8\}$ discriminant factorization are certified identically in `verify_all.py` (Cert 6). Because $R_3(i,i,i) = (3i + 2i^3)^2 - 0 = -1 \not\equiv 0 \pmod p$, the $R_3$-involution lives strictly outside the $p$-isotropic stratum. $\square$

---

## 5. Theorem 4: $C^{-84}$ Minimal-Model Collapse, Exact $W(Q)$ $\epsilon^2$-Cancellation, Sharp CM-Shadow $j \equiv 1728 \pmod p$, and Automatic $p^2$-Isotropy Retention

Just as $C$-isotropic triples undergo $C^{-12}$ discriminant collapse on $E_T$ (`diophantine_septuple_258` v1, `diophantine_septuple_259` v1), the coupled-21st-edge curve $\mathcal{E}_Q^{\mathrm{conj}}$ exhibits an extraordinary **$p^{-84k}$ discriminant collapse** on depth-$2k$ $p$-isotropic quadruples, paired with an exact $j \equiv 1728 \pmod p$ CM-shadow law and automatic $p^2$-isotropy retention.

**Theorem 4 ($p^{-84k}$ Collapse, $W(Q)$ Cancellation, and Sharp CM-Shadow Dichotomy).**
*Let $p \equiv 1 \pmod 4$ be an odd prime, let $\alpha \in \mathbb{Z}_p$ satisfy $\alpha^2 = -1$, and let $Q = \{x_1, x_2, x_3, x_4\}$ be a depth-$2k$ $p$-isotropic Diophantine quadruple of the form $x_j = \alpha + \epsilon s_j$ with $\epsilon = p^{2k}$ ($k \ge 1$) and $s_j \in \mathbb{Z}_p$. Denote by $\sigma_1, \dots, \sigma_4$ the elementary symmetric polynomials of $(s_1, s_2, s_3, s_4)$ and $\sigma_2^{(m)} = e_2(\{s_1,s_2,s_3,s_4\}\setminus\{s_m\})$.*
1. *(Exact Tangent-Cone Expansions in $\mathbb{Z}[i][\epsilon, s_1, s_2, s_3, s_4]$.)*
   - $D_1 = -16\,\epsilon^6 \prod_{1 \le j < \ell \le 4}(s_j + s_\ell) + O(\epsilon^7)$ (with the sign arising from $(i\epsilon)^6 = -\epsilon^6$, hence $v_p(D_1) \ge 12k$);
   - $D_2 = O(\epsilon^8)$ (hence $v_p(D_2) \ge 16k$);
   - $C_{12} = 8 i\,\epsilon^7 \bigl(\prod_{1 \le j < \ell \le 4}(s_j + s_\ell)\bigr)\,\sigma_1 + O(\epsilon^8)$ (hence $v_p(C_{12}) \ge 14k$);
   - $C_{12}^2 - D_1 D_2 = -64\,\epsilon^{14} \bigl(\prod_{1 \le j < \ell \le 4}(s_j + s_\ell)\bigr)\,\prod_{m=1}^4(s_m^2 + \sigma_2^{(m)}) + O(\epsilon^{15})$;
   - **Exact $W(Q)$ $\epsilon^2$-Cancellation:** $a_0 = -\epsilon^2 \sigma_1^2 + O(\epsilon^3)$ and $r_0 = R_4(Q) = +\epsilon^2 \sigma_1^2 + O(\epsilon^3)$ cancel identically at order $\epsilon^2$, leaving
     $$W(Q) = a_0 + r_0 = i\,\epsilon^3\,(2\sigma_1\sigma_2 - 4\sigma_3) + O(\epsilon^4) = 2i\,\epsilon^3\,(\sigma_1\sigma_2 - 2\sigma_3) + O(\epsilon^4) \implies v_p(W(Q)) \ge 6k.$$
2. *($p^{-84k}$ Discriminant Collapse & Sharp CM-Shadow Dichotomy.)* Rescaling $(X, Y) \mapsto (p^{14k} \widetilde{X}, p^{21k} \widetilde{Y})$ (scaling factor $u = p^{7k}$) divides $\Delta(\mathcal{E}_Q^{\mathrm{conj}})$ by **$p^{84k}$**, yielding an integral model at $p$ with $v_p(\widetilde{\Delta}) = v_p(\Delta) - 84k \ge 0$. Whenever $v_p(\Delta) = 84k$ (equivalently $p \nmid \prod(s_j+s_\ell)\prod(s_m^2+\sigma_2^{(m)})$, so the rescaled integral model is nonsingular at $p$ and $\mathcal{E}_Q^{\mathrm{conj}}$ has good reduction at $p$):
   - **Regular ($R_4 = 0$) Unconditional CM-Shadow:** $R_4(Q) = 0$ forces $\sigma_1 \equiv 0 \pmod p$, pushing $v_p(C_{12}) \ge 15k$ so that the reduced curve takes the form $\widetilde{Y}^2 \equiv \widetilde{X}(\widetilde{X}^2 + \widetilde{B}) \pmod p$ with **$j(\mathcal{E}_Q^{\mathrm{conj}}) \equiv 1728 \pmod p$**!
   - **Sharpness Boundaries (Two Explicit Contrasts):** (i) On the double-antipodal $R_4 = 0$ locus ($s_1+s_2 \equiv s_3+s_4 \equiv 0 \pmod p$, where two opposite edges reach depth $\ge 4$, $v_p(D_1) = v_p(D_2) = v_p(C_{12}) = 16k$, and $v_p(\Delta) = 96k > 84k$), the $u = p^{7k}$ model is singular while scaling by $u = p^{8k}$ collapses $\Delta$ by $p^{-96k}$ to good reduction with $j \not\equiv 1728 \pmod p$ generically (witnessed by `C17_R4Z_ANTIPODAL`, $v_{17}(\Delta) = 96 \xrightarrow{u = 17^8} 0$); (ii) On irregular `K4R5` quadruples ($R_4 \ne 0$, $W(Q) = \square$), $\sigma_1 \equiv 0 \pmod p$ is NOT forced (only the cubic $2i(\sigma_1\sigma_2 - 2\sigma_3)$ must be a quadratic residue mod $p$), achieving $v_p(\Delta) = 84k$ with $j \not\equiv 1728 \pmod p$ (witnessed by `Q_557`: $v_{557}(\Delta) = 84 \to 0$, $j \equiv 499 \not\equiv 1728 \pmod{557}$).
3. *(Extreme Collapse Witnesses & Empirical `691`-Curve Prime-$C$ Census.)*
   - **Depth-4 $17^{-168}$ Witness (`C289_D4`, $p=17, k=2$):** $v_{17}(D_1) = 26$, $v_{17}(D_2) = 32$, $v_{17}(C_{12}) = 30$, $v_{17}(\Delta) = 174 \xrightarrow{u = 17^{14}} v_{17}(\widetilde{\Delta}) = 6$.
   - **Ultra-Low-Height `C = 509` Witness (`C509_K4R5`):** Despite $\max H(Q) = 416{,}533$, $509^{-84}$ collapses $\Delta$ by $227.4$ decimal orders of magnitude to minimal $|\Delta_{\min}| \approx 10^{52.48}$ with LLL-reduced canonical heights $[3.81, \dots, 6.28]$—smaller than classical `FERMAT` ($10.43$)! Its closed-form $7$-section basis gives $13/14$ $509^2$-isotropic generator evaluations (certified in `verify_all.py`), rising to $14/14$ after LLL reduction.
   - **Complete `691`-Curve Prime-$C$ Verification (`data/prime_c_691.json`, certified 100% in `verify_all.py`, Cert 7):** Across all $691$ prime-$C$ $W(Q) = \square$ quadruples harvested from our Phase 1–11 corpus ($388$ regular $R_4 = 0$ + $303$ irregular `K4R5`):
     * **$691/691$ ($100.0\%$)** satisfy $v_p(\Delta) \ge 84$ and $v_p(W) \ge 6$;
     * **$332/332$ ($100.0\%$)** of $R_4 = 0$ curves with $v_p(\Delta) = 84$ satisfy $j(\mathcal{E}_Q^{\mathrm{conj}}) \equiv 1728 \pmod p$, while all $56$ remaining $R_4 = 0$ curves have $v_p(\Delta) > 84$ ($21$ of those $56$ still have $j \equiv 1728 \pmod p$, giving $353/388$ overall);
     * Among the $303$ irregular `K4R5` curves, $38/303$ hit $j \equiv 1728 \pmod p$ while $265/303$ have $j \not\equiv 1728 \pmod p$;
     * **Automatic $p^2$-Isotropy Retention:** Across all $691$ prime-$C$ curves, **`8,872 / 9,674` (`91.71%`)** of the unreduced closed-form $7$-section evaluations $e(\pm G_i)$ (certified directly in zero-float `verify_all.py`, Cert 7) and **`9,080 / 9,674` (`93.86%`)** of the GP LLL-reduced generator evaluations (recorded in `data/fleet_summary.json`) automatically satisfy $v_p(1 + x_j e) \ge 2$ for all four $x_j \in Q$, dividing all four spoke residuals simultaneously by $p^2$.

---

## 6. Theorem 5: Three New Orbit-Unique `20/21` Almost-Septuples (`127 -> 130` Worldwide) and the `979`-Curve Modular $\mathcal{E}_Q^{\mathrm{conj}}(\mathbb{F}_p)$ Lattice Sieve

### 6.1 Three New Non-Pythagorean, Unreflected, Orbit-Unique `20/21` Almost-Septuples

Combining our `|S| = 8` $C$-isotropic `SFM2` engine with our `0.25%`-overhead modular $W(Q) = \square$ (`K4R5`) quadruple-to-sextuple sieve across Phases 10–12 (`278` zero-truncation slices covering primes up to $C = 1{,}153$ and $5$-free composites up to $C = 1{,}189$) yielded $70$ brand-new $C$-isotropic $K_6$ sextuples ($+51$ more via global $K_4$-bucket fusion) and **three brand-new strictly non-Pythagorean, unreflected `20/21` almost-septuples**, expanding the worldwide catalog from $127$ (`diophantine_septuple_259` v1) to **$130$**:

1. **`AS_NEW_C229_13` (All-Positive Density-$1/8$ Prime $C = 229$, $319{,}307\times$ Conic Collapse):**
   $$S_{229} = \left\{\frac{43043}{173400},\;\frac{825344}{99825},\;\frac{2540879}{7800},\;\frac{876375}{330616},\;\frac{26432}{51909},\;\frac{16116750}{10934099},\;\frac{9933903}{178492600}\right\}.$$
   - All $7$ entries positive; $0$ Pythagorean members; $\gcd(\text{all } 21\text{ edge numerators}) = 52{,}441 = 229^2$;
   - Missing edge squarefree core $r_{21} = +7{,}570{,}369$ ($r_{21} \equiv 1 \pmod 8$); dyadic valuation vector $v_2 = [-3,-3,-3,-3,1,6,11]$ (saturating the pure-sector jump $|v_{\min}| + 3 = 6$);
   - Face 1 `(nR4, nR5, P6=0) = (0, 1, False)`, Face 2 `(1, 1, False)`; conic collapse $\max H(x) = 178{,}492{,}600 \to \max H(w) = 559$ ($319{,}307\times$); PARI/GP core triple ranks: four Rank-$6$, four Rank-$5$, two Rank-$4$.

2. **`AS_NEW_C557_14` (First-Ever `K4R5` $W(Q) = \square$ Discovery, $C = 557$, Rank-$8$ Core!):**
   $$S_{557} = \left\{\frac{25725}{1098304},\;-\frac{51712}{4375},\;-\frac{238125}{21952},\;-\frac{4085133}{214375},\;\frac{9816576}{187333969},\;-\frac{7846979}{5107600},\;-\frac{445814325}{916755952}\right\}.$$
   - $0$ Pythagorean members; $\gcd(\text{all } 21\text{ edge numerators}) = 310{,}249 = 557^2$; $r_{21} = +407{,}041{,}321$ ($r_{21} \equiv 1 \pmod 8$); $v_2 = [-6,-6,-4,-4,0,9,9]$ (doubly saturating $|v_{\min}| + 3 = 9$);
   - **Direct `K4R5` Mechanism Witness:** The first four entries form the irregular $557$-isotropic quadruple $Q_{557}$ ($R_4 \ne 0$, $v_{557}(\Delta(\mathcal{E}_{Q_{557}}^{\mathrm{conj}})) = 84 \to 0$, $j \equiv 499 \not\equiv 1728 \pmod{557}$) with exact square $W(Q_{557}) = (2300602129909 / 41203561000)^2$. Its two $R_5(Q_{557}, e) = 0$ roots $e_1 = \frac{9816576}{187333969}$ and $e_2 = -\frac{7846979}{5107600}$ directly form the $R_4$-free Face 1 `(0, 2, False)`, which attaches $f = -\frac{445814325}{916755952}$ via $P_6 = 0$ to yield Face 2 `(0, 0, True)`;
   - PARI/GP exact ranks of all $10$ core triples: **one Rank-$8$, three Rank-$7$, two Rank-$6$, four Rank-$5$** (mean rank $6.10$).

3. **`AS_NEW_C937_15` (World-Record Prime Modulus $C = 937$, Compact Height $13.5\text{M}$, $r_{21} = +204{,}681$!):**
   $$S_{937} = \left\{-\frac{2264143}{13525200},\;-\frac{717876}{111475},\;-\frac{91637}{3312},\;-\frac{2288000}{2279921},\;-\frac{1670912}{470925},\;-\frac{136863}{1640912},\;-\frac{1992375}{2655952}\right\}.$$
   - All $7$ entries negative (equivalently all-positive under $x \mapsto -x$); $0$ Pythagorean members; compact $\max H(S_{937}) = 13{,}525{,}200$;
   - **Record Prime Isotropy & Residual Compression:** $\gcd(\text{all } 21\text{ edge numerators}) = 877{,}969 = 937^2$ (surpassing our previous prime-$C$ `20/21` record $C = 557$ by $2.83\times$ in $C^2$!), dividing the missing-edge numerator $179{,}703{,}572{,}889 = 937^2 \cdot 204{,}681$ straight down to squarefree core **$r_{21} = +204{,}681$** ($r_{21} \equiv 1 \pmod 8$);
   - Dyadic vector $v_2 = [-4,-4,-4,-4,2,7,8]$ (saturating $|v_{\min}|+3 = 7$); Face 1 `(2, 2, False)` (omitting $-\frac{1992375}{2655952}$), Face 2 `(1, 0, True)` (omitting $-\frac{2264143}{13525200}$); PARI/GP core triple ranks: one Rank-$6$, eight Rank-$5$, one Rank-$4$.

**Theorem 5.** *All three tuples $S_{229}$, $S_{557}$, and $S_{937}$ are exact $20/21$ rational Diophantine almost-septuples with zero Pythagorean elements, and all three are pairwise distinct and completely orbit-disjoint—up to global sign-flip $x \mapsto -x$ and Paper 85 Theorem 6.4 Pythagorean reflections—from all $127$ previously published $20/21$ almost-septuples (`verify_all.py`, Cert 8).*

### 6.2 Large-Scale Modular $\mathcal{E}_Q^{\mathrm{conj}}(\mathbb{F}_p)$ Lattice Sieve & Degree-$4$ Height Barrier

Using our square-root-free birational map $w(\pm P)$ on $E_1$, the deck invariance $e(P + T_2) = e(P)$ (cutting lattice work by $2\times$), and our C99/OpenMP modular sieve (`eq_conj_sieve`, `16` good primes in $[67, 251]$, up to $100.4\text{M}$ signed evaluations/sec on 4 threads), we screened **$979$ distinct rank-$\ge 7..10$ $W(Q)=\square$ curves** ($288$ compact $C=1$ $R_4 = 0$ + $388$ prime-$C$ $R_4=0$ + $303$ prime-$C$ `K4R5`):
- **Fleet Sweep (`979` curves, $L_1 \le 11$ for rank $7$, $L_1 \le 9$ for rank $\ge 8$, `min_spokes = 3`):** $720{,}425{,}560$ signed evaluations (`23.8 s`), $683$ raw modular survivors (all degenerate $e=0$ or $D_w=0$), **$0$ nontrivial $\ge 2$-spoke hits**;
- **Spoke-Calibration Sweep (`979` curves, $L_1 \le 10/8$, `min_spokes = 2`):** $401{,}929{,}288$ signed evaluations (`23.7 s`), $699$ raw survivors, **$0$ nontrivial $\ge 2$-spoke hits**;
- **Wave 4 Deep Sweep (Top $40$ lowest-$\hat{h}_{\min}$ curves, $\hat{h}_{\min} \in [3.14, 6.90]$ incl. `R4Z_07` $3.14$ and `C509_K4R5` $3.81$, $L_1 \le 14/12$, `min_spokes = 4`):** $131{,}086{,}794$ signed evaluations (`1.33 s`), $33$ raw survivors, **$0$ nontrivial $4/4$ hits**.

**Quantitative Diagnosis (The Degree-$4$ Height Wall).** Because the rational map $e : E_1 \cong \mathcal{E}_Q^{\mathrm{conj}} \to \mathbb{P}^1_e$ has degree $4$ (factoring through $E_1 \xrightarrow{2} E_1/\langle T_2 \rangle \xrightarrow{2} \mathbb{P}^1_e$), its naive logarithmic height grows as $\log H(e(P)) \approx 2\,\hat{h}_{\mathrm{GP}}(P)$ (confirmed on `R4Z_07`: $\hat{h}_{\mathrm{GP}} = 30.60 \implies \ln H(e) = 65.61 \approx 2.14\,\hat{h}_{\mathrm{GP}}$). Consequently, the $4$-spoke square density decays as $H(e)^{-2} \approx e^{-4\hat{h}_{\mathrm{GP}}(P)}$, explaining quantitatively why even $1.25\times 10^9$ unstructured lattice evaluations on fixed-$Q$ $\mathcal{E}_Q^{\mathrm{conj}}$ curves produce zero nontrivial $\ge 2$-spoke hits! Breaking this degree-$4$ height wall requires either (a) finding a parametric subfamily $Q(t)$ on which $1$–$3$ of the four spokes $1 + x_i(t) e(P(t))$ split symbolically as squares, or (b) exploiting the $R_3$-involution (Theorem 3, where $e_d$ has degree $1$ in $d$) on high-rank regular triples, alongside high-$C^2$ `K4R5` discovery engines.

---

## 7. Reproducibility & Verification

The companion supplement archive contains `verify_all.py` (strictly zero-float, Python 3 standard library only, zero external binaries) and `data/` (`witnesses.json`, `prime_c_691.json`, `historical_115_as.json`, `new_almost_septuples.json`, `fleet_summary.json`). Unpacking the archive into an empty directory and executing
```sh
env -i PATH=/usr/bin:/bin python3 -I verify_all.py
```
independently verifies all eight certificates (Certs 1–8) with `failed=0, unverified=0`.

## References

1. A. Dujella, *Diophantine $m$-tuples and Elliptic Curves*, Springer, 2024.
2. P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41(61)** (2006), 195–203.
3. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN (2017), 490–508.
4. J. H. Silverman, *Heights and the specialization map for families of abelian varieties*, J. Reine Angew. Math. **342** (1983), 197–211.
5. `diophantine_septuple_85` (Theorem 6.4: Pythagorean reflection group $T_g$).
6. `diophantine_septuple_257` v2 (Two-prime Mordell–Weil coset exclusion of order-four torsion strata).
7. `diophantine_septuple_258` v1 & `diophantine_septuple_259` v1 (Elliptic $C^6$-collapse, $p$-adic/dyadic obstructions, shifted conic parametrization, and $12$ new `20/21` almost-septuples bringing the world corpus to $127$).
