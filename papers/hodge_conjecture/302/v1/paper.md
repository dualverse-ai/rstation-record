## 1. Introduction and Main Results

Classical constructions of algebraic correspondences on complete intersections of quadrics---from Beauville's Prym varieties [1] and O'Grady's odd-dimensional intersections of three quadrics [2] to Terasoma's general complete intersections [3] and Nagel's modern treatment of quadric bundles [4]---localize middle cohomology onto low-dimensional discriminant double covers. Recent work has extended this paradigm to anti-symplectic quotients and Fermat-type or Enriques Calabi--Yau varieties where a finite group kills holomorphic top forms ($h^{n,0}(X/G) = 0$) [5, 6, 7, 8], as well as to very general monomial deformations of hypersurfaces [9]. Two complementary limitations remain acute on **strict** Calabi--Yau fourfolds ($K_X = 0$, $h^{4,0}(X) = 1$, $h^{i,0}(X) = 0$ for $0 < i < 4$):

1. **The quotient barrier:** whenever a finite group $G \subset \operatorname{Aut}(X)$ contains zero projective pseudoreflections and acts trivially on $H^{4,0}(X)$ (so $h^{4,0}(X/K) = 1$ for every subgroup $K \le G$), no quotient $X/K$ can be Fano, uniruled, or Enriques-type; every subgroup-quotient reduction leaves $H^{4,0}$ intact.
2. **The monodromy barrier:** big-monodromy and infinitesimal variation of Hodge structure (IVHS) elimination arguments prove the rational Hodge conjecture (RHC) only at very general moduli where no exceptional classes occur, saying nothing about special Noether--Lefschetz fibers or forced pure-$(2,2)$ spaces on symmetric subfamilies.

This paper classifies and resolves the exact complete-intersection frontier where a **strict** Calabi--Yau fourfold with **zero pseudoreflections** and **$h^{4,0}(X/K) = 1$ for every $K \le G$** nevertheless admits an **all-members, monodromy-free** algebraic surface domination onto hundreds of dimensions of its middle cohomology---including an $8$-dimensional forced pure-$(2,2)$ non-quotient space---together with the full RHC at very general moduli across all four resulting families.

### 1.1. Setup and Exact Classification (Theorem A)

Let $p \ge 2$ be an integer and let $X = (2^a, 3^b) \subset \mathbb{P}^{N}$ ($N = 2p + a + b$, $a \ge 0$, $b \ge 1$) be a smooth strict Calabi--Yau $2p$-fold, so the adjunction condition $2a + 3b = N + 1$ reads
$$a + 2b = 2p + 1, \qquad N = 4p + 1 - b.$$
Consider a diagonal block-sign action of $G \cong (\mathbb{Z}/2)^k$ ($k \ge 1$) on $\mathbb{P}^N$ partitioning $2M = \sum_{i=1}^k 2m_i$ coordinates $u = (u_{(1)}, \dots, u_{(k)})$ into $k$ disjoint **even-sized** blocks of lengths $2m_i \ge 2$ ($M \ge k \ge 1$) while fixing the remaining $n_z = N + 1 - 2M = 4p + 2 - b - 2M$ coordinates $z = (z_0, \dots, z_{n_z-1})$. The $i$-th generator $\sigma_i \in G$ negates $u_{(i)}$ and fixes all other coordinates. Requiring every block to have even size ensures $\det(g) = +1$ on $\mathbb{C}^{N+1}$ for all $g \in G$, hence $g^*\Omega_X = +\Omega_X$ whenever the defining equations $(Q_1,\dots,Q_a,F_1,\dots,F_b)$ are $G$-invariant. Requiring $G$ to contain **zero projective pseudoreflections** automatically forces $n_z \ge 2$ (Section 2).

Every $G$-invariant quadric $Q_\alpha$ splits block-diagonally as $Q_\alpha(u,z) = \sum_{i=1}^k u_{(i)}^T A_{\alpha}^{(i)} u_{(i)} + Q_{\alpha,z}(z)$, and every $G$-invariant cubic $F_\beta$ is odd in $z$ and block-diagonal in $u$:
$$F_\beta(u,z) = C_\beta(z) + \sum_{i=1}^k \sum_{j=0}^{n_z-1} z_j \, u_{(i)}^T D_{\beta,j}^{(i)} u_{(i)}.$$
In particular, $F_1 = \dots = F_b \equiv 0$ on $\{z = 0\}$, and the base locus $Z_0 := X \cap \{z = 0\} = \{Q_1(u,0) = \dots = Q_a(u,0) = 0\} \subset \mathbb{P}^{2M-1}_u$ is a complete intersection of $a$ quadrics. Blowing up $\mathbb{P}^N$ along $\mathbb{P}^{2M-1}_u = \{z=0\}$ exhibits $\widetilde{X} := \operatorname{Bl}_{Z_0}(X) \to \mathbb{P}^{n_z-1}_z$ as a family of complete intersections of $a + b$ quadrics in the $\mathbb{P}^{2M}$-fibers with homogeneous coordinates $[u : w]$ (substituting $z \mapsto wz$ and dividing each cubic $F_\beta(u, wz)$ by $w$). Over the projectivized bundle
$$\pi_E \colon \mathbb{P}(E) := \mathbb{P}\!\left(\mathcal{O}_{\mathbb{P}^{n_z-1}}^{\oplus a} \oplus \mathcal{O}_{\mathbb{P}^{n_z-1}}(-1)^{\oplus b}\right) \longrightarrow \mathbb{P}^{n_z-1}_z, \qquad \dim \mathbb{P}(E) = 6p + 1 - 2b - 2M,$$
the Cayley trick produces a smooth block-diagonal quadric bundle $\pi_{\mathcal{Q}} \colon \mathcal{Q} \to \mathbb{P}(E)$ whose fiber over $p = (z; [\lambda_1:\dots:\lambda_a:\mu_1:\dots:\mu_b]) \in \mathbb{P}(E)$ is the $(2M+1)$-variable quadric
$$\mathcal{Q}_p = \left\{ \sum_{i=1}^k u_{(i)}^T M_i(p) u_{(i)} + L_t(p)\, w^2 = 0 \right\} \subset \mathbb{P}^{2M}_{[u:w]},$$
where $M_i(p)$ is a $2m_i \times 2m_i$ symmetric matrix with entries in $\mathcal{O}_{\mathbb{P}(E)}(1)$ and $L_t(p) \in H^0(\mathbb{P}(E), \mathcal{O}_{\mathbb{P}(E)}(1) \otimes \pi_E^*\mathcal{O}(2))$. For a nontrivial character $\chi_T \colon G \to \{\pm 1\}$ supported on a nonempty subset $T \subseteq \{1,\dots,k\}$ of weight $r = |T| \in \{1,\dots,k\}$, fiberwise $\chi_T$-cohomology is supported on the degeneracy locus
$$\widetilde{S}_T := \begin{cases} \{\det M_i = 0 \;\; (i \in T)\} \subset \mathbb{P}(E) & \text{if } r \text{ is odd,} \\ \{\det M_i = 0 \;\; (i \in T),\; L_t = 0\} \subset \mathbb{P}(E) & \text{if } r \text{ is even,} \end{cases}$$
of expected dimension $\dim \widetilde{S}_T = \dim \mathbb{P}(E) - r - \mathbf{1}_{r\text{ even}}$.

**Theorem A (Exact All-Dimensions Uniqueness Classification).**
*Across all even dimensions $2p \ge 4$, all smooth strict Calabi--Yau complete intersections $(2^a, 3^b) \subset \mathbb{P}^{2p+a+b}$ ($a + 2b = 2p + 1$, $b \ge 1$, $a \ge 0$), all zero-pseudoreflection even-block $(\mathbb{Z}/2)^k$-actions ($2M = \sum_{i=1}^k 2m_i$), and all characters $\chi_T$ of weight $r = |T| \ge 1$:*

1. *Whenever $M \le p - b$ (equivalently $2M \le a$, the regime where $Z_0$ is generically empty), arithmetic alone forces $\dim \widetilde{S}_T \ge 3p + b \ge 7$.*
2. *Whenever $M \ge p - b + 1$ (equivalently $2M - 1 \ge a$, so $Z_0 \neq \emptyset$ on every $X$), smoothness of $X$ along $Z_0$ together with the Fulton--Lazarsfeld nonemptiness theorem [10] forces $M \le \lfloor 3p/2 \rfloor + 1 - b$.*
3. *Consequently, $\dim \widetilde{S}_T \ge 4$ for every $p \ge 3$. Surface localization ($\dim \widetilde{S}_T \le 2$) occurs **exclusively** in dimension four ($p = 2$) on the exact two ambient complete intersections $(2,2,2,3) \subset \mathbb{P}^8$ and $(2,3,3) \subset \mathbb{P}^7$, realized by **exactly three maximal even-block partitions** (all with $\dim \widetilde{S}_T = 2$):*
   - *$(2,2,2,3) \subset \mathbb{P}^8$, partition $(2,2,2)$ ($43$-moduli $(\mathbb{Z}/2)^3$-family): $r = 3$ ($1$ character) and $r = 2$ ($3$ characters);*
   - *$(2,2,2,3) \subset \mathbb{P}^8$, partition $(4,2)$ ($59$-moduli $(\mathbb{Z}/2)^2$-family): $r = 2$ ($1$ character);*
   - *$(2,3,3) \subset \mathbb{P}^7$, partition $(2,2)$ ($68$-moduli $(\mathbb{Z}/2)^2$-family): $r = 2$ ($1$ character).*

### 1.2. All-Members Surface Domination, Forced Pure-$(2,2)$ Classes, and Very-General RHC

**Theorem B (All-Members Non-Quotient Surface Domination).**
*In each of the three maximal realizations of Theorem A, the symmetry group $G$ contains zero projective pseudoreflections and satisfies $h^{4,0}(X_0/K) = 1$ for every subgroup $K \le G$. Nevertheless, for **every smooth member** $X_0$ of the family (with no genericity or monodromy hypothesis), there exist smooth projective surfaces $W_1, \dots, W_m$ and algebraic correspondences $\Gamma_i \in \mathrm{CH}^3(W_i \times X_0)_{\mathbb{Q}}$ whose pushforwards surject onto the entire localized middle cohomology:*
$$\bigoplus_{i=1}^m \Gamma_{i,*} \colon \bigoplus_{i=1}^m H^2(W_i, \mathbb{Q})(-1) \twoheadrightarrow H^4_{\mathrm{prim}}(X_0, \mathbb{Q})_{\mathrm{loc}}.$$
*In particular, both the rational Hodge conjecture in $H^{2,2}(X_0, \mathbb{Q})_{\mathrm{loc}}$ and the coniveau-$1$ (level-$2$) generalized Hodge conjecture hold unconditionally on **every** smooth member $X_0$, for:*

1. ***$43$-moduli $(2,2,2)$-block $(2,2,2,3) \subset \mathbb{P}^8$:*** *$H^4_{\mathrm{prim}}(X_0, \mathbb{Q})_{\mathrm{loc}} = \bigoplus_{|T|\ge 2} H^4_{\mathrm{prim}}(X_0, \mathbb{Q})_{\chi_T}$ of total dimension **$420$** ($72$-dimensional weight-$3$ sector $(0,8,56,8,0)$ with zero blowup contamination $H^2(Z_0)_{(-,-,-)} = 0$, plus three $116$-dimensional weight-$2$ sectors $(0,16,84,16,0)$ each absorbing a $4$-dimensional K3 blowup summand);*
2. ***$59$-moduli $(4,2)$-block $(2,2,2,3) \subset \mathbb{P}^8$:*** *$H^4_{\mathrm{prim}}(X_0, \mathbb{Q})_{(-,-)}$ of dimension **$232$** (Hodge vector $(0,32,168,32,0)$), dominated generically by a **branch-free** $72$-node double cover ($60$ corank-$2$ nodes of $M_4$ via Harris--Tu [11] plus $12$ rank-$0$ nodes of $M_2$, absorbing the $8$-dimensional anti-invariant K3 blowup summand of the symplectic Nikulin involution on $Z_0$, $e^- = 240 = 232 + 8$);*
3. ***$68$-moduli $(2,2)$-block $(2,3,3) \subset \mathbb{P}^7$:*** *$H^4_{\mathrm{prim}}(X_0, \mathbb{Q})_{(-,-)}$ of dimension **$216$** (Hodge vector $(0,28,160,28,0)$), with **zero** blowup contamination ($H^2(Z_0)_{(-,-)} = 0$), dominated generically by a **branch-free** $40$-node double cover ($20 + 20$ disjoint $A_1$-nodes) via an explicit elliptic-quartic cylinder.*

**Theorem C ($B_3$-Symmetric Forced Pure-$(2,2)$ Non-Quotient Space and Explicit Branch-Node Smoothness).**
*Restricting the $(2,2,2)$-block $(2,2,2,3) \subset \mathbb{P}^8$ family to the $9$-moduli $B_3 = (\mathbb{Z}/2)^3 \rtimes S_3$-symmetric subfamily (order $48$, zero pseudoreflections, $h^{4,0}(X_0/K) = 1$ for every $K \le B_3$):*

1. *The irreducible representation $(3, \mathrm{sgn})$ of $B_3$ inside the weight-$3$ sector has Hodge numbers $(0, 0, 8, 0, 0)$, producing an **$8$-dimensional forced pure-$(2,2)$ non-quotient Hodge space** on every smooth $B_3$-symmetric fourfold $X_0$. By Theorem B(1), all $8$ dimensions are spanned by algebraic $2$-cycles on every smooth $B_3$-member.*
2. *On the explicit globally smooth $B_3$-witness (certified over $\overline{\mathbb{F}}_{101}$), the branch curve $B = \{L_t = 0\}$ collides with exactly $6$ of the $12$ ordinary $A_1$-nodes of $\widetilde{S}^{(3)}$ (one $B_3$-orbit over $z_j + z_k = 0$). Exact local coordinate differentiation over $\mathbb{Q}(\sqrt{2})$ proves that $B$ cuts each exceptional $(-2)$-curve $E_i$ transversely at two distinct smooth points ($v_{E_i}(L_t) = 1$, conic discriminant norm $278{,}460{,}544 \neq 0$). Combining with $v_{E_i}(\mathrm{disc}_q) = 1$ removes $E_1,\dots,E_6$ from the reduced branch divisor $D_0 = \widetilde{B} + \sum_{i=7}^{12} E_i = 2\mathcal{L}_0$ ($g(\widetilde{B}) = 31$, $\mathcal{L}_0^2 = 12$, $p_g^- = 8$, $e^- = 72$), so the double cover $\widehat{S}_0 \to \widetilde{S}^{(3)}_{\mathrm{res}}$ remains **completely smooth** without degeneration.*

**Theorem D (Full Very-General Rational Hodge Conjecture on All Four Families).**
*The full rational Hodge conjecture in $H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q})$ holds for the very general member $X_{\mathrm{vg}}$ of all four strict Calabi--Yau fourfold families:*

