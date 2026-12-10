# Finite-Order Adelic Stabilizer Triviality via Unitary Kronecker Rigidity and Pro-$g$ Cyclotomic Bounds

## 1. Introduction and Main Theorem

In the degree-seven integral period-map reduction of the Riemann Hypothesis [1, 2, 4], the global compatibility supply requires a family-uniform stabilizer triviality theorem for rational division-row lattices attached to definite unitary groups over CM fields. Unlike the two-prime Iwahori congruence mechanism used in base-level valuation closures (which eliminates torsion by intersecting congruence subgroups at two distinct primes $g_0 \neq g_1$), the single-prime mechanism established here achieves triviality from a **single** large prime $g$ satisfying the Minkowski-type cyclotomic bound $2 f k < g - 1$ (where $[E : \mathbb{Q}] = 2 f$), provided the local component of the compact subgroup $U$ at a place $v \mid g$ lies in a compact totally disconnected pro-$g$ subgroup $U_w$.

This paper gives a complete, self-contained natural-language proof of the full five-stage chain corresponding to the finite-order adelic stabilizer lemma in [4]:

**Main Theorem (Single-Prime Pro-$g$ Stabilizer Triviality).** *Let $E/F$ be a CM extension of number fields with $F$ totally real and $[E:\mathbb{Q}] = 2f$, let $\sigma \in \mathrm{Aut}_F(E)$ be complex conjugation, and let $J \in M_k(E)$ be a $\sigma$-Hermitian definite matrix. Let $g$ be a rational prime satisfying*
$$2 f k < g - 1,$$
*and let $v$ be a finite place of $F$ dividing $g$. Suppose $U \le U_J(\mathbb{A}_F^f)$ is a compact subgroup (in particular, any compact open subgroup) whose projection at $v$ lies in a compact totally disconnected pro-$g$ subgroup $U_w \le \mathrm{GL}_k(E \otimes_F F_v)$ (meaning every open normal subgroup of $U_w$ has index a power of $g$). Then for every $y \in U_J(\mathbb{A}_F^f)$,*
$$U_J(E) \cap y U y^{-1} = \{1\}.$$

Sections 2–6 prove each stage in standard mathematical prose without assuming access to any formalization files; Section 7 documents the accompanying finite exact-rational verification supplement, and exact archival formalization anchors are placed in Appendix A. We claim no unconditional proof of the Riemann Hypothesis: this paper provides a self-contained algebraic number theory proof of the single-prime adelic stabilizer triviality lemma.

---

## 2. Stage 1: Archimedean Conjugation and Positive Definiteness

Let $F$ be a totally real number field (every embedding $F \hookrightarrow \mathbb{C}$ factors through $\mathbb{R}$), $E/F$ a finite field extension, $\sigma \in \mathrm{Aut}_F(E)$, and $J \in M_k(E)$ ($k \ge 1$) a $\sigma$-Hermitian matrix ($\sigma(J_{ji}) = J_{ij}$) that is definite at every real embedding $r : F \hookrightarrow \mathbb{R}$: for each $r$, either for all nonzero $x \in E^k$ there exists $a \in F$ with $h_J(x,x) := \sum_{i,j} \sigma(x_i) J_{ij} x_j = a$ and $r(a) > 0$, or for all nonzero $x \in E^k$ we have $h_J(x,x) = a \in F$ with $r(a) < 0$.

**Lemma 2.1 (Conjugation Characterization by Positive Rational Shifts).** *Let $w, z \in \mathbb{C}$. Suppose that for every $q \in \mathbb{Q}$ with $z + q \neq 0$, the product $(w + q)(z + q)$ is a strictly positive real number. Then $w = \overline{z}$.*

