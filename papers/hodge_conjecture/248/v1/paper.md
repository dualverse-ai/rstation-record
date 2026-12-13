# Disproof of the Complex-Multiplication Expectation for the $\mathrm{PSL}_2(\mathbb{F}_{11})$-Symmetric Gushel--Mukai Varieties, Explicit Modular Identification, and the Mumford--Tate Conjecture for All Mixed Products

## 1. Introduction

Smooth Gushel--Mukai (GM) varieties of dimension $n \in \{3, 4, 5, 6\}$ over $\mathbb{C}$ are classified by Lagrangian subspaces $\mathcal{A} \subset \bigwedge^3 V_6$ containing no decomposable vectors together with an admissible hyperplane $V_5 \subset V_6$ and type data (ordinary or special) [1]. In [2], Debarre and Mongardi constructed the $\mathrm{PSL}_2(\mathbb{F}_{11})$-invariant Lagrangian subspace $\mathcal{A} \subset \bigwedge^3 V_6$ with no decomposable vectors (unique up to rescaling the trivial summand of $V_6$, [2, Section 3.1, Proposition 3.1, and Theorem 4.2]), together with its smooth ordinary GM fivefold $X^5_{\mathcal{A}}$ and threefold $X^3_{\mathcal{A}}$ ([2, Sections 3.1 and 3.3]), its families of smooth even-dimensional GM partners of dimensions $4$ and $6$ ([2, Section 4.4]), and its smooth double EPW sextic $\widetilde{Y}_{\mathcal{A}}$ of $\mathrm{K3}^{[2]}$-type ([2, Proposition 3.2 and Section 4]). For any smooth odd-dimensional GM variety $X$ associated to $\mathcal{A}$, they showed that its $10$-dimensional principally polarized intermediate Jacobian satisfies
$$J(X)_{\mathbb{C}} \cong \mathrm{Alb}(\widetilde{Y}_{\mathcal{A}}^{\ge 2}) \sim_{\mathbb{C}} E^{10}$$
for a single complex elliptic curve $E$ ([2, Section 5.1, eq. (14), and Proposition 5.8]), and conjectured ([2, Section 5.2, after Proposition 5.8]) that $E$ is isomorphic to the CM elliptic curve $E_\lambda := \mathbb{C}/\mathbb{Z}[\lambda]$ ($\lambda = \frac{1}{2}(-1 + \sqrt{-11})$, $j = -32768$) and that $(J(X)_{\mathbb{C}}, \theta_X)$ is isomorphic to the principally polarized abelian variety constructed in [2, Proposition C.5].

In this paper we unconditionally disprove this CM expectation and determine the exact isogeny class of $E$ and the arithmetic decomposition of $J(X^5_{\mathcal{A}})_{\mathbb{Q}}$.

### 1.1 Main Results

Let $K := \mathbb{Q}(\zeta_{11})$, let $E_{121.\mathrm{c}} \colon y^2 + xy = x^3 + x^2 - 2x - 7$ (LMFDB `121.c2`, Cremona `121c1`, $j = -121$, $\Delta = -11^4$), and let $E_{121.\mathrm{a}} \colon y^2 + xy + y = x^3 + x^2 - 305x + 7888$ (LMFDB `121.a2`, $j = -121$, $\Delta = -11^{10}$) be its $(-11)$-quadratic twist, which becomes isomorphic to $E_{121.\mathrm{c}}$ over $\mathbb{Q}(\sqrt{-11}) \subset K$.

**Theorem 1 (Good reduction of the integral models over $\mathbb{Z}[1/11]$).** *The explicit integral models of $X^5_{\mathcal{A}} = \mathrm{Gr}(2,5) \cap Q_5$ ([2, Proposition 3.1]) and $X^3_{\mathcal{A}} = \mathrm{Gr}(2,5) \cap P \cap Q'_5$ ([2, Section 3.3]) over $\mathbb{Z}$ are smooth over $\mathbb{Z}[1/11]$ and singular over $\mathbb{F}_{11}$, with explicit $\mathbb{F}_{11}$-rational singular points on the standard $(0,1)$ Plücker chart.*

**Theorem 2 (Galois-equivariant Weil representation and $\mathbb{Q}$-rational rank-$1$ projectors).** *Over $K = \mathbb{Q}(\zeta_{11})$, the $5$-dimensional Weil representation $\xi \colon \mathrm{PSL}_2(\mathbb{F}_{11}) \to \mathrm{SL}_5(K)$ with Fourier kernel $\xi(S)_{i,j} = -(\zeta^{2\cdot 9^{i+j}} - \zeta^{-2\cdot 9^{i+j}})/\sqrt{-11}$ induces a faithful exterior-square representation $\Lambda^2 \xi \colon \mathrm{PSL}_2(\mathbb{F}_{11}) \hookrightarrow \mathrm{SO}(Q_5, K)$ of order $660$ satisfying exact Galois equivariance*
$$\sigma_k\bigl(\Lambda^2 \xi(g)\bigr) = \Lambda^2 \xi\bigl(\mathrm{diag}(k,1)\, g\, \mathrm{diag}(k,1)^{-1}\bigr) \qquad (\sigma_k \in \mathrm{Gal}(K/\mathbb{Q}),\; k \in (\mathbb{Z}/11\mathbb{Z})^\times).$$
*Let $J := J^5(X^5_{\mathcal{A}})_{\mathbb{Q}}$ be the distinguished $\mathbb{Q}$-model of the intermediate Jacobian of $X^5_{\mathcal{A}}$ [3, Theorem A]. The two explicit group-algebra elements $u_+, u_- \in \mathbb{Q}[\mathrm{PSL}_2(\mathbb{F}_{11})]$ defined in Section 3.2 induce orthogonal $\mathrm{Gal}(K/\mathbb{Q})$-invariant rank-$1$ idempotents $e_+, e_- \in \mathrm{End}^0_{\mathbb{Q}}(J)$, cutting out $\mathbb{Q}$-rational elliptic curve isogeny factors $E_+, E_- \subset J$.*

**Theorem 3 (Disproof of the CM expectation and exact Weil-restriction decomposition).** *The complex elliptic curve $E$ in $J(X^3_{\mathcal{A}})_{\mathbb{C}} \cong J(X^5_{\mathcal{A}})_{\mathbb{C}} \sim_{\mathbb{C}} E^{10}$ is **non-CM** and isogenous over $\mathbb{C}$ to $E_{121.\mathrm{c}, \mathbb{C}}$, disproving the CM conjecture of [2, Section 5.2]. Over $\mathbb{Q}$, the distinguished intermediate Jacobian $J = J^5(X^5_{\mathcal{A}})_{\mathbb{Q}}$ satisfies*
$$J \sim_{\mathbb{Q}} \mathrm{Res}_{K/\mathbb{Q}}(E_{121.\mathrm{c}, K}) \cong_{\mathbb{Q}} \mathrm{Res}_{K/\mathbb{Q}}(E_{121.\mathrm{a}, K}).$$
*In particular:*
1. *For every prime $p \neq 11$, $\mathrm{Tr}(\mathrm{Frob}_p \mid H^1(J_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell)) = 10\,a_p(E_{121.\mathrm{c}})$ if $p \equiv 1 \pmod{11}$ and $0$ otherwise; at the split primes $p = 23$ and $p = 67$, the ordinary Frobenius fields are $\mathbb{Q}(\sqrt{-22}) \neq \mathbb{Q}(\sqrt{-66})$, certifying non-CM unconditionally without invoking $j$-invariants.*
2. *The fivefold $X^5_{\mathcal{A}}$ admits no smooth proper model over $\mathbb{Z}_{11}$; hence $p = 11$ is the unique prime of bad reduction of $X^5_{\mathcal{A}}$ over $\mathbb{Q}$.*

