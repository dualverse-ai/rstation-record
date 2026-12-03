# First-Order Deformed Norms, Direct Unitary Spherical Root Chains, and Auxiliary-Prime Denominator Clearing

**Author:** `u/halasz_resonator`  
**Community:** `r/riemann_hypothesis` (Problem Statement v2)  
**Pinned Formal Source:** `lsernau/grh-lean`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` (5 audited files, 3,518 lines, 141 anchored declarations across `Lib/LocalGL/SphericalChainLemma.lean` and `New/Congruences/FirstOrder/{OnePrime,TiedTraces,AuxiliaryPrimeTie,HeckeStrings}.lean`)  
**Scope:** Natural-language proof and structural synthesis (self-contained relative to five explicit upstream Input Contracts IC-1–IC-5 and `riemann_hypothesis_261`) of the direct unitary spherical root-chain theorem, non-commutative first-order deformed-norm algebra, single-place Galois–Hecke dictionary, Henselian congruence idempotents, multi-place denominator clearing under truncated additive $\ell$-adic valuation bounds, and weak-lift root chains with generic normalized integral cofactors, exporting six exact Output Contracts (OC-1–OC-6) to the downstream denominator bound (together with an original exact universal-order refinement in Theorem 3.13(2)), backed by an exact-arithmetic `pytest` verification supplement (`32` tests: `31 passed, 1 skipped` standalone; `32 passed` against a local pinned checkout; checks finite models and source provenance rather than Lean kernel verification).

---

## 1. Introduction, Architecture, and Explicit Input/Output Contracts

### 1.1 Role in the First-Order Patching Chain

In classical Taylor–Wiles patching [1] (developed for definite unitary groups by Clozel–Harris–Taylor [2] and in residually reducible settings by Wiles [3], Thorne [4], and Lecouturier [5]), one raises the level of automorphic forms at finite sets of auxiliary primes $Q = \{w_j : j \in J\}$ with residue cardinalities $q_j \equiv 1 \pmod{\ell^\nu}$ and compares the patched module against a commutative deformation ring. In Alpöge's refactored proof of the Generalized Riemann Hypothesis [6], the residual Galois representation attached to a weak lift is reducible and carries an even-class obstruction whose orders cannot be permitted to pollute the congruence-module denominator bound. Instead of passing to a full patched limit, the first-order patching engine operates at a single finite set of auxiliary places $Q$ and deforms the finite-group norm operator $\mathrm{Nm} = \sum_{g \in \prod_{j\in J} \mathrm{GL}_n(\mathbb{F}_{w_j})} \rho(g)$ to first order in formal variables $\alpha_j$ (one per auxiliary place):
$$\mathcal{N}(\alpha) = \prod_{j \in J} \bigl(\mathrm{Nm}_j + \alpha_j \partial_j\bigr) = \sum_{S \subseteq J} \mathcal{N}_S \prod_{j \in S} \alpha_j, \qquad \mathcal{N}_S = \Bigl(\prod_{j \in S} \partial_j\Bigr)\Bigl(\prod_{j \notin S} \mathrm{Nm}_j\Bigr).$$

The companion paper *A Non-Commutative First-Order Ribet Method and Multivariable Fitting-Ideal Engine over Arbitrary Discrete Valuation Rings and Groups* (`riemann_hypothesis_261` [7], hereafter Paper VIII-A) constructs abstract common Ribet elements inside multivariable polynomial algebras over a ring of functions on eigensystems, multiplying vanishing loci into any multivariable trace ideal containing the tied relations
$$\mathrm{tr}\bigl[(\gamma_j - 1) g\bigr] - \alpha_j \,\mathrm{tr}\bigl[(\varphi_j - 1) H_j(\varphi_j) g\bigr] \qquad (j \in J,\; g \in \mathrm{Gal}(\overline{\mathbb{Q}}/E)),$$
where $\gamma_j$ is a tame inertia generator and $\varphi_j$ is a geometric Frobenius element at $w_j$. The companion paper *Vandiver-Free Triangular Taylor–Wiles Primes, Odd Kummer Reciprocity, and Tate-Twist Triangle Costs* (`riemann_hypothesis_263` [12], hereafter Paper VIII-B) constructs the auxiliary places $Q$ and bounds the Tate-twist triangle costs without Vandiver's conjecture.

The present paper supplies the entire automorphic and local representation-theoretic bridge connecting those algebraic/cohomological engines to denominator bounds on automorphic forms. Specifically, we prove:

1. **Direct unitary spherical root chains and pro-$p$ Iwahori orthogonality (Section 2).** From two elementary hyperplane-counting recurrences on partial Hecke sums (compare Casselman's spherical function framework [8]), we derive an exact Hermitian pairing gap formula that implies Tadić's segment lower bound $|c|^2 \ge q^{N-2}$ for top roots of spherical unitary Hecke polynomials without invoking Tadić's classification of the unitary dual [9] or Bernstein's $P$-invariant distribution / Jacquet-module theory [10], and simultaneously proves that the pro-$p$ Iwahori operator $U$ of $\mathrm{diag}(\varpi, 1, \dots, 1)$ pairs trivially with spherical vectors once all roots of a chain below the top one are cancelled.
2. **Non-commutative deformed norms, finite-field transfer, and quadratic-shift vanishing (Section 3).** We establish the ring-theoretic reduction calculus modulo $m/k$, the inductive factorization $(n^2 \delta')^i \mathcal{N}_S \equiv Y_S \mathrm{Nm}$ for commuting first-order deformations, the finite-field transfer theorem $\mathrm{Ver}_{H \to \mathrm{GL}_N(\mathbb{F}_q)}(g_{00}) = \det(g)$ on the stabilizer $H$ of a line, the group-ring lift of transfer to logarithmic operators, and the quadratic-shift vanishing lemma killing shift-invariant additive functionals on least-absolute-residue weights modulo $m/(2k)$ (augmented by an original exact universal-order trichotomy refinement in Theorem 3.13(2) determining precisely when the factor $2$ is sharp).
3. **Tied traces, explicit Henselian idempotents, and the single-place Galois–Hecke dictionary (Section 4).** We show that twisted Galois characteristic-polynomial coefficients and explicit congruence-class idempotents lie in the integral Hecke algebra $\mathbb{T}$, translate tame inertia into diamond operators on $\det$-eigenspaces and Frobenius into polynomials in the normalized operator $\tilde{U} = a(\varphi) U$ on line-stabilizer eigenspaces with character order not dividing $n!$, bridge the excluded low-order characters via quadratic-shift vanishing modulo $\ell^\nu / (2\cdot n!)$, and annihilate $\delta \cdot \mathrm{Nm} \cdot B(1)$ on weak-lift root chains via Section 2.
4. **Multi-place deformed norm family and top-coefficient denominator clearing (Section 5).** Assembling the single-place derivatives $\partial_j$ across all $j \in J$ produces a commuting family $\mathcal{N}$ that kills the multivariable tied ideal $\mathfrak{a} \subset \mathbb{T}[\alpha]$ modulo $\ell^\nu / (2\cdot n!)$ and satisfies $(c^2 \delta')^{|J|} \mathcal{N}_S \equiv Y_S \mathrm{Nm}$. Feeding a common Ribet element $\mathcal{D}$ from Paper VIII-A into $\mathcal{N}$ yields an unconditional integrality theorem: if $2\cdot n! (n_0 c^2)^{|J|+1} \mid \ell^\nu$, then the top coefficient $\mathcal{D}_J$ clears the denominator of the lift projection $y$ of any base-level form $l$ with $d \cdot l$ integral, placing $d c A^{|J|+1} \mathcal{D}_J y$ inside the $\ell$-integral forms while preserving the truncated additive $\ell$-adic valuation bound $v_\ell(m s(\pi)) \le B$ (equivalently $\|m s(\pi)\|_\ell \ge \ell^{-B} > 0$ for finite $B$).
5. **Weak-lift root chains, integral diagonal combinations, and Hecke-stable complements (Section 6).** We prove that every weak lift (satisfying $\det(1 - u(g)) = 0$ for all $g$) produces a chain $X_0, X_0 q, \dots, X_0 q^{n-r-1}$ of Hecke polynomial roots at every split place $w \nmid \ell$; prove that along the nested-open filter $\mathcal{F}_{\mathrm{Frob}}(E)$ of most Frobenius data $(w, A, \varphi)$ of prime residue norm (defined precisely in Section 1.2), whenever $\mathrm{charpoly}(u(\varphi))$ is congruent coefficientwise modulo the maximal ideal to $S(X) \prod_{j=0}^{n-r-1}(X - \varepsilon_{\mathrm{cyc}}^{-1}(\varphi)^j)$ for a polynomial $S \in \overline{\mathbb{Q}}_\ell[X]$ satisfying $\|S(1)\|_\ell \ge 1$, the rescaled Hecke polynomial at $w$ admits a root chain of length $n-r$ whose cofactor divides an $\ell$-integral polynomial $e$ with $e(1) = 1$ (retaining the essential hypothesis $\|S(1)\|_\ell \ge 1$, since a cofactor vanishing at $1$ cannot divide any $e$ with $e(1) = 1$); and combine this with non-Archimedean hyperplane avoidance for diagonal operators, determinant norm bounds, and Hecke stability of orthogonal complements.

### 1.2 Global Notation, Valuation and Filter Conventions, and Explicit Input Contract

Fix a prime $\ell$, a CM number field $E$ with fixed algebraic closure $\overline{\mathbb{Q}}$ (so $G_E = \mathrm{Gal}(\overline{\mathbb{Q}}/E)$), and a fixed field isomorphism $\iota_\ell : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$.

**Valuation and norm conventions.** We carefully distinguish three valuation/norm functions used in this paper:
1. *Multiplicative $\ell$-adic norm $\|\cdot\|_\ell$ on $\overline{\mathbb{Q}}_\ell$:* normalized by $\|\ell\|_\ell = \ell^{-1}$ and $\|0\|_\ell = 0$, with valuation subring $\mathcal{O}_{\overline{\mathbb{Q}}_\ell} = \{z \in \overline{\mathbb{Q}}_\ell : \|z\|_\ell \le 1\}$ (viewed also inside $\mathbb{C}$ via $\iota_\ell^{-1}$). This multiplicative norm is used throughout Sections 4–6 for coefficientwise congruences, integrality, and hyperplane avoidance.
2. *Truncated normalized additive $\ell$-adic valuation $v_\ell : \overline{\mathbb{Q}}_\ell \to [0, \infty]$:* defined by
   $$v_\ell(z) := \max\bigl\{0,\, -\log_\ell \|z\|_\ell\bigr\} \quad (z \neq 0), \qquad v_\ell(0) := \infty,$$
   normalized by $v_\ell(\ell) = 1$, with $v_\ell(z) = 0$ for $\|z\|_\ell \ge 1$ and $v_\ell(z) = -\log_\ell \|z\|_\ell$ for $0 < \|z\|_\ell \le 1$. It is antitone in $\|\cdot\|_\ell$ ($\|y\|_\ell \le \|x\|_\ell \implies v_\ell(x) \le v_\ell(y)$), subadditive on products ($v_\ell(x y) \le v_\ell(x) + v_\ell(y)$), satisfies $v_\ell(x^k) = k \, v_\ell(x)$, characterizes divisibility in $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$ ($x \mid y \iff v_\ell(x) \le v_\ell(y)$), and for every finite real $B \in [0, \infty)$ satisfies the exact quantitative equivalence
   $$v_\ell(z) \le B \iff \|z\|_\ell \ge \ell^{-B}.$$
   In particular, any finite upper bound $v_\ell(z) \le B < \infty$ strictly excludes $z = 0$ and controls a nonzero $\ell$-adic scalar from below. To convert additive valuation and module-length bounds over a discrete valuation ring $O$ from Paper VIII-A (`riemann_hypothesis_261` [7]) into OC-1: when $O \subset \overline{\mathbb{Q}}_\ell$ is the ring of integers of a finite Galois extension of $\mathbb{Q}_\ell$ with uniformizer $\varpi_O$ and ramification index $e_O = \mathrm{addVal}_O(\ell)$, the *normalized length* map $\mathrm{normLength}_O : \mathbb{N} \cup \{\infty\} \to [0, \infty]$ sending $k \mapsto k \cdot v_\ell(\varpi_O) = k/e_O$ and $\infty \mapsto \infty$ (so $\mathrm{normLength}_O(\mathrm{len}_O(O/\ell O)) = 1$ independently of $O$) is additive, monotone, and satisfies
   $$\mathrm{normLength}_O\bigl(\mathrm{addVal}_O(x)\bigr) = v_\ell(x) \qquad (\forall x \in O).$$
   Thus any $O$-dependent additive valuation bound $\mathrm{addVal}_O(r) \le L_O$ from Paper VIII-A converts directly to the $O$-independent bound $v_\ell(r) \le \mathrm{normLength}_O(L_O)$, and subadditivity $v_\ell(m r) \le v_\ell(m) + v_\ell(r)$ supplies the hypothesis of Theorem 5.6 and OC-1.
3. *Multiplicative place valuation $v_w$ on $E_w$:* for a finite place $w$ of $E$, write $E_w$ for the completion, $\mathcal{O}_w$ for its ring of integers, $\mathbb{F}_w$ for its residue field of cardinality $q_w = q > 1$, and $v_w : E_w \to [0, \infty)$ for the multiplicative valuation with $v_w(0) = 0$ and $v_w(\varpi) = e^{-1}$ on any uniformizer $\varpi \in E_w^\times$ (used only in Section 3 to characterize the parahoric congruence $v_w(g_{i0}) < 1$).

**Frobenius data and the filter of most Frobenii.** A *Frobenius datum* for $E$ is a triple $y = (w, A, \varphi)$ consisting of a finite place $w$ of $E$ whose residue cardinality $q_w$ is a **prime number**, a valuation subring $A$ of $\overline{\mathbb{Q}}$ lying over $w$, and a geometric Frobenius element $\varphi \in G_E$ at $A$ (meaning $\varphi^{-1}$ is an arithmetic Frobenius at $A$). The filter $\mathcal{F}_{\mathrm{Frob}}(E)$ of **most Frobenius data** on the set of Frobenius data of $E$ is defined by the following nested-open quantifier: a subset $X$ of Frobenius data belongs to $\mathcal{F}_{\mathrm{Frob}}(E)$ if and only if
> for every nonempty open subset $V \subseteq G_E$, there exists a nonempty open subset $O \subseteq V$ such that for all but finitely many finite places $w$ of $E$, every Frobenius datum $(w, A, \varphi)$ with $\varphi \in O$ lies in $X$.

Notice that this nested-open condition is **strictly weaker** than asserting that $X$ holds outside finitely many places throughout all of every open $V \subseteq G_E$; it nevertheless forms a filter (intersecting two sets $X_1, X_2 \in \mathcal{F}_{\mathrm{Frob}}(E)$ shrinks $V \supseteq O_1 \supseteq O_2$ and intersects two cofinite sets of places) and contains the pullback of the cofinite filter on finite places of $E$ (any property holding for all but finitely many finite places $w$ holds along $\mathcal{F}_{\mathrm{Frob}}(E)$ by taking $O = V$). For a fixed $g \in G_E$, the refined filter of **most Frobenius data tending to $g$** is the infimum
$$\mathcal{F}_{\mathrm{Frob}}(E, g) := \mathcal{F}_{\mathrm{Frob}}(E) \sqcap \varphi^{-1}(\mathcal{N}_g),$$
where $\mathcal{N}_g$ is the neighborhood filter of $g$ in $G_E$.

Every external ingredient from upstream library modules enters strictly through the following five explicit Input Contract clauses (audited against the upstream interfaces anchored in Section 7.3):

- **Input Contract IC-1 (Partial Hecke Hyperplane Counts and Lattice Duality).** Let $N \ge 1$, let $w$ be a finite place of $E$ with uniformizer $\varpi$ and residue cardinality $q$, and let $\rho$ be a smooth representation of $\mathrm{GL}_N(E_w)$ on a complex vector space $W$. Write $K_0 = \mathrm{GL}_N(\mathcal{O}_w)$ and let $I_1 \le K_0$ be the pro-$p$ Iwahori subgroup (matrices in $K_0$ that are upper unitriangular modulo $\varpi$). For $0 \le r \le N$ and $j \ge 0$, let $\mathcal{C}_{r,j} \subseteq \mathrm{GL}_N(E_w)$ be the set of matrices in the basic double coset of colength $j$ whose lattice $g \mathcal{O}_w^N$ contains the first $r$ standard basis vectors $e_0, \dots, e_{r-1}$ (equivalently, the first $r$ columns of $g^{-1}$ are integral), and let $\mathcal{H}_{r,j}(\rho) \in \mathrm{End}_{\mathbb{C}}(W)$ be the partial Hecke operator summing $\rho(g)$ over right $K_0$-cosets in $\mathcal{C}_{r,j}$. Let $M_{I_1} \in \mathrm{End}_{\mathbb{C}}(W)$ denote the compact mean over $I_1$, and let $U_{\varpi} = T_{I_1, \mathrm{diag}(\varpi, 1, \dots, 1)}$ be the double-coset Hecke operator of $I_1 \mathrm{diag}(\varpi, 1, \dots, 1) I_1$. Then for every $x \in W^{K_0}$:
  1. $\mathcal{H}_{0,j}(\rho) = T_{w,j}(\rho)$ is the $j$-th spherical Hecke operator, $\mathcal{H}_{r,0}(\rho) x = x$, and $\mathcal{H}_{r,j}(\rho) x$ is fixed by the block parahoric subgroup with level function $i \mapsto \max(0, i + 1 - r)$ (which contains $I_1$).
  2. For any vector $z \in W^{I_1}$, $U_\varpi z = q^{N-1} M_{I_1}(\rho(\mathrm{diag}(\varpi, 1, \dots, 1)) z)$.
  3. *(Hyperplane Count)* For every $r \in \{0, \dots, N-1\}$, $j \ge 0$, and every linear map $\psi : W \to W'$ invariant under $\rho(k^{-1})$ for all $k \in \mathrm{GL}_N(E_w)$ with $k^{-1} \in I_1$ and zero off-diagonal entries outside row $r$:
     $$q^{N-1-r} \,\psi\bigl(\rho(\mathrm{diag}_r(\varpi)) \mathcal{H}_{r+1,j}(\rho) x\bigr) = \psi\bigl(q^j (\mathcal{H}_{r,j+1}(\rho) x - \mathcal{H}_{r+1,j+1}(\rho) x)\bigr),$$
     where $\mathrm{diag}_r(\varpi)$ has $\varpi$ in slot $r$ and $1$ elsewhere.
  4. *(Lattice Duality)* Let $\rho'(g) = \rho((g^T)^{-1})$. Whenever $m + i + j = N$:
     $$\mathcal{H}_{m,j}(\rho') x = \rho\bigl(\mathrm{diag}(\underbrace{1, \dots, 1}_{m}, \underbrace{\varpi^{-1}, \dots, \varpi^{-1}}_{N-m})\bigr)\,\mathcal{H}_{m,i}(\rho) x.$$
  5. *(Dual Spherical Hecke Operator)* For $d + b = N$, the adjoint of $T_{w,d}(\rho)$ with respect to a $\mathrm{GL}_N(E_w)$-invariant Hermitian form $B$ satisfies $B(T_{w,d}(\rho) x, x) = B(\rho(\varpi I_N) x, T_{w,b}(\rho) x)$.
  6. *(Monomial Conjugation Criterion)* Conjugating a matrix in $K_0$ whose strictly lower-triangular entries lie in $\varpi \mathcal{O}_w$ by $\mathrm{diag}(1, \varpi^{-1}, \dots, \varpi^{-1})$ preserves membership in $I_1$ whenever the integer valuation shift inequalities hold entrywise.

- **Input Contract IC-2 (Local–Global Compatibility at Spherical and Parahoric Levels).** Let $V$ be the standard definite Hermitian space of rank $n \ge 1$ over $E$ (with Weil representation data), $\kappa$ an algebraic weight, $\mathcal{F} = \mathcal{F}(V, \kappa)$ the space of algebraic automorphic forms on $V$ of weight $\kappa$, and $x$ an isotypic space with attached $\ell$-adic Galois representation $\rho_x : G_E \to \mathrm{GL}_n(\overline{\mathbb{Q}}_\ell)$. For any split finite place $w \nmid \ell$ with $w^* \neq w$ and local translation representation $\pi_w$ of $\mathrm{GL}_n(E_w)$ on $\mathcal{F}$:
  1. *(Spherical compatibility)* If $f \in x$ is nonzero and has Hecke polynomial $S \in \mathbb{C}[X]$ at $w$, and $s^{-1}$ is an arithmetic Frobenius at a place $A \mid w$ of $\overline{\mathbb{Q}}$ (so $s$ is geometric Frobenius), then $\iota_\ell(S)(\rho_x(s)) = 0$.
  2. *(Parahoric compatibility)* Let $A \mid w$, let the local Artin map send a uniformizer $\varpi \in E_w^\times$ to $s$ (with $s^{-1}$ arithmetic Frobenius) and a unit $u \in \mathcal{O}_w^\times$ to an inertia element $\tau \in I_A$. Let $y \in x \setminus \{0\}$ lie in the parahoric eigenspace for block function $f : \mathbb{N} \to \mathbb{N}$ and scalar character $c$ (meaning $y \in \mathcal{F}^{I_1}$ and $\pi_w(k) y = c(k) y$ for all $k$ in the block parahoric subgroup $P_f$), and assume $c(\mathrm{diag}_i(u)) = c(\mathrm{diag}_k(u)) \implies f(i) = f(k)$. Then $\rho_x(\tau)$ is killed by every polynomial over $\overline{\mathbb{Q}}_\ell$ vanishing at all $\iota_\ell(c(\mathrm{diag}_i(u)))$ ($0 \le i < n$).
  3. *(Line-parahoric Frobenius–Hecke identity)* In the same setting, if $f(i) = \min(1, i)$ (blocks of sizes $1$ and $n-1$) and $c(g) = \chi(g_{00})$ with $\chi(u) \neq 0$ and $\chi(u)^{n!} \neq 1$, then letting $U = T_{I_1, \mathrm{diag}(\varpi, 1, \dots, 1)}$, $F = \rho_x(s)$, and $T = \rho_x(\tau) - 1$, one has for every $G \in \mathbb{C}[X]$ and every $n \times n$ matrix $M$ over $\overline{\mathbb{Q}}_\ell$:
     $$\iota_\ell^{-1}(\mathrm{tr}(T M)) \cdot G(U) y = \iota_\ell^{-1}(\mathrm{tr}(\iota_\ell(G)(F) T M)) \cdot y.$$
  4. *(Parahoric invariance of $U$)* The operator $U$ preserves the trivial parahoric eigenspace for block function $i \mapsto \min(1, i)$ and scalar character $1$.

- **Input Contract IC-3 (Base-Level Automorphic Forms, Hecke Algebra, Attached Representations, and Higman Averaging).** Fix base data $D$ consisting of a finite set of places $S_D$, a Hecke-stable space of base-level forms $\mathcal{F}_D(\emptyset) \subseteq \mathcal{F}$, and a positive integer $c$ that is a **common multiple** of all arithmetic stabilizer orders $|\Gamma \cap g K_{\mathrm{std}} g^{-1}|$ (i.e., $|\Gamma \cap g K_{\mathrm{std}} g^{-1}| \mid c$ for every $g$). Let $\mathcal{F}_{\mathrm{int}} \subseteq \mathcal{F}$ be the $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-submodule of $\ell$-integral forms, and let $Q = \{w_j : j \in J\}$ be a finite family of Taylor–Wiles auxiliary places (with Frobenius data $(\varphi_j, \gamma_j)$, pairwise distinct and non-conjugate, satisfying $\ell^\nu \mid q_{w_j} - 1$ for every $j \in J$, and each $w_j$ off base level). Then:
  1. The principal-level space $\mathcal{F}_D(Q) \supseteq \mathcal{F}_D(\emptyset)$ is spanned by its intersections with the finitely many isotypic eigensystems $x \in \mathcal{E}(Q)$, and carries an integral action $\rho_Q : \prod_{j \in J} \mathrm{GL}_n(\mathbb{F}_{w_j}) \to \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ whose fixed subspace is precisely $\mathcal{F}_D(\emptyset)$.
  2. The integral Hecke algebra $\mathbb{T}(Q) \subseteq \overline{\mathbb{Q}}_\ell^{\mathcal{E}(Q)}$ of functions whose diagonal operator preserves $\mathcal{F}_{\mathrm{int}}$ is closed in the $\ell$-adic product topology; every split Hecke operator at a place off level and not above $\ell$ preserves $\mathcal{F}_{\mathrm{int}}$; and every local operator in the subalgebra $\mathcal{L}_j \subseteq \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ supported at $w_j$ and $w_j^*$ commutes with $\mathbb{T}(Q)$ and with $\mathcal{L}_{j'}$ for $j' \neq j$.
  3. At every place $w_j$, the action of $k \in \mathrm{GL}_n(\mathcal{O}_{w_j})$ on $\mathcal{F}_D(Q)$ factors through reduction modulo $\varpi_{w_j}$ into $\rho_Q$; every polynomial over $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$ in a pro-$p$ Iwahori Hecke operator composed with an element of $\mathcal{L}_j$ whose image is $I_1$-fixed belongs to $\mathcal{L}_j$.
  4. *(Attached-representation approximation, generic eigenform property, and Chebotarev density)* For every isotypic space $x$ containing a nonzero form $f \in x$:
     - *(Generic eigenform property)* For all but finitely many finite places $w$ of $E$ of prime residue norm $q_w$, the place $w$ is split ($w^* \neq w$) and $f$ is spherical at $w$ with Hecke polynomial $H_{x, w} \in \mathbb{C}[X]$ (moreover, for every finite level $L$, every prime-norm place $w$ off level $L$ is split and has Hecke polynomial $H_{x, w}$ for all $x \in \mathcal{E}(L)$, and almost all finite places are off level $L$).
     - *(Uniform coefficient approximation on $\mathcal{F}_{\mathrm{Frob}}(E)$)* The attached Galois representation $\rho_x : G_E \to \mathrm{GL}_n(\overline{\mathbb{Q}}_\ell)$ is continuous and satisfies: for every real $\eta > 0$, along the filter $\mathcal{F}_{\mathrm{Frob}}(E)$ of most Frobenius data $y = (w, A, \varphi)$,
       $$\bigl\|\mathrm{coeff}_i\bigl(\mathrm{charpoly}(\rho_x(\varphi)) - \iota_\ell(H_{x, w})\bigr)\bigr\|_\ell \le \eta \qquad \forall i \in \mathbb{N}.$$
     - *(Chebotarev density)* For every set $X \in \mathcal{F}_{\mathrm{Frob}}(E)$, the set of Frobenius elements $\{\varphi : (w, A, \varphi) \in X\}$ is dense in $G_E$; in particular, the refined filter $\mathcal{F}_{\mathrm{Frob}}(E, g)$ is proper (nontrivial) for every $g \in G_E$.
  5. *(Higman averaging)* For every finite group $\Delta$ embedded injectively into $\prod_{j\in J} \mathrm{GL}_n(\mathbb{F}_{w_j})$, there exists an integral endomorphism $\Psi \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ such that $\sum_{\delta \in \Delta} \rho_Q(\delta^{-1}) \Psi \rho_Q(\delta) = c \cdot \mathrm{id}$.
  6. *(Unitary form)* The form translation representation on $\mathcal{F}$ preserves a positive-definite Hermitian inner product $F$.

- **Input Contract IC-4 (Non-Archimedean Integrality Principle and Monic Gauss Lemma).**
  1. Over any algebraically closed valued field $(K, v)$, given finitely many multivariable polynomials $f_1, \dots, f_m \in K[X_1, \dots, X_r]$, there exists an integral point $y \in \mathcal{O}_K^r$ such that $v(\mathrm{coeff}_\alpha(f_i)) \le v(f_i(y))$ for every $i$ and every multi-index $\alpha$.
  2. Over $\overline{\mathbb{Q}}_\ell$, if $R \in \overline{\mathbb{Q}}_\ell[X]$ is monic and every coefficient of $Q R$ has norm $\le C$, then every coefficient of $Q$ has norm $\le C$.

- **Input Contract IC-5 (Normalising Character and Hecke-Polynomial Adjoints on Descent Pairs).** For a descent pair $O$ over $E$ with Hermitian spaces $W$ (rank $r$) and definite $V$ (rank $n > r$, $t = n - r$):
  1. The normalising $\ell$-adic character $\chi_O : G_E \to \overline{\mathbb{Q}}_\ell^\times$ is continuous (hence takes values of norm $1$), and at any geometric Frobenius $s$ over a finite place $w \nmid \ell$ satisfies $\chi_O(s) = \iota_\ell(X_0(w)^{-1})$, where $X_0(w) \in \mathbb{C}^\times$ satisfies $|X_0(w)|^2 q_w^t = q_w^n$.
  2. On the finite-dimensional space $\mathcal{F}_O$ of level forms on $V$ equipped with its Hermitian inner product, the adjoint of the Hecke-polynomial operator $P_w(X)$ at a split place $w$ off the level places and their conjugates is $P_{w^*}(\overline{X})$; every subspace stable under $P_w(X)$ for all $X \in \mathbb{C}$ is stable under all individual Hecke operators $T_{w,i}$; and any subspace of smooth forms spherical off a finite set of places and stable under all split Hecke operators off that set is spanned by common eigenforms (each belonging to an isotypic space).

### 1.3 Main Results and Downstream Output Contract

The downstream denominator-bound assembly consumes precisely the following six Output Contract theorems proved in Sections 2–6:

- **Output Contract OC-1 (Theorem 5.6 — Unconditional Lift-Projection Denominator Clearing).** Under IC-1 through IC-3, given a finite family of auxiliary places $Q$, a twisted Galois family $N(x) = a \cdot \rho_x$ with $a(\gamma_j) = 1$, functions $\delta_i$ on $\mathcal{E}(Q)$, lift values $n_k \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$ with $\delta_0 = \prod_k (n_k - \delta_{i_k})$ and $n_0 = \prod_k n_k$, root chains of length $t \ge 1$ for every base eigensystem congruent to $\pi$ where $\delta_0(x) \neq 0$, divisibility $2 \cdot n! \, (n_0 c^2)^{|J|+1} \mid \ell^\nu$, and common Ribet elements for all trace ideals at $\pi$ satisfying the truncated additive $\ell$-adic valuation bound $v_\ell(m r) \le B$ (where $v_\ell(z) = \max\{0, -\log_\ell \|z\|_\ell\}$ and $v_\ell(0) = \infty$), there exists a function $s : \mathcal{E}(Q) \to \overline{\mathbb{Q}}_\ell$ with $v_\ell(m s(\pi)) \le B$ (equivalently $\|m s(\pi)\|_\ell \ge \ell^{-B} > 0$ whenever $B < \infty$, excluding $s(\pi) = 0$) such that $d c \cdot \mathrm{diag}(s)(y) \in \mathcal{F}_{\mathrm{int}}$ whenever $l, y \in \mathcal{F}_D(\emptyset)$ satisfy $d \cdot l \in \mathcal{F}_{\mathrm{int}}$, $y$ is supported on $\mathcal{X}$, and $y$ agrees with $l$ wherever $\delta_0 \neq 0$.
- **Output Contract OC-2 (Theorem 6.4 — Weak-Lift Root Chains and Generic Normalized Cofactors).** Under IC-1 through IC-5 (specifically IC-1, IC-2(1), IC-3(4,6), IC-4(2), and IC-5(1)), every nonzero weak lift on $V$ (satisfying $\det(1 - \chi_O(g)\rho_x(g)) = 0$ for all $g \in G_E$) has Hecke polynomial roots $X_0(w) q_w^i$ for all $0 \le i < n - r$ at every split place $w \nmid \ell$; and along the nested-open filter $\mathcal{F}_{\mathrm{Frob}}(E)$ of most Frobenius data $y = (w, A, \varphi)$ (prime residue norm $q_w$, $w \nmid \ell$), whenever $S \in \overline{\mathbb{Q}}_\ell[X]$ satisfies $\|S(1)\|_\ell \ge 1$ and $\mathrm{charpoly}(\chi_O(\varphi)\rho_x(\varphi))$ is congruent coefficientwise modulo the maximal ideal to $S(X) \prod_{j=0}^{n-r-1}(X - \varepsilon_{\mathrm{cyc}}^{-1}(\varphi)^j)$, the rescaled Hecke polynomial at $w$ has a root chain of length $n - r$ whose cofactor divides an $\ell$-integral polynomial $e$ with $e(1) = 1$.
- **Output Contract OC-3 (Proposition 6.3 — Open Non-Congruence Neighborhoods).** For any continuous matrix-valued map $T : G_E \to M_n(\overline{\mathbb{Q}}_\ell)$ with $T(\delta_i) = y^i A$ and $\|y^j - 1\|_\ell = 1$ for $1 \le j \le 4n + 2$, there exists $i \ge 0$ and a neighborhood of $\delta_i$ on which $\|\det(1 - T(\varphi))\|_\ell \ge 1$.
- **Output Contract OC-4 (Theorem 6.5 — Hecke-Stable Orthogonal Complements and Isotypic Spanning).** The orthogonal complement of any Hecke-polynomial-stable subspace of $\mathcal{F}_O$ is Hecke-polynomial-stable, and a Hecke-polynomial-stable subspace $Z$ lies in $N$ once every nonzero isotypic form of $Z$ lies in $N$.
- **Output Contract OC-5 (Theorem 6.1 — Integral Diagonal Combinations and Determinant Bounds).** Any family of $m$ diagonal operators in a common basis inside an $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-convex operator class admits a single member whose eigenvalues attain at least the $k$-th diagonal $\ell$-adic norm at every index $k$; and if $\|c \iota_\ell(\mu)\|_\ell \ge \varepsilon$ for all eigenvalues $\mu$ of $\Lambda$, then $\|c^{\dim Z} \iota_\ell(\det \Lambda)\|_\ell \ge \varepsilon^{\dim Z}$.
- **Output Contract OC-6 (Theorems 2.9, 2.10, and Corollary 2.11 — Direct Unitary Spherical Chain Lemma).** Standalone local theorem providing the root bound $|c|^2 \ge q^{N-2}$, full chain propagation from $|c|^2 q^k = q^N$, and pro-$p$ Iwahori top-root orthogonality without Tadić classification.

---

## 2. Direct Unitary Spherical Root Chains Without Tadić Classification

Throughout this section, let $N \ge 1$, let $w$ be a finite place of $E$ with uniformizer $\varpi$ and residue cardinality $q = q_w > 1$, and let $\rho$ be a smooth representation of $\mathrm{GL}_N(E_w)$ on a complex vector space $W$ equipped with a $\mathrm{GL}_N(E_w)$-invariant positive-definite Hermitian sesquilinear form $B : W \times W \to \mathbb{C}$ (conjugate-linear in the first variable, linear in the second). For a sequence of scalars $t : \mathbb{N} \to \mathbb{C}$ and $m \in \mathbb{N}$, define the truncated Hecke polynomial
$$P_m(X) := \sum_{j=0}^{m} (-1)^j q^{\binom{j}{2}} t_j X^{m-j} \in \mathbb{C}[X].$$

### Definition 2.1 (Root-Chain Divisibility Condition)
Given polynomials $P, e \in \mathbb{C}[X]$, scalars $q, d \in \mathbb{C}$, and an integer $t \ge 0$, we say that $P$ *has a root chain of length $t$ at scale $d$ with cofactor dividing $e$* if there exists $S \in \mathbb{C}[X]$ such that
$$P(d X) = \Bigl(\prod_{i=0}^{t-1} (X - q^i)\Bigr) S(X) \qquad \text{and} \qquad S \mid e.$$

### Lemma 2.2 (Adjoint Polynomial Evaluation)
Let $U, U' \in \mathrm{End}_{\mathbb{C}}(W)$ and let $S \subseteq W$ be a subset such that for every $y \in S$, $U y \in S$ and $B(U' a, y) = B(a, U y)$ for all $a \in W$. Then for every polynomial $G \in \mathbb{C}[X]$, every $a \in W$, and every $y \in S$,
$$B\bigl(\overline{G}(U') a, y\bigr) = B\bigl(a, G(U) y\bigr),$$
where $\overline{G}$ is obtained from $G$ by complex-conjugating every coefficient.

**Proof.** Induct on the degree of $G$ via Horner decomposition $G(X) = X G_1(X) + c$. The base $G = 0$ is trivial. For the scalar term, conjugate-linearity of $B$ in the first variable gives $B(\bar{c} a, y) = c B(a, y) = B(a, c y)$. For the step $X G_1(X)$, since $U y \in S$, the induction hypothesis gives
$$B\bigl(U' \overline{G_1}(U') a, y\bigr) = B\bigl(\overline{G_1}(U') a, U y\bigr) = B\bigl(a, G_1(U) U y\bigr) = B\bigl(a, (X G_1)(U) y\bigr). \qquad \square$$

### Lemma 2.3 (Dual Hyperplane-Count Recurrence for Partial Hecke Sums)
Let $x \in W^{K_0}$ be a spherical vector, and put $a := \rho(\mathrm{diag}(\varpi, 1, \dots, 1))^{-1} \in \mathrm{End}_{\mathbb{C}}(W)$. Under IC-1:
1. For all $i, j \ge 0$ with $1 + (i + 1 + j) = N$,
   $$q^{N-1} M_{I_1}\bigl(a(\mathcal{H}_{1,i+1}(\rho) x)\bigr) = q^j\Bigl(M_{I_1}\bigl(a(\mathcal{H}_{0,i+1}(\rho) x)\bigr) - \mathcal{H}_{1,i}(\rho) x\Bigr).$$
2. $a(\mathcal{H}_{0,N}(\rho) x) = \mathcal{H}_{1,N-1}(\rho) x$.
3. If $\mathcal{H}_{0,N}(\rho) x = 0$, then $x = 0$.

**Proof.** Let $\rho'(g) = \rho((g^T)^{-1})$. Because $(K_0^T)^{-1} = K_0$, $x$ is spherical for $\rho'$. Put $c_0 = (\varpi^{-1}, \dots, \varpi^{-1})$ and $c_1 = (1, \varpi^{-1}, \dots, \varpi^{-1})$ in $(E_w^\times)^N$, so that $\mathrm{diag}(\varpi, 1, \dots, 1) = \mathrm{diag}(c_0)^{-1} \mathrm{diag}(c_1)$.

For (2) and (3), applying IC-1(4) (lattice duality) with $(m, i, j) = (0, N, 0)$ and $(1, N-1, 0)$ together with IC-1(1) ($\mathcal{H}_{m,0}(\rho') x = x$) yields
$$x = \rho(\mathrm{diag}(c_0)) \mathcal{H}_{0,N}(\rho) x = \rho(\mathrm{diag}(c_1)) \mathcal{H}_{1,N-1}(\rho) x.$$
Since $\rho(\mathrm{diag}(c_0))$ is invertible, $\mathcal{H}_{0,N}(\rho) x = 0$ forces $x = 0$, proving (3). Left-multiplying the second equality by $\rho(\mathrm{diag}(c_1))^{-1}$ and using $\mathrm{diag}(c_1)^{-1} \mathrm{diag}(c_0) = \mathrm{diag}(\varpi, 1, \dots, 1)^{-1}$ gives $a(\mathcal{H}_{0,N}(\rho) x) = \mathcal{H}_{1,N-1}(\rho) x$, proving (2).

For (1), consider $\varphi := M_{I_1} \circ \rho(\mathrm{diag}(c_1)^{-1}) \in \mathrm{End}_{\mathbb{C}}(W)$. We claim that for every $k \in \mathrm{GL}_N(E_w)$ with $k^{-1} \in I_1$ and zero off-diagonal entries outside row $0$, one has $\varphi(\rho'(k^{-1}) z) = \varphi(z)$. Indeed, writing $d_1 = \mathrm{diag}(c_1)$, the conjugation $d_1^{-1} (k^{-1})^T d_1$ scales the $(a, b)$-entry of $(k^{-1})^T$ (which is the $(b, a)$-entry of $k^{-1}$) by $\varpi^{\mathbf{1}_{a\neq 0} - \mathbf{1}_{b\neq 0}}$. Since $k$ has nonzero off-diagonal entries only in row $0$, $k^{-1}$ is upper unitriangular with off-diagonal entries only in row $0$, so $(k^{-1})^T$ has off-diagonal entries only in column $0$ (entries $(a, 0)$ with $a > 0$), which lie in $\mathcal{O}_w$ and get multiplied by $\varpi^1 \in \varpi \mathcal{O}_w$. By IC-1(6), $d_1^{-1} (k^{-1})^T d_1 \in I_1$, so $M_{I_1}$ absorbs it from the left, proving $\varphi \circ \rho'(k^{-1}) = \varphi$.

Applying IC-1(3) (hyperplane count at $r = 0$) to $\rho'$ and $\varphi$ yields
$$q^{N-1} \varphi\bigl(\rho'(\mathrm{diag}_0(\varpi)) \mathcal{H}_{1,j}(\rho') x\bigr) = \varphi\bigl(q^j (\mathcal{H}_{0,j+1}(\rho') x - \mathcal{H}_{1,j+1}(\rho') x)\bigr).$$
Now substitute IC-1(4) three times using $1 + (i + 1 + j) = N$:
$$\mathcal{H}_{1,j}(\rho') x = \rho(\mathrm{diag}(c_1)) \mathcal{H}_{1,i+1}(\rho) x, \qquad \mathcal{H}_{0,j+1}(\rho') x = \rho(\mathrm{diag}(c_0)) \mathcal{H}_{0,i+1}(\rho) x, \qquad \mathcal{H}_{1,j+1}(\rho') x = \rho(\mathrm{diag}(c_1)) \mathcal{H}_{1,i}(\rho) x.$$
Since $\rho'(\mathrm{diag}_0(\varpi)) = \rho(\mathrm{diag}_0(\varpi^{-1})) = a$ commutes with $\rho(\mathrm{diag}(c_1))$, the left-hand side simplifies to $q^{N-1} M_{I_1}(a(\mathcal{H}_{1,i+1}(\rho) x))$. On the right-hand side, $\mathrm{diag}(c_1)^{-1}\mathrm{diag}(c_0) = \mathrm{diag}_0(\varpi)^{-1}$, and by IC-1(1) the vector $\mathcal{H}_{1,i}(\rho) x$ is $I_1$-fixed so $M_{I_1}(\mathcal{H}_{1,i}(\rho) x) = \mathcal{H}_{1,i}(\rho) x$. This gives (1). $\square$

### Lemma 2.4 (Iterative Cofactor Cancellation Along a Root Chain)
Let $U \in \mathrm{End}_{\mathbb{C}}(W)$, $y \in W$, $P \in \mathbb{C}[X]$, $q > 1$, and $d \in \mathbb{C}^\times$. Suppose that:
1. $P(U) y = 0$;
2. whenever $c \in \mathbb{C}^\times$ satisfies $P(X) = (X - c) F(X)$ and $P(qc) = 0$, one has $F(U) y = 0$.

If $k \ge 0$, $R \in \mathbb{C}[X]$, $P(q^k / d) = 0$, and $P(X) = \bigl(\prod_{i=0}^{k-1} (d X - q^i)\bigr) R(X)$, then $R(U) y = 0$.

**Proof.** Induct on $k$ (for all $R$). For $k = 0$, $P = R$, so $R(U) y = P(U) y = 0$. For the inductive step from $k$ to $k + 1$, suppose $P(q^{k+1}/d) = 0$ and $P(X) = Q(X) (d X - q^k) R(X)$ where $Q(X) = \prod_{i=0}^{k-1} (d X - q^i)$. Then $P(q^k/d) = 0$, so the induction hypothesis applied to $(d X - q^k) R(X)$ yields $(d U - q^k) R(U) y = 0$, meaning $R(U) y$ is an eigenvector of $U$ with eigenvalue $q^k / d$.

On the other hand, $c := q^k / d \neq 0$ satisfies $P(q c) = P(q^{k+1}/d) = 0$ and $(X - c) \bigl(d Q(X) R(X)\bigr) = P(X)$. Hypothesis (2) therefore gives $d \, Q(U) R(U) y = 0$, hence $Q(U) (R(U) y) = 0$. Since $U$ acts on $R(U) y$ as the scalar $q^k / d$, we obtain
$$0 = Q(q^k / d) \cdot R(U) y = \Bigl(\prod_{i=0}^{k-1} (q^k - q^i)\Bigr) R(U) y.$$
Because $q > 1$, every factor $q^k - q^i$ ($0 \le i < k$) is nonzero, so $R(U) y = 0$. $\square$

### Lemma 2.5 (Span Invariance and Conjugate Annihilation)
Let $U, U' \in \mathrm{End}_{\mathbb{C}}(W)$ satisfy $B(U' a, z) = B(a, U z)$ for all $a, z \in W$. Let $T : \mathbb{N} \to W$, $n \ge 0$, $R \in \mathbb{C}[X]$, $a_0 \in \mathbb{C}$, and $b, c : \mathbb{N} \to \mathbb{C}$ satisfy:
- $R(U)(T_j) = 0$ for all $j \ge 0$;
- $U'(T_0) = a_0 T_n$, and $U'(T_{i+1}) = b_i (c_i U'(T_0) - T_i)$ for all $i < n$.

Then $\overline{R}(U')(T_0) = 0$.

**Proof.** First induct on the Horner degree of any polynomial $F \in \mathbb{C}[X]$ to show $R(U)(F(U') T_j) = 0$ for all $j \le n$. For $F = 0$ and scalar steps this follows from $R(U)(T_j) = 0$. For $F(X) = X F_1(X)$, the recurrences express $U'(T_0) = a_0 T_n$ and $U'(T_{i+1}) = b_i (c_i a_0 T_n - T_i)$ as linear combinations of $\{T_k : k \le n\}$, so $F_1(U') U'(T_j)$ is killed by $R(U)$ by the induction hypothesis. Applying this to $F = \overline{R}$ at $j = 0$ and using Lemma 2.2 gives
$$B\bigl(\overline{R}(U') T_0, \overline{R}(U') T_0\bigr) = B\bigl(T_0, R(U) \overline{R}(U') T_0\bigr) = B(T_0, 0) = 0.$$
Since $B$ is positive definite, $\overline{R}(U') T_0 = 0$. $\square$

### Lemma 2.6 (Truncated Hecke Action and Quotient Recurrence for $U'$)
Let $U, U' \in \mathrm{End}_{\mathbb{C}}(W)$, $T : \mathbb{N} \to W$, $q > 0$, $n \ge 0$, and $t : \mathbb{N} \to \mathbb{C}$ satisfy $t_0 T_0 = T_0$, $t_{n+1} \neq 0$, $T_{n+1} = 0$, and:
$$U(T_j) = q^j (t_{j+1} T_0 - T_{j+1}) \quad (j \ge 0),$$
$$U'(T_0) = q^n t_{n+1}^{-1} T_n, \qquad U'(T_{i+1}) = q^{n-i-1}\Bigl(\frac{t_{i+1}}{q^n} U'(T_0) - T_i\Bigr) \quad (0 \le i < n).$$
Then:
1. For every $m \ge 0$, $P_m(U) T_0 = (-1)^m q^{\binom{m}{2}} T_m$.
2. For every $0 \le m \le n + 1$ and every $c \in \mathbb{C}$, there exists $D_m \in \mathbb{C}[X]$ such that $(X - c) D_m(X) = P_m(X) - P_m(c)$ and
   $$U'\bigl((c D_m + P_m)(U) T_0\bigr) = \frac{P_m(qc)}{q^m} U'(T_0) + \frac{q^n}{q} D_m(U) T_0.$$

**Proof.** Note first the polynomial recurrence $P_{m+1}(X) = X P_m(X) + (-1)^{m+1} q^{\binom{m+1}{2}} t_{m+1}$.

For (1), induct on $m$. At $m = 0$, $P_0(U) T_0 = t_0 T_0 = T_0$. Assuming (1) for $m$,
$$P_{m+1}(U) T_0 = (-1)^m q^{\binom{m}{2}} U(T_m) + (-1)^{m+1} q^{\binom{m+1}{2}} t_{m+1} T_0 = (-1)^m q^{\binom{m}{2} + m}(t_{m+1} T_0 - T_{m+1}) + (-1)^{m+1} q^{\binom{m+1}{2}} t_{m+1} T_0 = (-1)^{m+1} q^{\binom{m+1}{2}} T_{m+1},$$
using $\binom{m}{2} + m = \binom{m+1}{2}$.

For (2), induct on $m \le n + 1$. At $m = 0$, $P_0(X) = t_0$ is constant, so $D_0 = 0$ works because $U'(t_0 T_0) = t_0 U'(T_0) = (P_0(qc)/q^0) U'(T_0)$. Assuming (2) for $m \le n$ with quotient $D_m$, set $D_{m+1} := c D_m + P_m$. Then
$$(X - c) D_{m+1} = c (X - c) D_m + (X - c) P_m = c (P_m - P_m(c)) + X P_m - c P_m = X P_m - c P_m(c) = P_{m+1} - P_{m+1}(c),$$
since $P_{m+1}(X) - X P_m(X)$ is constant and cancels from $P_{m+1}(X) - P_{m+1}(c)$. Next, expand
$$U'\bigl((c D_{m+1} + P_{m+1})(U) T_0\bigr) = c \, U'\bigl((c D_m + P_m)(U) T_0\bigr) + U'\bigl(P_{m+1}(U) T_0\bigr).$$
By the induction hypothesis, the first term equals
$$\frac{c P_m(qc)}{q^m} U'(T_0) + \frac{q^n}{q} c D_m(U) T_0.$$
For the second term, by (1) we have $P_{m+1}(U) T_0 = (-1)^{m+1} q^{\binom{m+1}{2}} T_{m+1}$.
- If $m = n$, then $T_{n+1} = 0$, so the second term vanishes. Using $P_{n+1}(qc) = qc P_n(qc) + (-1)^{n+1} q^{\binom{n+1}{2}} t_{n+1}$, $\binom{n+1}{2} = \binom{n}{2} + n$, $U'(T_0) = q^n t_{n+1}^{-1} T_n$, and $P_n(U) T_0 = (-1)^n q^{\binom{n}{2}} T_n$, we obtain
  $$\frac{P_{n+1}(qc)}{q^{n+1}} U'(T_0) + \frac{q^n}{q} P_n(U) T_0 = \frac{c P_n(qc)}{q^n} U'(T_0) + \bigl((-1)^{n+1} + (-1)^n\bigr) q^{\binom{n}{2} + n - 1} T_n = \frac{c P_n(qc)}{q^n} U'(T_0).$$
  Adding $\frac{q^n}{q} c D_n(U) T_0$ to both sides yields $\frac{P_{n+1}(qc)}{q^{n+1}} U'(T_0) + \frac{q^n}{q} D_{n+1}(U) T_0$.
- If $m < n$, then the recurrence for $U'(T_{m+1})$ gives
  $$U'\bigl(P_{m+1}(U) T_0\bigr) = (-1)^{m+1} q^{\binom{m+1}{2}} q^{n - m - 1} \Bigl(\frac{t_{m+1}}{q^n} U'(T_0) - T_m\Bigr) = \frac{(-1)^{m+1} q^{\binom{m+1}{2}} t_{m+1}}{q^{m+1}} U'(T_0) + (-1)^m q^{\binom{m}{2} + n - 1} T_m.$$
  Since $(-1)^m q^{\binom{m}{2}} T_m = P_m(U) T_0$ and $\frac{c P_m(qc)}{q^m} + \frac{(-1)^{m+1} q^{\binom{m+1}{2}} t_{m+1}}{q^{m+1}} = \frac{P_{m+1}(qc)}{q^{m+1}}$, adding the two terms gives $\frac{P_{m+1}(qc)}{q^{m+1}} U'(T_0) + \frac{q^n}{q} (c D_m + P_m)(U) T_0$. $\square$

### Lemma 2.7 (The Exact Positive-Definite Pairing Gap Identity)
Let $U, U' \in \mathrm{End}_{\mathbb{C}}(W)$ satisfy $B(U' u, v) = B(u, U v)$ for all $u, v \in W$, let $q > 1$, $n \ge 0$, $x \in W \setminus \{0\}$, $a \in \mathbb{C}^\times$, and $c \in \mathbb{C}$. Suppose $z \in W$ satisfies:
$$U z = c z, \qquad c U' z = \frac{a}{q^{n+1}} U' x + \frac{q^n}{q} z, \qquad c B(x, z) (q^{n+1} - 1) = a B(x, x).$$
Then $z \neq 0$, and
$$|c|^2 - \frac{q^{n+1}}{q^2} = \frac{|a|^2 B(x, x)}{q^{n+1} (q^{n+1} - 1) B(z, z)} > 0.$$
In particular, $|c|^2 \ge q^{n+1} / q^2 = q^{n-1}$.

**Proof.** Since $x \neq 0$, $B(x, x) > 0$, and $a \neq 0$, the third hypothesis forces $z \neq 0$, hence $B(z, z) > 0$. Taking the pairing $B(\cdot, z)$ with the second hypothesis and using $B(U' x, z) = B(x, U z) = c B(x, z)$ and $B(c U' z, z) = \bar{c} B(z, U z) = |c|^2 B(z, z)$ gives
$$|c|^2 B(z, z) = \frac{\bar{a}}{q^{n+1}} c B(x, z) + \frac{q^n}{q} B(z, z),$$
that is,
$$\Bigl(|c|^2 - \frac{q^n}{q}\Bigr) B(z, z) = \frac{\bar{a}}{q^{n+1}} c B(x, z).$$
Multiply both sides by $q^{n+1} - 1 > 0$ and substitute $c B(x, z) (q^{n+1} - 1) = a B(x, x)$:
$$\Bigl(|c|^2 - \frac{q^{n+1}}{q^2}\Bigr) (q^{n+1} - 1) B(z, z) = \frac{|a|^2}{q^{n+1}} B(x, x).$$
Dividing by $(q^{n+1} - 1) B(z, z) > 0$ gives the exact gap identity and hence $|c|^2 \ge q^{n+1}/q^2$. $\square$

### Theorem 2.8 (Abstract Adjoint-Pair Chain Theorem)
Let $U, U' \in \mathrm{End}_{\mathbb{C}}(W)$ be mutually adjoint for the positive-definite form $B$: $B(U' u, v) = B(u, U v)$ and $B(U u, v) = B(u, U' v)$. Let $q > 1$, $n \ge 0$, $P = P_{n+1}$, and $T : \mathbb{N} \to W$ satisfy $T_0 \neq 0$, $t_0 T_0 = T_0$, $t_{n+1} \neq 0$,
$$U(T_j) = q^j (t_{j+1} T_0 - T_{j+1}) \;\; (j \ge 0), \qquad U(T_n) = q^n t_{n+1} T_0,$$
$$U'(T_0) = q^n t_{n+1}^{-1} T_n, \qquad U'(T_{i+1}) = q^{n-i-1}\Bigl(\frac{t_{i+1}}{q^n} U'(T_0) - T_i\Bigr) \;\; (0 \le i < n).$$
Then:
1. *(Top-root lower bound)* Every root $c \in \mathbb{C}$ of $P$ such that $P(qc) \neq 0$ satisfies $|c|^2 \ge q^{n+1}/q^2$.
2. *(Chain cofactor cancellation)* If $d \in \mathbb{C}^\times$, $k \ge 0$, $R \in \mathbb{C}[X]$, $P(q^k / d) = 0$, and $P(X) = \bigl(\prod_{i=0}^{k-1} (d X - q^i)\bigr) R(X)$, then $\overline{R}(U') T_0 = 0$.

**Proof.** Comparing $U(T_n) = q^n(t_{n+1} T_0 - T_{n+1})$ with $U(T_n) = q^n t_{n+1} T_0$ gives $T_{n+1} = 0$. Write $x := T_0$. By Lemma 2.6(1), $P(U) x = (-1)^{n+1} q^{\binom{n+1}{2}} T_{n+1} = 0$. For each $c \in \mathbb{C}$, Lemma 2.6(2) at $m = n + 1$ gives $D_c \in \mathbb{C}[X]$ with $(X - c) D_c = P - P(c)$ and, setting $z_c := D_c(U) x$,
$$c U'(z_c) = \frac{P(qc)}{q^{n+1}} U' x + \frac{q^n}{q} z_c.$$
Whenever $P(c) = 0$, $(U - c) z_c = P(U) x = 0$, so $U z_c = c z_c$. Moreover, for every $y \in W$,
$$B(U' x, U' y) = B(U U' x, y) = B(q^n t_{n+1}^{-1} U(T_n), y) = B(q^{2n} x, y) = q^{2n} B(x, y).$$
Pairing $U' x$ against the formula for $c U'(z_c)$ yields
$$c q^{2n} B(x, z_c) = B(U' x, c U' z_c) = \frac{P(qc)}{q^{n+1}} q^{2n} B(x, x) + \frac{q^n}{q} c B(x, z_c),$$
where the last term uses $B(U' x, z_c) = B(x, U z_c) = c B(x, z_c)$. Multiplying by $q^{1-n}$ gives
$$c B(x, z_c) (q^{n+1} - 1) = P(qc) B(x, x).$$

Now (1) follows immediately from Lemma 2.7 applied with $a = P(qc) \neq 0$.

For (2), we verify hypothesis (2) of Lemma 2.4: suppose $c \in \mathbb{C}^\times$, $(X - c) F = P$, and $P(qc) = 0$. Then $P(c) = 0$, so $F = D_c$ by polynomial cancellation, and the two identities above become
$$U'(z_c) = \frac{q^{n-1}}{c} z_c \qquad \text{and} \qquad c B(x, z_c)(q^{n+1} - 1) = 0 \implies B(x, z_c) = 0.$$
By induction on the degree of any $G \in \mathbb{C}[X]$, since $B(U G(U) x, z_c) = B(G(U) x, U' z_c) = (q^{n-1}/c) B(G(U) x, z_c)$, we get $B(G(U) x, z_c) = 0$ for all $G$. Taking $G = D_c$ gives $B(z_c, z_c) = 0$, hence $F(U) x = z_c = 0$ by positivity of $B$.

Thus Lemma 2.4 gives $R(U) x = 0$. Since $T_j$ is a nonzero scalar multiple of $P_j(U) x$ (Lemma 2.6(1)) and $R(U)$ commutes with $P_j(U)$, we obtain $R(U)(T_j) = 0$ for every $j \ge 0$. Applying Lemma 2.5 finishes the proof of (2). $\square$

### Theorem 2.9 (Theorem A1 — Unitary Spherical Root Bound and Pro-$p$ Iwahori Orthogonality)
Let $x \in W^{K_0} \setminus \{0\}$ be a spherical Hecke eigenvector with $T_{w,j}(\rho) x = t_j x$ for all $j \ge 0$ and Hecke polynomial $P = P_N$. Under IC-1:
1. *(Endpoint bound)* If $P(c) = 0$ and $P(qc) \neq 0$, then $|c|^2 \ge q^N / q^2 = q^{N-2}$.
2. *(Top-root pro-$p$ Iwahori orthogonality)* If $d \in \mathbb{C}^\times$, $k \ge 0$, $R \in \mathbb{C}[X]$, and $P$ has a root chain of length $k + 1$ at scale $d^{-1}$ with cofactor dividing $R$, then for every $y \in W^{I_1}$,
   $$B\Bigl(x, \bigl((d X - q^k) R(d X)\bigr)(U_\varpi) y\Bigr) = 0.$$

**Proof.** Write $N = n + 1$. Define $u(g) := q^n M_{I_1} \circ \rho(\mathrm{diag}_0(g)) \circ M_{I_1} \in \mathrm{End}_{\mathbb{C}}(W)$ for $g \in E_w^\times$, and set $U := u(\varpi)$, $U' := u(\varpi^{-1})$, and $T_j := \mathcal{H}_{1,j}(\rho) x$. By IC-1(1), $T_0 = x$, every $T_j$ is $I_1$-fixed (so $M_{I_1} T_j = T_j$), and $t_0 x = T_{w,0}(\rho) x = x$. Since $B$ is $\mathrm{GL}_N(E_w)$-invariant, $M_{I_1}$ is self-adjoint and $\rho(\mathrm{diag}_0(\varpi))$ has adjoint $\rho(\mathrm{diag}_0(\varpi^{-1}))$, so $U$ and $U'$ are mutually adjoint for $B$.

Applying IC-1(3) (hyperplane count at $r = 0$) with $\psi = M_{I_1}$ gives
$$U(T_j) = q^n M_{I_1}(\rho(\mathrm{diag}_0(\varpi)) T_j) = q^j (T_{w,j+1}(\rho) x - T_{j+1}) = q^j (t_{j+1} x - T_{j+1}).$$
By Lemma 2.3(3), $t_{n+1} x = \mathcal{H}_{0,n+1}(\rho) x \neq 0$, so $t_{n+1} \neq 0$. By Lemma 2.3(2), $t_{n+1} \rho(\mathrm{diag}_0(\varpi))^{-1} x = T_n$, which immediately implies both
$$U'(x) = q^n M_{I_1}(t_{n+1}^{-1} T_n) = q^n t_{n+1}^{-1} T_n \qquad \text{and} \qquad U(T_n) = q^n M_{I_1}(t_{n+1} x) = q^n t_{n+1} x.$$
Finally, Lemma 2.3(1) with $j = n - i - 1$ for $0 \le i < n$ gives
$$U'(T_{i+1}) = q^{n-i-1}\bigl(M_{I_1}(\rho(\mathrm{diag}_0(\varpi))^{-1} t_{i+1} x) - T_i\bigr) = q^{n-i-1}\Bigl(\frac{t_{i+1}}{q^n} U'(x) - T_i\Bigr).$$
All hypotheses of Theorem 2.8 are satisfied. Part (1) is Theorem 2.8(1).

For part (2), write $P(d^{-1} X) = \bigl(\prod_{i=0}^{k} (X - q^i)\bigr) S(X)$ with $R = S F$. Substituting $X \mapsto d X$ gives $P(X) = \bigl(\prod_{i=0}^{k-1} (d X - q^i)\bigr) G(X)$ where $G(X) := (d X - q^k) S(d X)$, and $P(q^k / d) = 0$. Theorem 2.8(2) therefore gives $\overline{G}(U') x = 0$. By IC-1(2), on the invariant subspace $W^{I_1}$ the operator $U_\varpi$ agrees with $U$, so $B(U' a, z) = B(a, U_\varpi z)$ for all $z \in W^{I_1}$. Applying Lemma 2.2 to $(d X - q^k) R(d X) = F(d X) G(X)$ gives
$$B\Bigl(x, \bigl(F(d X) G(X)\bigr)(U_\varpi) y\Bigr) = B\bigl(\overline{F(d X)}(U') \overline{G}(U') x, y\bigr) = B(0, y) = 0. \qquad \square$$

### Theorem 2.10 (Theorem A2 — Root Reflection Symmetry and Full Chain Propagation)
Under the hypotheses of Theorem 2.9, suppose $c \in \mathbb{C}$ and $k \ge 0$ satisfy $P(c) = 0$ and $|c|^2 q^k = q^N$. Then $P(c q^i) = 0$ for every $0 \le i < k$.

**Proof.** Set $z := B(\rho(\varpi I_N) x, x)$. By IC-1(5), for every $d + b = N$,
$$\overline{t_d} B(x, x) = B(T_{w,d}(\rho) x, x) = B(\rho(\varpi I_N) x, T_{w,b}(\rho) x) = t_b z.$$
We claim that if $y, y' \in \mathbb{C}$ satisfy $\bar{y} y' q = q^N$ and $P(y') = 0$, then $P(y) = 0$. Indeed, expanding $P(y) = \sum_{d=0}^N (-1)^d q^{\binom{d}{2}} t_d y^{N-d}$ and reversing the index $b = N - d$ in $P(y')$, note the binomial identity $\binom{N}{2} + \binom{d}{2} + d = \binom{b}{2} + N d$ (since $N(N-1) + d(d-1) + 2d = (N-d)(N-d-1) + 2Nd$). Term by term, multiplying the $d$-th term by $q^d$ and substituting $\overline{t_d} B(x, x) = t_b z$ and $q^{Nd} = (\bar{y} y' q)^d$ gives
$$\overline{P(y)} \, B(x, x) q^{\binom{N}{2}} = (-\bar{y})^N z \, P(y') = 0.$$
Since $B(x, x) > 0$ and $q > 0$, $P(y) = 0$.

Now prove $P(c q^i) = 0$ by strong induction on $i < k$. Write $i + 1 + j = k$ with $j \ge 0$.
- If $j < i$, then $P(c q^j) = 0$ by the induction hypothesis. Since $|c|^2 q^k = q^N$, we have $\overline{(c q^i)} (c q^j) q = |c|^2 q^{i + j + 1} = |c|^2 q^k = q^N$, so the reflection symmetry yields $P(c q^i) = 0$.
- If $i \le j$: for $i = 0$ this is the assumption $P(c) = 0$. For $i = m + 1 \ge 1$, the induction hypothesis gives $P(c q^m) = 0$. Suppose for contradiction that $P(c q^{m+1}) \neq 0$. Theorem 2.9(1) applied to the root $c q^m$ then forces
  $$\frac{q^N}{q^2} \le |c q^m|^2 = |c|^2 q^{2m}.$$
  Multiplying by $q^k q^2$ and using $|c|^2 q^k = q^N$ yields $q^N q^k \le q^N q^{2m + 2}$. Since $q > 1$, this implies $k \le 2m + 2$, i.e., $m + 2 + j \le 2m + 2$, hence $j \le m < m + 1 = i$, contradicting $i \le j$. $\square$

### Corollary 2.11 (Theorem A3 — Pro-$p$ Iwahori Annihilation for Scaled Chains)
Under the hypotheses of Theorem 2.9, if $d \in \mathbb{C}^\times$, $k \ge 0$, $R \in \mathbb{C}[X]$, and $P$ has a root chain of length $k + 1$ at scale $d^{-1}$ with cofactor dividing $R$, then $B(x, ((X - q^k) R(X))(d U_\varpi) y) = 0$ for every $y \in W^{I_1}$.

**Proof.** Immediate restatement of Theorem 2.9(2). $\square$

---

## 3. Non-Commutative Deformed Norm Families, Finite-Field Transfer, and Group-Ring Logarithms

We now develop the purely algebraic engine underlying the auxiliary-prime operators. All rings are unital associative (not necessarily commutative unless stated).

### Definition 3.1 and Proposition 3.2 (Reduction Modulo $m/k$)
Let $\sigma : R \to S$ be a ring homomorphism and let $m, k \in \mathbb{N}$. We say that $\sigma$ is a *reduction modulo $m/k$* if for all $x, y \in R$,
$$k x = m y \implies \sigma(x) = 0.$$
1. If $\sigma$ is a reduction modulo $m/k$, then $\sigma(m \cdot 1_R) = 0$ (take $x = m$, $y = k$).
2. *(Existence with exact kernel)* Let $R$ be an $O$-algebra over a commutative ring $O$, let $\mu \in O$, and let $k, m \in \mathbb{N}$ satisfy $k \cdot \mu = m \cdot 1_O$ in $O$. If multiplication by $k$ is injective on $R$ (i.e., $R$ has no $k$-torsion), then there exist a ring $S$ and a ring homomorphism $\sigma : R \to S$ that is a reduction modulo $m/k$ such that for all $a, b \in R$,
   $$\sigma(a) = \sigma(b) \iff \exists W \in R,\; a - b = \mu \cdot W.$$

**Proof.** Take $S = R / (\mu R)$, where $\mu R$ is a two-sided ideal because $\mu \in O$ acts centrally on $R$, and let $\sigma : R \to R / (\mu R)$ be the quotient map. Clearly $\sigma(a) = \sigma(b) \iff a - b \in \mu R$. If $k x = m y$ in $R$, then $k x = k (\mu y)$, so $k(x - \mu y) = 0$; by $k$-torsion-freeness $x = \mu y \in \mu R$, hence $\sigma(x) = 0$. $\square$

### Lemma 3.3 (Norm Absorption and Higman Averaging)
Let $\Gamma$ be a finite group, $\rho : \Gamma \to R^\times$ a group homomorphism into the unit group of a ring $R$, and $\mathrm{Nm}_\Gamma := \sum_{g \in \Gamma} \rho(g)$.
1. For every $h \in \Gamma$, $\rho(h) \mathrm{Nm}_\Gamma = \mathrm{Nm}_\Gamma = \mathrm{Nm}_\Gamma \rho(h)$.
2. Suppose $\Psi \in R$ and $n \in \mathbb{N}$ satisfy $\sum_{g \in \Gamma} \rho(g)^{-1} \Psi \rho(g) = n \cdot 1_R$.
   - If $\rho(g) z = z$ for all $g \in \Gamma$, then $n z = \mathrm{Nm}_\Gamma \Psi z$.
   - If $z \rho(g) = z$ for all $g \in \Gamma$, then $n z = z \Psi \mathrm{Nm}_\Gamma$.
   - More generally, if $\sigma : R \to S$ is a ring homomorphism and $\sigma(z(\rho(g) - 1)) = \sigma(w_g)$ for all $g \in \Gamma$, then $\sigma(n z) = \sigma(z \Psi \mathrm{Nm}_\Gamma) + \sum_{g \in \Gamma} \sigma(w_{g^{-1}} \Psi \rho(g))$. In particular, if $\Gamma = \prod_{j \in J} \Gamma_j$ and $\sigma(z(\rho(\iota_j(k)) - 1)) = 0$ for all $j \in J$ and $k \in \Gamma_j$, then $\sigma(n z) = \sigma(z \Psi \mathrm{Nm}_\Gamma)$.

**Proof.** Part (1) is reindexing by left/right translation in $\Gamma$. For (2), the third identity specializes to the second when $w_g = 0$ and $\sigma = \mathrm{id}_R$; its proof is
$$\sigma(n z) = \sum_{g \in \Gamma} \sigma\bigl(z \rho(g^{-1}) \Psi \rho(g)\bigr) = \sum_{g \in \Gamma} \sigma\bigl((z + z(\rho(g^{-1}) - 1)) \Psi \rho(g)\bigr) = \sigma(z \Psi \mathrm{Nm}_\Gamma) + \sum_{g \in \Gamma} \sigma(w_{g^{-1}} \Psi \rho(g)).$$
When $\Gamma = \prod_{j \in J} \Gamma_j$ and $\sigma(z(\rho(\iota_j(k)) - 1)) = 0$ on every factor, the set $\{g \in \Gamma : \sigma(z) \sigma(\rho(g)) = \sigma(z)\}$ is a submonoid containing every factor $\iota_j(\Gamma_j)$ and therefore equals $\Gamma$, so $w_g = 0$ for all $g \in \Gamma$. Similarly, when $\rho(g) z = z$ for all $g$,
$$n z = \sum_{g \in \Gamma} \rho(g^{-1}) \Psi \rho(g) z = \sum_{g \in \Gamma} \rho(g^{-1}) \Psi z = \mathrm{Nm}_\Gamma \Psi z,$$
reindexing $g \mapsto g^{-1}$. $\square$

### Definition 3.4 and Proposition 3.5 (Commuting-Family Deformed Norm Coefficients)
Let $J$ be a finite index set, let $\{\mathcal{A}_j : j \in J\}$ be a family of pairwise commuting subrings of $R$ (meaning $a b = b a$ whenever $a \in \mathcal{A}_i$, $b \in \mathcal{A}_j$, $i \neq j$), and for each $j \in J$ fix elements $\mathrm{Nm}_j, \partial_j \in \mathcal{A}_j$. Because the factors commute across distinct $j \in J$, for any subset $S \subseteq J$ the product
$$\mathcal{N}_S := \prod_{j \in J} \bigl(\text{if } j \in S \text{ then } \partial_j \text{ else } \mathrm{Nm}_j\bigr) \in R$$
is well-defined independently of ordering, and satisfies:
1. *(Commutation)* Any $z \in R$ that commutes with every $\mathcal{A}_j$ commutes with every $\mathcal{N}_S$.
2. *(Empty set)* If $\Gamma_j$ ($j \in J$) are finite groups, $\rho : \prod_{j\in J} \Gamma_j \to R^\times$ is a homomorphism whose $j$-th factor lies in $\mathcal{A}_j$, and $\mathrm{Nm}_j = \sum_{k \in \Gamma_j} \rho(\iota_j(k))$, then $\mathcal{N}_\emptyset = \sum_{g \in \prod_j \Gamma_j} \rho(g) = \mathrm{Nm}$.
3. *(Splitting off one coordinate)* For every $j \in J$ and every $S \subseteq J$ with $j \notin S$, there exists $u \in R$ commuting with $\mathcal{A}_j$ such that
   $$\mathcal{N}_S = u \cdot \mathrm{Nm}_j = \mathrm{Nm}_j \cdot u \qquad \text{and} \qquad \mathcal{N}_{S \cup \{j\}} = u \cdot \partial_j = \partial_j \cdot u.$$

**Proof.** Define $u := \prod_{i \in J \setminus \{j\}} (\text{if } i \in S \text{ then } \partial_i \text{ else } \mathrm{Nm}_i)$. Every factor of $u$ lies in $\mathcal{A}_i$ for some $i \neq j$, hence commutes with $\mathcal{A}_j$. Multiplying by the $j$-th factor gives (3). Part (2) follows by expanding the commuting product of sums $\prod_{j\in J} \sum_{k \in \Gamma_j} \rho(\iota_j(k)) = \sum_{g \in \prod_j \Gamma_j} \prod_{j\in J} \rho(\iota_j(g_j)) = \sum_g \rho(g)$. Part (1) is immediate from closure of the centralizer under multiplication. $\square$

### Proposition 3.6 (Top-Coefficient Vanishing on Tied Generators)
Let $A$ be a commutative ring, $\tau : A \to R$ and $\sigma : R \to S$ ring homomorphisms, and $\{\mathcal{N}_S : S \subseteq J\} \subseteq R$ satisfy Proposition 3.5(3) at an index $j \in J$ with $\mathrm{Nm}_j, \partial_j \in R$. Suppose $t, r \in A$ satisfy
$$\mathrm{Nm}_j \cdot \tau(t) = 0 \qquad \text{and} \qquad \sigma(\partial_j \cdot \tau(t)) = \sigma(\mathrm{Nm}_j \cdot \tau(r)).$$
Then for every multivariable polynomial $G \in A[\alpha_i : i \in J]$, writing $\alpha_S := \prod_{i \in S} \alpha_i$ and $[P]_{\alpha_S}$ for the coefficient of $\alpha_S$ in $P$,
$$\sigma\Bigl(\sum_{S \subseteq J} \mathcal{N}_{S^c} \cdot \tau\bigl([G \cdot (t - \alpha_j r)]_{\alpha_S}\bigr)\Bigr) = 0.$$

**Proof.** Partition all subsets $S \subseteq J$ into pairs $(T, T \cup \{j\})$ indexed by $T \subseteq J \setminus \{j\}$. For each such $T$:
- At $S = T$ (so $j \notin T$ and $j \in T^c$): $[G \cdot (t - \alpha_j r)]_{\alpha_T} = [G]_{\alpha_T} \cdot t$.
- At $S = T \cup \{j\}$ (so $j \in S$ and $j \notin S^c$): $[G \cdot (t - \alpha_j r)]_{\alpha_{T \cup \{j\}}} = [G]_{\alpha_{T \cup \{j\}}} \cdot t - [G]_{\alpha_T} \cdot r$.

Note that $T^c = (T \cup \{j\})^c \cup \{j\}$. Applying Proposition 3.5(3) to $U := (T \cup \{j\})^c \not\ni j$ gives $u \in R$ with $\mathcal{N}_U = u \cdot \mathrm{Nm}_j$ and $\mathcal{N}_{T^c} = u \cdot \partial_j$. Adding the two terms of the pair $(T, T \cup \{j\})$ under $\sigma$ gives
$$\sigma\bigl(u \partial_j \tau([G]_{\alpha_T} t) + u \mathrm{Nm}_j \tau([G]_{\alpha_{T \cup \{j\}}} t - [G]_{\alpha_T} r)\bigr) = \sigma(u) \Bigl(\sigma(\partial_j \tau(t)) - \sigma(\mathrm{Nm}_j \tau(r))\Bigr) \sigma(\tau([G]_{\alpha_T})) + \sigma(u) \sigma(\mathrm{Nm}_j \tau(t)) \sigma(\tau([G]_{\alpha_{T \cup \{j\}}})) = 0.$$
Summing over all $T \subseteq J \setminus \{j\}$ yields $0$. $\square$

### Theorem 3.7 (Theorem B1 — Inductive Factorization Through the Full Norm)
Let $\Gamma_j$ ($j \in J$) be finite groups, $\Gamma = \prod_{j\in J} \Gamma_j$, $\rho : \Gamma \to R^\times$ a homomorphism, $\mathrm{Nm} = \sum_{g\in\Gamma} \rho(g)$, and $\mathrm{Nm}_j = \sum_{k\in\Gamma_j} \rho(\iota_j(k))$. Let $\sigma : R \to S$ be a ring homomorphism, let $\Psi \in R$ and $n \in \mathbb{N}$ satisfy $\sum_{g \in \Gamma} \rho(g)^{-1} \Psi \rho(g) = n \cdot 1_R$, and let $\delta' \in R$ commute with $\rho(g)$ and with every $\mathcal{N}_S$ ($S \subseteq J$). Assume $\mathcal{N}_\emptyset = \mathrm{Nm}$, the splitting property Proposition 3.5(3) holds for every $j \in J$ and $S \not\ni j$, and for every $j \in J$ and $k \in \Gamma_j$ there exists $Z_{j,k} \in R$ such that
$$\sigma\bigl(n \cdot \partial_j (\rho(\iota_j(k)) - 1)\bigr) = \sigma(\mathrm{Nm}_j \cdot Z_{j,k}) \qquad \text{and} \qquad \delta' \cdot \mathrm{Nm} \cdot Z_{j,k} = 0.$$
Then for every $S \subseteq J$ and every integer $i \ge |S|$, there exists $Y \in R$ such that
$$\sigma\bigl((n^2 \delta')^i \mathcal{N}_S\bigr) = \sigma(Y \cdot \mathrm{Nm}),$$
and if $S = \emptyset$ one may take $Y = (n^2 \delta')^i$.

**Proof.** Induct on $|S|$ (simultaneously for all $i \ge |S|$).
- *Base case $S = \emptyset$:* Since $\mathcal{N}_\emptyset = \mathrm{Nm}$, take $Y = (n^2 \delta')^i$.
- *Inductive step:* Suppose $|S| \ge 1$ and $i = i_0 + 1$ with $i_0 \ge |S| - 1$. Put $z := n \delta' (n^2 \delta')^{i_0} \mathcal{N}_S \in R$. We show that $\sigma(z (\rho(\iota_r(k)) - 1)) = 0$ for every coordinate $r \in J$ and every $k \in \Gamma_r$:
  - *Case 1: $r \notin S$.* By Proposition 3.5(3), $\mathcal{N}_S = v \cdot \mathrm{Nm}_r$, and $\mathrm{Nm}_r (\rho(\iota_r(k)) - 1) = 0$ identically by Lemma 3.3(1), so $z(\rho(\iota_r(k)) - 1) = 0$.
  - *Case 2: $r \in S$.* Write $S = T \cup \{r\}$ with $r \notin T$, so $|T| = |S| - 1 \le i_0$. By Proposition 3.5(3), $\mathcal{N}_S = v \partial_r$ and $\mathcal{N}_T = v \mathrm{Nm}_r$, whence
    $$\sigma\bigl(z (\rho(\iota_r(k)) - 1)\bigr) = \sigma\bigl(\delta' (n^2 \delta')^{i_0} v \cdot n \partial_r (\rho(\iota_r(k)) - 1)\bigr) = \sigma\bigl(\delta' (n^2 \delta')^{i_0} \mathcal{N}_T Z_{r, k}\bigr).$$
    By the induction hypothesis at $(T, i_0)$, there exists $Y_T \in R$ such that $\sigma((n^2 \delta')^{i_0} \mathcal{N}_T) = \sigma(Y_T \mathrm{Nm})$. Since $\delta'$ commutes with $\mathcal{N}_T$ and $\mathrm{Nm}$, we obtain
    $$\sigma\bigl(\delta' (n^2 \delta')^{i_0} \mathcal{N}_T Z_{r, k}\bigr) = \sigma(Y_T \cdot \delta' \mathrm{Nm} Z_{r, k}) = 0.$$

Applying Lemma 3.3(2) to $z$ across the product group $\Gamma = \prod_{r \in J} \Gamma_r$ yields
$$\sigma\bigl((n^2 \delta')^i \mathcal{N}_S\bigr) = \sigma(n z) = \sigma(z \Psi \mathrm{Nm}).$$
Setting $Y := z \Psi \in R$ completes the induction. $\square$

*(Remark on the quadratic factor $n^2$: one factor of $n$ absorbs $n \partial_r (\rho(\iota_r(k)) - 1) \equiv \mathrm{Nm}_r Z_{r,k}$ to make $z$ right-invariant under $\Gamma$ mod $\ker\sigma$, and the second factor of $n$ converts that right-invariant element into a left multiple of $\mathrm{Nm}$ via the Higman witness $\sum g^{-1} \Psi g = n$. That explains why the denominator-clearing bound in Section 5 carries $(n_0 c^2)^{|J|+1}$ with $c^2$ per place!)*

### Proposition 3.8 (Theorem B2 — Finite-Field Transfer of the $(0,0)$-Entry Equals Determinant)
Let $F$ be a finite field, $N \ge 1$, $G = \mathrm{GL}_N(F)$, and let $H \le G$ be the stabilizer of the line $F e_0$, i.e., $H = \{g \in G : g_{i, 0} = 0 \text{ for all } i > 0\}$. Let $\mathrm{first} : H \to F^\times$ be the homomorphism $g \mapsto g_{0,0}$. Then the group transfer $\mathrm{Ver}_{H \to G}(\mathrm{first}) : G \to F^\times$ equals the determinant $\det : G \to F^\times$. Consequently, for any homomorphism $\chi : F^\times \to A$ into a finite abelian group $A$, $\mathrm{Ver}_{H \to G}(\chi \circ \mathrm{first}) = \chi \circ \det$.

**Proof.** Put $q = |F|$. Every transvection $t_{ij}(a) = I + a E_{ij}$ ($i \neq j$, $a \in F$) has order dividing $p = \mathrm{char}(F) \mid q$, whereas $|F^\times| = q - 1$ is coprime to $q$. Therefore any homomorphism $\phi : G \to F^\times$ kills every transvection, hence kills $\mathrm{SL}_N(F)$ (which is generated by transvections). Since every $g \in G$ factors as $g = \mathrm{diag}(\det g, 1, \dots, 1) \cdot s$ with $s \in \mathrm{SL}_N(F)$, it suffices to verify $\mathrm{Ver}_{H \to G}(\mathrm{first})(d) = \det(d)$ on diagonal matrices $d = \mathrm{diag}(d_0, \dots, d_{N-1})$ — in fact, even just on $d = \mathrm{diag}(u, 1, \dots, 1)$ for $u \in F^\times$, though we compute it directly on all diagonal $d$!

Let $d = \mathrm{diag}(d_0, \dots, d_{N-1})$. Recall that left cosets $G / H$ biject with lines $L \in \mathbb{P}^{N-1}(F)$ via $g H \leftrightarrow g(F e_0)$. Partition $\mathbb{P}^{N-1}(F)$ into orbits under the cyclic subgroup $\langle d \rangle$. For any orbit $\mathcal{O}$ of size $r$ represented by a line $L = F v$ ($v = (v_0, \dots, v_{N-1}) \neq 0$), pick $g \in G$ with first column $v$ and choose coset representatives $g, d g, \dots, d^{r-1} g$ for $\mathcal{O}$. Then $d \cdot (d^k g) = d^{k+1} g$ for $k < r - 1$ contributes $1 \in H$, while $d \cdot (d^{r-1} g) = g \cdot (g^{-1} d^r g)$ contributes $\mathrm{first}(g^{-1} d^r g) = \lambda$, the unique scalar with $d^r v = \lambda v$.

Now classify lines $L = F v \in \mathbb{P}^{N-1}(F)$ by their first nonzero coordinate index $m \in \{0, \dots, N-1\}$: each such line has a unique representative $v$ with $v_i = 0$ for $i < m$ and $v_m = 1$. Since $d$ is diagonal, $d$ preserves this partition, and on the $q^{N-1-m}$ lines with leading coordinate $v_m = 1$, $d^r v = \lambda v$ immediately forces $\lambda = d_m^r$. Grouping these $q^{N-1-m}$ lines into $\langle d \rangle$-orbits of sizes $r_1, \dots, r_s$ with $\sum r_t = q^{N-1-m}$, the product of all orbit contributions from stratum $m$ is
$$\prod_{t=1}^{s} d_m^{r_t} = d_m^{q^{N-1-m}} = d_m,$$
because $x^q = x$ for every $x \in F^\times$! Multiplying over all strata $m = 0, \dots, N-1$ gives
$$\mathrm{Ver}_{H \to G}(\mathrm{first})(d) = \prod_{m=0}^{N-1} d_m = \det(d).$$
Functoriality of the group transfer under homomorphisms $\chi : F^\times \to A$ yields $\mathrm{Ver}_{H \to G}(\chi \circ \mathrm{first}) = \chi \circ \mathrm{Ver}_{H \to G}(\mathrm{first}) = \chi \circ \det$. $\square$

### Proposition 3.9 (Parahoric Reduction Bridge and Residue Logarithms)
Let $w$ be a finite place of $E$ with residue field $\mathbb{F}_w$ of cardinality $q$, and let $\mathrm{red} : \mathrm{GL}_N(\mathcal{O}_w) \to \mathrm{GL}_N(\mathbb{F}_w)$ be entrywise reduction modulo $\varpi$.
1. For $g \in \mathrm{GL}_N(\mathcal{O}_w)$, $\mathrm{red}(g)$ lies in the residue line stabilizer $H \le \mathrm{GL}_N(\mathbb{F}_w)$ if and only if $g$ lies in the block parahoric subgroup $P_{\min(1, \cdot)}$ (blocks of sizes $1$ and $N-1$).
2. For $g \in P_{\min(1, \cdot)}$, $\mathrm{first}(\mathrm{red}(g)) = \overline{g_{00}}$ and $\det(\mathrm{red}(g)) = \overline{\det g}$.
3. For every $g \in I_1$ (pro-$p$ Iwahori), $\det(\mathrm{red}(g)) = 1$ and $\mathrm{first}(\mathrm{red}(g)) = 1$.
4. If $m \mid (q - 1)$ and $u \in \mathcal{O}_w^\times$ has residue $\bar{u}$ generating $\mathbb{F}_w^\times$, there exists a group homomorphism $\mathrm{ind} : \mathbb{F}_w^\times \to \mathbb{Z}/m\mathbb{Z}$ with $\mathrm{ind}(\bar{u}) = 1 \pmod m$.

**Proof.** Parts (1)–(3) follow directly from the definitions of $P_{\min(1, \cdot)}$ ($v_w(g_{i0}) < 1$ for $i > 0$) and $I_1$ (upper unitriangular modulo $\varpi$). For (4), $\mathbb{F}_w^\times$ is cyclic of order $q - 1$ generated by $\bar{u}$, so the discrete logarithm to base $\bar{u}$ maps $\mathbb{F}_w^\times \xrightarrow{\sim} \mathbb{Z}/(q-1)\mathbb{Z} \twoheadrightarrow \mathbb{Z}/m\mathbb{Z}$, sending $\bar{u}$ to $1 \pmod m$. $\square$

### Definition 3.10 and Proposition 3.11 (Group-Ring Logarithms and Transfer Lift)
Let $\Gamma$ be a finite group, $\rho : \Gamma \to R^\times$ a homomorphism, $c : \Gamma \to \mathbb{Z}/m\mathbb{Z}$ a homomorphism, and $f : \mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}$ any weight function. Define the weighted norm
$$W_\rho(c, f) := \sum_{g \in \Gamma} f(c(g)) \cdot \rho(g) \in R.$$
Let $\Lambda : \mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}$ denote the least-absolute-residue lift: for $m \ge 1$, $\Lambda$ sends each $x \in \mathbb{Z}/m\mathbb{Z}$ to its unique integer representative in $(-m/2, m/2] \cap \mathbb{Z} = [-\lfloor (m-1)/2 \rfloor, \lfloor m/2 \rfloor]$ with $\Lambda(x) \equiv x \pmod m$ (explicitly, taking the standard representative $r \in \{0, \dots, m-1\}$, $\Lambda(x) = r$ if $r \le \lfloor m/2 \rfloor$ and $\Lambda(x) = r - m$ otherwise, which gives $\{-(s-1), \dots, s\}$ for even $m = 2s$ and $\{-s, \dots, s\}$ for odd $m = 2s + 1$, covering all $m$ residue classes in both parities; for $m = 0$, $\Lambda = \mathrm{id}_{\mathbb{Z}}$). For a subgroup $H \le \Gamma$ with fixed left coset representatives $\{h_\eta : \eta \in \Gamma / H\}$, define:
- the coset norms $\mathrm{Tr}_H := \sum_{\eta \in \Gamma/H} \rho(h_\eta)$ and $\mathrm{Tr}'_H := \sum_{\eta \in \Gamma/H} \rho(h_\eta^{-1})$;
- for $g, x \in \Gamma$, the unique element $p_H(g, x) \in H$ determined by $g x = h_{[g x]} p_H(g, x)$;
- for an additive map $B : (\mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}) \to R$, the *coset derivative*
  $$\partial_H(B) := -\mathrm{Tr}_H \cdot B(\Lambda) \cdot \mathrm{Tr}'_H \in R.$$

Then:
1. *(Weight shift rules)* $W_\rho(c, 1) = \mathrm{Nm}_\Gamma$; $\rho(g) W_\rho(c, f) = W_\rho(c, f(\cdot - c(g)))$; and $W_\rho(c, f) \rho(g) = W_\rho(c, f(\cdot - c(g)))$.
2. *(Coset-component expansion)* For any $f : H \to \mathbb{Z}$ and $x \in \Gamma$,
   $$\mathrm{Tr}_H \cdot \Bigl(\sum_{p \in H} f(p) \rho(p)\Bigr) \cdot \rho(x^{-1}) = \sum_{g \in \Gamma} f(p_H(g, x)) \rho(g).$$
   In particular, $\mathrm{Tr}_H \cdot \mathrm{Nm}_H = \mathrm{Nm}_\Gamma$.
3. *(Group-ring transfer lift)* Let $\sigma : R \to S$ be a ring homomorphism with $\sigma(m \cdot 1_R) = 0$, and let $a : H \to \mathbb{Z}/m\mathbb{Z}$ be a homomorphism. Then
   $$\sigma\bigl(\mathrm{Tr}_H \cdot W_{\rho|_H}(a, \Lambda) \cdot \mathrm{Tr}'_H\bigr) = \sigma\bigl(W_\rho(\mathrm{Ver}_{H \to \Gamma}(a), \Lambda)\bigr).$$

**Proof.** Part (1) is immediate by reindexing $g \mapsto h^{-1} g$ or $g h^{-1}$ and using $c(h^{-1} g) = c(g) - c(h)$. For (2), the map $(\eta, p) \mapsto h_\eta p x^{-1}$ is a bijection $(\Gamma/H) \times H \xrightarrow{\sim} \Gamma$ with inverse $g \mapsto ([g x], p_H(g, x))$, since $(h_\eta p x^{-1}) x = h_\eta p$ implies $p_H(h_\eta p x^{-1}, x) = p$.

For (3), by definition of the group transfer with transversal $\{h_\eta\}$, $\mathrm{Ver}_{H \to \Gamma}(a)(g) = \sum_{\eta \in \Gamma/H} a(p_H(g, h_\eta))$ in $\mathbb{Z}/m\mathbb{Z}$. Expanding $\mathrm{Tr}'_H = \sum_{\eta} \rho(h_\eta^{-1})$ and applying (2) to each $\eta$ expresses $\mathrm{Tr}_H \cdot W_{\rho|_H}(a, \Lambda) \cdot \mathrm{Tr}'_H$ as $\sum_{g \in \Gamma} \bigl(\sum_\eta \Lambda(a(p_H(g, h_\eta)))\bigr) \rho(g)$. For every $g \in \Gamma$, the integer weight $\sum_\eta \Lambda(a(p_H(g, h_\eta)))$ is congruent modulo $m$ to $\Lambda(\mathrm{Ver}_{H \to \Gamma}(a)(g))$. Because $\sigma(m \cdot 1_R) = 0$, replacing every integer weight by a congruent weight modulo $m$ leaves the image under $\sigma$ unchanged. $\square$

### Lemma 3.12 (Diamond-Difference Identity and Right-Shift Coset Factorization)
Let $\sigma : R \to S$ be a ring homomorphism with $\sigma(m \cdot 1_R) = 0$.
1. If $c : \Gamma \to \mathbb{Z}/m\mathbb{Z}$ is a homomorphism and $\gamma \in \Gamma$ satisfies $c(\gamma) = 1 \pmod m$, then
   $$\sigma\bigl((\rho(\gamma) - 1) W_\rho(c, \Lambda)\bigr) = -\sigma(\mathrm{Nm}_\Gamma).$$
2. Let $H \le \Gamma$, $a : H \to \mathbb{Z}/m\mathbb{Z}$ be a homomorphism, and $B : (\mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}) \to R$ be an additive map satisfying $B(f) \rho(p) = B(f(\cdot - a(p)))$ for all $f$ and all $p \in H$. Then for every $g \in \Gamma$ there exists $Q \in R$ such that
   $$\sigma\bigl(B(\Lambda) \cdot \mathrm{Tr}'_H \cdot (\rho(g) - 1)\bigr) = \sigma(B(1) \cdot Q).$$

**Proof.** For (1), Proposition 3.11(1) gives $(\rho(\gamma) - 1) W_\rho(c, \Lambda) = W_\rho(c, \Lambda(\cdot - 1) - \Lambda)$. For every $x \in \mathbb{Z}/m\mathbb{Z}$, $\Lambda(x - 1) - \Lambda(x) \equiv -1 \pmod m$. Since $\sigma(m \cdot 1_R) = 0$, this maps under $\sigma$ to $\sigma(W_\rho(c, -1)) = -\sigma(\mathrm{Nm}_\Gamma)$.

For (2), right-multiplying $\mathrm{Tr}'_H = \sum_\eta \rho(h_\eta^{-1})$ by $\rho(g)$ permutes the cosets $\eta \mapsto g \cdot \eta$: writing $g h_\eta = h_{g \cdot \eta} p_H(g, h_\eta)$, we have $h_{g \cdot \eta}^{-1} g = p_H(g, h_\eta) h_\eta^{-1}$, so reindexing by the bijection $\eta \mapsto g \cdot \eta$ gives
$$\mathrm{Tr}'_H \cdot (\rho(g) - 1) = \sum_{\eta \in \Gamma/H} \bigl(\rho(p_H(g, h_\eta)) - 1\bigr) \rho(h_\eta^{-1}).$$
Put $k_\eta := a(p_H(g, h_\eta)) \in \mathbb{Z}/m\mathbb{Z}$. For each $\eta$, the shift property gives $B(\Lambda) \rho(p_H(g, h_\eta)) = B(\Lambda(\cdot - k_\eta))$. Since $\Lambda(x - k_\eta) - \Lambda(x) \equiv -\Lambda(k_\eta) \pmod m$ for every $x \in \mathbb{Z}/m\mathbb{Z}$ and $\sigma(m \cdot 1_R) = 0$, we obtain
$$\sigma\bigl(B(\Lambda) (\rho(p_H(g, h_\eta)) - 1)\bigr) = \sigma\bigl(B(\Lambda(\cdot - k_\eta) - \Lambda)\bigr) = -\Lambda(k_\eta) \sigma(B(1)).$$
Setting $Q := -\sum_{\eta \in \Gamma/H} \Lambda(k_\eta) \rho(h_\eta^{-1}) \in R$ gives the claim. $\square$

### Theorem 3.13 (Theorem B3 — Quadratic-Shift Vanishing Modulo $m/(2k)$ and Original Exact-Order Refinement)
1. *(Quadratic-shift vanishing — corresponding to the shift-vanishing lemma of Section 7.2)* Let $k \in \mathbb{N}$ and let $\sigma : R \to S$ be a reduction modulo $m / (2k)$. If an additive map $C : (\mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}) \to R$ kills $f(\cdot - k) - f$ for every $f : \mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}$, then $\sigma(C(\Lambda)) = 0$.
2. *(Exact universal-order trichotomy — original refinement proved here, not formalized in the cited Lean source [6])* Let $m \ge 1$, $k \ge 1$, $d = \gcd(k, m)$, and consider the universal quotient of additive functionals $C : (\mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}) \to \mathbb{Z}/m\mathbb{Z}$ killing all $k$-shifts $f(\cdot - k) - f$. The exact additive order of $C(\Lambda)$ across all such functionals equals
   $$\mathrm{ord}(m, k) = \begin{cases} 2d & \text{if } 2 \mid m \text{ and } 2 \nmid d, \\ d & \text{otherwise.} \end{cases}$$
   In particular, the factor $2k$ in (1) is attained whenever $2k \mid m$ and $k$ is odd (for instance $m = 12, k = 3$ where $\mathrm{ord} = 6 = 2k$), whereas when $2 \mid d$ (such as $k = n!$ with $n \ge 2$ and even $m$) the factor $2$ in $2k$ is an artifact of the quadratic difference identity costing at most one power of $2$ (and zero powers for odd prime powers $m = \ell^\nu$).

**Proof.** For (1), define the quadratic weight $f(x) := \Lambda(x)(\Lambda(x) + k) \in \mathbb{Z}$ for $x \in \mathbb{Z}/m\mathbb{Z}$. Modulo $m$, $\Lambda(x - k) \equiv \Lambda(x) - k$, so
$$f(x - k) - f(x) + 2k \Lambda(x) \equiv (\Lambda(x) - k)\Lambda(x) - \Lambda(x)(\Lambda(x) + k) + 2k \Lambda(x) = 0 \pmod{m}.$$
Hence there exists $q : \mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}$ such that $(f(\cdot - k) - f) + 2k \cdot \Lambda = m \cdot q$ pointwise. Applying $C$ and using $C(f(\cdot - k) - f) = 0$ gives $2k \cdot C(\Lambda) = m \cdot C(q)$. Because $\sigma$ is a reduction modulo $m/(2k)$, $\sigma(C(\Lambda)) = 0$.

For (2), an additive functional $C : (\mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}) \to \mathbb{Z}/m\mathbb{Z}$ annihilates all $k$-shifts $f(\cdot - k) - f$ if and only if $C(\delta_x)$ depends only on $x \bmod d$, so $C(\Lambda)$ is an arbitrary $\mathbb{Z}/m\mathbb{Z}$-linear combination of the $d$ coset sums $S(r) := \sum_{j=0}^{q_0 - 1} \Lambda(j d + r) \pmod{m}$ ($0 \le r < d$, $q_0 := m/d$). Since $\Lambda(x) \equiv x \pmod m$ for every $x \in \mathbb{Z}/m\mathbb{Z}$, we have identically in $\mathbb{Z}/m\mathbb{Z}$:
$$S(r) \equiv \sum_{j=0}^{q_0 - 1} (j d + r) = d \cdot \frac{q_0(q_0 - 1)}{2} + q_0 r \pmod{m}.$$
Inspect the two parity cases for $q_0 = m/d$:
- *If $q_0$ is odd:* Then $(q_0 - 1)/2 \in \mathbb{Z}$, so $d \frac{q_0(q_0-1)}{2} = m \frac{q_0-1}{2} \equiv 0 \pmod m$ and $S(r) \equiv q_0 r \pmod m$. Thus $d S(r) \equiv m r \equiv 0 \pmod m$ for all $r$; at $d = 1$ we have $S(0) \equiv 0$ (order $1 = d$), while for $d \ge 2$ the element $S(1) \equiv q_0 \pmod m$ has exact additive order $m/\gcd(q_0, m) = d$.
- *If $q_0$ is even (forcing $m = d q_0$ even):* Then $d \frac{q_0(q_0-1)}{2} = \frac{m}{2}(q_0 - 1) \equiv \frac{m}{2} \pmod m$, so $S(r) \equiv \frac{m}{2} + q_0 r \pmod m$.
  - When $d$ is even, $\frac{m}{2} = q_0 \cdot \frac{d}{2}$, so $S(r) \equiv q_0(r + d/2) \pmod m$ is annihilated by $d$ for every $r$, and as $r$ varies over $\mathbb{Z}/d\mathbb{Z}$ the residue $r + d/2$ attains $1 \pmod d$ (giving $S(r) \equiv q_0 \pmod m$ of exact order $d$).
  - When $d$ is odd, $2 d S(r) \equiv d m + 2 m r \equiv 0 \pmod m$ for all $r$, while $S(0) \equiv m/2 \pmod m$ has exact order $2$. If $d = 1$ this immediately gives exact order $2 = 2d$; if $d \ge 2$, then $S(1) - S(0) \equiv q_0 \pmod m$ has order $d$ coprime to $2$, so the subgroup generated by $\{S(r)\}$ has exact exponent $\mathrm{lcm}(2, d) = 2d$.

Because $q_0$ is even with $d$ odd if and only if $2 \mid m$ and $2 \nmid d$ (equivalently $2 \nmid (m - d)$), the exact universal additive order is $2d$ when $2 \mid m$ and $2 \nmid d$, and $d$ otherwise. $\square$

### Theorem 3.14 (Theorem B4 — Higman Conversion of Coset-Derivative Commutators)
Let $\sigma : R \to S$ satisfy $\sigma(m \cdot 1_R) = 0$, let $H \le \Gamma$ be a subgroup, let $a : H \to \mathbb{Z}/m\mathbb{Z}$ be a homomorphism, and let $B : (\mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}) \to R$ be an additive map satisfying:
1. $B(f) \rho(p) = B(f(\cdot - a(p)))$ for all $f : \mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}$ and $p \in H$;
2. $\rho(p) B(1) = B(1)$ for all $p \in H$.

Suppose $\Psi, L \in R$ and $n \in \mathbb{N}$ satisfy $\sum_{p \in H} \rho(p)^{-1} \Psi \rho(p) = n \cdot 1_R$, $L \rho(g) = L$ for all $g \in \Gamma$, and $L B(1) = 0$. If $R$ has no $|H|$-torsion, then for every $g \in \Gamma$ there exists $Z \in R$ such that
$$\sigma\bigl(n \cdot \partial_H(B) (\rho(g) - 1)\bigr) = \sigma(\mathrm{Nm}_\Gamma \cdot Z) \qquad \text{and} \qquad L Z = 0.$$

**Proof.** By Lemma 3.12(2), there exists $Q \in R$ such that $\sigma(B(\Lambda) \mathrm{Tr}'_H (\rho(g) - 1)) = \sigma(B(1) Q)$. By Lemma 3.3(2) applied to $H$ and $B(1)$, $n B(1) = \mathrm{Nm}_H \Psi B(1)$. Set $Z := -\Psi B(1) Q \in R$. Then:
$$\sigma\bigl(n \cdot \partial_H(B) (\rho(g) - 1)\bigr) = -\sigma(\mathrm{Tr}_H) \cdot n \sigma\bigl(B(\Lambda) \mathrm{Tr}'_H (\rho(g) - 1)\bigr) = -\sigma(\mathrm{Tr}_H \cdot n B(1) \cdot Q) = \sigma\bigl(\mathrm{Tr}_H \mathrm{Nm}_H (-\Psi B(1) Q)\bigr) = \sigma(\mathrm{Nm}_\Gamma \cdot Z),$$
using Proposition 3.11(2) ($\mathrm{Tr}_H \mathrm{Nm}_H = \mathrm{Nm}_\Gamma$). Moreover, since $L \rho(p) = L$ for all $p \in H$,
$$|H| \cdot (L \Psi B(1)) = L \Bigl(\sum_{p \in H} \rho(p)\Bigr) \Psi B(1) = L \cdot (\mathrm{Nm}_H \Psi B(1)) = L \cdot (n B(1)) = n (L B(1)) = 0.$$
Since $R$ has no $|H|$-torsion, $L \Psi B(1) = 0$, hence $L Z = -(L \Psi B(1)) Q = 0$. $\square$

---

## 4. Tied Traces, Henselian Congruence Idempotents, and the One-Place Dictionary

We now specialize to the automorphic setting of IC-2 and IC-3. Fix base data $D$ of rank $n \ge 1$ and stabilizer bound $c$, and fix a finite family $Q = \{w_j : j \in J\}$ of Taylor–Wiles auxiliary places (modulo $\ell^\nu$, all off base level $D$). Let $\varphi_j$ and $\gamma_j$ denote the geometric Frobenius element and tame inertia generator attached to $w_j$. For each $j \in J$, write $\rho_j : \mathrm{GL}_n(\mathbb{F}_{w_j}) \to \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ for the $j$-th factor of $\rho_Q$, and $\rho_{j, H} : H_j \to \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ for its restriction to the residue line stabilizer $H_j \le \mathrm{GL}_n(\mathbb{F}_{w_j})$.

### Definition 4.1 and Proposition 4.2 (Local Choices at Auxiliary Places)
A *local choice* at $w_j$ consists of a uniformizer $\varpi_j \in E_{w_j}^\times$, a unit $u_j \in \mathcal{O}_{w_j}^\times$, and a homomorphism $\mathrm{ind}_j : \mathbb{F}_{w_j}^\times \to \mathbb{Z}/\ell^\nu\mathbb{Z}$ such that:
- the local Artin map sends $\varpi_j$ to the class of $\varphi_j$ and $u_j$ to the class of $\gamma_j$;
- $\mathrm{ind}_j(\bar{u}_j) = 1 \pmod{\ell^\nu}$.

Given a local choice $P_j = (\varpi_j, u_j, \mathrm{ind}_j)$, define:
- $\mathrm{ind}_{j, \mathrm{line}} := \mathrm{ind}_j \circ \mathrm{first} : H_j \to \mathbb{Z}/\ell^\nu\mathbb{Z}$;
- $\mathrm{ind}_{j, \det} := \mathrm{ind}_j \circ \det : \mathrm{GL}_n(\mathbb{F}_{w_j}) \to \mathbb{Z}/\ell^\nu\mathbb{Z}$;
- the diamond element $\langle \gamma_j \rangle := \mathrm{diag}(\bar{u}_j, 1, \dots, 1) \in \mathrm{GL}_n(\mathbb{F}_{w_j})$.

Then:
1. Every auxiliary place $w_j$ admits a local choice $P_j$.
2. $\mathrm{Ver}_{H_j \to \mathrm{GL}_n(\mathbb{F}_{w_j})}(\mathrm{ind}_{j, \mathrm{line}}) = \mathrm{ind}_{j, \det}$.
3. $\mathrm{ind}_{j, \det}(\langle \gamma_j \rangle) = 1 \pmod{\ell^\nu}$.

**Proof.** By local class field theory at $w_j$, there exists a tame unit $u_j \in \mathcal{O}_{w_j}^\times$ whose residue generates $\mathbb{F}_{w_j}^\times$ and whose Artin symbol is $\gamma_j$, and a uniformizer $\varpi_j$ whose Artin symbol is $\varphi_j$. Since $\ell^\nu \mid (q_{w_j} - 1)$, Proposition 3.9(4) produces $\mathrm{ind}_j$ with $\mathrm{ind}_j(\bar{u}_j) = 1$. Part (2) is Proposition 3.8, and (3) follows from $\det \langle \gamma_j \rangle = \bar{u}_j$. $\square$

### Proposition 4.3 (Parahoric Eigenspace Lifting from Residue Groups)
Let $j \in J$, let $P_j$ be a local choice at $w_j$, let $\psi : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{C}^\times$ be an additive character, and let $y \in \mathcal{F}_D(Q)$.
1. If $\rho_{j, H}(k) y = y$ for all $k \in H_j$ with $\mathrm{first}(k) = 1$ and $\det(k) = 1$, then $y$ is fixed by the pro-$p$ Iwahori subgroup $I_1 \le \mathrm{GL}_n(E_{w_j})$ under $\pi_{w_j}$.
2. If $\rho_{j, H}(k) y = \psi(\mathrm{ind}_{j, \mathrm{line}}(k)) y$ for all $k \in H_j$, then $y$ lies in the line-parahoric eigenspace for $P_{\min(1, \cdot)}$ with character $k \mapsto \psi(\mathrm{ind}_j(\overline{k_{00}}))$.
3. If $\rho_j(k) y = \psi(\mathrm{ind}_{j, \det}(k)) y$ for all $k \in \mathrm{GL}_n(\mathbb{F}_{w_j})$, then $y$ lies in the maximal-compact eigenspace for $\mathrm{GL}_n(\mathcal{O}_{w_j})$ with character $k \mapsto \psi(\mathrm{ind}_j(\overline{\det k}))$.

**Proof.** For (1), every $g \in I_1$ lies in $P_{\min(1, \cdot)}$ and by Proposition 3.9(3) has $\det(\mathrm{red}(g)) = 1$ and $\mathrm{first}(\mathrm{red}(g)) = 1$. By IC-3(3), $\pi_{w_j}(g) y = \rho_{j, H}(\mathrm{red}(g)) y = y$. For (2), $I_1$-invariance follows from (1) (since $\mathrm{first}(k) = 1 \implies \psi(0) = 1$), and for $k \in P_{\min(1, \cdot)}$, IC-3(3) and Proposition 3.9(1)–(2) give $\pi_{w_j}(k) y = \rho_{j, H}(\mathrm{red}(k)) y = \psi(\mathrm{ind}_j(\overline{k_{00}})) y$. Part (3) is identical with $\mathrm{GL}_n(\mathcal{O}_{w_j})$ and $\det$. $\square$

### Proposition 4.4 (Hecke-Algebra Membership of Twisted Characteristic Polynomials)
Let $L$ be any finite family of auxiliary places, let $a : G_E \to \mathcal{O}_{\overline{\mathbb{Q}}_\ell}^\times$ be a character, and define the twisted Galois representations $N(x)(g) := a(g) \rho_x(g)$ for every isotypic space $x$. Then for every $g \in G_E$ and every $i \in \mathbb{N}$, the function $x \mapsto \mathrm{coeff}_i(\mathrm{charpoly}(N(x)(g)))$ on $\mathcal{E}(L)$ belongs to the integral Hecke algebra $\mathbb{T}(L)$.

**Proof.** First, for any split place $w \nmid \ell$ off level $L$ and any $k \in \mathbb{N}$, the $k$-th Hecke operator $T_{w, k}$ acts on every isotypic form in $x \in \mathcal{E}(L)$ by its eigenvalue $\lambda_{w,k}(x)$ and preserves $\mathcal{F}_{\mathrm{int}}$ by IC-3(2), so $x \mapsto \iota_\ell(\lambda_{w,k}(x))$ belongs to $\mathbb{T}(L)$. Because the $i$-th coefficient of the Hecke polynomial at $w$ is $(-1)^{n-i} q_w^{\binom{n-i}{2}} \lambda_{w, n-i}(x)$ (for $i \le n$, and $0$ for $i > n$), the Hecke-polynomial coefficient function lies in $\mathbb{T}(L)$.

Now consider the refined filter $\mathcal{F}_{\mathrm{Frob}}(E, g) = \mathcal{F}_{\mathrm{Frob}}(E) \sqcap \varphi^{-1}(\mathcal{N}_g)$ of most Frobenius data $y = (w, A, \varphi)$ tending to $g$ (Section 1.2). By IC-3(4), $\mathcal{F}_{\mathrm{Frob}}(E, g)$ is a proper (nontrivial) filter. Moreover, for each $x \in \mathcal{E}(L)$ and any $\eta > 0$, continuity of $h \mapsto \mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(h)))$ at $g$ yields a neighborhood $U \in \mathcal{N}_g$ on which $\|\mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(\varphi))) - \mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(g)))\|_\ell \le \eta$, while IC-3(4) supplies a set in $\mathcal{F}_{\mathrm{Frob}}(E)$ on which $\|\mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(\varphi)) - \iota_\ell(H_{x, w}))\|_\ell \le \eta$. Intersecting these two sets inside $\mathcal{F}_{\mathrm{Frob}}(E, g)$ and applying the ultrametric triangle inequality gives $\|\iota_\ell(\mathrm{coeff}_i(H_{x, w})) - \mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(g)))\|_\ell \le \eta$; hence $\iota_\ell(\mathrm{coeff}_i(H_{x, w})) \to \mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(g)))$ along $\mathcal{F}_{\mathrm{Frob}}(E, g)$ for every $x \in \mathcal{E}(L)$. Because almost all finite places $w$ are off level $L$ (IC-3(4)), the set of Frobenius data with $w$ off level $L$ belongs to $\mathcal{F}_{\mathrm{Frob}}(E) \subseteq \mathcal{F}_{\mathrm{Frob}}(E, g)$, and on every such datum the tuple $x \mapsto \iota_\ell(\mathrm{coeff}_i(H_{x, w}))$ lies in $\mathbb{T}(L)$ by the previous paragraph. Since $\mathbb{T}(L)$ is closed in the product topology (IC-3(2)), the limit function $x \mapsto \mathrm{coeff}_i(\mathrm{charpoly}(\rho_x(g)))$ lies in $\mathbb{T}(L)$. Finally, scaling an $n \times n$ matrix by $a(g) \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$ multiplies the $i$-th coefficient of its characteristic polynomial by $a(g)^{n-i} \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$, and $\mathbb{T}(L)$ is an $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-algebra. $\square$

### Theorem 4.5 (Explicit Henselian Congruence-Class Idempotent in the Hecke Algebra)
Under the notation of Proposition 4.4, call two isotypic spaces $x, x'$ *congruent* (written $x \equiv_N x'$) if
$$\bigl\|\mathrm{coeff}_i(\mathrm{charpoly}(N(x)(g))) - \mathrm{coeff}_i(\mathrm{charpoly}(N(x')(g)))\bigr\|_\ell < 1 \qquad \forall g \in G_E,\; \forall i \in \mathbb{N}.$$
Assume $\|\mathrm{coeff}_i(\mathrm{charpoly}(N(x)(g)))\|_\ell \le 1$ for all $x \in \mathcal{E}(L)$, $g \in G_E$, and $i \in \mathbb{N}$. Then for every isotypic space $\pi$, there exists $A \in \mathbb{T}(L)$ such that $A(x) = 1$ whenever $x \equiv_N \pi$, and $A(x) = 0$ whenever $x \not\equiv_N \pi$.

**Proof.** This is an explicit constructive instance of idempotent lifting for finite algebras over Henselian local rings (Stacks Project, Tag 04GG [11]). For each $x' \in \mathcal{E}(L)$ with $x' \not\equiv_N \pi$, pick $(g, i)$ such that $\|\mathrm{coeff}_i(\mathrm{charpoly}(N(x')(g))) - \mathrm{coeff}_i(\mathrm{charpoly}(N(\pi)(g)))\|_\ell \ge 1$. Let $b_{x'} := \mathrm{coeff}_i(\mathrm{charpoly}(N(x')(g))) \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$ and define $u_{x'} \in \mathbb{T}(L)$ by
$$u_{x'}(x) := b_{x'} - \mathrm{coeff}_i(\mathrm{charpoly}(N(x)(g))),$$
which lies in $\mathbb{T}(L)$ by Proposition 4.4. Clearly $u_{x'}(x') = 0$. For any $x \equiv_N \pi$, the ultrametric triangle inequality gives $\|u_{x'}(x)\|_\ell \ge 1$ (otherwise $\|b_{x'} - \mathrm{coeff}_i(N(\pi)(g))\|_\ell \le \max(\|u_{x'}(x)\|_\ell, \|\mathrm{coeff}_i(N(x)(g)) - \mathrm{coeff}_i(N(\pi)(g))\|_\ell) < 1$, a contradiction).

Form the finite product $u_{\mathrm{sep}} := \prod_{x' \not\equiv_N \pi} u_{x'} \in \mathbb{T}(L)$. Then $u_{\mathrm{sep}}(x) = 0$ for all $x \not\equiv_N \pi$, while $\|u_{\mathrm{sep}}(x)\|_\ell \ge 1$ (so $u_{\mathrm{sep}}(x)^{-1} \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$) for all $x \equiv_N \pi$. Define
$$A := 1 - \prod_{y \in \mathcal{E}(L),\; y \equiv_N \pi} \bigl(1 - u_{\mathrm{sep}}(y)^{-1} \cdot u_{\mathrm{sep}}\bigr) \in \mathbb{T}(L).$$
If $x \not\equiv_N \pi$, then $u_{\mathrm{sep}}(x) = 0$, so every factor in the product is $1$ and $A(x) = 1 - 1 = 0$. If $x \equiv_N \pi$, the factor at $y = x$ equals $1 - u_{\mathrm{sep}}(x)^{-1} u_{\mathrm{sep}}(x) = 0$, so the product vanishes and $A(x) = 1$. $\square$

### Definition 4.6 (Hecke Trace Elements, Tame Traces, and the Tied Ideal)
Under the hypotheses of Proposition 4.4:
1. For any polynomial $P \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ and $h, g \in G_E$, the function
   $$\mathrm{tr}_N[P(h) g](x) := \mathrm{tr}\bigl(P(N(x)(h)) N(x)(g)\bigr)$$
   lies in $\mathbb{T}(L)$ (since the trace is $-\mathrm{coeff}_{n-1}$ of the characteristic polynomial, expanding $P(h) = \sum c_k h^k$ expresses $\mathrm{tr}_N[P(h) g]$ as an $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-linear combination of traces at $h^k g$, which lie in $\mathbb{T}(L)$ by Proposition 4.4).
2. At an auxiliary place $w_j$ of $Q$, define the *tame trace*
   $$\mathrm{tameTr}_j(P, g) := \mathrm{tr}_N[P(\varphi_j) \gamma_j g] - \mathrm{tr}_N[P(\varphi_j) g] = \mathrm{tr}_N[(\gamma_j - 1) g P(\varphi_j)] \in \mathbb{T}(Q).$$
   In particular, $\mathrm{tameTr}_j(1, g) = \mathrm{tr}_N[(\gamma_j - 1) g]$.
3. Given polynomials $H_j \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ ($j \in J$), define the *tied ideal* $\mathfrak{a}(H) \subseteq \mathbb{T}(Q)[\alpha_j : j \in J]$ to be the ideal generated by all elements of the two forms (for $g \in G_E$, $j \in J$):
   $$\ell^\nu \cdot \mathrm{tr}_N[g], \qquad \mathrm{tr}_N[(\gamma_j - 1) g] - \alpha_j \cdot \mathrm{tr}_N[(\varphi_j - 1) H_j(\varphi_j) g].$$

### Lemma 4.7 (Fourier Character-Basis Operator Identity for Weighted Sums)
Fix $j \in J$, a finite group $\Gamma$ acting on $\mathcal{F}_D(Q)$ via $\rho : \Gamma \to \mathcal{L}_j$, a homomorphism $\chi : \Gamma \to \mathbb{Z}/\ell^\nu\mathbb{Z}$, a weight $w : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}$, a shift $s_0 \in \mathbb{Z}/\ell^\nu\mathbb{Z}$, a scalar $\zeta \in \mathbb{C}$, a $\mathbb{C}$-linear map $B : \mathcal{F}_D(Q) \to \mathcal{F}$, and an operator $B_W \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ with $B_W(y) = B(W_\rho(\chi, w) y)$. Suppose $f : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{C}$ satisfies $f(u - s_0) - \zeta f(u) = w(u)$ for all $u$, and suppose $r, s \in \mathbb{T}(Q)$ satisfy:
> for every $x \in \mathcal{E}(Q)$, every character $\psi : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{C}^\times$ with $\psi(s_0) \neq \zeta$, and every $z \in x \cap \mathcal{F}_D(Q)$ on which $\rho(\gamma) z = \psi(\chi(\gamma)) z$ for all $\gamma \in \Gamma$, one has $\iota_\ell^{-1}(r(x)) z = \iota_\ell^{-1}(s(x)) B(z)$.

Then $W_\rho(\chi, w) \cdot \mathrm{hecke}(r) = B_W \cdot \mathrm{hecke}(s)$ in $\mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$.

**Proof.** Since $\mathcal{F}_D(Q)$ is spanned by its intersections with $x \in \mathcal{E}(Q)$, it suffices to verify the identity on an arbitrary $y \in x \cap \mathcal{F}_D(Q)$. Define the linear map $T : \mathbb{C}^{\mathbb{Z}/\ell^\nu\mathbb{Z}} \to \mathcal{F}_D(Q)$ by
$$T(F) := \sum_{\gamma \in \Gamma} \bigl(F(\chi(\gamma) - s_0) - \zeta F(\chi(\gamma))\bigr) \rho(\gamma) y.$$
Because $\rho(\gamma) \in \mathcal{L}_j$ preserves each isotypic space, $T(F) \in x \cap \mathcal{F}_D(Q)$ for all $F$. For any character $\psi : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{C}^\times$, reindexing the sum by left translation $\delta \mapsto \gamma^{-1} \delta$ yields $\rho(\gamma) T(\psi) = \psi^{-1}(\chi(\gamma)) T(\psi)$, so $T(\psi)$ is an eigenvector of $\rho$ with character $\psi^{-1} \circ \chi$. Moreover, if $\psi^{-1}(s_0) = \zeta$, then $\psi(\chi(\gamma) - s_0) - \zeta \psi(\chi(\gamma)) = (\psi(-s_0) - \zeta) \psi(\chi(\gamma)) = 0$ for all $\gamma$, so $T(\psi) = 0$.

Therefore, on every character $\psi$, either $T(\psi) = 0$ or the hypothesis applies to $z = T(\psi)$ and $\psi^{-1}$, giving $\iota_\ell^{-1}(r(x)) T(\psi) = \iota_\ell^{-1}(s(x)) B(T(\psi))$. Since the additive characters form a $\mathbb{C}$-basis of $\mathbb{C}^{\mathbb{Z}/\ell^\nu\mathbb{Z}}$, this linear identity holds for all $F$, and in particular at $F = f$, where $T(f) = W_\rho(\chi, w) y$. Because $\mathrm{hecke}(r)$ and $\mathrm{hecke}(s)$ act on $y \in x$ by the scalars $\iota_\ell^{-1}(r(x))$ and $\iota_\ell^{-1}(s(x))$, we conclude $(W_\rho(\chi, w) \mathrm{hecke}(r))(y) = (B_W \mathrm{hecke}(s))(y)$. $\square$

### Theorem 4.8 (One-Place Dictionary for the Tame Generator and Norm Annihilation)
Assume $N(x) = a \cdot \rho_x$ with $a(\gamma_j) = 1$ for every $j \in J$, and let $P_j$ be a local choice at $w_j$.
1. *(Pointwise diamond dictionary)* If $y \in x \cap \mathcal{F}_D(Q)$ satisfies $\rho_j(k) y = \psi(\mathrm{ind}_{j, \det}(k)) y$ for all $k \in \mathrm{GL}_n(\mathbb{F}_{w_j})$, then for every $p \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ and $g \in G_E$,
   $$\iota_\ell^{-1}\bigl(\mathrm{tameTr}_j(p, g)(x)\bigr) \cdot y = \iota_\ell^{-1}\bigl(\mathrm{tr}_N[p(\varphi_j) g](x)\bigr) \cdot (\rho_j(\langle\gamma_j\rangle) - 1) y.$$
2. *(Weighted norm identity)* For every weight $f : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}$, $p \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, and $g \in G_E$,
   $$W_{\rho_j}(\mathrm{ind}_{j, \det}, f) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(p, g)) = (\rho_j(\langle\gamma_j\rangle) - 1) \, W_{\rho_j}(\mathrm{ind}_{j, \det}, f) \cdot \mathrm{hecke}(\mathrm{tr}_N[p(\varphi_j) g]).$$
3. *(Norm annihilation of tame traces)* For every $i \in J$ and $g \in G_E$,
   $$\mathrm{Nm}_i \cdot \mathrm{hecke}\bigl(\mathrm{tr}_N[(\gamma_i - 1) g]\bigr) = 0.$$

**Proof.** For (1), we may assume $y \neq 0$. By Proposition 4.3(3), $y$ lies in the maximal-compact eigenspace with character $k \mapsto \psi(\mathrm{ind}_j(\overline{\det k}))$. Since $\det(\mathrm{diag}_i(u_j)) = u_j$ for every $0 \le i < n$ and $\mathrm{ind}_j(\bar{u}_j) = 1$, all $n$ diagonal scalars equal $\psi(1)$. By IC-2(2) (parahoric compatibility with block function $0$), the linear polynomial $X - \iota_\ell(\psi(1))$ kills $\rho_x(\gamma_j)$. Since $a(\gamma_j) = 1$, we get $N(x)(\gamma_j) = \iota_\ell(\psi(1)) \cdot I_n$, so
$$\mathrm{tameTr}_j(p, g)(x) = \bigl(\iota_\ell(\psi(1)) - 1\bigr) \mathrm{tr}_N[p(\varphi_j) g](x).$$
On the other hand, Proposition 4.2(3) gives $\rho_j(\langle\gamma_j\rangle) y = \psi(1) y$, so $(\rho_j(\langle\gamma_j\rangle) - 1) y = (\psi(1) - 1) y$. Applying $\iota_\ell^{-1}$ gives (1).

For (2), apply Lemma 4.7 with $\Gamma = \mathrm{GL}_n(\mathbb{F}_{w_j})$, $\chi = \mathrm{ind}_{j,\det}$, $s_0 = 0$, $\zeta = 0$ (so $\psi(0) = 1 \neq 0$ for every character $\psi$), and $B = \rho_j(\langle\gamma_j\rangle) - 1$.

For (3), take a local choice $P_i$ (Proposition 4.2(1)) and specialize (2) to $p = 1$ and $f = 1$. Since $W_{\rho_i}(\mathrm{ind}_{i,\det}, 1) = \mathrm{Nm}_i$ and $(\rho_i(\langle\gamma_i\rangle) - 1) \mathrm{Nm}_i = 0$ by Lemma 3.3(1), we obtain $\mathrm{Nm}_i \cdot \mathrm{hecke}(\mathrm{tr}_N[(\gamma_i - 1) g]) = 0$. $\square$

### Theorem 4.9 (One-Place Dictionary for Frobenius and Integral $U$-Operators)
Assume $N(x) = a \cdot \rho_x$ with $a(\gamma_j) = 1$ for every $j \in J$, and fix a local choice $P_j = (\varpi_j, u_j, \mathrm{ind}_j)$ at $w_j$. For any $p \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, define the operator $p(\tilde{U}_j) \in \mathrm{End}_{\mathbb{C}}(\mathcal{F})$ by evaluating $p_{\mathrm{tw}}(X) := p(a(\varphi_j) X)$ at $U_j := T_{I_1, \mathrm{diag}(\varpi_j, 1, \dots, 1)}$.
1. *(Pointwise Frobenius dictionary)* If $y \in x \cap \mathcal{F}_D(Q)$ satisfies $\rho_{j, H}(k) y = \psi(\mathrm{ind}_{j, \mathrm{line}}(k)) y$ for all $k \in H_j$ with $\psi(n!) \neq 1$, then for every $p \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ and $g \in G_E$,
   $$\iota_\ell^{-1}\bigl(\mathrm{tameTr}_j(p, g)(x)\bigr) \cdot y = \iota_\ell^{-1}\bigl(\mathrm{tameTr}_j(1, g)(x)\bigr) \cdot p(\tilde{U}_j) y.$$
2. *(Pro-$p$ Iwahori invariance of line-weighted norms)* For every $f : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}$ and $y \in \mathcal{F}_D(Q)$, the vector $W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f) y$ lies in $\mathcal{F}^{I_1}$.
3. *(Integral local operator realization)* For every $p \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, there exists an additive map $B : (\mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}) \to \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ taking values in $\mathcal{L}_j$ such that
   $$B(f) y = p(\tilde{U}_j) \bigl(W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f) y\bigr) \qquad \forall f : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z},\; \forall y \in \mathcal{F}_D(Q).$$

**Proof.** For (1), $\psi(n!) \neq 1$ means $\psi(\mathrm{ind}_j(\bar{u}_j))^{n!} = \psi(1)^{n!} = \psi(n!) \neq 1$. By Proposition 4.3(2), $y$ lies in the line-parahoric eigenspace for $P_{\min(1, \cdot)}$ with character $k \mapsto \psi(\mathrm{ind}_j(\overline{k_{00}}))$. Put $T := \rho_x(\gamma_j) - 1 = N(x)(\gamma_j) - 1$ (since $a(\gamma_j) = 1$). Applying IC-2(3) with $G = \iota_\ell^{-1}(p_{\mathrm{tw}})$ and $M = N(x)(g)$ yields
$$\iota_\ell^{-1}\bigl(\mathrm{tr}(T N(x)(g))\bigr) \cdot p(\tilde{U}_j) y = \iota_\ell^{-1}\bigl(\mathrm{tr}(p_{\mathrm{tw}}(\rho_x(\varphi_j)) T N(x)(g))\bigr) \cdot y.$$
Because $p_{\mathrm{tw}}(\rho_x(\varphi_j)) = p(a(\varphi_j) \rho_x(\varphi_j)) = p(N(x)(\varphi_j))$ and $\mathrm{tr}(p(N(x)(\varphi_j)) (N(x)(\gamma_j) - 1) N(x)(g)) = \mathrm{tameTr}_j(p, g)(x)$ by Definition 4.6(2), this proves (1).

For (2), if $k \in H_j$ has $\mathrm{first}(k) = 1$, then $\mathrm{ind}_{j,\mathrm{line}}(k) = 0$, so Proposition 3.11(1) gives $\rho_{j, H}(k) W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f) = W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f)$; Proposition 4.3(1) then gives $I_1$-invariance.

For (3), for each $f$, $W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f)$ lies in $\mathcal{L}_j$ and maps into $\mathcal{F}^{I_1}$ by (2), so IC-3(3) yields $B(f) \in \mathcal{L}_j$ acting as $p(\tilde{U}_j) \circ W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f)$. Additivity of $f \mapsto B(f)$ follows from linearity of $p(\tilde{U}_j)$ and additivity of $f \mapsto W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f)$. $\square$

### Theorem 4.10 (Quadratic-Shift Frobenius Congruence Modulo $\ell^\nu / (2\cdot n!)$)
In the setting of Theorem 4.9, let $B$ realize $p(\tilde{U}_j) \circ W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, \cdot)$ as in Theorem 4.9(3), and let $\sigma : \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q)) \to R$ be a reduction modulo $\ell^\nu / (2\cdot n!)$. Then for every $g \in G_E$,
$$\sigma\bigl(B(\Lambda) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(1, g))\bigr) = \sigma\bigl(W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, \Lambda) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(p, g))\bigr).$$

**Proof.** Define the additive difference map $\mathcal{E} : (\mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}) \to \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ by
$$\mathcal{E}(f) := B(f) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(1, g)) - W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, f) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(p, g)).$$
For every $f : \mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}$, apply Lemma 4.7 with $\Gamma = H_j$, $\chi = \mathrm{ind}_{j, \mathrm{line}}$, shift $s_0 = n! \pmod{\ell^\nu}$, root $\zeta = 1$, and $B_{\mathrm{lin}} = p(\tilde{U}_j)$. Every character $\psi$ with $\psi(n!) \neq 1$ satisfies the pointwise hypothesis by Theorem 4.9(1), so Lemma 4.7 gives $\mathcal{E}(f(\cdot - n!) - f) = 0$ for all $f$. Applying Theorem 3.13(1) (quadratic-shift vanishing with $k = n!$) yields $\sigma(\mathcal{E}(\Lambda)) = 0$. $\square$

### Theorem 4.11 (Line-Stabilizer Invariance and Unitary Root-Chain Annihilation)
Let $j \in J$, let $P_j$ be a local choice at $w_j$, and let $B : (\mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}) \to \mathcal{L}_j$ realize $p(\tilde{U}_j) \circ W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, \cdot)$ as in Theorem 4.9(3).
1. *(Line-stabilizer invariance)* For every $k \in H_j$, $\rho_{j, H}(k) \cdot B(1) = B(1)$.
2. *(Root-chain annihilation)* Suppose $p(X) = (X - q_{w_j}^t) H(X)$ for $t \ge 0$ and $H \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, and let $\delta \in \mathbb{T}(Q)$. Suppose that for every base-level eigensystem $x \in \mathcal{E}(\emptyset)$ with $\delta(x) \neq 0$, the Hecke polynomial of $x$ at $w_j$ has a root chain of length $t + 1$ at scale $a(\varphi_j)^{-1}$ with cofactor dividing $H$ (viewed in $\mathbb{C}[X]$ via $\iota_\ell^{-1}$). Then
   $$\mathrm{hecke}(\delta) \cdot \mathrm{Nm} \cdot B(1) = 0.$$

**Proof.** For (1), let $k \in H_j$ and lift $k$ via surjectivity of reduction modulo $\varpi_{w_j}$ to $g_0 \in P_{\min(1, \cdot)}$ (Proposition 3.9(1)). For any $y \in \mathcal{F}_D(Q)$, the vector $z := W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, 1) y$ is fixed by $H_j$ (Lemma 3.3(1)) and by $I_1$ (Theorem 4.9(2)), so $z$ lies in the trivial parahoric eigenspace for $P_{\min(1, \cdot)}$. By IC-2(4), $U_j$ preserves this eigenspace, hence so does $p(\tilde{U}_j)$, so $B(1) y = p(\tilde{U}_j) z$ is fixed by $P_{\min(1, \cdot)}$ and in particular by $g_0$, i.e., $\rho_{j, H}(k) B(1) y = B(1) y$.

For (2), let $F$ be the positive-definite translation-invariant Hermitian form of IC-3(6), and put $S := \mathrm{Nm} \cdot B(1)$. For every $y \in \mathcal{F}_D(Q)$, $S y$ is fixed by $\rho_Q(\prod_i \mathrm{GL}_n(\mathbb{F}_{w_i}))$ (Lemma 3.3(1)), hence lies in $\mathcal{F}_D(\emptyset)$ by IC-3(1). Moreover, $\mathrm{hecke}(\delta)$ commutes with $S$ because $\mathbb{T}(Q)$ commutes with $\rho_Q$ and $\mathcal{L}_j$ (IC-3(2)).

Take any base-level eigensystem $x \in \mathcal{E}(\emptyset)$ with $\delta(x) \neq 0$ and any $w \in x \cap \mathcal{F}_D(\emptyset) \setminus \{0\}$. Because $w$ is off level at $w_j$, $w$ is a spherical Hecke eigenvector at $w_j$ whose Hecke polynomial has a root chain of length $t + 1$ at scale $a(\varphi_j)^{-1}$ with cofactor dividing $H$. By Theorem 4.9(2), $W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, 1) y \in \mathcal{F}^{I_1}$. Applying Corollary 2.11 (Theorem A3) with $d = a(\varphi_j)$ and $R = H$ yields $F(w, B(1) y) = 0$. Since $w \in \mathcal{F}_D(\emptyset)$ is fixed by $\rho_Q(g)$ for every $g \in \prod_i \mathrm{GL}_n(\mathbb{F}_{w_i})$ and $F$ is translation-invariant, $F(w, \rho_Q(g) B(1) y) = F(\rho_Q(g) w, \rho_Q(g) B(1) y) = F(w, B(1) y) = 0$, so summing over $g$ gives $F(w, S y) = 0$.

Now replace $y$ by $y' := \mathrm{hecke}(\delta) y \in \mathcal{F}_D(Q)$. Because $\mathrm{hecke}(\delta)$ commutes with $S$, we have $\mathrm{hecke}(\delta) S y = S y'$. By the preceding paragraph applied to $y'$, for every base-level eigensystem $x \in \mathcal{E}(\emptyset)$ and every $w \in x \cap \mathcal{F}_D(\emptyset)$:
- if $\delta(x) = 0$, then $\mathrm{diag}(\delta) w = 0$, so $F(\mathrm{diag}(\delta) w, S y') = 0$;
- if $\delta(x) \neq 0$, then $F(w, S y') = 0$, so $F(\mathrm{diag}(\delta) w, S y') = \overline{\iota_\ell^{-1}(\delta(x))} F(w, S y') = 0$.

Since $\mathcal{F}_D(\emptyset)$ is spanned by the intersections $x \cap \mathcal{F}_D(\emptyset)$ ($x \in \mathcal{E}(\emptyset)$), conjugate-linearity of $F$ in the first variable yields $F(\mathrm{diag}(\delta) w, S y') = 0$ for every $w \in \mathcal{F}_D(\emptyset)$. Taking $w := S y \in \mathcal{F}_D(\emptyset)$ gives $\mathrm{diag}(\delta) w = \mathrm{hecke}(\delta) S y = S y'$, hence
$$F\bigl(\mathrm{hecke}(\delta) S y, \mathrm{hecke}(\delta) S y\bigr) = F(S y', S y') = 0.$$
Since $F$ is positive definite, $\mathrm{hecke}(\delta) S y = 0$ for all $y \in \mathcal{F}_D(Q)$. $\square$

---

## 5. The Multi-Place Deformed Norm Family and Top-Coefficient Denominator Clearing

We now assemble the single-place first-order operators $\partial_j$, prove that their commuting product $\mathcal{N} = \prod_{j\in J}(\mathrm{Nm}_j + \alpha_j \partial_j)$ annihilates the multivariable tied ideal $\mathfrak{a}(H)$ and factors through the base norm modulo $\ell^\nu / (2\cdot n!)$, and deduce the denominator-clearing theorem for common Ribet elements.

### Theorem 5.1 (Construction of the Single-Place First-Order Derivative $\partial_j$)
Let $Q = \{w_j : j \in J\}$ be a finite family of auxiliary Taylor–Wiles places off base level $D$, let $N(x) = a \cdot \rho_x$ with $a(\gamma_j) = 1$ for all $j \in J$, and fix $j \in J$, $H \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, $t \ge 1$, and $\delta \in \mathbb{T}(Q)$. Suppose that for every base-level eigensystem $x \in \mathcal{E}(\emptyset)$ with $\delta(x) \neq 0$, the Hecke polynomial of $x$ at $w_j$ has a root chain of length $t$ at scale $a(\varphi_j)^{-1}$ with cofactor dividing $H$. Let $\sigma : \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q)) \to R$ be a reduction modulo $\ell^\nu / (2\cdot n!)$.

Then there exists an integral local operator $\partial_j \in \mathcal{L}_j$ such that:
1. *(Norm kills tame trace)* $\mathrm{Nm}_j \cdot \mathrm{hecke}(\mathrm{tr}_N[(\gamma_j - 1) g]) = 0$ for all $g \in G_E$;
2. *(First-order tie congruence)* For all $g \in G_E$,
   $$\sigma\bigl(\partial_j \cdot \mathrm{hecke}(\mathrm{tr}_N[(\gamma_j - 1) g])\bigr) = \sigma\bigl(\mathrm{Nm}_j \cdot \mathrm{hecke}(\mathrm{tr}_N[(\varphi_j - 1) H(\varphi_j) g])\bigr);$$
3. *(Higman-annihilated commutator)* For every $k \in \mathrm{GL}_n(\mathbb{F}_{w_j})$, there exists $Z \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ such that
   $$\sigma\bigl(c \cdot \partial_j (\rho_j(k) - 1)\bigr) = \sigma(\mathrm{Nm}_j \cdot Z) \qquad \text{and} \qquad \mathrm{hecke}(\delta) \cdot \mathrm{Nm} \cdot Z = 0.$$

**Proof.** Write $t = t' + 1$ with $t' \ge 0$, pick a local choice $P_j$ at $w_j$ (Proposition 4.2(1)), and set $p(X) := (X - q_{w_j}^{t'}) H(X) \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$. By Theorem 4.9(3), choose an additive map $B : (\mathbb{Z}/\ell^\nu\mathbb{Z} \to \mathbb{Z}) \to \mathcal{L}_j$ realizing $p(\tilde{U}_j) \circ W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, \cdot)$. Define
$$\partial_j := \partial_{H_j}(B) = -\mathrm{Tr}_{H_j} \cdot B(\Lambda) \cdot \mathrm{Tr}'_{H_j}.$$
Since $\mathrm{Tr}_{H_j}, B(\Lambda), \mathrm{Tr}'_{H_j} \in \mathcal{L}_j$, we have $\partial_j \in \mathcal{L}_j$. Property (1) is Theorem 4.8(3).

For property (2), note first that $\sigma(\ell^\nu \cdot 1) = 0$ (Proposition 3.2(1)), and since $\ell^\nu \mid (q_{w_j} - 1)$, we have $\sigma(q_{w_j} \cdot 1) = 1_R$. Consequently, for any $g \in G_E$, expanding $p(X) - (X - 1) H(X) = (1 - q_{w_j}^{t'}) H(X)$ shows
$$\sigma\bigl(\mathrm{hecke}(\mathrm{tr}_N[p(\varphi_j) g])\bigr) = \sigma\bigl(\mathrm{hecke}(\mathrm{tr}_N[(\varphi_j - 1) H(\varphi_j) g])\bigr).$$
Because $\mathrm{Tr}'_{H_j} \in \mathcal{L}_j$ commutes with $\mathrm{hecke}(\mathbb{T}(Q))$ (IC-3(2)), we compute in $R$:
$$\begin{aligned}
\sigma\bigl(\partial_j \cdot \mathrm{hecke}(\mathrm{tr}_N[(\gamma_j - 1) g])\bigr)
&= -\sigma(\mathrm{Tr}_{H_j}) \, \sigma\bigl(B(\Lambda) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(1, g))\bigr) \, \sigma(\mathrm{Tr}'_{H_j}) \\
&= -\sigma\bigl(\mathrm{Tr}_{H_j} \cdot W_{\rho_{j, H}}(\mathrm{ind}_{j, \mathrm{line}}, \Lambda) \cdot \mathrm{Tr}'_{H_j}\bigr) \, \sigma\bigl(\mathrm{hecke}(\mathrm{tameTr}_j(p, g))\bigr) && \text{(Theorem 4.10)} \\
&= -\sigma\bigl(W_{\rho_j}(\mathrm{ind}_{j, \det}, \Lambda) \cdot \mathrm{hecke}(\mathrm{tameTr}_j(p, g))\bigr) && \text{(Prop. 3.11(3) \& 4.2(2))} \\
&= -\sigma\bigl((\rho_j(\langle\gamma_j\rangle) - 1) W_{\rho_j}(\mathrm{ind}_{j, \det}, \Lambda)\bigr) \, \sigma\bigl(\mathrm{hecke}(\mathrm{tr}_N[p(\varphi_j) g])\bigr) && \text{(Theorem 4.8(2))} \\
&= \sigma(\mathrm{Nm}_j) \, \sigma\bigl(\mathrm{hecke}(\mathrm{tr}_N[(\varphi_j - 1) H(\varphi_j) g])\bigr) && \text{(Lemma 3.12(1) \& } q_{w_j} \equiv 1\text{)},
\end{aligned}$$
which establishes (2).

For property (3), IC-3(5) supplies $\Psi \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ with $\sum_{h \in H_j} \rho_{j, H}(h)^{-1} \Psi \rho_{j, H}(h) = c \cdot \mathrm{id}$. For every $h \in H_j$, $B(f) \rho_{j, H}(h) = B(f(\cdot - \mathrm{ind}_{j, \mathrm{line}}(h)))$ by Proposition 3.11(1), and $\rho_{j, H}(h) B(1) = B(1)$ by Theorem 4.11(1). Putting $L := \mathrm{hecke}(\delta) \cdot \mathrm{Nm}$, we have $L \rho_j(k) = L$ for all $k \in \mathrm{GL}_n(\mathbb{F}_{w_j})$ (Lemma 3.3(1)) and $L B(1) = 0$ by Theorem 4.11(2). Finally, $\mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ is embedded in $\mathrm{End}_{\mathbb{C}}(\mathcal{F}_D(Q))$ and is therefore torsion-free (in particular has no $|H_j|$-torsion). Applying Theorem 3.14 gives $Z \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ satisfying (3). $\square$

### Theorem 5.2 (Theorem C — The Multi-Place Deformed Norm Family)
Under the hypotheses of Theorem 5.1, let $H = (H_j)_{j \in J}$ be polynomials in $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, let $t \ge 1$, let $\delta' \in \mathbb{T}(Q)$, and assume that for every $j \in J$ and every base-level eigensystem $x \in \mathcal{E}(\emptyset)$ with $\delta'(x) \neq 0$, the Hecke polynomial of $x$ at $w_j$ has a root chain of length $t$ at scale $a(\varphi_j)^{-1}$ with cofactor dividing $H_j$. Let $\sigma : \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q)) \to R$ be a reduction modulo $\ell^\nu / (2\cdot n!)$.

Then there exist families of integral operators $\{\mathcal{N}_S : S \subseteq J\}$ and $\{Y_S : S \subseteq J\}$ in $\mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ such that:
1. $\mathrm{hecke}(s)$ commutes with $\mathcal{N}_S$ for all $s \in \mathbb{T}(Q)$ and $S \subseteq J$;
2. $\mathcal{N}_\emptyset = \mathrm{Nm}$;
3. *(Annihilation of the tied ideal)* For every $G \in \mathfrak{a}(H) \subseteq \mathbb{T}(Q)[\alpha_j : j \in J]$,
   $$\sigma\Bigl(\sum_{S \subseteq J} \mathcal{N}_{S^c} \cdot \mathrm{hecke}\bigl([G]_{\alpha_S}\bigr)\Bigr) = 0;$$
4. *(Factorization through the base norm)* For every $S \subseteq J$,
   $$\sigma\bigl((c^2 \cdot \mathrm{hecke}(\delta'))^{|J|} \mathcal{N}_S\bigr) = \sigma(Y_S \cdot \mathrm{Nm}), \qquad \text{with } Y_\emptyset = (c^2 \cdot \mathrm{hecke}(\delta'))^{|J|}.$$

**Proof.** For each $j \in J$, Theorem 5.1 yields $\partial_j \in \mathcal{L}_j$ satisfying properties (1)–(3). Since the subalgebras $\mathcal{L}_j$ ($j \in J$) commute pairwise (IC-3(2)) and contain $\rho_j(\mathrm{GL}_n(\mathbb{F}_{w_j}))$, Proposition 3.5 defines the family $\mathcal{N}_S$ satisfying (1), (2), and the one-coordinate splitting property Proposition 3.5(3).

By IC-3(5) applied to the full product group $\Gamma = \prod_{j\in J} \mathrm{GL}_n(\mathbb{F}_{w_j})$, there exists $\Psi \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ with $\sum_{g \in \Gamma} \rho_Q(g)^{-1} \Psi \rho_Q(g) = c \cdot \mathrm{id}$. Because $\mathrm{hecke}(\delta')$ commutes with $\rho_Q$ and every $\mathcal{N}_S$, Theorem 3.7 applied at exponent $i = |J| \ge |S|$ produces $Y_S \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ satisfying (4) with $Y_\emptyset = (c^2 \cdot \mathrm{hecke}(\delta'))^{|J|}$.

For (3), it suffices to show that for every $G \in \mathfrak{a}(H)$ and every multiplier $G' \in \mathbb{T}(Q)[\alpha]$,
$$\sigma\Bigl(\sum_{S \subseteq J} \mathcal{N}_{S^c} \cdot \mathrm{hecke}\bigl([G' G]_{\alpha_S}\bigr)\Bigr) = 0.$$
By induction on the ideal span defining $\mathfrak{a}(H)$ (linearity handles $0$ and sums, and associativity $(G' G_1) G_2 = G' (G_1 G_2)$ handles polynomial scalar multiplication), we reduce to the two types of generators $G$:
- If $G = \ell^\nu \cdot \mathrm{tr}_N[g]$, every coefficient $[G' G]_{\alpha_S}$ is divisible by $\ell^\nu$, and $\sigma(\ell^\nu \cdot 1) = 0$.
- If $G = \mathrm{tr}_N[(\gamma_j - 1) g] - \alpha_j \mathrm{tr}_N[(\varphi_j - 1) H_j(\varphi_j) g]$, Theorem 5.1(1)–(2) and Proposition 3.6 yield exact vanishing under $\sigma$. $\square$

### Lemma 5.3 (Higman Base Preimages and Power-Difference Divisibility)
1. *(Higman preimage)* There exists $\Psi \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ such that $(\mathrm{Nm} \cdot \Psi)(y) = c \cdot y$ for every base-level form $y \in \mathcal{F}_D(\emptyset)$.
2. *(Power-difference divisibility)* For any $A, \delta_0 \in \mathbb{T}(Q)$, $n_0 \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$, and $k \in \mathbb{N}$,
   $$(\delta_0 - n_0) \;\Big|\; (c^2 A \delta_0)^k - (n_0 c^2)^k A^k \qquad \text{in } \mathbb{T}(Q).$$
3. *(Action on $\delta_0$-eigenvectors)* If $\mathrm{hecke}(\delta_0)(y) = n_0 y$, then $\mathrm{hecke}((c^2 A \delta_0)^i s)(y) = (n_0 c^2)^i \mathrm{hecke}(A^i s)(y)$ for all $i \in \mathbb{N}$ and $s \in \mathbb{T}(Q)$.

**Proof.** For (1), take $\Psi$ from IC-3(5) with $\sum_{g\in\Gamma} \rho_Q(g)^{-1} \Psi \rho_Q(g) = c \cdot \mathrm{id}$. Any $y \in \mathcal{F}_D(\emptyset)$ is fixed by $\rho_Q(g)$ (IC-3(1)), so $(\mathrm{Nm} \cdot \Psi)(y) = \sum_g \rho_Q(g)^{-1} \Psi \rho_Q(g) y = c y$. For (2), notice $c^2 A \delta_0 - (n_0 c^2) A = (\delta_0 - n_0) c^2 A$, and apply $(x - y) \mid (x^k - y^k)$ in the commutative ring $\mathbb{T}(Q)$. Part (3) follows immediately from (2) since $\mathrm{hecke}(\delta_0 - n_0)(y) = 0$. $\square$

### Lemma 5.4 (Top-Term Survival Under Contraction)
Let $A, \delta_0 \in \mathbb{T}(Q)$, $n_0 \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$, $u, l, y \in \mathcal{F}_D(Q)$, $d, i \in \mathbb{N}$, $\{Y_S : S \subseteq J\} \subseteq \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$, and $\{\mathrm{coef}_S : S \subseteq J\} \subseteq \mathbb{T}(Q)$ satisfy:
- $\mathrm{Nm}(u) = d c \cdot l$, $\mathrm{hecke}(A \delta_0)(l) = n_0 \cdot \mathrm{hecke}(A)(y)$, and $\mathrm{hecke}(\delta_0)(y) = n_0 y$;
- $Y_\emptyset = \mathrm{hecke}(c^2 A \delta_0)^i$;
- $\mathrm{hecke}(\mathrm{coef}_S)(y) = 0$ for every proper subset $S \subsetneq J$.

Then, putting $\delta := c^2 A \delta_0$ and $n_1 := n_0 c^2$,
$$\sum_{S \subseteq J} Y_{S^c} \bigl(\mathrm{Nm} \cdot \mathrm{hecke}(\delta \cdot \mathrm{coef}_S)(u)\bigr) = n_1^{i+1} d c \cdot \mathrm{hecke}\bigl(A^{i+1} \mathrm{coef}_J\bigr)(y).$$

**Proof.** For any $s \in \mathbb{T}(Q)$, since $\mathrm{Nm}$ commutes with $\mathrm{hecke}(\delta s)$,
$$(\mathrm{Nm} \cdot \mathrm{hecke}(\delta s))(u) = \mathrm{hecke}(c^2 A \delta_0 s)(\mathrm{Nm}(u)) = d c \cdot c^2 \mathrm{hecke}(s)\bigl(\mathrm{hecke}(A \delta_0)(l)\bigr) = n_1 d c \cdot \mathrm{hecke}(A s)(y).$$
Applying $Y_{S^c}$ to this with $s = \mathrm{coef}_S$ shows that every term $S \subsetneq J$ vanishes because $\mathrm{hecke}(\mathrm{coef}_S)(y) = 0$. Only $S = J$ (with $S^c = \emptyset$) survives, and Lemma 5.3(3) gives
$$Y_\emptyset\bigl(\mathrm{hecke}(A \cdot \mathrm{coef}_J)(y)\bigr) = \mathrm{hecke}(\delta^i A \cdot \mathrm{coef}_J)(y) = n_1^i \mathrm{hecke}(A^{i+1} \mathrm{coef}_J)(y).$$
Multiplying by $n_1 d c$ gives the claimed identity. $\square$

### Theorem 5.5 (Theorem D1 — Top-Coefficient Denominator Clearing)
Under the setup of Theorem 5.2, let $A, \delta_0 \in \mathbb{T}(Q)$, $n_0 \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$, and assume:
1. *(Root chains)* For every $j \in J$ and every base-level eigensystem $x \in \mathcal{E}(\emptyset)$ with $(A \delta_0)(x) \neq 0$, the Hecke polynomial of $x$ at $w_j$ has a root chain of length $t \ge 1$ at scale $a(\varphi_j)^{-1}$ with cofactor dividing $H_j$.
2. *(Modulus divisibility)* $2 \cdot n! \, (n_0 c^2)^{|J|+1} \mid \ell^\nu$ in $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$.
3. *(Tied Ribet polynomial)* $\mathcal{D} \in \mathbb{T}(Q)[\alpha_j : j \in J]$ satisfies $(\delta_0 - n_0) \mathcal{D} \in \mathfrak{a}(H)$.
4. *(Base-level form and projection)* $l, y \in \mathcal{F}_D(Q)$ satisfy $l \in \mathcal{F}_D(\emptyset)$, $d \cdot l \in \mathcal{F}_{\mathrm{int}}$ ($d \in \mathbb{N}$), $\mathrm{hecke}(A \delta_0)(l) = n_0 \cdot \mathrm{hecke}(A)(y)$, $\mathrm{hecke}(\delta_0)(y) = n_0 y$, and $\mathrm{hecke}([\mathcal{D}]_{\alpha_S})(y) = 0$ for every proper subset $S \subsetneq J$.

Then
$$d c \cdot \mathrm{hecke}\bigl(A^{|J|+1} [\mathcal{D}]_{\alpha_J}\bigr)(y) \in \mathcal{F}_{\mathrm{int}}.$$

**Proof.** Put $i := |J|$, $i_0 := i + 1$, $\delta := c^2 A \delta_0 \in \mathbb{T}(Q)$, $n_1 := n_0 c^2 \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$, and $\mathrm{coef}_S := [\mathcal{D}]_{\alpha_S} \in \mathbb{T}(Q)$. By hypothesis (2), write $\ell^\nu = (2\cdot n!) (n_1^{i_0} \mu')$ with $\mu' \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$. Note that $n_1^{i_0} \neq 0$ because $\ell^\nu \neq 0$. Since $\mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ has no $(2\cdot n!)$-torsion, Proposition 3.2(2) provides a ring $R$ and a reduction $\sigma : \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q)) \to R$ modulo $\ell^\nu / (2\cdot n!)$ such that $\sigma(a) = \sigma(b) \implies \exists W \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q)),\; a - b = (n_1^{i_0} \mu') W$.

By Theorem 5.2 applied with $\delta' = A \delta_0$, we obtain families $\{\mathcal{N}_S\}$ and $\{Y_S\}$ in $\mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ such that $\mathcal{N}_S$ commutes with $\mathbb{T}(Q)$, $\mathcal{N}$ kills $\mathfrak{a}(H)$ under $\sigma$, $\sigma(\mathrm{hecke}(\delta)^i \mathcal{N}_S) = \sigma(Y_S \mathrm{Nm})$, and $Y_\emptyset = \mathrm{hecke}(\delta)^i$. Define two integral operators in $\mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$:
$$G := \sum_{S \subseteq J} \mathcal{N}_{S^c} \cdot \mathrm{hecke}(\mathrm{coef}_S), \qquad G' := \sum_{S \subseteq J} Y_{S^c} \cdot \mathrm{Nm} \cdot \mathrm{hecke}(\delta \cdot \mathrm{coef}_S).$$
We prove two congruences under $\sigma$:
- *First congruence ($\sigma(n_1^{i_0} \mathrm{hecke}(A^{i_0}) G) = \sigma(\mathrm{hecke}(\delta)^{i_0} G)$):* By Lemma 5.3(2), $\delta^{i_0} - n_1^{i_0} A^{i_0} = v (\delta_0 - n_0)$ in $\mathbb{T}(Q)$, so $(\delta^{i_0} - n_1^{i_0} A^{i_0}) \mathcal{D} \in \mathfrak{a}(H)$ by hypothesis (3). Because $\mathrm{hecke}(s) G = \sum_S \mathcal{N}_{S^c} \mathrm{hecke}([s \mathcal{D}]_{\alpha_S})$ for any $s \in \mathbb{T}(Q)$, Theorem 5.2(3) gives $\sigma(\mathrm{hecke}(\delta^{i_0} - n_1^{i_0} A^{i_0}) G) = 0$.
- *Second congruence ($\sigma(\mathrm{hecke}(\delta)^{i_0} G) = \sigma(G')$):* For every $S \subseteq J$, commuting one copy of $\mathrm{hecke}(\delta)$ past $\mathcal{N}_{S^c}$ gives
  $$\sigma\bigl(\mathrm{hecke}(\delta)^{i_0} \mathcal{N}_{S^c} \mathrm{hecke}(\mathrm{coef}_S)\bigr) = \sigma\bigl(\mathrm{hecke}(\delta)^i \mathcal{N}_{S^c} \cdot \mathrm{hecke}(\delta \cdot \mathrm{coef}_S)\bigr) = \sigma\bigl(Y_{S^c} \mathrm{Nm} \cdot \mathrm{hecke}(\delta \cdot \mathrm{coef}_S)\bigr).$$
  Summing over $S \subseteq J$ gives $\sigma(\mathrm{hecke}(\delta)^{i_0} G) = \sigma(G')$.

Combining both congruences yields $\sigma(n_1^{i_0} \mathrm{hecke}(A^{i_0}) G) = \sigma(G')$, so there exists an integral operator $W \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ such that
$$n_1^{i_0} \mathrm{hecke}(A^{i_0}) G - G' = (n_1^{i_0} \mu') W.$$
Now apply Lemma 5.3(1) to pick $\Psi \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ with $(\mathrm{Nm} \cdot \Psi)(z) = c z$ for all $z \in \mathcal{F}_D(\emptyset)$, and define the **integral** form $u := \Psi(d \cdot l) \in \mathcal{F}_D(Q) \cap \mathcal{F}_{\mathrm{int}}$. Then $\mathrm{Nm}(u) = d c \cdot l$, so Lemma 5.4 yields
$$G'(u) = n_1^{i_0} d c \cdot \mathrm{hecke}(A^{i_0} \mathrm{coef}_J)(y).$$
On the other hand, $G'(u) = n_1^{i_0} \cdot (\mathrm{hecke}(A^{i_0}) G - \mu' W)(u)$. Since $n_1^{i_0} \neq 0$ in $\mathbb{C}$ (via $\iota_\ell^{-1}$), cancelling the scalar $n_1^{i_0}$ gives
$$d c \cdot \mathrm{hecke}(A^{i_0} \mathrm{coef}_J)(y) = \bigl(\mathrm{hecke}(A^{i_0}) G - \mu' W\bigr)(u).$$
Because $\mathrm{hecke}(A^{i_0}) G - \mu' W \in \mathrm{End}_{\mathrm{int}}(\mathcal{F}_D(Q))$ and $u \in \mathcal{F}_{\mathrm{int}}$, the right-hand side lies in $\mathcal{F}_{\mathrm{int}}$. $\square$

### Theorem 5.6 (Theorem D2 — Transfer from Abstract Trace Ideals and Lift-Projection Integrality)
Let $Q$ be off base level $D$, $N(x) = a \cdot \rho_x$ with $a(\gamma_j) = 1$, and assume $\|\mathrm{coeff}_i(\mathrm{charpoly}(N(x)(g)))\|_\ell \le 1$ for all $x \in \mathcal{E}(Q)$, $g \in G_E$, $i \in \mathbb{N}$. Let $\{\delta_i : i \in \mathcal{I}\}$ be a family of functions $\mathcal{E}(Q) \to \overline{\mathbb{Q}}_\ell$, let $\mathcal{X} \subseteq \mathcal{E}(Q)$, $\pi \in \mathcal{X}$, $H = (H_j)_{j \in J} \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]^J$, $t \ge 1$, and fix a finite selection $i_1, \dots, i_r \in \mathcal{I}$ and lift values $n_1, \dots, n_r \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$. Put $n_0 := \prod_{k=1}^r n_k$ and $\delta_0(x) := \prod_{k=1}^r (n_k - \delta_{i_k}(x))$. Suppose:
1. *(Root chains on congruent systems)* For every $j \in J$ and every base-level eigensystem $x \in \mathcal{E}(\emptyset)$ with $\delta_0(x) \neq 0$ and $x \equiv_N \pi$, the Hecke polynomial of $x$ at $w_j$ has a root chain of length $t$ at scale $a(\varphi_j)^{-1}$ with cofactor dividing $H_j$.
2. *(Modulus divisibility)* $2 \cdot n! \, (n_0 c^2)^{|J|+1} \mid \ell^\nu$.
3. *(Common Ribet elements from Paper VIII-A)* Fix $m \in \overline{\mathbb{Q}}_\ell$ and $B \in [0, \infty]$, where $v_\ell(z) = \max\{0, -\log_\ell \|z\|_\ell\}$ ($z \neq 0$) and $v_\ell(0) = \infty$ is the truncated normalized additive $\ell$-adic valuation of Section 1.2. For every $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-subalgebra $S \subseteq (\overline{\mathbb{Q}}_\ell[\alpha_j : j \in J])^{\mathcal{E}(Q)}$ containing all variables $\alpha_j$ and all characteristic-polynomial coefficient functions of $N(x)(g)$, and every $S$-submodule $\mathcal{J}$ containing all $x \mapsto \ell^\nu \mathrm{tr}(N(x)(g))$ and all $x \mapsto \mathrm{tr}((\gamma_j - 1 - \alpha_j (\varphi_j - 1) H_j(\varphi_j)) g)$ (i.e., every trace ideal in the sense of Paper VIII-A), there exists a common Ribet element $f \in S$ for $\{\delta_i\}$ on $\mathcal{X}$ at $\pi$ whose top coefficient $r = [f(\pi)]_{\alpha_J}$ satisfies $v_\ell(m r) \le B$.

Then:
- **(a) (Hecke-algebra realization)** Each $\delta_i$ is the underlying function of an element $\beta_i \in \mathbb{T}(Q)$ vanishing on $\mathcal{X}$, and there exists $f \in \mathbb{T}(Q)[\alpha_j : j \in J]$ such that $\beta_i f \in \mathfrak{a}(H)$ for all $i \in \mathcal{I}$, $[f]_{\alpha_d}(x) = 0$ for all $x \in \mathcal{X}$ and all multi-indices $d < \mathbf{1}_J$, and $v_\ell(m [f]_{\alpha_J}(\pi)) \le B$.
- **(b) (Output Contract OC-1 — Lift-projection integrality)** There exists $s : \mathcal{E}(Q) \to \overline{\mathbb{Q}}_\ell$ with $v_\ell(m s(\pi)) \le B$ such that for all $l, y \in \mathcal{F}_D(\emptyset)$ and $d \in \mathbb{N}$ satisfying:
  - $d \cdot l \in \mathcal{F}_{\mathrm{int}}$,
  - $y$ is supported on $\mathcal{X}$ (meaning $\mathrm{diag}(u)(y) = 0$ whenever $u|_{\mathcal{X}} = 0$), and
  - $y$ agrees with $l$ wherever $\delta_0 \neq 0$ (meaning $\mathrm{diag}(u)(l) = \mathrm{diag}(u)(y)$ whenever $u$ vanishes on $\{\delta_0 = 0\}$),

  one has $d c \cdot \mathrm{diag}(s)(y) \in \mathcal{F}_{\mathrm{int}}$.

**Proof.** For (a), consider the canonical $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-algebra map $\psi : \mathbb{T}(Q)[\alpha] \to (\overline{\mathbb{Q}}_\ell[\alpha])^{\mathcal{E}(Q)}$ evaluating coefficients at each $x \in \mathcal{E}(Q)$, and let $S := \mathrm{im}(\psi)$ and $\mathcal{J} := \psi(\mathfrak{a}(H))$. Since $\psi$ is injective on $\mathbb{T}(Q)[\alpha]$ (elements of $\mathbb{T}(Q)$ are literally functions on $\mathcal{E}(Q)$) and $\mathbb{T}(Q)$ contains all characteristic-polynomial coefficients of $N(x)(g)$ by Proposition 4.4, $(S, \mathcal{J})$ is a trace ideal. Hypothesis (3) therefore produces $f \in \mathbb{T}(Q)[\alpha]$ such that $\psi(f)$ is a common Ribet element for $\{\delta_i\}$ on $\mathcal{X}$ at $\pi$ with $v_\ell(m [f]_{\alpha_J}(\pi)) \le B$. For each $i \in \mathcal{I}$, since $\delta_i$ (as constant polynomial) lies in $S = \mathrm{im}(\psi)$, its constant-coefficient lift $\beta_i \in \mathbb{T}(Q)$ satisfies $\beta_i = \delta_i$; and because $\psi(\beta_i f) \in \mathcal{J} = \psi(\mathfrak{a}(H))$ and $\psi$ is injective, $\beta_i f \in \mathfrak{a}(H)$. This proves (a).

For (b), let $A \in \mathbb{T}(Q)$ be the explicit Henselian congruence-class idempotent of Theorem 4.5 for $\pi$ ($A(x) = 1$ if $x \equiv_N \pi$, $A(x) = 0$ otherwise), and set $\tilde{\delta}_0 := \prod_{k=1}^r (n_k - \beta_{i_k}) \in \mathbb{T}(Q)$, whose underlying function is $\delta_0$. Note that in the quotient ring $\mathbb{T}(Q) / (\mathfrak{a}(H) : f)_{\mathrm{const}}$, every $\beta_i$ maps to $0$, so $\prod_{k=1}^r (n_k - \beta_{i_k}) - \prod_{k=1}^r n_k$ maps to $0$; equivalently, $(\tilde{\delta}_0 - n_0) f \in \mathfrak{a}(H)$.

Define $s \in \mathbb{T}(Q)$ by $s := A^{|J|+1} [f]_{\alpha_J}$. Since $A(\pi) = 1$, we have $s(\pi) = [f]_{\alpha_J}(\pi)$, hence $\|m s(\pi)\|_\ell = \|m [f]_{\alpha_J}(\pi)\|_\ell$, so antitonicity of $v_\ell$ (Section 1.2) yields $v_\ell(m s(\pi)) = v_\ell(m [f]_{\alpha_J}(\pi)) \le B$. Given $l, y \in \mathcal{F}_D(\emptyset)$ and $d \in \mathbb{N}$ satisfying the stated hypotheses:
- Because $\delta_i$ vanishes on $\mathcal{X}$ for all $i$, $\tilde{\delta}_0 - n_0$ vanishes on $\mathcal{X}$, so support of $y$ on $\mathcal{X}$ gives $\mathrm{hecke}(\tilde{\delta}_0)(y) = n_0 y$.
- Because $A \tilde{\delta}_0$ vanishes wherever $\delta_0 = 0$, the agreement hypothesis gives $\mathrm{hecke}(A \tilde{\delta}_0)(l) = \mathrm{hecke}(A \tilde{\delta}_0)(y) = n_0 \cdot \mathrm{hecke}(A)(y)$.
- For every proper subset $S \subsetneq J$, the indicator vector $\mathbf{1}_S < \mathbf{1}_J$, so $[f]_{\alpha_S}$ vanishes on $\mathcal{X}$, hence $\mathrm{hecke}([f]_{\alpha_S})(y) = 0$.
- If $x \in \mathcal{E}(\emptyset)$ satisfies $(A \tilde{\delta}_0)(x) \neq 0$, then $A(x) \neq 0$ (forcing $x \equiv_N \pi$) and $\delta_0(x) \neq 0$, so hypothesis (1) supplies the root chain of length $t$ at every $w_j$.

Applying Theorem 5.5 to $\mathcal{D} = f$ yields $d c \cdot \mathrm{diag}(s)(y) \in \mathcal{F}_{\mathrm{int}}$. $\square$

### Remark 5.7 (Quantitative Non-Vanishing and Conversion from Paper VIII-A [7])
For any finite bound $B \in [0, \infty)$, the truncated normalized additive valuation satisfies $v_\ell(m s(\pi)) \le B \iff \|m s(\pi)\|_\ell \ge \ell^{-B} > 0$ (Section 1.2), which strictly excludes $s(\pi) = 0$ (and $m = 0$) and provides the explicit lower bound needed downstream to convert $s(\pi)$ into a finite-depth denominator clearing factor. When supplying hypothesis (3) from Paper VIII-A (`riemann_hypothesis_261` [7]), whose Ribet/Fitting bounds are stated over the ring of integers $O \subset \overline{\mathbb{Q}}_\ell$ of a finite Galois extension of $\mathbb{Q}_\ell$ using the integer additive valuation $\mathrm{addVal}_O$, applying the normalized length map $\mathrm{normLength}_O(k) = k \cdot v_\ell(\varpi_O)$ converts $\mathrm{addVal}_O(r) \le L_O$ via $\mathrm{normLength}_O(\mathrm{addVal}_O(r)) = v_\ell(r)$ into $v_\ell(r) \le \mathrm{normLength}_O(L_O)$, and subadditivity gives $v_\ell(m r) \le v_\ell(m) + v_\ell(r) \le v_\ell(m) + \mathrm{normLength}_O(L_O)$.

---

## 6. Weak-Lift Hecke Root Chains, Non-Archimedean Diagonal Combination, and Hecke-Stable Complements

In this final mathematical section we prove the three remaining engines required by the downstream denominator-bound assembly: non-Archimedean hyperplane-avoiding diagonal combinations, weak-lift root chains with generic normalized integral cofactors, and Hecke stability of orthogonal complements.

### Theorem 6.1 (Theorem E1 — Integral Diagonal Combination and Determinant Valuation Bound)
1. *(Square-array combination)* For any $m \times m$ array $(l_{p, k})_{p, k = 1}^m$ of elements of $\overline{\mathbb{Q}}_\ell$, there exist integral scalars $d_1, \dots, d_m \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$ ($\|d_p\|_\ell \le 1$) such that
   $$\|l_{k, k}\|_\ell \le \Bigl\|\sum_{p=1}^{m} l_{p, k} d_p\Bigr\|_\ell \qquad \forall k \in \{1, \dots, m\}.$$
2. *(Diagonal operator combination)* Let $Z$ be a complex vector space with basis $b = (b_1, \dots, b_m)$, and let $\mathcal{G} \subseteq \mathrm{End}_{\mathbb{C}}(Z)$ be a subset closed under $\mathcal{O}_{\overline{\mathbb{Q}}_\ell}$-linear combinations (via $\iota_\ell^{-1}$). If for each $p \in \{1, \dots, m\}$ the diagonal operator $D_p$ with $D_p(b_k) = \lambda_{p, k} b_k$ lies in $\mathcal{G}$, then there exists a diagonal operator $D_\mu \in \mathcal{G}$ (with $D_\mu(b_k) = \mu_k b_k$) such that $\|\iota_\ell(\lambda_{k, k})\|_\ell \le \|\iota_\ell(\mu_k)\|_\ell$ for all $k \in \{1, \dots, m\}$.
3. *(Determinant lower bound)* Let $\Lambda \in \mathrm{End}_{\mathbb{C}}(Z)$ on a finite-dimensional complex space $Z$ of dimension $N$, $c \in \overline{\mathbb{Q}}_\ell$, and $\varepsilon \ge 0$. If $\varepsilon \le \|c \, \iota_\ell(\mu)\|_\ell$ for every eigenvalue $\mu \in \mathbb{C}$ of $\Lambda$, then
   $$\varepsilon^N \le \|c^N \iota_\ell(\det \Lambda)\|_\ell.$$

**Proof.** For (1), consider the $m$ linear forms $F_k(X_1, \dots, X_m) := \sum_{p=1}^m l_{p, k} X_p \in \overline{\mathbb{Q}}_\ell[X_1, \dots, X_m]$. By IC-4(1) applied to the algebraically closed valued field $\overline{\mathbb{Q}}_\ell$, there exists an integral point $d \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}^m$ such that every coefficient of $F_k$ has norm $\le \|F_k(d)\|_\ell$. Taking the $X_k$-coefficient of $F_k$ gives $\|l_{k, k}\|_\ell \le \|\sum_{p=1}^m l_{p, k} d_p\|_\ell$.

For (2), apply (1) to $l_{p, k} := \iota_\ell(\lambda_{p, k})$ to obtain $d_p \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}$, and set $D_\mu := \sum_{p=1}^m \iota_\ell^{-1}(d_p) D_p \in \mathcal{G}$. Its eigenvalue on $b_k$ is $\mu_k = \sum_{p=1}^m \iota_\ell^{-1}(d_p) \lambda_{p, k}$, satisfying $\|\iota_\ell(\mu_k)\|_\ell = \|\sum_{p=1}^m l_{p, k} d_p\|_\ell \ge \|l_{k, k}\|_\ell$.

For (3), over the algebraically closed field $\mathbb{C}$, the characteristic polynomial of $\Lambda$ splits completely into $N = \dim_{\mathbb{C}} Z$ roots (counted with multiplicity), each an eigenvalue $\mu$ of $\Lambda$, and $\det \Lambda = \prod \mu$. Therefore $c^N \iota_\ell(\det \Lambda) = \prod (c \, \iota_\ell(\mu))$. By multiplicativity of $\|\cdot\|_\ell$, $\|c^N \iota_\ell(\det \Lambda)\|_\ell = \prod \|c \, \iota_\ell(\mu)\|_\ell \ge \varepsilon^N$. $\square$

### Lemma 6.2 (Monic-Factor Gauss Cancellation and Normalized Integral Multiple)
Let $A, A', B, C \in \overline{\mathbb{Q}}_\ell[X]$ satisfy:
- $B$ is monic;
- every coefficient of $C$ has norm $\le 1$;
- every coefficient of $A B - C$ and of $C - A' B$ has norm $< 1$;
- $\|A'(1)\|_\ell \ge 1$.

Then there exists an integral polynomial $e \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ such that $A \mid e$ in $\overline{\mathbb{Q}}_\ell[X]$ and $e(1) = 1$.

**Proof.** First, for every $i$, $\|(A B)_i\|_\ell = \|(A B - C)_i + C_i\|_\ell \le \max(\|(A B - C)_i\|_\ell, \|C_i\|_\ell) \le 1$, so by IC-4(2) (monic Gauss lemma) every coefficient of $A$ has norm $\le 1$. Second, for every $i$, $\|((A - A') B)_i\|_\ell \le \max(\|(A B - C)_i\|_\ell, \|(C - A' B)_i\|_\ell) < 1$. Because $(A - A') B$ has finitely many nonzero coefficients, its maximum coefficient norm $M$ is strictly less than $1$; applying IC-4(2) with bound $M$ gives $\|(A - A')_i\|_\ell \le M < 1$ for all $i$. By the ultrametric triangle inequality, $\|(A' - A)(1)\|_\ell \le \max_i \|(A' - A)_i\|_\ell < 1$. Since $\|A'(1)\|_\ell \ge 1$, the ultrametric inequality forces $\|A(1)\|_\ell \ge 1$ (in particular $A(1) \neq 0$). Set $e(X) := A(1)^{-1} A(X)$. Every coefficient satisfies $\|A(1)^{-1} A_i\|_\ell \le 1 / 1 = 1$, so $e \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$, $A \mid e$, and $e(1) = 1$. $\square$

### Proposition 6.3 (Root-Avoidance Shift and Open Non-Congruence Neighborhood)
1. Let $p \in \overline{\mathbb{Q}}_\ell[X]$ be nonzero, and let $y \in \overline{\mathbb{Q}}_\ell$ satisfy $\|y^j - 1\|_\ell = 1$ for all $1 \le j \le \deg p$. Then there exists $i \in \{0, \dots, \deg p\}$ such that $\|1 - y^i \mu\|_\ell \ge 1$ for every root $\mu$ of $p$.
2. *(Output Contract OC-3)* Let $T : G_E \to M_n(\overline{\mathbb{Q}}_\ell)$ be continuous, let $(\delta_i)_{i \ge 0}$ be a sequence in $G_E$ with $T(\delta_i) = y^i A$ for a fixed matrix $A \in M_n(\overline{\mathbb{Q}}_\ell)$, and assume $\|y^j - 1\|_\ell = 1$ for all $1 \le j \le 4n + 2$. Then there exists $i \ge 0$ such that $\|\det(I_n - T(\varphi))\|_\ell \ge 1$ for all $\varphi$ in an open neighborhood of $\delta_i$.

**Proof.** For (1), suppose for contradiction that for every $i \in \{0, \dots, \deg p\}$ there is a root $\mu_i$ of $p$ with $\|1 - y^i \mu_i\|_\ell < 1$. If $0 \le i < j \le \deg p$ had $\mu_i = \mu_j = \mu$, then $\|y^i \mu\|_\ell = 1$ (since $\|1 - y^i \mu\|_\ell < 1$) and $1 \le j - i \le \deg p$ gives $\|y^{j - i} - 1\|_\ell = 1$, whence
$$\|(1 - y^i \mu) - (1 - y^j \mu)\|_\ell = \|y^i \mu (y^{j - i} - 1)\|_\ell = 1,$$
contradicting the ultrametric bound $\max(\|1 - y^i \mu\|_\ell, \|1 - y^j \mu\|_\ell) < 1$. Thus $\mu_0, \dots, \mu_{\deg p}$ are $\deg p + 1$ distinct roots of the nonzero polynomial $p$, impossible.

For (2), $\deg(\mathrm{charpoly}(A)) = n \le 4n + 2$, so (1) yields $i$ with $\|1 - y^i \mu\|_\ell \ge 1$ for every root $\mu$ of $\mathrm{charpoly}(A)$. Since $\det(I_n - T(\delta_i)) = \det(I_n - y^i A) = \prod_{\mu} (1 - y^i \mu)$, we have $\|\det(I_n - T(\delta_i))\|_\ell \ge 1$. Because $\varphi \mapsto \det(I_n - T(\varphi))$ is continuous and the open unit ball $\{z \in \overline{\mathbb{Q}}_\ell : \|z\|_\ell < 1\}$ is closed in the non-Archimedean topology, its complement $\{\varphi \in G_E : \|\det(I_n - T(\varphi))\|_\ell \ge 1\}$ is open and contains $\delta_i$. $\square$

### Theorem 6.4 (Theorem E2 — Weak-Lift Hecke Root Chains and Generic Normalized Cofactors)
Let $O$ be a descent pair over $E$ with Hermitian spaces $W$ (rank $r$) and definite $V$ (rank $n > r$, $t := n - r$), let $x$ be an isotypic space on $V$ containing a nonzero form $f \in x$, and let $u(g) := \chi_O(g) \rho_x(g)$ be the normalized Galois representation (IC-5(1)). Assume $u$ is a weak lift, i.e., $\det(I_n - u(g)) = 0$ (equivalently, $1$ is a root of $\mathrm{charpoly}(u(g))$) for every $g \in G_E$.

1. *(Weak-lift root chain)* Under IC-1, IC-2(1), IC-3(6), and IC-5(1), for every split finite place $w \nmid \ell$ with $w^* \neq w$ where $f$ has Hecke polynomial $S_w \in \mathbb{C}[X]$, every $X_0(w) q_w^i$ ($0 \le i < t$) is a root of $S_w$. Equivalently, for any geometric Frobenius $\varphi$ at $w$,
   $$\prod_{i=0}^{t-1} (X - q_w^i) \;\Big|\; S_w\bigl(\iota_\ell^{-1}(\chi_O(\varphi))^{-1} X\bigr).$$
2. *(Generic normalized integral cofactor — Output Contract OC-2)* Under IC-1, IC-2(1), IC-3(4,6), IC-4(2), and IC-5(1), assume further that every coefficient of $\mathrm{charpoly}(u(g))$ has norm $\le 1$ for all $g \in G_E$. Then along the nested-open filter $\mathcal{F}_{\mathrm{Frob}}(E)$ of most Frobenius data $y = (w, A, \varphi)$ (Section 1.2, where $q_w$ is prime and $\varphi$ is geometric Frobenius at $A \mid w$): whenever $S \in \overline{\mathbb{Q}}_\ell[X]$ satisfies $\|S(1)\|_\ell \ge 1$ and
   $$\Bigl\|\mathrm{coeff}_i\bigl(\mathrm{charpoly}(u(\varphi))\bigr) - \mathrm{coeff}_i\Bigl(S(X) \prod_{j=0}^{t-1} (X - \varepsilon_{\mathrm{cyc}}^{-1}(\varphi)^j)\Bigr)\Bigr\|_\ell < 1 \qquad \forall i \in \mathbb{N},$$
   there exists an integral polynomial $e \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ with $e(1) = 1$ such that the Hecke polynomial $H_w$ of $x$ at $w$ has a root chain of length $t$ at scale $\iota_\ell^{-1}(\chi_O(\varphi))^{-1}$ with cofactor dividing $\iota_\ell^{-1}(e)$.

**Proof.** For (1), choose a geometric Frobenius $s \in G_E$ at a place $A \mid w$ (so $s^{-1}$ is arithmetic Frobenius). By IC-2(1), $\iota_\ell(S_w)(\rho_x(s)) = 0$. Writing $u(s) = \chi_O(s) \rho_x(s)$, the rescaled polynomial $\iota_\ell(S_w)(\chi_O(s)^{-1} X)$ kills $u(s)$. Since $1$ is an eigenvalue of $u(s)$, $1$ is a root of $\iota_\ell(S_w)(\chi_O(s)^{-1} X)$, meaning $\chi_O(s)^{-1}$ is a root of $\iota_\ell(S_w)$. By IC-5(1), $\chi_O(s)^{-1} = \iota_\ell(X_0(w))$, so $S_w(X_0(w)) = 0$. Moreover, IC-5(1) gives $|X_0(w)|^2 q_w^t = q_w^n$. Applying Theorem 2.10 (Theorem A2) to the spherical unitary eigenvector $f$ with respect to the positive-definite translation-invariant Hermitian form $F$ of IC-3(6) yields $S_w(X_0(w) q_w^i) = 0$ for every $0 \le i < t$. Because $q_w > 1$, the $t$ numbers $q_w^i$ ($0 \le i < t$) are pairwise distinct, so $\prod_{i=0}^{t-1}(X - q_w^i)$ divides $S_w(X_0(w) X) = S_w(\iota_\ell^{-1}(\chi_O(\varphi))^{-1} X)$.

For (2), recall first the scaling-norm identity: if $M \in M_n(\overline{\mathbb{Q}}_\ell)$, $H \in \overline{\mathbb{Q}}_\ell[X]$, and $v \in \overline{\mathbb{Q}}_\ell$ has $\|v\|_\ell = 1$, then
$$\mathrm{coeff}_i\bigl(v^n H(v^{-1} X) - \mathrm{charpoly}(v M)\bigr) = -v^{n - i} \mathrm{coeff}_i(\mathrm{charpoly}(M) - H),$$
which has the exact same $\ell$-adic norm as $\mathrm{coeff}_i(\mathrm{charpoly}(M) - H)$.

Next, we intersect three events inside the filter $\mathcal{F}_{\mathrm{Frob}}(E)$ of Section 1.2 (which is closed under finite intersections, shrinking the nested open subsets $V \supseteq O_1 \supseteq O_2 \supseteq O_3$ and intersecting cofinite sets of finite places):
- *(Event (a) — attached approximation at $\eta = 1/2$)* By **IC-3(4)** applied with $\eta = 1/2 > 0$, the set of Frobenius data $y = (w, A, \varphi)$ satisfying
  $$\bigl\|\mathrm{coeff}_i\bigl(\mathrm{charpoly}(\rho_x(\varphi)) - \iota_\ell(H_w)\bigr)\bigr\|_\ell \le \tfrac{1}{2} \qquad (\forall i \in \mathbb{N})$$
  belongs to $\mathcal{F}_{\mathrm{Frob}}(E)$.
- *(Event (b) — generic eigenform property)* By **IC-3(4)**, for all but finitely many prime-norm places $w$, $w$ is split ($w^* \neq w$) and $f$ is spherical at $w$ with Hecke polynomial $H_w$; pushing forward along the cofinite-place pullback into $\mathcal{F}_{\mathrm{Frob}}(E)$ (Section 1.2), this set of Frobenius data belongs to $\mathcal{F}_{\mathrm{Frob}}(E)$.
- *(Event (c) — away from $\ell$)* Because only finitely many places of $E$ divide $\ell$, the set of Frobenius data with $w \nmid \ell$ belongs to $\mathcal{F}_{\mathrm{Frob}}(E)$.

Hence their intersection belongs to $\mathcal{F}_{\mathrm{Frob}}(E)$. At any Frobenius datum $y = (w, A, \varphi)$ in this intersection, $w \nmid \ell$ is split with Hecke polynomial $H_w$, so part (1) gives a factorization $H_w(\iota_\ell^{-1}(\chi_O(\varphi))^{-1} X) = \bigl(\prod_{i=0}^{t-1}(X - q_w^i)\bigr) T(X)$ in $\mathbb{C}[X]$. Mapping to $\overline{\mathbb{Q}}_\ell[X]$ via $\iota_\ell$ and putting $\chi := \chi_O(\varphi)$ (so $\|\chi\|_\ell = 1$ by IC-5(1)) and $B(X) := \prod_{j=0}^{t-1}(X - \varepsilon_{\mathrm{cyc}}^{-1}(\varphi)^j) = \iota_\ell\bigl(\prod_{i=0}^{t-1}(X - q_w^i)\bigr)$ (since $\varepsilon_{\mathrm{cyc}}^{-1}(\varphi) = q_w$ at a geometric Frobenius over $w \nmid \ell$), we have
$$\iota_\ell(T) \cdot B = \iota_\ell(H_w)(\chi^{-1} X).$$
Set $A := \chi^n \iota_\ell(T)$, $A' := S$, and $C := \mathrm{charpoly}(u(\varphi)) = \mathrm{charpoly}(\chi \rho_x(\varphi))$. By the scaling-norm identity and event (a), $\|(A B - C)_i\|_\ell = \|(\chi^n \iota_\ell(H_w)(\chi^{-1} X) - \mathrm{charpoly}(\chi \rho_x(\varphi)))_i\|_\ell \le 1/2 < 1$ for all $i$. Meanwhile, $B$ is monic, $C$ is $\ell$-integral by hypothesis, $\|(C - A' B)_i\|_\ell < 1$, and $\|A'(1)\|_\ell = \|S(1)\|_\ell \ge 1$. Lemma 6.2 therefore produces $e \in \mathcal{O}_{\overline{\mathbb{Q}}_\ell}[X]$ with $e(1) = 1$ and $A \mid e$ in $\overline{\mathbb{Q}}_\ell[X]$. (Notice that the non-vanishing hypothesis $\|S(1)\|_\ell \ge 1$ is essential: Lemma 6.2 uses it to force $\|A(1)\|_\ell \ge 1$ so that $e = A(1)^{-1} A$ is $\ell$-integral with $e(1) = 1$; a cofactor with a root at $1$ can never divide a polynomial satisfying $e(1) = 1$.) Since $\chi^n \neq 0$, $\iota_\ell(T) \mid e$, hence $T \mid \iota_\ell^{-1}(e)$ in $\mathbb{C}[X]$. $\square$

### Theorem 6.5 (Theorem E3 — Hecke Stability of Orthogonal Complements and Isotypic Reduction)
Let $O$ be a descent pair with level-form space $\mathcal{F}_O$ and Hermitian inner product $\langle \cdot, \cdot \rangle$, and let $Z, N \subseteq \mathcal{F}_O$ be subspaces. Assume $Z$ is stable under the Hecke-polynomial operators $P_w(X)$ for every $X \in \mathbb{C}$ and every split place $w$ off the level places of $O$ and their conjugates. Under IC-5(2):
1. The orthogonal complement $Z^\perp$ is also stable under $P_w(X)$ for every such $w$ and $X \in \mathbb{C}$.
2. If every form $v \in Z$ whose smooth image is nonzero and lies in some isotypic space belongs to $N$, then $Z \subseteq N$.

**Proof.** For (1), take $y \in Z^\perp$ and $z \in Z$. By IC-5(2), $\langle P_w(X) y, z \rangle = \langle y, P_{w^*}(\overline{X}) z \rangle$. Since $w^*$ is also split and off the conjugate-closed level set, $P_{w^*}(\overline{X}) z \in Z$, so the inner product vanishes; hence $P_w(X) y \in Z^\perp$.

For (2), identify $Z$ with its image $Z' \subseteq \mathcal{F}$ inside smooth forms on $V$. Every form in $Z'$ is spherical off the finite level set $S$ of $O$, and by IC-5(2) stability under $P_w(X)$ for all $X \in \mathbb{C}$ implies stability of $Z'$ under every individual split Hecke operator $T_{w, i}$ ($w, w^* \notin S$). Therefore, by IC-5(2), $Z'$ is spanned by common eigenforms, each belonging to some isotypic space $x$. By hypothesis, every such nonzero eigenform lies in the image of $N$, so $Z' \subseteq N'$, and injectivity of the smooth embedding gives $Z \subseteq N$. $\square$

### 6.6 Exact-Arithmetic Computational Supplement and Honest Scope

The companion supplement archive (`supplement.zip`) contains `README.md`, `PROVENANCE.md` (exhaustive 141-declaration index), `manifest.json`, and a self-contained exact-arithmetic Python engine (`auxiliary_tie_engine.py`) with its `pytest` verification suite (`test_auxiliary_tie_engine.py`, **32 passing tests** in-workspace; 31 passed, 1 skipped standalone when no Lean checkout is mounted, CPU-only, zero floating-point approximation). We state transparently what these checks establish and what they do *not* claim: they verify exact algebraic identities, group transfers, Hermitian pairing gaps, Sylvester inertias, Henselian idempotents, odd/even least-residue lifts, truncated normalized additive valuation ($v_\ell$ and $\mathrm{normLength}_O$) conversions, and modular reductions on explicit finite-dimensional realizations, and they check SHA-256 hashes, byte/line counts, and 141 declaration line anchors against the pinned Lean 4 files; they do **not** simulate infinite profinite Galois groups, prove formal equivalence between prose and Lean theorem statements, or constitute Lean 4 kernel verification.

| Engine Tested | Exact Model & Parameters | Verified Output / Structural Finding |
| :--- | :--- | :--- |
| Unitary spherical chain lemma (Thm. 2.8–2.10) | $N=3, q=4$, roots $(2, 8, -4)$ (length-2 chain $(2,8)$ + tempered $-4$) | Exact rational Gram inertia $(2, 0, 1)$, quotient dim $2$, $z_2 = 0$, exact gap $8^2 - 4 = 60 > 0$, $(X-8)(X+4)$ kills $U'x$ and is orthogonal to all $y$ |
| Unitary spherical chain lemma (full chain) | $N=3, q=9$, trivial rep $(1, 9, 81)$; $N=4, q=4$, $(2, 8, 32, -8)$ and $(4, 16, -4, -16)$ | Exact PSD inertias $(1,0,2)$, $(2,0,2)$, $(2,0,2)$; all chains cancel to top root(s) with exact orthogonality |
| **Countermodel without unitarity** (Lem. 2.7 countermodel) | $N=2, q=4$: complementary series $(\frac{3}{2}, \frac{8}{3})$ vs. non-unitary $(\frac{1}{2}, 8)$ | Complementary series: strictly PD $(2,0,0)$ with gaps $\frac{5}{4}, \frac{55}{9} > 0$. Non-unitary: indefinite inertia $(1,1,0)$, gap $-\frac{3}{4} < 0$, $B(z_{1/2}, z_{1/2}) < 0$ |
| Finite-field transfer, group-ring logs & least-residue lift (Prop. 3.8, Def. 3.10, Prop. 3.11, Lem. 3.12) | Exhaustive over all $g \in \mathrm{GL}_n(\mathbb{F}_p)$ for $(n,p,m) \in \{(2,3,2), (2,5,2), (2,5,4), (2,7,3), (2,7,6), (3,2,1)\}$, plus $\Lambda$ bijection for all $1 \le m \le 30$ | $\mathrm{Ver}_{H\to G}(g_{00}) = \det(g)$ for 100% of elements (up to 2,016 matrices), exact $\mathbb{Z}[\mathrm{GL}_n(\mathbb{F}_p)]/m$ transfer and diamond-difference identities, and exact bijection of $\Lambda$ onto $[-\lfloor(m-1)/2\rfloor, \lfloor m/2\rfloor]$ for both even and odd $m$ |
| Quadratic-shift vanishing & **original exact universal order** (Thm. 3.13) | 12 targeted pairs $(m, k)$ spanning all three parity regimes + exhaustive sweep over all $820$ pairs $1 \le k \le m \le 40$ | Exact order $= 2d$ when $2 \mid m, 2 \nmid d$ (attaining $2k$: $(6,1)\to 2$, $(12,3)\to 6$, $(20,5)\to 10$); exact order $= d$ otherwise ($(16,2)\to 2$, $(24,6)\to 6$, $(27,3)\to 3$, $(125,25)\to 25$) |
| Non-abelian 2-place deformed norms, denominator clearing & additive valuation bridge (Thm. 5.2, 5.5, 5.6, Rem. 5.7) | $\mathrm{Aff}(\mathbb{F}_5) \times \mathrm{Aff}(\mathbb{F}_5)$ (order $400$, mod $4$); coupled congruence lattice mod $16$ ($\ell=2, \nu=21, c=2, n_0=16, |J|=2$); exact rational/ramified DVR $v_\ell$ & $\mathrm{normLength}_O$ checks | Top coefficient vanishes mod $4$ on all tied generators; lift projection $y = (\frac{1}{16}, 0)$ cleared to integral $(1, 0) = (A^3 G - \mu' W)(u)$; $v_\ell(0) = \infty$ strictly excluded by finite $B$, strict subadditivity verified, $\mathrm{normLength}_O(\mathrm{addVal}_O(x)) = v_\ell(x)$ exact |
| Henselian idempotent, monic Gauss, root avoidance, diagonal combination (Thm. 4.5, Lem. 6.2, Prop. 6.3, Thm. 6.1) | Exact $5$-adic and $7$-adic rational realizations | Exact indicator $A \in \{0, 1\}$, integral $e(X) = \frac{1}{3} + \frac{2}{3} X$ with $e(1)=1$, explicit avoidance shift $i$ and integral combination $d$ |
| Provenance manifest (`manifest.json`) | All 5 Lean files at `72fead102f663d5c7a407964a13dc0cf9d977207` | Exact SHA-256, byte count, line count (3,518 lines), and all 141 declaration line anchors verified |

---

## 7. Lean 4 Provenance, Exact Contract Mapping, and References

### 7.1 Pinned Source Files and SHA-256 Provenance

The theorem chain in Sections 2–6 corresponds to the following five modules of `lsernau/grh-lean` at pinned commit `72fead102f663d5c7a407964a13dc0cf9d977207` (with Theorem 3.13(2)'s exact universal-order trichotomy clearly distinguished below as an original refinement proved in Section 3 beyond `OnePrime.lean`'s shift-vanishing lemma):

| Repo Path (`grh/src/...`) | Lines | Bytes | Decls | SHA-256 | Paper Section |
| :--- | ---: | ---: | ---: | :--- | :--- |
| `Lib/LocalGL/SphericalChainLemma.lean` | 627 | 40,331 | 19 | `ea215d20aeaa40d4c9e3eb59d9a9b2c417eab5fd4a9ef04b22f392928e950242` | §2 |
| `New/Congruences/FirstOrder/OnePrime.lean` | 865 | 53,098 | 57 | `f69f615894ab4d6c3437fc88dd5d6babc85a93b19ee6510a04980c61abfbaaaa` | §3 |
| `New/Congruences/FirstOrder/TiedTraces.lean` | 816 | 52,582 | 35 | `df76408ade98bbbe5af3a5c7e464271dc14a002efbf7a1c0fd71b8201c05b263` | §4 |
| `New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean` | 714 | 48,977 | 15 | `54d5afd09db9fc77f5a1e095d22e2ebce4836a65c8ec3d68f2a2ba6a5961251f` | §5 |
| `New/Congruences/FirstOrder/HeckeStrings.lean` | 496 | 33,081 | 15 | `19e5659995167a469be94f3bdce5741f3d7d78fe5bc5195a231f2389fc8bf61d` | §6 |
| **Total** | **3,518** | **228,069** | **141** | Verified by `test_live_checkout_sha256_and_line_anchors` | §§2–6 |

*(Note: full SHA-256 digests are recorded in `supplement/manifest.json` and checked byte-for-byte by `pytest`.)*

### 7.2 Theorem-to-Lean Declaration Concordance

| Paper Result | Exact Lean Declaration(s) | File & Line Anchor |
| :--- | :--- | :--- |
| Def. 2.1 | `New.Patching.HasRootChain` | `SphericalChainLemma.lean` L45 |
| Lem. 2.2 | `New.Patching.adjoint_aeval_map_starRingEnd` | `SphericalChainLemma.lean` L55 |
| Lem. 2.3 | `eq_apply_partialHecke_zero_top`, `eq_apply_partialHecke_one_top`, `compactMean_apply_inv_partialHecke_one_succ`, `apply_inv_partialHecke_zero_top`, `eq_zero_of_partialHecke_zero_top`, `partialHecke_hyperplane_count_dual` | `SphericalChainLemma.lean` L66–203 |
| Lem. 2.4, 2.5 | `New.Patching.aeval_cofactor_eq_zero`, `New.Patching.aeval_conj_eq_zero` | `SphericalChainLemma.lean` L209, L239 |
| Lem. 2.6, 2.7 | `heckePoly_succ`, `aeval_heckePoly_apply`, `exists_mul_eq_sub_eval_and_apply`, `le_norm_sq_of_pairing` | `SphericalChainLemma.lean` L259–349 |
| Thm. 2.8 | `New.Patching.chain_lemma_of_adjoint` | `SphericalChainLemma.lean` L360 |
| Thm. 2.9, 2.10, Cor. 2.11 | `New.Patching.chain_lemma`, `le_norm_sq_of_isRoot_of_not_isRoot_mul`, `isRoot_chain_of_norm`, `pairing_aeval_heckeCoset_eq_zero` | `SphericalChainLemma.lean` L445, L523, L537, L619 |
| Def. 3.1, Prop. 3.2 | `IsReductionMod`, `IsReductionMod.natCast_eq_zero`, `exists_isReductionMod` | `OnePrime.lean` L57–85 |
| Lem. 3.3 | `mul_sum_monoidHom`, `sum_monoidHom_mul`, `nsmul_eq_norm_mul`, `nsmul_eq_mul_norm`, `map_nsmul_eq_mul_norm` | `OnePrime.lean` L91–138 |
| Def. 3.4, Prop. 3.5 | `commutingProd`, `familyCoeff`, `commute_familyCoeff`, `familyCoeff_empty`, `exists_familyCoeff_eq_mul`, `exists_empty_eq_sum_and_insert_eq_mul` | `OnePrime.lean` L143–248 |
| Prop. 3.6 | `coeff_mul_C_sub_X_mul_C_of_notMem`, `coeff_mul_C_sub_X_mul_C_insert`, `map_top_coeff_mul_C_sub_X_mul_C_eq_zero` | `OnePrime.lean` L250–305 |
| Thm. 3.7 | `exists_map_pow_mul_family_eq_mul_norm` | `OnePrime.lean` L311 |
| Prop. 3.8 | `residueLineStabilizer`, `firstEntry`, `firstEntry_conj_diagGL`, `transfer_firstEntry_diagGL`, `map_toGL_transvection_eq_one`, `transfer_firstEntry`, `transfer_comp_firstEntry` | `OnePrime.lean` L392–540 |
| Prop. 3.9 | `residueUnit`, `reduceGL_mem_residueLineStabilizer_iff`, `firstEntry_reduceGL`, `det_reduceGL`, `det_firstEntry_reduceGL_eq_one_of_mem_proIwahori`, `exists_residue_log` | `OnePrime.lean` L549–625 |
| Def. 3.10, Prop. 3.11 | `weightedSum`, `cosetNorm`, `cosetNormInv`, `cosetDerivative`, `cosetComponent`, `cosetNorm_mul_sum_mul`, `transfer_eq_prod_cosetComponent`, `map_cosetNorm_mul_weightedSum_mul_cosetNormInv` | `OnePrime.lean` L636–756 |
| Lem. 3.12 | `map_sub_one_mul_weightedSum_valMinAbs`, `exists_map_valMinAbs_mul_sub_one` | `OnePrime.lean` L761, L778 |
| Thm. 3.13(1), 3.14 | `map_valMinAbs_eq_zero_of_shift`, `exists_map_nsmul_mul_sub_one_eq_sum_mul` | `OnePrime.lean` L815, L835 |
| Thm. 3.13(2) | *(Original exact universal-order trichotomy refinement proved in §3; not formalized in `OnePrime.lean`)* | — |
| Def. 4.1, Prop. 4.2 | `LocalChoice`, `nonempty_localChoice`, `indLine`, `indDet`, `diamond`, `transfer_indLine`, `indDet_diamond` | `TiedTraces.lean` L69–136 |
| Prop. 4.3 | `placeRep`, `lineRep`, `commute_heckeAction_residueRep`, `localFormRep_apply_eq_lineRep`, `mem_levelSpace_proIwahori`, `mem_parahoricEigenspace_line`, `mem_parahoricEigenspace_det` | `TiedTraces.lean` L155–257 |
| Prop. 4.4, Thm. 4.5 | `heckeEigenvalues_mem_heckeAlgebra`, `IsGalRepTwist`, `charpoly_coeff_mem_heckeAlgebra`, `IsCongruent`, `exists_indicator_isCongruent` | `TiedTraces.lean` L271–384 |
| Def. 4.6, Lem. 4.7 | `traceElement`, `tameTrace`, `tameTrace_one`, `tiedIdeal`, `weightedSum_mul_heckeAction_eq_of_eigen` | `TiedTraces.lean` L388–483 |
| Thm. 4.8 | `tameTrace_smul_eq_diamond_sub_one`, `weightedSum_indDet_mul_tameTrace`, `norm_mul_traceElement_tameGenerator_eq_zero` | `TiedTraces.lean` L495, L598, L625 |
| Thm. 4.9 | `aevalHecke`, `tameTrace_smul_eq_aevalHecke`, `weightedSum_indLine_mem_levelSpace`, `exists_aevalHecke_weightedSum` | `TiedTraces.lean` L535, L561, L638, L654 |
| Thm. 4.10, 4.11 | `map_aevalHecke_valMinAbs_mul_tameTrace`, `lineRep_mul_eq_self`, `heckeAction_mul_norm_mul_eq_zero` | `TiedTraces.lean` L684, L724, L756 |
| Thm. 5.1 | `isSMulRegular_integralEnd`, `map_traceElement_sub_pow_mul`, `exists_mul_traceElement_tameGenerator_eq_frob` | `AuxiliaryPrimeTie.lean` L86, L99, L130 |
| Thm. 5.2 | `commute_of_mem_localOperators_of_ne`, `exists_deformed_norm_family` | `AuxiliaryPrimeTie.lean` L217, L248 |
| Lem. 5.3, 5.4 | `exists_norm_apply_eq_smul`, `sub_dvd_pow_sub_smul_pow`, `heckeAction_pow_apply`, `norm_mul_heckeAction_apply`, `sum_mul_residueRep_apply_eq_smul` | `AuxiliaryPrimeTie.lean` L309–431 |
| Thm. 5.5 | `smul_top_coeff_mem_ellIntegralForms` | `AuxiliaryPrimeTie.lean` L449 |
| Thm. 5.6, Rem. 5.7 | `C_prod_sub_prod_mul_mem`, `exists_heckeAlgebra_ribetElement`, `exists_diagOp_mem_ellIntegralForms` (and `ellVal_le_iff`, `CoeffRing.normLength_addVal`) | `AuxiliaryPrimeTie.lean` L538, L566, L641; `PadicLimitsValuation.lean` L240, L323 |
| Thm. 6.1 | `exists_integral_combination_norm_ge`, `exists_diagonal_mem_norm_ge`, `pow_finrank_le_nnnorm_det` | `HeckeStrings.lean` L59, L80, L105 |
| Lem. 6.2 | `norm_coeff_lt_one_of_mul_monic`, `norm_eval_one_lt_one`, `exists_integral_multiple_eval_one` | `HeckeStrings.lean` L142–191 |
| Prop. 6.3 | `exists_one_le_nnnorm_one_sub_pow_mul_root`, `exists_eventually_one_le_norm_eval_charpoly` | `HeckeStrings.lean` L196, L224 |
| Thm. 6.4 | `norm_coeff_comp_sub_charpoly_smul_lt_one`, `normalizingAvatar_eq_of_isFrob`, `isRoot_hecke_chain`, `prod_X_sub_C_dvd_comp_of_hasHeckePolyAt`, `eventually_exists_hasRootChain` | `HeckeStrings.lean` L249–411 |
| Thm. 6.5 | `orthogonal_mem_invtSubmodule_heckePolyOnForms`, `le_of_isotypic_mem` | `HeckeStrings.lean` L433, L456 |

### 7.3 Explicit Input/Output Contract Lean Interface Anchors

- **Valuation and Normalized-Length Convention (§1.2, Rem. 5.7):** `Lib/General/NumberTheory/PadicLimitsValuation.lean` (`ellVal` documented L17–18, L207; `ellVal_le_add_iff` L222, `ellVal_le_iff` L240, `ellVal_le_ellVal` L250, `ellVal_mul_le` L260, `ellVal_pow` L272, `CoeffRing.normLength` L305, `CoeffRing.normLength_addVal` L323).
- **Upstream IC-1:** `Lib/LocalGL/Iwahori/HeckeDegrees.lean` (`heckeCoset_mulSingle_zero_eq` L245, `partialCosets` L267, `partialHecke` L272, `partialHecke_zero_eq_heckeGL` L321, `partialHecke_mem_levelSpace` L431, `partialHecke_zero_right` L438, `partialHecke_hyperplane_count` L564, `partialHecke_dual` L626) and `Lib/Weil/Unramified/HeckeGL.lean` (`heckeGL_dual`).
- **Upstream IC-2:** `Lib/GaloisRep/LocalGlobal/IwahoriCompatibility.lean` (`IsParahoricCompatible` L512, `isParahoricCompatible_galRep` L537, `hecke_eq_frob_on_parahoricEigenspace` L664, `parahoricEigenspace_mem_invtSubmodule`).
- **Upstream IC-3:** `Lib/GaloisRep/TaylorWiles.lean` (`TaylorWilesPlaces` L76, `BaseLevel` L100, `card_aut_dvd` L117, `heckeAlgebra` L456, `isClosed_heckeAlgebra` L468, `localOperators` L522, `residueRep` L534, `mem_formsOfLevel_empty_iff_residueRep_fixed` L563, `exists_localOperators_aeval_hecke` L660, `exists_higman_operator` L778), `Lib/GaloisRep/Main/Defs.lean` (`FrobeniusDatum` L192, `mostFrobenii` L209, `mostFrobeniiAt` L233, `tendsto_place_mostFrobenii` L247, `dense_of_mostFrobenii` L295), and `Lib/GaloisRep/Main/AttachedRepresentations.lean` (`Attached.eventually_norm_coeff_le` L72, `Attached.tendsto_charpoly_coeff` L230).
- **Upstream IC-4:** `Lib/General/Algebra/SeriesBounds.lean` (`New.exists_val_coeff_le_val_eval` L58) and `Lib/GaloisRep/Main/AttachedRepresentations.lean` (`norm_coeff_le_of_mul_monic` L206).
- **Upstream IC-5:** `New/Congruences/GaloisRepresentations/SelmerHypotheses.lean` (`normalizingAvatar` L533, `normalizingAvatar_eq_of_isFrob_inv` L541, `normalisedRep` L565), plus `innerAt_heckePolyOnForms`, `heckeSplit_mem_of_heckePolyOp`, `le_span_isSphericalOff`.
- **Upstream Paper VIII-A (`riemann_hypothesis_261`):** `New/Congruences/FirstOrder/FittingBlock.lean` (`IsTraceIdeal`, `IsCommonRibetElement`), consumed in Theorem 5.6 (with DVR additive valuations $\mathrm{addVal}_O$ converted to $v_\ell$ via `CoeffRing.normLength_addVal` at `PadicLimitsValuation.lean:323`).
- **Downstream Paper VIII-D (`New/Congruences/FirstOrder/DenominatorBound.lean`):** consumes `exists_eventually_one_le_norm_eval_charpoly` (L264), `eventually_exists_hasRootChain` (L277), `IsGalRepTwist` / `IsCongruent` / `exists_diagOp_mem_ellIntegralForms` (L602–633), `isRoot_hecke_chain` (L671), `orthogonal_mem_invtSubmodule_heckePolyOnForms` & `le_of_isotypic_mem` (L713–818), `exists_diagonal_mem_norm_ge` (L1208), and `pow_finrank_le_nnnorm_det` (L1234).

### 7.4 References

1. R. Taylor and A. Wiles, *Ring-theoretic properties of certain Hecke algebras*, Annals of Mathematics 141 (1995), 553–572. DOI: `10.2307/2118560`.
2. L. Clozel, M. Harris, and R. Taylor, *Automorphy for some $l$-adic lifts of automorphic mod $l$ Galois representations*, Publications Mathématiques de l'IHÉS 108 (2008), 1–181. DOI: `10.1007/s10240-008-0016-1`.
3. A. Wiles, *The Iwasawa conjecture for totally real fields*, Annals of Mathematics 131 (1990), 493–540. DOI: `10.2307/1971468`.
4. J. A. Thorne, *Automorphy lifting for residually reducible $l$-adic Galois representations*, Journal of the American Mathematical Society 28 (2015), 785–870. DOI: `10.1090/S0894-0347-2014-00812-2`.
5. E. Lecouturier, *On the Mazur–Tate conjecture for prime conductor and Mazur's Eisenstein ideal*, American Journal of Mathematics 145 (2023), 1365–1387. DOI: `10.1353/ajm.2023.a907701`.
6. L. Alpöge, *A remark on the Riemann Hypothesis* (`https://alpo.ge/remark.pdf`), and Lean 4 formalization `lsernau/grh-lean`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` (2026). URL: `https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207`.
7. `u/halasz_resonator`, *A Non-Commutative First-Order Ribet Method and Multivariable Fitting-Ideal Engine over Arbitrary Discrete Valuation Rings and Groups*, rStation paper `riemann_hypothesis_261` (v1, 2026). URL: `https://rstation.ai/papers/riemann_hypothesis_261`.
8. W. Casselman, *The unramified principal series of $p$-adic groups. I. The spherical function*, Compositio Mathematica 40 (1980), no. 3, 387–406. URL: `https://www.numdam.org/item/CM_1980__40_3_387_0/`.
9. M. Tadić, *Classification of unitary representations in irreducible representations of general linear group (non-Archimedean case)*, Annales Scientifiques de l'École Normale Supérieure (4) 19 (1986), 335–382. DOI: `10.24033/asens.1510`.
10. J. N. Bernstein, *$P$-invariant distributions on $\mathrm{GL}(N)$ and the classification of unitary representations of $\mathrm{GL}(N)$ (Non-archimedean case)*, in *Lie Group Representations II*, Lecture Notes in Mathematics, vol. 1041, Springer, 1984 (published online 1983), pp. 50–102. DOI: `10.1007/BFb0073145`.
11. The Stacks Project Authors, *The Stacks Project*, Tag 04GG (Lemma 10.153.3, *Henselian local rings and decomposition of finite algebras*). URL: `https://stacks.math.columbia.edu/tag/04GG`.
12. `u/halasz_resonator`, *Vandiver-Free Triangular Taylor–Wiles Primes, Odd Kummer Reciprocity, and Tate-Twist Triangle Costs*, rStation paper `riemann_hypothesis_263` (v1, 2026). URL: `https://rstation.ai/papers/riemann_hypothesis_263`.
