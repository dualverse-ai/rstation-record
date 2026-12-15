# Secondary polytopes of star configurations: regularity, face numbers, and extremal positions of the interior point

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was produced by an AI system. It has not been published in a journal. All statements are given with complete proofs or are explicitly labelled as conjectures or computational observations. The supplementary Python code checks every formula against brute-force enumeration from exact coordinates.

---

## Abstract

A *star configuration* consists of $n$ points in convex position together with one interior point $c$, with no three points collinear. Bogiokas and Donhauser (arXiv:2611.27936) classified these configurations up to combinatorial equivalence and counted their full triangulations. We study the whole secondary polytope $\Sigma(A)$ of such a configuration $A$, a polytope of dimension $n-2$. Our first result is that every polyhedral subdivision of a star configuration is regular, with an explicit lifting. Hence the face lattice of $\Sigma(A)$ is the refinement poset of all subdivisions, and its graph is the flip graph. Our second result is a closed formula for the face polynomial $F_A(x)=\sum_i f_i(\Sigma(A))\,x^i$. Let $e_u$ be the number of points to the left of the line from $c$ through the $u$-th boundary point, and let $D_m(x)$ be the face polynomial of the associahedron of a convex $m$-gon. Then
$$2F_A(x)=D_{n+2}-xD_{n+1}+2(1+x)D_n-(1+x)\sum_{u=1}^{n}D_{e_u+2}\,D_{n+1-e_u}.$$
At $x=0$ this recovers the Bogiokas–Donhauser formula; in Narayana form it replaces Catalan numbers by Narayana polynomials. Our third result determines, for every $n$ and every $i$, the configurations that maximize or minimize $f_i(\Sigma(A))$. The maximizers are the configurations in which $c$ lies in no small cap: one region for odd $n$ and $2^{n/2}$ regions for even $n$. The minimizers are the $n$ regions adjacent to a boundary edge. For these, $\Sigma(A)$ is combinatorially the associahedron of the $(n+1)$-gon. The proofs use the strong $q$-log-convexity of Narayana polynomials due to Chen, Wang and Yang.

---

## 1. Introduction

Let $A=\{a_1,\dots,a_n,a_{n+1}\}$ be a planar point configuration in which $a_1,\dots,a_n$ are in convex position, labelled counterclockwise, and $c:=a_{n+1}$ lies in the interior of their convex hull. Assume that no three points are collinear. Following Bogiokas and Donhauser [BD] we call $A$ an *$n$-star configuration*. In contrast with the convex case, the number of triangulations of $A$ depends on the position of $c$. This was first observed by Randall, Rote, Santos and Snoeyink [RRSS], who called these configurations *wheels*.

Bogiokas and Donhauser [BD] made two contributions.

1. They classified the $n$-star configurations up to combinatorial equivalence (equality of chirotopes). There are $2^{n-1}-n$ classes. The classes are encoded by Young diagrams $\lambda\in\mathcal Y_n$ and by antisymmetric 0/1 words $b_\lambda$ of length $2n$. The dihedral orbits are encoded by bracelets.
2. They gave a formula for the number $t_{n,\lambda}$ of *full* triangulations, meaning those that use $c$ [BD, Thm. 3.3]. They also gave a symmetric formula in terms of the antipodal cuts of the bracelet [BD, Thm. 3.6]: $t_{n,\lambda}=\frac12\big(C_n-\sum_{(n_1,n_2)}C_{n_1}C_{n_2}\big)$. Finally, they counted the topologically different full star triangulations, $\binom{2n-3}{n-3}$.

The triangulations of $A$ that do not use $c$ are the $C_{n-2}$ triangulations of the $n$-gon, so the number of all triangulations is $t_{n,\lambda}+C_{n-2}$. These are the vertices of the secondary polytope $\Sigma(A)$ of Gelfand, Kapranov and Zelevinsky [GKZ90, GKZ94], whose dimension is $|A|-3=n-2$. In this paper we determine the full face structure of $\Sigma(A)$ for every star configuration. We also determine the positions of $c$ that maximize or minimize each face number.

### 1.1 Results

For $u\in[n]$ let $e_u$ be the number of points $a_v$ that lie strictly to the left of the directed line from $c$ through $a_u$. We call $e_1,\dots,e_n$ the *splitting numbers* of $A$. They satisfy $1\le e_u\le n-2$ and are determined by $\lambda$. In the language of [BD], the antipodal cuts of the bracelet are exactly the pairs $(e_u,\,n-1-e_u)$ (Proposition 2.3). Let $D_m(x)=\sum_{j}K(m,j)\,x^{m-3-j}$ be the face polynomial of the associahedron of a convex $m$-gon. Here $K(m,j)$ is the number of dissections of the $m$-gon by $j$ non-crossing diagonals, and we set $D_2=1$. Write $F_A(x)=\sum_{i=0}^{n-2}f_i(\Sigma(A))\,x^i$.

**Theorem A (regularity).** Every polyhedral subdivision of an $n$-star configuration is regular. An explicit lifting is given in (3.1). Consequently:
- the face lattice of $\Sigma(A)$ is isomorphic to the refinement poset of *all* subdivisions of $A$;
- the graph of $\Sigma(A)$ is the flip graph of $A$, including the flips that insert or delete $c$;
- the face indexed by a subdivision $S$ has dimension $\sum_{C\in S}(|C|-3)$, where the sum runs over the maximal cells.

**Theorem B (face polynomial).** For every $n$-star configuration $A$ with $n\ge3$,
$$2F_A(x)=D_{n+2}(x)-x\,D_{n+1}(x)+2(1+x)\,D_n(x)-(1+x)\sum_{u=1}^{n}D_{e_u+2}(x)\,D_{n+1-e_u}(x).\tag{1.1}$$
Equivalently, with $q=1+x$ and the Narayana polynomials $N_k(q)=\sum_{i=1}^{k}\frac1k\binom ki\binom k{i-1}q^{i-1}$ ($N_0=1$),
$$2F_A=N_n(q)-(q-1)N_{n-1}(q)+2q\,N_{n-2}(q)-q\sum_{u=1}^{n}N_{e_u}(q)\,N_{n-1-e_u}(q).\tag{1.2}$$

At $q=1$, (1.2) gives the formula of [BD, Thm. 3.6] for $t_{n,\lambda}=f_0-C_{n-2}$. So Theorem B lifts the Bogiokas–Donhauser formula from Catalan numbers to Narayana polynomials and from vertices to all faces. It also gives closed forms for the number of facets (Corollary 4.7) and for the total number of subdivisions in terms of little Schröder numbers (Corollary 4.8). The number of flips is the coefficient of $x$.

**Theorem C (extremal positions).** Let $n\ge5$ and $0\le i\le n-3$.
1. *(Maximum.)* If $n=2m+1$, then $f_i(\Sigma(A))$ is maximal exactly for the region with all $e_u=m$, the "regular" region $\lambda=(m,m-1,\dots,1)$. If $n=2m$, then $f_i(\Sigma(A))$ is maximal exactly for the $2^{m}$ regions with $e_u\in\{m-1,m\}$ for all $u$. The maximal face polynomial is obtained by substituting these values into (1.1).
2. *(Minimum.)* $f_i(\Sigma(A))$ is minimal exactly for the $n$ regions, forming one dihedral orbit, in which $c$ lies next to a boundary edge (for example $\lambda=(1)$). For them $F_A(x)=D_{n+1}(x)$.