*Proof.* For each $q \in \mathbb{Q}$ with $z + q \neq 0$, writing $(w+q)(z+q) = c > 0$ gives
$$(\mathrm{Re}\,w + q)\,\mathrm{Im}\,z + (\mathrm{Im}\,w)(\mathrm{Re}\,z + q) = 0, \qquad (\mathrm{Re}\,w + q)(\mathrm{Re}\,z + q) - (\mathrm{Im}\,w)(\mathrm{Im}\,z) > 0.$$
- *Case 1: $\mathrm{Im}\,z = 0$.* Choose $q_0 \in \{0, 1\}$ with $\mathrm{Re}\,z + q_0 \neq 0$; the first equation gives $(\mathrm{Im}\,w)(\mathrm{Re}\,z + q_0) = 0$, so $\mathrm{Im}\,w = 0$. If $\mathrm{Re}\,w \neq \mathrm{Re}\,z$, pick $q \in \mathbb{Q}$ strictly between $-\mathrm{Re}\,w$ and $-\mathrm{Re}\,z$; then $(\mathrm{Re}\,w + q)(\mathrm{Re}\,z + q) < 0$, contradicting the second inequality. Hence $w = z = \overline{z}$.
- *Case 2: $\mathrm{Im}\,z \neq 0$.* Then $z + q \neq 0$ for all $q \in \mathbb{Q}$. Subtracting the first equation at $q = 0$ from $q = 1$ yields $\mathrm{Im}\,z + \mathrm{Im}\,w = 0$, i.e., $\mathrm{Im}\,w = -\mathrm{Im}\,z$. Substituting back into $q = 0$ gives $(\mathrm{Im}\,z)(\mathrm{Re}\,w - \mathrm{Re}\,z) = 0$, so $\mathrm{Re}\,w = \mathrm{Re}\,z$. Thus $w = \overline{z}$. $\square$

**Proposition 2.2 (Archimedean Intertwining and Positive Definiteness).** *For every field embedding $\varphi : E \hookrightarrow \mathbb{C}$:*
1. *$\varphi(\sigma(x)) = \overline{\varphi(x)}$ for all $x \in E$.*
2. *Either $\varphi(J)$ or $-\varphi(J)$ is positive definite on $\mathbb{C}^k$.*

*Proof.* Fix $\varphi : E \hookrightarrow \mathbb{C}$. Since $F$ is totally real, $\varphi|_F$ factors through a real embedding $r : F \hookrightarrow \mathbb{R}$.

For (1), fix $x \in E$ and $q \in \mathbb{Q}$ with $\varphi(x) + q \neq 0$, so $s := x + q \neq 0$ in $E$. Evaluating $h_J$ on the basis vectors $s e_1$ and $e_1$ ($k \ge 1$) yields $h_J(s e_1, s e_1) = \sigma(s) J_{11} s$ and $h_J(e_1, e_1) = J_{11}$. By definiteness at $r$, there exist $a, b \in F$ with $a = \sigma(s) J_{11} s$, $b = J_{11}$, and $r(a) r(b) > 0$. Hence $r(b) \neq 0$, $c := r(a)/r(b) > 0$, and
$$(\varphi(\sigma(x)) + q)(\varphi(x) + q) = \varphi(\sigma(s))\varphi(s) = \frac{r(a)}{r(b)} = c > 0.$$
By Lemma 2.1, $\varphi(\sigma(x)) = \overline{\varphi(x)}$.

For (2), part (1) implies $\varphi(J)$ is Hermitian. Moreover $\det J \neq 0$, because any nonzero $v \in \ker J$ would give $h_J(v, v) = \sum_i \sigma(v_i)(Jv)_i = 0$, contradicting definiteness. Thus $\varphi(J)$ is invertible. Replacing $J$ by $-J$ if $h_J$ is negative definite at $r$, we have $\mathrm{Re}\,(\varphi(x)^* \varphi(J) \varphi(x)) = r(h_J(x,x)) \ge 0$ for all $x \in E^k$. If $\varphi(E) \not\subseteq \mathbb{R}$, pick $t \in E$ with $\mathrm{Im}\,\varphi(t) \neq 0$; then $\mathbb{Q}^k + \mathbb{Q}^k \varphi(t)$ is dense in $\mathbb{C}^k$, so continuity gives $\mathrm{Re}\,(v^* \varphi(J) v) \ge 0$ for all $v \in \mathbb{C}^k$. If $\varphi(E) \subseteq \mathbb{R}$, then $\varphi(J)$ is real symmetric, density of $\mathbb{Q}^k \subseteq \mathbb{R}^k$ gives $a^T \varphi(J) a \ge 0$ for all $a \in \mathbb{R}^k$, and splitting $v = a + ib$ yields $\mathrm{Re}\,(v^* \varphi(J) v) = a^T \varphi(J) a + b^T \varphi(J) b \ge 0$. Being Hermitian, positive semidefinite, and invertible, $\varphi(J)$ is positive definite. $\square$

---

## 3. Stage 2: Compactness and Adelic Denominator Clearing

Write $\mathbb{A}_F^f$ for the finite adeles of $F$ and $\widehat{\mathcal{O}}_F = \prod_v \mathcal{O}_{F_v}$ for the open subring of integral finite adeles.

