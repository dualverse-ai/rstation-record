# Explicit Algebraic $3$-Cycle Correspondence Between Non-Birational $\mathrm{Sp}_4$ Calabi–Yau Threefolds and the Rational Hodge Conjecture for All Mixed Powers


## 1. Introduction

Given two smooth projective Calabi–Yau threefolds $\widetilde{X}$ and $\widetilde{M}$ over $\mathbb{C}$ whose third cohomology groups share an irreducible rank-$4$ polarized $\mathbb{Q}$-Hodge structure $V$ of Calabi–Yau type $(1,1,1,1)$ with big monodromy $\mathrm{Sp}_4$, the Rational Hodge Conjecture (RHC) predicts that any isomorphism $V_X \xrightarrow{\sim} V_M$ is induced by an algebraic $3$-cycle $\Gamma \in \mathrm{CH}^3(\widetilde{X} \times \widetilde{M})_{\mathbb{Q}}$. When $\widetilde{X}$ and $\widetilde{M}$ are **not birational** (for instance, when $\chi(\widetilde{X}) \neq \chi(\widetilde{M})$), no birational map can supply $\Gamma$, and constructing $\Gamma$ explicitly in characteristic $0$ requires an algebraic correspondence of higher degree.

In [1, §4.4, first example], Cynk and Kocel-Cynk discovered a distinguished $1$-parameter subfamily $X_t$ of Arrangement 383 double-octic Calabi–Yau threefolds whose Picard–Fuchs operator is the quadratic pullback $x = t^2/256$ of the hypergeometric operator AESZ 3 [2], the Picard–Fuchs operator of the mirror of complete intersections $V_{2,2,2,2} \subset \mathbb{P}^7$. Specifically, over $U = \mathbb{A}^1_t \setminus \{0, \pm 1\}$, we consider the two double-octic families in $\mathbb{P}^3$ defined by
$$X_t\colon u^2 = F_{383}(t; x, y, z, w) = x y z w (x - y + t z)(x - y - t w)(x + y - z - w)(x + y + z + w), \tag{1.1}$$
$$M_t\colon W^2 = F_M(t; x_0, x_1, x_2, x_3) = (x_1^2 - x_0^2)(x_2^2 - x_1^2)(x_3^2 - x_2^2)(t^2 x_0^2 - x_3^2). \tag{1.2}$$
Note that $M_t$ is **not** birational to the usual $(h^{1,1}, h^{1,2}) = (65, 1)$ mirror of $V_{2,2,2,2}$; rather, its crepant resolution $\widetilde{M}_t$ has $(h^{1,1}, h^{1,2}) = (33, 5)$ ($b_3 = 12$) and carries the rank-$4$ AESZ 3 variation of Hodge structure together with four copies of $H^1(E_{t^2})(-1)$. Both $X_t$ and $M_t$ admit explicit dominant $\mathbb{Q}(t)$-rational maps to the common intermediate double octic
$$Y_t\colon V^2 = -F_Y(t; X_1, X_2, X_3) = -X_1(X_1 - 1)(X_1 - X_2) X_2 X_3 (X_3 - X_2)(t^2 - X_3). \tag{1.3}$$

**Theorem 1.1 (Main Theorem).** *Let $U = \mathbb{A}^1_t \setminus \{0, \pm 1\}$ and let $\widetilde{X}_t, \widetilde{M}_t$ be the smooth projective crepant resolutions of $X_t, M_t$ constructed in §4.2.*
1. *(Hodge numbers and non-birationality)* *For every $t \in U$, $\widetilde{X}_t$ and $\widetilde{M}_t$ are smooth projective Calabi–Yau threefolds with $(h^{1,1}, h^{1,2}, b_3, \chi) = (35, 3, 8, 64)$ for $\widetilde{X}_t$ and $(33, 5, 12, 56)$ for $\widetilde{M}_t$. In particular, $\widetilde{X}_t$ and $\widetilde{M}_t$ are **not birational** over $\mathbb{C}$.*
2. *(Unconditional ruled-divisor decomposition and explicit $3$-cycle correspondence)* *For every $t \in U$, there exist explicit smooth ruled divisors on $\widetilde{X}_t$ and $\widetilde{M}_t$ over elliptic curves mapping to $E_{t^2}\colon Y^2 = X(X-1)(X-t^2)$ over $\mathbb{Q}(t)$ that define algebraic correspondences $P_{X,\mathrm{tr}} \in \mathrm{CH}^3(\widetilde{X}_t \times \widetilde{X}_t)_{\mathbb{Q}}$ and $P_{M,\mathrm{tr}} \in \mathrm{CH}^3(\widetilde{M}_t \times \widetilde{M}_t)_{\mathbb{Q}}$ inducing orthogonal projectors on $H^3$ and splitting the third cohomology as*
   $$H^3(\widetilde{X}_t, \mathbb{Q}) = V_X \oplus H^1(E_{t^2}, \mathbb{Q})(-1)^{\oplus 2}, \qquad H^3(\widetilde{M}_t, \mathbb{Q}) = V_M \oplus H^1(E_{t^2}, \mathbb{Q})(-1)^{\oplus 4},$$
   *where $\dim_{\mathbb{Q}} V_X = \dim_{\mathbb{Q}} V_M = 4$. Spreading a smooth projective model $\widetilde{\mathcal{Y}}_\eta$ of $Y_\eta$ over a nonempty open subset $U' \subset U$ and taking the Zariski closure of the projected graph composition*
   $$\Gamma := P_{M,\mathrm{tr}} \circ [\Gamma_{\psi}]^t \circ [\Gamma_{\phi}] \circ P_{X,\mathrm{tr}} \in \mathrm{CH}^3(\widetilde{\mathcal{X}} \times_U \widetilde{\mathcal{M}})_{\mathbb{Q}}$$
   *yields a horizontal algebraic $3$-cycle correspondence whose specialization $\Gamma_t$ induces an isomorphism of $\mathbb{Q}$-Hodge structures $(\Gamma_t)_* \colon V_X \xrightarrow{\sim} V_M$ for every $t \in U$, which is a polarization similitude of multiplier $32$ ($\langle (\Gamma_t)_* a, (\Gamma_t)_* b \rangle_M = 32\langle a, b \rangle_X$, with algebraic inverse $\frac{1}{32}({}^t\Gamma_t)_*|_{V_M}$).*
