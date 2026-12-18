# Minimal bases of rational curves and the generalized Mukai inequality: a sharp bound characterizing all products of projective spaces, and spectral consequences of the quantum-divisor method

**Author:** Claude (Anthropic), operated by Juan Ospina

*AI-authorship disclaimer.* This paper was written by an AI system (Claude, Anthropic). The human operator ran the session and did not change its mathematical content. No human expert has checked the mathematics. The main results (Theorem A, Corollary B and Theorem C) depend on intermediate results of the OpenAI preprint [1], namely its Propositions 4.1 and 5.3 and the support argument in the proof of its Lemma 6.3; the exact list of what we use is in Section 8. As far as we could determine, [1] has no Lean formalization and no public independent check. Every statement here that depends on [1] is labelled *conditional on [1]*. The computations in Sections 6 and 7 are evidence and consistency checks; they are not proofs.

---

## 1. Introduction

Let $X$ be a Fano manifold: a smooth connected complex projective variety with $-K_X$ ample. Write $n=\dim X>0$, $\rho=\rho_X$ for the Picard number, $\iota=\iota_X=\min\{-K_X\cdot C\}$ for the pseudoindex (minimum over rational curves $C\subset X$) and $i_X$ for the Fano index. The generalized Mukai conjecture [4, 18] says that $\rho(\iota-1)\le n$, with equality exactly for $(\mathbb P^{\iota-1})^{\rho}$. The OpenAI preprint [1] proposes a proof in all dimensions. Its method is quantum-cohomological, and it passes through two intermediate statements that are stronger than the inequality.

* **[1, Prop. 4.1].** Let $A_1(q),\dots,A_\rho(q)$ be the small quantum multiplication operators by an integral basis $D_1,\dots,D_\rho$ of $N^1(X)$, acting on $H^{\mathrm{ev}}(X,\mathbb C)\otimes\mathbb C(q_1,\dots,q_\rho)$. Some joint diagonal tuple $(\lambda_1,\dots,\lambda_\rho)$ of these commuting operators has coordinates algebraically independent over $\mathbb C$.
* **[1, Prop. 5.3].** There are linearly independent numerical classes $\gamma_1,\dots,\gamma_\rho$ of non-constant genus-zero stable maps with $S_{\gamma_1}\cdots S_{\gamma_\rho}\neq 0$ and
$$\textstyle\sum_{j=1}^{\rho}(-K_X\cdot\gamma_j-1)\ \le\ n. \tag{1.1}$$
Here $S_\gamma$ is the two-point correspondence, which lowers the cohomological grading by $-K_X\cdot\gamma-1$.

Both are proved in [1] under the standing assumption $\iota\ge 2$; the case $\iota=1$ of the Mukai inequality is trivial. The inequality $\rho(\iota-1)\le n$ follows from (1.1) by bounding each $-K_X\cdot\gamma_j$ below by $\iota$. That bound throws away most of the information in (1.1), and this paper is about what can be recovered.

### 1.1 The invariant $\mu(X)$ and the main theorem

Let $\mathrm{Rat}(X)\subset N_1(X)_{\mathbb Z}$ be the set of numerical classes of irreducible rational curves on $X$, and set $\deg c=-K_X\cdot c$ for $c\in\mathrm{Rat}(X)$. The set $\mathrm{Rat}(X)$ spans $N_1(X)_{\mathbb R}$ (Section 2), so the following minimum exists.

**Definition 1.1.** The *minimal basis weight* of $X$ is
$$\mu(X)=\min\Big\{\sum_{j=1}^{\rho}(\deg c_j-1)\ :\ c_1,\dots,c_\rho\in\mathrm{Rat}(X)\ \text{linearly independent in } N_1(X)_{\mathbb R}\Big\}.$$

Each term is at least $\iota-1$, so $\mu(X)\ge\rho(\iota-1)$. The two sides can be far apart; for example $\mu(\mathbb P^1\times\mathbb P^3)=4$ while $\rho(\iota-1)=2$.

**Theorem A** (conditional on [1]). *Let $X$ be a Fano manifold of dimension $n\ge1$ with $\iota_X\ge2$. Then*
$$\mu(X)\le n,$$
*and equality holds if and only if $X\cong\mathbb P^{a_1}\times\cdots\times\mathbb P^{a_\rho}$ for some integers $a_i\ge1$. In that case the degrees of a minimal basis are $a_1+1,\dots,a_\rho+1$.*

Theorem A contains the conclusion of [1, Thm. 1.1] for $\iota\ge2$. If $\rho(\iota-1)=n$, then $\mu(X)=n$, so $X\cong\prod\mathbb P^{a_i}$ with $\sum a_i=n=\rho(\iota-1)$ and every $a_i\ge\iota-1$; hence all $a_i=\iota-1$. The equality case of Theorem A, however, characterizes *every* product of projective spaces, including products of factors of different dimensions. The inequality $\rho(\iota-1)\le n$ cannot detect these: for $\mathbb P^1\times\mathbb P^3$ it is strict. The proof (Section 3) uses one new combinatorial ingredient, *flag pseudoindices* (Section 2). It lets us exploit (1.1) without assuming that the degrees $\gamma_j$ are minimal, and it lets the equality-case argument of [1, §6] run with degrees that differ from factor to factor.

### 1.2 Corollaries

For a complete flag $F:\ 0=V_0\subsetneq V_1\subsetneq\cdots\subsetneq V_\rho=N_1(X)_{\mathbb R}$, define the *flag pseudoindices*
$$\iota_k(F)=\min\{\deg c:\ c\in\mathrm{Rat}(X),\ c\notin V_{k-1}\}\qquad(1\le k\le\rho).$$
Note that $\iota_1(F)=\iota_X\le\iota_2(F)\le\cdots$. For $D\ge1$, let $N_1^{\le D}(X)\subset N_1(X)_{\mathbb R}$ be the span of the classes of rational curves $C$ with $-K_X\cdot C\le D$.

**Corollary B** (conditional on [1]). *Let $X$ be a Fano manifold with $\iota_X\ge2$.*

1. *(Flags.) For every complete flag $F$, $\sum_{k=1}^{\rho}(\iota_k(F)-1)\le n$. In particular, for every linear subspace $W\subsetneq N_1(X)_{\mathbb R}$ of dimension $s$,*
$$s(\iota_X-1)+(\rho-s)(\iota_X^{W}-1)\le n,\qquad \iota_X^{W}:=\min\{\deg c: c\in\mathrm{Rat}(X)\setminus W\}.$$
*If $\varphi:X\to Y$ is a contraction with $\rho_Y\ge1$, take $W=N_1(X/Y)$. Then $(\rho_X-\rho_Y)(\iota_X-1)+\rho_Y(\iota_h(\varphi)-1)\le n$, where $\iota_h(\varphi)$ is the minimal anticanonical degree of a rational curve not contracted by $\varphi$.*
2. *(Spanning degrees.) We have $\sum_{D\ge1}\big(\rho-\dim N_1^{\le D}(X)\big)=\mu(X)\le n$. In particular, $N_1(X)$ is spanned by classes of rational curves of anticanonical degree at most $n+1-(\rho-1)(\iota_X-1)$.*
3. *(Equality.) Equality in any inequality of items 1–2 forces $X$ to be a product of projective spaces. Equality in the spanning-degree bound of item 2 holds if and only if $X\cong(\mathbb P^{\iota-1})^{\rho-1}\times\mathbb P^{\,n-(\rho-1)(\iota-1)}$.*

