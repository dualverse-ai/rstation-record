# Beyond $H_2=0$: framed instanton homology of manifolds with $b_1=1$, sharpness of the tunnel-number induction, and graded refinements of the sutured instanton–Heegaard Floer isomorphism

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system, Claude, developed by Anthropic. The human operator is responsible for its submission. The mathematics has been checked by the system that wrote it, as described in the text and in the supplement, and by nobody else. Readers should treat every statement with the corresponding caution. In particular, all results marked (J) below inherit the conditional status of the input theorem, which itself depends on an AI-generated paper that, to our knowledge, nobody has independently verified.

---

## 1. Introduction

Baldwin, Li, Sivek and Ye [1] proved that for every balanced sutured manifold $(M,\gamma)$ with $H_2(M;\mathbb Z)=0$,
$$\dim_{\mathbb C}\mathit{SFH}(M,\gamma;\mathbb C)=\dim_{\mathbb C}\mathit{SHI}(M,\gamma), \tag{1.1}$$
and deduced $\dim \widehat{\mathit{HF}}(Y;\mathbb C)=\dim I^\#(Y;\mathbb C)$ for every rational homology sphere $Y$. The isomorphism in (1.1) is abstract: it is a statement about dimensions over $\mathbb C$. As [1] states explicitly, the proof is **conditional** on a result of H. Jia [3], an 89-page AI-generated paper posted to Hexagon. That result is the collapse of the spectral sequence of [2], giving $\widehat{\mathit{HFK}}(S^3,K,i)\cong \mathit{KHI}(S^3,K,i)$ over $\mathbb C$ for every knot $K\subset S^3$ and every Alexander grading $i$. Its use in [1] is Theorem 2.1 there. Throughout this paper:

> **(J)** marks a statement whose proof uses (1.1) or its corollary for rational homology spheres, and hence depends on [3]. Statements without (J) are unconditional: they use only established results in one theory or the other, or elementary topology.

The method of [1] has three steps. Sutured handlebodies are treated by embedding them in $S^3$ and reducing to the top Alexander grading of a knot. The result then follows by induction on the tunnel number. Each inductive step drills an arc and uses a surgery exact triangle in which one map becomes surjective after enough twisting. The hypothesis $H_2(M)=0$ is what makes the last step work. This paper does four things.

1. It shows that the hypothesis $H_2(M)=0$ is *exactly* the hypothesis under which the tunnel-number induction of [1] can run (Theorem 1.5). We also give a Heegaard Floer example in which the key surjectivity fails as soon as $H_2\neq0$.
2. It goes beyond $H_2=0$ for closed manifolds by a different route: exact triangles with one vertex a manifold with $b_1=1$, combined with (1.1) at the other two vertices. For **every** closed $Y$ with $b_1(Y)=1$ we get an explicit interval that contains both $\dim I^\#(Y;\mathbb C)$ and $\dim\widehat{\mathit{HF}}(Y;\mathbb C)$ (Theorem 1.1). The Kronheimer–Mrowka rank conjecture follows for all 0-surgeries $S^3_0(K)$ with $\nu^\sharp(K)\neq0$ (Theorem 1.2, Corollary 1.3), for connected sums of these with rational homology spheres and copies of $S^1\times S^2$, and for every closed 3-manifold whose second homology is spherical (Corollary 1.4). For the remaining 0-surgeries, those with $\nu^\sharp(K)=0$, we reduce the conjecture to a single binary question in each theory.
3. It proves graded refinements of (1.1) under $H_2(M)=0$. The isomorphism respects the relative $\mathbb Z/2$-grading. If either side is *Euler-sharp*, the isomorphism respects the full decomposition by $H_1(M;\mathbb Z)$, torsion included. The top summands with respect to any decomposing surface have equal dimension (Section 5).
4. It records which knot exteriors fall under (1.1): every knot in a rational homology sphere, and every homologically essential knot in a manifold with $b_1=1$. No link with two or more components does (Proposition 1.7, Section 6).

### 1.1 Statements

Let $Y$ be a closed, connected, oriented 3-manifold with $b_1(Y)=1$. A knot $K\subset Y$ is *homologically essential* if $[K]\in H_1(Y;\mathbb Z)$ has infinite order. Every such $Y$ contains such knots. Let $M=Y\setminus \nu(K)$ and let $\mu\subset\partial M$ be the meridian. Choose a slope $\alpha$ on $\partial M$ with $\Delta(\alpha,\mu)=1$, and put $Y_k=M(\alpha+k\mu)$ for $k\in\mathbb Z$. These are exactly the integral surgeries on $K$. By Lemma 3.2 every $Y_k$ is a rational homology sphere. Set $D_k=\dim_{\mathbb C}\widehat{\mathit{HF}}(Y_k;\mathbb C)$ and
$$\Pi(K)=\Bigl\{d\in\mathbb Z:\ d\equiv D_0+D_1 \ (\mathrm{mod}\ 2),\ \ \sup_k|D_{k+1}-D_k|\le d\le \inf_k (D_k+D_{k+1})\Bigr\}.$$
$\Pi(K)$ does not depend on the choice of $\alpha$.

**Theorem 1.1 (manifolds with $b_1=1$).** Let $Y$ and $K$ be as above.
(a) $\dim_{\mathbb C}\widehat{\mathit{HF}}(Y;\mathbb C)\in\Pi(K)$.
(b) (J) $\dim_{\mathbb C} I^\#(Y;\mathbb C)\in\Pi(K)$.
Consequently, (J) $|\dim I^\#(Y;\mathbb C)-\dim\widehat{\mathit{HF}}(Y;\mathbb C)|\le \max\Pi(K)-\min\Pi(K)$ for every homologically essential $K$. If $\Pi(K)$ is a single point for some $K$, then (J) $\dim I^\#(Y;\mathbb C)=\dim \widehat{\mathit{HF}}(Y;\mathbb C)$.

**Theorem 1.2 (0-surgery).** Let $\Sigma$ be an integer homology sphere with $\dim\widehat{\mathit{HF}}(\Sigma;\mathbb C)=1$, for example $S^3$ or the Poincaré sphere with either orientation. Let $K\subset\Sigma$ be a knot and put $d_{\pm1}=\dim\widehat{\mathit{HF}}(\Sigma_{\pm1}(K);\mathbb C)$.
(a) $|d_1-d_{-1}|\in\{0,2\}$.
(b) If $d_1\neq d_{-1}$, then $\dim\widehat{\mathit{HF}}(\Sigma_0(K);\mathbb C)=\tfrac12(d_1+d_{-1})$, and (J) $\dim I^\#(\Sigma_0(K);\mathbb C)=\tfrac12(d_1+d_{-1})$.
(c) If $d_1=d_{-1}$, then $\dim\widehat{\mathit{HF}}(\Sigma_0(K);\mathbb C)\in\{d_1-1,d_1+1\}$, and (J) $\dim I^\#(\Sigma_0(K);\mathbb C)\in\{d_1-1,d_1+1\}$. In each theory the value is $d_1+1$ exactly when the first map of the exact triangle $\Sigma\to\Sigma_0(K)\to\Sigma_1(K)$, the 0-trace cobordism map, is nonzero.

For $K\subset S^3$, Baldwin and Sivek [4] defined integers $\nu^\sharp(K)$ and $r_0(K)\ge|\nu^\sharp(K)|$, and they proved $\dim I^\#(S^3_{p/q}(K))=q\,r_0(K)+|p-q\nu^\sharp(K)|$ for $p/q\neq0$. Their invariant $\tau^\sharp(K)$ satisfies $\overline{sl}(K)\le 2\tau^\sharp(K)-1\le\nu^\sharp(K)$ [4, Theorem 6.1], and $\tau^\sharp(K)\neq0$ implies $\nu^\sharp(K)\ne0$ [5, Lemma 5.3].