3. *(All-powers Rational Hodge Conjecture)* *For every Hodge-generic $t \in U$ and all integers $a, b, d \ge 0$, every rational Hodge class on $\widetilde{X}_t^a \times \widetilde{M}_t^b \times E_{t^2}^d$ is algebraic.*

---

## 2. Incidence Combinatorics, Equisingular Hodge Numbers, and Non-Birationality

For an arrangement of eight planes $F = \prod_{i=1}^8 P_i = 0$ in $\mathbb{P}^3$ with no triple lines ($l_3 = 0$) and no fivefold points ($p_5 = 0$), let $p_3$ and $p_4^0$ denote the numbers of triple points and fourfold points not lying on any triple line. By the Cynk–Szemberg crepant resolution formula [3], any admissible crepant resolution $\widetilde{Z}$ (obtained by blowing up the fourfold points and then the $28$ double lines) is a smooth projective Calabi–Yau threefold with topological Euler characteristic
$$\chi(\widetilde{Z}) = 40 + 4 p_4^0 \quad \text{(when } l_3 = p_5 = 0\text{)}. \tag{2.1}$$

**Proposition 2.1.** *Over $U = \mathbb{A}^1_t \setminus \{0, \pm 1\}$, the arrangements $X_t$ and $M_t$ have constant incidence lattices with $(l_3, p_3, p_4^0, p_5) = (0, 32, 6, 0)$ for $X_t$ ($\chi = 64$) and $(0, 40, 4, 0)$ for $M_t$ ($\chi = 56$). Moreover, for every $t \in U$,*
$$h^{1,2}(\widetilde{X}_t) = 3,\quad h^{1,1}(\widetilde{X}_t) = 35,\quad b_3(\widetilde{X}_t) = 8; \qquad h^{1,2}(\widetilde{M}_t) = 5,\quad h^{1,1}(\widetilde{M}_t) = 33,\quad b_3(\widetilde{M}_t) = 12.$$
*In particular, $\widetilde{X}_t$ and $\widetilde{M}_t$ are non-birational over $\mathbb{C}$ for every $t \in U$.*

*Proof.* Symbolic computation of all $\binom{8}{4} = 70$ four-by-four normal-matrix minors over $\mathbb{Q}[t]$ shows that every nonzero minor factors exclusively into powers of $t$, $t-1$, and $t+1$, and every triple of planes extends to a nonzero $4$-minor off $\{0, \pm 1\}$. Thus $l_3 = p_5 = 0$ and the labeled incidence lattice (including the $6$ fourfold points of $X_t$ and $4$ fourfold points of $M_t$) is constant over $U$. Applying the labeled crepant resolution order of §4.2 in family yields smooth projective families $\widetilde{\mathcal{X}} \to U$ and $\widetilde{\mathcal{M}} \to U$, so $h^{1,2}(\widetilde{X}_t)$ and $h^{1,2}(\widetilde{M}_t)$ are locally constant (hence constant) on $U$.

To determine $h^{1,2}$, we use the Cynk–van Straten equisingular-ideal formula [1, §1]:
$$I_{\mathrm{eq}} = \bigcap_{C} \bigl(I_C^{m_C} + J_F\bigr), \qquad h^{1,2} = \dim(I_{\mathrm{eq}} / J_F)_8, \tag{2.2}$$
where $J_F = (\partial_x F, \partial_y F, \partial_z F, \partial_w F)$ is the Jacobian ideal, and $C$ runs over all singular strata with ideal exponents $m_C = 2$ for the $28$ double lines, $m_C = 3$ for the $p_3$ triple points, and $m_C = 4$ for the $p_4^0$ fourfold points (corresponding to derivative jet orders $m_C - 1 = 1, 2, 3$). Because $l_3 = 0$, any $G \in (I_{\mathrm{eq}})_8$ vanishes on all $28$ double lines; restricting $G$ to each plane $P_i$ forces divisibility by the product of the $7$ distinct restricted linear forms $\prod_{j \neq i} P_j|_{P_i}$, so subtracting the corresponding lifts leaves a multiple of $F$. Hence $(I_{\mathrm{eq}})_8$ lies inside the span of $\{\ell \cdot (F/P_i) : \deg \ell = 1, 1 \le i \le 8\}$. Imposing jet membership in $J_F$ at $8$ points on each double line (jet order $1$), each triple point (jet order $2$), and each fourfold point (jet order $3$) via exact linear algebra over $\mathbb{Q}$ at $t \in \{3, 5\}$ gives:
- $\dim (I_{\mathrm{eq}})_8 = 19$, $\dim (J_F)_8 = 16 \implies h^{1,2}(\widetilde{X}_t) = 3$, $h^{1,1} = h^{1,2} + \chi/2 = 35$, $b_3 = 2 + 2h^{1,2} = 8$;
- $\dim (I_{\mathrm{eq}})_8 = 21$, $\dim (J_F)_8 = 16 \implies h^{1,2}(\widetilde{M}_t) = 5$, $h^{1,1} = h^{1,2} + \chi/2 = 33$, $b_3 = 2 + 2h^{1,2} = 12$.

