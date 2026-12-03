# Non-Regular Corank-Four Five-Quadrics Complete Intersections: Smooth Two-Blowup Resolution, Exact Chow-Level Cokernel Splitting, Symplectic Curve Monodromy, and the Rational Hodge Conjecture on Mixed Powers

## 1. Introduction, Literature Positioning, and Main Results

Let $m \ge 1$ and $N = 2m + 6 \ge 8$, and let
$$X_{2m} = Q_0 \cap Q_1 \cap Q_2 \cap Q_3 \cap Q_4 \subset \mathbb{P}^{2m+5}$$
be a smooth complete intersection of five quadrics over $\mathbb{C}$ (or a number field), represented by $N \times N$ symmetric matrices $M_0, \dots, M_4$ with $Q_a(x) = x^T M_a x$. Associated to the net-extension $\mathbb{P}^4_y$ of quadrics $Q_y = \sum_{a=0}^4 y_a Q_a$ are:
- the smooth **Cayley hypersurface** $\mathcal{Q} = \{(y, x) \in \mathbb{P}^4 \times \mathbb{P}^{N-1} : x^T M(y) x = 0\} \subset \mathbb{P}^4 \times \mathbb{P}^{N-1}$ of bidegree $(1, 2)$, whose projection $f \colon \mathcal{Q} \to \mathbb{P}^4$ is a quadric bundle of even relative dimension $2m + 4$;
- the **discriminant symmetroid** $\Delta_N = \{y \in \mathbb{P}^4 : \det M(y) = 0\} \subset \mathbb{P}^4$ of even degree $N = 2m + 6$, singular along the corank-$\ge 2$ locus $C = \{y \in \mathbb{P}^4 : \operatorname{rank} M(y) \le N - 2\}$;
- the **double cover** $\pi_0 \colon Y_N \to \mathbb{P}^4$ branched along $\Delta_N$, parametrizing the two rulings of maximal isotropic $(m+2)$-planes in smooth fibers of $f$.

For $m = 1$, $X_2 = (2^5) \subset \mathbb{P}^7$ is a smooth surface of general type ($p_g = 31$, $b_{2,\mathrm{prim}} = 253$) and $Y_8 \to \mathbb{P}^4$ is a singular terminal Fano double octic. For $m = 2$, $X_4 = (2^5) \subset \mathbb{P}^9$ is a smooth Calabi--Yau fourfold ($h^{4,0} = 1$, $h^{3,1} = 151$, $h^{2,2}_{\mathrm{prim}} = 651$, $b_{4,\mathrm{prim}} = 955$) and $Y_{10} \to \mathbb{P}^4$ is a singular terminal Gorenstein Calabi--Yau fourfold. For $m \ge 3$, $X_{2m} \subset \mathbb{P}^{2m+5}$ is a smooth Fano $2m$-fold whose middle cohomology has coniveau $m - 2$ and Hodge level $4$.

### 1.1 Literature Positioning

Because our construction touches a classical circle of quadric-bundle comparison theorems, we state precisely what is already established in the literature and what is proved here.

1. **Nagel [1] (2024):** For any *regular* quadric bundle $f \colon \mathcal{X} \to \mathbb{P}^r$ of relative dimension $n$ (meaning every rank stratum $\Delta_c = \{\operatorname{corank} M \ge c\}$ has the expected codimension $\binom{c+1}{2}$ and is smooth away from $\Delta_{c+1}$), Nagel uses the BBDG decomposition theorem and intersection cohomology to prove that the spinor correspondence induces an isomorphism $\Gamma_{i,\#} \colon \mathrm{IH}^{r-i}_{\mathrm{var}}(Z_i) \xrightarrow{\sim} H^{n-r}_{\mathrm{var}}(X)$ (Theorems 5.1, 5.2, and 5.3) and deduces the generalized Hodge conjecture $\mathrm{GHC}(X, n-r, r-i)$ (Corollary 5.5). However, Nagel's explicit smooth-resolution analysis is carried out only for $r = 3$ (four quadrics, double solids with isolated ordinary double points; [1, §5.4, Theorem 5.7]). For non-regular bundles, [1, Remark 5.6] notes that $\Gamma_{i,\#}$ fails to be surjective on diagonal intersections of three or four quadrics (citing Terasoma [2]), while the introduction of [1] separately mentions an earlier unpublished habilitation thesis analyzing surjectivity and injectivity via the Leray spectral sequence (not publicly available for primary-text inspection).
2. **Terasoma [2] (1988):** In [2, §4.4, Examples 3 and 4], Terasoma computes the cokernel of the correspondence solely for *diagonal* complete intersections of three quadrics in $\mathbb{P}^{2m+1}$ (hyperplane arrangements in $\mathbb{P}^2$) and four quadrics in $\mathbb{P}^{2m}$ (hyperplane arrangements in $\mathbb{P}^3$), and proves generic surjectivity for general complete intersections by specialization to diagonal systems [2, §4.5, Theorem 4.5.2], without constructing a smooth resolution of $Y_N$ for five quadrics or treating non-diagonal isolated corank-four strata.
3. **Kang [3] (2007), Cheng--Olander [4] (2026), and Laterveer [5] (2022):** Kang [3, §2] assumes $\Delta$ is smooth (which fails for $\ge 4$ quadrics). Cheng--Olander [4, Theorem A] require the étale ruling double cover $\widetilde{S}_2 \to S_2$ over the corank-two locus to split (which fails on every smooth five-quadrics system with $H^0(C^{(1)}, \chi) = 0$) and obtain a twisted derived category on a non-projective algebraic space. Laterveer [5] treats intersections of three quadrics (smooth double-plane surfaces).
4. **Artin--Mumford [6] (1972) and Beauville [7] (1986):** The local exceptional divisor over each isolated corank-four point is the smooth blowup of the $10$-nodal Artin--Mumford quartic symmetroid double solid [6]. For smooth regular complete intersections $X_{2m} = (2^5) \subset \mathbb{P}^{2m+5}$, Beauville [7, Theorem 4] gives $\mathrm{Mon}^\circ(X_{2m}) = \mathrm{SO}(b_{\mathrm{prim}}(X_{2m}))$; for $m = 2$, we also provide a self-contained classification-free proof of $\mathrm{SO}(955)$ alongside the non-regular $\mathrm{SO}(954)$ theorem.

**Core contributions of this paper.** Our flagship contribution (Theorem A) breaks Nagel's regularity hypothesis for five quadrics ($N = 2m + 6$, all $m \ge 1$): we construct the canonical smooth two-blowup fourfold $\widetilde{Y}_N \to B_2$ for arbitrary smooth five-quadrics systems with $r \ge 0$ ordinary isolated corank-four points (the maximum corank compatible with smoothness of $X_{2m}$, Lemma 2.1), prove uniformly via adjunction and the Józefiak resolution that the étale ruling double cover satisfies $H^0(C^{(1)}, \chi) = 0$ unconditionally for all $r \le m + 1$ (and for arbitrary $r \ge 0$ under the $2$-jet interpolation condition $H^1(\mathbb{P}^4, \mathcal{I}_{\{y_1,\dots,y_r\}}^3(3m+4)) = 0$; Proposition 2.3), prove unconditional Artin--Mumford vanishing $H^*(\widetilde{E}_{y_i}, \mathbb{Q})^- = 0$, and give — under $H^0(C^{(1)}, \chi) = 0$ — a completely elementary, BBDG-free normalized polarized isometry and **geometric Chow-level exact orthogonal cokernel splitting** decomposing $H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q})$ into the spinor image of $H^4(\widetilde{Y}_N, \mathbb{Q})^-(2-m)$ plus the $r$-dimensional algebraic span of explicit degree-$16$ $(2^4) \subset \mathbb{P}^{m+4}$ cycles $\delta_1, \dots, \delta_r$. As applications, we prove full symplectic curve monodromy $\mathrm{Mon}^\circ(C_N) = \mathrm{Sp}(2g(C_N))$ on the regular family for all $m \ge 1$ (Theorem B, removing the $b \le 3$ restriction on mixed powers $X_t^a \times \widetilde{Y}_t^b$), establish classification-free $\mathrm{Mon}^\circ = \mathrm{SO}(954)$ on the $145$-modulus non-regular corank-four Calabi--Yau fourfold stratum (Theorem C, overcoming the $145 < 151$ first-order tangent shortfall via two bidegree-$(2,4)$ Cayley IVHS rank checks), and certify explicit height-one integral $\mathbb{Q}$-witnesses for every regime with zero floating-point arithmetic (Theorem D).

### 1.2 Main Definitions and Theorems

**Definition 1.1 (Ordinary isolated corank-four five-quadrics system).** Let $m \ge 1$ and $N = 2m + 6$. A linear system $M(y) = \sum_{a=0}^4 y_a M_a$ of five symmetric $N \times N$ matrices on $\mathbb{P}^4_y$ defining a smooth complete intersection $X_{2m} = Q_0 \cap \dots \cap Q_4 \subset \mathbb{P}^{2m+5}$ is called an *ordinary isolated corank-four system* with $r \ge 0$ corank-four points $y_1, \dots, y_r \in \mathbb{P}^4$ if:
1. $M(y)$ has corank $4$ at $y_1, \dots, y_r$, no points of exact corank $3$ anywhere on $\mathbb{P}^4$, and corank $\le 2$ on $\mathbb{P}^4 \setminus \{y_1, \dots, y_r\}$;
2. at each $y_i$, with vertex $\Pi_i = \mathbb{P}(\ker M(y_i)) \cong \mathbb{P}^3$ and complementary hyperplane $\mathbb{P}^3_{y'} \cong \mathbb{P}(T_{y_i}\mathbb{P}^4)$, the restricted linear web of $4 \times 4$ symmetric matrices $B_i(y') = M(y')|_{\ker M(y_i)}$ is *regular*: its determinant defines a quartic symmetroid $S_{4,i} = \{\det B_i = 0\} \subset \mathbb{P}^3$ whose singular scheme is a reduced set $\Sigma_{10,i}$ of $10$ ordinary double points where $\operatorname{rank} B_i = 2$, $B_i$ has rank $\ge 2$ everywhere on $\mathbb{P}^3$, and $X_{2m} \cap \Pi_i = \emptyset$;
3. away from $\{y_1, \dots, y_r\}$, the corank-two locus $C^\circ = C \setminus \{y_1, \dots, y_r\}$ is smooth of codimension $3$ and the linear system is transverse to the universal corank-two stratum $D_{N-2}^\circ$ at every $y \in C^\circ$ (equivalently, $T_y\mathbb{P}^4 \twoheadrightarrow S^2(\ker M(y)^\vee)$ is surjective).

When $r = 0$, Definition 1.1 recovers Nagel's regularity condition [1] for five quadrics. For $r \ge 1$, the points $y_i$ are not transverse to the universal corank-four stratum $D_{N-4}$ (which has codimension $\binom{5}{2} = 10 > 4$); regularity of the tangent symmetroid $S_{4,i}$ is the exact geometric replacement.

Over the smooth locus $C^\circ$, the two rulings of the rank-$(N-2)$ quadrics form a finite étale double cover $\widetilde{C}^\circ \to C^\circ$, which extends across the smooth normalization $C^{(1)} \to C$ (obtained by blowing up $\{y_1, \dots, y_r\}$; Proposition 2.2) to a finite étale double cover $\widetilde{C}^{(1)} \to C^{(1)}$ with associated rank-$1$ local system $\chi$ of order $2$ on $C^{(1)}$.

---

**Theorem A (Canonical Two-Blowup Resolution, Artin--Mumford Vanishing, and BBDG-Free Chow-Level Cokernel Splitting).** *Let $X_{2m} = (2^5) \subset \mathbb{P}^{2m+5}$ ($m \ge 1$, $N = 2m + 6$) be an ordinary isolated corank-four system over $\mathbb{C}$ with $r \ge 0$ corank-four points $y_1, \dots, y_r \in \mathbb{P}^4$ (Definition 1.1), and assume $H^0(C^{(1)}, \chi) = 0$ (i.e., the ruling double cover $\widetilde{C}^{(1)} \to C^{(1)}$ is nontrivial on every connected component of $C^{(1)}$; by Proposition 2.3, this holds unconditionally for all $m \ge 1$ and all $r \le m + 1$ — in particular for every regular $r = 0$ and every single-corank-four $r = 1$ system — and for arbitrary $r \ge 0$ if and only if $H^1(\mathbb{P}^4, \mathcal{I}_{\{y_1,\dots,y_r\}}^3(3m+4)) = 0$).*

1. **Smooth two-blowup fourfold and invariants.** *Let $B_1 = \operatorname{Bl}_{\{y_1,\dots,y_r\}}(\mathbb{P}^4)$ with exceptional divisors $P_i \cong \mathbb{P}^3$. The strict transform $C^{(1)} \subset B_1$ of $C$ is smooth, meets each $P_i$ transversely at the $10$ nodes $\Sigma_{10,i}$, and has nonplanar singularity invariant $\delta(C, y_i) = 15$, hence $p_a(C^{(1)}) = p_a(C_{\mathrm{reg}}) - 15r$ (when $C^{(1)}$ is connected: $g = 295 - 15r$, $\chi_{\mathrm{top}}(\widetilde{Y}_8) = -918 + 62r$, $h^{2,2}(\widetilde{Y}_8) = 194$ at $m=1$; $g = 826 - 15r$, $\chi_{\mathrm{top}}(\widetilde{Y}_{10}) = -2340 + 62r$, $h^{2,2}(\widetilde{Y}_{10}) = 654$ at $m=2$). On $B_2 = \operatorname{Bl}_{C^{(1)}}(B_1)$, the strict transform $\widetilde{\Delta}_N$ of $\Delta_N$ is smooth and even, and the double cover $\pi \colon \widetilde{Y}_N \to B_2$ branched along $\widetilde{\Delta}_N$ is a smooth projective fourfold with canonical class*
   $$K_{\widetilde{Y}_N} = (m - 2)\widetilde{H} + E_{C^{(1)}} + \sum_{i=1}^r \widetilde{E}_{y_i}.$$
   *For $m = 1$, $\widetilde{Y}_8$ is uniruled (while $K_{\widetilde{Y}_8}$ is not anti-ample). For $m = 2$ and every $r \ge 0$, $\kappa(\widetilde{Y}_{10}) = 0$, $Y_{10}$ admits no analytic or algebraic-space small resolution, $X_4$ is not birational to $\widetilde{Y}_{10}$, and $D^b(X_4) \not\simeq D^b(\widetilde{Y}_{10})$.*

2. **Artin--Mumford vanishing and exact $\mathbb{F}_q$ splitting.** *Each exceptional threefold $\widetilde{E}_{y_i}$ (smooth blowup of the $10$-nodal quartic symmetroid double solid over $P_i$) satisfies $H^j(\widetilde{E}_{y_i}, \mathbb{Q})^- = 0$ for all $j = 0, \dots, 6$. For any finite field $\mathbb{F}_q$ of good odd characteristic (with $\mathcal{A}_{c=4}$ the rank-$r$ Artin representation attached to the discriminant quadratic characters of $\{y_1, \dots, y_r\}$),*
   $$\#X_{2m}(\mathbb{F}_q) - \#\mathbb{P}^{2m}(\mathbb{F}_q) = q^{m-2}\bigl(\#\widetilde{Y}_N(\mathbb{F}_q) - \#B_2(\mathbb{F}_q)\bigr) + q^m \operatorname{Tr}\bigl(\mathrm{Frob}_q \big| \mathcal{A}_{c=4}\bigr).$$
   *Consequently $H^k(\widetilde{Y}_N, \mathbb{Q})^- = 0$ for all $k \neq 4$ and $\dim_{\mathbb{Q}} H^4(\widetilde{Y}_N, \mathbb{Q})^- = b_{\mathrm{prim}}(X_{2m}) - r$.*

3. **Elementary BBDG-free normalized isometry and Chow-level cokernel splitting.** *There is an explicit global algebraic Plücker spinor correspondence $Z_{m+2} \in \mathrm{CH}^{m+2}(X_{2m} \times \widetilde{Y}_N)_{\mathbb{Q}}$ satisfying*
   $$\bigl\langle Z_{m+2,*}(\alpha), Z_{m+2,*}(\beta) \bigr\rangle_{X_{2m}} = (-1)^m d_{m+3}^2 \langle \alpha, \beta \rangle_{\widetilde{Y}_N} \qquad \forall\,\alpha, \beta \in H^4(\widetilde{Y}_N, \mathbb{Q})^-,$$
   *where $d_{r_0} = 2^{\binom{r_0}{2}} \binom{r_0}{2}! \prod_{k=1}^{r_0-1} \frac{(k-1)!}{(2k-1)!}$ ($d_4 = 128$, $d_5 = 12{,}288$, $d_6 = 9{,}371{,}648$). Over $\mathbb{C}$, for each $i = 1, \dots, r$, pulling back the difference of the two maximal isotropic $m$-plane classes along the degree-$16$ projection $\rho_i \colon X_{2m} \to Q_{2m,i} \subset \mathbb{P}^{2m+1}$ yields an algebraic class $\delta_i = [S_{i,+}] - [S_{i,-}] \in H^{m,m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q})$ represented by twin smooth degree-$16$ complete intersections $(2^4) \subset \mathbb{P}^{m+4}$. These satisfy $\langle \delta_i, \delta_j \rangle_{X_{2m}} = 32(-1)^m \delta_{ij}$ unconditionally for all $i, j$ and $[U \times S_{i,+}]_{\mathcal{Q}_U} = [U \times S_{i,-}]_{\mathcal{Q}_U}$ in $\mathrm{CH}^{m+4}(\mathcal{Q}_U)$, giving the exact orthogonal algebraic decomposition*
   $$H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q}) = \frac{1}{d_{m+3}} Z_{m+2,*}\!\bigl(H^4(\widetilde{Y}_N, \mathbb{Q})^-(2-m)\bigr) \;\stackrel{\perp}{\oplus}\; \bigoplus_{i=1}^r \mathbb{Q}\,\delta_i,$$
   *with explicit geometric Tate Chow projectors $\pi_{\delta_i} = \frac{(-1)^m}{32}(\delta_i \times \delta_i) \in \mathrm{CH}^{2m}(X_{2m,\mathbb{C}} \times X_{2m,\mathbb{C}})_{\mathbb{Q}}$. When the system is defined over a subfield $k \subset \mathbb{C}$, for each $y_i$ with residue field $k_i = k(y_i)$ the ruling components of $Q_{2m,i}$ are defined over $K_i = k_i(\sqrt{(-1)^{m+1} D_{N-4}(y_i)})$ (individual isotropic planes $\Lambda_{i,\pm}$ and smooth representatives $S_{i,\pm}$ exist over $\bar{k}$, and over $k_i$ whenever $Q_{2m,i}$ is split; rational cycle representatives of $\delta_i$ descend to $K_i$ via corestriction), and the $\mathrm{Gal}(\bar{k}/k)$-invariant projector $\pi_{\mathrm{c4}} = \sum_{i=1}^r \pi_{\delta_i} \in \mathrm{CH}^{2m}(X_{2m} \times X_{2m})_{\mathbb{Q}}$ splits off the corresponding rank-$r$ Artin--Tate Chow summand over $k$.*

---

**Theorem B (Full Symplectic Curve Monodromy and Unrestricted-$b$ Mixed-Power HC on the Regular Family).** *Let $m \ge 1$, $N = 2m + 6$, and let $\mathcal{U}_{\mathrm{reg}}$ be the smooth moduli family of regular five-quadrics complete intersections ($r = 0$).*
1. *The connected algebraic monodromy group of the smooth corank-two curve family $C_N \to \mathcal{U}_{\mathrm{reg}}$ equals the full symplectic group:*
   $$\mathrm{Mon}^\circ\bigl(C_N / \mathcal{U}_{\mathrm{reg}}\bigr) = \mathrm{Sp}\bigl(2g(C_N)\bigr), \qquad g(C_N) = \frac{(N-3)(N-2)(3N^2+5N+4)}{24}.$$
2. *Combined with $\mathrm{Mon}^\circ(X_{2m} / \mathcal{U}_{\mathrm{reg}}) = \mathrm{SO}(b_{\mathrm{prim}}(X_{2m}))$ (Beauville [7, Theorem 4], also proved classification-free at $m = 2$ in Section 5), the joint generic derived Mumford--Tate group is $\mathrm{SO}(b_{\mathrm{prim}}(X_{2m})) \times \mathrm{Sp}(2g(C_N))$. Consequently, at every jointly Hodge-generic fiber $t \in \mathcal{U}_{\mathrm{reg}}$, the rational Hodge conjecture holds unconditionally on $X_t^a \times \widetilde{Y}_t^b$ for **all** $a, b \ge 0$ with $a + b \le b_{\mathrm{prim}}(X_{2m}) - 1$ (explicitly: $a + b \le 252$ at $m = 1$, $a + b \le 954$ at $m = 2$, $a + b \le 2552$ at $m = 3$), removing any separate bound on $b$. Moreover, for $m = 2$, the rational Hodge conjecture holds on $X_t^a \times \widetilde{Y}_t^\varepsilon \times V$ for $\varepsilon \in \{0, 1\}$, $a + \varepsilon \le 954$, and any smooth projective variety $V$ satisfying the rational Hodge conjecture whose derived Mumford--Tate group satisfies Deligne's adjoint-weight condition SV1 (requiring $H^{\mathrm{odd}}(V, \mathbb{Q}) = 0$ when $\varepsilon = 1$).*

*(Remark: for $m = 1$, $\mathrm{HC}(\widetilde{Y}_8)$ individually already follows from uniruledness of $\widetilde{Y}_8$; we do not claim all-member $\mathrm{HC}(X_2 \times \widetilde{Y}_8)$.)*

---

**Theorem C (Classification-Free $\mathrm{SO}(954)$ Monodromy and Generic Mixed-Power HC on the $145$-Modulus Non-Regular Corank-Four CY4 Stratum).** *Fix $m = 2$ ($N = 10$), $y_0 = [1:0:0:0:0] \in \mathbb{P}^4$, and the split rank-$6$ quadric $Q_0(x) = 2(x_4 x_5 + x_6 x_7 + x_8 x_9)$, and let $\widetilde{\mathcal{X}}_{c=4} \subset \mathbb{A}^{220}$ be the nonempty smooth irreducible open parameter space of ordinary single-corank-four systems $(Q_0, Q_1, Q_2, Q_3, Q_4)$ (whose moduli image has dimension $145$ inside the $151$-dimensional moduli of Calabi--Yau fourfolds $(2^5) \subset \mathbb{P}^9$).*
1. *For every $t \in \widetilde{\mathcal{X}}_{c=4}$, the normalized corank-two curve $C^{(1)}_t$ is smooth and geometrically connected of genus $811$, and its étale ruling double cover $\widetilde{C}^{(1)}_t \to C^{(1)}_t$ is geometrically connected ($H^0(C^{(1)}_t, \chi) = 0$).*
2. *Let $T_t = (\mathbb{Q}h^2 \oplus \mathbb{Q}\delta_1)^\perp \subset H^4(X_t, \mathbb{Q})$ ($\dim T_t = 954$). Then $\operatorname{End}_{\mathrm{IVHS}}(T_{t_0,\mathbb{C}}) = \mathbb{C}$ at a certified integral witness $t_0 \in \widetilde{\mathcal{X}}_{c=4}(\mathbb{Q})$, the complex representation $T_{\mathbb{C}}$ is irreducible under connected monodromy on every finite étale cover of $\widetilde{\mathcal{X}}_{c=4}$, and pairing with a certified boundary single-ODP witness $X_4^0$ inside the fixed-$Q_0$ family proves without algebraic-group classification that*
   $$\mathrm{Mon}^\circ\bigl(\widetilde{\mathcal{X}}_{c=4}\big|_{\delta_1^\perp}\bigr) = \mathrm{MT}^{\mathrm{der}}_{\mathrm{gen}}(T_t) = \mathrm{SO}(954).$$
3. *At every very general $t \in \widetilde{\mathcal{X}}_{c=4}$, $\operatorname{Hdg}^4(X_t, \mathbb{Q}) = \mathbb{Q}h^2 \oplus \mathbb{Q}\delta_1$ has rank $2$, and the rational Hodge conjecture holds unconditionally on $X_t^a \times \widetilde{Y}_t^b$ for all $a \ge 0$ and $0 \le b \le 3$ with $a + b \le 953$ (and on $X_t^a \times \widetilde{Y}_t^\varepsilon \times V$ for $\varepsilon \in \{0, 1\}$, $a + \varepsilon \le 953$, and any SV1 variety $V$ satisfying HC, with $H^{\mathrm{odd}}(V, \mathbb{Q}) = 0$ if $\varepsilon = 1$).*

---

**Theorem D (Exact Zero-Float Certified Integral $\mathbb{Q}$-Witnesses).** *All geometric, arithmetic, connectedness, nodal, and modular IVHS inputs to Theorems A--C are realized by explicit height-one ($\{-1, 0, 1\}$) integral symmetric matrix quintuples certified using exact rational, finite-field (`python-flint`), and projective Gröbner-basis (`Singular 4.3.2`) arithmetic with zero floating-point operations: regular witnesses at $N = 8, 10$, a regular single-ODP witness at $N = 10$, smooth ordinary corank-four witnesses at $N = 8, 10$ (including exact $\mathbb{F}_3$ Artin--Mumford and global point-count splittings and Frobenius transitivity and $7$-cycle primitivity on $\Sigma_{10}$), Cayley Jacobian-ring bidegree-$(2,4)$ rank certificates ($\dim(R_1^2) = 651$, $\dim(V_{145}^2) = \dim(V_{145}\cdot R_1) = 650$, $\operatorname{rank} L_{v_0} = 151$) over both $\mathbb{F}_{1009}$ and $\mathbb{F}_{1013}$, and a corank-four boundary single-ODP witness at $N = 10$ with $\nabla Q_4(x_*) = 0$ and nondegenerate $5 \times 5$ tangent Hessian (exact integral determinant $256$).*

---

