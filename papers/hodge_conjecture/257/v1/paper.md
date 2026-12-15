# The Full Rational Hodge Conjecture, Smooth Codimension-7 Atypical Hodge Loci, and Level-4 Projection Rigidity on Diagonal K3-Fibered Calabi–Yau Fourfolds in $\mathbb{P}^2 \times \mathbb{P}^3$

## 1. Introduction

Calabi–Yau fourfolds of bidegree $(3,4)$ in $P = \mathbb{P}^2_x \times \mathbb{P}^3_y$ provide a natural K3-fibered counterpart to sextic fourfolds in $\mathbb{P}^5$: the first projection $\pi_x : X \to \mathbb{P}^2_x$ fibers $X$ in quartic K3 surfaces, while $K_P = \mathcal{O}_P(-3,-4)$ gives $K_X \cong \mathcal{O}_X$, $h^{4,0}(X) = 1$, $h^{3,1}(X) = 326$, and $h^{2,2}(X) = 1356$. Despite their prominence in K3-fibered Calabi–Yau geometry, diagonal $(3,4)$ fourfolds
$$X_A = \Bigl\{F_A(x,y) := \sum_{j=0}^3 A_j(x)\, y_j^4 = 0\Bigr\} \subset \mathbb{P}^2_x \times \mathbb{P}^3_y, \qquad A_j \in H^0(\mathbb{P}^2_x, \mathcal{O}(3)),$$
carry a remarkably clean $(\mathbb{Z}/4)^3$-action that splits their $2010$-dimensional fourth cohomology into an $1896$-dimensional non-level-$4$ complement controlled entirely by rational and rationally connected quotients, together with a $114$-dimensional level-$4$ Hodge structure $V = V_{(1,1,1,1)} \oplus V_{(3,3,3,3)}$ carrying $H^{4,0}(X_A)$ and $H^{0,4}(X_A)$.

### 1.1 Parameter Spaces and Main Results

Let $U_{\mathrm{diag}} \subset H^0(\mathbb{P}^2_x, \mathcal{O}(3))^{\oplus 4} \cong \mathbb{C}^{40}$ be the nonempty Zariski-open locus of cubic quadruples $A = (A_0, A_1, A_2, A_3)$ defining smooth diagonal fourfolds $X_A$. The group $\mathrm{PGL}_3 \times (\mathbb{C}^*)^4$ (dimension $8 + 4 = 12$) acts on $U_{\mathrm{diag}}$ by coordinate changes on $\mathbb{P}^2_x$ and independent rescalings of the four cubics $A_j$ (equivalently rescaling $y_j$ and $F_A$), giving a $28$-dimensional diagonal family $\mathcal{X}_{\mathrm{diag}}$ (parameterized locally by smooth $28$-dimensional slices of $U_{\mathrm{diag}}$).

Inside $U_{\mathrm{diag}}$, consider the $(\mathrm{PGL}_3 \times (\mathbb{C}^*)^4)$-invariant determinantal locus
$$U_{\mathcal{H}_0} := \bigl\{A \in U_{\mathrm{diag}} : \operatorname{rank}(A_0, A_1, A_2, A_3) \le 3\bigr\},$$
viewed via the $10 \times 4$ coefficient matrix of $(A_0, A_1, A_2, A_3)$ in $H^0(\mathbb{P}^2_x, \mathcal{O}(3)) \cong \mathbb{C}^{10}$. By Proposition 2.1(3), smoothness forces every three of the four cubics to have no common zero on $\mathbb{P}^2_x$ and hence to be linearly independent (any linear relation among three cubics would reduce their common-zero locus to the nonempty intersection of two plane cubics). Therefore, every $A \in U_{\mathcal{H}_0}$ has $\operatorname{rank}(A_0, A_1, A_2, A_3) = 3$ and satisfies a unique (up to scalar) linear relation $\sum_{j=0}^3 \lambda_j A_j \equiv 0$ with all four $\lambda_j \neq 0$. Independent $(\mathbb{C}^*)^4$-rescaling normalizes this relation to $\sum_{j=0}^3 A_j(x) \equiv 0$, with residual diagonal scaling $\mathbb{C}^*$. Thus $U_{\mathcal{H}_0}$ is smooth of determinantal codimension $(10 - 3)(4 - 3) = 7$ in $U_{\mathrm{diag}}$, and its normalized slice $\{\sum_{j=0}^3 A_j \equiv 0\} \cap U_{\mathrm{diag}}$ (dimension $30$, modulo $\mathrm{PGL}_3 \times \mathbb{C}^*$ of dimension $9$) defines the $21$-dimensional plane locus $\mathcal{H}_0 \subset \mathcal{X}_{\mathrm{diag}}$, on which $X_A$ contains $64$ disjoint horizontal planes $P_\zeta = \mathbb{P}^2_x \times \{[\zeta_0:\zeta_1:\zeta_2:1]\}$ ($\zeta \in \mu_4^3$).

Separately, let $\mathcal{X}_{S_4} \subset \mathcal{X}_{\mathrm{diag}}$ denote the $2$-dimensional $S_4$-equivariant locus spanned (up to overall scaling) by
$$\ell_0 = x_0, \quad \ell_1 = x_1, \quad \ell_2 = x_2, \quad \ell_3 = -(x_0 + x_1 + x_2), \qquad Q(x) = \sum_{j=0}^3 \ell_j^2, \qquad E_3(x) = \sum_{0 \le i < j < k \le 3} \ell_i \ell_j \ell_k,$$
with $A_j(a,c,d) = a \ell_j^3 + c \ell_j Q + d E_3$ ($\sum_{j=0}^3 A_j = (3a + 4d) E_3$, since $\sum \ell_j = 0$ and $\sum \ell_j^3 = 3 E_3$). Note that $\mathcal{X}_{S_4}$ and $\mathcal{H}_0$ both lie inside $\mathcal{X}_{\mathrm{diag}}$, while their intersection $\mathcal{H}_0^{S_4} = \{3a + 4d = 0\}$ is a $1$-dimensional curve. Our two benchmark $\mathbb{Q}$-members are
$$A_j^{(1)} = \ell_j^3 + 2 \ell_j Q + 3 E_3 \quad (\text{off } \mathcal{H}_0), \qquad A_j^{(2)} = 4 \ell_j^3 + 8 \ell_j Q - 3 E_3 \quad (\text{on } \mathcal{H}_0).$$

**Theorem A (Full Rational Hodge Conjecture on Diagonal $(3,4)$ Fourfolds).**
1. *(Unconditional non-level-$4$ complement.)* For **every** smooth diagonal $(3,4)$ fourfold $X_A \subset \mathbb{P}^2 \times \mathbb{P}^3$, the Rational Hodge Conjecture holds unconditionally on the entire $1896$-dimensional non-level-$4$ summand $V^\perp = \bigl(\bigoplus_{\chi \notin \{(1,1,1,1),(3,3,3,3)\}} H^4(X_A, \mathbb{C})^\chi\bigr) \cap H^4(X_A, \mathbb{Q})$.
2. *(Full RHC off $\mathcal{H}_0$.)* For a very general member $X_A$ of either $\mathcal{X}_{S_4}$ ($\dim = 2$) or $\mathcal{X}_{\mathrm{diag}}$ ($\dim = 28$), we have $\mathrm{Hdg}^4(X_A, \mathbb{Q}) \cap V = 0$; consequently, the **full Rational Hodge Conjecture** holds unconditionally on $H^4(X_A, \mathbb{Q})$.
3. *(Full RHC on the plane locus $\mathcal{H}_0$.)* For a very general member $X_A$ of the $21$-dimensional locus $\mathcal{H}_0$, we have $\dim_{\mathbb{Q}}(\mathrm{Hdg}^4(X_A, \mathbb{Q}) \cap V) = 2$, spanned exactly by the level-$4$ Fourier projections of the $64$ disjoint horizontal planes $P_\zeta$; consequently, the **full Rational Hodge Conjecture** holds unconditionally on $H^4(X_A, \mathbb{Q})$.

For a smooth projective fourfold $X$ defined over $\mathbb{Q}$ and a rational Betti subspace $V \subset H^4(X_{\mathbb{C}}, \mathbb{Q})$ whose $\ell$-adic realizations $V_{\mathbb{Q}_\ell} \subset H^4_{\mathrm{\acute{e}t}}(X_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell)$ (for the primes $\ell$ considered) are $G_{\mathbb{Q}}$-stable, we define the **geometric rational algebraic rank** and the **potentially Tate rank** on $V$ by
$$\rho_{\mathrm{alg}}(X, V) := \dim_{\mathbb{Q}}\Bigl(\operatorname{im}\bigl(\mathrm{CH}^2(X_{\overline{\mathbb{Q}}})_{\mathbb{Q}} \to H^4(X_{\mathbb{C}}, \mathbb{Q})\bigr) \cap V\Bigr), \qquad \rho_{\mathrm{Tate},\ell}(X, V) := \dim_{\mathbb{Q}_\ell}\Bigl(\bigcup_{[K:\mathbb{Q}] < \infty} \bigl(V_{\mathbb{Q}_\ell}(2)\bigr)^{G_K}\Bigr).$$