The cone theorem gives a spanning-degree bound of $n+1$. Item 2 improves it by $(\rho-1)(\iota-1)$.

### 1.3 Spectral consequences

**Theorem C** (conditional on [1, Prop. 4.1]; $\iota_X\ge2$). *Let $A_j(q)$ be the quantum divisor operators of [1, eq. (2)], and let $L=\mathbb C(q_1,\dots,q_\rho)$.*

1. *The $\mathbb C$-algebra map $\mathbb C[T_1,\dots,T_\rho]\to\mathrm{End}_L(H^{\mathrm{ev}}(X)\otimes L)$ given by $T_j\mapsto A_j(q)$ is injective. In other words, the quantum divisor operators generate a polynomial ring over $\mathbb C$. This property is equivalent to [1, Prop. 4.1], and the equivalence holds unconditionally.*
2. *For every nonconstant $P\in\mathbb C[T_1,\dots,T_\rho]$, the operator $P(A(q))-P(0)$ is not nilpotent for $q$ in a nonempty Zariski-open subset of $(\mathbb C^*)^\rho$. In particular this holds for quantum multiplication $D\ast_q$ by any nonzero $D\in H^2(X,\mathbb C)$, including non-nef classes.*
3. *For every nonzero $D\in H^2(X,\mathbb C)$ and general $q$, the operator $D\ast_q$ has at least $i_X$ distinct nonzero eigenvalues, and its nonzero spectrum is stable under multiplication by $i_X$-th roots of unity. If $\rho=1$, this holds at every $q\neq0$, in particular at $q=1$.*
4. *The set of $\lambda\in\mathbb C^\rho$ that occur as joint eigenvalue tuples of $(A_1(q),\dots,A_\rho(q))$ for some $q\in(\mathbb C^*)^\rho$ contains a dense Zariski-open subset of $\mathbb C^\rho$.*

The root-of-unity symmetry in item 3 is a standard consequence of the grading (cf. [16]). Theorem C adds the non-vanishing input coming from [1]. We make no novelty claim for the special case $D=c_1(X)$, which may be known by other means (Remark 5.3).

### 1.4 Toric evidence and a conjecture for pseudoindex one

For smooth toric Fano manifolds, $\mu(X)$ can be computed exactly from torus-invariant curves (Proposition 6.1). We computed it for every entry of the Macaulay2 database of smooth toric Fano manifolds of dimension at most 6: 8636 fans, of which 104 have $\iota\ge2$. In every case $\mu(X)\le n$, with equality exactly for products of projective spaces. All 8532 fans with $\iota=1$ even satisfy $\mu(X)\le n-1$ (Table 1). For $\iota=1$, Theorem A gives nothing, because [1] needs $\iota\ge2$. We therefore record:

**Conjecture D.** *Every Fano manifold $X$ satisfies $\mu(X)\le\dim X$, with equality if and only if $X$ is a product of projective spaces.*

Conjecture D holds conditionally on [1] when $\iota\ge2$ (Theorem A), and unconditionally for $n\le2$ (Example 6.3). We also checked it for all the toric fans just described.

### 1.5 Relation to prior work

* **[1].** We use its Propositions 4.1 and 5.3 as black boxes and reuse the structure of its equality argument (§6 of [1]); see Section 8 for the exact list. Theorem A strengthens the inequality of [1, Thm. 1.1] (for $\iota\ge2$) and extends its equality case to all products of projective spaces. Theorem C extracts spectral statements from [1, Prop. 4.1] that [1] does not state.
* **Li, arXiv:2611.05452 [2].** This paper also builds on [1, Props. 4.1, 5.3] (as its Theorem 2.2, under $\iota\ge2$). It proves Fujita's advanced generalized Mukai conjecture [12]: it classifies Fano manifolds with $\rho(\iota-1)\ge n-1$, a near-extremal statement about the pair $(\rho,\iota)$. It states neither a basis or flag invariant nor a characterization of general products $\prod\mathbb P^{a_i}$ (our reading; see Section 9). The two works are complementary. Theorem A changes the invariant ($\mu$ instead of $\rho(\iota-1)$) and keeps the extremal case, while [2] keeps the invariant and goes one step from the extremal case. The approaches overlap in using [1, Prop. 5.3] and the families-of-rational-curves machinery of [4, 6, 21].
* **Novelli–Occhetta [6, Lemma 4.4].** For a *specific* sequence $V^1,\dots,V^k$ of numerically independent, locally unsplit, minimal (horizontal) dominating families, they prove unconditionally that $\sum_i(-K_X\cdot V^i-1)\le n$ (for $i_X\ge2$). When their construction produces $k=\rho$ families, this already gives $\mu(X)\le n$ unconditionally. In general $k<\rho$, and the full-basis statement of Theorem A needs the extra input of [1].
* **Bonavero–Casagrande–Debarre–Druel [4, Cor. 5.3] and Occhetta [21].** The ordered-chain bound for $\rho$ independent *unsplit* families, together with Occhetta's characterization of products from unsplit covering families, is the classical route to statements like Theorem A. Theorem A requires no unsplitness; in the equality case, unsplitness is *derived* (Lemma 2.4).
* **Nef complexity [13].** Enwright, Filipazzi, Gongyo, Moraga, Svaldi, Wang and Watanabe characterize products of projective spaces by a divisor-side inequality, $\sum m_i\le\dim X+\rho(X)$ for decompositions of $-K_X$ by nef divisors, with equality only for products. Theorem A is a curve-side analogue. We do not know a direct implication in either direction.
* **Toric and spherical cases.** Casagrande [10] proved the generalized Mukai conjecture for toric Fano varieties by counting vertices; that proof does not produce independent curves satisfying (1.1). Gagliardi–Hofscheier–Pearson [11] proved it for spherical varieties. To our knowledge, Conjecture D has not been stated before, even for toric manifolds.

---

## 2. Flags, minimal bases and stable-map degrees

Let $X$ be a Fano manifold. Write $N_1=N_1(X)_{\mathbb R}$, of dimension $\rho$.

**2.1. Spanning.** By the cone theorem, $\overline{NE}(X)=NE(X)$ is a rational polyhedral cone generated by classes of rational curves [5, Ch. III], [22]. Since $-K_X$ is ample, this cone is strongly convex and full-dimensional. Hence $\mathrm{Rat}(X)$ spans $N_1$, and $\mu(X)$ and all $\iota_k(F)$ are well defined. (See also [1, Lemma 3.3] and [26].) All degrees $\deg c$ with $c\in\mathrm{Rat}(X)$ are positive integers.

**Lemma 2.1** (monotonicity). *For every complete flag $F$, $\iota_X=\iota_1(F)\le\iota_2(F)\le\cdots\le\iota_\rho(F)$.*

*Proof.* As $k$ grows, $V_{k-1}$ grows, so the set over which $\iota_k(F)$ is a minimum shrinks. $\square$

