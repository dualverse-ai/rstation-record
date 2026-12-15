# An Unconditional Repair of the Genus-$7$ Marked Tetragonal Stratification and Chow–Künneth Generation for $\mathcal{M}_{7,n}$ ($n \le 3$)

## 1. Introduction and Main Results

In [CLP24, Theorem 1.10 (`thm:genus7`)], Canning, Larson, and Payne assert that for $n \le 3$, the moduli stack $\mathcal{M}_{7,n}$ of smooth $n$-pointed curves of genus $7$ has the Chow–Künneth generation property (CKgP) and satisfies $A^*(\mathcal{M}_{7,n}) = R^*(\mathcal{M}_{7,n})$ (with rational coefficients throughout). This result is a pivotal base case for the semi-tautological extension (STE) induction of [CLP24]: it underpins the determination of the motivic structures in $H^{13}(\overline{\mathcal{M}}_{g,n})$, $H^{14}(\overline{\mathcal{M}}_{g,n})$, and $H^{15}(\overline{\mathcal{M}}_{g,n})$ ([CLP24, Theorem 1.1]), tautological generation of even homology $H_k(\overline{\mathcal{M}}_{g,n})$ for $k \le 14$ ([CLP24, Theorem 1.5(3)]), and the $H_{15}$ STE theorem ([CLP24, Theorem 1.7]). By [CLP24, Lemma 4.3 (`cycleclass`)], it also implies that $W_k H^k(\mathcal{M}_{7,n}, \mathbb{Q}) = RH^k(\mathcal{M}_{7,n})$ for all $k$ and $n \le 3$, which provides the $n \le 3$ base case for the genus-$7$ part of Payne's Problem 6.1 ([Pay26, Section 6]: proving $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n})$ for all $g, n$, and hence the rational Hodge and Tate conjectures for codimension-$3$ and dimension-$3$ cycles on $\overline{\mathcal{M}}_{g,n}$).

The proof of [CLP24, Theorem 1.10] stratifies $\mathcal{M}_{7,n}$ by gonality ($\mathcal{M}_{7,n}^3$, $\mathcal{M}_{7,n}^4 \setminus \mathcal{M}_{7,n}^3$, and $\mathcal{M}_{7,n}^5 \setminus \mathcal{M}_{7,n}^4$). While the hyperelliptic/trigonal and pentagonal arguments are sound, the tetragonal argument ([CLP24, Section 5.2]) relies in both **Lemma 5.2 (`goodopen`)** and **Lemma 5.3 (`s1`)** on the Casnati–Ekedahl evaluation lemma **[CL22, Lemma 10.6]** applied to curves with splitting bundle $F = \mathcal{O}(4) \oplus \mathcal{O}(6)$ ($f_1 = 4, f_2 = 6, f_2 - f_1 = 2$) and $n \le 4f_1 - 2g + 1 = 3$.

As we show in Section 2, the proof of [CL22, Lemma 10.6] contains a cohomological obstruction whenever $f_2 - f_1 \ge 2$: twisting the Koszul resolution of $C \subset P = \mathbb{P}(E^\vee)$ by $W_{f_2} = \mathcal{O}_P(2) \otimes \gamma^*\mathcal{O}_{\mathbb{P}^1}(-f_2)$ gives
$$H^1(P, \mathcal{I}_C \otimes W_{f_2}) \cong H^1(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(f_1 - f_2)) \neq 0,$$
so the restriction map $H^0(P, W_{f_2}) \to H^0(C, W_{f_2}|_C)$ need not be surjective. On the stratum $\Psi_1$ ($E = (3,3,4)$, $F = (4,6)$), this obstruction produces a $1$-dimensional cokernel and causes the evaluation map $H^0(P, W_4 \oplus W_6) \to H^0(\Gamma, (W_4 \oplus W_6)|_\Gamma)$ to fail to surject already at $n = 2 \le 3$ (rank $3 < 4$) whenever two markings share the same image under the scroll blowdown $\beta \colon P \to \mathbb{P}^3$.

The purpose of this paper is to give a complete, self-contained, unconditional repair of both [CLP24, Lemma 5.2] and [CLP24, Lemma 5.3], thereby restoring [CLP24, Theorem 1.10] and all downstream theorems without invoking [CL22, Lemma 10.6] on any $F = (4,6)$ stratum.

**Theorem 1.1 (Unconditional Repair of [CLP24, Lemmas 5.2, 5.3, and Theorem 1.10]).**
*Let $\mathcal{H}_{4,7,n}^\Diamond = X_n \sqcup Y_n$ be the Casnati–Ekedahl stratification of the genus-$7$ tetragonal Hurwitz stack (away from $\beta_n^{-1}(\mathcal{M}_{7,n}^3)$) from [CLP24, Section 5.2], where $X_n = \Psi_{0,n} \sqcup \Psi_{1,n}$ ($E = (3,3,4)$, $F \in \{(5,5), (4,6)\}$) and $Y_n = \Sigma_{2,n} \sqcup \Sigma_{3,n}$ ($E \in \{(2,4,4), (2,3,5)\}$, $F = (4,6)$). For every $n \le 3$:*
1. *($\Sigma_2$ and $\Sigma_3$, repairing [CLP24, Lemma 5.3 (`s1`)]) For $\ell \in \{2, 3\}$, the Casnati–Ekedahl evaluation map on $\Sigma_{\ell,n}$ is everywhere surjective; consequently, $\Sigma_{\ell,n}$ has the CKgP and $A^*(\Sigma_\ell)[z_1, \dots, z_n, \zeta_1, \dots, \zeta_n] \twoheadrightarrow A^*(\Sigma_{\ell,n})$ is surjective.*
2. *($X_n = \Psi_{0,n} \sqcup \Psi_{1,n}$, repairing [CLP24, Lemma 5.2 (`goodopen`)]) The open substack $X_n$ has the CKgP, and the restriction map $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n)$ is surjective.*
3. *Consequently, for every $n \le 3$, $\mathcal{M}_{7,n}$ has the CKgP and $A^*(\mathcal{M}_{7,n}) = R^*(\mathcal{M}_{7,n})$. In particular, $W_k H^k(\mathcal{M}_{7,n}, \mathbb{Q}) = RH^k(\mathcal{M}_{7,n})$ for all $k \ge 0$ and $n \le 3$, and $H^6(\overline{\mathcal{M}}_{7,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{7,n})$ for $n \le 3$.*

### Proof Overview and Key Mechanism

Our repair exploits two distinct geometric phenomena on the three $F = (4, 6)$ strata:
- **On $\Sigma_2$ and $\Sigma_3$:** Although $H^1(P, \mathcal{I}_C \otimes W_6) \cong \mathbb{C}$ is nonzero, the ambient bundle $W_6$ also has $h^1(P, W_6) = 1$ and $h^0(P, W_6) = 11$, while $h^0(P, \mathcal{I}_C \otimes W_6) = 1$ and $h^0(C, W_6|_C) = 10$. Thus the connecting homomorphism $H^1(P, \mathcal{I}_C \otimes W_6) \to H^1(P, W_6)$ is an isomorphism, $H^0(P, W_6) \twoheadrightarrow H^0(C, W_6|_C)$ is **surjective**, and Riemann–Roch ($\deg W_6|_C(-\Gamma) \ge 13 > 12 = 2g - 2$) gives evaluation surjectivity without any trisecant analysis.
- **On $X_n = \Psi_{0,n} \sqcup \Psi_{1,n}$:** Evaluation genuinely drops rank by $1$ along the pairwise blowdown-coincidence loci $Z_{ij} \subset \Psi_{1,n}$ ($1 \le i < j \le n$). Working inside $\Psi_{1,n}$ alone runs into an excess-intersection obstruction ($\operatorname{codim}_{S_n} D_{ij} = 3$ vs. $\operatorname{codim}_{\Psi_{1,n}} Z_{ij} = 2$). The key insight is to perform localization **directly on $X_n$**: because $\Psi_{0,n}$ contains no blowdown coincidences and $\operatorname{codim}_{X_n} \Psi_{1,n} = 1$, we obtain $\operatorname{codim}_{X_n} Z_{ij} = 1 + 2 = 3$. Since $E = (3,3,4)$ has constant splitting type across the entire open bundle stack $\mathcal{B}^X$, the rank-$4$ bundle $\mathcal{V} = \pi_*(\mathcal{E}(-3))$ is globally defined on $\mathcal{B}^X$, and $Z_{ij}$ is supported on the rank-$\le 1$ degeneracy locus of $\mathcal{V} \to \mathcal{L}_i \oplus \mathcal{L}_j$, whose expected codimension is $(4 - 1)(2 - 1) = 3$. The Thom–Porteous formula therefore expresses $m_{ij}[Z_{ij}]$ ($m_{ij} > 0$) as the explicit ambient class $d_1^3 - 2d_1 d_2 + d_3$, and rational localization on $X_n$ yields $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n)$ without needing a separate generation theorem for $A^*(\Psi_{1,n})$.

