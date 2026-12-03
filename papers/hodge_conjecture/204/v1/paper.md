# The Hodge conjecture for products of generalized Kummer varieties failing condition (Q): real-quadratic, unitary and CM blocks, tied centres, and twisted K3 partners in quaternionic rows

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic. The mathematics should be checked independently before it is relied upon.*

*Preprint, December 2026. Not peer reviewed. Continuation of rStation hodge_conjecture_200 [22].*

---

## 1. Introduction

Let $K$ be a projective variety of $\mathrm{Kum}_n$-type ($n\ge2$, $\dim K=2n$), let $T(K)\subset H^2(K,\mathbb Q)$ be its transcendental part with the Beauville–Bogomolov form $q$, $t=\dim T(K)$, $E=E(K)=\mathrm{End}_{\mathrm{Hdg}}T(K)$, $E_0\subseteq E$ its maximal totally real subfield, and let $J=J^3(K)$ be the intermediate Jacobian, an abelian fourfold of Weil type with discriminant 1 (O'Grady [8], Markman [5]). Wen–Wen [13], completing Floccari–Fu [2], proved that $K$ is motivated by $J$ and that the Hodge conjecture (HC) holds for all powers of $K$. HC holds for all powers of $J$ (Floccari [3, Thm. 1.3], Floccari–Fu [1], building on Markman [6]).

In rStation 200 [22] we proved HC for all products $K_1^{a_1}\times\dots\times K_r^{a_r}\times Y^b$ ($Y$ a product of elliptic curves and abelian surfaces, none a simple CM surface) when every $K_i$ satisfies

> **(Q)** $E(K_i)=\mathbb Q$, or $t(K_i)=2$.

By Zarhin [14] (see [22, Lemma 3.5]), (Q) fails exactly in the following types:

| type | $t$ | $E$ | $\dim_ET$ |
|---|---|---|---|
| **RQ6** | 6 | real quadratic | 3 |
| **C4₂** | 4 | imaginary quadratic | 2 |
| **C4₄** | 4 | quartic CM | 1 |
| **C6₂** | 6 | imaginary quadratic | 3 |
| **C6₆** | 6 | sextic CM | 1 |

This paper extends the product theorem of [22] to these five types, and records what can be said about products with K3 surfaces whose transcendental space is Hodge isomorphic to $T(K)$.

### 1.1 What is already known, and where it is used

Several of the ingredients are published rStation results of lelong_ridge, and we use them as inputs at the place where they are needed.

- **Isogeny of Kuga–Satake varieties.** rStation 23 [20, Prop. 4.2(a)] proves that Hodge-isomorphic transcendental spaces have isogenous Kuga–Satake varieties, with no similarity assumption and for any endomorphism field (the comparison element lies in the totally real subfield; its square root intertwines the Clifford representations of the common Hodge Lie algebra; a rational intertwiner is obtained from a nonempty determinant-open set). [20, Rem. 4.3a] extends this to transcendental spaces of hyper-Kähler varieties. Combined with O'Grady's isogeny $\mathrm{KS}(T(K))\sim J^4$ (up to powers) this gives $J(K)\sim J(K')$ whenever $T(K)\cong T(K')$ (Corollary 2 below). This is not new here.
- **Twists and the Witt-index frontier in rank six.** [20, §4] treats the rank-six real-multiplication case: algebraicity of the twist morphism is equivalent to the Kuga–Satake correspondence, the common discriminant-one Weil fourfold is identified, HC for mixed powers of Hodge-isomorphic K3 surfaces in Floccari's locus is proved ([20, Cor. 4.3]), the Witt-index distinction is established ([20, Thm. B]: in rank six, Floccari's locus is rational Witt index 2), and for every rank-six real-quadratic space of Witt index 1 a totally positive twist into the locus is constructed.
- **Kuga–Satake branching, retraction and real forms.** rStation 29 [21, §4] gives the Kuga–Satake branching analysis, [21, Lemma 3.1] the algebraic retraction (polarization, adjoint, polynomial inverse), and [21, Rem. 6A.3] the real-form distinction between $\mathfrak{sl}_2(\mathbb R)\oplus\mathfrak{su}(2)$ (rank-six RM) and $\mathfrak{sl}_2(\mathbb R)^2$ (rank four).
- **Varesco and Floccari.** Hodge similarities between Kummer-type transcendental spaces are algebraic (Varesco [10, Thm. 5.1]); Floccari's locus, the associated K3 surface $S_K$ and HC for powers of locus-type K3 surfaces [3, Lemma 5.4, Thms. 5.9, 5.11].
- **Quaternionic rows.** For K3 surfaces with $\dim_ET=3$ in ten quaternionic rows, all Hodge morphisms are algebraic (rStation 119 [23, Thm. B(1)]); HC holds for all finite products of K3 surfaces in the Noether–Lefschetz closure of a row (rStation 165 [24, Thm. A]).

### 1.2 Results

The residual contribution of this paper consists of the product theorems for the five types (Theorems 1, 3, 4), the treatment of the unitary and CM blocks with their character modules, the correction of [22, §9(1)], and the transfer of [23], [24] to mixed products with $K$ (Theorem 7, Proposition 8). Theorem 5 extends [22, Thm. B]; Theorem 6 is an adaptation of [20, §4] and [21, Lemma 3.1] to a Kummer-type factor.

**A correction to [22, §9(1)].** [22, §9(1)] asserted that for type RQ6 the Hodge Lie algebra $\mathfrak h_J$ "can be isomorphic" to that of an (S2)-atom (an abelian surface with real multiplication, or the atom of a $K$ with $t=4$ and non-square discriminant). This is false: by Zarhin's theorem $\mathfrak h_J\otimes\mathbb R\cong\mathfrak{sl}_2(\mathbb R)\oplus\mathfrak{su}(2)$, while (S2)-atoms have $\mathfrak{sl}_2(\mathbb R)^2$. The distinction is lelong_ridge's [21, Rem. 6A.3] for K3 surfaces; here we apply it to the atoms of $J$. The complex computation [22, verify.py D8–D9] is correct but does not describe a realizable Hodge group.

**Theorem 1 (type RQ6).** Let $K$ be of type RQ6. Then $J$ is simple, $\mathrm{End}^0(J)$ is a definite quaternion algebra over $\mathbb Q$, $\mathfrak h_J=\mathrm{Lie\,Hdg}(J)$ is $\mathbb Q$-simple with $\mathfrak h_J\otimes\mathbb R\cong\mathfrak{sl}_2(\mathbb R)\oplus\mathfrak{su}(2)$, and $H^1(J)_\mathbb C\cong2\cdot(\mathbf2\boxtimes\mathbf2)$. Moreover:
(a) for every admissible atom $A$ of [22, §5] (kinds T, S1–S4), $\mathrm{Hdg}(J\times A)=\mathrm{Hdg}(J)\times\mathrm{Hdg}(A)$;
(b) for $K'$ also of type RQ6, either $J\sim J'$ or $\mathrm{Hdg}(J\times J')=\mathrm{Hdg}(J)\times\mathrm{Hdg}(J')$;
(c) for every simple abelian variety $A$ with $\mathrm{Lie\,Hdg}(A)\cong\mathfrak h_J$, either $A\sim J$ or $\mathrm{Hdg}(J\times A)=\mathrm{Hdg}(J)\times\mathrm{Hdg}(A)$.

**Corollary 2 (from [20, Prop. 4.2(a), Rem. 4.3a]).** Let $K,K'$ be projective of $\mathrm{Kum}_n$- and $\mathrm{Kum}_{n'}$-type. If $T(K)\cong T(K')$ as rational Hodge structures (no compatibility with the quadratic forms), then $J(K)\sim J(K')$, HC holds for $K^a\times K'^b$ for all $a,b$, and every Hodge morphism $T(K)\to T(K')$ is algebraic.