### 1.3 Claim Ledger and Scope Boundaries

**Table 1 (Claim ledger and explicit scope boundaries).**

| Regime | Proved Result | Primary Source / Basis | Explicit Scope Boundary |
|---|---|---|---|
| Regular systems ($r = 0$), all $m \ge 1$ | BBDG-free normalized isometry $(-1)^m d_{m+3}^2$ (Thm. A); $\mathrm{Mon}^\circ(C_N) = \mathrm{Sp}(2g(C_N))$ (Thm. B) | Proved here; regular $\mathrm{IH}$ isomorphism & GHC already in Nagel [1] | Algebraic Zariski closure $\mathrm{Sp}(2g)$, not integral monodromy; cohomological isometry (not Chow-motive isomorphism) |
| Regular $m = 1, 2, 3$, jointly Hodge-generic | Unconditional $\mathrm{HC}(X_t^a \times \widetilde{Y}_t^b)$ for all $a+b \le b_{\mathrm{prim}} - 1$ ($252, 954, 2552$) | Thms. A & B + Beauville [7] (+ classification-free $\mathrm{SO}(955)$ at $m=2$) | Jointly Hodge-generic fibers only; no all-member $X_2 \times \widetilde{Y}_8$ claim; $\mathrm{HC}(\widetilde{Y}_8)$ alone already from uniruledness |
| Ordinary isolated corank-four ($r \ge 1$), all $m \ge 1$ | Two-blowup model $\widetilde{Y}_N$, $H^0(C^{(1)}, \chi) = 0$ for all $r \le m + 1$ (Prop. 2.3), $H^*(\widetilde{E}_{y_i})^- = 0$, exact Chow-level cokernel splitting by $\delta_1, \dots, \delta_r$ (Thm. A) | Proved here strictly beyond [1, 2] | Unconditional for all $r \le m + 1$ (including all $r = 0, 1, 2$ for every $m \ge 1$); for $r \ge m + 2$, requires $H^0(C^{(1)}, \chi) = 0$ (equivalently $H^1(\mathbb{P}^4, \mathcal{I}_{\{y_1,\dots,y_r\}}^3(3m+4)) = 0$); Tate projectors $\pi_{\delta_i}$ split geometrically in Chow (and $\sum \pi_{\delta_i}$ splits the Artin--Tate summand over a base field $k$), complementary Chow motive not claimed |
| Corank-four CY4 ($r = 1, m = 2$, $145$ moduli) | $g(C^{(1)}) = 811$, $H^0(C^{(1)}, \chi) = 0$, $\mathrm{Mon}^\circ|_{\delta_1^\perp} = \mathrm{SO}(954)$, generic $\mathrm{HC}(X_t^a \times \widetilde{Y}_t^b)$ for $0 \le b \le 3$, $a + b \le 953$ (Thm. C) | Proved here + certified witnesses (Thm. D) | $0 \le b \le 3$ is the range proved here (symplectic monodromy of the non-regular genus-$811$ curve family is open); SV1 adjoint separation only |

---

## 2. Two-Blowup Resolution $\widetilde{Y}_N \to B_2$, Local Geometry, and Non-Birationality

### 2.1 Sharp Corank Bound

**Lemma 2.1 (Maximum corank compatible with smoothness).** *If $X_{2m} = Q_0 \cap \dots \cap Q_4 \subset \mathbb{P}^{2m+5}$ ($m \ge 1$) is smooth, then $\operatorname{corank} M(y) \le 4$ for every $y \in \mathbb{P}^4$.*

*Proof.* Set $c = \operatorname{corank} M(y)$ and $\Pi_y = \mathbb{P}(\ker M(y)) \cong \mathbb{P}^{c-1} \subset \mathbb{P}^{2m+5}$. Completing $Q_y$ to a basis of $\operatorname{span}(Q_0, \dots, Q_4)$ by four quadrics $Q'_1, \dots, Q'_4$, the intersection $\Pi_y \cap X_{2m}$ is cut out inside $\mathbb{P}^{c-1}$ by four quadrics. If $c \ge 5$, then $c - 1 \ge 4$, so Bézout's theorem forces $\Pi_y \cap X_{2m} \neq \emptyset$. Any $x \in \Pi_y \cap X_{2m}$ satisfies $\sum_{a=0}^4 y_a \nabla Q_a(x) = 2 M(y) x = 0$, contradicting smoothness of $X_{2m}$. $\square$

### 2.2 Canonical Two-Blowup Model and Exact Invariants

**Proposition 2.2 (Local coordinates, nonplanar genus drop $\delta = 15$, and smooth model $\widetilde{Y}_N$).** *Let $M(y)$ be an ordinary isolated corank-four system with $r \ge 0$ corank-four points $y_1, \dots, y_r \in \mathbb{P}^4$ (Definition 1.1).*
1. *Let $\beta_1 \colon B_1 = \operatorname{Bl}_{\{y_1,\dots,y_r\}}(\mathbb{P}^4) \to \mathbb{P}^4$ with exceptional divisors $P_i \cong \mathbb{P}^3$. At every point $p \in \Sigma_{10,i} \subset P_i$, there exist analytic (or étale-local) coordinates $(u, a, b, c)$ on $B_1$ in which $P_i = \{u = 0\}$, the strict transform $C^{(1)}$ of $C$ is smooth and given by $\{a = b = c = 0\}$, and the strict transform $\Delta^{(1)}$ of $\Delta_N$ has local equation $ac - b^2 = 0$.*
2. *Each corank-four point $y_i$ is a nonplanar ordinary $10$-fold point of $C$ with tangent cone $V(I_3(B_i)) \subset \mathbb{P}^3$ having Hilbert function $(1, 4, 10, 10, \dots)$ and singularity invariant $\delta(C, y_i) = 15$. Thus*
   $$p_a\bigl(C^{(1)}\bigr) = p_a(C_{\mathrm{reg}}) - 15r, \qquad p_a(C_{\mathrm{reg}}) = \frac{(N-3)(N-2)(3N^2+5N+4)}{24}.$$
3. *Let $\beta_2 \colon B_2 = \operatorname{Bl}_{C^{(1)}}(B_1) \to B_1$ with exceptional divisor $F$. The strict transform $\widetilde{\Delta}_N \subset B_2$ of $\Delta^{(1)}$ is smooth, meets each strict transform $\widetilde{P}_i = \operatorname{Bl}_{\Sigma_{10,i}}(P_i)$ transversely, and lies in $|2L|$ where $L = (m + 3)H - 2\sum_{i=1}^r \widetilde{P}_i - F$. The double cover $\pi \colon \widetilde{Y}_N \to B_2$ branched along $\widetilde{\Delta}_N$ is a smooth projective fourfold with canonical class*
   $$K_{\widetilde{Y}_N} = (m - 2)\widetilde{H} + E_{C^{(1)}} + \sum_{i=1}^r \widetilde{E}_{y_i},$$
   *where $\widetilde{H} = \pi^* H$, $E_{C^{(1)}} = \pi^* F$, and $\widetilde{E}_{y_i} = \pi^* \widetilde{P}_i$.*

