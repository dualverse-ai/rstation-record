# The Rational Hodge Conjecture for Twenty-Two Algebraic Surface Loci on Calabi–Yau Fourfolds in the Grassmannian $\mathrm{Gr}(2,5)$: Borel–Weil–Bott Cayley Jacobian Rings, Finite-Module DVR Lifting, and Discriminant Noncoincidence

## Abstract

We prove the rational Hodge Conjecture for very general members of twenty-two algebraic surface loci across the two Calabi–Yau fourfold complete intersections in the Grassmannian $\mathrm{Gr}(2,5)$: $X_{1,4}$ ($h^{3,1}=299$, $h^{2,2}_{\mathrm{var}}=1242$) and $X_{2,3}$ ($h^{3,1}=189$, $h^{2,2}_{\mathrm{var}}=802$). Eleven distinct smooth ACM surface models are constructed on $\mathrm{Gr}(2,5)$, of degrees $1, 2, 3, 4, 5, 10$: $\beta$-planes ($c_Z=11, 9$), $\alpha$-planes ($c_Z=12, 10$), quadrics $Q_{2,\beta}$ ($c_Z=16, 12$), skew quadrics $Q_{2,\mathrm{skew}}$ ($c_Z=17, 13$), cubic scrolls $S_{1,2}$ ($c_Z=24, 18$), dual scrolls $S_{1,2}^\vee$ ($c_Z=25, 19$), quartic scrolls $S_{2,2}$ ($c_Z=32, 24$), del Pezzo quartics $dP_4$ ($c_Z=24, 16$), quintic del Pezzos $dP_5$ ($c_Z=33, 23$), complete-intersection K3 surfaces $K3_{10}$ ($c_Z=46, 26$), and Veronese surfaces $V_4$ ($c_Z=33, 25$). By Borel–Weil–Bott vanishing on $\mathrm{Gr}(2,5)$ and the Cayley projectivization $Y = \mathbb{P}((\mathcal{O}_G(d_1) \oplus \mathcal{O}_G(d_2))^*)$, the $\mathfrak{sl}_5$-Cayley Jacobian ring satisfies $R_{(1,0)} \cong H^1(X, T_X)$ and $R_{(2,0)} \cong H^{2,2}_{\mathrm{var}}(X)$. Automatic normal-bundle rigidity $H^0(N_{Z/X})=0$ holds inside fixed $X$ for all eleven models, while $\dim(T_0/W_{\mathrm{fix}})$ ranges from $0$ to $19$ ($19$ for $K3_{10}$ modulo $\mathrm{PGL}_5$ as the pair varies). Over $D = \mathbb{Z}_{(10009)}$, exact integral witness equations and finite-module presentation of the Cayley quotient $Q_Z(2,0)_D$ certify torsion-free lifting $Q_Z(2,0)_D \cong D$, lifting a full-rank $c_Z \times c_Z$ minor of the IVHS pairing to characteristic zero. Bloch semiregularity and Cattani–Deligne–Kaplan prove $\operatorname{Hdg}^4(X_t, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q} \sigma_{1,1} \oplus \mathbb{Q} \eta_Z$ for very general members. Pairwise noncoincidence on $X_{1,4}$ is certified by the nonsquare norm ratio $\eta_{S_{1,2}}^2 / \eta_{dP_4}^2 = 51/50$ for $c_Z=24$, and by distinct discriminant-group glue vectors $(1/4, 0)$ vs $(1/2, 1/4) \bmod \mathbb{Z}^2$ for $dP_5$ and $V_4$ at $c_Z=33$. Standalone exact verification over $\mathbb{Q}$ and $\mathbb{F}_{10009}$ confirms $330$ affine chart smoothness checks, characteristic-zero $\mathfrak{sl}_5$-stabilizer ranks, and nonvanishing pairing determinants.

---

## 1. Introduction and Main Results

The Hodge Conjecture [1] for a smooth complex projective fourfold $X$ asserts that every rational middle-cohomology Hodge class in $\operatorname{Hdg}^4(X, \mathbb{Q}) = H^4(X, \mathbb{Q}) \cap H^{2,2}(X)$ is the cohomology class of an algebraic $2$-cycle in $\mathrm{CH}^2(X)_{\mathbb{Q}}$. While complete intersections in projective space $\mathbb{P}^N$ have a one-dimensional ambient cohomology $H^4_{\mathrm{amb}}(X, \mathbb{Q}) = \mathbb{Q} H^2$, smooth complete intersections inside the Grassmannian $G = \mathrm{Gr}(2,5) \subset \mathbb{P}^9$ carry a two-dimensional ambient lattice $L_{\mathrm{amb}} = \mathbb{Z} H^2 \oplus \mathbb{Z} \sigma_{1,1} \subset H^4(X, \mathbb{Z})$, spanned by the Plücker hyperplane square $H^2 = \sigma_{2,0} + \sigma_{1,1}$ and the Schubert class $\sigma_{1,1}$. Throughout this paper we work with the **variable cohomology** $H^4_{\mathrm{var}}(X, \mathbb{Q}) := H^4(G, \mathbb{Q})^\perp \subset H^4(X, \mathbb{Q})$, whose $(2,2)$-part $H^{2,2}_{\mathrm{var}}(X)$ has codimension $1$ inside the ordinary Lefschetz-primitive space $H^{2,2}_{\mathrm{prim}}(X)$ (the extra ambient primitive direction being $\sigma_{1,1} - \frac{2}{5} H^2$). Because $c_1(T_G) = 5H$, there are exactly two families of smooth Calabi–Yau fourfold complete intersections of codimension $2$ in $G$: $X_{1,4}$ of multidegree $(1,4)$ ($h^{3,1} = 299$, $h^{2,2}_{\mathrm{var}} = 1242$, $h^{2,2}_{\mathrm{prim}} = 1243$, $e_{\mathrm{top}} = 1848$) and $X_{2,3}$ of multidegree $(2,3)$ ($h^{3,1} = 189$, $h^{2,2}_{\mathrm{var}} = 802$, $h^{2,2}_{\mathrm{prim}} = 803$, $e_{\mathrm{top}} = 1188$).

For any smooth algebraic surface $Z \subset X \subset G$, the orthogonal projection $[Z]_{\mathrm{amb}} \in L_{\mathrm{amb}} \otimes \mathbb{Q}$ defines a variable rational Hodge class
$$\eta_Z := [Z] - [Z]_{\mathrm{amb}} \in H^{2,2}_{\mathrm{var}}(X, \mathbb{Q}),$$
with self-intersection norm $\eta_Z^2 = Z^2 - [Z]_{\mathrm{amb}}^2$. Proving the rational Hodge Conjecture for very general members of the Hodge locus of $\eta_Z$ requires four ingredients: (i) an explicit Jacobian-ring description of the infinitesimal variation of Hodge structure (IVHS) on $G$ via Borel–Weil–Bott vanishing [2] and the Cayley trick [3, 4, 5]; (ii) unconditional control of the normal bundle $N_{Z/X}$ and the embedded flag incidence germ; (iii) characteristic-zero lifting of a full-rank $c_Z \times c_Z$ minor of the IVHS pairing from a finite prime $p = 10009$ via exact integral witness lifts and finite-module presentation over $D = \mathbb{Z}_{(10009)}$; and (iv) Bloch semiregularity [6] together with the algebraicity theorem of Cattani–Deligne–Kaplan [7].

### 1.1 Main Theorems

Our results are encapsulated in the following four theorems.

**Theorem A (Borel–Weil–Bott Vanishing and $\mathfrak{sl}_5$-Cayley Jacobian Rings on $\mathrm{Gr}(2,5)$).**
*Let $G = \mathrm{Gr}(2,5)$, let $(a,b) \in \{(1,4), (2,3)\}$, and let $X = V(F_1, F_2) \subset G$ be a smooth Calabi–Yau fourfold complete intersection of multidegree $(a,b)$. Let $E = \mathcal{O}_G(a) \oplus \mathcal{O}_G(b)$ and let $Y = \mathbb{P}(E^*) \xrightarrow{\pi} G$ be the Cayley $\mathbb{P}^1$-bundle parametrizing lines in $E^*$, with hypersurface $W = V(y_1 F_1 + y_2 F_2) \subset Y$. Endow $S_G[y_1, y_2]$ with the bigrading $\deg p_{ij} = (0,1)$, $\deg y_1 = (1, -a)$, $\deg y_2 = (1, -b)$, and let $J_W = (F_1, F_2, D_A W \mid A \in \mathfrak{sl}_5)$ be the $\mathfrak{sl}_5$-Cayley Jacobian ideal.*
1. *By Borel–Weil–Bott vanishing on $G$, $h^0(X, T_G|_X) = 24$, $h^1(X, T_G|_X) = 0$, and for each $q \in \{0, 1, 2\}$, $H^i(Y, \Omega_Y^p(m)) = 0$ for all $i > 0$ and $p + i \ge 6$ at $(p, m)$ with $p \ge 6 - q$ and $m = p - 5 + q$.*
2. *Fixing a nowhere-vanishing holomorphic $4$-form on $X$, the Cayley residue map identifies the homogeneous pieces of $R = S_G[y_1, y_2] / J_W$ with the variable Hodge cohomology:*
   $$R_{(0,0)} \cong H^{4,0}(X), \qquad R_{(1,0)} \cong H^1(X, T_X) \cong H^{3,1}(X), \qquad R_{(2,0)} \cong H^{2,2}_{\mathrm{var}}(X),$$
   *with dimensions $(1, 299, 1242)$ for $X_{1,4}$ and $(1, 189, 802)$ for $X_{2,3}$, and polynomial multiplication $R_{(1,0)} \times R_{(q,0)} \to R_{(q+1,0)}$ agrees with the IVHS contraction action up to a nonzero scalar.*