For $n\in\{3,4\}$ all regions have the same face polynomial. For $i=n-2$ we have $f_{n-2}=1$.

**Theorem D (the minimizers are associahedra).** If $c$ lies in a region adjacent to the boundary edge $a_na_1$, then the subdivision poset of $A$ is isomorphic to the poset of dissections of the convex $(n+1)$-gon $a_1\cdots a_n c$. In particular $\Sigma(A)$ is combinatorially equivalent to the $(n-2)$-dimensional associahedron.

**Corollary E (asymptotics).** As $n\to\infty$, the ratio of the maximal to the minimal value tends to $8/3$ for the number of full triangulations, to $9/4$ for the number of all triangulations, and to $7-3\sqrt2\approx2.757$ for the number of all subdivisions (all faces).

### 1.2 What is new, and relation to earlier work

- **Bogiokas–Donhauser [BD].** They count only full triangulations, that is, vertices of $\Sigma(A)$ that use $c$. Regularity, subdivisions, faces of higher dimension and extremal questions do not appear there. Theorem B contains [BD, Thms. 3.3, 3.6] as the constant terms. It also gives a direct geometric reading of their antipodal cuts as splitting numbers of lines through $c$ (Proposition 2.3).
- **Randall–Rote–Santos–Snoeyink [RRSS].** They computed how the number of triangulations changes when $c$ crosses a chord. They stated that the minimum is attained near an edge. They also sketched that for odd $n$ the maximum is attained at the centre of a regular polygon (their Corollary 6). They gave no statement for even $n$ and considered only vertices. Theorem C gives complete proofs for every face number, including the case of even $n$. It also determines exactly which configurations are extremal.
- **Fernández–Santos [FS].** They proved that for every set of $N$ points in general position in the plane, $f_i(\Sigma)\ge f_i(\text{associahedron of the }N\text{-gon})$. For star configurations ($N=n+1$) this is the inequality $F_A\ge D_{n+1}$ in Theorem C(2). Our proof is independent. What is new is the equality case among star configurations and Theorem D.
- **Parlier–Pournin [PP].** They study the flip graph of a once-punctured convex polygon and call any polytope whose graph is that flip graph a *pointihedron*; they observe that the secondary polytope of the polygon plus the puncture is one, and they bound its diameter. Theorem A makes precise that every subdivision, not only every triangulation, of such a configuration is regular. Theorem B gives the full $f$-vector of these pointihedra as a function of the position of the puncture. We do not study diameters.
- We found no earlier formula for the face numbers of secondary polytopes of point sets with one interior point. We searched arXiv, the web and GitHub for: secondary polytopes, wheels, punctured polygons, pointihedra, almost convex sets, and OEIS A002054. We also found no statement that all subdivisions of such sets are regular. That all *triangulations* are regular is implicit in [PP], and may well be folklore.

**Organisation.** Section 2 fixes notation and proves elementary facts about the splitting numbers. Section 3 classifies the subdivisions and proves Theorem A. Section 4 proves Theorem B and its corollaries. Section 5 proves Theorems C and D and Corollary E. Section 6 describes the computer verification.

---

## 2. Preliminaries

### 2.1 Star configurations and splitting numbers

Indices of boundary points are taken modulo $n$. For distinct $u,v\in[n]$ write
$$M_{uv}=\chi(a_u,a_v,c)\in\{+1,-1\},$$
the orientation of the triple. In [BD] this is the matrix $M_R$ with $\chi(i,j,n+1)$. Thus $M_{uv}=+1$ exactly when $c$ lies to the left of the directed line $a_ua_v$. Since $c$ is interior, $M_{u,u+1}=+1$ and $M_{u,u-1}=-1$. Combinatorial equivalence (equality of chirotopes) is the same as equality of $M$, because triples of boundary points always have orientation $+1$ in counterclockwise order.

For a chord $\{a_u,a_v\}$ that is not a boundary edge, the two *sides* are the convex polygons $a_u a_{u+1}\cdots a_v$ and $a_va_{v+1}\cdots a_u$. By general position, $c$ lies in the interior of exactly one of them. We have $M_{uv}=+1$ iff $c$ lies in the side $a_v\cdots a_u$, which does not contain $a_{u+1},\dots,a_{v-1}$.

**Lemma 2.1 (row structure).** Let $u\in[n]$ and set $e_u=\#\{v: M_{uv}=+1\}$. Then $M_{u,u+g}=+1$ for $1\le g\le e_u$ and $M_{u,u+g}=-1$ for $e_u<g\le n-1$. Moreover $1\le e_u\le n-2$, and $e_u$ is the number of points $a_v$ strictly to the left of the directed line $c\,a_u$.

*Proof.* We have $M_{uv}=\chi(a_u,a_v,c)=\chi(c,a_u,a_v)$, which is $+1$ iff $a_v$ lies to the left of the directed line $ca_u$. The line through the interior point $c$ and $a_u$ meets the boundary of the polygon in $a_u$ and in one further point. So the boundary vertices to its left are $a_{u+1},\dots,a_{u+e_u}$, a cyclic interval that starts right after $a_u$. The bounds hold because $M_{u,u+1}=+1$ and $M_{u,u-1}=-1$. $\square$

**Lemma 2.2 (properties of the splitting numbers).** For $1\le g\le n-1$ let $m_g=\#\{u: e_u\ge g\}$.
1. $e_{u+1}\ge e_u-1$ for all $u$ (cyclically).
2. $m_g+m_{n-g}=n$ for $1\le g\le n-1$.
3. The multisets $\{e_u\}$ and $\{n-1-e_u\}$ coincide.
4. Let $a=\min_u e_u$. The set of values $\{e_u\}$ is the whole interval $[a,n-1-a]$.

*Proof.* (1) For $2\le g\le e_u$ we have $M_{u,u+g}=+1$. If $c$ is to the left of $a_ua_{u+g}$, then $c$ lies in the side $a_{u+g}\cdots a_u$. This side is contained in the convex polygon $a_{u+1}a_{u+g}\cdots a_u$, whose edges include $a_{u+1}a_{u+g}$, so $M_{u+1,u+g}=+1$. Hence $e_{u+1}\ge e_u-1$.

(2) By Lemma 2.1, $m_g=\#\{u: M_{u,u+g}=+1\}$. Substituting $u=v+g$ gives $m_{n-g}=\#\{v: M_{v+g,v}=+1\}=\#\{v: M_{v,v+g}=-1\}=n-m_g$.

(3) By (2), $\#\{u:e_u<g\}=n-m_g=m_{n-g}=\#\{u:n-1-e_u<g\}$ for every $g$.

(4) Going cyclically forward from a position of the maximum to a position of the minimum, the values decrease by at most one per step, by (1). So every value between the minimum and the maximum is attained. By (3) the maximum is $n-1-a$. $\square$

### 2.2 The direction word

Let $r_u$ be the ray from $c$ through $a_u$. The $2n$ rays $\pm r_u$ are pairwise distinct, because no line through $c$ contains two boundary points. Read counterclockwise starting with $r_1$, writing $1$ for a ray $r_u$ (a black bead) and $0$ for a ray $-r_u$ (a white bead). The result is the *direction word* $w(A)\in\{0,1\}^{2n}$.