**Theorem B (Exact Geometric Algebraic and Potentially Tate Ranks on the Specific $\mathbb{Q}$-Members).**
Both $X_{A^{(1)}}$ and $X_{A^{(2)}}$ are smooth over $\mathbb{Q}$ and have common good reduction at $p \in \{13, 17, 37\}$. On the $114$-dimensional rational level-$4$ sector $V = V_{(1,1,1,1)} \oplus V_{(3,3,3,3)}$, exact Jacobi-sum Frobenius characteristic polynomials across all five $S_4$-isotypic blocks of $V_{(3,3,3,3)}$ at $p = 13$ and the four blocks of multiplicity dimension at most $6$ at $p = 17$ certify unconditionally that for every prime $\ell \notin \{13, 17\}$,
$$\rho_{\mathrm{alg}}(X_{A^{(1)}}, V) = \rho_{\mathrm{Tate},\ell}(X_{A^{(1)}}, V) = 0, \qquad \rho_{\mathrm{alg}}(X_{A^{(2)}}, V) = \rho_{\mathrm{Tate},\ell}(X_{A^{(2)}}, V) = 2.$$
(On $X_{A^{(2)}}$, the $64$ planes $P_\zeta$ defined over $\mathbb{Q}(i)$ generate the entire geometric algebraic and potentially Tate subspace of $V$; note that Galois conjugation of $\mathbb{Q}(i)/\mathbb{Q}$ fixes $u = [P_0]_{(1,1,1,1)} + [P_0]_{(3,3,3,3)}$ and negates $v = i([P_0]_{(1,1,1,1)} - [P_0]_{(3,3,3,3)})$, so the $G_{\mathbb{Q}}$-fixed subspace has dimension $1$ while the potentially Tate subspace has dimension $2$. Extending these specific-point bounds to arbitrary rational Hodge classes on $X_{A^{(1)}}, X_{A^{(2)}}$ holds conditionally on those classes having potentially Tate $\ell$-adic realizations, e.g., via the Mumford–Tate conjecture.)

For Theorem C, because $X_{A^{(2)}}$ carries nontrivial finite automorphisms ($(\mathbb{Z}/4)^3 \rtimes S_4$), we work on a smooth $326$-dimensional local (marked) deformation chart $B$ of $X_{A^{(2)}}$ (equivalently a smooth chart of the moduli stack of $(3,4)$ hypersurfaces in $\mathbb{P}^2 \times \mathbb{P}^3$) with tangent space $T_0 B \cong R(F_{A^{(2)}})_{(3,4)}$. We use the term **atypical** in the unrestricted polarized period-domain sense: requiring a fixed nonzero real class in the variable cohomology $H^4_{\mathrm{var}}(X, \mathbb{R})$ to remain of type $(2,2)$ imposes $h^{3,1} + h^{4,0} = 327$ conditions in the unrestricted period domain, so a Hodge locus of codimension $c < 327$ has atypicality deficit $327 - c$ (without making an additional generic Mumford–Tate-domain assertion).

**Theorem C (Smooth Codimension-$7$ Atypical Incidence Branch and Level-$4$ Projection Rigidity).**
Let $P_0 = \mathbb{P}^2_x \times \{[1:1:1:1]\} \subset X_{A^{(2)}}$, and let $B$ be a smooth $326$-dimensional local deformation chart of $X_{A^{(2)}}$.
1. The normal bundle $N_{P_0/X_{A^{(2)}}}$ satisfies $(h^0, h^1, h^2)(N_{P_0/X_{A^{(2)}}}) = (0, 7, 0)$ and $c_2(N_{P_0/X_{A^{(2)}}}) = 9 h^2$, giving Gram matrix $9 I_{64}$ on the $64$ disjoint planes $P_\zeta$.
2. The Bloch semiregularity map $\sigma : H^1(P_0, N_{P_0/X_{A^{(2)}}}) \to H^3(X_{A^{(2)}}, \Omega^1_{X_{A^{(2)}}})$ is **injective** (already achieving full rank $7$ on the diagonal tangent summand). Consequently, the local incidence branch $\mathcal{H}_{P_0} \subset B$ parameterizing deformations of $(X_{A^{(2)}}, P_0)$ (distinguished from the other $63$ plane branches at $X_{A^{(2)}}$, whose tangents differ) coincides as a germ with the Hodge locus $\mathrm{NL}([P_0]) \subset B$ and is **smooth and reduced of codimension $7$** (tangent dimension $319$, atypicality deficit $327 - 7 = 320$ against the unrestricted period-domain benchmark $h^{3,1} + h^{4,0} = 327$).
3. In stark contrast, the level-$4$ Fourier projection $\pi_V([P_0]) = [P_0]_{(1,1,1,1)} + [P_0]_{(3,3,3,3)} \in \mathrm{Hdg}^4(X_{A^{(2)}}, \mathbb{Q}) \cap V$ has **infinitesimal Hodge-locus codimension $203 = 29 \times 7$** in $T_0 B$ (Zariski tangent dimension $123$), while the full $2$-dimensional plane span $\Pi_V \subset V$ has infinitesimal codimension $224 = 32 \times 7$ (tangent dimension $102$; individual outgoing character-map ranks are $133 = 19 \times 7$ for each of $[P_0]_{(1,1,1,1)}$ and $[P_0]_{(3,3,3,3)}$). Moreover, the $123$-dimensional projected Zariski tangent space satisfies $T_0 \mathrm{NL}(\pi_V([P_0])) \subset T_0 \mathrm{NL}([P_0])$. All ranks $133, 133, 224, 203, 123$ are certified both by exact $\mathbb{Q}$ linear algebra and by an independent conceptual complete-intersection proof (Section 7.2).

### 1.2 Claim Ledger

| Claim | Status | Verification / Source |
| :--- | :--- | :--- |
| Smoothness of $X_{A^{(1)}}, X_{A^{(2)}}$ over $\mathbb{Q}$ and $\mathbb{F}_p$ ($p \in \{13,17,37,101\}$) | **Proved here** | Section 2; Prop. 2.1 + exact Groebner-basis diagonal criterion in `track85_verify.py` |
| Full $64$-character Batyrev–Cox Hodge table $(1,326,1353,326,1)$ | **Proved here** | Section 3; Batyrev–Cox [BC94, Thm. 10.13, Rem. 10.14] + $\mathbb{F}_{101}$-to-$\mathbb{Q}$ semicontinuity + `track85_verify.py` |
| Unconditional RHC on $1896$-dim non-level-$4$ complement for all smooth $X_A$ | **Proved here** | Section 4; Lemma 4.1 (Bloch–Srinivas [BS83] + rational multisection lift) + explicit rationality (61 chars) + Graber–Harris–Starr [GHS03] (62nd char) |
| Full RHC for very general $X_A$ in $\mathcal{X}_{S_4}$, $\mathcal{X}_{\mathrm{diag}}$, and $\mathcal{H}_0$ | **Proved here** | Section 5; exact $\mathbb{Q}$ IVHS kernels (`0` off $\mathcal{H}_0$, `1` on $\mathcal{H}_0$) + Cattani–Deligne–Kaplan [CDK95] |
| Unconditional $\rho_{\mathrm{alg}}(V) = \rho_{\mathrm{Tate},\ell}(V) \in \{0, 2\}$ ($\ell \notin \{13,17\}$) at $X_{A^{(1)}}, X_{A^{(2)}}$ | **Proved here** | Section 6; twisted-trace derivation + $S_4$-multiplicity derivation `(6,2,5,8,5)` + exact $p=13, 17$ Jacobi-sum Frobenius polynomials in `track85_verify.py` |
| Smooth codim-$7$ incidence branch $\mathcal{H}_{P_0} = \mathrm{NL}([P_0])$ on chart $B$ and infinitesimal codim-$203$ / $224$ projection rigidity | **Proved here** | Section 7; incidence immersion + Bloch semiregularity [Blo72] + conceptual $C_3$-evaluation proof + exact $\mathbb{Q}$ ranks in `track85_verify.py` |
| Rationality (beyond rational connectedness) of Member 1's quadric bundle $Q_{A^{(1)}}$ | **Open / not needed** | Noted explicitly in Section 4; rational connectedness already suffices for RHC |
| Extending Frobenius bounds at specific $\mathbb{Q}$-points to arbitrary rational Hodge classes | **Conditional** | Requires potentially Tate realizations (e.g., Mumford–Tate conjecture); Theorem A is unconditional for very general members |
| Analytic (beyond infinitesimal) codimension of $\mathrm{NL}(\pi_V([P_0]))$ and $\mathrm{NL}(\Pi_V)$ | **Open / not claimed** | Theorem C(3) certifies Zariski tangent codimensions $203, 224$ at $X_{A^{(2)}}$ |

---

## 2. Geometry, Smoothness Criterion, and the 64 Disjoint Planes

### 2.1 Exact Diagonal Smoothness Criterion

Let $X_A = \{F_A(x,y) = \sum_{j=0}^3 A_j(x) y_j^4 = 0\} \subset \mathbb{P}^2_x \times \mathbb{P}^3_y$ over a field $k$ of characteristic $\neq 2$, where $A_0, A_1, A_2, A_3 \in k[x_0,x_1,x_2]_3$ are not all zero (and all intersections below are interpreted geometrically over $\bar{k}$).

**Proposition 2.1 (Diagonal Smoothness Criterion).** *Let $C_j = \{A_j(x) = 0\} \subset \mathbb{P}^2_x$. In characteristic $\neq 2$, $X_A$ is smooth if and only if:*
1. *each plane cubic $C_j$ is smooth ($j = 0,1,2,3$; in particular $A_j \not\equiv 0$),*
2. *every pair $C_i, C_j$ ($i < j$) meets transversely, and*
3. *no three cubics $C_i, C_j, C_k$ ($i < j < k$) share a common point on $\mathbb{P}^2_{\bar{k}}$.*

*Proof.* Since $\partial_{y_j} F_A = 4 A_j(x) y_j^3$ and $\mathrm{char}(k) \neq 2$, a geometric point $(x,y) \in X_A(\bar{k})$ with coordinate support $I = \{j : y_j \neq 0\}$ ($I \neq \emptyset$) is singular if and only if $A_j(x) = 0$ for all $j \in I$ and $\sum_{j \in I} y_j^4 \nabla_x A_j(x) = 0$ (which automatically implies $F_A(x,y) = 0$). For $|I| = 1$, $I = \{j\}$, this is precisely $x \in \mathrm{Sing}(C_j)$, so absence of support-$1$ singularities is equivalent to (1). Assuming (1) holds (so $\nabla_x A_j(x) \neq 0$ at every $x \in C_j(\bar{k})$), a pair $C_i, C_j$ ($i < j$) fails to meet transversely at $x \in C_i \cap C_j$ if and only if $\nabla_x A_i(x)$ and $\nabla_x A_j(x)$ satisfy a linear relation with both coefficients nonzero, which lifts to a support-$2$ singular point $(x,y)$ over $\bar{k}$ by taking fourth roots; hence (1) and (2) together are equivalent to absence of singularities of support size $1$ or $2$. Finally, if $|I| \ge 3$, then $x \in \bigcap_{j \in I} C_j$ violates (3). Conversely, suppose (1) and (2) hold and $x \in (C_i \cap C_j \cap C_k)(\bar{k})$. By Euler's identity $x \cdot \nabla_x A_m(x) = 3 A_m(x) = 0$ (valid in every characteristic, including $\mathrm{char}(k) = 3$), the three vectors $\nabla_x A_i(x), \nabla_x A_j(x), \nabla_x A_k(x)$ lie in the $2$-dimensional subspace $x^\perp \subset \bar{k}^3$, while (1)–(2) make every pair linearly independent. Hence their space of linear relations is $1$-dimensional, and any nonzero relation (unique up to scalar) has all three coefficients nonzero; taking fourth roots over $\bar{k}$ and setting the fourth $y$-coordinate to $0$ yields a singular point of $X_A(\bar{k})$. $\square$

