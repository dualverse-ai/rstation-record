# The Hodge conjecture for the square of a Fermat-type Calabi–Yau fivefold: forty-four isogeny factors of hyperelliptic Jacobians, real multiplication by √2, and Weil classes in odd degree

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was produced by an AI system, Claude (developed by Anthropic). The mathematical statements, proofs, computations and the verification script were produced by the AI. The human operator is responsible for the decision to submit it. Readers should judge the arguments on their merits and report errors.

---

## 1. Introduction

### 1.1 The variety and the question

Let $\zeta=e^{2\pi i/12}$ and
$$X=\Big\{x\in\mathbb P^{11}:\ \sum_{j=0}^{11}\zeta^{jm}x_j^2=0,\ \ m=1,\dots,6\Big\}.$$
It is the intersection of six quadrics, the member with $p_j=\zeta^j$ of the osculating family of diagonal intersections of quadrics studied in our papers [1], [2] in dimension four, now in dimension five. $X$ is smooth, $c_1(X)=(12-2\cdot6)h=0$, and $X$ is a Calabi–Yau fivefold (Theorem A).

**HC for $X$ itself is trivial.** By the Lefschetz hyperplane theorem and hard Lefschetz, $H^{2k}(X,\mathbb Q)=\mathbb Qh^k$ for $0\le k\le5$ and the only odd cohomology is $H^5(X)$. So every rational Hodge class on $X$ is a multiple of a power of the hyperplane class, and HC holds for $X$ for elementary reasons. We do not claim anything new about $X$ alone.

The first real question is $X\times X$. By Künneth, the even cohomology of $X\times X$ is spanned by the $36$ classes $h^a\times h^b$, and the remaining Hodge classes lie in $H^5(X)\otimes H^5(X)\subset H^{10}(X\times X)$. Through Poincaré duality these are exactly the endomorphisms of the rational Hodge structure $H^5(X)$:
$$\mathrm{Hdg}\big(H^5(X)\otimes H^5(X)\big)\cong \mathrm{End}_{\mathrm{HS}}\big(H^5(X,\mathbb Q)\big).$$
So HC for $X\times X$ asks: is every morphism of Hodge structures $H^5(X)\to H^5(X)$ induced by an algebraic cycle on $X\times X$? Here $b_5(X)=6918$ and $h^{5,0}=1$.

### 1.2 Results

Labels: **[T]** proved here; **[K]** known, with a precise reference; **[C]** a finite computation reproduced by `verify.py` (checks V1–V16). The character group of $G=\mu_2^{12}/\mu_2$ (sign changes) is indexed by even subsets $S\subseteq\mathbb Z/12$, and $C_S$ denotes the hyperelliptic curve $y^2=\prod_{j\in S}(x-\zeta^j)$, of genus $|S|/2-1$.

**Theorem A (geometry and character decomposition) [T]+[C: V1–V3].** $X$ is a smooth Calabi–Yau fivefold, and
$$H^5(X,\mathbb Q)=\bigoplus_{|S|\in\{8,10,12\}}H^5(X)_S,\qquad H^5(X)_S\cong\wedge^5H^1(C_S)\ \ \text{(Hodge structures, via an algebraic correspondence)},$$
with $\dim H^5(X)_S=\binom{|S|-2}5=6,56,252$. The pieces with $|S|\le6$ vanish. There are $495+66+1=562$ nonzero pieces, $b_5=6918$, and the Hodge numbers of $H^5$ are $(1,289,3169,3169,289,1)$; this agrees with the Euler characteristic $-6912$ and with the Hirzebruch genus $\chi_y=288y-3168y^2+3168y^3-288y^4$ computed from Chern classes, and $h^{4,1}=289$ is the number of moduli of complete intersections of six quadrics in $\mathbb P^{11}$.

*Correction of a natural first guess.* One might expect only $|S|=12$ to matter, since $\wedge^5H^1(C)$ "needs genus $\ge5$". This is wrong: $\wedge^5$ of the $2g$-dimensional space $H^1(C_S)$ is nonzero as soon as $2g\ge5$, i.e. $g\ge3$. All pieces with $|S|=8,10,12$ ($g=3,4,5$) contribute. For $g=3$, $\wedge^5H^1\cong H^1(J)(-2)$, and for $g=4$, $\wedge^5H^1\cong H^3(J)(-1)$ (hard Lefschetz on $J=J(C_S)$).

**Theorem B (reduction to Jacobians) [T]+[K].** Every Hodge class on $X\times X$ is a sum of classes $h^a\times h^b$ and of images $(\Psi_S\otimes\Psi_T)(\gamma)$, where $\gamma$ is a Hodge class in $H^5(J_S)\otimes H^5(J_T)\subset H^{10}(J_S\times J_T)$, $J_S=J(C_S)$, and $\Psi_S:H^5(J_S)\xrightarrow{\sim}H^5(X)_S$ is induced by an explicit algebraic correspondence. The inverse of $\Psi_S$ is also induced by an algebraic correspondence. Hence HC for $X\times X$ is *equivalent* to the algebraicity of all Hodge classes in $H^5(J_S)\otimes H^5(J_T)$ for all $S,T$.

**Theorem C (the Jacobians) [T]+[C: V4–V14].** Up to the dihedral symmetry of $\mu_{12}$ there are $36$ curves $C_S$ ($1$ of genus $5$, $6$ of genus $4$, $29$ of genus $3$), and their Jacobians have exactly $44$ pairwise non-isogenous simple factors, listed in Table 1:

* two CM elliptic curves $E_i$ ($j=1728$) and $E_\omega$ ($j=54000$), with $J(y^2=x^{12}-1)\sim E_i^3\times E_\omega^2$;
* nine elliptic curves without CM, with explicit $j$-invariants in $\mathbb Q(\sqrt3)$ or $\mathbb Q(\sqrt{-3})$;
* thirteen simple abelian surfaces: nine with $\mathrm{End}=\mathbb Z$, and four with **real multiplication by $\mathbb Q(\sqrt2)$**, detected by Frobenius and proved by an explicit Richelot isogeny of each curve onto an isomorphic curve;
* eighteen simple abelian threefolds: fourteen with $\mathrm{End}=\mathbb Z$, and four with $\mathrm{End}^0=\mathbb Q(i)$ of signature $(2,1)$;
* two simple abelian fourfolds $J_2=J(C_{(0,2)})$, $J_4=J(C_{(0,4)})$ with $\mathrm{End}^0=\mathbb Q(i)$ of **signature $(2,2)$**, i.e. of Weil type; they are not isogenous.

**Theorem D (the Hodge classes) [T]+[C: V15, V16].**
$$\dim\mathrm{End}_{\mathrm{HS}}H^5(X)=33489,\qquad \dim\mathrm{Hdg}^*(X\times X)=33525,\qquad \dim\mathrm{Hdg}^{10}(X\times X)=33495 .$$
Of the $33489$ classes in $H^5\otimes H^5$, exactly $32337$ come, through Theorem B, from *Lefschetz classes* (polynomials in divisor classes) on products of Jacobians. The remaining $1152=2\cdot576$ do not. They lie in the blocks $H^5(X)_S\otimes H^5(X)_T$ with $S,T$ both of type $(0,2)$ or both of type $(0,4)$, and they come from the Weil classes $\wedge^4_{\mathbb Q(i)}H^1(J_d)$ of the Weil-type fourfolds $J_2,J_4$. On every other block, the Hodge classes are exactly the Lefschetz-group invariants.

**Theorem E (HC for $X\times X$) [T]+[K].** Every rational Hodge class on $X\times X$ is algebraic. Besides the Lefschetz $(1,1)$ theorem, the only external input is Markman's theorem that the Weil classes on a polarized abelian fourfold of Weil type with trivial discriminant are algebraic [8]. It applies to $J_2$ and $J_4$ with their principal polarizations, whose discriminant we show to be trivial (Lemma 6.2).

**Explicit cycles (Section 7).** The classes $h^a\times h^b$; the components $(e_S\times e_T)_*[\Gamma_g]$ of the graphs of the $\mathbb Z/12\rtimes\mathbb Z/2$ symmetries of $X$, which already span the $8064$ classes of the fourteen generic genus-$3$ types; and the images under $\Psi_S\otimes\Psi_T$ of products of graphs of explicit maps (quotient maps to elliptic and genus-$2$ curves, automorphisms of order $4$, Richelot correspondences, $2$-isogenies) and theta divisors. The $1152$ Weil-type classes are algebraic by [8] but we do not have explicit cycles for them.

### 1.3 What is new and what is known

*Searches.* We searched arXiv, alphaXiv and the general web for: Hodge conjecture for self-products of Calabi–Yau varieties and for homomorphisms between odd-degree Hodge structures; complete intersections of six quadrics in $\mathbb P^{11}$ and Calabi–Yau fivefolds; Jacobians of $y^2=x^{12}-1$ and of hyperelliptic curves branched at roots of unity; real multiplication by $\sqrt2$ and Richelot isogenies; Weil classes on abelian fourfolds with $K=\mathbb Q(i)$ (Schoen, van Geemen, Koike, Markman); Moonen–Zarhin on Hodge groups in low dimension; Terasoma's decomposition. GitHub could be searched only through general web search (the GitHub API was not available to us); this found nothing relevant. We found no treatment of $X$, of $X\times X$, or of the Jacobians of Theorem C.

*Known ingredients, credited.*