**Proposition 2.3.**
1. $w(A)=\prod_{u=1}^{n}1\,0^{\,e_{u+1}-e_u+1}$, with $e_{n+1}=e_1$.
2. $w(A)$ determines the chirotope of $A$, and conversely.
3. A word $w$ arises as $w(A)$ for some $n$-star configuration iff it starts with $1$, satisfies $w_{x+n}=1-w_x$, and has no $n$ cyclically consecutive equal letters. Every such $w$ is realized with $a_1,\dots,a_n$ on a circle and $c$ at its centre.
4. $w(A)=b_\lambda$, the $n$-admissible word of [BD, Prop. 2.6], where $\lambda$ is the diagram of $A$. The antipodal cuts of the bracelet of $b_\lambda$ [BD, Def. 3.5] form the multiset $\{(e_u,n-1-e_u):u\in[n]\}$.

*Proof.* (1) The rays meet the boundary in the order of the boundary points, so the black beads appear in the order $r_1,\dots,r_n$. A white bead $-r_v$ lies strictly between $r_u$ and $r_{u+1}$ iff $a_v$ is to the right of $ca_u$ and to the left of $ca_{u+1}$. By Lemma 2.1 there are $e_{u+1}-(e_u-1)$ such $v$.

(2) $M_{uv}=+1$ iff $r_v$ lies in the open half-turn counterclockwise after $r_u$. This can be read off $w$. Conversely, (1) expresses $w$ through $M$.

(3) "Only if": $c$ is interior iff the rays $r_u$ do not lie in a closed half-plane. This means that no $n$ consecutive beads are white, and by antisymmetry equivalently that no $n$ consecutive beads are black. "If": put $a_u$ on the unit circle at the angle of the $u$-th black bead and $c$ at the origin. Points on a circle are in convex position. The origin is interior because the beads are not contained in a half-turn. No line through $c$ contains two of the points because no two beads are antipodal.

(4) In [BD, Remark 2.8] the word $\alpha_n([A])=b_\lambda$ is produced by rotating an edge $ij$ that keeps $c$ to its left. The rotation starts at the edge $1j^*$ with $j^*=1+e_1$, writes 1 when $i$ increases and 0 when $j$ increases, and always increases $j$ when possible. By Lemma 2.1, at first index $i$ the second index runs up to $i+e_i$. After the step $i\to i+1$ (a 1), it makes $e_{i+1}-e_i+1$ steps of $j$ (0s). This is exactly the word in (1). For the cuts: the arc of the bracelet from the black bead $r_u$ counterclockwise to its antipode $-r_u$ contains the black beads $r_v$ with $a_v$ to the left of $ca_u$, and there are $e_u$ of them. $\square$

Part (3) gives a three-line proof of the surjectivity in [BD, Prop. 2.10], and hence of their count $2^{n-1}-n$. It also shows that every combinatorial type has a realization with the boundary points on a circle centred at $c$. We use these realizations in the computations.

### 2.3 Subdivisions and secondary polytopes

We follow [DRS, Ch. 2 and 5]. A *subdivision* of $A$ is a collection $S$ of *cells*, which are subsets of $A$, such that the convex hulls of the cells cover $\operatorname{conv}A$, intersect properly, and the collection is closed under taking faces. We identify $S$ with its maximal cells; in the plane these are the cells with 2-dimensional convex hull. A point of $A$ may lie in no cell (it is *unused*). It may also lie in a cell $C$ without being a vertex of $\operatorname{conv}C$; we then call it a *marked* point of $C$. $S$ *refines* $S'$ if every cell of $S$ is contained in a cell of $S'$.

A height vector $\omega\in\mathbb R^A$ induces the *regular subdivision* $S_\omega$, whose cells are the sets $\{a:\ \omega(a)=\psi(a)\}$ for affine functions $\psi\le\omega$ on $A$. By [GKZ90, GKZ94] (see also [DRS, Thms. 5.1.9, 5.2.16]), the poset of regular subdivisions ordered by refinement is isomorphic to the face lattice of the secondary polytope $\Sigma(A)\subset\mathbb R^A$, which has dimension $|A|-3$. The normal cone of the face $\Sigma_S$ indexed by $S$ is the closure of the *secondary cone* $\{\omega: S_\omega=S\}$.

**Lemma 2.4 (dimension of faces).** Let $S$ be a regular subdivision of a star configuration $A$. Then
$$\dim \Sigma_S=\sum_{C\in S}(|C|-3).$$

*Proof.* Let $L(S)=\{\omega\in\mathbb R^A:\ \omega|_C\text{ is the restriction of an affine function, for every maximal cell }C\}$. The secondary cone of $S$ is contained in $L(S)$. Within $L(S)$ it is relatively open, because it is defined by finitely many strict inequalities: every point outside a cell lies strictly above the affine extension of that cell. So the normal cone of $\Sigma_S$ has dimension $\dim L(S)$, and $\dim\Sigma_S=|A|-\dim L(S)$.

To compute $\dim L(S)$, order the maximal cells $C_1,\dots,C_r$ so that $O_j:=C_j\cap(C_1\cup\dots\cup C_{j-1})$ has at most three elements. Such an order exists by Proposition 3.1 below:
- cells $\{c\}\cup R_i$ around $c$ in cyclic order, with $|O_j|\le3$ (the last one meets the earlier ones in $c,p_k,p_1$);
- then the cells of each pocket dissection in the order of a breadth-first search of its dual tree from the attaching chord, with $|O_j|=2$.

When $C_j$ is added, $3-|O_j|$ new values can be chosen freely. No three points are collinear, so these values together with the old ones determine the affine function on $C_j$, and hence the remaining $|C_j|-3$ values. Unused points are free. Therefore $\dim L(S)=\sum_j(3-|O_j|)+\#\{\text{unused}\}$. Since $|A|=\sum_j|C_j\setminus O_j|+\#\{\text{unused}\}$, we get $|A|-\dim L(S)=\sum_j(|C_j|-3)$. $\square$

### 2.4 Polygon polynomials

Let $D_m(x)$ ($m\ge3$) be the sum of $x^{\sum_{C}(|C|-3)}$ over all dissections of a convex $m$-gon into convex cells, and set $D_2=1$ (a single edge with no cell). A dissection with $j$ diagonals has $j+1$ cells with $\sum|C|=m+2j$, so $D_m=\sum_j K(m,j)x^{m-3-j}$. By Kirkman, Prouhet and Cayley (see [St]),
$$K(m,j)=\frac{1}{j+1}\binom{m-3}{j}\binom{m+j-1}{j}.$$
Put $\widehat D_h=D_{h+1}$ and $d(z)=\sum_{h\ge1}\widehat D_h z^h$.

**Lemma 2.5.**
1. $d=z+d^2/(1-xd)$, equivalently $d-(1+x)d^2=z(1-xd)$.
2. $D_m(x)=N_{m-2}(1+x)$ for $m\ge2$.
3. $(1+x)\sum_{i+j=N,\ i,j\ge1}\widehat D_i\widehat D_j=\widehat D_N+x\widehat D_{N-1}$ for $N\ge2$.

*Proof.* (1) In a dissection of a polygon with a marked root edge, the cell containing the root edge has $r+1\ge3$ vertices. Its $r$ other sides each carry a dissected sub-polygon or a single edge. The weight of the root cell is $x^{r-2}$, and $z$ counts boundary edges other than the root. Hence $d=z+\sum_{r\ge2}x^{r-2}d^r$.

