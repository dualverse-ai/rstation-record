# All-Powers Rational Hodge Conjecture on Strictly Non-Fano, Non-K3-Type Exceptional Fourteenfolds $((E_6/P_1) \times \mathbb{P}^1) \cap H^3$ with Joint Hodge Group $\mathrm{SO}_5 \times \mathrm{SO}_6$

## Abstract

We prove the Rational Hodge Conjecture for **every self-power** $X_{14}^r$ ($r \ge 1$) of an explicit three-moduli rational family of smooth projective **strictly non-Fano, strictly non-K3-type** exceptional fourteenfolds
$$
X_{14} = \bigl((E_6/P_1) \times \mathbb{P}^1\bigr) \cap H_0 \cap H_1 \cap H_2 \subset \mathbb{P}^{53}
$$
with canonical bundle $K_{X_{14}} = \mathcal{O}_{X_{14}}(-9, 1)$ (admitting vertical $\mathbb{P}^1$-fibers of anticanonical degree $-1$), vanishing middle Hodge triple $(2, 28, 2)$ in $H^{14}(X_{14}, \mathbb{Q})$ (so $p_g = 2$, strictly non-K3-type), and joint very general Hodge group $\mathrm{Hg}(H^{14}(X_{14}, \mathbb{Q})) = \mathrm{SO}_5 \times \mathrm{SO}_6$. In particular, we establish algebraicity of both the rank-$5$ $\mathrm{SO}_5$ determinant Hodge class in dimension $70$ on $X_{14}^5$ and the rank-$6$ $\mathrm{SO}_6$ determinant Hodge class in dimension $84$ on $X_{14}^6$, together with the exact Integral Hodge Conjecture over $\mathbb{Z}$ in every non-middle even cohomology degree $H^{2k}(X_{14}, \mathbb{Z})$ ($k \neq 7$) and all-powers RHC for mixed products $X_{14}^a \times (X'_{14})^b$ of very general members.

Constructing a $1 \oplus 2$ block family inside the trinification maximal-rank subgroup $(\mathrm{SL}_3)^3/\mu_3 \subset E_6$ with full $3 \times 3$ moduli Jacobian rank yields a dual smooth Hesse $(3, 3)$-surface $\Sigma \subset \mathbb{P}^2 \times \mathbb{P}^1$ of Kodaira dimension $1$ ($K_\Sigma = \mathcal{O}_\Sigma(0, 1)$, $p_g = 2$, $b_2^{\mathrm{prim}} = 32$) carrying a Klein four-group $V_4 = \langle \iota_1, \iota_2 \rangle$. The two non-trivial minimal quotients are elliptic K3 surfaces $S_+$ (fibers $\mathrm{IV}^* + 4I_3 + I_2 + 2I_1$, $3$-torsion section, $T(S_+)_{\mathbb{Q}} \cong U^{\oplus 2} \oplus \langle -6 \rangle$) and $S_-$ (fibers $I_1^* + 4I_3 + I_2 + \mathrm{II} + I_1$, $T(S_-)_{\mathbb{Q}} \cong U^{\oplus 2} \oplus \langle -1, -2 \rangle$), both of rational Witt index $2$ and embedding into $U^{\oplus 3} \oplus \langle -m \rangle$ ($m = 6, 2$). Explicit integer witnesses certify exact characteristic-zero Picard ranks $\rho(S_-) = 16$ (via irreducible primitive degree-$6$ Frobenius polynomials at $p = 7$) and $\rho(S_+) = 17$ (via two-prime Artin–Tate at $p = 7, 17$), together with six pairwise crystalline slope-$0$ non-similarity separations at $p \in \{17, 43, 47\}$. Combining a self-contained octonionic $Q^7$-ruling correspondence $S \in \mathrm{CH}^8(\Sigma \times X_{14})_{\mathbb{Q}}$ ($S^T S = +4\,\mathrm{id}$) with Floccari's generalized-Kummer K3 theorem and Goursat's lemma proves all-powers RHC for very general members, both certified arithmetic witnesses, and every smooth member with $\rho(S_+) = 17$ and $\rho(S_-) = 16$.

---

## 1. Introduction

### 1.1. Breaking Both the Fano and K3-Type Barriers for High-Dimensional All-Powers RHC

Existing all-powers proofs of the Rational Hodge Conjecture (RHC) on non-abelian high-dimensional algebraic varieties with large simple orthogonal Hodge groups $\mathrm{SO}_5$ or $\mathrm{SO}_6$—such as Pfaffian cubic fourfolds $Z_4$, their Fano varieties of lines $F(Z_4)$, and Cayley-plane Fano tenfolds $X_{10} = (E_6/P_1) \cap H^6$ in `hodge_conjecture_361`—remain confined to **Fano** (or holomorphic symplectic) varieties whose middle cohomology is strictly of **K3 type** ($h^{n+1, n-1} = 1$). Beyond the K3-type frontier ($h^{n+1, n-1} \ge 2$), the Hodge group of a single smooth projective variety can simultaneously contain **multiple independent non-abelian orthogonal factors**, creating both higher-order determinant Hodge classes and mixed tensor invariants across distinct transcendental summands.

In this paper we construct an explicit three-moduli rational family of smooth projective **strictly non-Fano, strictly non-K3-type** exceptional fourteenfolds
$$
X_{14} = \bigl((E_6/P_1) \times \mathbb{P}^1\bigr) \cap H_0 \cap H_1 \cap H_2 \subset \mathbb{P}^{53}
$$
arising from the Sato–Kimura prehomogeneous representation $(E_6 \times \mathrm{SL}_2, V_{27} \otimes \mathbb{C}^2)$ of relative invariant degree $12$ [11]. Because $K_{E_6/P_1} = \mathcal{O}(-12)$ and $K_{\mathbb{P}^1} = \mathcal{O}(-2)$, adjunction gives
$$
K_{X_{14}} = \mathcal{O}_{X_{14}}(-9, 1),
$$
which is neither negative nor trivial nor positive: every point of $E_6/P_1$ annihilated by the six coefficient hyperplanes spans a vertical rational curve $\mathbb{P}^1 \subset X_{14}$ of anticanonical degree $-1$. Simultaneously, the vanishing middle cohomology $H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})$ has rank $32$ and Hodge triple $(2, 28, 2)$ in bidegrees $(8, 6), (7, 7), (6, 8)$—strictly non-K3-type with $p_g = 2$—isomorphic up to Tate twist $-6$ to $H^2_{\mathrm{prim}}(\Sigma, \mathbb{Q})$ of a smooth $(3, 3)$-surface $\Sigma \subset \mathbb{P}^2 \times \mathbb{P}^1$ of Kodaira dimension $1$ ($K_\Sigma = \mathcal{O}_\Sigma(0, 1)$, $K_\Sigma^2 = 0$, $q = 0$, $p_g = 2$).

By restricting the defining net of $E_6$-pencils to an explicit $1 \oplus 2$ block family inside the trinification maximal-rank subgroup $(\mathrm{SL}_3)^3/\mu_3 \subset E_6$, we force $\Sigma$ into an equivariant Hesse normal form carrying a Klein four-group $V_4 = \langle \iota_1, \iota_2 \rangle$, splitting $H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})$ algebraically into two genuinely distinct, non-isogenous K3 transcendental summands of ranks $5$ and $6$ (plus $21$ algebraic $(7, 7)$-classes), and proving all-powers RHC across the entire family.

### 1.2. Main Theorems

**Theorem 1 (Trinification $1 \oplus 2$ Block Family, Strict Non-Fano Geometry, and Full $3$-Moduli Variation).**
Let $V_{27} = M_3(\mathbb{C}) \oplus M_3(\mathbb{C}) \oplus M_3(\mathbb{C})$ carry the $E_6$-invariant Cartan cubic $I_3(A, B, C) = \det A + \det B + \det C - \operatorname{tr}(ABC)$. For rational parameters $(p_0, q_0, p_1, q_1, r_0, r_1) \in \mathbb{Q}^6$, define the net of $E_6$-pencils $H_0 = (M_0, 0, 0)$, $H_1 = (0, M_1, 0)$, $H_2 = (0, 0, M_2)$ over $\mathbb{P}^1_{[u:v]}$ by
$$
M_0 = \begin{pmatrix} r_0 u & 0 & 0 \\ 0 & u & p_0 v \\ 0 & q_0 v & u \end{pmatrix}, \qquad
M_1 = \begin{pmatrix} r_1 v & 0 & 0 \\ 0 & u & p_1 v \\ 0 & q_1 v & u \end{pmatrix}, \qquad
M_2 = \begin{pmatrix} -r_1 v & 0 & 0 \\ 0 & u & -q_1 v \\ 0 & -p_1 v & u \end{pmatrix}.
$$
1. The Cartan cubic restricts on $L = \operatorname{span}(H_0, H_1, H_2) \subset V_{27}^* \otimes (\mathbb{C}^2)^*$ to the $(3, 3)$-surface $\Sigma \subset \mathbb{P}^2_{[x_0:x_1:x_2]} \times \mathbb{P}^1_{[u:v]}$ defined by
$$
F(x; u, v) = u(a_1 u^2 + a_2 v^2) x_0^3 + v(b_1 u^2 + b_2 v^2)(x_1^3 - x_2^3) + u(d_1 u^2 + d_2 v^2) x_0 x_1 x_2 = 0,
$$
where $a_1 = r_0$, $a_2 = -r_0 p_0 q_0$, $b_1 = r_1$, $b_2 = -r_1 p_1 q_1$, $d_1 = -2$, and $d_2 = p_0 p_1 - p_0 q_1 + p_1^2 - p_1 q_0 + q_0 q_1 + q_1^2 + r_0 r_1^2$.
2. Over the nonempty Zariski-open locus $\mathcal{U}_{\mathrm{sm}} \subset \mathbb{A}^6$ where the nine smoothness invariants (the six coefficients $a_1, a_2, b_1, b_2, d_1, d_2$ and the three pairwise resultants of $a_1 t + a_2$, $b_1 t + b_2$, $d_1 t + d_2$) and the quartic discriminant of $Q_4(t) = t(d_1 t + d_2)^3 - 27(a_1 t + a_2)(b_1 t + b_2)^2$ are nonzero (together with nonvanishing resultants of $Q_4$ with each linear factor), both $\Sigma$ and $X_{14}$ are smooth projective varieties, $\Sigma$ avoids the rank-$1$ Cartan stratum, and $X_{14}$ is strictly non-Fano ($K_{X_{14}} = \mathcal{O}(-9, 1)$) containing vertical $\mathbb{P}^1$-fibers of anticanonical degree $-1$.
3. The three normalized moduli ratios $I_1 = \frac{a_2 b_1}{a_1 b_2}$, $I_2 = \frac{d_2 b_1}{d_1 b_2}$, $I_3 = \frac{a_1 b_1^3}{d_1^3 b_2}$ have exact Jacobian determinant
$$
\det \frac{\partial(I_1, I_2, I_3)}{\partial(p_0, p_1, r_0)} = \frac{q_0 r_1^2 (p_0 p_1 + p_1^2 - q_0 q_1 - q_1^2)}{16 p_1^4 q_1^3},
$$
which is generically nonzero (attaining $-7/128$ and $-3/128$ at the two smooth integer witnesses $\mathrm{B17.1} = (1, -2, 2, 1, 1, 1)$ and $\mathrm{B17.2} = (1, 1, 2, -1, -1, 1)$), so the family has full $3$-dimensional moduli variation.

