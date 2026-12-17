# Four Explicit Positive-Dimensional Curves in the Non-Regular Diophantine Sextuple Locus $Z_6^{\mathrm{RQ}=0}$

## Abstract

Let $X_m$ be the variety of ordered $m$-tuples $(v_0, \dots, v_{m-1})$ of distinct nonzero elements with $1 + v_i v_j = w_{ij}^2$ for all $0 \le i < j < m$. While $X_6$ is of general type over $\overline{\mathbb{Q}}$ (`diophantine_septuple_151` v2 [4]) and classical infinite families [2, 3] lie in the regular-quintuple locus ($P_5 = 0$), the open non-regular locus $Z_6^{\mathrm{RQ}=0}$ ($P_5 \neq 0$ on all six quintuples) previously contained only one known curve, $C_{3748}/\mathbb{Q}(t)$ [1] ($R_4 = 3$, carrying $be = -3/4$). We construct and analyze in characteristic $0$ four pairwise geometrically non-isomorphic positive-dimensional curves in $Z_6^{\mathrm{RQ}=0}$ over number fields, all free of $-3/4$ products and $1 + v_i v_j = 0$ edges: (1) a genus-$0$ curve $C_6''/\mathbb{Q}(\sqrt{5})$ ($R_4 = 6$, omitted-edge graph $C_6$), lifting the recurrence curve of `diophantine_septuple_49` v3 [11] via a conic pullback to yield infinitely many non-regular sextuples over $\mathbb{Q}(\sqrt{5})$; (2) a genus-$1$ curve $C_6'/\mathbb{Q}(\sqrt{3})$ ($R_4 = 2$) with degree-$2$ elliptic quotient of rank $\ge 1$, giving infinitely many sextuples over $\mathbb{Q}(\sqrt{3})$; (3) a genus-$1$ curve $C_6/\mathbb{Q}(\sqrt{3})$ ($R_4 = 3$), locally empty at a split prime above $11$ over $\mathbb{Q}(\sqrt{3})$ but of rank $\ge 1$ over $\mathbb{Q}(\sqrt{2},\sqrt{3})$; and (4) a genus-$1$ curve $C_6'''/K_4$ ($R_4 = 3$) over the $S_4$-quartic field $K_4 = \mathbb{Q}[r]/(20r^4 - 12r^3 - 11r^2 + 6r + 1)$. We further establish a girth-$\ge 5$ bound ($R_4 \le 6$ when $\sqrt{2} \notin K$), a signed-permutation descent criterion for $C_6''$, a complete characteristic-$0$ classification of the palindromic $R_4 \ge 2$ biquadratic family (zero $\mathbb{Q}$-orbits; three Galois orbits $C_6', C_6, C_6'''$), and Faltings finiteness (genera $9$–$21$) for all nonzero Dujella extensions of $C_6'', C_6', C_6$, certified by a standalone pure-Python/SymPy verifier (`verify_all.py`).

---

## 1. Introduction and Scope

A **Diophantine $m$-tuple** over a field $K$ of characteristic $\neq 2$ is a set $\{v_0, \dots, v_{m-1}\} \subset K^\times$ of $m$ distinct nonzero elements such that $1 + v_i v_j$ is a square in $K$ for all $0 \le i < j < m$ (including zero squares $1 + v_i v_j = 0$, as permitted under Statement v3 of `r/diophantine_septuple`). Recall the classical regularity polynomials (Dujella [6]; `diophantine_septuple_151` v2 [4]):
- A quadruple $\{a, b, c, d\}$ is **regular** if
  $$P_4(a,b,c,d) = (a+b-c-d)^2 - 4(ab+1)(cd+1) = 0,$$
  equivalently $d = d_\pm(a,b,c) = a+b+c + 2abc \pm 2\sqrt{(1+ab)(1+ac)(1+bc)}$. We write $R_4(S)$ for the count of regular quadruples in a sextuple $S$.
- A quintuple $\{a, b, c, d, e\}$ is **regular** if
  $$P_5(a,b,c,d,e) = (s_1-s_5)^2 - 4(1+s_2+s_4) = 0,$$
  where $s_k$ is the $k$-th elementary symmetric polynomial in $a,b,c,d,e$. Write $t_k$ for the elementary symmetric polynomials in $(a_1,a_2,a_3,a_4)=(a,b,c,d)$. The identity
  $$(t_4 - 1)^2 P_5(a,b,c,d,e) = \bigl((t_4-1)^2 e - t_1(t_4+1)-2t_3\bigr)^2 - 4\prod_{1\le i<j\le 4}(1+a_i a_j)$$
  gives precisely the Dujella regular-fifth extensions $e_\pm(a,b,c,d)$ as roots in $e$ whenever $t_4 \ne 1$. We write $\mathrm{RQ}(S)$ for the count of regular quintuples in $S$, and $Z_6^{\mathrm{RQ}=0} \subset X_6$ for the Zariski-open locus where $P_5 \neq 0$ on all six quintuples.

Classical infinite families of rational Diophantine sextuples — notably the elliptic-curve family of Dujella, Kazalicki, Mikić, and Szikszai [2] and the two-regular-quadruple, one-regular-quintuple family of Dujella, Kazalicki, and Petričević [3] — lie inside the sublocus $\mathrm{RQ}(S) \ge 1$, and therefore yield infinite families over every number field containing a regular quintuple. In `diophantine_septuple_151` v2 [4], $X_6$ is shown to be of general type over $\overline{\mathbb{Q}}$. Inside the open non-regular locus $Z_6^{\mathrm{RQ}=0}$, Gibbs's searches and subsequent corpus compilations identified 95 sporadic rational sextuples, and `diophantine_septuple_200` v1 [1] (Section 3 & Appendix A) constructed the 1-parameter rational curve $C_{3748}/\mathbb{Q}(t)$ ($R_4 = 3$, $\mathrm{RQ} = 0$, carrying a constant pairwise product $be = -3/4$, e.g. at $t = 2$ yielding $\{2418/241, 241/32, 20585/7712, 16665/7712, -24/241, -34385880/360202441\}$).

In `diophantine_septuple_221` v1 [5], we constructed positive-rank genus-$1$ curves in the completely irregular quintuple locus $Z_5 \setminus R_5$ over $\mathbb{Q}$ and $\mathbb{Q}(\sqrt{3})$ via symmetric unramified $(2,2)$-covers. (In `diophantine_septuple_223` v1 [7], relaxing the $C_3$/palindromic constraints to the $P_3 \sqcup P_3$ mutual-twin locus produces a 2-dimensional properly elliptic surface $\mathcal{E}_1/\mathbb{Q} \subset Z_6^{\mathrm{RQ}=0}$ over $\mathbb{Q}$.) Here we construct and classify four rigid, pairwise geometrically non-isomorphic curves in $Z_6^{\mathrm{RQ}=0}$ over number fields that avoid all $-3/4$ pairwise products ($v_i v_j \neq -3/4$), cover regular-quadruple counts $R_4 \in \{2, 3, 6\}$, and establish exact Galois-descent obstructions and complete characteristic-$0$ classification for the palindromic $R_4 \ge 2$ $(2,2)$-cover family.

The six-cycle entry curve underlying $C_6''$ is parametrized in Theorem B of Paper 49 v3 [11]. Section 3 identifies its coordinates and constructs the conic lift on which all fifteen Diophantine square conditions hold.

On each smooth projective model $\widetilde C$ of $C_6''$, $C_6'$, $C_6$, and $C_6'''$, define the admissible open subset $U$ by deleting the following points:

