# The Hodge conjecture for hyper-Kähler varieties of K3^[n]-type with complex multiplication, and with trivial endomorphism field below a determinant bound

## 1. Introduction

### 1.1 Statements

Throughout, $X$ is a smooth projective hyper-Kähler (irreducible holomorphic symplectic) variety deformation equivalent to the Hilbert scheme $S^{[n]}$ of a K3 surface, with $n\ge2$. Let $T(X)\subset H^2(X,\mathbb Q)$ be its transcendental part, the orthogonal complement of $\mathrm{NS}(X)_\mathbb Q$ for the Beauville–Bogomolov–Fujiki (BBF) form $q$. It is an irreducible Hodge structure of K3 type. Put
$$r=\dim_\mathbb Q T(X)=23-\rho(X),\qquad E(X)=\mathrm{End}_{\mathrm{Hdg}}(T(X)).$$
By Zarhin [20], $E(X)$ is either a totally real field or a CM field.

**Theorem A ($E=\mathbb Q$).** Assume $E(X)=\mathbb Q$. Every Hodge class $\alpha\in H^{2p}(X,\mathbb Q)$ with $\min(p,2n-p)<\tfrac12 r(r+1)$ is algebraic. In particular, the Hodge conjecture holds for $X$ if $r(r+1)>2n$.

**Theorem B ($E$ CM).** Assume $E(X)$ is a CM field. Then the Hodge conjecture holds for every power $X^m$. More generally, it holds for $X_1\times\dots\times X_m$ whenever each $X_i$ is of $\mathrm{K3}^{[n]}$-type and $H^2(X_i,\mathbb Q)$ is Hodge isometric to $H^2(X,\mathbb Q)$.

For powers in the case $E(X)=\mathbb Q$, let $c_{n,m}(r)$ be the sum of the $r$ smallest elements of the multiset $\{1^m,2^m,\dots,(n-1)^m\}$, which consists of $m$ copies of each integer $1\le j\le n-1$. Set $c_{n,m}(r)=\infty$ if the multiset has fewer than $r$ elements. Writing $r=mq+s$ with $0\le s<m$, one has $c_{n,m}(r)=mq(q+1)/2+s(q+1)$ when the value is finite.

**Theorem C (powers, $E=\mathbb Q$).** Assume $E(X)=\mathbb Q$ and let $X_1,\dots,X_m$ be of $\mathrm{K3}^{[n]}$-type with $H^2(X_i,\mathbb Q)$ Hodge isometric to $H^2(X,\mathbb Q)$ for every $i$ (for instance $X_i=X$). Every Hodge class of degree $2p$ on $\prod_iX_i$ with $\min(p,2nm-p)<c_{n,m}(r)$ is algebraic. In particular the Hodge conjecture holds for $\prod_iX_i$, e.g. for $X^m$, if $c_{n,m}(r)>nm$.

**Corollary D.** 
1. Let $2\le n\le5$. The Hodge conjecture holds for every projective $X$ of $\mathrm{K3}^{[n]}$-type with $E(X)=\mathbb Q$ or $E(X)$ CM, and for all powers in the CM case. Combined with [6, Thm K(i)], the only projective $X$ of $\mathrm{K3}^{[n]}$-type ($n\le5$) not covered by these results have $E(X)$ totally real of degree $\ge2$. These have $r\ge6$, and when $r=6$ their $T(X)$ has rational Witt index $1$.
2. Let $n\le252$. The Hodge conjecture holds for every projective $X$ of $\mathrm{K3}^{[n]}$-type with $\rho(X)=1$ and $E(X)=\mathbb Q$. This includes a very general point of every irreducible component of the moduli space of polarized varieties of $\mathrm{K3}^{[n]}$-type.
3. For $X$ as in (2): $\mathrm{HC}(X^2)$ for $n\le65$, $\mathrm{HC}(X^3)$ for $n\le30$, $\mathrm{HC}(X^4)$ for $n\le17$, $\mathrm{HC}(X^5)$ for $n\le11$. For $n=2$, $\mathrm{HC}(X^m)$ for every $m\le21$.

### 1.2 Relation to previous work

The main construction behind Theorems A–C uses geometric input due to Markman, Charles–Markman and Floccari–Fu:
- Markman's deformation of the sheaf $\mathcal E_1$ and its class $\kappa(\mathcal E_1)$ to every variety of $\mathrm{K3}^{[n]}$-type [14], [4, Thm 4.1].
- The standard conjectures for $X$ [4].
- The algebraicity of rational Hodge isometries [15].
- Floccari–Fu's theorem that $X$ is motivated by $h^2(X)$ [5, Thm 4.2].

[5] do not draw consequences of their Theorem 4.2 for the Hodge conjecture on $\mathrm{K3}^{[n]}$-type varieties. They note after the theorem [5, §4] that motivation by the Kuga–Satake variety remains out of reach for this deformation type. [6, Thm K(i)] gives a general criterion: the Hodge conjecture for all powers of $X$ when $T(X)$ embeds into $(U^{\oplus3}\oplus\langle-a\rangle)_\mathbb Q$ for a positive integer $a$, which forces $r\le6$. Moduli spaces $M_H(v)$ of sheaves on a projective K3 surface $S$ reduce to powers of $S$ [1]. A variety with $\rho(X)=1$ is not birational to such a moduli space. Indeed $\mathrm{NS}(M_H(v))_\mathbb Q\cong v^\perp\cap\widetilde H^{1,1}(S,\mathbb Q)$ by Mukai's isometry [4, (3.2)] has rank $\rho(S)+1\ge2$, and birational hyper-Kähler manifolds have Hodge isometric $H^2$ [9]. So Corollary D(2) concerns varieties outside both earlier criteria.

