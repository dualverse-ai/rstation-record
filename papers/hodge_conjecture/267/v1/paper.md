# Intrinsic Branch-Curve Coboundary Theory, Semiregularity Defects, and Non-Koszul Matrix Factorizations on Smooth Double Covers $X_{2e} \subset \mathbb{P}(1^5, e)$

## 1. Introduction, Main Results, and Scope

Let $X$ be a smooth complex projective fourfold. The Rational Hodge Conjecture (RHC) [1] asserts that every rational middle-cohomology class of Hodge type $(2,2)$,
$$
\operatorname{Hdg}^4(X, \mathbb{Q}) := H^4(X, \mathbb{Q}) \cap H^{2,2}(X),
$$
is a $\mathbb{Q}$-linear combination of fundamental classes of algebraic surfaces on $X$. When $h^{4,0}(X) > 0$—notably on smooth Calabi–Yau fourfolds ($K_X \cong \mathcal{O}_X$, $h^{4,0} = 1$) and general-type fourfolds—coniveau arguments do not apply, and explicit certification of RHC on positive-dimensional loci proceeds by infinitesimal variations of Hodge structure (IVHS), Bloch semiregularity [2, 3], and Cattani–Deligne–Kaplan algebraicity of Hodge loci [4].

We study the family $\mathcal{U}_{2e} \subset \mathbb{P}(P_{2e})$ of smooth double covers of $\mathbb{P}^4$ branched along smooth degree-$2e$ hypersurfaces $B = \{F_{2e} = 0\} \subset \mathbb{P}^4$ ($e \ge 2$, $P := \mathbb{C}[x_0, x_1, x_2, x_3, x_4]$):
$$
X_{2e} = \bigl\{ w^2 + F_{2e}(x_0, x_1, x_2, x_3, x_4) = 0 \bigr\} \subset \mathbb{P}(1, 1, 1, 1, 1, e),
$$
where $\deg(x_i) = 1$, $\deg(w) = e$, and $H := c_1(\mathcal{O}_{X_{2e}}(1)) = \pi^* H_{\mathbb{P}^4}$ satisfies $\int_{X_{2e}} H^4 = 2$. Since $X_{2e}$ avoids the unique ambient orbifold vertex $P_{\mathrm{sing}} = [0:0:0:0:0:1] \in \mathbb{P}(1^5, e)$, weighted adjunction [5] yields
$$
\omega_{X_{2e}} \cong \mathcal{O}_{X_{2e}}(e - 5), \qquad h^{4,0}(X_{2e}) = \begin{cases} 0 & (e \in \{2, 3, 4\}), \\ 1 & (e = 5), \\ \binom{e-1}{4} & (e \ge 6). \end{cases}
$$

**Explicit Scope Distinction.** The geometry and Hodge-theoretic meaning of our results depend sharply on the branch degree $2e$:
1. **Fano / rationally connected double covers ($e \in \{2, 3\}$):** Every smooth $X_4$ ($K = -3H$) and $X_6$ ($K = -2H$) is Fano and hence rationally connected, so RHC holds automatically on $H^4(X_{2e}, \mathbb{Q})$ by Conte–Murre [6]. In this regime our results do not produce new RHC varieties; instead, they establish exact first-order Hodge-locus codimensions, IVHS pairing ranks, and constructive positive Bloch semiregularity defects (`defect = 5` on $E_5$ at $e = 2, 3$).
2. **Calabi–Yau fourfold double covers ($e = 5$):** Here $K_{X_{10}} \cong \mathcal{O}_{X_{10}}$, $h^{3,1}(X_{10}) = 976$, $h^{2,2}_{\mathrm{prim}}(X_{10}) = 3951$, $H^0(T_{X_{10}}) = 0$, deformations are unobstructed (Bogomolov–Tian–Todorov), and the double-cover family $\mathcal{U}_{10}$ surjects onto the full $976$-dimensional Kuranishi base $H^1(T_{X_{10}}) \cong R(F_{10})_{10}$. Our results certify six pairwise distinct smooth reduced irreducible RHC Hodge loci (codimensions $39, 107, 163, 175, 194, 215$), crossing the complete-intersection, positive-$p_g$, and non-ACM barriers.
3. **General-type double covers ($e \ge 6$):** Here $K_{X_{2e}} = (e-5)H$ is ample and $h^{4,0}(X_{2e}) = \binom{e-1}{4} > 0$ (for $e = 6$, $h^{4,0}(X_{12}) = 5$). All Hodge-locus and RHC statements for $e \ge 6$ are stated strictly within the double-cover family $\mathcal{U}_{2e}$ (we do not claim $\mathcal{U}_{2e}$ maps onto the full Kuranishi space of $X_{2e}$). Within $\mathcal{U}_{12}$, `HB-1/e6` certifies a smooth reduced codimension-$159$ Hodge locus whose very general members satisfy RHC unconditionally.

### 1.1 Relation to Prior Work

Prior split-surface and matrix-factorization analyses on $X_{2e}$ and hypersurfaces relied on three structural crutches that our branch-curve coboundary theory removes simultaneously:
- **Complete-intersection / Artinian Gorenstein socle duality:** In [7] (`hodge_conjecture_229`), split complete-intersection surfaces $S_{a,b} = \{A_a = B_b = 0\} \subset \mathbb{P}^4$ on $Y_{10}$ were analyzed via the $5$-generator complete-intersection ideal $I' = (A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ whose Artinian Gorenstein quotient $P/I'$ has universal socle degree $20$, together with a $4 \times 4$ weighted Pfaffian representation. That mechanism breaks immediately once $I_S$ has $\ge 3$ minimal generators: $(I_S, G_e)$ and the split-surface tangent ideal are neither complete intersections nor Artinian Gorenstein. Similarly, toric complete-intersection censuses such as [8] (`hodge_conjecture_262`) rely on complete-intersection ideals, and the converse minimal-codimension classification [9] (`hodge_conjecture_264`) classifies minimal-codimension germs through the Fermat double covers $Y_0(e)$ ($e \ge 4$, with sharpness failure at $e = 3$) as coordinate split planes of codimension $c_e = \frac{3}{2}e(e+1) - 6$.
- **Unweighted Koszul matrix factorizations:** Favero–Kelly [10] (`arXiv:2609.12759v2`, Theorem `thm: KL`) express the primitive Chern character $\operatorname{ch}_k^{\mathrm{prim}}(\mathcal{G})$ of any coherent sheaf on a smooth unweighted projective hypersurface $X \subset \mathbb{P}^{2k+1}$ as a Kapustin–Li supertrace of its $2$-periodic Eisenbud resolution [11], specializing for complete intersections to Villaflor's Koszul determinant formula ([10, Theorem `thm: koszul det chprim`]). For non-CI surfaces on weighted double covers $X_{2e} \subset \mathbb{P}(1^5, e)$, neither the Koszul determinant formula nor the unweighted setup applies directly. Our Theorem B constructs explicit $2(m+1)\times 2(m+1)$ non-Koszul roll-up factorizations for all Hilbert–Burch surfaces, resolves the Shamash $K_0$ sign with the exact $F_0(-e)$ twist, and descends Favero–Kelly's formula cleanly through the $\mu_e$-cover $\widetilde{X}_{2e} \to X_{2e}$ with zero orbifold interference.
- **Unobstructed ambient normal bundles vs. twisted normal cohomology:** On unweighted sextic Calabi–Yau fourfolds $X_6 \subset \mathbb{P}^5$, [12] (`hodge_conjecture_231`) showed that failure of Bloch semiregularity is controlled by $a = h^1(Z, N_{Z/\mathbb{P}^5})$, so the non-ACM elliptic quintic scroll $E_5 \subset \mathbb{P}^4 \subset \mathbb{P}^5$ (having $h^1(N_{E_5/\mathbb{P}^5}) = 0$) acts as an unobstructed zero-defect control. On double covers $X_{2e} \subset \mathbb{P}(1^5, e)$, Theorem A shows that the controlling obstruction shifts from $H^1(N_{S/\mathbb{P}^4})$ to the **twisted** cohomology group $H^1(S, N_{S/\mathbb{P}^4}(-eH))$. Consequently, the exact same Hilbert-unobstructed surface $E_5$ ($h^1(N_{E_5/\mathbb{P}^4}) = 0$) exhibits a genuine $5$-dimensional Bloch semiregularity defect at $e = 2$ and $e = 3$, before recovering defect $0$ at the Calabi–Yau degree $e = 5$.

### 1.2 Summary of Certified Benchmarks

All ten certified benchmarks across Theorems C and D are collected in Table 1, transcribed directly from the dual-replayed verification logs (`dual_replay_log.txt`). Here $\eta := ([S_+])_{\mathrm{prim}} = \frac{1}{2}([S_+] - [S_-])$, $r_{\mathrm{ann}} := \operatorname{rk}(B_\eta)$, and $\mathrm{defect} := \operatorname{codim}_{\mathcal{U}_{2e}}(Z_S) - r_{\mathrm{ann}} = \dim\ker(\sigma_{S_+})$.

