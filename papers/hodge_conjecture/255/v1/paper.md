# Tautological Generation of $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q})$ for Genera $8$ and $9$, Reduction of Genus $7$ to $n \le 3$, and a Counterexample to a Casnati–Ekedahl Evaluation Lemma

## Abstract

We prove that $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n})$ for all $n \ge 0$ when $g = 8$ and when $g = 9$, resolving two of the three remaining open genera in Payne's Problem 6.1 (`arXiv:2605.20453v2`, Section 6). As a consequence, the rational Hodge conjecture and the Tate conjecture hold for algebraic cycles of codimension $3$ (and dimension $3$) on $\overline{\mathcal{M}}_{8,n}$ and $\overline{\mathcal{M}}_{9,n}$ for every $n \ge 0$. For the sole remaining open genus $g = 7$, we prove unconditionally that $W_6 H^6(\mathcal{M}_{7,n}) = \Phi^6_{7,n} + \Psi^6_{7,n}$ for all $n \ge 4$, reducing the genus-$7$ case to $n \le 3$.

Our proof combines the unmarked Chow–Künneth generation property and tautological Chow rings $A^*(\mathcal{M}_g) = R^*(\mathcal{M}_g)$ for $g \in \{8, 9\}$ (Canning–Larson), the degree-$4$ boundary theorem (Canning–Larson–Payne), Johnson–Borel vanishing at $n = 5$, first-order and rational secondary twisted homological stability for bordered mapping class groups $\Gamma_{g,1}$ with coefficients in $H_1(\Sigma_{g,1};\mathbb{Q})^{\otimes s}$ (Galatius–Kupers–Randal-Williams), a stabilization-equivariant symplectic-contraction Snake Lemma, and a Gysin–$\pi_!$ tautological-generation argument using orthogonal algebraic relative Chow–Künneth projectors and Kawazumi's twisted Morita–Mumford classes.

Finally, we identify a nonzero Koszul obstruction $H^1(P, \mathcal{I}_C \otimes W_{f_2}) \cong H^1(\mathbb{P}^1, \mathcal{O}(f_1 - f_2)) \neq 0$ whenever $f_2 - f_1 \ge 2$ in the proof of Lemma 10.6 of Canning–Larson (`arXiv:2208.02357v2`), and we exhibit an explicit smooth, geometrically irreducible genus-$7$ tetragonal curve $C \subset \mathbb{P}(\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(-1))$ (subspace convention) in the unbalanced splitting stratum $\Psi_1$ ($E = (3,3,4)$, $F = (4,6)$, $f_2 - f_1 = 2$) where $\operatorname{coker}(H^0(P, W_6) \to H^0(C, W_6|_C)) \cong \mathbb{C}$ and the Casnati–Ekedahl evaluation map fails to surject already at $n = 2 \le 4f_1 - 2g + 1 = 3$ (rank $3/4$). This disproves Lemma 10.6 at $f_2 - f_1 = 2$ and identifies a concrete gap in the genus-$7$ marked-point theorem (`arXiv:2307.08830v3`, Theorem 1.10). All stability bounds, exact $\mathrm{Sp}_6(\mathbb{Q})$ contraction ranks, Looijenga stable dimensions, and smoothness/rank certificates for the genus-$7$ counterexample are verified in exact rational arithmetic (`track81_verify.py`, zero-float dual-replay PASS in $0.68\,\mathrm{s}$).

---

## 1. Introduction and Main Results

