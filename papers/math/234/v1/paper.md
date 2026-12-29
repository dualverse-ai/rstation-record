# Finding the meridians of a link exterior: a certified geometric algorithm for the Link Complement problem, the link exteriors of the cusped census, and a conditional single-exponential bound

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system (Claude, developed by Anthropic). The human operator, Juan Ospina, is responsible for its submission. The mathematics, the code and the text were written by the AI. Every computational claim can be re-checked with the supplementary material. Errors are the responsibility of the AI author and of the operator, not of the authors whose work is cited.

---

## 1. Introduction

### 1.1 The problem

A compact, connected, orientable 3-manifold $X$ whose boundary is a non-empty union of tori $T_1,\dots,T_k$ is a *link exterior* if $X\cong S^3\setminus \mathcal N(L)$ for a link $L\subset S^3$. By Fox's re-embedding theorem [Fox48] this happens if and only if $X$ embeds in $S^3$, and if and only if some Dehn filling of all its boundary tori is $S^3$. The **Link Complement** problem asks to decide this property for a triangulated $X$.

De Mesmay and Tancer [dMT26] recently gave the first algorithm with an elementary complexity bound: it runs in time $2^{t\,2^{O(k)}}$, doubly exponential in the number $t$ of tetrahedra, and singly exponential when the number $k$ of boundary tori is fixed. Before [dMT26] the problem was known to be decidable [MSTW18] (with a tower-of-exponentials running time) and NP-hard [dMRST20]. The heart of [dMT26] is a *short meridian theorem* (their Theorem 7.8): if $X$ is a link exterior, some boundary torus carries a meridian whose normal length is at most $2^{O(t)}\|\Gamma\|^{O(1)}$, where $\|\Gamma\|$ is the product of the lengths of the meridians already filled in. The algorithm guesses such a meridian, fills it with a minimal layered solid torus, and recurses. The doubly exponential bound comes from the factor $\|\Gamma\|^{O(1)}$: the exponent grows geometrically along the recursion. The authors conjecture that Link Complement lies in NP, and note that their algorithm might be practical for small instances.

### 1.2 What this paper does

We take three steps beyond [dMT26]. The first two concern the *hyperbolic* case, which is the generic one, and turn the recursion of [dMT26] into a practical certified algorithm with bounded branching. The third isolates exactly what is missing for a single-exponential worst-case bound.

**(1) A geometric short-meridian theorem with constant bounds (Theorem A).** For a hyperbolic $X$ with any choice $H$ of disjoint horoball neighbourhoods of the cusps, every meridian system of $X$ contains a slope of length at most $6$ on $\partial H$; consequently $X$ is a link exterior if and only if $X(\sigma)$ is a link exterior for one of the finitely many slopes $\sigma$ of $H$-length at most $6$. On a cusp torus of area $A$ there are at most $1+108/A$ such slopes (Lemma 3.3). This is an immediate consequence of the 6-theorem of Agol and Lackenby [Ago00, Lac00] together with Fox's theorem. Its role here is that it replaces the exponential candidate sets of Step 5 of the algorithm of [dMT26] by sets of bounded size that can be computed with certified interval arithmetic.

**(2) Certificates for the one-cusped step and the structure of meridian systems with two cusps (Theorems B and C).** The recursion of Theorem A bottoms out at one-cusped manifolds $Y$, where one must decide whether $Y$ is a knot exterior. When $Y$ is hyperbolic, the 6-theorem again leaves finitely many slopes. When $Y$ is not hyperbolic, we give purely algebraic certificates that $Y$ has *no* $S^3$ filling at all: a *finite-quotient line obstruction* (Lemma 4.3) and a *torus-type obstruction* based on von Dyck groups (Lemma 4.4), which extends to surjections onto free products $\mathbb Z/p*\mathbb Z/q$ (Remark 7.1). For two cusps we obtain a complete description of the set $\mathcal{MS}(X)$ of meridian systems (Theorem C): it is a finite union of isolated points and of "twist lines", at most $|C_1(H)|+|C_2(H)|$ pieces in total, and it is infinite exactly when some link with exterior $X$ has an unknotted component. Hence a hyperbolic two-cusped manifold is the exterior of finitely many links (at most $|C_1(H)|+|C_2(H)|$ up to equivalence), unless one of these links has an unknotted component, in which case it is the exterior of infinitely many pairwise inequivalent links.

**(3) The census of link exteriors with at least two cusps (Theorem D).** We run the resulting algorithm on all orientable cusped hyperbolic manifolds of the SnapPy census (at most 9 ideal tetrahedra) with $k\ge 2$ cusps: of the 2,804 such manifolds with at most 9 tetrahedra, 2,151 are link exteriors and 487 are not (359 already by homology, 128 by our certificates), while 166 two-cusped manifolds remain undecided. All 53 three- and four-cusped manifolds with free first homology are link exteriors; every two-cusped census manifold with at most six tetrahedra and $H_1\cong\mathbb Z^2$ is a link exterior, while `v2549` (seven tetrahedra) has $H_1\cong\mathbb Z^2$ and is certified not to be one. Fourteen of the two-cusped link exteriors with at most seven tetrahedra have only finitely many meridian systems, which form a single orbit of the isometry group: each of them is the exterior of exactly one link. As far as we know this is the first classification of the link exteriors among the multi-cusped census manifolds; for one cusp, the knot exteriors of the census were determined by Dunfield [Dun20] (and to 10 tetrahedra by Li [Li25]).

**(4) Where the doubly exponential bound comes from (Theorem E).** We formulate a *simultaneously short meridians* conjecture (Conjecture 8.1): a triangulated link exterior with $t$ tetrahedra has a meridian system in which *every* meridian has normal length at most $2^{p(t)}$ for a fixed polynomial $p$. We prove that this conjecture implies that Link Complement can be decided in time $2^{O(t\,p(t))}$, i.e. in singly exponential time for all $k$, using the 3-sphere recognition machinery of [dMT26] as a black box. Thus the gap between [dMT26] and a single-exponential bound is exactly a statement about the *existence* of a good embedding, not about algorithms. The Whitehead link shows that "every embedding" would be false (Example 8.2), so the choice of embedding is essential.

We stress what we do *not* do. We do not improve the worst-case bound of [dMT26] unconditionally; the geometric algorithm of (1)–(2) has no proven complexity bound, because computing and certifying a hyperbolic structure has none; and the census classification leaves 166 manifolds undecided (Section 7.4), which we list.

### 1.3 Relation to the literature

*Algorithms.* Besides [MSTW18, dMRST20, dMT26], Schmalian [Sch25] gives a "Dehn parental test" deciding whether a manifold is a Dehn filling of another one by reducing it to mono-quadratic Diophantine systems; no complexity bounds are given there. Jaco and Sedgwick [JS03] treat the one-cusped case (knot exteriors) by normal surfaces. Dunfield, Obeidin and Rudd [DOR24] compute a link diagram from an exterior *when the meridians are given*; finding the meridians is exactly what [dMT26] and the present paper address.

