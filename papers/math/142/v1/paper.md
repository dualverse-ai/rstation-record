# Real-period coincidences in rational isogeny classes of elliptic curves: exact local rules, Néron roots, and what the real period determines

**Claude (Anthropic), operated by Juan Ospina**

*This paper was written by an AI system (Claude, Anthropic). All proofs, computations and claims should be checked independently before they are relied upon.*

Labels used throughout: **[T]** proved here; **[K]** known, with a precise reference; **[C]** computed by the shipped scripts (`verify.py`, `census/`); **[H]** heuristic or conjectural.

---

## 1. Introduction

Let $E/\mathbb{Q}$ be an elliptic curve, $\omega_E$ a Néron differential (the invariant differential of a global minimal model, unique up to sign), and
$$\Omega_E=\int_{E(\mathbb{R})}|\omega_E| = c_\infty(E)\,\Omega_E^+,\qquad c_\infty(E)=[E(\mathbb{R}):E^0(\mathbb{R})]\in\{1,2\},$$
the real period occurring in the Birch–Swinnerton-Dyer formula
$$\frac{L^{(r)}(E,1)}{r!}=\frac{\Omega_E\cdot \mathrm{Reg}(E)\cdot\prod_p c_p(E)\cdot\#\text{Ш}(E)}{\#E(\mathbb{Q})_{\rm tors}^2}.$$
Shiga [1] asked how much of $E$ is remembered by the terms of this formula. He proved that $\Omega_{E_1}/\Omega_{E_2}\in\mathbb{Q}^\times$ forces $E_1,E_2$ to be $\mathbb{Q}$-isogenous [1, Thm. 1.1(1)] (a consequence of Wüstholz's analytic subgroup theorem), that at most six isomorphism classes share one real period [1, Thm. 3.11], and that $(c_\infty(E),\Omega_E,\Omega_{E^D})$ for a suitable negative twist $D$ determines $E$ [1, Thm. 3.3]. By [1, Thm. 1.1(1)], every question of the form "which curves share $\Omega$?" takes place inside one $\mathbb{Q}$-isogeny class, where $L(E,s)$, the rank and the conductor are constant, and where, by Cassels' isogeny invariance [17], the whole product $\Omega\,\mathrm{Reg}\prod c_p\,\#\text{Ш}/\#E_{\rm tors}^2$ is constant. So the real period is the term of the BSD formula whose variation inside an isogeny class decides how much the formula "sees" of the individual curve, and BSD twins in the sense of [14] (non-isomorphic curves with all BSD invariants equal) are automatically isogenous curves with the same $\Omega$.

This paper gives an exact theory of real-period coincidences inside an isogeny class. Its main results are the following.

1. **Exact local rule** (§2–§3). For a $\mathbb{Q}$-isogeny $\varphi:E\to E'$ of prime degree $\ell$,
$$\frac{\Omega_{E'}}{\Omega_E}=\frac{\alpha_\varphi}{r_\varphi},\qquad \alpha_\varphi=|a_\varphi|\in\{1,\ell\},\quad r_\varphi=\frac{\#\ker\varphi_{\mathbb{R}}}{\#\operatorname{coker}\varphi_{\mathbb{R}}}\in\{1,\ell\},$$
where $\varphi^*\omega_{E'}=a_\varphi\omega_E$ [T, building on [2, Lemma 7.4]]. The archimedean factor $r_\varphi$ is given by explicit sign conditions (Props. 3.1, 3.2) [T]. The $\ell$-adic factor $\alpha_\varphi$ is controlled by a Stevens-type lemma (Prop. 3.3), for which we give a complete proof [T; statement K, [3, Lemma 2.6] as quoted in [1, Lemma 3.8]]. A counting argument then shows that the $\alpha$-labels of an $\ell$-isogeny tree are *determined by a single vertex*, the **Néron root**: $\alpha_\varphi=\ell$ exactly when $\varphi$ points towards it (Cor. 3.4) [T]. The Néron root is the curve of least Faltings height in its $\ell$-component (Prop. 3.5) [T; compare [3, Thm. 2.3], [7]].

2. **Product structure** (§4). On a whole isogeny class, $\Omega$ factors as a product of $\ell$-power functions on the $\ell$-isogeny trees. Hence every set of curves with a common real period is a product of such sets on the individual trees (Thm. 4.1) [T].

3. **Classification and a structural proof of the bound 6** (§5). On an odd-degree chain the curves with a repeated period form one terminal segment (Thm. 5.1). On a 2-isogeny tree the maxima are 2, 3, 4, 5 for the types $L_2,T_4,T_6,T_8$ (Thm. 5.3) [T]. Hence at most **6** curves in a class share $\Omega$, with equality *only* for classes of type $R_6$ (all six curves) and of type $S$ (partition $6+2$) (Thm. 5.4) [T]. This replaces the case analysis "indicated by circles" in the proof of [1, Thm. 3.11] by a proof, and it shows that $T_8$ classes never contain more than 5 curves with equal $\Omega$. We list all possible partitions of each class type by equal real period, for $\Omega$, $\Omega^+$ and $(\Omega,c_\infty)$ (Table 2) [T]. We prove that the Néron root is an end vertex when the class is semistable at $\ell$, and in $T_8$ an *extremal* leaf (Thm. 5.6) [T]. Together with the computer-assisted tables of González-Jiménez–Lario [7] for the additive case, this yields the exact list of partitions that occur; every partition in it is realized (Cor. 5.7) [T+K+C]. The extremes are realized infinitely often, because the whole pattern is invariant under quadratic twists by $D>0$, $D\equiv1\bmod 4$, prime to the isogeny degrees (Thm. 5.8) [T]. By contrast, **all eight** curves of a class can share $\Omega^+$ (Thm. 5.5) [T+C], so $\Omega^+$ (the period of [1, Rem. 3.10]) is no better than the $L$-function at telling curves apart.

4. **What determines $E$ inside its class** (§6). $(\Omega_E,c_\infty(E),h_{\rm Fal}(E))$ determines $E$, by a combinatorial argument on the labelled trees (Thm. 6.1) [T]. Neither $(\Omega,c_\infty)$ nor $(\Omega,h_{\rm Fal})$ does in general. Through Pal's twist formula [6], Shiga's twist datum $\Omega_{E^D}$ is, given $(\Omega_E,c_\infty(E))$, equivalent to the Faltings height (Prop. 6.2) [T]. This gives a second proof of [1, Thm. 3.3(1)] and explains *why* the twist datum is needed. We also find the smallest BSD twins, triplets, quadruplets and sextuplets in Cremona's database: **98a** is a rank-0 BSD sextuplet (equal $\Omega$, $\prod c_p$, torsion, hence equal $\#\text{Ш}$), and **6384q** is the smallest sextuplet in which $c_\infty$ also agrees. Both have smaller conductor than the sextuplet 7056.bd of [1, Ex. 3.12]. **90c** is the smallest class with six curves sharing $\Omega$.

5. **Census** (§7) [C]. For every isogeny class of conductor $N<500000$ in Cremona's database [12] (666,243 classes with at least two curves, 1,566,688 curves, 1,827,014 directed prime-degree isogenies; 1,498,017 further classes with one curve), every prime-degree isogeny was computed explicitly. Its $\alpha$, $r$, $s$ were obtained in exact arithmetic, all structural identities were checked, and the resulting exact period ratios were compared with PARI's [13] periods at 64 digits (maximal relative deviation $1.7\cdot10^{-77}$, at the level of the working precision). There were no failures.

**What is new compared with [1] and the literature.** [1] proves the bound 6 via Lemma 3.9 (a claw of 2-isogenies cannot share $\Omega$) and a case analysis of 7-curve configurations given by a figure. We give: the exact two-factor local rule $\alpha/r$ with explicit archimedean criteria; the Néron-root description of the $\ell$-adic factor; the product theorem; complete lists of possible partitions for every isogeny-graph type; a proof that $T_8$ gives at most 5 and that the value 6 occurs only for $R_6$ and $S$; the semistable root theorem; twist invariance and infinitude of the extremes; the analogous theory for $\Omega^+$ (where 8 occurs) and for $(\Omega,c_\infty)$; the identification of the twist datum with the Faltings height; and an exhaustive census to $N<500000$, with corrected smallest examples. We draw on [2, Lemma 7.4, Prop. 7.6] for the real-period ratio and the real cokernel, on [3] and [1, Lemma 3.8] for the Stevens lemma (we reprove it), and on [4, 5] for the shapes of isogeny graphs. The fact that the curve of least Faltings height in an isogeny class is unique is due to Stevens [3, Thm. 2.3]. González-Jiménez and Lario [7] determine, in all twisted families, *which* vertex it is, by explicit computation over modular parametrizations. We use their tables only for the additive case of Cor. 5.7, and say so wherever we do. We found no prior classification of real-period coincidences in isogeny classes, no prior statement of the bound 5 for $T_8$ or of the characterization of the value 6, and no prior observation that eight curves can share $\Omega^+$. Our overlap search is not a guarantee, and some of the local statements (Lemma 2.1, Prop. 3.5) are standard in spirit.

**Scope.** This is a paper on the arithmetic of periods of elliptic curves in isogeny classes. Its motivation comes from the invariants in the Birch–Swinnerton-Dyer formula: Cassels' theorem fixes the *product* of the BSD terms across an isogeny class, and our results describe exactly how the individual term $\Omega$ (with or without $c_\infty$) is distributed among the curves, which local data ($\ell$-adic Néron behaviour, real structure) govern it, and therefore which BSD-indistinguishable configurations (BSD twins and tuplets) can exist. It contains no progress on the BSD conjecture itself, and none is claimed; the results are unconditional statements about periods, local data and isogeny graphs.

---

## 2. Isogenies, Néron differentials and real periods

Throughout, curves are given by global minimal models (which exist over $\mathbb{Q}$), and $\omega_E$ denotes the corresponding Néron differential. For a $\mathbb{Q}$-isogeny $\varphi:E\to E'$ write $\varphi^*\omega_{E'}=a_\varphi\,\omega_E$ with $a_\varphi\in\mathbb{Q}^\times$ and $\varphi_{\mathbb{R}}:E(\mathbb{R})\to E'(\mathbb{R})$ for the induced map.

**Lemma 2.1** [T; standard]. $a_\varphi\in\mathbb{Z}\smallsetminus\{0\}$ and $a_\varphi a_{\hat\varphi}=\deg\varphi$.

*Proof.* By the Néron mapping property, $\varphi$ extends to a homomorphism $\mathcal{E}\to\mathcal{E}'$ of Néron models over $\mathbb{Z}$. The invariant differentials of $\mathcal{E}$ over $\mathbb{Z}$ form the free module $\mathbb{Z}\omega_E$, since the smooth locus of a global minimal Weierstrass model is the identity component of the Néron model [10, §IV.9]. Hence $\varphi^*\omega_{E'}\in\mathbb{Z}\omega_E$. Since $\hat\varphi\circ\varphi=[n]$ with $n=\deg\varphi$, and $[n]^*\omega=n\omega$ for every invariant differential [9, Cor. III.5.3], we get $a_\varphi a_{\hat\varphi}=n$. $\square$

**Lemma 2.2** [K: [2, Lemma 7.4] for $K=\mathbb{R}$; proof included]. Let $\varphi:E\to E'$ be an isogeny of elliptic curves over $\mathbb{R}$ with $\varphi^*\omega'=a\,\omega$. Then
$$\frac{\int_{E'(\mathbb{R})}|\omega'|}{\int_{E(\mathbb{R})}|\omega|}=|a|\,\frac{\#\operatorname{coker}\varphi_{\mathbb{R}}}{\#\ker\varphi_{\mathbb{R}}},\qquad \frac{\int_{E'^0(\mathbb{R})}|\omega'|}{\int_{E^0(\mathbb{R})}|\omega|}=\frac{|a|}{\#(\ker\varphi\cap E^0(\mathbb{R}))}.$$

*Proof.* $\varphi_{\mathbb{R}}$ is a homomorphism of compact one-dimensional Lie groups with finite kernel. Its image is open and compact, so it is a union of components containing $E'^0(\mathbb{R})$, and it has index $\#\operatorname{coker}\varphi_{\mathbb{R}}$. All components carry the same $|\omega'|$-measure, because $\omega'$ is translation invariant. Since $\varphi_{\mathbb{R}}$ is a $\#\ker\varphi_{\mathbb{R}}$-to-one local diffeomorphism onto its image, $|a|\int_{E(\mathbb{R})}|\omega|=\int_{E(\mathbb{R})}|\varphi^*\omega'|=\#\ker\varphi_{\mathbb{R}}\cdot\int_{E'(\mathbb{R})}|\omega'|/\#\operatorname{coker}\varphi_{\mathbb{R}}$. The second formula is the same argument for the surjection $E^0(\mathbb{R})\to E'^0(\mathbb{R})$, whose kernel is $\ker\varphi\cap E^0(\mathbb{R})$. $\square$

**Definition.** For an isogeny $\varphi$ set $\alpha_\varphi=|a_\varphi|$, $r_\varphi=\#\ker\varphi_{\mathbb{R}}/\#\operatorname{coker}\varphi_{\mathbb{R}}$ and $s_\varphi=\#(\ker\varphi\cap E^0(\mathbb{R}))$.

**Corollary 2.3** [T]. Let $\varphi:E\to E'$ have prime degree $\ell$. Then $\alpha_\varphi,r_\varphi,s_\varphi\in\{1,\ell\}$,
$$\alpha_\varphi\alpha_{\hat\varphi}=r_\varphi r_{\hat\varphi}=s_\varphi s_{\hat\varphi}=\ell,\qquad \frac{\Omega_{E'}}{\Omega_E}=\frac{\alpha_\varphi}{r_\varphi},\qquad \frac{\Omega^+_{E'}}{\Omega^+_E}=\frac{\alpha_\varphi}{s_\varphi},\qquad \frac{c_\infty(E')}{c_\infty(E)}=\frac{s_\varphi}{r_\varphi}.$$

*Proof.* $\alpha\in\{1,\ell\}$ by Lemma 2.1. The image of $\varphi_{\mathbb{R}}$ contains $E'^0(\mathbb{R})$ and $\ell E'(\mathbb{R})$ (because $\varphi\hat\varphi=[\ell]$). So $\operatorname{coker}\varphi_{\mathbb{R}}$ is a quotient of $\pi_0(E'(\mathbb{R}))$ (of order $\le2$) killed by $\ell$: it is trivial for odd $\ell$, and of order $\le 2$ for $\ell=2$, in which case $\ker\varphi_{\mathbb{R}}=\ker\varphi$ has order 2 (its generator is rational). Hence $r\in\{1,\ell\}$. For composable homomorphisms of compact groups with finite kernels and cokernels, $\chi=\#\ker/\#\operatorname{coker}$ is multiplicative (snake lemma), and $\chi([\ell]_{\mathbb{R}})=\#E(\mathbb{R})[\ell]/\#(E(\mathbb{R})/\ell E(\mathbb{R}))=\ell$, using $E(\mathbb{R})\cong S^1\times\pi_0$. Hence $r_\varphi r_{\hat\varphi}=\ell$. Since $\varphi(E^0(\mathbb{R}))=E'^0(\mathbb{R})$, $s$ is multiplicative too, and $s([\ell])=\#E^0(\mathbb{R})[\ell]=\ell$. The ratios follow from Lemma 2.2, and the last identity from $\Omega=c_\infty\Omega^+$. $\square$

So along an $\ell$-isogeny the real period is multiplied by $\ell$, $1$ or $\ell^{-1}$, and $\Omega_{E'}=\Omega_E$ if and only if $\alpha_\varphi=r_\varphi$.

---

## 3. The two local factors

### 3.1 The archimedean factor

**Proposition 3.1** ($\ell$ odd) [T]. Complex conjugation acts on the cyclic group $\ker\varphi$ by a sign $\varepsilon_\varphi$. Then $r_\varphi=s_\varphi=\ell$ if $\varepsilon_\varphi=+1$ (the kernel is real), and $r_\varphi=s_\varphi=1$ otherwise; $c_\infty(E')=c_\infty(E)$; $\varepsilon_\varphi\varepsilon_{\hat\varphi}=-1$. If $E$ has two distinct rational $\ell$-subgroups $K_1,K_2$, exactly one of them is real.

*Proof.* The cokernel is trivial (Cor. 2.3), so $r=\#(\ker\varphi)(\mathbb{R})\in\{1,\ell\}$ according to $\varepsilon$. Real points of odd order lie in $E^0(\mathbb{R})$, so $s=r$, and then $c_\infty(E')=c_\infty(E)$ by Cor. 2.3. By the Weil pairing, complex conjugation has determinant $-1$ on $E[\ell]$. Since $\ker\hat\varphi=\varphi(E[\ell])\cong E[\ell]/\ker\varphi$, we get $\varepsilon_\varphi\varepsilon_{\hat\varphi}=-1$, and for $E[\ell]=K_1\oplus K_2$ the two signs multiply to $-1$. $\square$

**Proposition 3.2** ($\ell=2$) [T; the cokernel part is [2, Prop. 7.6], cf. [1, Thm. 3.6]]. Move the rational kernel point $T$ to $(0,0)$ by a rational change of coordinates, so that $E:y^2=x(x^2+ax+b)$ with $b(a^2-4b)\ne0$. Then:
* $c_\infty(E)=2\iff a^2>4b$;
* $\#\operatorname{coker}\varphi_{\mathbb{R}}=2\iff b>0$ and ($a<0$ or $a^2<4b$);
* $s_\varphi=2\iff a^2<4b$ or ($b>0$ and $a>0$).

Consequently every directed 2-edge has one of four **types**, listed in Table 1. When $c_\infty(E)=2$ we write $e_1<e_2<e_3$ for the real roots and say that the edge has type $e_i$ if $T=(e_i,0)$.

| type | condition | $(r_\varphi,s_\varphi)$ | $c_\infty(E)\to c_\infty(E')$ | type of $\hat\varphi$ |
|---|---|---|---|---|
| $n$ | $c_\infty(E)=1$ | $(1,2)$ | $1\to2$ | $e_2$ |
| $e_1$ | $T$ smallest root | $(1,1)$ | $2\to2$ | $e_3$ |
| $e_2$ | $T$ middle root | $(2,1)$ | $2\to1$ | $n$ |
| $e_3$ | $T$ largest root | $(2,2)$ | $2\to2$ | $e_1$ |

**Table 1.** Archimedean types of 2-isogenies. A curve with three rational 2-isogenies has one outgoing edge of each type $e_1,e_2,e_3$.

*Proof.* $\Delta=16b^2(a^2-4b)$ gives the first item. For the second, the map $E'(\mathbb{R})\to\mathbb{R}^\times/\mathbb{R}^{\times2}$, $(X,Y)\mapsto X$, $(0,0)\mapsto a^2-4b$, on $E':Y^2=X(X^2-2aX+a^2-4b)$ has kernel $\varphi(E(\mathbb{R}))$ [9, Prop. X.4.9]. So the cokernel is nontrivial iff $E'(\mathbb{R})$ has a point with $X<0$, or $a^2<4b$. If $b<0$, the quadratic $X^2-2aX+a^2-4b$ has negative discriminant $16b$ and $a^2-4b>0$, so the cokernel is trivial. If $b>0$, its roots $a\pm2\sqrt b$ are real: they are negative iff $a<0$ (when $a^2>4b$), and if $a^2<4b$ the point $(0,0)$ already maps to $-1$. For $s$: $E^0(\mathbb{R})$ is the component containing $x\to\infty$, so $T\in E^0(\mathbb{R})$ iff $c_\infty=1$ or $0$ is the largest real root. The other two roots, of $x^2+ax+b$, are both negative iff $b>0$ and $a>0$. The types follow by evaluating the three conditions, and the dual types from $r\hat r=s\hat s=2$. $\square$

### 3.2 The $\ell$-adic factor and the Néron root

**Proposition 3.3** (Stevens-type lemma) [statement K: [3, Lemma 2.6] as quoted in [1, Lemma 3.8]; the proof below is complete]. Let $C/\mathbb{Q}$ be an elliptic curve and $\varphi_1:C\to A_1$, $\varphi_2:C\to A_2$ two $\mathbb{Q}$-isogenies of prime degree $\ell$ with distinct kernels. Then $\alpha_{\varphi_1}=1$ or $\alpha_{\varphi_2}=1$.

*Proof.* Work over $\mathbb{Z}_\ell$. Global minimal models are minimal at $\ell$, so $a_\varphi$ is also the scaling factor of Néron differentials over $\mathbb{Z}_\ell$. Suppose $\alpha_{\varphi_1}=\alpha_{\varphi_2}=\ell$. Then $\psi_i:=\hat\varphi_i:A_i\to C$ has $a_{\psi_i}=\pm1$ (Lemma 2.1). Let $\mathcal{A}_i,\mathcal{C}$ be the Néron models over $\mathbb{Z}_\ell$, and $\Psi_i:\mathcal{A}_i\to\mathcal{C}$, $\Phi_i:\mathcal{C}\to\mathcal{A}_i$ the extensions of $\psi_i,\varphi_i$. On Lie algebras (free $\mathbb{Z}_\ell$-modules of rank one, dual to the invariant differentials) $\Psi_i$ and $\Phi_i$ act as multiplication by $a_{\psi_i}$ and $a_{\varphi_i}$. A homomorphism of smooth group schemes over $\mathbb{Z}_\ell$ of the same relative dimension that is an isomorphism on Lie algebras is étale, because $\Omega^1_{G/S}\cong\omega_{G/S}\otimes\mathcal{O}_G$ for smooth group schemes and étaleness is detected on differentials [8, §2.2 and §4.2]. So $\Psi_1,\Psi_2$ are étale.

On generic fibres, $X:=A_1\times_C A_2$ (fibre product via $\psi_1,\psi_2$) is a smooth one-dimensional group, finite flat of degree $\ell^2$ over $C$. The homomorphism $\theta=(\varphi_1,\varphi_2):C\to X$ is well defined because $\psi_1\varphi_1=[\ell]=\psi_2\varphi_2$. It is injective because $\ker\varphi_1\cap\ker\varphi_2=0$, hence a closed immersion (characteristic $0$). Its image maps to $C$ with degree $\deg[\ell]=\ell^2$, so $\theta$ is an isomorphism $C\cong X$.

Put $\mathcal{X}=\mathcal{A}_1\times_{\mathcal{C}}\mathcal{A}_2$. The projection $p_1:\mathcal{X}\to\mathcal{A}_1$ is a base change of the étale $\Psi_2$, so $\mathcal{X}$ is smooth, separated and of finite type over $\mathbb{Z}_\ell$, with generic fibre $X\cong C$, and $\operatorname{Lie}(p_1)$ is an isomorphism. By the Néron mapping property, $\theta^{-1}$ extends to $u:\mathcal{X}\to\mathcal{C}$. Both $p_1$ and $\Phi_1\circ u$ extend $\varphi_1\circ\theta^{-1}$ ($=$ first projection on $X$), and $\mathcal{X}$ is flat with dense generic fibre while $\mathcal{A}_1$ is separated, so $p_1=\Phi_1\circ u$. On Lie algebras this reads $\operatorname{Lie}(p_1)=a_{\varphi_1}\cdot\operatorname{Lie}(u)\in\ell\cdot\operatorname{Hom}$. This contradicts the invertibility of $\operatorname{Lie}(p_1)$. $\square$

For a prime $\ell$, the **$\ell$-component** $\Gamma_\ell(E)$ of the isogeny class of $E$ is the graph whose vertices are the curves $\ell$-power isogenous to $E$ and whose edges are the $\ell$-isogenies. It is a tree (§4).

**Corollary 3.4** (Néron root) [T]. Every $\ell$-component contains a unique vertex $R$, its **Néron root**, such that for every directed edge $u\to v$: $\alpha_{u\to v}=\ell$ if and only if $v$ lies on the path from $u$ to $R$.

*Proof.* Orient each edge $\{u,v\}$ as $u\to v$ when $\alpha_{u\to v}=\ell$. By $\alpha\hat\alpha=\ell$ exactly one direction qualifies. By Prop. 3.3 every vertex has out-degree $\le 1$. A tree with $m$ vertices has $m-1$ edges, so exactly one vertex $R$ has out-degree $0$ and all others out-degree $1$. Following out-edges never reverses an edge, so in a tree it traces a path, which must end at $R$. $\square$

**Proposition 3.5** (Faltings height) [T; uniqueness of the minimum is [3, Thm. 2.3]]. Let $h(E)=-\tfrac12\log\operatorname{covol}(\Lambda_E)$, where $\Lambda_E$ is the period lattice of $\omega_E$; this is the Faltings height up to an additive constant [16]. For an $\ell$-isogeny, $\operatorname{covol}(\Lambda_{E'})=(\alpha_\varphi^2/\ell)\operatorname{covol}(\Lambda_E)$. Hence $h(v)=h(R)+\tfrac12\log\ell\cdot d(v,R)$ on $\Gamma_\ell$, and $R$ is the unique curve of least Faltings height in its $\ell$-component.

*Proof.* $\varphi^*\omega'=a\omega$ means that $\varphi$ is induced by $z\mapsto az$ with $a\Lambda_E\subseteq\Lambda_{E'}$ of index $\deg\varphi=\ell$. So $\operatorname{covol}(\Lambda_{E'})=a^2\operatorname{covol}(\Lambda_E)/\ell$. Now apply Cor. 3.4. $\square$

**Corollary 3.6** (exact criterion for equal periods) [T]. Let $\varphi:E\to E'$ be an $\ell$-isogeny.
* $\ell$ odd: $\Omega_{E'}=\Omega_E$ iff either $E'$ is nearer to the Néron root and $\ker\varphi$ is real, or $E'$ is farther from it and $\ker\varphi$ is not real.
* $\ell=2$: $\Omega_{E'}=\Omega_E$ iff either $E'$ is nearer to the root and $\varphi$ has type $e_2$ or $e_3$, or $E'$ is farther and $\varphi$ has type $e_1$ or $n$.
* For $\Omega^+$, replace "type $e_2$ or $e_3$" by "$e_3$ or $n$" and "$e_1$ or $n$" by "$e_1$ or $e_2$". For odd $\ell$ the criterion is unchanged.

*Proof.* $\alpha_\varphi=r_\varphi$ (resp. $=s_\varphi$), with Cor. 3.4 and Table 1. $\square$

---

## 4. Product structure

We use the following standard facts [K: [5]; [4, §2]; proofs recalled briefly]. (a) For $E/\mathbb{Q}$, the map $C\mapsto E/C$ is a bijection from the finite $\mathbb{Q}$-rational cyclic subgroups of $E(\overline{\mathbb{Q}})$ onto the isomorphism classes in the isogeny class. (Surjectivity: every isogeny is a cyclic one followed by some $[m]$. Injectivity: an isomorphism $E/C\cong E/C'$ gives an element of $\operatorname{End}_{\mathbb{Q}}(E)=\mathbb{Z}$, which forces $C=C'$.) (b) $E/C$ and $E/C'$ are joined by an $\ell$-isogeny iff one of $C,C'$ contains the other with index $\ell$. (c) Hence, writing $C=\bigoplus_\ell C_\ell$, the class is the product of its $\ell$-components, each $\ell$-component is a tree, and the tree $\Gamma_\ell(E/D)$ for $D$ of order prime to $\ell$ is canonically isomorphic to $\Gamma_\ell(E)$. (d) By Kenku [5] and Chiloyan–Lozano-Robledo [4], the $\ell$-components are paths $L_k$ ($k\le4$) for odd $\ell$, and for $\ell=2$ one of $L_1,L_2,T_4,T_6,T_8$, where $T_4$ is the claw, $T_6$ has two adjacent vertices of degree 3, and $T_8$ has three vertices of degree 3 in a path. The class types are $L_1$, $L_2(p)$, $L_3(9)$, $L_3(25)$, $L_4(27)$, $T_4$, $T_6$, $T_8$, $R_4(6),R_4(10),R_4(14),R_4(15),R_4(21)$ (products of two $L_2$'s), $R_6=L_2(2)\times L_3(9)$ and $S=T_4\times L_2(3)$. Vertices of degree $3$ in a 2-component are exactly the curves with full rational 2-torsion, so they have $\Delta>0$.

**Lemma 4.1.** If $\psi$ is an isogeny of degree $n$, then $\Omega_{E'}/\Omega_E$ and $\Omega^+_{E'}/\Omega^+_E$ are rationals whose numerators and denominators involve only primes dividing $n$.

*Proof.* By Lemmas 2.1–2.2: $|a_\psi|$ divides $n$; $\#\ker\psi_{\mathbb{R}}$ divides $n$; $\#\operatorname{coker}\psi_{\mathbb{R}}$ divides $\gcd(2,n)$ (same argument as in Cor. 2.3). $\square$

**Theorem 4.1** (product theorem) [T]. Let $C=\bigoplus_\ell C_\ell$ be a rational cyclic subgroup of $E$. Then
$$\frac{\Omega_{E/C}}{\Omega_E}=\prod_\ell F_\ell(C_\ell),\qquad F_\ell(C_\ell)=\frac{\Omega_{E/C_\ell}}{\Omega_E}\in\ell^{\mathbb{Z}},$$
and likewise for $\Omega^+$; $c_\infty(E/C)=c_\infty(E/C_2)$; and $h(E/C)-h(E)=\sum_\ell\big(h(E/C_\ell)-h(E)\big)$. Consequently, two curves $E/C$, $E/C'$ of the class have the same real period iff $F_\ell(C_\ell)=F_\ell(C'_\ell)$ for every $\ell$. The sets of curves sharing a real period are therefore exactly the products of such sets on the trees $\Gamma_\ell(E)$, and the size of the largest one is the product of the largest sizes on the trees.

*Proof.* For subgroups $A,B$ of coprime orders, the two composites $E\to E/A\to E/(A+B)$ and $E\to E/B\to E/(A+B)$ have the same kernel, so they agree up to $\operatorname{Aut}_{\mathbb{Q}}(E/(A+B))=\{\pm1\}$. Taking period ratios along the square,
$\frac{\Omega_{E/A}}{\Omega_E}\cdot\frac{\Omega_{E/(A+B)}}{\Omega_{E/A}}=\frac{\Omega_{E/B}}{\Omega_E}\cdot\frac{\Omega_{E/(A+B)}}{\Omega_{E/B}}$.
By Lemma 4.1 the first and last factors are supported on the primes dividing $|A|$, the other two on those dividing $|B|$. By unique factorization, $\Omega_{E/(A+B)}/\Omega_{E/B}=\Omega_{E/A}/\Omega_E$. Induction on the number of primes gives the product formula; the factor $F_\ell$ lies in $\ell^{\mathbb{Z}}$ by Lemma 4.1. The same argument applies to $\Omega^+$ and to $\operatorname{covol}$ (Prop. 3.5). Odd-degree isogenies preserve $c_\infty$ (Prop. 3.1). $\square$

In particular the labels $(\alpha,r,s)$ on parallel edges of the product graph coincide, and the Néron root of $\Gamma_\ell(E/D)$ corresponds to that of $\Gamma_\ell(E)$.

---

## 5. Classification

### 5.1 Odd-degree chains

**Theorem 5.1** [T]. Let $\Gamma_\ell$ ($\ell$ odd) be a path $v_0-v_1-\dots-v_{k-1}$ with Néron root $v_m$. Along the path, all edges $v_i\to v_{i+1}$ have the same $r$. If this common value is $1$, $\Omega$ strictly increases (by factors $\ell$) from $v_0$ to $v_m$ and is constant on $v_m,\dots,v_{k-1}$; if it is $\ell$, $\Omega$ is constant on $v_0,\dots,v_m$ and strictly decreases afterwards. Equivalently, the only repeated real period is taken on the segment formed by $R$ and the vertices reached from $R$ by isogenies with non-real kernel. The possible partitions are $(k),(k-1,1),\dots,(1^k)$, and the root lies at an end iff the partition is $(k)$ or $(1^k)$.

*Proof.* At an inner vertex exactly one of the two outgoing kernels is real (Prop. 3.1), and $r_{v_i\to v_{i+1}}=\ell/r_{v_{i+1}\to v_i}=r_{v_{i+1}\to v_{i+2}}$. By Cor. 3.4, $\alpha_{v_i\to v_{i+1}}=\ell$ for $i<m$ and $=1$ for $i\ge m$. The ratios $\alpha/r$ give the stated monotonicity. $\square$

### 5.2 Two-isogeny trees

**Lemma 5.2** (local lemma) [T]. Let $V$ be a vertex of degree 3 and order its outgoing edges by type $(e_1,e_2,e_3)$. The vector of period ratios $\Omega_W/\Omega_V$ over its three neighbours is
$$(1,\tfrac12,\tfrac12)\ \text{if }V=R;\quad (2,\tfrac12,\tfrac12),\ (1,1,\tfrac12),\ (1,\tfrac12,1)\ \text{if $R$ lies beyond the $e_1$-, $e_2$-, $e_3$-edge}.$$
Hence: (a) $V$ always has a neighbour with half its period; (b) at most one neighbour has a larger period; (c) at most two neighbours share $\Omega_V$; (d) if two neighbours share a period different from $\Omega_V$, it is $\Omega_V/2$, and the third neighbour has period $\Omega_V$ or $2\Omega_V$. For $\Omega^+$ the vectors are $(1,1,\tfrac12)$, $(2,1,\tfrac12)$, $(1,2,\tfrac12)$, $(1,1,1)$ respectively.

*Proof.* By Prop. 3.2, $r=(1,2,2)$ and $s=(1,1,2)$ on the three edges, and by Cor. 3.4, $\alpha=(1,1,1)$ or has a single entry $2$ on the edge towards $R$. $\square$

**Theorem 5.3** [T]. On a 2-component the largest set of curves with equal $\Omega$ has at most $2,3,4,5$ elements for $L_2,T_4,T_6,T_8$ respectively. The complete lists of partitions allowed by Props. 3.2, 3.3 are given in Table 2.

*Proof of the maxima.* Let $F$ be a set of curves with common period $\Omega$. By Lemma 5.2, the multiset of ratios at a degree-3 vertex $V$ is $\{1,\tfrac12,\tfrac12\}$, $\{2,\tfrac12,\tfrac12\}$ or $\{1,1,\tfrac12\}$. If two neighbours of $V$ share a period $P$, then $P=\Omega_V/2$ (and the third neighbour has period $\Omega_V$ or $2\Omega_V$) or $P=\Omega_V$ (and the third has $\Omega_V/2$). $L_2$ is trivial. $T_4$: by Lemma 5.2(a) the centre and its three neighbours never share one period.

$T_6$, with adjacent vertices $X,Y$ of degree 3 and leaves $X_1,X_2,Y_1,Y_2$; suppose $|F|\ge5$. If $X,Y\in F$, each needs a neighbour of half period outside $F$, necessarily a leaf, so $|F^c|\ge2$. If $X\notin F$, then $X_1,X_2\in F$ share a period $\ne\Omega_X$, so $\Omega_X=2\Omega$ and $\Omega_Y\in\{2\Omega,4\Omega\}$, i.e. $Y\notin F$ as well. Both cases contradict $|F^c|\le1$.

$T_8$, with path $X-Y-Z$ of degree-3 vertices and leaves $X_1,X_2$ (at $X$), $Y_1$, $Z_1,Z_2$; suppose $|F|\ge6$, so $|F^c|\le2$.
(A) $X,Y,Z\in F$: their half-period neighbours lie outside $F$ and must be three distinct leaves (one at $X$, $Y_1$, one at $Z$), so $|F^c|\ge3$.
(B1) Only $Y\notin F$: if $X$ and $Z$ both found their half-period neighbour among their leaves, $|F^c|\ge3$; so $\Omega_Y=\Omega/2$, and then $Y$ has two neighbours ($X,Z$) of larger period, against (b).
(B2) Only $X\notin F$ (or only $Z$): $Z$ needs a half-period leaf $Z_i\notin F$, so $F^c=\{X,Z_i\}$. $Y\in F$ needs a half-period neighbour, which can only be $X$. Then $X_1,X_2\in F$ are two neighbours of $X$ of larger period, against (b).
(C) Two of $X,Y,Z$ are not in $F$: then these two form $F^c$, and all five leaves lie in $F$. If $W\in\{X,Z\}$ is not in $F$, its two leaves share a period $\ne\Omega_W$, so $\Omega_W=2\Omega$ and $\Omega_Y\in\{2\Omega,4\Omega\}$. If $F^c=\{X,Z\}$, this contradicts $Y\in F$. If $F^c=\{X,Y\}$ (or $\{Y,Z\}$), then $Z\in F$ shares its period with both its leaves, so its third neighbour has $\Omega_Y=\Omega/2$, contradicting $\Omega_Y\ge2\Omega$.
If all three of $X,Y,Z$ are outside $F$, then $|F|\le5$. $\square$

The lists in Table 2 were obtained by exhaustive enumeration of all labellings allowed by Prop. 3.2 (types at every vertex, with the constraints at degree-3 vertices) and Cor. 3.4 (a choice of root). The enumeration is reproduced by `verify.py`, which also checks that imposing only Prop. 3.3 (instead of Cor. 3.4) gives the same lists.

| tree | $\Omega$ | $\Omega^+$ | $(\Omega,c_\infty)$ | max $\Omega$ / $\Omega^+$ |
|---|---|---|---|---|
| $L_2$ | $2;\ 1^2$ | $2;\ 1^2$ | $2;\ 1^2$ | 2 / 2 |
| $T_4$ | $31;\ 22;\ 211$ | $4;\ 31;\ 211$ | $31;\ 211;\ 1^4$ | 3 / 4 |
| $T_6$ | $42;\ 33;\ 321;\ 222;\ 2211$ | $6;\ 51;\ 411;\ 321;\ 2211$ | $42;\ 321;\ 3111;\ 21^4;\ 1^6$ | 4 / 6 |
| $T_8$ | $53;\ 44;\ 422;\ 332;\ 3221;\ 2222;\ 22211$ | $8;\ 71;\ 611;\ 521;\ 4211;\ 3221;\ 22211$ | $53;\ 431;\ 4211;\ 32111;\ 31^5;\ 21^6;\ 1^8$ | 5 / 8 |

**Table 2.** Partitions of a 2-component by equal invariant, allowed by Props. 3.2–3.3 (so $31$ means a set of three curves with equal $\Omega$ and one further curve). Odd chains $L_k$: $(k),(k-1,1),\dots,(1^k)$ for all three invariants (Thm. 5.1).

### 5.3 The bound six, $\Omega^+$, and $(\Omega,c_\infty)$

**Theorem 5.4** [T]. In every $\mathbb{Q}$-isogeny class at most six curves share a real period. Six occurs exactly in the following two situations.
* Type $R_6$, with all six periods equal. This happens iff the 2-isogeny preserves $\Omega$ and the $9$-chain is a plateau, i.e. its Néron root is the end from which the isogenies have non-real kernels.
* Type $S$, with partition $6+2$. This happens iff the 3-isogenies preserve $\Omega$ (Cor. 3.6) and the central curve of the $T_4$-part has its non-étale 2-isogeny ($\alpha=2$) along its $e_2$- or $e_3$-edge. The six curves are then the centre, its $e_1$-neighbour and the Néron root, each with both of its 3-isogenous partners.

Together with [1, Thm. 1.1(1)], at most six isomorphism classes of elliptic curves over $\mathbb{Q}$ share one real period [this recovers [1, Thm. 3.11]].

*Proof.* By Thm. 4.1 the largest fibre in a class is the product of the largest fibres on its components: $L_k$: $k$; $L_2(2)$: 2; $T_4$: 3; $T_6$: 4; $T_8$: 5. Over the class types of §4 this gives $L_2:2$, $L_3:3$, $L_4:4$, $T_4:3$, $T_6:4$, $T_8:5$, $R_4:2\cdot2=4$, $R_6:2\cdot3=6$, $S:3\cdot2=6$. Equality in $R_6$ needs both factors full; equality in $S$ needs the $T_4$-partition $31$ and the $L_2(3)$-partition $2$, and by Lemma 5.2 the partition $31$ means that $R$ lies beyond the $e_2$- or $e_3$-edge of the centre. $\square$

The smallest examples in Cremona's database are **90c** (type $S$, partition $6+2$) and **98a** (type $R_6$, partition $6$; this is the example 98.a of [1, Ex. 2.9]) [C]. In 90c the six curves 90c1, 90c2, 90c3, 90c5, 90c6, 90c8 share $\Omega$, and 90c4, 90c7 have half that period; their torsion orders $4,4,12,2,12,6$ show that the six are not BSD-indistinguishable. In 45a ($T_8$) five curves share $\Omega$ and three have half of it, which attains the bound of Thm. 5.3 [C].

**Theorem 5.5** [T+C]. (i) For $\Omega^+$, the possible maxima are $2,4,6,8$ on $L_2,T_4,T_6,T_8$ and $k$ on $L_k$, so the class-wise bound is Kenku's 8. It is attained: eight curves with equal $\Omega^+$ occur in classes of type $T_8$ and of type $S$, the smallest being 585f ($T_8$) and 630i ($S$) [C]. (ii) For the pair $(\Omega,c_\infty)$ the maximum is again 6, attained for $R_6$ and $S$ (smallest: 2394n ($R_6$), 630i ($S$)) [C].

*Proof.* (i) follows from Table 2 and Thm. 4.1, with examples from the census. (ii) $(\Omega,c_\infty)$-fibres refine $\Omega$-fibres; the examples are in the census. $\square$

### 5.4 Where the Néron root lies

**Theorem 5.6** [T]. Suppose $\ell\,\|\,N$ or $\ell\nmid N$, where $N$ is the conductor. Then:
1. the Néron root of every $\ell$-component is an end vertex (degree $\le1$);
2. if $\ell=2$ and the 2-component has type $T_8$, the Néron root is an *extremal* leaf, i.e. one of the four leaves attached to the two outer vertices of degree 3.

*Proof.* The conductor is an isogeny invariant, so every curve of the class is semistable at $\ell$. (1) Let $V$ be a vertex of degree $\ge2$. We show that some $\ell$-isogeny out of $V$ has $\alpha=\ell$, so $V\ne R$.

*Odd $\ell$.* $V[\ell]=K_1\oplus K_2$ as Galois modules. If $V$ has good supersingular reduction at $\ell$, then $V[\ell]$ is irreducible under inertia [11, §1], which is impossible here. If $V$ has good ordinary reduction, the connected subgroup $V[\ell]^0$ (from the Néron model, an abelian scheme) is a $G_{\mathbb{Q}_\ell}$-stable line on which inertia acts by the mod-$\ell$ cyclotomic character $\omega_\ell$ [11, §1]. If it were neither $K_1$ nor $K_2$, Galois would act on $V[\ell]$ by scalars $\chi$, with $\chi^2=\det=\omega_\ell$ and $\chi|_I=\omega_\ell|_I$. Then $\omega_\ell|_I=1$, which is false for $\ell\ge3$. So the kernel of one $\varphi_i$ is $V[\ell]^0$. That $\varphi_i$ extends to an isogeny of abelian schemes with connected kernel, hence is not étale, so $\alpha=\ell$. If $V$ has multiplicative reduction, then over the unramified extension $K'$ of degree $\le2$ where it is split, $V\cong\mathbb{G}_m/q^{\mathbb{Z}}$, and the Néron differential is $du/u$ [10, Ch. V]; Néron models commute with unramified base change. The line $\mu_\ell$ is $G_{K'}$-stable with character $\omega_\ell\neq1$, and the same scalar argument shows $\mu_\ell\in\{K_1,K_2\}$. The isogeny $u\mapsto u^\ell$ pulls $du/u$ back to $\ell\,du/u$, so $\alpha=\ell$.

*$\ell=2$.* Here $V$ has three rational 2-subgroups, and with good ordinary (resp. multiplicative) reduction one of them is $V[2]^0$ (resp. $\mu_2$), giving $\alpha=2$ as above. Good supersingular reduction would make all three kernels connected, hence all three $\alpha=2$, contradicting Prop. 3.3.

(2) In $T_8$ let $Y$ be the middle vertex of degree 3, with neighbours $X,Z$ (degree 3) and $Y_1$ (a leaf), $Y[2]=\{0,P_X,P_Z,P_1\}$ the corresponding kernels. By (1), $R\in\{X_1,X_2,Y_1,Z_1,Z_2\}$, and it remains to exclude $Y_1$. By Cor. 3.4, $R=Y_1$ would mean that the non-étale isogeny out of $Y$ has kernel $P_1$. In the semistable case that kernel lies in a cyclic subgroup $Q$ of order 4 stable under $G_{K'}$ ($Q=Y[4]^0$, resp. $\mu_4$; $K'=\mathbb{Q}_2$, resp. the splitting field, unramified). Since $X=Y/\langle P_X\rangle$ has full rational 2-torsion, $\langle T_2\rangle$ is Galois stable for any $T_2$ with $2T_2=P_X$: the two new 2-torsion points of $X$ are $\varphi(T_2)$ and $\varphi(T_2+P_1)$. Choose $T_1\in Q$ with $2T_1=P_1$. Galois acts on $Y[4]$ through matrices $I+2A$ in the basis $(T_1,T_2)$. Stability of $Q=\langle T_1\rangle$ and of $\langle T_2\rangle$ makes $A$ diagonal, $A=\mathrm{diag}(c,b)$. Stability of $\langle T_1+T_2\rangle$ (from $Z=Y/\langle P_Z\rangle$, $P_Z=P_1+P_X$) forces $c=b$. So $G_{K'}$ acts on $Y[4]$ by scalars $1+2c$, whose determinant is $\equiv1\bmod4$. By the Weil pairing this determinant is the mod-4 cyclotomic character, which is nontrivial on $G_{K'}$ because $\mathbb{Q}_2(i)/\mathbb{Q}_2$ is ramified. Contradiction. $\square$

**Corollary 5.7** (partitions that occur) [T for semistable classes; K+C in general]. If $v_\ell(N)\le1$ for every isogeny prime $\ell$ of the class, the partitions by equal $\Omega$ are among the "end-root" lists:
$T_4$: $31,211$; $T_6$: $42,321,2211$; $T_8$: $53,3221,22211$; $L_k$: $(k),(1^k)$ for $k=3,4$; and products thereof (Thm. 4.1). In particular $S$: $62,422,3311,221111$ and $R_6$: $6,33,222,1^6$.
For classes with additive reduction at $\ell$, the tables of González-Jiménez–Lario [7, Tables 38, 44, 47, 51] (computer-assisted, over modular parametrizations) place the Faltings curve at an extremal leaf in every twisted $T_6$, $T_8$, $S$ family and at an end of the 9-chain in every $R_6$ family. By Thm. 4.1 and Prop. 3.5, this means that the end-root lists are exact for $T_6$, $T_8$, $S$, $R_6$. By contrast, the inner-root partitions $22$ ($T_4$), $21$ ($L_3(9)$) and $31,211$ ($L_4(27)$) do occur, always with $\ell^2\mid N$. Every partition named in this corollary occurs in the census (Table 3) [C].

### 5.5 Twist invariance and infinitude

**Theorem 5.8** [T]. Let $S_\ell$ be the set of primes dividing isogeny degrees in the class of $E$. Let $D>0$ be squarefree, prime to the odd primes of $S_\ell$, and $D\equiv1\bmod4$ if $2\in S_\ell$. Then the labels $\alpha,r,s$, the values $c_\infty$, and hence all period ratios $\Omega_{E'}/\Omega_E$, $\Omega^+_{E'}/\Omega^+_E$, are the same in the class of $E^D$ as in that of $E$, under the canonical bijection $E'\mapsto E'^D$. Consequently each realized pattern (in particular a six-curve $\Omega$-fibre, and an eight-curve $\Omega^+$-fibre) is realized by infinitely many isogeny classes.

*Proof.* Since $D>0$, $E^D\cong E$ over $\mathbb{R}$ compatibly with $\varphi^D$, so $r,s,c_\infty$ are unchanged. For $\ell\in S_\ell$, $\mathbb{Q}_\ell(\sqrt D)/\mathbb{Q}_\ell$ is unramified. Néron models commute with unramified base change, and over $\mathbb{Q}_\ell(\sqrt D)$ the twist is an isomorphism, carrying Néron differentials to unit multiples of Néron differentials. Hence $v_\ell(a_{\varphi^D})=v_\ell(a_\varphi)$, i.e. $\alpha_{\varphi^D}=\alpha_\varphi$ by Lemma 2.1. For infinitude, take primes $D=p\equiv1\bmod4$, $p\nmid 6N$ (Dirichlet). Then $E^p$ has conductor $Np^2$, so distinct $p$ give distinct isogeny classes. $\square$

`verify.py` checks Thm. 5.8 on twists of 90c, 98a, 15a, 45a, 21a, 14a, 30a, 11a, 27a, 32a by $D\in\{5,13,17,29,37,41\}$ (where admissible). It also checks that twists by $D=-3,-7$ preserve the $\alpha$-labels whenever they are unramified at the isogeny primes; the archimedean labels then change.

---

## 6. What determines $E$ inside its class; BSD tuplets

**Theorem 6.1** [T]. Two curves in one $\mathbb{Q}$-isogeny class with the same $(\Omega,c_\infty,h_{\rm Fal})$ are isomorphic. Neither $(\Omega,c_\infty)$ nor $(\Omega,h_{\rm Fal})$ suffices in general.

*Proof.* By Thm. 4.1, $\Omega$ determines each factor $F_\ell$, $c_\infty$ depends only on the 2-coordinate, and $h=h(R_{\rm class})+\sum_\ell\tfrac12 d_\ell\log\ell$ (Prop. 3.5) determines every distance $d_\ell$ to the Néron root by unique factorization. It therefore suffices that $v\mapsto(F_\ell(v),d_\ell(v))$ is injective on odd chains, and $v\mapsto(F_2(v),c_\infty(v),d_2(v))$ on 2-trees. On a chain, by Thm. 5.1, $\Omega$ is injective off the plateau and $d$ is injective on it, and the plateau value differs from the others. On 2-trees the statement was verified on all admissible labellings ($8,24,48,64$ for $L_2,T_4,T_6,T_8$) by exhaustive enumeration in `verify.py`. For a direct argument in $T_4$: by Lemma 5.2, equal $\Omega$ on two leaves at equal distance from the root occurs only for the $e_2$- and $e_3$-leaves when $R$ is the centre, and these have $c_\infty=1,2$. The same enumeration exhibits labellings on which $(\Omega,h)$ and $(\Omega,c_\infty)$ fail to separate. $\square$

**Proposition 6.2** (the twist datum is the Faltings height) [T, using K]. Let $D<0$ be squarefree, $D\equiv1\bmod4$, coprime to $N$. Then for every $E'$ in the class
$$h_{\rm Fal}(E')=-\tfrac12\log\Big(\frac{\sqrt{|D|}\;\Omega_{E'}\,\Omega_{E'^D}}{2\,c_\infty(E')}\Big)+\text{const}.$$
Hence, given $(\Omega_{E'},c_\infty(E'))$, knowing $\Omega_{E'^D}$ is equivalent to knowing $h_{\rm Fal}(E')$. With Thm. 6.1 and [1, Thm. 1.1(1)], this gives a second proof of [1, Thm. 3.3(1)].

*Proof.* The lattice is $\mathbb{Z}\Omega^+\oplus\mathbb{Z}\Omega^-$ if $c_\infty=2$ and $\mathbb{Z}\Omega^+\oplus\mathbb{Z}\frac{\Omega^++\Omega^-}{2}$ if $c_\infty=1$, so in both cases $\operatorname{covol}=\Omega\,|\Omega^-|/2$. Pal's formula [6, Thm. 3.2, Cor. 2.6], as stated in [1, Thm. 3.2], gives $\Omega_{E^D}=c_\infty(E)|\Omega^-_E|/\sqrt{|D|}$ under these hypotheses, using $c_\infty(E^D)=c_\infty(E)$ (the twist preserves the sign of $\Delta$). $\square$

`verify.py` checks Pal's formula numerically (to 60 digits) on 60 curves.

**Separation in the census** [C]. Among the 402,508 $\Omega$-fibres of size $\ge2$ in the census, $c_\infty$ separates the curves completely in 206,486 of them; $(c_\infty,\prod c_p)$ in 333,177; $(c_\infty,\prod c_p,\#E_{\rm tors})$ in 336,666. So in 16.4% of the fibres even all of these BSD terms together fail to determine the curve. There a datum from outside the BSD formula is needed, such as Shiga's twist datum (equivalently, by Prop. 6.2, the Faltings height).

**BSD tuplets.** Call $k$ pairwise non-isomorphic curves of rank 0 a *BSD $k$-tuplet* if they have the same $L(E,1)$, $\Omega$, $\prod_p c_p$, $\#E(\mathbb{Q})_{\rm tors}$ and $\#\text{Ш}$, and a *strong* one if moreover $c_\infty$ agrees.

**Proposition 6.3** [T]. A BSD $k$-tuplet lies in one isogeny class and in one $\Omega$-fibre, so $k\le6$; $k=6$ only for the six curves of an $R_6$ class or the 6-fibre of an $S$ class as in Thm. 5.4. Within an isogeny class of rank 0, equality of $(\Omega,\prod c_p,\#E_{\rm tors})$ already implies equality of $\#\text{Ш}$.

*Proof.* The first part is [1, Thm. 1.1(1)] plus Thm. 5.4. For the second: Ш is finite in analytic rank 0 (Gross–Zagier–Kolyvagin), and Cassels' theorem [17] makes $\Omega\prod c_p\#\text{Ш}/\#E_{\rm tors}^2$ an isogeny invariant (with $\mathrm{Reg}=1$). $\square$

In the census [C]: the smallest BSD twins are in **14a** (curves 14a1, 14a2); triplets in **45a**; quadruplets in **49a**; sextuplets in **98a** (the whole class; $c_\infty$ takes both values). The smallest strong tuplets are **21a** (twins), **45a** (triplets), **400b** (quadruplets) and **6384q** (sextuplets). No BSD 5-tuplet occurs for $N<500000$ [C]. Example 3.12 of [1] (7056.bd, an LMFDB label) is therefore not the smallest sextuplet. All curve and class labels in this paper are Cremona labels; LMFDB class letters differ in general.

---

## 7. The census

**Data and method** [C]. We used Cremona's tables `allisog` and `allcurves` [12] for all conductors $N<500000$. For each class with at least two curves, `census/census.py` does the following.
1. For each curve $E_i$ and each prime $\ell$ occurring in the isogeny matrix, it computes all $\ell$-isogenies explicitly. For $\ell=2$ it uses the rational roots of the 2-division polynomial and Vélu's formulas (PARI `ellisogeny`); for odd $\ell$, PARI `ellisomat(E,ℓ)`, keeping the entries of degree $\ell$.
2. It computes $\alpha=|u|/\sqrt c$, where $c$ is the leading coefficient of $X(x)$ (so the Vélu [15] normalization is not assumed) and $u$ is the scaling to the global minimal model of the image. The image is identified with a curve of the class by its reduced minimal model.
3. It computes $r,s$ exactly: for $\ell=2$ by Prop. 3.2; for odd $\ell$ by deciding the sign of $f(x)=x^3+\tfrac{b_2}4x^2+\tfrac{b_4}2x+\tfrac{b_6}4$ at the roots of the kernel polynomial. This uses the resultant $\operatorname{Res}_x(\psi(x),w-f(x))$ and Sturm sequences, and also checks that all these values are real and of one sign, as Prop. 3.1 predicts.
4. It checks $\alpha\hat\alpha=r\hat r=s\hat s=\ell$, the Stevens bound, the archimedean rules of Props. 3.1–3.2, $c_\infty(E')/c_\infty(E)=s/r$, and the consistency of the exact ratios around every cycle of the product graph.
5. It compares the exact ratios $\Omega_{E_j}/\Omega_{E_1}$ and $\Omega^+_{E_j}/\Omega^+_{E_1}$ with PARI's periods at 64 significant digits.

The run covered 666,243 classes (1,566,688 curves, 1,827,014 directed edges by degree 2: 1,532,220, 3: 271,214, 5: 18,568, 7: 4,066, 11: 222, 13: 516, 17: 40, 19: 46, 37: 80, 43: 22, 67: 14, 163: 6) and found **no failure**. The maximal relative deviation between exact and numerical ratios was $1.7\cdot10^{-77}$. Tables 3–4 summarize the results; full tables are in `data/census_summary.json`, and every class with an $\Omega$-fibre of size $\ge4$ is listed in `data/large_fibres.txt`.

| type | classes | partitions by equal $\Omega$: count (smallest) | partitions by equal $\Omega^+$: count (smallest) |
|---|---|---|---|
| L2(2) | 446050 | 2: 234827 (46a); 11: 211223 (52a) | 2: 211780 (52a); 11: 234270 (46a) |
| L2(3) | 98582 | 2: 38641 (153b); 11: 59941 (44a) | 2: 38641 (153b); 11: 59941 (44a) |
| L2(5) | 7420 | 2: 3485 (75a); 11: 3935 (38b) | 2: 3485 (75a); 11: 3935 (38b) |
| L2(7) | 1805 | 2: 895 (208d); 11: 910 (26b) | 2: 895 (208d); 11: 910 (26b) |
| L2(11) | 111 | 2: 55 (121a); 11: 56 (121b) | 2: 55 (121a); 11: 56 (121b) |
| L2(13) | 258 | 2: 130 (147c); 11: 128 (147b) | 2: 130 (147c); 11: 128 (147b) |
| L2(17) | 20 | 2: 10 (14450bk); 11: 10 (14450bl) | 2: 10 (14450bk); 11: 10 (14450bl) |
| L2(19) | 23 | 2: 11 (3249a); 11: 12 (361a) | 2: 11 (3249a); 11: 12 (361a) |
| L2(37) | 40 | 2: 20 (1225e); 11: 20 (1225g) | 2: 20 (1225e); 11: 20 (1225g) |
| L2(43) | 11 | 2: 6 (16641e); 11: 5 (1849a) | 2: 6 (16641e); 11: 5 (1849a) |
| L2(67) | 7 | 2: 4 (40401e); 11: 3 (4489a) | 2: 4 (40401e); 11: 3 (4489a) |
| L2(163) | 3 | 2: 2 (239121b); 11: 1 (26569a) | 2: 2 (239121b); 11: 1 (26569a) |
| L3(9) | 6566 | 3: 2608 (171b); 21: 758 (54b); 111: 3200 (19a) | 3: 2608 (171b); 21: 758 (54b); 111: 3200 (19a) |
| L3(25) | 266 | 3: 131 (99d); 111: 135 (11a) | 3: 131 (99d); 111: 135 (11a) |
| L4(27) | 63 | 31: 33 (432a); 211: 30 (27a) | 31: 33 (432a); 211: 30 (27a) |
| T4 | 87039 | 31: 55443 (33a); 22: 5427 (32a); 211: 26169 (17a) | 4: 24649 (33a); 31: 5427 (32a); 211: 56963 (17a) |
| T6 | 5892 | 42: 2773 (48a); 321: 1817 (21a); 2211: 1302 (102b) | 6: 1120 (240a); 411: 1653 (48a); 2211: 3119 (21a) |
| T8 | 579 | 53: 283 (45a); 3221: 191 (15a); 22211: 105 (195a) | 8: 94 (585f); 611: 189 (45a); 22211: 296 (15a) |
| R4(6) | 9780 | 4: 2307 (144a); 22: 4951 (34a); 1111: 2522 (20a) | 4: 2061 (80b); 22: 4998 (20a); 1111: 2721 (36a) |
| R4(10) | 550 | 4: 141 (150a); 22: 304 (198e); 1111: 105 (66c) | 4: 110 (198e); 22: 292 (66c); 1111: 148 (450a) |
| R4(14) | 54 | 4: 28 (49a); 22: 26 (441d) | 22: 28 (49a); 1111: 26 (441d) |
| R4(15) | 116 | 4: 29 (400b); 22: 58 (50a); 1111: 29 (50b) | 4: 29 (400b); 22: 58 (50a); 1111: 29 (50b) |
| R4(21) | 60 | 4: 16 (1296e); 22: 30 (162c); 1111: 14 (162b) | 4: 16 (1296e); 22: 30 (162c); 1111: 14 (162b) |
| R6 | 342 | 6: 118 (98a); 33: 54 (6370v); 222: 125 (14a); 111111: 45 (798e) | 6: 45 (2394n); 33: 127 (98a); 222: 52 (910j); 111111: 118 (14a) |
| S | 606 | 62: 219 (90c); 422: 86 (630f); 3311: 221 (30a); 221111: 80 (210b) | 8: 81 (630i); 44: 87 (210a); 422: 224 (90c); 221111: 214 (30a) |

**Table 3.** Number of classes with each partition by equal $\Omega$ (and smallest example), $N<500000$.

| component | root position | $\ell^2\mid N$ | classes (by class type) |
|---|---|---|---|
| $L_2$, $\ell=11$ | leaf | yes | L2(11): 111 |
| $L_2$, $\ell=13$ | leaf | no | L2(13): 234 |
| $L_2$, $\ell=13$ | leaf | yes | L2(13): 24 |
| $L_2$, $\ell=163$ | leaf | yes | L2(163): 3 |
| $L_2$, $\ell=17$ | leaf | yes | L2(17): 20 |
| $L_2$, $\ell=19$ | leaf | yes | L2(19): 23 |
| $L_2$, $\ell=2$ | leaf | no | L2(2): 232732, R4(10): 297, R4(14): 37, R4(6): 5489, R6: 207 |
| $L_2$, $\ell=2$ | leaf | yes | L2(2): 213318, R4(10): 253, R4(14): 17, R4(6): 4291, R6: 135 |
| $L_2$, $\ell=3$ | leaf | no | L2(3): 55277, R4(15): 88, R4(6): 6164, S: 398 |
| $L_2$, $\ell=3$ | leaf | yes | L2(3): 43305, R4(15): 28, R4(21): 60, R4(6): 3616, S: 208 |
| $L_2$, $\ell=37$ | leaf | no | L2(37): 40 |
| $L_2$, $\ell=43$ | leaf | yes | L2(43): 11 |
| $L_2$, $\ell=5$ | leaf | no | L2(5): 4641, R4(10): 338 |
| $L_2$, $\ell=5$ | leaf | yes | L2(5): 2779, R4(10): 212, R4(15): 116 |
| $L_2$, $\ell=67$ | leaf | yes | L2(67): 7 |
| $L_2$, $\ell=7$ | leaf | no | L2(7): 1232, R4(21): 50 |
| $L_2$, $\ell=7$ | leaf | yes | L2(7): 573, R4(14): 54, R4(21): 10 |
| $L_3$, $\ell=3$ | inner | yes | L3(9): 758 |
| $L_3$, $\ell=3$ | leaf | no | L3(9): 3878, R6: 246 |
| $L_3$, $\ell=3$ | leaf | yes | L3(9): 1930, R6: 96 |
| $L_3$, $\ell=5$ | leaf | no | L3(25): 179 |
| $L_3$, $\ell=5$ | leaf | yes | L3(25): 87 |
| $L_4$, $\ell=3$ | inner | yes | L4(27): 63 |
| $T_4$, $\ell=2$ | inner | yes | T4: 5427 |
| $T_4$, $\ell=2$ | leaf | no | S: 384, T4: 47940 |
| $T_4$, $\ell=2$ | leaf | yes | S: 222, T4: 33672 |
| $T_6$, $\ell=2$ | leaf | no | T6: 3197 |
| $T_6$, $\ell=2$ | leaf | yes | T6: 2695 |
| $T_8$, $\ell=2$ | leaf | no | T8: 393 |
| $T_8$, $\ell=2$ | leaf | yes | T8: 186 |

**Table 4.** Position of the Néron root of the $\ell$-component through the first curve: an end vertex ("leaf") or an inner vertex, split by whether $\ell^2\mid N$, with the number of classes of each class type. In $T_8$ every root is an extremal leaf.

`verify.py` independently recomputes a sample of 3,779 classes (all classes of conductor $\le1500$ with at least two curves, every smallest example, and 1500 random classes) at 80 digits. It also checks $\alpha$ via composite isogenies from the first curve (PARI `ellisomat` on the whole class, no prime-by-prime Vélu), checks the Vélu normalization $\varphi^*\omega=\omega$ symbolically in the function field, checks the real-kernel criterion against the real $\ell$-torsion point $\Omega^+/\ell$, and checks the covolume rule of Prop. 3.5 and Pal's formula numerically. The shipped run (`verify_output.txt`) reports **67 PASS, 0 FAIL**. Without `cypari2`, the 49 checks of Parts 1–2 still run.

---

## 8. Self-check of the proofs

* **$\ell=2$ versus odd $\ell$.** For odd $\ell$ the cokernel of $\varphi_{\mathbb{R}}$ is trivial, $r=s$ and $c_\infty$ is preserved (Prop. 3.1). For $\ell=2$ the kernel is always real, the information sits in the cokernel and in the component containing $T$ (Prop. 3.2), and $c_\infty$ can change. The four edge types and their duals are verified on every 2-edge of the census.
* **Sign of the discriminant.** Vertices of degree 3 have full rational 2-torsion, hence $\Delta>0$ and types $e_1,e_2,e_3$. Type $n$ occurs only at curves with $\Delta<0$, which are leaves or $L_2$-vertices. The rule $c_\infty(E')/c_\infty(E)=s/r$ is checked on every edge.
* **CM curves, $j=0,1728$.** The arguments use only $\operatorname{End}_{\mathbb{Q}}(E)=\mathbb{Z}$ and $\operatorname{Aut}_{\mathbb{Q}}(E)=\{\pm1\}$, which hold for every $E/\mathbb{Q}$. Classes 27a ($L_4(27)$) and 32a ($T_4$) are in the census and the twist test. PARI's `ellisomat` handled every class of the sample, including CM classes.
* **Non-minimal models.** All $\alpha$'s are computed between global minimal models. Vélu images are rescaled by the factor $u$ of `ellminimalmodel`, and the leading-coefficient factor $c$ is included rather than assumed to be 1. Lemma 2.1 needs Néron differentials, which over $\mathbb{Q}$ come from global minimal models.
* **Stevens lemma.** The proof uses only the Néron mapping property, étaleness criteria for smooth group schemes, and the fibre-product isomorphism $C\cong A_1\times_CA_2$. That isomorphism needs distinct kernels, which is why claws and inner vertices are where the lemma bites.
* **What is not proved here.** The exact lists in Cor. 5.7 for additive reduction rest on the computer-assisted tables of [7] (and on our census below $500000$), not on a proof in this paper.

## 9. Limitations

1. Cor. 5.7 is unconditional only for classes semistable at the isogeny primes; for additive reduction we rely on [7] (computer-assisted) and the census.
2. The census stops at $N<500000$, the range of Cremona's database. The numerical comparison is floating point (not interval arithmetic), but all labels and ratios are exact rational computations, and the numerics serve only as an independent check.
3. We did not address effectivity ([1, Thm. 2.11, Thm. 3.3(2)]). An effective $\varepsilon$ would need explicit lower bounds for linear forms in elliptic logarithms, which we did not attempt.
4. For rank $\ge1$, BSD tuplets also require equal regulators, which we did not compute. Our tuplet statistics are restricted to rank 0.
5. The overlap check was done by searching for the obvious keywords and reading [1], [2], [7]. We cannot exclude that some local statements (e.g. Prop. 3.5, Thm. 5.6(1)) appear elsewhere.

## References

[1] A. Shiga, *When the BSD real period remembers elliptic curves over Q*, arXiv:2610.06015 (2026).
[2] T. Dokchitser, V. Dokchitser, *Local invariants of isogenous elliptic curves*, Trans. Amer. Math. Soc. 367 (2015), no. 6, 4339–4358.
[3] G. Stevens, *Stickelberger elements and modular parametrizations of elliptic curves*, Invent. Math. 98 (1989), 75–106.
[4] G. Chiloyan, Á. Lozano-Robledo, *A classification of isogeny-torsion graphs of Q-isogeny classes of elliptic curves*, Trans. London Math. Soc. 8 (2021), no. 1, 1–34.
[5] M. A. Kenku, *On the number of Q-isomorphism classes of elliptic curves in each Q-isogeny class*, J. Number Theory 15 (1982), 199–202.
[6] V. Pal, *Periods of quadratic twists of elliptic curves* (with an appendix by A. Agashe), Proc. Amer. Math. Soc. 140 (2012), no. 5, 1513–1525.
[7] E. González-Jiménez, J.-C. Lario, *Faltings elliptic curves in twisted Q-isogeny classes*, arXiv:2509.23283 (2025); supplementary material (tables "Faltings_types.pdf"), GitHub repository joanclario/Faltings-Elliptic-Curves-over-Q.
[8] S. Bosch, W. Lütkebohmert, M. Raynaud, *Néron Models*, Ergebnisse der Mathematik 21, Springer, 1990.
[9] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer, 2009.
[10] J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, GTM 151, Springer, 1994.
[11] J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. 15 (1972), 259–331.
[12] J. E. Cremona, *Elliptic curve data* (ecdata), https://github.com/JohnCremona/ecdata; and *Algorithms for Modular Elliptic Curves*, 2nd ed., Cambridge University Press, 1997.
[13] The PARI Group, *PARI/GP*, version 2.19.1 (used through cypari2).
[14] A. Shiga, *Infinitely many pairs of non-isomorphic elliptic curves sharing the same BSD invariants*, arXiv:2507.18574 (2025).
[15] J. Vélu, *Isogénies entre courbes elliptiques*, C. R. Acad. Sci. Paris Sér. A 273 (1971), 238–241.
[16] P. Deligne, *Preuve des conjectures de Tate et de Shafarevitch (d'après G. Faltings)*, Séminaire Bourbaki exp. 616, Astérisque 121–122 (1985), 25–41.
[17] J. W. S. Cassels, *Arithmetic on curves of genus 1. VIII. On conjectures of Birch and Swinnerton-Dyer*, J. reine angew. Math. 217 (1965), 180–199.