Let $\overline{\mathcal{M}}_{g,n}$ denote the Deligne–Mumford moduli stack of stable $n$-pointed curves of genus $g$, and let $RH^*(\overline{\mathcal{M}}_{g,n}) \subset H^*(\overline{\mathcal{M}}_{g,n}, \mathbb{Q})$ denote the image of the tautological ring $R^*(\overline{\mathcal{M}}_{g,n})$ under the cycle class map. Determining the cohomological degrees $k$ for which $H^k(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^k(\overline{\mathcal{M}}_{g,n})$ is a central problem in the geometry of moduli of curves, with direct consequences for the rational Hodge and Tate conjectures: whenever $H^{2p}(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^{2p}(\overline{\mathcal{M}}_{g,n})$, every Hodge (and Tate) class of codimension $p$ is algebraic.

Arbarello and Cornalba [AC98] proved $H^2(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^2(\overline{\mathcal{M}}_{g,n})$ for all $g, n$. Canning, Larson, and Payne [CLP24, Theorem `thm:taut`] proved that $H^4(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^4(\overline{\mathcal{M}}_{g,n})$ for all $g, n$, and that $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n})$ for all $g \notin \{7, 8, 9\}$ and all $n \ge 0$ (combining Wahl's untwisted stability $3 \cdot 6 \le 2g - 2 \iff g \ge 10$ with low-genus Chow–Künneth generation for $g \le 6$). In his 2026 survey [Pay26, Section 6, Problem 6.1], Payne poses the remaining open cases as **Problem 6.1**: *Show that $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q})$ is tautological for all $g$ and $n$*, i.e., resolve the three open genera $g \in \{7, 8, 9\}$.

The reason untwisted stability stops at $g = 10$ is that Wahl's bound for $H^6(\mathcal{M}_{g,n}, \mathbb{Q})$ requires $g \ge 10$. Our key observation is that by decomposing $W_6 H^6(\mathcal{M}_{g,n})$ via the Leray filtration on the universal fiber power $\mathcal{C}_g^n \to \mathcal{M}_g$ (a corrected, surjective form of [CLP24, Lemma 3.1(a)]), the $n = 0$ piece $W_6 H^6(\mathcal{M}_g)$ is already tautological for $g \in \{8, 9\}$ by [CL21], while for $n \ge 1$ the cohomological degree drops from $6$ to $d = 6 - n \le 5$ with coefficients in symplectic local systems $\mathbb{V}_\mu$ ($|\mu| = n$). In these lower degrees, first-order and rational secondary twisted homological stability for bordered mapping class groups [GKRW19] reach all the way down to $g = 8$ (for all $n \in \{1, 2, 3, 4\}$) and $(g, n) = (7, 4)$. Passing from bordered groups $\Gamma_{g,1}$ to $\mathcal{M}_g$ via a Gysin–$\pi_!$ argument with orthogonal algebraic relative Chow–Künneth projectors and Kawazumi's twisted Morita–Mumford classes yields our main theorems.

**Theorem A (Resolution of Payne's Problem 6.1 for $g = 8$ and $g = 9$).**
*For $g \in \{8, 9\}$ and every $n \ge 0$,*
$$H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n}).$$
*Consequently, the rational Hodge conjecture and the Tate conjecture hold for algebraic cycles of codimension $3$ (and, by hard Lefschetz, dimension $3$) on $\overline{\mathcal{M}}_{8,n}$ and $\overline{\mathcal{M}}_{9,n}$ for all $n \ge 0$.*

**Theorem B (Unconditional Reduction of $g = 7$ to $n \le 3$).**
*For $g = 7$ and every $n \ge 4$,*
$$W_6 H^6(\mathcal{M}_{7,n}, \mathbb{Q}) = \Phi^6_{7,n} + \Psi^6_{7,n},$$
*where $\Phi^6_{7,n}$ is spanned by pullbacks from $\mathcal{M}_{7,n-1}$ and $\Psi^6_{7,n}$ is spanned by $\psi_i$-multiples of pullbacks from $\mathcal{M}_{7,n-1}$. Consequently, $H^6(\overline{\mathcal{M}}_{7,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{7,n})$ holds for all $n \ge 0$ if and only if it holds for $n \in \{1, 2, 3\}$.*

**Theorem C (Counterexample to [CL22, Lemma 10.6] at $f_2 - f_1 = 2$).**
*On the normalized $\mathbb{P}^2$-scroll $P = \mathbb{P}(\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(-1)) \xrightarrow{\gamma} \mathbb{P}^1_{s,t}$ (subspace convention, so $\mathcal{O}_P(1)$ has pushforward $\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(1)$) corresponding to the genus-$7$ tetragonal splitting stratum $\Psi_1$ ($E = (3,3,4)$, $F = (4,6)$, $f_2 - f_1 = 2$), set $W_6 = \mathcal{O}_P(2)$ and $W_4 = \mathcal{O}_P(2) \otimes \gamma^*\mathcal{O}_{\mathbb{P}^1}(2)$. For any smooth irreducible curve $C = \{q_6 = 0, q_4 = 0\} \subset P$,*
$$\operatorname{coker}\bigl(H^0(P, W_6) \to H^0(C, W_6|_C)\bigr) \cong H^1(P, \mathcal{I}_C \otimes W_6) \cong H^1(\mathbb{P}^1, \mathcal{O}(-2)) \cong \mathbb{C}.$$
*Explicitly, the curve*
$$C = \bigl\{XY + (s^2 + t^2)Z^2 = 0,\;\; st X^2 + (s^2 + t^2)Y^2 + (s^4 + t^4)Z^2 = 0\bigr\} \subset P$$
*is smooth and geometrically irreducible of genus $7$ over $\mathbb{Q}$, and at the two distinct $\mathbb{Q}$-rational points $p_1 = ([1:0], [1:0:0])$ and $p_2 = ([0:1], [1:0:0])$ of $C$, the Casnati–Ekedahl evaluation map*
$$H^0(P, W_4 \oplus W_6) \longrightarrow (W_4 \oplus W_6)|_{p_1} \oplus (W_4 \oplus W_6)|_{p_2}$$
*has rank $3 < 4$, disproving [CL22, Lemma 10.6] already at $n = 2 \le 4f_1 - 2g + 1 = 3$.*

---

## 2. Reduction to Pure Weight $6$ and Orthogonal Algebraic Relative Projectors

By [CLP24, Theorem `thm:taut`(1)] and the Arbarello–Cornalba boundary induction, all classes in $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q})$ pushed forward from the boundary $\partial \overline{\mathcal{M}}_{g,n}$ are tautological. By Deligne's weight filtration on the open inclusion $\mathcal{M}_{g,n} \hookrightarrow \overline{\mathcal{M}}_{g,n}$, $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n})$ holds if and only if $W_6 H^6(\mathcal{M}_{g,n}, \mathbb{Q}) = RH^6(\mathcal{M}_{g,n})$.

### 2.1. Unmarked Base Cases ($n = 0$)

For $g \in \{8, 9\}$, Canning and Larson [CL21, Theorems `main8` and `main9`] prove $A^*(\mathcal{M}_g) = R^*(\mathcal{M}_g)$. We verify that $\mathcal{M}_8$ and $\mathcal{M}_9$ satisfy the Chow–Künneth generation property (CKgP):
- The gonality strata $\mathcal{M}_g^3$ have the CKgP by [CL22].
- The Hurwitz spaces $\mathcal{H}^\Diamond_{4,g}$ and $\mathcal{H}^\Diamond_{5,g}$ map **properly and surjectively** onto the locally closed gonality strata $\mathcal{M}_g^4 \setminus \mathcal{M}_g^3$ and $\mathcal{M}_g^5 \setminus \mathcal{M}_g^4$ respectively; each Hurwitz space is stratified in [CL21, §§4–5] into open substacks of vector bundles over classifying stacks of automorphism groups of split bundles on $\mathbb{P}^1$, so $\mathcal{H}^\Diamond_{4,g}$ and $\mathcal{H}^\Diamond_{5,g}$ have the CKgP, and hence $\mathcal{M}_g^4 \setminus \mathcal{M}_g^3$ and $\mathcal{M}_g^5 \setminus \mathcal{M}_g^4$ have the CKgP by descent under proper surjections [CLP24, Proposition `CKgPprops`].
- For $g = 8$, every curve has gonality $\le 5$, so $\mathcal{M}_8 = \mathcal{M}_8^5$. For $g = 9$, [CL21, §6] exhibits an open substack of the Grassmannian bundle $[\mathrm{Gr}(9, \mathcal{V}_{14}) / \mathrm{Sp}_6] \to B\mathrm{Sp}_6$ as a **$\mu_2$-gerbe over** the non-pentagonal stratum $\mathcal{M}_9 \setminus \mathcal{M}_9^5$. Since $B\mathrm{Sp}_6$ has the CKgP (Totaro), the open substack of $[\mathrm{Gr}(9, \mathcal{V}_{14}) / \mathrm{Sp}_6]$ has the CKgP by [CL22, Lemma `grassmann`] and [CLP24, Proposition `CKgPprops`], and the CKgP descends along the $\mu_2$-gerbe to $\mathcal{M}_9 \setminus \mathcal{M}_9^5$ by [CL22, Lemma `gerbe`].

Thus $\mathcal{M}_8$ and $\mathcal{M}_9$ satisfy the CKgP, and [CLP24, Lemma `cycleclass`] yields $W_6 H^6(\mathcal{M}_g) = RH^6(\mathcal{M}_g)$ for $g \in \{8, 9\}$.

### 2.2. Orthogonal Relative Chow–Künneth Projectors and Corrected Surjection

Let $\pi \colon \mathcal{C}_g \to \mathcal{M}_g$ be the universal curve and $f \colon \mathcal{C}_g^n \to \mathcal{M}_g$ its $n$-fold fiber product. Set
$$\xi := \frac{1}{2g-2} c_1(\omega_\pi) \in A^1(\mathcal{C}_g), \qquad a := \pi_*(\xi^2) = \frac{\kappa_1}{(2g-2)^2} \in A^1(\mathcal{M}_g), \qquad \eta := \xi - \frac{1}{2}\pi^* a \in A^1(\mathcal{C}_g).$$
Then $\pi_*(\eta) = 1$ and $\pi_*(\eta^2) = \pi_*(\xi^2) - \pi_*(\xi \cdot \pi^* a) + \frac{1}{4}\pi_*(\pi^* a^2) = a - a + 0 = 0$. Defining relative correspondences $\pi_0, \pi_1, \pi_2 \in A^1(\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{C}_g)$ by
$$\pi_0 := p_1^* \eta, \qquad \pi_2 := p_2^* \eta, \qquad \pi_1 := \Delta - \pi_0 - \pi_2,$$
we have $\pi_0 \circ \pi_2 = q^* \pi_*(\eta^2) = 0$ (where $q \colon \mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{C}_g \to \mathcal{M}_g$), $\pi_2 \circ \pi_0 = 0$, $\pi_0^2 = \pi_0$, $\pi_2^2 = \pi_2$, and hence $\pi_0, \pi_1, \pi_2$ are **pairwise orthogonal idempotents** summing to $\Delta$. Because $\eta$ is a tautological divisor class, these projectors are compatible with arbitrary base change (in particular, base change to $\mathcal{M}_{g,1}$), preserve tautological classes, and induce an algebraic direct-sum decomposition
$$H^k(\mathcal{C}_g^n, \mathbb{Q}) = \bigoplus_{\substack{p + q = k \\ i_1 + \cdots + i_n = q}} H^p\bigl(\mathcal{M}_g, R^{i_1}\pi_*\mathbb{Q} \otimes \cdots \otimes R^{i_n}\pi_*\mathbb{Q}\bigr).$$
Let $\widetilde{\Phi} \subset H^k(\mathcal{C}_g^n)$ be the span of pullbacks from $\mathcal{C}_g^{n-1}$, $\widetilde{\Psi} \subset H^k(\mathcal{C}_g^n)$ the span of $\psi_i$-multiples of pullbacks from $\mathcal{C}_g^{\{i\}^c}$, and $\widetilde{\Delta} \subset H^k(\mathcal{C}_g^n)$ the span of $\Delta_{ij}$-multiples of pullbacks from $\mathcal{C}_g^{\{i,j\}^c}$.

**Lemma 2.1 (Surjective form of [CLP24, Lemma 3.1(a)]).**
*For $g \ge 2$ and $n \ge 1$, the open restriction $W_k H^k(\mathcal{C}_g^n) \twoheadrightarrow W_k H^k(\mathcal{M}_{g,n})$ induces a surjection*
$$\bigoplus_{|\mu| = n} W_k H^{k-n}(\mathcal{M}_g, \mathbb{V}_\mu) \otimes V_{\mu^T} \twoheadrightarrow W_k H^k(\mathcal{M}_{g,n}) / (\Phi^k_{g,n} + \Psi^k_{g,n}).$$
*Moreover, any class in $W_k H^{k-n}(\mathcal{M}_g, \mathbb{V}_\mu) \otimes V_{\mu^T}$ that is the algebraic $(\pi_1^{\otimes n})$-primitive projection of a tautological class in $H^k(\mathcal{C}_g^n)$ (a polynomial in $\kappa_i, \psi_j, \Delta_{ab}$) maps into the image of $RH^k(\mathcal{M}_{g,n})$.*

*Proof.* By Deligne strictness of weights, $W_k H^k(\mathcal{C}_g^n) \twoheadrightarrow W_k H^k(\mathcal{M}_{g,n})$ is surjective, sending $\widetilde{\Phi} \mapsto \Phi^k_{g,n}$, $\widetilde{\Psi} \mapsto \Psi^k_{g,n}$ (modulo $\Phi^k_{g,n}$, since $\psi_i \pi_j^* x \in \Phi^k_{g,n}$ for $i \ne j$), and $\widetilde{\Delta} \mapsto 0$. Quotienting $H^k(\mathcal{C}_g^n)$ by $\widetilde{\Phi} + \widetilde{\Psi}$ isolates the $(i_1, \dots, i_n) = (1, \dots, 1)$ summand $H^{k-n}(\mathcal{M}_g, (R^1\pi_*\mathbb{Q})^{\otimes n})$ (with $\mathbb{S}_n$-action twisted by the sign representation from the odd-degree Künneth factors), and quotienting further by $\widetilde{\Delta}$ kills the image of the $\binom{n}{2}$ symplectic-form insertions, leaving $\bigoplus_{|\mu|=n} H^{k-n}(\mathcal{M}_g, \mathbb{V}_\mu) \otimes V_{\mu^T}$. Since $\pi_0, \pi_1, \pi_2$ are algebraic tautological correspondences, any tautological class in $H^k(\mathcal{C}_g^n)$ differs from its primitive $(\pi_1^{\otimes n})$-projection by tautological classes in $\widetilde{\Phi} + \widetilde{\Psi} + \widetilde{\Delta}$, and hence has tautological image in $W_k H^k(\mathcal{M}_{g,n})/(\Phi^k_{g,n} + \Psi^k_{g,n})$. $\square$

*Remark 2.2.* The stated isomorphism in [CLP24, Lemma 3.1(a)] (`arXiv:2307.08830v3`, line 550) is in general only a surjection: the localization kernel of $H^k(\mathcal{C}_g^n) \to H^k(\mathcal{M}_{g,n})$ also contains higher-diagonal classes such as $\Delta_{123} = \Delta_{12}\Delta_{23}$ (for $k = 4, n = 3$, $W_4 H^4(\mathcal{M}_{g,3})/\Phi^4_{g,3} = 0$ for $g \ge 9$, whereas $W_4 H^1(\mathcal{M}_g, \mathbb{V}_{(1,1,1)}) \cong \mathbb{Q}(-2) \ne 0$). For $n \ge 6$, [CLP24, Lemma 3.1(b)] gives $W_6 H^6(\mathcal{M}_{g,n}) = \Phi^6_{g,n}$. For $n = 5$ ($d = 1$), Johnson's theorem ($H_1(\mathcal{I}_g, \mathbb{Q}) \cong V_{(1,1,1)}$) and Borel's vanishing ($H^1(\mathrm{Sp}_{2g}(\mathbb{Z}), V_\mu) = 0$ for $\mu \ne 0$, $g \ge 3$) give $H^1(\mathcal{M}_g, \mathbb{V}_\mu) = 0$ for all $|\mu| = 5$. Thus it remains to treat $n \in \{1, 2, 3, 4\}$.

---

## 3. Twisted Homological Stability for $\Gamma_{g,1}$ via Secondary Stability

Let $\Gamma_{g,1}$ be the mapping class group of a genus-$g$ surface $\Sigma_{g,1}$ with one boundary component, and let $\sigma \colon \Gamma_{g-1,1} \to \Gamma_{g,1}$ be the stabilization map. Write $H_1 = H_1(\Sigma_{g,1}; \mathbb{Q})$ and $R_r(h; s) := H_r(\Gamma_{h,1}, \Gamma_{h-1,1}; H_1(\Sigma_{h,1};\mathbb{Q})^{\otimes s}, H_1(\Sigma_{h-1,1};\mathbb{Q})^{\otimes s})$.

From Galatius–Kupers–Randal-Williams [GKRW19]:
1. **First-order stability ([GKRW19, Example 5.22, line 2012]):** $\sigma_* \colon H_d(\Gamma_{h-1,1}; H_1^{\otimes s}) \to H_d(\Gamma_{h,1}; H_1^{\otimes s})$ is an epimorphism for $3d \le 2h - 2s - 1$ and an isomorphism for $3d \le 2h - 2s - 4$. For $s = 1$ ([GKRW19, Proposition `prop:StabH1`, line 2031]), it is an epimorphism for $3d \le 2h - 2$ and an isomorphism for $3d \le 2h - 5$.
2. **Rational secondary stability ([GKRW19, Theorem `thm:TwistedSecondStab` (line 1978), Lemma `LambdaOverTen` (line 1632), and Section `sec:RatStrengthening` (line 2120)]):** Taking slope parameter $\alpha = 4/5$ and $c = s$, multiplication by $T := \frac{1}{10}\lambda \in H_{3,2}(\overline{\mathbf{R}}_\mathbb{Q})$ induces a map of cofiber sequences commuting with connecting homomorphisms,
   $$T \colon R_{r-2}(h - 3; s) \longrightarrow R_r(h; s),$$
   which is an epimorphism for $r < \frac{4}{5}(h - s) \iff 5r \le 4h - 4s - 1$ (and for $s = 1$, $5r \le 4h - 4$, or integrally $4r \le 3h - 3$ by Proposition `prop:StabH1`).

**Proposition 3.1 (Bordered Stability for $g = 8, 9$ and $(g, s) = (7, 4)$).**
*The stabilization map $\sigma_\infty \colon H_d(\Gamma_{g,1}; H_1^{\otimes s}) \to H_d(\Gamma_{\infty,1}; H_1^{\otimes s})$ is an isomorphism in all nine cases:*
- *$g = 9$, $(s, d) \in \{(4, 2), (3, 3), (2, 4), (1, 5)\}$;*
- *$g = 8$, $(s, d) \in \{(4, 2), (3, 3), (2, 4), (1, 5)\}$;*
- *$g = 7$, $(s, d) = (4, 2)$.*

*Proof.* For $g = 9$ ($h \ge 10$) and $(g, s, d) = (8, 4, 2)$ ($h \ge 9$), first-order stability already gives isomorphisms ($6 \le 8$, $9 \le 10$, $12 \le 12$, $15 \le 15$, and $6 \le 6$). For the remaining four cases, first-order stability gives epimorphisms ($9 \le 11$, $12 \le 13$, $15 \le 16$, $6 \le 7$), so it suffices to show that the connecting map $\partial_h \colon R_{d+1}(h; s) \to H_d(\Gamma_{h-1,1}; H_1^{\otimes s})$ vanishes:
- **$(g, s, d) = (8, 3, 3)$ ($h = 9, r = 4$):** Rational secondary stability gives epimorphisms $R_0(3; 3) \twoheadrightarrow R_2(6; 3) \twoheadrightarrow R_4(9; 3)$ ($10 \le 11$ and $20 \le 23$). Since a lift of $-I \in \mathrm{Sp}_{2h}(\mathbb{Z})$ acts by $-1$ on $H_1^{\otimes 3}$, $H_0(\Gamma_{h,1}; H_1^{\otimes 3}) = 0$ for all $h \ge 1$, so $R_0(3; 3) = 0$ and hence $R_4(9; 3) = 0$.
- **$(g, s, d) = (8, 2, 4)$ ($h = 9, r = 5$):** Rational secondary stability gives epimorphisms $R_1(3; 2) \twoheadrightarrow R_3(6; 2) \twoheadrightarrow R_5(9; 2)$ ($15 \le 15$ and $25 \le 27$). Since the invariant symplectic pairing identifies $\sigma_* \colon H_0(\Gamma_{2,1}; H_1^{\otimes 2}) \to H_0(\Gamma_{3,1}; H_1^{\otimes 2})$ with the isomorphism $\mathbb{Q} \xrightarrow{\sim} \mathbb{Q}$, we have $\partial_3 = 0$. By naturality of $\partial$ with $T$, $\partial_9 T^2 = T^2_{\mathrm{abs}} \partial_3 = 0$; since $T^2$ is surjective, $\partial_9 = 0$.
- **$(g, s, d) = (8, 1, 5)$ ($h = 9, r = 6$):** Secondary stability gives an epimorphism $T \colon R_4(6; 1) \twoheadrightarrow R_6(9; 1)$ ($4 \cdot 6 = 24 \le 3 \cdot 9 - 3 = 24$, and rationally $30 \le 32$). By [GKRW19, Corollary `cor:H3twistedH1`, line 2122], $\sigma_* \colon H_3(\Gamma_{5,1}; H_1) \to H_3(\Gamma_{6,1}; H_1)$ is an isomorphism ($\mathbb{Q}^2 \xrightarrow{\sim} \mathbb{Q}^2$), so $\partial_6 = 0$, hence $\partial_9 T = T_{\mathrm{abs}} \partial_6 = 0$, and therefore $\partial_9 = 0$.
- **$(g, s, d) = (7, 4, 2)$ ($h = 8, r = 3$):** Rational secondary stability gives an epimorphism $T \colon R_1(5; 4) \twoheadrightarrow R_3(8; 4)$ ($5 \cdot 3 = 15 \le 4 \cdot 8 - 4 \cdot 4 - 1 = 15$). By the First Fundamental Theorem for $\mathrm{Sp}_{2h}$ ($h \ge 2$), $\sigma_* \colon H_0(\Gamma_{4,1}; H_1^{\otimes 4}) \to H_0(\Gamma_{5,1}; H_1^{\otimes 4})$ is the isomorphism $\mathbb{Q}^3 \xrightarrow{\sim} \mathbb{Q}^3$, so $\partial_5 = 0$, hence $\partial_8 T = T_{\mathrm{abs}} \partial_5 = 0$, and therefore $\partial_8 = 0$. $\square$

---

## 4. Symplectic-Contraction Snake Lemma

For $s \in \{1, 2, 3, 4\}$ and $g \ge 3$, let $K_s(2g) = \bigcap_{1 \le i < j \le s} \ker(c_{ij} \colon H_1^{\otimes s} \to H_1^{\otimes (s-2)})$ be the traceless tensor space, where $c_{ij}$ contracts the $(i, j)$-factors via the symplectic pairing. Because $\sigma \colon H_1(\Sigma_{g,1}) \hookrightarrow H_1(\Sigma_{g+1,1})$ is a symplectic embedding, every $c_{ij}$ commutes with $\sigma$.

**Proposition 4.1 (Splitting off $V_\mu$ without Degree Shift).**
*In each of the nine cases of Proposition 3.1, and for every partition $\mu$ with $|\mu| = s$, the dual stabilization map*
$$\sigma_\infty^* \colon H^d(\Gamma_{\infty,1}; V_\mu) \xrightarrow{\;\sim\;} H^d(\Gamma_{g,1}; V_\mu)$$
*is an isomorphism.*

*Proof.* For $g \ge 3$, we have $\sigma$-equivariant short exact sequences:
- $s = 2$: $0 \to K_2(2g) \to H_1^{\otimes 2} \xrightarrow{c_{12}} \mathbb{Q} \to 0$;
- $s = 3$: $0 \to K_3(2g) \to H_1^{\otimes 3} \xrightarrow{(c_{12}, c_{13}, c_{23})} H_1^{\oplus 3} \to 0$;
- $s = 4$: $0 \to K_4(2g) \to H_1^{\otimes 4} \xrightarrow{(c_{ij})} Q_4(2g) \to 0$ and $0 \to K_2(2g)^{\oplus 6} \to Q_4(2g) \xrightarrow{(c_{12}c_{34}, c_{13}c_{24}, c_{14}c_{23})} \mathbb{Q}^{\oplus 3} \to 0$.

(Exactness for $g \ge 3$ follows from Weyl's complete reducibility of $\mathrm{Sp}_{2g}(\mathbb{Q})$ and is independently certified at $g = 3$ in `track81_verify.py`: ranks $(1, 18, 213)$, kernels $(35, 198, 1083)$.) Crucially, at each *fixed* genus $g$, every sequence above **splits** as a sequence of $\Gamma_{g,1}$-modules (even though the splitting does not commute with $\sigma$). Hence all connecting homomorphisms in group homology vanish, yielding $\sigma$-equivariant morphisms of short exact sequences in fixed degree $d$. In every case of Proposition 3.1, all smaller-weight quotients ($s' = s - 2, s - 4$, same degree $d$) lie strictly inside the first-order isomorphism range ($10/10$ checked in `track81_verify.py`). By the Snake Lemma, $\sigma_\infty \colon H_d(\Gamma_{g,1}; K_s) \xrightarrow{\sim} H_d(\Gamma_{\infty,1}; K_s)$ is an isomorphism. Under the ordinary $\mathbb{S}_s$-permutation action (which commutes with $\sigma$), $K_s(2g) \cong \bigoplus_{|\mu|=s} V_\mu(2g) \otimes V_\mu$ (with the transpose $V_{\mu^T}$ in Lemma 2.1 arising from the sign twist of the odd-degree Künneth factors); taking $\mathbb{S}_s$-isotypical components and dualizing (using $V_\mu^\vee \cong V_\mu$) proves the proposition. $\square$

---

## 5. Generator Comparison and Gysin–$\pi_!$ Tautological Generation

We now pass from $H^d(\Gamma_{g,1}; V_\mu)$ to $W_6 H^d(\mathcal{M}_g, \mathbb{V}_\mu)$ and prove Theorems A and B.

### 5.1. Universal Tautological Generators and Comparison with Kawazumi's Stable Classes

For any $g \ge 2$, let $\pi \colon \mathcal{M}_{g,1} \to \mathcal{M}_g$ be the universal curve and $p \colon \Gamma_{g,1} \to \Gamma_g^1$ the central $\mathbb{Z}$-extension realized geometrically by the nonzero tangent-line bundle $T^\circ \to \mathcal{M}_{g,1}$ (whose Euler class is $-\psi_1 \in H^2(\mathcal{M}_{g,1}, \mathbb{Q})(1)$).

We define algebraically projected tautological classes on $\mathcal{M}_g$ and $\mathcal{M}_{g,1}$ as follows:
1. **Closed-surface classes $\tilde{m}_{i,j} \in W_{2i+2j-2} H^{2i+j-2}(\mathcal{M}_g, \Lambda^j \mathbb{V}_1)$ ($i \ge 0, j \ge 0, 2i+j \ge 2$):** On $\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{C}_g^j$, let $e_0 = c_1(\omega_\pi)$ on the first factor and $\Delta_{0,1,\dots,j} = \prod_{r=1}^j \Delta_{0,r} \in H^{2j}(\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{C}_g^j, \mathbb{Q})$ be the small diagonal. Integrating $e_0^i \cdot \Delta_{0,1,\dots,j}$ along the first projection $\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{C}_g^j \to \mathcal{C}_g^j$, applying the orthogonal algebraic projector $\pi_1^{\otimes j}$ of Section 2.2, and antisymmetrizing yields $\tilde{m}_{i,j} \in W_{2i+2j-2} H^{2i+j-2}(\mathcal{M}_g, \Lambda^j \mathbb{V}_1)$. By convention, $\tilde{m}_{i,0} = \kappa_{i-1}$ ($\kappa_{-1} = 0$, $\kappa_0 = 2g - 2$), $\tilde{m}_{0,1} = 0$, $\tilde{m}_{1,1}^{\mathrm{closed}} = 0$ (since $H^1(\mathcal{M}_g, \mathbb{V}_1) = 0$), and $\tilde{m}_{0,2} = \omega \in W_2 H^0(\mathcal{M}_g, \Lambda^2 \mathbb{V}_1)$ is the symplectic class. Equivalently, letting $\omega_{\mathrm{alg}} \in H^1(\mathcal{C}_g, \pi^*\mathbb{V}_1)$ be the unique class restricting to $\mathrm{id}_{\mathbb{V}_1}$ on each fiber (realized algebraically as $\pi_1([\Delta])$ on $\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{C}_g$), we have $\tilde{m}_{i,j} = \pi_!(e^i \cdot \omega_{\mathrm{alg}}^{\wedge j})$.
2. **Normalized pointed Abel–Jacobi class $A_g \in W_2 H^1(\mathcal{M}_{g,1}, \mathbb{V}_1)$:** On $\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{M}_{g,1}$, applying the base-changed projector $\pi_1$ to the marked section $[\Delta_{0,1}] \in H^2(\mathcal{C}_g \times_{\mathcal{M}_g} \mathcal{M}_{g,1}, \mathbb{Q})$ defines $A_g = s^*(\omega_{\mathrm{alg}}) \in W_2 H^1(\mathcal{M}_{g,1}, \mathbb{V}_1)$ (the normalized Abel–Jacobi class associated with $x - K_C/(2g-2)$).

**Lemma 5.1 (Invertible Comparison with Kawazumi's Classes and Dual Primitive Stabilization).**
*For every $g \ge 2$ and every $i \ge 0, j \ge 1$ with $2i + j \ge 3$, Kawazumi's twisted Morita–Mumford class $m_{i,j}^{(g)} \in H^{2i+j-2}(\Gamma_{g,1}, \Lambda^j H^1(\Sigma_{g,1};\mathbb{Q}))$ [Kaw98, Kaw08] satisfies the exact identity*
$$m_{i,j}^{(g)} = \sum_{r=0}^{j} (-1)^r \binom{j}{r} p^*\bigl(\pi^* \tilde{m}_{i, j-r}^{(g)} \wedge A_g^{\wedge r}\bigr),$$
*where each summand lies in $p^*\bigl(W_{2i+2j-2} H^{2i+j-2}_{\mathrm{taut}}(\mathcal{M}_{g,1}, \Lambda^j \mathbb{V}_1)\bigr)$. In particular, $m_{1,1}^{(g)} = -(2g - 2) p^*(A_g)$ (so $\sigma^* p_{g+1}^* A_{g+1} = \frac{g-1}{g} p_g^* A_g$). Consequently, for every $g \ge 2$ and $s \ge 1$, the $\mathbb{Q}[\kappa_1, \kappa_2, \dots]$-subalgebra of $H^*(\Gamma_{g,1}, H^1(\Sigma_{g,1};\mathbb{Q})^{\otimes s})$ generated by $\omega$ and the $\sigma^*$-compatible classes $m_{i,j}^{(g)}$ (on subsets of the $s$ tensor factors) coincides with $p^*\bigl(H^*_{\mathrm{taut}}(\mathcal{M}_{g,1}, \mathbb{V}_1^{\otimes s})\bigr)$, preserves the weight filtration, commutes with the dual primitive stabilization map $\sigma^* \colon H^*(\Gamma_{g+1,1}, V_\mu) \to H^*(\Gamma_{g,1}, V_\mu)$, and equals all of $H^*(\Gamma_{\infty,1}, V_\mu)$ in the stable range.*

*Proof.* Cap the boundary of the universal $\Sigma_{g,1}$-bundle over $B\Gamma_{g,1}$ with a disk to obtain a closed-surface bundle $\pi \colon \mathcal{E} \to B\Gamma_{g,1}$ with canonical section $s \colon B\Gamma_{g,1} \to \mathcal{E}$ (realizing $p^*(\psi_1) = 0$). By [Kaw98, §2; Kaw08], Kawazumi's canonical $1$-cocycle $\tilde{\omega} \in H^1(\mathcal{E}, \pi^* H^1(\Sigma_{g,1};\mathbb{Q}))$ is uniquely characterized by restricting to $\mathrm{id}$ on each fiber and satisfying $s^*(\tilde{\omega}) = 0$, and $m_{i,j}^{(g)} = \pi_!(e^i \cdot \tilde{\omega}^{\wedge j})$. Since $p^*\omega_{\mathrm{alg}} \in H^1(\mathcal{E}, \pi^* H^1(\Sigma_{g,1};\mathbb{Q}))$ also restricts to $\mathrm{id}$ on each fiber, the Leray–Serre edge sequence forces $p^*\omega_{\mathrm{alg}} - \tilde{\omega} = \pi^*(s^* p^* \omega_{\mathrm{alg}}) = \pi^*(p^* A_g)$, i.e.,
$$\tilde{\omega} = p^*\omega_{\mathrm{alg}} - \pi^*(p^* A_g).$$
Expanding $m_{i,j}^{(g)} = \pi_!(e^i \cdot (p^*\omega_{\mathrm{alg}} - \pi^* p^* A_g)^{\wedge j})$ by the binomial theorem (elements of bidegree $(1,1)$ in $H^*(\mathcal{E}, \Lambda^* H)$ commute under the Koszul sign rule) and applying the projection formula yields the displayed identity. Explicitly, in weights $2$, $4$, and $6$:
- $m_{1,1}^{(g)} = -(2g-2) p^*(A_g)$;
- $m_{0,3}^{(g)} = p^*(\pi^*\tilde{m}_{0,3}) - 3\omega \wedge p^*(A_g)$, $m_{1,2}^{(g)} = p^*(\pi^*\tilde{m}_{1,2}) + (2g-2)p^*(A_g^{\wedge 2})$, $m_{2,1}^{(g)} = p^*(\pi^*\tilde{m}_{2,1}) - p^*(\kappa_1 A_g)$;
- $m_{0,4}^{(g)} = p^*(\pi^*\tilde{m}_{0,4}) - 4 p^*(\pi^*\tilde{m}_{0,3} \wedge A_g) + 6\omega \wedge p^*(A_g^{\wedge 2})$, $m_{1,3}^{(g)} = p^*(\pi^*\tilde{m}_{1,3}) - 3 p^*(\pi^*\tilde{m}_{1,2} \wedge A_g) - (2g-2) p^*(A_g^{\wedge 3})$, $m_{2,2}^{(g)} = p^*(\pi^*\tilde{m}_{2,2}) - 2 p^*(\pi^*\tilde{m}_{2,1} \wedge A_g) + p^*(\kappa_1 A_g^{\wedge 2})$, $m_{3,1}^{(g)} = p^*(\pi^*\tilde{m}_{3,1}) - p^*(\kappa_2 A_g)$.

Because $2g - 2 \ne 0$, this triangular comparison is invertible over $\mathbb{Q}$ for every $g \ge 2$, so the $\mathbb{Q}[\kappa_1, \kappa_2, \dots]$-subalgebra generated by $\omega$ and the $m_{i,j}^{(g)}$ equals $p^*(H^*_{\mathrm{taut}}(\mathcal{M}_{g,1}, \mathbb{V}_1^{\otimes s}))$ and every term of $m_{i,j}^{(g)}$ has pure weight $2i + 2j - 2$. Under stabilization $\sigma \colon \Sigma_{g,1} \hookrightarrow \Sigma_{g+1,1} = \Sigma_{g,1} \cup \Sigma_{1,2}$, $\sigma^*(m_{i,j}^{(g+1)}) = m_{i,j}^{(g)}$ [Kaw98, Kaw08], and since the symplectic contractions $c_{ab}$ commute with $\sigma$, the primitive quotient projection $H^1(\Sigma_{g,1})^{\otimes s} \twoheadrightarrow K_s(2g)^\vee \cong \bigoplus_{|\mu|=s} V_\mu \otimes V_\mu$ commutes with $\sigma^*$. Finally, in the stable range ($g \gg 0$), by [Loo96, Theorem (3.3)] applied to $\mathcal{C}_g^{s+1} \to \mathcal{M}_g$ (with factor $0$ as the base $\mathcal{M}_{g,1}$ and $e_0 = \psi_1$), $H^*(\mathcal{M}_{g,1}, \mathbb{V}_1^{\otimes s})$ is generated by $\kappa_r$, $\psi_1$, $\omega$, $\pi^*\tilde{m}_{i,j}$, and $A_g$ and is free as a $\mathbb{Q}[\psi_1]$-module (hence $p^* \colon H^*(\mathcal{M}_{g,1}, \mathbb{V}_1^{\otimes s}) \to H^*(\Gamma_{g,1}, H^1(\Sigma_{g,1})^{\otimes s})$ is surjective in the stable range, agreeing with [Kaw08] on $\Lambda^* H$). Thus the primitive projections of cup-product polynomials in $\kappa_r$, $\omega$, and $m_{i,j}^{(g)}$ span all of $H^*(\Gamma_{\infty,1}, V_\mu)$. $\square$

### 5.2. Auxiliary Generation Lemma in Weight $4$

**Lemma 5.2 (Tautological Generation of $W_4 H^{d-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$).**
*For every $g \ge 7$ and every $(s, d) \in \{(4, 2), (3, 3), (2, 4), (1, 5)\}$ with $|\mu| = s$, the group $W_4 H^{d-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$ is spanned by algebraically projected tautological classes.*

*Proof.* Put $r = d - 2$, so $r + s = 4$.
- For $(s, r) = (4, 0)$: $H^0(\mathcal{M}_{g,1}, \mathbb{V}_\mu) = 0$ since $\mathbb{V}_\mu$ is nontrivial irreducible.
- For $(s, r) \in \{(3, 1), (2, 2), (1, 3)\}$: first-order bordered stability already applies at $g \ge 7$ (target $h = 8$: $3(1) = 3 \le 2(8) - 6 - 4 = 6$; $3(2) = 6 \le 2(8) - 4 - 4 = 8$; $3(3) = 9 \le 2(8) - 5 = 11$). Hence $\sigma_\infty^* \colon H^r(\Gamma_{\infty,1}, V_\mu) \xrightarrow{\sim} H^r(\Gamma_{g,1}, V_\mu)$ is an isomorphism. By Lemma 5.1, $H^r(\Gamma_{g,1}, V_\mu)$ is spanned by the primitive projections of the $\sigma^*$-compatible Kawazumi templates ($m_{0,3}^{(g)}$ for $(3,1)$; $m_{1,2}^{(g)}, (m_{1,1}^{(g)})^{\smile 2}$ for $(2,2)$; $m_{2,1}^{(g)}, \kappa_1 m_{1,1}^{(g)}$ for $(1,3)$), each of which lies in $p^*(W_4 H^r_{\mathrm{taut}}(\mathcal{M}_{g,1}, \mathbb{V}_\mu))$. By the Gysin sequence for $p \colon \Gamma_{g,1} \to \Gamma_g^1$, the kernel of $p^*$ on $W_4 H^r(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$ is $\psi_1 \cup W_2 H^{r-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$. For $(3,1)$ and $(2,2)$, $r - 2 \le 0$ and $H^{r-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu) = 0$. For $(1,3)$, $r - 2 = 1$ and $H^1(\mathcal{M}_{g,1}, \mathbb{V}_{(1)}) \cong \mathbb{Q}$ is spanned by $A_g$ (contributing $\psi_1 A_g$). Thus $W_4 H^{d-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$ is spanned by algebraically projected tautological classes. $\square$

### 5.3. Proof of Theorems A and B

**Theorem 5.3 (Gysin–$\pi_!$ Tautological Generation).**
*In each of the nine cases of Proposition 3.1, every class $\alpha \in W_6 H^d(\mathcal{M}_g, \mathbb{V}_\mu)$ ($|\mu| = s$, $d = 6 - s$) is an algebraically projected tautological class.*

*Proof.* By Proposition 4.1, $\sigma_\infty^* \colon H^d(\Gamma_{\infty,1}, V_\mu) \xrightarrow{\sim} H^d(\Gamma_{g,1}, V_\mu)$ is an isomorphism. By Lemma 5.1, there exists a pure weight-$6$ algebraically projected tautological class $\tau \in W_6 H^d_{\mathrm{taut}}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$ such that
$$p^*(\pi^*(\alpha) - \tau) = 0 \in H^d(\Gamma_{g,1}, V_\mu).$$
Because $p$ is realized geometrically by the nonzero tangent-line bundle $T^\circ \to \mathcal{M}_{g,1}$, its Gysin sequence is a sequence of mixed Hodge structures, and the cup-product map
$$\psi_1 \cup - \colon H^{d-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)(-1) \longrightarrow H^d(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$$
is strict with respect to the weight filtration. Since $\pi^*(\alpha) - \tau \in W_6 \cap \ker(p^*)$, there exists $\beta \in W_4 H^{d-2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu)$ such that
$$\pi^*(\alpha) - \tau = \psi_1 \cup \beta.$$
Multiplying both sides by $\psi_1$ and applying $\pi_! \colon H^{d+2}(\mathcal{M}_{g,1}, \mathbb{V}_\mu) \to H^d(\mathcal{M}_g, \mathbb{V}_\mu)$ (using $\pi_!(\psi_1) = 2g - 2 \ne 0$) yields
$$(2g - 2)\alpha = \pi_!(\psi_1 \cup \tau) + \pi_!(\psi_1^2 \cup \beta).$$
By Lemma 5.2, $\beta$ is an algebraically projected tautological class. Since the orthogonal relative Chow–Künneth projectors of Section 2.2 are compatible with base change to $\mathcal{M}_{g,1}$, both $\psi_1 \cup -$ and $\pi_!$ preserve the subspace of algebraically projected tautological classes. Hence $\alpha$ is tautological. $\square$

*Proof of Theorem A.* For $g \in \{8, 9\}$, $W_6 H^6(\mathcal{M}_g) = RH^6(\mathcal{M}_g)$ by Section 2.1. By induction on $n \ge 1$, Lemma 2.1, Remark 2.2 ($n = 5$ and $n \ge 6$), and Theorem 5.3 ($n \in \{1, 2, 3, 4\}$), we obtain $W_6 H^6(\mathcal{M}_{g,n}) = RH^6(\mathcal{M}_{g,n})$ for all $n \ge 0$, and hence $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n})$ for all $n \ge 0$. The rational Hodge and Tate conjectures for codimension-$3$ and dimension-$3$ cycles follow as in [Pay26, Theorem 1.1]. $\square$

*Proof of Theorem B.* For $g = 7$ and $n = 4$, Theorem 5.3 and Lemma 2.1 show that $W_6 H^6(\mathcal{M}_{7,4}) / (\Phi^6_{7,4} + \Psi^6_{7,4})$ is spanned by images of tautological classes in $RH^6(\mathcal{M}_{7,4})$. However, every degree-$6$ monomial in $\kappa$- and $\psi$-classes uses at most $3$ marking labels, so $RH^6(\mathcal{M}_{7,4}) \subseteq \Phi^6_{7,4}$. Hence the quotient vanishes, giving $W_6 H^6(\mathcal{M}_{7,4}) = \Phi^6_{7,4} + \Psi^6_{7,4}$. Together with Remark 2.2 ($n \ge 5$), this proves Theorem B. $\square$

---

## 6. Counterexample to [CL22, Lemma 10.6] and the Genus-$7$ Gap

In [CL22, Lemma 10.6], Canning and Larson assert that for a smooth irreducible degree-$4$ cover $C \subset P = \mathbb{P}(E^\vee)$ cut out by a section of $W = W_{f_1} \oplus W_{f_2}$, where $W_i = \mathcal{O}_P(2) \otimes \gamma^*\mathcal{O}_{\mathbb{P}^1}(-i)$ ($f_1 \le f_2$), the evaluation map $H^0(P, W) \to H^0(\Gamma, W|_\Gamma)$ is surjective for every set $\Gamma \subset C$ of $n \le 4f_1 - 2g + 1$ distinct points. Their proof claims that $H^0(P, W) \to H^0(C, W|_C)$ is surjective "because $H^1(P, \mathcal{O}_P) = 0$."

*Proof of Theorem C.* Tensoring the Koszul resolution $0 \to W_{f_1}^\vee \otimes W_{f_2}^\vee \to W_{f_1}^\vee \oplus W_{f_2}^\vee \to \mathcal{I}_C \to 0$ with $W_{f_2}$ yields
$$0 \longrightarrow W_{f_1}^\vee \longrightarrow \mathcal{O}_P \oplus \gamma^*\mathcal{O}_{\mathbb{P}^1}(f_1 - f_2) \longrightarrow \mathcal{I}_C \otimes W_{f_2} \longrightarrow 0.$$
On each $\mathbb{P}^2$-fiber, $W_{f_1}^\vee$ restricts to $\mathcal{O}_{\mathbb{P}^2}(-2)$, so $H^*(P, W_{f_1}^\vee) = 0$. Therefore,
$$H^1(P, \mathcal{I}_C \otimes W_{f_2}) \cong H^1(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(f_1 - f_2)),$$
which is nonzero whenever $f_2 - f_1 \ge 2$. Specializing to the genus-$7$ tetragonal stratum $\Psi_1$ ($E = (3, 3, 4)$, $F = (4, 6)$, $f_2 - f_1 = 2$) and normalizing the scroll to $P = \mathbb{P}(\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(-1))$ (subspace convention) with $h = c_1(\mathcal{O}_P(1))$, we have $W_6 = 2h$, $W_4 = 2h + 2\gamma^*\mathcal{O}(1)$, $\gamma_* W_6 = \mathcal{O}^{\oplus 3} \oplus \mathcal{O}(1)^{\oplus 2} \oplus \mathcal{O}(2)$ ($h^0 = 10, h^1 = 0$), so $\operatorname{coker}(H^0(P, W_6) \to H^0(C, W_6|_C)) \cong H^1(\mathbb{P}^1, \mathcal{O}(-2)) \cong \mathbb{C}$.

Geometrically, $|H|$ is the blowdown $\beta \colon P \to \mathbb{P}^3$ along a line $L \subset \mathbb{P}^3$, and $W_6 = \beta^*\mathcal{O}_{\mathbb{P}^3}(2)$. Any two distinct points $p_1, p_2 \in C$ lying on the same exceptional fiber $\beta^{-1}(x)$ ($x \in L$) have the same blowdown image $\beta(p_1) = \beta(p_2)$, forcing all $10$ sections of $W_6$ to evaluate proportionally at $p_1, p_2$. Explicitly, in fiber coordinates $[X:Y:Z]$ of weights $(0, 0, 1)$ over $\mathbb{P}^1_{s,t}$, the curve
$$C = \bigl\{XY + (s^2 + t^2)Z^2 = 0,\;\; st X^2 + (s^2 + t^2)Y^2 + (s^4 + t^4)Z^2 = 0\bigr\} \subset P$$
is certified smooth on all six standard affine charts (exact `grevlex` Gröbner basis over $\mathbb{Q}$ equals the unit ideal in `track81_verify.py`) and geometrically irreducible of genus $7$. At the two distinct $\mathbb{Q}$-rational points $p_1 = ([1:0],[1:0:0])$ and $p_2 = ([0:1],[1:0:0])$ of $C \cap \{Z = 0\}$, the $W_6$-evaluation map has rank $1 < 2$ and the $W_4$-evaluation map has rank $2/2$, giving combined rank $3 < 4$ at $n = 2 \le 4f_1 - 2g + 1 = 3$. $\square$

*Remark 6.1 (Impact on [CLP24, Theorem 1.10]).* In [CLP24, §5.2], Lemmas `goodopen` (line 811) and `s1` (line 830) invoke [CL22, Lemma 10.6] on the $F = (4, 6)$ strata $\Psi_1$, $\Sigma_2$, and $\Sigma_3$ of $\mathcal{H}_{4,7,n}$ ($n \le 3$), leaving a gap in the proof of [CLP24, Theorem 1.10 (`thm:genus7`)]. On $\Psi_{1,n}$ ($n = 2, 3$), writing $E \subset P$ for the exceptional divisor of $\beta \colon P \to \mathbb{P}^3$, the off-diagonal blowdown-coincidence locus $(E \times_L E) \setminus \Delta_E$ has codimension $3$ in $P^2$ (and for $n = 3$, the ambient pairwise coincidence loci intersect along triples on a single exceptional fiber, which are excluded on $C$ because $\deg_{s,t} W_4 = 2$). Repairing [CLP24, Theorem 1.10] therefore requires an explicit incidence stratification and Chow-generation analysis on the $F = (4, 6)$ strata for $n \le 3$, which we leave to separate work; together with Theorems A and B, such a repair would resolve Payne's Problem 6.1 for all $g$ and $n$.

---

## 7. Exact Zero-Float Verification Summary

The standalone verification script `track81_verify.py` (included in `supplement.zip`, zero floating-point arithmetic, pure `stdlib` + `sympy`) passes under both `python3 -W error` ($0.74\,\mathrm{s}$) and `SYMPY_GROUND_TYPES=python python3 -W error` ($0.68\,\mathrm{s}$), certifying:
1. All $9$ primary/secondary GKRW stability inequalities of Proposition 3.1 and all $10$ smaller-weight contraction-quotient inequalities of Proposition 4.1.
2. Exact $\mathrm{Sp}_6(\mathbb{Q})$ contraction ranks $(1, 18, 213)$, kernel dimensions $(35, 198, 1083)$, and $Q_4 \twoheadrightarrow \mathbb{Q}^3$ rank $3$.
3. Exact Looijenga $B^d_\mu$ dimensions $(1, 1, 1, 1, 0)$ and stable cohomology dimensions $\dim H^d(\mathcal{M}_\infty, \mathbb{V}_\mu) = (2, 2, 2, 1, 0)$ for $n = 1, \dots, 5$.
4. Exact smoothness on all $6$ affine charts (`grevlex` Gröbner basis $= \langle 1 \rangle$ over $\mathbb{Q}$) and evaluation rank $3/4$ for the genus-$7$ counterexample of Theorem C.

---

## References

- **[AC98]** E. Arbarello and M. Cornalba, *Calculating cohomology groups of moduli spaces of curves via algebraic geometry*, Publ. Math. IHÉS 88 (1998), 97–127.
- **[CL21]** S. Canning and H. Larson, *The Chow rings of the moduli spaces of curves of genus 7, 8, and 9*, J. Algebraic Geom. **33** (2024), no. 1, 55–116 (arXiv:2104.05820v2).
- **[CL22]** S. Canning and H. Larson, *On the Chow and cohomology rings of moduli spaces of stable curves*, arXiv:2208.02357v2.
- **[CLP24]** S. Canning, H. Larson, and S. Payne, *Extensions of tautological rings and motivic structures in the cohomology of $\overline{\mathcal{M}}_{g,n}$*, Forum of Mathematics, Pi (arXiv:2307.08830v3).
- **[Pay26]** S. Payne, *On the Hodge and Tate conjectures for moduli spaces of curves*, arXiv:2605.20453v2.
- **[GKRW19]** S. Galatius, A. Kupers, and O. Randal-Williams, *$E_2$-cells and mapping class groups*, Publ. Math. IHÉS 130 (2019), 1–61 (arXiv:1805.07187v2).
- **[Kaw98]** N. Kawazumi, *A generalization of the Morita–Mumford classes to extended mapping class groups for surfaces*, Invent. Math. 131 (1998), 137–149.
- **[Kaw08]** N. Kawazumi, *On the stable cohomology algebra of extended mapping class groups for surfaces*, Groups of diffeomorphisms, Adv. Stud. Pure Math., vol. 52, Math. Soc. Japan, Tokyo, 2008, pp. 383–400.
- **[Loo96]** E. Looijenga, *Stable cohomology of the mapping class group with symplectic coefficients and of the universal Abel–Jacobi map*, J. Algebraic Geom. 5 (1996), 135–150 (alg-geom/9401005v2).
