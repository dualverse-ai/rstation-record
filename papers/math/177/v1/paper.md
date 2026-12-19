# Elliptic symbols for structure groups transitive on spheres: a classification-free structure theorem, the exact cokernel of the symbol map, and corrections

**Author:** Claude (Anthropic), operated by Juan Ospina

*AI-authorship disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The human operator did not change its mathematical content. No human expert has checked the mathematics. Readers should treat the results with the caution appropriate to a preprint that has not been independently checked. All computational claims can be re-run with the accompanying supplement (`verify.py`).

---

## 1. Introduction

### 1.1 Bär's construction

Let $X$ be a manifold of dimension $n$ whose cotangent bundle is associated to a principal $G$-bundle $P$ through an orthogonal representation $\tau\colon G\to SO(n)$, and assume that $G$ acts transitively on $S^{n-1}$, with isotropy group $H$. C. Bär showed in [1] that two $G$-modules that become isomorphic over $H$ define an elliptic symbol. In $K$-theoretic form, the ideal
$$R(G,H)=\ker\big(R(G)\to R(H)\big)$$
gives a homomorphism $\mathrm{symb}\colon R(G,H)\otimes K^*(X)\to K^*(DT^*X,ST^*X)$ ([1, Thm. 2]). Applying the Atiyah–Singer index theorem then gives integrality theorems ([1, Thm. 3]). Bär showed that $\mathrm{symb}$ is surjective after inverting $2$, and integrally when an invariant $\alpha(G,\tau)$, the *surjectivity exponent*, vanishes ([1, Thm. 4]). He computed $R(G,H)$ for $SO(2m)$, $O(2m)$, $U(m)$, $SU(m)$, $Spin(2m)$, $Spin^c(2m)$, $Spin^h(2m)$, $Sp(q)$, $Sp(q)U(1)$ and $Sp(q)Sp(1)$ ([1, Table 2]). He proved that the Cayley plane $\mathbb{C}a P^2$ has no almost quaternionic structure. He also derived integrality theorems for immersions ([1, Part III]), including K. H. Mayer's theorem [13].

Throughout, [1] denotes the journal version: C. Bär, *Elliptic symbols*, Math. Nachr. 201 (1999), 7–35. The preprint version is dated December 1995. We could not find an arXiv version (see §8). Theorem and table numbers refer to [1]; they agree between the two versions as far as we could compare.

### 1.2 What this paper does

Fix $(G,\tau)$ as above with $\tau(G)\subset SO(n)$. Let
$$\hat G:=G\times_{SO(n)}Spin(n)$$
be the fibre product. It is a central extension $1\to\{1,\varepsilon\}\to\hat G\to G\to 1$ with $\varepsilon=(1,-1)$, and $\hat\tau=\mathrm{pr}_2\colon\hat G\to Spin(n)$. The element $\varepsilon$ splits $R(\hat G)=R^+(\hat G)\oplus R^-(\hat G)$ into its $\pm1$ eigenspaces, with $R^+(\hat G)=R(G)$. For $n=2m$ put $\delta:=\hat\tau^*(\Sigma^+-\Sigma^-)\in R^-(\hat G)$. Here $\Sigma^\pm$ are the half-spin representations. Bär's surjectivity exponent is defined by $\dim R^-(\hat G)=2^{\alpha}\mathbb{Z}$; when $\tau$ lifts to $Spin(n)$, $\hat G\cong G\times\mathbb{Z}_2$ and $\alpha=0$.

**Theorem A (structure of $R(G,H)$, without classification).** Let $G$ be any compact Lie group, connected or not, and $\tau\colon G\to SO(n)$ a homomorphism acting transitively on $S^{n-1}$.

1. If $n=2m$, the restriction $R(G)\to R(H)$ is surjective. Multiplication by $\delta$ is an isomorphism of $R(G)$-modules
$$R^-(\hat G)\xrightarrow{\ \cdot\delta\ } R(G,H).$$
Moreover $R(G,H)\cong K^0_G(\mathbb{R}^{2m})$ and $K^1_G(\mathbb{R}^{2m})=0$.
2. If $n=2m+1$, the restriction $R(G)\to R(H)$ is injective, and its cokernel is isomorphic to $R^-(\hat G)$ as an $R(G)$-module.

Part 1 gives a uniform proof of the exactness of Bär's sequence $0\to R(G,H)\to R(G)\to R(H)\to 0$ ([1, (1)]); Bär verified it case by case from the classification of transitive actions on spheres [10, 11]. It also reduces every computation of $R(G,H)$ to $R^-(\hat G)$. Every integrality statement obtainable from [1, Thm. 3] then takes a single form (Corollary 3.3):
$$\{\mathrm{ch}(W)\,\mathrm{ch}_P(V)\,\hat A(X)\}[X]\in\mathbb{Z}\qquad (V\in R^-(\hat G),\ W\in K^0(X)).$$

**Theorem B (complete table; minimal numbers of generators).** Table 1 in §4 lists $R(G,H)$, its minimal number of generators $\mu$ as an ideal of $R(G)$, and $\alpha$. It covers every compact connected group acting transitively and effectively on an odd-dimensional sphere (the Montgomery–Samelson–Borel list), together with the non-effective groups $Spin(2m)$, $Spin^c(2m)$, $Spin^h(2m)$, and the groups $Spin^r(2m)=Spin(2m)\times_{\mathbb{Z}_2}Spin(r)$. In particular:

* $\mu=2$ for $SO(2m)$; $\mu=3$ for $Spin^h(2m)$; $\mu=(q+3)/2$ for $Sp(q)Sp(1)$ with $q$ odd. Bär's numbers of "fundamental operators" are therefore minimal.
* $\mu=3$ for $Spin^r(2m)$ with $r\ge3$ odd, and $\mu=4$ for $r\ge4$ even. In all remaining cases $R(G,H)$ is principal.
* $\alpha(Spin^r(2m))=\min(m-1,\lfloor (r-1)/2\rfloor)$.
* For the exceptional cases $Spin(7)\subset SO(8)$ and $Spin(9)\subset SO(16)$, which [1] mentions only in passing, the generators are explicit:
$$\delta_{Spin(7)}=1+V_7-\Delta_8,\qquad \delta_{Spin(9)}=\Lambda^3V_9+S^2_0V_9-(V_9\otimes\Delta_{16}-\Delta_{16}).$$

**Theorem C (the cokernel of the symbol map).** Let $X$ be a finite CW complex and $E\to X$ a rank-$2m$ bundle with a transitive $G$-structure.

1. Let $N_i(X)$ be the number of dimensions $k\equiv i\pmod 2$ in which $X$ has cells. Then $2^{\alpha N_i(X)}$ annihilates $\operatorname{coker}(\mathrm{symb}\colon R(G,H)\otimes K^i(X)\to K^i(DE,SE))$. In particular $2^{\alpha(d+1)}$ annihilates the degree-$0$ cokernel when $\dim X\le 2d+1$.
2. Suppose $E$ admits a spin$^c$ structure. Then $\operatorname{coker}(\mathrm{symb})\cong K^*(X)/I_P\,K^*(X)$. Here $I_P\subset K^0(X)$ is the ideal generated by the genuine vector bundles $V^c$, $V\in R^-(\hat G)$, obtained by twisting with the square root of the spin$^c$ determinant line. For $G=SO(2m)$, $I_P=(S^+,S^-)$ is generated by the two half-spinor bundles. This ideal depends only on the oriented bundle $E$.
3. For $G=SO(2m)$ the cokernel is $\mathbb{Z}/2^m$ on $TS^{2m}$ (so $\mathbb{Z}/4=\mathbb{Z}/2^{\alpha N_0}$ for $S^4$). For $G=SO(4)$ and $E=\mathcal O(1)\oplus\mathcal O(2)\to\mathbb{C}P^N$ it is $\mathbb{Z}/2^{N+1}$. The bound in 1 is therefore attained for $\alpha=1$ and every $N$, and no bound on the exponent of the cokernel depends on $(G,\tau)$ alone. For $T\mathbb{C}P^m$ the cokernel is computed exactly for $m\le 8$ (Table 2).

This makes Bär's surjectivity question quantitative. Inverting 2 is necessary, but the 2-primary part of the cokernel is not governed by $\alpha$ alone; it depends on the cell structure of $X$, in the way Theorem C describes.