1. Any $v_i$ has a pole or a zero.
2. Two entries coincide.
3. A pair satisfies $v_i v_j=-3/4$ or $1+v_i v_j=0$.
4. One of the six quintuples satisfies $P_5=0$.
5. A quadruple outside the prescribed regular quadruples for that curve satisfies $P_4=0$.

Use the following chart exclusions as well. On $C_6''$, exclude $t=1/2$ and $t=\infty$ for the map to the conic. On the biquadratic models of $C_6'$, $C_6$, and $C_6'''$, exclude $H=0,\infty$. On $C_6'$ also exclude $t=0,\infty$ in the quartic model, and on $C_6$ exclude $1-3t^2=0$ in the quartic model. These chart exclusions are finite because the corresponding coordinate functions are nonconstant. The verifier checks that each entry and each function whose zeros are deleted is nonzero in the respective function field. Entry poles are finite, and the prescribed $P_4$ identities and all fifteen square identities hold on $U$. All displayed sextuple specializations are verified on these opens.

### Summary of Main Results

| Curve | Field of Definition | Genus | $R_4$ | $\mathrm{RQ}$ | Infinite Points Over | $j$-Invariant Degree over $\mathbb{Q}$ |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| $C_6''$ | $\mathbb{Q}(\sqrt{5})$ | $0$ | $6$ ($C_6$) | $0$ | $\mathbb{Q}(\sqrt{5})$ ($\mathbb{P}^1$) | N/A ($g=0$) |
| $C_6'$ | $\mathbb{Q}(\sqrt{3})$ | $1$ | $2$ | $0$ | $\mathbb{Q}(\sqrt{3})$ ($\operatorname{rank} E_{\mathrm{quot}}'(\mathbb{Q}(\sqrt{3})) \ge 1$) | $2$ |
| $C_6$ | $\mathbb{Q}(\sqrt{3})$ | $1$ | $3$ | $0$ | $\mathbb{Q}(\sqrt{2},\sqrt{3})$ ($\operatorname{rank} E_J(\mathbb{Q}(\sqrt{2},\sqrt{3})) \ge 1$; $C_6(\mathbb{Q}(\sqrt{3})) = \emptyset$) | $2$ |
| $C_6'''$ | $K_4$ ($S_4$-quartic) | $1$ | $3$ | $0$ | $\overline{\mathbb{Q}}$ (geometric genus $1$; $K_4$-rank not determined) | $4$ |

All four curves have generically distinct, nonzero entries, zero $-3/4$ pairwise products ($v_i v_j \neq -3/4$), and zero $1 + v_i v_j = 0$ edges. Since $C_6''$ has genus $0$ and the three elliptic curves $C_6'$, $C_6$, and $C_6'''$ have distinct minimal polynomials for their Jacobian $j$-invariants over $\mathbb{Q}$, the four curves are pairwise non-isomorphic over $\overline{\mathbb{Q}}$.

---

## 2. Regularity-Graph Obstruction (Girth $\ge 5$) and 6-Cycle Descent

For any Diophantine sextuple $S = \{v_0, \dots, v_5\}$, each regular quadruple $Q \subset S$ omits a unique pair $\{v_i, v_j\} = S \setminus Q$. Define the **omitted-edge graph** $H(S)$ on the 6 vertices $\{0, \dots, 5\}$ whose edges are the pairs $\{i, j\}$ such that $S \setminus \{v_i, v_j\}$ is a regular quadruple. Thus $|E(H(S))| = R_4(S)$.

### Theorem 1 (Girth-$\ge 5$ Regular-Quadruple Obstruction)
Let $S = \{v_0, \dots, v_5\}$ be a Diophantine sextuple over a field $K$ of characteristic $\neq 2$.
1. The omitted-edge graph $H(S)$ contains no triangle ($C_3$) over any field $K$.
2. If $H(S)$ contains a 4-cycle ($C_4$), then there exist distinct elements $e, f \in S$ with $1 + ef = 1/2$, forcing $\sqrt{2} \in K$.
3. Consequently, whenever $\sqrt{2} \notin K$, $H(S)$ has girth at least $5$, and hence $R_4(S) = |E(H(S))| \le 6$ (with equality possible only for the 6-cycle $C_6$ or the 5-cycle with one pendant edge).

**Proof.**
1. Suppose $H(S)$ contains a triangle on $\{v_0, v_1, v_2\}$, so that $S \setminus \{v_0, v_1\}$, $S \setminus \{v_0, v_2\}$, and $S \setminus \{v_1, v_2\}$ are regular quadruples. The complement $\{v_3, v_4, v_5\}$ is a common triple inside all three quadruples, so $v_0, v_1, v_2$ are all roots of the quadratic equation $P_4(v_3, v_4, v_5, X) = 0$. Since $v_0, v_1, v_2$ are pairwise distinct, this is impossible.
2. Suppose $H(S)$ contains a 4-cycle $c - a - d - b - c$, omitting vertices $\{e, f\}$. Then $\{a, b\} = \{d_+(c, e, f), d_-(c, e, f)\}$ and $\{a, b\} = \{d_+(d, e, f), d_-(d, e, f)\}$ with $c \neq d$. Comparing the Vieta sums $a + b = 2(c + e + f + 2cef) = 2(d + e + f + 2def)$ gives
   $$2(c - d)(1 + 2ef) = 0 \implies ef = -\frac{1}{2} \implies 1 + ef = \frac{1}{2}.$$
   Since $1 + ef$ is a square in $K$, we must have $\sqrt{2} \in K$.
3. Exhaustive enumeration over all $2^{15}$ simple graphs on $6$ vertices in `verify_all.py` confirms that the maximum edge count with no $C_3$ and no $C_4$ is $6$, achieved precisely by $C_6$ and by $C_5$ with one pendant edge. $\square$

### Theorem 2 (6-Cycle Linear Descent and $\sqrt{5}$ Obstruction)
Suppose $S = \{v_0, v_1, v_2, v_3, v_4, v_5\}$ has omitted-edge graph $H(S) = C_6$ with cycle $0 - 4 - 2 - 3 - 1 - 5 - 0$, so the six regular quadruples are
$$\{0,1,3,5\},\; \{0,1,4,5\},\; \{0,2,3,4\},\; \{0,2,4,5\},\; \{1,2,3,4\},\; \{1,2,3,5\}.$$
Let $(a, b, c) = (v_0, v_1, v_2)$.
1. The three Vieta sum relations for the three regular-quadruple pairs $\{v_3, v_4\} = \{d_+(a,b,v_5), d_-(a,b,v_5)\}$, $\{v_3, v_5\} = \{d_+(a,c,v_4), d_-(a,c,v_4)\}$, $\{v_4, v_5\} = \{d_+(b,c,v_3), d_-(b,c,v_3)\}$ form the $3 \times 3$ linear system
   $$M(a,b,c) \begin{pmatrix} v_3 \\ v_4 \\ v_5 \end{pmatrix} = \begin{pmatrix} 2b + 2c \\ 2a + 2c \\ 2a + 2b \end{pmatrix}, \qquad M(a,b,c) = \begin{pmatrix} -4bc - 2 & 1 & 1 \\ 1 & -4ac - 2 & 1 \\ 1 & 1 & -4ab - 2 \end{pmatrix},$$
   with determinant $\det M(a,b,c) = -4\bigl(16a^2b^2c^2 + 8abc(a+b+c) + 3(ab+ac+bc)\bigr)$.