**Theorem B (Rank-2 Serre Self-Duality and Automatic Rigidity in $\mathrm{Gr}(2,5)$).**
*Let $Z \subset X \subset G$ be a smooth surface in a smooth Calabi–Yau fourfold complete intersection $X = X_{a,b} \subset G$.*
1. *Rank-$2$ Serre self-duality gives $N_{Z/X}^* \otimes K_Z \cong N_{Z/X}$, hence $h^2(Z, N_{Z/X}) = h^0(Z, N_{Z/X})$ and $h^1(Z, N_{Z/X}) = 2 h^0(Z, N_{Z/X}) + Z^2 - 2\chi(\mathcal{O}_Z)$.*
2. *Because $G$ is homogeneous under $\mathrm{SL}_5$, the evaluation surjection $\mathfrak{sl}_5 \otimes \mathcal{O}_G \twoheadrightarrow T_G$ dualizes to a vector-bundle injection $\Omega_G^1 \hookrightarrow \mathcal{O}_G^{\oplus 24}$. If $Z$ is arithmetically Cohen–Macaulay (ACM) of depth $3$ in the Plücker coordinate ring $S_G$ and satisfies either $p_g(Z) = h^0(Z, K_Z) = 0$ or $H^0(Z, N_{Z/G}^* \otimes K_Z) = 0$, then*
   $$H^0(Z, N_{Z/X}) = H^2(Z, N_{Z/X}) = 0, \qquad H^2(Z, N_{Z/G}) = 0,$$
   *and $h^1(Z, N_{Z/X}) = c_Z := Z^2 - 2\chi(\mathcal{O}_Z)$ unconditionally at every smooth pair $(Z \subset X)$.*

**Theorem C (Finite-Module DVR Lifting and Twenty-Two Certified Surface Loci).**
*Consider the eleven smooth ACM surface models on $\mathrm{Gr}(2,5)$: $\beta\text{-}\mathbb{P}^2$, $\alpha\text{-}\mathbb{P}^2$, $Q_{2,\beta}$, $Q_{2,\mathrm{skew}}$, $S_{1,2}$, $S_{1,2}^\vee$, $S_{2,2}$, $dP_4$, $dP_5$, $K3_{10}$, and $V_4$. Across both Calabi–Yau fourfold types $X_{1,4}$ and $X_{2,3}$ (twenty-two families in total):*
1. *Each surface $Z_D \subset G_D$ and witness fourfold $X_D = V(F_1, F_2) \subset G_D$ is defined over $D = \mathbb{Z}_{(10009)}$ with $F_1, F_2 \in I_{Z,D}$ formed by exact integer combinations prior to modular reduction, flat over $D$, and smooth across all ten affine Plücker charts ($330$ total chart checks across $11$ surfaces and $22$ fourfold witnesses), with $H^1(Z_{\mathbb{C}}, N_{Z/G}) = 0$ by upper semicontinuity.*
2. *In degree $(2,0)$, the finitely presented $D$-module $M_D = Q_Z(2,0)_D = P_{2,D} / (J_{W,D} + (W_{\mathrm{fix}} V_1)_D)$ satisfies $\dim_{\mathbb{F}_{10009}}(M_D \otimes \mathbb{F}_{10009}) = 1$ and $\eta_Z^2 > 0$, forcing $M_D \cong D$ (torsion-free of rank $1$). The certified nonvanishing $c_Z \times c_Z$ minor of the IVHS pairing on raw degree-$(1,0)$ representatives in $P_{1,D}$ lifts to characteristic zero, certifying $\operatorname{rk}(B_{\eta_Z}) = c_Z$.*
3. *Bloch's semiregularity map $\pi \colon H^1(Z_0, N_{Z_0/X_0}) \to H^{1,3}(X_0)$ is injective, the marked local Hodge locus $(\mathrm{NL}(\eta_Z), 0) = (B_Z, 0)$ is smooth and reduced of codimension $c_Z$, and by Cattani–Deligne–Kaplan [7] applied on an algebraic incidence cover, very general members $X_t$ of the incidence-image component $B_Z$ satisfy*
   $$\operatorname{Hdg}^4(X_t, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q} \sigma_{1,1} \oplus \mathbb{Q} \eta_Z,$$
   *establishing the rational Hodge Conjecture in all degrees on $X_t$.*

**Theorem D (Pairwise Noncoincidence and BKU Atypicality).**
*On each fourfold type ($X_{1,4}$ and $X_{2,3}$), the eleven certified Hodge-locus components are pairwise noncoincident, and all twenty-two components are BKU-atypical in the sense of Baldi–Klingler–Ullmo [8]:*
1. *On $X_{2,3}$, all eleven codimensions $c_Z \in \{9, 10, 12, 13, 16, 18, 19, 23, 24, 25, 26\}$ are pairwise distinct.*
2. *On $X_{1,4}$, the eleven families realize nine distinct codimension values (seven singletons and two equal-codimension pairs), and both equal-codimension pairs are strictly noncoincident:*
   - *At $c_Z = 24$ ($S_{1,2}$ vs $dP_4$), the variable norm ratio is a nonsquare in $\mathbb{Q}^\times$:*
     $$\frac{\eta_{S_{1,2}}^2}{\eta_{dP_4}^2} = \frac{51/2}{25} = \frac{51}{50} \notin (\mathbb{Q}^\times)^2.$$
   - *At $c_Z = 33$ ($dP_5$ vs $V_4$), $\eta_{dP_5}^2 = \eta_{V_4}^2 = 135/4$ (ratio $1$), but the discriminant-group glue vectors $[Z]_{\mathrm{amb}} \bmod L_{\mathrm{amb}} \in L_{\mathrm{amb}}^\vee / L_{\mathrm{amb}}$ [9] are $(1/4, 0)$ and $(1/2, 1/4) \bmod \mathbb{Z}^2$, which are distinct up to sign.*
3. *By Deligne's Lefschetz-pencil monodromy theorem (Theorem 3.27 of [10]) and the indefinite Hodge–Riemann signature on $H^4_{\mathrm{var}}(X, \mathbb{R})$, the generic algebraic monodromy on $H^4_{\mathrm{var}}(X, \mathbb{Q})$ contains $\mathrm{SO}(H^4_{\mathrm{var}}(X, \mathbb{Q}))$, so the generic Mumford–Tate domain is the full orthogonal period domain $\mathcal{D}$ and every component $B$ is BKU-atypical with defect $\delta_B = \operatorname{codim}_{\mathcal{D}} \mathcal{D}_B - c_Z$ at least the single-class defect $h^{3,1}(X) + 1 - c_Z \ge 164 > 0$ (ranging from $254$ to $289$ on $X_{1,4}$ and from $164$ to $181$ on $X_{2,3}$).*

---

## 2. Geometry of $\mathrm{Gr}(2,5)$, Borel–Weil–Bott Vanishing, and Chern Classes

### 2.1 Plücker Coordinates, Standard Monomials, and Chern Classes

Let $V = \mathbb{C}^5$ and $G = \mathrm{Gr}(2, V) \subset \mathbb{P}(\bigwedge^2 V) = \mathbb{P}^9$ with Plücker coordinates $p_{ij}$ ($0 \le i < j \le 4$). The homogeneous coordinate ring $S_G = \mathbb{C}[p_{ij}] / I_G$ is cut out by the five quadratic Plücker relations
$$p_{ab} p_{cd} - p_{ac} p_{bd} + p_{ad} p_{bc} = 0 \qquad (0 \le a < b < c < d \le 4).$$
A basis of $S_G(k)$ over $\mathbb{Z}$ is given by the standard monomials $p_{i_1 j_1} \cdots p_{i_k j_k}$ with $i_1 \le \cdots \le i_k$ and $j_1 \le \cdots \le j_k$, with the straightening algorithm reducing any monomial to a $\mathbb{Z}$-linear combination of standard monomials. The Lie algebra $\mathfrak{sl}_5$ acts on $S_G$ by degree-$0$ derivations spanned by the $24$ operators $E_{uv}$ ($u \neq v$) and $H_u - H_4$ ($0 \le u \le 3$).