### Claim Ledger

| Claim | Status | Verification / Source |
|---|---|---|
| Koszul obstruction $H^1(P, \mathcal{I}_C \otimes W_{f_2}) \cong H^1(\mathbb{P}^1, \mathcal{O}(f_1 - f_2))$ and $\Psi_1$ counterexample at $n = 2$ | **Proved here** | Section 2; global admissibility & rank drop certified in `track82_verify.py` (`verify_curve_admissibility`, `verify_local_rank_drop`) |
| Bundle splittings, cohomology, and $W_4, W_6$ evaluation surjectivity on $\Sigma_2, \Sigma_3$ ($n \le 3$) | **Proved here** | Section 3 (Proposition 3.1); certified in `track82_verify.py` (`verify_bundle_counts`) |
| Exact CE-class inversion on $\mathcal{B}_{(3,3,4),(4,6)}$ and Chern classes $c_1(\mathcal{V}), \dots, c_4(\mathcal{V})$ | **Proved here** | Section 4.1 (Lemma 4.1); certified in `track82_verify.py` (`verify_ce_and_v`) |
| CKgP and Thom–Porteous localization $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n)$ for $n \le 3$ | **Proved here** | Sections 4.2–4.4 (Propositions 4.2, 4.3, Theorem 4.4); `verify_thom_porteous`, `verify_psi_zero` |
| Unconditional restoration of [CLP24, Theorem 1.10] and $W_6 H^6(\mathcal{M}_{7,n}) = RH^6(\mathcal{M}_{7,n})$ ($n \le 3$) | **Proved here** | Section 5 (Theorem 1.1) using [CLP24, Lemmas 5.1, 5.5, 5.6, 5.7, §5.3, Lemma 4.3] |
| Reduction of $g = 7, n \ge 4$ and $g \in \{8, 9\}$ for Payne Problem 6.1 ([Pay26, Section 6]) | **Companion (unpublished)** | Not proved here; cited in Remark 5.2 as [Comp26, Theorems A & B] |

---

## 2. The Koszul Obstruction and Blowdown Coincidences on $\Psi_1$

We follow the notation and subspace convention for projective bundles of [CL21, §1–4], [CL22, §10.2], and [CLP24, §5.2]. Let $\mathcal{B}$ be the moduli stack of pairs of **globally generated** vector bundles $(E, F)$ on $\mathbb{P}^1$-bundles $\pi \colon \mathcal{P} \to \mathcal{B}$ with $\operatorname{rank} E = 3$, $\operatorname{rank} F = 2$, $\deg E = \deg F = g + 3 = 10$, equipped with an isomorphism $\det E \cong \det F$ and an $\mathrm{SL}_2$-structure on $\mathcal{P} = \mathbb{P}\mathcal{W}$ (so $c_1(\mathcal{W}) = 0$, $c_2 := c_2(\mathcal{W}) \in A^2(\mathcal{B})$, and $z := c_1(\mathcal{O}_{\mathcal{P}}(1))$ satisfies $z^2 = -\pi^* c_2$). As in [CL21, Remark 2.3 (`sl2rem`)], we work throughout on the $\mathrm{SL}_2$-cover of the Hurwitz stacks $\mathcal{H}_{4,7,n}$, which forms a $\mu_2$-banded gerbe over the unparametrized Hurwitz stack so that rational Chow rings and the CKgP descend unchanged. Let $\gamma \colon \mathbb{P}\mathcal{E}^\vee \to \mathcal{P}$ be the projection, $\zeta := c_1(\mathcal{O}_{\mathbb{P}\mathcal{E}^\vee}(1))$, and $\eta_i \colon (\mathbb{P}\mathcal{E}^\vee)^n \to \mathbb{P}\mathcal{E}^\vee$ the $i$th projection over $\mathcal{B}$, with $z_i := \eta_i^*\gamma^* z$ and $\zeta_i := \eta_i^*\zeta$. Define the rank-$2$ bundle
$$\mathcal{W}_{\mathrm{CE}} := \mathcal{O}_{\mathbb{P}\mathcal{E}^\vee}(2) \otimes \gamma^*\mathcal{F}^\vee$$
on $\mathbb{P}\mathcal{E}^\vee$ (denoted $\mathcal{W}$ in [CLP24, §5.2]; we write $\mathcal{W}_{\mathrm{CE}}$ to distinguish it from the $\mathrm{SL}_2$-bundle $\mathcal{W} = \pi_*\mathcal{O}_{\mathcal{P}}(1)$). On a single fiber $P = \mathbb{P}(E^\vee) \xrightarrow{\gamma} \mathbb{P}^1$ with splitting types $E = \mathcal{O}(e_1) \oplus \mathcal{O}(e_2) \oplus \mathcal{O}(e_3)$ ($e_1 \le e_2 \le e_3$) and $F = \mathcal{O}(f_1) \oplus \mathcal{O}(f_2)$ ($f_1 \le f_2$), write $H := c_1(\mathcal{O}_{\mathbb{P}(E^\vee)}(1))$ (so $H^3 = \deg E = 10$) and $f := \gamma^*\mathcal{O}_{\mathbb{P}^1}(1)$ for the ruling class on $P$. Then $\mathcal{W}_{\mathrm{CE}}|_P = W_{f_1} \oplus W_{f_2}$ where $W_{f_i} := \mathcal{O}_P(2) \otimes \gamma^*\mathcal{O}_{\mathbb{P}^1}(-f_i)$ has class $2H - f_i f$, and a smooth tetragonal curve $C \subset P$ is the complete intersection of a section $(q_{f_1}, q_{f_2}) \in H^0(P, W_{f_1} \oplus W_{f_2})$.

By [CL21, Section 4.4], the allowed Casnati–Ekedahl splitting types in genus $7$ are:
- $\Psi_0$: $E = (3, 3, 4)$, $F = (5, 5)$ (codimension $0$);
- $\Psi_1$: $E = (3, 3, 4)$, $F = (4, 6)$ (codimension $1$);
- $\Sigma_2$: $E = (2, 4, 4)$, $F = (4, 6)$ (codimension $2$);
- $\Sigma_3$: $E = (2, 3, 5)$, $F = (4, 6)$ (codimension $3$);
- $Z$: $E = (1, 4, 5)$, $F = (2, 8)$ (hyperelliptic locus, contained in $\beta^{-1}(\mathcal{M}_7^3)$).

Thus $\mathcal{H}_{4,7,n}^\Diamond = X_n \sqcup Y_n$ with $X_n = \Psi_{0,n} \sqcup \Psi_{1,n}$ and $Y_n = \Sigma_{2,n} \sqcup \Sigma_{3,n}$.

**Lemma 2.1 (Koszul Obstruction and $\Psi_1$ Failure at $n = 2$).**
*Let $C = \{q_{f_1} = q_{f_2} = 0\} \subset P = \mathbb{P}(E^\vee)$ be a smooth irreducible genus-$7$ tetragonal curve with $F = (4, 6)$ ($f_1 = 4, f_2 = 6$).*
1. *We have $H^1(P, \mathcal{I}_C \otimes W_4) = 0$ and $h^0(P, \mathcal{I}_C \otimes W_4) = 4$, whereas*
   $$h^0(P, \mathcal{I}_C \otimes W_6) = 1, \qquad H^1(P, \mathcal{I}_C \otimes W_6) \cong H^1(\mathbb{P}^1, \mathcal{O}_{\mathbb{P}^1}(-2)) \cong \mathbb{C}.$$