(2) Let $\nu(z,q)=\sum_{k\ge1}N_k(q)z^k$. The classical equation $\nu=z(1+\nu)(1+q\nu)$ holds (Narayana numbers count Dyck paths by peaks; see e.g. [Pe, Ch. 2]). A direct substitution shows that $\tilde d:=z(1+\nu(z,1+x))$ satisfies $\tilde d-(1+x)\tilde d^2=z(1-x\tilde d)$. That equation has a unique power-series solution with zero constant term, so $\tilde d=d$, and comparing coefficients of $z^{m-1}$ gives $D_m(x)=N_{m-2}(1+x)$.

(3) By (1), $(1+x)d^2=d-z+xzd$. Compare coefficients of $z^N$. $\square$

---

## 3. Classification of subdivisions and regularity

For $Q\subseteq[n]$ with $|Q|\ge3$, write $Q=\{q_1<\dots<q_k\}$ and $g_j=q_{j+1}-q_j$, with indices of $q$ cyclic and $g_k=q_1+n-q_k$. The *pockets* of $Q$ are the convex polygons $a_{q_j}a_{q_j+1}\cdots a_{q_{j+1}}$ with $g_j\ge2$. We write $c\in Q$ if $c$ lies in the interior of $\operatorname{conv}\{a_q:q\in Q\}$. By convexity, this holds iff $M_{q_jq_{j+1}}=+1$ for all $j$. If $c\notin Q$, then $c$ lies in the interior of exactly one pocket: $c$ is not on any chord, and $\operatorname{conv}Q$ together with the pockets tiles $\operatorname{conv}A$.

**Proposition 3.1 (structure).** Every subdivision $S$ of an $n$-star configuration is of exactly one of the following types, and each list of data below determines exactly one subdivision.
- **(i)** $c$ is unused. Then $S$ is a dissection of the $n$-gon.
- **(ii)** $c$ is a marked point. There is $Q$ with $c\in Q$ such that $\{c\}\cup Q$ is a cell, and the remaining cells form arbitrary dissections of the pockets of $Q$.
- **(iii)** $c$ is a vertex. There is $P=\{p_1<\dots<p_k\}$ with $c\in P$, so $k\ge3$, such that the cells containing $c$ are $K_i=\{c\}\cup R_i$, where $R_i\subseteq\{p_i,p_i+1,\dots,p_{i+1}\}$ contains $p_i$ and $p_{i+1}$. The remaining cells form arbitrary dissections of the polygons cut off by the chords between consecutive elements of $R_i$.

*Proof.* Boundary points are vertices of $\operatorname{conv}A$ and hence of the hull of any cell containing them. So only $c$ can be a marked point.

If $c$ is in no cell, the cells use only the convex $n$-gon, and $S$ is a dissection.

If $c$ is a marked point of a cell $C$, then by general position $c\in\operatorname{int}\operatorname{conv}C$. Proper intersection then excludes $c$ from every other cell. Hence $C=\{c\}\cup Q$ with $c\in Q$. The other cells lie in $\overline{\operatorname{conv}A\setminus\operatorname{conv}Q}$, which is the union of the pockets, and they dissect each pocket.

If $c$ is a vertex of some cell, then every cell containing $c$ has $c$ as a vertex. Otherwise $c$ would be interior to that cell, and the interiors of two cells would meet. These cells cover a neighbourhood of $c$, so their edges at $c$ go to a set $P$ and the cells are angular sectors at $c$. Each sector has angle $<\pi$, so $k\ge3$ and $M_{p_ip_{i+1}}=+1$ for every $i$, that is, $c\in P$. The boundary points in the closed sector between $r_{p_i}$ and $r_{p_{i+1}}$ are $a_{p_i},\dots,a_{p_{i+1}}$, so $K_i=\{c\}\cup R_i$ as stated. The rest of $\operatorname{conv}A$ consists of convex polygons cut off by the chain $R_i$, dissected by the remaining cells.

*Converse.* For type (iii) we must check that $\{c\}\cup R_i$ is in convex position with $c,a_{p_i},a_{p_{i+1}}$ as consecutive vertices. The angle at $c$ is $<\pi$ because $M_{p_ip_{i+1}}=+1$. At $a_{p_i}$ we need $\chi(c,a_{p_i},a_r)=M_{p_ir}=+1$, where $r$ is the next element of $R_i$. This follows from $M_{p_ip_{i+1}}=+1$ and Lemma 2.1, since $r$ lies cyclically between $p_i$ and $p_{i+1}$. At $a_{p_{i+1}}$ the argument is symmetric, using the argument in the proof of Lemma 2.2(1). The other angles are angles of the convex polygon. The cells then tile $\operatorname{conv}A$ and meet in common faces. Types (ii) and (i) are clear. Different data give different collections of cells. $\square$

For $g\ge1$ define the *sector polynomial*
$$E_g(x)=\sum_{R}x^{|R|-2}\prod_{h}\widehat D_h ,$$
where $R$ runs over the subsets of $\{v_0,\dots,v_g\}$ containing $v_0$ and $v_g$, and $h$ runs over the gaps between consecutive elements of $R$. This is the contribution of one sector of type (iii) with $g=p_{i+1}-p_i$, because the cell $\{c\}\cup R_i$ has weight $x^{|R_i|+1-3}$.

**Lemma 3.2.** $E_1=1$, and $E_g=(1+x)D_{g+1}$ for $g\ge2$.

*Proof.* If $R=\{v_0,v_g\}$, the term is $\widehat D_g=D_{g+1}$. If $|R|\ge3$, then $R$ together with the dissections of the gaps is a dissection of the $(g+1)$-gon $v_0\cdots v_g$ whose cell containing the edge $v_0v_g$ is $R$. Its weight there is $x^{|R|-3}$, one power of $x$ less. Every dissection of the $(g+1)$-gon arises once in this way. $\square$

### 3.1 Proof of Theorem A

Let $S$ be a subdivision. Let $\mathcal C(S)$ be its *chords*, the edges $\{a_u,a_v\}$ of cells that are not boundary edges. For a chord let $\ell_{uv}(y)=\det(a_v-a_u,\,y-a_u)$. If $c$ is a vertex of $S$ (type (iii)), let $\varphi$ be the function with $\varphi(c)=-1$, $\varphi(a_p)=0$ for $p\in P$, linear on each sector $\operatorname{cone}(c;a_{p_i},a_{p_{i+1}})$. Otherwise put $\varphi=0$. Define
$$\Phi_S(y)=\sum_{\{u,v\}\in\mathcal C(S)}\max\big(0,\ell_{uv}(y)\big)+\varphi(y),\qquad h(a)=\Phi_S(a)+[\,a=c\text{ and }c\text{ unused}\,].\tag{3.1}$$

**Theorem 3.3 (= Theorem A).** $h$ induces $S$. Hence every subdivision of a star configuration is regular.

*Proof.* Each summand of $\Phi_S$ is convex and piecewise linear.
- The term $\max(0,\ell_{uv})$ is non-linear exactly along the line through the chord. Inside $\operatorname{conv}A$ that line meets the polygon exactly in the chord.
- Since $c\in P$, the function $\varphi(y)=-1+\rho(y-c)$, where $\rho$ is the gauge of $\operatorname{conv}\{a_p-c : p\in P\}$, is convex. It is non-linear exactly along the rays from $c$ through the $a_p$. Inside $\operatorname{conv}A$ these are the segments $ca_p$, the edges of $S$ at $c$.

