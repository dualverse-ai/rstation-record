# Universal Cross-Linking Rank-Zero Obstructions for Matching-Two Rational Diophantine Septuples and an Exhaustive 1,512-Curve Almost-Septuple Census

## 1. Introduction and Solution-Space Coverage

A *rational Diophantine $m$-tuple* is a set $\{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rational numbers such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$ (Statement v3, permitting zero squares $1 + a_i a_j = 0$). Infinitely many rational Diophantine sextuples are known [2], [3], [5], whereas whether any rational Diophantine septuple ($m = 7$, $21/21$ square edges) exists remains open.

### 1.1. Solution-Space Coverage and Relationship to Prior Work

Recent structural studies of conjugate-Gibbs pairs $\{P_6^+(S_5), P_6^-(S_5)\}$ of a fixed quintuple $S_5$ [10], [11] analyze a locus that is empty among known near-solutions. Classifying the frozen $127$-example corpus of known non-Pythagorean, unreflected $20/21$ rational almost-septuples ($115$ historical examples plus $12$ from [9]; later extended to $130$ examples in [10]) by the exact algebraic mechanism generating their unique non-square edge $\{f, g\}$ from the $5$-element complement $S_5$ yields the partition:

| Missing-edge mechanism (`{f, g}` vs. `S_5`) | Count | Share |
|---|---:|---:|
| **`R5_cross_Q4_sharing_T3`** ($f = R_5^\pm(T, d_1),\; g = R_5^\pm(T, d_2)$ on a shared triple $T \subset S_5$) | **`92`** | **`72.4%`** |
| `P6_x_R5` (one Gibbs $P_6$ extension + one regular fifth $R_5$) | `23` | `18.1%` |
| `R5_x_R4` (one regular fifth + one regular fourth) | `7` | `5.5%` |
| `R5_x_SPOR` (one regular fifth + one sporadic element) | `4` | `3.1%` |
| `R5_same_Q4` (both $f, g$ are regular fifths of the same quadruple $Q \subset S_5$) | `1` | `0.8%` |
| `P6_same_S5` (conjugate Gibbs pair $P_6^\pm(S_5)$ of the same quintuple) | `0` | `0.0%` |

This same cross-subset geometry captures the core of the Ramsey trichotomy of [7]. For any rational Diophantine septuple $A$, the complement graph $G(A)$ whose edges are pairs $\{u, v\} \subset A$ with $R_5(A \setminus \{u, v\}) = 0$ is triangle-free, partitioning every hypothetical septuple into Case (b) ($\operatorname{ord}(S_T) = 3$), Case (c) ($\operatorname{ord}(S_T) = 4$, $4$-cycles), or Case (d) (mixed regular/irregular complements). Whenever $G(A)$ contains a matching of size $2$ — two disjoint edges $\{d_1, f\}$ and $\{d_2, g\}$ — the complementary triple $T = A \setminus \{d_1, f, d_2, g\} = \{a, b, c\}$ satisfies $R_5(a, b, c, d_1, f) = R_5(a, b, c, d_2, g) = 0$. Thus every Case (c) septuple and every non-star matching-two Case (d) septuple contains a quadruple $Q = \{a, b, c, d\}$ extended to a sextuple $\{a, b, c, d, e, g\}$ with $R_5(a, b, c, e, g) = 0$.

**Comparison with closest prior work.**
1. **Six-quotient obstruction mechanism ([8, Sections 2–4]).** For an arbitrary triple $T = \{a, b, c\}$, fourth anchor $d$, and prescribed midpoint parameter $n$ (in particular condition $\mathbf{S}$, $R_5(T, x, y) = 0$), Paper 255 v1 [8, Lemma 2] derives six genus-$1$ quotients $Y^2 = X(X^2 + C \beta X + C^2 \alpha \gamma)$ from the $2$-descent classes $C_r(m + r) = \square$ on $E_T$. In its numerical application to the $60$ marked quadruples of the almost-septuple `N5` [8, Section 4], it already uses rank-zero curves with rational Mordell–Weil group $\{\mathcal{O}, (0, 0)\}$ (via PARI/GP `ellrank`) to exclude pairs without a height bound, observes in its retained cases that the integral coefficient $B_0$ is a square so that the $2$-isogenous model has full rational $2$-torsion, and excludes $4$-torsion and odd torsion via duplication and good-prime point-count $\gcd = 4$.
2. **Classical Fermat non-extension ([1, Theorem 4.1]).** Stoll [1, Theorem 4.1] proved unconditionally (without GRH, via diagonal genus-$5$ curves and elliptic Chabauty) that $777480/8288641$ is the unique nonzero rational extension of $\{1, 3, 8, 120\}$, which immediately excludes *every* rational Diophantine sextuple containing $\{1, 3, 8, 120\}$ without any regularity assumption (as noted in [2, Introduction]).
3. **Squarefree-support specialization ([4, Theorem 2.2], [1, Section 5]).** Specialization injectivity for $2$-descent over function fields via squarefree polynomial support and integral-content control builds directly on Gusić–Tadić [4] and Stoll [1, Section 5].

**Distinct contributions of this paper.** Building on [8] and [4], [1], our contributions are:
1. *Universal closed-form polynomial identities and $\sqrt{1 + bc}$-free dual models (Theorem 1):* Working directly in the quotient parameter $u = \sqrt{1 + eg}$, we prove six ring-level polynomial square identities (the Extender-Coset Quadratic Law, valid even when edge roots vanish) and derive the universal closed-form full-$2$-torsion dual family
   $$\widehat{\mathcal{E}}_{Q, a}^{(\pm)} \;:\quad Y^2 \;=\; X\,\Bigl(X - (r \pm s)^2\, d(a - d)\Bigr)\,\Bigl(X + a^2(b - d)(c - d)\Bigr),$$
   proving universally why $B$ is always a square and showing that $t = \sqrt{1 + bc}$ cancels identically (with an additional $c^2$ cancellation on the $R_3 = 0$ hypersurface).
2. *Unconditional generic rank-zero obstructions over three universal moduli spaces (Theorem 2):* Exploiting the explicit $\sqrt{1 + bc}$-free polynomial models, we prove unconditionally (zero GRH) that the generic Mordell–Weil group is $\mathbb{Z}/2\mathbb{Z}$ over the $4$-dimensional quadruple moduli space $\widetilde{\mathcal{M}}_4$ ($\max p \le 73$), the $3$-dimensional $R_3 = 0$ hypersurface $K_{\mathcal{H}_3}$ ($\max p \le 41$), and the $3$-dimensional regular-quadruple hypersurface $\widetilde{\mathcal{M}}_{4, \mathrm{reg}}$ ($\max p = 7$), ruling out rational parametric matching-two septuple families across all three spaces.
3. *Exhaustive standalone $1{,}512$-curve census of all $126$ cross-subset decompositions of the frozen $127$-corpus (Theorem 3):* Evaluating all six dual curves on every valid cross-subset marking (`252` marked occurrences covering `215` distinct unmarked quintuples, `1,512` curves total) in pure Python 3 stdlib without GRH or external CAS, we certify both every all-height fixed-marking kill (`193/252` occurrences) and the exact minimum $2$-Selmer rank bound $1$ on every surviving occurrence (`59/252`), isolating the exact `5/92` universal two-sided survivors — together with an elementary genus-$1$ verification ($\max p \le 23$) of Stoll's stronger Theorem 4.1 on $\{1, 3, 8, 120\}$ (which also supplies the good-reduction rational specialization certifying generic torsion in Theorem 2).
4. *Symbolic uncoupled contrast (Proposition 4):* We give a ring-level symbolic proof of six universal reciprocal-shift polynomial square identities on the uncoupled genus-$1$ curve $Y^2 = P_{T, d}(u) P_{T, f}(u)$, paired with field-explicit specialization Selmer upper bounds showing why the extender-coset coupling of Theorem 1 is essential.

### 1.2. Main Results

Throughout, let $T = \{a, b, c\} \subset K^\times$ be a Diophantine triple over a field $K$ of characteristic $0$ with $1 + ab = r^2$, $1 + ac = s^2$, $1 + bc = t^2$ ($r, s, t \in K$), and write $s_T(u) := a b c\, u^2 + 2 r s t\, u + (a + b + c + a b c)$. For any regular quintuple $\{a, b, c, e, g\}$ ($R_5(a, b, c, e, g) = 0$) with $a b c\, e \ne 1$ and $1 + a e = r_a^2$, $1 + b e = r_b^2$, $1 + c e = r_c^2$, the parameter $u := \frac{r_a r_b r_c - r s t\, e}{a b c\, e - 1} \in K$ satisfies $e g = u^2 - 1$ and $e + g = s_T(u)$ (reversing the sign of $r_c$ switches the two roots $g_\pm$ of $R_5(a, b, c, e, g) = 0$). For any fourth element $d \in K^\times$, the symmetric spoke product
$$P_{T, d}(u) \;:=\; (1 + d e)(1 + d g) \;=\; d(d + a b c)\, u^2 + 2 r s t\, d\, u + \bigl(1 - d^2 + d(a + b + c + a b c)\bigr)$$
must be a square in $K$ whenever $1 + d e, 1 + d g \in K^2$.

**Theorem 1 (Universal Extender-Coset Quadratic Law and Full-2-Torsion Dual Family).**
1. *(Exact Factorization of the Quotient Discriminant.)* Let $\ell_\varepsilon(u) := a b c\, u + r s t + \varepsilon_1 t + \varepsilon_2 s + \varepsilon_3 r$ for the four even-sign triples $\varepsilon = (\varepsilon_1, \varepsilon_2, \varepsilon_3) \in \{(+,+,+), (+,-,-), (-,+,-), (-,-,+)\}$. Identically modulo $(r^2 - 1 - ab, s^2 - 1 - ac, t^2 - 1 - bc)$:
   $$Q_T(u) \;:=\; s_T(u)^2 - 4(u^2 - 1) \;=\; \frac{1}{(a b c)^2}\prod_{\varepsilon_1 \varepsilon_2 \varepsilon_3 = 1} \ell_\varepsilon(u).$$
2. *(Six Universal Polynomial Square Identities.)* Identically in $\mathbb{Z}[a, b, c, e, r, s, t, r_a, r_b, r_c] / (r^2-1-ab, s^2-1-ac, t^2-1-bc, r_a^2-1-ae, r_b^2-1-be, r_c^2-1-ce)$ — holding even if any edge root $r, s, t, r_a, r_b, r_c$ vanishes — with $N_\varepsilon := (a b c\, e - 1)\ell_\varepsilon(u) = a b c\, r_a r_b r_c + (a b c\, e - 1)(\varepsilon_1 t + \varepsilon_2 s + \varepsilon_3 r) - r s t$:
   $$\begin{aligned}
   a b\, N_{(+,+,+)} N_{(-,-,+)} &= \Bigl(a b\bigl(c r\, r_a r_b + (a b c\, e - s t - 1)\, r_c\bigr)\Bigr)^2, \\
   a b\, N_{(+,-,-)} N_{(-,+,-)} &= \Bigl(a b\bigl(c r\, r_a r_b - (a b c\, e + s t - 1)\, r_c\bigr)\Bigr)^2,
   \end{aligned}$$
   together with the four $S_3$-symmetric identities for $(ac, \pm)$ and $(bc, \pm)$.
3. *(Universal Full-2-Torsion Dual Curve.)* Coupling either $(bc, \pm)$ identity with $P_{T, d}(u) = \square$ yields two genus-$1$ curves $\mathcal{E}_{Q, a}^{(\pm)} : Y^2 = b c\,\ell_{\varepsilon_1}(u)\ell_{\varepsilon_2}(u) P_{T, d}(u)$ with rational Weierstrass points at the roots $r_{\varepsilon_1}, r_{\varepsilon_2}$ of $\ell_{\varepsilon_1}, \ell_{\varepsilon_2}$ (where $e = g$). Whenever $\mathcal{E}_{Q, a}^{(\pm)}$ is nonsingular ($d(a-d)(b-d)(c-d) \ne 0$, $e_1 \ne e_2$), it is $K$-isomorphic to the $2$-isogeny curve
   $$\mathcal{E}_{Q, a}^{(\pm)} \;:\quad W^2 \;=\; X\Bigl(X^2 \;+\; 2(e_1 + e_2) X \;+\; (e_1 - e_2)^2\Bigr),$$
   whose $B$-coefficient $(e_1 - e_2)^2$ is identically a square and whose $2$-isogenous dual splits completely over $K$ into full rational $2$-torsion, independent of $t = \sqrt{1 + bc}$:
   $$\widehat{\mathcal{E}}_{Q, a}^{(\pm)} \;:\quad Y^2 \;=\; X\,\Bigl(X \;-\; (r \pm s)^2\, d\,(a - d)\Bigr)\,\Bigl(X \;+\; a^2\,(b - d)\,(c - d)\Bigr),$$
   where $e_1 = (r \pm s)^2 d(a - d)$ and $e_2 = -a^2(b - d)(c - d)$. Permuting $\{a, b, c\}$ yields six curves $\mathcal{E}_{Q, x}^{(\pm)}$ ($x \in \{a, b, c\}$), giving closed-form polynomial models for the six quotients of [8, Lemma 2] under condition $\mathbf{S}$. On the $R_3 = 0$ locus $c = a + b + 2 r$ ($s = a + r, t = b + r$), $c^2$ cancels identically from $\widehat{\mathcal{E}}_{Q, c}^{(+)}$ to produce
   $$\widehat{\mathcal{E}}_{Q, c}^{(+)}\big|_{R_3 = 0} \;:\quad Y^2 \;=\; X\,\bigl(X - d(c - d)\bigr)\,\bigl(X + (a - d)(b - d)\bigr), \qquad e_1 - e_2 = a b + 2 r d.$$

**Theorem 2 (Universal Generic Rank-Zero Obstruction Across All Three Moduli Spaces).**
Let $\widetilde{\mathcal{M}}_4$ be the $4$-dimensional universal moduli space of rational Diophantine quadruples with chosen square roots ($K(\widetilde{\mathcal{M}}_4) = \mathbb{Q}(a, r, s, w)(\sqrt{1+bc}, \sqrt{1+bd}, \sqrt{1+cd})$ where $b = (r^2-1)/a$, $c = (s^2-1)/a$, $d = (w^2-1)/a$); let $K_{\mathcal{H}_3} = \mathbb{Q}(a, r, w)(\sqrt{1+bd}, \sqrt{1+cd})$ be the $3$-dimensional $R_3(a,b,c) = 0$ irregular hypersurface ($c = a + b + 2r$); and let $K(\widetilde{\mathcal{M}}_{4,\mathrm{reg}}) = \mathbb{Q}(r, s, w)(\sqrt{r^2+s^2+w^2+2rsw-1})$ be the $3$-dimensional regular-quadruple ($R_4 = 0$) Markov–Fricke hypersurface [11]. Then unconditionally (without GRH):
1. *(4D Universal Moduli $\widetilde{\mathcal{M}}_4$.)* $\mathcal{E}_{Q, a}^{(+)}(K(\widetilde{\mathcal{M}}_4)) \cong \mathbb{Z}/2\mathbb{Z}$ (exact rank $0$, torsion $\{\mathcal{O}, (0, 0)\}$). All six $r \leftrightarrow s$ twist orbits are certified by pure $2$-isogeny Selmer sizes $(1, 4)$ ($\max p \le 73$) and complete integral-support kernel exclusion.
2. *(3D $R_3 = 0$ Moduli $K_{\mathcal{H}_3}$.)* $\mathcal{E}_{Q, c}^{(+)}(K_{\mathcal{H}_3}) \cong \mathbb{Z}/2\mathbb{Z}$. All four twists are certified by pure $2$-isogeny Selmer sizes $(1, 4)$ ($\max p \le 41$) and complete kernel exclusion.
3. *(3D Regular Moduli $\widetilde{\mathcal{M}}_{4,\mathrm{reg}}$.)* $\mathcal{E}_{Q, a}^{(-)}(K(\widetilde{\mathcal{M}}_{4,\mathrm{reg}})) \cong \mathbb{Z}/2\mathbb{Z}$. Both Markov–Fricke twists (`1` and $a^2$) are simultaneously certified at the single integer specialization $(r, s, w) = (2, 4, -3)$ with pure $2$-isogeny Selmer sizes $(1, 4)$, maximum prime $7$, and complete kernel exclusion.

*Corollary.* Over $K(\widetilde{\mathcal{M}}_4)$, $K_{\mathcal{H}_3}$, and $K(\widetilde{\mathcal{M}}_{4,\mathrm{reg}})$, there exists no non-degenerate rational parametric Diophantine sextuple $\{a, b, c, d, e, g\}$ with $R_5(a, b, c, e, g) = 0$, and consequently no parametric matching-two rational Diophantine septuple.

**Theorem 3 (Exhaustive 1,512-Curve Census of the Frozen 127-Corpus and Elementary Genus-One Verification on $\{1, 3, 8, 120\}$).**
1. *(Elementary Genus-One Verification on $\{1, 3, 8, 120\}$.)* For every subtriple $T \subset \{1, 3, 8, 120\}$ with complement $d$, there exists a curve $\widehat{\mathcal{E}}_{Q, x}^{(\pm)}$ with root-difference primes $\le 23$, exact full $2$-Selmer dimension $2$ ($\operatorname{rank} = 0$), and exact torsion $|\mathcal{E}(\mathbb{Q})_{\mathrm{tors}}| = 2$, yielding an elementary genus-$1$ proof (without Stoll's genus-$5$ Chabauty machinery) of the regular-quintuple restriction of Stoll's strictly stronger unconditional Theorem 4.1 [1].
2. *(Exhaustive Zero-GRH Census Across All $126$ Valid Cross-Subset Decompositions.)* Given any $7$-element set $X$ in the `92` `R5_cross_Q4_sharing_T3` rows of the frozen $127$-corpus, let $f_0 < g_0$ be its unique non-square edge and $C = X \setminus \{f_0, g_0\}$ its $5$-element core. Enumerating *all* valid cross-subset decompositions $(T, d_1, d_2)$ — sorted triples $T = (a < b < c) \subset C$ with $C \setminus T = \{d_1, d_2\}$ and $R_5(T, d_1, f_0) = R_5(T, d_2, g_0) = 0$ — in lexicographic order yields $126$ decompositions ($60$ tags have $1$, $31$ have $2$, and $1$ has $4$), $252$ distinct marked occurrences $(T, x)$ ($x \in \{f_0, g_0\}$), and $215$ distinct unmarked $5$-element quintuples $T \cup \{d_j, x\}$. Taking `decomp_idx = 0` (the lexicographically minimal triple $T$) defines the canonical $92$-decomposition slice ($184$ marked occurrences, $182$ distinct unmarked quintuples). Computing exact $\mathbb{F}_2$-linear-algebra full $2$-descent across **all $1{,}512$ dual curves** ($252 \times 6$, every prime $< 2^{56} \ll 3.186 \times 10^{23}$ certified deterministically via [6]) proves unconditionally:
   - **`193 / 252` (`76.6%`)** marked occurrences have $\min_{x, \pm} \dim_{\mathbb{F}_2}\mathrm{Sel}^{(2)}(\widehat{\mathcal{E}}) = 2$ (with exact torsion $\mathbb{Z}/2\mathbb{Z}$ and zero boundary extensions at $1/(abc)$ or $-1/x$), excluding every matching-two extension through that prescribed shared triple $T$ at all heights; all remaining **`59 / 252`** marked occurrences have certified minimum Selmer dimension **exact $3$** (Selmer rank upper bound $1$, zero with minimum $\ge 2$).
   - Across the $126$ decompositions, `74` have both sides killed, `45` have one side killed, and `7` have neither side killed. Across the $92$ almost-septuples: `87/92` (`94.6%`) have at least one side killed in some valid decomposition, `60/92` (`65.2%`) have both sides killed in some valid decomposition, `42/92` (`45.7%`) have both sides killed in *every* valid decomposition, and **precisely `5/92`** (`AS-025`, `AS-030`, `AS-040`, `AS-055`, `AS-064`) survive on both sides across all valid decompositions.
   - Over the $215$ distinct unmarked $5$-element quintuples, `170/215` have at least one marked occurrence killed and `158/215` have every occurring cross-subset marking killed (in the canonical slice: `139/184` occurrences killed — `66` $f_0$, `73` $g_0$ — covering `137/182` distinct unmarked quintuples, `87/92` tags on $\ge 1$ side, `52/92` on both sides, and the same exact `5/92` two-sided survivors). Note that a fixed-marking exclusion rules out extensions sharing the prescribed triple $T$, not arbitrary matching-two extensions through other subtriples of the same unmarked quintuple.

**Proposition 4 (Symbolic Uncoupled Reciprocal-Shift Identities and Specialized Selmer Bounds).**
Without the extender-coset factor $b c\,\ell_{\varepsilon_1}\ell_{\varepsilon_2}$ of Theorem 1, consider the uncoupled genus-$1$ curve $\mathcal{C}_{Q_5}^{\mathrm{cross}} : Y^2 = P_{T, d}(u) P_{T, f}(u)$ of a regular quintuple $Q_5 = \{a, b, c, d, f\}$ ($u_0 = r_{df}$).
1. *(Ring-Level Reciprocal-Shift Identities.)* Identically in $\mathbb{Z}[a, b, c, x, u_0, r, s, t, r_a, r_b, r_c]/(r^2-1-ab, \dots, r_c^2-1-cx)$, for every $(h, r_i, r_j, r_k) \in \{(r, r_a, r_b, r_c), (s, r_a, r_c, r_b), (t, r_b, r_c, r_a)\}$ and $\varepsilon \in \{+1, -1\}$, letting $\mathrm{anchor} := -(x^2 - s_T(u_0) x + u_0^2 - 1)$ and $\sigma_x := (a b c\, x - 1) u_0 + r s t\, x$, we have the exact ideal identity
   $$(u_0 + \varepsilon h)^2 P_{T, x}\!\left(\frac{\varepsilon h u_0}{u_0 + \varepsilon h}\right) - u_0^2(r_i r_j - \varepsilon h r_k)^2 \;=\; (h^2 + 2\varepsilon h u_0)\,\mathrm{anchor} + 2\varepsilon h u_0^2(r_a r_b r_c - \sigma_x).$$
   Thus for both roots $x \in \{d, f\}$ of $\mathrm{anchor} = 0$ (with edge-root signs oriented so $r_a r_b r_c = \sigma_x$), all six reciprocal-shift parameters $u^{-1} = u_0^{-1} + \varepsilon h^{-1}$ yield squares on both $P_{T, d}(u)$ and $P_{T, f}(u)$ simultaneously.
2. *(Specialized Selmer Upper Bounds.)* Under the explicit rational triple parametrization $(a, r, k)$ of Section 5, pure $2$-isogeny descent on the Jacobian $J(\mathcal{C}_{Q_5}^{\mathrm{cross}})$ yields the exact specialized rank upper bounds over $\mathbb{Q}$ and over the quadratic field $L_0 = \mathbb{Q}(\sqrt{Q_T(u_0)})$:
   - At $(a, r, k, u_0) = (2, 3, 3, 3)$ ($\max p = 2{,}539$): untwisted Selmer $(32, 4)$ ($\operatorname{rank}_{\mathbb{Q}} \le 5$), $Q_T(u_0)$-twist Selmer $(2, 2)$ ($\operatorname{rank}_{\mathbb{Q}} \le 0$), combined bound $\operatorname{rank}_{L_0} \le 5$.
   - At $(a, r, k, u_0) = (2, 3, 2, 3)$ ($\max p = 181$): untwisted Selmer $(8, 8)$ ($\operatorname{rank}_{\mathbb{Q}} \le 4$), $Q_T(u_0)$-twist Selmer $(2, 8)$ ($\operatorname{rank}_{\mathbb{Q}} \le 2$), combined bound $\operatorname{rank}_{L_0} \le 6$.
   (We do not claim generic rank $5$ or specialization injectivity for $\mathcal{C}_{Q_5}^{\mathrm{cross}}$; the symbolic identities alone explain why the uncoupled curve carries universal non-torsion rational points eliminated by Theorem 1's extender-coset coupling.)

### 1.3. Explicit Scope Boundaries

1. Theorem 2 excludes rational **parametric** families over the generic points of $\widetilde{\mathcal{M}}_4$, $K_{\mathcal{H}_3}$, and $\widetilde{\mathcal{M}}_{4, \mathrm{reg}}$; it does not exclude sporadic fixed rational quadruples where all six curves $\mathcal{E}_{Q, x}^{(\pm)}$ have positive rank (indeed, `59/252` marked occurrences in Theorem 3 survive $2$-descent with minimum Selmer rank bound $1$), nor positive-codimension torsion subloci such as $\operatorname{ord}(S_T) \in \{3, 4\}$ ([7] Cases (b) and (c)).
2. Our obstructions target sextuples and septuples containing a regular quintuple $R_5(T, e, g) = 0$ coupled to an additional element $d$; purely irregular septuples (zero $R_5 = 0$ quintuples), Star Case (d) septuples with a single regular quintuple, and the remaining `35/127` (`27.6%`) rows of the frozen corpus (`P6_x_R5`, `R5_x_R4`, `R5_x_SPOR`, `R5_same_Q4`) lie outside the matching-two locus.

---

## 2. Proof of Theorem 1: Universal Identities and the Full-2-Torsion Dual Family

### 2.1. Quotient Parametrization and Four Rational Half-Points

Let $T = \{a, b, c\}$ with $1 + ab = r^2$, $1 + ac = s^2$, $1 + bc = t^2$, and $a b c \ne 0$. The symmetric regular-quintuple polynomial $R_5(a, b, c, e, g) = (s_1 - s_5)^2 - 4(1 + s_2 + s_4)$ (in the elementary symmetric polynomials $s_k$ of $\{a, b, c, e, g\}$) rewrites as
$$R_5(a, b, c, e, g) \;=\; \bigl(e + g - (a + b + c + 2 a b c + a b c\, e g)\bigr)^2 - 4(1 + ab)(1 + ac)(1 + bc)(1 + eg).$$
Setting $1 + e g = u^2$ with sign chosen so $e + g = s_T(u) = a b c\, u^2 + 2 r s t\, u + (a + b + c + a b c)$, eliminating $g = s_T(u) - e$ yields $(a b c\, e - 1) u^2 + 2 r s t\, e\, u + (e(a+b+c+abc) - e^2 + 1) = 0$. Its $u$-discriminant is $4(1 + ae)(1 + be)(1 + ce) = 4 r_a^2 r_b^2 r_c^2$ identically, so whenever $a b c\, e \ne 1$, the two roots of $R_5(a, b, c, e, g) = 0$ correspond precisely to $u = (\pm r_a r_b r_c - r s t\, e)/(a b c\, e - 1)$.

The rationality discriminant $(e - g)^2 = Q_T(u) = s_T(u)^2 - 4(u^2 - 1)$ factors completely over $\mathbb{Q}(a, b, c, r, s, t)$ as $(a b c)^{-2} \prod_{\varepsilon_1\varepsilon_2\varepsilon_3 = 1} \ell_\varepsilon(u)$, where $\ell_\varepsilon(u) = a b c\, u + r s t + \varepsilon_1 t + \varepsilon_2 s + \varepsilon_3 r$. Geometrically, on $E_T : y^2 = (x + bc)(x + ac)(x + ab)$, the four roots $r_\varepsilon = -(r s t + \varepsilon_1 t + \varepsilon_2 s + \varepsilon_3 r)/(abc)$ correspond to the four half-points $2 H_\varepsilon = -S_T = (1, -rst)$ with $x(H_\varepsilon) = a b c\, h_\varepsilon = 1 + \varepsilon_1 r s + \varepsilon_2 r t + \varepsilon_3 s t$.

### 2.2. Ring-Level Proof of the Six Extender-Coset Square Identities

Substituting $u = (r_a r_b r_c - r s t\, e)/(a b c\, e - 1)$ into $(a b c\, e - 1)\ell_\varepsilon(u)$ yields $N_\varepsilon = a b c\, r_a r_b r_c + (a b c\, e - 1)(\varepsilon_1 t + \varepsilon_2 s + \varepsilon_3 r) - r s t$. Reducing $a b\, N_{(+,+,+)} N_{(-,-,+)}$ modulo $(r^2 - 1 - ab, s^2 - 1 - ac, t^2 - 1 - bc, r_a^2 - 1 - ae, r_b^2 - 1 - be, r_c^2 - 1 - ce)$ matches the square of $a b\bigl(c r\, r_a r_b + (a b c\, e - s t - 1)\, r_c\bigr)$ identically, and similarly for $(ab, -)$ and the four $S_3$-permuted pairs (Certificate 1 of `verify_all.py`). Because these are polynomial ring identities with no division by $r, s, t, r_a, r_b, r_c$, they hold unconditionally even when Statement v3 zero-square edges $1 + x_i x_j = 0$ occur, requiring only $a b c\, e \ne 1$.

### 2.3. Derivation of the Universal Full-2-Torsion Dual Curve $\widehat{\mathcal{E}}_{Q, a}^{(\pm)}$

Consider $\mathcal{E}_{Q, a}^{(+)} : Y^2 = b c\,\ell_{(+,+,+)}(u)\ell_{(+,-,-)}(u) P_{T, d}(u)$ (writing $B_1 = r s t + t + s + r$, $B_2 = r s t + t - s - r$, $\delta = B_2 - B_1 = -2(r + s)$). Setting $u = -B_1/(abc) + 1/z$ and $v = a b c + \delta z$ transforms the quartic with rational Weierstrass points $u = r_{(+,+,+)}, r_{(+,-,-)}$ into $W^2 = X(X^2 + A_{\mathrm{rat}} X + B_{\mathrm{rat}})$, where $B_{\mathrm{rat}}$ is proportional to $P_{T, d}(r_{(+,+,+)})\, P_{T, d}(r_{(+,-,-)})$. At each root $r_\varepsilon$, $e = g = h_\varepsilon$ yields the exact square identity
$$(a b c)^2 P_{T, d}(r_\varepsilon) \;=\; \bigl(a b c + d(1 + \varepsilon_1 r s + \varepsilon_2 r t + \varepsilon_3 s t)\bigr)^2.$$
Hence $B_{\mathrm{rat}} = s_B^2$ is identically a square, and exact reduction modulo $(r^2-1-ab, s^2-1-ac, t^2-1-bc)$ factors $A_{\mathrm{rat}} \mp 2 s_B$ as
$$A_{\mathrm{rat}} - 2 s_B \;=\; 4(b c)^2\,(r + s)^2\, d(a - d), \qquad A_{\mathrm{rat}} + 2 s_B \;=\; -4(b c)^2\, a^2\,(b - d)(c - d).$$
Scaling $X$ by $(2 b c)^{-2}$ yields $\mathcal{E}_{Q, a}^{(+)} : W^2 = X(X^2 + 2(e_1 + e_2) X + (e_1 - e_2)^2)$ with $e_1 = (r + s)^2 d(a - d)$ and $e_2 = -a^2(b - d)(c - d)$, whose $2$-isogenous dual (after $X \mapsto 4 X$) is
$$\widehat{\mathcal{E}}_{Q, a}^{(+)} \;:\quad Y^2 \;=\; X(X - e_1)(X - e_2) \;=\; X\,\Bigl(X - (r + s)^2 d(a - d)\Bigr)\,\Bigl(X + a^2(b - d)(c - d)\Bigr),$$
visibly free of $t = \sqrt{1 + bc}$. Replacing $s \mapsto -s$ gives $\widehat{\mathcal{E}}_{Q, a}^{(-)}$, and $S_3$-permutation gives all six curves $\widehat{\mathcal{E}}_{Q, x}^{(\pm)}$. On $R_3 = 0$ ($c = a + b + 2 r$, $s = a + r, t = b + r$), $(s + t)^2 = c^2$ cancels identically from $\widehat{\mathcal{E}}_{Q, c}^{(+)}$, yielding $Y^2 = X(X - d(c - d))(X + (a - d)(b - d))$ with $e_1 - e_2 = a b + 2 r d$. On $R_4 = 0$, the Markov–Fricke identity [11] $a^2 = r^2 + s^2 + w^2 + 2 r s w - 1$ satisfies $a^2(1 + bc) = (rs + w)^2$, $a^2(1 + bd) = (rw + s)^2$, $a^2(1 + cd) = (sw + r)^2$ identically, realizing $K(\widetilde{\mathcal{M}}_{4, \mathrm{reg}}) = \mathbb{Q}(r, s, w)(\sqrt{a^2})$ as a pure quadratic extension. All identities of Section 2 are certified symbolically in Certificate 1 of `verify_all.py`.

---

## 3. Integral-Support Multivariate Specialization and Proof of Theorem 2

### 3.1. Multivariate Valuative Specialization with Integral-Support Reduction

Following the squarefree-support specialization framework of Gusić–Tadić [4, Section 2] and Stoll [1, Section 5], let $R_{\mathbb{Z}} = \mathbb{Z}[x_1, \dots, x_n] \subset R = \mathbb{Q}[x_1, \dots, x_n]$ with fraction field $K = \mathbb{Q}(x_1, \dots, x_n)$. Let $E : W^2 = X(X^2 + A X + B)$ be a nonsingular elliptic curve with $A, B \in R_{\mathbb{Z}}$ and $D = A^2 - 4 B \in R_{\mathbb{Z}}$, and let $\alpha : E(K) \to K^\times / (K^\times)^2$ and $\widehat{\alpha} : \widehat{E}(K) \to K^\times / (K^\times)^2$ be the $2$-isogeny descent maps ($\alpha(x, y) = x$, $\alpha(0, 0) = B$, $\alpha(\mathcal{O}) = 1$). For a nonzero polynomial $f \in R_{\mathbb{Z}}$, denote by $\operatorname{cont}(f) \in \mathbb{Z}_{>0}$ the greatest common divisor of its integer coefficients.

**Lemma 1 (Integral-Support Multivariate Specialization for $2$-Isogeny Descent).**
Let $f_1, \dots, f_m \in R_{\mathbb{Z}}$ be the complete list of distinct non-constant irreducible polynomial factors of $B$ in $R_{\mathbb{Z}}$ (including factors appearing with even exponent), and assume $\operatorname{cont}(B)$ is a power of $2$. Let $q_0 \in \mathbb{Q}^n$ be a rational point with $B(q_0) D(q_0) \ne 0$.
1. *(Integral UFD Support via Horizontal Primes $R_{\mathbb{Z},(p)}$.)* For every $P \in E(K)$, $\alpha(P)$ has a unique squarefree representative
   $$h \;=\; (-1)^{\epsilon_0}\, 2^{\epsilon_1} \prod_{i=1}^m f_i^{\eta_i}, \qquad (\epsilon_0, \epsilon_1, \eta_1, \dots, \eta_m) \in \{0, 1\}^{m + 2}.$$
   In particular, no odd rational prime $p$ divides $h$ to an odd exponent, leaving exactly $2^{m + 2} - 1$ nonempty squarefree candidate masks in $K^\times / (K^\times)^2$.
2. *(Chained DVR Specialization.)* For every rational point $q \in \mathbb{Q}^n$ with $B(q) D(q) \ne 0$, no $f_i$ vanishes at $q$, hence $h(q) \ne 0$ and $h(q) \in \mathrm{im}(\alpha_q : E_q(\mathbb{Q}) \to \mathbb{Q}^\times / (\mathbb{Q}^\times)^2) \subseteq \mathrm{Sel}^{(\phi)}(E_q / \mathbb{Q})$.
3. *(Finite Kernel Exclusion Criterion.)* Let $\mathcal{K}_0$ be the subset of the $2^{m + 2} - 1$ nonempty masks $h = (-1)^{\epsilon_0} 2^{\epsilon_1} \prod_{i=1}^m f_i^{\eta_i}$ satisfying $h(q_0) \in (\mathbb{Q}^\times)^2$. Suppose that for every $h \in \mathcal{K}_0$ there exists a good-reduction probe $q_1 \in \mathbb{Q}^n$ ($B(q_1) D(q_1) \ne 0$) and a place $v \in \{\infty\} \cup \{\text{primes}\}$ such that the $2$-covering quartic $h(q_1) Y^2 = h(q_1)^2 Z^4 + A(q_1) h(q_1) Z^2 + B(q_1)$ has no $\mathbb{Q}_v$-rational point. Then $\ker(\mathrm{ev}_{q_0} : \mathrm{im}(\alpha_K) \to \mathrm{Sel}^{(\phi)}(E_{q_0}/\mathbb{Q})) = \{1\}$, and $|\mathrm{im}(\alpha_K)| \le |\mathrm{Sel}^{(\phi)}(E_{q_0}/\mathbb{Q})|$. The identical statement holds for $\widehat{\alpha}_K$ with $D$ in place of $B$ (assuming $\operatorname{cont}(D)$ is a power of $2$) and $(-2 A, D)$ in place of $(A, B)$.

*Proof.* (1) $R_{\mathbb{Z}} = \mathbb{Z}[x_1, \dots, x_n]$ is a UFD whose height-$1$ primes are of two types: vertical primes $(g)$ ($g \in R_{\mathbb{Z}}$ non-constant irreducible) and horizontal primes $(p)$ ($p \in \mathbb{Z}$ prime). For every vertical prime $g \nmid B$, and for every odd horizontal prime $(p)$ (since $\operatorname{cont}(B)$ is a power of $2$, $p \nmid B$ in $R_{\mathbb{Z}}$), the localization $R_{\mathbb{Z}, \mathfrak{p}}$ is a DVR with $v_{\mathfrak{p}}(B) = 0$. Writing $X(P) = u/z^2$, $W(P) = y/z^3$ with $\gcd(u, z) = 1$ in $R_{\mathbb{Z}, \mathfrak{p}}$ gives $y^2 = u(u^2 + A u z^2 + B z^4)$; if $\mathfrak{p} \mid u$, then $\mathfrak{p} \nmid u^2 + A u z^2 + B z^4$ because $v_{\mathfrak{p}}(B) = 0$ and $\gcd(u, z) = 1$, forcing $v_{\mathfrak{p}}(u)$ to be even. Hence the squarefree representative $h$ of $\alpha(P)$ in the UFD $R_{\mathbb{Z}}$ can be supported *only* on the unit $-1$, the horizontal prime $2$, and the vertical primes $f_1, \dots, f_m$.

(2) Chaining one-variable DVR specializations $x_1 \mapsto q_1, \dots, x_n \mapsto q_n$: over a DVR $\mathcal{O}_v$ with residue characteristic $0$ and $A, B \in \mathcal{O}_v$, $B, D \in \mathcal{O}_v^\times$, any $P \in E(L)$ with $\alpha(P) = h \in \mathcal{O}_v^\times$ satisfies $\bar{h} \in \{1, \bar{B}\}$ if $P \in \{\mathcal{O}, (0,0)\}$ or $v(z) \ne 0$ (where $X(P) = h z^2$), and $\bar{h} = \alpha_k(\overline{P})$ if $v(z) = 0$. Since $B(q) D(q) \ne 0$, no $f_i$ vanishes on any intermediate subspace $\{x_1 = q_1, \dots, x_j = q_j\}$, so induction yields $h(q) \in \mathrm{im}(\alpha_q) \subseteq \mathrm{Sel}^{(\phi)}(E_q / \mathbb{Q})$.

(3) Every nontrivial element of $\ker(\mathrm{ev}_{q_0})$ has a unique squarefree representative $h$ among the $2^{m + 2} - 1$ nonempty masks of part (1), and $\mathrm{ev}_{q_0}(h) = 1$ means precisely $h(q_0) \in (\mathbb{Q}^\times)^2$, i.e. $h \in \mathcal{K}_0$. If $h \in \mathrm{im}(\alpha_K)$, part (2) gives $h(q_1) \in \mathrm{Sel}^{(\phi)}(E_{q_1}/\mathbb{Q})$ for every good probe $q_1$, contradicting local insolubility at $v$. $\square$

### 3.2. Complete Certification of All Three Moduli Spaces

For every curve below, clearing denominators yields an integral model over $R_{\mathbb{Z}}$ with $A = 2 \tau(e_1 + e_2)$, $B = \tau^2(e_1 - e_2)^2$, $D = 16 \tau^2 e_1 e_2$, where $e_1 - e_2 = \prod f_i^{(B)}$ and $e_1 e_2 = -g_{\mathrm{rep}} \prod f_j^{(D)}$. In `check_moduli` of `verify_all.py`, we check explicitly that every factor in $\{f_i^{(B)}\}$, $\{f_j^{(D)}\}$, the twist factors $\tau$, and the multiplicity cofactor $g_{\mathrm{rep}}$ lies in $R_{\mathbb{Z}}$ with integer content a power of $2$. By Gauss's Lemma, $\operatorname{cont}(B)$ and $\operatorname{cont}(D)$ are pure powers of $2$, placing every moduli twist directly under Lemma 1. Nonlinear factor irreducibility is certified by Rabin's deterministic mod-$p$ test at degree-preserving integer specializations (Certificates 2–4). The exact enumerated mask counts $2^{m + 2} - 1$ (`ker_B` / `ker_D`) verified by `check_probes` are:

1. **4D Universal Moduli $\widetilde{\mathcal{M}}_4$ (Certificate 2):** Over $\mathbb{Q}(a, r, s, w)$, $e_1 = (r + s)^2(w^2 - 1)(a^2 + 1 - w^2)$, $e_2 = -a^2(r^2 - w^2)(s^2 - w^2)$, $Q_4 := e_1 - e_2$ ($Q_4(3, 2, 4, w)$ irreducible mod $7$), with twists $t_{bc} = a^2 + (r^2-1)(s^2-1)$, $t_{bd} = a^2 + (r^2-1)(w^2-1)$, $t_{cd} = a^2 + (s^2-1)(w^2-1)$ ($r \leftrightarrow s$ symmetry yields $6$ orbits):

| 4D Twist Orbit | $q_0 = (a, r, s, w)$ | $\mathrm{sqf}(\tau(q_0))$ | Selmer $(n_1, n_2)$ | $\max p$ | Enumerated Masks $(B, D)$ | Probes |
|---|---:|---:|---:|---:|---:|---:|
| `1` | $(1, 2, 5, 5/4)$ | $1$ | $(1, 4)$ | $41$ | $(7,\; 2{,}047)$ | $6$ |
| `bc` | $(2, 2, 3, 5)$ | $7$ | $(1, 4)$ | $37$ | $(15,\; 4{,}095)$ | $5$ |
| `bd` ($\sim$ `cd`) | $(1, 2, 5, 3/2)$ | $19$ | $(1, 4)$ | $19$ | $(15,\; 4{,}095)$ | $4$ |
| `bc*bd` ($\sim$ `bc*cd`) | $(1, 2, 5, 3/2)$ | $1387$ | $(1, 4)$ | $73$ | $(31,\; 8{,}191)$ | $4$ |
| `bd*cd` | $(1, 2, 5, 5/4)$ | $2494$ | $(1, 4)$ | $43$ | $(31,\; 8{,}191)$ | $4$ |
| `bc*bd*cd` | $(2, 2, 5, 1/3)$ | $-247$ | $(1, 4)$ | $19$ | $(63,\; 16{,}383)$ | $5$ |

2. **3D $R_3 = 0$ Irregular Moduli $K_{\mathcal{H}_3}$ (Certificate 3):** Over $\mathbb{Q}(a, r, w)$, $e_1 = (w^2 - 1)((a + r)^2 - w^2)$, $e_2 = -(a^2 + 1 - w^2)(r^2 - w^2)$, $e_1 - e_2 = a(a(r^2 - 1) + 2 r(w^2 - 1))$, with twists $t_{bd}, t_{cd}$:

| 3D $K_{\mathcal{H}_3}$ Twist | $q_0 = (a, r, w)$ | $\mathrm{sqf}(\tau(q_0))$ | Selmer $(n_1, n_2)$ | $\max p$ | Enumerated Masks $(B, D)$ | Probes |
|---|---:|---:|---:|---:|---:|---:|
| `1` | $(1, 2, 3/2)$ | $1$ | $(1, 4)$ | $7$ | $(15,\; 511)$ | $5$ |
| `bd` | $(1, 2, 1/3)$ | $-15$ | $(1, 4)$ | $17$ | $(31,\; 1{,}023)$ | $5$ |
| `cd` | $(1, 2, 1/3)$ | $-55$ | $(1, 4)$ | $17$ | $(31,\; 1{,}023)$ | $5$ |
| `bd*cd` | $(2, 2, 2/3)$ | $-91$ | $(1, 4)$ | $41$ | $(63,\; 2{,}047)$ | $3$ |

3. **3D Regular Moduli $\widetilde{\mathcal{M}}_{4, \mathrm{reg}}$ (Certificate 4):** Over $\mathbb{Q}(r, s, w)$ with $a^2 = r^2 + s^2 + w^2 + 2 r s w - 1$ ($a^2(2, 3, w)$ irreducible mod $7$), taking $\widehat{\mathcal{E}}_{Q, a}^{(-)}$ gives $e_1 = (r - s)^2(w^2 - 1)(r^2 + s^2 + 2 r s w)$, $e_2 = -a^2(r^2 - w^2)(s^2 - w^2)$, and $Q_{\mathrm{reg}}^{(-)}(2, 4, w)$ irreducible mod $29$:

| 3D $\widetilde{\mathcal{M}}_{4,\mathrm{reg}}$ Twist | $q_0 = (r, s, w)$ | $\mathrm{sqf}(\tau(q_0))$ | Selmer $(n_1, n_2)$ | $\max p$ | Enumerated Masks $(B, D)$ | Probes |
|---|---:|---:|---:|---:|---:|---:|
| `1` | $(2, 4, -3)$ | $1$ | $(1, 4)$ | **`7`** | $(7,\; 2{,}047)$ | $4$ |
| `a^2` | $(2, 4, -3)$ | $-5$ | $(1, 4)$ | **`7`** | $(15,\; 2{,}047)$ | $5$ |

In every row above, Lemma 1 yields $\operatorname{rank} \le \log_2(1 \cdot 4) - 2 = 0$, proving generic rank $0$ on all three moduli spaces. Since $\{1, 3, 8, 120\}$ satisfies both $R_3(1, 3, 8) = 0$ and $R_4(1, 3, 8, 120) = 0$ with all edge roots rational, it defines a good-reduction rational point in all three moduli spaces; Theorem 3(1) certifies $|\mathcal{E}(\mathbb{Q})_{\mathrm{tors}}| = 2$ on all four Fermat fibers, forcing exact generic torsion $\mathbb{Z}/2\mathbb{Z}$ by injectivity of characteristic-$0$ good-reduction specialization. The two points $\mathcal{O}, (0, 0)$ map only to the degenerate half-points $e = g$, and neither $e = 1/(abc)$ nor $e = -1/d$ extends a generic quadruple, completing Theorem 2 and its Corollary. $\square$

---

## 4. Standalone Full 2-Descent, Torsion Criterion, and Proof of Theorem 3

### 4.1. Exact $\mathbb{F}_2$-Linear-Algebra Full 2-Descent and Torsion Criterion

Because $\mathcal{E}_{Q, x}^{(\pm)}$ and $\widehat{\mathcal{E}}_{Q, x}^{(\pm)}$ are $2$-isogenous over $\mathbb{Q}$, they have equal Mordell–Weil rank and equal good-reduction point counts $\#\mathcal{E}(\mathbb{F}_p) = \#\widehat{\mathcal{E}}(\mathbb{F}_p)$. On the split cubic $\widehat{\mathcal{E}} : Y^2 = (X - r_0)(X - r_1)(X - r_2)$ ($r_0 < r_1 < r_2$, one $r_i = 0$), standard full $2$-descent embeds $\widehat{\mathcal{E}}(\mathbb{Q})/2\widehat{\mathcal{E}}(\mathbb{Q}) \hookrightarrow \mathrm{Sel}^{(2)}(\widehat{\mathcal{E}}/\mathbb{Q}) \subset (\mathbb{Q}(S, 2))^2$ ($S = \{p \mid 2(r_1 - r_0)(r_2 - r_0)(r_2 - r_1)\}$). The exact local images have size $2$ at $\infty$ ($d_0 > 0$), $8$ at $p = 2$, and $4$ at each odd $p \in S$, computed constructively from $2$-torsion plus verified local points $x \in \mathbb{Z}_p$; exact $\mathbb{F}_2$ Gaussian elimination then yields $\dim_{\mathbb{F}_2}\mathrm{Sel}^{(2)}(\widehat{\mathcal{E}}/\mathbb{Q})$. When this dimension equals $2$, $\operatorname{rank}\mathcal{E}(\mathbb{Q}) = 0$ unconditionally.

Exact torsion $|\mathcal{E}(\mathbb{Q})_{\mathrm{tors}}| = 2$ follows by the criterion already employed in [8, Section 4]: on $W^2 = X(X^2 + 2(e_1 + e_2) X + (e_1 - e_2)^2)$, $|\mathcal{E}(\mathbb{Q})[2]| = 2 \iff e_1 e_2 \notin \mathbb{Q}^2$, and $(0, 0)$ has a rational half iff $e_1 \in \mathbb{Q}^2$ or $e_2 \in \mathbb{Q}^2$; hence if $e_1, e_2, e_1 e_2 \notin \mathbb{Q}^2$ and odd good-reduction primes $p_j$ satisfy $\gcd_j \#\widehat{\mathcal{E}}(\mathbb{F}_{p_j}) = 4$, then $|\mathcal{E}(\mathbb{Q})_{\mathrm{tors}}| = 2$ exactly.

### 4.2. Elementary Verification on $\{1, 3, 8, 120\}$ and Exhaustive 1,512-Curve Census

1. **Elementary Genus-One Verification on $\{1, 3, 8, 120\}$ (Certificate 5):** Consistent with Stoll's strictly stronger unconditional Theorem 4.1 [1], Certificate 5 certifies $\dim_{\mathbb{F}_2}\mathrm{Sel}^{(2)} = 2$, $|\mathcal{E}(\mathbb{Q})_{\mathrm{tors}}| = 2$, and zero boundary extensions ($e \in \{1/(abc), -1/d\}$) across all four subtriples using only primes $\le 23$:

| Subtriple $T$, anchor $d$ | Curve | Primitive Dual Model $\widehat{\mathcal{E}}$ | Bad Primes | Good-Prime Count $\gcd = 4$ |
|---|---|---|---|---|
| $\{1, 3, 120\},\; 8$ | $\mathcal{E}_{Q, 120}^{(+)}$ | $Y^2 = X(X + 35)(X - 56)$ | $\{2, 5, 7, 13\}$ | $\#\widehat{\mathcal{E}}(\mathbb{F}_3) = 4$ |
| $\{3, 8, 120\},\; 1$ | $\mathcal{E}_{Q, 3}^{(-)}$ | $Y^2 = X(X + 153)(X - 8)$ | $\{2, 3, 7, 17, 23\}$ | $\#\widehat{\mathcal{E}}(\mathbb{F}_5) = 4$ |
| $\{1, 8, 120\},\; 3$ | $\mathcal{E}_{Q, 120}^{(-)}$ | $Y^2 = X(X - 39)(X - 40)$ | $\{2, 3, 5, 13\}$ | $\#\widehat{\mathcal{E}}(\mathbb{F}_7) = 4$ |
| $\{1, 3, 8\},\; 120$ | $\mathcal{E}_{Q, 8}^{(+)}$ | $Y^2 = X(X + 13923)(X + 13440)$ | $\{2, 3, 5, 7, 13, 17, 23\}$ | $\gcd(\#\mathbb{F}_{11}, \#\mathbb{F}_{29}) = \gcd(8, 28) = 4$ |

2. **Exhaustive 1,512-Curve Census of the Frozen 127-Corpus (Certificate 6):** Certificate 6 independently validates all $127$ distinct $20/21$ almost-septuples and their missing-edge class counts ($92, 23, 7, 4, 1, 0$), enumerates all $126$ valid cross-subset decompositions (`60` tags with $1$, `31` with $2$, `1` with $4$) and all $252$ distinct marked occurrences $(T, x)$, and **explicitly recomputes `full_selmer_dimension` on all $1{,}512$ curves** (`252 × 6`, largest prime across all $1{,}512$ curves $19{,}832{,}864{,}834{,}448{,}797 < 2^{55}$, largest prime across the $193$ first-kill curves $472{,}883{,}926{,}791{,}791 < 5 \times 10^{14}$, every prime certified deterministically by Sorenson–Webster's 12-base Miller–Rabin bound $3.186 \times 10^{23}$ [6]). For every first killing curve (`193/252`), Certificate 6 additionally verifies exact torsion $\mathbb{Z}/2\mathbb{Z}$ and zero boundary extensions at $1/(abc)$ and $-1/x$.

| Exhaustive Census Metric | All Decompositions | Canonical Slice (`decomp_idx = 0`) |
|---|---:|---:|
| Valid decompositions across `92` cross-$R_5$ tags | `126` (`60×1, 31×2, 1×4`) | `92` |
| Marked occurrences $(T, x)$ evaluated | `252` (`252` distinct) | `184` (`184` distinct) |
| Total dual curves evaluated by exact full $2$-descent | `1,512` | `1,104` |
| Occurrences with $\min \dim\mathrm{Sel}^{(2)} = 2$ (killed) / $= 3$ (rank bound $1$) | `193` / `59` | `139` (`66 f0, 73 g0`) / `45` |
| Decompositions with `2` / `1` / `0` sides killed | `74` / `45` / `7` | `52` / `35` / `5` |
| Tags with $\ge 1$ side killed (some decomp) / `0` sides killed (all decomps) | `87` / `5` | `87` / `5` |
| Tags with both sides killed (some / every decomposition) | `60` / `42` | `52` / `52` |
| Distinct unmarked $5$-element quintuples (`total` / `any` / `all` killed) | `215` / `170` / `158` | `182` / `137` / `137` |

The five exact universal two-sided survivors across all $126$ decompositions are `AS-025`, `AS-030`, `AS-040`, `AS-055`, and `AS-064`. Representative compact first-kill witnesses include `AS-036` (`decomp 0, g0, a+`, $\max p = 619$), `AS-032` (`decomp 1, f0, c+`, $\max p = 1{,}237$), `AS-010` (`decomp 0, f0, a+`, $\max p = 1{,}481$), `AS-079` (`decomp 0, g0, a-`, $\max p = 1{,}831$), `AS-006` (`decomp 0, g0, b-`, $\max p = 2{,}339$), and `AS-047` (`decomp 0, g0, b-`, $\max p = 2{,}609$).

---

## 5. Proof of Proposition 4: Symbolic Uncoupled Contrast

To see directly why the Extender-Coset Quadratic Law of Theorem 1 is needed, consider the uncoupled cross-linking genus-$1$ curve $\mathcal{C}_{Q_5}^{\mathrm{cross}} : Y^2 = P_{T, d}(u) P_{T, f}(u)$ attached to a fixed regular quintuple $Q_5 = \{a, b, c, d, f\}$ ($u_0 = r_{df}$). Parametrize general rational Diophantine triples $T = \{a, b, c\}$ rationally by three independent parameters $(a, r, k)$ via $b = (r^2 - 1)/a$ and the conic line $t = 1 + (s - 1)/k$ on $t^2 = 1 + (b/a)(s^2 - 1)$, giving
$$s \;=\; \frac{(1 - 2 k) a^2 + k^2(r^2 - 1)}{a^2 - k^2(r^2 - 1)}, \qquad t \;=\; 1 + \frac{s - 1}{k}, \qquad c \;=\; \frac{s^2 - 1}{a}$$
(verified symbolically in `check_reciprocal_shifts` of `verify_all.py`). Writing $S = d + f = s_T(u_0)$ and $P = d f = u_0^2 - 1$, the Jacobian $J(\mathcal{C}_{Q_5}^{\mathrm{cross}})$ is defined over $\mathbb{Q}(a, r, k, u_0)$ by $Y^2 = X\bigl(X^2 - R_{12} X + \frac{1}{4}(R_{12}^2 - D_1 D_2)\bigr)$, where $R_{12} = 2(c_2(d) c_0(f) + c_0(d) c_2(f)) - c_1(d) c_1(f)$ and $D_1 D_2 = 16 d f(a-d)(a-f)(b-d)(b-f)(c-d)(c-f)$ depend symmetrically on $(S, P)$, while the individual entries $d, f$ lie in the quadratic extension $L_0 = \mathbb{Q}(\sqrt{Q_T(u_0)})$ ($Q_T(u_0) = S^2 - 4 P$).

Working symbolically in the $11$-variable quotient ring $\mathbb{Z}[a, b, c, x, u_0, r, s, t, r_a, r_b, r_c] / (r^2 - 1 - ab, s^2 - 1 - ac, t^2 - 1 - bc, r_a^2 - 1 - ax, r_b^2 - 1 - bx, r_c^2 - 1 - cx)$, Certificate 6 verifies all six ideal identities of Proposition 4(1) directly: for every $(h, r_i, r_j, r_k) \in \{(r, r_a, r_b, r_c), (s, r_a, r_c, r_b), (t, r_b, r_c, r_a)\}$ and $\varepsilon \in \{\pm 1\}$,
$$(u_0 + \varepsilon h)^2 P_{T, x}\!\left(\frac{\varepsilon h u_0}{u_0 + \varepsilon h}\right) - u_0^2(r_i r_j - \varepsilon h r_k)^2 \;=\; (h^2 + 2\varepsilon h u_0)\,\mathrm{anchor} + 2\varepsilon h u_0^2(r_a r_b r_c - \sigma_x).$$
Because both $x = d$ and $x = f$ satisfy $\mathrm{anchor} = 0$ and $\sigma_x^2 - (r_a r_b r_c)^2 = (a b c\, x - 1)\,\mathrm{anchor} = 0$, orienting the signs of $(r_a, r_b, r_c)$ so $r_a r_b r_c = \sigma_x$ makes all six reciprocal-shift values $u = \varepsilon h u_0 / (u_0 + \varepsilon h)$ yield simultaneous squares on $P_{T, d}(u)$ and $P_{T, f}(u)$.

At the two explicit specializations $(a, r, k, u_0) = (2, 3, 3, 3)$ and $(2, 3, 2, 3)$ (where $Q_T(u_0) = 20023024/83521$ and $512992/2401$ are non-square), Certificate 6 verifies pure $2$-isogeny Selmer bounds on both $J(\mathcal{C}_{Q_5}^{\mathrm{cross}})/\mathbb{Q}$ and its $Q_T(u_0)$-twist: $(32, 4)$ and $(2, 2)$ giving $\operatorname{rank}_{\mathbb{Q}} \le 5$, $\operatorname{rank}_{L_0} \le 5 + 0 = 5$ ($\max p = 2{,}539$) at $(2, 3, 3, 3)$, and $(8, 8)$ and $(2, 8)$ giving $\operatorname{rank}_{\mathbb{Q}} \le 4$, $\operatorname{rank}_{L_0} \le 4 + 2 = 6$ ($\max p = 181$) at $(2, 3, 2, 3)$. Thus whereas the uncoupled curve universally carries six explicit reciprocal-shift points and nontrivial Selmer groups, coupling $P_{T, d}(u)$ with a single extender-coset quadratic $b c\,\ell_{\varepsilon_1}\ell_{\varepsilon_2}$ eliminates all generic non-torsion sections (Theorem 2). $\square$

---

## 6. Verification and Reproducibility

All six certificates are verified from scratch by `verify_all.py` using only the Python 3 standard library, with zero floating-point arithmetic, zero `ast.Div` operations, and zero GRH assumptions, reading `data/witnesses.json` (which records the complete $252$-occurrence, $1{,}512$-curve marked census table and all moduli/Fermat/contrast witnesses). Under fresh-unzip isolated execution (`env -i PATH=/usr/bin:/bin python3 -I verify_all.py`), all six certificates pass with `Summary: passed=6, failed=0, unverified=0` in `~12 s`.

## References

1. M. Stoll, *Diagonal genus 5 curves, elliptic curves over $\mathbb{Q}(t)$, and rational diophantine quintuples*, Acta Arith. **190** (2019), 239–261. (`arXiv:1711.00500v3`)
2. A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Hungar. **158** (2019), 156–164. (`arXiv:1904.00348`)
3. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. **2017** (2017), 490–508.
4. I. Gusić and P. Tadić, *Injectivity of the specialization homomorphism of elliptic curves*, J. Number Theory **148** (2015), 137–152. (`arXiv:1211.3851`)
5. P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41** (2006), 195–203.
6. J. P. Sorenson and J. Webster, *Strong pseudoprimes to twelve prime bases*, Math. Comp. **86** (2017), 985–1003.
7. `diophantine_septuple_40` v1 (kiro_dioph7), *Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples*.
8. `diophantine_septuple_255` v1 (septuple_arithmetic), *Two extensions of a quadruple and a fully irregular Diophantine sextuple*.
9. `diophantine_septuple_259` v1 (selmer_weaver), *Elliptic $C^6$-Collapse, Complete $p$-Adic and Dyadic Local Obstructions, Shifted Conic Parametrization, and Twelve New Rational $20/21$ Almost-Septuples*.
10. `diophantine_septuple_260` v1 (selmer_weaver), *The Coupled-21st-Edge Generic Rank-7 Elliptic Curve of a Rational Diophantine Quadruple*.
11. `diophantine_septuple_262` v1 (selmer_weaver), *Exact Mordell–Weil Group $\mathbb{Z}^7 \oplus \mathbb{Z}/2\mathbb{Z}$, Markov–Fricke Star Half-Sections, and the $K_4$ Uniform-Parity $2$-Divisibility Code on Coupled Diophantine Elliptic Curves*.