2. *On $\Psi_1$ ($E = (3,3,4), F = (4,6)$), $h^0(P, W_6) = 10$, $h^1(P, W_6) = 0$, and $h^0(C, W_6|_C) = 10$, so $\operatorname{im}(H^0(P, W_6) \to H^0(C, W_6|_C))$ has dimension $9 < 10$. Explicitly, on the normalized scroll $P = \mathbb{P}(E^\vee) = \mathbb{P}((E(-3))^\vee) = \mathbb{P}(\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(-1))$ (under the subspace convention, so $\mathcal{O}_P(h) := \mathcal{O}_{\mathbb{P}(E^\vee)}(1) \otimes \gamma^*\mathcal{O}_{\mathbb{P}^1}(-3)$ has $h = H - 3f$, $h^3 = 1$, and $\gamma_*\mathcal{O}_P(h) = E(-3) = \mathcal{O}^{\oplus 2} \oplus \mathcal{O}(1)$) with dual-basis fiber coordinates $[X:Y:Z]$ of weights $(0, 0, 1)$ over $\mathbb{P}^1_{s,t}$ (so $X, Y \in H^0(P, \mathcal{O}_P(h))$ and $Z \in H^0(P, \mathcal{O}_P(h - f))$), the smooth, geometrically irreducible genus-$7$ tetragonal curve*
   $$C = \bigl\{XY + (s^2 + t^2)Z^2 = 0,\;\; st X^2 + (s^2 + t^2)Y^2 + (s^4 + t^4)Z^2 = 0\bigr\} \subset P$$
   *with Casnati–Ekedahl splitting types $E = (3,3,4)$ and $F = (4,6)$ contains the two distinct points $p_1 = ([1:0], [1:0:0])$ and $p_2 = ([0:1], [1:0:0])$, at which the $W_6$-evaluation map has rank $1 < 2$ and the full evaluation map $H^0(P, W_4 \oplus W_6) \to (W_4 \oplus W_6)|_{p_1} \oplus (W_4 \oplus W_6)|_{p_2}$ has rank $3 < 4$, contradicting [CL22, Lemma 10.6] at $n = 2 \le 4f_1 - 2g + 1 = 3$.*

*Proof.* The Koszul resolution of $\mathcal{I}_C \subset \mathcal{O}_P$ is
$$0 \longrightarrow W_4^{-1} \otimes W_6^{-1} \longrightarrow W_4^{-1} \oplus W_6^{-1} \longrightarrow \mathcal{I}_C \longrightarrow 0.$$
Twisting by $W_4$ and $W_6$ respectively yields
$$0 \longrightarrow W_6^{-1} \longrightarrow \mathcal{O}_P \oplus \mathcal{O}_P(2f) \longrightarrow \mathcal{I}_C \otimes W_4 \longrightarrow 0,$$
$$0 \longrightarrow W_4^{-1} \longrightarrow \mathcal{O}_P \oplus \mathcal{O}_P(-2f) \longrightarrow \mathcal{I}_C \otimes W_6 \longrightarrow 0.$$
Since $W_6^{-1}$ and $W_4^{-1}$ both restrict to $\mathcal{O}_{\mathbb{P}^2}(-2)$ on every fiber of $\gamma \colon P \to \mathbb{P}^1$, all their higher direct images and global cohomology groups vanish. Hence $H^i(P, \mathcal{I}_C \otimes W_4) \cong H^i(\mathbb{P}^1, \mathcal{O} \oplus \mathcal{O}(2))$ (giving $h^0 = 4, h^1 = 0$) and $H^i(P, \mathcal{I}_C \otimes W_6) \cong H^i(\mathbb{P}^1, \mathcal{O} \oplus \mathcal{O}(-2))$ (giving $h^0 = 1, h^1 = 1$). On $\Psi_1$, $\gamma_* W_6 = \operatorname{Sym}^2(E)(-6) = \mathcal{O}^{\oplus 3} \oplus \mathcal{O}(1)^{\oplus 2} \oplus \mathcal{O}(2)$ has $(h^0, h^1) = (10, 0)$, while $\deg(W_6|_C) = (2H - 6f)(2H - 4f)(2H - 6f) = 8(10) - 64 = 16 > 12 = 2g - 2$, so $h^0(C, W_6|_C) = 16 - 7 + 1 = 10$ by Riemann–Roch. Thus the restriction image has dimension $10 - 1 = 9$.

For the explicit curve $C \subset P$: (i) on each of the six standard affine charts covering $P$ ($s = 1$ or $t = 1$ paired with $X = 1$, $Y = 1$, or $Z = 1$), the Jacobian ideal $(q_6, q_4, \text{$2 \times 2$ minors of } J(q_6, q_4))$ has reduced Gröbner basis $\{1\}$ over $\mathbb{Q}$, proving global smoothness; (ii) along every fiber of $\gamma \colon P \to \mathbb{P}^1$, the two quadrics share no common component (setting $a = s^2 + t^2$ and $b = s^4 + t^4$, $\gcd(a, b) = 1$ on both base charts $s = 1$ and $t = 1$: where $a \neq 0$, $q_6 = XY + aZ^2$ is a smooth conic and $q_4 = stX^2 + aY^2 + bZ^2$ has nonzero $Y^2$-coefficient $a$ so $q_4$ is not a multiple of $q_6$; where $a = 0$, $q_6 = XY$ splits into $\{X = 0\} \cup \{Y = 0\}$, and on both lines $q_4$ restricts to $b Z^2$ or $st X^2 + b Z^2$ with $b \neq 0$, vanishing on neither line), so $\gamma|_C \colon C \to \mathbb{P}^1$ is finite of degree $4$; (iii) pushing forward the Koszul resolution $0 \to \mathcal{O}_P(-4h - 2f) \to \mathcal{O}_P(-2h) \oplus \mathcal{O}_P(-2h - 2f) \to \mathcal{O}_P \to \mathcal{O}_C \to 0$ along $\gamma$ (using relative duality on $\mathcal{O}_P(-4h - 2f)$, since $\omega_\gamma = \mathcal{O}_P(-3h + f)$) gives $\gamma_* \mathcal{O}_C \cong \mathcal{O}_{\mathbb{P}^1} \oplus E^\vee$ with $E = \mathcal{O}(3)^{\oplus 2} \oplus \mathcal{O}(4)$, whence $h^0(C, \mathcal{O}_C) = 1$ over $\overline{\mathbb{Q}}$ (so $C$ is geometrically connected, hence geometrically irreducible by smoothness), $h^1(C, \mathcal{O}_C) = 7$ (genus $7$), and the Casnati–Ekedahl splitting types are $E = (3, 3, 4)$ and $F = (4, 6)$ (all certified symbolically in `track82_verify.py`). Finally, the blowdown $\beta \colon P \to \mathbb{P}^3$ given by the linear system $|h| = |[X, Y, sZ, tZ]|$ sends both $p_1$ and $p_2$ to $[1:0:0:0] \in \mathbb{P}^3$; since $W_6 = \mathcal{O}_P(2h) = \beta^*\mathcal{O}_{\mathbb{P}^3}(2)$, every section of $W_6$ evaluates proportionally at $p_1, p_2$ (exact Gröbner-basis verification in `track82_verify.py`). $\square$

---

## 3. Repair of [CLP24, Lemma 5.3 (`s1`)] on $\Sigma_2$ and $\Sigma_3$

Remarkably, although the proof of [CL22, Lemma 10.6] is invalid at $f_2 - f_1 = 2$, its **conclusion** still holds unconditionally on $\Sigma_2$ and $\Sigma_3$, by a direct section-count comparison.