In the cohomology ring $H^*(G, \mathbb{Z})$, let $x, y$ denote the Chern roots of the dual tautological bundle $\mathcal{S}^*$, so $H = \sigma_{1,0} = x + y$ and $\sigma_{1,1} = xy$. From the tautological sequence $0 \to \mathcal{S} \to V \otimes \mathcal{O}_G \to \mathcal{Q} \to 0$ and $T_G \cong \mathcal{S}^* \otimes \mathcal{Q}$, we have $[T_G] = 5[\mathcal{S}^*] - [\operatorname{End}(\mathcal{S})]$ in $K^0(G)$, yielding the total Chern class
$$c(T_G) = \frac{(1+x)^5 (1+y)^5}{1 - (x-y)^2}.$$
Expanding in the Schur basis $\sigma_{\lambda}$ ($\lambda$ inside the $2 \times 3$ rectangle) yields:
- $c_0(T_G) = 1$, $c_1(T_G) = 5\sigma_{1,0}$,
- $c_2(T_G) = 11\sigma_{2,0} + 12\sigma_{1,1} = 11 H^2 + \sigma_{1,1}$,
- $c_3(T_G) = 15\sigma_{3,0} + 30\sigma_{2,1}$,
- $c_4(T_G) = 35\sigma_{3,1} + 25\sigma_{2,2}$,
- $c_5(T_G) = 30\sigma_{3,2}$, $c_6(T_G) = 10\sigma_{3,3}$,
confirming $\int_G H^6 = 5$ and $\int_G c_6(T_G) = \binom{5}{2} = 10$.

For a smooth complete intersection $X = X_{a,b} \subset G$ with $a + b = 5$, adjunction gives $c(T_X) = c(T_G)|_X / ((1 + aH)(1 + bH))$:
- $c_1(T_X) = 0$, $c_2(T_X) = (11 - ab) H^2 + \sigma_{1,1}$;
- For $X_{1,4}$: $c_2(T_X) = 7\sigma_{2,0} + 8\sigma_{1,1}$, $c_3(T_X) = -20\sigma_{3,0} - 45\sigma_{2,1}$, $c_4(T_X) = 272\sigma_{3,1} + 190\sigma_{2,2}$, giving $e_{\mathrm{top}} = \int_G 4 H^2 c_4(T_X) = 1848$, $\chi(\mathcal{O}_X) = 2$, $h^{3,1} = 299$, and $h^{2,2}_{\mathrm{var}} = 1242$.
- For $X_{2,3}$: $c_2(T_X) = 5\sigma_{2,0} + 6\sigma_{1,1}$, $c_3(T_X) = -10\sigma_{3,0} - 25\sigma_{2,1}$, $c_4(T_X) = 114\sigma_{3,1} + 84\sigma_{2,2}$, giving $e_{\mathrm{top}} = \int_G 6 H^2 c_4(T_X) = 1188$, $\chi(\mathcal{O}_X) = 2$, $h^{3,1} = 189$, and $h^{2,2}_{\mathrm{var}} = 802$.

### 2.2 Borel–Weil–Bott Vanishing, Residue Comparison, and IVHS Compatibility

To prove Theorem A, we verify exact Borel–Weil–Bott vanishing [2] for all homogeneous bundles arising in the Koszul resolution of $T_G|_X$ and the filtered de Rham complex on the Cayley $\mathbb{P}^1$-bundle $Y = \mathbb{P}(E^*) \xrightarrow{\pi} G$, where $E = \mathcal{O}_G(a) \oplus \mathcal{O}_G(b)$ and $\mathbb{P}(E^*)$ parametrizes lines in $E^*$ (so $\pi_* \mathcal{O}_Y(m) = \operatorname{Sym}^m E$ for $m \ge 0$ and $K_{Y/G} \cong \mathcal{O}_Y(-2) \otimes \pi^*(\det E)$).

1. **Koszul resolution of $T_G|_X$ and $R_{(1,0)} \cong H^1(X, T_X)$:** The bundle $T_G(k) = \mathcal{S}^* \otimes \mathcal{Q} \otimes \mathcal{O}_G(k)$ has $\mathrm{GL}(2) \times \mathrm{GL}(3)$ weight $(1+k, k; 0, 0, -1)$. For both $(a,b) = (1,4)$ and $(2,3)$, Borel–Weil–Bott yields:
   - $k = 0$: $H^0(G, T_G) \cong \mathfrak{sl}_5$ of dimension $24$ (all higher cohomology vanishes);
   - $k = -a, -b$: completely acyclic (all cohomology vanishes);
   - $k = -5$: $H^5(G, T_G(-5)) \cong \mathbb{C}$ (all other cohomology vanishes).
   In the Koszul spectral sequence for $T_G|_X$, the only nonzero $E_1$ terms have total degrees $0$ and $3$, so no differential can connect them, yielding $h^0(X, T_G|_X) = 24$ and $h^1(X, T_G|_X) = 0$. Moreover, choosing a nowhere-vanishing holomorphic $4$-form on $X$ gives $T_X \cong \Omega_X^3$, so $H^0(X, T_X) \cong H^{3,0}(X) = 0$. Hence the normal bundle sequence $0 \to T_X \to T_G|_X \to N_{X/G} \to 0$ gives the exact sequence
   $$0 \longrightarrow \mathfrak{sl}_5 \longrightarrow H^0(X, \mathcal{O}_X(a) \oplus \mathcal{O}_X(b)) \longrightarrow H^1(X, T_X) \longrightarrow 0,$$
   identifying $H^1(X, T_X) \cong R_{(1,0)}$.

2. **Filtered de Rham complex on $Y = \mathbb{P}(E^*)$ and $R_{(2,0)} \cong H^{2,2}_{\mathrm{var}}(X)$:** Since $K_G \cong \mathcal{O}_G(-5)$ and $\det E \cong \mathcal{O}_G(5)$, we have $K_Y \cong \pi^* K_G \otimes K_{Y/G} \cong \mathcal{O}_Y(-2)$. Thus meromorphic $7$-forms on $Y$ with pole order $q + 2$ along $W = V(y_1 F_1 + y_2 F_2)$ lie in $H^0(Y, \Omega_Y^7(q+2)) \cong H^0(Y, \mathcal{O}_Y(q)) \cong H^0(G, \operatorname{Sym}^q E) = P_q$, where $P_q = \bigoplus_{j=0}^q y_1^{q-j} y_2^j S_G((q-j)a + jb)$ is the degree-$(q,0)$ piece of $S_G[y_1, y_2]$. By the Cayley trick [3, 4, 5], the Gysin/residue isomorphism identifies $H^7(Y \setminus W, \mathbb{C})_{\mathrm{prim}} \cong H^4_{\mathrm{var}}(X, \mathbb{C})(-2)$ compatibly with Hodge filtrations: $F^{4-q} H^4_{\mathrm{var}}(X)$ is the image of $H^0(Y, \Omega_Y^7(q+2))$ modulo exact forms $d H^0(Y, \Omega_Y^6(q+1))$, provided the relevant Hodge-to-de Rham spectral-sequence obstructions vanish.

   Using the exact sequence
   $$0 \longrightarrow (\pi^* \Omega_G^p) \otimes \mathcal{O}_Y(m) \longrightarrow \Omega_Y^p(m) \longrightarrow (\pi^* \Omega_G^{p-1}) \otimes \Omega^1_{Y/G}(m) \longrightarrow 0$$
   together with $\Omega^1_{Y/G} \cong (\pi^* \det E) \otimes \mathcal{O}_Y(-2)$ and skew Cauchy decomposition $\Omega_G^p = \bigwedge^p(\mathcal{S} \otimes \mathcal{Q}^*)$, exact Borel–Weil–Bott evaluation in `verify_gr25_cy4.py` certifies that for both $X_{1,4}$ and $X_{2,3}$ and every $q \in \{0, 1, 2\}$, $H^i(Y, \Omega_Y^p(m)) = 0$ for all $i > 0$ with $p + i \ge 6$ at $(p, m) = (p, p - 5 + q)$ ($p \ge 6 - q$). This kills both the diagonal obstructions ($p + i = 7$) and all incoming differentials ($p + i = 6$) into the top edge, and verifies the global section counts:
   - $X_{1,4}$: $h^0(Y, \Omega_Y^7(2)) = 1$, $h^0(Y, \Omega_Y^7(3)) = 500$, $h^0(Y, \Omega_Y^7(4)) = 10301$.
   - $X_{2,3}$: $h^0(Y, \Omega_Y^7(2)) = 1$, $h^0(Y, \Omega_Y^7(3)) = 225$, $h^0(Y, \Omega_Y^7(4)) = 4186$.