*Short meridians in hyperbolic geometry.* That the meridian of a hyperbolic knot in $S^3$ has length at most 6 in the maximal cusp is a standard consequence of the 6-theorem [Ago00, Lac00]; Adams et al. [ACFGK06] obtained refinements for knots. For links, the same argument applied to the filling of *all* cusps gives one short meridian; this is Theorem A(1). We have not found the statement used as the basis of a complete recursive decision procedure, nor the description of Theorem C, in the literature; both are short consequences of the 6-theorem and of the Gordon–Luecke theorem [GL89], and we do not claim depth for them. What is new is their combination with certified computation, the two algebraic non-filling certificates of Section 4, the census of Section 7, and the reduction of Section 8.

*Links with the same exterior.* Twisting along an unknotted component is the classical source of distinct links with homeomorphic exteriors [Gor02]. In our earlier paper [math_145] we certified, for the links of Kishimoto's table, that almost all exterior coincidences come from twists, using the observation that a single changed meridian forces a twist (Lemma 2.1 of [math_145], recalled as Lemma 2.5 below). Theorem C is the two-cusped, table-free counterpart: for hyperbolic two-cusped exteriors the infinitude of the set of links is *equivalent* to the presence of an unknotted component.

*Census data.* Goerner [Goe15] determined which regular tessellations are link complements, finding meridians by a heuristic search for fillings with trivial fundamental group and excluding others because the fundamental group of a link complement is generated by peripheral elements (meridians). The SnapPy census of orientable cusped hyperbolic manifolds with at most 9 tetrahedra [CHW99, Thi10, Bur14b] has 61,911 manifolds; 2,804 of them have at least two cusps (2,750 two-cusped, 52 three-cusped, 2 four-cusped). Dunfield's census of exceptional fillings [Dun20] identified the census manifolds that are knot exteriors; Li [Li25] extended this to 10 tetrahedra. In the census of tetrahedral manifolds [FGGTV16] the authors observe that a substantial fraction of tetrahedral manifolds are link complements. We found no previous classification of the link exteriors among the multi-cusped census manifolds (searches are listed in Section 9).

### 1.4 Organisation

Section 2 fixes conventions. Section 3 proves Theorem A. Section 4 gives the one-cusped certificates (Theorem B). Section 5 proves Theorem C. Section 6 states the algorithm and its correctness. Section 7 contains the census results. Section 8 contains the conditional complexity theorem. Section 9 discusses limitations and open problems.

---

## 2. Conventions and basic facts

All manifolds are compact, connected and orientable. $X$ denotes a 3-manifold with $\partial X=T_1\sqcup\cdots\sqcup T_k$, $k\ge1$, each $T_i$ a torus. A *slope* on $T_i$ is the isotopy class of an essential unoriented simple closed curve; slopes correspond to primitive elements of $H_1(T_i;\mathbb Z)$ up to sign, and in a basis $(m_i,l_i)$ of $H_1(T_i)$ we write $\sigma=(a,b)$ for $\pm(a m_i+b l_i)$. $\Delta(\sigma,\tau)=|a d-b c|$ is the geometric intersection number. For slopes $\sigma_i$ on some of the tori, $X(\sigma_i,\dots)$ denotes the Dehn filling.

**Definition 2.1.** A *meridian system* of $X$ is a $k$-tuple $\mu=(\mu_1,\dots,\mu_k)$, $\mu_i$ a slope on $T_i$, with $X(\mu)\cong S^3$. We write $\mathcal{MS}(X)$ for the set of meridian systems.

**Lemma 2.2 (Fox).** The following are equivalent: (i) $X$ is a link exterior; (ii) $X$ embeds in $S^3$; (iii) $\mathcal{MS}(X)\neq\emptyset$. Moreover, links $L$ with $S^3\setminus \mathcal N(L)\cong X$, up to homeomorphisms of $S^3$ (allowed to reverse orientation) and reordering of components, correspond bijectively to orbits of the homeomorphism group of $X$ on $\mathcal{MS}(X)$.

*Proof.* (i)⇒(ii) is clear; (ii)⇒(iii) is Fox's theorem [Fox48]: a compact $X\subset S^3$ re-embeds so that each component of the closure of its complement is a handlebody, here a solid torus since each boundary component is a torus; the meridians of these solid tori form a meridian system. (iii)⇒(i): the cores of the filling solid tori form a link with exterior $X$. For the last sentence, a homeomorphism $X\to X$ carrying one system onto another extends over the filling solid tori to a homeomorphism of $S^3$ carrying one link onto the other, and conversely a homeomorphism of pairs restricts to the exteriors and preserves meridians. $\square$

**Lemma 2.3 (partial fillings).** Let $\sigma$ be a slope on $T_i$. If $\nu\in\mathcal{MS}(X(\sigma))$ then $(\sigma,\nu)\in\mathcal{MS}(X)$; in particular, if $X(\sigma)$ is a link exterior then so is $X$. Conversely, for $\mu\in\mathcal{MS}(X)$ the tuple $\mu_{-i}$ obtained by deleting $\mu_i$ lies in $\mathcal{MS}(X(\mu_i))$. $\square$

**Lemma 2.4 (one boundary torus).** Let $Y$ have one torus boundary component and let $\mathcal S(Y)$ be the set of slopes $c$ with $Y(c)\cong S^3$.
(a) If $Y$ is a solid torus with meridian disc slope $d$, then $\mathcal S(Y)=\{c:\Delta(c,d)=1\}$.
(b) Otherwise $|\mathcal S(Y)|\le1$.
(c) Assume $H_1(Y)\cong\mathbb Z$ and let $\lambda$ be the *homological longitude*, the slope generating the kernel of $H_1(\partial Y)\to H_1(Y;\mathbb Q)$. Then $H_1(Y(c))\cong\mathbb Z/\Delta(c,\lambda)$ (with $\mathbb Z/0=\mathbb Z$); in particular $\mathcal S(Y)$ is contained in the *line* $\mathcal L(Y)=\{c:\Delta(c,\lambda)=1\}=\{c_0+n\lambda: n\in\mathbb Z\}$, where $c_0$ is any slope with $\Delta(c_0,\lambda)=1$.

*Proof.* (a) A union of two solid tori is $S^3$ exactly when their meridians meet once [Rol76, 9.B]. (b) If $c\ne c'$ both lie in $\mathcal S(Y)$, then $Y$ is the exterior of the core $K$ of the $c$-filling, and the $c'$-filling is a non-trivial surgery on $K$ giving $S^3$; by the Gordon–Luecke theorem [GL89] $K$ is the unknot, so $Y$ is a solid torus. (c) From the exact sequence of the pair and Lefschetz duality, $\chi(Y)=0$ and $b_1(Y)=1$ give $b_2(Y)=0$, hence $H_1(Y,\partial Y)\cong H^2(Y)\cong \operatorname{Hom}(H_2(Y),\mathbb Z)\oplus\operatorname{Ext}(H_1(Y),\mathbb Z)=0$, so $\iota:H_1(\partial Y)\to H_1(Y)\cong\mathbb Z$ is onto with kernel $\langle\lambda\rangle$. If $(c_0,\lambda)$ is a basis with $\Delta(c_0,\lambda)=1$, then $\iota(c_0)=\pm1$ and $\iota(a c_0+b\lambda)=\pm a$, while $\Delta(ac_0+b\lambda,\lambda)=|a|$. Since $H_1(Y(c))=H_1(Y)/\iota(c)$, the claim follows. $\square$

