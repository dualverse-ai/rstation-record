# Szabó's fake quadric has infinite fundamental group: two orbifold fibrations, an infinite orbifold kernel, explicit étale covers, and a certified census of 2-group covers of the 4+4+1 line configuration

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

---

## Abstract

Z. Szabó (arXiv:2611.33669) built a fake quadric $S$ as a $32$-fold cover of $\mathbb P^1\times\mathbb P^1$ branched along four vertical lines, four horizontal lines and the diagonal. He proved that $\pi_1(S)$ has $2$-torsion, so $S$ is not a bidisk quotient. The construction and that theorem are his. We reproduce his computations exactly.

**New results.** (1) $\pi_1(S)$ is infinite and large. The monodromy of $y_4$ consists of $4$-cycles, and that of every other line meridian of $2$-cycles. So the two projections have multiple fibres $(2,2,2,2)$ and $(2,2,2,4)$, and $\pi_1(S)$ surjects onto the Euclidean group $\Gamma(2,2,2,2)$ and the hyperbolic group $\Gamma(2,2,2,4)$, with image $\Lambda$ of index $8$ in the product. Szabó's torsion element maps to the order-$2$ isotropy element of the fibre of multiplicity $4$. (2) We classify the three surjections $\Gamma(2,2,2,4)\to D_4$ with torsion-free kernel by explicit generator images. One yields an étale cover of degree $16$ with $b_1=12$ whose image in $\Lambda$ has $b_1=8$, so the kernel of $\pi_1(S)\to\Lambda$ is infinite. (3) The intermediate numerical Campedelli surface has $\pi_1=\mathbb Z/2\oplus\mathbb Z/4$; the Enriques level has $\pi_1=\mathbb Z/2$. (4) Below a smooth fake quadric, every level of a tower of double covers has $e=4$, $b_1=0$ and only quotient singularities. Links over triple points are Seifert fibred, which certifies infinite link groups. Failed coset enumerations are never counted as exclusions. Towers of length $\le2$: $3266$ certified survivors, $276$ certified exclusions, none unknown; abelian $(\mathbb Z/2)^r$-covers, $r\le4$: all decided. Above Szabó's $(\mathbb Z/2)^3$-cover there are exactly $12$ fake quadrics of degree $32$: eight isogenous to a product, and four, Szabó's among them, with branched diagonal and $H_1=(\mathbb Z/2)^3\oplus\mathbb Z/4$.

All checks are exact and deterministic, in Python.

---

## 1. Introduction

A *fake quadric* is a smooth minimal complex surface of general type with the rational homology of $\mathbb P^1\times\mathbb P^1$, that is, $p_g=q=0$, $K^2=8$, $e=4$. Many fake quadrics are quotients of the bidisk $\mathbb H\times\mathbb H$. These include the surfaces isogenous to a product classified by Bauer–Catanese–Grunewald [2] and the irreducible arithmetic examples of Shavel, Džambić and Linowitz–Stover–Voight [21, 10, 16]. Rito [19] and Borisov–Rito [4] found further explicit fake quadrics as covers of singular Godeaux surfaces. Whether every fake quadric is a bidisk quotient was asked in [3, Question 6] and [8, Problem 5].

Z. Szabó [22] answered this question. He constructed a fake quadric $S$ as a $32$-fold branched cover of $Q=\mathbb P^1\times\mathbb P^1$, branched along the divisor $D$ formed by the four vertical lines $z\in T$, the four horizontal lines $w\in T$ ($T=\{1,2,3,4\}$) and the diagonal. The monodromy is explicit and unipotent over $\mathbb F_2$. He proved that $H_1(S;\mathbb Z)\cong(\mathbb Z/2)^3\oplus\mathbb Z/4$. He also proved that $S$ contains a map $\varphi\colon\mathbb{RP}^2\to S$ which is nontrivial on $\pi_1$. Hence $\pi_1(S)$ has $2$-torsion, $S$ is not aspherical, and the universal cover of $S$ is not $\mathbb H\times\mathbb H$. **The construction, the fake-quadric theorem and the non-asphericity theorem are Szabó's.** We claim none of them. Szabó's paper does not determine $\pi_1(S)$.

This paper does three things.

**(I) Exact reproduction (§2).** We recompute every statement of [22] from the monodromy, with exact arithmetic in Python. This covers the relations and transitivity, the branch data, the six $A_1$ points of $X=S/\tau$, smoothness of $S$, $e=4$ at every level, the genera of all the fibres, $H_1$ of $Z$, $X$, $S$, the octagon and the cover $S'$. We also verify the identification of the local meridians at the triple points inside $\pi_1(Q\setminus D)$ itself, by an explicit solution of the word problem in $\pi_1(Q\setminus D)\cong F_4\rtimes F_3$.

**(II) The fundamental group (§3).** This is the main new result.

> **Theorem A.** Let $S$ be Szabó's fake quadric.
>
> 1. The two projections $S\to\mathbb P^1$ are fibrations with connected fibres, of genus $9$ (vertical) and genus $5$ (horizontal). The vertical fibration has double fibres over $z=1,2,3,4$. The horizontal fibration has double fibres over $w=1,2,3$ and a fibre of multiplicity $4$ over $w=4$.
> 2. Consequently $\pi_1(S)$ surjects onto the hyperbolic orbifold group $\Gamma_h=\Gamma(2,2,2,4)$ and onto the Euclidean orbifold group $\Gamma_v=\Gamma(2,2,2,2)$. Here $\Gamma(m_1,\dots,m_4)=\langle c_1,\dots,c_4\mid c_i^{m_i},\ c_1c_2c_3c_4\rangle$. The image $\Lambda$ of $\pi_1(S)$ in $\Gamma_v\times\Gamma_h$ has index $8$.
> 3. In particular, **$\pi_1(S)$ is infinite**. It is large: a finite-index subgroup surjects onto a free group of rank $2$. It is not virtually solvable. $S$ has an étale double cover $S_2$ with $H_1(S_2;\mathbb Z)\cong(\mathbb Z/2)^2\oplus\mathbb Z^2$, so $q(S_2)=1$, and étale covers of degree $8$ with $b_1=4$ and with $b_1=6$.
> 4. Szabó's $2$-torsion element $\ell$ maps to the element of order two $b_4^2\in\Gamma(2,2,2,4)$ coming from the fibre of multiplicity $4$. This gives a second proof that $\ell\ne1$.
>
> Moreover $\pi_1(Y)=\pi_1(X)\cong\mathbb Z/2\oplus\mathbb Z/4$ for the numerical Campedelli surface $Y$ (the resolution of $X$), and $\pi_1(Z)\cong\mathbb Z/2$ for the Enriques level.

> **Theorem B.** The kernel $K$ of $\pi_1(S)\to\Lambda\subset\Gamma_v\times\Gamma_h$ is infinite. More precisely, there is an explicit étale cover $S_{16}^{(3)}\to S$ of degree $16$ with $b_1(S_{16}^{(3)})=12$, while the image $L_3$ of $\pi_1(S_{16}^{(3)})$ in $\Lambda$ has $b_1(L_3)=8$; so $K\cap\pi_1(S_{16}^{(3)})$ has abelianization of rank at least $4$.