3. **Pole reduction and IVHS compatibility:** Write $D_q$ for the exterior derivative from meromorphic $6$-forms $H^0(Y, \Omega_Y^6(q+1))$ into the numerator space $P_q = H^0(Y, \Omega_Y^7(q+2))$ (representing top forms with denominator $W^{q+2}$). For $q = 0$, $\Omega_Y^6(1) \cong T_Y(-1)$ has $H^0(Y, T_Y(-1)) = 0$ (since $\pi_* \mathcal{O}_Y(-1) = R^1\pi_*\mathcal{O}_Y(-1) = 0$ and $H^0(G, E^*) = 0$ kill $H^0(Y, T_{Y/G}(-1))$ via the twisted relative Euler sequence, while $H^0(Y, (\pi^* T_G)(-1)) = 0$), so $D_0 = 0$ and $R_{(0,0)} = P_0 = \mathbb{C} \cong H^{4,0}(X)$. For $q \in \{1, 2\}$, under the contraction isomorphism $\Omega_Y^6(q+1) \cong T_Y \otimes K_Y(q+1) = T_Y(q-1)$, an exact form $d(\iota_v \Omega_Y / W^{q+1})$ has numerator $-(q+1)\, v(W)$ modulo the lower-pole subspace $W P_{q-1}$. Pushing forward along $\pi \colon Y \to G$, the relative Euler sequence $0 \to \mathcal{O}_Y \to (\pi^* E^*)(1) \to T_{Y/G} \to 0$ twisted by $\mathcal{O}_Y(q-1)$ has $H^1(Y, \mathcal{O}_Y(q-1)) = H^1(G, \operatorname{Sym}^{q-1} E) = 0$, so $H^0(Y, T_{Y/G}(q-1))$ is spanned by Euler-sequence representatives $g_1 \partial_{y_1} + g_2 \partial_{y_2}$ with $g_i \in H^0(G, \mathcal{O}_G(-d_i) \otimes \operatorname{Sym}^q E)$, yielding the vertical Jacobian relations $g_1 F_1 + g_2 F_2$ modulo $W P_{q-1}$. Likewise, $H^1(Y, T_{Y/G}(q-1)) = H^1(G, \operatorname{Sym}^{q+1} E(-5)) = 0$ implies $H^0(Y, T_Y(q-1)) \twoheadrightarrow H^0(Y, (\pi^* T_G)(q-1)) = H^0(G, T_G \otimes \operatorname{Sym}^{q-1} E)$, which is generated by $H^0(G, T_G) \otimes H^0(G, \operatorname{Sym}^{q-1} E)$ because for every $t \ge 0$ the $\mathrm{SL}_5$-equivariant multiplication map $H^0(G, T_G) \otimes H^0(G, \mathcal{O}_G(t)) \to H^0(G, T_G(t))$ is surjective (by Borel–Weil–Bott, $H^0(G, T_G(t)) = \Gamma_{(t+1, t, 0, 0, -1)}$ is an irreducible summand of $\mathfrak{sl}_5 \otimes \Gamma_{(t, t, 0, 0, 0)}$). Adjoining the lower-pole subspace $W P_{q-1}$ supplies the remaining multiples of $W = y_1 F_1 + y_2 F_2$, so $\operatorname{im} D_q + W P_{q-1} = (J_W)_{(q,0)}$ and
   $$\operatorname{Gr}^{4-q}_F H^4_{\mathrm{var}}(X) \cong \frac{P_q}{\operatorname{im} D_q + W P_{q-1}} \cong R_{(q,0)}$$
   for $q = 0, 1, 2$ (with $P_{-1} = 0$). Because differentiating the residue integral $\operatorname{Res}(P \, \Omega_Y / W^{q+2})$ along a first-order deformation $W + \epsilon G$ gives
   $$\left.\frac{d}{d\epsilon}\frac{P\,\Omega_Y}{(W+\epsilon G)^{q+2}}\right|_{\epsilon=0} = -(q+2)\frac{PG\,\Omega_Y}{W^{q+3}},$$
   polynomial multiplication $R_{(1,0)} \times R_{(q,0)} \to R_{(q+1,0)}$ for $q \in \{0, 1\}$ agrees with the IVHS contraction map up to a nonzero rational scalar. Over $\mathbb{F}_{10009}$, the verifier directly confirms $\dim R_{(2,0)} = 1242$ for $X_{1,4}$ (width $10301$, Jacobian rank $9059$) and $\dim R_{(2,0)} = 802$ for $X_{2,3}$ (width $4186$, Jacobian rank $3384$).

---

## 3. Automatic Rigidity and Eleven Smooth ACM Surface Models

### 3.1 Rank-2 Serre Self-Duality and Normal-Bundle Rigidity

As in the projective setting [11], for any smooth surface $Z$ inside a smooth Calabi–Yau fourfold $X$ ($K_X \cong \mathcal{O}_X$), adjunction gives $\det N_{Z/X} \cong K_Z$, and rank-$2$ duality yields $N_{Z/X}^* \otimes K_Z \cong N_{Z/X}$. By Serre duality on $Z$, $h^2(Z, N_{Z/X}) = h^0(Z, N_{Z/X})$, and Hirzebruch–Riemann–Roch gives
$$\chi(N_{Z/X}) = 2\chi(\mathcal{O}_Z) - Z^2, \qquad h^1(Z, N_{Z/X}) = 2h^0(Z, N_{Z/X}) + Z^2 - 2\chi(\mathcal{O}_Z).$$
Now let $Z \subset X = X_{a,b} \subset G = \mathrm{Gr}(2,5)$. Dualizing the normal sequence $0 \to N_{Z/X} \to N_{Z/G} \to \mathcal{O}_Z(a) \oplus \mathcal{O}_Z(b) \to 0$ and tensoring with $K_Z$ yields
$$0 \longrightarrow K_Z(-a) \oplus K_Z(-b) \longrightarrow N_{Z/G}^* \otimes K_Z \longrightarrow N_{Z/X} \longrightarrow 0.$$
Taking global sections and applying Serre duality $H^1(Z, K_Z(-d)) \cong H^1(Z, \mathcal{O}_Z(d))^*$ gives
$$H^0(Z, N_{Z/G}^* \otimes K_Z) \longrightarrow H^0(Z, N_{Z/X}) \longrightarrow H^1(Z, \mathcal{O}_Z(a))^* \oplus H^1(Z, \mathcal{O}_Z(b))^*.$$
If $Z$ is ACM of depth $3$ in $S_G$, then $H^1(Z, \mathcal{O}_Z(m)) = 0$ for all $m \in \mathbb{Z}$ and $H^0(G, \mathcal{O}_G(m)) \twoheadrightarrow H^0(Z, \mathcal{O}_Z(m))$ is surjective, so $H^1(G, I_{Z/G}(m)) = 0$.

To control $H^0(Z, N_{Z/G}^* \otimes K_Z) \cong H^2(Z, N_{Z/G})^*$, observe that because $G$ is homogeneous under $\mathrm{SL}_5$, the evaluation map $\mathfrak{sl}_5 \otimes \mathcal{O}_G \twoheadrightarrow T_G$ is a surjection of vector bundles. Dualizing yields a vector-bundle injection $\Omega_G^1 \hookrightarrow \mathcal{O}_G^{\oplus 24}$ with locally free cokernel, so restriction to $Z$ remains injective and combines with the conormal sequence to give
$$N_{Z/G}^* \otimes K_Z \hookrightarrow \Omega_G^1|_Z \otimes K_Z \hookrightarrow K_Z^{\oplus 24}.$$
Therefore:
- For the ten rational models, ACM connectedness and $\chi(\mathcal{O}_Z) = 1$ give $p_g(Z) = h^0(Z, K_Z) = 0$, whence $H^0(Z, N_{Z/G}^* \otimes K_Z) = 0$.
- For $K3_{10}$, smoothness and codimension $4$ make the four equations (three hyperplanes and one quadric) a regular sequence in $G$, so $K_Z \cong \mathcal{O}_Z$ and $N_{Z/G}^* \otimes K_Z \cong \mathcal{O}_Z(-1)^{\oplus 3} \oplus \mathcal{O}_Z(-2)$, which also has $H^0(Z, N_{Z/G}^* \otimes K_Z) = 0$.

In all eleven models, $H^2(Z, N_{Z/G}) = 0$, $H^0(Z, N_{Z/X}) = H^2(Z, N_{Z/X}) = 0$ inside fixed $X$ (including $K3_{10}$, whose $19$-dimensional moduli space corresponds to moving the pair $(Z, X)$ modulo $\mathrm{PGL}_5$ rather than deforming $Z$ inside fixed $X$), and $h^1(Z, N_{Z/X}) = c_Z = Z^2 - 2\chi(\mathcal{O}_Z)$, proving Theorem B. Furthermore, $Z^2$ is computed in $X_{a,b}$ from $c_2(T_X) = (11 - ab)H^2 + \sigma_{1,1}$ and Noether's formula as
$$Z^2 = (11 - ab) \deg(Z) + (\sigma_{1,1} \cdot Z) + 2 K_Z^2 - 12\chi(\mathcal{O}_Z).$$

### 3.2 The Eleven Smooth ACM Surface Models, Geometric Identifications, and Characteristic-Zero Transfer

We construct eleven explicit integral surface models $Z_D \subset G_D$ over $D = \mathbb{Z}_{(10009)}$. In the Schubert basis $[Z] = \alpha \sigma_{3,1} + \beta \sigma_{2,2} \in H^8(G, \mathbb{Z})$, we have $\deg(Z) = \alpha + \beta$ and $\sigma_{1,1} \cdot Z = \beta$.