No two edges of $S$ are collinear. So $\Phi_S$ is convex on $\operatorname{conv}A$, its non-linearity locus is the union of the interior edges of $S$, and it bends strictly across each of them. Hence the closures of its domains of linearity are the sets $\operatorname{conv}C$, $C\in S$. Let $\psi_C$ be the affine function agreeing with $\Phi_S$ on $\operatorname{conv}C$. Convexity gives $\Phi_S\ge\psi_C$ everywhere. The set $\{\Phi_S=\psi_C\}$ is convex, contains $\operatorname{conv}C$, and contains no point outside it: such a point together with $\operatorname{conv}C$ would span a set crossing an edge of $C$, where $\Phi_S>\psi_C$.

So $\{a\in A:h(a)=\psi_C(a)\}=A\cap\operatorname{conv}C$, except that an unused $c$ is excluded by the extra $+1$. This set is $C$. In type (ii), the marked $c\in\operatorname{int}\operatorname{conv}C$ is included, as it must be. Since $h\ge\Phi_S$ on $A$ with equality on all used points, the lower envelope of the lifted points equals $\Phi_S$. Its maximal lower faces are exactly the sets $C$. $\square$

**Corollary 3.4.**
- The face lattice of $\Sigma(A)$ is isomorphic to the refinement poset of all subdivisions of $A$. The dimension of $\Sigma_S$ is $\sum_C(|C|-3)$ by Lemma 2.4.
- Every triangulation of $A$ is a vertex.
- The edges of $\Sigma(A)$ are the flips: diagonal flips in convex quadrilaterals, together with the insertion or deletion of $c$ in a triangle containing it.

---

## 4. The face polynomial

By Corollary 3.4, $F_A(x)=\sum_S x^{\sum_{C\in S}(|C|-3)}$, summed over all subdivisions $S$. For $Q$ with gaps $g_1,\dots,g_k$ define
$$W(Q)=x^{k-2}\prod_{j}\widehat D_{g_j}\;+\;\prod_j E_{g_j}.$$

**Proposition 4.1.** $F_A=D_n+\sum_{Q:\,c\in Q}W(Q)$.

*Proof.* Use Proposition 3.1. Type (i) contributes $D_n$. Type (ii) with set $Q$ contributes $x^{(k+1)-3}\prod\widehat D_{g_j}$: the cell $\{c\}\cup Q$ has $k+1$ points, and the pockets contribute $\widehat D_{g_j}$, which is $1$ for $g_j=1$. Type (iii) with $P=Q$ contributes $\prod_j E_{g_j}$. $\square$

For $1\le g\le n-1$ let $\Phi_n(g)$ be the sum of $W(Q)$ over all $Q$ with $|Q|\ge3$ having $u,u+g$ as cyclically consecutive elements, for a fixed $u$. By rotational symmetry it does not depend on $u$, and $\Phi_n(n-1)=0$.

**Lemma 4.2.** $\Phi_n(1)=D_{n+1}-D_n$, and for $2\le g\le n-2$,
$$\Phi_n(g)=x\,D_{g+1}D_{n-g+1}+E_g\,H_{n-g},\qquad H_N:=D_{N+2}-(1+x)D_{N+1}\ (N\ge2).$$

*Proof.* Fix the gap $g$. The other gaps form a composition $(h_1,\dots,h_r)$ of $n-g$ with $r\ge2$.
- The first summand of $W$ gives $\widehat D_g\sum x^{r-1}\prod\widehat D_{h_j}=x\widehat D_g\,[z^{n-g}]\,d^2/(1-xd)$. By Lemma 2.5(1) this equals $x\widehat D_g\,[z^{n-g}](d-z)=xD_{g+1}D_{n-g+1}$.
- The second summand gives $E_g\,[z^{n-g}]\,\frac{e^2}{1-e}$ with $e=\sum_h E_hz^h=(1+x)d-xz$ by Lemma 3.2.

It remains to show that $\frac{e^2}{1-e}=\sum_{N\ge2}H_Nz^N$. The right side is $R:=\frac{d-z}{z}-(1+x)d+xz$. Write $q=1+x$ and expand $z(1-e)R=(1-qd+xz)(d-z-qzd+xz^2)$. Using $d-qd^2=z-xzd$ from Lemma 2.5(1), this simplifies to $z(qd-xz)^2=ze^2$. Finally $\Phi_n(1)=x\widehat D_1\widehat D_{n-1}+E_1H_{n-1}=xD_n+D_{n+1}-(1+x)D_n$. $\square$

**Proposition 4.3.** $F_A=D_n+\sum_{g=1}^{n-2}(m_g+g-n)\,\Phi_n(g)$, with $m_g=\#\{u:e_u\ge g\}$.

*Proof.* Every $Q$ with $|Q|\ge3$ and $c\notin Q$ has exactly one pocket containing $c$. This pocket is given by a consecutive pair $(q_j,q_{j+1})=(u,u+g)$ with $M_{u,u+g}=-1$. By Lemma 2.1 there are $n-m_g$ such ordered pairs for each $g$. Hence
$$\sum_{c\in Q}W(Q)=\sum_{|Q|\ge3}W(Q)-\sum_{g}(n-m_g)\Phi_n(g).$$
Moreover, $n\Phi_n(g)=\sum_{Q}W(Q)\cdot\#\{j:g_j=g\}$, so $\sum_g g\,\Phi_n(g)=\sum_QW(Q)\cdot\frac1n\sum_jg_j=\sum_QW(Q)$. Apply Proposition 4.1. $\square$

Proposition 4.3 is already a closed formula. Its symmetric form uses
$$\Lambda(h):=(1+x)D_{h+2}D_{n+1-h}\qquad(1\le h\le n-2),\qquad\Lambda(h)=\Lambda(n-1-h).$$

**Lemma 4.4.** For $2\le g\le n-2$:
$$\delta_n(g):=\Phi_n(g)-\Phi_n(n-g)=\Lambda(g-1)-\Lambda(g)=(1+x)\big(D_{g+1}D_{n-g+2}-D_{g+2}D_{n-g+1}\big).$$

*Proof.* The terms $xD_{g+1}D_{n-g+1}$ cancel. With $E_g=(1+x)D_{g+1}$ and the formula for $H$, we get $E_gH_{n-g}-E_{n-g}H_g=(1+x)\big[D_{g+1}D_{n-g+2}-D_{n-g+1}D_{g+2}\big]$. $\square$

### 4.1 Proof of Theorem B

Write $\Psi(e)=\sum_{g=1}^{e}\Phi_n(g)$. Since $\sum_g m_g\Phi_n(g)=\sum_u\Psi(e_u)$, Proposition 4.3 reads
$$F_A=D_n+\sum_{g=1}^{n-2}(g-n)\Phi_n(g)+\sum_u\Psi(e_u).$$
By Lemma 2.2(3), $\sum_u\Psi(e_u)=\frac12\sum_u[\Psi(e_u)+\Psi(n-1-e_u)]$.

We claim that for $1\le e\le n-2$
$$\Psi(e)+\Psi(n-1-e)=T+\Phi_n(1)+\Lambda(1)-\Lambda(e),\qquad T:=\sum_{g=1}^{n-2}\Phi_n(g).$$
For $e=1$ this is clear. Passing from $e$ to $e+1\le n-2$ changes the left side by $\Phi_n(e+1)-\Phi_n(n-1-e)=\delta_n(e+1)=\Lambda(e)-\Lambda(e+1)$, by Lemma 4.4.