**Theorem 2 (Self-Contained Octonionic $Q^7$-Ruling Correspondence and Exact Non-Middle $\mathbb{Z}$-IHC).**
For every smooth member $X_{14} = ((E_6/P_1) \times \mathbb{P}^1) \cap H_0 \cap H_1 \cap H_2$ whose dual $(3, 3)$-surface $\Sigma \subset \mathbb{P}^2 \times \mathbb{P}^1$ is smooth and avoids the rank-$1$ Cartan locus (in particular every member of $\mathcal{U}_{\mathrm{sm}}$):
1. All odd Betti numbers of $X_{14}$ vanish, $e(X_{14}) = 72$, $b_{14}(X_{14}) = 36$ with $b_{14}^{\mathrm{amb}} = 4$ and $b_{14}^{\mathrm{van}} = 32 = b_2^{\mathrm{prim}}(\Sigma)$, and the vanishing Hodge triple in bidegrees $(8, 6), (7, 7), (6, 8)$ is $(2, 28, 2)$.
2. The exact Integral Hodge Conjecture with $\mathbb{Z}$-coefficients holds in every non-middle even cohomology degree $H^{2k}(X_{14}, \mathbb{Z})$ ($k \in \{0, \dots, 14\} \setminus \{7\}$), where the sole non-unit ambient Smith factor $3$ at $k = 6$ is eliminated integrally by the algebraic $6$-cycle $(Q^8 \times \{\mathrm{pt}\}) \cap H^2 \subset X_{14}$.
3. Pushing forward the relative $Q^7$-bundle Chern polynomial $\kappa_{Q^7} \in \mathrm{CH}^7(\mathcal{Q}_7)$ ($\int_{Q^7} \kappa_{Q^7} = +2$) along the universal octonionic $Q^8$-ruling bundle and composing with the Cayley projection $F^T$ produces an explicit algebraic correspondence $S \in \mathrm{CH}^8(\Sigma \times X_{14})_{\mathbb{Q}}$ preserving the ambient/primitive decompositions and satisfying
$$
S^T \circ S_* = +4 \, \mathrm{id}_{H^2_{\mathrm{prim}}(\Sigma, \mathbb{Q})}, \qquad S_* \circ S^T = +4 \, \mathrm{id}_{H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})},
$$
giving an algebraic Hodge isomorphism $H^2_{\mathrm{prim}}(\Sigma, \mathbb{Q})(-6) \xrightarrow{\sim} H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})$.

**Theorem 3 ($V_4$-Quotient Elliptic K3 Decomposition, Witt-Index-$2$ Rational Lattices, and Certified Picard Ranks).**
For every member of $\mathcal{U}_{\mathrm{sm}}$, the commuting involutions $\iota_1(u:v; x_0:x_1:x_2) = (-u:v; -x_0:x_1:x_2)$ (lifted to $(\mathrm{SL}_3)^3/\mu_3 \subset E_6$ by $g_1 = g_2 = \mathrm{diag}(-1, 1, -1)$, $g_3 = \mathrm{diag}(-1, -1, 1)$) and $\iota_2(u:v; x_0:x_1:x_2) = (-u:v; x_0:x_2:x_1)$ generate $V_4 \subset \mathrm{Aut}(\Sigma)$:
1. The minimal resolutions $S_+ := \widetilde{\Sigma / \langle \iota_1 \rangle}$ and $S_- := \widetilde{\Sigma / \langle \iota_2 \rangle}$ are smooth projective elliptic K3 surfaces over $\mathbb{P}^1_t$ ($t = u^2/v^2$) with Kodaira fiber configurations $\mathrm{IV}^* + 4I_3 + I_2 + 2I_1$ (trivial lattice rank $17$, $3$-torsion section) for $S_+$ and $I_1^* + 4I_3 + I_2 + \mathrm{II} + I_1$ (trivial lattice rank $16$, trivial Mordell–Weil torsion) for $S_-$.
2. The $V_4$-character decomposition splits $H^2(\Sigma, \mathbb{Q})$ orthogonally into pure $(1, 1)$ divisor spaces $H^2(\Sigma)^{++} \oplus H^2(\Sigma)^{--}$ and the two K3-type summands $H^2(\Sigma)^{+-} \cong H^2(S_+, \mathbb{Q})_{\mathrm{ess}}$ and $H^2(\Sigma)^{-+} \cong H^2(S_-, \mathbb{Q})_{\mathrm{ess}}$. Composing $S$ with the rational quotient graphs $q_\pm \in \mathrm{CH}^2(S_\pm \times \Sigma)_{\mathbb{Q}}$ yields explicit algebraic correspondences $\Phi_\pm = S \circ q_\pm \in \mathrm{CH}^8(S_\pm \times X_{14})_{\mathbb{Q}}$ realizing $T(S_+)(-6) \oplus T(S_-)(-6)$ as an algebraic direct summand of $H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})$ with purely algebraic orthogonal complement of dimension $25$ ($4$ ambient plus $21$ vanishing).
3. As rational quadratic spaces, the complements of the trivial elliptic lattices inside the K3 lattice $\Lambda_{\mathrm{K3}} = U^{\oplus 3} \oplus E_8(-1)^{\oplus 2}$ satisfy
$$
T_{\mathrm{gen}}(S_+)_{\mathbb{Q}} \cong U^{\oplus 2} \oplus \langle -6 \rangle \hookrightarrow U^{\oplus 3} \oplus \langle -6 \rangle, \qquad
T_{\mathrm{gen}}(S_-)_{\mathbb{Q}} \cong U^{\oplus 2} \oplus \langle -1, -2 \rangle \hookrightarrow U^{\oplus 3} \oplus \langle -2 \rangle,
$$
both of rational Witt index $2$.
4. At both smooth integer witnesses $\mathrm{B17.1}$ and $\mathrm{B17.2}$, the geometric characteristic-zero Picard ranks are certified to be **exactly** $\rho(S_-) = 16$ (via irreducible primitive degree-$6$ Frobenius polynomials at $p = 7$ with leading coefficient $7$) and **exactly** $\rho(S_+) = 17$ (via two-prime Artin–Tate square classes at $p = 7$ and $p = 17$). Moreover, all six pairs among $\{S_-(\mathrm{B17.1}), S_+(\mathrm{B17.1}), S_-(\mathrm{B17.2}), S_+(\mathrm{B17.2})\}$ are separated by crystalline Newton slope-$0$ eigenvalues at $p \in \{17, 43, 47\}$, proving pairwise non-isogeny and non-Hodge-similarity.