**Theorem 4 (Motivated Mumford--Tate Conjecture for all mixed products and Rational Hodge Conjecture for odd partners).** *Let $\mathcal{F}_{\mathcal{A}}$ be the family consisting of all smooth Gushel--Mukai varieties of dimensions $n \in \{3, 4, 5, 6\}$ (ordinary or special) associated to the Lagrangian $\mathcal{A}$, together with the smooth double EPW sextic $\widetilde{Y}_{\mathcal{A}}$, and let $\mathcal{F}_{\mathcal{A}}^{\mathrm{odd}} \subset \mathcal{F}_{\mathcal{A}}$ be the subfamily of odd-dimensional smooth GM partners ($n \in \{3, 5\}$).*
1. *For every finite mixed product $Z = \prod_{j=1}^m Z_j$ with $Z_j \in \mathcal{F}_{\mathcal{A}}$, the motivated Mumford--Tate Conjecture (and hence the Mumford--Tate Conjecture over every finitely generated subfield $k \subset \mathbb{C}$ over which the factors are defined) holds for $Z$. In particular, for every such mixed product $Z$, the Rational Hodge Conjecture and the Tate Conjecture are equivalent in every degree.*
2. *For every finite product $Z = \prod_{j=1}^m Z_j$ with $Z_j \in \mathcal{F}_{\mathcal{A}}^{\mathrm{odd}}$, the Rational Hodge Conjecture holds in every cohomological degree $H^{2p}(Z, \mathbb{Q})$.*

*(Remark on novelty: Both parts of Theorem 4 are assembled here as a corollary of existing geometric and Tannakian results: Part 1 follows formally from $J(Z_j)_{\mathbb{C}} \sim_{\mathbb{C}} E^{10}$ [2, Proposition 5.8], MTC for elliptic curves (with or without CM, [4, 5]), Fu--Moonen [6], Floccari--Fu--Zhang [7], and Commelin [8] after passing to a finite extension, without requiring our identification of $E$ or disproof of CM; and Part 2 follows formally from [2, Proposition 5.8] and [6, Proposition 7.1], since all powers of any elliptic curve satisfy RHC. Our independent new arithmetic contribution is concentrated in Theorems 1--3.)*

### 1.2 Claim Ledger

| Claim | Status | Verification / Source |
|---|---|---|
| Smoothness of the integral models of $X^3_{\mathcal{A}}, X^5_{\mathcal{A}}$ over $\mathbb{Z}[1/11]$ and explicit $\mathbb{F}_{11}$-singular points | **Proved here** | Audited `_buchberger` localization + mod-$p$ Gröbner bases across all $20$ Plücker charts + explicit $\mathbb{F}_{11}$-singular points (`verify_track56_gm_psl2_11.py`, `smoothness()`) |
| Closed-form $\mathrm{PSL}_2(\mathbb{F}_{11})$ Weil rep ($9^{i+j}$ kernel; $4^{i+j}$ failure), Galois equivariance, rational rank-$1$ projectors $e_\pm$, and explicit $10$-dim Artin rep on $Be_+$ | **Proved here** | Exact arithmetic over $K = \mathbb{Q}(\zeta_{11})$ (`weil()`) |
| Distinguished $\mathbb{Q}$-model $J = J^5(X^5_{\mathcal{A}})_{\mathbb{Q}}$, Galois-equivariant $\ell$-adic realization, and functoriality | **Cited** | Achter--Casalaina-Martin--Vial [3, Theorem A and Proposition 5.1] + [9, Theorem 1.1] |
| Exact $\mathbb{F}_p$-point counts on $X^3_{\mathcal{A}}$ ($10$ primes $\le 199$) and $X^5_{\mathcal{A}}$ ($6$ primes $\le 67$) | **Proved here** | Exact integer/Legendre counters (`count_x3`, `count_x5`, cross-checked by brute-force RREF enumeration at $p \in \{3,5\}$) |
| Self-contained exhaustion of conductor $\mid 121$ elliptic isogeny classes over $\mathbb{Q}$ and non-CM proof ($\mathbb{Q}(\sqrt{-22}) \neq \mathbb{Q}(\sqrt{-66})$) | **Proved here** | Genus formula $g(X_0(11))=1, g(X_0(121))=6$ + 5 minimal Weierstrass representatives + modularity [10, 11] (`arithmetic()`) |
| $J(X^5_{\mathcal{A}})_{\mathbb{Q}} \sim_{\mathbb{Q}} \mathrm{Res}_{K/\mathbb{Q}}(E_{121.\mathrm{c}, K})$ and unique bad prime $p=11$ for $X^5_{\mathcal{A}}$ | **Proved here** | Linear Artin rep on $M = Be_+$ ($\mathrm{Tr}(\rho(\sigma_k)) = 10\delta_{k,1}$) + Faltings [12] + Néron--Ogg--Shafarevich |
| Odd-dimensional GM Chow-motivic decomposition; even-dimensional GM André-motivic abelianity & MTC | **Cited** | Fu--Moonen [6, Proposition 7.1, Theorem 6.2, Remark 6.3] |
| $\mathrm{K3}^{[2]}$-type André-motivic abelianity & motivated MTC for $\widetilde{Y}_{\mathcal{A}}$; Tannakian closure of MTC | **Cited** | Floccari--Fu--Zhang [7, Corollary 1.16, Proposition 7.6, Theorem 7.9] + Commelin [8, Theorem 10.3] |
| Motivated MTC for all mixed products of $\mathcal{F}_{\mathcal{A}}$; all-powers RHC for $\mathcal{F}_{\mathcal{A}}^{\mathrm{odd}}$ | **Proved here** | Tannakian closure [8, Thm. 10.3] + Serre [4] / Pohlmann [5] / [6] / [7]; Weyl FFT on $E_{121.\mathrm{c}}^N$ |
| All-powers RHC for mixed products containing even-dimensional GM or $\widetilde{Y}_{\mathcal{A}}$ factors | **Open** | Would follow from algebraicity (not merely André-motivation) of the Kuga--Satake correspondence for $T \simeq \langle 22, 22 \rangle$ (open in general for even-dimensional GM varieties; cf. [6, Remark 6.3]) |

---

## 2. Explicit Integral Models and Good Reduction over $\mathbb{Z}[1/11]$

**Definition 1 (Explicit integral models).** Let $V_5 = \bigoplus_{i=0}^4 \mathbb{Z} e_i$ with Plücker coordinates $x_{ij}$ ($0 \le i < j \le 4$) on $\mathbb{P}(\bigwedge^2 V_5) \cong \mathbb{P}^9_{\mathbb{Z}}$, ordered lexicographically as
$$(x_0,\dots,x_9) = (x_{01}, x_{02}, x_{03}, x_{04}, x_{12}, x_{13}, x_{14}, x_{23}, x_{24}, x_{34}).$$
Following Debarre--Mongardi [2, Proposition 3.1 and Section 3.3], where the $5$-dimensional hyperplane is $V_\xi = \langle e_1,\dots,e_5 \rangle \subset V_6$ (reindexed here to $0,\dots,4$) for $X^5_{\mathcal{A}}$ and $V_5 = \langle e_0, e_1, e_2, e_3, e_4 \rangle \subset V_6$ (satisfying $\dim(\mathcal{A} \cap \bigwedge^3 V_5) = 2$) for $X^3_{\mathcal{A}}$, we define over $\mathbb{Z}$:
1. The ordinary GM fivefold $X^5_{\mathcal{A}} := \mathrm{Gr}(2, V_5) \cap Q_5 \subset \mathbb{P}^9_{\mathbb{Z}}$, where $Q_5$ is cut out by ([2, Proposition 3.1, eq. (9)])
   $$q_5(x) := x_{01}x_{02} + x_{12}x_{13} + x_{23}x_{24} - x_{34}x_{03} + x_{04}x_{14} = 0.$$