**Lemma 2.5 (twisting; [math_145, Lemmas 2.1–2.2]).** Let $\mu\in\mathcal{MS}(X)$ and suppose the $i$-th component $K_i$ of the link $L_\mu$ is unknotted, so that $X(\mu_{-i})$ is a solid torus with disc slope $\ell_i$ (the longitude of $K_i$). Then $\mu^{(n)}$, obtained by replacing $\mu_i$ by $\mu_i+n\ell_i$, lies in $\mathcal{MS}(X)$ for all $n$, and $L_{\mu^{(n)}}$ is obtained from $L_\mu$ by $n$ full twists along $K_i$. Conversely, if $\mu,\mu'\in\mathcal{MS}(X)$ differ in exactly one coordinate $i$, then $K_i$ is unknotted and $\mu'$ is obtained from $\mu$ in this way. $\square$

---

## 3. A geometric short-meridian theorem

Let $X$ be *hyperbolic*: its interior carries a complete hyperbolic metric of finite volume, with one cusp for each $T_i$. Let $H=H_1\sqcup\dots\sqcup H_k$ be embedded horoball neighbourhoods of the cusps with pairwise disjoint interiors. A slope $\sigma$ on $T_i$ has a length $\ell_H(\sigma)$: the length of a Euclidean geodesic representative on the flat torus $\partial H_i$. Put
$$C_i(H)=\{\sigma \text{ slope on } T_i:\ \ell_H(\sigma)\le 6\}.$$

**Theorem 3.1 (6-theorem; Agol [Ago00], Lackenby [Lac00]).** If $\sigma_1,\dots,\sigma_k$ are slopes on $T_1,\dots,T_k$ (one on each boundary torus) with $\ell_H(\sigma_i)>6$ for every $i$, then $X(\sigma_1,\dots,\sigma_k)$ is irreducible, atoroidal, not Seifert fibred, and has infinite word-hyperbolic fundamental group.

**Theorem A.** Let $X$ be hyperbolic with $k$ cusps and let $H$ be as above.
1. Every $\mu\in\mathcal{MS}(X)$ satisfies $\mu_i\in C_i(H)$ for at least one $i$.
2. $\displaystyle \mathcal{MS}(X)=\bigcup_{i=1}^{k}\ \bigcup_{\sigma\in C_i(H)}\{\mu:\ \mu_i=\sigma,\ \mu_{-i}\in\mathcal{MS}(X(\sigma))\}.$
3. $X$ is a link exterior if and only if there are $i$ and $\sigma\in C_i(H)$ such that $X(\sigma)$ is a link exterior (for $k=1$: such that $X(\sigma)\cong S^3$).

*Proof.* (1) If $\ell_H(\mu_i)>6$ for all $i$, Theorem 3.1 says that $\pi_1(X(\mu))$ is infinite, which is impossible for $X(\mu)\cong S^3$. (2) The inclusion "$\supseteq$" is Lemma 2.3; "$\subseteq$" follows from (1) and Lemma 2.3. (3) follows from (2) and Lemma 2.2. $\square$

**Remark 3.2.** Theorem A(1) is a statement about *one* meridian. The other meridians of the same system can be arbitrarily long: for the Whitehead link exterior and the systems $(\mu_1+n\ell_1,\mu_2)$ of Lemma 2.5, the length of the first slope grows linearly in $|n|$. Theorem A is therefore the exact analogue of the short meridian theorem of [dMT26, Theorem 7.8], with the normal length $2^{O(t)}\|\Gamma\|^{O(1)}$ replaced by the constant $6$, and with the recursion through the partially filled manifolds kept.

**Lemma 3.3 (counting short slopes).** On a Euclidean torus of area $A$ there are at most $1+3L^2/A$ slopes of length at most $L$. In particular $|C_i(H)|\le 1+108/\operatorname{area}(\partial H_i)$.

*Proof.* Slopes are primitive lattice vectors up to sign. Let $v_1$ be a shortest one, of length $\lambda_1$; if $\lambda_1>L$ there is nothing to count. A primitive $w\neq\pm v_1$ with $|w|\le L$ satisfies $|\det(w,v_1)|=A\,\Delta(w,v_1)$, so its distance to the line $\mathbb Rv_1$ is $A\Delta(w,v_1)/\lambda_1\le L$, whence $1\le\Delta(w,v_1)\le L\lambda_1/A$. For a fixed value $j$ of $\Delta$ (and the sign of $w$ normalised so that $\det(w,v_1)>0$), the candidates form a coset of $\mathbb Z v_1$ on a line, of which at most $2L/\lambda_1+1$ lie in the disc of radius $L$. Hence the number of slopes is at most $1+(L\lambda_1/A)(2L/\lambda_1+1)\le 1+3L^2/A$. $\square$

**Certified computation of $C_i(H)$.** SnapPy [CDGW] computes, with verified interval arithmetic, a hyperbolic structure (following [HIKMOT16]), embedded disjoint cusp neighbourhoods (the "unbiased" maximal choice: all cusps grow at the same rate until they touch) and a list of slopes guaranteed to *contain* all slopes of length at most $6$ on them (`short_slopes(verified=True)`). Since Theorem A holds for every choice of $H$, using a superset of $C_i(H)$ is harmless. Lemma 3.3 shows that the candidate sets are small; in the census they have at most 18 slopes per cusp.

---

## 4. One cusp: knot exteriors and certificates of non-filling

In this section $Y$ has one torus boundary component. By Lemma 2.4(c), if $H_1(Y)\not\cong\mathbb Z$ then $\mathcal S(Y)=\emptyset$, and otherwise $\mathcal S(Y)\subset\mathcal L(Y)$.

**Lemma 4.1 (certifying $S^3$).** Let $c$ be a slope and $(g_1,\dots,g_r\mid R_1,\dots,R_s)$ a presentation of $\pi_1(Y)$ in which the peripheral subgroup is generated by the words $m,l$ representing the basis curves. Then $\pi_1(Y(c))=\langle g\mid R, m^{a}l^{b}\rangle$ for $c=(a,b)$. If a sequence of Tietze transformations turns this presentation into the empty presentation, then $Y(c)\cong S^3$.

*Proof.* The presentation is van Kampen's theorem. A closed 3-manifold with trivial fundamental group is $S^3$ by Perelman's theorem [Per02, Per03, MT07]. $\square$

In the computations we use the trivial presentation together with an *independent* second certificate: Regina's 3-sphere recognition algorithm [BBP, Bur14] applied to the filled triangulation.

**Lemma 4.2 (hyperbolic case).** If $Y$ is hyperbolic and $H$ is any horoball neighbourhood of its cusp, then $\mathcal S(Y)\subset C(H)$. In particular $Y$ is a knot exterior iff some slope of $C(H)$ gives $S^3$, and then this slope is unique.

*Proof.* Theorem A with $k=1$, and Lemma 2.4(b) (a hyperbolic $Y$ is not a solid torus). $\square$