**Table 3.1: Invariants of the Eleven Smooth ACM Surface Models on $\mathrm{Gr}(2,5)$**
| Surface $Z$ | Class $(\alpha, \beta)$ | $\deg Z$ | $\chi(\mathcal{O}_Z)$ | $H \cdot K_Z$ | $K_Z^2$ | $h$-vector | $(h^0, h^1, h^2)(N_{Z/G})$ |
|---|---|---|---|---|---|---|---|
| $\beta\text{-}\mathbb{P}^2$ | $(1,0)$ | $1$ | $1$ | $-3$ | $9$ | $(1)$ | $(7,0,0)$ |
| $\alpha\text{-}\mathbb{P}^2$ | $(0,1)$ | $1$ | $1$ | $-3$ | $9$ | $(1)$ | $(6,0,0)$ |
| $Q_{2,\beta}$ | $(2,0)$ | $2$ | $1$ | $-4$ | $8$ | $(1,1)$ | $(13,0,0)$ |
| $Q_{2,\mathrm{skew}}$ | $(1,1)$ | $2$ | $1$ | $-4$ | $8$ | $(1,1)$ | $(12,0,0)$ |
| $S_{1,2}$ | $(2,1)$ | $3$ | $1$ | $-5$ | $8$ | $(1,2)$ | $(16,0,0)$ |
| $S_{1,2}^\vee$ | $(1,2)$ | $3$ | $1$ | $-5$ | $8$ | $(1,2)$ | $(15,0,0)$ |
| $S_{2,2}$ | $(2,2)$ | $4$ | $1$ | $-6$ | $8$ | $(1,3)$ | $(19,0,0)$ |
| $dP_4$ | $(2,2)$ | $4$ | $1$ | $-4$ | $4$ | $(1,2,1)$ | $(22,0,0)$ |
| $dP_5$ | $(3,2)$ | $5$ | $1$ | $-5$ | $5$ | $(1,3,1)$ | $(24,0,0)$ |
| $K3_{10}$ | $(6,4)$ | $10$ | $2$ | $0$ | $0$ | $(1,4,4,1)$ | $(43,0,0)$ |
| $V_4$ | $(3,1)$ | $4$ | $1$ | $-6$ | $9$ | $(1,3)$ | $(18,0,0)$ |

**Equations and geometric identifications (certifying $K_Z^2$ and $\chi(\mathcal{O}_Z)$):**
1. **$\beta\text{-}\mathbb{P}^2$:** $p_{04}, p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}$ — linear $\mathbb{P}^2$ of lines through $e_0$ in $\mathbb{P}^3(e_0,e_1,e_2,e_3)$; $K_Z^2 = 9, \chi = 1$.
2. **$\alpha\text{-}\mathbb{P}^2$:** $p_{04}, p_{14}, p_{24}, p_{34}, p_{03}, p_{13}, p_{23}$ — linear $\mathbb{P}^2$ of lines contained in $\mathbb{P}^2(e_0,e_1,e_2)$; $K_Z^2 = 9, \chi = 1$.
3. **$Q_{2,\beta}$:** $p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}, p_{01}p_{04} - p_{02}p_{03}$ — smooth quadric $\mathbb{P}^1 \times \mathbb{P}^1$ in the $\beta$-$\mathbb{P}^3$; $K_Z^2 = 8, \chi = 1$.
4. **$Q_{2,\mathrm{skew}}$:** $p_{04}, p_{14}, p_{24}, p_{34}, p_{01}, p_{23}$ — smooth codimension-$2$ linear section $Q_2 \cong \mathbb{P}^1 \times \mathbb{P}^1$ of $\mathrm{Gr}(2,4) \subset \mathbb{P}^5$ (cut by $p_{01} = p_{23} = 0$); $K_Z^2 = 8, \chi = 1$.
5. **$S_{1,2}$:** $p_{04}, p_{14}, p_{24}, p_{34}, p_{23}, -p_{01}p_{12} + p_{02}^2 + p_{02}p_{13}, -p_{01}p_{13} + p_{02}p_{03} + p_{03}p_{13}$ — smooth surface of degree $3$ in $\mathbb{P}^4 = \{p_{04}=p_{14}=p_{24}=p_{34}=p_{23}=0\}$ cut out by the $2 \times 2$ minors of $\begin{pmatrix} p_{01} & p_{02} & p_{03} \\ p_{02}+p_{13} & p_{12} & p_{13} \end{pmatrix}$ (whose $(2,3)$-minor is the Plücker relation $p_{02}p_{13} - p_{03}p_{12} = 0$ on $p_{23}=0$), hence a smooth rational normal cubic scroll $S(1,2) \cong \mathbb{F}_1$ with $K_Z^2 = 8, \chi = 1$.
6. **$S_{1,2}^\vee$:** $p_{04}, p_{14}, p_{24}, p_{34}, p_{01}, p_{02}p_{13} - p_{03}p_{23} + p_{13}^2, p_{02}p_{12} - p_{02}p_{23} + p_{12}p_{13}$ — the $\mathrm{Gr}(2,4)$-dual cubic scroll cut out by the $2 \times 2$ minors of $\begin{pmatrix} p_{23} & p_{13} & p_{12} \\ p_{02}+p_{13} & p_{03} & p_{02} \end{pmatrix}$ inside $\{p_{01}=0\}$, isomorphic to $\mathbb{F}_1$ with $K_Z^2 = 8, \chi = 1$.
7. **$S_{2,2}$:** $p_{01}, p_{23}, p_{24}, p_{34}, p_{02}p_{04} - p_{03}^2, p_{12}p_{14} - p_{13}^2, p_{02}p_{14} - p_{03}p_{13}$ — smooth surface of degree $4$ in $\mathbb{P}^5(p_{02}, p_{03}, p_{04}, p_{12}, p_{13}, p_{14})$ cut out together with the remaining Plücker quadrics by the $2 \times 2$ minors of the $2 \times 4$ catalecticant-scroll matrix $\begin{pmatrix} p_{02} & p_{03} & p_{12} & p_{13} \\ p_{03} & p_{04} & p_{13} & p_{14} \end{pmatrix}$ (Segre-Veronese embedding $\mathbb{P}^1 \times \mathbb{P}^1 \hookrightarrow \mathbb{P}^5$ by $\mathcal{O}(1,2)$), giving $K_Z^2 = 8, \chi = 1$.
8. **$dP_4$:** $p_{04}, p_{14}, p_{24}, p_{34}, p_{01} + p_{23}$, and a deterministic integral quadric (seed $888$) — smooth complete intersection of two quadrics in $\mathbb{P}^4$, i.e. a del Pezzo surface of degree $4$ with $K_Z = -H$, $K_Z^2 = 4, \chi = 1$.
9. **$dP_5$:** $p_{04} - p_{13}, p_{03} - p_{12}, p_{14} - p_{23}, p_{02} - p_{24}$ — smooth codimension-$4$ linear section of $G$, hence a del Pezzo surface of degree $5$ with $K_Z = (4 - 5)H = -H$, $K_Z^2 = 5, \chi = 1$.
10. **$K3_{10}$:** $p_{04} - p_{13}, p_{03} - p_{12}, p_{14} - p_{23}, p_{01}^2 + 2p_{02}^2 + 7p_{12}p_{23} + 3p_{24}^2 + 5p_{34}^2$ — smooth complete intersection of three hyperplanes and one quadric in $G$, hence a K3 surface of degree $10$ with $K_Z = (3 + 2 - 5)H = 0$, $K_Z^2 = 0, \chi = 2$.
11. **$V_4$:** $p_{01}, p_{34}, p_{03} - p_{12}, p_{14} - p_{23}, p_{02}p_{24} - p_{04}^2$ — smooth surface of degree $4$ in $\mathbb{P}^5(p_{02}, p_{03}, p_{04}, p_{13}, p_{14}, p_{24})$ where the remaining Plücker relations together with $p_{02}p_{24} - p_{04}^2$ are precisely the six $2 \times 2$ minors of the symmetric $3 \times 3$ matrix $\begin{pmatrix} p_{02} & p_{03} & p_{04} \\ p_{03} & p_{13} & p_{14} \\ p_{04} & p_{14} & p_{24} \end{pmatrix}$, identifying $V_4 \cong v_2(\mathbb{P}^2)$ with $K_Z^2 = 9, \chi = 1$.

**Flatness and characteristic-zero transfer:** For every model, `verify_gr25_cy4.py` verifies smoothness across all ten affine Plücker charts over $\mathbb{F}_{10009}$, confirms that both the affine-cone dimension ($\dim = 3$) and the second Hilbert numerator ($h$-vector) over $\mathbb{Q}$ match those over $\mathbb{F}_{10009}$, and verifies projective dimension $7$ (depth $3$, i.e. ACM) and $(h^0, h^1, h^2)(N_{Z/G}) = (h^0, 0, 0)$ over $\mathbb{F}_{10009}$. Equality of both dimension and $h$-vector over $\mathbb{Q}$ and $\mathbb{F}_{10009}$ implies equality of the full Hilbert function in every degree, so every finite graded piece of $S_{Z,D}$ is torsion-free over $D = \mathbb{Z}_{(10009)}$; hence $Z_D \to \operatorname{Spec} D$ is flat. By properness and openness of smoothness over $D$, smoothness of $Z_{\mathbb{F}_p}$ implies smoothness of $Z_{\mathbb{Q}}$. By upper semicontinuity of cohomology on the flat family $Z_D \to \operatorname{Spec} D$, the special-fiber vanishings $H^1(Z_{\mathbb{F}_p}, \mathcal{O}(m)) = 0$ (all $m$), $H^1(G_{\mathbb{F}_p}, I_{Z/G}(m)) = 0$ ($m = 1,2,3,4$), and $H^1(Z_{\mathbb{F}_p}, N_{Z/G}) = H^2(Z_{\mathbb{F}_p}, N_{Z/G}) = 0$ transfer directly to characteristic zero.

### 3.3 Obstruction Sequence, Equation Redundancies, and Characteristic-Zero $\mathfrak{sl}_5$-Orbits

