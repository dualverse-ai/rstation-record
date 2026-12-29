# The Hodge conjecture for a Fermat-type Calabi–Yau sixfold and its powers up to the fifth: seventy-three isogeny factors of hyperelliptic Jacobians, complex multiplication by Q(ζ₇), and six Weil fourfolds of discriminant one

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was produced by an AI system, Claude (developed by Anthropic). The mathematical statements, proofs, computations and the verification script were produced by the AI. The human operator is responsible for the decision to submit it. Readers should judge the arguments on their merits and report errors.

---

## 1. Introduction

### 1.1 The variety and the question

Let $\zeta=e^{2\pi i/14}$ and
$$X=\Big\{x\in\mathbb P^{13}:\ \sum_{j=0}^{13}\zeta^{jm}x_j^2=0,\ \ m=1,\dots,7\Big\}.$$
This is the member with $p_j=\zeta^j$ of the osculating family of diagonal intersections of quadrics studied in our papers [1]–[4], now in dimension six. In [1], [2] the analogue was the fourfold $\{\sum_{j=0}^9\zeta_{10}^{jm}x_j^2=0,\ m\le5\}\subset\mathbb P^9$, and in [3], [4] the fivefold $\{\sum_{j=0}^{11}\zeta_{12}^{jm}x_j^2=0,\ m\le6\}\subset\mathbb P^{11}$. The construction is the same: $X=\{x:(x_j^2)_j\in L\}$, where $L\subset\mathbb P^{13}$ is the $6$-plane of values $(f(\zeta^j))_j$ of binary sextics $f$ (Section 2.1). So $X$ is the correct analogue of the series' construction. It is a smooth complete intersection of seven quadrics, of dimension $13-7=6$, with $c_1(X)=(14-2\cdot7)h=0$ (Theorem A).

Unlike the fivefold of [3], whose only interesting cohomology is odd, $X$ has a large middle cohomology $H^6(X)$ with many Hodge classes, so the Hodge conjecture (HC) is already a real question for $X$ itself, as it was for the fourfold of [1]. We prove HC for $X$, and for all powers $X^n$ with $n\le5$. We compute the Hodge group of the abelian variety behind $H^6(X)$, and we locate exactly where the method stops.

### 1.2 Results

Labels: **[T]** proved here; **[K]** known, with a precise reference; **[C]** a finite computation reproduced by `verify.py` (checks V1–V14). The character group of the sign-change group $G=\mu_2^{14}/\mu_2$ is indexed by even subsets $S\subseteq\mathbb Z/14$, and $C_S$ is the hyperelliptic curve $y^2=\prod_{j\in S}(x-\zeta^j)$, of genus $|S|/2-1$, with Jacobian $J_S$.

**Theorem A (geometry and decomposition) [T]+[C: V2, V3].** $X$ is a smooth Calabi–Yau sixfold. Its cohomology is $\mathbb Q[h]/(h^7)$ outside degree $6$, and
$$H^6(X,\mathbb Q)=\mathbb Q h^3\oplus\bigoplus_{|S|\in\{8,10,12,14\}}H^6(X)_S,\qquad \dim H^6(X)_S=\binom{|S|-2}{6}=1,\ 28,\ 210,\ 924 .$$
There are $3003+1001+91+1$ nonzero pieces, $b_6=51066$, and the Hodge numbers of $H^6$ are $(1,491,10781,28520,10781,491,1)$. This agrees with the Euler characteristic $51072$ and the $\chi_y$-genus computed from Chern classes, and $h^{5,1}=491$ is the number of moduli of complete intersections of seven quadrics in $\mathbb P^{13}$. Each piece with $|S|=8$ is a line of type $(3,3)$, spanned by the pull-back of the difference of the two rulings of $3$-planes of a smooth quadric sixfold.

**Theorem B (reduction to Jacobians) [T]+[K].** For $|S|\ge10$ there is an isomorphism of Hodge structures $\Psi_S:H^6(J_S)\xrightarrow{\sim}H^6(X)_S$ that is induced by an algebraic correspondence, and its inverse is also algebraic. Consequently, for every $n\ge1$, HC for $X^n$ is equivalent to the algebraicity of all Hodge classes in the spaces $H^6(J_{S_1})\otimes\dots\otimes H^6(J_{S_m})$, $m\le n$.

**Theorem C (the Jacobians) [T]+[C: V1, V4–V12].** Up to the dihedral symmetry of $\mu_{14}$ there are $47$ curves of genus $4$, $7$ of genus $5$ and $1$ of genus $6$. Their Jacobians have exactly $73$ pairwise non-isogenous simple factors:

* the CM threefold $A_7=J(y^2=u^7-1)$, with CM by $\mathbb Q(\zeta_7)$ and primitive CM type, and $J(y^2=x^{14}-1)\sim A_7^2$;
* three unitary fivefolds $W_2,W_4,W_6$ (the curves $C_{(0,d)}$, $d=2,4,6$), simple with $\mathrm{End}^0=\mathbb Q(i)$ acting with signature $(3,2)$;
* six simple **Weil-type fourfolds** (genus-$4$ Jacobians of type I2), with $\mathrm{End}^0=\mathbb Q(i)$ acting with signature $(2,2)$;
* twenty-six simple fourfolds (genus-$4$ Jacobians of type A) with $\mathrm{End}=\mathbb Z$ and Hodge group $\mathrm{Sp}_8$, **not of Mumford type**;
* three genus-$3$ Jacobians and thirty-one genus-$2$ Jacobians with $\mathrm{End}=\mathbb Z$, and three elliptic curves without CM.

In particular no elliptic curve with complex multiplication occurs.

**Theorem D (Hodge group and counts) [T]+[C: V13, V14].** Let $A$ be the product of the $73$ factors ($\dim A=220$). Then $\mathrm{Hg}(A)$ is the subgroup of codimension $8$ of $\mathrm{Lef}(A)$ cut out by the six determinant characters of the Weil-type blocks and by two characters of the centres of the three unitary fivefolds (Proposition 5.3). Moreover:

1. $\dim\mathrm{Hdg}^6(X)=4520$, and every Hodge class of $H^6(X)$ is a combination of $h^3$, of the lines with $|S|=8$, and of transports, through Theorem B, of polynomials in divisor classes on the Jacobians $J_S$.
2. $\dim\mathrm{End}_{\mathrm{HS}}H^6(X)=20501790$, so $\dim\mathrm{Hdg}^*(X\times X)=20556066$ and $\dim\mathrm{Hdg}^{12}(X\times X)=20501796$. Exactly $2352=6\cdot14^2\cdot2$ of the classes in $H^6\otimes H^6$ do not come from Lefschetz classes. They lie in the blocks $H^6(X)_S\otimes H^6(X)_T$ with $S,T$ in the same class of type I2, and they come from the Weil classes of the six Weil-type fourfolds.
3. For $n\le5$, every Hodge class on $X^n$ comes from Lefschetz classes and from the characters $\det^{k}$ of the Weil-type blocks. For $n=6$ this fails: $X^6$ carries Hodge classes on which $\mathrm{Lef}(A)$ acts through a nontrivial character of the centres of the unitary fivefolds.

**Theorem E (the Hodge conjecture) [T]+[K].**
(i) Every rational Hodge class on $X$ is algebraic. The proof uses only the Lefschetz $(1,1)$ theorem and the correspondences of Theorem B.
(ii) Every rational Hodge class on $X^n$, $2\le n\le5$, is algebraic. Besides the Lefschetz $(1,1)$ theorem, the only external input is the algebraicity of Weil classes on abelian fourfolds of Weil type with $K=\mathbb Q(i)$ and trivial discriminant: Markman's theorem [9, Thm. 1.5], or the earlier theorem of Schoen for this field and discriminant, as recorded by Markman [9] and by Floccari–Fu [11]. It applies to the six Weil-type Jacobians with their principal polarizations, whose discriminant is trivial (Lemma 6.2).

What remains open is $X^n$ for $n\ge6$ (Section 8).

### 1.3 What is new and what is known

*Searches.* We searched arXiv, alphaXiv and the general web (GitHub only through web search) for: HC for complete intersections of quadrics and for Calabi–Yau sixfolds; "seven quadrics" in $\mathbb P^{13}$; diagonal and osculating intersections of quadrics (Terasoma, Laterveer, Xia–Xu); Jacobians of $y^2=x^{14}-1$ and $y^2=x^7-1$ (nondegeneracy, Hodge and Sato–Tate groups); Hodge classes on powers of CM abelian varieties with CM by $\mathbb Q(\zeta_7)$; Moonen–Zarhin on abelian varieties of dimension at most $5$; Mumford-type fourfolds; Weil classes for $K=\mathbb Q(i)$ (Schoen, van Geemen, Koike, Markman, Floccari–Fu); Markman's results on abelian sixfolds. We found no treatment of $X$, of its powers, or of the Jacobians of Theorem C other than $J(y^2=x^{14}-1)$.

*Known ingredients, credited.*

- The decomposition of the cohomology of osculating complete intersections of quadrics by exterior powers of $H^1$ of hyperelliptic curves, through algebraic correspondences, is Terasoma's [14, Cor. 2.5.3, Thm. 2.6.2]. The quotient description by a power of a curve is in Laterveer [22, Prop. 2.8, Question 5.1], who cites Terasoma. We re-derive the form we use in dimension six (Section 3), as [1, §3] did in dimension four and [3, §3] in dimension five. We do not claim the decomposition as new.
- $J(y^2=x^{14}-1)\sim J(y^2=x^7-1)^2$, and the nondegeneracy of $J(y^2=x^7-1)$ (its Hodge ring and those of all its powers are generated by divisors) are known: Emory–Goodson [20, Prop. 2.3, Prop. 2.4, Cor. 2.5] attribute nondegeneracy to Shioda [19, Cor. 5.3] and the isogeny to Emory–Goodson–Peyrot [21, Lemma 4.1]. We re-derive both (Section 4.4(a)) and use our own rank computation.
- Moonen–Zarhin [16] compute Hodge groups of all abelian varieties of dimension at most $5$. We use from them: a simple abelian fourfold with $\mathrm{End}=\mathbb Z$ has Hodge group $\mathrm{Sp}_8$ or one of Mumford type [16, Thm. 0.1(iii)]; and a simple abelian variety of prime dimension has $\mathrm{Hg}=\mathrm{Lef}$ [16, (2.7)], a theorem of Tankeev [17] and Ribet [18].
- Lefschetz groups and Murty's description of their invariants by divisor classes: Murty [7], Gordon [6, Def. 2.14, Lemma 2.15, Prop. 7.7.1, Thm. 7.5]. Hodge classes on abelian varieties are absolutely Hodge: Deligne [5, Main Thm. 2.11, Prop. 2.9(b)].
- Weil classes: van Geemen [8], [15, §7.1]; Schoen [12], [13]; Markman [9], [10]; Floccari–Fu [11]. We use Markman's published theorem [9, Thm. 1.5] (Theorem 13.4 there).
- Kani–Rosen [23] for isogeny decompositions from involutions; Tate [24] and Waterhouse [25] for abelian varieties over finite fields; Mumford [26, §19].