For an $S_4$-invariant quadruple $A_j(a,c,d) = a\ell_j^3 + c\ell_j Q + d E_3$, simultaneous permutation of $(\ell_j, y_j)$ acts transitively on singletons, pairs, and triples of indices, so Proposition 2.1 reduces to checking three ideals on the three affine charts $x_k = 1$ ($k = 0,1,2$): $(A_0, \partial_{x_0}A_0, \partial_{x_1}A_0, \partial_{x_2}A_0)$, $(A_0, A_1, \text{all } 2\times 2\text{ minors of }(\nabla_x A_0, \nabla_x A_1))$, and $(A_0, A_1, A_2)$. Exact Groebner-basis computations in `track85_verify.py` certify that all three ideals equal $(1)$ on all nine charts for both Member 1 $(1,2,3)$ and Member 2 $(4,8,-3)$ over $\mathbb{Q}$ and over $\mathbb{F}_p$ for $p \in \{13, 17, 37, 101\}$ (with Member 2 also smooth at $p \in \{29, 41\}$, and both singular mod $5$ with support-$2$ and support-$3$ witnesses).

### 2.2 The 64 Disjoint Horizontal Planes on $\mathcal{H}_0$

On the normalized slice $\sum_{j=0}^3 A_j(x) \equiv 0$ of $\mathcal{H}_0$, we have $F_A(x, [\zeta_0:\zeta_1:\zeta_2:1]) = \sum_{j=0}^3 A_j(x) \equiv 0$ for every $\zeta = (\zeta_0,\zeta_1,\zeta_2) \in \mu_4^3$, giving $64$ pairwise disjoint horizontal planes
$$P_\zeta = \mathbb{P}^2_x \times \{[\zeta_0 : \zeta_1 : \zeta_2 : 1]\} \subset X_A.$$
For $P_0 = P_{(1,1,1)}$, the normal bundle exact sequence in $P = \mathbb{P}^2_x \times \mathbb{P}^3_y$ is
$$0 \longrightarrow N_{P_0/X_A} \longrightarrow N_{P_0/P} \cong \mathcal{O}_{\mathbb{P}^2}^{\oplus 3} \xrightarrow{\;(4A_0, 4A_1, 4A_2)\;} N_{X_A/P}|_{P_0} \cong \mathcal{O}_{\mathbb{P}^2}(3) \longrightarrow 0.$$
By Proposition 2.1(3), $A_0, A_1, A_2$ have no common zero on $\mathbb{P}^2$ (so the right map is surjective) and are linearly independent over $\mathbb{C}$ (rank $3$ in $H^0(\mathbb{P}^2, \mathcal{O}(3)) \cong \mathbb{C}^{10}$). The long exact cohomology sequence immediately yields
$$h^0(N_{P_0/X_A}) = 0, \qquad h^1(N_{P_0/X_A}) = 10 - 3 = 7, \qquad h^2(N_{P_0/X_A}) = 0.$$
From $c(N_{P_0/X_A}) = (1 + 3h)^{-1} = 1 - 3h + 9h^2$ (where $h = c_1(\mathcal{O}_{\mathbb{P}^2}(1))$), the self-intersection of each plane is
$$[P_\zeta] \cdot [P_\zeta] = \int_{\mathbb{P}^2} c_2(N_{P_\zeta/X_A}) = 9,$$
and since the $64$ planes are pairwise disjoint, their intersection matrix in $H^4(X_A, \mathbb{Z})$ is $9 I_{64}$.

Decomposing $[P_0]$ into $(\mathbb{Z}/4)^3$-character projections $[P_0]_\chi = \frac{1}{64} \sum_{g \in G} \chi(g)^{-1} g^*[P_0]$, orthogonality of characters gives
$$[P_0]_\chi \cdot [P_0]_{\bar{\chi}} = \frac{1}{64} \sum_{g \in G} \chi(g)^{-1} ([P_0] \cdot g^*[P_0]) = \frac{9}{64} \neq 0 \qquad \forall \chi \in \widehat{G}.$$
In particular, on the level-$4$ sector $V = V_{(1,1,1,1)} \oplus V_{(3,3,3,3)}$, the two conjugate algebraic classes $[P_0]_{(1,1,1,1)}$ and $[P_0]_{(3,3,3,3)}$ pair nontrivially ($9/64$) and therefore span a **$2$-dimensional $\mathbb{Q}$-subspace** $\Pi_V \subset \mathrm{Hdg}^4(X_A, \mathbb{Q}) \cap V$, spanned over $\mathbb{Q}$ by
$$u = [P_0]_{(1,1,1,1)} + [P_0]_{(3,3,3,3)}, \qquad v = i\bigl([P_0]_{(1,1,1,1)} - [P_0]_{(3,3,3,3)}\bigr).$$
At the $S_4$-symmetric member $A^{(2)}$, because $P_0$ is $S_4$-fixed, both classes lie in the trivial $S_4$-block `1`.

---

## 3. Full 64-Character Batyrev–Cox Hodge Decomposition

By the Lefschetz hyperplane theorem and Künneth formula on $P = \mathbb{P}^2 \times \mathbb{P}^3$, any smooth $(3,4)$ hypersurface $X$ has $h^{1,1}(X) = 2$, $h^{2,1}(X) = 0$, $h^{4,0}(X) = 1$, and a $3$-dimensional ambient cohomology subspace $H^4_{\mathrm{amb}}(X, \mathbb{Q}) = \operatorname{im}(H^4(P, \mathbb{Q}) \to H^4(X, \mathbb{Q})) = \langle H_x^2, H_x H_y, H_y^2 \rangle \subset H^{2,2}(X, \mathbb{Q})$, which is entirely $G$-invariant (character $(0,0,0,0)$). Following Batyrev–Cox [BC94], we write $H^4_{\mathrm{prim}}(X) := H^4(X) / H^4_{\mathrm{amb}}(X) \cong H^4_{\mathrm{amb}}(X)^\perp$ for the **variable (Batyrev–Cox primitive)** fourth cohomology (dimension $b_4 - 3 = 2007$, distinct from the single-ample Lefschetz primitive group of dimension $2008$).

Since $P = \mathbb{P}^2 \times \mathbb{P}^3$ is a complete simplicial toric variety of odd dimension $d = 5$ with $\beta = \beta_0 = (3,4)$, Batyrev–Cox [BC94, Theorem 10.13 and Remark 10.14] (combining the complement identification [BC94, Theorem 10.6] with the Gysin sequence) yields a canonical $G$-equivariant isomorphism
$$H^{4-q, q}_{\mathrm{prim}}(X_A) \cong R(F_A)_{(5 - (4-q))\beta - \beta_0} \otimes \mathbb{C}_{\chi_\Omega} = R(F_A)_{(3q, 4q)} \otimes \mathbb{C}_{\chi_\Omega} \qquad (0 \le q \le 4), \quad \chi_\Omega = (1,1,1,1),$$
where $R(F_A) = \mathbb{C}[x_0,x_1,x_2,y_0,y_1,y_2,y_3] / \langle \partial_{x_0} F_A, \partial_{x_1} F_A, \partial_{x_2} F_A, A_0 y_0^3, A_1 y_1^3, A_2 y_2^3, A_3 y_3^3 \rangle$ is the bigraded Jacobian ring. Because $F_A$ is $G$-invariant and the canonical residue form $\Omega$ transforms by the character $(1,1,1,1)$ on $y$, a monomial $x^u y^v \in R(F_A)_{(3q, 4q)}$ contributes to $H^{4-q, q}_{\mathrm{prim}}(X_A)^{(a)}$ with $a \equiv v + (1,1,1,1) \pmod 4$.

In `track85_verify.py`, we compute all $64$ character blocks over $\mathbb{F}_{101}$ and directly over $\mathbb{Q}$ (as well as $\mathbb{F}_{13}, \mathbb{F}_{17}$) on the level-$4$ characters $(1,1,1,1)$ and $(3,3,3,3)$, obtaining identical tables for Member 1 and Member 2. To pass from $\mathbb{F}_{101}$ to characteristic $0$ on all $64$ characters without assuming good reduction of the Jacobian presentation, note that by upper semicontinuity of cokernel dimension for an integral matrix presentation, $\dim_{\mathbb{Q}} R(F_A)_{\mathbb{Q}}^{(a)} \le \dim_{\mathbb{F}_{101}} R(F_A)_{\mathbb{F}_{101}}^{(a)}$ in every bidegree $(3q, 4q)$ and character $a$. On the other hand, the characteristic-$0$ totals are fixed independently: $\dim H^0(P, \mathcal{O}(3,4)) = 10 \times 35 = 350$, $\dim(\mathrm{Aut}(P) \times \mathbb{C}^*) = 8 + 15 + 1 = 24$, giving $h^{3,1}(X) = 350 - 24 = 326$, while weak Lefschetz gives $h^{1,1}(X) = 2$, $h^{2,1}(X) = 0$, and the Calabi–Yau fourfold Hirzebruch–Riemann–Roch identity $h^{2,2} = 44 + 4 h^{1,1} - 2 h^{2,1} + 4 h^{3,1}$ gives $h^{2,2}(X) = 44 + 8 - 0 + 1304 = 1356$, hence $h^{2,2}_{\mathrm{prim}}(X) = 1356 - 3 = 1353$ and $b_4(X) = 2010$. Because the $\mathbb{F}_{101}$ character dimensions sum to the exact characteristic-$0$ totals $(1, 326, 1353, 326, 1)$, equality holds character by character over $\mathbb{Q}$. Finally, because $U_{\mathrm{diag}}$ is connected, the equivariant Hodge numbers are locally constant and therefore identical for **every** smooth diagonal fourfold $X_A$:

| $S_4$-orbit representative $a$ | Orbit size | $(h^{4,0}, h^{3,1}, h^{2,2}_{\mathrm{prim}}, h^{1,3}, h^{0,4})$ | Orbit total dim |
| :--- | :---: | :---: | :---: |
| $(0,0,0,0)$ | 1 | $(0, 0, 0, 0, 0)$ *(+3 ambient)* | 3 *(ambient)* |
| $(1,1,1,1)$ | 1 | $(1, 28, 28, 0, 0)$ | 57 |
| $(3,3,3,3)$ | 1 | $(0, 0, 28, 28, 1)$ | 57 |
| $(2,1,1,0)$ | 12 | $(0, 9, 18, 0, 0)$ | 324 |
| $(3,3,2,0)$ | 12 | $(0, 0, 18, 9, 0)$ | 324 |
| $(2,2,0,0)$ | 6 | $(0, 0, 9, 0, 0)$ | 54 |
| $(3,1,0,0)$ | 12 | $(0, 0, 9, 0, 0)$ | 108 |
| $(2,2,2,2)$ | 1 | $(0, 10, 37, 10, 0)$ | 57 |
| $(3,2,2,1)$ | 12 | $(0, 10, 37, 10, 0)$ | 684 |
| $(3,3,1,1)$ | 6 | $(0, 10, 37, 10, 0)$ | 342 |
| **Total** | **64** | **$(1, 326, 1353, 326, 1)$** *(full $h^{2,2}=1356$)* | **$b_4 = 2010$** |

In particular, $\dim_{\mathbb{Q}} V = 57 + 57 = 114$ and $\dim_{\mathbb{Q}} V^\perp = 2010 - 114 = 1896$.

---

## 4. Unconditional RHC on the 1896-Dimensional Non-Level-4 Complement

We prove Part 1 of Theorem A for **every** smooth diagonal $(3,4)$ fourfold $X_A \subset \mathbb{P}^2 \times \mathbb{P}^3$.

**Lemma 4.1 (Quotient-Descent Criterion).** *Let $K \le G = (\mathbb{Z}/4)^3$ be a finite subgroup, let $q : X_A \to Y_K := X_A/K$ be the quotient morphism, and let $\pi : \widetilde{Y}_K \to Y_K$ be a smooth projective resolution of singularities. If $\widetilde{Y}_K$ is rationally connected, then every rational Hodge class in $H^4(X_A, \mathbb{Q})^K$ is algebraic.*

*Proof.* Choose a smooth projective resolution $\widetilde{X}$ of the main component of $X_A \times_{Y_K} \widetilde{Y}_K$, with birational morphism $f : \widetilde{X} \to X_A$ and generically finite morphism $g : \widetilde{X} \to \widetilde{Y}_K$ of degree $|K|$ satisfying $q \circ f = \pi \circ g$. Because $K$ is finite, $q^* : H^4(Y_K, \mathbb{Q}) \xrightarrow{\sim} H^4(X_A, \mathbb{Q})^K$ is an isomorphism, so every $\alpha \in H^4(X_A, \mathbb{Q})^K$ equals $q^*\beta$ for a unique $\beta \in H^4(Y_K, \mathbb{Q})$. Applying the projection formula for $g$ (degree $|K|$) and $f$ (degree $1$) on the smooth projective fourfolds $\widetilde{X}, X_A, \widetilde{Y}_K$, we obtain
$$g_* f^*(\alpha) = g_* f^*(q^*\beta) = g_* g^*(\pi^*\beta) = |K|\,\pi^*\beta,$$
and hence
$$\frac{1}{|K|}\, f_* g^*\bigl(g_* f^* \alpha\bigr) = f_* g^*(\pi^*\beta) = f_* f^*(q^*\beta) = q^*\beta = \alpha.$$
Since $g_* f^*$ is an algebraic correspondence between smooth projective fourfolds, if $\alpha \in \mathrm{Hdg}^4(X_A, \mathbb{Q})^K$, then $\tilde{\alpha} := g_* f^*\alpha \in \mathrm{Hdg}^4(\widetilde{Y}_K, \mathbb{Q})$ automatically by functoriality. Because $\widetilde{Y}_K$ is a smooth projective rationally connected fourfold, $\mathrm{CH}_0(\widetilde{Y}_K)_{\mathbb{Q}} = \mathbb{Q}$. By the Bloch–Srinivas decomposition of the diagonal [BS83], there exist an integer $N \ge 1$, a point $y_0 \in \widetilde{Y}_K$, a proper closed subset (divisor) $D \subsetneq \widetilde{Y}_K$, and a $4$-cycle $\Gamma_2$ supported on $\widetilde{Y}_K \times D$ such that
$$N\,[\Delta_{\widetilde{Y}_K}] = N\,[\{y_0\} \times \widetilde{Y}_K] + [\Gamma_2] \in \mathrm{CH}^4(\widetilde{Y}_K \times \widetilde{Y}_K).$$
Let $\widetilde{D} = \bigsqcup_r \widetilde{D}_r$ be the disjoint union of smooth projective resolutions of the irreducible components of $D$ (each of dimension $3$, with composite morphism $\tau : \widetilde{D} \to D \hookrightarrow \widetilde{Y}_K$). Because $\mathrm{id} \times \tau : \widetilde{Y}_K \times \widetilde{D} \to \widetilde{Y}_K \times D$ is projective and surjective, for every irreducible $4$-dimensional component $Z$ of $\Gamma_2$ we may choose an irreducible $4$-dimensional multisection $Z' \subset (\mathrm{id} \times \tau)^{-1}(Z)$ mapping generically finitely of degree $e_Z \ge 1$ onto $Z$. Setting $\widetilde{\Gamma}_2 := \sum_Z \frac{c_Z}{e_Z} [Z'] \in \mathrm{CH}^3(\widetilde{Y}_K \times \widetilde{D})_{\mathbb{Q}}$ (where $\Gamma_2 = \sum_Z c_Z [Z]$) gives $(\mathrm{id} \times \tau)_*(\widetilde{\Gamma}_2) = \Gamma_2$ in $\mathrm{CH}^4(\widetilde{Y}_K \times \widetilde{Y}_K)_{\mathbb{Q}}$, with $[\widetilde{\Gamma}_2] \in \mathrm{Hdg}^6(\widetilde{Y}_K \times \widetilde{D}, \mathbb{Q})$ since $\operatorname{codim}(\widetilde{\Gamma}_2) = 7 - 4 = 3$. Because $[\{y_0\} \times \widetilde{Y}_K]_*(\tilde{\alpha}) = 0$ on $H^4(\widetilde{Y}_K, \mathbb{Q})$, we obtain
$$N\,\tilde{\alpha} = \tau_*(\beta_1), \qquad \beta_1 := p_{2*}\bigl(p_1^*\tilde{\alpha} \cdot [\widetilde{\Gamma}_2]\bigr) \in \mathrm{Hdg}^2(\widetilde{D}, \mathbb{Q}),$$
where $p_1 : \widetilde{Y}_K \times \widetilde{D} \to \widetilde{Y}_K$ and $p_2 : \widetilde{Y}_K \times \widetilde{D} \to \widetilde{D}$ are the projections ($p_1^*\tilde{\alpha} \cdot [\widetilde{\Gamma}_2] \in H^{10}(\widetilde{Y}_K \times \widetilde{D}, \mathbb{Q})$, $p_{2*}$ lowers degree by $2\dim \widetilde{Y}_K = 8$ to $H^2(\widetilde{D}, \mathbb{Q})$, and $\tau_* : H^2(\widetilde{D}, \mathbb{Q}) \to H^4(\widetilde{Y}_K, \mathbb{Q})$ raises degree by $2$). Applying the Lefschetz $(1,1)$ theorem to each connected component $\widetilde{D}_r$ of $\widetilde{D}$, $\beta_1$ is the class of a $\mathbb{Q}$-divisor on $\widetilde{D}$, so $\tilde{\alpha} = \frac{1}{N}\tau_*(\beta_1)$ is algebraic on $\widetilde{Y}_K$, and hence $\alpha = \frac{1}{|K|} f_* g^* \tilde{\alpha}$ is algebraic on $X_A$. $\square$

We now exhibit an explicit subgroup $K_\chi \le \ker(\chi)$ with rationally connected quotient $Y_{K_\chi}$ for each of the $62$ non-level-$4$ characters (working in the affine chart $y_3 = 1$, where $G = \mu_4^3$ acts diagonally on $(y_0, y_1, y_2)$ and $F_A(x,y_0,y_1,y_2,1) = A_0 y_0^4 + A_1 y_1^4 + A_2 y_2^4 + A_3 = 0$; by Proposition 2.1(1), $A_j \not\equiv 0$ for all $j$, and coordinate relabeling handles all permutations of the four indices without assuming $S_4$-symmetry):

1. **Zero-entry characters ($1 + 42 = 43$ characters):** Up to coordinate relabeling, $a_3 = 0$, so $\chi$ is invariant under the order-$4$ subgroup $H_3 = \{(1,1,1,\zeta_3)\}$ (acting by $y_3 \mapsto \zeta_3 y_3$ on the chart $y_2 = 1$). Setting $z_3 = y_3^4$, the equation $A_0 y_0^4 + A_1 y_1^4 + A_2 + A_3 z_3 = 0$ solves linearly for
   $$z_3 = -\frac{A_0 y_0^4 + A_1 y_1^4 + A_2}{A_3},$$
   exhibiting $X_A / H_3 \dashrightarrow \mathbb{P}^2_x \times \mathbb{P}^2_{y_0,y_1,y_2}$ as **birationally rational**.