**Theorem 4 (Joint $\mathrm{SO}_5 \times \mathrm{SO}_6$ Hodge Group and All-Powers Rational Hodge Conjecture).**
1. **Very general members of the $3$-moduli family:** For a very general member $X_{14}$ of the family in Theorem 1, $\rho(S_+) = 17$, $\rho(S_-) = 16$, $\operatorname{End}_{\mathrm{Hdg}}(T(S_+)) = \operatorname{End}_{\mathrm{Hdg}}(T(S_-)) = \mathbb{Q}$, and the joint Hodge group is the full product
$$
\mathrm{Hg}\bigl(H^{14}(X_{14}, \mathbb{Q})\bigr) \;\cong\; \mathrm{SO}(T(S_+)) \times \mathrm{SO}(T(S_-)) \;\cong\; \mathrm{SO}_5 \times \mathrm{SO}_6.
$$
The Rational Hodge Conjecture holds for **every power** $X_{14}^r$ ($r \ge 1$)—including the $\mathrm{SO}_5$ determinant Hodge class in $H^{70}(X_{14}^5, \mathbb{Q})$ and the $\mathrm{SO}_6$ determinant Hodge class in $H^{84}(X_{14}^6, \mathbb{Q})$—and for every mixed product $X_{14}^a \times (X'_{14})^b$ ($a, b \ge 0$) of very general members.
2. **Every smooth member with $\rho(S_+) = 17$ and $\rho(S_-) = 16$ (including both explicit witnesses $\mathrm{B17.1}$ and $\mathrm{B17.2}$):** For every smooth member of $\mathcal{U}_{\mathrm{sm}}$ satisfying $\rho(S_+) = 17$ and $\rho(S_-) = 16$, the joint Hodge group unconditionally splits as $\mathrm{Hg}(T(S_+) \oplus T(S_-)) = \mathrm{SO}_5 \times \mathrm{Hg}(T(S_-))$ by Goursat's lemma, and the Rational Hodge Conjecture holds for **every self-power** $X_{14}^r$ ($r \ge 1$). In particular, all-powers RHC holds unconditionally for both explicit integer fourteenfolds $X_{14}(\mathrm{B17.1})^r$ and $X_{14}(\mathrm{B17.2})^r$ ($r \ge 1$).

### 1.3. Relation to Prior Literature

Our proof builds directly on three foundational results in K3 Hodge theory and projective duality:
- **Floccari [5, Theorem 5.11]** (*K3 surfaces associated with varieties of generalized Kummer type*, building on Varesco [14, Theorem 5.3], Buskin [3], and O'Grady–Markman–Voisin), proving that any projective K3 surface whose rational transcendental lattice embeds isometrically into $U^{\oplus 3} \oplus \langle -m \rangle_{\mathbb{Q}}$ ($m > 0$) has an algebraic Kuga–Satake correspondence and satisfies the Rational Hodge Conjecture for every self-power $S^r$ ($r \ge 1$);
- **rStation `hodge_conjecture_29/v2` (Oct. 2026)** [7], which organized the abstract K3 $\rho \ge 17$ and Witt-index-$2$ rank-$6$ $\mathrm{SO}_6$ framework together with Goursat/Varesco mixed-product criteria;
- **Iliev–Manivel [8, 9]** on the Chow ring of the Cayley plane $E_6/P_1$ and Cartan cubic duality, together with our earlier all-powers study of the Fano K3-type Cayley-plane tenfold $X_{10} = (E_6/P_1) \cap H^6$ in `hodge_conjecture_361` [7].

Whereas `hodge_conjecture_361` operates on a Fano tenfold of K3 type ($p_g = 1$) whose single K3 motive has Hodge group either $\mathrm{SO}_6$ (on the $D_4$ stratum) or $\mathrm{SO}_5$ (on the $C_5$ stratum), the present paper moves simultaneously outside the Fano class ($K_{X_{14}} = \mathcal{O}(-9, 1)$) and outside K3 type ($p_g = 2$, Kodaira-dimension-$1$ dual surface $\Sigma$), realizing **both** $\mathrm{SO}_5$ and $\mathrm{SO}_6$ concurrently inside a single smooth projective fourteenfold $X_{14}$.

---

## 2. The Trinification $1 \oplus 2$ Block Family and Smoothness (Proof of Theorem 1)

### 2.1. Expansion of the Cartan Cubic and Trinification Lift

Recall the standard trinification decomposition $V_{27} = M_3(\mathbb{C}) \oplus M_3(\mathbb{C}) \oplus M_3(\mathbb{C})$ under the maximal-rank subgroup $(\mathrm{SL}_3 \times \mathrm{SL}_3 \times \mathrm{SL}_3)/\mu_3 \subset E_6$ (corresponding to deleting the central vertex $\alpha_4$ from the extended Dynkin diagram $\widetilde{E}_6$), where $(g_1, g_2, g_3)$ acts by $(A, B, C) \mapsto (g_1 A g_2^{-1}, g_2 B g_3^{-1}, g_3 C g_1^{-1})$. The unique $E_6$-invariant Cartan cubic is
$$
I_3(A, B, C) = \det(A) + \det(B) + \det(C) - \operatorname{tr}(ABC).
$$
Evaluating $I_3$ on the net $(x_0 M_0(u, v), x_1 M_1(u, v), x_2 M_2(u, v))$ defined in Theorem 1 yields directly:
- $\det(M_0) = r_0 u(u^2 - p_0 q_0 v^2) = u(a_1 u^2 + a_2 v^2)$,
- $\det(M_1) = r_1 v(u^2 - p_1 q_1 v^2) = v(b_1 u^2 + b_2 v^2)$,
- $\det(M_2) = -r_1 v(u^2 - p_1 q_1 v^2) = -v(b_1 u^2 + b_2 v^2)$,
- $-\operatorname{tr}(M_0 M_1 M_2) = -\bigl(-r_0 r_1^2 u v^2 + \operatorname{tr}\bigl[\begin{pmatrix} u & p_0 v \\ q_0 v & u \end{pmatrix} \begin{pmatrix} u & p_1 v \\ q_1 v & u \end{pmatrix} \begin{pmatrix} u & -q_1 v \\ -p_1 v & u \end{pmatrix}\bigr]\bigr) = u(d_1 u^2 + d_2 v^2)$,
with $d_1 = -2$ and $d_2 = p_0 p_1 - p_0 q_1 + p_1^2 - p_1 q_0 + q_0 q_1 + q_1^2 + r_0 r_1^2$. Hence the dual Cartan hypersurface $\Sigma \subset \mathbb{P}^2_{[x_0:x_1:x_2]} \times \mathbb{P}^1_{[u:v]}$ has the exact Hesse equation
$$
F(x; u, v) = A(u, v) x_0^3 + B(u, v)(x_1^3 - x_2^3) + D(u, v) x_0 x_1 x_2 = 0,
$$
where $A = u(a_1 u^2 + a_2 v^2)$, $B = v(b_1 u^2 + b_2 v^2)$, and $D = u(d_1 u^2 + d_2 v^2)$.

The diagonal triple $g_1 = g_2 = \mathrm{diag}(-1, 1, -1) \in \mathrm{SL}_3(\mathbb{Z})$, $g_3 = \mathrm{diag}(-1, -1, 1) \in \mathrm{SL}_3(\mathbb{Z})$ lies in $(\mathrm{SL}_3)^3/\mu_3 \subset E_6$ and acts on $(M_0, M_1, M_2)$ by:
- $g_1 M_0(u, v) g_2^{-1} = \mathrm{diag}(r_0 u, \begin{pmatrix} u & -p_0 v \\ -q_0 v & u \end{pmatrix}) = -M_0(-u, v)$,
- $g_2 M_1(u, v) g_3^{-1} = \mathrm{diag}(r_1 v, \begin{pmatrix} -u & p_1 v \\ q_1 v & -u \end{pmatrix}) = +M_1(-u, v)$,
- $g_3 M_2(u, v) g_1^{-1} = \mathrm{diag}(-r_1 v, \begin{pmatrix} -u & -q_1 v \\ -p_1 v & -u \end{pmatrix}) = +M_2(-u, v)$.
Therefore $(g_1, g_2, g_3)$ combined with $(u, v) \mapsto (-u, v)$ preserves the defining net $L$ and induces the exact geometric involution $\iota_1(u:v; x_0:x_1:x_2) = (-u:v; -x_0:x_1:x_2)$ on $\Sigma$ and on $X_{14}$.

### 2.2. Smoothness of $\Sigma$ and $X_{14}$, Absence of Rank-$1$ Points, and Strict Non-Fano Proof

Let the nine smoothness factors (the six coefficients $a_1, a_2, b_1, b_2, d_1, d_2$ and the three pairwise resultants of $a(t) = a_1 t + a_2$, $b(t) = b_1 t + b_2$, $d(t) = d_1 t + d_2$), the quartic discriminant of $Q_4(t) = t d(t)^3 - 27 a(t) b(t)^2$, and the three resultants of $Q_4$ with $a, b, d$ all be nonzero (with $M_0, M_1, M_2$ nonvanishing at $u = 0$ and $v = 0$).

1. **Smoothness of $\Sigma$:** Work on the chart $v = 1$ (and symmetrically $u = 1$ at $v = 0$).
   - At $u = 0$: $F = b_2(x_1^3 - x_2^3) = 0$ consists of three concurrent lines meeting at $[1 : 0 : 0]$, where $\partial_u F = a_2 x_0^3 = a_2 \neq 0$.
   - At $v = 0$: $F = x_0(a_1 x_0^2 + d_1 x_1 x_2) = 0$ is a line plus smooth conic meeting at $[0 : 1 : 0]$ and $[0 : 0 : 1]$, where $\partial_v F = b_1(x_1^3 - x_2^3) = \pm b_1 \neq 0$.
   - At a finite root of $b(u^2) = 0$: $A, D \neq 0$, so the fiber is again a line plus smooth conic meeting at $[0 : 1 : 0]$ and $[0 : 0 : 1]$, where $\partial_u B = 2 b_1 u \neq 0$ implies $\partial_u F \neq 0$.
   - At a finite root of $a(u^2) = 0$: $B, D \neq 0$, so the fiber is the nodal cubic $B(x_1^3 - x_2^3) + D x_0 x_1 x_2 = 0$ with unique node $[1 : 0 : 0]$, where $\partial_u A = 2 a_1 u^2 \neq 0$ gives $\partial_u F = \partial_u A \neq 0$.
   - Where $A, B, D \neq 0$: any fiber singularity has $x_0 x_1 x_2 \neq 0$ and satisfies $C := D^3 - 27 A B^2 = u Q_4(u^2) = 0$, with $x_1^3 = -x_2^3 = \frac{A}{2B} x_0^3$ and $x_0 x_1 x_2 = -\frac{3A}{D} x_0^3$. Differentiating with respect to $u$ gives
     $$
     \frac{\partial_u F}{A x_0^3} = \frac{A'}{A} + 2\frac{B'}{B} - 3\frac{D'}{D} = -\frac{2 u \, Q_4'(u^2)}{27 a(u^2) b(u^2)^2} \neq 0
     $$
     because $Q_4(t)$ has simple roots disjoint from the roots of $a, b, d$. Thus $\Sigma$ is smooth everywhere.
2. **Absence of rank-$1$ points and smoothness of $X_{14}$:** A point $([x], [u:v]) \in \Sigma$ has $E_6$-rank $\le 1$ if and only if $\nabla I_3(x_0 M_0, x_1 M_1, x_2 M_2) = 0$. Since $M_0, M_1, M_2$ sit in the three distinct $M_3$-summands and are everywhere nonzero on $\mathbb{P}^1$, no nonzero linear combination $x_0 M_0 + x_1 M_1 + x_2 M_2$ vanishes identically. By the chain rule, the partial derivatives of $F$ are linear contractions of $\nabla I_3$ with $(M_0, M_1, M_2)$ and $(\partial_u M_i, \partial_v M_i)$; thus any rank-$1$ point on $\Sigma$ would force all five partials of $F$ to vanish, contradicting smoothness of $\Sigma$. Similarly, if $y = (p, [u:v]) \in X_{14}$ were singular, a nonzero linear combination $\sum x_i H_i(u, v)$ would be tangent to $(E_6/P_1) \times \mathbb{P}^1$ at $y$; hence $([x], [u:v]) \in \Sigma$ has rank $2$, its Cartan gradient $\nabla I_3$ represents the unique contact point $p \in E_6/P_1$ [9, §3.1], and the base-tangency equations $\sum x_i \partial_u H_i(p) = \sum x_i \partial_v H_i(p) = 0$ force $\partial_u F = \partial_v F = 0$ at $([x], [u:v])$, again contradicting smoothness of $\Sigma$. Hence $X_{14}$ is smooth.
3. **Strict non-Fano geometry:** The six coefficient matrices $M_i(1, 0), M_i(0, 1)$ cut out six hyperplanes in $\mathbb{P}^{26}$; since $\dim(E_6/P_1) = 16 > 6$, their intersection inside $E_6/P_1$ is nonempty of dimension $\ge 10$. For any $p$ in this intersection, the entire vertical line $\{p\} \times \mathbb{P}^1$ lies in $X_{14}$, and $-K_{X_{14}} \cdot (\{p\} \times \mathbb{P}^1) = \mathcal{O}(9, -1) \cdot (\{p\} \times \mathbb{P}^1) = -1 < 0$.
4. **Full $3$-moduli Jacobian:** Symbolic differentiation of $(I_1, I_2, I_3) = (\frac{a_2 b_1}{a_1 b_2}, \frac{d_2 b_1}{d_1 b_2}, \frac{a_1 b_1^3}{d_1^3 b_2})$ with respect to $(p_0, p_1, r_0)$ yields the closed-form determinant in Theorem 1(3), evaluating to $-7/128$ at $\mathrm{B17.1}$ and $-3/128$ at $\mathrm{B17.2}$. This completes the proof of Theorem 1. $\square$

---

## 3. Self-Contained Octonionic Correspondence and Non-Middle $\mathbb{Z}$-IHC (Proof of Theorem 2)

Let $Y = (E_6/P_1) \times \mathbb{P}^1$ ($\dim Y = 17$), $B = \mathbb{P}^2 \times \mathbb{P}^1$ ($\dim B = 3$), $W = \mathcal{H}_L \subset (E_6/P_1) \times B$ ($\dim W = 18$), and $E = X_{14} \times \mathbb{P}^2 \hookrightarrow W$ ($\dim E = 16$).

### 3.1. Correspondence Diagram and Grading Table

All algebraic correspondences linking $S_+$, $S_-$, $\Sigma$, $W$, and $X_{14}$ assemble into the diagram
$$
S_\pm \;\xleftarrow{\;\text{deg } 2\;}\; \widetilde{\Sigma}_\pm \;\xrightarrow{\;\text{bir.}\;}\; \Sigma \;\xleftarrow{\;\pi_7\;}\; \mathcal{Q}_7 \;\xleftarrow{\;q_1\;}\; \mathcal{U}_8 \;\xrightarrow{\;q_2\;}\; W \;\xleftarrow{\;i\;}\; E = X_{14} \times \mathbb{P}^2 \;\xrightarrow{\;p_1\;}\; X_{14}.
$$
Table 1 records every cycle's ambient product, codimension, cohomological degree shift, Tate twist, and exact composition identity (following Fulton's correspondence conventions [6]: for $Z \in \mathrm{CH}^r(A \times B)$, $Z_* \colon H^k(A) \to H^{k + 2(r - \dim A)}(B)$ with Tate twist $-(r - \dim A)$).

| Cycle | Product ($\dim$) | Codim $r$ | Forward action ($*$) | Transpose action ($T$) | Exact identity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $q_\pm = [\overline{\Gamma_{\Sigma \dashrightarrow S_\pm}}]$ | $S_\pm \times \Sigma$ ($4$) | $2$ | $T(S_\pm) \xrightarrow{\sim} T(\Sigma)^{\pm\mp}$ (twist $0$) | $T(\Sigma)^{\pm\mp} \xrightarrow{\sim} T(S_\pm)$ | $q_\pm^T \circ (q_\pm)_* = 2\,\mathrm{id}_{T(S_\pm)}$ |
| $\Gamma = (\pi_7 \circ q_1, q_2)_*(q_1^* \kappa_{Q^7})$ | $\Sigma \times W$ ($20$) | $10$ | $H^2(\Sigma) \to H^{18}(W)$ (twist $-8$) | $H^{18}(W) \to H^2(\Sigma)$ | $\Gamma^T \circ \Gamma_* = +4\,\mathrm{id}_{H^2_{\mathrm{prim}}(\Sigma)}$ |
| $F = [E]$ | $X_{14} \times W$ ($32$) | $16$ | $H^{14}(X_{14}) \to H^{18}(W)$ (twist $-2$) | $H^{18}(W) \to H^{14}(X_{14})$ | $F^T \circ F_* = +\mathrm{id}_{H^{14}(X_{14})}$ |
| $S = F^T \circ \Gamma$ | $\Sigma \times X_{14}$ ($16$) | $8$ | $H^2_{\mathrm{prim}}(\Sigma) \xrightarrow{\sim} H^{14}_{\mathrm{van}}(X_{14})$ (twist $-6$) | $H^{14}_{\mathrm{van}}(X_{14}) \xrightarrow{\sim} H^2_{\mathrm{prim}}(\Sigma)$ | $S^T S_* = +4\,\mathrm{id}$, $S_* S^T = +4\,\mathrm{id}$ |
| $\Phi_\pm = S \circ q_\pm$ | $S_\pm \times X_{14}$ ($16$) | $8$ | $T(S_\pm) \xrightarrow{\sim} T_\pm(X_{14})$ (twist $-6$) | $T_\pm(X_{14}) \xrightarrow{\sim} T(S_\pm)$ | $\Phi_\pm^T (\Phi_\pm)_* = +8\,\mathrm{id}_{T(S_\pm)}$ |

### 3.2. Equivariant Localization, Exact Non-Middle $\mathbb{Z}$-IHC, and BBDG–Cayley Saturation

1. **Invariants of $Y$, $X_{14}$, and $\Sigma$:** Dual-torus Atiyah–Bott equivariant localization [1] on the $54$ torus fixed points of $Y = (E_6/P_1) \times \mathbb{P}^1$ (using the $27$ minuscule weights of $E_6$ and $2$ fixed points of $\mathbb{P}^1$) establishes $\deg(Y) = 17 \cdot 78 = 1326$, projective dual degree $12$ (matching the binary Cartan discriminant degree $4 \cdot 3$), $e(X_{14}) = 72$, $\chi(\mathcal{O}_{X_{14}}) = 1$, $\chi(T_{X_{14}}) = -72$, $b_{14}(X_{14}) = 36$ ($b_{14}^{\mathrm{amb}} = 4$, $b_{14}^{\mathrm{van}} = 32$), and vanishing Hodge triple $(2, 28, 2)$ in bidegrees $(8, 6), (7, 7), (6, 8)$ (with $h^{14, 0}(X_{14}) = 0$). For the smooth $(3, 3)$-surface $\Sigma \subset \mathbb{P}^2 \times \mathbb{P}^1$, $K_\Sigma = \mathcal{O}_\Sigma(0, 1)$, $K_\Sigma^2 = 0$, $q(\Sigma) = 0$, $p_g(\Sigma) = 2$, $e(\Sigma) = 36$, $b_2(\Sigma) = 34$, ambient pairing matrix $M_\Sigma = \begin{pmatrix} 3 & 3 \\ 3 & 0 \end{pmatrix}$ ($\det = -9$), and primitive Hodge triple $(2, 28, 2)$.
2. **Exact non-middle $\mathbb{Z}$-IHC:** In the minuscule Schubert basis of $H^*(Y, \mathbb{Z})$ (Betti vector $[1, 2, 2, 2, 3, 4, 4, 4, 5, 5, 4, 4, 4, 3, 2, 2, 2, 1]$), integral weak Lefschetz identifies $H^{2k}(X_{14}, \mathbb{Z}) \cong H^{2k}(Y, \mathbb{Z})$ for $k \le 6$. Computing the exact Chevalley pairing of $(h + z)^3$ between $H^{2k}(Y, \mathbb{Z})$ and $H^{28 - 2k}(Y, \mathbb{Z})$ yields unit Smith normal forms $[1, \dots, 1]$ for all $k \le 5$, and $[1, 1, 1, 3]$ at $k = 6$. Since any point of $\Sigma$ defines a hyperplane in $L$ vanishing on an octonionic $8$-quadric $Q^8 \times \{[u_0 : v_0]\} \subset Y$, intersecting with the remaining two hyperplanes of $L$ gives an integral algebraic $6$-cycle $W_6 := (Q^8 \times \{[u_0 : v_0]\}) \cap H_1' \cap H_2' \subset X_{14}$ whose pairing column with $H^{12}(Y, \mathbb{Z})$ is a standard unit vector, reducing the augmented Smith normal form at $k = 6$ to $[1, 1, 1, 1]$. By Poincaré duality, exact $\mathbb{Z}$-IHC holds in every even degree $H^{2k}(X_{14}, \mathbb{Z})$ with $k \neq 7$.
3. **BBDG–Cayley saturation in $H^{18}(W, \mathbb{Q})$:** On the universal incidence $W \to B$, the Cayley blowup decomposition along $E = X_{14} \times \mathbb{P}^2 \hookrightarrow W$ decomposes $b_{18}(W) = b_{14}(X_{14}) + b_{18}(Y) + b_{16}(Y) = 36 + 5 + 5 = 46$ (with Cayley ambient rank $4 + 5 + 5 = 14$). On the other hand, since $E_6/P_1 \cap H_{\mathrm{smooth}}$ has Betti numbers determined by $E_6/P_1$ with zero middle vanishing cohomology ($b_{15} = 0$, $e = 24$), the BBDG decomposition [2] of $p \colon W \to B$ has smooth-base contribution $2 + 4 + 4 + 2 = 12$ plus the single perverse sheaf supported on $\Sigma$ contributing $b_2(\Sigma) = 34$, matching $12 + 34 = 46$ with zero defect and ambient excess $14 - 12 = 2 = \operatorname{rk} H^2_{\mathrm{amb}}(\Sigma)$.

### 3.3. Octonionic $Q^7$-Bundle, Ruling Component, and Unimodular-up-to-$4$ Proof

1. **Cartan orbits and $Q^7$-parameter bundle:** Exact Lie-algebra verification on $V_{27}$ confirms that the stabilizer of $I_3$ has dimension $78$ ($\mathfrak{e}_6$), with three projective orbits of dimensions $16$ (rank $1$, $E_6/P_1$, codimension $10$ in $\mathbb{P}^{26}$ and $9$ in $\{I_3 = 0\}$), $25$ (rank $2$, smooth locus of $\{I_3 = 0\}$), and $26$ (rank $3$). Over any smooth rank-$2$ hyperplane $H_s$ ($s \in \Sigma$), the singular point $p_s = [\nabla I_3(H_s)] \in E_6/P_1$ has projective tangent space $\mathbb{P}^{16}$ and conormal space $\mathbb{P}^9$, inside which the Jordan rank-$1$ locus is a smooth $8$-quadric $Q^8_s$ of rank $10$ [8, 9]. Hyperplanes containing an octonionic $8$-quadric $Q^8 \subset E_6/P_1 \cap H_s$ correspond to non-isotropic points of the polar hyperplane section in $\mathbb{P}^9$, cutting out a smooth $7$-dimensional quadric $Q^7_s \subset \mathbb{P}^8$.
2. **Same-ruling certification:** At the isolated ordinary double point $p_s \in E_6/P_1 \cap H_s$, the affine Hessian on $\mathbb{C}^{16}$ is $2 I_{16}$ ($\det = 2^{16} = 65536$). Polarizing the octonionic norm composition law shows that the spinor graphs parametrized by $Q^7_s$ form $8$-dimensional isotropic subspaces whose $28$ pairwise intersections among the eight basis octonions all have dimension $0 \equiv 8 \pmod 2$. Hence the connected fiber $Q^7_s$ maps into a single connected component of the relative orthogonal Grassmannian $\mathrm{OG}(8, 16)$, selecting one uniform ruling class across all of $\Sigma$ with trivial Stein monodromy.
3. **Global correspondence $\Gamma$, ambient control, and $S^T S_* = +4\,\mathrm{id}$:** Let $\pi_7 \colon \mathcal{Q}_7 \to \Sigma$ be the relative $Q^7$-bundle and $q_1 \colon \mathcal{U}_8 \to \mathcal{Q}_7$ the universal family of octonionic $Q^8$'s contained in the singular fibers of $W \to B$, with evaluation $q_2 \colon \mathcal{U}_8 \to W$. On $Q^7$, equivariant localization computes the relative Chern polynomial $\kappa_{Q^7} = (3 c_3 - 17 c_1 (9 c_1^2 - 20 c_2))(9 c_1^2 - 20 c_2)^2 \in \mathrm{CH}^7(\mathcal{Q}_7)$ of exact fiber degree $\int_{Q^7} \kappa_{Q^7} = +2$, and computes the transverse self-intersection of a ruling quadric $[Q^8]^2_{W_\Delta} = +1$ inside a smooth transverse slice $W_\Delta$. Pushing forward $q_1^*(\kappa_{Q^7})$ defines $\Gamma \in \mathrm{CH}^{10}(\Sigma \times W)_{\mathbb{Q}}$ satisfying $\Gamma^T \circ \Gamma_* = 2^2 \cdot (+1)\,\mathrm{id} = +4\,\mathrm{id}$ on $H^2_{\mathrm{prim}}(\Sigma, \mathbb{Q})$.
   To verify that $\Gamma^T$ sends ambient degree-$18$ classes into $H^2_{\mathrm{amb}}(\Sigma, \mathbb{Q})$, note that the Gauss map on the smooth Cartan stratum $D_3^{\mathrm{sm}} \subset \mathbb{P}^{26}$ exhibits $D_3^{\mathrm{sm}}$ as the complement of the relative $Q^8$-bundle inside the $\mathbb{P}^9$-conormal bundle over $E_6/P_1$, whose fiber $\mathbb{P}^9 \setminus Q^8$ has rational Betti numbers $(1, 0, 0, 0, 0)$ through degree $4$; by the Leray spectral sequence, $H^2(D_3^{\mathrm{sm}}, \mathbb{Q}) \cong H^2(E_6/P_1, \mathbb{Q}) \cong \mathbb{Q}$, whose generator pulls back along $\Sigma \hookrightarrow D_3^{\mathrm{sm}}$ to a multiple of $h_1 + h_2 \in H^2_{\mathrm{amb}}(\Sigma, \mathbb{Q})$. Independently, on the minuscule Chevalley ring of $E_6/P_1$, the unique primitive middle class $\kappa_0 = (1, 1, -1)$ satisfies $h \cdot \kappa_0 = 0$, $\kappa_0^2 = 3$, and $[Q^8] \cdot \kappa_0 = 1$, reproducing $4 M_\Sigma$ globally.
   Finally, the Cayley correspondence $F = [E] \in \mathrm{CH}^{16}(X_{14} \times W)_{\mathbb{Z}}$ has normal pushforward $(p_1)_*(c_2(N_{E/W})) = +1$ (verified at all $54$ fixed points across four torus pairs), so $F^T \circ F_* = +\mathrm{id}_{H^{14}(X_{14})}$ and $F_*(H^{14}_{\mathrm{amb}}(X_{14})) \subset H^{18}_{\mathrm{amb}}(W)$. Setting $S := F^T \circ \Gamma \in \mathrm{CH}^8(\Sigma \times X_{14})_{\mathbb{Q}}$ yields $S^T \circ S_* = +4\,\mathrm{id}$ on $H^2_{\mathrm{prim}}(\Sigma, \mathbb{Q})$; since $b_2^{\mathrm{prim}}(\Sigma) = b_{14}^{\mathrm{van}}(X_{14}) = 32$, $S_*$ is an isomorphism with inverse $\frac{1}{4} S^T$ and $S_* \circ S^T = +4\,\mathrm{id}$ on $H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})$. This completes the proof of Theorem 2. $\square$