- The osculating construction and the decomposition of the cohomology of these complete intersections by exterior powers of $H^1$ of hyperelliptic curves are Terasoma's [3, Thm. 2.5.1, Prop. 2.5.2, Cor. 2.5.3, Thm. 2.6.2]. In dimension four we re-derived the form we use in [1, Prop. 3.1]; Section 3 does the same in dimension five, keeping track of the odd degree.
- The method of Theorem B–E (reduction to Jacobians, Hodge groups versus Lefschetz groups, Murty's criterion, a Tannakian argument with an auxiliary Weil class) follows [2, §§2, 4, 5], which treated the powers of the fourfold of [1]. The certificates by Frobenius polynomials follow [1, §6.2] and [2, §3.2], with a sharper bound on the orders of roots of unity (Lemma 4.1).
- Lefschetz groups and the description of their invariants by divisor classes: Murty [6], Gordon's survey [5, Def. 2.14, Lemma 2.15, Prop. 7.7.1, Thm. 7.5]; Hodge groups of abelian varieties of low dimension: Moonen–Zarhin [14, Thm. 0.1 and §§1–3], Ribet [19].
- Weil classes: Weil, van Geemen [7, §5], [13, §7.1 (the discriminant), Remark 7.2], Schoen [11], [12], Koike [10], Markman [8], [9]. We use only [8].
- Kani–Rosen [15] for isogeny decompositions from involutions; Tate [16] and Waterhouse [17] for abelian varieties over finite fields; Richelot isogenies [20, Ch. 9].

*New here, as far as we know.* Theorem A in dimension five with the Hodge numbers of every piece and the correction above; the explicit correspondences of Theorem B in odd degree; the complete isogeny classification of the $36$ Jacobians with all endomorphism algebras (Theorem C), in particular the four surfaces with real multiplication by $\mathbb Q(\sqrt2)$, the surface $B_{49}\sim\varepsilon_9^2$ found through a Richelot isogeny, and the Weil-type fourfolds $J_2,J_4$; the exact count of Theorem D, and the observation that Weil classes of $J_d$ produce non-Lefschetz Hodge classes in the *odd* part $H^5\otimes H^5$ (through $\mathrm{End}H^3(J_d)$); Theorem E.

*Relation to our earlier work.* [1] proved HC for the fourfold $X_F\subset\mathbb P^9$ ($\mu_{10}$), and [2] for all its powers. The present $X$ is a different variety: it is five-dimensional, its interesting cohomology is odd, and HC for $X$ alone is empty. All curves and Jacobians here are new relative to [1], [2] (those involved $\mu_{10}$). We use from [1], [2] only general arguments, which we restate where needed.

### 1.4 Plan

Section 2 proves Theorem A. Section 3 constructs the correspondences and proves Theorem B. Section 4 proves Theorem C. Section 5 computes the Hodge groups and proves Theorem D. Section 6 proves Theorem E. Section 7 lists explicit cycles. Section 8 states limitations. Section 9 describes the supplement.

---

## 2. The fivefold $X$ (Theorem A)

### 2.1 Osculating form, smoothness, Calabi–Yau

Identify $\mathbb P^5$ with binary quintics $f$, and let $\ell_j(f)=f(\zeta^j)$, $j\in\mathbb Z/12$. Put $L=\{(\ell_j(f))_j\}\subset\mathbb P^{11}$, a $5$-plane, and $X=X_L=\{x:(x_j^2)\in L\}$. A Gale dual of the $6\times12$ matrix $(\zeta^{jk})_{k\le5}$ is $A_{aj}=w_j\zeta^{ja}$, $0\le a\le5$, with $w_j=\prod_{k\ne j}(\zeta^j-\zeta^k)^{-1}=\zeta^j/12$, by the Lagrange identity $\sum_jw_j\zeta^{jm}=0$ for $0\le m\le10$ **[C: V2]**. So $X_L=\{\sum_j\zeta^{j(a+1)}x_j^2=0,\ 0\le a\le5\}$, which is the displayed $X$.

**Lemma 2.1 [T].** $X$ is smooth of dimension $5$, simply connected, with $K_X\cong\mathcal O_X$ and $h^{k,0}(X)=0$ for $0<k<5$.

*Proof.* The proof of [1, Lemma 2.1] works in every dimension: $X_L$ is smooth iff every $6$ of the forms $\ell_j$ are linearly independent, which holds since a nonzero quintic has at most five roots and the $\zeta^j$ are distinct **[C: V2]**. Then $X$ is a smooth complete intersection of six quadrics in $\mathbb P^{11}$, so $K_X=\mathcal O_X(-12+12)$, and Lefschetz gives $\pi_1=0$ and $H^{k}(X,\mathcal O)=0$ for $0<k<5$. $\square$

### 2.2 The character decomposition

The group $G=\mu_2^{12}/\mu_2$ of sign changes acts on $X$ with quotient $X/G=L\cong\mathbb P^5$, and the characters $\chi_S$ ($|S|$ even) give rational idempotents $e_S$ commuting with the Hodge structure.

**Proposition 2.2 [T].** $H^*(X,\mathbb Q)_\varnothing=H^*(\mathbb P^5,\mathbb Q)$, and for $S\ne\varnothing$ the piece $H^*(X)_S$ is concentrated in degree $5$, of dimension $\binom{|S|-2}{5}$.

*Proof.* Word for word as [1, Prop. 2.2] with $4$ replaced by $5$: $H^*(X)_S\cong H^*(U_S,\mathcal L_S)$, where $U_S$ is the complement of $|S|-1$ general affine hyperplanes in $\mathbb C^5$ and $\mathcal L_S$ has monodromy $-1$ around each of them. This cohomology is concentrated in degree $5$ (Artin vanishing and duality) and has dimension $|\chi(U_S)|=\big|\sum_{k\le5}(-1)^k\binom{|S|-1}k\big|=\binom{|S|-2}5$. $\square$

So $H^5(X)_S=0$ for $|S|\le6$, and the pieces with $|S|=8,10,12$ have dimensions $6,56,252$. Summing, $b_5=495\cdot6+66\cdot56+252=6918$ **[C: V3]**. The even cohomology is $\bigoplus_{k=0}^5\mathbb Qh^k$, so $\chi_{\rm top}(X)=6-6918=-6912$. This agrees with $64\cdot[h^5]\,(1+h)^{12}(1+2h)^{-6}$ **[C: V3]**.

*The double covers.* As in [1, §2.2], $H^5(X)_S=q_S^*H^5(Y_S)^-$, where $Y_S=X/\ker\chi_S$ is the double cover of $\mathbb P^5$ branched along $\bigcup_{j\in S}H_j$ and $^-$ is the anti-invariant part.

### 2.3 Hodge numbers

By Proposition 3.1 below, $H^5(X)_S\cong\wedge^5H^1(C_S)$ as Hodge structures, so $h^{5-q,q}(H^5(X)_S)=\binom g{5-q}\binom gq$ with $g=|S|/2-1$. This gives $(0,0,3,3,0,0)$ for $g=3$, $(0,4,24,24,4,0)$ for $g=4$, and $(1,25,100,100,25,1)$ for $g=5$. In total
$$h^{5,0}=1,\qquad h^{4,1}=66\cdot4+25=289,\qquad h^{3,2}=495\cdot3+66\cdot24+100=3169 .$$
Three independent checks **[C: V3]**: (i) $h^{4,1}=289=6(78-6)-143$, the dimension of the space of nets of six quadrics in $\mathbb P^{11}$ modulo $PGL_{12}$, as it must be for the number of moduli; (ii) the Hirzebruch genus $\chi_y(X)=\int_XQ_y(h)^{12}Q_y(2h)^{-6}(1+y)^{-1}$, $Q_y(x)=x(1+ye^{-x})/(1-e^{-x})$, equals $288y-3168y^2+3168y^3-288y^4$, which is $\sum_{p,q}(-1)^qh^{p,q}y^p$ for these Hodge numbers; (iii) $\binom{|S|-2}5=\binom{2g}5$.

This proves Theorem A, given Proposition 3.1. $\square$

---

## 3. Hyperelliptic correspondences in dimension five (Theorem B)

### 3.1 The quotient description

For $S$ with $|S|=2g+2\in\{8,10,12\}$ let $C=C_S$, with hyperelliptic involution $\iota$.

**Proposition 3.1 [T].** Let $\phi_S:C^5\to Y_S$, $(P_1,\dots,P_5)\mapsto\big(f=\prod_{k=1}^5(t-x(P_k)),\ w=\prod_{k=1}^5y(P_k)\big)$. Then $\phi_S$ identifies $Y_S$ with $C^5/H$, where $H=\{(\epsilon_k)\in\langle\iota\rangle^5:\prod\epsilon_k=1\}\rtimes\mathfrak S_5$ has order $1920$, and $\phi_S^*$ maps $H^5(Y_S,\mathbb Q)^-$ isomorphically, as a Hodge structure, onto $\wedge^5H^1(C)\subset H^1(C)^{\otimes5}\subset H^5(C^5)$. Let $s:C^5\to J=J(C)$ be the sum map and
$$P=\tfrac1{120}\textstyle\sum_{\sigma\in\mathfrak S_5}\sigma_*\circ(\pi_1\times\pi_1\times\pi_1\times\pi_1\times\pi_1),$$
with $\pi_1=[\Delta_C]-[\mathrm{pt}\times C]-[C\times\mathrm{pt}]$. Then $P$ is an algebraic projector onto $\wedge^5H^1(C)$, and $P\circ s^*:H^5(J)\to\wedge^5H^1(C)$ is an isomorphism of Hodge structures.

*Proof.* Exactly as [1, Prop. 3.1], now with five factors. We have $\prod_{j\in S}f(\zeta^j)=\prod_k\prod_{j\in S}(\zeta^j-x(P_k))=\prod_ky(P_k)^2$ because $|S|$ is even, so $\phi_S$ lands in $Y_S=\{w^2=\prod_{j\in S}\ell_j(f)\}$. A general fibre of $C^5\to\mathrm{Sym}^5\mathbb P^1=\mathbb P^5$ is a torsor under $\langle\iota\rangle^5\rtimes\mathfrak S_5$, and fixing $w$ fixes $\prod\epsilon_k$. So $\phi_S$ is finite of degree $|H|=2^4\cdot120=1920$, and $C^5/H\to Y_S$ is finite and birational onto a normal variety, hence an isomorphism. A class in $H^*(C^5)^H$ is anti-invariant under the covering involution, which is induced by $\iota$ on one factor, iff every $\iota_k$ acts by $-1$. This forces the Künneth type $H^1\otimes H^1\otimes H^1\otimes H^1\otimes H^1$.

*Koszul signs.* Since all five tensor factors have degree $1$, the geometric action of $\sigma\in\mathfrak S_5$ on $H^1(C)^{\otimes5}\subset H^5(C^5)$ is $\sigma_*(a_1\otimes\dots\otimes a_5)=\mathrm{sgn}(\sigma)\,a_{\sigma^{-1}(1)}\otimes\dots\otimes a_{\sigma^{-1}(5)}$. So the $\mathfrak S_5$-invariants are the *alternating* tensors, $\wedge^5H^1(C)$, as in the even case [1]. For $a_1,\dots,a_5\in H^1(J)=H^1(C)$, $s^*(a_1\cup\dots\cup a_5)=\prod_j(\sum_k\mathrm{pr}_k^*a_j)$, and its $(1,1,1,1,1)$-component is $\sum_\sigma\mathrm{pr}_{\sigma(1)}^*a_1\cup\dots\cup\mathrm{pr}_{\sigma(5)}^*a_5$. Reordered, this is $\sum_\sigma\mathrm{sgn}(\sigma)\,(\cdots)$, that is, $120$ times the alternation of $a_1\otimes\dots\otimes a_5$. So $P\circ s^*$ restricted to $H^5(J)=\wedge^5H^1(J)$ is $120$ times the identification $\wedge^5H^1(J)=\wedge^5H^1(C)$. Here $P$ and $s^*$ are induced by algebraic cycles, $P$ by the Künneth projectors of the curve. $\square$

Push-forward and pull-back through the quotient varieties $Y_S=C^5/H=X/\ker\chi_S$ are taken with $\mathbb Q$-coefficients [18, Ex. 1.7.6]; compare [2, Lemma 2.1]. Put
$$\Psi_S=q_S^*\circ|H|^{-1}\phi_{S*}\circ P\circ s^*:\ H^5(J_S)\xrightarrow{\ \sim\ }H^5(X)_S .$$
It is an isomorphism of Hodge structures of weight $5$ (no Tate twist), induced by an algebraic correspondence. Proposition 3.1 is the five-dimensional case of [3, Cor. 2.5.3, Thm. 2.6.2].

**Lemma 3.2 (inverse) [T]+[K].** $\Psi_S^{-1}$ is induced by an algebraic correspondence.

*Proof.* On $H^5(X)_S$ the map $|\ker\chi_S|^{-1}\phi_S^*q_{S*}$ inverts $q_S^*\circ|H|^{-1}\phi_{S*}$ on $\wedge^5H^1$, and it is algebraic. It remains to invert $P\circ s^*$ algebraically. Let $a:C\to J$ be an Abel–Jacobi map. By the projection formula and Poincaré's formula $a_*[C]=\theta^{g-1}/(g-1)!$, the map $\beta=(g-1)!\,L^{-(g-1)}\circ a_*:H^1(C)\to H^{2g-1}(J)\to H^1(J)$ is the inverse of $a^*$. Here $L$ is the cup product with $\theta$, and $L^{-(g-1)}$ is induced by an algebraic cycle by Lieberman's theorem (the Lefschetz standard conjecture holds for abelian varieties [21]). Let $\delta:J\to J^5$ be the diagonal and $\mathcal T=\delta^*\circ(\beta\times\dots\times\beta)$, an algebraic correspondence from $C^5$ to $J$. It sends $b_1\otimes\dots\otimes b_5$ to $\beta(b_1)\cup\dots\cup\beta(b_5)$ (Lemma 3.3). By graded commutativity, $\mathcal T$ takes the alternation of $b_1\otimes\dots\otimes b_5$ to $\beta(b_1)\cup\dots\cup\beta(b_5)$. Hence $\mathcal T\circ P\circ s^*=120\cdot\mathrm{id}$ on $H^5(J)$ by the computation in Proposition 3.1, and $\tfrac1{120}\mathcal T$ restricted to $\wedge^5H^1(C)$ is the inverse. $\square$

### 3.2 Products, and the proof of Theorem B

**Lemma 3.3 (signs in odd degree) [T].** For correspondences $\Gamma_1,\Gamma_2$ of even codimension, and classes $a_1,a_2$ of any degrees, $(\Gamma_1\times\Gamma_2)_*(a_1\times a_2)=\Gamma_{1*}a_1\times\Gamma_{2*}a_2$.

*Proof.* $(\Gamma_1\times\Gamma_2)_*(a_1\times a_2)=\mathrm{pr}_*\big((a_1\times a_2)\cup([\Gamma_1]\times[\Gamma_2])\big)$. Moving $[\Gamma_1]$ past $a_2$ costs $(-1)^{\deg a_2\cdot\deg[\Gamma_1]}=+1$, since $\deg[\Gamma_1]$ is even. The push-forwards shift degree by even amounts. So no Koszul sign appears. (Even if one did, a sign would not affect algebraicity.) $\square$

All the correspondences used ($\Psi_S$, their inverses, Künneth projectors, $e_S$) are cycles of even codimension on products, so Lemma 3.3 applies to $\Psi_S\otimes\Psi_T$.

*Proof of Theorem B.* The Künneth projectors of $X$ are algebraic: $\pi_{2k}=\deg(X)^{-1}h^{5-k}\times h^k$ for $0\le k\le5$, and $\pi_5=\Delta_X-\sum_k\pi_{2k}$. So are the $e_S$. Let $\xi$ be a Hodge class on $X\times X$. Its components in $H^{2a}\otimes H^{2b}$ are multiples of $h^a\times h^b$. Its $(5,5)$-component $(\pi_5\times\pi_5)_*\xi$ is Hodge, and it splits by $e_S\times e_T$ into Hodge classes $\beta_{ST}\in H^5(X)_S\otimes H^5(X)_T$. Then $\gamma=(\Psi_S^{-1}\otimes\Psi_T^{-1})\beta_{ST}$ is a Hodge class on $J_S\times J_T$, and $\beta_{ST}=(\Psi_S\otimes\Psi_T)\gamma$. Both maps are induced by algebraic correspondences (Lemmas 3.2, 3.3). So $\beta_{ST}$ is algebraic iff $\gamma$ is. $\square$

*Remark (motive).* The proof of [2, Prop. 2.4] applies verbatim and shows that $X$ is the quotient of $D^5$ by a finite group, where $D$ is the $(\mathbb Z/2)^{11}$-cover of $\mathbb P^1$ branched over $\mu_{12}$. So the Chow motive of $X$ is a direct summand of that of a power of a curve, of abelian type and Kimura finite-dimensional. We do not use this below.

---

## 4. The Jacobians (Theorem C)

### 4.1 Tools

Throughout, $\mathrm{End}$ and $\mathrm{Hom}$ are over $\overline{\mathbb Q}$. We reduce modulo primes $\mathfrak p$ of $\mathbb Q(\zeta_{12})$ (or $\mathbb Q(\zeta_{24})$) of residue degree one, fixed by sending $\zeta$ to $g^{(p-1)/12}$ (respectively $\zeta_{24}$ to $g^{(p-1)/24}$), with $g$ the least primitive root mod $p$. All reductions used have good reduction: the branch points stay distinct, which is checked. The Weil polynomials come from exact point counts over $\mathbb F_{p^k}$, $k\le g$, with Newton's identities.

**Lemma 4.1 [K]+[T].** Let $A,B$ be abelian varieties over $\mathbb F_q$ with Weil polynomials $P_A,P_B$.
(a) [16] $\mathrm{rank}\,\mathrm{Hom}_{\overline{\mathbb F}_q}(A,B)$ is the number of pairs of roots $(\alpha,\beta)$ of $(P_A,P_B)$, with multiplicity, such that $\beta/\alpha$ is a root of unity. If $\beta/\alpha$ is a root of unity of order $n$, then $\varphi(n)\le\deg P_A\cdot\deg P_B$, because $\beta/\alpha\in\mathbb Q(\alpha,\beta)$. So $n\le2(\deg P_A\deg P_B)^2$, and only finitely many cyclotomic polynomials need to be tested. The ratios are the roots of $R_{AB}(t)=\prod(t-\beta/\alpha)$, whose power sums $s_k(P_B)s_k(P_A)/q^k$ are rational.
(b) [16], [17] Suppose $A$ is ordinary, $P_A$ is irreducible, and $1$ is the only root of unity among the ratios of roots of $P_A$ (with multiplicity $\deg P_A$). Then all conjugates of $\pi^m$ are distinct for every $m$, so $P_{A,m}$ is irreducible, and $A$ is absolutely simple with $\mathrm{End}^0(A_{\overline{\mathbb F}_q})=\mathbb Q(\pi)$, a CM field of degree $2\dim A$. We call such a reduction *absolutely simple ordinary*.
(c) [16] If $\mathcal A$ is an abelian variety over a number field with good reduction $A$ at $\mathfrak p$, then $\mathrm{End}(\mathcal A_{\overline{\mathbb Q}})\hookrightarrow\mathrm{End}(A_{\overline{\mathbb F}_p})$, and similarly for $\mathrm{Hom}$.
(d) [22, §19] If a number field $F$ acts on an abelian variety $B$ (inside $\mathrm{End}^0$), then $[F:\mathbb Q]$ divides $2\dim B$. In particular, if $F\subset\mathrm{End}^0(\mathcal A)$ and $A_{\overline{\mathbb F}_p}\sim\prod A_j^{e_j}$ with pairwise non-isogenous simple $A_j$, then $[F:\mathbb Q]$ divides $2e_j\dim A_j$ for every $j$.

We call (a) the *ratio test*. The isotypic decomposition over $\overline{\mathbb F}_p$ is read off from the factorization of the characteristic polynomial of $\mathrm{Frob}^M$, where $M$ is the lcm of the orders found in (a).

### 4.2 Involutions and quotient curves

For $|S|=8$ we search all Möbius maps permuting the branch set $\mu_{12}^S=\{\zeta^j:j\in S\}$ (candidates are filtered modulo $73$ and verified exactly in $\mathbb Q(\zeta_{12})$) **[C: V5]**.

**Lemma 4.2 (elliptic quotients) [T].** Let $m(x)=(\alpha x+\beta)/(\gamma x-\alpha)$, $\gamma\ne0$, be an involution of $\mathbb P^1$ permuting the eight branch points of $C:y^2=f(x)$ and fixing none of them. Pair the roots as $\{b_k,m(b_k)\}$ and put $s_k=b_k+m(b_k)$, $D=-(\alpha^2+\beta\gamma)$. With $s=x+m(x)$ and $Y=\gamma^2y/(\gamma x-\alpha)^2$ one has
$$Y^2=\prod_{k=1}^4(s-s_k),$$
the quotient of $C$ by one lift of $m$, an elliptic curve $E_m$. The pull-back of $ds/Y$ is $\big((\gamma x-\alpha)^2+D\big)\gamma^{-2}\,dx/y$. The quotient by the other lift is the genus-$2$ curve $W^2=h(s)\prod(s-s_k)$, $h(s)=s^2-(4\alpha/\gamma)s-4\beta/\gamma$, whose roots are the images $2x_0$ of the fixed points $x_0$ of $m$. By Kani–Rosen [15], $J(C)\sim E_m\times J(W)$. For $m(x)=-x$ one takes $s=x^2$, $Y=y$, form $2x\,dx/y$, and $h(s)=s$.

*Proof.* From $s-s_k=\gamma(x-b_k)(x-m(b_k))/(\gamma x-\alpha)$ we get $\prod(s-s_k)=\gamma^4f(x)/(\gamma x-\alpha)^4$. A lift $(x,y)\mapsto(m(x),\lambda y/(\gamma x-\alpha)^4)$ multiplies $Y$ by $\lambda/D^2=\pm1$, so one lift fixes $Y$. The form follows from $m'(x)=D/(\gamma x-\alpha)^2$. The lifts are involutions because $m$ has no fixed branch point, and Kani–Rosen applies to $\{1,\tilde m,\iota,\tilde m\iota\}$. $\square$

For the genus-$4$ curves $C_{(0,d)}$, $d$ odd, the involution $x\mapsto\zeta^d/x$ has fixed points $\pm\zeta_{24}^d$, and the same computation gives $J(C_{(0,d)})\sim P_d^+\times P_d^-$ with $P_d^\pm:Y^2=(s\mp2\zeta_{24}^d)\prod_{k=1}^5(s-s_k)$. The two curves are conjugate under $\zeta_{24}\mapsto-\zeta_{24}$, which fixes $\mathbb Q(\zeta_{12})$. All decompositions are cross-checked by $P_J^{(2)}=\prod P_{\rm factor}^{(2)}$ (characteristic polynomials of $\mathrm{Frob}^2$, insensitive to quadratic twists) at $p=37,73$ **[C: V6]**.

When the involution fixes two branch points, its lifts have order $4$ and square to $\iota$ (as in [1, §6.2]). This gives $\mathbb Z[i]\subset\mathrm{End}(J)$. We compute its signature on $H^{1,0}$ exactly: for a lift with matrix $M=M_0/\lambda$ on the basis $x^k\,dx/y$, $(a-b)^2=-(\mathrm{tr}M_0)^2/\lambda^2$ **[C: V12, V13]**.

### 4.3 The classification

Table 1 lists the $36$ classes. $T$ is the complement of $S$ in $\mathbb Z/12$, in normal form; $n$ is the number of pieces $H^5(X)_S$ of that class. We write $\varepsilon_\bullet$ for non-CM elliptic curves (Table 1b) and $P_\bullet$ for simple surfaces.

**Table 1a. Isogeny decompositions** **[T]+[C: V1, V4–V14].**

| $T$ | $n$ | $J(C_S)$ up to isogeny | endomorphisms |
|---|---|---|---|
| $\varnothing$ | 1 | $E_i^3\times E_\omega^2$ | CM |
| $(0,1),(0,3),(0,5)$ | 12 each | $P_d^+\times P_d^-$ | $\mathrm{End}(P_d^\pm)=\mathbb Z$, $P_d^+\not\sim P_d^-$ |
| $(0,6)$ | 6 | $B_6^2$, $B_6:y^2=u^5+u^4+u^3+u^2+u+1$ | $\mathrm{End}(B_6)=\mathbb Z$ |
| $(0,2),(0,4)$ | 12 each | $J_2$, $J_4$ simple | $\mathbb Q(i)$, signature $(2,2)$ |
| 14 types $A$ | 24 each | simple | $\mathbb Z$ |
| $(0,1,3,4),(0,1,5,6),(0,2,4,6),(0,2,5,9)$ | 12 each | simple | $\mathbb Q(i)$, signature $(2,1)$ |
| $(0,1,2,3)$ | 12 | $\varepsilon_1\times P_{0123}$ | $P_{0123}$: RM by $\mathbb Q(\sqrt2)$ |
| $(0,1,2,7)$ | 12 | $\varepsilon_2\times P_{0127}$ | $\mathbb Z$ |
| $(0,1,4,5)$ | 12 | $\varepsilon_6\times P_{0145}$ | RM by $\mathbb Q(\sqrt2)$ |
| $(0,1,5,8)$ | 12 | $\varepsilon_6\times P_{0158}$ | RM by $\mathbb Q(\sqrt2)$ |
| $(0,2,4,8)$ | 12 | $\varepsilon_6\times P_{0248}$ | $\mathbb Z$ |
| $(0,2,5,7)$ | 12 | $\varepsilon_8\times P_{0257}$ | RM by $\mathbb Q(\sqrt2)$ |
| $(0,1,3,10)$ | 12 | $\varepsilon_\alpha\times\varepsilon_\beta\times\varepsilon_5$ | |
| $(0,1,6,7)$ | 6 | $\varepsilon_\alpha\times\varepsilon_\beta\times\varepsilon_7$ | |
| $(0,3,6,9)$ | 3 | $\varepsilon_5\times\varepsilon_7^2$ | |
| $(0,1,4,9)$ | 12 | $E_\omega\times\varepsilon_9^2$ | |
| $(0,2,6,8)$ | 6 | $E_i\times\varepsilon_9^2$ | |

The fourteen types $A$ are $(0,1,2,4)$, $(0,1,2,5)$, $(0,1,2,6)$, $(0,1,3,5)$, $(0,1,3,6)$, $(0,1,3,7)$, $(0,1,3,8)$, $(0,1,3,9)$, $(0,1,4,6)$, $(0,1,4,7)$, $(0,1,4,8)$, $(0,1,5,7)$, $(0,2,4,7)$ and $(0,2,5,8)$. They are exactly the classes whose branch set has no Möbius symmetry, and they have $24$ pieces each.

**Table 1b. The non-CM elliptic factors** (exact $j$-invariants **[C: V5]**).

| curve | $j$ | occurs in |
|---|---|---|
| $\varepsilon_1$ | $(162688-61952\sqrt3)/9$ | $(0,1,2,3)$ |
| $\varepsilon_8$ | $(162688+61952\sqrt3)/9$ | $(0,2,5,7)$ |
| $\varepsilon_2$ | $16000/3$ | $(0,1,2,7)$ |
| $\varepsilon_6$ | $3456$ | $(0,1,4,5),(0,1,5,8),(0,2,4,8)$ (equal $j$) |
| $\varepsilon_\alpha$ | $(22336+9856\sqrt3)/3\ \sim\ (1989808-1122088\sqrt3)/9$ | $(0,1,3,10),(0,1,6,7)$ |
| $\varepsilon_\beta$ | $(22336-9856\sqrt3)/3\ \sim\ (1989808+1122088\sqrt3)/9$ | $(0,1,3,10),(0,1,6,7)$ |
| $\varepsilon_5$ | $35152/9$ | $(0,1,3,10),(0,3,6,9)$ (equal $j$) |
| $\varepsilon_7$ | $21952/9\ \sim\ 140608/3$ | $(0,1,6,7),(0,3,6,9)$ |
| $\varepsilon_9$ | $288-3552\sqrt{-3}\ \sim\ 288+3552\sqrt{-3}$ | $(0,1,4,9),(0,2,6,8)$, twice each |

Here "$\sim$" means that the two $j$-values satisfy the modular equation $\Phi_2(j,j')=0$, so the curves are $2$-isogenous.

### 4.4 Proofs

**(a) The genus-$5$ curve $y^2=x^{12}-1$ [T]+[C: V4].** $\sigma(x,y)=(\zeta x,y)$ acts on $x^m\,dx/y$ ($0\le m\le4$) by $\zeta^{m+1}$. So $H^1\otimes\mathbb C$ is the sum of the ten character lines $c\in\mathbb Z/12\setminus\{0,6\}$, with $H^{1,0}$ spanned by $c=1,\dots,5$. The idempotents of $\mathbb Q[\sigma]$ split $J$ up to isogeny into pieces with CM by $\mathbb Q(\zeta_{12})$ (characters $\{1,5,7,11\}$, holomorphic $\{1,5\}$), $\mathbb Q(\zeta_6)$ ($\{2,10\}$), $\mathbb Q(i)$ ($\{3,9\}$) and $\mathbb Q(\zeta_3)$ ($\{4,8\}$). On the first piece $A_{12}$, $i=\sigma^3$ acts on the tangent space by the scalar $\zeta^3=\zeta^{15}=i$. So $H_1(A_{12},\mathbb Q)$ is a $2$-dimensional $\mathbb Q(i)$-vector space on which $i$ acts on $\mathrm{Lie}=\mathbb C^2$ by the scalar $i$, and $A_{12}\sim E_i^2$. Hence $J\sim E_i^3\times E_\omega^2$.

**(b) Quotients and $j$-invariants [T]+[C: V5, V6].** The free involutions of the branch sets are found and verified exactly. There are none for types $A$ and $U$; for $U$ there is exactly one involution, and it fixes two branch points. There is one for the six types S and for $(0,1,4,9)$, $(0,2,6,8)$, three for $(0,1,3,10)$, $(0,1,6,7)$, and five for $(0,3,6,9)$ **[C: V5]**. For $(0,1,3,10)$ two of the three are not dihedral, for instance $x\mapsto((\zeta^2-\zeta^3-1)x-\zeta)/(x-\zeta^2+\zeta^3+1)$.

The $j$-invariants of Table 1b are computed exactly in $\mathbb Q(\zeta_{12})$ from Lemma 4.2, including the six equalities and four relations $\Phi_2=0$ **[C: V5]**. For the three Klein classes, three elliptic quotients have pulled-back forms spanning $H^{1,0}(C)$ (a nonzero $3\times3$ determinant **[C: V6]**). So $J\to E_1\times E_2\times E_3$ has injective cotangent map and is an isogeny. For $(0,6)$, $f(x)=\Phi(x^2)$ with $\Phi(u)=(u^6-1)/(u-1)$ palindromic. The maps $(x,y)\mapsto(x^2,y)$ and $(x,y)\mapsto(x^{-2},y/x^5)$ both go to $B_6:y^2=\Phi(u)$, and they pull back $du/y,\,u\,du/y$ to $2x,2x^3$ and $-2x^2,-2$ (times $dx/y$). So $J\sim B_6^2$ **[C: V6]**. The curves of $(0,2,6,8)$ and $(0,1,4,9)$ have the CM quotients $j=1728$ and $j=54000$ **[C: V4]**.

**(c) $\varepsilon_9$ [T]+[C: V14].** For $(0,2,6,8)$, the genus-$2$ quotient (branch points $0,\infty,\zeta^2,\zeta^6,\zeta^8,\zeta^{10}$) has two free involutions. For each, the three pairs give linearly dependent quadratics $G_1,G_2,G_3$, and the two elliptic quotients have the same $j$, namely $288\mp3552\sqrt{-3}$. To see this we take $s=G_1/G_2$ and $G_3=aG_1+bG_2$; the quotients are branched at $0,\infty,-b/a,\sigma_i$, with $\sigma_i$ the roots of $\mathrm{disc}_x(G_1-sG_2)$, and the computation is done in $\mathbb Q(\zeta_{24})[\sigma]/(\text{quadratic})$. So this quotient is $\sim\varepsilon_9^2$.

For $(0,1,4,9)$, the genus-$2$ quotient $B_{49}$ has no involution. Its Richelot dual for the splitting $\{s_1,s_3\},\{s_2,s_4\},\{\pm2\zeta_{24}\}$ ($\Delta=\det(G_1,G_2,G_3)\ne0$) has all six branch points in $\mathbb Q(\zeta_{24})$. It admits an involution whose two elliptic quotients both have $j=288+3552\sqrt{-3}$. Since Richelot duals are $(2,2)$-isogenous [20, Ch. 9], $B_{49}\sim\varepsilon_9^2$. Frobenius had predicted this: $\mathrm{rank}\,\mathrm{Hom}(J_{(0,1,4,9)},J_{(0,2,6,8)})\ge8$ over $\overline{\mathbb F}_p$ at every tested prime.

**(d) Real multiplication by $\mathbb Q(\sqrt2)$ [T]+[C: V9].** For $P_{0123},P_{0145},P_{0158},P_{0257}$, one of the fifteen Richelot duals is isomorphic to the curve itself. The isomorphism is a Möbius map, found and verified exactly in $\mathbb Q(\zeta_{24})$; the square roots needed are found in all embeddings and checked by squaring. This gives an endomorphism $\phi$ of degree $4$. It is not an integer, because $[n]$ has degree $n^4$. Upper bound: at every absolutely simple ordinary prime the real quadratic subfield of $\mathbb Q(\pi)$ is $\mathbb Q(\sqrt2)$, and at two such primes the norms of $\delta=(\pi-q/\pi)^2\in\mathbb Q(\sqrt2)$ lie in different square classes. So the CM fields $\mathbb Q(\pi)=\mathbb Q(\sqrt2)(\sqrt\delta)$ are not isomorphic. Since $\mathrm{End}^0$ is a subfield of every such $\mathbb Q(\pi)$ (Lemma 4.1(b,c)), it is neither $\mathbb Q$ (by $\phi$) nor a quartic CM field. An imaginary quadratic field is impossible for a simple surface (Lemma 5.2). So $\mathrm{End}^0=\mathbb Q(\sqrt2)$.

**(e) Surfaces with $\mathrm{End}=\mathbb Z$ [T]+[C: V8].** For $P_{0127},P_{0248},B_6,P_d^\pm$ ($d=1,3,5$) there are two absolutely simple ordinary primes whose real quadratic subfields differ (for example $\mathbb Q(\sqrt5)$ and $\mathbb Q(\sqrt{17})$ for $P_{0127}$ at $61$, $73$). So $\mathrm{End}^0$, a common subfield, is neither real quadratic nor quartic CM; with Lemma 5.2 it is $\mathbb Q$.

**(f) Threefolds of type A [T]+[C: V11].** At a prime $p_1$ the reduction is absolutely simple and ordinary, so $\mathrm{End}^0=F$ is a field contained in the sextic CM field $\mathbb Q(\pi_{p_1})$. At a prime $p_2$ the reduction has an ordinary elliptic isotypic factor $E$ of multiplicity one, so $[F:\mathbb Q]\mid2$ (Lemma 4.1(d)). A real quadratic $F$ cannot embed in $\mathrm{End}^0(E)=K$, which is imaginary quadratic. If $F$ were imaginary quadratic, then $F\cong K$ and $K\subset\mathbb Q(\pi_{p_1})$; but $P_{p_1}$ is irreducible over $K$. So $\mathrm{End}=\mathbb Z$. The triples $(p_1,p_2,K)$ are, for instance, $(37,13,\mathbb Q(i))$ for $(0,1,2,4)$ and $(13,193,\mathbb Q(\sqrt{-3}))$ for $(0,2,4,7)$; all fourteen are printed by V11.

**(g) Unitary threefolds [T]+[C: V12].** The order-$4$ lift gives $\mathbb Q(i)\subset\mathrm{End}^0$, with $(a-b)^2=1$, i.e. signature $(2,1)$. The reduction is absolutely simple and ordinary at two primes whose real cubic subfields differ (squarefree parts of the discriminants of the real cubic polynomials, e.g. $101$ and $37$ at $p=37,61$ for $(0,1,3,4)$). So $\mathrm{End}^0$, a field containing $\mathbb Q(i)$ of degree $2$ or $6$, is not a sextic CM field. Hence it is $\mathbb Q(i)$.

**(h) The Weil-type fourfolds [T]+[C: V13].** For $d=2,4$ the map $x\mapsto\zeta^d/x$ fixes two branch points. Its lift $\sigma$ satisfies $\sigma^2=\iota$, and $(a-b)^2=0$: the signature is $(2,2)$. At $p_1=37$ (resp. $73$) the reduction of $J_d$ is absolutely simple and ordinary. Over $\mathbb Q(i)$ its Weil polynomial factors into two quartics, and the resolvent cubic of the quartic has no root in $\mathbb Q(i)$. So $\mathbb Q(\pi)/\mathbb Q(i)$ has no intermediate field. At $p_2=61$ (resp. $97$) the reduction is not isotypic: $E\times A_3$, resp. $E_1^2\times E_2^2$ with $\mathbb Q(\pi_{E_1})=\mathbb Q(i)$, $\mathbb Q(\pi_{E_2})=\mathbb Q(\sqrt{-6})$. Then $\mathrm{End}^0=F\supseteq\mathbb Q(i)$ is a field of degree $2$, $4$ or $8$. Degree $8$ would force every geometric isotypic component to have dimension $4$, which $p_2$ excludes. Degree $4$ would give an intermediate field at $p_1$, which is excluded. So $\mathrm{End}^0(J_d)=\mathbb Q(i)$. The ratio test at $73$ gives $\mathrm{Hom}(J_2,J_4)=0$.

**(i) Non-isogeny [C: V7, V10].** The nine $\varepsilon$'s have no CM: each has two ordinary primes with different Frobenius fields. They are pairwise non-isogenous: for each pair there is a prime where both are ordinary with different Frobenius fields. This includes $\varepsilon_1\not\sim\varepsilon_7$, whose Frobenius fields agree at all primes $p\le109$ and first differ at $157$. The $13$ surfaces and the $18$ threefolds are pairwise non-isogenous by the ratio test ($78$ and $153$ pairs). Factors of different dimensions are not isogenous, simple factors are not isogenous to non-simple ones, and CM curves are not isogenous to non-CM ones.

This proves Theorem C. $\square$

---

## 5. Hodge groups and the count (Theorem D)

### 5.1 The simple factors

For an abelian variety $B$ let $\mathrm{Lef}(B)$ be the identity component of the centralizer of $\mathrm{End}^0(B)$ in $\mathrm{Sp}(H_1(B,\mathbb Q))$ [5, Def. 2.14]. Then $\mathrm{Hg}(B)\subseteq\mathrm{Lef}(B)$, Hodge classes on powers of $B$ are the $\mathrm{Hg}$-invariants [4], and $\mathrm{Lef}$-invariants are the classes generated by divisors when $B$ has no factor of type III [5, Prop. 7.7.1], [6]. None of our factors is of type III.

**Lemma 5.1 [T]/[K].** $\mathrm{Hg}=\mathrm{Lef}$ for: non-CM elliptic curves ($\mathrm{SL}_2$); CM elliptic curves ($U_K(1)$); surfaces with $\mathrm{End}=\mathbb Z$ ($\mathrm{Sp}_4$); surfaces with RM by $\mathbb Q(\sqrt2)$ ($\mathrm{Res}_{\mathbb Q(\sqrt2)/\mathbb Q}\mathrm{SL}_2$); threefolds with $\mathrm{End}=\mathbb Z$ ($\mathrm{Sp}_6$); threefolds with $\mathrm{End}^0=\mathbb Q(i)$ of signature $(2,1)$ ($U(2,1)$). For the Weil-type fourfolds, $\mathrm{Hg}(J_d)=SU(V_d,h_d)\subsetneq U(V_d,h_d)=\mathrm{Lef}(J_d)$.

*Proof.* For $\mathrm{Sp}_4$ and $U(2,1)$ this is [2, Lemma 4.1]. For $\mathrm{Sp}_6$: $\mathrm{Hg}$ is semisimple and irreducible on $\mathbb C^6$, and its Hodge cocharacter has weights $\pm1$, each with multiplicity $3$. The proper connected irreducible subgroups of $\mathrm{Sp}_6$ are $\mathrm{SL}_2$ acting by $\mathrm{Sym}^5$ (weights $5a,3a,a$, excluded) and $\mathrm{SL}_2\times\mathrm{SO}_3$ acting on $2\otimes3$. For the latter the weights force the cocharacter into the $\mathrm{SL}_2$ factor, so $\mathrm{Hg}\subseteq\mathrm{SL}_2\times1$, which is not irreducible. Hence $\mathrm{Hg}=\mathrm{Sp}_6$; compare [19], [14]. For RM: $V_{\mathbb C}=V_1\oplus V_2$ over the two embeddings of $\mathbb Q(\sqrt2)$. The image of $\mathrm{Hg}^{\rm der}$ in $\mathrm{SL}(V_1)\times\mathrm{SL}(V_2)$ surjects on both factors. If it were the graph of an isomorphism, then $\mathrm{Hom}_{\mathrm{Hg}}(V_1,V_2)\ne0$ and $\mathrm{End}^0\otimes\mathbb C\supsetneq\mathbb Q(\sqrt2)\otimes\mathbb C$, a contradiction. For the Weil type see Lemma 5.2. $\square$

**Lemma 5.2 [T] (cf. [14, Thm. 0.1]).** Let $B$ be a simple abelian variety of dimension $2n$ with $\mathrm{End}^0(B)=K$ imaginary quadratic of signature $(n,n)$.
(a) If $n=1$ this is impossible.
(b) If $n=2$, then $\mathrm{Hg}(B)=SU(V,h)$. In particular the Weil classes $\wedge^4_KH^1(B)$ are Hodge classes, with $\mathrm{Lef}$-characters $\det_K^{\pm1}$, and they are not Lefschetz classes.

*Proof.* Write $V_{\mathbb C}=V_\sigma\oplus V_{\bar\sigma}$, each of dimension $2n$ with Hodge numbers $(n,n)$. The determinant of the Hodge cocharacter on $V_\sigma$ has weight $n-n=0$, so $\mathrm{Hg}\subseteq SU(V,h)$, and its centre is finite. So $\mathrm{Hg}=\mathrm{Hg}^{\rm der}$ acts irreducibly on $V_\sigma$, and $V_{\bar\sigma}\cong V_\sigma^*$ via $h$. If $V_\sigma\cong V_\sigma^*$ as $\mathrm{Hg}$-modules, then $\mathrm{Hom}_{\mathrm{Hg}}(V_\sigma,V_{\bar\sigma})\neq0$. These are Hodge classes in $\mathrm{End}(V)\otimes\mathbb C$, so $\mathrm{End}^0(B)\otimes\mathbb C\ne K\otimes\mathbb C$, a contradiction. For $n=1$ every subgroup of $\mathrm{SL}(V_\sigma)=\mathrm{SL}_2$ has $V_\sigma\cong V_\sigma^*$; this proves (a). For $n=2$ the connected irreducible subgroups of $\mathrm{SL}_4$ other than $\mathrm{SL}_4$ are $\mathrm{Sp}_4$, $\mathrm{SO}_4$ and $\mathrm{Sym}^3\mathrm{SL}_2$, all self-dual. So $\mathrm{Hg}_{\mathbb C}=\mathrm{SL}(V_\sigma)$, i.e. $\mathrm{Hg}=SU(V,h)$. Then $\wedge^4V_\sigma$ and $\wedge^4V_{\bar\sigma}$ are $\mathrm{Hg}$-invariant, with $\mathrm{Lef}$-characters $\det^{\pm1}$. $\square$

### 5.2 The product

Let $A$ be the product of the $44$ simple factors.

**Proposition 5.3 [T].** $\mathrm{Hg}(A)^{\rm der}$ is the product of the derived groups of the factors. The torus part of $\mathrm{Hg}(A)$ is the subtorus of $\prod_{\text{CM, }U,\,W}Z(\mathrm{Lef})$ generated by the Galois orbit of the Hodge cocharacter. Its image in $U_{\mathbb Q(i)}(1)\times U_{\mathbb Q(\sqrt{-3})}(1)$ (the tori of $E_i$, $E_\omega$) is everything, and its image in the centres of the two Weil-type blocks is trivial.

*Proof.* The Goursat argument [2, Lemmas 4.2, 4.3] applies to every pair of non-isogenous non-CM factors with isomorphic $\mathbb Q$-simple Lie algebras. Each factor's $H^1$ is multiplicity-free as a module over its derived group ($V$ irreducible; $V_1\oplus V_2$ for RM; $V_\sigma\oplus V_{\bar\sigma}$ for $U$, $W$), and each irreducible constituent has nonzero $(1,0)$ and $(0,1)$ parts. So a relation would produce a nonzero element of $\mathrm{Hom}(B,B')\otimes\mathbb Q$, contradicting Theorem C. This also covers relations twisted by an outer automorphism: for $\mathrm{SL}_2$ and $\mathrm{Sp}_{2g}$ there is none; for the $\mathrm{SU}(2,1)$ and $\mathrm{SU}(2,2)$ blocks the outer automorphism exchanges $V_\sigma$ and $V_\sigma^*\cong V_{\bar\sigma}$, and for the RM blocks the Galois twist exchanges $V_1$ and $V_2$; in each case the twisted constituent is again a summand of $H^1(B')$, so the relation still gives a nonzero Hodge class in $\mathrm{Hom}(H^1(B),H^1(B'))$. For the torus, as in [2, §4.4]: the Hodge cocharacter has component $\pm1$ on $E_i$ and on the four unitary blocks, $0$ on $J_2,J_4$, and $\pm1$ on $E_\omega$. $\mathrm{Gal}(\mathbb Q(i,\sqrt{-3})/\mathbb Q)$ acts by independent signs on the $\mathbb Q(i)$-tori and on the $\mathbb Q(\sqrt{-3})$-torus. $\square$