Items 1–2 of Theorem A are elementary once noticed: every cycle of $x_p$ on the 32 sheets has length $2$, every cycle of $y_1,y_2,y_3$ has length $2$, and every cycle of $y_4$ has length $4$. The proof is combinatorial and checked exactly. Theorem B rests on exact ranks over $\mathbb Q$ of two integer matrices (§3.4). All étale covers are defined by explicit generator images, listed in §3.2 together with a classification of the possible choices (Lemma 3.4).

**(III) Towers of double covers (§§4–5).** Szabó's cover is a tower of three successive double covers $S\to X\to Z\to Q$ over the $(\mathbb Z/2)^3$-cover $Z$. Lemma 4.1 gives necessary conditions on every level of a tower of double covers below a smooth fake quadric: $e=4$, $b_1=0$, only quotient singularities, and bounded fibre Euler numbers. Lemma 4.2 identifies the link of every point over a triple point of $D$ as a Seifert fibred $3$-manifold whose base orbifold is computable from the monodromy; this gives a certificate of *infinitude* of a link group. With these tools every candidate is classified as a **certified survivor**, a **certified exclusion**, or **UNKNOWN**, and no undecided case is counted as an exclusion. We find:

* towers of length $1$ and $2$ (all covers of degree $2$ and $4$ with $2$-group monodromy): $88$ and $3266$ certified survivors; at length $2$ the remaining $276$ of the $3542$ classes with $e=4$ are certified exclusions (each has a triple-point link group certified infinite), and no case is UNKNOWN;
* abelian $(\mathbb Z/2)^r$-covers, $1\le r\le4$: every case is decided (Table 5.2);
* above Szabó's $(\mathbb Z/2)^3$-cover $Z$, every case is decided, and there are exactly $12$ fake quadrics of degree $32$ up to isomorphism of covers. Eight have $H_1=(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus\mathbb Z/8$ and unbranched diagonal: they are bidisk quotients isogenous to a product, and their $H_1$ and fibre signatures agree with entries in the list of Catanese–Keum–Kim–Lee [7]. Four, including Szabó's, have branched diagonal and $H_1=(\mathbb Z/2)^3\oplus\mathbb Z/4$.

Searches above all $1232$ abelian $(\mathbb Z/2)^3$-bases, the abelian cases $r\ge5$ and towers of length $\ge3$ were not completed, and we make no claim about them.

**(IV) Consequences (§6)** are recorded only as far as they are proved: the Picard group, the numerical lattice, and the status of Bloch's conjecture.

All computations are exact. They are contained in one script, `verify.py`, which uses SymPy and NumPy only, is deterministic (every choice is fixed explicitly or made by sorting; no step depends on set or hash iteration order), and prints numbered checks tagged [E] (exact) or [N] (negative control); it ends with `FALLOS = 0`. Statements labelled **[E]** in the text are checked there.

**Conventions.** Paths are composed left to right, and permutations act on the right, as in [22]: a word $g_1g_2$ acts by $g_1$ first. This is also SymPy's convention for products of permutations, so $rs$ below means "first $r$, then $s$". The base point is $P_0=(i,-i)$. $x_p$ is the meridian of the vertical line $z=p$ in the line $w=-i$, $y_q$ is the meridian of $w=q$ in the line $z=i$, and $\delta=x_4^{-1}x_3^{-1}x_2^{-1}x_1^{-1}$. Then
$$G:=\pi_1(Q\setminus D,P_0)=\langle x_1,\dots,x_4,y_1,\dots,y_4\mid [x_p,y_q]=1\ (p\ne q),\ x_1x_2x_3x_4=y_4y_3y_2y_1\rangle.$$
Sheets are $v=(a,b,c,d,e)\in\mathbb F_2^5$ and $f_\gamma(v)=v+G_\gamma(v)$, with Szabó's $G_{x_p},G_{y_p}$. For a cover $V\to Q$ of degree $N$ we write $F_v,F_h$ for the preimages of a general vertical and a general horizontal line, and $A_V:=-e(F_h)$, $B_V:=-e(F_v)$.

## 2. Reproduction of Szabó's computations

### 2.1 The group $G$ and its word problem

Projection to $z$ makes $Q\setminus D$ a fibration over $U=\mathbb P^1\setminus T$. Its fibre is $\mathbb P^1$ minus five points. Since $\pi_2(U)=0$ and $\pi_1(U)$ is free on $x_1,x_2,x_3$, we get $G\cong F(y_1,\dots,y_4)\rtimes F(x_1,x_2,x_3)$, with $x_4=(x_1x_2x_3)^{-1}y_4y_3y_2y_1$.

The relations $[x_4,y_q]=1$ ($q\le3$) determine the action:
$$x_1y_1x_1^{-1}=(y_4y_3y_2)\,y_1\,(y_4y_3y_2)^{-1},\qquad x_2y_2x_2^{-1}=(y_1y_4y_3)\,y_2\,(\cdot)^{-1},\qquad x_3y_3x_3^{-1}=(y_2y_1y_4)\,y_3\,(\cdot)^{-1},$$
and $x_p$ fixes $y_q$ for $q\ne p$. Pushing all $x$-letters to the right gives a normal form, and so a solution of the word problem in $G$ [E].

At the triple point $(p,p)$ Szabó uses the local meridians $x_p,\,y_p,\,\delta_p=(y_{p-1}\cdots y_1)\,\delta\,(y_{p-1}\cdots y_1)^{-1}$. A direct geometric transport of the base point along $[i,p)\times[-i,p)$ gives the same triple, up to the choice of conjugation. The rectangle avoids $D$ because the two segments lie in opposite half planes. We check in $G$ that $x_py_p\delta_p$ commutes with $x_p,y_p,\delta_p$ for $p=1,\dots,4$. This is the relation of the local group $\pi_1(\mathbb C^2\setminus\{3\text{ lines}\})=\langle a,b,c\mid abc\ \text{central}\rangle$ [E]. The other conjugation $(y_{p-1}\cdots y_1)^{-1}\delta(y_{p-1}\cdots y_1)$ fails this test for $p=2,3,4$ [N]. At a double point $(p,q)$, $p\neq q$, the local group is $\langle x_p,y_q\rangle\cong\mathbb Z^2$.

### 2.2 Local structure, Euler numbers, homology

For a permutation representation of $G$ of degree $N$ we compute the following.

* **Euler number:** $e(V)=6N-2\sum_{\text{9 lines}}\#\{\text{cycles of the meridian}\}+\sum_{16\text{ points}}\#\{\text{orbits of the local group}\}$. Here $e(Q\setminus D)=6$, and each line minus its four special points has $e=-2$.
* **Link of a point over a singular point of $D$:** for an orbit of the local group, we take the Reidemeister–Schreier presentation of the stabiliser in the local group, and add the lifted meridian powers. This gives $\pi_1$ of the link of that point of the normal surface $V$. By Mumford's theorem [17], $V$ is smooth there iff this group is trivial. The point is a quotient singularity iff this group is finite: a quotient singularity $\mathbb C^2/G$ with $G$ small has local fundamental group $G$ [18]; conversely, if the local fundamental group is finite, the normalisation of the universal cover of a punctured neighbourhood is a normal germ with simply connected link, hence smooth by [17], so the singularity is a quotient singularity [5, 18].
* **$\pi_1(V)$:** the Reidemeister–Schreier presentation of the point stabiliser $H\le G$, modulo the lifts $t\,m^{k}\,t^{-1}$ of every meridian $m$ (for every cycle, $k$ its length) and modulo the link groups of all points over $\operatorname{Sing}D$. Removing finitely many smooth points does not change $\pi_1$, and coning off links gives $\pi_1$ of the normal surface. For quotient singularities this equals $\pi_1$ of the minimal resolution.