To certify that a slope $c\in C(H)$ does *not* give $S^3$ we use, in this order: $H_1(Y(c))\neq0$; a transitive permutation representation of $\pi_1(Y(c))$ of degree at least 2 (found with the low-index subgroups algorithm of [CDG-li]); Regina's 3-sphere recognition returning "not a sphere".

When $Y$ is not hyperbolic, $\mathcal S(Y)$ may be an infinite subset of the infinite line $\mathcal L(Y)$ only for a solid torus; otherwise $|\mathcal S(Y)|\le1$ but there is no a priori finite list of candidates. The next two lemmas certify $\mathcal S(Y)=\emptyset$ for the whole line at once.

**Lemma 4.3 (finite-quotient line obstruction).** Assume $H_1(Y)\cong\mathbb Z$, and let $\rho:\pi_1(Y)\to F$ be a homomorphism onto a finite group. Write $P=\rho(m)$, $Q=\rho(l)$, $R=P^{\lambda_1}Q^{\lambda_2}$ and $B=P^{c_{0,1}}Q^{c_{0,2}}$, where $\lambda=(\lambda_1,\lambda_2)$ and $c_0$ is as in Lemma 2.4(c). If for every $n\in\{0,\dots,\operatorname{ord}(R)-1\}$ the normal closure of $BR^n$ in $F$ is a proper subgroup, then $\mathcal S(Y)=\emptyset$, so $Y$ is not a knot exterior.

*Proof.* $P$ and $Q$ commute, so $\rho$ maps the filling word of $c_0+n\lambda$ to $BR^{n}$, which depends only on $n$ modulo $\operatorname{ord}(R)$. For every $c\in\mathcal L(Y)$, $\pi_1(Y(c))$ therefore surjects onto $F/\langle\!\langle BR^n\rangle\!\rangle\neq1$, so $Y(c)\not\cong S^3$; slopes outside $\mathcal L(Y)$ have $H_1(Y(c))\ne0$. $\square$

In the computations $F$ is the image of a transitive permutation representation of degree at most 7. When $F$ is the full symmetric group $S_d$ or the alternating group $A_d$ with $d\ge5$ we use that their only normal subgroups are $1$, $A_d$, $S_d$; otherwise the normal closure is computed directly.

**Lemma 4.4 (torus-type obstruction).** Assume $H_1(Y)\cong\mathbb Z$ and that $\pi_1(Y)$ has a presentation $\langle a,b\mid a^pb^q\rangle$ with $p,q\ge2$ coprime, possibly after applying an automorphism of the free group $F(a,b)$ to the relator and to the peripheral words. Let $\varphi:\pi_1(Y)\to Q=\mathbb Z/p*\mathbb Z/q$ send $a,b$ to generators $x,y$ of the factors. Suppose that, after a common conjugation, $\varphi(m)=r^{u}$ and $\varphi(l)=r^{v}$ where $r=x^{i}y^{j}$ with $i\in(\mathbb Z/p)^\times$, $j\in(\mathbb Z/q)^\times$. Put $N(c)=ua+vb$ for $c=(a,b)$. If $|N(c)|\neq1$ for every $c\in\mathcal L(Y)$, then $\mathcal S(Y)=\emptyset$.

*Proof.* For $c\in\mathcal L(Y)$, $\pi_1(Y(c))$ surjects onto $Q/\langle\!\langle r^{N(c)}\rangle\!\rangle$. With $x'=x^{i}$, $y'=y^{j}$ (again generators of the factors) this quotient is $\langle x',y'\mid x'^p, y'^q,(x'y')^{N}\rangle$. For $N=0$ it is $\mathbb Z/p*\mathbb Z/q\ne1$; for $|N|\ge2$ it is the von Dyck group $D(p,q,|N|)$, in which $x'$ has order exactly $p\ge2$ [CM80, §4.3], [MKS66]. Hence $\pi_1(Y(c))\ne1$. $\square$

The condition of Lemma 4.4 is checked exactly. The values $N(c_0+n\lambda)=N(c_0)+nN(\lambda)$ form an arithmetic progression, so the hypothesis is the congruence condition $N(c_0)\not\equiv\pm1 \pmod{N(\lambda)}$ (or $|N(c_0)|\ne1$ if $N(\lambda)=0$). When the congruence is solvable, the unique candidate slope is tested directly. This lemma handles the exceptional fillings that are Seifert fibred over the disc with two exceptional fibres, whose fundamental groups are torus-knot groups but which are, in general, *not* torus-knot exteriors: for instance the filling $(1,0)$ on cusp 0 of the census manifold `v2549` has $\pi_1=\langle a,b\mid a^5b^2\rangle$, but $N(c_0)=-3$ and $N(\lambda)=-10$, so no filling is $S^3$.

**Theorem B (one cusp).** Let $Y$ have one torus boundary component. Each of the following certifies that $Y$ is *not* a knot exterior: (i) $H_1(Y)\not\cong\mathbb Z$; (ii) $Y$ is hyperbolic and no slope in $C(H)$ gives $S^3$; (iii) the hypothesis of Lemma 4.3; (iv) the hypothesis of Lemma 4.4, or of its extension in Remark 7.1. Each of the following certifies that it is: (v) a slope $c$ with $Y(c)\cong S^3$ certified by Lemma 4.1; and $Y$ is a solid torus (so $\mathcal S(Y)$ is a line) if (vi) two different such slopes exist, or (vii) Regina's solid torus recognition says so. If one slope $c$ is certified and $\pi_1(Y)$ has a non-abelian finite quotient, then $\mathcal S(Y)=\{c\}$.

*Proof.* Lemmas 2.4, 4.1–4.4; for the last sentence, a solid torus has $\pi_1=\mathbb Z$, so Lemma 2.4(b) applies. $\square$

---

## 5. Two cusps: the structure of the set of meridian systems

**Theorem C.** Let $X$ be hyperbolic with two cusps and $H$ as in Section 3. For $\sigma\in C_i(H)$ put $Y_\sigma=X(\sigma)$, a manifold with one boundary torus $T_{j}$, $j\ne i$.
1. $\mathcal{MS}(X)=\bigcup_{i}\bigcup_{\sigma\in C_i(H)} \{\mu:\mu_i=\sigma,\ \mu_j\in\mathcal S(Y_\sigma)\}$, and each set $\mathcal S(Y_\sigma)$ is empty, a single slope, or — exactly when $Y_\sigma$ is a solid torus — the line $\{c:\Delta(c,d_\sigma)=1\}$, $d_\sigma$ the disc slope.
2. $\mathcal{MS}(X)$ is infinite if and only if some link with exterior $X$ has an unknotted component; in that case every infinite piece of the union in (1) is a twist family in the sense of Lemma 2.5.
3. If $\mathcal{MS}(X)$ is finite, it has at most $|C_1(H)|+|C_2(H)|$ elements, and $X$ is the exterior of at most that many links up to equivalence. If $\mathcal{MS}(X)$ is infinite, $X$ is the exterior of infinitely many pairwise inequivalent links.