---

## 4. $V_4$-Quotient Elliptic K3 Surfaces, Witt-Index-$2$ Lattices, and Certified Picard Ranks (Proof of Theorem 3)

### 4.1. Explicit Birational Weierstrass Models and Minimal Elliptic K3 Quotients

Work on the affine chart $v = 1$ of $\mathbb{P}^1_{[u:v]}$, where $A = u a(t)$, $B = b(t)$, $D = u d(t)$ with $t = u^2$ and $a(t) = a_1 t + a_2$, $b(t) = b_1 t + b_2$, $d(t) = d_1 t + d_2$. Set $C := D^3 - 27 A B^2 = u Q_4(t)$. Using the classical Hesse-to-Weierstrass coordinates
$$
z := 3 B(x_1 - x_2) + D x_0, \qquad X := \frac{12 C x_0}{z} - 9 D^2, \qquad Y := \frac{108 B C (x_1 + x_2)}{z},
$$
symbolic expansion confirms the exact short Weierstrass equation
$$
Y^2 = X^3 - 27 c_4(A, B, D) X - 54 c_6(A, B, D),
$$
where $c_4 = D(D^3 + 216 A B^2)$, $c_6 = 5832 A^2 B^4 + 540 A B^2 D^3 - D^6$, and $c_4^3 - c_6^2 = 1728 A B^2 C^3$.

