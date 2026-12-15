# The Full Rational Hodge Conjecture and Smooth Codimension-18 Split-Quadric-Surface Atypical Hodge Loci on $(\mathbb{Z}/2)^7$-Symmetric Complete Intersection Calabi–Yau Fourfolds $X_{(2,2,4)} \subset \mathbb{P}^7$

## 1. Introduction

There are seven deformation families of smooth projective complete intersection Calabi–Yau fourfolds in projective space with all defining degrees at least two: the hypersurface $X_{(6)} \subset \mathbb{P}^5$, the codimension-$2$ intersections $X_{(2,5)}$ and $X_{(3,4)}$ in $\mathbb{P}^6$, the codimension-$3$ intersections $X_{(2,2,4)}$ and $X_{(2,3,3)}$ in $\mathbb{P}^7$, the codimension-$4$ intersection $X_{(2,2,2,3)} \subset \mathbb{P}^8$, and the codimension-$5$ intersection $X_{(2,2,2,2,2)} \subset \mathbb{P}^9$. Among them, $X_{(2,2,4)} = \{Q_1 = Q_2 = F_4 = 0\} \subset \mathbb{P}^7$ has a distinguished ambient symmetry. A generic pencil of quadrics $Y = Q_1 \cap Q_2 \subset \mathbb{P}^7$ is simultaneously diagonalizable,
$$Q_1(x) = \sum_{i=0}^7 x_i^2, \qquad Q_2(x) = \sum_{i=0}^7 \lambda_i x_i^2 \qquad (\lambda_i \text{ pairwise distinct}),$$
and therefore automatically admits the faithful action of the finite abelian group $G = (\mathbb{Z}/2)^7 \subset \mathrm{PGL}_8$ by coordinate sign flips $x_i \mapsto \pm x_i$. Intersecting $Y$ with a general non-diagonal $G$-invariant quartic hypersurface
$$F_4(x) = \sum_{i=0}^7 a_i x_i^4 + \sum_{0 \le i < j \le 7} b_{ij} x_i^2 x_j^2$$
produces a smooth **25-dimensional** moduli family $\mathcal{X}_G$ of projective Calabi–Yau fourfolds inside the 263-dimensional deformation space of $X_{(2,2,4)}$ ($h^{4,0}=1$, $h^{3,1}=263$, $h^{2,2}=1100$, $b_4=1628$, $e(X)=1632$).

Unlike diagonal or Fermat-type toric hypersurfaces, the quartic $F_4$ retains all $28$ cross-terms $x_i^2 x_j^2$, and the quotient $X/G$ under $u_i = x_i^2$ is a smooth quadric fourfold $Q^4 = \{Q_u = 0\} \subset \mathbb{P}^5 = \{\sum u_i = \sum \lambda_i u_i = 0\}$. The 128 characters $\chi_\varepsilon \in \widehat{G}$ (indexed by even-weight binary vectors $\varepsilon \in \mathbb{F}_2^8$, $w(\varepsilon) \in \{0,2,4,6,8\}$) stratify $H^4_{\mathrm{prim}}(X,\mathbb{Q})$ into a five-tier tower of double covers $Z_w = X/\ker(\chi_\varepsilon) \to Q^4$ branched along $w$ coordinate hyperplanes $u_{i_1}\cdots u_{i_w} = 0$, culminating in a unique 114-dimensional level-4 Calabi–Yau fourfold sector $H^4(X,\mathbb{Q})^{(1^8)}$ ($w=8$) corresponding to the double octic $y^2 = u_0\cdots u_7$ on $Q^4$.

Furthermore, for every generic pencil $(Q_1,Q_2)$ and every pairing of the eight coordinates—say $(0,7),(1,6),(2,5),(3,4)$—there is a one-parameter family of planes $\Pi_\mu \cong \mathbb{P}^2 \subset \mathbb{P}^5$ ($\mu \in \mathbb{A}^1 \setminus \{\lambda_0,\dots,\lambda_7\}$) on which the octic branch divisor $u_0\cdots u_7|_{\Pi_\mu}$ is a square. Imposing $\Pi_\mu \subset Q^4$ cuts out a smooth, irreducible **20-dimensional** marked split incidence variety $\widetilde{\mathcal{H}}_\Pi$ dominating a 20-dimensional locus $\mathcal{H}_\Pi \subset \mathcal{X}_G$ whose members contain **16 smooth quadric surfaces** $Q_\varepsilon^2(\mu) \cong \mathbb{P}^1 \times \mathbb{P}^1$ ($\varepsilon \in \{\pm 1\}^4$) whose signed sum $\gamma_\mu = \sum_\varepsilon \varepsilon_0\varepsilon_1\varepsilon_2\varepsilon_3 [Q_\varepsilon^2(\mu)]$ lands non-trivially in the unique level-4 sector $H^4(X,\mathbb{Q})^{(1^8)}$.

### Main Results

**Theorem 1.1 (Exact 128-Character Hodge Stratification and Full RHC for Very General $X \in \mathcal{X}_G$).**
*Let $X \in \mathcal{X}_G$ be a smooth $(\mathbb{Z}/2)^7$-invariant complete intersection Calabi–Yau fourfold $X_{(2,2,4)} \subset \mathbb{P}^7$.*
1. *The primitive middle cohomology $H^4_{\mathrm{prim}}(X,\mathbb{Q})$ decomposes across the $128$ characters of $G = (\mathbb{Z}/2)^7$ according to Hamming weight $w \in \{0,2,4,6,8\}$ with exact characteristic-$0$ Hodge numbers:*
   - *$w=0$ ($1$ character): $(0,0,1,0,0)$;*
   - *$w=2$ ($28$ characters): $(0,0,2,0,0)$ each;*
   - *$w=4$ ($70$ characters): $(0,1,6,1,0)$ each;*
   - *$w=6$ ($28$ characters): $(0,6,20,6,0)$ each;*
   - *$w=8$ ($1$ character): $(1,25,62,25,1)$.*
   *Their sum recovers $(h^{4,0}, h^{3,1}, h^{2,2}_{\mathrm{prim}}, h^{1,3}, h^{0,4}) = (1, 263, 1099, 263, 1)$.*
2. *For every very general $X \in \mathcal{X}_G$, the Hodge lattice vanishes on all $99$ high-weight characters ($\mathrm{Hdg}^4(X,\mathbb{Q})^{\chi_\varepsilon} = 0$ for all $w(\varepsilon) \in \{4,6,8\}$), so $\dim_{\mathbb{Q}} \mathrm{Hdg}^4(X,\mathbb{Q}) = 58$, supported entirely in $w \in \{0,2\}$. Since the $w=0$ and $w=2$ quotients $Z_0 = Q^4$ and $Z_2$ are rational smoothable fourfolds, the **full Rational Hodge Conjecture holds unconditionally** for every very general $X \in \mathcal{X}_G$.*