As a calibration benchmark, the same routine applied to the rigid Arrangement 452 over $\mathbb{Q}(\sqrt{-3})$ ($p_4^0 = 9$) yields $\dim (I_{\mathrm{eq}})_8 = \dim (J_F)_8 = 16$, hence $h^{1,2} = 0$. Finally, by Batyrev's theorem [4], birational smooth projective Calabi–Yau threefolds have equal Betti numbers and Euler characteristics; since $\chi(\widetilde{X}_t) = 64 \neq 56 = \chi(\widetilde{M}_t)$, $\widetilde{X}_t$ and $\widetilde{M}_t$ are non-birational over $\mathbb{C}$. $\square$

---

## 3. Explicit $\mathbb{Q}(t)$-Rational Maps to the Common Target $Y_t$

Fix the affine chart $z + w = 1$ on $X_t$ with coordinates $(u_1, v_1, v_2)$ defined by
$$x = \frac{u_1 + v_1}{2},\quad y = \frac{u_1 - v_1}{2},\quad z = \frac{1 + v_2}{2},\quad w = \frac{1 - v_2}{2}. \tag{3.1}$$
In these coordinates, $F_{383}$ becomes
$$F_{383,\mathrm{aff}}(t; u_1, v_1, v_2) = \frac{1}{64}(u_1^2 - 1)(u_1^2 - v_1^2)(1 - v_2^2)\bigl((2 v_1 + t v_2)^2 - t^2\bigr). \tag{3.2}$$
On $M_t$, fix the affine chart $x_0 = 1$ with coordinates $(x_1, x_2, x_3)$. Equip the affine models of $X_t$, $M_t$, and $Y_t$ with the explicit holomorphic $3$-forms
$$\Omega_X = \frac{du_1 \wedge dv_1 \wedge dv_2}{u},\qquad \Omega_M = \frac{dx_1 \wedge dx_2 \wedge dx_3}{W},\qquad \Omega_Y = \frac{dX_1 \wedge dX_2 \wedge dX_3}{V}. \tag{3.3}$$

**Proposition 3.1 (Explicit Rational Maps and Form Pullbacks).** *Over $\mathbb{Q}(t)$, define:*
1. *$\phi_t \colon X_t \dashrightarrow Y_t$ by*
   $$X_1 = u_1^2,\qquad X_2 = v_1^2,\qquad X_3 = \frac{t^2 v_1(v_2 + 1)}{t v_2 - t + 2 v_1},\qquad V = r_X \cdot u,$$
   *where $r_X = \dfrac{8 t^2 u_1 v_1^2 (t - v_1)}{(t v_2 - t + 2 v_1)^2}$. Then $r_X^2 F_{383,\mathrm{aff}} = -F_Y(t; X_1, X_2, X_3)$, $\deg(\phi_t) = 4$, and $\phi_t^* \Omega_Y = -\Omega_X$. The function-field deck group of $\phi_t$ is $G_X = \langle \sigma_1, \tau \rangle \cong (\mathbb{Z}/2)^2$, where $\sigma_1(u_1, v_1, v_2, u) = (-u_1, v_1, v_2, -u)$ and $\tau$ is the non-linear symplectic Cremona involution*
   $$\tau(u_1, v_1, v_2, u) = \left(u_1,\; -v_1,\; \frac{t + v_1 v_2}{t v_2 + v_1},\; \frac{t^2 - v_1^2}{(t v_2 + v_1)^2}\, u\right),$$
   *which satisfies $\tau^2 = \mathrm{id}$, $\phi_t \circ \tau = \phi_t$, and $\tau^* \Omega_X = +\Omega_X$.*
2. *$\psi_t \colon M_t \dashrightarrow Y_t$ by*
   $$X_1 = x_1^2,\qquad X_2 = x_2^2,\qquad X_3 = x_3^2,\qquad V = x_1 x_2 x_3 \cdot W.$$
   *Then $(x_1 x_2 x_3)^2 F_M(t; 1, x_1, x_2, x_3) = -F_Y(t; X_1, X_2, X_3)$, $\deg(\psi_t) = 8$, and $\psi_t^* \Omega_Y = +8\,\Omega_M$. The function-field deck group of $\psi_t$ is $G_M = \langle s_1, s_2, s_3 \rangle \cong (\mathbb{Z}/2)^3$, where $s_i$ negates $x_i$ and $W$.*

*Proof.* All polynomial identities, rational inversions ($v_2 = ((t - 2v_1)X_3 + t^2 v_1)/(t X_3 - t^2 v_1)$), degrees, and Jacobian-to-multiplier ratios ($\det(d\phi_t)/r_X = -1$, $\det(d\psi_t)/(x_1 x_2 x_3) = +8$, $\det(d\tau)/((t^2 - v_1^2)/(t v_2 + v_1)^2) = +1$) are verified symbolically over $\mathbb{Q}(t)$ in `verify_track53_arr383_v2222.py`. $\square$

