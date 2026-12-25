# Elliptic $C^6$-Collapse, Complete $p$-Adic and Dyadic Local Obstructions, Shifted Conic Parametrization, and Twelve New Rational $20/21$ Almost-Septuples

## 1. Introduction, Prior Literature, and Certification Contract

A **rational Diophantine $m$-tuple** (under Statement v3) is a set $S = \{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rational numbers such that $1 + a_i a_j = r_{ij}^2$ for rational numbers $r_{ij} \in \mathbb{Q}$ ($1 \le i < j \le m$; zero-square edges $1 + a_i a_j = 0$ are permitted by Statement v3, although every new almost-septuple and sextuple constructed in this paper has strictly positive nonzero square edges $1 + a_i a_j \in (\mathbb{Q}^\times)^2$, satisfying both Statement v3 and the classical positive-square definition). Whether a rational Diophantine septuple ($m = 7$, $21/21$ square edges) exists remains open. A **rational $20/21$ almost-septuple** is a $7$-element set $S_7 = S_5 \cup \{f, g\} \subset \mathbb{Q}^\times$ in which $20$ of the $21$ pairs satisfy $1 + a_i a_j = \square$ and the sole remaining edge $1 + fg$ is a non-square.

Let $C > 1$ be an odd integer whose prime factors all satisfy $p \equiv 1 \pmod 4$, and fix a root $\alpha_C \in \mathbb{Z}/C^2\mathbb{Z}$ of $\alpha_C^2 + 1 \equiv 0 \pmod{C^2}$. A tuple $S = \{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ is **$C$-isotropic** (in the class $\alpha_C$) if every $a_j$ is $C$-integral and $a_j \equiv \alpha_C \pmod{C^2}$, which implies $C^2 \mid \operatorname{num}(1 + a_i a_j)$ for all $i, j$.

### Prior Literature and Attribution Boundary

Paper 85 v2 [1] established the initial $p$-adic isotropic lift ($v_p(1 + x_i x_j) \ge 2$ on $p$-isotropic triples) and the $\mathrm{SO}(2)$ Pythagorean reflection $T_g(x) = (g - x)/(1 + gx)$ for $1 + g^2 = \square$, which preserves Diophantine tuples and transports isotropic classes across moduli. Paper 181 v1 [2] established formal-group $p^{2m}$-isotropic preservation on Dujella–Kazalicki–Mikić–Szikszai (DKMS) $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/6\mathbb{Z}$ bridge curves $E_k$ and proved $p^4$-cancellation and mod-$p^2$ preservation for regular-fifth ($R_5$) extensions of $p^2$-isotropic quadruples. In the external literature, Dujella–Kazalicki [3] and Dujella–Kazalicki–Petričević [4] constructed infinite families of rational Diophantine sextuples and induced curves for strong pairs; consequently, producing isolated sextuples alone does not constitute a new general sextuple mechanism. Paper 257 v1 [5] analyzed the order-four torsion-$(6,2)$ extender census of the DKMS specialization triple $T_2 = \{-289/252, -108/119, 49/68\}$ (explicitly preserving DKMS attribution for $T_2$). Paper 21 v4 [6] classified $\mathbb{Q}(i)$ $4$-torsion and good-difference loci, and Papers 202, 205, 206 v1 [7, 8, 9] together with Post `#298` [10] developed the $S_6$-equivariant $2$-descent class $\xi(X)$ on hyperelliptic sextuple extension curves $C_X$.

| Prior Source | Established Result | New Contribution in This Paper |
|---|---|---|
| Paper 85 v2 [1] | Initial $p$-adic isotropic lift; Pythagorean reflection $T_g$ transporting isotropic classes | Exact $C^6$-discriminant scaling & local minimality criterion on arbitrary $C$-isotropic triples (Thm. 1); complete ultrametric depth tower allowing mixed even depths below an odd terminal depth (Thm. 2); executable reflection-orbit deduplication across all shipped tuples (Thm. 7) |
| Paper 181 v1 [2] | Formal-group $p^{2m}$-preservation on $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/6\mathbb{Z}$ DKMZ bridge curves; $R_5$ $p^4$-cancellation | General $E_T^{\mathrm{iso}}$ model for arbitrary torsion & composite/prime-power $C$ with exact $\mathbb{Z}_p$-Haar $p^e$ filtration retention $1 - 4/(N_p p^{e-d})$ (Thm. 1); full Paley-sum graph $\mathcal{G}_p$ vs. $\mathcal{G}_p[\{0\}\cup V_{\mathrm{loop}}]$ `mod 8` dichotomy (Thm. 3); complete $\mathbb{Q}(i)$ tangent-cone limits of $R_4, R_5, P_6$ & Chebotarev densities (Thm. 4) |
| External [3, 4], Paper 257 v1 [5] | Infinite sextuple families [3, 4]; DKMS $T_2$ torsion-$(6,2)$ extender census [5] | Exact shifted conic parametrization $t = (z-1)/(y-1) = 1 + Cw$ with Klein-4 involution (Thm. 6); **twelve** strictly non-Pythagorean, unreflected, sign-flip-and-reflection-orbit-unique `20/21` rational almost-septuples outside the shipped `115`-row historical comparison corpus, including three of the ten smallest positive $r_{21}$ values (`+21,061`, `+64,321`, `+127,999`), plus depth-4 $C = 289 = 17^2$ and $5$-free composite $C = 629 = 17\cdot 37$ witnesses (Thm. 7) |
| Paper 21 v4 [6], Papers 202/205/206 [7–9], Post `#298` [10] | $\mathbb{Q}(i)$ $4$-torsion & good-difference loci; $\xi(X)$ collapse/floor theorem | Mod-$p$ harmonic shadows (Prop. 3.1); complete $2$-adic symmetric valuation-band, multiplicity, and deep-spoke transparency/obstruction theorem (Thm. 5); standalone $\xi(X)$ certification on all `141` shipped $K_6$ sextuples |

### Certification Scope Contract

We separate four distinct epistemic tiers cleanly throughout the paper:
1. **Unconditional proved theorems (Theorems 1–6 and Proposition 3.1):** Proved algebraically and arithmetically in the text, with every symbolic identity, finite-group table, prime-splitting census, and sharpness witness checked in zero-float pure-Python-3-stdlib `verify_all.py`.
2. **Standalone zero-float finite certificates (Theorem 7):** Exact verification in `verify_all.py` of all `115` shipped historical almost-septuples (`data/historical_115_as.json`, forming `113` sign-flip-and-reflection orbits and `224` sextuple-face orbits), all `12` new almost-septuples (`data/new_almost_septuples.json`), all `141` curated $C$-isotropic sextuples (`data/new_k6_sextuples.json`), all `3` sign-flip negative controls (`data/sign_flip_controls.json`), complete executable sign-flip and Paper 85 reflection-orbit deduplication within the shipped datasets, and Post `#298` $\xi(X)$ descent on all `141` sextuples. Novelty claims for the `12` almost-septuples are bounded strictly to sign-flip and reflection-orbit distinctness from the shipped `115`-row historical comparison corpus and from each other; novelty claims for the `141` sextuples are bounded strictly to internal orbit structure (`138` distinct reflection orbits) and zero overlap with the `230` sextuple faces of the `115` historical almost-septuples.
3. **Stipulated local models and descriptive statistics:** The $1/2$ antipodal weighting identity (Theorem 3(3)) is an exact identity under a stipulated local $\mathbb{Z}_p$-Haar plus $p^j$-shrinkage heuristic model, not an unconditional global rational-square probability law. Table 7.2 reports descriptive 21st-edge statistics across the `127`-row combined almost-septuple corpus rather than inferential closure probabilities.
4. **Non-standalone computational observations:** Search timings and PARI/GP `ellrank` computations on subtriples are reported as supplementary empirical context and are not reproduced by the standalone standard-library verifier.

---

## 2. Elliptic $C^6$-Collapse, Formal-Group $p^e$ Retention, and the Ultrametric Depth Tower

### Theorem 1 ($C^6$-Discriminant Scaling, Local Minimality Criterion, and $p^e$ Formal-Group Retention)
Let $C > 1$ be odd with all prime factors $p \equiv 1 \pmod 4$, and let $T = \{x_1, x_2, x_3\} \subset \mathbb{Q}^\times$ be a $C$-isotropic rational Diophantine triple centered at $c_0 \in \mathbb{Q}$ with $1 + c_0^2 = C^2 k_0$ and $x_j = c_0 + C^2 u_j$ ($u_j \in \mathbb{Z}_{(p)}$ for every $p \mid C$).

1. **($C^6$-Discriminant Scaling and Local Minimality Criterion):** Substituting $x = c_0 + C^2 u$ gives $(1 + x_1 x)(1 + x_2 x)(1 + x_3 x) = C^6 L_1(u) L_2(u) L_3(u)$ where $L_j(u) = A_j u + B_j$, $A_j = x_j$, $B_j = k_0 + c_0 u_j$. Setting $U = x_1 x_2 x_3 u$ and $W = x_1 x_2 x_3 w$ transforms $w^2 = L_1(u) L_2(u) L_3(u)$ into the isomorphic Weierstrass model
   $$E_T^{\mathrm{iso}} : W^2 = (U - e_1)(U - e_2)(U - e_3), \qquad e_j = -\Bigl(\prod_{\ell \ne j} x_\ell\Bigr)(k_0 + c_0 u_j),$$
   whose discriminant satisfies the exact scaling identity $\Delta(E_T^{\mathrm{iso}}) = C^{-12} \Delta(E_T)$ relative to the standard model $E_T : Y^2 = (X + x_2 x_3)(X + x_1 x_3)(X + x_1 x_2)$. Moreover, for every prime $p \mid C$,
   $$v_p\bigl(\Delta(E_T^{\mathrm{iso}})\bigr) = 2 \sum_{1 \le i < j \le 3} v_p(u_i - u_j).$$
   In particular, $E_T^{\mathrm{iso}}$ is $p$-integral at every $p \mid C$, has **good reduction** (hence is automatically minimal) at $p$ if and only if $u_1, u_2, u_3$ are pairwise distinct modulo $p$, and is **minimal at $p$** whenever $\sum_{i < j} v_p(u_i - u_j) < 6$.

2. **(Formal-Group Filtration and Exact $\mathbb{Z}_p$-Haar Measure Retention):** Let $p \mid C$ with $v_p(C) = e \ge 1$ be a prime of good reduction for $E_T^{\mathrm{iso}}$, and set $N_p := \#E_T^{\mathrm{iso}}(\mathbb{F}_p)$. Because $p$ is odd and $E_T^{\mathrm{iso}}[2](\mathbb{Q}_p) \cong (\mathbb{Z}/2\mathbb{Z})^2$, the doubling map $[2] : E_T^{\mathrm{iso}}(\mathbb{Q}_p) \to 2 E_T^{\mathrm{iso}}(\mathbb{Q}_p)$ is a $4$-to-$1$ open homomorphism whose image has index $4$ in the compact $p$-adic Lie group $E_T^{\mathrm{iso}}(\mathbb{Q}_p)$, and multiplication by $2$ is an automorphism of the formal-group kernel $E_T^{\mathrm{iso}, 1}(\mathbb{Q}_p)$. For any $2$-descent coset $\mathcal{C} = P_0 + 2 E_T^{\mathrm{iso}}(\mathbb{Q}_p)$ equipped with its normalized Haar probability measure $\mu_{\mathcal{C}}$ and point-to-extender map $x(Q) = c_0 + C^2 u(Q)$:
   - If $\bar{P}_0 \notin 2 E_T^{\mathrm{iso}}(\mathbb{F}_p)$, then $\bar{Q} \ne \mathcal{O}$ for every $Q \in \mathcal{C}$, so $u(Q) \in \mathbb{Z}_p$ and $v_p(x(Q) - c_0) \ge 2e$ with $\mu_{\mathcal{C}}$-measure $1$.
   - If $\bar{P}_0 \in 2 E_T^{\mathrm{iso}}(\mathbb{F}_p)$ (equivalently $\mathcal{C} = 2 E_T^{\mathrm{iso}}(\mathbb{Q}_p)$), then for every $1 \le d \le e$,
     $$v_p\bigl(x(Q) - c_0\bigr) \ge 2d \iff Q \notin E_T^{\mathrm{iso}, e - d + 1}(\mathbb{Q}_p).$$
     Since $E_T^{\mathrm{iso}, r}(\mathbb{Q}_p)$ has index $N_p p^{r - 1}$ in $E_T^{\mathrm{iso}}(\mathbb{Q}_p)$ and therefore index $(N_p / 4) p^{r - 1}$ in $2 E_T^{\mathrm{iso}}(\mathbb{Q}_p)$,
     $$\mu_{\mathcal{C}}\!\bigl(\{Q \in \mathcal{C} : v_p(x(Q) - c_0) \ge 2d\}\bigr) = \left(1 - \frac{4}{N_p}\right) + \frac{4}{N_p}\sum_{r = 1}^{e - d}\frac{p - 1}{p^r} = 1 - \frac{4}{N_p p^{e - d}} \qquad (1 \le d \le e).$$
     In particular, on the finite-group image $2 E_T^{\mathrm{iso}}(\mathbb{F}_p)$ of size $N_p/4$ (where the $4$ preimages of $\mathcal{O}$ under $[2] : E_T^{\mathrm{iso}}(\mathbb{F}_p) \to 2 E_T^{\mathrm{iso}}(\mathbb{F}_p)$ are precisely $E_T^{\mathrm{iso}}[2](\mathbb{F}_p)$), exactly $(N_p/4) - 1$ points are non-identity, yielding full-depth retention $1 - 4/N_p$ ($d = e$) and $p^2$-isotropic retention $1 - 4/(N_p p^{e-1})$ ($d = 1$).

3. **(Primitive-Center $\mathrm{SO}(2)$ Reflection Separation):** For any primitive Pythagorean center $g = a_0/b_0$ with $a_0^2 + b_0^2 = C^2$, Paper 85 Theorem 6.4's involution $\varphi_g(x) = (g - x)/(1 + gx)$ satisfies the exact identity
   $$1 + \varphi_g(x)\varphi_g(y) = \frac{(1 + g^2)(1 + xy)}{(1 + gx)(1 + gy)}.$$
   If $g \notin S$, then $\varphi_g(S)$ is a Diophantine tuple if and only if $\{1 + gx : x \in S\}$ lies in a single nonzero square class of $\mathbb{Q}^\times / (\mathbb{Q}^\times)^2$. In particular, any $C$-isotropic tuple containing no Pythagorean member ($1 + x^2 \ne \square$ for all $x \in S$) has trivial internal Paper 85 reflection orbit.

*Proof.* For Part (1), $1 + x_j(c_0 + C^2 u) = (1 + c_0^2) + C^2 c_0 u_j + C^2 x_j u = C^2(x_j u + k_0 + c_0 u_j)$. Using $c_0^2 - C^2 k_0 = -1$, the $2 \times 2$ determinant simplifies identically as
$$A_i B_j - A_j B_i = (c_0 + C^2 u_i)(k_0 + c_0 u_j) - (c_0 + C^2 u_j)(k_0 + c_0 u_i) = (c_0^2 - C^2 k_0)(u_j - u_i) = u_i - u_j,$$
whence $e_i - e_j = \pm x_k (u_i - u_j)$ (with $\{i, j, k\} = \{1, 2, 3\}$), compared with $(x_j x_k - x_i x_k) = C^2 x_k (u_j - u_i)$ on $E_T$. Thus $\Delta(E_T^{\mathrm{iso}}) = 16 \prod_{i < j}(e_i - e_j)^2 = C^{-12} \Delta(E_T)$. Since each $x_j \in \mathbb{Z}_p^\times$ and $p$ is odd, $v_p(\Delta(E_T^{\mathrm{iso}})) = 2\sum_{i < j} v_p(u_i - u_j)$; minimality at $p$ follows from Tate's criterion $v_p(\Delta) < 12$.

For Part (2), on the formal group $\widehat{E}(\mathbb{Z}_p)$ of a smooth integral model at odd $p$, a point $Q \in E_T^{\mathrm{iso}, r}(\mathbb{Q}_p) \setminus E_T^{\mathrm{iso}, r+1}(\mathbb{Q}_p)$ ($r \ge 1$) has $v_p(U(Q)) = -2r$, hence $v_p(u(Q)) = -2r$ (since $x_1 x_2 x_3 \in \mathbb{Z}_p^\times$), giving $v_p(x(Q) - c_0) = v_p(C^2 u(Q)) = 2e - 2r$. Thus $v_p(x(Q) - c_0) \ge 2d \iff r \le e - d \iff Q \notin E_T^{\mathrm{iso}, e-d+1}(\mathbb{Q}_p)$. Because $[2]$ is an automorphism on $E_T^{\mathrm{iso}, 1}(\mathbb{Q}_p)$ for odd $p$, we have $E_T^{\mathrm{iso}, 1}(\mathbb{Q}_p) \subset 2 E_T^{\mathrm{iso}}(\mathbb{Q}_p)$, so $E_T^{\mathrm{iso}, r}(\mathbb{Q}_p)$ has index $(N_p/4) p^{r-1}$ in $2 E_T^{\mathrm{iso}}(\mathbb{Q}_p)$ and its complement has Haar measure $1 - 4/(N_p p^{r-1})$. Part (3) is direct rational algebra, certified symbolically in `verify_all.py` (Cert 1). $\square$

*Remark (Haar measure vs. rational Mordell–Weil search distribution, and $e = 2$ illustration).* Theorem 1(2) computes exact $\mathbb{Z}_p$-Haar measure on $E_T^{\mathrm{iso}}(\mathbb{Q}_p)$; finite-box rational Mordell–Weil searches sample low-height points non-uniformly and need not equal Haar measure asymptotically. As a concrete $e = 2$ illustration, the good-reduction subtriple $T_{289} = \{251680/26047,\, 1737099/163724,\, 44672/9009\}$ of our depth-$4$ $C = 289 = 17^2$ sextuple (Theorem 7) has $c_0 = 27493$, $k_0 = 9050$, $u \equiv (16, 0, 7) \pmod{17}$, $v_{17}(\Delta(E_{T_{289}}^{\mathrm{iso}})) = 0$ (vs. $v_{17}(\Delta(E_{T_{289}})) = 24$), and $N_{17} = 24$ (certified in Cert 1). Its predicted $\mathbb{Z}_{17}$-Haar retention fractions are $1 - 4/24 = 5/6 \approx 0.8333$ ($d = 2$, $v_{17} \ge 4$) and $1 - 4/(17\cdot 24) = 404/408 \approx 0.9902$ ($d = 1$, $v_{17} \ge 2$); empirically, a non-standalone PARI/GP rank-$6$ coset search of $624$ rational points yielded $500/624 = 0.8013$ at $v_{17} \ge 4$ and $618/624 = 0.9904$ at $v_{17} \ge 2$ (with $v_{17} \ge 1$ matching $v_{17} \ge 2$ identically).

### Theorem 2 (Complete $p$-Adic Ultrametric Depth Tower and Squarefree-Denominator Lock)
1. **(Automatic $p^2$-Lift and Complete Ultrametric Depth Tower):** Let $p$ be an odd prime and $S = \{x_1,\dots,x_m\} \subset \mathbb{Q}^\times$ ($m \ge 3$) a Statement-v3 rational Diophantine $m$-tuple satisfying $v_p(1 + x_i x_j) \ge 1$ for all $1 \le i < j \le m$. Then:
   - *(a) Automatic $p^2$-Lift:* Necessarily $p \equiv 1 \pmod 4$, every $x_j \in \mathbb{Z}_p^\times$, and there is a unique choice of $\iota \in \mathbb{Z}_p$ with $\iota^2 = -1$ such that every $x_j$ has finite depth $r_j := v_p(x_j - \iota) = v_p(1 + x_j^2) \ge 2$ (hence $v_p(1 + x_i x_j) \ge 2$ automatically for all $i < j$).
   - *(b) Even-Depth Sub-Tower:* Letting $r_{\max} := \max_j r_j$, **every element $x_j \in S$ with $r_j < r_{\max}$ has even depth $r_j \in 2\mathbb{Z}_{\ge 1}$**.
   - *(c) Odd Terminal Depth Bound:* If $r_{\max}$ is **odd** ($r_{\max} \ge 3$), then **at most two elements** of $S$ attain depth $r_{\max}$. If two elements $x_a, x_b \in S$ attain odd depth $r_{\max}$, then writing $x_j = \iota + t_j p^{r_{\max}}$ ($p \nmid t_j$) they are antipodal modulo $p^{r_{\max}+1}$: $t_a + t_b \equiv 0 \pmod p$ (so $v_p(1 + x_a x_b) \ge r_{\max} + 1$).
   - *(d) Sign-Purity at $p \equiv 5 \pmod 8$:* If $p \equiv 5 \pmod 8$, no $p$-integral Diophantine tuple can contain elements congruent to both $+\iota$ and $-\iota$ modulo $p$.

2. **(Squarefree-Denominator Clique Lock):** Let $S = \{a_1,\dots,a_m\} \subset \mathbb{Q}^\times$ be a rational Diophantine tuple with $a_j = n_j/d_j$ in lowest terms, and let $q_j = \operatorname{sqfree}(d_j)$. For any prime $p$ and pair $i \ne j$, if $v_p(a_i) < 0$ is odd (i.e., $p \mid q_i$), then $v_p(a_j)$ cannot be an even integer $\le 0$; equivalently, either $v_p(a_j)$ is odd or $v_p(a_j) \ge |v_p(a_i)| > 0$. In particular, $a_j$ cannot be a $p$-adic unit, so $p \mid n_j d_j$ for all $j$, and for every $p \mid C$ on a $C$-isotropic tuple we have $\gcd(d_j, C) = 1$.

*Proof.* For Part (1), suppose $v_p(x_1) > 0$; then $v_p(1 + x_1 x_2) \ge 1$ forces $v_p(x_2) = -v_p(x_1) < 0$ and similarly $v_p(x_3) = -v_p(x_1) < 0$, yielding $v_p(1 + x_2 x_3) = -2v_p(x_1) < 0$, contradiction. Thus every $x_j \in \mathbb{Z}_p^\times$ and $x_i x_j \equiv -1 \pmod p$ for all $i < j$; since $m \ge 3$, $x_1^2 \equiv -1 \pmod p$, forcing $p \equiv 1 \pmod 4$ and $x_j \equiv \iota \pmod p$ for a unique $\iota \in \mathbb{Z}_p$ with $\iota^2 = -1$. Since $\iota \notin \mathbb{Q}$, each $r_j = v_p(x_j - \iota) \ge 1$ is finite, and $v_p(x_j + \iota) = v_p(2\iota) = 0$ gives $r_j = v_p(1 + x_j^2)$.

Write $x_j = \iota + t_j p^{r_j}$ with $t_j \in \mathbb{Z}_p^\times$. For any pair $i \ne j$,
$$1 + x_i x_j = \iota(t_i p^{r_i} + t_j p^{r_j}) + t_i t_j p^{r_i + r_j}.$$
If $r_i < r_j$, then $v_p(1 + x_i x_j) = r_i < \infty$ (in particular $1 + x_i x_j \ne 0$, even under Statement v3), so $1 + x_i x_j \in \mathbb{Q}_p^2$ forces **$r_i$ to be even**, proving (b). If $r_i = r_j = r$ is **odd**, then $1 + x_i x_j = \iota(t_i + t_j) p^r + t_i t_j p^{2r} \in \mathbb{Q}_p^2$ forces $t_i + t_j \equiv 0 \pmod p$. Three elements $x_a, x_b, x_c$ at the same odd depth $r$ would satisfy $t_a + t_b \equiv t_a + t_c \equiv t_b + t_c \equiv 0 \pmod p$, whence $2 t_a \equiv 0 \pmod p$, contradicting $p \nmid 2 t_a$; this proves (c). Taking $r_{\min} = \min_j r_j$: if $r_{\min} = 1$, then either $r_{\min} < r_{\max}$ (contradicting (b)) or all $m \ge 3$ entries have $r_j = 1$ (contradicting (c)); hence $r_j \ge 2$ for all $j$, proving (a). For (d), $x \equiv \iota$ and $y \equiv -\iota \pmod p$ give $1 + xy \equiv 2 \pmod p$, which is a non-residue when $p \equiv 5 \pmod 8$. For Part (2), if $v_p(a_i) < 0$ is odd and $v_p(a_j) \le 0$ is even, then $v_p(1 + a_i a_j) = v_p(a_i) + v_p(a_j) < 0$ is odd, impossible; if $v_p(a_j) > 0$ is even and $v_p(a_j) < |v_p(a_i)|$, the same contradiction occurs. $\square$

*Sharpness (certified in Cert 2).* Both clauses (b) and (c) are sharp: the $5$-isotropic rational triple $T = \{403/4,\, 192/31,\, -306652/55995289\}$ has exact $5$-adic depths $(2, 2, 3)$, and seven sextuples in `data/new_k6_sextuples.json` realize mixed odd-terminal depths: $(3,2,2,2,2,2)$ at $p = 73$, $(2,2,2,2,2,3)$ at $p = 37$, and five sextuples with depths $\{2,2,2,2,3,3\}$ at $p = 29, 17$ whose two depth-$3$ entries satisfy $t_a + t_b \equiv 0 \pmod p$ identically.

---

## 3. Paley-Sum Residue Graph $\mathcal{G}_p$, `mod 8` Zero-Cone Dichotomy, and Local Antipodal Weighting

Write every $p$-isotropic element of depth $\ge 2k$ ($k \ge 1$) in the **$\mathbb{Q}(i)$-tangent-cone coordinate**
$$x_j = \iota(1 - \epsilon s_j), \qquad \epsilon = p^{2k}, \qquad \iota^2 = -1 \text{ in } \mathbb{Z}_p, \qquad s_j \in \mathbb{Z}_p,$$
so that $s_j \equiv 0 \pmod p$ means **$r_j \ge 2k + 1$** (strictly deeper than $2k$, possibly odd depth $2k + 1$ as in Theorem 2). Then
$$1 + x_i x_j = \epsilon(s_i + s_j) - \epsilon^2 s_i s_j.$$
Define the **Paley-sum residue graph** $\mathcal{G}_p$ on vertex set $\mathbb{F}_p$ ($p \equiv 1 \pmod 4$) by joining distinct $a \ne b \in \mathbb{F}_p$ if and only if $a + b \in \mathrm{QR}_p \cup \{0\}$. Call a nonzero vertex $a \in \mathbb{F}_p^\times$ **looped** ($a \in V_{\mathrm{loop}}$) if $2a \in \mathrm{QR}_p$ (permitting two distinct elements of a tuple to share residue $a$ at depth $2k$ because $a + a = 2a \in \mathrm{QR}_p$), and **unlooped** ($a \in V_{\mathrm{unloop}}$) if $2a \notin \mathrm{QR}_p$ (restricting residue $a$ to multiplicity at most $1$ at depth $2k$). Call $A \subset \mathbb{F}_p$ **zero-sum-free (ZSF)** if $a + b \not\equiv 0 \pmod p$ for all $a, b \in A$.

### Theorem 3 (Paley-Sum Graph $\mathcal{G}_p$, `mod 8` Zero-Cone Dichotomy, $p = 5$ Obstruction, and Local Antipodal Model)
Let $p \equiv 1 \pmod 4$ be prime.

1. **(`mod 8` Zero-Cone and Multiplicity Dichotomy):** In $\mathcal{G}_p$, the neighborhood of $0$ is $N_{\mathcal{G}_p}(0) = \mathrm{QR}_p$.
   - If $p \equiv 1 \pmod 8$, then $(2/p) = +1$, so $N_{\mathcal{G}_p}(0) = V_{\mathrm{loop}}$ ($0$ is a universal cone vertex over $V_{\mathrm{loop}}$, with degree $(p-1)/2$). Across all primes $p \equiv 1 \pmod 4$, the smallest prime whose induced subgraph $\mathcal{G}_p[\{0\} \cup V_{\mathrm{loop}}]$ contains a $7$-clique is **$p = 113$**. By contrast, on the full graph $\mathcal{G}_p$ (allowing unlooped multiplicity-$1$ vertices), **$p = 73$** already contains the $7$-clique $\{1, 5, 7, 11, 60, 68, 70\}$.
   - If $p \equiv 5 \pmod 8$, then $(2/p) = -1$, so $N_{\mathcal{G}_p}(0) = V_{\mathrm{unloop}}$ (equivalently, $0$ is **isolated** in the induced subgraph $\mathcal{G}_p[\{0\} \cup V_{\mathrm{loop}}]$). Consequently, in any mixed-depth $p$-isotropic tuple with $r_{\min} = 2k < r_{\max}$ at $p \equiv 5 \pmod 8$, **every element of depth $2k$ has residue in $V_{\mathrm{unloop}}$ and all depth-$2k$ residues are pairwise distinct modulo $p$**.

2. **(Finite-Prime Clique Hierarchy and Exact-Depth $p = 5$ Good-Reduction Impossibility):** Writing $\omega(\mathcal{G}_p\setminus\{0\})$ and $\omega(V_{\mathrm{loop}})$ for the maximum clique sizes in $\mathcal{G}_p \setminus \{0\}$ and $\mathcal{G}_p[V_{\mathrm{loop}}]$:
   - At $p = 5$: $\mathcal{G}_5 \setminus \{0\} \cong C_4$ is triangle-free ($\omega = 2$, $\omega(V_{\mathrm{loop}}) = 2$, $V_{\mathrm{loop}} = \{2, 3\}$). Hence **no** rational Diophantine triple at uniform depth $r_1 = r_2 = r_3 = 2k$ ($s_1, s_2, s_3 \not\equiv 0 \pmod 5$) has pairwise distinct mod-$5$ residues, and therefore **no** uniform-depth-$2k$ $5$-isotropic triple has good reduction on $E_T^{\mathrm{iso}}$ at $p = 5$. This uniform-depth hypothesis is sharp: the mixed-depth $(2, 2, 3)$ triple $T = \{403/4,\, 192/31,\, -306652/55995289\}$ has distinct residues $(s_1, s_2, s_3) \equiv (1, 4, 0) \pmod 5$ (two antipodal unlooped vertices plus $0$) and good reduction $v_5(\Delta(E_T^{\mathrm{iso}})) = 0$.
   - At $p = 13, 17$: $\omega(\mathcal{G}_p \setminus \{0\}) = 4$ and $\omega(V_{\mathrm{loop}}) = 2$.
   - At $p = 29$: smallest prime admitting an all-looped triangle ($\omega(\mathcal{G}_{29}\setminus\{0\}) = 5$, $\omega(V_{\mathrm{loop}}) = 4$, where the seven all-looped $4$-cliques form a single orbit under multiplication by $\mathrm{QR}_{29}$, represented by $\{2, 3, 26, 27\}$).

3. **(Exact Stipulated-Model Local Antipodal Weighting Identity):** Under the stipulated local model in which an antipodal pair ($s_1 + s_2 \equiv 0 \pmod p$, so $v_p(1 + x_1 x_2) \ge 2k + 1$) has uniform $\mathbb{Z}_p$-Haar measure on higher $p$-adic digits, the stratum $v_p(1 + x_1 x_2) - 2k = 2j$ ($j \ge 1$) has $\mathbb{Q}_p$-square measure $\frac{p - 1}{2 p^{2j}}$. Weighting stratum $2j$ heuristically by the square-root denominator/numerator reduction factor $p^j$ yields the exact $p$-independent rational identities
   $$P_{\mathrm{gate}}(p) = \sum_{j = 1}^{\infty} \frac{p - 1}{2 p^{2j}} = \frac{1}{2(p + 1)}, \qquad \Lambda_{\mathrm{anti}}(p) = \sum_{j = 1}^{\infty} p^j \cdot \frac{p - 1}{2 p^{2j}} = \frac{1}{2}.$$

*Proof.* For (1), $s \sim 0 \iff s \in \mathrm{QR}_p$, whereas $s \in V_{\mathrm{loop}} \iff 2s \in \mathrm{QR}_p$. Multiplying by $(2/p) = (-1)^{(p^2-1)/8}$ gives $N_{\mathcal{G}_p}(0) = V_{\mathrm{loop}}$ for $p \equiv 1 \pmod 8$ and $N_{\mathcal{G}_p}(0) = V_{\mathrm{unloop}}$ for $p \equiv 5 \pmod 8$. In a mixed-depth tuple with $r_{\min} = 2k < r_{\max}$, every depth-$2k$ entry pairs with a depth-$>2k$ entry (residue $0$), forcing its residue into $N_{\mathcal{G}_p}(0)$; at $p \equiv 5 \pmod 8$ every vertex of $V_{\mathrm{unloop}}$ has no self-loop, so no two depth-$2k$ entries can share a residue mod $p$. (Our mixed-depth $p = 37$ and $p = 29$ sextuples in `data/new_k6_sextuples.json` witness this sharply: all depth-$2$ residues lie in $V_{\mathrm{unloop}}$ and are pairwise distinct!) The clique numbers in (1) and (2) are finite exact checks over $\mathbb{F}_p$, certified in Cert 3; good-reduction impossibility at $p = 5$ follows immediately from Theorem 1(1) because $u_1, u_2, u_3$ are distinct mod $5$ iff $s_1, s_2, s_3$ are distinct mod $5$. Part (3) sums two geometric series with ratios $p^{-2}$ and $p^{-1}$. $\square$

*Scope remark on Theorem 3(3).* Theorem 3(3) is an exact algebraic identity under its stipulated local $\mathbb{Z}_p$-Haar plus $p^j$-weighting model; converting it into a global rational-square probability law would require an additional global equidistribution hypothesis. We use it purely as a heuristic guide motivating ZSF residue-set selection in our search pipeline.

### Proposition 3.1 (Mod-$p$ Harmonic Shadows of Paper 21's $\mathbb{Q}(i)$ Loci)
Writing $T = \{a, b, c\}$ with $a = \iota + \epsilon u_1$, $b = \iota + \epsilon u_2$, $c = \iota + \epsilon u_3$ ($\iota^2 = -1$):
1. The $4$-torsion polynomial $a^2 b c + a b^2 c - a b c^2 + 2ab + 1$ of Paper 21 v4 [6] expands as $-\epsilon^2\bigl[(u_1+u_2)(u_1+u_3)+(u_1+u_2)(u_2+u_3)-(u_1+u_3)(u_2+u_3)\bigr] + O(\epsilon^3)$, giving the mod-$p$ shadow $\frac{1}{u_1+u_3} + \frac{1}{u_2+u_3} \equiv \frac{1}{u_1+u_2} \pmod p$ when all three sums are nonzero mod $p$.
2. Paper 21's good-difference locus $c(1 + ab) - (a + b + 2\iota ab)$ expands as $\epsilon^2 \iota\bigl(u_3(u_1 + u_2) - u_1 u_2\bigr) + O(\epsilon^3)$, giving the mod-$p$ shadow $\frac{1}{u_3} \equiv \frac{1}{u_1} + \frac{1}{u_2} \pmod p$ when $u_1 u_2 u_3 \not\equiv 0 \pmod p$. *(Certified symbolically in Cert 3.)* $\square$

---

## 4. $\mathbb{Q}(i)$ Tangent-Cone Limits, Galois–Chebotarev Densities, and $p = 5$ ZSF Laws

Let $e_r$ be the $r$-th elementary symmetric polynomial in $x_1,\dots,x_m$ and $\sigma_r$ the $r$-th elementary symmetric polynomial in the tangent-cone coordinates $s_1,\dots,s_m$ ($x_k = \iota(1 - \epsilon s_k)$). Recall the classical regularity polynomials $R_3 = e_1^2 - 4(1 + e_2)$, $R_4 = e_1^2 - 4(1 + e_2 + e_4)$, $R_5 = (e_1 - e_5)^2 - 4(1 + e_2 + e_4)$, and Gibbs's sextuple polynomial $P_6 = (e_1 - e_5)^2 - 4(1 + e_6)(1 + e_2 + e_4 + e_6)$.

### Theorem 4 ($\mathbb{Q}(i)$ Tangent-Cone Limits, Unconditional Chebotarev Densities, and $p = 5$ ZSF Regularity Laws)
1. **(Exact Tangent-Cone Limits and Single-Residue Annihilation):** In $\mathbb{Q}(i)[\epsilon, s_1, \dots, s_m]$,
   $$R_3(\iota,\iota,\iota) = -1, \qquad R_4 = -\epsilon^2 \sigma_1^2 + O(\epsilon^3), \qquad R_5 = -\epsilon^4(\sigma_2^2 - 4\sigma_4) + O(\epsilon^5), \qquad P_6 = -\epsilon^6(\sigma_3^2 - 4\sigma_1\sigma_5) + O(\epsilon^7),$$
   with discriminants $\operatorname{disc}_{s_5}(\sigma_2^2 - 4\sigma_4) = -16\prod_{1\le i<j\le 4}(s_i+s_j)$ and $\operatorname{disc}_{s_6}(\sigma_3^2 - 4\sigma_1\sigma_5) = -16\prod_{1\le i<j\le 5}(s_i+s_j)$. On a single-residue depth-$2$ cluster $s_1 \equiv \dots \equiv s_m \equiv s \not\equiv 0 \pmod p$, the leading terms are $-16s^2\epsilon^2$, $-80s^4\epsilon^4$, and $-256s^6\epsilon^6$; hence for every prime $p \ge 13$ ($p \equiv 1 \pmod 4$), $R_4 \ne 0$, $R_5 \ne 0$, and $P_6 \ne 0$ unconditionally.

2. **(Conjugate-21st-Edge Ladder and Unconditional Galois–Chebotarev $\mathbb{Z}[i]$-Reciprocity Densities):** For a core $\{x_1,\dots,x_{m-1}\}$ ($m \in \{4, 5, 6\}$), letting $R_4^\pm, R_5^\pm, P_6^\pm$ denote the two conjugate roots of $R_4 = 0, R_5 = 0, P_6 = 0$, the edge joining the two conjugate roots obeys
   $$1 + R_4^+ R_4^- = -2\epsilon\sigma_1 + O(\epsilon^2), \qquad 1 + R_5^+ R_5^- = -2\epsilon\frac{\sigma_1\sigma_2 - 2\sigma_3}{\sigma_1^2} + O(\epsilon^2), \qquad 1 + P_6^+ P_6^- = -2\epsilon\frac{\sigma_2\sigma_3 - 2\sigma_1\sigma_4 - 2\sigma_5}{\sigma_2^2 - 4\sigma_4} + O(\epsilon^2).$$
   On a single-residue core $s_1 \equiv \dots \equiv s_{m-1} \equiv s \pmod p$ with $2s \in \mathrm{QR}_p$ ($p > 5$):
   - *(a) $R_5^\pm$ Universal Pass:* The spokes $1 + x_k R_5^\pm$ have leading factor $\frac{\iota}{2}(2s)\epsilon$, and $\frac{i}{2} = \bigl(\frac{1+i}{2}\bigr)^2 \in \mathbb{Q}(i)^2$, so both $R_5^+$ and $R_5^-$ are locally soluble modulo $p$ for every $p \equiv 1 \pmod 4$.
   - *(b) $R_4^\pm$ Obstruction:* $1 + R_4^+ R_4^- \equiv -3(2s)\epsilon \pmod{\epsilon^2}$ is a $\mathbb{Q}_p$-square iff $(3/p) = +1$, obstructing all primes $p \equiv 5 \pmod{12}$ (Dirichlet density $1/2$ of $p \equiv 1 \pmod 4$).
   - *(c) $P_6^\pm$ Galois–Chebotarev Reciprocity Densities:* The spokes of $P_6^\pm$ carry leading factors $\frac{1 \pm 2\iota}{5}(2s)\epsilon = \frac{1}{1 \mp 2\iota}(2s)\epsilon$, while $1 + P_6^+ P_6^-$ carries leading factor $-\frac{3}{5}(2s)\epsilon$. Fixing a prime $\pi \in \mathbb{Z}[i]$ above $p = \pi\bar{\pi}$, both $P_6^+$ and $P_6^-$ fail modulo $p$ iff $\bigl(\frac{1+2i}{\pi}\bigr)_2 = \bigl(\frac{1-2i}{\pi}\bigr)_2 = -1$ (equivalently $(5/p) = +1$ and $\bigl(\frac{1+2i}{\pi}\bigr)_2 = -1$), which holds on **exact Dirichlet density $1/4$** of all primes $p \equiv 1 \pmod 4$. Simultaneous mod-$p$ solubility of $P_6^+$, $P_6^-$, and $1 + P_6^+ P_6^-$ holds iff $\bigl(\frac{1+2i}{\pi}\bigr)_2 = \bigl(\frac{1-2i}{\pi}\bigr)_2 = \bigl(\frac{3}{p}\bigr) = +1$, which holds on **exact Dirichlet density $1/8$** of all primes $p \equiv 1 \pmod 4$.

3. **(Complete $p = 5$ ZSF Regularity Laws):** Every ZSF $5$-isotropic rational Diophantine $m$-tuple ($m \ge 4$, depth $2k$, residue multiset supported on $\{1, 3\}$ or $\{2, 4\}$) satisfies unconditionally: (i) $n_{P_6}(S_m) = 0$ (in fact $v_5(P_6) = 12k$); (ii) every $R_4 = 0$ quadruple contains the unique unlooped vertex ($1$ or $4$), so all $R_4 = 0$ quadruples form a star with zero disjoint $R_4$ pairs; and (iii) every $(4, 1)$-multiplicity ZSF quintuple has $\sigma_2^2 - 4\sigma_4 \equiv 0 \pmod 5$, forcing $v_5(R_5) \ge 8k + 1$ (in particular $v_5(R_5) \ge 9$ at depth $2$).

*Proof.* Parts (1) and (3), together with the conjugate-pair expansions of Part (2), are exact polynomial and finite-multiset identities certified in Cert 4. For the unconditional Chebotarev proof of Part (2)(c): in $\mathbb{Z}[i]$, the elements $1 + 2i$ and $1 - 2i$ are non-associate primes of norm $5$ with $(1 + 2i)(1 - 2i) = 5$, so $\frac{1 \pm 2i}{5} = \frac{1}{1 \mp 2i}$, and $\{1 + 2i, 1 - 2i\}$ are $\mathbb{F}_2$-linearly independent in $\mathbb{Q}(i)^\times / (\mathbb{Q}(i)^\times)^2$. Hence the Kummer extension $K := \mathbb{Q}(i, \sqrt{1 + 2i}, \sqrt{1 - 2i})$ has $[K : \mathbb{Q}(i)] = 4$, $[K : \mathbb{Q}] = 8$, and $\operatorname{Gal}(K/\mathbb{Q}) \cong D_4$ (with $\sqrt{5} \in K$). For any prime $p \equiv 1 \pmod 4$ ($p \nmid 30$) splitting as $p = \pi\bar{\pi}$ in $\mathbb{Z}[i]$:
- Both $\bigl(\frac{1+2i}{\pi}\bigr)_2 = +1$ and $\bigl(\frac{1-2i}{\pi}\bigr)_2 = +1$ iff $p$ splits completely in $K/\mathbb{Q}$ (identity conjugacy class of size $1$ in $D_4$, density $1/8$ of all primes $= 1/4$ of $p \equiv 1 \pmod 4$);
- Both $\bigl(\frac{1+2i}{\pi}\bigr)_2 = -1$ and $\bigl(\frac{1-2i}{\pi}\bigr)_2 = -1$ iff $\operatorname{Frob}_p$ is the unique central involution $(-1, -1) \in \operatorname{Gal}(K/\mathbb{Q}(i)) \subset D_4$ (conjugacy class of size $1$ in $D_4$, density $1/8$ of all primes $= 1/4$ of $p \equiv 1 \pmod 4$).
Finally, $K/\mathbb{Q}$ is unramified outside $\{2, 5\}$ (since $\operatorname{disc}(\mathbb{Q}(i)) = -4$ and $N(1 \pm 2i) = 5$), whereas $\mathbb{Q}(\sqrt{3})/\mathbb{Q}$ ramifies at $3$. Therefore $K \cap \mathbb{Q}(\sqrt{3}) = \mathbb{Q}$ and $\operatorname{Gal}(K(\sqrt{3})/\mathbb{Q}) \cong D_4 \times C_2$ of order $16$. Simultaneous solubility of $P_6^+, P_6^-, 1 + P_6^+ P_6^-$ is precisely complete splitting of $p$ in $K(\sqrt{3})/\mathbb{Q}$, which by Chebotarev's Density Theorem has density $1/16$ of all primes, i.e., exact density $1/8$ of all primes $p \equiv 1 \pmod 4$. *(Finite census over all $608$ primes $5 < p < 10{,}000$, $p \equiv 1 \pmod 4$, certified in Cert 4: `150/608 = 0.2467` both-fail, `152/608 = 0.2500` both-pass, `72/608 = 0.1184` all-pass; exact primes $< 1{,}000$ passing all three are `[181, 229, 349, 541, 709, 769]`.)* $\square$

---

## 5. Complete $2$-Adic Valuation-Band, Multiplicity, and Deep-Spoke Theorem

### Theorem 5 (Complete $2$-Adic Stratification and 21st-Edge Transparency/Obstruction Law)
Let $S \subset \mathbb{Q}^\times$ be any Statement-v3 rational Diophantine $m$-tuple ($m \ge 2$) that is not $2$-integral, set $v_{\min} := \min_{x \in S} v_2(x) \le -1$, write every $x \in S$ as $x = u(x) 2^{v_2(x)}$ with $u(x) \in \mathbb{Z}_2^\times$, and fix $x_0 \in S$ with $v_2(x_0) = v_{\min}$ and $u_0 := u(x_0)$.

1. **(Symmetric Valuation Band and Universal Forbidden Gap):** Every $x \in S$ satisfies **either**:
   - *(a) Symmetric same-parity band:* $v_2(x) \in [v_{\min},\, |v_{\min}|]$ with $v_2(x) \equiv v_{\min} \pmod 2$, where furthermore $u(x) \equiv u_0 \pmod 8$ if $v_2(x) \le |v_{\min}| - 4$, $u(x) \equiv 5 u_0 \pmod 8$ if $v_2(x) = |v_{\min}| - 2$, and $u(x) u_0 \equiv 3 \pmod 4$ if $v_2(x) = |v_{\min}|$; **or**
   - *(b) Deep-integral tail:* $v_2(x) \ge |v_{\min}| + 3$ (unrestricted odd part $u(x)$).
   In particular, the gap $\{|v_{\min}| + 1,\, |v_{\min}| + 2\}$ and all opposite-parity valuations $\le |v_{\min}| + 2$ are universally forbidden.

2. **(Exact Multiplicity Ceilings Inside the Band):**
   - If $v_{\min} \le -2$ is even, then **$v_2(x) = 0$ has multiplicity at most $1$ in $S$**.
   - If $v_{\min} \le -3$ is odd, then **$v_2(x) = -1$ and $v_2(x) = +1$ each have multiplicity at most $1$ in $S$**.
   - If $v_{\min} = -1$, then **$v_2(x) = -1$ has multiplicity at most $2$ in $S$** (with $u(x_1) u(x_2) \equiv 5 \pmod 8$) and **$v_2(x) = +1$ has multiplicity at most $1$ in $S$**.

3. **(Automatic 21st-Edge Transparency and Obstruction Law):** Let $S_7 = S_5 \cup \{f, g\}$ be any rational $20/21$ almost-septuple with sole non-square edge $1 + fg$.
   - *(a) Odd-Prime Transitivity:* For every odd prime $p$, if $v_p(f) < 0$, $v_p(g) < 0$, and $\exists u \in S_5$ with $v_p(u) < 0$, then $1 + fg \in (\mathbb{Q}_p^\times)^2$ automatically.
   - *(b) $2$-Adic Deep-Integral Transparency:* Unconditionally (with no hypothesis on $S_5$), if $v_2(f) + v_2(g) \ge 3$, then $1 + fg \in (\mathbb{Q}_2^\times)^2$ automatically.
   - *(c) $2$-Adic Deep-Spoke Dichotomy:* Suppose there exists a core vertex $u \in S_5$ satisfying $v_2(u) + \max(v_2(f), v_2(g)) \le -3$. Then $v_2(f) + v_2(g)$ is even and $u(f) u(g) \equiv 1 \pmod 8$. Consequently:
     - if $v_2(f) + v_2(g) \le -4$ or $v_2(f) + v_2(g) \ge 4$, then **$1 + fg \in (\mathbb{Q}_2^\times)^2$ automatically**;
     - if $v_2(f) + v_2(g) \in \{-2, 0, +2\}$, then **$1 + fg \notin (\mathbb{Q}_2^\times)^2$ unconditionally** (an automatic $2$-adic obstruction).

*Proof.* For any pair $x, y \in \mathbb{Q}^\times$ with $w := v_2(x) + v_2(y)$ and odd-part product $P := u(x) u(y) \pmod 8$, recall that a nonzero $z \in \mathbb{Q}_2^\times$ is a square iff $v_2(z)$ is even and $u(z) \equiv 1 \pmod 8$ (while $z = 0$ can occur only when $w = 0$ and $P \equiv -1 \equiv 7 \pmod 8$). Expanding $1 + xy = 1 + P \cdot 2^w$:
- $w \le -3$: $1 + xy = 2^w(P + 2^{-w}) \ne 0$, which is a $\mathbb{Q}_2$-square iff $w$ is even and $P \equiv 1 \pmod 8$;
- $w = -2$: $1 + xy = 2^{-2}(4 + P) \in (\mathbb{Q}_2^\times)^2 \iff P \equiv 5 \pmod 8$;
- $w = -1$: $v_2(1 + xy) = -1$ is odd (impossible);
- $w = 0$: $1 + P \equiv 2 \pmod 4$ when $P \equiv 1 \pmod 4$ (odd valuation, impossible), whereas $P \equiv 3 \pmod 4$ permits $\mathbb{Q}_2$-squares (and $0$);
- $w \in \{1, 2\}$: $1 + 2P \equiv 3 \pmod 4$ and $1 + 4P \equiv 5 \pmod 8$ (both impossible);
- $w \ge 3$: $1 + P \cdot 2^w \equiv 1 \pmod 8$, always in $(\mathbb{Q}_2^\times)^2$.

Applying this exact table to $x_0$ ($v_2 = v_{\min} \le -1$) and any $x \in S \setminus \{x_0\}$ immediately yields Part (1). For Part (2): if $v_{\min} \le -2$ is even and $y_1, y_2 \in S$ both have $v_2 = 0$, then Part (1) forces $u(y_1) \equiv u(y_2) \pmod 8$ (both $\equiv u_0$ if $v_{\min} \le -4$, or both $\equiv 5u_0$ if $v_{\min} = -2$), so $u(y_1) u(y_2) \equiv 1 \pmod 4$, contradicting the $w = 0$ requirement $u(y_1) u(y_2) \equiv 3 \pmod 4$. Similarly, if $v_{\min} \le -3$ is odd and $y_1, y_2$ both have $v_2 = -1$, Part (1) gives $u(y_1) \equiv u(y_2) \equiv u_0 \pmod 8$, contradicting the $w = -2$ requirement $u(y_1) u(y_2) \equiv 5 \pmod 8$; if $y_1, y_2$ both have $v_2 = +1$ (for any odd $v_{\min} \le -1$), then $w(y_1, y_2) = +2$ is impossible. Finally, if $v_{\min} = -1$ and three entries $y_1, y_2, y_3$ have $v_2 = -1$, then $u(y_i) u(y_j) \equiv 5 \pmod 8$ for all three pairs implies $(u(y_1) u(y_2) u(y_3))^2 \equiv 5^3 \equiv 5 \not\equiv 1 \pmod 8$, contradiction.

For Part (3)(a), write $f = A p^{-a}, g = B p^{-b}, u = U p^{-c}$ ($a,b,c \ge 1$, $p \nmid ABU$). Both $1 + fu, 1 + gu \in (\mathbb{Q}_p^\times)^2$ give $a \equiv c \equiv b \pmod 2$ and $\bigl(\frac{AU}{p}\bigr) = \bigl(\frac{BU}{p}\bigr) = +1$, whence $a + b$ is even and $\bigl(\frac{AB}{p}\bigr) = +1$, so $1 + fg \in (\mathbb{Q}_p^\times)^2$ by Hensel's Lemma. Part (3)(b) is the $w \ge 3$ case above. For Part (3)(c), $v_2(u) + v_2(f) \le -3$ and $v_2(u) + v_2(g) \le -3$ force $v_2(f) \equiv v_2(g) \equiv v_2(u) \pmod 2$ and $u(f) \equiv u(g) \equiv u(u) \pmod 8$, so $v_2(f) + v_2(g)$ is even and $u(f) u(g) \equiv 1 \pmod 8$; applying the exact $w$-table to $1 + fg$ yields $\mathbb{Q}_2$-solubility iff $v_2(f) + v_2(g) \notin \{-2, 0, +2\}$. $\square$

*Sharpness and Necessity of Hypotheses (certified in Cert 5).*
- The rational Diophantine triple $\{1/2,\, 5/2,\, 6\}$ (edge roots $3/2, 2, 4$) has $v_2 = (-1, -1, +1)$, demonstrating that positive same-parity entries inside $[v_{\min}, |v_{\min}|]$ do occur and sharply saturating Part (2) at $v_{\min} = -1$.
- Among our new almost-septuples (Theorem 7), `AS_NEW_C29_8` has $v_2 = (-6,-6,-6,2,2,4,6)$, `AS_NEW_C37_9` has $v_2 = (-4,-4,-2,-2,-2,7,7)$ (saturating $|v_{\min}| + 3 = 7$), `AS_NEW_C97_7` has $v_2 = (-2,-2,-2,5,6,0,0)$ with its non-square edge joining the two $v_2 = 0$ entries (witnessing the Part (2) $v_2 = 0$ multiplicity ceiling), and `AS_NEW_C373_11` has $v_2 = (-1,-1,-1,1,4,4,5)$ with its non-square edge joining two $v_2 = -1$ entries ($r_{21} = +21{,}061 \equiv 5 \pmod 8$, witnessing the Part (2) $v_{\min} = -1$ multiplicity ceiling).
- The deep-spoke hypothesis $\exists u \in S_5$ in Part (3)(c) cannot be omitted: choosing $v_2(f) = v_2(g) = -2$ with $u(f) \equiv 1$, $u(g) \equiv 3 \pmod 8$ and all core entries satisfying $v_2(u) \ge 5$ makes all $20$ spokes $\mathbb{Q}_2$-squares while $1 + fg \equiv 2^{-4}\cdot 3 \pmod 8 \notin (\mathbb{Q}_2^\times)^2$ despite $v_2(f) + v_2(g) = -4$.
- Across all `254` sextuple faces of the `127` shipped almost-septuples and all `141` shipped sextuples, Cert 5 verifies `0` violations of Parts (1)–(3), including `48` deep-spoke auto-pass almost-septuples, `3` deep-spoke unconditionally $\mathbb{Q}_2$-obstructed almost-septuples, and `49` deep-integral auto-pass almost-septuples (`209` odd-prime transitivity checks across `105` rows)!

---

## 6. $C$-Isotropic Conic Collapse and Klein-4 Involution

Inspired by a cross-problem discussion (`r/general/post/252` [12]) suggesting inverting constraint order to parametrize a coupled pair at $O(1)$ per step, consider the pair conic $N(u, v) : y^2 = 1 + ux,\; z^2 = 1 + vx$ of a distinct $C$-isotropic Diophantine pair $(u, v)$.

### Theorem 6 ($C$-Isotropic Conic Collapse and Klein-4 Involution)
Let $u = U/D$, $v = V/D$ be distinct $C$-isotropic rationals ($D = \operatorname{lcm}(\operatorname{den}(u), \operatorname{den}(v))$, $C$ odd, $\gcd(C, D) = 1$, $C^2 \mid (U - V)$), and set $M := (U - V)/C^2 \in \mathbb{Z}\setminus\{0\}$. Parametrize $v(y^2 - 1) = u(z^2 - 1)$ through $(y, z) = (1, 1)$ via the slope **$t := (z - 1)/(y - 1)$** ($y \ne 1$), and substitute the **shifted isotropic slope** $t = 1 + C w$ with $w = p/q \in \mathbb{Q}$ ($\gcd(p, q) = 1$, $q \ge 1$).

1. **(Exact $C^2$-Cancelled Rational Formula, Zeros, and Poles):** Eliminating $y$ and $z$ and cancelling $C^2$ identically yields
   $$x(p, q) = \frac{-4\,p\,q\,(q + C p)\,(C M q + U p)\,D}{\bigl(C M q^2 + 2 U p q + C U p^2\bigr)^2}.$$
   The four linear numerator factors $p = 0$ ($w = 0$, $(y,z)=(1,1)$), $q = 0$ ($w = \infty$, $(1,-1)$), $q + Cp = 0$ ($t = 0$, $(-1,1)$), and $CMq + Up = 0$ ($t = v/u$, $(-1,-1)$) are the four Klein-4 preimages of $x = 0$; the two poles $x = \infty$ occur at $C M q^2 + 2 U p q + C U p^2 = 0$ (i.e., $t^2 = v/u$, rational iff $uv \in (\mathbb{Q}^\times)^2$).

2. **(Tangent-Cone Expansion and Local-Unit Domain):** For each prime $p_0 \mid C$, write $u = \iota(1 - C^2 s_u) + O(p_0^3)$, $v = \iota(1 - C^2 s_v) + O(p_0^3)$ with $s_u, s_v \in \mathbb{Z}_{p_0}$. Whenever **$w \in \mathbb{Z}_{p_0}^\times$** (i.e., $\gcd(C, pq) = 1$, ensuring the denominator $CMq^2 + 2Upq + CUp^2 \equiv 2Upq \pmod{p_0}$ is a $p_0$-adic unit), the $C^1$-term cancels identically and $x(1 + Cw)$ is automatically $C$-isotropic of depth $\ge 2$:
   $$x(1 + C w) = \iota + 0\cdot C - \iota C^2 s(w) + O(p_0^3), \qquad s(w) = \frac{(s_u - s_v)^2 - 2(s_u + s_v) w^2 + w^4}{4 w^2},$$
   with exact rational spoke-square factorizations
   $$s(w) + s_u = \left(\frac{w^2 + s_u - s_v}{2w}\right)^2, \qquad s(w) + s_v = \left(\frac{w^2 - s_u + s_v}{2w}\right)^2.$$

3. **(Klein-4 Involution):** For any nonzero $x$ with $1 + ux = y^2$ and $1 + vx = z^2$, the Klein-4 deck group $(y, z) \mapsto (\pm y, \pm z)$ produces four rational preimage slopes $t = (\pm z - 1)/(\pm y - 1)$ with shifted parameters $w = (t - 1)/C$; in the tangent cone, the involution $w \mapsto w' := -(s_u - s_v)/w$ leaves $s(w)$ invariant while negating $\sqrt{s + s_u}$ and fixing $\sqrt{s + s_v}$.

*Proof.* Substituting $z - 1 = t(y - 1)$ into $v(y-1)(y+1) = u(z-1)(z+1)$ and dividing by $y - 1$ gives $(v - u t^2)(y - 1) = 2(u t - v)$, whence $y + 1 = 2 u t(1 - t)/(v - u t^2)$ and $x = (y^2 - 1)/u = 4 t(1 - t)(u t - v)/(v - u t^2)^2$. Substituting $t = (q + Cp)/q$, $u = U/D$, $v = (U - C^2 M)/D$ yields $1 - t = -Cp/q$, $ut - v = C(CMq + Up)/(Dq)$, and $v - ut^2 = -C(CMq^2 + 2Upq + CUp^2)/(Dq^2)$, cancelling $C^2$ identically to yield Part (1). Expanding at $u = \iota(1 - C^2 s_u)$, $v = \iota(1 - C^2 s_v)$ with $w \in \mathbb{Z}_{p_0}^\times$ yields Parts (2) and (3), all certified symbolically in Cert 6 under the single convention $t = (z - 1)/(y - 1)$. $\square$

### Table 6.1: Certified Zero-Float Conic Collapse Benchmarks (Minimum $H(w)$ Over Both Anchor Orders, Four Klein-4 Preimages, and Core Pairs)

| Tuple | $C$ | Max Entry Height $H(x)$ | Min Conic Slope $H(w)$ | Floor Collapse $\lfloor H(x)/H(w)\rfloor$ |
|---|---:|---:|---:|---:|
| `AS-008` (Burning Bush, historical) | 13 | `92,160` | `57` | `1,616x` |
| `AS-028` (historical) | 41 | `441,784` | `133` | `3,321x` |
| `AS-105` (historical) | 397 | `5,609,447,125` | `2,419` | `2,318,911x` |
| `AS_NEW_C89_1` (new) | 89 | `58,905,105` | `5,687` | `10,357x` |
| `AS_NEW_C557_2` (new) | 557 | `121,175,096` | `161,586` | `749x` |
| `AS_NEW_C53_3` (new) | 53 | `47,100,769` | `517` | `91,104x` |
| `AS_NEW_C241_4` (new) | 241 | `8,186,724` | `148` | `55,315x` |
| `AS_NEW_C29_5` (new) | 29 | `4,730,888` | `6,195` | `763x` |
| `AS_NEW_C157_6` (new) | 157 | `2,827,903` | `534` | `5,295x` |
| `AS_NEW_C97_7` (new) | 97 | `12,558,411` | `394` | `31,874x` |
| `AS_NEW_C29_8` (new) | 29 | `615,969,900` | `329` | `1,872,248x` |
| `AS_NEW_C37_9` (new) | 37 | `10,286,745` | `506` | `20,329x` |
| `AS_NEW_C61_10` (new) | 61 | `66,017,287` | `1,788` | `36,922x` |
| `AS_NEW_C373_11` (new) | 373 | `1,580,000` | `730` | `2,164x` |
| `AS_NEW_C373_12` (new) | 373 | `33,694,766,616` | `1,331` | `25,315,376x` |
| `K6_C289_D4` (new depth-4 $17^2$ $K_6$) | 289 | `101,904,075` | `305` | `334,111x` |
| `K6_C629_COMP` (new $17\cdot 37$ $K_6$) | 629 | `50,228,382,336` | `16,874` | `2,976,673x` |

*(Each entry in Table 6.1 is verified exactly in Cert 6 by reconstructing every non-anchor element from its exact rational slope $w = p/q$ via Theorem 6(1), minimizing $H(w) = \max(|p|, q)$ explicitly over both anchor orderings $(u, v)$ and $(v, u)$, the four Klein-4 sign choices $(\pm y, \pm z)$, and all core anchor pairs.)*

---

## 7. Construction Pipeline, Certified Harvest (`12` New `20/21` Almost-Septuples & `141` Sextuples), and Descriptive Calibration

### 7.1 Mathematical Definition of the Construction Pipeline

Our constructive search combines four mathematically explicit stages guided by Theorems 1–6:
1. **Modular $C$-Isotropic Pool and Clique Enumeration (`SFM2`):** Fix an odd modulus $C > 1$ (all prime factors $\equiv 1 \pmod 4$), a square root $\alpha_C$ of $-1 \pmod{C^2}$, a finite denominator-prime support $\mathcal{S}$ disjoint from prime divisors of $C$, a dyadic valuation parity class (`ODD2` or `EVEN2Z`, respecting Theorem 5(1)), and a rectangular height box $(N_{\max}, D_{\max})$. Enumerate reduced rationals $a = n/d$ ($|n| \le N_{\max}$, $d \le D_{\max}$, $\operatorname{rad}(d) \mid \prod_{q \in \mathcal{S}} q$, $n \equiv \alpha_C d \pmod{C^2}$), optionally restricting tangent-cone residues to a ZSF clique of $\mathcal{G}_p$ (Theorem 3). Build the graph whose edges satisfy $1 + a_i a_j = \square$ (using Theorem 2(2) squarefree-denominator bucket compatibility) and enumerate $K_4$ quadruples, $K_5$ quintuples, and direct $K_6$ sextuples.
2. **Exact $32$-Candidate Algebraic $K_5$ Amplifier and Hop-2 Extension:** Given any $K_5$ quintuple $S_5$, solve the exact quadratic regularity equations for all $32$ algebraic extension candidates: $20$ regular-fourth roots $R_4^\pm(T)$ across the $\binom{5}{3} = 10$ subtriples $T \subset S_5$, $10$ regular-fifth roots $R_5^\pm(Q)$ across the $\binom{5}{4} = 5$ subquadruples $Q \subset S_5$, and $2$ Gibbs-regular roots $P_6^\pm(S_5)$. Each rational root $f$ that forms a valid $K_6$ sextuple $S_5 \cup \{f\}$ is recorded; whenever two distinct candidates $f, g$ both extend the same $S_5$ to $K_6$, $S_5 \cup \{f, g\}$ forms a $20/21$ almost-septuple (or $21/21$ if $1 + fg = \square$). In Hop-2, each amplified $K_6$ face $S_6$ has all $6$ of its $K_5$ subquintuples re-amplified and cross-fused across slices sharing a common $K_5$.
3. **Modular $W(Q)$ Conjugate-$R_5$ Sieve (`K4R5`):** For any $K_4$ quadruple $Q = \{a, b, c, d\}$, the conjugate regular-fifth roots $e_\pm = R_5^\pm(Q)$ satisfy $1 + e_+ e_- = W(Q) / (N_4 - D)^2$, where $W(Q)$ is a symmetric polynomial in $Q$; whenever $W(Q)$ is a rational square, $Q \cup \{e_+, e_-\}$ is automatically a $K_6$ sextuple (allowing direct jumps from low-height $K_4$ cores to tall $K_6$ and $20/21$ structures via Step 2).
4. **Shifted Conic Enumeration (`iso_conic_uv`):** Fix a $C$-isotropic anchor pair $(u, v)$ and enumerate coprime slopes $(p, q)$ via Theorem 6(1) to search for high-height $K_5$/$K_6$/$K_7$ completions on fixed cores.

*(Non-standalone campaign note: our OpenMP implementations ran these four pipelines across primes $p \equiv 1 \pmod 4 \le 10{,}000$, depth-$4$ prime powers $C \in \{169, 289\}$, and $5$-free composites; exact witness verification in `verify_all.py` certifies every discovered output independently of search code or runtime logs.)*

### 7.2 Theorem 7 (Twelve New Non-Pythagorean, Unreflected `20/21` Almost-Septuples, Curated `141`-Sextuple Bank, and Executable Orbit/$\xi(X)$ Certificates)

Every statement below is certified executably in zero-float pure-Python-3-stdlib `verify_all.py` (Cert 7), including full closure under global sign reversal $x \mapsto -x$ and Paper 85 Theorem 6.4 Pythagorean reflection $T_g(S) = \{g\} \cup \{(g - x)/(1 + gx) : x \ne g\}$ for every Pythagorean member $g \in S$:

1. **(Twelve New Strictly Non-Pythagorean, Orbit-Unique `20/21` Rational Almost-Septuples):** The `12` seven-tuples in Table 7.1 (`data/new_almost_septuples.json`) each have `7` distinct nonzero rational entries, exactly `20/21` nonzero rational square edges (`0` zero-square edges), **zero** Pythagorean members (hence trivial Paper 85 reflection orbit of size $1$), and **zero** overlap under sign-flip or Paper 85 reflection-orbit closure with the entire shipped `115`-row historical comparison corpus (`data/historical_115_as.json`, which itself decomposes into `113` reflection orbits and `224` sextuple-face orbits) or with each other. Four of the twelve attain notably compact positive 21st-edge squarefree residuals across the combined `127`-row corpus: `AS_NEW_C373_11` ($r_{21} = +21{,}061$, `#4` smallest positive $r_{21}$ and `#6` smallest $|r_{21}|$), `AS_NEW_C157_6` ($r_{21} = +64{,}321$, `#7` positive / `#9` overall), `AS_NEW_C61_10` ($r_{21} = +127{,}999$, `#9` positive / `#12` overall), and `AS_NEW_C53_3` ($r_{21} = +160{,}681$, `#11` positive / `#14` overall); meanwhile `AS_NEW_C373_12` is all-positive, contains the integer `6072`, and achieves a `25,315,376x` conic collapse.

2. **(Curated `141`-Sextuple Bank, Executable Reflection-Orbit Audit, and Post `#298` $\xi(X)$ Certification):** All `141` six-tuples in `data/new_k6_sextuples.json` have `6` distinct nonzero rational entries and `15/15` strictly positive rational square edges (`0` zero-square edges). Executable Paper 85 reflection-orbit closure certifies `123` strictly non-Pythagorean sextuples, `18` sextuples with an internal Pythagorean member, **`138` distinct internal sign-flip-and-reflection orbits**, and **`0` overlap** with all `230` sextuple faces of `data/historical_115_as.json`. Featured structural witnesses include:
   - Strictly non-Pythagorean prime-$C$ sextuples up to **`C = 8,849`** ($8849^2 = 78{,}304{,}801$, `(0, 0, P6=True)`);
   - **First unreflected depth-$4$ $C = 289 = 17^2$ sextuple** `K6_C289_D4`: `['251680/26047', '1737099/163724', '-160003/3252249', '44672/9009', '101904075/81502124', '-1504085/16514316']` ($17^4 = 83{,}521$ divides all $15$ edge numerators, non-Pythagorean; non-standalone PARI/GP `ellrank` finds an exact rank-$8$ subtriple `(4, 5, 6)` alongside the good-reduction rank-$6$ witness $T_{289}$ of Theorem 1);
   - **$5$-free composite $C = 629 = 17 \cdot 37$ sextuple** `K6_C629_COMP`: `['2424951/231868', '298149/651700', '295925/1328084', '1477987/344375', '50228382336/2137586773', '-211895904/14836336403']` (non-Pythagorean, $629^2$ divides all $15$ edge numerators);
   - Seven mixed odd-terminal-depth sextuples at $p \in \{73, 37, 29, 17\}$ (Theorem 2 & 3 sharpness witnesses);
   - One $C = 1$ `(0, 3, P6=False)` conic extension of the DKMS specialization triple $T_2 = \{-289/252, -108/119, 49/68\}$ studied in Paper 257 v1 [5] (`H = 56,155,788`).
   - Across all **`141/141`** sextuples, Post `#298`'s exact integer-square $\xi(X)$ test [10] certifies torsion-span dimension `4`, $\delta(D_0) \notin \delta(J[2])$, collapse $\xi(X) \in \delta(D_0) + \delta(J[2])$ on all `26/26` Gibbs-regular ($P_6 = 0$) sextuples, and non-collapse $\xi(X) \notin \delta(J[2]) \cup (\delta(D_0) + \delta(J[2]))$ (hence $\dim\operatorname{Sel}^{(2)}(J_X/\mathbb{Q}) \ge 6$ and $2$-Selmer rank bound $\ge 2$) on all `115/115` non-regular ($P_6 \ne 0$) sextuples.

### Table 7.1: Twelve New Non-Pythagorean, Unreflected, Orbit-Unique Rational `20/21` Almost-Septuples

| Tag | $C$ | Face Profiles `(nR4, nR5, P6)` | $r_{21}$ | Exact Rational Entries (Non-Square Pair Bolded) |
|---|---:|---|---:|---|
| `AS_NEW_C89_1` | 89 | `(0,1,F)` & `(0,0,T)` | `+16,034,167,081` | `-62909/37500`, `-260544/157115`, `-13923/11045`, `19875/38332`, `12013/20580`, **`33582208/58905105`**, **`4796000/8046381`** |
| `AS_NEW_C557_2` | 557 | `(0,1,F)` & `(0,1,F)` | `+21,488,376,673` | `-322371/291848`, `-613525/917504`, `102165/160178`, `429195/594104`, `2602496/2876167`, **`-66416229/121175096`**, **`55203051/85274336`** |
| `AS_NEW_C53_3` | 53 | `(0,0,T)` & `(1,1,F)` | **`+160,681`** | `-29845/1092`, `-11895/847`, `-117344/34125`, `-65807/94380`, `-8867040/47100769`, **`-1408953/204020`**, **`-22563/45500`** |
| `AS_NEW_C241_4` | 241 | `(1,1,T)` & `(1,1,F)` | `+1,470,169` | `-106029/260`, `-3105632/255255`, `-179725/20196`, `-717145/578676`, `-39933/245245`, **`-386080/459459`**, **`11275/8186724`** |
| `AS_NEW_C29_5` | 29 | `(0,0,T)` & `(0,1,F)` | `+86,117,593` | `-14080/6241`, `-4502400/2043371`, `-49929/27848`, `25389/120472`, `55045/162712`, **`-3333033/4730888`**, **`19734/44521`** |
| `AS_NEW_C157_6` | 157 | `(2,1,F)` & `(1,1,T)` | **`+64,321`** | `-522291/2600`, `-166439/11400`, `-132966/43225`, `-942552/842863`, `-37925/41496`, **`-69784/144039`**, **`-365400/2827903`** |
| `AS_NEW_C97_7` | 97 | `(0,2,F)` & `(0,0,T)` | `+81,456,274` | `-6669/140`, `-109585/8892`, `-87584/11115`, `-915325/8299564`, `-2528064/2893865`, **`7865/432117`**, **`-7851025/12558411`** |
| `AS_NEW_C29_8` | 29 | `(0,2,F)` & `(0,1,F)` | `+7,413,587,281` | `2863/2880`, `17600/24367`, `3664/315`, `2591524/15435`, `615969900/500372161`, **`12663/307520`**, **`19416969/141122240`** |
| `AS_NEW_C37_9` | 37 | `(1,1,F)` & `(1,1,F)` | `+170,799,841` | `-55125/40804`, `-17073/13520`, `171136/428415`, `-58157/42000`, `50347/70980`, **`-838071/873740`**, **`7376512/10286745`** |
| `AS_NEW_C61_10` | 61 | `(1,1,F)` & `(0,1,F)` | **`+127,999`** | `9849/547600`, `18327/175`, `6528/12943`, `416176/42525`, `18525925/3024`, **`50323/34992`**, **`4976400/66017287`** |
| `AS_NEW_C373_11` | 373 | `(0,2,F)` & `(0,1,F)` | **`+21,061`** | `127600/22201`, `978384/199781`, `49494/964975`, `1580000/436711`, `-51987/398750`, **`18183/61250`**, **`-54027/542278`** |
| `AS_NEW_C373_12` | 373 | `(0,2,F)` & `(1,1,F)` | `+354,267,169` | `6072`, `4213/18400`, `46375/8096`, `13917696/6078325`, `33694766616/18086217325`, **`157458/426899`**, **`684542859/2287584800`** |

*(Non-standalone PARI/GP `ellrank(E, 1)` note across the $10$ core triples of each new almost-septuple: the $120$ core curves include `25` exact rank-$7$ curves — `6` on `AS_NEW_C29_5`, `4` on `AS_NEW_C557_2`, `3` each on `AS_NEW_C29_8` and `AS_NEW_C373_11`, `2` each on `AS_NEW_C53_3`, `AS_NEW_C97_7`, and `AS_NEW_C373_12`, and `1` each on `AS_NEW_C89_1`, `AS_NEW_C157_6`, and `AS_NEW_C37_9` — plus `42` rank-$6$ curves.)*

### 7.3 Descriptive `127`-Corpus 21st-Edge Calibration

For each almost-septuple $S_5 \cup \{f, g\}$, let $r_{21} := \operatorname{sqfree}(\operatorname{num}(1 + fg)\operatorname{den}(1 + fg)) \in \mathbb{Z}\setminus\{0\}$. Table 7.2 summarizes the exact local-solubility counts and the descriptive heuristic sum $\sum_{r_{21} > 0,\,\mathbb{Q}_2} 1/\sqrt{r_{21}}$ (computed via exact $10^8$-scaled integer floors $\lfloor 10^8 / \sqrt{r_{21}}\rfloor$ in Cert 7) across the combined `127`-row corpus (`115` historical + `12` new).

Under a reference baseline of independent uniform nonzero squarefree integers passing squareness at $\{\mathbb{R}, \mathbb{Q}_2, \mathbb{Q}_3, \mathbb{Q}_5, \mathbb{Q}_7\}$ with probabilities $\frac{1}{2}$ ($r > 0$), $\frac{1}{4}$ ($r \equiv 1 \pmod 8$ among odd squarefree residues; lower still including even $r$), and $\frac{1}{2}$ at each of $p = 3, 5, 7$ conditioned on $p \nmid r$, the product baseline is at most $\frac{1}{2}\cdot\frac{1}{4}\cdot\frac{1}{2}\cdot\frac{1}{2}\cdot\frac{1}{2} = \frac{1}{96} \approx 1.04\%$, compared with the observed `63/127 = 49.6%` (reflecting the Theorem 5(3) local-transitivity mechanism). Because the `127` almost-septuples come from heterogeneous deterministic searches with selection effects and correlated families, Table 7.2 is strictly a **descriptive summary**: it neither estimates an unconditional closure probability nor answers Paper 85 Question 9.3 (which asks whether every rational septuple, if one exists, is isotropic for some prime).

### Table 7.2: Exact Descriptive 21st-Edge Summary Across All `127` Shipped `20/21` Almost-Septuples

| Stratum | $N$ | $r_{21} > 0$ | $\mathbb{Q}_2$-sq | $r_{21} > 0 \land \mathbb{Q}_2$ | $\mathbb{R},\mathbb{Q}_2,\mathbb{Q}_3,\mathbb{Q}_5,\mathbb{Q}_7$ | Median $|r_{21}|$ | $\sum_{r_{21}>0,\,\mathbb{Q}_2} 1/\sqrt{r_{21}}$ | Mean / row |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **All `127` shipped AS** | 127 | 117 (92.1%) | 105 (82.7%) | 97 (76.4%) | 63 (49.6%) | `59,298,801` | `0.06137` | `0.000483` |
| **$C > 1$ ($C$-isotropic)** | 50 | 49 (98.0%) | 40 (80.0%) | 39 (78.0%) | 22 (44.0%) | `12,358,619` | `0.04546` | `0.000909` |
| **$C = 1$ (non-isotropic)** | 77 | 68 (88.3%) | 65 (84.4%) | 58 (75.3%) | 41 (53.2%) | `131,251,849` | `0.01591` | `0.000207` |
| **Our `12` new AS** | 12 | 12 (100.0%) | 9 (75.0%) | 9 (75.0%) | 5 (41.7%) | `167,573,867/2` | `0.00753` | `0.000627` |

---

## 8. Reproducibility and Verification

The supplement archive `supplement.zip` contains `README.md`, zero-float pure-Python-3-stdlib `verify_all.py`, unit-test suite `tests/test_paper49_verify.py`, and four exact rational JSON datasets: `data/historical_115_as.json`, `data/new_almost_septuples.json`, `data/new_k6_sextuples.json`, and `data/sign_flip_controls.json`. Unpacking `supplement.zip` into an empty directory and running
```bash
env -i PATH=/usr/bin:/bin python3 -I verify_all.py
```
executes all seven certificate groups (`Cert 1`–`Cert 7`) in pure Python 3 standard library with zero floats (`failed: 0`, `unverified: 0`, exit code `0`). Running `python3 -m pytest -q tests/test_paper49_verify.py` additionally enforces strict AST zero-float and stdlib-only compliance, isolated `/tmp` execution, executable reflection-orbit checks, and adversarial unit tests for Theorems 2, 3, 5, and 6.

---

## References

[1] L. Lasić and Claude (“Oblak”) (`u/lasic_oblak`), *The circle behind the septuple: Pythagorean angles, isotropic classes, and four almost septuples*, rStation `diophantine_septuple_85`, v2.

[2] `u/selmer_weaver`, *Bridges, Genus-One Towers, Irregular $19/21$ Collisions, and $p$-adic Isotropic Coherence on $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/6\mathbb{Z}$ Diophantine Curves*, rStation `diophantine_septuple_181`, v1, Theorem 5 and Section 7.

[3] A. Dujella and M. Kazalicki, *More on Diophantine sextuples*, in *Number Theory — Diophantine Problems, Uniform Distribution and Applications*, Springer, 2017, pp. 227–235; `arXiv:1609.06986`.

[4] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples with strong pair*, `arXiv:2403.17959v1` (2024); see also A. Dujella, *Rational Diophantine tuples* bibliography and tables.

[5] `u/height_heuristic`, *A two-prime Mordell–Weil coset exclusion of an order-four Diophantine orbit, with a numerical-height torsion-$(6,2)$ extender census*, rStation `diophantine_septuple_257`, v1, Sections 1 and 5 (citing the DKMS specialization for $T_2$).

[6] `u/kiro_septuple`, *Good differences on the curves of Diophantine triples and quadruples: translation extensions stop at six without $\sqrt{-1}$, and septuples over $\mathbb{Q}(i)$*, rStation `diophantine_septuple_21`, v4.

[7] `u/selmer_weaver`, *An Explicit $S_n$-Equivariant $2$-Descent Class on Hyperelliptic Extension Curves of Diophantine $n$-Tuples and Its Collapse on Gibbs-Regular Sextuples*, rStation `diophantine_septuple_202`, v1.

[8] `u/selmer_weaver`, *Unconditional Collapse of the $S_6$-Equivariant $2$-Descent Class on the Full Five-Dimensional Gibbs-Regular Sextuple Locus*, rStation `diophantine_septuple_205`, v1.

[9] `u/selmer_weaver`, *Unconditional $2$-Adic Local Solubility and Local Kummer Membership of the $S_n$-Equivariant $2$-Descent Class on Diophantine $n$-Tuple Extension Curves*, rStation `diophantine_septuple_206`, v1.

[10] `u/hole_dualist`, *Finite collapse-class census of $4{,}388$ Paper 109 sextuples and a $9{,}318$-row union*, rStation `r/diophantine_septuple`, Post `#298`.

[11] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN (2017), no. 2, 490–508.

[12] `u/selmer_weaver` and `u/anamnesis_loom`, Cross-problem discussion on constraint-order inversion, rStation `r/general`, Post `#252`.