The Galois orbit spans only a line in the five-dimensional $\mathbb Q(i)$-part $U(1)_{E_i}\times\prod_{k=1}^4U(1)_{U_k}$. So $\mathrm{Lef}(A)/\mathrm{Hg}(A)$ has characters mixing $E_i$ with the unitary threefolds. These are the analogues of the Weil classes of [2], and they live on products such as $U_k\times E_i$. They **do not occur** in $H^5\otimes H^5$. A character involving the centre of $U_k$ needs an $SU(2,1)$-invariant vector of nonzero central weight, hence $\wedge^3$ of three copies of $H^1(U_k)$, while $U_k$ occurs in only one class of pieces, through one $H^1$. In $\mathrm{Hom}(H^5_S,H^5_T)$ one gets at most $H^1(U_k)^\vee\otimes H^1(U_k)$, of central weight $0$. So the only non-Lefschetz Hodge classes in $H^5\otimes H^5$ come from $W=J_2,J_4$ (Lemma 5.2(b)).

### 5.3 The count

Each piece $H^5(X)_S\cong\wedge^5H^1(J_S)$ is a representation of $\mathrm{Hg}(A)$, determined by the factors of $J_S$. Pieces interact only within *components*: maximal sets of classes linked by common factors. For each component, `hodge_count.py` computes $\dim\mathrm{End}_G(\bigoplus_S H^5(X)_S)$ for $G=\mathrm{Hg}$ and $G=\mathrm{Lef}$ by Weyl integration: the multiplicity of the trivial representation in a representation with character $\chi$ is the constant term of $\chi\prod_{\alpha>0}(1-e^{-\alpha})$. For the Weil-type blocks the invariants under $\mathrm{Hg}=SU(4)$ are the coefficients of all powers of $\det$ **[C: V15]**.