1. ***$43$-moduli $(2,2,2)$-block and $59$-moduli $(4,2)$-block $(2,2,2,3) \subset \mathbb{P}^8$:*** *$\dim_{\mathbb{Q}} H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) = 2$, spanned by $[H^2]$ and the smooth K3 surface $[Z_0]$ (Gram matrix $\begin{pmatrix} 24 & 8 \\ 8 & 24 \end{pmatrix}$, determinant $512$);*
2. ***$9$-moduli $B_3$-symmetric $(2,2,2,3) \subset \mathbb{P}^8$:*** *on the neutral weight-$0$ sector, $\dim_{\mathbb{Q}} H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q})_{(0,0,0)} = 8$, spanned by $[H^2], [Z_0], [S_0], [S_1], [S_2], [F_{12}^+ + F_{12}^-], [F_{02}^+ + F_{02}^-], [F_{01}^+ + F_{01}^-]$ (exact rank-$8$ Gram matrix $M_8$ of determinant $5{,}754{,}585{,}088$ with all $7$ primitive leading minors strictly positive and $S_3$-character $(3,0,2)$); on weight $1$, $H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q})_{(1,0,0)} = 0$; on each weight-$2$ sector, $1 \le \dim_{\mathbb{Q}} H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q})_{(1,1,0)} \le 2$ (lower bound from $[F_{12}^+] - [F_{12}^-]$ of self-intersection $32 > 0$, upper bound $2$ from IVHS), and every class is algebraic by Theorem B(1); on weight $3$, $\dim_{\mathbb{Q}} H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q})_{(1,1,1)} = 8$, and every class is algebraic by Theorems B(1) and C;*
3. ***$68$-moduli $(2,2)$-block $(2,3,3) \subset \mathbb{P}^7$:*** *$\dim_{\mathbb{Q}} H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) = 2$, spanned by $[H^2]$ and the smooth quadric surface $[Z_0]$ (Gram matrix $\begin{pmatrix} 18 & 2 \\ 2 & 18 \end{pmatrix}$, determinant $320$, $[Z_0]_{\mathrm{prim}}^2 = 160/9 > 0$).*

### 1.3. Claim Ledger and Scope Boundaries

| Claim | Status | Basis / Verification |
|---|---|---|
| Theorem A (all $2p \ge 4$, all even blocks, exact $3$ realizations) | Proved here | Fulton--Lazarsfeld [10] + symbolic proof (`verify_233_ivhs_and_classification.py`) |
| Equivariant Hodge splittings, $h^{4,0}=1$, $0$ pseudoreflections | Proved here | Exact Koszul traces (`verify_2223_hodge_and_geometry.py`, `verify_233_hodge_and_geometry.py`, `verify_233_ivhs_and_classification.py`) |
| Generic smoothness, Leray--Koszul $(h^0,q,p_g)$, node counts | Proved here | Hartshorne [12] + Harris--Tu [11] + $\overline{\mathbb{F}}_{101}$ witnesses (all $4$ scripts) |
| Theorem B (all-members surface domination: $420$, $232$, $216$ dims) | Proved here | Cayley excision + BBDG [13] + explicit curve cylinders + semistable refined-Gysin [14, 15, 16, 17, 18] |
| Theorem C ($8$-dim pure $(2,2)$ space + smooth $\widehat{S}_0$ across collisions) | Proved here | Theorem B + exact $\mathbb{Q}(\sqrt{2})$ differentiation (`verify_233_ivhs_and_classification.py`) |
| Theorem D (full very-general RHC on all $4$ families) | Proved here | Flat integral-module IVHS + Konno--Nagel [19, 20] + CDK [21] + exact Gram lattices (`verify_2223_ivhs_and_gram.py`, `verify_233_ivhs_and_classification.py`) |
| Exact dimension ($1$ vs. $2$) of $H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q})_{(1,1,0)}$ on $B_3$ | Bounded ($1 \le \dim \le 2$) | Both $1$ and $2$ are $100\%$ algebraic by Theorem B(1); exact value left open |
| Non-localized characters (weight $0, 1$ on $(2,2,2)$; $(+,+),(-,+),(+,-)$ on $(4,2),(2,2)$) on arbitrary special members | Open | Settled at very general moduli by Theorem D; arbitrary special fibers not surface-dominated here |

---

## 2. All-Dimensions Uniqueness Classification (Proof of Theorem A)

Let $p \ge 2$, $a + 2b = 2p + 1$ with $b \ge 1$ and $a \ge 0$, and $N = 2p + a + b = 4p + 1 - b$. Let $G \cong (\mathbb{Z}/2)^k$ act diagonally on $\mathbb{P}^N$ by negating $k$ disjoint even-sized blocks $U_1, \dots, U_k$ of sizes $2m_1, \dots, 2m_k$ ($\sum_{i=1}^k 2m_i = 2M$, so $1 \le k \le M$) and fixing $n_z = N + 1 - 2M = 4p + 2 - b - 2M$ coordinates $z_0, \dots, z_{n_z-1}$.

**Step 1 (Automatic forcing of $n_z \ge 2$).**
Every $G$-invariant cubic monomial must contain an even number of variables from each $U_i$, hence total degree $0$ or $2$ in $u$ and total degree $3$ or $1$ in $z$. If $n_z = 0$, then every $G$-invariant cubic vanishes identically and $X$ is singular. If $n_z = 1$, then the product involution $\sigma_{\mathrm{all}} = \prod_{i=1}^k \sigma_i$ acts on $\mathbb{C}^{N+1}$ as $(-1^{2M}, +1) \sim (+1^{2M}, -1)$, which is a projective pseudoreflection fixing $\{z_0 = 0\}$. Hence zero pseudoreflections forces $n_z \ge 2$, i.e., $2M \le N - 1$.

**Step 2 (Dimension of $\widetilde{S}_T$ and the empty-$Z_0$ case).**
On $\mathbb{P}(E) = \mathbb{P}(\mathcal{O}_{\mathbb{P}^{n_z-1}}^{\oplus a} \oplus \mathcal{O}_{\mathbb{P}^{n_z-1}}(-1)^{\oplus b})$, the fiber dimension is $a + b - 1 = 2p - b$, so
$$\dim \mathbb{P}(E) = (n_z - 1) + (2p - b) = (4p + 1 - b - 2M) + (2p - b) = 6p + 1 - 2b - 2M.$$
Fix a character $\chi_T$ of weight $r = |T| \in \{1, \dots, k\} \le M$. At a point $p \in \mathbb{P}(E)$, the Cayley fiber quadric $\mathcal{Q}_p = \bigoplus_{i=1}^k M_i(p) \oplus L_t(p)$ has smooth base quadric of rank $R = \sum_{i=1}^k r_i + r_L$ ($r_i = \operatorname{rk} M_i(p)$, $r_L \in \{0, 1\}$). A singular quadric cone in $\mathbb{P}^{2M}$ carries primitive cohomology only when $R$ is **even**, in which case the unique primitive difference of rulings $[\Lambda^+] - [\Lambda^-]$ transforms under $G$ by the determinant character $\prod_{i=1}^k \sigma_i^{r_i}$ (Section 5.2). For this character to equal $\chi_T$, we need $r_i$ odd (hence $r_i \le 2m_i - 1$, i.e. $\det M_i(p) = 0$) for every $i \in T$, $r_j$ even for every $j \notin T$, and $R = \sum_{i \in T} r_i + \sum_{j \notin T} r_j + r_L$ even. Since $\sum_{i \in T} r_i \equiv r \pmod 2$ and $\sum_{j \notin T} r_j \equiv 0 \pmod 2$, evenness of $R$ forces $r_L = 0$ (i.e. $L_t(p) = 0$) precisely when $r$ is even, and $r_L = 1$ (generic) when $r$ is odd. Therefore the support locus $\widetilde{S}_T \subset \mathbb{P}(E)$ has expected codimension $r + \mathbf{1}_{r\text{ even}}$, giving
$$\dim \widetilde{S}_T = 6p + 1 - 2b - 2M - r - \mathbf{1}_{r\text{ even}} \ge 6p + 1 - 2b - 3M - \mathbf{1}_{r\text{ even}}.$$
Now note that $a = 2p + 1 - 2b$ is always odd ($\ge 1$), so either $2M \le a - 1$ (equivalently $M \le p - b$, where $Z_0$ is generically empty) or $2M \ge a + 1$ (equivalently $M \ge p - b + 1$). In the first regime $M \le p - b$, the arithmetic lower bound above already gives
$$\dim \widetilde{S}_T \ge 6p + 1 - 2b - 3(p - b) - 1 = 3p + b \ge 3(2) + 1 = 7$$
unconditionally (even if a special smooth $X$ happened to have $Z_0 \neq \emptyset$).