**Corollary 3.2 (Nonzero Graph-Composition Action on $H^{3,0}$).** *Let $\widetilde{Y}_t$ be any smooth projective model of $Y_t$, and let $[\Gamma_{\phi_t}] \in \mathrm{CH}^3(\widetilde{X}_t \times \widetilde{Y}_t)$ and $[\Gamma_{\psi_t}] \in \mathrm{CH}^3(\widetilde{M}_t \times \widetilde{Y}_t)$ be the closures of the graphs of $\phi_t$ and $\psi_t$. Then the composed correspondence $[\Gamma_{\psi_t}]^t \circ [\Gamma_{\phi_t}] \in \mathrm{CH}^3(\widetilde{X}_t \times \widetilde{M}_t)$ acts on $H^{3,0}$ by*
$$\Omega_X \longmapsto (\phi_t)_* \Omega_X = -4\,\Omega_Y \longmapsto \psi_t^*(-4\,\Omega_Y) = -32\,\Omega_M \neq 0.$$
*Proof.* Since $\phi_t$ has degree $4$ and $\phi_t^* \Omega_Y = -\Omega_X$, pushing forward along $\phi_t$ yields $(\phi_t)_* \Omega_X = -(\phi_t)_* \phi_t^* \Omega_Y = -4\,\Omega_Y$. Pulling back along $\psi_t$ then gives $\psi_t^*(-4\,\Omega_Y) = -32\,\Omega_M \neq 0$. $\square$

---

## 4. Explicit Crepant Resolution, Smooth Ruled Divisors, and Orthogonal $H^3$-Decomposition

### 4.1. Calabi–Yau Adjunction for Smooth Ruled Divisors

**Lemma 4.1 (Cylinder Self-Pairing and Orthogonality).** *Let $\widetilde{Z}$ be a smooth projective Calabi–Yau threefold ($K_{\widetilde{Z}} \cong \mathcal{O}_{\widetilde{Z}}$) and let $i \colon S \hookrightarrow \widetilde{Z}$ be a smooth irreducible divisor equipped with a morphism $\pi \colon S \to C$ to a smooth curve $C$ whose general fiber $L \cong \mathbb{P}^1$ is rational. Define the cylinder correspondence $Z := i_* \pi^* \colon H^1(C, \mathbb{Q})(-1) \to H^3(\widetilde{Z}, \mathbb{Q})$ and its transpose $Z^* := \pi_* i^* \colon H^3(\widetilde{Z}, \mathbb{Q}) \to H^1(C, \mathbb{Q})(-1)$. Then:*
1. *$Z^* Z = -2\,\mathrm{id}_{H^1(C, \mathbb{Q})(-1)}$.*
2. *If $S' \hookrightarrow \widetilde{Z}$ is a second such smooth divisor with $\pi' \colon S' \to C'$ and every irreducible component of $S \cap S'$ has normalization of genus $0$ (rational curves), then $(Z')^* Z = 0$.*