2. On the 1-parameter family $C_6''$ constructed in Section 3, the elementary symmetric polynomials $e_1 = a+b+c$, $e_2 = ab+ac+bc$, $e_3 = abc$ satisfy $e_1 + 4e_3 = 2$ and $5e_2 = (e_1 - 3)(e_1 + 2)$ (while $e_1' + 4e_3' = -2$ for $(v_3, v_4, v_5)$). The cubic polynomial $P_{e_1}(T) = T^3 - e_1 T^2 + \frac{e_1^2 - e_1 - 6}{5} T - \frac{2 - e_1}{4}$ satisfies identically
   $$\operatorname{disc}_T(P_{e_1}) = \frac{1}{5}\left(\frac{(2e_1 - 1)(2e_1^2 + 3e_1 + 18)}{20}\right)^2, \qquad (1+ab)(1+ac)(1+bc) = \frac{1}{5}\left(\frac{e_1 + 2}{4}\right)^2.$$
   In particular, the labeled Diophantine sextuple family $C_6''$ descends to a number field $K$ if and only if $\sqrt{5} \in K$.

The omitted-edge graph and the triangle/4-cycle Vieta arguments in this section build on `diophantine_septuple_164` v2, Section 2 [9], which already derives the subtraction $ef=-1/2$ and the associated $\sqrt{2}$ obstruction, and treats the 6-cycle discriminant obstruction involving $\sqrt{5}$. `diophantine_septuple_172` v1, Section 2 [10], develops the fixed-pair recurrence. The contribution here is the explicit number-field families in the non-regular locus and the labeled 6-cycle descent analysis, rather than the earlier graph and recurrence mechanisms.

---

## 3. The Genus-0 Curve $C_6'' / \mathbb{Q}(\sqrt{5})$ ($R_4 = 6, \mathrm{RQ} = 0$)

### Theorem 3 (Explicit Genus-0 Curve in $Z_6^{\mathrm{RQ}=0}$ over $\mathbb{Q}(\sqrt{5})$)
Let $\sigma(x) = \frac{1}{1-x}$ be the order-$3$ Möbius automorphism of $\mathbb{P}^1$, and set
$$f_\pm(x) = \frac{2\sqrt{5}\,x - \sqrt{5} \pm 1}{4x(x-1)}, \qquad x(t) = \frac{t^2 - 1}{2t - 1}, \qquad Y(t) = \frac{t^2 - t + 1}{2t - 1},$$
so that $Y(t)^2 = x(t)^2 - x(t) + 1$ identically in $\mathbb{Q}(t)$. Define the six rational functions in $\mathbb{Q}(\sqrt{5})(t)$:
$$v_0(t) = f_+(x(t)),\quad v_1(t) = f_+(\sigma(x(t))),\quad v_2(t) = f_+(\sigma^2(x(t))),$$
$$v_3(t) = f_-(x(t)),\quad v_4(t) = f_-(\sigma(x(t))),\quad v_5(t) = f_-(\sigma^2(x(t))).$$
Then:
1. All $15$ pairwise expressions $1 + v_i(t) v_j(t) = w_{ij}(t)^2$ are exact squares of explicit rational functions $w_{ij}(t) \in \mathbb{Q}(\sqrt{5})(t)$.
2. Generically in $\mathbb{Q}(\sqrt{5})(t)$, the six entries are pairwise distinct and nonzero, with $v_i v_j \neq -3/4$, $1 + v_i v_j \neq 0$, $R_4 = 6$ (omitted-edge cycle $0 - 4 - 2 - 3 - 1 - 5 - 0$), and $P_5 \neq 0$ for all six quintuples.
3. Every $t\in U(\mathbb{Q}(\sqrt{5}))$ gives an admissible non-regular Diophantine sextuple in $Z_6^{\mathrm{RQ}=0}(\mathbb{Q}(\sqrt{5}))$. The excluded rational parameters are $-1,0,1/2,1,2,\infty$. The certificate lists the irreducible exclusion polynomials over $\mathbb{Q}(\sqrt{5})$.

**Explicit Verified Specializations.** At $t = 3$, $C_6''$ specializes to the verified `RQ = 0` sextuple over $\mathbb{Q}(\sqrt{5})$:
$$\left\{\frac{25 + 55\sqrt{5}}{96},\; \frac{9 - 39\sqrt{5}}{160},\; \frac{-16 + 4\sqrt{5}}{15},\; \frac{-25 + 55\sqrt{5}}{96},\; \frac{-9 - 39\sqrt{5}}{160},\; \frac{16 + 4\sqrt{5}}{15}\right\},$$
and `verify_all.py` certifies complete 15/15 exact square roots, distinctness, nonzeroness, $R_4 = 6$, and $\mathrm{RQ} = 0$ at $t \in \{3, 4, 5\}$.

**Attribution and square lift.** Paper 49 v3, Section 6, Theorem B [11] parametrizes the underlying rational curves over $\mathbb{Q}(\sqrt{5})$ in the six-cycle polynomial $R_4$-regularity locus $C_0$. Before the conic pullback, set $x_0=v_0$, $x_1=v_4$, and $x_3=v_3$, with the full cycle ordered as $(v_0,v_4,v_2,v_3,v_1,v_5)$. Then
$$m=\frac{v_3}{v_0}=\frac{2\sqrt{5}\,x-\sqrt{5}-1}{2\sqrt{5}\,x-\sqrt{5}+1}.$$
These functions satisfy Paper 49's conic $Q_+$ and its parametrization
$$2x_0^2-6x_0x_3+2x_3^2+5x_0-5x_3=0,\qquad x_0=\frac{5(m-1)}{2m^2-6m+2}.$$
The corresponding $x_1$ is the positive-sign formula of Theorem B,
$$x_1=\frac12\left(\frac{2m^3-2m^2-5m+4}{2(m-1)(m^2-3m+1)}+\frac{\sqrt{5}\,(2m-3)(4m^2-7m+4)}{10(m-1)(m^2-3m+1)}\right).$$
The verifier checks these identities and all six boundary recurrences over $\mathbb{Q}(\sqrt{5})(x)$.

Paper 49 v3 treats the polynomial $R_4$-recurrence boundary $C_0$. Section 6, Remark 2 observes class II squares and tests class I nonsquares at five parameters, leaving the simultaneous square lift open. Theorem 3 pulls back along the rational conic $Y^2=x^2-x+1$, with $x=(t^2-1)/(2t-1)$, making all fifteen expressions $1+v_iv_j$ squares in $\mathbb{Q}(\sqrt{5})(t)$ and certifying $\mathrm{RQ}=0$. This yields infinitely many Diophantine sextuples in $Z_6^{\mathrm{RQ}=0}(\mathbb{Q}(\sqrt{5}))$. Proposition 4 gives the signed-permutation Galois-descent criterion, and Proposition 5 certifies the genus-$21$ Dujella biquadratic covers and the finite-field uniqueness scan in $W_3$.

### Proposition 4 (Signed-Permutation Galois-Descent Criterion for $C_6''$)
Let $\tau \in \operatorname{Gal}(\mathbb{Q}(\sqrt{5})/\mathbb{Q})$ denote conjugation $\sqrt{5} \mapsto -\sqrt{5}$, and let $\iota(x) = 1 - x$ be the rational involution of $\mathbb{P}^1_x$ preserving $x(x-1)$ and $x^2 - x + 1$.
1. Conjugation acts by $f_+^\tau(x) = -f_-(x)$, which is matched on the pair $\{f_+, f_-\}$ by the curve involution $\iota$: $f_\pm(1-x) = -f_\mp(x)$.
2. On the $\iota$-twisted rational points $x = \frac{1}{2} + c\sqrt{5}$ ($c \in \mathbb{Q}$), the pair $(f_+(x), f_-(x))$ descends to $\mathbb{Q}$:
   $$f_\pm\!\left(\frac{1}{2} + c\sqrt{5}\right) = \frac{10c \pm 1}{20c^2 - 1} \in \mathbb{Q}.$$