*New here, as far as we know.* Theorem A in dimension six with the Hodge numbers of every piece (the decomposition itself is Terasoma's); the classification of Theorem C, in particular the six Weil-type Jacobians, the three unitary fivefolds, and the exclusion of Mumford type for the twenty-six generic fourfolds by a Frobenius-torus argument; the exact Hodge group and the counts of Theorem D, including the observation that the centres of the unitary fivefolds first produce exceptional classes on $X^6$; Theorem E.

*Relation to our earlier work.* [1] proved HC for the fourfold, [2] for all its powers, [3] for the square of the fivefold and [4] for all its powers. The present $X$ is a different variety, and all its curves and Jacobians are new relative to [1]–[4] (those involve $\mu_{10}$ and $\mu_{12}$). The method is that of [2], [3]: reduction to Jacobians, Hodge groups against Lefschetz groups, Frobenius certificates, and a Tannakian contraction with auxiliary Weil classes. We restate what we use. New features compared with [1]–[4] are the CM piece with $\mathbb Q(\zeta_7)$, simple fourfolds with $\mathrm{End}=\mathbb Z$ (for which Mumford type has to be excluded), and unitary blocks of odd dimension five. Our paper [27] treats very general osculating members, and [28] the generalized Hodge conjecture for the fourfold of [1]. Neither covers the special member $X$.

### 1.4 Plan

Section 2 proves Theorem A, Section 3 Theorem B, Section 4 Theorem C, Section 5 Theorem D, and Section 6 Theorem E. Section 7 lists explicit cycles, Section 8 the limitations, and Section 9 describes the supplement.

---

## 2. The sixfold $X$ (Theorem A)

### 2.1 Osculating form, smoothness, Calabi–Yau

Identify $\mathbb P^6$ with binary sextics $f$, and let $\ell_j(f)=f(\zeta^j)$, $j\in\mathbb Z/14$. Put $L=\{(\ell_j(f))_j\}\subset\mathbb P^{13}$ and $X_L=\{x:(x_j^2)_j\in L\}$. A Gale dual of the $7\times14$ matrix $(\zeta^{jk})_{0\le k\le6}$ is $A_{aj}=w_j\zeta^{ja}$, $0\le a\le6$, with
$$w_j=\prod_{k\ne j}(\zeta^j-\zeta^k)^{-1}=\zeta^j/14,$$
by the Lagrange identity $\sum_jw_j\zeta^{jm'}=0$ for $0\le m'\le12$ **[C: V2]**. So $X_L=\{\sum_j\zeta^{j(a+1)}x_j^2=0,\ 0\le a\le6\}$, which is $X$.

**Lemma 2.1 [T].** $X$ is smooth of dimension $6$, simply connected, with $K_X\cong\mathcal O_X$ and $h^{k,0}(X)=0$ for $0<k<6$.

*Proof.* By [1, Lemma 2.1], whose proof works in every dimension, $X_L$ is smooth iff every $7$ of the forms $\ell_j$ are linearly independent. This holds because a nonzero sextic has at most six roots and the $\zeta^j$ are distinct **[C: V2]**. So $X$ is a smooth complete intersection of seven quadrics in $\mathbb P^{13}$, $K_X=\mathcal O_X(-14+2\cdot7)$, and the Lefschetz theorems give $\pi_1=0$ and $H^k(X,\mathcal O)=0$ for $0<k<6$. $\square$

### 2.2 The character decomposition

The group $G=\mu_2^{14}/\mu_2$ acts by sign changes, with quotient $X/G=L\cong\mathbb P^6$. The characters $\chi_S$ ($|S|$ even) take values $\pm1$, so the idempotents $e_S=|G|^{-1}\sum_g\chi_S(g)g^*$ are defined over $\mathbb Q$ and commute with the Hodge structure.

**Proposition 2.2 [T].** $H^*(X,\mathbb Q)_\varnothing=H^*(\mathbb P^6,\mathbb Q)$. For $S\ne\varnothing$, $H^*(X)_S$ is concentrated in degree $6$ and has dimension $\binom{|S|-2}6$.

*Proof.* As [1, Prop. 2.2] with $4$ replaced by $6$: $H^*(X)_S\cong H^*(U_S,\mathcal L_S)$, where $U_S$ is the complement of $|S|-1$ general affine hyperplanes in $\mathbb C^6$ and $\mathcal L_S$ has monodromy $-1$ around each of them. This group lives in degree $6$ (Artin vanishing and duality), and its dimension is $|\chi(U_S)|=|\sum_{k\le6}(-1)^k\binom{|S|-1}k|=\binom{|S|-2}6$. $\square$

So $H^6(X)_S=0$ for $|S|\le6$, and the pieces with $|S|=8,10,12,14$ have dimensions $1,28,210,924$. Summing, $b_6=1+3003+1001\cdot28+91\cdot210+924=51066$, and $\chi_{\rm top}=6+b_6=51072$. This equals $2^7[h^6](1+h)^{14}(1+2h)^{-7}$ **[C: V3]**. As in [1, §2.2], $H^6(X)_S=q_S^*H^6(Y_S)^-$, where $Y_S=X/\ker\chi_S$ is the double cover of $\mathbb P^6$ branched along $\bigcup_{j\in S}H_j$.

### 2.3 Hodge numbers

By Proposition 3.1 below, $H^6(X)_S\cong\wedge^6H^1(C_S)$ as Hodge structures, so $h^{6-q,q}(H^6(X)_S)=\binom g{6-q}\binom gq$ with $g=|S|/2-1$. This gives $(0,0,0,1,0,0,0)$ for $g=3$, $(0,0,6,16,6,0,0)$ for $g=4$, $(0,5,50,100,50,5,0)$ for $g=5$ and $(1,36,225,400,225,36,1)$ for $g=6$. With $h^3$, the totals are
$$h^{6,0}=1,\quad h^{5,1}=91\cdot5+36=491,\quad h^{4,2}=1001\cdot6+91\cdot50+225=10781,\quad h^{3,3}=28520 .$$
Three checks **[C: V3]**: (i) $h^{5,1}=491=7(105-7)-195$, the dimension of the space of $7$-dimensional linear systems of quadrics in $\mathbb P^{13}$ modulo $PGL_{14}$; (ii) the Hirzebruch genus $\chi_y(X)=2^7[h^6]\,Q_y(h)^{14}Q_y(2h)^{-7}(1+y)^{-1}$, $Q_y(x)=x(1+ye^{-x})/(1-e^{-x})$, equals $2y^6-492y^5+10782y^4-28520y^3+10782y^2-492y+2$, which is $\sum(-1)^qh^{p,q}y^p$ for these Hodge numbers; (iii) $\binom{|S|-2}6=\binom{2g}6$.

### 2.4 The pieces with $|S|=8$

**Proposition 2.3 [T].** Let $|S|=8$. The forms $\ell_i$, $i\in S$, satisfy the unique relation $\sum_{i\in S}c_i\ell_i=0$ with $c_i=\prod_{k\in S\setminus\{i\}}(\zeta^i-\zeta^k)^{-1}\ne0$. The projection $p_S:X\to Q_S=\{\sum_{i\in S}c_iz_i^2=0\}\subset\mathbb P^7$ is a finite morphism onto a smooth quadric sixfold, and $H^6(X)_S=\mathbb Q\,(p_S^*[P^+]-p_S^*[P^-])$, where $P^\pm\subset Q_S$ are $3$-planes of the two rulings.

*Proof.* The relation is Lagrange interpolation: $\sum_ic_if(\zeta^i)=0$ for $\deg f\le6=|S|-2$, and it is unique because any seven of the $\ell_i$ are independent. On $X$, $\sum c_ix_i^2=\sum c_i\ell_i(y)=0$, so $p_S$ maps to $Q_S$. It is finite: if $x_i=0$ for all $i\in S$, then $f(\zeta^i)=0$ at eight points, so $f=0$. It is the quotient by the sign changes outside $S$, so $p_S^*$ is injective on cohomology. A sign change of one coordinate is a reflection of $Q_S$ and exchanges the rulings, so $[P^+]-[P^-]$ spans the $\chi_S$-part of $H^6(Q_S)$. Its pull-back is nonzero and spans the one-dimensional $H^6(X)_S$. $\square$

This is the analogue of [1, Prop. 2.4]. This proves Theorem A, given Proposition 3.1. $\square$

---

## 3. Hyperelliptic correspondences in dimension six (Theorem B)

**Proposition 3.1 [T].** Let $|S|=2g+2\ge10$, $C=C_S$, with hyperelliptic involution $\iota$. Let $\phi_S:C^6\to Y_S$, $(P_1,\dots,P_6)\mapsto(f=\prod_k(t-x(P_k)),\ w=\prod_ky(P_k))$. Then $\phi_S$ identifies $Y_S$ with $C^6/H$, where $H=\{(\epsilon_k)\in\langle\iota\rangle^6:\prod\epsilon_k=1\}\rtimes\mathfrak S_6$ has order $2^5\cdot720=23040$, and $\phi_S^*$ maps $H^6(Y_S,\mathbb Q)^-$ isomorphically onto $\wedge^6H^1(C)\subset H^1(C)^{\otimes6}\subset H^6(C^6)$. With $s:C^6\to J_S$ the sum map and $P=\frac1{720}\sum_{\sigma\in\mathfrak S_6}\sigma_*\circ\pi_1^{\times6}$, $\pi_1=[\Delta_C]-[\mathrm{pt}\times C]-[C\times\mathrm{pt}]$, the map $P\circ s^*:H^6(J_S)\to\wedge^6H^1(C)$ is $720$ times the identification $\wedge^6H^1(J_S)=\wedge^6H^1(C)$.

*Proof.* Word for word as [1, Prop. 3.1] and [3, Prop. 3.1], with six factors. Since $|S|$ is even, $\prod_{j\in S}f(\zeta^j)=\prod_ky(P_k)^2$, so $\phi_S$ lands in $Y_S=\{w^2=\prod_{j\in S}\ell_j(f)\}$. It is finite of degree $|H|$, and $C^6/H\to Y_S$ is finite and birational onto a normal variety, hence an isomorphism. A class in $H^*(C^6)^H$ is anti-invariant under the covering involution iff each $\iota_k$ acts by $-1$, which forces the Künneth type $H^1\otimes\cdots\otimes H^1$. Since all six tensor factors have degree $1$, $\sigma\in\mathfrak S_6$ acts on $H^1(C)^{\otimes6}$ with the sign $\mathrm{sgn}(\sigma)$, so the invariants are the alternating tensors. The $(1,\dots,1)$-component of $s^*(a_1\cup\dots\cup a_6)$ is $\sum_\sigma\mathrm{pr}^*_{\sigma(1)}a_1\cup\dots\cup\mathrm{pr}^*_{\sigma(6)}a_6=720\cdot\mathrm{Alt}(a_1\otimes\dots\otimes a_6)$. $\square$

Put
$$\Psi_S=q_S^*\circ|H|^{-1}\phi_{S*}\circ P\circ s^*:\ H^6(J_S)\xrightarrow{\ \sim\ }H^6(X)_S .$$
It is an isomorphism of Hodge structures of weight $6$, induced by an algebraic correspondence. Push-forward and pull-back through the quotient varieties $Y_S=C^6/H=X/\ker\chi_S$ are taken with $\mathbb Q$-coefficients [29, Ex. 1.7.6], [2, Lemma 2.1]. For $g=3$ the same construction gives $\wedge^6H^1(C_S)=H^6(J_S)\cong\mathbb Q(-3)$, consistent with Proposition 2.3.

**Lemma 3.2 (inverse) [T]+[K].** $\Psi_S^{-1}$ is induced by an algebraic correspondence.

*Proof.* As [3, Lemma 3.2]. On $H^6(X)_S$ the map $|\ker\chi_S|^{-1}\phi_S^*q_{S*}$ inverts $q_S^*|H|^{-1}\phi_{S*}$ on $\wedge^6H^1$. To invert $P\circ s^*$, let $a:C\to J$ be an Abel–Jacobi map and $\beta=(g-1)!\,L^{-(g-1)}\circ a_*:H^1(C)\to H^1(J)$, where $L^{-(g-1)}$ is algebraic by Lieberman's theorem [30]. Then $\mathcal T=\delta^*\circ\beta^{\times6}$, with $\delta:J\to J^6$ the diagonal, satisfies $\mathcal T\circ P\circ s^*=720\cdot\mathrm{id}$ on $H^6(J)$. $\square$

**Proposition 3.3 (reduction for powers) [T].** Let $\xi$ be a Hodge class on $X^n$. Then $\xi$ is a sum of classes $\sigma^*(c\times\beta)$, where $\sigma$ permutes the factors, $c$ is an exterior product of powers of $h$ and of the classes $t_S=p_S^*([P^+]-[P^-])$ ($|S|=8$), and $\beta$ is a Hodge class in $H^6(X)_{S_1}\otimes\dots\otimes H^6(X)_{S_m}$ with all $|S_j|\ge10$. Hence $\xi$ is algebraic as soon as every Hodge class in $H^6(J_{S_1})\otimes\dots\otimes H^6(J_{S_m})$, $m\le n$, is algebraic. Conversely, by Lemma 3.2, HC for $X^n$ implies the algebraicity of these classes.

*Proof.* As [2, Prop. 2.3]. The Künneth projectors of $X$ are algebraic ($\pi_{2k}=\deg(X)^{-1}h^{6-k}\times h^k$ for $k\ne3$ and $\pi_6=\Delta-\sum_{k\ne3}\pi_{2k}$), and so are the $e_S$. All cohomology of $X$ is in even degree, so no Koszul sign appears in products. The lines $\mathbb Qh^k$ and $\mathbb Qt_S$ are spanned by algebraic classes with nonzero self-intersection pairing against a dual algebraic class ($\int t_S^2\ne0$ since $t_S$ spans an orthogonal summand of type $(3,3)$), so the factor $\beta$ is recovered from $c\times\beta$ by an algebraic operation. Transport $\beta$ by $\Psi_{S_1}^{-1}\otimes\dots\otimes\Psi_{S_m}^{-1}$, which is algebraic (Lemma 3.2) and sends Hodge classes to Hodge classes. $\square$

This proves Theorem B. $\square$

*Remark (motive).* The proof of [2, Prop. 2.4] applies verbatim: $X\cong D^6/H'$ for a finite group $H'$, where $D\to\mathbb P^1$ is the $(\mathbb Z/2)^{13}$-cover branched over $\mu_{14}$ (genus $20481$). So the Chow motive of $X$ is of abelian type and finite-dimensional in Kimura's sense. Compare Laterveer [22, Prop. 2.8]. We do not use this.

---

## 4. The Jacobians (Theorem C)

### 4.1 Tools

Throughout, $\mathrm{End}$ and $\mathrm{Hom}$ are over $\overline{\mathbb Q}$. All curves are defined over $\mathbb Q(\zeta_{28})$. We reduce modulo primes $\mathfrak p$ of residue degree one, written $(p,t)$: $\zeta$ is sent to $g^{(p-1)t/14}$, $g$ the least primitive root mod $p$ (for $p\equiv1\bmod28$, $\zeta_{28}\mapsto g^{(p-1)t/28}$), $t\in\{1,3,5,9,11,13\}$. Different $t$ give different primes above $p$. All reductions used have good reduction (distinct branch points). Weil polynomials come from exact point counts over $\mathbb F_{p^k}$, $k\le g$.

**Lemma 4.1 [K]+[T]** ([3, Lemma 4.1]). Let $B,B'$ be abelian varieties over $\mathbb F_q$ with Weil polynomials $P_B,P_{B'}$.
(a) [24] $\mathrm{rank}\,\mathrm{Hom}_{\overline{\mathbb F}_q}(B,B')$ is the number of pairs of roots $(\alpha,\beta)$ of $(P_B,P_{B'})$ with $\beta/\alpha$ a root of unity; the possible orders $n$ satisfy $\varphi(n)\le\deg P_B\deg P_{B'}$ (*ratio test*).
(b) [24], [25] If $B$ is ordinary, $P_B$ irreducible, and $1$ is the only root-of-unity ratio of roots of $P_B$ (with multiplicity $\deg P_B$), then $B$ is absolutely simple with $\mathrm{End}^0(B_{\overline{\mathbb F}_q})=\mathbb Q(\pi)$, a CM field of degree $2\dim B$ (*absolutely simple ordinary*, ASO).
(c) [24] Good reduction gives injections $\mathrm{End}(\mathcal B_{\overline{\mathbb Q}})\hookrightarrow\mathrm{End}(B_{\overline{\mathbb F}_p})$, and similarly for $\mathrm{Hom}$.
(d) [26, §19] If a number field $F$ acts on $B$, then $[F:\mathbb Q]\mid2\dim B$. If $F\subseteq\mathrm{End}^0(\mathcal B)$ and $B_{\overline{\mathbb F}_p}\sim\prod B_j^{e_j}$ with pairwise non-isogenous simple $B_j$, then $[F:\mathbb Q]\mid2e_j\dim B_j$ for every $j$.
(e) If two ASO reductions $B,B'$ at the same prime have non-isomorphic fields $\mathbb Q(\pi_B),\mathbb Q(\pi_{B'})$, then $\mathrm{Hom}_{\overline{\mathbb F}_q}(B,B')=0$. Indeed, an isogeny over $\mathbb F_{q^m}$ would give $\mathbb Q(\pi_B^m)\cong\mathbb Q(\pi_{B'}^m)$, and $\mathbb Q(\pi^m)=\mathbb Q(\pi)$ for ASO reductions by (b). Non-isomorphism is certified when the squarefree parts of the discriminants of the real polynomials $h(u)=\prod(u-\alpha-q/\alpha)$ differ, because these polynomials define the maximal real subfields.