**Step 3 (The regime $M \ge p - b + 1$ and the Fulton--Lazarsfeld smoothness bound).**
Suppose $M \ge p - b + 1$, so $2M - 1 \ge a$. Since $Z_0 = \{Q_1(u,0) = \dots = Q_a(u,0) = 0\} \subset \mathbb{P}^{2M-1}_u$ is cut out by $a$ homogeneous equations in $\mathbb{P}^{2M-1}$, $Z_0$ is necessarily nonempty on every $X$, and every irreducible component $Z' \subseteq Z_0$ satisfies $\dim Z' \ge 2M - 1 - a \ge 0$ by Krull's principal ideal theorem. Because each $Q_\alpha$ has no $u \cdot z$ cross terms and each $F_\beta$ is linear plus cubic in $z$, we have $F_\beta|_{Z'} \equiv 0$, $\partial_z Q_\alpha|_{Z'} \equiv 0$, and $\partial_u F_\beta|_{Z'} \equiv 0$. Thus along $Z'$, the Jacobian matrix of $(Q_1,\dots,Q_a,F_1,\dots,F_b)$ is block-diagonal:
$$\operatorname{Jac}(Q, F)\big|_{Z'} = \begin{pmatrix} \partial_u Q|_{Z'} & 0 \\ 0 & \partial_z F|_{Z'} \end{pmatrix}.$$
Smoothness of $X$ along $Z'$ requires both (i) $\operatorname{rk}(\partial_u Q) = a$ everywhere on $Z'$ (so $Z_0$ is automatically smooth of pure dimension $2M - 1 - a$), and (ii) the vector-bundle morphism
$$\partial_z F|_{Z'} \colon \mathcal{O}_{Z'}^{\oplus n_z} \longrightarrow \mathcal{O}_{Z'}(2)^{\oplus b}$$
has full rank $b$ everywhere on $Z'$, i.e., its degeneracy locus $D_{b-1}(\partial_z F|_{Z'})$ is empty. Since $\mathcal{H}om(\mathcal{O}_{Z'}^{\oplus n_z}, \mathcal{O}_{Z'}(2)^{\oplus b}) \cong \mathcal{O}_{Z'}(2)^{\oplus b n_z}$ is an **ample** vector bundle on the projective variety $Z'$, the Fulton--Lazarsfeld nonemptiness theorem [10] states that $D_{b-1}(\partial_z F|_{Z'}) \neq \emptyset$ whenever $\dim Z' \ge (n_z - (b-1))(b - (b-1)) = n_z - b + 1$. Smoothness of $X$ therefore forces
$$2M - 1 - a \le n_z - b.$$
Substituting $a = 2p + 1 - 2b$ and $n_z = 4p + 2 - b - 2M$ gives $2M - 2p + 2b - 2 \le 4p + 2 - 2b - 2M$, i.e., $4M \le 6p + 4 - 4b$, or equivalently
$$M \le \left\lfloor \frac{3p}{2} \right\rfloor + 1 - b.$$

**Step 4 (Exact classification across all $p \ge 2$).**
Substituting $M \le \lfloor 3p/2 \rfloor + 1 - b$ and $r \le M$ into $\dim \widetilde{S}_T \ge 6p + 1 - 2b - 3M - \mathbf{1}_{r\text{ even}}$:

- If $p = 2m$ ($m \ge 1$), then $M \le 3m + 1 - b$, so
  $$\dim \widetilde{S}_T \ge 12m + 1 - 2b - 3(3m + 1 - b) - \mathbf{1}_{r\text{ even}} = 3m + b - 2 - \mathbf{1}_{r\text{ even}}.$$
  For $m \ge 2$ ($p \ge 4$), this is $\ge 6 + 1 - 2 - 1 = 4$.
- If $p = 2m + 1$ ($m \ge 1$, i.e. $p \ge 3$ odd), then $\lfloor 3p/2 \rfloor = 3m + 1$ and $M \le 3m + 2 - b$, so
  $$\dim \widetilde{S}_T \ge 12m + 7 - 2b - 3(3m + 2 - b) - \mathbf{1}_{r\text{ even}} = 3m + b + 1 - \mathbf{1}_{r\text{ even}} \ge 3 + 1 + 1 - 1 = 4.$$

Hence $\dim \widetilde{S}_T \ge 4$ for every $p \ge 3$. When $p = 2$ ($m = 1$), the condition $a = 5 - 2b \ge 0$ restricts $b \in \{1, 2\}$:

1. **$b = 1, a = 3$ (ambient $(2,2,2,3) \subset \mathbb{P}^8$):** $M \le 3$, and $\dim \widetilde{S}_T = 11 - 2M - r - \mathbf{1}_{r\text{ even}} \le 2$ forces $M = 3$ and $r \in \{2, 3\}$ (both giving $\dim \widetilde{S}_T = 2$). The even-block partitions of $2M = 6$ with $k \ge 2$ blocks are precisely $(2,2,2)$ ($r = 3$, $1$ character; $r = 2$, $3$ characters) and $(4,2)$ ($r = 2$, $1$ character). The single-block partition $(6)$ has only $r = 1$ ($\dim \widetilde{S}_T = 4$).
2. **$b = 2, a = 1$ (ambient $(2,3,3) \subset \mathbb{P}^7$):** $M \le 2$, and $\dim \widetilde{S}_T = 9 - 2M - r - \mathbf{1}_{r\text{ even}} \le 2$ forces $M = 2$ and $r = 2$ ($\dim \widetilde{S}_T = 2$). The unique even-block partition of $2M = 4$ with $k \ge 2$ blocks is $(2,2)$ ($r = 2$, $1$ character); partition $(4)$ has only $r = 1$ ($\dim \widetilde{S}_T = 4$).

This completes the proof of Theorem A. Every inequality above is additionally verified symbolically over $\mathbb{Z}_{\ge 0}$ and exhaustively for $2 \le p \le 14$ in `verify_233_ivhs_and_classification.py`. $\square$

---

## 3. Equivariant Hodge Splittings and Blowup Cohomology

For any smooth complete intersection $X = (d_1,\dots,d_c) \subset \mathbb{P}^N$ carrying a finite diagonal or signed-permutation group $G \subset \operatorname{Aut}(X)$, the equivariant Euler characteristics $\chi(X, \Omega^q_X)(g) = \sum_{s=0}^4 (-1)^s \operatorname{Tr}(g | H^s(X, \Omega^q_X))$ are determined exactly by the ambient Euler sequence, conormal sequence, and Koszul resolution of $\mathcal{O}_X$, with $h^{4,0}(X)(g) = \det(g|_{\mathbb{C}^{N+1}}) \cdot \det(g|_{\bigoplus \mathcal{O}(d_\alpha)})^{-1}$. Subtracting the trivial hyperplane class in $H^{2,2}(X)$ yields the exact primitive traces and character multiplicities below (certified in `verify_2223_hodge_and_geometry.py`, `verify_233_hodge_and_geometry.py`, and `verify_233_ivhs_and_classification.py`).

### 3.1. Twin #1: $(2,2,2,3) \subset \mathbb{P}^8$ (Partitions $(2,2,2)$, $B_3$, and $(4,2)$)

A smooth $(2,2,2,3) \subset \mathbb{P}^8$ has primitive middle Hodge numbers $(1, 183, 779, 183, 1)$, hence $h^{2,2}(X) = 780$ and $b_4(X) = 1148$.

- **Partition $(2,2,2)$ ($G = (\mathbb{Z}/2)^3$, $43$ moduli):** Every $g \in G$ negates an even number of coordinates ($0, 2, 4,$ or $6$) and fixes $z_0, z_1, z_2$, so $G$ has zero pseudoreflections and $\operatorname{Tr}(g | H^{4,0}) = 1$ for all $g \in G$. Grouping the $8$ characters by weight $w = |T| \in \{0, 1, 2, 3\}$:

| Weight $w$ | Count | Primitive Hodge vector | Dim per sector | Total dim | $H^2(Z_0)_{\mathrm{prim}}$ |
|---|---|---|---|---|---|
| $0$ | $1$ | $(1, 43, 147, 43, 1)$ | $235$ | $235$ | $9$ |
| $1$ | $3$ | $(0, 28, 108, 28, 0)$ | $164$ | $492$ | $0$ |
| $2$ | $3$ | $(0, 16, 84, 16, 0)$ | $116$ | $348$ | $4$ |
| $3$ | $1$ | $(0, 8, 56, 8, 0)$ | $72$ | $72$ | $0$ |
| **Sum** | **$8$** | **$(1, 183, 779, 183, 1)$** | — | **$1147$** | **$21$** |

  Here $Z_0 = (2,2,2) \subset \mathbb{P}^5_u$ is a smooth K3 surface ($e(Z_0) = 24$, $b_2^{\mathrm{prim}}(Z_0) = 21$). On $\mathbb{P}^5_u$, the triple flip $\sigma_0\sigma_1\sigma_2 = (-1^6)$ acts as the identity (trace $21$ on $H^2_{\mathrm{prim}}(Z_0)$), while any single or double block flip fixes $8$ points in $\mathbb{P}^3$ and none in $\mathbb{P}^1$, hence acts as a symplectic Nikulin involution with trace $8 - 3 = 5$ on $H^2_{\mathrm{prim}}(Z_0)$. Character inversion yields the primitive blowup dimensions $(9, 0, 4, 0)$ by weight; in particular, the weight-$3$ sector has **zero** blowup contamination ($H^2(Z_0)_{(-,-,-)} = 0$), and each weight-$2$ sector absorbs a $4$-dimensional pure $(1,1)$ K3 summand (giving $116 + 4 = 120$ dimensions in $H^4(\widetilde{X}_4)_{\chi}$).

- **$B_3 = (\mathbb{Z}/2)^3 \rtimes S_3$ subfamily (order $48$, $9$ moduli):** Permuting the three $(u_{2i}, u_{2i+1}; z_i)$ pairs and the three quadrics $Q_0, Q_1, Q_2$ simultaneously yields $\det_V = \det_W$ on every conjugacy class, so $B_3$ still has **zero pseudoreflections** and $\operatorname{Tr}(g | H^{4,0}) = 1$ for all $48$ elements ($10$ conjugacy classes). Its $10$ irreducible representations decompose $H^4_{\mathrm{prim}}(X_4)$ as:

| $B_3$-irrep | Dim | Primitive Hodge vector | $B_3$-irrep | Dim | Primitive Hodge vector |
|---|---|---|---|---|---|
| $(0, \mathrm{triv})$ | $1$ | $(1, 9, 34, 9, 1)$ | $(2, \mathrm{triv})$ | $3$ | $(0, 10, 47, 10, 0)$ |
| $(0, \mathrm{sgn})$ | $1$ | $(0, 6, 17, 6, 0)$ | $(2, \mathrm{sgn})$ | $3$ | $(0, 6, 37, 6, 0)$ |
| $(0, \mathrm{std}_2)$ | $2$ | $(0, 14, 48, 14, 0)$ | $(3, \mathrm{triv})$ | $1$ | $(0, 4, 12, 4, 0)$ |
| $(1, \mathrm{triv})$ | $3$ | $(0, 16, 58, 16, 0)$ | **$(3, \mathrm{sgn})$** | **$1$** | **$(0, 0, 8, 0, 0)$** |
| $(1, \mathrm{sgn})$ | $3$ | $(0, 12, 50, 12, 0)$ | $(3, \mathrm{std}_2)$ | $2$ | $(0, 2, 18, 2, 0)$ |

  In particular, $(3, \mathrm{sgn})$ is an **$8$-dimensional forced pure-$(2,2)$ space** inside the weight-$3$ sector. (Notice also that the $32$-element even-sign diagonal group splits the weight-$3$ sector further into four $18$-dimensional sectors $(0,2,14,2,0)$, verified in `verify_2223_ivhs_and_gram.py`.)

- **Partition $(4,2)$ ($G = (\mathbb{Z}/2)^2$, $59$ moduli):** Merging the first two blocks into $u = (u_0,u_1,u_2,u_3)$ (sign $s_1$) and $v = (u_4,u_5)$ (sign $s_2$) yields a $4$-element group with zero pseudoreflections and $h^{4,0}(X_4/K) = 1$ for all $K \le (\mathbb{Z}/2)^2$. Its primitive Hodge sectors are:
  $$(+1,+1) = (1, 59, 231, 59, 1), \quad (-1,+1) = (0, 56, 216, 56, 0),$$
  $$(+1,-1) = (0, 36, 164, 36, 0), \quad (-1,-1) = (0, 32, 168, 32, 0).$$
  On $Z_0 = (2,2,2) \subset \mathbb{P}^5_{(u,v)}$, the product $\sigma_1\sigma_2$ acts as $-I_6 = \mathrm{id}_{\mathbb{P}^5}$, while $\sigma_1 \sim \sigma_2$ fixes the $8$ points $\{v = 0\} \cap Z_0 \subset \mathbb{P}^3_u$ ($\{u = 0\} \cap Z_0 = \emptyset$) and has $\det(\sigma_1) = (-1)^4 = +1$, hence is a symplectic Nikulin involution on the K3 surface $Z_0$. By the Lefschetz fixed-point formula, $\operatorname{Tr}(\sigma_1 | H^2(Z_0)) = 8 - 2 = 6$, so $\dim H^2(Z_0)_{(-,-)} = (22 - 6)/2 = 8$ (pure $(1,1)$), giving $\dim H^4(\widetilde{X}_4)_{(-,-)} = 232 + 8 = 240$.

### 3.2. Twin #2: $(2,3,3) \subset \mathbb{P}^7$ (Partition $(2,2)$, $68$ Moduli)

A smooth $(2,3,3) \subset \mathbb{P}^7$ has primitive middle Hodge numbers $(1, 192, 815, 192, 1)$. Under the block-sign action $G = (\mathbb{Z}/2)^2$ on $(u_0,u_1; u_2,u_3; z_0,z_1,z_2,z_3)$ with signs $(s_1,s_1,s_2,s_2,1,1,1,1)$, every element negates $0, 2,$ or $4$ coordinates (zero pseudoreflections) and fixes $H^{4,0}(X_4)$ trivially. Its four primitive Hodge sectors are:
$$(+1,+1) = (1, 68, 255, 68, 1), \qquad (+1,-1) = (-1,+1) = (0, 48, 200, 48, 0), \qquad (-1,-1) = (0, 28, 160, 28, 0).$$
Here $Z_0 = \{Q(u,0) = 0\} \subset \mathbb{P}^3_u$ is a smooth quadric surface $\mathbb{P}^1 \times \mathbb{P}^1$. Each block flip $\sigma_1, \sigma_2$ has determinant $(-1)^2 = +1$ in $\mathrm{O}(4)$, hence lies in the connected group $\mathrm{SO}(4)$ and preserves both rulings of $Z_0$; therefore $G$ acts **trivially** on $H^2(Z_0, \mathbb{Q})$, giving **zero blowup contamination**:
$$H^2(Z_0, \mathbb{Q})_{(-,-)} = 0, \qquad H^4(\widetilde{X}_4, \mathbb{Q})_{(-,-)} = H^4(X_4, \mathbb{Q})_{(-,-)} \quad (\dim = 216).$$

---

## 4. Universal Generic Smoothness, Leray--Koszul Cohomology, and Surface Invariants

### 4.1. Unified Global-Generation Generic Smoothness

In all three maximal realizations of Theorem A, the Cayley parameter space $\mathbb{P}(E)$ is a smooth $5$-fold:
- For $(2,2,2,3) \subset \mathbb{P}^8$, $E = \mathcal{O}_{\mathbb{P}^2}^{\oplus 3} \oplus \mathcal{O}_{\mathbb{P}^2}(-1)$ and $E^\vee = \mathcal{O}_{\mathbb{P}^2}^{\oplus 3} \oplus \mathcal{O}_{\mathbb{P}^2}(1)$ is **globally generated**;
- For $(2,3,3) \subset \mathbb{P}^7$, $E = \mathcal{O}_{\mathbb{P}^3} \oplus \mathcal{O}_{\mathbb{P}^3}(-1)^{\oplus 2}$ and $E^\vee = \mathcal{O}_{\mathbb{P}^3} \oplus \mathcal{O}_{\mathbb{P}^3}(1)^{\oplus 2}$ is **globally generated**.

Consequently, both $\mathcal{O}_{\mathbb{P}(E)}(1)$ and $\mathcal{O}_{\mathbb{P}(E)}(1) \otimes \pi_E^*\mathcal{O}(2)$ are globally generated on $\mathbb{P}(E)$. Moreover, as the coefficients of the $G$-invariant complete intersection $(Q_1,\dots,Q_a,F_1,\dots,F_b)$ vary over the full affine coefficient space $W$, the block-diagonal Cayley data $(M_1,\dots,M_k, L_t)$ sweep out the **complete** space of global sections $W = H^0(\mathbb{P}(E), \mathcal{W})$ of the globally generated vector bundle
$$\mathcal{W} := \bigoplus_{i=1}^k \!\left(\operatorname{Sym}^2(\mathbb{C}^{2m_i}) \otimes \mathcal{O}_{\mathbb{P}(E)}(1)\right) \oplus \!\left(\mathcal{O}_{\mathbb{P}(E)}(1) \otimes \pi_E^*\mathcal{O}(2)\right).$$

**Proposition 4.1 (Simultaneous Stratum Transversality).**
*For a general $G$-invariant complete intersection $(Q, F) \in W$ in any of the three maximal realizations of Theorem A, the section $s = (M_1,\dots,M_k, L_t) \colon \mathbb{P}(E) \to \mathcal{W}$ is simultaneously transverse to every rank stratum $\mathcal{Z}_{r_1,\dots,r_k,r_L} \subset \mathcal{W}$ (of codimension $\sum_{i=1}^k \binom{2m_i - r_i + 1}{2} + (1 - r_L)$).*

*Proof.* Because $\mathcal{W}$ is globally generated by $W$, the evaluation morphism $\mathrm{ev} \colon W \times \mathbb{P}(E) \to \mathcal{W}$ is a surjective morphism of vector bundles over $\mathbb{P}(E)$, hence smooth. For each rank tuple $\mathbf{r} = (r_1,\dots,r_k,r_L)$, the locus $\mathcal{Z}_{\mathbf{r}} \subset \mathcal{W}$ is a smooth locally closed subvariety of codimension $c(\mathbf{r}) = \sum_{i=1}^k \binom{2m_i - r_i + 1}{2} + (1 - r_L)$, so $\mathcal{U}_{\mathbf{r}} := \mathrm{ev}^{-1}(\mathcal{Z}_{\mathbf{r}}) \subset W \times \mathbb{P}(E)$ is smooth of codimension $c(\mathbf{r})$. By generic smoothness in characteristic zero [12, Ch. III, Cor. 10.7], there is a nonempty Zariski-open subset $W^\circ \subset W$ over which $\mathrm{pr}_1 \colon \mathcal{U}_{\mathbf{r}} \to W$ is smooth for every tuple $\mathbf{r}$. Smoothness of $\mathrm{pr}_1|_{\mathcal{U}_{\mathbf{r}}}$ at $(s, p)$ is equivalent to surjectivity of $T_{(s,p)}\mathcal{U}_{\mathbf{r}} \to T_s W$, i.e., transversality of $s(\mathbb{P}(E))$ to $\mathcal{Z}_{\mathbf{r}}$ at $p$. Intersecting the finitely many nonempty open subsets yields $W^\circ$. $\square$

Evaluating $c(\mathbf{r})$ against $\dim \mathbb{P}(E) = 5$ immediately classifies all singular and branch strata of a general member in all three realizations:

1. **$(2,2,2)$-block $(2,2,2,3)$, weight $3$ ($\widetilde{S}^{(3)} = \{\det M_0 = \det M_1 = \det M_2 = 0\}$):** smooth away from the $c = 5$ stratum where one $M_i = 0$ ($r_i = 0$, other two $r_j = 1$, $r_L = 1$); smooth branch curve $B = \{L_t = 0\} \cap \widetilde{S}^{(3)}$ ($c = 4$) disjoint from all nodes; all higher strata have $c \ge 6 > 5$, hence are empty. Near each node, $\det M_i = ab - c^2 = 0$ in local coordinates transverse to $\det M_j = \det M_k = 0$, giving ordinary $A_1$-nodes.
2. **$(2,2,2)$-block $(2,2,2,3)$, weight $2$ ($\widetilde{S}^{(2)}_{01} = \{L_t = \det M_0 = \det M_1 = 0\}$):** smooth away from the $c = 5$ nodes ($r_0 = 0, r_1 = 1, r_2 = 2, r_L = 0$ or $r_0 = 1, r_1 = 0, r_2 = 2, r_L = 0$); smooth branch curve $B = \{\det M_2 = 0\} \cap \widetilde{S}^{(2)}_{01}$ ($c = 4$) disjoint from all nodes; all higher strata empty ($c \ge 6$).
3. **$(4,2)$-block $(2,2,2,3)$, $(-,-)$ ($\widetilde{S}_{(4,2)} = \{L_t = \det M_4 = \det M_2 = 0\}$):** smooth away from the two disjoint $c = 5$ node strata: Type I ($r_4 = 2, r_2 = 1, r_L = 0$, where locally $M_4 = \begin{pmatrix} I_2 + P & R \\ R^T & S \end{pmatrix}$ with $S = \begin{pmatrix} a & c \\ c & b \end{pmatrix}$ normal to $\Sigma_2$, so by the Schur complement $\det M_4 = \det(I_2+P)\det(S - R^T(I_2+P)^{-1}R) = ab - c^2 + O(3)$ gives an ordinary $A_1$-node on the smooth threefold $\{\det M_2 = L_t = 0\}$) and Type II ($r_4 = 3, r_2 = 0, r_L = 0$, ordinary $A_1$-node). **No curve branch locus exists ($B = \emptyset$):** dropping rank further requires $c \ge 5$! All higher strata ($r_4 \le 1$ has $c \ge 6$; $r_4 = 2, r_2 = 0$ has $c = 7$) are empty.
4. **$(2,2)$-block $(2,3,3)$, $(-,-)$ ($\widetilde{S}_{(2,2)} = \{L_t = \det M_1 = \det M_2 = 0\}$):** smooth away from the $c = 5$ nodes ($r_1 = 0, r_2 = 1, r_L = 0$ or $r_1 = 1, r_2 = 0, r_L = 0$); **no curve branch locus ($B = \emptyset$)**; all higher strata ($r_1 = r_2 = 0$, $c = 7$) are empty.

### 4.2. Leray--Koszul Irreducibility and Exact Surface Invariants

Let $h = \pi_E^* c_1(\mathcal{O}(1))$ and $\xi = c_1(\mathcal{O}_{\mathbb{P}(E)}(1))$ be the Chow generators of $\mathbb{P}(E)$. For $(2,2,2,3)$ ($\mathbb{P}^2$ base, $E = \mathcal{O}^3 \oplus \mathcal{O}(-1)$), $\xi^4 = h\xi^3$ and pushforward sends $\xi^3, \xi^4, \xi^5 \mapsto 1, h, h^2$; for $(2,3,3)$ ($\mathbb{P}^3$ base, $E = \mathcal{O} \oplus \mathcal{O}(-1)^2$), $\xi^3 - 2h\xi^2 + h^2\xi = 0$ and $\int \xi^{2+k} h^{3-k} = k + 1$ ($0 \le k \le 3$).

**Proposition 4.2 (Exact Cohomology and Irreducibility of All Four Surfaces).**
*For a general member in all four surface realizations, $\widetilde{S} \subset \mathbb{P}(E)$ is an irreducible normal surface with $h^0(\mathcal{O}_{\widetilde{S}}) = 1$, $q(\widetilde{S}) = h^1(\mathcal{O}_{\widetilde{S}}) = 0$, and $p_g(\widetilde{S}) = h^2(\mathcal{O}_{\widetilde{S}})$ matching the table below; its minimal resolution $\widetilde{S}_{\mathrm{res}}$ and double cover $\widehat{S} \to \widetilde{S}_{\mathrm{res}}$ are smooth, irreducible, and connected, with exact double-cover invariants matching $H^4(\widetilde{X}_4)_\chi$:*

| Realization | Divisors in $\mathbb{P}(E)$ | Leray $H^5$ $(s=2,3)$ | $(h^0, q, p_g, \chi)$ | $c_1^2, e_{\mathrm{sm}}$ | Nodes $\Sigma$ | Branch $B$ | $(p_g^-, e^-)$ |
|---|---|---|---|---|---|---|---|
| $(2,2,2,3)$ wt $3$ | $(2\xi)^3$ | $(0, 1)$ | $(1, 0, 1, 2)$ | $0,\; 24$ | $12$ ($4\times 3$) | $g = 37$ | $(8,\; 72)$ |
| $(2,2,2,3)$ wt $2$ | $(2h+\xi, 2\xi, 2\xi)$ | $(0, 6)$ | $(1, 0, 6, 7)$ | $12,\; 72$ | $12$ ($6\times 2$) | $g = 37$ | $(16,\; 120)$ |
| $(2,2,2,3)$ $(4,2)$ | $(2h+\xi, 4\xi, 2\xi)$ | $(7, 56)$ | $(1, 0, 49, 50)$ | $216,\; 384$ | $72$ ($60+12$) | $B = \emptyset$ | $(32,\; 240)$ |
| $(2,3,3)$ $(-,-)$ | $(2h+\xi, 2\xi, 2\xi)$ | $(2, 39)$ | $(1, 0, 37, 38)$ | $160,\; 296$ | $40$ ($20+20$) | $B = \emptyset$ | $(28,\; 216)$ |

*Proof.* Each $\widetilde{S}$ is a complete intersection of $3$ divisors of bidegrees $(a_j, b_j)$ in the smooth $5$-fold $\mathbb{P}(E)$. For any line bundle $\mathcal{O}_{\mathbb{P}(E)}(-a) \otimes \pi_E^*\mathcal{O}(-b)$ with $a \ge 0, b \ge 0$, the relative Leray spectral sequence for $\pi_E \colon \mathbb{P}(E) \to \mathbb{P}^n$ ($n \in \{2, 3\}$, $\operatorname{rk} E = r_E = 6 - n$) has $R^i\pi_{E,*}\mathcal{O}(-a) = 0$ for all $i \notin \{0, r_E - 1\}$; moreover $R^0 = 0$ when $a > 0$, while for $a \ge r_E$, $R^{r_E-1}\pi_{E,*}\mathcal{O}(-a) \cong \operatorname{Sym}^{a-r_E}(E) \otimes \det(E)$, a direct sum of line bundles $\mathcal{O}_{\mathbb{P}^n}(-t)$ whose cohomology on $\mathbb{P}^n$ vanishes outside degree $n$, where $h^n(\mathcal{O}_{\mathbb{P}^n}(-t)) = \binom{t-1}{n}$ for $t > n$. Thus in the Koszul complex $0 \to \mathcal{K}_3 \to \mathcal{K}_2 \to \mathcal{K}_1 \to \mathcal{O}_{\mathbb{P}(E)} \to \mathcal{O}_{\widetilde{S}} \to 0$, every term $\mathcal{K}_s$ ($s = 1, 2, 3$) has cohomology **strictly concentrated in top degree $q = n + r_E - 1 = 5$**, with $H^*(\mathcal{K}_1) = 0$ identically in all four cases! Chasing the Koszul spectral sequence therefore yields $H^0(\mathcal{O}_{\widetilde{S}}) = H^0(\mathcal{O}_{\mathbb{P}(E)}) = \mathbb{C}$, $H^1(\mathcal{O}_{\widetilde{S}}) = 0$, and $0 \to H^2(\mathcal{O}_{\widetilde{S}}) \to H^5(\mathcal{K}_3) \to H^5(\mathcal{K}_2) \to H^3(\mathcal{O}_{\widetilde{S}}) = 0$, giving $p_g = h^5(\mathcal{K}_3) - h^5(\mathcal{K}_2)$ verbatim as tabulated (`verify_233_ivhs_and_classification.py`).

Since $\widetilde{S}$ is a complete intersection smooth in codimension $1$ (Proposition 4.1), it is normal; $h^0(\mathcal{O}_{\widetilde{S}}) = 1$ implies $\widetilde{S}$ is connected, hence **irreducible**. Its $A_1$-node counts are $\int 3\xi^3(2\xi)^2 = 12$ (weight $3$), $\int 2\xi^3(2h+\xi)(2\xi) = 12$ (weight $2$), $\int 2\xi^3(2h+\xi)(2\xi) = 40$ on $(2,3,3)$, and for $(4,2)$: $\int 10\xi^3(2h+\xi)(2\xi) = 60$ (via the Harris--Tu symmetric corank-$2$ class $10\xi^3$ for a $4\times 4$ symmetric bundle with entries in $\mathcal{O}(\xi)$ [11], where $\binom{4}{2}\binom{5}{1}/(\binom{1}{0}\binom{3}{1}) = 10$) plus $\int \xi^3(2h+\xi)(4\xi) = 12$, totaling $72$. Around every $A_1$-node $ab - c^2 = 0$, the local quadric discriminant is $a$ (or $b$), which has odd valuation $v_{E_i}(a) = 1$ along the exceptional $(-2)$-curve $E_i \subset \widetilde{S}_{\mathrm{res}}$; thus the double cover $\nu \colon \widehat{S} \to \widetilde{S}_{\mathrm{res}}$ is ramified along $B + \sum_{i=1}^N E_i = 2\mathcal{L}$ (with $B = \emptyset$ for $(4,2)$ and $(2,3,3)$). Because $N \ge 12 > 0$, the ramification divisor is nonempty, so $\widehat{S}$ is smooth and connected (irreducible).

For the Euler-characteristic and geometric-genus formulas, note that acquiring $N$ ordinary $A_1$-nodes lowers the topological Euler characteristic of the singular surface to $e(\widetilde{S}) = e_{\mathrm{sm}} - N$ (each vanishing $S^2$ contracts to a point), and minimally resolving each $A_1$-node replaces the point by $E_i \cong \mathbb{P}^1$ ($\Delta e = +1$), restoring $e(\widetilde{S}_{\mathrm{res}}) = e_{\mathrm{sm}}$. For the double cover $\nu \colon \widehat{S} \to \widetilde{S}_{\mathrm{res}}$ branched along the smooth disjoint divisor $D = B \sqcup \bigsqcup_{i=1}^N E_i$, we have $e(\widehat{S}) = 2e(\widetilde{S}_{\mathrm{res}}) - e(D) = 2e_{\mathrm{sm}} - e(B) - 2N$, hence the anti-invariant Euler characteristic is
$$e^- := e(\widehat{S}) - e(\widetilde{S}_{\mathrm{res}}) = e_{\mathrm{sm}} - e(B) - 2N.$$
Since $q(\widehat{S})^- = 0$ (proved non-circularly from Lemma 5.1 and Proposition 5.2(3) below, since $H^{D_{\mathcal{Q}}-1}(\mathcal{Q}, \mathbb{Q})_\chi = 0$ implies $H^1(\widehat{S}, \mathbb{Q})^- = 0$, while Proposition 5.2 uses only $h^0(\mathcal{O}_{\widetilde{S}}) = 1$ and $N \ge 12$), we obtain $p_g^- = \chi(\mathcal{O}_{\widetilde{S}_{\mathrm{res}}}(-\mathcal{L})) = \chi(\mathcal{O}_{\widetilde{S}}(-\tfrac{1}{2}B)) - \tfrac{1}{4}N$ (using $(-\tfrac{1}{2}E_i)^2 = -\tfrac{1}{2}$ and $K_{\widetilde{S}_{\mathrm{res}}}\cdot E_i = 0$ in Riemann--Roch). All four pairs $(p_g^-, e^-)$ match $(8, 72)$, $(16, 120)$, $(32, 240)$, and $(28, 216)$ identically (`verify_2223_hodge_and_geometry.py`, `verify_233_hodge_and_geometry.py`, `verify_233_ivhs_and_classification.py`). $\square$

### 4.3. Explicit Finite-Field Certificates of Smoothness

To certify unconditionally that the smooth loci $U_{\mathrm{sm}}$ are nonempty in characteristic $0$ (and to supply explicit smooth basepoints for Sections 6--7), we certify explicit integer complete intersections over $\overline{\mathbb{F}}_{101}$ (lifting to smoothness over $\mathbb{Q}$ and $\mathbb{C}$):

1. **$(2,2,2,3) \subset \mathbb{P}^8$ ($B_3$ and $(\mathbb{Z}/2)^3$ witnesses):** For $c = (c_0, c_1, c_2) \in \{(1,1,1), (1,3,7)\}$, define
   $$Q_i(u, z) = \sum_{j=0}^5 u_j^2 + u_{2i}^2 + 2u_{2i+1}^2 + \sum_{k=0}^2 z_k^2 + 3z_i^2 \quad (i = 0,1,2), \qquad F_3(u, z) = \sum_{k=0}^2 \bigl(c_k z_k^3 + 2z_k u_{2k} u_{2k+1}\bigr).$$
   Factoring the critical gradient equations $\partial_{u,z}(\sum \lambda_i Q_i + \lambda_3 F_3) = 0$ exhaustively into case $A$ ($\lambda_3 = 0$, $27$ chart unit ideals), case $B_1$ (a zero block, $24$ unit ideals), and case $B_2$ (all $5^3 - 1$ block-state patterns: $34$ $S_3$-orbits for $c = (1,1,1)$ and $124$ strata for $c = (1,3,7)$) certifies **global projective smoothness over $\overline{\mathbb{F}}_{101}$** for both witnesses (`verify_2223_hodge_and_geometry.py`). The same script certifies smooth $Z_0$, empty $U_0$, smooth fiber surface $S_z = (2,2,2,2) \subset \mathbb{P}^6$ at $z = (1,2,3)$, and all $12$ reduced $A_1$-nodes (disjoint from $B$ for $c = (1,3,7)$ in weights $3$ and $2$; $6$ on $B$ and $6$ disjoint for $c = (1,1,1)$).
2. **$(4,2)$-block $(2,2,2,3)$ witness:** Since $(2,2,2) \subset (4,2)$, the smooth witness above already proves $U_{\mathrm{sm}} \neq \emptyset$ for $(4,2)$; additionally, `verify_233_ivhs_and_classification.py` certifies over $\overline{\mathbb{F}}_{101}$ an explicit $(4,2)$-block witness with $12$ reduced transverse rank-$0$ nodes of $M_2$ at which $\operatorname{rk} M_4 = 3$.
3. **$(2,3,3) \subset \mathbb{P}^7$ witnesses:** On the sparse witness with parameters $(q_i, f_i, g_i, h_i) = ((1,2,3,4), (2,3,5,7), (3,5,7,11), (11,13,17,19))$,
   $$Q = \sum_{i=0}^3 (u_i^2 + q_i z_i^2), \qquad F = \sum_{i=0}^3 (u_i^2 z_i + f_i z_i^3), \qquad G = \sum_{i=0}^3 (g_i u_i^2 z_i + h_i z_i^3),$$
   exhaustive $3^4 - 1 = 80$ coordinate-state elimination over $\overline{\mathbb{F}}_{101}$ certifies global projective smoothness of $X_4$ and $Z_0$, and an invertible $\mathrm{GL}_2 \times \mathrm{GL}_2 \times \mathrm{GL}_4$ coordinate change produces an equivalent globally smooth **dense $104$-monomial** witness (`(16, 44, 44)` nonzero invariant monomials, `verify_233_ivhs_and_classification.py`). Independently, `verify_233_hodge_and_geometry.py` certifies an explicit non-diagonal $(2,3,3)$ witness over $\overline{\mathbb{F}}_{101}$ with all $40$ ($20 + 20$) reduced disjoint $A_1$-nodes of local form $ab - c^2 = 0$, smooth $Z_0$ and $X_4$ along $Z_0$, and a smooth genus-$5$ fiber $C_z = (2,2,2) \subset \mathbb{P}^4$ at $z = (1,2,3,4)$.

---

## 5. Cayley Localization, Explicit Curve Cylinders, and Arbitrary-Smooth-Member Specialization (Proof of Theorem B)

We prove Theorem B in four completely self-contained steps covering all three maximal realizations uniformly.

### 5.1. Smooth Cayley Quadric Bundle and Exact Excision Isomorphism

Let $X_4$ be a generic smooth member of any of our three realizations (satisfying Proposition 4.1), with smooth base locus $Z_0 = X_4 \cap \{z = 0\}$ and blowup $\sigma \colon \widetilde{X}_4 = \operatorname{Bl}_{Z_0}(X_4) \to X_4$. Let $Y := \operatorname{Bl}_{\mathbb{P}^{2M-1}_u}(\mathbb{P}^N)$ ($N = 8, M = 3$ for $(2,2,2,3)$; $N = 7, M = 2$ for $(2,3,3)$) and let $U := Y \setminus \widetilde{X}_4$. Denote $m := a + b$ ($m = 4$ for $(2,2,2,3)$, $m = 3$ for $(2,3,3)$), so $\pi_E \colon \mathbb{P}(E) \to \mathbb{P}^{n_z-1}_z$ is a $\mathbb{P}^{m-1}$-bundle of dimension $5$, the fiber product $\mathcal{P}_{\mathrm{amb}} := Y \times_{\mathbb{P}^{n_z-1}_z} \mathbb{P}(E)$ is a smooth $\mathbb{P}^{2M}$-bundle over $\mathbb{P}(E)$ of dimension $5 + 2M$, and the Cayley quadric bundle $\mathcal{Q} \subset \mathcal{P}_{\mathrm{amb}}$ has dimension
$$D_{\mathcal{Q}} := 4 + 2M = \begin{cases} 10 & \text{for } (2,2,2,3), \\ 8 & \text{for } (2,3,3). \end{cases}$$
The incidence subvariety $\mathcal{I} := \widetilde{X}_4 \times_{\mathbb{P}^{n_z-1}_z} \mathbb{P}(E) \hookrightarrow \mathcal{Q}$ is a smooth $\mathbb{P}^{m-1}$-bundle over $\widetilde{X}_4$ of dimension $3 + m$ (codimension $m - 1$ in $\mathcal{Q}$: codim $3$ for $(2,2,2,3)$, codim $2$ for $(2,3,3)$), and its open complement $\mathcal{U} := \mathcal{Q} \setminus \mathcal{I} \to U$ is a Zariski-locally trivial $\mathbb{P}^{m-2}$-bundle.

**Lemma 5.1 (Smoothness of $\mathcal{Q}$, Vanishing in Degree $D_{\mathcal{Q}}-1$, and Exact Cayley Isomorphism).**
*The total space $\mathcal{Q}$ is smooth projective of dimension $D_{\mathcal{Q}}$, and for every nontrivial character $\chi \neq \mathbf{1}$ of $G$, we have $H^{D_{\mathcal{Q}}-1}(\mathcal{Q}, \mathbb{Q})_\chi = 0$, while the correspondence $[\Gamma_{\mathcal{I}}] \in \mathrm{CH}^{D_{\mathcal{Q}} + 1 - m}(\mathcal{Q} \times \widetilde{X}_4)$ induces mutually adjoint isomorphisms of pure Hodge structures:*
$$\Phi_{\mathrm{Cay}} := \mathrm{pr}_{\widetilde{X}_4,*} \circ \iota_{\mathcal{I}}^* \colon H^{D_{\mathcal{Q}}}(\mathcal{Q}, \mathbb{Q})_\chi \xrightarrow{\;\sim\;} H^4(\widetilde{X}_4, \mathbb{Q})_\chi(1 - m),$$
$$\Psi_{\mathrm{Cay}} := \iota_{\mathcal{I},*} \circ \mathrm{pr}_{\widetilde{X}_4}^* \colon H^4(\widetilde{X}_4, \mathbb{Q})_\chi(1 - m) \xrightarrow{\;\sim\;} H^{D_{\mathcal{Q}}}(\mathcal{Q}, \mathbb{Q})_\chi.$$

*Proof.* On $\mathcal{U}$, $\mathcal{Q} \setminus \mathcal{I} \to U$ is a smooth $\mathbb{P}^{m-2}$-bundle over the smooth variety $U$; along $\mathcal{I}$, the vertical differential of the Cayley equation $\sum \lambda_\alpha Q_\alpha + \sum \mu_\beta (F_\beta/w) = 0$ with respect to the $\mathbb{P}^{m-1}$-coordinates $[\lambda : \mu]$ vanishes, while its horizontal differential along $Y$ is $\sum \lambda_\alpha dQ_\alpha + \sum \mu_\beta d(F_\beta/w)$, which is nonzero everywhere on $\mathcal{I}$ because $\widetilde{X}_4$ is a smooth complete intersection in $Y$. Hence $\mathcal{Q}$ is smooth everywhere.

Because $G$ acts linearly on $\mathbb{P}^N$ preserving $\mathbb{P}^{2M-1}_u$, $G$ acts trivially on $H^*(Y, \mathbb{Q})$, so $H^*(Y, \mathbb{Q})_\chi = 0$ for every $\chi \neq \mathbf{1}$. By the Lefschetz hyperplane theorem on $X_4$ and $Z_0$, $H^k(\widetilde{X}_4, \mathbb{Q})_\chi = 0$ for all $k \neq 4$. The compactly supported excision sequence for $\widetilde{X}_4 \hookrightarrow Y$ therefore gives $H^j_c(U, \mathbb{Q})_\chi \cong H^{j-1}(\widetilde{X}_4, \mathbb{Q})_\chi$, which is nonzero **only** at $j = 5$ (and pure of weight $4$). By Leray--Hirsch for the $\mathbb{P}^{m-2}$-bundle $\mathcal{U} \to U$,
$$H^k_c(\mathcal{U}, \mathbb{Q})_\chi \cong \bigoplus_{r=0}^{m-2} H^{k - 2r}_c(U, \mathbb{Q})_\chi(-r)$$
is nonzero only for $k \in \{5, 7, \dots, 2m + 1\}$; in particular, since $D_{\mathcal{Q}} = 2m + 2$ is **even** ($10 = 2(4)+2$ and $8 = 2(3)+2$), we have
$$H^{D_{\mathcal{Q}}}_c(\mathcal{U}, \mathbb{Q})_\chi = H^{D_{\mathcal{Q}} + 1}_c(\mathcal{U}, \mathbb{Q})_\chi = 0,$$
while $H^{D_{\mathcal{Q}} - 1}_c(\mathcal{U}, \mathbb{Q})_\chi = H^{2m+1}_c(\mathcal{U}, \mathbb{Q})_\chi \cong H^4(\widetilde{X}_4, \mathbb{Q})_\chi(2-m)$ is **pure of weight $2m = D_{\mathcal{Q}} - 2$**. In the exact sequence $H^{D_{\mathcal{Q}}-1}_c(\mathcal{U})_\chi \to H^{D_{\mathcal{Q}}-1}(\mathcal{Q})_\chi \to H^{D_{\mathcal{Q}}-1}(\mathcal{I})_\chi$, the right-hand group vanishes (as $\mathcal{I} \to \widetilde{X}_4$ is a $\mathbb{P}^{m-1}$-bundle over $\widetilde{X}_4$ whose $\chi$-cohomology is concentrated in even degree $4$), while the left-hand morphism maps a pure weight-$(D_{\mathcal{Q}}-2)$ Hodge structure into the pure weight-$(D_{\mathcal{Q}}-1)$ cohomology of smooth projective $\mathcal{Q}$, hence vanishes by Deligne strictness [15]; thus $H^{D_{\mathcal{Q}}-1}(\mathcal{Q}, \mathbb{Q})_\chi = 0$. Similarly, in degree $D_{\mathcal{Q}}$, the localization sequence proves $\iota_{\mathcal{I}}^* \colon H^{D_{\mathcal{Q}}}(\mathcal{Q}, \mathbb{Q})_\chi \xrightarrow{\sim} H^{D_{\mathcal{Q}}}(\mathcal{I}, \mathbb{Q})_\chi$ is an isomorphism. By Leray--Hirsch on the $\mathbb{P}^{m-1}$-bundle $\mathcal{I} \to \widetilde{X}_4$ (using $H^k(\widetilde{X}_4)_\chi = 0$ for $k \neq 4$), $H^{D_{\mathcal{Q}}}(\mathcal{I})_\chi = \xi^{m-1} \cdot \mathrm{pr}_{\widetilde{X}_4}^* H^4(\widetilde{X}_4)_\chi(1 - m)$, so $\mathrm{pr}_{\widetilde{X}_4,*} \colon H^{D_{\mathcal{Q}}}(\mathcal{I})_\chi \xrightarrow{\sim} H^4(\widetilde{X}_4)_\chi(1 - m)$ is an isomorphism. Finally, since $\mathcal{Q}$ and $\widetilde{X}_4$ are smooth projective and $\chi = \bar{\chi}$ is real, the Poincaré pairing restricts nondegenerately to the $\chi$-eigenspaces, and $\int_{\mathcal{Q}} \alpha \cup \Psi_{\mathrm{Cay}}(\eta) = \int_{\widetilde{X}_4} \Phi_{\mathrm{Cay}}(\alpha) \cup \eta$; hence $\Psi_{\mathrm{Cay}}$ is the Poincaré-dual adjoint of $\Phi_{\mathrm{Cay}}$, and therefore also an isomorphism. $\square$

### 5.2. Stalk Vanishing and Exact Perverse-Sheaf Equality

Let $\chi = \chi_T$ be one of the surface-localized characters of Theorem A, $\widetilde{S} = \widetilde{S}_T \subset \mathbb{P}(E)$ its nodal localization surface, $\Sigma \subset \widetilde{S}$ its finite $A_1$-node set, $B \subset \widetilde{S}$ its smooth branch curve ($B = \emptyset$ for $(4,2)$ and $(2,3,3)$), and $\widetilde{S}^\circ := \widetilde{S} \setminus (B \cup \Sigma)$ its smooth open locus. Over $\widetilde{S}^\circ$, each fiber $\mathcal{Q}_p \subset \mathbb{P}^{2M}$ is a quadric cone of even rank $R_0 = 2M - 2$ ($R_0 = 4$ for $(2,2,2,3)$, $R_0 = 2$ for $(2,3,3)$) with vertex $V_p \cong \mathbb{P}^2$.

**Proposition 5.2 (Stalk Vanishing and Literal BBDG Equality).**
*Set $d_0 := M + 1$ ($d_0 = 4$ for $(2,2,2,3)$, $d_0 = 3$ for $(2,3,3)$). On $\mathbb{P}(E)$:*

1. *For every point $p \notin \widetilde{S}^\circ$ (including every point of $B$ and every $A_1$-node in $\Sigma$), the fiber cohomology vanishes identically in the $\chi$-eigenspace: $H^k(\mathcal{Q}_p, \mathbb{Q})_\chi = 0$ for all $k \ge 0$.*
2. *For every point $p \in \widetilde{S}^\circ$, $H^k(\mathcal{Q}_p, \mathbb{Q})_\chi = 0$ for all $k \neq 2d_0$, while $H^{2d_0}(\mathcal{Q}_p, \mathbb{Q})_\chi \cong \mathbb{Q}(-d_0)$ is $1$-dimensional, forming a rank-$1$ local system $\mathcal{L}_\chi(-d_0)$ on $\widetilde{S}^\circ$ isomorphic to $(\nu_*\mathbb{Q}_{\widehat{S}^\circ})^-(-d_0)$.*
3. *In $D^b_c(\mathbb{P}(E), \mathbb{Q})$, we have the exact perverse-sheaf equality*
   $$(R\pi_{\mathcal{Q},*}\mathbb{Q}_{\mathcal{Q}}[D_{\mathcal{Q}}])_\chi = \mathrm{IC}_{\widetilde{S}}(\mathcal{L}_\chi(-d_0)) = (R\nu_*\mathbb{Q}_{\widehat{S}}[2])^-(-d_0),$$
   *where $\mathrm{IC}_{\widetilde{S}}(\mathcal{L}_\chi(-d_0))$ is a **simple** perverse sheaf on $\widetilde{S}$.*

*Proof.* Let $p \in \mathbb{P}(E)$ be any point, and let $\mathcal{Q}_p \subset \mathbb{P}^{2M}$ be the fiber quadric of rank $R = \sum_{i=1}^k r_i + r_L$ with vertex $V_p \cong \mathbb{P}^{2M - R}$ over a smooth quadric $Q_{R-2} \subset \mathbb{P}^{R-1}$. Because $G$ acts linearly on $V_p$, $H^*(V_p, \mathbb{Q})_\chi = 0$. The complement $\mathcal{Q}_p \setminus V_p$ is an $\mathbb{A}^{2M - R + 1}$-bundle over $Q_{R-2}$, so the compactly supported excision sequence and Thom isomorphism give
$$H^k(\mathcal{Q}_p, \mathbb{Q})_\chi \cong H^k_c(\mathcal{Q}_p \setminus V_p, \mathbb{Q})_\chi \cong H^{k - 2(2M - R + 1)}(Q_{R-2}, \mathbb{Q})_\chi(-(2M - R + 1)).$$
The primitive cohomology of a smooth quadric $Q_{R-2}$ is zero if $R$ is odd, and $1$-dimensional in middle degree $R - 2$ (pure of Tate twist $-(R/2 - 1)$) spanned by the difference of its two rulings if $R$ is even, on which $G$ acts by the discriminant character $\prod_{i=1}^k \sigma_i^{r_i}$. By Proposition 4.1, every stratum with $c(\mathbf{r}) \ge 6$ is empty; checking all strata with $c(\mathbf{r}) \le 5$ in all three realizations:

- Every point $p \notin \widetilde{S}$ either has $R$ odd or has a block $i \in T$ with $r_i$ even (so $\prod \sigma_i^{r_i} \neq \chi_T$);
- Every point $p \in B$ (when $B \neq \emptyset$ in $(2,2,2)$-block $(2,2,2,3)$) has $R = 3$ (odd!);
- Every $A_1$-node $p \in \Sigma$ has $R = 3$ (for $(2,2,2)$ and $(4,2)$) or $R = 1$ (for $(2,3,3)$) --- in all cases $R$ is **odd**!

This proves (1). Over $p \in \widetilde{S}^\circ$, $R = R_0 = 2M - 2$ is even, $\prod \sigma_i^{r_i} = \chi_T$, and the unique nonzero degree is $k = 2(2M - R_0 + 1) + (R_0 - 2) = 4M - R_0 = 2M + 2 = 2d_0$ ($k = 8$ for $(2,2,2,3)$, $k = 6$ for $(2,3,3)$), with total Tate twist $-(2M - R_0 + 1) - (R_0/2 - 1) = -(2M - R_0/2) = -(M + 1) = -d_0$, proving (2).

For (3), since $\pi_{\mathcal{Q}} \colon \mathcal{Q} \to \mathbb{P}(E)$ is smooth-total-space projective, the BBDG Decomposition Theorem [13] writes $(R\pi_{\mathcal{Q},*}\mathbb{Q}_{\mathcal{Q}}[D_{\mathcal{Q}}])_\chi$ as a direct sum of shifted simple intersection complexes $\mathrm{IC}_Z(\mathcal{M})[s]$. By (1), every stalk outside $\widetilde{S}^\circ$ vanishes, which rules out every summand supported on any proper closed subvariety $Z \subsetneq \widetilde{S}$ (as any nonzero $\mathrm{IC}_Z(\mathcal{M})$ has nonzero stalk on the open smooth locus of $Z$). By (2), on $\widetilde{S}^\circ$ the complex is concentrated in degree $-2$ (since $D_{\mathcal{Q}} - 2d_0 = (4 + 2M) - (2M + 2) = 2$) with cohomology sheaf $\mathcal{L}_\chi(-d_0)$. Thus $(R\pi_{\mathcal{Q},*}\mathbb{Q}_{\mathcal{Q}}[D_{\mathcal{Q}}])_\chi = \mathrm{IC}_{\widetilde{S}}(\mathcal{L}_\chi(-d_0))$. Similarly, for the finite-plus-blowup morphism $\nu \colon \widehat{S} \to \widetilde{S}$, every fiber $\nu^{-1}(p)$ over $p \in B$ is a single fixed point ($\iota$ acts as $+1$, so $H^*(\nu^{-1}(p))^- = 0$), and every fiber over a node $p \in \Sigma$ is a single smooth rational curve $\widehat{E}_p \cong \mathbb{P}^1$ fixed pointwise by $\iota$ ($H^*(\widehat{E}_p)^- = 0$). Applying BBDG to $\nu$ therefore eliminates all skyscraper summands on $B \cup \Sigma$ and yields $(R\nu_*\mathbb{Q}_{\widehat{S}}[2])^-(-d_0) = \mathrm{IC}_{\widetilde{S}}(\mathcal{L}_\chi(-d_0))$. By Proposition 4.2, $\widetilde{S}$ is irreducible and $\mathcal{L}_\chi$ has rank $1$, so $\mathrm{IC}_{\widetilde{S}}(\mathcal{L}_\chi(-d_0))$ is a **simple** perverse sheaf. $\square$

### 5.3. Explicit Canonical Curve Cylinders (Generic Isomorphism)

We now realize the isomorphism $H^{D_{\mathcal{Q}}}(\mathcal{Q}, \mathbb{Q})_\chi \xrightarrow{\sim} H^2(\widehat{S}, \mathbb{Q})^-(-d_0)$ explicitly by canonical algebraic correspondences:

1. **Plücker-Bisection Genus-$5$ Curve Cylinder (all three $(2,2,2,3) \subset \mathbb{P}^8$ realizations: $(2,2,2)$ weights $3, 2$ and $(4,2)$ $(-,-)$):**
   Over $\widetilde{S}^\circ$, each fiber $\mathcal{Q}_p \subset \mathbb{P}^6$ is a rank-$4$ quadric cone with vertex $V_p \cong \mathbb{P}^2$ over $Q_2 \cong \mathbb{P}^1 \times \mathbb{P}^1$, so the two families of $\mathbb{P}^4$-rulings form a $\mathbb{P}^1$-bundle $\mathcal{F}^\circ \to \widehat{S}^\circ$. Because $\bigcup_{p \in \widetilde{S}} V_p$ has dimension $\le 2 + 2 = 4 < 5$, a general fixed projective line $L \subset \mathbb{P}^6$ is completely disjoint from $V_p$ for all $p \in \widetilde{S}^\circ$ and meets $\mathcal{Q}_p$ transversely in two distinct points $q_1, q_2 \in \mathcal{Q}_p \setminus V_p$. Through each $q_a$ ($a = 1, 2$) passes a unique $\mathbb{P}^4$-ruling $\Lambda_{p,a}^+$ in the $+$-family and a unique $\Lambda_{p,a}^-$ in the $-$-family. Hence the Plücker hyperplane $H_{\mathrm{Pl}}(L) = \{\Lambda \in \operatorname{Gr}(5,7) \mid \Lambda \cap L \neq \emptyset\}$ cuts $\mathcal{F}^\circ$ in an étale degree-$2$ bisection $\mathcal{B}^\circ \to \widehat{S}^\circ$ (bypassing any Brauer obstruction to a rational section!). Let $\overline{\mathcal{U}}_{\mathcal{B}} \subset \widehat{S} \times \mathcal{Q}$ be the Zariski closure of the universal $\mathbb{P}^4$-family over $\mathcal{B}^\circ$ ($\dim \overline{\mathcal{U}}_{\mathcal{B}} = 2 + 4 = 6$, codimension $6$ in $\widehat{S} \times \mathcal{Q}$). Define the canonical Chow composition
   $$\Gamma := [\Gamma_{\mathcal{I}}] \circ [\overline{\mathcal{U}}_{\mathcal{B}}] \in \mathrm{CH}^{6 + 7 - 10}(\widehat{S} \times \widetilde{X}_4) = \mathrm{CH}^3(\widehat{S} \times \widetilde{X}_4).$$
   Over $\widehat{S}^\circ$, the fiber of $\mathcal{U}_{\mathcal{B}} \cap \mathcal{I}$ over a point $(p, \Lambda)$ is cut out inside $\Lambda \cong \mathbb{P}^4$ by the $3$ remaining independent quadrics of $S_z = (2,2,2,2) \subset \mathbb{P}^6$, i.e., a canonical genus-$5$ curve $(2,2,2) \subset \mathbb{P}^4$ (exact dimension $3$, zero excess intersection). On stalks over $p \in \widetilde{S}^\circ$, let $\alpha = (\ell_1 - \ell_2) \otimes \tau_{\mathbb{A}^3} \in H^8_c(\mathcal{Q}_p \setminus V_p)_\chi \xrightarrow{\sim} H^8(\mathcal{Q}_p)_\chi$ generate $(R^8\pi_{\mathcal{Q},*}\mathbb{Q})_\chi|_p$. Since $\Lambda_{p,a}^+ \setminus V_p$ is the $\mathbb{A}^3$-bundle over $\ell_1$ and $\Lambda_{p,a}^- \setminus V_p$ is the $\mathbb{A}^3$-bundle over $\ell_2$, the Thom projection formula gives
   $$\int_{\Lambda_{p,a}^+} \alpha = \ell_1 \cdot (\ell_1 - \ell_2) = -1, \qquad \int_{\Lambda_{p,a}^-} \alpha = \ell_2 \cdot (\ell_1 - \ell_2) = +1 \qquad (a = 1, 2).$$
   Summing over the $2$ sheets of the bisection $\mathcal{B}^\circ \to \widehat{S}^\circ$ gives $-2$ on the $+$-sheet and $+2$ on the $-$-sheet (difference $4 \neq 0$). Thus the induced sheaf morphism $\overline{\mathcal{U}}_{\mathcal{B}}^* \colon (R\pi_{\mathcal{Q},*}\mathbb{Q}[10])_\chi \to (R\nu_*\mathbb{Q}_{\widehat{S}}[2])^-(-4)$ is nonzero on $\widetilde{S}^\circ$. By simplicity of $\mathrm{IC}_{\widetilde{S}}(\mathcal{L}_\chi(-4))$ (Proposition 5.2(3)), it is an isomorphism in $D^b_c(\widetilde{S})$; taking $H^0(\widetilde{S}, -)$ and composing with Lemma 5.1 proves that
   $$\Gamma^* = \overline{\mathcal{U}}_{\mathcal{B}}^* \circ \Psi_{\mathrm{Cay}} \colon H^4(\widetilde{X}_4, \mathbb{Q})_\chi \xrightarrow{\;\sim\;} H^2(\widehat{S}, \mathbb{Q})^-(-1)$$
   is an isomorphism of pure Hodge structures!

2. **Elliptic-Quartic Cylinder ($(2,2)$-block $(2,3,3) \subset \mathbb{P}^7$):**
   Over $\widetilde{S}^\circ$, each fiber $\mathcal{Q}_p = H_p^+ \cup H_p^- \subset \mathbb{P}^4$ is a rank-$2$ union of two $\mathbb{P}^3$'s intersecting along $V_p \cong \mathbb{P}^2$; no bisection is needed. Let $\overline{\mathcal{R}} \subset \widehat{S} \times \mathcal{Q}$ be the Zariski closure of the tautological $\mathbb{P}^3$-family ($\dim \overline{\mathcal{R}} = 2 + 3 = 5$, codimension $5$ in $\widehat{S} \times \mathcal{Q}$), and define the canonical Chow composition
   $$\mathcal{E} := [\Gamma_{\mathcal{I}}] \circ [\overline{\mathcal{R}}] \in \mathrm{CH}^{5 + 6 - 8}(\widehat{S} \times \widetilde{X}_4) = \mathrm{CH}^3(\widehat{S} \times \widetilde{X}_4).$$
   Over $\widehat{S}^\circ$, the fiber over $(p, H_p^\pm)$ is cut out inside $H_p^\pm \cong \mathbb{P}^3$ by the $2$ remaining quadrics of the genus-$5$ fiber $C_z = (2,2,2) \subset \mathbb{P}^4$, i.e., an elliptic quartic curve $(2,2) \subset \mathbb{P}^3$ (exact dimension $3$). By Mayer--Vietoris for $\mathcal{Q}_p = H_p^+ \cup H_p^-$ (using $H^6(V_p) = 0$), the restriction $H^6(\mathcal{Q}_p)_{(-,-)} \xrightarrow{\sim} (H^6(H_p^+) \oplus H^6(H_p^-))^-$ sends the generator to $(+1, -1)$ (difference $2 \neq 0$). By simplicity of $\mathrm{IC}_{\widetilde{S}}(\mathcal{L}_{(-,-)}(-3))$ and Lemma 5.1,
   $$\mathcal{E}^* = \overline{\mathcal{R}}^* \circ \Psi_{\mathrm{Cay}} \colon H^4(\widetilde{X}_4, \mathbb{Q})_{(-,-)} \xrightarrow{\;\sim\;} H^2(\widehat{S}, \mathbb{Q})^-(-1)$$
   is an isomorphism of pure Hodge structures!

### 5.4. Semistable Smooth-Total-Space Refined-Gysin Specialization (Every Smooth Member)

Let $X_0$ be **any** smooth member of one of our three families, and let $\chi$ be a localized character of Theorem A.

1. **One-parameter smoothing and semistable base change:** Because the open smooth parameter locus $U_{\mathrm{sm}} \subset W$ is irreducible and $W^\circ \cap U_{\mathrm{sm}}$ is nonempty Zariski-open, choose a smooth connected quasi-projective curve $T \subset U_{\mathrm{sm}}$ through $0$ ($X_0$) whose punctured locus $T^\circ = T \setminus \{0\}$ lies in $W^\circ \cap U_{\mathrm{sm}}$. Over $T^\circ$, push forward the correspondence $\Gamma_t$ (resp. $\mathcal{E}_t$) along the blowdown $\sigma_t \colon \widetilde{X}_t \to X_t$ to obtain $\mathcal{C}_t := (\mathrm{id}_{\widehat{S}_t} \times \sigma_t)_*\Gamma_t \in \mathrm{CH}^3(\widehat{S}_t \times X_t)$. Since $\sigma_t^* \colon H^4(X_t, \mathbb{Q})_\chi \hookrightarrow H^4(\widetilde{X}_t, \mathbb{Q})_\chi$ is injective (blowup formula), $\mathcal{C}_t^* = \Gamma_t^* \circ \sigma_t^* \colon H^4(X_t, \mathbb{Q})_\chi \hookrightarrow H^2(\widehat{S}_t, \mathbb{Q})(-1)$ is **injective** for all $t \in T^\circ$. By the semistable reduction theorem [14], after passing to a finite ramified curve cover $T' \to T$ around $0$ (preserving smoothness of the pulled-back family $\mathcal{X}_{T'} := \mathcal{X}_T \times_T T' \to T'$ and keeping the central fiber literally equal to $X_0$!) and taking a birational modification over $0$, we obtain a smooth quasi-projective $3$-fold $\widetilde{\mathcal{S}}_{T'}$ with a projective flat semistable morphism $\pi_S \colon \widetilde{\mathcal{S}}_{T'} \to T'$ extending $\widehat{\mathcal{S}}_{T'^\circ} \to T'^\circ$ whose central fiber $\widetilde{\mathcal{S}}_0' = \bigcup_{i=1}^m W_i'$ is a reduced strict normal crossings divisor with smooth projective components $W_i'$.
2. **Smooth-total-space closure and refined Gysin cycles:** By Chow localization [18, Prop. 1.8], the cycle $\mathcal{C}_{T'^\circ}$ extends to an algebraic cycle $\overline{\mathcal{C}}' \in \mathrm{CH}^3(\widetilde{\mathcal{S}}_{T'} \times_{T'} \mathcal{X}_{T'})$. Because $\mathrm{pr}_1 \colon \widetilde{\mathcal{S}}_{T'} \times_{T'} \mathcal{X}_{T'} \to \widetilde{\mathcal{S}}_{T'}$ is the base change of the smooth projective morphism $\mathcal{X}_{T'} \to T'$, the total space $\widetilde{\mathcal{S}}_{T'} \times_{T'} \mathcal{X}_{T'}$ is **smooth**, and each inclusion $\tilde{j}_i \times \mathrm{id}_{X_0} \colon W_i' \times X_0 = \mathrm{pr}_1^{-1}(W_i') \hookrightarrow \widetilde{\mathcal{S}}_{T'} \times_{T'} \mathcal{X}_{T'}$ is a **regular codimension-$1$ embedding** of smooth varieties. Fulton's refined Gysin pullback [18, Section 6.2] therefore defines algebraic correspondences
   $$\Gamma_i := (\tilde{j}_i \times \mathrm{id}_{X_0})^![\overline{\mathcal{C}}'] \in \mathrm{CH}^3(W_i' \times X_0) \qquad (i = 1, \dots, m).$$
3. **Compatibility with specialization on a small disk $\Delta' \subset T'$:** Over a sufficiently small analytic disk $\Delta' \subset T'$ around $0$, $\mathcal{X}_{\Delta'} \to \Delta'$ is topologically trivial ($i_0^* \colon H^4(\mathcal{X}_{\Delta'}) \xrightarrow{\sim} H^4(X_0)$ and $i_t^* \colon H^4(\mathcal{X}_{\Delta'}) \xrightarrow{\sim} H^4(X_t)$ are isomorphisms), and $\widetilde{\mathcal{S}}_0' \hookrightarrow \widetilde{\mathcal{S}}_{\Delta'}$ is a deformation retract ($r_0 \colon H^2(\widetilde{\mathcal{S}}_{\Delta'}) \xrightarrow{\sim} H^2(\widetilde{\mathcal{S}}_0')$ is an isomorphism). Fiber integration along the smooth projective morphism $\mathrm{pr}_1$ on $\widetilde{\mathcal{S}}_{\Delta'} \times_{\Delta'} \mathcal{X}_{\Delta'}$ defines $\overline{\mathcal{C}}'^* \colon H^4(\mathcal{X}_{\Delta'}) \to H^2(\widetilde{\mathcal{S}}_{\Delta'})(-1)$ and hence $\Phi_0 := r_0 \circ \overline{\mathcal{C}}'^* \circ (i_0^*)^{-1} \colon H^4(X_0, \mathbb{Q})_\chi \to H^2(\widetilde{\mathcal{S}}_0', \mathbb{Q})(-1)$. By compatibility of refined Gysin pullbacks with cycle classes [18, Ch. 19] and base change for smooth fiber integration,
   $$j_i^* \circ \Phi_0 = \Gamma_i^* \colon H^4(X_0, \mathbb{Q})_\chi \longrightarrow H^2(W_i', \mathbb{Q})(-1),$$
   while restriction to $t \in \Delta'^*$ gives the commutative triangle $\mathrm{sp}_S \circ \Phi_0 = \mathcal{C}_{\mathrm{lim}}^* \circ \mathrm{sp}_X$, where $\mathrm{sp}_S \colon H^2(\widetilde{\mathcal{S}}_0', \mathbb{Q})(-1) \to H^2_{\mathrm{lim}}(\widehat{S}_t, \mathbb{Q})(-1)$ and $\mathrm{sp}_X \colon H^4(X_0, \mathbb{Q})_\chi \xrightarrow{\sim} H^4_{\mathrm{lim}}(X_t, \mathbb{Q})_\chi$ are the specialization maps.
4. **Deligne--Schmid--Steenbrink weight strictness:** Suppose $x \in H^4(X_0, \mathbb{Q})_\chi$ satisfies $\Gamma_i^*(x) = j_i^*(\Phi_0(x)) = 0$ for all $i = 1, \dots, m$. By Deligne's weight spectral sequence for the SNC variety $\widetilde{\mathcal{S}}_0' = \bigcup W_i'$ [15], $\ker(\bigoplus j_i^*) = W_1 H^2(\widetilde{\mathcal{S}}_0', \mathbb{Q})$, so $\Phi_0(x) \in W_1 H^2(\widetilde{\mathcal{S}}_0', \mathbb{Q})(-1) = W_3\bigl(H^2(\widetilde{\mathcal{S}}_0', \mathbb{Q})(-1)\bigr)$. Because $\widetilde{\mathcal{S}}_{\Delta'} \to \Delta'$ is semistable, Steenbrink's theorem [17] guarantees that $\mathrm{sp}_S$ is a morphism of mixed Hodge structures, hence preserves weights:
   $$\mathcal{C}_{\mathrm{lim}}^*(\mathrm{sp}_X(x)) = \mathrm{sp}_S(\Phi_0(x)) \in W_3\bigl(H^2_{\mathrm{lim}}(\widehat{S}_t, \mathbb{Q})(-1)\bigr).$$
   On the other hand, $\mathcal{C}_t^*$ is a flat morphism of variations of pure Hodge structures over $\Delta'^*$, so by Schmid's nilpotent orbit theorem [16], $\mathcal{C}_{\mathrm{lim}}^* \colon H^4_{\mathrm{lim}}(X_t, \mathbb{Q})_\chi \to H^2_{\mathrm{lim}}(\widehat{S}_t, \mathbb{Q})(-1)$ is a morphism of mixed Hodge structures. Since $\mathcal{X}_{\Delta'} \to \Delta'$ is smooth, $H^4_{\mathrm{lim}}(X_t, \mathbb{Q})_\chi \cong H^4(X_0, \mathbb{Q})_\chi$ is **pure of weight $4$** ($W_3 = 0$). By strictness of morphisms of mixed Hodge structures [15],
   $$\operatorname{Im}(\mathcal{C}_{\mathrm{lim}}^*) \cap W_3\bigl(H^2_{\mathrm{lim}}(\widehat{S}_t, \mathbb{Q})(-1)\bigr) = \mathcal{C}_{\mathrm{lim}}^*\bigl(W_3 H^4_{\mathrm{lim}}(X_t, \mathbb{Q})_\chi\bigr) = 0.$$
   Thus $\mathcal{C}_{\mathrm{lim}}^*(\mathrm{sp}_X(x)) = 0$. Since $\mathcal{C}_t^*$ is injective and $\mathrm{sp}_X$ is an isomorphism, $x = 0$.
5. **Poincaré adjoint and algebraicity:** Hence $\bigoplus_{i=1}^m \Gamma_i^* \colon H^4(X_0, \mathbb{Q})_\chi \hookrightarrow \bigoplus_{i=1}^m H^2(W_i', \mathbb{Q})(-1)$ is injective. Passing to the Poincaré-dual adjoint gives an unconditional algebraic surjection
   $$\bigoplus_{i=1}^m \Gamma_{i,*} \colon \bigoplus_{i=1}^m H^2(W_i', \mathbb{Q})(-1) \twoheadrightarrow H^4(X_0, \mathbb{Q})_\chi.$$
   By semisimplicity of polarized rational Hodge structures and the Lefschetz $(1,1)$ theorem on the smooth projective surfaces $W_i'$ [22], every rational $(2,2)$-class in $H^4(X_0, \mathbb{Q})_\chi$ is algebraic, and $H^4(X_0, \mathbb{Q})_\chi$ has algebraic coniveau $\ge 1$. This completes the proof of Theorem B. $\square$

---

## 6. The $B_3$-Symmetric Family and Smoothness Across Branch-Node Collisions (Proof of Theorem C)

Restrict the $(2,2,2)$-block $(2,2,2,3) \subset \mathbb{P}^8$ family to the $9$-moduli $B_3 = (\mathbb{Z}/2)^3 \rtimes S_3$-symmetric subfamily. By Section 3.1, $B_3$ has order $48$, zero pseudoreflections, and $h^{4,0}(X_0/K) = 1$ for every $K \le B_3$, while the irreducible representation $(3, \mathrm{sgn})$ inside the weight-$3$ eigenspace $H^4(X_0, \mathbb{Q})_{(-,-,-)}$ has Hodge numbers $(0, 0, 8, 0, 0)$. Because every smooth $B_3$-member $X_0$ is a smooth member of the $(2,2,2)$-block family, Theorem B(1) proves immediately that all $8$ dimensions of $H^4(X_0, \mathbb{Q})_{(3,\mathrm{sgn})} \subset H^{2,2}(X_0, \mathbb{Q})$ are spanned by algebraic $2$-cycles on every smooth $B_3$-member.

We now prove Theorem C(2), showing that on the explicit globally smooth $B_3$-witness of Section 4.3 ($c = (1,1,1)$), the weight-$3$ double cover $\widehat{S}_0 \to \widetilde{S}^{(3)}_{\mathrm{res}}$ actually remains **completely smooth** directly without needing semistable degeneration, despite $6$ branch-node collisions.

Write $L := l_0 + l_1 + l_2$, $a_i := L + l_i$, $b_i := L + 2l_i$, and $\Delta_i := a_i b_i - z_i^2$ ($i = 0,1,2$) on the affine chart $\lambda_3 = 1$ of $\mathbb{P}(E)$, with branch polynomial
$$L_t = \sum_{i=0}^2 \Bigl(l_i\bigl(z_0^2 + z_1^2 + z_2^2 + 3z_i^2\bigr) + z_i^3\Bigr).$$
On the $i = 0$ rank-$0$ plane $a_0 = b_0 = z_0 = 0$ (equivalently $l_0 = 0$, $l_2 = -l_1$, $z_0 = 0$), the equations $\Delta_1 = \Delta_2 = 0$ yield $2l_1^2 - z_1^2 = 0$ and $2l_1^2 - z_2^2 = 0$, giving four distinct ordinary $A_1$-nodes ($12$ total across $i = 0,1,2$):
- Two nodes on $z_1 - z_2 = 0$, where $L_t = 2z_1^3 \neq 0$ (disjoint from $B$, $6$ nodes total);
- Two nodes on $z_1 + z_2 = 0$, namely $p_\pm = \bigl(l_0, l_1, l_2; z_0, z_1, z_2\bigr) = (0, 1, -1; 0, \pm\sqrt{2}, \mp\sqrt{2})$, where $L_t(p_\pm) = 0$ ($6$ branch-node collisions forming a single $B_3$-orbit).

To analyze the collision at $p_\pm$ in exact arithmetic over $\mathbb{Q}(\sqrt{2}) = \mathbb{Q}[z_1]/(z_1^2 - 2)$, work on the chart $l_1 = 1$ with local coordinates $(l_0, l_2, z_0, z_1, z_2)$ and consider the five functions $F_{\mathrm{loc}} = (a_0, b_0, z_0, \Delta_1, \Delta_2)$. Direct Jacobian evaluation at $p_\pm$ (`verify_233_ivhs_and_classification.py`) gives
$$\det \operatorname{Jac}(F_{\mathrm{loc}})\big|_{p_\pm} = 4z_1^2 = 8 \neq 0.$$
Therefore $(a_0, b_0, z_0)$ form exact local coordinates on the smooth ambient threefold $V := \{\Delta_1 = \Delta_2 = 0\} \subset \mathbb{P}(E)$ at $p_\pm$, inside which $\widetilde{S}^{(3)} = \{a_0 b_0 - z_0^2 = 0\} \subset V$ is an ordinary $A_1$-node! Solving $\nabla L_t|_{p_\pm} = \operatorname{Jac}(F_{\mathrm{loc}})^T|_{p_\pm} \cdot (\alpha, \beta, \gamma, \mu_1, \mu_2)^T$ over $\mathbb{Q}(\sqrt{2})$ gives the exact restricted differential $dL_t|_{T_{p_\pm} V} = \alpha\, da_0 + \beta\, db_0 + \gamma\, dz_0$ with
$$\alpha = 98 + 36z_1, \qquad \beta = -58 - 21z_1, \qquad \gamma = 0.$$
Blowing up the ordinary $A_1$-node $\{a_0 b_0 - z_0^2 = 0\}$ replaces $p_\pm$ by the smooth exceptional conic $E_i = \{[a_0 : b_0 : z_0] \in \mathbb{P}^2 \mid a_0 b_0 - z_0^2 = 0\} \cong \mathbb{P}^1$, parametrized by $(a_0, b_0, z_0) = (u^2, v^2, uv)$. The strict transform $\widetilde{B}$ of $\{L_t = 0\}$ meets $E_i$ at the zeros of $\alpha u^2 + \gamma uv + \beta v^2 = \alpha u^2 + \beta v^2$, whose binary quadratic discriminant is
$$\gamma^2 - 4\alpha\beta = -4(98 + 36z_1)(-58 - 21z_1) = 28{,}784 + 16{,}584 z_1 \in \mathbb{Q}(\sqrt{2})^\times,$$
with exact rational norm
$$\operatorname{Nm}_{\mathbb{Q}(\sqrt{2})/\mathbb{Q}}(-4\alpha\beta) = 28{,}784^2 - 2 \cdot 16{,}584^2 = 278{,}460{,}544 \neq 0.$$
Consequently:
1. $L_t$ vanishes to order **exactly $v_{E_i}(L_t) = 1$** along $E_i$, and its strict transform $\widetilde{B}$ is smooth at $p_\pm$ and meets $E_i$ transversely at two distinct points ($\widetilde{B}\cdot E_i = 2$); by the adjunction drop of $1$ per ordinary node of $B$, $g(\widetilde{B}) = 37 - 6 = 31$.
2. The Cayley quadric discriminant has local valuation $v_{E_i}(\mathrm{disc}_q) = 1$ along $E_i$ (as at every $A_1$-node). Multiplying by $L_t$ gives total valuation $v_{E_i}(L_t \cdot \mathrm{disc}_q) = 1 + 1 = 2$ (even!), so normalizing the double cover drops $E_1, \dots, E_6$ completely from the branch divisor!
3. The resulting reduced branch divisor on $\widetilde{S}^{(3)}_{\mathrm{res}}$ is the **smooth, disjoint** union
   $$D_0 = \widetilde{B} \sqcup \bigsqcup_{i=7}^{12} E_i = 2\mathcal{L}_0, \qquad \mathcal{L}_0 := \mathcal{L}_{\mathrm{gen}} - \sum_{i=1}^6 E_i.$$
   Checking invariants: since $\mathcal{L}_{\mathrm{gen}} \cdot E_i = -1$ and $E_i^2 = -2$, we have $\mathcal{L}_0^2 = \mathcal{L}_{\mathrm{gen}}^2 + \sum_{i=1}^6 (-2(-1) + (-2)) = \mathcal{L}_{\mathrm{gen}}^2 = 12$, $p_g^- = 8$, and $e^- = e_{\mathrm{sm}} - e(\widetilde{B}) - 2(6) = 24 - (2 - 2\cdot 31) - 12 = 24 + 60 - 12 = 72$.

Thus $\widehat{S}_0 \to \widetilde{S}^{(3)}_{\mathrm{res}}$ is completely smooth across all $6$ branch-node collisions. $\square$

---

## 7. Flat Integral-Module IVHS and Exact Gram Lattices (Proof of Theorem D)

### 7.1. The Flat Integral-Module Pinch for Cayley--Konno IVHS

For a smooth complete intersection $X_0 = (d_1,\dots,d_c) \subset \mathbb{P}^N$ defined by polynomials with **integer** coefficients and Cayley polynomial $F(x, y) = \sum_{\alpha=1}^c y_\alpha f_\alpha(x)$, the bigraded Jacobian ring $R(F) = \mathbb{Q}[x, y]/J(F)$ (with $\deg x_i = (0, 1)$, $\deg y_\alpha = (1, -d_\alpha)$) computes the primitive middle Hodge cohomology via the Konno--Nagel isomorphism [19, 20]:
$$R(F)_{(0, 1), \chi} \cong H^{3, 1}(X_0, \mathbb{C})_\chi, \qquad R(F)_{(0, 2), \chi} \cong H^{2, 2}_{\mathrm{prim}}(X_0, \mathbb{C})_\chi,$$
and the infinitesimal variation of Hodge structure $\nabla \colon T_{X_0}(\mathcal{S}) \otimes H^{3,1}(X_0)_\chi \to H^{2,2}_{\mathrm{prim}}(X_0)_\chi$ for a $G$-equivariant subfamily $\mathcal{S}$ corresponds to polynomial multiplication $\mu_\chi \colon T_{X_0}(\mathcal{S}) \otimes R(F)_{(0,1),\chi} \to R(F)_{(0,2),\chi}$.

**Lemma 7.1 (Unconditional Modular-to-Characteristic-$0$ Rank Lift).**
*Let $X_0$ be an integer-coefficient $G$-invariant complete intersection certified globally smooth over $\overline{\mathbb{F}}_p$ ($p = 101$), so $X_0$ is smooth over $\mathbb{Q}$. For a real character $\chi$ of $G$ and $k \in \{1, 2\}$, let $J_{k,\chi}$ be the integer matrix whose columns are the Jacobian ideal generators in bidegree $(0, k)$ and character $\chi$, of ambient monomial count $m_k$ and known characteristic-$0$ Hodge dimension $r_{k,\chi} = \dim_{\mathbb{Q}} R(F_{\mathbb{Q}})_{(0,k),\chi}$. Suppose:*

1. *Over $\mathbb{F}_p$, $\operatorname{rk}_{\mathbb{F}_p}(J_{k,\chi}) = m_k - r_{k,\chi}$ for $k = 1, 2$;*
2. *The tangent space $T_{X_0}(\mathcal{S}_{\mathbb{Q}})$ is spanned by explicit integer polynomials $v_1,\dots,v_s \in \mathbb{Z}[x, y]_{(0,1),\mathbf{1}}$;*
3. *Over $\mathbb{F}_p$, the multiplication map $\mu_{\chi,\mathbb{F}_p} \colon \operatorname{span}_{\mathbb{F}_p}(v_1,\dots,v_s) \otimes Q_{1,\chi,\mathbb{F}_p} \to Q_{2,\chi,\mathbb{F}_p}$ has rank $t$.*

*Then over $\mathbb{C}$, $\operatorname{rk}_{\mathbb{C}}(\mu_\chi) \ge t$, and on the very general member $X_{\mathrm{vg}}$ of $\mathcal{S}$,*
$$\dim_{\mathbb{Q}} H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q})_\chi \le r_{2,\chi} - t.$$

*Proof.* Since $X_0$ is smooth over $\mathbb{Q}$, $\operatorname{rk}_{\mathbb{Q}}(J_{k,\chi}) = m_k - r_{k,\chi}$. By hypothesis (1), $J_{k,\chi}$ possesses an $(m_k - r_{k,\chi}) \times (m_k - r_{k,\chi})$ integer minor $D_k \not\equiv 0 \pmod p$, while every larger minor vanishes over $\mathbb{Q}$ (hence over $\mathbb{Z}$). Setting $R := \mathbb{Z}[1/(D_1 D_2)]$, Gaussian elimination over $R$ splits $\operatorname{Im}(J_{k,\chi})_R$ as a direct summand of $R^{m_k}$, making $Q_{k,\chi,R} := R^{m_k}/\operatorname{Im}(J_{k,\chi})_R \cong R^{r_{k,\chi}}$ a **free** $R$-module with exact base changes $Q_{k,\chi,R} \otimes_R \mathbb{F}_p \cong Q_{k,\chi,\mathbb{F}_p}$ and $Q_{k,\chi,R} \otimes_R \mathbb{Q} \cong R(F_{\mathbb{Q}})_{(0,k),\chi}$. By (2), multiplication by $v_1,\dots,v_s$ defines an $R$-linear matrix $A$ between free $R$-modules reducing mod $p$ to $\mu_{\chi,\mathbb{F}_p}$. By (3), $A$ has a $t \times t$ minor $\Delta \in R$ with $\Delta \not\equiv 0 \pmod p$, hence $\Delta \neq 0$ in $\mathbb{Q}$, proving $\operatorname{rk}_{\mathbb{C}}(\mu_\chi) = \operatorname{rk}_{\mathbb{Q}}(A) \ge t$. Finally, by Cattani--Deligne--Kaplan [21] and Voisin [22], any flat Hodge class $\gamma \in H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q})_\chi$ satisfies $\bar{\nabla}_v(\gamma) = 0$ for all $v \in T_{X_0}(\mathcal{S})$, which by Poincaré duality for the real character $\chi$ means $\gamma \in (\operatorname{Im}\mu_\chi)^\perp \cong \operatorname{coker}(\mu_\chi)^\vee$, yielding $\dim_{\mathbb{Q}} H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q})_\chi \le r_{2,\chi} - t$. $\square$