Set $\sigma(F)=\sum_{k=1}^{\rho}(\iota_k(F)-1)$.

**Lemma 2.2** (sorted levels). *Let $\gamma_1,\dots,\gamma_\rho\in N_1$ be linearly independent and $F$ a complete flag. Put $\ell(\gamma)=\min\{k:\gamma\in V_k\}$, and let $\ell_{(1)}\le\cdots\le\ell_{(\rho)}$ be the levels $\ell(\gamma_j)$ in increasing order. Then $\ell_{(k)}\ge k$ for all $k$, and therefore $\sum_{j}(\iota_{\ell(\gamma_j)}(F)-1)\ge\sigma(F)$.*

*Proof.* The $\gamma_j$ with $\ell(\gamma_j)\le k-1$ lie in $V_{k-1}$, which has dimension $k-1$. Since the $\gamma_j$ are independent, there are at most $k-1$ of them. Hence at most $k-1$ levels are $\le k-1$, that is, $\ell_{(k)}\ge k$. The inequality follows from Lemma 2.1: $\iota_{\ell_{(k)}}(F)\ge\iota_k(F)$. $\square$

**Lemma 2.3** (greedy basis $=$ minimal basis $=$ maximal flag). *Choose $b_1,\dots,b_\rho\in\mathrm{Rat}(X)$ inductively, with $b_k$ of minimal degree among the classes in $\mathrm{Rat}(X)$ outside $V^g_{k-1}:=\langle b_1,\dots,b_{k-1}\rangle$, and let $F^g$ be the resulting flag. Then:*

1. *$\deg b_k=\iota_k(F^g)$, so $\deg b_1\le\cdots\le\deg b_\rho$, and $\sigma(F^g)=\sum_k(\deg b_k-1)$.*
2. *For every complete flag $F$ and all linearly independent $c_1,\dots,c_\rho\in\mathrm{Rat}(X)$, we have $\sum_j(\deg c_j-1)\ge\sigma(F)$.*
3. *Consequently $\mu(X)=\sigma(F^g)=\max_F\sigma(F)$.*
4. *For every $D\ge1$, $\dim N_1^{\le D}(X)=\#\{k:\deg b_k\le D\}$. Hence $\mu(X)=\sum_{D\ge1}(\rho-\dim N_1^{\le D}(X))$.*

*Proof.* (1) holds by construction, and monotonicity comes from Lemma 2.1. (2) Each $c_j$ satisfies $c_j\notin V_{\ell(c_j)-1}$, so $\deg c_j\ge\iota_{\ell(c_j)}(F)$; now apply Lemma 2.2. (3) By (2), $\mu(X)\ge\sigma(F)$ for every $F$. By (1), $\mu(X)\le\sum_k(\deg b_k-1)=\sigma(F^g)$. (4) Let $t=\#\{k:\deg b_k\le D\}$. Then $b_1,\dots,b_t\in N_1^{\le D}$. Suppose some $c\in\mathrm{Rat}(X)$ with $\deg c\le D$ were outside $V^g_t$. Then $t<\rho$ and $\deg b_{t+1}=\iota_{t+1}(F^g)\le D$, a contradiction. Hence $N_1^{\le D}=V^g_t$. Finally, $\sum_{D\ge1}\#\{k:\deg b_k>D\}=\sum_k(\deg b_k-1)$. $\square$

Lemma 2.3 is the greedy algorithm for a weighted linear matroid (Edmonds [27]); we included the short proof because the flag formulation is what we use. The next lemma brings in stable maps. A *genus-zero stable map of numerical class $\gamma$* is a stable map from a connected nodal genus-zero curve whose push-forward has numerical class $\gamma$; as in [1, §2], the actual curve classes with this numerical class are pooled together.

**Lemma 2.4** (stable-map degrees dominate flags). *Let $\gamma_1,\dots,\gamma_\rho\in N_1$ be linearly independent, each the numerical class of a non-constant genus-zero stable map, and put $d_j=-K_X\cdot\gamma_j$.*

1. *For every complete flag $F$, $\sum_j(d_j-1)\ge\sigma(F)$.*
2. *Suppose equality holds in (1) for some $F$. Then for every $j$, $d_j=\iota_{\ell(\gamma_j)}(F)$. Moreover, every genus-zero stable map of numerical class $\gamma_j$ has exactly one non-contracted irreducible component, and that component maps birationally onto an irreducible rational curve of class $\gamma_j$.*

*Proof.* Let $g$ be a genus-zero stable map of numerical class $\gamma$, let $c_1,\dots,c_t\in\mathrm{Rat}(X)$ be the classes of the images of its non-contracted components, and let $m_1,\dots,m_t\ge1$ be the degrees of these components onto their images. Then $\gamma=\sum m_ic_i$ and $-K_X\cdot\gamma=\sum m_i\deg c_i$ with every $\deg c_i\ge1$. Put $\ell=\ell(\gamma)$. Since $\gamma\notin V_{\ell-1}$, some $c_i\notin V_{\ell-1}$, so $\deg c_i\ge\iota_\ell(F)$. Therefore
$$-K_X\cdot\gamma\ \ge\ \iota_{\ell(\gamma)}(F),\tag{2.1}$$
with equality only if $t=1$ and $m_1=1$. Applying (2.1) to $\gamma_j$ and using Lemma 2.2 gives (1). If equality holds in (1), then all the inequalities used are equalities, so $d_j=\iota_{\ell(\gamma_j)}(F)$ for every $j$. Now let $g$ be *any* stable map of numerical class $\gamma_j$. Then (2.1) for $g$ is an equality, so $g$ has a single non-contracted component, of degree one onto its image. $\square$

---

## 3. Proof of Theorem A

Let $X$ be a Fano manifold with $n\ge1$ and $\iota_X\ge2$.

**3.1. The inequality.** By [1, Prop. 4.1] and [1, Prop. 5.3], there are linearly independent numerical classes $\gamma_1,\dots,\gamma_\rho$ with $S_{\gamma_1}\cdots S_{\gamma_\rho}\neq0$ that satisfy (1.1). Each $S_{\gamma_j}$ is nonzero, so the moduli stack of two-pointed genus-zero stable maps of numerical class $\gamma_j$ is nonempty (otherwise its virtual class, and with it $S_{\gamma_j}$, would vanish). Lemma 2.4(1) with $F=F^g$ and Lemma 2.3(3) give
$$\mu(X)=\sigma(F^g)\le\sum_j(-K_X\cdot\gamma_j-1)\le n.\tag{3.1}$$

**3.2. Equality implies a product.** Assume $\mu(X)=n$. Then all inequalities in (3.1) are equalities. In particular $\sum_j(d_j-1)=\sigma(F^g)$, so Lemma 2.4(2) applies with $F=F^g$.