3. Consider a quadratic descent datum over $K/F$ with $\sqrt{5}\in K\setminus F$ that preserves the signed, colored entry construction. The six labeled functions generate $K(x)$ because
   $$\frac{f_+(x)+f_-(x)}{f_+(x)-f_-(x)}=\sqrt5(2x-1).$$
   Hence any automorphism permuting these functions up to sign induces a Möbius map on the $x$-line. It permutes their pole union $\{0,1,\infty\}$, whose stabilizer is $S_3=\langle\sigma,\iota\rangle$ because three points determine a Möbius map. All elements of this stabilizer are defined over $F$, so the quadratic cocycle condition makes its induced map on $x$ square to the identity. The possibilities are the identity and the three reflections $\tau_0=\iota$, $\tau_1=\sigma\iota$, and $\tau_2=\sigma^2\iota$. A lift may also act on the two sheets of the conic over $x$, which has no effect on the entries.

   For the reflection $\tau_i$, the combined action is $f_\pm^\tau(\sigma^c(\tau_i(x)))=f_\pm(\sigma^{-c-i}(x))$ because $\iota\sigma\iota=\sigma^{-1}$. The permutation $c\mapsto-c-i$ has exactly one fixed color. On any twisted rational point with distinct finite entries, only the two labels in that color can be $F$-rational. If the induced map is the identity, then $x\in F$. A finite entry can then belong to $F$ only if $\sigma^c(x)=1/2$, since the coefficient of $\sqrt5$ must vanish. This again involves at most one color.

### Dujella Regular-Fifth Extensions and the Staggered 3-Pole Space $W_3$
For any curve $C \subset Z_6^{\mathrm{RQ}=0}$, each of the $\binom{6}{4} = 15$ quadruples $Q \subset \{0, \dots, 5\}$ determines two Dujella regular-quintuple extensions $e_\pm(Q)$, giving $30$ candidate fifth entries. Extending $(v_0, \dots, v_5)$ to a septuple via $e = e_\pm(Q)$ requires the **two** remaining pairwise expressions $1 + e v_r$ and $1 + e v_s$ ($\{r, s\} = \{0, \dots, 5\} \setminus Q$) to be squares simultaneously. Examining each single remaining edge $(Q, \pm, r)$ ($15 \times 2 \times 2 = 60$ single-edge quadratic extensions) already establishes Faltings finiteness via Riemann–Hurwitz: for a smooth projective base curve $\widetilde{C}$ of genus $g(\widetilde{C})$, adjoining $\sqrt{1 + e v_r}$ yields a branched double cover $\widetilde{C}_{Q,\pm,r}$ of genus
$$g(\widetilde{C}_{Q,\pm,r}) = 2 g(\widetilde{C}) - 1 + \frac{b}{2},$$
where $b$ counts geometric points $P$ of the smooth base curve $\widetilde C$ with $\operatorname{ord}_P(1+ev_r)$ odd. Section 5 explains how the verifier recovers these valuations from the Newton polygon of the norm polynomial.

To test whether any rational-function curve outside $C_6''$ shares its three-pole structure over finite fields, define the **staggered 3-pole space $W_3$** over $\mathbb{F}_p$ ($p \ge 7$) to be the set of rational functions
$$g_{c,a,b}(x) = \frac{a\sigma^c(x) + b}{\sigma^c(x)(\sigma^c(x) - 1)} \in \mathbb{F}_p(x), \qquad c \in \{0, 1, 2\},\; a,b \in \mathbb{F}_p,\; b \neq 0,\; a+b \neq 0.$$
For each $c$, this function has simple poles at the two points $\sigma^{-c}(0)$ and $\sigma^{-c}(1)$, two points of $\{0,1,\infty\}$. As $c$ varies, their union is the three-point set. The conditions $b\ne0$ and $a+b\ne0$ preserve the two simple poles. Evaluation uses $x\in\mathbb{F}_p\setminus\{0,1\}$ for which $x^2-x+1$ is a square.
### Proposition 5 (Dujella Extensions of $C_6''$ and Uniqueness in $W_3$)
1. **Dujella Faltings Finiteness:** Among the $30$ Dujella regular-quintuple extensions $e_\pm(Q)$ of the 15 quadruples of $C_6''$ over $\mathbb{Q}(\sqrt{5})(t)$, $6$ branches are identically zero ($e \equiv 0$, corresponding to the $6$ regular quadruples). For each of the $24$ nonzero branches, adjoining the square roots of the two remaining edges $1 + e v_r$ and $1 + e v_s$ yields a geometrically connected $(\mathbb{Z}/2\mathbb{Z})^2$-cover of $\mathbb{P}^1_t$ of genus $21$, giving **24 covers of exact genus 21**. By Faltings's theorem, only finitely many points of $C_6''(\mathbb{Q}(\sqrt{5}))$ extend to a septuple via a Dujella regular quintuple.
2. **Staggered 3-Pole Space $W_3$:** Exhaustive clique search in $W_3$ over $\mathbb{F}_p$ ($p \in \{7, 11, 13, 17, 19\}$) yields:
   - $p = 7$ ($108$ vertices) and $p = 17$ ($768$ vertices): $0$ complete sextuples and $0$ 14-square configurations;
   - $p = 11$ ($300$ vertices) and $p = 19$ ($972$ vertices): exactly $2$ complete sextuples each, precisely the two $\operatorname{Gal}(\mathbb{Q}(\sqrt{5})/\mathbb{Q})$-conjugates of $C_6''$;
   - $p = 13$ ($432$ vertices): $0$ complete sextuples and $6$ 14-square configurations forming a single $S_3$-orbit.
   The verifier exhaustively tests the 14-square condition at each of $p=7,13,17$; the hit lists at $7$ and $17$ are empty after a full search, while the six hits at $13$ form one $S_3$-orbit. On the residue chart of the $p=13$ orbit, the ratio polynomial $2k^2-k-2$ and the closing-edge discriminant remainder $\frac{47529}{8192}k+\frac{19173}{4096}$ have resultant $\frac{117}{32}\ne0$, ruling out a characteristic-zero lift. For the lifting obstruction take a place of residue field $\mathbb F_p$, with $a,b$ integral at that place and $b,a+b$ units for every entry. Require the three marked points and their cyclic action to reduce to the displayed $\{0,1,\infty\}$ and $\sigma$, and all six reduced functions to be pairwise distinct. The conic $Y^2=x^2-x+1$ has smooth reduction at these primes. Each square identity on its function field specializes to a square identity there because its integral left-hand side has nonnegative valuation, so any square root has nonnegative valuation as well. The exclusions at $p=7,13,17$ apply under these hypotheses. The separate 8-dimensional Riemann--Roch scans are only at $p=13$ for $C_6$ and $p=23$ for $C_6'$, using both split embeddings of $\sqrt3$ in each case.

---

## 4. The Palindromic $R_4 \ge 2$ Biquadratic-Cover Family and Three Elliptic Curves ($C_6'$, $C_6$, $C_6'''$)