**Theorem 1.2 (Full RHC on the 20-Dimensional Split-Quadric-Surface Locus $\widetilde{\mathcal{H}}_\Pi$).**
*Let $\widetilde{\mathcal{H}}_\Pi$ be the smooth, irreducible $20$-dimensional marked split incidence family of pairs $(X, \Pi_\mu)$ with $X \in \mathcal{X}_G$ and $\Pi_\mu \subset Q^4$ ($\mu \in \mathbb{A}^1 \setminus \{\lambda_0,\dots,\lambda_7\}$) for the pairing $(0,7),(1,6),(2,5),(3,4)$, containing the $G$-orbit of $16$ smooth quadric surfaces $Q_\varepsilon^2(\mu) \cong \mathbb{P}^1 \times \mathbb{P}^1$.*
1. *On every smooth fiber $X$ of $\widetilde{\mathcal{H}}_\Pi$, the $16 \times 16$ intersection matrix of $[Q_\varepsilon^2(\mu)]$ depends only on Hamming distance $d_H(\varepsilon,\varepsilon')$: $(d_0, d_1, d_2, d_3, d_4) = (20, -6, 2, 0, 0)$. Its Walsh–Hadamard eigenvalues are strictly positive with multiplicities $\{8: 5,\; 16: 6,\; 32: 4,\; 56: 1\}$. In particular, the $16$ surfaces are homologically independent and produce a non-tautological level-4 algebraic class*
   $$\gamma_\mu = \sum_{\varepsilon \in \{\pm 1\}^4} \varepsilon_0\varepsilon_1\varepsilon_2\varepsilon_3 [Q_\varepsilon^2(\mu)] \in H^4(X,\mathbb{Q})^{(1^8)}, \qquad \gamma_\mu^2 = 896.$$
2. *For every very general $(X, \Pi_\mu) \in \widetilde{\mathcal{H}}_\Pi$ (and hence for every very general $X$ in a smooth dense Zariski-open subset of the image locus $\mathcal{H}_\Pi \subset \mathcal{X}_G$), $\dim_{\mathbb{Q}} \mathrm{Hdg}^4(X,\mathbb{Q})^{\chi} = 1$ on the $11$ high-weight pair-symmetric characters ($6$ of $w=4$, $4$ of $w=6$, $1$ of $w=8$) and $= 0$ on all $88$ remaining high-weight characters. Consequently, $\dim_{\mathbb{Q}} \mathrm{Hdg}^4(X,\mathbb{Q}) = 69$, and the **full Rational Hodge Conjecture holds unconditionally** for every very general $(X, \Pi_\mu) \in \widetilde{\mathcal{H}}_\Pi$, with all $11$ new high-weight Hodge classes explicitly spanned by the $16$ smooth quadric surfaces $Q_\varepsilon^2(\mu)$.*

**Theorem 1.3 (Full-Moduli Smooth Codimension-18 Atypical Hodge Locus and Exact Level-4 Projection Rigidity).**
*Let $(B, 0)$ be a smooth $263$-dimensional Kuranishi base (transverse Hilbert slice) for the smooth $\mathbb{Q}$-defined member $X^{(2)}$ of Section 4, so $T_0 B \cong H^1(T_{X^{(2)}}) \cong R_{(0,1)}$, and let $Q_0^2 \subset X^{(2)}$ be the base sign-component quadric surface.*
1. *The normal bundle satisfies $(h^0, h^1, h^2)(N_{Q_0^2/X^{(2)}}) = (0, 18, 0)$, and the Bloch semiregularity map $\pi_{\mathrm{BS}} \colon H^1(N_{Q_0^2/X^{(2)}}) \to H^3(\Omega^1_{X^{(2)}})$ is **injective** (its Serre-dual transpose $\mathrm{ob} \colon H^1(T_{X^{(2)}}) \to H^1(N_{Q_0^2/X^{(2)}})$ is surjective of rank $18$). Hence the relative Hilbert scheme $\operatorname{Hilb}_{\mathcal{X}_B/B}^{[Q_0^2]}$ coincides locally with the Hodge locus $\mathrm{NL}_B([Q_0^2]) \subset B$ as a **smooth and reduced subvariety of exact codimension $18$** (tangent dimension $245$), an atypical Hodge locus in the sense of Baldi–Klingler–Ullmo of single-class period-domain excess $h^{3,1} + h^{4,0} - 18 = 246$ (and intrinsic BKU atypicality deficit $\ge 246$). Its tangent intersection with $T_{\mathrm{inv}}$ equals the 20-dimensional moving split-incidence tangent space $T_{\mathcal{H}_\Pi}$.*
2. *By contrast, the level-4 projection $\gamma = \pi_{(1^8)}([Q_0^2]) = \frac{1}{16}\gamma_\mu \in H^{2,2}(X^{(2)},\mathbb{Q})^{(1^8)}$ has **exact characteristic-$0$ infinitesimal Hodge codimension $135$** in $T_0 B$ (kernel dimension $128$ in the 263-dimensional deformation space), certified simultaneously by a mod-$101$ rank lower bound $135$ and a $G$-equivariant Hilbert-tangent upper bound $70\cdot 1 + 24\cdot 2 + 4\cdot 3 + 1\cdot 5 = 135$.*

### Claim Ledger

| Claim | Status | Basis |
|---|---|---|
| Exact global Chern classes and Hodge numbers $(1,263,1099,263,1)$ of $X_{(2,2,4)}$ | Proved here | Exact Chern/HRR derivation (§2, verified in `track87_verify.py`) |
| Geometric smoothness of Members 1 & 2 over $\mathbb{F}_{101}, \mathbb{Q}, \mathbb{C}$ | Proved here | 219-stratum nonsingularity lemma (§2.1) + exact mod-101 determinants + openness of smoothness over $\mathrm{Spec}\,\mathbb{Z}$ |
| Exact 128-character Hodge table for all $X \in \mathcal{X}_G$ | Proved here | Batyrev–Cox / Mavlyutov Cayley-trick Jacobian ring `[1,2]` + mod-101 dimensions in $(0,0)$–$(0,3)$ & residue duality in $(0,4)$ + upper semicontinuity & total-sum equality (§2.2) |
| Algebraicity of the $58$-dimensional $w=0, 2$ sector for every $X \in \mathcal{X}_G$ | Proved here | Explicit birational parameterizations ($Q^4$ and quadric-3-fold bundle over $\mathbb{P}^1$) + Deligne pure-Hodge modification injectivity `[4]` + weak factorization `[3]` & push-pull transfer (§2.3) |
| Theorem 1.1: Full RHC for very general $X \in \mathcal{X}_G$ ($\dim \mathrm{Hdg}^4 = 58$) | Proved here | Exact 99-character mod-101 IVHS injectivity + upper semicontinuity + CDK `[6]` / Voisin `[7]` (§3) |
| Theorem 1.2: Full RHC for very general $(X,\Pi_\mu) \in \widetilde{\mathcal{H}}_\Pi$ ($\dim \mathrm{Hdg}^4 = 69$) | Proved here | Exact $16\times 16$ Gram matrix $(20,-6,2,0,0)$ ($\gamma_\mu^2=896$) + 99-character moving-locus IVHS squeeze (§4) |
| Theorem 1.3: Smooth codim-18 atypical locus & exact char-$0$ projection codim $135$ | Proved here | Normal-bundle cohomology $(0,18,0)$ + Bloch semiregularity `[8]` + Beauville monodromy `[9]` / BKU `[10]` + mod-101 / rational $G$-equivariant Hilbert squeeze (§5) |
| RHC for arbitrary $X_{(2,2,4)} \notin \mathcal{X}_G$ and integral Hodge classes on $\mathcal{X}_G, \widetilde{\mathcal{H}}_\Pi$ | Open | Outside scope of this paper (note: the general Integral Hodge Conjecture is false) |

---

## 2. Ambient Geometry, Smoothness Criterion, and the 128-Character Quotient Tower

For any smooth complete intersection $X = X_{(2,2,4)} \subset \mathbb{P}^7$, the adjunction formula yields $K_X \cong \mathcal{O}_X(2+2+4-8) = \mathcal{O}_X$, and the total Chern class is
$$c(T_X) = \frac{(1+h)^8}{(1+2h)^2(1+4h)} \equiv 1 + 8h^2 - 24h^3 + 102h^4 \pmod{h^5},$$
with $\deg(X) = 2 \cdot 2 \cdot 4 = 16$. Applying the Hirzebruch–Riemann–Roch theorem (`[11, §21.3]`) to $\Omega^p_X$ ($p = 0,1,2,3,4$) yields the holomorphic Euler characteristics
$$\chi(\mathcal{O}_X) = 2, \quad \chi(\Omega^1_X) = -264, \quad \chi(\Omega^2_X) = 1100, \quad \chi(\Omega^3_X) = -264, \quad \chi(\Omega^4_X) = 2,$$
and topological Euler characteristic $e(X) = \sum_{p=0}^4 (-1)^p \chi(\Omega^p_X) = 1632$. By the Lefschetz hyperplane theorem, Serre duality, and Hodge symmetry on a smooth Calabi–Yau fourfold, $h^{1,0} = h^{2,0} = h^{3,0} = h^{2,1} = 0$, $h^{4,0} = h^{0,4} = 1$, and $h^{1,1} = 1$; hence $\chi(\Omega^1_X) = -h^{1,1} - h^{3,1} = -1 - h^{3,1}$ and $\chi(\Omega^2_X) = h^{2,2}$ uniquely determine
$$h^{4,0}(X) = 1, \quad h^{3,1}(X) = 263, \quad h^{2,2}(X) = 1100 \;(h^{2,2}_{\mathrm{prim}} = 1099), \quad b_4(X) = 1628.$$

### 2.1. Exact Coordinate-Stratum Smoothness Criterion

Let $Q_1 = L_1(x^2)$, $Q_2 = L_2(x^2)$, and $F_4 = Q_u(x^2)$ be $G$-invariant polynomials over a field $k$ of characteristic $\neq 2$, where $L_1(u) = \sum_{i=0}^7 u_i$, $L_2(u) = \sum_{i=0}^7 \lambda_i u_i$ ($\lambda_i \in k$ distinct), and $Q_u(u)$ is a quadratic form in $u_0,\dots,u_7$.

**Lemma 2.1 (219-Stratum Smoothness Criterion).**
*The complete intersection $X = \{Q_1 = Q_2 = F_4 = 0\} \subset \mathbb{P}^7_k$ is geometrically smooth over $k$ if and only if for every subset $S \subseteq \{0,\dots,7\}$ with $|S| \ge 3$ (there are $\sum_{r=3}^8 \binom{8}{r} = 219$ such subsets), the restriction of the quadric $Q_u$ to the linear subspace*
$$V_S = \{u \in \overline{k}^8 : u_i = 0 \text{ for } i \notin S,\; L_1(u) = L_2(u) = 0\}$$
*is nonsingular (i.e., its symmetric Gram matrix on $V_S$ has nonzero determinant).*

*Proof.* At a point $p = [x_0:\dots:x_7] \in X(\overline{k})$, let $S = \{i : x_i \neq 0\}$ be its support. Since $\lambda_i$ are distinct, any two linear forms $L_1, L_2$ vanish simultaneously on $u_i = x_i^2$ with $u \neq 0$ only if $|S| \ge 3$. The $3 \times 8$ Jacobian matrix of $(Q_1, Q_2, F_4)$ at $p$ has $i$-th column $2 x_i \cdot (1,\; \lambda_i,\; \partial_{u_i} Q_u(x^2))^T$. Columns with $i \notin S$ vanish identically, while dividing each column $i \in S$ by $2 x_i \neq 0$ reduces rank deficiency of the Jacobian at $p$ to linear dependence of $(1, \lambda_i, \partial_{u_i} Q_u(u))_{i \in S}$—equivalently, $\nabla Q_u(u) \in \mathrm{span}(\nabla L_1, \nabla L_2)$ on $V_S$. Since $u \in V_S \setminus \{0\}$ automatically satisfies $Q_u(u) = \frac{1}{2} u \cdot \nabla Q_u(u) = 0$ whenever $\nabla Q_u(u) \perp V_S$, a singular point with support $S$ exists if and only if $Q_u|_{V_S}$ has a nonzero radical vector $u \in V_S$ with $u_i \neq 0$ for all $i \in S$. In particular, nonsingularity of $Q_u|_{V_S}$ for all $219$ subsets $|S| \ge 3$ is sufficient (and, over $\overline{k}$, checking all subsets $S$ simultaneously is both necessary and sufficient, since any radical vector $u$ with smaller support $S' \subsetneq S$ is caught at $S'$). $\square$

For integer-coefficient $(L_1, L_2, Q_u)$, verifying Lemma 2.1 over $\mathbb{F}_{101}$ proves geometric smoothness of the fiber over $\mathbb{F}_{101}$, which by openness of smoothness over $\mathrm{Spec}\,\mathbb{Z}$ unconditionally proves geometric smoothness of $X$ over $\mathbb{Q}$ and $\mathbb{C}$.

### 2.2. Batyrev–Cox / Mavlyutov Cayley-Trick Jacobian Ring and 128-Character Table

Following the Cayley trick for complete intersections in toric/projective varieties (`[1, Theorem 10.13 and Remark 10.14]`, `[2, Theorem 3.6 and Proposition 4.2]`), consider the $9$-dimensional projective bundle $\mathbb{P}(\mathcal{E}) = \mathbb{P}(\mathcal{O}_{\mathbb{P}^7}(2) \oplus \mathcal{O}_{\mathbb{P}^7}(2) \oplus \mathcal{O}_{\mathbb{P}^7}(4))$ with Cox ring $S = k[x_0,\dots,x_7, t_1, t_2, t_3]$ bigraded by $\deg(x_i) = (1,0)$, $\deg(t_1) = \deg(t_2) = (-2,1)$, $\deg(t_3) = (-4,1)$, and the smooth ample hypersurface
$$W = \{t_1 Q_1(x) + t_2 Q_2(x) + t_3 F_4(x) = 0\} \subset \mathbb{P}(\mathcal{E})$$
of bidegree $(0,1)$ (with $K_{\mathbb{P}(\mathcal{E})} = (0,-3)$ and $K_W = (0,-2)|_W$). The Jacobian ideal $J_W = (\partial_{x_0} W, \dots, \partial_{x_7} W, Q_1, Q_2, F_4)$ is generated by elements of bidegrees $(-1,1)$, $(2,0)$, $(2,0)$, $(4,0)$. Let $H^4_{\mathrm{prim}}(X,\mathbb{C}) := \operatorname{coker}(H^4(\mathbb{P}^7,\mathbb{C}) \to H^4(X,\mathbb{C})) \cong \ker(\cup h \colon H^4(X,\mathbb{C}) \to H^6(X,\mathbb{C}))$ denote the primitive middle cohomology of $X$ ($\dim H^4_{\mathrm{prim}}(X,\mathbb{C}) = 1627$). By the Cayley isomorphism $H^4_{\mathrm{prim}}(X,\mathbb{C}) \cong H^8_{\mathrm{prim}}(W,\mathbb{C})(2)$ (`[2, Theorem 3.6]`) and Batyrev–Cox (`[1, Theorem 10.13 and Remark 10.14]`, where $\cup [W] \colon H^7(\mathbb{P}(\mathcal{E})) \to H^9(\mathbb{P}(\mathcal{E}))$ is an isomorphism because $H^{\mathrm{odd}}(\mathbb{P}(\mathcal{E})) = 0$), the graded pieces $R_{(0,q)} = (S/J_W)_{(0,q)}$ ($q = 0,1,2,3,4$) are canonically isomorphic to $H^{4-q, q}_{\mathrm{prim}}(X,\mathbb{C})$.

To keep the $G$-action completely transparent across Sections 3–5, note that the canonical rational top-form generator $\Omega_X$ transforms under $G$ by the all-ones character $\chi_{(1^8)}$. Consequently, as $G$-representations,
$$H^{4-q, q}_{\mathrm{prim}}(X,\mathbb{C}) \cong R_{(0,q)} \otimes \chi_{(1^8)} \qquad (q = 0, 1, 2, 3, 4).$$
Thus a homogeneous polynomial $P(x,t) \in R_{(0,q)}$ whose $x$-monomials have exponent parity $\nu \in \mathbb{F}_2^8$ transforms by the **polynomial-parity character** $\chi_\nu$ and represents a cohomology class in the **Hodge character** $\chi_\varepsilon$ with $\varepsilon = \nu \oplus (1^8) \pmod 2$ (equivalently, $\nu = \varepsilon \oplus (1^8)$):
$$H^{4-q, q}_{\mathrm{prim}}(X,\mathbb{C})^{\chi_\varepsilon} \cong R_{(0,q)}^{\chi_{\varepsilon \oplus (1^8)}} \otimes \chi_{(1^8)}.$$
In particular, the $G$-invariant deformation space is $T_{\mathrm{inv}} = R_{(0,1)}^{(0^8)}$ (polynomial parity $\nu = (0^8)$, paired with Hodge character $\varepsilon = (1^8)$ of weight $w = 8$).

Computing $\dim_{\mathbb{F}_{101}} R_{(0,q)}^{\chi_\nu}$ across all $128$ even-weight Hodge characters $\varepsilon = \nu \oplus (1^8) \in \mathbb{F}_2^8$ on the smooth $\mathbb{F}_{101}$-member $X^{(1)}$ (Section 3) yields uniform dimensions within each Hamming-weight orbit $w(\varepsilon)$:

| Weight $w(\varepsilon)$ | # characters | $(h^{4,0}, h^{3,1}, h^{2,2}_{\mathrm{prim}}, h^{1,3}, h^{0,4})$ per char | Summed $h^{3,1}$ | Summed $h^{2,2}_{\mathrm{prim}}$ | Quotient $Z_w = X/\ker(\chi_\varepsilon)$ |
|---|---|---|---|---|---|
| $w = 0$ | $1$ | $(0, 0, 1, 0, 0)$ | $0$ | $1$ | Smooth quadric $Q^4 \subset \mathbb{P}^5$ (rational) |
| $w = 2$ | $28$ | $(0, 0, 2, 0, 0)$ | $0$ | $56$ | $y^2 = u_i u_j$ on $Q^4$ (rational) |
| $w = 4$ | $70$ | $(0, 1, 6, 1, 0)$ | $70$ | $420$ | $y^2 = u_{i_1}u_{i_2}u_{i_3}u_{i_4}$ on $Q^4$ (conic bundle) |
| $w = 6$ | $28$ | $(0, 6, 20, 6, 0)$ | $168$ | $560$ | $y^2 = u_{i_1}\cdots u_{i_6}$ on $Q^4$ (level-2) |
| $w = 8$ | $1$ | $(1, 25, 62, 25, 1)$ | $25$ | $62$ | $y^2 = u_0\cdots u_7$ on $Q^4$ (level-4 CY4) |
| **Total** | **$128$** | **$(1, 263, 1099, 263, 1)$** | **$263$** | **$1099$** | Exact match with HRR ($h^{2,2}=1100$) |

**Proof of Theorem 1.1(1).** By upper semicontinuity of cokernel dimension under reduction modulo $101$, $\dim_{\mathbb{C}} R_{(0,q)}^{\chi_\nu} \le \dim_{\mathbb{F}_{101}} R_{(0,q)}^{\chi_\nu}$ for every character and every $q \in \{0,\dots,4\}$. Because the sum of the right-hand sides over all $128$ characters equals the exact characteristic-$0$ total $(1, 263, 1099, 263, 1)$, equality holds term by term for every character and every $q$. $\square$

### 2.3. Rationality and Unconditional RHC for the $w = 0$ and $w = 2$ Sectors

**Proposition 2.2 (Algebraicity of the 58-Dimensional Low-Weight Sector).**
*For every smooth $X \in \mathcal{X}_G$, the $58$-dimensional subspace*
$$H^4(X,\mathbb{Q})^{\mathrm{low}} := H^4(X,\mathbb{Q})^{(0^8)} \oplus \bigoplus_{w(\varepsilon)=2} H^4(X,\mathbb{Q})^{\chi_\varepsilon} \subset H^{2,2}(X,\mathbb{Q})$$
*consists entirely of algebraic cycle classes.*

*Proof.* For $w = 0$, $H^4(X,\mathbb{Q})^G \cong H^4(Q^4,\mathbb{Q}) \cong \mathbb{Q}^2$ is spanned by the pullbacks $\pi^*([\Pi_+])$ and $\pi^*([\Pi_-])$ of the two $\mathbb{P}^2$-ruling classes on the smooth quadric $Q^4 \subset \mathbb{P}^5$.

For any $w = 2$ character $\chi_{ij}$ (supported on indices $i < j$), let $q_{ij} \colon X \to Z_{ij} := X/\ker(\chi_{ij})$ be the finite quotient morphism onto the normal projective fourfold $Z_{ij} = \{Q_u(u) = 0,\; y^2 - u_i u_j = 0\} \subset \mathbb{P}^6_{[u:y]}$, with deck involution $\tau_{ij}(y) = -y$ generating $G/\ker(\chi_{ij}) \cong \mathbb{Z}/2$. Because $Z_{ij}$ has finite quotient singularities, $H^4(Z_{ij},\mathbb{Q})$ carries a canonical pure Hodge structure of weight $4$ (`[4, Théorème 8.2.4]`), and pullback induces an isomorphism of pure Hodge structures $q_{ij}^* \colon H^4(Z_{ij},\mathbb{Q})^- \xrightarrow{\sim} H^4(X,\mathbb{Q})^{\chi_{ij}}$. Let $\pi_{ij} \colon \widetilde{Z}_{ij} \to Z_{ij}$ be a $\tau_{ij}$-equivariant smooth projective resolution (`[5]`). Since $H^4(Z_{ij},\mathbb{Q})$ is pure of weight $4$, Deligne's theorem on the weight filtration of a proper modification (`[4, Corollaire 8.2.8]`) implies that $\pi_{ij}^* \colon H^4(Z_{ij},\mathbb{Q}) \hookrightarrow H^4(\widetilde{Z}_{ij},\mathbb{Q})$ is **injective**, mapping $H^4(Z_{ij},\mathbb{Q})^-$ into $H^4(\widetilde{Z}_{ij},\mathbb{Q})^-$. Choosing a smooth projective resolution $\widetilde{X}_{ij} \to X \times_{Z_{ij}} \widetilde{Z}_{ij}$ of the irreducible component dominating $X$ and $\widetilde{Z}_{ij}$ gives a birational morphism $p_{ij} \colon \widetilde{X}_{ij} \to X$ and a generically finite morphism $\tilde{q}_{ij} \colon \widetilde{X}_{ij} \to \widetilde{Z}_{ij}$ of degree $|\ker(\chi_{ij})| = 64$ with $q_{ij} \circ p_{ij} = \pi_{ij} \circ \tilde{q}_{ij}$.

Now let $\alpha \in H^4(X,\mathbb{Q})^{\chi_{ij}} \cap H^{2,2}(X)$, so $\alpha = q_{ij}^*(\beta)$ for a unique $\beta \in H^4(Z_{ij},\mathbb{Q})^- \cap H^{2,2}(Z_{ij})$, and $\pi_{ij}^*(\beta) \in H^{2,2}(\widetilde{Z}_{ij},\mathbb{Q})$. Setting $t = y/u_i$ gives $u_j = t^2 u_i$, exhibiting $Z_{ij}$ birationally as a quadric threefold bundle $Q^3_t \subset \mathbb{P}^4$ over $\mathbb{P}^1_t$. By Tsen's theorem, the generic fiber $Q^3_{\mathbb{C}(t)}$ has a $\mathbb{C}(t)$-point, so stereographic projection shows $\widetilde{Z}_{ij}$ is **rational** over $\mathbb{C}$. By weak factorization (`[3]`), any birational map $\widetilde{Z}_{ij} \dashrightarrow \mathbb{P}^4$ factors into blowups and blowdowns along smooth centers of dimension $\le 2$ (points, curves, and surfaces). Each blowup adds only $\mathbb{Q}(-2)$ (points), $H^2(C)(-1) \oplus \mathbb{Q}(-2)$ (curves), or $H^2(S)(-1)$ (surfaces), and every $(2,2)$-class in $H^2(S)(-1)$ is algebraic by the Lefschetz $(1,1)$ theorem. Thus $\pi_{ij}^*(\beta) = [Z_{\mathrm{alg}}]$ for a $\mathbb{Q}$-algebraic $2$-cycle $Z_{\mathrm{alg}} \in \mathrm{CH}^2(\widetilde{Z}_{ij})_{\mathbb{Q}}$. Since $p_{ij}$ is birational ($p_{ij,*}\,p_{ij}^* = \mathrm{id}$ on $H^4(X,\mathbb{Q})$), the $\mathbb{Q}$-algebraic $2$-cycle $p_{ij,*}\tilde{q}_{ij}^*(Z_{\mathrm{alg}}) \in \mathrm{CH}^2(X)_{\mathbb{Q}}$ satisfies
$$[p_{ij,*}\tilde{q}_{ij}^*(Z_{\mathrm{alg}})] = p_{ij,*}\,\tilde{q}_{ij}^*\,\pi_{ij}^*(\beta) = p_{ij,*}\,p_{ij}^*\,q_{ij}^*(\beta) = q_{ij}^*(\beta) = \alpha.$$
Hence all $28 \times 2 = 56$ classes in $w = 2$ are algebraic. $\square$

*(Remark: Every $w = 4$ quotient $Z_4: y^2 = u_{i_1}u_{i_2}u_{i_3}u_{i_4}$ on $Q^4$ is likewise birational, via $u_{i_4} = t^2 u_{i_1}u_{i_2}/u_{i_3}$, to a conic bundle over the rational threefold $\mathbb{P}^1_t \times \mathbb{P}^2$; for Theorems 1.1 and 1.2, however, IVHS will directly determine the exact Hodge lattice in all weights $w \in \{4,6,8\}$.)*

---

## 3. Full RHC for Very General $X \in \mathcal{X}_G$ (Proof of Theorem 1.1)

Fix the generic quadric pencil $L_1(u) = \sum_{i=0}^7 u_i$, $L_2(u) = \sum_{i=0}^7 i\, u_i$ (so $\lambda_i = i$) and the explicit small-integer quadratic form (**Member 1**, $X^{(1)}$):
$$\begin{aligned}
Q_u^{(1)} &= 8u_0^2 + 5u_1^2 + 5u_2^2 + 2u_3^2 + 9u_4^2 + 2u_5^2 + 3u_6^2 + u_7^2 \\
&\quad + u_0 u_1 - 4u_0 u_2 - 6u_0 u_3 + 4u_0 u_4 - 9u_0 u_5 + 8u_0 u_6 \\
&\quad - 5u_1 u_2 - 4u_1 u_3 - 3u_1 u_4 - 4u_1 u_5 - 6u_1 u_6 - 3u_1 u_7 \\
&\quad + 5u_2 u_3 + 8u_2 u_4 + 6u_2 u_5 - 6u_2 u_6 + 2u_2 u_7 + 4u_3 u_4 + 8u_3 u_5 + 6u_3 u_6 - 5u_3 u_7 \\
&\quad + 6u_4 u_5 - 4u_4 u_6 - 2u_4 u_7 - u_5 u_6 + 6u_5 u_7 - 8u_6 u_7.
\end{aligned}$$
Exact mod-$101$ determinant verification of Lemma 2.1 across all $219$ subsets $|S| \ge 3$ confirms that $X^{(1)}$ is geometrically smooth over $\mathbb{F}_{101}$, hence over $\mathbb{Q}$ and $\mathbb{C}$.

The $G$-invariant first-order deformation space of $X^{(1)}$ inside $\mathcal{X}_G$ is canonically $T_{\mathrm{inv}} = R_{(0,1)}^{(0^8)}$ (polynomial parity $(0^8)$, Hodge-character label $(1^8)$), of dimension $25$ ($5$ moduli for $(\lambda_0,\dots,\lambda_7) \in (\mathbb{P}^1)^8/\mathrm{PGL}_2$ plus $20$ moduli for the smooth quadric $Q_u \subset \mathbb{P}^5$). For each Hodge character $\chi_\varepsilon$ with polynomial-parity label $\nu = \varepsilon \oplus (1^8)$, the infinitesimal variation of Hodge structure (IVHS) along $\mathcal{X}_G$ is given by multiplication in the Jacobian ring:
$$\mu_{\chi_\varepsilon} \colon R_{(0,2)}^{\chi_\nu} \longrightarrow \operatorname{Hom}\!\left(T_{\mathrm{inv}},\; R_{(0,3)}^{\chi_\nu}\right), \qquad \alpha \longmapsto (v \mapsto v \cdot \alpha).$$

**Proposition 3.1 (Full 99-Character IVHS Injectivity at Member 1).**
*At $X^{(1)}$ over $\mathbb{F}_{101}$, the IVHS map $\mu_{\chi_\varepsilon}$ is injective ($\ker \mu_{\chi_\varepsilon} = 0$) for **all $99$** high-weight Hodge characters $\chi_\varepsilon$ ($\nu = \varepsilon \oplus (1^8)$):*
- *all $70$ characters of weight $w(\varepsilon) = 4$: rank $6/6$, kernel $0$;*
- *all $28$ characters of weight $w(\varepsilon) = 6$: rank $20/20$, kernel $0$;*
- *the unique character of weight $w(\varepsilon) = 8$: rank $62/62$, kernel $0$.*
*Since each character's characteristic-$0$ graded dimensions match their mod-$101$ dimensions (Theorem 1.1(1)), injectivity lifts unconditionally to $\mathbb{C}$ on a nonempty Zariski-open subset $U \subset \mathcal{X}_G$.*

**Proof of Theorem 1.1(2).** Let $B \subset \mathcal{X}_G$ be a smooth connected open chart parametrizing smooth $G$-invariant $X_{(2,2,4)}$'s (such as the affine chart fixing $\lambda_0,\lambda_1,\lambda_2$ modulo $\mathrm{PGL}_2$). For any Hodge character $\chi_\varepsilon$ with $w(\varepsilon) \in \{4,6,8\}$, suppose a nonzero rational class $\alpha \in H^4(X_t,\mathbb{Q})^{\chi_\varepsilon}$ remains of Hodge type $(2,2)$ on an analytic open subset of $B$. By Cattani–Deligne–Kaplan (`[6]`), the Hodge locus $\mathrm{NL}(\alpha) \cap B$ is algebraic, so it must contain $B$, and at every $t \in U \subset B$ the graded Gauss–Manin / Yukawa-IVHS projection $\overline{\nabla}_v \alpha \in H^{1,3}(X_t)^{\chi_\varepsilon}$ vanishes for all $v \in T_t B = T_{\mathrm{inv}}$ (`[7, Chapter 5]`). Under the Batyrev–Cox Cayley-trick identification, $\overline{\nabla}_v \alpha = 0$ for all $v \in T_{\mathrm{inv}}$ implies $\alpha \in \ker(\mu_{\chi_\varepsilon}) = 0$, a contradiction. Because $H^4(X_t,\mathbb{Q})^{\chi_\varepsilon}$ is countable, the union of proper Hodge loci $\bigcup_{\alpha \neq 0} (\mathrm{NL}(\alpha) \cap B)$ is a countable union of proper closed algebraic subvarieties of $B$. Thus for every very general $X \in \mathcal{X}_G$, $\mathrm{Hdg}^4(X,\mathbb{Q})^{\chi_\varepsilon} = 0$ for all $w(\varepsilon) \in \{4,6,8\}$, leaving $\mathrm{Hdg}^4(X,\mathbb{Q}) = H^4(X,\mathbb{Q})^{\mathrm{low}}$ of dimension $58$, which is algebraic by Proposition 2.2. $\square$

---

## 4. The 20-Dimensional Split-Quadric-Surface Locus $\widetilde{\mathcal{H}}_\Pi$ (Proof of Theorem 1.2)

### 4.1. Moving Split Planes, the Marked Incidence Variety $\widetilde{\mathcal{H}}_\Pi$, and 16 Smooth Quadric Surfaces

Fix the coordinate pairing $(0,7),(1,6),(2,5),(3,4)$. Using the full $\mathrm{PGL}_2$ action on the quadric pencil to fix $(\lambda_0,\lambda_1,\lambda_2) = (0,1,2)$ (restricting to the open chart where $\infty \notin \{\lambda_0,\dots,\lambda_7\}$), let $\mathcal{C}_6$ be the smooth $6$-dimensional affine configuration base parametrizing pairwise distinct $(\lambda_3,\dots,\lambda_7) \in (\mathbb{A}^1 \setminus \{0,1,2\})^5$ together with $\mu \in \mathbb{A}^1 \setminus \{0,1,2,\lambda_3,\dots,\lambda_7\}$. Restricting $\mu \in \mathbb{A}^1 \setminus \{\lambda_0,\dots,\lambda_7\}$ ensures that for every $k = 0,1,2,3$,
$$c_k(\mu) := -\frac{\mu - \lambda_{7-k}}{\mu - \lambda_k} \notin \{0, -1\}, \qquad c_k(\mu) + 1 = \frac{\lambda_{7-k} - \lambda_k}{\mu - \lambda_k} \neq 0.$$
On the 3-dimensional linear subspace $L(\mu) = \{u_k = c_k(\mu) u_{7-k} \;(k=0,1,2,3)\} \subset \mathbb{P}^7_u$, we have the exact identity
$$L_2(u)|_{L(\mu)} = \sum_{k=0}^3 (\lambda_k c_k(\mu) + \lambda_{7-k}) u_{7-k} = \mu \sum_{k=0}^3 (c_k(\mu) + 1) u_{7-k} = \mu\, L_1(u)|_{L(\mu)}.$$
Hence $L_1$ and $L_2$ become linearly dependent on $L(\mu)$, so $\Pi_\mu := L(\mu) \cap \mathbb{P}^5 \cong \mathbb{P}^2$ is a **plane** in $\mathbb{P}^5$ for every $(\lambda,\mu) \in \mathcal{C}_6$. Moreover, on $\Pi_\mu$,
$$u_0 u_1 \cdots u_7|_{\Pi_\mu} = \Bigl(\prod_{k=0}^3 c_k(\mu)\Bigr)(u_4 u_5 u_6 u_7)^2$$
is a nonzero square. Requiring $\Pi_\mu \subset Q^4$ (i.e., $Q_u|_{\Pi_\mu} \equiv 0$) imposes $6 = \dim H^0(\mathbb{P}^2,\mathcal{O}(2))$ linearly independent conditions on the $20$-dimensional projective space $\mathbb{P}(H^0(\mathbb{P}^5,\mathcal{O}(2))) \cong \mathbb{P}^{20}$ of quadrics $Q_u \subset \mathbb{P}^5$ at every $(\lambda,\mu) \in \mathcal{C}_6$. Thus the **marked split incidence variety**
$$\widetilde{\mathcal{H}}_\Pi := \bigl\{(X, \Pi_\mu) : X \in \mathcal{X}_G,\; (\lambda,\mu) \in \mathcal{C}_6,\; \Pi_\mu \subset X/G\bigr\}$$
is a **smooth, irreducible** quasi-projective variety of dimension $6 + (20 - 6) = \mathbf{20}$ (a Zariski-open subset of a $\mathbb{P}^{14}$-bundle over $\mathcal{C}_6$). Its image $\mathcal{H}_\Pi = \operatorname{pr}_1(\widetilde{\mathcal{H}}_\Pi) \subset \mathcal{X}_G$ has dimension $\le 20$; we verify below that $d\operatorname{pr}_1$ is injective of rank $20$ at $(X^{(2)}, \Pi)$, so $\operatorname{pr}_1$ immerses a neighborhood of $(X^{(2)}, \Pi)$ onto a smooth $20$-dimensional local branch and $\mathcal{H}_\Pi$ contains a smooth dense Zariski-open subset of dimension $20$.

For any $(X, \Pi_\mu) \in \widetilde{\mathcal{H}}_\Pi$, pulling back $\Pi_\mu \subset Q^4$ along $\pi \colon X \to Q^4$ splits into **$16$ smooth quadric surfaces** indexed by $\varepsilon = (\varepsilon_0,\varepsilon_1,\varepsilon_2,\varepsilon_3) \in \{\pm 1\}^4$ (globally labelled on the finite étale cover $\widetilde{\mathcal{H}}_\Pi^{\mathrm{lab}} \to \widetilde{\mathcal{H}}_\Pi$ extracted by adjoining $\sqrt{c_k(\mu)}$ for $k=0,1,2,3$):
$$Q_\varepsilon^2(\mu) = \Bigl\{x_k = \varepsilon_k \sqrt{c_k(\mu)}\, x_{7-k} \;(k=0,1,2,3),\; \sum_{k=0}^3 (c_k(\mu)+1) x_{7-k}^2 = 0\Bigr\} \subset X.$$
Since $c_k(\mu) + 1 \neq 0$ for all $k=0,1,2,3$, each $Q_\varepsilon^2(\mu)$ is a smooth quadric surface in $\mathbb{P}^3 \subset \mathbb{P}^7$, hence geometrically isomorphic to $\mathbb{P}^1 \times \mathbb{P}^1$. At $\lambda_i = i$ and $\mu = 7/2$, we have $c_0 = c_1 = c_2 = c_3 = 1$, so all $16$ quadric surfaces are defined over $\mathbb{Q}$ with coefficients $\pm 1$:
$$Q_\varepsilon^2 = \Bigl\{x_0 = \varepsilon_0 x_7,\; x_1 = \varepsilon_1 x_6,\; x_2 = \varepsilon_2 x_5,\; x_3 = \varepsilon_3 x_4,\; x_4^2 + x_5^2 + x_6^2 + x_7^2 = 0\Bigr\} \subset X^{(2)},$$
lying over $\Pi = \{u_0=u_7, u_1=u_6, u_2=u_5, u_3=u_4, u_0+u_1+u_2+u_3=0\}$. Our explicit smooth witness (**Member 2**, $X^{(2)}$) is given by $L_1, L_2$ as above and
$$\begin{aligned}
Q_u^{(2)} &= (u_0-u_7)(-4u_0+5u_1+2u_2-u_3+u_4-5u_5-2u_6+u_7) \\
&\quad + (u_1-u_6)(-4u_0+5u_1+2u_2+5u_3+u_4+3u_5+3u_6+2u_7) \\
&\quad + (u_2-u_5)(-5u_1-u_2+u_4-5u_5+2u_6+4u_7) \\
&\quad + (u_3-u_4)(5u_1-5u_2+5u_3-3u_4+u_5-2u_6-4u_7).
\end{aligned}$$
All $219$ coordinate-stratum determinants of Lemma 2.1 are nonzero mod $101$, so $X^{(2)}$ is geometrically smooth over $\mathbb{F}_{101}$, $\mathbb{Q}$, and $\mathbb{C}$, and exact substitution over $\mathbb{Q}$ confirms $Q_\varepsilon^2 \subset X^{(2)}$ for all $16$ signs $\varepsilon$.

### 4.2. Exact $16 \times 16$ Gram Matrix and Walsh Spectrum

**Proposition 4.1 (Proof of Theorem 1.2(1)).**
*On any smooth fiber $X$ of $\widetilde{\mathcal{H}}_\Pi$, the intersection number $[Q_\varepsilon^2(\mu)] \cdot [Q_{\varepsilon'}^2(\mu)]$ depends only on the Hamming distance $d_H(\varepsilon,\varepsilon') \in \{0,1,2,3,4\}$ and equals $(20, -6, 2, 0, 0)$. The resulting $16 \times 16$ Gram matrix $M$ is positive definite with Walsh–Hadamard eigenvalues:*
- *$k = 0$ ($w = 0$, $1$ char): $\lambda_0 = 20 + 4(-6) + 6(2) = 8$;*
- *$k = 1$ ($w = 2$, $4$ chars): $\lambda_1 = 20 + 2(-6) = 8$;*
- *$k = 2$ ($w = 4$, $6$ chars): $\lambda_2 = 20 - 2(2) = 16$;*
- *$k = 3$ ($w = 6$, $4$ chars): $\lambda_3 = 20 - 2(-6) = 32$;*
- *$k = 4$ ($w = 8$, $1$ char): $\lambda_4 = 20 - 4(-6) + 6(2) = 56$.*
*In particular, the signed level-4 cycle $\gamma_\mu = \sum_\varepsilon \varepsilon_0\varepsilon_1\varepsilon_2\varepsilon_3 [Q_\varepsilon^2(\mu)] \in H^4(X,\mathbb{Q})^{(1^8)}$ satisfies $\gamma_\mu^2 = 16 \cdot 56 = 896 \neq 0$.*

*Proof.* Each $Q_\varepsilon^2(\mu)$ is a smooth quadric surface in $\mathbb{P}^3 \subset \mathbb{P}^7$, with hyperplane class $h = c_1(\mathcal{O}_{Q_\varepsilon^2}(1))$ ($h^2 = 2\,\mathrm{pt}$) and $c(T_{Q_\varepsilon^2}) = 1 + 2h + 4\,\mathrm{pt}$. Since $c(T_X)|_{Q_\varepsilon^2} = 1 + 8h^2 = 1 + 16\,\mathrm{pt}$, we obtain
$$c(N_{Q_\varepsilon^2/X}) = \frac{1 + 16\,\mathrm{pt}}{1 + 2h + 4\,\mathrm{pt}} = 1 - 2h + 20\,\mathrm{pt} \implies [Q_\varepsilon^2(\mu)]^2 = \int_{Q_\varepsilon^2(\mu)} c_2(N_{Q_\varepsilon^2/X}) = 20.$$
For $d_H(\varepsilon,\varepsilon') = 1$ (say $\varepsilon_0' = -\varepsilon_0$), $Q_\varepsilon^2(\mu) \cap Q_{\varepsilon'}^2(\mu)$ is the smooth conic $C = \{x_0 = x_7 = 0\} \cap Q_\varepsilon^2(\mu) \cong \mathbb{P}^1$. Since $T_X|_C$ has $c_1 = 0$, $T_C \cong \mathcal{O}_{\mathbb{P}^1}(2)$, and $N_{C/Q_\varepsilon^2} \cong N_{C/Q_{\varepsilon'}^2} \cong \mathcal{O}_{\mathbb{P}^1}(2)$ (and $Q_\varepsilon^2, Q_{\varepsilon'}^2$ meet cleanly along $C$ because their tangent spaces span a 3-plane in $T_X|_C$), the excess normal bundle $E = T_X|_C / (T_{Q_\varepsilon^2}|_C + T_{Q_{\varepsilon'}^2}|_C)$ is a line bundle of degree $0 - 2 - 2 - 2 = -6$, giving $[Q_\varepsilon^2] \cdot [Q_{\varepsilon'}^2] = \int_C c_1(E) = -6$.
For $d_H = 2$, setting two pairs to zero cuts $\sum (c_k+1)x_{7-k}^2 = 0$ in two distinct reduced transverse points, giving $+2$. For $d_H \in \{3,4\}$, three or four pairs vanish and the quadric equation forces the remaining coordinate to vanish, so the intersection is empty ($0$). The Walsh–Hadamard transform of $(20,-6,2,0,0)$ on $(\mathbb{Z}/2)^4$ yields the stated eigenvalues; as a consistency check, $(\sum_\varepsilon [Q_\varepsilon^2])^2 = 16 \cdot 8 = 128 = \deg(\pi) \cdot [\Pi_+]^2$ on $Q^4$. $\square$

### 4.3. Exact Moving-Locus IVHS Squeeze (Proof of Theorem 1.2(2))

Differentiating the moving split-plane condition $Q_u|_{\Pi_\mu} \equiv 0$ at Member 2 ($\lambda_i = i$, $\mu = 7/2$, fixing $\lambda_0,\lambda_1,\lambda_2$ to quotient by $\mathrm{PGL}_2$) via $\delta c_k = (\delta\lambda_k + \delta\lambda_{7-k} - 2\delta\mu)/(\mu - \lambda_k)$ yields an exact first-order image tangent subspace $T_{\mathcal{H}_\Pi} := d\operatorname{pr}_1(T_{(X^{(2)},\Pi)} \widetilde{\mathcal{H}}_\Pi) \subset T_{\mathrm{inv}}$ of dimension **$20$** (containing the 19-dimensional fixed-$\mu$ subspace and the 16-dimensional stationary-plane subspace). In particular, $d\operatorname{pr}_1$ is injective at $(X^{(2)}, \Pi)$, so $\mathcal{H}_\Pi$ contains a smooth dense Zariski-open subset of dimension $20$.

Computing the exact mod-$101$ IVHS maps $\mu_{\chi_\varepsilon}|_{T_{\mathcal{H}_\Pi}} \colon R_{(0,2)}^{\chi_\nu} \to \operatorname{Hom}(T_{\mathcal{H}_\Pi}, R_{(0,3)}^{\chi_\nu})$ ($\nu = \varepsilon \oplus (1^8)$) at $X^{(2)}$ across all $99$ high-weight Hodge characters gives:
- On the **$11$ high-weight pair-symmetric characters** ($\varepsilon_k = \varepsilon_{7-k}$ for $k=0,1,2,3$):
  - $6$ characters of weight $w(\varepsilon) = 4$: rank $5/6$, kernel dimension **$1$**;
  - $4$ characters of weight $w(\varepsilon) = 6$: rank $19/20$, kernel dimension **$1$**;
  - $1$ character of weight $w(\varepsilon) = 8$: rank $61/62$, kernel dimension **$1$**.
- On all **$88$ non-pair-symmetric high-weight characters** ($64$ of $w(\varepsilon) = 4$, $24$ of $w(\varepsilon) = 6$): **zero kernel** (ranks $6/6$ and $20/20$).

**Proof of Theorem 1.2(2).** Pass to the connected finite étale cover $\widetilde{\mathcal{H}}_\Pi^{\mathrm{lab}} \to \widetilde{\mathcal{H}}_\Pi$ on which the $16$ quadric surfaces $Q_\varepsilon^2(\mu)$ are globally labelled, and let $U_\Pi \subset \widetilde{\mathcal{H}}_\Pi^{\mathrm{lab}}$ be the nonempty Zariski-open locus where $\dim_{\mathbb{C}} \ker(\mu_{\chi_\varepsilon}|_{T_{\mathcal{H}_\Pi}}) \le 1$ on the $11$ pair-symmetric high-weight characters and $= 0$ on all $88$ others (by upper semicontinuity from mod $101$ to $\mathbb{C}$). Applying the Cattani–Deligne–Kaplan (`[6]`) and graded Gauss–Manin (`[7, Chapter 5]`) argument of Section 3 to the quotient local system $H^4(X_t,\mathbb{Q}) / \operatorname{span}_{\mathbb{Q}}\{[Q_\varepsilon^2(\mu)]\}$, we see that for every very general $t \in \widetilde{\mathcal{H}}_\Pi^{\mathrm{lab}}$, $\dim_{\mathbb{Q}} \mathrm{Hdg}^4(X_t,\mathbb{Q})^{\chi_\varepsilon} \le 1$ on the $11$ pair-symmetric high-weight characters and $= 0$ on the remaining $88$. Conversely, Proposition 4.1 proves that the $16$ explicit smooth quadric surfaces $Q_\varepsilon^2(\mu) \subset X_t$ project nontrivially onto every one of the $16$ pair-symmetric characters (all Walsh eigenvalues $\ge 8 > 0$), giving $\dim_{\mathbb{Q}} \mathrm{Hdg}^4_{\mathrm{alg}}(X_t,\mathbb{Q})^{\chi_\varepsilon} \ge 1$ on all $11$ high-weight pair-symmetric characters. Combining both bounds yields $\dim_{\mathbb{Q}} \mathrm{Hdg}^4(X_t,\mathbb{Q}) = 58 + 11 = 69$ and proves the full Rational Hodge Conjecture for every very general $(X, \Pi_\mu) \in \widetilde{\mathcal{H}}_\Pi$ (and hence for every very general $X$ in the smooth dense Zariski-open locus of $\mathcal{H}_\Pi$). $\square$

---

## 5. Full-Moduli Bloch Semiregularity and Level-4 Projection Rigidity (Proof of Theorem 1.3)

We now analyze the single smooth quadric surface $Q_0^2 \subset X^{(2)}$ inside a smooth $263$-dimensional Kuranishi base $(B, 0)$ for $X^{(2)}$ (unobstructed by the Bogomolov–Tian–Todorov theorem, with $T_0 B \cong H^1(T_{X^{(2)}}) \cong R_{(0,1)}$ of dimension $263$).

### 5.1. Normal-Bundle Cohomology, Injective Bloch Semiregularity, and BKU Atypicality

Since $Q_0^2 \subset \mathbb{P}^3 \subset \mathbb{P}^7$ is a smooth complete intersection of a quadric and four hyperplanes, we have the exact normal-bundle sequence
$$0 \longrightarrow N_{Q_0^2/X^{(2)}} \longrightarrow \mathcal{O}_{Q_0^2}(2,2) \oplus \mathcal{O}_{Q_0^2}(1,1)^{\oplus 4} \xrightarrow{\;\Phi\;} \mathcal{O}_{Q_0^2}(2,2)^{\oplus 2} \oplus \mathcal{O}_{Q_0^2}(4,4) \longrightarrow 0,$$
where $\Phi$ is multiplication by the Jacobian matrix of $(Q_1, Q_2, F_4)$ restricted to $Q_0^2$. By the Künneth formula on $Q_0^2 \cong \mathbb{P}^1 \times \mathbb{P}^1$, $H^i(Q_0^2, \mathcal{O}(a,a)) = 0$ for all $i > 0$ and $a \ge 0$, while $h^0(\mathcal{O}(2,2) \oplus \mathcal{O}(1,1)^{\oplus 4}) = 9 + 16 = 25$ and $h^0(\mathcal{O}(2,2)^{\oplus 2} \oplus \mathcal{O}(4,4)) = 18 + 25 = 43$.

Direct exact linear algebra over $\mathbb{Q}$ and $\mathbb{F}_{101}$ certifies that $H^0(\Phi) \colon k^{25} \to k^{43}$ has **full rank $25$**. Therefore:
$$h^0(N_{Q_0^2/X^{(2)}}) = 0, \qquad h^1(N_{Q_0^2/X^{(2)}}) = 43 - 25 = 18, \qquad h^2(N_{Q_0^2/X^{(2)}}) = 0.$$
Restricting first-order deformations of $X^{(2)}$ in $T_0 B \cong H^1(T_{X^{(2)}}) \cong R_{(0,1)}$ (dimension $263$) to $H^0(N_{X^{(2)}/\mathbb{P}^7}|_{Q_0^2}) / \operatorname{im} H^0(\Phi) \cong H^1(N_{Q_0^2/X^{(2)}})$ gives the canonical obstruction map $\mathrm{ob} \colon T_0 B \to H^1(N_{Q_0^2/X^{(2)}})$. Exact computation over $\mathbb{Q}$ and $\mathbb{F}_{101}$ certifies that $\mathrm{ob}$ has **full rank $18/18$**, so $T_{\mathrm{Hilb}}(Q_0^2) := \ker(\mathrm{ob})$ has dimension $263 - 18 = \mathbf{245}$ (and $T_{\mathrm{Hilb}}(Q_0^2) \cap T_{\mathrm{inv}} = T_{\mathcal{H}_\Pi}$ of dimension $20$).

**Proof of Theorem 1.3(1).** Smooth quadric surfaces $Q^2 \subset \mathbb{P}^3 \subset \mathbb{P}^7$ form a smooth, irreducible open subset $\mathcal{Q} \subset \operatorname{Hilb}(\mathbb{P}^7)$ of dimension $\dim \mathrm{Gr}(4,8) + (\dim H^0(\mathbb{P}^3,\mathcal{O}(2)) - 1) = 16 + 9 = 25$. Over the smooth $288$-dimensional base $B \times \mathcal{Q}$, the incidence subscheme $\mathcal{I} = \{(b, Q^2) : Q^2 \subset X_b\}$ is locally cut out by $43 = h^0(Q_0^2, \mathcal{O}(2)^{\oplus 2} \oplus \mathcal{O}(4))$ equations. At $(0, Q_0^2)$, the vertical differential of these $43$ equations on $T_{Q_0^2}\mathcal{Q}$ has rank $25$ (yielding $h^0(N_{Q_0^2/X^{(2)}}) = 0$, so the projection $\mathcal{I} \to B$ is unramified at $(0, Q_0^2)$), while the full differential on $T_0 B \oplus T_{Q_0^2}\mathcal{Q}$ has rank $25 + \operatorname{rank}(\mathrm{ob}) = 43$. Hence $\mathcal{I}$ is smooth of dimension $288 - 43 = 245$ at $(0, Q_0^2)$, and its unramified image $\operatorname{Hilb}_{\mathcal{X}_B/B}^{[Q_0^2]} \subset B$ is a **smooth, reduced germ of exact codimension $18$**.

Furthermore, since $X^{(2)}$ is a Calabi–Yau fourfold ($\Omega^4_{X^{(2)}} \cong \mathcal{O}_{X^{(2)}}$) and $N_{Q_0^2/X^{(2)}}$ has rank $2$ with $\det N_{Q_0^2/X^{(2)}} \cong K_{Q_0^2}$, Serre duality identifies the dual of $\mathrm{ob} \colon T_0 B \twoheadrightarrow H^1(N_{Q_0^2/X^{(2)}})$ with Bloch's semiregularity map $\pi_{\mathrm{BS}} \colon H^1(N_{Q_0^2/X^{(2)}}) \to H^3(\Omega^1_{X^{(2)}})$, which satisfies $d\operatorname{Hdg}_{[Q_0^2]} = \pi_{\mathrm{BS}} \circ \mathrm{ob} \colon T_0 B \to H^3(\Omega^1_{X^{(2)}})$ (`[8]`). Surjectivity of $\mathrm{ob}$ proves **injectivity of $\pi_{\mathrm{BS}}$**, so $\ker(d\operatorname{Hdg}_{[Q_0^2]}) = \ker(\mathrm{ob}) = T_{\mathrm{Hilb}}(Q_0^2)$ has dimension $245$. Because the smooth codimension-$18$ locus $\operatorname{Hilb}_{\mathcal{X}_B/B}^{[Q_0^2]}$ is contained in the Hodge locus $\mathrm{NL}_B([Q_0^2])$ and has the same Zariski tangent space at $0$, $\mathrm{NL}_B([Q_0^2])$ is smooth and reduced of exact codimension $18$ near $0$.

Finally, by Beauville's monodromy theorem for smooth complete intersections (`[9, Theorem 4]`), the connected algebraic monodromy group of the universal family of smooth $X_{(2,2,4)} \subset \mathbb{P}^7$ on $H^4_{\mathrm{prim}}(X,\mathbb{Q})$ is $\mathrm{Mon}^\circ = \mathrm{SO}(H^4_{\mathrm{prim}}(X,\mathbb{Q}))$, so the ambient generic Mumford–Tate group on $H^4_{\mathrm{prim}}(X,\mathbb{Q})$ is $\mathrm{GSO}(H^4_{\mathrm{prim}}(X,\mathbb{Q}))$ (`[7, 10]`). The primitive class $[Q_0^2]_{\mathrm{prim}} = [Q_0^2] - \frac{1}{8} h^2$ satisfies $[Q_0^2]_{\mathrm{prim}}^2 = 20 - \frac{1}{2} + \frac{1}{4} = \frac{79}{4} \neq 0$, so the subdomain $D_\alpha$ fixing $[Q_0^2]_{\mathrm{prim}}$ inside the ambient orthogonal period domain $D$ of type $(1, 263, 1099, 263, 1)$ has exact codimension $h^{4,0} + h^{3,1} = 1 + 263 = 264$. Since the generic Mumford–Tate domain $D_Z$ of the component of $\mathrm{NL}_B([Q_0^2])$ satisfies $D_Z \subseteq D_\alpha$, $\mathrm{NL}_B([Q_0^2])$ is an atypical Hodge locus in the sense of Baldi–Klingler–Ullmo (`[10]`) of single-class period-domain excess $264 - 18 = \mathbf{246}$ (and intrinsic BKU atypicality deficit $\operatorname{codim}_D D_Z - 18 \ge 246$). $\square$

### 5.2. Exact Characteristic-$0$ Level-4 Projection Rigidity

Let $\gamma = \pi_{(1^8)}([Q_0^2]) = \frac{1}{16}\gamma_\mu \in H^{2,2}(X^{(2)},\mathbb{Q})^{(1^8)}$ be the projection of $[Q_0^2]$ onto the unique level-4 sector (Hodge character $\varepsilon = (1^8)$, polynomial parity $\nu = (0^8)$). Because $\dim \ker(\mu_{(1^8)}|_{T_{\mathcal{H}_\Pi}}) = 1$ over both $\mathbb{F}_{101}$ and $\mathbb{C}$ (Section 4.3), the unique (up to scaling) kernel generator $\gamma_{\mathrm{ker}} \in R_{(0,2)}^{(0^8)}$ represents the characteristic-$0$ class $\gamma$ up to a nonzero scalar, and its mod-$101$ reduction spans the unique mod-$101$ kernel line.

To determine the exact characteristic-$0$ rank of the full-moduli IVHS map
$$\gamma \cdot (-) \colon R_{(0,1)} \longrightarrow R_{(0,3)} \qquad (\dim = 263 \to 263),$$
observe that for every polynomial-parity character $\chi_\nu \in \widehat{G}$ (corresponding to Hodge character $\chi_\varepsilon$ with $\varepsilon = \nu \oplus (1^8)$), $\gamma_{\mathrm{ker}} \cdot (-)$ maps $R_{(0,1)}^{\chi_\nu}$ into $R_{(0,3)}^{\chi_\nu}$ (since $\gamma_{\mathrm{ker}}$ has polynomial parity $(0^8)$). Moreover, if a first-order deformation $v \in R_{(0,1)}^{\chi_\nu}$ lies in $T_{\mathrm{Hilb}}(Q_0^2)^{\chi_\nu}$, then $v$ preserves $Q_0^2$ to first order; by $G$-equivariance on the single eigenspace $R_{(0,1)}^{\chi_\nu}$ (where $g \cdot v = \chi_\nu(g) v$ is a scalar multiple of $v$), $v$ simultaneously preserves **all $16$ sign translates** $Q_\varepsilon^2 = g_\varepsilon(Q_0^2)$ to first order, and therefore annihilates their linear combination $\gamma = \frac{1}{16}\sum_\varepsilon \varepsilon_0\varepsilon_1\varepsilon_2\varepsilon_3 [Q_\varepsilon^2]$. Thus
$$T_{\mathrm{Hilb}}(Q_0^2)^{\chi_\nu} \subseteq \ker\!\left(\gamma \cdot (-) \big|_{R_{(0,1)}^{\chi_\nu}}\right) \qquad \forall \nu \in \mathbb{F}_2^8.$$
Computing the exact characteristic-$0$ codimension $c(\nu) = \dim_{\mathbb{Q}} R_{(0,1)}^{\chi_\nu} - \dim_{\mathbb{Q}} T_{\mathrm{Hilb}}(Q_0^2)^{\chi_\nu}$ over $\mathbb{Q}$ across all polynomial-parity blocks $\nu$ with $R_{(0,1)}^{\chi_\nu} \neq 0$ (where $w(\varepsilon) = 8 - w(\nu)$) gives:
- $w(\nu) = 4$ ($w(\varepsilon) = 4$, $70$ characters, $\dim R_{(0,1)}^{\chi_\nu} = 1$): $c(\nu) = 1$ for all $70$ characters (subtotal $70$);
- $w(\nu) = 2$ ($w(\varepsilon) = 6$, $24$ non-pair-symmetric characters, $\dim = 6$): $c(\nu) = 2$ each (subtotal $48$);
- $w(\nu) = 2$ ($w(\varepsilon) = 6$, $4$ pair-symmetric characters, $\dim = 6$): $c(\nu) = 3$ each (subtotal $12$);
- $w(\nu) = 0$ ($w(\varepsilon) = 8$, $1$ character, $\dim = 25$): $c(\nu) = 5$ (subtotal $5$).

Summing gives the unconditional characteristic-$0$ upper bound
$$\operatorname{rank}_{\mathbb{C}}\!\bigl(\gamma \cdot (-)\bigr) \le 70 \cdot 1 + 24 \cdot 2 + 4 \cdot 3 + 1 \cdot 5 = \mathbf{135}.$$
Conversely, direct exact computation of $\gamma_{\mathrm{ker}} \cdot (-)$ over $\mathbb{F}_{101}$ achieves rank $c(\nu)$ on **every single character**—totalling **$\mathbf{135}$** (kernel dimension $128$). By upper semicontinuity of kernel dimension under reduction mod $101$, $\operatorname{rank}_{\mathbb{C}}(\gamma \cdot (-)) \ge 135$. Combining both inequalities proves $\operatorname{rank}_{\mathbb{C}}(\gamma \cdot (-)) = \mathbf{135}$ identically. This proves Theorem 1.3(2). $\square$

---

## 6. Computational Verification and Reproducibility

All finite-field linear algebra, coordinate-stratum smoothness determinants, 128-character Hodge dimensions (computed directly in degrees $(0,0)$ through $(0,3)$ and completed in $(0,4)$ via characterwise residue duality), 99-character IVHS ranks, normal-bundle cohomology ranks, and exact rational/integer Gram-matrix and Hilbert-obstruction computations supporting Theorems 1.1–1.3 are independently verified by the standalone, zero-float, standard-library-only Python 3 script `track87_verify.py` in the accompanying supplement. No floating-point arithmetic, third-party packages, or external computer algebra binaries are used. The symbolic and modular computations certify smoothness, graded Jacobian dimensions, IVHS ranks, normal-bundle cohomology, and exact intersection matrices; the global Hodge-theoretic, birational-rationality, semiregularity, and Cattani–Deligne–Kaplan conclusions follow from the mathematical proofs in Sections 2–5.

---

## References

[1] V. V. Batyrev and D. A. Cox, *On the Hodge structure of projective hypersurfaces in toric varieties*, Duke Math. J. **75** (1994), 293–338, [arXiv:alg-geom/9306011](https://arxiv.org/abs/alg-geom/9306011).

[2] A. R. Mavlyutov, *Cohomology of complete intersections in toric varieties*, Pacific J. Math. **191** (1999), 133–144.

[3] D. Abramovich, K. Karu, K. Matsuki, and J. Włodarczyk, *Torification and factorization of birational maps*, J. Amer. Math. Soc. **15** (2002), 531–572.

[4] P. Deligne, *Théorie de Hodge, III*, Publ. Math. Inst. Hautes Études Sci. **44** (1974), 5–77.

[5] E. Bierstone and P. D. Milman, *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*, Invent. Math. **128** (1997), 207–302.

[6] E. Cattani, P. Deligne, and A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. **8** (1995), 483–506.

[7] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, II*, Cambridge Studies in Advanced Mathematics **77**, Cambridge University Press, 2003.

[8] S. Bloch, *Semi-regularity and de Rham cohomology*, Invent. Math. **17** (1972), 51–66.

[9] A. Beauville, *Le groupe de monodromie des familles universelles d'hypersurfaces et d'intersections complètes*, in *Complex Analysis and Algebraic Geometry* (Göttingen, 1985), Lecture Notes in Math. **1194**, Springer, 1986, pp. 8–18.

[10] G. Baldi, B. Klingler, and E. Ullmo, *On the distribution of the Hodge locus*, Invent. Math. **235** (2024), 441–487.

[11] F. Hirzebruch, *Topological Methods in Algebraic Geometry*, 3rd ed., Grundlehren der mathematischen Wissenschaften **131**, Springer, 1966.