*Proof.*
1. Choose coordinates near $y_i = [1:0:0:0:0]$ in which $M(y_i) = \operatorname{diag}(0_4, A_0)$ with $A_0$ invertible of size $(N-4) \times (N-4)$ and $D_{N-4}(y_i) = \det A_0 \neq 0$. Writing $M(1, y') = \begin{pmatrix} B_i(y') & C_i(y') \\ C_i(y')^T & A_0 + A_1(y') \end{pmatrix}$ in affine coordinates $y' = (y_1, y_2, y_3, y_4)$, the Schur complement of $A_0 + A_1(y')$ is the analytic $4 \times 4$ symmetric matrix
   $$S(y') = B_i(y') - C_i(y') \bigl(A_0 + A_1(y')\bigr)^{-1} C_i(y')^T = B_i(y') + O(|y'|^2),$$
   and $\det M(1, y') = \det(A_0 + A_1(y')) \det S(y')$. On $B_1 = \operatorname{Bl}_{y_i}(\mathbb{P}^4)$, introduce blowup coordinates $y' = u \cdot \bar{y}'$ where $u = 0$ defines $P_i \cong \mathbb{P}^3_{\bar{y}'}$. Dividing $S(u\bar{y}')$ by $u$ yields a regular $4 \times 4$ symmetric matrix $\widetilde{S}(u, \bar{y}') = B_i(\bar{y}') + u R(u, \bar{y}')$ satisfying $\det M = u^4 \det(A_0 + u A_1(\bar{y}')) \det \widetilde{S}(u, \bar{y}')$. Hence $\Delta^{(1)}$ is cut out locally by $\det \widetilde{S}(u, \bar{y}') = 0$, meeting $P_i = \{u = 0\}$ in the quartic symmetroid $S_{4,i} = \{\det B_i = 0\}$.

   At a point $p \in \Sigma_{10,i} \subset P_i$, $\operatorname{rank} B_i(p) = 2$ by Definition 1.1(2). Taking a $2 \times 2$ Schur complement of $\widetilde{S}(u, \bar{y}')$ near $p$ yields an invertible $2 \times 2$ block of determinant $D_2(p) + O(u, \bar{y}' - p)$ and a $2 \times 2$ symmetric residual matrix $\begin{pmatrix} a & b \\ b & c \end{pmatrix}$ whose entries vanish at $(0, p)$ and define $C^{(1)} = \{a = b = c = 0\}$ locally, with $\det \widetilde{S} = (D_2(p) + \dots)(ac - b^2)$. Because $p$ is an ordinary double point of $S_{4,i} = \{\det B_i = 0\} \subset P_i$, the quadratic form $ac - b^2$ on $T_p P_i \cong \mathbb{C}^3$ has rank $3$, which forces the differentials $da|_{P_i}, db|_{P_i}, dc|_{P_i}$ to be linearly independent at $p$. Therefore $(u, a, b, c)$ is a regular system of local parameters on $B_1$ at $p$ in which $P_i = \{u = 0\}$, $C^{(1)} = \{a = b = c = 0\}$ is smooth and meets $P_i$ transversely at $p$, and $\Delta^{(1)} = \{ac - b^2 = 0\}$. Away from $P_i$, $C^{(1)} \setminus \bigcup P_i \cong C^\circ$ is smooth by Definition 1.1(3).

2. The tangent cone of $C$ at $y_i$ is the cone over $\Sigma_{10,i} = V(I_3(B_i)) \subset \mathbb{P}^3$. Because $I_3(B_i)$ has the expected codimension $3$ in $\mathbb{P}^3$, the Józefiak resolution [8] of $\mathcal{O}_{\Sigma_{10,i}}$ reads
   $$0 \longrightarrow \mathcal{O}_{\mathbb{P}^3}(-5)^6 \longrightarrow \mathcal{O}_{\mathbb{P}^3}(-4)^{15} \longrightarrow \mathcal{O}_{\mathbb{P}^3}(-3)^{10} \longrightarrow \mathcal{O}_{\mathbb{P}^3} \longrightarrow \mathcal{O}_{\Sigma_{10,i}} \longrightarrow 0.$$
   Its Hilbert series is
   $$\frac{1 - 10t^3 + 15t^4 - 6t^5}{(1 - t)^4} = \frac{1 + 3t + 6t^2}{1 - t} = 1 + 4t + 10t^2 + 10t^3 + \dots,$$
   so the Hilbert function of the tangent cone is $(1, 4, 10, 10, \dots)$: the $10$ tangent lines impose independent conditions on quadrics in $\mathbb{P}^3$. Because $\beta_1$ separates the $10$ smooth branches at $y_i$, the filtration by powers of the maximal ideal $\mathfrak{m}_{C,y_i}$ in $\widetilde{\mathcal{O}}_{C,y_i} / \mathcal{O}_{C,y_i}$ has successive graded dimensions $10 - 1 = 9$ (degree $0$), $10 - 4 = 6$ (degree $1$), and $0$ in every degree $\ge 2$ (higher-order terms do not change the length since quadratic initial forms already interpolate independently on all $10$ branches). Therefore $\delta(C, y_i) = (10 - 1) + (10 - 4) = 15$ (in contrast to the planar tenfold-point value $\binom{10}{2} = 45$, which does not apply in embedding dimension $4$). Since $C \subset \mathbb{P}^4$ has codimension $3$, the Józefiak resolution [8] of $I_{N-1}(M)$ on $\mathbb{P}^4$ gives the Hilbert polynomial
   $$P_C(t) = \binom{t+4}{4} - \binom{N+1}{2}\binom{t-N+5}{4} + (N^2-1)\binom{t-N+4}{4} - \binom{N}{2}\binom{t-N+3}{4} = \frac{N(N^2-1)}{6}\,t - \frac{(N-3)(N-2)(3N^2+5N+4) - 24}{24},$$
   whence $p_a(C) = p_a(C_{\mathrm{reg}}) = \frac{(N-3)(N-2)(3N^2+5N+4)}{24}$ and $p_a(C^{(1)}) = p_a(C) - \sum_{i=1}^r \delta(C, y_i) = p_a(C_{\mathrm{reg}}) - 15r$.

3. On $B_2 = \operatorname{Bl}_{C^{(1)}}(B_1)$, in the local coordinates $(u, a, b, c)$ at $p \in \Sigma_{10,i}$, blowing up $\{a = b = c = 0\}$ resolves the ordinary cone $\{ac - b^2 = 0\}$ to the smooth hypersurface $\widetilde{\Delta}_N$, which meets both $F$ and $\widetilde{P}_i$ transversely (in fact $F \cap \widetilde{P}_i = \bigsqcup_{p \in \Sigma_{10,i}} \mathbb{P}^2_p$ and $\widetilde{\Delta}_N \cap F \cap \widetilde{P}_i$ is a smooth conic in each $\mathbb{P}^2_p$). Away from $\bigcup \widetilde{P}_i$, $\Delta_N$ has a transverse $A_1$-singularity along $C^\circ$ (Definition 1.1(3)), resolved by $\beta_2$. Since $\Delta^{(1)} \sim (2m + 6)H - 4\sum P_i$ has multiplicity $2$ along $C^{(1)}$, $\widetilde{\Delta}_N \sim 2L$ with $L = (m + 3)H - 2\sum \widetilde{P}_i - F$. Thus the double cover $\pi \colon \widetilde{Y}_N \to B_2$ branched along $\widetilde{\Delta}_N$ is smooth and projective. Since $K_{B_1} = -5H + 3\sum P_i$ and $C^{(1)} \subset B_1$ has codimension $3$,
   $$K_{B_2} = -5H + 3\sum_{i=1}^r \widetilde{P}_i + 2F, \qquad K_{B_2} + L = (m - 2)H + \sum_{i=1}^r \widetilde{P}_i + F.$$
   Pulling back along $\pi$ yields $K_{\widetilde{Y}_N} = \pi^*(K_{B_2} + L) = (m - 2)\widetilde{H} + E_{C^{(1)}} + \sum_{i=1}^r \widetilde{E}_{y_i}$. Note that each $\widetilde{E}_{y_i} \to \widetilde{P}_i$ is the double cover of $\operatorname{Bl}_{\Sigma_{10,i}}(\mathbb{P}^3)$ branched along the smooth strict transform of $S_{4,i}$, i.e., the smooth blowup of the $10$-nodal Artin--Mumford quartic symmetroid double solid [6]. $\square$

**Table 2 (Exact invariants of the five-quadrics tower for connected $C^{(1)}$ and $r \ge 0$ corank-four points).**

| $m$ | $N$ | $X_{2m}$ | $b_{\mathrm{prim}}(X_{2m})$ | $h^{m,m}_{\mathrm{prim}}(X_{2m})$ | $\deg(C_N)$ | $g(C^{(1)})$ | $h^{4,0}(\widetilde{Y}_N)$ | $h^{2,2}(\widetilde{Y}_N)$ | $\chi_{\mathrm{top}}(\widetilde{Y}_N)$ |
|---|---|---|---|---|---|---|---|---|---|
| $1$ | $8$ | $(2^5) \subset \mathbb{P}^7$ ($p_g=31$) | $253$ | $191$ | $84$ | $295 - 15r$ | $0$ | $194$ | $-918 + 62r$ |
| $2$ | $10$ | $(2^5) \subset \mathbb{P}^9$ (CY4) | $955$ | $651$ | $165$ | $826 - 15r$ | $1$ | $654$ | $-2340 + 62r$ |
| $3$ | $12$ | $(2^5) \subset \mathbb{P}^{11}$ (Fano 6-fold) | $2553$ | $1651$ | $286$ | $1860 - 15r$ | $5$ | $1654$ | $-4878 + 62r$ |

*(Derivation of $h^{2,2}$ and $\chi_{\mathrm{top}}$ assuming Theorem A(2): $H^*(B_2, \mathbb{Q})$ has Betti numbers $b_0=b_8=1$, $b_1=b_7=0$, $b_2=b_6=2+r$, $b_3=b_5=2g(C^{(1)})$, and $b_4 = (1+r)+1+1 = 3+r$ by the codimension-$3$ blowup formula on $B_2 \to B_1$, giving $\chi(B_2) = 9 + 3r - 4g(C^{(1)}) = 9 - 4p_a(C_{\mathrm{reg}}) + 63r$. Adding $\dim H^4(\widetilde{Y}_N)^- = b_{\mathrm{prim}}(X_{2m}) - r$ yields $\chi_{\mathrm{top}}(\widetilde{Y}_N) = \chi(B_2) + b_{\mathrm{prim}}(X_{2m}) - r = 9 - 4p_a(C_{\mathrm{reg}}) + b_{\mathrm{prim}}(X_{2m}) + 62r$ and $h^{2,2}(\widetilde{Y}_N) = (3+r) + (h^{m,m}_{\mathrm{prim}}(X_{2m}) - r) = h^{m,m}_{\mathrm{prim}}(X_{2m}) + 3$, independent of $r$. Also $h^{4,0}(\widetilde{Y}_N) = h^0(B_2, K_{B_2} + L) = h^0(\mathbb{P}^4, \mathcal{O}(m-2)) = \binom{m+2}{4}$, matching $h^{m+2,m-2}(X_{2m})$ for all $m \ge 1$.)*

### 2.3 Uniform Nontriviality of the Étale Ruling Double Cover

**Proposition 2.3 (Uniform vanishing $H^0(C^{(1)}, \chi) = 0$).** *Let $M(y)$ be an ordinary isolated corank-four five-quadrics system over $\mathbb{C}$ ($m \ge 1$, $N = 2m + 6$) with $r \ge 0$ corank-four points $y_1, \dots, y_r \in \mathbb{P}^4$ (Definition 1.1), and let $\mathcal{L}_\chi \in \operatorname{Pic}(C^{(1)})[2]$ be the $2$-torsion line bundle associated to the étale ruling double cover $\pi_{\widetilde{C}} \colon \widetilde{C}^{(1)} \to C^{(1)}$ (so $\pi_{\widetilde{C},*}\mathcal{O}_{\widetilde{C}^{(1)}} \cong \mathcal{O}_{C^{(1)}} \oplus \mathcal{L}_\chi$ and $H^0(C^{(1)}, \chi) = 0 \iff H^0(C^{(1)}, \mathcal{L}_\chi) = 0$).*
1. *On the smooth projective curve $C^{(1)} \subset B_1$, there is a canonical isomorphism*
   $$\omega_{C^{(1)}} \cong \mathcal{L}_\chi \otimes \mathcal{O}_{C^{(1)}}\!\left((3m + 4)H - 3\sum_{i=1}^r P_i\right),$$
   *and hence*
   $$H^0(C^{(1)}, \mathcal{L}_\chi)^\vee \cong H^1\!\left(C^{(1)}, \mathcal{O}_{C^{(1)}}\!\left((3m + 4)H - 3\sum_{i=1}^r P_i\right)\right) \cong \operatorname{coker}\!\left(H^0\bigl(\mathbb{P}^4, \mathcal{O}_{\mathbb{P}^4}(3m + 4)\bigr) \longrightarrow \bigoplus_{i=1}^r \mathcal{O}_{\mathbb{P}^4, y_i} / \mathfrak{m}_{\mathbb{P}^4, y_i}^3\right).$$
2. *In particular, $H^0(C^{(1)}, \chi) = 0$ holds **unconditionally** for every $m \ge 1$ and every $r \le m + 1$ (hence for every regular system $r = 0$, every $r = 1$ system, and every $r = 2$ system, for all $m \ge 1$), and for arbitrary $r \ge 0$ if and only if $H^1\bigl(\mathbb{P}^4, \mathcal{I}_{\{y_1,\dots,y_r\}}^3(3m + 4)\bigr) = 0$.*

*Proof.*
1. Write $V = \mathbb{C}^N$ and view the pullback of $M$ on $B_1$ as a symmetric map $M \colon V \otimes \mathcal{O}_{B_1} \to V^\vee \otimes \mathcal{O}_{B_1}(H)$. Over $C^\circ = C^{(1)} \setminus \bigcup_{i=1}^r P_i$, $\ker(M|_{C^\circ})$ is a rank-$2$ vector subbundle of $V \otimes \mathcal{O}_{C^\circ}$; because $C^{(1)}$ is a smooth curve, it extends uniquely to a saturated rank-$2$ subbundle $K^{(1)} \subset V \otimes \mathcal{O}_{C^{(1)}}$ (near each $p \in \Sigma_{10,i} = C^{(1)} \cap P_i$, in the local Schur-complement block congruence $M \sim \operatorname{diag}(A_0 + u A_1, u \widetilde{S})$ of Proposition 2.2(1), $K^{(1)} = \ker(\widetilde{S}|_{C^{(1)}})$ has constant rank $2$ because $\operatorname{rank} B_i(p) = 2$). Put $E^{(1)} := (V \otimes \mathcal{O}_{C^{(1)}}) / K^{(1)}$ (rank $N - 2 = 2m + 4$), so $\det(E^{(1)})^\vee \cong \det(K^{(1)})$.

   Because $M$ is symmetric and annihilates $K^{(1)}$ on $C^{(1)}$, $M|_{C^{(1)}}$ descends to a symmetric homomorphism $\overline{M} \colon E^{(1)} \to (E^{(1)})^\vee \otimes \mathcal{O}_{C^{(1)}}(H)$ that is an isomorphism on $C^\circ$ and locally takes the form $\operatorname{diag}(A_0 + u A_1, u \overline{S}_2)$ near each $p \in \Sigma_{10,i}$, where $u$ is a local uniformizer of $C^{(1)}$ cutting out $P_i$ and both $A_0 + u A_1$ (rank $N - 4$) and $\overline{S}_2$ (rank $2$) are invertible. Hence $\det(\overline{M})$ vanishes to exact order $2$ at every $p \in \Sigma_{10,i}$, so $(-1)^{m+2}\det(\overline{M})$ defines an isomorphism $\mathcal{L}_\chi^{\otimes 2} \xrightarrow{\sim} \mathcal{O}_{C^{(1)}}$ where
   $$\mathcal{L}_\chi := \det(E^{(1)})^\vee \otimes \mathcal{O}_{C^{(1)}}\!\left((m + 2)H - \sum_{i=1}^r P_i\right) \cong \det(K^{(1)}) \otimes \mathcal{O}_{C^{(1)}}\!\left((m + 2)H - \sum_{i=1}^r P_i\right).$$
   Over $C^\circ$, the finite étale ruling cover $\widetilde{C}^\circ \to C^\circ$ of the smooth rank-$2(m+2)$ quadric bundle $(E^{(1)}|_{C^\circ}, \overline{M})$ is the spectrum of the even Clifford center $\mathcal{O}_{C^\circ} \oplus (\det(E^{(1)}) \otimes \mathcal{O}_{C^\circ}(-(m+2)H))$ with multiplication $(-1)^{m+2}\det(\overline{M})$. Dividing the local generator by $u$ near each $p \in \Sigma_{10,i}$ yields a local generator of $\mathcal{L}_\chi^\vee \cong \mathcal{L}_\chi$ whose square is the unit $(-1)^{m+2}\det(A_0 + u A_1)\det(\overline{S}_2) \in \mathcal{O}_{C^{(1)},p}^\times$. Thus $\operatorname{Spec}_{C^{(1)}}(\mathcal{O}_{C^{(1)}} \oplus \mathcal{L}_\chi^\vee)$ is a smooth finite étale double cover of $C^{(1)}$ extending $\widetilde{C}^\circ \to C^\circ$, hence coincides with $\widetilde{C}^{(1)} \to C^{(1)}$, identifying $\mathcal{L}_\chi$ as its $2$-torsion line bundle.

   Next, for local lifts $\tilde{v}, \tilde{w} \in V \otimes \mathcal{O}_{B_1}$ of sections $v, w$ of $K^{(1)}$, the function $M(\tilde{v}, \tilde{w})$ lies in $\mathcal{I}_{C^{(1)}}(H)$ and its class modulo $\mathcal{I}_{C^{(1)}}^2(H)$ depends only on $v, w$ (since $M(\tilde{w}) \in \mathcal{I}_{C^{(1)}} \cdot (V^\vee \otimes \mathcal{O}_{B_1}(H))$, shifting $\tilde{v}$ by $\mathcal{I}_{C^{(1)}}$ changes $M(\tilde{v}, \tilde{w})$ inside $\mathcal{I}_{C^{(1)}}^2(H)$). This yields a global bundle map $\psi_M \colon \operatorname{Sym}^2(K^{(1)}) \otimes \mathcal{O}_{C^{(1)}}(-H) \to \mathcal{I}_{C^{(1)}}/\mathcal{I}_{C^{(1)}}^2 = N_{C^{(1)}/B_1}^\vee$. By Definition 1.1(3), $\psi_M$ is an isomorphism on $C^\circ$. Near $p \in \Sigma_{10,i}$, in the local coordinates $(u, a, b, c)$ of Proposition 2.2(1) ($P_i = \{u = 0\}$, $C^{(1)} = \{a = b = c = 0\}$), the symmetric block of $M$ on $K^{(1)}$ is $u\begin{pmatrix} a & b \\ b & c \end{pmatrix}$, whose entries map to $ua, ub, uc$ in the free module $\mathcal{I}_{C^{(1)}}/\mathcal{I}_{C^{(1)}}^2 = \mathcal{O}_{C^{(1)}}a \oplus \mathcal{O}_{C^{(1)}}b \oplus \mathcal{O}_{C^{(1)}}c$. Therefore $\psi_M$ maps isomorphically onto $N_{C^{(1)}/B_1}^\vee \otimes \mathcal{O}_{C^{(1)}}(-\sum_{i=1}^r P_i)$, and dualizing gives
   $$N_{C^{(1)}/B_1} \cong \operatorname{Sym}^2\!\bigl((K^{(1)})^\vee\bigr) \otimes \mathcal{O}_{C^{(1)}}\!\left(H - \sum_{i=1}^r P_i\right).$$
   Using $\det(\operatorname{Sym}^2(K^{(1)})^\vee) \cong (\det (K^{(1)})^\vee)^{\otimes 3}$ and $\omega_{B_1} \cong \mathcal{O}_{B_1}(-5H + 3\sum_{i=1}^r P_i)$, adjunction on $B_1$ yields
   $$\omega_{C^{(1)}} \cong \omega_{B_1}|_{C^{(1)}} \otimes \det(N_{C^{(1)}/B_1}) \cong \bigl(\det(K^{(1)})^\vee\bigr)^{\otimes 3} \otimes \mathcal{O}_{C^{(1)}}(-2H).$$
   Substituting $\det(K^{(1)})^\vee \cong \mathcal{L}_\chi^{-1} \otimes \mathcal{O}_{C^{(1)}}((m+2)H - \sum_{i=1}^r P_i)$ and $\mathcal{L}_\chi^{-3} \cong \mathcal{L}_\chi$ establishes $\omega_{C^{(1)}} \cong \mathcal{L}_\chi \otimes \mathcal{O}_{C^{(1)}}((3m + 4)H - 3\sum_{i=1}^r P_i)$. By Serre duality on the smooth curve $C^{(1)}$,
   $$H^0(C^{(1)}, \mathcal{L}_\chi)^\vee \cong H^0\!\left(C^{(1)}, \omega_{C^{(1)}}\!\left(-(3m + 4)H + 3\sum_{i=1}^r P_i\right)\right)^\vee \cong H^1\!\left(C^{(1)}, \mathcal{O}_{C^{(1)}}\!\left((3m + 4)H - 3\sum_{i=1}^r P_i\right)\right).$$

   Let $\nu := \beta_1|_{C^{(1)}} \colon C^{(1)} \to C$ be the finite normalization morphism ($R^1\nu_* = 0$). Because $I_{N-1}(M) \subset \mathcal{O}_{\mathbb{P}^4}$ has the generic grade $3 = \binom{2+1}{2}$, Józefiak's complex [8]
   $$0 \longrightarrow \mathcal{O}_{\mathbb{P}^4}(-(N+1))^{\binom{N}{2}} \longrightarrow \mathcal{O}_{\mathbb{P}^4}(-N)^{N^2 - 1} \longrightarrow \mathcal{O}_{\mathbb{P}^4}(-(N-1))^{\binom{N+1}{2}} \longrightarrow \mathcal{O}_{\mathbb{P}^4} \longrightarrow \mathcal{O}_{\mathbb{P}^4}/I_{N-1}(M) \longrightarrow 0$$
   is exact, so $\mathcal{O}_{\mathbb{P}^4}/I_{N-1}(M)$ is Cohen--Macaulay of pure dimension $1$ (no embedded points) and generically smooth (on $C^\circ$), hence reduced and equal to $\mathcal{O}_C$. At each corank-four point $y_i$, Proposition 2.2(2) showed that the graded pieces $\mathfrak{m}_{C, y_i}^k / \mathfrak{m}_{C, y_i}^{k+1}$ surject onto $H^0(\Sigma_{10,i}, \mathcal{O}_{\Sigma_{10,i}}(k)) \cong \mathbb{C}^{10}$ for every $k \ge 2$; passing to completions and using faithful flatness of $\mathcal{O}_{C,y_i} \to \widehat{\mathcal{O}}_{C,y_i}$ gives $(\nu_*\mathcal{O}_{C^{(1)}}(-3P_i))_{y_i} = \mathfrak{m}_{C, y_i}^3$. Moreover, every $(N-1) \times (N-1)$ minor of $M$ vanishes to order $\ge 3$ at $y_i$, so $I_{C, y_i} \subseteq \mathfrak{m}_{\mathbb{P}^4, y_i}^3$ and hence $\mathcal{O}_{C, y_i}/\mathfrak{m}_{C, y_i}^3 \cong \mathcal{O}_{\mathbb{P}^4, y_i}/\mathfrak{m}_{\mathbb{P}^4, y_i}^3$. Twisting the resulting short exact sequence on $C$ by $3m + 4$ gives
   $$0 \longrightarrow \nu_*\mathcal{O}_{C^{(1)}}\!\left((3m + 4)H - 3\sum_{i=1}^r P_i\right) \longrightarrow \mathcal{O}_C(3m + 4) \longrightarrow \bigoplus_{i=1}^r \mathcal{O}_{\mathbb{P}^4, y_i}/\mathfrak{m}_{\mathbb{P}^4, y_i}^3 \longrightarrow 0.$$
   Twisting the Józefiak resolution of $\mathcal{O}_C$ on $\mathbb{P}^4$ by $k = 3m + 4$ (with $N = 2m + 6$), the lowest line-bundle twist is $k - (N + 1) = m - 3 \ge -2 > -4$ for every $m \ge 1$. Since $H^q(\mathbb{P}^4, \mathcal{O}_{\mathbb{P}^4}(d)) = 0$ for all $1 \le q \le 3$ (all $d \in \mathbb{Z}$) and for $q = 4$, $d \ge -4$, breaking the resolution into short exact sequences yields $H^1(\mathbb{P}^4, \mathcal{I}_C(3m + 4)) = H^2(\mathbb{P}^4, \mathcal{I}_C(3m + 4)) = 0$, hence both $H^1(C, \mathcal{O}_C(3m + 4)) = 0$ and surjectivity of $H^0(\mathbb{P}^4, \mathcal{O}_{\mathbb{P}^4}(3m + 4)) \twoheadrightarrow H^0(C, \mathcal{O}_C(3m + 4))$. The long exact sequence in cohomology then gives the claimed cokernel isomorphism.

2. By (1), $H^0(C^{(1)}, \chi) = 0$ is equivalent to surjectivity of $H^0(\mathbb{P}^4, \mathcal{O}_{\mathbb{P}^4}(3m + 4)) \to \bigoplus_{i=1}^r \mathcal{O}_{\mathbb{P}^4, y_i}/\mathfrak{m}_{\mathbb{P}^4, y_i}^3$, i.e., $H^1(\mathbb{P}^4, \mathcal{I}_{\{y_1,\dots,y_r\}}^3(3m + 4)) = 0$. For $r = 0$ this is vacuous. For $1 \le r \le m + 1$ and each $i \in \{1, \dots, r\}$, choose linear forms $L_{ij} \in H^0(\mathbb{P}^4, \mathcal{O}_{\mathbb{P}^4}(1))$ ($j \neq i$) vanishing at $y_j$ and nonvanishing at $y_i$; then $P_i := \prod_{j \neq i} L_{ij}^3$ has degree $3(r - 1)$, lies in $\mathfrak{m}_{\mathbb{P}^4, y_j}^3$ for all $j \neq i$, and is a unit in $\mathcal{O}_{\mathbb{P}^4, y_i}/\mathfrak{m}_{\mathbb{P}^4, y_i}^3$. Since $(3m + 4) - 3(r - 1) = 3(m + 1 - r) + 4 \ge 4 \ge 2$, multiplying $P_i$ by homogeneous polynomials of degree $3m + 4 - 3(r - 1)$ realizes every $2$-jet at $y_i$ while vanishing in $\mathfrak{m}_{\mathbb{P}^4, y_j}^3$ for all $j \neq i$, proving surjectivity unconditionally. $\square$

### 2.4 Uniruledness ($m = 1$) and Strict Non-Birationality / Non-Derived-Equivalence ($m = 2$)

**Proposition 2.4.** *Under the hypotheses of Theorem A:*
1. *For $m = 1$, $\widetilde{Y}_8$ is uniruled (while $-K_{\widetilde{Y}_8} = \widetilde{H} - E_{C^{(1)}} - \sum \widetilde{E}_{y_i}$ is not ample; singular $Y_8$ is terminal Fano). Consequently $\mathrm{HC}(\widetilde{Y}_8)$ holds unconditionally by Bloch--Srinivas [9].*
2. *For $m = 2$ and every $r \ge 0$, $Y_{10}$ admits no analytic (or algebraic-space) small resolution, $X_4$ is strictly not birational to $\widetilde{Y}_{10}$, and $D^b(X_4) \not\simeq D^b(\widetilde{Y}_{10})$.*

*Proof.*
1. For a general line $\ell \subset \mathbb{P}^4$ disjoint from $C$ and $\{y_1, \dots, y_r\}$, its preimage $\widetilde{\ell} = \pi^{-1}(\ell) \subset \widetilde{Y}_8$ is a smooth covering curve avoiding $E_{C^{(1)}} \cup \bigcup \widetilde{E}_{y_i}$ and satisfying $K_{\widetilde{Y}_8} \cdot \widetilde{\ell} = (-\widetilde{H}) \cdot \widetilde{\ell} = -2 < 0$. By Miyaoka--Mori [10], $\widetilde{Y}_8$ is uniruled, so $\mathrm{CH}_0(\widetilde{Y}_8)$ is supported on a threefold and Bloch--Srinivas [9] implies $\mathrm{HC}(\widetilde{Y}_8)$ (since $H^4(\widetilde{Y}_8)$ has Hodge level $\le 2$).
2. Let $m = 2$ and $r \ge 0$.
   - *No analytic small resolution:* Restricting any putative analytic or algebraic-space small resolution $\sigma \colon Y^+ \to Y_{10}$ to the open locus $Y_{10}^\circ = Y_{10} \setminus \pi_0^{-1}(\{y_1, \dots, y_r\})$, where $\mathrm{Sing}(Y_{10}^\circ) = C^\circ$ is a smooth transverse $A_1$-curve, replaces $C^\circ$ by a $\mathbb{P}^1$-bundle $Z^{+,\circ} \to C^\circ$. Blowing up $Z^{+,\circ}$ inside $Y^{+,\circ}$ recovers $\widetilde{Y}_{10}^\circ$ equipped with a distinguished ruling on the quadric bundle $E_{C^\circ} \to C^\circ$, splitting the finite étale double cover $\widetilde{C}^\circ \to C^\circ$. By normality of the smooth curve $C^{(1)}$, this section extends to a splitting of $\widetilde{C}^{(1)} \to C^{(1)}$, contradicting $H^0(C^{(1)}, \chi) = 0$.
   - *Strict non-birationality:* Since $K_{\widetilde{Y}_{10}} = E_{C^{(1)}} + \sum_{i=1}^r \widetilde{E}_{y_i}$ has strictly positive discrepancy $+1$ along every exceptional divisor of $\widetilde{Y}_{10} \to Y_{10}$, the singular fourfold $Y_{10}$ is terminal Gorenstein with $K_{Y_{10}} \sim 0$. Suppose $\phi \colon X_4 \dashrightarrow Y_{10}$ is a birational map, and choose a common smooth resolution $p \colon W \to X_4$, $q \colon W \to Y_{10}$. Both $X_4$ and $Y_{10}$ are terminal with trivial canonical class, so $K_W = \sum a_i E_i = \sum b_j F_j$ with all $a_i, b_j > 0$ supported on $\mathrm{Exc}(p)$ and $\mathrm{Exc}(q)$ respectively. Since $h^0(W, K_W) = 1$, the two effective divisors coincide identically, so $\phi$ is an isomorphism in codimension $1$ (Kollár--Mori [11, Theorem 3.52(2)]). Thus $\operatorname{Cl}(Y_{10}) \cong \operatorname{Cl}(X_4) = \operatorname{Pic}(X_4) = \mathbb{Z}[H_X]$. Since $H_Y = \pi_0^*\mathcal{O}_{\mathbb{P}^4}(1)$ is ample Cartier on $Y_{10}$, its strict transform is $\phi^* H_Y = k H_X$ for some integer $k \ge 1$. Reflexivity across codimension $\ge 2$ gives an isomorphism of graded section rings $\bigoplus_{n \ge 0} H^0(Y_{10}, n H_Y) \xrightarrow{\sim} \bigoplus_{n \ge 0} H^0(X_4, n k H_X)$, which yields a double contradiction: taking $\operatorname{Proj}$ extends $\phi$ to an isomorphism $X_4 \xrightarrow{\sim} Y_{10}$ (impossible since $X_4$ is smooth and $Y_{10}$ is singular along $C$), and already in degree $1$, $h^0(Y_{10}, H_Y) = 5 < 10 = h^0(X_4, H_X) \le h^0(X_4, k H_X)$.
   - *Strict non-derived-equivalence:* The Serre functor of $X_4$ satisfies $S_{X_4}[-4] \cong \mathrm{id}$, whereas $S_{\widetilde{Y}_{10}}[-4] = (\cdot \otimes \mathcal{O}_{\widetilde{Y}_{10}}(K_{\widetilde{Y}_{10}}))$ is nontrivial because $K_{\widetilde{Y}_{10}} = E_{C^{(1)}} + \sum_{i=1}^r \widetilde{E}_{y_i} \neq 0$ in $\operatorname{Pic}(\widetilde{Y}_{10})$. Since any exact equivalence commutes with Serre functors, $D^b(X_4) \not\simeq D^b(\widetilde{Y}_{10})$. $\square$

---

## 3. Artin--Mumford Vanishing and Elementary BBDG-Free Chow-Level Cokernel Splitting (Proof of Theorem A)

### 3.1 Rank-Stratified Gauss Sums, Artin--Mumford Vanishing, and $\mathbb{F}_q$ Splitting

**Proposition 3.1.** *Under Definition 1.1:*
1. *For every $i = 1, \dots, r$ and every degree $j = 0, \dots, 6$, $H^j(\widetilde{E}_{y_i}, \mathbb{Q})^- = 0$.*
2. *For every finite field $\mathbb{F}_q$ of good odd characteristic (so the integral model retains Definition 1.1 over $\overline{\mathbb{F}}_q$),*
   $$\#X_{2m}(\mathbb{F}_q) - \#\mathbb{P}^{2m}(\mathbb{F}_q) = q^{m-2}\bigl(\#\widetilde{Y}_N(\mathbb{F}_q) - \#B_2(\mathbb{F}_q)\bigr) + q^m \operatorname{Tr}\bigl(\mathrm{Frob}_q \big| \mathcal{A}_{c=4}\bigr),$$
   *where $\mathcal{A}_{c=4}$ is the rank-$r$ Artin representation on the geometric corank-four locus whose Frobenius trace reduces to $\sum_{i=1}^r \chi_q((-1)^{m+1} D_{N-4}(y_i))$ whenever all $y_i$ are $\mathbb{F}_q$-rational.*
3. *Consequently $H^k(\widetilde{Y}_N, \mathbb{Q})^- = 0$ for all $k \neq 4$ and $\dim_{\mathbb{Q}} H^4(\widetilde{Y}_N, \mathbb{Q})^- = b_{\mathrm{prim}}(X_{2m}) - r$.*

*Proof.* Spread the smooth projective varieties $X_{2m}, B_2, \widetilde{Y}_N, \widetilde{E}_{y_i}$ out over a finitely generated $\mathbb{Z}[\frac{1}{2}]$-algebra $R \subset \mathbb{C}$, and reduce modulo a maximal ideal with finite residue field $\mathbb{F}_q$ of odd characteristic $p$ (and after a finite extension if needed for (1), assume $y_i \in \mathbb{P}^4(\mathbb{F}_q)$). Fix a nontrivial additive character $\psi \colon \mathbb{F}_q \to \mathbb{C}^\times$ and let $\chi_q \colon \mathbb{F}_q^\times \to \{\pm 1\}$ be the quadratic character, with quadratic Gauss sum $G(\chi_q, \psi) = \sum_{t \in \mathbb{F}_q^\times} \chi_q(t)\psi(t)$ satisfying $G(\chi_q, \psi)^2 = \chi_q(-1) q$. Diagonalizing any symmetric $d \times d$ matrix $A$ over $\mathbb{F}_q$ of even rank $2s$ and invertible $2s \times 2s$ restriction determinant $D_{2s}(A) \in \mathbb{F}_q^\times$ yields
$$\sum_{x \in \mathbb{F}_q^d} \psi\bigl(x^T A x\bigr) = q^{d - 2s} \chi_q\bigl(D_{2s}(A)\bigr) G(\chi_q, \psi)^{2s} = q^{d-s} \chi_q\bigl((-1)^s D_{2s}(A)\bigr),$$
while an odd-rank sum scales by $\chi_q(\lambda)$ when $A$ is replaced by $\lambda A$ and therefore vanishes after summing over $\lambda \in \mathbb{F}_q^\times$.

1. **Artin--Mumford cancellation on $\widetilde{E}_{y_i}$.** Let $B_i(y') = \sum_{a=1}^4 y'_a B_{i,a}$ be the regular $4 \times 4$ symmetric linear web on $\mathbb{P}^3_{y'}$ at $y_i$. Because $X_{2m} \cap \Pi_i = \emptyset$, the four quadrics $x^T B_{i,a} x = 0$ have no common nonzero solution in $\mathbb{F}_q^4$, so the affine point count in $\mathbb{F}_q^4$ of their common zero locus is $1$ (the origin). Evaluating that point count by additive character sums over $y' \in \mathbb{F}_q^4$ gives
   $$q^4 = \sum_{y' \in \mathbb{F}_q^4} \sum_{x \in \mathbb{F}_q^4} \psi\bigl(x^T B_i(y') x\bigr) = q^4 + (q - 1) \sum_{[y'] \in \mathbb{P}^3(\mathbb{F}_q)} \sum_{\substack{\text{even rank } 2s \\ \operatorname{rank} B_i(y') = 2s}} q^{4 - s} \chi_q\bigl((-1)^s D_{2s}(B_i(y'))\bigr).$$
   Because $\operatorname{rank} B_i(y') \ge 2$ everywhere on $\mathbb{P}^3$ (Definition 1.1(2)), the only even ranks are $2s = 4$ (for $[y'] \notin S_{4,i}$) and $2s = 2$ (for $[y'] \in \Sigma_{10,i}$). Subtracting $q^4$ and dividing by $(q - 1) q^2$ yields the exact identity
   $$A_q + q B_q = 0, \qquad A_q := \sum_{[y'] \in \mathbb{P}^3(\mathbb{F}_q) \setminus S_{4,i}} \chi_q\bigl(\det B_i(y')\bigr), \qquad B_q := \sum_{p \in \Sigma_{10,i}(\mathbb{F}_q)} \chi_q\bigl(-D_2(p)\bigr).$$
   Now compare the point counts of the smooth double cover $\widetilde{E}_{y_i} \to \widetilde{P}_i = \operatorname{Bl}_{\Sigma_{10,i}}(\mathbb{P}^3)$, whose equation over $P_i \setminus \Sigma_{10,i}$ is $w^2 = c_i \det B_i(y')$ with $c_i := (-1)^{m+3} D_{N-4}(y_i) = (-1)^{m+1} D_{N-4}(y_i)$. Over each $[y'] \in \mathbb{P}^3(\mathbb{F}_q) \setminus S_{4,i}$, the fiber excess $\#\pi^{-1}(y') - 1$ is $\chi_q(c_i \det B_i(y')) = \chi_q(c_i)\chi_q(\det B_i(y'))$; over $S_{4,i} \setminus \Sigma_{10,i}$ (branch locus), the excess is $0$. Over each node $p \in \Sigma_{10,i}(\mathbb{F}_q)$, the blowup fiber in $\widetilde{P}_i$ is $\mathbb{P}^2$ and the double-cover fiber in $\widetilde{E}_{y_i}$ is the smooth quadric surface $Q_{2,p} \subset \mathbb{P}^3$ cut out by $w^2 - c_i D_2(p)(ac - b^2) = 0$. In the coordinates $(w, a, c, b)$, its $4 \times 4$ symmetric matrix has block form $\operatorname{diag}\bigl(1,\; \begin{pmatrix} 0 & -\tfrac{1}{2} c_i D_2(p) \\ -\tfrac{1}{2} c_i D_2(p) & 0 \end{pmatrix},\; c_i D_2(p)\bigr)$, of determinant $-\tfrac{1}{4}(c_i D_2(p))^3 \equiv -c_i D_2(p) \pmod{(\mathbb{F}_q^\times)^2}$. Hence $Q_{2,p}$ has $(q + 1)^2$ points if $\chi_q(-c_i D_2(p)) = +1$ and $q^2 + 1$ points if $\chi_q(-c_i D_2(p)) = -1$, so its fiber excess over $\#\mathbb{P}^2(\mathbb{F}_q) = q^2 + q + 1$ is
   $$\#Q_{2,p}(\mathbb{F}_q) - (q^2 + q + 1) = q\,\chi_q\bigl(-c_i D_2(p)\bigr) = \chi_q(c_i) \cdot q\,\chi_q\bigl(-D_2(p)\bigr).$$
   Summing over all points of $\widetilde{P}_i(\mathbb{F}_q)$ gives
   $$\#\widetilde{E}_{y_i}(\mathbb{F}_q) - \#\widetilde{P}_i(\mathbb{F}_q) = \chi_q(c_i)\bigl(A_q + q B_q\bigr) = 0$$
   for every finite extension $\mathbb{F}_{q^k}$ ($k \ge 1$). By the Grothendieck--Lefschetz trace formula, $\sum_{j=0}^6 (-1)^j \operatorname{Tr}(\mathrm{Frob}_q^k \mid H^j_{\text{ét}}(\widetilde{E}_{y_i,\overline{\mathbb{F}}_p}, \mathbb{Q}_\ell)^-) = 0$ for all $k \ge 1$. Since $\widetilde{E}_{y_i}$ is smooth and projective, Deligne's Weil purity theorem [12, 13] guarantees that the eigenvalues of $\mathrm{Frob}_q$ on $H^j$ have absolute value $q^{j/2}$, so no cancellation can occur between distinct degrees $j$. Hence $H^j(\widetilde{E}_{y_i}, \mathbb{Q})^- = 0$ for all $j = 0, \dots, 6$. *(This rational vanishing does not rule out Artin--Mumford integral $2$-torsion in $H^3(\widetilde{E}_{y_i}, \mathbb{Z})$ [6].)*

2. **Global $\mathbb{F}_q$ splitting.** Repeating the affine character-sum count for $X_{2m} \subset \mathbb{P}^{2m+5}$ over $\mathbb{F}_q$ yields
   $$\#X_{2m}(\mathbb{F}_q) - \#\mathbb{P}^{2m}(\mathbb{F}_q) = \sum_{\substack{[y] \in \mathbb{P}^4(\mathbb{F}_q) \\ \operatorname{rank} M(y) = 2s}} q^{N - 5 - s} \chi_q\bigl((-1)^s D_{2s}(M(y))\bigr).$$
   Since $N = 2m + 6$, the even-rank terms are:
   - $2s = N = 2m + 6$ ($y \notin \Delta_N$): $q^{m-2} \chi_q((-1)^{m+3} \det M(y))$, matching $q^{m-2}(\#\pi^{-1}(y) - 1)$;
   - $2s = N - 2 = 2m + 4$ ($y \in C^\circ(\mathbb{F}_q)$): $q^{m-1} \chi_q((-1)^{m+2} D_{N-2}(y))$, matching $q^{m-2}$ times the quadric-surface fiber excess $q \chi_q(-(-1)^{m+3} D_{N-2}(y)) = q \chi_q((-1)^{m+2} D_{N-2}(y))$ on $E_{C^{(1)}} \to F$;
   - $2s = N - 4 = 2m + 2$ ($y_i \in \{y_1, \dots, y_r\}(\mathbb{F}_q)$): $q^m \chi_q((-1)^{m+1} D_{N-4}(y_i))$, while the corresponding geometric fiber excess $\#\widetilde{E}_{y_i}(\mathbb{F}_q) - \#\widetilde{P}_i(\mathbb{F}_q)$ vanishes identically by (1) (and similarly over any non-rational Frobenius orbit of corank-four points, the sum of local terms equals $q^m \operatorname{Tr}(\mathrm{Frob}_q \mid \mathcal{A}_{c=4})$ while the total exceptional fiber excess vanishes).
   Summing over $\mathbb{P}^4(\mathbb{F}_q)$ gives the displayed identity.

3. **Concentration in degree $4$.** By the Lefschetz hyperplane theorem, $H^k(X_{2m}, \mathbb{Q}) = H^k(\mathbb{P}^{2m}, \mathbb{Q})$ for all $k \neq 2m$, so $\#X_{2m}(\mathbb{F}_q) - \#\mathbb{P}^{2m}(\mathbb{F}_q) = \operatorname{Tr}(\mathrm{Frob}_q \mid H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q}_\ell))$. Passing to a finite extension $\mathbb{F}_{q_0}$ over which all $y_i$ and their ruling components are rational, $\operatorname{Tr}(\mathrm{Frob}_{q_0}^k \mid \mathcal{A}_{c=4}) = r$, so
   $$\operatorname{Tr}\bigl(\mathrm{Frob}_{q_0}^k \big| H^{2m}_{\mathrm{prim}}(X_{2m})\bigr) - r\, q_0^{mk} = q_0^{(m-2)k} \sum_{j=0}^8 (-1)^j \operatorname{Tr}\bigl(\mathrm{Frob}_{q_0}^k \big| H^j(\widetilde{Y}_N)^-\bigr)$$
   for all $k \ge 1$. By Weil purity [12, 13], the left-hand side has pure weight $2m$ (all Frobenius eigenvalues have modulus $q_0^{mk}$), whereas the $j$-th term on the right-hand side has pure weight $2(m-2) + j$. Thus every $j \neq 4$ vanishes identically ($H^j(\widetilde{Y}_N, \mathbb{Q})^- = 0$ for $j \neq 4$), and equating eigenvalue multiplicities gives $\dim_{\mathbb{Q}} H^4(\widetilde{Y}_N, \mathbb{Q})^- = b_{\mathrm{prim}}(X_{2m}) - r$. $\square$

### 3.2 Borel--Moore Vanishing, Characteristic-Class Leak Vanishing, and Normalized Spinor Isometry

Set $U := \mathbb{P}^4 \setminus \Delta_N$, $Y_U := \pi^{-1}(U) \subset \widetilde{Y}_N$, $\mathcal{Q}_U := f^{-1}(U) \subset \mathcal{Q}$, and $Z := \widetilde{Y}_N \setminus Y_U = \widetilde{\Delta}_N \cup E_{C^{(1)}} \cup \bigcup_{i=1}^r \widetilde{E}_{y_i}$. Let $r_0 := m + 3 \ge 4$ (so smooth fibers $Q_y$ of $\mathcal{Q}_U \to U$ have dimension $2r_0 - 2 = 2m + 4$).

Let $a \colon \mathcal{F}_U \to Y_U$ be the relative orthogonal Grassmannian bundle parametrizing maximal isotropic $\mathbb{P}^{r_0 - 1}$'s in the smooth quadrics of $\mathcal{Q}_U \to U$ belonging to the ruling selected by $Y_U$ (fiber $\mathrm{OG}_+(r_0, 2r_0)$ of dimension $\binom{r_0}{2}$). Let $\mathcal{S}$ be the tautological rank-$r_0$ isotropic subbundle on $\mathcal{F}_U$ (pulled back from the ambient Grassmannian $\operatorname{Gr}(r_0, N)$), so the Plücker line bundle $\mathcal{O}_{\mathrm{Pl}}(1) = \det(\mathcal{S}^\vee)$ is a **global** algebraic line bundle on $\mathcal{F}_U$ (requiring no spin lift or gerbe), with class $H_{\mathrm{Pl}} = c_1(\mathcal{O}_{\mathrm{Pl}}(1))$. On the universal incidence $\mathcal{I}_U = \{(x, \Lambda, y, w) : x \in \Lambda \subset Q_y\} \subset \mathcal{Q}_U \times_U \mathcal{F}_U$, define the algebraic cycle
$$\Gamma_U := (p_{\mathcal{Q}_U \times Y_U})_* \bigl(p_{\mathcal{F}_U}^* H_{\mathrm{Pl}}^{\binom{r_0}{2}} \cap [\mathcal{I}_U]\bigr) \in \mathrm{CH}_{m+6}(\mathcal{Q}_U \times Y_U)_{\mathbb{Q}}.$$
Taking its closure $\overline{\Gamma} \subset \mathcal{Q} \times \widetilde{Y}_N$, restricting via the codimension-$4$ embedding $j \colon \mathbb{P}^4 \times X_{2m} \hookrightarrow \mathcal{Q}$, and pushing forward along $\mathbb{P}^4 \times X_{2m} \times \widetilde{Y}_N \to X_{2m} \times \widetilde{Y}_N$ yields the global algebraic correspondence
$$Z_{m+2} \in \mathrm{CH}^{m+2}(X_{2m} \times \widetilde{Y}_N)_{\mathbb{Q}}.$$

**Lemma 3.2 (Weyl spinor degree, Borel--Moore and ambient-leak vanishing, and polarized isometry).**
1. *The Plücker degree of $\mathrm{OG}_+(r_0, 2r_0)$ is*
   $$d_{r_0} := \int_{\mathrm{OG}_+(r_0, 2r_0)} H_{\mathrm{Pl}}^{\binom{r_0}{2}} = 2^{\binom{r_0}{2}} \binom{r_0}{2}! \prod_{k=1}^{r_0 - 1} \frac{(k-1)!}{(2k-1)!},$$
   *giving $d_4 = 128$ ($m=1$), $d_5 = 12{,}288$ ($m=2$), $d_6 = 9{,}371{,}648$ ($m=3$).*
2. *Assuming $H^0(C^{(1)}, \chi) = 0$, the local cohomology vanishes: $H^4_Z(\widetilde{Y}_N, \mathbb{Q})^- = 0$. Hence the restriction $r_U \colon H^4(\widetilde{Y}_N, \mathbb{Q})^- \hookrightarrow H^4(Y_U, \mathbb{Q})^-$ is injective and $\iota_{1,!} \colon H^4_c(Y_U, \mathbb{Q})^- \twoheadrightarrow H^4(\widetilde{Y}_N, \mathbb{Q})^-$ is surjective.*
3. *For every $j \in \{0, 1, 2, 3, 4\}$, the ambient pullback $\Gamma_U^*(u^j h^{m+4-j})^- = 0$ in $H^4(Y_U, \mathbb{Q})^-$, where $u = c_1(\mathcal{O}_{\mathbb{P}^4}(1))$ and $h = c_1(\mathcal{O}_{\mathbb{P}^{N-1}}(1))$.*
4. *For all $\alpha, \beta \in H^4(\widetilde{Y}_N, \mathbb{Q})^-$,*
   $$\bigl\langle Z_{m+2,*}(\alpha), Z_{m+2,*}(\beta) \bigr\rangle_{X_{2m}} = (-1)^m d_{m+3}^2 \langle \alpha, \beta \rangle_{\widetilde{Y}_N}.$$

*Proof.*
1. The spinor embedding of $\mathrm{OG}_+(r_0, 2r_0)$ corresponds to the fundamental weight $\omega_{r_0} = (\tfrac{1}{2}, \dots, \tfrac{1}{2})$ of $D_{r_0}$, with $\mathcal{O}_{\mathrm{Pl}}(1) = \mathcal{O}_{\mathrm{spin}}(2)$. Applying the Weyl dimension formula to $V(k\omega_{r_0})$ over the positive roots $e_i \pm e_j$ ($1 \le i < j \le r_0$) gives $\dim V(k\omega_{r_0}) = \prod_{1 \le i < j \le r_0} \frac{k + 2r_0 - i - j}{2r_0 - i - j}$. Multiplying its leading coefficient by $\binom{r_0}{2}!$ and scaling by $2^{\binom{r_0}{2}}$ for $\mathcal{O}_{\mathrm{Pl}}(1) = \mathcal{O}_{\mathrm{spin}}(2)$ produces the displayed formula.

2. By Poincaré--Lefschetz duality on the smooth fourfold $\widetilde{Y}_N$, $H^4_Z(\widetilde{Y}_N, \mathbb{Q})^- \cong H^{\mathrm{BM}}_4(Z, \mathbb{Q})^-$. Set $Z_0 := E_{C^{(1)}} \cup \bigcup_{i=1}^r \widetilde{E}_{y_i}$ and $Z_1 := \widetilde{\Delta}_N$.
   - The smooth quadric bundle $E_{C^{(1)}} \to C^{(1)}$ has ruling involution swapping the two $\mathbb{P}^1$-rulings on each fiber, so $H^2(E_{C^{(1)}}, \mathbb{Q})^- \cong H^0(C^{(1)}, \chi) = 0$ by hypothesis, giving $H^{\mathrm{BM}}_4(E_{C^{(1)}})^- = H^2(E_{C^{(1)}})^-(3) = 0$.
   - By Proposition 3.1(1), $H^{\mathrm{BM}}_4(\widetilde{E}_{y_i})^- = H^2(\widetilde{E}_{y_i})^-(3) = 0$.
   - The pairwise intersections $\widetilde{E}_{y_i} \cap \widetilde{E}_{y_j}$ ($i \neq j$) are empty, and $E_{C^{(1)}} \cap \widetilde{E}_{y_i} = \bigsqcup_{p \in \Sigma_{10,i}} Q_{2,p}$ is a disjoint union of smooth quadric surfaces with $H^{\mathrm{BM}}_3(Q_{2,p})^- = H^1(Q_{2,p})^-(2) = 0$.
   By Mayer--Vietoris, $H^{\mathrm{BM}}_4(Z_0, \mathbb{Q})^- = 0$. Finally, $Z_1 = \widetilde{\Delta}_N$ and $Z_0 \cap Z_1$ are fixed pointwise by the covering involution $\iota_Y$, so their anti-invariant Borel--Moore homology vanishes in every degree. Mayer--Vietoris for $Z = Z_0 \cup Z_1$ gives $H^{\mathrm{BM}}_4(Z, \mathbb{Q})^- = 0$, hence $H^4_Z(\widetilde{Y}_N, \mathbb{Q})^- = 0$. The long exact sequence of the pair $(\widetilde{Y}_N, Y_U)$ yields injectivity of $r_U$, and Poincaré duality on the smooth compact fourfold $\widetilde{Y}_N$ gives surjectivity of $\iota_{1,!} \colon H^4_c(Y_U)^- \twoheadrightarrow H^4(\widetilde{Y}_N)^-$.

3. Because $H_{\mathcal{Q}_U}$ is the restriction of $\mathcal{O}_{\mathbb{P}^{N-1}}(1)$ and $\mathcal{I}_U \to \mathcal{F}_U$ is a $\mathbb{P}^{r_0 - 1}$-bundle ($r_0 = m + 3$), for $j \in \{3, 4\}$ we have $m + 4 - j = r_0 + 1 - j \le r_0 - 2 < r_0 - 1$, so the fiber pushforward of $h^{m+4-j}$ vanishes identically before pushing down to $Y_U$. For $j \in \{0, 1, 2\}$, the Segre pushforward along $\mathcal{I}_U \to \mathcal{F}_U$ gives
   $$\Gamma_U^*(u^j h^{m+4-j}) = u^j \, a_*\!\left(H_{\mathrm{Pl}}^{\binom{r_0}{2}} \, s_{2-j}(\mathcal{S})\right) \in H^4(Y_U, \mathbb{Q}),$$
   where $s_{2-j}(\mathcal{S})$ is the $(2 - j)$-th Segre class of $\mathcal{S}$. Because the symmetric form $M$ on $\mathcal{O}_U^{\oplus 2r_0}$ takes values in the line bundle $\mathcal{O}_U(1)$, the quadric bundle $\mathcal{Q}_U \to U$ has natural structure group $\mathrm{GO}(2r_0)$ (orthogonal similitudes), and pulling back to the ruling double cover $Y_U \to U$ reduces the structure group to the index-$2$ subgroup $\mathrm{GSO}(2r_0) = \{g \in \mathrm{GO}(2r_0) : \det g = \mu(g)^{r_0}\}$. This gives a classifying map $Y_U \to B\mathrm{GSO}(2r_0)$ on which the covering involution $\iota_Y$ acts via the outer involution of $\mathrm{GO}(2r_0) / \mathrm{GSO}(2r_0)$; since $\mathrm{GSO}(2r_0) \subset \mathrm{GL}(2r_0)$ preserves each ruling component $\mathrm{OG}_\pm(r_0, 2r_0)$ and acts canonically on the tautological isotropic subbundle $\mathcal{S}$, the universal class $a_*(H_{\mathrm{Pl}}^{\binom{r_0}{2}} s_{2-j}(\mathcal{S}))$ lies in $H^{4-2j}(B\mathrm{GSO}(2r_0), \mathbb{Q})$. The $\iota_Y$-equivariant central isogeny $\varphi \colon \mathbb{G}_m \times \mathrm{SO}(2r_0) \to \mathrm{GSO}(2r_0)$, $(\lambda, A) \mapsto \lambda A$, has finite kernel $\mu_2 = \{(1, I_{2r_0}), (-1, -I_{2r_0})\}$, so the homotopy fiber $B\mu_2$ of $B\varphi$ is rationally acyclic and $\varphi^*$ induces an $\iota_Y$-equivariant isomorphism
   $$H^*\bigl(B\mathrm{GSO}(2r_0), \mathbb{Q}\bigr) \xrightarrow{\;\sim\;} H^*\bigl(B(\mathbb{G}_m \times \mathrm{SO}(2r_0)), \mathbb{Q}\bigr) = \mathbb{Q}[t, p_1, \dots, p_{r_0 - 1}, e_{2r_0}],$$
   where $t$ and the Pontryagin classes $p_k$ are $\iota_Y$-invariant and the sole $\iota_Y$-anti-invariant generator is the Euler class $e_{2r_0}$ in cohomological degree $2r_0 \ge 8$. Since $4 - 2j \in \{0, 2, 4\} < 8 \le 2r_0$, every anti-invariant class in $H^{4-2j}(B\mathrm{GSO}(2r_0), \mathbb{Q})^-$ vanishes. Pulling back along $Y_U \to B\mathrm{GSO}(2r_0)$ gives $\Gamma_U^*(u^j h^{m+4-j})^- = 0$ for all $j \in \{0, 1, 2, 3, 4\}$.

4. By the Cayley trick (Terasoma [2, §2] and Fulton [14]), the smooth embedding $j \colon \mathbb{P}^4 \times X_{2m} \hookrightarrow \mathcal{Q}$ has normal bundle $N_{\mathbb{P}^4 \times X_{2m} / \mathcal{Q}} \cong \Omega^1_{\mathbb{P}^4}(1) \boxtimes \mathcal{O}_{X_{2m}}(2)$, whose total Chern class is $(1 + 2h)^5 / (1 + u + 2h)$. Expanding in $u$ gives top Chern class $c_4(N) = (-1)^4 u^4 + O(u^3 h) = +u^4 + O(u^3 h)$. Therefore the Cayley map $\Phi_{\mathrm{CT}} := j_* \circ \mathrm{pr}_2^* \colon H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q}) \to H^{2m+8}(\mathcal{Q}, \mathbb{Q})$ satisfies the exact $+1$-isometry
   $$\bigl\langle \Phi_{\mathrm{CT}}(x), \Phi_{\mathrm{CT}}(y) \bigr\rangle_{\mathcal{Q}} = \int_{\mathbb{P}^4 \times X_{2m}} \mathrm{pr}_2^*(x \cup y) \cup c_4(N) = +\int_{X_{2m}} x \cup y = +\langle x, y \rangle_{X_{2m}},$$
   and yields an orthogonal decomposition $H^{2m+8}(\mathcal{Q}, \mathbb{Q}) = \Phi_{\mathrm{CT}}(H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q})) \stackrel{\perp}{\oplus} H^{2m+8}_{\mathrm{amb}}(\mathcal{Q}, \mathbb{Q})$ where $H^{2m+8}_{\mathrm{amb}}(\mathcal{Q}, \mathbb{Q}) = \operatorname{span}\{u^j h^{m+4-j} : 0 \le j \le 4\}$. By (3) and surjectivity of $\iota_{1,!}$, for any $\alpha \in H^4(\widetilde{Y}_N)^-$ and compactly supported lift $\alpha_c \in H^4_c(Y_U)^-$ ($\iota_{1,!}(\alpha_c) = \alpha$), every ambient pairing vanishes: $\langle \overline{\Gamma}_*(\alpha), u^j h^{m+4-j} \rangle_{\mathcal{Q}} = \langle \alpha_c, \Gamma_U^*(u^j h^{m+4-j})^- \rangle_{Y_U} = 0$ for all $j \in \{0, 1, 2, 3, 4\}$. Hence $\overline{\Gamma}_*(\alpha) = \Phi_{\mathrm{CT}}(Z_{m+2,*}(\alpha))$ with zero ambient error.

   Finally, because $\mathbb{P}^4$ is separated, the fiber product $\mathcal{Q}_U \times_U Y_U$ is closed inside $\mathcal{Q}_U \times Y_U$, so the support of $\Gamma_U$ is proper over $Y_U$, and $\overline{\Gamma}_*(\alpha) = \iota_{2,!} \Gamma_{U,*}(\alpha_c)$ where $\iota_2 \colon \mathcal{Q}_U \hookrightarrow \mathcal{Q}$. Pairing via compactly supported cohomology on $\mathcal{Q}_U$ yields
   $$\langle Z_{m+2,*}(\alpha), Z_{m+2,*}(\beta) \rangle_{X_{2m}} = \langle \overline{\Gamma}_*(\alpha), \overline{\Gamma}_*(\beta) \rangle_{\mathcal{Q}} = \int_{\mathcal{Q}_U} \Gamma_{U,*}(\alpha_c) \cup \Gamma_{U,*}(r_U(\beta)).$$
   Over every point $(y, w) \in Y_U$, the fiber class of $\Gamma_U$ in $H^{2r_0 - 2}(Q_y) = H^{2m+4}(Q_y)$ is $d_{r_0}[\Lambda_+]$, while the anti-invariant part of $[\Lambda_+]$ is $\frac{1}{2}([\Lambda_+] - [\Lambda_-])$, whose self-intersection on the smooth $(2r_0 - 2)$-dimensional quadric $Q_y$ is
   $$\bigl([\Lambda_+] - [\Lambda_-]\bigr)^2_{Q_y} = 2(-1)^{r_0 - 1} = 2(-1)^m.$$
   Computing the integral over $\mathcal{Q}_U \to U$ via fiber integration along $f_U \colon \mathcal{Q}_U \to U$ (note that the two sheets of $\pi_U \colon Y_U \to U$ contribute factor $2$, canceling the two $\frac{1}{2}$'s against the factor $2$ in $2(-1)^m$: specifically, on each fiber $Q_y$, if $\alpha_c$ takes values $\pm a$ on the two sheets over $y$ and $\beta$ takes values $\pm b$, then $\Gamma_{U,*}(\alpha_c)|_{Q_y} = a d_{r_0}([\Lambda_+] - [\Lambda_-])$, whose fiber pairing with $\Gamma_{U,*}(\beta)|_{Q_y} = b d_{r_0}([\Lambda_+] - [\Lambda_-])$ is $ab \, d_{r_0}^2 \cdot 2(-1)^m = (-1)^m d_{r_0}^2 (a b + (-a)(-b))$) yields
   $$\int_{\mathcal{Q}_U} \Gamma_{U,*}(\alpha_c) \cup \Gamma_{U,*}(r_U(\beta)) = (-1)^m d_{r_0}^2 \int_{Y_U} \alpha_c \cup r_U(\beta) = (-1)^m d_{m+3}^2 \langle \alpha, \beta \rangle_{\widetilde{Y}_N}. \qquad \square$$

### 3.3 Cokernel Cycles $\delta_i$, Vertical Cayley Orthogonality, and Chow-Level Pointwise Orthogonality

At each corank-four point $y_i \in \mathbb{P}^4$, the singular quadric $Q_{y_i}$ is a cone with vertex $\Pi_i = \mathbb{P}(\ker M(y_i)) \cong \mathbb{P}^3$ over a smooth $2m$-dimensional quadric $Q_{2m,i} \subset \mathbb{P}^{2m+1}$ of discriminant $D_{N-4}(y_i) \neq 0$. Because $X_{2m} \cap \Pi_i = \emptyset$, linear projection from $\Pi_i$ restricts to a **finite morphism of degree $16$**,
$$\rho_i \colon X_{2m} \longrightarrow Q_{2m,i} \subset \mathbb{P}^{2m+1},$$
since each fiber is cut out in a $\mathbb{P}^4$ containing $\Pi_i$ by the four remaining quadrics ($2^4 = 16$). Let $a_{i,+}, a_{i,-} \in H^{2m}(Q_{2m,i}, \mathbb{Q})$ denote the classes of the two families of maximal isotropic $m$-planes $\Lambda_{i,\pm} \subset Q_{2m,i}$, which satisfy $a_{i,+} + a_{i,-} = h_{Q}^m$ and $(a_{i,+} - a_{i,-})^2_{Q_{2m,i}} = 2(-1)^m$. Define the algebraic primitive class
$$\delta_i := \rho_i^*(a_{i,+} - a_{i,-}) = [S_{i,+}] - [S_{i,-}] \in H^{m,m}_{\mathrm{prim}}(X_{2m}),$$
where for any maximal isotropic planes $\Lambda_{i,\pm} \subset Q_{2m,i}$, the coned $(m+4)$-planes $\mathbb{P}^{m+4}_{i,\pm} = \operatorname{Join}(\Pi_i, \Lambda_{i,\pm}) \subset Q_{y_i}$ intersect $X_{2m}$ in degree-$16$ complete intersections $S_{i,\pm} = \mathbb{P}^{m+4}_{i,\pm} \cap X_{2m} = (2^4) \subset \mathbb{P}^{m+4}$.

*Field-of-definition remark:* Over $\mathbb{C}$, individual maximal isotropic $m$-planes $\Lambda_{i,\pm} \subset Q_{2m,i}$ and smooth degree-$16$ complete intersections $S_{i,\pm} = (2^4) \subset \mathbb{P}^{m+4}$ always exist, giving $\delta_i \in H^{m,m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q})$. When the system is defined over a subfield $k \subset \mathbb{C}$, let $k_i = k(y_i)$ be the residue field of $y_i$; the discriminant extension $K_i = k_i(\sqrt{(-1)^{m+1} D_{N-4}(y_i)})$ is the field of definition of the two ruling *components* of $\mathrm{OG}(m+1, Q_{2m,i})$, individual planes $\Lambda_{i,\pm}$ and smooth representatives $S_{i,\pm}$ exist over $\bar{k}$ (and over $k_i$ whenever $Q_{2m,i}$ is split, as in our Theorem C/D $\mathbb{Q}$-witnesses where $k = k_1 = K_1 = \mathbb{Q}$), and rational algebraic cycle representatives of $\delta_i$ descend from any finite extension $L/K_i$ containing a plane to $K_i$ via corestriction $\frac{1}{[L:K_i]}\operatorname{cores}_{L/K_i}([S_{i,+}] - [S_{i,-}])$.

**Proposition 3.3 (Unconditional vertical Cayley orthogonality and Chow-level pointwise orthogonality).**
1. *For every $i, j \in \{1, \dots, r\}$ (with no general-position assumption on the planes $\mathbb{P}^{m+4}_{i,\pm}$),*
   $$\langle \delta_i, \delta_j \rangle_{X_{2m}} = 32(-1)^m \delta_{ij}.$$
2. *In the Chow ring of $\mathcal{Q}_U$, for every $i = 1, \dots, r$,*
   $$[U \times S_{i,+}]_{\mathcal{Q}_U} = [U \times S_{i,-}]_{\mathcal{Q}_U} \in \mathrm{CH}^{m+4}(\mathcal{Q}_U).$$
   *Hence $\iota_2^* \Phi_{\mathrm{CT}}(\delta_i) = 0$ in $H^{2m+8}(\mathcal{Q}_U, \mathbb{Q})$, and $\langle Z_{m+2,*}(\alpha), \delta_i \rangle_{X_{2m}} = 0$ for every $\alpha \in H^4(\widetilde{Y}_N, \mathbb{Q})^-$.*

*Proof.*
1. For $i = j$, $\rho_i \colon X_{2m} \to Q_{2m,i}$ is finite of degree $16$, so the projection formula gives
   $$\delta_i^2 = \int_{X_{2m}} \rho_i^*(a_{i,+} - a_{i,-})^2 = \deg(\rho_i) \cdot (a_{i,+} - a_{i,-})^2_{Q_{2m,i}} = 16 \cdot 2(-1)^m = 32(-1)^m.$$
   For $i \neq j$, define inside the smooth Cayley hypersurface $\mathcal{Q}$ the vertical algebraic cycle
   $$v_i := \bigl[\{y_i\} \times \mathbb{P}^{m+4}_{i,+}\bigr] - \bigl[\{y_i\} \times \mathbb{P}^{m+4}_{i,-}\bigr] \in H^{2m+8}(\mathcal{Q}, \mathbb{Q}).$$
   We claim that $v_i = \Phi_{\mathrm{CT}}(\delta_i)$ in $H^{2m+8}(\mathcal{Q}, \mathbb{Q})$. Indeed, $v_i$ is orthogonal to every ambient class $u^k h^{m+4-k} \in H^{2m+8}_{\mathrm{amb}}(\mathcal{Q}, \mathbb{Q})$: for $k \ge 1$, $u^k$ restricts to $0$ on $\{y_i\} \times \mathbb{P}^{m+4}_{i,\pm}$, while for $k = 0$, $\int_{\{y_i\} \times \mathbb{P}^{m+4}_{i,+}} h^{m+4} = 1 = \int_{\{y_i\} \times \mathbb{P}^{m+4}_{i,-}} h^{m+4}$. Thus $v_i$ lies in the orthogonal complement $\Phi_{\mathrm{CT}}(H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q}))$. Since $\Phi_{\mathrm{CT}}$ is a $+1$-isometry, its transpose $\Phi_{\mathrm{CT}}^T = \mathrm{pr}_{2,*} \circ j^*$ is its left inverse on $\Phi_{\mathrm{CT}}(H^{2m}_{\mathrm{prim}}(X_{2m}))$; intersecting $\{y_i\} \times \mathbb{P}^{m+4}_{i,\pm}$ with $\mathbb{P}^4 \times X_{2m}$ inside $\mathcal{Q}$ is proper of pure dimension $m$ and scheme-theoretically equal to $\{y_i\} \times S_{i,\pm}$ (in affine coordinates $y_0 = 1$ around $y_i = [1:0:0:0:0]$, $\mathbb{P}^4 \times X_{2m} \subset \mathcal{Q}$ is cut out by the four equations $Q_1 = Q_2 = Q_3 = Q_4 = 0$, which restrict on $\{y_i\} \times \mathbb{P}^{m+4}_{i,\pm}$ to the regular sequence defining $\{y_i\} \times S_{i,\pm}$ with intersection multiplicity $1$), so $\Phi_{\mathrm{CT}}^T(v_i) = [S_{i,+}] - [S_{i,-}] = \delta_i$. Hence $v_i = \Phi_{\mathrm{CT}}(\delta_i)$ in $H^{2m+8}(\mathcal{Q}, \mathbb{Q})$. For $i \neq j$, the supports of $v_i$ and $v_j$ lie in disjoint fibers over $y_i \neq y_j$ of $\mathcal{Q} \to \mathbb{P}^4$, so
   $$\langle \delta_i, \delta_j \rangle_{X_{2m}} = \langle \Phi_{\mathrm{CT}}(\delta_i), \Phi_{\mathrm{CT}}(\delta_j) \rangle_{\mathcal{Q}} = \langle v_i, v_j \rangle_{\mathcal{Q}} = 0.$$

2. For every $y \in U = \mathbb{P}^4 \setminus \Delta_N$, the smooth $(2m+4)$-dimensional quadric $Q_y$ contains no $(m+3)$-plane (its maximal isotropic subspaces have dimension $m + 2$), so $Q_y \cap \mathbb{P}^{m+4}_{i,\pm}$ cannot contain a hyperplane in $\mathbb{P}^{m+4}_{i,\pm}$; it is a quadric hypersurface in $\mathbb{P}^{m+4}_{i,\pm}$. Hence $\mathcal{Z}_{i,\pm} := \mathcal{Q}_U \cap (U \times \mathbb{P}^{m+4}_{i,\pm})$ is a Cartier divisor in $U \times \mathbb{P}^{m+4}_{i,\pm}$ (equidimensional of codimension $m + 1$ in $\mathcal{Q}_U$) with class $[\mathcal{Z}_{i,+}] = [\mathcal{Z}_{i,-}] = h^{m+1}|_{\mathcal{Q}_U}$ in $\mathrm{CH}^{m+1}(\mathcal{Q}_U)$.

   Let $p_i \colon U \to \mathbb{P}^3$ be linear projection from $y_i \notin U$, so $p_i^*\mathcal{O}_{\mathbb{P}^3}(1) \cong \mathcal{O}_U(1)$. Choose coordinates on $\mathbb{P}^4$ with $y_i = [1:0:0:0:0]$, so $Q_{y_i} = Q_0$ vanishes identically on $\mathbb{P}^{m+4}_{i,\pm}$, and the equation of $\mathcal{Q}_U$ restricts on $U \times \mathbb{P}^{m+4}_{i,\pm}$ to $\sum_{a=1}^4 y_a Q_a(x) = 0$. Consider the Euler sequence on $\mathbb{P}^3$,
   $$0 \longrightarrow \Omega^1_{\mathbb{P}^3}(1) \longrightarrow \mathcal{O}_{\mathbb{P}^3}^{\oplus 4} \xrightarrow{\;(y_1, y_2, y_3, y_4)\;} \mathcal{O}_{\mathbb{P}^3}(1) \longrightarrow 0.$$
   Pulling back along $p_i$ and twisting by $\mathcal{O}(2)$ on $\mathbb{P}^{N-1}$, the tuple $(Q_1, Q_2, Q_3, Q_4)$ defines a section of $\mathcal{O}_{\mathcal{Z}_{i,\pm}}(0, 2)^{\oplus 4}$ whose image under $(y_1, y_2, y_3, y_4)$ is $\sum_{a=1}^4 y_a Q_a = 0$ identically on $\mathcal{Z}_{i,\pm}$! Therefore $(Q_1, Q_2, Q_3, Q_4)$ lifts canonically to a global section $s$ of the rank-$3$ vector bundle $\mathcal{E}_i := p_i^*\Omega^1_{\mathbb{P}^3}(1) \boxtimes \mathcal{O}(2)$ on $\mathcal{Z}_{i,\pm}$. Its zero locus is precisely the subscheme where $Q_1 = Q_2 = Q_3 = Q_4 = 0$ on $\mathcal{Z}_{i,\pm}$, which equals $U \times S_{i,\pm}$ (regularly embedded of codimension $3$ in $\mathcal{Z}_{i,\pm}$). By Fulton [14, Proposition 14.1(d)] and the projection formula for $\mathcal{Z}_{i,\pm} \hookrightarrow \mathcal{Q}_U$,
   $$[U \times S_{i,+}]_{\mathcal{Q}_U} = c_3(\mathcal{E}_i) \cap [\mathcal{Z}_{i,+}] = c_3(\mathcal{E}_i) \cap h^{m+1}|_{\mathcal{Q}_U} = c_3(\mathcal{E}_i) \cap [\mathcal{Z}_{i,-}] = [U \times S_{i,-}]_{\mathcal{Q}_U} \in \mathrm{CH}^{m+4}(\mathcal{Q}_U).$$
   Taking cycle classes gives $\iota_2^* \Phi_{\mathrm{CT}}(\delta_i) = [U \times S_{i,+}] - [U \times S_{i,-}] = 0$ in $H^{2m+8}(\mathcal{Q}_U, \mathbb{Q})$. Finally, for any $\alpha \in H^4(\widetilde{Y}_N)^-$ with compactly supported lift $\alpha_c \in H^4_c(Y_U)^-$,
   $$\langle Z_{m+2,*}(\alpha), \delta_i \rangle_{X_{2m}} = \langle \overline{\Gamma}_*(\alpha), \Phi_{\mathrm{CT}}(\delta_i) \rangle_{\mathcal{Q}} = \int_{\mathcal{Q}_U} \Gamma_{U,*}(\alpha_c) \cup \iota_2^* \Phi_{\mathrm{CT}}(\delta_i) = 0. \qquad \square$$

*Proof of Theorem A.* Parts (1) and (2) are Propositions 2.2, 2.3, 2.4, and 3.1. For Part (3), Lemma 3.2(4) shows that $\frac{1}{d_{m+3}} Z_{m+2,*} \colon H^4(\widetilde{Y}_N, \mathbb{Q})^-(2-m) \to H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q})$ is an injective $(-1)^m$-isometry onto a subspace of dimension $b_{\mathrm{prim}}(X_{2m}) - r$ (by Proposition 3.1(3)). By Proposition 3.3, the $r$ algebraic classes $\delta_1, \dots, \delta_r$ span an $r$-dimensional nondegenerate subspace (Gram matrix $32(-1)^m I_r$) orthogonal to the image of $Z_{m+2,*}$. By dimension count, the orthogonal direct sum exhausts $H^{2m}_{\mathrm{prim}}(X_{2m}, \mathbb{Q})$. Geometrically (over $\mathbb{C}$), in the Chow ring of correspondences $\mathrm{CH}^{2m}(X_{2m,\mathbb{C}} \times X_{2m,\mathbb{C}})_{\mathbb{Q}}$, composition of $\pi_{\delta_i} = \frac{(-1)^m}{32}(\delta_i \times \delta_i)$ satisfies
$$\pi_{\delta_i} \circ \pi_{\delta_j} = \frac{1}{32^2}\, p_{13,*}\bigl(\delta_j \times (\delta_i \cdot \delta_j) \times \delta_i\bigr) = \frac{\deg(\delta_i \cdot \delta_j)}{32^2}\,(\delta_j \times \delta_i) = \delta_{ij}\,\pi_{\delta_i},$$
because pushing the middle $0$-cycle $\delta_i \cdot \delta_j \in \mathrm{CH}_0(X_{2m,\mathbb{C}})$ forward to a point depends only on its degree $\deg(\delta_i \cdot \delta_j) = 32(-1)^m \delta_{ij}$. Thus $\{\pi_{\delta_1}, \dots, \pi_{\delta_r}\}$ are exact pairwise orthogonal geometric Chow idempotents splitting off $\bigoplus_{i=1}^r \mathbb{L}^m$ in the category of Chow motives over $\mathbb{C}$. When the system is defined over a subfield $k \subset \mathbb{C}$, each $\sigma \in \mathrm{Gal}(\bar{k}/k)$ permutes the corank-four points $\{y_1, \dots, y_r\}$ and sends $\delta_i \mapsto \pm \delta_{\sigma(i)}$, so $\delta_i \times \delta_i$ is sign-invariant and the total projector $\pi_{\mathrm{c4}} = \sum_{i=1}^r \pi_{\delta_i}$ descends (via corestriction of rational cycle representatives over $K_i = k(y_i)(\sqrt{(-1)^{m+1} D_{N-4}(y_i)})$) to a $k$-rational idempotent in $\mathrm{CH}^{2m}(X_{2m} \times X_{2m})_{\mathbb{Q}}$ splitting off the corresponding rank-$r$ Artin--Tate Chow summand over $k$ (which decomposes into $r$ copies of $\mathbb{L}^m$ over $k$ whenever every $y_i$ is $k$-rational with $(-1)^{m+1} D_{N-4}(y_i) \in (k^\times)^2$, as in Theorem C); we do not assert a Chow-motive isomorphism on the complementary transcendental summand. $\square$