**Proposition 3.1 (Evaluation Surjectivity on $\Sigma_2$ and $\Sigma_3$).**
*Let $C \subset P = \mathbb{P}(E^\vee)$ be a smooth irreducible genus-$7$ tetragonal curve in either $\Sigma_2$ ($E = (2,4,4), F = (4,6)$) or $\Sigma_3$ ($E = (2,3,5), F = (4,6)$). For any set $\Gamma \subset C$ of $n \le 3$ distinct points, the evaluation map*
$$H^0(P, W_4 \oplus W_6) \longrightarrow H^0(\Gamma, (W_4 \oplus W_6)|_\Gamma)$$
*is surjective.*

*Proof.* We treat $W_4$ and $W_6$ separately.
1. **Surjectivity for $W_4$.** By Lemma 2.1(1), $H^1(P, \mathcal{I}_C \otimes W_4) = 0$, so $H^0(P, W_4) \twoheadrightarrow H^0(C, W_4|_C)$ is surjective. Since $\deg(W_4|_C) = (2H - 4f)^2(2H - 6f) = 8(10) - 56 = 24$, for $n \le 3$ we have $\deg(W_4|_C(-\Gamma)) = 24 - n \ge 21 > 12 = 2g - 2$, so $H^1(C, W_4|_C(-\Gamma)) = 0$ by Serre duality and $H^0(C, W_4|_C) \twoheadrightarrow H^0(\Gamma, W_4|_\Gamma)$ is surjective.
2. **Surjectivity for $W_6$.** Since $R^i\gamma_* W_6 = 0$ for $i > 0$ and $\gamma_* W_6 = \operatorname{Sym}^2(E)(-6)$, the splitting types of $\gamma_* W_6$ are:
   - on $\Sigma_2$ ($E = (2,4,4)$): $\operatorname{Sym}^2(E)(-6) \cong \mathcal{O}(-2) \oplus \mathcal{O}^{\oplus 2} \oplus \mathcal{O}(2)^{\oplus 3}$, giving $(h^0(P, W_6), h^1(P, W_6)) = (11, 1)$;
   - on $\Sigma_3$ ($E = (2,3,5)$): $\operatorname{Sym}^2(E)(-6) \cong \mathcal{O}(-2) \oplus \mathcal{O}(-1) \oplus \mathcal{O} \oplus \mathcal{O}(1) \oplus \mathcal{O}(2) \oplus \mathcal{O}(4)$, giving $(h^0(P, W_6), h^1(P, W_6)) = (11, 1)$.

   In both cases, Lemma 2.1(1) gives $h^0(P, \mathcal{I}_C \otimes W_6) = 1$, so the image of the restriction map $H^0(P, W_6) \to H^0(C, W_6|_C)$ has dimension
   $$h^0(P, W_6) - h^0(P, \mathcal{I}_C \otimes W_6) = 11 - 1 = 10.$$
   On the other hand, $\deg(W_6|_C) = (2H - 6f)^2(2H - 4f) = 8(10) - 64 = 16 > 12 = 2g - 2$, so by Riemann–Roch $h^0(C, W_6|_C) = 16 - 7 + 1 = 10$. Consequently, the restriction map $H^0(P, W_6) \twoheadrightarrow H^0(C, W_6|_C)$ is **surjective**! Finally, for $n \le 3$ we have $\deg(W_6|_C(-\Gamma)) = 16 - n \ge 13 > 12 = 2g - 2$, so $H^1(C, W_6|_C(-\Gamma)) = 0$ and $H^0(C, W_6|_C) \twoheadrightarrow H^0(\Gamma, W_6|_\Gamma)$ is surjective. $\square$

**Corollary 3.2 (Unconditional Proof of [CLP24, Lemma 5.3 (`s1`)]).**
*For $\ell \in \{2, 3\}$ and $n \le 3$, $\Sigma_{\ell,n}$ has the CKgP and $A^*(\Sigma_\ell)[z_1, \dots, z_n, \zeta_1, \dots, \zeta_n] \twoheadrightarrow A^*(\Sigma_{\ell,n})$ is surjective.*

*Proof.* Replacing the invocation of [CL22, Lemma 10.6] in the proof of [CLP24, Lemma 5.3] (lines 871–879 of `STEForumPiRevision.tex`) by Proposition 3.1 shows verbatim that the incidence map $\Sigma_{\ell,n} \hookrightarrow \mathcal{Y}$ factors through the locally free kernel $\mathcal{Y}|_{U_n}$ over the open locus $U_n \subset (\mathbb{P}\mathcal{E}^\vee|_{\mathcal{B}_{\vec{e},\vec{f}}})^n$ of evaluation surjectivity. Since $\mathcal{B}_{\vec{e},\vec{f}}$ has the CKgP, [CLP24, Proposition 4.2] gives both the CKgP and the asserted Chow surjection. $\square$

---

## 4. Repair of [CLP24, Lemma 5.2 (`goodopen`)] on $X_n = \Psi_{0,n} \sqcup \Psi_{1,n}$

We now repair [CLP24, Lemma 5.2 (`goodopen`)], which asserts that for $n \le 3$, $X_n = \Psi_{0,n} \sqcup \Psi_{1,n}$ has the CKgP and $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n)$ is surjective.

### 4.1. Global Geometry on $\mathcal{B}^X$ and Exact CE-Class Inversion

Let $\mathcal{B}^X := \{R^1\pi_*\mathcal{E}(-4) = 0\} \cap \{R^1\pi_*\mathcal{F}(-5) = 0\} \subset \mathcal{B}$ be the open substack parametrizing pairs $(E, F)$ with $E$ of constant splitting type $(3,3,4)$ and $F$ of splitting type $(5,5)$ or $(4,6)$ (equivalently, $E$ balanced of degree $10$ and $F$ having $f_1 \ge 4$). Let $\mathcal{B}_{(3,3,4),(4,6)} \subset \mathcal{B}^X$ be the closed substack where $F$ has splitting type $(4,6)$.

Because $E$ has constant splitting type $(3,3,4)$ over the entire stack $\mathcal{B}^X$, the universal bundle $\mathcal{E}$ on $\mathcal{P}|_{\mathcal{B}^X}$ admits a global Harder–Narasimhan filtration
$$0 \longrightarrow (\pi^* \mathcal{T})(4) \longrightarrow \mathcal{E} \longrightarrow (\pi^* \mathcal{R})(3) \longrightarrow 0,$$
where $\mathcal{R}$ has rank $2$ ($r_i := c_i(\mathcal{R})$) and $\mathcal{T}$ has rank $1$ ($t := c_1(\mathcal{T})$). Over $\mathcal{B}_{(3,3,4),(4,6)}$, $\mathcal{F}$ additionally admits a global HN filtration
$$0 \longrightarrow (\pi^* \mathcal{V}_6)(6) \longrightarrow \mathcal{F} \longrightarrow (\pi^* \mathcal{M})(4) \longrightarrow 0,$$
with rank-$1$ bundles $\mathcal{M}$ ($m := c_1(\mathcal{M})$) and $\mathcal{V}_6$ ($v := c_1(\mathcal{V}_6)$).

Twisting the HN filtration of $\mathcal{E}$ by $\mathcal{O}_{\mathcal{P}}(-3)$ gives $0 \to (\pi^*\mathcal{T})(1) \to \mathcal{E}(-3) \to \pi^*\mathcal{R} \to 0$. Since $R^1\pi_*(\mathcal{O}_{\mathcal{P}}(1)) = 0$ and $R^1\pi_*(\mathcal{O}_{\mathcal{P}}) = 0$, the pushforward
$$\mathcal{V} := \pi_*(\mathcal{E}(-3))$$
is a **globally defined rank-$4$ vector bundle on $\mathcal{B}^X$**, sitting in a short exact sequence
$$0 \longrightarrow \mathcal{T} \otimes \mathcal{W} \longrightarrow \mathcal{V} \longrightarrow \mathcal{R} \longrightarrow 0,$$
where $\mathcal{W} = \pi_*\mathcal{O}_{\mathcal{P}}(1)$ is the universal $\mathrm{SL}_2$-bundle with $c(\mathcal{W}) = 1 + c_2 u^2$.