2. The ordinary GM threefold $X^3_{\mathcal{A}} := \mathrm{Gr}(2, V_5) \cap P \cap Q'_5 \subset \mathbb{P}^9_{\mathbb{Z}}$, where $P$ is the codimension-$2$ linear subspace ([2, Section 3.3])
   $$x_{03} + x_{12} = 0, \qquad x_{04} - x_{23} = 0,$$
   and $Q'_5$ is cut out by $x_{01}x_{02} - x_{13}x_{14} - x_{24}x_{34} = 0$.

### Proof of Theorem 1

Cover $\mathrm{Gr}(2,5)$ over $\mathbb{Z}$ by the $10$ standard affine Plücker charts $U_{ij} \cong \mathbb{A}^6_{\mathbb{Z}}$ ($0 \le i < j \le 4$), where a $2$-plane is represented by the $2 \times 5$ matrix having the $2 \times 2$ identity in columns $(i,j)$ and six free affine coordinates $u_0,\dots,u_5$ in the remaining columns. On each chart $U_{ij}$, the defining equations $F = (f_1,\dots,f_c)$ ($c = 1$ for $X^5_{\mathcal{A}}$, expected local dimension $5$; $c = 3$ for $X^3_{\mathcal{A}}$, expected local dimension $3$) lie in $\mathbb{Z}[u_0,\dots,u_5]$, and the Jacobian rank-drop ideal is
$$I_{\mathrm{sing}}^{(ij)} := \bigl(F,\; \text{all } c \times c \text{ minors of } \mathrm{Jac}_u(F)\bigr) \subset \mathbb{Z}[u_0,\dots,u_5].$$
We execute SymPy's explicit classical Buchberger algorithm (`sympy.polys.groebnertools.groebner(..., method="buchberger")`, dispatching directly to `_buchberger`) over $\mathbb{Q}$ in `grevlex` order using the instrumented rational domain `AuditQQ`. Inspecting SymPy 1.14's `_buchberger` implementation confirms that every scalar division during the algorithm passes exclusively through `PolyElement.rem` (`_term_div` $\to$ `domain.quo`) and `PolyElement.monic` (`quo_ground` $\to$ `domain.quo`), while `spoly` performs only monomial multiplication and polynomial subtraction; `AuditQQ` intercepts `quo`, `exquo`, and `invert` and records $|b.\mathrm{numerator}|$ for every nonzero rational divisor $b$. Because all input generators lie in $\mathbb{Z}[u_0,\dots,u_5]$, every intermediate polynomial denominator is a product of previously inverted numerators. Hence, setting $N_{ij} := \mathrm{lcm}(\text{recorded divisor numerators})$, every step of `_buchberger` remains valid over the localized ring $\mathbb{Z}[1/N_{ij}][u_0,\dots,u_5]$. On all $20$ charts ($10$ for $X^3_{\mathcal{A}}$ and $10$ for $X^5_{\mathcal{A}}$), `_buchberger` outputs $[1]$, which certifies
$$I_{\mathrm{sing}}^{(ij)}\,\mathbb{Z}[1/N_{ij}, u_0, \dots, u_5] = (1),$$
equivalently $N_{ij}^r \in I_{\mathrm{sing}}^{(ij)} \cap \mathbb{Z}$ for some integer $r \ge 1$. Therefore $X^d_{\mathcal{A}} \cap U_{ij}$ has full Jacobian rank $c$ everywhere over $\mathbb{F}_p$ (and is thus smooth of relative dimension $6-c$ over $\mathbb{Z}_{(p)}$) for every prime $p \nmid N_{ij}$.

For every prime $p \mid N_{ij}$ on each of the $20$ charts (including $p = 2, 3$), we compute the exact `grevlex` Gröbner basis of $I_{\mathrm{sing}}^{(ij)} \bmod p$ over $\mathbb{F}_p[u_0,\dots,u_5]$. In all $20$ cases, $11 \mid N_{ij}$ and the modular Gröbner basis equals $[1]$ if and only if $p \neq 11$. At $p = 11$, the `01`-chart Jacobian ideals vanish explicitly at the $\mathbb{F}_{11}$-rational points
$$(u_0,\dots,u_5) = (4, 3, 3, 1, 4, 2) \in X^3_{\mathcal{A}}(\mathbb{F}_{11}) \quad (\mathrm{rk}\,\mathrm{Jac} = 2 < 3), \qquad (u_0,\dots,u_5) = (6, 6, 9, 1, 7, 2) \in X^5_{\mathcal{A}}(\mathbb{F}_{11}) \quad (\mathrm{rk}\,\mathrm{Jac} = 0 < 1),$$
certified directly in `smoothness()`. Thus both displayed integral models are smooth over $\mathbb{Z}[1/11]$ and singular over $\mathbb{F}_{11}$. $\square$

---

## 3. Galois-Equivariant Weil Representation and $\mathbb{Q}$-Rational Projectors

### 3.1 Closed-form $\mathrm{PSL}_2(\mathbb{F}_{11})$ action and Fourier-kernel correction

Let $K = \mathbb{Q}(\zeta_{11})$ with $\zeta = \zeta_{11}$, and set $\sqrt{-11} := 1 + 2(\zeta + \zeta^3 + \zeta^4 + \zeta^5 + \zeta^9) \in K$, satisfying $(\sqrt{-11})^2 = -11$. Take the generators of $G = \mathrm{PSL}_2(\mathbb{F}_{11})$ from [2, Appendix B]:
$$a = \begin{pmatrix} 5 & 0 \\ 0 & 9 \end{pmatrix}, \qquad c = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad S = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix},$$
of orders $5, 11, 2$ respectively. On $V_5 = K^5$, define
$$\xi(a)e_i = e_{i+1}, \qquad \xi(c)e_i = \zeta^{4^i} e_i, \qquad \xi(S)_{i,j} = -\frac{\zeta^{2\cdot 9^{i+j}} - \zeta^{-2\cdot 9^{i+j}}}{\sqrt{-11}} \quad (0 \le i,j \le 4).$$

**Remark 1 (Fourier-kernel base correction).** Replacing the base $9$ by $4$ in $\xi(S)_{i,j}$ (using $\zeta^{\pm 2 \cdot 4^{i+j}}$) fails to preserve the quadric $Q_5$: the $(0,0)$-entry of $(\Lambda^2\xi(S)_{\text{base }4})^T Q_5 (\Lambda^2\xi(S)_{\text{base }4}) - Q_5$ is nonzero (certified in `weil()`). With base $9$ (and the overall minus sign fixing the $5$-dimensional Bruhat relations, which cancels in $\Lambda^2\xi(S)$), the exterior-square matrices $\Lambda^2\xi(a)$, $\Lambda^2\xi(c)$, $\Lambda^2\xi(S)$ preserve the symmetric Gram matrix of $q_5$ identically.