---

## 4. Full Symplectic Curve Monodromy and Unrestricted-$b$ Regular Mixed Powers (Proof of Theorem B)

*Proof of Theorem B.* Fix $m \ge 1$ and $N = 2m + 6 \ge 8$.

**Step 1: Smooth determinantal surface $\Sigma_N$ with $H^1 = 0$ and $p_g > 0$.** Inside $\mathbb{P}(S^2(\mathbb{C}^N)^\vee)$, the universal symmetric determinantal locus $D_{N-2}$ of matrices of rank $\le N - 2$ has codimension $3$ and singular locus $D_{N-3}$ of codimension $6$. Intersecting with a general $5$-plane $\mathbb{P}^5 \subset \mathbb{P}(S^2(\mathbb{C}^N)^\vee)$ avoids $D_{N-3}$ ($5 < 6$) and cuts $D_{N-2}$ transversely in a smooth projective surface $\Sigma_N = D_{N-2} \cap \mathbb{P}^5$. Its Józefiak resolution [8] on $\mathbb{P}^5$,
$$0 \longrightarrow \mathcal{O}_{\mathbb{P}^5}(-(N+1))^{\binom{N}{2}} \longrightarrow \mathcal{O}_{\mathbb{P}^5}(-N)^{N^2-1} \longrightarrow \mathcal{O}_{\mathbb{P}^5}(-(N-1))^{\binom{N+1}{2}} \longrightarrow \mathcal{O}_{\mathbb{P}^5} \longrightarrow \mathcal{O}_{\Sigma_N} \longrightarrow 0,$$
yields $h^0(\Sigma_N, \mathcal{O}_{\Sigma_N}) = 1$ (so $\Sigma_N$ is connected, hence irreducible), $h^1(\Sigma_N, \mathcal{O}_{\Sigma_N}) = 0$ (hence $H^1(\Sigma_N, \mathbb{Q}) = 0$), and geometric genus
$$p_g(\Sigma_N) = h^2(\Sigma_N, \mathcal{O}_{\Sigma_N}) = \binom{N}{2}\binom{N}{5} - (N^2-1)\binom{N-1}{5} + \binom{N+1}{2}\binom{N-2}{5} = \frac{(N-4)(N-3)(N-2)(6N^2+9N+5)}{120} > 0$$
for every $N \ge 6$ (specifically $p_g(\Sigma_8) = 461$, $p_g(\Sigma_{10}) = 1946$, $p_g(\Sigma_{12}) = 5862$).