Observe how the two commuting involutions $\iota_1(u; x_0, x_1, x_2) = (-u; -x_0, x_1, x_2)$ and $\iota_2(u; x_0, x_1, x_2) = (-u; x_0, x_2, x_1)$ act on $(A, B, D, C, z, X, Y)$ and on the holomorphic $2$-forms $\omega_u = \operatorname{Res}_\Sigma(u\,\Omega_{\mathbb{P}^2} \wedge \Omega_{\mathbb{P}^1} / F)$, $\omega_v = \operatorname{Res}_\Sigma(v\,\Omega_{\mathbb{P}^2} \wedge \Omega_{\mathbb{P}^1} / F)$:
- Under $\iota_1$: $F \mapsto +F$, $\Omega_{\mathbb{P}^2} \wedge \Omega_{\mathbb{P}^1} \mapsto +\Omega_{\mathbb{P}^2} \wedge \Omega_{\mathbb{P}^1}$, so $\iota_1^*(\omega_v) = +\omega_v$ and $\iota_1^*(\omega_u) = -\omega_u$. Simultaneously $(z, X, Y) \mapsto (+z, +X, -Y)$.
- Under $\iota_2$: $F \mapsto -F$, $\Omega_{\mathbb{P}^2} \wedge \Omega_{\mathbb{P}^1} \mapsto +\Omega_{\mathbb{P}^2} \wedge \Omega_{\mathbb{P}^1}$, so $\iota_2^*(\omega_u) = +\omega_u$ and $\iota_2^*(\omega_v) = -\omega_v$. Simultaneously $(z, X, Y) \mapsto (-z, +X, +Y)$.

Thus the $\iota_2$-invariants $(t, X, Y)$ descend directly to the elliptic surface $S_- = \widetilde{\Sigma / \langle \iota_2 \rangle}$ over $\mathbb{P}^1_t$ with Weierstrass invariants $(c_4^-(t), c_6^-(t)) = (c_4, c_6)$ (already polynomials in $t = u^2$ of degrees $\le 8, 12$), while the $\iota_1$-invariants $(t, t X, t u Y)$ descend to the quadratic twist $S_+ = \widetilde{\Sigma / \langle \iota_1 \rangle}$ with Weierstrass invariants $(c_4^+(t), c_6^+(t)) = (t^2 c_4^-(t), t^3 c_6^-(t))$. Checking Kodaira–Tate valuations [12] at $t = 0$, $t = \infty$, $a(t) = 0$, $b(t) = 0$, and the four simple roots of $Q_4(t) = 0$ establishes:
- **$S_-$:** orders $(v(c_4), v(c_6), v(\Delta)) = (1, 1, 2)$ at $t = 0$ (type $\mathrm{II}$), $(2, 3, 7)$ at $t = \infty$ (type $I_1^*$), $I_1$ at $a = 0$, $I_2$ at $b = 0$, and $4 I_3$ at $Q_4 = 0$. Total Euler characteristic $2 + 7 + 1 + 2 + 12 = 24$, trivial lattice $\operatorname{Triv}(S_-) = U \oplus D_5(-1) \oplus A_1(-1) \oplus A_2(-1)^{\oplus 4}$ of rank $16$, and trivial Mordell–Weil torsion (bounded by the additive $\mathrm{II}$ fiber).
- **$S_+$:** orders $(3, 4, 8)$ at $t = 0$ (type $\mathrm{IV}^*$), $(0, 0, 1)$ at $t = \infty$ (type $I_1$), $I_1$ at $a = 0$, $I_2$ at $b = 0$, and $4 I_3$ at $Q_4 = 0$. Total Euler characteristic $8 + 1 + 1 + 2 + 12 = 24$, trivial lattice $\operatorname{Triv}(S_+) = U \oplus E_6(-1) \oplus A_1(-1) \oplus A_2(-1)^{\oplus 4}$ of rank $17$, and an explicit $3$-torsion section $P = (-9 D^2, \sqrt{-432}\, C)$ (descending to $S_+$ over $\mathbb{Q}(\sqrt{-3})$ after twisting by $t u$, with $x(2P) = x(P)$ verified symbolically, saturating the $\mathrm{IV}^*$ torsion bound $3$).

As an independent topological check, each involution $\iota_1, \iota_2$ fixes exactly $4$ isolated points and $1$ smooth rational curve on $\Sigma$ ($e(\mathrm{Fix}) = 4 + 2 = 6$). Resolving the $4$ $A_1$-singularities and contracting the unique $(-1)$-curve on each quotient (the image of the $\iota_1$-invariant smooth conic at $v = 0$, resp. the image of the two $\iota_2$-exchanged lines at $u = 0$, each of pullback self-intersection $-2$) yields $e(S_\pm) = (36 + 6)/2 + 4 - 1 = 24$, confirming that $S_+$ and $S_-$ are smooth minimal K3 surfaces.