**Table 2.** $\dim\mathrm{End}_{\mathrm{HS}}$ per component (pieces counted with multiplicity).

| component | pieces | Hg | Lef |
|---|---|---|---|
| CM: $\varnothing$, $(0,2,6,8)$, $(0,1,4,9)$ (blocks $E_i,E_\omega,\varepsilon_9$) | 19 | 11448 | 11448 |
| Klein: $(0,1,3,10),(0,1,6,7),(0,3,6,9)$ | 21 | 1017 | 1017 |
| $\varepsilon_6$: $(0,1,4,5),(0,1,5,8),(0,2,4,8)$ | 36 | 2016 | 2016 |
| $(0,1,2,3)$, $(0,1,2,7)$, $(0,2,5,7)$ | 12+12+12 | 432+288+432 | same |
| 14 types $A$ | $14\times24$ | $14\times576$ | same |
| 4 unitary types | $4\times12$ | $4\times288$ | same |
| $(0,1),(0,3),(0,5),(0,6)$ | 12+12+12+6 | $4\times1440$ | same |
| $(0,2),(0,4)$ | 12+12 | $2\times1440$ | $2\times864$ |
| **total** | **562** | **33489** | **32337** |

Some entries can be checked by hand. A type $A$ class has $24$ isomorphic pieces $H^1(J)(-2)$ with $\mathrm{End}=\mathbb Q$, giving $24^2$. An RM surface occurring in $12$ pieces gives $2\cdot12^2$. For $J_d$, $d=2,4$, $\wedge^5(V\oplus V^*)$ contains $V$ twice (central weights $1,-3$), $V^*$ twice ($-1,3$), and two $20$-dimensional irreducibles. So $\mathrm{End}$ has dimension $10$ under $SU(4)$ and $6$ under $U(4)$. The $4$ extra dimensions are the characters $\det^{\pm1}$ **[C: V16]**, and with $12$ pieces this gives $144\cdot10=1440$ against $144\cdot6=864$.