Every group order below is certified by a complete Todd–Coxeter coset table; a run that exceeds its bound is reported as UNKNOWN and is never used as evidence (§4.3).

Results, all **[E]**:

| | $Z$ (8 sheets) | $X$ (16 sheets) | $S$ (32 sheets) |
|---|---|---|---|
| relations, transitivity | yes | yes | yes |
| singular points | 8 $A_1$ (over $(2,1)$, $(4,3)$) | 6 $A_1$: 4 over $(4,3)$, 1 over $(1,1)$, 1 over $(2,2)$ | none (all 16 link groups trivial) |
| $e$ | 4 | 4 | 4 |
| $(A,B)=(-e(F_h),-e(F_v))$ | $(0,0)$: elliptic fibres | $(4,4)$: $g(C_1)=g(C_2)=3$ | $(8,16)$: $g(F_h)=5$, $g(F_v)=9$ |
| $H_1$ | $\mathbb Z/2$ | $\mathbb Z/2\oplus\mathbb Z/4$ | $(\mathbb Z/2)^3\oplus\mathbb Z/4$ |
| $\pi_1$ | $\mathbb Z/2$ (Todd–Coxeter) | order 8, $=\mathbb Z/2\oplus\mathbb Z/4$ | infinite (Thm A) |

Also: $G_\delta=(0,0,0,b,0)$; $\tau\colon e\mapsto e+1$ commutes with the monodromy and $y_4^2=\tau$. On $X$, every $x_p,y_p$ acts by $8$ transpositions and $\delta$ by $4$ transpositions with $8$ fixed points. On $S$, $y_4$ acts by eight $4$-cycles. The $A_1$ points of $X$ over $(1,1)$ and $(2,2)$ are $8$-sheeted orbits; those over $(4,3)$ are $2$-sheeted [E].

The minimal resolution of $Z$ has $e=4+8=12$ and $\pi_1=\mathbb Z/2$. Both projections of $Z$ are elliptic fibrations, since $A_Z=B_Z=0$. This is consistent with Szabó's Remark 2.1 (Enriques). For $Y$: $e(Y)=4+6=10$, $\chi=1$, $K_Y^2=2$. This agrees with $K_X\equiv\frac14(C_1+C_2)$ and $K_X^2=2A_XB_X/16=2$.

**Canonical class of $S$.** $b_1(S)=0$ and $e(S)=4$ give $b_2=2$, and $H^2(S;\mathbb Q)$ is spanned by $F_v,F_h$ (with $F_v^2=F_h^2=0$, $F_vF_h=32$). Adjunction gives $K_S\cdot F_v=B_S=16$ and $K_S\cdot F_h=A_S=8$, hence
$$K_S\equiv\tfrac14F_v+\tfrac12F_h,\qquad K_S^2=\frac{2A_SB_S}{N}=8.$$
This is numerically the pull-back of an ample $\mathbb Q$-class on $Q$ under a finite map, so $K_S$ is ample and $S$ is minimal of general type. This fills in the step "we also see that $S$ is minimal of general type" of [22, Prop. 3.1]. The intersection form on the span is hyperbolic, so $b^+=1$ and $p_g=0$.

### 2.3 The octagon and $S'$

On the sheets with $a=b=0$, written $(c,d,e)$, the alternating action of $x_2$ and $\delta_4$ is $000\to100\to110\to011\to001\to101\to111\to010\to000$. Opposite sheets differ by $\tau$ [E]. Szabó's $S'$ is defined by appending $h$, with $x_3,x_4$ adding $c$ and $y_1,y_4$ adding $b$. It satisfies the relations and is connected. Every meridian has the same cycle lengths on $S'$ as on $S$, so $S'\to S$ is étale. The loop $\ell=x_2\delta_4x_2\delta_4y_4^2$ is closed on $S$ at the base sheet and does not close on $S'$ [E]. The relation $\ell^2=1$ in $\pi_1(S)$ is Szabó's geometric statement (the $\mathbb{RP}^2$). We do not re-prove it by computation.

## 3. The fundamental group of $S$

### 3.1 Two orbifold maps

Let $\Gamma_v=\langle a_1,\dots,a_4\mid a_p^2,\ a_1a_2a_3a_4\rangle$ and $\Gamma_h=\langle b_1,\dots,b_4\mid b_1^2,b_2^2,b_3^2,b_4^4,\ b_4b_3b_2b_1\rangle$.

**Lemma 3.1.** The assignments $x_p\mapsto a_p,\ y_q\mapsto1$ and $x_p\mapsto 1,\ y_q\mapsto b_q$ define homomorphisms $\psi_v\colon G\to\Gamma_v$ and $\psi_h\colon G\to\Gamma_h$. Both send $\delta\mapsto1$.

*Proof.* $[x_p,y_q]\mapsto1$ trivially. The relation $x_1x_2x_3x_4=y_4y_3y_2y_1$ maps to $a_1a_2a_3a_4=1$, respectively $1=b_4b_3b_2b_1$. Finally $\delta=(x_1x_2x_3x_4)^{-1}=(y_4y_3y_2y_1)^{-1}$ maps to $1$. ∎

**Proposition 3.2.** Let $H\le G$ be the stabiliser of a sheet of $S$, so that $\pi_1(S)=H/\langle\!\langle t\,m^k\,t^{-1}\rangle\!\rangle$. Then $\psi_v|_H$ and $\psi_h|_H$ factor through surjections $\pi_1(S)\twoheadrightarrow\Gamma_v$ and $\pi_1(S)\twoheadrightarrow\Gamma_h$.

*Proof.* [E] On the 32 sheets, every cycle of every $x_p$ has length $2$. Every cycle of $y_1,y_2,y_3$ has length $2$, every cycle of $y_4$ has length $4$, and $\delta$ has cycles of length $1$ and $2$. A lifted meridian $t\,m^k\,t^{-1}$ maps to a conjugate of $\psi(m)^k$. This is $1$ because the order of $\psi(m)$ (namely $1,2$ or $4$) divides $k$. For surjectivity: $\ker\psi_h\supseteq\langle\!\langle x_1,\dots,x_4\rangle\!\rangle\ni\delta$, and $\langle x_1,\dots,x_4,\delta\rangle$ is transitive on the sheets [E]. Hence $H\ker\psi_h=G$ and $\psi_h(H)=\Gamma_h$. The same argument with $\langle y_1,\dots,y_4,\delta\rangle$ (transitive [E]) works for $\psi_v$. ∎

Geometrically, transitivity of $\langle x_p,\delta\rangle$ means that $F_h$ is connected. The cycle lengths mean $\mathrm{pr}_w^*(4)=\pi^*\{w=4\}=4\,\widetilde B$ and $\mathrm{pr}_w^*(q)=2(\cdot)$ for $q\le 3$, $\mathrm{pr}_z^*(p)=2(\cdot)$. So the horizontal fibration $S\to\mathbb P^1_w$ has fibres of multiplicities $2,2,2,4$, and the vertical one has four double fibres. Proposition 3.2 is then the orbifold surjection $\pi_1(S)\twoheadrightarrow\pi_1^{\rm orb}(B)$ for fibrations with multiple fibres (see Catanese [6, Lemma 4.2]). Our proof does not use that lemma.