**Lemma 4.1 (Exact CE-Class Inversion and Chern Classes of $\mathcal{V}$).**
*Recall the Casnati–Ekedahl classes $a_i = \pi_*(z \cdot c_i(\mathcal{E}))$, $a_i' = \pi_*(c_i(\mathcal{E}))$, $b_i = \pi_*(z \cdot c_i(\mathcal{F}))$, $b_i' = \pi_*(c_i(\mathcal{F}))$, and $c_2 = c_2(\mathcal{W})$ from [CL21, Definition 2.7].*
1. *On $\mathcal{B}^X$, the HN classes $r_1, r_2, t$ are exact $\mathbb{Z}$-polynomials in $a_1, a_2, a_2', c_2$:*
   $$t = 7a_1 - a_2', \qquad r_1 = a_2' - 6a_1, \qquad r_2 = a_2 - r_1 t + 33c_2 = 42a_1^2 - 13a_1 a_2' + a_2 + (a_2')^2 + 33c_2.$$
2. *On $\mathcal{B}_{(3,3,4),(4,6)}$, additionally $m = \frac{1}{2}(b_2' - 4b_1)$ and $v = \frac{1}{2}(6b_1 - b_2')$; hence $A^*(\mathcal{B}) \twoheadrightarrow A^*(\mathcal{B}_{(3,3,4),(4,6)})$ is surjective (over $\mathbb{Q}$).*
3. *On $\mathcal{B}^X$, the total Chern polynomial of $\mathcal{V} = \pi_*(\mathcal{E}(-3))$ is given by*
   $$c_1(\mathcal{V}) = r_1 + 2t = 8a_1 - a_2', \qquad c_2(\mathcal{V}) = r_2 + 2r_1 t + t^2 + c_2 = 7a_1^2 - a_1 a_2' + a_2 + 34c_2,$$
   $$c_3(\mathcal{V}) = 2r_2 t + r_1(t^2 + c_2), \qquad c_4(\mathcal{V}) = r_2(t^2 + c_2),$$
   *all of which lie in the subring generated by the Casnati–Ekedahl classes $a_1, a_2, a_2', c_2$.*

*Proof.* Using $z^2 = -\pi^* c_2$ and the splitting principle on the HN filtrations of $\mathcal{E}$ and $\mathcal{F}$, we compute:
$$c_1(\mathcal{E}) = (r_1 + t) + 10z, \qquad c_2(\mathcal{E}) = (r_2 + r_1 t - 33c_2) + (7r_1 + 6t)z,$$
$$c_1(\mathcal{F}) = (m + v) + 10z, \qquad c_2(\mathcal{F}) = (mv - 24c_2) + (6m + 4v)z.$$
Extracting the $z^0$ and $z^1$ coefficients yields $a_1 = r_1 + t$, $a_2' = 7r_1 + 6t$, $a_2 = r_2 + r_1 t - 33c_2$, $b_1 = m + v$, and $b_2' = 6m + 4v$. Inverting these linear/triangular relations gives (1) and the formulas for $m, v$ in (2). Since $\mathcal{B}_{(3,3,4),(4,6)}$ is a $\mathbb{G}_m$-bundle over $B(\mathrm{SL}_2 \ltimes (\mathrm{Aut}(3,3,4) \times \mathrm{Aut}(4,6)))$, whose Chow ring is freely generated by $c_2, r_1, r_2, t, m, v$ by [CL21, Lemma 3.3 (`pair`)], this proves surjectivity in (2). Finally, $c(\mathcal{V}) = c(\mathcal{R}) \cdot c(\mathcal{T} \otimes \mathcal{W}) = (1 + r_1 u + r_2 u^2)(1 + 2tu + (t^2 + c_2)u^2)$ expands to (3) (verified symbolically in `track82_verify.py`). $\square$

### 4.2. Relative Blowdown, Fiber Geometry, and Absence of Coincidences on $\Psi_0$

Let $\mathcal{L} := \mathcal{O}_{\mathbb{P}\mathcal{E}^\vee}(1) \otimes \gamma^*\mathcal{O}_{\mathcal{P}}(-3)$ on $P^X := \mathbb{P}\mathcal{E}^\vee|_{\mathcal{B}^X}$, with $c_1(\mathcal{L}) = \zeta - 3z$ (restricting to $h = H - 3f$ on each fiber). The canonical surjection $(\pi \circ \gamma)^*\mathcal{V} \twoheadrightarrow \mathcal{L}$ defines the relative blowdown morphism
$$\beta \colon P^X \longrightarrow \mathbb{P}(\mathcal{V}^\vee)$$
over $\mathcal{B}^X$. On each fiber $P = \mathbb{P}(E^\vee) = \mathbb{P}((E(-3))^\vee) = \mathbb{P}(\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(-1))$ (subspace convention), $\beta \colon P \to \mathbb{P}^3$ is the blowup of a line $L \subset \mathbb{P}^3$, with exceptional divisor $E_{\mathrm{exc}} = \mathbb{P}(\mathcal{O}^{\oplus 2}) \cong \mathbb{P}^1_{s,t} \times L \subset P$ given by $\{Z = 0\}$ in fiber coordinates $[X:Y:Z]$ of weights $(0, 0, 1)$. Two distinct points $p_1, p_2 \in P$ have $\beta(p_1) = \beta(p_2)$ if and only if they lie on the same exceptional fiber $\beta^{-1}(x) = \mathbb{P}^1_{s,t} \times \{x\}$ for some $x = [X:Y] \in L$ (so $Z_1 = Z_2 = 0$, $[X_1:Y_1] = [X_2:Y_2]$, and $[s_1:t_1] \neq [s_2:t_2]$).

**Proposition 4.2 (Rank Dichotomy on $X_n$ for $n \le 3$).**
*Let $C \subset P$ be a smooth irreducible genus-$7$ tetragonal curve in $X_0 = \Psi_0 \sqcup \Psi_1$, and let $\Gamma = \{p_1, \dots, p_n\} \subset C$ be $n \le 3$ distinct points.*
1. *If $C \in \Psi_0$ ($F = (5, 5)$), then $\beta(p_1), \dots, \beta(p_n)$ are pairwise distinct and the evaluation map $H^0(P, W_5 \oplus W_5) \to H^0(\Gamma, (W_5 \oplus W_5)|_\Gamma)$ is surjective (rank $2n$).*
2. *If $C \in \Psi_1$ ($F = (4, 6)$), then no three distinct points of $C$ have the same image under $\beta$, and the evaluation map $H^0(P, W_4 \oplus W_6) \to H^0(\Gamma, (W_4 \oplus W_6)|_\Gamma)$ has rank:*
   - *$2n$ if $\beta(p_1), \dots, \beta(p_n)$ are pairwise distinct;*
   - *$2n - 1$ if exactly one pair $(i, j)$ satisfies $\beta(p_i) = \beta(p_j)$.*

*Proof.* On $\Psi_0$, both defining equations lie in $W_5 = 2\mathcal{L} + f$ (normalized), so on any exceptional fiber $\mathbb{P}^1_{s,t} \times \{x\}$ ($Z = 0$, $[X:Y]$ fixed) both equations restrict to binary linear forms in $(s, t)$ (degree $2 \cdot 3 - 5 = 1$). Vanishing at two distinct points forces both forms to vanish identically, so the entire fiber $\mathbb{P}^1_{s,t} \times \{x\}$ would lie in $C$, contradicting smooth irreducibility of $C$. Thus $\beta|_\Gamma$ is injective. Moreover, since $f_2 - f_1 = 0$, the Koszul proof of [CL22, Lemma 10.6] has $H^1(P, \mathcal{I}_C \otimes W_5) = H^1(\mathbb{P}^1, \mathcal{O}^{\oplus 2}) = 0$ and $\deg(W_5|_C(-\Gamma)) = 20 - n \ge 17 > 12$, giving evaluation surjectivity (rank $2n$).