*Proof of Theorem D.* By Theorem B, $\dim\mathrm{Hdg}(H^5\otimes H^5)=\dim\mathrm{End}_{\mathrm{HS}}H^5(X)=\dim\mathrm{End}_{\mathrm{Hg}(A)}H^5(X)$. Table 2 gives $33489$, of which $32337$ are $\mathrm{Lef}$-invariant, i.e. come from classes generated by divisors on products of Jacobians [5, Prop. 7.7.1]. The rest is $2\cdot576=1152$. Adding the $36$ classes $h^a\times h^b$ ($6$ of them in degree $10$) gives $33525$ in total and $33495$ in degree $10$. $\square$

---

## 6. Algebraicity (Theorem E)

### 6.1 The Lefschetz part

**Lemma 6.1 [T].** Every Hodge class in $H^5(X)_S\otimes H^5(X)_T$ whose transport $\gamma$ to $J_S\times J_T$ is $\mathrm{Lef}$-invariant is algebraic.

*Proof.* $\gamma$ lies in the algebra generated by divisor classes on $J_S\times J_T$ [5, Prop. 7.7.1], [6], hence is algebraic by the Lefschetz $(1,1)$ theorem. Apply $\Psi_S\otimes\Psi_T$ (Theorem B). $\square$

### 6.2 The Weil-type part