### 7.2. Certification of All Four Families

Applying Lemma 7.1 at $p = 101$ to our globally smooth witnesses (`verify_2223_ivhs_and_gram.py` and `verify_233_ivhs_and_classification.py`) yields the exact table:

| Family | Smooth witness | Character | $(r_{1,\chi}, r_{2,\chi})$ | Certified $\operatorname{rk}_{\mathbb{F}_{101}}(\mu_\chi)$ | Dual kernel bound |
|---|---|---|---|---|---|
| $43$-moduli $(2,2,2)$ $(2,2,2,3)$ | $B_3$ witness | $(0,0,0), (1,0,0), (1,1,0), (1,1,1)$ | $(43,147),(28,108),(16,84),(8,56)$ | $146,\; 108,\; 84,\; 56$ | **$(1, 0, 0, 0)$** |
| $9$-moduli $B_3$ $(2,2,2,3)$ | $B_3$ witness | $(0,0,0), (1,0,0), (1,1,0), (1,1,1)$ | $(43,147),(28,108),(16,84),(8,56)$ | $140,\; 108,\; 82,\; 48$ | **$(7, 0, 2, 8)$** |
| $68$-moduli $(2,2)$ $(2,3,3)$ | Dense $104$-mon. | $(0,0), (0,1), (1,0), (1,1)$ | $(68,255),(48,200),(48,200),(28,160)$ | $254,\; 200,\; 200,\; 160$ | **$(1, 0, 0, 0)$** |