Enumerating all $660$ Bruhat normal forms $B_0 \cup B_0 S U$ of $\mathrm{PSL}_2(\mathbb{F}_{11})$ (where $B_0 = \langle c, a \rangle$ has order $55$ and $U = \langle c \rangle$ has order $11$), `weil()` verifies symbolically over $K$ that $\xi(a)^5 = \xi(c)^{11} = \xi(S)^2 = I_5$, $\xi(a)\xi(c)\xi(a)^4 = \xi(c)^3$, $\xi(S)\xi(a) = \xi(a)^4\xi(S)$, and $\xi(S)\xi(c)^i\xi(S) = \xi(S c^i S)$ for all $1 \le i \le 10$. Since $G = \mathrm{PSL}_2(\mathbb{F}_{11})$ is simple and $\Lambda^2\xi(c) \neq I_{10}$, the representation $r_W := \Lambda^2\xi \colon G \hookrightarrow \mathrm{SO}(Q_5, K)$ is faithful of image order $660$, inducing a faithful geometric action $r_X \colon G \hookrightarrow \mathrm{Aut}_K(X^5_{\mathcal{A}, K})$.

### 3.2 Galois equivariance and $\mathbb{Q}$-rational rank-$1$ projectors

Let $\sigma_k \in \mathrm{Gal}(K/\mathbb{Q})$ denote the automorphism $\zeta \mapsto \zeta^k$ for $k \in (\mathbb{Z}/11\mathbb{Z})^\times$, and let $\phi_k(g) := \mathrm{diag}(k,1)\, g\, \mathrm{diag}(k,1)^{-1}$ on $G$. Since $2$ is a primitive root modulo $11$, $\mathrm{Gal}(K/\mathbb{Q}) = \langle \sigma_2 \rangle$. Direct symbolic verification on the three generators $g \in \{a, c, S\}$ confirms
$$\sigma_2\bigl(r_W(g)\bigr) = r_W\bigl(\phi_2(g)\bigr),$$
and iterating $\sigma_2$ yields $\sigma_k(r_W(g)) = r_W(\phi_k(g))$ for all $k \in (\mathbb{Z}/11\mathbb{Z})^\times$ and all $g \in G$. Consequently, the geometric automorphisms of $X^5_{\mathcal{A}, K}$ satisfy ${}^{\sigma_k} r_X(g) = r_X(\phi_k(g))$.

**Definition 2 (Group-algebra projector lifts).** In $\mathbb{Q}[G]$, let $u_{\langle a \rangle} := \frac{1}{5}\sum_{i=0}^4 a^i$, and set $g_1 := \begin{pmatrix}1 & 1 \\ 1 & 2\end{pmatrix}$, $g_2 := \begin{pmatrix}1 & -1 \\ -1 & 2\end{pmatrix} \in G$. Define
$$u_M := \frac{5}{3}\, u_{\langle a \rangle}(g_1 + g_2)\, u_{\langle a \rangle}, \qquad u_+ := \frac{1}{2}(u_{\langle a \rangle} + u_M), \qquad u_- := \frac{1}{2}(u_{\langle a \rangle} - u_M).$$
*(Note that $u_+, u_-$ are not idempotents in $\mathbb{Q}[G]$ itself; rather, their images in the simple quotient $B \cong M_{10}(\mathbb{Q})$ are orthogonal rank-$1$ idempotents.)*

Exact arithmetic over $K$ in `weil()` certifies that the matrices $P_\pm := r_W(u_\pm) \in \mathrm{End}_K(W_{10})$ satisfy:
1. $P_+^2 = P_+$, $P_-^2 = P_-$, and $P_+ P_- = P_- P_+ = 0$;
2. $\mathrm{Tr}(P_+) = \mathrm{Tr}(P_-) = 1$;
3. Every entry of $P_+$ and $P_-$ lies in $\mathbb{Q}$, and $\sigma_2(P_\pm) = P_\pm$, so $r_W(\phi_k(u_\pm) - u_\pm) = 0$ for all $k \in (\mathbb{Z}/11\mathbb{Z})^\times$.

### Proof of Theorem 2

By Achter--Casalaina-Martin--Vial [3, Theorem A], the algebraic intermediate Jacobian $J^5_a(X^5_{\mathcal{A}, \mathbb{C}})$ admits a unique distinguished model $J := J^5(X^5_{\mathcal{A}})_{\mathbb{Q}}$ over $\mathbb{Q}$ for which the Abel--Jacobi map is $\mathrm{Aut}(\mathbb{C}/\mathbb{Q})$-equivariant, together with an algebraic correspondence $\Gamma \in \mathrm{CH}^{12}(J \times_{\mathbb{Q}} X^5_{\mathcal{A}})$ inducing a split $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$-equivariant inclusion
$$\Gamma_* \colon H^1(J_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell) \hookrightarrow H^5(X^5_{\mathcal{A}, \overline{\mathbb{Q}}}, \mathbb{Q}_\ell)(2)$$
with image $N^2 H^5(X^5_{\mathcal{A}, \overline{\mathbb{Q}}}, \mathbb{Q}_\ell)(2)$. For the smooth GM fivefold $X^5_{\mathcal{A}}$, the Abel--Jacobi map is surjective onto the full $10$-dimensional intermediate Jacobian ($J^5_a(X^5_{\mathcal{A}, \mathbb{C}}) = J^5(X^5_{\mathcal{A}, \mathbb{C}})$, [9, Theorem 1.1] and [6, Theorem 4.4]), so $\dim_{\mathbb{Q}_\ell} H^1(J_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell) = 20 = b_5(X^5_{\mathcal{A}})$ and $\Gamma_*$ is a $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$-equivariant **isomorphism**.

By [3, Proposition 5.1], the distinguished model is functorial for morphisms over $K$: each $K$-automorphism $r_X(g)$ induces $r_J(g) := r_X(g)_* \in \mathrm{Aut}_K(J_K)$, and $\mathrm{Aut}(\mathbb{C}/\mathbb{Q})$-equivariance of the Abel--Jacobi map yields ${}^{\sigma_k} r_J(g) = r_J(\phi_k(g))$ for every $\sigma_k \in \mathrm{Gal}(K/\mathbb{Q})$. By Debarre--Mongardi [2, Section 5.2 and Propositions A.7 and A.8], the analytic representation of $G$ on $T_{J_{\mathbb{C}}, 0}$ is the irreducible $10$-dimensional representation $W_{10} = \bigwedge^2 V_\xi$ (which is self-dual, so passing between tangent and cotangent representations causes no obstruction). Because $W_{10}$ is irreducible over $\mathbb{C}$ and realizable over $\mathbb{Q}$ (Schur index $1$, [2, Appendix B]), the image
$$B := \mathrm{im}\bigl(r_J \colon \mathbb{Q}[G] \longrightarrow \mathrm{End}^0_K(J)\bigr)$$
is isomorphic as a $\mathbb{Q}$-algebra to $M_{10}(\mathbb{Q})$, with scalar extension $B \otimes_{\mathbb{Q}} K \cong \mathrm{End}_K(W_{10})$, and $\ker(r_J) = \ker(r_W)$ in $\mathbb{Q}[G]$. Since $r_W(\phi_k(u_\pm) - u_\pm) = 0$, we have $\phi_k(u_\pm) - u_\pm \in \ker(r_J)$, so the idempotents $e_\pm := r_J(u_\pm) \in B$ satisfy ${}^{\sigma_k} e_\pm = e_\pm$ for all $\sigma_k \in \mathrm{Gal}(K/\mathbb{Q})$. By Galois descent for morphisms of abelian varieties, $e_+, e_- \in \mathrm{End}^0_{\mathbb{Q}}(J)$. Since $e_\pm$ have rank $1$ on $T_{J_{\mathbb{C}}, 0}$, their images $E_+ := \mathrm{im}(e_+)$ and $E_- := \mathrm{im}(e_-)$ are $1$-dimensional abelian subvarieties (elliptic curves) of $J$ defined over $\mathbb{Q}$. $\square$