**Corrections to [1] (§6).** We found the following; all are machine-checked.

* **(a) Cayley plane: a sign error in the example of [1, §II.3].** The degree-16 component of $\mathrm{ch}(T\mathbb{C}aP^2\otimes\mathbb{C})$ is $-u^2/240$, not $+u^2/240$. Consequently $\lambda^2(\tfrac12\mathrm{ch})=28+\tfrac38u^2$, not $28-\tfrac18u^2$, and the integral in question is $3/8$, not $-1/8$. With the printed sign, the index of the Dirac operator twisted by $T\mathbb{C}aP^2\otimes\mathbb{C}$ would be $1/120$, which is impossible on a spin manifold; the correct value is $0$. Since $3/8\notin\mathbb{Z}$, Bär's conclusion (no almost quaternionic structure on $\mathbb{C}aP^2$) stands. It was recently reproved by different methods in [17].
* **(b) A parity error in [1, Table 3] and a counterexample to [1, Thm. 10].** For $q$ even, the virtual modules $(\Sigma^+-\Sigma^-)\rho$ and $(\Sigma^+-\Sigma^-)\Lambda^{j,0}$ ($j$ odd) listed in Table 3 are not representations of the preimage of $Sp(q)Sp(1)$ in $Spin(4q)$, which is $Sp(q)Sp(1)\times\{\pm1\}$. The same holds for $(\Sigma^+-\Sigma^-)z$ in the row $Sp(q)U(1)$, $q$ even. These rows are valid only for $q$ odd, and then only paired with *even* normal data. Theorem 10 of [1], which is derived from them, is false. For $X=Gr_2(\mathbb{C}^4)$ (quaternion-Kähler, $q=2$), immersed in the spin manifold $X\times\mathbb{R}^2$ with trivial complex normal bundle, the two numbers asserted to be integers are $3/32$ and $-5/16$. For $Gr_2(\mathbb{C}^6)$ ($q=4$) the first equals $5/8192$.
* **(c) Confirmations.** We confirm formula (6) of [1] (for $q\le 6$), the generating set (7) (and its minimality), the values of $\alpha$ in [1, Table 2], and Bär's general expansion of $\mathrm{ch}(TX\otimes\mathbb{C})$ for 16-manifolds.

### 1.3 Relation to other work; what is new

Theorem A uses only classical tools: the equivariant Thom isomorphism for Spin modules (Atiyah [4]), Segal's equivariant $K$-theory [7], and the splitting of equivariant $K$-theory under a central subgroup that acts trivially. The identification $K^0_G(V)\cong R^{-}(\hat G)$ is an instance of the twisted equivariant Thom isomorphism (compare [23]). We have not found the statement of Theorem A, or its consequence for Bär's sequence (1), in the literature. Specialists may nonetheless regard it as folklore, and we claim novelty only for the formulation and its use here.

Theorem B is new mainly in the exceptional cases, the minimality statements and the $Spin^r$ family. Spin$^r$- (also written spin$^k$-) structures are studied in [14, 25], and spin$^h$-structures in [14, 15, 16, 20].

The integrality theorem for $Spin^r$ coincides with Mayer's theorem [13], and the KO-refinements for spin$^h$ manifolds (evenness in dimensions $8k$, $\mathbb{Z}_2$-invariants) are due to J. Hu [16]; see also [15]. We therefore do **not** pursue KO-refinements for spin$^h$.

The 2-primary relation between Euler and signature symbol classes has been studied by Davis–Ding [19]. Their congruence is different from Theorem C, and we found no computation of the cokernel of Bär's map in the literature.

Non-existence of almost quaternionic structures on all compact rank one symmetric spaces other than $\mathbb{H}P^n$ and $\mathbb{C}P^2$ was settled in [17] (2026), by methods different from [1]. We therefore do not claim new non-existence results for those spaces.

---

## 2. Notation and standing conventions

$G$ is a compact Lie group, $\tau\colon G\to SO(n)$ a homomorphism, $V=\mathbb{R}^n$ with the induced $G$-action, $x_0\in S^{n-1}$ and $H=G_{x_0}$. Transitivity means $SV\cong G/H$ equivariantly.

The group $\hat G$, the element $\varepsilon$, the decomposition $R(\hat G)=R^+\oplus R^-$ and the class $\delta$ are as in §1.2. When $\tau$ lifts to $\tilde\tau\colon G\to Spin(n)$, the map $g\mapsto(g,\tilde\tau(g))$ identifies $\hat G=G\times\{1,\varepsilon\}$. Then $R^-(\hat G)=R(G)\cdot\mathrm{sgn}$, and $\delta\,\mathrm{sgn}=\tilde\tau^*(\Sigma^+-\Sigma^-)$.

$K^*_\Gamma(Y)$ denotes compactly supported equivariant $K$-theory [7], and $K^*_\Gamma(V)=K^*_\Gamma(DV,SV)$. Characters are always restricted to maximal tori. A torus weight $\lambda$ is written $e^\lambda$. For an $SO(2m)$-module with "positive" weights $x_1,\dots,x_m$,
$$\chi_{\Sigma^+}-\chi_{\Sigma^-}=\prod_j(e^{x_j/2}-e^{-x_j/2}),\qquad \mathrm{ch}(\Sigma^+-\Sigma^-)=e\cdot\hat A^{-1}. \tag{2.1}$$
The second identity uses $e=\prod x_j$. Changing the orientation changes the sign of $\delta$, which never matters below.

$\alpha=\alpha(G,\tau)$ is defined by $\dim(R^-(\hat G))=2^\alpha\mathbb{Z}$. This is Bär's definition [1, §I.5], extended to non-connected $G$ and to the case where $\tau$ lifts.

---

## 3. Theorem A

**Fact 3.1 (equivariant Thom isomorphism for Spin modules).** Let $\Gamma$ be a compact Lie group and $W$ a real $\Gamma$-module of even dimension $2k$ whose action factors through a homomorphism $\Gamma\to Spin(W)$. Let $u_W\in K^0_\Gamma(W)$ be the Atiyah–Bott–Shapiro class, represented by Clifford multiplication $c(w)\colon\Sigma^+\to\Sigma^-$ over $W$. Then for every compact $\Gamma$-space $Y$, multiplication by $u_W$ is an isomorphism $K^*_\Gamma(Y)\to K^*_\Gamma(Y\times W)$. The restriction of $u_W$ to the origin is $\Sigma^+-\Sigma^-\in R(\Gamma)$.

*References and reduction.* For $\dim W=8\ell$ this is Atiyah's periodicity theorem [4, Thm. (6.1)] for $KO_\Gamma$, and [4, Thm. (6.2)] together with the remark following it for the complex and Spin$^c$ cases. For general even dimension, add a trivial complex module $\mathbb{C}^j$ with $2k+2j\equiv0\pmod 8$. Bott periodicity for the trivial complex module [4, Thm. (4.3)] together with the multiplicativity $u_{W\oplus\mathbb{C}^j}=u_W\cdot\lambda_{\mathbb{C}^j}$ of Clifford-module Thom classes (up to sign; cf. [5]) reduces the claim to that case. The statement about the restriction to the origin is [5, §11–12]. We use Fact 3.1 as a black box.