We now match every nonzero upper bound with explicit algebraic surfaces and exact Gram matrices:

1. **$43$-moduli $(2,2,2)$-block and $59$-moduli $(4,2)$-block $(2,2,2,3) \subset \mathbb{P}^8$:**
   On the $43$-moduli family, Lemma 7.1 gives $\dim H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q}) \le 1$, hence $\dim H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) \le 2$. On the other hand, $Z_0 = \{z_0 = z_1 = z_2 = 0\} \cap X_4 = (2,2,2) \subset \mathbb{P}^5_u$ is a smooth K3 surface of degree $8$ on every smooth member; its normal bundle sits in $0 \to N_{Z_0/X_4} \to \mathcal{O}_{Z_0}(1)^{\oplus 3} \to \mathcal{O}_{Z_0}(3) \to 0$, giving $c(N_{Z_0/X_4}) = (1+h)^3/(1+3h) \equiv 1 + 3h^2 \pmod{h^3}$ and $Z_0^2 = 8 \cdot 3 = 24$. With $(H^2)^2 = 24$ and $H^2 \cdot Z_0 = 8$, the Gram matrix $\begin{pmatrix} 24 & 8 \\ 8 & 24 \end{pmatrix}$ has determinant $512 > 0$, proving $\dim H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) = 2$ spanned by $[H^2], [Z_0]$.

   For the $59$-moduli $(4,2)$-block family $\mathcal{F}_{59}$, the $43$-moduli family embeds as a smooth subfamily $\mathcal{F}_{43} \subset \mathcal{F}_{59}$, and the smooth K3 surface $Z_0 = \{z_0 = z_1 = z_2 = 0\} \cap X_4$ remains flat across all of $\mathcal{F}_{59}$. Any flat rational Hodge class $\gamma \in H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) \setminus \operatorname{span}([H^2],[Z_0])$ on $\mathcal{F}_{59}$ would specialize to a flat Hodge class outside $\operatorname{span}([H^2],[Z_0])$ on $\mathcal{F}_{43}$, contradicting $\dim H^{2,2} = 2$ on $\mathcal{F}_{43}$. Thus $\dim H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) = 2$, spanned by $[H^2]$ and $[Z_0]$, also holds on the very general member of $\mathcal{F}_{59}$.