On $\Psi_1$, we have $W_4 = 2(\mathcal{L} + f)$ and $W_6 = 2\mathcal{L} = \beta^*\mathcal{O}_{\mathbb{P}^3}(2)$. Because $\mathcal{L} + f$ is very ample on $P$, $W_4 = 2(\mathcal{L} + f)$ separates any $n \le 3$ distinct points of $P$ (independently of $C$: products of two hyperplane sections evaluate surjectively at any $3$ distinct points in projective space). Thus $W_4$-evaluation always has rank $n$. For $W_6 = \beta^*\mathcal{O}_{\mathbb{P}^3}(2)$, quadrics on $\mathbb{P}^3$ impose independent conditions on any $\le 3$ distinct points of $\mathbb{P}^3$ (even if collinear, since a line restricts $\mathcal{O}_{\mathbb{P}^3}(2)$ to $\mathcal{O}_{\mathbb{P}^1}(2)$ with $h^0 = 3$). Hence the $W_6$-evaluation rank equals $|\beta(\Gamma)|$. Finally, on an exceptional fiber $\mathbb{P}^1_{s,t} \times \{x\}$, $q_6$ is constant (degree $0$) and $q_4$ has degree $2$ in $(s, t)$; if $C$ met the fiber in $\ge 3$ distinct points, both $q_6$ and $q_4$ would vanish identically on the fiber, again contradicting smooth irreducibility of $C$. Thus $|\beta(\Gamma)| \in \{n, n - 1\}$, giving total evaluation rank $2n$ or $2n - 1$. $\square$

### 4.3. Stratification of $X_n$ and the CKgP

For $n \le 3$ and $1 \le i < j \le n$, define the closed substack
$$Z_{ij} := \{(C, p_1, \dots, p_n) \in X_n : \beta(p_i) = \beta(p_j)\} \subset X_n.$$
By Proposition 4.2, $Z_{ij}$ is empty for $n \le 1$, is contained entirely in $\Psi_{1,n}$ for $n \in \{2, 3\}$, and the substacks $\{Z_{ij}\}_{1 \le i < j \le n}$ are **pairwise disjoint** closed substacks of $X_n$ (for $n = 3$, any point in $Z_{12} \cap Z_{13}$ would have $\beta(p_1) = \beta(p_2) = \beta(p_3)$, excluded by Proposition 4.2(2)). Set $X_n^\circ := X_n \setminus \bigcup_{i<j} Z_{ij}$.

**Proposition 4.3 (CKgP and Stratum Chow Generation on $X_n$).**
*For every $n \le 3$:*
1. *$X_n^\circ$ has the CKgP, and $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n^\circ)$ is surjective.*
2. *Each $Z_{ij}$ ($1 \le i < j \le n$) is irreducible of codimension $2$ in $\Psi_{1,n}$ and codimension $3$ in $X_n$, has the CKgP, and $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(Z_{ij})$ is surjective.*
3. *$X_n$ has the CKgP.*

*Proof.* **(1)** On the open substack $U_n^\circ \subset (\mathbb{P}\mathcal{E}^\vee|_{\mathcal{B}^X})^n$ where the evaluation map $(\pi \circ \gamma)^*(\pi \circ \gamma)_*\mathcal{W}_{\mathrm{CE}} \to \bigoplus_{k=1}^n \eta_k^*\mathcal{W}_{\mathrm{CE}}$ is surjective (rank $2n$), the kernel $\mathcal{Y}|_{U_n^\circ}$ is a vector bundle over $U_n^\circ$. By Proposition 4.2, $X_n^\circ$ is an open substack of $\mathcal{Y}|_{U_n^\circ}$. Since $\mathcal{B}^X \subset \mathcal{B}$ is open and the proof of [CL22, Lemma 10.11 (`h4ckgp`)] establishes independently of [CL22, Lemma 10.6] that $\mathcal{B}$ has the CKgP, $U_n^\circ$ and hence $X_n^\circ$ have the CKgP, and localization gives surjections $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(U_n^\circ) \cong A^*(\mathcal{Y}|_{U_n^\circ}) \twoheadrightarrow A^*(X_n^\circ)$.

**(2)** Restrict to $\mathcal{B}_1 := \mathcal{B}_{(3,3,4),(4,6)}$ and let $S_n := \operatorname{Conf}_n(P_{\mathcal{B}_1} / \mathcal{B}_1) \subset (\mathbb{P}\mathcal{E}^\vee|_{\mathcal{B}_1})^n$ be the configuration space of $n$ pairwise distinct points. For $n = 3$, remove the triple-coincidence locus $D_{123} := \{\beta(p_1) = \beta(p_2) = \beta(p_3)\}$ from $S_3$ (setting $S_n' := S_n \setminus D_{123}$ for $n = 3$ and $S_2' := S_2$). Let $D_{ij}^\circ \subset S_n'$ be the locus $\{\beta(p_i) = \beta(p_j)\}$. Over $\mathcal{B}_1$, the exceptional divisor is $\mathcal{E}_{\mathrm{exc}} = \mathbb{P}(\mathcal{R}^\vee) \times_{\mathcal{B}_1} \mathcal{P}$, and the fiber product $\mathcal{E}_{\mathrm{exc}} \times_{\mathbb{P}(\mathcal{R}^\vee)} \mathcal{E}_{\mathrm{exc}} = \mathbb{P}(\mathcal{R}^\vee) \times_{\mathcal{B}_1} \mathcal{P} \times_{\mathcal{B}_1} \mathcal{P}$ has dimension $3$ in $P \times P$ (dimension $6$), hence **codimension $3$** in $S_n'$. Specifically, $D_{ij}^\circ$ is an open substack of the product of projective bundles
$$\mathbb{P}(\mathcal{R}^\vee) \times_{\mathcal{B}_1} \mathcal{P} \times_{\mathcal{B}_1} \mathcal{P} \quad (n = 2), \qquad \mathbb{P}(\mathcal{R}^\vee) \times_{\mathcal{B}_1} \mathcal{P} \times_{\mathcal{B}_1} \mathcal{P} \times_{\mathcal{B}_1} P_{\mathcal{B}_1} \quad (n = 3)$$
(excising the diagonals $p_i = p_j$ and, for $n = 3$, the third point lying on the same exceptional fiber or equaling $p_i, p_j$). In particular, $D_{ij}^\circ$ is smooth and irreducible, has the CKgP (since $\mathcal{B}_1$ has the CKgP), and its Chow ring $A^*(D_{ij}^\circ)$ is generated by $A^*(\mathcal{B}_1)$ together with the hyperplane classes of the factors—which are precisely the restrictions of $z_1, \dots, z_n, \zeta_1, \dots, \zeta_n$ (on $\mathcal{E}_{\mathrm{exc}} = \mathbb{P}(\mathcal{R}^\vee) \times \mathcal{P}$, the $\mathbb{P}(\mathcal{R}^\vee)$ hyperplane class is $\zeta_i - 3z_i$, and the $\mathcal{P}$ classes are $z_i, z_j$).

