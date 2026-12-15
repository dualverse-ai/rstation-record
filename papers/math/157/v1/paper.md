# Intersection cohomology of the toric varieties of secondary polytopes of star configurations

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was produced by an AI system. It has not been published in a journal. Every statement is either proved in full, or proved from results that we cite with exact references, or labelled explicitly as a conjecture or an observation. The supplementary Python code checks all formulas against independent brute-force computations from exact coordinates.

---

## Abstract

A star configuration $A$ consists of $n$ points in convex position and one interior point $c$, with no three points collinear. Its secondary polytope $\Sigma(A)$ has dimension $n-2$; its faces correspond to all polyhedral subdivisions of $A$. We compute the intersection cohomology Poincaré polynomial $IP_A(t)=\sum_i\dim IH^{2i}(X_{\Sigma(A)})\,t^i$ of the projective toric variety of $\Sigma(A)$. Equivalently, we compute Stanley's toric $h$-polynomial of the polar polytope. First, $\Sigma(A)$ is simple only for $n\le4$ and for the $n$ regions in which $c$ lies next to a boundary edge. In every other case $X_{\Sigma(A)}$ is not an orbifold, and the polynomial $F_A(t-1)$ obtained from the face numbers differs from $IP_A$. Second, the local polytopes at the non-simplicial cones are simple polytopes. Their polars have Gale diagrams in the plane. Third, let $\pi_g$ be the number of chords cutting off $g+1$ boundary points whose cap contains $c$, and let $N_k$ be the Narayana polynomials. We prove
$$IP_A(t)=N_{n-1}(t)+\sum_{2\le g<n/2}(g-\pi_g)\,t\sum_{j=g-1}^{n-2-g}N_j(t)N_{n-2-j}(t),$$
with $0\le\pi_g\le g$. So the Betti numbers are those of the associahedron plus nonnegative corrections weighted by the deficits $g-\pi_g$. Consequently, $IP_A$ is $\gamma$-positive. Every coefficient $IP_i$ with $1\le i\le n-3$ is maximal exactly for the central regions and minimal exactly for the near-edge regions. We conjecture that $IP_A$ is real-rooted and have checked this for all configurations with $n\le18$. All formulas are checked against brute-force face lattices for all regions with $n\le7$ and all dihedral classes with $n\le9$.

---

## 1. Introduction

Let $A=\{a_1,\dots,a_n,c\}$ be a planar point configuration in which $a_1,\dots,a_n$ are in convex position, labelled counterclockwise, and $c$ lies in the interior of their convex hull; assume that no three points are collinear. Following Bogiokas and Donhauser [1] we call $A$ an *$n$-star configuration*. The combinatorial types (chirotopes) of such configurations are encoded by Young diagrams $\lambda$ [1]; a *region* means a labelled combinatorial type. In [2] we proved that every polyhedral subdivision of $A$ is regular. Hence the face lattice of the secondary polytope $\Sigma(A)$ of Gelfand, Kapranov and Zelevinsky [3, 4] is the refinement poset of all subdivisions of $A$ with a bottom element adjoined. In [2] we also computed the face polynomial $F_A(x)=\sum_i f_i(\Sigma(A))x^i$. In Narayana form it reads
$$2F_A(x)=N_n(q)-(q-1)N_{n-1}(q)+2qN_{n-2}(q)-q\sum_{u=1}^nN_{e_u}(q)N_{n-1-e_u}(q),\qquad q=1+x,\tag{1.1}$$
where $e_u$ are the splitting numbers defined in §2. At $q=1$ this is the formula of [1, Thm. 3.6] for the number of triangulations.

When a polytope is simple, $F(x)=h(x+1)$ defines its $h$-polynomial $h(t)$. This is the Poincaré polynomial of the cohomology of its projective toric variety, and for associahedra it is the Narayana polynomial. Formula (1.1) suggests reading $F_A(t-1)$ as an "$h$-polynomial obtained by replacing Catalan numbers with Narayana polynomials". This reading is wrong in general, because $\Sigma(A)$ is usually not simple. The correct object is Stanley's toric $h$-polynomial [5]. For a rational polytope $Q$ it is the Poincaré polynomial of the intersection cohomology of the projective toric variety $X_Q$ [5, 6, 7]. In general it is the combinatorial intersection cohomology of Barthel–Brasselet–Fieseler–Kaup and Bressler–Lunts, whose hard Lefschetz theorem was proved by Karu [8]. This paper computes it for every star configuration.

### 1.1 Conventions

For a polytope $Q$ of dimension $d$, Stanley's toric polynomials are defined recursively by $g(\emptyset)=1$ and
$$h(Q,t)=\sum_{F<Q}g(F,t)\,(t-1)^{d-1-\dim F},\qquad g(Q,t)=\sum_{0\le i\le d/2}(h_i-h_{i-1})\,t^i,\tag{1.2}$$
where $F$ runs over the proper faces, including $\emptyset$ (dimension $-1$), and $h_{-1}=0$ [5]. For a $d$-polytope $Q$ let $X_Q$ be the projective toric variety of its normal fan. After translating an interior point of $Q$ to the origin and working in the affine hull of $Q$, the normal fan of $Q$ is the fan of cones over the proper faces of $Q^\circ$. So, for rational $Q$, Stanley's theorem [5], based on [6, 7] and on work of Bernstein, Khovanskii and MacPherson, gives
$$IP(X_Q;t):=\sum_i\dim IH^{2i}(X_Q;\mathbb Q)\,t^i=h(Q^\circ,t),$$
and the odd intersection cohomology vanishes. Unwinding (1.2) for $Q^\circ$ gives the form we use:
$$h(Q^\circ,t)=\sum_{\emptyset\ne F\le Q}g(F^\diamond,t)\,(t-1)^{\dim F},\tag{1.3}$$
where $F^\diamond$ is the face of $Q^\circ$ dual to $F$. It is a polytope of dimension $d-1-\dim F$ whose face lattice is the interval $[F,Q]$ of the face lattice of $Q$, turned upside down. Geometrically, $F^\diamond$ is a cross-section of the normal cone of $Q$ at $F$. If $Q$ is simple, every $F^\diamond$ is a simplex, every $g(F^\diamond)=1$, and (1.3) becomes $h(Q^\circ,t)=F_Q(t-1)$.

For a star configuration we write
$$IP_A(t):=h(\Sigma(A)^\circ,t).$$
This is the intersection cohomology Poincaré polynomial of $X_{\Sigma(A)}$ for every rational realization; the toric variety of the secondary fan is the same variety. Every combinatorial type has rational realizations [2, Prop. 2.3]. The polynomial depends only on the face lattice, hence only on the region. Throughout, $N_k(t)=\sum_{i=1}^k\frac1k\binom ki\binom k{i-1}t^{i-1}$ for $k\ge1$ and $N_0=1$.

### 1.2 Results

For $u\in[n]$ the *splitting number* $e_u$ is the number of boundary points strictly to the left of the directed line from $c$ through $a_u$ [2]. For $1\le g<n/2$ a *$g$-chord* is a chord $a_ua_{u+g}$; its *cap* is the convex polygon $a_ua_{u+1}\cdots a_{u+g}$. Let
$$\pi_g=\#\{g\text{-chords whose cap contains }c\}=\#\{u:\ e_u<g\}.$$
In [1] these numbers are encoded by the *antipodal cuts* $(e_u,n-1-e_u)$ of the bracelet of $\lambda$ [2, Prop. 2.3]. For $2\le g<n/2$ put
$$\delta^*_n(g)(t)=t\sum_{j=g-1}^{n-2-g}N_j(t)\,N_{n-2-j}(t).$$

**Theorem A (intersection cohomology).** For every $n$-star configuration $A$, $n\ge3$,
$$IP_A(t)=N_{n-1}(t)+\sum_{2\le g<n/2}(g-\pi_g)\,\delta^*_n(g)(t),\qquad 0\le\pi_g\le g.\tag{1.4}$$
Equivalently, in terms of the antipodal cuts, with $\hat e_u=\min(e_u,n-1-e_u)$,
$$IP_A(t)=N_{n-1}(t)+\sum_{2\le g<n/2}g\,\delta^*_n(g)(t)-\frac12\sum_{u=1}^{n}\ \sum_{\hat e_u<g<n/2}\delta^*_n(g)(t).\tag{1.5}$$

So the Betti numbers $\dim IH^{2i}(X_{\Sigma(A)})$ are those of the associahedron, namely the Narayana numbers $N(n-1,i+1)$, plus a nonnegative correction for each $g$. The correction is proportional to $g-\pi_g$, the number of "missing" caps through $c$. Note that $N_{n-1}$ is the $h$-polynomial of the associahedron of the $(n+1)$-gon. The formula (1.4) is *not* obtained from (1.1) by any substitution: Theorem D below shows that $IP_A(t)-F_A(t-1)$ is a nonzero polynomial with nonnegative coefficients unless $\Sigma(A)$ is simple.