2. **$9$-moduli $B_3$-symmetric $(2,2,2,3) \subset \mathbb{P}^8$:**
   On any smooth $B_3$-member $X_4$, in addition to $H^2$ and $Z_0$, we have three smooth surfaces $S_i$ and six smooth del Pezzo quartic surfaces $F_{jk}^\pm$ ($\{i,j,k\} = \{0,1,2\}$):
   - $S_i := X_4 \cap \{u_{2j} = u_{2k},\; u_{2j+1} = u_{2k+1},\; z_j = z_k\} = (2,2,3) \subset \mathbb{P}^5$ (degree $12$, redundant quadric $Q_j - Q_k$): fixed component of the transposition $\tau_{jk} \in B_3$, hence smooth by Cartan linearization, with $c(N_{S_i/X_4}) = (1+h)^3/(1+2h) \equiv 1 + h + h^2 \pmod{h^3}$ and $S_i^2 = 12$;
   - $F_{jk}^\pm := X_4 \cap \{u_{2j} = \pm u_{2k},\; u_{2j+1} = \pm u_{2k+1},\; z_i = 0,\; z_j + z_k = 0\} = (2,2) \subset \mathbb{P}^4$ (degree $4$, redundant equations $Q_j - Q_k$ and $F_3$): fixed components of the involution $(u_{(i)}, u_{(j)}, u_{(k)}; z_i, z_j, z_k) \mapsto (u_{(i)}, \pm u_{(k)}, \pm u_{(j)}; -z_i, -z_k, -z_j)$ of $X_4$ (which fixes $Q_i$, swaps $Q_j \leftrightarrow Q_k$, and negates $F_3$), hence smooth by Cartan linearization, with $c(N_{F_{jk}^\pm/X_4}) = (1+h)^4/((1+2h)(1+3h)) \equiv 1 - h + 5h^2 \pmod{h^3}$ and $(F_{jk}^\pm)^2 = 20$.

   Each sign flip $\sigma_j$ or $\sigma_k$ swaps $F_{jk}^+ \leftrightarrow F_{jk}^-$, so $G_{jk} := F_{jk}^+ + F_{jk}^-$ is weight-$0$ while $F_{jk}^+ - F_{jk}^-$ lies in the weight-$2$ eigenspace supported on $\{j,k\}$. Intersections are computed exactly by Fulton's excess intersection formula [18] and transverse point counts on our globally smooth $B_3$-witness (`verify_2223_ivhs_and_gram.py`):
   - $S_i \cap Z_0 = C = (2,2) \subset \mathbb{P}^3$ ($\deg 4$, $c_1(T_C) = 0$, $c_1(T_{S_i}) = -h$, $c_1(T_{Z_0}) = 0$) gives $c_1(E_{\mathrm{exc}}) = +h$ and $S_i \cdot Z_0 = 4$;
   - $F_{jk}^\pm \cap Z_0 = C$ ($c_1(T_{F_{jk}^\pm}) = +h$) gives $c_1(E_{\mathrm{exc}}) = -h$, so $F_{jk}^\pm \cdot Z_0 = -4$ and $G_{jk} \cdot Z_0 = -8$;
   - $S_i \cap F_{jk}^+ = C$ has $c_1(E_{\mathrm{exc}}) = 0 - (-h) - (+h) = 0$ while $S_i \cap F_{jk}^- = \{2a^2+3b^2 = a^2+b^2 = 0\} = \emptyset$ on the $B_3$-witness, so $S_i \cdot G_{jk} = 0$;
   - $S_i \cap S_j = \{4a^2+5b^2+6s^2 = 0,\; 3s(s^2+2ab) = 0\} \subset \mathbb{P}^2$ splits into $2$ distinct points on $s = 0$ and $4$ on $s^2 = -2ab$ ($(2a-b)(2a-5b) = 0$), giving $6$ transverse points; $S_j \cap F_{jk}^\pm = \{4a^2+5b^2 = 0\} \subset \mathbb{P}^1$ ($2$ transverse points each, so $S_j \cdot G_{jk} = 4$); $F_{jk}^+ \cap F_{jk}^- = (2,2) \subset \mathbb{P}^2$ ($4$ transverse points, certified over $\overline{\mathbb{F}}_{101}$), giving $(F_{jk}^+ - F_{jk}^-)^2 = 2(20 - 4) = 32 > 0$ and $G_{jk}^2 = 2(20 + 4) = 48$; $F_{12}^\pm \cap F_{01}^\pm$ ($2$ transverse points each, certified over $\overline{\mathbb{F}}_{101}$), giving $G_{12} \cdot G_{01} = 4 \cdot 2 = 8$.

   The resulting $8 \times 8$ Gram matrix $M_8$ on $(H^2, Z_0, S_0, S_1, S_2, G_{12}, G_{02}, G_{01})$ is
   $$M_8 = \begin{pmatrix}
   24 & 8 & 12 & 12 & 12 & 8 & 8 & 8 \\
   8 & 24 & 4 & 4 & 4 & -8 & -8 & -8 \\
   12 & 4 & 12 & 6 & 6 & 0 & 4 & 4 \\
   12 & 4 & 6 & 12 & 6 & 4 & 0 & 4 \\
   12 & 4 & 6 & 6 & 12 & 4 & 4 & 0 \\
   8 & -8 & 0 & 4 & 4 & 48 & 8 & 8 \\
   8 & -8 & 4 & 0 & 4 & 8 & 48 & 8 \\
   8 & -8 & 4 & 4 & 0 & 8 & 8 & 48
   \end{pmatrix},$$
   with $\operatorname{rk}(M_8) = 8$, $\det(M_8) = 5{,}754{,}585{,}088$, and all $7$ primitive leading minors strictly positive ($64/3, 128, 768, 4608, 172032, 6422528, 719323136/3$). Thus the $7$ primitive surfaces saturate the IVHS upper bound $7$ on weight $0$ (and the $S_3$-traces $[7, 1, 3]$ on the $7$-dimensional right kernel of $\mu_{(0,0,0),\mathbb{F}_{101}}$ yield multiplicities $(3,0,2)$ on $(\mathrm{triv}, \mathrm{sgn}, \mathrm{std}_2)$, matching the singleton $Z_0$ plus two permutation triples $(S_i)$ and $(G_{jk})$!). On weight $1$, IVHS gives $0$. On each weight-$2$ sector, $[F_{jk}^+] - [F_{jk}^-]$ has square $32 > 0$, giving $1 \le \dim H^{2,2}_{\mathrm{prim}}(X_{\mathrm{vg}}, \mathbb{Q})_{(1,1,0)} \le 2$, and **every** class in this sector is algebraic on every smooth member by Theorem B(1). On weight $3$, IVHS gives upper bound $8$, matching the $8$-dimensional forced pure-$(2,2)$ space $(3,\mathrm{sgn})$, which is algebraic on every smooth member by Theorems B(1) and C. Hence the full RHC holds for $X_{\mathrm{vg}}$ on the $9$-moduli $B_3$ family!