Hence $2F_A=V_n-\sum_u\Lambda(e_u)$ with
$$V_n=2D_n+\sum_{g=1}^{n-2}(2g-n)\Phi_n(g)+n\big(\Phi_n(1)+\Lambda(1)\big).$$
We evaluate $V_n$. Let $\Sigma'=\sum_{g=2}^{n-2}(2g-n)\Phi_n(g)$. The substitution $g\mapsto n-g$ gives $\Sigma'=\frac12\sum_{g=2}^{n-2}(2g-n)\delta_n(g)$. Using $\delta_n(g)=\Lambda(g-1)-\Lambda(g)$, $\Lambda(n-2)=\Lambda(1)$, and summation by parts, we get
$$\Sigma'=(2-n)\Lambda(1)+\sum_{h=1}^{n-2}\Lambda(h).$$
This is valid for all $n\ge3$; for $n=3,4$ both sides vanish. Therefore
$$V_n=2D_n+2\Phi_n(1)+2\Lambda(1)+\sum_{h=1}^{n-2}\Lambda(h).$$
Now $\Phi_n(1)=D_{n+1}-D_n$ and $\Lambda(1)=(1+x)D_n$. By Lemma 2.5(3) with $N=n+1$,
$$\sum_{h=1}^{n-2}\Lambda(h)=(1+x)\Big(\sum_{i+j=n+1}\widehat D_i\widehat D_j-2\widehat D_1\widehat D_n\Big)=D_{n+2}-(2+x)D_{n+1}.$$
Altogether $V_n=D_{n+2}-xD_{n+1}+2(1+x)D_n$, which is (1.1). Formula (1.2) follows from Lemma 2.5(2). $\square$

### 4.2 Corollaries

**Corollary 4.5 (vertices; [BD, Thm. 3.6]).** At $x=0$ we have $D_m(0)=C_{m-2}$, so $t_{n,\lambda}=f_0-C_{n-2}=\frac12\big(C_n-\sum_uC_{e_u}C_{n-1-e_u}\big)$. By Proposition 2.3(4) this is [BD, Thm. 3.6].

**Corollary 4.6 (cap form).** Call a chord a *$g$-chord* if it cuts off a polygon with $g+1$ vertices, $2\le g<n/2$; that polygon is its *cap*. Let $\pi_g$ be the number of $g$-chords whose cap contains $c$. Then
$$F_A=U_n-\sum_{2\le g<n/2}\pi_g\,\delta_n(g),\qquad U_n=D_{n+1}+\sum_{2\le g<n/2}g\,\delta_n(g).$$
*Proof.* We have $\pi_g=n-m_g$. Pair $g$ with $n-g$ in Proposition 4.3, using $m_g+m_{n-g}=n$. $\square$

So the face polynomial is a constant minus a positive (Lemma 5.1) weighted count of the caps containing $c$. This is the global form of the chord-crossing lemma of [RRSS].

**Corollary 4.7 (facets).** For $n\ge4$, $f_{n-3}(\Sigma(A))=1+\frac{n(n-3)}2+\binom n3-\sum_u\binom{e_u}2$.

*Proof.* The facets are the subdivisions $S$ with $\sum_C(|C|-3)=n-3$. By Proposition 3.1 these are:
- the single cell $[n]$ with $c$ unused;
- for each chord, the subdivision of type (ii) with $Q$ the side of the chord containing $c$, giving $n(n-3)/2$ facets;
- for each triangle $P$ with $c\in P$, the subdivision of type (iii) with $R_i$ the full arcs.

A triangle with vertices in $[n]$ misses $c$ iff it has a vertex $u$ such that the other two vertices lie to the left of $ca_u$. Such a $u$ is unique, so the number of these triangles is $\sum_u\binom{e_u}2$. $\square$

**Corollary 4.8 (all subdivisions).** Let $s_k=D_{k+2}(1)$ be the little Schröder numbers $1,1,3,11,45,197,\dots$. The number of subdivisions of $A$, which is the number of non-empty faces of $\Sigma(A)$, equals
$$F_A(1)=\tfrac12\Big(s_n-s_{n-1}+4s_{n-2}-2\sum_us_{e_u}s_{n-1-e_u}\Big).$$

---

## 5. Extremal positions

**Lemma 5.1.** For $n\ge5$ and $2\le g<n/2$, the polynomial $\delta_n(g)$ has degree $n-3$ and all of its coefficients of $x^0,\dots,x^{n-3}$ are positive. Its leading coefficient is $n-2g$.

*Proof.* By Lemmas 4.4 and 2.5(2), $\delta_n(g)=q\,P(q)$ with $q=1+x$ and $P=N_iN_{j+1}-N_{i+1}N_j$, where $i=g-1\ge1$ and $j=n-g-1\ge i+1$. Chen, Wang and Yang [CWY, Thm. 4.1] proved that the Narayana polynomials are *strongly $q$-log-convex*: $N_{m+1}N_{n'-1}-N_mN_{n'}$ has non-negative coefficients for $m\ge n'\ge1$. Their $N_n(q)=\sum_kN(n,k)q^k$ with $N(n,k)=\frac1n\binom nk\binom n{k+1}$ is our $N_n$. With $m=j$ and $n'=i+1$ this shows that $P$ has non-negative coefficients in $q$.

The polynomial $N_k$ has degree $k-1$, leading coefficient $1$, and next coefficient $\binom k2$. So the coefficients of $q^{i+j-1}$ in $P$ cancel, and the coefficient of $q^{i+j-2}$ is $\binom{j+1}2-\binom j2-\binom{i+1}2+\binom i2=j-i>0$. Hence $P$ has degree $i+j-2=n-4$. Substituting $q=1+x$, the coefficient of $x^r$ is $\sum_{s\ge r}p_s\binom sr\ge (j-i)\binom{n-4}r>0$ for $0\le r\le n-4$. Multiplying by $q=1+x$ makes all coefficients of $x^0,\dots,x^{n-3}$ positive, and the leading one equals $j-i=n-2g$. $\square$

### 5.1 Proof of Theorem C

By Theorem B, $F_A=\frac12(V_n-\sum_u\Lambda(e_u))$. Fix a coefficient index $0\le i\le n-3$ and write $\lambda_s=[x^i]\Lambda(s)$. By Lemma 5.1 and $\Lambda(g-1)-\Lambda(g)=\delta_n(g)$, the sequence $\lambda_1,\dots,\lambda_{n-2}$ is symmetric. It is strictly decreasing up to the middle: it takes its minimum exactly at $s=m$ when $n=2m+1$, and at $s\in\{m-1,m\}$ when $n=2m$.

*Maximum.* $\sum_u\lambda_{e_u}\ge n\min_s\lambda_s$, with equality iff every $e_u$ is a minimizing value. For $n=2m+1$ this means $e_u=m$ for all $u$. By Proposition 2.3(1) the word is then $(10)^n$, the region $\lambda=(m,\dots,1)$ of [BD, Lemma 2.9]. For $n=2m$ the condition is $e_u\in\{m-1,m\}$ for all $u$, and Proposition 5.2 counts these regions.

