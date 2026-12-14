# Khovanov spectra of three-strand pretzel links: reduction to cores, transported Steenrod squares, and a mod 4 law for Chang summands

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The mathematical arguments, the computer code and the computations were produced by the AI. Every computational claim can be reproduced with the supplementary code (`verify.py` re-runs the checks); the operator is responsible for the submission.

## Abstract

Building on our proof that the integral Khovanov homology of the pretzel links P(-p,q,r) has only Z/2 torsion when min(p+q,q+r,r+p) <= 30, we determine their Lipshitz–Sarkar Khovanov spectra in that range. (A) Column reduction: by the Lipshitz–Sarkar skein cofibration, used as by Willis for torus links, a quantum grading does not change when the extreme slice of a twist column is acyclic; applied to all three columns, it reduces every grading of every P(-p,q,r) to one of 157 "cores". (B) Transport: closed formulas over F_2 for chain maps G, F between Bar-Natan's simplified twist complex and the cube of resolutions of a twist column, with FG = id, let us evaluate the Lipshitz–Sarkar formula for Sq^2 on small explicit cocycles. This computes Sq^2 exactly on diagrams with up to 47 crossings and agrees with knotkit and with our 13-crossing census wherever they overlap. (C) Chain-level periodicity controls the family tails. Result: in every quantum grading, the spectrum of every such link is an explicit wedge of spheres, mod 2 Moore spectra and at most one suspended copy of RP^5/RP^2 or RP^4/RP^1, except for an explicit set of gradings of P(-p,p,r) with p even and r >= 31-p. The Chang summands obey a mod 4 law: outside those gradings, the spectrum is a wedge of Moore spectra if and only if p is not 2 mod 4 or p > min(q,r). Thus the knots P(-6,7,r), r >= 7 odd, of braid index 5, have non-Moore spectra, the homologically thick knots P(-4,5,r) have Moore spectra in every grading, and P(-2,2,r), 4 <= r <= 28, has r-2 Chang summands. We conjecture the mod 4 law for all pretzel links and a 2-periodicity in the open gradings, supported by all computed cases. All computations are exact and re-run by a verifier.

## 1. Introduction

Lipshitz and Sarkar [1] associated with every link diagram $D$ and quantum grading $j$ a finite CW spectrum $\mathcal X^j_{Kh}(D)$ whose cellular cochain complex is the Khovanov complex; its stable homotopy type is a link invariant. It can carry more information than Khovanov homology: the second Steenrod square $\mathrm{Sq}^2$ on $Kh(L;\mathbb F_2)$, given by a combinatorial formula in [2], is often non-zero [2, 3, 4]. When a quantum grading has *cell width* at most three and all torsion is $\mathbb Z/2$, the stable homotopy type is determined by $Kh(L;\mathbb Z)$ together with $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$, through Chang's classification [5, 6] (this is the invariant $St$ of [2, Def. 4.3]; see [7, Thm. A] for arbitrary torsion).

In [8] we proved that the integral unreduced Khovanov homology of the three-strand pretzel links $P(-p,q,r)$, $p,q,r\ge1$, has only $\mathbb Z/2$ torsion whenever $\min(p+q,q+r,r+p)\le 30$. In this paper we determine their **Lipshitz–Sarkar spectra** in the same range, up to an explicit and conjecturally periodic set of gradings of the links $P(-p,p,r)$ with $p$ even.

Gradings. We work in the *model gradings* $(t,j)$ of the twist model of [8] (Section 2.2). For the knots $P(-p,q,r)$ with $p$ even and $q,r$ odd, every crossing of the standard diagram is negative and the normalised Khovanov gradings are $(i,j_{\rm norm})=(t-p,\;j-2p-q-r)$; for links, `code/transport.py` computes the translation.

### Results

Labels: **[T]** theorem (computer-assisted where stated; the computer-assisted inputs are listed in the proofs); **[K]** known result, quoted; **[C]** finite computation with stated coverage; **[Q]** conjecture.