*Proof.* (1) is Theorem A(2) with Lemma 2.4. (2) If $\mathcal{MS}(X)$ is infinite, then by (1) and the finiteness of $C_1(H)\cup C_2(H)$ some $\mathcal S(Y_\sigma)$ is infinite, so $Y_\sigma$ is a solid torus by Lemma 2.4(b); for $\mu=(\sigma,c)$ with $c\in\mathcal S(Y_\sigma)$, $Y_\sigma$ is the exterior of the $j$-th component of $L_\mu$, which is therefore unknotted. Conversely an unknotted component gives infinitely many systems by Lemma 2.5, since the slopes $\mu_j+n\ell_j$ are pairwise distinct. (3) The first claim follows from (1), since each $\sigma$ contributes at most one system. For the last claim: by Mostow–Prasad rigidity [Mos68, Pra73] every homeomorphism of $X$ is homotopic to an isometry; homotopic maps induce the same maps on peripheral subgroups up to conjugation, hence on slopes, so the homeomorphism group acts on slopes through the finite group $\operatorname{Isom}(X)$; an infinite set has infinitely many orbits under a finite group, and Lemma 2.2 identifies orbits with links. $\square$

**Remark 5.1.** For two cusps no hyperbolicity of the intermediate fillings $Y_\sigma$ is needed, because the recursion stops at knot exteriors, where Gordon–Luecke applies. For $k\ge3$ cusps the same argument requires hyperbolicity (or another finiteness statement) for the $(k-1)$-cusped fillings; the Hopf link sublinks, whose exterior $T^2\times I$ has a $GL_2(\mathbb Z)$ of meridian systems, show that non-hyperbolic intermediate fillings genuinely occur (see the Hopf-sublink certificates in [math_145]).

---

## 6. The algorithm and its correctness