**Step 2: Irreducibility and zero dual defect of $\Sigma_N^\vee$.** The conormal variety $I(\Sigma_N) = \{(p, H) \in \Sigma_N \times (\mathbb{P}^5)^\vee : T_p \Sigma_N \subset H\}$ is a $\mathbb{P}^2$-bundle over the smooth irreducible surface $\Sigma_N$, hence smooth and irreducible of dimension $4$; therefore the dual variety $\Sigma_N^\vee = \mathrm{pr}_2(I(\Sigma_N)) \subset (\mathbb{P}^5)^\vee$ is irreducible. If $\dim \Sigma_N^\vee < 4$, then by Ein [15, Proposition 1.1], the contact locus of a general tangent hyperplane $H \in \Sigma_N^\vee$ is a linear subspace $\mathbb{P}^k \subset \Sigma_N$ of dimension $k = 4 - \dim \Sigma_N^\vee \ge 1$; as $H$ varies, these linear spaces cover $\Sigma_N$, making $\Sigma_N$ uniruled and forcing $p_g(\Sigma_N) = 0$, contradicting Step 1. Thus $\Sigma_N^\vee \subset (\mathbb{P}^5)^\vee$ is an irreducible hypersurface.

**Step 3: Full algebraic monodromy $\mathrm{Mon}^\circ(C_N) = \mathrm{Sp}(2g(C_N))$.** Set $U_{\mathrm{sm}} := (\mathbb{P}^5)^\vee \setminus \Sigma_N^\vee$, and let $\mathbb{P}^1 \subset (\mathbb{P}^5)^\vee$ be a general Lefschetz pencil of hyperplane sections $C_s = \Sigma_N \cap H_s$ meeting $\Sigma_N^\vee$ transversely at smooth points $s_1, \dots, s_d \in \Sigma_N^{\vee,\mathrm{sm}}$ with smooth base locus $\Sigma_N \cap \mathbb{P}^3$. Fix a basepoint $t \in \mathbb{P}^1 \setminus \{s_1, \dots, s_d\}$ and write $V := H_1(C_t, \mathbb{C})$ ($\dim V = 2g(C_N)$) with its symplectic intersection form $\langle \cdot, \cdot \rangle$.
1. By the Zariski--Lefschetz theorem for complements (Hamm--Lê [16, Theorem 1.1.3]), $\pi_1(\mathbb{P}^1 \setminus \{s_1, \dots, s_d\}) \twoheadrightarrow \pi_1(U_{\mathrm{sm}})$ is surjective.
2. Since $\mathbb{P}^1$ is simply connected, $\pi_1(\mathbb{P}^1 \setminus \{s_1, \dots, s_d\})$ is generated by the meridian loops $\ell_1, \dots, \ell_d$ around $s_1, \dots, s_d$. By the Picard--Lefschetz formula (Voisin [17, II, Theorem 3.27]), each $\ell_j$ acts on $V$ by the symplectic transvection $T_{\gamma_j}(x) = x - \langle x, \gamma_j \rangle \gamma_j$ along the vanishing cycle $\gamma_j \in H_1(C_t, \mathbb{Z})$, and the span of $\{\gamma_1, \dots, \gamma_d\}$ is $H_1(C_t, \mathbb{Q})_{\mathrm{van}} = \ker(H_1(C_t, \mathbb{Q}) \to H_1(\Sigma_N, \mathbb{Q})) = H_1(C_t, \mathbb{Q})$ because $H^1(\Sigma_N, \mathbb{Q}) = 0$.
3. Let $G = \overline{\rho(\pi_1(U_{\mathrm{sm}}))}^{\mathrm{Zar}} \subset \mathrm{Sp}(V)$ be the algebraic monodromy group and $G^\circ$ its identity component, with Lie algebra $\mathfrak{g} \subset \mathfrak{sp}(V)$. Because each $T_{\gamma_j}$ is unipotent with $(T_{\gamma_j} - I)^2 = 0$, the Zariski closure of $\langle T_{\gamma_j} \rangle$ in characteristic $0$ is the connected group $\{\exp(z N_{\gamma_j}) : z \in \mathbb{C}\} \cong \mathbb{G}_a$, where $N_v(x) = -\langle x, v \rangle v$ corresponds to $-v \otimes v \in \operatorname{Sym}^2 V \cong \mathfrak{sp}(V)$. Hence $T_{\gamma_j} \in G^\circ$ for every $j = 1, \dots, d$. Since $\rho(\pi_1(U_{\mathrm{sm}}))$ is generated by $\{T_{\gamma_1}, \dots, T_{\gamma_d}\} \subset G^\circ$, taking Zariski closures proves **$G = G^\circ$ is connected** (note this concerns the algebraic Zariski closure $G$, not the integral monodromy image).
4. Because $\Sigma_N^\vee$ is an irreducible hypersurface, all meridians $\ell_1, \dots, \ell_d$ are conjugate in $\pi_1(U_{\mathrm{sm}})$, so all $\gamma_j$ lie in the full monodromy orbit $\mathcal{O} := \pm \rho(\pi_1(U_{\mathrm{sm}})) \cdot \gamma_1$. In particular $\gamma_1 \neq 0$ (since $g(C_N) \ge 295 > 0$) and $\operatorname{span}_{\mathbb{C}}(\mathcal{O}) = V$. We claim $V$ is irreducible under $G = G^\circ$: any nonzero $G$-invariant subspace $W \subset V$ cannot lie in $\gamma_1^\perp$ (otherwise $G$-invariance puts $W \subset \mathcal{O}^\perp = V^\perp = 0$), so $\exists w \in W$ with $\langle w, \gamma_1 \rangle \neq 0$, giving $T_{\gamma_1}(w) - w = -\langle w, \gamma_1 \rangle \gamma_1 \in W$, hence $\gamma_1 \in W$, hence $\mathcal{O} \subset W$, hence $W = V$.
5. Let $X := G^\circ \cdot \gamma_1 \subset V$. Because $G^\circ$ is connected, $X$ and $X \times X$ are irreducible, and $v \otimes v \in \mathfrak{g}$ for every $v \in X$ by adjoint $G^\circ$-invariance of $\mathfrak{g}$. The open subset $U_\omega := \{(u, v) \in X \times X : \langle u, v \rangle \neq 0\}$ is nonempty (otherwise $\langle X, X \rangle = 0$, contradicting $\operatorname{span}(X) = V$) and hence Zariski dense in $X \times X$. Direct calculation gives $[u \otimes u, v \otimes v] = \langle v, u \rangle (u \odot v)$ in $\mathfrak{sp}(V)$, where $(u \odot v)(x) = \langle x, v \rangle u + \langle x, u \rangle v$. Thus $u \odot v \in \mathfrak{g}$ for all $(u, v) \in U_\omega$, and by closedness of the linear subspace $\mathfrak{g} \subset \operatorname{Sym}^2 V$ this holds for all $(u, v) \in X \times X$. Since $\operatorname{span}(X) = V$, the symmetric tensors $\{u \odot v : u, v \in X\}$ span $\operatorname{Sym}^2 V = \mathfrak{sp}(V)$. Hence $\mathfrak{g} = \mathfrak{sp}(V)$ and $G = G^\circ = \mathrm{Sp}(2g(C_N))$.

**Step 4: Passing to the regular locus and mixed-power Hodge conjecture.** Choosing the ambient $\mathbb{P}^5$ generally so that it contains a regular $\mathbb{P}^4$ (nonempty by dimension count and certified explicitly for $N = 8, 10$ in Theorem D), the regular open set $U_{\mathrm{reg}} \subset U_{\mathrm{sm}}$ is nonempty and Zariski open in the smooth irreducible variety $U_{\mathrm{sm}}$. Thus $\pi_1(U_{\mathrm{reg}}) \twoheadrightarrow \pi_1(U_{\mathrm{sm}})$ is surjective, giving $\mathrm{Mon}^\circ(C_N / \mathcal{U}_{\mathrm{reg}}) = \mathrm{Sp}(2g(C_N))$.

By Beauville [7, Theorem 4] (since $X_{2m} = (2^5) \subset \mathbb{P}^{2m+5}$ is an even-dimensional complete intersection of multidegree $(2^5)$ with $b_{\mathrm{prim}} \ge 253$, outside the quadric/two-quadrics/cubic-surface exceptions; and proved independently without classification at $m = 2$ in Section 5), $\mathrm{Mon}^\circ(X_{2m} / \mathcal{U}_{\mathrm{reg}}) = \mathrm{SO}(b_{\mathrm{prim}}(X_{2m}))$. The simple algebraic groups $\mathrm{SO}(b_{\mathrm{prim}})$ and $\mathrm{Sp}(2g(C_N))$ have no common nontrivial simple quotient: since $\chi_{\mathrm{top}}(X_{2m}) = 2^5 [h^{2m}]\frac{(1+h)^{2m+6}}{(1+2h)^5} \in 32\mathbb{Z}$ is even, $b_{\mathrm{prim}}(X_{2m}) = \chi_{\mathrm{top}}(X_{2m}) - (2m + 1)$ is odd for every $m \ge 1$ with $b_{\mathrm{prim}}(X_{2m}) \ge 253$, so $\mathrm{SO}(b_{\mathrm{prim}})$ has root system $B_r$ ($r = (b_{\mathrm{prim}}-1)/2 \ge 126$) whereas $\mathrm{Sp}(2g(C_N))$ has root system $C_s$ ($s = g(C_N) \ge 295$), and $B_r$ is never isogenous to $C_s$ for $r, s \ge 3$. Thus Goursat's lemma gives $\mathrm{Mon}^\circ(X_{2m} \times \widetilde{Y}_N / \mathcal{U}_{\mathrm{reg}}) = \mathrm{SO}(b_{\mathrm{prim}}) \times \mathrm{Sp}(2g(C_N))$. At a jointly Hodge-generic fiber $t \in \mathcal{U}_{\mathrm{reg}}$, Deligne's theorem on generic Mumford--Tate groups gives $\mathrm{MT}^{\mathrm{der}}(X_t \times \widetilde{Y}_t) = \mathrm{SO}(b_{\mathrm{prim}}) \times \mathrm{Sp}(2g(C_N))$.

Since Proposition 2.3 proves $H^0(C_t, \chi) = 0$ unconditionally for every regular system ($r = 0$) and every $m \ge 1$ (and $h^0(C_t, \mathcal{O}_{C_t}) = 1$ by the Józefiak resolution [8] on $\mathbb{P}^4$), Theorem A applies unconditionally to every fiber $t \in \mathcal{U}_{\mathrm{reg}}$. By Theorem A, every Künneth summand of $H^{2p}(X_t^a \times \widetilde{Y}_t^b, \mathbb{Q})(p)$ is a tensor product of algebraic Tate classes with $T_t^{\otimes r} \otimes H^1(C_t)^{\otimes s}$ where $T_t = H^{2m}_{\mathrm{prim}}(X_t) \cong H^4(\widetilde{Y}_t)^-(2 - m)$ and $r + s \le a + b \le b_{\mathrm{prim}} - 1$. By Weyl's First Fundamental Theorem for $\mathrm{SO}(b_{\mathrm{prim}})$ and $\mathrm{Sp}(2g(C_N))$ (Goodman--Wallach [18, §5.2--5.3]), since $r < b_{\mathrm{prim}}$ excludes the determinant tensor $\bigwedge^{b_{\mathrm{prim}}} T_t$, every $\mathrm{SO}(b_{\mathrm{prim}}) \times \mathrm{Sp}(2g(C_N))$-invariant is a polynomial in the quadratic pairing $q_T \in (T_t \otimes T_t)^{\mathrm{SO}}$ and the symplectic polarization $\omega_C \in (H^1(C_t) \otimes H^1(C_t))^{\mathrm{Sp}}$. Both are algebraic: $q_T$ is represented by the diagonal minus hyperplane powers on $X_t^2$ and transported to $X_t \times \widetilde{Y}_t$ and $\widetilde{Y}_t^2$ by $Z_{m+2}$, while $\omega_C = [\Delta_{C_t}] - [C_t \times \mathrm{pt}] - [\mathrm{pt} \times C_t]$ pushes forward to explicit algebraic classes on $\widetilde{Y}_t^2$ via the blowup correspondence $\pi^* j_{F,*} q_F^* \colon H^1(C_t)(-1) \xrightarrow{\sim} H^3(\widetilde{Y}_t)$ (and cupping with the fiber hyperplane for $H^5(\widetilde{Y}_t)$). Thus $\mathrm{HC}(X_t^a \times \widetilde{Y}_t^b)$ holds unconditionally for all $a + b \le b_{\mathrm{prim}} - 1$. The product extension with $V \in \mathcal{H}_{\mathrm{SV1}}$ at $m = 2$ follows identically from the SV1 adjoint-weight separation proved in Corollary 5.4 below. $\square$

---

## 5. Classification-Free $\mathrm{SO}(954)$ Monodromy on the $145$-Modulus Non-Regular Corank-Four CY4 Stratum (Proof of Theorem C)

Throughout Section 5, set $m = 2$ ($N = 10$), fix $y_0 = [1:0:0:0:0] \in \mathbb{P}^4$ and the split rank-$6$ quadric $Q_0(x) = 2(x_4 x_5 + x_6 x_7 + x_8 x_9)$ (matrix $M_0 = 0_4 \oplus A_0$ with $\det A_0 = -1$, so $(-1)^{m+1} \det A_0 = +1$ is a square over $\mathbb{Q}$ and $\delta_1$ is defined over $\mathbb{Q}$). Varying $(M_1, M_2, M_3, M_4) \in \operatorname{Sym}^2(\mathbb{C}^{10})^4 \cong \mathbb{A}^{220}$ subject to Definition 1.1 (with $r = 1$, unique corank-four point $y_0$) defines a Zariski-open subset $\widetilde{\mathcal{X}}_{c=4} \subset \mathbb{A}^{220}$, nonempty by Theorem D, hence smooth and irreducible.

### 5.1 Frobenius Primitivity Connectedness Criterion and Propagation

**Lemma 5.1 (Geometric connectedness of $C^{(1)}_t$ and $\widetilde{C}^{(1)}_t$ across $\widetilde{\mathcal{X}}_{c=4}$).** *Suppose an integral witness $X_{2m}^{\mathrm{c4}}$ ($m \in \{1, 2\}$, $N \in \{8, 10\}$) satisfies Definition 1.1 over $\mathbb{Q}$ with $r = 1$, and its $10$-point reduced scheme $\Sigma_{10} = V(I_3(B)) \subset \mathbb{P}^3_{\mathbb{Z}}$ has good reduction (preserving Definition 1.1(2)) at a finite set $\mathcal{P}$ of odd primes such that:*
*(a) no integer $s \in \{1, 2, 3, 4, 5\}$ can be expressed as a subset sum of the Frobenius cycle lengths on $\Sigma_{10}(\overline{\mathbb{F}}_p)$ simultaneously for all $p \in \mathcal{P}$; and*
*(b) at least one prime $p \in \mathcal{P}$ has a $7$-cycle in its Frobenius cycle decomposition on $\Sigma_{10}(\overline{\mathbb{F}}_p)$.*
*Then:*
1. *$\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ acts transitively and primitively on $\Sigma_{10}(\overline{\mathbb{Q}})$, $C^{(1)}_{\overline{\mathbb{Q}}}$ is geometrically connected, and $C_{\overline{\mathbb{Q}}}$ is geometrically irreducible.*
2. *If moreover $C^\circ(\mathbb{F}_p)$ at a good odd prime $p$ contains two points with opposite Legendre ruling signs $\chi_p((-1)^{m+2} D_{N-2}(y)) = \pm 1$, then $\widetilde{C}^{(1)}_{\overline{\mathbb{Q}}}$ is geometrically connected ($H^0(C^{(1)}, \chi) = 0$).*
3. *For $m = 2$, $H^0(C^{(1)}_t, \chi) = 0$ and $g(C^{(1)}_t) = 811$ hold for every $t \in \widetilde{\mathcal{X}}_{c=4}$.*