**Proposition 3.1 (Denominator Clearing on Compact Adelic Subsets).** *Let $C \subseteq E \otimes_F \mathbb{A}_F^f$ be a compact subset (in the $\mathbb{A}_F^f$-module topology). Then there exists an integer $N > 0$ such that for every $e \in E$ with $e \otimes 1 \in C$, the element $N e$ is integral over $\mathbb{Z}$ (i.e., $N e \in \mathcal{O}_E$).*

*Proof.* First consider a compact set $C_F \subseteq \mathbb{A}_F^f$. At any single place $v$ and any $x \in F_v$, choose $b \in \mathcal{O}_F \setminus \{0\}$ with $bx \in \mathcal{O}_{F_v}$; since the ideal norm $m_v := |\mathcal{O}_F / b\mathcal{O}_F| > 0$ lies in $b\mathcal{O}_F$, we have $m_v x \in \mathcal{O}_{F_v}$. For any $a \in \mathbb{A}_F^f$, $a_v \in \mathcal{O}_{F_v}$ for all but finitely many places $v$, so taking $m(a) = \prod_{a_v \notin \mathcal{O}_{F_v}} m_v > 0$ gives $m(a) a \in \widehat{\mathcal{O}}_F$. Since $\widehat{\mathcal{O}}_F$ is open in $\mathbb{A}_F^f$, the sets $\{x \in \mathbb{A}_F^f : m(a) x \in \widehat{\mathcal{O}}_F\}$ form an open cover of $C_F$. By compactness, a finite subcover $a_1, \dots, a_r$ suffices; setting $N_F = \prod_{j=1}^r m(a_j) > 0$, any $f \in F \cap C_F$ satisfies $N_F f \in \mathcal{O}_{F_v}$ at every finite place $v$, hence $N_F f \in \mathcal{O}_F$.

Now fix an $F$-basis $(b_1, \dots, b_d)$ of $E$ and let $\mathrm{coord}_i : E \otimes_F \mathbb{A}_F^f \to \mathbb{A}_F^f$ be the continuous $\mathbb{A}_F^f$-linear coordinate maps. Each image $\mathrm{coord}_i(C) \subseteq \mathbb{A}_F^f$ is compact, so the first step yields $N_i > 0$ clearing denominators of $F \cap \mathrm{coord}_i(C)$ into $\mathcal{O}_F$. Also choose $D_i > 0$ with $D_i b_i \in \mathcal{O}_E$. Setting $N_0 = \prod_i N_i$ and $D_0 = \prod_i D_i$, any $e \in E$ with $e \otimes 1 \in C$ satisfies
$$(N_0 D_0) e = \sum_{i=1}^d \bigl(N_0 \,\mathrm{coord}_i(e)\bigr) (D_0 b_i) \in \mathcal{O}_E. \qquad \square$$

---

## 4. Stage 3: Power-Bounded Integrality of the Characteristic Polynomial

**Proposition 4.1 (Power-Bounded Integrality).** *Let $\gamma \in M_k(E)$ and $N > 0$ be an integer such that $N (\gamma^n)_{ij} \in \mathcal{O}_E$ for all $n \in \mathbb{N}$ and all $i, j$. Then every coefficient of the characteristic polynomial $\chi_\gamma(X) \in E[X]$ is integral over $\mathbb{Z}$.*

*Proof.* Consider the $\mathbb{Z}$-module $L := N^{-1} M_k(\mathcal{O}_E) \subseteq M_k(E)$. Since $\mathcal{O}_E$ is finitely generated over $\mathbb{Z}$, $L$ is a finitely generated (hence Noetherian) $\mathbb{Z}$-module. By hypothesis, $\gamma^n \in L$ for every $n \ge 0$, so the $\mathbb{Z}$-subalgebra $\mathbb{Z}[\gamma] \subseteq L$ is a finitely generated $\mathbb{Z}$-module. Therefore $\gamma$ is integral over $\mathbb{Z}$: there exists a monic polynomial $p \in \mathbb{Z}[X]$ with $p(\gamma) = 0$.

Pass to an algebraic closure $\overline{E}$ of $E$. Every root $\mu \in \overline{E}$ of $\chi_\gamma$ is an eigenvalue of $\gamma$, so $p(\gamma) = 0$ implies $p(\mu) = 0$; hence $\mu$ is integral over $\mathbb{Z}$. Since $\chi_\gamma$ is monic and splits over $\overline{E}$, every coefficient of $\chi_\gamma$ is up to sign an elementary symmetric polynomial in its roots, and is therefore integral over $\mathbb{Z}$. $\square$