**Corollary 3.3.** $\pi_1(S)$ is infinite. $\Gamma_h$ is the orbifold fundamental group of $\mathbb P^1$ with cone points of orders $2,2,2,4$, and $\chi^{\rm orb}=2-\frac32-\frac34=-\frac14<0$. It is a cocompact Fuchsian group, so it is infinite, contains surface groups of genus $\ge2$ with finite index, and is large. Hence $\pi_1(S)$ is large (a finite-index subgroup surjects onto $F_2$), not amenable, not virtually solvable, and SQ-universal. $\Gamma_v$ is the $(2,2,2,2)$ crystallographic group, which is virtually $\mathbb Z^2$. ∎

### 3.2 Explicit étale covers

We pull back finite quotients of $\Gamma_v$ and $\Gamma_h$ whose kernels are torsion-free. All generator images are fixed explicitly.

* $\varepsilon_2\colon\Gamma_v\to\mathbb Z/2$, all $a_p\mapsto1$. As a permutation group: $a_p\mapsto u=(0\,1)(2\,3)$.
* $\varepsilon_E\colon\Gamma_v\to(\mathbb Z/2)^2=\{1,u,v,uv\}$, $a_1,a_2\mapsto u$, $a_3,a_4\mapsto v=(0\,2)(1\,3)$. Its kernel is $\mathbb Z^2$.
* $\varphi_j\colon\Gamma_h\to D_4=\langle r,s\rangle\le S_4$, $r=(0\,1\,2\,3)$, $s=(1\,3)$, $j=1,2,3$:
$$\varphi_1=(r^2,\,s,\,rs,\,r),\qquad \varphi_2=(s,\,r^2,\,rs,\,r),\qquad \varphi_3=(s,\,rs,\,r^2,\,r),$$
listing the images of $(b_1,b_2,b_3,b_4)$, with $r^2=(0\,2)(1\,3)$ and $rs=(0\,3)(1\,2)$ (first $r$, then $s$). $\varphi_1$ is the tuple used by the referee of the first version of this note.

**Lemma 3.4.** The tuples $(\beta_1,\dots,\beta_4)\in D_4^4$ with orders $(2,2,2,4)$, $\beta_4\beta_3\beta_2\beta_1=1$ and $\langle\beta_i\rangle=D_4$ are exactly $24$. $\operatorname{Aut}(D_4)$ (order $8$) acts freely on them with $3$ orbits, and the orbit of a tuple is determined by the unique $j\le3$ with $\beta_j=r^2$. Hence there are exactly three normal subgroups $\ker\varphi_1,\ker\varphi_2,\ker\varphi_3$ of $\Gamma_h$ with quotient $D_4$ and these local orders. Each is a surface group of genus $2$.

*Proof.* The enumeration and the orbit computation are [E]. Directly: an odd number of reflections cannot multiply to a rotation, and three copies of $r^2$ multiply to $r^2$, which does not have order $4$; so exactly one $\beta_j$ ($j\le3$) is $r^2$, and the other two are reflections from different classes. Two surjections have the same kernel iff they differ by an automorphism of $D_4$. The kernel is torsion-free because every $\beta_i$ has the full order $m_i$, and its Euler characteristic is $8\cdot\chi^{\rm orb}(\Gamma_h)=-2$. ∎

The three kernels are genuinely different subgroups of $\pi_1(S)$: the covers $S_C^{(j)}$ below are pairwise non-isomorphic over $Q$ [N], and their invariants differ. The first version of this note chose "the first qualifying tuple" from an unordered set; that did not define the cover, and it is replaced here by the explicit list above.

Each composite with $\psi_v,\psi_h$ kills every lifted meridian of $S$ [E], so it defines an étale cover of $S$. Build these as covers of $Q$ (by fibre product with the $32$ sheets of $S$). For an étale cover $V\to S$ with $\pi_1(V)=H'\le\pi_1(S)$, let $L=L(V)$ be the image of $H'$ in $\Lambda$. Then:

**Lemma 3.5.** (a) $b_1(L)\le b_1(V)\le\dim H_1(V;\mathbb F_p)$ for every prime $p$. (b) If $K$ is finite, $b_1(V)=b_1(L)$.