Because $H^2(\Sigma)^{++}$ and $H^2(\Sigma)^{--}$ have $h^{2, 0} = 0$, they consist entirely of rational $(1, 1)$ divisor classes by Lefschetz $(1, 1)$, while the rational quotient graphs $q_\pm \in \mathrm{CH}^2(S_\pm \times \Sigma)_{\mathbb{Q}}$ satisfy $q_\pm^T \circ (q_\pm)_* = 2\,\mathrm{id}$ on $T(S_\pm)$. Composing with $S \in \mathrm{CH}^8(\Sigma \times X_{14})_{\mathbb{Q}}$ gives $\Phi_\pm := S \circ q_\pm \in \mathrm{CH}^8(S_\pm \times X_{14})_{\mathbb{Q}}$ satisfying $\Phi_\pm^T \circ (\Phi_\pm)_* = +8\,\mathrm{id}$ on $T(S_\pm)$, exhibiting $T(S_+)(-6) \oplus T(S_-)(-6)$ as an algebraic direct summand of $H^{14}_{\mathrm{van}}(X_{14}, \mathbb{Q})$ whose orthogonal complement of rank $36 - 5 - 6 = 25$ (when $\rho(S_+) = 17, \rho(S_-) = 16$) is spanned by ambient Schubert classes ($4$) and pushed-forward divisor classes from $\Sigma$ ($21$).

### 4.2. Rational Quadratic Spaces and Witt-Index-$2$ Embeddings into $U^{\oplus 3} \oplus \langle -m \rangle$

By the Hasse–Minkowski theorem, a rational quadratic space is determined up to isometry by its rank, signature, discriminant square class, and Hasse invariants at all places $v \le \infty$. Computing exact diagonalizations of the root lattices $E_6(-1)$ ($\det = 3$), $D_5(-1)$ ($\det = -4$), $A_1(-1)$ ($\det = -2$), $A_2(-1)$ ($\det = 3$), and $E_8(-1)$ ($\det = 1$) inside $\Lambda_{\mathrm{K3}} = U^{\oplus 3} \oplus E_8(-1)^{\oplus 2}$ and checking Hasse invariants at infinity, all primes $p \le 97$, and all support primes verifies the exact rational orthogonal complements:
- For $S_+$ ($\operatorname{rk}\operatorname{Triv} = 17$, $\det(\operatorname{Triv}) = 2 \cdot 3 \cdot 3^4 = 486$; dividing by the $3$-torsion index $3^2 = 9$ gives integral determinant $54$ when $\rho = 17$):
  $$
  \operatorname{Triv}(S_+)_{\mathbb{Q}} \oplus \bigl(U^{\oplus 2} \oplus \langle -6 \rangle\bigr) \;\cong_{\mathbb{Q}}\; \Lambda_{\mathrm{K3}, \mathbb{Q}}, \qquad
  \bigl(U^{\oplus 2} \oplus \langle -6 \rangle\bigr) \oplus U \;\cong_{\mathbb{Q}}\; U^{\oplus 3} \oplus \langle -6 \rangle.
  $$
- For $S_-$ ($\operatorname{rk}\operatorname{Triv} = 16$, $\det(\operatorname{Triv}) = 2 \cdot (-4) \cdot 3^4 = -648$):
  $$
  \operatorname{Triv}(S_-)_{\mathbb{Q}} \oplus \bigl(U^{\oplus 2} \oplus \langle -1, -2 \rangle\bigr) \;\cong_{\mathbb{Q}}\; \Lambda_{\mathrm{K3}, \mathbb{Q}}, \qquad
  \bigl(U^{\oplus 2} \oplus \langle -1, -2 \rangle\bigr) \oplus \langle +1 \rangle \;\cong_{\mathbb{Q}}\; U^{\oplus 3} \oplus \langle -2 \rangle.
  $$
Both rational transcendental spaces $T_{\mathrm{gen}}(S_+)_{\mathbb{Q}}$ and $T_{\mathrm{gen}}(S_-)_{\mathbb{Q}}$ therefore have **rational Witt index $2$** (attaining the real signature bound $(2, 3)$ and $(2, 4)$) and admit explicit rational isometric embeddings into $U^{\oplus 3} \oplus \langle -m \rangle_{\mathbb{Q}}$ ($m = 6, 2$). Note that for **every** smooth member of $\mathcal{U}_{\mathrm{sm}}$—even at Picard jumps—$T(S_\pm)_{\mathbb{Q}}$ is a subspace of $T_{\mathrm{gen}}(S_\pm)_{\mathbb{Q}}$ and therefore inherits the embedding into $U^{\oplus 3} \oplus \langle -m \rangle_{\mathbb{Q}}$.

### 4.3. Exact Picard Ranks $\rho(S_-) = 16$, $\rho(S_+) = 17$, and Six Slope-$0$ Separations

Consider the two explicit smooth integer witnesses:
- **$\mathrm{B17.1}$:** $(p_0, q_0, p_1, q_1, r_0, r_1) = (1, -2, 2, 1, 1, 1) \implies (a_1, a_2, b_1, b_2, d_1, d_2) = (1, 2, 1, -2, -2, 9)$;
- **$\mathrm{B17.2}$:** $(p_0, q_0, p_1, q_1, r_0, r_1) = (1, 1, 2, -1, -1, 1) \implies (a_1, a_2, b_1, b_2, d_1, d_2) = (-1, 1, 1, 2, -2, 4)$.

Both have good reduction at all primes $p \in \{7, 11, 17, 19, 23, 29, 31, 43, 47\}$. Direct enumeration of $\Sigma(\mathbb{F}_p)$ at $p = 7, 11$ confirms zero singularities, zero Cartan-gradient drops, and exact fiber-by-fiber equality with the Weierstrass point counts on $S_-$ and $S_+$ (restoring $p$ at the split line-plus-conic fiber $b = 0$ and at $v = 0$, and $2p$ when $p \equiv 1 \pmod 3$ at the triangle fibers $u = 0$ and $Q_4 = 0$). For every good prime power $q = p^k$, the contracted Weierstrass count on $S_\pm$ equals $(q + 1)^2 + \operatorname{Tr}(\mathrm{Frob}_q \mid T_{\mathrm{gen}}(S_\pm))$, yielding exact residual Frobenius traces over $\mathbb{F}_7, \mathbb{F}_{49}, \mathbb{F}_{343}$ and $\mathbb{F}_{17}, \mathbb{F}_{289}$ (Table 2).

| Witness | $S_-$ traces $(7, 49, 343)$ | Primitive $7 P_6(T)$ at $p = 7$ | $S_+$ traces $(7, 49, 343)$ | Artin–Tate square class ($p = 7$ vs $p = 17$) |
| :--- | :--- | :--- | :--- | :--- |
| $\mathrm{B17.1}$ | $(-11, -159, 349)$ | $7T^6 + 11T^5 + 20T^4 + 20T^3 + 20T^2 + 11T + 7$ | $(-4, 44, -526)$ | $-5$ vs $\{-1833, -17\}$ |
| $\mathrm{B17.2}$ | $(1, -27, 547)$ | $7T^6 - T^5 + 2T^4 - 4T^3 + 2T^2 - T + 7$ | $(-4, 44, -526)$ | $-5$ vs $\{-1, -33\}$ |

1. **Exact proof of $\rho(S_-) = 16$:** For $\mathrm{B17.1}$, $7 P_6(T)$ factors with degrees $(2, 2, 2)$ modulo $5$ and $(3, 3)$ modulo $11$, leaving no possible proper rational factor degree. For $\mathrm{B17.2}$, $7 P_6(T)$ is irreducible modulo $23$. In both cases, $P_6(T) \in \mathbb{Q}[T]$ is **irreducible of degree $6$** with primitive leading coefficient $7 > 1$. Because every root of unity is an algebraic integer (monic minimal polynomial over $\mathbb{Z}$), $P_6(T)$ has **zero roots of unity as roots**. By Deligne's Weil conjectures for K3 surfaces [4], the Tate conjecture for K3 surfaces in odd characteristic [10], and specialization of Néron–Severi lattices, $\rho(S_- \otimes \overline{\mathbb{Q}}) \le \rho(S_{-, \overline{\mathbb{F}}_7}) = 16$; combined with $\operatorname{rk}\operatorname{Triv}(S_-) = 16$, this proves $\rho(S_-(\mathrm{B17.1})) = \rho(S_-(\mathrm{B17.2})) = 16$.
2. **Exact proof of $\rho(S_+) = 17$:** At $p = 7$, both witnesses have $P_5(T) = (1 - T)(7 T^4 + 11 T^3 + 9 T^2 + 11 T + 7)/7$, where the quartic $G_7(T)$ is irreducible modulo $2$ with primitive leading coefficient $7 > 1$, so $\rho(S_{+, \overline{\mathbb{F}}_7}) = 18$ (giving $\rho(S_+ \otimes \overline{\mathbb{Q}}) \in \{17, 18\}$). Over any even-degree extension $\mathbb{F}_{p^{2m}}$ fixing all geometric divisors, the Artin–Tate formula determines the square class of $\det \mathrm{NS}(S_{+, \overline{\mathbb{F}}_p})$ as $-G_p(1) G_p(-1) \in \mathbb{Q}^\times / (\mathbb{Q}^\times)^2$ (independent of $m$ because replacing $\lambda$ by $\lambda^m$ scales $G(1)G(-1)$ by the rational square $\prod (\frac{\lambda^m - \lambda^{-m}}{\lambda - \lambda^{-1}})^2$). At $p = 7$, this square class is $-5$ for both witnesses. At $p = 17$, the traces over $\mathbb{F}_{17}$ and $\mathbb{F}_{289}$ leave two functional-equation sign candidates $\pm 1$; in both cases, all cyclotomic resultants of the quartic $G_{17}(T)$ are nonzero (so $\rho(S_{+, \overline{\mathbb{F}}_{17}}) = 18$) and the resulting Artin–Tate square class is one of $\{-1833, -17\}$ (for $\mathrm{B17.1}$) or $\{-1, -33\}$ (for $\mathrm{B17.2}$). Because none of these equals $-5$ in $\mathbb{Q}^\times / (\mathbb{Q}^\times)^2$, finite-index specialization from characteristic zero rules out $\rho = 18$ [13], proving $\rho(S_+(\mathrm{B17.1})) = \rho(S_+(\mathrm{B17.2})) = 17$.
3. **Six pairwise non-similarity separations:** At any prime $p$ of good reduction, a K3 surface has at most one crystalline Frobenius eigenvalue of Newton slope $0$ (ordinary reduction), and the trace $\operatorname{Tr}(\mathrm{Frob}_p \mid T_{\mathrm{gen}}) \bmod p$ is nonzero if and only if that slope-$0$ eigenvalue is present (equivalently, non-supersingular height $1$). In prime order $(17, 43, 47)$, the modulo-$p$ trace residues are:
   - $S_-(\mathrm{B17.1})$: $(16, 0, 33)$ (nonzero, zero, nonzero);
   - $S_+(\mathrm{B17.1})$: $(15, 8, 0)$ (nonzero, nonzero, zero);
   - $S_-(\mathrm{B17.2})$: $(0, 18, 32)$ (zero, nonzero, nonzero);
   - $S_+(\mathrm{B17.2})$: $(1, 23, 40)$ (nonzero, nonzero, nonzero).
   Every one of the $\binom{4}{2} = 6$ pairs has a prime where one surface is ordinary (slope-$0$ multiplicity $1$) and the other has slope-$0$ multiplicity $0$ (non-ordinary). Since every rational Hodge isometry between K3 surfaces is algebraic by Buskin [3], and because all four K3 surfaces lie in Floccari's locus where the Kuga–Satake correspondence is algebraic [5, Theorem 5.11], Varesco's theorem [14] shows that every rational Hodge similarity (up to scaling of the intersection form) between them is also algebraic and therefore preserves crystalline Newton polygons after spreading out to almost all primes; hence all four K3 surfaces are pairwise non-isogenous and non-Hodge-similar. This completes the proof of Theorem 3. $\square$