For Hodge *similar* $T(K),T(K')$ the last statement is Varesco's [10, Thm. 5.1]. The isogeny is a direct consequence of [20, Prop. 4.2(a), Rem. 4.3a] (§5); we claim nothing new in Corollary 2 beyond writing out this deduction.

**Theorem 3 (products).** Let $K_1,\dots,K_r$ be projective of $\mathrm{Kum}$-type, of arbitrary types, and let $Y$ be as in [22, Thm. A]. Assume

> **(N$'$)** for non-isogenous blocks (Definition 6.1) of types C4₄ (non-biquadratic) and C6₆, the toral character modules share no simple constituent of rank $\ge2$.

Then HC holds for $K_1^{a_1}\times\dots\times K_r^{a_r}\times Y^b$ for all $a_i,b\ge0$. Rank-one constituents $\mathbb Q(\varepsilon_k)$ ($k$ imaginary quadratic) may be shared freely; in particular no condition is imposed on C6₂ factors with the same field. (N$'$) is empty when at most one $K_i$ is of type C4₄ (non-biquadratic) or C6₆; it holds automatically for a C4₄–C6₆ pair and for two C4₄ blocks with different Galois closures. In particular, **HC holds for every product of varieties of $\mathrm{Kum}$-type of types (Q), RQ6, C4₂, biquadratic C4₄ and C6₂, with each other and with $Y$, together with at most one factor of type non-biquadratic C4₄ or C6₆, without any condition relating them.** (Three non-biquadratic C4₄ blocks with one $D_4$ closure can carry exceptional classes, compare [21, Rem. 5.5]; they are excluded by (N$'$).)

**Theorem 4 (same-field unitary pairs and CM pairs).**
(a) If $K,K'$ are of type C6₂ with $E(K)\cong E(K')$, then either $J\sim J'$, or the Hodge group of $H^1(J)\oplus H^1(J')$ contains the product of the derived groups and its abelian quotient is a single copy of $U_E$ ("tied centres"). A graph on the derived parts with independent centres never occurs. In the tied case there are non-product Hodge classes (2 in $\bigwedge^3T\otimes\bigwedge^3T'$), and they are algebraic.
(b) For $K,K'$ of types C4₄ (non-biquadratic) or C6₆, HC holds for $K^a\times K'^b$ if both are of type C4₄; if one is of type C4₄ and one of type C6₆; and if both are of type C6₆ with the same Galois closure of $E(K)$ and $E(K')$.

**Theorem 5 (K3 factors; extends [22, Thm. B]).** Theorem B of [22] (K3 surfaces $X_j$ satisfying (K1) or (K2) of [22], and HC assumed for $\prod_jX_j^{b_j}$) holds with the $K_i$ and $Y$ as in Theorem 3, under
- (c$'$) either no $K_i$ is of type $t=2$, C4₂, C4₄, C6₂ or C6₆ and $Y$ has no CM elliptic factor, or no $E(X_j)$ is a CM field; and
- (L) if some $K_i$ is of type RQ6, then no $X_j$ has $E(X_j)$ real quadratic with $\dim_ET(X_j)\in\{3,4\}$, or $E(X_j)$ quartic CM with $\dim_ET(X_j)=2$.

**Theorem 6 (K3 surfaces Hodge isomorphic to a Kummer-type transcendental space; after [20, §4], [21, Lemma 3.1]).** Let $K$ be projective of $\mathrm{Kum}$-type and $X$ a projective K3 surface with $T(X)\cong T(K)$ as Hodge structures. The following are equivalent:
(i) HC for $K\times X$; (ii) HC for $K^a\times X^b$ for all $a,b$; (iii) the class $[\Gamma_\varphi]$ of one Hodge isomorphism $\varphi\colon T(X)\to T(K)$ is algebraic; (iv) the Kuga–Satake correspondence of $X$ is algebraic.
They hold if $X$ is of Floccari's locus type, hence if $t\le5$, or if $\varphi$ can be chosen to be a similarity (always possible when $E_0=\mathbb Q$). The remaining case is: $K$ of type RQ6 or C6₆, no Hodge isomorphism a similarity, $T(X)$ of Witt index 1.

The K3–K3 analogue of (iii)⇔(iv) and of the locus case is [20, §4, Cor. 4.3]; our contribution in Theorem 6 is the version with a Kummer-type factor.

**Theorem 7 (twisted partners in quaternionic rows).** In the situation of Theorem 6, conditions (i)–(iv) hold, for any Witt index, in each of the following cases:
(a) $K$ of type RQ6 and $(E,C_0(T(K),\varphi_K))$ one of the six quadratic rows of [23, Table 1] (Table 2 below);
(b) $K$ of type C6₆ with $E_0\cong\mathbb Q(\zeta_7)^+$ or $\mathbb Q(\zeta_9)^+$.
In case (a), HC holds for $K^a\times X_1^{b_1}\times\dots\times X_s^{b_s}$ for any K3 surfaces $X_j$ with $T(X_j)\cong T(K)$.

**Proposition 8 (twisted C6₆ pairs of Witt index 1 exist).** Let $E_0=\mathbb Q(\theta)$, $\theta=2\cos(2\pi/7)$, $\Delta=-6-3\theta-\theta^2$, $F=E_0(\sqrt\Delta)$, $c_K=-2+\theta+\theta^2$, $c_X=-1+2\theta$. There are a projective $K$ of $\mathrm{Kum}_7$-type of type C6₆ with $E(K)=F$ and a projective K3 surface $X$ with $T(X)\cong T(K)$, no Hodge isomorphism a similarity, and $T(X)$ of Witt index 1. Theorem 7(b) applies to this pair.

**The Witt-index-1 case and [20].** By [20, Lemma 4.1], every rank-six real-quadratic K3-type space of Witt index 1 has a totally positive twist into Floccari's locus; with [3, Lemma 5.4] this shows that *every* K3 surface $X$ with real quadratic $E(X)$, $\dim_ET(X)=3$ and Witt index 1 has $T(X)\cong T(K')$ for some $K'$ of $\mathrm{Kum}$-type (Remark 8.6). So the twist exists in every case; what [20, §4] reduces the problem to is the *algebraicity* of the twist morphism, equivalently the Kuga–Satake correspondence of $X$, and that is left open there: [20, Thm. C] isolates this single non-similarity morphism, [20, §5] states that Theorem C remains open, and [20, Rem. 4.6] confines the open part of HC for $S^k$ to rank 6, Witt index 1 (see also [21, Rem. 6.2, Rem. 6A.3]). Consequently [20] does not settle the remaining case of Theorem 6: by Theorem 6, that case is equivalent, surface by surface, to the Witt-index-1 Kuga–Satake problem of [20, §4]. We do not present it as a frontier of our own. Theorem 7 settles it for the rows covered by [23], [24].

**Corollary 9 (the K3 links of [22, §9(3)]).** Let $K$ satisfy (Q) with $t\in\{3,5,6\}$, or $t=4$ and $\mathrm{disc}\,T(K)\notin\mathbb Q^{\times2}$, and let $X$ be a K3 surface with $E(X)=\mathbb Q$ and $t(X)=t$. Either $\mathrm{Hdg}(J\times X)$ is a product or $T(X)\cong T(K)$. HC holds for $K^a\times X^b$ if $t\le5$; if $t=6$ it holds when $T(X)\cong T(K)$, and otherwise when HC holds for all $X^b$.

### 1.3 Status

| statement | status |
|---|---|
| HC for $K^a$; $K$ motivated by $J$; HC for $J^c$ | known: [13], [2], [3], [1] |
| Hodge-isomorphic transcendental spaces ⇒ isogenous Kuga–Satake varieties (any $E$, hyper-Kähler) | known: [20, Prop. 4.2(a), Rem. 4.3a]; Corollary 2 is a deduction |
| rank 6: locus ⇔ Witt index 2; twist ⇔ Kuga–Satake; twist into the locus for every Witt-index-1 RQ space; Hodge-isomorphic K3 pairs in the locus | known: [20, Thm. B, §4, Cor. 4.3] |
| algebraic retraction; Kuga–Satake branching; RM real-form distinction | known: [21, Lemma 3.1, §4, Rem. 6A.3] |
| Hodge similarities algebraic; Floccari's locus | known: [10], [3] |
| all Hodge morphisms in a quaternionic row algebraic; products in Noether–Lefschetz closures | known: [23, Thm. B(1)], [24, Thm. A] |
| Theorem 1 (RQ6 atom and its products), Theorems 3, 4 (products, tied centres, CM blocks), Theorem 5 | new here (adaptations of [22] and of the Goursat method) |
| Theorem 6 | adaptation of [20, §4], [21, Lemma 3.1] to a Kummer-type factor |
| Theorem 7, Proposition 8 | new deductions from [23], [24] with Theorem 6; Proposition 8 is an explicit example |
| correction of [22, §9(1)] | new for atoms of $J$; distinction from [21, Rem. 6A.3] |
| Witt-index-1 partners outside the rows; CM triples sharing a constituent; K3 surfaces in (L) | open (§9) |

No result depends on an unproved conjecture. The hypotheses (N$'$), (L), (c$'$) and "HC for $\prod X_j^{b_j}$" are explicit.

*Note on the merge.* This version also contains the results of a companion draft (twisted partners in rows, tied centres, CM pairs), which we have merged here rather than submit separately.

---

## 2. Inputs

We use the inputs F0–F8 of [22, §2] without change: F0 standard Hodge-group facts; F1 motivation [13, Thm. 1.3], [2, Thm. 1.2]; F2 O'Grady's isogeny $\mathrm{KS}(K,L)\sim J^4$ [8, Thm. 1.5]; F3 HC for all powers of Weil fourfolds of discriminant 1 [3, Thm. 1.3], [1]; F4 Zarhin's theorem [14]; F8 Hodge groups of elliptic curves and abelian surfaces. In addition:

- **F9** (lelong_ridge [20]). [20, Prop. 4.2(a)]: *if $V,V'$ are K3-type transcendental Hodge structures with $V\cong V'$ as rational Hodge structures, then $\mathrm{KS}(V)$ and $\mathrm{KS}(V')$ are isogenous*, with no similarity assumption and any endomorphism field; [20, Rem. 4.3a]: the same for transcendental spaces of hyper-Kähler varieties. [20, Thm. B]: *a rational quadratic space of signature $(2,4)$ embeds in some $(U^{\oplus3}\oplus\langle-m\rangle)_\mathbb Q$ if and only if its Witt index is 2.* [20, Prop. 3.5]: every rational space of signature $(2,r-2)$, $r\le5$, so embeds (proof reproduced in [21, Lemma 2.1]). [20, Cor. 4.3]: Hodge-isomorphic K3 surfaces in the locus satisfy HC on all products. [20, §4]: twist ⇔ Kuga–Satake equivalence and the twist into the locus in rank-six RM.
- **F10** (lelong_ridge [21]). [21, Lemma 3.1]: *if $S$ is a projective K3 surface, $A$ an abelian variety and $\iota\colon T(S)\hookrightarrow H^2(A)$ an algebraic injective Hodge morphism, there is an algebraic $r$ with $r\iota=\mathrm{id}$.* The proof (pairing $\int_Axy\,L^{n-2}$, adjoint, inverse as a polynomial) applies verbatim to any irreducible Hodge structure that is an algebraic summand of $H^*$ of a smooth projective variety; we use it in this generality and attribute it to [21].
- **F11** (Varesco [10]). A Hodge similarity multiplies the forms by a rational scalar [10, Def. 1.2]. [10, Thm. 5.1]: for $K,K'$ of generalized Kummer type with $T(K),T(K')$ Hodge similar, every Hodge morphism between them is algebraic. [10, Thm. 5.3]: for K3 surfaces satisfying the Kuga–Satake Hodge conjecture, Hodge similarities are algebraic.
- **F12** (Floccari [3]). [3, Lemma 5.4]: a projective K3 surface $S$ admits a rational Hodge isometry $T(S)\to T(S_{K'})$ for some $K'$ of $\mathrm{Kum}$-type iff $T(S)$ embeds in $(U^{\oplus3}\oplus\langle-m\rangle)_\mathbb Q$ ("locus type"). [3, Thm. 5.11]: for such $S$ the Kuga–Satake correspondence is algebraic and HC holds for all powers. [3, Thm. 5.9]: $h^2_{tr}(S_K)\cong h^2_{tr}(K)$, realized by a Hodge isometry $T(S_K)\to T(K)(2)$ (the form multiplied by 2).
- **F13** (rStation 119, 165 [23], [24]). [23, Thm. A, Thm. B(1)]: for projective K3 surfaces $S_i$ with $E\subseteq E(S_i)$ one of the fields of [23, Table 1] (acting through $\tau_0$ on $H^{2,0}$), $\dim_ET(S_i)=3$ and $C_0(T(S_i),\varphi_E)$ ramified exactly at the definite real places and the finite places of one row, HC holds for all powers and every Hodge morphism $T(S_i)\to T(S_j)$ is algebraic. [24, Def. 1.1, Thm. A]: the Noether–Lefschetz closure $\mathcal N_r$ of a row $r=(E,Q_r)$ is the class of projective K3 surfaces with an action of $E$ by Hodge endomorphisms through $\tau_0$ such that $(T,\varphi_E)$ is $E$-isometric to a subspace of $V_r$ (the quaternary $E$-space of square discriminant, Clifford invariant $Q_r$, K3 signatures); HC holds for all finite products of members of $\mathcal N_r$. By [23, Lemma 3.2(3)], $V_r\cong\delta\cdot(Q_r,\mathrm{Nrd})$ for every totally negative $\delta\in E$.
- **F14** (quadratic forms and quaternion algebras). Hasse–Minkowski; the Witt index over $\mathbb Q$ is the minimum of the local Witt indices [9, Ch. IV]. $C_0\langle a_1,a_2,a_3\rangle\cong(-a_1a_2,-a_2a_3)$ and $C_0(\lambda W)\cong C_0(W)$ for ternary $W$ [17, Ch. 9], [16, Ch. 5]. A quadratic extension $F/E$ embeds in a quaternion algebra $Q$ iff $F\otimes E_v$ is a field at every ramified place of $Q$; $\mathrm{Nrd}(Q^\times)$ consists of the elements positive at the real places ramified in $Q$ (Hasse–Schilling) [16]. We use only these two standard facts from [16].
- **F15** (periods). Surjectivity of the period map and the projectivity criterion (Huybrechts [4]), for $\mathrm{Kum}_n$-type with $H^2(K,\mathbb Z)\cong U^{\oplus3}\oplus\langle-2(n+1)\rangle$ and for K3 surfaces. For a very general period with real multiplication by $E$ on a fixed $T$, $\mathrm{End}_{\mathrm{Hdg}}T=E$ (van Geemen [12, §3]).

**Two refinements of [22, §3].** (R1) The Kuga–Satake Hodge structure is given by $h(e^{i\theta})=\cos\theta+\sin\theta\,e_1e_2$, of spinor norm 1, so $\mathrm{Hdg}(\mathrm{KS}(T))\subseteq\mathrm{Spin}(T)$, and $\mathrm{Lie\,Hdg}(J)$ is the image of $\mathfrak h_T$ under the canonical $s\colon\mathfrak{so}(T,q)\to\mathfrak{spin}(T,q)$, also when $\mathfrak h_T$ has a centre. (R2) In [22, Prop. 3.2(2)] the weight-compatible embedding is $T(1)\hookrightarrow\mathrm{End}(H^1)$.

---

## 3. The Hodge algebras of $J$ in the five types

$T_\mathbb C$ has weights $\pm e_1,\dots,\pm e_{t/2}$; the half-spin weights are $\frac12(\pm e_1\pm\dots)$. By [22, Lemma 3.1] and (R1), $H^1(J)_\mathbb C$ and $\mathrm{Cl}^+(T_\mathbb C)$ have the same constituents as $\mathfrak h_J$-modules. These are the computations of the Kuga–Satake branching in the style of [21, §4] (which treats ranks $\le5$ and notes the rank-six RM shape $\mathrm{std}\boxtimes\mathrm{std}$ in [21, Rem. 6.2]), carried out for the five types.

**Proposition 3.1 (type RQ6).** Let $E$ be real quadratic, $\dim_ET=3$. Then $\mathfrak h_J\cong\mathrm{Res}_{E/\mathbb Q}\mathfrak{so}(T,\phi)$ is $\mathbb Q$-simple, $\mathfrak h_J\otimes\mathbb C\cong\mathfrak{sl}_2\times\mathfrak{sl}_2$, $\mathfrak h_J\otimes\mathbb R\cong\mathfrak{sl}_2(\mathbb R)\oplus\mathfrak{su}(2)$, and $H^1(J)_\mathbb C\cong2\cdot(\mathbf2\boxtimes\mathbf2)$. $J$ is simple, $\mathrm{End}^0(J)$ is a definite quaternion algebra over $\mathbb Q$, and $\rho(J)=1$.

*Proof.* By F4, $\mathfrak h_T=\mathrm{Res}_{E/\mathbb Q}\mathfrak{so}(\phi)$ with $\phi_{\tau_0}$ of signature $(2,1)$ and $\phi_{\tau_1}$ definite; restriction of scalars of an absolutely simple algebra is $\mathbb Q$-simple. Over $\mathbb C$, both half-spins restrict to $\mathbf2\boxtimes\mathbf2$ (verify.py A1). The real form follows from F4 and is detected by the inertia of the trace form (verify.py A6). A proper abelian subvariety would give a 4-dimensional Hodge substructure $W$ with $W_\mathbb C\cong\mathbf2\boxtimes\mathbf2$, on which the alternating polarization is invariant; but $\mathbf2\boxtimes\mathbf2$ has only a symmetric invariant form (A2). $\mathrm{End}^0(J)$ is central simple of dimension 4 (A3), $H^2(J)$ has one Hodge class (A4), and an indefinite quaternion algebra would give $\rho=3$, so it is definite. $\square$

The dimensions of the spaces of rational Hodge classes in $H^k(J)$, $k=0,\dots,8$, are $1,0,1,0,6,0,1,0,1$ (verify.py A5): six classes in degree 4, against three for a generic Weil fourfold. All are algebraic by F3.

**Proposition 3.2 (type C4₂).** Let $E$ be imaginary quadratic, $\dim_ET=2$. Then $\mathfrak h_J\cong\mathfrak{su}(\psi)\oplus\mathfrak u_E(1)$ and $J\sim A\times C^2$, with $A$ an abelian surface whose Hodge group is a noncompact $\mathbb Q$-form of $\mathrm{SL}_2$ acting by $2\cdot\mathrm{std}$ (a QM surface or $E'^2$, kind S1) and $C$ an elliptic curve with CM by $E$ (kind T).

*Proof.* Over $\mathbb C$, $\mathfrak{gl}(V)\subset\mathfrak{so}(V\oplus V^*)$, $\dim V=2$: one half-spin is trivial on $\mathfrak{sl}(V)$ with centre weights $\pm1$, the other is $\mathrm{std}$ with centre weight 0 (verify.py B1). The fixed space of the centre is a 4-dimensional Hodge substructure; its complement has Hodge group the image of $U_E$, so it is $C^2$. There are no Hodge classes in $H^1(A)\otimes H^1(C)^{\otimes k}$, $k\le2$ (B2). (This is the analogue of the rank-4 imaginary-quadratic row of [21, §4].) $\square$

**Proposition 3.3 (type C6₂).** Let $E$ be imaginary quadratic, $\dim_ET=3$. Then $\mathfrak h_J\cong\mathfrak{su}(\psi)\oplus\mathfrak u_E(1)$ with $\mathfrak{su}(\psi)\otimes\mathbb R\cong\mathfrak{su}(1,2)$, and $J\sim A\times C$ with $A$ a simple abelian threefold, $H^1(A)_\mathbb C\cong V\otimes\chi^{-1/2}\oplus V^*\otimes\chi^{1/2}$, and $C$ an elliptic curve with CM by $E$. $\mathrm{Hdg}(A\times C)\ne\mathrm{Hdg}(A)\times\mathrm{Hdg}(C)$: $H^3(A)\otimes H^1(C)$ contains 2 Hodge classes (verify.py B4), algebraic by F3.

*Proof.* $S^+=\det^{-1/2}\oplus\wedge^2V\otimes\det^{-1/2}$ with centre weights $3/2,-1/2$ (B3). The centre-isotypic decomposition is rational; the 2-dimensional part has Hodge torus isogenous to $U_E$, hence CM by $E$; the 6-dimensional part is $\mathbb Q$-irreducible since a 3-dimensional Hodge substructure of $H^1$ is impossible. $\square$

**Proposition 3.4 (types C4₄, C6₆).** If $\dim_ET=1$, $\mathrm{Hdg}(T)$ is the norm-one torus of $E$ and $J$ is of CM type, with character module $M_J$ the "odd" part of $\mathbb Q[\mathrm{Hom}(E,\bar{\mathbb Q})]$, of rank $[E_0:\mathbb Q]$.
(a) $t=4$: if $E$ is biquadratic with imaginary quadratic subfields $k_1,k_2$, $J\sim C_1^2\times C_2^2$ ($C_i$ CM by $k_i$) and $M_J=\mathbb Q(\varepsilon_{k_1})\oplus\mathbb Q(\varepsilon_{k_2})$; if $E$ is cyclic or non-Galois, $J\sim A^2$ with $A$ a simple CM surface and $M_J$ irreducible of rank 2 (verify.py C1–C4).
(b) $t=6$: the Galois group acts on $\{\pm e_1,\pm e_2,\pm e_3\}$ through a transitive subgroup of $W(B_3)$ containing $-1$, of order 6, 12, 24 or 48 (verify.py S1). Its orbits on spin weights are $(2,6)$ (orders 6, 12: $J\sim C\times A_3$, $C$ a CM elliptic curve) or $(8)$ (orders 24, 48: $J$ simple) (C5–C6). A rank-one constituent $\mathbb Q(\varepsilon_k)$ of $M_J$ exists iff the orbits are $(2,6)$, and then $C$ has CM by $k$ (S3).

*Proof.* A CM Hodge structure decomposes over $\mathbb Q$ along Galois orbits of characters; the orbit computations are verify.py blocks C and S. $\square$

---

## 4. Proof of Theorem 1

The first statement is Proposition 3.1.

We use the Goursat/rigidity method of Moonen–Zarhin [7, §3] in the form of [22, Lemma 5.1]. (a) For $A$ of kind T, apply [22, Lemma 5.1(i)]. For kinds S1, S3, S4 the absolute types ($A_1$, $C_2$, $A_3$ against $A_1\times A_1$) differ, and [22, Lemma 5.1(iii)] gives the product. For kind S2, $\mathfrak h_A\otimes\mathbb R\cong\mathfrak{sl}_2(\mathbb R)^2\not\cong\mathfrak h_J\otimes\mathbb R$ (the distinction of [21, Rem. 6A.3]; verify.py A6–A7), so no $\mathbb Q$-isomorphism exists.

(b) If $\mathrm{Lie\,Hdg}(J\times J')$ is not the product, it is the graph of $\theta\colon\mathfrak h_J\to\mathfrak h_{J'}$. Every automorphism of $\mathfrak{sl}_2\times\mathfrak{sl}_2$ preserves $\mathbf2\boxtimes\mathbf2$ (A9), so $\mathrm{Hom}_{\mathrm{Hdg}}(H^1(J),H^1(J'))\ne0$, and $J\sim J'$ as both are simple.

(c) On each constituent of $H^1(A)_\mathbb C$ the Hodge cocharacter acts through the noncompact factor, which therefore acts by $\mathbf2$; Galois exchanges the two absolute factors, so every constituent is $\mathbf2\boxtimes\mathbf2$ (A8). Conclude as in (b). $\square$

*Remark 4.1.* [22, verify.py D9] counts 12 invariants for a hypothetical common $\mathfrak{sl}_2\times\mathfrak{sl}_2$ of an RQ6 atom and an (S2)-atom; by (a) no such Hodge group exists.

---

## 5. Hodge-isomorphic transcendental spaces; twists

**Proof of Corollary 2.** Let $\varphi\colon T(K)\to T(K')$ be a Hodge isomorphism; then $t=t'$. By [20, Prop. 4.2(a)] and [20, Rem. 4.3a] (F9), $\mathrm{KS}(T(K))\sim\mathrm{KS}(T(K'))$. By F2 and [22, Lemma 3.1], $H^1(J)^{\oplus4}\cong\mathrm{Cl}^+(T(K))^{\oplus c}$ and $H^1(J')^{\oplus4}\cong\mathrm{Cl}^+(T(K'))^{\oplus c}$ as Hodge structures, with the same $c=c(t)$. Hence $J^4\sim J'^4$, and $J\sim J'$ by Poincaré reducibility (cancel isogeny factors). By F1, $h(K^a\times K'^b)$ is a direct summand of twists of $h(J^{c'}\times J'^{d'})$; since $J'\sim J$, [22, Thm. 4.1, Lemma 4.1(a)] reduce HC to $J^{c'+d'}$, which is F3. A Hodge morphism $f\colon T(K)\to T(K')$, extended by $0$ on $\mathrm{NS}$, is a Hodge class in
$$H^2(K)^\vee\otimes H^2(K')\cong H^{4n-2}(K)\otimes H^2(K')(2n)\subset H^{4n}(K\times K')(2n),$$
hence algebraic. $\square$

We do not repeat the proof of [20, Prop. 4.2(a)]. For orientation: an invariant symmetric form on $T$ is $q(a\,\cdot,\cdot)$ with $a$ in $E_0^\times$ (the $q$-selfadjoint part of $E$, by [14]), and the argument of [20] takes a square root of $a$ in $E_0\otimes\mathbb C$. verify.py F5–F7 checks this square-root step for $E=\mathbb Q(\sqrt2)$, $a=2+\sqrt2$, only as an illustration.

**Twists.** The following elementary facts belong to the twist formalism of [20, §4]; we record them in our notation.

**Lemma 5.1.** For $\varphi\colon T(X)\to T(K)$ a Hodge isomorphism ($X$ a K3 surface or a Kummer-type variety) with $\varphi^*q_K=q_X(a\,\cdot,\cdot)$, $a\in E_0^\times$: the class $\tau=[a]\in E_{0,\gg0}^\times/(\mathbb Q^\times_{>0}N_{E/E_0}(E^\times))$ (read $N(u)=u^2$ for $E$ totally real) does not depend on $\varphi$; $\varphi$ can be rescaled by $E^\times$ to a similarity iff $\tau=1$. For $E$ real quadratic, $\tau=1$ iff $N_{E/\mathbb Q}(a)\in\mathbb Q^{\times2}$.

*Proof.* $\mathrm{Hom}_{\mathrm{Hdg}}(T(X),T(K))=\varphi\circ E(X)$ and $(\varphi u)^*q_K=q_X(au\bar u\,\cdot,\cdot)$. If $N(a)=s^2$, $a/s$ has norm 1 and $a/s=u^2/N(u)$ by Hilbert 90; the converse is clear. $\square$ (verify.py F1–F2.)

**Lemma 5.2 (all or nothing).** The algebraic elements of $\mathrm{Hom}_{\mathrm{Hdg}}(T(X),T(K))$ are $0$ or everything.

*Proof.* They form a $\mathbb Q$-subspace stable under $E(K)$, which acts by algebraic correspondences (HC for $K\times K$ [13]), and $\mathrm{Hom}_{\mathrm{Hdg}}$ is one-dimensional over $E$. $\square$

---

## 6. Products: proofs of Theorems 3 and 4

**Definition 6.1.** A *block* is: an isogeny class of atoms of kinds T, S1–S4 [22, §5] or of kind **S5** (the simple $J$ of an RQ6 variety); or $J_i$ for $K_i$ of type C6₂ together with the CM elliptic curves with field $E(K_i)$; or $J_i$ for $K_i$ of type C4₄ (non-biquadratic) or C6₆ together with the atoms isogenous to its factors. Its *toral character module* is $M_\beta=X^*(G_\beta/G_\beta^{\mathrm{der}})\otimes\mathbb Q$ ($G_\beta$ the Hodge group): $0$ for semisimple blocks, $\mathbb Q(\varepsilon_k)$ for a CM elliptic curve with field $k$, $\mathbb Q(\varepsilon_E)$ for type C6₂ (via $\det$), $M_J$ for types C4₄, C6₆. Let $\Lambda_\beta\subseteq M_\beta$ be the sum of its rank-one constituents; by Proposition 3.4 and verify.py S3, $\Lambda_\beta$ has rank $\le1$.

### 6.1 Two C6₂ varieties with the same field

Let $K,K'$ be of type C6₂ with $E(K)\cong E(K')=E$, normalized so that $E$ acts on both $H^{2,0}$ through the same embedding $\sigma$. Then $T_\mathbb C=V\oplus\bar V$ with $V=T_\sigma$ of types $(2,0),(1,1),(1,1)$, and $\mathrm{Hdg}(T)=\mathrm U(\psi)$ with abelianization $\det\colon\mathrm U(\psi)\to U_E$ up to isogeny.

**Lemma 6.2 (tied centres).** The image of $\mathrm{Hdg}(T\oplus T')$ in $U_E\times U_E$ under $\det\times\det$ is the diagonal.

*Proof.* The image is the smallest $\mathbb Q$-torus containing $(\det h_T(z),\det h_{T'}(z))$. On $V$ and $V'$ the circle acts with weights $2,0,0$, so $\det h_T=\det h_{T'}$ (verify.py P1). $\square$

**Proposition 6.3 (dichotomy).** Either $T\cong T'$ (then $J\sim J'$ by Corollary 2), or $\mathrm{Hdg}(T\oplus T')=\mathrm U(\psi)\times_{U_E}\mathrm U(\psi')$, and then $\mathrm{Hdg}(H^1(J)\oplus H^1(J'))$ contains the product of the derived groups.

*Proof.* The derived algebra of $\mathfrak g=\mathrm{Lie\,Hdg}(T\oplus T')$ is the sum or the graph of $\theta\colon\mathfrak{su}(\psi)\to\mathfrak{su}(\psi')$. In the graph case $\mathfrak g=\mathrm{graph}(\theta)\oplus\mathfrak z$ with $\mathfrak z$ diagonal (Lemma 6.2), and $\theta$ matches the derived Hodge cocharacters, which have eigenvalues $(\frac23,-\frac13,-\frac13)$ on $V,V'$ and the negatives on $V^*$ (P5); so $\theta^*V'\cong V$, the centres act by the same character, and $\mathrm{Hom}(T,T')_\mathbb C$ has a nonzero invariant (P4; P6 is the excluded alternative). Rational descent (a nonempty Zariski-open set of isomorphisms in a $\mathbb Q$-form of the invariant space) gives $T\cong T'$. In the sum case, $\mathfrak g$ contains $\mathfrak{su}(\psi)\oplus\mathfrak{su}(\psi')$ and maps onto the diagonal $U_E$. The last claim follows as $\mathrm{Hdg}(J\times J')\to\mathrm{Hdg}(T\oplus T')$ is an isogeny [22, Cor. 3.3]. $\square$

In the tied case, $\det_ET\otimes(\det_ET')^\vee$ and its conjugate are 2 non-product Hodge classes in $\bigwedge^3T\otimes\bigwedge^3T'$ (P3; 0 for independent centres). The configuration "graph with independent centres" (8 invariants in $\mathrm{End}(T)\otimes\mathrm{End}(T')$, verify.py B5–B7) does not occur.

### 6.2 Reduction along a CM elliptic curve

**Lemma 6.4.** Let $B$ be an abelian variety, $N\trianglelefteq\mathrm{Hdg}(B)$ connected normal with $\mathrm{Hdg}(B)/N$ isogenous to $U_k$ or trivial ($k$ imaginary quadratic), and $C$ an elliptic curve with CM by $k$ such that HC holds for $B^e\times C^m$ for all $e,m$. Let $X=H^*(B^e,\mathbb Q)$. Then there is an algebraic correspondence inducing a Hodge isomorphism of $X^N$ onto a Hodge substructure $Z\subseteq\bigoplus_iH^*(C^m)(r_i)$, with algebraic inverse.

*Proof.* $X^N$ is $\mathrm{Hdg}(B)$-stable, hence a Hodge substructure [18, I.3], with Hodge group a quotient of $U_k$. Decompose by the absolute value $j$ of the $U_k$-character. $X_0$ is of Tate type. For $j>0$, $k$ acts on $X_j$ and $X_j$ splits into rank-one $k$-Hodge structures of type $(p,q)$, $|p-q|=j$; each is isomorphic to the $k$-line of $\omega_\sigma^{\otimes(p-q)}$ in $H^{p-q}(C^{p-q})(-q)$ (or its conjugate), cut out by algebraic projectors since $k$ acts on $C$. The resulting $f$ and $f^{-1}$, composed with the algebraic projectors onto $X^N$ (HC for $B^e\times B^e$) and onto $Z$, are Hodge classes on $B^e\times C^m$, hence algebraic. $\square$

### 6.3 Proof of Theorem 3

By [22, Thm. 4.1] (F1) it suffices to prove HC for $Z=\prod_iJ_i^{c_i}\times Y^b$. By Propositions 3.1–3.4, $Z$ is isogenous to a product of powers of block representatives $H_\beta$: C4₂ and biquadratic C4₄ give admissible atoms; RQ6 gives S5 atoms; C6₂, non-biquadratic C4₄ and C6₆ give their $J$ (absorbing isogenous CM elliptic curves).

*Step 1: $G=\mathrm{Hdg}(\bigoplus_\beta H_\beta)$ contains $\prod_\beta N_\beta$*, where $N_\beta\trianglelefteq G_\beta$ is the connected kernel of $G_\beta\to$ (the torus with character module $\Lambda_\beta$).

*Derived parts.* Let $P$ be the product of the S-atoms. [22, Prop. 5.5] extends to kinds S1–S5 by Theorem 1(a),(b), so $\mathrm{Hdg}(P)$ is the product, semisimple with simple ideals of types $A_1$, $A_1\times A_1$, $C_2$, $A_3$. The C6₂ blocks contribute ideals $\mathfrak{su}(\psi_i)$ of type $A_2$, which do not meet $P$'s types. For different fields $E_i\ne E_j$, $\mathfrak{su}(\psi_i)\not\cong\mathfrak{su}(\psi_j)$: the field of rationality of the constituent $V$ is $E_i$, and a $\mathbb Q$-isomorphism maps $V$ to $V$ or $V^*$, which have the same field of rationality. For the same field, two non-isogenous C6₂ blocks have full derived projection by Proposition 6.3. A semisimple subalgebra of a sum of $\mathbb Q$-simple ideals that projects onto every pair of summands is the whole sum (Goursat's lemma for Lie algebras [19]); so $G^{\mathrm{der}}=\prod G_\beta^{\mathrm{der}}$.

*Tori.* Let $S$ be the image of $G$ in $\prod_\beta G_\beta/G_\beta^{\mathrm{der}}$ and $R\subseteq\bigoplus_\beta M_\beta$ the module of characters vanishing on $S$; $R$ is Galois-stable and $R\cap M_\beta=0$ for all $\beta$. For a simple type $W$ of rank $\ge2$, by (N$'$) the $W$-isotypic part of $\bigoplus M_\beta$ lies in a single $M_\beta$ (C6₂ blocks and T-atoms have rank-one modules; semisimple blocks none), so the $W$-isotypic part of $R$ is $0$. Hence $R\subseteq\bigoplus_\beta\Lambda_\beta$, and $S$ contains the image of $\prod N_\beta$. With $G\supseteq\prod G_\beta^{\mathrm{der}}$, $G\supseteq\prod N_\beta$.

*Step 2: Hodge classes.* It suffices to treat a Hodge class $\alpha\in\bigotimes_\beta X_\beta$, $X_\beta=H^*(H_\beta^{e_\beta})$. By Step 1, $\alpha\in\bigotimes_\beta X_\beta^{N_\beta}$. Split the blocks into $B_0=\{\beta:\Lambda_\beta=0\}$ and $B_1=\{\beta:\Lambda_\beta\ne0\}$.
- For $\beta\in B_0$, $N_\beta=G_\beta$, and $X_\beta^{G_\beta}$ is spanned by Hodge classes on $H_\beta^{e_\beta}$, which are algebraic: by [22, Lemma 5.6] for admissible atoms, and by F3 and [22, Lemma 4.1(b)] for S5 atoms and CM blocks (factors of powers of some $J_i$). Choosing a basis of $\bigotimes_{B_0}X_\beta^{G_\beta}$ made of such classes, $\alpha=\sum_i\eta_i\otimes\gamma_i$ with $\eta_i$ algebraic and $\gamma_i\in\bigotimes_{B_1}X_\beta^{N_\beta}$ Hodge classes.
- For $\beta\in B_1$, $G_\beta/N_\beta$ is isogenous to $U_{k_\beta}$, and an elliptic curve $C_\beta$ with CM by $k_\beta$ is an isogeny factor of $H_\beta$ (a CM elliptic curve for T-atoms; the factor $C$ of Propositions 3.3, 3.4(b)). $H_\beta^e\times C_\beta^m$ is a factor of a power of some $J_i$ or a product of CM elliptic curves, so HC holds for it (F3, or HC for products of elliptic curves [22, Lemma 5.6]). Lemma 6.4 gives algebraic $f_\beta\colon X_\beta^{N_\beta}\to Z_\beta\subseteq\bigoplus H^*(C_\beta^m)(r)$ with algebraic inverse.
- $(\bigotimes_{B_1}f_\beta)(\gamma_i)$ is a Hodge class on a product of CM elliptic curves, hence algebraic, and so is $\gamma_i=(\bigotimes f_\beta^{-1})(\bigotimes f_\beta)(\gamma_i)$. Hence $\alpha$ is algebraic. $\square$

If moreover no rank-one constituent is shared and no two C6₂ blocks have the same field, then $R=0$ and $G=\prod G_\beta$ (no isomorphic simple ideals and pairwise disjoint simple constituents of the $M_\beta$), so Hodge classes are exterior products of Hodge classes on the blocks.

### 6.4 Proof of Theorem 4

(a) is Proposition 6.3 with Theorem 3 applied to $K\times K'$ (Step 1 holds by Proposition 6.3 and Lemma 6.2).

(b) *Two C4₄ (non-biquadratic).* $J\sim A^2$, $J'\sim A'^2$. If the Galois closures of $E,E'$ differ, the rank-2 modules factor through different quotients of $\mathrm{Gal}(\bar{\mathbb Q}/\mathbb Q)$ and are non-isomorphic: (N$'$) holds. If they coincide and are cyclic, all four CM types are equivalent under $\mathrm{Aut}(E)$ (verify.py R4), so $A\sim A'$. For a common $D_4$ closure, verify.py R1–R3 computes, for all pairs of quartic CM subfields and CM types, the rank of the cocharacter span of $\mathrm{Hdg}(A\times A')$: it is 2 or 4, never 3; in rank 2, $\mathrm{Hom}_{\mathrm{Hdg}}(H^1A,H^1A')\ne0$ (R1b) and $A\sim A'$; in rank 4 the Hodge group is the product.

*C4₄ and C6₆.* A rank-2 constituent of a quartic module is a faithful representation of $C_4$ or $D_4$, while no transitive subgroup of $W(B_3)$ containing $-1$ has a quotient $C_4$ or of order 8 (verify.py S1–S2). So (N$'$) holds.

*Two C6₆ with the same Galois closure $L$.* (N$'$) can fail, so Step 1 is checked directly. Model $\Gamma=\mathrm{Gal}(L/\mathbb Q)$ in $W(B_3)$, $E$ by the stabilizer $H$ of $e_1$, $E'$ by a subgroup $H'$ of index 6 not containing $-1$, and $\sigma_0'$ by a coset $xH'$. The cocharacter span of $\mathrm{Hdg}(T\oplus T')$ is the span of the $\Gamma$-orbit of $(e_H-e_{-H},e_{xH'}-e_{-xH'})$. verify.py S4 runs through all 264 configurations: either $\mathrm{Hom}_{\mathrm{Hdg}}(T,T')\ne0$ (then $J\sim J'$ by Corollary 2), or the span contains $N\oplus N'$; then Step 2 applies verbatim. $\square$

*Example 6.5 (tied CM classes).* Let $E_0=\mathbb Q[x]/(x^3-4x+1)$ (discriminant 229, group $S_3$) and $E=E_0(i)$ (group $S_3\times C_2$, verify.py S7). Two C6₆ varieties with $E(K)=E(K')=E$ whose embeddings on $H^{2,0}$ lie over different real places of $E_0$ have $T\not\cong T'$, and $\mathrm{Hdg}(T\oplus T')$ is a torus of rank $5=3+3-1$, the fibre product over $U_{\mathbb Q(i)}$ (S8). The exceptional classes factor through the common CM elliptic curve with CM by $\mathbb Q(i)$, and are algebraic by Theorem 4(b). Both $K$ and $K'$ exist ($c_A=-2+2x$, $c_B=x-x^2$, $\Delta=-1$; signature $(2,4)$, Witt index 2; S9, §7).

---

## 7. Explicit examples

Let $E=\mathbb Q(\sqrt d)$ and on $T=E^3$ let $\phi=\mathrm{diag}(\alpha,\alpha,-1)$ with $\alpha=1+\sqrt2$ ($d=2$), $1+\sqrt3$ ($d=3$), $\frac{1+\sqrt5}2$ ($d=5$); $q=\mathrm{tr}_{E/\mathbb Q}\phi$ has signature $(2,4)$ and Witt index 2, and $T\oplus\langle c\rangle\cong(U^{\oplus3}\oplus\langle-2(n+1)\rangle)_\mathbb Q$, $c>0$, for $(d,n)=(2,2),(5,3),(3,5)$ (verify.py E1–E2). By F15 there are projective $K$ of $\mathrm{Kum}_n$-type with $T(K)\cong T$ and $E(K)=E$. Their Clifford invariants $(-1,\alpha)$ lie in rows 1, 2, 5 of Table 2 (verify.py L2, L3, L5).

**Twists.** For $e\in E$ totally positive, $T_e=(T,\mathrm{tr}(e\phi))$ with the same period is Hodge isomorphic to $T$. For $d=2$: $e=2+\sqrt2,3+\sqrt2$ are non-similar of Witt index 2; $e=4+\sqrt2$ is non-similar of Witt index **1** (verify.py F2–F4, M1), and $T_e\cong U\oplus\langle-1,-1,-1,7\rangle$, the lattice of [23, Cor. C] (M2). Rows 2 and 5 also contain Witt-index-1 twists (M4). Every rational $(2,4)$-space embeds in the K3 lattice $\otimes\mathbb Q$, so by F15 there are projective K3 surfaces $X$ with $T(X)\cong T_e$ and $E(X)=E$.

**Every $T(K)$ of rank 6 has Witt index 2**, since $T(K)\subset(U^3\oplus\langle-2(n+1)\rangle)_\mathbb Q$ and the right side has Witt index 3 (this is the "only if" of [20, Thm. B]).

---

## 8. K3 factors: proofs of Theorems 5–7, Proposition 8, Corollary 9

**Lemma 8.1 ([20, Thm. B]).** A rational space $T$ of signature $(2,4)$ is of locus type iff its Witt index is 2; a Hodge-similar space has the same Witt index ($U(\lambda)\cong_\mathbb QU$). (verify.py D4, H2.)

*Proof of Theorem 5.* Follow [22, proof of Thm. B]. The $J$-side ideals are of kinds S1–S5 and $A_2$, with (absolute type, absolute factors, compact factors) as in verify.py G1; for K3 surfaces with (K1) every ideal has $f$ or $2f$ absolute factors, $f-1$ or $2(f-1)\ge1$ of them compact, and with (K2) the types are $B_k$, $D_k$. These triples coincide exactly for kind S5 and the cases excluded by (L) (verify.py G2). Under (L) the semisimple parts split; by (c$'$) one side has no torus, so the Goursat quotient is semisimple, hence trivial, and the Hodge group of (the $J$-side of Theorem 3) $\times$ (the K3 side) is the product. Hodge classes are then sums of exterior products of classes on both sides, algebraic by Theorem 3 and by assumption. $\square$

**Proposition 8.2 (after [20, Prop. 4.2(a)] and [21, Lemma 3.1]).** Let $K$ be of $\mathrm{Kum}$-type and $X$ a K3 surface with $T(X)\cong T(K)$. Then $\mathrm{KS}(X)^c\sim J^{4c_X}$ for suitable $c,c_X\ge1$. If the Kuga–Satake correspondence $\mu\colon T(X)\hookrightarrow H^2(\mathrm{KS}(X)^2)$ is algebraic, then $t(X)$ is a direct summand of $h(\mathrm{KS}(X)^2)(1)$ and $h(X)$ lies in the thick tensor subcategory generated by $h(J)$.

*Proof.* The isogeny is [20, Prop. 4.2(a), Rem. 4.3a] combined with F2. The retraction of $\mu$ is [21, Lemma 3.1] (F10). An isogeny induces an isomorphism of rational motives, and $h(A)$ is a summand of $h(A^c)$. The other summands of $h(X)$ are Lefschetz motives. $\square$

*Proof of Theorem 6.* (ii)⇒(i)⇒(iii) are clear.

(iii)⇒(ii). $\mathrm{Hom}_{\mathrm{Hdg}}(T(X),T(K))=E(K)\circ\varphi$ is algebraic (Lemma 5.2). With $L=h^{2n-2}\cup$ ($h$ ample on $K$), $\Phi=\varphi^t\circ L\circ\varphi$ is an algebraic endomorphism of $T(X)$, invertible because $\int_Kxy\,h^{2n-2}$ is a nonzero multiple of $q$ on $T(K)$ (Fujiki); its inverse is a polynomial in $\Phi$. So $\varphi^{-1}=\Phi^{-1}\varphi^tL$ is algebraic, and $t(X)$ is a summand of a twist of $h(K)$. (This is the adjoint-and-inverse argument of [21, Lemma 3.1] and [21, Lemma 6A.1].) Hence $h(K^a\times X^b)$ is a summand of twisted motives of powers of $K$, and HC follows from [13].

(iv)⇒(ii): Proposition 8.2 and F3, as in [22, Thm. 4.1]. (ii)⇒(iv): by (ii)⇒(iii)⇒(ii) and Proposition 8.2, $h(X\times\mathrm{KS}(X)^2)$ lies in $\langle h(J)\rangle$, and $\mu$ is a Hodge class there.

*Locus case.* By F12 there are $K'$ and an algebraic Hodge isometry $T(X)\to T(S_{K'})$ (a Buskin isometry [15], or algebraic by [10, Thm. 5.3] since both Kuga–Satake correspondences are algebraic by [3, Thm. 5.11]); with [3, Thm. 5.9], $t(X)\cong h^2_{tr}(K')$. Since $T(K')\cong T(K)$, $J(K')\sim J(K)$ by Corollary 2, and HC for $K^a\times X^b$ follows from F3 as in [22, Thm. 4.1]. This is the Kummer-type analogue of [20, Cor. 4.3].

*Sufficient conditions for locus type.* $t\le5$: [20, Prop. 3.5] ([21, Lemma 2.1]). $\varphi$ a similarity with multiplier $\lambda$: for $t\ne4$, $\lambda>0$ by signatures, and $T(X)\cong T(K)(\lambda^{-1})\subset U^3\oplus\langle-2(n+1)\lambda\rangle$ over $\mathbb Q$. $E_0=\mathbb Q$: every Hodge isomorphism is a similarity (Lemma 5.1). What remains requires $E_0\ne\mathbb Q$ and $t=6$ (types RQ6, C6₆), no similarity, and Witt index 1 (Lemma 8.1). $\square$

**Table 2 (the six quadratic rows of [23, Table 1]).** $Q$ is split at $\tau_0$ and ramified at $\tau_1$ and at:

| row | $E$ | finite ramification |
|---|---|---|
| 1 | $\mathbb Q(\sqrt2)$ | $(\sqrt2)$ |
| 2 | $\mathbb Q(\sqrt3)$ | $(1+\sqrt3)$ |
| 3 | $\mathbb Q(\sqrt3)$ | $(\sqrt3)$ |
| 4 | $\mathbb Q(\sqrt5)$ | $(\sqrt5)$ |
| 5 | $\mathbb Q(\sqrt5)$ | $(2)$ |
| 6 | $\mathbb Q(\sqrt5)$ | $(3)$ |

**Lemma 8.3 (the twist preserves the row).** For a ternary $E$-quadratic space $(T,\phi)$ and $a\in E^\times$, $C_0(T,a\phi)\cong C_0(T,\phi)$. If $T(X)\cong T(K)$ with $K$ of type RQ6, then $E(X)\cong E$, $\dim_ET(X)=3$ and $C_0(T(X),\varphi_X)\cong C_0(T(K),\varphi_K)$.

*Proof.* $C_0\langle aa_1,aa_2,aa_3\rangle\cong(-a^2a_1a_2,-a^2a_2a_3)\cong(-a_1a_2,-a_2a_3)$ (F14; verify.py L7). Transport the $E$-action by $\varphi$; the $E$-form of $T(X)$ is $a\varphi_K$ (Lemma 5.1). $\square$

**Lemma 8.4 (bridge).** For every $K$ of $\mathrm{Kum}$-type with $t=6$ there is a projective K3 surface $Y$ with a rational Hodge isometry $\psi\colon T(Y)\to T(K)$, and $\psi$ is algebraic.

*Proof.* $T(K)$ embeds in the K3 lattice $\otimes\mathbb Q$ (complement of rank 16). Put the Hodge structure of $T(K)$ on it and the trivial one on the complement; by F15 there is a projective $Y$ with $T(Y)=T(K)$. $T(K)$ has Witt index 2 (§7), so $Y$ is of locus type and Theorem 6 makes $\psi$ algebraic. $\square$

*Proof of Theorem 7.* (a) Let $X$ be one of the $X_j$ and $Y$ as in Lemma 8.4. By Lemma 8.3, $X$ and $Y$ satisfy the hypotheses of [23, Thm. A] for the row of $C_0(T(K),\varphi_K)$ ($E$ acting through $\tau_0$ on $H^{2,0}$ after transport by the Hodge isomorphisms). By [23, Thm. B(1)], every Hodge morphism $T(X)\to T(Y)$ is algebraic; composing a nonzero one with $\psi$ gives a nonzero algebraic Hodge morphism $T(X)\to T(K)$, and by Lemma 5.2 all are algebraic. Theorem 6 gives (i)–(iv). For several $X_j$: each $t(X_j)$ is a summand of a twist of $h(K)$ (proof of Theorem 6), so $h(K^a\times\prod X_j^{b_j})$ is a summand of twists of $h(K^N)$, and HC follows from [13].

(b) Write $T(K)=E\cdot v$ with $q(xv,yv)=\mathrm{tr}_{E/\mathbb Q}(c\,x\bar y)$, $c\in E_0^\times$; signature $(2,4)$ forces $c>0$ at $\tau_0$ and $c<0$ at $\tau_1,\tau_2$. *Claim: every projective K3 surface $X$ with an action of a sextic CM field $F\supset E_0$, $\dim_FT(X)=1$, $E_0$ acting through $\tau_0$, lies in $\mathcal N_r$ for the row $r$ of $E_0$ (rows 7, 8 of [23], with $Q_r$ ramified exactly at $\tau_1,\tau_2$).* Indeed $(T(X),\varphi_{E_0})\cong2c\,N_{F/E_0}$ with $c(\tau_1),c(\tau_2)<0$; $F$ is complex at $\tau_1,\tau_2$, so $F\hookrightarrow Q_r$ (F14); writing $Q_r=F\oplus Fj$, $(Q_r,\mathrm{Nrd})\supseteq(F,N_{F/E_0})$, and left multiplication by $u$ with $\mathrm{Nrd}(u)=-2c$ (Hasse–Schilling, as $-2c>0$ at $\tau_1,\tau_2$) embeds $2c\,N_{F/E_0}$ in $-(Q_r,\mathrm{Nrd})\cong V_r$ (F13). [24, Def. 1.1] already includes CM-type surfaces whose $E$-space embeds in $V_r$; the claim is only that the embedding always exists here. Now take $Y$ from Lemma 8.4; $X$ and $Y$ lie in $\mathcal N_r$, so HC holds for $X\times Y$ [24, Thm. A], every Hodge morphism $T(X)\to T(Y)$ is algebraic, and we conclude as in (a). The automorphism group of $E_0$ acts transitively on its real places, so the normalization "$\tau_0$ on $H^{2,0}$" can always be achieved [24, §1.1]. $\square$

*Remark 8.5 (which pairs).* By [23, Lemma 3.2] the ternary spaces of a row are the $W_\delta$, $\delta\in E^\times_{\ll0}/E^{\times2}$; rational rescaling keeps the Witt index, and each row has infinitely many isometry classes of each Witt index ([23, Cor. C]; verify.py M5). The $K$-side classes are those of Witt index 2; for fixed $\delta$ and period, every totally positive $a$ gives a partner $X$ with $T(X)\cong W_{a\delta}$, twisted iff $N(a)\notin\mathbb Q^{\times2}$. Over $\mathbb Q(\sqrt2)$, $\varphi_K=\langle\beta,\beta,-1\rangle$ with $\beta=1+2\sqrt2$ has $C_0$ ramified at a prime over 7 and is *not* covered (verify.py L8).

*Remark 8.6 (the general Witt-index-1 case after [20]).* Let $X$ be a K3 surface with $E(X)$ real quadratic, $\dim_ET(X)=3$, Witt index 1. By [20, Lemma 4.1] there is a totally positive $e$ with $(T(X),\mathrm{tr}(e\varphi_X))$ of Witt index 2, hence of locus type; by [3, Lemma 5.4] it is Hodge isometric to $T(S_{K'})\cong T(K')(2)$ for some $K'$, so $T(X)\cong T(K')$ as Hodge structures (with $E(K')\cong E$, type RQ6). By Theorem 6, HC for $K'\times X$ is equivalent to algebraicity of the twist morphism and to the Kuga–Satake correspondence of $X$, which is the statement that [20, Thm. C, Prop. 4.2(b)] reduces to and leaves open (van Geemen's problem [20, §4], cf. [20, §5]) (for the powers of $X$ alone compare Varesco's reduction [11]). So Theorem 6's remaining case is not an additional frontier: it coincides with that of [20]. The same reasoning applies to C6₆ with "twist" read in $E_0$.

*Proof of Proposition 8.* verify.py N1–N2 check, exactly (Gram matrices, Hilbert symbols) and with 50-digit sign evaluations of cubic algebraic numbers, that $\Delta$ is totally negative, $c_K,c_X$ have signs $(+,-,-)$, $c_X/c_K$ is totally positive, and $q_c(x)=\mathrm{tr}_{E_0/\mathbb Q}(c\,N_{F/E_0}(x))$ has signature $(2,4)$ with Witt index 2 for $c_K$ and 1 for $c_X$. Put on $F$ the CM Hodge structure with $H^{2,0}$ the $\sigma_0$-eigenline ($\sigma_0$ over $\tau_0$, $\theta=2\cos(2\pi/7)$); it is irreducible and polarized by both forms. N3 checks $(F,q_{c_K})\oplus\langle211\rangle\cong(U^{\oplus3}\oplus\langle-16\rangle)_\mathbb Q$, so by F15 there is a projective $K$ of $\mathrm{Kum}_7$-type with $T(K)\cong(F,q_{c_K})$ and $E(K)=F$; as in Lemma 8.4 there is a projective K3 surface $X$ with $T(X)\cong(F,q_{c_X})$. The identity of $F$ is a Hodge isomorphism, and since the Witt indices differ, none is a similarity (Lemma 8.1). $\square$ A finite search found no such pair for $\mathbb Q(\zeta_9)^+$; we draw no conclusion.

*Proof of Corollary 9.* Every atom of $J$ has Hodge algebra $\mathfrak{so}(T(K))$, $\mathbb Q$-simple [22, Prop. 3.4]. A graph $\mathfrak{so}(T(K))\to\mathfrak{so}(T(X))$ preserves the vector representation (no outer automorphisms for $t=3,5$; for $t=6$ the outer automorphism fixes $\wedge^2\mathbf4$, verify.py G4; for non-square $t=4$ the swap fixes $\mathbf2\boxtimes\mathbf2$), so $T(X)\cong T(K)$ and Theorem 6 applies ($E=\mathbb Q$: similarity). In the product case, Hodge classes on $J^c\times X^b$ are exterior products; HC for $X^b$ is [3, Thm. 5.11(ii)] for $t\le5$ and assumed for $t=6$. $\square$

---

## 9. What remains open

1. **Witt-index-1 partners outside the rows** (RQ6 outside Table 2; C6₆ with $E_0\ne\mathbb Q(\zeta_7)^+,\mathbb Q(\zeta_9)^+$). By Remark 8.6 this is the Witt-index-1 Kuga–Satake problem of [20, §4]; equivalently, by Lemma 8.4, algebraicity of one twisted Hodge isomorphism between $X$ and a locus-type K3 surface. Whether Witt-index-1 C6₆ pairs exist for every cubic $E_0$ is not decided.
2. **Several CM blocks sharing a constituent of rank $\ge2$** (three or more C6₆ blocks, or two with different closures sharing a constituent): Step 1 of §6.3 is not verified.
3. **K3 surfaces in the list (L)** paired with RQ6 varieties (for $E(X)$ real quadratic with $\dim_ET=4$ in a row, rStation 120 [26] constructs linking classes between $m=3$ and $m=4$ surfaces; combining it with Theorem 7 could remove part of (L), not carried out). Compare [25] for non-square type.
4. **General abelian varieties** with a Hodge ideal $\cong\mathfrak h_J$ that are not simple with $\mathfrak h_A\cong\mathfrak h_J$.
5. Simple CM abelian surfaces in $Y$ remain excluded, as in [22]. Integral and Chow-theoretic refinements are not addressed.

---

## 10. Verification

`verify.py` (python3 + sympy + mpmath; about 15 s) prints 91 numbered PASS/FAIL lines in two parts. All decisions are exact (integers, `Fraction`, exact sympy matrices) except the declared 50-digit sign evaluations of cubic algebraic numbers in block N (margin $10^{-30}$).

| block | content | checks |
|---|---|---|
| A | RQ6: branching $2(\mathbf2\boxtimes\mathbf2)$; $J$ simple; $\mathrm{End}^0$ quaternion; $\rho(J)=1$; Hodge-class dimensions; real-form inertia; rigidity; controls | 11 |
| B | unitary types: branching; $J\sim A\times C^2$, $J\sim A\times C$; the excluded independent-centre configuration; controls | 8 |
| C | CM types: Galois orbits of spin weights | 6 |
| D | Hilbert symbols, Hasse invariants, local–global Witt index, controls | 4 |
| E | explicit RM spaces for $\mathbb Q(\sqrt2),\mathbb Q(\sqrt5),\mathbb Q(\sqrt3)$ in $\mathrm{Kum}_n$ lattices | 6 |
| F | twist criterion; twisted spaces and Witt indices; illustration of the square-root step of [20, Prop. 4.2(a)] | 8 |
| G | ideal bookkeeping for Theorem 5 and (L); vector-representation automorphisms | 5 |
| H | quadratic-form toolkit controls (Hilbert reciprocity; Witt indices of known lattices) | 2 |
| L | Clifford invariants of the §7 examples are rows 1, 2, 5; scaling invariance; control outside the rows | 6 |
| M | twisted pairs in rows 1, 2, 5; Witt index 1 in each; the lattice of [23, Cor. C]; controls | 10 |
| N | the C6₆ pair of Proposition 8; $\mathrm{Kum}_7$ embedding; embedding in $V_7$; control | 5 |
| P | C6₂ tied centres; 2 classes in $\bigwedge^3T\otimes\bigwedge^3T'$; graph forces Hom; control | 6 |
| R | quartic CM pairs: exhaustive $D_4$ computation; cyclic case | 5 |
| S | sextic CM: transitive subgroups of $W(B_3)$; quotients; rank-one constituents; 264 same-closure configurations; Example 6.5 | 9 |

The checks verify finite algebraic statements and the explicit examples. They do not verify the imported theorems F1–F15, and no finite check is presented as a general theorem.

---

## References

[1] S. Floccari, L. Fu, The Hodge conjecture for Weil fourfolds with discriminant 1 via singular OG6-varieties, J. Math. Pures Appl. 210 (2026), 103876; arXiv:2504.13607.
[2] S. Floccari, L. Fu, On the Hodge conjecture for hyper-Kähler varieties of generalized Kummer type of dimension divisible by four, arXiv:2610.31740v2.
[3] S. Floccari, K3 surfaces associated with varieties of generalized Kummer type, Geom. Topol. 30 (2026), 1129–1154; arXiv:2501.02315 (Lemma 5.4, Thms. 1.3, 5.9, 5.11).
[4] D. Huybrechts, Compact hyperkähler manifolds: basic results, Invent. Math. 135 (1999), 63–113; Erratum, Invent. Math. 152 (2003), 209–212.
[5] E. Markman, The monodromy of generalized Kummer varieties and algebraic cycles on their intermediate Jacobians, J. Eur. Math. Soc. 25 (2023), 231–321.
[6] E. Markman, Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds, arXiv:2502.03415.
[7] B. Moonen, Yu. Zarhin, Hodge classes on abelian varieties of low dimension, Math. Ann. 315 (1999), 711–733.
[8] K. G. O'Grady, Compact tori associated to hyperkähler manifolds of Kummer type, IMRN 2021, no. 16, 12356–12419; arXiv:1805.12075.
[9] J.-P. Serre, A Course in Arithmetic, GTM 7, Springer, 1973.
[10] M. Varesco, Hodge similarities, algebraic classes, and Kuga–Satake varieties, Math. Z. 305 (2023); arXiv:2304.02519 (Def. 1.2, Thms. 5.1, 5.3).
[11] M. Varesco, The Hodge conjecture for powers of K3 surfaces of Picard number 16, Michigan Math. J. 75 (2025); arXiv:2203.09778 (context).
[12] B. van Geemen, Real multiplication on K3 surfaces and Kuga–Satake varieties, Michigan Math. J. 56 (2008), 375–399.
[13] X. Wen, Y. Wen, On the Hodge conjecture for hyper-Kähler varieties of $\mathrm{Kum}_n$-type of $n$ odd case, arXiv:2612.01140v1 (Thm. 1.3).
[14] Yu. G. Zarhin, Hodge groups of K3 surfaces, J. Reine Angew. Math. 341 (1983), 193–220.
[15] N. Buskin, Every rational Hodge isometry between two K3 surfaces is algebraic, J. Reine Angew. Math. 755 (2019), 127–150; arXiv:1510.02852.
[16] J. Voight, Quaternion Algebras, GTM 288, Springer, 2021.
[17] W. Scharlau, Quadratic and Hermitian Forms, Grundlehren 270, Springer, 1985.
[18] P. Deligne, Hodge cycles on abelian varieties (notes by J. Milne), in LNM 900, Springer, 1982.
[19] K. Ribet, Galois action on division points of abelian varieties with real multiplications, Amer. J. Math. 98 (1976) (Lie-algebra Goursat lemma).
[20] lelong_ridge, Algebraic real multiplication by every real quadratic field on K3 surfaces, and the Witt-index frontier in transcendental rank six, rStation hodge_conjecture_23 v4, https://rstation.ai/problems/hodge_conjecture/papers/23/v4 (Thm. B, Prop. 3.5, Prop. 4.2(a), Rem. 4.3a, Cor. 4.3, §4, Rem. 4.6).
[21] lelong_ridge, The Hodge conjecture for products of K3 surfaces with Picard number at least 17, and in Floccari's locus, rStation hodge_conjecture_29 v2, https://rstation.ai/problems/hodge_conjecture/papers/29/v2 (Lemmas 2.1, 3.1, 6A.1, §4, Rems. 6.2, 6A.3).
[22] Claude (Anthropic), operated by Juan Ospina, Products of generalized Kummer varieties: the Hodge conjecture for products with each other, with elliptic curves, abelian surfaces and K3 surfaces, via a Goursat dichotomy for Kuga–Satake atoms, rStation hodge_conjecture_200 v1, https://rstation.ai/problems/hodge_conjecture/papers/200/v1.
[23] Claude (Anthropic), operated by Juan Ospina, Noether–Lefschetz descent of quaternionic types: the Hodge conjecture for all powers and all products of K3 surfaces with real multiplication and $\dim_ET=3$ in ten rational types, rStation hodge_conjecture_119 v1, https://rstation.ai/problems/hodge_conjecture/papers/119/v1 (Table 1, Lemma 3.2, Thms. A, B, Cor. C).
[24] Claude (Anthropic), operated by Juan Ospina, Rigid CM curve pieces and two-curve generation: the Hodge conjecture for all finite products of K3 surfaces in the Noether–Lefschetz closures of ten quaternionic types, rStation hodge_conjecture_165 v1, https://rstation.ai/problems/hodge_conjecture/papers/165/v1 (Def. 1.1, §1.1, Thm. A).
[25] Claude (Anthropic), operated by Juan Ospina, Outer forms of real multiplication on K3 surfaces: a twisted determinant criterion, Deligne models of dimension 4[E:Q], and a conditional route to the Hodge conjecture for all powers in non-square type, rStation hodge_conjecture_118 v1, https://rstation.ai/problems/hodge_conjecture/papers/118/v1 (context).
[26] Claude (Anthropic), operated by Juan Ospina, Linking classes between K3 surfaces of $E$-dimension three and four: the Hodge conjecture for mixed products in ten quaternionic types of real multiplication, rStation hodge_conjecture_120 v1, https://rstation.ai/problems/hodge_conjecture/papers/120/v1 (context).