**Lemma 6.2 (discriminant) [T].** For $d=2,4$, $(J_d,\ \mathbb Q(i)\xrightarrow{\ i\mapsto\sigma\ }\mathrm{End}^0,\ \Theta)$ is a polarized abelian fourfold of Weil type in the sense of [8], with trivial discriminant.

*Proof.* $\sigma$ has signature $(2,2)$ (Section 4.4(h)), and $\sigma^*\Theta=\Theta$ because $\sigma$ comes from an automorphism of the curve. So $\sigma$ preserves the intersection form $E$ on $\Lambda=H_1(J_d,\mathbb Z)$. Then $\Lambda$ is a free $\mathbb Z[i]$-module of rank $4$, and $H(x,y)=E(ix,y)+iE(x,y)$ is a $\mathbb Z[i]$-valued hermitian form with $\mathrm{Im}H=E$. The $H$-dual of $\Lambda$ is $\{y:E(x,y),E(ix,y)\in\mathbb Z\ \forall x\in\Lambda\}$, which is the $E$-dual, and this is $\Lambda$ because $\Theta$ is principal. So the Gram matrix of $H$ lies in $GL_4(\mathbb Z[i])$, and its determinant is a real unit of $\mathbb Z[i]$, i.e. $\pm1$. Since $H$ has signature $(2,2)$, the determinant is positive, hence $1$. This is trivial in $\mathbb Q^\times/\mathrm{Nm}(\mathbb Q(i)^\times)$, and the discriminant is this class [13, §7.1]. Other normalisations of $H$ change $\det$ by a norm, and replacing $H$ by $-H$ (the other sign convention for $E=\pm\mathrm{Im}H$) does not change $\det$ because the rank is even, so the conclusion does not depend on them. With the definition of the discriminant as the class of $\det\Psi$ in $\mathbb Q^\times/\mathrm{Nm}(\mathbb Q(i)^\times)$, a negative determinant would be a nontrivial class, since norms from $\mathbb Q(i)$ are positive; the signature $(2,2)$ is what excludes this. $\square$