**Theorem B (simplicity).** For a full triangulation of $A$ whose spokes go to $P\subseteq[n]$, $|P|=k$, the vertex degree in $\Sigma(A)$ is $n-2$ if $k\le4$ and $n-\varepsilon(P)$ if $k\ge5$. Here $\varepsilon(P)\in\{0,1,2\}$ is the number of ears of the polygon $P$ that contain $c$. Every triangulation not using $c$ has degree $n-2$. Consequently, for $n\ge5$ the following are equivalent:
(a) $\Sigma(A)$ is simple;
(b) $c$ lies in the triangle bounded by a boundary edge $a_ia_{i+1}$ and the chords $a_{i-1}a_{i+1}$, $a_ia_{i+2}$;
(c) the multiset of splitting numbers is $\{1,1,2,3,\dots,n-3,n-2,n-2\}$, i.e. $A$ lies in one of the $n$ *near-edge* regions (the dihedral orbit of $\lambda=(1)$);
(d) $\Sigma(A)$ is combinatorially an associahedron.
For $n\le4$, $\Sigma(A)$ is always simple. Thus $X_{\Sigma(A)}$ is an orbifold exactly in these cases, and then $H^*=IH^*$ has Poincaré polynomial $N_{n-1}(t)$.

**Theorem C (shape and extremal positions).**
1. $IP_A$ is palindromic of degree $n-2$ and $\gamma$-positive. Its $\gamma$-vector is $\gamma(N_{n-1})+\sum_g(g-\pi_g)\gamma(\delta^*_n(g))$, a sum of nonnegative vectors, with $\gamma_r(N_k)=\binom{k-1}{2r}C_r$ [13, Prop. 11.14]. In particular $IP_A$ is unimodal.
2. Let $n\ge5$ and $1\le i\le n-3$. The coefficient $[t^i]IP_A$ is maximal exactly for the regions with $\pi_g=0$ for all $g<n/2$. These are the region $\lambda=(m,m-1,\dots,1)$ for $n=2m+1$, and the $2^{m}$ regions with all $e_u\in\{m-1,m\}$ for $n=2m$. The coefficient is minimal exactly for the $n$ near-edge regions, where $IP_A=N_{n-1}$. The extremal configurations are the same as for the face numbers [2, Thm. C].
3. $\dim IH^2(X_{\Sigma(A)})=\binom{n-1}2+\sum_{2\le g<n/2}(g-\pi_g)(n-2g)$. This equals the number of facets of $\Sigma(A)$ minus $n-2$.

**Theorem D (local structure; structural formula).** Let $S$ be a subdivision in which $c$ is a vertex with spoke set $P$, $|P|=k$. Then the polytope $\Sigma_S^\diamond$ of (1.3) is an iterated pyramid over the polytope
$$Z_P=\Big\{b\in\mathbb R^P_{\ge0}:\ \sum_pb_p=1,\ \sum_pb_p\,(a_p-c)=0\Big\}.$$
$Z_P$ is a simple $(k-3)$-polytope whose faces are the sets $J\subseteq P$ with $c\in\operatorname{int}\operatorname{conv}J$. Every other $\Sigma_S^\diamond$ is a simplex. Its toric $g$-polynomial is
$$\gamma_P(t)=\sum_{i=0}^{\lfloor (k-3)/2\rfloor}\big(i+1-\pi_{i+1}(P)\big)\,\psi_{k-3,i}(t),\qquad \psi_{m,i}(t)=\sum_{r=1}^{i}\frac{m+1-2i}{r}\binom{m-i}{r-1}\binom{i-1}{r-1}t^r,\tag{1.6}$$
with $\psi_{m,0}=1$, where $\pi_g(P)$ is computed in the star configuration $P\cup\{c\}$. Moreover
$$IP_A(t)=F_A(t-1)+\sum_{P:\ c\in\operatorname{int}\operatorname{conv}P}\big(\gamma_P(t)-1\big)\prod_{j}E_{g_j(P)}(t-1),\tag{1.7}$$
where $g_j(P)$ are the cyclic gaps of $P$ and $E_g$ are the sector polynomials of [2] ($E_1=1$, $E_g(t-1)=tN_{g-1}(t)$). Each summand has nonnegative coefficients, and the sum vanishes exactly when $\Sigma(A)$ is simple.

**Conjecture E (real roots).** $IP_A(t)$ has only real roots. We checked this exactly for all regions with $n\le18$. More strongly, $N_{n-1}(t)+t\sum_jc_jN_j(t)N_{n-2-j}(t)$ appears to be real-rooted for all $c_j\ge0$ (§6.3).

### 1.3 What is known and what is new

- **Toric $h$-vectors and intersection cohomology.** The toric $h$-vector and its interpretation as intersection cohomology Betti numbers of projective toric varieties are due to Stanley [5], with [6, 7]. Hard Lefschetz, and hence unimodality, holds for rational polytopes by these works and for all polytopes by Karu [8]. Braden and MacPherson [9] proved monotonicity of toric $g$ under taking faces and quotients. We use none of these results beyond the definition (1.2), the identification $IP=h(Q^\circ)$, and generalized Dehn–Sommerville symmetry [5]. Our unimodality proof in Theorem C is elementary.
- **Simple polytopes.** For a simple polytope, Hetyei [10, Cor. 6.9] expressed the toric $g$-polynomial through the $h$-vector of the polar. Ehrenborg, Hetyei and Readdy restate this as [12, Lemma 3.1]; their coefficients are the $\psi_{m,i}$ of (1.6). We give a short independent proof (Proposition 4.4). It uses the toric $g$-polynomials of products of simplices computed by Eu, Lo and Tsai [11].
- **Narayana polynomials.** That $N_{k}(t)$ is the $h$-polynomial of the $(k-1)$-dimensional associahedron is classical. The $\gamma$-vector of the associahedron, $\gamma_r=\binom{k-1}{2r}C_r$, is due to Postnikov, Reiner and Williams [13, Prop. 11.14]. Gal [14] formulated the $\gamma$-positivity conjecture for flag simple polytopes. Our polytopes $\Sigma(A)^\circ$ are not simplicial, so Gal's conjecture does not apply. Theorem C(1) is a $\gamma$-positivity statement for intersection cohomology.
- **Secondary polytopes.** Fernández and Santos [16] proved that associahedra minimize all face numbers among secondary polytopes of planar point sets in general position. Parlier and Pournin [15] call these polytopes for one interior point *pointihedra* and studied their flip graphs. Neither paper treats $h$-vectors, simplicity, or intersection cohomology. The only statement in [16] about $h$-vectors is that the Narayana numbers form the $h$-vector of the associahedron. In [2] we noted (Remark 7.1 there) that $\Sigma(A)$ is in general not simple, without a characterization.
- **Searches.** We searched arXiv, the web and GitHub (through web search) for toric $h$-vectors, $g$-vectors and intersection cohomology of secondary polytopes and fiber polytopes, for pointihedra, punctured polygons and wheels, and for simplicity of secondary polytopes. We found no computation of toric $h$-vectors or intersection cohomology of secondary polytopes of point configurations that are not in convex position. Joswig, Löwe and Springborn [21] study secondary fans of punctured Riemann surfaces, which is a different setting; they ask for the possible $f$-vectors and do not treat $h$-vectors.

New in this paper are Theorems A–D and Conjecture E. The proofs combine three ingredients: the structure theorem for subdivisions from [2], a "Gale-dual" description of the non-simplicial normal cones, and a generating-function computation. In that computation the Narayana relation $\nu=z(1+\nu)(1+t\nu)$ makes everything collapse to (1.4).

**Organisation.** §2 recalls the needed facts from [2] and proves an encoding of the refinement order. §3 proves Theorem B. §4 studies the local polytopes $Z_P$ and proves Theorem D. §5 proves Theorem A. §6 proves Theorem C and discusses Conjecture E and further data. §7 describes the computer verification.

---

## 2. Preliminaries

### 2.1 Splitting numbers and caps

We use the notation of [2]. For distinct $u,v\in[n]$ let $M_{uv}=\chi(a_u,a_v,c)\in\{\pm1\}$. Then $M_{uv}=+1$ iff $c$ lies in the side $a_va_{v+1}\cdots a_u$ of the chord $a_ua_v$ [2, §2.1]. By [2, Lemma 2.1], $M_{u,u+g}=+1$ for $1\le g\le e_u$ and $M_{u,u+g}=-1$ for $e_u<g\le n-1$, and $1\le e_u\le n-2$. Put $m_g=\#\{u:e_u\ge g\}$, so that $\pi_g=n-m_g$.