For any smooth pair $(Z \subset X)$ in the open locus where the above vanishings hold, set $A = H^0(G, E)$, $C = H^0(Z, E|_Z)$, and $N = H^0(Z, N_{Z/G})$. ACM vanishing gives a surjection $r \colon A \twoheadrightarrow C$, while rigidity ($H^0(N_{Z/X}) = 0$) and $H^1(N_{Z/G}) = 0$ give the exact sequence
$$0 \longrightarrow N \xrightarrow{\ j\ } C \longrightarrow H^1(Z, N_{Z/X}) \longrightarrow 0.$$
The preimage of the incidence tangent space in $A$ is $r^{-1}(jN)$, whereas the fixed-surface directions are $\ker r = H^0(G, I_{Z/G} \otimes E)$. Because $a < b$, equation redundancies in degree $(1,0)$ are spanned by $(F_1, 0)$, $(0, F_2)$, and $(0, h F_1)$ for $h \in S_G(b-a)$; all lie in $\ker r$ and are included in $(J_W)_{(1,0)}$. Ambient vector fields $\mathfrak{sl}_5 = \operatorname{Lie}(\mathrm{PGL}_5)$ (in both characteristic $0$ and modulo $10009$; the scalar $\mathrm{GL}_5$ derivation is absorbed in equation scalings) map compatibly into $jN$. Passing to a local slice for equation redundancies and ambient automorphisms on the smooth local Hilbert scheme of $Z \subset G$ yields a smooth immersed marked incidence germ $(B_Z, 0) \subset (\operatorname{Def}(X), 0)$ of codimension $c_Z$ with exact obstruction sequence
$$0 \longrightarrow T_0 \longrightarrow V_1 \xrightarrow{\operatorname{obs}_Z} H^1(Z, N_{Z/X}) \longrightarrow 0, \qquad T_0 / W_{\mathrm{fix}} \cong N / \operatorname{im}(\mathfrak{sl}_5).$$
To certify the exact characteristic-zero values of $\dim(T_0/W_{\mathrm{fix}})$ (not merely upper bounds from modular ranks), `verify_gr25_cy4.py` directly computes the rank of the $\mathfrak{sl}_5$-action on $I_{Z,\mathbb{Q}}$ over $\mathbb{Q}$ (`sl5_orbit_q`), confirming exact stabilizer dimensions $17, 18, 11, 12, 9, 9, 7, 5, 0, 0, 6$ and matching $\dim_{\mathbb{Q}}(T_0/W_{\mathrm{fix}}) = h^0(N_{Z/G}) - \operatorname{rk}_{\mathbb{Q}}(\mathfrak{sl}_5) \in \{0, 0, 0, 0, 1, 0, 2, 3, 0, 19, 0\}$ across all eleven models ($1$ for $S_{1,2}$, $2$ for $S_{2,2}$, $3$ for $dP_4$, $19$ for $K3_{10}$, and $0$ for the seven $\mathrm{PGL}_5$-homogeneous models).

---

## 4. Conormal–Cayley Quotients and Finite-Module DVR Lifting

### 4.1 Block-Wise Assembly of $W_{\mathrm{fix}} V_1$ in Degree $(2,0)$

Let $P_1 = y_1 S_G(a) \oplus y_2 S_G(b) \twoheadrightarrow V_1 = R_{(1,0)}$ and $P_2 = y_1^2 S_G(2a) \oplus y_1 y_2 S_G(a+b) \oplus y_2^2 S_G(2b) \twoheadrightarrow R_{(2,0)}$. Before quotienting by $J_W$, multiplying raw representatives of $W_{\mathrm{fix}}$ by $P_1$ produces the three blocks $y_1^2 I_a S_a \oplus y_1 y_2 (I_a S_b + I_b S_a) \oplus y_2^2 I_b S_b$. Every surface model in Table 3.1 has all minimal ideal generators in $S_G$ of degree $d \in \{1, 2\}$, hence $d \le b$ for both $(a,b) = (1,4)$ and $(2,3)$.
- For $X_{2,3}$ ($a = 2, b = 3$), standard gradedness and generation in degrees $\le 2$ give $I_2 S_2 = I_4$, $I_2 S_3 + I_3 S_2 = I_5$, and $I_3 S_3 = I_6$, so $W_{\mathrm{fix}} V_1 = \operatorname{im}(I_{Z/G} S_G[y])_{(2,0)}$.
- For $X_{1,4}$ ($a = 1, b = 4$), a degree-$2$ generator $g \in I_2$ is absent from the raw first-block generators $y_1^2 I_1 S_1$, whereas standard gradedness and generation in degrees $\le 2$ give $I_4 S_1 = I_5$ and $I_4 S_4 = I_8$ in the second and third blocks. Thus the exact raw product space is
  $$(W_{\mathrm{fix}} V_1)_{(2,0)} = \operatorname{im}\Bigl(y_1^2 I_1 S_1 \oplus y_1 y_2 I_5 \oplus y_2^2 I_8\Bigr) \subset R_{(2,0)}.$$

By characteristic-zero Hodge polarization and Theorem A, the common IVHS annihilator $K_{W_{\mathrm{fix}}} = \{\alpha \in H^{2,2}_{\mathrm{var}}(X) : W_{\mathrm{fix}} \cdot \alpha = 0\}$ is dual to the quotient $Q_Z(2,0) := R_{(2,0)} / W_{\mathrm{fix}} V_1$.

### 4.2 Exact Integral Witness Lifts and Finite-Module Lifting over $D = \mathbb{Z}_{(10009)}$

Over the discrete valuation ring $D = \mathbb{Z}_{(10009)}$, the surface $Z_D \subset G_D$ is flat and smooth (§3.2). To construct a coherent integral lift $Z_D \subset X_D$ over $D$, `witness_integral()` forms $F_1 \in (I_{Z,D})_a$ and $F_2 \in (I_{Z,D})_b$ as **exact $\mathbb{Z}$-linear combinations of the integral surface generators** prior to any modular reduction (seed $456$ for $X_{1,4}$ and seed $123$ for $X_{2,3}$), guaranteeing $Z_D \subset X_D = V(F_1, F_2)$ scheme-theoretically over $\mathbb{Z}$, while their reductions modulo $10009$ match the modular witness forms identically. Because the special fiber $X_{\mathbb{F}_p}$ is verified smooth of codimension $2$ across all ten affine Plücker charts of smooth $G_{\mathbb{F}_p}$, $(p, F_1, F_2)$ is locally a regular sequence on $G_D$ near the special fiber; this implies flatness of $X_D \to \operatorname{Spec} D$ and relative smoothness near the special fiber by the Jacobian criterion, and properness excludes any nonsmooth locus lying over the generic point. Thus $Z_{\mathbb{Q}} \subset X_{\mathbb{Q}}$ is a smooth characteristic-zero geometric pair.

Define the finitely presented $D$-module
$$M_D = Q_Z(2,0)_D := \frac{P_{2,D}}{J_{W,D,(2,0)} + (W_{\mathrm{fix}} V_1)_{D,(2,0)}},$$
using integral straightening and integral $\mathfrak{sl}_5$-derivations on $P_{2,D}$. By the structure theorem over the DVR $D$, $M_D \cong D^r \oplus \bigoplus_i D/(p^{k_i})$. Because the algebraic class $\eta_Z$ on the smooth generic fiber satisfies $\eta_Z^2 > 0$ and $W_{\mathrm{fix}} \cdot \eta_Z = 0$, we have $r = \dim_{\mathbb{Q}}(M_D \otimes \mathbb{Q}) \ge 1$. On the special fiber $\mathbb{F}_{10009}$, exact linear algebra in `verify_gr25_cy4.py` certifies $\dim_{\mathbb{F}_p}(M_D \otimes \mathbb{F}_p) = 1$ for all twenty-two witnesses. Hence
$$1 \le r \le r + \#\{i\} = \dim_{\mathbb{F}_p}(M_D \otimes \mathbb{F}_p) = 1,$$
forcing $r = 1$ and no torsion: $M_D \cong D$ is free of rank $1$.

Choosing a generator $\lambda \in M_D^\vee$, its reduction modulo $p$ is a nonzero scalar multiple of the unique normalized quotient functional computed over $\mathbb{F}_{10009}$. Evaluating the symmetric pairing $B_\lambda(u, v) = \lambda(uv)$ on the free $D$-module $P_{1,D}$ produces an integral matrix whose reduction modulo $p$ agrees with the certified modular pairing matrix up to a nonzero unit. Therefore, the certified nonvanishing $c_Z \times c_Z$ minor over $\mathbb{F}_{10009}$ lifts to a nonzero minor over $\mathbb{Q}$, proving $\operatorname{rk}(B_{\eta_Z}) \ge c_Z$. Since $B_{\eta_Z}$ annihilates $T_0$ and $\operatorname{codim}(T_0 \subset V_1) = c_Z$, we obtain $\operatorname{rk}(B_{\eta_Z}) = c_Z$ unconditionally in characteristic zero.

### 4.3 Summary of the Twenty-Two Certified Surface Loci

Table 4.1 records the exact invariants and modular certificates from `verify_gr25_cy4_output.txt` across all twenty-two families. In every case, $\dim Q_Z(2,0) = 1$, $\operatorname{rk}(B_{\eta_Z}) = c_Z$, and the pairing minor determinant is nonzero modulo $10009$.