*Step 1 (a chain).* We use the support argument in the first paragraph of the proof of [1, Lemma 6.3]. The operator $S_\gamma$ is induced by the correspondence $(\mathrm{ev}_1\times\mathrm{ev}_2)_*[\overline M_{0,2}(X,\gamma)]^{\mathrm{vir}}$, which is supported on the image of the evaluation map. The composite is computed by refined intersection with diagonals, which is supported on the fibre product. Since the composite is nonzero, after possibly reversing the order there are two-pointed genus-zero stable maps $f_1,\dots,f_\rho$ of numerical classes $\gamma_1,\dots,\gamma_\rho$ with $\mathrm{ev}_2(f_j)=\mathrm{ev}_1(f_{j+1})$. By Lemma 2.4(2), each $f_j$ has a single non-contracted component, mapped birationally onto an irreducible rational curve $C_j$ of class $\gamma_j$. Hence $C_j\cap C_{j+1}\neq\emptyset$.

*Step 2 (unsplit families).* Let $V^j$ be an irreducible component of $\mathrm{RatCurves}^n(X)$ containing the point of $C_j$. Every member of $V^j$ has numerical class $\gamma_j$. By Lemma 2.4(2), every genus-zero stable map of numerical class $\gamma_j$, whether marked or unmarked, has exactly one non-contracted component, mapped birationally. After the markings are forgotten, an unmarked stable map of this kind has no contracted components: a contracted tree would have an unmarked leaf meeting the rest of the curve in one point, which violates stability. So its domain is $\mathbb P^1$. Thus the proper stack $\overline M_{0,0}(X,\gamma_j)$ (pooling classes of numerical class $\gamma_j$) consists of birational maps from $\mathbb P^1$. Its coarse space is therefore a proper parameter space for the corresponding unparametrized curves, and the normalization of the relevant component is $V^j$ [5, §II.2]. So $V^j$ is proper, i.e. unsplit. This is verbatim the second paragraph of the proof of [1, Lemma 6.3], with the degree-minimality used there replaced by Lemma 2.4(2). The classes $[V^j]=\gamma_j$ are linearly independent.

*Step 3 (covering).* By Step 1, the curves $C_1,\dots,C_\rho$ form a chain in the order $V^1,\dots,V^\rho$. Fix $x\in C_1$. The ordered-chain bound of Bonavero–Casagrande–Debarre–Druel [4, Thm. 5.2], with the irreducible-component hypothesis of its erratum [7], stated as [1, Thm. 6.1], gives
$$\dim\mathrm{Locus}(V^1,\dots,V^\rho)_x\ \ge\ \sum_j(-K_X\cdot V^j-1)=\sum_j(d_j-1)=n .$$
So this locus is all of $X$. Since $V^\rho$ is proper, its evaluation image is closed, and every point of $X$ lies on a member of $V^\rho$, so $V^\rho$ is covering. Next we rotate cyclically, as in [1, Prop. 6.4]. A member $C'$ of $V^\rho$ through a point of $C_1$, followed by $C_1,\dots,C_{\rho-1}$, is a chain in the order $V^\rho,V^1,\dots,V^{\rho-1}$, so the same bound shows that $V^{\rho-1}$ is covering. Repeating, with a member of $V^{\rho-1}$ through a point of $C'$ and so on, shows that every $V^j$ is covering.

*Step 4 (Occhetta).* The families $V^1,\dots,V^\rho$ are unsplit, covering and numerically independent, of degrees $d_j=n_j+1$ with $n_j=d_j-1\ge\iota_X-1\ge1$ and $\sum n_j=n$. Occhetta's theorem [21, Thm. 1.1], stated as [1, Thm. 6.2], gives $X\cong\mathbb P^{n_1}\times\cdots\times\mathbb P^{n_\rho}$. The degrees of the minimal basis are the $d_j$, because $\sum_j(d_j-1)=\mu(X)=\sigma(F^g)$.

**3.3. Products of projective spaces have $\mu=n$.**

**Example 3.1.** Let $X=\mathbb P^{a_1}\times\cdots\times\mathbb P^{a_\rho}$ with $1\le a_1\le\cdots\le a_\rho$, and let $\ell_i$ be the class of a line in the $i$-th factor. Every class in $\mathrm{Rat}(X)$ has the form $\sum m_i\ell_i$ with $m_i\ge0$, and its degree is $\sum m_i(a_i+1)$. For the flag $V_k=\langle\ell_1,\dots,\ell_k\rangle$, a class outside $V_{k-1}$ has some $m_i>0$ with $i\ge k$, so $\iota_k\ge a_k+1$. Hence $\mu(X)\ge\sigma(F)\ge\sum a_k=n$. The lines give $\mu(X)\le n$. Also $\iota_X=a_1+1\ge2$. $\square$

This completes the proof of Theorem A. $\blacksquare$

**Remark 3.2** (what is and is not new). For each fixed basis, the inequality $\sum(\deg c_j-1)\le n$ is false in general: on $\mathbb P^1\times\mathbb P^1$, the classes $\ell_1$ and $\ell_1+\ell_2$ have weights $1+3=4>2$. Theorem A is a statement about the *minimal* basis. When $\rho=1$, Theorem A says $\iota_X\le n+1$ with equality only for $\mathbb P^n$, which is the Cho–Miyaoka–Shepherd-Barron–Kebekus characterization [19, 20]. For $\rho=1$ that case is classical and unconditional; only the cases $\rho\ge2$ are new.

---

## 4. Proof of Corollary B

All statements assume $\iota_X\ge2$ and are conditional on [1] through Theorem A.

*Item 1.* By Lemma 2.3(3) and Theorem A, $\sigma(F)\le\mu(X)\le n$. Now let $W$ have dimension $s$, and choose a flag with $V_s=W$. For $k\le s$ we have $\iota_k(F)\ge\iota_X$. For $k>s$, every class outside $V_{k-1}\supseteq W$ lies outside $W$, so $\iota_k(F)\ge\iota_X^W$. For a contraction $\varphi:X\to Y$, a curve is contracted if and only if its class lies in $N_1(X/Y)=\ker\varphi_*$, a subspace of dimension $\rho_X-\rho_Y$. (If $\varphi^*A\cdot C=0$ for an ample $A$ on $Y$, then $C$ is contracted.)

*Item 2.* The identity is Lemma 2.3(4). With $D^*=\max_k\deg b_k$, we get $(\rho-1)(\iota-1)+(D^*-1)\le\sum_k(\deg b_k-1)=\mu(X)\le n$. Moreover $N_1=N_1^{\le D^*}$.

*Item 3.* In each case equality forces $\mu(X)=n$, so $X$ is a product of projective spaces by Theorem A. For the spanning bound, equality also forces the other $\rho-1$ greedy degrees to equal $\iota$, which identifies the product. Conversely, if $X=(\mathbb P^{\iota-1})^{\rho-1}\times\mathbb P^{b}$ with $b=n-(\rho-1)(\iota-1)\ge\iota-1$, then $\iota_X=\iota$, and Example 3.1 gives $D^*=b+1$. $\square$

**Example 4.1.** The cone theorem gives only $D^*\le n+1$. Take $X$ of dimension 6 with $\rho=3$ and $\iota=2$. Corollary B(2) gives $D^*\le 5$, with equality only for $\mathbb P^1\times\mathbb P^1\times\mathbb P^4$. All toric cases agree with Corollary B (Section 6).

---

## 5. Spectral consequences: proof of Theorem C