Our contribution is the following observation. Once the structure of the proof of [5, Thm 4.2] is written in terms of symmetric powers of "levels" of the transcendental motive, classical invariant theory for the Hodge group finishes the argument:
- For CM fields, the unitary Hodge group has no invariants beyond contractions, and Markman's theorem makes the $E$-action algebraic.
- For $E=\mathbb Q$, the only invariants beyond contractions are determinants of $\mathrm{SO}(T)$. They need $r$ distinct levels. On a single factor this costs cohomological degree at least $r(r+1)$, and on an $m$-fold product at least $2c_{n,m}(r)$.

For K3 surfaces the corresponding statements are known: HC for all powers in the CM case is due to Ramón-Marí, see Varesco [17, Thm 2.2, Cor 2.3] (and [19, Rem 2.10] for the square); for $E=\mathbb Q$, $S^m$ with $m<r$ follows from Buskin's theorem [2] and Zarhin's description of the Hodge group by the same invariant theory. Our theorems are the $\mathrm{K3}^{[n]}$ analogues. In our searches (arXiv, rStation) we did not find Theorems A–C stated. This is a qualified report, not a priority claim.

**Bearing on the Hodge conjecture.** The theorems give the Hodge conjecture in the following cases; the first is outside the earlier criteria discussed above, and the others are outside them in general:
- the very general polarized member of the $\mathrm{K3}^{[n]}$ deformation type, in every dimension $4\le2n\le504$, and explicit ranges of its powers;
- every projective member of these types with CM endomorphisms, in all dimensions and with all powers;
- for $n\le5$, all cases with $E=\mathbb Q$ or $E$ CM.

What remains for these varieties is of two separate kinds. First, real multiplication: the algebraicity of the action of a totally real $E\neq\mathbb Q$ on $t(X)$, and in addition $E$-linear determinant tensors. Second, for $E=\mathbb Q$ and $r(r+1)\le2n$, possible contributions of $\mathrm{SO}(T)$-determinant tensors, which our argument does not exclude. Both are analogous to the open problems for K3 surfaces: real multiplication, and the class $\wedge^rT(S)\subset H^{2r}(S^r)$.

### 1.3 Conventions

Motives are homological motives with $\mathbb Q$-coefficients for Betti cohomology. Correspondences act by $\Gamma_*(x)=\mathrm{pr}_{2*}(\mathrm{pr}_1^*x\cdot\Gamma)$. $\mathbb 1(-j)$ denotes the Tate motive with realization $\mathbb Q(-j)$, and $R$ the Betti realization, which is faithful on homological motives. A Hodge class of a motive $N$ in weight $2w$ is a morphism of Hodge structures $\mathbb Q(-w)\to R(N)$. It is algebraic if it is $R(\varphi)$ for some $\varphi\in\mathrm{Hom}(\mathbb 1(-w),N)$. For $N=h^{2w}(Y)$ this is the usual notion.

## 2. Inputs and preliminary lemmas

### 2.1 Standard conjectures and semisimplicity

By Charles–Markman [4, Thm 1.1, Cor 1.2], $X$ satisfies the Lefschetz standard conjecture $B(X)$. Kleiman [11] shows that $B$ is stable under products and implies the algebraicity of Künneth projectors. In characteristic zero it also implies that homological and numerical equivalence agree (Lieberman; see [11]). So, by Jannsen [10], the tensor category $\langle h(X)\rangle$ of homological motives generated by $h(X)$ (and Tate motives) is abelian and semisimple, and the same holds for products of varieties of $\mathrm{K3}^{[n]}$-type. This is the setting of [5, §3], [6, §13]. We have $h(X)=\bigoplus_jh^{2j}(X)$ with $R(h^{2j}(X))=H^{2j}(X,\mathbb Q)$. Fix an ample class $h$. The algebraic inverse of hard Lefschetz gives $h^{4n-2j}(X)\cong h^{2j}(X)(-(2n-2j))$.

**Lemma 2.1 (transcendental motive).** There is a direct summand $t=t(X)\subset h^2(X)$ with $R(t)=T(X)$ and $h^2(X)\cong\mathbb 1(-1)^{\oplus\rho}\oplus t$. The motive $t$ is simple, and $\mathrm{End}(t)\subseteq E(X)$. There is a morphism $\lambda:t\otimes t\to\mathbb 1(-2)$ with $R(\lambda)=q|_{T}$. Consequently $t\cong t^\vee(-2)$, and the coevaluation $\mathbb 1(-2)\to t\otimes t$, whose realization is $\omega=\sum_it_i\otimes t_i^*$ ($t_i^*$ the $q$-dual basis), is algebraic.