**Table 4.1: Twenty-Two Certified Algebraic Surface Loci on $X_{1,4}$ and $X_{2,3}$ in $\mathrm{Gr}(2,5)$**
| Fourfold $X$ | Surface $Z$ | $h^{3,1}$ | $\operatorname{codim} W_{\mathrm{fix}}$ | $\dim(T_0/W_{\mathrm{fix}})$ | $\dim Q_Z(2,0)$ | $\operatorname{rk} B$ | $\det \bmod 10009$ | $Z^2$ | $[Z]_{\mathrm{amb}}^2$ | $\eta_Z^2$ | $c_Z$ | BKU gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $X_{1,4}$ | $\beta\text{-}\mathbb{P}^2$ | 299 | 11 | 0 | 1 | 11 | 848 | 13 | 1/4 | 51/4 | 11 | 289 |
| $X_{2,3}$ | $\beta\text{-}\mathbb{P}^2$ | 189 | 9 | 0 | 1 | 9 | 5609 | 11 | 1/6 | 65/6 | 9 | 181 |
| $X_{1,4}$ | $\alpha\text{-}\mathbb{P}^2$ | 299 | 12 | 0 | 1 | 12 | 7989 | 14 | 1/2 | 27/2 | 12 | 288 |
| $X_{2,3}$ | $\alpha\text{-}\mathbb{P}^2$ | 189 | 10 | 0 | 1 | 10 | 3608 | 12 | 1/3 | 35/3 | 10 | 180 |
| $X_{1,4}$ | $Q_{2,\beta}$ | 299 | 16 | 0 | 1 | 16 | 3862 | 18 | 1 | 17 | 16 | 284 |
| $X_{2,3}$ | $Q_{2,\beta}$ | 189 | 12 | 0 | 1 | 12 | 2967 | 14 | 2/3 | 40/3 | 12 | 178 |
| $X_{1,4}$ | $Q_{2,\mathrm{skew}}$ | 299 | 17 | 0 | 1 | 17 | 1078 | 19 | 1/4 | 75/4 | 17 | 283 |
| $X_{2,3}$ | $Q_{2,\mathrm{skew}}$ | 189 | 13 | 0 | 1 | 13 | 2728 | 15 | 1/6 | 89/6 | 13 | 177 |
| $X_{1,4}$ | $S_{1,2}$ | 299 | 25 | 1 | 1 | 24 | 5919 | 26 | 1/2 | 51/2 | 24 | 276 |
| $X_{2,3}$ | $S_{1,2}$ | 189 | 19 | 1 | 1 | 18 | 6577 | 20 | 1/3 | 59/3 | 18 | 172 |
| $X_{1,4}$ | $S_{1,2}^\vee$ | 299 | 25 | 0 | 1 | 25 | 124 | 27 | 5/4 | 103/4 | 25 | 275 |
| $X_{2,3}$ | $S_{1,2}^\vee$ | 189 | 19 | 0 | 1 | 19 | 6318 | 21 | 5/6 | 121/6 | 19 | 171 |
| $X_{1,4}$ | $S_{2,2}$ | 299 | 34 | 2 | 1 | 32 | 8087 | 34 | 1 | 33 | 32 | 268 |
| $X_{2,3}$ | $S_{2,2}$ | 189 | 26 | 2 | 1 | 24 | 9072 | 26 | 2/3 | 76/3 | 24 | 166 |
| $X_{1,4}$ | $dP_4$ | 299 | 27 | 3 | 1 | 24 | 7518 | 26 | 1 | 25 | 24 | 276 |
| $X_{2,3}$ | $dP_4$ | 189 | 19 | 3 | 1 | 16 | 2822 | 18 | 2/3 | 52/3 | 16 | 174 |
| $X_{1,4}$ | $dP_5$ | 299 | 33 | 0 | 1 | 33 | 4637 | 35 | 5/4 | 135/4 | 33 | 267 |
| $X_{2,3}$ | $dP_5$ | 189 | 23 | 0 | 1 | 23 | 9548 | 25 | 5/6 | 145/6 | 23 | 167 |
| $X_{1,4}$ | $K3_{10}$ | 299 | 65 | 19 | 1 | 46 | 8621 | 50 | 5 | 45 | 46 | 254 |
| $X_{2,3}$ | $K3_{10}$ | 189 | 45 | 19 | 1 | 26 | 9037 | 30 | 10/3 | 80/3 | 26 | 164 |
| $X_{1,4}$ | $V_4$ | 299 | 33 | 0 | 1 | 33 | 4248 | 35 | 5/4 | 135/4 | 33 | 267 |
| $X_{2,3}$ | $V_4$ | 189 | 25 | 0 | 1 | 25 | 4703 | 27 | 5/6 | 157/6 | 25 | 165 |

---

## 5. Semiregularity, Very General Hodge Conjecture, and Discriminant Noncoincidence

### 5.1 Semiregularity and the Rational Hodge Conjecture

For each of the twenty-two certified pairs $(Z_0 \subset X_0)$, Bloch's semiregularity map [6] $\pi \colon H^1(Z_0, N_{Z_0/X_0}) \to H^{1,3}(X_0)$ satisfies $\mu_{\eta_Z} = \pi \circ \operatorname{obs}_Z$, where $\operatorname{obs}_Z \colon V_1 \twoheadrightarrow H^1(Z_0, N_{Z_0/X_0})$ is surjective and $\mu_{\eta_Z} \colon V_1 \to H^{1,3}(X_0)$ is the infinitesimal variation of $\eta_Z$. Because $\operatorname{rk}(\mu_{\eta_Z}) = \operatorname{rk}(B_{\eta_Z}) = c_Z = \dim H^1(Z_0, N_{Z_0/X_0})$, the semiregularity map $\pi$ is injective. Since $(B_Z, 0) \subset (\mathrm{NL}(\eta_Z), 0)$ and $\dim B_Z = \dim T_0(\mathrm{NL}(\eta_Z)) = h^{3,1}(X) - c_Z$, the local ring $\mathcal{O}_{\mathrm{NL},0}$ is regular and $(\mathrm{NL}(\eta_Z), 0) = (B_Z, 0)$ scheme-theoretically.

Let $\mathcal{I}^\circ \to B$ be the smooth quasi-projective algebraic incidence cover (after shrinking to a Zariski-open neighborhood of $(Z_0, X_0)$ where $Z_t \subset X_t$ is smooth and satisfies the vanishings of §3.2), dominating the irreducible incidence-image component $B$ in the fourfold parameter space. Because each certified surface is rigid inside its fourfold ($H^0(Z, N_{Z/X}) = 0$), the projection $\mathcal{I}^\circ \to B$ is locally quasi-finite and hence generically finite on the chosen component; after shrinking $B$ to a nonempty Zariski-open subset, $\mathcal{I}^\circ \to B$ is a finite morphism, under which proper algebraic subvarieties of $\mathcal{I}^\circ$ have proper algebraic images in $B$. By Cattani–Deligne–Kaplan [7] applied to the algebraic variation of Hodge structure on $\mathcal{I}^\circ$, the locus of points in $\mathcal{I}^\circ$ acquiring any rational Hodge class not persisting on a local analytic neighborhood of $(Z_0, X_0)$ is a countable union of proper algebraic subvarieties, whose image in $B$ is likewise a countable union of proper algebraic subvarieties. Conversely, on a local analytic marked neighborhood of $(Z_0, X_0)$ in $\mathcal{I}^\circ$, any persisting rational variable Hodge class $\alpha \in \operatorname{Hdg}^4_{\mathrm{var}}(X_t, \mathbb{Q})$ satisfies $T_0 \cdot \alpha = 0$, hence $W_{\mathrm{fix}} \cdot \alpha = 0$, so $\alpha \in K_{W_{\mathrm{fix}}} = \mathbb{C} \eta_Z$. Therefore, for very general $X_t \in B$, $\operatorname{Hdg}^4(X_t, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q} \sigma_{1,1} \oplus \mathbb{Q} \eta_Z$, and by weak and hard Lefschetz ($H^2(X_t, \mathbb{Q}) = \mathbb{Q} H$ and $H^6(X_t, \mathbb{Q}) = \mathbb{Q} H^3$), the rational Hodge Conjecture holds in all degrees on $X_t$.

### 5.2 Pairwise Noncoincidence via Square-Classes and Discriminant Glue Vectors

On $X_{2,3}$, the eleven codimensions $c_Z$ are pairwise distinct ($9, 10, 12, 13, 16, 18, 19, 23, 24, 25, 26$), immediately certifying pairwise noncoincidence. On $X_{1,4}$, the eleven families realize nine distinct codimension values (seven singletons and two equal-codimension pairs):

1. **$S_{1,2}$ vs $dP_4$ at $c_Z = 24$:** Their variable self-intersection norms are $\eta_{S_{1,2}}^2 = 51/2$ and $\eta_{dP_4}^2 = 25$. Because the ratio
   $$\frac{\eta_{S_{1,2}}^2}{\eta_{dP_4}^2} = \frac{51}{50} = \frac{3 \cdot 17}{2 \cdot 5^2} \notin (\mathbb{Q}^\times)^2$$
   is not a rational square, the one-dimensional rational lines $\mathbb{Q} \eta_{S_{1,2}}$ and $\mathbb{Q} \eta_{dP_4}$ cannot coincide.