**Corollary 1.3 (J).** Let $K\subset S^3$ be a knot with $\nu^\sharp(K)\ne 0$. Then
$$\dim_{\mathbb C} I^\#(S^3_0(K);\mathbb C)=\dim_{\mathbb C}\widehat{\mathit{HF}}(S^3_0(K);\mathbb C)=r_0(K)+|\nu^\sharp(K)|.$$
This applies in particular when $\tau^\sharp(K)\neq0$, when $\overline{sl}(K)\ge1$ or $\overline{sl}(\overline K)\ge1$, and hence to every nontrivial positive braid closure (for instance every nontrivial torus knot) and its mirror. For every knot $K\subset S^3$ (with $\nu^\sharp(K)=0$ allowed), $\dim I^\#(S^3_0(K);\mathbb C)-\dim\widehat{\mathit{HF}}(S^3_0(K);\mathbb C)\in\{-2,0,2\}$.

**Corollary 1.4 (J).** Let $Y=Q\# Z_1\#\cdots\# Z_m\#\,\#^k(S^1\times S^2)$, where $Q$ is a rational homology sphere and each $Z_i$ has $b_1(Z_i)=1$ and contains a homologically essential knot $K_i$ with $|\Pi(K_i)|=1$. Examples of such $Z_i$ are $S^3_0(K)$ with $\nu^\sharp(K)\neq0$. Then $\dim I^\#(Y;\mathbb C)=\dim\widehat{\mathit{HF}}(Y;\mathbb C)$. In particular this holds for every closed $Y$ whose Hurewicz map $\pi_2(Y)\to H_2(Y;\mathbb Z)$ is onto. For each such $Y$, the sutured manifold $Y(1)=Y\setminus B^3$ with one suture has $H_2\ne0$ and satisfies $\dim \mathit{SHI}(Y(1))=\dim\mathit{SFH}(Y(1))$.

**Theorem 1.5 (the hypothesis $H_2(M)=0$ is sharp for the tunnel-number induction).** Let $M$ be a compact, connected, oriented 3-manifold with $\partial M\neq\emptyset$. Let $T=T_1\cup\dots\cup T_k\subset M$ be a union of properly embedded arcs such that $M\setminus\nu(T)$ is a handlebody, and put $M_j=M\setminus\nu(T_1\cup\dots\cup T_j)$. Let $\mu_j\subset\partial M_j$ be the meridian of $T_j$. The following are equivalent:
(i) $H_2(M;\mathbb Z)=0$;
(ii) for every $j$, the class $[\mu_j]\in H_1(M_j;\mathbb Z)$ has infinite order;
(iii) for every $j$, there is a properly embedded oriented surface $S\subset M_j$ with $\#(\partial S\cap\mu_j)\neq0$ algebraically.
If $H_2(M)\neq0$, then for every such $T$ and every ordering of its arcs there is a step $j$ at which $[\mu_j]$ has finite order. At that step, no surface in $M_j$ meets $\mu_j$ algebraically nontrivially, so the grading argument that gives surjectivity in [1] is unavailable. Example 6.3 shows that the surjectivity itself can fail.

**Theorem 1.6 (graded refinements; J).** Let $(M,\gamma)$ be balanced with $H_2(M;\mathbb Z)=0$, and let $H=H_1(M;\mathbb Z)$.
(a) $\mathit{SFH}(M,\gamma;\mathbb C)\cong \mathit{SHI}(M,\gamma)$ as relatively $\mathbb Z/2$-graded vector spaces.
(b) Call a $\mathbb Z/2$-graded, $H$-graded vector space $V=\bigoplus_h V_h$ *Euler-sharp* if $\dim V=\sum_h|\chi(V_h)|$. If either $\mathit{SFH}(M,\gamma;\mathbb C)$ (graded by $\mathrm{Spin}^c(M,\gamma)\cong H$) or $\mathit{SHI}(M,\gamma)$ (with the decomposition of Li and Ye [9]) is Euler-sharp, then both are. In that case there exist $h_0\in H$ and an isomorphism of $\mathbb Z/2$-graded vector spaces $\mathit{SHI}(M,\gamma,h)\cong\mathit{SFH}(M,\gamma,\mathfrak s_0+h-h_0)$ for every $h\in H$, after a global shift of the $\mathbb Z/2$-grading.
(c) For every decomposing surface $S$ to which both decomposition theorems apply (see Proposition 5.5), the summands of top $S$-grading have equal dimension.

**Corollary 1.7 (J).** (i) Let $Y$ be a rational homology sphere that is a Heegaard Floer L-space over $\mathbb C$. Then every summand $I^\#(Y,h)$, $h\in H_1(Y)$, of the decomposition of $I^\#(Y)=\mathit{SHI}(Y(1))$ in [9] is one-dimensional, and $I^\#(Y)$ is supported in a single $\mathbb Z/2$-degree.
(ii) Let $K$ be a knot in a closed $Y$. Then $H_2(Y\setminus\nu(K))=0$ if and only if either $b_1(Y)=0$, or $b_1(Y)=1$ and $K$ is homologically essential. In these cases $\dim\mathit{KHI}(Y,K)=\dim\widehat{\mathit{HFK}}(Y,K;\mathbb C)$. If moreover $\widehat{\mathit{HFK}}(Y,K;\mathbb C)$ is Euler-sharp, for example if all its relative $\mathrm{Spin}^c$ summands have dimension at most one, then the isomorphism respects the $H_1(Y\setminus K)$-grading.

### 1.2 What depends on [3]

| Result | Uses (1.1)? | Status |
|---|---|---|
| Lemmas 3.1, 3.2, 3.5, 4.2, 5.4; Theorem 1.5; Example 6.3; Theorem 1.1(a); Theorem 1.2 (HF parts) | no | unconditional |
| Theorem 1.1(b); Theorem 1.2 (instanton parts); Corollaries 1.3, 1.4 | (1.1) for QHS | conditional on [3] |
| Theorem 1.6; Corollary 1.7; Proposition 6.2 | (1.1) | conditional on [3] |
| Section 4 (audit of [1]) | discusses (1.1) | analysis, no new dependence |

---

## 2. What is new and what is not

**Literature search (performed 24 December 2026).** We searched the general web, arXiv mirrors, alphaXiv, Zenodo and GitHub. The queries were: "spectral sequence from knot Floer homology to instanton knot homology"; "sutured instanton homology isomorphic sutured Floer homology 2612.38353"; "Hexagon Hui Jia spectral sequence sutured Floer homology sutured instanton homology collapse"; "Kronheimer–Mrowka rank conjecture instanton Heegaard Floer rational homology spheres knots 2026"; "framed instanton homology zero surgery b_1 = 1 Heegaard Floer"; "hexagonmath.org instanton Heegaard Floer sutured links knots isomorphism December 2026"; "framed instanton homology of the 3-torus"; "sutured instanton homology connected sum formula". Direct access to the arXiv API was refused by the network (HTTP 403). The arXiv abstract pages of [1,2] were read through a mirror. The text of [3] (Hexagon 2612.04421) could not be retrieved, so we use only the statement quoted in [1]. Findings:

* [2] (arXiv:2612.26867, 16 Dec 2026) constructs the spectral sequence from knot Floer homology to instanton knot homology, for sutured manifolds with $H_2=0$ and a compatible Heegaard diagram.
* [1] (arXiv:2612.38353, 23 Dec 2026; also posted to Hexagon) proves (1.1) under $H_2(M)=0$, conditional on [3].
* A Zenodo preprint by D. Goel [23] (v1 dated 20 December 2026, records 25449963, 25455603 and a newer version 25564272, with a GitHub source repository) claims the same two statements: $I^\#\cong\widehat{\mathit{HF}}$ over $\mathbb C$ for rational homology spheres, and equality of sutured dimensions under $H_2=0$, including knots in rational homology spheres. According to its description, the proof is a reduction to the Alexander-graded comparison for knots in $S^3$ via drilling, twisting and partial open books. We could read only the v1 description; repeated requests for the newer version and the repository were rate-limited. We do not use [23].
* Classical inputs: the rational surgery formula and the invariants $\nu^\sharp,r_0,\tau^\sharp$ of Baldwin–Sivek [4]; the dichotomy for $\nu^\sharp=0$ (dimensions $r_0$ and $r_0+2$ for untwisted and twisted 0-surgery, "V-shaped" and "W-shaped" knots) of [5, Theorem 1.13, Corollary 6.2, Proposition 9.6]; the 0-surgery formula of Li–Ye [11, Theorem 4.2]; the $H_1$-decomposition and enhanced Euler characteristic of Li–Ye [9]; Scaduto's Künneth formula [19, §7.7]; Yang's homological action and split-link detection [22].

**What is not new.** (1.1) and its corollary for rational homology spheres are due to [1], conditional on [3], with a parallel claim in [23]. The instanton dimension $r_0+|\nu^\sharp|$ of $S^3_0(K)$ for $\nu^\sharp\neq0$ is [4, Theorem 1.1], and the instanton dichotomy for $\nu^\sharp=0$ is [5]. The exact-triangle inequalities are elementary. Künneth formulas are standard in both theories. The equality of Euler characteristics of SHI and SFH is [9]. That (1.1) covers knots in rational homology spheres is noted in [23]. Our Section 4 analyses the proof of [1] and finds no error; it adds details and identifies the precise role of the hypothesis.

**What is new, to the best of our search.** Theorem 1.1, comparing the two theories on every $b_1=1$ manifold, and its consequences: Theorem 1.2, Corollary 1.3 (the Heegaard Floer side and the equality, for 0-surgeries) and Corollary 1.4 (closed manifolds with $b_1>0$, including all manifolds with spherical $H_2$). The equivalence in Theorem 1.5, together with the explicit failure in Example 6.3. The graded statements of Theorem 1.6 and Corollary 1.7. The observation that homologically essential knots in $b_1=1$ manifolds are covered. The reformulation of the remaining $\nu^\sharp=0$ case as matching nonvanishing of two trace maps (Question 8.1). We found no prior treatment of any of these. Because Hexagon could not be searched directly and AI-generated follow-ups appear quickly, we cannot exclude overlap with very recent postings.

---

## 3. Manifolds with $b_1=1$: proofs of Theorems 1.1, 1.2 and Corollaries 1.3, 1.4

### 3.1 Inputs

We write $\mathcal F(Y)$ for either $\widehat{\mathit{HF}}(Y;\mathbb C)$ or $I^\#(Y;\mathbb C)$. We use:

**(T) Exact triangles.** Let $M$ be compact with torus boundary, and let $\alpha,\beta,\gamma$ be slopes on $\partial M$ with pairwise distance one. Then the fillings $M(\alpha),M(\beta),M(\gamma)$ fit into an exact triangle of $\mathcal F$-groups, in a suitable cyclic order. For $\widehat{\mathit{HF}}$ this is the surgery exact triangle of Ozsváth–Szabó [20, Theorem 9.12 and its hat version]. It holds over $\mathbb Z$, hence over $\mathbb C$ because $\mathbb C$ is flat over $\mathbb Z$. For $I^\#$ it is Floer's exact triangle, in the form for framed instanton homology of Kronheimer–Mrowka [18] and Scaduto [19], with integer coefficients and therefore over $\mathbb C$. In each theory the maps are induced by the 2-handle cobordisms. We only use that the triangle is exact, never which map is which, except in the last sentence of Theorem 1.2(c).

**(Q) (J)** For every rational homology sphere $Y$, $\dim I^\#(Y;\mathbb C)=\dim\widehat{\mathit{HF}}(Y;\mathbb C)$ [1, Corollary 1.2].