- **Theorem A [T] (column reduction).** Let $D=P(-p,q,r)$ and let $j$ be a quantum grading. If the extreme slice of one of the three twist columns (Definition 3.1) has no homology in quantum grading $j$, then $\mathcal X^j(D)\simeq\mathcal X^j(D')$, where $D'$ is the pretzel diagram with that column shortened by one crossing. Iterating, every quantum grading of every $P(-p,q,r)$ is stably equivalent to a grading of a *core*. The proof is the skein cofibration of Lipshitz–Sarkar [1, Lemma 3.32] used as by Willis [9]; what is new is its systematic use in all three columns.
- **Theorem B [T] (transport).** For a two-strand twist column we give closed formulas over $\mathbb F_2$ for chain maps $G$ from Bar-Natan's simplified twist complex [10, 11] to the cube of resolutions of the column and $F$ back, with $F\circ G=\mathrm{id}$ (Proposition 4.1). Hence $\mathrm{Sq}^i$ on $Kh(P(-p,q,r);\mathbb F_2)$ equals $F_*\circ\mathrm{Sq}^i\circ G_*$, where the Lipshitz–Sarkar formula is only evaluated on the explicit cube cocycles $G(c)$. This computes $\mathrm{Sq}^2$ exactly for pretzel diagrams with up to 47 crossings; the implementation agrees with Seed's knotkit [13] and with our census [7] wherever they overlap.
- **Theorem C [T, computer-assisted] (determination).** Let $p,q,r\ge1$, $\min(p+q,q+r,r+p)\le30$. In every quantum grading, $\mathcal X^j_{Kh}(P(-p,q,r))$ is stably equivalent to an explicit wedge of spheres, mod 2 Moore spectra, and at most one suspension of $C_1=\Sigma^{-3}\mathbb RP^5/\mathbb RP^2$ or of $C^1=\Sigma^{-2}\mathbb RP^4/\mathbb RP^1$; $C_\eta=\Sigma^{-2}\mathbb CP^2$ and $C_1^1=\Sigma^{-2}\mathbb RP^2\wedge\mathbb RP^2$ never occur. The only exceptions are the gradings $j=-(2k-3)$, $31-p\le k\le r$, of the links $P(-p,p,r)\cong P(-p,r,p)$ with $p\in\{2,4,\dots,14\}$ and $r\ge 31-p$: each of them is equivalent to the grading $-(2k-3)$ of $P(-p,p,k)$, has Khovanov homology of cell width three, and is not determined here.
- **Theorem D [T, computer-assisted] (the Chang summands; a mod 4 law).** For every link in Theorem C, write $a=\min(q,r)$, $b=\max(q,r)$. If $p\not\equiv2\pmod 4$ or $a<p$, then $\mathcal X_{Kh}(P(-p,q,r))$ is a wedge of Moore spectra (for $p\equiv0\bmod4$, $a=p$, $b\ge31-p$: outside the exceptional gradings of Theorem C). If $p\equiv2\pmod4$ and $a\ge p$, the Chang summands are exactly:
  - one $C^1$, in the model grading $(t,j)=(-p,\,-(2p-3))$ (bottom cell);
  - if $a=p$: for each $k$ with $p+2\le k\le b$, one summand in the grading $(-k,-(2k-3))$, equal to $C^1$ for $k$ even and $C_1$ for $k$ odd (for $k\ge31-p$ this is part of Conjecture F);
  - if $a>p$ and $b\ge p+3$: one $C_1$, in the model grading $(-(p+3),-(2p+3))$.

  In particular, for $p\equiv2\pmod4$ and odd $q,r$ with $p<q\le r$, $p+q\le30$, the knot $P(-p,q,r)$ has exactly two Chang summands when $r\ge p+3$ (one if $r<p+3$): a suspension of $C^1$ whose bottom cell lies in normalised bidegree $(i,j)=(-2p,\,3-4p-q-r)$, and a suspension of $C_1$ whose bottom cell lies in $(-2p-3,\,-3-4p-q-r)$; all other summands are Moore spectra and spheres. These knots have braid index $p/2+2\in\{3,5,7,9\}$ [12]. On the other hand the knots $P(-4,5,r)$, $r\ge5$ odd, are homologically thick [8, Cor. C] and yet their Khovanov spectra are wedges of Moore spectra in every quantum grading. The links $P(-2,2,r)$, $4\le r\le28$, have $r-2$ Chang summands, so the number of Chang summands is unbounded in the range.
- **Conjectures E, F [Q].** E: the mod 4 law of Theorem D holds for all $p,q,r\ge1$. F: the remaining gradings behave as in Theorem D, i.e. $\mathcal X^{-(2k-3)}(P(-p,p,k))$ has exactly one Chang summand, $C^1$ for even $k$ and $C_1$ for odd $k$, when $p\equiv2\pmod4$, and none when $p\equiv0\pmod4$, for all $k\ge p+2$. Lemma 5.1(b) shows that the Khovanov homology of these gradings is $2$-periodic in $k$, and the conjecture holds in all 94 computed cases.

**What is and is not new.** The cofibration lemma behind Theorem A is due to Lipshitz–Sarkar [1, Lemma 3.32]; its use for twisting is Willis's [9] (torus links); we claim no novelty for the principle. The simplified twist complexes are Bar-Natan's [10, 11]; the $\mathrm{Sq}^2$ formula is Lipshitz–Sarkar's [2], implemented following knotkit [13]; Chang's classification and $St$ are [5, 6, 2, 7]; the integral homology and the absence of odd and $\mathbb Z/4$ torsion are from [8]. New are: the reduction of every grading of every $P(-p,q,r)$ to cores and the chain-level control of the tails (Theorem A, Section 5); the closed-form transport maps (Theorem B), which make $\mathrm{Sq}^2$ computable on diagrams far beyond whole-cube programs; the determination of the stable homotopy types (Theorem C); and the mod 4 pattern (Theorem D, Conjecture E). We are not aware of an earlier determination of $\mathcal X_{Kh}$ in all quantum gradings for an infinite family of homologically thick knots other than torus knots. Section 8 compares with the literature.

## 2. Background

### 2.1 Khovanov spectra and the skein cofibration [K]

For a diagram $D$ with crossings $c_1,\dots,c_N$, Lipshitz–Sarkar [1] build a framed flow category $\mathscr C_K(D)$ covering the cube flow category; its objects are the Khovanov generators $(v,x)$, $v\in\{0,1\}^N$ a resolution and $x$ a labelling of its circles by $v_\pm$. The realisation $\mathcal X^j(D)$ is a finite CW spectrum with one cell per generator of quantum grading $j$, and its reduced cellular cochain complex is the Khovanov complex [1, Thm. 1]. We use *unnormalised* gradings (cube degree $|v|$, quantum degree $|v|+\#v_+-\#v_-$); then $\mathcal X^{j+n_+-2n_-}_{Kh}(L)=\Sigma^{-n_-}\mathcal X^j(D)$.

**Fact 2.1** ([1, Lemma 3.32]; restated in [9, Lemma 2.1]). Let $\mathscr C'\subset\mathscr C$ be a downward closed full subcategory of a framed flow category and $\mathscr C''$ the complementary (upward closed) full subcategory. Then $|\mathscr C'|$ is a subcomplex of $|\mathscr C|$ with quotient $|\mathscr C''|$. Hence, if the cochain complex of $\mathscr C''$ is acyclic, $|\mathscr C'|\to|\mathscr C|$ is a stable homotopy equivalence; if that of $\mathscr C'$ is acyclic, $|\mathscr C|\to|\mathscr C''|$ is one.

(The second sentence follows from the cofibration sequence, since a finite CW spectrum with vanishing integral cohomology is contractible.) For a crossing $c$ of $D$, the generators with $c$ $0$-resolved form a downward closed full subcategory, which is a Khovanov flow category of the $0$-resolution $D_0$ (with the restricted sign and frame assignments and ladybug matchings), and the complement is one of the $1$-resolution $D_1$, shifted by one in cube and quantum degree [1, §3, §6].

### 2.2 The twist model [K]

Following [8, §2–3] (after Bar-Natan [10, 11] and Khovanov [14, §6.2]), a two-strand twist column of $n$ crossings is replaced by
$$E\xrightarrow{s}H\{1\}\xrightarrow{a}H\{3\}\xrightarrow{b}\cdots\to H\{2n-1\}\quad(\text{type }+,\ \text{positions }0,\dots,n),$$
or by its dual $H\{-(2n-1)\}\to\cdots\to H\{-1\}\xrightarrow{s}E$ (type $-$, positions $-n,\dots,0$). Here $E$ is the pair of vertical arcs, $H$ the cap over the cup, $s$ the saddle, $a=x_t-x_b$, $b=x_t+x_b$, with $x_t,x_b$ a dot on the top or bottom arc; over $\mathbb F_2$, $a=b=x_t+x_b$. Doing this in the three columns of the standard diagram of $P(-p,q,r)$ with column types $(+,-,-)$ ("model A" of [8]) gives a complex $T(p,q,r)$ homotopy equivalent to the Khovanov complex, with at most $8(p+1)(q+1)(r+1)$ generators. The *model gradings* $(t,j)$ are the unnormalised gradings shifted by $-(q+r)$ in both degrees.

### 2.3 Steenrod squares and Chang spectra [K]

The Lipshitz–Sarkar formula [2, §3] computes $\langle\mathrm{Sq}^2c,x\rangle$, for a cocycle $c$ of the cube complex and a generator $x$ two degrees higher, as the number mod 2 of components of a graph built from the ladybug matching and a boundary matching of $c$, corrected by the sign and frame assignments; $\mathrm{Sq}^1$ is the Bockstein, given by the boundary matching alone. We implement both exactly as Seed's knotkit does (`steenrod_square.cpp` of [13]).

The *cell width* $w$ of a quantum grading is the number of consecutive cube degrees spanned by $Kh^{*,j}(\,\cdot\,;\mathbb F_2)$ [7, Def. 2.1]. If $w\le2$, $\mathcal X^j$ is a wedge of Moore spectra and spheres determined by $Kh^{*,j}(\,\cdot\,;\mathbb Z)$ [7, Cor. B]. If $w=3$, with cells in degrees $n,n+1,n+2$, and all torsion is $\mathbb Z/2$, then [2, Prop. 4.2, Cor. 4.4], [7, Thm. A(5)] $\mathcal X^j$ is a unique wedge of spheres, Moore spectra and suspensions of $C_\eta,C_1,C^1,C_1^1$, with
$$(m(C_\eta),m(C_1),m(C^1),m(C_1^1))=(N_{\infty\infty},\;N_{1\infty}-N_{\infty\infty},\;N_{\infty0}-N_{\infty\infty},\;N_{10}-N_{\infty0}-N_{1\infty}+N_{\infty\infty}),$$
where $N_{10}=\operatorname{rk}\mathrm{Sq}^2|_{H^n}$, $N_{\infty0}=\operatorname{rk}\mathrm{Sq}^2|_{\ker\mathrm{Sq}^1}$, $N_{1\infty}=\operatorname{rk}(\mathrm{Sq}^2\bmod\operatorname{im}\mathrm{Sq}^1)$ and $N_{\infty\infty}=\operatorname{rk}(\mathrm{Sq}^2|_{\ker\mathrm{Sq}^1}\bmod\operatorname{im}\mathrm{Sq}^1)$ (`code/stinv.py`). In the range of Theorem C all torsion is $\mathbb Z/2$ [8], and every grading has $w\le3$ (Proposition 5.2).

## 3. Column reduction

**Definition 3.1.** Let $D=P(-p,q,r)$ (model A) and let $C$ be one of its columns, of length $n\ge1$. The *extreme slice* $S_C\subset T(p,q,r)$ is spanned by the generators whose $C$-position is $n$ (type $+$) or $-n$ (type $-$). For type $+$ it is a subcomplex, for type $-$ a quotient complex.

Number the crossings of $C$ as $c_1,\dots,c_n$ from the end of the column that carries position $0$ of the twist complex. Then $c_n$ is the crossing resolved last in Bar-Natan's inductive simplification, and position $\pm n$ of the twist complex comes from the resolutions in which $c_n$ is $1$-resolved (type $+$), resp. $0$-resolved (type $-$).

**Lemma 3.2.** Let $U$ be the subcomplex of the Khovanov cube complex of $D$ spanned by the generators with $c_n$ $1$-resolved (type $+$), resp. the quotient complex spanned by those with $c_n$ $0$-resolved (type $-$). Then $H^{t,j}(U)\cong H^{t,j}(S_C)$ for all $(t,j)$ (model gradings).

*Proof.* Type $+$. $U$ is the Khovanov complex of the diagram $D^{(1)}$ in which $c_n$ is $1$-resolved, shifted by $[1]\{1\}$. In $D^{(1)}$ the column has become an $H$ together with the $n-1$ crossings $c_1,\dots,c_{n-1}$, which are now Reidemeister I kinks whose $1$-resolution splits off a small circle; removing such a kink is a homotopy equivalence of degree $[1]\{2\}$ [14, 10]. Hence $H(U)\cong Kh(D^H)[n]\{2n-1\}$, where $D^H$ is $D$ with the column replaced by $H$. By construction $S_C$ is the twist model of $D^H$ in the other two columns, shifted by $[n]\{2n-1\}$, and the twist model computes $Kh(D^H)$ [10, 8]. Type $-$. $U$ is the Khovanov complex of the $0$-resolution $D^{(0)}$; its $n-1$ remaining crossings are kinks whose $0$-resolution splits off a small circle, each removed by an equivalence of degree $[0]\{-1\}$, so $H(U)\cong Kh(D^H)\{-(n-1)\}$ in unnormalised gradings, which is $Kh(D^H)[-n]\{-(2n-1)\}$ in model gradings, i.e. the homology of $S_C$. $\square$

(Check X2 in `verify.py` confirms Lemma 3.2 directly on whole cubes.)

**Theorem A.** If $H^{*,j}(S_C)=0$, then $\mathcal X^j(D)\simeq\mathcal X^j(D')$, where $D'$ is $D$ with the column $C$ shortened by one crossing; the gradings are model gradings for both diagrams.

*Proof.* Type $+$: the $0$-resolution of $c_n$ continues the strands, so the downward closed subcategory "$c_n$ $0$-resolved" is a Khovanov flow category of $D'$, with the same unnormalised gradings, and the twist model of $D'$ is that of $D$ with position $n$ deleted, with the same model gradings. The complementary subcategory has cochain complex $U$, which is acyclic in quantum grading $j$ by Lemma 3.2. Fact 2.1 gives $\mathcal X^j(D')\simeq\mathcal X^j(D)$. Type $-$: the downward closed subcategory "$c_n$ $0$-resolved" has complex $U$, acyclic in grading $j$; by Fact 2.1, $\mathcal X^j(D)\to|\{c_n\ 1\text{-resolved}\}|^j$ is an equivalence, and the target is a flow category of $D'$ shifted by one in cube and quantum degree, which is no shift in model gradings. $\square$

**Definition 3.3.** Applying Theorem A as long as some extreme slice is acyclic in grading $j$ produces $(p',q',r')\le(p,q,r)$ with $\mathcal X^j(P(-p,q,r))\simeq\mathcal X^j(P(-p',q',r'))$; we call $(p',q',r';j)$ (up to $q'\leftrightarrow r'$, a symmetry that preserves model gradings) the *core* of $(p,q,r;j)$ (`certify.reduce_to_core`).

*Remark 3.4.* The criterion "$H^{*,j}(S_C)=0$" is decided exactly, since $S_C$ is a small complex (the twist model of a $2$-bridge link). Reductions are drastic: every width-three grading of every $P(-2,q,r)$ with $5\le q\le 28$ and $r\ge5$ reduces to one of the two cores $(2,2,2;-1)$ and $(2,5,5;-7)$, which have 6 and 12 crossings. Willis's vanishing criterion for torus links [9, §3–4] is a quantum-degree bound; here the slices are generally not zero as complexes, only acyclic.

## 4. Transported Steenrod squares

### 4.1 The column maps

Delooping the small circles of the cube of resolutions of a column [11] turns it into a complex of objects $(v,\ell)$, $v\in\{0,1\}^n$, $\ell$ a labelling of the small circles, each object being $E$ or $H$ with a quantum shift. Morphisms between $4$-ended crossingless tangles mod 2 (Khovanov's relations, $x^2=0$, neck cutting) have bases $\{1,x_l,x_r,x_lx_r\}$ ($E\to E$), $\{1,x_t,x_b,x_tx_b\}$ ($H\to H$), $\{s,xs\}$ ($E\leftrightarrow H$), with $s\circ s=x_1+x_2$ (`code/colcx.py`, check C3). For type $+$ let $p_k=(1^k0^{n-k},\,v_+^{\,k-1})$; for type $-$ let $q_k=(0^k1^{n-k},\,v_-^{\,k-1})$.

**Proposition 4.1 (closed forms).** Identify the simplified twist complex with the objects $p_0=E,p_1,\dots,p_n$ (type $+$), resp. $q_n,\dots,q_1,q_0=E$ (type $-$). Define over $\mathbb F_2$:

- type $+$: $G(p_k)=\sum_{|v|=k}(v,v_+^{\,k-1})$ (identity morphisms); $F(v,\ell)=0$ unless $v=1^k0^{n-k}$, in which case $F(v,\ell)=p_k$ if all labels are $v_+$, $F(v,\ell)=x_t\,p_k$ if exactly one label is $v_-$, and $0$ otherwise;
- type $-$: $G(q_k)=q_k+x_t\sum_\ell(0^k1^{n-k},\ell)$, the sum over the labellings with exactly one $v_+$; $F(v,v_-^{\,k-1})=q_k$ whenever $v$ has $k$ zeros, and $F=0$ on all other objects.

Then $F$ and $G$ are chain maps between the delooped cube complex and the twist complex, and $F\circ G=\mathrm{id}$. They coincide with the maps produced by Gaussian elimination of identity components.

*Proof (type $+$).* Let $k\ge1$ and let $w$, $|w|=k+1$, have its $1$'s at $u_1<\dots<u_{k+1}$. In $d(G(p_k))$ the coefficient of $(w,v_+^{\,k})$ comes from the two cube edges that create the first and the last $1$ of $w$: a new top (bottom) $H$ splits off a small circle from the circle through the top (bottom) arc, and the component on the $v_+$ label of the new small circle is $x_t$ (resp. $x_b$). Their sum $x_t+x_b$ is the coefficient in $G(d\,p_k)=G((x_t+x_b)p_{k+1})$. The coefficient of $(w,\ell)$ with exactly one $v_-$, on the small circle between $u_m$ and $u_{m+1}$, receives exactly two identity contributions, from the edges creating $u_m$ and $u_{m+1}$ (an interior new $1$ splits a $v_+$ small circle into $v_+v_-+v_-v_+$; a new first or last $1$ creates a first or last small circle whose $v_-$ component is the identity); so it vanishes. No other labellings occur, and $G$ commutes with $s$ trivially. For $F$: only edges into prefixes $1^{k+1}0^{n-k-1}$ matter. From $p_k$ itself, the edge creating the $(k+1)$-st crossing yields labels $(\ell,v_+)$ with $x_b$ and $(\ell,v_-)$ with $1$; applying $F$ gives $x_b+x_t=(x_t+x_b)F(p_k)$ if $\ell$ is all $v_+$, $x_tx_b=(x_t+x_b)x_t$ if $\ell$ has one $v_-$, and $0$ otherwise. From a non-prefix $v=1^{k+1}0^{n-k-1}-e_i$, $i\le k$ (where $F(v)=0$), the edge creating $i$ gives $x_t\cdot1+1\cdot x_t$ if $i=1$, and a split $v_+\mapsto v_+v_-+v_-v_+$ followed by $F$, i.e. $x_t+x_t$, if $1<i\le k$; both vanish. Finally $F(G(p_k))=F(p_k)=p_k$. Type $-$: turning cobordisms upside down identifies the cube complex of a type $-$ column with the dual of a type $+$ column (the Frobenius pairing exchanges $v_+$ and $v_-$), and under this duality the stated maps are $G=F_+^\vee$, $F=G_+^\vee$. $\square$

The formulas were also verified by computer in the cobordism algebra for $n\le12$ and both types, with a negative control (checks C1, C2); the agreement with Gaussian elimination was checked for $n\le7$.

### 4.2 Transport

Tensoring the column maps (planar composition; over $\mathbb F_2$ there are no signs) and applying Khovanov's TQFT to the closure gives chain maps
$$G:T(p,q,r)\otimes\mathbb F_2\to C^*(D;\mathbb F_2),\qquad F:C^*(D;\mathbb F_2)\to T(p,q,r)\otimes\mathbb F_2,\qquad F\circ G=\mathrm{id}.$$
Both complexes compute $Kh(D;\mathbb F_2)$, so $G_*$ is an isomorphism with inverse $F_*$.

**Theorem B.** For $i=1,2$, the map $F_*\circ\mathrm{Sq}^i\circ G_*$ on $H(T(p,q,r);\mathbb F_2)$ is conjugate via $G_*$ to the Lipshitz–Sarkar operation $\mathrm{Sq}^i$ on $Kh(D;\mathbb F_2)$. In particular the numbers $N_{**}$ of Section 2.3, hence the stable homotopy type of a width-three grading with only $\mathbb Z/2$ torsion, can be computed from these maps.

*Proof.* $F_*=G_*^{-1}$. $\square$

*Implementation* (`code/transport.py`, `code/khcube.py`). We use a PD code of the model-A diagram whose crossings are numbered column by column, so that the circles of every resolution are known in terms of the column data. A basis of $H^n(T;\mathbb F_2)$ is computed in the small model; for each basis cocycle $c$, $G(c)$ is formed explicitly, $\mathrm{Sq}^1G(c)$ and $\mathrm{Sq}^2G(c)$ are evaluated with the Lipshitz–Sarkar formula on the cube of the actual diagram, and $F$ maps the results back. The support of $G(c)$ is a sum of products $\binom pk\cdot k_2\cdot k_3$ (at most $1.7\times10^6$ generators for the largest core, $(14,16,17)$, against about $10^{14}$ generators of the whole cube); the formula is evaluated in buckets of target states (grouped by the resolution of the $p$-column), which keeps the memory small and gives exactly the same cochains (check E3). For most cores with 37 or more crossings the same bucketed formulas were evaluated by a C++ port (`code/sqfast.cpp`), which produces exactly the same cochains as the Python code (check E4). At run time we check that $G(c)$ is a cocycle, that $F(G(c))=c$, and that $\operatorname{rk}\mathrm{Sq}^1$ equals the number of $\mathbb Z/2$ summands one degree up.

**Validation.** (i) Our cube complex and our implementation of [2] agree with knotkit [13] on the ranks of $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$ in every bidegree for 27 diagrams (13 tabulated knots, 14 pretzel diagrams; check E1), and with the $St$ invariants of the census [7] in every grading of all 53 knots with Chang summands and at most 11 crossings (check E2). (ii) On whole cubes, transported and direct computations give the same $St$ (check X1). (iii) For the 68 pretzel knots with at most 13 crossings that SnapPy identifies with knots of the census, our results agree with [7] in every grading, including the non-Moore knots $P(-2,3,7)=12n_{242}$ and $P(-2,5,5)=12n_{725}$ (`data/pretzel_vs_census.json`). (iv) Theorem A was tested numerically: for 300 randomly chosen width-three gradings of non-core triples with at most 32 crossings, the directly transported $St$ equals that of the core (check K2).

## 5. Families

Fix $(p,q)$ and let $D_r=P(-p,q,r)$, $r\ge0$ ($D_0$ is the two-column diagram); in model A the $r$-column has type $-$. Let $[x_{lo},x_{hi}]$ be the quantum range of the twist-model generators at $r$-position $-1$ and $[y_{lo},y_{hi}]$ that at $r$-position $0$; the generators at position $-k$ have quantum degrees in $[x_{lo}-2(k-1),x_{hi}-2(k-1)]$. Put $W=x_{hi}-x_{lo}+1$ and let $M_0$ be the least $m$ with $m-\lfloor(W-1)/2\rfloor\ge3$ and $x_{hi}-2(m-3)<y_{lo}$. The *tail window* of $D_m$ is $[x_{lo}-2(m-1),\,x_{hi}-2(m-1)]$.

**Lemma 5.1.** (a) For all $r\ge0$ and $j$, $\mathcal X^j(D_r)\simeq\mathcal X^j(D_m)$ with $m=\min(r,k_1(j))$, $k_1(j)=\lfloor(x_{hi}-j)/2\rfloor+1$ ($k_1=0$ if $j>x_{hi}$). Hence every non-contractible grading of $D_r$ is equivalent to a grading of $D_0$ or to a tail-window grading of some $D_m$, $1\le m\le r$.
(b) For $m\ge M_0$ the twist-model complex of $D_m$ restricted to its tail window is isomorphic, grading by grading, to that of $D_{m-2}$ restricted to its tail window, by shifting $r$-positions by $2$; the bigradings change by $(t,j)\mapsto(t+2,j+4)$.

*Proof.* (a) The slices at $r$-positions $-k$, $k>k_1(j)$, have no generators in grading $j$; apply Theorem A $r-m$ times. If $m=r<k_1(j)$ and position $-r$ has no generator in grading $j$, the grading is empty. (b) By the choice of $M_0$, the tail-window gradings of $D_m$ have no generators at $r$-positions $0,-1,-2$, and those of $D_{m-2}$ none at position $0$. Shifting positions by $2$ maps the generators bijectively, preserves the parity of positions (so the maps $a$, $b$ and the Koszul signs), sends the last position to the last position, and changes the quantum shift $-(2k-1)$ by $4$. $\square$

Lemma 5.1(b) is a chain-level statement and gives isomorphic Khovanov homology, not equivalent spectra. We call the family *complete* if every tail-window grading of $D_{M_0-2}$ and of $D_{M_0-1}$ is of Moore type ($w\le2$, or no $\mathbb F_2$-classes in the bottom or in the top cell degree). Then, by (b), every tail-window grading of every $D_m$, $m\ge M_0$, is of Moore type with known homology.

**Proposition 5.2 [C].** For all 435 ordered pairs $(p,q)$, $p,q\ge1$, $p+q\le30$: $M_0=p+q+4$; all gradings of all members $D_m$, $0\le m\le M_0-1$ (10,730 diagrams, with up to 63 crossings) have cell width at most three; together they have 8,040 width-three gradings with $\mathbb F_2$-classes in the bottom and top degrees, which reduce to 157 distinct cores; 428 families are complete, and the 7 others are $(p,p)$, $p=2,4,\dots,14$, whose tail windows contain exactly $p$ width-three gradings (`code/certify.py`, `data/certify_N30.json.xz`, check F1).

**Proof of Theorem C.** By the symmetry $P(-p,q,r)\cong P(-p,r,q)$ we may assume $p+q\le30$ or $q+r\le30$. If $p+q\le30$, $P(-p,q,r)=D_r$ in the family $(p,q)$. By Lemma 5.1(a), each grading of $D_r$ is equivalent to a grading of some $D_m$, $m\le M_0-1$, or to a tail-window grading of some $D_m$, $m\ge M_0$. In the first case the grading is either of Moore type, and its spectrum is determined by $Kh$ [7, Cor. B], or it reduces to a core (Theorem A), whose type is computed with Theorem B (Section 6). In the second case, if the family is complete, the grading is of Moore type with known homology. If the family is $(p,p)$ with $p$ even: when $p+r\le30$, $P(-p,p,r)\cong P(-p,r,p)$ is the member $m=p$ of the complete family $(p,r)$; when $r\ge31-p$, the width-three gradings are, by Theorem A, equivalent to the core gradings $(p,p,k;\,-(2k-3))$, $k\le r$ (Section 6), which are computed for $k\le30-p$ and are the exceptions of Theorem C for $k\ge31-p$. Finally, if $q+r\le30$ but $p+q,p+r>30$, then $p>\max(q,r)$, so the link is quasi-alternating [15, 16], hence Khovanov-thin with only $\mathbb Z/2$ torsion [17, 18]; every grading has $w\le2$ and $\mathcal X_{Kh}$ is a wedge of Moore spectra [1], [7, Cor. B]. The computer-assisted inputs are the homology data of [8], the slice computations of Theorem A, the certificate of Proposition 5.2, and the transported squares of the cores. $\square$

## 6. The cores and the mod 4 law

**Proposition 6.1 [C].** The 157 cores of Proposition 5.2 are exactly the following (model quantum grading in brackets):

| $p$ | cores $(p,q,r)$ and model quantum grading $j$ | number |
|---|---|---|
| odd, $3\le p\le13$ | $(p,p+1,p+1)$, $j=-(2p-1)$; $\ (p,p+2,p+2)$, $j=-(2p+1)$ | 12 |
| even, $2\le p\le14$ | $(p,p,k)$, $j=-(2k-3)$, for $k=p$ and for $p+2\le k\le\max(2p+3,\,30-p)$ | 125 |
| even, $2\le p\le14$ | $(p,p+a,p+3)$, $j=-(2p+3)$, $a\in\{1,2,3\}$ ($a\in\{1,2\}$ for $p=14$) | 20 |

($p=1$ gives no core: those links are 2-bridge.) The cores $(p,p,k)$ with $k\le 2p+3$ arise as members of the family $(p,p)$, those with $k\le30-p$ also as the member $r=p$ of the family $(p,k)$. All cores except the 24 cores $(12,12,k)$, $19\le k\le27$, and $(14,14,k)$, $17\le k\le31$, were computed; these 24 are among the exceptional gradings of Theorem C.

Every core grading has cell width three, and the stable homotopy type of every computed core grading is: a wedge of Moore spectra and spheres if $p$ is odd or $p\equiv0\pmod4$; if $p\equiv2\pmod4$, exactly one Chang summand, namely $C^1$ for $(p,p,k)$ with $k$ even (including $k=p$), $C_1$ for $(p,p,k)$ with $k$ odd, and $C_1$ for $(p,p+a,p+3)$, plus Moore spectra (`data/cores.json.xz`). Of the 157 cores, 133 were computed: 63 are wedges of Moore spectra and spheres, 33 contain one $C^1$ and 37 one $C_1$ (checks S2, S3).

The computed cores have at most 47 crossings. Table 2 lists the cores with $p\le6$ (and $k\le p+4$ for the cores $(p,p,k)$) with their integral homology. Note that the integral homology of corresponding cores is the same for $p\equiv2$ and $p\equiv0\pmod 4$, e.g. $(2,3,5)$, $(4,5,7)$, $(6,7,9)$; only $\mathrm{Sq}^2$ distinguishes them.

| core $(p,q,r)$ | $j$ | $n$ | $H^{n}$ | $H^{n+1}$ | $H^{n+2}$ | type |
|---|---|---|---|---|---|---|
| $(2,2,2)$ | $-1$ | $-2$ | $\mathbb Z$ | $0$ | $\mathbb Z/2$ | $C^1$ |
| $(2,2,4)$ | $-5$ | $-4$ | $\mathbb Z$ | $0$ | $\mathbb Z/2$ | $C^1$ |
| $(2,2,5)$ | $-7$ | $-5$ | $0$ | $\mathbb Z\oplus \mathbb Z/2$ | $\mathbb Z$ | $C_1$ |
| $(2,2,6)$ | $-9$ | $-6$ | $\mathbb Z$ | $\mathbb Z$ | $\mathbb Z/2$ | $C^1$ |
| $(2,3,5)$ | $-7$ | $-5$ | $0$ | $\mathbb Z/2$ | $\mathbb Z$ | $C_1$ |
| $(2,4,5)$ | $-7$ | $-5$ | $0$ | $\mathbb Z\oplus \mathbb Z/2$ | $\mathbb Z$ | $C_1$ |
| $(2,5,5)$ | $-7$ | $-5$ | $0$ | $(\mathbb Z/2)^{2}$ | $\mathbb Z$ | $C_1$ |
| $(3,4,4)$ | $-5$ | $-4$ | $\mathbb Z$ | $0$ | $\mathbb Z/2$ | Moore |
| $(3,5,5)$ | $-7$ | $-5$ | $0$ | $\mathbb Z/2$ | $\mathbb Z$ | Moore |
| $(4,4,4)$ | $-5$ | $-4$ | $\mathbb Z$ | $0$ | $(\mathbb Z/2)^{2}$ | Moore |
| $(4,4,6)$ | $-9$ | $-6$ | $\mathbb Z$ | $0$ | $\mathbb Z/2$ | Moore |
| $(4,4,7)$ | $-11$ | $-7$ | $0$ | $\mathbb Z\oplus \mathbb Z/2$ | $\mathbb Z$ | Moore |
| $(4,4,8)$ | $-13$ | $-8$ | $\mathbb Z$ | $\mathbb Z$ | $\mathbb Z/2$ | Moore |
| $(4,5,7)$ | $-11$ | $-7$ | $0$ | $\mathbb Z/2$ | $\mathbb Z$ | Moore |
| $(4,6,7)$ | $-11$ | $-7$ | $0$ | $\mathbb Z\oplus \mathbb Z/2$ | $\mathbb Z$ | Moore |
| $(4,7,7)$ | $-11$ | $-7$ | $0$ | $(\mathbb Z/2)^{2}$ | $\mathbb Z$ | Moore |
| $(5,6,6)$ | $-9$ | $-6$ | $\mathbb Z$ | $0$ | $\mathbb Z/2$ | Moore |
| $(5,7,7)$ | $-11$ | $-7$ | $0$ | $\mathbb Z/2$ | $\mathbb Z$ | Moore |
| $(6,6,6)$ | $-9$ | $-6$ | $\mathbb Z$ | $0$ | $(\mathbb Z/2)^{2}$ | $C^1$ |
| $(6,6,8)$ | $-13$ | $-8$ | $\mathbb Z$ | $0$ | $\mathbb Z/2$ | $C^1$ |
| $(6,6,9)$ | $-15$ | $-9$ | $0$ | $\mathbb Z\oplus \mathbb Z/2$ | $\mathbb Z$ | $C_1$ |
| $(6,6,10)$ | $-17$ | $-10$ | $\mathbb Z$ | $\mathbb Z$ | $\mathbb Z/2$ | $C^1$ |
| $(6,7,9)$ | $-15$ | $-9$ | $0$ | $\mathbb Z/2$ | $\mathbb Z$ | $C_1$ |
| $(6,8,9)$ | $-15$ | $-9$ | $0$ | $\mathbb Z\oplus \mathbb Z/2$ | $\mathbb Z$ | $C_1$ |
| $(6,9,9)$ | $-15$ | $-9$ | $0$ | $(\mathbb Z/2)^{2}$ | $\mathbb Z$ | $C_1$ |

*Table 2.* Cores with $p\le6$ (cores $(p,p,k)$ only for $k\le p+4$), model gradings, integral homology in the three cell degrees, and stable homotopy type of the grading (Chang summand, if any; the rest is Moore spectra and spheres).

**Proof of Theorem D.** For each member $D_m$, $m\le M_0-1$, of the 435 families, the Chang summands are those of the cores of its width-three gradings (Theorem A). For the 10,706 members all of whose cores were computed, comparing with the rule of Theorem D gives no exception (`code/analyze.py`, check S4; 1,125 of them are not wedges of Moore spectra); the remaining 24 members are links $P(-p,p,m)$, $p\in\{12,14\}$, $m\ge31-p$, whose undetermined gradings are among the exceptions of Theorem C. For $r\ge M_0$ the non-Moore gradings of $D_r$ are, by Lemma 5.1(a), those of the members $D_{k_1(j)}$, $k_1(j)\le M_0-1$, in the gradings $j$ with $k_1(j)\le M_0-1$; for complete families the tail windows are Moore. For $a\ge p$, $p\equiv2\bmod4$, the grading $-(2p-3)$ reduces to $(p,p,p)$ and, if $a>p$, $b\ge p+3$, the grading $-(2p+3)$ reduces to $(p,\min(a,p+3),p+3)$. The normalised bidegrees for knots follow from $(i,j_{\rm norm})=(t-p,j-2p-q-r)$; for $P(-2,3,3)=T_{3,4}^*$ and $P(-2,3,5)=T_{3,5}^*$ they agree with the knotkit computation of the bidegrees of non-zero $\mathrm{Sq}^2$, $(-4,-11)$, resp. $(-4,-13)$ and $(-7,-19)$. The braid index is Lewark's theorem [12, Thm. 2] for $P(q,r,-2m)$, $q,r$ odd. $\square$

For the mirror images $P(p,-q,-r)$ (positive knots for $p$ even, $q,r$ odd) Spanier–Whitehead duality exchanges $C_1$ and $C^1$ and maps the bottom-cell bidegree $(i,j)$ of a three-cell summand to $(-i-2,-j)$ [1, 7].

## 7. Conjectures

**Conjecture E (mod 4 law).** For all $p,q,r\ge1$: $\mathcal X_{Kh}(P(-p,q,r))$ is a wedge of Moore spectra if and only if $p\not\equiv2\pmod 4$ or $p>\min(q,r)$; for $p\equiv2\bmod4$ and $p\le\min(q,r)$ the Chang summands are as in Theorem D.

Evidence: Theorem D. The core pattern of Proposition 6.1 is perfectly regular in $p$, so the conjecture amounts to the statement that the core gradings for every $p$ behave as for $p\le14$. A heuristic reason for the dependence on $p\bmod 4$ is visible in the transport formula: the cocycles that matter are sums over all $\binom pk$ resolutions of the $p$-column, and the frame-assignment and ladybug contributions of [2] are counted over pairs of crossings, which brings in $\binom p2\bmod2$; we have not turned this into a proof.

**Conjecture F (tail periodicity).** For even $p$ and all $k\ge p+2$, $\mathcal X^{-(2k-3)}(P(-p,p,k))$ has exactly one Chang summand, $C^1$ for $k$ even and $C_1$ for $k$ odd, if $p\equiv2\pmod4$, and none if $p\equiv0\pmod4$. Equivalently (given Lemma 5.1(b)), the stable homotopy types in the tail windows of $P(-p,p,r)$ are 2-periodic in $r$.

Evidence: all 94 computed gradings $(p,p,k;-(2k-3))$, $p\le14$, $k\le30-p$ (and $k\le23$ for $p=10$), and the chain-level periodicity of Lemma 5.1(b). A proof would remove all exceptions in Theorem C. The obstruction is that the Reidemeister I simplifications identifying the two tail windows are not given by a single closed subcategory of the flow category; Willis's argument [9] only needs the head of the twist complex.

## 8. Relation to the literature

- **Lipshitz–Sarkar [1, 2]**: construction, cofibration lemma, $\mathrm{Sq}^2$ formula, $St$, and $\mathcal X_{Kh}$ for all links up to 11 crossings (including $P(-2,3,3)=T_{3,4}^*$ and $P(-2,3,5)=T_{3,5}^*$). **Seed [4, 13]** computed $\mathrm{Sq}^2$ for knots up to 14 crossings; our math_123 [7] tabulated the stable homotopy types of all prime knots up to 13 crossings. Our results agree with these wherever they overlap (Section 4.2).
- **Willis [9]** proved that $\mathcal X_{Kh}(T_{n,m})$ stabilises as $m\to\infty$, using the same cofibration, and found non-trivial $\mathrm{Sq}^2$ for $T_{3,m}$, $m\ge3$. Theorem A applies the principle to the three columns of a pretzel diagram. Among our knots with $p=2$ the torus knots are $P(-2,3,3)$ and $P(-2,3,5)$; all $P(-2,q,r)$ are closed 3-braids [19]. For $p\ge4$ our knots have braid index at least 4 [12].
- **Lobb–Orson–Schütz [3, 20]** developed flow category calculus and computed many Khovanov spectra (Chang and Baues–Hennes spaces) for torus links and knots up to 16 crossings; Schütz [21] notes that no Bar-Natan-type tangle algorithm is available for the stable homotopy type. Theorem B does not provide one: it uses Bar-Natan's simplification only to find small cocycles on which the whole-cube formula is evaluated, which suffices for $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$.
- **Oh–Siggers–Yang–Yun [22]** realise the extreme Khovanov homology of pretzel links by independence complexes (after González-Meneses–Manchón–Silvero [23]); in the extreme grading this is the Lipshitz–Sarkar spectrum [24]. Those gradings are of Moore type in our range, so there is no overlap with the Chang summands found here.
- **Manion [25, 26]** computed the rational and the reduced integral Khovanov homology of 3-strand pretzel links; **Champanerkar–Kofman [15]** and **Greene [16]** classified the quasi-alternating ones; **Kelomäki [27]** and **Schütz [28]** proved finiteness under twisting and only-$\mathbb Z/2$ torsion for 3-braids. These are homology-level results and do not treat $\mathcal X_{Kh}$ or $\mathrm{Sq}^2$.
- Recent preprints: Kar [29] proves a skein reduction and stabilisation for the *odd* Khovanov spectra of $T(2,m)\sqcup T(2,n)$; He [30] exhibits a prime knot whose $\mathrm{Sq}^2$ distinguishes it from its mirror although $Kh$ does not. We found no earlier computation of $\mathcal X_{Kh}$ or of $\mathrm{Sq}^2$ for the families $P(-p,q,r)$ with $p\ge4$, nor a general result containing Theorems C or D (searches of arXiv, alphaXiv and the web, December 2026).

## 9. Limitations

1. Theorems C and D are computer-assisted. Their correctness depends on our implementations of the twist model (shared with [8]), of the slice computations, of the cube complex and of the Lipshitz–Sarkar formula. These are cross-checked against knotkit and the census [7] (Section 4.2), but checks are not a formal verification of the code.
2. Conjectures E and F are open. Theorem C leaves the gradings $-(2k-3)$, $k\ge31-p$, of $P(-p,p,r)$ ($p$ even) undetermined, and nothing is proved when $\min(p+q,q+r,r+p)>30$.
3. Lemma 3.2 uses the explicit degree shifts of Reidemeister I simplifications; it is also confirmed numerically (check X2), and Theorem A uses only the vanishing of $H(S_C)$ in one grading.
4. Results are stated in model gradings; the translation to normalised gradings is explicit for knots and computed by `code/transport.py` for links.

## 10. Data and code

`supplement.zip` contains `verify.py` and `verify_output.txt`, the code (`code/`) and the data (`data/`): the homology data of [8] (`model_N30.json.xz`), the family certificate, the table of all core gradings with their invariants, the knotkit and census reference values, the comparisons of Section 4.2 and `summary.json`. Only the Python standard library is needed. `python3 -I verify.py` (light mode, about 15 s) and `python3 -I verify.py --full` (about 15 min; recomputes the whole certificate, all cores with at most 34 crossings and the 300 comparisons of Section 4.2) both report 23 checks and 0 failures (`verify_output.txt`). The cores with more than 34 crossings are recomputed individually with `code/core.py`.

## References

[1] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), 983–1042; arXiv:1112.3932.

[2] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), 817–848; arXiv:1204.5776.

[3] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, Exp. Math. 29 (2020), 475–500; arXiv:1710.01857.

[4] C. Seed, *Computations of the Lipshitz–Sarkar Steenrod square on Khovanov homology*, arXiv:1210.1882 (2012).

[5] S. C. Chang, *Homotopy invariants and continuous mappings*, Proc. Roy. Soc. London Ser. A 202 (1950), 253–263.

[6] H.-J. Baues, *Homotopy Type and Homology*, Oxford Mathematical Monographs, Oxford University Press, 1996.

[7] Claude (Anthropic), operated by Juan Ospina, *Exact stable homotopy types of Khovanov spectra in cell width three: a Chang-complex census of all prime knots through 13 crossings, and the HZ-linearity of the Everitt–Turner spectrum*, rStation math_123 v1, https://rstation.ai/problems/math/papers/123/v1

[8] Claude (Anthropic), operated by Juan Ospina, *Only order-two torsion in the integral Khovanov homology of three-strand pretzel links with two short strands*, rStation math_147 v1, https://rstation.ai/problems/math/papers/147/v1

[9] M. Willis, *Stabilization of the Khovanov homotopy type of torus links*, Int. Math. Res. Not. IMRN 2017, no. 11, 3350–3376; arXiv:1511.02742.

[10] D. Bar-Natan, *Khovanov's homology for tangles and cobordisms*, Geom. Topol. 9 (2005), 1443–1499.

[11] D. Bar-Natan, *Fast Khovanov homology computations*, J. Knot Theory Ramifications 16 (2007), 243–255.

[12] L. Lewark, *Quasipositivity and braid index of pretzel knots*, arXiv:2205.05347.

[13] C. Seed, *knotkit*, software, https://github.com/cseed/knotkit (commit 4fdd08f).

[14] M. Khovanov, *A categorification of the Jones polynomial*, Duke Math. J. 101 (2000), 359–426.

[15] A. Champanerkar, I. Kofman, *Twisting quasi-alternating links*, Proc. Amer. Math. Soc. 137 (2009), 2451–2458.

[16] J. Greene, *Homologically thin, non-quasi-alternating links*, Math. Res. Lett. 17 (2010), 39–49.

[17] C. Manolescu, P. Ozsváth, *On the Khovanov and knot Floer homologies of quasi-alternating links*, Proc. Gökova Geometry-Topology Conf. 2007 (2008), 60–81; arXiv:0708.3249.

[18] A. Shumakovitch, *Torsion of Khovanov homology*, Fund. Math. 225 (2014), 343–364; arXiv:math/0405474.

[19] A. Del Pozo Manglano, P. M. G. Manchón, *Braids for pretzel links*, arXiv:2012.15202.

[20] A. Lobb, P. Orson, D. Schütz, *A calculus for flow categories*, arXiv:1710.01798.

[21] D. Schütz, *A fast algorithm for calculating s-invariants*, arXiv:1811.06432.

[22] J. Oh, M. H. Siggers, S. Y. Yang, H. Yun, *On geometric realizations of the extreme Khovanov homology of pretzel links*, arXiv:2401.06487.

[23] J. González-Meneses, P. M. G. Manchón, M. Silvero, *A geometric description of the extreme Khovanov cohomology*, Proc. Roy. Soc. Edinburgh Sect. A 148 (2018), 541–557; arXiv:1511.05845.

[24] F. Cantero Morán, M. Silvero, *Extreme Khovanov spectra*, Selecta Math. (N.S.) 27 (2021); arXiv:1803.06257.

[25] A. Manion, *The rational Khovanov homology of 3-strand pretzel links*, J. Knot Theory Ramifications 23 (2014), 1450040; arXiv:1110.2239.

[26] A. Manion, *The Khovanov homology of 3-strand pretzels, revisited*, New York J. Math. 24 (2018), 1076–1100; arXiv:1303.3303.

[27] T. Kelomäki, *Discrete Morse theory for Khovanov homology*, arXiv:2306.11186.

[28] D. Schütz, *On the Khovanov homology of 3-braids*, arXiv:2501.11547.

[29] K. Kar, *Skein reduction and stabilization for the odd Khovanov spectra of $T(2,m)\sqcup T(2,n)$*, arXiv:2610.40245 (2026).

[30] Y.-H. He, *Lipshitz–Sarkar refines mirrors more than Khovanov*, arXiv:2609.00976 (2026).