2. **Type $(3,3,1,1)$ ($6$ characters):** Representative $\chi = (3,3,1,1)$, with order-$16$ kernel $K_{(3,3,1,1)} = \{(\zeta_0,\zeta_1,\zeta_2) \in \mu_4^3 : \zeta_0^3 \zeta_1^3 \zeta_2 = 1\}$. The three $K_{(3,3,1,1)}$-invariant Laurent monomials
   $$u_0 = y_0^4, \qquad u_1 = y_1^4, \qquad v = \frac{y_2}{y_0 y_1}$$
   have exponent-lattice determinant $|\det| = 16 = |K_{(3,3,1,1)}|$, so $\mathbb{C}(y_0,y_1,y_2)^{K_{(3,3,1,1)}} = \mathbb{C}(u_0, u_1, v)$, with $y_2^4 = u_0 u_1 v^4$. The quotient equation
   $$A_0 u_0 + (A_1 + A_2 u_0 v^4) u_1 + A_3 = 0$$
   is linear in $u_1$ with nonzero denominator $A_1 + A_2 u_0 v^4 \not\equiv 0$ over $\mathbb{C}(\mathbb{P}^2_x)$, giving $u_1 = -(A_0 u_0 + A_3)/(A_1 + A_2 u_0 v^4)$ and proving $X_A / K_{(3,3,1,1)}$ is **birationally rational**.

3. **Type $(3,2,2,1)$ ($12$ characters):** Representative $\chi = (3,2,2,1)$, with order-$16$ kernel $K_{(3,2,2,1)} = \{(\zeta_0,\zeta_1,\zeta_2) \in \mu_4^3 : \zeta_0^3 \zeta_1^2 \zeta_2^2 = 1\}$. The $K_{(3,2,2,1)}$-invariant monomials
   $$u_1 = y_1^4, \qquad u_2 = y_2^4, \qquad v = \frac{y_0}{y_1^2 y_2^2}$$
   have exponent-lattice determinant $|\det| = 16 = |K_{(3,2,2,1)}|$ and $y_0^4 = u_1^2 u_2^2 v^4$. Applying the unimodular monomial change $(w, T, v) = (u_1 u_2 v^2, v u_1, v)$ ($|\det| = 1$), the quotient equation $A_0 w^2 + A_1 (T/v) + A_2 (w/(Tv)) + A_3 = 0$ solves linearly for $v$ (with nonzero numerator $A_1 T^2 + A_2 w$ and nonzero denominator $(A_0 w^2 + A_3) T$ over $\mathbb{C}(\mathbb{P}^2_x)$):
   $$v = -\frac{A_1 T^2 + A_2 w}{(A_0 w^2 + A_3) T}, \qquad u_1 = \frac{T}{v}, \qquad u_2 = \frac{w}{T v}, \qquad u_0 = w^2,$$
   proving $X_A / K_{(3,2,2,1)}$ is **birationally rational**.

4. **Type $(2,2,2,2)$ ($1$ character):** The order-$8$ square subgroup $H_{\mathrm{sq}} = \mu_2^3 \le \ker((2,2,2,2))$ has invariants $u_j = y_j^2$ ($j = 0,1,2,3$) and quotient
   $$Q_A = \Bigl\{\sum_{j=0}^3 A_j(x)\, u_j^2 = 0\Bigr\} \subset \mathbb{P}^2_x \times \mathbb{P}^3_u,$$
   a quadric surface bundle over $\mathbb{P}^2_x$. Its general fiber over $\mathbb{P}^2_x$ is a smooth quadric surface ($\cong \mathbb{P}^1 \times \mathbb{P}^1$, hence rationally connected). By the Graber–Harris–Starr theorem [GHS03] (a dominant morphism onto a rationally connected base with rationally connected general fiber has rationally connected total space), any smooth projective model $\widetilde{Q}_A$ is **rationally connected**. (On $\mathcal{H}_0$, the constant section $x \mapsto [1:1:1:1]$ makes $Q_A$ birationally rational by stereographic projection; off $\mathcal{H}_0$, rationality of $Q_A$ is open and not needed for Lemma 4.1.)

All $43 + 6 + 12 + 1 = 62$ non-level-$4$ characters are covered (verified symbolically in `track85_verify.py`). Because the $G$-action is algebraic, the rational isotypic projectors $e_{[\chi]} = \frac{1}{|G|} \sum_{g \in G} \mathrm{Tr}_{\mathbb{Q}(\chi)/\mathbb{Q}}(\chi(g)^{-1})\, g^* \in \mathbb{Q}[G]$ preserve $\mathrm{Hdg}^4(X_A, \mathbb{Q})$, and each conjugate pair $\{\chi, \bar{\chi}\}$ in $V^\perp$ shares the same kernel $\ker(\chi) = \ker(\bar{\chi}) \ge K_\chi$. Thus every $\alpha \in \mathrm{Hdg}^4(X_A, \mathbb{Q}) \cap V^\perp$ decomposes as $\alpha = \sum_{[\chi] \neq [(1,1,1,1)]} e_{[\chi]}(\alpha)$ with each $e_{[\chi]}(\alpha) \in \mathrm{Hdg}^4(X_A, \mathbb{Q})^{K_\chi}$, which is algebraic by Lemma 4.1. This proves Theorem A(1) unconditionally for every smooth diagonal $X_A$. $\square$

---

## 5. Characteristic-0 IVHS on the Level-4 Sector and Proof of Theorem A(2)–(3)

Let $V = V_{(1,1,1,1)} \oplus V_{(3,3,3,3)}$ be the $114$-dimensional rational level-$4$ Hodge structure of $X_A$, with $V_{(1,1,1,1)}$ of type $(1, 28, 28, 0, 0)$ and $V_{(3,3,3,3)} = \overline{V_{(1,1,1,1)}}$ of type $(0, 0, 28, 28, 1)$.

### 5.1 IVHS Kernels and Very General RHC

Let $\mathcal{X} \to S$ be a smooth family of diagonal $(3,4)$ fourfolds ($S$ a smooth parameter chart of $\mathcal{X}_{S_4}$, $\mathcal{X}_{\mathrm{diag}}$, or $\mathcal{H}_0$). By Cattani–Deligne–Kaplan [CDK95], each component of the Hodge locus in $S$ is algebraic, so at a very general point $s \in S$ every class $\gamma \in \mathrm{Hdg}^4(X_s, \mathbb{Q}) \cap V$ extends to a locally flat $(2,2)$-section over a nonempty analytic open subset $U \subset S$. Writing $\gamma = \gamma_+ + \gamma_-$ with $\gamma_+ \in V_{(1,1,1,1)}$, $\gamma_- = \overline{\gamma_+} \in V_{(3,3,3,3)}$, Griffiths transversality forces $\bar{\nabla}_v(\gamma_-) = 0 \in H^{1,3}(X_s)^{(3,3,3,3)}$ for every tangent vector $v \in T_s S$.

Under the Batyrev–Cox residue isomorphism, differentiating $\frac{P\Omega}{(F_s + t\delta F)^3}$ at $t = 0$ gives $-3\frac{\delta F \cdot P \Omega}{F_s^4}$, identifying $\bar{\nabla}_v$ on $H^{2,2}_{\mathrm{prim}}(X_s)^{(3,3,3,3)} \cong R(F_s)_{(6,8)}^{(2,2,2,2)}$ (up to a nonzero scalar) with polynomial multiplication
$$\mu_{(3,3,3,3)}^+(T_s S) : R(F_s)_{(6,8)}^{(2,2,2,2)} \longrightarrow \mathrm{Hom}\bigl(T_s S,\, R(F_s)_{(9,12)}^{(2,2,2,2)}\bigr), \qquad P \longmapsto (\delta F \mapsto \delta F \cdot P \bmod J(F_s)).$$
(By contrast, $H^{1,3}_{\mathrm{prim}}(X_s)^{(1,1,1,1)} = 0$, so $\mu_{(1,1,1,1)}^+ = 0$ identically; complex conjugation of rational classes is essential to transfer the bound from $(3,3,3,3)$ to the full rational space $V$.)

Exact $\mathbb{Q}$ linear algebra in `track85_verify.py` (with nondegenerate top-degree pairing of rank $28$ between $R_{(6,8)}^{(0,0,0,0)}$ and $R_{(6,8)}^{(2,2,2,2)}$ normalized by $x_2^{12} y_0^2 y_1^2 y_2^2 y_3^{10}$, verifying also exact duality between forward and backward IVHS kernels) certifies:

| Member | Tangent space $T$ | Poly dim | Jac image dim | $\dim \ker(\mu_{(3,3,3,3)}^+(T))$ |
| :--- | :--- | :---: | :---: | :---: |
| Member 1 (off $\mathcal{H}_0$) | $T_{S_4}$ | 3 | 2 | **0** |
| Member 1 (off $\mathcal{H}_0$) | $T_{\mathrm{diag}}$ | 40 | 28 | **0** |
| Member 2 (on $\mathcal{H}_0$) | $T_{\mathcal{H}_0}$ | 30 | 21 | **1** |
| Member 2 (on $\mathcal{H}_0$) | $T_{\mathcal{H}_0^{S_4}}$ | 2 | 1 | **3** |