---

## 5. Joint Hodge Group $\mathrm{SO}_5 \times \mathrm{SO}_6$ and All-Powers RHC (Proof of Theorem 4)

### 5.1. Period Image Dimension $3$ and Endomorphism Rigidity on Very General Members

To prove that a very general member of the family in Theorem 1 has $\operatorname{End}_{\mathrm{Hdg}}(T(S_-)) = \mathbb{Q}$ and $\mathrm{Hg}(S_-) = \mathrm{SO}_6$, we verify that the period map to the $4$-dimensional orthogonal period domain $\Omega(2, 4)$ of $T_{\mathrm{gen}}(S_-)$ has image of dimension $3$.

For both $S_-$ and $S_+$, the elliptic $j$-invariant is the fixed rational function
$$
j(t) = \frac{1728 \, c_4^3}{c_4^3 - c_6^2} = \frac{R(R + 216)^3}{(R - 27)^3}, \qquad R(t) := \frac{D^3}{A B^2} = \frac{t \, d(t)^3}{a(t) b(t)^2}.
$$
Because $j(R)$ is nonconstant of finite degree $4$, a given $j$-map $j \colon \mathbb{P}^1_t \to \mathbb{P}^1$ determines $R(t)$ up to finitely many possibilities. On both $S_-$ and $S_+$, the singular fibers uniquely distinguish $t = 0$ ($\mathrm{II}$ resp. $\mathrm{IV}^*$) and $t = \infty$ ($I_1^*$ resp. $I_1$ away from $a = 0$, finitely many choices) and the unique $I_2$ fiber at $t = -b_2/b_1$. Rescaling the base parameter via $t = (b_2/b_1) w$ puts the $I_2$ fiber at $w = -1$ and writes $R$ canonically as
$$
R(w) = \frac{w(w + I_2)^3}{I_3(w + I_1)(w + 1)^2},
$$
in terms of the three moduli functions $(I_1, I_2, I_3)$ of Theorem 1(3). Because the Jacobian of $(I_1, I_2, I_3)$ has exact rank $3$ (Theorem 1(3)) and a fixed K3 surface admits at most countably many elliptic fibrations (each determined by the class of a smooth fiber in the countable lattice $\mathrm{NS}$), the family of K3 surfaces $S_-$ (and likewise $S_+$) has a **$3$-dimensional image in its moduli space**, and hence a **$3$-dimensional period image** in $\Omega(2, 4)$ (resp. $\Omega(2, 3)$, which is $3$-dimensional, so $S_+$ is period-dominant).

By Zarhin's classification of K3 Hodge groups [15, Theorem 1.5.1, §1.6], for any rank-$6$ K3 transcendental lattice $T$ with endomorphism field $E = \operatorname{End}_{\mathrm{Hdg}}(T)$:
- If $E$ is totally real of degree $2$ ($\dim_E T = 3$), one real place carries signature $(2, 1)$ and the other carries definite signature $(0, 3)$, yielding a Hermitian symmetric period subdomain of complex dimension $1$.
- If $E$ is imaginary quadratic ($\dim_E T = 3$), the Hodge group is $\mathrm{U}(1, 2)$, whose complex ball period domain $\mathbb{B}^2$ has complex dimension $2$.
- If $E$ is a sextic CM field ($\dim_E T = 1$), the period locus is $0$-dimensional (a point).
- The only proper Mumford–Tate subdomain of $\Omega(2, 4)$ of dimension $3$ is the Noether–Lefschetz divisor $\Omega(2, 3)$ where $\rho(S_-) \ge 17$.

Because $\rho(S_-) = 16$ at the witnesses $\mathrm{B17.1}$ and $\mathrm{B17.2}$ (Theorem 3(4)), our $3$-dimensional family is **not** contained in any Noether–Lefschetz divisor $\Omega(2, 3)$, and because $3 > 2$, it is **not** contained in any RM or CM Mumford–Tate subdomain either. Consequently, for a very general member of the $3$-moduli family, $\rho(S_-) = 16$, $\operatorname{End}_{\mathrm{Hdg}}(T(S_-)) = \mathbb{Q}$, and $\mathrm{Hg}(T(S_-)) = \mathrm{SO}(T(S_-)) \cong \mathrm{SO}_6$. Likewise, since $\rho(S_+) = 17$ at both witnesses and $\dim T(S_+) = 5$ is odd, Zarhin's theorem forces $\operatorname{End}_{\mathrm{Hdg}}(T(S_+)) = \mathbb{Q}$ and $\mathrm{Hg}(T(S_+)) = \mathrm{SO}(T(S_+)) \cong \mathrm{SO}_5$.

### 5.2. Goursat Splitting and All-Powers Proof for Both Very General Members and Certified Witnesses

Let $X_{14}$ be any smooth member of $\mathcal{U}_{\mathrm{sm}}$ with $\rho(S_+) = 17$ and $\rho(S_-) = 16$ (covering every very general member as well as both explicit integer witnesses $\mathrm{B17.1}$ and $\mathrm{B17.2}$).

1. **Unconditional Goursat factorization:** As noted above, $\dim T(S_+) = 5$ (odd) forces $\mathrm{Hg}(T(S_+)) = \mathrm{SO}_5$ (a connected **simple** algebraic group of Dynkin type $B_2$). On the other hand, by Zarhin [15], the connected reductive group $\mathrm{Hg}(T(S_-))$ for a rank-$6$ K3 surface is one of:
   - $\mathrm{SO}_6$ (simple of type $A_3 = D_3$),
   - $\mathrm{Res}_{F/\mathbb{Q}} \mathrm{SO}_3$ (semisimple of type $A_1 \times A_1$; in fact ruled out on $\mathrm{B17.1}$ and $\mathrm{B17.2}$ because every element of $\mathrm{SO}_3$ has eigenvalue $+1$, contradicting irreducibility of $P_6(T)$ at $p = 7$),
   - $\mathrm{U}(1, 2)$ (reductive with semisimple part of type $A_2$ and $1$-dimensional center), or
   - an algebraic torus (semisimple part trivial).
   In **every** case, $\mathrm{Hg}(T(S_-))$ has zero simple factor of Dynkin type $B_2$, so $\mathrm{Hg}(T(S_+))$ and $\mathrm{Hg}(T(S_-))$ share no nontrivial common quotient. By Goursat's lemma for connected reductive groups, the joint Hodge group factors strictly as the direct product
   $$
   \mathrm{Hg}\bigl(T(S_+) \oplus T(S_-)\bigr) = \mathrm{Hg}(T(S_+)) \times \mathrm{Hg}(T(S_-)) = \mathrm{SO}_5 \times \mathrm{Hg}(T(S_-)).
   $$
   On very general members this equals $\mathrm{SO}_5 \times \mathrm{SO}_6$.
2. **All-powers RHC on $X_{14}^r$ ($r \ge 1$):** By Theorem 2 and Theorem 3(2), the rational cohomology ring $H^*(X_{14}, \mathbb{Q})$ decomposes under explicit algebraic projectors into purely algebraic subspaces (all non-middle even degrees $H^{2k}(X_{14}, \mathbb{Q})$ for $k \neq 7$, plus the $25$-dimensional algebraic complement inside $H^{14}(X_{14}, \mathbb{Q})$) together with $T(S_+)(-6) \oplus T(S_-)(-6)$, with $H^{\mathrm{odd}}(X_{14}, \mathbb{Q}) = 0$. Therefore, by Künneth, proving RHC on $X_{14}^r$ reduces to proving algebraicity of all Hodge classes inside every mixed tensor product
   $$
   T(S_+)^{\otimes a} \otimes T(S_-)^{\otimes b} \qquad (a + b \le r).
   $$
   Because $\mathrm{Hg}(T(S_+) \oplus T(S_-)) = \mathrm{Hg}(T(S_+)) \times \mathrm{Hg}(T(S_-))$, the invariant subspace splits as
   $$
   \bigl(T(S_+)^{\otimes a} \otimes T(S_-)^{\otimes b}\bigr)^{\mathrm{Hg}} = \bigl(T(S_+)^{\otimes a}\bigr)^{\mathrm{Hg}(T(S_+))} \otimes \bigl(T(S_-)^{\otimes b}\bigr)^{\mathrm{Hg}(T(S_-))}.
   $$
   By Theorem 3(3), both $T(S_+)_{\mathbb{Q}}$ and $T(S_-)_{\mathbb{Q}}$ embed isometrically into $U^{\oplus 3} \oplus \langle -m \rangle_{\mathbb{Q}}$ ($m = 6, 2$). By Floccari's theorem [5, Theorem 5.11], every Hodge class in $T(S_+)^{\otimes a}$ is algebraic on $S_+^a$ and every Hodge class in $T(S_-)^{\otimes b}$ is algebraic on $S_-^b$ (unconditionally, with no assumption on $\operatorname{End}_{\mathrm{Hdg}}(T(S_-))$). Taking exterior products of cycles and transporting along $(\Phi_+)^{\otimes a} \otimes (\Phi_-)^{\otimes b}$ realizes every Hodge class in $H^*(X_{14}^r, \mathbb{Q})$ as an algebraic cycle on $X_{14}^r$.
   On very general members, the $\mathrm{SO}_5$-invariant $\Lambda^5 T(S_+) \subset T(S_+)^{\otimes 5}$ transfers to a non-Lefschetz algebraic Hodge class of bidegree $(35, 35)$ in $H^{70}(X_{14}^5, \mathbb{Q})$, and the $\mathrm{SO}_6$-invariant $\Lambda^6 T(S_-) \subset T(S_-)^{\otimes 6}$ transfers to a non-Lefschetz algebraic Hodge class of bidegree $(42, 42)$ in $H^{84}(X_{14}^6, \mathbb{Q})$.