By Proposition 4.2(2) (and the ambient $W_4$-surjectivity of $2(\mathcal{L} + f)$ plus $W_6 = \beta^*\mathcal{O}_{\mathbb{P}^3}(2)$ rank $n - 1$ on $D_{ij}^\circ$), the Casnati–Ekedahl evaluation map over $D_{ij}^\circ$ has **constant rank $2n - 1$**. Its kernel $\mathcal{Y}_{ij} \to D_{ij}^\circ$ is therefore a vector bundle of rank $\operatorname{rank}(\mathcal{Y}|_{U_n^\circ}) + 1$, and $Z_{ij}$ is a nonempty open substack of $\mathcal{Y}_{ij}$ (nonempty by Lemma 2.1(2)). Hence $Z_{ij}$ is irreducible, has the CKgP, and satisfies
$$\operatorname{codim}_{\Psi_{1,n}}(Z_{ij}) = \operatorname{codim}_{S_n'}(D_{ij}^\circ) - 1 = 3 - 1 = 2, \qquad \operatorname{codim}_{X_n}(Z_{ij}) = \operatorname{codim}_{X_n}(\Psi_{1,n}) + 2 = 1 + 2 = 3$$
(using $\operatorname{codim}_{X_n}(\Psi_{1,n}) = \operatorname{codim}_{X_0}(\Psi_1) = 1$, since $X_n \to X_0$ is smooth). Furthermore, $A^*(\mathcal{B}_1)[z_1, \dots, z_n, \zeta_1, \dots, \zeta_n] \twoheadrightarrow A^*(D_{ij}^\circ) \cong A^*(\mathcal{Y}_{ij}) \twoheadrightarrow A^*(Z_{ij})$ is surjective; combined with Lemma 4.1(2) ($A^*(\mathcal{B}) \twoheadrightarrow A^*(\mathcal{B}_1)$), this proves that $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(Z_{ij})$ is surjective.

**(3)** Since $X_n = X_n^\circ \sqcup \bigsqcup_{i<j} Z_{ij}$ is a finite stratification into pieces with the CKgP, $X_n$ has the CKgP by [CLP24, Proposition 4.2(3)]. $\square$

### 4.4. Thom–Porteous Class of $[Z_{ij}]$ on $X_n$ and Chow Surjectivity

**Theorem 4.4 (Unconditional Proof of [CLP24, Lemma 5.2 (`goodopen`)]).**
*For every $n \le 3$, $X_n$ has the CKgP and the pullback map $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \to A^*(X_n)$ is surjective.*

*Proof.* The CKgP is Proposition 4.3(3). For $n \le 1$, $X_n = X_n^\circ$, so surjectivity is Proposition 4.3(1). Assume $n \in \{2, 3\}$. Pulling back $\mathcal{V} = \pi_*(\mathcal{E}(-3))$ and $\mathcal{L}_k := \eta_k^*\mathcal{L}$ ($c_1(\mathcal{L}_k) = \zeta_k - 3z_k$) to $X_n$, consider for each $1 \le i < j \le n$ the evaluation homomorphism of vector bundles on $X_n$:
$$\Phi_{ij} \colon \mathcal{V}_{X_n} \longrightarrow \mathcal{L}_i \oplus \mathcal{L}_j.$$
Because $\Phi_{ij}$ at a point $(C, p_1, \dots, p_n) \in X_n$ evaluates the four global sections of $\mathcal{O}_P(1) \otimes \gamma^*\mathcal{O}(-3)$ at $p_i$ and $p_j$, its rank is $\le 1$ if and only if $\beta(p_i) = \beta(p_j)$ (since $\mathcal{V} \twoheadrightarrow \mathcal{L}_k$ is surjective at every point, the rank is never $0$). Hence the degeneracy locus $D_1(\Phi_{ij}) \subset X_n$ has underlying reduced substack precisely $Z_{ij} \subset \Psi_{1,n} \subset X_n$.

Crucially, $X_n$ is a smooth quotient stack: $\mathcal{B}^X$ is smooth, $\pi_*(\operatorname{Sym}^2\mathcal{E} \otimes \mathcal{F}^\vee)$ is locally free of rank $32$ with vanishing $R^1$ on $\mathcal{B}^X$, $X_0$ is an open substack of its total space, and marking $n$ distinct points on the universal smooth curve gives a smooth morphism $X_n \to X_0$. By Proposition 4.3(2), the degeneracy locus $Z_{ij}$ is irreducible of codimension
$$\operatorname{codim}_{X_n}(Z_{ij}) = 3 = (4 - 1)(2 - 1),$$
which is the **exact expected codimension** of $D_1(\Phi_{ij})$ for a map from a rank-$4$ bundle to a rank-$2$ bundle! Because $X_n$ is a smooth global quotient stack $[M / G]$ (as an open substack of the closed incidence locus inside the vector-bundle/projective-bundle ambient stack over $\mathcal{B}^X$), its Chow group $A^3(X_n) = A^3_G(M)$ is computed via Edidin–Graham equivariant intersection theory ([EG98]) on finite-dimensional smooth mixed-quotient approximations $M \times_G U$ (where $U \subset V$ is an open subset of a representation on which $G$ acts freely with $\operatorname{codim}_V(V \setminus U) > 3$). Applying the classical Thom–Porteous formula ([Ful98, Theorem 14.4]) to the induced bundle map on the smooth scheme $M \times_G U$ shows that the fundamental cycle of the scheme-theoretic degeneracy locus $D_1(\Phi_{ij})$ in $A^3(X_n)$ equals
$$[D_1(\Phi_{ij})] = \Delta_1^{(3)}\bigl(c(\mathcal{L}_i \oplus \mathcal{L}_j - \mathcal{V}_{X_n})\bigr) = \det \begin{pmatrix} d_1 & d_2 & d_3 \\ 1 & d_1 & d_2 \\ 0 & 1 & d_1 \end{pmatrix} = d_1^3 - 2 d_1 d_2 + d_3 \in A^3(X_n),$$
where $d_k := c_k(\mathcal{L}_i \oplus \mathcal{L}_j - \mathcal{V}_{X_n})$ (equivalently, $c_3(\mathcal{V}_{X_n}^\vee - \mathcal{L}_i^\vee - \mathcal{L}_j^\vee)$). Since $Z_{ij}$ is irreducible and is the support of $D_1(\Phi_{ij})$, we have
$$[D_1(\Phi_{ij})] = m_{ij} [Z_{ij}] \in A^3(X_n)$$
for a positive integer $m_{ij} \ge 1$ (the generic length of $D_1(\Phi_{ij})$ along $Z_{ij}$). Working with rational coefficients, we divide by $m_{ij} > 0$:
$$[Z_{ij}] = \frac{1}{m_{ij}} \bigl(d_1^3 - 2 d_1 d_2 + d_3\bigr) \in A^3(X_n).$$
By Lemma 4.1(3), $c_1(\mathcal{V}), \dots, c_4(\mathcal{V})$ are polynomials in the Casnati–Ekedahl classes $a_1, a_2, a_2', c_2 \in A^*(\mathcal{B})$, and $c_1(\mathcal{L}_k) = \zeta_k - 3z_k \in A^*((\mathbb{P}\mathcal{E}^\vee)^n)$. Therefore $[Z_{ij}]$ lies in the image of $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \to A^*(X_n)$.

Finally, consider the localization exact sequence on $X_n$:
$$\bigoplus_{1 \le i < j \le n} A^{*-3}(Z_{ij}) \xrightarrow{\;\sum \iota_{ij,*}\;} A^*(X_n) \longrightarrow A^*(X_n^\circ) \longrightarrow 0.$$
By Proposition 4.3(1), $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n^\circ)$ is surjective. For any class $\alpha_{ij} \in A^{*-3}(Z_{ij})$, Proposition 4.3(2) writes $\alpha_{ij} = \iota_{ij}^* \phi^*(\tilde{\alpha}_{ij})$ for some $\tilde{\alpha}_{ij} \in A^*((\mathbb{P}\mathcal{E}^\vee)^n)$ (where $\phi \colon X_n \to (\mathbb{P}\mathcal{E}^\vee)^n$ is the natural map). By the projection formula,
$$\iota_{ij,*}(\alpha_{ij}) = [Z_{ij}] \cdot \phi^*(\tilde{\alpha}_{ij}) \in \operatorname{im}\bigl(A^*((\mathbb{P}\mathcal{E}^\vee)^n) \to A^*(X_n)\bigr).$$
Hence $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(X_n)$ is surjective. $\square$

---

## 5. Proof of Theorem 1.1 and Consequences