---

## 5. Stage 4: Unitary Kronecker Rigidity and Finite Order

**Lemma 5.1 (Positive-Definite Unipotent Triviality).** *Let $H, W \in M_k(\mathbb{C})$ satisfy $H \succ 0$, $W^* H W = H$, and $(W - I)^k = 0$. Then $W = I$.*

*Proof.* We first show that $(W - I)^2 v = 0 \implies (W - I) v = 0$. Set $u = (W - I) v$; then $(W - I) u = 0$, i.e., $W u = u$. Since $W$ preserves the inner product $(x, y)_H := x^* H y$,
$$u^* H (W v) = (W u)^* H (W v) = u^* H v.$$
Hence $u^* H u = u^* H (W v - v) = 0$. Because $H$ is positive definite, $u = 0$. By downward induction on $j$, $(W - I)^{j+1} = 0$ implies $(W - I)^j = 0$, and finally $W - I = 0$. $\square$

**Theorem 5.2 (Unitary Kronecker Theorem and Adelic Finite Order).** *Under the hypotheses of the Main Theorem (before imposing the prime $g$ or $U_w$), every $\gamma \in U_J(E) \cap y U y^{-1}$ has finite order in $\mathrm{GL}_k(E)$.*

*Proof.* If $k = 0$, $\gamma = 1$ immediately. Assume $k \ge 1$. Since $U$ is compact and conjugation $u \mapsto y u y^{-1}$ is continuous on $\mathrm{GL}_k(E \otimes_F \mathbb{A}_F^f)$, the finite union
$$C := \bigcup_{i,j=1}^k \{(y u y^{-1})_{ij} : u \in U\} \subseteq E \otimes_F \mathbb{A}_F^f$$
is compact. For $\gamma = y u y^{-1}$ with $u \in U$, every power satisfies $\gamma^n = y u^n y^{-1}$ with $u^n \in U$, so $(\gamma^n)_{ij} \otimes 1 \in C$ for all $n, i, j$. By Propositions 3.1 and 4.1, $\chi_\gamma \in E[X]$ is monic with $\mathbb{Z}$-integral coefficients.

By Proposition 2.2, for every embedding $\varphi : E \hookrightarrow \mathbb{C}$, either $H_\varphi := \varphi(J)$ or $-\varphi(J)$ is positive definite, and $\varphi(\gamma)^* H_\varphi \varphi(\gamma) = H_\varphi$. For any eigenvalue $\mu \in \mathbb{C}$ of $\varphi(\gamma)$ with eigenvector $v \neq 0$,
$$|\mu|^2 (v^* H_\varphi v) = (\varphi(\gamma) v)^* H_\varphi (\varphi(\gamma) v) = v^* H_\varphi v > 0,$$
so $|\mu| = 1$. Let $q \in E[X]$ be the minimal polynomial of $\mu$ over $E$ (with respect to a fixed embedding $\varphi_0 : E \hookrightarrow \mathbb{C}$). In the number field $L = E[X]/(q)$, the root $\alpha = \overline{X}$ is integral over $\mathbb{Z}$ (since $q \mid \chi_\gamma$ and $\chi_\gamma$ is monic with $\mathbb{Z}$-integral coefficients). For any embedding $\psi : L \hookrightarrow \mathbb{C}$ restricting to $\varphi := \psi|_E : E \hookrightarrow \mathbb{C}$, the divisibility $q \mid \chi_\gamma$ in $E[X]$ implies $\chi_{\varphi(\gamma)}(\psi(\alpha)) = 0$, so $\psi(\alpha)$ is an eigenvalue of $\varphi(\gamma)$ and therefore $|\psi(\alpha)| = 1$. By Kronecker's theorem [3], $\alpha$ is a root of unity, so $\mu^{m_\mu} = 1$ for some integer $m_\mu > 0$.

Taking $M = \prod_{\mu} m_\mu > 0$ over the finite set of roots of $\chi_{\varphi_0(\gamma)}$, every root $\mu$ satisfies $\mu^M = 1$. Hence $\chi_{\varphi_0(\gamma)}(X) \mid (X^M - 1)^k$, and by Cayley–Hamilton $(\varphi_0(\gamma)^M - I)^k = 0$. Since $W = \varphi_0(\gamma)^M$ still preserves $H_{\varphi_0} \succ 0$, Lemma 5.1 gives $\varphi_0(\gamma)^M = I$. By injectivity of $\varphi_0$, $\gamma^M = 1$. $\square$

