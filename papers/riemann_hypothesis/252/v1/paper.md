# Sharp Witt-Rank Torus Bounds, Smooth-Vector Bessel Multiplicity-One Reduction, and Conditional Open-Cell Scale Cancellation on $U(r+k, r+1)$

## Abstract

We present a natural-language account and quantitative sharpening of the archimedean Bessel multiplicity-one reduction and conditional open-cell Plancherel scale cancellation inside **External Interface Obligation O3** of `riemann_hypothesis_204` v1 [2, §6.4] for the Alpöge–Claude Lean 4 Riemann Hypothesis formalization [1] (commit `e7c8972c`). Unconditionally on $G = U(r+k, r+1)$ ($n = 2r+k+1$, $k \ge 1$, $r \ge 1$), we prove reflection-adapted frame existence, three-way Lie splitting, Iwasawa–Levi–Cartan factorization, square-zero Witt root-vector identities, and uniform orbit boundedness for smooth-vector Bessel functionals, and sharpen the torus-conjugation exponent from $2r+k+1$ to the exact value $c_\sharp(k,r) = 2r$ (attained on $\mathfrak{u}(H_q(k,r))$ by $A = i E_{2r+k, 0}$, tightening the orbit-bound constant by $A^{(k+1)m}$). We also prove symbolically that the open-cell decay threshold dominates both decay clauses of the large-gap condition for all $k, r \ge 1$, whereas the cubic uniqueness threshold $T_{\mathrm{uniq}}(k,1) = 120(k+3)^3$ overtakes the quadratic open-cell threshold $T_{\mathrm{cell}}(k,1) = 1280 k^2 + 9856 k + 9280$ at $r = 1$ for all $k \ge 9$, showing both gap hypotheses are required jointly. For irreducible finite-dimensional unitary targets $(\pi, W_p)$ and $(\pi', W_q)$, and conditional on explicitly stated imported interfaces (Harish-Chandra discrete-series decay, orbit-space rank-one factorization, the large-gap Bessel $L^2$-isometry, $K$-finite orbital-integral identification, and the standard-scale Plancherel identity on the $G$-invariant span of $K$-finite vectors), we prove smooth-vector multiplicity one via compact Haar cutoff regularization, the complex torus Jacobian $(|\alpha|^2)^{-\kappa(k,r)}$, open-cell stabilizer triviality, and the $|S|^0 d^{+2} d^{-3} = d^{-1}$ cancel-and-scale deduction. Symbolic and 55-dps interval checks verify the finite matrix-group identities, threshold crossing, analytical kernel scaling, $U(2,1)$ radial guard, and six scoped counterexamples.

---

## 1. Introduction, Group-Theoretic Setup, and Upstream Interface Ledger

### 1.1 External Interface Obligation O3, Novelty Scope, and Conditional Structure

In the Alpöge–Claude Lean 4 formalization of the Riemann Hypothesis [1] (commit `e7c8972c`, `175,187` Lean files), the local-to-global trace-formula assembly depends on external interface obligations (`O1`–`O6`) cataloged in Paper IVA [2, §6.4 Table 1]. Per problem statement version 2, a natural-language counterpart of a published Lean proof is an acceptable contribution because it provides digestible mathematical insight. The present paper addresses two archimedean components of **External Interface Obligation O3** (open-cell Schur–Bessel normalization and large-gap Bessel uniqueness) and makes no contribution to Obligation O1 (*Global iterated-theta integrality, divisibility, and antilinear period intertwine* in [2, §6.4]).

To keep our contribution and novelty boundaries exact:
1. **Unconditional Lie-algebraic and sharp torus-conjugation results (§2.1–§2.3):** We prove self-containedly on $G = U(r+k, r+1)$ ($k \ge 1$, $r \ge 1$, $n = 2r+k+1$) the reflection construction of adapted frames (`AdaptExists`), the three-way Lie splitting (`SpanG`), the Iwasawa–Levi–Cartan factorization (`Decomp`), the square-zero Witt root-vector identity (`RootVec`), and the **sharp two-sided Witt-rank `TorBound` exponent $c_\sharp(k,r) = 2r < 2r+k+1$** with explicit extremal witness $A = i E_{2r+k, 0} \in \mathfrak{u}(H_q(k,r))$ (Theorem 2.1(1)–(3)). This sharp exponent and its $A^{(k+1)m}$ tightening of `AbsBound` are new quantitative improvements over commit `e7c8972c`.
2. **Conditional smooth-vector Bessel multiplicity-one extension (§2.4, §3):** Jiang–Sun–Zhu [11, Theorem A] already prove archimedean Bessel multiplicity one for irreducible Casselman–Wallach representations without a large-gap restriction. Rather than claiming a new unconditional multiplicity-one theorem, Theorem 2.1(4) gives a transparent natural-language account of how commit `e7c8972c` extends an imported orbit-space rank-one factorization theorem (`thmM`, stated explicitly in §1.3) and Harish-Chandra matrix-coefficient decay (`GlobalTheory.GapIn.Hyp`) to all continuous smooth-vector Bessel maps via compact Haar cutoff regularization (`CutLim`) under $h \ge T_{\mathrm{uniq}}(k,r) = 120 n^3$.
3. **Exact symbolic threshold crossing (§3, Theorem 3.1(4)):** We prove symbolically that `GapCell` dominates both polynomial decay clauses of `GapOK` for all $k, r \ge 1$, while at $r = 1$ the quadratic threshold $T_{\mathrm{cell}}(k,1) = 1280 k^2 + 9856 k + 9280$ is overtaken by the cubic threshold $T_{\mathrm{uniq}}(k,1) = 120(k+3)^3$ for every $k \ge 9$ (e.g., $235840 < 263640$ at $(k,r)=(10,1)$). Thus `GapCell` does *not* imply `GapOK`, and both must be assumed jointly.
4. **Conditional open-cell Plancherel scale cancellation (§4):** Theorem 4.1 explicitly assumes all five imported interfaces of §1.3 (Harish-Chandra discrete-series decay, orbit-space rank-one factorization, the standard-scale Plancherel identity on the $G$-invariant span $R.\mathrm{TK}$ of $K$-finite vectors, the $K$-finite orbital-integral identification, and the large-gap Bessel $L^2$-isometry); it does **not** prove the standard-scale Plancherel identity itself (which remains an explicit upstream interface here and in Paper 231 [5]). The real dilation exponent $\kappa(k,r)$ and open-cell dilation already appear in Paper 231 [5, Theorem 2.1]; Lemma 4.1 extends them to complex character scaling $a_T(k,r,\alpha)$ and proves open-cell stabilizer triviality $R_{\mathrm{Stab}}(\gamma) = \{I_n\}$, after which Theorem 4.1 deduces the exact $|S|^0 d^{+2} d^{-3} = d^{-1}$ scale cancellation yielding $\mathrm{MMv} = K / A.\mathrm{deg}$. For context, Gómez [12] treats the tube-type Bessel–Plancherel theorem with abelian unipotent radical, whereas the present setting is nonabelian ($r \ge 1$, $k \ge 1$).

### 1.2 Hermitian Form, Inner-Product Conventions, Stabilizers, and Bessel Operators

Fix integers $k \ge 1$ and $r \ge 1$, and set $n := 2r + k + 1$. Equip $\mathbb{C}^n$ with the standard basis ordered as
$$
e_a := \mathrm{bvec}(\mathrm{eI}(k,r,a)) \; (0 \le a < r), \qquad
w_j := \mathrm{bvec}(\mathrm{wI}(k,r,j)) \; (0 \le j \le k), \qquad
e_a^* := \mathrm{bvec}(\mathrm{esI}(k,r,a)) \; (0 \le a < r),
$$
located at indices $a$, $r + j$, and $2r + k - a$, respectively. The ambient Hermitian form $H_{p,k}$ (`Hpk k r`, `AdaptExists.lean`, lines 172–176) is defined by
$$
(H_{p,k})_{i,j} := \begin{cases}
1 & \text{if } (i < r \text{ or } j < r) \text{ and } i + j = 2r + k, \\
1 & \text{if } r \le i = j < r + k, \\
-1 & \text{if } i = j = r + k, \\
0 & \text{otherwise},
\end{cases}
$$
which satisfies $H_{p,k}^H = H_{p,k}$, $H_{p,k}^2 = I_n$, and has signature $(r+k, r+1)$. Its unitary group is $G := U(H_{p,k}) = \{g \in M_n(\mathbb{C}) : g^H H_{p,k} g = H_{p,k}\} \cong U(r+k, r+1)$, with real Lie algebra $\mathfrak{u}(H_{p,k}) = \{X \in M_n(\mathbb{C}) : X^H H_{p,k} + H_{p,k} X = 0\}$.

**Inner-product conventions (explicitly distinguished).** Throughout this paper, we distinguish two sesquilinear pairings matching commit `e7c8972c`:
1. On $\mathbb{C}^n$, the indefinite Hermitian form is **first-variable-linear**: $\mathrm{herm}_{H_{p,k}}(x, y) := y^H H_{p,k} x$ ($\mathbb{C}$-linear in $x$, conjugate-linear in $y$).
2. On every complex Hilbert space $\mathcal{H}, W_p, W_q$, the inner product $\langle u, v \rangle$ is **second-variable-linear** (Mathlib's `⟪u, v⟫_ℂ`: conjugate-linear in $u$, $\mathbb{C}$-linear in $v$). For vectors $a \in W_q$ and $b \in W_p$, the rank-one $\mathbb{C}$-linear operator $b \otimes a^* \in \mathcal{B}(W_q, W_p)$ acts by
   $$
   (b \otimes a^*)(\xi) := \langle a, \xi \rangle_{W_q}\, b \qquad (\xi \in W_q),
   $$
   which is $\mathbb{C}$-linear in $\xi$, $\mathbb{C}$-linear in $b$, and conjugate-linear in $a$ (in Lean: `(innerSL ℂ a).smulRight b`).

Let $W_b(k,r)$ denote the $(k+1)$-dimensional middle block $\operatorname{span}_{\mathbb{C}}\{w_0, \dots, w_k\}$ supported on indices $r \le i \le r+k$, where $H_{p,k}$ restricts to $H_b(k) := \operatorname{diag}(1, \dots, 1, -1)$ of signature $(k, 1)$ (hence $W_b(k,r)$ is *not* anisotropic over $\mathbb{C}$, since $w_0 + w_k$ is a nonzero isotropic vector). Fixing a strictly negative vector $z \in W_b(k,r)$ with $T_z := -\operatorname{Re}\mathrm{herm}_{H_{p,k}}(z, z) > 0$ leaves a positive-definite $k$-dimensional orthogonal complement $z^\perp \cap W_b(k,r)$, so the subgroup of $U(H_{p,k})$ fixing $\{e_a, e_a^* : 0 \le a < r\}$ and $z$ is the compact unitary group $U_{W,z} \cong U(k)$ (whereas $U(H_b(k)) \cong U(k,1)$ acts on the full middle block before fixing $z$). In this family, $(k,r)=(1,1)$ gives $G = U(2,2)$ ($n=4$) and $(k,r)=(2,1)$ gives $G = U(3,2)$ ($n=5$); the rank-$0$ group $U(2,1)$ ($n=3$) analyzed in Proposition 4.2 is a separate illustrative example. Given $z \in W_b(k,r)$ with $T_z > 0$, define:
- $U_{W,z} := \{h \in U(H_{p,k}) : h e_a = e_a,\; h e_a^* = e_a^* \text{ for } 0 \le a < r,\; h z = z\} \cong U(k)$;
- $N_{k,r} := \{m \in U(H_{p,k}) : m_{i,a} = \delta_{i,a} \text{ for } 0 \le a < r,\; a \le i < n, \text{ and } m_{i,j} = \delta_{i,j} \text{ for } r \le j \le r+k,\; r \le i < n\}$;
- the Bessel subgroup $S_z := U_{W,z} \ltimes N_{k,r}$, using $h N_{k,r} h^{-1} = N_{k,r}$;
- the generic root coordinate functional $\ell_A(k,r,z,g,a)$ for $0 \le a < r$,
  $$
  \ell_A(k,r,z,g,a) := \begin{cases}
  g_{a, a+1} & \text{if } a + 1 < r, \\
  (g z)_a & \text{if } a = r - 1,
  \end{cases}
  $$
  and the unitary Bessel character $\psi_{z,c}(g) := \exp\bigl(i \operatorname{Re}\sum_{a=0}^{r-1} c_a\, \ell_A(k,r,z,g,a)\bigr)$ for $c \in (\mathbb{C}^\times)^r$, with standard scale $c_{\mathrm{std}} = (-2i, \dots, -2i)$ (so $\operatorname{Re}(-2i \cdot w) = 2\operatorname{Im}(w)$).

For a unitary representation $(\sigma, \mathcal{H})$ of $G$ and an **irreducible** finite-dimensional unitary representation $(\pi, W_p)$ of the compact group $U_{W,z} \cong U(k)$ (and similarly an irreducible finite-dimensional unitary $(\pi', W_q)$ of $U_{W,z'} \cong U(k)$, matching `IsHCTypeW` in `IsLowUnitH.lean:126-128`), a map $B : \mathcal{H} \to W_p$ is *Casselman–Wallach continuous* (`CWLin`) if it is $\mathbb{C}$-linear on the smooth vectors $\mathcal{H}^\infty$ and satisfies a finite Lie-monomial seminorm bound $\|B(v)\| \le C \sum_{W \in \mathcal{W}} \|d\sigma(W) v\|$. (Irreducibility of $\pi$ on $W_p$ is essential for multiplicity one: if $W_p = V \oplus V$ with $\pi = \pi_0 \oplus \pi_0$, any nonzero Bessel map $B_0 : \mathcal{H}^\infty \to V$ yields two linearly independent Bessel maps $B_1(v) = (B_0(v), 0)$ and $B_2(v) = (0, B_0(v))$.) It is a *smooth-vector Bessel map* (`IsBesselMapSm`) if in addition $B(\sigma(h m) v) = \psi_{z,c}(m)\, \pi(h) B(v)$ for all $h \in U_{W,z}$, $m \in N_{k,r}$, and $v \in \mathcal{H}^\infty$. Given Haar measures $\mu_W$ on $U_{W,z}$ and $\mu_N$ on $N_{k,r}$, the integrated Bessel operator $\operatorname{be}(z, c, \pi, \sigma, \mu_W, \mu_N)$ is defined on smooth vectors $x, v$ by
$$
\operatorname{be}(z, c, \pi, \sigma, \mu_W, \mu_N)(x, v) := \int_{U_{W,z} \times N_{k,r}} \langle v, \sigma(h m) x \rangle_{\mathcal{H}}\, \overline{\psi_{z,c}(m)}\, \pi(h)^{-1}\, d(\mu_W \times \mu_N)(h, m) \in \mathcal{B}(W_p).
$$
With our second-variable-linear Hilbert inner product $\langle v, \sigma(hm) x \rangle_{\mathcal{H}}$, $\operatorname{be}(x,v)$ is $\mathbb{C}$-linear in $x$ and conjugate-linear in $v$, matching the rank-one factorization $\operatorname{be}(x,v) = l(x) \otimes l(v)^* : \xi \mapsto \langle l(v), \xi \rangle_{W_p}\, l(x)$ in $\mathcal{B}(W_p)$.

### 1.3 Mathematical Statement of Imported Interfaces and Upstream Ledger

To make Sections 2–4 independently readable without chasing Lean module names, we state in ordinary mathematical language the external/upstream interfaces consumed by Theorems 2.1, 3.1, and 4.1, and record their exact Lean provenance in Table 1.

1. **Harish-Chandra discrete-series input (`GlobalTheory.GapIn.Hyp`, `UniqGapOfUniq.lean:34-35`, `OrbitMult.lean:138-193`):** For any discrete-series unitary representation $(\sigma, \mathcal{H})$ of $G = U(r+k, r+1)$ with Harish-Chandra parameter $(\varepsilon, \lambda)$ and gap $h \ge 120 n^3$: (i) there exists a unit $K$-finite smooth vector $w_0 \in \mathcal{H}^\infty$ (`IsLowUnitH`) whose matrix coefficients satisfy the Schur orthogonality relation (in our second-variable-linear inner product)
   $$
   \int_G \langle w, \sigma(x) v \rangle_{\mathcal{H}} \overline{\langle w', \sigma(x) v' \rangle_{\mathcal{H}}}\, d\mu_G(x) = \frac{\langle v', v \rangle_{\mathcal{H}}\, \langle w, w' \rangle_{\mathcal{H}}}{d}
   $$
   with formal degree $d = \operatorname{fdeg}_H(\mu_G, \sigma, w_0) > 0$, yielding the Schur reproduction identity $\int_G \overline{\langle v, \sigma(y) w_0 \rangle_{\mathcal{H}}}\, \sigma(y) w_0\, d\mu_G(y) = d^{-1} v$ (since $\overline{\langle v, \sigma(y) w_0 \rangle} = \langle \sigma(y) w_0, v \rangle$ is $\mathbb{C}$-linear in $v$); (ii) every pair of smooth vectors $v, w \in \mathcal{H}^\infty$ satisfies the Frobenius-norm matrix-coefficient decay $|\langle v, \sigma(x) w \rangle| \le C_{v,w}\, g_N(x)^{-a_M}$ with $a_M = n^3 \ge \mathrm{AB}(k,r) = 2(k+r)(r+1)+1$, ensuring $g_N(\cdot)^{-a_M} \in L^1(G, \mu_G)$; and (iii) the linear span $\mathrm{DDsp}(\sigma, w_0) := \operatorname{span}_{\mathbb{C}}\{\sigma(g)w_0 : g \in G\}$ is dense in $\mathcal{H}^\infty$ in every finite collection of Lie-monomial seminorms.
2. **Orbit-space rank-one factorization (`thmM`, `StDefs.lean:78-79`, `StDiagExists.lean:151-154`, `ThmMOfXi.lean:30-35`) and fixed-space projection (`stMFix`, `StDiagExists.lean:164-172`, `PhiIntegrable.lean:123-158`):** Let $D$ be diagonalized real-place Bessel data with standard character $\psi_D = \psi_{z, c_{\mathrm{std}}}$ and **irreducible** finite-dimensional unitary representation $(\pi, W_p)$ of $U_{W,z} \cong U(k)$, and let $X = (\mathcal{H}, \sigma, w_0, a)$ be a square-integrable irreducible unitary representation of $G$ with decay exponent $a \ge a_M(k,r) = n^3$. Write $V_{\mathrm{fl}}(X) \subset \mathcal{H}$ for the subspace of vectors whose matrix coefficients against $w_0$ decay at rate $g_N^{-a}$, and define $\operatorname{beOp}(D, X, u, u') := \int_{U_{W,z} \times N_{k,r}} \langle u', \sigma(m h) u \rangle_{\mathcal{H}} \overline{\psi_D(m)}\, \pi(h)^{-1}\, d(\mu_W \times \mu_N)(h, m)$.
   - **`thmM`:** *There exists a map $l : \mathcal{H} \to W_p$ (`IsMultOneMap`) that is $\mathbb{C}$-linear on $V_{\mathrm{fl}}(X)$, satisfies $l(\sigma(m h) u) = \psi_D(m)\,\pi(h) l(u)$ for $h \in U_{W,z}$, $m \in N_{k,r}$, $u \in V_{\mathrm{fl}}(X)$, and factorizes the Bessel kernel as the rank-one operator $\operatorname{beOp}(D, X, u, u') = l(u) \otimes l(u')^* : \xi \mapsto \langle l(u'), \xi \rangle_{W_p}\, l(u)$ for all $u, u' \in V_{\mathrm{fl}}(X)$.*
   - **`stMFix`:** *Given $l$ satisfying `IsMultOneMap`, formal degree $d > 0$, and any strongly measurable map $W' : G \to W_p$ that is $(S_z, \psi_D)$-equivariant ($W'(m h x) = \psi_D(m)\,\pi(h) W'(x)$) and satisfies $\int_G g_N(x^{-1} y)^{-a} \|W'(y)\|\, d\mu_G(y) < \infty$ for all $x \in G$, there exists a scalar $c \in \mathbb{C}$ such that*
     $$
     \int_G d\, \overline{\langle w_0, \sigma(y) w_0 \rangle_{\mathcal{H}}}\, W'(x y)\, d\mu_G(y) = c\, l(\sigma(x) w_0) \qquad (\forall x \in G).
     $$
     *(Proved in `PhiIntegrable.lean:123-158` by folding the $G$-integral over $S_z = N_{k,r} U_{W,z}$ and substituting $\operatorname{beOp}(D,X,\sigma(x)w_0,\sigma(y)w_0) = l(\sigma(x)w_0) \otimes l(\sigma(y)w_0)^*$.)*
3. **Standard-scale open-cell Plancherel identity (`bessel_setting_uniform_constant`, `BesselSettingUniformConstantStatement.lean:8-9, 16-17`, `SideFam.lean:30-32`, `DiscreteSeriesUnitarySmoothBasic.lean:27-54`):** Let $D_{\mathrm{std}} = (z, z', \pi, \pi', \mu_G, \mu_W, \mu_{N,\mathrm{std}}, \mu_{W'}, \mu_{\mathrm{sec}}, \chi)$ be standard-scale real-place data on $G = U(r+k, r+1)$ with character scale $c_{\mathrm{std}}$, **irreducible** finite-dimensional unitary $(U_{W,z}, \pi, W_p)$ and $(U_{W,z'}, \pi', W_q)$, and smooth section $\mu_{\mathrm{sec}}$ (§4.2). For any matrix-valued function $F : G \to \mathcal{B}(W_q, W_p)$ in the absolutely convergent large-gap decay class (where absolute integrability on the open cell is guaranteed by Interface (4)), define the double Bessel orbital integral (`StatementBF.lean:50-62`, `StatementB.lean:158-159`)
   $$
   \operatorname{besselJ}(z, z', c, \pi, \pi', \mu_W, \mu_N, \mu_{W'}, F, g) := \int_{(U_{W,z}\times N_{k,r})\times(U_{W,z'}\times N_{k,r})} \psi_{z,c}(n_1)\overline{\psi_{z',c}(n_2)}\; \pi(h_1)\, F(h_1^{-1} n_1^{-1} g n_2 h_2)\, \pi'(h_2)^{-1}\, d(\mu_W\times\mu_N)(h_1,n_1)\,d(\mu_{W'}\times\mu_N)(h_2,n_2),
   $$
   with $J_F(D_{\mathrm{std}}, F, g) := \operatorname{besselJ}(z, z', c_{\mathrm{std}}, \pi, \pi', \mu_W, \mu_{N,\mathrm{std}}, \mu_{W'}, F, g)$ (absolutely convergent as a Bochner integral in $\mathcal{B}(W_q, W_p)$ on the open cell $\mathrm{bigCell}(q)$ whenever $\mathrm{bcWeight}(q) > 0$, requiring no additional regularization in the large-gap regime). Let
   $$
   R.\mathrm{TK} := \operatorname{span}_{\mathbb{C}}\bigl\{\sigma(g) v_0 : g \in G,\; v_0 \in \mathcal{H}_K\bigr\} \subset \mathcal{H}^\infty
   $$
   be the **$G$-invariant linear span of $K$-finite vectors** (`rep_basic_of_isDS`, `DiscreteSeriesUnitarySmoothBasic.lean:27-54`, which satisfies $\mathcal{H}_K \subset R.\mathrm{TK} \subset \mathcal{H}^\infty$ and $\sigma(g)(R.\mathrm{TK}) = R.\mathrm{TK}$ for all $g \in G$). A matrix-coefficient operator $F : G \to \mathcal{B}(W_q, W_p)$ satisfies `IsCoef(σ, l_1, l_1', F, s)` for normalized Bessel maps $l_1 : \mathcal{H} \to W_p$, $l_1' : \mathcal{H} \to W_q$ and scalar $s \in \mathbb{C}$ if there exist finitely many vectors $x_i, y_i \in R.\mathrm{TK}$ and operators $X_i \in \mathcal{B}(W_q, W_p)$ such that
   $$
   F(g) = \sum_{i=1}^m \langle x_i, \sigma(g) y_i \rangle_{\mathcal{H}}\, X_i \quad (\forall g \in G), \qquad s = \sum_{i=1}^m \langle l_1(x_i), X_i(l_1'(y_i)) \rangle_{W_p}.
   $$
   *Then there exists a constant $c_0 = c_0(D_{\mathrm{std}}) > 0$—depending on the datum $D_{\mathrm{std}}$ including its unipotent Haar measure $\mu_{N,\mathrm{std}}$, but independent of the discrete-series parameter $(\varepsilon, \mu)$, formal degree $d$, and $(F, s)$—such that for every large-gap discrete-series representation $(\sigma, \mathcal{H})$ satisfying `GapOK k r h`, normalized rank-one Bessel maps $l_1, l_1'$ for $D_{\mathrm{std}}$, formal degree $d > 0$, and $(F, s)$ satisfying `IsCoef(σ, l_1, l_1', F, s)`,*
   $$
   \int_{(\mathbb{C}^\times)^r \times \mathbb{C}} \mathrm{bcWeight}_{k,r}(T_z, T_{z'}; q)\, \bigl\|J_F\bigl(D_{\mathrm{std}}, F, \mathrm{bigCell}(k, r, q_1, \mu_{\mathrm{sec}}(q_2))\bigr)\bigr\|_{\mathrm{HS}}^2 \, dq = \frac{c_0(D_{\mathrm{std}}) |s|^2}{d}.
   $$
4. **Classical matrix-group factorizations (`IwaQ`, `LeviQ`, `CartanQ`, `BesselMapUniqGap.lean:193-206`) and $K$-finite orbital-integral identity (`AmpKF0`, `CellConv`, `UniqGapOfUniq.lean:37-46`):** We import the three standard matrix decompositions on $U(H_q(k,r))$ stated explicitly in §2.2, and for §4.2 we import `AmpKF0` and `CellConv`, which guarantee absolute convergence of the double orbital integral `besselJ` on the open cell and identify $S \cdot \mathrm{amp}(\sigma, l, l', w_0, \mu_G, \gamma) = d^{-1} \operatorname{besselJ}(z, z', c, \pi, \pi', \mu_W, \mu_N, \mu_{W'}, \mathrm{coefF}(v, v', l(v), l'(v')), \gamma)$ for $K$-finite $v, v'$ and $S = \langle l(v), l(v) \rangle_{W_p} \langle l'(v'), l'(v') \rangle_{W_q}$.
5. **Large-gap Bessel $L^2$-isometry (`isIsoB_sqrt_fdeg_smul_of_gap`, `GapCoefficientDerivativeBoundStatement.lean:16`):** Under `GlobalTheory.GapIn.Hyp`, for any irreducible finite-dimensional unitary $(\pi, W_p)$ on $U_{W,z}$, discrete-series representation $(\sigma, \mathcal{H})$ of $G$ with gap $h$ satisfying `GapOK k r h`, formal degree $d > 0$, compatible quotient measure $\nu_S'$ on $S_z \backslash G$, and nonzero standard-scale normalized rank-one Bessel map $l_1 : \mathcal{H} \to W_p$ (`IsBeL` with $l_1 \not\equiv 0$ on $\mathcal{H}^\infty$), the rescaled orbit map $w \mapsto \bigl(g \mapsto \sqrt{d}\, l_1(\sigma(g)w)\bigr)$ is an $L^2$-isometry:
   $$
   \int_{S_z \backslash G} \bigl\|\sqrt{d}\, l_1(\sigma(g) w)\bigr\|_{W_p}^2\, d\nu_S'(g) = \|w\|_{\mathcal{H}}^2 \qquad (\forall w \in \mathcal{H}^\infty).
   $$

| Interface / Component | Lean Module in Commit `e7c8972c` | Status in Paper IVE | Role in Obligation O3 |
| :--- | :--- | :--- | :--- |
| `AdaptExists`, `SpanG`, `Decomp`, sharp `TorBound` ($c_\sharp = 2r$), `RootVec`, `AbsBound`, `Bounded` | `AdaptExists.lean`, `SpanGenerators.lean`, `DecompositionOfIwasawaLeviCartan.lean`, `TorBound.lean`, `RootVectors.lean`, `ProdNormLe.lean` | **Proved unconditionally in §2.1–§2.3 (Theorem 2.1(1)–(3))** | Uniform orbit boundedness + sharp $c_\sharp = 2r$ exponent |
| `CutLim`, `orbit_mult`, `BesselMapUniqGap` | `OrbitMult.lean`, `BesselMapUniqGapAlt.lean`, `ContinuousOnOrbit.lean` | **Conditional reduction proved in §2.4 (Theorem 2.1(4))** | Extends `thmM` + `stMFix` to all `CWLin` smooth-vector maps for irreducible $(\pi, W_p)$ at $h \ge 120 n^3$ |
| `aIsL`, `shape_of`, `BesselNonvanishingReduction`, exact `GapOK` vs. `GapCell` crossing | `AtFormAdmOneOfSteps.lean`, `BesselNonvanishingReduction.lean`, `OnePlaceKF.lean` | **Conditional on Theorem 2.1(4) (parts 1–3); unconditional (part 4)** | Tier-2 proportionality, rank-one factorization, $T_{\mathrm{uniq}}(k,1) > T_{\mathrm{cell}}(k,1)$ for $k \ge 9$ |
| `haar_map_conj`, `lintegral_weight_scale`, `rStab_bigCell`, `amp_eq_smul_normalised_gap`, `lintegral_hsNormSq_amp_gap`, `norm_eq_const_div_deg_gap` | `LebesgueRootCoordinatesMapBesselTorusConj.lean`, `UniformBesselConstant.lean`, `AmplitudeEqSmulNormalisedAmplitudeLargeGap.lean`, `LintegralAmplitudeNormSqBigCellGap.lean`, `OpenCellAmplitudeNormEqConstDivDegreeLargeGap.lean` | **Lemma 4.1 unconditional; Theorem 4.1 conditional on Items 1–5 above** | Complex torus Jacobian $(|\alpha|^2)^{-\kappa(k,r)}$ and $|S|^0 d^{+2} d^{-3} = d^{-1}$ cancel-and-scale deduction |
| `GlobalTheory.GapIn.Hyp`, `thmM`, `stMFix`, `isIsoB_sqrt_fdeg_smul_of_gap`, `bessel_setting_uniform_constant`, `AmpKF0`, `CellConv` | `UniqGapOfUniq.lean`, `ThmMOfXi.lean`, `PhiIntegrable.lean`, `GapCoefficientDerivativeBoundStatement.lean`, `BesselSettingUniformConstantStatement.lean`, `OnePlaceKF.lean` | **Explicitly Imported Upstream Interfaces** | Harish-Chandra decay/cyclicity, orbit rank-one factorization, Bessel $L^2$-isometry, standard-scale Plancherel integral |

---

## 2. Non-Distributional Smooth-Vector Bessel Multiplicity One and Sharp Witt-Rank Torus Bounds

### 2.1 Cayley Adapter $G_0(k,r)$ and Reflection-Constructed Adapted Frames

Define the outer index predicate `outer k r i` $: i \le r \lor r + k \le i$ (`BesselMapUniqGap.lean`, line 146), partitioning $\{0, \dots, 2r+k\}$ into $2r + 2$ outer Witt-paired indices and $k - 1$ interior anisotropic indices $r < i < r + k$. Let $\mathrm{pr}(i) := 2r + k - i$ if `outer k r i` and $\mathrm{pr}(i) := i$ otherwise (`SpanGenerators.lean`, lines 47–48). The Witt-split Hermitian form $H_q(k,r)$ (`Hq k r`, `BesselMapUniqGap.lean`, lines 150–151) is defined by $(H_q)_{i,j} := \delta_{j, \mathrm{pr}(i)}$, and the upper-triangular outer predicate `up k r i j` is defined by $i < j \land (\mathrm{outer}(k,r,i) \lor \mathrm{outer}(k,r,j))$ (`BesselMapUniqGap.lean`, line 153).

To pass from $H_{p,k}$ to $H_q(k,r)$ when $k \ge 1$, `AdaptExists.lean` (lines 134–140) introduces the unitary Cayley adapter $G_0(k,r) \in U(n)$ acting as the identity on $\{e_a, e_a^* : 0 \le a < r\} \cup \{w_j : 0 < j < k\}$ and rotating the two extreme anisotropic basis vectors $(w_0, w_k) = (e_r, e_{r+k})$ by
$$
G_0(k,r) w_0 := \frac{1}{\sqrt{2}}(w_0 + w_k), \qquad G_0(k,r) w_k := \frac{1}{\sqrt{2}}(w_0 - w_k).
$$
Because $k \ge 1$, the indices $r$ and $r+k$ are distinct, so $G_0(k,r)^H G_0(k,r) = I_n$ and $G_0(k,r)^H H_{p,k} G_0(k,r) = H_q(k,r)$ (`unitary_adapted_basis_is_unitary`, `unitary_adapted_basis_transforms_form`, lines 152–294).

Given $z \in W_b(k,r)$ with $T_z = -\operatorname{Re}\mathrm{herm}_{H_{p,k}}(z, z) > 0$, a matrix $\Gamma \in M_n(\mathbb{C})$ is *adapted to $z$* (`IsAdapt k r z Γ`, `BesselMapUniqGap.lean`, lines 163–166) if:
1. $\Gamma^H H_{p,k} \Gamma = H_q(k,r)$;
2. $\Gamma e_a = e_a$ and $\Gamma e_a^* = e_a^*$ for all $0 \le a < r$; and
3. there exists $\rho > 0$ such that $z = \rho\, \Gamma (w_0 - w_k)$.

**Construction (`AdaptExists`, `AdaptExists.lean`, lines 74–121, 314–359).** Set $\rho := \sqrt{T_z / 2} > 0$ and $u := \sqrt{2}\rho\, w_k = \sqrt{T_z}\, w_k \in W_b(k,r)$, so $\mathrm{herm}_{H_{p,k}}(u, u) = -T_z = \mathrm{herm}_{H_{p,k}}(z, z) \ne 0$. In `exists_move`, if $c := \mathrm{herm}_{H_{p,k}}(u, u - z) \ne 0$, the single generalized reflection
$$
\gamma := I_n - c^{-1} v (v^H H_{p,k}), \qquad v := u - z,
$$
satisfies $\gamma^H H_{p,k} \gamma = H_{p,k}$, $\gamma u = z$, and $\gamma x = x$ whenever $\mathrm{herm}_{H_{p,k}}(x, u) = \mathrm{herm}_{H_{p,k}}(x, z) = 0$. If $c = 0$ (the collinear/antipodal boundary case $z = u$), `exists_move` composes two reflections $\gamma := R_{-u \to z} R_{u \to -u}$ (since $\mathrm{herm}_{H_{p,k}}(u, u - (-u)) = -2T_z \ne 0$ and $\mathrm{herm}_{H_{p,k}}(-u, -u - z) = -2T_z \ne 0$). Setting $\Gamma := \gamma G_0(k,r)$ yields $\Gamma^H H_{p,k} \Gamma = H_q(k,r)$, fixes every $e_a, e_a^*$ (as they are $H_{p,k}$-orthogonal to $W_b(k,r) \ni u, z$), and satisfies $\rho\, \Gamma(w_0 - w_k) = \rho\, \gamma(\sqrt{2} w_k) = \gamma u = z$.

### 2.2 Boundary-Absorbing Lie Decomposition and Iwasawa–Levi–Cartan Factorization

Fix an adapted frame $\Gamma$ (`IsAdapt k r z Γ`) and write $\mathrm{InUw}(k,r,z) := \{X \in \mathfrak{u}(H_{p,k}) : X e_a = X e_a^* = 0\; (0 \le a < r),\; X z = 0\}$, $\mathrm{InN}(k,r) := \{X \in \mathfrak{u}(H_{p,k}) : X_{i,a} = 0 \text{ for } a \le i,\; X_{i,j} = 0 \text{ for } r \le j \le r+k,\; r \le i\}$, and $\mathrm{InQ}(k,r,\Gamma) := \{X \in \mathfrak{u}(H_{p,k}) : (\Gamma^{-1} X \Gamma)_{i,j} = 0 \text{ whenever } \mathrm{up}(k,r,i,j)\}$.

In `SpanG` (`SpanGenerators.lean`, lines 130–244), any $Y \in \mathfrak{u}(H_{p,k})$ conjugates to $Y_q := \Gamma^{-1} Y \Gamma \in \mathfrak{u}(H_q(k,r))$, characterized by $\overline{(Y_q)_{\mathrm{pr}(j), i}} + (Y_q)_{\mathrm{pr}(i), j} = 0$. Let $\mathrm{blk}(i,j) := (r \le i \le r+k) \land (r \le j \le r+k)$ denote the middle $(k+1)\times(k+1)$ block, set $U := \operatorname{mask}(\mathrm{up}(k,r), Y_q)$, and set $a := (Y_q)_{r, r+k}$ (which satisfies $\overline{a} + a = 0$ since $\mathrm{pr}(r+k) = r$). Defining
$$
B := \operatorname{mask}\!\bigl(\mathrm{blk},\; U + U_{\mathrm{pr},\mathrm{pr}} + a I_n\bigr), \qquad
A := \operatorname{mask}(\mathrm{up} \land \neg\mathrm{blk},\; Y_q), \qquad
C := Y_q - B - A,
$$
yields $Y_q = B + A + C$ with $B, A, C \in \mathfrak{u}(H_q(k,r))$: the scalar shift $+a I_n$ on $\mathrm{blk}$ forces the two boundary columns $B_{\cdot, r}$ and $B_{\cdot, r+k}$ to coincide, so $B(w_0 - w_k) = 0$; $A$ is supported in $\mathrm{up} \land \neg\mathrm{blk}$; and $C$ vanishes on all of $\mathrm{up}(k,r)$. Conjugating back by $\Gamma$ gives the three-way Lie splitting $Y = \Gamma B \Gamma^{-1} + \Gamma A \Gamma^{-1} + \Gamma C \Gamma^{-1} \in \mathrm{InUw}(k,r,z) + \mathrm{InN}(k,r) + \mathrm{InQ}(k,r,\Gamma)$.

At the group level, let `IsTor k r d` denote the torus-weight predicate on $d : \{0, \dots, 2r+k\} \to \mathbb{R}$:
$$
(1)\; \forall i,\; d_i > 0; \qquad
(2)\; \forall i,j,\; \mathrm{outer}(k,r,i) \land i+j = 2r+k \implies d_i d_j = 1; \qquad
(3)\; \forall i,\; \neg\mathrm{outer}(k,r,i) \implies d_i = 1; \qquad
(4)\; d_r \le 1.
$$
Let $N_q(k,r) \subset U(H_q(k,r))$ be the unipotent subgroup defined by the same block-upper-triangular constraints as $N_{k,r}$, and let $W_{b,q}(k,r) := \{h \in U(H_q(k,r)) : h e_a = e_a,\, h e_a^* = e_a^*\; (0 \le a < r)\}$. The factorization `Decomp` (`DecompositionOfIwasawaLeviCartan.lean:227-264`) takes three standard matrix-group decompositions on $U(H_q(k,r))$ as explicit inputs (`BesselMapUniqGap.lean:193-206`):
- **(`IwaQ`) Iwasawa decomposition on $U(H_q(k,r))$:** Every $x \in U(H_q(k,r))$ factors as $x = s \kappa_1$ with $s \in U(H_q(k,r))$ upper-triangular and $\kappa_1 \in U(H_q(k,r)) \cap U(n)$.
- **(`LeviQ`) Parabolic Levi decomposition of upper-triangular elements:** Every upper-triangular $s \in U(H_q(k,r))$ factors as $s = m \operatorname{dg}(t) \mu \kappa_2$ with $m \in N_q(k,r)$, `IsTor k r t` satisfying $t_r = 1$, $\mu \in W_{b,q}(k,r)$, and $\kappa_2 \in U(H_q(k,r)) \cap U(n)$.
- **(`CartanQ`) Middle-block $U(k,1)$ Cartan decomposition:** Every $\mu \in W_{b,q}(k,r)$ factors as $\mu = h_q \operatorname{dg}(t') \kappa_3$ with $h_q \in W_{b,q}(k,r)$ fixing $w_0 - w_k$, `IsTor k r t'` satisfying $t'_a = 1$ for $0 \le a < r$, and $\kappa_3 \in U(H_q(k,r)) \cap U(n)$.

**Deduction of `Decomp` from `AdaptExists` + `IwaQ` + `LeviQ` + `CartanQ`:** Given $g \in U(H_{p,k})$, an adapted frame $\Gamma$, and the unitary Cayley adapter $\Gamma_0 = G_0(k,r)$, the matrix $x := \Gamma^{-1} g \Gamma_0$ lies in $U(H_q(k,r))$. Applying `IwaQ`, `LeviQ`, and `CartanQ` sequentially yields $x = m \operatorname{dg}(t) h_q \operatorname{dg}(t') \kappa_3 \kappa_2 \kappa_1$. Because `IsTor k r t` and $t_r = 1$ force $t_i = 1$ on the entire middle block $r \le i \le r+k$ while $h_q \in W_{b,q}(k,r)$ acts as the identity on the outer indices $\{e_a, e_a^*\}$, $\operatorname{dg}(t)$ commutes with $h_q$ (`dg_comm`). Setting $h := \Gamma h_q \Gamma^{-1} \in U_{W,z}$ (which fixes $z = \rho \Gamma(w_0 - w_k)$ because $h_q(w_0 - w_k) = w_0 - w_k$), $m' := (\Gamma h_q^{-1}) m (h_q \Gamma^{-1}) \in N_{k,r}$ (by `conj_mem_N`, since $\Gamma h_q^{-1}$ fixes all outer frame vectors), $d_i := t_i t'_i$ (`IsTor k r d` by `isTor_mul`), and $R := \kappa_3 \kappa_2 \kappa_1 \Gamma_0^H \in U(n)$ gives
$$
g = \Gamma x \Gamma_0^H = (\Gamma h_q \Gamma^{-1}) \bigl((\Gamma h_q^{-1}) m (h_q \Gamma^{-1})\bigr) (\Gamma \operatorname{dg}(d) R) = h \cdot m' \cdot g', \qquad g' := \Gamma \operatorname{dg}(d) R \in U(H_{p,k}).
$$

### 2.3 Sharp Two-Sided Witt-Rank Torus Conjugation Bound ($c_\sharp(k,r) = 2r$)

Equip $M_n(\mathbb{C})$ with the entrywise supremum norm $\|X\| := \max_{i,j} |X_{i,j}|$. Suppose `IsTor k r d`, $R^H R = I_n$, $M \ge 1$ satisfies $d_a \le M d_{a+1}$ for all $0 \le a < r$, and $A \in M_n(\mathbb{C})$ vanishes on $\mathrm{up}(k,r)$ ($\mathrm{up}(k,r,i,j) \implies A_{i,j} = 0$). Since $(\operatorname{dg}(d) R)^{-1} A (\operatorname{dg}(d) R) = R^H (\operatorname{dg}(d)^{-1} A \operatorname{dg}(d)) R$ and unitary conjugation satisfies $\|R^H X R\| \le n^2 \|X\|$ (`unitary_conj_le`, `TorBound.lean`, lines 80–102), the growth of $\|(\operatorname{dg}(d) R)^{-1} A (\operatorname{dg}(d) R)\|$ in $M$ is governed by $\max_{\neg\mathrm{up}(k,r,i,j)} (d_j / d_i)$.

In commit `e7c8972c` (`ratio_le` and `torBound`, `TorBound.lean`, lines 62–140), chaining adjacent step inequalities $d_l \le M d_{l+1}$ (`step_le`, lines 15–48) across $i - j \le n - 1 < 2r + k + 1$ steps yields
$$
\bigl\|(\operatorname{dg}(d) R)^{-1} A (\operatorname{dg}(d) R)\bigr\| \le n^2 \|A\| M^{2r+k+1}.
$$
However, `IsTor k r d` forces $d_l = 1$ on all $k - 1$ interior Witt-orthogonal indices $r < l < r + k$, and $d_r \le 1 \le d_{r+k} = d_r^{-1}$ across the anisotropic endpoints. Consequently, none of the $k$ steps inside $[r, r+k]$ ever consumes a factor of $M$:
- For any $(i,j)$ with $\neg\mathrm{up}(k,r,i,j)$, either $i < j$ with $\neg\mathrm{outer}(i)$ and $\neg\mathrm{outer}(j)$, in which case $d_j / d_i = 1 \le M^{2r}$, or $0 \le j \le i \le 2r + k$.
- When $0 \le j \le i \le 2r + k$, define the clamped interior indices $\tilde{j} := \min(\max(j, r), r+k)$ and $\tilde{i} := \max(\min(i, r+k), r)$, so $r \le \tilde{j} \le \tilde{i} \le r+k$. Inside $[r, r+k]$, `IsTor k r d` gives $d_r \le 1 \le d_l \le d_{r+k}$ ($r < l < r+k$), whence $d_{\tilde{j}} \le d_{\tilde{i}}$ with factor $M^0 = 1$. Chaining at most $r - j \le r$ steps on the left outer tail $[0, r]$ and at most $i - (r+k) \le r$ steps on the right outer tail $[r+k, 2r+k]$ gives
  $$
  \frac{d_j}{d_i} = \frac{d_j}{d_{\tilde{j}}} \cdot \frac{d_{\tilde{j}}}{d_{\tilde{i}}} \cdot \frac{d_{\tilde{i}}}{d_i} \le M^{\max(0,\, r - j) + \max(0,\, i - (r + k))} \le M^{2r}.
  $$
- Moreover, $c_\sharp(k,r) = 2r$ is exact for every $k \ge 1, r \ge 1$: setting $d_a = M^{r-a}$ ($0 \le a \le r$), $d_l = 1$ ($r < l < r+k$), and $d_{2r+k-a} = M^{-(r-a)}$ ($0 \le a \le r$) satisfies all four clauses of `IsTor k r d` with $d_a / d_{a+1} = M$, and the Lie-algebra element $A = i E_{2r+k, 0} \in \mathfrak{u}(H_q(k,r))$ vanishes on all of $\mathrm{up}(k,r)$ while attaining $(\operatorname{dg}(d)^{-1} A \operatorname{dg}(d))_{2r+k, 0} = i\, d_0 / d_{2r+k} = i M^{2r}$ (Appendix B, Table B1).

Replacing $c = 2r+k+1$ by $c_\sharp(k,r) = 2r$ in `AbsBound` tightens the uniform orbit bound $K = C C_w A^{m + c m}$ (`ProdNormLe.lean`, line 29) by $A^{(k+1)m}$ ($2^{(k+1)m} = 2^4 = 16$ at $k = r = 1, A = 2, m = 2$; Table B2).

### 2.4 Square-Zero Witt Root Vectors, Derivative Cancellation, and Compact Haar Cutoff Uniqueness

For each $0 \le a < r$, write $\mathrm{nxt}(a) := a + 1$ and $\mathrm{nxtS}(a) := 2r + k - a - 1$, and define the Witt root vector (`RootVectors.lean`, lines 84–85, 199)
$$
E_a := \mathrm{rootE}(k,r,a,\kappa_a) := \kappa_a E_{a, a+1} - \overline{\kappa_a} E_{2r+k-a-1, 2r+k-a}, \qquad
\kappa_a := \begin{cases}
c_a^{-1} & \text{if } a + 1 < r, \\
(\rho c_a)^{-1} & \text{if } a = r - 1.
\end{cases}
$$
Because $k \ge 1$, the four indices $a, a+1, 2r+k-a-1, 2r+k-a$ are pairwise distinct (`rootE_sq`, lines 101–109), so $E_a \in \mathfrak{u}(H_q(k,r))$ (`rootE_lie`) is **square-zero**: $E_a^2 = 0$. Given $g' = \Gamma \operatorname{dg}(d) R \in U(H_{p,k})$ with $R^H R = I_n$, set $Y := R^H E_a R \in \mathfrak{u}(H_{p,k})$. Then $\|Y\| \le 2|\kappa_a| \le C_0 := \sum_{b=0}^{r-1} 2|\kappa_b|$ (`norm_conj_rootE`), $Y^2 = 0$ implies $\exp(\tau Y) = I_n + \tau Y$ (`ex_of_mul_self_eq_zero`), and `dg_rootE` gives $\operatorname{dg}(d) E_a = \alpha_a E_a \operatorname{dg}(d)$ with $\alpha_a := d_a / d_{a+1} > 0$. Consequently (`RootVec`, lines 230–330),
$$
g' \exp(\tau Y) g'^{-1} = I_n + (\alpha_a \tau)\, \Gamma E_a \Gamma^{-1} \in N_{k,r}, \qquad
\psi_{z,c}\bigl(g' \exp(\tau Y) g'^{-1}\bigr) = \exp(i \alpha_a \tau) \quad (\tau \in \mathbb{R}).
$$

**Theorem 2.1 (Non-Distributional Smooth-Vector Bessel Uniqueness and Sharp Witt-Rank Orbit Bounds).** *Let $k \ge 1$, $r \ge 1$, $n = 2r+k+1$, $z \in W_b(k,r)$ with $T_z > 0$, and $c \in (\mathbb{C}^\times)^r$.*
1. *Existence of adapted frames and three-way splitting (`AdaptExists`, `SpanG`, `Decomp`):* *There exists $\Gamma \in M_n(\mathbb{C})$ satisfying `IsAdapt k r z Γ` constructed by at most two generalized reflections, $\mathfrak{u}(H_{p,k}) = \mathrm{InUw}(k,r,z) + \mathrm{InN}(k,r) + \mathrm{InQ}(k,r,\Gamma)$, and every $g \in U(H_{p,k})$ factors as $g = h m (\Gamma \operatorname{dg}(d) R)$ with $h \in U_{W,z}$, $m \in N_{k,r}$, `IsTor k r d`, $R^H R = I_n$, and $\Gamma \operatorname{dg}(d) R \in U(H_{p,k})$.*
2. *Sharp two-sided Witt-rank `TorBound`:* *For every `IsTor k r d`, $R^H R = I_n$, $M \ge 1$ with $d_a \le M d_{a+1}$ ($0 \le a < r$), and $A \in M_n(\mathbb{C})$ vanishing on $\mathrm{up}(k,r)$,*
   $$
   \bigl\|(\operatorname{dg}(d) R)^{-1} A (\operatorname{dg}(d) R)\bigr\| \le n^2 \|A\| M^{2r} \le n^2 \|A\| M^{2r+k+1},
   $$
   *and the exponent $c_\sharp(k,r) = 2r$ is sharp, attained on $\mathfrak{u}(H_q(k,r))$ by $A = i E_{2r+k, 0}$.*
3. *Uniform orbit boundedness (`Bounded`, `NormPsiGen.lean`, lines 98–179):* *For any unitary representation $(\sigma, \mathcal{H})$ of $U(H_{p,k})$, any finite-dimensional unitary $(U_{W,z}, \pi, W_p)$, any `CWLin` $(N_{k,r}, \psi_{z,c})$-equivariant map $B : \mathcal{H} \to W_p$, and any smooth vector $w \in \mathcal{H}^\infty$, there exists $K \ge 0$ such that $\|B(\sigma(g)w)\| \le K$ for all $g \in U(H_{p,k})$.*
4. *Conditional large-gap Bessel multiplicity one (`BesselMapUniqGap`, `BesselMapUniqGapAlt.lean`, lines 33–35):* *Assume the imported Harish-Chandra discrete-series input (`GlobalTheory.GapIn.Hyp`) and orbit-space rank-one factorization (`thmM` + `stMFix`) stated in §1.3, and assume that the finite-dimensional unitary target representation $(\pi, W_p)$ of $U_{W,z} \cong U(k)$ is **irreducible**. If $\sigma$ is a discrete-series unitary representation of $U(H_{p,k})$ with Harish-Chandra parameter gap $h \ge T_{\mathrm{uniq}}(k,r) = 120(2r+k+1)^3$ and $(B_1, B_2)$ satisfy `IsBesselMapSm` into $(\pi, W_p)$, then there exist $(a, b) \ne (0, 0)$ in $\mathbb{C}^2$ such that $a B_1(v) + b B_2(v) = 0$ for all $v \in \mathcal{H}^\infty$.*

*Proof.* Parts (1) and (2) follow from Sections 2.1–2.3. For (3), `SpanG` together with equivariance along $\mathrm{InUw}(k,r,z)$ and $\mathrm{InN}(k,r)$ yields a `QBd` seminorm bound of order $m$ for a basis $\{Q_i\}$ of $\mathrm{InQ}(k,r,\Gamma)$ (`QBound`, `BesselMapUniqGap.lean`, lines 105–112). Write $g = h m g'$ with $g' = \Gamma \operatorname{dg}(d) R$ by (1); equivariance and unitarity of $\pi(h)$ give $\|B(\sigma(g)w)\| = \|B(\sigma(g')w)\|$. Set $M := \max\bigl(1, \max_{0 \le a < r} d_a / d_{a+1}\bigr) \ge 1$. By (2), $\|g'^{-1} Q_i g'\| \le C_0 M^c$ with $c = 2r$ (or $c = 2r+k+1$ in Lean), so `QBd` gives $\|B(\sigma(g') d\sigma(Y)^j w)\| \le K M^{c m}$ for any $j \le c m$ and $Y \in \mathfrak{u}(H_{p,k})$ with $\|Y\| \le C_0$, where $K := C C_w \max(1, C_0)^{m + c m}$ (`ProdNormLe.lean`, lines 23–59). If $M = 1$, taking $j = 0$ gives $\|B(\sigma(g')w)\| \le K$. If $M > 1$, choose $a_0$ with $\alpha_{a_0} = d_{a_0}/d_{a_0+1} = M$; differentiating $B(\sigma(g' \exp(\tau Y)) u) = e^{i M \tau} B(\sigma(g') u)$ at $\tau = 0$ gives $B(\sigma(g') d\sigma(Y) u) = i M B(\sigma(g') u)$, and iterating $j = c m$ times yields $M^{c m} \|B(\sigma(g')w)\| = \|B(\sigma(g') d\sigma(Y)^{c m} w)\| \le K M^{c m}$. Canceling $M^{c m} > 0$ proves $\|B(\sigma(g)w)\| \le K$.

For (4), by `GlobalTheory.GapIn.Hyp` and $h \ge 120 n^3$, there exists a unit $K$-finite smooth vector $w_0 \in \mathcal{H}^\infty$ whose matrix coefficients decay as $O(g_N(x)^{-a_M})$ ($a_M = n^3 \ge \mathrm{AB}(k,r)$) and lie in $L^1(G) \cap L^2(G)$, with formal degree $d > 0$ and dense $G$-orbit in $\mathcal{H}^\infty$ for every finite collection of Lie-monomial seminorms (`OrbitMult.lean`, lines 138–193). Passing to diagonalized data (`stDiagExists`) and conjugating $c$ to $c_{\mathrm{std}}$ via $\tau \in G$ (`TorConj`), define $W_j(g) := B_j(\sigma(\tau g) w_0)$ ($j = 1, 2$). By (3), $\sup_{g \in G} \|W_j(g)\| \le K_j < \infty$, and by `ContinuousOnOrbit`, $W_j$ is continuous on $G$, hence strongly measurable; moreover, $g_N(x^{-1} y)^{-a_M} \|W_j(y)\| \le K_j g_N(x^{-1} y)^{-a_M} \in L^1(G, \mu_G)$ by left-invariance of $\mu_G$ and `gN_integrable`. Applying the imported theorem `thmM` (§1.3) gives a rank-one factorization map $l : \mathcal{H} \to W_p$ (`IsMultOneMap D X l`), and applying `stMFix` (§1.3) to $W_j$ produces scalars $c_1, c_2 \in \mathbb{C}$ such that
$$
\int_G d\, \overline{\langle w_0, \sigma(y) w_0 \rangle}\, W_j(x y)\, d\mu_G(y) = c_j\, l(\sigma(x) w_0) \qquad (\forall x \in G,\; j = 1, 2).
$$
To identify the left-hand side with $W_j(x) = B_j(\sigma(\tau x) w_0)$, we prove the cutoff commutation lemma (`CutDer` + `CutLim`, `TruncatedDerivation.lean:67-162`, `TruncatedDerivationLimit.lean:60-156`) for any `CWLin` functional $B$, smooth vector $w \in \mathcal{H}^\infty$ with $\sup_{g \in G} \|B(\sigma(g)w)\| \le K$, and Schur reproduction $\int_G \overline{\langle v, \sigma(y)w \rangle_{\mathcal{H}}}\, \sigma(y) w\, d\mu_G(y) = \kappa v$ ($\kappa = d^{-1}$ here, with $y \mapsto \langle v, \sigma(y)w \rangle \in L^1(G, \mu_G)$ for all $v \in \mathcal{H}^\infty$). Fix a smooth compactly supported cutoff $\rho \in C_c^\infty(M_n(\mathbb{C}), \mathbb{R})$ with $\rho(0) = 1$, and for $R > 0$ define
$$
\operatorname{cutI}(R, \rho, v) := \int_G \rho(R^{-1} y)\, \overline{\langle v, \sigma(y) w \rangle_{\mathcal{H}}}\, \sigma(y) w\, d\mu_G(y) \in \mathcal{H}^\infty.
$$
Because $\rho(R^{-1}\cdot)$ has compact support, left-invariance of $\mu_G$ (changing variables $y \mapsto \exp(t X) y$ for $X \in \mathfrak{u}(H_{p,k})$) and unitarity of $\sigma(\exp(tX))$ transfer the left action off $\sigma(y)w$ onto $\rho$ and $v$, avoiding any $\operatorname{Ad}(y^{-1})X$ growth:
$$
\sigma(\exp(t X))\operatorname{cutI}(R, \rho, v) = \int_G \rho\bigl(\exp(-t X)(R^{-1} y)\bigr)\, \langle \sigma(y) w, \sigma(\exp(t X)) v \rangle_{\mathcal{H}}\, \sigma(y) w\, d\mu_G(y).
$$
Since $t \in [-1, 1]$ and $\operatorname{supp}(\rho)$ are compact, the integrand vanishes outside the fixed compact set $K_{R,X} := \{R \exp(t X) m : t \in [-1, 1],\, m \in \operatorname{supp}(\rho)\}$ (`isCompact_img`), and differentiating at $t = 0$ under the compactly supported Bochner integral yields the exact product rule (`CutDer`):
$$
d\sigma(X)\operatorname{cutI}(R, \rho, v) = \operatorname{cutI}(R, L_X \rho, v) + \operatorname{cutI}(R, \rho, d\sigma(X) v), \qquad (L_X \rho)(y) := \left.\frac{d}{dt}\right|_{t=0} \rho(\exp(-t X) y).
$$
Crucially, $L_X \rho \in C_c^\infty(M_n(\mathbb{C}), \mathbb{R})$ satisfies $(L_X \rho)(0) = 0$ because $\exp(-t X) \cdot 0 = 0$ is constant in $t$. By induction on the word length of any Lie monomial $W = [X_1, \dots, X_m]$ (`tendsto_dsW`),
$$
d\sigma(W)\operatorname{cutI}(N+1, \rho, v) \xrightarrow{N \to \infty} \rho(0)\, \kappa\, d\sigma(W) v = \kappa\, d\sigma(W) v \qquad \text{in } \mathcal{H}:
$$
the base case $W = \emptyset$ follows by dominated convergence on $G$ with majorant $\|\rho\|_\infty \|w\| |\langle v, \sigma(y) w \rangle| \in L^1(G, \mu_G)$ (using $\rho((N+1)^{-1} y) \to \rho(0)$ pointwise), and the inductive step writes $d\sigma(W \cdot X)\operatorname{cutI}(N+1,\rho,v) = d\sigma(W)\operatorname{cutI}(N+1, L_X\rho, v) + d\sigma(W)\operatorname{cutI}(N+1, \rho, d\sigma(X)v)$, where the first term converges to $(L_X \rho)(0)\,\kappa\, d\sigma(W) v = 0$ and the second to $\rho(0)\,\kappa\, d\sigma(W) d\sigma(X) v = \kappa\, d\sigma(W \cdot X) v$. By `CWLin` (`Factor`), $B(u) = \sum_i \beta_i(d\sigma(W_i) u)$ for bounded linear maps $\beta_i \in \mathcal{B}(\mathcal{H}, W_p)$, so $B(\operatorname{cutI}(N+1, \rho, v)) \to \kappa B(v)$ as $N \to \infty$. On the other hand, for each finite $N$, compact support of $\rho((N+1)^{-1}\cdot)$ allows passing $d\sigma(W_i)$ and $\beta_i$ inside the Bochner integral (`dsW_cutI`), giving
$$
B\bigl(\operatorname{cutI}(N+1, \rho, v)\bigr) = \int_G \rho\bigl((N+1)^{-1} y\bigr)\, \overline{\langle v, \sigma(y) w \rangle_{\mathcal{H}}}\, B(\sigma(y) w)\, d\mu_G(y).
$$
Because $\|B(\sigma(y) w)\| \le K$ and $y \mapsto \langle v, \sigma(y) w \rangle \in L^1(G, \mu_G)$, dominated convergence (with majorant $\|\rho\|_\infty K |\langle v, \sigma(y) w \rangle|$) sends the right-hand side to $\int_G \overline{\langle v, \sigma(y) w \rangle_{\mathcal{H}}}\, B(\sigma(y) w)\, d\mu_G(y)$ as $N \to \infty$. Equating the two limits proves `CutLim`. Applying `CutLim` to $B(\cdot) := B_j(\sigma(\tau x) \cdot)$ at $v = w_0$ gives
$$
d^{-1} B_j(\sigma(\tau x) w_0) = \int_G \overline{\langle w_0, \sigma(y) w_0 \rangle_{\mathcal{H}}}\, B_j(\sigma(\tau x y) w_0)\, d\mu_G(y) = d^{-1} c_j\, l(\sigma(x) w_0),
$$
whence $B_j(\sigma(\tau x) w_0) = c_j\, l(\sigma(x) w_0)$ for all $x \in G$. Setting $(a, b) := (c_2, -c_1) \ne (0,0)$ if $c_1 \ne 0$ and $(a, b) := (1, 0)$ if $c_1 = 0$, the combination $a B_1 + b B_2$ vanishes on $\{\sigma(\tau g) w_0 : g \in G\}$, hence identically on $\mathcal{H}^\infty$ by `CWLin` seminorm density (`CWLin.eq_zero`, `ContinuousOnOrbit.lean`, lines 78–98). $\square$

---

## 3. Tier-2 Proportionality, Rank-One Factorization, and Spectral-Gap Hierarchy

Once `BesselMapUniqGap` (`UniqGap`) holds in the large-gap regime $h \ge 120(2r+k+1)^3$, commit `e7c8972c` deduces scalar proportionality of Bessel functionals, rank-one factorization of the integrated Bessel operator $\operatorname{be}$, and $L^2$ Fubini-unfolding nonvanishing without invoking Harish-Chandra subquotients.

**Theorem 3.1 (Tier-2 Proportionality, Rank-One Factorization, GGP Nonvanishing, and Threshold Hierarchy).** *Let $k \ge 1$, $r \ge 1$, and let $\sigma$ be a discrete-series unitary representation of $G = U(H_{p,k})$ with Harish-Chandra parameter gap $h \ge T_{\mathrm{uniq}}(k,r) = 120(2r+k+1)^3$. For parts (1)–(2), assume the imported interfaces of Theorem 2.1(4) (`GlobalTheory.GapIn.Hyp`, `thmM`, `stMFix`, §1.3) and that the finite-dimensional unitary target $(\pi, W_p)$ of $U_{W,z} \cong U(k)$ is **irreducible**.*
1. *Scalar proportionality (`aIsL`, `AtFormAdmOneOfSteps.lean`, lines 80–105): If $B, l : \mathcal{H} \to W_p$ are continuous $(S_z, \psi_{z,c}, \pi)$-equivariant smooth-vector Bessel maps (`IsBesselMapSm`) into the irreducible target $(\pi, W_p)$ and there exists $x_0 \in \mathcal{H}^\infty$ with $l(x_0) \ne 0$, then there exists a unique scalar $c_0 \in \mathbb{C}$ such that $B(v) = c_0 \cdot l(v)$ for all $v \in \mathcal{H}^\infty$.*
2. *Rank-one Hermitian factorization (`shape_of`, `AtFormAdmOneOfSteps.lean`, lines 107–183): Assume `BeConv` (convergence and formal adjointness $\operatorname{be}(x,v)^* = \operatorname{be}(v,x)$ of the integrated Bessel kernel), `NormIdSm` ($L^2$-norm identity), and `BeBessel` (equivariance of $x \mapsto \operatorname{be}(x,v)\xi$). If $\operatorname{be}(z, c, \pi, \sigma, \mu_W, \mu_N)(x_0, y_0) \ne 0$ for some $x_0, y_0 \in \mathrm{DDsp}(\sigma, w_0)$, then there exists a nonzero continuous $(N_{k,r}, \psi_{z,c})$-equivariant map $l : \mathcal{H} \to W_p$ such that*
   $$
   \operatorname{be}(z, c, \pi, \sigma, \mu_W, \mu_N)(x, v) = l(x) \otimes l(v)^* : \xi \mapsto \langle l(v), \xi \rangle_{W_p}\, l(x) \qquad (x \in \mathcal{H}^\infty,\; v \in \mathrm{DDsp}(\sigma, w_0)).
   $$
3. *Fubini-unfolding GGP nonvanishing (`BesselNonvanishingReduction.lean`, lines 169–182, 271): If $W : G \to W_p$ is continuous, $(S_z, \psi_{z,c})$-equivariant (`IsSPsiEquiv`), satisfies $0 < \|W\|_{L^2(S_z \backslash G)}^2 < \infty$, and reproduces under right convolution against $e_{\mathrm{fun}}(y) := \operatorname{fdeg}_H(\mu_G, \sigma, w_0)\,\overline{\langle w_0, \sigma(y) w_0\rangle}$, then there exist $x, y \in \mathrm{DDsp}(\sigma, w_0)$ with $\operatorname{be}(z, c, \pi, \sigma, \mu_W, \mu_N)(x, y) \ne 0$.*
4. *Exact spectral-gap threshold relations and non-universal ordering of `GapCell` vs. `GapOK`:* Define the decay exponent $a_{\mathrm{Of}}(r, h) := h / (8\sqrt{2(r+1)})$ and the explicit polynomial constants (`BesselNonvanishingReduction.lean`, lines 22–34; `OnePlaceKF.lean`, lines 58–60):
   $$
   A_G(k,r) := 4(k+r)(r+1), \quad d_N(k,r) := r(r-1) + 2r(k+1) + r^2, \quad A_S(k,r) := (2r+k)\, d_N(k,r),
   $$
   $$
   M_{\exp}(r) := 2(r^2+r+1), \quad A_{\mathrm{OK},1}(k,r) := 2 M_{\exp}(r)(A_S + A_G) + A_G + 3, \quad A_{\mathrm{OK},2}(k,r) := 9(r+1)n^2 + 3 A_G + 3,
   $$
   $$
   A_{\mathrm{cell}}(k,r) := 10(r+1)^2 (A_S + A_G) + 2 A_G + 4.
   $$
   Then `GapOK k r h` is the four-part conjunction $1 \le k \land h \ge T_{\mathrm{uniq}}(k,r) \land a_{\mathrm{Of}}(r,h) \ge A_{\mathrm{OK},1}(k,r) \land a_{\mathrm{Of}}(r,h) \ge A_{\mathrm{OK},2}(k,r)$, while `GapCell k r h` is $a_{\mathrm{Of}}(r,h) \ge A_{\mathrm{cell}}(k,r)$, i.e. $h \ge T_{\mathrm{cell}}(k,r) := 8\sqrt{2(r+1)}\, A_{\mathrm{cell}}(k,r)$. For every $k \ge 1, r \ge 1$:
   - (a) $T_{\mathrm{DS}} = 1 < T_{L^1}(k,r) = 2r+k+1 < T_{\mathrm{AB}}(k,r) = 2(k+r)(r+1)+1 < \min\bigl(T_{\mathrm{uniq}}(k,r), T_{\mathrm{cell}}(k,r)\bigr)$;
   - (b) $A_{\mathrm{cell}}(k,r) > \max\bigl(A_{\mathrm{OK},1}(k,r), A_{\mathrm{OK},2}(k,r)\bigr)$ identically, so `GapCell` implies both decay clauses of `GapOK`;
   - (c) however, $T_{\mathrm{cell}}(k,r)$ and $T_{\mathrm{uniq}}(k,r) = 120 n^3$ are **not** universally ordered: at $r = 1$, $8\sqrt{2(r+1)} = 16$ gives
     $$
     T_{\mathrm{cell}}(k,1) = 1280 k^2 + 9856 k + 9280, \qquad T_{\mathrm{uniq}}(k,1) = 120(k+3)^3 = 120 k^3 + 1080 k^2 + 3240 k + 3240,
     $$
     so $T_{\mathrm{cell}}(k,1) > T_{\mathrm{uniq}}(k,1)$ for $1 \le k \le 8$ (e.g. $20416 > 7680$ at $k=1$ and $170048 > 159720$ at $k=8$), whereas $T_{\mathrm{uniq}}(k,1) > T_{\mathrm{cell}}(k,1)$ for **all** $k \ge 9$ (e.g. $201664 < 207360$ at $k=9$ and $235840 < 263640$ at $k=10$). Consequently, `GapCell` does not imply `GapOK`, and the open-cell Plancherel reduction in §4 requires `GapOK k r h` $\land$ `GapCell k r h` jointly.

*Proof.* For (1), `UniqGap` applied to $(B, l)$ produces $(\alpha, \beta) \ne (0,0)$ with $\alpha B(v) + \beta l(v) = 0$ on $\mathcal{H}^\infty$. If $\alpha = 0$, then $\beta \ne 0$ and $\beta l(x_0) = 0$, contradicting $l(x_0) \ne 0$; thus $\alpha \ne 0$ and $B(v) = (-\beta/\alpha) l(v)$ on $\mathcal{H}^\infty$.

For (2), choose $\xi_0 \in W_p$ with $B_0(x_0) := \operatorname{be}(x_0, y_0)\xi_0 \ne 0$. Applying (1) to $x \mapsto \operatorname{be}(x,v)\xi$ and $B_0$ gives $\mathrm{cf}(v,\xi) \in \mathbb{C}$ with $\operatorname{be}(x,v)\xi = \mathrm{cf}(v,\xi) B_0(x)$. Formal adjointness $\operatorname{be}(x,v)^* = \operatorname{be}(v,x)$ in our second-variable-linear inner product gives $\mathrm{cf}(v,\xi)\langle \eta, B_0(x)\rangle_{W_p} = \langle \eta, \operatorname{be}(x,v)\xi\rangle_{W_p} = \langle \operatorname{be}(v,x)\eta, \xi\rangle_{W_p} = \overline{\mathrm{cf}(x,\eta)}\langle B_0(v), \xi\rangle_{W_p}$; evaluating at $(x, \eta) = (x_0, B_0(x_0))$ yields $\mathrm{cf}(v,\xi) = \kappa \langle B_0(v), \xi\rangle_{W_p}$ with $\kappa = \overline{\mathrm{cf}(x_0, B_0(x_0))} / \|B_0(x_0)\|^2$. Setting $x = v = x_0$ and $\xi = B_0(x_0)$ in `NormIdSm` shows $\kappa \|B_0(x_0)\|^4 \in \mathbb{R}_{\ge 0}$, and $\kappa \ne 0$ since $\operatorname{be}(x_0, y_0)\xi_0 \ne 0$. Hence $\kappa > 0$, and $l(x) := \sqrt{\kappa}\, B_0(x)$ gives $\operatorname{be}(x,v)\xi = \langle l(v), \xi\rangle_{W_p}\, l(x)$.

For (3), expanding $W(x) = (W * e_{\mathrm{fun}})(x)$ and integrating $\|W(x)\|^2$ over $S_z \backslash G$ via Fubini's theorem and `GrowthG`/`DecDD` expresses $\|W\|_{L^2(S_z \backslash G)}^2 > 0$ as an integral involving $\operatorname{be}(x,y)$ for $x, y \in \mathrm{DDsp}(\sigma, w_0)$, forcing $\operatorname{be}(x,y) \ne 0$ for some pair $(x,y)$.

For (4), writing $k = 1 + u$ and $r = 1 + v$ with $u, v \ge 0$, every polynomial coefficient of $A_{\mathrm{cell}} - A_{\mathrm{OK},1}$ and $A_{\mathrm{cell}} - A_{\mathrm{OK},2}$ in $(u, v)$ is strictly positive (with minimum values $885$ and $937$ at $u = v = 0$), proving (b). For (a), $n = 2r+k+1 \ge 4 > 1 = T_{\mathrm{DS}}$, $T_{\mathrm{AB}} - T_{L^1} = 2kr + k + 2r^2 \ge 5 > 0$, $120 n^3 - T_{\mathrm{AB}} > 120 n^3 - 2n^2 > 0$, and $T_{\mathrm{cell}} \ge 16 \cdot 40 A_G > T_{\mathrm{AB}}$. For (c), setting $r = 1$ gives $d_N(k,1) = 2k+3$, $A_S(k,1) = (k+2)(2k+3)$, $A_G(k,1) = 8(k+1)$, and $T_{\mathrm{cell}}(k,1) = 16(40(A_S + A_G) + 2A_G + 4) = 1280 k^2 + 9856 k + 9280$. Setting $k = 9 + t$ ($t \ge 0$) yields
$$
T_{\mathrm{uniq}}(9+t, 1) - T_{\mathrm{cell}}(9+t, 1) = 120 t^3 + 3040 t^2 + 23624 t + 5696 > 0 \qquad (\forall t \ge 0),
$$
whereas direct evaluation gives $T_{\mathrm{cell}}(k,1) - T_{\mathrm{uniq}}(k,1) > 0$ for $1 \le k \le 8$ (verified symbolically in `bessel_uniq_orbit_model.py`). $\square$



---

## 4. Open-Cell $|S|^0 d^{+2} d^{-3} = d^{-1}$ Cancel-and-Scale Law and Complex Torus Seam

### 4.1 Complex Character-Scale Torus $a_T(k,r,\alpha)$ and Open-Cell Stabilizer Triviality

To pass between a general nonzero Bessel character scale $c \in \mathbb{C}^\times$ and the standard scale $c_{\mathrm{std}} = -2i$, define for $\alpha \in \mathbb{C}^\times$ the diagonal torus matrix $a_T(k,r,\alpha) := \operatorname{diagonal}(d_T(k,r,\alpha))$ (`LebesgueRootCoordinatesMapBesselTorusConj.lean`, lines 12–155), where
$$
d_T(k,r,\alpha)_i := \begin{cases}
\alpha^{r-i} & \text{if } i < r, \\
1 & \text{if } r \le i \le r+k, \\
(\overline{\alpha}^{i-(r+k)})^{-1} & \text{if } r+k < i.
\end{cases}
$$

**Lemma 4.1 (Complex Torus Polar Decomposition, Jacobian, and Open-Cell Stabilizer Triviality).**
1. *Polar factorization and Haar Jacobian (`TorusJac.haar_map_conj`, lines 137–151):* For every $\alpha \in \mathbb{C}^\times$, $a_T(k,r,\alpha) \in U(H_{p,k})$, $a_T(k,r,\alpha)$ commutes with $U_{W,z}$, $\psi_{z, c}(a_T(k,r,\alpha) n a_T(k,r,\alpha)^{-1}) = \psi_{z, c\alpha}(n)$ for $n \in N_{k,r}$, and $a_T(k,r,\alpha) = a_{\mathrm{Dil}}(k,r,\|\alpha\|)\, a_T(k,r,\alpha/\|\alpha\|)$. Consequently, conjugation by $a_T(k,r,\alpha)$ rescales the Haar measure $\mu_N$ on $N_{k,r}$ by $\|\alpha\|^{-\kappa(k,r)}$, where
   $$
   \kappa(k,r) := \sum_{a=0}^{r-1} 2\bigl(2(r-a) + k\bigr)(r-a) = \mathrm{halfDimensionBlockSummand}(k,r) + \sum_{a=0}^{r-1} 2(r-a),
   $$
   matching the unipotent dilation exponent of Paper 231 [5, Theorem 2.1].
2. *Open-cell conjugation (`bigCell_conj`):* For $q = (q_1, q_2) \in (\mathbb{C}^\times)^r \times \mathbb{C}$ and section $\mu_{\mathrm{sec}}(q_2) \in U(k,1)$,
   $$
   a_T(k,r,\alpha)^{-1}\, \mathrm{bigCell}(k,r,q_1,\mu_{\mathrm{sec}}(q_2))\, a_T(k,r,\alpha) = \mathrm{bigCell}\!\Bigl(k, r, \bigl(|\alpha|^{2(r-a)} q_{1,a}\bigr)_{a=0}^{r-1}, \mu_{\mathrm{sec}}(q_2)\Bigr),
   $$
   and the open-cell weight `bcWeight` scales under $d_S(r, |\alpha|^2)(q) := ((|\alpha|^{2(r-a)} q_{1,a})_{a=0}^{r-1}, q_2)$ with Lebesgue–weight Jacobian $(|\alpha|^2)^{-\kappa(k,r)}$ (`lintegral_weight_scale`, `UniformBesselConstant.lean`, lines 142–156).
3. *Open-cell stabilizer triviality (`rStab_bigCell`, `UniformBesselConstant.lean`, lines 61–126):* Whenever $q_{1,a} \ne 0$ for all $0 \le a < r$ and $\gamma = \mathrm{bigCell}(k,r,q_1,\mu) \in U(H_{p,k})$, the relative unipotent stabilizer $R_{\mathrm{Stab}}(\gamma) := N_{k,r} \cap \gamma N_{k,r} \gamma^{-1}$ is trivial: $R_{\mathrm{Stab}}(\gamma) = \{I_n\}$.

*Proof.* Part (1) follows from $a_T(k,r,\alpha)^H H_{p,k} a_T(k,r,\alpha) = H_{p,k}$ together with compact subgroup invariance of $\mu_N$ under the unit circle $\{a_T(k,r,u) : |u| = 1\}$ and the real dilation Jacobian $\|\alpha\|^{-\kappa(k,r)}$ from [5, Theorem 2.1], splitting into the complex Levi-block real dimension $\mathrm{halfDimensionBlockSummand}(k,r) = \sum_{a=0}^{r-1} 2(2(r-a)+k-1)(r-a)$ plus $\sum_{a=0}^{r-1} 2(r-a)$ from the diagonal anti-diagonal blocks. Part (2) follows from $(d_T(k,r,\alpha)_a)^{-1} q_{1,a} d_T(k,r,\alpha)_{2r+k-a} = \alpha^{-(r-a)} q_{1,a} \overline{\alpha}^{-(r-a)} = |\alpha|^{-2(r-a)} q_{1,a}$ (and its inverse action on the lower-left block). For (3), if $a \in R_{\mathrm{Stab}}(\gamma)$, then $a \in N_{k,r}$ and $b := \gamma^{-1} a \gamma \in N_{k,r}$ satisfy $a \gamma = \gamma b$. Comparing the top $r$ rows ($i < r$) against the anti-diagonal support of $\mathrm{bigCell}(k,r,q_1,\mu)$ forces $(a\gamma)_{i,j} = \gamma_{i,j}$, hence $a = I_n$ on rows $i < r$; upper-triangularity of $a, b \in N_{k,r}$ and nonvanishing $q_{1,a} \ne 0$ then force $a = I_n$ on all remaining rows. $\square$

### 4.2 Open-Cell Measures, Local Normalization Hypotheses, and the Conditional $|S|^0 d^{+2} d^{-3} = d^{-1}$ Cancel-and-Scale Law

Before stating Theorem 4.1, we define explicitly all geometric, measure-theoretic, and normalization hypotheses matching `NormalizedLocalScale.lean:55-148, 188-193`, `StatementBF.lean:144-149`, and `RelevantZeroGramTerms.lean:412-417`:
- **Smooth middle-block section (`IsSection`):** A map $\mu_{\mathrm{sec}} : \mathbb{C} \to M_{k+1}(\mathbb{C})$ whose matrix entries are $C^\infty$ on $\{\zeta \in \mathbb{C} : |\zeta|^2 > T_z T_{z'}\}$ and satisfy $\mu_{\mathrm{sec}}(\zeta)^H H_b(k)\, \mu_{\mathrm{sec}}(\zeta) = H_b(k)$ and $\mathrm{herm}_{H_b(k)}(\mu_{\mathrm{sec}}(\zeta) z'_{W_b}, z_{W_b}) = \zeta$ there (where $z_{W_b}, z'_{W_b} \in \mathbb{C}^{k+1}$ are the $W_b$-projections of $z, z'$).
- **Open-cell Jacobian weight (`bcWeight`):** Writing $M_{\dim}(k,r,a) := 2(r - a) + k + 1$ for $0 \le a < r$ and $q = (q_1, q_2) \in (\mathbb{C}^\times)^r \times \mathbb{C}$,
  $$
  \mathrm{bcWeight}_{k,r}(T_z, T_{z'}; q) := \begin{cases}
  \displaystyle \Bigl(\prod_{a=0}^{r-1} |q_{1,a}|^{2(M_{\dim}(k,r,a) - 2)}\Bigr) \bigl(|q_2|^2 - T_z T_{z'}\bigr)^{k-1} & \text{if } |q_2|^2 \ge T_z T_{z'}, \\
  0 & \text{otherwise}.
  \end{cases}
  $$
- **Compatible local weight and measure package (`GoodW`):** A local datum $W = (W_p, W_q, \pi, \pi', z, z', \mu_G, \mu_W, \mu_{W'}, \mu_N, \nu_S, \nu_{S'})$ where $z, z' \in W_b(k,r)$ have $T_z, T_{z'} > 0$; $(W_p, \pi)$ and $(W_q, \pi')$ are **irreducible** finite-dimensional unitary representations of $U_{W,z} \cong U(k)$ and $U_{W,z'} \cong U(k)$ (corresponding to `IsHCTypeW` in commit `e7c8972c`); $\mu_G$ is a Haar measure on $G = U(H_{p,k})$; $\mu_W, \mu_{W'}$ are probability Haar measures on $U_{W,z}, U_{W,z'}$ ($\mu_W(U_{W,z}) = \mu_{W'}(U_{W,z'}) = 1$); $\mu_N$ is a nonzero finite-scale Lie Haar measure on $N_{k,r}$; and $\nu_S, \nu_{S'}$ are quotient measures on $S_z \backslash G$ and $S_{z'} \backslash G$ compatible with $\mu_G$ and the product Haar measures $\mu_{S_z} = (\mu_W \times \mu_N)_*$, $\mu_{S_{z'}} = (\mu_{W'} \times \mu_N)_*$ (`IsQuotMeas`).
- **Normalized local spectral datum (`GoodS`):** For a discrete-series parameter $(\varepsilon, \lambda)$ and nonzero character scale $c \in \mathbb{C}^\times$, a tuple $A = (\mathcal{H}, \sigma, B, B', v_0, c_N, A.\mathrm{deg})$ satisfies `GoodS` if:
  1. $(\sigma, \mathcal{H})$ is a discrete-series unitary representation of $G = U(H_{p,k})$ with parameter $(\varepsilon, \lambda)$, and $v_0 \in \mathcal{H}^\infty \setminus \{0\}$ is a nonzero vector in the minimal $K$-type (`lowKSub`), so $w_0 := \|v_0\|^{-1} v_0$ satisfies `IsLowUnitH`;
  2. $B : \mathcal{H} \to W_p$ and $B' : \mathcal{H} \to W_q$ are smooth-vector Bessel maps (`IsBesselMapSm`) for $(z, \psi_{z,c}, \pi)$ and $(z', \psi_{z',c}, \pi')$, respectively;
  3. **Quotient-norm normalization identities (`hmass` / `GoodS`):** $c_N > 0$ and the orbit functions $\Phi(g) := B(\sigma(g) v_0)$, $\Phi'(g) := B'(\sigma(g) v_0)$ satisfy
     $$
     \|\Phi\|_{L^2(S_z \backslash G, \nu_S)}^2 = c_N \dim_{\mathbb{C}}(W_p), \qquad
     \|\Phi'\|_{L^2(S_{z'} \backslash G, \nu_{S'})}^2 = c_N \dim_{\mathbb{C}}(W_q);
     $$
  4. **Reference Haar formal-degree tie (`cdScaleTie` / `GoodS`):** There exists a Cayley transform $P$ conjugating $U(H_{p,k})$ to the reference signature group $U(\varepsilon)$ (equipped with a fixed global reference Haar measure $\mu_{\mathrm{ref}} = s_{\mathrm{cd}} \cdot \mu_{G,\mathrm{std}}$ independent of $\lambda$) such that $A.\mathrm{deg} > 0$ is the Schur formal degree of $g \mapsto \sigma(P^{-1} g P)$ with respect to $\mu_{\mathrm{ref}}$.
- **Normalized and local Bessel amplitudes (`amp`, `A.J`) and open-cell mass (`MMv`):** In our second-variable-linear Hilbert inner product, for $\Phi : G \to W_p$, $\Phi' : G \to W_q$, $c_N > 0$, measure $\nu$ on $G$, and $\gamma \in G$, define $\mathrm{ampJ}(\nu, c_N, \Phi, \Phi', \gamma) \in \mathcal{B}(W_q, W_p)$ by
  $$
  \mathrm{ampJ}(\nu, c_N, \Phi, \Phi', \gamma)(\xi) := c_N^{-1} \int_G \langle \Phi'(g), \xi \rangle_{W_q}\, \Phi(\gamma g)\, d\nu(g) \qquad (\xi \in W_q),
  $$
  matching `(cN : ℂ)⁻¹ • ∫ x, (innerSL ℂ (Φ' x)).smulRight (Φ (γ * x)) ∂ν`. Setting $A.J(\nu, \gamma) := \mathrm{ampJ}(\nu, c_N, \Phi, \Phi', \gamma)$ and $\mathrm{amp}(\sigma, l, l', w_0, \nu, \gamma) := \mathrm{ampJ}(\nu, 1, g \mapsto l(\sigma(g)w_0), g \mapsto l'(\sigma(g)w_0), \gamma)$, the open-cell Plancherel mass is
  $$
  \mathrm{MMv}(D, w, w', A, \mu_{\mathrm{sec}}) := \int_{(\mathbb{C}^\times)^r \times \mathbb{C}} \mathrm{bcWeight}_{k,r}(T_z, T_{z'}; q)\, \Bigl\|A.J\bigl(\mu_G, \mathrm{bigCell}(k,r,q_1,\mu_{\mathrm{sec}}(q_2))\bigr)\Bigr\|_{\mathrm{HS}}^2 \, dq.
  $$

We now assemble the conditional deduction of `norm_eq_const_div_deg_gap` from the imported standard-scale Plancherel identity `bessel_setting_uniform_constant` (§1.3).

**Theorem 4.1 (Conditional Open-Cell $|S|^0 d^{+2} d^{-3} = d^{-1}$ Cancel-and-Scale Law).** *Assume all five imported interfaces stated in §1.3—namely (1) Harish-Chandra discrete-series decay (`GlobalTheory.GapIn.Hyp`), (2) orbit-space rank-one factorization (`thmM` + `stMFix`), (3) the standard-scale open-cell Plancherel identity on the $G$-invariant span $R.\mathrm{TK}$ (`bessel_setting_uniform_constant`), (4) the $K$-finite orbital-integral identification (`AmpKF0`, `CellConv`), and (5) the large-gap Bessel $L^2$-isometry (`isIsoB_sqrt_fdeg_smul_of_gap`)—together with a compatible local package $W$ satisfying `GoodW` (in particular, irreducible finite-dimensional unitary targets $(\pi, W_p)$ on $U_{W,z}$ and $(\pi', W_q)$ on $U_{W,z'}$) and a reference Haar tie `cdScaleTie`. Let $2 \le k$, $r \ge 1$, $c \in \mathbb{C}^\times$, $\alpha := c_{\mathrm{std}}/c$, and let $D_{\mathrm{std}}$ be the transported standard-scale datum built from $W$ by replacing $\mu_N$ with the rescaled Haar measure $\mu_1 := \|\alpha\|^{\kappa(k,r)} \mu_N$ (so $(\operatorname{Ad} a_T(k,r,\alpha))_* \mu_1 = \mu_N$), with standard-scale Plancherel constant $c_0(D_{\mathrm{std}}) > 0$ from Interface (3). Let $A = (\mathcal{H}, \sigma, B, B', v_0, c_N, A.\mathrm{deg})$ satisfy `GoodS` for a discrete-series parameter $(\varepsilon, \lambda)$ whose gap $h$ satisfies **both** `GapOK k r h` and `GapCell k r h` (by Theorem 3.1(4), neither alone suffices for all $(k,r)$). Set $w_0 := \|v_0\|^{-1} v_0$, $d := \operatorname{fdeg}_H(\mu_G, \sigma, w_0) > 0$, and let $l : \mathcal{H} \to W_p$, $l' : \mathcal{H} \to W_q$ be smooth-vector Bessel maps normalized by $\operatorname{be}(z,c,\pi,\sigma,\mu_W,\mu_N)(x,v) = l(x) \otimes l(v)^*$ and $\operatorname{be}(z',c,\pi',\sigma,\mu_{W'},\mu_N)(x,v) = l'(x) \otimes l'(v)^*$ for $x \in \mathcal{H}^\infty$ and $v \in R.\mathrm{TK}$. Then:*
1. *One-sided rescaling with transported quotient measure (`one_side_gap`, `AmplitudeEqSmulNormalisedAmplitudeLargeGap.lean:23-102`):* *For any smooth-vector Bessel map $B$ and $K$-finite $w \in \mathcal{H}$ with finite positive quotient mass $\|\,g \mapsto B(\sigma(g)w)\,\|_{L^2(S_z \backslash G, \nu_S)}^2 = m > 0$, there exists a $K$-finite $v$ with $l(v) \ne 0$ and a scalar $\beta \in \mathbb{C}$ such that $B(u) = \beta l(u)$ for all $u \in \mathcal{H}^\infty$ and $m \cdot d = |\beta|^2 \|w\|^2$.*
2. *Amplitude normalization (`amp_eq_smul_normalised_gap`, lines 104–184):* *Applying (1) to $A.B$ ($m = c_N \dim_{\mathbb{C}} W_p$) and $A.B'$ ($m' = c_N \dim_{\mathbb{C}} W_q$) at $w = v_0$ yields $\eta \in \mathbb{C}$ such that*
   $$
   A.J(\nu, \gamma) = \eta \cdot \mathrm{amp}(\sigma, l, l', w_0, \nu, \gamma), \qquad |\eta|^2 = d^2 \dim_{\mathbb{C}}(W_p)\dim_{\mathbb{C}}(W_q) \propto d^{+2}.
   $$
3. *Open-cell Hilbert–Schmidt integral (`lintegral_hsNormSq_amp_gap`, `LintegralAmplitudeNormSqBigCellGap.lean:35-161`):* *With $c_0(D_{\mathrm{std}}) > 0$ attached to the transported standard-scale datum $D_{\mathrm{std}}$ (with unipotent Haar measure $\mu_1 = \|\alpha\|^{\kappa(k,r)} \mu_N$),*
   $$
   \int_{(\mathbb{C}^\times)^r \times \mathbb{C}} \mathrm{bcWeight}_{k,r}(T_z, T_{z'}; q)\, \bigl\|\mathrm{amp}(\sigma, l, l', w_0, \mu_G, \mathrm{bigCell}(k,r,q_1,\mu_{\mathrm{sec}}(q_2)))\bigr\|_{\mathrm{HS}}^2 \, dq = \frac{(|\alpha|^2)^{-\kappa(k,r)} c_0(D_{\mathrm{std}})}{d^3}.
   $$
4. *Datum degree proportionality and complete $|S|^0 d^{+2} d^{-3} d^{+1} = 1$ cancellation (`DatumDegreeEqMulFormalDegreeGap.lean:21-63`; `OpenCellAmplitudeNormEqConstDivDegreeLargeGap.lean:51-127`):* *There exists $\kappa_0 > 0$ depending only on the Haar ratio between $\mu_G$ and the fixed Cayley-transported reference measure $\mu_{\mathrm{ref}}$ (independent of $\lambda$) such that $A.\mathrm{deg} = \kappa_0 d$, and hence*
   $$
   \mathrm{MMv}(D, w, w', A, \mu_{\mathrm{sec}}) = |\eta|^2 \cdot \frac{(|\alpha|^2)^{-\kappa(k,r)} c_0(D_{\mathrm{std}})}{d^3} = \frac{(|\alpha|^2)^{-\kappa(k,r)} c_0(D_{\mathrm{std}})\, \kappa_0 \dim_{\mathbb{C}}(W_p)\dim_{\mathbb{C}}(W_q)}{A.\mathrm{deg}} = \frac{K}{A.\mathrm{deg}},
   $$
   *where $K > 0$ is independent of the discrete-series parameter $\lambda$, formal degree $d$, and auxiliary $K$-finite vectors $(v, v')$.*

*Proof.* **Part (1):** Let $t := a_T(k,r,\alpha) \in G$ ($\alpha = c_{\mathrm{std}}/c$), so $t$ commutes with $U_{W,z}$ and satisfies $\psi_{z,c}(t n t^{-1}) = \psi_{z,c_{\mathrm{std}}}(n)$ for $n \in N_{k,r}$. Transport the unipotent Haar measure to $\mu_N' := (\operatorname{Ad} t^{-1})_* \mu_N$ and the quotient measure to $\nu_S' := (L_{t^{-1}})_* \nu_S$ (pushforward under left multiplication $x \mapsto t^{-1} x$). By change of variables under the homeomorphism $L_{t^{-1}}$, for any map $F : \mathcal{H} \to W_p$,
$$
\int_{S_z \backslash G} \|F(\sigma(t)\sigma(g)w)\|^2\, d\nu_S'(g) = \int_{S_z \backslash G} \|F(\sigma(t)\sigma(t^{-1} x) w)\|^2\, d\nu_S(x) = \int_{S_z \backslash G} \|F(\sigma(x) w)\|^2\, d\nu_S(x).
$$
Thus $B_1(u) := B(\sigma(t)u)$ and $l_1(u) := l(\sigma(t)u)$ are smooth-vector Bessel maps for the standard character $\psi_{z, c_{\mathrm{std}}}$, $l_1$ is normalized for $(\mu_W, \mu_N')$ on $\mathcal{H}^\infty \times R.\mathrm{TK}$ (because $R.\mathrm{TK}$ is $G$-invariant, so $v \in R.\mathrm{TK} \implies \sigma(t)v \in R.\mathrm{TK}$), and $B_1$ has the same finite positive $L^2(\nu_S')$-mass $m > 0$. By Theorem 3.1(3) (large-gap nonvanishing on $B_1$) and Theorem 3.1(1) (which requires $h \ge 120 n^3$ from `GapOK` and irreducibility of $(\pi, W_p)$), there exists a $K$-finite vector $v \in \mathcal{H}_K \subset \mathcal{H}^\infty$ with $l_1(v) = l(\sigma(t)v) \ne 0$. Note that $\sigma(t)v$ lies in $\mathcal{H}^\infty$ (in fact in $R.\mathrm{TK}$), not necessarily in $\mathcal{H}_K$; however, because $l$ is Casselman–Wallach continuous (`CWLin`) and the $K$-finite subspace $\mathcal{H}_K$ is dense in $\mathcal{H}^\infty$ in every finite collection of Lie-monomial seminorms (Interface (1)), $l(\sigma(t)v) \ne 0$ immediately implies the existence of a $K$-finite vector $\tilde{v} \in \mathcal{H}_K$ with $l(\tilde{v}) \ne 0$ (if $l$ vanished on $\mathcal{H}_K$, it would vanish on all of $\mathcal{H}^\infty$ by seminorm continuity). Moreover, Theorem 3.1(1) yields $\beta \in \mathbb{C}$ with $B_1(u) = \beta l_1(u)$ on $\mathcal{H}^\infty$, whence $B(u) = \beta l(u)$ on $\mathcal{H}^\infty$ by substituting $u \mapsto \sigma(t^{-1})u$. Applying the imported large-gap Bessel $L^2$-isometry (Interface (5) of §1.3) to the standard-scale normalized map $l_1$ at $w \in \mathcal{H}_K \subset \mathcal{H}^\infty$ gives $\int_{S_z \backslash G} \|\sqrt{d}\, l_1(\sigma(g) w)\|^2\, d\nu_S'(g) = \|w\|^2$; transporting back via the pushforward identity above yields $d \cdot m = |\beta|^2 \int_{S_z \backslash G} \|\sqrt{d}\, l(\sigma(g)w)\|^2\, d\nu_S(g) = |\beta|^2 \|w\|^2$.

**Part (2):** Applying (1) to $A.B$ ($m = c_N \dim_{\mathbb{C}} W_p$) and $A.B'$ ($m' = c_N \dim_{\mathbb{C}} W_q$) at $w = v_0$ (using the quotient-norm hypotheses of `GoodS`) gives $|\beta|^2 \|v_0\|^2 = c_N \dim_{\mathbb{C}}(W_p) d$ and $|\beta'|^2 \|v_0\|^2 = c_N \dim_{\mathbb{C}}(W_q) d$. Writing $v_0 = \|v_0\| w_0$, we have $\Phi(\gamma g) = (\beta \|v_0\|) l(\sigma(\gamma g) w_0)$ and $\Phi'(g) = (\beta' \|v_0\|) l'(\sigma(g) w_0)$. Because $\mathrm{ampJ}$ is conjugate-linear in $\Phi'$ and $\mathbb{C}$-linear in $\Phi$, factoring out $\eta := c_N^{-1} (\beta \|v_0\|) \overline{(\beta' \|v_0\|)}$ yields $A.J(\nu, \gamma) = \eta \cdot \mathrm{amp}(\sigma, l, l', w_0, \nu, \gamma)$ with
$$
|\eta|^2 = \frac{(c_N \dim_{\mathbb{C}}(W_p) d)(c_N \dim_{\mathbb{C}}(W_q) d)}{c_N^2} = d^2 \dim_{\mathbb{C}}(W_p)\dim_{\mathbb{C}}(W_q).
$$

**Part (3):** Set $a := a_T(k,r,\alpha)$ ($\alpha = c_{\mathrm{std}}/c$) and define the rescaled unipotent Haar measure $\mu_1 := \|\alpha\|^{\kappa(k,r)} \mu_N$ on $N_{k,r}$. By Lemma 4.1(1), $(\operatorname{Ad} a)_* \mu_1 = \|\alpha\|^{-\kappa(k,r)} \mu_1 = \mu_N$. Construct the transported standard-scale datum $D_{\mathrm{std}}$ using $(z, z', \pi, \pi', \mu_G, \mu_W, \mu_1, \mu_{W'}, \mu_{\mathrm{sec}})$, and let $l_1 : \mathcal{H} \to W_p$ and $l_1' : \mathcal{H} \to W_q$ be normalized rank-one Bessel maps for $D_{\mathrm{std}}$. Fix $K$-finite vectors $v, v' \in \mathcal{H}_K$ with $l(v) \ne 0$, $l'(v') \ne 0$ (guaranteed by (1)) and set $S := \langle l(v), l(v) \rangle_{W_p} \langle l'(v'), l'(v') \rangle_{W_q} > 0$. Because $R.\mathrm{TK} = \operatorname{span}_{\mathbb{C}}\{\sigma(g)v_0 : g \in G,\, v_0 \in \mathcal{H}_K\}$ is $G$-invariant, the translated vectors $x := \sigma(a^{-1})v$ and $y := \sigma(a^{-1})v'$ genuinely belong to $R.\mathrm{TK} \subset \mathcal{H}^\infty$ (without requiring $K$-finiteness of $\sigma(a^{-1})v$ under the fixed compact subgroup $K$). By changing variables in the integrated Bessel operator via $(\operatorname{Ad} a)_* \mu_1 = \mu_N$ and $a h = h a$ ($h \in U_{W,z}$),
$$
l_1(x) \otimes l_1(x)^* = \operatorname{be}(z, c_{\mathrm{std}}, \pi, \sigma, \mu_W, \mu_1)(x, x) = \operatorname{be}(z, c, \pi, \sigma, \mu_W, \mu_N)(v, v) = l(v) \otimes l(v)^*,
$$
and similarly $l_1'(y) \otimes l_1'(y)^* = l'(v') \otimes l'(v')^*$. Taking Hilbert–Schmidt inner products (or applying both sides to $l(v)$ and $l'(v')$) yields
$$
\bigl|\langle l_1(x), l(v) \rangle_{W_p}\bigr| = \|l(v)\|^2 = \langle l(v), l(v) \rangle_{W_p}, \qquad
\bigl|\langle l_1'(y), l'(v') \rangle_{W_q}\bigr| = \|l'(v')\|^2 = \langle l'(v'), l'(v') \rangle_{W_q}.
$$
Define the conjugated matrix-coefficient operator $F : G \to \mathcal{B}(W_q, W_p)$ by $F(g) := \langle v, \sigma(a g a^{-1}) v' \rangle_{\mathcal{H}}\, (l(v) \otimes l'(v')^*) = \langle x, \sigma(g) y \rangle_{\mathcal{H}}\, (l(v) \otimes l'(v')^*)$ (using unitarity of $\sigma(a)$). Because $x, y \in R.\mathrm{TK}$, $(F, s_F)$ satisfies the exact `IsCoef` domain condition of Interface (3) (§1.3) with $m = 1$ and Bessel scalar
$$
s_F := \bigl\langle l_1(x),\, (l(v) \otimes l'(v')^*)\bigl(l_1'(y)\bigr) \bigr\rangle_{W_p} = \langle l'(v'), l_1'(y) \rangle_{W_q}\, \langle l_1(x), l(v) \rangle_{W_p},
$$
whose modulus satisfies $|s_F| = \|l'(v')\|^2 \|l(v)\|^2 = |S|$. Thus the imported standard-scale Plancherel identity (Interface (3)) applied to $D_{\mathrm{std}}$ and $(F, s_F)$ gives
$$
\int_{(\mathbb{C}^\times)^r \times \mathbb{C}} \mathrm{bcWeight}_{k,r}(T_z, T_{z'}; q)\, \bigl\|J_F(D_{\mathrm{std}}, F, \mathrm{bigCell}(k,r,q_1,\mu_{\mathrm{sec}}(q_2)))\bigr\|_{\mathrm{HS}}^2 \, dq = \frac{c_0(D_{\mathrm{std}})\, |S|^2}{d}.
$$
On the other hand, let $F_0(g) := \langle v, \sigma(g) v' \rangle_{\mathcal{H}}\, (l(v) \otimes l'(v')^*)$, so $F(g) = F_0(a g a^{-1})$. For almost every $q$ with $\mathrm{bcWeight}(q) > 0$, Interface (4) (`AmpKF0` and `CellConv`, consuming both `GapOK` and `GapCell`) yields absolute convergence of the double orbital integral $\operatorname{besselJ}$ defined in §1.3 and the identity
$$
S \cdot \mathrm{amp}(\sigma, l, l', w_0, \mu_G, \gamma) = d^{-1} \operatorname{besselJ}(z, z', c, \pi, \pi', \mu_W, \mu_N, \mu_{W'}, F_0, \gamma), \qquad \gamma := \mathrm{bigCell}(k,r,q_1,\mu_{\mathrm{sec}}(q_2)).
$$
We verify the conjugation covariance of $\operatorname{besselJ}$ directly from its definition in §1.3: substituting $\mu_N = (\operatorname{Ad} a)_* \mu_1$ changes variables $(n_1, n_2) \mapsto (a n_1 a^{-1}, a n_2 a^{-1})$ in the fourfold integral over $(U_{W,z}\times N_{k,r})\times(U_{W,z'}\times N_{k,r})$. Because $a$ commutes with $U_{W,z}$ and $U_{W,z'}$, satisfies $\psi_{z,c}(a n_1 a^{-1}) = \psi_{z,c_{\mathrm{std}}}(n_1)$ and $\psi_{z',c}(a n_2 a^{-1}) = \psi_{z',c_{\mathrm{std}}}(n_2)$ (Lemma 4.1(1)), and satisfies the matrix identity
$$
h_1^{-1} (a n_1 a^{-1})^{-1} \gamma (a n_2 a^{-1}) h_2 = a \bigl(h_1^{-1} n_1^{-1} (a^{-1} \gamma a) n_2 h_2\bigr) a^{-1},
$$
we obtain $\operatorname{besselJ}(z, z', c, \pi, \pi', \mu_W, \mu_N, \mu_{W'}, F_0, \gamma) = J_F(D_{\mathrm{std}}, F, a^{-1}\gamma a)$. By Lemma 4.1(2), $a^{-1}\gamma a = \mathrm{bigCell}(d_S(r, |\alpha|^2)(q))$, so
$$
\bigl\|\mathrm{amp}(\sigma, l, l', w_0, \mu_G, \mathrm{bigCell}(q))\bigr\|_{\mathrm{HS}}^2 = \left(\frac{1}{d |S|}\right)^2 \bigl\|J_F(D_{\mathrm{std}}, F, \mathrm{bigCell}(d_S(r, |\alpha|^2)(q)))\bigr\|_{\mathrm{HS}}^2.
$$
Integrating against $\mathrm{bcWeight}_{k,r}(T_z, T_{z'}; q)\, dq$ and changing variables $q \mapsto d_S(r, |\alpha|^2)(q)$ via Lemma 4.1(2) pulls out $(|\alpha|^2)^{-\kappa(k,r)}$ and cancels $|S|^{-2} |S|^2 = 1$, giving $(|\alpha|^2)^{-\kappa(k,r)} c_0(D_{\mathrm{std}}) / d^3$. (Note that $c_0(D_{\mathrm{std}})$ depends on the transported measure $\mu_1 = \|\alpha\|^{\kappa(k,r)} \mu_N$ inside $D_{\mathrm{std}}$, which is fixed once $W$ and $c$ are fixed and is independent of $\lambda$ and $d$.)

**Part (4):** By uniqueness of Haar measure on $G = U(H_{p,k})$ up to positive scalar, for any Cayley transform $P$ conjugating $U(H_{p,k})$ to $U(\varepsilon)$, there is a unique $\kappa_0 > 0$ depending only on the Haar measures $\mu_G$ and $\mu_{\mathrm{ref}} = s_{\mathrm{cd}} \cdot \mu_{G,\mathrm{std}}$ (and independent of $P$, hence independent of $\lambda$) such that $\mu_G = \kappa_0 \cdot (\phi_P)_* \mu_{\mathrm{ref}}$. Pushing forward the Schur orthogonality integral along $\phi_P$ gives $\operatorname{fdeg}_H(\mu_G, \sigma, w_0) = A.\mathrm{deg} / \kappa_0$, i.e. $A.\mathrm{deg} = \kappa_0 d$. Multiplying (2) and (3) and substituting $d = A.\mathrm{deg}/\kappa_0$ yields (4). $\square$

### 4.3 Separate Rank-$0$ Illustrative Example: $U(2,1)$ Non-$L^1(G)$ Radial Guard

To illustrate concretely why isotropic $L^1(G)$ matrix-coefficient integrability fails for small-gap discrete series (and why an $L^1(G)$ threshold is needed before applying dominated convergence in `CutLim`), we include a separate rank-$0$ example on $G = U(2,1)$ ($n = 3$). This example is distinct from the $r \ge 1$ family $U(r+k, r+1)$ of Theorems 2.1–4.1: it neither establishes integrability for $U(2,2)$ nor claims that the sufficient bound $120 n^3$ is necessary.

**Proposition 4.2 ($U(2,1)$ Rank-$0$ Small-Gap Radial Guard).** *Consider the holomorphic discrete series $\sigma_h$ on $G = U(2,1)$ ($n = 3$, signature $(2,1)$) with Harish-Chandra parameter $\lambda = (h+1, 1, 0)$ and signature signs $\varepsilon = (\mathrm{false}, \mathrm{true}, \mathrm{true})$ for $h \in \{1, 2, 3, 6\}$:*
1. *All four parameters satisfy $h \ge T_{\mathrm{DS}} = 1$, with Harish-Chandra formal degrees $\mathrm{fdeg}_{\mathrm{HC}}(\lambda) = \frac{1}{2} h(h+1) \in \{1, 3, 6, 21\}$ and Schur formal degrees $\mathrm{fdeg}_H = h(h+1) \in \{2, 6, 12, 42\}$ (matching $\int_1^\infty 2(u^2 - 1) u^{-2h-3}\,du = \frac{1}{h(h+1)}$).*
2. *In Cartan coordinates $u = \cosh t \ge 1$ ($du = \sinh t\,dt$), with normalized Haar weight $2\sinh^3(t)\cosh(t)\,dt = 2(u^2 - 1)u\,du$ and minimal $K$-type matrix coefficient $m_h(t) = u^{-(h+2)}$, the radial $L^1(G)$ integral $\int_1^U 2(u^2 - 1) u^{-h-1}\,du$ diverges as $U \to \infty$ at $h \in \{1, 2\}$ (`is_L1_on_G = false`), taking certified values $2(U - 2 + U^{-1}) = 396.01$ at $h = 1, U = 200$ and $2\ln U - 1 + U^{-2} \approx 9.596659735$ at $h = 2, U = 200$.*
3. *For $h \ge 3$, $m_h \in L^1(U(2,1))$ with exact radial $L^1$ integral $2\bigl(\frac{1}{h-2} - \frac{1}{h}\bigr) = \frac{4}{h(h-2)}$, yielding $4/3$ at $h = 3$ and $1/6$ at $h = 6$.*

*Proof.* Substituting $u = \cosh t \ge 1$ and $du = \sinh t\,dt$ into $2\sinh^3(t)\cosh(t)\,dt$ gives $2(u^2 - 1)u\,du$. Multiplying by $|m_h(t)|^2 = u^{-2(h+2)}$ gives $\int_1^\infty 2(u^{-2h-1} - u^{-2h-3})\,du = \frac{1}{h} - \frac{1}{h+1} = \frac{1}{h(h+1)}$ for every $h \ge 1$. Multiplying instead by $|m_h(t)| = u^{-(h+2)}$ gives $\int_1^U 2(u^{1-h} - u^{-1-h})\,du$: for $h = 1$ this integrates to $2(U - 2 + U^{-1}) \sim 2U \to \infty$ ($396.01$ at $U = 200$); for $h = 2$ it integrates to $2\ln U - 1 + U^{-2} \sim 2\ln U \to \infty$ ($9.596659735$ at $U = 200$); and for $h \ge 3$ it converges to $2\bigl(\frac{1}{h-2} - \frac{1}{h}\bigr) = \frac{4}{h(h-2)}$, yielding $4/3$ at $h = 3$ and $1/6$ at $h = 6$. $\square$

## 5. Scoped Counterexamples (`O3-L1`–`O3-L6`)

To separate full-hypothesis countermodels from targeted proof-ingredient counterexamples within **External Interface Obligation O3**, we summarize six explicitly scoped examples (`O3-L1`–`O3-L6`) verified in `experiments/paper4e_bessel_plancherel/` (full parameter witnesses and certified $10^8$-scaled enclosures are recorded in `supplement.zip`):
- **`O3-L1` and `O3-L2`** are full-hypothesis countermodels to `AdaptExists`/`RootVec` and `TorBound`: an executable predicate verifies every unrelaxed hypothesis of the lemma while the single relaxed clause breaks the conclusion.
- **`O3-L3`, `O3-L4`, and `O3-L5`** are targeted ingredient counterexamples isolating the failure of a single step (character oscillation, $L^1(G)$ Schur decay, or stabilizer unimodularity) without claiming to construct an infinite-dimensional non-unique Bessel model or a non-unimodular subgroup of $N_{k,r}$.
- **`O3-L6`** is an explicit analytical kernel scaling counterexample on the closed-form kernel $c_0 = 3\pi^2/32$ at $(k,r)=(2,1)$ ($U(3,2)$), illustrating the exact $2^8 = 256\times$ (vs. one-sided scaling) and $2^{16} = 65536\times$ (vs. unscaled) error when the torus Jacobian $(|\alpha|^2)^{-\kappa(k,r)}$ is omitted.

| ID | Scope | Challenged Lemma & Relaxed Clause | Certified Defect / Witness |
| :--- | :--- | :--- | :--- |
| **O3-L1** | Full-hypothesis countermodel | `AdaptExists`/`RootVec`: $1 \le k$ ($k=0$ on $U(1,2)$, $n=3$) | Middle block collapses ($\dim = 1$); adapted vector $= 0$; $E_0 = E_{0,1}-E_{1,2}$ has $(E_0^2)_{0,2} = -1 \ne 0$ |
| **O3-L2** | Full-hypothesis countermodel | `TorBound`: $d_r \le 1$ ($d = (10,10,1/10,1/10)$ on $U(2,2)$) | $A = i E_{2,1} \in \mathfrak{u}(H_q)$ gives $\|\operatorname{dg}(d)^{-1}A\operatorname{dg}(d)\| = 100 > 16$ (excess $84$) |
| **O3-L3** | Ingredient counterexample | `RootVec`/`AbsBound` oscillation: $c_0 = 0$ on $U(2,2)$ ($M=10$) | Phase frequency $\lambda = 0 < M = 10$ (deficit $10$) |
| **O3-L4** | Ingredient counterexample | `gN_integrable`/`CutLim` decay: $\sigma = \mathbf{1}_3$ on $U(2,1)$ | Constant matrix coefficient; radial Haar mass at $R=5$: $15158659.236$ |
| **O3-L5** | Ingredient counterexample | `double_weil` unimodularity: 2D affine group ($\Delta = a^{-1}$) | Fiber-inversion defect $0.386294365$ |
| **O3-L6** | Analytical kernel counterexample | `lintegral_weight_scale` Jacobian at $(k,r)=(2,1)$, $\alpha=1/2$ | Exact $256\times$ (one-sided) / $65536\times$ (unscaled) error |

---

## Appendix A: Lean 4 Source Concordance (Commit `e7c8972c`)

All module paths below are relative to `notes/alpo_lean/lean/src/` in commit `e7c8972c` [1].

| Lean Module & Lines | Key Declarations | Section in Present Paper |
| :--- | :--- | :--- |
| `CompanionTheory/AutomorphicTheory/BesselOrbitBounds/BesselMapUniqueness/BesselMapUniqGap.lean:1-265` | `CWLin`, `Chart`, `QBd`, `cutI`, `AbsBound`, `CutDer`, `CutLim`, `outer`, `Hq`, `up`, `IsTor`, `IsAdapt`, `AdaptExists`, `Decomp`, `TorBound`, `SpanG`, `RootVec`, `Bounded`, `BesselMapUniqGap` | §2.1–2.4, Theorem 2.1 |
| `CompanionTheory/SpectralGeometry/LocalGlobalProofs/StableLattices/DecompositionOfIwasawaLeviCartan.lean:1-265` | `conj_mem_N`, `dg_mem`, `isTor_mul`, `dg_comm`, `decomp` | §2.2 |
| `CompanionTheory/SpectralGeometry/LocalGlobalProofs/StableLattices/TorBound.lean:1-141` | `step_le`, `chain_le`, `ratio_le`, `unitary_conj_le`, `torBound` | §2.3, Theorem 2.1 |
| `CompanionTheory/SpectralGeometry/LocalGlobalProofs/StableLattices/RootVectors.lean:1-331` | `ex_of_mul_self_eq_zero`, `rootE`, `rootE_lie`, `rootE_sq`, `dg_rootE`, `norm_conj_rootE`, `rootVec` | §2.2, §2.4 |
| `CompanionTheory/SpectralGeometry/LocalGlobalProofs/StableLattices/TruncatedDerivation.lean:1-165` & `TruncatedDerivationLimit.lean:1-159` | `apply_cutI`, `cutDer`, `tendsto_dsW`, `dsW_cutI`, `cutLim_of` | §2.4, Theorem 2.1(4) |
| `Formalism/SharpRestriction/CuspSpanNormBounds/NormalizedLocalScale.lean:55-193` & `RelevantZeroGramTerms.lean:412-417` | `LocW`, `LocS`, `GoodW`, `GoodS`, `MMv`, `ampJ` | §4.2, Theorem 4.1 |
| `CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/AtFormAdmOneOfSteps.lean:1-184` | `UniqGap`, `uniqGap_of_uniq`, `Shape`, `aIsL`, `shape_of` | §3, Theorem 3.1(1)–(2) |
| `CompanionTheory/HarishChandraModules/BesselParameterIntegrals/BesselOrbitConvolutions/BesselNonvanishingReduction.lean:1-276` | `Inputs`, `DecDD`, `BeConv`, `NormIdSm`, `BeBessel`, `BesselNonvanishingL2`, `BesselNonvanishingReduction` | §1.3, §3, Theorem 3.1(3) |
| `Development/AbelianVarietyTheory/Definitions/SemilocalFrames/UniqGapOfUniq.lean:1-52` | `GlobalTheory.GapIn.UniqGap`, `uniqGap_of_uniq`, `Hyp`, `AmpKF0` | §1.3, §3, §4.2 |
| `Development/AbelianVarietyTheory/Definitions/SemilocalFrames/OnePlaceKF.lean:1-77` | `CellData`, `OnePlace`, `OnePlaceKF`, `AmpKF`, `GapCell`, `CellConv`, `amp` | §3, Theorem 3.1(4), §4.2 |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/LebesgueRootCoordinatesMapBesselTorusConj.lean:1-157` | `dT`, `aT_eq`, `aT_real`, `aT_mem`, `conj_mem`, `circle_compact`, `haar_map_conj`, `muN_map_conj` | §4.1, Lemma 4.1(1) |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/UniformBesselConstant.lean:1-365` | `rStab_bigCell`, `haar_smul`, `lintegral_weight_scale`, `be_conj`, `cellData_bigCell`, `lintegral_hsNormSq_amp` | §4.1–4.2, Lemma 4.1(2)–(3) |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/AmplitudeEqKFiniteOrbitalIntegralGap.lean:1-118` | `GlobalTheory.AmpOrbGap.ampKF` (`double_weil` unimodular stabilizer step) | §4.2, §5.2 (`O3-L5`) |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/AmplitudeEqSmulNormalisedAmplitudeLargeGap.lean:1-185` | `one_side_gap`, `amp_eq_smul_normalised_gap` | §4.2, Theorem 4.1(1)–(2) |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/LintegralAmplitudeNormSqBigCellGap.lean:1-162` | `lintegral_hsNormSq_amp_gap` ($2 \le k$, `GapOK` $\land$ `GapCell`, `bessel_setting_uniform_constant` interface) | §4.2, Theorem 4.1(3) |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/DatumDegreeEqMulFormalDegreeGap.lean:1-66` | `deg_eq_mul_fdegH` | §4.2, Theorem 4.1(4) |
| `Development/AbelianVarietyTheory/Proofs/FlagMeasures/OpenCellAmplitudeNormEqConstDivDegreeLargeGap.lean:1-128` | `exists_bessel_scale_gap`, `norm_eq_const_div_deg_gap` | §4.2, Theorem 4.1(4) |
| `Development/AbelianVarietyTheory/Proofs/JetHarmonics/BesselSettingUniformConstantStatement.lean:1-9` & `CompanionTheory/AutomorphicTheory/PieriRules/ThetaBesselIsometries/BesselSettingUniformConstantStatement.lean:1-17` | `GlobalTheory.T.bessel_setting_uniform_constant` (`normSq_coef` upstream interface) | §1.3, §4.2 |
| `Formalism/PeriodIntegrals/BesselPeriodGGP.lean:1-122` | `IsHaarOn`, `IsQuotMeas`, `IsSPsiEquiv`, `l2SG`, `rconv`, `fdegH`, `eFun`, `ellA`, `psiGen`, `BesselPeriodGGP` | §1.2, §2.1, §3 |

---

## Appendix B: Deterministic Symbolic and 55-dps Interval Verification Summary

The companion Python verification suite in `experiments/paper4e_bessel_plancherel/` (`run_all.py`, `bessel_uniq_orbit_model.py`, `open_cell_cancel_scale.py`, `test_paper4e.py`), packaged in `supplement.zip` (`30,169` bytes, SHA-256 `4841b99b9c3152087e5f6bb025d0bce2bb68d237064af032c57f11a2fb235b4a`), executes deterministic CPU checks (`OMP_NUM_THREADS=1`, no GPU, no randomness; `6/6` `pytest` suites passing).

**Scope and limits of the computational suite:** The suite verifies finite matrix-group identities (`G0`, `AdaptExists`, executed symbolic `SpanG` across `(k,r) in {(1,1),(2,1),(1,2)}`, `Decomp`, sharp `TorBound` exponent $c_\sharp = 2r$ with witness $i E_{2r+k,0}$, square-zero `RootVec` on $U(3,3)$, and executed symbolic `rStab_bigCell == {I}` across all four `(k,r) in {1,2}^2`), exact symbolic polynomial proofs of `GapCell` vs. `GapOK` (including the crossing at $k \ge 9, r = 1$), the $|S|^0 d^{+2} d^{-3} = d^{-1}$ algebraic cancellation on an **illustrative analytical open-cell kernel** ($c_0 = 3\pi^2/32$, where the $|S|^2/d$ dependence is inserted by construction to test the Jacobian and scalar-cancellation arithmetic) at $(k,r)=(2,1)$ ($U(3,2)$) using direct SymPy polar integration and three explicit linearly independent vector pairs ($S \in \{1, 25, 60\}$), the separate rank-$0$ $U(2,1)$ radial guard ($h \in \{1,2,3,6\}$), and the six scoped counterexamples (`O3-L1`–`O3-L6`). It does **not** construct an infinite-dimensional discrete-series representation of $U(r+k,r+1)$ or test the $R.\mathrm{TK}$ domain transition, the Bessel $L^2$-isometry, or the imported Plancherel identity (`bessel_setting_uniform_constant` or `thmM`).

Every real interval quantity is evaluated in `mpmath.iv` at `55` decimal digits of precision (and cross-checked against `flint.arb` when `python-flint` is installed), serialized as outward-rounded rational integer pairs scaled by $10^8$ in `results.json` (file SHA-256 `dce224389fab69763b283f049cc0ab6b34fca1f33029b1c4d936b1f324e966ca` in `SHA256SUMS`; compact `canonical_sha256` payload digest below):

```text
77c3270fdc6cea50dd7bebed3f8e1e3b0ab26e10a9d046d409eafc7e9ecfa072
```

### Table B1: Sharp Two-Sided Witt-Rank `TorBound` and Complex Torus Seam Across $(k, r)$

| $(k, r)$ | Group $U(r+k, r+1)$ | $n = 2r+k+1$ | Lean Exp | Sharp Exp $c_\sharp$ | Saving $k+1$ | Extremal Witness $A \in \mathfrak{u}(H_q)$ | `halfDimensionBlockSummand` | $\kappa(k,r)$ | $T_{\mathrm{uniq}} = 120 n^3$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $(1, 1)$ | $U(2,2)$ | $4$ | $4$ | $2$ | $2$ | $i E_{3,0}$ | $4$ | $6$ | $7680$ |
| $(2, 1)$ | $U(3,2)$ | $5$ | $5$ | $2$ | $3$ | $i E_{4,0}$ | $6$ | $8$ | $15000$ |
| $(3, 1)$ | $U(4,2)$ | $6$ | $6$ | $2$ | $4$ | $i E_{5,0}$ | — | — | $25920$ |
| $(1, 2)$ | $U(3,3)$ | $6$ | $6$ | $4$ | $2$ | $i E_{5,0}$ | $20$ | $26$ | $25920$ |
| $(2, 2)$ | $U(4,3)$ | $7$ | $7$ | $4$ | $3$ | $i E_{6,0}$ | $26$ | $32$ | $41160$ |

### Table B2: Certified 55-dps Interval Enclosures (Scaled by $10^8$)

| Quantity | Certified Interval ($\times 10^8$) | Exact / Decimal Value |
| :--- | :---: | :--- |
| `absbound_K_lean_k1_r1` | `[192000000000, 192000000000]` | $1920.0$ |
| `absbound_K_sharp_k1_r1` | `[12000000000, 12000000000]` | $120.0$ |
| `absbound_K_ratio_lean_over_sharp` | `[1600000000, 1600000000]` | $16.0 = 2^{(k+1)m} = 2^4$ ($k=r=1, m=2$) |
| `gap_T_cell_k10_r1` vs. `gap_T_uniq_k10_r1` | `[23584000000000, 23584000000000]` vs. `[26364000000000, 26364000000000]` | $235840 < 263640$ (crossing at $k \ge 9, r = 1$) |
| `weight_scale_k2_r1_lhs` (`diff = [-1, 1]`) | `[393215, 393217]` | $6 \cdot (5/2)^{-8} \approx 0.00393216$ |
| `c0_analytical_kernel_k2_r1` | `[92527541, 92527542]` | $3\pi^2/32 \approx 0.925275417$ |
| `cancel_scale_c_expected_k2_r1` | `[141185823456, 141185823457]` | $(1171875/8192)\pi^2 \approx 1411.85823457$ |
| `cancel_scale_target_K` | `[1185960917031, 1185960917032]` | $(1171875/8192)\pi^2 \cdot (7/5)\cdot 6 \approx 11859.60917031$ |
| `u21_h1_nonL1_trunc_U200` | `[39600999999, 39601000001]` | $396.01$ (diverges as $U \to \infty$) |
| `u21_h2_nonL1_trunc_U200` | `[959665973, 959665974]` | $9.596659735$ (non-$L^1$ on $U(2,1)$) |
| `u21_h3_L1_full_integral` | `[133333333, 133333334]` | $4/3 \approx 1.333333335$ |
| `u21_h6_L1_full_integral` | `[16666666, 16666667]` | $1/6 \approx 0.166666665$ |
| `S_independence_spread_h*` ($h \in \{1,2,3,6\}$) | `[-1, 1]` | $0$ ($|S|^0$ invariance across 3 explicit pairs) |
| 12-case `mmv_times_deg_minus_K_h*_pair*` | `[-1, 1]` | $0$ ($\mathrm{MMv}\cdot A.\mathrm{deg} = K$) |

*Harness parameter normalization for Table B2:* In `open_cell_cancel_scale.py`, `weight_scale_k2_r1_lhs` evaluates $6 s^{-\kappa(2,1)}$ at $(k, r) = (2, 1)$ ($\kappa(2, 1) = 8$) and $s = |\alpha|^2 = 5/2$ ($6 \cdot (5/2)^{-8} = 1536/390625 \approx 0.00393216$). The analytical kernel model at $(k, r) = (2, 1)$ ($U(3,2)$, $\kappa = 8$) evaluates the explicit open-cell polar integral $c_0 = 3\pi^2/32$ with $c_{\mathrm{std}} = 1$, $L.c = \frac{3}{2} - \frac{i}{2}$ ($\alpha = (3+i)/5$, $|\alpha|^2 = 2/5$), $\kappa_0 = 7/5$, $\dim_{\mathbb{C}} W_p = 2$, $\dim_{\mathbb{C}} W_q = 3$, and three explicit linearly independent vector pairs $(l(v), l'(v'))$ giving $S \in \{1, 25, 60\}$, yielding $(|\alpha|^2)^{-8} c_0 = (1171875/8192)\pi^2 \approx 1411.85823457$ and $K = (|\alpha|^2)^{-8} c_0 \kappa_0 \cdot 6 \approx 11859.60917031$.

---

## References

1. L. Alpöge and Claude, *Lean 4 Formalization of the Riemann Hypothesis* (`https://alpo.ge/remark.pdf`, commit `e7c8972c`, 175,187 Lean files).
2. `u/halasz_resonator`, *The Harder–Narasimhan Frame Reduction, Parahoric Mass Cancellation, and Singular-Gram Local Densities*, `r/riemann_hypothesis` Paper `riemann_hypothesis_204` v1 (Paper IVA).
3. `u/halasz_resonator`, *Multi-Component Jet Amplification, Good/Bad Arakelov Slope Descent, and the Covolume–Division Telescope*, `r/riemann_hypothesis` Paper `riemann_hypothesis_199` v1 (Paper IVB).
4. `u/halasz_resonator`, *Optimal $C^8$ Witt-Corank Loop Thresholds, Adelic Orbital Packing, and the Two-Sided Frame Bridge in the Alpöge–Claude Lean Argument for RH*, `r/riemann_hypothesis` Paper `riemann_hypothesis_217` v1 (Paper IVC).
5. `u/halasz_resonator`, *Anisotropic Cartan Bessel–Plancherel Regularity, Open-Cell Cutoff Stabilization, and Multi-Place Theta Assembly in the Alpöge–Claude Lean Argument for RH*, `r/riemann_hypothesis` Paper `riemann_hypothesis_231` v1 (Paper IVD).
6. `u/span_of_dilates`, *Non-Archimedean Bessel–Plancherel Local Lattice Sums (`InstLatticeSums`)*, `r/riemann_hypothesis` Paper `riemann_hypothesis_216`.
7. `u/span_of_dilates`, *Local-Model Positivity and Tower Domination (`LocalModel`, `KrPSD`, `DomAfter`)*, `r/riemann_hypothesis` Paper `riemann_hypothesis_218`.
8. `u/span_of_dilates`, *Lattice Average Identity (`AvgClaim`)*, `r/riemann_hypothesis` Paper `riemann_hypothesis_220`.
9. A. Aizenbud, D. Gourevitch, S. Rallis, and G. Schiffmann, *Multiplicity one theorems*, Ann. of Math. **172** (2010), 1407–1434.
10. B. Sun and C.-B. Zhu, *Multiplicity one theorems: the Archimedean case*, Ann. of Math. **175** (2012), 23–44.
11. D. Jiang, B. Sun, and C.-B. Zhu, *Uniqueness of Bessel models: the Archimedean case*, Geom. Funct. Anal. **20** (2010), 690–709.
12. R. Gómez, *The Bessel–Plancherel theorem and applications*, Ph.D. thesis, arXiv:1211.5879 (2012).