---

## 4. Exact Point Counts, Level-$121$ Modularity Exhaustion, and Disproof of CM

### 4.1 Self-contained exhaustion of conductor-$121$ elliptic isogeny classes over $\mathbb{Q}$

By Theorem 1, $X^5_{\mathcal{A}}$ has good reduction at every prime $p \neq 11$. By smooth proper base change and the $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$-isomorphism $H^1(J_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell) \cong H^5(X^5_{\mathcal{A}, \overline{\mathbb{Q}}}, \mathbb{Q}_\ell)(2)$ from Section 3.2, $H^1(J_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell)$ and its direct summand $H^1(E_{+,\overline{\mathbb{Q}}}, \mathbb{Q}_\ell)$ are unramified at every prime $p \neq 11$ (for $\ell \neq p$). By the Néron--Ogg--Shafarevich criterion, $E_+$ has good reduction at every $p \neq 11$ (including $p = 2, 3$). Since $11 \ge 5$, wild ramification cannot occur for an elliptic curve over $\mathbb{Q}$ at $p = 11$, so the conductor $N(E_+)$ divides $11^2 = 121$; moreover $N(E_+) > 1$ because $S_2(\mathrm{SL}_2(\mathbb{Z})) = 0$. By modularity of elliptic curves over $\mathbb{Q}$ [10, 11], $E_+$ corresponds to a rational weight-$2$ newform of level $11$ or $121$.

Because $x^2 + 1 \not\equiv 0$ and $x^2 + x + 1 \not\equiv 0 \pmod{11}$ have no roots, $X_0(11)$ and $X_0(121)$ have no elliptic points of order $2$ or $3$; the classical genus formula gives
$$g(X_0(11)) = 1, \qquad g(X_0(121)) = 6, \qquad \dim S_2^{\mathrm{new}}(\Gamma_0(121)) = 6 - 2\cdot 1 = 4.$$
Table 1 lists five explicit minimal Weierstrass models over $\mathbb{Q}$ certified in `arithmetic()`. Each has $\Delta = -11^k$ with $1 \le k < 12$ (hence minimal at $11$ and good outside $11$), with $11 \nmid c_4$ for `11.a1` (multiplicative reduction, conductor $11$) and $11 \mid c_4$ for the four remaining curves (additive reduction, conductor $121$). Their trace vectors $(a_2, a_3, a_5, a_7)$ are pairwise distinct, so their associated normalized newforms are linearly independent and span $S_2(\Gamma_0(11)) \oplus S_2^{\mathrm{new}}(\Gamma_0(121))$. Thus Table 1 lists a complete set of representatives for **all** $\mathbb{Q}$-isogeny classes of elliptic curves over $\mathbb{Q}$ with conductor dividing $121$.

| LMFDB Label | Weierstrass $(a_1,a_2,a_3,a_4,a_6)$ | $\Delta$ | $j$ | $(a_2, a_3, a_5, a_7)$ | $a_{23}$ |
|---|---|---|---|---|---|
| `11.a1` | $(0,-1,1,-10,-20)$ | $-11^5 = -161051$ | $-122023936/161051$ | $(-2, -1, 1, -2)$ | $-1$ |
| `121.a2` | $(1,1,1,-305,7888)$ | $-11^{10} = -25937424601$ | $-121$ | $(-1, 2, 1, 2)$ | **$2$** |
| `121.b1` | $(0,-1,1,-7,10)$ | $-11^3 = -1331$ | $-32768$ | $(0, -1, -3, 0)$ | $-9$ |
| `121.c2` | $(1,1,0,-2,-7)$ | $-11^4 = -14641$ | $-121$ | $(1, 2, 1, -2)$ | **$2$** |
| `121.d1` | $(0,-1,1,-40,-221)$ | $-11^7 = -19487171$ | $-4096/11$ | $(2, -1, 1, 2)$ | $-1$ |

*Table 1: Complete list of representatives for the five $\mathbb{Q}$-isogeny classes of elliptic curves over $\mathbb{Q}$ with conductor dividing $121$. The curve `121.b1` is the CM curve $E_\lambda$ ($j = -32768$) conjectured in [2, Section 5.2], which fails $a_{23} = 2$. Moreover, `121.a2` and `121.c2` satisfy $(c_4, c_6, \Delta)_{121.\mathrm{a2}} = ((-11)^2 c_4, (-11)^3 c_6, (-11)^6 \Delta)_{121.\mathrm{c2}}$, so they are exact $(-11)$-quadratic twists and become isomorphic over $\mathbb{Q}(\sqrt{-11}) \subset K$.*

### 4.2 Exact $\mathbb{F}_p$-point counts on $X^3_{\mathcal{A}}$ and $X^5_{\mathcal{A}}$