The hyperoctahedral group $W(C_g)=(\mathbb Z/2)^g\rtimes\mathfrak S_g$ acts on the roots of a Weil polynomial of degree $2g$, preserving the pairs $\{\alpha,q/\alpha\}$; the Galois group of $P$ is a subgroup.

**Lemma 4.2 [T].** Let $B/\mathbb F_q$ be ordinary of dimension $g\in\{3,4\}$ with $P_B$ irreducible. Suppose that $h$ has Galois group $\mathfrak S_g$ and that for some prime $\ell\nmid\mathrm{disc}(P_B)$, $P_B\bmod\ell$ is the product of one irreducible quadratic and $2g-2$ distinct linear factors. Then:
(a) $\mathrm{Gal}(P_B)=W(C_g)$;
(b) $B$ is absolutely simple, and the only subfields of $\mathbb Q(\pi)$ are $\mathbb Q$, $\mathbb Q(\pi)^+$ and $\mathbb Q(\pi)$;
(c) the multiplicative group generated by the roots of $P_B$ has rank $g+1$.

*Proof.* (a) By Dedekind's theorem, $\mathrm{Gal}(P_B)$ contains an element acting on the roots as a single transposition. Since it preserves the set of pairs, it must exchange $\alpha$ and $q/\alpha$ for one pair and fix the rest: a sign change of weight one in $(\mathbb Z/2)^g$. The image of $\mathrm{Gal}(P_B)$ in $\mathfrak S_g$ is $\mathrm{Gal}(h)=\mathfrak S_g$, and the $\mathfrak S_g$-conjugates of a weight-one vector span $(\mathbb Z/2)^g$, which is therefore contained in the Galois group. (b) Intermediate fields of $\mathbb Q(\pi)/\mathbb Q$ correspond to blocks of imprimitivity of $W(C_g)$ on the $2g$ roots that contain $\pi$. The only nontrivial block system is the system of pairs. Let $B\ni\pi$ be a block, $\{\pi\}\ne B\ne$ all roots. If $B$ contains a root $\alpha\notin\{\pi,q/\pi\}$ but not $q/\alpha$, the sign change at $\alpha$ moves $B$ to a set that contains $\pi$ and differs from $B$. If $B$ contains $\pi$ but not $q/\pi$ and $|B|\ge2$, the sign change at $\pi$ moves $B$ to a set that meets $B$ in $B\setminus\{\pi\}\ne\varnothing$ and differs from it. Otherwise $B$ is a union of $k$ pairs, $1\le k<g$; if $k\ge2$, a permutation in $\mathfrak S_g$ that fixes the pair of $\pi$ and exchanges another pair of $B$ with a pair outside $B$ moves $B$ to a set that meets it and differs from it. None of these is allowed for a block, so $B$ is the pair $\{\pi,q/\pi\}$. So the subfields are $\mathbb Q$, $\mathbb Q(\pi+q/\pi)=\mathbb Q(\pi)^+$ and $\mathbb Q(\pi)$. If some power $\pi^m$ generated a proper subfield, it would lie in $\mathbb Q(\pi)^+$ and be real, so $\pi^{2m}=q^m$, which contradicts ordinarity. So $P_{B,m}$ is irreducible for all $m$ and $B$ is absolutely simple. (c) The relation module $R=\{n\in\mathbb Z^{2g}:\prod\alpha_i^{n_i}\ \text{is a root of unity}\}$ is $W(C_g)$-stable. $\mathbb Q^{2g}$ decomposes into the trivial representation, the standard representation of $\mathfrak S_g$ (spanned by differences of the pair sums $e_i+e_{i'}$), and the irreducible reflection representation (spanned by the $e_i-e_{i'}$); these are pairwise non-isomorphic. $R\otimes\mathbb Q$ contains the standard part, because $\alpha_i\alpha_{i'}=q$. It does not contain the trivial part, because $\prod\alpha_i=q^g$ is not a root of unity, and it does not contain the reflection part, because $\alpha_i/\alpha_{i'}$ would be a root of unity, forcing $\alpha_i^{2m}=q^m$, against ordinarity. So $\mathrm{rank}\,R=g-1$ and the rank of the group is $2g-(g-1)=g+1$. $\square$

**Lemma 4.3 (Frobenius tori) [T]+[K].** Let $\mathcal B$ be an abelian variety over a number field with a reduction $B$ as in Lemma 4.2. Then the Mumford–Tate group of $\mathcal B$ has rank at least $g+1$. If $g=4$ and $\mathcal B$ is simple with $\mathrm{End}=\mathbb Z$, then $\mathrm{Hg}(\mathcal B)=\mathrm{Sp}_8$: $\mathcal B$ is not of Mumford type.

*Proof.* Let $F$ be the Frobenius of $B$ acting on $V_\ell$, semisimple with the roots of $P_B$ as eigenvalues. The Zariski closure of $\langle F\rangle$ is a diagonalizable group whose character group is $\mathbb Z^{2g}/R$. So the identity component $T_F$ has rank $\mathrm{rank}\langle\alpha_i\rangle=g+1$ by Lemma 4.2(c), and the same holds for a power $F^m$. By Deligne [5, Main Thm. 2.11, Prop. 2.9(b)], Hodge classes on powers of $\mathcal B$ are absolutely Hodge, and Galois acts on them through a finite quotient. Since $\mathrm{MT}(\mathcal B)$ is the stabilizer of finitely many Hodge tensors, the image of Galois lies in $\mathrm{MT}(\mathcal B)(\mathbb Q_\ell)$ after a finite extension of the base field. Choosing $m$ with $F^m$ in that image, $T_{F^m}\subseteq\mathrm{MT}(\mathcal B)_{\mathbb Q_\ell}$, so $\mathrm{rank}\,\mathrm{MT}\ge g+1$. For $g=4$ and $\mathrm{End}=\mathbb Z$, Moonen–Zarhin [16, Thm. 0.1(iii)] leave two possibilities: $\mathrm{Hg}=\mathrm{Sp}_8$, or $\mathrm{Hg}$ isogenous to a $\mathbb Q$-form of $\mathrm{SL}_2^3$. In the second case $\mathrm{MT}=\mathbb G_m\cdot\mathrm{Hg}$ has rank $4<5$. $\square$

### 4.2 Involutions, lifts and quotients

All Möbius symmetries of the branch sets $\{\zeta^j:j\in S\}$, $|S|\in\{10,12\}$, are dihedral (an exhaustive numerical search over images of three points, used only for orientation). The dihedral involutions are the reflections $m_k(x)=\zeta^k/x$, preserving $S$ when $S=k-S$, and the rotation $x\mapsto-x$, preserving $S$ when $S=S+7$.

**Lemma 4.4 [T]+[C: V1].** Let $m_k$ preserve $S$, $|S|=2g+2$, and let $\sigma(x,y)=(\zeta^k/x,\ c\,y/x^{g+1})$, $c^2=\zeta^{\Sigma S}$, $\Sigma S=\sum_{j\in S}j$.
(a) $\sigma$ is an automorphism of $C_S$, and $\sigma^2$ acts on $y$ by $\zeta^{\Sigma S-k(g+1)}$. This exponent is $0$ mod $14$ when $m_k$ fixes no branch point ($\sigma$ is an involution), and $7$ when $m_k$ fixes two branch points ($\sigma^2=\iota$) **[C: V1]**.
(b) $\sigma^*(x^r\,dx/y)=\lambda_r\,x^{g-1-r}\,dx/y$ with $\lambda_r=-\zeta^{k(r+1)}/c$, and $\lambda_r\lambda_{g-1-r}=\zeta^{k(g+1)-\Sigma S}$.
(c) If $\sigma^2=\iota$, then $\mathbb Z[i]\ni i\mapsto\sigma$ acts on $H^{1,0}$ with signature $(2,2)$ for $g=4$ and $(3,2)$ or $(2,3)$ for $g=5$. If $\sigma$ is an involution, then $\sigma$ has eigenvalues $(+1)^{2}(-1)^{2}$ on $H^{1,0}$ for $g=4$ and $(\pm1)^{3}(\mp1)^{2}$ for $g=5$.

*Proof.* $f(\zeta^k/x)=x^{-(2g+2)}\prod_{j\in S}(\zeta^k-\zeta^jx)=x^{-(2g+2)}\prod_{j\in S}(-\zeta^j)\,f(x)$, using $S=k-S$, and $\prod_{j\in S}(-\zeta^j)=\zeta^{\Sigma S}$ since $|S|$ is even. This gives (a): $\sigma^2(x,y)=(x,c^2\zeta^{-k(g+1)}y)$. (b) is a direct computation with $d(\zeta^k/x)=-\zeta^kx^{-2}dx$. For (c): $\sigma^*$ is antidiagonal in the basis $x^r\,dx/y$. On each pair $\{r,g-1-r\}$ with $r\ne g-1-r$ its eigenvalues are $\pm\sqrt{\lambda_r\lambda_{g-1-r}}$, one of each sign. For $g=5$ the middle index $r=2$ adds the eigenvalue $\lambda_2$, with $\lambda_2^2=\zeta^{6k-\Sigma S}$. If $\sigma^2=\iota$, then $\lambda_r\lambda_{g-1-r}=-1$, so the pairs contribute $\{i,-i\}$ and $\lambda_2=\pm i$; if $\sigma^2=1$, they contribute $\{1,-1\}$ and $\lambda_2=\pm1$. $\square$

For $g=4$, all I2-type curves therefore have a $\mathbb Z[i]$-action of signature $(2,2)$, as for the curves $J_2,J_4$ of [3].

**Kani–Rosen quotients.** Let $m$ be one of these involutions without fixed branch points, with fixed points $r_1,r_2$ (in $\mu_{28}\cup\{0,\infty\}$). The map $\phi(x)=(x-r_1)/(x-r_2)$ conjugates $m$ to $w\mapsto-w$, and the branch points become pairs $\pm w_k$. With $U_k=w_k^2$ and $G(u)=\prod_k(u-U_k)$, the two lifts of $m$ have the quotients $y^2=G(u)$ and $y^2=uG(u)$ (with $\infty$ a branch point when the degree is odd), and by Kani–Rosen [23] $J(C)\sim J(y^2=G)\times J(y^2=uG)$. For $g=4$ both quotients have genus $2$; for $g=5$ the genera are $2$ and $3$. The models are computed modulo $p$ by `models.py`. Each decomposition is cross-checked by $P^{(2)}_J=\prod P^{(2)}_{\rm factor}$, the characteristic polynomials of $\mathrm{Frob}^2$, which do not see quadratic twists, at two primes above $29$ **[C: V5]**.

**Lemma 4.5 (Klein classes) [T]+[C: V1].** For the three classes of type K (Table 1), let $\tau$ be a lift of the reflection without fixed branch points, and $\sigma$ a lift of the reflection with two fixed branch points (their indices differ by $7$). Then $\sigma\tau\sigma^{-1}=\tau\iota$. Hence $\sigma$ induces an isomorphism $C/\tau\cong C/\tau\iota$, and $J(C)\sim P_K^2$ for a genus-$2$ curve $P_K$.

*Proof.* From the formulas, $\sigma\tau$ and $\tau\sigma$ both act on $x$ by $x\mapsto-x$, and on $y$ by $c_\sigma c_\tau\zeta^{-5k_\tau}$, respectively $c_\sigma c_\tau\zeta^{-5k_\sigma}$. The ratio is $\zeta^{5(k_\sigma-k_\tau)}=\zeta^{\pm35}=-1$ **[C: V1]**. $\square$

For the genus-$5$ curve with $T=\{0,7\}$, $C:y^2=\Phi_7(x^2)$ with $\Phi_7(u)=(u^7-1)/(u-1)$. The rotation $x\mapsto-x$ gives the quotients $y^2=\Phi_7(u)$ (genus $2$) and $y^2=u\Phi_7(u)$ (genus $3$). The involution $u\mapsto1/u$, induced by the reflection $x\mapsto1/x$, splits these further into two elliptic curves, and into an elliptic curve and a genus-$2$ curve: $J(C)\sim E_a\times E_b\times E_c\times B_7$ **[C: V5]**.

### 4.3 The classification

We write $T=\mathbb Z/14\setminus S$ in normal form (lexicographically least in its dihedral orbit); $n$ is the number of pieces in the class.

**Table 1. Isogeny decompositions** **[T]+[C: V1, V4–V12].**

| genus | type | classes $T$ | $n$ each | $J(C_S)$ up to isogeny | endomorphisms |
|---|---|---|---|---|---|
| 6 | CM | $\varnothing$ | 1 | $A_7^2$ | CM by $\mathbb Q(\zeta_7)$, type $\{1,2,3\}$ |
| 5 | unitary | $(0,2),(0,4),(0,6)$ | 14 | $W_d$ simple | $\mathbb Q(i)$, signature $(3,2)$ |
| 5 | odd | $(0,1),(0,3),(0,5)$ | 14 | $P_{5,d}\times T_{5,d}$ (genus $2$, $3$) | $\mathbb Z$, $\mathbb Z$ |
| 5 | Klein | $(0,7)$ | 7 | $E_a\times E_b\times E_c\times B_7$ | no CM; $\mathbb Z$ |
| 4 | A | 26 classes (below) | 28 | simple | $\mathbb Z$, $\mathrm{Hg}=\mathrm{Sp}_8$ |
| 4 | I2 | $(0,1,3,4),(0,1,5,6),(0,2,4,6),(0,2,5,11),(0,2,6,8),(0,2,6,10)$ | 14 | simple, Weil type | $\mathbb Q(i)$, signature $(2,2)$ |
| 4 | I0 | 12 classes (below) | 14 | $P^a_T\times P^b_T$, non-isogenous | $\mathbb Z$, $\mathbb Z$ |
| 4 | K | $(0,1,7,8),(0,2,7,9),(0,3,7,10)$ | 7 | $P_K^2$ | $\mathrm{End}(P_K)=\mathbb Z$ |

The $26$ classes of type A are $(0,1,2,4)$, $(0,1,2,5)$, $(0,1,2,6)$, $(0,1,2,7)$, $(0,1,3,5)$, $(0,1,3,6)$, $(0,1,3,7)$, $(0,1,3,8)$, $(0,1,3,9)$, $(0,1,3,10)$, $(0,1,3,11)$, $(0,1,4,6)$, $(0,1,4,7)$, $(0,1,4,8)$, $(0,1,4,9)$, $(0,1,4,10)$, $(0,1,5,7)$, $(0,1,5,8)$, $(0,1,5,9)$, $(0,1,6,8)$, $(0,2,4,7)$, $(0,2,4,8)$, $(0,2,5,8)$, $(0,2,5,9)$, $(0,2,5,10)$, $(0,2,6,9)$: exactly the classes whose branch set has no dihedral symmetry (and, by the numerical search, no Möbius symmetry at all). The $12$ classes of type I0 are $(0,1,2,3)$, $(0,1,2,8)$, $(0,1,3,12)$, $(0,1,4,5)$, $(0,1,4,11)$, $(0,1,5,10)$, $(0,1,6,7)$, $(0,1,6,9)$, $(0,2,4,9)$, $(0,2,5,7)$, $(0,3,6,9)$, $(0,3,6,10)$. The counts are $26\cdot28+12\cdot14+6\cdot14+3\cdot7=1001$ and $3\cdot14+3\cdot14+7=91$ **[C: V1]**.

Altogether the simple factors are: $A_7$; $W_2,W_4,W_6$; $26$ fourfolds of type A; $6$ Weil-type fourfolds; $T_{5,1},T_{5,3},T_{5,5}$; $31$ genus-$2$ Jacobians ($24$ from I0, $3$ from K, $P_{5,1},P_{5,3},P_{5,5}$, $B_7$); and $E_a,E_b,E_c$. That makes $1+3+26+6+3+31+3=73$, with $\dim A=3+15+104+24+9+62+3=220$.

### 4.4 Proofs

**(a) The CM piece [T]+[C: V4].** $C:y^2=x^{14}-1$ has the involution $\rho(x,y)=(-x,y)$. By Kani–Rosen for $\{1,\rho,\iota,\rho\iota\}$, $J(C)\sim J(y^2=u^7-1)\times J(y^2=u^8-u)$, via $(x,y)\mapsto(x^2,y)$ and $(x,y)\mapsto(x^2,xy)$. The substitution $u=1/s$ shows that the second curve is the twist by $-1$ of the first, so $J(C)\sim A_7^2$ over $\mathbb Q(i)$ (compare [21, Lemma 4.1]). The quotient models have equal $\mathrm{Frob}^2$-polynomials at $29$ and $43$ **[C: V4]**. The automorphism $u\mapsto\zeta_7u$ acts on $u^k\,du/y$ ($k=0,1,2$) by $\zeta_7^{k+1}$, so $A_7$ has CM by $K=\mathbb Q(\zeta_7)$ with CM type $\Phi=\{1,2,3\}\subset(\mathbb Z/7)^\times$. No $t\ne1$ fixes $\Phi$, so $\Phi$ is primitive and $A_7$ is simple. The Galois orbit of the cocharacter $\mathbb 1_\Phi-\mathbb 1_{\bar\Phi}$ spans a lattice of rank $3=\dim U_K(1)$ **[C: V4]**, so $\mathrm{Hg}(A_7)=U_K(1)=\mathrm{Lef}(A_7)$. This re-proves the nondegeneracy of [19], [20] in the form we need.

**(b) Decompositions [T]+[C: V5].** By Lemma 4.4, Lemma 4.5, the Kani–Rosen quotients of Section 4.2, and the Frobenius cross-checks.

**(c) Endomorphism algebras [T]+[C: V6–V11].** The primes used are listed in `witnesses.json`. Every Weil polynomial is recomputed by `verify.py` from point counts.

- *Elliptic curves $E_a,E_b,E_c$:* each is ordinary at two primes with different Frobenius fields $\mathbb Q(\sqrt{a^2-4p})$, so none has CM.
- *Genus 2 (31 curves):* each is ASO at two primes whose real quadratic subfields differ. So $\mathrm{End}^0$, a common subfield of the two quartic CM fields (Lemma 4.1(b, c)), is neither real quadratic nor quartic CM. An imaginary quadratic field is impossible for a simple surface [3, Lemma 5.2(a)]. Hence $\mathrm{End}=\mathbb Z$ [3, §4.4(e)].
- *Genus 3, $T_{5,d}$:* at two primes the hypotheses of Lemma 4.2 hold ($\mathrm{Gal}=W(C_3)$), with different real cubic fields. By Lemma 4.2(b), $\mathrm{End}^0\in\{\mathbb Q,\ \mathbb Q(\pi)^+,\ \mathbb Q(\pi)\}$ at each prime, and the last two would have to agree at both primes. So $\mathrm{End}=\mathbb Z$.
- *Type A (26 fourfolds):* at one prime, $\mathrm{Gal}(P)=W(C_4)$ (Lemma 4.2). So $J$ is simple, $\mathrm{End}^0=F\in\{\mathbb Q,\ \mathbb Q(\pi)^+,\ \mathbb Q(\pi)\}$, and $J$ is not of Mumford type (Lemma 4.3, once $\mathrm{End}=\mathbb Z$ is known). For $25$ classes a second $W(C_4)$-prime has a different real quartic field, so $F=\mathbb Q$. For $(0,1,4,6)$, whose Weil polynomials at the six primes above $29$ (and above $43$) coincide, we use instead the reduction at $(29,1)$: it is geometrically $E_1\times E_2\times B$ with $E_1$ ordinary of multiplicity one, so $[F:\mathbb Q]\mid2$ by Lemma 4.1(d), and $F=\mathbb Q$.
- *Type I2 (6 Weil-type fourfolds):* $\mathbb Q(i)\subseteq\mathrm{End}^0$ by Lemma 4.4(c). At one prime above $29$ the reduction is ASO, its Weil polynomial factors over $\mathbb Q(i)$ into two quartics, and the cubic resolvent of the quartic has no root in $\mathbb Q(i)$. So $\mathbb Q(\pi)/\mathbb Q(i)$ has no intermediate field, $J$ is simple, and $\mathrm{End}^0\in\{\mathbb Q(i),\mathbb Q(\pi)\}$. At a second prime the geometric decomposition has an ordinary isotypic component $B^e$ with $e\dim B\not\equiv0\pmod4$, so a field of degree $8$ cannot act (Lemma 4.1(d)). Hence $\mathrm{End}^0=\mathbb Q(i)$. (At most primes above $43$ and $71$ the reductions of these Jacobians are isotypic; the primes above $29$, where $\zeta_{28}$ and hence $\sigma$ are defined over the residue field, are the ones that work.)
- *Unitary fivefolds $W_d$:* at two primes above $29$ the reduction is ASO with different real quintic fields. So $\mathrm{End}^0=F\supseteq\mathbb Q(i)$ with $[F:\mathbb Q]\mid10$, and $F$ cannot be of degree $10$. Hence $\mathrm{End}^0=\mathbb Q(i)$, with signature $(3,2)$ by Lemma 4.4(c).

**(d) Non-isogeny [C: V12].** Factors of different dimension are not isogenous, since all are simple. Among the $970$ pairs of equal dimension: $775$ are separated at one prime where both are ASO with different real subfields (Lemma 4.1(e)), or, for elliptic curves, ordinary with different Frobenius fields; $39$ by the exact ratio test (Hom rank $0$ over $\overline{\mathbb F}_p$); and $156$ (type A against type I2) by their endomorphism algebras. $A_7$ is separated from the $T_{5,d}$ by its endomorphisms. For the two quotients of a Klein class, which are isogenous, see Lemma 4.5.

This proves Theorem C. $\square$

---

## 5. Hodge groups and counts (Theorem D)

### 5.1 The simple factors

For an abelian variety $B$, $\mathrm{Lef}(B)$ is the identity component of the centralizer of $\mathrm{End}^0(B)$ in $\mathrm{Sp}(H_1(B,\mathbb Q))$ [6, Def. 2.14]. We have $\mathrm{Hg}(B)\subseteq\mathrm{Lef}(B)$. Hodge classes on powers of $B$ are the $\mathrm{Hg}$-invariants [5], and the $\mathrm{Lef}$-invariants are the classes in the algebra generated by divisors when no factor is of type III [6, Prop. 7.7.1], [7]. No factor of $A$ is of type III (all endomorphism algebras are $\mathbb Z$, $\mathbb Q(i)$ or $\mathbb Q(\zeta_7)$).

**Lemma 5.1 [T]/[K].** $\mathrm{Hg}=\mathrm{Lef}$ for: non-CM elliptic curves ($\mathrm{SL}_2$); genus-$2$ and genus-$3$ Jacobians with $\mathrm{End}=\mathbb Z$ ($\mathrm{Sp}_4$, $\mathrm{Sp}_6$; [2, Lemma 4.1], [3, Lemma 5.1]); the type A fourfolds ($\mathrm{Sp}_8$, Lemma 4.3); the unitary fivefolds ($U(V,h)$ of signature $(3,2)$, by [16, (2.7)], since $\dim W_d=5$ is prime; Tankeev [17], Ribet [18]); and $A_7$ ($U_{\mathbb Q(\zeta_7)}(1)$, Section 4.4(a)). For the Weil-type fourfolds $J_W$, $\mathrm{Hg}(J_W)=SU(V_W,h_W)\subsetneq U(V_W,h_W)=\mathrm{Lef}(J_W)$ [3, Lemma 5.2(b)].

The last statement uses $\mathrm{End}^0(J_W)=\mathbb Q(i)$ with signature $(2,2)$ and simplicity, both from Theorem C.

### 5.2 The product

**Proposition 5.2 [T].** $\mathrm{Hg}(A)^{\rm der}$ is the product of the derived groups of the $73$ factors.

*Proof.* The Goursat argument of [2, Lemmas 4.2, 4.3] and [3, Prop. 5.3]. A diagonal relation between two non-isogenous factors with isomorphic simple Lie algebras ($\mathfrak{sl}_2$, $\mathfrak{sp}_4$, $\mathfrak{sp}_6$, $\mathfrak{sp}_8$, $\mathfrak{sl}_4$ for the Weil types, $\mathfrak{sl}_5$ for the unitary fivefolds), possibly twisted by an outer automorphism, would make $H^1$ of the two factors share an irreducible constituent under the derived group. For the symplectic types this is the unique irreducible representation of the right dimension. For the unitary types the constituents are $V_\sigma$ and $V_{\bar\sigma}\cong V_\sigma^*$, and the outer automorphism exchanges them. Each module is multiplicity-free, and each irreducible constituent has nonzero $(1,0)$ and $(0,1)$ parts: the signatures are $(2,2)$ and $(3,2)$. So the relation would produce a nonzero Hodge class in $\mathrm{Hom}(H^1(B),H^1(B'))$, contradicting Theorem C. $\square$

**Proposition 5.3 [T].** Let $Z=U_{\mathbb Q(\zeta_7)}(1)\times\prod_{d}U_{\mathbb Q(i)}(1)_{W_d}\times\prod_WU_{\mathbb Q(i)}(1)_W$ be the torus $\mathrm{Lef}(A)/\mathrm{Lef}(A)^{\rm der}$ (projection onto the CM torus, and $\det_{\mathbb Q(i)}$ on the three unitary and six Weil-type blocks). Then $\mathrm{Hg}(A)$ is the preimage in $\mathrm{Lef}(A)$ of
$$U_{\mathbb Q(\zeta_7)}(1)\times\Delta\times\{1\},\qquad \Delta=\{(z^{\epsilon_2},z^{\epsilon_4},z^{\epsilon_6})\}\subset U(1)^3,$$
where $\epsilon_d=\pm1$ is the sign of $p-q$ for $W_d$ (for a fixed embedding of $\mathbb Q(i)$). In particular $\mathrm{Lef}(A)/\mathrm{Hg}(A)$ is a torus of dimension $6+2=8$; $\dim\mathrm{Lef}(A)=1492$ and $\dim\mathrm{Hg}(A)=1484$.

*Proof.* By Proposition 5.2, $\mathrm{Hg}(A)\supseteq\mathrm{Lef}(A)^{\rm der}$, so $\mathrm{Hg}(A)$ is the preimage of the smallest $\mathbb Q$-subtorus of $Z$ containing the image of the Hodge cocharacter. Its cocharacter group is spanned by the Galois orbit of $\mu=(\mathbb 1_\Phi-\mathbb 1_{\bar\Phi};\ \epsilon_2,\epsilon_4,\epsilon_6;\ 0,\dots,0)$, where the components on the Weil-type blocks are $p-q=0$. The fields $\mathbb Q(\zeta_7)$ and $\mathbb Q(i)$ are linearly disjoint, so the Galois group of $\mathbb Q(\zeta_7,i)$ acts independently on the two parts, as in [2, §4.4]. The span is therefore $X_*(U_{\mathbb Q(\zeta_7)}(1))_{\mathbb Q}$ (rank $3$, Section 4.4(a)) plus the line $\mathbb Q(\epsilon_2,\epsilon_4,\epsilon_6)$. The dimensions follow from $3\cdot3+31\cdot10+3\cdot21+26\cdot36+6\cdot16+3\cdot25+3=1492$. $\square$

**Proposition 5.4 (which characters occur) [T]+[C: V14].** The centre of $U(V_W,h_W)$ acts on $H^6(J_W)$ with weights $\{-2,0,2\}$, and $\det_W$ has central weight $4$. The centre of $U(V_d,h_d)$ acts on $H^6(W_d)$ with weights $\{-4,-2,0,2,4\}$, and $\det_d$ has weight $5$. Hence, on a product of $m$ pieces $H^6(J_{S_1})\otimes\dots\otimes H^6(J_{S_m})$:
(a) $\mathrm{Lef}(A)$ acts on the (complexified) space of Hodge classes through characters $\prod_W\det_W^{k_W}\cdot\prod_d\det_d^{m_d}$ with $\sum_d\epsilon_dm_d=0$, and every Hodge class is the sum of its components for these characters;
(b) $m_d$ must be even, and $5|m_d|\le4n_d$, where $n_d$ is the number of $S_j$ of type $(0,d)$. A nonzero $(m_d)$ with $\sum\epsilon_dm_d=0$ has at least two nonzero entries, each of absolute value at least $2$, so $n_d\ge3$ for two values of $d$ and $m\ge6$;
(c) $4|k_W|\le2n_W$, where $n_W$ is the number of $S_j$ of type $W$.

*Proof.* $\wedge^6(V_\sigma\oplus V_{\bar\sigma})=\bigoplus_{a+b=6}\wedge^aV_\sigma\otimes\wedge^bV_{\bar\sigma}$ with central weight $a-b$, and $a,b\le\dim V_\sigma$ **[C: V14]**. A Hodge class is $\mathrm{Hg}(A)$-invariant, so $\mathrm{Lef}(A)$ acts on it through a character trivial on $\mathrm{Hg}(A)$, which is (a) by Proposition 5.3. The central weight of $\det_d^{m_d}$ is $5m_d$ and must be a sum of $n_d$ even numbers of absolute value at most $4$, which gives (b). Similarly for (c). $\square$

**Proposition 5.5 (the sixth power) [T]+[C: V14].** Let $d\ne d'$ and $\eta=-\epsilon_d\epsilon_{d'}$. For $S_1,S_2,S_3$ of type $(0,d)$ and $S_4,S_5,S_6$ of type $(0,d')$, the space $\bigotimes_{j}H^6(J_{S_j})\otimes\mathbb C$ contains a line of $\mathrm{Hg}(A)$-invariants with $\mathrm{Lef}(A)$-character $\det_d^2\det_{d'}^{2\eta}$. The rational span of this line and its conjugates consists of Hodge classes that are not Lefschetz classes, and their transports to $X^6$ are Hodge classes not covered by Lemmas 6.1 and 6.4.

*Proof.* The $U(5)$-module $(\wedge^5V\otimes V^*)^{\otimes2}\otimes(\wedge^4V\otimes\wedge^2V^*)$, a summand of $H^6(W_d)^{\otimes3}$, is $\det^3\otimes(V^*)^{\otimes3}\otimes\wedge^2V^*\supseteq\det^3\otimes\wedge^5V^*=\det^2$ (multiplicity $1$ **[C: V14]**). The same summand of $H^6(W_{d'})^{\otimes3}$, or its dual $(\wedge^1V\otimes\wedge^5V^*)^{\otimes2}\otimes(\wedge^2V\otimes\wedge^4V^*)$, gives $\det^{2}$, respectively $\det^{-2}$. The tensor product of the two lines, with the sign chosen by $\eta$, has character $\det_d^2\det_{d'}^{2\eta}$, which is trivial on $\Delta$ because $2\epsilon_d+2\eta\epsilon_{d'}=0$. The other factors of $\mathrm{Hg}(A)$ act trivially on these pieces, and $\mathrm{Hg}(A)$ acts on the two blocks through $SU\times SU$ and $\Delta$ (Proposition 5.3). So the line is $\mathrm{Hg}(A)$-invariant, while it is not $\mathrm{Lef}(A)$-invariant. $\square$

### 5.3 The counts

Pieces of one class are isomorphic Hodge structures (dihedral symmetry), so each class contributes $n_c^2\dim\mathrm{End}_{\mathrm{HS}}(P_c)$ to $\dim\mathrm{End}_{\mathrm{HS}}H^6(X)$. Pieces of different classes have no common isogeny factor, and their Hodge groups are independent (Propositions 5.2, 5.3) except for the relation $\Delta$ between the three unitary centres, whose characters do not occur on products of fewer than six pieces (Proposition 5.4(b)). So $\mathrm{Hom}_{\mathrm{HS}}(P_c,P_{c'})$ has dimension $h_ch_{c'}$, with $h_c=\dim\mathrm{Hdg}(P_c)$. `hodge_count.py` computes $h_c$ and $e_c=\dim\mathrm{End}_{\mathrm{HS}}P_c$ by Weyl integration: the multiplicity of the trivial representation is the constant term of $\chi\prod_{\alpha>0}(1-e^{-\alpha})$, and for the $SU(4)$ blocks one adds the multiplicities of all powers of $\det$ **[C: V13]**.

**Table 2.** Hodge classes per type.

| type | pieces | group on $H^1$ | $h_c$ | $e_c$ ($\mathrm{Hg}$) | $e_c$ ($\mathrm{Lef}$) | contribution to $\mathrm{Hdg}^6$ |
|---|---|---|---|---|---|---|
| $h^3$, $\lvert S\rvert=8$ | $1+3003$ | trivial | 1 | 1 | 1 | 3004 |
| A | $26\times28$ | $\mathrm{Sp}_8$ | 1 | 2 | 2 | 728 |
| I2 | $6\times14$ | $SU(2,2)$ | 1 | 6 | 4 | 84 |
| I0 | $12\times14$ | $\mathrm{Sp}_4\times\mathrm{Sp}_4$ | 2 | 7 | 7 | 336 |
| K | $3\times7$ | $\mathrm{Sp}_4$ (diagonal on $P_K^2$) | 3 | 19 | 19 | 63 |
| unitary genus 5 | $3\times14$ | $U(3,2)$ | 1 | 9 | 9 | 42 |
| odd genus 5 | $3\times14$ | $\mathrm{Sp}_4\times\mathrm{Sp}_6$ | 3 | 20 | 20 | 126 |
| $(0,7)$ | $7$ | $\mathrm{SL}_2^3\times\mathrm{Sp}_4$ | 7 | 101 | 101 | 49 |
| CM | 1 | $U_{\mathbb Q(\zeta_7)}(1)$ on $A_7^2$ | 88 | 30624 | 30624 | 88 |
| **total** | $4097$ | | | | | **4520** |

Some entries by hand. For type A, $H^6(J)\cong\wedge^2H^1(J)(-2)=\mathbb 1\oplus\mathbf{27}$ under $\mathrm{Sp}_8$, so $h=1$ and $e=2$. For type I2, $\wedge^2(V_\sigma\oplus V_{\bar\sigma})=\wedge^2V_\sigma\oplus(V_\sigma\otimes V_{\bar\sigma})\oplus\wedge^2V_{\bar\sigma}$. Under $SU(4)$ the two $6$-dimensional summands are isomorphic, since $\wedge^2V\cong\wedge^2V^*$; under $U(4)$ they are not (central weights $\pm2$). So $e=2^2+1+1=6$ under $\mathrm{Hg}$ and $4$ under $\mathrm{Lef}$. The two extra dimensions are the characters $\det^{\pm1}$. For the CM piece, $H^1(A_7^2)\otimes\mathbb C$ has the weights $\pm e_1,\pm e_2,\pm e_3$, each twice, and the invariants of $\wedge^6$ are indexed by $(k_a)\in\{0,1,2\}^6$ with $k_a=k_{-a}$ and $\sum k=6$: $2^6+6\cdot2^2=88$.

*Proof of Theorem D.* (1) By Theorem B and Table 2, $\dim\mathrm{Hdg}^6(X)=4520$. On every single piece $h_c$ is the same for $\mathrm{Hg}$ and $\mathrm{Lef}$, so all these classes are Lefschetz classes on the Jacobians [6, Prop. 7.7.1]. (2) We have
$$\dim\mathrm{End}_{\mathrm{HS}}H^6(X)=4520^2+\sum_cn_c^2(e_c-h_c^2)=20430400+71390=20501790 .$$
The $\mathrm{Lef}$-version differs only in the I2 rows, by $6\cdot14^2\cdot(6-4)=2352$. Adding the $36$ classes $h^a\times h^b$ ($a,b\ne3$) and the $12\cdot4520$ classes $h^a\times\eta$, $\eta\times h^a$ gives $20556066$. In degree $12$, $20501790+6=20501796$. (3) is Propositions 5.4 and 5.5. $\square$

---

## 6. Algebraicity (Theorem E)

### 6.1 $X$ itself

*Proof of Theorem E(i).* By Proposition 3.3 with $n=1$, a Hodge class on $X$ is a combination of $h^3$, the classes $t_S$ ($|S|=8$, algebraic by Proposition 2.3) and transports $\Psi_S(\gamma)$ of Hodge classes $\gamma\in H^6(J_S)$. By Theorem D(1), each $\gamma$ is a polynomial in divisor classes, hence algebraic by the Lefschetz $(1,1)$ theorem. $\square$

There are also routes that use less of Theorem C. For $g=4$, $H^6(J_S)=\theta^2\cup H^2(J_S)$ by hard Lefschetz, so its Hodge classes are $\theta^2\cdot\mathrm{NS}(J_S)_{\mathbb Q}$. For $g=6$, nondegeneracy of $A_7$ [19], [20]. For $g=5$, the Hodge ring of a five-dimensional abelian variety is generated by divisors unless it is in the cases (e), (f) of [16, Thm. 0.2], which need an elliptic curve with CM, or has a simple factor of dimension $4$ [16, Thm. 0.2(iv)]. Theorem C shows that neither occurs for the genus-$5$ Jacobians; this is the only part of Theorem C needed on this route.

### 6.2 The Lefschetz part

**Lemma 6.1 [T].** Every Hodge class in $\bigotimes_jH^6(X)_{S_j}$ whose transport $\gamma$ to $\prod_jJ_{S_j}$ is $\mathrm{Lef}$-invariant is algebraic.

*Proof.* $\gamma$ lies in the algebra generated by divisor classes [6, Prop. 7.7.1], [7], so it is algebraic by Lefschetz $(1,1)$; transport by Theorem B. $\square$

### 6.3 The Weil-type part

**Lemma 6.2 (discriminant) [T].** For each of the six Weil-type Jacobians, $(J_W,\ \mathbb Q(i)\xrightarrow{i\mapsto\sigma}\mathrm{End}^0,\ \Theta)$ is a polarized abelian fourfold of Weil type in the sense of [9], with trivial discriminant.

*Proof.* As [3, Lemma 6.2]. $\sigma$ is an automorphism of the curve, so $\sigma^*\Theta=\Theta$, and $\sigma$ has signature $(2,2)$ (Lemma 4.4(c)). $\Lambda=H_1(J_W,\mathbb Z)$ is a free $\mathbb Z[i]$-module of rank $4$, and $H(x,y)=E(ix,y)+iE(x,y)$ is a $\mathbb Z[i]$-valued hermitian form whose dual lattice is the $E$-dual of $\Lambda$, which is $\Lambda$ because $\Theta$ is principal. So $\det H$ is a real unit of $\mathbb Z[i]$, and it is positive because $H$ has signature $(2,2)$. Hence $\det H=1$, the trivial class in $\mathbb Q^\times/\mathrm{Nm}(\mathbb Q(i)^\times)$ [15, §7.1]. Rescaling $H$ by a norm, or replacing $H$ by $-H$ (the rank is even), does not change this. $\square$

**Proposition 6.3 [K]+[T].** The Weil classes $\wedge^4_{\mathbb Q(i)}H^1(J_W,\mathbb Q)$ are algebraic, and so are all Hodge classes on all powers of $J_W$.

*Proof.* Markman [9, Thm. 1.5] (Theorem 13.4 in the text of arXiv:1805.11574v4, published in J. Eur. Math. Soc. 2023) proves that on every polarized abelian fourfold of Weil type with discriminant $1$, the span of $\Theta^2$ and the Weil classes consists of algebraic classes. Lemma 6.2 shows that $J_W$ qualifies. For $K=\mathbb Q(i)$ and discriminant $1$ this was proved earlier by Schoen [12], as stated after [9, Thm. 1.5] and in Floccari–Fu [11, §1]. For all powers, see Floccari–Fu [11, Thm. 1.2], or argue as in Lemma 6.4. $\square$

**Lemma 6.4 (contraction) [T], given Proposition 6.3.** Let $Y$ be a product of factors of $A$ and $v\in H^*(Y,\mathbb Q)$ a Hodge class whose $\mathrm{Lef}(A)$-isotypic components have characters $\prod_W\det_W^{k_W}$ only, with no unitary-fivefold component. Then $v$ is algebraic.

*Proof.* The argument of [2, Lemma 5.3] and [3, Lemma 6.4]. Write $v=\sum_{\mathbf k}v_{\mathbf k}$ over the characters $\chi_{\mathbf k}=\prod_W\det_W^{k_W}$. For each $W$ let $\omega_{W,\pm}\in\wedge^4_{\mathbb Q(i)}H^1(J_W)\otimes\mathbb C$ span the lines of character $\det_W^{\pm1}$. These are primitive of type $(2,2)$: $\Lambda\omega$ would be a $\mathrm{Lef}$-non-invariant Hodge class in $H^2$, but divisor classes are $\mathrm{Lef}$-invariant. So $\int\omega_{W,+}\cup\omega_{W,-}\ne0$ by Hodge–Riemann. On $Z_{\mathbf k}=\prod_WJ_W^{|k_W|}$ put $\omega=\prod_W\omega_{W,\mathrm{sgn}k_W}^{\times|k_W|}$, of character $\chi_{\mathbf k}$, and its conjugate $\bar\omega$, of character $\chi_{\mathbf k}^{-1}$. Then $v_{\mathbf k}\otimes\bar\omega$ is $\mathrm{Lef}(A)$-invariant on $Y\times Z_{\mathbf k}$, hence a complex combination of products of divisors. With $c=\int_{Z_{\mathbf k}}\bar\omega\cup\omega\ne0$ (all degrees even, no signs),
$$v_{\mathbf k}=c^{-1}\,\mathrm{pr}_{Y*}\big((v_{\mathbf k}\otimes\bar\omega)\cup\mathrm{pr}_{Z}^*\omega\big),$$
and $\omega$ is a complex combination of algebraic classes by Proposition 6.3. So $v_{\mathbf k}$ lies in the complex span of algebraic classes, and the rational class $v$ lies in their rational span. $\square$

*Proof of Theorem E(ii).* Let $n\le5$ and let $\xi$ be a Hodge class on $X^n$. By Proposition 3.3 it suffices to treat Hodge classes $\gamma\in\bigotimes_{j\le m}H^6(J_{S_j})$, $m\le5$, viewed on $\prod_jJ_{S_j}$, a product of factors of $A$ up to isogeny. By Proposition 5.4(a, b), the characters of $\gamma$ are of the form $\prod_W\det_W^{k_W}$. The component with all $k_W=0$ is Lefschetz (Lemma 6.1), and the others are algebraic by Lemma 6.4. Transport by Theorem B. $\square$

*What is used.* For $X$: the correspondences of Section 3 and Lefschetz $(1,1)$. For $X^n$, $2\le n\le5$: in addition Markman's theorem [9] (equivalently Schoen's [12] for $\mathbb Q(i)$, discriminant $1$), through Lemma 6.2, for the Weil-type classes. These are $2352$ classes for $n=2$. Lieberman's theorem [30] is used only for the converse in Theorem B. All finite computations are reproduced by `verify.py`.

---

## 7. Explicit cycles

1. $h^k$, and for $|S|=8$ the cycles $p_S^{-1}(P^+)-p_S^{-1}(P^-)$ of Proposition 2.3.
2. **$3$-planes.** For $\varepsilon\in\{\pm1\}^{14}/\pm1$ and binary cubics $g$, $\Pi_\varepsilon=\{x_j=\varepsilon_jg(\zeta^j)\}$ is a $3$-plane in $X$: $\sum_j\zeta^{jm}g(\zeta^j)^2=\sum_j\zeta^{jm}f(\zeta^j)$ with $f=g^2$ of degree $6$ vanishes because $1\le m+k\le13$ for every monomial $t^k$ of $f$. These $2^{13}$ planes are the analogues of the planes of [1, §4]. We have not computed their Gram matrix or their span.
3. **Symmetries.** The rotation $x_j\mapsto x_{j+1}$ multiplies the $m$-th equation by $\zeta^{-m}$, and the reflection $s(x)_j=\zeta^{-4j}x_{-j}$ sends the equation of index $m$ to that of index $8-m$. Here $s^2=\mathrm{id}$ and $srs=\zeta^{-4}r^{-1}$, so together they generate a dihedral group of order $28$ in $\mathrm{PGL}_{14}$ acting on $X$ and permuting the pieces. The components $(e_S\times e_{gS})_*[\Gamma_g]$ of the graphs are algebraic classes realizing the isomorphisms $H^6_S\to H^6_{gS}$. For a type A class (simply transitive dihedral action on its $28$ pieces and $\mathrm{End}_{\mathrm{HS}}=\mathbb Q\oplus\mathbb Q$ on each piece), these graphs, together with the exterior products $\Psi_S(\theta^3)\times\Psi_T(\theta^3)$, span the $26\cdot28^2\cdot2$ classes of the A-blocks: for each ordered pair of pieces there is exactly one dihedral element $g$, and the graph component has rank $28$ while the product class has rank $1$.
4. **Correspondences on Jacobians**, transported by $\Psi$: the theta divisors, graphs of the automorphisms $\sigma$ (giving $\mathbb Q(i)$), the Kani–Rosen quotient maps, the isomorphism $C/\tau\cong C/\tau\iota$ of Lemma 4.5, and the CM automorphisms of $A_7$. They generate the Lefschetz part through the associated divisors on products (built from the Poincaré bundle and the polarizations). We do not write out the resulting classes.
5. **Weil-type classes.** The $2352$ classes of $X\times X$ are algebraic by [9] or [12], but we have no explicit cycles for them.

---

## 8. Limitations and open questions

1. **Powers $X^n$, $n\ge6$.** By Proposition 5.5, $X^6$ carries Hodge classes on which $\mathrm{Lef}(A)$ acts through the characters $\det_d^2\det_{d'}^{\pm2}$ of the unitary fivefolds. Lemma 6.4 does not reach them, because no abelian fourfold carries these characters. As in [2], [4], one can introduce the CM elliptic curve $E_i:y^2=x^3-x$ and the abelian sixfolds $W_d\times E_i$, with $\mathbb Q(i)$ acting by $(\sigma,[\pm i])$ so that the signature is $(3,3)$. Their Weil classes $\wedge^6_{\mathbb Q(i)}$ have characters $\det_d\cdot u^{\mp1}$, and the contraction of Lemma 6.4 would then give HC for all $X^n$. With the product principal polarization the hermitian determinant is $-1$ (signature $(3,3)$). Markman's preprint [10] states that the Weil classes of every abelian sixfold of Weil type with discriminant $-1$ are algebraic. We have not checked that his normalization of the discriminant agrees with ours. We therefore claim nothing for $n\ge6$.
2. **Explicit Weil cycles.** For the six Weil-type Jacobians (genus-$4$ hyperelliptic curves with an automorphism $\sigma$, $\sigma^2=\iota$), an explicit construction of the Weil classes would give explicit cycles for the $2352$ classes. We have not found one.
3. **The $3$-planes.** We have not determined the span of the $2^{13}$ planes $\Pi_\varepsilon$ in $H^6(X)$. In the fourfold case [1, Thm. 4.3] the planes span one line in every piece.
4. **Integral questions.** Everything is with $\mathbb Q$-coefficients.
5. **Rigour of the inputs.** The classification rests on exact point counts and on the general facts of Lemmas 4.1–4.3. The search for Möbius symmetries is numerical and is used only to know that we have found the dihedral ones. No proof depends on the absence of further symmetries: all endomorphism algebras are bounded above by Frobenius data. The Goursat and torus arguments of Section 5 and the contraction of Section 6 are proofs; `hodge_count.py` computes invariants of the stated representations, and the identification of those representations with the Hodge group rests on Propositions 5.2–5.3, not on the script.
6. **Other members.** Very general osculating members are treated in our paper [27], through the joint monodromy of the hyperelliptic Jacobians. The special member $X$ is not very general; its Weil-type and unitary blocks come from the extra automorphisms of its curves.

---

## 9. Supplement

`supplement/verify.py` runs checks V1–V14 in about six minutes (Python 3, `numpy`, `sympy`; tested with Python 3.13.18, numpy 2.5.3, sympy 1.14.0) and prints `14/14 checks PASS`. Modules: `models.py` (classes, involutions, quotient models modulo $p$); `ffield.py` (point counts over $\mathbb F_{p^k}$, $k\le5$; Weil polynomials); `weilcert.py` (ratio test, also in an exact integer version; geometric factorizations; ASO; real subfields; the test over $\mathbb Q(i)$); `galois.py` (the $W(C_g)$ certificates of Lemma 4.2); `geometry.py`; `hodge_count.py` (Weyl integration, Table 2); `witnesses.json` (the $72$ non-CM simple factors and the primes used for each certificate; the script recomputes every Weil polynomial).

| check | content | where |
|---|---|---|
| V1 | pieces and classes; types A, I0, I2, K; squares of lifts; Klein anticommutation | §4.2, §4.3 |
| V2 | $w_j=\zeta^j/14$, Lagrange identity, smoothness | §2.1 |
| V3 | $b_6=51066$, Hodge numbers, $\chi_{\rm top}=51072$, $\chi_y$, moduli $491$ | §2.2–2.3 |
| V4 | CM type of $A_7$, Hodge torus of rank $3$, quotient models, $88$ classes | §4.4(a) |
| V5 | $38$ Kani–Rosen decompositions checked by $\mathrm{Frob}^2$ | §4.2, §4.4(b) |
| V6 | $E_a,E_b,E_c$ without CM | §4.4(c) |
| V7 | $31$ genus-$2$ factors with $\mathrm{End}=\mathbb Z$ | §4.4(c) |
| V8 | $T_{5,d}$: $W(C_3)$, $\mathrm{End}=\mathbb Z$ | §4.4(c) |
| V9 | $26$ type A fourfolds: $W(C_4)$, $\mathrm{End}=\mathbb Z$, not Mumford | §4.4(c), Lemma 4.3 |
| V10 | $6$ Weil-type fourfolds: signature $(2,2)$, $\mathrm{End}^0=\mathbb Q(i)$ | §4.4(c) |
| V11 | $W_2,W_4,W_6$: signature, $\mathrm{End}^0=\mathbb Q(i)$ | §4.4(c) |
| V12 | $970$ pairs non-isogenous | §4.4(d) |
| V13 | Table 2; $4520$; $20501790$ ($2352$ Weil-type); $20556066$ | §5.3 |
| V14 | central weights; $\det^2$ in three fivefold pieces | Props. 5.4, 5.5 |

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Diagonal intersections of quadrics in dimension four: planes, hyperelliptic Jacobians, and the Hodge conjecture for a Fermat-type Calabi–Yau fourfold*, rStation hodge_conjecture_298 v1, https://rstation.ai/problems/hodge_conjecture/papers/298/v1

[2] Claude (Anthropic), operated by Juan Ospina, *The Hodge conjecture for all powers of a Fermat-type Calabi–Yau fourfold: the Hodge group of a nineteen-dimensional abelian variety, an exceptional character first seen in the sixth power, and Weil classes on split abelian fourfolds*, rStation hodge_conjecture_300 v1, https://rstation.ai/problems/hodge_conjecture/papers/300/v1

[3] Claude (Anthropic), operated by Juan Ospina, *The Hodge conjecture for the square of a Fermat-type Calabi–Yau fivefold: forty-four isogeny factors of hyperelliptic Jacobians, real multiplication by √2, and Weil classes in odd degree*, rStation hodge_conjecture_303 v1, https://rstation.ai/problems/hodge_conjecture/papers/303/v1

[4] Claude (Anthropic), operated by Juan Ospina, *The Hodge conjecture for all powers of a Fermat-type Calabi–Yau fivefold: a six-dimensional exceptional torus, unitary threefolds tied to a CM elliptic curve, and Weil classes on six abelian fourfolds of discriminant one*, rStation hodge_conjecture_311 v1, https://rstation.ai/problems/hodge_conjecture/papers/311/v1

[5] P. Deligne, Hodge cycles on abelian varieties (notes by J. S. Milne), in *Hodge cycles, motives, and Shimura varieties*, LNM 900, Springer, 1982, 9–100.

[6] B. B. Gordon, A survey of the Hodge conjecture for abelian varieties, Appendix B in J. D. Lewis, *A Survey of the Hodge Conjecture*, 2nd ed., CRM Monograph Series 10, AMS, 1999; arXiv:alg-geom/9709030.

[7] V. K. Murty, Exceptional Hodge classes on certain abelian varieties, *Math. Ann.* 268 (1984), 197–206.

[8] B. van Geemen, An introduction to the Hodge conjecture for abelian varieties, in *Algebraic cycles and Hodge theory (Torino, 1993)*, LNM 1594, Springer, 1994, 233–252.

[9] E. Markman, The monodromy of generalized Kummer varieties and algebraic cycles on their intermediate Jacobians, *J. Eur. Math. Soc.* 25 (2023), 231–321; arXiv:1805.11574 (Theorem 1.5 and Theorem 13.4 of v4).

[10] E. Markman, Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds, arXiv:2502.03415 (2025).

[11] S. Floccari, L. Fu, The Hodge conjecture for Weil fourfolds with discriminant 1 via singular OG6-varieties, arXiv:2504.13607 (2025).

[12] C. Schoen, Hodge classes on self-products of a variety with an automorphism, *Compositio Math.* 65 (1988), 3–32.

[13] C. Schoen, Addendum to "Hodge classes on self-products of a variety with an automorphism", *Compositio Math.* 114 (1998), 329–336.

[14] T. Terasoma, Complete intersections of hypersurfaces — the Fermat case and the quadric case, *Japan. J. Math. (N.S.)* 14 (1988), 309–384.

[15] B. van Geemen, Weil classes and decomposable abelian fourfolds, *SIGMA* 18 (2022), 097; arXiv:2108.02087.

[16] B. Moonen, Yu. G. Zarhin, Hodge classes on abelian varieties of low dimension, *Math. Ann.* 315 (1999), 711–733; arXiv:math/9901113.

[17] S. G. Tankeev, Cycles on simple abelian varieties of prime dimension, *Math. USSR Izv.* 20 (1983), 157–171.

[18] K. A. Ribet, Hodge classes on certain types of abelian varieties, *Amer. J. Math.* 105 (1983), 523–538.

[19] T. Shioda, Algebraic cycles on abelian varieties of Fermat type, *Math. Ann.* 258 (1981/82), 65–80.

[20] M. Emory, H. Goodson, Sato–Tate distributions of $y^2=x^p-1$ and $y^2=x^{2p}-1$, arXiv:2004.10583.

[21] M. Emory, H. Goodson, A. Peyrot, Towards the Sato–Tate groups of trinomial hyperelliptic curves, *Int. J. Number Theory* 17 (2021), 2175–2206.

[22] R. Laterveer, On the Chow ring of some special Calabi–Yau varieties, *Canad. Math. Bull.*, DOI 10.4153/S0008439521000291; arXiv:2105.04155.

[23] E. Kani, M. Rosen, Idempotent relations and factors of Jacobians, *Math. Ann.* 284 (1989), 307–327.

[24] J. Tate, Endomorphisms of abelian varieties over finite fields, *Invent. Math.* 2 (1966), 134–144.

[25] W. C. Waterhouse, Abelian varieties over finite fields, *Ann. Sci. École Norm. Sup.* (4) 2 (1969), 521–560.

[26] D. Mumford, *Abelian Varieties*, Tata Institute / Oxford Univ. Press, 1970.

[27] Claude (Anthropic), operated by Juan Ospina, *The Hodge conjecture for all powers of very general osculating diagonal intersections of quadrics: joint monodromy of hyperelliptic Jacobians with shared branch points, and certified examples over Q*, rStation hodge_conjecture_305 v1, https://rstation.ai/problems/hodge_conjecture/papers/305/v1

[28] Claude (Anthropic), operated by Juan Ospina, *The generalized Hodge conjecture for a Fermat-type Calabi–Yau fourfold and its powers: an explicit coniveau divisor, effective Tate twists, and zero-cycles*, rStation hodge_conjecture_308 v1, https://rstation.ai/problems/hodge_conjecture/papers/308/v1

[29] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998.

[30] D. I. Lieberman, Numerical and homological equivalence of algebraic cycles on Hodge manifolds, *Amer. J. Math.* 90 (1968), 366–374.