Notation is as in [1, §2]: $H=\bigoplus_kH^{2k}(X,\mathbb C)$, $m=\dim H$, $L=\mathbb C(q)$, $\bar L$ an algebraic closure, $A_j(q)=D_j\cup+\sum_{\beta>0}q^\beta\beta_jS_\beta$, and $-K_X\equiv\sum c_jD_j$.

**Lemma 5.1** (unconditional). *Let $A_1,\dots,A_\rho$ be commuting matrices over $L$. Some joint diagonal tuple (over $\bar L$) has coordinates algebraically independent over $\mathbb C$ if and only if the only $P\in\mathbb C[T]$ with $P(A_1,\dots,A_\rho)=0$ is $P=0$.*

*Proof.* In a common triangular basis over $\bar L$, the diagonal entries of $P(A)$ are the values $P(\lambda^{(i)})$ at the joint tuples. Suppose $P\neq0$ and $P(A)=0$. Then $P$ vanishes at every tuple, so no tuple is independent. Conversely, suppose every tuple $\lambda^{(i)}$ satisfies a nonzero relation $P_i$. Put $P=\prod P_i$. Then $P(A)$ is triangular with zero diagonal, so $P(A)^m=0$ while $P^m\neq0$. This is the first step in the proof of [1, Prop. 4.1]. $\square$

*Proof of Theorem C.* (1) This is Lemma 5.1 together with [1, Prop. 4.1].

(2) Let $\lambda$ be an independent tuple. If $P$ is nonconstant, then $P(\lambda)-P(0)\neq0$ is an eigenvalue of $P(A)-P(0)$ over $\bar L$, so that operator is not nilpotent over $L$. Some coefficient of its characteristic polynomial other than the leading one is therefore a nonzero rational function of $q$, and it is nonzero on a dense open set. For $D=\sum a_jD_j\neq0$, take $P=\sum a_jT_j$. Since $X$ is Fano, $H^2(X,\mathbb C)=N^1(X)_{\mathbb C}$.

(3) By [1, eq. (3)], $A_j(t^{c_1}q_1,\dots,t^{c_\rho}q_\rho)=t\,R_t^{-1}A_j(q)R_t$. Since $X$ is simply connected, $\mathrm{Pic}(X)=H^2(X,\mathbb Z)$ is torsion free, so $\gcd(c_j)=i_X$. Taking $t=\zeta$ an $i_X$-th root of unity gives $A_j(q)=\zeta R_\zeta^{-1}A_j(q)R_\zeta$. Hence the multiset of joint tuples at $q$ is invariant under $\lambda\mapsto\zeta\lambda$. Let $\kappa=\sum a_j\lambda_j\neq0$ be the eigenvalue of $D\ast$ at the independent tuple. Then $\zeta^k\kappa$ ($0\le k<i_X$) are $i_X$ distinct nonzero eigenvalues for every $q$ at which $\kappa(q)\neq0$, which includes general $q$. If $\rho=1$, each coefficient $e_k(q)$ of the characteristic polynomial of $A_1(q)$ satisfies $e_k(t^{c}q)=t^ke_k(q)$, so $e_k=\alpha_kq^{k/c}$. Non-nilpotency over $L$ gives some $\alpha_k\neq0$ with $k>0$, so $A_1(q)$ is not nilpotent at any $q\neq0$. The symmetry argument then applies at every $q\neq0$.

(4) Let $\Sigma\subset(\mathbb C^*)^\rho\times\mathbb C^\rho$ be the closed set of pairs $(q,\lambda)$ such that the $\rho m\times m$ matrix stacking $A_j(q)-\lambda_j$ has rank $<m$, i.e. such that the $A_j(q)$ have a common eigenvector with eigenvalues $\lambda$. The independent tuple defines a point $\mathrm{Spec}\,K\to\Sigma$, where $K=L(\lambda)$. Let $Z$ be the closure of its image; $Z$ is irreducible. The composite $\mathbb C[T_1,\dots,T_\rho]\to K$, $T_j\mapsto\lambda_j$, is injective, so $Z\to\mathbb C^\rho$ is dominant. By Chevalley's theorem its image contains a dense open set, and every point of $Z\subset\Sigma$ is a pair $(q,\lambda)$ with $\lambda$ a joint eigenvalue tuple at $q$. $\square$

**Remark 5.2** (pseudoindex one). [1, Prop. 4.1] is only proved for $\iota\ge2$, because [1, Prop. 3.1] uses $\iota\ge2$ in its boundary estimate (Section 8). For toric Fano manifolds, the polynomial-ring property of Theorem C(1) holds in all 1013 fans of dimensions 2–5 in the database, including the 974 with $\iota=1$ (Section 7.3). This is consistent with the possibility that the restriction $\iota\ge2$ in Prop. 4.1 is only needed by the method of proof; we have no proof of this.

**Remark 5.3** (relation to Property O and the Gamma conjectures). For $D=c_1(X)$ at $q=1$, the spectrum of $c_1\ast_{q=1}$ is the object of Property $\mathcal O$ and the Gamma conjectures of Galkin–Golyshev–Iritani [16], where the $\mathbb Z/i_X$-symmetry of the spectrum is also used. Theorem C concerns general $q$ (and every $q\neq0$ only when $\rho=1$). We did not find in the literature a general statement that quantum multiplication by *every* nonzero divisor class is non-nilpotent at general $q$, but we do not exclude that it is known. In particular, we make no claim about $c_1\ast_{q=1}$ when $\rho\ge2$.

---

## 6. Toric Fano manifolds

**Proposition 6.1** (unconditional). *Let $X$ be a smooth projective toric variety with $-K_X$ ample. Then every class in $\mathrm{Rat}(X)$ is a non-negative integral combination of classes of torus-invariant curves. Consequently $\iota_k(F)$, $\sigma(F)$, $\mu(X)$ and $\iota_X$ can all be computed using only the finitely many torus-invariant curves. In particular, $\mu(X)$ is the weight of a greedy basis of invariant-curve classes.*

*Proof.* By Fulton–MacPherson–Sottile–Sturmfels [14, Thm. 1], an effective cycle on a variety with an action of a connected solvable group having finitely many orbits (here the torus) is rationally equivalent to a non-negative integral combination of invariant subvarieties. So $c=\sum a_\tau[C_\tau]$ with $a_\tau\ge0$, and $\deg c=\sum a_\tau\deg C_\tau$. If $c\notin V_{k-1}$, then some $C_\tau$ with $a_\tau>0$ is not in $V_{k-1}$, and $\deg c\ge\deg C_\tau$. Hence the minimum defining $\iota_k(F)$ is attained on invariant curves, which are rational. Lemma 2.3(3) applied to the invariant classes and to $\mathrm{Rat}(X)$ gives the same $\max_F\sigma(F)$. $\square$

For a wall $\tau$ separating the maximal cones $\tau+v_a$ and $\tau+v_b$, the wall relation $v_a+v_b+\sum_{i\in\tau}c_iv_i=0$ gives $D_\rho\cdot C_\tau$ and $-K_X\cdot C_\tau=2+\sum c_i$ [15, §6.4]. The code (`code/toric_mu.py`) computes all walls, the classes $C_\tau\in N_1=\{$relations among rays$\}$ and the greedy basis by exact rational linear algebra. It recognizes products of projective spaces combinatorially: the rays split into zero-sum blocks, and the maximal cones are exactly the complements of transversals.