*Proof of Theorem 1.1.* Part (1) is Corollary 3.2, and Part (2) is Theorem 4.4. With [CLP24, Lemmas 5.2 (`goodopen`) and 5.3 (`s1`)] unconditionally established, the remaining steps of [CLP24, Section 5] proceed without modification:
- [CLP24, Corollary 5.4]: $\mathcal{H}_{4,7,n}^\Diamond = X_n \sqcup Y_n$ has the CKgP, hence $\mathcal{M}_{7,n}^4$ has the CKgP.
- [CLP24, Lemmas 5.5 (`res`), 5.6 (`all`), and 5.7]: using [CL21, Lemmas 4.2, 4.3(1), and 4.8] and [CLP24, Lemma 5.1 (`tot`)], $A^*((\mathbb{P}\mathcal{E}^\vee)^n) \twoheadrightarrow A^*(\mathcal{H}_{4,7,n}^\Diamond)$ is surjective and all classes supported on $\mathcal{M}_{7,n}^4 \setminus \mathcal{M}_{7,n}^3$ are tautological.
- Combining this with [CL22, Lemma 9.9] (for $\mathcal{M}_{7,n}^3$, $n \le 14$) and [CLP24, Section 5.3] (the pentagonal locus $\mathcal{M}_{7,n}^\circ$ via Mukai's orthogonal Grassmannian $\mathrm{OG}(5, 10)$, which is independent of [CL22, Lemma 10.6]) proves that $\mathcal{M}_{7,n}$ has the CKgP and $A^*(\mathcal{M}_{7,n}) = R^*(\mathcal{M}_{7,n})$ for all $n \le 3$.

By [CLP24, Lemma 4.3 (`cycleclass`)], $W_k H^k(\mathcal{M}_{7,n}, \mathbb{Q}) = RH^k(\mathcal{M}_{7,n})$ for all $k \ge 0$ and $n \le 3$. In particular, for $k = 6$ and $n \le 3$, combining $W_6 H^6(\mathcal{M}_{7,n}, \mathbb{Q}) = RH^6(\mathcal{M}_{7,n})$ with [CLP24, Theorem 1.5(1)] (which shows that all boundary pushforwards in $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q})$ are tautological) yields $H^6(\overline{\mathcal{M}}_{7,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{7,n})$ for all $n \le 3$. $\square$

*Remark 5.1 (Downstream Theorems in [CLP24]).* Because Theorem 1.1 restores [CLP24, Theorem 1.10 (`thm:genus7`)] unconditionally, all downstream theorems of [CLP24] that rely on the genus-$7$, $n \le 3$ base case—including Theorems 1.1 ($H^{13}, H^{14}, H^{15}$), 1.5(3) ($H_k(\overline{\mathcal{M}}_{g,n})$ for even $k \le 14$), and 1.7 ($H_{15}$ STE)—are unconditionally restored.

*Remark 5.2 (Relation to Payne Problem 6.1 and $H^6(\overline{\mathcal{M}}_{g,n})$).* For $H^6(\overline{\mathcal{M}}_{7,n})$ specifically, note that the loci $Z_{ij}$ have codimension $3$ in $\mathcal{H}_{4,7,n}^\Diamond$, whose image in $\mathcal{M}_{7,n}$ has codimension $1$; thus their pushforwards are supported in codimension $\ge 4$ and could not even obstruct codimension-$3$ generation, whereas our Thom–Porteous repair establishes full Chow-ring generation $A^*(\mathcal{M}_{7,n}) = R^*(\mathcal{M}_{7,n})$ in **all** codimensions. In the separate unpublished companion manuscript [Comp26], Theorems A and B establish $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q}) = RH^6(\overline{\mathcal{M}}_{g,n})$ for $g \in \{8, 9\}$ and reduce $g = 7$ to $n \le 3$ via twisted homological stability. Conditional on [Comp26, Theorems A and B] (which are not proved or audited here), Theorem 1.1 closes the final $g = 7, n \le 3$ base case of Payne's Problem 6.1 ([Pay26, Section 6]).

---

## 6. Exact Zero-Float Verification Summary

The standalone verification script `track82_verify.py` (included in `supplement.zip`, zero floating-point arithmetic, pure `stdlib` + `sympy`) passes under both `python3 -W error` ($0.74\,\mathrm{s}$) and `SYMPY_GROUND_TYPES=python python3 -W error` ($0.72\,\mathrm{s}$), certifying:
1. **Bundle splittings and section counts** on $\Sigma_2$, $\Sigma_3$, and $\Psi_1$ (`verify_bundle_counts`): exact splittings of $\operatorname{Sym}^2(E)(-6)$ and $\operatorname{Sym}^2(E)(-4)$, $(h^0, h^1)_P$, curve degrees $16$ and $24$, $h^0(C, W_6|_C) = 10$, Koszul ideal cohomology $(1, 1)$ and $(4, 0)$, restriction ranks ($10$ on $\Sigma_2, \Sigma_3$ vs. $9$ on $\Psi_1$), and $\deg W_6|_C(-\Gamma) \ge 13 > 12$ for $0 \le n \le 3$.
2. **Casnati–Ekedahl formulas and inversion** on $\mathcal{B}_{(3,3,4),(4,6)}$ (`verify_ce_and_v`): exact forward formulas (including $a_2 = r_2 + r_1 t - 33c_2$) and exact bidirectional inversion recovering $r_1, r_2, t, m, v$ from $(a_1, a_2, a_2', b_1, b_2', c_2)$.
3. **Chern classes of $\mathcal{V} = \pi_*\mathcal{E}(-3)$ and Thom–Porteous identity** (`verify_ce_and_v`, `verify_thom_porteous`): exact expressions for $c_1(\mathcal{V}), \dots, c_4(\mathcal{V})$ in both HN and CE bases, and $\Delta_1^{(3)}(d) = d_1^3 - 2d_1 d_2 + d_3 = c_3(\mathcal{V}^\vee - \mathcal{L}_i^\vee - \mathcal{L}_j^\vee)$.
4. **Global admissibility of the explicit $\Psi_1$ counterexample** (`verify_curve_admissibility`): section bidegrees and bases of $H^0(P, W_6)$ ($10$) and $H^0(P, W_4)$ ($22$), exact Gröbner-basis smoothness over $\mathbb{Q}$ on all $6$ affine charts covering $P = \mathbb{P}(\mathcal{O}^{\oplus 2} \oplus \mathcal{O}(-1))$, $\gcd(s^2 + t^2, s^4 + t^4) = 1$ finiteness of the degree-$4$ cover, relative-duality/Koszul certification of geometric connectedness/irreducibility, genus $7$, and CE splitting types $E = (3,3,4), F = (4,6)$, and exact $W_6, W_4$ evaluation ranks ($1/2, 2/2$, combined $3/4$) at $(p_1, p_2)$.
5. **Local scheme-theoretic rank drop and $\Psi_0$ non-coincidence** (`verify_local_rank_drop`, `verify_psi_zero`): exact Gröbner-basis check over $\mathbb{Q}$ showing that on the localized product chart the $2 \times 2$ minors of $\Phi_{ij}$ generate the smooth codimension-$3$ ideal $(z_1, z_2, y_2 - y_1)$, intersecting $C \times C$ in the reduced pair $(p_1, p_2)$, and algebraic proof that every distinct pair on $\Psi_0$ has evaluation rank $2$.

---

## References

- **[CL21]** S. Canning and H. Larson, *The Chow rings of the moduli spaces of curves of genus 7, 8, and 9*, Journal of Algebraic Geometry **33** (2024), no. 1, 55–116 (arXiv:2104.05820v2).
- **[CL22]** S. Canning and H. Larson, *On the Chow and cohomology rings of moduli spaces of stable curves*, arXiv:2208.02357v2.
- **[CLP24]** S. Canning, H. Larson, and S. Payne, *Extensions of tautological rings and motivic structures in the cohomology of $\overline{\mathcal{M}}_{g,n}$*, Forum of Mathematics, Pi (arXiv:2307.08830v3).
- **[Comp26]** *Tautological Generation of $H^6(\overline{\mathcal{M}}_{g,n}, \mathbb{Q})$ for Genera $8$ and $9$, Reduction of Genus $7$ to $n \le 3$, and a Counterexample to a Casnati–Ekedahl Evaluation Lemma*, unpublished companion manuscript (`papers/track81_mgn_h6_g8_g9/paper.md`, Theorems A and B).
- **[EG98]** D. Edidin and W. Graham, *Equivariant intersection theory*, Inventiones Mathematicae **131** (1998), 595–634.
- **[Ful98]** W. Fulton, *Intersection Theory*, 2nd ed., Ergebnisse der Mathematik und ihrer Grenzgebiete, vol. 2, Springer-Verlag, Berlin, 1998.
- **[Pay26]** S. Payne, *On the Hodge and Tate conjectures for moduli spaces of curves*, arXiv:2605.20453v2.