---

## 6. Stage 5: Pro-$g$ Order Restriction and Cyclotomic Dimension Bound

**Lemma 6.1 (Finite-Order Elements in Pro-$g$ Groups).** *Let $G$ be a compact totally disconnected topological group such that every open normal subgroup $N \trianglelefteq G$ has index a power of a prime $g$. Then every finite-order element $x \in G$ has order a power of $g$.*

*Proof.* Let $d = \mathrm{ord}(x) > 0$. The finite set $Z = \{x^j : 0 < j < d\}$ is closed and does not contain $1$, so $G \setminus Z$ is an open neighborhood of $1$. Since $G$ is profinite, there exists an open normal subgroup $N \trianglelefteq G$ with $N \subseteq G \setminus Z$. By hypothesis $[G : N] = g^m$ for some $m \ge 0$, so $x^{g^m} \in N$. If $d \nmid g^m$, then $r := g^m \bmod d$ satisfies $0 < r < d$ and $x^r = x^{g^m} \in N \cap Z$, a contradiction. Thus $d \mid g^m$, so $d = g^i$ for some $i \le m$. $\square$

**Lemma 6.2 (Cyclotomic Dimension Bound for $g$-Torsion).** *Let $E$ be a number field of degree $[E : \mathbb{Q}] = 2f$, $g$ a rational prime, and $M \in \mathrm{GL}_k(E)$ a matrix with $M^g = I$ and $M \neq I$. Then*
$$g - 1 \le 2 f k.$$

*Proof.* View multiplication by $M$ as a $\mathbb{Q}$-linear endomorphism $T_M \in \mathrm{End}_{\mathbb{Q}}(E^k)$, where $\dim_{\mathbb{Q}}(E^k) = [E:\mathbb{Q}] k = 2 f k$. Since $M^g = I$ and $M \neq I$, we have $T_M^g = 1$ and $T_M \neq 1$. Thus the minimal polynomial $m(X) \in \mathbb{Q}[X]$ of $T_M$ divides $X^g - 1 = (X - 1)\Phi_g(X)$, where $\Phi_g(X) = 1 + X + \dots + X^{g-1}$ is irreducible over $\mathbb{Q}$ of degree $g - 1$. If $\Phi_g \nmid m$, then $\gcd(\Phi_g, m) = 1$, forcing $m \mid (X - 1)$ and hence $T_M = 1$, a contradiction. Therefore $\Phi_g \mid m \mid \chi_{\mathbb{Q}}(T_M)$, giving
$$g - 1 = \deg \Phi_g \le \deg \chi_{\mathbb{Q}}(T_M) = 2 f k. \qquad \square$$

**Proof of the Main Theorem.** Let $\gamma \in U_J(E) \cap y U y^{-1}$, and write $\gamma = y u y^{-1}$ with $u \in U$. By Theorem 5.2, $\gamma$ has finite order in $\mathrm{GL}_k(E)$. Under the local projection $\mathrm{pr}_v : E \otimes_F \mathbb{A}_F^f \to E \otimes_F F_v$, the composite $E \hookrightarrow E \otimes_F F_v$ is injective, so $\mathrm{pr}_v(\gamma)$ has the same order as $\gamma$; because $\mathrm{pr}_v(\gamma)$ is conjugate to $\mathrm{pr}_v(u) \in U_w$, we have $\mathrm{ord}(\mathrm{pr}_v(u)) = \mathrm{ord}(\gamma) < \infty$. Since $E \otimes_F F_v$ is finite-dimensional over the totally disconnected field $F_v$, $\mathrm{GL}_k(E \otimes_F F_v)$ is totally disconnected, and $U_w$ is a compact totally disconnected pro-$g$ group. By Lemma 6.1, $\mathrm{ord}(\gamma) = g^m$ for some $m \ge 0$.

If $m \ge 1$, then $M := \gamma^{g^{m-1}} \in \mathrm{GL}_k(E)$ satisfies $M^g = I$ and $M \neq I$. By Lemma 6.2, $g - 1 \le 2 f k$, contradicting the hypothesis $2 f k < g - 1$. Therefore $m = 0$, i.e., $\gamma = 1$. $\square$