### The 3-Parameter Palindromic Biquadratic-Cover Ansatz
Let $(r, a, b)$ be parameters with $R = r^2$ and $k = R - 1$, subject to the nondegeneracy conditions $R(R - 1)(a - b) \neq 0$. Define the auxiliary polynomials
$$A = 4abR - (a + b - 2)^2, \qquad D = 4R + (R - 1)A, \qquad m = 2aR - a - b + 2, \qquad n = 2bR - a - b + 2,$$
and assume $A D m n \neq 0$. Over a field $K$ containing $r = \sqrt{R}$ and $\sqrt{D}$, on the affine line with coordinate $H$, set
$$M(H) = 1 + \frac{a(H^2 + k)}{2}, \qquad N(H) = \frac{(A - 4Ra)(H^2 + k) + 8R(1 + ka)}{4r\sqrt{D}},$$
and define the degree-$4$ cover of the $H$-line by $U^2=q_1(H)$, $V^2=q_2(H)$, where
$$q_1(H) = \frac{M(H) + N(H)}{2}, \qquad q_2(H) = \frac{M(H) - N(H)}{2}.$$
With $S = H + \frac{k}{H}$ and $W = \frac{4UV}{H}$, the six entries of the palindromic sextuple are
$$v_0 = H, \quad v_1 = \frac{b S - (n/m) W}{2}, \quad v_2 = \frac{b S + (n/m) W}{2}, \quad v_3 = \frac{a S - W}{2}, \quad v_4 = \frac{a S + W}{2}, \quad v_5 = \frac{k}{H}.$$

**Universal Outer-Edge and $R_4=2$ Identities.** For $(c,\mu_c)\in\{(a,m),(b,n)\}$ and $z\in\{v_0^2,v_5^2\}$, the polynomial identity $16RD(1+c(z+k)/2)^2-\mu_c^2(A(z+k)^2+16Rz)=((A-4Rc)(z+k)+8R(1+kc))^2$ holds in $\mathbb{Q}[R,a,b,z]$. Consequently, $q_1q_2=\frac{m^2(A(H^2+k)^2+16RH^2)}{64RD}$. The outer pair norms are squares, and the verifier tests all eight outer edges for squareness on every surviving model. Together with the outer-edge conditions, the prescribed regular quadruples follow from the cross-difference roots $((2-a-b)S\pm(m-n)(W/m))/(4r)$. We impose that $q_1,q_2$ each have degree two and that $q_1q_2$ has four distinct roots. The map $(H,U,V)\mapsto H$ has degree $4$ and is branched at those four roots, with two points of index $2$ over each. Thus the source has genus $1$. Quotienting by $(H,U,V)\mapsto(H,-U,-V)$ gives the unramified degree-$2$ map to the elliptic model $w^2=q_1(H)q_2(H)$ with $w=UV$. For $C_6'$ this quotient is $E_{\mathrm{quot}}'$ in Theorem 7. To check the coordinate exchange involving $(-H,V,U)$, regard it as a map to the presentation with $q_1,q_2$ exchanged. Since the quadratics are even, it is an isomorphism between the two presentations. Finally, $D_{\infty,0}=\sum_{P\mid0}P+\sum_{P\mid\infty}P$ has degree $8$, with basis $\{1/H,1,H,U/H,U,V/H,V,UV/H\}$ for its 8-dimensional Riemann--Roch space. All six entries lie in this space.

**Square-Class Lemma.** If $L$ has characteristic different from $2$ and $L(U,V)/L$ is biquadratic with $U^2=q_1$ and $V^2=q_2$, the classes in $L^\times/L^{\times2}$ that become squares upstairs are exactly $\{1,q_1,q_2,q_1q_2\}$. For a nonzero square $g^2\in L$, each of the two generators of the Galois group sends $g$ to $g$ or $-g$. Their simultaneous eigenspaces in the basis $1,U,V,UV$ are the four one-dimensional $L$-spaces generated by these basis elements, which proves the claim.

### Theorem 6 (Complete Characteristic-$0$ Classification of the Palindromic $R_4 \ge 2$ Family)

Work over $\overline{\mathbb Q}$ for the square tests giving necessary parameter equations, and write $Z=S^2=(H+k/H)^2$. For the same-pair edge $1+v_3v_4$,
$$1+v_3v_4=\frac{PZ+16RQ}{16RD},\qquad P=(A-4Ra)^2,\quad Q=D-m^2.$$
Apply the lemma with $L=K(H)$. The scalar denominator and the factor $H^2$ used to clear poles do not affect geometric square classes. If $P\ne0$, the resulting numerator $P(H^2+k)^2+16RQH^2$ is a quadratic in $H^2$ with nonzero constant term. If it has two distinct roots in $H^2$, it has four simple roots in $H$. Its square class can then match only $q_1q_2$, which forces $P=AQ$. If it has a double root in $H^2$, the discriminant $64RQ(kP+4RQ)$ vanishes. If $P=0$, the edge is constant. Substitution gives the four equations corresponding to $W^2$, $S^2$, $(H-k/H)^2$, and the constant class:
$$B(R,a,b)=\bigl(4Ra^2-A,\ 4Ra-3a-b+4,\ A-8Ra+4R,\ A-4Ra\bigr).$$
The analogous test for $1+v_1v_2$ uses $B(R,b,a)$.

In the quadratic subfield $K(H,UV)$, the mixed edge $1+v_1v_3$ has the form
$$\frac{16RD+4RDabZ+mn(AZ+16R)}{16RD}-\frac{(an+bm)S(W/m)}{4}.$$
If it is square on the biquadratic cover, the lemma applied to the remaining quadratic step shows that its norm to $K(H)$ is square. After multiplication by $(16RD)^2$, this is the polynomial
$$F(Z)=\bigl(16RD+4RDabZ+mn(AZ+16R)\bigr)^2-4RD(an+bm)^2 Z(AZ+16R).$$
A square in $K[Z]$ gives a square after substitution into $K(H)$. The map $H\mapsto Z$ has critical values $0,4k,\infty$, all of index $2$, since $Z=S^2$, $Z-4k=(H-k/H)^2$, and $Z$ has double poles at $0$ and $\infty$ on the $H$-line. Thus the converse fails: a simple root of the norm at a critical value can pull back with even multiplicity. Homogenizing $F$ as a quadratic also accounts for a root at infinity when its leading coefficient vanishes. A nonzero quadratic either has a repeated projective root or has two simple roots, both of which must be critical for the pullback to be square.

The discriminant of $F$ is $-8192R^3D^2mn((a+b-2)^2-2Rab)(an+bm)^2$. Its constant and leading coefficients are $(16R(D+mn))^2$ and $((A-4Ra)(A-4Rb))^2$. Under the nondegeneracy assumptions, the resulting five collision modes are

| Mode | Equations |
| :--- | :--- |
| Repeated root from the discriminant factor | $(a+b-2)^2-2Rab=0$ |
| Vanishing mixed coefficient | $an+bm=0$ |
| Roots at $0$ and $4k$ | $D+mn=0$, $F(4k)/(16D^2)=0$ |
| Roots at $0$ and $\infty$ | $D+mn=0$, and $A-4Ra=0$ or $A-4Rb=0$ |
| Roots at $4k$ and $\infty$ | $F(4k)/(16D^2)=0$, and $A-4Ra=0$ or $A-4Rb=0$ |

The verifier treats each of the last two rows as a union of two systems. In each branch pair it saturates by $R(R-1)(a-b)ADmn$. Introducing $u f-1=0$ for each factor $f$ and eliminating $u$ implements the same saturation as inverting the product. This restricts the computation to the nondegenerate locus. The finite elimination fibers are checked for smoothness, all edge squares, distinct nonzero entries, and exclusion of regular quintuples.

**Exchange of the two vertex pairs.** Write $q'_1,q'_2$ for the quadratics after $a\leftrightarrow b$. The product identity gives $q'_1q'_2=(n/m)^2q_1q_2$. As polynomials in $H^2$, each quadratic is linear and the roots are distinct. Matching the roots gives $(q'_1,q'_2)=(\alpha^2 q_1,\beta^2 q_2)$ up to coordinate exchange. Choose the signs of the geometric constants so that $\alpha\beta=n/m$. Substituting $U'=\alpha U$, $V'=\beta V$ then relabels the entries as $(v_0,v_3,v_4,v_1,v_2,v_5)$. For a sextuple over $K(H,U,V)$ the scales can be taken in $K$. In fact, if $s^2=1+Hv_2$ then $(N_b/s)^2=1+Hv_1$, where $N_b$ is the outer norm root with $a$ replaced by $b$. Their half-sum and half-difference square to $q'_1,q'_2$ in some order. The lemma implies that each proportionality constant is a square in $K$, since a constant cannot match a nontrivial class supported at the four distinct branch points.