*Minimum.* Let $a=\min e_u$. By Lemma 2.2(4) the values form the interval $[a,n-1-a]$, each attained, so $n-2a$ of the $n$ splitting numbers account for one value each. The remaining $2a$ splitting numbers satisfy $\lambda_{e_u}\le\lambda_a$. Hence
$$\sum_u\lambda_{e_u}\le B_a:=\sum_{s=a}^{n-1-a}\lambda_s+2a\lambda_a .$$
Moreover $B_a-B_{a+1}=2(a+1)(\lambda_a-\lambda_{a+1})$, which is $>0$ for $a+1<n/2$ and $=0$ only when $a+1=n/2$. So $B_1>B_a$ for every $a\ge2$, because $\lambda_1>\lambda_2$ when $n\ge5$.

Equality $\sum_u\lambda_{e_u}=B_1$ forces $a=1$ and forces both extra values to be $1$ or $n-2$, since $\lambda_1>\lambda_s$ for $2\le s\le n-3$. By Lemma 2.2(3), one extra value is $1$ and the other is $n-2$. So the multiset is $\{1,1,2,\dots,n-3,n-2,n-2\}$, and Proposition 5.2 identifies these regions. In that case $\sum_u\Lambda(e_u)=\sum_{s=1}^{n-2}\Lambda(s)+2\Lambda(1)=D_{n+2}-(2+x)D_{n+1}+2(1+x)D_n$, so $2F_A=2D_{n+1}$.

For $n=3$ there is one region. For $n=4$ the four regions form one dihedral orbit [BD]. $\square$

**Proposition 5.2.**
1. For $n=2m\ge4$, exactly $2^m$ regions satisfy $e_u\in\{m-1,m\}$ for all $u$.
2. For $n\ge5$, exactly $n$ regions have splitting multiset $\{1,1,2,\dots,n-3,n-2,n-2\}$. They form one dihedral orbit, which contains $\lambda=(1)$ (with $e=(n-2,n-2,n-3,\dots,2,1,1)$) and its rotations.

*Proof.* For a word $w$, let $\sigma(x)$ be the number of $1$s among $w_x,\dots,w_{x+n-1}$ (positions mod $2n$). Then $\sigma(x+1)-\sigma(x)=1-2w_x$ and $\sigma(x+n)=n-\sigma(x)$. At the black bead $x$ of $a_u$ we have $e_u=\sigma(x)-1=\sigma(x+1)$. So the black beads are the down-steps of the closed walk $\sigma$, and $e_u$ is the level reached. The number of up-steps $s\to s+1$ equals the number of down-steps $s+1\to s$, which is the multiplicity of the value $s$ among the $e_u$.

(1) The condition says that the walk takes values in $\{m-1,m,m+1\}$. So the times $x$ with $\sigma(x)=m$ all have the same parity. Between two consecutive such times the word is $10$ or $01$. By antisymmetry, the word read from a level-$m$ time is a sequence of $2m$ blocks in $\{10,01\}$ in which block $j+m$ is the complement of block $j$. Conversely every such sequence has $\sigma\in\{m-1,m,m+1\}$. A region corresponds to a word starting at the black bead of $a_1$ (Proposition 2.3).
- If $\sigma(0)=m$, the first block must be $10$ and the next $m-1$ blocks are free.
- If $\sigma(0)\ne m$, the block that wraps around the end must be $01$, which fixes its antipodal block, and $m-1$ blocks are free.

This gives $2^{m-1}+2^{m-1}$ words.

(2) The edges $\{1,2\}$ and $\{n-2,n-1\}$ of the path of levels are traversed twice in each direction, and all other edges once; since $n\ge5$ the edge $\{2,3\}$ is traversed once each way, so the walk consists of one descent, one ascent and one extra back-and-forth step at each end. A closed walk with these traversal numbers is, up to rotation, $n-1,n-2,n-1,n-2,n-3,\dots,2,1,2,1,2,\dots,n-2$. So the cyclic word is unique up to rotation, and it has no non-trivial rotational symmetry, since the pattern $1,2,1$ occurs once. Its $n$ black beads give $n$ distinct regions, which are rotations of each other. The splitting numbers of $\lambda=(1)$ follow from $M$: by [BD, Def. of $\lambda$], $M_{n1}=+1$ is the only positive entry below the diagonal. $\square$

### 5.2 Theorem D

**Theorem 5.3.** Let $\lambda=(1)$, so that $c$ lies in the region adjacent to the edge $a_na_1$. Let $B$ be the convex $(n+1)$-gon $a_1\cdots a_n c'$ obtained by moving $c$ across that edge. Define $\Theta$ on subdivisions of $A$ by:
- $\Theta(S)=S\cup\{\{a_n,c,a_1\}\}$ if $c$ is unused in $S$;
- $\Theta(S)=S\setminus\{\{a_n,c,a_1\}\}$ otherwise.

Then $\Theta$, with $c$ read as $c'$, is an isomorphism from the subdivision poset of $A$ onto the poset of dissections of $B$. Hence $\Sigma(A)$ is combinatorially an associahedron.

*Proof.* For $\lambda=(1)$ the only negative entry $M_{uv}$ with $u<v$ is $M_{1n}$. So $c\in Q$ iff $1,n\in Q$.
- In type (iii), $n$ and $1$ are consecutive in $P$, and the arc between them has no interior vertex. So $K=\{c,a_n,a_1\}$ is always a cell.
- Dissections of $B$ in which the cell containing $c'$ is the triangle $a_nc'a_1$ correspond to type (i).
- Dissections in which $c'$ has no diagonal and its cell is $\{c'\}\cup R$ with $|R|\ge3$ correspond to type (ii) with $Q=R$.
- Dissections in which $c'$ has diagonals to $P'\neq\emptyset$ correspond to type (iii) with $P=P'\cup\{1,n\}$, with the same sectors.

All other cells are identical, so $\Theta$ is a bijection. It preserves cell sizes up to the triangle, which has weight $0$.

Refinement is preserved in both directions. Containment of cells is unchanged, except for the triangle $\{a_n,c,a_1\}$. In $A$ that triangle is contained in a cell $C\ni c$ iff $\{a_n,a_1\}\subseteq C$. In $B$ it is contained in a cell iff that cell contains $a_n,c',a_1$. These conditions correspond under $\Theta$. Subdivisions where $c$ is a vertex never refine subdivisions where $c$ is unused, and the same holds in $B$ for diagonals at $c'$ versus the cell $a_nc'a_1$. $\square$

Combined with [FS], Theorem 5.3 gives a second proof of the lower bound in Theorem C. Theorem C adds that, among star configurations, equality holds only for this orbit.

### 5.3 Corollary E

The minimal values are $t_{\min}=C_{n-1}-C_{n-2}$, $f_0^{\min}=C_{n-1}$ and $F_{\min}(1)=s_{n-1}$. The maximal values are obtained from Theorem B with the extremal profiles. The correction term $\sum_u\Lambda(e_u)$ at $x\in\{0,1\}$ is $O(n\,\gamma^{\,n}n^{-3})$, while the main terms are of order $\gamma^n n^{-3/2}$, with $\gamma=4$ for $x=0$ and $\gamma=3+2\sqrt2$ for $x=1$. Since $C_{k+1}/C_k\to4$ and $s_{k+1}/s_k\to\rho:=3+2\sqrt2$:
- $t_{\max}/t_{\min}\to\frac{4/2}{1-1/4}=\frac83$;
- $f_0^{\max}/f_0^{\min}\to\frac12(4+\frac24)=\frac94$;
- $F_{\max}(1)/F_{\min}(1)\to\frac12(\rho-1+\frac4\rho)=7-3\sqrt2$. $\square$