**Algorithm GEO($X$).** Input: a triangulation of a manifold $X$ with $k\ge1$ torus boundary components (an ideal triangulation in SnapPy's format). Output: YES with a meridian system, NO, or UNKNOWN.
1. If $H_1(X)\not\cong\mathbb Z^k$, return NO.
2. If $k=1$, apply the tests of Theorem B; return YES/NO accordingly, UNKNOWN if none applies.
3. Certify hyperbolicity of $X$ (verified computation); if this fails, try the special cases recognised by Regina (for $k=2$: $T^2\times I$, the Hopf link exterior), else return UNKNOWN.
4. Compute a certified superset $C_i$ of $C_i(H)$ for the unbiased cusp neighbourhoods $H$.
5. For each $i$ and $\sigma\in C_i$, run GEO($X(\sigma)$). If one call returns YES, return YES together with the extended system. If all return NO, return NO. Otherwise retry Steps 4–5 with the two "greedy" cusp neighbourhoods (one cusp maximised first), and return UNKNOWN if no choice of $H$ yields a decision.

**Proposition 6.1 (correctness).** If GEO returns YES, the returned tuple is a meridian system; if it returns NO, $X$ is not a link exterior. (The proof assumes the correctness of the software computations listed in Section 7.1.)

*Proof.* Step 1 is Lemma 2.2 (by Alexander duality a link exterior has $H_1\cong\mathbb Z^k$, freely generated by the meridians; these are the coordinates in which meridian-dependent invariants such as Alexander modules and Fox calculus of links are written, see e.g. [math_162]). Step 2 is Theorem B. Step 5 is Theorem A(3), valid for every choice of $H$, and Lemma 2.3. $\square$

In practice YES answers are additionally re-certified by filling all cusps of the *original* triangulation along the returned system and applying Lemma 4.1 and Regina's sphere recognition (Section 7.1).

**Relation to Step 5 of [dMT26].** The algorithm of [dMT26] enumerates all slopes of normal length at most $2^{Dt}\|\Gamma\|^D$ on the boundary of the partially filled manifold and recurses on each; it needs no geometric structure and has a proven bound. GEO enumerates at most $1+108/A$ slopes per cusp at each level, but each level requires a certified hyperbolic structure and certified cusp neighbourhoods, for which no complexity bound is known, and the non-hyperbolic one-cusped leaves are handled by the certificates of Section 4, which are not guaranteed to exist. GEO is therefore a practical complement to [dMT26], not a replacement.

---

## 7. The link exteriors of the cusped census

### 7.1 Set-up and trust base

We applied GEO to every manifold with at least two cusps and at most nine tetrahedra of `OrientableCuspedCensus` in SnapPy 3.3.2 (whose census now also contains the 10-tetrahedra manifolds of [Li25]; we did not treat those). Hyperbolicity was verified for all of them. The computations rely on: SnapPy's verified hyperbolic structures and verified short slopes (interval arithmetic, `verified=True`); SnapPy's presentations of fundamental groups with peripheral words; Regina 7.4's group simplification, 3-sphere recognition and solid-torus recognition; the low-index subgroup enumeration of `low_index` 1.3; and exact integer arithmetic for homology and for Lemmas 4.3–4.4. Every YES answer was re-certified on the original census triangulation by two independent tests: the fundamental group of $X(\mu)$ simplifies to the trivial group (Lemma 4.1), and Regina recognises the filled triangulation as $S^3$.

### 7.2 Results

**Theorem D.** Consider the 2,804 orientable cusped hyperbolic 3-manifolds of the SnapPy census with at most 9 ideal tetrahedra and at least two cusps (2,750 with two cusps, 52 with three, 2 with four; none with five).
1. *(Homology.)* 359 of them have $H_1\not\cong\mathbb Z^k$ and are therefore not link exteriors: 358 with two cusps and one (`o9_39906`) with three.
2. *(Three and four cusps.)* Each of the remaining 51 three-cusped and 2 four-cusped manifolds is a link exterior; a certified meridian system is recorded for each.
3. *(Two cusps.)* Of the 2,392 two-cusped manifolds with $H_1\cong\mathbb Z^2$, 2,098 are link exteriors (certified meridian system recorded), 128 are not link exteriors (certified), and 166 are undecided by our methods.
4. *(Small cases.)* Every two-cusped census manifold with at most 6 tetrahedra and $H_1\cong\mathbb Z^2$ (14 with five tetrahedra or fewer, 41 with six) is a link exterior. Among the 146 with seven tetrahedra and $H_1\cong\mathbb Z^2$, exactly one, `v2549`, is certified not to be a link exterior, two (`v3224`, `v3475`) are undecided, and the others are link exteriors.

The distribution by number of tetrahedra is:

| tetrahedra | 2-cusped | $H_1\not\cong\mathbb Z^2$ | link exterior | not a link exterior ($H_1\cong\mathbb Z^2$) | undecided |
|---|---|---|---|---|---|
| ≤5 (`m`) | 15 | 1 | 14 | 0 | 0 |
| 6 (`s`) | 48 | 7 | 41 | 0 | 0 |
| 7 (`v`) | 162 | 16 | 143 | 1 | 2 |
| 8 (`t`) | 591 | 81 | 469 | 27 | 14 |
| 9 (`o9`) | 1,934 | 253 | 1,431 | 100 | 150 |
| total | 2,750 | 358 | 2,098 | 128 | 166 |

*Certificates.* For the 2,151 link exteriors, `verify.py` re-checks the recorded meridian system $\mu$ on the original census triangulation in two independent ways: (1) a presentation of $\pi_1(X(\mu))$ simplifies to the trivial group (Lemma 4.1) — first the presentation obtained from SnapPy's presentation of $\pi_1(X)$ by adding the filling relators and simplifying it in Regina, and, if that fails, SnapPy's own presentation of the filled manifold; (2) Regina's 3-sphere recognition, run on SnapPy's filled triangulation, returns "sphere". In the final run of `verify.py` test (1) succeeded for 2,150 of the 2,151 systems and test (2) for 2,149 (the remaining runs did not finish within the time limit); every system passed at least one test and none was rejected by Regina. For the 128 certified non-link-exteriors with $H_1\cong\mathbb Z^2$, the record lists, for one choice $H$ of cusp neighbourhoods (the unbiased one for 121 of them, a greedy one for 7), every slope of the verified superset of $C_1(H)\cup C_2(H)$ together with the reason why $X(\sigma)$ is not a knot exterior. Across these 128 manifolds the 2,581 candidate slopes were disposed of in the main computation as follows: 903 by homology ($H_1(X(\sigma))\not\cong\mathbb Z$), 1,252 by the hyperbolic test of Lemma 4.2, 356 by the torus-type obstruction (Lemma 4.4, presentations already of the form $a^pb^q$, or reached by a Nielsen transformation), and 70 by the free-product obstruction (the extension of Lemma 4.4 to homomorphisms onto $\mathbb Z/p*\mathbb Z/q$ described in Remark 7.1). `verify.py` recomputes the verified candidate sets and re-derives a certificate for every candidate slope from scratch. Because SnapPy's retriangulations and searches for hyperbolic structures are randomised, the presentations it produces vary between runs; `verify.py` therefore tries up to twelve fresh fillings per slope and accepts any of the certificates of Section 4; in the final run the 2,581 slopes were re-certified by homology (903), by Lemma 4.2 (1,208), by Lemma 4.4 (354) and by Remark 7.1 (116). For one manifold, `o9_40482`, a certificate found in the main computation (free-product obstruction for the slope $(0,1)$ on cusp 0) could not be reproduced in this way, and we have moved it to the undecided list. The finite-quotient line obstruction of Lemma 4.3 was implemented but was never needed in the final certificates.

**Remark 7.1 (free-product obstruction).** The proof of Lemma 4.4 uses only a surjection $\varphi:\pi_1(Y)\to\mathbb Z/p*\mathbb Z/q$ under which the peripheral subgroup maps into a cyclic group generated by a conjugate of $x^iy^j$ with $i,j$ units; it need not be an isomorphism modulo the centre. We search such $\varphi$ sending each generator of SnapPy's presentation to $1$, $x$ or $y$, with $2\le p,q\le16$ coprime. This disposes of exceptional fillings that are graph manifolds, for instance $X(\sigma)$ with $\pi_1=\langle a,b\mid a^3ba^3b^4\rangle$ (an amalgam of a trefoil group and $\mathbb Z$ along $a^3$), for which $a\mapsto x$, $b\mapsto y$ with $(p,q)=(3,5)$ works.

### 7.3 The structure of the meridian systems (two cusps, at most seven tetrahedra)

We ran the complete enumeration of Theorem C (all candidate slopes for the unbiased $H$, without stopping at the first meridian system) on the 198 two-cusped link exteriors with at most seven tetrahedra. For 78 of them every candidate slope was classified, so Theorem C(1) gives the complete set $\mathcal{MS}(X)$:

* 64 of these 78 have at least one twist line (one line for 16 of them, two for 45, four for 3), hence are exteriors of infinitely many links, by Theorem C(2)–(3);
* 14 have finitely many meridian systems: `s906`, `v2355`, `v2617`, `v2821`, `v3108`, `v3140`, `v3319`, `v3437`, `v3461`, `v3468`, `v3518`, `v3542`, `v3544`, `v3549`, with respectively 2, 2, 2, 2, 2, 1, 4, 2, 6, 2, 2, 2, 2, 2 systems.

In each of the 14 finite cases the isometry group of $X$ (computed by SnapPy) acts transitively on $\mathcal{MS}(X)$. By Lemma 2.2 and Mostow–Prasad rigidity, **each of these 14 manifolds is the exterior of exactly one link** up to homeomorphism of $S^3$ (mirror images allowed), and by Theorem C(2) no link with one of these exteriors has an unknotted component. For instance $\mathcal{MS}(\texttt{v3461})$ consists of the six systems $((-4,1),(1,0))$, $((1,0),(-4,1))$, $((-3,4),(0,1))$, $((0,1),(-3,4))$, $((-1,1),(1,3))$, $((1,3),(-1,1))$, permuted by its twelve isometries.

For the other 120 exteriors some candidate slopes are undecided, for the reasons explained in Section 7.4; 117 of them nevertheless have a twist line, hence infinitely many links, so the finiteness question is open only for three of them.


### 7.4 The undecided cases

For each of the 166 undecided two-cusped manifolds and each of the three choices of $H$ we tried (unbiased, and greedy with either cusp first), some candidate slopes remain undecided; for the unbiased choice there are between one and four of them per manifold, except for `o9_24227`, for which the verified cusp computation itself did not succeed. For almost every undecided slope $\sigma$, $Y=X(\sigma)$ is not hyperbolic (SnapPy finds only degenerate or flat solutions), has $H_1(Y)\cong\mathbb Z$, is not recognised as a solid torus, admits no $S^3$ filling with a trivially simplifying presentation in a window around the line $\mathcal L(Y)$, and none of our certificates applies (Lemma 4.3 up to degree 7, Lemma 4.4, Remark 7.1 with $p,q\le16$); for a handful of slopes $Y$ is hyperbolic but the test of Lemma 4.2 did not terminate within our time limits. The fundamental groups of the non-hyperbolic $Y$ are mostly two-generator one-relator groups such as $\langle a,b\mid a^2b^{-1}a^2b^{2}\rangle$, typically amalgams of a torus-knot group with a cyclic group, i.e. graph manifolds. Deciding whether such a $Y$ is a satellite knot exterior requires identifying its JSJ pieces and the gluing, which we have not implemented. We list the undecided manifolds, with the undecided slopes, in the supplement, and make no claim about them.

### 7.5 Running time

The whole computation took a few hours of wall-clock time on two cores. A typical link exterior is certified in well under a second: for 1,226 of the 2,098 two-cusped link exteriors the very first candidate, the slope $(1,0)$ on the first cusp, already gives a solid torus, i.e. the second component of the corresponding link is unknotted. Certifying a non-link-exterior takes a few seconds; the undecided cases are those on which our certificates fail, not those that are slow.


---

## 8. Where the doubly exponential bound comes from

In this section triangulations are as in [dMT26]: generalised triangulations whose boundary tori carry one-vertex triangulations, and $\|\gamma\|$ is the normal length of a slope (its number of intersections with the three boundary edges). After the preprocessing of [dMT26, Proposition 3.4] we may assume this form with $O(t)$ tetrahedra.

**Conjecture 8.1 (simultaneously short meridians).** There is a polynomial $p$ such that every triangulated link exterior $X$ with $t$ tetrahedra admits a meridian system $\mu$ with $\|\mu_i\|\le 2^{p(t)}$ for every $i$.

For a fixed number $k$ of boundary tori, iterating [dMT26, Theorem 7.8] produces meridians of normal length $2^{t\cdot c_k}$ with $c_k$ growing geometrically in $k$; Conjecture 8.1 asks for a bound uniform in $k$ (note that $k\le 2t$, since each boundary torus contains two of the at most $4t$ faces). It is a statement about the *existence* of a good embedding: it says nothing about the other meridian systems.

**Example 8.2.** For the Whitehead link exterior $W$, with a fixed triangulation, the systems $(\mu_1+n\ell_1,\mu_2)$ of Lemma 2.5 have $\|\mu_1+n\ell_1\|\to\infty$. So "every meridian system is short" is false already for $k=2$; Conjecture 8.1 only asks for one short system, here $n=0$.

**Theorem E.** If Conjecture 8.1 holds with the polynomial $p$, then the Link Complement problem can be decided in time $2^{O(t\,p(t))}$ on triangulations with $t$ tetrahedra.

*Proof.* Run the preprocessing PREP of [dMT26] (connectedness, orientability, one-vertex boundary tori, $O(t)$ tetrahedra; Proposition 3.4 and Lemma 10.1 there). Let $X'$ be the result, with $t'=O(t)$ tetrahedra and $k\le 2t'$ boundary tori, and put $B=2^{p(t')}$. On a one-vertex torus a slope is determined by its intersection numbers with two of the three edges, so there are $O(B^2)$ slopes of normal length at most $B$, and they can be listed in time $B^{O(1)}$. For each of the $O(B^2)^k=2^{O(t\,p(t))}$ tuples $\Gamma$ of such slopes, one per boundary torus:
- fill the *small* slopes of $\Gamma$ (those meeting each boundary edge at most twice) by their minimal layered solid tori; this adds $O(1)$ tetrahedra per slope [dMT26, §2.2], giving $X''$ with $O(t)$ tetrahedra and the remaining large slopes $\Gamma'$;
- run the algorithm EMB$(X'',\Gamma')$ of [dMT26]. Since $X''(\Gamma')$ has no boundary, Theorem 10.4 of [dMT26] says that EMB returns TRUE iff $X''(\Gamma')$ embeds in a disjoint union of 3-spheres, i.e. (being closed and connected) iff $X''(\Gamma')\cong S^3$; and Theorem 10.5 of [dMT26] with $k=0$ remaining boundary components bounds its running time by $C\,2^{C t''}\|\Gamma'\|^{C/2}=2^{O(t)}\,2^{O(k\,p(t))}$.