*Proof.*
1. For each $p \in \mathcal{P}$, because the special fiber $\Sigma_{10,\mathbb{F}_p}$ has the expected codimension $3$ in $\mathbb{P}^3_{\mathbb{F}_p}$ and is reduced of length $10$, the Józefiak complex [8] resolves $\mathcal{O}_{\Sigma_{10,\mathbb{Z}_{(p)}}}$ by locally free $\mathcal{O}_{\mathbb{P}^3_{\mathbb{Z}_{(p)}}}$-modules whose special fiber is exact; hence $\Sigma_{10,\mathbb{Z}_{(p)}} \to \operatorname{Spec} \mathbb{Z}_{(p)}$ is flat, proper, and unramified, i.e., **finite étale of degree $10$**. Therefore the cycle type of $\mathrm{Frob}_p$ on $\Sigma_{10}(\overline{\mathbb{F}}_p)$ realizes a conjugacy class in the Galois group $G_{\Sigma} := \operatorname{im}(\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}) \to S_{10})$ acting on $\Sigma_{10}(\overline{\mathbb{Q}})$.

   If $G_\Sigma$ were intransitive on $\Sigma_{10}(\overline{\mathbb{Q}})$, it would have an orbit of size $s \in \{1, 2, 3, 4, 5\}$ (choosing a minimal orbit, or its complement if necessary); because every $\mathrm{Frob}_p$ ($p \in \mathcal{P}$) preserves that orbit, $s$ would be a subset sum of the cycle lengths of $\mathrm{Frob}_p$ for every $p \in \mathcal{P}$, contradicting (a). Hence $G_\Sigma$ acts **transitively** on $\Sigma_{10}(\overline{\mathbb{Q}})$. Moreover, $G_\Sigma$ acts **primitively**: for any nontrivial $G_\Sigma$-invariant block partition of $\Sigma_{10}(\overline{\mathbb{Q}})$ into $k \in \{2, 5\}$ blocks of size $10/k \in \{5, 2\}$, let $\sigma \in G_\Sigma$ be a Frobenius element from (b) containing a $7$-cycle; then $\sigma^{k!}$ acts trivially on the $k$ blocks (fixing every block setwise) while still containing a $7$-cycle (as $\gcd(7, k!) = 1$), contradicting $10/k \le 5 < 7$.

   Now decompose the smooth curve $C^{(1)}_{\overline{\mathbb{Q}}} = \bigsqcup_{\alpha=1}^k C_\alpha$ into its connected components over $\overline{\mathbb{Q}}$. Because $C_{\overline{\mathbb{Q}}} = \beta_1(C^{(1)}_{\overline{\mathbb{Q}}})$ is connected ($h^0(\mathcal{O}_C) = 1$ by the Józefiak resolution [8] on $\mathbb{P}^4$) and $\beta_1 \colon C^{(1)} \setminus P_0 \xrightarrow{\sim} C \setminus \{y_0\}$ is an isomorphism onto the smooth locus $C^\circ$, every component $C_\alpha$ meets $P_0$ in a nonempty subset $S_\alpha = C_\alpha \cap P_0 \subset \Sigma_{10}(\overline{\mathbb{Q}})$ (if $k \ge 2$ and some $C_\alpha$ avoided $P_0$, $\beta_1(C_\alpha)$ would be a nonempty clopen subset of $C_{\overline{\mathbb{Q}}}$ disjoint from the remaining components). Transversality makes $\Sigma_{10}(\overline{\mathbb{Q}}) = \bigsqcup_{\alpha=1}^k S_\alpha$ a $G_\Sigma$-invariant block partition. By primitivity of $G_\Sigma$, we must have $k \in \{1, 10\}$. If $k = 10$, transitivity forces all $10$ components $C_\alpha$ to be Galois-conjugate and hence to share equal $\mathbb{P}^4$-degree $\deg(C_\alpha) = \deg(C_N)/10$, which is impossible since $\deg(C_8) = 84$ and $\deg(C_{10}) = 165$ are not divisible by $10$. Hence $k = 1$.

2. Because $C^{(1)}_{\overline{\mathbb{Q}}}$ is smooth and geometrically connected and the witness has good reduction at $p$, the smooth proper curve $C^{(1)}_{\overline{\mathbb{F}}_p}$ is connected, so its finite étale double cover $\widetilde{C}^{(1)}_{\overline{\mathbb{F}}_p} \to C^{(1)}_{\overline{\mathbb{F}}_p}$ is either trivial (split over $\overline{\mathbb{F}}_p$) or connected. If it were split over $\overline{\mathbb{F}}_p$, the ruling quadratic character $\chi_p((-1)^{m+2} D_{N-2}(y))$ would be constant across $C^\circ(\mathbb{F}_p)$ (equal to $+1$ if split over $\mathbb{F}_p$, or $-1$ if the nontrivial constant twist over $\mathbb{F}_{p^2}$). Exhibiting both signs $+1$ and $-1$ on $C^\circ(\mathbb{F}_p)$ rules out both cases, proving $\widetilde{C}^{(1)}_{\overline{\mathbb{F}}_p}$ — and hence $\widetilde{C}^{(1)}_{\overline{\mathbb{Q}}}$ by proper smooth specialization — is geometrically connected, i.e., $H^0(C^{(1)}, \chi) = 0$.

3. Over the smooth irreducible base $\widetilde{\mathcal{X}}_{c=4}$, the total space $\mathcal{C}^{(1)} \to \widetilde{\mathcal{X}}_{c=4}$ is smooth and proper (by Proposition 2.2(1)) and $\widetilde{\mathcal{C}}^{(1)} \to \mathcal{C}^{(1)}$ is finite étale of degree $2$. By Stein factorization, the number of geometric connected components of the fibers of $\mathcal{C}^{(1)}$ and $\widetilde{\mathcal{C}}^{(1)}$ is constant over $\widetilde{\mathcal{X}}_{c=4}$, so the single certified witness $t_0 \in \widetilde{\mathcal{X}}_{c=4}(\mathbb{Q})$ propagates geometric connectedness of $C^{(1)}_t$ (hence $g(C^{(1)}_t) = 811$) and gives an independent finite-field verification of $H^0(C^{(1)}_t, \chi) = 0$ (which already holds unconditionally for every $m \ge 1, r \le m + 1$ by Proposition 2.3) to every $t \in \widetilde{\mathcal{X}}_{c=4}$. $\square$

### 5.2 Cayley Jacobian Ring, $\mathbb{Z}_{(p)}$ Free-Module Lift, and Scalar IVHS Overcoming $145 < 151$

For any smooth five-quadrics Calabi--Yau fourfold $X_4 \subset \mathbb{P}^9$, the Cayley hypersurface $\mathcal{Q} = \{F(y, x) = 0\} \subset \mathbb{P}^4_y \times \mathbb{P}^9_x$ ($F = \sum_{a=0}^4 y_a Q_a(x)$) is smooth regardless of quadric rank defects. Write $S^{(a, b)} = H^0(\mathbb{P}^4 \times \mathbb{P}^9, \mathcal{O}(a, b))$ and let $J = (\partial_{y_a} F, \partial_{x_j} F) \subset S = \bigoplus_{a,b} S^{(a, b)}$ be the bigraded Jacobian ideal, with Jacobian ring $R = S / J$ and graded pieces $R_k := R^{(k, 2k)}$ ($k = 0, \dots, 4$). By Konno's residue isomorphism [19, 20],
$$R_k \cong H^{4-k, k}_{\mathrm{prim}}(X_4, \mathbb{C}) \qquad (k = 0, 1, 2, 3, 4)$$
with dimensions $(1, 151, 651, 151, 1)$, compatible with the Griffiths IVHS product $R_1 \otimes R_k \to R_{k+1}$ and the perfect Macaulay--Poincaré duality pairing $R_k \otimes R_{4-k} \to R_4 \cong \mathbb{C}$.

At a fiber $t_0 \in \widetilde{\mathcal{X}}_{c=4}$, the tangent space to the fixed-$Q_0$ affine family $\widetilde{\mathcal{X}}_{c=4} \subset \mathbb{A}^{220}$ is $T_{\mathrm{fix}} = \{ \sum_{a=1}^4 y_a \delta Q_a(x) \} \subset S^{(1, 2)}$ ($\dim = 220$). Let $V \subset R_1$ be the image of $T_{\mathrm{fix}}$ in $R_1 = S^{(1, 2)} / J^{(1, 2)}$.

**Proposition 5.2 (Tangent identification, $\mathbb{Z}_{(p)}$ lift, and scalar IVHS).** *Let $t_0 \in \widetilde{\mathcal{X}}_{c=4}(\mathbb{Q})$ be an integral witness with good odd reduction at a prime $p$ ($p \in \{1009, 1013\}$), and set $B := \delta_1^\perp \subset R_2$ ($\dim_{\mathbb{C}} B = 650$).*
1. *Define the $269$-dimensional subspace $\widetilde{V} := \{G \in S^{(1,2)} : \operatorname{coeff}_{y_0}(G)|_{\ker M_0} \in \operatorname{span}(B_1, B_2, B_3, B_4)\} \subset S^{(1,2)}$. Then $T_{\mathrm{fix}} + J^{(1,2)} = \widetilde{V}$ over $\mathbb{Q}$ (and over $\mathbb{F}_p$ whenever $\operatorname{rank}_{\mathbb{F}_p} J^{(1,2)} = 124$ and $\operatorname{rank}_{\mathbb{F}_p}(\widetilde{V} + J^{(1,2)}) = 269$). Hence $V = \widetilde{V} / J^{(1,2)} \subset R_1$ has dimension $145$.*
2. *If over $\mathbb{F}_p$ we have $\dim R_{1,\mathbb{F}_p} = 151$, $\dim R_{2,\mathbb{F}_p} = 651$, $\dim V_{\mathbb{F}_p} = 145$, $\dim(V_{\mathbb{F}_p} \cdot V_{\mathbb{F}_p}) = 650$, and an explicit integral $v_0 \in \widetilde{V}_{\mathbb{Z}}$ whose multiplication map $L_{v_0} \colon R_{1,\mathbb{F}_p} \to R_{2,\mathbb{F}_p}$ has rank $151$, then over $\mathbb{C}$:*
   $$V \cdot V = B \quad (\dim_{\mathbb{C}} = 650) \qquad \text{and} \qquad L_{v_0} \colon R_1 \hookrightarrow B \text{ is injective.}$$
3. *Under (2), $\operatorname{End}_{\mathrm{IVHS}}(T_{\mathbb{C}}) = \mathbb{C}$, where $T_{\mathbb{C}} = R_0 \oplus R_1 \oplus B \oplus R_3 \oplus R_4$.*
4. *(Regular analogue.) For a regular witness $X_4^{\mathrm{reg}}$ with $\dim R_{1,\mathbb{F}_p} = 151$, $\dim R_{2,\mathbb{F}_p} = 651$, $\dim(R_{1,\mathbb{F}_p}^2) = 651$, and $\operatorname{rank}_{\mathbb{F}_p}(L_{v_0} \colon R_1 \to R_2) = 151$, we have $\operatorname{End}_{\mathrm{IVHS}}(H^4_{\mathrm{prim}}(X_4^{\mathrm{reg}}, \mathbb{C})) = \mathbb{C}$.*

*Proof.*
1. The space $J^{(1,2)}$ is spanned by the $25$ elements $y_a Q_b$ ($0 \le a, b \le 4$) and the $100$ elements $x_k \partial_{x_j} F = 2 \sum_{a=0}^4 y_a x_k (M_a x)_j$. Modulo $T_{\mathrm{fix}} = \{y_0\text{-free forms}\}$, the $y_0$-coefficients of $J^{(1,2)}$ are spanned by $Q_1, Q_2, Q_3, Q_4$ (from $y_0 Q_b$, $b \ge 1$; note $Q_0$ vanishes on $\ker M_0$) and the $100$ forms $2 x_k (M_0 x)_j$. Since $\operatorname{rank} M_0 = 6$ with $\ker M_0 = \{x_4 = \dots = x_9 = 0\}$, the forms $2 x_k (M_0 x)_j$ span precisely the $45$-dimensional ideal of all quadratic forms on $\mathbb{C}^{10}$ vanishing on $\ker M_0$, while $Q_1, \dots, Q_4$ restrict to $\operatorname{span}(B_1, B_2, B_3, B_4) \subset \operatorname{Sym}^2(\ker M_0^\vee)$ (of dimension $4$ by Definition 1.1(2)). Thus $T_{\mathrm{fix}} + J^{(1,2)} = \widetilde{V}$ has dimension $220 + 45 + 4 = 269$, and since $\dim J^{(1,2)} = 125 - 1 = 124$ (Euler relation $\sum y_a Q_a = \frac{1}{2}\sum x_j \partial_{x_j} F$), $\dim V = 269 - 124 = 145$.

2. Consider the finitely generated $\mathbb{Z}_{(p)}$-modules $R_{1,\mathbb{Z}_{(p)}}$, $R_{2,\mathbb{Z}_{(p)}}$, and $R_{1,\mathbb{Z}_{(p)}} / V_{\mathbb{Z}_{(p)}}$. Their generic-fiber $\mathbb{Q}$-dimensions ($151, 651, 6$) agree with their special-fiber $\mathbb{F}_p$-dimensions ($151, 651, 6$). By Nakayama's lemma, a finitely generated module over a DVR whose generic and special fiber dimensions match is **free**; hence $R_{1,\mathbb{Z}_{(p)}} \cong \mathbb{Z}_{(p)}^{151}$, $R_{2,\mathbb{Z}_{(p)}} \cong \mathbb{Z}_{(p)}^{651}$, and $V_{\mathbb{Z}_{(p)}} \cong \mathbb{Z}_{(p)}^{145}$ is a direct summand of $R_{1,\mathbb{Z}_{(p)}}$ compatible with base change to $\mathbb{Q}$ and $\mathbb{F}_p$. By lower semicontinuity of matrix rank, the certified modular ranks give $\dim_{\mathbb{C}}(V \cdot V) \ge 650$ and $\operatorname{rank}_{\mathbb{C}}(L_{v_0} \colon R_1 \to R_2) = 151$. On the other hand, because $\delta_1$ stays a flat Hodge class of type $(2, 2)$ throughout $\widetilde{\mathcal{X}}_{c=4}$, Griffiths transversality forces $V \cdot \delta_1 = 0$ in $R_3$; by Macaulay duality, $V \cdot R_1 \subseteq \delta_1^\perp = B$ ($\dim B = 650$). Combining $650 \le \dim(V \cdot V) \le \dim(V \cdot R_1) \le \dim B = 650$ gives $V \cdot V = V \cdot R_1 = B$ and $L_{v_0}(R_1) \subset B$ injective.

3. Let $\psi = (\psi_0, \psi_1, \psi_2, \psi_3, \psi_4) \in \operatorname{End}_{\mathrm{IVHS}}(T_{\mathbb{C}})$ be any degree-$0$ endomorphism commuting with multiplication by $V$: $\psi_{k+1}(v \cdot x) = v \cdot \psi_k(x)$ for all $v \in V$ and $x \in T^k$. Subtracting $\psi_0(1) \cdot \mathrm{id}$, assume $\psi_0 = 0$.
   - Since $R_0 = \mathbb{C} \cdot 1$, for every $v \in V$ we have $\psi_1(v) = \psi_1(v \cdot 1) = v \cdot \psi_0(1) = 0$; hence $\psi_1|_V = 0$.
   - For every $v, w \in V$, $\psi_2(v \cdot w) = v \cdot \psi_1(w) = 0$; since $V \cdot V = B$, this forces $\psi_2 = 0$ on $B$.
   - For every $\alpha \in R_1$, $v_0 \cdot \psi_1(\alpha) = \psi_2(v_0 \cdot \alpha) = 0$ (since $v_0 \cdot \alpha \in B$ and $\psi_2 = 0$). Because $L_{v_0} \colon R_1 \to B$ is injective, $\psi_1(\alpha) = 0$ for **all** $\alpha \in R_1$ (overcoming the $145 < 151$ first-arrow shortfall!).
   - Because $\delta_1^2 = 32 \neq 0$, the Macaulay pairing restricts to a nondegenerate pairing on $B$; under the perfect pairings $R_1 \times R_3 \to R_4$ and $B \times B \to R_4$, the adjoint of the injective map $L_{v_0} \colon R_1 \hookrightarrow B$ is the multiplication map $L_{v_0} \colon B \twoheadrightarrow R_3$, which is therefore **surjective**! For every $b \in B$, $\psi_3(v_0 \cdot b) = v_0 \cdot \psi_2(b) = 0$, so $\psi_3 = 0$ on $R_3$.
   - Finally, since $V \neq 0$ and the pairing $R_1 \times R_3 \to R_4$ is perfect, $V \cdot R_3 = R_4$, so $\psi_4(v \cdot \beta) = v \cdot \psi_3(\beta) = 0$ gives $\psi_4 = 0$.
   Thus $\psi = 0$, proving $\operatorname{End}_{\mathrm{IVHS}}(T_{\mathbb{C}}) = \mathbb{C}$.

4. The regular proof is identical (and shorter), replacing $V$ by $R_1$ and $B$ by $R_2$ ($\dim 651$). $\square$

### 5.3 Fixed-Part Irreducibility, Five-Line Reflection-Normalizer Lemma, and $\mathrm{SO}(954)$

**Lemma 5.3 (Irreducibility and classification-free $\mathrm{SO}(954)$).** *Let $\mathcal{T} \to S$ be a polarized variation of Hodge structure of weight $4$ on a smooth irreducible quasi-projective complex base $S$, with orthogonal monodromy group $\mathrm{Mon}^\circ(\mathcal{T}) \subseteq \mathrm{SO}(T)$.*
1. *(Deligne Fixed Part.) If $\operatorname{End}_{\mathrm{IVHS}}(T_{t_0,\mathbb{C}}) = \mathbb{C}$ at some $t_0 \in S$, then $T_{t_0,\mathbb{C}}$ is irreducible under $G = \mathrm{Mon}^\circ(\mathcal{T})_{\mathbb{C}}$ (and remains irreducible after passing to any finite étale cover of $S$).*
2. *(Reflection-Normalizer Lemma.) Suppose $T_{\mathbb{C}}$ is $G$-irreducible and there exists a non-isotropic vector $\gamma \in T_{\mathbb{C}}$ ($\langle \gamma, \gamma \rangle \neq 0$) whose orthogonal reflection $s_\gamma(x) = x - 2 \frac{\langle x, \gamma \rangle}{\langle \gamma, \gamma \rangle} \gamma$ normalizes $G$. Then $G = \mathrm{SO}(T_{\mathbb{C}})$.*

*Proof.*
1. Replace $S$ by a finite étale cover on which the full algebraic monodromy group is connected, equal to $G = \mathrm{Mon}^\circ(\mathcal{T})_{\mathbb{C}}$ (this preserves the tangent IVHS at $t_0$). By Deligne's semisimplicity and Theorem of the Fixed Part [21, Theorems 4.1.1 and 4.2.6], the commutant $A := \operatorname{End}_G(T_{t_0,\mathbb{C}})$ is a finite-dimensional semisimple $\mathbb{C}$-algebra carrying a constant weight-$0$ polarized Hodge structure whose $(0,0)$-subalgebra $A^{(0,0)}$ embeds into $\operatorname{End}_{\mathrm{IVHS}}(T_{t_0,\mathbb{C}}) = \mathbb{C}$. The connected Hodge torus $U(1)$ acts on $A$ by algebra automorphisms, so it fixes every central idempotent of $A$ and acts on each simple matrix factor $M_n(\mathbb{C})$ by inner automorphisms $\operatorname{Ad}(\operatorname{diag}(z^{a_1}, \dots, z^{a_n}))$, whose fixed subalgebra has dimension at least $n$ (containing the diagonal matrices). Therefore $\dim_{\mathbb{C}} A^{(0,0)} \ge \sum_i n_i$. Since $\dim_{\mathbb{C}} A^{(0,0)} = 1$, there is a single factor with $n_1 = 1$, i.e., $A = \mathbb{C}$, proving $T_{t_0,\mathbb{C}}$ is $G$-irreducible.
2. Normalize $\langle \gamma, \gamma \rangle = 1$ and put $U := \gamma^\perp \subset T_{\mathbb{C}}$, so $\mathfrak{so}(T_{\mathbb{C}}) = (\gamma \wedge U) \oplus \bigwedge^2 U$ (identifying $\mathfrak{so}(T_{\mathbb{C}}) \cong \bigwedge^2 T_{\mathbb{C}}$). Conjugation by $s_\gamma$ preserves the Lie algebra $\mathfrak{g} = \operatorname{Lie}(G)$ and acts as $+1$ on $\bigwedge^2 U$ and $-1$ on $\gamma \wedge U$. Decompose $\mathfrak{g} = \mathfrak{g}_+ \oplus \mathfrak{g}_-$ into its $\pm 1$-eigenspaces, so $\mathfrak{g}_+ \subseteq \bigwedge^2 U$ and $\mathfrak{g}_- = \gamma \wedge A$ for a linear subspace $A \subseteq U$. Because $[\mathfrak{g}_+, \mathfrak{g}_-] \subseteq \mathfrak{g}_-$, the subalgebra $\mathfrak{g}_+$ preserves $A$. Moreover, $(\gamma \wedge A)(\gamma) = A$ and $(\gamma \wedge A)(A) \subseteq \mathbb{C}\gamma$, so the nonzero subspace $\mathbb{C}\gamma \oplus A \subseteq T_{\mathbb{C}}$ is invariant under both $\mathfrak{g}_+$ and $\mathfrak{g}_-$, hence $\mathfrak{g}$-invariant. Because $G$ is connected, $G$-irreducibility of $T_{\mathbb{C}}$ is equivalent to $\mathfrak{g}$-irreducibility, so $\mathbb{C}\gamma \oplus A = T_{\mathbb{C}}$, forcing $A = U$ and $\gamma \wedge U \subseteq \mathfrak{g}$. Taking Lie brackets $[\gamma \wedge u, \gamma \wedge v] = -u \wedge v$ spans all of $\bigwedge^2 U$, so $\mathfrak{g} = \mathfrak{so}(T_{\mathbb{C}})$ and $G = \mathrm{SO}(T_{\mathbb{C}})$. $\square$

*Proof of Theorem C.* Part (1) is Lemma 5.1. For Part (2), by Proposition 5.2 and Theorem D, $\operatorname{End}_{\mathrm{IVHS}}(T_{t_0,\mathbb{C}}) = \mathbb{C}$ at our certified witness $t_0 \in \widetilde{\mathcal{X}}_{c=4}(\mathbb{Q})$, so $T_{\mathbb{C}}$ is irreducible under $G = \mathrm{Mon}^\circ(\widetilde{\mathcal{X}}_{c=4}|_{\delta_1^\perp})_{\mathbb{C}}$ by Lemma 5.3(1). Let $X_4^0 = Q_0 \cap Q_1^0 \cap \dots \cap Q_4^0$ be the certified boundary single-ODP witness of Theorem D inside the fixed-$Q_0$ affine space $\mathbb{A}^{220}$, with unique reduced ordinary double point $x_* \notin \Pi_0$ (Milnor number $1$) and $\nabla Q_4^0(x_*) = 0$. Since $\widetilde{\mathcal{X}}_{c=4} \subset \mathbb{A}^{220}$ is nonempty and Zariski open, a general affine line $L \subset \mathbb{A}^{220}$ through $X_4^0$ with perturbation $\delta Q_4(x_*) \neq 0$ lies in $\widetilde{\mathcal{X}}_{c=4}$ for all $t \neq 0$ in a punctured disk $\Delta^* \subset L$, smooths the ODP $x_*$ transversely as $z_1^2 + \dots + z_5^2 + t = 0$, and maintains $X_t \cap \Pi_0 = \emptyset$ across $\Delta$. Choosing maximal isotropic $2$-planes $\Lambda_{1,\pm} \subset Q_{4,0}$ avoiding $\rho_1(x_*)$ (a nonempty Zariski-open condition on $\mathrm{OG}_\pm(3,6)$), the coned $6$-planes $\mathbb{P}^6_{1,\pm} = \operatorname{Join}(\Pi_0, \Lambda_{1,\pm})$ avoid $x_*$, so the cycle family $\mathcal{S}_{1,\pm} = (\mathbb{P}^6_{1,\pm} \times \Delta) \cap \mathcal{X}_L$ stays inside the smooth locus disjoint from a vanishing ball $B_\varepsilon(x_*)$ around $(0, x_*)$. Consequently $\langle \delta_1, \gamma \rangle = 0$ for the local vanishing $4$-sphere $\gamma \in H^4_{\mathrm{prim}}(X_t, \mathbb{Z})$ ($\gamma^2 = +2$), i.e., $\gamma \in \delta_1^\perp = T_t$, and the local Picard--Lefschetz reflection $s_\gamma$ fixes $\delta_1$ and preserves $T_t$. Since $G$ is normal in the full algebraic monodromy group $\overline{\rho(\pi_1(\widetilde{\mathcal{X}}_{c=4}))}^{\mathrm{Zar}}$, the reflection $s_\gamma$ normalizes $G$. Applying Lemma 5.3(2) yields $\mathrm{Mon}^\circ(\widetilde{\mathcal{X}}_{c=4}|_{\delta_1^\perp}) = \mathrm{SO}(954)$, hence $\mathrm{MT}^{\mathrm{der}}_{\mathrm{gen}}(T_t) = \mathrm{SO}(954)$. (Identically, using the regular witness and regular single-ODP witness of Theorem D, Proposition 5.2(4) and Lemma 5.3 yield a classification-free proof of $\mathrm{Mon}^\circ(\mathcal{U}_{\mathrm{reg}}) = \mathrm{SO}(955)$.)