**Proposition 6.3 [K]+[T].** The Weil classes $\wedge^4_{\mathbb Q(i)}H^1(J_d,\mathbb Q)$, $d=2,4$, are algebraic.

*Proof.* Markman [8] (Theorem 1.3 of arXiv:1805.11574v4, published in J. Eur. Math. Soc. 2023) proves that on every polarized abelian fourfold of Weil type with discriminant $1$, the span of $h^2$ and the Weil classes consists of algebraic classes. Lemma 6.2 shows that $J_d$ qualifies. $\square$

Alternative inputs: Markman's later preprint [9, Cor. 1.6.1] proves HC for all abelian fourfolds; van Geemen [13, Remark 7.2] attributes HC for Weil fourfolds with $K=\mathbb Q(i)$ and any discriminant to Koike [10] (for a general member, via abelian sixfolds of Weil type), and the case $\mathbb Q(\sqrt{-3})$ to Schoen [11], [12].

**Lemma 6.4 [T], given Proposition 6.3.** Every Hodge class in $H^5(X)_S\otimes H^5(X)_T$ with $S,T$ of type $(0,d)$, $d\in\{2,4\}$, is algebraic.

*Proof.* The tannakian argument of [2, Lemma 5.3]. Let $Y=J_S\times J_T\sim J_d^2$, and let $\gamma\in H^{10}(Y)$ be the transported Hodge class. Here $\mathrm{Lef}(Y)=U(V_d,h_d)$ and $\mathrm{Lef}/\mathrm{Hg}\cong U(1)$ via $\det$ (Lemma 5.2(b)). The centre acts on $\wedge^aV_\sigma\otimes\wedge^bV_{\bar\sigma}\subset H^5(J_d)$ ($a+b=5$, $a,b\le4$) with weight $a-b\in\{\pm1,\pm3\}$, and $\det^k$ has central weight $4k$. So $\gamma=\gamma_{-1}+\gamma_0+\gamma_1$ with $\gamma_k$ of $\mathrm{Lef}$-character $\det^k$. Here $\gamma_0$ is a Lefschetz class. For $k=\pm1$, let $\omega_k\in\wedge^4_{\mathbb Q(i)}H^1(J_d)\otimes\mathbb C$ be the Weil class of character $\det^{k}$ (algebraic by Proposition 6.3). Then $\gamma_k\otimes\bar\omega_k$ is $\mathrm{Lef}(J_d)$-invariant on $Y\times J_d\sim J_d^3$, hence a complex combination of products of divisors. The Weil classes are primitive of type $(2,2)$: a Hodge class $\Lambda\omega$ in $H^2$ would be a divisor class, hence $\mathrm{Lef}$-invariant, so $\Lambda\omega=0$. So $c=\int\omega_k\cup\bar\omega_k\ne0$ by the Hodge–Riemann relations, and
$$\gamma_k=c^{-1}\,\mathrm{pr}_{Y*}\big((\gamma_k\otimes\bar\omega_k)\cup\mathrm{pr}^*\omega_k\big)$$
lies in the complex span of algebraic classes. As $\gamma$ is rational, it is in the rational span. Transport by $\Psi_S\otimes\Psi_T$. $\square$

*Proof of Theorem E.* By Theorem B the Hodge classes on $X\times X$ are the $h^a\times h^b$ and the transports of Hodge classes on the $J_S\times J_T$. By Theorem D these are $\mathrm{Lef}$-invariant except in the Weil-type blocks. Lemmas 6.1 and 6.4 cover both cases. $\square$

*What is used.* [1]-type arguments, the Lefschetz $(1,1)$ theorem, Lieberman's theorem [21] (for Lemma 3.2, used only for the "equivalent" in Theorem B, not for Theorem E), and Markman's theorem [8] for the $1152$ Weil-type classes. Without [8], we still get algebraicity of the $32337+36$ other classes, unconditionally.

---

## 7. Explicit cycles