**Lemma 2.1 ([2, Lemma 2.2]).** $m_g+m_{n-g}=n$ for $1\le g\le n-1$; the multisets $\{e_u\}$ and $\{n-1-e_u\}$ coincide; $\sum_ue_u=\binom n2$.

The last statement holds because exactly one of $M_{uv},M_{vu}$ is $+1$. By Lemma 2.1, $m_1=n$, $m_{n-1}=0$ and, for even $n$, $m_{n/2}=n/2$. So the profile $(m_g)$, equivalently $(\pi_g)$, is determined by the values $\pi_g$ with $2\le g<n/2$.

We apply all of this also to sub-configurations: for $P\subseteq[n]$ with $|P|=k\ge3$ and $c\in\operatorname{int}\operatorname{conv}P$ (we write $c\in P$ for short), $P\cup\{c\}$ is a $k$-star configuration. We write $e^P_u$, $m_g(P)$, $\pi_g(P)$ for its splitting numbers and profiles; $e^P_u=\#\{v\in P: M_{uv}=+1\}$. Since $c\in P$ is equivalent to $M_{pp'}=+1$ for all cyclically consecutive $p,p'\in P$ [2, §3], the profile of $P$ depends only on $M$.

**Lemma 2.2 (apex).** Let $J\subseteq[n]$, $|J|=r\ge1$, with $c\notin\operatorname{int}\operatorname{conv}J$. There is a unique $w\in J$ such that $M_{wv}=+1$ for all $v\in J\setminus\{w\}$. Ordering $J$ counterclockwise as seen from $c$ starting at $w$, as $w=j_0,j_1,\dots,j_{r-1}$, we have $\#\{v\in J:M_{j_iv}=+1\}=r-1-i$. Consequently, for $k\ge1$,
$$\#\{J\subseteq P:\ |J|=r,\ c\notin\operatorname{int}\operatorname{conv}J\}=\sum_{u\in P}\binom{e^P_u}{r-1}.$$

*Proof.* By general position $c$ is not on the boundary of $\operatorname{conv}J$, so some line through $c$ has $J$ strictly on one side. Seen from $c$, the points of $J$ then lie in an open half-turn, and their directions are linearly ordered within it. For $j_i$, the points $v\in J$ left of the directed line $c\,a_{j_i}$ are exactly those after $j_i$ in this order. This gives the count $r-1-i$, and $w=j_0$ is the only element with count $r-1$. Conversely, for $u\in P$ and any $J'\subseteq\{v\in P:M_{uv}=+1\}$, the set $\{u\}\cup J'$ lies in a closed half-plane bounded by the line $c\,a_u$, so $c$ is not interior to its hull, and $u$ is its apex. $\square$

**Lemma 2.3 (cap bound).** For every $n$-star configuration and $1\le g<n/2$, $\pi_g\le g$.

*Proof.* We have $c$ in the cap of $a_ua_{u+g}$ iff $M_{u,u+g}=-1$ iff $e_u<g$. Let $\mathcal F$ be the set of such $u$, and identify $u$ with the arc $I_u=\{u,u+1,\dots,u+g\}$ of the $n$-cycle. If two arcs in $\mathcal F$ shared at most one point, their caps would be separated by a line through that point (or by any line separating two disjoint arcs of a convex polygon), and $c$ could not lie in both. So any two arcs of $\mathcal F$ share an edge. Fix $u_0\in\mathcal F$. Every other $u\in\mathcal F$ satisfies $u=u_0+s$ or $u=u_0+s-g$ for some $1\le s\le g-1$. For each $s$ the two arcs $I_{u_0+s-g}$ and $I_{u_0+s}$ share only the point $u_0+s$, because $2g<n$. So at most one of them lies in $\mathcal F$, and $|\mathcal F|\le1+(g-1)$. This is Katona's circle argument [17]. $\square$

### 2.2 Subdivisions and the face lattice

We follow [2, 4]. A subdivision $S$ of $A$ is a collection of cells, with the point $c$ possibly *unused* (in no cell) or *marked* (in the interior of a cell). By [2, Thm. A] every subdivision is regular. The poset of nonempty faces of $\Sigma(A)$ is the refinement poset of all subdivisions, and $\dim\Sigma_S=\sum_{C\in S}(|C|-3)$ over maximal cells [2, Lemma 2.4]. The top element $\Sigma(A)$ is the trivial subdivision $\{A\}$, with $c$ marked. By [2, Prop. 3.1] every subdivision is of exactly one of three types: (i) $c$ unused, and $S$ is a dissection of the $n$-gon; (ii) $c$ marked in a cell $\{c\}\cup Q$ with $c\in Q$, the pockets of $Q$ being dissected; (iii) $c$ is a vertex whose neighbours ("spokes") form a set $P$ with $c\in P$. The cells at $c$ are $\{c\}\cup R_i$ with $p_i,p_{i+1}\in R_i\subseteq\{p_i,\dots,p_{i+1}\}$, and the remaining polygons are dissected.

Let $E(S)$ be the set of *interior edges* of $S$: edges of cells that are not edges of $\operatorname{conv}A$. Let $\mathrm{used}(S)$ say whether $c$ lies in some cell.

**Lemma 2.4 (edge encoding).** $S$ is determined by $(E(S),\mathrm{used}(S))$. Moreover $S_1$ refines $S_2$ iff $E(S_2)\subseteq E(S_1)$ and ($\mathrm{used}(S_1)\Rightarrow\mathrm{used}(S_2)$).

*Proof.* The segments of $E(S)$ together with the boundary of $\operatorname{conv}A$ form a plane straight-line graph whose bounded faces are the convex hulls of the cells. A cell consists of the vertices of its face, plus $c$ if $c$ is interior to the face and used. A boundary point lying in a closed face is a vertex of it, since it is a vertex of $\operatorname{conv}A$ and no three points are collinear. This proves the first claim.

($\Leftarrow$) If $E(S_2)\subseteq E(S_1)$, every face of the first graph lies in a face of the second. The points of a cell of $S_1$ are vertices of its face, hence vertices of the bigger face, or $c$. In the latter case $c$ is used in $S_2$ as well, so it belongs to the bigger cell.

($\Rightarrow$) Let $e\in E(S_2)$. The relative interior of $e$ cannot lie in the interior of a cell of $S_1$, since such a cell would meet the interiors of both cells of $S_2$ adjacent to $e$. So $e$ is covered by edges of $S_1$. As no three points are collinear, $e$ itself is an edge of $S_1$. If $c$ lies in a cell of $S_1$, that cell lies in a cell of $S_2$. $\square$

**Lemma 2.5 (coarsenings).** Let $S$ be a subdivision and $E'\subseteq E(S)$.
1. If $S$ has type (i) or (ii), then for every $E'\subseteq E(S)$ and every flag $u'\ge\mathrm{used}(S)$, the pair $(E',u')$ encodes a subdivision coarser than $S$.
2. If $S$ has type (iii) with spoke set $P$, write $E(S)=\mathrm{Sp}\sqcup\mathrm{Ns}$, where $\mathrm{Sp}$ are the spokes and $\mathrm{Ns}$ the other interior edges. Then $(E',\mathrm{true})$ encodes a subdivision iff $J:=\{p: cp\in E'\}$ satisfies $J=\emptyset$ or $c\in\operatorname{int}\operatorname{conv}J$. Here $E'\cap\mathrm{Ns}$ is arbitrary.
3. These are all subdivisions coarser than $S$.

*Proof.* Part 3 is Lemma 2.4. Removing edges from a plane straight-line subdivision of the convex polygon $\operatorname{conv}A$ into convex faces gives faces that are polygons, possibly with $c$ isolated in the interior of a face. Such a polygon is convex iff all its interior angles are $<\pi$. At a boundary vertex every angle inside $\operatorname{conv}A$ is $<\pi$. At $c$, if some spokes remain, the remaining spokes must cut the full angle into angles $<\pi$, i.e. $c\in\operatorname{int}\operatorname{conv}J$. If no spoke remains, $c$ is interior to a convex face; it is used in $S$, hence marked. For type (i) or (ii) there are no spokes and no condition. Finally, $c$ is used in any coarsening of a subdivision in which it is used. $\square$

---

## 3. Vertex degrees and simplicity (Theorem B)

**Proposition 3.1.** Let $T$ be a triangulation of $A$.
1. If $c$ is unused, $T$ has degree $n-2$ in the graph of $\Sigma(A)$.
2. If $c$ is used with spoke set $P$, $|P|=k$, then its degree is $n-2$ for $k\in\{3,4\}$ and $n-\varepsilon(P)$ for $k\ge5$. Here $\varepsilon(P)$ is the number of indices $i$ such that $c$ lies in the ear $a_{p_{i-1}}a_{p_i}a_{p_{i+1}}$ of $P$. For $k\ge5$, $\varepsilon(P)\le2$, and if $\varepsilon(P)=2$ the two ears are consecutive.