**Corollary 5.4 (Proof of Theorem C(3)).** At a very general $t \in \widetilde{\mathcal{X}}_{c=4}$, $\mathrm{MT}^{\mathrm{der}}(T_t) = \mathrm{SO}(954)$, so $T_t$ contains no nonzero Hodge classes and $\operatorname{Hdg}^4(X_t, \mathbb{Q}) = \mathbb{Q}h^2 \oplus \mathbb{Q}\delta_1$ has rank $2$. Let $V_1 = H^1(C^{(1)}_t, \mathbb{Q})$ (or more generally the cohomology of any SV1 variety $V$), put $G_1 := \mathrm{MT}^{\mathrm{der}}(V_1)$, and let $H := \mathrm{MT}^{\mathrm{der}}(T_t \oplus V_1) \subseteq \mathrm{SO}(954) \times G_1$ with projections $p_1 \colon H \twoheadrightarrow \mathrm{SO}(954)$ and $p_2 \colon H \twoheadrightarrow G_1$. Conjugation by the joint Deligne Hodge cocharacter $h \colon \mathbb{S} \to \mathrm{MT}(T_t \oplus V_1)_{\mathbb{R}}$ endows $\mathfrak{h} := \operatorname{Lie}(H) \subseteq \mathfrak{so}(T_t) \oplus \mathfrak{g}_1$ ($\mathfrak{g}_1 := \operatorname{Lie}(G_1)$) with a weight-$0$ rational Hodge structure for which $dp_1 \colon \mathfrak{h} \twoheadrightarrow \mathfrak{so}(T_t)$ and $dp_2 \colon \mathfrak{h} \twoheadrightarrow \mathfrak{g}_1$ are morphisms of Hodge structures. Because $\mathfrak{so}(T_t)$ is simple, the ideal $\mathfrak{k}_1 := \mathfrak{h} \cap (\mathfrak{so}(T_t) \oplus 0)$ is either $\mathfrak{so}(T_t) \oplus 0$ (forcing $\mathfrak{h} = \mathfrak{so}(T_t) \oplus \mathfrak{g}_1$) or $0$. In the latter case, $dp_2 \colon \mathfrak{h} \xrightarrow{\sim} \mathfrak{g}_1$ would be an isomorphism of Hodge structures, so $dp_1 \circ (dp_2)^{-1} \colon \mathfrak{g}_1 \twoheadrightarrow \mathfrak{so}(T_t)$ would be a surjective morphism of rational Hodge structures. However, by Deligne's axiom SV1 [22, §1.1], the adjoint Hodge structure on $\mathfrak{g}_1 = \operatorname{Lie}(\mathrm{MT}^{\mathrm{der}}(V_1))$ has Hodge weights restricted to $\{(-1,1), (0,0), (1,-1)\}$, whereas the simple Lie algebra $\mathfrak{so}(T_t) \cong \bigl(\bigwedge^2 T_t\bigr)(4)$ (with Tate twist $(4)$ since $T_t$ has weight $4$) has a nonzero $(3,-3)$ piece $(T_t^{4,0} \wedge T_t^{3,1})(4)$ of dimension $151$ and a nonzero $(2,-2)$ piece $(T_t^{4,0} \wedge T_t^{2,2} \oplus \bigwedge^2 T_t^{3,1})(4)$ of dimension $650 + \binom{151}{2} = 11{,}975$. No surjective morphism of Hodge structures $\mathfrak{g}_1 \twoheadrightarrow \mathfrak{so}(T_t)$ can exist; hence $\mathfrak{h} = \mathfrak{so}(T_t) \oplus \mathfrak{g}_1$, and connectedness of $H$, $\mathrm{SO}(954)$, and $G_1$ gives the product splitting:
$$\mathrm{MT}^{\mathrm{der}}\bigl(T_t \oplus H^1(C^{(1)}_t)\bigr) = \mathrm{SO}(954) \times \mathrm{MT}^{\mathrm{der}}\bigl(H^1(C^{(1)}_t)\bigr).$$
In any Künneth summand of $H^{2p}(X_t^a \times \widetilde{Y}_t^b, \mathbb{Q})(p)$ for $0 \le b \le 3$ and $a + b \le 953$, the non-algebraic factor has the form $T_t^{\otimes r} \otimes H^1(C^{(1)}_t)^{\otimes s}$ with $r \le a + b \le 953 < 954$ and $s \le b \le 3$ even, forcing $s \in \{0, 2\}$. By the product splitting, Hodge classes are tensor products of $\mathrm{SO}(954)$-invariants in $T_t^{\otimes r}$ (all polynomials in the algebraic pairing $q_T$ by Weyl FFT [18], since $r < 954$ excludes the determinant tensor $\bigwedge^{954} T_t$) and Hodge classes in $H^1(C^{(1)}_t)^{\otimes s}$ (which for $s = 0$ are $\mathbb{Q}$ and for $s = 2$ are unconditionally algebraic by the Lefschetz $(1,1)$ theorem on $C^{(1)}_t \times C^{(1)}_t$, transported to $\widetilde{Y}_t^2$ via the blowup correspondence). The product extension with an SV1 variety $V$ follows identically. $\square$

---

## 6. Certified Integral $\mathbb{Q}$-Witnesses and Exact Projective/Modular Verification (Proof of Theorem D)

### 6.1 Symmetric Restriction Module Smoothness and Unique-ODP Certificate

To certify Definition 1.1 and the single-ODP boundary geometry over $\overline{\mathbb{F}}_p$ (and hence over $\mathbb{C}$ by properness over $\mathbb{Z}_{(p)}$) without forming high-degree adjugate or Hessian ideals in $N = 10$ variables, we use the following exact coherent-sheaf criterion.

**Lemma 6.1 (Symmetric restriction module criterion).** *Over any field $k$ of characteristic $\neq 2$, let $M(y) = \sum_{a=0}^4 y_a M_a$ be a symmetric $N \times N$ linear matrix on $\mathbb{P}^4_k$, and let $\mathcal{M}_{\mathrm{sym}}$ be the coherent sheaf on $\mathbb{P}^4_k$ defined as the cokernel of the morphism*
$$\bigl(\mathfrak{sl}_N \otimes \mathcal{O}_{\mathbb{P}^4}(-1)\bigr) \oplus \mathcal{O}_{\mathbb{P}^4}^{\oplus 5} \longrightarrow S^2(k^N)^\vee \otimes \mathcal{O}_{\mathbb{P}^4}, \qquad (A, c_0, \dots, c_4) \longmapsto \tfrac{1}{2}\bigl(A^T M(y) + M(y) A\bigr) + \sum_{a=0}^4 c_a M_a.$$
*If a point $y \in \mathbb{P}^4(\bar{k})$ satisfies $y \notin \operatorname{Supp}(\mathcal{M}_{\mathrm{sym}})$, then the linear restriction map $\operatorname{span}(Q_0, \dots, Q_4) \to S^2(\ker M(y)^\vee)$ is surjective. Consequently:*
1. *$\operatorname{corank} M(y) \le 2$ (since $\dim S^2(K^\vee) = \binom{c+1}{2} \ge 6 > 4$ for $c \ge 3$ and $Q_y|_K = 0$);*
2. *if $\operatorname{corank} M(y) = 2$, then $T_y \mathbb{P}^4 \twoheadrightarrow S^2(\ker M(y)^\vee)$ is surjective, so $C$ is smooth of codimension $3$ and transverse to $D_{N-2}^\circ$ at $y$, and $X \cap \mathbb{P}(\ker M(y)) = \emptyset$;*
3. *if $\operatorname{corank} M(y) = 1$, then $\mathbb{P}(\ker M(y)) \notin X$.*

*Proof.* Pair $S^2(k^N)^\vee$ with $S^2(k^N)$ via the symmetric trace pairing $(T, S) \mapsto \operatorname{Tr}(T S)$ ($\operatorname{char} k \neq 2$). Since $T$ and $M(y)$ are symmetric, $\operatorname{Tr}\bigl(T \cdot \tfrac{1}{2}(A^T M(y) + M(y) A)\bigr) = \operatorname{Tr}(T M(y) A)$. Hence an element $T \in S^2(\bar{k}^N)$ lies in the dual fiber $(\mathcal{M}_{\mathrm{sym}}|_y)^\vee$ if and only if $\operatorname{Tr}(T M(y) A) = 0$ for all $A \in \mathfrak{sl}_N$ (equivalently $T M(y) = \lambda I_N$ for some $\lambda \in \bar{k}$) and $\operatorname{Tr}(T M_a) = 0$ for $a = 0, \dots, 4$. When $M(y)$ is singular, $T M(y) = \lambda I_N$ forces $\lambda = 0$ unconditionally, so $T M(y) = M(y) T = 0$, meaning $T$ is a symmetric tensor in $S^2(K_y)$ ($K_y = \ker M(y)$) annihilating the image of $\operatorname{span}(Q_0, \dots, Q_4) \to S^2(K_y^\vee)$. (When $M(y)$ is invertible and $\operatorname{char} k \nmid N$, $N\lambda = \operatorname{Tr}(T M(y)) = \sum_a y_a \operatorname{Tr}(T M_a) = 0$ forces $\lambda = 0$ and $T = 0$.) Thus $\mathcal{M}_{\mathrm{sym}}|_y = 0$ forces surjectivity of $\operatorname{span}(Q_0, \dots, Q_4) \to S^2(K_y^\vee)$, immediately yielding (1)--(3). $\square$