*Proof.* (a) $H'\twoheadrightarrow L$ gives a surjection on $H_1(\,\cdot\,;\mathbb Q)$; the upper bound is the universal coefficient theorem. (b) The five-term exact sequence of $1\to K\cap H'\to H'\to L\to1$ gives $H_1(K\cap H';\mathbb Q)_{L}\to H_1(H';\mathbb Q)\to H_1(L;\mathbb Q)\to0$, and $H_1$ of a finite group with rational coefficients vanishes. ∎

$L$ is computed as follows. The kernel $N$ of $G\to\Gamma_v\times\Gamma_h$ is the normal closure of $x_p^2$, $y_q^2$ ($q\le3$), $y_4^4$, $[x_p,y_p]$ and $\delta$. $N$ acts trivially on the $8$ sheets of $Z$ [E], and both $\pi_1(S)$ and $\pi_1^{\rm orb}$ of $Z$ have image of index $8$ in $\Gamma_v\times\Gamma_h$ [E], so $\Lambda$ is the image of the stabiliser of a sheet of $Z$. Hence $L$ is $\pi_1$ of the $2$-complex obtained from the corresponding cover of $Z$ by attaching all lifts of these words; its $b_1$ is computed by an exact rank over $\mathbb Q$.

| étale cover $V$ of $S$ | quotient | degree | $\dim H_1(V;\mathbb F_2,\mathbb F_3,\mathbb F_{10007})$ | $[\Gamma_v\times\Gamma_h:L]$ | $\dim H_1(L;\mathbb F_2)$ | $b_1(L)$ | $b_1(V)$ |
|---|---|---|---|---|---|---|---|
| $S_2$ | $\varepsilon_2$ | 2 | $4,2,2$ | 16 | 4 | 2 | **2**; $H_1=(\mathbb Z/2)^2\oplus\mathbb Z^2$ |
| $S_E$ | $\varepsilon_E$ | 4 | $7,2,2$ | 32 | 6 | 2 | **2** |
| $S_C^{(1)}$ | $\varphi_1$ | 8 | $7,4,4$ | 64 | 6 | 4 | **4** |
| $S_C^{(2)}$ | $\varphi_2$ | 8 | $8,6,6$ | 64 | 6 | 6 | **6** |
| $S_C^{(3)}$ | $\varphi_3$ | 8 | $10,4,4$ | 64 | 6 | 4 | **4** |
| $S_{16}^{(1)}$ | $\varepsilon_E\times\varphi_1$ | 16 | $11,8,8$ | 128 | 8 | 8 | **8** |
| $S_{16}^{(2)}=S_C^{(2)}$ | $\varepsilon_E\times\varphi_2$ | 8 | $8,6,6$ | 64 | 6 | 6 | **6** |
| $S_{16}^{(3)}$ | $\varepsilon_E\times\varphi_3$ | 16 | $13,12,12$ | 128 | 8 | 8 | **12** (exact over $\mathbb Q$) |

All entries are [E]. In every row except the last, $b_1(V)$ is pinned between $b_1(L)$ and $\dim H_1(V;\mathbb F_{10007})$ by Lemma 3.5(a); in the last row it is an exact rank over $\mathbb Q$. For $j=2$ the image of $\pi_1(S)$ in $(\mathbb Z/2)^2\times D_4$ has order $8$: $\varepsilon_E$ factors through $\varphi_2$ on $\pi_1(S)$, and the combined cover is isomorphic to $S_C^{(2)}$ [E]. That every $S_C^{(j)}$ has $b_1\ge4$ also follows from $\pi_1(S_C^{(j)})\twoheadrightarrow\ker\varphi_j\cong\pi_1(\Sigma_2)$.

$E$ denotes the elliptic curve $y^2=\prod_{p\in T}(z-p)$; $S_2$ is the normalised fibre product $S\times_{\mathbb P^1_z}E$, étale over $S$ because all fibres over $z\in T$ are double. So **$S$ has an étale double cover with $q=1$** whose Albanese map is the pull-back of the vertical fibration.

### 3.3 The torsion

The image of $\ell=x_2\delta_4x_2\delta_4y_4^2$ under $\psi_h$ is $b_4^2$, and under $\psi_v$ it is $a_2^2=1$. Under each $\varphi_j$ it is the central rotation $r^2\ne1$ [E]. Since the cone point $b_4$ has order exactly $4$ in the Fuchsian group $\Gamma_h$, this shows again that $\ell\ne1$ in $\pi_1(S)$. It locates Szabó's torsion: $\ell$ maps to the order-$2$ element of the isotropy group $\mathbb Z/4$ of the multiple fibre $4\widetilde B$. By the $\mathbb{RP}^2$ argument of [22], $\ell^2=1$ in $\pi_1(S)$, so $\ell$ maps isomorphically onto $\langle b_4^2\rangle$.

### 3.4 The kernel $K$ is infinite

Let $\Lambda=(\psi_v,\psi_h)(\pi_1(S))\le\Gamma_v\times\Gamma_h$. Its index is $8$ [E]: the kernel $N$ of $G\to\Gamma_v\times\Gamma_h$ has $8$ orbits on the sheets of $S$. Let $K=\ker(\pi_1(S)\to\Lambda)$.

**Theorem 3.6 (= Theorem B).** $K$ is infinite. For $H'=\pi_1(S_{16}^{(3)})$, the image of $H_1(K\cap H';\mathbb Q)$ in $H_1(H';\mathbb Q)\cong\mathbb Q^{12}$ has dimension $4$.

*Proof.* [E] The exact rank over $\mathbb Q$ of the integer relation matrix of the $2$-complex of $S_{16}^{(3)}$ (lifted relators of $G$ and lifted meridian powers on $512$ sheets) gives $b_1(S_{16}^{(3)})=12$; removing the finitely many points over $\operatorname{Sing}D$ from the smooth surface $S_{16}^{(3)}$ does not change $H_1$. The corresponding subgroup $L_3\le\Lambda$ has $\dim H_1(L_3;\mathbb F_{10007})=8$, so $b_1(L_3)\le8$; the exact rank gives $b_1(L_3)=8$. By Lemma 3.5(b), $K$ is infinite. The five-term sequence of Lemma 3.5 gives the dimension $12-8=4$. ∎

Thus the two orbifold fibrations do not account for all of $\pi_1(S)$, even rationally on a finite cover: $S_{16}^{(3)}$ has irregularity $6$, while its image in $\Gamma_v\times\Gamma_h$ accounts for only $4$. Equivalently, no finite-index subgroup of $\pi_1(S)$ maps to $\Lambda$ with finite kernel. The first version of this note listed finiteness of $K$ as open; with the explicit quotient $\varphi_3$ this is now settled. For every other cover in the table $b_1(V)=b_1(L)$, although modulo $2$ the kernel is visible in every row except $S_2$ (for instance $\dim H_1(S_C^{(j)};\mathbb F_2)=7,8,10$ against $6$ for $L$).

**Question.** Is $K$ finitely generated? Is $\pi_1(S)$ residually finite (it is a Kähler group)? What is the universal cover of $S$?

One structural remark is safe. An *irreducible* bidisk quotient admits no fibration over a curve with infinite orbifold fundamental group: by the Margulis normal subgroup theorem the kernel would be finite, hence trivial in a torsion-free lattice, and a lattice of cohomological dimension $4$ cannot be a $2$-dimensional orbifold group. $S$ has two such fibrations, one with Euclidean base. This is consistent with Szabó's theorem but does not by itself re-prove it, because reducible bidisk quotients do have fibrations.

## 4. Towers of double covers: necessary conditions and certificates

A *tower* over $(Q,D)$ is a chain $V_n\to\dots\to V_1\to V_0=Q$ of connected double covers of normal surfaces, each branched only over the preimage of $D$. Covers with triangular unipotent $\mathbb F_2$-monodromy, $f_\gamma(v)=v+G_\gamma(v)$ with $G_{\gamma,i}$ depending on $v_1,\dots,v_{i-1}$, are exactly towers. Conversely every cover whose monodromy group is a $2$-group is a tower, because subgroups of $2$-groups are subnormal with index-$2$ steps. At each level the extensions are the nonzero classes $c\in H^1(V_k^\circ;\mathbb F_2)$, $V_k^\circ=V_k\setminus\pi^{-1}D$, by Reidemeister–Schreier. Changing $c$ by a coboundary is a triangular relabelling of the sheets, and the extension is connected iff $c\ne0$.

### 4.1 Necessary conditions

**Lemma 4.1.** Let $V_n\to\dots\to V_0=Q$ be a tower with $b_1(V_n)=0$ and $e(V_n)=4$, and suppose $V_n$ is a rational homology manifold (for instance smooth). Then:

1. every $V_k$ has $b_1=b_3=0$, $b_2=2$ and $e(V_k)=4$;
2. if $V_n$ is smooth, every point of every $V_k$ has finite local fundamental group, so $V_k$ has only quotient singularities;
3. if $V_n$ is a smooth fake quadric of degree $N=2^n$, then $A_{V_n}B_{V_n}=4N$ with $A_{V_n},B_{V_n}>0$. For every $k$ with $A_{V_k},B_{V_k}>0$ we have $A_{V_k}B_{V_k}\le 2^{n+2}/4^{\,n-k}$.

*Proof.* (1) Each $V_{k+1}\to V_k$ is a degree-2 map of normal surfaces, hence the quotient by its deck involution. So $H^*(V_k;\mathbb Q)=H^*(V_{k+1};\mathbb Q)^{\iota}$ [1, Thm. III.2.4], and by induction $b_i(V_k)\le b_i(V_n)$. Hence $b_1(V_k)=b_3(V_k)=0$ and $b_2(V_k)\le2$. On the other hand $H^2(Q;\mathbb Q)\to H^2(V_n;\mathbb Q)$ is injective, because $F_v\cdot F_h=N\ne0$ and $F_v^2=F_h^2=0$, and it factors through $H^2(V_k)$. So $b_2(V_k)=2$ and $e(V_k)=4$.
(2) Near a point $P\in V_k$, the composite $V_n\to V_k$ restricts to a finite branched covering from a disjoint union of smooth germs. On links this is a branched covering $S^3\to L_P$ of $3$-manifolds from each component, and a branched covering of closed $3$-manifolds induces a map on $\pi_1$ whose image has finite index. So $\pi_1(L_P)$ is finite, and $P$ is a quotient singularity by Mumford [17] and Brieskorn [5] (see §2.2).
(3) As in §2.2, $K\equiv\frac{A}{N}F_v+\frac{B}{N}F_h$ and $K^2=2AB/N=8$. $K$ is big and $F_v,F_h$ are nef, so $A=K\cdot F_h\ge0$ and $B\ge0$, and $AB=4N\ne0$. The fibres $F_h(V_n)\to F_h(V_k)$ form a branched cover of degree $2^{n-k}$ of smooth curves, so $A_{V_n}\ge 2^{n-k}A_{V_k}$ by Riemann–Hurwitz, and likewise for $B$. ∎

So a level with an *infinite* link group, or with $b_1>0$, cannot lie below a smooth fake quadric (nor below any smooth rational homology quadric with $b_1=0$). A level with a link group whose finiteness has not been decided cannot be excluded.

For every level with only quotient singularities, Noether's formula on the minimal resolution gives a consistency check: $K_{V}^2=2A_VB_V/N\ge 8-\#\{\text{exceptional curves}\}$, with equality iff all singularities are ADE. For $X$ this reads $2=8-6$; for $Z$, $0=8-8$.

### 4.2 Links over the triple points are Seifert fibred

Double-point links are covers of $S^3$ branched over a Hopf link, hence lens spaces (or $S^3$), with finite $\pi_1$. Over a triple point we use the following.

**Lemma 4.2.** Let $V\to Q$ be a normal cover branched over $D$, $(p,p)$ a triple point, and $O$ an orbit of the local group $\Pi=\langle a,b,c\mid abc\text{ central}\rangle$, $(a,b,c)=(x_p,y_p,\delta_p)$, on the sheets; let $P\in V$ be the corresponding point. Put $z=abc$ (it acts on $O$ commuting with $a,b,c$, so all its cycles on $O$ have one length $d$). For $q\in\{a,b,c\}$ and each orbit $\omega$ of $\langle q,z\rangle$ on $O$, let $k_\omega$ be the length of the $q$-cycles in $\omega$ and $\alpha_\omega=k_\omega d/|\omega|$. Then the link $M_P$ is Seifert fibred over a closed orientable $2$-orbifold $B$ whose underlying surface has Euler characteristic $\chi_{\rm top}=-|O|/d+\#\{\omega\}$ and whose cone points have orders $\alpha_\omega>1$. If
$$\chi^{\rm orb}(B)=\chi_{\rm top}-\sum_\omega\Big(1-\frac1{\alpha_\omega}\Big)\le0,$$
then $\pi_1(M_P)$ is infinite, and $P$ is not a quotient singularity.

*Proof.* The three branches of $D$ at $(p,p)$ are the lines $z=p$, $w=p$, $z-p=w-p$, which are linear in the coordinates $(z-p,w-p)$. They meet a small sphere $S^3$ in three fibres $L_a,L_b,L_c$ of the Hopf fibration $S^3\to\mathbb P^1$, and $S^3\setminus(L_a\cup L_b\cup L_c)$ is Seifert fibred by Hopf circles over $\mathbb P^1$ minus three points. Its fundamental group is $\Pi$, and the Hopf circle $t\mapsto e^{2\pi it}\cdot x$ represents the central element $z=abc$, the product of the three meridians. The unbranched cover $M_P^\circ$ of the complement defined by $O$ is therefore fibred by the lifts of Hopf circles: a lift closes after $d$ turns, and the base is the cover $B^\circ$ of $\mathbb P^1\setminus3$ points with fibre $O/\langle z\rangle$, of degree $|O|/d$. The boundary tori of $M_P^\circ$ over $L_q$ correspond to the orbits $\omega$ of the peripheral group $\langle q,z\rangle\cong\mathbb Z^2$ (on $\partial N(L_q)$ the meridian $q$ and a Hopf circle form a basis, because two Hopf circles link once). The torus $T_\omega$ has $\pi_1(T_\omega)=\Lambda_\omega$, the stabiliser of a point of $\omega$ in $\langle q,z\rangle$, of index $|\omega|$. The normal completion glues in a solid torus whose meridian is $q^{k_\omega}$, primitive in $\Lambda_\omega$; the regular fibre on $T_\omega$ is $z^d$, also primitive. The core is therefore a fibre of multiplicity $|\det_{\Lambda_\omega}(q^{k_\omega},z^d)|=k_\omega d/|\omega|$, and the Seifert fibration extends over $M_P$ with base $B=B^\circ\cup\{\text{one cone point per }\omega\}$, so $\chi_{\rm top}(B)=-|O|/d+\#\{\omega\}$. For a Seifert fibred $3$-manifold there is a surjection $\pi_1(M_P)\twoheadrightarrow\pi_1^{\rm orb}(B)$ [20, Lemma 3.2] (see also [12]), and a closed $2$-orbifold with $\chi^{\rm orb}\le0$ is good with infinite orbifold fundamental group [20, §2]. The last assertion is §2.2. ∎

Lemma 4.2 is used only to *exclude*. As a cross-check, `verify.py` evaluates $\chi^{\rm orb}(B)$ at every triple-point orbit whose link group was decided by a coset table or by its abelianization in the census, and records agreement: finite $\Leftrightarrow\chi^{\rm orb}>0$ in all $50918$ decided cases ($50912$ finite, $6$ infinite) [E]. Independently of Lemma 4.2, for each case it excludes, the verifier searches the subgroups of index $\le6$ of the link group (SymPy's low-index algorithm; see [11]) for one with infinite abelianization, which is an elementary certificate of infinitude (Reidemeister–Schreier and Smith form).

*Example (the case raised by the referee).* Sheets $0,1,2,3$, $c=(0\,2\,1\,3)$, $(x_1,\dots,x_4;y_1,\dots,y_4)=(c,c^2,1,1;c^{-1},1,1,1)$. This cover has $e=4$ and trivial $H_1$. At $(1,1)$ the link group has abelianization $(\mathbb Z/4)^2$ and the coset enumeration exceeds $5000$ cosets. Here $a=c$, $b=c^{-1}$, $\delta=c$, so $z=c$, $d=4$, $|O|=4$, and each of $a,b,c$ gives one orbit with $\alpha=4$. So $B=S^2(4,4,4)$, $\chi^{\rm orb}=-\frac14$, and the link group is infinite. Independently, it has a subgroup of index $4$ with abelianization $\mathbb Z/4\oplus\mathbb Z^2$ [E]. This cover is a certified exclusion.

### 4.3 The census algorithm

For a node $V_k$ we compute an $\mathbb F_2$-basis of $H^1(V_k^\circ;\mathbb F_2)$ as cocycles on the Schreier graph. Its dimension is $7,7,9,11,12,11$ along Szabó's tower [E], so all $2^{d}-1$ children are enumerable. We also compute the linear functionals "value on the lift of a meridian cycle" and "value on a local stabiliser generator". Then
$$e(V_{k+1})=2e(V_k)+2\,\#\{\text{branched meridian cycles}\}-\#\{\text{points of }V_k\text{ over }\operatorname{Sing}D\text{ over which }V_{k+1}\to V_k\text{ is ramified}\},$$
which evaluates $e$ for all children by one matrix product over $\mathbb F_2$; the verifier re-checks $e=4$ directly on every class. Children with $e=4$ are reduced to isomorphism classes of covers of $Q$ by a canonical BFS relabelling (lexicographically least over all base sheets). Each class is then given exactly one of four outcomes:

* **certified exclusion (link):** some triple-point link group is certified infinite — by a positive-rank abelianization, or by Lemma 4.2 (with, in addition, the low-index certificate when one of index $\le6$ exists);
* **certified exclusion ($b_1$):** otherwise, $b_1>0$, certified by an exact rank over $\mathbb Q$ (fraction-free integer elimination). A nonzero $\dim H_1(\,\cdot\,;\mathbb F_3)$ alone is never used to exclude: it may come from $3$-torsion;
* **certified survivor:** every triple-point link group has a complete Todd–Coxeter coset table (bound $5000$, then $100000$ cosets), and $b_1=0$, certified by $\dim H_1(\,\cdot\,;\mathbb F_3)=0$ or by the exact rank;
* **UNKNOWN:** anything else, i.e. a link group whose enumeration did not finish and for which no infinitude certificate was found. Such cases are reported and never counted as exclusions.

The version of this note that was refereed counted failed coset enumerations, and nonzero $\mathbb F_3$-dimensions, as exclusions. Both are corrected here.

## 5. The census

All counts are isomorphism classes of covers of $Q$ (canonical BFS relabelling) **[E]**.

**5.1 Short towers.** Towers of length $1$ and $2$ (all covers of degree $2$ and $4$ with $2$-group monodromy):

| length | children with $e=4$ (with repetition) | classes with $e=4$ | certified survivors | certified exclusions: infinite link | certified exclusions: $b_1>0$ | UNKNOWN |
|---|---|---|---|---|---|---|
| 1 | 88 | 88 | **88** | 0 | 0 | 0 |
| 2 | 6678 | 3542 | **3266** | 276 | 0 | **0** |

Of the $276$ link exclusions at length $2$, $6$ have a triple-point link group with infinite abelianization. The other $270$ are exactly the cases in which bounded coset enumeration ($5000$ cosets) does not finish, which the first version of this note had counted as exclusions without proof. Each is now certified twice: by Lemma 4.2, with Seifert base $S^2(4,4,4)$ (hyperbolic, $264$ cases) or $S^2(2,2,2,2)$ (Euclidean, $6$ cases), and independently by a subgroup of index $\le6$ of the link group with infinite abelianization [E]. No class is excluded by $b_1$, and no class is UNKNOWN. The $3266$ survivors coincide with those of the first version; what changed is that the exclusions are now proved.

The certified survivors are exactly the covers of degree $\le4$ with $2$-group monodromy that satisfy the necessary conditions of Lemma 4.1 at every level. A complete enumeration at length $3$ would need about $6.5\cdot10^6$ candidates; we did not carry it out.

**5.2 Abelian covers.** Galois $(\mathbb Z/2)^r$-covers of $(Q,D)$ correspond to $r$-dimensional subspaces of $H^1(Q\setminus D;\mathbb F_2)\cong\mathbb F_2^7$. All four rows are recomputed by the default run of `verify.py`:

| $r$ | subspaces | $e=4$ | certified survivors ($b_1=0$, quotient singularities) | excluded: infinite link | excluded: $b_1>0$ | UNKNOWN |
|---|---|---|---|---|---|---|
| 1 | 127 | 88 | 88 | 0 | 0 | 0 |
| 2 | 2667 | 926 | 926 | 0 | 0 | 0 |
| 3 | 11811 | 1728 | 1232 | 0 | 496 | 0 |
| 4 | 11811 | 408 | 256 | 0 | 152 | 0 |

Szabó's $Z$ is one of the $1232$ abelian $(\mathbb Z/2)^3$-covers with $b_1=0$. A search for smooth abelian fake quadrics ($r=5,6,7$) and the two-step search above **all** $1232$ abelian bases were started but did not finish in the time available. We make no claim about them.

**5.3 Exhaustive search above Szabó's $Z$.** Take $n=5$ and $V_3=Z$. Lemma 4.1 then requires $A_{V_4}B_{V_4}\le32$ (when both are positive) at level $4$, and $A_{V_5}B_{V_5}=128$ at level $5$.

* Level 4: $Z$ has $84$ double covers with $e=4$. After the fibre bound of Lemma 4.1(3), $24$ classes remain, and all $24$ are certified survivors. One of the survivors is Szabó's $X$.
* Level 5: $1456$ children have $e=4$; after imposing $AB=128$ there are $16$ classes, all certified survivors ($b_1=0$ certified, all link groups with complete coset tables). **Exactly $12$ of the $16$ survivors are smooth**, hence fake quadrics: $e=4$, $b_1=0$, and $K\equiv\frac{A}{32}F_v+\frac{B}{32}F_h$ ample with $K^2=2AB/32=8$. The remaining $4$ each have one singular point, over $(1,1)$ or $(2,2)$, with link group of order $4$ (coset table).

Every case above $Z$ is decided; there is no UNKNOWN outcome there. The $12$ fake quadrics fall into two types:

| type | number | $H_1(S;\mathbb Z)$ | $(A,B)$ | fibre multiplicities (vertical; horizontal) | monodromy group | diagonal |
|---|---|---|---|---|---|---|
| (a) | 4 (incl. Szabó's) | $(\mathbb Z/2)^3\oplus\mathbb Z/4$ | $(8,16)$ ×2, $(16,8)$ ×2 | $(2,2,2,2);(2,2,2,4)$, or the same with the factors exchanged | order $2048$ | branched on $16$ sheets |
| (b) | 8 | $(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus\mathbb Z/8$ | $(8,16)$ ×4, $(16,8)$ ×4 | $\{2,2,4,4\}$ in one direction; $\{2,2,2,4\}$ or $\{2,2,4,4\}$ in the other | order $256$ | unbranched |

**Type (b) are bidisk quotients isogenous to a product.** For these covers $\delta$ acts trivially, and every line meridian has all its cycles of one length $m$ [E]. So $S\to Q$ is an orbifold covering of $(\mathbb P^1,\mathbf m_v)\times(\mathbb P^1,\mathbf m_h)$, and both factors are hyperbolic ($\chi^{\rm orb}=-\frac12$ or $-\frac14$). Hence $\tilde S=\mathbb H\times\mathbb H$ and $\pi_1(S)$ is a torsion-free finite-index subgroup of $\Gamma_v\times\Gamma_h$, so $S$ is isogenous to a product of curves. Catanese–Keum–Kim–Lee [7] list fake quadrics isogenous to a product with exactly this $H_1$, $(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus\mathbb Z/8$, for $G(32)$ with signatures $[2,2,4,4],[2,2,2,4]$ and for $G(16)$. The census therefore re-finds known surfaces of this kind. We have not matched each of our eight covers to a specific entry.

**Type (a) are of Szabó's kind.** The diagonal is branched, every one has $\pi_1$ infinite (two connected fibrations with infinite orbifold bases, as in §3), and $H_1=(\mathbb Z/2)^3\oplus\mathbb Z/4$. This value does not occur in the list of [7] for surfaces isogenous to a product. One of the four is Szabó's $S$. One other has the same fibre multiplicities. The remaining two have the roles of the factors exchanged: the multiplicity-$4$ fibre is vertical. All four have the same $H_1$, the same monodromy-group order and the same multiplicity data up to exchanging the factors. We expect them to be images of $S$ under the symmetries of the configuration (exchanging the factors, the Klein four-group of $PGL_2$ preserving $T$, the braid group of the four points), which we did not compute. **So, inside this family, we find no fake quadric of Szabó's kind that is distinguishable from $S$ by these invariants.** Whether the three others are non-aspherical in the same way is not checked: Szabó's $\mathbb{RP}^2$ argument is specific to his labelling.

In short: above Szabó's Enriques-type $Z$ there are exactly $12$ fake quadrics of degree $32$, up to isomorphism of covers. Eight are isogenous to a product (bidisk quotients). Four, Szabó's among them, have branched diagonal, $H_1=(\mathbb Z/2)^3\oplus\mathbb Z/4$ and infinite $\pi_1$.

## 6. Consequences

**Picard group and lattice.** $p_g=q=0$, so $\operatorname{Pic}(S)\cong H^2(S;\mathbb Z)$ and $\operatorname{Tors}\operatorname{Pic}(S)\cong\operatorname{Tors}H_1(S;\mathbb Z)\cong(\mathbb Z/2)^3\oplus\mathbb Z/4$. $\operatorname{Num}(S)$ is unimodular of rank 2 and signature 0, so it is $U$ or $\langle1\rangle\oplus\langle-1\rangle$. Let $\Phi$ be the reduced vertical fibre over $z=p$ and $\Psi$ the reduced fibre over $w=4$, so that $F_v\equiv2\Phi$ and $F_h\equiv4\Psi$. Then $\Phi\cdot\Psi=4$ and $K\equiv\frac12\Phi+2\Psi$. Integrality of $K$ forces $\Phi'=\Phi/2\in\operatorname{Num}$, with $\Phi'\cdot\Psi=2$ and $K\equiv\Phi'+2\Psi$. Two cases are possible: either $\operatorname{Num}\cong U$ with $\Phi'$ divisible by $2$ and $K$ even, or $\operatorname{Num}$ is odd with $\Phi'=h+l$, $\Psi=h-l$. We have not decided which. An odd answer would make $S$ an *odd* fake quadric in the sense of Catanese [9]. Hodge numbers: $h^{1,1}=2$, $h^{2,0}=h^{1,0}=0$. $\pi_2(S)=\pi_2(\tilde S)\cong H_2(\tilde S;\mathbb Z)$ is nonzero (Szabó's Remark 4.1). Since $\pi_1(S)$ is infinite, $\tilde S$ is non-compact; we do not determine the rank of $\pi_2(S)$.

**Bloch's conjecture.** For surfaces with $p_g=0$ it is known in many classes: Bloch–Kas–Lieberman [14] for $\kappa<2$; surfaces with finite-dimensional motive (Kimura [13]), for example those dominated by products of curves, which covers all fake quadrics isogenous to a product [2]; Barlow, Catanese and others by Voisin's method; and others. We know of **no** classical result covering $S$, $X$ or $Y$. $S$ is not dominated by a product of curves by any construction we know: the étale covers of §3.2 map *to* curves, which is the wrong direction for Kimura's argument. The preprint [15] claims the conjecture for all smooth projective surfaces with $p_g=q=0$. If that claim is correct, it applies to $S$, to $Y$ and to the minimal resolutions of the surfaces in §5. We cite it as a claim only.

## 7. Weaknesses and scope

* Theorem A is elementary once the cycle structure is noticed. It is still not in [22], which proves non-asphericity but says nothing about the size of $\pi_1$. Theorem B depends on two exact rational ranks, of matrices with $3585$ and $897$ columns, computed by fraction-free elimination in the verifier; it does not determine $K$.
* We do not determine $\pi_1(S)$ up to isomorphism.
* In the three censuses that were completed (towers of length $\le2$, abelian covers with $r\le4$, length-two towers above Szabó's $Z$) no case is UNKNOWN. This is a computational outcome, not a theorem about the method: with other data the same protocol could leave cases undecided, and it would report them. A full enumeration of towers of length $5$ was not feasible. The search above all $1232$ abelian $(\mathbb Z/2)^3$-bases and the abelian searches with $r\ge5$ were not completed, and degree $64$ was not reached.
* Lemma 4.2 relies on standard Seifert-fibred $3$-manifold theory [20]; the low-index certificates are an independent, elementary check of every exclusion where one of index $\le6$ exists.
* We identify fake quadrics in the census up to isomorphism of covers of $Q$ (relabelling of sheets). We do not compute the action of the braid group of the four points, so deformation-equivalent covers may be listed separately; their invariants then coincide.
* $\ell^2=1$ is taken from Szabó's geometric argument.

## References

[1] G. E. Bredon, *Introduction to Compact Transformation Groups*, Pure and Applied Mathematics 46, Academic Press, New York, 1972.
[2] I. Bauer, F. Catanese, F. Grunewald, The classification of surfaces with $p_g=q=0$ isogenous to a product of curves, *Pure Appl. Math. Q.* 4 (2008), no. 2, 547–586.
[3] I. Bauer, F. Catanese, R. Pignatelli, Surfaces of general type with geometric genus zero: a survey, in *Complex and Differential Geometry*, Springer Proc. Math. 8 (2011), 1–48.
[4] L. Borisov, C. Rito, Explicit bicanonical models of eight fake quadrics, arXiv:2608.12296, 2026.
[5] E. Brieskorn, Rationale Singularitäten komplexer Flächen, *Invent. Math.* 4 (1968), 336–358.
[6] F. Catanese, Fibred Kähler and quasi-projective groups, *Adv. Geom.* 2003, suppl., S13–S27.
[7] F. Catanese, J. Keum, D. G. Kim, K.-S. Lee, Odd and even fake quadrics isogenous to a product, arXiv:2611.06077, 2026.
[8] P. Cascini, F. Catanese, Y. Chen, J. Keum, Mori dream spaces and $\mathbb Q$-homology quadrics, *Pacific J. Math.* 339 (2025), 223–242.
[9] F. Catanese, Odd fake $\mathbb Q$-homology quadrics exist, arXiv:2504.17475, 2025.
[10] A. Džambić, Fake quadrics from irreducible lattices acting on the product of upper half planes, *Math. Ann.* 360 (2014), 23–51.
[11] D. Holt, B. Eick, E. O'Brien, *Handbook of Computational Group Theory*, Chapman & Hall/CRC, 2005 (coset enumeration, Reidemeister–Schreier, low-index subgroups).
[12] M. Jankins, W. D. Neumann, *Lectures on Seifert Manifolds*, Brandeis Lecture Notes 2, Brandeis University, 1983.
[13] S.-I. Kimura, Chow groups are finite dimensional, in some sense, *Math. Ann.* 331 (2005), 173–201.
[14] S. Bloch, A. Kas, D. Lieberman, Zero cycles on surfaces with $p_g=0$, *Compositio Math.* 33 (1976), 135–145.
[15] OpenAI, Bloch's conjecture for surfaces with $p_g=0$, preprint, 24 September 2026 (cited as a claim).
[16] B. Linowitz, M. Stover, J. Voight, Commensurability classes of fake quadrics, *Selecta Math. (N.S.)* 25 (2019), Paper No. 48.
[17] D. Mumford, The topology of normal singularities of an algebraic surface and a criterion for simplicity, *Publ. Math. IHÉS* 9 (1961), 5–22.
[18] D. Prill, Local classification of quotients of complex manifolds by discontinuous groups, *Duke Math. J.* 34 (1967), 375–386.
[19] C. Rito, Computation of singular Godeaux surfaces and a new explicit fake quadric, arXiv:2509.08198, 2025.
[20] P. Scott, The geometries of 3-manifolds, *Bull. London Math. Soc.* 15 (1983), 401–487.
[21] I. H. Shavel, A class of algebraic surfaces of general type constructed from quaternion algebras, *Pacific J. Math.* 76 (1978), 221–245.
[22] Z. Szabó, A fake quadric that is not a bidisk quotient, arXiv:2611.33669, submitted 25 November 2026.