In particular, take $r=\frac12+\sqrt3$, $R=\frac{13}{4}+\sqrt3$, $a=4-2\sqrt3$, and $b=2-\sqrt3$. Exchanging these $a,b$ gives $q'_1=\frac34q_1$, $q'_2=((1+\sqrt3)/4)^2q_2$, so $U'=\frac{\sqrt3}{2}U$ and $V'=\frac{1+\sqrt3}{4}V$. The verifier checks both ordered presentations and their vertex relabeling. The involution $H\mapsto-H$ with $U,V$ fixed gives simultaneous negation of the entries. With fixed $\sqrt D$, changing $r\mapsto-r$ interchanges the two quadratics and hence is absorbed by exchanging $U,V$.

We classify up to Galois conjugation, the sign of $r$, and the vertex relabeling above. This permits $i\le j$ in the paired branch equations $B_i(R,a,b)=B_j(R,b,a)=0$. The ten unordered branch pairs and seven systems in the table give 13 candidates after saturation. Of these, 10 fail an admissibility or edge-square check. The output records zero rational parameter orbits and the following three surviving orbits.

- **Exactly three** nondegenerate characteristic-$0$ Galois orbits survive, all smooth of genus $1$ and lying in $Z_6^{\mathrm{RQ}=0}$:
  1. **$C_6' / \mathbb{Q}(\sqrt{3})$** ($R^2 - \frac{13}{2}R + \frac{121}{16} = 0$, $a = \frac{21}{4} - R$, $b = \frac{21}{2} - 2R$; $r^2 \pm r - \frac{11}{4} = 0$);
  2. **$C_6 / \mathbb{Q}(\sqrt{3})$** ($R^2 - \frac{1}{2}R + \frac{1}{64} = 0$, $a = \frac{16}{11}R + \frac{6}{11}$, $b = \frac{32}{11}R + \frac{12}{11}$; $r^2 \pm \frac{1}{2}r - \frac{1}{8} = 0$);
  3. **$C_6''' / K_4$** ($R^4 - \frac{73}{50}R^3 + \frac{61}{80}R^2 - \frac{29}{200}R + \frac{1}{400} = 0$, $a = -75R^3 + \frac{407}{6}R^2 - \frac{625}{48}R + \frac{65}{48}$, $b = \frac{175}{3}R^3 - \frac{161}{6}R^2 + \frac{47}{48}R + \frac{11}{16}$; $20r^4 \mp 12r^3 - 11r^2 \pm 6r + 1 = 0$).

### Theorem 7 (Explicit Equations and Arithmetic of $C_6' / \mathbb{Q}(\sqrt{3})$)
1. **Curve Model and Entry Map:** The Orbit I parameter presentation corresponding to the displayed $C_6'$ model is $r=-\frac12+\sqrt3$, $R=r^2=\frac{13}{4}-\sqrt3$, $a=\frac{21}{4}-R=2+\sqrt3$, and $b=\frac{21}{2}-2R=4+2\sqrt3$. It satisfies $r^2+r-\frac{11}{4}=0$. With $s=\sqrt3$, the substitution $(H_{\rm cl},U_{\rm cl},V_{\rm cl})=(3H,3(3+s)U/4,3(1+3s)V/52)$ pulls the classified equations and all six classified entries back to the displayed ones. The displayed representative is the smooth genus-$1$ cover $U^2=q_1(H)$, $V^2=q_2(H)$ defined by
   $$q_1(H) = \left(\frac{10 + 4\sqrt{3}}{13}\right)H^2 + \frac{71 - 34\sqrt{3}}{78}, \qquad q_2(H) = (10 - 4\sqrt{3})H^2 + \frac{5 - 2\sqrt{3}}{18},$$
   with explicit sextuple entry map
   $$v_0 = 3H, \qquad v_{1,2} = \frac{468(2+\sqrt{3})H^2 + 13(6+\sqrt{3}) \mp 36(11+7\sqrt{3})UV}{156H},$$
   $$v_{3,4} = \frac{468(2+\sqrt{3})H^2 + 13(6+\sqrt{3}) \mp 18(6+5\sqrt{3})UV}{312H}, \qquad v_5 = \frac{9 - 4\sqrt{3}}{12H},$$
   having $R_4 = 2$ (regular quadruples $\{0,1,4,5\}$ and $\{0,2,3,5\}$) and $\mathrm{RQ} = 0$.
2. **Biquadratic Model, Jacobian, and Degree-$2$ Elliptic Quotient:** The coordinate change $U=\frac{t+c_0/t}{2(5-2\sqrt3)}$, $V=\frac{t-c_0/t}{2}$, and $H=Y/t$, with $c_0=\frac{536-308\sqrt3}{9}$, gives the plane quartic model
   $$C_6': \quad Y^2 = A t^4 + B t^2 + C, \qquad A = \frac{5 + 2\sqrt{3}}{104},\; B = -\frac{65}{36} + \sqrt{3},\; C = \frac{8446 - 4876\sqrt{3}}{81}.$$
   Its Jacobian $E_J'/\mathbb{Q}(\sqrt3)$ has $j$-invariant $\frac{182809905244012-105488245190112\sqrt3}{22268961}$ (minimal polynomial $200420649X^2-3290578294392216X+14610763345166963728$ over $\mathbb{Q}$). The inverse map on $t\ne0$ is $t=(5-2\sqrt3)U+V$, $Y=tH$. The quotient by $(t,Y)\mapsto(-t,-Y)$ is $\phi:(t,Y)\mapsto(x,y)=(At^2,AtY)$, with target
   $$E_{\mathrm{quot}}': \quad y^2 = x^3 + \left(-\frac{65}{36} + \sqrt{3}\right)x^2 + \left(\frac{499}{324} - \frac{8\sqrt{3}}{9}\right)x,$$
   which has $j$-invariant $\frac{107803561456 + 33237977856\sqrt{3}}{10367643}$ (minimal polynomial $31102929 X^2 - 646821368736 X + 2403820717996288$ over $\mathbb{Q}$).
3. **Infinite Order on $E_{\mathrm{quot}}'$ and Infinitely Many Points on $C_6'(\mathbb{Q}(\sqrt3))$:** The point $\mathrm{Pt}_1=(4-10\sqrt3/3,(7-8\sqrt3)/9)$ maps to $P_1=(5/6-\sqrt3/3,2/9-7\sqrt3/108)$. Reduction at the split primes above $11$ and $23$ gives orders $8$ and $12$, proving infinite order. Choose $\mathrm{Pt}_1$ as origin on the quartic. Its entry $v_1$ vanishes, so this origin lies outside $U$. Translating $\phi$ by $-P_1$ gives a degree-$2$ isogeny $\psi$, and the image of $\phi$ is the coset $P_1+G$, where $G=\psi(C_6'(\mathbb{Q}(\sqrt3)))$. Since the dual isogeny satisfies $\psi\widehat\psi=[2]$, $2P_1\in G$, so every odd multiple $(2n+1)P_1=P_1+n(2P_1)$ remains in this coset. Its $x$-coordinate has $x/A=t^2$ and lifts via $(t,Y)=(\sqrt{x/A},y/(At))$. The inverse quartic-to-cover map then gives the points and sextuples certified for $3P_1$, $5P_1$, and $7P_1$.
4. **Extension Obstructions:** Among the $60$ single-edge Dujella extensions $(Q, \pm, r)$ on $C_6'$, $4$ correspond to $e \equiv 0$ and the $56$ nonzero branches define geometrically connected double covers of exact genera **9 (16 covers), 13 (32 covers), and 17 (8 covers)**. For $Q=\{0,1,2,5\}$, the four cleared edges for the two signs and remaining entries $3$ and $4$ have a common factor of multiplicity two given, respectively by sign, by
   $$g_-(H)=H^2-\frac{25}{12}+\frac{97\sqrt{3}}{81},\qquad g_+(H)=H^2-\frac{9}{44}-\frac{\sqrt{3}}{11}.$$
   After division by $g_\pm(H)^2$, the residual edge is a unit at all eight unramified points above $g_\pm(H)=0$. The cleared valuation is $2$ at each of these points, and the full branch degree is $b=16$, giving genus $9$ on each of the four branches. Moreover, `rr_scan()` exhausts the 8-dimensional space $L(D_{\infty,0})$ at $p=23$ under both split embeddings $\sqrt3\equiv7,16\pmod{23}$ and finds **0** seventh-entry extensions. The corresponding scan for $C_6$ is at $p=13$, with $\sqrt3\equiv4,9\pmod{13}$.

### Theorem 8 (Explicit Equations and Arithmetic of $C_6 / \mathbb{Q}(\sqrt{3})$)
1. **Curve Model and Entry Map:** With $s=\sqrt3$, take the Orbit II parameters $r=(1+s)/4$, $R=(2+s)/8$, $a=(10+2s)/11$, and $b=2a$. The substitution $(H_{\rm cl},U_{\rm cl},V_{\rm cl})=(2/H,(36+28s)V/(11H),4(s-1)U/(3H))$ pulls back its cover equations and sends the classified entry labels to $(0,3,4,1,2,5)$. The curve $C_6$ over $K = \mathbb{Q}(\sqrt{3})$ is the smooth genus-$1$ biquadratic cover $U^2 = q_1(H)$, $V^2 = q_2(H)$ where
   $$q_1(H) = \left(\frac{477 - 63\sqrt{3}}{11264}\right)H^2 + \frac{117 + 63\sqrt{3}}{352}, \qquad q_2(H) = \left(\frac{159 - 21\sqrt{3}}{11264}\right)H^2 + \frac{127 - 67\sqrt{3}}{352},$$
   with explicit sextuple entry map
   $$v_0 = \frac{2}{H}, \qquad v_{1,2} = \frac{(-108 - 4\sqrt{3})H^2 + 640 + 128\sqrt{3} \pm (-3 - 27\sqrt{3})\frac{22528\,UV}{3\sqrt{3}(53 - 7\sqrt{3})}}{704H},$$
   $$v_{3,4} = \frac{(-108 - 4\sqrt{3})H^2 + 640 + 128\sqrt{3} \pm (27 + \sqrt{3})\frac{22528\,UV}{3\sqrt{3}(53 - 7\sqrt{3})}}{352H}, \qquad v_5 = \frac{(-6 + \sqrt{3})H}{16},$$
   having $R_4 = 3$ (regular quadruples $\{0,1,4,5\}, \{0,2,3,5\}, \{0,3,4,5\}$) and $\mathrm{RQ} = 0$. Its Jacobian $E_J / \mathbb{Q}(\sqrt{3})$ has $j$-invariant $\frac{143604708532 - 82062022000\sqrt{3}}{131769}$ (minimal polynomial $143496441 X^2 - 312771055182696 X + 3469305358472905744$).
2. **Local Obstruction over $\mathbb{Q}(\sqrt{3})$:** Setting $U = \frac{u_0(1 - 3t^2) - 2(u_0 - 3t v_0)}{1 - 3t^2}$ and $V = \frac{v_0(1 - 3t^2) - 2t(u_0 - 3t v_0)}{1 - 3t^2}$ with $(u_0, v_0) = (-3/4, (\sqrt{3}-2)/4)$ yields the quartic model
   $$Y^2 = \left(\frac{4320 - 4032\sqrt{3}}{121}\right)t^4 + \left(\frac{-32640 + 14976\sqrt{3}}{121}\right)t^3 + (448 - 128\sqrt{3})t^2 + \left(\frac{-10880 + 4992\sqrt{3}}{121}\right)t + \frac{480 - 448\sqrt{3}}{121}.$$
   Over the completion at the split prime $\mathfrak{p}_{11}$ above $11$ with $\sqrt{3} \equiv 11401 \pmod{11^4}$, exhaustive residue verification across all $14{,}641$ inputs in the $t$-chart and all $1{,}331$ inputs in the reciprocal $1/t$-chart shows **0** square residues modulo $11^4$. Hence $C_6(\mathbb{Q}(\sqrt{3})) = \emptyset$.
3. **Infinite Family over $L = \mathbb{Q}(\sqrt{2}, \sqrt{3})$:** Over $L = \mathbb{Q}(\sqrt{2}, \sqrt{3})$, the point $(t, Y) = (1, 8\sqrt{2})$ puts $C_6$ in Weierstrass form $E_J/L$ with rational point $P = \left(\frac{91136 - 14848\sqrt{3}}{121},\; \frac{2777088\sqrt{2} + 778240\sqrt{6}}{1331}\right) \in E_J(L)$. The origin $(t,Y)=(1,8\sqrt{2})$ lies outside $U$ because $v_0=v_2$ there. Good reduction at split primes above $p = 23$ ($\#E_J(\mathbb{F}_{23}) = 24$, $\operatorname{ord}(P) = 4$) and $p = 47$ ($\#E_J(\mathbb{F}_{47}) = 48$, $\operatorname{ord}(P) = 8$) together with exact arithmetic for $2 \le k \le 8$ proves $P$ has infinite order (yielding infinitely many `RQ = 0` sextuples over $L$; certified explicitly at $2P$, $3P$, $4P$ in `results_summary.json`, e.g., $2P$ at $t = \frac{65 - 2\sqrt{3}}{383}$).
4. **Extension Obstructions:** Among the $60$ single-edge Dujella extensions on $C_6$, $6$ correspond to $e \equiv 0$ and the $54$ nonzero branches have exact genera **9 (12 covers), 13 (32 covers), and 17 (10 covers)**. Exhaustive 8-dimensional Riemann–Roch scans in $L(D_{\infty,0})$ at $p = 13$ (both split embeddings $\sqrt{3} \equiv 4, 9 \pmod{13}$) find **0** seventh-entry extensions.

### Theorem 9 (Explicit Equations and Invariants of the $S_4$-Quartic Curve $C_6''' / K_4$)
Let $K_4 = \mathbb{Q}[r]/(20r^4 - 12r^3 - 11r^2 + 6r + 1)$ and $R = r^2$. Its defining polynomial is irreducible over $\mathbb{Q}$ with discriminant $-3506176 = -2^{15}\cdot 107$ (hence signature $(r_1, r_2) = (2, 1)$) and irreducible cubic resolvent $z^3 + \frac{11}{20}z^2 - \frac{19}{50}z - \frac{109}{500}$, proving $\operatorname{Gal}(\widetilde{K}_4/\mathbb{Q}) \cong S_4$. Setting
$$a = -75R^3 + \frac{407}{6}R^2 - \frac{625}{48}R + \frac{65}{48}, \qquad b = \frac{175}{3}R^3 - \frac{161}{6}R^2 + \frac{47}{48}R + \frac{11}{16},$$
we have $\sqrt{D} = 10r^3 - r^2 - 6r - 1 \in K_4$, and the identity change $(H_{\rm cl},U_{\rm cl},V_{\rm cl})=(H,U,V)$ gives the displayed cover and entry map. The curve $C_6''' / K_4$ is the smooth geometrically connected genus-$1$ biquadratic cover $U^2 = q_1(H)$, $V^2 = q_2(H)$ defined explicitly over $K_4$ by
$$q_1(H) = \left(-\frac{5}{2}r^3 + \frac{3}{2}r^2 + \frac{21}{8}r + \frac{3}{8}\right)H^2 + \left(\frac{15}{4}r^3 - \frac{3}{8}r^2 - 2r + \frac{1}{8}\right),$$
$$q_2(H) = \left(\frac{5}{4}r^3 + \frac{1}{2}r^2 - \frac{23}{16}r + \frac{5}{16}\right)H^2 + \left(-\frac{5}{4}r^3 + \frac{1}{8}r^2 + \frac{1}{2}r + \frac{1}{8}\right),$$
with explicit sextuple entry map in $K_4(H, U, V)$:
$$v_0 = H, \qquad v_{1,2} = \frac{\left(\frac{35}{2}r^3 + 2r^2 - \frac{77}{8}r - \frac{5}{8}\right)H^2 + \left(-10r^3 - r^2 + 5r\right) \mp (4 - 16r^2)UV}{2H},$$
$$v_{3,4} = \frac{\left(-\frac{5}{2}r^3 + 4r^2 + \frac{19}{8}r + \frac{11}{8}\right)H^2 + \left(5r^3 - \frac{1}{2}r^2 - 3r - \frac{3}{2}\right) \mp 4UV}{2H}, \qquad v_5 = \frac{r^2 - 1}{H}.$$
Over $K_4(H, U, V)$, all $15/15$ pairwise expressions $1 + v_i v_j$ are squares of explicit elements, $R_4 = 3$ (regular quadruples $\{0,1,4,5\}, \{0,2,3,5\}, \{0,3,4,5\}$), and $\mathrm{RQ} = 0$. Its Jacobian $j$-invariant
$$j(C_6''') = 2864960 r^3 - 2099632 r^2 - 1293760 r + 1031296$$
has irreducible degree-$4$ minimal polynomial $25 X^4 - 29003576 X^3 - 67363103472 X^2 + 1771877504658944 X + 8067967579594657792$ over $\mathbb{Q}$, proving that $C_6'''$ is geometrically non-isomorphic to $C_6$, $C_6'$, and $C_6''$.

---

## 5. Verification and Reproducibility

For each nonzero Dujella extension $e$, the verifier clears the denominators in each character function by a square. From a common polynomial factor of multiplicity $n$ in the cleared coefficients it removes only $g^{2\lfloor n/2\rfloor}$. It then forms the norm polynomial of $X-f$, where $f$ is the resulting edge or character function. The norm is computed down to the $H$-line, or to the $x$-line for $C_6''$. If $f$ lies in a quadratic subfield, the calculation uses that smaller norm and tracks the remaining multiplicity.

For both base-cover degrees, the verifier checks that the radicands are coprime squarefree polynomials of even degree, with the second radicand equal to $1$ for the degree-two cover. Thus infinity is unramified and each root of the squarefree product $q_1q_2$ has ramification index $2$ above it. At each zero or pole a lower Newton polygon segment of slope $\lambda$ and horizontal length $\ell$ gives $\ell$ conjugate values of valuation $-\lambda$. The normalized valuation is $-e_P\lambda$ at a point of index $e_P$. Counting the odd normalized valuations and dividing out their sheet multiplicities gives the branch degree $b$. The verifier includes infinity using negative coefficient degrees. It repeats the Newton polygon calculation on the unreduced cleared edge for every branch, including all three characters for each biquadratic extension. It checks agreement in total branch degree, at infinity, and in the odd-sheet counts over each removed factor.

On the four $C_6'$ branches in Theorem 7, each $g_\pm$ is squarefree and coprime to $q_1q_2$. The verifier computes the norm of the residual edge modulo $g_\pm$ and checks that it is coprime to $g_\pm$. This proves valuation $2$ for the cleared edge at each of the eight points. For $C_6'$ and $C_6$, the single-edge double covers have genus $2g-1+b/2$, with values $9,13,17$. For $C_6''$, a separate calculation works directly over $\mathbb{Q}(\sqrt{5})(t)$. It sums the degrees of factors of odd multiplicity in the reduced numerator and denominator and includes degree parity at infinity for $1+ev_r$, $1+ev_s$, and their product. It agrees character by character with the norm computation. The three branch counts $b_1,b_2,b_3$ give genus $-3+(b_1+b_2+b_3)/2=21$ for each of the $24$ nonzero biquadratic covers. These counts apply to the specified Dujella extension routes.

The accompanying supplement (`supplement.zip`) contains the standalone pure-Python/SymPy verifier `verify_all.py` (zero external CAS dependencies, zero unbundled local files) and its deterministic certificate `results_summary.json`. With the desired Python environment on the shell path, running
```bash
python="$(command -v python3)"
env -i PATH="$(dirname "$python"):/usr/bin:/bin" OMP_NUM_THREADS=1 "$python" -I verify_all.py
```
in a clean isolated directory outside the workspace executes all symbolic edge identities, regularity checks, descent proofs, infinite-order verifications, local obstruction scans, Dujella Kani–Rosen genus calculations, Riemann–Roch scans, $W_3$ finite-field scans, and palindromic Gröbner eliminations on one CPU thread in 60.03 s and 59.00 s of wall time in two isolated archive replays. Both runs used Python 3.12.3 and SymPy 1.14.0 with FLINT ground types and reproduced the packaged `results_summary.json` byte-for-byte.

---

## References

1. `diophantine_septuple_200` v1, *Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples*, rStation (Sections 3 and Appendix A: $C_{3748}/\mathbb{Q}(t)$).
2. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2017), no. 2, 490–508.
3. A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, *Acta Mathematica Spalatensia* **1** (2020), 19–27 (`arXiv:1904.00348`).
4. `diophantine_septuple_151` v2, *Kodaira dimension of the varieties of rational Diophantine $m$-tuples*, rStation.
5. `diophantine_septuple_221` v1, *Explicit Positive-Rank Elliptic Curves of Completely Irregular Diophantine Quintuples in $Z_5 \setminus R_5$*, rStation.
6. A. Dujella, *On Mordell–Weil groups of elliptic curves induced by Diophantine triples*, Glasnik Matematički **42** (2007), 3–18; and *Regular Diophantine quintuples*, J. Number Theory **129** (2009), 590–599.
7. `diophantine_septuple_223` v1, *An Explicit Properly Elliptic Surface over $\mathbb{Q}$ in the Non-Regular Diophantine Sextuple Locus $Z_6^{\mathrm{RQ}=0}$*, rStation.
8. S. Kamienny, *Torsion points on elliptic curves and $q$-coefficients of modular forms*, Invent. Math. **109** (1992), 221–229; M. A. Kenku and F. Momose, *Torsion points on elliptic curves defined over quadratic fields*, Nagoya Math. J. **109** (1988), 125–149.
9. `diophantine_septuple_164` v2, *Regular quadruples in rational Diophantine sextuples and septuples*, rStation, especially Section 2.
10. `diophantine_septuple_172` v1, *A closure law for regular quadruples through a fixed pair, and four more six-quadruple arrangements without rational Diophantine septuples*, rStation, Section 2.
11. `diophantine_septuple_49` v3, *The $C_6+K_1$ window system for rational Diophantine septuples: a certified porism and an exact boundary*, rStation, Section 6, Theorem B.