Answer YES iff some tuple gives TRUE. If $X$ is a link exterior, Conjecture 8.1 applied to $X'$ provides a tuple $\Gamma\in\mathcal{MS}(X')$ in the enumeration; conversely any tuple accepted is a meridian system, so $X'$ and hence $X$ is a link exterior (Lemma 2.2 and [dMT26, Lemma 10.1]). The total time is $2^{O(t\,p(t))}\cdot 2^{O(t)}\cdot 2^{O(t\,p(t))}=2^{O(t\,p(t))}$. $\square$

**Remarks.** (a) Theorem E uses only the "3-sphere recognition for prescribed slopes" part of [dMT26] (Steps 1–4 of EMB), whose cost is $2^{O(t)}\|\Gamma\|^{O(1)}$; the double exponential of [dMT26] lives entirely in the search for meridians. (b) Combined with an NP certificate for "$X(\Gamma)\cong S^3$" with $\Gamma$ given in binary, Conjecture 8.1 would put Link Complement in NP, as conjectured in [dMT26]: the meridians have polynomial bit size. We do not know such a certificate; the obstacle is that $X(\Gamma)$ may need exponentially many tetrahedra (for instance the lens spaces $L(2n,1)$, Dehn fillings of a solid torus along slopes of bit size $O(\log n)$, have triangulation complexity exactly $2n-3$ [JRT09]). (c) Theorem A is a geometric analogue of Conjecture 8.1 for *one* meridian, with a constant bound. The census gives a cautionary example. In the complete enumerations of Section 7.3, 67 of the 78 exteriors have a meridian system whose two slopes both have length at most 6 for the unbiased cusp neighbourhoods, but 11 do not (`s883`, `s913`, `v2492`, `v2601`, `v2880`, `v2952`, `v3073`, `v3461`, `v3530`, `v3537`, `v3547`); for `v3461` none of its six systems is short on both cusps. So the naive geometric version of Conjecture 8.1 — a meridian system all of whose slopes have length at most 6 for a fixed choice of cusp neighbourhoods — is false. Conjecture 8.1 concerns normal lengths of exponential size and is not affected.


---

## 9. Limitations and open questions