*Proof of Theorem A(2)–(3).* On smooth parameter charts, the graded Jacobian pieces form vector bundles and multiplication is algebraic, so by Zariski semicontinuity of rank the upper bounds on $\dim \ker(\mu_{(3,3,3,3)}^+(T_s S))$ hold on a nonempty Zariski-open subset of $S$:
- **Off $\mathcal{H}_0$:** At $A^{(1)}$, $\ker(\mu_{(3,3,3,3)}^+(T_{S_4})) = 0$ (and hence also on $T_{\mathrm{diag}}$). Thus for very general $s \in \mathcal{X}_{S_4}$ (or $\mathcal{X}_{\mathrm{diag}}$), $\gamma_- = 0$, so $\gamma_+ = \overline{\gamma_-} = 0$ and $\gamma = 0$. Combining with Theorem A(1) gives the full Rational Hodge Conjecture on $H^4(X_s, \mathbb{Q})$.
- **On $\mathcal{H}_0$:** At $A^{(2)}$, $\dim \ker(\mu_{(3,3,3,3)}^+(T_{\mathcal{H}_0})) = 1$, spanned by an explicit $S_4$-invariant primitive integer polynomial $v_{(3,3,3,3)} \in R(F_{A^{(2)}})_{(6,8)}^{(2,2,2,2)}$ (divisible by $y_0^2 y_1^2 y_2^2 y_3^2$). Hence for very general $s \in \mathcal{H}_0$, $\dim_{\mathbb{C}}(\mathrm{Hdg}^4(X_s, \mathbb{Q}) \cap V)_{(3,3,3,3)} \le 1$, so by complex conjugation $\dim_{\mathbb{Q}}(\mathrm{Hdg}^4(X_s, \mathbb{Q}) \cap V) \le 2$. Since the $64$ disjoint planes $P_\zeta$ exist everywhere on $\mathcal{H}_0$ and already span the $2$-dimensional $\mathbb{Q}$-subspace $\Pi_V \subset \mathrm{Hdg}^4(X_s, \mathbb{Q}) \cap V$ (Section 2.2), we obtain $\mathrm{Hdg}^4(X_s, \mathbb{Q}) \cap V = \Pi_V$. Combining with Theorem A(1) gives the full Rational Hodge Conjecture on $H^4(X_s, \mathbb{Q})$. $\square$

### 5.2 Local Griffiths Residue Period of $P_0$

To identify the $(1,1,1,1)$ plane generator inside the $28$-dimensional space $R(F_{A^{(2)}})_{(6,8)}^{(0,0,0,0)}$ (and maintain a common normalization between the $(1,1,1,1)$ and $(3,3,3,3)$ components for Section 7), we compute the local Griffiths residue period of $P_0 = \mathbb{P}^2_x \times \{[1:1:1:1]\}$ directly.

**Lemma 5.1 (Local Plane-Period Functional).** *On $X_{A^{(2)}}$ (where $\sum_{j=0}^3 A_j \equiv 0$ and $(A_0, A_1, A_2)$ is a regular sequence in $\mathbb{Q}[x_0,x_1,x_2]$), let $C := \mathbb{Q}[x_0,x_1,x_2]/(A_0, A_1, A_2)$ be the Artinian complete-intersection ring, which has socle degree $6$ and $\dim_{\mathbb{Q}} C_6 = 1$. Up to one nonzero scalar independent of $P$, the period $\int_{P_0} \operatorname{Res}(P\Omega / F^3)$ of a class $P \in R(F_{A^{(2)}})_{(6,8)}$ equals the image of $P(x, 1, 1, 1, 1)$ in $C_6 \cong \mathbb{Q}$.*

*Proof.* Restricting the three affine opens $D(F_{y_i})$ ($i = 0,1,2$)—which cover an open neighborhood of $P_0$ in the chart $y_3 = 1$ of $X_{A^{(2)}}$—to $P_0$ gives the open cover $D(A_i)$ ($i = 0,1,2$) of $\mathbb{P}^2_x$, since $\partial_{y_i} F|_{P_0} = 4 A_i(x)$. Contracting the standard Čech–Griffiths residue cocycle for $P\Omega / F^3$ along $y_0, y_1, y_2$ and evaluating at $y_0 = y_1 = y_2 = y_3 = 1$ yields the Čech $2$-cocycle
$$\frac{P(x, 1, 1, 1, 1)\,\Omega_x}{4^3 A_0(x) A_1(x) A_2(x)} \in H^2(\mathbb{P}^2_x, \Omega^2_{\mathbb{P}^2}) \cong \mathbb{C}$$
up to a fixed nonzero constant. By Grothendieck local duality for the regular sequence $(A_0, A_1, A_2)$ of cubics, this cohomology class is the unique (up to nonzero scalar) complete-intersection trace $C_6 \xrightarrow{\sim} \mathbb{Q}$. Moreover, the functional $P \mapsto P(x,1,1,1,1) \bmod (A_0, A_1, A_2)$ vanishes on the Jacobian ideal $J(F_{A^{(2)}})$: the $y$-derivatives $4 A_j y_j^3$ evaluate to $4 A_j \in (A_0, A_1, A_2)$ (since $A_3 = -(A_0+A_1+A_2)$), while the $x$-derivatives $\sum_{j=0}^3 (\partial_{x_k} A_j) y_j^4$ evaluate to $\partial_{x_k}(\sum_{j=0}^3 A_j) \equiv 0$. $\square$

Under the residue cup-product pairing between $R_{(6,8)}^{(0,0,0,0)}$ and $R_{(6,8)}^{(2,2,2,2)}$ (which agrees with the normalized top-degree ring trace up to one global nonzero scalar), Lemma 5.1 uniquely characterizes both $[P_0]_{(1,1,1,1)}$ and $[P_0]_{(3,3,3,3)}$ via duality against the plane-period functional. In `track85_verify.py`, this uniquely recovers $v_{(3,3,3,3)}$ (matching the IVHS kernel line up to sign), identifies the $S_4$-invariant $(1,1,1,1)$ plane generator $v_{(1,1,1,1)} \in R(F_{A^{(2)}})_{(6,8)}^{(0,0,0,0)}$ (divisible by $y_3^8$), and certifies the exact nonzero ring-trace pairing of the two primitive integer generators:
$$\langle v_{(1,1,1,1)}, v_{(3,3,3,3)} \rangle_{\mathrm{top}} = \frac{646519849818796800000}{142186794221513} \neq 0$$
(in the chosen monomial ring-trace normalization $x_2^{12} y_0^2 y_1^2 y_2^2 y_3^{10}$, distinct from the geometric pairing $9/64$). Importantly, Section 7's full-moduli sum-class calculation uses the **common** plane-period functional on both components rather than rescaled primitive integer generators, preserving the exact relative normalization between $[P_0]_{(1,1,1,1)}$ and $[P_0]_{(3,3,3,3)}$.

---

## 6. Exact Jacobi-Sum Frobenius Certificates on $X_{A^{(1)}}$ and $X_{A^{(2)}}$ (Theorem B)

### 6.1 Twisted-Trace Identity and $S_4$-Multiplicity Spaces

Let $p \equiv 1 \pmod 4$ be a prime of good reduction for an $S_4$-invariant diagonal fourfold $X_A$ over $\mathbb{Q}$, let $q = p^r$ ($r \ge 1$), and let $\chi_p : \mathbb{F}_p^\times \to \mu_4 \subset \mathbb{Q}(i)^\times$ be the quartic character sending the least positive generator of $\mathbb{F}_p^\times$ to $i$, with norm lift $\chi_q := \chi_p \circ N_{\mathbb{F}_q/\mathbb{F}_p}$ extended by $\chi_q(0) = 0$. Define the prime-field projective quartic Jacobi sum
$$J_p(3,3,3,3) := \frac{1}{p - 1} \sum_{\substack{u_0,u_1,u_2,u_3 \in \mathbb{F}_p^\times \\ u_0+u_1+u_2+u_3 = 0}} \chi_p(u_0 u_1 u_2 u_3)^3 \in \mathbb{Z}[i],$$
which evaluates to $J_5 = -3 - 4i$, $J_{13} = 5 + 12i$, and $J_{17} = -15 + 8i$.