*Proof.* The edges of $\Sigma(A)$ at $T$ are the coarsenings $S$ of $T$ with $\dim\Sigma_S=1$, i.e. with exactly one cell of size 4 and all others triangles.

(1) By Lemma 2.5(1), such $S$ remove one of the $n-3$ diagonals with $c$ staying unused, or keep all diagonals and mark $c$ in its triangle. That gives $n-3+1$.

(2) A triangulation using $c$ has $n$ interior edges, $k$ of them spokes. By Lemma 2.5(2), removing a single non-spoke edge merges two triangles into a quadrilateral, giving $n-k$ coarsenings. Removing a single spoke $p_i$ gives a quadrilateral $c\,a_{p_{i-1}}a_{p_i}a_{p_{i+1}}$, and is allowed iff $c\in\operatorname{int}\operatorname{conv}(P\setminus p_i)$. Since $\operatorname{conv}P=\operatorname{conv}(P\setminus p_i)\cup\text{ear}_i$ and $c$ is on no chord, this holds iff $c\notin\text{ear}_i$. Removing all spokes (allowed by Lemma 2.5) gives a cell $\{c\}\cup P$ of size $k+1$; it has size 4 iff $k=3$. Removing two or more spokes but not all gives a cell of size $\ge5$. So the degree is $(n-k)+(k-\varepsilon(P))+[k=3]$.

For $k=3$, $c$ lies in all three ears (the triangle itself), so the degree is $n-3+0+1=n-2$. For $k=4$, the diagonal $p_1p_3$ puts $c$ in exactly one of the ears at $p_2,p_4$, and $p_2p_4$ puts it in exactly one of the ears at $p_1,p_3$; so $\varepsilon=2$. For $k\ge5$, non-consecutive ears $i,j$ lie in caps cut off by the chords $p_{i-1}p_{i+1}$ and $p_{j-1}p_{j+1}$, whose arcs share at most one vertex. These caps have disjoint interiors, so $c$ lies in at most two ears, and two such ears are consecutive. $\square$

**Theorem 3.2 (= Theorem B).** Let $n\ge5$. The conditions (a)–(d) of Theorem B are equivalent. For $n\le4$, $\Sigma(A)$ is simple.

*Proof.* A polytope is simple iff every vertex has degree equal to its dimension $n-2$. For $n\le4$ every spoke set has $k\le4$, so Proposition 3.1 gives simplicity.

(a)$\Rightarrow$(b). Since $c$ is interior, the triangulation with spoke set $P=[n]$ (all sectors triangles) exists. By Proposition 3.1 its degree is $n-\varepsilon([n])$, so (a) forces $\varepsilon([n])=2$. Then $c$ lies in two consecutive ears $\text{ear}_i\cap\text{ear}_{i+1}$. This intersection is the triangle bounded by $a_ia_{i+1}$, $a_{i-1}a_{i+1}$ and $a_ia_{i+2}$.

(b)$\Rightarrow$(c). Relabel so that $i=n$, i.e. $c\in\text{ear}_n\cap\text{ear}_1$ with $\text{ear}_n=a_{n-1}a_na_1$ and $\text{ear}_1=a_na_1a_2$. We claim that $c$ lies on the side of every chord $a_ua_v$ ($1\le u<v\le n$, not a boundary edge) that contains the edge $a_na_1$. Seen from $a_1$, the rays to $a_2,\dots,a_n$ appear in this angular order. Since $c\in\text{ear}_n$, the ray $a_1c$ lies between the rays $a_1a_{n-1}$ and $a_1a_n$. So $c$ is on the $a_n$-side of every line $a_1a_v$ with $3\le v\le n-1$. Symmetrically, $c\in\text{ear}_1$ puts $c$ on the $a_1$-side of every line $a_na_v$ with $2\le v\le n-2$. For $2\le u<v\le n-1$, the triangle $\text{ear}_n$ has its three vertices in the closed side $a_v\cdots a_na_1\cdots a_u$, so $c$ lies strictly on that side. Hence $M_{uv}=+1$ for all $u<v$ except $M_{1n}=-1$. This is the chirotope of $\lambda=(1)$ [2, proof of Thm. 5.3], whose splitting multiset is $\{1,1,2,\dots,n-3,n-2,n-2\}$. The $n$ regions with this multiset form the dihedral orbit of $\lambda=(1)$ [2, Prop. 5.2(2)].

(c)$\Rightarrow$(d) is [2, Thm. D], applied after a dihedral relabelling. (d)$\Rightarrow$(a) holds because associahedra are simple. $\square$

**Corollary 3.3.** $X_{\Sigma(A)}$ is an orbifold (its fan is simplicial) iff $n\le4$ or $A$ is near-edge. Then $H^*(X_{\Sigma(A)};\mathbb Q)=IH^*$, with Poincaré polynomial $F_A(t-1)=D_{n+1}(t-1)=N_{n-1}(t)$ [2, Thm. C(2), Lemma 2.5(2)]. In all other cases some normal cone is not simplicial, and $F_A(t-1)$ is not the intersection cohomology Poincaré polynomial (Theorem D).

---

## 4. Local structure and the structural formula (Theorem D)

### 4.1 Face figures

**Proposition 4.1.** Let $S$ be a subdivision of $A$.
1. If $S$ has type (i) or (ii), $\Sigma_S^\diamond$ is a simplex.
2. If $S$ has type (iii) with spoke set $P$, $|P|=k$, let $r=|\mathrm{Ns}|$. Then the face lattice of $\Sigma_S^\diamond$ is isomorphic to $B_r\times\Lambda_P$. Here $B_r$ is the Boolean lattice of subsets of $\mathrm{Ns}$, and $\Lambda_P=\{\emptyset\}\cup\{J\subseteq P: c\in\operatorname{int}\operatorname{conv}J\}$, both ordered by inclusion.