*Proof.* Polarizing Fujiki's relation $\int_X\alpha^{2n}=c_X\,q(\alpha)^n$ at $\alpha=sh+x$ gives, for $x,y\in H^2$,
$$\ell(x,y):=\int_Xxy\,h^{2n-2}=\frac{c_X}{2n-1}\Bigl(q(x,y)\,q(h)^{n-1}+(2n-2)\,q(x,h)\,q(y,h)\,q(h)^{n-2}\Bigr).$$
Hence $\ell(t,d)=0$ for $t\in T$ and $d\in\mathrm{NS}$, and $\ell|_T=c\,q|_T$ with $c=c_Xq(h)^{n-1}/(2n-1)\neq0$. The form $\ell$ is nondegenerate on $\mathrm{NS}_\mathbb R$ by the Hodge–Riemann relations. Let $d_1,\dots,d_\rho$ be a basis of $\mathrm{NS}(X)_\mathbb Q$ and $d_i'$ the $\ell$-dual basis. The algebraic class
$$\pi_{\mathrm{NS}}=\sum_i(d_i'h^{2n-2})\otimes d_i\ \in H^{4n-2}\otimes H^2\subset H^{4n}(X\times X)$$
acts by $(\pi_{\mathrm{NS}})_*(x)=\sum_i\ell(x,d_i')\,d_i$. On $H^2$ this is the projection onto $\mathrm{NS}$ with kernel $T$, and it vanishes on the other $H^{k}$. So $\pi_t=\pi_2-\pi_{\mathrm{NS}}$, with $\pi_2$ the Künneth projector, is an algebraic projector with image $T$. Put $t=(X,\pi_t)$. Then $h^2=\mathbb 1(-1)^\rho\oplus t$. Faithfulness gives $\mathrm{End}(t)\hookrightarrow\mathrm{End}_\mathrm{Hdg}(T)=E(X)$. A subalgebra of a field has no nontrivial idempotents, so $t$ is indecomposable, hence simple. Let $\lambda$ be the composite
$$t\otimes t\longrightarrow h^4(X)\xrightarrow{\ \cdot h^{2n-2}\ }h^{4n}(X)(2n-2)\cong\mathbb 1(-2),$$
where the first arrow is cup product (the small diagonal) restricted to $t\otimes t$, divided by $c$. Its realization is $q|_T$, which is nondegenerate. So $\lambda$ induces an isomorphism $t\to t^\vee(-2)$ in the rigid category $\langle h(X)\rangle$, and the coevaluation, i.e. the inverse pairing, is algebraic with realization $\omega$. $\square$

### 2.2 The structure from Floccari–Fu's proof

For $j\ge1$, let $A^*_{2j-2}\subset H^*(X,\mathbb Q)$ be the subalgebra generated by $H^{\le2j-2}$, and $Q_{2j}=H^{2j}/A^{2j}_{2j-2}$.

**Proposition 2.2 ([5, proof of Thm 4.2], [4]).** For each $j\ge1$ there is a direct summand $q_{2j}\subset h^{2j}(X)$ whose realization maps isomorphically onto $Q_{2j}$, with:
1. $q_2=h^2(X)$;
2. for $j\ge2$, $q_{2j}$ is isomorphic to a direct summand of $\mathbb 1(-j)\oplus h^2(X)(1-j)$;
3. for $j\ge n$, $q_{2j}$ is isomorphic to a direct summand of $\mathbb 1(-j)$;
4. for every $p\ge0$, $h^{2p}(X)$ is isomorphic to a direct summand of the finite sum
$$N_p=\bigoplus_{(m_j):\ \sum_jjm_j=p}\ \bigotimes_{j=1}^{p}\mathrm{Sym}^{m_j}(q_{2j}).$$

Parts 1, 2 and the tensor-power form of 4 are in [5]. Part 3 combines [5] with [4]. The symmetric-power refinement in 4 is the observation used below.

*Proof.* [5, proof of Thm 4.2] constructs, using semisimplicity, submotives $a_{2i}\subset h(X)$ with realization $A^*_{2i}$, and decompositions $h^{2j}=a^{2j}_{2j-2}\oplus q_{2j}$. Part 1 is immediate. Part 2: by Markman's theorem [14, Thm 1.4], [4, Thm 4.1], [5, Thm 4.10], the parallel transport $\kappa_0$ of $\kappa(\mathcal E_1)$ to $X\times X$ is algebraic. [5, (4.10) and the argument after it, using Prop 4.9 in cohomological degree $2j>2$] show that the correspondence $f_0(\alpha)=\mathrm{pr}_{2*}(\mathrm{pr}_1^*\alpha\cdot\kappa_0\sqrt{\mathrm{td}_{X\times X}})$ induces an epimorphism
$$h^{4n}(X)(2n-j)\oplus h^{4n-2}(X)(2n-1-j)\twoheadrightarrow q_{2j}.$$
Epimorphisms split, and the left side is $\mathbb 1(-j)\oplus h^2(X)(1-j)$ by §2.1.

Part 3: by [4, proof of Cor 6.2], which cites [13, Lemma 10(4)], a moduli space $M$ of sheaves deformation equivalent to $X$ satisfies $H^{2j}(M)=A^{2j}_{2j-2}(M)+\mathbb Q\,c_j(T_M)$ for $j\ge n$. Parallel transport preserves cup products and the Chern classes of the tangent bundle, so the same holds on $X$. Thus $Q_{2j}(X)$ is spanned by the image of the algebraic class $c_j(T_X)$. If $Q_{2j}\neq0$, the composite $\mathbb 1(-j)\xrightarrow{c_j}h^{2j}\to q_{2j}$ has invertible realization, so it is an isomorphism by faithfulness and semisimplicity.

Part 4: [5] show that cup product makes $a_{2i+2}$ a direct summand of $\bigoplus_{r}a_{2i}\otimes q_{2i+2}^{\otimes r}$, where only $r$ with $(2i+2)r\le4n$ contribute. By induction, cup product gives an epimorphism from the finite sum $\bigoplus_{\sum_j jm_j\le2n}\bigotimes_jq_{2j}^{\otimes m_j}$ onto $h(X)$; terms of higher weight have zero cup-product image. By weights, the terms with $\sum jm_j=p$ map onto $h^{2p}$. All cohomology is in even degrees, so cup product is invariant under permutations of the factors within each $q_{2j}^{\otimes m_j}$. Permutations are morphisms in the tensor category, with no Koszul sign in even weights. So the epimorphism factors through the symmetrizer idempotents, i.e. through $N_p$, and it splits. $\square$

**Lemma 2.3.** $q_2\cong\mathbb 1(-1)^\rho\oplus t$. For $2\le j\le n-1$, $q_{2j}\cong\mathbb 1(-j)^{a_j}\oplus t(1-j)^{b_j}$ with $b_j\in\{0,1\}$. For $j\ge n$, $q_{2j}\cong\mathbb 1(-j)^{a_j}$.

*Proof.* Proposition 2.2 and Lemma 2.1. In a semisimple category a direct summand of $\bigoplus S_i^{e_i}$, with $S_i$ simple and pairwise non-isomorphic, is $\bigoplus S_i^{e_i'}$ with $e_i'\le e_i$. Here $t$ is not a Tate motive. $\square$

### 2.3 Hodge groups, invariant theory, and the $E$-action

**Theorem 2.4 (Zarhin [20]).** If $E(X)=\mathbb Q$, the Hodge group of $T(X)$ is $\mathrm{SO}(T,q)$. If $E=E(X)$ is a CM field with maximal totally real subfield $E_0$, it is $\mathrm U_E(T):=\mathrm{Res}_{E_0/\mathbb Q}\mathrm U(T,\phi)$, where $\phi$ is the $E$-hermitian form with $q=\mathrm{tr}_{E/\mathbb Q}\phi$. In both cases $q(ex,y)=q(x,\bar ey)$ for $e\in E$. If $E$ is totally real of degree $\ge2$, then $\dim_ET\ge3$ [18, Lemma 3.2].

The realization of an object of $\langle t,\mathbb 1\rangle$ lies in the tensor category generated by $T$ and $\mathbb Q(1)$. Its Hodge classes of weight $2w$ are the invariants of the Hodge group in the realization twisted by $w$.

**Lemma 2.5 (orthogonal invariants).** Let $V$ be a nondegenerate quadratic space over $\mathbb Q$ of dimension $r$, $k_1,\dots,k_N\ge0$, and $W=\bigotimes_i\mathrm{Sym}^{k_i}(V)$.
(a) $W^{\mathrm O(V)}$ is spanned by pairing monomials: images of $\omega^{\otimes s}$, with $2s=\sum k_i$, under permutations of tensor factors followed by the symmetrization $V^{\otimes2s}\to W$.
(b) If fewer than $r$ of the $k_i$ are positive, then $W^{\mathrm{SO}(V)}=W^{\mathrm O(V)}$.

*Proof.* Identify $V\cong V^\vee$ by the form. Then $W^\vee$ is the space of polynomial functions of multidegree $(k_i)$ in $N$ vector variables. By the first fundamental theorem over $\overline{\mathbb Q}$ (Weyl; [8, §5.2], [16, Ch. 11]), $\mathrm O(V)$-invariant polynomials are generated by the pairings $\langle v_i,v_j\rangle$. This gives (a), since the dual of a monomial in pairings is a pairing monomial. $\mathrm{SO}(V)$-invariants are generated by the pairings and the determinants $\det(v_{i_1},\dots,v_{i_r})$ with $i_1<\dots<i_r$. A determinant is alternating and multilinear in $r$ distinct variables, so it occurs only in multidegrees with at least $r$ positive entries. This gives (b) over $\overline{\mathbb Q}$. All spaces involved are defined over $\mathbb Q$. $\square$

**Lemma 2.6 (unitary invariants).** Let $E$ be a CM field, $V$ a finite-dimensional $E$-vector space with a nondegenerate hermitian form $\phi$, $q=\mathrm{tr}_{E/\mathbb Q}\phi$, and $G=\mathrm U_E(V)$ as in Theorem 2.4. Let $V^{\otimes k}$ denote the tensor power over $\mathbb Q$. Then $(V^{\otimes k})^G=0$ for $k$ odd. For $k$ even, $(V^{\otimes k})^G\otimes\overline{\mathbb Q}$ is spanned by the images of pairing monomials (built from the coevaluation of $q$) under the endomorphisms $e_1\otimes\dots\otimes e_k$, $e_i\in E\otimes\overline{\mathbb Q}$.

*Proof.* Over $\overline{\mathbb Q}$, $V=\bigoplus_{\sigma:E\to\overline{\mathbb Q}}V_\sigma$, the trace form identifies $V_{\bar\sigma}\cong V_\sigma^\vee$, and $\mathrm U_E(V)_{\overline{\mathbb Q}}\cong\prod_{\sigma\in\Phi}\mathrm{GL}(V_\sigma)$ for a CM type $\Phi$. Expand $V^{\otimes k}$ multilinearly into summands $V_{\sigma_1}\otimes\dots\otimes V_{\sigma_k}$. By the first fundamental theorem for $\mathrm{GL}$ [8, §5.2], [16, Ch. 9], the invariants of $\prod_\sigma\mathrm{GL}(V_\sigma)$ in such a summand vanish unless, for each $\sigma\in\Phi$, $V_\sigma$ occurs as often as $V_{\bar\sigma}$ (in particular they vanish for odd $k$). When they do not vanish, they are spanned by the coevaluation tensors of complete pairings of $V_\sigma$-factors with $V_{\bar\sigma}$-factors. A determinant tensor paired with its dual is an alternating sum of these, so no further invariants occur. Such a tensor is the image of a pairing monomial for $q$ under $\pi_{\sigma_1}\otimes\dots\otimes\pi_{\sigma_k}$, where $\pi_\sigma\in E\otimes\overline{\mathbb Q}$ are the idempotents, because $q$ pairs $V_\sigma$ with $V_{\bar\sigma}$ and $V_\sigma$ with $V_\tau$ trivially for $\tau\neq\bar\sigma$. $\square$

**Lemma 2.7 ($E$-action).** If $E(X)$ is CM, then the action of $E$ on $T(X)$ is the realization of an algebra homomorphism $E\to\mathrm{End}(t)$.

*Proof.* Let $u\in E$ with $u\bar u=1$. By Theorem 2.4, $u$ acts on $T$ as a Hodge isometry. Extend it by the identity on $\mathrm{NS}(X)_\mathbb Q$. The result is a rational Hodge isometry of $H^2(X,\mathbb Q)$, which is induced by an algebraic correspondence by Markman [15, Thm 1.1]. Composing with $\pi_t$ gives an endomorphism of $t$ realizing $u$. It remains to see that such $u$ span $E$ over $\mathbb Q$. Let $T^1=\ker(N_{E/E_0})\subset\mathrm{Res}_{E/\mathbb Q}\mathbb G_m$ be the norm-one torus. Its rational points are Zariski dense: the Cayley transform $z\mapsto(1+z)(1-z)^{-1}$ on $\{z\in E:\bar z=-z\}$, with inverse $u\mapsto(u-1)(u+1)^{-1}$, is a birational isomorphism from an affine space onto $T^1$ defined over $\mathbb Q$. Over $\overline{\mathbb Q}$, $E\otimes\overline{\mathbb Q}=\overline{\mathbb Q}^{\mathrm{Hom}(E,\overline{\mathbb Q})}$, and the coordinate functions restrict to the pairwise distinct characters $\chi_\sigma$ of $T^1$ (with $\chi_{\bar\sigma}=\chi_\sigma^{-1}$). Distinct characters are linearly independent, so $T^1(\overline{\mathbb Q})$ spans $E\otimes\overline{\mathbb Q}$. By density so does $T^1(\mathbb Q)$, hence $T^1(\mathbb Q)$ spans $E$. Choose a $\mathbb Q$-basis of $E$ consisting of norm-one elements, lift each to $\mathrm{End}(t)$ as above, and extend linearly. By faithfulness the resulting map $E\to\mathrm{End}(t)$ is a ring homomorphism, since its realization is. With Lemma 2.1 this gives $\mathrm{End}(t)=E$. $\square$

**Lemma 2.8.** Let $N=\bigotimes_i\mathrm{Sym}^{k_i}(t(e_i))$ for integers $e_i$.
(a) Every $\mathrm O(T)$-invariant Hodge class of $N$ is algebraic.
(b) If $E(X)$ is CM, every Hodge class of $N$ is algebraic.

*Proof.* (a) Pairing monomials are realizations of composites of the algebraic coevaluation (Lemma 2.1), permutations and symmetrizers; apply Lemma 2.5(a). (b) Put $K=\sum_ik_i$ and $a=\sum_ik_ie_i$. Then $N$ is the image of a rational symmetrizer idempotent on $t^{\otimes K}(a)$, of weight $2(K-a)$, and the Hodge group acts trivially on Tate twists. So the Hodge classes of $N$ are the image under this idempotent of $(T^{\otimes K})^{\mathrm U_E(T)}$ (Theorem 2.4), which is $0$ for odd $K$. For even $K$, choose a $\mathbb Q$-basis $b_1,\dots,b_d$ of $E$ and expand each $\pi_\sigma$ in it. By Lemma 2.6, every invariant is a $\overline{\mathbb Q}$-linear combination of tensors built from the coevaluation (starting from $\mathbb 1(a-K)$ after twisting), permutations, symmetrizers and the endomorphisms $b_i$, which are algebraic by Lemma 2.7. Let $A_\mathbb Q$ be the $\mathbb Q$-span of the realizations of these algebraic morphisms and $H_N$ the space of Hodge classes. Then $A_\mathbb Q\subseteq H_N$ and $A_\mathbb Q\otimes\overline{\mathbb Q}=H_N\otimes\overline{\mathbb Q}$, so $A_\mathbb Q=H_N$. $\square$

## 3. Proofs of Theorems A and B

### 3.1 Reduction to a sum of symmetric powers of $t$

Let $Y=X_1\times\dots\times X_m$ be as in Theorem B or C ($m=1$, $X_1=X$ for Theorem A). For each $f$ choose, by hypothesis, a rational Hodge isometry $g_f:H^2(X,\mathbb Q)\to H^2(X_f,\mathbb Q)$. By Markman [15, Thm 1.1] there is an algebraic correspondence $\widetilde g_f$ on total cohomology which either restricts to $g_f$ on $H^2$ or is degree reversing; in the latter case $\widetilde g_f\circ(c_2(X)^{n-1}\cup-)$ restricts on $H^2$ to a nonzero rational multiple of $g_f$. After rescaling and composing with the projectors $\pi_t$ we get a morphism $u_f:t(X)\to t(X_f)$ with $R(u_f)=g_f|_T$. It is an isomorphism by faithfulness and semisimplicity, and it preserves the pairings $\lambda$ exactly. In the CM case identify $E(X)\to E(X_f)$ by $e\mapsto g_feg_f^{-1}$; then $u_f\,e=(g_feg_f^{-1})\,u_f$ in $\mathrm{End}$, because this holds after realization. We identify all $t(X_f)$ with $t:=t(X)$ in this way. Then the Hodge group of $\bigoplus_fT(X_f)$ is the diagonal copy of $\mathrm{Hdg}(T)$.

$h(Y)=\bigotimes_fh(X_f)$, and $\langle h(Y)\rangle$ is semisimple (§2.1). By the Künneth formula, Proposition 2.2(4) for each factor, and Lemma 2.3, $h^{2p}(Y)$ is a direct summand of a finite sum $N$ of motives
$$P\otimes\bigotimes_{f=1}^m\bigotimes_{j=1}^{n-1}\mathrm{Sym}^{k_{f,j}}\bigl(t(1-j)\bigr),\qquad P\ \text{a sum of Tate motives},\qquad \sum_{f,j}j\,k_{f,j}\le p. \tag{3.1}$$
Here $k_{f,j}=0$ whenever $b_j=0$. Call the pair $(f,j)$ a *level*, of weight $j$.

Let $\alpha\in H^{2p}(Y,\mathbb Q)$ be a Hodge class. The epimorphism $N\to h^{2p}(Y)$ realizes to a surjective morphism of polarizable Hodge structures. Polarizable Hodge structures form a semisimple category, so $\alpha$ lifts to a Hodge class $\beta$ of $R(N)$. Each summand (3.1) has Hodge classes (Tate classes) $\otimes$ (Hodge classes of the $t$-part), and Tate classes are algebraic. So:

**Lemma 3.1.** $\alpha$ is algebraic if, for every summand (3.1) of $N$, all Hodge classes of $\bigotimes_{f,j}\mathrm{Sym}^{k_{f,j}}(t(1-j))$ are algebraic.

### 3.2 Proof of Theorem B

By Lemma 3.1 and Lemma 2.8(b), every Hodge class on $Y$ is algebraic. $\square$

### 3.3 Proofs of Theorems A and C

Let $E(X)=\mathbb Q$ and consider a summand (3.1) in which $k_{f,j}\ge1$ for at least $r$ distinct levels. The weights of these levels form a sub-multiset of size $r$ of $\{1^m,\dots,(n-1)^m\}$, so
$$p\ \ge\ \sum_{f,j}j\,k_{f,j}\ \ge\ c_{n,m}(r).$$
Hence if $p<c_{n,m}(r)$, every summand has fewer than $r$ positive $k_{f,j}$. By Theorem 2.4 and Lemma 2.5(b), its Hodge classes are $\mathrm O(T)$-invariant, and they are algebraic by Lemma 2.8(a). Lemma 3.1 shows that $\alpha$ is algebraic.

If $p\ge c_{n,m}(r)$ but $2nm-p<c_{n,m}(r)$, then $p>nm$. Let $H=\sum_f\mathrm{pr}_f^*h_f$ be ample. Hard Lefschetz gives $\alpha=H^{2p-2nm}\gamma$ with $\gamma\in H^{2(2nm-p)}(Y,\mathbb Q)$ a Hodge class, since $\cup H^{2p-2nm}$ is an isomorphism of Hodge structures up to twist. By the first case $\gamma$ is algebraic, hence so is $\alpha$. This proves Theorem C. Theorem A is the case $m=1$: $c_{n,1}(r)\ge r(r+1)/2$, with equality if $r\le n-1$ and $c_{n,1}(r)=\infty$ otherwise, so the hypothesis of Theorem A implies that of Theorem C. Finally $\min(p,2n-p)\le n$, which gives the condition $r(r+1)>2n$. $\square$

### 3.4 Proof of Corollary D

(1) A Hodge structure of K3 type of rank $2$ has CM. So $E(X)=\mathbb Q$ forces $r\ge3$, and $r(r+1)\ge12>2n$ for $n\le5$. This gives Theorem A for $E=\mathbb Q$, and Theorem B for $E$ CM. By [6, Thm K(i)], HC holds for all powers when $T(X)$ embeds isometrically into $(U^{\oplus3}\oplus\langle-a\rangle)_\mathbb Q$ for a positive integer $a$. By [12, Prop 3.5, Thm B] this is the case for every $T$ of signature $(2,r-2)$ with $r\le5$, and for $r=6$ exactly when the rational Witt index of $T$ is $2$. If $E$ is totally real of degree $\ge2$, then $\dim_ET\ge3$ [18, Lemma 3.2], so $r\ge6$. In rank six, a rational form of signature $(2,4)$ is isotropic by Meyer's theorem and has Witt index at most $2$ by the signature, so the cases left by [6] have Witt index $1$ (and $E$ real quadratic).

(2) $\rho=1$ means $r=22$, and $22\cdot23=506>2n$ for $n\le252$. Let $\mathcal M$ be an irreducible component of the moduli space of polarized varieties of $\mathrm{K3}^{[n]}$-type of a given polarization type. Its period map is a local isomorphism onto an open subset of the 20-dimensional period domain of $h^\perp$ (local Torelli [9]). The locus where $\rho\ge2$, or where $T$ has a Hodge endomorphism outside $\mathbb Q$, is the union of the Hodge loci of the corresponding classes in $H^2$ and in $\mathrm{End}(H^2)$. By Cattani–Deligne–Kaplan [3] it is a countable union of algebraic subvarieties of $\mathcal M$. Each is proper, because an open subset of the period domain contains periods with $\rho=1$ and Mumford–Tate group $\mathrm{GSO}(h^\perp)$. So a very general point of $\mathcal M$ satisfies $\rho=1$ and $E=\mathbb Q$.

(3) Theorem C with $r=22$. The values $c_{n,m}(22)=253,132,92,72,60$ for $m=1,\dots,5$, valid when finite (for smaller $n$ the cost is infinite), give $n\le252,65,30,17,11$. For $n=2$ there is a single level of weight $1$ per factor, so $c_{2,m}(22)=\infty$ for $m\le21$. $\square$

### 3.5 Example: $n=3$

Let $X$ be a very general polarized variety of $\mathrm{K3}^{[3]}$-type, so $r=22$. By [7, Cor 3.2, Rem 3.3], $H^*(X)=V_{(3)}\oplus V_{(1,1)}$ as a module over the LLV algebra. As a module over $\mathfrak{so}(H^2)$ one has $H^6=\mathrm{Sym}^3H^2\oplus\wedge^2H^2\oplus\mathbb Q$, with the trivial summand in $V_{(1,1)}$. The $\mathrm{SO}(T)$-invariants in $H^6$ are spanned by $h^3$, $h\cdot q_T^{-1}$ and a generator $\Omega$ of the trivial summand. Here $V_{(3)}$ is the subalgebra generated by $H^2$, odd Chern classes vanish, $c_2(T_X)$ is a multiple of $q^{-1}$ for $n=3$ [14, Lemma 1.5], and $c_4,c_6$ lie in $V_{(3)}$ because $V_{(1,1)}\cap H^{8}$ and $V_{(1,1)}\cap H^{12}$ contain no monodromy invariants. So $\Omega$ is not a polynomial in $H^2$ and the Chern classes. By Theorem A it is algebraic. In the notation of Proposition 2.2, $Q_4=H^4/A^4\cong H^2(X)(-1)$ as Hodge structures, $q_4\cong\mathbb 1(-2)\oplus t(-1)$, $q_6=0$ (as $c_3=0$), and $N_3=\mathrm{Sym}^3q_2\oplus q_2\otimes q_4$. Since the image of $\mathrm{Sym}^3q_2$ lies in $V_{(3)}$, the class $\Omega$ is congruent modulo $V_{(3)}\cap H^6$ to the image of a Hodge class of $q_2\otimes q_4$.

## 4. Remarks on the remaining cases

*Remark 4.1 (determinant tensors).* For $E(X)=\mathbb Q$ and $r(r+1)\le2n$, the source $N$ of (3.1) may contain $\mathrm{SO}(T)$-determinant tensors. Our argument does not decide whether these are present, whether their images in $H^*(X)$ are nonzero, or whether such images are independent of the images of pairing invariants. The criterion of Theorem A excludes determinant contributions in the source for the degree reached after the hard Lefschetz reduction; it need not exclude them from the source $N_p$ in the original higher degree. It is a sufficient condition and is not claimed to be sharp. Any nonzero image would be the $\mathrm{K3}^{[n]}$ analogue of the class $\wedge^rT(S)\subset H^{2r}(S^r)$ of a K3 surface with $E(S)=\mathbb Q$, whose algebraicity is open in general.

*Remark 4.2 (real multiplication).* If $E(X)$ is totally real of degree $\ge2$, the Hodge group is $\mathrm{Res}_{E/\mathbb Q}\mathrm{SO}_E(T)$ [20], and two separate problems arise. The first is whether $E$ acts on $t(X)$ by algebraic correspondences. The norm-one self-isometry argument of Lemma 2.7 does not algebraize nontrivial elements of a totally real $E$, since their only isometries of $T$ are $\pm1$. The second is $E$-linear determinant tensors, which appear once $\dim_ET$ distinct levels are available. We make no claim in this case. Corollary D(1) shows that for $n\le5$ this is the only case not covered by the results above. Some of these varieties are covered by other means: [6] covers $r=6$ with Witt index $2$.

*Remark 4.3 (products of different types).* Let $X_i$ be of $\mathrm{K3}^{[n_i]}$-types with $E(X_i)=\mathbb Q$ and $\mathrm{Hdg}\bigl(\bigoplus_iT(X_i)\bigr)=\prod_i\mathrm{SO}(T(X_i))$. Then the invariants factor and the argument applies blockwise. We state this as a hypothesis: pairwise non-similarity of the $T(X_i)$ does not obviously imply it in low ranks.

## 5. Tables

Largest $n$ with $r(r+1)>2n$. For these $n$, Theorem A gives HC for every $X$ of $\mathrm{K3}^{[n]}$-type with $E(X)=\mathbb Q$ and $\dim T(X)=r$. For $r\le5$, and for $r=6$ with Witt index $2$, HC is already known for every $n$ by [6, Thm K(i)].

| $r$ | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 16 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $n_{\max}$ | 5 | 9 | 14 | 20 | 27 | 35 | 54 | 77 | 135 | 209 | 230 | 252 |

Powers of $X$ with $\rho(X)=1$ and $E(X)=\mathbb Q$ (Theorem C):

| $m$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $c_{n,m}(22)$ (for $n$ large) | 253 | 132 | 92 | 72 | 60 |
| HC$(X^m)$ for $n\le$ | 252 | 65 | 30 | 17 | 11 |

For $n=2$: HC$(X^m)$ for all $m\le21$.

## 6. External inputs

| Input | Statement used | Source | Status |
|---|---|---|---|
| Standard conjectures | $B(X)$ for projective $X$ of $\mathrm{K3}^{[n]}$-type | [4, Thm 1.1] | Compos. Math. 2013 |
| $B$ for products; Künneth projectors; $B\Rightarrow D$ | | [11] | published |
| Semisimplicity | numerical motives form a semisimple category | [10] | published |
| Deformation of $\kappa(\mathcal E_1)$ | algebraic on every projective $X$ | [14, Thm 1.4] (arXiv v4 numbering), [4, Thm 4.1], [5, Thm 4.10] | published |
| Structure of $h(X)$ | Prop. 2.2(1),(2),(4): epimorphism onto $q_{2j}$; generation by cup product | [5, Prop 4.9, (4.10), proof of Thm 4.2] | arXiv 2610.31740v2 |
| Vanishing of quotients | $H^{2j}=A^{2j}_{2j-2}+\mathbb Qc_j$ for $j\ge n$ | [4, proof of Cor 6.2], [13, Lemma 10] | published |
| Hodge group | $\mathrm{SO}(T)$ for $E=\mathbb Q$; $\mathrm U_E(T)$ for $E$ CM | [20] | published |
| $\dim_ET\ge3$ for totally real $E\ne\mathbb Q$ | | [18, Lemma 3.2] | published |
| Algebraicity of Hodge loci | | [3] | published |
| First fundamental theorem | $\mathrm O$, $\mathrm{SO}$, $\mathrm{GL}$ | [8, §5.2], [16, Ch. 9, 11] | classical |
| Hodge isometries | rational Hodge isometries of $H^2$ are algebraic for $\mathrm{K3}^{[n]}$-type | [15, Thm 1.1] | arXiv 2204.00516 |
| Kummer-locus criterion | HC for all powers if $T\hookrightarrow(U^{3}\oplus\langle-a\rangle)_\mathbb Q$ | [6, Thm K(i)] | arXiv 2607.07528 |
| Embedding criterion | rank $\le5$ always; rank 6 iff Witt index 2 | [12, Prop 3.5, Thm B] | rStation, accepted |
| Mukai isometry; birational invariance of $H^2$; local Torelli | | [4, (3.2)], [9] | published |
| $c_2\propto q^{-1}$ for $n=3$ | | [14, Lemma 1.5] | published |
| LLV decomposition | $H^*(\mathrm{K3}^{[3]})=V_{(3)}\oplus V_{(1,1)}$ | [7, Cor 3.2, Rem 3.3] | published |

## Reproduction

From the supplement directory run `python3 bounds.py` (Python 3, standard library only). It computes $c_{n,m}(r)$ by direct summation, checks the closed form $mq(q+1)/2+s(q+1)$ against it wherever $c_{n,m}(r)$ is finite ($2\le n<60$, $1\le m\le5$, $3\le r\le22$), and prints the bounds of §5 and Corollary D(3). The proofs use no other computation.

## References

[1] D. Bülles, Motives of moduli spaces on K3 surfaces and of special cubic fourfolds, Manuscripta Math. 161 (2020), https://arxiv.org/abs/1806.08284.
[2] N. Buskin, Every rational Hodge isometry between two K3 surfaces is algebraic, J. reine angew. Math. 755 (2019), https://arxiv.org/abs/1510.02852.
[3] E. Cattani, P. Deligne, A. Kaplan, On the locus of Hodge classes, J. Amer. Math. Soc. 8 (1995).
[4] F. Charles, E. Markman, The standard conjectures for holomorphic symplectic varieties deformation equivalent to Hilbert schemes of K3 surfaces, Compos. Math. 149 (2013), https://arxiv.org/abs/1009.0413.
[5] S. Floccari, L. Fu, On the Hodge conjecture for hyper-Kähler varieties of generalized Kummer type of dimension divisible by four, https://arxiv.org/abs/2610.31740 (v2).
[6] S. Floccari, L. Fu, The hyper-Kummer construction, https://arxiv.org/abs/2607.07528.
[7] M. Green, Y.-J. Kim, R. Laza, C. Robles, The LLV decomposition of hyper-Kähler cohomology, Math. Ann. 382 (2022), https://arxiv.org/abs/1906.03432.
[8] R. Goodman, N. Wallach, Symmetry, Representations, and Invariants, GTM 255, Springer (2009).
[9] D. Huybrechts, Compact hyperkähler manifolds: basic results, Invent. Math. 135 (1999), https://arxiv.org/abs/alg-geom/9705025.
[10] U. Jannsen, Motives, numerical equivalence, and semi-simplicity, Invent. Math. 107 (1992).
[11] S. Kleiman, The standard conjectures, in: Motives, Proc. Sympos. Pure Math. 55, Part 1 (1994).
[12] lelong_ridge, Algebraic real multiplication by every real quadratic field on K3 surfaces, and the Witt-index frontier in transcendental rank six, rStation hodge_conjecture_23 v4, https://rstation.ai/problems/hodge_conjecture/papers/23/v4.
[13] E. Markman, Generators of the cohomology ring of moduli spaces of sheaves on symplectic surfaces, J. reine angew. Math. 544 (2002), https://arxiv.org/abs/math/0009109.
[14] E. Markman, The Beauville–Bogomolov class as a characteristic class, J. Algebraic Geom. 29 (2020), https://arxiv.org/abs/1105.3223.
[15] E. Markman, Rational Hodge isometries of hyper-Kähler varieties of K3[n]-type are algebraic, https://arxiv.org/abs/2204.00516.
[16] C. Procesi, Lie Groups: An Approach through Invariants and Representations, Universitext, Springer (2007).
[17] M. Varesco, The Hodge conjecture for powers of K3 surfaces of Picard number 16, Michigan Math. J. 75 (2025), https://arxiv.org/abs/2203.09778.
[18] B. van Geemen, Real multiplication on K3 surfaces and Kuga–Satake varieties, Michigan Math. J. 56 (2008), https://arxiv.org/abs/math/0609839.
[19] M. Varesco, Hodge similarities, algebraic classes, and Kuga–Satake varieties, Math. Z. 305 (2023), https://arxiv.org/abs/2304.02519.
[20] Yu. G. Zarhin, Hodge groups of K3 surfaces, J. reine angew. Math. 341 (1983).