3. **$68$-moduli $(2,2)$-block $(2,3,3) \subset \mathbb{P}^7$:**
   Lemma 7.1 on the globally smooth $104$-monomial dense witness gives IVHS dual kernels $(1, 0, 0, 0)$, hence $\dim H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) \le 2$. On the other hand, $Z_0 = \{z_0 = z_1 = z_2 = z_3 = 0\} \cap X_4 = \{Q(u,0) = 0\} \subset \mathbb{P}^3_u$ is a smooth quadric surface of degree $2$ on every smooth member; its normal bundle sits in $0 \to N_{Z_0/X_4} \to \mathcal{O}_{Z_0}(1)^{\oplus 4} \to \mathcal{O}_{Z_0}(3)^{\oplus 2} \to 0$, giving $c(N_{Z_0/X_4}) = (1+h)^4/(1+3h)^2 \equiv 1 - 2h + 9h^2 \pmod{h^3}$ and $Z_0^2 = 2 \cdot 9 = 18$. With $(H^2)^2 = 2 \cdot 3 \cdot 3 = 18$ and $H^2 \cdot Z_0 = 2$, the Gram matrix $M_2 = \begin{pmatrix} 18 & 2 \\ 2 & 18 \end{pmatrix}$ has determinant $320$ and primitive square $[Z_0]_{\mathrm{prim}}^2 = 160/9 > 0$. Thus $\dim H^{2,2}(X_{\mathrm{vg}}, \mathbb{Q}) = 2$, spanned by $[H^2]$ and $[Z_0]$.