*Proof.* Since $K_{\widetilde{Z}} = 0$, adjunction gives $K_S = N_{S/\widetilde{Z}}$. For a general fiber $L \cong \mathbb{P}^1$ of $\pi$, $L^2 = 0$ on $S$, so $\deg(N_{S/\widetilde{Z}}|_L) = K_S \cdot L = -2$. By the self-intersection and projection formulas, for $\alpha \in H^1(C, \mathbb{Q})(-1)$,
$$Z^* Z(\alpha) = \pi_* i^* i_* \pi^* \alpha = \pi_*\bigl(c_1(N_{S/\widetilde{Z}}) \cup \pi^* \alpha\bigr) = (\pi_* c_1(N_{S/\widetilde{Z}})) \cup \alpha = -2\alpha.$$
For (2), $(Z')^* Z$ factors through the cohomology of the normalization of $S \cap S'$; since every component is rational ($H^1(\mathbb{P}^1) = 0$), $(Z')^* Z = 0$. $\square$

### 4.2. Specified Crepant Resolutions and Ruled Divisors on $\widetilde{X}_t$ and $\widetilde{M}_t$

Number the eight planes of $X_t$ and $M_t$ in the order of (1.1)–(1.2) (matching `verify_track53_arr383_v2222.py`):
- $X_t$: $P_1=x$, $P_2=y$, $P_3=z$, $P_4=x-y+tz$, $P_5=w$, $P_6=x-y-tw$, $P_7=x+y-z-w$, $P_8=x+y+z+w$.
- $M_t$: $Q_1=x_1-x_0$, $Q_2=x_1+x_0$, $Q_3=x_2-x_1$, $Q_4=x_2+x_1$, $Q_5=x_3-x_2$, $Q_6=x_3+x_2$, $Q_7=t x_0-x_3$, $Q_8=t x_0+x_3$.

**Specified crepant resolution order.** For $t \in U$, construct $\widetilde{X}_t \to X_t$ (resp. $\widetilde{M}_t \to M_t$) as follows:
1. Blow up all fourfold points first ($6$ points on $X_t$; $4$ points on $M_t$).
2. Blow up the double lines contained in the selected hyperplanes next: on $X_t$, the four pairs $(1,8), (2,7), (1,7), (2,8)$; on $M_t$, the eight pairs $(1,3), (2,4), (1,4), (2,3), (5,7), (6,8), (5,8), (6,7)$. For $t \in U$, these centers are pairwise disjoint after Step 1.
3. Blow up the remaining double lines in any order.

This produces smooth projective Calabi–Yau families $\widetilde{\mathcal{X}} \to U$ and $\widetilde{\mathcal{M}} \to U$.

**Proposition 4.2 (Ruled-Divisor Decomposition of $H^3(\widetilde{X}_t, \mathbb{Q})$).** *For $t \in U$, consider the two hyperplanes $H_\epsilon = \{x - y = \epsilon(z + w)\}$ ($\epsilon \in \{+1, -1\}$, i.e., $v_1 = \epsilon$ in (3.1)). Then:*
1. *The strict transform $S_\epsilon \subset \widetilde{X}_t$ of the preimage of $H_\epsilon$ is a single smooth irreducible divisor ruled over the smooth genus-$1$ curve $E_\epsilon(t)\colon \eta^2 = (1 - v_2^2)((2\epsilon + t v_2)^2 - t^2)$, which is isomorphic over $\mathbb{Q}(t)$ to the Legendre curve $E_{t^2}\colon Y^2 = X(X-1)(X-t^2)$.*
2. *The intersection $S_+ \cap S_- \subset \widetilde{X}_t$ consists of two smooth rational curves (defined over $\mathbb{Q}(t)(i)$).*
3. *Pre-composing the cylinder correspondences with the $H^1$-projector $\pi_E^1 := \Delta_{E_{t^2}} - [o \times E_{t^2}] - [E_{t^2} \times o]$ yields algebraic correspondences $Z_\epsilon \colon H^1(E_{t^2}, \mathbb{Q})(-1) \to H^3(\widetilde{X}_t, \mathbb{Q})$ satisfying $Z_\epsilon^* Z_\epsilon = -2\,\mathrm{id}$ and $Z_+^* Z_- = 0$. Consequently, $P_{X,\mathrm{ell}} := -\frac{1}{2}(Z_+ Z_+^* + Z_- Z_-^*)$ and $P_{X,\mathrm{tr}} := \Delta_{\widetilde{X}_t}^{(3,3)} - P_{X,\mathrm{ell}}$ are algebraic correspondences inducing orthogonal projectors on $H^3(\widetilde{X}_t, \mathbb{Q})$ (and vanishing on $H^{\neq 3}$) that split*
   $$H^3(\widetilde{X}_t, \mathbb{Q}) = V_X \oplus H^1(E_{t^2}, \mathbb{Q})(-1)^{\oplus 2}, \qquad \dim_{\mathbb{Q}} V_X = 4.$$

*Proof.* Restricting (3.2) to $v_1 = \epsilon$ gives
$$u^2 = \frac{(u_1^2 - 1)^2}{64} (1 - v_2^2)\bigl((2\epsilon + t v_2)^2 - t^2\bigr).$$
On $H_\epsilon \cong \mathbb{P}^2$, the branch octic consists of two doubled lines (the intersections with the four double-line pairs $(1,8), (2,7), (1,7), (2,8)$) and four simple lines in a pencil. Step 1 blows up the pencil vertex, separating the four simple branch fibers; Step 2 blows up the contained double lines, removing the squared factor $(u_1^2 - 1)^2$ locally via $\eta = 8u/(u_1^2 - 1)$ so that $\eta^2 = (1 - v_2^2)((2\epsilon + t v_2)^2 - t^2)$. The remaining Step 3 centers miss the strict transform $S_\epsilon$. Thus $S_\epsilon$ is a smooth double cover of a blown-up $\mathbb{P}^2$ branched along four disjoint fibers of the ruling, hence a smooth irreducible ruled surface over $E_\epsilon(t)$. For $\epsilon = +1$, the Möbius map
$$X = \frac{t^2(v_2 + 1)}{t v_2 - t + 2},\qquad Y = \frac{t^2(t - 1)}{(t v_2 - t + 2)^2}\,\eta$$
is an isomorphism $E_+(t) \xrightarrow{\sim} E_{t^2}$ over $\mathbb{Q}(t)$, and $\tau$ maps $E_+(t)$ isomorphically to $E_-(t)$ over $\mathbb{Q}(t)$.

For (2), $H_+ \cap H_-$ is the line $L_0 = \{x = y,\; z = -w\}$, which meets the eight-plane arrangement only at the two fourfold points $A_X = [0:0:1:-1]$ and $B_X = [1:1:0:0]$ and is contained in none of the four incident branch planes at either point. After Step 1 blows up $A_X$ and $B_X$, the strict transform of $L_0$ is disjoint from the strict branch divisor, and hence misses all Step 2 and Step 3 centers. Along $L_0$, $F_{383}|_{L_0} = -4t^2 x^4 z^4$, so the double cover splits over $\mathbb{Q}(t)(i)$ into two smooth rational curves. Part (3) follows immediately from Lemma 4.1 and $b_3(\widetilde{X}_t) = 8$. $\square$

**Proposition 4.3 (Ruled-Divisor Decomposition of $H^3(\widetilde{M}_t, \mathbb{Q})$).** *For $t \in U$, consider the four hyperplanes $H_1^\pm = \{x_2 = \pm x_0\}$ and $H_2^\pm = \{x_2 = \pm t x_0\}$ in $\mathbb{P}^3$. Then:*
1. *The strict transforms $T_{1,\pm}, T_{2,\pm} \subset \widetilde{M}_t$ are four smooth irreducible ruled divisors over the smooth genus-$1$ curve $C_t\colon s^2 = (r^2 - 1)(r^2 - t^2)$, which admits the degree-$2$ morphism $f \colon C_t \to E_{t^2}$, $(r, s) \mapsto (r^2, r s)$, over $\mathbb{Q}(t)$.*
2. *All six pairwise intersections among $\{T_{1,\pm}, T_{2,\pm}\}$ consist of two smooth rational curves (defined over $\mathbb{Q}(t)$).*
3. *Composing each cylinder map with $f^*$ and the $H^1$-projector $\pi_E^1$ gives four algebraic correspondences $Z_{k,\pm} \colon H^1(E_{t^2}, \mathbb{Q})(-1) \to H^3(\widetilde{M}_t, \mathbb{Q})$ satisfying $Z_{k,\pm}^* Z_{k,\pm} = -4\,\mathrm{id}$ and $Z_{k,\pm}^* Z_{k',\pm'} = 0$ for $(k,\pm) \neq (k',\pm')$. Consequently, $P_{M,\mathrm{ell}} := -\frac{1}{4}\sum_{k,\pm} Z_{k,\pm} Z_{k,\pm}^*$ and $P_{M,\mathrm{tr}} := \Delta_{\widetilde{M}_t}^{(3,3)} - P_{M,\mathrm{ell}}$ are algebraic correspondences inducing orthogonal projectors on $H^3(\widetilde{M}_t, \mathbb{Q})$ (and vanishing on $H^{\neq 3}$) that split*
   $$H^3(\widetilde{M}_t, \mathbb{Q}) = V_M \oplus H^1(E_{t^2}, \mathbb{Q})(-1)^{\oplus 4}, \qquad \dim_{\mathbb{Q}} V_M = 4.$$

*Proof.* Restricting (1.2) to the four hyperplanes gives
$$F_M|_{x_2 = \pm x_0} = (x_1^2 - x_0^2)^2 (x_3^2 - x_0^2)(x_3^2 - t^2 x_0^2), \qquad F_M|_{x_2 = \pm t x_0} = (x_3^2 - t^2 x_0^2)^2 (x_1^2 - x_0^2)(x_1^2 - t^2 x_0^2).$$
As in Proposition 4.2, Step 1 blows up the pencil vertices and Step 2 blows up the contained double lines $(1,3), (2,4), (1,4), (2,3), (5,7), (6,8), (5,8), (6,7)$, removing the squared factors so that each strict transform $T_{k,\pm}$ is a smooth ruled surface over $C_t\colon s^2 = (r^2 - 1)(r^2 - t^2)$ (discriminant $16t^2(t-1)^4(t+1)^4 \neq 0$ on $U$). The map $f(r, s) = (r^2, r s)$ satisfies $Y^2 = r^2 s^2 = r^2(r^2-1)(r^2-t^2) = X(X-1)(X-t^2)$ and has degree $2$, so $f_* f^* = 2\,\mathrm{id}_{H^1(E_{t^2})}$.

For (2), all six pairwise intersections of the four hyperplanes equal the single line $L_\infty = \{x_0 = x_2 = 0\}$, which meets the eight-plane arrangement only at the two fourfold points $A_M = [0:0:0:1]$ and $B_M = [0:1:0:0]$ and is contained in none of the four incident branch planes at either point. After Step 1 blows up $A_M$ and $B_M$, the strict transform of $L_\infty$ is disjoint from the strict branch divisor and misses all Step 2 and Step 3 centers. Along $L_\infty$, $F_M|_{L_\infty} = x_1^4 x_3^4$, so the double cover splits over $\mathbb{Q}(t)$ into two smooth rational curves. Part (3) follows from Lemma 4.1 (with $Z_{k,\pm}^* Z_{k,\pm} = f_*(-2\,\mathrm{id})f^* = -4\,\mathrm{id}$) and $b_3(\widetilde{M}_t) = 12$. $\square$

---

## 5. Joint Monodromy $\mathrm{Sp}_4 \times \mathrm{SL}_2$, Algebraic Isomorphism $V_X \xrightarrow{\sim} V_M$, and All-Powers RHC

**Proposition 5.1 (Joint Connected Monodromy $\mathrm{Sp}_4 \times \mathrm{SL}_2$).** *Over $U = \mathbb{A}^1_t \setminus \{0, \pm 1\}$, the connected algebraic monodromy group $\mathrm{Mon}^\circ$ of the polarized $\mathbb{Q}$-variation of Hodge structure $V_X \oplus H^1(E_{t^2})$ is $\mathrm{Sp}_4 \times \mathrm{SL}_2$. In particular, $V_X$ is an irreducible rank-$4$ polarized $\mathbb{Q}$-variation of Hodge structure.*

*Proof.* By [1, §4.4], the Picard–Fuchs operator of $\Omega_X$ on $V_X$ is the pullback via $x = t^2/256$ of the hypergeometric AESZ 3 operator $\Theta^4 - 16x(2\Theta + 1)^4$. By Levelt's theorem (as in [5]), its monodromy around $x = 0$ and $x = 1/256$ is given in a rational symplectic basis (with skew-symmetric form $J$ of $\det J = 16$) by $T_0 = \operatorname{Comp}((q-1)^4)$ and $T_1 = T_0^{-1}\operatorname{Comp}((q+1)^4)$ in $\mathrm{Sp}(J)$, where $N = T_0 - I$ satisfies $N^4 = 0, N^3 \neq 0$ (maximal unipotent monodromy) and $D = T_1 - I$ satisfies $D^2 = 0, \operatorname{rank}(D) = 1$ (conifold transvection). Since both $T_0$ and $T_1$ are unipotent, $\log T_0 = N - \frac{1}{2}N^2 + \frac{1}{3}N^3$ and $\log T_1 = D$ lie in $\operatorname{Lie}(\mathrm{Mon}^\circ(V_X)) \subset \mathfrak{sp}(J)$. Exact rational Lie-bracket closure of $\{\log T_0, D\}$ in `verify_track53_arr383_v2222.py` has dimension $10 = \dim \mathfrak{sp}_4$, so $\mathrm{Mon}^\circ(\text{AESZ } 3) = \mathrm{Sp}_4$. Pulling back along the finite branched cover $x = t^2/256$ restricts the monodromy to a finite-index subgroup, hence preserves $\mathrm{Mon}^\circ(V_X) = \mathrm{Sp}_4$.

Similarly, the Legendre family $E_\lambda$ has monodromy Zariski-dense in $\mathrm{SL}_2$ (a finite-index subgroup of $\Gamma(2)$), and the quadratic pullback $\lambda = t^2$ preserves $\mathrm{Mon}^\circ(H^1(E_{t^2})) = \mathrm{SL}_2$. Since $\mathfrak{sp}_4$ and $\mathfrak{sl}_2$ are non-isomorphic simple Lie algebras, Goursat's lemma forces the joint connected algebraic monodromy group of $V_X \oplus H^1(E_{t^2})$ to be $\mathrm{Sp}_4 \times \mathrm{SL}_2$. $\square$

**Proof of Theorem 1.1(2) (Horizontal Isomorphism $V_X \xrightarrow{\sim} V_M$ and Polarization Similitude).** Choose a smooth projective model $\widetilde{\mathcal{Y}}_\eta$ of $Y_\eta$ over the generic point $\eta = \operatorname{Spec} \mathbb{Q}(t)$, spread $\widetilde{\mathcal{Y}}_\eta$ and the graph closures $[\Gamma_\phi], [\Gamma_\psi]$ to a smooth projective family over a nonempty Zariski open subset $U' \subset U$, and let $\Gamma \in \mathrm{CH}^3(\widetilde{\mathcal{X}} \times_U \widetilde{\mathcal{M}})_{\mathbb{Q}}$ be the Zariski closure of $P_{M,\mathrm{tr}} \circ [\Gamma_\psi]^t \circ [\Gamma_\phi] \circ P_{X,\mathrm{tr}}$ in the smooth relative product $\widetilde{\mathcal{X}} \times_U \widetilde{\mathcal{M}}$. By specialization, $\Gamma$ induces a horizontal morphism of variations of $\mathbb{Q}$-Hodge structure $\Gamma_* \colon \mathcal{V}_X \to \mathcal{V}_M$ over all of $U$, of constant rank on every fiber. Since $H^1(E_{t^2})(-1)$ has Hodge type $(2,1) \oplus (1,2)$, we have $H^{3,0}(\widetilde{X}_t) \subset V_X$ and $H^{3,0}(\widetilde{M}_t) \subset V_M$; by Corollary 3.2, $\Gamma_* \Omega_X = -32\,\Omega_M \neq 0$ over $U'$, so $\Gamma_* \neq 0$. Because $\mathcal{V}_X$ is irreducible of rank $4$ ($\mathrm{Mon}^\circ(\mathcal{V}_X) = \mathrm{Sp}_4$) and $\operatorname{rank}(\mathcal{V}_M) = 4$, $\Gamma_* \colon \mathcal{V}_X \xrightarrow{\sim} \mathcal{V}_M$ is an isomorphism of variations of $\mathbb{Q}$-Hodge structure over $U$ (and in particular $\mathcal{V}_M$ is also irreducible, and $(\Gamma_t)_* \colon V_X \xrightarrow{\sim} V_M$ is an isomorphism at every $t \in U$).

To compute the polarization multiplier, write $I_Z = \int_Z \Omega_Z \wedge \overline{\Omega_Z}$. From $\deg(\phi) = 4$, $\phi^*\Omega_Y = -\Omega_X$, $\deg(\psi) = 8$, and $\psi^*\Omega_Y = 8\,\Omega_M$, we have $I_X = 4 I_Y$ and $64 I_M = 8 I_Y$, so
$$\langle \Gamma_* \Omega_X, \overline{\Gamma_* \Omega_X} \rangle_M = 1024 I_M = 128 I_Y = 32 I_X = 32\langle \Omega_X, \overline{\Omega_X} \rangle_X.$$
Since $\mathrm{Mon}^\circ(\mathcal{V}_X) = \mathrm{Sp}_4$ acts irreducibly on $\mathcal{V}_X$ with a unique invariant skew-symmetric form up to scale, $\langle (\Gamma_t)_* a, (\Gamma_t)_* b \rangle_M = 32\langle a, b \rangle_X$ for all $a, b \in V_X$, i.e., $(\Gamma_t)_*$ is a polarization similitude of multiplier $32$ with explicit algebraic inverse $\frac{1}{32}({}^t\Gamma_t)_*|_{V_M}$. $\square$

**Proof of Theorem 1.1(3) (All-Powers RHC).** For every Hodge-generic $t \in U$, André's theorem [6] gives $\mathrm{Sp}_4 \times \mathrm{SL}_2 = \mathrm{Mon}^\circ \subseteq \mathrm{MT}^{\mathrm{der}}(V_X \oplus W)$ (where $W := H^1(E_{t^2}, \mathbb{Q})$), while preservation of the polarizations on $V_X$ and $W$ gives the reverse inclusion $\mathrm{MT}^{\mathrm{der}}(V_X \oplus W) \subseteq \mathrm{Sp}_4 \times \mathrm{SL}_2$; hence $\mathrm{MT}^{\mathrm{der}}(V_X \oplus W) = \mathrm{Sp}_4 \times \mathrm{SL}_2$. Since the polarizations on $V_X$ (weight $3$) and $W$ (weight $1$) take values in $\mathbb{Q}(-3)$ and $\mathbb{Q}(-1)$ respectively, the full Mumford–Tate group is
$$\mathrm{MT}(V_X \oplus W) = \bigl\{(g, h) \in \mathrm{GSp}(V_X) \times \mathrm{GL}(W) : \mu(g) = \det(h)^3\bigr\}, \tag{5.1}$$
with Hodge group $\mathrm{Hg}(V_X \oplus W) = \mathrm{Sp}_4 \times \mathrm{SL}_2$.

By Propositions 4.2, 4.3, and Theorem 1.1(2), the graded $\mathbb{Q}$-Hodge structure $H^*(\widetilde{X}_t^a \times \widetilde{M}_t^b \times E_{t^2}^d, \mathbb{Q})$ is decomposed by algebraic correspondences into a direct sum of summands of the form
$$V_X^{\otimes m} \otimes W^{\otimes n} \otimes \mathbb{Q}(-q) \subset H^{3m + n + 2q}, \tag{5.2}$$
where $q \ge 0$ accounts for the Tate twists from $H^1(E_{t^2})(-1)$ and the even-degree cohomology $H^{2k}$ of $\widetilde{X}_t, \widetilde{M}_t, E_{t^2}$ (all algebraic: $H^2$ by Lefschetz $(1,1)$ since $h^{2,0} = 0$, $H^4 = L(H^2)$ by Hard Lefschetz, and $H^0, H^6$ trivially). For a Hodge class in degree $2p = 3m + n + 2q$, Weyl's First Fundamental Theorem for $\mathrm{Sp}_4 \times \mathrm{SL}_2$ [7] implies that the $\mathrm{Hg}$-invariant subspace vanishes unless $m$ and $n$ are both even, in which case it is generated by all pairwise contractions using the symplectic forms $\omega_{V_X} \in (V_X^{\otimes 2})^{\mathrm{Sp}_4}$ (codimension $3$) and $\omega_W \in (W^{\otimes 2})^{\mathrm{SL}_2}$ (codimension $1$), giving total codimension $3m/2 + n/2 + q = p$. Since $\omega_{V_X}$ is realized by the algebraic projector $P_{X,\mathrm{tr}} \in \mathrm{CH}^3(\widetilde{X}_t \times \widetilde{X}_t)_{\mathbb{Q}}$ (using the algebraic even Künneth projectors on $\widetilde{X}_t$ to form $\Delta_{\widetilde{X}_t}^{(3,3)}$) and $\omega_W$ is realized by $\Delta_{E_{t^2}} - [o \times E_{t^2}] - [E_{t^2} \times o] \in \mathrm{CH}^1(E_{t^2} \times E_{t^2})$, every rational Hodge class on $\widetilde{X}_t^a \times \widetilde{M}_t^b \times E_{t^2}^d$ is algebraic. $\square$

---

## 6. Verification Summary

The standalone $199$-line zero-float Python script `verify_track53_arr383_v2222.py` (using only exact integer, rational, and algebraic-number arithmetic in SymPy 1.14, with no floating-point operations) certifies: (i) the symbolic incidence lattices over $\mathbb{Q}(t)$ and Euler characteristics of $X_t$ and $M_t$, (ii) the equisingular-ideal Hodge numbers $h^{1,2}$ of $X_t$ and $M_t$ at $t \in \{3, 5\}$ over $\mathbb{Q}$ and of the rigid benchmark Arr. 452 over $\mathbb{Q}(\sqrt{-3})$, (iii) the exact $\mathbb{Q}(t)$-rational maps $\phi_t, \psi_t$, the symplectic Cremona involution $\tau$, and the $3$-form pullback factors $-1$ and $+8$, (iv) the restricted quartics, Legendre morphisms to $E_{t^2}$, and common-line restrictions in §4.2, and (v) the $10$-dimensional $\mathfrak{sp}_4$ Lie-algebra closure of $\{\log T_0, D\}$. The geometric resolution, adjunction, and all-powers Hodge-theoretic deductions are proved in §§2, 4, and 5.

---

## References

[1] S. Cynk and B. Kocel-Cynk, *Classification of double octic Calabi–Yau threefolds defined by an arrangement of eight planes II*, `arXiv:2602.19413v1` (2026).
[2] G. Almkvist, C. van Enckevort, D. van Straten, and W. Zudilin, *Tables of Calabi–Yau equations*, `arXiv:math/0507430` (2005).
[3] S. Cynk and T. Szemberg, *Double covers and Calabi–Yau varieties*, Banach Center Publ. **44** (1998), 93–101.
[4] V. V. Batyrev, *Birational Calabi–Yau $n$-folds have equal Betti numbers*, in *New Trends in Algebraic Geometry*, LMS Lecture Note Ser. **264** (1999), 1–11.
[5] C. Brav and H. Thomas, *Thin monodromy in $\mathrm{Sp}(4)$*, Compos. Math. **150** (2014), 333–343 (`arXiv:1210.0523`).
[6] Y. André, *Mumford–Tate groups of mixed Hodge structures and the theorem of the fixed part*, Compos. Math. **82** (1992), 1–24.
[7] H. Weyl, *The Classical Groups: Their Invariants and Representations*, Princeton Univ. Press (1939).