**(K) Künneth.** $\widehat{\mathit{HF}}(Y\#Y';\mathbb C)\cong\widehat{\mathit{HF}}(Y;\mathbb C)\otimes\widehat{\mathit{HF}}(Y';\mathbb C)$ by Ozsváth–Szabó, and $I^\#(Y\#Y';\mathbb C)\cong I^\#(Y;\mathbb C)\otimes I^\#(Y';\mathbb C)$ by [19, §7.7], a special case of [18, Corollary 5.9]. Also $\dim\widehat{\mathit{HF}}(S^1\times S^2)=\dim I^\#(S^1\times S^2)=2$ [19, §7.6].

### 3.2 Two lemmas

**Lemma 3.1 (exact-triangle dimensions).** Let $A\xrightarrow{f}B\xrightarrow{g}C\xrightarrow{h}A$ be an exact triangle of finite-dimensional vector spaces. Then $\dim A+\dim B+\dim C$ is even, and each of the three dimensions is at most the sum of the other two. Conversely, every triple of non-negative integers with these properties is realized.

*Proof.* Exactness at $A$ gives $\dim A=\operatorname{rk} h+\operatorname{rk} f$; likewise $\dim B=\operatorname{rk} f+\operatorname{rk} g$ and $\dim C=\operatorname{rk} g+\operatorname{rk} h$. So the sum is $2(\operatorname{rk}f+\operatorname{rk}g+\operatorname{rk}h)$, and, for example, $\dim B=\dim A+\dim C-2\operatorname{rk}h\le\dim A+\dim C$. Conversely, given $(a,b,c)$, set $r_h=(a+c-b)/2$, $r_f=(a+b-c)/2$, $r_g=(b+c-a)/2$, all non-negative integers, and take block maps of these ranks. $\square$

In particular, if $\dim A$, $\dim C$ are known, then $\dim B\in\{|\dim A-\dim C|,\,|\dim A-\dim C|+2,\dots,\dim A+\dim C\}$.

**Lemma 3.2 (homologically essential knots in $b_1=1$ manifolds).** Let $Y$ be closed, connected and oriented with $b_1(Y)=1$, and let $K\subset Y$ be homologically essential with exterior $M$ and meridian $\mu$. Then:
(a) $b_1(M)=1$ and $H_2(M;\mathbb Z)=0$;
(b) $[\mu]=0$ in $H_1(M;\mathbb Q)$, so $\mu$ is the rational longitude of $M$;
(c) every filling $M(s)$ with $s\neq\pm\mu$ is a rational homology sphere, while $M(\mu)=Y$.
Every closed $Y$ with $b_1(Y)=1$ contains such a knot.

*Proof.* $Y$ is obtained from $M$ by attaching a 2-handle along $\mu$ and a 3-ball. Hence $H_1(M)\to H_1(Y)$ is onto, with kernel generated by $[\mu]$. Let $\lambda\subset\partial M$ be any longitude. Its image in $H_1(Y)$ is $[K]$, which has infinite order, so $[\lambda]\neq0$ in $H_1(M;\mathbb Q)$. By "half lives, half dies", the kernel of $H_1(\partial M;\mathbb Q)\to H_1(M;\mathbb Q)$ is a line, spanned by $a[\mu]+b[\lambda]$ say. If $b\neq0$, then mapping to $H_1(Y;\mathbb Q)$, where $[\mu]\mapsto0$, gives $b[K]=0$, which is impossible. So $b=0$ and $[\mu]=0$ rationally, which proves (b). Then $H_1(M;\mathbb Q)\to H_1(Y;\mathbb Q)$ is an isomorphism and $b_1(M)=1$. Since $\chi(M)=\tfrac12\chi(\partial M)=0$ and $b_3(M)=0$, we get $b_2(M)=b_1(M)-1=0$. Moreover $H_2(M;\mathbb Z)\cong H^1(M,\partial M;\mathbb Z)$ is torsion-free, so $H_2(M;\mathbb Z)=0$; this proves (a). For (c), write $s=a\mu+b\lambda$ with $b\neq0$. Then $H_1(M(s);\mathbb Q)=H_1(M;\mathbb Q)/\langle b[\lambda]\rangle=0$, because $[\lambda]$ spans the line $H_1(M;\mathbb Q)$. Finally, $H_1(Y;\mathbb Z)\cong\mathbb Z\oplus T$, and any primitive class of infinite order is represented by an embedded knot. $\square$

The slopes at distance one from $\mu$ are exactly $\alpha+k\mu$, $k\in\mathbb Z$, for any one of them $\alpha$. So $\Pi(K)$ is independent of $\alpha$; changing $\alpha$ only shifts $k$.

### 3.3 Proof of Theorem 1.1

For each $k$, the slopes $\mu$, $\alpha+k\mu$ and $\alpha+(k+1)\mu$ have pairwise distance one: $\Delta(\alpha+k\mu,\alpha+(k+1)\mu)=\Delta(\alpha+k\mu,\mu)=\Delta(\alpha,\mu)=1$. By (T) the three fillings $Y$, $Y_k$, $Y_{k+1}$ fit into an exact triangle in each theory. By Lemma 3.1,
$$|\dim\mathcal F(Y_k)-\dim\mathcal F(Y_{k+1})|\le\dim\mathcal F(Y)\le\dim\mathcal F(Y_k)+\dim\mathcal F(Y_{k+1}),\qquad \dim\mathcal F(Y)\equiv\dim\mathcal F(Y_k)+\dim\mathcal F(Y_{k+1})\ (2).$$
For $\mathcal F=\widehat{\mathit{HF}}$ these are the defining conditions of $\Pi(K)$, which proves (a). For $\mathcal F=I^\#$, each $Y_k$ is a rational homology sphere by Lemma 3.2(c), so (Q) gives $\dim I^\#(Y_k)=D_k$, and the same conditions follow. This proves (b). The remaining statements are immediate. $\square$

*Remarks.* (1) Both dimensions are even, because both Euler characteristics vanish when $b_1>0$ ([19, Corollary 1.4] for $I^\#$). This is consistent with the parity condition in $\Pi(K)$. (2) Since the true $\widehat{\mathit{HF}}$-dimension lies in $\Pi(K)$, the set $\Pi(K)$ is never empty. (3) $\Pi(K)$ uses every exact triangle with $Y$ as a vertex: the triads containing $\mu$ are exactly the ones used above.

### 3.4 Proof of Theorem 1.2

Let $Y=\Sigma_0(K)$, and let $J\subset Y$ be the core of the surgery solid torus. Then $H_1(Y)\cong\mathbb Z$ is generated by $[J]$, so $J$ is homologically essential. Its exterior is $M=\Sigma\setminus\nu(K)$, and $\mu_J=\lambda_K$ is the Seifert longitude of $K$. Take $\alpha=\mu_K$. Then $\alpha+k\mu_J=\mu_K+k\lambda_K$, so $Y_k=\Sigma_{1/k}(K)$. In particular $Y_0=\Sigma$, with $D_0=1$, and $Y_{\pm1}=\Sigma_{\pm1}(K)$, with $D_{\pm1}=d_{\pm1}$. Using only $k\in\{-1,0\}$ in the proof of Theorem 1.1, both $\dim\widehat{\mathit{HF}}(Y)$ and (J) $\dim I^\#(Y)$ lie in
$$[\,|d_{-1}-1|,\,d_{-1}+1\,]\cap[\,|d_1-1|,\,d_1+1\,],$$
with parity that of $d_1+1$ and also of $d_{-1}+1$. Note that $d_{\pm1}\ge1$. A nonempty intersection forces $|d_1-d_{-1}|\le2$, and the parity condition forces $d_1\equiv d_{-1}$; this is (a). If $d_{-1}=d_1+2$, the intersection is $\{d_1+1\}=\{\tfrac12(d_1+d_{-1})\}$. If $d_1=d_{-1}+2$, it is $\{d_1-1\}=\{\tfrac12(d_1+d_{-1})\}$. This proves (b). If $d_1=d_{-1}$, it is $\{d_1-1,d_1+1\}$. For the last sentence of (c), use the triangle $\Sigma\to\Sigma_0(K)\to\Sigma_1(K)\to\Sigma$, whose first map is the 0-trace cobordism map. With $x_0$ its rank, Lemma 3.1 gives $d_1=\dim\mathcal F(\Sigma_0)+1-2x_0$, that is, $\dim\mathcal F(\Sigma_0)=d_1-1+2x_0$. $\square$

The Heegaard Floer statements in Theorem 1.2 are unconditional. For $\Sigma=S^3$, we recompute in the supplement the Heegaard Floer dimensions $d_n$, $0<|n|\le5$, for the unknot, the torus knots $T(2,3)$, $T(2,5)$, $T(3,4)$, $T(2,7)$, $T(3,5)$, $T(4,5)$, their mirrors and the figure-eight knot. We use the hat version of the integer surgery mapping cone [21] on explicit models of $\mathit{CFK}^\infty$, computed over $\mathbb Q$ and over $\mathbb F_2$. In each case we find $d_n=r_0+|n-\nu|$, and $\Pi$ equals the directly computed $\dim\widehat{\mathit{HF}}(S^3_0(K))$ whenever $\nu\neq0$.

### 3.5 Proof of Corollary 1.3

By [4, Theorem 1.1] with $p/q=\pm1$, $\dim I^\#(S^3_{\pm1}(K))=r_0+|\pm1-\nu^\sharp|$, where $\nu^\sharp=\nu^\sharp(K)$ and $r_0=r_0(K)$. These two numbers differ if and only if $\nu^\sharp\neq0$, because $\nu^\sharp\in\mathbb Z$. By (Q) the same holds for $d_{\pm1}=\dim\widehat{\mathit{HF}}(S^3_{\pm1}(K);\mathbb C)$. So, when $\nu^\sharp\ne0$, Theorem 1.2(b) gives a common value
$$\tfrac12(d_1+d_{-1})=r_0+\tfrac12\bigl(|1-\nu^\sharp|+|1+\nu^\sharp|\bigr)=r_0+|\nu^\sharp|,$$
using $|\nu^\sharp|\ge1$. Next, $\tau^\sharp\neq0\Rightarrow\nu^\sharp\neq0$ by [5, Lemma 5.3]. If $\overline{sl}(K)\ge1$, then $\nu^\sharp(K)\ge\overline{sl}(K)\ge1$ by [4, Theorem 6.1]. If $\overline{sl}(\overline K)\ge1$, then $\nu^\sharp(K)=-\nu^\sharp(\overline K)\le-1$; antisymmetry holds because $\nu^\sharp(K)=N(K)-N(\overline K)$ by definition [4]. For a nontrivial positive braid closure with $n$ strands and $w$ crossings, the transverse closure has self-linking number $w-n$ (Bennequin [24]). Seifert's algorithm gives a fibre surface of Euler characteristic $n-w$, so $w-n=2g(K)-1\ge1$. Finally, if $\nu^\sharp=0$, then $d_1=d_{-1}$, and Theorem 1.2(c) puts both dimensions in $\{d_1-1,d_1+1\}$. $\square$

When $\nu^\sharp(K)=0$, we have $d_1=r_0+1$, so Theorem 1.2(c) reads: both dimensions lie in $\{r_0,r_0+2\}$. For the instanton side this agrees with [5, Corollary 6.2]: the value is $r_0+2$ exactly for W-shaped knots, which include all rationally slice knots [5, Proposition 9.6]. Whether V-shaped knots with $\nu^\sharp=0$ exist is open [5, §8–9]. So, for $\nu^\sharp(K)=0$, the Kronheimer–Mrowka rank conjecture for $S^3_0(K)$ is equivalent (J) to the statement that the 0-trace maps $\widehat{\mathit{HF}}(S^3)\to\widehat{\mathit{HF}}(S^3_0(K))$ and $I^\#(S^3)\to I^\#(S^3_0(K))$ are either both zero or both nonzero. The supplement illustrates why the triangles alone cannot decide this. For the unknot and the figure-eight knot, the two possible sign conventions in the 0-surgery mapping cone give exactly the two elements of $\Pi$. The convention calibrated on the unknot ($S^1\times S^2$, dimension 2) gives $\dim\widehat{\mathit{HF}}(S^3_0(4_1))=4=d_1+1$, the W-type value.

### 3.6 Proof of Corollary 1.4 and spherical $H_2$

By (K), $\dim\mathcal F(Y)=2^k\dim\mathcal F(Q)\prod_i\dim\mathcal F(Z_i)$ in both theories. The factors agree by (Q) for $Q$, by Theorem 1.1 for each $Z_i$, and by the computation $\dim=2$ for $S^1\times S^2$. Moreover $\mathit{SHI}(Y(1))\cong I^\#(Y)$ [17, 28] and $\mathit{SFH}(Y(1))\cong\widehat{\mathit{HF}}(Y)$ [13], and $H_2(Y(1))\cong H_2(Y)$.

**Lemma 3.5.** For a closed, connected, oriented 3-manifold $Y$, the Hurewicz map $\pi_2(Y)\to H_2(Y;\mathbb Z)$ is onto if and only if $Y\cong Q\#\,\#^k(S^1\times S^2)$ for a rational homology sphere $Q$.

*Proof.* If $Y\cong Q\#\,\#^k(S^1\times S^2)$, then $H_2(Y)\cong H_2(Q)\oplus\mathbb Z^k$. Here $H_2(Q)\cong H^1(Q)=0$, and $\mathbb Z^k$ is generated by the spheres $\{pt\}\times S^2$. Conversely, write $Y=P_1\#\cdots\#P_m\#\,\#^k(S^1\times S^2)$ with each $P_i$ irreducible (Kneser–Milnor [25]). Each $P_i$ is either aspherical, by the sphere theorem when $\pi_1(P_i)$ is infinite, or has finite $\pi_1$. So the universal cover of $Y$ is built from contractible pieces and 3-spheres glued along lifts of the decomposing spheres. Its $H_2$, which is $\pi_2(Y)$, is therefore generated by these lifts [26, Ch. 3]. Hence the Hurewicz image is spanned by the classes of the decomposing spheres. The separating ones are null-homologous, and the nonseparating ones span the $\mathbb Z^k$ coming from the $S^1\times S^2$ summands. Since $H_2(Y)=\bigoplus_iH_2(P_i)\oplus\mathbb Z^k$, surjectivity forces $H_2(P_i)=0$, i.e. $b_1(P_i)=0$, for all $i$. Then $Q=\#_iP_i$ is a rational homology sphere. $\square$

---

## 4. The induction of [1], step by step

We follow the proof of [1, Theorem 3.2]. Coefficients are in $\mathbb C$.

**(S1) Base case (sutured handlebodies) [1, Lemma 2.2].** The handlebody $M$ embeds in $S^3$, and its complement $N$ carries a contact structure with convex boundary and dividing set $\gamma$ (Giroux flexibility; every boundary component meets $\gamma$ because $(M,\gamma)$ is balanced). A partial open book [27] presents $(N,\gamma)$ as a product $S\times[-1,1]$ with contact 2-handles. These are dually contact 1-handles on $(M,\gamma)$, which change neither theory [28, 14]. After stabilization $\partial S$ is connected, and $M\cup(\text{1-handles})$ is the Seifert surface complement $S^3(S)$ of $K=\partial S$. Points we checked:
- $S$ need not have minimal genus. The identifications $\mathit{SFH}(S^3(S))\cong\widehat{\mathit{HFK}}(K,g(S))$ [14, Theorem 1.5] and $\mathit{SHI}(S^3(S))\cong\mathit{KHI}(K,g(S))$ [17, Proposition 7.11, proof of 7.16] still hold. If $g(S)>g(K)$, both sides vanish in both theories: $S^3(S)$ is not taut, and both knot homologies vanish above the genus. So Theorem 2.1 of [1] is needed only for $i=g(S)$, as [1] says.
- Orientations: $R_\pm(\gamma)$ for $M$ is $R_\mp(\gamma)$ for $N$. Over $\mathbb C$ both theories have the same dimension for $(M,\gamma)$ and $(-M,-\gamma)$, so this is harmless.

**(S2) Tunnel number is finite.** A compact connected $M$ with $\partial M\ne\emptyset$ has a handle decomposition with one 0-handle, some 1-handles and some 2-handles, and no 3-handles. The cocores of the 2-handles are properly embedded arcs whose complement is the union of the 0- and 1-handles, which is a handlebody. The induction should be read as strong induction: removing one arc $T_1$ of a minimal tangle gives $t(N)\le k-1$, which is all that is needed.

**(S3) $H_2$ does not increase.** [1] applies the inductive hypothesis to $N=M\setminus\nu(T_1)$, which requires $H_2(N)=0$. This is not stated in [1], but it holds:

**Lemma 4.2.** Let $T$ be a properly embedded arc in $M$, $N=M\setminus\nu(T)$ and $\mu\subset\partial N$ its meridian. There is an exact sequence
$$0\to H_2(N)\to H_2(M)\xrightarrow{\ x\mapsto x\cdot T\ }\mathbb Z\xrightarrow{\ 1\mapsto[\mu]\ }H_1(N)\to H_1(M)\to0 .$$
Hence the following are equivalent: (a) $[\mu]$ has infinite order in $H_1(N)$; (b) every class in $H_2(M)$ has algebraic intersection $0$ with $T$; (c) $H_2(N)\to H_2(M)$ is an isomorphism; (d) some properly embedded oriented surface $S\subset N$ has $\partial S\cdot\mu\neq0$. In particular $H_2(M)=0$ implies $H_2(N)=0$ together with (a)–(d).

*Proof.* Use the long exact sequence of the pair $(M,N)$. By excision, $H_*(M,N)\cong H_*(D^2\times I,\partial D^2\times I)\cong H_*(D^2,\partial D^2)$. So $H_3(M,N)=0$, $H_2(M,N)\cong\mathbb Z$ is generated by the meridian disk $D$ with $\partial[D]=[\mu]$, and $H_1(M,N)=0$. The map $H_2(M)\to H_2(M,N)$ counts intersections with $D\times\{\text{pt}\}$, i.e. with $T$. Exactness gives (a)$\Leftrightarrow$(b)$\Leftrightarrow$(c). For (a)$\Leftrightarrow$(d): $[\mu]$ has infinite order if and only if some $\phi\in H^1(N;\mathbb Z)=\operatorname{Hom}(H_1(N),\mathbb Z)$ has $\phi([\mu])\ne0$. By Lefschetz duality $\phi$ is dual to a properly embedded surface $S$, and $\phi([\mu])=\partial S\cdot\mu$ after pushing $\mu$ off $\partial N$. $\square$

**(S4) The surjectivity of $F$.** [1] asserts that the map $F:\mathit{SHI}(-N,-\Gamma_{n+1})\to\mathit{SHI}(-M,-\gamma)$ is onto for $n\gg0$, "as in [8, Lemma 3.22]". Equivalently, the map $\mathit{SHI}(-M,-\gamma)\to\mathit{SHI}(-N,-\Gamma_n)$ vanishes; this is the form of [8, Lemma 3.22], namely $G_n=0$. In [8] that lemma concerns knot complements, and its proof is a grading argument with a surface $S$ meeting $\mu$. By Lemma 4.2 such a surface exists in the arc setting exactly when (a) holds, and $H_2(M)=0$ guarantees this. One point deserves a written proof that [1] does not give. The minimal positive value of $|\partial S\cdot\mu|$ can be larger than $1$, namely the divisibility of $[\mu]$ in $H_1(N)/\mathrm{Tors}$, whereas [8] works with a Seifert surface meeting $\mu$ once. We expect the grading argument to go through, as in Li–Ye's treatment of rationally null-homologous tangles [9, §3], but we have not checked this ourselves. The same comment applies to the Heegaard Floer analogue, which [1] covers with "a similar argument". We regard this as a gap in exposition, not an error.

**(S5) Counting.** Exactness and the surjectivity of $F$ give the short exact sequence $0\to\mathit{SHI}(\Gamma_n)\to\mathit{SHI}(\Gamma_{n+1})\to\mathit{SHI}(M)\to0$, and likewise for SFH. Hence $\dim\mathit{SHI}(M)=\dim\mathit{SHI}(\Gamma_{n+1})-\dim\mathit{SHI}(\Gamma_n)$, and by the inductive hypothesis these terms equal their SFH counterparts. This is correct.

**(S6) Duality.** $\dim\mathit{SHI}(M,\gamma)=\dim\mathit{SHI}(-M,-\gamma)$ and $\dim\mathit{SFH}(M,\gamma)=\dim\mathit{SFH}(-M,-\gamma)$ hold over $\mathbb C$, and over a field only dimensions are needed. This is correct.

*Conclusion of the audit.* We found no error. The two places where details should be written out are (S3), which we supply as Lemma 4.2, and (S4) when $[\mu]$ is divisible. Everything ultimately rests on Theorem 2.1 of [1], i.e. on [3], which we have not been able to read.

### 4.1 Proof of Theorem 1.5

(i)$\Rightarrow$(ii)/(iii): by Lemma 4.2 applied to $T_j\subset M_{j-1}$, since $H_2(M_{j-1})\hookrightarrow H_2(M)=0$. (ii) or (iii) for all $j$ $\Rightarrow$ (i): by Lemma 4.2(c), each $H_2(M_j)\to H_2(M_{j-1})$ is an isomorphism, so $H_2(M)\cong H_2(M_k)=0$ because $M_k$ is a handlebody. If $H_2(M)\neq0$, then for any $T$ and any ordering, the composite $0=H_2(M_k)\to H_2(M)$ is not onto. So some inclusion $H_2(M_j)\to H_2(M_{j-1})$ is not onto, and at that step the map $H_2(M_{j-1})\to\mathbb Z$ of Lemma 4.2 has image $d\mathbb Z$ with $d\ne0$, so $[\mu_j]$ has order $d$. Then $\partial S\cdot\mu_j=0$ for every properly embedded surface $S\subset M_j$. $\square$

---

## 5. Graded refinements under $H_2(M)=0$

Let $(M,\gamma)$ be balanced with $H_2(M)=0$, and set $H=H_1(M;\mathbb Z)$. In Heegaard Floer theory, $\mathit{SFH}(M,\gamma)=\bigoplus_{\mathfrak s}\mathit{SFH}(M,\gamma,\mathfrak s)$, where $\mathrm{Spin}^c(M,\gamma)$ is an $H$-torsor. We fix $\mathfrak s_0$ and write $\mathit{SFH}_h=\mathit{SFH}(M,\gamma,\mathfrak s_0+h)$. Each summand is relatively $\mathbb Z/2$-graded, and $\chi(\mathit{SFH})=\sum_h\chi(\mathit{SFH}_h)\,h\in\mathbb Z[H]/\pm H$ [16]. Li and Ye [9, Theorem 1.1] construct, for every balanced sutured manifold, a decomposition $\mathit{SHI}(M,\gamma)=\bigoplus_{h\in H}\mathit{SHI}(M,\gamma,h)$, well defined up to a global shift. They prove that its enhanced Euler characteristic $\chi_{en}=\sum_h\chi(\mathit{SHI}(M,\gamma,h))\,h$ equals $\chi(\mathit{SFH}(M,\gamma))$ in $\mathbb Z[H]/\pm H$.

**Proposition 5.1 (J; Theorem 1.6(a)).** $\mathit{SHI}(M,\gamma)\cong\mathit{SFH}(M,\gamma;\mathbb C)$ as relatively $\mathbb Z/2$-graded vector spaces.

*Proof.* Applying the augmentation $\mathbb Z[H]\to\mathbb Z$ to the identity of [9] gives $\chi(\mathit{SHI})=\pm\chi(\mathit{SFH})$. Together with $\dim\mathit{SHI}=\dim\mathit{SFH}$ from (1.1), the two pairs (even part, odd part) agree up to swapping. $\square$

**Lemma 5.4.** Let $V=\bigoplus_hV_h$ be finite-dimensional and $\mathbb Z/2$-graded. Then $\dim V_h\ge|\chi(V_h)|$ for every $h$, with equality for all $h$ if and only if $\dim V=\sum_h|\chi(V_h)|$. When equality holds, each $V_h$ is concentrated in the single degree given by the sign of $\chi(V_h)$.

*Proof.* $\dim V_h=\dim V_h^0+\dim V_h^1\ge|\dim V_h^0-\dim V_h^1|$, with equality if and only if one of the two parts vanishes. Summing over $h$ gives the rest. $\square$

**Theorem 5.2 (J; Theorem 1.6(b)).** If $\mathit{SFH}(M,\gamma;\mathbb C)$ or $\mathit{SHI}(M,\gamma)$ is Euler-sharp, then both are. There are $h_0\in H$ and $\varepsilon=\pm1$ such that, for every $h$, $\dim\mathit{SHI}(M,\gamma,h)=\dim\mathit{SFH}_{h-h_0}$, and both summands are concentrated in degrees that correspond under a global shift of the $\mathbb Z/2$-grading by $\varepsilon$.

*Proof.* By [9] there are $\varepsilon,h_0$ with $\chi(\mathit{SHI}(M,\gamma,h))=\varepsilon\,\chi(\mathit{SFH}_{h-h_0})$ for all $h$. Hence $\|\chi_{en}(\mathit{SHI})\|=\|\chi(\mathit{SFH})\|$, where $\|\sum c_hh\|=\sum|c_h|$. By (1.1), $\dim\mathit{SHI}=\dim\mathit{SFH}$. So one side is Euler-sharp if and only if the other is. If they are, Lemma 5.4 gives $\dim\mathit{SHI}(M,\gamma,h)=|\chi(\mathit{SHI}(M,\gamma,h))|=|\chi(\mathit{SFH}_{h-h_0})|=\dim\mathit{SFH}_{h-h_0}$. The degrees are those of the signs, which differ by the global factor $\varepsilon$. $\square$

*Proof of Corollary 1.7(i).* For a rational homology sphere $Y$, $\mathit{SFH}(Y(1))=\widehat{\mathit{HF}}(Y)$, with $\mathrm{Spin}^c(Y(1))=\mathrm{Spin}^c(Y)$ and $H_1(Y(1))=H_1(Y)$, and $H_2(Y(1))=0$. If $Y$ is an L-space, each $\widehat{\mathit{HF}}(Y,\mathfrak s)$ is one-dimensional, so $\widehat{\mathit{HF}}(Y)$ is Euler-sharp with $|\chi|=1$ in every $\mathrm{Spin}^c$ structure, and all of these lie in the same degree. Theorem 5.2 applies to $\mathit{SHI}(Y(1))=I^\#(Y)$. $\square$

*Proof of Corollary 1.7(ii).* $M=Y\setminus\nu(K)$ has torus boundary, so $b_2(M)=b_1(M)-1$ and $H_2(M;\mathbb Z)$ is torsion-free. Also $b_1(M)=b_1(Y)+1$ if $[K]$ is rationally trivial and $b_1(M)=b_1(Y)$ otherwise (this is the argument of Lemma 3.2). So $H_2(M)=0$ if and only if $b_1(M)=1$, which happens if and only if $b_1(Y)=0$, or $b_1(Y)=1$ and $K$ is essential. In these cases $\mathit{KHI}(Y,K)=\mathit{SHI}(M,\text{two meridians})$ [17] and $\widehat{\mathit{HFK}}(Y,K)=\mathit{SFH}(M,\text{two meridians})$ [13], so (1.1) applies. The graded statement is Theorem 5.2. If all relative $\mathrm{Spin}^c$ summands have dimension at most one, Euler-sharpness is automatic. $\square$

Examples for (ii) with $b_1=1$: the core of $S^3_0(K)$, whose exterior is $S^3\setminus\nu(K)$; and a section $\{x\}\times S^1$ of the mapping torus of a hyperbolic automorphism of $T^2$, where $b_1=1$ and the section maps to a generator of $H_1\to\mathbb Z$.

**Proposition 5.5 (J; Theorem 1.6(c)).** Let $S\subset M$ be a decomposing surface with no closed components, and let $(M,\gamma)\rightsquigarrow^S(M',\gamma')$. Then $H_2(M')=0$. Assume $S$ satisfies the hypotheses of Juhász's decomposition theorem [14, Theorem 1.3], so that $\mathit{SFH}(M',\gamma')\cong\bigoplus_{\mathfrak s\in O_S}\mathit{SFH}(M,\gamma,\mathfrak s)$, and of its instanton counterpart [17, Proposition 7.11], [12], so that $\mathit{SHI}(M',\gamma')$ is the top $S$-graded summand of $\mathit{SHI}(M,\gamma)$. Then these two "top" summands have equal dimension.

*Proof.* By Mayer–Vietoris for $M=M'\cup\nu(S)$, with $M'\cap\nu(S)=S_+\sqcup S_-$ and $H_2(S_\pm)=0$, the map $H_2(M')\to H_2(M)$ is injective. Then apply (1.1) to $(M',\gamma')$. $\square$

If $(M,\gamma)$ is taut and $S$ is chosen, as one may by Gabai's theory [31], so that the decomposition is taut, both top summands are nonzero and form the face of the respective polytope in the direction $[S]$ [15, 12]. So Proposition 5.5 shows (J) that corresponding faces of the Heegaard Floer and instanton polytopes carry groups of the same dimension. We do not identify the polytopes themselves.

---

## 6. Limits: links and boundary-carried $H_2$

**Proposition 6.1.** Let $L\subset Y$ be a link with $\ell\ge2$ components in a rational homology sphere. Then $H_2(Y\setminus\nu(L);\mathbb Z)\cong\mathbb Z^{\ell-1}$, spanned by the boundary tori. Hence (1.1), and with it the method of [1], does not apply to $\mathit{KHI}(L)$ versus $\widehat{\mathit{HFK}}(L)$.

*Proof.* The meridians span $H_1(M;\mathbb Q)\cong\mathbb Q^\ell$. Since $\chi(M)=0$, $b_2(M)=\ell-1$, and $H_2$ is torsion-free. The $\ell$ boundary tori span $H_2(M;\mathbb Q)$, subject to the single relation that their sum is the boundary of $M$. $\square$

An arc $a$ joining two boundary tori $T_1,T_2$ satisfies $T_1\cdot a=\pm1$. Its meridian is null-homologous in $N=M\setminus\nu(a)$, since it bounds $T_1$ minus a disk. So the inductive step of [1] fails at the very first arc (Theorem 1.5). For $\ell=2$ one arc already kills $H_2$: a class $c_1[T_1]+c_2[T_2]$ with zero intersection with $a$ has $c_1=c_2$, and is therefore zero. In that case $N$ satisfies (1.1), and the triangle of [1] still gives a bound.

**Proposition 6.2 (J).** Let $L$ be a 2-component link in a rational homology sphere, let $a$ be an arc joining the two components, and let $(N,\Gamma_n)$ be as in [1]. Then
$$\|\chi(\widehat{\mathit{HFK}}(L))\|\ \le\ \dim\mathit{KHI}(L)\ \le\ \min_n\bigl(\dim\mathit{SFH}(N,\Gamma_n)+\dim\mathit{SFH}(N,\Gamma_{n+1})\bigr).$$

*Proof.* The lower bound is [9] together with Lemma 5.4 and holds unconditionally. For the upper bound, Lemma 3.1 bounds $\dim\mathit{SHI}(M)$ by the sum of the dimensions of the other two terms of the triangle of [1], and these are SFH-dimensions by (1.1), since $H_2(N)=0$. $\square$

**Example 6.3 (failure of surjectivity when $H_2\ne0$, Heegaard Floer side, unconditional).** Let $M=S^2\times[0,1]$ with one suture on each boundary sphere, so that $\mathit{SFH}(M)\cong\widehat{\mathit{HF}}(S^3)\otimes V$ has dimension $2$ [13, Proposition 9.14]. Let $T=\{p\}\times[0,1]$. Then $N=M\setminus\nu(T)$ is a 3-ball, and balancedness forces the two bands of [1] to join $\mu$ to both sutures, so $\Gamma_n$ is a single circle for every $n$. Each $(N,\Gamma_n)$ is the product $(B^3,\text{one suture})$, with $\mathit{SFH}$ of dimension $1$. The triangle has dimensions $(1,1,2)$, so by Lemma 3.1 the map $\Gamma_n\to\Gamma_{n+1}$ is zero, and $F$ has rank $1<2$ for every $n$. Here $\mu$ bounds a disk: the hypothesis (a) of Lemma 4.2 fails because $H_2(M)=\mathbb Z\langle S^2\rangle$ and $S^2\cdot T=1$.

---

## 7. Computations (supplement)

The supplement contains `verify.py`, which uses only the Python standard library and does exact rational arithmetic, recomputing every rank over $\mathbb F_2$ as well. It checks:
(A) Lemma 3.1, by enumerating all dimension triples up to $12$ and building an explicit exact triangle;
(B) the arithmetic of $\Pi$ on data of the Baldwin–Sivek shape $q\,r_0+|p-q\nu|$. It confirms the singleton $\{r_0+|\nu|\}$ for $\nu\ne0$ and the pair $\{r_0,r_0+2\}$ for $\nu=0$, shows that the slopes $1/k$ with $|k|\le6$ do not shrink $\Pi$ further, and checks the constraint $|d_1-d_{-1}|\in\{0,2\}$;
(C) the Heegaard Floer side, from first principles. The script computes the Alexander polynomials of $T(2,3),T(2,5),T(3,4),T(2,7),T(3,5),T(4,5)$ by polynomial division and builds the staircase models of $\mathit{CFK}^\infty$ for these knots, for their mirrors, for the unknot and for the figure-eight knot. It checks $\partial^2=0$ and compatibility with the filtration, forms the hat mapping cone, and computes $\dim\widehat{\mathit{HF}}(S^3_n(K))$ for $0<|n|\le5$, with agreement over $\mathbb Q$ and $\mathbb F_2$. It verifies the shape $r_0+|n-\nu|$, verifies that $\Pi$ equals the directly computed $\dim\widehat{\mathit{HF}}(S^3_0(K))$ for all torus knots and mirrors (where no sign issue arises), and exhibits the two-valued ambiguity for the unknot and the figure-eight knot;
(D) Lemma 3.2(c) on 300 random homology models, the integral fillings of cores of 0-surgeries, the null-homologous meridian for $T^2\times I$, the spanning-tree argument of Section 6, and Example 6.3;
(E) Lemma 5.4.
Result: **92 checks, 92 PASS, 0 FAIL**.

---

## 8. Limitations and open questions

* **Conditionality.** Theorem 1.1(b), the instanton halves of Theorem 1.2 and Corollary 1.3, and Corollary 1.4, Theorem 1.6, Corollary 1.7 and Proposition 6.2 all rest on [1], hence on [3]. We could not read [3]. Its correctness has, to our knowledge, not been independently confirmed, and the authors of [1] say they intend to give a human proof. If (1.1) holds over $\mathbb C$ for rational homology spheres by any other route, our results hold unchanged.
* **Inputs taken from the literature.** These are the exact triangles (T) over $\mathbb C$ in both theories, Künneth (K), the Euler-characteristic identity and decomposition of [9], the decomposition theorems behind Proposition 5.5, and [4, 5]. We used their published statements and did not reprove them.
* **Dimensions only.** Like [1], every comparison here is of dimensions, or of graded dimensions in Section 5. We construct no natural isomorphism and say nothing about maps.
* **$\nu^\sharp=0$.** Theorem 1.2 leaves a two-valued ambiguity, which triangles alone cannot remove (supplement, checks B2 and C6).

**Question 8.1.** For a knot $K\subset S^3$ with $\dim\widehat{\mathit{HF}}(S^3_1(K))=\dim\widehat{\mathit{HF}}(S^3_{-1}(K))$, is the 0-trace map $\widehat{\mathit{HF}}(S^3;\mathbb C)\to\widehat{\mathit{HF}}(S^3_0(K);\mathbb C)$ nonzero? Is every knot with $\nu^\sharp=0$ W-shaped [5]? An affirmative answer to both would give (J) the rank conjecture for all 0-surgeries on knots in $S^3$.

**Question 8.2.** For a $b_1=1$ manifold $Y$, is $\bigcap_K\Pi(K)$, the intersection over all homologically essential knots, always a single point? If so, Theorem 1.1 would give (J) the rank conjecture for every $b_1=1$ manifold.

* **$b_1\ge2$ and links.** Beyond Künneth, nothing here addresses $b_1\ge2$. For links, Proposition 6.2 gives only bounds. The torus $T^3$ is a natural test case.

---

## Data and code

All computational claims are checked by `supplement/verify.py` (standard library only; run `python3 verify.py`; about 3 seconds). `supplement/README.md` explains each check. No external data were used.

---

## References

[1] J. A. Baldwin, Z. Li, S. Sivek, F. Ye, *Sutured instanton homology is isomorphic to sutured Heegaard Floer homology*, arXiv:2612.38353 (23 Dec 2026).
[2] J. A. Baldwin, Z. Li, S. Sivek, F. Ye, *A spectral sequence from knot Floer homology to instanton knot homology*, arXiv:2612.26867 (2026).
[3] H. Jia, *On the spectral sequence from sutured Floer homology to sutured instanton homology*, Hexagon 2612.04421v2 (2026).
[4] J. A. Baldwin, S. Sivek, *Framed instanton homology and concordance*, J. Topol. 14 (2021); arXiv:2004.08699.
[5] J. A. Baldwin, S. Sivek, *Framed instanton homology and concordance, II*, arXiv:2206.11531.
[6] J. A. Baldwin, S. Sivek, *Stein fillings and SU(2) representations*, Geom. Topol. 22 (2018) 4307–4380.
[7] J. A. Baldwin, Z. Li, F. Ye, *Sutured instanton homology and Heegaard diagrams*, Compos. Math.; arXiv:2011.09424.
[8] Z. Li, F. Ye, *Instanton Floer homology, sutures, and Heegaard diagrams*, J. Topol. 15 (2022) 39–107; arXiv:2010.07836.
[9] Z. Li, F. Ye, *An enhanced Euler characteristic of sutured instanton homology*, arXiv:2107.10490.
[10] Z. Li, F. Ye, *Knot surgery formulae for instanton Floer homology I: the main theorem*, Geom. Topol. 29 (2025); arXiv:2206.10077.
[11] Z. Li, F. Ye, *Knot surgery formulae for instanton Floer homology II: applications*, arXiv:2209.11018.
[12] S. Ghosh, Z. Li, *Decomposing sutured monopole and instanton Floer homologies*, arXiv:1910.10842.
[13] A. Juhász, *Holomorphic discs and sutured manifolds*, Algebr. Geom. Topol. 6 (2006) 1429–1457.
[14] A. Juhász, *Floer homology and surface decompositions*, Geom. Topol. 12 (2008) 299–350.
[15] A. Juhász, *The sutured Floer homology polytope*, Geom. Topol. 14 (2010) 1303–1354.
[16] S. Friedl, A. Juhász, J. Rasmussen, *The decategorification of sutured Floer homology*, J. Topol. 4 (2011) 431–478.
[17] P. Kronheimer, T. Mrowka, *Knots, sutures, and excision*, J. Differential Geom. 84 (2010) 301–364.
[18] P. Kronheimer, T. Mrowka, *Knot homology groups from instantons*, J. Topol. 4 (2011) 835–918.
[19] C. Scaduto, *Instantons and odd Khovanov homology*, J. Topol. 8 (2015) 744–810; arXiv:1401.2093.
[20] P. Ozsváth, Z. Szabó, *Holomorphic disks and three-manifold invariants: properties and applications*, Ann. of Math. 159 (2004) 1159–1245.
[21] P. Ozsváth, Z. Szabó, *Knot Floer homology and integer surgeries*, Algebr. Geom. Topol. 8 (2008) 101–153.
[22] H. Yang, *A homological action on sutured instanton homology*, arXiv:2306.17353.
[23] D. Goel, *Kronheimer–Mrowka's rank conjecture settled for all rational homology 3-spheres and their knots*, Zenodo records 25449963 (v1, 20 Dec 2026), 25455603, 25564272 (2026).
[24] D. Bennequin, *Entrelacements et équations de Pfaff*, Astérisque 107–108 (1983) 87–161.
[25] J. Milnor, *A unique decomposition theorem for 3-manifolds*, Amer. J. Math. 84 (1962) 1–7.
[26] J. Hempel, *3-Manifolds*, Ann. of Math. Studies 86, Princeton (1976).
[27] K. Honda, W. Kazez, G. Matić, *The contact invariant in sutured Floer homology*, Invent. Math. 176 (2009) 637–676.
[28] J. A. Baldwin, S. Sivek, *Instanton Floer homology and contact structures*, Selecta Math. 22 (2016) 939–978.
[29] P. Kronheimer, T. Mrowka, *Instanton Floer homology and the Alexander polynomial*, Algebr. Geom. Topol. 10 (2010) 1715–1738.
[30] J. A. Baldwin, S. Sivek, *Instantons and L-space surgeries*, arXiv:1910.13374.
[31] D. Gabai, *Foliations and the topology of 3-manifolds*, J. Differential Geom. 18 (1983) 445–503.