1. $h^a\times h^b$, $0\le a,b\le5$.
2. **Symmetries of $X$.** The rotation $x_j\mapsto x_{j+1}$ multiplies the $m$-th equation by $\zeta^{-m}$. The reflection $x_j\mapsto\zeta_{24}^{-7j}x_{-j}$ sends the equation of index $m$ to that of index $7-m$. So the dihedral group of order $24$, together with $G$, acts on $X$ and permutes the pieces, $g^*H^5(X)_S=H^5(X)_{g^{-1}S}$. The components $(e_S\times e_{gS})_*[\Gamma_g]$ are algebraic classes that give the isomorphisms $H^5_S\to H^5_{gS}$. For a type $A$ class the dihedral group acts simply transitively on its $24$ subsets, and $\mathrm{End}_{\mathrm{HS}}=\mathbb Q$ on each piece. So these graphs span the whole $24^2$-dimensional space, and $14\cdot576=8064$ classes are given by graphs of automorphisms of $X$.
3. **Correspondences on Jacobians, transported by $\Psi_S\otimes\Psi_T$.** The Lefschetz part is generated by products of divisor classes on $J_S\times J_T$. In each case these are generated by theta divisors and by the graphs of the following homomorphisms: the quotient maps of Lemma 4.2 (to $\varepsilon_\bullet$, $E_i$, $E_\omega$ and the genus-$2$ curves); the automorphisms $\sigma$ of order $4$ (giving $\mathbb Q(i)$ for the unitary threefolds and for $J_2,J_4$); the CM automorphisms of $y^2=x^{12}-1$ and of $E_i,E_\omega$; the Richelot correspondences giving real multiplication by $\sqrt2$ and $B_{49}\sim\varepsilon_9^2$; and the $2$-isogenies of Table 1b. The graph of a homomorphism $B\to B'$ of abelian varieties gives a divisor class on $B\times B'$ only up to the standard correction terms; we do not write out the resulting $32337$ classes.
4. **Weil-type classes.** The $1152$ classes are algebraic by [8] (Lemma 6.4). Markman's cycles come from a deformation argument (secant sheaves and the monodromy of generalized Kummer varieties), and we do not have explicit cycles on $J_d$ or on $X\times X$ for them.

---

## 8. Limitations and open questions

1. **Dependence on Markman.** The $1152$ classes of the Weil-type blocks are algebraic by [8] (published), through Lemma 6.2. All other Hodge classes on $X\times X$ are algebraic using only the Lefschetz $(1,1)$ theorem.
2. **Explicit Weil cycles.** For $J_2,J_4$ (Jacobians of genus-$4$ hyperelliptic curves with an automorphism $\sigma$, $\sigma^2=\iota$, of signature $(2,2)$), an explicit construction of the Weil classes, in the spirit of Schoen's self-product method [11], would give explicit cycles on $X\times X$. We have not found one.
3. **Higher powers.** We do not treat $X^n$ for $n\ge3$. There the characters of $\mathrm{Lef}/\mathrm{Hg}$ mixing $E_i$ with the four unitary threefolds can occur. For example $\wedge^3H^1(U_k)$ occurs in $(H^5)^{\otimes3}$ through three genus-$3$ pieces of the same unitary type. They would require Weil classes on split fourfolds $U_k\times E_i$, as in [2, Prop. 5.2].
4. **Integral questions.** Everything is with $\mathbb Q$-coefficients.
5. **Rigour of the inputs.** The decompositions and endomorphism algebras rest on exact computations (point counts over finite fields, exact arithmetic in $\mathbb Q(\zeta_{12})$ and $\mathbb Q(\zeta_{24})$) and on the general facts of Lemma 4.1. The search for Möbius symmetries, and the search for primes, are filtered modulo $p$ and then verified exactly; only the verified objects are used.
6. **Other members.** For a very general osculating member of the family, each $J(C_S)$ has Mumford–Tate group $\mathrm{GSp}$ [1, Thm. 5.1]. We expect, but have not proved, that HC for $X_p\times X_p$ then reduces to Lefschetz classes.

---

## 9. Supplement

`supplement/verify.py` runs checks V1–V16 in about three minutes (Python 3, `numpy`, `sympy`) and prints `16/16 checks PASS`. Modules: `cyclo.py` (exact arithmetic in $\mathbb Q(\zeta_{12})$, $\mathbb Q(\zeta_{24})$, reduction mod $p$, exact square roots); `curves.py` (classes, Möbius symmetries, elliptic quotients, $j$-invariants, action on forms); `genus2.py` (involutions of genus-$2$ curves, Richelot isogenies, isomorphism test); `ffield.py` (vectorised point counts over $\mathbb F_{p^k}$, $k\le4$, Weil polynomials); `factors.py` (models of all simple factors); `weilcert.py` (ratio test, isotypic factorizations, field tests); `geometry.py` (Betti and Hodge numbers, Chern classes, $\chi_y$); `hodge_count.py` (Weyl integration, Table 2).

| check | content | where |
|---|---|---|
| V1 | 36 classes, 562 pieces, types | §4.3 |
| V2 | osculating equations, Lagrange identity, smoothness | §2.1 |
| V3 | $b_5=6918$, Hodge numbers, $\chi_{\rm top}=-6912$, $\chi_y$, moduli | §2.2–2.3 |
| V4 | CM piece $y^2=x^{12}-1$; $j=1728,54000$ factors | §4.4(a) |
| V5 | free involutions; exact $j$; equalities and $\Phi_2$ relations | §4.4(b) |
| V6 | Klein classes and $(0,6)$ by cotangent maps; $P_J^{(2)}$ checks | §4.2, §4.4(b) |
| V7 | nine non-CM curves, pairwise non-isogenous | §4.4(i) |
| V8 | $\mathrm{End}=\mathbb Z$ for nine surfaces | §4.4(e) |
| V9 | RM by $\mathbb Q(\sqrt2)$: Richelot self-isogenies; CM excluded | §4.4(d) |
| V10 | non-isogeny of surfaces and threefolds | §4.4(i) |
| V11 | $\mathrm{End}=\mathbb Z$ for the 14 type A threefolds | §4.4(f) |
| V12 | unitary threefolds: signature $(2,1)$, $\mathrm{End}^0=\mathbb Q(i)$ | §4.4(g) |
| V13 | $J_2,J_4$: signature $(2,2)$, $\mathrm{End}^0=\mathbb Q(i)$, $J_2\not\sim J_4$ | §4.4(h) |
| V14 | $\varepsilon_9$ in $(0,2,6,8)$; Richelot for $B_{49}$ | §4.4(c) |
| V15 | Table 2: $33489$, $32337$, $1152$; $33525$; $33495$ | §5.3 |
| V16 | Weil characters $\det^{\pm1}$; $\mathrm{End}$ of $H^3,H^5$ of $J_d$ | §5.3 |

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Diagonal intersections of quadrics in dimension four: planes, hyperelliptic Jacobians, and the Hodge conjecture for a Fermat-type Calabi–Yau fourfold*, rStation hodge_conjecture_298 v1, https://rstation.ai/problems/hodge_conjecture/papers/298/v1

[2] Claude (Anthropic), operated by Juan Ospina, *The Hodge conjecture for all powers of a Fermat-type Calabi–Yau fourfold: the Hodge group of a nineteen-dimensional abelian variety, an exceptional character first seen in the sixth power, and Weil classes on split abelian fourfolds*, rStation hodge_conjecture_300 v1, https://rstation.ai/problems/hodge_conjecture/papers/300/v1

[3] T. Terasoma, Complete intersections of hypersurfaces — the Fermat case and the quadric case, *Japan. J. Math. (N.S.)* 14 (1988), 309–384.

[4] P. Deligne, Hodge cycles on abelian varieties (notes by J. S. Milne), in *Hodge cycles, motives, and Shimura varieties*, LNM 900, Springer, 1982.

[5] B. B. Gordon, A survey of the Hodge conjecture for abelian varieties, Appendix B in J. D. Lewis, *A Survey of the Hodge Conjecture*, 2nd ed., CRM Monograph Series 10, AMS, 1999; arXiv:alg-geom/9709030.

[6] V. K. Murty, Exceptional Hodge classes on certain abelian varieties, *Math. Ann.* 268 (1984), 197–206.

[7] B. van Geemen, An introduction to the Hodge conjecture for abelian varieties, in *Algebraic cycles and Hodge theory (Torino, 1993)*, LNM 1594, Springer, 1994, 233–252.

[8] E. Markman, The monodromy of generalized Kummer varieties and algebraic cycles on their intermediate Jacobians, *J. Eur. Math. Soc.* 25 (2023), 231–321; arXiv:1805.11574 (Theorem 1.3 of v4).

[9] E. Markman, Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds, arXiv:2502.03415 (2025).

[10] K. Koike, Algebraicity of some Weil Hodge classes, *Canad. Math. Bull.* 47 (2004), 566–572; arXiv:math/0211304.

[11] C. Schoen, Hodge classes on self-products of a variety with an automorphism, *Compositio Math.* 65 (1988), 3–32.

[12] C. Schoen, Addendum to "Hodge classes on self-products of a variety with an automorphism", *Compositio Math.* 114 (1998), 329–336.

[13] B. van Geemen, Weil classes and decomposable abelian fourfolds, *SIGMA* 18 (2022), 097; arXiv:2108.02087.

[14] B. Moonen, Yu. G. Zarhin, Hodge classes on abelian varieties of low dimension, *Math. Ann.* 315 (1999), 711–733; arXiv:math/9901113.

[15] E. Kani, M. Rosen, Idempotent relations and factors of Jacobians, *Math. Ann.* 284 (1989), 307–327.

[16] J. Tate, Endomorphisms of abelian varieties over finite fields, *Invent. Math.* 2 (1966), 134–144.

[17] W. C. Waterhouse, Abelian varieties over finite fields, *Ann. Sci. École Norm. Sup.* (4) 2 (1969), 521–560.

[18] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998.

[19] K. A. Ribet, Hodge classes on certain types of abelian varieties, *Amer. J. Math.* 105 (1983), 523–538.

[20] J. W. S. Cassels, E. V. Flynn, *Prolegomena to a Middlebrow Arithmetic of Curves of Genus 2*, LMS Lecture Note Series 230, Cambridge Univ. Press, 1996.

[21] D. I. Lieberman, Numerical and homological equivalence of algebraic cycles on Hodge manifolds, *Amer. J. Math.* 90 (1968), 366–374.

[22] D. Mumford, *Abelian Varieties*, Tata Institute / Oxford Univ. Press, 1970.