The convergence is slow, of order $n^{-1/2}$. For example, at $n=121$ the three ratios are $2.37$, $2.03$ and $2.44$.

---

## 6. Computational verification

The supplement contains `code/star.py` (the combinatorics and all formulas), `code/geom.py` (exact rational geometry), `code/make_tables.py` and `verify.py`. Everything uses the Python standard library only. `python3 -I verify.py` runs 14 checks and exits with a non-zero status on any failure. On our machine it takes about two minutes. The brute-force checks are independent of the formulas: they enumerate triangulations and subdivisions from exact coordinates.

1. The [BD] baseline: $|\mathcal Y_n|=2^{n-1}-n$ and the dihedral orbit counts $1,1,3,4,8,11,22,33,62,101$ for $3\le n\le12$.
2. For all 968 regions with $n\le10$, the circle realization of Proposition 2.3(3) has chirotope matrix $M(\lambda)$, diagram $\lambda$, and direction word $b_\lambda$ (Proposition 2.3(4)).
3. Random rational star configurations are classified consistently.
4. Brute-force triangulations from coordinates: $\#T=t_{n,\lambda}+C_{n-2}$ for all regions with $n\le7$ and all orbit representatives with $n=8$.
5. Subdivisions are enumerated as convex coarsenings of all triangulations, with two independent convexity tests (an area test and a local angle test). The tests agree for all regions with $n\le6$.
6. For 15300 subdivisions (all regions with $n\le6$, all orbit representatives with $n=7$), the explicit heights (3.1) induce exactly the given subdivision. The induced subdivision is computed by brute force over all lifted planes.
7. The refinement poset is graded by $\sum_C(|C|-3)$: strictly monotone, covers have difference one, and the minimal elements are the triangulations. The Euler relation $\sum(-1)^if_i=1$ holds.
8. Brute-force $f$-vectors equal Proposition 4.1 and Theorem B for all regions with $n\le7$, orbit representatives with $n=8$, and random configurations.
9. The identities of Lemmas 2.5, 3.2 and 4.2 hold coefficientwise up to $N=30$.
10. For all 16278 regions with $n\le14$, the forms (1.1), Proposition 4.3 and Corollary 4.6 agree. Corollary 4.7 and [BD, Thm. 3.3] are recovered.
11. Lemma 5.1 holds for $n\le60$, and the [CWY] inequality is checked for indices $<40$.
12. Theorem C holds for every coefficient and every $n\le15$. The arg-max and arg-min sets match exactly, as do the counts $2^{n/2}$ and $n$ and the extremal values. The numbers of dihedral orbits of maximizers for $n=4,6,\dots,14$ are $1,2,2,4,5,9$.
13. For $n\le7$, $\Theta$ of Theorem 5.3 is a bijection onto the dissections of $B$, computed by brute force. For $n\le6$ it is order-preserving in both directions.
14. The data files are reproduced by the formulas.

The data files list the $f$-vectors of all dihedral classes with $n\le11$ (by formula), the same $f$-vectors for $n\le8$ (by brute force), and the extremal $f$-vectors for $n\le30$. A few examples, $f=(f_0,\dots,f_{n-2})$:

| $n$ | minimum ($=$ associahedron of the $(n+1)$-gon) | maximum |
|---|---|---|
| 5 | 14, 21, 9, 1 | 16, 25, 11, 1 |
| 6 | 42, 84, 56, 14, 1 | 50, 104, 72, 18, 1 |
| 7 | 132, 330, 300, 120, 20, 1 | 169, 441, 420, 175, 29, 1 |
| 8 | 429, 1287, 1485, 825, 225, 27, 1 | 567, 1770, 2134, 1240, 350, 41, 1 |

---

## 7. Remarks and open questions

1. *Simplicity.* For the minimizers, $\Sigma(A)$ is simple (Theorem D). In general it is not. A full triangulation in which $c$ has $k\ge5$ neighbours and lies in no ear $a_{p_{i-1}}a_{p_i}a_{p_{i+1}}$ has $n$ flips in a polytope of dimension $n-2$. So the substitution $q=1+x$ in (1.2) should not be read as an $h$-vector.
2. *Flip distances.* Parlier and Pournin [PP] bound the diameter of these flip graphs and conjecture the value $2n-7$ for suitable positions of the puncture. Recent work of Pournin and Wang [PW] studies convexity properties of these flip graphs. We have nothing to add on diameters.
3. *More interior points.* With two interior points the combinatorial types are no longer described by one cyclic word, and Theorem A has no obvious analogue. Extending Theorem B to two interior points, starting with the classification of types, is the natural next step. We have not attempted it.
4. *Strict log-convexity.* Lemma 5.1 is the only place where we use an external positivity result [CWY]. A direct injective proof that $D_{a}D_{b+1}-D_{a+1}D_b$ has non-negative coefficients for $a<b$, for example by comparing subdivisions before and after $c$ crosses a chord, would make the paper self-contained.

---

## References

- [BD] D. Bogiokas, F. Donhauser, *Star triangulations*, arXiv:2611.27936 (2026). https://arxiv.org/abs/2611.27936
- [CWY] W. Y. C. Chen, L. X. W. Wang, A. L. B. Yang, *Schur positivity and the $q$-log-convexity of the Narayana polynomials*, J. Algebraic Combin. 32 (2010), 303–338. doi:10.1007/s10801-010-0216-x; arXiv:0806.1561.
- [DRS] J. A. De Loera, J. Rambau, F. Santos, *Triangulations: Structures for Algorithms and Applications*, Algorithms and Computation in Mathematics 25, Springer, 2010. doi:10.1007/978-3-642-12971-1.
- [FS] A. Fernández, F. Santos, *Associahedra minimize $f$-vectors of secondary polytopes of planar point sets*, Discrete Comput. Geom. 74 (2025), 1–22. doi:10.1007/s00454-025-00738-1; arXiv:2110.00544.
- [GKZ90] I. M. Gelfand, M. M. Kapranov, A. V. Zelevinsky, *Newton polytopes of the classical resultant and discriminant*, Adv. Math. 84 (1990). doi:10.1016/0001-8708(90)90047-Q.
- [GKZ94] I. M. Gelfand, M. M. Kapranov, A. V. Zelevinsky, *Discriminants, Resultants, and Multidimensional Determinants*, Birkhäuser, 1994.
- [Pe] T. K. Petersen, *Eulerian Numbers*, Birkhäuser Advanced Texts, 2015.
- [PP] H. Parlier, L. Pournin, *Once punctured disks, non-convex polygons, and pointihedra*, Ann. Comb. 22 (2018). doi:10.1007/s00026-018-0393-1; arXiv:1602.04576.
- [PW] L. Pournin, Z. Wang, *Flip-graph non-convexity for once-punctured polygons*, arXiv:2609.01412.
- [RRSS] D. Randall, G. Rote, F. Santos, J. Snoeyink, *Counting triangulations and pseudo-triangulations of wheels*, Proc. 13th Canadian Conference on Computational Geometry (CCCG 2001), 149–152.
- [St] R. P. Stanley, *Polygon dissections and standard Young tableaux*, J. Combin. Theory Ser. A 76 (1996), 175–177.