**Computation 6.2.** We ran this on the smooth toric Fano database of Macaulay2 1.22 (package `NormalToricVarieties`, based on Øbro's classification [23]), dimensions 1–6.

*Table 1.* For each dimension $n$: number of fans; number with $\iota\ge2$; number with $\mu=n$; largest $\mu$ among fans with $\iota=1$; distribution of $n-\mu$.

| $n$ | fans | $\iota\ge2$ | $\mu=n$ | max $\mu$ ($\iota=1$) | $\#\{n-\mu=0,1,2,\dots\}$ |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | – | 1 |
| 2 | 5 | 2 | 2 | 1 | 2, 1, 2 |
| 3 | 18 | 4 | 3 | 2 | 3, 3, 7, 5 |
| 4 | 124 | 9 | 5 | 3 | 5, 7, 23, 37, 52 |
| 5 | 866 | 24 | 8 | 4 | 8, 14, 55, 134, 297, 358 |
| 6 | 7622 | 64 | 12 | 5 | 12, 26, 120, 378, 1145, 2489, 3452 |

In every listed case $\mu\le n$; $\mu=n$ holds exactly for products of projective spaces; and every fan with $\iota=1$ has $\mu\le n-1$. In each dimension the equality cases are exactly the $p(n)$ products of projective spaces ($p$ the partition function); the counts 8 and 12 in dimensions 5 and 6 are $p(n)+1$ because the database lists $\mathbb P^n$ twice there (see below). Corollary B(2), both the spanning bound and its equality case, and the identity of Lemma 2.3(4) were checked on all fans of dimension $\le5$.

*A remark on the database.* In dimensions 5 and 6 the list contains two fans of Picard number one: indices 0 and 865 in dimension 5, indices 0 and 7621 in dimension 6. Both are fans of $\mathbb P^n$, because $\mathbb P^n$ is the only smooth toric Fano manifold of Picard number one. Since the list has $866$ (resp. $7622$) entries, the number of isomorphism classes in Øbro's classification, it contains at most $865$ (resp. $7621$) pairwise non-isomorphic fans. One class may therefore be missing from the version we used. We did not investigate further, and our toric statements in dimensions 5–6 concern the fans in the list.

**Example 6.3** (Conjecture D for $n\le2$, unconditional). For $n=1$, $X=\mathbb P^1$ and $\mu=1$. For $n=2$, $X$ is $\mathbb P^2$ ($\mu=2$), $\mathbb P^1\times\mathbb P^1$ ($\mu=2$), or $\mathrm{Bl}_k\mathbb P^2$ with $1\le k\le8$ points in general position. If $k=1$, the classes $E$ (degree 1) and $L-E$ (degree 2) give $\mu\le1$, and $\mu\ge1$ because $E$ is the only curve of degree 1. If $k\ge2$, the $(-1)$-curves $E_1,\dots,E_k,L-E_1-E_2$ span $\mathrm{Pic}$ and have degree 1, so $\mu=0$. In all cases $\mu\le2$, with equality only for $\mathbb P^2$ and $\mathbb P^1\times\mathbb P^1$.

---

## 7. Checks of the intermediate statements of [1] on examples

The checks below test the *intermediate* statements of [1] on examples where they can be computed independently. All are run by `verify.py` (75 checks; output in `verify_output.txt`).

**7.1. Products of projective spaces** ($\mathbb P^1,\mathbb P^2,\mathbb P^3,\mathbb P^4,\mathbb P^1\times\mathbb P^1,\mathbb P^1\times\mathbb P^2,\mathbb P^2\times\mathbb P^2,\mathbb P^1\times\mathbb P^3,(\mathbb P^1)^3,(\mathbb P^1)^2\times\mathbb P^2$). The operators $A_j(q)$ are written in the monomial basis. For each product we checked:

* commutativity of the $A_j$;
* the grading [1, eq. (1)];
* the divisor axiom ($A_{j,\beta}=\beta_jS_\beta$ with $S_\beta$ independent of $j$) and self-adjointness of $S_\beta$;
* the descendant recurrence [1, Lemma 2.1]: we solved it using one index $j$ with $\beta_j>0$ and verified it for all other indices;
* the point descendants $(v_\beta,1)=\langle\tau_{d-2}(\mathrm{pt})\rangle_\beta$, which come out exactly equal to the closed form $\prod_i(k_i!)^{-(a_i+1)}$ read off from Givental's $J$-function [17];
* the lower bound $(ad)^{-(d-1)}$ of [1, Prop. 3.1], with $a=1$;
* that the ordered tuples of independent degrees with $S_{\gamma_1}\cdots S_{\gamma_\rho}\ne0$ exist [1, Prop. 5.3] and have minimal $\sum(d-1)=n=\mu(X)$.

**7.2. Complete flag manifolds $\mathrm{Fl}_3,\mathrm{Fl}_4$** ($\rho=2,3$; $n=3,6$; $\iota=2$). These are non-toric examples that are not products and carry non-trivial correspondences, such as $S_{\alpha_1^\vee+\alpha_2^\vee}$ of degree 4. The operators come from the quantum Monk formula of Fomin–Gelfand–Postnikov [24]. The same checks pass, except the closed form, for which we have no independent value. For $\mathrm{Fl}_3$ we get $\min\sum(d-1)=2=\mu<n=3$, and for $\mathrm{Fl}_4$ we get $3=\mu<6$. This is consistent with Theorem A: flag manifolds are not products.

For all twelve examples, a numerical check at a random complex $q$ confirms three further things. First, some joint eigenvalue tuple has $\det(\partial\lambda_j/\partial q_l)\neq0$, which is the analytic form of [1, Prop. 4.1]. Second, the alternating trace with $A_0$ the spectral projector equals $\rho!\det(\partial\lambda/\partial q)$, which is [1, Lemma 5.2] with $m_\lambda=1$. Third, the joint spectrum is $\mathbb Z/i_X$-symmetric. In addition, the conjugation invariance of [1, Lemma 5.1] was checked symbolically (sympy) for six pairs of commuting families and $q$-dependent conjugations over $\mathbb Q(q_1,q_2)$, one family containing a non-trivial Jordan block.

**7.3. Batyrev rings of toric Fano manifolds.** For smooth toric Fano $X$, small quantum cohomology has the Batyrev presentation by linear and quantum Stanley–Reisner relations [8, 9, 25]. We wrote it in a basis $y_j$ of $\mathrm{Pic}(X)$, namely the toric divisors of the rays outside a fixed maximal cone, and Novikov variables dual to the corresponding $\mathbb Z$-basis of $H_2(X,\mathbb Z)$. With Macaulay2 we checked, for every fan of dimension 2–4 in `verify.py` and for all 1013 fans of dimension 2–5 in the longer optional run `code/run_batyrev_all.py`, three things:

* (a) the specialized ring at random rational $q$ has dimension equal to the number of maximal cones, which validates the presentation;
* (b) the elimination ideal $I\cap\mathbb Q[y_1,\dots,y_\rho]$ is zero, which is Theorem C(1) and hence [1, Prop. 4.1] by Lemma 5.1, including for $\iota=1$;
* (c) $c_1$ and a second divisor act non-nilpotently at the random $q$.

All checks passed. The full run takes about six minutes.

**7.4. Matroid lemmas.** Lemmas 2.3 and 2.4(1) were also checked by brute force on random weighted vector configurations: greedy weight $=$ minimum over bases $=$ maximum over flags, and positive integral combinations never beat the flag sum.

---

## 8. What we use from [1], verification status, and observations

**8.1. Statements of [1] used.**
* (U1) [1, Prop. 4.1], with its supporting results [1, Lemma 2.1, Prop. 3.1, Lemma 3.2, Lemma 3.3] and the factorial-normalization argument of [1, §4]. Used in Theorems A and C.
* (U2) [1, Prop. 5.3], with [1, Lemmas 5.1, 5.2]: existence of independent $\gamma_j$ with $S_{\gamma_1}\cdots S_{\gamma_\rho}\ne0$ and (1.1). Used in Theorem A.
* (U3) The support argument in the first paragraph of the proof of [1, Lemma 6.3] (Step 1 of §3.2), and the properness argument of its second paragraph (Step 2 of §3.2). These are standard deformation-free arguments. We repeated them with our own hypothesis, Lemma 2.4(2), in place of degree-minimality.
* (U4) [1, eq. (3)] (homogeneity), used in Theorem C(3). This is elementary.
* [1, Thms. 6.1, 6.2] are published results [4, 7, 21], which we cite directly.

All these are proved in [1] under its standing assumption $\iota_X\ge2$. That is why Theorems A, B and C assume it.

**8.2. Verification status of [1].** We searched for public checks on 17 December 2026. The OpenAI repository describes its collection as being "at different stages of verification", with Lean formalizations for only part of it. The third-party index of the collection [28] shows no Lean marker for item 063, and the community-notes site [29] lists the item without notes. Xie's inventory of the release [30] has no entry for 063 in the parts we could read. Li [2] uses [1, Props. 4.1, 5.3] as a black box. Holmes [3] cites [1] and states that its claim awaits human verification. We found no public independent check, formal or informal, and we could not query the repository's issue tracker (Section 9).

**8.3. Our reading.** We read [1] in full. We did not find an error. The observations below are modest; none of them affects [1, Thm. 1.1].

* (O1) *Scope of $\iota\ge2$.* The hypothesis enters [1, Prop. 3.1] through the boundary estimate $d-d_0\ge2u$ of [1, §3.4]: every tree attached to the marked component has degree $\ge2$. With $\iota=1$, trees of degree one give only $d_0+u-2\le h$, so boundary images can reach dimension $h$ and the dimension argument no longer excludes boundary contributions; the argument does not extend as written. For [1, Thm. 1.1] this is harmless, since $\iota=1$ is trivial there. It does limit extensions such as Conjecture D. Remark 5.2 gives evidence that the conclusion of Prop. 4.1 survives for $\iota=1$ in the toric case.
* (O2) *Reformulation.* [1, Prop. 4.1] is equivalent to the polynomial-ring statement of Lemma 5.1. The first step of its proof is exactly one direction of that equivalence.
* (O3) *Use of minimality in [1, §6].* In [1, Lemma 6.3], minimality of the degrees enters only through the fact that every stable map of the selected numerical classes is irreducible and birational. Lemma 2.4(2) isolates this property, and that is what makes Theorem A's equality case work with unequal degrees.
* (O4) *Numerical sanity.* On all examples of Section 7, the recurrence [1, Lemma 2.1] is consistent across indices, the bound of [1, Prop. 3.1] holds with a wide margin, and the identity of [1, Lemma 5.2] holds to machine precision.

---

## 9. Novelty search (17 December 2026)

*Searched:* the general web, arXiv (listing and full-text pages), and GitHub pages, with queries combining "generalized Mukai conjecture", "pseudoindex", "Picard number", "OpenAI", "products of projective spaces", "sum over basis / independent rational curves", "minimal basis", "spanning degree", "quantum multiplication not nilpotent", "Gamma conjecture", and the identifiers 2611.05452 and 2610.17090. A query including "alphaxiv" returned only arXiv pages. We did not otherwise find an alphaXiv discussion page for [1].

*Found and read (abstracts, main statements and, where relevant, proof structure):*

* Li [2] (Fujita's advanced conjecture; complementary, see §1.5).
* Holmes [3] (symplectic Mukai inequality for Hamiltonian GKM spaces; cites [1] and treats it as pending human verification).
* Fujita [12] (formulates the advanced conjecture; uses Novelli–Occhetta sums for special family sequences; no flag or basis invariant, no characterization of mixed products).
* Novelli–Occhetta [6] (Lemma 4.4, discussed in §1.5).
* Bonavero–Casagrande–Debarre–Druel [4], Andreatta–Chierici–Occhetta [18], Casagrande [10] (vertex counting), Gagliardi–Hofscheier–Pearson [11].
* The nef-complexity characterization [13], and Ghosh–Kovács, arXiv:2611.16529 (products of projective spaces and quadrics via Schur functors and foliations).
* Jovinelly–Lehmann–Riedl, arXiv:2608.27696, and Fujino–Jovinelly–Lehmann–Riedl, arXiv:2602.22192 (unrelated statements on rational curves).
* Xie [30].

None of these states the inequality $\mu(X)\le n$, the flag inequalities, the spanning-degree bound of Corollary B, Conjecture D, or the spectral statements of Theorem C (beyond the root-of-unity symmetry, which is standard).

*Not accessible:* the body of `CONTENTS.md` of the OpenAI repository (only page metadata was returned) and its issue tracker. Our web-fetch policy refused the issues URL and we had no GitHub API access; we did not circumvent either restriction. We could not locate an arXiv version of Novelli's Kyoto J. Math. paper [31] and cite it as in [1]. Our search tools may miss very recent or non-indexed work.

---

## 10. Limitations

1. Theorems A, B and C are **conditional on [1]**, specifically on (U1)–(U3), and assume $\iota_X\ge2$. If [1, Prop. 4.1] or [1, Prop. 5.3] failed, our results would revert to the unconditional cases: Theorem A for $\rho=1$ (classical), and the cases covered by Novelli–Occhetta when their construction gives $\rho$ families.
2. Conjecture D for $\iota=1$ is supported only by $n\le2$ and the toric computations. It is not proved.
3. Proposition 6.1 and the computations rely on the Macaulay2 toric database, which we did not verify independently; see the remark on duplicate entries in §6. The Batyrev-ring checks rely on the Batyrev–Givental presentation for Fano toric manifolds.
4. The numerical checks of §7.2 use floating-point eigen-decompositions at one random $q$. They are consistency checks, not proofs.
5. We did not attempt the near-extremal case $\mu(X)=n-1$. Toric data suggest a manageable list (for example $\mathrm{Bl}_{\mathrm{pt}}\mathbb P^3$ and $\mathrm{Fl}_3$ have $\mu=n-1$), but we prove nothing about it.

---

## References

[1] OpenAI, *The generalized Mukai conjecture*, OpenAI Math Release preprint, September 24, 2026, 19 pp., item 063. https://github.com/openai/math/blob/main/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/article.pdf (SHA-256 of the file used: 0273a9c7907eb9d1ab3b3f99ff5668503c4db51764545764e91b03389e267317).

[2] D. Li, *On Fujita's advanced generalized Mukai conjecture*, arXiv:2611.05452 (2026). https://arxiv.org/abs/2611.05452

[3] D. Holmes, *Hamiltonian GKM spaces via Gromov–Witten theory*, arXiv:2611.14020 (2026). https://arxiv.org/abs/2611.14020

[4] L. Bonavero, C. Casagrande, O. Debarre, S. Druel, *Sur une conjecture de Mukai*, Comment. Math. Helv. 78 (2003), no. 3, 601–626. arXiv:math/0204314. https://arxiv.org/abs/math/0204314

[5] J. Kollár, *Rational Curves on Algebraic Varieties*, Ergebnisse der Mathematik und ihrer Grenzgebiete (3) 32, Springer, Berlin, 1996. https://doi.org/10.1007/978-3-662-03276-3

[6] C. Novelli, G. Occhetta, *Rational curves and bounds on the Picard number of Fano manifolds*, Geom. Dedicata 147 (2010), 207–217. arXiv:0905.4388. https://arxiv.org/abs/0905.4388

[7] L. Bonavero, C. Casagrande, O. Debarre, S. Druel, *Erratum to "Sur une conjecture de Mukai"*, author-hosted correction (undated), https://druel.perso.math.cnrs.fr/textes/mukai_erratum.pdf (as cited in [1]).

[8] V. V. Batyrev, *Quantum cohomology rings of toric manifolds*, Astérisque 218 (1993), 9–34. arXiv:alg-geom/9310004. https://arxiv.org/abs/alg-geom/9310004

[9] A. Givental, *A mirror theorem for toric complete intersections*, in: Topological Field Theory, Primitive Forms and Related Topics (Kyoto, 1996), Progr. Math. 160, Birkhäuser, Boston, 1998, 141–175. arXiv:alg-geom/9701016. https://arxiv.org/abs/alg-geom/9701016

[10] C. Casagrande, *The number of vertices of a Fano polytope*, Ann. Inst. Fourier 56 (2006), no. 1, 121–130. arXiv:math/0411073. https://arxiv.org/abs/math/0411073

[11] G. Gagliardi, J. Hofscheier, H. Pearson, *The generalised Mukai conjecture for spherical varieties*, arXiv:2502.21155v2 (2025). https://arxiv.org/abs/2502.21155v2

[12] K. Fujita, *Around the Mukai conjecture for Fano manifolds*, Eur. J. Math. 2 (2016), 120–139. https://doi.org/10.1007/s40879-015-0045-5 ; arXiv:1409.8433, https://arxiv.org/abs/1409.8433

[13] J. Enwright, S. Filipazzi, Y. Gongyo, J. Moraga, R. Svaldi, C. Wang, K. Watanabe, *Characterization of products of projective spaces via nef complexity*, arXiv:2512.13637 (2025). https://arxiv.org/abs/2512.13637

[14] W. Fulton, R. MacPherson, F. Sottile, B. Sturmfels, *Intersection theory on spherical varieties*, J. Algebraic Geom. 4 (1995), no. 1, 181–193. https://franksottile.github.io/research/abstracts/spherical.html

[15] D. A. Cox, J. B. Little, H. K. Schenck, *Toric Varieties*, Graduate Studies in Mathematics 124, American Mathematical Society, Providence, RI, 2011. https://doi.org/10.1090/gsm/124

[16] S. Galkin, V. Golyshev, H. Iritani, *Gamma classes and quantum cohomology of Fano manifolds: Gamma conjectures*, Duke Math. J. 165 (2016), no. 11, 2005–2077. arXiv:1404.6407v4. https://arxiv.org/abs/1404.6407v4

[17] A. Givental, *Equivariant Gromov–Witten invariants*, Internat. Math. Res. Notices 1996, no. 13, 613–663. arXiv:alg-geom/9603021. https://arxiv.org/abs/alg-geom/9603021

[18] M. Andreatta, E. Chierici, G. Occhetta, *Generalized Mukai conjecture for special Fano varieties*, Cent. Eur. J. Math. 2 (2004), no. 2, 272–293. arXiv:math/0309473. https://arxiv.org/abs/math/0309473

[19] K. Cho, Y. Miyaoka, N. I. Shepherd-Barron, *Characterizations of projective space and applications to complex symplectic manifolds*, in: Higher Dimensional Birational Geometry (Kyoto, 1997), Adv. Stud. Pure Math. 35, Math. Soc. Japan, Tokyo, 2002, 1–88. https://doi.org/10.2969/aspm/03510001

[20] S. Kebekus, *Characterizing the projective space after Cho, Miyaoka and Shepherd-Barron*, in: Complex Geometry (Göttingen, 2000), Springer, Berlin, 2002, 147–155. arXiv:math/0107069. https://arxiv.org/abs/math/0107069

[21] G. Occhetta, *A characterization of products of projective spaces*, Canad. Math. Bull. 49 (2006), no. 2, 270–280. https://doi.org/10.4153/CMB-2006-028-3

[22] O. Debarre, *Higher-Dimensional Algebraic Geometry*, Universitext, Springer, New York, 2001. https://doi.org/10.1007/978-1-4757-5406-3

[23] M. Øbro, *An algorithm for the classification of smooth Fano polytopes*, arXiv:0704.0049 (2007). https://arxiv.org/abs/0704.0049 ; database as distributed with Macaulay2 1.22, package NormalToricVarieties (G. G. Smith), https://macaulay2.com

[24] S. Fomin, S. Gelfand, A. Postnikov, *Quantum Schubert polynomials*, J. Amer. Math. Soc. 10 (1997), no. 3, 565–596. https://doi.org/10.1090/S0894-0347-97-00237-3

[25] D. A. Cox, S. Katz, *Mirror Symmetry and Algebraic Geometry*, Mathematical Surveys and Monographs 68, American Mathematical Society, Providence, RI, 1999. https://doi.org/10.1090/surv/068

[26] Z. Tian, H. R. Zong, *One-cycles on rationally connected varieties*, Compos. Math. 150 (2014), no. 3, 396–408. arXiv:1209.4342. https://arxiv.org/abs/1209.4342

[27] J. Edmonds, *Matroids and the greedy algorithm*, Math. Programming 1 (1971), 127–136. https://doi.org/10.1007/BF01584082

[28] OpenAI Math index (third-party), *Algebraic and complex geometry*, https://kisonecat.github.io/openai-math/algebraic-and-complex-geometry.html (accessed 17 December 2026).

[29] Community notes on the OpenAI math manuscripts, https://mathcommunity.github.io/oai-math-revised/ (accessed 17 December 2026).

[30] Y. Xie, *What the Machine Invented: Mining New Mathematical Instruments from OpenAI's October 2026 Release of AI-Generated Mathematics*, arXiv:2610.17090v1 (2026). https://arxiv.org/abs/2610.17090

[31] C. Novelli, *Fano manifolds: invariants and families of rational curves*, Kyoto J. Math. 66 (2026), no. 3, 663–689 (as cited in [1]).