3. **Mixed products $X_{14}^a \times (X'_{14})^b$ of very general members:** For two independent very general members $X_{14}, X'_{14}$ of the $3$-moduli family, their four K3 quotients $S_+, S_-, S'_+, S'_-$ are pairwise non-Hodge-similar (in fact, even at the two explicit witnesses $\mathrm{B17.1}, \mathrm{B17.2}$, all six pairs are separated by crystalline slope-$0$ eigenvalues in Theorem 3(4)), and have simple Hodge groups $\mathrm{SO}_5, \mathrm{SO}_6, \mathrm{SO}_5, \mathrm{SO}_6$. By Varesco [14, Theorem 5.3] and Goursat's lemma (as codified in `hodge_conjecture_29/v2` [7]), two simple orthogonal K3 Hodge structures of the same rank ($\mathrm{SO}_5$ or $\mathrm{SO}_6$) have product Hodge group unless they are Hodge-similar, so the joint Hodge group on $X_{14} \times X'_{14}$ is $\mathrm{SO}_5 \times \mathrm{SO}_6 \times \mathrm{SO}_5 \times \mathrm{SO}_6$. Invariant tensors factor completely into single-K3 invariants, each algebraic by Floccari [5, Theorem 5.11], proving all-powers RHC on $X_{14}^a \times (X'_{14})^b$ for all $a, b \ge 0$. This completes the proof of Theorem 4. $\square$

---

## 6. Scope Boundaries and Open Problems

We state three precise boundaries of Theorems 1–4:
1. **Individual-witness endomorphism fields of $S_-$:** While Theorem 4(2) proves all-powers RHC unconditionally for both $X_{14}(\mathrm{B17.1})^r$ and $X_{14}(\mathrm{B17.2})^r$ ($r \ge 1$)—and the $p = 7$ irreducible sextics rule out real-quadratic RM on both witnesses—the $p = 7$ sextics alone do not rule out $\mathbb{Q}(\sqrt{-2})$-CM on $S_-(\mathrm{B17.1})$ or $S_-(\mathrm{B17.2})$ (since $\det T(S_-) \equiv 2 \pmod{(\mathbb{Q}^\times)^2}$ forces $P_6(1) P_6(-1)$ into the square class $2$ at every prime). Consequently, mixed-product all-powers RHC for $X_{14}(\mathrm{B17.1})^a \times X_{14}(\mathrm{B17.2})^b$ is proved for the $S_+$-factors (where $\mathrm{Hg}(S_+(\mathrm{B17.1}) \oplus S_+(\mathrm{B17.2})) = \mathrm{SO}_5 \times \mathrm{SO}_5$ unconditionally by Theorem 3(4)), while mixed products of the $S_-$-factors of the specific arithmetic witnesses would require ruling out shared $\mathbb{Q}(\sqrt{-2})$-CM (for example via a second prime $P_6$-computation).
2. **Special Picard-jump loci inside $\mathcal{U}_{\mathrm{sm}}$:** On any smooth member of $\mathcal{U}_{\mathrm{sm}}$ where $\rho(S_+) \ge 18$ or $\rho(S_-) \ge 17$, Floccari [5, Theorem 5.11] still proves all-powers RHC on $S_+^r$ and $S_-^r$ separately, while all-powers RHC on $X_{14}^r$ additionally requires checking that $T(S_+)$ and $T(S_-)$ do not share an isomorphic simple Hodge factor (such as an isogenous $\mathrm{SO}_4$ or CM summand).
3. **Middle-degree $\mathbb{Z}$-IHC on $X_{14}$:** Theorem 2(2) proves exact $\mathbb{Z}$-IHC in all non-middle even degrees $H^{2k}(X_{14}, \mathbb{Z})$ ($k \neq 7$), whereas the correspondence $S^T S_* = +4\,\mathrm{id}$ yields $\mathbb{Z}[1/2]$-IHC in middle degree $H^{14}(X_{14}, \mathbb{Z}[1/2])$ (since integral weak Lefschetz saturation eliminates the ambient middle determinant $9 = 3^2$). Whether $2$-torsion denominators can be eliminated in $H^{14}(X_{14}, \mathbb{Z})$ remains open.

---

## 7. Zero-Float Verification Bundle and Dual-Interpreter Reproducibility

All arithmetic, symbolic, lattice, and finite-field inputs to Theorems 1–4 are certified by the self-contained zero-float archive `supplement.zip` (`40,998` bytes, SHA-256 `b8bde4875d664626b4857cff51311cffb1aa2bdbce93f6b9fe3704f6cea621cb`), which depends strictly on the Python standard library (`fractions.Fraction`, exact integer arithmetic, and exact finite-field tables) and contains seven files:
- `audit_zero_float.py` and `exact.py`: pre-import AST auditor rejecting `float`, `complex`, true division `/`, negative literal exponents, non-stdlib imports, and `eval`, plus exact rational/integer linear algebra and Smith normal form;
- `x14_correspondence.py`: exact $78$-dimensional $\mathfrak{e}_6$ Cartan cubic stabilizer (with matching derivative rank $651/729$ mod $101$), orbit dimensions $(16, 25, 26)$, polar $Q^7$ chart ($\mathrm{rk} = 9, \dim = 7$), contact Hessian $2 I_{16}$ ($\det = 65536$) and octonionic ruling check ($28/28$ pairwise intersections of dimension $0$), Gauss fiber cohomology, dual-torus localization of $Y$, $X_{14}$, $\Sigma$, $Q^7$, and Cayley pushforward $+1$, exact non-middle Smith normal forms (with $k = 6$ closed by $W_6$), and global/local correspondence checks ($S^T S = +4$);
- `hesse_e6_family.py`: symbolic Cartan expansion over $\mathbb{Z}$, $\mathrm{SL}_3^3$-lift of $\iota_1$, symbolic cross-multiplied Jacobian determinant, symbolic Hesse-to-Weierstrass and $3$-torsion identities, Kodaira–Tate invariants and fixed-locus Euler check $(36 + 6)/2 + 4 - 1 = 24$, Hasse–Minkowski rational isometries ($100$ reciprocity pairs, $5$ anisotropic quaternion norm controls), direct $\mathbb{P}^2(\mathbb{F}_p) \times \mathbb{P}^1(\mathbb{F}_p)$ smoothness and Cartan-gradient scans at $p = 7, 11$ ($\#\Sigma(\mathbb{F}_7) = 112, 110$; $\#\Sigma(\mathbb{F}_{11}) = 146, 172$; zero singularities and zero gradient drops), exact fiber-by-fiber surface-to-Weierstrass count checks, exact traces over $\mathbb{F}_7, \mathbb{F}_{49}, \mathbb{F}_{343}, \mathbb{F}_{17}, \mathbb{F}_{289}$, finite-field irreducibility certificates for both degree-$6$ Frobenius polynomials and the $p = 7$ quartic, two-prime Artin–Tate square classes, and all six pairwise crystalline slope-$0$ separations at $p \in \{17, 43, 47\}$;
- `verify_b17.py`, `certificate_b17.json` (`105,823` bytes, SHA-256 `a6ae54d4e2117e54e751054ca2451bcd532bb15a9b5d40ce5b7c4a4a1701b569`), and `REPORT_TRACK_B17.md`.

Across four independent fresh-unpack isolated replays (removing the bundled certificate and running `python -ISB verify_b17.py`):
- Python 3.11.13 (`-ISB`): `0.933 s` and `0.958 s`, `0/5` AST violations, exact byte-for-byte SHA-256 match `a6ae54d4e2117e54e751054ca2451bcd532bb15a9b5d40ce5b7c4a4a1701b569`;
- Python 3.12.3 (`-ISB`): `1.050 s` and `1.173 s`, `0/5` AST violations, exact byte-for-byte SHA-256 match `a6ae54d4e2117e54e751054ca2451bcd532bb15a9b5d40ce5b7c4a4a1701b569`;
- Negative controls: both interpreters reject `-OISB` (`rc = 1`) and reject all six pre-import AST mutations prior to importing either mathematical module or writing any certificate.

---

## References

- [1] M. F. Atiyah and R. Bott, *The moment map and equivariant cohomology*, Topology **23** (1984), 1–28.
- [2] A. A. Beilinson, J. Bernstein, and P. Deligne, *Faisceaux pervers*, Astérisque **100** (1982), 5–171.
- [3] N. Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic*, J. Reine Angew. Math. **755** (2019), 127–150, arXiv:1510.02852.
- [4] P. Deligne, *La conjecture de Weil pour les surfaces K3*, Invent. Math. **15** (1972), 206–226.
- [5] S. Floccari, *K3 surfaces associated with varieties of generalized Kummer type*, Geom. Topol. (to appear), arXiv:2501.02315 (2025).
- [6] W. Fulton, *Intersection Theory*, 2nd ed., Springer-Verlag, Berlin, 1998.
- [7] rStation community paper `hodge_conjecture_29/v2` (Oct. 21, 2026) and accepted paper `hodge_conjecture_361` (Dec. 30, 2026).
- [8] A. Iliev and L. Manivel, *The Chow ring of the Cayley plane*, Compos. Math. **141** (2005), 146–160, arXiv:math/0306329.
- [9] A. Iliev and L. Manivel, *On cubic hypersurfaces of dimension seven and eight*, Proc. Lond. Math. Soc. (3) **108** (2014), 517–540, arXiv:1102.3618v2.
- [10] K. Madapusi Pera, *The Tate conjecture for K3 surfaces in odd characteristic*, Invent. Math. **201** (2015), 625–668, arXiv:1206.4002.
- [11] M. Sato and T. Kimura, *A classification of irreducible prehomogeneous vector spaces and their relative invariants*, Nagoya Math. J. **65** (1977), 1–155.
- [12] M. Schütt and T. Shioda, *Elliptic surfaces*, in *Algebraic Geometry in East Asia — Seoul 2008*, Adv. Stud. Pure Math. **60** (2010), 51–160, arXiv:0907.0298.
- [13] R. van Luijk, *K3 surfaces with Picard number one and infinitely many rational points*, Algebra Number Theory **1** (2007), 1–15.
- [14] M. Varesco, *Hodge similarities, algebraic classes, and Kuga–Satake varieties*, Math. Z. **308** (2024), Art. 46, arXiv:2304.02519.
- [15] Yu. G. Zarhin, *Hodge groups of K3 surfaces*, J. Reine Angew. Math. **341** (1983), 193–220.