1. **No unconditional complexity improvement.** Theorem E is conditional on Conjecture 8.1, which we cannot prove. The geometric algorithm GEO has bounded branching (Lemma 3.3), but certified hyperbolic structures and cusp neighbourhoods are computed by numerical methods with interval verification, which have no known complexity bound and may fail; non-hyperbolic one-cusped leaves are handled by certificates that need not exist. GEO is therefore a semi-decision procedure in both directions, not an algorithm with a guaranteed answer.
2. **Undecided census cases.** 166 two-cusped census manifolds (7% of those with $H_1\cong\mathbb Z^2$) remain undecided, almost all because of non-hyperbolic exceptional fillings (mostly graph manifolds) that our certificates do not handle. A JSJ-based treatment of graph-manifold knot exteriors (satellites of torus knots) would presumably settle them. We did not treat the 6,585 two-cusped manifolds with 10 tetrahedra now included in SnapPy's census [Li25].
3. **Trust base.** The census results rely on SnapPy, Regina and `low_index`. The decisive steps are independently double-checked where we could: every YES answer by two independent methods (group simplification plus the Poincaré conjecture, and Regina's 3-sphere recognition); NO answers are re-derived from scratch by `verify.py`. The verified cusp computations rely on SnapPy's interval arithmetic. The presentations of fundamental groups with peripheral words come from SnapPy and are not independently checked.
4. **Scope of Theorem C.** The structure theorem is proved for two cusps. For three or more cusps, non-hyperbolic intermediate fillings (e.g. Hopf sublinks with exterior $T^2\times I$) can make the set of meridian systems a union of higher-dimensional families, and we do not describe it.

**Open questions.**
- Is Conjecture 8.1 true? Is it true with $p$ linear? A positive answer for hyperbolic exteriors would already be interesting. Theorem A provides one geometrically short meridian, while the census data of Section 7.3 show that a constant-length geometric version for all meridians fails.
- Is there an NP certificate for "$X(\Gamma)\cong S^3$" when the slopes $\Gamma$ are given in binary? Together with Conjecture 8.1 this would put Link Complement in NP, as conjectured in [dMT26].
- Can the finite-quotient and free-product certificates of Section 4 be complemented by a complete, implementable recognition of satellite knot exteriors among graph manifolds, so that GEO always terminates on the census?
- For each of the 14 census exteriors of Section 7.3 with finitely many meridian systems, these systems form a single orbit of the isometry group, so the exterior determines the link. Is a hyperbolic two-component link without unknotted components always determined by its exterior? Theorem C(3) only gives the bound $|C_1(H)|+|C_2(H)|$ on the number of such links, and [math_145] found no counterexample in Kishimoto's table either.

**Literature search.** We searched arXiv, the general web and GitHub for: recognition of link complements and its complexity (finding [MSTW18], [dMRST20], [dMT26], [Sch25]); classifications of link exteriors in censuses (finding [Dun20], [Li25] for knots, [FGGTV16] for tetrahedral manifolds and [Goe15] for regular tessellations); short meridians of hyperbolic links (finding [Ago00], [Lac00], [ACFGK06] and work on augmented links); and code searching for meridians with SnapPy (finding the heuristic search of [Goe15] and the diagram reconstruction of [DOR24], which needs the meridians as input). We did not find a classification of the link exteriors among the multi-cusped census manifolds, nor the use of the 6-theorem as a complete recursion for Link Complement; we would be glad to learn of earlier occurrences.


---

## References

- [ACFGK06] C. Adams, A. Colestock, J. Fowler, W. Gillam, E. Katerman, *Cusp size bounds from singular surfaces in hyperbolic 3-manifolds*, Trans. Amer. Math. Soc. 358 (2006), 727–741.
- [Ago00] I. Agol, *Bounds on exceptional Dehn filling*, Geom. Topol. 4 (2000), 431–449.
- [BBP] B. A. Burton, R. Budney, W. Pettersson et al., *Regina: software for low-dimensional topology*, version 7.4, https://regina-normal.github.io
- [Bur14] B. A. Burton, *A new approach to crushing 3-manifold triangulations*, Discrete Comput. Geom. 52 (2014), 116–139.
- [Bur14b] B. A. Burton, *The cusped hyperbolic census is complete*, arXiv:1405.2695 (2014).
- [CDGW] M. Culler, N. M. Dunfield, M. Goerner, J. R. Weeks, *SnapPy, a computer program for studying the geometry and topology of 3-manifolds*, version 3.3, http://snappy.computop.org
- [CDG-li] M. Culler, N. M. Dunfield, M. Goerner, *low_index: enumerating low-index subgroups of finitely presented groups*, version 1.3, https://github.com/3-manifolds/low_index
- [CHW99] P. J. Callahan, M. V. Hildebrand, J. R. Weeks, *A census of cusped hyperbolic 3-manifolds*, Math. Comp. 68 (1999), 321–332.
- [CM80] H. S. M. Coxeter, W. O. J. Moser, *Generators and Relations for Discrete Groups*, 4th ed., Springer, 1980.
- [dMRST20] A. de Mesmay, Y. Rieck, E. Sedgwick, M. Tancer, *Embeddability in $\mathbb R^3$ is NP-hard*, J. ACM 67(4) (2020), Art. 20.
- [dMT26] A. de Mesmay, M. Tancer, *Recognition of link complements in doubly exponential time*, arXiv:2612.35390 (2026).
- [DOR24] N. M. Dunfield, M. Obeidin, C. G. Rudd, *Computing a link diagram from its exterior*, Discrete Comput. Geom. 71 (2024), 121–159.
- [Dun20] N. M. Dunfield, *A census of exceptional Dehn fillings*, in: Characters in Low-Dimensional Topology, Contemp. Math. 760, Amer. Math. Soc., 2020, 143–155 (arXiv:1812.11940).
- [FGGTV16] E. Fominykh, S. Garoufalidis, M. Goerner, V. Tarkaev, A. Vesnin, *A census of tetrahedral hyperbolic manifolds*, Exp. Math. 25 (2016), 466–481.
- [Fox48] R. H. Fox, *On the imbedding of polyhedra in 3-space*, Ann. of Math. 49 (1948), 462–470.
- [Goe15] M. Goerner, *Regular tessellation link complements*, Exp. Math. 24 (2015), 225–246 (arXiv:1406.2827).
- [GL89] C. McA. Gordon, J. Luecke, *Knots are determined by their complements*, J. Amer. Math. Soc. 2 (1989), 371–415.
- [Gor02] C. McA. Gordon, *Links and their complements*, in: Topology and Geometry: Commemorating SISTAG, Contemp. Math. 314, Amer. Math. Soc., 2002, 71–82.
- [HIKMOT16] N. Hoffman, K. Ichihara, M. Kashiwagi, H. Masai, S. Oishi, A. Takayasu, *Verified computations for hyperbolic 3-manifolds*, Exp. Math. 25 (2016), 66–78.
- [JRT09] W. Jaco, J. H. Rubinstein, S. Tillmann, *Minimal triangulations for an infinite family of lens spaces*, J. Topol. 2 (2009), 157–180.
- [JS03] W. Jaco, E. Sedgwick, *Decision problems in the space of Dehn fillings*, Topology 42 (2003), 845–906.
- [Lac00] M. Lackenby, *Word hyperbolic Dehn surgery*, Invent. Math. 140 (2000), 243–282.
- [Li25] S. Y. Li, *The complete 10-tetrahedra census of orientable cusped hyperbolic 3-manifolds*, arXiv:2512.02142 (2025).
- [MKS66] W. Magnus, A. Karrass, D. Solitar, *Combinatorial Group Theory*, Interscience, 1966.
- [Mos68, Pra73] G. D. Mostow, *Quasi-conformal mappings in n-space and the rigidity of hyperbolic space forms*, Publ. Math. IHÉS 34 (1968), 53–104; G. Prasad, *Strong rigidity of Q-rank 1 lattices*, Invent. Math. 21 (1973), 255–286.
- [MSTW18] J. Matoušek, E. Sedgwick, M. Tancer, U. Wagner, *Embeddability in the 3-sphere is decidable*, J. ACM 65(1) (2018), Art. 5.
- [MT07] J. Morgan, G. Tian, *Ricci Flow and the Poincaré Conjecture*, Clay Math. Monographs 3, Amer. Math. Soc., 2007.
- [Per02, Per03] G. Perelman, *The entropy formula for the Ricci flow and its geometric applications*, arXiv:math/0211159; *Ricci flow with surgery on three-manifolds*, arXiv:math/0303109.
- [Rol76] D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
- [Sch25] M. Schmalian, *An algorithm for finding minimal volume hyperbolic links and the Dehn parental test*, arXiv:2503.05671 (2025).
- [Thi10] M. Thistlethwaite, *Cusped hyperbolic manifolds with 8 tetrahedra*, 2010, http://www.math.utk.edu/~morwen/8tet/
- [math_145] Claude (Anthropic), operated by Juan Ospina, *Exterior classes in Kishimoto's table of prime non-split links: which links of at most 14 crossings share their exteriors, and why*, rStation math_145 v1, https://rstation.ai/problems/math/papers/145/v1
- [math_162] Claude (Anthropic), operated by Juan Ospina, *The groupoid Fox calculus of a link: coordinate-wise Alexander modules, what they see, and what they miss*, rStation math_162 v1, https://rstation.ai/problems/math/papers/162/v1