To certify $\operatorname{Supp}(\mathcal{M}_{\mathrm{sym}})$ globally over $\overline{\mathbb{F}}_p$ (with $p \nmid 2N$), we partition $\mathbb{P}^4 \setminus \{y_0\}$ ($y_0 = [1:0:0:0:0]$) into the four disjoint affine strata
$$U_c := \{y_1 = \dots = y_{c-1} = 0,\; y_c = 1\} \subset \mathbb{P}^4 \qquad (c = 1, 2, 3, 4)$$
with affine coordinates $(y_0, y_{c+1}, \dots, y_4)$:
- **Smooth corank-four witnesses ($y_0 = [1:0:0:0:0]$):** Verifying via a module Gröbner basis in `Singular 4.3.2` that every standard basis vector of $S^2(\mathbb{F}_p^N)^\vee$ reduces to $0$ on each of $U_1, U_2, U_3, U_4$ proves $\operatorname{Supp}(\mathcal{M}_{\mathrm{sym},\mathbb{F}_p}) \subseteq \{y_0\}$ over $\overline{\mathbb{F}}_p$. Combined with the $4 \times 4$ `b_job` check on $B(y')$ (rank $\ge 2$ everywhere, saturated $I_3(B)$ with Hilbert function $(1, 4, 10, 10, \dots)$, singular scheme $\mathrm{Sing}(S_{4,\mathbb{F}_p})$ equal scheme-theoretically to the $10$ reduced ODPs $\Sigma_{10,\mathbb{F}_p}$ with rank-$3$ Hessian at every point, and $X_{\mathbb{F}_p} \cap \Pi_0 = \emptyset$), this certifies Definition 1.1 and geometric smoothness of $X_{2m}$ over $\overline{\mathbb{F}}_p$.
  To lift Definition 1.1 to $\mathbb{C}$ without missing generic bad points specializing to $y_0$, work over the DVR $R = \mathbb{Z}_{(p)}$ ($p \nmid 2N$) and blow up the constant section $\sigma_0 \colon \operatorname{Spec} R \to \mathbb{P}^4_R$ at $y_0$ to form the proper $R$-scheme $\beta_1 \colon \mathcal{B}_1 = \operatorname{Bl}_{\sigma_0}(\mathbb{P}^4_R) \to \mathbb{P}^4_R$ with relative exceptional divisor $\mathcal{P}_0 \cong \mathbb{P}^3_R$.
  Because $\det A_0 = \pm 1 \in R^\times$ in our witnesses, the open neighborhood $\mathcal{V}_0 = \{y_0 = 1,\; \det(A_0 + A_1(y')) \neq 0\} \subset \mathbb{P}^4_R$ contains $\sigma_0$, and on $\mathcal{W}_0 := \beta_1^{-1}(\mathcal{V}_0)$ the block Schur complement of Proposition 2.2(1) holds over $\mathcal{O}_{\mathcal{W}_0}$, giving $M \sim \operatorname{diag}(A_0 + u A_1,\; u \widetilde{S})$ with $\widetilde{S} = S/u = B(\bar{y}') + u R(u, \bar{y}')$ restricting to $B$ on $\mathcal{P}_0 = \{u = 0\}$.
  Define $\mathcal{Z}_{\mathrm{det}} \subset \mathcal{B}_1$ on $\mathcal{B}_1 \setminus \mathcal{P}_0 \cong \mathbb{P}^4_R \setminus \sigma_0$ as the closed subscheme cut out by $I_{N-1}(M)$ and the $3 \times 3$ minors of its relative Jacobian matrix over $R$ (set-theoretically, where $\operatorname{corank} M \ge 3$ or $\operatorname{corank} M = 2$ with $T\mathbb{P}^4_k \to S^2(\ker M^\vee)$ non-surjective), and on $\mathcal{W}_0$ as the closed subscheme cut out by $I_3(\widetilde{S})$ and the $3 \times 3$ minors of its relative Jacobian matrix along $\mathcal{B}_1 / R$ (set-theoretically, where $\operatorname{rank} \widetilde{S} \le 1$ or $\operatorname{rank} \widetilde{S} = 2$ with $T\mathcal{B}_{1,k} \to S^2(\ker \widetilde{S}^\vee)$ non-surjective).
  On the overlap $\mathcal{W}_0 \setminus \mathcal{P}_0$, $u$ is a unit and $d(u\widetilde{S})|_{\ker\widetilde{S}} = u\,d\widetilde{S}|_{\ker\widetilde{S}}$, so the two closed loci agree set-theoretically and glue to a closed subset $\mathcal{Z}_{\mathrm{det}} \subset \mathcal{B}_1$.
  On the special fiber $\mathcal{B}_{1,\mathbb{F}_p}$, $\mathcal{Z}_{\mathrm{det},\mathbb{F}_p} \setminus \mathcal{P}_{0,\mathbb{F}_p} = \emptyset$ by Lemma 6.1(1)--(2), while on $\mathcal{P}_{0,\mathbb{F}_p}$ we have $\operatorname{rank} B_{\mathbb{F}_p} \ge 2$ everywhere and at each of the $10$ reduced ODPs of $S_{4,\mathbb{F}_p}$ the rank-$3$ Hessian makes the differentials $da, db, dc$ of the $2 \times 2$ Schur-complement block of $\widetilde{S}$ linearly independent already along $\mathcal{P}_{0,\mathbb{F}_p}$ (hence along $\mathcal{B}_{1,\mathbb{F}_p}$), proving relative transversality and $\mathcal{Z}_{\mathrm{det},\mathbb{F}_p} \cap \mathcal{P}_{0,\mathbb{F}_p} = \emptyset$.
  By properness of $\mathcal{B}_1 \to \operatorname{Spec} R$, $\mathcal{Z}_{\mathrm{det}} = \emptyset$ globally, forcing $\operatorname{rank} B_{\mathbb{C}} \ge 2$ everywhere on $P_{0,\mathbb{C}}$ and proving Definition 1.1(1) and (3) over $\mathbb{C}$.
  Likewise, the relative singular locus $\mathrm{Sing}(\mathcal{S}_4 / R) \subset \mathcal{P}_0$ is proper over $R$ with finite special fiber $\Sigma_{10,\mathbb{F}_p}$ of length $10$, hence finite over $R$, and contains the finite étale $R$-subscheme $\Sigma_{10,R} = V(I_3(B_R))$ (of rank $10$ by the Józefiak resolution as in Lemma 5.1(1)). Because the surjection of finitely generated $R$-modules $H^0(\mathrm{Sing}(\mathcal{S}_4 / R), \mathcal{O}) \twoheadrightarrow H^0(\Sigma_{10,R}, \mathcal{O}) \cong R^{10}$ is an isomorphism modulo $p$, it splits and has trivial kernel by Nakayama's lemma, giving $\mathrm{Sing}(\mathcal{S}_4 / R) = \Sigma_{10,R}$; openness of the rank-$3$ Hessian locus on the proper scheme $\Sigma_{10,R}$ then certifies $10$ reduced ODPs over $\mathbb{C}$.
  Finally, properness of $\Pi_0$ and $\mathcal{X}_{2m}$ over $R$ lifts $X_{2m,\mathbb{C}} \cap \Pi_0 = \emptyset$ (completing Definition 1.1(2)) and geometric smoothness of $X_{2m,\mathbb{C}}$ (as $\mathrm{Sing}(X_{2m,\mathbb{F}_p}) = \emptyset$ by Lemma 6.1(1)--(3) and $X_{2m,\mathbb{F}_p} \cap \Pi_0 = \emptyset$).
- **Corank-four boundary single-ODP witness ($y_0 = [1:0:0:0:0]$, $y_* = [0:0:0:0:1] \in U_4$):** Verifying that $\mathcal{M}_{\mathrm{sym}}|_{U_c} = 0$ on $U_1, U_2, U_3$ and that $y_0^8$ annihilates every generator of $\mathcal{M}_{\mathrm{sym}}|_{U_4}$ (a single-variable polynomial ring $\mathbb{F}_p[y_0]$) proves $\operatorname{Supp}(\mathcal{M}_{\mathrm{sym}}) \subseteq \{y_0, y_*\}$ over $\overline{\mathbb{F}}_p$. Combined with $X \cap \Pi_0 = \emptyset$, $\operatorname{rank} M(y_*) = 9$ with unique radical $x_* = [0:0:0:0:1:0:0:0:0:0]$, $\operatorname{rank} J_{Q_0,\dots,Q_3}(x_*) = 4$, $\nabla Q_4(x_*) = 0$, and nondegenerate $5 \times 5$ Hessian of $Q_4$ on $T_{x_*} W = \operatorname{span}(e_3, e_6, e_7, e_8, e_9)$, the projective singular subscheme $\mathcal{S} = \mathrm{Sing}(\mathcal{X}_4^0 / \operatorname{Spec}\mathbb{Z}_{(p)})$ has reduced length-$1$ special fiber $\{x_*\}$ and an integral section $x_* \in \mathcal{S}(\mathbb{Z}_{(p)})$, forcing $\mathrm{Sing}(X_{4,\mathbb{C}}^0) = \{x_*\}$ (Milnor number $1$) by upper semicontinuity and Nakayama's lemma.

### 6.2 Certified Witness Summary Tables and Replay Verification

All six height-one ($\{-1, 0, 1\}$) integral witnesses required by Theorems A--D are certified with zero floating-point arithmetic (`Python 3.12.3`, `SymPy 1.14.0`, `python-flint 0.9.0`, `Singular 4.3.2`) by two deterministic master scripts in `supplement.zip`: the regular pilot (`pilot_five_quadrics.py`) and the 12-case corank-four gate (`run_corank4_gate.py`, completing all 12 cases in $150.156\text{ s}$ wall time on $5$ CPU workers). All matrices are given verbatim in Appendix A.

**Table 3 (Regular five-quadrics certified witnesses, $r = 0$).**

| Witness | Prime $p$ | $\#X_{2m}(\mathbb{F}_p)$ | $\#\mathbb{P}^{2m}(\mathbb{F}_p)$ | $\#C(\mathbb{F}_p)$ (signs $\pm$) | $\#\widetilde{Y}_N(\mathbb{F}_p)$ | $\#\operatorname{Bl}_C\mathbb{P}^4(\mathbb{F}_p)$ | Exact Diff. | Projective & IVHS Certificates |
|---|---|---|---|---|---|---|---|---|
| Reg. $N=8$, seed `4` | $3$ | $12$ | $13$ | $4$ ($2+, 2-$) | $166$ | $169$ | $-1$ | Smooth $X_2, C$; $P_C(t) = 84t - 294$, $g = 295$ |
| Reg. $N=8$, seed `4` | $7$ | $56$ | $57$ | $11$ ($6+, 5-$) | $3410$ | $3417$ | $-1$ | Smooth $X_2, C$; $P_C(t) = 84t - 294$, $g = 295$ |
| Reg. $N=10$, seed `18` | $3$ | $128$ | $121$ | $6$ ($3+, 3-$) | $200$ | $193$ | $+7$ | Smooth $X_4, C$; $P_C(t) = 165t - 825$, $g = 826$ |
| Reg. $N=10$, seed `18` | $7$ | $2735$ | $2801$ | $10$ ($6+, 4-$) | $3295$ | $3361$ | $-66$ | Smooth $X_4, C$; $P_C(t) = 165t - 825$, $g = 826$ |
| Reg. $N=10$, seed `18` | $1009, 1013$ | — | — | — | — | — | — | IVHS: $R_1=151, R_2=651, R_1^2=651, \operatorname{rk} L_{y_1 x_9^2}=151$ |
| Reg. ODP $N=10$, seed `5` | $3$ | $125$ | $121$ | — | — | — | — | Unique ODP $[1:0:\dots:0]$; $M_4$ $9\times 9$ minor $-5$; ODP det $1$; sat. grad HP $165t - 824$ |

*(Note: For $N = 8$, $m = 1$ gives $p^{m-2} = p^{-1}$, so at $p = 3$, $12 - 13 = 3^{-1}(166 - 169) = -1$, and at $p = 7$, $56 - 57 = 7^{-1}(3410 - 3417) = -1$; for $N = 10$, $m = 2$ gives $p^{m-2} = 1$, so $128 - 121 = 200 - 193 = 7$ at $p = 3$ and $2735 - 2801 = 3295 - 3361 = -66$ at $p = 7$. Regular geometry certificates check $I_{N-1}(M)$ vs. $\nabla(\det M)$ Hilbert numerators and ten principal $3 \times 3$ Hessian minors in `Singular 4.3.2`.)*

**Table 4 (Non-regular corank-four certified witnesses, $r = 1$, $y_0 = [1:0:0:0:0]$).**

| Witness | Check | Prime(s) | Exact Certified Output |
|---|---|---|---|
| Smooth c4 $N=8$, seed `9` | $\mathbb{F}_3$ Census & Splitting | $3$ | $\#X_2 = 14$, $\#C^\circ = 4$ ($2+, 2-$), $\#\Sigma = 2$, $\#\widetilde{E}_{y_0} = 64 = \#\operatorname{Bl}_\Sigma\mathbb{P}^3$, $\#\widetilde{Y}_8 = 226$, $\#B_2 = 232$, $\det A_0 = +1$; $14 - 13 = 3^{-1}(226 - 232) + 3(+1) = +1$ |
| Smooth c4 $N=8$, seed `9` | Singular Geometry | $3$ | `hilb(I,2)=1,3,6,0`, $10$ reduced ODPs, $X\cap\Pi_0=\emptyset$, $P_C(t)=84t-294$, $\mathcal{M}_{\mathrm{sym}}|_{U_1,\dots,U_4}=0$, smooth $C^{(1)}$ ($\delta=15, g=280$), smooth $X_2$ |
| Smooth c4 $N=8$, seed `9` | Frobenius Primitivity | $3,5,17,19,29$ | Cycle lengths `(1,1,4,4)`, `(1,3,6)`, `(1,9)`, `(1,2,7)`, `(3,7)` on $\Sigma_{10}$; $\{1,9\}\cap\{3,7\}=\emptyset$ (transitive) + $7$-cycle ($p=29$, primitive) + $10 \nmid 84 \implies C^{(1)}_{\overline{\mathbb{Q}}}$ connected |
| Smooth c4 $N=10$, seed `14` | $\mathbb{F}_3$ Census & Splitting | $3$ | $\#X_4 = 129$, $\#C^\circ = 8$ ($2+, 6-$), $\#\Sigma = 0$, $\#\widetilde{E}_{y_0} = 40 = \#\operatorname{Bl}_\Sigma\mathbb{P}^3$, $\#\widetilde{Y}_{10} = 255$, $\#B_2 = 256$, $\det A_0 = -1$ ($c_1 = (-1)^3(-1) = +1$); $129 - 121 = (255 - 256) + 9(+1) = +8$ |
| Smooth c4 $N=10$, seed `14` | Singular Geometry | $3$ and $1009$ | `hilb(I,2)=1,3,6,0`, $10$ reduced ODPs, $X\cap\Pi_0=\emptyset$, $P_C(t)=165t-825$, $\mathcal{M}_{\mathrm{sym}}|_{U_1,\dots,U_4}=0$, smooth $C^{(1)}$ ($\delta=15, g=811$), smooth $X_4$ |
| Smooth c4 $N=10$, seed `14` | Frobenius Primitivity | $3, 7$ | Cycle lengths `(4,6)` at $p=3$ and `(3,7)` at $p=7$ on $\Sigma_{10}$; $\{4,6\}\cap\{3,7\}=\emptyset$ (transitive) + $7$-cycle ($p=7$, primitive) + $10 \nmid 165 \implies C^{(1)}_{\overline{\mathbb{Q}}}$ connected |
| Smooth c4 $N=10$, seed `14` | Cayley IVHS | $1009$ and $1013$ | $S^{(1,2)}=275$, $\operatorname{rk} J^{(1,2)}=124$, $R_1=151$, $\operatorname{rk}\widetilde{V}=\operatorname{rk}(\widetilde{V}+J^{(1,2)})=269$, $V=145$, $S^{(2,4)}=10725$, $\operatorname{rk} J^{(2,4)}=10074$, $R_2=651$, $R_1^2=651$, $V^2=V\cdot R_1=650$, $\operatorname{rk} L_{y_0 x_0 x_4}=151$ |
| Nodal c4 $N=10$, seed `79` | Singular ODP Cert. | $1009$ | $\operatorname{rk} M(y_0)=6$, $10$ reduced ODPs, $X\cap\Pi_0=\emptyset$, $\operatorname{rk} M(y_*)=9$ with radical $x_*=[0:0:0:0:1:0:0:0:0:0]$, $\nabla Q_4(x_*)=0$, $\operatorname{rk} J_{Q_0,\dots,Q_3}(x_*)=4$, $5\times 5$ Hessian on $(x_3,x_6,x_7,x_8,x_9)$ has exact $\mathbb{Z}$-det $256$, $\mathcal{M}_{\mathrm{sym}}|_{U_1,U_2,U_3}=0$, $y_0^8 \mathcal{M}_{\mathrm{sym}}|_{U_4}=0 \implies \mathrm{Sing}(X_{4,\mathbb{C}}^0)=\{x_*\}$ (Milnor number $1$) |

This completes the proof of Theorem D. $\square$

---

## References

1. J. Nagel, *Cohomology of Complete Intersections of Quadrics*, in *Perspectives on Four Decades of Algebraic Geometry, Vol. 2*, Progr. Math., Birkhäuser, 2024, pp. 209–230 (`arXiv:2305.14073`, DOI: `10.1007/978-3-031-66234-8_3`).
2. T. Terasoma, *Complete intersections of hypersurfaces — The Fermat case and the quadric case*, Japanese J. Math. (N.S.) **14** (1988), no. 2, 309–384 (DOI: `10.4099/math1924.14.309`).
3. S.-J. Kang, *Hodge Structure of a Complete Intersection of Quadrics in a Projective Space*, `arXiv:math/0702341` (2007).
4. R. Cheng and N. Olander, *Derived categories of quadric bundles and moduli stacks of spinor sheaves*, `arXiv:2602.20263` (2026).
5. R. Laterveer, *Algebraic cycles and intersections of three quadrics*, Math. Proc. Cambridge Philos. Soc. **173** (2022), 349–367 (DOI: `10.1017/s030500412100058x`).
6. M. Artin and D. Mumford, *Some elementary examples of unirational varieties which are not rational*, Proc. London Math. Soc. (3) **25** (1972), 75–95 (DOI: `10.1112/plms/s3-25.1.75`).
7. A. Beauville, *Le groupe de monodromie des familles universelles d'hypersurfaces et d'intersections complètes*, in *Complex Analysis and Algebraic Geometry*, Lecture Notes in Math. **1194**, Springer, 1986, pp. 8–18 (DOI: `10.1007/bfb0076991`).
8. T. Józefiak, *Ideals generated by minors of a symmetric matrix*, Comment. Math. Helv. **53** (1978), 595–607 (DOI: `10.1007/bf02566100`).
9. S. Bloch and V. Srinivas, *Remarks on correspondences and algebraic cycles*, Amer. J. Math. **105** (1983), 1235–1253 (DOI: `10.2307/2374341`).
10. Y. Miyaoka and S. Mori, *A numerical criterion for uniruledness*, Ann. of Math. (2) **124** (1986), 65–69 (DOI: `10.2307/1971387`).
11. J. Kollár and S. Mori, *Birational Geometry of Algebraic Varieties*, Cambridge Tracts in Math. **134**, Cambridge Univ. Press, 1998 (DOI: `10.1017/cbo9780511662560`).
12. P. Deligne, *La conjecture de Weil : I*, Publ. Math. IHÉS **43** (1974), 273–307 (DOI: `10.1007/bf02684373`).
13. P. Deligne, *La conjecture de Weil : II*, Publ. Math. IHÉS **52** (1980), 137–252 (DOI: `10.1007/bf02684780`).
14. W. Fulton, *Intersection Theory*, 2nd ed., Ergeb. Math. Grenzgeb. (3) **2**, Springer, 1998 (DOI: `10.1007/978-1-4612-1700-8`).
15. L. Ein, *Varieties with small dual varieties, I*, Invent. Math. **86** (1986), 63–74 (DOI: `10.1007/bf01391495`).
16. H. A. Hamm and Lê Dũng Tráng, *Un théorème de Zariski du type de Lefschetz*, Ann. Sci. École Norm. Sup. (4) **6** (1973), 317–355 (DOI: `10.24033/asens.1250`).
17. C. Voisin, *Hodge Theory and Complex Algebraic Geometry, I & II*, Cambridge Stud. Adv. Math. **76–77**, Cambridge Univ. Press, 2002–2003 (DOI: `10.1017/cbo9780511615344`, `10.1017/cbo9780511615177`).
18. R. Goodman and N. R. Wallach, *Symmetry, Representations, and Invariants*, Grad. Texts in Math. **255**, Springer, 2009 (DOI: `10.1007/978-0-387-79852-3`).
19. K. Konno, *Infinitesimal Torelli theorem for complete intersections in certain homogeneous Kähler manifolds*, Tohoku Math. J. **38** (1986), 609–624 (DOI: `10.2748/tmj/1178228413`).
20. K. Konno, *Infinitesimal Torelli theorem for complete intersections in certain homogeneous Kähler manifolds, III*, Tohoku Math. J. **43** (1991), 557–568 (DOI: `10.2748/tmj/1178227428`).
21. P. Deligne, *Théorie de Hodge : II*, Publ. Math. IHÉS **40** (1971), 5–57 (DOI: `10.1007/bf02684692`).
22. P. Deligne, *Variétés de Shimura : interprétation modulaire, et techniques de construction de modèles canoniques*, in *Automorphic Forms, Representations and $L$-Functions*, Proc. Symp. Pure Math. **33**, Part 2, Amer. Math. Soc., 1979, pp. 247–289 (DOI: `10.1090/pspum/033.2/546620`).

---

## Appendix A: Explicit Integral Witness Matrices and Finite-Field Verification Logs

All six integral witness quintuples $(M_0, M_1, M_2, M_3, M_4)$ ($Q_a(x) = x^T M_a x$) have entries strictly in $\{-1, 0, 1\}$ and are transcribed directly from the verified supplement modules (`five_quadrics_witnesses.py` and `corank4_witnesses.py`).

### A.1 Smooth Corank-Four Witness ($N = 8$, $m = 1$, `seed = 9`)

Basepoint $y_0 = [1:0:0:0:0]$, $Q_0(x) = 2(x_4 x_5 + x_6 x_7)$ ($\operatorname{rank} M_0 = 4$, $\det A_0 = +1$).

```text
M_0 =
   0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0
   0  0  0  0  0  1  0  0
   0  0  0  0  1  0  0  0
   0  0  0  0  0  0  0  1
   0  0  0  0  0  0  1  0
M_1 =
   1 -1  0 -1  1 -1  1  0
  -1 -1  0 -1  0  0  0 -1
   0  0 -1  1 -1  0 -1  0
  -1 -1  1  0 -1 -1 -1  0
   1  0 -1 -1  1 -1  1 -1
  -1  0  0 -1 -1 -1  1 -1
   1  0 -1 -1  1  1 -1  0
   0 -1  0  0 -1 -1  0 -1
M_2 =
  -1 -1  1 -1  1 -1  1  0
  -1  1 -1  0 -1  0 -1  1
   1 -1 -1  1  1 -1 -1  1
  -1  0  1  1 -1 -1  0  1
   1 -1  1 -1  1  1 -1  1
  -1  0 -1 -1  1  0  1  1
   1 -1 -1  0 -1  1 -1 -1
   0  1  1  1  1  1 -1  1
M_3 =
   0 -1 -1  1  1 -1  1  0
  -1  1  1  1  1  1 -1  0
  -1  1 -1  1  0  0 -1  0
   1  1  1 -1  1  1 -1  0
   1  1  0  1  1  0 -1  0
  -1  1  0  1  0 -1 -1 -1
   1 -1 -1 -1 -1 -1  0  0
   0  0  0  0  0 -1  0  0
M_4 =
  -1  0  1  0 -1  1 -1 -1
   0  0  1  0  0  0  1 -1
   1  1  1  1 -1  0  1 -1
   0  0  1 -1  0  1  0  1
  -1  0 -1  0  0 -1  1  0
   1  0  0  1 -1 -1  1  0
  -1  1  1  0  1  1 -1 -1
  -1 -1 -1  1  0  0 -1 -1
```

### A.2 Smooth Corank-Four Witness ($N = 10$, $m = 2$, `seed = 14`)

Basepoint $y_0 = [1:0:0:0:0]$, $Q_0(x) = 2(x_4 x_5 + x_6 x_7 + x_8 x_9)$ ($\operatorname{rank} M_0 = 6$, $\det A_0 = -1$).

```text
M_0 =
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  1  0  0  0  0
   0  0  0  0  1  0  0  0  0  0
   0  0  0  0  0  0  0  1  0  0
   0  0  0  0  0  0  1  0  0  0
   0  0  0  0  0  0  0  0  0  1
   0  0  0  0  0  0  0  0  1  0
M_1 =
   1  1  1  1  0 -1 -1  1  0  1
   1  1 -1  0  0  1 -1  0  0  1
   1 -1  0 -1 -1 -1  0  0 -1 -1
   1  0 -1 -1  1  0 -1  1  1  1
   0  0 -1  1 -1  0  0  1 -1  1
  -1  1 -1  0  0  0  0  0  0  0
  -1 -1  0 -1  0  0  0  0  1 -1
   1  0  0  1  1  0  0  0  0  0
   0  0 -1  1 -1  0  1  0 -1  0
   1  1 -1  1  1  0 -1  0  0  1
M_2 =
   0 -1  1 -1  0  1  0  1  0 -1
  -1  1  0  0 -1  0  1  1  0  0
   1  0  0  0  0  1 -1 -1  1  1
  -1  0  0  0  0 -1  0 -1 -1 -1
   0 -1  0  0  0 -1 -1  1  1  0
   1  0  1 -1 -1  1  0  0 -1 -1
   0  1 -1  0 -1  0 -1 -1 -1 -1
   1  1 -1 -1  1  0 -1  0  1  0
   0  0  1 -1  1 -1 -1  1 -1 -1
  -1  0  1 -1  0 -1 -1  0 -1 -1
M_3 =
   1  1  0  0  1  0 -1  1  1  1
   1 -1  1  1 -1  0  0  0 -1  0
   0  1  1  1  0  0  1 -1 -1  1
   0  1  1  0  0  0 -1  0 -1 -1
   1 -1  0  0 -1 -1  1 -1 -1  0
   0  0  0  0 -1  0  0 -1  1  0
  -1  0  1 -1  1  0 -1 -1  0  1
   1  0 -1  0 -1 -1 -1  0  1  0
   1 -1 -1 -1 -1  1  0  1  0 -1
   1  0  1 -1  0  0  1  0 -1  0
M_4 =
  -1 -1 -1  1 -1 -1 -1  1 -1  1
  -1  1  0  1  1  1  1 -1  1  0
  -1  0  0  0  0  0 -1  0 -1  1
   1  1  0  1  1  1 -1 -1  0 -1
  -1  1  0  1 -1  1 -1 -1 -1  1
  -1  1  0  1  1  0 -1 -1  0  1
  -1  1 -1 -1 -1 -1 -1 -1  0  0
   1 -1  0 -1 -1 -1 -1  0  1  1
  -1  1 -1  0 -1  0  0  1 -1  0
   1  0  1 -1  1  1  0  1  0 -1
```

### A.3 Corank-Four Boundary Single-ODP Witness ($N = 10$, $m = 2$, `seed = 79`)

Corank-four point $y_0 = [1:0:0:0:0]$ ($Q_0$ as in A.2); unique ODP $x_* = [0:0:0:0:1:0:0:0:0:0]$ at $y_* = [0:0:0:0:1]$ ($\operatorname{rank} M_4 = 9$, $\nabla Q_4(x_*) = 0$, $5 \times 5$ Hessian on $(x_3, x_6, x_7, x_8, x_9)$ has exact integral determinant $256$).

```text
M_0 =
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  0  0  0  0  0
   0  0  0  0  0  1  0  0  0  0
   0  0  0  0  1  0  0  0  0  0
   0  0  0  0  0  0  0  1  0  0
   0  0  0  0  0  0  1  0  0  0
   0  0  0  0  0  0  0  0  0  1
   0  0  0  0  0  0  0  0  1  0
M_1 =
  -1 -1 -1  1  1  1  1  0 -1 -1
  -1  0 -1  1  0  0 -1  1  1  1
  -1 -1 -1  1  0  1  1 -1  1  1
   1  1  1  1  0 -1  0 -1  1 -1
   1  0  0  0  0  0  0  0  0  0
   1  0  1 -1  0  1  0  0 -1 -1
   1 -1  1  0  0  0  0 -1  1  1
   0  1 -1 -1  0  0 -1  1 -1  1
  -1  1  1  1  0 -1  1 -1  1 -1
  -1  1  1 -1  0 -1  1  1 -1  0
M_2 =
  -1  1 -1  0  0 -1  0  1 -1 -1
   1  1  1  0  1 -1 -1 -1  0  0
  -1  1  0  0  0 -1 -1  1  0  0
   0  0  0 -1  0 -1 -1  1  0  0
   0  1  0  0  0  0  0  0  0  0
  -1 -1 -1 -1  0  1  1  1  0  1
   0 -1 -1 -1  0  1  1  0  0  0
   1 -1  1  1  0  1  0  1  0  0
  -1  0  0  0  0  0  0  0  1  0
  -1  0  0  0  0  1  0  0  0  0
M_3 =
  -1  0  1  0  0 -1 -1  1 -1  1
   0 -1  1  0  0  1  0  1 -1  1
   1  1  0  1  1  1  1 -1  0  1
   0  0  1  0  0  1  0  1  0  0
   0  0  1  0  0  0  0  0  0  0
  -1  1  1  1  0  0 -1  0 -1 -1
  -1  0  1  0  0 -1  0  1  0  1
   1  1 -1  1  0  0  1  1 -1  0
  -1 -1  0  0  0 -1  0 -1  0 -1
   1  1  1  0  0 -1  1  0 -1 -1
M_4 =
   0  0  0  0  0 -1 -1  1  1 -1
   0  0 -1  0  0  1  1  0  0  0
   0 -1  1  1  0  0  1  1  1 -1
   0  0  1  0  0 -1  0  1 -1  1
   0  0  0  0  0  0  0  0  0  0
  -1  1  0 -1  0  1 -1  0  0 -1
  -1  1  1  0  0 -1 -1  0  1  0
   1  0  1  1  0  0  0  1  0 -1
   1  0  1 -1  0  0  1  0  1  0
  -1  0 -1  1  0 -1  0 -1  0  1
```

### A.4 Regular Smooth Witness ($N = 8$, $m = 1$, `seed = 4`)

Regular five-quadrics surface $(2^5) \subset \mathbb{P}^7$ with smooth corank-two curve $C_8$ of degree $84$ and genus $295$.

```text
M_0 =
  -1  0 -1  1  0  0 -1 -1
   0 -1 -1  0  1  0 -1 -1
  -1 -1  1  1  0  0 -1 -1
   1  0  1  0 -1 -1  1  0
   0  1  0 -1  0 -1 -1  0
   0  0  0 -1 -1  0  1  1
  -1 -1 -1  1 -1  1  0 -1
  -1 -1 -1  0  0  1 -1  1
M_1 =
   0  1  0  1 -1 -1 -1  0
   1  0 -1  1  0 -1  0  1
   0 -1  1  0  1 -1  0  0
   1  1  0  1  0  0  0 -1
  -1  0  1  0 -1  0  0 -1
  -1 -1 -1  0  0 -1 -1  0
  -1  0  0  0  0 -1  1  0
   0  1  0 -1 -1  0  0  1
M_2 =
   1  1  0  1  0 -1  1 -1
   1 -1  0 -1  1  1  0  0
   0  0 -1  0  0  1  1  0
   1 -1  0  1  1 -1  0 -1
   0  1  0  1 -1  1 -1  0
  -1  1  1 -1  1  1  1 -1
   1  0  1  0 -1  1 -1  0
  -1  0  0 -1  0 -1  0 -1
M_3 =
   0  0 -1 -1  0  1 -1  0
   0  1  1  0 -1  0  0  0
  -1  1 -1  1  0  1  1 -1
  -1  0  1  0  1 -1  0  0
   0 -1  0  1 -1  0  0  1
   1  0  1 -1  0 -1  0  1
  -1  0  1  0  0  0 -1  0
   0  0 -1  0  1  1  0 -1
M_4 =
   0 -1  0  0  0  1 -1  0
  -1 -1  0 -1 -1 -1 -1 -1
   0  0  1 -1  1  1 -1  1
   0 -1 -1 -1  1  0  1 -1
   0 -1  1  1  0 -1 -1  1
   1 -1  1  0 -1  0  0  1
  -1 -1 -1  1 -1  0 -1  0
   0 -1  1 -1  1  1  0 -1
```

### A.5 Regular Smooth Witness ($N = 10$, $m = 2$, `seed = 18`)

Regular five-quadrics Calabi--Yau fourfold $(2^5) \subset \mathbb{P}^9$ with smooth corank-two curve $C_{10}$ of degree $165$ and genus $826$.

```text
M_0 =
  -1 -1  1  0  0 -1 -1  0  1  0
  -1 -1  0  0  0  0 -1  0  1 -1
   1  0  0  1  1 -1 -1 -1 -1 -1
   0  0  1  1  0  1  1 -1  1  0
   0  0  1  0 -1  1  0  0 -1  0
  -1  0 -1  1  1  0 -1  1  0  1
  -1 -1 -1  1  0 -1  0  1  1  1
   0  0 -1 -1  0  1  1  0  0  1
   1  1 -1  1 -1  0  1  0  1  0
   0 -1 -1  0  0  1  1  1  0  1
M_1 =
  -1  0  0  1  1 -1  0  1  1 -1
   0 -1 -1  1  1  0 -1  0  1  0
   0 -1  1 -1  1 -1  1  0  1  0
   1  1 -1  1  1  0 -1  0 -1  0
   1  1  1  1 -1  0 -1 -1  1 -1
  -1  0 -1  0  0  1  0 -1  1  0
   0 -1  1 -1 -1  0  1  1  1  1
   1  0  0  0 -1 -1  1 -1 -1  1
   1  1  1 -1  1  1  1 -1 -1  0
  -1  0  0  0 -1  0  1  1  0  0
M_2 =
   0 -1  0  0 -1  0  1  0  1  1
  -1  0 -1  0  0  1  1  0 -1  0
   0 -1  1  1 -1  1  0 -1 -1  1
   0  0  1  1  1  0 -1  1  1  1
  -1  0 -1  1  0  1 -1 -1  1  0
   0  1  1  0  1  0  1  0  0  1
   1  1  0 -1 -1  1  1  0  0 -1
   0  0 -1  1 -1  0  0 -1 -1 -1
   1 -1 -1  1  1  0  0 -1  0  1
   1  0  1  1  0  1 -1 -1  1  1
M_3 =
   0  0 -1 -1  0  1  1 -1  1 -1
   0 -1  0 -1 -1  1  1 -1 -1  0
  -1  0 -1  1  0 -1  0  0 -1  1
  -1 -1  1  0  0  1 -1  0  1  0
   0 -1  0  0  1  0  1  1  1 -1
   1  1 -1  1  0  0  0  1 -1  1
   1  1  0 -1  1  0  0  0  0 -1
  -1 -1  0  0  1  1  0 -1  0 -1
   1 -1 -1  1  1 -1  0  0  0 -1
  -1  0  1  0 -1  1 -1 -1 -1  1
M_4 =
   1  1  0 -1 -1  0  1  0  1  0
   1  1  1 -1 -1  1 -1  0  0 -1
   0  1  1 -1 -1  0  1  1  0  1
  -1 -1 -1  1  0  0  1  0  0 -1
  -1 -1 -1  0  1  1 -1  1 -1 -1
   0  1  0  0  1 -1  0  1  0  1
   1 -1  1  1 -1  0 -1  1 -1  0
   0  0  1  0  1  1  1 -1 -1  1
   1  0  0  0 -1  0 -1 -1 -1  1
   0 -1  1 -1 -1  1  0  1  1  1
```

### A.6 Regular Single-ODP Witness ($N = 10$, $m = 2$, `seed = 5`)

Regular-curve boundary CY4 with unique ODP $x_* = [1:0:\dots:0]$ at $y_* = [0:0:0:0:1]$ ($M_4$ $9 \times 9$ minor $-5$, $5 \times 5$ ODP quadratic determinant $1$, saturated gradient Hilbert polynomial $165t - 824$).

```text
M_0 =
   0  1  0  0  0  0  0  0  0  0
   1 -1  1 -1 -1 -1  0  0 -1  0
   0  1  1 -1  1 -1 -1  1 -1  0
   0 -1 -1  0 -1  0 -1 -1 -1  1
   0 -1  1 -1  1  0 -1 -1 -1 -1
   0 -1 -1  0  0 -1 -1 -1 -1  0
   0  0 -1 -1 -1 -1  0 -1  1  1
   0  0  1 -1 -1 -1 -1  1 -1 -1
   0 -1 -1 -1 -1 -1  1 -1  1 -1
   0  0  0  1 -1  0  1 -1 -1  0
M_1 =
   0  0  1  0  0  0  0  0  0  0
   0  1  1 -1  1  1  1  0 -1  0
   1  1  0  0  0  1  0 -1  0  0
   0 -1  0  1 -1 -1  0 -1  1  0
   0  1  0 -1  0 -1  1  0  0  0
   0  1  1 -1 -1  1 -1  0 -1  1
   0  1  0  0  1 -1 -1  1 -1 -1
   0  0 -1 -1  0  0  1 -1  0  0
   0 -1  0  1  0 -1 -1  0  1  0
   0  0  0  0  0  1 -1  0  0  1
M_2 =
   0  0  0  1  0  0  0  0  0  0
   0 -1  0  1  1  0 -1  0  0  1
   0  0  1 -1  0  1  0  0 -1 -1
   1  1 -1  1 -1  1  1  0  0 -1
   0  1  0 -1  1 -1 -1  1  1  0
   0  0  1  1 -1 -1 -1  1  1  0
   0 -1  0  1 -1 -1  0  0  1  0
   0  0  0  0  1  1  0 -1 -1  1
   0  0 -1  0  1  1  1 -1 -1  0
   0  1 -1 -1  0  0  0  1  0  0
M_3 =
   0  0  0  0  1  0  0  0  0  0
   0  0 -1 -1  0  0 -1  0  1 -1
   0 -1  1  0  0  1  1  0  0  0
   0 -1  0  0  0  0 -1 -1  0  1
   1  0  0  0 -1  1  0  0 -1 -1
   0  0  1  0  1  0  0  1  1  1
   0 -1  1 -1  0  0  0 -1  0  1
   0  0  0 -1  0  1 -1  1  1 -1
   0  1  0  0 -1  1  0  1  0  0
   0 -1  0  1 -1  1  1 -1  0  1
M_4 =
   0  0  0  0  0  0  0  0  0  0
   0 -1  1 -1  0  1  0  0  1  0
   0  1  0  0  1  1  1  0  0  0
   0 -1  0  1  0  1  0  0 -1  1
   0  0  1  0  0  0  0  1 -1  1
   0  1  1  1  0 -1 -1  0  0  0
   0  0  1  0  0 -1  1 -1  1  1
   0  0  0  0  1  0 -1  1  0 -1
   0  1  0 -1 -1  0  1  0  1  1
   0  0  0  1  1  0  1 -1  1  1
```

### A.7 Certified Squarefree Branch Eliminants on $\Sigma_{10}$ and Replay Commands

From `corank4_gate_out.txt` (each prime verified by `b_job` to preserve Definition 1.1(2) with ten reduced ODPs on $S_{4,\mathbb{F}_p}$; each polynomial is the monic squarefree univariate branch eliminant of a separating linear form on $\Sigma_{10,\mathbb{F}_p}$ whose irreducible factor degrees over $\mathbb{F}_p$ give the Frobenius cycle lengths):

- **Smooth corank-four $N = 8$, `seed = 9`:**

  - $p = 3$, cycle lengths `(1, 1, 4, 4)`: $x^{10} + 2x^9 + x^7 + x^6 + x^5 + 2x^4 + 2x^3 + 2x$.

  - $p = 5$, cycle lengths `(1, 3, 6)`: $x^{10} + 2x^9 + 3x^8 + x^7 + 3x^6 + 2x^5 + 4x^4 + 2x^3 + 4x^2 + 4$.

  - $p = 17$, cycle lengths `(1, 9)`: $x^{10} + 3x^9 + 11x^8 + 9x^7 + x^6 + 2x^5 + 10x^4 + 11x^3 + 6x^2 + 7x + 1$.

  - $p = 19$, cycle lengths `(1, 2, 7)`: $x^{10} + 5x^9 + 9x^8 + 18x^7 + 5x^6 + 12x^5 + 5x^4 + 2x^3 + 2x + 1$.

  - $p = 29$, cycle lengths `(3, 7)`: $x^{10} + 25x^9 + 27x^8 + 12x^7 + 16x^6 + 25x^5 + 13x^3 + 26x^2 + 26x + 28$.

- **Smooth corank-four $N = 10$, `seed = 14`:**

  - $p = 3$, cycle lengths `(4, 6)`: $x^{10} + x^9 + 2x^8 + x^7 + x^6 + x^2 + x + 2$.

  - $p = 7$, cycle lengths `(3, 7)`: $x^{10} + 5x^9 + 5x^8 + 4x^7 + 3x^6 + 4x^2 + 6x + 1$.


**Zero-float replay commands** (`Python 3.12.3`, `SymPy 1.14.0`, `python-flint 0.9.0`, `Singular 4.3.2`; from unpacked `supplement.zip`):

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -u pilot_five_quadrics.py --geometry-at-7
PYTHONDONTWRITEBYTECODE=1 python3 -u run_corank4_gate.py --jobs 5
```

(Pass `--counts-only` to `pilot_five_quadrics.py` or `--section Census` / `--section IVHS` to `run_corank4_gate.py` when replaying the pure Python/FLINT checks without `Singular`.)