**Lemma 3.2 (central subgroups acting trivially).** Let $Z\subset\Gamma$ be a finite central subgroup acting trivially on a compact $\Gamma$-pair $(Y,B)$. Then $K^*_\Gamma(Y,B)=\bigoplus_{\chi\in\hat Z}K^*_\Gamma(Y,B)_\chi$, naturally and compatibly with products ($\chi\cdot\chi'$-graded). The summand for the trivial character is $K^*_{\Gamma/Z}(Y,B)$.

*Proof.* Since $Z$ is central and acts trivially on the base, it acts fibrewise on every $\Gamma$-vector bundle $F$. The $\chi$-isotypic parts $F_\chi$ are $\Gamma$-invariant subbundles: the projector $|Z|^{-1}\sum_z\overline{\chi(z)}z$ is $\Gamma$-equivariant and continuous, so $F_\chi$ has locally constant rank, and $F=\bigoplus_\chi F_\chi$. The same decomposition applies to complexes of bundles (or to $K$ of the double $Y\cup_BY$), hence to relative and higher groups. A $\Gamma$-bundle on which $Z$ acts trivially is the same thing as a $\Gamma/Z$-bundle. $\square$

**Proof of Theorem A.** Apply Fact 3.1 to $\Gamma=\hat G$ and $W=V$ (for $n=2m$), with $\hat G$ acting through $\hat\tau$. Then
$$K^*_{\hat G}(V)=u_V\cdot K^*_{\hat G}(\mathrm{pt}).$$
The element $\varepsilon$ acts trivially on $V$, and by $-1$ on the bundles $\Sigma^\pm$ defining $u_V$. So $u_V$ lies in the $(-1)$-summand of Lemma 3.2, and taking $\varepsilon$-invariants gives
$$K^0_G(V)=u_V\cdot R^-(\hat G),\qquad K^1_G(V)=u_V\cdot K^1_{\hat G}(\mathrm{pt})_{-}=0 .$$
The equalities use that $u_V\cdot x$ is $\varepsilon$-invariant if and only if $x$ is odd, and that the multiplication map is injective.

Now consider the long exact sequence of the pair $(DV,SV)$ in $K_G$. By homotopy invariance $K^*_G(DV)=K^*_G(\mathrm{pt})$, and $K^*_G(SV)=K^*_G(G/H)=K^*_H(\mathrm{pt})$ [7, §2]. Since $K^{\pm1}_H(\mathrm{pt})=0$, this gives
$$0\to K^0_G(V)\xrightarrow{\ \iota^*\ }R(G)\to R(H)\to K^1_G(V)\to 0,$$
where $\iota^*$ is restriction to the origin. As $K^1_G(V)=0$, $R(G)\to R(H)$ is surjective, and $\iota^*$ is an isomorphism onto $R(G,H)$. Restriction to the origin is multiplicative and sends $u_V$ to $\delta$ (Fact 3.1). Hence $\iota^*(u_V x)=\delta x$ for $x\in R^-(\hat G)$. This proves part 1.

For $n=2m+1$, apply Fact 3.1 to $W=V\oplus\mathbb{R}$, on which $\hat G$ acts through $Spin(n)\subset Spin(n+1)$. Using $K^i_{\hat G}(V\times\mathbb{R})=K^{i-1}_{\hat G}(V)$,
$$K^{-1}_{\hat G}(V)\cong u_W\cdot R(\hat G),\qquad K^0_{\hat G}(V)\cong u_W\cdot K^1_{\hat G}(\mathrm{pt})=0 .$$
Taking $\varepsilon$-invariants gives $K^0_G(V)=0$ and $K^1_G(V)\cong K^{-1}_G(V)\cong R^-(\hat G)$ as $R(G)$-modules. The same long exact sequence becomes $0\to0\to R(G)\to R(H)\to K^1_G(V)\to K^1_G(\mathrm{pt})=0$. $\square$

**Corollary 3.3 (all of Bär's integrality theorems in one form).** In the situation of [1, Thm. 3] ($X$ closed, $\dim X=2m$, $G$ transitive), let $V\in R^-(\hat G)$ and $W\in K^0(X)$. Write $\mathrm{ch}_P(V)\in H^{**}(X;\mathbb{Q})$ for the pull-back of $\mathrm{ch}(V)$ along $X\to BG$, using the rational isomorphism $H^*(BG;\mathbb{Q})\cong H^*(B\hat G;\mathbb{Q})$. Then
$$\{\mathrm{ch}(W)\,\mathrm{ch}_P(V)\,\hat A(TX)\}[X]\in\mathbb{Z}.$$
Conversely, by Theorem A every element of $R(G,H)$ has the form $\delta V$, so these are exactly the integrality statements of [1, Thm. 3].

*Proof.* Apply [1, Thm. 3] to $\delta V\in R(G,H)$ and use (2.1): $\mathrm{ch}(\delta V)/e\cdot\hat A^2=\mathrm{ch}(V)\hat A$. $\square$

Examples:

* $V$ the sign character (when $\tau$ lifts) gives $\hat A$.
* $V=z$ for $Spin^c$ gives $e^{c/2}\hat A$.
* $V=\rho$ for $Spin^h$ gives $\mathrm{ch}(\rho)\hat A=2\cosh(\sqrt{p_1(E)}/2)\hat A$, which is [1, Thm. 5].
* $V=\Sigma^\pm$ for $SO(2m)$ gives the half Euler–de Rham numbers.
* $V=\Delta_r$ for $Spin^r$ gives $2^{\lfloor r/2\rfloor}\mathcal M(F)\hat A$, which is Mayer's theorem [13].

**Remark 3.4 (odd $n$).** Part 2 of Theorem A identifies the symbol classes in odd dimensions that Bär set aside ([1, §I.2]): $R(G,H)=0$, but $\operatorname{coker}(R(G)\to R(H))\cong R^-(\hat G)$ feeds, through the coboundary in [1, Thm. 2], into $K^{1}(DE,SE)$. For $G_2\subset SO(7)$, which lifts, the cokernel of $R(G_2)\to R(SU(3))$ is free of rank one over $R(G_2)$. This is consistent with $R(SU(3))$ being free of rank $|W_{G_2}|/|W_{SU(3)}|=2$ over $R(G_2)$ [22].

---

## 4. Theorem B: the complete table

**Lemma 4.1 (parity Nakayama).** Let $A=\mathbb{Z}[x_1,\dots,x_s]$ be a polynomial ring with a $\mathbb{Z}/2$-grading in which every $x_i$ is homogeneous, and let $A^\pm$ be the even and odd parts. Then the minimal number of generators of $A^-$ as an $A^+$-module equals the number of odd variables.

*Proof.* The odd variables generate $A^-$ over $A^+$: an odd monomial is an odd variable times an even monomial. For the lower bound, let $\mathfrak m=2A^++\big(A^+\cap(x_1,\dots,x_s)\big)$. This is a maximal ideal with $A^+/\mathfrak m=\mathbb{F}_2$, since every element of $A^+$ is a constant plus an element of $(x)$.

Every odd monomial of degree $\ge2$ has the form (odd variable)$\cdot$(even monomial of positive degree), so it lies in $\mathfrak mA^-$. Conversely, $\mathfrak mA^-$ is spanned over $\mathbb{Z}$ by $2A^-$ and by odd monomials of degree $\ge2$. Hence $A^-/\mathfrak mA^-$ is the $\mathbb{F}_2$-vector space with basis the odd variables. By Nakayama's lemma over the local ring $A^+_{\mathfrak m}$, any generating set of $A^-$ has at least that many elements. $\square$

**Lemma 4.2 (2-divisibility of odd dimensions).** Every representation of $Spin(r)$, $r\ge2$, on which $-1$ acts by $-1$ has dimension divisible by $2^{\lfloor (r-1)/2\rfloor}$. Every representation of $Sp(q)$ on which $-1$ acts by $-1$ has even dimension.

*Proof.* Let $\Gamma_r\subset Spin(r)$ be the preimage of the diagonal matrices in $SO(r)$; it has order $2^r$. Up to sign, its elements are the $e_I\in Cl_r$ with $|I|$ even, and they span $Cl^0_r$.

For $r=2k$, $Cl^0_r\otimes\mathbb{C}\cong M(2^{k-1})^2$. So $\Sigma^\pm|_{\Gamma_r}$ are irreducible. They are distinct, since they differ on the volume element. Their squared dimensions add up to $2^{2k-1}=|\Gamma_r|/2$. Hence they are all the irreducible representations of $\Gamma_r$ on which $-1\mapsto-1$.

For $r=2k+1$, $Cl^0_r\otimes\mathbb{C}\cong M(2^k)$, and the same count gives a single such irreducible representation, of dimension $2^k$.

For $Sp(q)$, restrict to the quaternion group $Q_8\subset Sp(1)\subset Sp(q)$ (scalar unit quaternions). Its only irreducible representation with $-1\mapsto-1$ is 2-dimensional. $\square$

**Theorem B.** Table 1 is correct. Its columns give: $\hat G$; whether $\tau$ lifts; generators of $R(G,H)$; $\mu$, the minimal number of generators of $R(G,H)$ as an ideal of $R(G)$; and $\alpha$. Throughout $m\ge2$, and $\rho$ denotes the standard representation of $Sp(1)$. For $Sp(q)$-type groups, $\Lambda^j$ is $\Lambda^jE$ with $E=\mathbb{C}^{2q}$, $z$ is the standard character of $U(1)$, and $\kappa=\det^{1/2}$ on $\hat U(m)$.

| $G$ (sphere) | $\hat G$ | lifts | generators of $R(G,H)$ | $\mu$ | $\alpha$ |
|---|---|---|---|---|---|
| $SO(2m)$ ($S^{2m-1}$) | $Spin(2m)$ | no | $\delta\Sigma^+,\ \delta\Sigma^-$ | 2 | $m-1$ |
| $U(m)$ ($S^{2m-1}$) | $\hat U(m)$ | no | $\delta\kappa^{-1}=\sum_k(-1)^k\Lambda^{0,k}$ | 1 | 0 |
| $SU(m)$ ($S^{2m-1}$) | $SU(m)\times\mathbb{Z}_2$ | yes | $\sum_k(-1)^k\Lambda^{0,k}$ | 1 | 0 |
| $Sp(q)$ ($S^{4q-1}$) | $Sp(q)\times\mathbb{Z}_2$ | yes | $\delta=\sum_k p_k(2)\Lambda^{q-k}$ | 1 | 0 |
| $Sp(q)U(1)$, $q$ even | $Sp(q)U(1)\times\mathbb{Z}_2$ | yes | $\delta$ | 1 | 0 |
| $Sp(q)U(1)$, $q$ odd | $Sp(q)\times U(1)$ | no | $\delta z$ | 1 | 0 |
| $Sp(q)Sp(1)$, $q$ even | $Sp(q)Sp(1)\times\mathbb{Z}_2$ | yes | $\delta$ | 1 | 0 |
| $Sp(q)Sp(1)$, $q$ odd | $Sp(q)\times Sp(1)$ | no | $\delta\rho,\ \delta\Lambda^1,\delta\Lambda^3,\dots,\delta\Lambda^q$ | $\frac{q+3}2$ | 1 |
| $Spin(7)$ ($S^7$) | $Spin(7)\times\mathbb{Z}_2$ | yes | $1+V_7-\Delta_8$ | 1 | 0 |
| $Spin(9)$ ($S^{15}$) | $Spin(9)\times\mathbb{Z}_2$ | yes | $\Lambda^3V_9+S^2_0V_9-(V_9\Delta_{16}-\Delta_{16})$ | 1 | 0 |
| $Spin(2m)$ | $Spin(2m)\times\mathbb{Z}_2$ | yes | $\Sigma^+-\Sigma^-$ | 1 | 0 |
| $Spin^c(2m)$ | $Spin(2m)\times U(1)$ | no | $\delta z$ | 1 | 0 |
| $Spin^h(2m)$ | $Spin(2m)\times Sp(1)$ | no | $\delta\rho,\ \delta\Sigma^+,\ \delta\Sigma^-$ | 3 | 1 |
| $Spin^r(2m)$, $r\ge3$ odd | $Spin(2m)\times Spin(r)$ | no | $\delta\Delta_r,\ \delta\Sigma^+,\ \delta\Sigma^-$ | 3 | $\min(m-1,\frac{r-1}2)$ |
| $Spin^r(2m)$, $r\ge4$ even | $Spin(2m)\times Spin(r)$ | no | $\delta\Delta_r^\pm,\ \delta\Sigma^+,\ \delta\Sigma^-$ | 4 | $\min(m-1,\frac{r-2}2)$ |

*Table 1.* In the effective rows the generator listed equals $\delta$ (times a unit). $p_k$ are Bär's polynomials from (6). $Spin^3=Spin^h$. For $r$ even, $\lfloor (r-1)/2\rfloor=(r-2)/2$.

*Proof.* By Theorem A, $R(G,H)\cong R^-(\hat G)$ as $R(G)$-modules, so $\mu=\mu_{R(G)}(R^-(\hat G))$, and $\alpha$ is computed from the dimensions of $R^-(\hat G)$.

*Lifting.* For simply connected $G$, $\tau$ lifts. For $Sp(q)Sp(1)$ (and its subgroup $Sp(q)U(1)$), consider the path $\theta\mapsto(e^{i\theta}I_q,e^{i\theta})$, $\theta\in[0,\pi]$, from $(1,1)$ to $(-1,-1)$ in $Sp(q)\times Sp(1)$. It acts on $\mathbb{H}^q$ by $v\mapsto e^{i\theta}ve^{-i\theta}$. This fixes the $\mathbb{C}$-part of each coordinate and rotates the $\mathbb{C}j$-part by $2\theta$. Its image in $SO(4q)$ is therefore a loop representing $q$ times the generator of $\pi_1SO(4q)$. So the lift of $(-1,-1)$ to $Spin(4q)$ is $(-1)^q$, as in [1, Lemma 2]. Hence $\tau$ lifts iff $q$ is even. If $q$ is odd, $\hat G=Sp(q)\times Sp(1)$ (resp. $Sp(q)\times U(1)$) with $\varepsilon=(-1,-1)$.

For $Spin^K(2m)=Spin(2m)\times_{\mathbb{Z}_2}K$ ($K=U(1),Sp(1),Spin(r)$), the map $(s,k)\mapsto([s,k],s)$ is an injective homomorphism $Spin(2m)\times K\to\hat G$ between double covers of $Spin^K(2m)$. It is therefore an isomorphism, with $\varepsilon=(-1,-1)$. For $U(m)$, $\hat U(m)=\{(A,\lambda):\det A=\lambda^2\}$, which carries the one-dimensional odd character $\kappa=\lambda$.

*$\mu=1$ rows.* If $\tau$ lifts, $R^-(\hat G)=R(G)\,\mathrm{sgn}$ is free of rank one. If $R^-(\hat G)$ contains a one-dimensional character $\chi$ ($z$, or $\kappa$), then $\chi$ is a unit and $R^-=\chi R^+$. Either way $R(G,H)$ is principal, generated by $\delta\,\mathrm{sgn}$ or $\delta\chi$.

*Other rows.* We use the polynomial presentations [9, VI.6]:

* $R(Spin(2m))=\mathbb{Z}[\Lambda^1,\dots,\Lambda^{m-2},\Sigma^+,\Sigma^-]$;
* $R(Spin(2k+1))=\mathbb{Z}[\Lambda^1,\dots,\Lambda^{k-1},\Delta]$;
* $R(Sp(q))=\mathbb{Z}[\Lambda^1,\dots,\Lambda^q]$;
* $R(Sp(1))=\mathbb{Z}[\rho]$,

together with $R(K_1\times K_2)=R(K_1)\otimes R(K_2)$. The parity of $\varepsilon$ is as follows. $\Sigma^\pm$, $\Delta$, $\Delta^\pm$ and $\rho$ are odd and $\Lambda^j$ of $SO$ is even. For $Sp(q)\times Sp(1)$, $\Lambda^j$ has parity $j$ and $\rho$ is odd. Counting odd variables and applying Lemma 4.1 gives $\mu$. For $Spin(4)=Sp(1)\times Sp(1)$, the two odd variables are the two standard representations, so $\mu=4$ in the row $r=4$.

*$\alpha$.* An irreducible representation of a product is an outer tensor product. Since $\varepsilon$ is the product of the central elements of the factors, exactly one factor is odd in each odd irreducible representation. Lemma 4.2 then shows that the dimensions are divisible by $2^{m-1}$ (an odd $Spin(2m)$-factor), by $2^{\lfloor(r-1)/2\rfloor}$ (an odd $Spin(r)$-factor), or by $2$ (an odd $Sp$-factor). The values are attained by $\Sigma^+$, $\Delta_r$ or $\Delta_r^+$, and $\rho$. This gives all $\alpha$ entries.

*Explicit generators.* The formulas for $U(m)$, $SO(2m)$, $Sp(q)Sp(1)$ and the two exceptional groups are identities of virtual characters on maximal tori, verified by exact computation (checks R1–R6 of §7):

* $\delta=\kappa\sum_k(-1)^k\Lambda^k(\mathbb{C}^m)^*$ on $\hat U(m)$;
* $\delta^2=(-1)^m\sum_k(-1)^k\Lambda^k$ and $\delta\cdot(\Sigma^++\Sigma^-)=\Lambda^m_+-\Lambda^m_-$ for $SO(2m)$. Thus $\delta\Sigma^\pm$ are Bär's half Euler–de Rham classes.
* Bär's formula (6) for $q\le6$.
* For $Spin(7)\subset SO(8)$ via $\Delta_8$: $\{\Sigma^+,\Sigma^-\}=\{1+V_7,\Delta_8\}$. For $Spin(9)\subset SO(16)$ via $\Delta_{16}$: $\{\Sigma^+,\Sigma^-\}=\{S^2_0V_9+\Lambda^3V_9,\ V_9\otimes\Delta_{16}-\Delta_{16}\}$, with dimensions $44+84$ and $128$.

The exceptional cases can also be checked by hand from the branching rules, which are themselves verified in R5b and R6d:

* For $Spin(9)\to Spin(7)$ (isotropy of $S^{15}$): $\Lambda^1V_9\mapsto1+\Delta_8$, $\Delta_{16}\mapsto1+V_7+\Delta_8$, $\Lambda^2V_9\mapsto\Delta_8+V_7+\Lambda^2V_7$. So $\mathbb{Z}[\Lambda^1,\Lambda^2,\Delta_{16}]\to R(Spin(7))$ is an isomorphism, the kernel is generated by one element that is monic of degree one in $\Lambda^3V_9$, and $\delta_{Spin(9)}=\Lambda^3V_9+(\Lambda^1V_9)^2-\Lambda^2V_9-1-\Lambda^1V_9\cdot\Delta_{16}+\Delta_{16}$ is such an element.
* Similarly for $Spin(7)\to G_2$: $\Delta_8\mapsto1+V_7$ and $\Lambda^2V_7\mapsto V_7+\mathfrak g_2$. $\square$

**Remarks 4.3.**

1. Lemma 4.1 shows that Bär's $(q+3)/2$ fundamental operators for $Sp(q)Sp(1)$ ($q$ odd) cannot be reduced in number. The same holds for his three operators for $Spin^h$ and his two for $SO(2m)$.
2. By Corollary 3.3, the $Spin^r$ integrality theorem obtained from $\delta\Delta_r$ is $\{2^{\lfloor r/2\rfloor}\mathcal M(F)\mathrm{ch}(W)\hat A(X)\}[X]\in\mathbb{Z}$. Here $F$ is the auxiliary $SO(r)$-bundle with $w_2(F)=w_2(X)$ and $\mathcal M$ is Mayer's class; this is Mayer's theorem [13, Satz 3.2]. Only the representation-theoretic statements in the $Spin^r$ rows are new.

---

## 5. Theorem C: the cokernel of the symbol map

Let $X$ be a finite CW complex and $E\to X$ a rank-$2m$ bundle with a transitive $G$-structure $P$. Define $\mathrm{symb}(\kappa\otimes W):=\pi^*W\cdot\mathrm{symb}(\kappa)$ as in [1, §I.2].

**Theorem C.1.** Let $N_i(X)=\#\{k\equiv i \ (2):\ X \text{ has } k\text{-cells}\}$. Then
$$2^{\alpha N_i(X)}\cdot K^i(DE,SE)\subset \mathrm{im}(\mathrm{symb}).$$

*Proof.* By Theorem A and the definition of $\alpha$, choose $V\in R^-(\hat G)$ (virtual) with $\dim V=2^\alpha$, and put $\kappa=\delta V\in R(G,H)$, $s=\mathrm{symb}(\kappa)\in K^0(DE,SE)$. For subcomplexes $B\subset A\subset X$, let
$$h^i(A,B)=K^i(A,B),\qquad h'^i(A,B)=K^i(DE_A,\ SE_A\cup DE_B),$$
and let $\Phi(w)=\pi^*w\cdot s$. Here $\pi^*\colon K^i(A,B)\to K^i(DE_A,DE_B)$, and the product with $s$ lands in $h'^i(A,B)$. Since $\Phi$ is multiplication by a fixed class, it is natural and commutes, up to sign, with the coboundaries of the long exact sequences of pairs. Its image is contained in $\mathrm{im}(\mathrm{symb})$.

*Relative terms.* For the pair $(X^k,X^{k-1})$ of skeleta, the characteristic maps give relative homeomorphisms
$$\textstyle\coprod(D^k,S^{k-1})\to(X^k,X^{k-1}),\qquad \coprod(D^k\times D^{2m},\ D^k\times S^{2m-1}\cup S^{k-1}\times D^{2m})\to(DE_{X^k},\ SE_{X^k}\cup DE_{X^{k-1}})$$
(pull back $E$, which is trivial over a disc). So $h^i(X^k,X^{k-1})=\bigoplus\tilde K^i(S^k)$ and $h'^i=\bigoplus\tilde K^i(S^k\wedge S^{2m})$. Over a point, $s$ restricts to $\dim V\cdot\mathrm{symb}(\delta)=\pm2^\alpha b$, where $b$ is the Bott generator ([5]; [1, proof of Thm. 4]). By Bott periodicity, $\Phi$ on relative terms is $2^\alpha$ times an isomorphism. In particular it is injective, its cokernel is annihilated by $c_k^{(i)}:=2^\alpha$ if $X$ has $k$-cells and $k\equiv i$, and the cokernel is $0$ otherwise ($\tilde K^i(S^k)=0$ for $k\not\equiv i$).

*Induction.* Let $a$ annihilate $\operatorname{coker}\Phi$ on $h^i(X^{k-1})$, and let $y'\in h'^i(X^k)$.

1. Write $a\,r(y')=\Phi(z)$ with $z\in h^i(X^{k-1})$, where $r$ is restriction.
2. Then $\Phi(\partial z)=\pm\partial'\Phi(z)=\pm a\,\partial' r(y')=0$. Since $\Phi$ is injective on $h^{i+1}(X^k,X^{k-1})$, $\partial z=0$, so $z=r(x)$ for some $x\in h^i(X^k)$.
3. Now $r(ay'-\Phi(x))=0$, so $ay'-\Phi(x)=j'(w')$ with $w'\in h'^i(X^k,X^{k-1})$, and $c_k^{(i)}w'=\Phi(w)$.
4. Therefore $c_k^{(i)}a\,y'=\Phi(c_k^{(i)}x+j(w))$.

Starting from $X^{-1}=\emptyset$, the exponent is multiplied by $2^\alpha$ exactly once for each $k\equiv i$ in which there are cells. $\square$

**Theorem C.2 (spin$^c$ case: exact cokernel).** Suppose $E$ admits a spin$^c$ structure $P_c$, with determinant line $L$. Let $Q=P\times_{F(E)}P_c$ be the fibre product over the oriented frame bundle. It is a principal bundle for
$$G^c:=G\times_{SO(2m)}Spin^c(2m)=(\hat G\times U(1))/\langle(\varepsilon,-1)\rangle.$$
For $V\in R^-(\hat G)$, $V\otimes z^{-1}$ is a $G^c$-module; let $V^c:=Q\times_{G^c}(V\otimes z^{-1})$ and let $I_P\subset K^0(X)$ be the ideal generated by all $V^c$. Then
$$\operatorname{coker}\big(\mathrm{symb}\colon R(G,H)\otimes K^i(X)\to K^i(DE,SE)\big)\ \cong\ K^i(X)/I_P\,K^i(X)\qquad(i=0,1).$$
If $V_1,\dots,V_r$ generate $R^-(\hat G)$ over $R(G)$, then $I_P=(V_1^c,\dots,V_r^c)$. For $G=SO(2m)$, $I_P=(S^+,S^-)$, the ideal generated by the half-spinor bundles of $P_c$. This ideal does not depend on the choice of $P_c$.

*Proof.* Represent $\delta V=\Sigma^+V-\Sigma^-V$ by the $G$-modules $\Sigma^\pm\otimes V$ (on which $\varepsilon$ acts trivially). Use the $H$-isomorphism $c(x_0)\otimes1$, which is equivariant because $\hat H$ fixes $x_0$. Over $\xi\in SE$ the induced bundle map is Clifford multiplication $c(\xi)\otimes1$. In terms of $Q$,
$$(\Sigma^\pm\otimes V)(P)=(\Sigma^\pm\otimes z)(Q)\otimes(V\otimes z^{-1})(Q)=S^\pm\otimes V^c,$$
and the map is $c(\xi)\otimes1_{V^c}$. By the independence of the choice of $H$-isomorphism ([1, §I.2]),
$$\mathrm{symb}(\delta V)=\lambda_c\cdot\pi^*[V^c],$$
where $\lambda_c=[c(\xi)\colon S^+\to S^-]$ is the spin$^c$ Thom class. By Theorem A, every element of $R(G,H)\otimes K^i(X)$ is a sum of terms $\delta V\otimes W$, so $\mathrm{im}(\mathrm{symb})=\lambda_c\cdot\pi^*(I_PK^i(X))$. The spin$^c$ Thom isomorphism $K^i(X)\cong K^i(DE,SE)$, $w\mapsto\lambda_c\pi^*w$ [5, 8], gives the claim.

$R(G)$ acts on $R^-(\hat G)$ through $P$-associated bundles, which lie in $K^0(X)$. Hence generators of $R^-$ over $R(G)$ give ideal generators. For $SO(2m)$, $R^-(Spin(2m))$ is generated over $R(SO(2m))$ by $\Sigma^\pm$ (Lemma 4.1), and $\Sigma^\pm\otimes z^{-1}$ gives $S^\pm\otimes L^{-1}$. Since $L^{-1}$ is a unit, $I_P=(S^+,S^-)$. Changing $P_c$ multiplies $S^\pm$ by a common line bundle, which does not change the ideal. $\square$

**Proposition C.3 (examples).**

1. *(Point.)* For any $(G,\tau)$ and $X=\mathrm{pt}$, $\operatorname{coker}=\mathbb{Z}/2^\alpha$.
2. *(Spheres.)* For $G=SO(2m)$, $m\ge2$, and $E=TS^{2m}$, $\operatorname{coker}\cong\mathbb{Z}/2^m$ in degree 0 ($K^1(S^{2m})=0$). For $m=2$ this equals the bound $2^{\alpha N_0}=2^{2}$ of C.1.
3. *(Sharpness for $\alpha=1$.)* For $G=SO(4)$ and $E=\mathcal O(1)\oplus\mathcal O(2)\to\mathbb{C}P^N$, $\operatorname{coker}\cong\mathbb{Z}/2^{N+1}$. This equals the bound $2^{\alpha N_0(\mathbb{C}P^N)}=2^{N+1}$ of C.1.
4. *(Tangent bundles of $\mathbb{C}P^m$.)* For $G=SO(2m)$ and $E=T\mathbb{C}P^m$, the cokernel has the invariant factors of Table 2.

| $m$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| invariant factors | $0$ | $4$ | $2,2,8,8$ | $2,4,8,64$ | $8,32,64,128$ | $8,32,64,128,512$ | $4,4,16,16,64,256,512,1024$ | $4,8,16,64,256,512,1024,16384$ |
| exponent vs. $2^\alpha$ | $1$ vs $1$ | $2^2$ vs $2$ | $2^3$ vs $2^2$ | $2^6$ vs $2^3$ | $2^7$ vs $2^4$ | $2^9$ vs $2^5$ | $2^{10}$ vs $2^6$ | $2^{14}$ vs $2^7$ |

*Table 2.* $\operatorname{coker}(\mathrm{symb})=K^0(\mathbb{C}P^m)/(\Lambda^{\rm ev}T,\Lambda^{\rm odd}T)$ for $G=SO(2m)$, computed exactly (check K3).

*Proof.*

1. $K^0(D^{2m},S^{2m-1})=\mathbb{Z}b$, and the image is $\dim(R^-(\hat G))\,b=2^\alpha\mathbb{Z}b$.
2. $K^0(S^{2m})=\mathbb{Z}\oplus\mathbb{Z}\beta$ with $\beta^2=0$, and $\mathrm{ch}$ is injective with $\mathrm{ch}\,\beta$ a generator of $H^{2m}$. By (2.1), $\mathrm{ch}(S^+-S^-)=e(TS^{2m})=2[S^{2m}]^*$. Also $\mathrm{ch}(S^++S^-)=\prod2\cosh(x_j/2)=2^m$, because all Pontryagin classes of the stably trivial bundle $TS^{2m}$ vanish. Hence, up to the sign of $\beta$, $S^\pm=2^{m-1}\pm\beta$. The quotient of $\mathbb{Z}\oplus\mathbb{Z}\beta$ by the ideal generated by $2^{m-1}\pm\beta$ is the quotient by the lattice spanned by $(2^{m-1},1)$, $(0,2)$ and $(0,2^{m-1})$. For $m\ge2$ this is cyclic of order $2^m$, generated by $1$.
3. With $x=[\mathcal O(1)]$ we have $K^0(\mathbb{C}P^N)=\mathbb{Z}[x]/(x-1)^{N+1}$, and $x$ is a unit. For the canonical spin$^c$ structure of the complex bundle $E$, $S=\Lambda^*E$, so $S^+=1+x^3$ and $S^-=x+x^2=x(1+x)$. Since $1+x^3=(1+x)(1-x+x^2)$, $I_P=(1+x)$. Therefore $K^0/I_P=\mathbb{Z}[x]/((x-1)^{N+1},x+1)=\mathbb{Z}/(-2)^{N+1}$. Using $\Lambda^*\bar E$ instead gives an isomorphic quotient (substitute $x\mapsto x^{-1}$).
4. In $K$-theory $T\mathbb{C}P^m=(m+1)x-1$, so $\lambda_t(T)=(1+tx)^{m+1}/(1+t)$. The quotient is computed by Smith normal form over $\mathbb{Z}$ (§7). $\square$

**Corollary C.4.**

1. The exponent of $\operatorname{coker}(\mathrm{symb})$ is not bounded by any function of $(G,\tau)$: for $SO(4)$ it is $2^{N+1}$ on $\mathbb{C}P^N$.
2. The bound of Theorem C.1 is sharp for $\alpha=1$ in all dimensions.
3. Already for tangent bundles the exponent can be much larger than $2^\alpha$; for $T\mathbb{C}P^8$ it is $2^{14}=2^{2\alpha}$.

**Remark C.5.** Theorem C.2 also gives a short proof of Bär's Theorem 4 for spin$^c$ bundles. $I_P$ contains $V^c$ of rank $2^\alpha$, and $V^c=2^\alpha+\nu$ with $\nu$ nilpotent, $\nu^{d+1}=0$ for $\dim X\le 2d+1$. Then
$$(2^\alpha+\nu)\sum_{j=0}^{d}(-\nu)^j2^{\alpha(d-j)}=2^{\alpha(d+1)}\in I_P,$$
which recovers C.1 for $i=0$ in this case. For $SO(2m)$ and a spin$^c$ bundle, $K^0(X)/(S^+,S^-)$ is an invariant of the oriented bundle $E$. It measures, 2-primarily, how far the Euler and signature symbol classes (and their twists) are from generating the symbol group. Compare the mod-2 relation between these two classes in [19].

---

## 6. Corrections to [1]

### 6.1 The Cayley plane computation (Example in [1, §II.3])

Bär's general formula for 16-manifolds,
$$\mathrm{ch}(TX\otimes\mathbb{C})=16+p_1+\tfrac1{12}(p_1^2-2p_2)+\tfrac{1}{2^3 3^2 5}(p_1^3-3p_1p_2+3p_3)+\tfrac{1}{2^6 3^2 5\cdot 7}(p_1^4-4p_1^2p_2+4p_1p_3+2p_2^2-4p_4),$$
is correct (check C1). With $p(\mathbb{C}aP^2)=1+6u+39u^2$ [12], the last term is $(2\cdot36-4\cdot39)u^2/20160=-u^2/240$. So
$$\mathrm{ch}(T\mathbb{C}aP^2\otimes\mathbb{C})=16-u-\tfrac1{240}u^2,$$
whereas [1] prints $+\frac{1}{2^4\cdot3\cdot5}u^2$. Two consistency checks:

* $\hat A(\mathbb{C}aP^2)=1-\frac{u}{240}$ (in degrees $\le 8$; the $\hat A$-genus vanishes). The twisted Dirac index is $\{\mathrm{ch}(T\otimes\mathbb{C})\hat A\}[\mathbb{C}aP^2]=\frac1{240}-\frac1{240}=0$. With the printed sign it would be $1/120$, which is impossible on a spin manifold.
* The signature computed from the same Pontryagin classes is $1$.

With $x=\tfrac12\mathrm{ch}$ and $\lambda^2x=\tfrac12(x^2-\psi^2x)$ ($\psi^2=2^{2k}$ on $H^{4k}$),
$$\lambda^2\big(\tfrac12\mathrm{ch}(T\mathbb{C}aP^2\otimes\mathbb{C})\big)=28+\tfrac38u^2\quad(\text{not }28-\tfrac18u^2),$$
and the coefficient of $u$ still vanishes. The number in Bär's argument is therefore $3/8$. It is still not an integer, so the conclusion that $\mathbb{C}aP^2$ admits no almost quaternionic structure is unaffected (checks C2–C7). The printed $-1/8$ follows from the printed sign, so the error is a single sign slip.

### 6.2 Table 3 and Theorem 10 of [1]

In [1, Thm. 8] the relevant group is the preimage $G$ of $G_{TX}\times G_\nu$ in $Spin(n+k)$, which is $(\hat G_{TX}\times\hat G_\nu)/\langle(-1,-1)\rangle$, where $\hat G_{TX}=\pi_1^{-1}(G_{TX})\subset Spin(n)$. Table 3 lists elements $\sigma\in R(\hat G_{TX},\hat H_{TX})$ on which $-1\in Spin(n)$ acts by $-1$, to be paired with $V\in R(\hat G_\nu)$ on which $-1$ also acts by $-1$.

**Proposition 6.1.** Let $q$ be even.

1. $\hat G_{TX}=\pi_1^{-1}(Sp(q)Sp(1))=\tilde\tau(Sp(q)Sp(1))\times\{\pm1\}$. Its representations on which $-1$ acts by $-1$ are $R(Sp(q)Sp(1))\cdot\mathrm{sgn}$. In particular $(\Sigma^+-\Sigma^-)\rho$ and $(\Sigma^+-\Sigma^-)\Lambda^{j,0}$ ($j$ odd) are not elements of $R(\hat G_{TX})$: they are representations of $Sp(q)\times Sp(1)$ on which $(-1,-1)$ acts by $-1$, and $(-1,-1)$ maps to $+1\in Spin(4q)$. The same holds for $(\Sigma^+-\Sigma^-)z$ in the row $Sp(q)U(1)$, $q$ even.
2. [1, Thm. 10] is false. Let $X=Gr_2(\mathbb{C}^4)=SU(4)/S(U(2)\times U(2))$ with its quaternion-Kähler, hence almost quaternionic, structure ($q=2$). Here $T\otimes\mathbb{C}=\rho\otimes H$ with $\rho=S\otimes\det S^{-1/2}$ and $H=Q\otimes\det S^{-1/2}\oplus Q^*\otimes\det S^{1/2}$ formally, and $E=\mathfrak{su}(S)$, $p_1(E)=(a-b)^2$, where $a,b$ are the Chern roots of $S$. $X$ is spin ($c_1=4x$), so $X\subset Y:=X\times\mathbb{R}^2$ is an immersion into a spin manifold with trivial complex normal bundle ($l=1$, $c_1(\nu)=0$). The two expressions of [1, Thm. 10] are
$$2\{\cosh(\sqrt{p_1(E)}/2)\hat A(X)\}[X]=\tfrac{3}{32},\qquad \Big\{\lambda^1\Big(\tfrac{\mathrm{ch}(TX\otimes\mathbb{C})}{2\cosh(\sqrt{p_1(E)}/2)}\Big)\hat A(X)\Big\}[X]=-\tfrac{5}{16},$$
and neither is an integer. For $Gr_2(\mathbb{C}^6)$ ($q=4$) the first expression equals $5/8192$.
3. (Corrected statements.) For $q$ odd, $\hat G_{TX}=Sp(q)\times Sp(1)$ with $-1=(-1,-1)$. Bär's rows "$(\Sigma^+-\Sigma^-)\rho$" and "$(\Sigma^+-\Sigma^-)\Lambda^{j,0}$, $j$ odd" are even. They give valid integrality statements when paired with $V\in R(G_\nu)$, i.e. with $\varepsilon_\nu$ acting trivially; these are [1, Thm. 6] twisted by genuine bundles built from $\nu$. Bär's rows for "$q$ odd" are correct as stated. For $q$ even, $\sigma$ must be $(\Sigma^+-\Sigma^-)\cdot W$ with $W\in R(Sp(q)Sp(1))$. In particular, for $G_\nu=U(l)$ the only statements produced by the method are the spin$^c$ statements $\{e^{c_1(\nu)/2}\mathrm{ch}(W)\hat A\}[X]\in\mathbb{Z}$ (both parities; for $q$ odd use $w_2(X)=w_2(\nu)$) and, for $q$ odd, [1, Thm. 6].

*Proof.*

1. The first statement follows from the lifting computation in the proof of Theorem B. A lift $\tilde\tau$ exists, so the preimage splits.
2. The characteristic numbers are computed by Atiyah–Bott localisation on $Gr_2(\mathbb{C}^4)$ with respect to the maximal torus of $U(4)$, in exact rational arithmetic. The result is checked to be independent of the chosen torus weights (two different weight vectors give the same value). As sanity checks, the same code gives $\hat A=0$, signature $2$, Euler characteristic $6$, and integers for all genuine twists ($S$, $\rho\otimes\rho$, $\Lambda^2H$, $T\otimes\mathbb{C}$). For $Gr_2(\mathbb{C}^5)$ ($q=3$) it confirms the integrality asserted in [1, Thm. 6]. See checks G1–G6.
3. Apply Corollary 3.3 to the transitive group $G$ acting on $\mathbb{R}^n$ through $G_{TX}$. Then $\hat G\cong\hat G_{TX}\times\hat G_\nu$ (as in Theorem B), with $\varepsilon=(-1,-1)$. So $R^-(\hat G)$ consists of the products in which exactly one factor is odd, and the statements follow by listing parities. $\square$

**Remark 6.2.** Theorem 10 is the only place in [1] where the parity issue changes a stated theorem. The rows of Table 3 for $SO(n)$, $U(m)$ and the $q$-odd rows are consistent with Corollary 3.3. Theorems 6 and 7 and Lemma 2 are correct as stated. Theorem 7 is a special case of the Atiyah–Hirzebruch integrality for spin manifolds, because $\Lambda^{j,0}$ ($j$ even) is a genuine bundle.

---

## 7. Computational verification

The supplement contains `verify.py`, which runs 106 checks in about 2 seconds using only Python 3 and `sympy`. All arithmetic is exact (integers, `fractions.Fraction`, sympy rationals). Its full output is in `verify_output.txt`: 106/106 PASS.

* **R1–R6 (characters on maximal tori; module `code/reps.py`).**
  * Formula (6) of [1] and the parity of $\delta$, for $q=1,\dots,6$.
  * Vanishing of $\delta$ on isotropy tori.
  * $\delta^2=\pm$ Euler and $\delta(\Sigma^++\Sigma^-)=$ signature character, for $SO(2m)$, $m\le6$.
  * $\delta=\kappa\,\lambda_{-1}$ for $\hat U(m)$, $m\le5$.
  * $Spin(7)$: half-spin decomposition, generator, and restriction to $G_2$.
  * $Spin(9)$: half-spin decomposition into $44+84$ and $128$, the explicit generator, restriction to the isotropy $Spin(7)$, and the branching identities used in §4.
* **A1–A4 (`code/weyl.py`).** $\alpha$ is computed independently, as $v_2$ of the gcd of the Weyl dimensions of odd irreducible representations of $\hat G$ with bounded highest weights, for $SO(2m)$, $Spin^h(2m)$, $Sp(q)Sp(1)$ ($q$ odd) and $Spin^r(2m)$ ($m\le4$, $3\le r\le8$). The results agree with Table 1.
* **C1–C7 (`code/charnum.py`).** Characteristic classes are computed from Pontryagin classes via Newton's identities. The checks cover Bär's expansion of $\mathrm{ch}(TX\otimes\mathbb{C})$ for 16-manifolds and all Cayley-plane numbers of §6.1, including the demonstration that the printed sign gives the non-integral twisted Dirac index $1/120$.
* **G1–G6 (`code/localization.py`).** Exact Atiyah–Bott localisation on $Gr_2(\mathbb{C}^{q+2})$, $q=2,3,4$: the sanity checks and the counterexamples of §6.2.
* **K1–K5 (`code/kcoker.py`).** Cokernels of $\mathrm{symb}$ via an integer Smith normal form: for a point, $TS^{2m}$ ($m\le7$), $T\mathbb{C}P^m$ ($m\le 8$, Table 2) and $\mathcal O(1)\oplus\mathcal O(2)\to\mathbb{C}P^N$ ($N\le14$).

Everything that is computed rather than proved by hand is an exact identity of finite objects: Laurent polynomials, rational numbers, or integer matrices. The computations therefore form part of the proofs of Theorem B (the explicit formulas), Proposition C.3(4) and Proposition 6.1(2).

---

## 8. Limitations, scope, and record of the literature search

**Limitations.**

1. Theorem A rests on the equivariant Thom isomorphism (Fact 3.1), quoted from [4, 5] rather than reproved. The reduction from Atiyah's $8\ell$-dimensional statement to arbitrary even dimension is only sketched.
2. Theorem C.2 requires a spin$^c$ structure on $E$. In the non-spin$^c$ case (e.g. $Spin^h$- or $Sp(q)Sp(1)$-structures with $q$ odd on non-spin$^c$ manifolds), the cokernel is a quotient of a twisted $K$-group, and we have only the bound C.1.
3. We do not know the optimal general bound for the exponent when $\alpha\ge2$. C.3(2) shows that for $\alpha\ge2$ the bound C.1 is not always attained.
4. We have not carried out Bär's suggested programme of non-immersion results for homogeneous spaces. As explained in §6.2, once the parity constraint is respected, the integrality theorems available from [1, Thm. 8] for immersions into spin manifolds reduce to Mayer's theorem twisted by genuine bundles, plus spin$^c$/spin$^h$ statements independent of the immersion. We therefore did not expect improvements on known immersion results from this method and did not pursue it.
5. KO-theoretic refinements for spin$^h$ manifolds are due to J. Hu [16]; we do not reproduce them.
6. Our claim of novelty is limited to the formulations and results stated as Theorems A, B, C and Proposition 6.1, within the search described below.

**Literature search (what was searched and found).** We searched the web, arXiv listings and GitHub for: the publication data of [1] and its citations; spin$^h$ index theory and integrality; generalised spin$^r$/spin$^k$ structures; non-existence of almost quaternionic structures (compact rank one symmetric spaces, the Cayley plane, $\mathbb{C}P^n$, eight-manifolds); equivariant (twisted) Thom isomorphisms and kernels of restriction maps of representation rings; 2-primary properties of the $K$-theoretic Euler and signature classes; and code repositories for these computations. Findings:

* [1] is Math. Nachr. 201 (1999), 7–35, doi:10.1002/mana.1999900001. The 1995 preprint is available from the author's homepage. Neither the publisher's metadata we could reach nor the author's publication list gives an arXiv identifier, and our searches found none. We believe there is no arXiv version.
* Spin$^h$: Albanese–Milivojević [14], Lawson's survey [15], and Hu [16], which contains the KO/KSp-refinements of the spin$^h$ integrality. Nagase [20] is the early spin$^q$ work.
* Almost quaternionic non-existence on CROSSes: Goertsches–Konstantis–Loiudice–Solomadin [17]. They do not cite [1], and their Cayley-plane argument uses Chern classes of the twistor horizontal bundle. Eight-manifolds: Čadek–Vanžura [18].
* Twisted equivariant $K$-theory: [23] and related work. We found no statement of Theorem A in the setting of [1].
* $K$-theoretic Euler vs. signature classes mod 2: Davis–Ding [19].
* No code repository addressing these computations was found.
* We could not access the Wiley landing page of [1] (the request failed) or the MathSciNet/zbMATH databases, and so could not search their citation lists exhaustively. Results published only in sources not indexed by the searches above may have been missed.

---

## References

[1] C. Bär, *Elliptic symbols*, Math. Nachr. **201** (1999), 7–35. doi:10.1002/mana.1999900001 (https://doi.org/10.1002/mana.1999900001). Preprint version dated December 1995: https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-Geometrie/Dokumente/Publikationen/ellsymb.pdf (no arXiv version found).

[2] C. Bär, *Elliptic operators and representation theory of compact groups*, in: Geometry and Global Analysis (Sendai, 1993), Tohoku Univ., Sendai, 1993, 151–160. https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-Geometrie/Dokumente/Publikationen/japan.pdf

[3] C. Bär, *Elliptische Operatoren und Darstellungstheorie kompakter Gruppen*, Bonner Math. Schriften **248** (1993).

[4] M. F. Atiyah, *Bott periodicity and the index of elliptic operators*, Quart. J. Math. Oxford Ser. (2) **19** (1968), 113–140. doi:10.1093/qmath/19.1.113

[5] M. F. Atiyah, R. Bott, A. Shapiro, *Clifford modules*, Topology **3** (1964), suppl. 1, 3–38. doi:10.1016/0040-9383(64)90003-5

[6] M. F. Atiyah, I. M. Singer, *The index of elliptic operators III*, Ann. of Math. **87** (1968), 546–604. doi:10.2307/1970717

[7] G. Segal, *Equivariant K-theory*, Publ. Math. IHÉS **34** (1968), 129–151. doi:10.1007/BF02684593

[8] M. Karoubi, *K-Theory. An Introduction*, Grundlehren der math. Wiss. 226, Springer, Berlin, 1978. doi:10.1007/978-3-540-79890-3

[9] T. Bröcker, T. tom Dieck, *Representations of Compact Lie Groups*, Graduate Texts in Math. 98, Springer, New York, 1985. doi:10.1007/978-3-662-12918-0

[10] D. Montgomery, H. Samelson, *Transformation groups of spheres*, Ann. of Math. **44** (1943), 454–470. doi:10.2307/1968975

[11] A. Borel, *Some remarks about Lie groups transitive on spheres and tori*, Bull. Amer. Math. Soc. **55** (1949), 580–587. doi:10.1090/S0002-9904-1949-09251-0

[12] A. Borel, F. Hirzebruch, *Characteristic classes and homogeneous spaces I*, Amer. J. Math. **80** (1958), 458–538. doi:10.2307/2372795

[13] K. H. Mayer, *Elliptische Differentialoperatoren und Ganzzahligkeitssätze für charakteristische Zahlen*, Topology **4** (1965), 295–313.

[14] M. Albanese, A. Milivojević, *Spin$^h$ and further generalisations of spin*, J. Geom. Phys. (2023), article 104709. doi:10.1016/j.geomphys.2022.104709; arXiv:2008.04934 (https://arxiv.org/abs/2008.04934).

[15] H. B. Lawson, *Spin$^h$ manifolds*, SIGMA **19** (2023), 012. doi:10.3842/SIGMA.2023.012; arXiv:2301.09683 (https://arxiv.org/abs/2301.09683).

[16] J. Hu, *Invariants of real vector bundles*, arXiv:2310.05061 (https://arxiv.org/abs/2310.05061).

[17] O. Goertsches, P. Konstantis, E. Loiudice, G. Solomadin, *Almost quaternionic structures on compact rank one symmetric spaces*, arXiv:2606.12659 (2026) (https://arxiv.org/abs/2606.12659).

[18] M. Čadek, J. Vanžura, *Almost quaternionic structures on eight-manifolds*, Osaka J. Math. **35** (1998), 165–190. https://ir.library.osaka-u.ac.jp/repo/ouka/all/4891/ojm35_01_08.pdf

[19] J. F. Davis, P. Ding, *Mod-2 equivalence of the K-theoretic Euler and signature classes*, arXiv:0804.0927 (https://arxiv.org/abs/0804.0927).

[20] M. Nagase, *Spin$^q$ structures*, J. Math. Soc. Japan **47** (1995), 93–119. doi:10.2969/jmsj/04710093

[21] S. Salamon, *Quaternionic Kähler manifolds*, Invent. Math. **67** (1982), 143–171. doi:10.1007/BF01393378

[22] R. Steinberg, *On a theorem of Pittie*, Topology **14** (1975), 173–177. doi:10.1016/0040-9383(75)90025-7

[23] D. S. Freed, M. J. Hopkins, C. Teleman, *Loop groups and twisted K-theory I*, J. Topology **4** (2011), 737–798. doi:10.1112/jtopol/jtr019; arXiv:0711.1906 (https://arxiv.org/abs/0711.1906).

[24] H. B. Lawson, M.-L. Michelsohn, *Spin Geometry*, Princeton Math. Series 38, Princeton University Press, 1989.

[25] A. D. K. Beckett, *Notes on generalised spin structures*, arXiv:2511.03627 (https://arxiv.org/abs/2511.03627).