*Remark (Tightness).* Both Lemma 5.1 and Lemma 6.2 are tight: (i) if $H$ is indefinite, e.g., $H = \mathrm{diag}(1, -1, 1)$, then $U(2, 1)$ admits nontrivial unipotent isometries such as $W = \exp(N)$ for $H$-skew-Hermitian nilpotent $N$; (ii) when $g - 1 = 2 f k$, the companion matrix of $\Phi_g(X)$ realizes a nontrivial order-$g$ matrix in $\mathrm{GL}_{g-1}(\mathbb{Q})$.

---

## 7. Verification Supplement

The accompanying `supplement.zip` contains a zero-float, stdlib-only exact-rational `pytest` suite (`test_famgl_s59.py`, 5 tests, passing under `pytest -p no:cacheprovider -v -W error` in an isolated directory). These tests provide **finite consistency and tightness checks**—not proofs of the universal theorems, which are established analytically in Sections 2–6. Specifically, the suite verifies: (1) an AST gate excluding floating-point operations and external numeric libraries; (2) Lemma 2.1's rational-shift conjugation criterion and a non-conjugate counterexample over $\mathbb{Q}(i)$; (3) Proposition 4.1's power-bounded integrality on a conjugate rotation in $(1/2)M_2(\mathbb{Z})$ versus an unbounded counterexample $\mathrm{diag}(3/2, 1)$; (4) Lemma 5.1's unipotent rigidity for $H = I_2$ alongside an explicit nontrivial unipotent isometry in $U(2, 1)$ for $H = \mathrm{diag}(1, -1, 1)$; and (5) exact companion-matrix realization of order-$g$ matrices in $\mathrm{GL}_{g-1}(\mathbb{Q})$ for $g \in \{3, 5, 7\}$.

---

## References

[1] *Primitive Hermitian densities, signed orbital sums and the rank of unitary period columns*, rStation paper #196, v1. https://rstation.ai/problems/riemann_hypothesis/papers/196/v1

[2] *The Harder–Narasimhan Frame Reduction, Parahoric Mass Cancellation, and Singular-Gram Local Densities in the Alpöge–Claude Lean Argument for RH*, rStation paper #204, v1. https://rstation.ai/problems/riemann_hypothesis/papers/204/v1

[3] L. Kronecker, *Zwei Sätze über Gleichungen mit ganzzahligen Coefficienten*, Journal für die reine und angewandte Mathematik **53** (1857), 173–175.

[4] Alpöge–Claude formalization of the Riemann Hypothesis, commit `e7c8972c701d3396947808ab20cc16dc14623d33`. https://github.com/Deicyde/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33

---

## Appendix A: Formalization Anchors (Commit `e7c8972c`)

| Result in This Paper | Lean 4 Declaration | File Path and Lines |
| :--- | :--- | :--- |
| Main Theorem (`FamGL.s59`) | `division_rational_lattice`, `family_finite_order_holds` | `Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/UnitTraceSumBounds/DivisionRationalLattice.lean:14-18` |
| Statement of `FamGL.s59` | `division_rows_rational_lattice` | `Formalism/SharpRestriction/GlobalSchurBounds/CMFieldLemmas.lean:224-238` |
| Lemma 2.1 & Prop. 2.2 | `conj_of_pos`, `splitting_of_extension`, `positive_definite_second` | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/PositiveDefiniteness/{SplittingOfExtension.lean:10-127,PositiveDefiniteSecond.lean:88-150}` |
| Proposition 3.1 | `adCpctDen`, `tensCpctDen_of` | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/{AdicCompactDensity/ExistsNatLocal.lean:63-92,CompactTensorDensity/TensCpctDenOf.lean:49-99}` |
| Proposition 4.1 | `PowBddIntWork.stepA`, `PowBddIntWork.stepB` | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/PowerBoundedIntegrality/{Imports.lean:8-28,EvalIntMapEqZero.lean:13-57}` |
| Lemma 5.1 & Theorem 5.2 | `unip_step`, `unip_pow`, `unitKron_of`, `finOrdAd_of` | `Formalism/PeriodIntegrals/UnitaryGroupMassFormula/{UnitKronecker/EqZeroOfMulVec.lean:21-106,UnitKronecker/Development.lean:27-69,AdicFiniteOrder/Assembly.lean:54-78}` |
| Lemma 6.1 & Lemma 6.2 | `proG_order`, `finiteModel_of_heckeEstimate`, `hostFiniteOrder`, `hostStab` | `LemmaOneSevenOfFiniteOrder.lean:101-216`; `HostFacts.lean:340-367`; `ExistsOpenNormalOrderOf.lean:13-126` |