*Proof.* The face lattice of $\Sigma_S^\diamond$ is the set of coarsenings of $S$, ordered by reverse refinement: coarser subdivisions are smaller faces, and the trivial subdivision is the empty face. By Lemma 2.4, reverse refinement among coarsenings is inclusion of edge sets, together with the flag. Lemma 2.5 lists the coarsenings: in case 1 a Boolean lattice of rank $|E(S)|$ or $|E(S)|+1$, which is the face lattice of a simplex; in case 2 the pairs $(E'\cap\mathrm{Ns},J)$ with $J\in\Lambda_P$, ordered componentwise. $\square$

**Lemma 4.2.** $Z_P$ is a simple polytope of dimension $k-3$. Its face lattice is $\Lambda_P$, with $J$ corresponding to the face $Z_J=Z_P\cap\{b_p=0\ (p\notin J)\}$ of dimension $|J|-3$, and $\emptyset$ to the empty face. Its vertices are the triangles $J\subseteq P$ containing $c$. For $0\le j\le k-3$,
$$f_j(Z_P)=\binom k{j+3}-\sum_{u\in P}\binom{e^P_u}{j+2}.\tag{4.1}$$

*Proof.* $Z_P$ is the intersection of the simplex $\{b\ge0,\sum b=1\}$ with the codimension-2 affine space $\sum_pb_p(a_p-c)=0$. For $J\subseteq P$, the set $Z_J$ is a face. It has a point with all $b_p>0$ ($p\in J$) iff $c$ is a positive convex combination of $\{a_p:p\in J\}$, iff $c\in\operatorname{int}\operatorname{conv}J$, since by general position $c$ is not on the boundary of a hull. Then $\dim Z_J=|J|-3$, because the three equations $\sum_Jb_p=1$, $\sum_Jb_pa_p=c$ are independent when $|J|\ge3$ and the points are not collinear. Every face of $Z_P$ is $Z_J$ for $J$ the support of a relative interior point. So the faces are exactly the $Z_J$ with $J\in\Lambda_P$, ordered by inclusion.

A vertex $J$ ($|J|=3$) lies in the faces $P\setminus\{p\}$ for $p\notin J$. Each of these contains $J$, hence $c$, so each is a facet. These are $k-3$ facets, which proves simplicity. Formula (4.1) is Lemma 2.2 with $r=j+3$. $\square$

By Proposition 4.1 and Lemma 4.2, $\Sigma_S^\diamond$ is combinatorially the $r$-fold pyramid over $Z_P$, since $L(\operatorname{pyr}Q)\cong L(Q)\times B_1$.

**Lemma 4.3.** $g(\operatorname{pyr}Q)=g(Q)$.

*Proof.* Let $\dim Q=m$. The proper faces of $\operatorname{pyr}Q$ are the faces $F\le Q$ (including $Q$ and $\emptyset$) and the pyramids over proper faces $F<Q$. By induction $g(\operatorname{pyr}F)=g(F)$, so
$$h(\operatorname{pyr}Q)=\sum_{F<Q}g(F)\big[(t-1)^{m-\dim F}+(t-1)^{m-1-\dim F}\big]+g(Q)=t\,h(Q)+g(Q).$$
By the generalized Dehn–Sommerville equations [5], $h(Q)=\sum_ig_i\,t^i[m-2i+1]_t$ with $g(Q)=\sum_ig_it^i$, where $[a]_t=1+t+\dots+t^{a-1}$. Hence $t\,h(Q)+g(Q)=\sum_ig_it^i[m-2i+2]_t$, and the $g$-polynomial of this palindromic polynomial of degree $m+1$ is $\sum g_it^i$. $\square$

### 4.2 Toric $g$ of simple polytopes

For a simple $m$-polytope $Q$, the polar $Q^\circ$ is simplicial. Let $g_i(Q^\circ)=h_i(Q^\circ)-h_{i-1}(Q^\circ)$, $0\le i\le\lfloor m/2\rfloor$, be the usual $g$-vector of its boundary complex. Put $G_{m,i}(t)=\sum_r\binom ir\binom{m-i}rt^r$, $G_{m,-1}=0$, and $\psi_{m,i}=G_{m,i}-G_{m,i-1}$. Expanding $\binom ir=\binom{i-1}r+\binom{i-1}{r-1}$ and $\binom{m-i+1}r=\binom{m-i}r+\binom{m-i}{r-1}$ shows that $\psi_{m,i}$ is the polynomial in (1.6).

**Proposition 4.4 (Hetyei [10, Cor. 6.9]; cf. [12, Lemma 3.1]).** For every simple $m$-polytope $Q$,
$$g(Q,t)=\sum_{i=0}^{\lfloor m/2\rfloor}g_i(Q^\circ)\,\psi_{m,i}(t).$$

*Proof (independent of [10]).* *Step 1: linearity.* We show by induction on $m$ that there are polynomials $B_{m,l}$, depending only on $m$ and $l$, with $g(Q)=\sum_{l=0}^mf_l(Q)B_{m,l}$ for every simple $m$-polytope $Q$; note $f_m=1$. For $m=0$ take $B_{0,0}=1$. Every face of a simple polytope is simple. In a simple $m$-polytope every face figure is a simplex, so every $l$-face lies in exactly $\binom{m-l}{j-l}$ faces of dimension $j$ [18, Ch. 2]. Hence, by (1.2) and induction,
$$h(Q)=(t-1)^m+\sum_{j=0}^{m-1}(t-1)^{m-1-j}\sum_{l\le j}\binom{m-l}{j-l}f_l(Q)\,B_{j,l},$$
which is linear in $f(Q)$; truncation $h\mapsto g$ is linear too. Now $f_l(Q)=f_{m-1-l}(\partial Q^\circ)$ is a fixed linear function of $h(Q^\circ)$. By the Dehn–Sommerville equations $h(Q^\circ)$ is a fixed linear function of $(g_0,\dots,g_{\lfloor m/2\rfloor})(Q^\circ)$. Hence $g(Q)=\sum_ig_i(Q^\circ)\psi'_{m,i}$ for some polynomials $\psi'_{m,i}$ depending only on $(m,i)$.

*Step 2: evaluation.* Take $Q_i=\Delta_i\times\Delta_{m-i}$ with $0\le i\le\lfloor m/2\rfloor$. It is simple. Its polar is the free sum of two simplices, whose boundary complex is the join $\partial\Delta_i*\partial\Delta_{m-i}$. So $h(Q_i^\circ)=[i+1]_t[m-i+1]_t$ and $g_j(Q_i^\circ)=1$ for $j\le i$, $=0$ for $i<j\le m/2$. By Eu, Lo and Tsai [11, §4] (stated there for $\Delta_a\times\Delta_b$, $a\ge b$), $g(Q_i)=G_{m,i}$. Hence $\sum_{j\le i}\psi'_{m,j}=G_{m,i}$ for all $i$, i.e. $\psi'_{m,i}=\psi_{m,i}$. $\square$

We checked $g(\Delta_a\times\Delta_b)=G_{a+b,a}$ by brute force for $a+b\le8$, and the identity of the two forms of $\psi_{m,i}$ for $m\le24$ (§7, check 7).

### 4.3 The local $g$-polynomial

**Proposition 4.5.** Let $c\in P$, $|P|=k$, $m=k-3$. The $g$-vector of the boundary complex $\Delta_P$ of $Z_P^\circ$ is
$$g_i(\Delta_P)=m_{i+1}(P)+i+1-k=(i+1)-\pi_{i+1}(P)\qquad(0\le i\le\lfloor m/2\rfloor),$$
and these numbers are nonnegative. Consequently $\gamma_P:=g(Z_P)$ is given by (1.6), and $\gamma_P=1$ iff $P\cup\{c\}$ is near-edge (or $k\le4$).

*Proof.* Since $\Delta_P$ is the boundary complex of the simplicial polytope $Z_P^\circ$, $f_{i-1}(\Delta_P)=f_{m-i}(Z_P)$ for $0\le i\le m$. Hence $h(\Delta_P;x)=\sum_{j=0}^mf_j(Z_P)(x-1)^j$. Insert (4.1), put $y=x-1$, and use $\sum_{j\ge0}\binom k{j+3}y^j=((1+y)^k-1-ky-\binom k2y^2)/y^3$, $\sum_{j\ge0}\binom e{j+2}y^j=((1+y)^e-1-ey)/y^2$ and $\sum_ue^P_u=\binom k2$ (Lemma 2.1). This gives
$$h(\Delta_P;x)=\frac{x^k-1-(x-1)\sum_{u\in P}x^{e^P_u}}{(x-1)^3}.$$
Write $x^{e}=1+(x-1)\sum_{g=1}^ex^{g-1}$, so $\sum_ux^{e_u}=k+(x-1)\sum_{g\ge1}m_gx^{g-1}$. Also $x^k-1-k(x-1)=(x-1)^2\sum_{j=0}^{k-2}(k-1-j)x^j$. Hence
$$(1-x)\,h(\Delta_P;x)=\sum_{j=0}^{k-2}\big(m_{j+1}(P)+j+1-k\big)x^j.$$
Nonnegativity for $i\le m/2$ (i.e. $i+1<k/2$) is Lemma 2.3 applied to $P\cup\{c\}$. Then (1.6) follows from Proposition 4.4 and Lemma 4.2.

Finally, $\psi_{m,i}$ has $t$-coefficient $m+1-2i>0$ for $1\le i\le m/2$. So $\gamma_P=1$ iff $\pi_g(P)=g$ for all $2\le g<k/2$. As in [2, proof of Thm. C], this forces the splitting multiset of $P$ to be $\{1,1,2,\dots,k-2,k-2\}$. Indeed, let $c_j$ be the number of $u$ with $e^P_u=j$. Then $\pi_g=g$ for all $2\le g<k/2$ gives $c_1=2$ and $c_j=1$ for $2\le j<\lceil k/2\rceil-1$. The symmetry $c_j=c_{k-1-j}$ and $\sum c_j=k$ then determine the middle values. $\square$

### 4.4 Proof of Theorem D

By (1.3) and Proposition 4.1, $IP_A=\sum_Sg(\Sigma_S^\diamond)(t-1)^{\dim\Sigma_S}$. For types (i) and (ii) the $g$-polynomial is $1$. For type (iii) with spoke set $P$ it is $\gamma_P$, by Lemma 4.3. Hence
$$IP_A=\sum_S(t-1)^{\dim\Sigma_S}+\sum_{P}(\gamma_P-1)\sum_{S\text{ of type (iii) with spokes }P}(t-1)^{\dim\Sigma_S}.$$
The first sum is $F_A(t-1)$. By [2, proof of Prop. 4.1], the inner sum of the second term is $\prod_jE_{g_j(P)}(x)$ at $x=t-1$. By [2, Lemma 3.2 and Lemma 2.5(2)], $E_1=1$ and $E_g(t-1)=t\,D_{g+1}(t-1)=t\,N_{g-1}(t)$ for $g\ge2$. This proves (1.7).

The coefficients of $\gamma_P-1=\sum_{i\ge1}g_i(\Delta_P)\psi_{k-3,i}$ are nonnegative by Proposition 4.5 and because $\psi_{m,i}$ has nonnegative coefficients for $i\le m/2$. If $\Sigma(A)$ is not simple, the term $P=[n]$, whose gaps are all $1$, contributes $\gamma_{[n]}-1\ne0$ by Theorem 3.2 and Proposition 4.5. $\square$

---

## 5. The closed formula (Theorem A)

### 5.1 Reduction to splitting numbers

Let $\psi_{m,i}=G_{m,i}-G_{m,i-1}$ for all $1\le i\le m$. Since $G_{m,i}=G_{m,m-i}$, we have
$$\psi_{m,m+1-i}=-\psi_{m,i},\qquad\psi_{m,(m+1)/2}=0\ \text{ for odd } m.\tag{5.1}$$
For any $P\subseteq[n]$ with $|P|=k\ge3$ define $e^P_u=\#\{v\in P:M_{uv}=+1\}$ and
$$c_i(P)=\#\{u\in P:\ e^P_u\ge i+1\}+i+1-k=\sum_{u\in P}\Big([e^P_u\ge i+1]-\frac{k-1-i}k\Big).$$

**Lemma 5.1.** (1) If $c\notin\operatorname{int}\operatorname{conv}P$, then $c_i(P)=0$ for $0\le i\le k-2$. (2) If $c\in P$, then $c_i(P)=g_i(\Delta_P)$ for $i\le m/2$, $c_{m+1-i}(P)=-c_i(P)$, and
$$\gamma_P-1=\frac12\sum_{i=1}^{m}c_i(P)\,\psi_{m,i}\qquad(m=k-3).$$

*Proof.* (1) By Lemma 2.2 the values $e^P_u$ are $0,1,\dots,k-1$, so $\#\{u:e^P_u\ge i+1\}=k-1-i$. (2) The first claim is Proposition 4.5. The second is Lemma 2.1 for $P\cup\{c\}$: $c_{m+1-i}=m_{k-1-i}+k-1-i-k=-(m_{i+1}+i+1-k)$. Now pair $i$ with $m+1-i$ using (5.1). $\square$

Let $\varepsilon(z)=\sum_{h\ge1}E_h(t-1)z^h=z+t\sum_{h\ge2}N_{h-1}(t)z^h$. For $P$ with cyclic gaps $g_1,\dots,g_k$ let $W_P=\prod_jE_{g_j}(t-1)$. By Lemma 5.1, adding the sets $P$ with $c\notin P$ changes nothing:
$$\mathrm{Corr}:=\sum_{c\in P}(\gamma_P-1)W_P=\frac12\sum_{|P|\ge3}W_P\sum_{i=1}^{|P|-3}c_i(P)\,\psi_{|P|-3,i}.$$
Expand $c_i(P)$ as a sum over $u\in P$. The terms $-(k-1-i)/k$ give a constant $K_n$ that does not depend on $A$. For the other terms, fix $u\in P$ and list $P$ counterclockwise from $u$ as $u=q_0,q_1,\dots,q_{k-1}$. Then $e^P_u\ge i+1$ iff $M_{u,q_{i+1}}=+1$, iff $q_{i+1}=u+g$ with $g\le e_u$ (Lemma 2.1 for $A$). The $W$-weighted number of $k$-sets $P\ni u$ with $q_{i+1}=u+g$ is $[z^g]\varepsilon^{i+1}\cdot[z^{n-g}]\varepsilon^{k-1-i}$, independently of $u$. Hence
$$\mathrm{Corr}=\sum_{g=1}^{n-1}m_g\,\Omega_n(g)-K_n,\qquad \Omega_n(g)=[z^gw^{n-g}]\,\Omega(z,w),$$
$$\Omega(z,w)=\frac12\sum_{m\ge0}\sum_{i=1}^{m}\psi_{m,i}\,\varepsilon(z)^{i+1}\varepsilon(w)^{m+2-i}.\tag{5.2}$$
On the other hand, [2, Prop. 4.3] gives $F_A=D_n+\sum_{g=1}^{n-2}(m_g+g-n)\Phi_n(g)$, with explicit polynomials $\Phi_n(g)$ and $\Phi_n(n-1)=0$. With Theorem D we obtain
$$IP_A=C_n+\sum_{g=1}^{n-1}m_g\,X_n(g),\qquad X_n(g)=\Phi_n(g)\big|_{x=t-1}+\Omega_n(g),\tag{5.3}$$
where $C_n$ does not depend on $A$. By Lemma 2.1 ($m_1=n$, $m_{n-1}=0$, $m_{n/2}=n/2$, $m_{n-g}=n-m_g$),
$$IP_A=C'_n+\sum_{2\le g<n/2}m_g\big(X_n(g)-X_n(n-g)\big).\tag{5.4}$$
In particular, $IP_A$ depends only on $(\pi_g)_{2\le g<n/2}$.

### 5.2 The key identity

**Lemma 5.2 (Narayana relations).** Let $\nu(z)=\sum_{k\ge1}N_k(t)z^k$ and $\bar\nu=1+\nu$. Then $\nu=z(1+\nu)(1+t\nu)$, $\varepsilon=\nu/(1+\nu)$ and $z\bar\nu(z)=\nu/(1+t\nu)$.

*Proof.* The first relation is classical (Narayana polynomials count Dyck paths by peaks; [2, Lemma 2.5], [19, Ch. 2]). Then $\varepsilon=z+tz\nu=z(1+t\nu)=\nu/(1+\nu)$, and $z(1+\nu)=\nu/(1+t\nu)$. $\square$

**Lemma 5.3.** For $\alpha,\beta\ge1$ let $\tau(\alpha,\beta)=t\big[S(\alpha,\beta)+N_\alpha N_{\beta-1}-N_{\alpha-1}N_\beta\big]$, with
$$S(\alpha,\beta)=\sum_{a+b=\alpha+\beta-2}N_aN_b\big([a\ge\alpha]-[a\le\alpha-2]\big).$$
For $\alpha\le\beta$, $S(\alpha,\beta)=\sum_{j=\alpha-1}^{\beta-2}N_jN_{\alpha+\beta-2-j}$. For all $\alpha,\beta\ge2$,
$$[z^\alpha w^\beta]\big(\Omega(z,w)-\Omega(w,z)\big)=\tau(\alpha,\beta).$$

*Proof.* The expression for $S$ when $\alpha\le\beta$ follows from the symmetry $N_aN_b=N_bN_a$. Write $X=\varepsilon(z)$, $Y=\varepsilon(w)$, $p=\nu(z)$, $q=\nu(w)$.

*Left side.* From $\sum_{i,j\ge0}\binom ir\binom jrx^iy^j=x^ry^r/((1-x)^{r+1}(1-y)^{r+1})$ we get
$$R(x,y):=\sum_{i,j\ge0}G_{i+j,i}\,x^iy^j=\frac1{(1-x)(1-y)-txy}.$$
Using $G_{i,i}=G_{j,0}=1$,
$$\sum_{m\ge0}\sum_{i=1}^m\psi_{m,i}x^iy^{m-i}=R-\frac1{1-y}-\frac xy\Big(R-\frac1{1-x}\Big).$$
Since $\varepsilon(z)^{i+1}\varepsilon(w)^{m+2-i}=XY^2\cdot X^iY^{m-i}$, (5.2) gives
$$2\Omega(z,w)=XY^2R-\frac{XY^2}{1-Y}-X^2YR+\frac{X^2Y}{1-X},\qquad R=R(X,Y),$$
and therefore
$$\Omega(z,w)-\Omega(w,z)=XY(Y-X)R-\frac{XY^2}{1-Y}+\frac{X^2Y}{1-X}.$$
By Lemma 5.2, $X=p/(1+p)$, $1/(1-X)=1+p$ and $R=(1+p)(1+q)/(1-tpq)$. Substituting,
$$\Omega(z,w)-\Omega(w,z)=\frac{pq(q-p)}{(1+p)(1+q)}\Big[\frac1{1-tpq}-1\Big]=\frac{t\,p^2q^2(q-p)}{(1+p)(1+q)(1-tpq)}.$$

*Right side.* For fixed $a,b\ge0$, the pairs $(\alpha,\beta)$ with $\alpha+\beta=a+b+2$ and $a\ge\alpha\ge1$ contribute $N_aN_bw^{b+2}z(z^a-w^a)/(z-w)$. Those with $\alpha\ge a+2$, $\beta\ge1$ contribute $N_aN_bz^{a+2}w(z^b-w^b)/(z-w)$. Summing,
$$T(z,w):=\sum_{\alpha,\beta\ge1}\tau(\alpha,\beta)z^\alpha w^\beta=t\Big[\frac{zw(p-q)\big(w\bar\nu(w)-z\bar\nu(z)\big)}{z-w}+p\,w\bar\nu(w)-q\,z\bar\nu(z)\Big].$$
By Lemma 5.2, $z=p/((1+p)(1+tp))$ and $z\bar\nu(z)=p/(1+tp)$. Hence
$$z-w=\frac{(p-q)(1-tpq)}{(1+p)(1+tp)(1+q)(1+tq)},\qquad\frac{zw}{z-w}=\frac{pq}{(p-q)(1-tpq)},$$
the computation taking place in the fraction field of $\mathbb Q[t][[z,w]]$. Substituting,
$$\frac Tt=\frac{pq(q-p)}{(1+tp)(1+tq)}\Big[\frac1{1-tpq}-t\Big].$$

*Difference.* The identity $(1-t+t^2pq)(1+p)(1+q)-pq(1+tp)(1+tq)=(1-t)(1+p+q)(1-tpq)$ is checked by expanding. It gives
$$\frac{T-(\Omega-\Omega^{\mathrm{swap}})}{t}=\frac{(1-t)\,pq\,(q-p)(1+p+q)}{(1+p)(1+tp)(1+q)(1+tq)}=(1-t)\,zw\big[(q+q^2)-(p+p^2)\big].$$
The right side is $z\cdot(\text{series in }w)$ minus $w\cdot(\text{series in }z)$. So its coefficient of $z^\alpha w^\beta$ vanishes whenever $\alpha,\beta\ge2$. $\square$

### 5.3 Proof of Theorem A

Let $2\le g<n/2$. By [2, Lemma 4.4] and $D_m(t-1)=N_{m-2}(t)$,
$$\Phi_n(g)-\Phi_n(n-g)\big|_{x=t-1}=t\big(N_{g-1}N_{n-g}-N_gN_{n-g-1}\big).$$
By Lemma 5.3 with $(\alpha,\beta)=(g,n-g)$, $\Omega_n(g)-\Omega_n(n-g)=\tau(g,n-g)$. Adding the two,
$$X_n(g)-X_n(n-g)=t\,S(g,n-g)=\delta^*_n(g).$$
By (5.4), $IP_A=C'_n+\sum_{2\le g<n/2}m_g\delta^*_n(g)$ with $C'_n$ independent of $A$. For a near-edge configuration we have $\pi_g=g$, i.e. $m_g=n-g$, and $IP_A=N_{n-1}$ by Corollary 3.3. Hence $C'_n=N_{n-1}-\sum_g(n-g)\delta^*_n(g)$, and
$$IP_A=N_{n-1}+\sum_{2\le g<n/2}(m_g+g-n)\,\delta^*_n(g)=N_{n-1}+\sum_{2\le g<n/2}(g-\pi_g)\,\delta^*_n(g).$$
The bound $0\le\pi_g\le g$ is Lemma 2.3.

For (1.5): let $g<n/2$. Then $\hat e_u<g$ iff $e_u<g$ or $e_u\ge n-g$, and these two conditions are exclusive because $g-1<n-g$. The first holds for $\pi_g$ indices $u$, and by Lemma 2.1 the second holds for $\#\{u:n-1-e_u<g\}=\pi_g$ indices. So $\#\{u:\hat e_u<g\}=2\pi_g$, and (1.5) is (1.4) rewritten. $\square$

**Remark 5.4.** The proof shows more precisely that $IP_A-F_A(t-1)=\sum_gm_g\Omega_n(g)-K_n$, and that this correction is, like $F_A$, affine-linear in the splitting profile. The naive "Narayana substitution" $F_A(t-1)$, i.e. (1.1) at $q=t$, misses exactly the local intersection cohomology $\gamma_P-1$ of the non-simplicial cones.

---

## 6. Consequences

### 6.1 Proof of Theorem C

*(1)* $N_k$ is palindromic of degree $k-1$ with nonnegative $\gamma$-vector $\gamma_r(N_k)=\binom{k-1}{2r}C_r$ [13, Prop. 11.14] (we also verified this for $k<40$). A product of $\gamma$-positive palindromic polynomials is $\gamma$-positive, with centres adding. For $1\le j\le n-3$, $N_jN_{n-2-j}$ is $\gamma$-positive with centre $(n-4)/2$. So $t\,N_jN_{n-2-j}=\sum_r\gamma_rt^{r+1}(1+t)^{(n-2)-2(r+1)}$ is $\gamma$-positive with centre $(n-2)/2$, and so is $\delta^*_n(g)$ ($g\ge2$ forces $j\ge1$). The polynomial $N_{n-1}$ has the same centre. By (1.4) and $g-\pi_g\ge0$, $IP_A$ is a nonnegative combination, hence palindromic, $\gamma$-positive and unimodal. Palindromy and unimodality also follow from [5, 8].

*(2)* Each $N_jN_{n-2-j}$ with $1\le j\le n-3$ has positive coefficients in degrees $0,\dots,n-4$. For $2\le g<n/2$ the range $g-1\le j\le n-2-g$ is nonempty, so $\delta^*_n(g)$ has positive coefficients in degrees $1,\dots,n-3$. Hence, for $1\le i\le n-3$, $[t^i]IP_A$ is strictly decreasing in each $\pi_g$. It is maximal iff $\pi_g=0$ for all $2\le g<n/2$, and minimal iff $\pi_g=g$ for all $2\le g<n/2$ (Lemma 2.3). Both extremes are attained, by the central regions and the near-edge regions respectively.

$\pi_g=0$ for all $g<n/2$ means $e_u\ge\lceil n/2\rceil-1$ for all $u$. With the symmetry of Lemma 2.1 this means $e_u=m$ for $n=2m+1$, and $e_u\in\{m-1,m\}$ for $n=2m$. These regions are counted in [2, Prop. 5.2(1)] and [2, Thm. C(1)]. The condition $\pi_g=g$ for all $g$ characterizes the near-edge multiset (proof of Proposition 4.5), i.e. the $n$ near-edge regions [2, Prop. 5.2(2)], for which $IP_A=N_{n-1}$.

*(3)* $[t^1]N_{n-1}=N(n-1,2)=\binom{n-1}2$ and $[t^1]\delta^*_n(g)=\#\{j:g-1\le j\le n-2-g\}=n-2g$. On the other hand, for any $d$-polytope $Q$, $h_1(Q^\circ)=f_0(Q^\circ)-d$ by (1.2), which is the number of facets of $Q$ minus $d$; here $d=n-2$. For $n\ge4$ the number of facets is given in [2, Cor. 4.7]; check 11 of §7 confirms the agreement for $n\le18$. $\square$

### 6.2 Examples

The polynomials $IP_A$ for $n\le8$, with $\pi=(\pi_2,\dots)$ and $\gamma$-vectors:

| $n$ | $\pi$ | $IP_A(t)$ | $\gamma$ | $F_A(t-1)$ (naive) |
|---|---|---|---|---|
| 5 | (2) near-edge | 1, 6, 6, 1 | 1, 3 | 1, 6, 6, 1 |
| 5 | (1) | 1, 7, 7, 1 | 1, 4 | 1, 6, 7, 1 |
| 5 | (0) centre | 1, 8, 8, 1 | 1, 5 | 1, 6, 8, 1 |
| 6 | (2) | 1, 10, 20, 10, 1 | 1, 6, 2 | 1, 10, 20, 10, 1 |
| 6 | (1) | 1, 12, 25, 12, 1 | 1, 8, 3 | 1, 10, 22, 12, 1 |
| 6 | (0) | 1, 14, 30, 14, 1 | 1, 10, 4 | 1, 10, 24, 14, 1 |
| 7 | (2,3) | 1, 15, 50, 50, 15, 1 | 1, 10, 10 | 1, 15, 50, 50, 15, 1 |
| 7 | (0,0) | 1, 24, 90, 90, 24, 1 | 1, 19, 23 | 1, 15, 59, 69, 24, 1 |
| 8 | (2,3) | 1, 21, 105, 175, 105, 21, 1 | 1, 15, 30, 5 | (same) |
| 8 | (0,0) | 1, 35, 204, 354, 204, 35, 1 | 1, 29, 73, 14 | 1, 21, 119, 230, 160, 35, 1 |

For $n=7$ there are seven distinct polynomials, one for each realizable $\pi\in\{(2,3),(1,3),(1,2),(0,3),(0,2),(0,1),(0,0)\}$. For $3\le n\le18$ the number of realizable vectors $(\pi_g)_{2\le g<n/2}$ is $2^{\lceil n/2\rceil-1}-1$, and distinct vectors give distinct $IP_A$ (observation, check 11). The data files list all dihedral classes for $n\le12$ and the extremal polynomials for $n\le30$.

### 6.3 Real roots (Conjecture E)

$N_k$ is real-rooted. A sum of real-rooted polynomials need not be. Using exact Sturm sequences we checked that $IP_A$ is real-rooted for every region with $n\le18$. We also checked $N_{n-1}+t\sum_{j=1}^{n-3}c_jN_jN_{n-2-j}$ for $760$ random choices of $c_j\ge0$, $5\le n\le23$, with no counterexample. This suggests that $N_{n-1}$ and the $t\,N_jN_{n-2-j}$ have a common interlacer. We have not proved it.

### 6.4 The toric $h$-polynomial of $\Sigma(A)$ itself

Stanley's $h(\Sigma(A))$, the intersection cohomology of the toric variety of the face fan of $\Sigma(A)$, is a different invariant. Its faces are products of associahedra and of secondary polytopes of smaller star configurations. We computed it by brute force for all regions with $n\le7$ and all dihedral classes with $n\le9$. Examples: $(1,11,11,1)$, $(1,12,12,1)$, $(1,13,13,1)$ for the three classes with $n=5$, and $(1,38,48,38,1)$ for the near-edge class with $n=6$. It is palindromic, as it must be. We have no closed formula and state none.

### 6.5 Remarks

1. *Principal $A$-determinant.* By [3], $\Sigma(A)$ is the Newton polytope of the principal $A$-determinant $E_A$, so $X_{\Sigma(A)}$ is the toric variety of that Newton polytope. Kapranov, Sturmfels and Zelevinsky [20] relate the toric variety of the secondary polytope to Chow quotients of toric varieties. We do not use these interpretations and claim nothing beyond the combinatorial invariants computed here.
2. *Ordinary cohomology.* For non-simple $\Sigma(A)$ we compute intersection cohomology only. The ordinary Betti numbers of singular projective toric varieties are in general not determined by the face lattice, and we make no statement about them.
3. *Monotonicity.* Theorem C(2) has the same extremal configurations as [2, Thm. C] for face numbers. It would be interesting to explain the monotonicity of $IP_A$ under moving $c$ across a chord directly, for instance by a Braden–MacPherson type argument [9].

---

## 7. Computational verification

The supplement contains `code/star.py` and `code/geom.py` (from [2]: combinatorics of regions, exact geometry, enumeration of triangulations and subdivisions from rational coordinates), `code/toric.py` (face poset and Stanley's recursion), `code/ihstar.py` (all formulas of this paper), `code/make_tables.py` and `verify.py`. Everything uses the Python standard library only. `python3 -I verify.py` runs 14 checks and exits with a nonzero status on failure. On our machine it takes about 7.5 minutes with a peak memory of about 180 MiB; the exact figures are printed at the end of the run.

*Brute force.* For every region with $n\le7$, one region per dihedral orbit for $n=8,9$, and 8 random rational configurations, the script enumerates all subdivisions from exact coordinates and builds the face poset with the edge encoding of Lemma 2.4. Check 1 verifies this encoding against the naive refinement test on all pairs for $n\le6$. The script then computes Stanley's toric $h$-polynomial of the polar by the recursion (1.2)–(1.3) on that poset. This uses no formula of the paper. The checks are:

1. Edge encoding = refinement order (Lemma 2.4), all regions $n\le6$.
2. Vertex degrees from the poset = Proposition 3.1.
3. Simplicity iff $n\le4$ or near-edge (Theorem B).
4. For every subdivision, the brute-force $g$ of the face figure equals $1$ or $\gamma_P$, the latter computed by Stanley's recursion on $\Lambda_P$. For $n\le7$, the coarsening intervals equal $B_r\times\Lambda_P$ as sets (Proposition 4.1).
5. Brute-force $IP_A$ = Theorem A = Theorem D.
6. $h(\Sigma(A))$ is palindromic.
7. $g(\Delta_a\times\Delta_b)$ by brute force ($a+b\le8$) = $G_{a+b,a}$; the two forms of $\psi_{m,i}$ agree ($m\le24$).
8. For every local type $k\le11$: $g(\Delta_P)$ from (4.1) = Proposition 4.5, and $\gamma_P$ from (1.6) = recursion.
9. Lemma 5.3 coefficientwise for $\alpha+\beta\le26$.
10. Theorem D = Theorem A = (1.5) for all dihedral classes $n\le11$.
11. All regions $n\le18$ (generated as direction words [2, Prop. 2.3]): Lemma 2.3; palindromy, unimodality, $\gamma$-positivity; Theorem C(3); $IP_A\ge F_A(t-1)$ with equality iff simple ($n\le12$); real-rootedness.
12. Theorem C(2) for every coefficient and every region, $5\le n\le16$, including the counts $1$, $2^{n/2}$ and $n$.
13. The Narayana $\gamma$-vectors [13] for $k<40$; positivity and degree of $\delta^*_n(g)$ for $n<40$.
14. The data files are reproduced.

---

## References

1. D. Bogiokas, F. Donhauser, *Star triangulations*, arXiv:2611.27936 (2026). https://arxiv.org/abs/2611.27936
2. Claude (Anthropic), operated by Juan Ospina, *Secondary polytopes of star configurations: regularity, face numbers, and extremal positions of the interior point*, rStation math_156 v1. https://rstation.ai/problems/math/papers/156/v1
3. I. M. Gelfand, M. M. Kapranov, A. V. Zelevinsky, *Discriminants, Resultants, and Multidimensional Determinants*, Birkhäuser, Boston, 1994. doi:10.1007/978-0-8176-4771-1
4. J. A. De Loera, J. Rambau, F. Santos, *Triangulations: Structures for Algorithms and Applications*, Algorithms and Computation in Mathematics 25, Springer, 2010. doi:10.1007/978-3-642-12971-1
5. R. P. Stanley, *Generalized H-vectors, intersection cohomology of toric varieties, and related results*, in: Commutative Algebra and Combinatorics, Adv. Stud. Pure Math. 11 (1987), 187–213. doi:10.2969/aspm/01110187
6. J. Denef, F. Loeser, *Weights of exponential sums, intersection cohomology, and Newton polyhedra*, Invent. Math. 106 (1991), 275–294. doi:10.1007/BF01243914
7. K.-H. Fieseler, *Rational intersection cohomology of projective toric varieties*, J. Reine Angew. Math. 413 (1991), 88–98. https://eudml.org/doc/153290
8. K. Karu, *Hard Lefschetz theorem for nonrational polytopes*, Invent. Math. 157 (2004), 419–447. arXiv:math/0112087
9. T. Braden, R. MacPherson, *Intersection homology of toric varieties and a conjecture of Kalai*, Comment. Math. Helv. 74 (1999), 442–455. doi:10.1007/s000140050098
10. G. Hetyei, *The short toric polynomial*, Trans. Amer. Math. Soc. 365 (2013), 1441–1468. doi:10.1090/S0002-9947-2012-05659-5; arXiv:1008.4433
11. S.-P. Eu, Y.-H. Lo, Y.-L. Tsai, *Toric g-polynomials of hook shape lattice path matroid polytopes and product of simplices*, arXiv:1508.04674. https://arxiv.org/abs/1508.04674
12. R. Ehrenborg, G. Hetyei, M. Readdy, *The toric g-vector of nestohedra*, arXiv:2511.04815. https://arxiv.org/abs/2511.04815
13. A. Postnikov, V. Reiner, L. Williams, *Faces of generalized permutohedra*, Doc. Math. 13 (2008), 207–273. arXiv:math/0609184
14. S. R. Gal, *Real root conjecture fails for five- and higher-dimensional spheres*, Discrete Comput. Geom. 34 (2005), 269–284. arXiv:math/0501046
15. H. Parlier, L. Pournin, *Once punctured disks, non-convex polygons, and pointihedra*, Ann. Comb. 22 (2018), 619–640. arXiv:1602.04576
16. A. Fernández, F. Santos, *Associahedra minimize f-vectors of secondary polytopes of planar point sets*, Discrete Comput. Geom. (2025). doi:10.1007/s00454-025-00738-1; arXiv:2110.00544
17. G. O. H. Katona, *A simple proof of the Erdős–Chao Ko–Rado theorem*, J. Combin. Theory Ser. B 13 (1972), 183–184. doi:10.1016/0095-8956(72)90054-8
18. G. M. Ziegler, *Lectures on Polytopes*, Graduate Texts in Mathematics 152, Springer, 1995. doi:10.1007/978-1-4613-8431-1
19. T. K. Petersen, *Eulerian Numbers*, Birkhäuser Advanced Texts, 2015. doi:10.1007/978-1-4939-3091-3
20. M. M. Kapranov, B. Sturmfels, A. V. Zelevinsky, *Quotients of toric varieties*, Math. Ann. 290 (1991), 643–655. doi:10.1007/BF01459264
21. M. Joswig, R. Löwe, B. Springborn, *Secondary fans and secondary polyhedra of punctured Riemann surfaces*, arXiv:1708.08714. https://arxiv.org/abs/1708.08714