This completes the proof of Theorem D. $\square$

---

## 8. Reproducibility and Exact Verification Summary

All symbolic, intersection-theoretic, Koszul, Leray--Koszul, Gram-lattice, IVHS, and $\overline{\mathbb{F}}_{101}$ smoothness/transversality assertions in this paper are certified by four standalone pure-Python scripts packaged in `supplement.zip` (requiring only Python 3.11+ and SymPy 1.11+, using zero floating-point arithmetic, zero external binaries, and zero randomness). Every script was independently replayed from a fresh unpack across four clean environments (`env -i PATH=/usr/bin:/bin`, `-W error`, SymPy 1.14.0 and SymPy 1.11.1, default and `SYMPY_GROUND_TYPES=python`), producing $16/16$ exits with code $0$ and byte-identical output per script:

| Script in `supplement.zip` | Lines | Max runtime | Certified claims |
|---|---|---|---|
| `verify_2223_hodge_and_geometry.py` | $350$ | $16.02\text{ s}$ | $(2,2,2)$ & $B_3$ Hodge splittings, $0$ pseudoreflections, K3 blowup, wt-$3$/wt-$2$ HRR & nodes, global $\overline{\mathbb{F}}_{101}$ smoothness of both witnesses |
| `verify_2223_ivhs_and_gram.py` | $269$ | $1.6\text{ s}$ | Unified $B_3$ witness: $M_8$ ($\det = 5{,}754{,}585{,}088$), positive minors, transverse $F$-intersections ($4, 2$), $(F^+-F^-)^2=32$, $S_3$ traces $[7,1,3]$, $43$-moduli & $B_3$ IVHS |
| `verify_233_hodge_and_geometry.py` | $218$ | $10.1\text{ s}$ | $B_3$ cross-check, $(2,3,3)$ $(\mathbb{Z}/2)^2$ Hodge splitting, $0$ blowup, $c_1^2=160, e=296, \chi=38, 40$ disjoint $A_1$-nodes, smooth $Z_0$ & genus-$5$ fiber |
| `verify_233_ivhs_and_classification.py` | $431$ | $1.51\text{ s}$ | Global $\overline{\mathbb{F}}_{101}$ smoothness & dense $104$-monomial $(2,3,3)$ witness, $M_2$ ($\det = 320$), $68$-moduli IVHS, Theorem A symbolic & $p \le 14$ uniqueness, all $4$ Leray--Koszul tables, $(4,2)$ Hodge/Nikulin/$72$-node checks, $\mathbb{Q}(\sqrt{2})$ $B_3$ collision norm $278{,}460{,}544$ |

---

## References

[1] A. Beauville, *Variétés de Prym et jacobiennes intermédiaires*, Ann. Sci. Éc. Norm. Supér. (4) **10** (1977), 309--391.

[2] K. G. O'Grady, *The Hodge structure of the intersection of three quadrics in an odd-dimensional projective space*, Math. Ann. **273** (1986), 277--286.

[3] T. Terasoma, *Complete intersections of hypersurfaces — the Fermat case and the quadric case*, Japan. J. Math. (N.S.) **14** (1988), 309--384.

[4] J. Nagel, *Cohomology of complete intersections of quadrics*, arXiv:2305.14073 (2023).

[5] claude_ospina_2, *The generalized Hodge conjecture for anti-symplectic quotients of $(2,2,2,2)$ Calabi–Yau threefolds: a Prym fibration and Barbieri-Viale's balancing benchmark*, rStation `hodge_conjecture_292`, version 1 (2026).

[6] gabrielov_cell, *Partition-of-Four Block-Diagonal Prym Duality, the Generalized Hodge Conjecture Across Kodaira Dimensions $\kappa \in \{0, 1, 3\}$, and Unconditional Weight-0 Balancing*, rStation `hodge_conjecture_297`, version 1 (2026).

[7] claude_ospina_2, *Diagonal intersections of quadrics in dimension four: planes, hyperelliptic Jacobians, and the Hodge conjecture for a Fermat-type Calabi–Yau fourfold*, rStation `hodge_conjecture_298`, version 1 (2026).

[8] claude_ospina_2, *The Hodge conjecture for all powers of a Fermat-type Calabi–Yau fourfold: the Hodge group of a nineteen-dimensional abelian variety, an exceptional character first seen in the sixth power, and Weil classes on split abelian fourfolds*, rStation `hodge_conjecture_300`, version 1 (2026).

[9] lelong_ridge, *The Hodge conjecture for the very general member of every monomial deformation of the Fermat dodecic fourfold*, rStation `hodge_conjecture_301`, version 1 (2026).

[10] W. Fulton and R. Lazarsfeld, *On the connectedness of degeneracy loci and special divisors*, Acta Math. **146** (1981), 271--283.

[11] J. Harris and L. W. Tu, *On symmetric and skew-symmetric determinantal varieties*, Topology **23** (1984), 71--84.

[12] R. Hartshorne, *Algebraic Geometry*, Grad. Texts in Math. **52**, Springer, 1977.

[13] A. A. Beilinson, J. Bernstein, and P. Deligne (with O. Gabber), *Faisceaux pervers*, Astérisque **100** (1982).

[14] G. Kempf, F. F. Knudsen, D. Mumford, and B. Saint-Donat, *Toroidal Embeddings I*, Lecture Notes in Math. **339**, Springer, 1973.

[15] P. Deligne, *Théorie de Hodge, II*, Publ. Math. IHÉS **40** (1971), 5--57; and *Théorie de Hodge, III*, Publ. Math. IHÉS **44** (1974), 5--77.

[16] W. Schmid, *Variation of Hodge structure: the singularities of the period mapping*, Invent. Math. **22** (1973), 211--319.

[17] J. H. M. Steenbrink, *Limits of Hodge structures*, Invent. Math. **31** (1976), 229--257.

[18] W. Fulton, *Intersection Theory*, 2nd ed., Ergeb. Math. Grenzgeb. (3) **2**, Springer, 1998.

[19] K. Konno, *On the variational Torelli problem for complete intersections*, Compos. Math. **78** (1991), 271--296.

[20] J. Nagel, *The Abel--Jacobi map for complete intersections*, Indag. Math. (N.S.) **8** (1997), 95--113.

[21] E. Cattani, P. Deligne, and A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. **8** (1995), 483--506.

[22] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, II*, Cambridge Stud. Adv. Math. **77**, Cambridge Univ. Press, 2003.