2. **$dP_5$ vs $V_4$ at $c_Z = 33$:** Both surfaces have $Z^2 = 35$, $[Z]_{\mathrm{amb}}^2 = 5/4$, and $\eta_Z^2 = 135/4$, so their norm ratio is $1$. To distinguish their Hodge loci, let $Y_1 = G \cap V(F_1)$ be the smooth fivefold hyperplane section containing $X_{1,4}$. By the integral Lefschetz hyperplane theorem, $H^4(G, \mathbb{Z}) \xrightarrow{\sim} H^4(Y_1, \mathbb{Z})$ is an isomorphism, $H_3(X_{1,4}, \mathbb{Z}) = 0$ (so $H^4(X_{1,4}, \mathbb{Z})$ is torsion-free by the universal coefficient theorem and unimodular by Poincaré duality), and the boundary-degree restriction $H^4(Y_1, \mathbb{Z}/\ell) \hookrightarrow H^4(X_{1,4}, \mathbb{Z}/\ell)$ is injective for every prime $\ell$. Hence $L_{\mathrm{amb}} = \mathbb{Z} H^2 \oplus \mathbb{Z} \sigma_{1,1}$ is a saturated (primitive) sublattice of $H^4(X_{1,4}, \mathbb{Z})$, with Gram matrix $M_{\mathrm{amb}} = 4 \begin{pmatrix} 5 & 2 \\ 2 & 1 \end{pmatrix}$. For any integral class $[Z] \in H^4(X_{1,4}, \mathbb{Z})$, its orthogonal projection $[Z]_{\mathrm{amb}} \in L_{\mathrm{amb}}^\vee$ defines a monodromy-invariant discriminant-group glue vector [9]
   $$g_Z := [Z]_{\mathrm{amb}} \bmod L_{\mathrm{amb}} \in L_{\mathrm{amb}}^\vee / L_{\mathrm{amb}} \cong (\mathbb{Z}/4\mathbb{Z})^2.$$
   Using $M_{\mathrm{amb}}^{-1} = \frac{1}{4} \begin{pmatrix} 1 & -2 \\ -2 & 5 \end{pmatrix}$ on $(d, \beta) = (H^2 \cdot Z, \sigma_{1,1} \cdot Z)$:
   - For $dP_5$, $(d, \beta) = (5, 2)$, giving $[dP_5]_{\mathrm{amb}} = \frac{1}{4} H^2$, so $g_{dP_5} = (1/4, 0) \bmod \mathbb{Z}^2$.
   - For $V_4$, $(d, \beta) = (4, 1)$, giving $[V_4]_{\mathrm{amb}} = \frac{1}{2} H^2 - \frac{3}{4} \sigma_{1,1}$, so $g_{V_4} = (1/2, 1/4) \bmod \mathbb{Z}^2$.
   If the two components coincided, the very-general rank-one variable Hodge space would make $\eta_{dP_5}$ and $\eta_{V_4}$ rationally proportional; equal nonzero norms would force $\eta_{dP_5} = \pm \eta_{V_4}$, whence $[dP_5]_{\mathrm{amb}} \mp [V_4]_{\mathrm{amb}} = [dP_5] \mp [V_4] \in H^4(X_{1,4}, \mathbb{Z}) \cap (L_{\mathrm{amb}} \otimes \mathbb{Q}) = L_{\mathrm{amb}}$, contradicting $g_{dP_5} \not\equiv \pm g_{V_4} \pmod{\mathbb{Z}^2}$. Hence the two Hodge loci are strictly noncoincident.

### 5.3 BKU Atypicality and Computational Reproducibility

Fix a general smooth fivefold $Y_a = G \cap V(F_1)$ ($a = 1, 2$). A smooth fourfold $X_{a,b} = Y_a \cap V(F_2)$ is a very ample hypersurface section of $Y_a$, so its variable cohomology $H^4_{\mathrm{var}}(X_{a,b}, \mathbb{Q})$ coincides with the vanishing cohomology of a Lefschetz pencil on $Y_a$, whose monodromy is a subgroup of the monodromy of the complete-intersection family. By Deligne's Lefschetz-pencil monodromy theorem (Theorem 3.27 of [10]), the monodromy representation on $H^4_{\mathrm{var}}(X_{a,b}, \mathbb{C})$ is irreducible, and its algebraic monodromy group is either finite or Zariski-dense in $\mathrm{O}(H^4_{\mathrm{var}}(X_{a,b}, \mathbb{Q}))$. By the Hodge–Riemann bilinear relations, the intersection form on $H^4_{\mathrm{var}}(X_{a,b}, \mathbb{R})$ has real signature $(h^{2,2}_{\mathrm{var}} + 2 h^{4,0},\, 2 h^{3,1}) = (1244, 598)$ for $X_{1,4}$ and $(804, 378)$ for $X_{2,3}$, so both forms are indefinite. If the monodromy group were finite, averaging over it would produce an invariant positive-definite inner product on $H^4_{\mathrm{var}}(X_{a,b}, \mathbb{R})$; by irreducibility of $H^4_{\mathrm{var}}(X_{a,b}, \mathbb{C})$, every invariant symmetric bilinear form on $H^4_{\mathrm{var}}(X_{a,b}, \mathbb{R})$ would be a real scalar multiple of that inner product and hence definite, contradicting the indefinite signatures. Thus the monodromy group is infinite, hence Zariski-dense in $\mathrm{O}(H^4_{\mathrm{var}}(X_{a,b}, \mathbb{Q}))$, and its identity component is $\mathrm{SO}(H^4_{\mathrm{var}}(X_{a,b}, \mathbb{Q}))$. Consequently, the generic Mumford–Tate domain is the full orthogonal classifying domain $\mathcal{D}$, in which a single Hodge class cuts out a Noether–Lefschetz locus $\mathcal{D}_\eta$ of codimension $h^{3,1}(X) + 1$ ($300$ on $X_{1,4}$ and $190$ on $X_{2,3}$). Since the generic Mumford–Tate domain $\mathcal{D}_B$ along each certified component $B$ lies inside $\mathcal{D}_\eta$ while the period-image codimension of $B$ is $c_Z$, every component is BKU-atypical [8] with defect $\delta_B = \operatorname{codim}_{\mathcal{D}} \mathcal{D}_B - c_Z \ge h^{3,1}(X) + 1 - c_Z \ge 164 > 0$ (where the final column of Table 4.1 records the single-class defect $h^{3,1}(X) + 1 - c_Z$).

All computations—including exact Borel–Weil–Bott vanishing ($p + i \ge 6$), Schur-basis Chern classes, $330$ affine Plücker chart smoothness checks (via Singular and exact `msolve` $F_4$) on exact integral witness lifts, matching dimension and $h$-vectors over $\mathbb{Q}$ and $\mathbb{F}_{10009}$, normal-bundle cohomology, exact characteristic-zero $\mathfrak{sl}_5$-orbit ranks, Cayley quotient ranks over $\mathbb{F}_{10009}$, explicit $c_Z \times c_Z$ pairing minor determinants, and pairwise noncoincidence—are independently reproduced by the standalone exact-arithmetic script `verify_gr25_cy4.py` (using only $\mathbb{Z}$, $\mathbb{Q}$, and $\mathbb{F}_{10009}$ arithmetic with zero floating-point operations).

---

## References

[1] W. V. D. Hodge, The topological invariants of algebraic varieties, *Proc. Int. Congr. Math.* **1** (1950), 181–192.

[2] R. Bott, Homogeneous vector bundles, *Ann. of Math. (2)* **66** (1957), 203–248.

[3] K. Konno, On the variational Torelli problem for complete intersections, *Compositio Math.* **78** (1991), 271–296.

[4] T. Terasoma, Infinitesimal variation of Hodge structures and the weak global Torelli theorem for complete intersections, *Ann. of Math. (2)* **132** (1990), 213–235.

[5] J. Nagel, The Abel–Jacobi map for complete intersections, *Indag. Math. (N.S.)* **8** (1997), 95–113.

[6] S. Bloch, Semi-regularity and de Rham cohomology, *Invent. Math.* **17** (1972), 51–66.

[7] E. Cattani, P. Deligne, and A. Kaplan, On the locus of Hodge classes, *J. Amer. Math. Soc.* **8** (1995), 483–506.

[8] G. Baldi, B. Klingler, and E. Ullmo, On the distribution of the Hodge locus, *Invent. Math.* **235** (2024), 441–487.

[9] V. V. Nikulin, Integral symmetric bilinear forms and some of their applications, *Math. USSR Izv.* **14** (1980), 103–167.

[10] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, II*, Cambridge Studies in Advanced Mathematics **77**, Cambridge University Press, 2003.

[11] Research Station Repository, *Non-Pfaffian Conormal–Cayley Surface Loci on All Six Projective Calabi–Yau Fourfold Complete Intersections of Codimension $c \ge 2$: Finite-Module DVR Lifting, Exact Liaison Decompositions, and Rational Square-Class Noncoincidence*, `papers/conormal_cayley_cy4_ci/paper.md` (2026).