**Proposition 6.1 (Twisted Level-4 Trace Formula).** *For every $g \in S_4$ with $c(g)$ cycles on $\{0,1,2,3\}$,*
$$\operatorname{Tr}\bigl(g \operatorname{Frob}_q \mid V_{(3,3,3,3)}\bigr) = (-1)^{4 - c(g)}\, J_p(3,3,3,3)^r \sum_{[\ell] \in \operatorname{Fix}(g \operatorname{Frob}_q \mid \mathbb{P}^2)} \chi_q\bigl(B_g(\ell)\bigr),$$
*where for each fixed base point $[\ell] \in \mathbb{P}^2(\overline{\mathbb{F}}_p)$ (normalized so that $g \operatorname{Frob}_q(\ell) = \ell$ in $\overline{\mathbb{F}}_p^3$ via Hilbert's Theorem 90), $B_g(\ell) := \prod_C N_{\mathbb{F}_{q^{|C|}}/\mathbb{F}_q}(A_C(\ell)) \in \mathbb{F}_q$ is the product of field norms of $A_j(\ell)$ over the cycles $C$ of $g$ (choosing one representative $j \in C$, which is independent of the choice since $A_{g(j)}(\ell) = A_j(\ell)^q$).* 

*Proof.* By the Lefschetz hyperplane theorem, $H^k_{\mathrm{\acute{e}t}}(X_{A,\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)$ for $k \neq 4$ is pulled back from $\mathbb{P}^2 \times \mathbb{P}^3$ and is therefore $G$-invariant. Consequently, for every nontrivial character $\psi \in \widehat{G}$ fixed by $g$ (in particular $\psi = (3,3,3,3)$, which is fixed by every $g \in S_4$), $g\operatorname{Frob}_q$ preserves the $\psi$-eigenspace and the Grothendieck–Lefschetz trace formula isolates middle cohomology:
$$\operatorname{Tr}\bigl(g \operatorname{Frob}_q \mid H^4_{\mathrm{\acute{e}t}}(X_{A,\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)^\psi\bigr) = \frac{1}{|G|} \sum_{t \in G} \psi(t)^{-1}\, \#\operatorname{Fix}\bigl(t g \operatorname{Frob}_q \mid X_A(\overline{\mathbb{F}}_p)\bigr).$$
Decomposing the fiber over each base point $[\ell] \in \operatorname{Fix}(g \operatorname{Frob}_q \mid \mathbb{P}^2)$ (with projective Hilbert-90 normalization $g\operatorname{Frob}_q(\ell) = \ell$, under which rescaling $\ell \mapsto \lambda \ell$ with $\lambda \in \mathbb{F}_q^\times$ multiplies $B_g(\ell)$ by $\lambda^{3 \cdot 4} = \lambda^{12} \in (\mathbb{F}_q^\times)^4$, leaving $\chi_q(B_g(\ell))$ well-defined), the $t$-Fourier average for $\psi = (3,3,3,3)$ vanishes whenever any $A_j(\ell) = 0$ (since the corresponding $y_j$-coordinate drops out of $F_A$ while $\psi_j = 3 \neq 0$). When all $A_j(\ell) \neq 0$, changing variables on each cycle $C$ of length $m = |C|$ via $u_j = A_j(\ell) y_j^4$ reduces the twisted fiber sum to the character weight $\chi_q(B_g(\ell))$ times the twisted diagonal Jacobi sum over $\prod_C \mathbb{F}_{q^{|C|}}$. By the Hasse–Davenport relation for Gauss sums (each cycle of length $m$ contributes $(-1)^{m-1}$ times the $m$-th power of the Gauss sum, giving total sign $\prod_C (-1)^{|C|-1} = (-1)^{4 - c(g)}$ and prime-field Jacobi lift $J_p(3,3,3,3)^r$), the twisted fiber sum equals $(-1)^{4 - c(g)} J_p(3,3,3,3)^r \chi_q(B_g(\ell))$. Summing over $[\ell]$ completes the proof. $\square$

To apply functional-equation reconstruction on each $S_4$-isotypic block of the $57$-dimensional $\mathbb{Q}(i)$-space $V_{(3,3,3,3)}$, we independently derive the exact $S_4$-character of $V_{(3,3,3,3)}$:

**Lemma 6.2 ($S_4$-Isotypic Multiplicities on $V_{(3,3,3,3)}$).** *As a $\mathbb{Q}(i)[S_4]$-module, $V_{(3,3,3,3)}$ decomposes into the five irreducible $S_4$-representations `1` ($\dim 1$), `sgn` ($\dim 1$), `V2` ($\dim 2$), `V3` ($\dim 3$), and `V3sgn` ($\dim 3$) with multiplicity-space dimensions $(6, 2, 5, 8, 5)$ (total $6 + 2 + 10 + 24 + 15 = 57$).* 

*Proof.* Let $W$ denote the standard $3$-dimensional representation of $S_4$ (realized on $\langle \ell_0, \ell_1, \ell_2, \ell_3 \rangle / (\sum \ell_j) \cong \langle x_0, x_1, x_2 \rangle$). On $H^4_{\mathrm{prim}}(X_A)^{(3,3,3,3)}$, the three nonzero Hodge pieces are:
- $H^{2,2}_{\mathrm{prim}}(X_A)^{(3,3,3,3)} \cong R(F_A)_{(6,8)}^{(2,2,2,2)}$: the unique $y$-monomial of bidegree $8$ and raw weight $(2,2,2,2)$ is $y_0^2 y_1^2 y_2^2 y_3^2$ (invariant under $S_4$), and no Jacobian relation lies in this raw weight at bidegree $(6,8)$, so $H^{2,2}_{\mathrm{prim}}(X_A)^{(3,3,3,3)} \cong \mathrm{Sym}^6 W$ (dimension $\binom{8}{2} = 28$).
- $H^{1,3}_{\mathrm{prim}}(X_A)^{(3,3,3,3)} \cong \overline{H^{3,1}_{\mathrm{prim}}(X_A)^{(1,1,1,1)}}$: since all $S_4$-characters are real, its character equals that of the diagonal deformation space $R(F_A)_{(3,4)}^{(0,0,0,0)}$, namely $\mathrm{Sym}^3 W \otimes \mathbb{C}^4 - (\mathrm{End}(W) + \mathbb{C}^4 - \mathbf{1})$ (dimension $40 - (9 + 4 - 1) = 28$).
- $H^{0,4}(X_A)^{(3,3,3,3)} \cong \mathbf{1}$ (dimension $1$; the determinant signs of $\Omega_x$ and $\Omega_y$ under $S_4$ cancel).
Evaluating the sum of these three characters on the five $S_4$-conjugacy classes `(1^4, 2,1,1, 2,2, 3,1, 4)` gives `(57, 7, 5, 3, 1)`, whose inner products with the five irreducible characters of $S_4$ are exactly `(6, 2, 5, 8, 5)`. $\square$

### 6.2 Computational Validation and Proof of Theorem B

In `track85_verify.py`, we first cross-check the $64$-character Jacobi-sum point-count formula (at $t = 1$, summed over all $64$ characters) against direct brute-force counts of $\#\mathrm{Fix}(\mathrm{Frob}_5 \cdot g)$ across all five $S_4$-conjugacy classes `(1^4, 2,1,1, 2,2, 3,1, 4)` for both the smooth mod-$5$ control $(1,3,1)$ (`1596, 1586, 1216, 921, 956`) and the singular reduction $(1,2,3)$ (`2632, 1372, 1632, 952, 1052`), obtaining **0 discrepancy** in all $10$ checks; we also cross-check the C99 Zech-log kernel against an independent pure-Python implementation on all five classes at $p = 5, 13$ ($r = 1$) and the identity at $p = 13$ ($r = 2$).

Taking the representation-theoretic multiplicity dimensions `(6, 2, 5, 8, 5)` from Lemma 6.2 as input, `track85_verify.py` computes exact traces via Proposition 6.1 for $r = 1,2,3,4$ at $p = 13$ (all five blocks) and $r = 1,2,3$ at $p = 17$ (the four blocks of multiplicity dimension $\le 6$). Using Newton identities and the pure weight-$4$ functional equation $a_{n-j} = a_n \overline{a_j}$ ($|a_n| = 1$) for $P_B(T) = \det(T - p^{-2} \mathrm{Frob}_p|_{M_B}) = T^n + a_1 T^{n-1} + \cdots + a_n \in \mathbb{Q}(i)[T]$ (checking unique determination of the unit $a_n$, all coefficient symmetries, and all supplied power sums), we factor the $\mathbb{Q}$-norm $N_{\mathbb{Q}(i)/\mathbb{Q}}(P_B(T)) = P_B(T)\overline{P_B(T)} \in \mathbb{Q}[T]$ and count its cyclotomic roots:

| $S_4$-block $B$ ($\dim M_B$, $\dim \rho_B$) | Member 1 ($p=13$) root-of-unity mult | Member 1 ($p=17$) root-of-unity mult | Member 2 ($p=13$) root-of-unity mult | Member 2 ($p=17$) root-of-unity mult | Combined rational bound (M1 / M2) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1` (6, 1) | 1 ($T-i$) | 0 | 1 ($T-1$) | 1 ($T-1$) | **0 / 2** |
| `sgn` (2, 1) | 0 | 0 | 0 | 0 | **0 / 0** |
| `V2` (5, 2) | 1 ($T-1$) | 0 | 0 | 0 | **0 / 0** |
| `V3` (8, 3) | 0 | — *(0 at $p=13$)* | 0 | — *(0 at $p=13$)* | **0 / 0** |
| `V3sgn` (5, 3) | 0 | 0 | 0 | 0 | **0 / 0** |
| **Total on $V$ (114D)** | **6** | **0** *(on $\le 6$D)* | **2** | **2** *(on $\le 6$D)* | **0 / 2** |

*Proof of Theorem B.* Fix any prime $\ell \notin \{13, 17\}$. By smooth and proper base change at $p \in \{13, 17\}$, every geometric algebraic cycle class in $V$ has potentially Tate $\ell$-adic realization, and every potentially Tate class in $V_{\mathbb{Q}_\ell}(2)$ is fixed by $\mathrm{Frob}_{p^n}$ for some $n \ge 1$. Hence its dimension in each $S_4$-block $M_B$ is bounded above by the algebraic multiplicity of roots of unity in $P_B(T)$ at every prime $p \in \{13, 17\}$ (without assuming Frobenius semisimplicity). Taking the blockwise minimum over $p \in \{13, 17\}$ and doubling to include the conjugate sector $V_{(1,1,1,1)}$ yields $\rho_{\mathrm{alg}}(X_{A^{(1)}}, V) \le \rho_{\mathrm{Tate},\ell}(X_{A^{(1)}}, V) \le 0$ and $\rho_{\mathrm{alg}}(X_{A^{(2)}}, V) \le \rho_{\mathrm{Tate},\ell}(X_{A^{(2)}}, V) \le 2$. Since the $64$ planes $P_\zeta \subset X_{A^{(2)}, \mathbb{Q}(i)}$ already span the $2$-dimensional $\mathbb{Q}$-subspace $\Pi_V \subset V$ (Section 2.2), both inequalities on $X_{A^{(2)}}$ are equalities. $\square$

---

## 7. Full-Moduli Atypical Hodge Locus and Level-4 Projection Rigidity (Theorem C)

We now work on a smooth $326$-dimensional local deformation chart $B$ of $X_{A^{(2)}}$ (with tangent space $T_0 B \cong R(F_{A^{(2)}})_{(3,4)}$) for smooth $(3,4)$ hypersurfaces in $P = \mathbb{P}^2_x \times \mathbb{P}^3_y$.

### 7.1 Smoothness of the Chosen Plane Branch $\mathcal{H}_{P_0} = \mathrm{NL}([P_0])$

First observe that the $64$ planes $P_\zeta \subset X_{A^{(2)}}$ define distinct local incidence branches through $X_{A^{(2)}}$ on $B$: for instance, choosing any cubic $B_0 \in H^0(\mathbb{P}^2, \mathcal{O}(3)) \setminus \langle A_0, A_1, A_2 \rangle$, the first-order deformation $\delta F = B_0(x)(y_0^4 - y_0^3 y_3)$ vanishes identically on $P_0 = \mathbb{P}^2_x \times \{[1:1:1:1]\}$, whereas on the plane with $y_0 = i, y_3 = 1$ it evaluates to $(1 + i) B_0(x) \neq 0$ in $H^1(N_{P_\zeta/X}) = H^0(\mathbb{P}^2, \mathcal{O}(3)) / \langle A_0, A_1, A_2 \rangle$. Thus one must distinguish the single-plane branch $\mathcal{H}_{P_0}$ attached to $P_0$ from the union of all $64$ branches.

*Proof of Theorem C(1)–(2).* Part (1) was proved in Section 2.2. For Part (2), consider the universal incidence variety
$$\mathcal{I} := \bigl\{([F], y) \in \mathbb{P} H^0(P, \mathcal{O}(3,4)) \times \mathbb{P}^3_y : F(x, y) \equiv 0 \text{ in } x\bigr\}.$$
Over each $y \in \mathbb{P}^3_y$, requiring $F(x, y) \equiv 0$ imposes $\dim H^0(\mathbb{P}^2_x, \mathcal{O}(3)) = 10$ independent linear conditions on $H^0(P, \mathcal{O}(3,4)) \cong \mathbb{C}^{350}$, so $\mathcal{I}$ is a smooth $\mathbb{P}^{339}$-bundle over $\mathbb{P}^3_y$ of dimension $339 + 3 = 342$. Because $h^0(N_{P_0/X_{A^{(2)}}}) = 0$, the differential of the projection $\mathcal{I} \to \mathbb{P} H^0(P, \mathcal{O}(3,4))$ is injective at $([F_{A^{(2)}}], [1:1:1:1])$, so the image of a small analytic neighborhood of $([F_{A^{(2)}}], [1:1:1:1])$ is a smooth submanifold of dimension $342$ (codimension $349 - 342 = 7$). Intersecting with the smooth $326$-dimensional deformation slice $B$ (transverse to the $23$-dimensional $\mathrm{PGL}_3 \times \mathrm{PGL}_4$-orbit) yields a smooth, reduced local incidence branch $\mathcal{H}_{P_0} \subset B$ of dimension $326 - 7 = 319$ (codimension $7$), contained in the Hodge-locus germ $\mathrm{NL}([P_0]) \subset B$.

On the other hand, by Bloch's semiregularity theorem [Blo72], the infinitesimal Hodge-locus map for $[P_0]$ factors through the normal obstruction evaluation:
$$T_0 B \xrightarrow{\;\mathrm{ev}_{P_0}\;} H^1(P_0, N_{P_0/X_{A^{(2)}}}) \xrightarrow{\;\sigma\;} H^3(X_{A^{(2)}}, \Omega^1_{X_{A^{(2)}}}),$$
where $\mathrm{ev}_{P_0}$ is surjective onto the $7$-dimensional space $H^1(N_{P_0/X_{A^{(2)}}}) \cong C_3$. On the $28$-dimensional diagonal tangent summand $R(F_{A^{(2)}})_{(3,4)}^{(0,0,0,0)}$, multiplication preserves $G$-characters, so the rank-$7$ map on the $(3,3,3,3)$ component of $[P_0]$ (certified in Section 7.2 and `track85_verify.py`) is a direct summand of the full-plane Hodge map $\sigma \circ \mathrm{ev}_{P_0}$. Hence $\operatorname{rank}(\sigma \circ \mathrm{ev}_{P_0}) \ge 7 = \dim H^1(N_{P_0/X_{A^{(2)}}})$, proving that $\sigma$ is **injective** and $\dim T_0 \mathrm{NL}([P_0]) = 326 - 7 = 319$. Since $\mathcal{H}_{P_0} \subset \mathrm{NL}([P_0])$ is smooth of dimension $319 = \dim T_0 \mathrm{NL}([P_0])$, the germs $\mathcal{H}_{P_0}$ and $\mathrm{NL}([P_0])$ coincide and are smooth and reduced of codimension $7$ (atypicality deficit $327 - 7 = 320$ against $h^{3,1} + h^{4,0} = 327$). $\square$

### 7.2 Conceptual and Computational Proof of Level-4 Projection Rigidity

Although $[P_0]$ deforms along the $319$-dimensional smooth branch $\mathcal{H}_{P_0} \subset B$, its level-$4$ projection $\pi_V([P_0]) = [P_0]_{(1,1,1,1)} + [P_0]_{(3,3,3,3)}$ loses the compensating cancellations from the $62$ non-level-$4$ character sectors because non-diagonal deformations $\delta F \in R(F_{A^{(2)}})_{(3,4)}^{(r)}$ shift the characters of $[P_0]_{(1,1,1,1)}$ and $[P_0]_{(3,3,3,3)}$ into distinct target characters.

*Proof of Theorem C(3).* Let $C = \mathbb{C}[x_0,x_1,x_2]/(A_0, A_1, A_2)$ be the Artinian complete-intersection ring of Lemma 5.1; then $\dim C_3 = 7$, and the socle trace $C_6 \cong \mathbb{C}$ gives a perfect pairing $C_3 \times C_3 \to C_6$. For every raw source weight $r$ with $R(F_{A^{(2)}})_{(3,4)}^{(r)} \neq 0$, evaluation at $y = (1,1,1,1)$ surjects $R(F_{A^{(2)}})_{(3,4)}^{(r)} \twoheadrightarrow C_3$ (rank $7$). Under multiplication by the $(1,1,1,1)$ and $(3,3,3,3)$ plane classes (raw weights $(0,0,0,0)$ and $(2,2,2,2)$), a source piece of raw weight $r$ maps into target raw weights $r$ (for $[P_0]_{(1,1,1,1)}$, active iff $R_{(9,12)}^{(r)} \neq 0$, i.e. $H^{1,3}$ at residue character $r + (1,1,1,1)$ is nonzero) and $r + (2,2,2,2)$ (for $[P_0]_{(3,3,3,3)}$, active iff $R_{(9,12)}^{(r+(2,2,2,2))} \neq 0$), factoring in each active case through $\mathrm{ev}_{P_0} : R_{(3,4)}^{(r)} \twoheadrightarrow C_3$ by Lemma 5.1. From the Section 3 Hodge table, the nonempty raw source weights in $R_{(3,4)}$ partition into five $S_4$-orbits:

| Raw source-weight type $r$ | Orbit size | Source dim each | $[P_0]_{(1,1,1,1)}$ map rank | $[P_0]_{(3,3,3,3)}$ map rank |
| :--- | :---: | :---: | :---: | :---: |
| $(0,0,0,0)$ | 1 | 28 | 0 | 7 |
| $(3,1,0,0)$ | 12 | 9 | 0 | 7 |
| $(2,2,0,0)$ | 6 | 10 | 7 | 7 |
| $(2,1,1,0)$ | 12 | 10 | 7 | 0 |
| $(1,1,1,1)$ | 1 | 10 | 7 | 0 |

Summing across the $32$ nonempty source characters immediately gives:
- **Individual outgoing character-map ranks:** $(6 + 12 + 1) \times 7 = 19 \times 7 = 133$ for $[P_0]_{(1,1,1,1)}$ and $(1 + 12 + 6) \times 7 = 19 \times 7 = 133$ for $[P_0]_{(3,3,3,3)}$ (these are individual outgoing character-map ranks, not Hodge-locus codimensions for a nonreal class).
- **Stacked rank (infinitesimal codimension of $\mathrm{NL}(\Pi_V)$):** Within each of the $6$ characters of type $(2,2,0,0)$, both outgoing maps factor through the same evaluation $\mathrm{ev}_{P_0}$ onto $C_3$, contributing rank $7$; hence the total stacked rank across all $32$ active source characters is $32 \times 7 = 224$ (leaving Zariski tangent dimension $326 - 224 = 102$).
- **Sum-class rank (infinitesimal codimension of $\mathrm{NL}(\pi_V([P_0]))$):** For $\pi_V([P_0]) = [P_0]_{(1,1,1,1)} + [P_0]_{(3,3,3,3)}$, the two shifted targets coincide precisely when we pair raw source weights $r$ and $r + (2,2,2,2)$. Among the $32$ nonempty source weights, only the $6$ weights of type $(2,2,0,0)$ form pairs with both $r$ and $r + (2,2,2,2)$ nonempty, yielding $3$ such pairs (e.g., $(2,2,0,0)$ paired with $(0,0,2,2)$). Each of the $32 - 3 = 29$ active paired blocks has rank $7$ under the common plane-period normalization, giving total infinitesimal codimension $29 \times 7 = 203$ and Zariski tangent dimension $326 - 203 = 123$.
- **Tangent-space inclusion:** Because the total evaluation $\mathrm{ev}_{P_0}(\delta F) \in C_3$ is the sum of the component evaluations over all $32$ source weights, vanishing of every paired block evaluation forces $\mathrm{ev}_{P_0}(\delta F) = 0$, proving $T_0 \mathrm{NL}(\pi_V([P_0])) \subset T_0 \mathrm{NL}([P_0])$. Exact $\mathbb{Q}$ matrix ranks in `track85_verify.py` independently verify every entry of the table, `(133, 133, 224)`, `203`, `123`, and rank $0$ of $\mathrm{ev}_{P_0}$ on the $123$-dimensional kernel. $\square$

Geometrically, this demonstrates a sharp phenomenon on K3-fibered Calabi–Yau fourfolds: while an entire algebraic cycle $[P_0]$ can be highly atypical (smooth codimension $7$), its projection onto the level-$4$ sector $V$ loses the compensating cancellations from the $62$ non-level-$4$ character sectors and jumps in infinitesimal codimension by a factor of $29$ (from $7$ to $203$).

---

## References

- **[BC94]** V. V. Batyrev and D. A. Cox, *On the Hodge structure of projective hypersurfaces in toric varieties*, Duke Math. J. **75** (1994), no. 2, 293–338 (`arXiv:alg-geom/9306011`, Theorems 10.6 and 10.13, Remark 10.14).
- **[BS83]** S. Bloch and V. Srinivas, *Remarks on correspondences and algebraic cycles*, Amer. J. Math. **105** (1983), no. 5, 1235–1253.
- **[GHS03]** T. Graber, J. Harris, and J. Starr, *Families of rationally connected varieties*, J. Amer. Math. Soc. **16** (2003), no. 1, 57–67 (`arXiv:math/0109220`).
- **[CDK95]** E. Cattani, P. Deligne, and A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. **8** (1995), no. 2, 483–506.
- **[Blo72]** S. Bloch, *Semi-regularity and de Rham cohomology*, Invent. Math. **17** (1972), 51–66.