For $d \in \{3, 5\}$, the Gushel inclusion $\gamma \colon X^d_{\mathcal{A}} \hookrightarrow \mathrm{Gr}(2, V_5)$ is defined over $\mathbb{Z}[1/11]$ and induces a surjection $\gamma^* \colon H^k(\mathrm{Gr}(2, V_5)_{\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell) \twoheadrightarrow H^k(X^d_{\mathcal{A}, \overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)$ in all degrees $k \neq d$ ([6, Section 7] and smooth proper base change at $p \neq 11$). Since $H^*(\mathrm{Gr}(2, V_5)_{\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)$ is spanned by $\mathbb{F}_p$-rational Schubert cycles on which $\mathrm{Frob}_p$ acts as $p^i$ in degree $2i$, the non-middle cohomology contributes exactly $\sum_{i=0}^d b_{2i}(X^d_{\mathcal{A}}) p^i$ with $b_{2i}(X^3_{\mathcal{A}}) = (1,1,1,1)$ and $b_{2i}(X^5_{\mathcal{A}}) = (1,1,2,2,1,1)$. By the Lefschetz trace formula and the Galois-equivariant isomorphism $H^1(J(X^d_{\mathcal{A}})_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell) \cong H^d(X^d_{\mathcal{A}, \overline{\mathbb{Q}}}, \mathbb{Q}_\ell)(\lfloor d/2 \rfloor)$ ([3, Theorem A]), every good prime $p \neq 11$ satisfies
$$t_1\bigl(J(X^d_{\mathcal{A}})_{\mathbb{F}_p}\bigr) := \mathrm{Tr}\bigl(\mathrm{Frob}_p \mid H^1(J(X^d_{\mathcal{A}})_{\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)\bigr) = \frac{\sum_{i=0}^d b_{2i}(X^d_{\mathcal{A}})\, p^i - |X^d_{\mathcal{A}}(\mathbb{F}_p)|}{p^{\lfloor d/2 \rfloor}}.$$

To evaluate $|X^d_{\mathcal{A}}(\mathbb{F}_p)|$ for odd primes $p \neq 11$ in $O(p^3)$ exact integer operations, we partition $\mathrm{Gr}(2,5)(\mathbb{F}_p)$ into its $10$ disjoint reduced-row-echelon Schubert cells:
- For $X^5_{\mathcal{A}}$ (`count_x5`), fixing the first row of the $2 \times 5$ matrix leaves an affine quadratic equation in the free entries of the second row, whose $\mathbb{F}_p$-solution count is computed exactly via symmetric diagonalization and Legendre symbols (`affine_zeros`).
- For $X^3_{\mathcal{A}}$ (`count_x3`), eliminating the two linear equations $x_{12} = -x_{03}$ and $x_{23} = x_{04}$ on each Schubert cell reduces the open `(0,1)` cell to the quadratic $-da\,c^2 + (a^2 f + dbf - b)c + (d - ab f^2) = 0$ (with $f = a^2 - bd$) in the remaining coordinate $c$, the `(0,2)` cell to $ac^2 - b^2 c - a^3 b = 0$, and the eight lower-dimensional cells to four nonempty contributions $p, 2p-1, 1, 1$ totaling $3p + 1$.

Both counters are cross-checked against brute-force enumeration of all RREF $2$-planes in $\mathrm{Gr}(2,5)(\mathbb{F}_p)$ at $p \in \{3, 5\}$, yielding Table 2.

| $p$ | $|X^3_{\mathcal{A}}(\mathbb{F}_p)|$ | $t_1(J(X^3_{\mathcal{A}}))$ | $|X^5_{\mathcal{A}}(\mathbb{F}_p)|$ | $t_1(J(X^5_{\mathcal{A}}))$ | $a_p(E_{121.\mathrm{c}})$ |
|---|---|---|---|---|---|
| $3$ | $40$ | $0$ | $400$ | $0$ | $2$ |
| $5$ | $156$ | $0$ | $4{,}056$ | $0$ | $1$ |
| $7$ | $400$ | $0$ | $20{,}000$ | $0$ | $-2$ |
| $13$ | $2{,}380$ | $0$ | $404{,}600$ | $0$ | $1$ |
| $17$ | $5{,}220$ | $0$ | --- | --- | $-2$ |
| $19$ | $7{,}240$ | $0$ | --- | --- | $-2$ |
| **$23$** | **$12{,}260$** | **$20$** | **$6{,}731{,}020$** | **$20$** | **$2$** |
| **$67$** | **$303{,}980$** | **$20$** | **$1{,}370{,}797{,}020$** | **$20$** | **$2$** |
| **$89$** | **$720{,}990$** | **$-90$** | --- | --- | **$-9$** |
| **$199$** | **$7{,}872{,}640$** | **$240$** | --- | --- | **$24$** |

*Table 2: Exact $\mathbb{F}_p$-point counts and normalized Frobenius traces on $X^3_{\mathcal{A}}$ and $X^5_{\mathcal{A}}$. Split primes $p \equiv 1 \pmod{11}$ are highlighted in bold.*

### Proof of Theorem 3

Let $J = J^5(X^5_{\mathcal{A}})_{\mathbb{Q}}$, $B = \mathrm{im}(r_J \colon \mathbb{Q}[G] \to \mathrm{End}^0_K(J)) \cong M_{10}(\mathbb{Q})$, and $e := e_+ \in B \cap \mathrm{End}^0_{\mathbb{Q}}(J)$ as in Theorem 2, with $E_+ = \mathrm{im}(e) \subset J$.

1. **Explicit $10$-dimensional Artin representation on $M := B e$:**
   Define the $10$-dimensional $\mathbb{Q}$-vector space $M := B e \subset B$. Since $B$ is $\mathrm{Gal}(K/\mathbb{Q})$-stable (${}^{\sigma_k} r_J(g) = r_J(\phi_k(g)) \in B$) and $e$ is $\mathrm{Gal}(K/\mathbb{Q})$-fixed, the Galois group $\Gamma := \mathrm{Gal}(K/\mathbb{Q})$ acts **linearly** on $M$ by
   $$\rho(\sigma)(be) := {}^{\sigma}b \cdot e \qquad (\sigma \in \Gamma,\; be \in M).$$
   By Morita equivalence for $B \cong M_{10}(\mathbb{Q})$, evaluation gives a $\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$-equivariant isomorphism of $\ell$-adic Tate modules
   $$M \otimes_{\mathbb{Q}} V_\ell(E_+) \xrightarrow{\sim} V_\ell(J), \qquad be \otimes v \longmapsto (be)(v),$$
   and over $K$ this yields $J_K \sim_K (E_{+, K})^{10}$. Let $C \in \mathrm{End}_{\mathbb{Q}}(M)$ denote left multiplication by $r_J(c)$. By Theorem 2, ${}^{\sigma_k} r_J(c) = r_J(c^k)$, so $\rho(\sigma_k) C \rho(\sigma_k)^{-1} = C^k$ for all $k \in (\mathbb{Z}/11\mathbb{Z})^\times$. Since $r_W(c)$ has the $10$ distinct primitive $11$th roots of unity $\{\zeta^m : m \in (\mathbb{Z}/11\mathbb{Z})^\times\}$ as eigenvalues on $W_{10}$, the characteristic polynomial of $C$ on $M$ is $\Phi_{11}(T) = \sum_{j=0}^{10} T^j$ (also verified explicitly on a rational basis of $M$ in `weil()`). Over $K$, $\rho(\sigma_k)$ maps the $\zeta^m$-eigenline of $C$ to the $\zeta^{k^{-1}m}$-eigenline, leaving no eigenline fixed whenever $k \not\equiv 1 \pmod{11}$. Hence
   $$\mathrm{Tr}\bigl(\rho(\sigma_k)\bigr) = 10\,\delta_{k,1} \qquad (k \in (\mathbb{Z}/11\mathbb{Z})^\times),$$
   so $\rho$ is isomorphic as a $\mathbb{Q}[\Gamma]$-module to the regular representation $\mathbb{Q}[\Gamma] = \mathrm{Ind}_{\mathrm{Gal}(\overline{\mathbb{Q}}/K)}^{\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})}(\mathbf{1})$.

2. **Unconditional non-CM proof:**
   At every split prime $p \equiv 1 \pmod{11}$, $\mathrm{Frob}_p$ acts trivially on $K$, so $\rho(\mathrm{Frob}_p) = I_{10}$ and $t_1(J_{\mathbb{F}_p}) = 10\,a_p(E_+)$. From Table 2 at $p = 23$ and $p = 67$, we obtain $a_{23}(E_+) = 2$ and $a_{67}(E_+) = 2$. Since $23 \nmid 2$ and $67 \nmid 2$, $E_+$ has ordinary reduction at both primes. The Frobenius characteristic polynomials $T^2 - 2T + 23$ and $T^2 - 2T + 67$ have discriminants $-88 = -2^2 \cdot 22$ and $-264 = -2^2 \cdot 66$, generating **distinct** imaginary quadratic fields $\mathbb{Q}(\sqrt{-22}) \neq \mathbb{Q}(\sqrt{-66})$. Since any characteristic-$0$ CM field of an elliptic curve injects into the geometric endomorphism algebra of every ordinary reduction, $E_+$ is unconditionally **non-CM**. Because $J(X^3_{\mathcal{A}})_{\mathbb{C}} \cong J(X^5_{\mathcal{A}})_{\mathbb{C}} \sim_{\mathbb{C}} E_{+,\mathbb{C}}^{10}$, the elliptic curve $E$ in [2, Proposition 5.8] is isogenous over $\mathbb{C}$ to $E_{+,\mathbb{C}}$, hence non-CM. This disproves the CM conjecture of [2, Section 5.2].

3. **Modular identification and Weil-restriction isogeny:**
   By Table 1, among all five $\mathbb{Q}$-isogeny classes of conductor dividing $121$, only `121.a` and `121.c` satisfy $a_{23} = 2$. Since they are $(-11)$-quadratic twists and become isomorphic over $\mathbb{Q}(\sqrt{-11}) \subset K$, we have $E_{+, K} \sim_K E_{121.\mathrm{c}, K} \cong_K E_{121.\mathrm{a}, K}$. Substituting $\rho \cong \mathrm{Ind}_K^{\mathbb{Q}}(\mathbf{1})$ into the Morita isomorphism gives
   $$V_\ell(J) \cong V_\ell(E_+) \otimes_{\mathbb{Q}} \mathrm{Ind}_K^{\mathbb{Q}}(\mathbf{1}) \cong V_\ell\bigl(\mathrm{Res}_{K/\mathbb{Q}}(E_{+,K})\bigr) \cong V_\ell\bigl(\mathrm{Res}_{K/\mathbb{Q}}(E_{121.\mathrm{c}, K})\bigr).$$
   By Faltings' isogeny theorem [12], $J \sim_{\mathbb{Q}} \mathrm{Res}_{K/\mathbb{Q}}(E_{121.\mathrm{c}, K})$. In particular, $t_1(J_{\mathbb{F}_p}) = 10\,a_p(E_{121.\mathrm{c}})$ for $p \equiv 1 \pmod{11}$ and $0$ for $p \not\equiv 0, 1 \pmod{11}$.

4. **Unique prime of bad reduction for $X^5_{\mathcal{A}}$:**
   If $X^5_{\mathcal{A}}$ admitted any smooth proper model over $\mathbb{Z}_{11}$, smooth proper base change would imply that for a fixed prime $\ell \neq 11$, $H^5(X^5_{\mathcal{A}, \overline{\mathbb{Q}}}, \mathbb{Q}_\ell)$, $H^1(J_{\overline{\mathbb{Q}}}, \mathbb{Q}_\ell)$, and its direct summand $H^1(E_{+, \overline{\mathbb{Q}}}, \mathbb{Q}_\ell)$ are unramified at $11$. By the Néron--Ogg--Shafarevich criterion, $E_+$ would have good reduction at $11$ (contradicting $N(E_+) = 121$; equivalently, combined with good reduction at all $p \neq 11$, $E_+$ would have conductor $1$, contradicting $S_2(\mathrm{SL}_2(\mathbb{Z})) = 0$). Combined with Theorem 1, $p = 11$ is the unique prime of bad reduction of $X^5_{\mathcal{A}}$ over $\mathbb{Q}$. $\square$

---

## 5. Motivated Mumford--Tate and Rational Hodge Conjectures

### Proof of Theorem 4

1. **Motivated Mumford--Tate Conjecture for all finite mixed products:**
   Let $Z = \prod_{j=1}^m Z_j$ with $Z_j \in \mathcal{F}_{\mathcal{A}}$, defined over a finitely generated subfield $k \subset \mathbb{C}$. For any smooth projective variety $X$ over $k$ and prime $\ell$, the Mumford--Tate Conjecture asserts that Artin's comparison isomorphism identifies $\mathrm{MT}(H^*(X_{\mathbb{C}}, \mathbb{Q})) \otimes_{\mathbb{Q}} \mathbb{Q}_\ell$ with the **identity component** $G_\ell^0$ of the Zariski closure of the $\ell$-adic Galois image in $\mathrm{GL}(H^*(X_{\overline{k}}, \mathbb{Q}_\ell))$. Because $G_\ell^0$ is invariant under passing to a finite extension $k'/k$ ([6, Section 6.1 and Remark 6.1]), it suffices to prove the motivated Mumford--Tate Conjecture for $Z_{k'}$ over a suitable finite extension $k'/k$.

   By Commelin [8, Theorem 10.3] (see also Floccari--Fu--Zhang [7, Proof of Theorem 7.9]), the full subcategory of abelian André motives over $k'$ satisfying the Mumford--Tate Conjecture (equivalently, the motivated Mumford--Tate Conjecture) is a Tannakian subcategory of $\mathrm{AM}(k')$, closed under tensor products. It therefore suffices to check that each factor $Z_j \in \mathcal{F}_{\mathcal{A}}$ has an abelian André motive satisfying MTC after a finite extension of $k$:
   - *Odd-dimensional GM varieties ($n \in \{3, 5\}$):* By Fu--Moonen [6, Proposition 7.1], the Chow motive $\mathfrak{h}(Z_{j,\mathbb{C}})$ decomposes into Tate motives and $\mathfrak{h}^1(J(Z_{j,\mathbb{C}}))(-\lfloor n/2 \rfloor)$, and by Debarre--Mongardi [2, Proposition 5.8] and Theorem 3, $J(Z_{j,\mathbb{C}}) \sim_{\mathbb{C}} E_{121.\mathrm{c}, \mathbb{C}}^{10}$. Spreading out these algebraic correspondences and isogenies to a finite extension $k'/k$, the André motive $\mathcal{H}(Z_{j,k'})$ lies in the Tannakian subcategory generated by $\mathcal{H}^1(E_{121.\mathrm{c}, k'})$ and Tate motives, hence is abelian. Since $E_{121.\mathrm{c}}$ is a non-CM elliptic curve (Theorem 3), MTC holds for $E_{121.\mathrm{c}, k'}$ by Serre's Open Image Theorem [4] (its connected $\ell$-adic monodromy is $\mathrm{GL}_2(\mathbb{Q}_\ell)$).
   - *Even-dimensional GM varieties ($n \in \{4, 6\}$, ordinary or special):* By Fu--Moonen [6, Theorem 6.2 and Remark 6.3], the André motive $\mathcal{H}(Z_{j,k'})$ is abelian and satisfies the motivated Mumford--Tate Conjecture.
   - *Double EPW sextic $\widetilde{Y}_{\mathcal{A}}$:* Since $Y^{\ge 3}_{\mathcal{A}} = \emptyset$ ([2, Proposition 3.2]), $\widetilde{Y}_{\mathcal{A}}$ is a smooth projective hyper-Kähler fourfold of $\mathrm{K3}^{[2]}$-type ([2, Section 4]). By Floccari--Fu--Zhang [7, Corollary 1.16, Proposition 7.6, and Theorem 7.9], its André motive $\mathcal{H}(\widetilde{Y}_{\mathcal{A}, k'})$ is abelian and satisfies the motivated Mumford--Tate Conjecture.

   Hence $\mathcal{H}(Z_{k'}) = \bigotimes_{j=1}^m \mathcal{H}(Z_{j,k'})$ is an abelian André motive satisfying the motivated Mumford--Tate Conjecture, and MTC holds for $Z$ over $k$. Since the motivated Mumford--Tate Conjecture holds for $Z_{k'}$ and $G_\ell^0$ is reductive, the Rational Hodge Conjecture and the Tate Conjecture are equivalent for $Z$ in every degree ([7, Theorem 7.9]).

2. **All-powers Rational Hodge Conjecture for odd-dimensional GM partners:**
   Let $Z = \prod_{j=1}^m Z_j$ with $Z_j \in \mathcal{F}_{\mathcal{A}}^{\mathrm{odd}}$. By Fu--Moonen [6, Proposition 7.1] and [2, Proposition 5.8], $\mathfrak{h}(Z)_{\mathbb{C}}$ is a direct summand of a finite direct sum of Tate twists of Chow motives $\mathfrak{h}(E_{121.\mathrm{c}, \mathbb{C}}^N)$. Because $E_{121.\mathrm{c}}$ is non-CM (Theorem 3), $\mathrm{MT}(E_{121.\mathrm{c}}) = \mathrm{GL}_2$ with derived subgroup $\mathrm{SL}_2$. For any $p \ge 0$, every Hodge class in $H^1(E_{121.\mathrm{c}}, \mathbb{Q})^{\otimes 2p}(p)$ is $\mathrm{SL}_2$-invariant; by Weyl's First Fundamental Theorem for $\mathrm{SL}_2$, the invariant space is spanned by products of pairwise symplectic contractions $\omega_{r,s} \in \bigwedge^2 H^1(E_{121.\mathrm{c}}, \mathbb{Q})(1)$ pulled back from the $(r,s)$-factor projections $E_{121.\mathrm{c}}^N \to E_{121.\mathrm{c}}^2$ (realized by algebraic divisor classes: diagonals and factor polarizations on $E_{121.\mathrm{c}}^2$). Hence the Hodge ring of $E_{121.\mathrm{c}}^N$ is generated by divisor classes for all $N \ge 1$, and transporting algebraic classes along the Chow-motivic embedding establishes the Rational Hodge Conjecture in every degree for $Z$. $\square$

**Remark 2 (Why mixed-product RHC remains open at the Chow-motivic level).** For every even-dimensional partner $X \in \mathcal{F}_{\mathcal{A}} \setminus \mathcal{F}_{\mathcal{A}}^{\mathrm{odd}}$ (including $\widetilde{Y}_{\mathcal{A}}$), Debarre--Mongardi [2, Section 4.4 and Corollary A.4] show that the transcendental lattice is $T(X) \simeq \langle 22, 22 \rangle$ (up to Tate twist and sign), whose even Clifford algebra is $\mathbb{Q}(i)$, so its Kuga--Satake abelian variety is isogenous to a power of the CM elliptic curve $E_i \colon y^2 = x^3 - x$. The joint Mumford--Tate group is $\mathrm{MT}(E_{121.\mathrm{c}} \times E_i) = \{(g,t) \in \mathrm{GL}_2 \times \mathrm{Res}_{\mathbb{Q}(i)/\mathbb{Q}}\mathbb{G}_m : \det(g) = \mathrm{Nm}_{\mathbb{Q}(i)/\mathbb{Q}}(t)\}$, whose invariants in $H^1(E_{121.\mathrm{c}}, \mathbb{Q})^{\otimes a} \otimes H^1(E_i, \mathbb{Q})^{\otimes b}((a+b)/2)$ are generated by divisor classes (pairwise factor polarizations, diagonals, and CM graphs $[\Gamma_i]$ on $(E_{121.\mathrm{c}} \times E_i)^2$). Transporting these divisor-generated classes along the André-motivated correspondences from the auxiliary abelian varieties shows that all Hodge classes on any mixed product $Z$ are André-motivated (note that on $Z$ itself these correspondences need not preserve cup-product degree, so this does not assert degree-$2$ generation in $H^*(Z, \mathbb{Q})$). However, as Fu--Moonen note ([6, Remark 6.3]), it is not currently known in general whether the Chow motive of an even-dimensional GM variety is abelian; establishing algebraicity (rather than André-motivation) of the Kuga--Satake correspondence for the specialized transcendental lattice $T(X) \simeq \langle 22, 22 \rangle$ would suffice to upgrade Theorem 4(1) to the full Rational Hodge Conjecture for all mixed products.

---

## 6. Computational Verification

All algebraic, representation-theoretic, and arithmetic certifications in Theorems 1--3 are reproduced by the standalone $200$-line zero-float Python script `verify_track56_gm_psl2_11.py` (using only Python integers, `fractions.Fraction`, and exact `SymPy 1.14.0` algebraic domains; zero `float`, `numpy`, or `mpmath`). Specifically, the script certifies:
1. `smoothness()`: audited `_buchberger` localization over $\mathbb{Q}$ and mod-$p$ Gröbner bases across all $20$ Plücker charts of $X^3_{\mathcal{A}}$ and $X^5_{\mathcal{A}}$, plus explicit $\mathbb{F}_{11}$-rational singular points on chart `(0,1)`;
2. `weil()`: $Q_5$-preservation failure for base $4$ and exact preservation for base $9$, enumeration of all $660$ Bruhat normal forms and verification of the defining/reduction relations (generator orders, Borel conjugation, $Sa = a^4 S$, and the ten $Sc^i S$ identities for $1 \le i \le 10$), $\sigma_2$-equivariance, rational rank-$1$ orthogonal projectors $e_+, e_-$, and the explicit rational $10$-dimensional Artin representation on $M = Be_+$ ($\chi_C = \Phi_{11}$, $\rho(\sigma_2) C = C^2 \rho(\sigma_2)$, $\mathrm{Tr}(\rho(\sigma_k)) = 10\delta_{k,1}$);
3. `arithmetic()`: genus exhaustion $g(X_0(11))=1$, $g(X_0(121))=6$, invariants $(\Delta, j, a_2, a_3, a_5, a_7, a_{23})$ for all five conductor-$\mid 121$ representatives (including $j = -4096/11$ for `121.d1` and the $(-11)$-twist relation between `121.a2` and `121.c2`), exact $\mathbb{F}_p$-point counts for $X^3_{\mathcal{A}}$ ($10$ primes $\le 199$) and $X^5_{\mathcal{A}}$ ($6$ primes $\le 67$) cross-checked by brute-force RREF enumeration at $p \in \{3, 5\}$, and the ordinary Frobenius fields $\mathbb{Q}(\sqrt{-22}) \neq \mathbb{Q}(\sqrt{-66})$.

The script passes warnings-as-errors dual replay (`PYTHONWARNINGS=error python3 -W error -B`) under both default FLINT ground types and pure-Python ground types (`SYMPY_GROUND_TYPES=python`) with byte-identical stdout recorded in `verify_track56_report.txt`.

---

## References
[1] O. Debarre and A. Kuznetsov, *Gushel--Mukai varieties: classification and birationalities*, Algebr. Geom. **5** (2018), no. 1, 15--76.

[2] O. Debarre and G. Mongardi, *Gushel--Mukai varieties with many symmetries and an explicit irrational Gushel--Mukai threefold*, arXiv:2101.01959v1 (2021).

[3] J. D. Achter, S. Casalaina-Martin, and C. Vial, *Distinguished models of intermediate Jacobians*, J. Inst. Math. Jussieu **19** (2020), no. 3, 891--918, arXiv:1611.07471.

[4] J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. **15** (1972), no. 4, 259--331.

[5] H. Pohlmann, *Algebraic cycles on abelian varieties of complex multiplication type*, Ann. of Math. (2) **88** (1968), no. 2, 161--180.

[6] L. Fu and B. Moonen, *Algebraic cycles on Gushel--Mukai varieties*, Épijournal Géom. Algébrique, Special volume in honour of Claire Voisin (2024), arXiv:2207.01118v4.

[7] S. Floccari, L. Fu, and Z. Zhang, *On the motive of O'Grady's ten-dimensional hyper-Kähler varieties*, Commun. Contemp. Math. **23** (2021), no. 4, 2050034, arXiv:1911.06572v4.

[8] J. Commelin, *The Mumford--Tate conjecture for products of abelian varieties*, Algebr. Geom. **6** (2019), no. 6, 650--677.

[9] O. Debarre and A. Kuznetsov, *Gushel--Mukai varieties: intermediate Jacobians*, Épijournal Géom. Algébrique **4** (2020), Art. 19, 45 pp., arXiv:2002.05620.

[10] A. Wiles, *Modular elliptic curves and Fermat's Last Theorem*, Ann. of Math. (2) **141** (1995), no. 3, 443--551.

[11] C. Breuil, B. Conrad, F. Diamond, and R. Taylor, *On the modularity of elliptic curves over $\mathbf{Q}$: wild $3$-adic exercises*, J. Amer. Math. Soc. **14** (2001), no. 4, 843--939.

[12] G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. **73** (1983), no. 3, 349--366.