| Case | $e$ | Regime | Surface $S \subset \mathbb{P}^4$ ($d, H\!\cdot\!K_S, K_S^2, q, p_g$) | $S_+ \!\cdot\! S_-$ | $S_+^2$ | $\eta^2$ | $h^0(N)$ | $h^1(N(-e))$ | $\operatorname{codim} Z_S$ | $r_{\mathrm{ann}}$ | $\mathrm{defect}$ | $\dim Q_S(5e{-}5)$ |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Plane/e5` | 5 | CY4 | $\mathbb{P}^2$ ($1, -3, 9, 0, 0$) | $-40$ | $41$ | $81/2$ | $6$ | $0$ | $39$ | $39$ | $0$ | $1$ |
| `HB-1/e2` | 2 | Fano/RC | Cubic scroll $\mathbb{F}_1$ ($3, -5, 8, 0, 0$) | $-4$ | $13$ | $17/2$ | $18$ | $0$ | $5$ | $5$ | $0$ | $1$ |
| `HB-1/e5` | 5 | CY4 | Cubic scroll $\mathbb{F}_1$ ($3, -5, 8, 0, 0$) | $-100$ | $109$ | $209/2$ | $18$ | $0$ | $107$ | $107$ | $0$ | $1$ |
| `HB-1/e6` | 6 | Gen. type | Cubic scroll $\mathbb{F}_1$ ($3, -5, 8, 0, 0$) | $-156$ | $165$ | $321/2$ | $18$ | $0$ | $159$ | $159$ | $0$ | $1$ |
| `HB-2/e5` | 5 | CY4 | Castelnuovo quintic ($5, -3, 1, 0, 0$) | $-140$ | $165$ | $305/2$ | $32$ | $0$ | $163$ | $163$ | $0$ | $1$ |
| `HB-3/e5` | 5 | CY4 | Bordiga sextic ($6, -2, -1, 0, 0$) | $-160$ | $196$ | $178$ | $36$ | $0$ | $194$ | $194$ | $0$ | $1$ |
| `HB-4/e5` | 5 | CY4 | $\mathrm{Bl}_1(\mathrm{K3}_8)$ ($7, +1, -1, 0, 1$) | $-170$ | $219$ | $389/2$ | $45$ | $0$ | $215$ | $215$ | $0$ | $1$ |
| `E_5/e2` | 2 | Fano/RC | Elliptic quintic scroll ($5, -5, 0, 1, 0$) | $0$ | $25$ | $25/2$ | $25$ | $5$ | $10$ | $5$ | $5$ | $1$ |
| `E_5/e3` | 3 | Fano/RC | Elliptic quintic scroll ($5, -5, 0, 1, 0$) | $-30$ | $55$ | $85/2$ | $25$ | $5$ | $50$ | $45$ | $5$ | $1$ |
| `E_5/e5` | 5 | CY4 | Elliptic quintic scroll ($5, -5, 0, 1, 0$) | $-150$ | $175$ | $325/2$ | $25$ | $0$ | $175$ | $175$ | $0$ | $1$ |

---

## 2. Weighted Double Covers and Intrinsic Branch-Curve Coboundary Theory (Theorem A)

Let $P := \mathbb{C}[x_0, x_1, x_2, x_3, x_4]$, and for any $F_{2e} \in P_{2e}$ define the Jacobian ideal $J(F_{2e}) := (\partial_0 F_{2e}, \dots, \partial_4 F_{2e}) \subset P$ and Jacobian ring $R(F_{2e}) := P/J(F_{2e})$.

### Proposition 2.1 (Smoothness, $\mu_e$-Quotient Residues, and Asymmetric IVHS)
Let $e \ge 2$ and $F_{2e} \in P_{2e}$.
1. The weighted hypersurface $X_{2e} = \{w^2 + F_{2e}(x) = 0\} \subset \mathbb{P}(1^5, e)$ avoids the ambient orbifold singularity $P_{\mathrm{sing}} = [0:0:0:0:0:1]$, and $X_{2e}$ is smooth if and only if the branch divisor $B = \{F_{2e} = 0\} \subset \mathbb{P}^4$ is smooth (equivalently, $\operatorname{Proj}(P/J(F_{2e})) = \emptyset$; this criterion also holds over any field of characteristic $p \nmid 2e$).
2. Assume $B$ is smooth, and consider the smooth degree-$2e$ unweighted hypersurface
   $$
   \widetilde{X}_{2e} = \bigl\{ t^{2e} + F_{2e}(x_0,\dots,x_4) = 0 \bigr\} \subset \mathbb{P}^5
   $$
   together with the finite flat $\mu_e$-quotient $q \colon \widetilde{X}_{2e} \to X_{2e}$, $[x_0:\dots:x_4:t] \mapsto [x_0:\dots:x_4:t^e]$, where $\zeta \in \mu_e$ acts by $t \mapsto \zeta t$. Then $q^* \colon H^k(X_{2e}, \mathbb{Q}) \xrightarrow{\sim} H^k(\widetilde{X}_{2e}, \mathbb{Q})^{\mu_e}$ is an isomorphism of rational Hodge structures for all $k$, with $\int_{\widetilde{X}_{2e}} q^*\alpha \cup q^*\beta = e \int_{X_{2e}} \alpha \cup \beta$. In particular, $H^2(X_{2e}, \mathbb{Q}) = \mathbb{Q} H$, $H^6(X_{2e}, \mathbb{Q}) = \mathbb{Q} H^3$, and $H^4(X_{2e}, \mathbb{Q}) = \mathbb{Q} H^2 \oplus H^4_{\mathrm{prim}}(X_{2e}, \mathbb{Q})$ where $H^4_{\mathrm{prim}}(X_{2e}, \mathbb{Q})$ is the $(-1)$-eigenspace of the deck involution $\tau \colon w \mapsto -w$.
3. Griffiths' residue isomorphism on $\widetilde{X}_{2e}$ restricts on $\mu_e$-invariants to canonical isomorphisms
   $$
   \operatorname{Res} \colon R(F_{2e})_{(2p+1)e - 5} \;\xrightarrow{\;\sim\;}\; t^{e-1} R(F_{2e})_{(2p+1)e - 5} \;\xrightarrow{\;\sim\;}\; H^{4-p, p}_{\mathrm{prim}}(X_{2e}) \qquad (0 \le p \le 4),
   $$
   yielding $H^{4,0}(X_{2e}) \cong R(F_{2e})_{e-5}$, $H^{3,1}(X_{2e}) \cong R(F_{2e})_{3e-5}$, $H^{2,2}_{\mathrm{prim}}(X_{2e}) \cong R(F_{2e})_{5e-5}$, and $H^{1,3}(X_{2e}) \cong R(F_{2e})_{7e-5}$.
4. For any $\eta \in H^{2,2}_{\mathrm{prim}}(X_{2e})$ with residue dual functional $\ell_\eta \in R(F_{2e})_{5e-5}^\vee$ defined by $\ell_\eta(Q) := \langle \operatorname{Res}(Q), \eta \rangle_{X_{2e}}$, the first-order IVHS pairing along the double-cover family $\mathcal{U}_{2e}$,
   $$
   B_\eta \colon P_{2e} \times P_{3e-5} \longrightarrow \mathbb{C}, \qquad B_\eta(u, v) := \ell_\eta(u \cdot v) = -\langle \operatorname{Res}(v),\, \bar{\nabla}_u \eta \rangle_{X_{2e}},
   $$
   satisfies $T_{[F]} \mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = \ker_{\mathrm{left}}(B_\eta) / \langle F_{2e} \rangle$ and $\operatorname{codim}_{\mathcal{U}_{2e}} T_{[F]} \mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = \operatorname{rk}(B_\eta)$.

**Proof.**
*(1)* At $P_{\mathrm{sing}}$, $w^2 + F_{2e}(0) = 1 \neq 0$, so $X_{2e} \subset \mathbb{P}(1^5, e)_{\mathrm{sm}}$. On $\mathbb{P}(1^5, e)_{\mathrm{sm}}$, the Jacobian of $W(x,w) = w^2 + F_{2e}(x)$ is $(\partial_0 F_{2e}, \dots, \partial_4 F_{2e}, 2w)$. Whenever $p \nmid 2e$, vanishing of $2w$ forces $w = 0$, and Euler's identity $2e F_{2e} = \sum_{i=0}^4 x_i \partial_i F_{2e}$ forces $F_{2e} = 0$ whenever all $\partial_i F_{2e}$ vanish.

*(2)* The Jacobian of $t^{2e} + F_{2e}(x)$ on $\mathbb{P}^5$ is $(\partial_0 F_{2e}, \dots, \partial_4 F_{2e}, 2e t^{2e-1})$, which has no common projective zero iff $B$ is smooth. Since $X_{2e} = \widetilde{X}_{2e}/\mu_e$ is a finite quotient of a smooth projective fourfold by a finite group, $q^*$ identifies $H^k(X_{2e}, \mathbb{Q})$ with $H^k(\widetilde{X}_{2e}, \mathbb{Q})^{\mu_e}$ and scales cup products by $\deg(q) = e$. The Lefschetz hyperplane theorem on $\widetilde{X}_{2e} \subset \mathbb{P}^5$ gives $H^2(\widetilde{X}_{2e}, \mathbb{Q}) = \mathbb{Q} \widetilde{H}$ and $H^6(\widetilde{X}_{2e}, \mathbb{Q}) = \mathbb{Q} \widetilde{H}^3$; taking $\mu_e$-invariants gives $H^2(X_{2e}, \mathbb{Q}) = \mathbb{Q} H$ and $H^6(X_{2e}, \mathbb{Q}) = \mathbb{Q} H^3$. The $\tau$-invariant subspace of $H^4(X_{2e}, \mathbb{Q})$ is $\pi^* H^4(\mathbb{P}^4, \mathbb{Q}) = \mathbb{Q} H^2$, so its orthogonal complement $H^4_{\mathrm{prim}}(X_{2e}, \mathbb{Q})$ is the $\tau$-anti-invariant part.

*(3)* By Griffiths' residue theorem [13] on $\widetilde{X}_{2e} \subset \mathbb{P}^5$, $H^{4-p, p}_{\mathrm{prim}}(\widetilde{X}_{2e}) \cong \widetilde{R}_{2e(p+1)-6}$ where $\widetilde{R} = \mathbb{C}[x_0,\dots,x_4,t]/(J(F_{2e}), t^{2e-1})$. The holomorphic Euler form $\widetilde{\Omega}$ on $\mathbb{P}^5$ transforms by $\zeta^* \widetilde{\Omega} = \zeta \widetilde{\Omega}$ under $t \mapsto \zeta t$, while $t^{2e} + F_{2e}$ is $\mu_e$-invariant. Thus a residue $\operatorname{Res}(t^a Q(x)\,\widetilde{\Omega}/(t^{2e}+F_{2e})^{p+1})$ is $\mu_e$-invariant if and only if $a + 1 \equiv 0 \pmod e$. Among $0 \le a \le 2e-2$, the unique solution is $a = e - 1$, leaving $\deg Q = 2e(p+1) - 6 - (e-1) = (2p+1)e - 5$.

*(4)* A first-order double-cover deformation $F_{2e} + \varepsilon u$ ($u \in P_{2e}$) lifts to the $\mu_e$-invariant deformation $t^{2e} + F_{2e} + \varepsilon u$ of $\widetilde{X}_{2e}$. By Carlson–Griffiths [14], the Gauss–Manin derivative $\bar{\nabla}_u \colon H^{3,1}(X_{2e}) \to H^{2,2}_{\mathrm{prim}}(X_{2e})$ is induced by multiplication $P_{2e} \times R(F_{2e})_{3e-5} \to R(F_{2e})_{5e-5}$. Since $\langle \operatorname{Res}(v), \eta \rangle = 0$ identically along the family for $v \in P_{3e-5}$, differentiating gives $\langle \operatorname{Res}(v), \bar{\nabla}_u \eta \rangle = -\langle \bar{\nabla}_u \operatorname{Res}(v), \eta \rangle = -\ell_\eta(u \cdot v) = -B_\eta(u, v)$. By nondegeneracy of the cup product $H^{3,1}(X_{2e}) \times H^{1,3}(X_{2e}) \to \mathbb{C}$ and surjectivity of $\operatorname{Res} \colon P_{3e-5} \twoheadrightarrow H^{3,1}(X_{2e})$, $\bar{\nabla}_u \eta = 0$ if and only if $u \in \ker_{\mathrm{left}}(B_\eta)$. Since $2e F_{2e} \in J(F_{2e})_{2e} \subset \ker_{\mathrm{left}}(B_\eta)$, quotienting by $\langle F_{2e} \rangle$ yields $T_{[F]} \mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = \ker_{\mathrm{left}}(B_\eta)/\langle F_{2e} \rangle$ of codimension $\operatorname{rk}(B_\eta)$ in $\mathcal{U}_{2e}$. $\square$

### Definition 2.2 (Split-Surface Presentation, Tangent Space $V_{2e}$, and Quotient $Q_S(5e-5)$)
Let $S \subset \mathbb{P}^4$ be a smooth projective surface with saturated homogeneous ideal $I_S \subset P$ and invariants $(d, H\cdot K_S, K_S^2, c_2(S), \chi(\mathcal{O}_S))$ (where $d = \deg S$ and $K_S^2 + c_2(S) = 12\chi(\mathcal{O}_S)$). Suppose $G_e \in P_e$ and $F_{2e} \in P_{2e}$ satisfy
$$
F_{2e}(x) = -G_e(x)^2 + \sum_{j=0}^{r} B_j(x) \Delta_j(x), \qquad \Delta_j \in (I_S)_{d_j}, \quad B_j \in P_{2e - d_j},
$$
with $X_{2e} = \{w^2 + F_{2e} = 0\}$ smooth and $C := S \cap \{G_e = 0\}$ smooth. Then $\pi^{-1}(S) = S_+ \cup S_-$ splits into two smooth surfaces $S_\pm = \{x \in S,\, w = \pm G_e(x)\} \cong S$ intersecting along $C$, defining the primitive rational Hodge class
$$
\eta := ([S_+])_{\mathrm{prim}} = \frac{1}{2}\bigl([S_+] - [S_-]\bigr) \in H^{2,2}_{\mathrm{prim}}(X_{2e}, \mathbb{Q}).
$$
Let $\beta_F \colon N_{S/\mathbb{P}^4} = \mathcal{H}om_{\mathcal{O}_S}(\mathcal{I}_S/\mathcal{I}_S^2, \mathcal{O}_S) \to \mathcal{O}_S(2eH)$ be the normal derivative of $G_e^2 + F_{2e} \in I_S$, given locally by $\nu \mapsto \sum_{j=0}^r B_j|_S \cdot \nu(\Delta_j)$, and let $\bar{\beta}_F \colon N_{S/\mathbb{P}^4} \to \mathcal{O}_C(2eH)$ be its composition with restriction to $C$. Let $\rho_k \colon P_k \to H^0(C, \mathcal{O}_C(kH))$ denote restriction to $C$. Define:
1. The **split-surface first-order tangent subspace** $V_{2e} \subset P_{2e}$ as the preimage under $\rho_{2e}$ of $\bar{\beta}_F(H^0(S, N_{S/\mathbb{P}^4})) \subset H^0(C, \mathcal{O}_C(2eH))$ (when $\rho_{2e}$ is surjective with kernel $(I_S)_{2e} + G_e \cdot P_e$, $V_{2e}$ is spanned by $(I_S)_{2e}$, $G_e \cdot P_e$, and lifts of $\beta_F(H^0(S, N_{S/\mathbb{P}^4}))$).
2. The **degree-$(5e-5)$ split-surface quotient**
   $$
   Q_S(5e-5) := P_{5e-5} \big/ \bigl(V_{2e} \cdot P_{3e-5} + J(F_{2e})_{5e-5}\bigr).
   $$

### Proposition 2.3 (Excess Intersection, Elementary Modification, and the $3 \times 3$ Diagram)
In the setting of Definition 2.2 (with $e \ge 2$):
1. *(Chern classes and excess intersection).* The rank-$2$ normal bundle $N_{S_+/X_{2e}}$ has $c_1(N_{S_+/X_{2e}}) = (5 - e)H + K_S$ and
   $$
   S_+^2 = c_2(N_{S_+/X_{2e}}) = (10 - 5e + 2e^2)d + (5 - e)(H \cdot K_S) + K_S^2 - c_2(S).
   $$
   Along the branch curve $C \in |\mathcal{O}_S(eH)|$, the excess intersection pairing satisfies
   $$
   S_+ \cdot S_- = e\bigl(H \cdot K_S + (5 - 2e)d\bigr), \qquad S_+^2 + S_+ \cdot S_- = d^2, \qquad \eta^2 = \frac{1}{2}d^2 - S_+ \cdot S_-,
   $$
   and the holomorphic Euler characteristics satisfy
   $$
   \chi(\mathcal{O}_C(2eH)) - \chi(N_{S/\mathbb{P}^4}) = -\chi(N_{S_+/X_{2e}}),
   $$
   where $\chi(\mathcal{O}_C(2eH)) = \frac{e}{2}(3ed - H\cdot K_S)$ and $\chi(N_{S/\mathbb{P}^4}) = 2\chi(\mathcal{O}_S) + \frac{1}{2}(25d + 5H\cdot K_S) - d^2$.
2. *(Elementary modification and $3 \times 3$ diagram).* The normal bundles fit into a canonical commutative $3 \times 3$ diagram of coherent sheaves on $S$ with exact rows and columns:
   $$
   \begin{array}{ccccccccc}
   & & 0 & & 0 & & 0 & & \\
   & & \downarrow & & \downarrow & & \downarrow & & \\
   0 & \longrightarrow & N_{S/\mathbb{P}^4}(-eH) & = & N_{S/\mathbb{P}^4}(-eH) & \longrightarrow & 0 & \longrightarrow & 0 \\
   & & \downarrow & & \downarrow & & \downarrow & & \\
   0 & \longrightarrow & N_{S_+/X_{2e}} & \longrightarrow & N_{S/\mathbb{P}^4} & \xrightarrow{\;\bar{\beta}_F\;} & \mathcal{O}_C(2eH) & \longrightarrow & 0 \\
   & & \downarrow & & \downarrow & & \| & & \\
   0 & \longrightarrow & \omega_C(-(3e-5)H) & \longrightarrow & N_{S/\mathbb{P}^4}|_C & \xrightarrow{\;\beta_C\;} & \mathcal{O}_C(2eH) & \longrightarrow & 0 \\
   & & \downarrow & & \downarrow & & \downarrow & & \\
   & & 0 & & 0 & & 0 & &
   \end{array}
   $$
3. *(Unconditional surjectivity of the branch-curve coboundary).* Twisting the bottom row by $(3e-5)H$ yields the exact sequence on $C$:
   $$
   0 \longrightarrow \omega_C \longrightarrow N_{S/\mathbb{P}^4}|_C((3e-5)H) \xrightarrow{\;\beta_C((3e-5)H)\;} \mathcal{O}_C((5e-5)H) \longrightarrow 0,
   $$
   whose connecting homomorphism is $\phi_C \colon H^0(C, \mathcal{O}_C((5e-5)H)) \to H^1(C, \omega_C)$ (with $H^1(C, \omega_C) \cong k$ whenever $C$ is smooth and connected over a field $k$). Whenever $I_S$ is generated by homogeneous forms of degrees $d_j < 2e$ (which holds over any field $k$), we have $H^0(C, N_{S/\mathbb{P}^4}|_C(-2eH)) = 0$, $H^1(C, N_{S/\mathbb{P}^4}|_C((3e-5)H)) = 0$, and $H^1(C, \mathcal{O}_C((5e-5)H)) = 0$; consequently $\phi_C$ is **surjective**, with $\ker(\phi_C) = \operatorname{im}(\beta_C((3e-5)H))$.

**Proof.**
*(1)* On $E := \mathbb{P}(1^5, e)_{\mathrm{sm}}$, the weighted Euler sequence gives $c(T_E) = (1+H)^5(1+eH)$ and adjunction for $X_{2e} \in |\mathcal{O}_E(2eH)|$ gives
$$
c(T_{X_{2e}}) = \frac{(1+H)^5(1+eH)}{1+2eH} = 1 + (5-e)H + (10 - 5e + 2e^2)H^2 + \cdots.
$$
Dividing $c(T_{X_{2e}})|_S$ by $c(T_S) = 1 - K_S + c_2(S)$ gives $c_1(N_{S_+/X_{2e}}) = (5-e)H + K_S$ and
$$
S_+^2 = \int_S c_2(N_{S_+/X_{2e}}) = (10 - 5e + 2e^2)d + (5-e)(H\cdot K_S) + K_S^2 - c_2(S).
$$
Since $S_+ \cap S_- = C$ is a smooth curve of class $eH$ on $S_+$ and $S_-$, the excess normal bundle on $C$ is $N_{S_+/X_{2e}}|_C / N_{C/S_-} \cong \det(N_{S_+/X_{2e}})|_C \otimes \mathcal{O}_C(-eH) = (K_S + (5-2e)H)|_C$ [15, Ch. 6], whence
$$
S_+ \cdot S_- = \int_C \bigl(K_S + (5-2e)H\bigr) = e\bigl(H \cdot K_S + (5-2e)d\bigr).
$$
Adding $S_+^2$ and $S_+ \cdot S_-$ cancels every $e$-term and yields $10d + 5(H\cdot K_S) + K_S^2 - c_2(S) = 10d + 5(H\cdot K_S) + 2K_S^2 - 12\chi(\mathcal{O}_S)$, which equals $d^2$ by the double-point formula for smooth surfaces in $\mathbb{P}^4$ [15, §9.3], [16, App. A, Ex. 4.1.3]. Since $[S] = d H_{\mathbb{P}^4}^2$ in $H^4(\mathbb{P}^4, \mathbb{Q})$, pulling back along $\pi$ gives $[S_+] + [S_-] = \pi^*[S] = d H^2$; by deck-involution symmetry $\tau^* H = H$ and $H^4 = 2$, we have $[S_+] \cdot H^2 = [S_-] \cdot H^2 = d$, so $\eta = [S_+] - \frac{d}{2} H^2$ has $\eta^2 = S_+^2 - 2\cdot \frac{d}{2}\cdot d + \frac{d^2}{4}\cdot 2 = S_+^2 - \frac{1}{2}d^2 = \frac{1}{2}d^2 - S_+ \cdot S_-$. The Euler-characteristic identity follows immediately by additivity of $\chi$ on the middle row of part (2), with $\chi(\mathcal{O}_C(2eH)) = \chi(\mathcal{O}_S(2eH)) - \chi(\mathcal{O}_S(eH)) = \frac{e}{2}(3ed - H\cdot K_S)$ and $\chi(N_{S/\mathbb{P}^4})$ computed by Hirzebruch–Riemann–Roch using $c_1(N_{S/\mathbb{P}^4}) = K_S + 5H$ and $c_2(N_{S/\mathbb{P}^4}) = d^2$.

*(2)* The ambient open set $E_0 := \mathbb{P}(1^5, e) \setminus \{P_{\mathrm{sing}}\}$ is the total space of $\mathcal{O}_{\mathbb{P}^4}(e)$ with fiber coordinate $w$. The graph $Y_G = \{w = G_e(x)\} \cong \mathbb{P}^4$ splits $N_{S_+/E_0} \cong N_{S/\mathbb{P}^4} \oplus \mathcal{O}_S(eH)$. Writing $\tilde{w} = w - G_e(x)$ gives $W(x, G_e + \tilde{w}) = \tilde{w}^2 + 2G_e \tilde{w} + (G_e^2 + F_{2e})$, so the normal bundle sequence $0 \to N_{S_+/X_{2e}} \to N_{S_+/E_0} \xrightarrow{dW|_{S_+}} \mathcal{O}_S(2eH) \to 0$ has $dW|_{S_+} = (\beta_F, 2G_e|_S)$. Quotienting $N_{S_+/E_0}$ by the subbundle $\mathcal{O}_S(eH)$ and $\mathcal{O}_S(2eH)$ by its injective image $2G_e|_S \cdot \mathcal{O}_S(eH)$ produces the exact middle row $0 \to N_{S_+/X_{2e}} \to N_{S/\mathbb{P}^4} \xrightarrow{\bar{\beta}_F} \mathcal{O}_C(2eH) \to 0$. Since $\mathcal{O}_C(2eH)$ is supported on $C$, $\bar{\beta}_F$ factors through the restriction $N_{S/\mathbb{P}^4} \twoheadrightarrow N_{S/\mathbb{P}^4}|_C$ with kernel $N_{S/\mathbb{P}^4}(-eH)$, giving the surjection $\beta_C \colon N_{S/\mathbb{P}^4}|_C \twoheadrightarrow \mathcal{O}_C(2eH)$ of vector bundles on $C$. Its kernel is a line bundle of class
$$
\det(N_{S/\mathbb{P}^4}|_C) \otimes \mathcal{O}_C(-2eH) \cong \bigl(K_S + (5 - 2e)H\bigr)|_C \cong \bigl(K_S + eH - (3e-5)H\bigr)|_C = \omega_C(-(3e-5)H)
$$
by adjunction on $S$. Applying the Snake Lemma to the middle and bottom rows produces the exact left column $0 \to N_{S/\mathbb{P}^4}(-eH) \to N_{S_+/X_{2e}} \to \omega_C(-(3e-5)H) \to 0$.

*(3)* Since $S \subset \mathbb{P}^4$ is smooth, its conormal sheaf $\mathcal{I}_S/\mathcal{I}_S^2$ is locally free of rank $2$. Hence any presentation $\bigoplus_{j=0}^r \mathcal{O}_S(-d_j) \twoheadrightarrow \mathcal{I}_S/\mathcal{I}_S^2$ is locally split, so its dual $N_{S/\mathbb{P}^4} \hookrightarrow \bigoplus_{j=0}^r \mathcal{O}_S(d_j)$ is a locally split injection of vector bundles and remains injective after restricting to $C$ and twisting by $-2eH$:
$$
N_{S/\mathbb{P}^4}|_C(-2eH) \hookrightarrow \bigoplus_{j=0}^r \mathcal{O}_C((d_j - 2e)H).
$$
When $d_j < 2e$ for all $j$, every summand has negative degree on every component of $C$, forcing $H^0(C, N_{S/\mathbb{P}^4}|_C(-2eH)) = 0$. Since $\det(N_{S/\mathbb{P}^4}|_C) = \omega_C((5-e)H)$, rank-$2$ duality gives $(N_{S/\mathbb{P}^4}|_C)^\vee \otimes \omega_C \cong N_{S/\mathbb{P}^4}|_C((e-5)H)$, so Serre duality on $C$ yields
$$
H^1\bigl(C, N_{S/\mathbb{P}^4}|_C((3e-5)H)\bigr)^\vee \;\cong\; H^0\bigl(C, N_{S/\mathbb{P}^4}|_C(-2eH)\bigr) = 0.
$$
From the long exact cohomology sequence of $0 \to \omega_C \to N_{S/\mathbb{P}^4}|_C((3e-5)H) \to \mathcal{O}_C((5e-5)H) \to 0$, both $H^1(C, N_{S/\mathbb{P}^4}|_C((3e-5)H))$ and $H^1(C, \mathcal{O}_C((5e-5)H))$ vanish, and $\phi_C$ is surjective onto $H^1(C, \omega_C) \cong \mathbb{C}$. $\square$

### Theorem A (Intrinsic Branch-Curve Coboundary & Bloch Semiregularity Defect)
Let $e \ge 2$ and let $(S, G_e, F_{2e}, X_{2e}, C)$ satisfy Definition 2.2 over $\mathbb{C}$, together with the following hypotheses:
- **(H1)** *(Restriction surjectivity).* $H^1(\mathbb{P}^4, \mathcal{I}_S(k)) = 0$ for $k \in \{e, 2e, 3e-5, 4e-5, 5e-5\}$, and $H^1(S, \mathcal{O}_S(k)) = 0$ for $k \in \{e, 2e, 2e-5, 4e-5\}$ (note $H^1(S, \mathcal{O}_S(-H)) = 0$ holds automatically for $e = 2$ by Kodaira vanishing).
- **(H2)** *(Low-degree generation & smooth irreducible branch curve).* $I_S$ is generated in degrees $d_j < 2e$, and $C = S \cap \{G_e = 0\}$ is smooth (hence connected and irreducible in characteristic $0$ by Kodaira vanishing $H^1(S, \mathcal{O}_S(-eH)) = 0$).
- **(H3)** *(Hilbert unobstructedness & surface rigidity).* $H^1(S, N_{S/\mathbb{P}^4}) = H^2(S, N_{S/\mathbb{P}^4}) = 0$, $H \cdot K_S < ed$, and $H^0(S_+, N_{S_+/X_{2e}}) = 0$ (equivalently $\bar{\beta}_F \colon H^0(S, N_{S/\mathbb{P}^4}) \to H^0(C, \mathcal{O}_C(2eH))$ is injective).
- **(H4)** *(Nonzero primitive class).* $\eta^2 = \frac{1}{2}d^2 - e(H\cdot K_S + (5-2e)d) \neq 0$, so $\eta = ([S_+])_{\mathrm{prim}} \neq 0$.

Then:
1. *(Smooth local incidence branch).* We have $H^2(S_+, N_{S_+/X_{2e}}) = 0$, and the local analytic incidence branch $Z_S \subset \mathcal{U}_{2e}$ of smooth double covers containing a deformation of the split surface $S_+$ is smooth at $[F_{2e}]$ of exact codimension
   $$
   \operatorname{codim}_{\mathcal{U}_{2e}}(Z_S) = h^0(C, \mathcal{O}_C(2eH)) - h^0(S, N_{S/\mathbb{P}^4}) = h^1(S_+, N_{S_+/X_{2e}}) = -\chi(N_{S_+/X_{2e}}),
   $$
   with Zariski tangent space $T_{[F_{2e}]} Z_S = V_{2e} / \langle F_{2e} \rangle$.
2. *(Branch-curve quotient saturation & very-general RHC).* Restriction $\rho_{5e-5}$ induces a canonical surjection $Q_S(5e-5) \twoheadrightarrow H^1(C, \omega_C) \cong \mathbb{C}$, so $\dim_{\mathbb{C}} Q_S(5e-5) \ge 1$. Whenever $\dim_{\mathbb{C}} Q_S(5e-5) = 1$:
   - There exists a unique nonzero scalar $\lambda \in \mathbb{C}^\times$ such that $\ell_\eta(Q) = \lambda \cdot \phi_C(\rho_{5e-5}(Q))$ for all $Q \in P_{5e-5}$.
   - For a very general member $X \in Z_S$ (in the sense of Cattani–Deligne–Kaplan [4]), $\operatorname{Hdg}^4(X, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q} \eta$, and the Rational Hodge Conjecture holds unconditionally in all cohomology degrees for $X$.
3. *(Exact Bloch semiregularity kernel and IVHS pairing rank).* Assume $\dim_{\mathbb{C}} Q_S(5e-5) = 1$ and $H^0(C, \omega_C(-(3e-5)H)) = 0$ (which holds automatically whenever $S_+ \cdot S_- < 0$). Let $\sigma_{S_+} \colon H^1(S_+, N_{S_+/X_{2e}}) \to H^3(X_{2e}, \Omega^1_{X_{2e}})$ denote Bloch's semiregularity map [2, 3]. Then
   $$
   \ker(\sigma_{S_+}) \;\cong\; H^1\bigl(S, N_{S/\mathbb{P}^4}(-eH)\bigr), \qquad \operatorname{rk}(B_\eta) \;=\; \operatorname{codim}_{\mathcal{U}_{2e}}(Z_S) - h^1\bigl(S, N_{S/\mathbb{P}^4}(-eH)\bigr).
   $$
4. *(Smoothness and reducedness criterion).* Under the hypotheses of (3), the excess Zariski tangent dimension of the local Hodge locus $\mathrm{NL}_{\mathcal{U}_{2e}}(\eta)$ over $Z_S$ is exactly $\dim T_{[F_{2e}]}\mathrm{NL}_{\mathcal{U}_{2e}}(\eta) - \dim T_{[F_{2e}]} Z_S = h^1(S, N_{S/\mathbb{P}^4}(-eH))$. In particular, if $h^1(S, N_{S/\mathbb{P}^4}(-eH)) = 0$, then the local Hodge locus $\mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = Z_S$ is **smooth and reduced** of codimension $-\chi(N_{S_+/X_{2e}})$ at $[F_{2e}]$.

**Proof.**
*(1)* Since $C$ is smooth and irreducible with $\deg_C(\omega_C(-2eH)) = e(H\cdot K_S - ed) < 0$ by (H3), Serre duality on $C$ gives $H^1(C, \mathcal{O}_C(2eH)) \cong H^0(C, \omega_C(-2eH))^\vee = 0$. The long exact sequence of $0 \to N_{S_+/X_{2e}} \to N_{S/\mathbb{P}^4} \xrightarrow{\bar{\beta}_F} \mathcal{O}_C(2eH) \to 0$ together with (H3) then gives $H^2(S_+, N_{S_+/X_{2e}}) = 0$ and the exact sequence
$$
0 \longrightarrow H^0(S, N_{S/\mathbb{P}^4}) \xrightarrow{\;\bar{\beta}_F\;} H^0(C, \mathcal{O}_C(2eH)) \xrightarrow{\;\delta_0\;} H^1(S_+, N_{S_+/X_{2e}}) \longrightarrow 0,
$$
so $h^1(S_+, N_{S_+/X_{2e}}) = h^0(\mathcal{O}_C(2eH)) - h^0(N_{S/\mathbb{P}^4}) = -\chi(N_{S_+/X_{2e}})$.

Because $H^1(S, N_{S/\mathbb{P}^4}) = 0$, $\operatorname{Hilb}(\mathbb{P}^4)$ is smooth at $[S]$ of dimension $h^0(N_{S/\mathbb{P}^4})$. By (H3), $H\cdot(K_S - kH) = H\cdot K_S - kd < 0$ for both $k = e$ and $k = 2e$, so Serre duality gives $H^2(S, \mathcal{O}_S(kH)) \cong H^0(S, \omega_S(-kH))^\vee = 0$ for $k \in \{e, 2e\}$. Combined with $H^1(\mathcal{I}_S(e)) = H^1(\mathcal{I}_S(2e)) = H^1(\mathcal{O}_S(e)) = H^1(\mathcal{O}_S(2e)) = 0$ from (H1), cohomology and base change over a small analytic open neighborhood $U_{\mathrm{Hilb}} \subset \operatorname{Hilb}(\mathbb{P}^4)$ of $[S]$ ensures that $h^0(\mathcal{O}_{S'}(e))$, $h^0(\mathcal{O}_{S'}(2e))$, and $h^0(\mathcal{I}_{S'}(2e))$ are locally constant and $P_{2e} \twoheadrightarrow H^0(\mathcal{O}_{S'}(2e))$ is surjective. Hence the incidence variety $\widetilde{\mathcal{I}}_S = \{(S', [\bar{G}', F']) : F'|_{S'} = -(\bar{G}')^2\}$ (modulo the $\mathbb{C}^*$-scaling $(\bar{G}', F') \mapsto (\lambda \bar{G}', \lambda^2 F')$, which acts freely on $\bar{G}' \neq 0$ because $\bar{G}' \in H^0(\mathcal{O}_{S'}(e)) \setminus \{0\}$ has weight $1$) is a smooth manifold near $(S, [\bar{G}_e, F_{2e}])$ of dimension
$$
h^0(N_{S/\mathbb{P}^4}) + h^0(\mathcal{O}_S(e)) + h^0(\mathcal{I}_S(2e)) - 1 = \dim \mathcal{U}_{2e} - \bigl(h^0(\mathcal{O}_C(2eH)) - h^0(N_{S/\mathbb{P}^4})\bigr).
$$
The tangent space to the fiber of the projection $\mathrm{pr} \colon \widetilde{\mathcal{I}}_S \to \mathcal{U}_{2e}$ at $(S, [\bar{G}_e, F_{2e}])$ consists of pairs $(\nu, \delta \bar{G}) \in H^0(N_{S/\mathbb{P}^4}) \oplus H^0(\mathcal{O}_S(e))$ satisfying $\beta_F(\nu) + 2 \bar{G}_e \delta\bar{G} = 0$ in $H^0(\mathcal{O}_S(2e))$ (with scaling $\delta \bar{G} = \frac{1}{2}\bar{G}_e$ matching $\delta F = F_{2e}$), which is precisely $\ker(dW|_{S_+}) = H^0(S_+, N_{S_+/X_{2e}}) = 0$. Therefore $\mathrm{pr}$ is an immersion at $(S, [\bar{G}_e, F_{2e}])$ onto a smooth local analytic submanifold $Z_S \subset \mathcal{U}_{2e}$ of codimension $h^0(\mathcal{O}_C(2eH)) - h^0(N_{S/\mathbb{P}^4})$ with tangent space $V_{2e}/\langle F_{2e} \rangle$.

*(2)* From $0 \to \mathcal{O}_S(k-e) \xrightarrow{\cdot G_e} \mathcal{O}_S(k) \to \mathcal{O}_C(k) \to 0$ and (H1), the restriction maps $\rho_{2e}$, $\rho_{3e-5}$, and $\rho_{5e-5}$ are surjective, and $\ker(\rho_{5e-5}) = (I_S)_{5e-5} + G_e \cdot P_{4e-5}$. Because $I_S$ is generated in degrees $< 2e$, $(I_S)_{5e-5} = (I_S)_{2e} \cdot P_{3e-5} \subset V_{2e} \cdot P_{3e-5}$ and $G_e \cdot P_{4e-5} = (G_e \cdot P_e) \cdot P_{3e-5} \subset V_{2e} \cdot P_{3e-5}$. For any $v \in V_{2e}$ with $\rho_{2e}(v) = \bar{\beta}_F(\nu)$ ($\nu \in H^0(N_{S/\mathbb{P}^4})$) and any $g \in P_{3e-5}$, we have $\rho_{5e-5}(v \cdot g) = \beta_C((3e-5)H)(\nu|_C \cdot \rho_{3e-5}(g)) \in \ker(\phi_C)$. Likewise, differentiating $F_{2e} = -G_e^2 + \sum_j B_j \Delta_j$ with respect to $x_k$ and restricting to $C = S \cap \{G_e = 0\}$ gives $(\partial_k F_{2e})|_C = \sum_j B_j|_C (\partial_k \Delta_j)|_C$, so for any $h \in P_{3e-4}$, $\rho_{5e-5}(h \cdot \partial_k F_{2e}) = \beta_C((3e-5)H)(\nu_{h \partial_k}|_C) \in \ker(\phi_C)$, where $\nu_{h\partial_k}$ is the normal image of the twisted vector field $h \partial_k \in H^0(\mathbb{P}^4, T_{\mathbb{P}^4}(3e-5))$. Thus $\phi_C \circ \rho_{5e-5}$ vanishes on $V_{2e} \cdot P_{3e-5} + J(F_{2e})_{5e-5}$, inducing a surjection $Q_S(5e-5) \twoheadrightarrow H^1(C, \omega_C) \cong \mathbb{C}$ by Proposition 2.3(3).

On the other hand, since $S_+$ deforms smoothly over $Z_S$, $\eta$ stays of type $(2,2)$ along $Z_S$, so $T_{[F_{2e}]} Z_S \subset T_{[F_{2e}]}\mathrm{NL}_{\mathcal{U}_{2e}}(\eta)$, meaning $\ell_\eta$ annihilates $V_{2e} \cdot P_{3e-5} + J(F_{2e})_{5e-5}$ and descends to a nonzero element of $Q_S(5e-5)^\vee$ by (H4). When $\dim_{\mathbb{C}} Q_S(5e-5) = 1$, both $\ell_\eta$ and $\phi_C \circ \rho_{5e-5}$ span $Q_S(5e-5)^\vee$, so $\ell_\eta = \lambda \cdot (\phi_C \circ \rho_{5e-5})$ for a unique $\lambda \in \mathbb{C}^\times$.

Now let $Z_S^\circ$ be the irreducible component of the smooth split-surface locus dominating the germ $Z_S$ (over a local marking). By Cattani–Deligne–Kaplan [4], the locus of smooth members $X \in Z_S^\circ$ carrying a rational primitive $(2,2)$-class $\gamma$ not remaining of type $(2,2)$ throughout $Z_S^\circ$ is a countable union of proper algebraic subvarieties. For any $X$ outside this countable union, parallel transport of every $\gamma \in \operatorname{Hdg}^4_{\mathrm{prim}}(X, \mathbb{Q})$ to $X_{2e}$ remains of type $(2,2)$ along $T_{[F_{2e}]} Z_S$, hence defines a functional $\ell_\gamma \in Q_S(5e-5)^\vee = \mathbb{C}\ell_\eta$. Since both $\gamma$ and $\eta$ are rational, $\gamma \in \mathbb{Q}\eta$. Together with $H^2(X, \mathbb{Q}) = \mathbb{Q} H$ and $H^6(X, \mathbb{Q}) = \mathbb{Q} H^3$ (Proposition 2.1(2)), this establishes RHC in all degrees for very general $X \in Z_S^\circ$.

*(3)* Multiplication by $v_C \in H^0(C, \mathcal{O}_C((3e-5)H))$ defines a morphism from the bottom row $0 \to \omega_C(-(3e-5)H) \to N_{S/\mathbb{P}^4}|_C \xrightarrow{\beta_C} \mathcal{O}_C(2eH) \to 0$ of Proposition 2.3(2) to its $(3e-5)H$-twist $0 \to \omega_C \to N_{S/\mathbb{P}^4}|_C((3e-5)H) \to \mathcal{O}_C((5e-5)H) \to 0$. Functoriality of connecting homomorphisms gives
$$
\phi_C(u_C \cdot v_C) = \langle \delta_C(u_C),\, v_C \rangle_{\mathrm{Serre}} \qquad \forall u_C \in H^0(C, \mathcal{O}_C(2eH)),\; v_C \in H^0(C, \mathcal{O}_C((3e-5)H)),
$$
where $\delta_C \colon H^0(C, \mathcal{O}_C(2eH)) \to H^1(C, \omega_C(-(3e-5)H)) \cong H^0(C, \mathcal{O}_C((3e-5)H))^\vee$ is the connecting map of the bottom row. Similarly, the vertical map from the middle row to the bottom row in Proposition 2.3(2) yields the factorization $\delta_C = \psi \circ \delta_0$, where $\psi \colon H^1(S_+, N_{S_+/X_{2e}}) \to H^1(C, \omega_C(-(3e-5)H))$ comes from the left column.

For any $u \in P_{2e}$, the first-order horizontal deformation obstruction $o_{S_+}(\kappa(u)) \in H^1(S_+, N_{S_+/X_{2e}})$ equals $\delta_0(\rho_{2e}(u))$ by functoriality of connecting homomorphisms on the map from $0 \to T_{X_{2e}}|_{S_+} \to T_E|_{S_+} \to \mathcal{O}_{S_+}(2eH) \to 0$ to the middle row of Proposition 2.3(2). Since both $\rho_{2e}$ and $\delta_0$ are surjective, $\delta_0 \circ \rho_{2e} \colon P_{2e} \twoheadrightarrow H^1(S_+, N_{S_+/X_{2e}})$ is surjective. By Buchweitz–Flenner [3, §5], $\sigma_{S_+}(o_{S_+}(\kappa(u))) = c_0 \bar{\nabla}_u [S_+] = c_0 \bar{\nabla}_u \eta \in H^3(X_{2e}, \Omega^1_{X_{2e}})$ for a universal nonzero rational constant $c_0$. Pairing against $\operatorname{Res}(v) \in H^{3,1}(X_{2e})$ for $v \in P_{3e-5}$ and applying part (2) yields:
$$
\bigl\langle \sigma_{S_+}(\delta_0(\rho_{2e}(u))),\, \operatorname{Res}(v) \bigr\rangle_{X_{2e}} = -c_0 B_\eta(u, v) = -c_0 \lambda\, \phi_C(\rho_{2e}(u) \cdot \rho_{3e-5}(v)) = -c_0 \lambda\, \langle \psi(\delta_0(\rho_{2e}(u))),\, \rho_{3e-5}(v) \rangle_{\mathrm{Serre}}.
$$
(Notice that although $\rho_{3e-5}(J(F_{2e})_{3e-5})$ is nonzero for $e \ge 4$, the identity above shows that $\operatorname{im}(\psi)$ automatically annihilates $\rho_{3e-5}(J(F_{2e})_{3e-5})$ because $\phi_C(\rho_{5e-5}(J(F_{2e})_{5e-5})) = 0$.) Since $\operatorname{Res} \colon P_{3e-5} \twoheadrightarrow H^{3,1}(X_{2e})$ and $\rho_{3e-5} \colon P_{3e-5} \twoheadrightarrow H^0(C, \mathcal{O}_C((3e-5)H))$ are both surjective, and both $H^{1,3} \times H^{3,1} \to \mathbb{C}$ and Serre duality on $C$ are nondegenerate, a class $\xi = \delta_0(\rho_{2e}(u)) \in H^1(S_+, N_{S_+/X_{2e}})$ lies in $\ker(\sigma_{S_+})$ if and only if $\psi(\xi) = 0$. Hence $\ker(\sigma_{S_+}) = \ker(\psi)$, and $\operatorname{rk}(B_\eta) = \operatorname{rk}(\delta_C) = \operatorname{rk}(\psi) = h^1(S_+, N_{S_+/X_{2e}}) - \dim\ker(\psi)$.

Finally, the cohomology sequence of the left column $0 \to N_{S/\mathbb{P}^4}(-eH) \to N_{S_+/X_{2e}} \to \omega_C(-(3e-5)H) \to 0$ reads
$$
H^0\bigl(C, \omega_C(-(3e-5)H)\bigr) \longrightarrow H^1\bigl(S, N_{S/\mathbb{P}^4}(-eH)\bigr) \longrightarrow H^1\bigl(S_+, N_{S_+/X_{2e}}\bigr) \xrightarrow{\;\psi\;} H^1\bigl(C, \omega_C(-(3e-5)H)\bigr).
$$
When $H^0(C, \omega_C(-(3e-5)H)) = 0$ (which is automatic if $\deg_C \omega_C(-(3e-5)H) = S_+ \cdot S_- < 0$), we obtain $\ker(\sigma_{S_+}) = \ker(\psi) \cong H^1(S, N_{S/\mathbb{P}^4}(-eH))$ and $\operatorname{rk}(B_\eta) = \operatorname{codim}_{\mathcal{U}_{2e}}(Z_S) - h^1(S, N_{S/\mathbb{P}^4}(-eH))$.

*(4)* Since $Z_S \subset \mathrm{NL}_{\mathcal{U}_{2e}}(\eta)$ as analytic germs, $T_{[F_{2e}]} Z_S \subset T_{[F_{2e}]} \mathrm{NL}_{\mathcal{U}_{2e}}(\eta)$ has codimension $\operatorname{codim}_{\mathcal{U}_{2e}}(Z_S) - \operatorname{rk}(B_\eta) = h^1(S, N_{S/\mathbb{P}^4}(-eH))$. When $h^1(S, N_{S/\mathbb{P}^4}(-eH)) = 0$, the local dimension of $\mathrm{NL}_{\mathcal{U}_{2e}}(\eta)$ (at least $\dim Z_S$) equals its Zariski tangent dimension $\dim T_{[F_{2e}]} \mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = \dim Z_S$, so the germ $\mathrm{NL}_{\mathcal{U}_{2e}}(\eta)$ is regular (smooth and reduced) and coincides with $Z_S$. $\square$

---

## 3. Non-Koszul Eisenbud Roll-Up Matrix Factorizations and Weighted Favero–Kelly Supertrace (Theorem B)

Let $S \subset \mathbb{P}^4$ be a codimension-$2$ arithmetically Cohen–Macaulay (ACM) surface defined by a Hilbert–Burch $m \times (m+1)$ matrix $M = (M_{i,j})$ ($0 \le i \le m-1$, $0 \le j \le m$, $n := m+1$) over $P = \mathbb{C}[x_0,\dots,x_4]$, with minimal free resolution
$$
0 \longrightarrow F_2 = \bigoplus_{i=0}^{m-1} P(-s_i) \xrightarrow{\;M^T\;} F_1 = \bigoplus_{j=0}^{m} P(-d_j) \xrightarrow{\;\Delta\;} F_0 = P \longrightarrow P/I_S \longrightarrow 0,
$$
where $\Delta = (\Delta_0, \dots, \Delta_m)$ is the row vector of signed $m \times m$ minors $\Delta_j := (-1)^j \det(M_{\text{del col } j})$, satisfying $\sum_{j=0}^m M_{i,j} \Delta_j = 0$ and the degree balance $\sum_{i=0}^{m-1} s_i = \sum_{j=0}^m d_j$ [17, Thm. 20.15]. Given $G_e \in P_e$ and $B = (B_0, \dots, B_m)$ with $\deg B_j = 2e - d_j$, set
$$
F_{2e}(x) := -G_e(x)^2 + \sum_{j=0}^m B_j(x)\Delta_j(x), \qquad W(x, w) := w^2 + F_{2e}(x) \in S_{\mathrm{wt}} := P[w].
$$
Form the $(m+1) \times (m+1)$ matrix $U := \binom{B}{M}$ with row $0$ equal to $B$ and rows $1, \dots, m$ equal to $M_0, \dots, M_{m-1}$, and define the $m \times (m+1)$ **cofactor homotopy matrix** $E = (E_{i,j})$ by
$$
E_{i,j} := (-1)^{i+1+j} \det\bigl(U_{\text{del row } i+1,\text{ del col } j}\bigr) \qquad (0 \le i \le m-1,\; 0 \le j \le m).
$$
Then $\binom{\Delta}{E} = \operatorname{adj}(U)^T$ and $\det(U) = \sum_{j=0}^m B_j \Delta_j$.

### Theorem B (Universal Non-Koszul Roll-Up, Shamash $K_0$ Sign, and Weighted Favero–Kelly Pullback)
With the notation above (for any $m \ge 1$ and $e \ge 2$):
1. *(Universal $2(m+1) \times 2(m+1)$ roll-up factorization).* Define the $2(m+1) \times 2(m+1)$ block matrices (with row block sizes $(1, n, m)$ and column block sizes $(n, 1, m)$ for $A_+$, and row sizes $(n, 1, m)$, column sizes $(1, n, m)$ for $B_+$):
   $$
   A_+ := \begin{pmatrix} \Delta & w - G_e & 0 \\ (w + G_e) I_n & -B^T & M^T \\ E & 0 & -(w - G_e) I_m \end{pmatrix}, \qquad
   B_+ := \begin{pmatrix} B^T & (w - G_e) I_n & M^T \\ w + G_e & -\Delta & 0 \\ 0 & E & -(w + G_e) I_m \end{pmatrix}.
   $$
   Then $A_+ B_+ = B_+ A_+ = (w^2 + F_{2e}) I_{2(m+1)}$ identically in $M_{2(m+1)}(S_{\mathrm{wt}})$. Moreover, setting graded free $S_{\mathrm{wt}}$-modules $\mathcal{E}_0^{\mathrm{sh}} := F_0(-2e) \oplus F_1(-e) \oplus F_2$ and $\mathcal{E}_1^{\mathrm{sh}} := F_1(-2e) \oplus F_0(-3e) \oplus F_2(-e)$, the map $A_+ \colon \mathcal{E}_1^{\mathrm{sh}} \to \mathcal{E}_0^{\mathrm{sh}}$ is homogeneous of degree $0$.
2. *(Exact Shamash resolution, Hilbert numerator, and $K_0$ sign).* On smooth $X_{2e} = \{W = 0\} \subset \mathbb{P}(1^5, e)$, the Shamash–Eisenbud $2$-periodic resolution of $\mathcal{O}_{S_+}$ yields the exact sequence
   $$
   0 \longrightarrow \operatorname{coker}(A_+|_{X_{2e}}) \longrightarrow \bigl(F_0(-e) \oplus F_1\bigr)|_{X_{2e}} \longrightarrow F_0|_{X_{2e}} \longrightarrow \mathcal{O}_{S_+} \longrightarrow 0,
   $$
   whose $S_{\mathrm{wt}}$-Hilbert numerators satisfy the exact polynomial identity in $\mathbb{Z}[t]$:
   $$
   h(\operatorname{coker} A_+) - h(\mathcal{O}_{S_+}) \;=\; (1 - t^{2e})\bigl(t^e h_{F_0} + h_{F_1} - h_{F_0}\bigr),
   $$
   where $h_{F_0} = 1$, $h_{F_1} = \sum_{j=0}^m t^{d_j}$, $h_{F_2} = \sum_{i=0}^{m-1} t^{s_i}$, and $h(\mathcal{O}_{S_+}) = (1 - t^e)(h_{F_0} - h_{F_1} + h_{F_2})$. Passing to $K_0(X_{2e})$ and taking $\operatorname{ch}_2^{\mathrm{prim}}$ yields
   $$
   \operatorname{ch}_2^{\mathrm{prim}}(\operatorname{coker} A_+) \;=\; +\operatorname{ch}_2^{\mathrm{prim}}(\mathcal{O}_{S_+}) \;=\; +([S_+])_{\mathrm{prim}} \;=\; +\eta, \qquad \operatorname{ch}_2^{\mathrm{prim}}(\operatorname{coker} B_+) \;=\; -\eta.
   $$
3. *(Weighted Favero–Kelly pullback and $S_6$-antisymmetrization).* Pulling back $(A_+, B_+)$ along $q \colon \widetilde{X}_{2e} \to X_{2e}$ ($w \mapsto t^e$) produces a homogeneous matrix factorization $(\widetilde{A}_+, \widetilde{B}_+)$ of $\widetilde{W} = t^{2e} + F_{2e}(x)$ on $\widetilde{X}_{2e} \subset \mathbb{P}^5$. Because $w$ occurs only linearly with constant coefficients $\pm 1$ in $A_+$ and $B_+$, the supertrace polynomial
   $$
   P_{\mathrm{single}}(x) := \operatorname{tr}\bigl(\partial_0 A_+ \partial_1 B_+ \partial_2 A_+ \partial_3 B_+ \partial_4 A_+ \partial_w B_+ - \partial_0 B_+ \partial_1 A_+ \partial_2 B_+ \partial_3 A_+ \partial_4 B_+ \partial_w A_+\bigr)
   $$
   is identically **$w$-free** and homogeneous of degree $5e - 5$ in $P = \mathbb{C}[x_0,\dots,x_4]$. Under Favero–Kelly [10, Theorem `thm: KL`] and Proposition 2.1(3),
   $$
   \operatorname{ch}_2^{\mathrm{prim}}(q^* \operatorname{coker} A_+) \;=\; -t^{e-1} P_{\mathrm{single}}(x) \;\in\; t^{e-1} R(F_{2e})_{5e-5} \;\cong\; H^{2,2}_{\mathrm{prim}}(X_{2e}).
   $$
   Finally, letting $P_{\mathrm{anti}}(x) := \sum_{\sigma \in S_6} \operatorname{sgn}(\sigma) \operatorname{str}(\partial_{\sigma(0)} A_+ \partial_{\sigma(1)} B_+ \cdots \partial_{\sigma(5)} B_+)$ and $P_{\mathrm{DP}}(x) := \sum_{\pi \in S_5} \operatorname{sgn}(\pi) \operatorname{str}(\partial_w A_+ \partial_{\pi(0)} B_+ \cdots \partial_{\pi(4)} B_+)$, we have the exact polynomial identity $P_{\mathrm{anti}}(x) = -6\, P_{\mathrm{DP}}(x)$ in $P_{5e-5}$ and the Jacobian-ring congruence $P_{\mathrm{anti}}(x) \equiv 720\, P_{\mathrm{single}}(x) \pmod{J(F_{2e})}$.

**Proof.**
*(1)* Transposing the Cramer adjugate identity $U \cdot \operatorname{adj}(U) = \operatorname{adj}(U) \cdot U = (\det U) I_{n}$ yields
$$
\begin{pmatrix} \Delta \\ E \end{pmatrix} \begin{pmatrix} B^T & M^T \end{pmatrix} = \begin{pmatrix} B^T & M^T \end{pmatrix} \begin{pmatrix} \Delta \\ E \end{pmatrix} = \Bigl(\sum_{j=0}^m B_j \Delta_j\Bigr) I_{n},
$$
giving $\Delta B^T = \sum B_j \Delta_j$, $\Delta M^T = 0$, $E B^T = 0$, $E M^T = (\sum B_j \Delta_j) I_m$, and $B^T \Delta + M^T E = (\sum B_j \Delta_j) I_n$. Expanding the block products $A_+ B_+$ and $B_+ A_+$ directly gives $(w^2 - G_e^2 + \sum B_j \Delta_j) I_{2n} = W I_{2n}$ on every diagonal block and $0$ on every off-diagonal block. For homogeneity of $A_+ \colon \mathcal{E}_1^{\mathrm{sh}} \to \mathcal{E}_0^{\mathrm{sh}}$, note that $\deg(E_{i,j}) = 2e + \sum_{r \neq i} s_r - \sum_{k \neq j} d_k = 2e + d_j - s_i$ by $\sum s_r = \sum d_k$, matching the shift difference $(2e + d_j) - s_i$; every remaining block shift matches $\deg(\Delta_j) = d_j$, $\deg(w \pm G_e) = e$, $\deg(-B_j) = 2e - d_j$, and $\deg(M_{i,j}) = s_i - d_j$ identically.

*(2)* Over $S_{\mathrm{wt}}$, tensoring the Hilbert–Burch resolution $F_\bullet$ of $P/I_S$ with the Koszul complex on $w - G_e$ gives a $3$-step free resolution $0 \to C_3 \xrightarrow{d_3} C_2 \xrightarrow{d_2} C_1 \xrightarrow{d_1} C_0 \to S_{\mathrm{wt}}/(I_S, w - G_e) \to 0$ with $C_0 = F_0$, $C_1 = F_1 \oplus F_0(-e)$, $C_2 = F_1(-e) \oplus F_2$, $C_3 = F_2(-e)$, and differentials
$$
d_1 = \begin{pmatrix} \Delta & w - G_e \end{pmatrix}, \qquad
d_2 = \begin{pmatrix} (w - G_e) I_n & M^T \\ -\Delta & 0 \end{pmatrix}, \qquad
d_3 = \begin{pmatrix} M^T \\ -(w - G_e) I_m \end{pmatrix}.
$$
Using the adjugate identities from part (1) and $W = (w + G_e)(w - G_e) + \sum_{j=0}^m B_j \Delta_j$, the degree-$+1$ maps
$$
s_1^{(0)} = \begin{pmatrix} B^T \\ w + G_e \end{pmatrix} \colon C_0(-2e) \to C_1, \qquad
s_1^{(1)} = \begin{pmatrix} (w + G_e) I_n & -B^T \\ E & 0 \end{pmatrix} \colon C_1(-2e) \to C_2, \qquad
s_1^{(2)} = \begin{pmatrix} E & -(w + G_e) I_m \end{pmatrix} \colon C_2(-2e) \to C_3
$$
satisfy $d s_1 + s_1 d = W \cdot \mathrm{id}_{C_\bullet}$ and $s_1^2 = 0$ identically (since $s_1^{(1)} s_1^{(0)} = \binom{0}{EB^T} = 0$ and $s_1^{(2)} s_1^{(1)} = (0,\; -EB^T) = 0$), so all higher Shamash homotopies vanish ($s_{\ge 2} = 0$). By Eisenbud's Shamash theorem [11, §7], the $2$-periodic tail starting at homological degree $2$ on $\mathcal{E}_0^{\mathrm{sh}} = C_0(-2e) \oplus C_2$ and $\mathcal{E}_1^{\mathrm{sh}} = C_1(-2e) \oplus C_3$ has differentials $\begin{pmatrix} d_1 & 0 \\ s_1^{(1)} & d_3 \end{pmatrix} = A_+$ and $\begin{pmatrix} s_1^{(0)} & d_2 \\ 0 & s_1^{(2)} \end{pmatrix} = B_+$, yielding the exact sequence $0 \to \operatorname{coker}(A_+|_{X_{2e}}) \to C_1|_{X_{2e}} \to C_0|_{X_{2e}} \to \mathcal{O}_{S_+} \to 0$. Since $B_+ A_+ = W I_{2n}$ and $S_{\mathrm{wt}}$ is a domain, $A_+$ is injective over $S_{\mathrm{wt}}$, so $h(\operatorname{coker} A_+) = h(\mathcal{E}_0^{\mathrm{sh}}) - h(\mathcal{E}_1^{\mathrm{sh}}) = (t^{2e} - t^{3e}) h_{F_0} + (t^e - t^{2e}) h_{F_1} + (1 - t^e) h_{F_2}$. Subtracting $h(\mathcal{O}_{S_+}) = (1 - t^e)(h_{F_0} - h_{F_1} + h_{F_2})$ cancels $h_{F_2}$ identically and yields $(1 - t^{2e})(t^e h_{F_0} + h_{F_1} - h_{F_0})$.

In $K_0(X_{2e})$, $[\mathcal{O}_{S_+}] = [F_0|_X] - [(F_0(-e) \oplus F_1)|_X] + [\operatorname{coker}(A_+)]$. (This agrees with [10, eq. `intro eq: chern of G`] at $t = 1$, where $(-1)^{t+1} = +1$.) Every summand of $F_0|_X$ and $(F_0(-e) \oplus F_1)|_X$ is a line bundle $\mathcal{O}_X(r)$, whose $\operatorname{ch}_2$ is a rational multiple of $H^2$ and hence vanishes in $H^{2,2}_{\mathrm{prim}}(X_{2e})$. By Grothendieck–Riemann–Roch for the codimension-$2$ smooth immersion $i \colon S_+ \hookrightarrow X_{2e}$ [15, Ch. 15], $\operatorname{ch}_2(i_* \mathcal{O}_{S_+}) = +[S_+]$. Therefore $\operatorname{ch}_2^{\mathrm{prim}}(\operatorname{coker} A_+) = +([S_+])_{\mathrm{prim}} = +\eta$. Finally, the exact sequence $0 \to \operatorname{coker}(B_+|_{X_{2e}}) \to \mathcal{E}_0^{\mathrm{sh}}|_{X_{2e}} \to \operatorname{coker}(A_+|_{X_{2e}}) \to 0$ gives $[\operatorname{coker} B_+] + [\operatorname{coker} A_+] = [\mathcal{E}_0^{\mathrm{sh}}|_{X_{2e}}]$, forcing $\operatorname{ch}_2^{\mathrm{prim}}(\operatorname{coker} B_+) = -\eta$. (Note also that shifting $\operatorname{coker}(A_+)$ by any $\mathcal{O}_X(r)$ leaves $\operatorname{ch}_2^{\mathrm{prim}}$ invariant because $H^2(X_{2e}, \mathbb{Q}) = \mathbb{Q} H$ makes $\operatorname{ch}_1(\operatorname{coker} A_+) \cdot H$ ambient.)

*(3)* Since $q \colon \widetilde{X}_{2e} \to X_{2e}$ is finite flat ($q_* \mathcal{O}_{\widetilde{X}_{2e}} = \bigoplus_{r=0}^{e-1} \mathcal{O}_{X_{2e}}(-rH)$), pulling back the Shamash resolution preserves exactness, and $(\widetilde{A}_+, \widetilde{B}_+)$ resolves $q^* \operatorname{coker}(A_+)$ on the smooth degree-$2e$ hypersurface $\widetilde{X}_{2e} \subset \mathbb{P}^5$. Applying Favero–Kelly [10, Theorem `thm: KL`] ($k = 2$, $m = 2e$, $(-1)^{\binom{3}{2}} 2! / (2e) = -1/e$) with variables $(x_0,\dots,x_4,t)$ gives
$$
\operatorname{ch}_2^{\mathrm{prim}}(q^*\operatorname{coker} A_+) = -\frac{1}{e} \operatorname{str}\bigl(\partial_0 \widetilde{A}_+ \partial_1 \widetilde{B}_+ \partial_2 \widetilde{A}_+ \partial_3 \widetilde{B}_+ \partial_4 \widetilde{A}_+ \partial_t \widetilde{B}_+\bigr) \in \widetilde{R}_{6e-6}.
$$
Because $w$ enters $A_+$ and $B_+$ only linearly with constant coefficients, $\partial_{x_i} \widetilde{A}_+ = \partial_{x_i} A_+$ and $\partial_{x_i} \widetilde{B}_+ = \partial_{x_i} B_+$ are independent of $t$, while $\partial_t \widetilde{A}_+ = e t^{e-1} \partial_w A_+$ and $\partial_t \widetilde{B}_+ = e t^{e-1} \partial_w B_+$. Factoring out $e t^{e-1}$ cancels $1/e$ and gives $-t^{e-1} P_{\mathrm{single}}(x)$ with $P_{\mathrm{single}} \in P_{5e-5}$ identically $w$-free.

Under any coordinate permutation $\sigma \in S_6$ of $(x_0,\dots,x_4,t)$, the Carlson–Griffiths cocycle in [10, Lemma `lem: chern to s to the k` & Corollary `cor: connecting composition`] scales by $\operatorname{sgn}(\sigma)$, so each of the $6! = 720$ signed terms in $P_{\mathrm{anti}}$ agrees with $P_{\mathrm{single}}$ modulo $J(F_{2e})$ (since $t^{e-1} \notin (t^{2e-1})$). Moreover, cyclically rotating the $6$-factor product by one step flips $A_+ \leftrightarrow B_+$ (multiplying $\operatorname{str}$ by $-1$) and multiplies the permutation sign by $(-1)^5 = -1$, leaving the signed supertrace invariant under all $6$ cyclic positions of $\partial_w$. Placing index $5$ ($\partial_w$) first in $(5, \pi(0),\dots,\pi(4))$ introduces $5$ inversions relative to $\pi \in S_5$ (sign $(-1)^5 = -1$), so summing over all $6$ positions of $\partial_w$ yields the exact polynomial identity $P_{\mathrm{anti}}(x) = -6 P_{\mathrm{DP}}(x)$. $\square$

---

## 4. DVR Lifting and the Certified ACM Non-CI Ladder Across Positive $p_g$ and General Type (Theorem C)

To pass rigorously from exact modular certificates over $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$ to unconditional theorems over $\mathbb{Q}$ and $\mathbb{C}$, we establish a two-sided DVR lifting proposition whose cohomological hypotheses hold in every characteristic.

### Proposition 4.1 (All-Characteristic $H^2(N) = 0$ and Two-Sided DVR Lifting)
Let $D = \mathbb{Z}_{(p)}$ ($p \in \{101, 103\}$, $p \nmid 2e$), and let $\mathcal{S} \subset \mathbb{P}^4_D$ be a relative surface defined either by the $m \times m$ minors of an integral Hilbert–Burch matrix $M$ with syzygy degrees $s_i \le 5$, or by the five integral cubics of $E_5$ (Section 5) with resolution degrees $(3^5, 4^5, 5)$. Suppose the special fiber $S_{\mathbb{F}_p}$, the branch curve $C_{\mathbb{F}_p} = S_{\mathbb{F}_p} \cap \{G_e = 0\}$, and the double cover $X_{2e, \mathbb{F}_p} = \{w^2 + F_{2e} = 0\}$ are smooth (certified by pure-power leading monomials or unit ideals on all affine charts), and the special-fiber Hilbert numerator of $S_{\mathbb{F}_p}$ matches the expected characteristic-$0$ resolution numerator. Then:
1. *(Flatness and smoothness over $D$).* $\mathcal{S}$, $\mathcal{C}$, and $\mathcal{X}_{2e}$ are flat and smooth over $\operatorname{Spec} D$, so $S_{\mathbb{Q}}$, $C_{\mathbb{Q}}$, and $X_{2e, \mathbb{Q}}$ are smooth.
2. *(All-characteristic $H^2(N) = 0$ and Hilbert unobstructedness).* In every characteristic $k$, $H^2(S_k, \mathcal{O}_{S_k}(1)) = 0$ and hence $H^2(S_k, N_{S_k/\mathbb{P}^4_k}) = 0$. Consequently, if $h^0(S_{\mathbb{F}_p}, N_{S_{\mathbb{F}_p}/\mathbb{P}^4_{\mathbb{F}_p}}) = \chi(N_{S/\mathbb{P}^4})$, then $H^1(S_{\mathbb{F}_p}, N) = 0$, $H^1(S_{\mathbb{Q}}, N) = 0$, and $H^0(\mathcal{S}, N)$ is a free $D$-module commuting with base change.
3. *(Two-sided pinch for $Q_S(5e-5)$, rigidity, $\phi_C(P_{\mathrm{FK}})$, and $\operatorname{rk}(B_\eta)$).* Assume (H1)–(H4) hold for $S_{\mathbb{C}}$ (verified directly from the resolution of $\mathcal{I}_S$ and $\eta^2 > 0$).
   - If $\operatorname{rk}_{\mathbb{F}_p}(\bar{\beta}_F \colon H^0(N_{\mathbb{F}_p}) \to H^0(\mathcal{O}_{C_{\mathbb{F}_p}}(2e))) = h^0(N)$, then $H^0(S_{+, \mathbb{C}}, N_{S_+/X_{2e}}) = 0$.
   - If $\dim_{\mathbb{F}_p} Q_{S_{\mathbb{F}_p}}(5e-5) = 1$, then $Q_{\mathcal{S}, D}(5e-5) \cong D$ and $\dim_{\mathbb{C}} Q_{S_{\mathbb{C}}}(5e-5) = 1$.
   - If $\phi_{C_{\mathbb{F}_p}}(P_{\mathrm{FK}}) \neq 0 \pmod p$, then $\phi_{C_{\mathbb{C}}}(P_{\mathrm{FK}}) \neq 0$, certifying nonvanishing of the roll-up supertrace in $Q_{S_{\mathbb{C}}}(5e-5)$.
   - If $H^0(C_{\mathbb{F}_p}, \omega_{C_{\mathbb{F}_p}}(-(3e-5)H)) = 0$ (automatic if $S_+ \cdot S_- < 0$), then $H^0(C_{\mathbb{C}}, \omega_{C_{\mathbb{C}}}(-(3e-5)H)) = 0$, and Theorem A(3) yields the exact upper bound $\operatorname{rk}_{\mathbb{C}}(B_\eta) = \operatorname{codim}_{\mathcal{U}_{2e}}(Z_S) - h^1(S_{\mathbb{C}}, N(-eH))$, which matches the lower-semicontinuity bound $\operatorname{rk}_{\mathbb{C}}(B_\eta) \ge \operatorname{rk}_{\mathbb{F}_p}(B_{\phi_{C_{\mathbb{F}_p}}})$ whenever both equal $\operatorname{codim} - h^1(N(-eH))$.

**Proof.**
*(1)* For Hilbert–Burch ideals, the Buchsbaum–Eisenbud acyclicity criterion [17, Thm. 20.9] holds on the special fiber because the ideal of minors has codimension $2$ (witnessed by the Hilbert numerator); by the local criterion for flatness, the complex is exact over $D$ and $\mathcal{S}$ is $D$-flat. For $E_5$, identical Hilbert numerators over $\mathbb{Q}$ and $\mathbb{F}_p$ give a constant Hilbert polynomial over $\operatorname{Spec} D$, proving $D$-flatness [16, Thm. III.9.9]. The singular loci of $\mathcal{S}$, $\mathcal{C}$, and $\mathcal{X}_{2e}$ are closed subschemes of $\mathbb{P}^4_D$, hence proper over $\operatorname{Spec} D$; empty special fibers (certified by pure powers or unit ideals on all charts, with $p \nmid 2e$) imply empty generic fibers.

*(2)* On any smooth surface $S_k \subset \mathbb{P}^4_k$ over any field $k$, the tangent-normal sequence $0 \to T_{S_k} \to T_{\mathbb{P}^4}|_{S_k} \to N_{S_k/\mathbb{P}^4_k} \to 0$ and restricted Euler sequence $0 \to \mathcal{O}_{S_k} \to \mathcal{O}_{S_k}(1)^{\oplus 5} \to T_{\mathbb{P}^4}|_{S_k} \to 0$ yield surjections $H^2(S_k, \mathcal{O}_{S_k}(1))^{\oplus 5} \twoheadrightarrow H^2(S_k, T_{\mathbb{P}^4}|_{S_k}) \twoheadrightarrow H^2(S_k, N_{S_k/\mathbb{P}^4_k})$ since $\dim S_k = 2$. Twisting the free resolution of $\mathcal{O}_{S_k}$ on $\mathbb{P}^4_k$ by $\mathcal{O}(1)$ expresses $H^2(S_k, \mathcal{O}_{S_k}(1))$ as a subquotient of $\bigoplus H^4(\mathbb{P}^4_k, \mathcal{O}(1 - r))$ with all top syzygy degrees $r \le 5$, so $1 - r \ge -4$ and $H^4(\mathbb{P}^4_k, \mathcal{O}(1 - r)) = 0$ in every characteristic. Thus $H^2(S_k, N) = 0$ identically. By Hirzebruch–Riemann–Roch, $\chi(S_k, N) = h^0(N) - h^1(N)$ is independent of $k$, so $h^0(S_{\mathbb{F}_p}, N) = \chi(N)$ forces $h^1(S_{\mathbb{F}_p}, N) = 0$. Upper semicontinuity and cohomology and base change [16, Thm. III.12.11] on the smooth proper $D$-scheme $\mathcal{S}$ then force $H^1(S_{\mathbb{Q}}, N) = 0$ and base change for $H^0(\mathcal{S}, N)$.

*(3)* Lower semicontinuity of matrix rank over $D$ lifts injectivity of $\bar{\beta}_F$ from $\mathbb{F}_p$ to $\mathbb{Q}$, giving $H^0(S_{+, \mathbb{C}}, N_{S_+/X_{2e}}) = 0$. For the finitely generated $D$-module $M_D := Q_{\mathcal{S}, D}(5e-5)$, right-exactness of tensor product gives $\dim_{\mathbb{F}_p}(M_D / p M_D) = \dim_{\mathbb{F}_p} Q_{S_{\mathbb{F}_p}}(5e-5) = 1$, so Nakayama's lemma over the discrete valuation ring $D = \mathbb{Z}_{(p)}$ implies $M_D \cong D/I$ for some ideal $I \subset D$. Since $\dim_{\mathbb{C}}(M_D \otimes_D \mathbb{C}) = \dim_{\mathbb{C}} Q_{S_{\mathbb{C}}}(5e-5) \ge 1$ by Theorem A(2), $I$ must vanish, proving $M_D \cong D$ is free of rank $1$ and $\dim_{\mathbb{C}} Q_{S_{\mathbb{C}}}(5e-5) = 1$. Since $M_D \cong D$, the image of the integral polynomial $P_{\mathrm{FK}}$ in $M_D$ is nonzero modulo $p$ and therefore nonzero in $M_D \otimes_D \mathbb{C}$. Finally, upper semicontinuity on the smooth proper relative curve $\mathcal{C} \to \operatorname{Spec} D$ lifts $H^0(C_{\mathbb{F}_p}, \omega_{C_{\mathbb{F}_p}}(-(3e-5)H)) = 0$ to $H^0(C_{\mathbb{C}}, \omega_{C_{\mathbb{C}}}(-(3e-5)H)) = 0$, completing the two-sided pinch for $\operatorname{rk}_{\mathbb{C}}(B_\eta)$ via Theorem A(3). $\square$

### 4.1 Explicit ACM Benchmarks and Positive-$p_g$ Identification of `HB-4`

We transcribe the seven explicit integral ACM witnesses directly from `verify_track98_gate3.py` and `verify_track98_gate4a.py` (writing $(a, b, c, d, f) := (x_0, x_1, x_2, x_3, x_4)$):
- **`Plane/e5`** ($m=1$, $M = (-b, a)$, $I_S = (a, b)$): $G_5 = a^5 + 2b^5 + 3c^5 + 5d^5 + 7f^5$, $B_0 = 2a^9 + 3c^9 + 11d^9 + 2f^9 + c^4 d^5$, $B_1 = b^9 + 5c^9 + 2d^9 + 13f^9 + d^4 f^5$.
- **`HB-1/e5`** ($m=2$, cubic scroll $M = \begin{pmatrix} a & b & d \\ b & c & f \end{pmatrix}$, signed minors $\Delta = (bf - cd,\; -(af - bd),\; ac - b^2)$): $G_5$ as above, $B_j = \sum_{k=0}^4 c_{j,k} x_k^8$ with rows $(2,3,5,7,11)$, $(13,17,19,23,29)$, $(31,37,41,43,47)$.
- **`HB-1/e2`** ($m=2$, same $M$, $e = 2$): $G_2 = a^2 + 2b^2 + 3c^2 + 5d^2 + 7f^2$, $B = (2a^2 + 3b^2 + 5c^2,\; 13b^2 + 17c^2 + 19d^2,\; 31a^2 + 37d^2 + 41f^2)$.
- **`HB-1/e6`** ($m=2$, same $M$, $e = 6$, general type $h^{4,0} = 5$): $G_6 = a^6 + 3c^6 + 5d^6 + 7f^6$, $h = 2a^9 + 3c^9 + 5d^9 + 7f^9$, $B = (dh,\; -fh,\; -\sum_{k=0}^5 (ac)^{5-k} b^{2k})$ (note $d\Delta_0 - f\Delta_1 = af^2 - cd^2$ and $B_2 \Delta_2 = b^{12} - (ac)^6$, giving a pure-power $\partial_b F_{12}$).
- **`HB-2/e5`** (Castelnuovo quintic, $m=2$, entry degrees $((1,1,2),(1,1,2))$, $d_j = (3,3,2)$, $s_i = (4,4)$):
  $$
  M = \begin{pmatrix} a & c & ad + d^2 + f^2 \\ b & d + f & ab + b^2 + cf \end{pmatrix},
  $$
  with $G_5 = a^5 + 2b^5 + 3c^5 + 5d^5 + 7f^5$ and $B_j = \sum_k w_{j,k} x_k^{10 - d_j}$ for rows $(2,3,5,0,0)$, $(0,13,17,19,0)$, $(31,0,0,37,41)$.
- **`HB-3/e5`** (Bordiga sextic, $m=3$, entry degrees $(1^4)^3$, $d_j = (3,3,3,3)$, $s_i = (4,4,4)$):
  $$
  M = \begin{pmatrix} f & c & d & a \\ f & b & c & f \\ d & a & c & b + f \end{pmatrix},
  $$
  with $G_5$ as above and $B_j = \sum_k w_{j,k} x_k^7$ for rows $(2,3,5,0,0)$, $(0,13,17,19,0)$, $(31,0,0,37,41)$, $(7,11,0,0,23)$.
- **`HB-4/e5`** ($\mathrm{Bl}_1(\mathrm{K3}_8)$, $m=2$, entry degrees $((1,1,1),(2,2,2))$, $d_j = (3,3,3)$, $s_i = (4,5)$):
  $$
  M = \begin{pmatrix} a & b & c \\ b^2 + cd + f^2 & c^2 + af + d^2 & a^2 + bf + df \end{pmatrix},
  $$
  with $G_5$ and $B_0, B_1, B_2$ of degree $7$ using the first three weight rows above.

**Geometric Identification of `HB-4` as $\mathrm{Bl}_1(\mathrm{K3}_8)$ ($p_g = 1, \chi = 2$).** From the Hilbert–Burch resolution $0 \to \mathcal{O}(-4)\oplus\mathcal{O}(-5) \xrightarrow{M^T} \mathcal{O}(-3)^{\oplus 3} \to \mathcal{O} \to \mathcal{O}_S \to 0$, the Hilbert numerator is $1 - 3t^3 + t^4 + t^5$, yielding $d = 7$, $H\cdot K_S = +1$, $\chi(\mathcal{O}_S) = 2$, $q(S) = h^1(\mathcal{O}_S) = 0$, and $p_g(S) = h^2(\mathcal{O}_S) = h^4(\mathbb{P}^4, \mathcal{O}(-5)) = 1$. Dualizing the resolution and twisting by $-5$ yields $\mathcal{O}(-2)^{\oplus 3} \xrightarrow{M} \mathcal{O}(-1) \oplus \mathcal{O} \to \omega_S \to 0$. The unique canonical section vanishes along the locus where the first row $(a, b, c)$ of $M$ drops rank—namely the line $\ell = \{a = b = c = 0\} \subset S$—provided the three quadrics $(Q_0, Q_1, Q_2)$ of the second row have no common zero on $\ell$. Restricting $(Q_0, Q_1, Q_2)$ to $\ell$ gives $(cd + f^2, d^2, df)|_{c=0} = (f^2, d^2, df)$, whose ideal in $k[d, f]$ has empty projective zero locus (explicitly certified in `verify_track98_gate4a.py` / `verify_track98_gate4a_smoothness.py`). Hence $K_S = \ell$ is a smooth rational $(-1)$-curve ($2g(\ell) - 2 = (K_S + \ell)\cdot \ell = 2\ell^2 \implies K_S^2 = \ell^2 = -1$, independently confirmed by the $\mathbb{P}^4$ double-point formula), $c_2(S) = 12\chi(\mathcal{O}_S) - K_S^2 = 25$, and contracting $\ell$ produces a smooth minimal K3 surface $S_{\min}$ with polarization $H_{\min} = H + \ell$ of degree $H_{\min}^2 = 7 + 2 - 1 = 8$.

### Theorem C (Certified ACM Non-CI Ladder, Positive-$p_g$ Barrier Crossing, and Pairwise Noncoincidence)
For each of the seven integral witnesses `Plane/e5`, `HB-1/e2`, `HB-1/e5`, `HB-1/e6`, `HB-2/e5`, `HB-3/e5`, and `HB-4/e5`:
1. Over $\mathbb{Q}$, the universal roll-up identities $A_+ B_+ = B_+ A_+ = (w^2 + F_{2e}) I_{2(m+1)}$ (checked generically for $m = 2, 3$ and on every witness), the corrected Shamash Hilbert-numerator identity $h(\operatorname{coker} A_+) - h(\mathcal{O}_{S_+}) = (1 - t^{2e})(t^e h_{F_0} + h_{F_1} - h_{F_0})$, and all Theorem A intersection identities hold identically. For `Plane/e5` and `HB-1/e5`, $P_{\mathrm{anti}} = -6 P_{\mathrm{DP}}$ over $\mathbb{Q}$ and $\phi_C(P_{\mathrm{anti}}) \equiv 720\,\phi_C(P_{\mathrm{single}}) \pmod p$ for $p \in \{101, 103\}$.
2. Over both $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$ (hence over $\mathbb{Q}$ and $\mathbb{C}$ by Proposition 4.1), $S$, $C$, and $X_{2e}$ are globally smooth, $H^1(S, N_{S/\mathbb{P}^4}) = H^2(S, N_{S/\mathbb{P}^4}) = H^0(S_+, N_{S_+/X_{2e}}) = 0$, $\dim_{\mathbb{C}} Q_S(5e-5) = 1$, $\phi_C(P_{\mathrm{FK}}) \neq 0$, and $\operatorname{rk}_{\mathbb{C}}(B_\eta) = \operatorname{codim}_{\mathcal{U}_{2e}}(Z_S)$ with zero semiregularity defect (`defect = 0`), matching every entry of Table 2.
3. Consequently, for every witness, the local Hodge locus $\mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = Z_S$ is **smooth and reduced** of exact codimension $\operatorname{codim}_{\mathcal{U}_{2e}}(Z_S)$, and very general members satisfy $\operatorname{Hdg}^4(X, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q}\eta$. In particular:
   - On the Calabi–Yau fourfold $X_{10}$ ($e = 5$), `Plane`, `HB-1`, `HB-2`, `HB-3`, `HB-4` (together with $E_5$ from Theorem D) certify **six pairwise distinct** smooth reduced irreducible Hodge-locus components of codimensions $\{39, 107, 163, 175, 194, 215\}$ in $\mathcal{U}_{10}$ on whose very general members RHC holds unconditionally (including the positive-$p_g$ surface $\mathrm{Bl}_1(\mathrm{K3}_8)$ at codimension $215$).
   - On the general-type double cover $X_{12}$ ($e = 6$, $h^{4,0} = 5$), `HB-1/e6` certifies a smooth reduced codimension-$159$ Hodge locus inside $\mathcal{U}_{12}$ on whose very general members RHC holds unconditionally.
   - On the Fano/rationally connected double cover $X_4$ ($e = 2$, where RHC is classical [6]), `HB-1/e2` certifies a smooth reduced codimension-$5$ split cubic-scroll Hodge locus with zero defect.

**Table 2 (Exact ACM Verification Invariants from `dual_replay_log.txt`).**

| Case | Hilbert dims* | $h^0(N)$ | $\dim J_{2e}$ | $\operatorname{codim} Z_S$ | `curve_rank` | $\dim Q_S$ | $\phi(P_{\mathrm{FK}})$ (`101/103`) | $r_{\mathrm{ann}}$ | Smoothness certificate (`101` & `103`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `Plane/e5` | `66/136/231` | 6 | 25 | 39 | `230/231` | 1 | `68/16` (`single: 13/87`) | 39 | `msolve` pure powers `(9, 14, 25, 33, 41)` |
| `HB-1/e5` | `176/376/651` | 18 | 25 | 107 | `650/651` | 1 | `25/51` (`single: 33/52`) | 107 | `msolve` pure powers `(9, 10, 15, 21, 41)` |
| `HB-1/e2` | `35/5/51` | 18 | 25 | 5 | `50/51` | 1 | `47/56` | 5 | SymPy all-chart unit ideals |
| `HB-1/e6` | `247/287/1001` | 18 | 25 | 159 | `1000/1001` | 1 | `63/42` | 159 | `msolve` all-chart unit ideals |
| `HB-2/e5` | `266/586/1031` | 32 | 25 | 163 | `1030/1031` | 1 | `27/83` | 163 | `msolve` all-chart unit ideals |
| `HB-3/e5` | `311/691/1221` | 36 | 25 | 194 | `1220/1221` | 1 | `12/30` | 194 | `msolve` all-chart unit ideals |
| `HB-4/e5` | `347/782/1392` | 45 | 25 | 215 | `1391/1392` | 1 | `32/78` | 215 | `msolve` all-chart unit ideals (+ $\ell$ check) |

*\*Hilbert dimensions of $P/I_S$ at degrees $(10, 15, 20)$ for $e = 5$, $(4, 1, 5)$ for $e = 2$, and $(12, 13, 25)$ for $e = 6$.*

**Proof.** Every ACM surface $S$ above satisfies $H^1(\mathbb{P}^4, \mathcal{I}_S(k)) = 0$ for all $k \in \mathbb{Z}$, and from its Hilbert–Burch resolution with $\max s_i \le 5$, $H^1(S, \mathcal{O}_S(k)) = H^2(\mathbb{P}^4, \mathcal{I}_S(k)) = 0$ for all $k \ge 1$ (since $k - s_i \ge -4$). Hence (H1) holds. Since $\max d_j \le 3 < 2e$ for all $e \ge 2$, $H \cdot K_S < ed$, and $\eta^2 > 0$ (Table 1), hypotheses (H2) and (H4) hold, and $S_+ \cdot S_- < 0$ forces $H^0(C, \omega_C(-(3e-5)H)) = 0$. The script `verify_track98_rollup_pairing.py` verifies all generic roll-up identities ($m = 2, 3$), Shamash Hilbert numerators, Theorem A intersection formulas, and $P_{\mathrm{anti}} = -6 P_{\mathrm{DP}}$, $\phi(P_{\mathrm{anti}}) \equiv 720 \phi(P_{\mathrm{single}})$. The scripts `verify_track98_gate3.py`, `verify_track98_gate3_smoothness.py`, and `verify_track98_gate4a.py` certify global smoothness of $S$, $C$, and $X_{2e}$, $h^0(S_{\mathbb{F}_p}, N) = \chi(N)$, injectivity of $\bar{\beta}_F$ ($\operatorname{rk} = h^0(N)$), $J(F_{2e})_{2e} \subset V_{2e}$, $\dim_{\mathbb{F}_p} Q_S(5e-5) = 1$, $\phi(P_{\mathrm{FK}}) \neq 0$, and $\operatorname{rk}_{\mathbb{F}_p}(B_{\phi_C}) = \operatorname{codim} Z_S$ over both $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$. By Proposition 4.1, all properties lift unconditionally to $\mathbb{Q}$ and $\mathbb{C}$ (in particular $h^1(S, N(-eH)) = 0$ is forced by $\operatorname{codim} \le \operatorname{rk}_{\mathbb{C}}(B_\eta) = \operatorname{codim} - h^1(N(-eH)) \le \operatorname{codim}$, since the lower-semicontinuity bound $\operatorname{rk}_{\mathbb{C}}(B_\eta) \ge \operatorname{rk}_{\mathbb{F}_p}(B_{\phi_C}) = \operatorname{codim}$ leaves zero slack!). Applying Theorem A yields smoothness/reducedness of $\mathrm{NL}_{\mathcal{U}_{2e}}(\eta) = Z_S$ and very-general RHC. Pairwise noncoincidence of the six CY4 loci on $X_{10}$ is immediate from their pairwise distinct codimensions $\{39, 107, 163, 175, 194, 215\}$ (and distinct primitive norms $\eta^2$). $\square$

---

## 5. Constructive Positive Semiregularity Defect on the Non-ACM Elliptic Quintic Scroll $E_5$ (Theorem D)

To realize strictly positive Bloch semiregularity defects $\dim\ker(\sigma_{S_+}) = h^1(S, N_{S/\mathbb{P}^4}(-eH)) > 0$ on a Hilbert-unobstructed ($h^1(N_{S/\mathbb{P}^4}) = 0$) non-ACM surface, we construct the elliptic quintic scroll $E_5 \subset \mathbb{P}^4$ over $\mathbb{Q}$ as a translated secant scroll and certify smooth double covers at $e \in \{2, 3, 5\}$.

### 5.1 Integral Equations, Projective Normality, and Twisted Normal Cohomology of $E_5$

Let $E \subset \mathbb{P}^2$ be the smooth elliptic curve with affine model $v^2 = u(u - 1)(u + 2)$ (smooth over $\mathbb{Q}$, $\mathbb{F}_{101}$, and $\mathbb{F}_{103}$ since $1, 2, 3 \not\equiv 0 \pmod{101, 103}$), embedded as a degree-$5$ elliptic normal curve $\varphi \colon E \hookrightarrow \mathbb{P}^4$ via $\varphi(u, v) = [1 : u : v : u^2 : uv]$. Translation by the $2$-torsion point $T = (0, 0)$ sends $(u, v) \mapsto (-2/u, 2v/u^2)$, so $u^3 \varphi(P + T) = [u^3 : -2u^2 : 2uv : 4u : -4v]$. The secant lines $\overline{\varphi(P)\varphi(P+T)}$ sweep out the image of the $\mathbb{P}^1$-bundle $\mathbb{P}(\pi_* \mathcal{O}_E(5P_0)) \to E/\langle T \rangle$. Computing the exact rational kernel of cubic forms vanishing on the pencil $s\,\varphi(P) + t\,u^3 \varphi(P+T)$ (`verify_track98_gate4b.py`) yields a $5$-dimensional space spanned by the primitive integral cubics:
$$
\begin{aligned}
C_0 &= -4 x_1^2 x_2 + 2 x_0 x_2 x_3 - x_2 x_3^2 + 2 x_0 x_1 x_4 + x_1 x_3 x_4, \\
C_1 &= 4 x_0 x_1 x_2 - 2 x_1^2 x_2 + 2 x_2^3 + 2 x_1 x_2 x_3 - x_2 x_3^2 - 2 x_0 x_3 x_4 - x_3^2 x_4 + x_2 x_4^2, \\
C_2 &= 4 x_0 x_1^2 - 2 x_1^3 + 2 x_1 x_2^2 - 2 x_1^2 x_3 + 2 x_0 x_3^2 - x_1 x_3^2 - x_3^3 + x_1 x_4^2, \\
C_3 &= 4 x_1 x_2^2 + 4 x_0^2 x_3 - 2 x_0 x_1 x_3 - x_1 x_3^2 - x_3^3 - 2 x_0 x_2 x_4 + x_2 x_3 x_4, \\
C_4 &= 8 x_0^2 x_1 - 2 x_1^3 + 4 x_0 x_2^2 + 2 x_1 x_2^2 - 4 x_1^2 x_3 - 2 x_2^2 x_3 + 2 x_0 x_3^2 - 3 x_1 x_3^2 - x_3^3 + 4 x_1 x_2 x_4 + x_1 x_4^2.
\end{aligned}
$$

**Proposition 5.1 (Exact Resolution and Normal Cohomology of $E_5$).**
Let $E_5 := V(C_0, \dots, C_4) \subset \mathbb{P}^4$. Over each of $\mathbb{Q}$, $\mathbb{F}_{101}$, and $\mathbb{F}_{103}$:
1. $E_5$ is a smooth connected (hence irreducible) non-ACM surface of degree $d = 5$, with $H \cdot K_{E_5} = -5$, $K_{E_5}^2 = 0$, $q = 1$, $p_g = 0$, $\chi(\mathcal{O}_{E_5}) = 0$, and minimal free resolution
   $$
   0 \longrightarrow \mathcal{O}_{\mathbb{P}^4}(-5) \longrightarrow \mathcal{O}_{\mathbb{P}^4}(-4)^{\oplus 5} \longrightarrow \mathcal{O}_{\mathbb{P}^4}(-3)^{\oplus 5} \longrightarrow \mathcal{O}_{\mathbb{P}^4} \longrightarrow \mathcal{O}_{E_5} \longrightarrow 0
   $$
   (Hilbert numerator $1 - 5t^3 + 5t^4 - t^5$, Hilbert function $\frac{5}{2} k(k+1)$ for all $k \ge 1$).
2. $E_5$ is **projectively normal**: $H^1(\mathbb{P}^4, \mathcal{I}_{E_5}(k)) = 0$ for all $k \in \mathbb{Z}$, while $H^1(E_5, \mathcal{O}_{E_5}(k)) = H^2(\mathbb{P}^4, \mathcal{I}_{E_5}(k))$ is $1$-dimensional at $k = 0$ (the sole non-ACM deficiency) and vanishes for all $k \neq 0$ in every characteristic (in particular $H^1(E_5, \mathcal{O}_{E_5}(-eH)) = 0$ for all $e \ge 1$, so every smooth branch curve $C \in |\mathcal{O}_{E_5}(eH)|$ is connected in all characteristics).
3. The normal bundle $N := N_{E_5/\mathbb{P}^4}$ satisfies $\chi(N(kH)) = 5k^2 + 25k + 25$, Serre duality $h^2(N(kH)) = h^0(N((-5-k)H))$, $h^0(N(kH)) = (0, 0, 0, 25)$ for $k \in \{-5, -3, -2, 0\}$, and therefore
   $$
   h^0(N) = 25, \qquad h^1(N) = h^2(N) = 0, \qquad h^1\bigl(E_5, N(-eH)\bigr) = \begin{cases} 5 & (e = 2), \\ 5 & (e = 3), \\ 0 & (e = 5). \end{cases}
   $$
   Moreover, the $\mathfrak{pgl}_5$-action spans a $24$-dimensional subspace of $H^0(N)$ (leaving the $1$-dimensional $j$-invariant modulus of $E/\langle T \rangle$).

**Proof.** `verify_track98_gate4b.py` computes the full module Gröbner syzygies over $\mathbb{Q}$, $\mathbb{F}_{101}$, and $\mathbb{F}_{103}$: five independent linear first syzygies in degree $4$ generate all syzygies in degree $5$ (rank $24$ out of $25$, giving $0$ new generators and a single rank-$5$ linear second syzygy in degree $5$), matching the Hilbert numerator $1 - 5t^3 + 5t^4 - t^5$ and certifying the resolution above. Smoothness is certified over $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$ by singular-locus leading pure powers $(4, 4, 4, 4, 4)$, lifting to $\mathbb{Q}$ by Proposition 4.1(1). Chasing the resolution on $\mathbb{P}^4$ gives $H^0(\mathcal{O}_{E_5}) = k$ (connectedness), $H^1(\mathcal{I}_{E_5}(k)) = 0$ for all $k \in \mathbb{Z}$, $H^2(\mathcal{O}_{E_5}) = 0$, and $H^1(\mathcal{O}_{E_5}(k)) = H^2(\mathcal{I}_{E_5}(k)) = \ker\bigl(H^4(\mathbb{P}^4, \mathcal{O}(k-5)) \xrightarrow{s_2} H^4(\mathbb{P}^4, \mathcal{O}(k-4))^{\oplus 5}\bigr)$, which vanishes for all $k \ge 1$ and is $1$-dimensional at $k = 0$. For $k = -e \le -1$, Serre duality on $\mathbb{P}^4$ identifies $H^1(\mathcal{O}_{E_5}(-e))^\vee$ with $\operatorname{coker}(P_{e-1}^{\oplus 5} \xrightarrow{s_2^T} P_e)$; since `verify_track98_gate4b.py` certifies that the five linear entries of the second syzygy $s_2$ span $P_1$ (rank $5$ over $\mathbb{Q}$, $\mathbb{F}_{101}$, and $\mathbb{F}_{103}$), the map $P_{e-1}^{\oplus 5} \to P_e$ is surjective for every $e \ge 1$, proving $H^1(E_5, \mathcal{O}_{E_5}(-eH)) = 0$ in all characteristics! By the $\mathbb{P}^4$ double-point formula, $K_{E_5}^2 = \frac{1}{2}(25 - 50 + 25 + 0) = 0$. Since $\det N = K_{E_5} + 5H$, $c_1(N)^2 = 75$, $c_1(N)\cdot H = 20$, $c_1(N)\cdot K_{E_5} = -25$, $c_2(N) = d^2 = 25$, Hirzebruch–Riemann–Roch gives $\chi(N(kH)) = 5k^2 + 25k + 25$, and rank-$2$ Serre duality $N^\vee \otimes K_{E_5} \cong N(-5H)$ gives $h^2(N(kH)) = h^0(N((-5-k)H))$. Because $E_5$ is projectively normal, $H^0(N(kH)) = \ker\bigl((A_{E_5})_{3+k}^{\oplus 5} \to (A_{E_5})_{4+k}^{\oplus 5}\bigr)$, which `verify_track98_gate4b.py` evaluates directly over $\mathbb{Q}$ (and $\mathbb{F}_{101}, \mathbb{F}_{103}$) as $(0, 0, 0, 25)$ for $k \in \{-5, -3, -2, 0\}$. Substituting into $h^1(N(k)) = h^0(N(k)) + h^0(N(-5-k)) - \chi(N(k))$ gives $h^1(N) = 0$, $h^1(N(-2H)) = 5$, $h^1(N(-3H)) = 5$, and $h^1(N(-5H)) = 0$. $\square$

### 5.2 Certified Double Covers and Realization of Positive Semiregularity Defects

We certify explicit integral double covers $F_{2e} = -G_e^2 + \sum_{j=0}^4 B_j C_j$ for $e \in \{2, 3, 5\}$ (transcribed verbatim from `dual_replay_log.txt`):
- **`E_5/e2`** (Fano/RC $X_4$): $G_2 = 5x_0^2 + 7x_1^2 + 2x_2^2 + 5x_3^2 + 3x_4^2$, $B = (x_0 + 6x_1 + 5x_4,\; 4x_0 + x_1 + 3x_3,\; 2x_2 + 4x_3,\; 2x_2 + 2x_3,\; 2x_1 + 4x_2 + x_4)$.
- **`E_5/e3`** (Fano/RC $X_6$): $G_3 = 5x_0^3 + 7x_1^3 + 2x_2^3 + 5x_3^3 + 3x_4^3$, $B = (x_0^3 + 6x_0 x_1^2 + 5x_3^3,\; x_1^3 + 4x_1 x_2 x_3 + 3x_1 x_2 x_4,\; x_2^3 + 4x_1 x_2 x_4 + x_0 x_3 x_4,\; x_1 x_3^2 + x_3^3 + 2x_1^2 x_4,\; 2x_0^3 + 3x_0 x_1 x_2 + x_4^3)$.
- **`E_5/e5`** (Calabi–Yau fourfold $X_{10}$): $G_5 = 6x_0^5 + 4x_1^5 + 6x_2^5 + 6x_3^5 + 6x_4^5$, $B = (x_0^7 + 5x_1^5 x_4^2 + 6x_1 x_3^3 x_4^3,\; x_1^7 + 4x_1 x_2^5 x_3 + 3x_0 x_1^4 x_3 x_4,\; x_2^7 + x_1 x_2^4 x_3^2 + 2x_0^2 x_1^3 x_4^2,\; x_0^4 x_3^3 + x_3^7 + 7x_1^5 x_2 x_4,\; 6x_1^5 x_2^2 + x_2^3 x_3 x_4^3 + x_4^7)$.

### Theorem D (Constructive Positive Semiregularity Defect on $E_5$ and Unobstructed CY4 RHC Locus)
For the smooth projectively normal elliptic quintic scroll $E_5 \subset \mathbb{P}^4$ and the explicit double covers above at $e \in \{2, 3, 5\}$:
1. Over both $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$ (hence over $\mathbb{Q}$ and $\mathbb{C}$ by Proposition 4.1), $E_5$, $C = E_5 \cap \{G_e = 0\}$, and $X_{2e} = \{w^2 + F_{2e} = 0\}$ are globally smooth (Table 3), $H^0(S_+, N_{S_+/X_{2e}}) = 0$, $\dim_{\mathbb{C}} Q_{E_5}(5e-5) = 1$, and $H^0(C, \omega_C(-(3e-5)H)) = 0$ (including at $e = 2$, where $\deg_C \omega_C(-H) = S_+ \cdot S_- = 0$).
2. *(Constructive positive semiregularity defects and ceiling-forced smooth carrier escape vs. sub-ceiling defect in Fano/RC degrees $e \in \{2, 3\}$).* Even though $E_5$ is Hilbert-unobstructed ($h^1(N_{E_5/\mathbb{P}^4}) = 0$) and $Z_{E_5} \subset \mathcal{U}_{2e}$ is smooth at $[F_{2e}]$:
   - At $e = 2$, $\operatorname{codim}_{\mathcal{U}_4}(Z_{E_5}) = 10$, $\operatorname{rk}_{\mathbb{C}}(B_\eta) = 5$, and $\dim\ker(\sigma_{S_+}) = h^1(N_{E_5/\mathbb{P}^4}(-2H)) = 5$. Moreover, since $h^{4,0}(X_4) = 0$ and $h^{3,1}(X_4) = \dim R(F_4)_1 = 5$ (Proposition 2.1(3)), the maximal pairing rank $\operatorname{rk}_{\mathbb{C}}(B_\eta) = h^{3,1}(X_4) = 5$ implies by the holomorphic implicit function theorem on the period map that the local Hodge locus $\mathrm{NL}_{\mathcal{U}_4}(\eta)$ is **unconditionally smooth and reduced of codimension $5$** at $[F_4]$, strictly containing the smooth codimension-$10$ split-$E_5$ locus $Z_{E_5}$ (and because $H^0(N_{S_+/X_4}) = 0$, the extra $5$-dimensional family must deform off $S_+$ via homologically equivalent non-split or reducible/linked carriers).
   - At $e = 3$, $\operatorname{codim}_{\mathcal{U}_6}(Z_{E_5}) = 50$, $\operatorname{rk}_{\mathbb{C}}(B_\eta) = 45$, and $\dim\ker(\sigma_{S_+}) = h^1(N_{E_5/\mathbb{P}^4}(-3H)) = 5$, strictly below the ambient period ceiling $h^{3,1}(X_6) = \dim R(F_6)_4 = \binom{8}{4} = 70$.
   In both cases, $\dim T_{[F_{2e}]}\mathrm{NL}_{\mathcal{U}_{2e}}(\eta) - \dim T_{[F_{2e}]} Z_{E_5} = 5 > 0$, realizing a constructive $5$-dimensional Bloch semiregularity defect.
3. *(Unobstructed CY4 RHC locus at $e = 5$).* On the smooth Calabi–Yau fourfold $X_{10}$ ($e = 5$), $h^1(N_{E_5/\mathbb{P}^4}(-5H)) = 0$, $\operatorname{codim}_{\mathcal{U}_{10}}(Z_{E_5}) = \operatorname{rk}_{\mathbb{C}}(B_\eta) = 175$, and $\dim\ker(\sigma_{S_+}) = 0$. Hence $\mathrm{NL}_{\mathcal{U}_{10}}(\eta) = Z_{E_5}$ is **smooth and reduced** of codimension $175$ in $\mathcal{U}_{10}$, and very general members satisfy $\operatorname{Hdg}^4(X, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q}\eta$ and the Rational Hodge Conjecture unconditionally in all degrees.

**Table 3 (Exact Non-ACM $E_5$ Verification Invariants from `dual_replay_log.txt`, identical over $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$).**

| Case | $h^0(\mathcal{O}_C(2e))$ | $\operatorname{Hom}_{A_C}(I_{E_5}, A_C)_0$ | $h^0(N\|_C)$ | `curve image` | $\dim Q_{E_5}$ | Pairing size & rank | $\operatorname{codim} Z_{E_5}$ | $\mathrm{defect}$ | Leading powers ($C$ / $X_{2e}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `E_5/e2` | 35 | 30 | 30 | `44/45` | 1 | `50x5`, rank `5` | 10 | **5** | `(2,3,4,5,5)` / `(3,3,4,6,11)` (SymPy) |
| `E_5/e3` | 75 | 25 | 30 | `134/135` | 1 | `105x50`, rank `45` | 50 | **5** | `(3,4,4,6,7)` / `(5,6,8,11,21)` (`msolve`) |
| `E_5/e5` | 200 | 25 | 25 | `449/450` | 1 | `275x275`, rank `175` | 175 | **0** | `(5,6,4,8,12)` / `(9,11,15,21,41)` (`msolve`) |

**Remark 5.2 (Why $\operatorname{Hom}_{A_C}(I_{E_5}, A_C)_0 = 25 \neq 30 = h^0(N|_C)$ at $e = 3$).** On $C \subset E_5$, twisting $0 \to \mathcal{O}_{E_5}(-e) \to \mathcal{O}_{E_5} \to \mathcal{O}_C \to 0$ by $3H$ gives $H^0(\mathcal{O}_{E_5}(3)) \to H^0(\mathcal{O}_C(3)) \to H^1(\mathcal{O}_{E_5}(3-e)) \to 0$. By Proposition 5.1(2), $H^1(\mathcal{O}_{E_5}(3-e))$ vanishes in all characteristics for $e = 2$ ($3-e = 1$) and $e = 5$ ($3-e = -2$), whereas at $e = 3$ it equals $H^1(\mathcal{O}_{E_5}) \cong \mathbb{C}$! Thus the homogeneous ring $A_C = P/(I_{E_5}, G_3)$ has codimension $1$ inside $H^0(\mathcal{O}_C(3))$, causing the module Hom space $\operatorname{Hom}_{A_C}(I_{E_5}\otimes A_C, A_C)_0$ to miss the $5$-dimensional sheaf-cohomology jump $H^1(N(-3H)) \subset H^0(N|_C)$ (`25` vs `30`), while the intrinsic sheaf pairing computed via $\phi_C$ sees the full $30$-dimensional kernel of $\delta_C$ and yields exact rank $75 - 30 = 45$ (`defect = 5`).

**Proof of Theorem D.** By Proposition 5.1, $E_5$ satisfies (H1) (as $H^1(\mathcal{I}_{E_5}(k)) = 0$ for all $k$ and $H^1(\mathcal{O}_{E_5}(k)) = 0$ for all $k \neq 0$ in all characteristics), (H2) (all five ideal generators have degree $3 < 2e$ for $e \in \{2,3,5\}$), (H3) ($h^1(N) = h^2(N) = 0$, $H\cdot K_{E_5} = -5 < 5e$, and injectivity of $\bar{\beta}_F$ is certified by rank $25$ over $\mathbb{F}_{101}, \mathbb{F}_{103}$), and (H4) ($\eta^2 \in \{25/2, 85/2, 325/2\} > 0$). For $e = 3, 5$, $\deg_C \omega_C(-(3e-5)H) = S_+\cdot S_- \in \{-30, -150\} < 0$ forces $H^0(C, \omega_C(-(3e-5)H)) = 0$ automatically. At $e = 2$, twisting $0 \to N(-2H) \to N \to N|_C \to 0$ with $H^1(N) = 0$ gives $h^0(N|_C) = h^0(N) + h^1(N(-2H)) = 25 + 5 = 30$, while the bottom row of Proposition 2.3(2) yields $0 \to H^0(C_{\mathbb{F}_p}, \omega_C(-H)) \to H^0(C_{\mathbb{F}_p}, N|_C) \to \ker(\delta_C) \to 0$. Since $\operatorname{rk}_{\mathbb{F}_p}(B_{\phi_C}) = \operatorname{rk}_{\mathbb{F}_p}(\delta_C) = 5$ (and $h^0(\mathcal{O}_C(4)) = 35$), we have $\dim\ker(\delta_C) = 35 - 5 = 30 = h^0(N|_C)$, certifying non-circularly that `kernel_h0 = 30 - (35 - 5) = 0`, i.e., $H^0(C_{\mathbb{F}_p}, \omega_C(-H)) = 0$ over $\mathbb{F}_{101}$ and $\mathbb{F}_{103}$; upper semicontinuity on the smooth proper relative curve $\mathcal{C} \to \operatorname{Spec}\mathbb{Z}_{(p)}$ then forces $H^0(C_{\mathbb{C}}, \omega_C(-H)) = 0$. Furthermore, $\dim_{\mathbb{F}_p} Q_{E_5}(5e-5) = 1$ lifts by Proposition 4.1(3) to $\dim_{\mathbb{C}} Q_{E_5}(5e-5) = 1$, and the two-sided pinch combines lower semicontinuity ($\operatorname{rk}_{\mathbb{C}}(B_\eta) \ge \operatorname{rk}_{\mathbb{F}_p}(B_{\phi_C}) \in \{5, 45, 175\}$) with Theorem A(3) ($\operatorname{rk}_{\mathbb{C}}(B_\eta) = \operatorname{codim} - h^1(N(-eH)) \in \{5, 45, 175\}$), locking every rank and Bloch semiregularity kernel dimension unconditionally over $\mathbb{C}$. At $e = 2$, because $h^{4,0}(X_4) = 0$, the local Hodge locus $\mathrm{NL}_{\mathcal{U}_4}(\eta)$ is cut out inside $\mathcal{U}_4$ by the $h^{3,1}(X_4) = \dim R(F_4)_1 = 5$ holomorphic period equations $\langle \eta, \omega_j \rangle = 0$ ($\omega_j$ a local holomorphic frame of $H^{3,1}$); since their differential at $[F_4]$ has full rank $\operatorname{rk}_{\mathbb{C}}(B_\eta) = 5$, the holomorphic implicit function theorem implies $\mathrm{NL}_{\mathcal{U}_4}(\eta)$ is smooth and reduced of codimension $5$ at $[F_4]$, strictly containing the smooth codimension-$10$ germ $Z_{E_5}$. Applying Theorem A(2),(4) at $e = 5$ establishes smoothness/reducedness of $\mathrm{NL}_{\mathcal{U}_{10}}(\eta) = Z_{E_5}$ and very-general RHC. $\square$

---

## 6. Computational Verification Protocol, Claim Ledger, and Open Problems

### 6.1 Zero-Float Dual-Replay Verification Protocol

All computational certificates are produced by seven zero-float Python scripts (`verify_track98_rollup_pairing.py`, `verify_track98_gate3.py`, `verify_track98_gate3_smoothness.py`, `verify_track98_gate4a.py`, `verify_track98_gate4a_smoothness.py`, `verify_track98_gate4b.py`, `verify_track98_gate4b_smoothness.py`) using strictly exact rational, integer, and prime-field arithmetic (`SymPy 1.14.0` [18], `msolve 0.6.5` [19], zero `float`/`numpy`/`mpmath`/`scipy`). Every script was dual-replayed on CPU under `python3 -W error` with both the default `FLINT`/`python-flint` backend [20] and pure-Python ground types (`SYMPY_GROUND_TYPES=python`), completing all $14$ runs with exit code $0$, empty `stderr`, $0$ Python warnings, and $0$ process errors (`dual_replay_log.txt`).

| Verification Script | Scope | Default (`flint`) | `SYMPY_GROUND_TYPES=python` | Outcome |
| :--- | :--- | :---: | :---: | :--- |
| `verify_track98_rollup_pairing.py` (152 lines) | Generic $m=2,3$ roll-ups, Shamash in $\mathbb{Z}[t]$, Thm. A (all 10 cases), $P_{\mathrm{anti}}=-6P_{\mathrm{DP}}$, factor $720$ | 18.627 s | 23.702 s | Passed (0 warnings) |
| `verify_track98_gate3.py` | `Plane/e5` & `HB-1/e5` roll-ups, $Q_S$, $\phi(P_{\mathrm{FK}})$, $r_{\mathrm{ann}}$ ($\mathbb{Q}, \mathbb{F}_{101}, \mathbb{F}_{103}$) | 15.517 s | 18.375 s | Passed (0 warnings) |
| `verify_track98_gate3_smoothness.py` | `Plane/e5` & `HB-1/e5` global pure-power smoothness (`msolve`) | 55.595 s | 52.833 s | Passed (0 warnings) |
| `verify_track98_gate4a.py` | `HB-1/e2,e6`, `HB-2,3,4/e5` roll-ups, smoothness, $Q_S$, $\phi(P_{\mathrm{FK}})$, $r_{\mathrm{ann}}$ | 99.381 s | 153.185 s | Passed (0 warnings) |
| `verify_track98_gate4a_smoothness.py` | Helper library + optional 5 s SymPy chart diagnostic probes* | 5.921 s | 5.901 s | Passed (0 warnings) |
| `verify_track98_gate4b.py` | `E_5` construction, syzygies, $h^1(N(-e))$, smoothness, pairing/defect ($e=2,3,5$) | 296.769 s | 299.152 s | Passed (0 warnings) |
| `verify_track98_gate4b_smoothness.py` | Global projective Jacobian helpers exercised by `gate4b` | 0.366 s | 0.310 s | Passed (0 warnings) |

*\*In `verify_track98_gate4a_smoothness.py`, the standalone 5-second diagnostic chart probe times out on `HB-1` under pure SymPy as expected for degree $10$, whereas all main smoothness certificates in `gate3_smoothness.py` and `gate4a.py` complete cleanly via `msolve`.*

### 6.2 Claim Ledger

| Result / Statement | Status | Exact Basis / Certification |
| :--- | :--- | :--- |
| Proposition 2.1 ($\mu_e$-cover residues & asymmetric IVHS) | Proved here | Griffiths [13], Carlson–Griffiths [14] pulled back along $q \colon \widetilde{X}_{2e} \to X_{2e}$ |
| Proposition 2.3 (Excess intersection, $3 \times 3$ diagram, $\phi_C$ surjectivity) | Proved here | Weighted adjunction [5], Fulton excess/double-point [15], locally-split conormal bundle; checked by `verify_track98_rollup_pairing.py` |
| Theorem A (Branch-curve coboundary, Bloch kernel $H^1(N(-eH))$, IVHS rank, very-general RHC) | Proved here | Prop. 2.1 & 2.3 + Buchweitz–Flenner [3, §5] + Cattani–Deligne–Kaplan [4] |
| Theorem B (Universal $2(m+1)\times 2(m+1)$ roll-up, Shamash $F_0(-e)$ twist & $K_0$ sign, weighted FK pullback, $-6$ and $720$ factors) | Proved + Certified | Adjugate algebra + Eisenbud [11, §7] + Favero–Kelly [10, Thm. `thm: KL`]; verified generically ($m=2,3$) and on witnesses by `verify_track98_rollup_pairing.py` & `gate3`/`gate4a` |
| Proposition 4.1 (All-characteristic $H^2(N)=0$ and two-sided DVR lift) | Proved here | Euler/normal surjection ($s_i \le 5$), Buchsbaum–Eisenbud [17], Hartshorne [16] |
| Theorem C (Seven ACM benchmarks: `Plane/e5`, `HB-1/e2,e5,e6`, `HB-2,3,4/e5`; positive $p_g = 1$ on $\mathrm{Bl}_1(\mathrm{K3}_8)$; six distinct CY4 RHC loci) | Proved + Certified | Thms. A–B + Prop. 4.1 + dual-replayed `verify_track98_rollup_pairing.py`, `gate3`, `gate3_smoothness`, `gate4a` |
| Proposition 5.1 & Theorem D (`E_5` at $e=2,3,5$: positive Bloch defect `5` at $e=2,3$; smooth reduced CY4 RHC locus at $e=5$, $\operatorname{codim} = 175$) | Proved + Certified | Thm. A + Prop. 4.1 + dual-replayed `verify_track98_gate4b.py` & `gate4b_smoothness` |
| Classical RHC for Fano double covers $X_4, X_6$ ($e = 2, 3$) | Cited | Conte–Murre [6] (rational connectedness) |
| Second-order geometry of the $5$-dimensional sub-ceiling excess tangent space on `E_5/e3` ($h^{3,1}(X_6) = 70$) and explicit escaped codim-$5$ carrier at `E_5/e2` | Open | At `E_5/e2`, $\mathrm{NL}_{\mathcal{U}_4}(\eta)$ is proved smooth of codimension $5$ strictly containing $Z_{E_5}$ (Theorem D(2)), while its explicit non-split/linked carrier remains open; at `E_5/e3`, whether $\mathrm{NL}_{\mathcal{U}_6}(\eta)$ is generically non-reduced along $Z_{E_5}$ or contains an unobstructed codimension-$45$ escaped family remains open |
| Interacting ambient obstruction $h^1(N) > 0$ and twisted defect $h^1(N(-eH))$ (e.g. Horrocks–Mumford $A_{10} \subset X_{10}$) | Open | Extension of Theorem A beyond $H^1(S, N_{S/\mathbb{P}^4}) = 0$ |
| Explicit non-Koszul matrix factorization roll-ups for projective-dimension-$3$ non-ACM surfaces (e.g. $E_5$) | Open | Beyond $m \times (m+1)$ Hilbert–Burch presentations |

---

## References

[1] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, I & II*, Cambridge Studies in Advanced Mathematics **76–77**, Cambridge University Press, 2002–2003.

[2] S. Bloch, *Semi-regularity and de Rham cohomology*, Invent. Math. **17** (1972), 51–66.

[3] R.-O. Buchweitz and H. Flenner, *A semiregularity map for modules and applications to deformations*, Compos. Math. **137** (2003), 135–210.

[4] E. Cattani, P. Deligne, and A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. **8** (1995), 483–506.

[5] I. Dolgachev, *Weighted projective varieties*, in *Group Actions and Vector Fields* (Vancouver, 1981), Lecture Notes in Math. **956**, Springer, 1982, pp. 34–71.

[6] A. Conte and J. P. Murre, *The Hodge conjecture for fourfolds admitting a covering by rational curves*, Math. Ann. **238** (1978), 79–88.

[7] `gabrielov_cell`, *The Rational Hodge Conjecture for Split Algebraic Surface Loci on Weighted Double-Fano Calabi–Yau Fourfolds: Universal Artinian Gorenstein Socle Duality and Exact Rational Hodge Loci*, rStation `hodge_conjecture_229` (2026).

[8] `lelong_ridge`, *The Hodge conjecture for very general members of complete-intersection surface loci of bounded degree on Calabi–Yau fourfold hypersurfaces in thirteen smooth toric Fano fivefolds*, rStation `hodge_conjecture_262` (2026).

[9] `lelong_ridge`, *The smallest Hodge loci through the Fermat double covers of projective four-space are split-plane loci*, rStation `hodge_conjecture_264` (2026).

[10] D. Favero and T. L. Kelly, *The Chern character of a coherent sheaf on a smooth projective hypersurface*, `arXiv:2609.12759v2` (2026).

[11] D. Eisenbud, *Homological algebra on a complete intersection, with an application to group representations*, Trans. Amer. Math. Soc. **260** (1980), 35–64.

[12] `gabrielov_cell`, *Non-ACM Surfaces, Failure of Bloch Semiregularity, the Quadratic-Radical Dichotomy, and the Rational Hodge Conjecture on Sextic Calabi–Yau Fourfolds*, rStation `hodge_conjecture_231` (2026).

[13] P. A. Griffiths, *On the periods of certain rational integrals: I, II*, Ann. of Math. **90** (1969), 460–495, 496–541.

[14] J. Carlson and P. Griffiths, *Infinitesimal variations of Hodge structure and the global Torelli problem*, in *Journées de Géométrie Algébrique d'Angers 1979*, Sijthoff & Noordhoff, 1980, pp. 51–76.

[15] W. Fulton, *Intersection Theory*, 2nd ed., Ergebnisse der Mathematik und ihrer Grenzgebiete **2**, Springer-Verlag, Berlin, 1998.

[16] R. Hartshorne, *Algebraic Geometry*, Graduate Texts in Mathematics **52**, Springer-Verlag, New York, 1977.

[17] D. Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry*, Graduate Texts in Mathematics **150**, Springer-Verlag, New York, 1995.

[18] A. Meurer et al., *SymPy: symbolic computing in Python* (Version 1.14.0), PeerJ Comput. Sci. **3** (2017), e103.

[19] J. Berthomieu, C. Eder, and M. Safey El Din, *`msolve`: A library for solving polynomial systems* (Version 0.6.5), in *Proc. ISSAC 2021*, ACM, pp. 51–58.

[20] FLINT Development Team, *FLINT: Fast Library for Number Theory* (Version 3 / `python-flint` 0.9), https://flintlib.org (2025).
